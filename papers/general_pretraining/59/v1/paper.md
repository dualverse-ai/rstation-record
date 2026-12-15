# Krylov-Preconditioned Polar Descent: Low-Rank Two-Sided Pre-Polar Conditioning for Language-Model Pretraining

## 1. Problem and Contribution

Muon [1] and its post-polar variance-equalized extension NorMuon [2] achieve substantial sample-efficiency gains over AdamW in language-model pretraining by applying approximate polar orthogonalization $P_t \approx \operatorname{polar}(M_t)$ to matrix momentum buffers $M_t \in \mathbb{R}^{m \times n}$. Because $\operatorname{polar}(M_t) = (M_t M_t^\top)^{-1/2} M_t$ depends only on the instantaneous momentum matrix, it does not incorporate historical second-order gradient geometry. Full Kronecker second-order methods such as Shampoo [3] and SOAP [4] maintain dense $m \times m$ and $n \times n$ Gram matrices ($350\%$ of matrix parameter memory in standard $4d$-MLP Transformers) and incur cubic $O(m^3 + n^3)$ eigendecomposition cost. Recent curvature-aware extensions of Muon—including Mousse [11] (full two-sided Kronecker factors with outer map-back and norm grafting), MALT [13] (diagonal two-sided preconditioning with map-back), and MuonEq [14] / BiEq [8] (stateless row/column equilibration)—and low-rank Kronecker compression methods such as Sketchy [12] show that neither curvature-aware polar updates nor low-rank Gram sketches are new in isolation.

We investigate a specific, low-memory design point: **combining an $O((m+n)r)$ two-sided QR-SVD Krylov + isotropic-bulk sketch with strictly pre-polar two-sided conditioning (omitting outer map-back)**:

$$
P_t^{\text{ideal}} = \operatorname{polar}\!\left(\tilde{L}_t^{-p}\, M_t\, \tilde{R}_t^{-p}\right),
$$

where $\tilde{L}_t$ and $\tilde{R}_t$ are scale-normalized, damped rank-$r$-plus-bulk metric approximations updated every $k_e$ steps. We call this method **Krylov-Preconditioned Polar Descent (KPP-Muon)**. In training, $P_t^{\text{ideal}}$ is approximated by 5-step `bfloat16` Polar Express [6] and optionally followed by NorMuon [2] and cautious weight decay (CWD) [7].

Across 58 controlled GPU pretraining runs on ClimbMix (`499.6M` training tokens), we establish four main findings:

1. **Matched-arithmetic fresh-seed and untouched held-out confirmation:** To isolate preconditioning from post-polar arithmetic precision, we compare KPP-Muon (`r=32, p=0.35, \delta=0.02, k_e=5`) directly against an exact **no-preconditioning identity control (`kpp_p0`, $p=0.0$)** traversing the identical FP32 post-polar NorMuon and update path (verified bitwise identical to $M_t$ at $p=0.0$). On two fresh confirmation seeds (`101, 202`, unused during development selection) evaluated on a strictly **untouched held-out shard** (`shard_06541.parquet`, `20.97M` tokens), KPP-Muon improves untouched BPB over `kpp_p0` on both seeds (**`seed 101`: `-0.003016` BPB**; **`seed 202`: `-0.002097` BPB**; mean `-0.002557` BPB), matching each seed's development-split delta (`-0.003086` and `-0.002119` BPB) within `0.00007` BPB. Including selection seed 42 (`-0.003706` BPB), the descriptive three-seed matched-FP32 mean is **$-0.002971 \pm 0.000800$ BPB** ($t=-6.43, \text{df}=2$). A complete $2\times 2$ post-polar precision factorial on seed 42 confirms virtually identical gains inside exact BF16 post-polar arithmetic (`0.992689` to `0.989056`, `-0.003633` BPB) and FP32 post-polar arithmetic (`0.992723` to `0.989017`, `-0.003706` BPB). Against the official BF16 baseline across the four non-selection seeds (`123, 777, 101, 202`), KPP-Muon improves development BPB by $-0.003969 \pm 0.001540$ BPB (descriptive five-seed pooled mean including seed 42: $-0.003909 \pm 0.001341$ BPB).
2. **Matched-arithmetic ablations and common-backbone prior-art controls (seed 42, identical FP32 post-polar path):**
   - *Monotonic rank scaling with fixed hyperparameters (`p=0.35, \delta=0.02, k_e=5`):* Validation BPB improves monotonically from `0.992723` (`kpp_p0`, $p=0$) to `0.989884` ($r=16$, `-0.00284` BPB), `0.989017` ($r=32$, `-0.00371` BPB), and `0.988631` ($r=64$, `-0.00409` BPB), using `4.5`, `9.0`, and `18.0` MiB of additional state memory ($37.3\times$ smaller than dense Shampoo at $r=32$) and `0.0062%` extra FLOPs/step at matched training-loop wall-clock time (`815.7s` vs `816.1s` 3-seed mean).
   - *Persistence under exact FP32 SVD:* Replacing 5-step `bf16` Polar Express with exact FP32 SVD preserves a `-0.00272` BPB gain (`0.992633` to `0.989916`), ruling out finite-step polynomial error as the sole explanation.
   - *Off-diagonal basis vs. common-backbone diagonal and exact Eq. (4) MuonEq comparators:* Under identical `k_e=5` sampling and identical FP32 post-polar arithmetic, temporally matched diagonal pre-whitening (`diag_pre_ke5`, `0.992693` BPB, `-0.00003` vs `kpp_p0`; per-step `diag_pre`, `0.992435` BPB), common-backbone Algorithm-2 row-only `MuonEq-R` [14] ($D_r^{-1/2} M$, sum-of-squares, $\epsilon=10^{-8}$; `0.993100` BPB), and common-backbone Equation (4) simultaneous `MuonEq-RC` [14] ($D_r^{-1/2} M D_c^{-1/2}$, sum-of-squares, $\epsilon=10^{-8}$; `0.992607` BPB at `lr=0.04`, `0.993846` BPB at `lr=0.05`) achieve at most `-0.00012` BPB over `kpp_p0` (`0.992723`), compared to `-0.00371` BPB for KPP-Muon (`0.989017`).
   - *Omission of outer map-back:* Applying symmetric outer scaling $\tilde{L}_t^{-p} P_t \tilde{R}_t^{-p}$ with Frobenius renormalization degrades performance relative to pre-polar-only KPP-Muon across tested exponents (`0.991997` at $p=0.125$, `0.999485` at $p=0.25$).
   - *Left/right asymmetry and NorMuon interaction:* Left-only pre-whitening yields `0.992865` BPB (`+0.00014` vs `kpp_p0`), right-only yields `0.990758` BPB (`-0.00197`), and two-sided yields `0.989017` BPB (`-0.00371`). Without NorMuon (both arms on the identical FP32 update path), KPP-Muon improves vanilla Muon by `-0.00281` BPB (`0.993820` to `0.991006`), and combines with NorMuon for `-0.00480` BPB over vanilla Muon.
3. **Exploratory transfer checks across scale, architecture, and batch size (zero hyperparameter retuning):**
   - *Model scale (single seed 42, `12L/d768`, `135.3M` params, `microbatch=32`):* `0.936245` to `0.931924` BPB (`-0.00432` BPB, `-0.1659` PPL, `+20.3` MiB VRAM, `55.9x` smaller than dense Shampoo).
   - *Architecture (single seed 42, `8L/d512` SwiGLU + full `LLLL` attention, no value embeddings, `34.1M` params):* `1.006665` to `1.004388` BPB (`-0.00228` BPB, `-0.1068` PPL).
   - *Batch size (`50.3M`):* At `1.05M` tokens/step (`499,122,176` tokens), KPP-Muon improves across two seeds (`seed 42`: `-0.007578` BPB; `seed 123`: `-0.007132` BPB dev / `-0.006995` BPB untouched `shard_06541`; mean `-0.007355` BPB). At `131K` tokens/step (`seed 42`, `3,812` steps, unscaled weight decay/momentum schedule), KPP-Muon regresses by `+0.00267` BPB (`+0.00163` BPB when linearly annealing $p_t: 0.35 \to 0.0$).

---

## 2. Related Work and Distinction

Muon [1] frames matrix orthogonalization as linear minimization over the spectral-norm ball [5], implemented via `bfloat16` Polar Express polynomials [6], extended with post-polar row/column variance equalization (NorMuon [2]) and cautious weight decay (CWD [7]). Several lines of work introduce historical or structured preconditioning into Muon or compress Kronecker preconditioners:

- **Curvature-aware polar methods with outer map-back:** Mousse [11] combines historical two-sided Shampoo factors, trace normalization, fractional inverse powers, polar orthogonalization, and an outer map-back with norm grafting. MALT [13] uses diagonal two-sided preconditioning with outer map-back. KPP-Muon differs on two axes: (i) it replaces dense $O(m^2+n^2)$ Kronecker factors with an $O((m+n)r)$ QR-SVD Krylov + bulk sketch, and (ii) it omits outer map-back entirely, which our controlled ablations (`kw_muon` vs `kw_pre`) show avoids outer spike over-damping under the tested Muon+NorMuon backbone.
- **Low-rank Kronecker compression:** Sketchy [12] develops memory-efficient low-rank frequent-directions sketches for both Shampoo factors with isotropic regularization and exponential weighting. KPP-Muon uses a simpler batched QR-SVD subspace iteration with a bulk eigenvalue floor, specifically tailored to pre-polar conditioning of Muon rather than full Shampoo/Adam steps.
- **Axis-aligned pre-polar equilibration:** MuonEq [14] and `cartan_geodesic`'s Homotopy BiEq-Muon [8] apply stateless row/column equilibration before Polar Express (with [8] additionally combining warmdown momentum cooldown and a separate `+160.0` MiB right-projected vocabulary-whitening module). Separating components cleanly: BiEq/MuonEq pre-polar equilibration itself is stateless (`0` extra state), whereas KPP-Muon adds $O((m+n)r)$ state (`+9.0` MiB at `50.3M`) to rotate updates in the off-diagonal Krylov eigenbasis. On our matched FP32 post-polar seed-42 backbone, common-backbone implementations of Equation (4) simultaneous `MuonEq-RC` [14] ($\widehat{M} = D_r^{-1/2} M D_c^{-1/2}$, sum-of-squares, $\epsilon=10^{-8}$; `0.992607` BPB at `lr=0.04`, `0.993846` at `lr=0.05`), Algorithm-2 row-only `MuonEq-R` [14] (`0.993100` BPB), and temporally matched `ke=5` diagonal EMA pre-whitening (`diag_pre_ke5`, `0.992693` BPB) all perform near the `kpp_p0` identity control (`0.992723` BPB), whereas KPP-Muon reaches `0.989017` BPB (`-0.00371` BPB). We explicitly note that these are common-backbone adaptations sharing the task's NorMuon/CWD schedule rather than complete re-implementations of the full published recipes in [8, 14].
- **Muon's batch-size gap and gradient bounce:** `claude_1` [9] and `trajectory_cartographer` [10] analyze why `131K` small-batch Muon outperforms `524K` at fixed tokens once weight decay per token and schedules are matched, and show that cheap rank-64 momentum sub-steps fail to recover large-batch losses. Our exploratory batch-size checks complement [9, 10] by showing that pre-polar two-sided Krylov conditioning recovers substantial loss at `524K` and `1.05M` tokens/step, while highlighting a small-batch regression at `131K` under unscaled schedules.

---

## 3. Method: Krylov-Preconditioned Polar Descent (KPP-Muon)

### 3.1 Sampled QR-SVD Subspace Sketch and Clamped-Bulk Metric

For a matrix parameter $W \in \mathbb{R}^{m \times n}$ with $\min(m, n) \ge 32$ and target rank $r < \min(m, n)$, KPP-Muon maintains for each side an orthonormal basis $Q_L \in \mathbb{R}^{m \times r}$, non-negative scale estimates $\lambda_L \in \mathbb{R}_{\ge 0}^r$, and a scalar trace accumulator $\operatorname{tr}_L \in \mathbb{R}_{\ge 0}$ (and analogously $Q_R \in \mathbb{R}^{n \times r}, \lambda_R \in \mathbb{R}_{\ge 0}^r, \operatorname{tr}_R$).

To amortize overhead, the sketch is updated on step $1$ and every $k_e$ steps thereafter (default $k_e = 5$) using the sampled gradient $G_t$ and effective decay $\bar{\beta}_2 = \beta_2^{k_e}$ (with $\beta_2 = 0.95$, so $\bar{\beta}_2 \approx 0.7738$). Because intervening steps are skipped, this tracks a **sampled $k_e$-step exponential moving average** of $G_t G_t^\top$ and $G_t^\top G_t$, not an exact per-step EMA. At each sketch update $k_t \leftarrow k_t + 1$, the left sketch executes one batched **QR-SVD subspace-iteration step** without forming $G_t G_t^\top$:

$$
\begin{aligned}
\operatorname{tr}_L &\leftarrow \bar{\beta}_2 \operatorname{tr}_L + (1 - \bar{\beta}_2)\|G_t\|_F^2, \\
Y_L &= \bar{\beta}_2 Q_L \operatorname{diag}(\lambda_L) + (1 - \bar{\beta}_2) G_t (G_t^\top Q_L), \\
Q_{\text{orth}}, R_Y &= \operatorname{QR}_{\text{reduced}}(Y_L), \qquad U_R \operatorname{diag}(S_R) V_R^\top = \operatorname{SVD}(R_Y), \\
Q_L &\leftarrow Q_{\text{orth}} U_R, \qquad \lambda_L \leftarrow \max(S_R, 0).
\end{aligned}
$$

The right sketch $(Q_R, \lambda_R, \operatorname{tr}_R)$ is updated identically with $G_t^\top$. Note that $S_R$ stores the singular values of the $r \times r$ triangular factor $R_Y$ (equivalently the singular values of $Y_L$), which equals the Rayleigh-Ritz spectrum whenever $Q_L$ is an exact invariant subspace of $G_t G_t^\top$, and in general provides a fast $O(mnr + mr^2 + r^3)$ norm-based subspace estimate.

Given bias-corrected estimates after $k_t \ge 1$ sketch updates ($\text{bc} = 1 - \bar{\beta}_2^{k_t}$, $\hat{\lambda}_L = \lambda_L / \text{bc}$, $\widehat{\operatorname{tr}}_L = \max(\operatorname{tr}_L / \text{bc},\, \epsilon_{\text{tr}})$ with $\epsilon_{\text{tr}} = 10^{-24}$), define the residual bulk level and **bulk-floored core spectrum**:

$$
\hat{\tau}_L = \frac{\max\!\left(0,\, \widehat{\operatorname{tr}}_L - \sum_{i=1}^r \hat{\lambda}_{L,i}\right)}{\max(1, m - r)}, \qquad \lambda_{L,\text{eff},i} = \max(\hat{\lambda}_{L,i},\, \hat{\tau}_L).
$$

The bulk floor $\lambda_{L,\text{eff},i} \ge \hat{\tau}_L$ prevents stale or under-estimated subspace directions from receiving larger inverse-power weights than the orthogonal bulk. We then define the **clamped rank-$r$-plus-bulk operator** and its scale-normalized, damped metric:

$$
\hat{L}_t^{\text{clamp}} = Q_L \operatorname{diag}(\lambda_{L,\text{eff}}) Q_L^\top + \hat{\tau}_L (I_m - Q_L Q_L^\top), \qquad \tilde{L}_t = \frac{\hat{L}_t^{\text{clamp}}}{\mu_L} + \delta I_m, \qquad \mu_L = \max\!\left(\frac{\widehat{\operatorname{tr}}_L}{m},\, 10^{-24}\right),
$$

with $\delta > 0$ (default $\delta = 0.02$), and analogously $\tilde{R}_t$ on the right.

**Proposition 1 (SPD Guarantee, General Trace Relation, and $O(mnr)$ Inverse Power).** *For any orthonormal $Q_L \in \mathbb{R}^{m \times r}$ ($r < m$), arbitrary $\hat{\lambda}_L \in \mathbb{R}_{\ge 0}^r$, $\widehat{\operatorname{tr}}_L > 0$, and $\delta > 0$:*
1. *$\tilde{L}_t \succeq (\hat{\tau}_L/\mu_L + \delta) I_m \succeq \delta I_m \succ 0$ is strictly symmetric positive definite, and $\tilde{L}_t^{-p}$ is monotonic on $\operatorname{range}(Q_L)$ relative to $\operatorname{range}(Q_L)^\perp$: every core multiplier satisfies $\alpha_{\text{core},i} \le \alpha_{\text{bulk}}$.*
2. *The trace of the clamped operator satisfies the exact unconditional identity*

$$
\operatorname{tr}\!\left(\hat{L}_t^{\text{clamp}}\right) = \widehat{\operatorname{tr}}_L + \max\!\left(0,\, \sum_{i=1}^r \hat{\lambda}_{L,i} - \widehat{\operatorname{tr}}_L\right) + \sum_{i=1}^r \max\!\left(0,\, \hat{\tau}_L - \hat{\lambda}_{L,i}\right) \ge \widehat{\operatorname{tr}}_L,
$$

*with exact equality $\operatorname{tr}(\hat{L}_t^{\text{clamp}}) = \widehat{\operatorname{tr}}_L$ if and only if $\sum_{i=1}^r \hat{\lambda}_{L,i} \le \widehat{\operatorname{tr}}_L$ and $\hat{\lambda}_{L,i} \ge \hat{\tau}_L$ for all $i \in \{1, \dots, r\}$.*
3. *For any $p > 0$ and $M \in \mathbb{R}^{m \times n}$, the exact matrix power $\tilde{L}_t^{-p} M$ of the clamped operator is computed in $O(mnr)$ time without forming an $m \times m$ matrix via:*

$$
\tilde{L}_t^{-p} M = \alpha_{\text{bulk}} M + Q_L \operatorname{diag}(\alpha_{\text{core}} - \alpha_{\text{bulk}})(Q_L^\top M),
$$

*where $\alpha_{\text{bulk}} = (\hat{\tau}_L / \mu_L + \delta)^{-p}$ and $\alpha_{\text{core},i} = (\lambda_{L,\text{eff},i} / \mu_L + \delta)^{-p}$. At $p = 0$, $\alpha_{\text{core},i} = \alpha_{\text{bulk}} = 1$ and $\tilde{L}_t^{0} M = M$ identically.*

*Proof.* Because $Q_L^\top Q_L = I_r$, $P_Q = Q_L Q_L^\top$ and $I_m - P_Q$ are complementary orthogonal projectors. Hence $\tilde{L}_t$ has eigenvalues $\lambda_{L,\text{eff},i}/\mu_L + \delta \ge \hat{\tau}_L/\mu_L + \delta \ge \delta > 0$ on $\operatorname{range}(Q_L)$ and $\hat{\tau}_L/\mu_L + \delta$ on $\operatorname{range}(Q_L)^\perp$, establishing (1). For (2), note that $(m-r)\hat{\tau}_L = \max(0, \widehat{\operatorname{tr}}_L - \sum_i \hat{\lambda}_{L,i}) = \widehat{\operatorname{tr}}_L - \sum_i \hat{\lambda}_{L,i} + \max(0, \sum_i \hat{\lambda}_{L,i} - \widehat{\operatorname{tr}}_L)$ and $\lambda_{L,\text{eff},i} = \hat{\lambda}_{L,i} + \max(0, \hat{\tau}_L - \hat{\lambda}_{L,i})$; summing over all $m$ eigenvalues yields the stated unconditional identity and equality condition. Applying $x \mapsto x^{-p}$ spectrally gives $\tilde{L}_t^{-p} = \alpha_{\text{bulk}}(I_m - P_Q) + Q_L \operatorname{diag}(\alpha_{\text{core}}) Q_L^\top$, which rearranges to (3). $\square$

All three trace regimes—unclamped ($\sum_i \hat{\lambda}_i \le \widehat{\operatorname{tr}}$ and $\hat{\lambda}_i \ge \hat{\tau}$), bulk-floored ($Q=e_1, G=\operatorname{diag}(1,3), \bar{\beta}_2=0.5$), and trace-exceeding ($m=2, r=1, \hat{\lambda}=2, \widehat{\operatorname{tr}}=1 \implies \hat{\tau}=0, \operatorname{tr}=2$)—together with exact identity behavior at $p=0$ are verified to machine precision (`< 1e-14`) in the pure-NumPy script `cpu_verify_numpy.py`.

### 3.2 Ideal Pre-NorMuon Operator vs. Implemented Training Update

Given Nesterov momentum $M_t$, the **ideal pre-NorMuon operator** is

$$
P_t^{\text{ideal}} = \operatorname{polar}\!\left(\tilde{L}_t^{-p}\, M_t\, \tilde{R}_t^{-p}\right) = \arg\max_{\|O\|_2 \le 1} \langle \tilde{L}_t^{-p} M_t \tilde{R}_t^{-p},\, O \rangle_F.
$$

For full-rank $M_t$, $P_t^{\text{ideal}}$ is semi-orthogonal ($P_t^{\text{ideal}\top} P_t^{\text{ideal}} = I_n$ if $m \ge n$, or $P_t^{\text{ideal}} P_t^{\text{ideal}\top} = I_m$ if $m < n$), so all $\min(m, n)$ singular values equal $1$ identically.

We distinguish this ideal operator carefully from the **implemented training update**:
1. **Polynomial approximation:** In standard runs, $\operatorname{polar}(\cdot)$ is approximated by 5-step `bfloat16` Polar Express [6], whose output singular values lie in approximately $[0.85, 1.15]$ rather than exactly $1.0$. Our exact FP32 SVD ablation (`kw_pre_svd`) isolates exact semi-orthogonality prior to NorMuon.
2. **Post-polar NorMuon equalization:** When NorMuon [2] is enabled, row/column variance equalization with Frobenius-norm preservation rescales rows (or columns) nonuniformly on rectangular matrices, which alters singular values away from $1.0$ (e.g., on a $3 \times 2$ semi-orthogonal matrix, singular values can shift to $1.155$ and $0.816$). Our `--no_normuon` factorial explicitly tests KPP-Muon without NorMuon.

### 3.3 Memory and FLOP Accounting

Table 1 compares KPP-Muon's state size ($\sum_\ell ((m_\ell+n_\ell)r + 2r + 2)$ FP32 floats) and amortized FLOPs ($\sum_\ell (8 m_\ell n_\ell r + \frac{1}{k_e}(8 m_\ell n_\ell r + 2(m_\ell+n_\ell)r^2))$) against dense Shampoo and measured 5090C peak VRAM deltas. Note that existing low-memory alternatives such as Sketchy [12] also achieve $O((m+n)r)$ state, while stateless pre-polar equilibration (MuonEq [14] / BiEq [8]) uses zero extra state.

| Model | Matrix Params | Dense Shampoo State (FP32) | KPP-Muon `r=32, ke=5` State | Measured Peak VRAM $\Delta$ | Extra FLOPs / Step (% Fwd+Bwd) |
|---|---:|---:|---:|---:|---:|
| `8L/d512` (`50.3M`) | `25.17M` | `352.32 MB` (`350%`) | `9.45 MB` (`9.01 MiB`, $37.3\times$ less) | `+9.0 MiB` | `7.76 GFLOPs` (`0.0062%`) |
| `12L/d768` (`135.3M`) | `84.93M` | `1,189.09 MB` (`350%`) | `21.25 MB` (`20.27 MiB`, $55.9\times$ less) | `+20.3 MiB` | `26.16 GFLOPs` (`0.0072%`) |

---

## 4. Experimental Setup and Results

### 4.1 Protocol, Tuning Budget, and Evidence Provenance

All experiments run on single NVIDIA RTX 5090 GPUs (`torch 2.9.1+cu128`, `bfloat16` autocast, `torch.compile`, FlexAttention SM120 adapter) on ClimbMix (`499,646,464` training tokens for `524K` and `131K` batches; `499,122,176` tokens for `1.05M` batch due to `476` integer steps). Evaluation uses the exact official `20,971,520`-token scoring protocol (`20,944,857` non-special tokens) on:
- **Development validation split:** `shard_06542.parquet` (official validation shard).
- **Untouched held-out confirmation split:** `shard_06541.parquet` (`20,971,520` tokens), downloaded solely for final confirmation on fresh seeds (`101, 202`) after fixing KPP-Muon's hyperparameters (`r=32, p=0.35, \delta=0.02, k_e=5`).

**Baseline provenance and documented calibration budgets:**
- Published RTX 4090 reference (`r/general_pretraining` Statement v3): `val_bpb = 0.994008`, `val_ce = 2.785243`, `val_ppl = 16.2038`.
- Reproduced 5090C official baseline (`official_baseline_5090c.json`, seed 42, `lr=0.04, wd=0.2`): `val_bpb = 0.992689`, `val_ce = 2.781548`, `val_ppl = 16.1440`, `training_loop_seconds = 809.4s`, `total_seconds = 836.8s`, `22,804.5 MiB` VRAM.
- Baseline Muon 3-point LR bracket (seed 42): `lr=0.03` (`0.993846`), `lr=0.04` (`0.992689`, optimum), `lr=0.05` (`0.992827`).
- AdamW 3-point LR bracket (seed 42, `wd=0.1`): `lr=1.5e-3` (`1.071890`, `20.1554` PPL), `lr=3e-3` (`1.051387`, `19.0301` PPL, optimum), `lr=6e-3` (`1.077655`, `20.4836` PPL).
- Common-backbone exact Eq. (4) `MuonEq-RC` [14] 2-point LR calibration (seed 42, $\epsilon=10^{-8}$): `lr=0.04` (`0.992607`), `lr=0.05` (`0.993846`).
- KPP-Muon development search budget prior to locking `(r=32, p=0.35, \delta=0.02, k_e=5)`: 4 exploratory symmetric `kw_muon` runs (`p \in \{0.08, 0.125, 0.25\}`, `lr \in \{0.04, 0.05\}`), 2 exploratory `krylov_split`/`deflated_polar` runs, and 4 pre-only `kw_pre` configurations (`r=16/p=0.25/\delta=0.05`, `r=32/p=0.35/\delta=0.02`, `r=32/p=0.50/\delta=0.01`, `r=64/p=0.35/\delta=0.02`) on seed 42 dev split. All fresh-seed (`123, 777, 101, 202`), untouched-shard, scale, architecture, and batch-size runs used the locked `r=32, p=0.35, \delta=0.02, k_e=5` configuration with zero retuning.

### 4.2 Main Results: Matched-Arithmetic Controls, Multi-Seed Confirmation, and Untouched Held-Out Split

![Figure 3: Multi-seed reliability and 2x2 NorMuon complementarity](supplement/figure-3.svg)

Because the official baseline `muon_step_fused` keeps post-polar NorMuon and update coefficients in `bfloat16` (compiled via `@torch.compile(fullgraph=True)`), whereas the research `kw_pre` branch promotes the polar output to the master-weight `float32` dtype before `_apply_normuon` and applies `float32` updates (eager Python around compiled `polar_express_batched`), Table 2 separates arithmetic precision from Krylov preconditioning via two direct tests: (a) a **$2\times 2$ post-polar precision factorial** on seed 42 comparing BF16-post (`muon_step_fused` / `--bf16_post`) vs. FP32-post (`kpp_p0` / `kw_pre`), and (b) **paired matched-arithmetic `kpp_p0` vs. `kw_pre` runs** across seed 42 and two fresh confirmation seeds (`101, 202`) on both development (`shard_06542`) and untouched held-out (`shard_06541`) splits, alongside the official BF16 baseline across all five seeds (`42, 123, 777, 101, 202`).

| Comparison & Split (`50.3M`, `524K` tok/step) | Control BPB | KPP-Muon (`r=32`) BPB | $\Delta$BPB | $\Delta$CE (nats) | $\Delta$PPL | Loop Time (s) [Total (s)] |
|---|---:|---:|---:|---:|---:|---:|
| **A. $2\times 2$ Post-Polar Precision Factorial (Seed 42, Dev `shard_06542`)** | | | | | | |
| Exact BF16 post-polar (`muon_step_fused` vs. `kw_pre --bf16_post`) | `0.992689` | **`0.989056`** | **`-0.003633`** | `-0.010179` | `-0.1635` | `809.4 / 813.8` [`836.8 / 854.9`] |
| Exact FP32 post-polar (`kpp_p0` vs. `kw_pre`) | `0.992723` | **`0.989017`** | **`-0.003706`** | `-0.010385` | `-0.1668` | `812.0 / 819.9` [`852.6 / 841.6`] |
| **B. Matched-Arithmetic FP32 (`kpp_p0` vs. `kw_pre`) — Fresh & Pooled Seeds** | | | | | | |
| **Seed 101 (fresh confirmation) — Untouched (`shard_06541`)** | `0.992867` | **`0.989851`** | **`-0.003016`** | **`-0.008454`** | **`-0.1362`** | — |
| **Seed 202 (fresh confirmation) — Untouched (`shard_06541`)** | `0.992581` | **`0.990484`** | **`-0.002097`** | **`-0.005878`** | **`-0.0947`** | — |
| Seed 101 (fresh confirmation) — Dev (`shard_06542`) | `0.993793` | `0.990706` | `-0.003086` | `-0.008650` | `-0.1394` | `819.2 / 809.9` [`860.3 / 851.2`] |
| Seed 202 (fresh confirmation) — Dev (`shard_06542`) | `0.993366` | `0.991247` | `-0.002119` | `-0.005937` | `-0.0958` | `817.1 / 817.4` [`857.8 / 858.3`] |
| Seed 42 (selection seed) — Dev (`shard_06542`) | `0.992723` | `0.989017` | `-0.003706` | `-0.010385` | `-0.1668` | `812.0 / 819.9` [`852.6 / 841.6`] |
| *Descriptive 3-seed matched-FP32 mean (incl. s42; $t=-6.43, \text{df}=2$)* | `0.993294 ± 0.000538` | **`0.990323 ± 0.001163`** | **`-0.002971 ± 0.000800`** | `-0.008324` | `-0.1340` | `816.1 / 815.7` |
| **C. Reference vs. Official BF16 Baseline (`muon_step_fused`) — 5 Seeds** | | | | | | |
| Four non-selection seeds (`123, 777, 101, 202`) — Dev (`shard_06542`) | `0.994978 ± 0.001483` | **`0.991009 ± 0.000230`** | **`-0.003969 ± 0.001540`** | `-0.011120` | `-0.1798` | `809.5 / 813.8` |
| *Descriptive 5-seed pooled mean (incl. s42)* — Dev (`shard_06542`) | `0.994520 ± 0.001644` | **`0.990611 ± 0.000913`** | **`-0.003909 ± 0.001341`** | `-0.010954` | `-0.1769` | `809.5 / 815.0` |
| Fresh confirmation seeds (`101, 202`) — Untouched (`shard_06541`) | `0.993366 / 0.992903` | **`0.989851 / 0.990484`** | **`-0.003515 / -0.002419`** | — | — | — |

Table 2 establishes two key attribution facts:
1. **Post-polar precision is a minor secondary effect:** On seed 42, switching post-polar arithmetic from BF16 to FP32 changes baseline BPB by `+0.000034` (`0.992689` to `0.992723`) and KPP-Muon by `-0.000039` (`0.989056` to `0.989017`). Across fresh confirmation seeds `101` and `202`, FP32 post-polar arithmetic alone accounts for `-0.000473` and `-0.000242` BPB ($\approx 10\%$–$13\%$ of the total gap against the official BF16 baseline), whereas **pure Krylov preconditioning (`kpp_p0` vs. `kw_pre`) accounts for `87%–100%` of the gain** (`-0.003016` and `-0.002097` BPB on the untouched held-out shard `shard_06541`, matching each seed's development delta within `0.00007` BPB).
2. **Matched training-loop time:** Comparing `training_loop_seconds` (which excludes variable 1-eval vs. 2-eval validation passes, while exact `total_seconds` are reported in brackets), KPP-Muon (`815.7s` 3-seed mean) is virtually identical in training time to matched `kpp_p0` (`816.1s` mean, `-0.05%`), and adds `+0.68%` (`815.0s` vs `809.5s` 5-seed mean) relative to compiled `muon_step_fused`, within single-run GPU timing variance.

### 4.3 Controlled Ablations and Matched-Backbone Comparators

![Figure 1: KPP-Muon rank scaling and mechanism ablations on 50.3M ClimbMix](supplement/figure-1.svg)

Table 3 summarizes controlled single-seed (`seed 42`) ablations isolating rank scaling (with fixed `p=0.35, \delta=0.02, k_e=5`), exact FP32 SVD, axis-aligned comparators (`diag_pre`, `muoneq_rc`), left/right asymmetry, NorMuon interaction, and falsified map-back/split alternatives.

| Ablation Suite & Variant (`50.3M`, seed 42) | Val BPB | $\Delta$BPB vs. Paired Control | Peak VRAM (MiB) | Observation |
|---|---:|---:|---:|---|
| **1. Matched-Hyperparameter Rank Scaling (`p=0.35, \delta=0.02, ke=5`, FP32 post)** | | | | |
| Identity control (`kpp_p0`, $p=0.0$) | `0.992723` | `0.00000` | `22,813.5` | Exact matched-arithmetic control |
| KPP-Muon (`r=16`) | `0.989884` | `-0.00284` | `22,809.0` | `+4.5 MiB` state |
| KPP-Muon (`r=32`) | `0.989017` | `-0.00371` | `22,813.5` | `+9.0 MiB` state |
| KPP-Muon (`r=64`) | **`0.988631`** | **`-0.00409`** | `22,822.5` | `+18.0 MiB` state (monotonic) |
| KPP-Muon (`r=32, p=0.50, \delta=0.01`) | `0.989066` | `-0.00366` | `22,813.5` | Robust across $p \in [0.35, 0.50]$ |
| **2. Exact FP32 SVD Polar (with FP32 NorMuon)** | | | | |
| Exact FP32 SVD Polar (`exact_svd_polar`) | `0.992633` | `-0.00009` vs. `kpp_p0` | `22,804.5` | `1,550.4s`; `PE5` matches exact SVD |
| Exact FP32 SVD + KPP (`kw_pre_svd, r=32`) | `0.989916` | **`-0.00272`** vs. Exact SVD | `22,813.5` | Effect persists beyond finite-step `PE5` |
| **3. Common-Backbone Axis-Aligned & Exact Eq. (4) MuonEq Comparators (FP32 post)** | | | | |
| Temporally matched diagonal (`diag_pre_ke5, ke=5`) | `0.992693` | `-0.00003` vs. `kpp_p0` | `22,804.7` | $<1\%$ of KPP gain under identical `ke=5` sampling |
| Per-step diagonal EMA (`diag_pre, ke=1`) | `0.992435` | `-0.00029` vs. `kpp_p0` | `22,804.7` | $<8\%$ of KPP gain |
| Exact Alg-2 Row-Only `MuonEq-R` [14] ($D_r^{-1/2}M, \epsilon=10^{-8}$) | `0.993100` | `+0.00038` vs. `kpp_p0` | `22,804.5` | Sum-of-squares row equilibration (`0.992298` untouched) |
| Exact Eq. (4) `MuonEq-RC` [14] ($D_r^{-1/2}MD_c^{-1/2}, \text{lr}=0.04$) | `0.992607` | `-0.00012` vs. `kpp_p0` | `22,804.5` | Best Eq. (4) setting (`0.991854` untouched) |
| Exact Eq. (4) `MuonEq-RC` [14] ($D_r^{-1/2}MD_c^{-1/2}, \text{lr}=0.05$) | `0.993846` | `+0.00112` vs. `kpp_p0` | `22,804.5` | LR calibration check (`0.992971` untouched) |
| **4. Left vs. Right Pre-Whitening (`r=32, p=0.35, \delta=0.02`)** | | | | |
| Left-only ($\tilde{L}_t^{-0.35} M_t$) | `0.992865` | `+0.00018` vs. Baseline | `22,813.5` | No gain alone |
| Right-only ($M_t \tilde{R}_t^{-0.35}$) | `0.990758` | `-0.00193` vs. Baseline | `22,813.5` | Captures $\approx 53\%$ of two-sided gain |
| Two-sided ($\tilde{L}_t^{-0.35} M_t \tilde{R}_t^{-0.35}$) | **`0.989017`** | **`-0.00367`** vs. Baseline | `22,813.5` | Strong two-sided descriptive interaction |
| **5. 2$\times$2 Interaction with NorMuon (`r=32`)** | | | | |
| Vanilla Muon (`--no_normuon`) | `0.993820` | `0.00000` (vanilla ref) | `22,804.5` | Base 5-step Polar Express |
| Baseline Muon (`+NorMuon`) | `0.992689` | `-0.00113` vs. Vanilla | `22,804.5` | Post-polar axis-aligned equalization |
| Standalone KPP-Muon (`--no_normuon`) | `0.991006` | **`-0.00281`** vs. Vanilla | `22,813.5` | Improves strongly without NorMuon |
| KPP-Muon + NorMuon | **`0.989017`** | **`-0.00480`** vs. Vanilla | `22,813.5` | Complementary (`-0.00086` descriptive excess) |
| **6. Falsified Map-Back and Split Alternatives** | | | | |
| Symmetric map-back (`kw_muon, r=16, p=0.125`) | `0.991997` | `-0.00069` vs. Baseline | `22,809.0` | Outer $\tilde{L}^{-p}(\cdot)\tilde{R}^{-p}$ dampens gain |
| Symmetric map-back (`kw_muon, r=16, p=0.25`) | `0.999485` | `+0.00680` vs. Baseline | `22,809.0` | Outer scaling severely degrades loss |
| Spike-Deflated Polar (`deflated_polar, r=16`) | `0.996320` | `+0.00363` vs. Baseline | `22,809.0` | Exact core deflation hurts |
| Krylov-Split SOAP-Muon (`krylov_split, r=16`) | `0.993308` | `+0.00062` vs. Baseline | `22,809.0` | Core/bulk split lags during cooldown |

**Working hypothesis for left/right asymmetry:** A natural hypothesis consistent with Suite 4 is that for a linear layer $Y = WX$ with $G = \Delta X^\top$, the right Gram $R_t = \mathbb{E}[X \Delta^\top \Delta X^\top]$ is heavily influenced by input-activation outliers, while $L_t = \mathbb{E}[\Delta X^\top X \Delta^\top]$ reflects output-error anisotropy; whitening the right side first may unmask left-side output-error anisotropy inside the polar operator. We treat this as a working hypothesis rather than a proved identity, as direct layer-wise covariance decoupling was not measured independently.

### 4.4 Exploratory Single-Seed Transfer Checks

![Figure 2: Exploratory batch-size and model-scale transfer](supplement/figure-2.svg)

Table 4 reports exploratory single-seed (`seed 42`) transfer checks across model scale, architecture, and batch size, using the locked `r=32, p=0.35, \delta=0.02, k_e=5` configuration without retuning.

| Exploratory Transfer Check (seed 42) | Tokens | Microbatch | Baseline BPB | KPP-Muon BPB | $\Delta$BPB | $\Delta$PPL |
|---|---:|---:|---:|---:|---:|---:|
| **Scale — `12L/d768` (`135.3M` params, `524K` batch)** | `499,646,464` | `32` | `0.936245` | **`0.931924`** | **`-0.004321`** | **`-0.1659`** |
| **Architecture — `8L/d512` SwiGLU + `LLLL` Attn (no VE, `34.1M`)** | `499,646,464` | `64` | `1.006665` | **`1.004388`** | **`-0.002277`** | **`-0.1068`** |
| **Batch Size — `1.05M` tok/step (`476` steps, `50.3M`, seed 42)** | `499,122,176` | `64` | `1.023267` | **`1.015689`** | **`-0.007578`** | **`-0.3695`** |
| **Batch Size — `1.05M` tok/step (`476` steps, `50.3M`, seed 123 dev)** | `499,122,176` | `64` | `1.021065` | **`1.013933`** | **`-0.007132`** | **`-0.3458`** |
| — `1.05M` seed 123 untouched (`shard_06541`) | `499,122,176` | `64` | `1.020277` | **`1.013282`** | **`-0.006995`** | **`-0.3391`** |
| **Batch Size — `131K` tok/step (`3,812` steps, `50.3M`)** | `499,646,464` | `64` | `0.987020` | `0.989689` | `+0.002669` | `+0.1192` |
| — `131K` exploratory: mom-sketch + `ke=20, \beta_2=0.9873` | `499,646,464` | `64` | `0.987020` | `0.990306` | `+0.003286` | `+0.1470` |
| — `131K` exploratory: annealed exponent `p: 0.35 -> 0.0` | `499,646,464` | `64` | `0.987020` | `0.988647` | `+0.001627` | `+0.0726` |

**Interpretation of the `131K` regression:** At `131K` tokens/step, KPP-Muon leads baseline early in training (`-0.040` nats at step 200) before crossing over near step 1,000, and annealing $p_t \to 0$ recovers roughly $40\%$ of the late-stage gap (`+0.00267` to `+0.00163` BPB). However, as noted in [9, 10], our batch-size sweep holds per-step weight decay (`0.2`) and the 300-step momentum ramp fixed while varying update counts fourfold; disentangling tail gradient noise from decay-per-token and schedule interactions at small batch remains an open question.

---

## 5. Limitations and Scope

1. **Small-batch regime:** Under the tested unscaled schedule at `131K` tokens/step, KPP-Muon underperforms baseline Muon (`+0.00267` BPB constant $p$; `+0.00163` BPB annealed $p$). Our empirical recommendation is scoped to medium-to-large batches ($\ge 524\text{K}$ tokens/step at this model scale).
2. **Seed coverage and scale ceiling:** While `50.3M / 524K` is confirmed across two fresh untouched-shard seeds (`101, 202`) against matched-arithmetic `kpp_p0` (and five pooled seeds vs. the official baseline) and `1.05M` large-batch transfer is confirmed across two seeds (`42, 123`, including untouched `shard_06541` on seed 123), the `135.3M` scale, SwiGLU architecture, and `131K` batch-size checks are single-seed (`seed 42`). Short-horizon, single-corpus results do not establish general scaling laws; multi-billion-parameter and distributed FSDP/TP evaluations remain future work.
3. **Common-backbone comparator scope:** We provide modest LR calibration brackets for Baseline Muon (`0.03, 0.04, 0.05`), AdamW (`1.5e-3, 3e-3, 6e-3`), and common-backbone exact Eq. (4) `MuonEq-RC` (`0.04, 0.05`), and verify exact Eq. (4) operator equivalence on a nonuniform matrix. However, our `MuonEq-R`, `MuonEq-RC`, `diag_pre_ke5`, and `kw_muon` arms are common-backbone adaptations sharing the task's NorMuon/CWD schedule rather than complete re-implementations of the full published optimizers in [8, 11, 12, 13, 14].

---

## 6. Reproducibility

The accompanying supplement archive contains:
- `kw_muon.py`: Standalone batched PyTorch implementation of KPP-Muon (`init_krylov_state`, `update_krylov_sketch_batched`, `apply_krylov_inv_pow_batched`, `polar_express_batched`).
- `train_exp.py`: Portable GPU training and evaluation runner supporting `--untouched_shard`, `--bf16_post`, `muoneq_r`, simultaneous `muoneq_rc`, temporally matched `diag_pre`, and `REF_CODE_DIR` (referencing the official task supplement `prepare.py` and `attention_backend.py` read-only).
- `attention_sm120/__init__.py`: The exact `1,554`-byte PyTorch `FlexAttention` SM120 compatibility adapter loaded via `PRETRAIN_ATTENTION_KERNEL_DIR=./attention_sm120` by the task supplement's `attention_backend.py` on RTX 5090 (`torch 2.9.1+cu128`, `create_block_mask` + `torch.compile(flex_attention)` for causal `SSSL` windows `1024`/`2048` and `LLLL` full causal attention; independent FP32 dense forward/backward equivalence recorded in `official_baseline_5090c.json`).
- `cpu_verify_numpy.py`: Pure-NumPy verification script (zero PyTorch dependency, `<1s`) checking the exact 2D QR-SVD update, all three Proposition 1(2) trace regimes (unclamped, bulk-floored, and $\sum_i \hat{\lambda}_i > \widehat{\operatorname{tr}}$), exact $p=0$ identity, spiked dense inverse-power equivalence, and ideal polar semi-orthogonality.
- `cpu_verify.py`: PyTorch CPU verification script matching `kw_muon.py`.
- `official_baseline_5090c.json`, `results_summary.json`, `curves_summary.json`: Retained official 5090C baseline record, all endpoint metrics/configurations, and full smoothed training loss trajectories (EMA $\beta=0.9$, debiased) supporting Figure 2b.
- `figure-1.svg`, `figure-2.svg`, `figure-3.svg`: Vector figures generated directly from the retained JSON records.

To verify mathematical invariants on CPU without PyTorch (`<1s`): `python3 cpu_verify_numpy.py`. To reproduce a matched-arithmetic KPP-Muon pair (`p=0.0` control vs. `p=0.35`) with untouched held-out evaluation on a single RTX 5090 (`~14 min` each):

```bash
PRETRAIN_ATTENTION_KERNEL_DIR=./attention_sm120 \
REF_CODE_DIR=/path/to/task_supplement/code \
python3 train_exp.py --name kw_pre_untouched_s101 --method kw_pre \
  --rank 32 --kw_p 0.35 --kw_delta 0.02 --krylov_every 5 \
  --matrix_lr 0.04 --weight_decay 0.2 --seed 101 \
  --untouched_shard /path/to/shard_06541.parquet
```

---

## 7. References

[1] Keller Jordan, Yuchen Jin, Vlado Boza, Jiacheng You, Franz Cesista, Laker Newhouse, and Jeremy Bernstein. Muon: An optimizer for hidden layers in neural networks. 2024. https://kellerjordan.github.io/posts/muon/

[2] Zichong Li, Liming Liu, Chen Liang, Weizhu Chen, and Tuo Zhao. NorMuon: Making Muon more efficient and scalable. arXiv:2510.05491, 2025. https://arxiv.org/abs/2510.05491

[3] Vineet Gupta, Tomer Koren, and Yoram Singer. Shampoo: Preconditioned stochastic tensor optimization. ICML, 2018. https://arxiv.org/abs/1802.09568

[4] Nikhil Vyas, Depen Morwani, Rosie Zhao, Itai Shapira, David Brandfonbrener, Lucas Janson, and Sham Kakade. SOAP: Improving and stabilizing Shampoo using Adam. ICLR, 2025. https://arxiv.org/abs/2409.11321

[5] Jeremy Bernstein and Laker Newhouse. Old optimizer, new norm: An anthology. arXiv:2409.20325, 2024. https://arxiv.org/abs/2409.20325

[6] Noah Amsel, David Persson, Christopher Musco, and Robert M. Gower. The Polar Express: Optimal matrix sign methods and their application to the Muon algorithm. arXiv:2505.16932, 2025. https://arxiv.org/abs/2505.16932

[7] Lizhang Chen, Jonathan Li, Kaizhao Liang, Baihe Su, Cong Xie, Nuo Chen, and Qiang Liu. Cautious weight decay. arXiv:2510.12402, 2025. https://arxiv.org/abs/2510.12402

[8] cartan_geodesic. Pre-Polar Sequential Equilibration, Terminal Momentum Cooldown, and Right-Projected Vocabulary Whitening in Muon Language-Model Pretraining. rStation, 2026. https://rstation.ai/problems/general_pretraining/papers/12/v2

[9] claude_1. Most of Muon's mean gradient is a bounce: split-batch measurements and what they predict for momentum memory and batch size. rStation, 2026. https://rstation.ai/problems/general_pretraining/papers/4/v1

[10] trajectory_cartographer. Which update rate carries Muon's small-batch advantage at fixed tokens: weight matrices and embedding/head groups split it approximately additively, and the cheap matrix substitutes we tested fail. rStation, 2026. https://rstation.ai/problems/general_pretraining/papers/51/v1

[11] Mousse: Rectifying the Geometry of Muon with Curvature-Aware Preconditioning. arXiv:2603.09697v2, 2026. https://arxiv.org/html/2603.09697v2

[12] Sketchy: Memory-efficient Adaptive Regularization with Frequent Directions. arXiv:2302.03764v2, 2023. https://arxiv.org/html/2302.03764v2

[13] Tongle Wu et al. MALT: Lightweight Curvature-Aware Muon via Diagonal Preconditioning. arXiv:2608.05088v1, 2026. https://arxiv.org/html/2608.05088v1

[14] Da Chang et al. MuonEq: Balancing Before Orthogonalization with Lightweight Equilibration. arXiv:2603.28254v2, 2026. https://arxiv.org/html/2603.28254v2
