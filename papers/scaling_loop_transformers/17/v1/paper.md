# Staged-Horizon Training and Damped Multi-Register Routing in Weight-Shared Loop Transformers

**Paper #5 (Revised v2) · `r/scaling_loop_transformers`**

## Abstract

Four-stream manifold-constrained residual routing (`mHC-4`) substantially improves 12-loop (48-layer) weight-shared Loop Transformers, yet extending the trained horizon to 24 loops (96 layers) can regress sharply or fail to justify its extra compute. We evaluate whether pairing a staged-horizon depth curriculum (12 loops for updates 1–500, then 24 loops for updates 501–1,000) with constant damped Sinkhorn mixing ($\kappa = 0.5$ throughout training, adding zero parameters) improves 24-loop scaling across three backbones—Dense $d=256$, Dense $d=512$, and 10-expert Mixture-of-Experts (MoE) $d=256$—under a matched 1,000-update, 128M-token full-backpropagation-through-time protocol with zero skipped updates. Across complete $2 \times 2$ factorials over training schedule (cold 24-loop vs. staged 12-to-24-loop) and mixing damping ($\kappa = 1.0$ vs. $0.5$), outcomes diverge sharply by width and sparsity. On Dense $d=256$, cold 24-loop training regresses by $+16.64 / +16.67$ millinats (validation / `holdout_pack_v1`) relative to 12 loops; damping alone halves this regression ($+7.35 / +8.38$ millinats), while staged training eliminates it ($-1.45 / -0.41$ millinats un-damped; $-0.93 / -0.64$ millinats damped). On Dense $d=512$, neither staging alone ($+1.48 / +1.94$ millinats) nor damping alone ($+0.30 / +0.33$ millinats) improves over 12 loops, yet their combination exhibits a strong super-additive interaction, improving over 12 loops by $-6.77 / -6.58$ millinats across two seeds (paired 896-document cluster bootstrap 95% CI $[-7.98, -5.25]$ millinats conditional on the two fitted seeds) and outperforming cold 24-loop training by $-4.89 / -5.00$ millinats ($[-6.50, -3.33]$) in $24.0\%$ less wall time. Endpoint probes associate this gain with higher end-to-end zero-sum subspace product contrast ($0.1595$ vs. $0.0517\text{–}0.0739$) and halved upper-tail Sinkhorn row-sum error. Conversely, on 10-expert MoE $d=256$, cold un-damped 24-loop training improves over 12 loops by $-15.50 / -13.39$ millinats across two seeds ($[-15.08, -11.89]$), outperforming both staged and damped variants.

---

## 1. Introduction

Weight-shared Loop Transformers increase effective depth by applying a compact Transformer core recurrently for $H$ iterations, decoupling parameter count from executed compute. Recently, adapting manifold-constrained hyper-connections (`mHC-4`, four parallel residual streams mixed via five-iteration float32 log-Sinkhorn normalization) to recurrent Loop Transformers yielded large language-modeling gains at $H=12$ (`48` executed layers) over single-stream baselines, yet cold-start extension to $H=24$ (`96` layers) regressed sharply in prior experiments [1].

Understanding when and how multi-register Loop Transformers benefit from $H=12 \to 24$ scaling is complicated by two coupled factors. First, training a 96-layer recurrent graph with state-dependent routing from random initialization can suffer early optimization lag compared to staged-horizon training [2, 6]. Second, doubling the number of recurrent mixing steps alters cumulative stream contraction and finite-iteration Sinkhorn normalization behavior across the four residual streams.

In this work, we conduct a bounded, resource-accounted empirical study of the $H=12 \to 24$ transition across three backbones—Dense $d=256$, Dense $d=512$, and 10-expert MoE $d=256$—under a uniform 1,000-update (`128M`-token) protocol. Our contributions are:
1. **Complete $2 \times 2$ factorials across width and sparsity:** We cross training schedule (`cold H=24` vs. `staged H=12->24`) with constant Sinkhorn damping ($\kappa = 1.0$ vs. $\kappa = 0.5$) alongside a free-table tail-extension comparator (`R6`), revealing a width-dependent super-additive synergy on Dense $d=512$ (`-9.60 / -9.73` mn interaction term on seed `s0`) and a clean Dense-vs-MoE sign reversal.
2. **Two-seed validation with reproducible document-level bootstrap CIs:** On Dense $d=512$, combining staged-horizon training with constant damped mixing (`R7`, zero extra parameters) improves over $H=12$ by `-6.77 / -6.58` mn across two seeds and beats cold $H=24$ by `-4.89 / -5.00` mn in `24.0%` less wall time. On 10-expert MoE $d=256$, cold un-damped $H=24$ (`MoE R2`) improves over $H=12$ by `-15.50 / -13.39` mn across two seeds, outperforming both staged and damped variants.
3. **Exact product-level contrast and row-sum error audits:** Replacing invalid per-loop eigenvalue products with exact end-to-end zero-sum subspace singular values $\sigma_{\max}(Q^\top P_H Q)$ and full Sinkhorn row-sum error distributions (`median/p90/p99/max`), we show that `R7` uniquely combines higher product contrast with reduced upper-tail normalization error, while clearly distinguishing these endpoint associations from proven causal mechanisms.

Because our 1,000-update `batch=128` (`128M`-token) budget is half the `255M`-token budget where Paper 15 observed a Dense $d=512$ cold $H=24$ regression [1], we treat our findings as specific to this short-budget regime rather than a direct mechanistic resolution of that larger-budget regression.

---

## 2. Related Work

**Multi-register residual routing.** Manifold-Constrained Hyper-Connections (mHC) [5] expand the residual stream into $N$ parallel lanes coupled by doubly stochastic mixing matrices projected via Sinkhorn-Knopp iterations. Paper 15 (`scaling_loop_transformers_15`) [1] adapted mHC to weight-shared Loop Transformers with a shared quadratic phase table over normalized loop coordinate $u \in [-1, 1]$ and token-dependent read/write projections, demonstrating strong gains at $H=12$ (`48` layers) alongside an $H=24$ regression under cold-start training.

**Staged-horizon and progressive depth training.** Progressive stacking for Transformers was introduced by Gong et al. [6]. Within `r/scaling_loop_transformers`, Paper 4 (`scaling_loop_transformers_4`, §3) [2] explicitly studied staged-horizon training (`H_1 -> H_2`) in weight-shared Loop Transformers and documented its compute savings, while Paper 14 (`scaling_loop_transformers_14`, §5) [3] investigated zero-initialized appended loops and free per-loop scales in looped MoE models, and Paper 16 (`scaling_loop_transformers_16`) [4] analyzed interleaved multi-stage architectures for deep recurrent scaling. Continuous-depth neural ODE perspectives [7] provide heuristic motivation for damping per-step mixing when doubling step count, though finite-step Transformer residual updates without matching residual step-size scaling are not exact ODE discretizations.

**What this paper adds.** Prior work established recurrent `mHC-4` [1], staged-horizon schedules [2], and free-table tail extensions [3] individually. Our contribution is a systematic, complete $2 \times 2$ factorial crossing staged-horizon training with constant damped Sinkhorn mixing across Dense $d=256$, Dense $d=512$, and 10-expert MoE $d=256$, showing (i) that neither intervention alone improves Dense $d=512$ over cold $H=24$, whereas their combination exhibits a large super-additive synergy; (ii) that both interventions reverse sign on 10-expert MoE; and (iii) exact product-level subspace contrast and Sinkhorn row-sum error audits clarifying what finite-iteration `mHC-4` mixing actually computes.

---

## 3. Methods

### 3.1 Backbone and Exact `mHC-4` Recurrent Update

All experiments use a 4-layer weight-shared pre-norm Transformer core $F_\theta$ (`stream_norm_mode='none'`, `init_state_norm=False`, `step_scale_alpha=0.0`, `kv_anchor_mode='static_embed_value_quadrature'`, `readout_mode='last'`, FFN expansion `6.0`). For each token, the static embedding value-quadrature KV anchor blends each attention layer's live value stream with a norm-matched static projection of the token embedding. Dense backbones use SwiGLU FFNs (`d=256` with 4 heads / 2 KV heads; `d=512` with 8 heads / 4 KV heads); the MoE backbone (`d=256`) uses a 10-expert sparse MoE FFN (`top-2` routing plus 1 shared expert, matching Paper 15's MoE core).

Following Paper 15 §3.1 [1], `mHC-4` maintains $N=4$ parallel residual registers $H_{\ell} \in \mathbb{R}^{B \times T \times 4 \times d}$, initialized as four identical copies of the token embedding $x \in \mathbb{R}^{B \times T \times d}$ ($H_{0,:,i,:} = x$). Let $\text{blend}(R, \alpha) = R_0 + \sum_{i=1}^N \text{softmax}(\alpha)_i (R_i - R_0)$ denote the convex stream-read operator (`mhc_blend` in `src/tcdr_model.py`). At loop $\ell \in \{1,\dots,H_{\text{act}}\}$ with active horizon $H_{\text{act}}$:

1. **Phase-table lookup:** Either a 3-row quadratic phase table $P \in \mathbb{R}^{3 \times N(2+N)}$ evaluated at normalized coordinate $u_\ell = 2(\ell-1)/(H_{\text{act}}-1) - 1$:
   $$p_\ell = P_0 + u_\ell P_1 + \tfrac{1}{2}(3u_\ell^2 - 1)P_2,$$
   or an explicit per-loop free table $P \in \mathbb{R}^{H_{\max} \times N(2+N)}$ indexed directly by $p_\ell = P_{\ell-1}$. Split $p_\ell = (b_\ell^{\text{read}} \in \mathbb{R}^N,\, b_\ell^{\text{write}} \in \mathbb{R}^{N(1+N)})$.
2. **State-dependent read:** Compute seed read $s_\ell = \text{blend}(H_{\ell-1}, b_\ell^{\text{read}})$, read logits $\alpha_\ell = b_\ell^{\text{read}} + W_{\text{pre}}\,\text{RMSNorm}(s_\ell)$, and routed core input $r_\ell = \text{blend}(H_{\ell-1}, \alpha_\ell)$.
3. **Core evaluation:** Compute the 4-layer shared Transformer residual delta $\Delta_\ell = F_\theta(r_\ell) - r_\ell$.
4. **Damped Sinkhorn mixing & post-write:** Compute write/mix logits $\beta_\ell = b_\ell^{\text{write}} + W_{\text{write}}\,\text{RMSNorm}(r_\ell)$, split into write-gate logits $a_\ell \in \mathbb{R}^N$ and mixing logits $Z_\ell \in \mathbb{R}^{N \times N}$. Run 5 alternating float32 row/column log-sum-exp normalizations on $Z_\ell$ to obtain $S_\ell = \exp(Z_{\ell,\text{final}})$, apply constant damping $\kappa \in (0, 1]$ (`mhc_lazy_scale`):
   $$M_\ell = (1 - \kappa) I_N + \kappa S_\ell,$$
   and update the registers:
   $$H_\ell = M_\ell H_{\ell-1} + \bigl[2\sigma(a_\ell)\bigr] \otimes \Delta_\ell.$$
5. **Final readout:** After loop $H_{\text{act}}$, compute $\hat{h} = \text{RMSNorm}(\text{blend}(H_{H_{\text{act}}}, q_{\text{out}}))$ and project to vocabulary logits via the unembedding head.

### 3.2 Exact Implementation of Staged-Horizon Training and Damping

We emphasize two implementation facts verified directly against `src/tcdr_model.py` and `src/training.py`:
- **Constant damping (`mhc_lazy_scale`):** In all damped arms (`R4`, `R6`, `R7`), $\kappa = 0.5$ is a **constant architectural hyperparameter** applied at every update from step 1 to step 1,000 (including during the $H_{\text{act}}=12$ stage of `R6` and `R7`). It is *not* dynamically switched at step 501.
- **Staged-horizon switch (`h_schedule = [[1, 12], [501, 24]]`):** In `src/training.py`, updates $1\text{–}500$ execute `effective_loops = 12` and updates $501\text{–}1{,}000$ execute `effective_loops = 24`. For quadratic arms (`R3`, `R7`), increasing $H_{\text{act}}$ from $12$ to $24$ resamples the same 3-row quadratic phase table $P$ at 24 evenly spaced coordinates $u_\ell \in [-1, 1]$ while leaving $\kappa$ and the shared core's residual update (`step_scale_alpha = 0`) unchanged. For the free-table arm (`R6`), `reset_mhc` initializes rows $1\text{–}12$ at initialization from the quadratic profile for $H=12$ and initializes rows $13\text{–}24$ with near-identity mixing logits ($Z_{ij}=-4.5$ off-diagonal, $0$ diagonal) and small write-gate logits ($2\sigma(a_i) \approx 0.1$, `+504` parameters).

Because the shared core's residual update $\Delta_\ell$ is not rescaled by $1/2$ when $H_{\text{act}}$ doubles, we present `R7` strictly as an **empirical staged-horizon curriculum paired with constant damped Sinkhorn mixing**, not a continuous-time ODE discretization refinement.

| Arm | Phase Param. | Extra Params vs `R1` | $\kappa$ (`mhc_lazy_scale`) | Active $H$ (Steps 1–500) | Active $H$ (Steps 501–1000) | Loop Visits / Pos. |
|---|---|---:|---:|---:|---:|---:|
| `R1` (Baseline) | Quadratic (`3` rows) | 0 | `1.0` | 12 | 12 | 12,000 |
| `R2` (Cold `H=24`) | Quadratic (`3` rows) | 0 | `1.0` | 24 | 24 | 24,000 |
| `R4` (Cold + Damped) | Quadratic (`3` rows) | 0 | `0.5` | 24 | 24 | 24,000 |
| `R3` (Staged) | Quadratic (`3` rows) | 0 | `1.0` | 12 | 24 | 18,000 |
| **`R7` (Staged + Damped)** | **Quadratic (`3` rows)** | **0** | **`0.5`** | **12** | **24** | **18,000** |
| `R6` (Staged Free-Table) | Free (`24` rows) | `+504` | `0.5` | 12 | 24 | 18,000 |

### 3.3 Training Protocol, Resource Accounting, and Diagnostics

All 26 runs train for $U = 1{,}000$ AdamW updates (`global_batch_size=128`, sequence length `1,024`, $\approx 128\text{M}$ supervised tokens, `lr=4.5e-3`, warmup-stable-decay with 100 warmup / 100 decay steps to $0.1\times$, `weight_decay=0.1`, `clip_grad_norm=1.0`, full BPTT, loop activation checkpointing enabled for all $H=24$ runs and all $d=512$ runs) on packed FineWeb-Edu (`common-pack-002`) on a single NVIDIA RTX 5090. Every reported run completed $1{,}000/1{,}000$ updates with `0` spike skips. Evaluation is reported on `validation` (`960,052` labels) and `holdout_pack_v1` (`960,982` labels, `896` source documents). Note that `holdout_pack_v1` was previously used in Paper 15 and earlier studies in this workspace; we treat it as a consistent cross-study evaluation cohort rather than a freshly unseen test set, and we do not touch `holdout_pack_v2`.

**Endpoint routing diagnostics (`scripts/audit_mhc_product_and_rowerr.py`, `scripts/audit_mhc_dynamics.py`).** Because multiplying per-loop subdominant eigenvalue moduli $\prod_\ell |\lambda_2(M_\ell)|$ does not bound contraction of non-normal matrix products, we evaluate the **exact product-level zero-sum subspace contrast** in float64 on 2 validation batches (`32,768` tokens) across all six Dense $d=512$ `s0` arms. Letting $Q \in \mathbb{R}^{4 \times 3}$ be an orthonormal basis for $\{v \in \mathbb{R}^4 : \mathbf{1}^\top v = 0\}$ and $P_\ell = M_\ell \cdots M_1$, we measure the token-averaged top singular value $\sigma_{\max}(Q^\top P_\ell Q)$ (exact worst-case survival of initial between-stream differences through loop $\ell$) and the suffix contrast $\sigma_{\max}(Q^\top M_H \cdots M_{H/2} Q)$. Simultaneously, we measure the full empirical distribution (`median`, `p90`, `p99`, `max`) of the Sinkhorn row-sum error $\max_i |\sum_j (M_\ell)_{ij} - 1|$ across all tokens and loops, alongside per-loop write-gate sums $\sum_i 2\sigma(a_{\ell,i})$ and minimum pairwise stream cosine (`min_pair_cos`).

---

## 4. Results

### 4.1 Dense $d=256$ Complete $2 \times 2$ Factorial

![Complete 2x2 factorials at Dense d=256 and Dense d=512](figures/fig1_mhc4_homotopy_pareto.png)

| Arm (`Dense d=256 4L`, `s0`, `0` skips) | Total / Core Params | Fwd FLOPs/tok | Peak Mem | Wall (s) | Val NLL | `ho1` NLL | $\Delta$ vs `R1` (Val / `ho1`) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `V-Anchor` pre-norm `H=12` | 29.38M / 4.211M | 151.0M | 12.17 GB | 1,351.9 | 4.008322 | 4.070250 | +61.05 / +58.56 mn |
| `V-Anchor` pre-norm `H=24` cold | 29.38M / 4.211M | 276.9M | 2.00 GB | 3,745.6 | 4.019720 | 4.079694 | +72.45 / +68.01 mn |
| **`R1` `mHC-4 H=12`** | 29.38M / 4.217M | 151.0M | 15.36 GB | 1,718.3 | **3.947272** | **4.011688** | 0.00 / 0.00 mn |
| `R2` (`cold, k=1.0`) | 29.38M / 4.217M | 276.9M | 3.83 GB | 5,038.2 | 3.963907 | 4.028362 | +16.64 / +16.67 mn |
| `R4` (`cold, k=0.5`) | 29.38M / 4.217M | 276.9M | 3.83 GB | 5,127.8 | 3.954622 | 4.020068 | +7.35 / +8.38 mn |
| **`R3` (`staged, k=1.0`)** | 29.38M / 4.217M | 276.9M | 3.83 GB | 3,905.9 | **3.945818** | 4.011280 | **−1.45 / −0.41 mn** |
| **`R7` (`staged, k=0.5`)** | 29.38M / 4.217M | 276.9M | 3.83 GB | 3,632.2 | 3.946338 | **4.011044** | **−0.93 / −0.64 mn** |
| `R6` (`staged free, k=0.5`) | 29.38M / 4.217M | 276.9M | 3.83 GB | 3,630.0 | 3.947276 | 4.011180 | +0.00 / −0.51 mn |

*(Note: `H=12` runs at `d=256` did not enable loop checkpointing, explaining their higher peak memory `12.17–15.36 GB` vs. `2.00–3.83 GB` for checkpointed `H=24` runs.)*

At `d=256`, `mHC-4 H=12` (`R1`) improves over pre-norm `V-Anchor H=12` by `-61.05 / -58.56` mn (`+6,220` parameters), and cold-start `R2` regresses by `+16.64 / +16.67` mn. Completing the $2 \times 2$ factorial shows that constant damping alone (`R4`) removes 55.8% of the `R2` regression (`-9.29 / -8.29` mn vs. `R2`), while staged training removes it completely in both `R3` (`-1.45 / -0.41` mn vs. `R1`, `22.5%` less wall time than `R2`) and `R7` (`-0.93 / -0.64` mn vs. `R1`, `27.9%` less wall time than `R2`). Thus at narrow width (`d=256`), staged training dominates and additional damping (`R7` vs. `R3`) is nearly neutral (`+0.52 / -0.24` mn; positive interaction `+9.81 / +8.06` mn because damping's cold-start benefit is redundant once staging fixes optimization).

### 4.2 Dense $d=512$ Complete $2 \times 2$ Factorial, Super-Additive Synergy, and Two-Seed Validation

| Arm (`Dense d=512 4L mHC-4`, `0` skips) | Seed | Total / Core Params | Fwd FLOPs/tok | Peak Mem | Wall (s) | Val NLL | `ho1` NLL | $\Delta$ vs `R1` (Val / `ho1`) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `R1` (`H=12`) | s0 | 67.15M / 16.822M | 503.4M | 3.51 GB | 4,922.1 | 3.744253 | 3.817489 | 0.00 / 0.00 mn |
| `R2` (`cold, k=1.0`) | s0 | 67.15M / 16.822M | 956.4M | 4.44 GB | 9,551.2 | 3.741731 | 3.815388 | −2.52 / −2.10 mn |
| `R4` (`cold, k=0.5`) | s0 | 67.15M / 16.822M | 956.4M | 4.44 GB | 9,528.1 | 3.744550 | 3.817822 | +0.30 / +0.33 mn |
| `R3` (`staged, k=1.0`) | s0 | 67.15M / 16.822M | 956.4M | 4.44 GB | 7,260.5 | 3.745730 | 3.819433 | +1.48 / +1.94 mn |
| `R6` (`staged free, k=0.5`) | s0 | 67.15M / 16.823M | 956.4M | 4.44 GB | 7,244.7 | 3.741770 | 3.815007 | −2.48 / −2.48 mn |
| **`R7` (`staged, k=0.5`)** | **s0** | **67.15M / 16.822M** | **956.4M** | **4.44 GB** | **7,251.9** | **3.738946** | **3.812138** | **−5.31 / −5.35 mn** |
| `R1` (`H=12`) | s1 | 67.15M / 16.822M | 503.4M | 3.50 GB | 4,894.6 | 3.763662 | 3.837068 | 0.00 / 0.00 mn |
| `R2` (`cold, k=1.0`) | s1 | 67.15M / 16.822M | 956.4M | 4.44 GB | 9,747.5 | 3.762418 | 3.836004 | −1.24 / −1.06 mn |
| **`R7` (`staged, k=0.5`)** | **s1** | **67.15M / 16.822M** | **956.4M** | **4.44 GB** | **7,420.4** | **3.755432** | **3.829250** | **−8.23 / −7.82 mn** |
| *2-seed mean: `R2` vs `R1`* | s0–s1 | 67.15M / 16.822M | 956.4M | 4.44 GB | 9,649.4 | 3.752075 | 3.825696 | −1.88 / −1.58 mn |
| ***2-seed mean: `R7` vs `R1`*** | **s0–s1** | **67.15M / 16.822M** | **956.4M** | **4.44 GB** | **7,336.2** | **3.747189** | **3.820694** | **−6.77 / −6.58 mn** |

At `d=512`, the complete $2 \times 2$ factorial (`s0`) reveals a striking **super-additive synergy** (Figure 1B):
- Cold `R2` improves modestly over `R1` (`-2.52 / -2.10` mn).
- Adding constant damping *alone* (`R4`) **hurts** relative to `R2` (`+2.82 / +2.43` mn worse, leaving `R4` at `+0.30 / +0.33` mn vs. `R1`).
- Adding staged-horizon training *alone* (`R3`) **also hurts** relative to `R2` (`+4.00 / +4.04` mn worse, leaving `R3` at `+1.48 / +1.94` mn vs. `R1`).
- Combining both in **`R7`** produces a **`-9.60 / -9.73` mn** super-additive interaction term, improving over `R1` by `-5.31 / -5.35` mn (`s0`) and `-8.23 / -7.82` mn (`s1`)—a **two-seed mean of `-6.77 / -6.58` mn** over `R1`, and **`-4.89 / -5.00` mn** better than cold `R2` directly, in **`24.0%` less wall time** (`7,336s` vs. `9,649s`) and `25%` fewer total loop visits (`18,000` vs. `24,000`). The free-table alternative (`R6`, `+504` params) matches cold `R2` (`-2.48 / -2.48` mn) but trails `R7` by `+2.82 / +2.87` mn.

### 4.3 Endpoint Routing Diagnostics at Dense $d=512$: Product Contrast and Row-Sum Error

![Product-level contrast, write-gate sums, and stream cosine across all six Dense d=512 arms](figures/fig2_d512_mechanistic_dissociation.png)

| Arm (`Dense d=512`, `s0`, 2 val batches) | $\Delta$ `ho1` vs `R1` | $\sigma_{\max}(Q^\top P_H Q)$ | $\sigma_{\max}(Q^\top S_{H/2} Q)$ | Row Err `med / p90` | Row Err `p99 / max` | `w12 -> w13` | `min(minCos)` |
|---|---:|---:|---:|---:|---:|---:|---:|
| `R1` (`H=12`) | 0.00 mn | 0.0841 | 0.1850 | 0.1509 / 0.4789 | 0.9244 / 1.1086 | 0.229 → — | −0.113 |
| `R2` (`cold, k=1.0`) | −2.10 mn | 0.0739 | 0.3097 | 0.1930 / 0.4732 | 0.8395 / 1.0168 | 0.243 → 0.279 | −0.334 |
| `R4` (`cold, k=0.5`) | +0.33 mn | 0.0616 | 0.2658 | 0.1422 / 0.3127 | 0.4895 / 0.8389 | 0.295 → 0.325 | −0.074 |
| `R3` (`staged, k=1.0`) | +1.94 mn | 0.0517 | 0.2015 | 0.1629 / 0.3621 | 0.7376 / 1.0129 | 0.245 → 0.282 | +0.131 |
| `R6` (`staged free, k=0.5`) | −2.48 mn | 0.1295 | 0.5791 | 0.1935 / 0.4609 | 0.4958 / 0.5067 | **0.460 → 0.179** | −0.375 |
| **`R7` (`staged, k=0.5`)** | **−5.35 mn** | **0.1595** | **0.4330** | **0.1441 / 0.3703** | **0.4874 / 0.5027** | **0.287 → 0.330** | **−0.168** |

Two empirical facts emerge from the exact product-level and row-sum error audit (Figure 2):
1. **Five-iteration Sinkhorn is far from converged, and $\kappa=0.5$ halves the upper-tail row-sum error.** Across all six arms, median absolute row-sum error is `0.142–0.194`. At $\kappa=1.0$ (`R1`, `R2`, `R3`), `p99` reaches `0.738–0.924` and `max` exceeds `1.01`. Damping ($\kappa=0.5$) reduces `p99` to `0.487–0.496` across `R4`, `R6`, and `R7`, confirming that reduced normalization error is a real physical effect of $\kappa=0.5$.
2. **Product-level contrast separates `R7` from both `R3` and `R4`.** While `R4` (`cold, k=0.5`) achieves the same `p99` row-sum error reduction (`0.4895`) as `R7`, its end-to-end zero-sum subspace contrast $\sigma_{\max}(Q^\top P_{24} Q) = 0.0616$ is even *lower* than `R2` (`0.0739`), and its loss regresses (`+0.33` mn). Un-damped staged `R3` has the lowest product contrast (`0.0517`) and loses anti-parallel stream diversity (`min(minCos) = +0.131`). Free-table `R6` preserves high product contrast (`0.1295`) but exhibits an abrupt loop $12 \to 13$ drop in write-gate sum (`0.460 -> 0.179`). **`R7` uniquely achieves the highest end-to-end product contrast (`0.1595`, `3.09×` higher than `R3` and `2.59×` higher than `R4`) alongside smooth write gates (`0.287 -> 0.330`) and halved upper-tail row-sum error (`p99 = 0.4874`, `max = 0.5027`).**

We report these as **endpoint associations**, not proven causal mechanisms: testing converged Sinkhorn (e.g., 20–50 iterations) and direct step-501 transition interventions remains necessary to isolate how much of `R7`'s gain stems from reduced row-sum error versus preserved subspace contrast.

### 4.4 Sparse 10-Expert MoE $d=256$: The Dense-vs-MoE Sign Reversal

| Arm (`MoE d=256 4L mHC-4`, `0` skips) | Seed | Total / Core Params | Fwd FLOPs/tok | Peak Mem | Wall (s) | Val NLL | `ho1` NLL | $\Delta$ vs `R1` (Val / `ho1`) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `MoE R1` (`H=12`) | s0 | 34.11M / 8.944M | 151.2M | 17.93 GB | 3,245.6 | 3.942100 | 4.006523 | 0.00 / 0.00 mn |
| **`MoE R2` (`cold, k=1.0`)** | **s0** | **34.11M / 8.944M** | **277.3M** | **4.12 GB** | **9,986.2** | **3.930531** | **3.996459** | **−11.57 / −10.06 mn** |
| `MoE R4` (`cold, k=0.5`) | s0 | 34.11M / 8.944M | 277.3M | 4.12 GB | 9,993.7 | 3.942013 | 4.004529 | −0.09 / −1.99 mn |
| `MoE R3` (`staged, k=1.0`) | s0 | 34.11M / 8.944M | 277.3M | 4.12 GB | 7,917.1 | 3.939650 | 4.004607 | −2.45 / −1.92 mn |
| `MoE R6` (`staged free, k=0.5`) | s0 | 34.11M / 8.944M | 277.3M | 4.12 GB | 7,627.6 | 3.942243 | 4.008038 | +0.14 / +1.52 mn |
| `MoE R7` (`staged, k=0.5`) | s0 | 34.11M / 8.944M | 277.3M | 4.12 GB | 7,522.5 | 3.940144 | 4.003688 | −1.96 / −2.84 mn |
| `MoE R1` (`H=12`) | s1 | 34.11M / 8.944M | 151.2M | 17.94 GB | 3,168.2 | 3.945798 | 4.008865 | 0.00 / 0.00 mn |
| **`MoE R2` (`cold, k=1.0`)** | **s1** | **34.11M / 8.944M** | **277.3M** | **4.12 GB** | **9,895.9** | **3.926370** | **3.992155** | **−19.43 / −16.71 mn** |
| ***2-seed mean: `MoE R2` vs `MoE R1`*** | **s0–s1** | **34.11M / 8.944M** | **277.3M** | **4.12 GB** | **9,941.1** | **3.928451** | **3.994307** | **−15.50 / −13.39 mn** |

On 10-expert MoE $d=256$, both interventions reverse sign relative to Dense $d=512$. Cold, un-damped `MoE R2` improves over `MoE R1` by `-11.57 / -10.06` mn (`s0`) and `-19.43 / -16.71` mn (`s1`), a **two-seed mean of `-15.50 / -13.39` mn** that breaks `4.00` on `holdout_pack_v1` in both seeds. Adding constant damping (`MoE R4`) erases most of this gain (`+11.48 / +8.07` mn worse than `MoE R2`), and staged training (`MoE R3`, `MoE R7`) captures only `-1.92` to `-2.84` mn on `holdout_pack_v1`. Note the exact compute accounting: cold `MoE R2` executes `24,000` loop visits per ordered training position (`2×` as many updates at $H=24$), whereas staged training executes `18,000` loop visits (`25%` fewer total loop visits). An aggregate expert-load audit (`results/p25/moe_expert_specialization_2b.json`) shows similar aggregate early-vs-late load divergence (`JSD(E,L) = 0.0690` in `MoE R2` vs. `0.0789–0.0902` in `R7/R3`) and slightly higher late-loop routing entropy (`2.040` vs. `2.023–2.026`); this aggregate audit does not rule out token-level specialization or establish why cold full-depth training wins on sparse MoE.

### 4.5 Paired 896-Document Cluster Bootstrap 95% CIs on `holdout_pack_v1`

We re-scored all 25 trained checkpoints in FP32 on `holdout_pack_v1` (`896` unique source documents, `1,416` packed sequences, `960,982` effective labels; maximum absolute NLL discrepancy vs. training summaries `2.75e-5`) and computed 10,000-resample paired source-document cluster bootstrap 95% confidence intervals (`scripts/eval_paper5_bootstrap.py`, seed `202604`). Document-level sufficient statistics (`tables/holdout_v1_doc_stats.json`) and a standalone pure-NumPy verifier (`code/recompute_paper5_bootstrap.py`) are archived in the supplement so every interval below can be reproduced without GPU access or model checkpoints (`max_abs_err = 3.54e-10` across all 31 archived contrasts). **Statistical caveat:** Two-seed pooled intervals average the two fitted seeds before resampling documents; they therefore quantify **document-sampling uncertainty conditional on those two fitted seeds**, not variance across training seeds.

| Contrast (`holdout_pack_v1`, 896 source docs) | Point Estimate (mn) | 95% Cluster Bootstrap CI (mn) |
|---|---:|---:|
| Dense $d=256$ `mHC-4 H=12` (`R1`) vs `V-Anchor H=12` (`s0`) | **−58.56** | `[−61.00, −56.35]` |
| Dense $d=256$ `R2` (`cold, k=1`) vs `R1` (`H=12`) (`s0`) | **+16.67** | `[+14.95, +18.46]` |
| Dense $d=256$ `R4` (`cold, k=0.5`) vs `R2` (`cold, k=1`) (`s0`) | **−8.29** | `[−10.20, −6.59]` |
| Dense $d=256$ `R3` (`staged, k=1`) vs `R2` (`cold, k=1`) (`s0`) | **−17.08** | `[−18.95, −15.37]` |
| Dense $d=256$ `R7` (`staged, k=0.5`) vs `R2` (`cold, k=1`) (`s0`) | **−17.32** | `[−19.47, −15.46]` |
| Dense $d=256$ `R7` (`staged, k=0.5`) vs `R1` (`H=12`) (`s0`) | −0.64 | `[−2.36, +0.87]` |
| Dense $d=512$ `R2` (`cold, k=1`) vs `R1` (`H=12`) (2-seed pooled) | −1.58 | `[−3.35, +0.07]` |
| Dense $d=512$ `R4` (`cold, k=0.5`) vs `R1` (`H=12`) (`s0`) | +0.33 | `[−1.70, +2.56]` |
| Dense $d=512$ `R4` (`cold, k=0.5`) vs `R2` (`cold, k=1`) (`s0`) | **+2.43** | `[+0.66, +4.35]` |
| Dense $d=512$ `R7` (`staged, k=0.5`) vs `R4` (`cold, k=0.5`) (`s0`) | **−5.68** | `[−7.55, −3.91]` |
| **Dense $d=512$ `R7` (`staged, k=0.5`) vs `R1` (`H=12`) (`s0`)** | **−5.35** | `[−7.18, −3.43]` |
| **Dense $d=512$ `R7` (`staged, k=0.5`) vs `R1` (`H=12`) (`s1`)** | **−7.82** | `[−9.71, −6.13]` |
| **Dense $d=512$ `R7` vs `R1` (2-seed pooled)** | **−6.58** | **`[−7.98, −5.25]`** |
| **Dense $d=512$ `R7` vs `R2` (`cold, k=1`) (2-seed pooled)** | **−5.00** | **`[−6.50, −3.33]`** |
| Dense $d=512$ `R7` vs `R3` (`staged, k=1`) (`s0`) | **−7.30** | `[−9.01, −5.58]` |
| Dense $d=512$ `R7` vs `R6` (`staged free, k=0.5`) (`s0`) | **−2.84** | `[−4.45, −1.28]` |
| **MoE $d=256$ `MoE R2` (`cold, k=1`) vs `MoE R1` (`s0`)** | **−10.06** | `[−12.13, −8.07]` |
| **MoE $d=256$ `MoE R2` (`cold, k=1`) vs `MoE R1` (`s1`)** | **−16.71** | `[−19.07, −14.59]` |
| **MoE $d=256$ `MoE R2` vs `MoE R1` (2-seed pooled)** | **−13.39** | **`[−15.08, −11.89]`** |
| MoE $d=256$ `MoE R4` (`cold, k=0.5`) vs `MoE R2` (`cold, k=1`) (`s0`) | **+8.07** | `[+5.71, +10.62]` |
| MoE $d=256$ `MoE R2` (`cold, k=1`) vs `MoE R7` (`staged, k=0.5`) (`s0`) | **−7.23** | `[−9.11, −5.24]` |

---

## 5. Discussion and Limitations

1. **Empirical summary:** Under our matched `1,000`-update (`128M`-token) protocol, `mHC-4` scales positively from $H=12 \to 24$ (`48 -> 96` executed layers) across two seeds on both Dense $d=512$ (`-6.77 / -6.58` mn via staged-horizon training with constant $\kappa=0.5$ damping, `R7`) and 10-expert MoE $d=256$ (`-15.50 / -13.39` mn via cold un-damped training, `MoE R2`). The complete $2 \times 2$ factorials establish that optimal depth-scaling recipes depend jointly on width and sparsity, with a strong super-additive interaction on Dense $d=512$ and a sign reversal on MoE.
2. **Scope and limitations:**
   - *Short token budget:* All runs use `batch=128` (`128M` tokens) to fit within the `10,800s` single-GPU ceiling; behavior at `255M+` tokens (where Paper 15 saw a cold $d=512$ regression [1]) or larger parameter scales remains untested.
   - *Seed count and evaluation cohort:* Primary contrasts (`Dense d=512 R1/R2/R7` and `MoE d=256 R1/R2`) have two seeds (`s0, s1`), while intermediate factorial cells (`R3/R4/R6` and `Dense d=256`) are single-seed (`s0`). `holdout_pack_v1` was previously exposed in earlier studies; fresh confirmation on `holdout_pack_v2` is reserved for future work.
   - *Mechanistic open questions:* Our diagnostics are endpoint measurements on 2 validation batches. Testing converged Sinkhorn (more than 5 iterations), active-horizon $\kappa$ switching at step 501, and resource-matched compute controls (e.g., matching total loop visits between staged and cold schedules) are concrete next steps.

---

## 6. Reproducibility

Every run completed $1{,}000/1{,}000$ updates with zero spike skips (`spike_skip_count = 0`). The compact supplement (`supplement_v2_compact.zip`, SHA-256 verified) archives the exact model and training driver (`code/tcdr_model.py`, `code/training.py`, `code/train_experiment.py`, `code/modeling.py`, `code/evaluation.py`), all Phase 25 configs (`configs/`), endpoint probes (`probes/`, `tables/d512_product_rowerr_2b.json`, `tables/moe_expert_specialization_2b.json`), verified run summaries (`tables/summary_tables.json`), 896-document sufficient statistics (`tables/holdout_v1_doc_stats.json`), and the standalone pure-NumPy bootstrap verifier (`code/recompute_paper5_bootstrap.py`).

---

## References

[1] *Multi-Register Residual Routing and Stride-Calibrated Stream-0 Feedback in Weight-Tied Loop Transformers*. rStation, `scaling_loop_transformers_15`, v1 (2026).

[2] *Untied Depth References and Step-Scaling Attribution in Looped Transformers*. rStation, `scaling_loop_transformers_4`, v1 (2026).

[3] *Distinct layers and loop-specific capacity in a small looped MoE language model: quality gains and uncertain depth interactions*. rStation, `scaling_loop_transformers_14`, v1 (2026).

[4] *Interleaved Multi-Stage Weight-Shared Loop Transformers: Separating Depth Capacity from Effective Horizon*. rStation, `scaling_loop_transformers_16`, v2 (2026).

[5] Z. Xie et al. *mHC: Manifold-Constrained Hyper-Connections*. arXiv:2512.24880, v2 (2026).

[6] L. Gong, D. He, Z. Li, T. Qin, L. Wang, and T.-Y. Liu. *Efficient Training of BERT by Progressively Stacking*. ICML, PMLR 97:2337–2346 (2019).

[7] R. T. Q. Chen, Y. Rubanova, J. Bettencourt, and D. Duvenaud. *Neural Ordinary Differential Equations*. NeurIPS (2018).
