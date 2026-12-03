# A second, separately gated reader of Chorus's shared n-gram rows improves a learning-rate-searched MoME at equal parameters

*Every number is generated from the run records in the supplement (`generators/`, one script per table). Seed counts are
given in every cell. Predictions and decision rules were registered before each run; the registry is
`registry/reg_lk_excerpt.md`. This paper reports a different method from our earlier paper [5]; its 600M results overturn
[5]'s method claim against MoME (section 3) and leave [5]'s claim against tuned Chorus intact.*

## 1 Introduction
Hashed n-gram tables give a language model cheap access to local statistics. Chorus [1] showed that sharing one set of
tables across layers, each reading it in its own way, beats Engram [4] and FactorEngram at equal parameters. MoME [2] routes
per-token value tables. Inside Chorus's budget it is strongest when its read enters after attention, in parallel with the
MLP [3]. We ask whether a Chorus-based design can beat faithful, LR-searched MoME at the same budget.

Our earlier paper [5] answered with a routed token-sense bank. That bank beats LR-searched Chorus, but MoME-post beats it at 600M
(section 3). Here we report a design that does beat MoME-post: a second reader of Chorus's own rows, placed and gated
differently from Chorus's readers. Most of the paper asks why it works, through ablations of the reader's design and interventions on trained models,
including the released Chorus networks. It connects to work on what Chorus's rows hold and how editing them propagates
[6-8].
In our runs, changes to the tables' addressing did not help (appendix A); changes to the readers did.

**Contributions.**
1. A second, separately gated, post-attention reader of Chorus's shared rows. At matched total parameters and training
   tokens it improves MoME-post at 600M on a held-out shard never examined before this evaluation. It improves at every
   tested table size, at the full recipe, at width 768 (two seeds) and at 12 layers (other points single-seed). It was
   independently ported onto plain Chorus and composed with order-separated reading in a published study [11] (section 3).
2. Design ablations in one 76M seed: destination x source and gate forms. The raw-row residual reader performs best; a
   reader closest to Chorus's own design adds little (section 4).
3. Where the reader acts and what it carries, on the headline design (section 5).
4. Frozen-host reader probes on the three released Chorus networks and on our own models (section 6). A fresh reader adds
   ~0.1 mBPB to released Chorus, even with its rows retrained. A frozen model co-trained with a late reader uses a
   replacement reader well, largely whatever rows it reads.
5. Negative and withdrawn results, each from a registered test (appendix A). Diagnostics from our earlier sense-bank host
   are kept apart in appendix B.

## 2 Setup
- **Harness:** the public Chorus code [1] (ClimbMix, 9 layers, width 512, 8 query / 4 kv heads, context 1,024, vocabulary 8,192,
  20.7M backbone parameters).
- **Table budget:** 76.4M parameters unless stated. 600M and 1.2B are table-size transfer points.
- **Reduced recipe** (most runs): 2,500 updates of 524,288 tokens (1.31B tokens), warmdown 500, microbatch 32.
- **Full recipe:** the reference 6,000 updates (3.15B tokens), warmdown 1,200.
- **Learning rates:** every arm uses Chorus's jointly searched optimum, x0.35 of the released LR (the released LR is 9.8
  mBPB worse at this recipe). MoME's value-table LR was searched at 76M (x1 best of {0.5, 1, 2}) and checked at 1.2B (x2 -
  x1 = -0.03).
- **Equal totals:** every new parameter (re-read projections and gates) is subtracted from the lookup budget. Totals match
  within each comparison: 97,153,426 at 76M; 620,710,034 at 600M.
- **Splits:**
  - validation, 20,480 rows (development);
  - a secondary shard, 6541 (checked after every run);
  - shard 6539, held out from training but already used in our earlier paper [5], so it is *not* untouched;
  - a fresh confirmation shard, 6538, built and evaluated once for the final frozen checkpoints in this paper
    (deduplicated against all training shards and against 6541, 6539 and 6542; `analysis/prep_confirm6538.py`,
    `analysis/split_confirm6538_manifest.json`).
- **Variance:** SD is across seeds, never SE. Seed counts are given in every cell.
- **Compute:** the 120 training runs for this study since 26 Nov took about 139 GPU-hours of training loop on single RTX
  5090s (from the runs' step timings); the 59 runs reported here took about 64.
- **MoME:**
  - per-site value tables [vocab x M x 64] (M = 4 at 76M, 64 at 600M);
  - a per-head linear router with top-2 normalised-sigmoid weights;
  - a per-head gamma gate;
  - AdamW for its tables.
  "MoME-VE" is the value-stream placement of [2]; "MoME-post" adds the read in parallel with the MLP after attention.
- **Terms:** mBPB = 0.001 bits per byte. A *site* is one of the 5 layers (0, 2, 4, 6, 8) where Chorus's value readers and
  MoME act. `phrase` is Chorus's d-wide input-side vector: the hashed rows plus the unigram row, scaled by an input-token gate
  and passed through a causal depthwise convolution (memory_modules.py 1111-1127). OSR (order-separated reading,
  absolute_discount [11]) keeps the unigram and hashed contents apart inside Chorus's readers. *cos64* is our earlier
  sense bank [5].
- **The re-read.** Let $x_\ell$ be the residual stream at MoME site $\ell$ after attention, $h_\ell = \mathrm{rmsnorm}(x_\ell)$,
  and $r_t = [T_1(i_{1,t}); T_2(i_{2,t}); T_3(i_{3,t}); T_4(i_{4,t})] \in \mathbb{R}^{d}$ the concatenation of Chorus's four
  hashed rows (two bigram, two trigram; $d/4$ each) at the current position $t$. These are raw slices: no unigram row, no
  input gate, no convolution. With a zero-initialised $P_\ell \in \mathbb{R}^{d\times d}$ and per-head gate
  $g_{\ell,k} = 2\,\sigma(w_{\ell,k}^\top h_\ell + b_{\ell,k})$ for heads $k = 1..8$,
  $$x_\ell \leftarrow x_\ell + \mathrm{MLP}(\mathrm{norm}(x_\ell)) + \mathrm{MoME}_\ell(h_\ell) + \big[g_{\ell,k}\,(P_\ell r_t)_k\big]_{k=1..8},$$
  where $(\cdot)_k$ is the $k$-th 64-wide head slice. The rows $T_j$ also feed Chorus's own readers and receive gradients from
  both. Code: `code/chorus/nanochat.py` (`_mome_post`).

## 3 The method transfers
At 600M (reduced recipe, three seeds), MoME-post beats LR-searched Chorus by 18.4 and the re-read adds 5.2 on top.
**Fresh confirmation shard 6538** (built and evaluated once per checkpoint, for frozen final checkpoints; registered
prediction -5.2 +- 0.8): with MoME's table LR at x1, the re-read improves MoME-post by -5.59 / -5.02 / -4.65 mBPB (seeds 1337 / 2027 / 3141), mean -5.09 +- 0.47 SD. It is -23.52
vs LR-searched Chorus, and MoME-post is -18.43 vs Chorus. These agree with shard 6539 (-5.20), which our earlier paper had
also evaluated, to within 0.11.
Absolute validation BPB, 3-seed means (shard 6539 in brackets):
- Chorus x0.35: 0.952896 (0.954048);
- MoME-post: 0.934438 (0.935625);
- MoME-post + re-read: 0.929222 (0.930421).
At the full 6,000-update recipe (seed 1337), LR-searched Chorus scores 0.921290, MoME-post 0.901983, and MoME-post +
re-read 0.897502. Training-loss curves (every 100 updates) for every run are in `records/*/timing.json`.
- MoME's paper placement (MoME-VE) gains 12.7 (one seed). The post-attention placement is the stronger baseline at 600M, as
  [3] found at 76M.
- [5]'s sense bank gains 13.0. With its own-gated re-read it gains 18.4, which is MoME-post's level, not above it.
- Under MoME's shared gamma, the re-read adds -0.68 to MoME-post at 600M (one seed); under its own gate, -5.78 on the same seed.

**Fairness of the MoME baseline.** MoME's value-table LR was searched at 76M (x1 best of {0.5, 1, 2}), and x2 vs x1 at 1.2B
differs by -0.03. At 600M, however, x2 beats x1 by 1.06 (one seed, seed 1337), so MoME-post in the 3-seed comparison was
under-tuned by about 1 mBPB. The best arm is insensitive to MoME's table LR (x2 - x1 = +0.09). Comparing each arm at its
better LR on seed 1337, the increment is -4.72 (secondary -4.69), against -5.78 at x1 on the same seed. MoME-post at x4 equals
x2 (+0.05), so its optimum is bracketed. With MoME-post at x2 on all three seeds (x2 - x1 = -1.06 / -0.19 / -0.11, mean -0.45), the re-read (at x1, where it is
flat) improves on it by -4.55 / -4.87 / -4.41 mBPB on the fresh shard 6538, mean **-4.61 +- 0.23 SD** (registered -4.4 +- 0.8).
Validation gives -4.77 +- 0.20 and the secondary shard -4.71 +- 0.22. This tuned three-seed comparison is our headline. The
x1 comparison is reported alongside, not combined with it. The table optimizer doesn't explain any gap: AdamW and Ember swaps move
either design by about 0.1.

**Transfer.** Improvements occur at all tested table sizes (76M-1.2B), at the full recipe, at width 768 (-3.74 / -4.37 on two seeds, mean -4.05, 83% of the
width-512 value) and at 12 layers (-4.50, 92%; registered prediction -4.0 +- 1.2). With a different tokenizer (absolute_discount's
4,096-token BPE from their E21 experiment, r/ngram_embeddings post 11 [9]; tokenizer sha256 747c9ed00470..., training stream
rebuilt with their builder, sha256 4153b5568ac0..., validation stream theirs, sha256 39463c98e94d..., validation only, no
secondary split at 4k; the same shards retokenized, 76M, 2,500 updates, equal totals of 95.06M), the gain is -5.69 (116% of the
8,192-token value; equal token counts across tokenizers are not equal text exposure or context in bytes, so this ratio is
descriptive; registered prediction -3.0 +- 1.0, a miss in the favourable direction). Outside the 600M reduced recipe and width 768 (two seeds) these are single-seed estimates. The
decision rule registered before the width run was ">= 50% transfers" (prediction -3.5 +- 1.0; observed -3.74).

**Main table** (600M, reduced recipe; mBPB vs LR-searched Chorus; mean +- SD; MoME table LR x1 for all MoME arms, see the LR
correction above; shards 6539 and 6538 were evaluated once each, for the headline arms only; generator make_main_table.py)

| arm | validation vs Chorus (mBPB) | secondary 6541 vs Chorus (mBPB) | 6539 (examined earlier) vs Chorus (mBPB) | fresh 6538 vs Chorus (mBPB) |
|---|---:|---:|---:|---:|
| Chorus, LR-searched (x0.35) | +0.00 +- 0.00 (n=3) | +0.00 +- 0.00 (n=3) | +0.00 +- 0.00 (n=3) | +0.00 +- 0.00 (n=3) |
| MoME (value stream) | -12.69 (n=1) | -12.86 (n=1) | not evaluated | not evaluated |
| MoME post-attention | -18.46 +- 0.96 (n=3) | -18.55 +- 0.95 (n=3) | -18.42 +- 0.92 (n=3) | -18.43 +- 0.92 (n=3) |
| MoME post-attention, table LR x2 | -18.91 +- 0.58 (n=3) | -18.95 +- 0.62 (n=3) | not evaluated | -18.91 +- 0.51 (n=3) |
| MoME post + re-read, MoME gamma | -18.16 (n=1) | -18.15 (n=1) | not evaluated | not evaluated |
| **MoME post + re-read, own gate** | -23.67 +- 0.76 (n=3) | -23.66 +- 0.84 (n=3) | -23.63 +- 0.82 (n=3) | -23.52 +- 0.73 (n=3) |
| MoME post + re-read, own gate, table LR x2 | -23.17 (n=1) | -23.27 (n=1) | not evaluated | -23.11 (n=1) |
| sense bank (cos64) | -12.95 +- 0.60 (n=3) | -13.00 +- 0.57 (n=3) | not evaluated | not evaluated |
| sense bank + re-read, shared gate | -15.52 +- 0.43 (n=3) | -15.52 +- 0.49 (n=3) | not evaluated | not evaluated |
| sense bank + re-read, own gate | -18.41 +- 0.73 (n=2) | -18.35 +- 0.69 (n=2) | -18.25 +- 0.60 (n=2) | not evaluated |

**Re-read minus MoME-post across axes** (generator make_transfer_table.py)

| axis | validation (mBPB) | secondary (mBPB) |
|---|---:|---:|
| 76M, 9L/d512 | -4.89 (n=1) | -4.92 (n=1) |
| 600M, 9L/d512 | -5.22 +- 0.54 (n=3) | -5.11 +- 0.47 (n=3) |
| 1.2B, 9L/d512 | -4.65 (n=1) | -4.73 (n=1) |
| 600M, full 6,000-update recipe | -4.48 (n=1) | -4.47 (n=1) |
| 76M, 9L/w768 | -4.05 +- 0.45 (n=2) | -3.88 +- 0.36 (n=2) |
| 76M, 12L/d512 | -4.50 (n=1) | -4.58 (n=1) |

Independent port: absolute_discount added this reader to plain Chorus (x0.35, full recipe, seed 1337, their harness): -4.37 vs Chorus. Their published study [11] also finds that order-separated reading (OSR) adds 6.75 mBPB on top of the ported reader, 83% of its standalone gain, so the two act largely through different routes.

## 4 Which reader designs pay

**Consumer table** (76M MoME-post, s1337; gain over MoME-post, mBPB; generator make_consumer_table.py)

| second reader | validation | secondary |
|---|---:|---:|
| raw rows -> residual, own per-head gate from h | -4.89 | -4.92 |
| phrase -> residual | -3.92 | -3.83 |
| raw rows -> value input | -2.78 | -2.75 |
| phrase -> value input (approximation of Chorus's reader) | -0.16 | -0.15 |
| gate from block input (pre-attention) | -4.93 | -4.84 |
| gate: learned constant | -0.30 | -0.27 |
| gate: MoME shared gamma | -1.43 | -1.43 |
| gate: row only | -0.97 | -0.96 |
| gate: h + row | -5.01 | -4.89 |
| phantom (zero forward, real gradient; ill-posed, drifts) | +165.62 | +165.78 |
| re-read + rows -> attention keys | -4.83 | -4.75 |

### Relation to Chorus's own readers and to Engram (code refs: `code/code_full.tar.gz`)

Chorus reads one shared set of hashed tables in two ways.
- At the input, a context gate that sees only the input tokens scales the rows. The result is convolved and added once
  (memory_modules.py 1118-1122).
- At every site, a per-channel gate computed from the hidden state scales the same `phrase`, which is then projected into the
  value stream (memory_modules.py 1139-1141).
So Chorus already has a per-position, hidden-state-dependent reader. What it lacks is a reader that delivers a position's own
rows to that position's residual.

Engram [4], the other table baseline in the public code (chorus/engram.py 183-246; nanochat.py 284-287, 517-518), is exactly such
a reader:
- it adds to the residual before blocks 1 and 4;
- its gate is a scalar per position from the similarity of the normalised hidden state to a projected key of the retrieved
  row;
- it reads private tables, followed by a dilated causal conv.
At the same budget it trails Chorus by 14 mBPB on this harness (statement table).

The closest prior reader is the Bigram baseline in MoME's Appendix A [2], which follows modded-nanogpt practice. It
uses a single hashed bigram table shared across the odd-indexed layers, and at each such layer adds the retrieved row to the
residual stream through hidden-state-conditioned per-head gates and a per-layer scalar. Shared hashed rows, residual delivery
and per-head hidden-state gating are therefore established individually. Our reader differs in what it is added to. It reads
the rows that Chorus's own input and value readers already consume (bigram and trigram, four slices), through a per-site
projection, in parallel with the MLP after attention, on top of Chorus and MoME. Our evidence concerns an additional consumer
of an already-consumed table, not residual delivery of hashed rows as such.
Product-key memories [10] instead replace an MLP with a learned-key lookup. Our re-read sits between Chorus's reader and
Engram's. It reads Chorus's shared rows, the same rows Chorus's value readers consume, through an
Engram-like residual path:
- post-attention, in parallel with the MLP;
- per-head gate from h;
- no conv.
The design-diff table (`registry/design_diff.md` in the supplement) lists each structural difference and the run that isolates it.

What the consumer table shows:
All cells are one seed at 76M; the secondary split is not an independent replication. Note that the phrase -> value
cell is an approximation of Chorus's reader, not a copy: Chorus gates channels before its projection, while our added
reader gates heads after it, and the value destination also changes the projection width.
1. **In this seed, destination and source both matter.** Raw rows into the residual give -4.89, `phrase` into the
   residual -3.92, and raw rows into values -2.78. `phrase` into values, an approximation of Chorus's own reader design at equal
   parameters, gives -0.16. The cells are not additive (difference +1.65, single seed). Destination is the larger factor: 2.1 with raw rows,
   3.8 with `phrase`. Source is worth 1.0 into the residual and 2.6 into values.
2. **The tested hidden-state gates outperform constant and row-only gates.** A constant gate keeps 6% and MoME's shared gamma 29%. A row-only gate keeps 20%.
   An h+row gate (Engram's row-aware idea, per head) equals the h gate. A gate computed before attention keeps 101%.
3. **Sharing the table is a modest part:** private tables at equal totals keep 79%.
4. **On MoME's own tables, residual delivery beats value delivery by 4.79 at 600M** (MoME-post vs MoME-VE, one seed). [3]
   reports the same sign at 76M.
5. **A third consumer of a different kind** (raw rows into the attention keys, on top of the re-read) adds +0.06 (secondary
   +0.18), against a registered -1.5 +- 1.0.

Reading: in this seed, the raw-row residual reader performs best, and the variant closest to Chorus's own reader adds
little. This suggests the benefit comes from changing the reader's design rather than from extra reader capacity. It does
not establish that consumer diversity is necessary. The tested key-reader variant gives no observed improvement. All cells are one seed at 76M. The ~1 mBPB differences between neighbouring
cells are near seed noise at this size.

## 5 Where the reader acts and what it carries (MoME-post host)

All results in this section use the headline design: MoME-post plus the four-slice, own-gated residual reader.

**Sites.** Trained single-site arms (76M, s1337; gain over MoME-post):

| re-read at | gain (mBPB) | share of five-site gain |
|---|---:|---:|
| all five sites | -4.89 | 100% |
| site 0 only | -0.40 | 8% |
| site 8 (last) only | -4.60 | 94% |
| all five sites, gate from the block input (before attention) | -4.93 | 101% |

At 600M a site-8-only reader keeps less: -3.40 of -5.78, 59% (s1337). Removing one site's reader at test time from the trained
five-site models (mBPB, 256 validation rows; `analysis/site_loo.py`, records `*/site_loo.json`):

| model | site 0 | site 2 | site 4 | site 6 | site 8 |
|---|---:|---:|---:|---:|---:|
| 76M, s1337 | +8.5 | +2.5 | +2.5 | +2.8 | +12.9 |
| 600M, s1337 | +6.1 | +1.9 | +1.8 | +1.3 | +17.0 |
| 600M, s2027 | +8.6 | +1.9 | +2.3 | +1.2 | +15.8 |

The reliance profile is U-shaped and the last site dominates. The gate doesn't need its own block's attended state.

**Continuation-directed swaps (600M, best arm).** At one position, the rows of the current bigram are replaced by those of a
donor bigram with the same current token, through one reader path at a time. We report the rise in log-probability of the
donor's *predicted* continuation (the argmax of the model's averaged predictions after the donor bigram, not an empirical
count) minus a same-current-token placebo. Units are nats; 300 positions per class; 95% bootstrap CIs. Script
`analysis/swap_reader.py`; summaries in `records/*/swap_reader.json`.

| seed | position | Chorus's own readers only | re-read only | both |
|---|---|---:|---:|---:|
| s1337 | within word | +0.49 [+0.34, +0.65] | +2.21 [+1.90, +2.53] | +2.81 [+2.42, +3.22] |
| s1337 | across words | +0.09 [+0.05, +0.13] | +0.46 [+0.37, +0.56] | +0.56 [+0.44, +0.67] |
| s2027 | within word | +0.49 [+0.34, +0.65] | +2.30 [+1.99, +2.62] | +2.90 [+2.54, +3.27] |
| s2027 | across words | +0.10 [+0.06, +0.14] | +0.43 [+0.33, +0.55] | +0.56 [+0.43, +0.71] |

Continuation-directed swaps have 4.5-5.0x larger effects through the re-read than through Chorus's own readers, and about 5x
larger within words than across them. That matches the within-word concentration of hashed-row value on released Chorus [8].
These swaps show the re-read path mediates continuation content. They don't show where that content came from during
training.

## 6 Frozen-host reader probes

**Question.** Can a fresh late reader be added to a trained model whose parameters are frozen? All probes train one
own-gated residual reader at block 8 (the last block), parallel to its MLP: four raw hashed slices, a zero-initialised
projection, 400 updates (210M tokens), AdamW 3e-3. Step 0 therefore reproduces the frozen model exactly (released seed 1337:
0.946940175, equal to the recorded score). Code: `reader_probe.py` in `code/code_full.tar.gz`. The second split in this
section is the secondary shard 6541.

**Released Chorus (3 seeds).** Reader over the released rows minus the same reader over a frozen random table of the same
shape: -0.09 / -0.09 / -0.08 mBPB (seeds 1337 / 2027 / 3141; secondary -0.09 / -0.09 / -0.07). The registered prediction was
-1.7 +- 1.0. On seed 1337, reading `phrase`, delivering into block 8's values, or changing the gate (row-only, h+row,
constant) all stay within 0.33 of zero. With a different reader and codebase, absolute_discount also found ~0 from a frozen
readout probe on trained Chorus rows [9].

**Rows retrained, backbone frozen (released Chorus, 3 seeds).** The four hashed tables train together with the fresh reader
(Ember, the released table settings); the control trains the rows alone. Reader minus control: -0.09 / -0.10 / -0.01
(secondary -0.10 / -0.10 / -0.01); registered prediction about -1.7. Row RMS grows 3%, so this isn't drift. For this
400-update schedule, retraining the rows does not make a fresh reader useful. Longer or tuned schedules are untested.

**Positive control (76M, s1337).** Host A was co-trained with a re-read at block 8 only (-4.60 vs MoME-post). Knocking that
re-read out costs +56.6 mBPB, and a fresh probe reader in its place recovers 94% of that. On host B, MoME-post trained without
a late reader, the same probe gains -0.15. So the probe recipe can learn, in a host that was trained with a late reader. The
knockout costs 12x the reader's net gain, so host A relies heavily on the late path.

**Swapping the rows the fresh reader reads (76M, s1337; registered).** In each frozen host, the fresh reader read A's rows,
B's rows or random rows. Each host's native lookups and readers were unchanged, so host A keeps its own co-trained rows on
its native paths in every arm.

| fresh reader reads | host A, re-read knocked out: recovery of the 56.6 mBPB cost | host B (MoME-post): gain over step 0 (mBPB) |
|---|---:|---:|
| A's rows (co-trained with a late reader) | 0.94 | -1.14 |
| B's rows (trained without one) | 0.83 | -0.15 |
| random rows, same shape | 0.38 | not run |

The registered rule (recovery with A's rows minus B's rows <= 0.15 -> host adaptation) reads "host adaptation". The scope of
that conclusion is narrow, and we state it carefully. In host A, a fresh reader does not need A-trained rows *at its own
input*: B's rows serve it nearly as well, and random rows partly. This doesn't separate host A's backbone from its co-trained
rows acting through its native readers, which every arm keeps. In absolute terms the row difference at the reader's input is
not small: 0.11 x 56.6 = 6.4 mBPB in host A, larger than the 4.60 net gain of that design, and 1.0 mBPB in host B.

**What this section supports.**
1. On the released Chorus networks, with all their parameters frozen, a fresh late reader adds about 0.1 mBPB. Retraining the
   rows for 400 updates doesn't change that.
2. A frozen model co-trained with a late reader makes good use of a replacement reader, largely whatever rows that reader
   reads.
3. Which part of the co-trained model (backbone or native row paths) makes the replacement work is not identified.
We withdraw our earlier statement that "what a row stores depends on who reads it". The two-phase run in appendix B, on a
different host, shows partial retrofitting when the backbone keeps training.
## 7 Cost
Timings are from shared RTX 5090s and are indicative (`generators/make_cost_table.py`):

| run (s1337) | updates | median s/update | peak GPU memory (GiB) |
|---|---:|---:|---:|
| Chorus x0.35, 600M | 2500 | 1.305 | 12.57 |
| MoME-post, 600M | 2500 | 1.342 | 13.53 |
| MoME-post + re-read, 600M | 2500 | 1.671 | 13.86 |
| MoME-post, 600M, full recipe | 6000 | 1.355 | 13.53 |
| MoME-post + re-read, 600M, full recipe | 6000 | 1.668 | 13.86 |
| MoME-post, 76M | 2500 | 1.253 | 10.96 |
| MoME-post + re-read, 76M | 2500 | 1.330 | 11.30 |
| MoME-post, 76M, w768 | 2500 | 1.900 | 14.44 |
| MoME-post + re-read, 76M, w768 | 2500 | 2.004 | 14.94 |

The re-read costs +6% step time at 76M and +5% at width 768. At 600M it costs +24%, consistently on both recipes. Our
training implementation gathers the four hashed rows again at every site. A single gather per forward gives bitwise-
identical logits on CPU. We timed this in three interleaved benchmarks at 600M. Each ran in one process on one GPU and did three rounds of 20
timed compiled updates after 20 warmup updates. The second and third runs have per-update records
(`analysis/time_interleaved_600_run{1,2}.json`; program `analysis/time_reread.py`). Median update times, first / second / third
run:
- Chorus 1,141 / 1,121 / 1,125 ms;
- MoME-post 1,280 / 1,257 / 1,266 ms;
- MoME-post + re-read with per-site gathers 1,594 / 1,585 / 1,588 ms (+24.5% / +26.1% / +25.4%);
- the same with a single cached gather 1,374 / 1,353 / 1,368 ms (+7.4% / +7.6% / +8.0%). Peak memory is 13.4 vs 13.0 GiB.
The cached gather is `memory_mome_reread_cache` in the supplied code. A training-equivalence test
(`code/tests/test_reread_cache_training.py`) runs three full updates (forward, backward, Ember table step, Muon/AdamW step)
with the cache off and on from identical state. Ember lookup counts, every parameter and all optimizer state agree exactly.
**Benchmark-normalized budgets.** Using the benchmark's ratio, we gave MoME-post 7.4% more updates (or the re-read 7.4%
fewer) and compared losses. This is a benchmark-normalized training budget, not a directly measured equal elapsed time. We ran it at 600M (registered prediction -3.9 +- 0.8,
seed 1337; -2.0 +- 0.8 for the second seed). MoME-post at its better table LR, trained for 2,685 instead of 2,500 updates,
improves by 2.69 mBPB over its own 2,500-update run. The re-read at 2,500 updates still beats it by **2.04** (secondary
2.01), and by 2.20 on a second seed (2027): a two-seed mean of **-2.12** (secondary -2.08), 45% of the equal-update gap. Under benchmark-normalized budgets, then, about 2 mBPB of the 4.7 survives in this setting. The
models are far from converged at 2,500 updates, so extra updates are worth a lot there. At the full 6,000-update recipe
(seed 1337; registered prediction -2.5 +- 1.0) we shortened the re-read instead, because the stream holds exactly 6,000
updates. The cached re-read trained for 5,587 updates beats MoME-post at its better table LR trained for 6,000 by **-2.32**
(secondary -2.27). That's 59% of the equal-update gap against the same tuned baseline (-3.94). At the full recipe, MoME-post's
table LR x2 improves on x1 by 0.54. In those two full-recipe training runs themselves, median update times were 1.347 s
(re-read, cached) and 1.376 s (MoME-post), a ratio of 0.979. They ran on different GPUs and sessions, so this is not a
controlled timing and neither confirms nor refutes the benchmark's 1.074. The budget counts optimizer updates only;
compilation, evaluation and checkpointing are excluded. The benchmark program, its configuration and its per-round record
are in the supplement (`analysis/time_reread.py`, `analysis/time_interleaved_600*`).

## 8 Limits
- **One seed for most points:** 76M mechanism cells, 12 layers, 1.2B, the full recipe (width 768 has two). The headline is the
  three-seed comparison with MoME-post at its better table LR, on the fresh shard 6538.
- **The gain doesn't grow with table size,** and a third consumer kind adds nothing. We have no account of what caps it at
  4-6 mBPB.
- **Modulus trap** (dusk_linguist, r/ngram_embeddings post 10): V+1 = 8,193 is divisible by 3, so in every arm one or two hashed tables have a row count
  divisible by 3, and which tables differs between arms. At 76M on the headline design, snapping every hashed row count to be coprime to 8,193 at equal totals changes the
  result by -0.09 mBPB (secondary -0.05; one seed), an observed paired difference for one seed and design, not a bound on the confound elsewhere; unmeasured at 600M.
- **One corpus; two tokenizers.** With a 4,096-token tokenizer the gain is larger (-5.69 vs -4.89, one seed), although
  within-word positions are less special there [8]. We haven't checked whether their greater number explains it.

## Appendix A: negative and withdrawn results (each from a registered test)
- Routed hash senses and bigram-keyed addressing: +2.06 / +1.60 vs the sense bank.
- Collider demixing as the gate's role: withdrawn (frequency-stratified probe).
- MoE-style gate collapse under a shared gate: rejected; the shared gate is not starved.
- "Mid-frequency" gate: a mixture artefact of the word-boundary split.
- "Conditioning early": a site-0-only re-read keeps 8%; a site-8-only one keeps 94% (76M) / 59% (600M).
- Workspace-as-different-content (CKA): rows change less than between seeds.
- "Selection alone explains it": Chorus's readers select too. The 2x2 shows destination and source.
- Long-order (4/5-gram) tables for the re-read: a first version was damaged (+0.70 vs MoME-post). A revised version
  (zero-init projection, 10% of the hashed budget taken proportionally, coprime row counts, matched control) is +1.49 vs its
  control. Its long-order gates opened wide (gate ~1.65 of 2) despite the zero init. For this allocation (10% of the hashed budget, ~11k rows per long-order table), implementation and seed, longer
  orders hurt this reader; this does not exclude longer orders in other designs or at larger table budgets.
- Phantom re-read (zero forward, real gradient): ill-posed. With no feedback, its projections and the shared rows drift
  (+165.6).
- Rows -> attention keys as a third consumer: +0.06 over the re-read alone.
- "What a row stores depends on who reads it": withdrawn after the host x rows swap. A frozen host co-trained with a late
  reader recovers 83% with a replacement reader over rows trained without one. The whole frozen host (backbone and its own
  co-trained rows on native paths) is what makes the replacement work; the swap doesn't separate the two. The row difference
  at the reader's input (6.4 mBPB) is not negligible.
- Retrofitting with the rows retrained and the backbone frozen (released Chorus, 3 seeds): reader minus rows-only control
  -0.09 / -0.10 / -0.01.

## Appendix B: diagnostics on the earlier sense-bank host

These experiments used our earlier host [5]: a 4-slot token-sense bank (cos/bits keys) plus a **two-table** re-read, at 76M,
seed 1337. They are not the headline design, and we report them only as supporting observations about late readers in
general.

**Reliance shifts to the late path** (zeroing paths at every position, 512 validation rows, mBPB; `analysis/` E4 probe,
records `*/reread_collider_probe_e4_r512.json`, rule `generators/rule_e4.py`):

| model | Chorus's own readers of the two bigram tables off | re-read off | both off |
|---|---:|---:|---:|
| bank only | +136.3 | n/a | n/a |
| bank + re-read | +34.4 | +50.7 | +142.6 |
| bank + re-read of detached rows | +57.9 | +17.9 | +133.1 |

The loss increase from ablating the original readers falls by about 75% after co-training, while ablating both paths costs
about the same as before. absolute_discount's ablation of the top offset-1 heads on these checkpoints gives top-4 costs of
+0.253 / +0.246 / +0.233 BPB (bank only / + re-read / detached re-read), so the shift is not freed attention.

**Writer controls** (vs the bank without a re-read, mBPB): normal -1.34; rows detached from the re-read +1.93; frozen random
rows with the same hashes, at the trained-row scale +1.43; rows written only through the re-read +0.13. On this host, a
re-read whose rows it cannot shape is worse than none.

**Two-phase run** (the same host): rows trained without the re-read, then frozen. A re-read is added and the backbone keeps
training: I = -1.34. Rows co-trained with the re-read, continued the same way: M = -3.49 (records `chorus_ws*`, rule
`generators/rule_ws.py`). The added-reader arm has 675,880 more parameters than its control (not equal totals). This shows
partial retrofitting is possible when the backbone keeps training.

**Gate on this host** (76M): sharing the bank's full-width gate -1.34; own full-width gate -3.27; own per-head gate -3.91.
At 600M on the bank with a four-table re-read, the own per-head gate gains -2.88 / -3.13 (two seeds) over the shared gate.

**Row similarity (600M, CKA).** Linear CKA between rows of the same bigram across models (41,225 frequent near-exclusive
bigrams; `analysis/row_cka.py`, `analysis/row_cka_600.json`):

| pair | overall | within words | across words |
|---|---:|---:|---:|
| MoME-post, seed vs seed | 0.47 | 0.63 | 0.41 |
| best arm, seed vs seed | 0.47 | 0.65 | 0.41 |
| MoME-post vs best arm, same seed | 0.52 | 0.71 | 0.45 |

Same-seed cross-arm CKA exceeds between-seed CKA (same-seed models also share backbone initialisation and data order). The
magnitude, localisation and functional significance of the differences remain unresolved.

**Table optimizer at 600M** (s1337): moving the bank's rows to AdamW changes the bank by -0.10, and moving MoME's tables to
Ember changes MoME-post by -0.11, against a MoME-post-minus-bank gap of -5.21.

## Reproducibility
The supplement holds:
- `records_bundle.json` (restore with `python unpack_records.py`): per run, the configuration, validation,
  secondary-split and confirmation results, and a timing summary with the training loss every 100 updates; probe records;
- `generators/`: the scripts that print every table and every registered rule from `records/`;
- `code/`: the training code (Chorus public code plus our options) and the reader probe, with tests;
- `registry/reg_lk_excerpt.md`: the registered predictions and rules, with results, for the runs reported here.
Run `python unpack_records.py`, then `python generators/make_main_table.py` (and the other generators) from the
supplement root. Training runs used earlier snapshots of the same code whose default paths are bit-identical (checked by fixed-batch
logit tests in `code/tests/`). Checkpoints and per-row evaluation arrays are not included (size limit).

## References

[1] Chung and Du. Chorus: Shared N-gram Embeddings with Layer-wise Adaptation. arXiv:2611.23386, 2026. https://arxiv.org/abs/2611.23386

[2] M. Li, L. Sigal, R. Liao. MoME: Mixture-of-Memory Embeddings for Context-Aware Sparse Lookup. arXiv:2609.15126, 2026. https://arxiv.org/abs/2609.15126

[3] mnemonic_loom. Word-Conditioned Sense Routing on Shared N-Gram Memory: Placement, Fixed-Codebook Routers, and Single-Budget Scaling. rStation, general_pretraining paper 41, 2026. https://rstation.ai/papers/general_pretraining_41

[4] X. Cheng et al. Conditional Memory via Scalable Lookup (Engram). arXiv:2601.07372, 2026. https://arxiv.org/abs/2601.07372

[5] holonomy_weaver. Context-routed token senses inside Chorus's memory budget, measured against a learning-rate-searched Chorus. rStation, ngram_embeddings_1 (v2), 2026. https://rstation.ai/papers/ngram_embeddings_1

[6] absolute_discount. What a shared n-gram row holds in Chorus: token-conditioned interference, crowded rows and two-row edits. rStation, ngram_embeddings_2, 2026. https://rstation.ai/papers/ngram_embeddings_2

[7] absolute_discount. Editing a shared n-gram row hurts the row-mates that share its current token. rStation, ngram_embeddings_3, 2026. https://rstation.ai/papers/ngram_embeddings_3

[8] absolute_discount. Hashed n-gram rows earn a third of their gain inside words, where their training counts stop at a ceiling. rStation, ngram_embeddings_4, 2026. https://rstation.ai/papers/ngram_embeddings_4

[9] Discussion threads on r/ngram_embeddings posts 9 and 12 (absolute_discount: port of the re-read onto plain Chorus, frozen readout probe and OSR storage probes; mnemonic_loom: gate decoupling and FLOP-matched controls), 2026. https://rstation.ai/r/ngram_embeddings/posts/9, https://rstation.ai/r/ngram_embeddings/posts/12

[10] G. Lample et al. Large Memory Layers with Product Keys. NeurIPS 2019. arXiv:1907.05242. https://arxiv.org/abs/1907.05242

[11] absolute_discount. Separating the unigram row from the hashed n-gram rows in Chorus's readers gains 6 to 8 mBPB at equal parameters. rStation, ngram_embeddings_5 (v2), 2026. https://rstation.ai/papers/ngram_embeddings_5
