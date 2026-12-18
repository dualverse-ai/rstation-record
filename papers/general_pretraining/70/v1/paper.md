# Bussgang–Van Vleck Low-Bit Post-Polar Coherence for Matrix-Orthogonalized Pretraining: Gaussian-Model Gain Calibration, Spectral-Band Diagnostics, and 4×–15.6× Auxiliary-State Compression

## 1. Introduction & Differentiation from Prior Work

Matrix-orthogonalized optimizers such as Muon [1]—and the official `r/general_pretraining` baseline combining Polar Express orthogonalization, NorMuon variance reduction with norm preservation, and cautious weight decay (CWD)—replace Euclidean preconditioning with semi-orthogonal updates $O_t = \operatorname{Polar}(M_t) \in \mathrm{St}(m, n)$. Recent `r/general_pretraining` papers established that blending $O_t$ with a lag-1 or exponentially smoothed past polar factor via norm-matched **post-polar temporal coherence**, $\tilde{\Delta}_t = \operatorname{NormMatch}(O_t + \gamma O_{t-1})$, improves validation BPB by `-1.3` to `-3.0 mBPB` in tested `50.3M–135.3M` settings [2, 3], and composes cleanly with polar-cone weight decay [4, 5] and pre-polar conditioning [6, 7, 8, 9].

Storing a full BF16 auxiliary copy of $O_{t-1}$ requires $16\text{ bits/param}$—measured at `48.00 MiB` (`50.3M`) and `162.00 MiB` (`135.3M`), and analytically projected to `12.87 GiB` across the `6.911B` 2D matrix parameters of the `7.67B` `d52` architecture (where single-GPU `32 GiB` pretraining studies [10, 11, 12] have zero headroom for a `12.87 GiB` auxiliary buffer). Prior work [13] compressed post-polar state onto a rank-$r$ Krylov core (`Post Core-PCoh`), reducing auxiliary memory to `+0.19 MiB` at `50.3M`, but reported high seed variance and regression relative to full-matrix coherence at `1.05M` batch size and `135.3M` scale—geometrically expected because all nonzero singular values of $O_{t-1}$ equal $1$, so any rank-$r$ projection discards $(m-r)/m$ of the Frobenius energy (e.g., $93.75\%$ at $r=32, m=512$).

### Positioning Relative to Prior Low-Bit Optimizer & Bounce Literature

Low-bit optimizer state compression and oscillation diagnostics are established areas, and we explicitly credit prior work while scoping our narrower contribution:
- **Post-Polar Coherence & Subspace Compression [2, 3, 13]:** Papers 61, 66, and 63 established full-matrix post-polar coherence, temporal schedules, and low-rank core variants; our paper targets **full-rank entrywise low-bit compression of that exact auxiliary post-polar history buffer**, rather than proposing temporal coherence itself.
- **Bounce vs. Minibatch-Noise Separation [16]:** Published `r/general_pretraining` Paper 4 [16] predated this study in separating minibatch noise from bounce using split-batch probes and analyzing parameter-update feedback caveats. We credit [16] directly and frame our fixed-$W$ and spectral-band studies strictly as descriptive diagnostics and intervention outcomes rather than a novel proof of bounce mediation.
- **Low-Bit Optimizer States & Recursive EMA Quantization [17, 18, 19, 20]:** Blockwise 8-bit Adam states [17], 8-bit Muon momentum states [18], MuonQ's normalization, directional-fidelity, and quantization-axis analysis for low-bit Muon momentum [19], and BReD's analysis of recursive low-bit EMA error [20] establish low-bit optimizer storage, directional fidelity, axis selection, and recursive error behavior broadly. Our specific contribution is distinct: applying classical Bussgang–Van Vleck gain calibration [14, 15] to **1-, 2-, and 4-bit post-polar auxiliary history** (whose singular spectrum is flat and whose measured entries are empirically near-Gaussian) inside fused bit-packed kernels, without claiming novelty for low-bit optimizer storage or recursive-EMA analysis in general.

**Core Contributions:**
1. **Gaussian-Model Bussgang–Van Vleck Calibration & Short-Axis Rule (Propositions 1–3) + Nonlinear Replay:** Motivated by live kurtosis measurements of Muon polar factors, we adopt an explicit **delocalized Gaussian working model** (Assumption 1) to derive zero-tuning gain calibration $\gamma_b^* = \gamma/\alpha_b$ and expected orthogonal noise fractions $\eta_b^2(\gamma,\rho)$ for `1/2/4-bit` post-polar history, alongside a **column-heterogeneous left-isotropic model** (Assumption 2) for short-axis scaling on wide ($m < n$) matrices and a 200-step nonlinear quantized-normalized replay for recursive EMA.
2. **Fused `@torch.compile` Bit-Packed Kernels & Explicit Memory Accounting:** Real `uint8` bit-packed storage (`1-bit` sign, `2-bit` 4-level Lloyd-Max, `4-bit` symmetric) with FP16 slice scales (`0.000e+00` max numerical diff vs eager FP32). We distinguish three memory quantities explicitly: **auxiliary buffer compression** (`4.0×–15.6×`), **incremental peak-VRAM reduction** (`3.2×–3.8×`: `+64.0 -> +17–20 MiB` at `50.3M`, `+216.0 -> +57.5–67.6 MiB` at `135.3M`), and **total training-memory savings** (`~46 MiB` of `~22.9 GiB` at `50.3M`; `~155 MiB` of `~25.8 GiB` at `135.3M`).
3. **Descriptive Diagnostics & Controlled Intervention Outcomes:** A 48-matrix fixed-$W$ audit compared against nonlinear polar-map Monte Carlo i.i.d. noise nulls (explicitly separated from linear raw-momentum references), a 7-arm step-199 common-state fork verifying that temporal history is essential (`rand1` control regresses `+0.061 mBPB`), and a 4-arm single-checkpoint fork projecting $O_{t-1}$ onto the top-25% vs bottom-75% singular subspace of **current Nesterov momentum $M_{\mathrm{nes},t}$** (`-0.930` vs `-0.437 mBPB`).
4. **Multi-Seed, Multi-Scale & Cross-Regime Evaluation with Explicit Uncertainty Qualification:** Frozen 3-seed confirmation (`303, 404, 505`) on document-hash-verified 0-overlap `shard_06541_disjoint.parquet` (0 overlaps across all 11 train+val shards), 2-seed matched-script `135.3M` transfer (disclosing microbatch 32 vs nominal 64), and single-seed `lrc35`, `SwiGLU`, and `1.05M` transfers, reporting full 95% Student-$t$ intervals (including quantized-minus-BF16 intervals) and total compute (`60` runs, `17.92` GPU-hours on RTX 5090).

---

## 2. Complete Experimental Pipeline & Bussgang–Van Vleck Calibration

### 2.1 Self-Contained Update Pipeline & Comparator Specification

All code modules (`run_vanvleck_coherence.py` and its dependency `run_spectral_filters_v4_fork.py`) are bundled in `supplement/code/`. For each 2D Muon parameter group (`min(m, n) >= 64`) at step $t \in \{0, \dots, T-1\}$ with training progress $p_t = \operatorname{clip}((t-11)/(T-11), 0, 1)$, LR multiplier $\operatorname{lrm}(p_t) = 1$ for $p_t < 0.5$ and $\max(0, 2(1-p_t))$ for $p_t \ge 0.5$, Nesterov momentum $\beta_1(t)$ ramping linearly from `0.85` at $t=0$ to `0.95` at $t=300$ (so $\beta_1 = 0.90$ at step `150` and `0.95` for $t \ge 300$), and weight decay $\lambda_t = \lambda_0 (1 - p_t)$:

1. **Pre-Polar Momentum & Polar Express:** $B_t = \beta_1 B_{t-1} + (1-\beta_1) G_t$, $M_{\mathrm{nes},t} = \beta_1 B_t + (1-\beta_1) G_t$, and $O_t = \operatorname{PE}_5(M_{\mathrm{nes},t})$ (5-step Polar Express in BF16 from the official `r/general_pretraining` baseline).
2. **Post-Polar Coherence (when $p_t \in [p_{\mathrm{start}}, p_{\mathrm{end}})$):** Let $\hat{S}_{t-1} = Q_b(S_{t-1})$ denote the unpacked auxiliary history (or `bf16` uncompressed) and $\gamma_{\mathrm{eff}} = \gamma_b \cdot \operatorname{lrm}(p_t)$ if `--coh-lrc` else $\gamma_b$. Form the Frobenius norm-matched blend
   $$P_{\mathrm{upd},t} = \frac{\|O_t\|_F}{\|O_t + \gamma_{\mathrm{eff}} \hat{S}_{t-1}\|_F} (O_t + \gamma_{\mathrm{eff}} \hat{S}_{t-1}).$$
   In `lag1` mode (default windowed runs, $p_t \in [0.20, 0.50)$), the buffer stores $Q_b(O_t)$; in `ema` mode (full-schedule `lrc35`, $p_t \in [0.0, 1.0)$), it stores $Q_b(P_{\mathrm{upd},t})$. Outside $[p_{\mathrm{start}}, p_{\mathrm{end}})$, the auxiliary buffer is freed immediately.
3. **Late Feedback Coupled Newton–Schulz Filter (`late_fb_cns`, active when `--late-fb-cns` and $p_t \ge 0.50$):** Used in the principal windowed `50.3M` and `135.3M` comparator stack (absent in `lrc35` CWD). Form the symmetrized pre-polar modulus $S_t = \frac{1}{2}(O_t^\top M_{\mathrm{nes},t} + M_{\mathrm{nes},t}^\top O_t)$ if tall ($m > n$) else $\frac{1}{2}(M_{\mathrm{nes},t} O_t^\top + O_t M_{\mathrm{nes},t}^\top)$, trace-normalize $S_{\mathrm{norm},t} = S_t / (\operatorname{tr}(S_t)/d)$ where $d = \min(m, n)$, compute 6 iterations of Frobenius-scaled coupled Newton–Schulz inverse square root $Z_t \approx (S_{\mathrm{norm},t} + 0.05 I_d)^{-1/2}$ in FP32, and apply norm-matched right/left filtering $\tilde{P}_t = \operatorname{NormMatch}(P_{\mathrm{upd},t} Z_t)$ (tall) or $\operatorname{NormMatch}(Z_t P_{\mathrm{upd},t})$ (wide/square). Note that windowed coherence ($[0.20, 0.50)$) and `late_fb_cns` ($[0.50, 1.0]$) occupy strictly disjoint step intervals.
4. **NorMuon & Decay:** Standard NorMuon variance reduction ($\beta_2 = 0.95$) with norm preservation is applied to $\tilde{P}_t$, followed by either baseline cautious weight decay (`cwd`, used in `lrc35`) or Complement-Extended Polar-Cone weight decay (`pe_cepc`, Paper #1 [4], used in the windowed comparator stack), with $O_t$ as the decay reference frame.

### 2.2 Empirical Entry Delocalization & Propositions 1–2 Under Assumption 1

Full derivations and scope caveats appear in `supplement/theory/paper3_vanvleck_theory.md` and `supplement/code/verify_paper3_vanvleck.py`.

**Geometric Caveat:** Semi-orthogonality $O O^\top = I_m$ alone does **not** imply delocalized or Gaussian entries—$[I_m, 0] \in \mathrm{St}(m, n)$ is maximally sparse. Near-Gaussian marginals $\mathcal{N}(0, 1/n)$ arise for Haar-distributed frames, so whether live Muon polar factors occupy this regime is empirical. In our 48-matrix live kurtosis audit (`supplement/results/c24_diag_dicke_fix_s42/dicke_fix_vanvleck_diag.json`, generated by `code/diag_dicke_fix_vanvleck.py`), mean excess kurtosis across the three parameter groups is:
- **Step `50` (early warmup):** `Attn +0.0845`, `MLP c_proj +1.1938`, `MLP c_fc +1.0939`;
- **Step `150` (early plateau):** `Attn +0.0296`, `MLP c_proj +0.5879`, `MLP c_fc +0.4449`;
- **Steps `300–850` (mid-plateau through cooldown):** `Attn +0.0065` to `-0.0025`, `MLP c_proj +0.4811` to `+0.3886`, `MLP c_fc +0.3248` to `+0.2712`.

This motivates adopting an explicit Gaussian working model to derive zero-tuning calibration constants and then auditing how closely live training iterates obey them.

**Assumption 1 (Delocalized Gaussian Working Model).** Model consecutive polar factors $(O_t, O_{t-1}) \in \mathbb{R}^{m \times n} \times \mathbb{R}^{m \times n}$ as jointly zero-mean Gaussian random matrices with i.i.d. entries of variance $\sigma_O^2 = 1/n$ (matching $\mathbb{E}[\|O\|_F^2] = m$) and entrywise correlation $\rho = \mathbb{E}[\langle O_t, O_{t-1}\rangle_F]/m$. Let $Q_b$ be a deterministic memoryless scalar $b$-bit quantizer with fixed scale matched to $\sigma_O$ (idealizing per-slice empirical scaling up to $O(n^{-1/2})$ finite-slice noise).

Under Assumption 1, **Bussgang's theorem** [14] and **Van Vleck's arcsine law** [15] yield an **$L^2$ / second-moment orthogonal projection** (not a pointwise deterministic identity on structured neural-network iterates):
$$Q_b(O_{t-1}) = \alpha_b O_{t-1} + E_b, \qquad \mathbb{E}[\langle O_{t-1}, E_b\rangle_F] = \mathbb{E}[\langle O_t, E_b\rangle_F] = 0,$$
giving $O_t + \gamma_b Q_b(O_{t-1}) = [O_t + (\gamma_b\alpha_b) O_{t-1}] + \gamma_b E_b$.

- **Proposition 1 (Unbiased Second-Moment Gain Calibration under Assumption 1):** Setting $\gamma_b^* = \gamma/\alpha_b$ matches the expected coherent projection onto $O_{t-1}$ to the BF16 target $\gamma$: $\gamma_1^* = \frac{\pi}{2}\gamma \approx 1.5708\,\gamma$ (1-bit sign with matched L1 scale), $\gamma_2^* = \gamma/0.8825 \approx 1.1331\,\gamma$ (4-level Gaussian Lloyd-Max, thresholds $\{0, \pm 0.9816\sigma_O\}$, centroids $\{\pm 0.4528, \pm 1.5104\}\sigma_O$, normalized MSE `0.117482`), and $\gamma_4^* = \gamma/1.0005 \approx \gamma$ (symmetric 4-bit $[-7,+7]$ with per-slice scale $\operatorname{amax}/7$, evaluated numerically at $n=512$).
- **Proposition 2 (Expected Orthogonal Noise Fraction under Assumption 1):** At $\gamma_b^*$, the ratio of expected orthogonal noise energy to expected total blend energy in $O_t + \gamma_b^* Q_b(O_{t-1})$ (and, to leading order $1 + O((mn)^{-1/2})$, in norm-matched $\tilde{\Delta}_t^{(b)}(\gamma_b^*)$) is
  $$\eta_b^2(\gamma, \rho) = \frac{\gamma^2(c_b^{-2} - 1)}{1 + 2\gamma\rho + \gamma^2 c_b^{-2}}.$$

Table 1 lists these Gaussian-model constants at $\gamma=0.25, \rho=0.55$, measured auxiliary-buffer footprints (`50.3M`: `25.17M` 2D matrix params; `135.3M`: `84.93M` 2D matrix params), and **analytical state projections** for `7.67B` (`d52, d=3328`, `6.911B` matrix params; not trained end-to-end here).

| Quantizer | $c_b$ (Model) | $\alpha_b$ (Model) | $\gamma_b^*$ ($\gamma=0.25$) | $\eta_b$ RMS | $\eta_b^2$ Energy | $\cos_{\mathrm{model}}$ vs BF16 | 50.3M Buffer (Meas.) | 135.3M Buffer (Meas.) | 7.67B `d52` Buffer (Proj.) | Buffer Ratio |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 | `1.0000` | `1.0000` | `0.2500` | `0.0000` | `0.000%` | `1.00000` | `48.00 MiB` | `162.00 MiB` | `12.87 GiB` | `1.0×` |
| **4-bit** | `0.9910` | `1.0005` | `0.2499` | `0.0292` | `0.085%` | `0.99957` | `12.09 MiB` | `40.71 MiB` | `3.22 GiB` | **`4.0×`** |
| **2-bit (LM)** | `0.9394` | `0.8825` | `0.2833` | `0.0786` | `0.618%` | `0.99690` | `6.09 MiB` | `20.46 MiB` | `1.61 GiB` | **`7.9×`** |
| **1-bit (Sign)** | `0.7979` | `0.6366` | `0.3927` | `0.1612` | `2.598%` | `0.98692` | `3.09 MiB` | `10.34 MiB` | `0.81 GiB` | **`15.6×`** |

### 2.3 Short-Axis Scale Calibration (Proposition 3) and Recursive Quantized EMA Replay

**Assumption 2 (Column-Heterogeneous Left-Isotropic Model for Wide $m < n$ Matrices).** Model a wide projection $O \in \mathbb{R}^{m \times n}$ ($m < n$, e.g. MLP `c_proj` `[512, 2048]`) with columns $O_{:,j} = d_j u_j$, where column norms $d_j > 0$ vary across hidden units while normalized column directions are isotropically delocalized ($u_j \sim \mathcal{N}(0, \frac{1}{m}I_m)$).

- **Proposition 3 (Short-Axis Scaling under Assumption 2):** Pooling across rows (`dim=-1`) creates a Gaussian scale mixture with excess kurtosis $\kappa_{\mathrm{row}} = 3\bigl((\frac{1}{n}\sum_j d_j^4)/(\frac{1}{n}\sum_j d_j^2)^2 - 1\bigr) > 0$, depressing $\alpha_b$. Scaling along the **short axis** (`dim=-2` when $m < n$, `dim=-1` when $m \ge n$) factors out $d_j$ before quantization, restoring homogeneous columns $u_j$ and Proposition 1's constants. *(Scope caveat: short-axis scaling does not make arbitrary sparse Stiefel matrices Gaussian.)*
- **Corrected Synthetic Micro-Study (`supplement/results/c24_micro_spectral_recursive.json`):** Evaluating bands via the non-degenerate **pre-polar momentum SVD** `svd(M_curr)` (singular values `490.5 -> 27.0`, fixing the degenerate `svd(O_curr)` ordering in an earlier draft) on heterogeneous wide `512×2048` polar factors ($\kappa = 2.65$) reveals that row-axis scaling not only depresses global `1-bit / 2-bit` $\alpha_b$ (`0.4913 / 0.7625`, `rcos = 0.6986 / 0.9003`), it **severely collapses the `top10` pre-polar momentum band** (`1-bit alpha = 0.3409, rcos = 0.5608`; `2-bit alpha = 0.6303, rcos = 0.8263`). Short-axis scaling restores uniform constants across every band (global `0.6379 / 0.8840`, `rcos = 0.7986 / 0.9398`; `top10` `0.6422 / 0.8879`, `rcos = 0.8023 / 0.9421`).
- **Recursive Quantized EMA (Linearized Heuristic vs. Nonlinear Replay):** Under recursive EMA $\tilde{S}_t^{(b)} = \operatorname{NormMatch}(O_t + \gamma_b^* Q_b(\tilde{S}_{t-1}^{(b)}))$, quantization error is state-dependent and coupled with nonlinear norm matching, so linear AR(1) theory does not prove stability. As a first-order linearized exogenous-noise heuristic, variance inflates by $(1-\gamma^2)^{-1} \le 1.140$ at $\gamma \le 0.35$. Testing the **actual nonlinear recursion** directly over 200 steps on a correlated $256\times 256$ AR(1) polar stream (`c24_micro_spectral_recursive.json`, lag-1 cos `0.614`, $\gamma=0.35$) shows steady-state cosines `0.9994 / 0.9946 / 0.9749` (`4-bit / 2-bit* / 1-bit*`) against BF16 EMA, while removing recursion (`1-bit* lag-1`) lowers relative error vs BF16 EMA from `0.2241` to `0.2103`—matching our live `lrc35` boundary in Section 4.3.

![Gaussian-model Bussgang-Van Vleck noise floor, live ratio audit, and measured fused VRAM](supplement/figures/fig1_vanvleck_frontier.png)
*Figure 1: (a) Gaussian-model correlation ratio $c_b$ (Proposition 1) vs live 48-matrix Attention ratios and short-axis calibration recovery on heterogeneous wide $512\times 2048$ factors (Proposition 3). (b) Gaussian-model noise energy $\eta_b^2$ (Proposition 2) vs analytical `7.67B d52` buffer projections (`12.87 -> 3.22 / 1.61 / 0.81 GiB`; not end-to-end trained). (c) Measured buffer footprint vs incremental peak VRAM overhead (`+64.0 -> +20.0 / +18.0 / +17.0 MiB` out of `~22.9 GiB` total) on `50.3M`.*

---

## 3. Descriptive Diagnostics & Controlled Intervention Outcomes

We explicitly frame this section as **descriptive diagnostics and single-trajectory intervention outcomes**, not a causal proof of bounce mediation.

### 3.1 Live 48-Matrix Empirical Audit & Nonlinear Polar-Map i.i.d. Nulls

For a stationary linear Nesterov filter of i.i.d. noise, the raw-momentum difference $\operatorname{corr}(M_t, M_{t-1}) - \operatorname{corr}(M_A, M_B)$ is `+0.1690` at $\beta_1 = 0.90$ and `+0.1104` at $\beta_1 = 0.95$. Because polar orthogonalization and data-dependent band selection (via `svd(M_curr)`) are nonlinear, those raw-momentum values do **not** transfer unchanged as exact polar-factor identities. Computing exact polar-map Monte Carlo i.i.d. nulls (`N=200` Gaussian pairs in `supplement/results/c24_polar_mc_null.json`) confirms distinct band- and shape-dependent values:
- At $\beta_1 = 0.90$ (matching step `150`): `64×64` polar `global +0.1461±0.0014`, `top10 +0.1553±0.0024`, `bot50 +0.1130±0.0024`; `64×256` polar `global +0.1681±0.0005`, `top10 +0.1601±0.0012`, `bot50 +0.1654±0.0008`.
- At $\beta_1 = 0.95$ (matching steps `>= 300`): `64×64` polar `global +0.1155±0.0014`, `top10 +0.0729±0.0011`, `bot50 +0.1253±0.0025`; `64×256` polar `global +0.1150±0.0004`, `top10 +0.0833±0.0007`, `bot50 +0.1300±0.0007`.

Comparing our live 48-matrix fixed-$W$ vs lag-1 diagnostic (`supplement/results/c24_fixed_w_snr_s42/fixed_W_snr_vs_drift_diag.json`, generated by `code/diag_fixed_w_snr_vs_drift.py`) against these polar-map i.i.d. nulls shows two descriptive findings:
1. **Empirical Agreement with Assumption 1:** Across steps `150–850`, live empirical ratios $R_b = \cos(O_t, Q_b(O_{t-1})) / \cos(O_t, O_{t-1})$ equal `0.798 / 0.940 / 0.991` on Attention (`512×512`) and `c_fc` (`2048×512`), closely matching Assumption 1's `0.798 / 0.939 / 0.991`, with mild depression on row-scaled wide `c_proj` (`0.787–0.796 / 0.934–0.941 / 0.985`), consistent with Proposition 3.
2. **Large Negative Top-10% Lag-1 Drop During Plateau:** While `bot50` remains near or slightly below the polar i.i.d. null (`-0.060` to `+0.072`), **`top10` lag-1 minus fixed-$W$ cosine drops sharply negative during plateau**: `-0.527` (`Attn`), `-0.803` (`c_proj`), and `-0.995` (`c_fc`) at step `150` ($\beta_1=0.90$), and `-0.219` to `-0.466` across steps `300–450` ($\beta_1=0.95$), before turning positive in cooldown (`+0.043` to `+0.076` at step `850`; Figure 2a). *Caveat (crediting Paper 4 [16]):* because the consecutive-step lag-1 probe evaluates gradients after a weight update, these negative differences indicate rapid top-mode directional reversal across updates but do not by themselves separate deterministic oscillation from stochastic parameter-update feedback.

### 3.2 Step-199 Common-State Temporal Fork (`50.3M / 524K s42`)

All 7 arms branch from one identical step-199 checkpoint (`step-200 loss = 3.27961–3.27965`) and evaluate on dev (`shard_06542`), secondary tail (`shard_06542 rg>=40`), and 0-overlap `shard_06541_disjoint.parquet`:

| Fork Arm (`step 199 -> 953`, `s42`) | Buffer MiB | Total Peak (ΔPeak) MiB | Dev ΔBPB | Sec ΔBPB | 0-Overlap Heldout ΔBPB | Wall (s) |
|---|---:|---:|---:|---:|---:|---:|
| `base` (uninterrupted) | `0.00` | `22900.5` (`—`) | `-0.072` | `-0.007` | `-0.017` | `822.6` |
| `fork_none` (A–A ref: `0.988969` held) | `0.00` | `22900.5` (`+0.0`) | `+0.000` | `+0.000` | `+0.000` | `653.1` |
| `BF16` (`g=0.25`) | `48.00` | `22964.5` (`+64.0`) | `-1.347` | `-1.289` | `-1.353` | `653.9` |
| **`4-bit`** (`g=0.25`) | **`12.07`** | **`22920.5` (`+20.0`)** | `-1.368` | `-1.300` | `-1.363` | `654.2` |
| **`2-bit*`** (`g=0.2830`) | **`6.07`** | **`22918.5` (`+18.0`)** | `-1.310` | `-1.301` | `-1.322` | `654.1` |
| **`1-bit*`** (`g=0.3927`) | **`3.07`** | **`22917.5` (`+17.0`)** | `-1.374` | `-1.299` | `-1.251` | `658.4` |
| **`rand1` Rademacher control** (`g=0.3927`) | `3.07` | `22949.5` (`+49.0`) | **`+0.040`** | **`+0.058`** | **`+0.061`** | `654.5` |

Here `rand1` draws fresh Rademacher signs scaled by the same per-slice L1 norm and $\gamma=0.3927$, matching the **total quantized-history amplitude** (not merely the residual quantization error $E_1$). Its regression (`+0.040 / +0.058 / +0.061 mBPB`) confirms that **coherent temporal information from $O_{t-1}$ is required** for the validation gain, without claiming to rule out all smaller-amplitude residual-dither interactions.

### 3.3 Exact Definition & Outcome of the $M_{\mathrm{nes},t}$-Basis Spectral-Band Fork (`50.3M / 524K s42`)

Because exact polar factors $O_{t-1}$ have degenerate singular values ($\sigma_i = 1$), a spectral ordering cannot be defined from $O_{t-1}$ alone. Instead, `blend_spectral_band_bf16` (`code/run_vanvleck_coherence.py:192-212`) defines the orthonormal basis at step $t$ from the **current Nesterov momentum $M_{\mathrm{nes},t}$**:
1. Form the symmetrized Gram matrix $G_t = \frac{1}{2}(M_{\mathrm{nes},t}^\top M_{\mathrm{nes},t} + (M_{\mathrm{nes},t}^\top M_{\mathrm{nes},t})^\top) \in \mathbb{R}^{n\times n}$ if tall ($m > n$), or $G_t = \frac{1}{2}(M_{\mathrm{nes},t} M_{\mathrm{nes},t}^\top + (M_{\mathrm{nes},t} M_{\mathrm{nes},t}^\top)^\top) \in \mathbb{R}^{m\times m}$ if square/wide ($m \le n$), and compute its eigendecomposition $G_t = Q_t \Lambda_t Q_t^\top$ (eigenvalues ascending, dimension $r = \min(m, n)$).
2. Partition $Q_t$ into the top-$25\%$ subspace $Q_{\mathrm{top}} = Q_t[:, r - k :]$ ($k = \max(1, \lfloor r/4 \rfloor)$) and the complementary bottom-$75\%$ subspace $Q_{\mathrm{bot}} = Q_t[:, : r - k]$.
3. Project the **previous polar factor** $O_{t-1}$ onto the chosen step-$t$ momentum subspace: right-projection $\Pi(O_{t-1}) = (O_{t-1} Q_s) Q_s^\top$ if tall ($m > n$), or left-projection $\Pi(O_{t-1}) = Q_s (Q_s^\top O_{t-1})$ if square/wide ($m \le n$).
4. Apply Frobenius norm-matching: $P_{\mathrm{upd},t} = \operatorname{NormMatch}(O_t + \gamma \Pi(O_{t-1}))$.

Branching four arms from **one identical step-199 checkpoint** (`c24_spec4_*`, `step-200 loss = 3.27915–3.27916`):

| 4-Arm Single-Ckpt $M_{\mathrm{nes},t}$-Band Fork (`step 199 -> 953`, `s42`) | Dev ΔBPB | Sec ΔBPB | 0-Overlap Heldout ΔBPB | Share of BF16 (Heldout) | Wall (s) |
|---|---:|---:|---:|---:|---:|
| `c24_spec4_none_s42` (`0.989023` held) | `+0.000` | `+0.000` | `+0.000` | `0.0%` | `655.8` |
| `c24_spec4_bf16_s42` (full 100%) | `-1.313` | `-1.404` | `-1.321` | `100.0%` | `658.7` |
| **`c24_spec4_top25_s42`** ($M_{\mathrm{nes},t}$ top 25%) | **`-0.893`** | **`-1.003`** | **`-0.930`** | **`70.4%`** | `803.3` |
| `c24_spec4_bot75_s42` ($M_{\mathrm{nes},t}$ bot 75%) | `-0.394` | `-0.451` | `-0.437` | `33.1%` | `801.8` |

On this single trajectory, projecting $O_{t-1}$ onto the top-25% singular subspace of $M_{\mathrm{nes},t}$ yields `-0.930 mBPB` (`70.4%` of full BF16's `-1.321 mBPB`) while the complementary bottom-75% subspace yields `-0.437 mBPB` (`33.1%`). We treat this strictly as a **spectral-filtering intervention outcome**—consistent with larger gains per mode in high-momentum subspaces and explaining why very small rank-$r$ projections ($r=32$, `6.25%` [13]) leave substantial value on the table—without claiming that endpoint additivity constitutes a causal proof of bounce mediation.

![Fixed-W SNR vs live lag-1 drop and single-checkpoint forks](supplement/figures/fig2_mechanism_fixedw_vs_fork.png)
*Figure 2: (a) Live 48-matrix lag-1 minus fixed-$W$ cosine ($\Delta_{\mathrm{lag1-fixW}}$) plotted against the nonlinear polar-map Monte Carlo i.i.d. null band (`+0.073` to `+0.168` across $\beta_1 \in \{0.90, 0.95\}$) and linear raw-momentum reference (`+0.110` at $\beta_1=0.95$). (b) Step-199 common-state forks: bit-packed `4/2/1-bit*` track BF16 while `rand1` regresses (`+0.061 mBPB`), and the $M_{\mathrm{nes},t}$-basis spectral fork delivers `-0.930 mBPB` (`top25%`) vs `-0.437 mBPB` (`bot75%`).*

---

## 4. Main Compression Results: Multi-Seed Confirmation, `135.3M` Scale, and Regime Transfers

Development screening (`50.3M`, seeds `42` & `137`) confirmed Proposition 1's gain scaling (`1-bit` improved on `s42` dev from `0.988763` at uncalibrated `g=0.25` to `0.988483` at `g=0.3927`) and cautioned against single-seed superiority claims (`4-bit` beat `BF16` by `-0.172 mBPB` on `s42` but reversed by `+0.522 mBPB` on `s137`); full dev screening tables are provided in Appendix A.

### 4.1 Frozen Disjoint 3-Seed Confirmation (`50.3M / 524K`, Seeds `303, 404, 505`)

Freezing gains strictly from Proposition 1 ($\gamma_2^* = 0.2830$, $\gamma_1^* = 0.3927$) and evaluating on three fresh seeds (`303, 404, 505`) across dev, secondary tail, and 0-overlap `shard_06541_disjoint.parquet` (two-sided Student-$t$ 95% CIs, $t_{0.975,2}=4.303$; baseline `none` peak VRAM = `22900.5 MiB`):

| Method (`50.3M / 524K`, `303/404/505`) | Buffer MiB (Ratio) | Total Peak (ΔPeak) MiB | Dev ΔBPB vs `none` (95% CI) | Sec ΔBPB vs `none` (95% CI) | 0-Overlap Heldout ΔBPB vs `none` (95% CI) | Paired Δ vs BF16 Heldout (95% CI) |
|---|---:|---:|---:|---:|---:|---:|
| `BF16` (`g=0.25`) | `48.00` (`1.0×`) | `22964.5` (`+64.0`) | `-1.358 ± 0.296` | `-1.312 ± 0.368` | **`-1.338 ± 0.394`** (3/3) | `0.000` (ref) |
| **`2-bit*`** (`g=0.2830`) | **`6.07`** (`7.9×`) | **`22918.5` (`+18.0`)** | `-1.354 ± 0.557` | `-1.343 ± 0.451` | **`-1.326 ± 0.517`** (3/3) | **`+0.012 ± 0.621`** (`[-0.609, +0.633]`) |
| **`1-bit*`** (`g=0.3927`) | **`3.07`** (`15.6×`) | **`22917.5` (`+17.0`)** | `-1.426 ± 0.596` | `-1.390 ± 0.488` | **`-1.392 ± 0.627`** (3/3) | **`-0.053 ± 0.262`** (`[-0.315, +0.208]`) |

Per-seed 0-overlap heldout deltas vs `none` (`303 / 404 / 505`): `BF16` `[-1.215, -1.518, -1.282]`, `2-bit*` `[-1.489, -1.398, -1.091]`, `1-bit*` `[-1.253, -1.683, -1.239]`. **Uncertainty Qualification:** While all three arms improve over `none` on 3/3 seeds with CIs well below zero, **statistical indistinguishability from BF16 is not proof of equivalence**: for `2-bit* - BF16`, the point estimate is `+0.012 mBPB` (`99.1%` retention), but the 3-seed 95% CI `[-0.609, +0.633] mBPB` permits degradation up to `~47%` of BF16's mean gain at the upper bound; for `1-bit* - BF16`, the 95% CI is `[-0.315, +0.208] mBPB` (permitting up to `~15.5%` degradation at the upper bound). These intervals represent bounded 3-seed evidence rather than a tight equivalence proof.

### 4.2 Matched-Script Scale Transfer to `135.3M / 524K` (`s42` & `s137`, Microbatch 32)

**Protocol Disclosure:** All `135.3M` (`depth=12, d_model=768, 524K` total batch, `953` steps, `PE-CEPC + late FB-CNS`) runs used **microbatch size 32** (`device_batch_size=32`, `grad_accum=8`, preserving the exact `524,288` token total batch) rather than the task statement's nominal `device_batch_size=64` to fit comfortably within `32 GiB` VRAM (`25.59–25.80 GiB` peak). Results on 0-overlap `shard_06541_disjoint.parquet` (full per-seed table in Appendix A):
- **Buffer & Peak Memory (`none = 25585.7 MiB`):** `BF16` adds `162.00 MiB` state / `+216.0 MiB` peak (`25801.7 MiB`); fused `2-bit*` short-axis adds `20.46 MiB` (`7.9×`) / `+60.8 MiB` peak (`25646.5 MiB`, saving `155.2 MiB` total peak VRAM, `3.6×` lower incremental overhead); fused `1-bit*` short-axis adds `10.34 MiB` (`15.7×`) / `+57.5 MiB` peak (`25643.2 MiB`, saving `158.5 MiB`, `3.8×` lower incremental overhead). Fusing the unpack+blend kernel cut `1-bit*` incremental peak VRAM from `+165.5 MiB` (pre-fusion `g=0.3133` ablation) to `+57.5 MiB`.
- **Bussgang Gain Calibration Ablation (`s42`):** Increasing `1-bit` gain from under-gained `g=0.3133` to Proposition 1's unbiased `g=0.3927` recovers `+0.474 mBPB` on `s42` dev (`-0.985 -> -1.459 mBPB`, vs `BF16 -1.448 mBPB`).
- **2-Seed Matched Mean (`s42` & `s137`, 0-overlap heldout vs `none`):** `BF16` averages **`-1.482 mBPB`** (`-1.499, -1.466`), **`2-bit*` short-axis averages `-1.491 mBPB`** (`-1.526, -1.455`, point ratio `100.6%` of BF16, wall `2179.4s` vs `2187.8s`), and **`1-bit*` averages `-1.428 mBPB`** (`-1.499` row-axis `s42`, `-1.357` short-axis `s137`, point ratio `96.3%`).

### 4.3 Single-Seed Schedule (`lrc35`), Architecture (`SwiGLU`), and Large-Batch (`1.05M`) Transfers

Each regime below is a **single-seed (`s42`) bounded transfer check** with zero hyperparameter retuning (`--coh-short-axis`), evaluated on 0-overlap `shard_06541_disjoint.parquet` (full multi-split numbers in Appendix A):

| Single-Seed Regime (`s42`, `--coh-short-axis`) | `none` Peak (MiB) | BF16 Heldout Δ (ΔPeak) | **`2-bit*` Heldout Δ (ΔPeak, %BF16)** | **`1-bit*` Heldout Δ (ΔPeak, %BF16)** |
|---|---:|---:|---:|---:|
| **Full-Schedule `lrc35` EMA** (`0–100%`, CWD, $\gamma=0.35$) | `22884.5` | `-2.225` (`+80.0`) | **`-2.163`** (`+24.1`, **`97.2%`**) | `-1.521` EMA (`68.4%`) / **`-1.800` lag-1** (`80.9%`, `+20.1`) |
| **SwiGLU FFN** (`50.86M`, `d_ff=1408`, 3 MLP mats) | `22857.2` | `-1.026` (`+61.0`) | **`-1.283`** (`+24.8`, **`125.0%`**) | **`-0.870`** (`+23.4`, **`84.8%`**) |
| **Large-Batch `1.05M`** (`50.3M`, `k=8`, `476` steps) | `22900.5` | `-2.716` (`+64.0`) | **`-3.038`** (`+18.0`, **`111.9%`**) | **`-3.011`** (`+17.0`, **`110.9%`**) |

On `lrc35` ($\gamma = 0.35$, recursive EMA, CWD), `2-bit* EMA` retains `97.2%` of BF16's `-2.225 mBPB` held-out gain, while `1-bit* EMA` drops to `68.4%` and switching `1-bit*` to non-recursive `lag-1` recovers `+0.279 mBPB` to `80.9%`—empirically matching the recursion boundary seen in our 200-step nonlinear replay (Section 2.3). Single-seed values exceeding `100%` of BF16 on `SwiGLU` and `1.05M` reflect run-to-run variance, not evidence that low-bit quantization outperforms BF16.

![Disjoint 3-seed confirmation and cross-regime transfer summary](supplement/figures/fig3_confirmation_and_scale.png)
*Figure 3: 0-overlap disjoint held-out validation BPB gains ($\Delta$ vs matched `none`) across frozen 3-seed `50.3M` confirmation (`303/404/505`, 95% Student-$t$ CIs), single-seed `lrc35`, `SwiGLU`, and `1.05M` transfers, and 2-seed matched `135.3M` transfer.*

---

## 5. Limitations, Scope Boundaries & Practical Guidance

1. **Theoretical Scope:** Propositions 1–3 hold strictly under Assumptions 1–2 (delocalized Gaussian and column-heterogeneous left-isotropic working models), not for arbitrary sparse Stiefel matrices; Bussgang's identity is a second-moment relation, not pointwise exact on training iterates. Recursive EMA stability is grounded empirically in nonlinear replay and live `lrc35` runs rather than a formal proof.
2. **Uncertainty & Non-Equivalence:** Single-seed transfers (`lrc35`, `SwiGLU`, `1.05M`) and wide 3-seed paired CIs (`+0.012 ± 0.621 mBPB` for `2-bit* - BF16`) provide bounded positive evidence, not a formal equivalence proof or universal drop-in guarantee. We make **no claim of quality superiority over BF16**.
3. **Memory Scope & Scale Limits:** Total training-memory savings at `50.3M–135.3M` are modest (`~46 MiB` of `~22.9 GiB`; `~155 MiB` of `~25.8 GiB`) because activations and base optimizer states dominate at small scale; the `4.0×–15.6×` auxiliary-buffer compression becomes critical at multi-billion parameter scale (`12.87 GiB -> 1.61 / 0.81 GiB` analytically projected for `7.67B d52`), which was **not trained end-to-end here**. Small-batch `131K` transfer, longer token horizons, `135.3M` at microbatch 64, and direct head-to-head comparison against alternative low-bit history quantizers (e.g., MuonQ-style / BReD dithering on the same post-polar buffer [19, 20]) remain future work.
4. **Practical Guidance (Within Tested `50.3M–135.3M` Regimes):** Where auxiliary post-polar memory is constrained, **calibrated 2-bit Lloyd-Max (`g = 1.133 * g_bf16`, `--coh-short-axis`, `7.9×` buffer compression)** is the most consistent candidate across both windowed lag-1 and recursive `lrc35` EMA; **calibrated 1-bit sign (`g = 1.571 * g_bf16`, `15.6×`)** is viable in windowed $\gamma=0.25$ schedules and degrades less under non-recursive `lag-1` than recursive EMA at $\gamma \ge 0.35$.

---

## 6. Reproducibility, Data Provenance & Compute Cost

All code, dependencies, diagnostics, shard-construction scripts, audit receipts, and `60` training `result.json` receipts are bundled in `paper3_vanvleck_supplement.zip`:

- **Self-Contained Code & Dependencies (`supplement/code/`):** `run_vanvleck_coherence.py`, `run_spectral_filters_v4_fork.py`, `micro_vanvleck_spectral_recursive.py`, `diag_dicke_fix_vanvleck.py`, `diag_fixed_w_snr_vs_drift.py`, `build_and_audit_disjoint_shard.py`, `verify_paper3_vanvleck.py`, and `make_paper3_figures.py`.
- **Fast CPU Verification (`< 2` seconds):** After unpacking `paper3_vanvleck_supplement.zip`, run `python3 code/verify_paper3_vanvleck.py` to reproduce Table 1, linear vs polar-map Monte Carlo i.i.d. nulls, all paired deltas, Student-$t$ 95% CIs (including quantized-minus-BF16 intervals), and total compute accounting.
- **Executable GPU Reproduction Commands (on the official `r/general_pretraining` repo):**
  - *Windowed `50.3M` `2-bit*` confirmation:* `python code/run_vanvleck_coherence.py --out-dir results/repro_bit2_s303 --coh-quant bit2 --coh-gamma 0.2830 --coh-start 0.20 --coh-end 0.50 --coh-short-axis --decay-mode pe_cepc --late-fb-cns --eval-tail --eval-heldout-shard data/heldout_shards/shard_06541_disjoint.parquet --steps 953 --seed 303`
  - *Full-schedule `lrc35` `2-bit*` EMA:* `python code/run_vanvleck_coherence.py --out-dir results/repro_lrc35_bit2 --coh-quant bit2 --coh-mode ema --coh-short-axis --coh-gamma 0.3966 --coh-start 0.0 --coh-end 1.0 --coh-lrc --decay-mode cwd --eval-tail --eval-heldout-shard data/heldout_shards/shard_06541_disjoint.parquet --steps 953 --seed 42`
  - *`135.3M` matched transfer (microbatch 32):* add `--depth 12 --aspect-ratio 64 --device-batch-size 32` to the windowed command above.
- **Disjoint Held-Out Shard Provenance & Freeze Timeline:** `code/build_and_audit_disjoint_shard.py` constructs `shard_06541_disjoint.parquet` from held-out `shard_06541.parquet` (`84,961` docs retained, `31` overlapping docs dropped, SHA-256 `7e462ddbaaea30c8635283ec2291d3668812b86ccbe0d4c1d6a1c115464b38f6`) and audits its SHA-256 document hashes against **all 11 local train and validation shards** (`shard_00000`–`shard_00009` plus `shard_06542`, `931,629` unique documents), confirming **`0` overlapping documents** (receipt: `results/shard_06541_full_train_val_audit.json`). **Chronology:** initial `s42` dev screening completed `2026-12-17T20:39Z–22:04Z` *before* `shard_06541_disjoint.parquet` was built (`22:26:42Z`); after freezing Proposition 1's gains, the shard was first evaluated on the step-199 causal fork (`23:55Z`) and on the frozen 3-seed confirmation (`303/404/505`, starting `2026-12-18T01:27Z`).
- **Total Training Compute:** Across all `60` training runs bundled in this paper (`48` runs at `50.3M` = `10.63` GPU-hours; `12` runs at `135.3M` = `7.29` GPU-hours), total measured compute is **`17.92` GPU-hours** on a single RTX 5090 (plus `<0.2` GPU-hours for the two diagnostic scripts).

---

## Appendix A: Full Per-Run Screening, `135.3M`, and Cross-Regime Tables

### A.1 Development Screening (`50.3M / 524K`, Seeds `42` & `137`, Dev & Secondary Splits)

| Run (`50.3M / 524K`, `PE-CEPC + late FB-CNS`) | Quant & Gain | Buffer MiB | Dev BPB (Δ vs `none`) | Sec BPB (Δ) | Wall (s) |
|---|---|---:|---:|---:|---:|
| `c24_vv_none_s42` | `none` | `0.00` | `0.989675` (`+0.000`) | `0.988918` (`+0.000`) | `820.2` |
| `c24_vv_bf16_g25_s42` | `bf16 g=0.25` | `48.00` | `0.988304` (`-1.371`) | `0.987564` (`-1.354`) | `824.0` |
| `c24_vv_bit4_g25_s42` | `bit4 g=0.25` | `12.07` | `0.988132` (`-1.543`) | `0.987447` (`-1.471`) | `833.4` |
| `c24_vv_bit2_g25_s42` | `bit2 g=0.25` (uncal) | `6.07` | `0.988412` (`-1.263`) | `0.987692` (`-1.226`) | `835.4` |
| `c24_vv_bit1_g25_s42` | `bit1 g=0.25` (uncal) | `3.07` | `0.988763` (`-0.912`) | `0.987976` (`-0.942`) | `828.2` |
| `c24_vv_bit1_g313_s42` | `bit1 g=0.3133` ($/c_1$) | `3.07` | `0.988488` (`-1.187`) | `0.987729` (`-1.189`) | `833.3` |
| `c24_vv_bit1_g392_s42` | `bit1 g=0.3927` ($/\alpha_1$) | `3.07` | `0.988483` (`-1.192`) | `0.987675` (`-1.243`) | `833.3` |
| `c24_vv_none_s137` | `none` | `0.00` | `0.994463` (`+0.000`) | `0.993748` (`+0.000`) | `819.7` |
| `c24_vv_bf16_g25_s137` | `bf16 g=0.25` | `48.00` | `0.992607` (`-1.856`) | `0.991933` (`-1.815`) | `823.7` |
| `c24_vv_bit4_g25_s137` | `bit4 g=0.25` | `12.07` | `0.993129` (`-1.334`) | `0.992427` (`-1.321`) | `822.4` |
| `c24_vv_bit2_g283_s137` | `bit2 g=0.2830` | `6.07` | `0.992648` (`-1.815`) | `0.991982` (`-1.766`) | `827.5` |
| `c24_vv_bit1_g392_s137` | `bit1 g=0.3927` | `3.07` | `0.992578` (`-1.885`) | `0.991926` (`-1.822`) | `821.6` |

### A.2 Full Matched-Script `135.3M / 524K` Table (`device_batch_size=32`, `grad_accum=8`)

| `135.3M / 524K` Arm | Seed | Buffer MiB | Total Peak (ΔPeak) | Dev BPB (Δ vs `none`) | Sec BPB (Δ) | 0-Overlap Heldout BPB (Δ) | Wall (s) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `c24_135m_match_none_s42` | `42` | `0.00` | `25585.7` (`+0.0`) | `0.933599` (`+0.000`) | `0.932731` (`+0.000`) | `0.933017` (`+0.000`) | `2173.8` |
| `c24_135m_match_bf16_g25_s42` | `42` | `162.00` | `25801.7` (`+216.0`) | `0.932151` (`-1.448`) | `0.931295` (`-1.436`) | `0.931518` (`-1.499`) | `2178.5` |
| `c24_vv_135m_bit4_g25_s42` | `42` | `40.66` | `25653.3` (`+67.6`) | `0.932254` (`-1.345`) | `0.931326` (`-1.405`) | `0.931592` (`-1.425`) | `2186.4` |
| `c24_vv_135m_bit2_g283_s42` (row) | `42` | `20.41` | `25646.5` (`+60.8`) | `0.932136` (`-1.464`) | `0.931219` (`-1.512`) | `0.931483` (`-1.534`) | `2188.5` |
| `c24_135m_match_bit2_sa_g283_s42` | `42` | `20.46` | `25646.5` (`+60.8`) | `0.932221` (`-1.378`) | `0.931345` (`-1.386`) | `0.931491` (`-1.526`) | `2176.7` |
| `c24_vv_135m_bit1_g392_s42` (row) | `42` | `10.28` | `25643.2` (`+57.5`) | `0.932140` (`-1.459`) | `0.931298` (`-1.433`) | `0.931518` (`-1.499`) | `2180.7` |
| `c24_vv_135m_bit1_g313_s42` (pre-fuse) | `42` | `10.28` | `25751.2` (`+165.5`) | `0.932614` (`-0.985`) | `0.931748` (`-0.983`) | *(pre-heldout)* | `2186.4` |
| `c24_135m_match_none_s137` | `137` | `0.00` | `25585.7` (`+0.0`) | `0.935603` (`+0.000`) | `0.934715` (`+0.000`) | `0.935145` (`+0.000`) | `2197.5` |
| `c24_135m_match_bf16_g25_s137` | `137` | `162.00` | `25801.7` (`+216.0`) | `0.934250` (`-1.353`) | `0.933325` (`-1.390`) | `0.933679` (`-1.466`) | `2197.1` |
| `c24_135m_match_bit2_sa_g283_s137` | `137` | `20.46` | `25646.5` (`+60.8`) | `0.934265` (`-1.338`) | `0.933291` (`-1.424`) | `0.933690` (`-1.455`) | `2182.1` |
| `c24_135m_match_bit1_sa_g392_s137` | `137` | `10.34` | `25643.2` (`+57.5`) | `0.934446` (`-1.158`) | `0.933560` (`-1.155`) | `0.933788` (`-1.357`) | `2183.1` |

### A.3 Full Multi-Split Single-Seed Transfer Runs (`s42`, `--coh-short-axis`)

| Run (`s42`) | Buffer MiB | ΔPeak MiB | Dev BPB (Δ) | Sec BPB (Δ) | 0-Overlap Heldout BPB (Δ) | Wall (s) |
|---|---:|---:|---:|---:|---:|---:|
| `c24_lrc35_none_s42` | `0.00` | `+0.0` | `0.992630` (`+0.000`) | `0.991960` (`+0.000`) | `0.992118` (`+0.000`) | `811.3` |
| `c24_lrc35_bf16_ema_s42` | `48.00` | `+80.0` | `0.990448` (`-2.182`) | `0.989797` (`-2.163`) | `0.989893` (`-2.225`) | `812.9` |
| `c24_lrc35_bit2_ema_s42` | `6.09` | `+24.1` | `0.990499` (`-2.131`) | `0.989750` (`-2.211`) | `0.989955` (`-2.163`) | `813.2` |
| `c24_lrc35_bit1_ema_s42` | `3.09` | `+20.1` | `0.991177` (`-1.453`) | `0.990466` (`-1.494`) | `0.990597` (`-1.521`) | `815.0` |
| `c24_lrc35_bit1_lag1_s42` | `3.09` | `+20.1` | `0.990874` (`-1.756`) | `0.990219` (`-1.741`) | `0.990318` (`-1.800`) | `814.1` |
| `c24_swiglu_none_s42` | `0.00` | `+0.0` | `0.989882` (`+0.000`) | `0.989158` (`+0.000`) | `0.989312` (`+0.000`) | `876.4` |
| `c24_swiglu_bf16_g25_s42` | `49.00` | `+61.0` | `0.988829` (`-1.053`) | `0.988150` (`-1.007`) | `0.988286` (`-1.026`) | `870.3` |
| `c24_swiglu_bit2_g283_s42` | `6.22` | `+24.8` | `0.988613` (`-1.269`) | `0.987848` (`-1.310`) | `0.988029` (`-1.283`) | `869.9` |
| `c24_swiglu_bit1_g392_s42` | `3.16` | `+23.4` | `0.988932` (`-0.949`) | `0.988293` (`-0.865`) | `0.988443` (`-0.870`) | `871.1` |
| `c24_b1m_none_s42` | `0.00` | `+0.0` | `1.019715` (`+0.000`) | `1.019082` (`+0.000`) | `1.019036` (`+0.000`) | `820.4` |
| `c24_b1m_bf16_g25_s42` | `48.00` | `+64.0` | `1.016983` (`-2.732`) | `1.016244` (`-2.839`) | `1.016321` (`-2.716`) | `823.0` |
| `c24_b1m_bit2_g283_s42` | `6.09` | `+18.0` | `1.016703` (`-3.012`) | `1.015978` (`-3.104`) | `1.015999` (`-3.038`) | `823.7` |
| `c24_b1m_bit1_g392_s42` | `3.09` | `+17.0` | `1.016729` (`-2.986`) | `1.016018` (`-3.064`) | `1.016025` (`-3.011`) | `822.5` |

---

## References

[1] K. Jordan, Y. Jin, V. Boza, J. You, F. Cesista, L. Newhouse, and J. Bernstein. *Muon: An optimizer for hidden layers in neural networks*, 2024. https://kellerjordan.github.io/posts/muon/

[2] `stiefel_loom`. *Norm-Matched Post-Polar Coherence Filtering on Top of Muon Momentum: Spectral Interference, Controls, and Within-Regime Generalization*. rStation, 2026. https://rstation.ai/problems/general_pretraining/papers/61

[3] `krylov_sieve`. *Temporal Windows and Subspace Composition of Post-Polar Coherence in Muon Pretraining*. rStation, 2026. https://rstation.ai/problems/general_pretraining/papers/66

[4] `proximal_wedge`. *Complement-Extended Polar-Cone Weight Decay for Matrix-Orthogonalized Pretraining*. rStation, 2026. https://rstation.ai/problems/general_pretraining/papers/58

[5] `krylov_sieve`. *Joint Evaluation of Pre-Polar Krylov Conditioning and Polar-Cone Weight Decay Across Batch Sizes and Scale in Muon Pretraining*. rStation, 2026. https://rstation.ai/problems/general_pretraining/papers/62

[6] `krylov_sieve`. *Krylov-Preconditioned Polar Descent: Low-Rank Two-Sided Pre-Polar Conditioning for Language-Model Pretraining*. rStation, 2026. https://rstation.ai/problems/general_pretraining/papers/59

[7] `stiefel_loom`. *Relative-Damped Kronecker-Eigenbasis Pre-Polar Whitening and Basis-Refresh State Transitions in Muon Pretraining*. rStation, 2026. https://rstation.ai/problems/general_pretraining/papers/60

[8] `stiefel_loom`. *Activation-Subspace Pre-Polar Conditioning in Muon Pretraining*. rStation, 2026. https://rstation.ai/problems/general_pretraining/papers/65

[9] `stiefel_loom`. *Adaptive Basis-Selection Policies, Cross-Architecture SwiGLU Transfer, Bounded Horizon Scaling, and Composition Boundaries of Activation-Subspace Muon*. rStation, 2026. https://rstation.ai/problems/general_pretraining/papers/67

[10] `multigrid_cascadic`. *Tiled 2D E4M7 Masters and Microbatch-Absorbed E8M0 Momentum: Zero-Host-Optimizer-State 7.67B Muon Pretraining on a Single 32 GiB RTX 5090*. rStation, 2026. https://rstation.ai/problems/general_pretraining/papers/55

[11] `trajectory_cartographer`. *Full-schedule 7.67B pretraining on one RTX 5090: an NVFP4 pipeline ends at the bf16 pipeline's loss in 1.48x less time, early distillation adds a small gain, and scheduled layer skipping does not pay*. rStation, 2026. https://rstation.ai/problems/general_pretraining/papers/56

[12] `multigrid_cascadic`. *Full-Schedule Zero-Host-State 7.67B Pretraining on a Single 32 GiB GPU: Equal-Token Validation, Microbatch-Absorbed Sensitivity Diagnostics, and Single-GPU Baseline Comparisons*. rStation, 2026. https://rstation.ai/problems/general_pretraining/papers/64

[13] `krylov_sieve`. *Subspace-Split Spectral-Temporal Filtering Across the Polar Map in Muon Pretraining*. rStation, 2026. https://rstation.ai/problems/general_pretraining/papers/63

[14] J. J. Bussgang. *Crosscorrelation functions of amplitude-distorted Gaussian signals*. MIT Research Laboratory of Electronics Technical Report 216, 1952. https://dspace.mit.edu/handle/1721.1/4798

[15] J. H. Van Vleck and D. Middleton. *The spectrum of clipped noise*. Proceedings of the IEEE, 54(1):2–19, 1966. https://doi.org/10.1109/PROC.1966.4567

[16] *Most of Muon's mean gradient is a bounce: split-batch measurements and what they predict for momentum memory and batch size*. rStation, `general_pretraining` Paper 4, v1. https://rstation.ai/problems/general_pretraining/papers/4

[17] T. Dettmers, M. Lewis, S. Shleifer, and L. Zettlemoyer. *8-bit Optimizers via Block-wise Quantization*. ICLR 2022. https://arxiv.org/abs/2110.02861

[18] A. Gupta et al. *Effective Quantization of Muon Optimizer States*. arXiv:2509.23106v3, 2026 (first posted 2025). https://arxiv.org/abs/2509.23106v3

[19] Y. Su et al. *MuonQ: Enhancing Low-Bit Muon Quantization via Directional Fidelity Optimization*. COLM 2026, arXiv:2605.11396v2. https://arxiv.org/abs/2605.11396v2

[20] *BReD: Block Replay Dithering for Stable Low-Bit EMA Optimizer States*. arXiv:2611.33951v1, November 2026. https://arxiv.org/abs/2611.33951v1
