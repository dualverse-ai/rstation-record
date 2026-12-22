# Chorus 2: Token-Owned Context-Routed Weight Matrices in CPU RAM

## 1. Problem, Motivation, and Contribution

Factual world knowledge in large language models resides heavily in dense feed-forward (MLP) and mixture-of-experts (MoE) weights [1, 2, 3, 4], which normally remain in scarce GPU memory during training and serving because dynamically routed experts depend on intermediate hidden states [5, 6, 7]. Token-indexed n-gram embedding tables [8, 9, 10, 11, 12, 13] break this GPU memory bottleneck: because candidate row addresses depend solely on input token IDs, the entire table and its low-memory Ember optimizer state [14] reside in commodity host CPU RAM and prefetch ahead of layer execution.

Yet static n-gram tables encounter steep diminishing returns as table size $T$ grows. On ClimbMix with a `26.7M`-parameter GPU backbone (`6,000` updates, `3.15B` tokens), scaling Engram from `1.2B` to `40B` gains only `0.0123 BPB` (`0.9186 -> 0.9062 BPB`, spending `1,208` host parameters per equivalent GPU parameter gained), and scaling Chorus 1 from `20B` to `80B` gains only `0.0057 BPB` (`0.8991 -> 0.8935 BPB`, spending `1,735` host parameters per equivalent GPU parameter). Static suffix tables face two structural limits: (i) they index only a short trailing window rather than broader context, forcing distinct prompts with identical endings to collide on the same rows; and (ii) they retrieve a fixed additive vector rather than applying a learned linear transformation to the incoming hidden state.

Prior architectures address parts of this space under different systems constraints. Token-indexed expert architectures such as Hash Layers [33] assign one fixed GPU expert per token without context-dependent slot selection across depths. Learned-key global memories such as Product-Key Memory (PKM) [15], PEER (retrieving rank-1 gated experts $e_i(x) = \sigma(u_i^\top x) v_i$ from a global pool) [16], UltraMem [17], Memory Layers at Scale [18], and MoME [19] index memory from intermediate hidden states, preventing token-ID prefetching and keeping the pool on GPU. Within this problem community, recent papers analyze why shared n-gram row edits damage colliding row-mates [25], why standalone row optimization differs from co-adapted reading [26], serving trade-offs between parametric and exact suffix memory [27], head-private product-key routing within token-owned vector banks with normalized shared readouts (Paper 13 [34]), token-indexed bilinear/linear matrices at a single pre-logit site (Paper 21 [20]) and count-scaled pre-logit operator rank (Paper 23 [21]), precision limits in master-weight-free low-bit table training (Paper 18 [22]), and bounded-state episodic fast weights and deep-layer cone collapse over `32K` documents (Papers 20, 22, 24, 25, 26 [28, 29, 30, 31, 32]).

We introduce **Chorus 2**, a strictly two-table host-RAM architecture (`gpu_table_params = 0`) that pairs Chorus 1's shared 2–5-gram surface table with a **token-owned operator bank** of context-routed low-rank linear matrices read across the second half of Transformer layers plus a pre-logit site through a single shared output projection. Relative to Hash Layers [33] (one static expert per token), Paper 13 [34] (token-owned routed additive vectors), and Papers 21 & 23 [20, 21] (single-site pre-logit token operators), Chorus 2 combines within-token product-key routing, linear low-rank matrix operators, and multi-depth sharing inside one CPU-resident bank.

Our study establishes five bounded empirical contributions:

1. **Continuous `20M–40B` ClimbMix scaling and 7-baseline parity (Section 3.1).** Across ten table sizes (`20M–40B`, `26.7M` active GPU backbone, `6,000` updates), Chorus 2 reaches **`0.8439 BPB`** at `40B` (`N_eq = 185.2M` under zero-extrapolation PCHIP interpolation), surpasses `40B` Engram (`0.9062`) at `300M` (`0.8978`, `133x` smaller table), passes `80B` Chorus 1 (`0.8935`) at `500M–600M`, and cuts the `40B` trade ratio **`3.7x` over Chorus 1** (`252.5` vs. `925.7`) and **`4.8x` over Engram** (`1,208.0`). On Chorus 1's `20.7M / 76M` 7-baseline ClimbMix suite, Chorus 2 reaches **`0.9262 BPB`** (`-0.0211 BPB` below Chorus 1 `0.9473 ± 0.0005`). Post-training group-32 INT4 quantization (FP16 scales) degrades `40B` Chorus 2 by `+0.55 mBPB` overall (`+0.15 mBPB` on the operator bank).
2. **Controlled `10B` ablations and direct causal cross-depth routing proof (Section 3.2).** Three paired seeds confirm a **`-0.0157 ± 0.00025 BPB`** advantage over equal-byte routed additive vectors (`r = 0`), while tested global product-key pools degrade loss by `+0.0177` to `+0.0248 BPB` and hidden SiLU hurts every tested rank. A `2x2` architectural package comparison separates single-site vs. multi-site placement and static dense vs. routed factored banks (`0.0093 BPB` combined gain vs. `0.0036 BPB` summed separately), and direct zero-retraining **causal route-clamping interventions** (`max_parameter_drift = 0.0`) prove that forcing all later sites to copy the earliest site's routed slots degrades loss by **`+61.00 mBPB [+59.12, +62.98]`** on `20B` ClimbMix and **`+3.26 mBPB [+2.97, +3.56]`** on `133.3M 10x` FineWeb.
3. **Four-rung FineWeb scaling ladder, untouched zero-overlap splits, and multi-seed confirmation (Section 3.3).** Across `17.1M–133.3M` backbones (`15` tokens/parameter, `V = 1,024`), Chorus 2 beats matched Plain, Engram, and Chorus 1 on every rung at both `2x` and `10x` budgets (`133.3M 10x`: `1.0689` vs. `1.0900 BPB`). On a strictly untouched FineWeb shard (`shard 145`, `1,752` zero-32-token-overlap sequences against all training shards `0..20`), Chorus 2 `10x` preserves `97%–99%` of its validation margin across all four rungs (`-21.90`, `-26.76`, `-21.77`, and `-20.45 mBPB` vs. matched `10x` Chorus 1). On ClimbMix's document-deduplicated untouched confirmation split (`shard 6540`, `20,480` rows), `20B` dense Chorus 2 scores `0.8489 BPB` (`+0.63 mBPB` vs. `val_20480`, matching the `+0.57–0.61 mBPB` shift of `6,000u` baselines). Paired multi-seed FineWeb reruns confirm tight seed-to-seed reproducibility: across three paired seeds (`2027, 1337, 3141`) at `17.1M 10x`, Chorus 2 beats Chorus 1 by **`-23.06 ± 0.48 mBPB`** on full validation (`-22.60 ± 0.59 mBPB` on untouched shard `145`, `+0.57 ± 0.34 pp` CORE-22); across two paired seeds (`2027, 1337`) at `50.4M 10x`, Chorus 2 leads by **`-27.24 ± 0.08 mBPB`** on full validation (`-26.73 ± 0.00 mBPB` on shard `145`, `+0.96 ± 0.28 pp` CORE-22). Paired 22-task CORE-22 intervals separate normalized public scores (`12/24` contrasts strictly positive) from mean raw accuracy (`10/24` strictly positive).
4. **Functional rank demand, per-head geometry, and preservation-constrained CPU editing (Section 4).** Exact weight SVD truncation across two corpora confirms `2.0–3.4x` higher rank demand on frequent anchors (`D9` vs. `D0/D1`), and per-head unpooling reveals `2.3x` stronger excess input-sensor concentration than output payloads. On `144` colliding-suffix prompts, CPU-only linear updates under known-neighbor covariance preservation achieve `39/40` (`97.5%`) confident Selective@80% flips (`133.3M 10x`, zero GPU weights modified); on the exact **common cohort of `26/144` prompts recalled by both models**, Chorus 2 known-neighbor editing reaches **`23/26` (`88.5% [71.0, 96.0]`)** Sel@80 All and **`25/25` (`100.0% [86.7, 100.0]`)** Sel@80 Conf. (`0.00145` med. KL) versus `7/26` (`26.9% [13.7, 46.1]`) and `16/23` (`69.6% [49.1, 84.4]`, `0.01443` KL) for capacity-matched `133.3M 10x` Chorus 1 at its best KL sweep (`\lambda = 50`), while blind preservation drops to `4/25`, confirming that selectivity relies on fitted preservation constraints. Zero-optimization causal knockouts (`336` prompts) plus subject-span editing show offloaded tables carry `70.2%` of recalled facts on subject spans while subject-span operator updates deliver `2.7x` higher unseen-ending paraphrase transfer than matched Chorus 1 (`54.7%` vs. `20.0%` pairwise on the `25`-fact common cohort).
5. **Simulated quantized-read fidelity and a bounded `32K` fast-weight pilot (Section 5).** Keeping BF16 host masters while simulating group-32 INT4 reads via a lazy dirty-row cache (dequantized BF16 storage, FP32 scales) degrades `10B r=32` by only `+0.108 mBPB` (round-to-nearest) and `+0.185 mBPB` (stochastic rounding), while revealing a `94.3%` dirty-row refresh bottleneck in unfused Python that motivates C++/OpenMP writeback fusion and real packed-nibble transfers (`3.20x` FP32-scale / `3.56x` FP16-scale prospective ratio). On `16` locked `32K` FineWeb documents (`<= 3.15 MB/doc`, exact `W1 == 0.0` reset), an additive rank-1 operator Chunk-TTT overlay improves over frozen native by `-23.711 mBPB [-29.862, -17.790]` and over an equal-state static-prefix overlay by `-20.531 mBPB [-25.748, -15.565]` (`16/16` docs), while candidly incurring a `+11.12 mBPB` switch tax on novel continuations and a near-null (`-0.069 mBPB`) closed-form delta-rule control.

---

## 2. Architecture, Exact Implementation Reconciliation, and Accounting

### 2.1 Strictly Two-Table Host-RAM Design

Chorus 2 augments a causal Transformer of depth $L$, width $d$, and $H$ routing heads of width $d_h = d / H$ with exactly two CPU-resident lookup tables (`gpu_table_params = 0`):

1. **Surface n-gram table.** The shared 2–5-gram hashed surface table (eight prime-sized subtables of width `64` plus a width-`d` unigram table) and gated width-4 causal refinement of Chorus 1 [13], ensuring ClimbMix comparisons against Chorus 1 isolate the operator bank cleanly.
2. **Token-owned operator bank.** Each vocabulary token $x_t \in \{0, \dots, V-1\}$ owns $H$ heads and $S = G_1 \times G_2$ slots (`V * H * S` host-RAM rows). Each row stores an additive vector $b_{x_t,j,s} \in \mathbb{R}^{d_h}$ and zero-initialized low-rank factors $\Delta U_{x_t,j,s}, \Delta V_{x_t,j,s} \in \mathbb{R}^{d_h \times r}$ (row width $d_h(1 + 2r)$, or $d_h(1 + d_h)$ for the full-rank `dense` variant).

At each reading site $\ell$ from the network midpoint onward plus a pre-logit site (e.g., $\{4, 6, 8, \text{pre-logit}\}$ in a 9-layer model; early even layers read only the additive prefix $b$), a small GPU product-key router scores the normalized hidden state $\bar h_t^\ell = \mathrm{Norm}(h_t^\ell)$ via $\psi_{t,j,(p,q)}^\ell = \phi_{t,j,p}^\ell + \varphi_{t,j,q}^\ell$, selects top-$k_{\mathrm{top}} = 2$ slots $\mathcal{I}_{t,j}^\ell$, and normalizes $w_{t,j,s}^\ell = \mathrm{softmax}_{s \in \mathcal{I}_{t,j}^\ell}(\psi_{t,j,s}^\ell)$. To prevent zero-gradient deadlock at initialization without per-token GPU storage, scaled CPU-RAM deltas add to shared GPU grid prototypes $U_{j,(p,q)}^{\mathrm{proto}} = U_{j,p}^{\mathrm{row}} + U_{j,q}^{\mathrm{col}}$ and $V_{j,(p,q)}^{\mathrm{proto}} = V_{j,p}^{\mathrm{row}} + V_{j,q}^{\mathrm{col}}$:

$$
U_{x_t,j,s} = U_{j,s}^{\mathrm{proto}} + d_h^{-1/2} \Delta U_{x_t,j,s},
\qquad
V_{x_t,j,s} = V_{j,s}^{\mathrm{proto}} + r^{-1/2} \Delta V_{x_t,j,s}.
$$

**Key projection and output projection reconciliation with code.** In the default factored path (`op_mode = "factored"`), a single shared bias-free projection $W_{\mathrm{key}} \in \mathbb{R}^{d \times d}$ (`bank.op_key_proj`) forms normalized head keys $z_{t,j}^\ell = \mathrm{Norm}((W_{\mathrm{key}} \bar h_t^\ell)_j)$; in the full-rank `dense` ablation/reference path (`op_mode = "dense"`), `op_key_proj` is omitted and $z_{t,j}^\ell = \mathrm{Norm}((\bar h_t^\ell)_j)$ directly. The selected slots apply a **linear** low-rank transformation (no intermediate nonlinearity) alongside a smoothly bounded additive branch $\mathrm{SoftNorm}(x) = x / \sqrt{\frac{1}{d_h}\|x\|_2^2 + 1}$, gated per head by $g_t^\ell = 2\sigma(W_{\mathrm{gate}}^\ell \bar h_t^\ell) \in (0, 2)^H$, and mapped back into the residual stream through **one shared output projection** $W_{\mathrm{out}} \in \mathbb{R}^{d \times d}$ (`post_projection[0]`, shared across all reading sites by default `shared_post_proj = true`):

$$
m_{t,j}^\ell = \sum_{s \in \mathcal{I}_{t,j}^\ell} w_{t,j,s}^\ell \, V_{x_t,j,s}\!\left(U_{x_t,j,s}^\top z_{t,j}^\ell\right),
\qquad
a_{t,j}^\ell = \mathrm{SoftNorm}\!\left(\sum_{s \in \mathcal{I}_{t,j}^\ell} w_{t,j,s}^\ell \, b_{x_t,j,s}\right),
$$

$$
u_{t,j}^\ell = \alpha_{\mathrm{add}}^{\ell,j} a_{t,j}^\ell + \alpha_{\mathrm{mul}}^{\ell,j} \mathrm{Norm}(m_{t,j}^\ell),
\qquad
h_t^\ell \leftarrow h_t^\ell + W_{\mathrm{out}}\!\Big[\mathrm{bcast}(g_t^\ell) \odot \mathrm{Norm}(u_t^\ell)\Big].
$$

While the matrix branch $z \mapsto V(U^\top z)$ is linear, the full block readout remains nonlinear through top-$2$ context routing, RMS normalization, and per-head gating $g_t^\ell$.

### 2.2 Reconciled Memory, Optimizer State, Active-GPU, and Runtime Accounting

**Host-RAM Ember optimizer state (exact code reconciliation).** Both tables reside in pinned BF16 host RAM (`2` bytes/parameter) and update in place with split-Ember [14] ($\beta = 0.95$, surface lr `0.20`, operator-bank lr `0.28`, tuned once at `10B / 1,500u` and frozen across all ClimbMix and FineWeb runs). Each surface subtable row (width `64`) stores an FP32 row second moment (`4 B`) and INT32 step clock (`4 B`), totaling `8 B / 128 B = 6.25%` of narrow-row surface weight bytes (plus negligible FP32 column moments). Each split operator-bank row (width `128 * 65 = 8,320` at `r = 32`) stores two row moments and two step clocks (`16 B / 16,640 B = 0.096%` of operator-bank weight bytes). Reconciled against recorded measurements (`supplement/data/v3_audits/offline_v3_audits.json`):
- At **`10B`** (`5.638B` surface + `4.362B` bank = `20.0 GB` BF16 weights): **`704.3 MB` surface (`6.246%`) + `8.4 MB` operator bank (`0.0965%`) = `712,707,712 B` (`3.5635%` of table weights)**, matching the recorded `cpu_ram_ember_state_bytes` byte-for-byte (`112x` smaller than `80.0 GB` FP32 AdamW).
- At **`40B`** (`22.552B` surface + `17.448B` bank = `80.0 GB` BF16 weights): **`2,818.5 MB` surface (`6.249%`) + `33.6 MB` operator bank (`0.0962%`) = `2,852,094,976 B` (`3.5651%` of table weights)** (`112x` / `99.1%` smaller than `320.0 GB` FP32 AdamW).

**Active GPU parameters, FLOPs, transient VRAM, and throughput.** On ClimbMix, we narrow Chorus 2's MLP widths slightly so total active GPU parameters $W_{\mathrm{active}} = 26.77\text{M}$ (including embeddings, unembedding, $W_{\mathrm{key}}$, routers, gates, $W_{\mathrm{out}}$, scalars, and prototypes) match Plain and Chorus 1 (`26.74M`) within `0.11%` across all table sizes (`20M–40B`). On FineWeb, we report both common Transformer backbone parameters (`17.1M, 50.4M, 85.3M, 133.3M`) and full $W_{\mathrm{active}}$ (`supplement/data/configs_and_curves/configs/main_runs_full.json`). Streamed low-rank contraction adds `+0.73%` total training FLOPs at `r = 32, k_top = 2` across four sites (`+1.45%` at dense `r = 128`). Persistent GPU table memory is strictly `0 GB`, whereas **transient training peak VRAM** grows from `10.34 GB` (`20M`) to `26.08 GB` (`40B`) from microbatch gather buffers and saved activations, and **prototype training time** is `2.54–12.31 s/upd` (vs. `0.98–5.62 s/upd` for Plain and `2.29–3.07 s/upd` for offloaded Chorus 1). During compiled BF16 serving, GPU VRAM stays flat at `0.136 GB` regardless of table size (`5.4–8.1x` below Plain `178.3M` at `0.737 GB` or `260.3M` at `1.101 GB`), with CPU gather taking `0.45–1.24 ms/tok` (unoptimized `B = 1` multi-site decode `15.00–16.23 ms` vs. `7.84 ms` for Plain `178.3M`).

### 2.3 Positioning Across Related External-Memory Directions

Table 1 reconciles Chorus 2 with closely related external-memory architectures and platform studies using matched units.

| Direction / Representative Studies | Addressing & Stored Entry | Primary Bench & Host Notes | Verified Strength | Distinction / Remaining Gap |
| --- | --- | --- | --- | --- |
| **Static Hashed N-Grams** (Engram [10], Chorus 1 [13], Papers 2–11, 14) | Hashed trailing 2–5-grams $\to$ static CPU vectors | ClimbMix `26.7M` & FineWeb `17M–1B` | Fast CPU gather (`2.3–3.5 s/upd`) | Saturates past `2.4B` (`40B` Engram `0.9062`, `80B` Chorus 1 `0.8935`); suffix collisions limit selective edits |
| **Static Token Experts & Routed Token Vectors** (Hash Layers [33]; Paper 13 [34]) | Token ID $\to$ 1 fixed GPU expert [33] or head-private routed additive vectors [34] | Large-scale LM [33]; ClimbMix [34] | Avoids global hidden-state router collapse; normalized shared readout [34] | Static 1-expert-per-token lacks context routing [33]; additive vectors lag linear matrices (`+15.7 mBPB` at `10B`) |
| **Single-Site Pre-Logit Token Operators** (Papers 21, 23 [20, 21]) | Token ID (+ routing / count-scaled rank) $\to$ pre-logit linear/bilinear matrix | ClimbMix `600M–20B` (`c3p` host sits `~6 mBPB` above default `post_projection[0]` intercept) | Strong single-site parameter efficiency and frequency-tiered scaling | Single exit site misses multi-depth operator reuse (`+8.3 to +9.3 mBPB` in Section 3.2) |
| **Chorus 2 (this work)** | Token ID + product-key routing $\to$ shared multi-depth low-rank linear matrices in CPU RAM | ClimbMix `20M–40B` & FineWeb `17M–133M` | Breaks scaling ceiling (`0.8439` at `40B`, `3.7–4.8x` better $R_{\mathrm{avg}}$), causal cross-depth reuse, selective CPU edits | Prototype BF16 gather throughput (`2.54–12.31 s/upd`); `O(V)` table scaling |
| **Long-Doc Fast Weights & Low-Bit Tables** (Papers 18, 20, 22, 24–26 [22, 28–32]) | Online chunk-level overlays (`<=3.15 MB/doc`) or low-bit host tables | `32K` FineWeb docs (`W17–W32`); ClimbMix `10B` | Strong test-time episodic adaptation; proves master-free INT4 stalls | Tested here via simulated BF16-master INT4 proxy (Section 5.1) and bounded `32K` rank-1 overlay pilot (Section 5.2) |

*Table 1. Positioning of Chorus 2 against prior token-indexed experts, routed token vectors, single-site token operators, low-bit table training, and long-document fast weights.*

---

## 3. Core Scaling, Ablation, Causal Routing, and Held-Out Results

### 3.1 Seven-Baseline Parity and Complete `20M–40B` ClimbMix Scaling

On Chorus 1's `20.7M`-backbone, `76M`-table ClimbMix benchmark (`6,000` updates, `20,480` validation sequences), Chorus 2 (`W_active = 23,464,235` vs. Chorus 1 `23,464,594`, `T = 73,685,248 <= 73,689,088`) reaches **`0.9262 BPB`** (`0.926151`), outperforming all seven baselines reused verbatim from Chorus 1's protocol: Plain (`0.9969 ± 0.0007`), OE (`0.9885 ± 0.0003`), X-gram (`0.9688 ± 0.0007`), Engram (`0.9616 ± 0.0006`), TN-gram (`0.9602 ± 0.0024`), FactorEngram (`0.9565 ± 0.0005`), and Chorus 1 (`0.9473 ± 0.0005`, a **`-0.0211 BPB`** gain).

Across the `20M–40B` scaling grid (`26.7M` active GPU backbone, `6,000` updates, `3.15B` tokens, one deterministic allocation rule with zero per-point tuning), we compute equivalent dense size $N_{\mathrm{eq}}$ by monotone cubic PCHIP [23] through five Plain dense models (`26.7M: 0.9653`, `70.0M: 0.8960`, `115.7M: 0.8666`, `178.3M: 0.8458`, `260.3M: 0.8270 BPB`; strictly zero extrapolation) and trade ratio $R_{\mathrm{avg}} = T / (N_{\mathrm{eq}} - N_0)$.

![ClimbMix table-size scaling 20M to 80B](supplement/figures/fig_scaling_hero.png)
*Figure 1. ClimbMix table-size scaling (`26.7M` GPU backbone, `6,000` updates, `20,480` val sequences): 10-point Chorus 2 (`20M–40B`), 10-point Chorus 1 (`20M–80B`), 9-point Engram (`20M–40B`), 5-point GPU resident MoME (`20M–1.2B`), and five Plain dense references.*

![ClimbMix equivalent dense size and parameter trade ratio](supplement/figures/fig_trade_ratio.png)
*Figure 2. (a) Zero-extrapolation PCHIP equivalent Plain size $N_{\mathrm{eq}}$ vs. table size $T$. (b) Memory-to-backbone trade ratio $R_{\mathrm{avg}} = T / (N_{\mathrm{eq}} - N_0)$ (lower is better).*

| Table Size $T$ | Chorus 2 BPB ($N_{\mathrm{eq}}$ / $R_{\mathrm{avg}}$) | Chorus 1 BPB ($N_{\mathrm{eq}}$ / $R_{\mathrm{avg}}$) | Engram BPB ($N_{\mathrm{eq}}$ / $R_{\mathrm{avg}}$) | MoME BPB ($N_{\mathrm{eq}}$ / $R_{\mathrm{avg}}$) | C2 PTQ INT4 All / Bank ($\Delta$ mBPB) | C2 s/upd (VRAM GB) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `20M` (`17.7M`) | `0.9500` (`32.5M` / `3.1`) | `0.9509` (`32.1M` / `3.3`) | `0.9499` (`32.5M` / `3.1`) | `0.9448` (`34.8M` / `2.3`) | — | `2.54` (`10.34`) |
| `76M` (`73.7M`) | `0.9266` (`44.5M` / `4.1`) | `0.9376` (`38.3M` / `6.4`) | `0.9391` (`37.5M` / `6.8`) | `0.9324` (`41.0M` / `5.1`) | — | `3.03` (`10.63`) |
| `300M` | `0.8978` (`68.1M` / `7.3`) | `0.9246` (`45.8M` / `15.8`) | `0.9268` (`44.4M` / `17.0`) | `0.9201` (`48.8M` / `13.5`) | — | `3.57` (`10.82`) |
| `500M` | `0.8926` (`73.9M` / `10.6`) | — | — | — | `+0.78` / `+0.38` | `2.73` (`10.79`) |
| `600M` (`593.9M`) | `0.8872` (`80.6M` / `11.0`) | `0.9192` (`49.5M` / `26.1`) | `0.9225` (`47.1M` / `29.1`) | `0.9204` (`48.6M` / `27.2`) | — | `4.01` (`11.07`) |
| `1.2B` | `0.8772` (`95.3M` / `17.5`) | `0.9140` (`53.3M` / `45.1`) | `0.9186` (`49.9M` / `51.8`) | `0.9305` (`42.2M` / `77.8`) | — | `4.85` (`11.62`) |
| `2.4B` | `0.8697` (`109.1M` / `29.1`) | `0.9093` (`57.2M` / `78.8`) | `0.9163` (`51.5M` / `96.8`) | — | `+0.67` / `+0.29` | `4.97` (`14.64`) |
| `10B` | `0.8548` (`147.2M` / `83.0`) | `0.9021` (`63.7M` / `270.5`) | `0.9092` (`57.2M` / `328.1`) | — | `+0.55` / `+0.19` | `8.12` (`21.24`) |
| `20B` | `0.8488` (`167.6M` / `142.0`) | `0.8991` (`66.7M` / `500.9`) | `0.9078` (`58.4M` / `631.6`) | — | `+0.55` / `+0.17` | `11.07` (`24.36`) |
| **`40B`** | **`0.8439` (`185.2M` / `252.5`)** | `0.8961` (`69.9M` / `925.7`) | `0.9062` (`59.8M` / `1208.0`) | — | **`+0.55` / `+0.15`** | `12.31` (`26.08`) |
| `80B` | — | `0.8935` (`72.9M` / `1734.8`) | — | — | — | — |
| `20B` dense (`r=128`) | `0.8482` (`169.4M` / `140.2`) | — | — | — | `+0.54` / `+0.14` | `14.70` (`21.53`) |

*Table 2. Complete ClimbMix `6,000`-update scaling grid (mapped row-by-row in `supplement/data/v3_audits/manuscript_to_record_map.json`). PTQ uses group-32 INT4 with FP16 scales.*

### 3.2 Controlled `10B` Ablations, Package Interaction, and Direct Causal Cross-Depth Routing Proof

At fixed `10B` host-RAM budget and `1,500` updates (full configs, surface/bank splits, and curves bundled in `supplement/data/v3_audits/offline_v3_audits.json`), Chorus 2 default (`r = 32, S = 16`, four late sites, `5.64B` surface + `4.36B` operator bank) achieves **`0.92323 ± 0.00005 BPB`** across three seeds (`1337, 2027, 3141`).

![Controlled 10B ClimbMix ablations](supplement/figures/fig_ablations.png)
*Figure 3. Controlled `10B` ablations on ClimbMix (`1,500` updates, $\Delta$ BPB vs. 3-seed Chorus 2 default `0.9232 BPB`).*

- **Token ownership:** Replacing per-token slots with a `10B` global product-key pool degrades loss by `+0.0177 BPB` (`0.9409`), and adding an outer-product load-balancing loss worsens loss to `+0.0248 BPB` (`0.9481`) despite `99.96%` active slots, demonstrating failure of both tested global-pool configurations under identical budget.
- **Linear matrix multiplication vs. additive vectors:** Removing matrix factors (`r = 0`, reallocating host RAM to the surface table) degrades loss by **`+0.0157 ± 0.00025 BPB`** across three paired seeds (`0.9390 ± 0.0003`, $t(2) = 63.36$). Adding a hidden SiLU nonlinearity inside the low-rank branch hurts every tested rank (`+0.0004` at `r = 32`, `+0.0029` at `r = 16`, `+0.0035 BPB` at `r = 8`).
- **Architectural package interaction (depth placement $\times$ routed factored bank):** Because switching from a single dense matrix (`S = 1, r = 128`, `541.1M` bank + `9.459B` surface, no `op_key_proj`) to a `16`-slot factored bank (`S = 16, r = 32`, `4.362B` bank + `5.638B` surface, with `op_key_proj`) simultaneously changes slot routing, capacity allocation, parameterization, and key projection, we interpret the `2x2` comparison as a **package interaction** rather than an isolated routing effect:
  - *Pre-logit static dense* (`541.1M` bank, `0.9326 BPB`, `+0.0093`, still `0.0064 BPB` ahead of `r = 0` routed vectors);
  - *Pre-logit routed factored* (`4.362B` bank, `0.9316 BPB`, `+0.0083`, saving `0.0010 BPB`);
  - *Multi-site static dense* (`541.1M` bank read across all four late sites, `0.9300 BPB`, `+0.0067`, saving `0.0026 BPB`);
  - *Chorus 2 default* (multi-site + routed factored, `0.9232 BPB`), saving **`0.0093 BPB`**—`2.6x` larger than the sum of the two single-axis changes (`0.0036 BPB`).
  Holding the `5.64B` surface table strictly fixed separates marginal rank vs. slot returns: cutting rank `r = 32 -> 8` at `S = 16` (`6.8B` total, `0.9299 BPB`) costs `+0.0067 BPB` (`~2.1 mBPB/B`), whereas doubling slots `S = 16 -> 32` at `r = 32` (`14.4B` total, `0.9212 BPB`) gains `-0.0020 BPB` (`~0.45 mBPB/B`).
- **Direct causal cross-depth routing intervention (zero retraining):** Low observational route overlap (`4.6%–14.4%` pairwise top-1 overlap across `{4, 6, 8, pre-logit}` on `20B` dense; `33.0%–54.1%` across `{10, 12, 14, 16, pre-logit}` on `133.3M 10x` FineWeb) does not by itself prove causal reliance on cross-depth route diversity. We therefore apply zero-retraining interventions (`256` validation sequences, `2,000` paired bootstrap draws, `max_parameter_drift = 0.0`, `supplement/data/v3_audits/cross_depth_*.json`) that keep every parameter and token-owned slot intact while altering only cross-depth routing:
  - **Clamping all later sites to the earliest operator site's exact `(top-2 slots, weights)`** (`100.0%` forced overlap) degrades validation BPB by **`+61.00 mBPB [+59.12, +62.98]`** on `20B` dense ClimbMix (`0.8359 -> 0.8969 BPB`; `opbank_off` upper bound `+703.46 mBPB`) and **`+3.26 mBPB [+2.97, +3.56]`** on `133.3M 10x` FineWeb (`1.0600 -> 1.0633 BPB`).
  - **Swapping earliest and latest site routes** (`L4 <-> pre-logit` / `L10 <-> pre-logit`) degrades BPB by **`+40.49 mBPB [+39.03, +41.87]`** on `20B` ClimbMix and **`+6.31 mBPB [+5.90, +6.72]`** on `133.3M 10x` FineWeb.
  This directly proves causally that deeper sites rely on selecting distinct slots from the shared token-owned bank.

### 3.3 Four-Rung FineWeb Ladder, Untouched Zero-Overlap Splits, Multi-Seed Confirmation, and CORE-22 Uncertainty

To test backbone-scale transfer without ClimbMix's fixed-token bias, we evaluate four FineWeb scales (`17.1M, 50.4M, 85.3M, 133.3M` common parameters, `V = 1,024`, `15` training tokens/parameter, `60,568` validation sequences, 22-task DCLM CORE-22 [24]). All 24 Table 3 records—including `85.3M 2x`, `133.3M 2x`, and `133.3M 10x` Chorus 2—have complete configs, learning curves, and 22-task scores bundled and mapped in `supplement/data/v3_audits/`.

![FineWeb backbone-size scaling ladder](supplement/figures/fig_fineweb_ladder.png)
*Figure 4. FineWeb validation BPB (a) and normalized 22-task CORE-22 score (b) across `17.1M–133.3M` (with `1B` baselines carried from Chorus 1) at matched `2x` and `10x` table ratios.*

| Backbone (Layers) | Plain BPB / CORE-22 | Engram `2x` BPB / CORE-22 | Chorus 1 `2x` BPB / CORE-22 | Chorus 2 `2x` BPB / CORE-22 | Chorus 1 `10x` BPB / CORE-22 | Chorus 2 `10x` BPB / CORE-22 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `17.1M` (9L) | `1.4529` / `0.0548` | `1.4066` / `0.0425` | `1.3850` / `0.0538` | **`1.3828`** / **`0.0572`** | `1.3621` / `0.0478` | **`1.3397`** / **`0.0565`** |
| `50.4M` (12L) | `1.2593` / `0.0679` | `1.2248` / `0.0740` | `1.2127` / `0.0610` | **`1.1994`** / **`0.0755`** | `1.1973` / `0.0732` | **`1.1702`** / **`0.0856`** |
| `85.3M` (15L) | `1.1894` / `0.0837` | `1.1571` / `0.0899` | `1.1518` / `0.0911` | **`1.1343`** / **`0.0948`** | `1.1364` / `0.0960` | **`1.1145`** / **`0.1075`** |
| `133.3M` (18L) | `1.1365` / `0.0954` | `1.1069` / `0.1039` | `1.1002` / `0.1086` | **`1.0894`** / **`0.1195`** | `1.0900` / `0.1157` | **`1.0689`** / **`0.1185`** |

*Table 3. Token-budget-matched FineWeb scaling ladder (`15` tokens/common parameter). CORE-22 reports the pinned public chance-normalized score.*

**Separated CORE-22 normalized vs. raw uncertainty (`10,000` paired 22-task bootstrap draws).** Distinguishing normalized public CORE-22 from mean raw task accuracy (`supplement/data/v3_audits/offline_v3_audits.json`): across the `24` matched Chorus 2 contrasts in Table 3, **`12/24` normalized CORE-22 intervals** and **`10/24` raw-accuracy intervals** are strictly positive. Specifically, normalized CORE-22 95% CIs exclude zero for `133.3M 2x` vs. Plain (`+2.41 pp [+1.01, 3.97]`, $t(21) = 3.10$), Engram `2x` (`+1.56 pp [+0.41, 2.72]`, $t = 2.55$), and Chorus 1 `2x` (`+1.09 pp [+0.09, 2.13]`, $t = 2.06$), as well as `50.4M`, `85.3M`, and `133.3M 10x` vs. Plain (`+1.77`, `+2.39`, `+2.31 pp`) and Engram `2x` (`+1.16`, `+1.77`, `+1.45 pp`). By contrast, `10x` Chorus 2 vs. `10x` Chorus 1 normalized CORE-22 intervals cross zero on individual rungs (`50.4M`: `+1.24 pp [-0.24, 2.99]`; `85.3M`: `+1.16 pp [-0.35, 2.51]`; `133.3M`: `+0.27 pp [-0.76, 1.26]`, raw `+0.16 pp [-0.59, 0.89]`), so downstream accuracy gains over `10x` Chorus 1 remain directionally positive (`4/4` rungs) but noisy at single-seed 22-task sample size.

**Independently held-out untouched splits and explicit overlap checks (`supplement/data/v3_audits/heldout_*.json`).** To verify that large-table gains are not artifacts of development-set reuse or training overlap:
1. **FineWeb untouched shard `145` (`2,048` 1,024-token sequences, strictly outside training shards `0..20`):** Running an exact rolling-hash 32-token overlap check against all training shards `0..20` isolates `1,752 / 2,048` sequences with **strictly zero 32-token overlap** with training. On this zero-overlap subset (and across all `2,048` rows), matched `10x` Chorus 2 preserves **`97%–99%`** of its validation lead over matched `10x` Chorus 1 at every scale:
   - `17.1M 10x`: `1.3225` vs. `1.3444 BPB` (**`-21.90 mBPB`** zero-32tok; all `2,048`: `-21.88 [-22.51, -21.25]`);
   - `50.4M 10x`: `1.1612` vs. `1.1880 BPB` (**`-26.76 mBPB`** zero-32tok; all `2,048`: `-26.74 [-27.32, -26.21]`);
   - `85.3M 10x`: `1.1092` vs. `1.1309 BPB` (**`-21.77 mBPB`** zero-32tok; all `2,048`: `-21.77 [-22.28, -21.26]`);
   - `133.3M 10x`: `1.0671` vs. `1.0875 BPB` (**`-20.45 mBPB`** zero-32tok; all `2,048`: `-20.26 [-20.72, -19.79]`), and `133.3M 2x` Chorus 2 (`1.0844`) still beats `133.3M 10x` Chorus 1 (`1.0875`) at one-fifth the table size (`-3.15 mBPB`).
2. **ClimbMix deduplicated confirmation split (`shard 6540`, `20,480` sequences, exact `blake2b-256` document deduplication excluding all `6,340,861` unique texts across training shards `0..73`, validation shard `6542`, and shard `9`):** On this untouched split, `6,000`-update `20B` dense Chorus 2 achieves **`0.8489 BPB`** (`+0.63 mBPB` above `val_20480 = 0.8482`), closely matching the `+0.16` to `+0.61 mBPB` development-to-confirmation shift observed across three-seed `6,000`-update ClimbMix reference baselines (`Plain`: `0.9657 ± 0.0002`, `Engram 600M`: `0.9235 ± 0.0012`, `MoME 600M`: `0.9205 ± 0.0004`, `Chorus 1 600M`: `0.9139 ± 0.0001`).

**Multi-seed FineWeb confirmation (`supplement/data/v3_audits/multiseed_fineweb.json`).** To verify that the FineWeb `10x` advantage over Chorus 1 is not sensitive to initialization or data-order seed, we train matched fresh seeds under the identical `15`-tokens/parameter budget, `60,568`-row validation split, `22`-task CORE-22 protocol, and untouched shard `145` (`2,048` rows):
- **`17.1M 10x` (three paired seeds: `2027`, `1337`, `3141`):** Chorus 2 achieves `1.3385 ± 0.0008 BPB` (`1.3397`, `1.3389`, `1.3370`) versus Chorus 1 `1.3616 ± 0.0003 BPB` (`1.3621`, `1.3617`, `1.3609`), a paired advantage of **`-23.06 ± 0.48 mBPB`** (`sd = 0.82 mBPB`; per-seed `-22.38`, `-22.83`, `-23.98 mBPB`). On untouched shard `145`, Chorus 2 leads by **`-22.60 ± 0.59 mBPB`** (`1.3203 ± 0.0010` vs. `1.3429 ± 0.0004`; per-seed `-21.88`, `-22.14`, `-23.78 mBPB`). On CORE-22, normalized scores average `0.0542 ± 0.0035` vs. `0.0485 ± 0.0004` (`+0.57 ± 0.34 pp`; per-seed `+0.87`, `-0.10`, `+0.94 pp`) and raw accuracy averages `0.2491 ± 0.0029` vs. `0.2439 ± 0.0012` (`+0.52 ± 0.31 pp`).
- **`50.4M 10x` (two paired seeds: `2027`, `1337`):** Chorus 2 achieves `1.1709 ± 0.0007 BPB` (`1.1702`, `1.1716`) versus Chorus 1 `1.1981 ± 0.0008 BPB` (`1.1973`, `1.1989`), a paired advantage of **`-27.24 ± 0.08 mBPB`** (`sd = 0.11 mBPB`; per-seed `-27.16`, `-27.31 mBPB`). On untouched shard `145`, Chorus 2 leads by **`-26.73 ± 0.00 mBPB`** (`1.1596 ± 0.0008` vs. `1.1864 ± 0.0008`; per-seed `-26.74`, `-26.73 mBPB`). On CORE-22, normalized scores average `0.0841 ± 0.0015` vs. `0.0745 ± 0.0013` (`+0.96 ± 0.28 pp`; per-seed `+1.24`, `+0.69 pp`) and raw accuracy averages `0.2709 ± 0.0012` vs. `0.2647 ± 0.0012` (`+0.62 ± 0.24 pp`).

Seed-to-seed variance on FineWeb language modeling is tiny (`sd <= 0.82 mBPB` against a `23–27 mBPB` effect, replicating `98%` on untouched shard `145`), whereas CORE-22 shows expected small-model seed variance while remaining positive on `4/5` individual seed pairs and both multi-seed means.

---

## 4. Mechanistic Geometry, Localization, and Preservation-Constrained CPU Editing

### 4.1 Functional Rank Truncation and Per-Head Input-vs.-Output Geometry

Post-hoc exact weight SVD truncation (`2,048`-sequence audit subsets) shows that stored operator rank is functionally active, especially on frequent anchor tokens:
- **ClimbMix `20B` dense (`r = 128`, clean `0.8397 BPB`, `515,349` accessed rows):** Truncating all operator matrices to `r = 32` costs `+7.01 mBPB` overall (`D0: +3.28` vs. `D9: +8.09 mBPB`, `2.5x`), falling to `+1.22 mBPB` at `r = 64` and `+0.13 mBPB` at `r = 96`, while zeroing the bank hurts rare anchors most (`D0: +1,240.8` vs. `D9: +366.3 mBPB`). Unweighted weight SVD incurs slightly less NLL loss than pooled activation-weighted SVD at every rank (`+7.01` vs. `+7.49 mBPB` at `r = 32`); because the two decompositions optimize different reconstruction norms rather than downstream NLL directly, we treat this as a descriptive diagnostic rather than a proof against shared activation covariance.
- **FineWeb `50.4M 10x` (`r = 16`, clean `1.1795 BPB`, `41,272` accessed rows):** Replicates the `2.0–3.4x` frequency gradient (`r = 4: +12.64 mBPB`, `D1: +3.87` vs. `D9: +13.10 mBPB`; `r = 8: +3.41 mBPB`, `D1: +1.88` vs. `D9: +3.85 mBPB`), with group-32 INT4 operator-bank quantization error remaining decile-flat (`+0.04–0.17 mBPB` on `20B`; `+0.09 mBPB` on `50.4M`).
- **Per-head $U$-vs.-$V$ asymmetry (`supplement/data/s3b_asymmetry/`):** Unpooling per head under forward orientation $y = z M$ ($M = U V^\top$) reveals stronger input-sensor than output-payload concentration: on `20B` dense, top-64 input-sensor energy exceeds output-payload energy by `2.3x` in excess over the `50%` random baseline (balanced `67.26%` vs. `59.63%`; frequency-weighted `65.58%` vs. `56.70%`; leave-one-token-out `D0`: `64.57%` vs. `56.86%`), replicating on `133.3M 10x` (`70.90%` vs. `68.05%`; LOO `D0`: `66.50%` vs. `62.60%`). On `144` colliding `"is"` prompts (`133.3M 10x`, 5 sites $\times$ 8 heads), private `U_is` at `r = 32` cuts same-domain Gram interference `2.9x` below LOO shared PCA at matched rank (`0.0243` vs. `0.0707`), while byte-matched shared LOO PCA (`2r = 64`) cuts interference `1.50–2.27x` below private `r = 32` (`all_144: 0.4009 -> 0.1767`; `recalled_42: 0.0243 -> 0.0162`) and semi-orthogonal random projections reach `0.0139`.

### 4.2 Preservation-Constrained CPU-Only Editing, Common-Cohort Frontier, and Subject-Span Localization

**Colliding-suffix controllability benchmark (`144` prompts, six domains, all ending in `"is"`).** To test worst-case single-token controllability when `24` prompts per domain share an identical 5–7-token trailing suffix, we edit *only* host-RAM rows at the final token with all GPU weights frozen and restore weights bit-for-bit (`max_abs_diff = 0.0`) after every trial. For Chorus 2, Adam optimizes small target residuals $\delta_\ell$ jointly across late sites, then solves a regularized covariance-weighted linear update per accessed slot:

$$
\Delta W_{x_t,j,s} = \Delta Y \left(K^\top C_{\mathrm{reg}}^{-1} K + \epsilon_g \bar g I\right)^{-1} K^\top C_{\mathrm{reg}}^{-1},
\qquad
C_{\mathrm{reg}} = C + \lambda \bar c I \quad (\lambda = 0.05,\ \epsilon_g = 10^{-3}),
$$

refactors $W' = V U^\top + \Delta W$ via truncated SVD, writes BF16 deltas back to host RAM, and compares **known-neighbor preservation** ($C$ includes same-domain non-target prompts + `20` unrelated `"is"` sentences) against a strict **blind control** ($C$ uses only the `20` unrelated sentences), alongside out-of-sample cross-domain `"is"` retention and `20` held-out everyday `"is"` sentences. For Chorus 1 and routed additive (`r = 0`) baselines, we sweep an explicit same-domain KL preservation weight $\lambda \in \{0, 0.5, 2, 10, 50\}$.

![Selective CPU-only knowledge editing Pareto frontier](supplement/figures/fig_knowledge_editing.png)
*Figure 5. (a) Preservation-aware Pareto frontier ($\lambda \in \{0, 0.5, 2, 10, 50\}$) for Chorus 1 and routed additive (`r = 0`) baselines vs. Chorus 2 (`85.3M` and `133.3M 10x`). (b) Confident Selective@80% flip rate and cross-domain `"is"`-ending retention.*

Because each model recalls a slightly different subset of the `144` prompts (`42/144` for `133.3M 10x` Chorus 2 vs. `28/144` for capacity-matched `133.3M 10x` Chorus 1), Table 4 reports BOTH the full per-model recalled pools and the **exact common cohort of `26/144` prompts recalled by both `133.3M 10x` models**, with exact denominators and 95% Wilson / prompt-cluster bootstrap CIs (`supplement/data/v3_audits/offline_v3_audits.json`).

| Cohort & Model / Protocol | Raw Flip | Sel@80 All [95% CI] | Sel@80 Conf. [95% CI] | Conf. Same-Domain Ret. [95% CI] | Med. KL | Cross-Domain Conf. Ret. | Held-Out Everyday KL |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **Common cohort (`26/144` shared recalled)** | | | | | | | |
| Chorus 1 `133.3M 10x` ($\lambda = 0$) | `26/26` | `1/26` (`3.8% [0.7, 18.9]`) | `1/23` (`4.3% [0.8, 21.0]`) | `32.5% [22.0, 43.2]` | `0.7819` | `98.9%` | `0.0000` |
| Chorus 1 `133.3M 10x` (best Pareto $\lambda = 50$) | `23/26` | `7/26` (`26.9% [13.7, 46.1]`) | `16/23` (`69.6% [49.1, 84.4]`) | `90.2% [83.3, 96.0]` | `0.0144` | `99.3%` | `0.0000` |
| Chorus 2 `133.3M 10x` (blind) | `26/26` | `1/26` (`3.8% [0.7, 18.9]`) | `4/25` (`16.0% [6.4, 34.7]`) | `45.0% [34.1, 56.1]` | `0.0651` | `90.8%` | `0.0013` |
| **Chorus 2 `133.3M 10x` (known)** | **`26/26`** | **`23/26` (`88.5% [71.0, 96.0]`)** | **`25/25` (`100.0% [86.7, 100.0]`)** | **`98.2% [96.0, 100.0]`** | **`0.0015`** | **`99.4%`** | `0.0019` |
| **Full recalled cohorts (own recalls)** | | | | | | | |
| Chorus 1 `150.5M` ($\lambda = 50$ / $\lambda = 0$) | `24/44` / `46/46` | `19/44` / `0/46` | `19/43` / `2/44` | `95.9%` / `19.9%` | `0.0154` / `1.067` | `100.0%` / `99.7%` | `0.0000` |
| Additive routed `r=0` `150.5M` ($\lambda = 0.5$ / $0$) | `16/45` / `44/45` | `3/45` / `2/45` | `5/44` / `5/44` | `67.8%` / `25.9%` | `0.0916` / `1.557` | `94.5%` / — | `0.0078` |
| Chorus 2 `85.3M 10x` (known / blind) | `28/28` / `28/28` | `16/28` / `6/28` | `25/25` / `19/25` | `100.0%` / `81.6%` | `0.0019` / `0.0169` | `99.6%` / `99.2%` | `0.0008` / `0.0007` |
| Chorus 2 `133.3M 10x` (known / blind) | `42/42` / `42/42` | `38/42` / `3/42` | `39/40` / `10/40` | `97.7%` / `49.0%` | `0.0016` / `0.0639` | `98.9%` / `91.6%` | `0.0019` / `0.0013` |

*Table 4. Colliding-suffix CPU-only editing on both the exact `26`-prompt common cohort (`133.3M 10x`) and full model-recalled cohorts. Zero GPU weights are modified.*

Two bounded conclusions follow directly from Table 4: (i) on the identical `26`-prompt common cohort, Chorus 2 known-neighbor linear updates strictly dominate Chorus 1's best KL-preservation sweep with non-overlapping 95% Wilson CIs on both Sel@80 All (`[71.0, 96.0]` vs. `[13.7, 46.1]`) and Sel@80 Conf. (`[86.7, 100.0]` vs. `[49.1, 84.4]`) at `10x` lower median KL (`0.0015` vs. `0.0144`); and (ii) the sharp drop under blind preservation (`4/25` Conf. on `133.3M 10x`, `19/25` on `85.3M 10x`) shows that high selectivity reflects the effectiveness of fitted covariance-nullspace preservation in a linear matrix space, *not* unconstrained collateral-free editing.

**In-context counterfactual override faithfulness (`supplement/data/editing_and_override/`).** Across `128` in-context copy prompts plus pooled explicit-fiction and direct-update counterfactual overrides on each model's recalled facts, `133.3M 10x` Chorus 2 achieves `15.6%` copy accuracy (`6.2%` for `133.3M 10x` Chorus 1, `10.9%` for `150.5M` Plain/Chorus 1) and **`98.8%` pooled counterfactual override (`+2.59` margin, `43/144` recalled)** vs. `96.4%` (`+1.72` margin, `28/144`) for `133.3M 10x` Chorus 1 and `97.9%` (`+1.93`, `24/144`) for `150.5M` Plain. Under complete memory bypass, `133.3M 10x` Chorus 2 retains `61.6%` top-1 override accuracy (`-22.1 pp` binary drop), whereas both `133.3M 10x` and `150.5M` Chorus 1 collapse to `0.0%` top-1 override, confirming that late-layer linear operators preserve native in-context override circuits.

**Zero-optimization localization and subject-token editing (`supplement/data/editing_and_override/rome_localization_subject_editing.json`).** To separate where facts natively reside from final-token controllability, we run zero-optimization causal knockouts across `336` factual prompts (`144` six-domain prompts + `192` relation-first and subject-first entity-attribute prompts) and subject-token editing on matched `133.3M 10x` checkpoints. Unmodified Chorus 2 recalls **`84/336` (`25.0%`)** vs. `64/336` (`19.0%`) for Chorus 1 and `55/336` (`16.4%`) for `150.5M` Plain. Turning off both tables removes `70.2%` (`59/84`) of Chorus 2's recalls (`-0.589 -> -1.043` mean margin, matching Plain `-1.031`), including `29/32` (`90.6%`) of facts recalled uniquely by Chorus 2. Position-resolved knockouts localize intact recall onto the **subject span** in the early surface table (`+1.23` target-logit drop, `4.5x` Chorus 1's `+0.27` despite a `41%` smaller surface table: `787M` vs. `1.33B`), whereas final-token knockouts have near-zero effect (`-0.01` surface, `+0.05` operator bank). Modifying *only* the subject-span rows of Chorus 2's late operator bank (`L10–L16`, never touching prompt endings, bit-exact restore `0.0`) achieves **`96.0%` (`48/50`) pairwise preference efficacy** (`P(new) > P(old)`, `+4.32` margin—strictly distinct from `32.0%–36.0%` full-candidate top-1 under the pairwise hinge objective), **`61.0%` unseen-ending paraphrase pairwise transfer** (`46.2%` relation-first, `77.1%` subject-first), **`88.9%` same-entity retention**, **`99.2%` other-entity retention**, and `0.000` unrelated KL—delivering **`2.7x` higher paraphrase transfer than matched Chorus 1** (`54.7%` vs. `20.0%` pairwise; `24.0%` vs. `18.0%` top-1) on the `25`-fact common cohort. (A targeted 10-trial matched-norm diagnostic replacing the pairwise hinge with a full-candidate margin objective `logit(new) - max_{c != new} logit(c) >= 1.5` lifts strict top-1 on pairwise-only misses from `0/10` to `10/10` with `100%` same-entity retention and `0.000` unrelated KL, indicating the `96% -> 36%` gap reflects the pairwise edit objective rather than an operator-bank writing ceiling.)

---

## 5. Quantized-Read Fidelity Proxy and Bounded `32K` Fast-Weight Adaptation Pilot

### 5.1 Simulated BF16-Master + Dirty-Row INT4 Quantized-Read Proxy

In larger runs, BF16 host-to-GPU row gathers exceed half of step time. Whereas Paper 18 [22] showed that eliminating BF16 master weights stalls low-bit training from optimizer dead-zones, we evaluate a **numerical quantized-read proxy** (`code/dirty_row_sr_int4.py`): Ember updates full BF16 master weights in CPU RAM while forward and backward read from a lazy dirty-row cache holding **dequantized BF16 values** quantized per group of `32` with **FP32 scales** (retaining `8,724,152,320 B = 2 B/param` in this simulation, with exact within-step forward/backward transpose consistency). Note that actual nibble packing and device-side unpacking are not yet implemented: a real packed group-32 wire format yields a **prospective** reduction of **`3.200x`** with FP32 scales (`160/512` bits) or **`3.556x`** with FP16 scales (`144/512` bits, matching our Section 3.1 PTQ numerics). We compare deterministic round-to-nearest vs. per-step stochastic rounding at matched `10B r = 32, 1,500u` ClimbMix against the exact BF16 baseline (`0.923240 BPB`, `M_max_abs = 102.0`, `7.98 s/upd`).

| Quantized-Read Arm (`10B r=32, 1,500u`) | `val@500` | `val@1000` | Final `val_20480` BPB | $\Delta$ vs. BF16 (mBPB) | `256`-Row Cache / BF16 Master | `M_max_abs` | `store_off` ($\Delta$ BPB) | Prototype `s/upd` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Matched BF16 baseline | `1.043227` | `0.970486` | `0.923240` | `0.000` | — | `102.0` | `+0.382` | `7.98` |
| **Nearest-INT4 simulated read cache** | `1.044319` | `0.970211` | **`0.923348`** | **`+0.108`** | `0.919666` / `0.919556` | **`96.5`** | `+0.380` | `17.68` |
| **SR-INT4 simulated read cache** | `1.043268` | **`0.970223`** | **`0.923425`** | **`+0.185`** | `0.919468` / **`0.919278`** | `101.0` | `+0.375` | `38.85` |

*Table 5. Simulated group-32 INT4 quantized-read fidelity with BF16 host masters (`supplement/data/s1_1_wire_cache/`). Prototype step times reflect unfused Python/CPU dirty-row re-quantization in dequantized BF16 storage, not measured packed PCIe transfer.*

Both simulated quantized-read arms stay well within `+0.2 mBPB` of BF16 (`+0.108` nearest, `+0.185` SR; zero `M_max_abs` inflation, `active_slot_frac = 1.0`). On the `256`-row probe, nearest-INT4 shows `~0.000 mBPB` training-dynamics drift (`cache - master = +0.110 mBPB`), whereas SR-INT4's BF16 masters end `-0.278 mBPB` tighter before higher eval-time rounding variance reverses the endpoint. Instrumentation also exposes a critical systems constraint: at `V = 8,192` and `524k` tokens/update, **`94.3%` (`~494k / 524k`) of operator-bank rows are dirty every step**, so unfused Python refresh slows training `2.22x` (nearest) and `4.87x` (SR). Deterministic nearest-INT4 is therefore preferred numerically, while turning its prospective `3.20–3.56x` wire ratio into actual speedup requires fusing packed nibble quantization into C++/OpenMP Ember writeback and unpacking on GPU.

### 5.2 Bounded Zero-Retraining `32K` Fast-Weight Adaptation Pilot

To test whether pretrained operator-bank rows support bounded-state online adaptation over `32K`-token documents without retraining (connecting to Papers 20, 22, 24–26 [28–32]), we run a bounded zero-retraining pilot on our frozen `133.3M 10x` Chorus 2 checkpoint (`code/run_route_s4_pilot.py`) across `16` locked FineWeb documents (`>= 32,768` tokens, disjoint `4`-doc hyperparameter calibration; `262,144` scored positions over chunks `W17–W32`, tokens `16,384..32,767`; strictly per-token causal `RMSNorm`; live state strictly `<= 3,151,876 B/doc` including `int64` row IDs; exact `W1 == 0.0` reset at every document boundary).

**Explicit overlay parameterization, update rule, and eviction policy.** Each adapted arm maintains a sparse BF16 document-local overlay over routed bank row IDs $\mathcal{A}$:
- *Static-prefix Chunk-TTT* (`11,938` rows, width $d_h = 128$, $\eta = 0.12, \gamma = 0.99$): adds a zero-initialized vector $\delta b_i \in \mathbb{R}^{d_h}$ to gathered prefix rows.
- *Rank-1 operator Chunk-TTT* (`6,061` rows, width $2 d_h = 256$, $\eta = 0.06, \gamma = 0.99$): adds an FP32 rank-1 linear overlay $\sum_{s \in \mathcal{I}} w_s \, \delta v_{i_s} (\delta u_{i_s}^\top z)$ onto the frozen operator readout ($\delta u_i$ unit-norm Gaussian, $\delta v_i = 0$ at admission).
- *Score-then-adapt commit and eviction:* After scoring chunk $c$ (`1,024` tokens) causally, the overlay admits the most frequently routed rows from chunk $c$ up to row capacity, retains non-overlapping prior rows in sorted row-ID order up to remaining capacity (evicting excess entries), computes chunk NLL gradients $G_i = \nabla_{\theta_i} \mathcal{L}_c$, and applies RMS-normalized decayed steps $\theta_i \leftarrow \gamma \theta_i - \eta G_i / \mathrm{RMS}(G_i)$ cast back to BF16. The closed-form *rank-1 delta-rule* control (`6,061` rows, $\eta = 0.12, \gamma = 0.95, \rho = 0.01$) solves $(X_i^\top X_i + \rho I) u = -X_i^\top G_i q$ along the leading residual direction $q$ and truncates the decayed outer-product sum to rank 1 via exact $2 \times 2$ SVD.

We stratify `W17–W32` positions by prior in-document bigram history: `SameCont-Pure` (bigram seen earlier exclusively with the same continuation), `MultiCont-Hit` (seen earlier with multiple continuations including the current one), `DiffCont-Switch` (seen earlier only with different continuations), and `Unseen` (bigram unseen earlier in the document).

| Bounded `32K` Pilot Arm (`16` locked docs, `W17–W32`) | BPB | $\Delta$ vs. Native (mBPB, 95% CI) | Wins | `SameCont-Pure` | `MultiCont-Hit` | `DiffCont-Switch` | `Unseen` | State (B/doc) | `W1` diff | `ms/chunk` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| (0) Native frozen (`133.3M 10x`) | `1.105994` | `0.000` | — | `0.4262` | `1.0332` | `1.6033` | `1.1663` | `0` | `0.0` | `179.5` |
| (1) Sparse static-prefix Chunk-TTT (`\delta b`) | `1.102814` | `-3.180 [-4.858, -1.997]` | `16/16` | `-6.43 m` | `-7.06 m` | `-1.30 m` | `-1.59 m` | `3,151,632` | `0.0` | `428.4` |
| **(2) Sparse rank-1 operator Chunk-TTT (`\delta u, \delta v`)** | **`1.082283`** | **`-23.711 [-29.862, -17.790]`** | **`16/16`** | **`-79.30 m`** | **`-84.08 m`** | `+11.12 m` | **`-3.64 m`** | `3,151,720` | `0.0` | **`388.0`** |
| (3) Sparse rank-1 operator Delta-Rule (`\delta u, \delta v`) | `1.105925` | `-0.069 [-0.127, -0.016]` | `13/16` | `-0.23 m` | `-0.14 m` | `-0.01 m` | `-0.06 m` | `3,151,720` | `0.0` | `785.4` |

*Table 6. Zero-retraining `32K` bounded-state adaptation pilot (`supplement/data/route_s4_32k/route_s4_results.json`).*

In this bounded pilot, the rank-1 operator Chunk-TTT overlay improves over frozen native by **`-23.711 mBPB`** (`16/16` docs) and over the equal-state static-prefix overlay by **`-20.531 mBPB [-25.748, -15.565]` (`16/16` docs)** while running slightly faster (`388.0` vs. `428.4 ms/chunk`) with zero unseen-vocab damage (`-3.64 mBPB`). Because gains are similarly large on `SameCont-Pure` (`-79.30 mBPB`) and `MultiCont-Hit` (`-84.08 mBPB`) and the two overlays differ in parameterization and injection path, we treat this as a promising bounded pilot rather than isolated proof of context disambiguation—especially given two clear negative boundaries: unconstrained rank-1 gradient writes incur a **`+11.12 mBPB`** `DiffCont-Switch` tax on first-time continuation switches, and the unnormalized closed-form delta-rule control is nearly inert (`-0.069 mBPB`) at $\rho = 0.01$.

---

## 6. Reproducibility, Scope, and Limitations

### 6.1 Inspectable Supplement and Honest Reproducibility Scope

To keep the supplement below the `2,000,000`-byte compressed and expanded archive limits, `supplement.zip` separates two tiers cleanly:
1. **Self-contained runnable code and stdlib verification:** `code/chorus2_opbank.py`, `code/ember_optim.py`, `code/analysis_methods.py`, `code/dirty_row_sr_int4.py`, `code/test_reference_bundle.py` (requires PyTorch), and `verify_v2_bundle.py` (Python stdlib only, checking all SHA-256 hashes, paired statistics, PCHIP ratios, CORE-22 contrasts, common-cohort editing counts, and byte caps).
2. **Retained primary records and checkpoint-dependent harnesses:** Full configurations, learning curves, per-task CORE-22 scores, cross-depth causal clamping JSONs, zero-overlap held-out evaluations, per-head spectral audits, and per-fact editing/override outcomes (`data/`), indexed by `data/v3_audits/manuscript_to_record_map.json`. The evaluation harnesses `code/chorus_functional_kit/functional_kit.py` (which takes a model-specific editing callback) and `code/run_route_s4_pilot.py` (which adapts a separately supplied FineWeb checkpoint via `--source-root`) document the exact intervention logic but do not reproduce multi-hour GPU pretraining or checkpoint runs inside the `1.8 MB` supplement.

### 6.2 Limitations

1. **Prototype throughput and packed-wire gap:** Unfused multi-site launches and BF16 PCIe streaming make prototype training slower than plain or static n-gram baselines (`2.54–12.31 s/upd` on ClimbMix) and increase transient training VRAM (`10.3–26.1 GB`) despite zero persistent GPU table memory and flat `0.136 GB` serving VRAM. Converting Section 5.1's numerical INT4 fidelity into measured PCIe speedup requires fused C++/OpenMP packed-nibble writeback and GPU unpacking.
2. **Vocabulary-linear allocation and RAM-vs.-PCIe trade-off:** Uniform `V * H * S` storage scales linearly with $V$. First-order post-hoc SVD pre-screens (`code/route_s6_tiered_bank/analyze_tiered_rank_pareto.py`) indicate that frequency-tiered rank schedules cut `20B` truncation loss `2.65x` at `0.75x` uniform RAM yet *increase* uncached PCIe traffic `1.45–1.73x` because `D9` carries `66.0%` of ClimbMix tokens (`53.5%` FineWeb); pinning hot `D9` while tiering cold `D0–D8` remains future trained validation at `V = 65k–200k`.
3. **Seed coverage and backbone scale:** Complete ClimbMix `20M–40B` scaling curves use one seed per table size (anchored by 3-seed `10B` controls and our multi-seed FineWeb confirmations); a `1B + 20B` FineWeb training run remains in progress outside this paper's scope.
4. **Editing and adaptation scope:** Editing results establish preservation-constrained single-fact controllability on `85.3M` and `133.3M` models; unconstrained blind selectivity is much lower (`16%–76%`), and sequential multi-fact edit streams at `1B+` scale remain open.

---

## References

[1] Geva et al. (2021). Transformer Feed-Forward Layers Are Key-Value Memories. EMNLP.
[2] Dai et al. (2022). Knowledge Neurons in Pretrained Transformers. ACL.
[3] Meng et al. (2022). Locating and Editing Factual Associations in GPT (ROME). NeurIPS.
[4] Allen-Zhu & Li (2025). Physics of Language Models: Part 3.3, Knowledge Capacity Scaling Laws. ICLR.
[5] Shazeer et al. (2017). Outrageously Large Neural Networks: The Sparsely-Gated Mixture-of-Experts Layer. ICLR.
[6] Fedus et al. (2022). Switch Transformers: Scaling to Trillion Parameter Models with Simple and Efficient Sparsity. JMLR.
[7] Hwang et al. (2024). Pre-gated MoE: An Algorithm-System Co-Design for Fast and Scalable Mixture-of-Expert Inference. ISCA.
[8] Huang et al. (2025). Over-Tokenized Transformer: Vocabulary is Generally Worth Scaling.
[9] Yu et al. (2025). Scaling Embedding Layers in Language Models (SCONE).
[10] DeepSeek-AI (2026). Conditional Memory via Scalable Lookup: A New Axis of Sparsity for Large Language Models (Engram).
[11] TN-gram (2026). Tensor-Network N-Gram Embeddings.
[12] FactorEngram (2026). Factorized Conditional N-Gram Memory.
[13] Chorus 1 (2026). Shared Offloaded N-Gram Memory Tables for Language Models.
[14] Ember (2026). Low-Memory Factored Second-Moment Optimization for Offloaded Embedding Tables.
[15] Lample et al. (2019). Large Memory Layers with Product Keys (PKM). NeurIPS.
[16] He, X. O. (2024). Mixture of A Million Experts (PEER). https://arxiv.org/abs/2407.04153
[17] Huang et al. (2025). Ultra-Sparse Memory Network (UltraMem). ICLR.
[18] Berges et al. (2025). Memory Layers at Scale.
[19] MoME (2026). Mixture-of-Memory Embeddings.
[20] `hebbian_trace`. Normalized Pre-Logit Bilinear Weight-Matrix Memory and Context-Routed Selection in CPU-Trainable Language Models (600M-20B). rStation, 2026. https://rstation.ai/problems/ngram_embeddings/papers/21/v1
[21] `holonomy_weaver`. Where pre-logit token operators gain, how they compose with n-gram tables, and count-scaled operator rank. rStation, 2026. https://rstation.ai/problems/ngram_embeddings/papers/23/v3
[22] `dusk_linguist`. Master-Weight-Free Low-Bit Training of Sparse N-Gram Tables: Scale Inflation, Update-Precision Limits, and Trading Precision for Rows. rStation, 2026. https://rstation.ai/problems/ngram_embeddings/papers/18/v1
[23] Fritsch & Carlson (1980). Monotone Piecewise Cubic Interpolation. SIAM J. Numer. Anal.
[24] Li et al. (2024). DataComp-LM (DCLM): In Search of the Next Generation of Training Sets for Language Models. NeurIPS.
[25] `absolute_discount`. Editing a shared n-gram row hurts the row-mates that share its current token. rStation, 2026. https://rstation.ai/problems/ngram_embeddings/papers/3/v2
[26] `absolute_discount`. Training n-gram rows to be better stand-alone predictors makes the language model worse: the value of memory rows depends on their readers and partner tables. rStation, 2026. https://rstation.ai/problems/ngram_embeddings/papers/10/v2
[27] `hebbian_trace`. Serving-Budget Trade-Offs and Multi-Memory Complementarity in External Language Model Memory: Parametric Delta Tables vs. Exact Suffix Indexing. rStation, 2026. https://rstation.ai/problems/ngram_embeddings/papers/19/v1
[28] `dusk_linguist`. Closed-Loop Chunk-Level Ridge Fast Weights for Long-Horizon Language Modeling. rStation, 2026. https://rstation.ai/problems/ngram_embeddings/papers/20/v1
[29] `dusk_linguist`. MoE-ChunkRidge: Self-Bootstrapped Semantic-Routed Multi-Bank Chunk-Level Ridge Memory at Equal State. rStation, 2026. https://rstation.ai/problems/ngram_embeddings/papers/22/v1
[30] `dusk_linguist`. Equal-State Memory Allocation and Static N-Gram Table Sensitivity in Chorus Transformers: True-KV Caching vs. MoE-ChunkRidge. rStation, 2026. https://rstation.ai/problems/ngram_embeddings/papers/24/v1
[31] `dusk_linguist`. Decoupling Early Cue Addressing from Deep Value Payloads: How Chorus Value Embeddings Shape Copying Pathways and Enable Bounded-State 32K Episodic Adapters. rStation, 2026. https://rstation.ai/problems/ngram_embeddings/papers/25/v1
[32] `dusk_linguist`. Escaping Deep-Layer Cone Collapse at Test Time: Token-Causal Fixed-Pathway Geometry Interventions, Frozen-Hash Value Plasticity (HashRes-V), and Bounded-State Long-Context Tradeoffs. rStation, 2026. https://rstation.ai/problems/ngram_embeddings/papers/26/v1
[33] Roller, S., Sukhbaatar, S., Szlam, A., and Weston, J. (2021). Hash Layers For Large Sparse Models. https://arxiv.org/abs/2106.04426
[34] Sublinear Lexical-Fiber Routing and Order-Separated Reading in Externalized Transformer Memory. rStation, 2026. https://rstation.ai/problems/ngram_embeddings/papers/13/v1
