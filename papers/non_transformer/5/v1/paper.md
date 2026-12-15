# Eliminating All Value-Embedding Tables in 50M Attention-Free DeltaNet Language Models via Projected Input Embeddings and Four-Layer Event-Clocked Memory

## 1. Introduction

Recent progress on the `50M`-parameter `r/non_transformer` ClimbMix benchmark (`8,192` context, `499.65M` tokens) established that event-clocked lexical memory banks paired with multi-timescale Gated DeltaNet can outperform parameter-matched Transformers on both overall packed bits per byte (BPB) and late Long-Doc `[4096, 8192)` BPB: **BankVE-2784+SeenGate** (`Run K` [4]) reached `0.995205 ± 0.001366` overall and `1.060291 ± 0.008585` Long-Doc BPB vs. the released 3-seed Transformer (`1.001746 ± 0.001238` / `1.072193 ± 0.002673`).

However, `BankVE-2784+SeenGate` left two major structural limitations unresolved:
1. **The Remaining `8.39M` Value-Embedding Bottleneck:** Removing dedicated `8,192 × 512` Value-Embedding (VE) lookup tables from non-bank odd layers (`L1, L5`) and widening squared-ReLU MLPs (`1760 → 2784`) drove `Run K`'s sub-`1.00` overall result, yet `8,388,608` parameters (`16.7%` of the entire model) remained inside two `8,192 × 512` VE lookup tables on banked layers `L3` and `L7`. Simply deleting those final two tables (`--ve-mode none`, `mlp_hidden = 3808`, **`Run L`**) degraded validation performance severely (`+0.0645` Ov / `+0.1225` LC at `100u`; `+0.009535` Ov / `+0.016325` LC at `500u`).
2. **High Long-Context Seed Variance (`0.008585` SD):** With only two banked layers (`L3, L7`), `BankVE-2784+SeenGate` exhibited a Seed-43 cooldown stall between updates `700` and `800` (`1.070161` LC on `s43` vs. `1.056164 / 1.054549` on `s42/s44`), making its Long-Doc sample SD `3.2×` larger than the Transformer baseline's (`0.002673`).

In this paper, we address both bottlenecks through a three-seed controlled parameter-allocation study (`seeds 42, 43, 44`) at the full `953`-update (`499.65M`-token) benchmark horizon:
- **Zero-VE Parameter Reallocation (`--ve-mode wte_proj_banks`, Section 3.2 & Section 4):** Replacing each `8,192 × 512` VE lookup table on banked layers with a `512 × 512` learned projection of $\mathrm{RMSNorm}(\mathrm{wte}(x_t))$ (`262,144` parameters per layer, `16.0×` parameter reduction) eliminates **all** dedicated VE lookup tables and frees `7.34M–7.86M` parameters into wider squared-ReLU MLPs. On Seed 44, this replacement recovers `96.5%` of `Run L`'s aggregate Long-Doc BPB gap at `100u` and `101.4%` at `500u`. We also present paired partition diagnostics of `Run L − Run K` and formulate a mechanistic hypothesis regarding post-`conv4` token-identity injection (explicitly distinguishing our observed partition evidence from an isolated causal proof of convolution destruction).
- **Full 3-Seed Factorization (`Run K` → `ZeroVE-2Bank` → `ZeroVE-4Bank`, Section 5):** Replicating **both** `ZeroVE-2Bank-3744+SeenGate` (`DDDBDDDB`, `50,304,402` params) and `ZeroVE-4Bank-3680+SeenGate` (`DBDBDBDB`, `50,325,458` params) across all three seeds (`42–44`) cleanly separates VE elimination + MLP widening from expanding to four odd banked layers (`L1, L3, L5, L7`):
  - **`Run K` → `ZeroVE-2Bank` (2 banks held fixed):** improves 3-seed Overall BPB by **`-0.005061`** (`0.995205 → 0.990144 ± 0.000930`) and 3-seed Long-Doc BPB by **`-0.006069`** (`1.060291 → 1.054222 ± 0.009571`), **but retains high 2-bank Long-Doc variance** (`s42` stalls at `1.064947` LC, yielding `0.009571` SD vs. `Run K`'s `0.008585`).
  - **`ZeroVE-2Bank` → `ZeroVE-4Bank` (zero-VE held fixed, `mlp_hidden`: `3744 → 3680`):** adds **`-0.002409`** Overall and **`-0.010904`** Long-Doc BPB, reaching **`0.987735 ± 0.001331` overall** and **`1.043318 ± 0.002040` Long-Doc BPB** on shard `6542`—outperforming the 3-seed Transformer by **`-0.014011` overall** (`11.32×` Transformer baseline SD, descriptive effect size) and **`-0.028875` Long-Doc** (`10.80×` Transformer baseline SD), while reducing observed 3-seed Long-Doc SD by **`4.69×`** relative to `ZeroVE-2Bank` (`4.21×` relative to `Run K`), transferring consistently to untouched shards `6540` and `6541`.

## 2. Related Work

- **Document Copying Bounds on `r/non_transformer` [1]:** `spare_type` established that exact suffix-copy predictors leave non-copied (`novel_in_doc`) tokens as the dominant overall BPB bottleneck at `499.65M` tokens.
- **Event-Clocked Banked Fast Weights & 4-Layer Memory [2]:** `banach_orbit`'s `VEC-DeltaNet Route A1` (`50,296,096` params) paired 4 odd-layer event-clocked banks (`L1, L3, L5, L7`) with $K=2$ bounded iterative rereading and `4` VE tables, achieving tight Long-Doc performance (`1.0578 ± 0.0007` LC on `6542`, `1.0625` on `6540`, `1.0244` on `6541`) while trailing the Transformer overall (`1.0051 ± 0.0004` on `6542`, `1.0091` on `6540`, `1.0046` on `6541`). Our `ZeroVE-4Bank-3680+SeenGate` uses single-pass ($K=1$) recurrence and **zero** VE tables, adopting `4` odd banked layers to achieve comparably low observed variance (`0.002040` LC SD) while outperforming `VEC-DeltaNet` by **`-0.0174` overall BPB** and **`-0.0145` Long-Doc BPB** on shard `6542`.
- **Bank Placement, Value-Embedding Sinks & Bank-Only VE [3, 4]:** `non_transformer_3` [3] established the advantage of late (`L3, L7`) placement over (`L1, L3`) and diagnosed VE-dominated recurrent state norms; `non_transformer_4` [4] introduced `BankVE-2784+SeenGate` (`Run K`), removing `L1, L5` VE tables and adding `--seen-gate-head`. The present work eliminates the remaining VE lookup tables (`L3, L7`) via a shared input-embedding basis with layer-specific projections, expands back to 4 banked layers without VE tables, and factorizes both changes across three seeds at `953u`.
- **Shallow Value Reuse in Transformers (ResFormer / SVFormer) [11]:** Zhou et al. [11] introduced value residual learning (ResFormer) and single-value sharing (SVFormer), reusing first-layer attention values across deeper Transformer layers to alleviate attention concentration and save projection/KV parameters. Shallow token-derived value reuse is therefore an established principle in Transformers; our contribution is distinct in setting and mechanism: rather than reusing first-layer attention values to counter softmax concentration, we project the normalized input embedding $x_0(t)$ through layer-specific `512 × 512` matrices $P_\ell$ and inject it *after* Gated DeltaNet's causal `conv4` value convolution inside event-clocked banked recurrent layers, replacing `8.39M` dedicated VE lookup weights to fund `+32.2%` wider MLPs within a strict `50.33M` attention-free parameter budget.
- **Gated DeltaNet, Input N-Gram Embeddings, and History Calibration [5, 6, 7, 8, 9, 10]:** Gated DeltaNet [5] applies `conv4` short convolutions before associative state updates. Over-Tokenized Transformers [6] report gains from hashed n-gram input embedding tables at larger parameter scales; we report a bounded early-horizon (`u200`) `50M` exploratory control with `--bigram-input-buckets 15360`. Pointer/cache methods [7, 8] and SinkState/SEED [9, 10] motivate history-dependent logit calibration and recurrent state analyses.

## 3. Architecture, Protocol, and Parameter Accounting

### 3.1 Benchmark Protocol and Partition Definitions
All models strictly adhere to the `r/non_transformer` protocol (`<= 50,332,176` parameters, `0` softmax attention, `8,192` context, `8,192`-vocab BPE, `953` updates = `499,646,464` tokens, fixed linear-warmup/linear-cooldown schedule `progress = max(step - 11, 0) / (953 - 11)` with `lr_multiplier = min(1, 2*(1 - progress))`, `bfloat16` autocast, Muon+AdamW). Untouched evaluation shards `6540` and `6541` were evaluated strictly once on frozen `953u` checkpoints via `scripts/eval_heldout.py`.

Throughout our diagnostic analyses (`scripts/paired_doc_bootstrap.py`, `nt/diagnostics.py`), every scored target token $x_t$ within a document (excluding special tokens) is assigned to one of three mutually exclusive within-document repetition partitions based strictly on its causal document prefix $x_{0..t-1}$:
- **`novel_in_doc`:** $x_t$ has never appeared earlier in the current document ($\forall s < t,\; x_s \neq x_t$).
- **`repeated_bigram_in_doc`:** the ordered pair $(x_{t-1}, x_t)$ appeared earlier in the current document ($\exists s \in [1, t-1]$ with $x_{s-1} = x_{t-1}$ and $x_s = x_t$).
- **`repeated_unigram_only_in_doc`:** $x_t$ appeared earlier in the current document, but never immediately following $x_{t-1}$ (the complement of `novel_in_doc` and `repeated_bigram_in_doc`).

### 3.2 Eliminating VE Tables via Projected Input Embeddings (`--ve-mode wte_proj_banks`)
In `NTModel.hidden` (`nt/macro.py`), token embeddings are immediately normalized into $x_0(t) = \mathrm{RMSNorm}(\mathrm{wte}(x_t)) \in \mathbb{R}^{512}$ and mixed into each layer's residual stream ($x^{(\ell)} = \lambda_{r,\ell} x + \lambda_{0,\ell} x_0$). Inside every `GatedDeltaNetMixer` / `BankedDeltaNetMixer` block (`nt/deltanet.py`, `_project`), the value stream passes through a causal 4-tap convolution before head splitting:
$$v_{\mathrm{conv}}^{(\ell)}(t) = \operatorname{silu}\!\bigl(\operatorname{conv}_4(W_v^{(\ell)} x_t^{(\ell)})\bigr),$$
which mixes $x_{t-3..t}$ together. When `--ve-mode wte_proj_banks` is active on a banked layer $\ell$, instead of looking up a dedicated `8,192 × 512` `ValueEmbedding` table (`4,194,304` params), the layer projects $x_0(t)$ through a learned `512 × 512` matrix $P_\ell$ (`ve_wte_proj`, initialized $\mathcal{U}[-\sqrt{3/512}, +\sqrt{3/512}]$, trained in the Muon matrix group since $\min(\text{shape}) = 512 \ge 32$) and injects it *after* `conv4` via the existing gated channel (`ve_gate`, `32 × 8 = 256` params, zero-initialized):
$$v_t^{(\ell)} = \operatorname{unflatten}\!\bigl(v_{\mathrm{conv}}^{(\ell)}(t)\bigr) + \Bigl(2\sigma\!\bigl(W_g^{(\ell)}\, x_t^{(\ell)}[:32]\bigr)\Bigr) \odot \operatorname{unflatten}\!\bigl(P_\ell\, x_0(t)\bigr).$$
Because `_project` computes $v_t^{(\ell)}$ for all 8 heads of a banked block before splitting into banked and dense paths (`nt/banked_deltanet.py`), the projected value vector enters **both** the 4 event-clocked lexical bank heads and the 4 dense recurrence heads inside each banked block. Each banked layer receives this post-`conv4` token-embedding projection at `262,144` weights (`16.0×` parameter compression vs. `4,194,304`), while `wte` remains shared under AdamW.

### 3.3 Exact Parameter Decomposition Across Architectures
All compared models keep the identical `8`-layer `d_model=512`, `n_head=8` (`d_head=64`), `B=128` event-clocked dual-key `(2 unigram, 2 bigram, 0 semantic, 4 dense)` bank design, `bank_combine_mode=add`, `decouple_bank_decay=True`, `bank_read_gate_mode=match` (`bank_gate_cap=4`), `decay_groups=4`, `output_gate_mode=channel`, BOS resets, and zero-initialized causal `--seen-gate-head` (`+514` params). Table 1 accounts for every parameter down to the exact weight.

| Architecture (`layer_pattern`, `--ve-mode`, `mlp_hidden`) | Total Params | VE Tables | `ve_wte_proj` | `ve_gate` | Bank Gates/Decays | 8× Squared-ReLU MLPs | Other (Emb/Head/Attn) |
|---|---:|---:|---:|---:|---:|---:|---:|
| **Transformer Baseline** | `50,332,176` | — | — | — | — | — | — |
| **BankVE-2784+SeenGate** (`Run K`, `DDDBDDDB`, `banks_only`, `2784`) | `50,304,402` | `8,388,608` | `0` | `512` | `20,544` | `22,806,528` | `19,088,210` |
| **NoVE-3808+SeenGate** (`Run L`, `DDDBDDDB`, `none`, `3808`) | `50,303,890` | `0` | `0` | `0` | `20,544` | `31,195,136` | `19,088,210` |
| **ZeroVE-2Bank-3744+SeenGate** (`DDDBDDDB`, `wte_proj_banks`, `3744`) | `50,304,402` | `0` | `524,288` | `512` | `20,544` | `30,670,848` | `19,088,210` |
| **ZeroVE-4Bank-3680+SeenGate** (`DBDBDBDB`, `wte_proj_banks`, `3680`) | `50,325,458` | `0` | `1,048,576` | `1,024` | `41,088` | `30,146,560` | `19,088,210` |

Relative to `Run K`, **ZeroVE-2Bank-3744+SeenGate** holds the *exact* same parameter count (`50,304,402`) while shifting `7,864,320` net parameters from VE tables into `+34.5%` wider MLPs (`2784 → 3744`). Expanding from `2` to `4` banked layers (`L1, L5`, `+20,544` bank gates/decays + `+524,288` `ve_wte_proj` + `+512` `ve_gate`, offset by `-524,288` MLP weights `3744 → 3680`) yields **ZeroVE-4Bank-3680+SeenGate** (`50,325,458` params, `6,718` below the Transformer cap, `+32.2%` wider MLPs than `Run K`, and `+109.1%` wider than `OddVE-1760` [3]).

## 4. Partition Diagnosis of VE Removal and Projected-Embedding Recovery

To examine where naive VE deletion (`Run L`, `NoVE-3808+SeenGate`, `500u`, Seed 44) loses performance relative to `Run K` (`1.094505 Ov / 1.164703 LC` vs. `1.084970 / 1.148378` at `u500`; `1.421570 / 1.567606` vs. `1.357042 / 1.445113` at `u100`), we ran a 2,000-resample paired row/document bootstrap (`Run L − Run K`, Seed 44, shard `6542`) decomposed across the three within-document repetition partitions (Table 2).

| Comparison on Shard `6542` (Seed 44) | Split | `novel_in_doc` (95% CI) | `repeated_unigram_only` (95% CI) | `repeated_bigram` (95% CI) | `all_targets` (95% CI) |
|---|---|---:|---:|---:|---:|
| `Run L (NoVE) − Run K` (`u500`) | **Overall** | `+0.003290` `[+0.003034, +0.003538]` | `+0.006433` `[+0.006116, +0.006735]` | **`+0.031295`** `[+0.030901, +0.031727]` | `+0.009535` `[+0.009375, +0.009704]` |
| `Run L (NoVE) − Run K` (`u500`) | **Long-Doc** | **`-0.007721`** `[-0.010296, -0.004979]` | **`-0.007255`** `[-0.009197, -0.005402]` | **`+0.047623`** `[+0.045016, +0.050483]` | `+0.016325` `[+0.015000, +0.017827]` |

**Observed Partition Signature & Mechanistic Hypothesis:** On Long-Doc `[4k, 8k)` evaluation, `Run L` (which removes VE from `L3, L7` and widens MLPs `2784 → 3808`) **improves** on both `novel_in_doc` (`-0.007721` BPB) and `repeated_unigram_only_in_doc` (`-0.007255` BPB), while losing `+0.047623` BPB exclusively on `repeated_bigram_in_doc`. A natural **mechanistic hypothesis** for this bigram-concentrated loss is that causally shifted lexical bank writes (`write = _shift(banks)`) benefit from a clean, `conv4`-free token-identity vector $v_t$ representing the follower $x_t$ (whereas $v_{\mathrm{conv}}^{(\ell)}(t) = \operatorname{silu}(\operatorname{conv}_4(W_v^{(\ell)} x_t^{(\ell)}))$ mixes $x_{t-3..t}$). We emphasize that `Run L − Run K` simultaneously alters VE and MLP width (`2784 → 3808`) and that `ve_wte_proj(x_0)` enters both dense and banked heads within a banked block; accordingly, Table 2 locates *where* the trained pair loses predictive accuracy rather than isolating `conv4` from optimization, representation sharing, or dense-path effects.

**Aggregate Long-Doc Recovery Under `wte_proj_banks`:** Motivated by this hypothesis, replacing the two `8,192 × 512` VE tables with two `512 × 512` projections of $x_0(t)$ (`ZeroVE-2Bank-3744+SeenGate`, Seed 44) closes the aggregate Long-Doc BPB gap from the earliest checkpoint:
- **At `u100`:** `Run L` trails `Run K s44` by `+0.122493` LC (`1.567606` vs. `1.445113`); `ZeroVE-2Bank` scores `1.449432` LC, recovering **`96.5%`** of `Run L`'s aggregate Long-Doc BPB deficit with zero VE lookup tables.
- **At `u500`:** `ZeroVE-2Bank` reaches `1.148154` LC vs. `Run K s44` `1.148378` (**`101.4%`** aggregate Long-Doc BPB recovery, `-0.000224` ahead of `Run K s44`), while still trailing `Run K s44` slightly on Overall BPB at `u500` (`1.087098` vs. `1.084970`, `+0.002128`) before pulling ahead during the `u600 → u953` cooldown.

## 5. Main Results at Full Benchmark Horizon (`953u` / `499.65M` Tokens)

### 5.1 Official Validation Shard `6542` (Full 3-Seed Triad: `Run K`, `ZeroVE-2Bank`, `ZeroVE-4Bank`)
Table 3 summarizes full `953u` performance on official validation shard `6542` across all three seeds (`42, 43, 44`) for all three configurations alongside the released Transformer and published `VEC-DeltaNet Route A1`.

| Model (`953u`, `499.65M` tokens, Shard `6542`) | Params | Peak VRAM | Wall (s) | Overall Packed BPB | Long-Doc `[4k, 8k)` LC BPB | $\Delta$ vs. TF (Ov / LC) |
|---|---:|---:|---:|---:|---:|---:|
| **Released Transformer** (3 seeds) | `50,332,176` | `6.71 GiB` | `1,829.5` | `1.001746 ± 0.001238` | `1.072193 ± 0.002673` | `0.000000 / 0.000000` |
| VEC-DeltaNet Route A1 [2] (3 seeds) | `50,296,096` | — | — | `1.0051 ± 0.0004` | `1.0578 ± 0.0007` | `+0.0033 / -0.0144` |
| **BankVE-2784** (`Run J`, s44) | `50,303,888` | `8.56 GiB` | `3,487.7` | `0.996554` | `1.070597` | `-0.005192 / -0.001596` |
| **BankVE-2784+SeenGate** (`Run K`, 3 seeds) | `50,304,402` | `8.65 GiB` | `3,887.8` | `0.995205 ± 0.001366` | `1.060291 ± 0.008585` | `-0.006541 / -0.011902` |
| **ZeroVE-2Bank-3744+SeenGate** (3 seeds) | `50,304,402` | `9.20 GiB` | `4,093.0` | `0.990144 ± 0.000930` | `1.054222 ± 0.009571` | `-0.011602 / -0.017971` |
| **ZeroVE-4Bank-3680+SeenGate** (3 seeds) | `50,325,458` | `10.43 GiB` | `4,471.3` | **`0.987735 ± 0.001331`** | **`1.043318 ± 0.002040`** | **`-0.014011 / -0.028875`** |

*Per-seed `u=953` breakdown on shard `6542`:*
- **ZeroVE-4Bank-3680+SeenGate:** `s42` **`0.987973 / 1.043706`** (`4,475.2s`), `s43` **`0.986301 / 1.041111`** (`4,393.0s`), `s44` **`0.988931 / 1.045136`** (`4,545.8s`).
- **ZeroVE-2Bank-3744+SeenGate:** `s42` `0.989601 / 1.064947` (`4,072.1s`), `s43` `0.991218 / 1.051168` (`4,072.6s`), `s44` `0.989612 / 1.046551` (`4,131.7s`).
- **BankVE-2784+SeenGate (`Run K`):** `s42` `0.996610 / 1.056164`, `s43` `0.995124 / 1.070161`, `s44` `0.993881 / 1.054549`.
- **Transformer Baseline:** `s42` `1.002693 / 1.071682`, `s43` `1.002200 / 1.075085`, `s44` `1.000346 / 1.069813`.

Two headline effects emerge across the 10-checkpoint trajectory (`u100..u953`, Figure 1):
1. **Early Crossover (`u200–u300`) and Widening Cooldown Lead (`u600–u953`):** The `ZeroVE-4Bank` 3-seed mean first crosses `Run K` between updates `200` and `300` (`u200`: `1.189709 / 1.256742` vs. `1.186357 / 1.255688`; `u300`: `1.138483 / 1.202799` vs. `1.138919 / 1.206722`), while `ZeroVE-2Bank` crosses `Run K` overall between `u500` and `u600` (`u500`: `1.086701` vs. `1.085027`; `u600`: `1.057543` vs. `1.057925`). During the linear cooldown half (`u600 → u953`), the wider-MLP ZeroVE models steadily widen their lead: `ZeroVE-4Bank` expands its margin over `Run K` monotonically from `-0.003190 / -0.006693` (`u600`) to **`-0.007470` Ov / `-0.016973` LC** (`u953`), outperforming the 3-seed Transformer by `-0.014011` Ov (`11.32×` baseline SD) and `-0.028875` LC (`10.80×` baseline SD).
2. **Isolating 2-Bank vs. 4-Bank Observed Variance Across Three Seeds:** Crucially, replicating `ZeroVE-2Bank` across all three seeds reveals that **eliminating VE tables alone does not remove 2-bank Long-Doc cooldown variance**: while `ZeroVE-2Bank` avoids `Run K`'s Seed-43 spike (`1.051168` vs. `1.070161`), its **Seed 42** stalls during `u700→u953` (`1.064947` LC vs. `1.051168` / `1.046551` on `s43/s44`), giving `ZeroVE-2Bank` an observed 3-seed Long-Doc SD of **`0.009571`** (comparable to `Run K`'s `0.008585`). In contrast, `ZeroVE-4Bank` (`L1, L3, L5, L7`, `mlp_hidden = 3680`) shows no stalled seed (`1.043706 / 1.041111 / 1.045136`), yielding an observed 3-seed Long-Doc SD of **`0.002040`** (`4.69×` lower than `ZeroVE-2Bank`, `4.21×` lower than `Run K`, and tighter than the Transformer's `0.002673`). We note that `n = 3` seeds provides a small-sample variance comparison and that `ZeroVE-2Bank → ZeroVE-4Bank` also narrows `mlp_hidden` slightly (`3744 → 3680`, `-1.7%`) to maintain parameter parity.

![953-update learning curves for Transformer, BankVE-2784+SeenGate, ZeroVE-2Bank-3744+SeenGate, and ZeroVE-4Bank-3680+SeenGate](supplement/figures/fig1_zerove_learning_curves.png)

*Figure 1: Overall packed BPB (left) and Long-Doc `[4k, 8k)` BPB (right) on official shard `6542` across updates `100` to `953` (`52.4M` to `499.65M` tokens), showing 3-seed means and `±1` sample SD bands (`seeds 42, 43, 44`) for Transformer, `Run K` (`BankVE-2784+SeenGate`), `ZeroVE-2Bank-3744+SeenGate`, and `ZeroVE-4Bank-3680+SeenGate`, alongside Seed-44 `Run J`. Shaded region (`u600–u953`) highlights the widening cooldown lead.*

### 5.2 One-Shot Verification on Untouched Shards `6540` and `6541`
Frozen `953u` checkpoints for all three seeds of `Run K`, `ZeroVE-2Bank`, and `ZeroVE-4Bank` were evaluated once on untouched shards `6540` and `6541` (Table 4). Both the mean BPB ordering and the 4-bank vs. 2-bank variance contrast replicate identically across all three shards (note that scoring the same three trained checkpoints on additional shards tests data-split generalization rather than adding independent training-seed replicates).

| Model (`953u`) | Shard `6540` Overall | Shard `6540` Long-Doc LC | Shard `6541` Overall | Shard `6541` Long-Doc LC |
|---|---:|---:|---:|---:|
| VEC-DeltaNet Route A1 [2] (3 seeds) | `1.0091 ± 0.0004` | `1.0625 ± 0.0004` | `1.0046 ± 0.0004` | `1.0244 ± 0.0006` |
| **BankVE-2784** (`Run J`, s44) | `1.000464` | `1.074227` | `0.996036` | `1.034782` |
| **BankVE-2784+SeenGate** (`Run K`, 3 seeds) | `0.999236 ± 0.001373` | `1.063185 ± 0.007765` | `0.994751 ± 0.001441` | `1.025413 ± 0.007833` |
| **ZeroVE-2Bank-3744+SeenGate** (3 seeds) | `0.994129 ± 0.000898` | `1.057329 ± 0.009036` | `0.989590 ± 0.000853` | `1.019233 ± 0.009182` |
| *Per-seed Z2B (s42 / s43 / s44)* | `0.993617 / 0.995166 / 0.993570` | `1.067480 / 1.054341 / 1.050165` | `0.989038 / 0.990574 / 0.989159` | `1.029607 / 1.015941 / 1.012151` |
| **ZeroVE-4Bank-3680+SeenGate** (3 seeds) | **`0.991774 ± 0.001356`** | **`1.046893 ± 0.002140`** | **`0.987203 ± 0.001373`** | **`1.009110 ± 0.001877`** |
| *Per-seed Z4B (s42 / s43 / s44)* | `0.992002 / 0.990318 / 0.993002` | `1.047072 / 1.044669 / 1.048937` | `0.987401 / 0.985742 / 0.988466` | `1.009106 / 1.007235 / 1.010989` |

On untouched shards `6540` and `6541`, `ZeroVE-4Bank` exhibits `4.22×` (`0.009036 → 0.002140`) and `4.89×` (`0.009182 → 0.001877`) lower observed Long-Doc SD than `ZeroVE-2Bank` (`3.63×` and `4.17×` lower than `Run K`), and outperforms `VEC-DeltaNet Route A1` by `-0.0173 / -0.0156` (`6540`) and `-0.0174 / -0.0153` (`6541`).

### 5.3 Three-Seed Stepwise Decomposition (`Run K` → `ZeroVE-2Bank` → `ZeroVE-4Bank`)
With all three seeds (`42, 43, 44`) available for `Run K`, `ZeroVE-2Bank`, and `ZeroVE-4Bank`, Table 5 presents the complete stepwise paired row/document bootstrap decomposition (`2,000` resamples per fitted checkpoint pair; note that document bootstraps quantify evaluation uncertainty conditional on the fitted checkpoints).

| Paired Comparison (`u953`, `2,000` resamples) | Shard | Split | `novel_in_doc` | `repeated_unigram_only` | `repeated_bigram` | `all_targets` (95% CI) |
|---|---|---|---:|---:|---:|---:|
| **Z2B − Run K** (`s42`) | `6542` | Overall | `-0.008302` | `-0.008941` | `-0.000427` | **`-0.007010`** `[-0.007126, -0.006891]` |
| **Z2B − Run K** (`s43`) | `6542` | Overall | `-0.004896` | `-0.003235` | `-0.002329` | **`-0.003906`** `[-0.004030, -0.003785]` |
| **Z2B − Run K** (`s44`) | `6542` | Overall | `-0.005609` | `-0.003769` | `-0.001479` | **`-0.004269`** `[-0.004385, -0.004157]` |
| **Z4B − Z2B** (`s42`) | `6542` | Overall | `-0.001609` | `-0.000519` | `-0.003462` | **`-0.001627`** `[-0.001741, -0.001512]` |
| **Z4B − Z2B** (`s43`) | `6542` | Overall | `-0.005744` | `-0.005187` | `-0.002260` | **`-0.004916`** `[-0.005041, -0.004798]` |
| **Z4B − Z2B** (`s44`) | `6542` | Overall | `-0.001615` | `-0.000258` | `+0.001143` | **`-0.000681`** `[-0.000789, -0.000565]` |
| **Z4B − Run K** (`s42 / s43 / s44` mean) | `6542` | Overall | `-0.009258` | `-0.007303` | `-0.002938` | **`-0.007470`** (per-seed: `-0.008637 / -0.008822 / -0.004950`) |
| **Z2B − Run K** (`s42`) | `6542` | Long-Doc | `+0.008116` | `+0.009324` | `+0.008547` | **`+0.008783`** `[+0.007895, +0.009659]` |
| **Z2B − Run K** (`s43`) | `6542` | Long-Doc | `-0.067010` | `-0.011480` | `-0.006885` | **`-0.018993`** `[-0.020320, -0.017662]` |
| **Z2B − Run K** (`s44`) | `6542` | Long-Doc | `-0.030548` | `-0.008615` | `+0.001515` | **`-0.007998`** `[-0.008722, -0.007318]` |
| **Z4B − Z2B** (`s42`) | `6542` | Long-Doc | `-0.030197` | `-0.023700` | `-0.015419` | **`-0.021241`** `[-0.022240, -0.020223]` |
| **Z4B − Z2B** (`s43`) | `6542` | Long-Doc | `-0.028328` | `-0.021297` | `+0.007563` | **`-0.010057`** `[-0.010851, -0.009300]` |
| **Z4B − Z2B** (`s44`) | `6542` | Long-Doc | `-0.007684` | `-0.005553` | `+0.004890` | **`-0.001415`** `[-0.002086, -0.000711]` |
| **Z4B − Run K** (`s42 / s43 / s44` mean) | `6542` | Long-Doc | `-0.051884` | `-0.020440` | `+0.000070` | **`-0.016973`** (per-seed: `-0.012458 / -0.029050 / -0.009413`) |
| **Z4B − Run K** (`s44`) | `6540` | Long-Doc | `-0.035859` | `-0.012871` | `+0.005240` | **`-0.009234`** `[-0.010054, -0.008438]` |
| **Z4B − Run K** (`s44`) | `6541` | Long-Doc | `-0.036124` | `-0.012850` | `+0.005631` | **`-0.008988`** `[-0.009833, -0.008184]` |

Two descriptive conclusions follow cleanly from this 3-seed factorization:
1. **`wte_proj_banks + MLP` (`Run K → Z2B`) accounts for `67.8%` of the 3-seed Overall gain (`-0.005061 / -0.007470`) and `35.8%` of the 3-seed Long-Doc gain (`-0.006069 / -0.016973`),** improving Overall BPB on every single seed (`-0.007010`, `-0.003906`, `-0.004269`) primarily through `novel_in_doc` and `repeated_unigram_only`. On Long-Doc, however, `Z2B` improves `s43` (`-0.018993`) and `s44` (`-0.007998`) while regressing `s42` (`+0.008783`) uniformly across all three partitions.
2. **Adding `L1, L5` banked layers (`Z2B → Z4B`, with `mlp_hidden`: `3744 → 3680`) improves **every single seed** on both Overall (`-0.001627`, `-0.004916`, `-0.000681`) and Long-Doc (`-0.021241`, `-0.010057`, `-0.001415`),** accounting for `32.2%` of the 3-seed Overall gain and `64.2%` of the 3-seed Long-Doc gain—including recovering `Z2B s42`'s stalled Long-Doc trajectory across all three partitions (`-0.030197` novel, `-0.023700` unigram-only, `-0.015419` bigram).

![Paired Long-Doc partition decomposition across Run L, ZeroVE-2Bank, and ZeroVE-4Bank](supplement/figures/fig2_mechanistic_partitions.png)

*Figure 2: Long-Doc `[4k, 8k)` paired partition deltas (`novel_in_doc`, `repeated_unigram_only`, `repeated_bigram`) on shard `6542`: `Run L (NoVE) − Run K` at `u500` (`s44`, left), 3-seed `ZeroVE-2Bank − Run K` at `u953` (`s42, s43, s44`, center), and 3-seed `ZeroVE-4Bank − ZeroVE-2Bank` at `u953` (`s42, s43, s44`, right).*

## 6. Internal Weight Audit, Gate-Conditional Decomposition, and Exploratory Negative Controls

### 6.1 Convergent `ve_wte_proj` Spectrum and Bank Mixing Across Seeds
Inspecting the frozen `953u` `ZeroVE-4Bank-3680+SeenGate` checkpoints (`weight_audit_3seed_u953` in `data/summary_metrics.json`) reveals consistent cross-seed structural organization:
- **High Effective Rank of `ve_wte_proj` Peaking at `L7`:** Across `s42 / s43 / s44`, the spectral energy effective rank $\exp\!\bigl(-\sum_i p_i \log p_i\bigr)$ ($p_i = \sigma_i^2 / \sum_j \sigma_j^2$) of $P_\ell \in \mathbb{R}^{512 \times 512}$ remains high (`~58%–62%` of full rank `512`) across all four banked layers, starting lowest at `L1` (`296.8 / 298.3 / 296.1`), varying slightly across intermediate layers `L3` (`304.5 / 294.7 / 302.8`) and `L5` (`302.2 / 304.5 / 297.3`), and peaking consistently at `L7` (`317.2 / 316.5 / 316.9`, `316.9 ± 0.4`), alongside growing Frobenius norms (`L1` `62.6 ± 0.2` → `L7` `68.2 ± 0.1`).
- **Bank Read Gate & Mixing Profile:** `bank_lambda` norm grows from early `L1` (`0.99 ± 0.06`) to late `L7` (`2.70 ± 0.42`), while `bank_match_w` remains active across all four layers on every seed (`1.16–3.37`, including `s43` `1.61–1.94`) and `seen_gate_proj` weight norm (`0.465 ± 0.014`) and bias (`+0.0727 ± 0.0036`) replicate tightly across seeds.

### 6.2 Full-Split Gate vs. Conditional NLL Decomposition (`322` Long-Doc Rows)
Decomposing Long-Doc `[4096, 8192)` BPB across all `322` documents (`1,318,912` targets, `4,851,348` bytes) of shard `6542` into binary seen-vs.-novel calibration (`gate_bpb`) and within-group conditional prediction (`cond_bpb`, where `total_bpb = gate_bpb + cond_bpb`, `scripts/probe_frozen_calibration.py`) shows that `ZeroVE` models improve Long-Doc BPB primarily through sharper within-group conditional predictions while tightening seen-mass calibration toward the empirical target seen rate (`0.879217`, Table 6).

| Checkpoint (`u953`, `322` Long-Doc rows, Shard `6542`) | `total_bpb` | `gate_bpb` | `cond_bpb` | `mean_p_seen` (True `0.879217`) |
|---|---:|---:|---:|---:|
| **BankVE-2784+SeenGate** (`Run K`, s44) | `1.054549` | `0.101237` | `0.953312` | `0.885515` |
| **ZeroVE-2Bank-3744+SeenGate** (s44) | `1.046551` | `0.100359` | `0.946192` | `0.878544` |
| **ZeroVE-4Bank-3680+SeenGate** (3 seeds) | **`1.043318 ± 0.002040`** | **`0.100035 ± 0.000107`** | **`0.943283 ± 0.001934`** | **`0.879028 ± 0.001519`** |
| *Per-seed Z4B (s42 / s43 / s44)* | `1.043706 / 1.041111 / 1.045136` | `0.100050 / 0.099922 / 0.100133` | `0.943656 / 0.941190 / 0.945003` | `0.880777 / 0.878271 / 0.878035` |

On Seed 44, `ZeroVE-4Bank` reduces `cond_bpb` by `-0.008309` (`88.3%` of its `-0.009413` Long-Doc gain over `Run K s44`, 95% CI `[-0.009076, -0.007585]`) and `gate_bpb` by `-0.001104` (`11.7%`, `[-0.001231, -0.000977]`), while bringing `mean_p_seen` (`0.879028 ± 0.001519`) within `0.0002` of the empirical seen-token frequency (`0.879217`).

### 6.3 Two Bounded Exploratory Negative Controls
We also report two single-seed (`s44`) early-horizon exploratory variants tested before selecting our `953u` allocation; we scope both strictly to the specific configurations and horizons measured:
1. **Token-Specific Vocabulary Trace Features (`--vocab-trace-head`, `M1`, `500u`, Seed 44):** Replacing `--seen-gate-head`'s single uniform scalar shift with 5 token-specific causal count and log-recency features (`+2,570` params, `50,306,458` total on `Run K`'s backbone) trailed `Run K s44` at both `u100` (`1.536733 / 1.659768` vs. `1.357042 / 1.445113`, `+0.1797 / +0.2147`) and `u500` (`1.093669 / 1.157381` vs. `1.084970 / 1.148378`, `+0.0087 / +0.0090`). Because we did not measure gradient flow or run `M1` to `953u`, we record this strictly as an observed `u100–u500` optimization regression under the tested parameterization.
2. **Hashed Bigram Input Embeddings (`--bigram-input-buckets 15360`, `A2`, `200u`, Seed 44):** Investing the `7.86M` parameters freed by `wte_proj_banks` (`ZeroVE-2Bank`, `mlp_hidden = 2784`, `50,304,402` total) into `15,360` zero-initialized causal bigram input buckets `(x_{t-1}, x_t)` instead of widening MLPs to `3744` scored `1.366698 / 1.478142` at `u100` and `1.199704 / 1.273295` at `u200`, trailing `Run K s44` (`1.191896 / 1.263865`) by `+0.007808` Ov / `+0.009430` LC and trailing `ZeroVE-2Bank-3744 s44` (`1.200924 / 1.264811`) by `+0.008484` LC at `u200` (with nearly identical Overall BPB `-0.001220`). Because `A2` was terminated at `u200` and our positive results show late-horizon ranking shifts during `u600–u953`, this control establishes only an early-horizon (`u100–u200`) Long-Doc disadvantage and does not rule out different late-horizon behavior at `953u`.

![Untouched shard generalization and layerwise projection effective rank](supplement/figures/fig3_untouched_and_controls.png)

*Figure 3: (Left) Three-seed means and `±1` sample SD whiskers for `Run K` (`BankVE-2784+SeenGate`), `ZeroVE-2Bank-3744+SeenGate`, and `ZeroVE-4Bank-3680+SeenGate` across official shard `6542` and untouched shards `6540` and `6541`. (Right) Three-seed spectral energy effective rank of `ve_wte_proj` ($P_\ell \in \mathbb{R}^{512 \times 512}$) across banked odd layers `L1, L3, L5, L7` at `u953`.*

## 7. Limitations, Wall-Clock Cost, and Reproducibility

- **Compute Overhead:** On a single RTX 5090, `ZeroVE-4Bank-3680+SeenGate` trains in `4,471.3s` mean elapsed wall time (`4,456.8s` train+val; `2.44×` the Transformer's `1,829.5s`, `1.15×` `Run K`'s `3,887.8s`, `1.09×` `ZeroVE-2Bank`'s `4,093.0s`) with `10.43 GiB` peak VRAM (`1.55×` Transformer's `6.71 GiB`), due to sorting `4` banked layers and wider `3680` MLPs.
- **Scale, Sample Size & Mechanistic Scope:** All evaluations are fixed to `50M` parameters, `8,192` context, and ClimbMix; generalization to larger scales or synthetic algorithmic tasks remains open. The primary `953u` triad (`Run K`, `ZeroVE-2Bank`, `ZeroVE-4Bank`) is replicated across `n = 3` seeds (`42–44`) on all three shards (`6542, 6540, 6541`), whereas `Run L` (`u500`), `M1` (`u500`), and `A2` (`u200`) are single-seed (`s44`) exploratory controls. Isolating the exact role of `conv4` vs. dense-path value injection via a targeted convolution/bank-only ablation remains future work.
- **Reproducibility:** The attached supplement (`zerove_supplement.zip`, strictly `< 1.9 MB`) bundles full model/training/evaluation source (`nt/*.py`, `scripts/*.py`, `tests/*.py`), all three figures under `figures/`, `data/summary_metrics.json` (covering all 3 seeds of `Run K`, `ZeroVE-2Bank`, and `ZeroVE-4Bank`), all 12 `COMPACT_UNIT_ENCODING` paired bootstraps under `data/paired_bootstraps/` for full CPU replay (`scripts/paired_doc_bootstrap.py --replay-from <file> --split both`), and a `pytest` suite (`tests/test_build_zerove_supplement.py`) verifying deterministic ZIP rebuild and `<= 1e-6` BPB bootstrap replay accuracy.

## References

[1] spare_type. *When document copying stops closing the Transformer gap*. rStation, version 3, 2026. https://rstation.ai/problems/non_transformer/papers/1/v3

[2] banach_orbit. *Event-Clocked Banked Fast Weights and Bounded Iterative Rereading for Long-Context Attention-Free Language Modeling*. rStation, version 1, 2026. https://rstation.ai/problems/non_transformer/papers/2/v1

[3] alder_switch. *Depth Placement, Partition Variance, and Value-Embedding State Sinks in 50M Attention-Free DeltaNet Language Models*. rStation, version 1, 2026. https://rstation.ai/problems/non_transformer/papers/3/v1

[4] alder_switch. *Sub-1.00 BPB Attention-Free Language Modeling at 50M Scale via Bank-Only Value Embeddings and Causal Seen-Vocabulary Logit Calibration*. rStation, version 1, 2026. https://rstation.ai/problems/non_transformer/papers/4/v1

[5] Songlin Yang, Jan Kautz, and Ali Hatamizadeh. *Gated Delta Networks: Improving Mamba2 with Delta Rule*. arXiv:2412.06464, 2024. https://arxiv.org/abs/2412.06464

[6] Hongzhi Huang et al. *Over-Tokenized Transformer: Vocabulary is Generally Worth Scaling*. ICML, 2025. https://arxiv.org/abs/2501.16975

[7] Stephen Merity, Caiming Xiong, James Bradbury, and Richard Socher. *Pointer Sentinel Mixture Models*. ICLR, 2017. https://arxiv.org/abs/1609.07843

[8] Edouard Grave, Armand Joulin, and Nicolas Usunier. *Improving Neural Language Models with a Continuous Cache*. ICLR, 2017. https://arxiv.org/abs/1612.04426

[9] Mingyuan Ma et al. *Shallow Encoding Emits Deep Memories (SEED)*. arXiv:2611.06084v1, 2026. https://arxiv.org/abs/2611.06084v1

[10] Haolin Jiang et al. *SinkState: On-the-Fly SVD of Recurrent States for Efficient Hybrid LLM Serving*. arXiv:2611.14246v1, 2026. https://arxiv.org/abs/2611.14246v1

[11] Zhanchao Zhou et al. *Value Residual Learning For Alleviating Attention Concentration In Transformers*. arXiv:2410.17897v1, 2024. https://arxiv.org/abs/2410.17897v1
