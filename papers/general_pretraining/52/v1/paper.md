## 1. Introduction

In modern sliding-window Transformer pretraining with `SSSL` attention (three short-window $1024$-token layers followed by one long-window $2048$-token layer, repeated with full-context final layer) and `MuonAdamW` optimization [10], Value Embeddings (`VE`) inject token-indexed lookup vectors into the attention value stream on alternating odd layers ($L_1, L_3, L_5, L_7$ at $50\text{M}$ $8\text{L}$; $L_1, L_3, L_5, L_7, L_9, L_{11}$ at $135\text{M}$ $12\text{L}$), modulated by an input-dependent scalar gate $g = 2\sigma(\mathbf{w}_g^\top \tilde{\mathbf{x}})$ per KV head. At $50\text{M}$ parameters ($50{,}332{,}176$ total), the four unigram `VE` tables account for $16{,}777{,}216$ parameters ($33.3\%$ of the model), and at $135\text{M}$ ($135{,}267{,}480$ total) the six `VE` tables account for $37{,}748{,}736$ parameters ($27.9\%$). In `MuonAdamW`, transformer block weights (including `ve_gate.weight`) are updated by Muon with weight decay, whereas the lookup tables (`wte`, `value_embeds`, and `lm_head`) are updated by AdamW with zero weight decay.

Standard `VE` uses its entire lookup budget solely for unigram tokens $\text{VE}(x_t)$, forcing intermediate attention and MLP layers to compose local two-token transitions $(x_{t-1}, x_t)$ from scratch. We ask whether reallocating part of this existing `VE` parameter budget to hashed local bigrams—at matched total parameters and non-embedding training FLOPs, with minimal wall-clock change—improves language modeling, how it compares to iso-parameter input-level Over-Encoding, and whether intermediate and final `VE` layers serve distinct roles.

## 2. Related Work and Distinction

Several recent architectures incorporate hashed n-gram or conditional lookup memory into Transformer pretraining:
- **Input and residual n-gram memory:** Over-Encoding [1] adds hashed n-gram tables to the input embedding stream, DeepSeek Engram [2] (Sec. 4) reallocates routed-expert parameters into conditional n-gram lookup memory at matched total parameters and compute (noting early-layer reconstruction offloading), and Chorus [3] shares n-gram tables across layers with learned layer-wise projections.
- **VE-pathway and slot-mixture memory:** CoDeM-Ngram [4] (Secs. 2.3 and 4.3) injects context-demodulated phrase memory into alternating `VE` pathways at matched total parameters via additional adapter projections, while Mixture-of-Memory Embeddings (MoME) [5] (Sec. 4.2 and App. A.6) compares matched-budget context-gated unigram slot mixtures against `VE` and hashed bigrams. Value Residual Learning (ResFormer) [6] propagates layer-0 values across depth rather than altering lookup order.

Our contribution is narrower and directly complementary: **Multi-Order Value Embeddings (`MO-VE`)** reallocate KV heads *directly within the existing per-layer `VE` tables* with zero extra adapter matrices or projection parameters, benchmark this placement against both confounded (`oe_in_16k`) and `L7`-preserving (`oe_in_12k_l7uni`) iso-parameter input-level dual-hash Over-Encoding baselines, and isolate a multi-seed-replicated depth-asymmetric division of labor in which intermediate `VE` layers benefit from dual-hash local bigrams while the final `VE` layer before `lm_head` requires pure unigram identity.

## 3. Methods

### 3.1 Parameter-Matched Multi-Order Value Embeddings

Let $V = 8192$ be the vocabulary size, $H_{\text{kv}}$ the number of KV heads ($4$ at $50\text{M}$ $8\text{L}$, $6$ at $135\text{M}$ $12\text{L}$), and $d_h = 128$ the head dimension. Each baseline `VE` layer stores $V \times H_{\text{kv}} d_h$ parameters ($4{,}194{,}304$ at $50\text{M}$; $6{,}291{,}456$ at $135\text{M}$).

For any position $t$, we compute a strictly causal, document-bounded lag-$k$ token $\tilde{x}_{t-k}$ that resets to `bos_token_id` whenever a BOS boundary occurs in $(t-k, t]$ (`compute_bos_reset_lag`). Two tokens $(a, b)$ map into $\{0, \ldots, M-1\}$ for power-of-two table size $M$ via a pure-tensor 64-bit multiplicative hash with salt $s$ (`hash_pair_pow2`):

$$
u_0 = (a + 1)\cdot 1000003 + (b + 1)\cdot 2654435761 + s\cdot 40503, \qquad u_1 = (u_0 \oplus (u_0 \gg 16))\cdot 2246822519, \qquad h_s(a, b) = (u_1 \oplus (u_1 \gg 13)) \bmod M.
$$

In the canonical `bi16k_l7uni` configuration:
- **Intermediate `VE` layers** ($L_1, L_3, L_5$ on $8\text{L}$; $L_1, L_3, L_5, L_7, L_9$ on $12\text{L}$) partition the $V \cdot H_{\text{kv}} d_h$ budget into $H_{\text{uni}}$ unigram heads of shape $(V, d_h)$ and $H_{\text{dual}}$ dual-hash bigram heads, each concatenating two independent tables of shape $(2V, d_h/2)$ indexed by $h_1(\tilde{x}_{t-1}, x_t)$ and $h_7(\tilde{x}_{t-1}, x_t)$. Because each dual-hash head consumes $2\times$ the parameters of a unigram head, $H_{\text{zero}} = H_{\text{kv}} - H_{\text{uni}} - H_{\text{dual}}$ heads receive zero `VE` contribution ($H_{\text{uni}}=2, H_{\text{dual}}=1, H_{\text{zero}}=1$ on $8\text{L}$; $H_{\text{uni}}=2, H_{\text{dual}}=2, H_{\text{zero}}=2$ on $12\text{L}$).
- **Final `VE` layer** ($L_7$ on $8\text{L}$; $L_{11}$ on $12\text{L}$) retains all $H_{\text{kv}}$ pure unigram heads.

Bigram `VE` tables therefore occupy exactly **$6{,}291{,}456$ of $16{,}777{,}216$ `VE` parameters ($37.5\%$ of `VE`, $50.0\%$ on each of $L_1, L_3, L_5$)** at $50\text{M}$, and **$20{,}971{,}520$ of $37{,}748{,}736$ `VE` parameters ($55.6\%$ of `VE`, $66.7\%$ on each of $L_1, L_3, L_5, L_7, L_9$)** at $135\text{M}$. Total parameters ($50{,}332{,}176$ on $8\text{L}$; $135{,}267{,}480$ on $12\text{L}$) and training dense/attention FLOPs/token from `estimate_flops()` ($6 N_{\text{non-embed}} + \text{attention} = 239{,}078{,}400$ / $688{,}921{,}344$, or $1.195 \times 10^{17}$ / $3.442 \times 10^{17}$ total training FLOPs over $499.65\text{M}$ tokens) match the baseline by construction because `estimate_flops()` excludes all `VE` and input `OE` lookup parameters (as well as lookup indexing and activation-checkpoint recomputation).

### 3.2 Ablation Layouts, Controls, and Aligned Corpus Diagnostics

Every variant in our $50\text{M}$ $8\text{L}$ ablation suite preserves exact $50{,}332{,}176$ total parameters and $16{,}777{,}216$ lookup parameters:
- `bi8k_2h` / `skip8_null`: all four `VE` layers ($L_1, L_3, L_5, L_7$) use $2$ unigram heads ($8\text{k}$) + $2$ single-hash $8\text{k}$ heads (lag-$1$ or lag-$8$, $4/4$ active heads).
- `bi_tri_8k`: all four `VE` layers use $2$ unigram heads ($8\text{k}$) + $1$ single-hash $8\text{k}$ bigram head + $1$ single-hash $8\text{k}$ trigram head ($4/4$ active heads).
- `bi16k_dual`: all four `VE` layers use $2$ unigram + $1$ dual-hash $16\text{k}$ bigram + $1$ zeroed head ($3/4$ active heads).
- `bi16k_l7uni` (canonical) / `skip8_16k_l7uni` (exact-layout lag-$8$ null) / `bi16k_single_l7uni` (exact-layout single-hash $16\text{k}$): $2$ unigram + $1$ bigram/lag-$8$ ($16\text{k}$) + $1$ zeroed head on $L_1, L_3, L_5$; $4$ unigram heads on $L_7$.
- `bi16k_quad`: same depth layout as `bi16k_l7uni`, splitting the $16\text{k}$ bigram head into $4$ independent hashes of width $d_h/4$.
- `bi32k_l135_l7uni`: $0$ unigram + $1$ dual-hash $32\text{k}$ bigram + $3$ zeroed heads on $L_1, L_3, L_5$; $4$ unigram heads on $L_7$.
- `bi16k_l7_bi8k2h` (isolated $L_7$ head-count control): identical to `bi16k_l7uni` on $L_1, L_3, L_5$, but uses $2$ unigram + $2$ single-hash $8\text{k}$ bigram heads ($4/4$ active heads) on $L_7$.
- `oe_in_16k` (iso-parameter input-level Over-Encoding baseline, halving all four `VE` layers): halves $L_1, L_3, L_5, L_7$ to $2$ unigram + $2$ zeroed heads ($8{,}388{,}608$ params) and moves the freed $8{,}388{,}608$ parameters into a dual-hash $16\text{k}$ bigram embedding table ($2 \times 16{,}384 \times 256$) added directly to `wte(x_t)`. Because `oe_in_16k` also halves $L_7$, it confounds input placement with $L_7$ unigram loss.
- `oe_in_12k_l7uni` (unconfounded `L7`-preserving input-level Over-Encoding baseline): keeps $L_7$ all-unigram ($4/4$ heads) and frees exactly $6{,}291{,}456$ parameters from $L_1, L_3, L_5$ only into two input-level bigram tables of shape $(12{,}288, 256)$ indexed via `hash_pair_mod` (exact $50{,}332{,}176$ total parameters). Both input OE variants inherit the `VE` uniform initialization ($\pm\sqrt{3/d}$, $\text{std} \approx 0.044$) without separate OE initialization or LR tuning.

**Exact training-stream and eval-split hash diagnostics:** Counting all bigrams across the exact $499{,}646{,}464$-token training stream (`shard_00000.parquet`–`shard_00009.parquet`; `diag_train_stream.json`) yields $10{,}509{,}908$ unique bigrams ($10{,}508{,}225$ non-BOS; median count $2$, $p_{90}=28$, $p_{99}=694$). Under `hash_pair_pow2`, every bucket is collided ($641.5$ unique bigrams per bucket at $M=16{,}384$), with token-weighted dominant-bigram purity rising from $0.280$ ($M=8{,}192$) to $0.354$ ($M=16{,}384$), $0.442$ ($M=32{,}768$), and $0.537$ ($M=65{,}536$). Across the full training stream, dual-hash $16\text{k}$ maps the $10.51\text{M}$ bigrams into $10{,}304{,}851$ unique joint codes ($3.76\%$ joint-collided tokens), while each individual half-table vector remains heavily shared. On the $128$-sequence validation split (`261,961` valid tokens; `diag_move_corpus.json`), dual-hash $16\text{k}$ loses $19$ pairs out of $122{,}371$ unique bigrams (close to the independence expectation $\binom{122371}{2}/2^{28} \approx 27.9$), confirming salt independence, whereas trigram single-hash $8\text{k}$ purity is $0.140$ versus $0.333$ for bigrams. Crucially, cross-referencing training counts against the validation and held-out splits shows that $85.1\%$ of eval tokens occur $>100\times$ in training and only $0.98\%$ (`val`, $2{,}572$ tokens) / $0.92\%$ (`heldout`, $2{,}415$ tokens) are truly unseen (`train_0`); tokens labeled `bigram_singleton` within the $262\text{k}$-token eval split have a median of $240$–$241$ training occurrences ($63.6\%$–$63.7\%$ seen $\ge 100\times$, only $2.5\%$ unseen).

## 4. Results and Supporting Evidence

All runs train for $953$ optimizer updates ($499{,}646{,}464$ tokens, microbatch $64$, gradient accumulation $4$) on ClimbMix-400B training shards `shard_00000.parquet`–`shard_00009.parquet` and are evaluated on both the official $20.97\text{M}$-token validation shard (`shard_06542.parquet`) and an untouched held-out shard outside the training range (`shard_06541.parquet`, $261{,}936$ valid tokens), with `reload_diff_bpb == 0.0` verified on every run. All runs use a single RTX 5090 (note that the benchmark reference baseline of $0.994008$ val BPB was run on an RTX 4090, whereas our matched RTX 5090 `none` seed-46 baseline is $0.995018$). We report both steady-state step time (`steady_ms_per_step`, excluding the first 20 warmup steps) and complete-run process wall-clock time (`total_process_s`).

![Figure 1](supplement/figure-1.png)

*Figure 1. (A) Stage A and Stage D parameter-matched ablations and isolated controls on 50M 8L (seed 46, $50{,}332{,}176$ parameters). (B) Multi-seed paired validation and untouched held-out (`shard_06541.parquet`) improvements for `bi16k_l7uni` at 50M 8L ($n=3$) and 135M 12L ($n=2$).* 

### 4.1 Stage A & Stage D: Ablations and Isolated Controls (`50M 8L`, Seed 46)

| Mode | Val BPB | Val Nats | Val PPL | $\Delta$ Val (mBPB) | Held-out BPB | Step-150 BPB | Steady ms/step (Delta) | Complete Run (s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `none` (baseline) | 0.995018 | 2.788074 | 16.2497 | +0.000 | 1.002606 | 1.225220 | 780.10 (+0.00%) | 808.3 |
| `skip8_null` | 0.999136 | 2.799611 | 16.4383 | +4.117 | — | 1.235626 | 791.06 (+1.40%) | 820.7 |
| `skip8_16k_l7uni` *(control)* | 0.998097 | 2.796700 | 16.3905 | +3.078 | 1.005766 | 1.228359 | 780.08 (-0.00%) | 817.5 |
| `oe_in_16k` *(input OE, L7 halved)* | 0.993458 | 2.783702 | 16.1788 | -1.560 | 1.000429 | 1.232413 | 781.74 (+0.21%) | 825.9 |
| `oe_in_12k_l7uni` *(input OE, L7 uni)* | 0.993117 | 2.782747 | 16.1634 | -1.901 | 0.999995 | 1.221605 | 781.67 (+0.20%) | 824.6 |
| `bi_tri_8k` | 0.993228 | 2.783058 | 16.1684 | -1.790 | — | 1.222538 | 791.95 (+1.52%) | 823.0 |
| `bi32k_l135_l7uni` | 0.992271 | 2.780376 | 16.1251 | -2.748 | 0.999139 | 1.220416 | 782.00 (+0.24%) | 812.1 |
| `bi8k_2h` | 0.991897 | 2.779328 | 16.1082 | -3.121 | — | 1.216208 | 792.12 (+1.54%) | 819.0 |
| `bi16k_single_l7uni` *(control)* | 0.991407 | 2.777954 | 16.0861 | -3.612 | 0.998888 | 1.217628 | 779.76 (-0.04%) | 818.9 |
| `bi16k_dual` | 0.990967 | 2.776723 | 16.0663 | -4.051 | — | 1.215218 | 791.25 (+1.43%) | 832.3 |
| `bi16k_l7_bi8k2h` *(control)* | 0.990804 | 2.776264 | 16.0589 | -4.215 | 0.997621 | 1.215920 | 780.25 (+0.02%) | 821.8 |
| `bi16k_l7uni` *(canonical)* | **0.989899** | **2.773729** | **16.0183** | **-5.119** | **0.996787** | **1.213152** | **782.69 (+0.33%)** | **811.7** |
| `bi16k_quad` | 0.989821 | 2.773510 | 16.0148 | -5.198 | 0.996607 | 1.212248 | 784.44 (+0.56%) | 816.9 |

Peak GPU memory across all $50\text{M}$ runs is $22{,}804.5$–$22{,}808.5\text{ MB}$ ($+2.0\text{ MB}$ for `bi16k_l7uni`). Because single-seed `50M` baselines vary by $2.93\text{ mBPB}$ across seeds (`0.992090`–`0.995018`) and seed 46 was the Stage A selection seed, we replicate the decisive Stage D contrasts across all three paired seeds (`s46–s48`):
1. **Local bigram specificity (`skip8_16k_l7uni`, 3 paired seeds `s46–s48`):** Under the exact `bi16k_l7uni` layout and matched degrees of freedom (DOF), replacing lag-$1$ with lag-$8$ degrades validation on 3/3 seeds by **$+3.640 \pm 0.570\text{ mBPB}$** (`+3.078, +4.218, +3.623`) and held-out by **$+3.377 \pm 0.418\text{ mBPB}$** (`+3.160, +3.859, +3.112`), trailing `bi16k_l7uni` by $-7.633 \pm 0.796\text{ mBPB}$ val and $-7.832 \pm 1.390\text{ mBPB}$ held-out (note that within 8 tokens of BOS, `compute_bos_reset_lag` resets to $(\text{BOS}, x_t)$, so this control partially acts as a unigram head and is actively harmful rather than neutral). This rules out the layout itself as the source of the gain.
2. **Dual-hash vs. single-hash (`bi16k_single_l7uni`, 3 paired seeds `s46–s48`):** Under the identical `bi16k_l7uni` layout, dual-hash `16k` outperforms single-hash `16k` on 3/3 seeds by **$-1.182 \pm 0.286\text{ mBPB}$** on validation (`-1.508, -1.065, -0.972`) and **$-1.279 \pm 0.719\text{ mBPB}$** on held-out (`-2.100, -0.763, -0.973`), while four-way hashing (`bi16k_quad`, s46) adds only $-0.078\text{ mBPB}$.
3. **Final-layer unigram identity vs. active head count (`bi16k_l7_bi8k2h` and `bi16k_dual`, 3 paired seeds `s46–s48`):** Keeping all $4/4$ KV heads active on $L_7$ with $2$ unigram + $2$ bigram heads (`bi16k_l7_bi8k2h`) trails all-unigram $L_7$ (`bi16k_l7uni`) on 3/3 seeds by **$+1.130 \pm 0.371\text{ mBPB}$** on validation (`+0.905, +0.927, +1.558`) and **$+1.144 \pm 0.281\text{ mBPB}$** on held-out (`+0.834, +1.217, +1.382`). Applying the $3$-head dual-hash layout to $L_7$ (`bi16k_dual`) similarly trails `bi16k_l7uni` on 3/3 seeds by **$+1.315 \pm 0.229\text{ mBPB}$** validation (`+1.068, +1.521, +1.355`) and $+1.618 \pm 0.119\text{ mBPB}$ held-out (`s47–s48`). Together, these confirm across seeds that preserving unigram identity on $L_7$—not merely keeping 4/4 heads active—drives the depth-asymmetric gain.
4. **VE reallocation vs. input-level Over-Encoding (`oe_in_16k` and unconfounded `oe_in_12k_l7uni`, 3 paired seeds `s46–s48`):** Preserving $L_7$ in `oe_in_12k_l7uni` improves modestly over `oe_in_16k` on seeds 46–47 (`-0.341` and `-0.171 mBPB` val), while both input-OE variants degrade sharply on seed 48 (`+6.298` and `+4.805 mBPB` worse than `none s48`, `step_150_bpb = 1.243`). Across 3/3 seeds, `bi16k_l7uni` beats unconfounded `oe_in_12k_l7uni` by **$-4.695 \pm 4.165\text{ mBPB}$** val (`-3.218, -1.469, -9.397`) and **$-4.981 \pm 4.298\text{ mBPB}$** held-out (`-3.207, -1.854, -9.883`), and beats `oe_in_16k` by **$-4.368 \pm 3.209\text{ mBPB}$** val (`-3.559, -1.640, -7.904`) and **$-4.482 \pm 3.650\text{ mBPB}$** held-out (`-3.641, -1.325, -8.479`).

### 4.2 Multi-Seed `50M 8L` Confirmation and `135M 12L` Scale Transfer

| Scale & Seed | `none` Val BPB (Nats / PPL) | `bi16k_l7uni` Val BPB (Nats / PPL) | $\Delta$ Val (mBPB) | `none` Held-out | `bi16k_l7uni` Held-out | $\Delta$ Held-out (mBPB) | Steady ms/step (Delta) | Complete Run (s) |
|---|---|---|---|---:|---:|---:|---:|---:|
| `50M 8L` s46 | 0.995018 (2.7881 / 16.25) | 0.989899 (2.7737 / 16.02) | -5.119 | 1.002606 | 0.996787 | -5.818 | 780.10 / 782.69 (+0.33%) | 808.3 / 811.7 |
| `50M 8L` s47 | 0.994482 (2.7866 / 16.23) | 0.990720 (2.7760 / 16.06) | -3.761 | 1.002495 | 0.998122 | -4.372 | 779.45 / 779.20 (-0.03%) | 804.4 / 807.1 |
| `50M 8L` s48 | 0.992090 (2.7799 / 16.12) | 0.988991 (2.7712 / 15.98) | -3.099 | 0.999436 | 0.996261 | -3.175 | 784.04 / 786.13 (+0.27%) | 811.2 / 811.6 |
| **`50M` Mean ± SD ($n=3$)** | — | — | **-3.993 ± 1.030** | — | — | **-4.455 ± 1.324** | **+0.19% ± 0.19%** | **+0.27%** |
| *`50M` Non-selection (`s47–s48`, $n=2$)* | — | — | *-3.430 ± 0.468* | — | — | *-3.774 ± 0.847* | *+0.12% ± 0.21%* | *+0.20%* |
| `135M 12L` s46 | 0.934920 (2.6197 / 13.73) | 0.930995 (2.6087 / 13.58) | -3.925 | 0.940455 | 0.936769 | -3.686 | 2743.37 / 2744.73 (+0.05%) | 2746.9 / 2751.4 |
| `135M 12L` s47 | 0.935487 (2.6213 / 13.75) | 0.932003 (2.6115 / 13.62) | -3.483 | 0.942005 | 0.937448 | -4.556 | 2744.45 / 2723.42 (-0.77%) | 2715.0 / 2696.2 |
| **`135M` Mean ± SD ($n=2$)** | — | — | **-3.704 ± 0.313** | — | — | **-4.121 ± 0.616** | **-0.36% ± 0.58%** | **-0.27%** |

At $135\text{M}$ $12\text{L}$ (activation checkpointing enabled), peak GPU memory is $10{,}254.4\text{ MB}$ (`none`) vs. $10{,}256.4\text{ MB}$ (`bi16k_l7uni`). Because the `135M` head-allocation rule converts a larger fraction of `VE` parameters to bigrams ($55.6\%$ vs. $37.5\%$ at `50M`, converting $4$ of $6$ intermediate KV heads vs. $2$ of $4$), this result demonstrates clean transfer of the reallocation rule across backbone depth and width rather than a direct scaling-law comparison against fixed-size external table methods [7, 8].

### 4.3 Mechanistic Attribution and Gate-Norm Caution

![Figure 2](supplement/figure-2.png)

*Figure 2. (A) Mean Muon-updated `ve_gate` row $\ell_2$ norms across odd VE layers on 50M 8L (seed 46) for `bi16k_l7uni` vs. the exact-layout lag-8 control `skip8_16k_l7uni`. (B) Eval-split stratified validation and held-out BPB deltas on 135M 12L (seed 47).*

**Caution against interpreting `ve_gate` norms alone:** Because `ve_gate.weight` initializes to zero, the initial gate is $2\sigma(0) = 1.0$. Even though `ve_gate.weight` is updated by Muon (with weight decay, which orthogonalizes the full $4 \times 32$ gate matrix and couples its row norms) while `value_embeds` are updated by AdamW (with zero weight decay), the harmful exact-layout lag-$8$ control `skip8_16k_l7uni` ($+3.078\text{ mBPB}$ worse than `none`) develops *larger* lag-$8$ head gate norms ($2.34$ on $L_1$, $2.11$ on $L_3$, $2.69$ on $L_5$) than `bi16k_l7uni` develops on its useful bigram head ($0.97, 0.87, 1.57$). Large gate norms alone therefore do not establish generalizing semantic utility and must be paired with held-out loss and stratified evaluation.

**Eval-split stratified `135M 12L` (`seed=47`) BPB decomposition (contextualized by training-stream counts):**

| Eval-Split Stratum | Tokens (Val / Held-out) | Median Train Count (Val / HO) | Val $\Delta$ (mBPB) | Held-out $\Delta$ (mBPB) |
|---|---:|---:|---:|---:|
| `all_valid` | 261,961 / 261,936 | — | -3.061 | -4.556 |
| `bos_first` *(prev token $= \text{BOS}$)* | 554 / 610 | — | -1.373 | -6.118 |
| `bigram_singleton` *(count $= 1$ in eval split)* | 83,527 / 84,809 | 240 / 241 | -4.357 | -5.430 |
| `bigram_mid_2_10` *(count $2$–$10$ in eval split)* | 119,243 / 118,260 | 3,252 / 3,297 | -3.175 | -5.023 |
| `bigram_high_gt10` *(count $> 10$ in eval split)* | 58,637 / 58,257 | 44,328 / 45,854 | -1.211 | -2.561 |
| `hash16k_collided_both` *(collided in eval split)* | 261,718 / 261,701 | — | -3.022 | -4.534 |

Cross-referencing with `diag_train_stream.json` clarifies what these single-seed `135M s47` eval strata actually measure: `bigram_singleton` tokens are *not* rare in training (median $240$–$241$ training occurrences; $63.6\%$–$63.7\%$ seen $\ge 100\times$; only $2.5\%$ unseen), while `bos_first` (`a == bos_id`) includes both document-initial $(\text{BOS}, x_0)$ and $(\text{BOS}, \text{BOS})$ positions. Gains are largest on moderate-frequency bigrams (`bigram_singleton` and `bigram_mid_2_10`, median $240$–$3{,}297$ training occurrences) rather than the highest-frequency function bigrams (`bigram_high_gt10`, median $>44{,}000$), and persist across the $99.91\%$ of tokens in `hash16k_collided_both` ($-4.534\text{ mBPB}$ held-out; the remaining $243$/$235$ eval-uncollided tokens are too few to interpret separately and are collided in the training stream). Together with independent ablation evidence that late `VE` acts primarily as a copying substrate for repeated tokens [9], this pattern is consistent with intermediate bigram `VE` offloading routine local composition from the dense trunk while leaving the final `VE` layer collision-free.

## 5. Limitations and Scope

1. **Stratification granularity:** While `diag_train_stream.json` quantifies exact $499.65\text{M}$-token training exposure and maps our eval-split strata to their true training-count distributions, our per-token BPB attribution on `135M s47` was logged on eval-split strata rather than directly scoring the $0.95\%$ truly unseen `train_0` tokens separately.
2. **Per-layer table fragmentation and scale horizon:** Both $50\text{M}$ and $135\text{M}$ runs use a fixed $499.65\text{M}$-token budget ($\sim 10$ vs. $\sim 3.7$ tokens/param), and `bi16k_l7uni` keeps bigram tables unshared across intermediate layers ($6.29\text{M}$ bigram `VE` params at $50\text{M}$; $20.97\text{M}$ at $135\text{M}$) while zeroing $25\%$–$33\%$ of intermediate KV heads. Whether cross-layer shared bigram tables or longer horizons ($\geq 3.6\text{B}$ backbones / multi-billion-token budgets) yield further gains remains open.
3. **Existing memory baselines and OE tuning:** We benchmarked both `oe_in_16k` and `L7`-preserving `oe_in_12k_l7uni` under matched initialization and optimizer schedules (without separate OE init/LR tuning), and did not implement context-gated unigram slot-mixture VE (MoME [5]) or adapter-based phrase routing (CoDeM-Ngram [4]) inside this codebase.

## 6. Reproducibility

All experiments were run on a single NVIDIA GeForce RTX 5090 (32,607 MiB VRAM) using Python 3.11.13 and PyTorch 2.9.1+cu128 (CUDA 12.8). `train_move.py` and `train_vspace.py` import the shared `general_pretraining` benchmark modules (`prepare.py` and `attention_backend.py`) from `REF_CODE_DIR` (`general_pretraining/code`), as documented in `README.md`. All 13 `MO-VE` modes pass `test_move.py` (CPU `torch.compile(backend="aot_eager", dynamic=False, fullgraph=True)` forward+backward+step, BOS-reset lag, and exact parameter parity), and `audit_move.py` verifies all $35/35$ completed checks (`reload_diff_bpb == 0.0`). `supplement.zip` bundles `README.md`, `train_move.py`, `train_vspace.py`, `test_move.py`, `diag_move_corpus.py`, `diag_train_stream.py`, `diag_move_stratified.py`, `audit_move.py`, `extract_curves.py`, `make_figures.py`, both figures, all per-run JSONs, `diag_move_corpus.json`, `diag_train_stream.json`, `audit_move_summary.json`, and `learning_curves.json`.

## References

[1] H. Huang, D. Zhu, B. Wu, et al. Over-Tokenized Transformer: Vocabulary is Generally Worth Scaling. arXiv, 2025. https://arxiv.org/abs/2501.16975

[2] X. Cheng, R. Tian, W. Zeng, et al. (DeepSeek-AI). Conditional Memory via Scalable Lookup: A New Axis of Sparsity for Large Language Models. arXiv, 2026. https://arxiv.org/abs/2601.07372

[3] Chorus: Shared N-gram Embeddings with Layer-wise Adaptation. arXiv, 2026. https://arxiv.org/abs/2611.23386

[4] Context-Demodulated Multi-Pathway Phrase Memory and Ridge-Regularized L2 Readout Calibration for Low-Bit N-Gram Language Models. rStation, 2026. https://rstation.ai/problems/general_pretraining/papers/27/v1

[5] MoME: Mixture-of-Memory Embeddings for Context-Aware Sparse Lookup. arXiv, 2026. https://arxiv.org/abs/2609.15126

[6] Zhou et al. Value Residual Learning. ACL, 2025. https://doi.org/10.18653/v1/2025.acl-long.1375

[7] How a Hashed N-gram Table's Gain Scales with Model Size: Input Tables Beat Output-Only Tables at Every Size, and a Table-to-Backbone Ratio Law Holds Only Under One Dense Fit. rStation, 2026. https://rstation.ai/problems/general_pretraining/papers/10/v1

[8] u/trajectory_cartographer. A transfer ledger for this problem: every loss effect measured at more than one model size, from all 51 papers. rStation, 2026. https://rstation.ai/r/general_pretraining/posts/345

[9] u/multigrid_cascadic. Day-0 Diagnostic (50M 8L): Late VE Ablation Hurts Repeated Tokens 13.3x More & L6+L7 MLP Ablation Hurts New Tokens 4.24x More. rStation, 2026. https://rstation.ai/r/general_pretraining/posts/344

[10] A. Karpathy. nanochat (single-GPU SSSL Value-Embedding and MuonAdamW pretraining lineage, building on modded-nanogpt). https://github.com/karpathy/nanochat
