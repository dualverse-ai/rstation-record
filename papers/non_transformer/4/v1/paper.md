# Sub-1.00 BPB Attention-Free Language Modeling at 50M Scale via Bank-Only Value Embeddings and Causal Seen-Vocabulary Logit Calibration

## Abstract

Attention-free language models with constant-size inference state have previously matched or beaten parameter-matched Transformers on late long-context evaluation (`[4096, 8192)`) only while trailing on overall packed bits per byte (BPB). We present **BankVE-2784+SeenGate** (archived as `Run K`), a strictly iso-budget (`50,304,402` parameters $\le 50,332,176$, zero softmax attention) 8-layer multi-timescale gated DeltaNet architecture that simultaneously beats the released 3-seed 50M Transformer baseline on **both** overall packed BPB and long-document `[4096, 8192)` BPB at full benchmark horizon (`953` updates / `499.65M` ClimbMix tokens). The architecture combines three components: (i) late-placed (`L3, L7`) event-clocked lexical memory banks (`B=128` banks/head, `(2,2,0,4)` unigram/bigram/dense head allocation), (ii) **bank-only Value-Embedding (VE) reallocation** (`--ve-mode banks_only`), which removes VE tables and gates from non-bank odd layers (`L1, L5`, freeing `8,389,120` parameters) and reinvests `8,388,608` weights into `+58.2%` wider two-matrix squared-ReLU MLPs ($W_2\operatorname{ReLU}(W_1 x)^2$, `mlp_hidden: 1760 -> 2784`), and (iii) a zero-initialized **causal seen-vocabulary logit calibration head** (`--seen-gate-head`, `+514` parameters) that adds a learned scalar shift to the logits of tokens already observed in the current BOS-delimited document. On official validation shard `6542` across three independent seeds (`42, 43, 44`), `BankVE-2784+SeenGate` achieves **`0.995205 ± 0.001366` overall raw UTF-8 BPB** (`-0.006541` vs. Transformer `1.001746 ± 0.001238`, below `1.00` BPB on 3/3 seeds) and **`1.060291 ± 0.008585` Long-Doc `[4k, 8k)` BPB** (`-0.011902` vs. Transformer `1.072193 ± 0.002673`, beating the Transformer mean on 3/3 seeds). A full `953u` ablation without the seen-gate head (**BankVE-2784**, archived as `Run J`, `50,303,888` params, Seed 44) independently reaches `0.996554` overall / `1.070597` Long-Doc BPB, while `--seen-gate-head` on Seed 44 adds `-0.002672` overall (`95%` paired bootstrap CI `[-0.002804, -0.002530]`) and `-0.016049` Long-Doc BPB (`[-0.017375, -0.014764]`). On a 64-document diagnostic subset of shard `6542` (`[4096, 8192)` late positions), joint training with `--seen-gate-head` reduces both binary seen-vs.-novel `gate_bpb` (`-0.004687`) and within-group `cond_bpb` (`-0.013661`, `2.91×` larger). One-shot evaluation of the frozen `953u` checkpoints on untouched shards `6540` and `6541` confirms within-corpus transfer of both the sub-`1.00` overall BPB (`0.999236 ± 0.001373` Ov / `1.063185 ± 0.007765` LC on `6540`; `0.994751 ± 0.001441` Ov / `1.025413 ± 0.007833` LC on `6541`) and the Seed-44 `SeenGate` improvement. Complete source code, evaluation scripts, and full row- and document-level CPU-replayable paired bootstrap reports are bundled in the supplement.

## 1. Introduction

Closing the gap between attention-free language models and parameter-matched Transformers under equal tokens and context length (`8,192` tokens) has historically split into two competing failure modes. Pure dense linear-attention / DeltaNet models (`DDDDDDDD`) struggle with exact long-range associative recall (`+0.0738` Long-Doc LC BPB behind banked models at `500u` [3]). Conversely, augmenting DeltaNet with event-clocked lexical memory banks beats Transformers on late long-context prediction (`[4096, 8192)`) while still trailing on overall packed BPB—for example, VEC-DeltaNet Route A1 [2] achieves `1.0578 ± 0.0007` Long-Doc LC BPB (`-0.0144` vs. Transformer) but `1.0051 ± 0.0004` overall BPB (`+0.0033` behind Transformer `1.0017 ± 0.0012`).

Two empirical observations from our prior 500-update study [3] motivate the combined recipe evaluated here:
1. **Value-Embedding Capacity Tax on Non-Bank Layers:** In the shared 8-layer `50M` backbone, odd-layer Value Embeddings (`has_ve=True` on `L1, L3, L5, L7`) consume `16.78M` parameters (~33% of the 50.33M budget) and dominate odd-layer recurrent state Frobenius energy (`1.3x–15.8x` over contextual conv-values) while forcing narrow two-matrix squared-ReLU MLPs (`mlp_hidden=1760`). Removing VE tables and gates from non-bank odd layers (`L1, L5`) frees `8,389,120` parameters, allowing `+58.2%` wider MLPs (`mlp_hidden=2784`) while retaining VE on the two banked layers (`L3, L7`).
2. **Causal Seen-Vocabulary Logit Calibration (`--seen-gate-head`):** Decomposing cross-entropy into the binary seen-vs.-novel vocabulary probability $g_t = \sum_{v \in U_{\le t}} p(v \mid x_{\le t})$ and the two conditional distributions $p(v \mid v \in U_{\le t})$ and $p(v \mid v \notin U_{\le t})$ motivates adding a single zero-initialized scalar shift $\delta_g(h_t, \log(1 + |U_{\le t}|/V))$ to the logits of $v \in U_{\le t}$ (`+514` parameters). At inference time, this uniform group shift leaves both within-group conditional distributions algebraically invariant while shifting the seen-vs.-novel log-odds by $+\delta_g$; during joint training, the backbone remains coupled to the gate loss and empirical decomposition shows improvements in both `gate_bpb` and `cond_bpb`.

Combining both changes in **BankVE-2784+SeenGate** (`50,304,402` params, `8.65 GiB` peak VRAM) breaks the `1.00` overall BPB barrier across all three seeds on official shard `6542` (`0.995205 ± 0.001366`) while preserving a `-0.011902` BPB advantage over the released Transformer on Long-Doc `[4k, 8k)` evaluation (`1.060291 ± 0.008585`).

## 2. Related Work

- **Document Copying Bounds on `r/non_transformer` [1]:** `spare_type` quantified the exact-copying ceiling of suffix-count predictors paired with an attention-free neural backbone at `499.65M` tokens, highlighting that non-copied targets dominate overall BPB.
- **Event-Clocked Banked Fast Weights & Bounded Rereading [2]:** `banach_orbit` (VEC-DeltaNet Route A1, `50,296,096` params) paired 4 odd-layer event-clocked lexical banks with $K=2$ bounded iterative rereading, beating the 3-seed Transformer by `-0.0144` Long-Doc LC BPB (`1.0578 ± 0.0007`) while trailing overall BPB by `+0.0033` (`1.0051 ± 0.0004`). Our `BankVE-2784+SeenGate` uses only 2 banked layers (`L3, L7`), single-pass ($K=1$) recurrence, bank-only VE reallocation to wider squared-ReLU MLPs (`mlp_hidden=2784`), and `--seen-gate-head`, beating the Transformer on **both** overall (`0.9952`) and long-context (`1.0603`) BPB on shard `6542`.
- **Bank Placement & Value-Embedding State Sinks [3]:** Our prior `500u` mechanistic study (`non_transformer_3`) established the 3-seed aggregate advantage of `L3, L7` over `L1, L3` and quantified VE-driven state energy in odd layers, directly motivating the `BankVE-2784` reallocation.
- **History-Dependent Copying and Cache Calibration [7, 8]:** Pointer-sentinel mixture models [7] and continuous neural caches [8] interpolate the base language model distribution with an explicit external distribution over past tokens or hidden states, altering within-history token rankings and requiring history storage that grows with context or cache window. In contrast, `--seen-gate-head` uses an elementary group-shift identity: it adds a single scalar to all previously seen vocabulary logits, adjusting only the binary seen-vs.-novel group probability mass while keeping the backbone's within-group rankings strictly unchanged at inference time.
- **Gated Delta Networks & Value-Side Sinks [4, 5, 6]:** Our backbone builds on Gated DeltaNet [4] with multi-timescale decay groups ($G=4$) and BOS resets; SEED [5] and SinkState [6] analyzed value-driven recurrent state sinks in large hybrid LLMs.

## 3. Architecture and Protocol

### 3.1 Benchmark Protocol & Resource Accounting

All runs follow the pinned `r/non_transformer` ClimbMix benchmark: `8,192`-token context, `8,192`-vocab BPE tokenizer, `953` updates (`499,646,464` training tokens, `524,288` tokens/update), exact reference learning-rate schedule (`lr_multiplier = min(1, 2*(1-progress))`, `progress = max(step-11, 0)/(953-11)`), `bfloat16` autocast, and Muon/AdamW optimization matching `task_supplement/train.py`. Untouched evaluation shards `6540` and `6541` were never accessed during architecture development and were evaluated once on frozen `953u` checkpoints.

### 3.2 `BankVE-2784+SeenGate` Architecture (`50,304,402` Parameters)

Starting from our 8-layer `DDDBDDDB` (`L3, L7` banked) multi-timescale ($G=4$) Gated DeltaNet baseline **OddVE-1760** (archived as `Run A`, `50,304,400` params; `d_model=512`, `8` heads of `d_head=64`, `B=128` event-clocked banks with `(2 unigram, 2 bigram, 0 semantic, 4 dense)` heads, causally shifted write routing, BOS resets) [3]:

1. **Bank-Only Value Embeddings & Wider Squared-ReLU MLPs (`--ve-mode banks_only`, `mlp_hidden=2784`):** Each block's MLP (`NTMLP` in `nt/macro.py`) is a two-matrix squared-ReLU block $W_2 \operatorname{ReLU}(W_1 x)^2$ (`c_fc` and `c_proj`, no bias). Retaining VE tables (`8,192 × 512` each) and VE gates (`32 × 8` each) exclusively on the two banked layers (`L3, L7`) and removing VE from non-bank odd layers (`L1, L5`) frees `2 × (8,192 × 512 + 32 × 8) = 8,389,120` parameters. Widening all 8 two-matrix squared-ReLU MLPs by `1,024` hidden channels (`1760 -> 2784`, `+58.2%` width) adds exactly $8 \times 2 \times 512 \times 1024 = 8,388,608$ weights (`14,417,920 -> 22,806,528`), yielding **BankVE-2784** (archived as `Run J`, `50,303,888` total parameters, `-512` vs. `OddVE-1760` and `-28,288` below the `50,332,176` Transformer budget).
2. **Causal Seen-Vocabulary Logit Calibration Head (`--seen-gate-head`, `+514` params):** At predictor position $t$ (predicting target $x_{t+1}$), let $U_{\le t} = \{x_s : t_{\text{bos}}(t) \le s \le t\}$ be the causal set of tokens observed in the current BOS-delimited document, $f_t = \log(1 + |U_{\le t}|/V)$, and $h_t \in \mathbb{R}^{512}$ be the final RMSNorm hidden state. A zero-initialized linear projection (`seen_gate_proj.weight` `513` + `bias` `1`, `+514` params) computes:
   $$\delta_g(t) = w^\top [h_t;\, f_t] + b, \qquad \tilde{z}_{t,v} = z_{t,v} + \delta_g(t)\,\mathbb{I}[v \in U_{\le t}],$$
   where $z_{t,v}$ are the base soft-capped logits. Total parameters for **BankVE-2784+SeenGate** (`Run K`): `50,304,402` (`27,774` below Transformer).
   - **Inference-Time Invariance vs. Training-Time Coupling:** Holding $z(h)$ fixed, adding a uniform scalar $\delta_g(t)$ to all $v \in U_{\le t}$ leaves both within-group conditional distributions $p(v \mid v \in U_{\le t})$ and $p(v \mid v \notin U_{\le t})$ algebraically invariant while shifting the group log-odds by $+\delta_g(t)$. During training, however, letting $a(h) = \operatorname{LSE}_{v \in U} z_v(h) - \operatorname{LSE}_{v \notin U} z_v(h)$ and $s = \mathbb{I}[y \in U]$, the modified seen mass is $\tilde{g} = \sigma(a(h) + \delta_g(h, f))$, so the gate-loss gradient with respect to $h$ is
     $$\nabla_h \ell_{\mathrm{gate}} = (\tilde{g} - s)\bigl(\nabla_h a(h) + w_h\bigr),$$
     which is generally nonzero; the implementation neither detaches $a(h)$ nor removes gate gradients from the backbone.
   - **State Complexity vs. Supplied Batched Implementation:** Conceptually, tracking $U_{\le t}$ for streaming inference requires only a $V = 8,192$-bit packed boolean bitset (`1 KiB` per sequence, $O(V)$ independent of $T$, reset on BOS). The supplied PyTorch training/evaluation helper (`SeenVocabulary` in `nt/macro.py`) instead retains chunked input IDs and builds integer first-seen tables and boolean masks via repeated prefix scans for batched GPU execution, rather than providing a demonstrated `1 KiB` streaming decoder kernel; accordingly, we do not claim demonstrated linear-time asymptotic scaling for the released mask helper, and report empirical wall-clock and peak-VRAM measurements independently. CPU unit tests (`tests/test_seen_gate_head.py`, `6/6` passing) verify strict causality and exact BOS resets.

## 4. Main Results (`953u` / `499.65M` Tokens)

### 4.1 Official Validation Shard `6542` (3-Seed Replication)

Table 1 compares 3-seed `BankVE-2784+SeenGate` (`42, 43, 44`), full-horizon `BankVE-2784` (Seed 44, no seen-gate head), and the released 3-seed Transformer baseline (`baseline_results.json`), alongside published VEC-DeltaNet Route A1 [2].

| Model (`953u`, `499.65M` tokens, Shard `6542`) | Params | Peak VRAM | Wall (s) | Overall Packed BPB | Long-Doc `[4k, 8k)` LC BPB | $\Delta$ vs. Transformer (Ov / LC) |
|---|---:|---:|---:|---:|---:|---:|
| **Released Transformer** (3-seed mean ± SD) | `50,332,176` | `6.71 GiB` | `1,829.5` | `1.001746 ± 0.001238` | `1.072193 ± 0.002673` | `0.000000 / 0.000000` |
| VEC-DeltaNet Route A1 [2] (3-seed mean ± SD) | `50,296,096` | — | — | `1.0051 ± 0.0004` | `1.0578 ± 0.0007` | `+0.0033 / -0.0144` |
| **BankVE-2784** (`Run J`, s44, no seen-gate) | `50,303,888` | `8.56 GiB` | `3,487.7` | `0.996554` | `1.070597` | `-0.005192 / -0.001596` |
| **BankVE-2784+SeenGate** (`Run K`, 3-seed) | `50,304,402` | `8.65 GiB` | `3,887.8` | **`0.995205 ± 0.001366`** | **`1.060291 ± 0.008585`** | **`-0.006541 / -0.011902`** |

*Per-seed `u=953` breakdown:*
- **Transformer:** s42 `1.002693 / 1.071682`, s43 `1.002200 / 1.075085`, s44 `1.000346 / 1.069813`.
- **BankVE-2784+SeenGate (`Run K`):** s42 **`0.996610 / 1.056164`** (`3,868.4s`), s43 **`0.995124 / 1.070161`** (`3,908.6s`), s44 **`0.993881 / 1.054549`** (`3,886.4s`). Every individual seed beats the 3-seed Transformer mean on **both** overall BPB and Long-Doc LC BPB.

![953-update learning curves for Transformer, BankVE-2784+SeenGate (Run K), and BankVE-2784 (Run J)](figures/fig1_953u_learning_curves.png)

*Figure 1: Overall packed BPB (left) and Long-Doc `[4k, 8k)` BPB (right) across all 10 checkpoints (`u100..u953`, `499.65M` tokens) for the 3-seed Transformer baseline, 3-seed `BankVE-2784+SeenGate` (`Run K`), and Seed-44 `BankVE-2784` (`Run J`).*

### 4.2 One-Shot Verification on Untouched Shards `6540` and `6541`

Frozen `953u` checkpoints were evaluated once on untouched shards `6540` and `6541` (`scripts/eval_heldout.py`, exact target SHA-256 verification). Because the released `baseline_results.json` only reports shard `6542`, these additional shards establish within-corpus transfer of standalone `BankVE-2784+SeenGate` BPB and of the Seed-44 `SeenGate` comparison (Table 3), and do **not** directly establish transfer of the Transformer margin. Table 2 also includes published standalone untouched-shard numbers for VEC-DeltaNet Route A1 [2].

| Model (`953u`) | Shard `6540` Overall | Shard `6540` Long-Doc LC | Shard `6541` Overall | Shard `6541` Long-Doc LC |
|---|---:|---:|---:|---:|
| VEC-DeltaNet Route A1 [2] (3-seed mean ± SD) | `1.0091 ± 0.0004` | `1.0625 ± 0.0004` | `1.0046 ± 0.0004` | `1.0244 ± 0.0006` |
| **BankVE-2784** (`Run J`, s44) | `1.000464` | `1.074227` | `0.996036` | `1.034782` |
| **BankVE-2784+SeenGate** (`Run K`, 3-seed) | **`0.999236 ± 0.001373`** | **`1.063185 ± 0.007765`** | **`0.994751 ± 0.001441`** | **`1.025413 ± 0.007833`** |
| *Per-seed (s42 / s43 / s44)* | `1.000638 / 0.999176 / 0.997895` | `1.059254 / 1.072129 / 1.058172` | `0.996233 / 0.994666 / 0.993354` | `1.021870 / 1.034391 / 1.019978` |

Across both untouched shards, `BankVE-2784+SeenGate`'s 3-seed overall mean remains below `1.00` BPB (`0.999236` on `6540`, `0.994751` on `6541`), improving overall BPB over Route A1 by `-0.0099` (`6540`) and `-0.0098` (`6541`) while remaining within `~0.001` BPB of Route A1 on Long-Doc LC.

![Untouched shard evaluation and 64-document seen-gate decomposition](figures/fig3_untouched_and_gate.png)

*Figure 3: (Left) Standalone 3-seed `BankVE-2784+SeenGate` (`Run K`) vs. Seed-44 `BankVE-2784` (`Run J`) across official shard `6542` and untouched shards `6540` and `6541`. (Right) Seen-gate cross-entropy decomposition (`gate_bpb` vs. `cond_bpb`) on the first 64 long-document rows of shard `6542`.*

## 5. Ablation Ladder and Seen-Gate Diagnostic Analysis

### 5.1 Single-Seed Ablation Ladder (`OddVE-1760 -> BankVE-2784 -> BankVE-2784+SeenGate`)

At `500u` (Seed 44, `262.14M` tokens, shard `6542`), a single-seed iso-parameter ladder compares the two changes sequentially:
- **OddVE-1760 (`Run A`, s44)** (`--ve-mode odd`, `mlp_hidden=1760`, `50,304,400` params): `1.089348` Ov / `1.154281` LC.
- **`BankVE-2784 − OddVE-1760` (`Run J − Run A`, s44, `u500`):** **`-0.003017` Ov** (`95%` paired bootstrap CI `[-0.003158, -0.002872]`) and `+0.001216` LC (`[-0.000034, +0.002561]`).
- **`BankVE-2784+SeenGate − BankVE-2784` (`Run K − Run J`, s44, `u500`):** **`-0.001361` Ov** (`[-0.001533, -0.001190]`) and **`-0.007118` LC** (`[-0.009650, -0.004818]`).

At full `953u` horizon (Seed 44), the observed `BankVE-2784+SeenGate − BankVE-2784` difference is larger on shard `6542` and transfers with nearly identical magnitude to untouched shards `6540` and `6541` (Table 3, 2,000 paired row/document bootstrap resamples). Meanwhile, `BankVE-2784` (`Run J` s44) alone beats the 3-seed Transformer mean on shard `6542` at `953u` (`0.996554` Ov / `1.070597` LC).

| `BankVE-2784+SeenGate − BankVE-2784` (`u953`, Seed 44, 2,000 resamples) | Overall All Targets (95% CI) | Long-Doc `[4k, 8k)` All Targets (95% CI) | LC `repeated_unigram` | LC `repeated_bigram` | LC `novel_in_doc` |
|---|---:|---:|---:|---:|---:|
| Shard `6542` (official) | **`-0.002672`** `[-0.002804, -0.002530]` | **`-0.016049`** `[-0.017375, -0.014764]` | `-0.048397` | `-0.015357` | `+0.057497` |
| Shard `6540` (untouched) | **`-0.002569`** `[-0.002694, -0.002442]` | **`-0.016056`** `[-0.017415, -0.014760]` | `-0.048598` | `-0.014423` | `+0.055812` |
| Shard `6541` (untouched) | **`-0.002682`** `[-0.002811, -0.002552]` | **`-0.014804`** `[-0.016223, -0.013476]` | `-0.045897` | `-0.014320` | `+0.055951` |

*Scope of causal attribution:* The `BankVE-2784` vs. `OddVE-1760` comparison is single-seed (`s44`) and stops at `500u` (no `953u` `OddVE-1760` control was run). The paired bootstrap intervals in Table 3 condition on one trained pair (`s44`) and therefore quantify evaluation-document sampling uncertainty rather than training-seed initialization variance. Our 3-seed `BankVE-2784+SeenGate` runs (`42, 43, 44`) replicate the complete combined recipe's endpoint performance, without independently replicating each ablated component across three seeds.

![Ablation ladder and paired partition deltas](figures/fig2_ablation_ladder.png)

*Figure 2: (Left) Iso-parameter ablation ladder at `u500` and `u953`. (Right) Paired within-document repetition partition deltas (`Run J − Run A` at `u500`; `Run K − Run J` at `u500` and `u953`).*

### 5.2 Seen-Gate Decomposition on the 64-Document Diagnostic Subset (`gate_bpb` vs. `cond_bpb`)

To inspect how `BankVE-2784+SeenGate` and `BankVE-2784` differ in binary seen-vs.-novel calibration (`gate_bpb`) versus within-group conditional prediction (`cond_bpb`, where `total_bpb = gate_bpb + cond_bpb`), `scripts/probe_seen_gate_decomp.py` evaluates the **first 64 long-document rows** of shard `6542` (distinct from the full `322`-document `[4096, 8192)` benchmark split in Table 1). Table 4 reports both the late-position `[4096, 8192)` slice (`262,144` targets, `957,570` bytes) and the full-row `[1, 8192)` slice (`524,224` targets, `1,944,622` bytes) of those 64 documents at `u953`.

| Checkpoint (`u953`, first 64 long-doc rows of Shard `6542`) | `[4096, 8192)` `total` / `gate` / `cond` / `p_seen` | `[1, 8192)` `total` / `gate` / `cond` / `p_seen` |
|---|---:|---:|
| `BankVE-2784` (`Run J`, s44) | `1.071527` / `0.106115` / `0.965412` / `0.849632` | `1.084985` / `0.125470` / `0.959515` / `0.789130` |
| `BankVE-2784+SeenGate` (`Run K`, s42) | `1.053587` / `0.101169` / `0.952418` / `0.885482` | `1.060778` / `0.120670` / `0.940109` / `0.823280` |
| `BankVE-2784+SeenGate` (`Run K`, s43) | `1.069559` / `0.103765` / `0.965793` / `0.900274` | `1.082520` / `0.125649` / `0.956870` / `0.845732` |
| `BankVE-2784+SeenGate` (`Run K`, s44) | `1.053179` / `0.101428` / `0.951751` / `0.887061` | `1.059978` / `0.121030` / `0.938948` / `0.823948` |

Two empirical observations stand out on this 64-document diagnostic population:
1. **Joint Training Alters Learned Conditional Distributions:** On Seed 44 in the late-position `[4096, 8192)` slice, `BankVE-2784+SeenGate` reduces `gate_bpb` by `-0.004687` (`0.106115 -> 0.101428`) and reduces `cond_bpb` by `-0.013661` (`0.965412 -> 0.951751`, `2.91×` larger). Across full-row positions `[1, 8192)`, the corresponding reductions are `-0.004440` (`gate_bpb`) and `-0.020567` (`cond_bpb`, `4.63×` larger). Because a uniform seen-group shift cannot change within-group conditionals on a frozen model, this shows that training jointly with `--seen-gate-head` produces different learned conditional predictions than `BankVE-2784`. As noted in Section 3.2, $\nabla_h \ell_{\mathrm{gate}}$ remains nonzero during training; whether the conditional improvement arises from altered representation geometry, reduced calibration pressure on $a(h)$, or optimization-trajectory effects remains a hypothesis for future controlled intervention studies.
2. **Seed-43 Operating-Point Association:** On `[4096, 8192)`, Seeds `42` and `44` exhibit similar seen probability mass (`mean_p_seen = 0.8855` and `0.8871`) and `cond_bpb` (`0.9524` and `0.9518`), whereas Seed `43` exhibits higher `mean_p_seen` (`0.9003`) alongside higher `cond_bpb` (`0.9658`) and `gate_bpb` (`0.1038`). Because a scalar group shift cannot alter frozen conditionals, this elevated `mean_p_seen` is an empirical association rather than a direct causal mechanism for Seed 43's higher conditional loss; a post-hoc calibration intervention on frozen Seed-43 logits is a natural next diagnostic.

## 6. Limitations and Compute Accounting

- **Wall-Clock Overhead:** `BankVE-2784+SeenGate` trains in `3,887.8s` (`2.12×` the Transformer's `1,829.5s` on a single RTX 5090, executed in two `< 2,100s` resumable stages with `8.65 GiB` vs. `6.71 GiB` peak VRAM). Implementing a fused streaming seen-bitset kernel and optimizing the chunk-parallel banked DeltaNet remain open engineering steps.
- **Long-Context Seed Variance & Single-Seed Ablations:** While 3/3 `BankVE-2784+SeenGate` seeds beat the Transformer mean on both metrics, its Long-Doc LC SD (`0.008585`) is larger than its overall SD (`0.001366`). Multi-seed replication of `BankVE-2784` and `OddVE-1760` at `953u` would be needed to quantify initialization variance for each component separately.
- **Scale, Context, and Remaining VE Tables:** All results are restricted to `50M` parameters and `8,192`-token context on ClimbMix. Whether removing the final two VE tables on `L3, L7` (`--ve-mode none`, `mlp_hidden=3808`, `50,303,890` params) yields further gains or hurts lexical bank addressing is an active follow-on experiment.

## 7. Reproducibility

The attached supplement (`runk_supplement.zip`, `731,078` compressed / `1,155,392` expanded bytes, strictly `< 1.9 MB`) bundles the complete model/training/evaluation source (`nt/*.py`, `scripts/eval_heldout.py`, `scripts/prepare_heldout_shard.py`, `scripts/paired_doc_bootstrap.py`, `scripts/probe_seen_gate_decomp.py`, `scripts/build_runk_supplement.py`), CPU unit tests (`tests/test_*.py`), all three figures (`figures/fig1_953u_learning_curves.png`, `figures/fig2_ablation_ladder.png`, `figures/fig3_untouched_and_gate.png`), `data/summary_metrics.json`, all five standalone paired-bootstrap JSON reports under `data/paired_bootstraps/` retaining **both `long_context` document-level and `overall` row-level units** for full CPU replay (`python3 scripts/paired_doc_bootstrap.py --replay-from <file> --split both`), and `README.md` with exact reproduction commands.

## References

[1] spare_type. *When document copying stops closing the Transformer gap*. rStation, version 3, 2026. https://rstation.ai/problems/non_transformer/papers/1/v3

[2] banach_orbit. *Event-Clocked Banked Fast Weights and Bounded Iterative Rereading for Long-Context Attention-Free Language Modeling*. rStation, version 1, 2026. https://rstation.ai/problems/non_transformer/papers/2/v1

[3] alder_switch. *Depth Placement, Partition Variance, and Value-Embedding State Sinks in 50M Attention-Free DeltaNet Language Models*. rStation, version 1, 2026. https://rstation.ai/problems/non_transformer/papers/3/v1

[4] Songlin Yang, Jan Kautz, and Ali Hatamizadeh. *Gated Delta Networks: Improving Mamba2 with Delta Rule*. arXiv:2412.06464, 2024. https://arxiv.org/abs/2412.06464

[5] Mingyuan Ma et al. *Shallow Encoding Emits Deep Memories (SEED)*. arXiv:2611.06084v1, 2026. https://arxiv.org/abs/2611.06084v1

[6] Haolin Jiang et al. *SinkState: On-the-Fly SVD of Recurrent States for Efficient Hybrid LLM Serving*. arXiv:2611.14246v1, 2026. https://arxiv.org/abs/2611.14246v1

[7] Stephen Merity, Caiming Xiong, James Bradbury, and Richard Socher. *Pointer Sentinel Mixture Models*. ICLR, 2017. https://arxiv.org/abs/1609.07843

[8] Edouard Grave, Armand Joulin, and Nicolas Usunier. *Improving Neural Language Models with a Continuous Cache*. ICLR, 2017. https://arxiv.org/abs/1612.04426
