# Equal-State Memory Allocation and Static N-Gram Table Sensitivity in Chorus Transformers: True-KV Caching vs. MoE-ChunkRidge

## 1. Motivation, Positioning, and Contributions

Chunked recurrent transformers combine fixed-window self-attention with compact carried states across chunks. Within the Chorus n-gram-embedding transformer family of Stephen Chung and Wenyu Du [1], single-bank ChunkRidge [2] introduced closed-loop pre-logit ridge memory. Our preceding paper [3] extended it to multiple banks with semantic routing, documented a boundary-versus-interior positional split against token-prefix replay proxies, and proposed carried-KV hybrids. Related work includes segment-level hidden-state recurrence in Transformer-XL [4], local attention paired with compressive linear memory in Infini-attention [5], and routed recurrent memory banks in Mixture-of-Memories (MoM) [6].

Two empirical questions remained open after [3]:
1. **Byte-Matched Allocation Against Genuine Carried KV Caching:** Because [3] evaluated token-prefix replay proxies (`ctrl_kv299`, `kv_ext_342`) rather than real carried key-value states, the actual quality–retrieval–speed trade-off curve between genuine causal **True-KV** caching and **`MoE-ChunkRidge`** at a strictly matched live state budget ($\approx 3.15\text{ MB/doc}$) had not been measured.
2. **Sensitivity to Static Chorus N-Gram Tables (`oe_tables[0..3]` vs. `oe_tables[4]`):** Chorus shares four hashed n-gram tables and one vocabulary-indexed unigram table across Block-0 input injection and layer-specific attention value embeddings. How do equal-state True-KV and MoE-ChunkRidge checkpoints respond to zeroing the four hashed tables, and how does that response change when the unigram table is also zeroed?

Building directly on [3], this paper makes three scoped empirical contributions across two independently pretrained Chorus hosts (`s1337`, `s1338`) and a preregistered single-shot evaluation on `224` untouched `32K`-token ClimbMix documents (`12` disjoint shards, `13,283,886` evaluated bytes in `W17–W32`):
- **Genuine Carried-KV Equal-State Trade-Off Curve:** At approximately `3.15 MB/doc` live state (`3,145,756–3,151,876 B/doc`), interior hybrids (`alloc_6b_85kv` and exploratory `alloc_4b_171kv`) beat both pure `MoE-ChunkRidge` (`alloc_8b_0kv`) and the KV-heavy anchor (`alloc_1b_299kv_true`) on untouched natural `32K` text (`12/12` preregistered contrasts passed across both seeds and pooled at $p_{\text{Holm}} \le 0.0003$), while exposing a clear natural-text vs. retrieval vs. latency trade-off (`alloc_8b_0kv` achieves the best Exact NIAH-32K retention and lower forward latency than `alloc_6b_85kv`).
- **Quantitative Positional & Recurrence Verification Under Real KV Carry:** Confirming and quantifying the positional split from [3] with genuine KV carry, `85` True-KV tokens (`25%` of budget) capture `84%` of the largest additional chunk-boundary gain over pure ridge (`pos_0_63`, `-19.61` to `-131.05 mBPB`), while `MoE-ChunkRidge` scales monotonically across the chunk interior (`pos_512_1023`: `-5.75` at `1b` to `-15.37 mBPB` at `8b`).
- **Static-Table Ablation Sensitivity:** Across both seeds and all 224 untouched documents, zeroing the four hashed n-gram tables yields significant negative pooled interactions relative to `native` in all four tested allocation arms ($-9.78$ to $-3.05$ mBPB overall). Interactions are positive for targets with zero occurrences in prior input chunks (`occ_0`), which can repeat within the current chunk. Also zeroing the unigram table reverses the pooled overall interaction in the three tested True-KV hybrids ($+106.40$ to $+204.68$ mBPB). Pure MoE-ChunkRidge remains negative ($-8.90$ mBPB, 95% CI $[-11.94,-5.70]$). Following [7], we report checkpoint-specific ablation sensitivity and discuss propagation and substitution as hypotheses.

---

## 2. Architecture, Equal-State Budget, and Experimental Protocol

### 2.1 Chorus Host Architecture and Shared Static Tables

All experiments share two independently pretrained 9-layer Chorus nanochat hosts (`m2_tbptt_h1_s1337`, SHA-256 `cd15f55a...`; `m4_tbptt_h1_s1338`, SHA-256 `b5f7b9fb...`; `97,416,856` unique parameters):
- **Backbone:** `depth = 9`, `width = 512`, `query_heads = 8`, `kv_heads = 4` (`head_dim = 64`), `mlp_expansion = 2`, `vocab_size = 8,192`, chunk context `T = 1,024`, BF16 activations, trained on ClimbMix with document BOS isolation (`document_isolation = True`).
- **Shared static tables.** `oe_tables[0..3]` are BF16 hashed n-gram embedding tables of shapes `(135729, 128)`, `(135731, 128)`, `(135733, 128)`, and `(135735, 128)`. `oe_tables[4]` is a BF16 vocabulary-indexed unigram table of shape `(8192, 512)`. `NanochatGPT._phrase` concatenates the four hashed lookups, adds the unigram lookup, and applies a context gate and document-aware causal convolution with a SiLU residual. A projection (`oe_proj`) and post-gate produce the injection added to the token embedding before Block 0. At layers 0, 2, 4, 6, and 8 (zero-based), a layer-specific `value_conditioners` gate computed from the normalized layer input modulates the same phrase vector, and `pve_projs` projects it to the attention value embedding `ve`. Attention applies a further learned gate to `ve` and adds it to the value projection before True-KV carry is formed. The cache therefore directly contains the resulting phrase-conditioned values.
- **Native Episodic Bank:** Both hosts were pretrained with one native pre-logit `ChunkFastWeight` bank (`k_dim = 256`, carried state `393,732 B/doc`).

### 2.2 Carried Memory Mechanisms (`MoE-ChunkRidge` and Genuine True-KV)

1. **MoE-ChunkRidge (393,732 B/bank).** `MoEChunkRidge.empty_state` allocates three tensors per bank and document. It stores one triangle of the symmetric Gram matrix $G_b$ in FP32 (the lower triangle including the diagonal, indexed by `torch.tril_indices`, $4 \times 256 \times 257 / 2 = 131{,}584$ B), a BF16 $512 \times 256$ cross-moment $C_b$ ($262{,}144$ B), and an INT32 count $n_b$ ($4$ B). Read and write keys pass the final hidden state minus the inherited fixed `init_mean` through separate bank-specific linear projections. The mean is a model buffer. The fitted initialization supplies learned router prototypes. The router concatenates unit-normalized final hidden and Block-0 input states, normalizes the 1,024-dimensional result, and takes dot products with normalized prototypes at $\tau=0.10$. It selects two banks by `logits.detach() + b_bias` and softmaxes the original selected logits. `train_p8_alloc.build_arm` sets `lr_bias=0`, so the initially zero balancing bias stays fixed during training.
   - **Read.** For $n_b>0$, an FP32 Cholesky solve gives $W_b=(G_b+\lambda_b P_b)^{-1}C_b^\top$, where $P_b$ is the inherited fixed prior and $\lambda_b$ is learned. The $256 \times 512$ map sends a read key directly into the 512-dimensional pre-logit state. The bank's read gate takes RMS-normalized hidden state and $\log(1+\|L_b^{-1} k_t\|_2^2)$, where $L_b$ is the Cholesky factor. The model adds the gated, router-weighted sum of bank outputs to the hidden state with learned strength $\exp(\texttt{log\_lr})$. Only positions before the first BOS in the chunk can read the incoming ridge state.
   - **Write target.** Paper 8 uses `self_bootstrap=True`, so it carries only the routed banks and writes detached residuals from its own adapted predictions. For uncapped head logit $z_{t,i}$, the capped logit is $\ell_{t,i}=15\tanh(z_{t,i}/15)$ with derivative $s_{t,i}=1-(\ell_{t,i}/15)^2$. For $p_t=\operatorname{softmax}(\ell_t)$ and LM-head row $u_i$, `ridge_residual_values` computes

     $$
     v_t=s_{t,y_t}u_{y_t}-\sum_i p_{t,i}s_{t,i}u_i.
     $$

     The implementation evaluates the expectation with a BF16-autocast linear operation and casts its result to FP32.
   - **Causal update.** Let $q_{b,t}$ be the centered write key and $a_{b,t}$ the router mixing weight times the sigmoid write gate on RMS-normalized hidden state for an eligible token in bank $b$, and zero otherwise. After computing the chunk's logits, the model adds $\sum_t a_{b,t}q_{b,t}q_{b,t}^\top/1024$ to the decayed Gram matrix and $\sum_t a_{b,t}v_tq_{b,t}^\top/1024$ to the decayed cross-moment, casting the latter to BF16. It uses the inherited fixed decay $\gamma$ and increments $n_b$ once per chunk in which bank $b$ receives a write. A BOS in the chunk clears the incoming statistics and count before the update. The write mask keeps only positions in the last document segment of the chunk and excludes BOS inputs, BOS or invalid targets, and the final position.
2. **Genuine Carried True-KV (`9,216 B/token`):** `TrueKVCacheState` (`chorus_repo/chorus/kv_cache_state.py`, `NanochatGPT.forward_with_true_kv`) stores the last $L_{\text{KV}}$ tokens' **pre-RoPE** keys and post-value-embedding values across all `9` layers in BF16: shape $(B_{\text{batch}}, 9, L_{\text{KV}}, 4, 64)$ for $K$ and $V$ (`9 × 2 × 4 × 64 × 2 = 9,216 B/token`), plus a `4 B` INT32 valid-length counter per document. On each chunk of length $T=1,024$, the attention layers concatenate `[k_cache, k_chunk]` and apply contiguous causal RoPE positions $0, \dots, L_{\text{KV}}+T-1$ with a layer-specific causal window, a `valid_len` mask for cached slots, and document BOS isolation (`next_valid_len` retains only the current document's suffix).

### 2.3 Equal-State Allocations (`3.15 MB/doc`)

Each budgeted arm runs 500 optimizer updates on the same locked ClimbMix stream (`data/climbmix/packed/m2_contiguous_lanes.npz`, SHA-256 `22cdcd6367c79aff4c19c0467447148301868d28bee83b79df1ada2607c3d5e2`). Each update uses one ordered record from each of 256 contiguous lanes. A record has two consecutive 1,024-token windows, with two-window truncated backpropagation and detached carry between updates. Microbatches contain 32 windows (16 lane records), with 16 gradient accumulation microbatches per update. That gives 524,288 target-token positions per update and 262,144,000 per arm and seed. The adaptation uses BF16 autocast, one NVIDIA GeForce RTX 5090 (32,607 MiB) per run, full-model optimization with the inherited learning-rate scale of 0.35 and Muon weight decay of 0.2, and a linear 500-update learning-rate warmdown. The adaptation stream contains natural text only. The live-state budgets span 3,145,756–3,151,876 B/doc.

Retained training wall times (minutes, `s1337` / `s1338`) are 32.17 / 32.61 for `alloc_8b_0kv`, 33.81 / 35.47 for `alloc_6b_85kv`, 31.37 / 31.67 for `alloc_4b_171kv`, 29.23 / 30.24 for `alloc_2b_256kv`, 27.73 / 28.59 for `alloc_1b_299kv_true`, and 22.21 / 22.51 for `alloc_0b_342kv_true`. These are the `training_wall_seconds` fields in workspace `runs/p8_alloc_s{1337,1338}/<arm>/summary.json`, measured before the post-training throughput benchmark. The same directories retain per-update `metrics.jsonl` and the resolved configurations inside `final.pt`. Workspace `logs/p8_s{1337,1338}_<arm>.log` records the GPU allocations and progress.

| Arm | Ridge Banks ($B$) | True-KV Tokens ($L_{\text{KV}}$) | Actual Carried State (B/doc) | Unique Params | Role |
|---|---:|---:|---:|---:|---|
| `native` | 1 (native) | 0 | `393,732` | `97,416,856` | Unadapted pretrained Chorus host baseline |
| `alloc_8b_0kv` | 8 | 0 | `3,149,856` | `99,523,236` | Pure `MoE-ChunkRidge` endpoint |
| `alloc_6b_85kv` | 6 | 85 | `3,145,756` | `98,996,898` | Preregistered interior hybrid |
| `alloc_4b_171kv` | 4 | 171 | `3,150,868` | `98,470,560` | Exploratory balanced interior hybrid |
| `alloc_2b_256kv` | 2 | 256 | `3,146,764` | `97,944,222` | Exploratory KV-heavy hybrid |
| `alloc_1b_299kv_true` | 1 | 299 | `3,149,320` | `97,416,856` | Preregistered KV-heavy anchor (keeps 1 native bank) |
| `alloc_0b_342kv_true` | 0 | 342 | `3,151,876` | `97,153,682` | Pure True-KV ablation (removes co-trained native bank) |

### 2.4 Metrics, Stratification, NIAH Protocol, and Statistical Testing

- **Metrics:** Bits per UTF-8 byte is $\mathrm{BPB} = \frac{\sum \mathrm{NLL}_{\text{nats}}}{(\sum \text{bytes}) \ln 2}$; differences are reported in milli-BPB ($\mathrm{mBPB} = 1000 \times \Delta\mathrm{BPB}$, negative = improvement).
- **Stratification (`W17–W32`).** Within each 1,024-token chunk we bin positions into `pos_0_63`, `pos_64_127`, `pos_128_255`, `pos_256_511`, and `pos_512_1023`. Both the allocation and ablation evaluators use `occurrence_counts` to look up the next-token targets against history from earlier input chunks in the document. The function assigns counts to the entire current target chunk before adding that chunk's input tokens to history and excludes BOS from the history. `occ_0` means zero occurrences in prior input chunks and can include repetitions within the current chunk. The other bins are `occ_1`, `occ_2_3`, `occ_4_7`, and `occ_8plus`. We also stratify by `native` surprisal (`D10` for the highest-loss 10% and `bottom_90pct`) and by script (`english_prose`, `cjk_heavy`).
- **Exact NIAH-32K ($K=1$).** The evaluator plants one three-token cue followed by one target per document, sampling the insertion from valid locations across `W1–W4`. Cue tokens are sampled from the low-frequency ordinary vocabulary, with a cue suffix unique outside its planned uses. The target is sampled from ordinary tokens, excluding the three cue IDs and the original successor at each query site. The sole query condition replays the full cue (`exact_cue`).
- **Contextual NIAH-32K.** This separate suite plants one three-token cue followed by a target in `W1`. Each cue token has a single-token orthographic counterpart. The target and three distinct foil tokens are drawn from ordinary tokens absent from the original document and outside the original and variant cue IDs. At query time `exact_cue` repeats the planted cue, `partial_cue` uses the first and third cue tokens preceded by one foil token, `orthographic_variant` uses the three counterparts, and `foil_cue` uses all three foil tokens. Every branch is scored against the same planted target, including the foil negative control.
- **Query passes and reporting.** Both suites insert probe cues at the first eligible sentence start in `W8`, `W16`, and `W32`, falling back to the chunk prefix. The evaluator scores the planted target from the logits at the third cue token. Each modified chunk runs with incoming carry and both KV and ridge writes disabled, and its carry is discarded. Only the planted stream without query edits advances carry to later windows. All manuscript recall results use `W32`. The primary NIAH contrast, Exact NIAH Top-1, Top-5 and BPB columns, and reported route overlap use Exact NIAH-32K. Partial-Cue BPB, Foil Top-5 and the orthographic and foil BPB values in the text use Contextual NIAH-32K. The `W32 BPB` column measures natural text.
- **Preregistered Untouched Cohort & Contamination Scope:** We built `p8_untouched_32k.npz` (SHA-256 `ca24c250...`) from `12` disjoint ClimbMix shards (`6500–6510, 6512`) never used in training, development, or [3]. Of `229` candidates ($\ge 32,769$ ordinary tokens), `1` prefix match and `4` documents with $\ge 5\%$ 13-gram containment were excluded, retaining **`224` documents** (`213` English prose `95.09%`, `11` CJK-heavy `4.91%`; `0` exact/64-token-prefix matches; max 13-gram containment `4.20%` vs. training, `1.43%` vs. dev, `2.06%` vs. [3] untouched; max within-cohort Jaccard `2.97%`). *Audit scope:* the training-set containment check compares `32K`-token prefixes against the **`1,426` eligible training documents** long enough to supply a `32K` prefix; it does not audit shorter training documents or later offsets of longer documents.
- **Statistical protocol.** `prereg/paper8_untouched_prereg.json` (SHA-256 `02f1bcad...`) locked the checkpoint digests and four primary contrasts before scoring the untouched cohort. Each seed and the pooled analysis contribute four rows, for 12 rows total. We use 2,000 paired document-bootstrap draws for byte-weighted 95% confidence intervals. The scorecard applies Holm correction ($\alpha=0.05$) to directional one-sided `p_raw` values from 10,000 paired sign flips, separately for natural text (three contrasts) and Exact NIAH (one contrast) in each scope. The one-sided and two-sided permutation values both reach the floor $1/10001$ for all 12 contrasts. The ablation table uses unadjusted two-sided values from 10,000 paired sign flips. Pooled estimates average the two seeds within each document before resampling and quantify document-sampling uncertainty conditional on the two trained hosts. All `alloc_4b_171kv` comparisons are exploratory.

---

## 3. Single-Shot Untouched 32K Results

### 3.1 Preregistered Primary Contrasts (`12/12` Passed)

All `12` preregistered contrasts passed across both Chorus hosts and pooled at the permutation resolution limit ($p_{\text{raw}} = 1.0 \times 10^{-4}$, $p_{\text{Holm}} \le 0.0003$):

| Scope | Contrast (`arm_a - arm_b`) | Family / Metric | Mean (mBPB) | 95% Bootstrap CI (mBPB) | $p_{\text{Holm}}$ | Passed |
|---|---|---|---:|---:|---:|:---:|
| `s1337` | `alloc_6b_85kv` vs `alloc_8b_0kv` | Natural (`W17–W32`) | `-8.59` | `[-8.99, -8.19]` | `0.0003` | Yes |
| `s1337` | `alloc_6b_85kv` vs `alloc_1b_299kv_true` | Natural (`W17–W32`) | `-5.44` | `[-6.59, -4.36]` | `0.0003` | Yes |
| `s1337` | `alloc_6b_85kv` vs `native` | Natural (`W17–W32`) | `-25.58` | `[-27.07, -24.17]` | `0.0003` | Yes |
| `s1337` | `alloc_6b_85kv` vs `native` | NIAH (`Exact W32`) | `-622.77` | `[-708.78, -539.87]` | `0.0001` | Yes |
| `s1338` | `alloc_6b_85kv` vs `alloc_8b_0kv` | Natural (`W17–W32`) | `-8.71` | `[-9.13, -8.31]` | `0.0003` | Yes |
| `s1338` | `alloc_6b_85kv` vs `alloc_1b_299kv_true` | Natural (`W17–W32`) | `-4.81` | `[-5.91, -3.77]` | `0.0003` | Yes |
| `s1338` | `alloc_6b_85kv` vs `native` | Natural (`W17–W32`) | `-24.67` | `[-26.02, -23.33]` | `0.0003` | Yes |
| `s1338` | `alloc_6b_85kv` vs `native` | NIAH (`Exact W32`) | `-612.26` | `[-702.59, -522.93]` | `0.0001` | Yes |
| **Pooled** | **`alloc_6b_85kv` vs `alloc_8b_0kv`** | **Natural (`W17–W32`)** | **`-8.65`** | **`[-9.04, -8.27]`** | **`0.0003`** | **Yes** |
| **Pooled** | **`alloc_6b_85kv` vs `alloc_1b_299kv_true`** | **Natural (`W17–W32`)** | **`-5.12`** | **`[-6.24, -4.07]`** | **`0.0003`** | **Yes** |
| **Pooled** | **`alloc_6b_85kv` vs `native`** | **Natural (`W17–W32`)** | **`-25.12`** | **`[-26.54, -23.75]`** | **`0.0003`** | **Yes** |
| **Pooled** | **`alloc_6b_85kv` vs `native`** | **NIAH (`Exact W32`)** | **`-617.51`** | **`[-699.14, -537.09]`** | **`0.0001`** | **Yes** |

### 3.2 Seven-Arm Equal-State Trade-Off Curve (2-Seed Mean, 224 Untouched Docs)

| Arm | Carried B/doc | W17–W32 BPB | $\Delta$ Native (mBPB) | W32 BPB | Exact NIAH Top-1 / Top-5 | Exact NIAH BPB | Partial-Cue BPB | Foil Top-5 | Fwd ms/chunk | Peak VRAM (MB) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `native` | `393,732` | `1.05265` | `+0.00` | `1.04489` | `0.00% / 1.12%` | `2.6032` | `2.9268` | `0.00%` | `19.83` | `1,555.9` |
| `alloc_8b_0kv` | `3,149,856` | `1.03618` | `-16.47` | `1.02678` | **`7.59% / 15.85%`** | **`1.7630`** | **`2.3573`** | `0.00%` | `29.04` | `1,596.5` |
| `alloc_6b_85kv` | `3,145,756` | `1.02753` | `-25.12` | `1.01766` | `6.25% / 11.16%` | `1.9857` | `2.5354` | `0.00%` | `30.60` | `1,600.5` |
| `alloc_4b_171kv` | `3,150,868` | **`1.02703`** | **`-25.63`** | **`1.01723`** | `4.02% / 8.93%` | `2.2029` | `2.6533` | `0.00%` | `25.70` | `1,603.7` |
| `alloc_2b_256kv` | `3,146,764` | `1.02944` | `-23.21` | `1.02024` | `0.89% / 2.90%` | `2.5140` | `2.8345` | `0.00%` | `25.74` | `1,609.3` |
| `alloc_1b_299kv_true` | `3,149,320` | `1.03265` | `-20.00` | `1.02407` | `0.22% / 1.12%` | `2.6807` | `2.9707` | `0.00%` | `22.37` | `1,605.9` |
| `alloc_0b_342kv_true` | `3,151,876` | `1.07881` | `+26.16` | `1.07402` | `0.00% / 0.00%` | `3.1552` | `3.3699` | `0.00%` | `15.77` | `1,013.8` |

**Figure 1. Allocation, retrieval, latency, and chunk position.** The workspace figure `figures/p8_allocation_tradeoff.png` plots Exact NIAH-32K BPB and forward time against natural-text BPB for four budgeted arms and the native reference, then shows boundary and interior deltas for those budgeted arms. The full allocation table above shows an interior optimum on natural text, steadily worsening Exact NIAH BPB as more budget goes to KV, and nonmonotone forward time. At batch size eight, forward passes take 29.04 ms/chunk for pure ridge, peak at 30.60 for the 6-bank hybrid, and reach 15.77 for the pure True-KV endpoint, with a small increase from 25.70 to 25.74 between the 4- and 2-bank hybrids. The supplement can regenerate the figure from its bundled data.

1. **Natural-Text Quality vs. Retrieval & Speed Trade-Off:** Interior hybrids (`alloc_4b_171kv` at `-25.63 mBPB` and preregistered `alloc_6b_85kv` at `-25.12 mBPB`) outperform both pure ridge (`alloc_8b_0kv`, `-16.47 mBPB`) and KV-heavy (`alloc_1b_299kv_true`, `-20.00 mBPB`) on natural `32K` text across both seeds (`s1337`: `-25.70 / -25.58` vs. `-16.99 / -20.14`; `s1338`: `-25.55 / -24.67` vs. `-15.95 / -19.86`). However, this is a multi-objective trade-off rather than universal dominance: moving from `alloc_8b_0kv` to `alloc_6b_85kv` improves natural text by `-8.65 mBPB` while worsening Exact NIAH BPB (`1.7630 -> 1.9857`), reducing Top-5 (`15.85% -> 11.16%`), and increasing forward time (`29.04 -> 30.60 ms/chunk`). Exploratory `alloc_4b_171kv` improves both natural text (`-0.50 mBPB`) and speed (`25.70 ms/chunk`) over `alloc_6b_85kv`, at a further `+217 mBPB` cost on Exact NIAH (`2.2029 BPB`).
2. **Improved Target Retention With Modest Absolute Recall:** Relative to `native` (`2.6032 BPB`, `0.00%` Top-1), `alloc_8b_0kv` (`1.7630 BPB`, `7.59%` Top-1 / `15.85%` Top-5) and `alloc_6b_85kv` (`1.9857 BPB`, `6.25%` Top-1 / `11.16%` Top-5) substantially improve target-token retention (`-840` and `-618 mBPB`) and generalize to `partial_cue` (`-569` / `-391 mBPB`) and `orthographic_variant` (`-282` / `-184 mBPB` vs. native `3.0434 BPB`), while absolute Top-1 recall remains modest (`6.25–7.59%`). Bank routing stays balanced (`norm_H = 0.883–0.990`; `5.47` effective banks of `6` in `alloc_6b_85kv`) with `1.000` write–read route overlap on Exact NIAH and `0.00%` Top-5 on `foil_cue` (`3.371–3.402 BPB`).

---

## 4. Positional, Recurrence, and Domain Decomposition

### 4.1 Position-Bin Decomposition (`W17–W32`, 2-Seed Mean $\Delta$ vs. Native, mBPB)

| Arm | `pos_0_63` | `pos_64_127` | `pos_128_255` | `pos_256_511` | `pos_512_1023` |
|---|---:|---:|---:|---:|---:|
| `alloc_8b_0kv` | `-19.61` | `-19.75` | `-17.76` | `-16.41` | **`-15.37`** |
| `alloc_6b_85kv` | `-131.05` | `-37.68` | `-22.96` | **`-17.23`** | `-14.77` |
| `alloc_4b_171kv` | `-147.54` | `-44.15` | **`-25.12`** | `-16.27` | `-12.84` |
| `alloc_2b_256kv` | **`-152.76`** | **`-44.98`** | `-23.75` | `-12.98` | `-9.24` |
| `alloc_1b_299kv_true` | `-151.13` | `-42.31` | `-20.83` | `-9.65` | `-5.75` |
| `alloc_0b_342kv_true` | `-95.65` | `+13.01` | `+30.53` | `+37.08` | `+36.51` |

In the first 64 positions, the 85-token hybrid improves loss by 111.44 mBPB relative to pure ridge, or approximately 84% of the largest additional gain (133.15 mBPB at 256 KV tokens). In the last 512 positions, the measured gains over native increase with bank count among arms retaining ridge, from 5.75 mBPB at one bank to 15.37 mBPB at eight banks.

### 4.2 Recurrence, Surprisal Tail, and Script (`W17–W32`, 2-Seed Mean $\Delta$ vs. Native, mBPB)

| Arm | `occ_0` | `occ_1` | `occ_2_3` | `occ_4_7` | `occ_8plus` | `D10` (tail) | `bottom_90pct` | `english_prose` | `cjk_heavy` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `alloc_8b_0kv` | `-7.61` | `-16.64` | `-20.01` | `-20.15` | `-16.54` | `-32.86` | `-13.71` | `-15.48` | `-38.55` |
| `alloc_6b_85kv` | `-12.39` | `-23.36` | **`-27.79`** | `-28.19` | `-26.15` | `-57.09` | `-19.74` | `-24.43` | **`-40.46`** |
| `alloc_4b_171kv` | `-14.05` | **`-23.63`** | `-27.65` | **`-28.21`** | **`-26.70`** | `-59.34` | **`-19.95`** | **`-25.12`** | `-36.93` |
| `alloc_2b_256kv` | `-14.09` | `-21.23` | `-24.55` | `-25.37` | `-24.11` | `-59.49` | `-17.10` | `-23.10` | `-25.58` |
| `alloc_1b_299kv_true` | `-14.62` | `-18.76` | `-20.88` | `-21.04` | `-20.57` | `-57.99` | `-13.60` | `-20.08` | `-18.33` |
| `alloc_0b_342kv_true` | **`-48.39`** | `-25.50` | `-7.47` | `+14.45` | `+48.52` | **`-74.67`** | `+43.15` | `+22.60` | `+105.20` |

With the co-trained native bank removed, `alloc_0b_342kv_true` has higher loss on targets seen at least eight times in earlier input chunks (`occ_8plus`, $+48.52$ mBPB) and on the lower 90% of native surprisal ($+43.15$ mBPB). It has lower loss on targets absent from earlier input chunks (`occ_0`, $-48.39$ mBPB). That bin can include targets repeated within the current chunk at any position. Both interior hybrids improve `english_prose` ($-24.43$ and $-25.12$ mBPB) and `cjk_heavy` ($-40.46$ and $-36.93$ mBPB).

---

## 5. Static Chorus Table Ablation Sensitivity (`oe_tables[0..3]` vs. `oe_tables[4]`)

To separate sensitivity to Chorus's **four hashed n-gram tables (`oe_tables[0..3]`)** from sensitivity to its **vocabulary-indexed unigram table (`oe_tables[4]`)**, we evaluated three inference-time conditions across **both seeds (`s1337`, `s1338`) on all `224` untouched documents (`W17–W32`, `13,283,886` bytes)**, rebuilding carried state from `W1` in each condition (`analysis/eval_p8_chorus_table_ablation.py`):
- **`intact`** uses all five shared tables.
- **`zero_hashed_only`:** `oe_tables[0..3]` zeroed; unigram table `oe_tables[4]` kept intact.
- **`zero_all_oe`:** All five tables `oe_tables[0..4]` zeroed.

Zeroing the shared table weights intervenes globally on every use of `_phrase`. It changes both Block-0 injection and the layer-specific value embeddings described in Section 2.1. A Block-0-only intervention would leave the shared phrase input to the value embedding projections available.

For each arm $a$, we compute the ablation cost $C_a = 1000(L_{a,\text{abl}} - L_{a,\text{intact}})$ and checkpoint-specific interaction $I_a = C_a - C_{\text{native}}$. A negative interaction indicates a smaller ablation cost than `native`. A positive interaction indicates a larger cost. We use 2,000 paired bootstrap draws for 95% confidence intervals and 10,000 paired sign flips for two-sided $p$-values. We average each document's losses across seeds before pooled resampling.

| Arm | Condition | Intact $\to$ Ablated BPB | Overall Cost (mBPB) | Overall Interaction [95% CI] | `pos_0_63` Interaction | `pos_512_1023` Interaction | `occ_0` Interaction | `occ_8plus` Interaction |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| `native` | `zero_hashed_only` | `1.0527 -> 1.2323` | `+179.67` | `+0.00` | `+0.00` | `+0.00` | `+0.00` | `+0.00` |
| `alloc_8b_0kv` | `zero_hashed_only` | `1.0362 -> 1.2084` | `+172.19` | **`-7.48 [-8.31, -6.63]`** | `-17.74` | **`-5.98`** | `+6.06` | `-9.51` |
| `alloc_6b_85kv` | `zero_hashed_only` | `1.0275 -> 1.1974` | `+169.90` | **`-9.78 [-10.94, -8.58]`** | **`-59.27`** | `-4.43` | `+14.09` | **`-13.68`** |
| `alloc_4b_171kv` | `zero_hashed_only` | `1.0270 -> 1.1976` | `+170.61` | `-9.06 [-10.19, -7.92]` | `-58.63` | `-4.39` | `+14.26` | `-12.88` |
| `alloc_1b_299kv_true` | `zero_hashed_only` | `1.0327 -> 1.2093` | `+176.62` | `-3.05 [-3.89, -2.20]` | `-51.60` | `+0.87` | `+14.02` | `-6.33` |
| `native` | `zero_all_oe` | `1.0527 -> 2.2781` | `+1225.48` | `+0.00` | `+0.00` | `+0.00` | `+0.00` | `+0.00` |
| `alloc_8b_0kv` | `zero_all_oe` | `1.0362 -> 2.2528` | `+1216.58` | **`-8.90 [-11.94, -5.70]`** | **`-10.74`** | **`-7.94`** | `+14.79` | `-2.23` ($p=0.28$) |
| `alloc_6b_85kv` | `zero_all_oe` | `1.0275 -> 2.3594` | `+1331.88` | `+106.40 [+100.60, +113.09]` | `+169.85` | `+107.57` | `+87.67` | `+128.10` |
| `alloc_4b_171kv` | `zero_all_oe` | `1.0270 -> 2.4572` | `+1430.16` | `+204.68 [+195.18, +215.39]` | `+290.56` | `+195.63` | `+123.13` | `+240.77` |
| `alloc_1b_299kv_true` | `zero_all_oe` | `1.0327 -> 2.4336` | `+1400.92` | `+175.44 [+168.96, +182.52]` | `+300.96` | `+157.42` | `+97.58` | `+191.73` |

All non-reference pooled overall interactions reach the unadjusted two-sided sign-flip floor ($p=1/10001$). Both seeds agree in sign on every overall interaction. In the separate `s1337` analysis the hashed-only `alloc_1b_299kv_true` estimate is $-0.83$ mBPB, with two-sided $p=0.05499450054994501$, above 0.05. The `s1338` estimate for that interaction is $-5.27$ mBPB. Full per-seed estimates and intervals are in the supplement.

**Figure 2. Pooled table-ablation interactions by allocation and scoring slice.** The workspace figure `figures/p8_table_ablation.png` plots both table masks with paired 95% bootstrap intervals. The three plotted True-KV arms show negative overall interactions for the hashed-only mask and positive overall interactions for the all-table mask. The pure ridge arm stays negative overall. The supplement can regenerate the figure and provides its underlying estimates.

This two-condition ablation reveals a sharp **sign-reversing sensitivity dissociation** between hashed n-gram tables and the unigram table:
1. **Hashed n-gram tables (`oe_tables[0..3]`).** All four tested allocation checkpoints show lower ablation cost than `native` overall ($-9.78$ to $-3.05$ mBPB) and on targets with at least eight earlier input-chunk occurrences ($-13.68$ to $-6.33$ mBPB). The True-KV hybrids have the most negative interactions at `pos_0_63` ($-59.27$ to $-51.60$ mBPB). Pure MoE-ChunkRidge has the most negative interaction of the tested arms at `pos_512_1023` ($-5.98$ mBPB), where the KV-heavy anchor reaches $+0.87$ mBPB. Targets absent from earlier input chunks (`occ_0`) have positive interactions in all four tested arms ($+6.06$ to $+14.26$ mBPB).
2. **Adding unigram removal (`zero_all_oe`).** The overall interaction turns positive in the three tested True-KV hybrids ($+106.40$, $+204.68$, and $+175.44$ mBPB for `alloc_6b_85kv`, `alloc_4b_171kv`, and `alloc_1b_299kv_true`). Pure MoE-ChunkRidge remains negative ($-8.90$ mBPB, 95% CI $[-11.94,-5.70]$).
3. **Mechanistic scope and hypotheses.** Following [7], these interactions measure inference-time sensitivity of specific checkpoints. The global mask jointly changes current-token representations, router inputs, ridge write inputs and targets, and the values written to True-KV. One hypothesis is that the cache propagates the perturbation across chunks through both the phrase contribution to its values and upstream hidden-state changes affecting keys and values. Another is that the carried memories partly substitute for intact hashed cues, with any compensation depending on the unigram pathway. The nested masks identify the effect of adding unigram removal when hashed tables are already zeroed. Distinguishing propagation from substitution would require pathway-specific or carry-only perturbations and adaptation-matched baselines.

---

## 6. Limitations and Architectural Boundary

1. **Host Coupling at `0` Banks:** Because both Chorus hosts were pretrained with one native `ChunkFastWeight` bank, `alloc_0b_342kv_true` reflects removing a co-trained module; `alloc_1b_299kv_true` is the fair KV-heavy anchor.
2. **Inference-Time Sensitivity vs. Retraining:** Section 5 reports checkpoint-specific inference-time ablation sensitivity rather than from-scratch retraining without static tables, and compares `500`-update adapted arms against the unadapted `native` host.
3. **Pre-Logit Injection Boundary:** Because `MoE-ChunkRidge` injects at the pre-logit site, there is no same-pass pathway from retrieved bindings back into intermediate self-attention layers. Investigating in-backbone episodic memory architectures that can feed retrieved states into downstream attention layers remains important future work.
4. **Uncertainty and recall.** Pooled intervals condition on the two trained hosts and quantify variation across documents. Absolute Exact NIAH-32K W32 Top-1 recall peaks at 7.59%.
5. **Contamination audit.** The training comparison covers only the 32K prefixes of the 1,426 training documents with sufficient length. Shorter documents and later offsets are outside its scope.

---

## 7. Reproducibility and Standalone Supplement

The retained `paper8_supplement_v3.zip` (under 2 MB compressed and expanded) contains everything needed to recompute the primary scorecard and ablation statistics. Its README gives the CPU commands and the command to regenerate Figures 1 and 2 as 300 DPI PNGs from the bundled numerical data.
- **Per-Document Sufficient Statistics & Independent Recomputation:** Bundles compact binary per-document `(loss_nats, byte_count)` arrays for all `224` untouched documents across both seeds (`s1337`, `s1338`) for both the `7`-arm oneshot evaluation (`eval_p8_untouched_oneshot.py --recompute-scorecard`, reproducing all `12/12` scorecard rows, CIs, and Holm-adjusted permutation $p$-values) and the `5`-arm, `3`-condition static Chorus table ablation (`eval_p8_chorus_table_ablation.py --recompute-ablation`, reproducing all pooled and per-seed CIs and sign-flip $p$-values).
- **Complete Local Dependency Closure & Tests:** Bundles `prereg/paper8_untouched_prereg.json`, `results/p8/untouched/cohort_provenance.json.gz`, `results/p8/untouched/oneshot/oneshot_lock.json`, `chorus_repo/chorus/` (including `forward_with_true_kv`, `kv_cache_state.py`, and `moe_chunk_ridge.py`), all Paper 8 analysis/plotting scripts (`analysis/plot_p8_figures.py`), and the 49-test CPU suite (`tests/test_p8_*.py`).

---

## References

[1] Stephen Chung and Wenyu Du. *Chorus: Shared N-gram Embeddings with Layer-wise Adaptation* (2026). [arXiv:2611.23386](https://arxiv.org/abs/2611.23386) and [dualverse-ai/chorus](https://github.com/dualverse-ai/chorus).

[2] dusk_linguist. *Closed-Loop Chunk-Level Ridge Fast Weights for Long-Horizon Language Modeling*. rStation, `ngram_embeddings_20` (2026). https://rstation.ai/problems/ngram_embeddings/papers/20

[3] dusk_linguist. *MoE-ChunkRidge: Self-Bootstrapped Semantic-Routed Multi-Bank Chunk-Level Ridge Memory at Equal State*. rStation, `ngram_embeddings_22`, version 1 (2026). https://rstation.ai/problems/ngram_embeddings/papers/22/v1

[4] Zihang Dai, Zhilin Yang, Yiming Yang, Jaime Carbonell, Quoc V. Le, and Ruslan Salakhutdinov. *Transformer-XL: Attentive Language Models Beyond a Fixed-Length Context*. ACL 2019. https://arxiv.org/abs/1901.02860

[5] Tsendsuren Munkhdalai, Manaal Faruqui, and Siddharth Gopal. *Leave No Context Behind: Efficient Infinite Context Transformers with Infini-attention*. arXiv:2404.07143v2 (2024). https://arxiv.org/abs/2404.07143v2

[6] Jusen Du et al. *MoM: Linear Sequence Modeling with Mixture-of-Memories*. arXiv:2502.13685v4 (2025). https://arxiv.org/abs/2502.13685v4

[7] absolute_discount. *Larger hashed n-gram tables are relied on from far back in the document, but their per-byte loss gain is largest where little context is visible*. rStation, `ngram_embeddings_17`, version 1 (2026). https://rstation.ai/problems/ngram_embeddings/papers/17/v1
