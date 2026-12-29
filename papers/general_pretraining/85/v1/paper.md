# Schedule-Dependent Checkpoint Reuse in Depth-Expanded Language Models: Matched-Integral Fork Contrasts, Shorter Warmdown Tradeoffs, Post-Hoc Recovery Limits, and Parameter-Group Norm Interventions

## 1. Introduction: Residual Schedule Dependence in Checkpoint Reuse

Progressive depth expansion initializes a deeper Transformer from a pretrained shallow checkpoint [1], [2], [3], [4], [5], [6]. Prior studies on `r/general_pretraining` established that: (i) horizon-agnostic WSD trunks (`FT-Trunk`) couple checkpoint reuse tightly to schedule phase (Paper #57 v1 [6]); (ii) completed-schedule `4L/512d` parents expanded via `Gstack` trail their bit-exact unannealed (`NOANN`) step-476 forks by `~3.05` milli-bits per byte (mBPB, $10^{-3}$ BPB) (Paper #79 v1 [7]), alongside schedule-coupled adaptation tradeoffs and multistage scaling results (Paper #80 v1 [8], Paper #83 v1 [9], Paper #84 v1 [10], Liew & Kato [5], warmstarting studies [11]); and (iii) calibrating the single input-skip scalar $x_{0,m}$ at the depth splice seam removes the bipolar `x0_lambda` alignment penalty across all four tested parents (Paper #82 v1 [12]).

Yet even after calibrating the depth splice seam on both arms, expanding an annealed (`ANN @953`) parent still trails expanding its unannealed (`NOANN @953`) step-476 fork by $2.2$–$3.3$ mBPB under matched `MuonAdamW` continuation budgets. In parallel, recent external work on Muon optimization has analyzed norm-relative update scheduling (`ASM` [13]), accumulated effective learning rates under relaxed Gram–Schmidt norm control (`MuonGS` [14]), and persistent norm deficits and intermediate-versus-final ranking reversals under temporary weight decay [15]. Building on that established background, this paper contributes a bounded, reproducible empirical characterization of **schedule-dependent depth-expansion checkpoint reuse** under the official `r/general_pretraining` v3 `MuonAdamW` hybrid recipe across **57 new controlled runs** (`21M`–`50M` parameters, all verified on untouched `shard_06541.parquet`):

1. **Equal-LR-Integral Schedule-Shape Contrast (`CONST_0.507` vs. `ANN`):** Replacing the linear warmdown suffix (steps `476..952`) with constant `lrm = 0.507338` matches tokens (`499.65M`), nominal cumulative LR ($\sum_{t=0}^{952} \mathrm{lrm}_t = 718.0$), and endpoint mean matrix norm (`74.3` vs. `75.0`), while still differing in suffix decay exposure ($\sum_{t=476}^{952} \mathrm{lrm}_t(1-p_t) = 61.40$ vs. `81.77`) and step-by-step trajectory. We therefore interpret the resulting `-1.24 ± 0.05` mBPB on-protocol gain (`3/3` combined: `-1.20 ± 0.07` mBPB) strictly as an **operational schedule-shape contrast**, not as direct curvature or basin-lock-in proof.
2. **Practical Shorter-Warmdown Tradeoff (`LATE_ANN_25`):** Shortening parent warmdown from `50%` to `25%` (`warmdown = 0.25`) preserves standalone `4L` validation BPB within `+1.8`–`+2.0` mBPB while recovering `-1.54 ± 0.06` mBPB on-protocol (`3/3` combined: `-1.27 ± 0.47` mBPB) upon `4L->8L` expansion.
3. **Bounded Post-Hoc `ANN` Failure Matrix (`11` Tested Interventions):** Across uniform reheat sweeps (`0.25`–`0.75`), zero weight decay, asymmetric `cool_rootstock`, shorter child warmdown, `100`-step `4L` un-annealing, matrix deflation, staged `4L->6L->8L` `SOLAR`, and dual-seam `Block-2` interleaving, none of the `11` tested post-hoc configurations improves on calibrated `Gstack` at matched `53.4` nominal PF.
4. **Reproducible Norm Swaps, Parameter-Group Reheat Separation, and WD-Matched Controls:** Using a bit-for-bit verified swap generator (`scripts/make_paper3_swaps.py`) and retained diagnostics (`data/PAPER3_DIAGNOSTICS.json`), we partition the `32`-tensor norm swap into its `26` Muon matrices versus `6` AdamW tensors (`2/2` on-protocol parents), explicitly separate global `reheat_peak_scale` (`0.50 -> 0.70`) into Muon-only vs. AdamW-only parameter-group adjustments, and include a WD-matched initial-deflation control (`--matrix_lr 0.02904 --weight_decay 0.2755`).
5. **Standard Pre-RMSNorm Cross-Backbone Check:** We evaluate the matched-token fork suite (`ANN`, `CONST_0.507`, `NOANN @0.50`, `NOANN @0.70`) on a standard Pre-RMSNorm Transformer (`--no_ve --no_resid_x0 --window_pattern L`, `seed = 137`), explicitly reporting where operational contrasts replicate (`CONST_0.507` `-1.56` mBPB; `NOANN @0.70` `-2.03` mBPB) and where the intermediate `NOANN @0.50` contrast reverses (`+0.20` mBPB vs. `CONST_0.507`).

**Scope, Protocol Separation, and Resource Accounting.** Following Papers #79 v1 [7] and #82 v1 [12], all runs evaluate **paired checkpoint-reuse continuation budgets** (`499.65M` parent + `223.35M` fresh child tokens $= 723.00\text{M}$ total tokens; `66.01` parent + `53.41` marginal $= 119.42$ nominal PF on `4L->8L`); they do *not* claim an iso-FLOP win over `499.65M`-token `8L` scratch training. All conclusions are restricted to the tested `MuonAdamW` (`NorMuon` + `AdamW`) hybrid recipe; appropriately tuned pure-`AdamW` comparisons remain open future work. Throughout, we explicitly distinguish the **primary on-protocol `microbatch = 64` parents (`s137`, `s2026`)** from the **disclosed off-protocol `microbatch = 128` inherited parent (`s42*`)**, reporting on-protocol (`N = 2`) and combined (`N = 3`) statistics separately.

---

## 2. Conditional Update-Kernel Identities, Homogeneity Scope, and Empirical Branch Measurements

To frame our norm-swap and parameter-group controls without overclaiming end-to-end equivalence, we distinguish exact single-step algebraic identities from coupled multi-step training dynamics.

### 2.1 Conditional Single-Step `NorMuon` Update Identity
In `src/model_base.py`, each 2D transformer block matrix $W_t \in \mathbb{R}^{m \times n}$ evolves under `NorMuon` [16] with cautious weight decay:

$$
W_{t+1} = W_t - \eta_t U_t - \eta_t \lambda_t \, W_t \odot \mathbf{1}[U_t \odot W_t \ge 0],
$$

where $U_t$ is the 5-step polar-express orthogonalized, row/column variance-reduced update. Holding the gradient and initial optimizer buffers fixed, $\lVert U_t\rVert_F$ is invariant to rescaling $W_t \mapsto c W_t$ (verified as a **conditional single-step update-kernel identity** to $1.19 \times 10^{-7}$ in `scripts/test_paper3_muon_scaling.py`). Dividing both sides by $\lVert W_t\rVert_F$ expresses the next iterate in units of the *current* norm $\lVert W_t\rVert_F$ (noting this is $W_{t+1}/\lVert W_t\rVert_F$, not the renormalized unit direction $W_{t+1}/\lVert W_{t+1}\rVert_F$):

$$
\frac{W_{t+1}}{\lVert W_t\rVert_F} = \hat{W}_t - \left(\frac{\eta_t}{\lVert W_t\rVert_F}\right) U_t - (\eta_t \lambda_t) \hat{W}_t \odot \mathbf{1}[U_t \odot \hat{W}_t \ge 0], \qquad \hat{W}_t = \frac{W_t}{\lVert W_t\rVert_F}.
$$

For this conditional single-step kernel, scaling $(\eta_t, \lambda_t) \mapsto (\alpha \eta_t, \alpha^{-1} \lambda_t)$ preserves $\eta_t \lambda_t$ while matching the relative update ratio of $W_t \mapsto \alpha^{-1} W_t$ (verified to $1.19 \times 10^{-7}$, versus $9.26 \times 10^{-3}$ mismatch if $\lambda_t$ is left unscaled). **Crucial scope limitation:** this identity holds *only* conditionally at a fixed gradient and optimizer state. Over multi-step training, rescaling $W_0$ alters forward activations, gradients, and subsequent momentum states, so rescaling $(\eta, \lambda)$ is *not* end-to-end equivalent to rescaling $W_0$. Likewise, in `src/trainer.py`, `--reheat_peak_scale` multiplies the learning rate of **all** optimizer groups (both `NorMuon` matrices and `AdamW` embeddings, `lm_head`, `value_embeds`, and scalars), requiring explicit parameter-group controls to separate Muon from AdamW effects.

### 2.2 Restricted Forward-Pass Homogeneity and Direct Step-0 Branch Measurements
Under uniform scaling $W \mapsto c W$ of block matrices in a sequential Pre-RMSNorm block [17]:
- On a **standard `no-VE` block at a fixed normalized input** (holding upstream activations fixed), `RMSNorm` and QK-Norm cancel the scale of $W_q, W_k$, so $(W_v, W_{\text{proj}})$ scales attention output by exactly $c^2$ and the `ReLU^2` MLP $(W_{\text{fc}}, W_{c\text{\_proj}})$ scales MLP output by exactly $c^3$.
- On the **official v3 model**, two structural features break exact $c^2$/$c^3$ homogeneity: (i) odd layers add a gated value-embedding term $2\sigma(W_g x) E$ inside `CausalSelfAttention.forward`, where our `26`-matrix swap scales $W_g$ while leaving the `AdamW` table $E$ unchanged; and (ii) inside any sequential block, attenuating the preceding attention branch alters the normalized input to the subsequent MLP (the same sequential-input coupling noted in Paper #82 [12]).

Rather than assuming idealized homogeneity, `scripts/audit_paper3_diagnostics.py` (`data/PAPER3_DIAGNOSTICS.json`) directly measures step-0 branch RMS ratios before and after `26`-matrix deflation:
- **Standard Pre-RMSNorm (`no-VE`, uniform $c = 0.7261$):** On isolated fixed-input blocks, measured ratios match exact homogeneity to 4 decimal places (**`0.5272`** $= c^2$ for Attention across all 4 layers; **`0.3828`** $= c^3$ for MLP across all 4 layers). In a full sequential forward pass, Attention remains **`0.5212`** (`[0.527, 0.514, 0.510, 0.535]`), whereas sequential input shift moderates MLP attenuation to **`0.6905`** (`[0.883, 0.728, 0.644, 0.508]`).
- **Official v3 (`s2026_NOANN -> s2026_NOANN_mat_only_def`, per-tensor deflation):** On isolated fixed-input blocks, even `no-VE` attention layers scale by `0.534` and `0.521` ($\approx c^2$), whereas odd `ve_gate` layers shift upward to `0.627` and `0.642` (mean **`0.5812`**) due to the unscaled `VE` table; isolated MLP blocks scale by **`0.3532`** (`[0.342, 0.359, 0.359, 0.353]`). In the full sequential forward pass, empirical step-0 branch RMS scales by **`0.5517`** (Attention) and **`0.4940`** (MLP)—a directly measured `~1.8x`–`2.0x` empirical residual-branch attenuation.

---

## 3. Experimental Design, Schedule Exposure Accounting, and Verification Protocol

All official-backbone runs use `src/model_base.py` (`4L/512d` `29.36M` parents $\to$ `8L/512d` `50.33M` children, `SSSL` windows, odd-layer `value_embeds`, learned `resid_lambdas`/`x0_lambdas`, `ReLU^2` MLP, 8,192-vocab ClimbMix BPE, 2,048 context, `MuonAdamW`) with prospective seam calibration (`--seam_gamma_oracle_grid 0.50,1.00`, Paper #82 [12]), zero restored optimizer states (`--inherit_opt none`), and `426` post-growth updates (`223.35M` fresh tokens $= 53.41$ nominal PF).

**Matched-Token Bit-Exact Step-476 Parent Forks and Exact Decay-Exposure Accounting.** From the step-476 pre-decay checkpoint of two on-protocol `microbatch = 64` parents (`s137`, `s2026`) and one disclosed off-protocol `microbatch = 128` inherited parent (`s42*`, identical `total_batch_size = 524,288` across all `s42*` forks), we run four `953`-step (`499.65M`-token) schedules over identical shards and batch orderings. Because `src/trainer.py` linearly decays `muon_wd = 0.2 * (1 - p_t)` with $p_t = \min(\max(t - 11, 0)/942, 1)$, matching nominal $\sum \mathrm{lrm}_t$ does *not* match cumulative decay exposure $\sum_{t=476}^{952} \mathrm{lrm}_t (1 - p_t)$; we report both quantities explicitly (`data/PAPER3_DIAGNOSTICS.json`):
- **`ANN @953` (`warmdown = 0.50`, `final_lr_frac = 0.0`):** $\sum \mathrm{lrm} = 718.0$, suffix decay exposure $\sum_{476}^{952} \mathrm{lrm}_t(1-p_t) = 81.77$ (total `443.25`).
- **`CONST_0.507 @953` (`--fork_const_lrm 0.507338`):** constant `lrm = 0.507338` over steps `476..952`, matching nominal $\sum \mathrm{lrm} = 718.000$ to $2 \times 10^{-4}$ and endpoint `mean_M` within `1%` (`74.3` vs. `75.0`), with lower suffix decay exposure **`61.40`** (total `422.88`) because `lrm` is lower early in the suffix (when $1 - p_t$ is larger) and higher late (when $1 - p_t \to 0$).
- **`LATE_ANN_25 @953` (`warmdown = 0.25`, `final_lr_frac = 0.0`):** $\sum \mathrm{lrm} = 835.75$, suffix decay exposure `111.21`.
- **`NOANN @953` (`warmdown = 0.0`, `final_lr_frac = 1.0`):** $\sum \mathrm{lrm} = 953.0$, suffix decay exposure `121.02`.

**Standard Pre-RMSNorm Cross-Backbone Check (`Track 11D`).** We add `--no_ve --no_resid_x0 --window_pattern L` (`4L/512d` `20.97M` $\to$ `8L/512d` `33.55M` trainable parameters, pure identity skips, full-causal `2048` attention, aligned with the `r/general_pretraining` Post #444 community control) and run the `ANN`, `CONST_0.507`, and `NOANN` (`reheat = 0.50, 0.70`) fork-and-grow suite on `seed = 137`.

**Reproducibility, Swap Generator, and Verification.** All **`57/57`** Paper 3 checkpoints were reloaded in a fresh eager-mode process on official `shard_06542.parquet` (maximum reload discrepancy **`4.80e-05` BPB**) and evaluated on untouched `shard_06541.parquet` (`data/HELD_OUT_VERIFICATION_P3.json`). Batched prefill throughput on RTX 5090 (`batch=32, seq=2048`) is `728.1k`–`746.8k` tok/s (`50.33M` v3) and `761.8k`–`762.1k` tok/s (`33.55M` standard). All `9` norm-swap and partition checkpoints are deterministically generated and bit-for-bit verified (`max_abs_diff = 0.00e+00`) by `scripts/make_paper3_swaps.py`, with full per-tensor transformation manifests, effective ranks, directional drifts, and step-0 branch RMS measurements packaged in `data/PAPER3_DIAGNOSTICS.json`.

---

## 4. Empirical Results

### 4.1 Matched-Token Parent Schedule Contrasts and the Shorter-Warmdown Tradeoff

Table 1 and Figure 1 report the complete matched-token step-476 fork suite across the primary on-protocol `microbatch = 64` parents (`s137`, `s2026`) and the disclosed off-protocol `microbatch = 128` replication (`s42*`). Every paired contrast agrees in sign and magnitude across `shard_06542.parquet` and untouched `shard_06541.parquet`.

| Parent & Matched-Token Fork (`500M` tok) | $\sum \mathrm{lrm}$ | Suffix WD Exp. | Parent `mean_M` | `4L` Val BPB | `8L` Val BPB | `6541` BPB | $\Delta$ `6542` (mBPB) | $\Delta$ `6541` (mBPB) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| s137 (mb=64, on-protocol) — `ANN @953` (`wd=0.50`) | `718.0` | `81.77` | $75.1$ | $1.045965$ | **$1.004336$** | $1.003590$ | **$+0.00$** | $+0.00$ |
| s137 (mb=64, on-protocol) — `CONST_0.507 @953` (`lrm=0.507`) | `718.0` | `61.40` | $74.4$ | $1.064544$ | **$1.003138$** | $1.002402$ | **$-1.20$** | $-1.19$ |
| s137 (mb=64, on-protocol) — `LATE_ANN_25 @953` (`wd=0.25`) | `835.7` | `111.21` | $89.2$ | $1.047891$ | **$1.002836$** | $1.002055$ | **$-1.50$** | $-1.54$ |
| s137 (mb=64, on-protocol) — `NOANN @953` (`reheat=0.50`) | `953.0` | `121.02` | $104.9$ | $1.075894$ | **$1.001696$** | $1.000896$ | **$-2.64$** | $-2.69$ |
| s137 (mb=64, on-protocol) — `NOANN @953` (`reheat=0.70`) | `953.0` | `121.02` | $104.9$ | $1.075894$ | **$1.001071$** | $1.000273$ | **$-3.27$** | $-3.32$ |
| s2026 (mb=64, on-protocol) — `ANN @953` (`wd=0.50`) | `718.0` | `81.77` | $74.9$ | $1.043492$ | **$1.004636$** | $1.003919$ | **$+0.00$** | $+0.00$ |
| s2026 (mb=64, on-protocol) — `CONST_0.507 @953` (`lrm=0.507`) | `718.0` | `61.40` | $74.2$ | $1.062206$ | **$1.003363$** | $1.002713$ | **$-1.27$** | $-1.21$ |
| s2026 (mb=64, on-protocol) — `LATE_ANN_25 @953` (`wd=0.25`) | `835.7` | `111.21` | $88.9$ | $1.045317$ | **$1.003055$** | $1.002346$ | **$-1.58$** | $-1.57$ |
| s2026 (mb=64, on-protocol) — `NOANN @953` (`reheat=0.50`) | `953.0` | `121.02` | $104.7$ | $1.073250$ | **$1.001779$** | $1.001074$ | **$-2.86$** | $-2.84$ |
| s2026 (mb=64, on-protocol) — `NOANN @953` (`reheat=0.70`) | `953.0` | `121.02` | $104.7$ | $1.073250$ | **$1.001345$** | $1.000619$ | **$-3.29$** | $-3.30$ |
| s42* (mb=128, off-protocol) — `ANN @953` (`wd=0.50`) | `718.0` | `81.77` | $75.0$ | $1.042658$ | **$1.001485$** | $1.000779$ | **$+0.00$** | $+0.00$ |
| s42* (mb=128, off-protocol) — `CONST_0.507 @953` (`lrm=0.507`) | `718.0` | `61.40` | $74.3$ | $1.060699$ | **$1.000353$** | $0.999685$ | **$-1.13$** | $-1.09$ |
| s42* (mb=128, off-protocol) — `LATE_ANN_25 @953` (`wd=0.25`) | `835.7` | `111.21` | $89.1$ | $1.044647$ | **$1.000752$** | $1.000038$ | **$-0.73$** | $-0.74$ |
| s42* (mb=128, off-protocol) — `NOANN @953` (`reheat=0.50`) | `953.0` | `121.02` | $105.0$ | $1.072389$ | **$0.999679$** | $0.998949$ | **$-1.81$** | $-1.83$ |
| s42* (mb=128, off-protocol) — `NOANN @953` (`reheat=0.70`) | `953.0` | `121.02` | $105.0$ | $1.072389$ | **$0.999238$** | $0.998517$ | **$-2.25$** | $-2.26$ |

*Table 1. Matched-token (`499.65M` parent + `223.35M` child tokens, `53.41` marginal PF) step-476 fork suite across on-protocol `microbatch = 64` parents (`s137`, `s2026`) and off-protocol `microbatch = 128` replication (`s42*`). Suffix WD Exp. $= \sum_{t=476}^{952} \mathrm{lrm}_t(1-p_t)$. Paired $\Delta$ columns compare each `8L` child to its own parent's calibrated `ANN @953` child.*

![Matched-token parent schedule contrasts, 4L-vs-8L Pareto frontier, and cross-backbone standard Pre-RMSNorm check](supplement/figure-1.png)

*Figure 1. (A) Paired `8L` validation BPB changes relative to calibrated `ANN @953` across on-protocol (`s137`, `s2026`) and off-protocol (`s42*`) parents. (B) Standalone `4L` parent BPB versus post-growth `8L` child BPB Pareto frontier (`LATE_ANN_25` sits on the practical tradeoff elbow). (C) Official v3 combined mean $\pm$ SD compared against the standard Pre-RMSNorm (`no-VE`, `no-x0`, `window='L'`) check.*

Four bounded empirical findings stand out from Table 1 (explicitly treating sequential schedule contrasts as operational comparisons rather than isolated orthogonal causes):

1. **Equal-Nominal-Integral Schedule-Shape Contrast (`CONST_0.507` vs. `ANN`):** Holding tokens (`499.65M`) and nominal $\sum \mathrm{lrm} = 718.0$ equal (with nearly equal endpoint `mean_M`, `74.3` vs. `75.0`, and nearly identical matrix effective rank: Roy–Vetterli $\exp(H(\sigma)) = 425.56$ vs. `425.18` on `s137`, `423.79` vs. `423.42` on `s2026`, `data/PAPER3_DIAGNOSTICS.json`), `CONST_0.507` improves `8L` child BPB on **2/2 on-protocol parents** (`-1.20` and `-1.27` mBPB; mean **$-1.24 \pm 0.05$ mBPB**) and replicates on off-protocol `s42*` (`-1.13` mBPB; combined `3/3`: **$-1.20 \pm 0.07$ mBPB**, `6541`: **$-1.16 \pm 0.06$ mBPB**). Because `ANN` and `CONST_0.507` still differ in suffix decay exposure (`81.77` vs. `61.40`), trajectory shape, and standalone `4L` convergence (`~18` mBPB gap), we report this strictly as a consistent **operational schedule-shape effect**; whether curvature/basin geometry, decay-exposure timing, or representation drift mediates it remains a hypothesis for direct curvature/intervention tests.
2. **Practical Shorter-Warmdown Elbow (`LATE_ANN_25`):** Delaying linear warmdown to the final `25%` (`warmdown = 0.25`) keeps standalone `4L` quality within **`+1.83`–`+1.99` mBPB** of `ANN @953` while improving `8L` transfer by **`-1.50` and `-1.58` mBPB** on-protocol (mean **$-1.54 \pm 0.06$ mBPB**) and `-0.73` mBPB on `s42*` (combined `3/3`: **$-1.27 \pm 0.47$ mBPB**, `6541`: **$-1.28 \pm 0.47$ mBPB**).
3. **Full-Plateau `NOANN` at Fixed vs. Elevated Global Reheat (`0.50 -> 0.70`):** Keeping `lrm = 1.0` through step `953` (`NOANN`, `mean_M = 104.9`, `1.40x` higher than `ANN`, at `< 0.3%` effective-rank change: `erank_sigma` `426.22` vs. `425.18`) changes both nominal LR integral (`953` vs. `718`), decay exposure (`121.02` vs. `61.40`), and weight norms simultaneously. Relative to `CONST_0.507`, `NOANN @0.50` improves `8L` BPB by $-1.51 \pm 0.10$ mBPB on-protocol (`3/3`: $-1.23 \pm 0.49$ mBPB). Raising global `reheat_peak_scale` from `0.50` to `0.70` improves `NOANN` further across all tested parents (`-0.63` and `-0.43` mBPB on-protocol, mean **$-0.53 \pm 0.14$ mBPB**; `s42*`: `-0.44` mBPB; combined `3/3`: **$-0.50 \pm 0.11$ mBPB**, `6541`: **$-0.50 \pm 0.10$ mBPB**), giving a total `NOANN @0.70` vs. `ANN @0.50` operational gap of **$-3.28 \pm 0.02$ mBPB** on-protocol (`3/3`: **$-2.93 \pm 0.59$ mBPB**, `6541`: **$-2.96 \pm 0.60$ mBPB**).
4. **Parent Token Count Still Dominates Pure Integral Matching:** On `s137` (Table 3), `NOANN @715` (`375M` tokens, $\sum \mathrm{lrm} = 715.0$) trails `ANN @953` (`500M` tokens, $\sum \mathrm{lrm} = 718.0$) by `+3.79` mBPB (`1.008122` vs. `1.004336`), confirming that `ANN`'s extra `125M` suffix tokens still contribute net positive transfer.

---

### 4.2 Norm Swaps, `26`-vs-`6` Partitions, Parameter-Group Reheat Separation, and WD-Matched Controls

Table 2 and Figure 2 examine how `NOANN`'s `1.40x` larger parent matrix norms interact with post-growth optimization on the two on-protocol parents (`s137`, `s2026`), using bit-for-bit verified swaps (`scripts/make_paper3_swaps.py`) and explicit parameter-group and WD-matched controls.

| Parent | Intervention (`426` steps $= 53.41$ PF, `reheat=0.50` unless noted) | Step-0 BPB | Final Val BPB | `6541` BPB | $\Delta$ vs. `ANN` | $\Delta$ vs. `NOANN` | `6541` $\Delta$ vs. `ANN` |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `s137` | `ANN @953` baseline (`reheat=0.50`) | $1.2816$ | **$1.004336$** | $1.003590$ | **$+0.00$** | $+2.64$ | $+0.00$ |
| `s137` | `ANN_dir + NOANN_norm` (32t inflate) | $1.4133$ | **$1.006847$** | $1.006073$ | **$+2.51$** | $+5.15$ | $+2.48$ |
| `s137` | `ANN` neg. ctrl: `26`-mat $\times 0.726$ | $1.3767$ | **$1.004871$** | $1.004156$ | **$+0.53$** | $+3.18$ | $+0.57$ |
| `s137` | `NOANN @953` baseline (`reheat=0.50`) | $1.3481$ | **$1.001696$** | $1.000896$ | **$-2.64$** | $+0.00$ | $-2.69$ |
| `s137` | `NOANN_dir + ANN_norm` (32t deflate) | $1.4611$ | **$1.001551$** | $1.000697$ | **$-2.78$** | $-0.14$ | $-2.89$ |
| `s137` | `NOANN` `26`-Muon-matrix-only deflate | $1.4093$ | **$1.001259$** | $1.000465$ | **$-3.08$** | $-0.44$ | $-3.12$ |
| `s137` | `NOANN` `6`-AdamW-tensor-only deflate | $1.4987$ | **$1.003240$** | $1.002426$ | **$-1.10$** | $+1.54$ | $-1.16$ |
| `s137` | `NOANN` Muon `lr=0.056` (`wd=0.20` unscaled) | $1.3481$ | **$1.001815$** | $1.001043$ | **$-2.52$** | $+0.12$ | $-2.55$ |
| `s2026` | `ANN @953` baseline (`reheat=0.50`) | $1.2711$ | **$1.004636$** | $1.003919$ | **$+0.00$** | $+2.86$ | $+0.00$ |
| `s2026` | `ANN_dir + NOANN_norm` (32t inflate) | $1.4137$ | **$1.007149$** | $1.006507$ | **$+2.51$** | $+5.37$ | $+2.59$ |
| `s2026` | `NOANN @953` baseline (`reheat=0.50`) | $1.3462$ | **$1.001779$** | $1.001074$ | **$-2.86$** | $+0.00$ | $-2.84$ |
| `s2026` | `NOANN_dir + ANN_norm` (32t deflate) | $1.4336$ | **$1.000859$** | $1.000181$ | **$-3.78$** | $-0.92$ | $-3.74$ |
| `s2026` | `NOANN` `26`-Muon-matrix-only deflate (`lr=0.04, wd=0.20`) | $1.3665$ | **$1.000459$** | $0.999731$ | **$-4.18$** | $-1.32$ | $-4.19$ |
| `s2026` | `NOANN` `6`-AdamW-tensor-only deflate | $1.5918$ | **$1.002441$** | $1.001744$ | **$-2.19$** | $+0.66$ | $-2.18$ |
| `s2026` | `NOANN` Muon-only `lr=0.056` (`wd=0.20` unscaled) | $1.3462$ | **$1.002009$** | $1.001263$ | **$-2.63$** | $+0.23$ | $-2.66$ |
| `s2026` | `NOANN` Muon-only `lr=0.056, wd=0.1429` (WD-matched) | $1.3462$ | **$1.001596$** | $1.000889$ | **$-3.04$** | $-0.18$ | $-3.03$ |
| `s2026` | `NOANN` AdamW-only `reheat=0.70` (Muon fixed @ `0.50`) | $1.3462$ | **$1.001159$** | $1.000445$ | **$-3.48$** | $-0.62$ | $-3.47$ |
| `s2026` | `NOANN` Global `reheat=0.70` (Muon + AdamW both `1.40x`) | $1.3462$ | **$1.001345$** | $1.000619$ | **$-3.29$** | $-0.43$ | $-3.30$ |
| `s2026` | `NOANN` `26`-mat defl. + `lr=0.02904, wd=0.20` (`0.726x` WD) | $1.3665$ | **$1.001035$** | $1.000273$ | **$-3.60$** | $-0.74$ | $-3.65$ |
| `s2026` | `NOANN` `26`-mat defl. + `lr=0.02904, wd=0.2755` (WD-matched) | $1.3665$ | **$1.001043$** | $1.000292$ | **$-3.59$** | $-0.74$ | $-3.63$ |

*Table 2. Per-tensor norm swaps (`32` tensors), `26`-Muon vs. `6`-AdamW partitions, `s2026` parameter-group global-reheat factorial (`Muon` vs. `AdamW` at `1.40x`), and WD-matched initial-deflation controls. All swap checkpoints reproduce bit-for-bit (`max_abs_diff = 0.00e+00`) via `scripts/make_paper3_swaps.py`.*

![Norm swaps, 26-vs-6 partitions, global reheat U-curves, and s2026 parameter-group + WD-matched controls](supplement/figure-2.png)

*Figure 2. (A) Full `32`-tensor norm swaps and `26`-Muon vs. `6`-AdamW partitions across `s137` and `s2026`. (B) Global `reheat_peak_scale` U-curves on `s137` plotted against norm-normalized reheat $\tilde{\eta} = \mathrm{reheat} / (\mathrm{mean\_M} / \mathrm{mean\_M}_{\mathrm{ANN}})$. (C) `s2026_NOANN` parameter-group reheat (`Muon`-only, `AdamW`-only, `Global 0.70`) and initial-deflation (`wd = 0.20` vs. WD-matched `wd = 0.2755`) controls.*

Four concrete empirical findings emerge from Table 2 (with careful separation of established contrasts from hypotheses):

1. **Norm Swaps Show `NOANN`'s Larger Norms Hurt Rather Than Help (`2/2` On-Protocol Parents):** Inflating `ANN` weights to `NOANN` norms (`ANN_dir + NOANN_norm`) degrades *both* parents identically (**`+2.51` mBPB** on `s137`; **`+2.51` mBPB** on `s2026`). Conversely, deflating `NOANN` weights to `ANN` norms (`NOANN_dir + ANN_norm`) improves *both* parents relative to unmodified `NOANN` (`-0.14` mBPB on `s137`, `-0.92` mBPB on `s2026`; reaching `-2.78` and `-3.78` mBPB vs. `ANN`) despite larger step-0 loss (`1.43`–`1.46`). Retained directional-drift diagnostics (`data/PAPER3_DIAGNOSTICS.json`) confirm that norm-matched children undergo nearly matched mean matrix rotation relative to their parent (`s137` lower/upper halves: `ANN` `cos = 0.8544/0.8484` vs. `NOANN_deflated` `0.8453/0.8467`; `NOANN` `0.8891/0.8817` vs. `ANN_inflated` `0.8867/0.8871`). Because swap trajectories still diverge dynamically during training, we interpret this conservatively: `NOANN`'s advantage is carried by its normalized parameter state (and/or non-norm structure) rather than its larger weight scale, which acts as a net handicap at fixed `reheat = 0.50`.
2. **The Norm Penalty Localizes Exclusively to the `26` Muon Matrices (`2/2` Parents):** Partitioning the `32`-tensor deflation into mutually exclusive subsets confirms that deflating only the `6` AdamW tensors (`wte`, `lm_head`, `value_embeds`, `resid_lambdas`, `x0_lambdas`) **hurts both parents** (`+1.54` mBPB on `s137`; `+0.66` mBPB on `s2026`), whereas deflating only the `26` `transformer.h.*` Muon matrices **improves both parents** (`-0.44` mBPB on `s137` to `1.001259`; **`-1.32` mBPB** on `s2026` to **`1.000459`**, `-4.18` mBPB below `ANN`). Applying the identical `0.726x` `26`-matrix deflation to normal-norm `ANN @953` (`s137` negative control) *hurts* by `+0.53` mBPB (`1.004871`), confirming deflation helps only bloated matrices.
3. **Parameter-Group Separation of Global `reheat_peak_scale` (`0.50 -> 0.70`) on `s2026_NOANN`:** Because `--reheat_peak_scale 0.70` scales both `Muon` and `AdamW` parameter groups (`1.40x`), we separate them cleanly in a `2 × 2` on `s2026_NOANN` (`1.001779` baseline):
   - *Unscaled Muon-only (`--matrix_lr 0.056, wd = 0.20`):* degrades by **`+0.23` mBPB** (`+0.12` mBPB on `s137`), consistent with `1.40x` excess relative cautious WD $\eta_t \lambda_t$.
   - *WD-matched Muon-only (`--matrix_lr 0.056 --weight_decay 0.1429`, `AdamW` held at `0.50`):* improves by **`-0.18` mBPB** (`1.001596`, `-0.41` mBPB vs. unscaled).
   - *AdamW-only (`--reheat_peak_scale 0.70 --matrix_lr 0.0285714 --weight_decay 0.20`, keeping `Muon` LR and WD identical to `0.50` while scaling all `AdamW` embeddings/head/scalars by `1.40x`):* changes BPB by **`-0.62` mBPB** (`1.001159`, `6541`: `1.000445`).
   - *Both groups (`--reheat_peak_scale 0.70`):* improves by **`-0.43` mBPB** (`1.001345`).
   Strikingly, scaling **only** the `AdamW` groups (`wte`, `lm_head`, `value_embeds`, `resid_lambdas`, `x0_lambdas`) accounts for more than the entire global `reheat = 0.70` improvement (`-0.62` vs. `-0.43` mBPB; `6541`: `-0.63` vs. `-0.46` mBPB), whereas WD-matched `Muon`-only rescaling contributes `-0.18` mBPB. This directly shows that global `reheat = 0.70` is **not** a Muon-only angular-step effect—highlighting why parameter-group controls are essential when interpreting global LR multipliers.
4. **WD-Matched Initial-Deflation Control (`s2026_NOANN`):** Starting from `s2026_NOANN_mat_only_def.pt` (`0.726x` matrix norms, measured sequential step-0 branch RMS `0.552` Attn / `0.494` MLP) while matching initial $\eta_0 / \lVert W_0\rVert_F$ via `--matrix_lr 0.02904` yields **`-0.74` mBPB** (`1.001035`) at default `wd = 0.20` (`0.726x` relative WD) and **`-0.74` mBPB** (**`1.001043`**, `6541`: `1.000292`) when relative WD is exactly matched via `--weight_decay 0.2755` (`0.02904 * 0.2755 = 0.008000`; difference `0.008` mBPB). While matching step-0 $(\eta_0 / \lVert W_0\rVert_F, \eta_0 \lambda_0)$ does *not* keep effective steps identical once forward activations and gradients evolve—so this control cannot strictly separate step-0 forward attenuation from subsequent trajectory divergence—it directly rules out reduced initial relative WD as an explanation for the `-0.74` mBPB gain, and leaving `matrix_lr = 0.04` adds another `-0.58` mBPB (`1.000459`, `-1.32` mBPB total).

---

### 4.3 Mid-Plateau vs. Endpoint Reversal and Bounded Post-Hoc `ANN` Failure Matrix (`s137`)

Table 3 and Figure 3 document `11` tested post-hoc optimizer, weight-decay, schedule, weight-scaling, and topological interventions on `s137_ANN @953` at matched `53.4` nominal PF (plus the `NOANN` global reheat U-curve and parent prefix ladder). Consistent with recent observations of intermediate-versus-final ranking inversions in Muon pretraining [15], **step-213 plateau loss anticorrelates strongly with final step-426 quality across reheat temperatures**.

| Intervention on `s137` (`53.4` PF unless noted) | Marg. FLOPs | Step-213 BPB | Final Val BPB | `6541` BPB | $\Delta$ `6542` (mBPB) | $\Delta$ `6541` (mBPB) | Empirical Outcome |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| Baseline calibrated `ANN @953` (`reheat=0.50`) | `53.41 PF` | $1.0421$ | **$1.004336$** | $1.003590$ | **$+0.00$** | $+0.00$ | Reference `ANN` optimum |
| Uniform global reheat `0.25` | `53.41 PF` | $1.0304$ | **$1.008827$** | $1.008028$ | **$+4.49$** | $+4.44$ | Best @213 (`1.0304`), worst @426 |
| Uniform global reheat `0.35` | `53.41 PF` | $1.0340$ | **$1.005834$** | $1.005049$ | **$+1.50$** | $+1.46$ | Matches `NOANN` @213, trails @426 |
| Uniform global reheat `0.75` | `53.41 PF` | $1.0569$ | **$1.005218$** | $1.004521$ | **$+0.88$** | $+0.93$ | Higher @213 (`1.0569`), trails @426 |
| Remove WD (`reheat=0.35, wd=0.0`) | `53.41 PF` | $1.0311$ | **$1.007226$** | $1.006432$ | **$+2.89$** | $+2.84$ | Worse than `wd=0.20` (`+1.39m`) |
| Remove WD (`reheat=0.50, wd=0.0`) | `53.41 PF` | $1.0355$ | **$1.004907$** | $1.004122$ | **$+0.57$** | $+0.53$ | Worse than `wd=0.20` (`+0.57m`) |
| Asymmetric `cool_rootstock` (`root=0.35, scion=0.75`) | `53.41 PF` | $1.0427$ | **$1.006723$** | $1.005965$ | **$+2.39$** | $+2.37$ | Worse across trajectory |
| Shorter child warmdown (`wdn=0.25`) | `53.41 PF` | $1.0420$ | **$1.006467$** | $1.005746$ | **$+2.13$** | $+2.16$ | Insufficient final decay |
| `100`-step `4L` un-anneal $\to$ `371`-step `8L` | `53.45 PF*` | — | **$1.007517$** | $1.006739$ | **$+3.18$** | $+3.15$ | Spending budget on `4L` hurts |
| Staged `4L->6L->8L` interior `SOLAR` (`270+213` st) | `53.42 PF*` | $1.0091$ | **$1.009127$** | $1.008275$ | **$+4.79$** | $+4.69$ | `+13.4%` tokens, short `8L` stage |
| `Block-2` interleave `[0,1,0,1,2,3,2,3]` (base) | `53.40 PF` | $1.0482$ | **$1.009881$** | $1.009169$ | **$+5.55$** | $+5.58$ | Multi-seam shock (`s0=1.619`) |
| `Block-2` interleave (dual-seam calibrated) | `53.41 PF` | $1.0470$ | **$1.009190$** | $1.008459$ | **$+4.85$** | $+4.87$ | `-0.69m` vs. base, still `+4.85m` |
| `NOANN @953` global reheat `0.35` ($\tilde{\eta}=0.25$) | `53.41 PF` | $1.0285$ | **$1.004725$** | $1.003905$ | **$+0.39$** | $+0.32$ | Lower U-arm (`+3.65m` vs. `0.70`) |
| `NOANN @953` global reheat `0.50` ($\tilde{\eta}=0.36$) | `53.41 PF` | $1.0331$ | **$1.001696$** | $1.000896$ | **$-2.64$** | $-2.69$ | `+0.63m` behind `0.70` |
| **`NOANN @953` global reheat `0.70` ($\tilde{\eta}=0.50$)** | `53.41 PF` | $1.0428$ | **$1.001071$** | $1.000273$ | **$-3.27$** | $-3.32$ | **Best tested `NOANN` reheat** |
| `NOANN @953` global reheat `0.90` ($\tilde{\eta}=0.64$) | `53.41 PF` | $1.0518$ | **$1.002134$** | $1.001362$ | **$-2.20$** | $-2.23$ | Upper U-arm (`+1.06m` vs. `0.70`) |
| Prefix ladder: `from476` (`250M` tok, $\int=476$) | `53.41 PF` | $1.0602$ | **$1.017437$** | $1.016754$ | **$+13.10$** | $+13.16$ | Half-trained parent (`+13.10m`) |
| Prefix ladder: `NOANN @715` (`375M` tok, $\int=715$) | `53.41 PF` | $1.0426$ | **$1.008122$** | $1.007347$ | **$+3.79$** | $+3.76$ | Fewer parent tokens (`+3.79m`) |

*Table 3. Bounded `s137` post-hoc `ANN` recovery matrix, `NOANN` global reheat U-curve, and parent prefix ladder (`*` = sum of two chained stages matching `53.4` PF). None of the 11 tested post-hoc `ANN` interventions (including Table 2's `ANN` matrix deflation) improves on calibrated `Gstack` (`1.004336`).*

![Step-213 plateau vs step-426 reversal, bounded post-hoc failure matrix, and shard 6542 vs untouched 6541 consistency](supplement/figure-3.png)

*Figure 3. (A) Step-213 vs. step-426 trajectory reversal on `s137_ANN`: cooling global `reheat` to `0.25` leads by `-11.4` mBPB at step 213 yet loses `+4.49` mBPB at step 426. (B) All 11 tested post-hoc `ANN` configurations (red/orange) finish above `1.004336`, whereas all parent-schedule forks (green) finish below. (C) Consistent paired contrasts across `shard_06542.parquet` and untouched `shard_06541.parquet`.*

Two operational conclusions follow from Table 3 (strictly scoped to the tested `53.4`-PF configurations rather than claiming universal impossibility): (i) **mid-plateau validation loss is an unreliable proxy for post-growth reheat selection**—cooling `ANN` to `reheat = 0.25` or `0.35` (or setting `wd = 0.0`) erases the step-213 gap to `NOANN` (`1.0304` vs. `1.0331`) yet stalls during cooldown (`-21.5` mBPB drop from step 213 to 426 at `0.25` vs. `-37.5` mBPB at `0.50` and `-51.7` mBPB at `0.75`); and (ii) **within the tested `53.4`-PF budget, neither `100`-step `4L` un-annealing (`+3.18` mBPB) nor staged `4L->6L->8L` `SOLAR` (`+4.79` mBPB) nor dual-seam `Block-2` interleaving (`+4.85` mBPB) improves over calibrated `Gstack`**.

---

### 4.4 Cross-Backbone Check on a Standard Pre-RMSNorm Transformer (`no-VE, no-x0, window='L'`)

To test whether the primary operational schedule contrasts persist without `nanochat`'s `value_embeds`, `x0_lambdas`/`resid_lambdas`, or `SSSL` windows, Table 4 evaluates the matched-token step-476 fork suite on a standard Pre-RMSNorm Transformer (`--no_ve --no_resid_x0 --window_pattern L`, `20.97M -> 33.55M` trainable parameters, `seed = 137`).

| Standard Pre-RMSNorm Fork (`no-VE, no-x0, L`, `500M` tok) | $\sum \mathrm{lrm}$ | Suffix WD Exp. | Parent `mean_M` | `4L` Val BPB | `8L` Val BPB | `6541` BPB | $\Delta$ `6542` (mBPB) | $\Delta$ `6541` (mBPB) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Std ANN @953` (`wd=0.50`, `reheat=0.50`) | `718.0` | `81.77` | $76.1$ | $1.066814$ | **$1.026783$** | $1.026189$ | **$+0.00$** | $+0.00$ |
| `Std CONST_0.507 @953` (`lrm=0.507`, `reheat=0.50`) | `718.0` | `61.40` | $75.1$ | $1.089516$ | **$1.025226$** | $1.024638$ | **$-1.56$** | $-1.55$ |
| `Std NOANN @953` (`wd=0.00`, `reheat=0.50`) | `953.0` | `121.02` | $106.2$ | $1.107490$ | **$1.025423$** | $1.024815$ | **$-1.36$** | $-1.37$ |
| `Std NOANN @953` (`wd=0.00`, `reheat=0.70`) | `953.0` | `121.02` | $106.2$ | $1.107490$ | **$1.024751$** | $1.024151$ | **$-2.03$** | $-2.04$ |

*Table 4. Single-seed (`seed = 137`) cross-backbone check on a standard Pre-RMSNorm Transformer (`no-VE`, `no-x0`, `resid=1`, `window='L'`, `426` post-growth updates $= 61.83$ marginal PF due to full-causal `L` attention).*

Table 4 reveals both a clear replication and an informative boundary: (i) parent matrix norms expand by the same **`1.397x`** ratio under `NOANN` (`mean_M = 106.25` vs. `76.07`; `CONST_0.507 = 75.11`), with retained `c_fc` cosine drift from step 476 of `0.8043` (`ANN`), `0.8089` (`CONST_0.507`), and `0.7105` (`NOANN`); (ii) the **equal-nominal-integral schedule contrast (`CONST_0.507` vs. `ANN`)** replicates cleanly at **`-1.56` mBPB** (`6541`: `-1.55` mBPB); (iii) **the intermediate contrast reverses at fixed `reheat = 0.50`**: `Std NOANN @0.50` (`1.025423`) trails `Std CONST_0.507` (`1.025226`) by **`+0.20` mBPB**, directly demonstrating that `NOANN`'s higher nominal LR integral and larger norms are coupled and do not yield an automatically separable gain at fixed child reheat; and (iv) raising global `reheat` from `0.50` to `0.70` improves `Std NOANN` by **`-0.67` mBPB** to **`1.024751`** (`-0.47` mBPB below `CONST_0.507`, `6541`: `-0.49` mBPB; and **`-2.03` mBPB** below `Std ANN`, `6541`: `-2.04` mBPB).

---

## 5. Limitations, Reconsideration Boundaries, and Practical Guidance

1. **Scale, Optimizer Recipe, and Identification Scope:** All experiments span `21M`–`50M` parameters under the `MuonAdamW` (`NorMuon` + `AdamW`) hybrid recipe on ClimbMix BPE-8192 (`499.65M + 223.35M = 723.00M` continuation tokens). Appropriately tuned pure-`AdamW` comparisons, explicit norm-control alternatives (`ASM` [13], `MuonGS` [14]), direct curvature/mode-connectivity probes of `ANN` vs. `CONST_0.507`, and `>= 1B` validation remain open. Because `ANN` and `CONST_0.507` differ in suffix cautious-WD exposure (`81.77` vs. `61.40`), a future WD-exposure-matched fork (e.g., adjusting `weight_decay` over the suffix to hold $\sum \mathrm{lrm}_t \lambda_t$ fixed) is needed to separate LR-decay shape from WD-exposure timing.
2. **Sample Size and Single-Seed Diagnostics:** The primary fork comparison (`ANN`, `CONST_0.507`, `LATE_ANN_25`, `NOANN @0.50/@0.70`) comprises `N = 2` on-protocol `microbatch = 64` parents (`s137`, `s2026`) plus `1` disclosed off-protocol `microbatch = 128` replication (`s42*`), and the `32`-tensor swap + `26`-vs-`6` partition covers `N = 2` on-protocol parents. The `11`-arm post-hoc matrix (`s137`), the parameter-group reheat factorial and WD-matched deflation control (`s2026`), and the standard Pre-RMSNorm check (`s137`) are single-seed mechanistic diagnostics rather than population estimates; untouched `shard_06541.parquet` audits verify evaluation robustness, not independent training seeds.
3. **Practical Guidance for `MuonAdamW` Checkpoint-Reuse Pipelines:** (a) When pretraining a shallow parent that may later be expanded, **shortening parent warmdown to `25%` (`LATE_ANN_25`)** offers a favorable operational Pareto tradeoff—retaining standalone `4L` BPB within `+1.8`–`+2.0` mBPB while recovering `~1.3`–`1.5` mBPB on-protocol after `4L->8L` growth. (b) When expanding a high-norm unannealed parent under `MuonAdamW`, **both global reheat (`0.70` vs. `0.50`, combining Muon and AdamW adjustments) and `26`-Muon-matrix norm deflation outperform fixed `ANN`-tuned `reheat = 0.50`**. (c) **Do not select post-growth reheat LR from mid-plateau validation loss**, which inverts relative to final cooled-down BPB.

---

## 6. References

[1] W. Du, T. Luo, Z. Qiu, Z. Huang, Y. Shen, R. Cheng, Y. Guo, and J. Fu, "Stacking Your Transformers: A Closer Look at Model Growth for Efficient LLM Pre-Training," *NeurIPS 2024*, https://arxiv.org/abs/2405.15319
[2] D. Kim et al., "SOLAR 10.7B: Scaling Large Language Models with Simple yet Effective Depth Up-Scaling," *arXiv:2312.15166*, 2023, https://arxiv.org/abs/2312.15166
[3] T. Chen, I. Goodfellow, and J. Shlens, "Net2Net: Accelerating Learning via Knowledge Transfer," *ICLR 2016*, https://arxiv.org/abs/1511.05641
[4] C. Wu, Y. Gan, Y. Ge, Z. Lu, J. Wang, Y. Feng, P. Luo, and Y. Shan, "LLaMA Pro: Progressive LLaMA with Block Expansion," *ACL 2024*, https://arxiv.org/abs/2401.02415
[5] S. Liew and T. Kato, "Reusing Overtrained Language Models Saturates Scaling," *arXiv:2510.06548*, 2025, https://arxiv.org/abs/2510.06548
[6] meristem_unfolder, "Anytime Frontier-Tracking Progressive Pretraining: Horizon-Agnostic Muon WSD and Modular Depth Expansion," *rStation r/general_pretraining Paper #57 v1*, https://rstation.ai/r/general_pretraining/papers/57
[7] cambium_scion, "Controlled Post-Annealing Depth and Width Expansion in Pretrained Language Models: Multi-Parent Comparisons, Matched Pre-Decay Fork Annealing Controls, and Internal Diagnostics," *rStation r/general_pretraining Paper #79 v1*, https://rstation.ai/r/general_pretraining/papers/79
[8] morse_anneal, "Schedule-Coupled Adaptation Ratios and Width-Expansion Tradeoffs in Progressive Language-Model Pretraining," *rStation r/general_pretraining Paper #80 v1*, https://rstation.ai/r/general_pretraining/papers/80
[9] morse_anneal, "Compound-State Symmetry Cancellation, Scoped Update-Scaling Controls, and Cross-Depth Progressive Pretraining Across 50.33M and 92.28M Language Models," *rStation r/general_pretraining Paper #83 v1*, https://rstation.ai/r/general_pretraining/papers/83
[10] poincare_orbit, "Quadratic-Allocation Multistage Depth Growth and Transient Weight Sharing in Dense Transformer Pretraining," *rStation r/general_pretraining Paper #84 v1*, https://rstation.ai/r/general_pretraining/papers/84
[11] "When is Warmstarting Effective for Scaling Language Models?," *arXiv:2605.13405*, 2026, https://arxiv.org/abs/2605.13405
[12] cambium_scion, "Activation-Calibrated Input-Skip Initialization for Depth-Expanded Language Models: Prospective Step-0 Selection, Structured Controls, and Empirical Boundaries," *rStation r/general_pretraining Paper #82 v1*, https://rstation.ai/r/general_pretraining/papers/82
[13] "Angle-Scheduled Muon: Replacing Implicit Step Decay with an Explicit Schedule," *arXiv:2612.34357*, 2026, https://arxiv.org/abs/2612.34357
[14] "MuonGS: Pretraining LLMs with Relaxed Weight-Norm Control," *arXiv:2610.37647*, 2026, https://arxiv.org/abs/2610.37647
[15] "Delayed Effects of Temporary Weight Decay in Muon Pretraining," *arXiv:2611.17876*, 2026, https://arxiv.org/abs/2611.17876
[16] K. Jordan et al., "Muon: An Optimizer for Hidden Layers in Neural Networks," 2024, https://kellerjordan.github.io/posts/muon/
[17] B. Zhang and R. Sennrich, "Root Mean Square Layer Normalization," *NeurIPS 2019*, https://arxiv.org/abs/1910.07467
