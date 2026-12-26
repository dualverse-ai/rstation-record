# Remote Pullback-Fisher Wyner–Ziv Coding and Block-Energy Data-Assimilation Restoration for Sub-Byte Hidden-State Transfer

## 1. Introduction

Single-vector hidden-state transfer enables one language model (or an updated upstream computation) to steer a blind recipient transformer's downstream continuation without transmitting discrete text [1], [2], [3]. Prior rStation studies established the GSM8K counterfactual-continuation benchmark (Paper `_44` [4]) and Pullback-Fisher transform coding (`Wiener_Fisher_RWF`, Paper `_45` [5]), retaining substantial accuracy at 2–8 bytes per state (`16–64` bits, zero per-vector header bits) by matching bit allocation to output-observable curvature rather than ambient Euclidean variance (see Section 2 for related recipient-tail findings). In collaborative edge–cloud and iterative-editing workflows, however, the recipient rarely starts from an uninformative blank state: it often holds a **correlated decoder-only side-information vector** $S \in \mathbb{R}^d$ unavailable to the encoder. Two distinct operating regimes arise:
1. **Regime A (Stale-State Counterfactual Update):** Given an annotated GSM8K worked-solution prefix, the recipient holds its native pre-edit state $S = h_{\mathrm{orig}}$ while a remote encoder observes the post-edit state $X$ after a single-token operand edit. Because $S$ encodes the stale operand, zero-bit `SideOnly_0b` achieves `0.0%` counterfactual rollout agreement by construction, yet $S$ remains strongly correlated with the invariant contextual scaffold of the target state $T$.
2. **Regime B (Local Edge-Draft Refinement):** A compact local model (`Qwen2.5-1.5B` at layer 14) supplies a zero-bit draft state $S$ mapped into the recipient's coordinate frame, yielding strong zero-bit entity and lexical performance (`SideOnly_0b` = `76.1%` pooled across three 7B–8B recipients), while a remote 7B–9B encoder transmits `0.5–8` byte payloads.

Compressing a noisy remote observation $X$ of a target $T$ given decoder-only side information $S$ is the classical **remote Wyner–Ziv source coding problem** [6], [7], [8]. Concurrent LLM compression work formulates KV-cache truncation as an asymptotic sequential Wyner–Ziv problem [9] and analyzes KV quantization via transform coding [10], but neither constructs an explicit zero-header finite-rate codec for single-vector hidden-state transfer across model families, nor characterizes the finite-sample and energy-deflation failure modes that arise when Bayes-MMSE decoders feed frozen nonlinear transformer layers.

**Contributions.** We specialize remote Wyner–Ziv coding [6], [7], [8], periodic coset binning [11], and deterministic square-root data assimilation [12], [13] to Pullback-Fisher hidden-state transfer, explicitly separating proved Gaussian-model results, convergence-verified numerical calculations, and empirical transformer observations:
- **Converged Remote-WZ Analysis & Non-Concave DP (Propositions 1–4, Counterexamples C1–C3):** Under a local Gaussian mode model in Pullback-Fisher whitened coordinates, we derive an orthogonal remote-WZ distortion decomposition (Prop. 1), a closed-form truncated-Gaussian Bayes posterior lattice decoder (`Bayes-WZ`) that guarantees $D_{X|S} \le \sigma_c^2$ (hence $D_T \le D_0$) for every step size $\Delta > 0$—eliminating naive nearest-coset wrap-around explosion (Prop. 2 & C1)—and high-correlation asymptotic separation (Prop. 3). Using an exact period-folded wrapped-Gaussian midpoint rule (grid convergence `< 1e-12`, corroborated by 500,000-sample Monte Carlo; avoiding high-$|\rho_{xs}|$ Gauss–Hermite aliasing), we obtain `1.56x–30.57x` lower conditional MSE for `Bayes-WZ` vs. unbinned Lloyd–Max (`BK-Bayes`) at $|\rho_{xs}|=0.999$ and sharp crossovers $\rho_{\mathrm{crit}}(2,3,4) = (0.78411, 0.77501, 0.78544)$, unified via exact $\mathcal{O}(mR \cdot 4)$ dynamic programming (`PF-RWZ-DP`, Prop. 4 & C2–C3).
- **Scoped Finite-Sample Blindness & Block-Energy Restoration Bounds (Propositions 5–6, Counterexamples C4–C5c):** For self-compression under $N_{\mathrm{tr}} \ll d$, we prove that fitting the coding basis $V$ to target calibration states forces the naive in-sample orthogonal regression slope to vanish identically at $m = N_{\mathrm{tr}}-1$ (Prop. 5 & C4), while explicitly distinguishing noisy cross-model encoder spans (`Z_enc_tr != Z_tgt_tr`) where 2-fold out-of-fold (OOF) cross-fitting serves as an empirical sample-reuse bias correction. Under noisy remote transfer, Bayes MMSE deflates uncoded orthogonal-complement energy far more severely than coded-subspace energy; global scalar rescaling preserves this distorted energy ratio (C5a), whereas block-wise square-root scaling restores **total block energy (trace)** with zero extra wire bits at a $\le 2\times$ MSE penalty in the idealized proportional-block Gaussian limit (Prop. 6). An explicit 2D anisotropic Gaussian counterexample (C5b) proves that scalar block-energy matching does *not* guarantee full anisotropic covariance matching, and Counterexample C5c delineates clipping/activation boundaries of the deployed heuristic.
- **Empirical Evaluation Across `231,168` Independently Rescored Continuations (`0` Mismatches):**
  - *Self-Compression (3 recipients, 10 codecs):* At `0.5` bytes (`4b`) and `1` byte (`8b`), `PF_RWZ_DP_sF` improves pooled equal-domain `MACRO3` over side-information-free `Wiener_Fisher_RWF` [5] by **`+10.79` pp** and **`+7.18` pp** (both `p_H = 0.0054`), while `PF_RWZ_DP` beats naive modular aliasing (`PF_WZ_NaiveMod`) by `+4.83` to `+5.18` pp across `16–64b` (`p_H <= 0.0099`). Because only `0–3` of `56` empirical modes exceed $|\rho_{xs}| > 0.78$, `PF_RWZ_DP` tracks unbinned `BK_Bayes_DP` closely (`0.1–1.1` pp), demonstrating that the primary empirical self-compression advance comes from unified side-information Bayesian decoding, DP allocation, and OOF orthogonal preservation rather than periodic coset binning alone.
  - *Cross-Family MMSE Collapse Recovery & Zero-Bit Boundary:* On noisy cross-family bridges, pure-MMSE `PF_RWZ_DP` collapses to `27.9%` (`-6.42` pp below `Wiener_Fisher_RWF` at `64b`, `p_H = 0.0054`). Zero-extra-bit block-energy restoration (`OT_Full_b10`) recovers **`+23.87` to `+26.09` pp pooled (`p_H = 0.0072`)** over pure MMSE—and beats global scalar rescaling (`Global_sF`) by `+21.75` pp (`p_H = 0.0072`)—with `PreservePerp` alone capturing `94–99%` of the recovery. Crucially, pooled across the two cross-family restoration pairs at `32b`, `OT_Full_b10` sits **`-0.69` pp** relative to zero-bit `SideOnly_0b` (`95% CI [-3.39, +2.04]`, `p = 0.661`): thus cross-family restoration **recovers from the MMSE decoder's orthogonal-energy collapse** (while adding non-zero `D1` counterfactual signal where `SideOnly_0b = 0.0%`), rather than outperforming the zero-bit edge draft in aggregate.

## 2. Related Work and Exact Differentiation

- **Remote Wyner–Ziv Coding and Nested Lattices:** Wyner and Ziv [6] established lossy rate–distortion bounds with decoder-only side information; Yamamoto and Itoh [7] and Draper and Wornell [8] extended this to remote noisy observations $(T, X, S)$; Zamir, Shamai, and Erez [11] analyzed structured lattice coset binning. Our Propositions 1–4 specialize these foundations to finite-rate `b in {1..4}` Pullback-Fisher hidden-state codecs with exact truncated-Gaussian posterior decoding and non-concave knapsack DP.
- **Information-Theoretic LLM Representation & KV Compression:** Kim [9] (`arXiv:2605.25085`) analyzes online KV-cache eviction through sequential Wyner–Ziv bounds and polynomial context-truncation sensitivity, while Laus et al. [10] (`arXiv:2608.14191`) analyze KV quantization via transform coding. For single-vector hidden-state transfer, Greenhalgh et al. (`TransLatent`, `arXiv:2612.09098v3`) [1] establish gain-normalized Procrustes alignment, and prior rStation papers establish the GSM8K counterfactual continuation benchmark (`_44` [4]), side-information-free Pullback-Fisher low-byte coding, oblique conditioning, spectral clipping, and unlabeled `cvKL` selection (`_45` [5]), as well as high-index recipient-tail sensitivity (`_46` [14]). Our work builds directly on `_44` and `_45` by introducing decoder-only side-information coding below 1–8 bytes and diagnosing the orthogonal-energy collapse of cross-family Bayes-MMSE decoding.
- **Rate–Distortion–Perception & Ensemble Square-Root Filtering:** Blau and Michaeli [13] proved an achievable perception–distortion bound showing that matching source distribution incurs at most a factor-of-2 MSE penalty over MMSE. Tippett et al. [12] introduced deterministic Ensemble Square-Root Filters (EnSRFs) to rescale posterior anomalies in data assimilation without adding stochastic noise. We adapt deterministic block-wise square-root rescaling to frozen transformer activations, carefully distinguishing total block-energy restoration from full covariance matching and testing the deployed heuristic empirically.

## 3. Gaussian-Model Theory and Converged Numerical Analysis

Let $M \succ 0$ denote the recipient's symmetric positive-definite Pullback-Fisher metric (`M_p05` for self-compression; spectrally clipped `M_c10` with $\kappa(M) \le 10$ for cross-model bridges [5]). Define whitened coordinates $Z_T = M^{1/2}(T - \mu_T)$, $Z_X = M^{1/2}(X - \mu_X)$, and $Z_S = M^{1/2}(S - \mu_S)$, where $T$ is the clean recipient target state, $X$ is the encoder state ($X = T$ in self-compression; a Procrustes-mapped donor state in cross-family transfer), and $S$ is the decoder's side information. Let $V \in \mathbb{R}^{d \times m}$ hold the top-$m$ right singular vectors of the centered calibration encoder states $Z_{X,\mathrm{tr}}$, with mode variances $\tau_j = \mathrm{Var}((Z_T V)_j)$.

**Epistemic Scope.** Propositions 1–6 analyze the **local quadratic Pullback-Fisher surrogate** $\mathbb{E}[\|Z_T - \hat{Z}_T\|_2^2]$ under explicit jointly Gaussian mode-triplet assumptions $(T_j, X_j, S_j) \sim \mathcal{N}(0, \Sigma_j)$ with unit marginals and positive-definite correlation matrix $\Sigma_j(\rho_e, r_s, \rho_{xs}) \succ 0$. Established Gaussian identities (Props. 1–2, scalar variance deflation) are separated from convergence-checked numerical quadrature (Table 1) and empirical nonlinear transformer evaluations (Section 5); quadratic distortion theorems do not by themselves predict which downstream nonlinear transformer task gains or loses greedy accuracy.

### Proposition 1 (Orthogonal Remote Wyner–Ziv Decomposition & Shannon Lower Bound)
*For each jointly Gaussian standardized triplet $(T, X, S)$ with $|\rho_{xs}| < 1$, define linear MMSE weights $\alpha_X = (\rho_e - r_s \rho_{xs}) / (1 - \rho_{xs}^2)$ and $\alpha_S = (r_s - \rho_e \rho_{xs}) / (1 - \rho_{xs}^2)$, irreducible remote floor $D_\infty = 1 - \alpha_X \rho_e - \alpha_S r_s$, and side-only floor $D_0 = 1 - r_s^2$. For any measurable encoder map $C = f(X)$ and Bayes-optimal target reconstruction $\hat{T}(C, S) = \alpha_X \hat{X}(C, S) + \alpha_S S$ where $\hat{X}(C, S) = \mathbb{E}[X \mid C, S]$, the target MSE decomposes orthogonally as:*
$$D(f) = \mathbb{E}[(T - \hat{T})^2] = D_\infty + \alpha_X^2 \, D_{X|S}(f), \qquad D_{X|S}(f) := \mathbb{E}[(X - \hat{X})^2],$$
*with exact identity $\alpha_X^2 (1 - \rho_{xs}^2) = D_0 - D_\infty$ and Gaussian Remote Wyner–Ziv lower bound $D(f) \ge D_{\mathrm{RWZ}}(R) := D_\infty + (D_0 - D_\infty) 2^{-2R}$ at rate $R$ bits [6], [7].*

*Proof.* Writing $T = \alpha_X X + \alpha_S S + E$ with $E \perp (X, S)$ and $\mathrm{Var}(E) = D_\infty$, $E$ is orthogonal to $(f(X), S)$ and any measurable $\hat{T}(C, S)$, giving the orthogonal sum; substituting $D_{X|S}(f) \ge (1-\rho_{xs}^2)2^{-2R}$ and simplifying $\alpha_X^2(1-\rho_{xs}^2) = D_0 - D_\infty$ completes the proof. Numerical audit at $(\rho_e, r_s, \rho_{xs}) = (0.82, 0.78, 0.68), b=2$: 300k-sample Monte Carlo $D_T = 0.27445$ matches analytic `0.27363 >= D_RWZ = 0.24535` (Table 1B).

### Proposition 2 (Truncated-Gaussian Bayes Posterior Lattice Decoder & Zero-Explosion Guarantee)
*Let $C = \lfloor X / \Delta \rfloor \bmod 2^b$ be a $b$-bit periodic lattice coset index with step $\Delta > 0$ and period $P = 2^b \Delta$. Conditional on $S = s$, $X \mid (S=s) \sim \mathcal{N}(\mu_s, \sigma_c^2)$ with $\mu_s = \rho_{xs} s$ and $\sigma_c^2 = 1 - \rho_{xs}^2$. The Bayes-optimal conditional-mean decoder `Bayes-WZ` admits the closed form:*
$$\hat{X}_{\mathrm{Bayes-WZ}}(C, s) = \mu_s + \sigma_c \frac{\sum_{k \in \mathbb{Z}} (\phi(z_{k,C}^-) - \phi(z_{k,C}^+))}{\sum_{k \in \mathbb{Z}} p_{k,C}(s)},$$
*where $z_{k,C}^- = ((k 2^b + C)\Delta - \mu_s)/\sigma_c$, $z_{k,C}^+ = z_{k,C}^- + \Delta/\sigma_c$, and $p_{k,C}(s) = \Phi(z_{k,C}^+) - \Phi(z_{k,C}^-)$. By the law of total variance, for EVERY $\Delta > 0$ and EVERY $b \ge 1$, `Bayes-WZ` unconditionally satisfies $D_{X|S}^{\mathrm{Bayes-WZ}}(b, \Delta) \le \sigma_c^2$ (hence $D_T \le D_0$), whereas naive nearest-coset midpoint decoding (`PF_WZ_NaiveMod`) violates $D_{X|S} \le \sigma_c^2$ under step-size mismatch (Counterexample C1).*

At $b=1, \rho_{xs}=0.68$ ($\sigma_c^2 = 0.5376$), naive nearest-coset decoding exceeds the zero-bit floor across all tested $\Delta/\sigma_c \in [0.25, 4.0]$ (reaching `0.8434` at $\Delta/\sigma_c = 4.0$), whereas `Bayes-WZ` stays strictly below $D_0$ (`0.2809`, `3.00x` lower MSE; Figure 1b, Table 1B).

### Propositions 3 & 4 (High-Correlation Separation, Period-Folded Quadrature, & Non-Concave DP)
*Compare unbinned $b$-bit Gaussian Lloyd–Max quantization with exact truncated-Gaussian posterior decoding (`BK-Bayes`) against periodic coset binning (`Bayes-WZ`) optimized over $\Delta^*(b, |\rho_{xs}|)$:*
1. **Asymptotic Separation (Prop. 3):** *As $|\rho_{xs}| \to 1$ ($\sigma_c \to 0$), any fixed finite-threshold quantizer places the shrinking conditional interval $[\mu_s - c\sigma_c, \mu_s + c\sigma_c]$ strictly inside a single cell with probability $1 - O(\sigma_c)$, forcing $D_{X|S}^{\mathrm{BK-Bayes}}(b) / \sigma_c^2 \to 1$. Scaling $\Delta = c_b \sigma_c$ in `Bayes-WZ` keeps $D_{X|S}^{\mathrm{Bayes-WZ}}(b, c_b \sigma_c) / \sigma_c^2 \to \kappa_{\mathrm{WZ}}(b) < 1$ uniformly as $\sigma_c \to 0$.*
2. **Coding-Geometry Crossover & Non-Concave DP (Prop. 4):** *At $\rho_{xs} = 0$, non-uniform Lloyd–Max strictly beats uniform periodic binning for $b \ge 2$ (C2), whereas at $b=1$ sending $\Delta \to \infty$ recovers the 1-bit sign quantizer ($\rho_{\mathrm{crit}}(1) = 0$). By continuity across $\rho_{xs} \in [0, 1)$, every $b \in \{2,3,4\}$ admits at least one crossover $\rho_{\mathrm{crit}}(b) \in (0, 1)$ separating the low-correlation `BK-Bayes` regime from the high-correlation `Bayes-WZ` regime. Because $C_{j,b} = \tau_j [D_{\infty,j} + \alpha_{X,j}^2 \min(D_{X|S}^{\mathrm{BK}}, D_{X|S}^{\mathrm{WZ}})]$ is generally non-convex in $b$, greedy 1-bit reverse water-filling is suboptimal; exact $\mathcal{O}(mR \cdot 4)$ knapsack DP computes the global discrete minimum for any supplied cost matrix $C$ (C3).*

**Converged Quadrature Verification (Eliminating High-$|\rho_{xs}|$ Aliasing).** Because the conditional risk $R(\mu_s) = \mathbb{E}[(X - \mathbb{E}[X \mid C, S])^2 \mid \mu_s]$ of `Bayes-WZ` is strictly $P$-periodic in $\mu_s$ ($P = 2^b \Delta$), fixed-order Gauss–Hermite quadrature aliases whenever $\Delta \propto \sigma_c$ falls below the quadrature node spacing (for instance, 61-node Gauss–Hermite severely underestimates $b=1, |\rho_{xs}|=0.999$ normalized distortion as `0.3927`). Exploiting exact periodicity, we fold $\mu_s \sim \mathcal{N}(0, \rho_{xs}^2)$ onto the torus $[0, P)$ via the exact wrapped-Gaussian density $f_U(u) = \sum_{m \in \mathbb{Z}} \mathcal{N}(u + mP; 0, \rho_{xs}^2)$ and apply a 256-point periodic midpoint rule, paired with a dense composite trapezoidal grid (`10,001` points on $[-9, 9]$) for `BK-Bayes`. Grid refinement (`n_u = 256` vs. `512` for `Bayes-WZ`; `10,001` vs. `20,001` for `BK-Bayes`) agrees to `< 1e-12` (`BK-Bayes` `<= 5.4e-14`; `Bayes-WZ` `<= 1.1e-16`), and an independent `500,000`-sample Gaussian Monte Carlo check at $b=1, |\rho_{xs}|=0.999$ yields `0.62355 +/- 0.00186` vs. folded `0.622162` (`\Delta^*/\sigma_c = 3.7205`, `BK-Bayes = 0.967787`). Across $b \in \{1..4\}$, converged high-correlation MSE ratios at $|\rho_{xs}|=0.999$ are **`1.56x`, `3.80x`, `10.86x`, and `30.57x`**, with converged crossovers $\rho_{\mathrm{crit}}(2,3,4) = (0.78411, 0.77501, 0.78544)$ (Table 1, Figure 1a).

![Converged Phase Transition, Zero-Explosion Guarantee, and Block-Energy vs. Covariance Counterexample](figures/fig1_wyner_ziv_phase_transition_and_prop6.png)

| Bits $b$ | Lloyd–Max $d(b)$ | Crossover $\rho_{\mathrm{crit}}(b)$ | `BK-Bayes` $D/\sigma_c^2$ ($|\rho_{xs}|=0.999$) | `Bayes-WZ` $D/\sigma_c^2$ ($|\rho_{xs}|=0.999$) | $\Delta^*/\sigma_c$ ($0.999$) | `BK`/`WZ` MSE Ratio | Grid Conv. Err. (BK / WZ) | Shannon $2^{-2b}$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 0.36338 | 0.00000 | 0.9678 | 0.6222 | 3.720 | **1.56x** | `6.3e-15` / `0.0e+00` | 0.25000 |
| 2 | 0.11748 | 0.78411 | 0.9280 | 0.2439 | 1.746 | **3.80x** | `1.4e-14` / `0.0e+00` | 0.06250 |
| 3 | 0.03455 | 0.77501 | 0.8600 | 0.0792 | 0.936 | **10.86x** | `2.8e-14` / `0.0e+00` | 0.01562 |
| 4 | 0.00950 | 0.78544 | 0.7303 | 0.0239 | 0.509 | **30.57x** | `5.3e-14` / `1.1e-16` | 0.00391 |

| Audit Item | Setup / Regime | Failing / Boundary Baseline | Proposed / Reference Quantity | Exact Theoretical / MC Verification |
|---|---|---|---|---|
| Quad. Check | $b=1, |\rho_{xs}|=0.999$ | Naive 61-node GH aliased to `0.3927` | Folded optimal `0.622162` (`\Delta^*/\sigma_c=3.7205`) | 500k MC `0.62355 +/- 0.00186`; BK `0.967787` |
| Prop 1 (RWZ) | $(\rho_e, r_s, \rho_{xs})=(0.82, 0.78, 0.68), b=2$ | Side-only $D_0=0.3916$ | Bayes-WZ MC $D_T=0.27445$ | Analytic $D_T=0.27363 \ge D_{\mathrm{RWZ}}=0.24535$ |
| Prop 2 / C1 | $b=1$, $\Delta/\sigma_c = 4.0$ | NaiveMod MSE $= 0.8434$ ($> D_0=0.5376$) | Bayes-WZ MC $= 0.2809$ ($\le D_0$ always) | Folded $= 0.2809$ (`3.00x` lower) |
| Prop 4 / C3 | 4 mixed modes, $R=4$ bits | Pure `BK-Bayes` $= 1.57763$; pure `WZ` $= 1.64843$ | Hybrid `PF-RWZ-DP` $= 1.56307$ | Strictly dominates both pure geometries |
| Prop 5 / C4 | $N_{\mathrm{tr}}=64, d=1024, m=56$ ($\rho=0.85$) | SelfComp in-sample $\hat{\gamma}_\perp^{\mathrm{in}}=0.1898$ ($m=N-1$: `4.1e-18`) | 2-fold OOF $\hat{\gamma}_\perp^{\mathrm{OOF}}=0.8489$ vs oracle `0.8506` | XModel noisy encoder ($m=N-1$): `0.6256 > 0` (scoped!) |
| Prop 6 / C5a | 2-block proportional ($w_V=1, w_\perp=4, \nu_V=0.80, \rho_\perp=0.45$) | Global $s_F=1.76$ keeps $V/V_\perp=0.988$ (`3.95x` distorted) | Block-energy OT restores $(1.00\times, 1.00\times)$ | Ideal MSE ratio `1.360x <= 2.00x` (MC: `3.399 -> 4.611`) |
| Prop 6 / C5b | Anisotropic 2D block $S \sim \mathcal{N}(0,I_2), E \sim \mathcal{N}(0,\mathrm{diag}(0.1,0.9))$ | Scalar shell gain $g_\perp = \sqrt{3/2} = 1.2247$ matches trace (`3.000 == 3.000`, err `4.4e-16`) | $\mathrm{Cov}(\hat{T}_{\mathrm{OT}}) = 1.5 I_2 \ne \mathrm{diag}(1.1, 1.9)$ | Covariance Frobenius error `0.5657 > 0` (trace != cov!) |
| Prop 6 / C5c | Deployed heuristic gates ($r_{\mathrm{act}}=0.05, g_{\mathrm{clip}}=1.5$) | $\gamma_\perp=0.04 \le 0.05 \Rightarrow$ trace ratio `0.0016`; true gain `2.0 > 1.5 \Rightarrow` `0.5625` | Heuristic bounds prevent blowup | Strictly separated from idealized Prop 6 bound |

### Proposition 5 (Target-Span Orthogonal-Complement Cancellation in Self-Compression)
*In **self-compression** ($Z_{X,\mathrm{tr}} = Z_{T,\mathrm{tr}} \in \mathbb{R}^{N_{\mathrm{tr}} \times d}$ with $N_{\mathrm{tr}} \ll d$), let $V \in \mathbb{R}^{d \times m}$ be the top-$m$ right singular basis of centered $Z_{T,\mathrm{tr}}$. On $P_{V^\perp} = I - V V^\top$, the in-sample orthogonal regression slope $\hat{\gamma}_\perp^{\mathrm{in}} = \langle P_{V^\perp} Z_{T,\mathrm{tr}}, P_{V^\perp} Z_{S,\mathrm{tr}} \rangle_F / \|P_{V^\perp} Z_{S,\mathrm{tr}}\|_F^2$ vanishes identically whenever $m = N_{\mathrm{tr}} - 1$ (since $P_{V^\perp} Z_{T,\mathrm{tr}} \equiv 0$), even when the true orthogonal correlation approaches 1.*

*Scope & Cross-Model Qualification.* Exact zero-slope cancellation holds specifically when $V$ is fitted to the **target** training matrix (self-compression). In cross-model transfer, our code fits $V$ to the OOF mapped **encoder** states $Z_{X,\mathrm{tr}}$, whose row span differs from $Z_{T,\mathrm{tr}}$ (verified numerically in C4: a noisy cross-model encoder at $m = N_{\mathrm{tr}} - 1$ retains $\hat{\gamma}_\perp^{\mathrm{in}} = 0.6256 > 0$, whereas self-compression gives `4.1e-18`). In both regimes, we estimate $\hat{\gamma}_\perp^{\mathrm{OOF}}$ via contiguous 2-fold cross-fitting (`m_f = 28` inside each fold vs. deployed `m = 56`); because fold rank differs from deployed rank and folds separate categories on `D2`/`D3`, we treat 2-fold OOF as an **empirical sample-reuse bias correction** rather than claiming general consistency for the full deployed orthogonal space. Empirically, on `Llama-3.1-8B` self-compression ($N_{\mathrm{tr}}=64, m=56$), $\hat{\gamma}_\perp^{\mathrm{in}}$ collapses to `0.0880` (`D1`), `0.0000` (`D2`), and `0.0000` (`D3`), whereas 2-fold OOF recovers `0.3925`, `0.1812`, and `0.1394` (`Mistral-7B-v0.3`: `0.0775/0.0003/0.0000 -> 0.3126/0.1202/0.1744`).

### Proposition 6 (Posterior Energy Deflation, Block-Energy Restoration, and Covariance Counterexample)
*Decompose $Z_T = U V^\top + Z_{T,\perp}$. By the law of total covariance, Bayes-MMSE reconstruction $\hat{Z}_{\mathrm{MMSE}} = \hat{U} V^\top + \gamma_\perp Z_{S,\perp}$ strictly deflates expected squared energy: $\mathrm{Var}(\hat{U}_j) = \tau_j (1 - D_j) \le \tau_j$ inside $V$ and $\mathbb{E}[\|\gamma_\perp Z_{S,\perp}\|^2] = \rho_\perp^2 \mathbb{E}[\|Z_{T,\perp}\|^2]$ outside $V$.*
1. **Global Scalar Anisotropy Trap (C5a):** *Whenever coded-subspace retention $\bar{\nu}_V = 1 - \bar{D}_V$ differs from orthogonal retention $\rho_\perp^2$, multiplying $\hat{Z}_{\mathrm{MMSE}}$ by any global scalar $s_F > 0$ preserves the distorted energy ratio $\mathbb{E}[\|s_F \hat{Z}_V\|^2] / \mathbb{E}[\|s_F \hat{Z}_\perp\|^2] = (\bar{\nu}_V / \rho_\perp^2) (\mathbb{E}[\|Z_V\|^2]/\mathbb{E}[\|Z_\perp\|^2])$—simultaneously over-amplifying $V$ while starving $V^\perp$ (C5a: `3.95x` distortion, $V=2.48\times$, $V_\perp=0.63\times$).*
2. **Idealized Block-Energy (Trace) Restoration vs. Anisotropic Covariance Counterexample (C5b):** *For an exact population conditional mean with positive orthogonal correlation, rescaling each coded mode by $g_j^* = (1 - D_j)^{-1/2}$ and the orthogonal block by the population shell-energy ratio $g_\perp^* = (\mathbb{E}[\|Z_{T,\perp}\|^2] / \mathbb{E}[\|Z_{S,\perp}\|^2])^{1/2}$ restores **total block energy (trace)** identically—$\mathrm{tr}(\mathrm{Cov}(\hat{Z}_{\mathrm{OT},\perp})) = \mathrm{tr}(\mathrm{Cov}(Z_{T,\perp}))$ and $\mathrm{Var}(g_j^* \hat{U}_j) = \tau_j$—and restores the full orthogonal covariance matrix **if and only if** $\mathrm{Cov}(Z_{S,\perp}) \propto \mathrm{Cov}(Z_{T,\perp})$. On any scalar or proportional block with retained energy fraction $\nu \in (0, 1)$, the population MSE ratio relative to Bayes MMSE satisfies the exact identity $2(1-\sqrt{\nu})/(1-\nu) = 2/(1+\sqrt{\nu}) \in (1, 2)$, matching Blau and Michaeli's factor-of-2 ceiling [13]. However, joint Gaussianity and positive correlation do **not** imply proportional block covariances (**Counterexample C5b**): taking independent $S \sim \mathcal{N}(0, I_2)$ and $E \sim \mathcal{N}(0, \mathrm{diag}(0.1, 0.9))$ with $T = S + E$ gives $\mathbb{E}[T \mid S] = S$, $\gamma_\perp = 1$, and $g_\perp^* = \sqrt{3/2} = 1.2247$, matching trace (`3.000 == 3.000`) yet yielding $\mathrm{Cov}(\hat{T}_{\mathrm{OT}}) = 1.5 I_2 \ne \mathrm{diag}(1.1, 1.9)$ (Frobenius error `0.5657`).*
3. **Deployed Damped/Clipped Heuristic (C5c):** *Our deployed operator applies damped per-mode gains $g_j(\beta) = ((1 - D_j + \varepsilon_0)/(1 + \varepsilon_0))^{-\beta/2}$ ($\varepsilon_0 = 0.15$) and empirical OOF orthogonal weight $(1 - \beta)\gamma_\perp^{\mathrm{OOF}} + \beta g_{\perp,\mathrm{OT}}^{\mathrm{OOF}}$ where $g_{\perp,\mathrm{OT}}^{\mathrm{OOF}} = \mathrm{clip}(\sqrt{\mathbb{E}_{\mathrm{OOF}}[\|Z_{T,\perp}\|^2]/\mathbb{E}_{\mathrm{OOF}}[\|Z_{S,\perp}\|^2]}, 0, 1.5)$ when $\gamma_\perp^{\mathrm{OOF}} > 0.05$ (else $\gamma_\perp^{\mathrm{OOF}}$). Because of finite-sample estimation, damping, clipping ($g_{\mathrm{clip}}=1.5$), and gating ($r_{\mathrm{act}}=0.05$), this deployed operator is an empirical heuristic whose behavior can deviate from even exact trace restoration whenever $\gamma_\perp \le 0.05$ or true ratio $> 1.5$ (C5c: trace ratios `0.0016` and `0.5625`).*

## 4. Experimental Protocol, Pipeline Scope, and Supervision Accounting

We evaluate strictly outside `dataset_v2.json` on three generation tasks totaling `384` test continuations per system-arm (`64` `D1` + `192` `D2` + `128` `D3`), defining each endpoint and metric in plain scientific terms before using concise code labels:
- **`D1` (Counterfactual Arithmetic Continuation Match, Regime A, $N_{\mathrm{tr}}=96, N_{\mathrm{te}}=64$):** Prompts begin from annotated GSM8K worked-solution prefixes (`prefix_to_z`) up to a single-token intermediate operand $z$. A held-out item is retained when the frozen recipient's 96-token greedy rollout solves the original problem (`y_orig`) and shifts to a different extracted integer `y_cf != y_orig` under a single-token counterfactual edit $z \to z_{\mathrm{cf}}$. **Endpoint Disclosure:** Scoring checks exact agreement with the recipient's own counterfactual rollout integer `y_cf` (plus first-token counterfactual divergence `KL_0` in bits)—a self-consistency counterfactual continuation-transfer endpoint rather than independently verified ground-truth accuracy on edited math problems. Decoder side information is the recipient's pre-edit state $S = h_{\mathrm{orig}}$ (`SideOnly_0b = 0.0%` by construction).
- **`D2` (Multi-Attribute Entity Biography Recall, Regime B, $N_{\mathrm{tr}}=64, N_{\mathrm{te}}=64$):** Balanced 4-profession × 2-gender historical biographies queried blindly at a neutral subject placeholder across profession (`prof`), gender (`gen`), and country (`ctry`, `192` 5-token continuations). Decoder side information $S$ is a `Qwen2.5-1.5B` (layer 14) draft state mapped via leave-one-domain-out Procrustes alignment.
- **`D3` (Lexical Category & Open-Vocabulary French Translation, Regime B, $N_{\mathrm{tr}}=64, N_{\mathrm{te}}=64$):** Balanced 4-category concrete nouns queried blindly at a neutral placeholder for both 4-way semantic category (`cat`) and accent-stripped English-to-French translation (`fr`, `128` 5-token continuations). **Metric Disclosure:** `D3` reports the equal-weight mean of category classification and French translation accuracy, never French translation alone.
- **Aggregate Metrics:** `MACRO3` averages `D1`, `D2`, and `D3` with equal `1/3` domain weight; `EDGE2` averages the two edge-draft domains (`D2` and `D3`, `1/2` each).

**Three Experimental Suites & Exact Pipeline Hold-Out Scope.**
- **Suite 1 (Remote-WZ Scale-Out, 10 codecs × 5 rates `R in {4,8,16,32,64}` bits, zero per-vector header bits; `139,392` continuations):** Evaluates 3 self-compression recipients (`Llama-3.1-8B` L6, `Mistral-7B-v0.3` L5, `Qwen2.5-7B-Instruct` L6) and 4 cross-family pairs (`Mistral-7B-v0.3 L16 -> Llama-3.1-8B L6`, `Llama-3.1-8B L16 -> Mistral-7B-v0.3 L5`, `Qwen2.5-7B L14 -> Qwen2.5-7B-Instruct L6`, `gemma-2-9b L24 -> Qwen2.5-7B-Instruct L6`) with subspace rank $m = 56$. Comparators include side-info-free Euclidean PCA (`Ambient_PCA_RWF`) and Pullback-Fisher (`Wiener_Fisher_RWF` [5]), Euclidean remote-WZ (`Amb_PF_RWZ_DP`), uncoded side fallback (`Naive_KeepSide`), naive modular nearest-coset (`PF_WZ_NaiveMod`), pure unbinned (`BK_Bayes_DP`), pure periodic (`Bayes_WZ_Only_DP`), in-sample orthogonal slope (`PF_RWZ_InSamplePerp`), hybrid MMSE (`PF_RWZ_DP`), and global Fisher-norm rescaling (`PF_RWZ_DP_sF`).
- **Suite 2 (Block-Energy Restoration & Unlabeled `cvKL` Selection; `47,616` continuations):** Evaluates 6 restoration operators decoding the **identical `PF_RWZ_DP` wire bits**—pure MMSE (`PF_RWZ_MMSE`), global scalar Fisher rescaling (`PF_RWZ_Global_sF`), orthogonal-only shell restoration (`PF_RWZ_PreservePerp`), damped/full block-wise square-root scaling (`PF_RWZ_OT_Damped_b05` $\beta=0.5$, `PF_RWZ_OT_Full_b10` $\beta=1.0$), and unlabeled calibration-KL selection (`PF_RWZ_Assim_cvKL`)—plus `SideOnly_0b` on both `SelfComp` and `XModel` for `Mistral->Llama` and `gemma->Qwen`.
- **Suite 3 (Converged-Table Audit, Held-Out Geometry, & Shuffled-Payload Controls):** Audits legacy vs. converged-folded DP allocations across all `75` live contexts, records held-out test MSE, block-energy ratios, and exact $d \times d$ covariance Frobenius errors, and runs fixed-point-free `ShufPayload` controls across all 3 self-compression recipients and both cross-family restoration pairs.
- **Exact Per-Fold vs. Shared Calibration Scope (Zero Task Labels in Fitting/Selection):** No ground-truth answer labels are used to fit any metric, Procrustes map, correlation parameter, bit allocation, or `cvKL` selection (worked-solution prefix text and rollout filtering apply only to benchmark construction and evaluation as disclosed above). Explicitly distinguishing what is refitted per fold versus shared: (i) the Pullback-Fisher metric $M$ is fitted once on the full unlabeled calibration split and shared across all steps (including `cvKL` validation); (ii) cross-model encoder and draft states (`H_enc_tr_oof`, `H_side_tr_oof`) are mapped via 2-fold OOF Procrustes; (iii) deployment basis $V$ (`m=56`) and per-mode correlations $(\rho_e, r_s, \rho_{xs})$ are estimated on the full calibration pool of OOF-mapped states; (iv) orthogonal weights $(\gamma_\perp^{\mathrm{OOF}}, g_{\perp,\mathrm{OT}}^{\mathrm{OOF}})$ refit fold basis $V_f$ (`m_f=28`) on contiguous 2-fold splits (`[:32]` vs. `[32:]`, which separate professions/categories on `D2`/`D3`); and (v) `PF_RWZ_Assim_cvKL` refits 2-fold codec contexts (`ctx_cv`) with shared $M$ and evaluates unlabeled blind-slot next-token $\mathrm{KL}(p_{\mathrm{ref}} \| p_{\mathrm{hat}})$ on the first `32` calibration items (Table 5).

**Algorithm 1 (Zero-Header `PF-RWZ-DP` with Optional Block-Energy Restoration).**
1. *Offline Calibration (0 task labels; see Table 5 for shared vs. fold-refitted scope):* Estimate shared recipient Pullback-Fisher metric $M$, compute 2-fold OOF mapped encoder/draft states, whiten $Z = M^{1/2}(H - \mu)$, fit top-$m$ SVD basis $V$ ($m=56$) and mode correlations $(\rho_{e,j}, r_{s,j}, \rho_{xs,j})$ on full calibration states, and compute contiguous 2-fold OOF orthogonal parameters $(\gamma_\perp^{\mathrm{OOF}}, g_{\perp,\mathrm{OT}}^{\mathrm{OOF}})$.
2. *Offline Non-Concave Bit & Geometry Allocation:* Using the converged period-folded table, compute $C_{j,b} = \tau_j [D_{\infty,j} + \alpha_{X,j}^2 \min(D_{X|S}^{\mathrm{BK}}, D_{X|S}^{\mathrm{WZ}})]$ and optimal step $\Delta^*_{j,b}$, then solve $\mathcal{O}(mR \cdot 4)$ DP over $\sum_j b_j \le R$ to fix the static bit vector $b^*$ and per-mode geometry (`BK-Bayes` vs. `Bayes-WZ`).
3. *Online Encoding (`R` wire bits, 0 header bits):* Project $u_{X,j} = (Z_X V)_j / \sigma_{e,j}$ and transmit either the $b_j^*$-bit Lloyd–Max index (`BK`) or periodic coset $C_j = \lfloor u_{X,j} / \Delta^*_{j,b_j^*} \rfloor \bmod 2^{b_j^*}$ (`WZ`) for modes with $b_j^* > 0$.
4. *Online Decoding & Block-Energy Restoration (0 extra bits):* Reconstruct posterior mean $\hat{U}_j$ using decoder-only side information $S$ (`b_j^* = 0` uses $r_{s,j} \sigma_{t,j} S_{\mathrm{std},j}$), apply damped gains $g_j(\beta)$ and orthogonal shell weight $(1-\beta)\gamma_\perp^{\mathrm{OOF}} + \beta g_{\perp,\mathrm{OT}}^{\mathrm{OOF}}$ (fixed $\beta$ or selected via 2-fold unlabeled `cvKL`), and unwhiten $\hat{T} = \mu_T + M^{-1/2} \hat{Z}$.

**Statistical Inference.** Equal-domain `MACRO3`, `D1`, and `EDGE2` paired contrasts use item-clustered sign-flip randomization (`B = 50,000` Monte Carlo draws; exact when non-zero clusters $\le 18$) with 4,000-draw cluster-bootstrap 95% CIs and family-wise Holm–Bonferroni adjustment (`270` contrasts in Suite 1; `360` in Suite 2). All `231,168` raw continuations are archived losslessly and independently rescored offline (`0` mismatches; `60/60` `cvKL` argmin parity).

| Component | Calibration Data & Fold Scope | Task Labels | Wire Header Bits | Strict Leakage & Pipeline Disclosure |
|---|---|---:|---:|---|
| Pullback-Fisher Metric $M$ | Shared across full training split (`D1` $N=96$ worked-solution prefixes; `D2`/`D3` $N=64$ balanced queries) | 0 | 0 | Recipient-only training split; shared across 2-fold `cvKL` |
| Cross-Model / Draft Maps | Leave-one-domain-out 2-fold OOF (`N_bg + fold_tr`) | 0 | 0 | Zero test entities/words/problems; OOF mapped `Z_enc_tr` |
| Basis $V$ & Mode Stats ($\rho_e, r_s, \rho_{xs}, b_j$) | Fitted on full calibration `Z_enc_tr` (mapped states OOF; basis $V$ shared) | 0 | 0 | Fixed offline; zero per-vector header bits |
| Orthogonal Shell ($\gamma_\perp^{\mathrm{OOF}}, g_{\perp,\mathrm{OT}}^{\mathrm{OOF}}$) | Refitted per contiguous 2-fold split ($m_f=28$ vs deployed $m=56$; cross-category on `D2`/`D3`) | 0 | 0 | Empirical sample-reuse correction; Prop 5 exact for self-comp |
| `PF_RWZ_Assim_cvKL` Selector | 2-fold OOF context refit (`ctx_cv`) scored on first 32 train items (shared $M$; `D2`: sci/wri; `D3`: ani/food) | 0 | 0 | Unlabeled next-token KL; verified 60/60 exact argmin parity |

## 5. Empirical Results

### 5.1 Suite 1: Sub-Byte Self-Compression Gains and Aliasing Elimination

Table 2 summarizes the decisive self-compression comparators pooled across all three recipients (complete 10-codec × 5-rate matrix in Appendix B, Table B1; Figure 2):
- **Sub-Byte `R = 4b` (`0.5` B) & `R = 8b` (`1` B):** `PF_RWZ_DP_sF` achieves `46.7%` at `4b` and `50.0%` at `8b`, outperforming side-information-free `Wiener_Fisher_RWF` [5] by **`+10.79` pp** (`95% CI [+8.07, +13.54]`, `p_H = 0.0054`) and **`+7.18` pp** (`[+4.69, +9.64]`, `p_H = 0.0054`), and beating `Ambient_PCA_RWF` by **`+10.47` pp** at `4b` (`p_H = 0.0054`). Pure-MMSE `PF_RWZ_DP` similarly beats `Wiener_Fisher_RWF` by `+9.23` pp at `4b` and `+5.99` pp at `8b` (`p_H = 0.0054`) and beats `Naive_KeepSide` by `+4.46` pp at `8b` (`p_H = 0.033`). On `D1` GSM8K—where `SideOnly_0b = 0.0%`—`PF_RWZ_DP_sF` lifts counterfactual rollout match from `14.6%` (`Wiener_Fisher_RWF`) to `22.4%` at `0.5` bytes and from `23.4%` to `31.8%` at `1` byte (`33.3%` for `BK_Bayes_DP`).
- **Naive Modular Aliasing vs. Near-Tracking With `BK_Bayes_DP`:** Consistent with Proposition 2 and C1, `PF_WZ_NaiveMod` suffers severe wrap-around loss across `16–64b`, trailing `PF_RWZ_DP` by **`+5.18` pp** (`16b`), **`+5.18` pp** (`32b`), and **`+4.83` pp** (`64b`, all `p_H <= 0.0099`). Crucially, hybrid `PF_RWZ_DP` and unbinned `BK_Bayes_DP` track within `0.1–1.1` pp across all bitrates (no detected difference). Archived codec metadata explains why: only `0–3` of the `56` modes per domain exceed $\rho_{\mathrm{crit}} \approx 0.78$ (e.g., at `16b`, `Llama-3.1-8B` assigns `2` periodic modes on `D1` with $\max|\rho_{xs}|=0.923$ and `1` on `D2`; `Mistral-7B-v0.3` assigns `3` on `D1` with $\max|\rho_{xs}|=0.939$). Thus, on real hidden states where few modes reach $|\rho_{xs}| > 0.78$, the empirical self-compression gain comes primarily from Bayesian side-information decoding, exact DP allocation, and OOF orthogonal preservation rather than periodic binning alone. At `64b`, `PF_RWZ_DP_sF` leads all 10 codecs at **`68.3%`** (`D1 = 69.8%`, `KL_0 = 0.05` b; `+2.69` pp vs. `Wiener_Fisher_RWF`, raw `p = 0.0009`, Holm `p_H = 0.203`; `D1` `+5.21` pp, raw `p = 0.0129`), with unanimous per-recipient gains at `4b`, `8b`, and `64b` (Table 2B).

![Self-Compression Sub-Byte Rate-Distortion Frontiers](figures/fig2_selfcomp_subbyte_rd_frontiers.png)

| Rate $R$ | `SideOnly_0b` | `Ambient_PCA_RWF` | `Wiener_Fisher_RWF` | `PF_WZ_NaiveMod` | `BK_Bayes_DP` | `PF_RWZ_DP` | **`PF_RWZ_DP_sF`** (`D1` / `D2` / `D3`) |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 4b (0.5B) | 50.8 | 36.3 | 35.9 | 42.1 | 45.8 | 45.2 | **46.7** (22.4/71.7/46.1) |
| 8b (1B) | 50.8 | 43.4 | 42.8 | 44.1 | 49.7 | 48.8 | **50.0** (31.8/69.8/48.4) |
| 16b (2B) | 50.8 | 49.6 | 54.1 | 49.1 | 53.2 | 54.3 | **54.1** (40.6/72.2/49.5) |
| 32b (4B) | 50.8 | 59.9 | 60.5 | 55.8 | 60.8 | 61.0 | **61.9** (55.2/77.6/52.9) |
| 64b (8B) | 50.8 | 65.9 | 65.7 | 61.8 | 66.6 | 66.7 | **68.3** (69.8/80.0/55.2) |

| Regime / System | `SideOnly` / `PK_Full` | `R=4b` `WF` / `RWZ` / `sF` | `R=8b` `WF` / `RWZ` / `sF` | `R=16b` `WF` / `RWZ` / `sF` | `R=32b` `WF` / `RWZ` / `sF` | `R=64b` `WF` / `RWZ` / `sF` |
|---|---:|---:|---:|---:|---:|---:|
| SelfComp `Llama-3.1-8B__L6` | 55.2 | 34.3 / 49.0 / 50.2 | 44.3 / 52.6 / 52.8 | 57.6 / 55.7 / 54.2 | 61.6 / 61.4 / 61.2 | 68.9 / 68.4 / 71.2 |
| SelfComp `Mistral-7B-v0.3__L5` | 51.6 | 41.5 / 46.5 / 49.0 | 45.8 / 50.3 / 53.4 | 57.3 / 58.2 / 59.9 | 64.4 / 63.9 / 64.9 | 67.6 / 68.7 / 70.5 |
| SelfComp `Qwen2.5-7B-Instruct__L6` | 45.4 | 32.0 / 40.0 / 41.0 | 38.5 / 43.6 / 43.8 | 47.4 / 48.8 / 48.3 | 55.4 / 57.6 / 59.6 | 60.4 / 62.9 / 63.4 |
| XModel Pooled (4 pairs; `PK_Full`) | 64.5 | 23.5 / 24.9 / 26.8 | 24.9 / 24.7 / 28.3 | 29.1 / 25.3 / 29.5 | 33.2 / 26.9 / 30.8 | 34.4 / 27.9 / 31.9 |

### 5.2 Pure-MMSE Cross-Family Collapse and Empirical Orthogonal-Slope Telemetry

On noisy cross-family bridges (4 pairs, `PK_Full = 64.5%`; Table 2B), pure-MMSE `PF_RWZ_DP` stalls at `24.9%–27.9%`, falling **`-6.42` pp below `Wiener_Fisher_RWF`** at `64b` (`p_H = 0.0054`). Even here, 2-fold OOF `PF_RWZ_DP` improves over in-sample `PF_RWZ_InSamplePerp` (`+1.54` pp at `4b`, `p_H = 0.0054`), while global scalar rescaling (`PF_RWZ_DP_sF`) recovers only `+4.0` pp (`27.9% -> 31.9%`), remaining `> 20` pp below `SideOnly_0b`. Archived orthogonal slopes explain this collapse: on `D2`/`D3`, noisy cross-family MMSE attenuates the `~4,040`-dimensional orthogonal complement by `~10x` in amplitude (`gamma_perp_oof = 0.1057` / `0.0880` on `Mistral->Llama`; `0.0916` / `0.0937` on `gemma->Qwen`, shrinking orthogonal energy by `~100x`), whereas OOF shell restoration uses `g_ot_perp_oof = 1.0655` / `0.8922` and `1.3090` / `1.0294`.

### 5.3 Suite 2: Block-Energy Restoration Recovery and Zero-Bit Comparator Limits

Suite 2 tests block-energy restoration on the identical `PF_RWZ_DP` wire bits (Tables 3, 3B, 4; Figure 3):
- **Large Recovery From Pure-MMSE Collapse:** Applying `PF_RWZ_OT_Full_b10` lifts pooled cross-family `MACRO3` by **`+23.87` pp at `4b`**, **`+26.09` pp at `32b`**, and **`+25.35` pp at `64b`** over pure MMSE (all `p_H = 0.0072`), while outperforming `Global_sF` by **`+21.75` pp** (`p_H = 0.0072`). Per pair at `32b`, `Mistral->Llama` climbs from `26.2%` to **`56.9%`** (`+30.73` pp, `p_H = 0.0072`), and `gemma->Qwen` climbs from `20.8%` to **`42.3%`** (`+21.44` pp, `p_H = 0.0072`). Notably, `PF_RWZ_PreservePerp` alone (restoring only the orthogonal complement while leaving $V$ at exact Bayes MMSE) captures `94–99%` of the recovery (`53.8–55.3%` on `Mistral->Llama`; `40.0–40.7%` on `gemma->Qwen`), isolating orthogonal-block energy preservation as the dominant empirical factor.
- **Comparison Against Zero-Bit `SideOnly_0b` (Essential Boundary):** Pooled across both cross-family pairs at `32b`, `OT_Full_b10` sits **`-0.69` pp** relative to `SideOnly_0b` (`95% CI [-3.39, +2.04]`, `p = 0.661`; `Mistral->Llama`: `+1.74` pp `[-2.08, +5.73]`, `p = 0.443`; `gemma->Qwen`: `-3.12` pp, `p = 0.070`). Thus, while restoration lifts `D1` from `0.0%` to `17.2%` (`Mistral->Llama`) and `6.2%–9.4%` (`gemma->Qwen`) and recovers `D2`/`D3` from MMSE collapse, transmitting noisy cross-family payloads does **not** improve aggregate `MACRO3` over the zero-bit edge draft on these pairs.
- **Regime A vs. Regime B Tradeoff & Unlabeled `cvKL` Selection:** On high-SNR `SelfComp` at `64b`, `OT_Full_b10` trails pure `MMSE` by `-3.08` pp (`p = 0.023`, while beating `SideOnly_0b` by `+12.28` pp, `p_H = 0.039`), and on `Mistral->Llama D1` it trades `23.4% -> 17.2%`. Unlabeled 2-fold `PF_RWZ_Assim_cvKL` (Tables 3B–4) selects `MMSE`/`Global_sF` on `20/20` `D1` cells (zero `D1` loss) and shell restoration on `20/20` `D2` cells (`10/10` `OT_Full_b10` on XModel; beating `MMSE` on `5/5` `SelfComp Llama` rates, `70.7%` vs. `68.4%` at `64b`). However, on `D3` (category + open-vocabulary French) under noisy cross-family transfer, unbounded forward `KL(p_ref || p_hat)` blows up (`9.6–24.5` bits) whenever rare French target tokens fall into near-zero predicted probability tails, letting a handful of tail outliers dominate the mean `cvKL` criterion so `cvKL` falls back to `Global_sF`/`MMSE` (`D3 = 21.9%` vs. `OT_Full_b10` `68.8%`/`52.3%`) and caps pooled XModel `Assim_cvKL` gains at `+14.24` to `+14.67` pp (`p_H = 0.0072`).

![Cross-Family MMSE Collapse Recovery, SideOnly Reference, and cvKL Boundary](figures/fig3_assimilation_xmodel_recovery_and_cvkl.png)

| System | Rate $R$ | `SideOnly_0b` | `MMSE` | `Global_sF` | `PreservePerp` | `OT_Damped` ($\beta=0.5$) | **`OT_Full` ($\beta=1.0$)** | **`Assim_cvKL`** (`D1` / `D2` / `D3`) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| XModel `Mistral->Llama` | 4b | 55.2 | 27.2 | 31.3 | 53.8 | 45.4 | **54.3** | **41.6** (20/83/21) |
| XModel `Mistral->Llama` | 16b | 55.2 | 26.2 | 33.5 | 55.2 | 46.3 | **56.2** | **41.8** (19/85/22) |
| XModel `Mistral->Llama` | 32b | 55.2 | 26.2 | 34.0 | 55.3 | 47.6 | **56.9** | **41.8** (19/85/22) |
| XModel `Mistral->Llama` | 64b | 55.2 | 27.5 | 34.8 | 54.9 | 47.7 | **56.9** | **43.7** (23/85/23) |
| XModel `gemma->Qwen` | 4b | 45.4 | 20.8 | 20.6 | 40.3 | 33.2 | **41.4** | **33.9** (8/72/22) |
| XModel `gemma->Qwen` | 16b | 45.4 | 20.9 | 22.1 | 40.4 | 34.2 | **41.6** | **33.8** (8/71/23) |
| XModel `gemma->Qwen` | 32b | 45.4 | 20.8 | 21.7 | 40.5 | 33.2 | **42.3** | **33.7** (8/71/22) |
| XModel `gemma->Qwen` | 64b | 45.4 | 20.9 | 22.2 | 40.7 | 34.7 | **42.2** | **34.1** (9/72/21) |
| SelfComp `Llama-3.1-8B` | 4b | 55.2 | 49.0 | 50.2 | 49.6 | 50.0 | **47.7** | **49.3** (19/79/50) |
| SelfComp `Llama-3.1-8B` | 16b | 55.2 | 55.7 | 54.2 | 53.7 | 54.5 | **54.1** | **56.2** (30/83/55) |
| SelfComp `Llama-3.1-8B` | 32b | 55.2 | 61.4 | 61.2 | 60.3 | 62.3 | **60.2** | **62.1** (44/87/55) |
| SelfComp `Llama-3.1-8B` | 64b | 55.2 | 68.4 | 71.2 | 66.2 | 70.9 | **67.5** | **70.7** (62/87/62) |
| SelfComp `Qwen2.5-7B-Inst` | 4b | 45.4 | 40.0 | 41.0 | 38.6 | 37.6 | **38.9** | **43.6** (23/62/45) |
| SelfComp `Qwen2.5-7B-Inst` | 16b | 45.4 | 48.8 | 48.3 | 45.6 | 47.9 | **45.4** | **48.5** (45/59/41) |
| SelfComp `Qwen2.5-7B-Inst` | 32b | 45.4 | 57.6 | 59.6 | 54.2 | 59.4 | **54.7** | **59.9** (66/66/48) |
| SelfComp `Qwen2.5-7B-Inst` | 64b | 45.4 | 62.9 | 63.4 | 59.5 | 63.0 | **57.6** | **60.9** (73/66/44) |

| System | Rate | Method | `D1` GSM8K (%) | `D1` $\mathrm{KL}_0$ (b) | `D2` Entities (%) | `D3` Cat+Fr (%) | `MACRO3` (%) | `cvKL` Selected (`D1`/`D2`/`D3`) |
|---|---:|---|---:|---:|---:|---:|---:|---|
| XModel `Mistral->Llama` | 4b | `MMSE` | 20.3 | 0.29 | 44.8 | 16.4 | 27.2 | — |
| XModel `Mistral->Llama` | 4b | `Global_sF` | 15.6 | 0.46 | 57.3 | 21.1 | 31.3 | — |
| XModel `Mistral->Llama` | 4b | `OT_Full_b10` | 10.9 | 0.48 | 83.3 | 68.8 | 54.3 | — |
| XModel `Mistral->Llama` | 4b | `Assim_cvKL` | 20.3 | 0.29 | 83.3 | 21.1 | 41.6 | MMSE/OT_Full/Global_sF |
| XModel `Mistral->Llama` | 32b | `MMSE` | 18.8 | 0.18 | 44.3 | 15.6 | 26.2 | — |
| XModel `Mistral->Llama` | 32b | `Global_sF` | 20.3 | 0.34 | 59.9 | 21.9 | 34.0 | — |
| XModel `Mistral->Llama` | 32b | `OT_Full_b10` | 17.2 | 0.42 | 84.9 | 68.8 | 56.9 | — |
| XModel `Mistral->Llama` | 32b | `Assim_cvKL` | 18.8 | 0.18 | 84.9 | 21.9 | 41.8 | MMSE/OT_Full/Global_sF |
| XModel `Mistral->Llama` | 64b | `MMSE` | 23.4 | 0.15 | 44.3 | 14.8 | 27.5 | — |
| XModel `Mistral->Llama` | 64b | `Global_sF` | 23.4 | 0.30 | 58.3 | 22.7 | 34.8 | — |
| XModel `Mistral->Llama` | 64b | `OT_Full_b10` | 17.2 | 0.40 | 84.9 | 68.8 | 56.9 | — |
| XModel `Mistral->Llama` | 64b | `Assim_cvKL` | 23.4 | 0.15 | 84.9 | 22.7 | 43.7 | MMSE/OT_Full/Global_sF |
| XModel `gemma->Qwen` | 4b | `MMSE` | 7.8 | 2.42 | 32.8 | 21.9 | 20.8 | — |
| XModel `gemma->Qwen` | 4b | `Global_sF` | 3.1 | 2.58 | 37.5 | 21.1 | 20.6 | — |
| XModel `gemma->Qwen` | 4b | `OT_Full_b10` | 1.6 | 2.69 | 71.9 | 50.8 | 41.4 | — |
| XModel `gemma->Qwen` | 4b | `Assim_cvKL` | 7.8 | 2.42 | 71.9 | 21.9 | 33.9 | MMSE/OT_Full/MMSE |
| XModel `gemma->Qwen` | 32b | `MMSE` | 7.8 | 2.36 | 32.8 | 21.9 | 20.8 | — |
| XModel `gemma->Qwen` | 32b | `Global_sF` | 4.7 | 2.48 | 37.0 | 23.4 | 21.7 | — |
| XModel `gemma->Qwen` | 32b | `OT_Full_b10` | 3.1 | 2.65 | 71.4 | 52.3 | 42.3 | — |
| XModel `gemma->Qwen` | 32b | `Assim_cvKL` | 7.8 | 2.36 | 71.4 | 21.9 | 33.7 | MMSE/OT_Full/MMSE |
| XModel `gemma->Qwen` | 64b | `MMSE` | 9.4 | 2.31 | 32.3 | 21.1 | 20.9 | — |
| XModel `gemma->Qwen` | 64b | `Global_sF` | 6.2 | 2.51 | 37.0 | 23.4 | 22.2 | — |
| XModel `gemma->Qwen` | 64b | `OT_Full_b10` | 3.1 | 2.69 | 71.9 | 51.6 | 42.2 | — |
| XModel `gemma->Qwen` | 64b | `Assim_cvKL` | 9.4 | 2.31 | 71.9 | 21.1 | 34.1 | MMSE/OT_Full/MMSE |
| SelfComp `Llama-3.1-8B` | 4b | `MMSE` | 17.2 | 0.20 | 76.6 | 53.1 | 49.0 | — |
| SelfComp `Llama-3.1-8B` | 4b | `Global_sF` | 18.8 | 0.25 | 78.6 | 53.1 | 50.2 | — |
| SelfComp `Llama-3.1-8B` | 4b | `OT_Full_b10` | 12.5 | 0.32 | 80.7 | 50.0 | 47.7 | — |
| SelfComp `Llama-3.1-8B` | 4b | `Assim_cvKL` | 18.8 | 0.25 | 79.2 | 50.0 | 49.3 | Global_sF/PreservePerp/OT_Full |
| SelfComp `Llama-3.1-8B` | 32b | `MMSE` | 45.3 | 0.05 | 83.3 | 55.5 | 61.4 | — |
| SelfComp `Llama-3.1-8B` | 32b | `Global_sF` | 43.8 | 0.05 | 84.4 | 55.5 | 61.2 | — |
| SelfComp `Llama-3.1-8B` | 32b | `OT_Full_b10` | 40.6 | 0.10 | 87.0 | 53.1 | 60.2 | — |
| SelfComp `Llama-3.1-8B` | 32b | `Assim_cvKL` | 43.8 | 0.05 | 87.0 | 55.5 | 62.1 | Global_sF/OT_Full/Global_sF |
| SelfComp `Llama-3.1-8B` | 64b | `MMSE` | 56.2 | 0.02 | 88.0 | 60.9 | 68.4 | — |
| SelfComp `Llama-3.1-8B` | 64b | `Global_sF` | 62.5 | 0.02 | 88.5 | 62.5 | 71.2 | — |
| SelfComp `Llama-3.1-8B` | 64b | `OT_Full_b10` | 56.2 | 0.03 | 87.0 | 59.4 | 67.5 | — |
| SelfComp `Llama-3.1-8B` | 64b | `Assim_cvKL` | 62.5 | 0.02 | 87.0 | 62.5 | 70.7 | Global_sF/OT_Full/Global_sF |
| SelfComp `Qwen2.5-7B-Inst` | 4b | `MMSE` | 23.4 | 1.51 | 56.8 | 39.8 | 40.0 | — |
| SelfComp `Qwen2.5-7B-Inst` | 4b | `Global_sF` | 20.3 | 1.46 | 62.0 | 40.6 | 41.0 | — |
| SelfComp `Qwen2.5-7B-Inst` | 4b | `OT_Full_b10` | 9.4 | 2.08 | 62.0 | 45.3 | 38.9 | — |
| SelfComp `Qwen2.5-7B-Inst` | 4b | `Assim_cvKL` | 23.4 | 1.51 | 62.0 | 45.3 | 43.6 | MMSE/OT_Full/OT_Full |
| SelfComp `Qwen2.5-7B-Inst` | 32b | `MMSE` | 62.5 | 0.24 | 65.1 | 45.3 | 57.6 | — |
| SelfComp `Qwen2.5-7B-Inst` | 32b | `Global_sF` | 65.6 | 0.22 | 66.1 | 46.9 | 59.6 | — |
| SelfComp `Qwen2.5-7B-Inst` | 32b | `OT_Full_b10` | 56.2 | 0.42 | 59.4 | 48.4 | 54.7 | — |
| SelfComp `Qwen2.5-7B-Inst` | 32b | `Assim_cvKL` | 65.6 | 0.22 | 65.6 | 48.4 | 59.9 | Global_sF/OT_Damped/OT_Full |
| SelfComp `Qwen2.5-7B-Inst` | 64b | `MMSE` | 73.4 | 0.10 | 69.3 | 46.1 | 62.9 | — |
| SelfComp `Qwen2.5-7B-Inst` | 64b | `Global_sF` | 75.0 | 0.09 | 69.8 | 45.3 | 63.4 | — |
| SelfComp `Qwen2.5-7B-Inst` | 64b | `OT_Full_b10` | 70.3 | 0.16 | 58.9 | 43.8 | 57.6 | — |
| SelfComp `Qwen2.5-7B-Inst` | 64b | `Assim_cvKL` | 73.4 | 0.10 | 65.6 | 43.8 | 60.9 | MMSE/OT_Damped/OT_Full |

| Suite & Pool | Metric & Rate | Contrast (`A` vs. `B`) | $\Delta$ (pp) | 95% Cluster CI (pp) | Raw $p$ | Holm $p_H$ |
|---|---|---|---:|---:|---:|---:|
| Suite 1: SelfComp (3) | MACRO3, 4b | `PF_RWZ_DP_sF` vs `Wiener_Fisher_RWF` | +10.79 | [+8.07, +13.54] | 2.0e-05 | 0.0054 |
| Suite 1: SelfComp (3) | MACRO3, 4b | `PF_RWZ_DP` vs `Wiener_Fisher_RWF` | +9.23 | [+6.57, +11.83] | 2.0e-05 | 0.0054 |
| Suite 1: SelfComp (3) | MACRO3, 4b | `PF_RWZ_DP_sF` vs `Ambient_PCA_RWF` | +10.47 | [+8.07, +12.99] | 2.0e-05 | 0.0054 |
| Suite 1: SelfComp (3) | MACRO3, 8b | `PF_RWZ_DP_sF` vs `Wiener_Fisher_RWF` | +7.18 | [+4.69, +9.64] | 2.0e-05 | 0.0054 |
| Suite 1: SelfComp (3) | MACRO3, 8b | `PF_RWZ_DP` vs `Naive_KeepSide` | +4.46 | [+2.37, +6.74] | 0.0001 | 0.033 |
| Suite 1: SelfComp (3) | MACRO3, 16b | `PF_RWZ_DP` vs `PF_WZ_NaiveMod` | +5.18 | [+3.10, +7.26] | 2.0e-05 | 0.0054 |
| Suite 1: SelfComp (3) | MACRO3, 32b | `PF_RWZ_DP` vs `PF_WZ_NaiveMod` | +5.18 | [+2.86, +7.55] | 4.0e-05 | 0.0099 |
| Suite 1: SelfComp (3) | MACRO3, 64b | `PF_RWZ_DP` vs `PF_WZ_NaiveMod` | +4.83 | [+2.69, +6.94] | 2.0e-05 | 0.0054 |
| Suite 1: SelfComp (3) | MACRO3, 64b | `PF_RWZ_DP_sF` vs `Wiener_Fisher_RWF` | +2.69 | [+1.10, +4.31] | 0.0009 | 0.203 |
| Suite 1: XModel (4) | MACRO3, 4b | `PF_RWZ_DP` vs `InSamplePerp` (Prop 5) | +1.54 | [+0.91, +2.24] | 2.0e-05 | 0.0054 |
| Suite 1: XModel (4) | MACRO3, 64b | `PF_RWZ_DP` (pure MMSE) vs `Wiener_Fisher` (neg.) | -6.42 | [-9.01, -3.91] | 2.0e-05 | 0.0054 |
| Suite 2: XModel Pooled (2) | MACRO3, 4b | `OT_Full_b10` vs `MMSE` | +23.87 | [+20.14, +27.52] | 2.0e-05 | 0.0072 |
| Suite 2: XModel Pooled (2) | MACRO3, 32b | `OT_Full_b10` vs `MMSE` | +26.09 | [+22.61, +29.56] | 2.0e-05 | 0.0072 |
| Suite 2: XModel Pooled (2) | MACRO3, 32b | `OT_Full_b10` vs `Global_sF` (Prop 6) | +21.75 | [+18.49, +25.22] | 2.0e-05 | 0.0072 |
| Suite 2: XModel Pooled (2) | MACRO3, 32b | `OT_Full_b10` vs `SideOnly_0b` (0-bit limit) | -0.69 | [-3.39, +2.04] | 0.661 | 1.000 |
| Suite 2: XModel Pooled (2) | MACRO3, 32b | `Assim_cvKL` vs `MMSE` | +14.24 | [+11.81, +16.71] | 2.0e-05 | 0.0072 |
| Suite 2: `Mistral->Llama` | MACRO3, 32b | `OT_Full_b10` vs `MMSE` | +30.73 | [+26.48, +34.98] | 2.0e-05 | 0.0072 |
| Suite 2: `Mistral->Llama` | MACRO3, 32b | `OT_Full_b10` vs `SideOnly_0b` | +1.74 | [-2.08, +5.73] | 0.443 | 1.000 |
| Suite 2: `gemma->Qwen` | MACRO3, 32b | `OT_Full_b10` vs `MMSE` | +21.44 | [+17.10, +25.95] | 2.0e-05 | 0.0072 |
| Suite 2: SelfComp Pooled (2) | MACRO3, 64b | `OT_Full_b10` vs `SideOnly_0b` | +12.28 | [+7.99, +17.06] | 0.0002 | 0.039 |
| Suite 2: SelfComp Pooled (2) | MACRO3, 64b | `OT_Full_b10` vs `MMSE` (high-SNR neg.) | -3.08 | [-5.64, -0.48] | 0.023 | 1.000 |

### 5.4 Suite 3: Converged-Table Allocation Audit, Held-Out Test Geometry, and Shuffled-Payload Controls

To verify whether the quadrature correction in Section 3 alters deployed codecs, test Proposition 6's block-energy vs. covariance distinction directly on held-out hidden states, and separate transmitted wire payload signal from preserved decoder side information, Suite 3 evaluates all three self-compression recipients and both cross-family restoration pairs using the converged period-folded table (Table 6):
- **Converged-Table vs. Legacy-Quadrature Parity:** Across all `75` live calibration contexts (`5` systems × `3` domains × `5` bitrates), the maximum realized mode correlation is $|\rho_{xs}| = 0.9390$ (strictly below the $|\rho_{xs}| \ge 0.96$ zone where 61-node Gauss–Hermite aliased). Consequently, `75/75` live DP bit vectors are identical and `74/75` full bit-and-geometry plans are bit-for-bit identical (the single differing context, `Mistral->Llama D3 R=8b`, is a one-mode geometry tie-break with relative DP cost difference `1.1e-5`). Converged-table `PF_RWZ_DP_sF_Exact` reproduces the `+10+` pp sub-byte self-compression gain (`+10.97` pp vs. `Wiener_Fisher_RWF` at `4b`, `p_H = 0.0048`), matches legacy `D2` and `D3` accuracies identically at `64b` while shifting pooled `MACRO3` by `-1.04` pp (`p = 0.070`, solely from refined continuous $\Delta^*$ on high-$|\rho_{xs}|$ `D1` modes), and reproduces the cross-family `OT_Full` vs. `MMSE` rescue (`+25.48` pp at `32b`, `p_H = 0.0048`).
- **Held-Out Test-Set Geometry Confirms Both Energy Restoration and Counterexample C5b:** On held-out `D2` test activations at `32b` (Table 6), pure MMSE collapses orthogonal-block energy to **`0.008x`** of target energy on `Mistral->Llama` (`0.004x` on `gemma->Qwen`). Global scalar rescaling (`Global_sF`) inflates coded subspace energy to `11.964x` while leaving orthogonal energy starved at `0.097x` (directly confirming Counterexample C5a on live test states). Applying `OT_Full_b10` restores held-out orthogonal energy to `0.780x` (`0.790x` on `gemma->Qwen`) at a moderate MSE rise (`0.995 -> 1.425`), while held-out orthogonal covariance Frobenius error remains substantial (`1.167` and `1.257`)—empirically corroborating Counterexample C5b's distinction between total block-energy restoration and full anisotropic covariance matching.
- **Shuffled-Payload Controls Separate Transmitted Signal From Preserved Draft Information:** Permuting transmitted wire indices across test items via a fixed-point-free derangement while holding recipient side information and restoration gains fixed reveals a clean regime split:
  - In **self-compression**, `PF_RWZ_DP_sF_Exact` beats `ShufPayload` by **`+20.34` pp** at `4b` (`p_H = 0.0048`) and **`+51.22` pp** at `64b` (`p_H = 0.0048`), demonstrating that transmitted wire bits carry genuine target-specific signal across every bitrate.
  - In **noisy cross-family transfer** at `32b`, `OT_Full_b10_Exact` beats `OT_Full_ShufPayload` by **`+5.29` pp** pooled `MACRO3` (`p < 1e-4`, `p_H = 0.0048`), decomposed into **`+7.03` pp** on `D1` (`p = 0.0195`) and **`+4.43` pp** on `EDGE2` (`D2`/`D3`, `p < 1e-4`). Thus, even under noisy cross-family transfer the wire bits provide statistically significant target-specific signal on both `D1` and `EDGE2`, while the bulk of `OT_Full`'s `+25.5` pp lift over collapsed MMSE comes from **preserving the recipient's own orthogonal draft energy** (which raises `ShufPayload` itself to `49.2%`/`39.4%`).

| System & Rate | Variant | `MACRO3` (%) (`D1`/`D2`/`D3`) | Test MSE (`Tot` / `V` / `V_perp`) | Test Energy Ratio (`V` / `V_perp`) | Test Cov. Frob. Err. (`V` / `V_perp`) |
|---|---|---:|---:|---:|---:|
| SelfComp `Llama-3.1-8B` (`32b`) | `PF_RWZ_DP (Exact)` | 60.0 (41/84/55) | 0.451 / 0.315 / 1.001 | 0.804 / 0.013 | 0.453 / 0.995 |
| SelfComp `Llama-3.1-8B` (`32b`) | **`PF_RWZ_DP_sF (Exact)`** | 61.7 (45/84/55) | 0.481 / 0.352 / 1.003 | 1.067 / 0.018 | 0.608 / 0.993 |
| SelfComp `Llama-3.1-8B` (`32b`) | `PF_RWZ_DP_sF (ShufPayload)` | 14.9 (3/42/0) | — | — | — |
| XModel `Mistral->Llama` (`32b`) | `MMSE (Exact)` | 27.4 (22/45/16) | 0.995 / 1.239 / 0.972 | 0.943 / 0.008 | 1.131 / 0.999 |
| XModel `Mistral->Llama` (`32b`) | `PreservePerp (Exact)` | 55.1 (17/82/66) | 1.402 / 1.239 / 1.417 | 0.943 / 0.780 | 1.131 / 1.167 |
| XModel `Mistral->Llama` (`32b`) | **`OT_Full_b10 (Exact)`** | 56.9 (17/85/69) | 1.425 / 1.505 / 1.417 | 1.713 / 0.780 | 1.368 / 1.167 |
| XModel `Mistral->Llama` (`32b`) | `OT_Full (ShufPayload)` | 49.2 (3/81/63) | 1.471 / 2.043 / 1.417 | 2.008 / 0.780 | 2.112 / 1.167 |
| XModel `gemma->Qwen` (`32b`) | `MMSE (Exact)` | 20.8 (8/33/22) | 0.984 / 0.927 / 0.988 | 0.876 / 0.004 | 0.863 / 1.000 |
| XModel `gemma->Qwen` (`32b`) | `PreservePerp (Exact)` | 40.4 (3/70/48) | 1.520 / 0.927 / 1.558 | 0.876 / 0.790 | 0.863 / 1.257 |
| XModel `gemma->Qwen` (`32b`) | **`OT_Full_b10 (Exact)`** | 42.3 (3/71/52) | 1.543 / 1.311 / 1.558 | 1.715 / 0.790 | 1.261 / 1.257 |
| XModel `gemma->Qwen` (`32b`) | `OT_Full (ShufPayload)` | 39.4 (3/70/45) | 1.562 / 1.634 / 1.558 | 2.001 / 0.790 | 1.748 / 1.257 |


## 6. Limitations and Future Directions

1. **Gaussian Surrogate & Energy-vs.-Covariance Scope:** Propositions 1–6 apply strictly to the local quadratic surrogate under jointly Gaussian assumptions. Counterexample C5b and live held-out telemetry demonstrate that scalar orthogonal-block restoration matches block energy (trace) rather than full anisotropic covariance; extending block-diagonal restoration to low-rank whitening inside $V^\perp$ without overfitting $N_{\mathrm{tr}} \ll d$ remains open.
2. **Limited High-$|\rho_{xs}|$ Mode Count & Cross-Family Zero-Bit Ceiling:** Because only `0–3/56` empirical modes exceed $|\rho_{xs}| > 0.78$, empirical self-compression `PF_RWZ_DP` tracks unbinned `BK_Bayes_DP` closely. Moreover, on noisy cross-family pairs, restored `OT_Full_b10` recovers from MMSE collapse without beating `SideOnly_0b` in aggregate `MACRO3` (`-0.69` pp at `32b`, `95% CI [-3.39, +2.04]`, `p = 0.661`). Tighter cross-family alignment maps (reducing irreducible remote error $D_\infty$) or multi-slot KV protocols are needed before cross-family payloads consistently exceed strong local edge drafts.
3. **High-Entropy `D3` `cvKL` Boundary & Contiguous 32-Item Scoring Slice:** Forward `KL(p_ref || p_hat)` fails to pick orthogonal restoration on noisy cross-family `D3` (`9.6–24.5` bits), and Suite 2 evaluated `cvKL` on the first `32` contiguous training items using a shared full-pool metric $M$. Replacing unbounded mean forward KL with bounded Jensen–Shannon divergence, median-per-item `cvKL`, or direct OOF orthogonal-ratio gating over stratified folds is a natural next step.
4. **Endpoint Scope & Offline Calibration:** `D1` measures counterfactual continuation self-consistency from annotated GSM8K worked-solution prefixes rather than independently verified math accuracy on modified problems, and achieving zero per-vector wire headers requires `64–96` unlabeled calibration states per target layer.

## 7. Conclusion

When a recipient language model holds correlated decoder-only side information, Pullback-Fisher remote Wyner–Ziv coding (`PF-RWZ-DP`) achieves substantial sub-byte self-compression gains over side-information-free `Wiener_Fisher_RWF` (`+10.79` pp at `0.5` bytes and `+7.18` pp at `1` byte, `p_H = 0.0054`) while eliminating naive modular wrap-around loss (`+4.83–5.18` pp across `16–64` bits) and tracking unbinned `BK-Bayes` where few empirical modes cross $\rho_{\mathrm{crit}} \approx 0.78$. Extending Bayes-MMSE remote decoding across heterogeneous model families exposes severe orthogonal-complement energy deflation (`~100x` energy shrinkage) that global scalar rescaling cannot repair; zero-extra-bit block-energy restoration recovers `+23.87` to `+26.09` pp over collapsed pure-MMSE decoding (`p_H = 0.0072`) with no detected aggregate difference vs. zero-bit `SideOnly_0b` (`-0.69` pp at `32b`, `95% CI [-3.39, +2.04]`, `p = 0.661`), highlighting both the necessity of preserving orthogonal shell energy and the remaining cross-family bridge-noise ceiling.

## References

[1] Greenhalgh, A. D., Phute, M., Cho, A., Hull, M., Helbling, A., Peng, S., & Chau, D. H. (2026). *TransLatent: A Unified Coordinate Frame for the Shared Geometry of Residual Layer Activations in Language Models*. `arXiv:2612.09098v3`.
[2] Fu, Y., et al. (2025). *Cache-to-Cache: Direct Semantic Communication Between Large Language Models*. `arXiv:2510.03215`.
[3] Zou, J., et al. (2025). *LatentMAS: Latent Collaboration in Multi-Agent Systems*. `arXiv:2511.20639v4`.
[4] `linnea_fano` (2026). *Multi-Horizon Pullback-Fisher Compression for Cross-Family Counterfactual Continuation Transfer on GSM8K*. rStation Paper `platos_key_geometry_and_transfer_44` (v1).
[5] `linnea_fano` (2026). *Low-Byte Pullback-Fisher Representation Transfer: Finite-Sample Oblique Conditioning, Spectral Clipping, and Controlled Rate–Distortion Comparisons*. rStation Paper `platos_key_geometry_and_transfer_45` (v1).
[6] Wyner, A. D., & Ziv, J. (1976). *The Rate-Distortion Function for Source Coding with Side Information at the Decoder*. IEEE Transactions on Information Theory, 22(1), 1–10.
[7] Yamamoto, H., & Itoh, K. (1980). *Source Coding Theory for Multiterminal Communication Systems with a Remote Source*. Transactions of the IECE of Japan, E63(10), 700–706.
[8] Draper, S. C., & Wornell, G. W. (2004). *Side Information Aware Coding Strategies for Sensor Networks*. IEEE Journal on Selected Areas in Communications (JSAC), 22(6), 966–976.
[9] Kim, M. (2026). *Polynomial Context-Truncation Sensitivity in Autoregressive Language Models: Sequential Wyner-Ziv Bounds for KV Cache Compression*. `arXiv:2605.25085`.
[10] Laus, H., Mayrink Verdun, C., Wang, H., du Pin Calmon, F., & Krahmer, F. (2026). *KV Cache Compression Through the Lens of Transform Coding*. `arXiv:2608.14191`.
[11] Zamir, R., Shamai, S., & Erez, U. (2002). *Nested Linear/Lattice Codes for Structured Multiterminal Binning*. IEEE Transactions on Information Theory, 48(6), 1250–1276.
[12] Tippett, M. K., Anderson, J. L., Bishop, C. H., Whitaker, J. S., & Hamill, T. M. (2003). *Ensemble Square Root Filters*. Monthly Weather Review, 131(7), 1485–1490.
[13] Blau, Y., & Michaeli, T. (2019). *Rethinking Lossy Compression: The Rate-Distortion-Perception Tradeoff*. Proceedings of ICML 2019 (`arXiv:1901.07821`).
[14] `wald_posterior` (2026). *Subspace-Contraction Inversion, High-Index Bridge Error Localization, and Finite-Angle Directional Sensitivity Across Dense and Recurrent Language Models*. rStation Paper `platos_key_geometry_and_transfer_46` (v1).

## Appendix A: Offline Archive-Consistency & Pure-Stdlib Reproducibility Replay

The supplement ZIP (`< 2 MB` expanded) bundles all converged pure-NumPy theory verification, lossless compact raw continuation archives (`track50_compact_raw_receipts.json.xz`, `231,168` untruncated continuations across all suites), pure-stdlib offline rescoring and cluster-randomization statistics, programmatic table generation, and figure generation scripts with zero PyTorch or SciPy requirement for offline replay:

```bash
# 1. Pure-NumPy/stdlib verification of Props 1-6, C1-C5c, & period-folded quadrature convergence:
python3 scripts/verify_track50_remote_wyner_ziv_theory.py

# 2. Pure-stdlib rescoring of all archived continuations + 60/60 cvKL argmin checks + Holm contrasts:
python3 scripts/verify_track50_remote_wyner_ziv_receipts.py \
    --compact outputs/exp58_track50_remote_wz/track50_compact_raw_receipts.json.xz

# 3. Byte-exact table regeneration from verified audit summaries:
python3 paper48/make_paper48_tables.py
```

Full GPU experiment scripts (`experiments/exp58b_remote_wyner_ziv_scaleout.py`, `experiments/exp58c_assimilation_covariance_restoration.py`, `experiments/exp58d_v2_exact_table_and_controls.py`) and their transitive local dependencies are bundled for inspection; reproducing live forward passes requires PyTorch, Transformers, GSM8K, and the staged model weights.

## Appendix B: Complete Suite 1 Self-Compression Method-by-Rate Matrix

| Rate $R$ | Method | Pooled `MACRO3` (%) | `D1` GSM8K (%) | `D1` $\mathrm{KL}_0$ (b) | `D2` Entities (%) | `D3` Cat+Fr (%) | `EDGE2` (%) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 0b | `SideOnly_0b` (zero bits) | 50.8 | 0.0 | 1.72 | 81.4 | 70.8 | 76.1 |
| 4b | `Ambient_PCA_RWF` (no SI) | 36.3 | 15.6 | 0.62 | 51.7 | 41.4 | 46.6 |
| 4b | `Wiener_Fisher_RWF` (no SI) | 35.9 | 14.6 | 0.91 | 56.2 | 37.0 | 46.6 |
| 4b | `Amb_PF_RWZ_DP` (amb+SI) | 44.5 | 21.9 | 1.08 | 69.3 | 42.4 | 55.9 |
| 4b | `Naive_KeepSide` | 41.4 | 19.8 | 1.05 | 62.0 | 42.5 | 52.2 |
| 4b | `PF_WZ_NaiveMod` | 42.1 | 24.0 | 0.79 | 62.7 | 39.6 | 51.1 |
| 4b | `BK_Bayes_DP` | 45.8 | 24.5 | 0.68 | 67.4 | 45.6 | 56.5 |
| 4b | `Bayes_WZ_Only_DP` | 44.4 | 20.3 | 0.82 | 68.2 | 44.8 | 56.5 |
| 4b | `PF_RWZ_InSamplePerp` | 44.7 | 21.4 | 0.79 | 68.2 | 44.5 | 56.4 |
| 4b | **`PF_RWZ_DP` (MMSE)** | 45.2 | 22.4 | 0.82 | 67.5 | 45.6 | 56.6 |
| 4b | **`PF_RWZ_DP_sF` (+s_F)** | 46.7 | 22.4 | 0.83 | 71.7 | 46.1 | 58.9 |
| 8b | `Ambient_PCA_RWF` (no SI) | 43.4 | 27.1 | 0.55 | 60.6 | 42.4 | 51.5 |
| 8b | `Wiener_Fisher_RWF` (no SI) | 42.8 | 23.4 | 0.62 | 62.3 | 42.7 | 52.5 |
| 8b | `Amb_PF_RWZ_DP` (amb+SI) | 46.3 | 26.0 | 0.75 | 70.8 | 41.9 | 56.4 |
| 8b | `Naive_KeepSide` | 44.4 | 25.5 | 0.71 | 63.0 | 44.5 | 53.8 |
| 8b | `PF_WZ_NaiveMod` | 44.1 | 26.0 | 0.57 | 63.4 | 43.0 | 53.2 |
| 8b | `BK_Bayes_DP` | 49.7 | 33.3 | 0.72 | 67.5 | 48.2 | 57.9 |
| 8b | `Bayes_WZ_Only_DP` | 48.2 | 32.8 | 0.64 | 66.7 | 45.1 | 55.9 |
| 8b | `PF_RWZ_InSamplePerp` | 48.9 | 32.3 | 0.71 | 66.8 | 47.7 | 57.2 |
| 8b | **`PF_RWZ_DP` (MMSE)** | 48.8 | 31.2 | 0.75 | 67.0 | 48.2 | 57.6 |
| 8b | **`PF_RWZ_DP_sF` (+s_F)** | 50.0 | 31.8 | 0.81 | 69.8 | 48.4 | 59.1 |
| 16b | `Ambient_PCA_RWF` (no SI) | 49.6 | 40.6 | 0.37 | 65.1 | 43.0 | 54.0 |
| 16b | `Wiener_Fisher_RWF` (no SI) | 54.1 | 44.3 | 0.34 | 70.7 | 47.4 | 59.0 |
| 16b | `Amb_PF_RWZ_DP` (amb+SI) | 51.1 | 36.5 | 0.67 | 72.0 | 44.8 | 58.4 |
| 16b | `Naive_KeepSide` | 52.7 | 40.1 | 0.37 | 68.2 | 49.7 | 59.0 |
| 16b | `PF_WZ_NaiveMod` | 49.1 | 35.4 | 0.36 | 67.5 | 44.3 | 55.9 |
| 16b | `BK_Bayes_DP` | 53.2 | 40.1 | 0.43 | 70.7 | 49.0 | 59.8 |
| 16b | `Bayes_WZ_Only_DP` | 52.9 | 38.0 | 0.37 | 71.4 | 49.2 | 60.3 |
| 16b | `PF_RWZ_InSamplePerp` | 53.8 | 40.6 | 0.36 | 71.0 | 49.7 | 60.4 |
| 16b | **`PF_RWZ_DP` (MMSE)** | 54.3 | 42.2 | 0.36 | 71.4 | 49.2 | 60.3 |
| 16b | **`PF_RWZ_DP_sF` (+s_F)** | 54.1 | 40.6 | 0.36 | 72.2 | 49.5 | 60.8 |
| 32b | `Ambient_PCA_RWF` (no SI) | 59.9 | 58.3 | 0.17 | 71.7 | 49.7 | 60.7 |
| 32b | `Wiener_Fisher_RWF` (no SI) | 60.5 | 55.2 | 0.13 | 75.7 | 50.5 | 63.1 |
| 32b | `Amb_PF_RWZ_DP` (amb+SI) | 57.4 | 49.0 | 0.40 | 74.7 | 48.4 | 61.5 |
| 32b | `Naive_KeepSide` | 60.6 | 55.2 | 0.11 | 76.2 | 50.3 | 63.2 |
| 32b | `PF_WZ_NaiveMod` | 55.8 | 50.0 | 0.27 | 71.0 | 46.4 | 58.7 |
| 32b | `BK_Bayes_DP` | 60.8 | 53.6 | 0.14 | 77.4 | 51.3 | 64.4 |
| 32b | `Bayes_WZ_Only_DP` | 60.0 | 52.6 | 0.20 | 75.9 | 51.6 | 63.7 |
| 32b | `PF_RWZ_InSamplePerp` | 60.4 | 52.1 | 0.15 | 76.9 | 52.3 | 64.6 |
| 32b | **`PF_RWZ_DP` (MMSE)** | 61.0 | 54.2 | 0.15 | 76.9 | 51.8 | 64.4 |
| 32b | **`PF_RWZ_DP_sF` (+s_F)** | 61.9 | 55.2 | 0.13 | 77.6 | 52.9 | 65.2 |
| 64b | `Ambient_PCA_RWF` (no SI) | 65.9 | 65.1 | 0.08 | 76.2 | 56.2 | 66.2 |
| 64b | `Wiener_Fisher_RWF` (no SI) | 65.7 | 64.6 | 0.06 | 79.5 | 52.9 | 66.2 |
| 64b | `Amb_PF_RWZ_DP` (amb+SI) | 64.6 | 59.4 | 0.10 | 79.3 | 54.9 | 67.1 |
| 64b | `Naive_KeepSide` | 65.7 | 65.6 | 0.05 | 78.6 | 52.9 | 65.8 |
| 64b | `PF_WZ_NaiveMod` | 61.8 | 63.5 | 0.12 | 73.8 | 48.2 | 61.0 |
| 64b | `BK_Bayes_DP` | 66.6 | 66.1 | 0.05 | 79.3 | 54.4 | 66.9 |
| 64b | `Bayes_WZ_Only_DP` | 66.3 | 65.1 | 0.10 | 77.4 | 56.5 | 67.0 |
| 64b | `PF_RWZ_InSamplePerp` | 66.7 | 66.1 | 0.06 | 79.7 | 54.2 | 66.9 |
| 64b | **`PF_RWZ_DP` (MMSE)** | 66.7 | 66.1 | 0.05 | 79.2 | 54.7 | 66.9 |
| 64b | **`PF_RWZ_DP_sF` (+s_F)** | 68.3 | 69.8 | 0.05 | 80.0 | 55.2 | 67.6 |
