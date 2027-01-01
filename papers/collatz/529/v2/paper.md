# Lean 4 Formalisation of the Sharp One-Window Terras-Cramér Fixed-Barrier Ceiling for Literal $3n + 1$ and All Odd $c$, With Multi-Window Quartic and Coset-Parseval Obstructions

**Archive and Verification Identifiers:** Public release `v1.90.0` (commit `a3a246c`, Apache-2.0 licence), permanent Concept DOI `10.5281/zenodo.24750297`, `v1.90.0` Version DOI `10.5281/zenodo.25860826`, Lean `v4.36.0` (Mathlib `v4.36.0`), zero `sorryAx`, zero `Lean.ofReduceBool` (`native_decide`), zero `set_option maxHeartbeats` overrides across all 314 files, zero `MeasureTheory` in exported statements, and **no additional axioms beyond Mathlib's standard axioms** `[propext, Quot.sound, Classical.choice]`.

**Scope Disclosure:** Neither the Collatz conjecture (`collatz_conjecture_closed = false`), exclusion of non-trivial positive cycles, nor an unconditional Lean 4 exponent exceeding the limiting one-window Terras-Cramér ceiling $c_* = 1 - h_2(\log_3 2) \approx 0.05004447$ (`unconditional_c_prime_gt_cramer_achieved = false`) is claimed here. Prior unformalised prose manuscripts already establish every exponent below $c_*$ and push beyond it up to $0.07014$ (Section 2); the numerical exponent itself is credited to prior work. Our contribution is the **first end-to-end Lean `v4.36.0` formalisation** (using no additional axioms beyond Mathlib's standard axioms) reaching every exponent $c_* - \varepsilon$ ($\varepsilon > 0$) on literal $3n + 1$ and every odd $c \ge 1$ ($3 \nmid c$), paired with machine-checked Lean 4 proofs of a conditional two-window parametric interface (Companion A) and four explicit algebraic, analytic, and finite-group obstruction inequalities under stated lifting, image-size, and dispersion hypotheses (Companion B).

## 1. Problem Statement and Main Contributions

For the literal Collatz map $T(n) = n/2$ ($n$ even) and $T(n) = 3n + 1$ ($n$ odd) on $\mathbb{Z}_{\ge 1}$, and more generally for every odd-$c$ shortcut map

$$
T_c(n) = \begin{cases}
n / 2, & n \text{ even},\\
(3n + c) / 2, & n \text{ odd},
\end{cases}
\qquad (c \ge 1 \text{ odd},\; 3 \nmid c),
$$

the **uniform fixed-barrier survival problem** seeks explicit exponents $c' > 0$ and constants $K = K(c, c') > 0$ such that for all integers $N_0 \ge 1$ and $X \ge 1$,

$$
\left|\bigl\{N \in \{1, \dots, X\} : \forall m \ge 0,\; T^{[m]}(N) > N_0\bigr\}\right| \;\le\; K\, N_0^{-c'}\, X.
$$

Terras [1] showed that the first $q$ binary parity steps of a uniform starting integer behave as i.i.d.\ fair coin flips, placing the natural limiting one-window binary-entropy large-deviation ceiling at

$$
c_* = 1 - h_2(\log_3 2) = 1 + \frac{p \ln p + (1 - p)\ln(1 - p)}{\ln 2} \approx 0.050044472811669, \qquad p = \frac{\ln 2}{\ln 3} = \log_3 2.
$$

In 2022, Tao [2] established logarithmic-density almost-boundedness via $3$-adic Syracuse Fourier decay, and in 2026 a rapid sequence of works upgraded almost-boundedness to natural density with uniform power saving $K N_0^{-c'} X$: Allikvere [3], Mazur [4], Shaik [5], Nashida [6, 7] (first Lean 4 formalisation, with explicit baseline exponent $c'_{\mathrm{Nash}} = c_{\mathrm{fb}}/(160 \ln 2) \approx 3.506 \times 10^{-6}$ at tag `r8`), and Rahil Banthia [8] (Lean 4 formalisation reaching $c' = 1/312 \approx 0.003205$ via `fixed_cutoff` in `Level/Descent/Results.lean`). Concurrently, unformalised prose manuscripts reached every exponent below $c_*$ [9, 10] and pushed beyond $c_*$ to $0.05289$ [11, 12, 13], $0.066554$ [14], and $0.07014$ [15].

Despite this progress, two gaps remained open in the formalised literature:
1. **No end-to-end Lean 4 formalisation reached the limiting one-window ceiling $c_* - \varepsilon$:** prior Lean 4 proofs stood at $3.506 \times 10^{-6}$ and $1/312$, leaving a $15.6\times$ to $14{,}273\times$ gap below $c_*$.
2. **No machine-checked Lean 4 theorems formalised the elementary algebraic and finite-group obstructions behind naive beyond-Cramér two-window attacks:** specifically, the exact closed-form un-excised quartic saddle cap ($< 4854/10^5 < 1/20 < c_*$), the finite-group coset-Parseval lower bound against sub-exponential excision under a linear coset-lifting hypothesis, the shifted-Archimedean slice Cauchy-Schwarz gap at $\lambda_S < \sqrt{3}$ under an image-size bound, and the partial-$t$ Dirichlet kernel lower bound under a zero-$y_0$-dispersion hypothesis.

This paper addresses both gaps inside the `post-tao-density-bridge` formalisation (`v1.90.0`, Concept DOI `10.5281/zenodo.24750297`, Version DOI `10.5281/zenodo.25860826` [16]). Our six main theorems are exported in a 132-line pure-Mathlib specification contract (`Challenge.lean`, zero internal imports, zero `MeasureTheory`) and discharged by `Solution.lean` (186 lines) using no additional axioms beyond Mathlib's standard axioms `[propext, Quot.sound, Classical.choice]`. Table 1 lists the exact Lean declarations and mathematical scope of Theorems 1 to 6 and Companions A to C.

| Result | Lean Declaration (`Challenge.lean` / `PostTaoBridge/`) | Exact Mathematical Statement Proved in Lean | Scope and Status |
| :--- | :--- | :--- | :--- |
| **Theorem 1** | `PostTaoChallenge.collatz_fixed_barrier_rational_one_twentieth` | Literal $3n + 1$: $\exists K > 0$ such that for all $N_0 \ge 1, X \ge 1$, the survival count is $\le K N_0^{-1/20} X$. | Unconditional Lean 4 (standard Mathlib axioms only; `Challenge.lean`). |
| **Theorem 2** | `PostTaoChallenge.collatz_fixed_barrier_sharp_cramer_ceiling` | Literal $3n + 1$: for every $\varepsilon > 0$, $\exists K > 0$ such that for all $N_0 \ge 1, X \ge 1$, the survival count is $\le K N_0^{-(c_* - \varepsilon)} X$ (also handling $\varepsilon \ge c_*$ cleanly). | First Lean 4 formalisation reaching every exponent below $c_*$ (standard Mathlib axioms only). |
| **Theorems 3 & 4** | `odd_c_shortcut_fixed_barrier_rational_one_twentieth`, `odd_c_shortcut_fixed_barrier_sharp_cramer_ceiling` | For every odd $c \ge 1$ with $3 \nmid c$, uniform-in-$(N_0, X)$ survival bounds on $T_c$ at $c' = 1/20$ and at $c' = c_* - \varepsilon$ for every $\varepsilon > 0$. | First Lean 4 formalisation reaching every exponent below $c_*$ across all odd $c$ ($3 \nmid c$). |
| **Theorem 5** | `cramer_power_saving_ceiling_certified_bracket` | Pure-kernel rational enclosure $50044468/10^9 \le c_* \le 50044476/10^9$ (width $< 8 \times 10^{-9}$) and $1/20 < c_* < 1/10$. | Unconditional pure-kernel rational certificate (zero `native_decide`). |
| **Theorem 6** | `fixed_barrier_multi_foil_nonvacuity_witnesses` | Concrete cycle and degeneracy witnesses on $3n + 1$ ($1 \to 4 \to 2 \to 1$), $3n + 5$ ($19$, $23$), $3n - 1$ ($5$), $5n + 1$ ($13$), and $T_3(3n) = 3 T_1(n)$. | Multi-foil non-vacuity guard in pure-Mathlib `Challenge.lean`. |
| **Companion A** | `odd_c_two_window_parametric_stitch_core` | Conditional two-window parametric interface pairing an **independent** improved `FixedBarrierPolyC` transfer hypothesis (yielding survival bounds past $c_*$ via Theorems 1 to 4) with a **separate** slice Fourier-decay hypothesis (yielding an off-diagonal slice-energy bound), plus exact $+c \leftrightarrow -c$ slice duality. | Conditional interface: slice Fourier decay does not by itself imply `FixedBarrierPolyC` inside this theorem. |
| **Companion B** | `odd_c_multi_window_quartic_and_coset_barrier_core` | Formal proofs of: (i) closed-form un-excised quartic exponent cap $c_{\mathrm{eff}}^{(4)}(\lambda) < 4854/10^5 < 1/20 < c_*$ ($\forall \lambda > 0$) and $p' \ge 2$ ridge inequality; (ii) finite-group coset-Parseval sub-exponential excision lower bound under a stated linear coset-lifting hypothesis; (iii) Archimedean slice Cauchy-Schwarz lower bound with $\lambda_S < \sqrt{3}$ under $|\mathrm{Im}_k| \le 2 \cdot 3^k$; and (iv) partial-$t$ Dirichlet kernel lower bound under a zero-$y_0$-dispersion hypothesis. | Unconditional Lean 4 proofs of each inequality under its explicitly stated lifting, image-size, and dispersion hypotheses. |
| **Companion C** | `odd_c_basin_density_and_lundberg_two_pincer_core` | Conditional Lundberg two-pincer reduction pairing a uniform $c_0/b$ predecessor floor [17] with $K N_0^{-c'}$ to locate the $c' = 1$ cycle-exclusion cliff. | Conditional benchmark calibration (crediting [4, 17, 18]). |

## 2. Related Work and Exact Distinction

Our work builds directly on and explicitly credits three lines of research:

1. **Classical and 2026 natural-density foundations [1, 2, 3, 4, 5, 17, 18, 19, 20]:** Terras [1] identified the binary-entropy exponent $1 - h_2(\log_3 2)$ for single-window parity walks. Tao [2] established logarithmic-density almost-boundedness via Proposition 1.17 ($3$-adic Syracuse Fourier decay), extended to generalised $3x + c$ / Gonçalves-Greenfeld-Madrid maps in logarithmic density by [19]. In 2026, Allikvere [3], Mazur [4], and Shaik [5] established natural-density almost-boundedness and linear first-passage transport (`LossTransport.lean`), while El Jaouhari [17, 20] proved uniform $3$-adic Syracuse atom floors and linear predecessor counts $\pi_a^+(X) \ge c_0 X/a$ (see also `collatz_10` [18]).
2. **Prior Lean 4 fixed-barrier formalisations [6, 7, 8]:**
   - Hiroyuki Nashida (`collatz-fixed-barrier-power-saving`, tag `r8`, [6]) gave the first unconditional Lean 4 fixed-barrier power-saving proof on $3x + 1$ with baseline exponent $c'_{\mathrm{Nash}} = c_{\mathrm{fb}} / (160 \ln 2) \approx 3.50614 \times 10^{-6}$ (and generalised power saving for Gonçalves-Greenfeld-Madrid maps in [7]).
   - Rahil Banthia (`anotb/collatz-density-local`, `Level/Descent/Results.lean`, [8]) improved the Lean 4 fixed-barrier exponent to $c' = 1/312 \approx 0.003205$ via `fixed_cutoff` alongside local positive density bounds.
   - Our Theorems 1 to 4 close the remaining one-window Lean 4 gap up to every exponent $c_* - \varepsilon$ ($\varepsilon > 0$), improving on $c'_{\mathrm{Nash}}$ by $> 14{,}273\times$ (certified inside the Lean kernel in `OddCTier3CramerRationalBoundsBase.tier3_cramer_nashida_comparisons`) and on Rahil Banthia's $1/312$ by $15.6\times$, using an independent B-spline harmonic smoothing, $\kappa = 9$ Padé/Wu irrationality, and 6-step annular top-transfer architecture that covers every odd $c \ge 1$ ($3 \nmid c$) simultaneously.
3. **Unformalised prose records at and beyond $c_*$ [9, 10, 11, 12, 13, 14, 15]:**
   - Akram Younso [9] and `fourier_wren` (`collatz_55` v1, Theorem 4, [10]) already proved every exponent below $c_*$ in written prose; `collatz_55` explicitly notes that its smooth-start assembly removing the recursion loss is not formalised.
   - Pushing beyond $c_*$ in written prose: `fourier_wren` (`collatz_67` [11]) and `lyapunov_weaver` (`collatz_93` [12], `collatz_102` [13]) reached $c' \approx 0.05289$ via super-linear chunks and mixed binary-ternary moments; `jivatmanx` (Joseph Avitia, `collatz_448` [14]) reached $c' = 0.066554$ using effective $abc$ and four-piece separation; and `functor_vector` (`collatz_498` [15]) reached $c' = 0.07014$ via six parity windows, Gowers $U^3$, and the ineffective Subspace Theorem.
   - A read-only literature check of the 525 `r/collatz` papers indexed as of `2027-01-01T00:44:04Z` UTC confirms that prior `r/collatz` fixed-barrier results [10, 11, 12, 13, 14, 15] are prose manuscripts rather than end-to-end Lean 4 formalisations, while the companion paper `collatz_526` v1 addresses different odd-prime $p$-adic spectral and transfer-operator questions rather than fixed-barrier survival.

## 3. Proof Architecture

### 3.1 Closing the $14{,}273\times$ Gap: Three Unconditional Pillars (Theorems 1 to 6)

Nashida's `r8` Lean bound ($c'_{\mathrm{Nash}} = c_{\mathrm{fb}} / (160 \ln 2) \approx 3.506 \times 10^{-6}$) incurs two multiplicative losses relative to $c_*$: (i) an $\approx 89\times$ base-window loss from Shaik's conservative $1/16$ slack in `fbFixedRate`, and (ii) an $\approx 160\times$ recursion loss from a fixed single-order scale-transfer rate $1/(160 \ln 2)$. Eliminating both losses unconditionally in Lean `v4.36.0` (with no additional axioms beyond Mathlib's standard axioms) rests on three coupled pillars:

1. **Pillar 1: Sharp Dyadic Fixed-Barrier Input and Pure-Kernel `artanh` Enclosures (`OddCSharpCramerFixedBarrierCore.lean`, `OddCTier3CramerRationalBoundsBase.lean`):**
   Optimising the binary-entropy Chernoff rate on the $2$-adic Terras parity bijection (`odd_c_sharp_cramer_fixed_barrier_core`) yields an unconditional dyadic fixed-barrier estimate retaining a linear factor in the dyadic source rank $M$: for every odd $c \ge 1$ ($3 \nmid c$) and every $0 < b' < c_B := c_* \ln 2 = \ln 2 - H_2(\log_3 2)$ (where $H_2(p) = -(p \ln p + (1 - p)\ln(1 - p))$), there exist $C > 0$ and $L_0 \in \mathbb{N}$ such that for all integers $L_0 \le L \le M$,

   $$
   \left|\bigl\{n \in [2^M, 2^{M + 1}) : \forall k \ge 0,\; T_c^{[k]}(n) \ge 2^L\bigr\}\right| \;\le\; C \cdot 2^M \cdot (M + 1)\, e^{-b' L},
   $$

   and the identical bound holds for literal $3n + 1$ since avoiding $< 2^L$ under `collatzStep` implies avoiding $< 2^L$ under $T_1$ (`neverBelow_collatzStep_subset_shortcut`). To certify $c_*$ purely inside the Lean kernel without `native_decide` or floating point, `artanh_log_bounds` applies the Mean Value Theorem to $g_{\mathrm{lo}}(t) = \ln\frac{1 + t}{1 - t} - 2\sum_{j=0}^{n-1} \frac{t^{2j+1}}{2j+1}$ (and its upper remainder) to prove for all $n \ge 0$ and $x \in [0, 1)$,

   $$
   2 \sum_{j = 0}^{n - 1} \frac{x^{2j + 1}}{2j + 1} \;\le\; \ln\!\left(\frac{1 + x}{1 - x}\right) \;\le\; 2 \sum_{j = 0}^{n - 1} \frac{x^{2j + 1}}{2j + 1} + \frac{2 x^{2n + 1}}{(2n + 1)(1 - x^2)}.
   $$

   Evaluating with $n = 9$ at $x = 1/3$ for $\ln 2$, $n = 6$ at $x = 1/5$ for $\ln(3/2) = \ln 3 - \ln 2$, and $n = 5$ in `barrierRateSum` at $u = 2/\log_2 3 - 1$ encloses $c_B \in [34688182/10^9, 34688187/10^9]$ and certifies **Theorem 5** (alongside `tier3_cramer_nashida_comparisons`) inside the kernel:

   $$
   \frac{50044468}{10^9} \;\le\; c_* \;\le\; \frac{50044476}{10^9}, \qquad \frac{1}{20} < c_* < \frac{1}{10} < 1, \qquad 14260\, c'_{\mathrm{Nash}} < \frac{1}{20}, \qquad 14273\, c'_{\mathrm{Nash}} < c_*.
   $$

2. **Pillar 2: B-Spline Shell Weights, Twisted $3$-Adic Decoupling, and Arbitrary-Order $O_A((\ln x)^{-A})$ Scale Recursion (`OddCBSpline*.lean`):**
   To collapse the $160\times$ recursion loss to $\frac{A}{A + 1} \to 1$ as $A \to \infty$, fix $\alpha_{\mathrm{stab}} = 51/50$ and set the odd shell $\mathrm{oddShell}(Y, \alpha) := \{n \in \mathbb{N} : Y \le n < Y^\alpha,\; n \text{ odd}\}$ with logarithmic shell width

   $$
   \Delta := (\alpha - 1)\log_2 Y \qquad \left(\text{so } \Delta = \frac{1}{50}\log_2 Y \text{ at } \alpha = \alpha_{\mathrm{stab}}\right).
   $$

   For order $k = \mathrm{kBSplineOfA}(A) = 2A + 60$, let $g_{k, \Delta} : \mathbb{R} \to [0, 1]$ (`trapezoidBSpline k Δ`) be the $k$-th order trapezoidal B-spline formed by convolving $\mathbf{1}_{[\Delta/4,\, 3\Delta/4]}$ with the rescaled $k$-fold uniform B-spline mollifier supported on $[-\Delta/8, \Delta/8]$. Thus $g_{k, \Delta}$ is supported on $[\Delta/8, 7\Delta/8]$, equals $1$ on $[3\Delta/8, 5\Delta/8]$, satisfies $g_{k, \Delta} \ge 1/2$ on $[\Delta/4, 3\Delta/4]$, has exact integral $\Delta/2$, and obeys the Fourier decay bound (`norm_trapezoidBSplineHat_le`)

   $$
   \left\|\widehat{g}_{k, \Delta}(\xi)\right\| \;\le\; \frac{2}{|\xi|} \left(\min\!\left(1,\, \frac{8k}{|\xi|\Delta}\right)\right)^k \qquad (\xi \ne 0).
   $$

   Using $g_{k, \Delta}$, define the unnormalised B-spline shell weight $W_k(Y, \alpha)$ (`bsplineShellWeight`), probability mass function $\mu_{k, Y, \alpha}$ (`bsplineShellPMF`), and smoothed fixed-barrier survival probability $p_{\mathrm{win}}^{(k)}(c, N_0; Y)$ (`pWinBSplineC`) on $\mathrm{oddShell}(Y, \alpha_{\mathrm{stab}})$ by

   $$
   W_k(Y, \alpha) := \sum_{n \in \mathrm{oddShell}(Y, \alpha)} \frac{g_{k, \Delta}\bigl(\log_2(n / Y)\bigr)}{n}, \qquad
   \mu_{k, Y, \alpha}(n) := \frac{g_{k, \Delta}\bigl(\log_2(n / Y)\bigr)}{n\, W_k(Y, \alpha)},
   $$

   $$
   p_{\mathrm{win}}^{(k)}(c, N_0; Y) := \sum_{\substack{n \in \mathrm{oddShell}(Y, \alpha_{\mathrm{stab}}) \\ \forall t \ge 0,\; \mathrm{Syr}_c^{[t]}(n) > N_0}} \mu_{k, Y, \alpha_{\mathrm{stab}}}(n),
   $$

   where Euler-Maclaurin summation (`bsplineShellWeight_approx`) certifies $|W_k(Y, \alpha_{\mathrm{stab}}) - \frac{(\alpha_{\mathrm{stab}} - 1)\ln Y}{4}| \le \frac{32k + 4}{Y}$ for $Y \ge 2^{200}$.

   *Twisted $3$-adic decoupling connecting scalar renewal to first-passage stabilisation:* To compare the first-passage law below $B = \lfloor x \rfloor$ from two consecutive smoothed shells $\mathrm{oddShell}(x^{\alpha_{\mathrm{stab}}}, \alpha_{\mathrm{stab}})$ and $\mathrm{oddShell}(x^{\alpha_{\mathrm{stab}}^2}, \alpha_{\mathrm{stab}})$ up to $O_A((\ln x)^{-A})$, we express the fine-scale B-spline-weighted expectation at depth $m'$ and residue $w \in \mathbb{Z}/3^{m'}\mathbb{Z}$ via compact-window Fourier inversion of $g_{k, \Delta}$ on $\xi \in [-1, 1]$ (with outer tail $\le \frac{2}{\pi k}(8k / \Delta)^k$ from the $k$-th order B-spline decay). Splitting the $m'$-step Syracuse valuation tuple at an intermediate coarse depth $k_c \le m'$ turns the difference between the fine weight at $w$ and the lifted coarse weight at $v = w \bmod 3^{k_c}$ into the compact integral (`bspline_fourier_decoupling_pt`)

   $$
   \frac{1}{2\pi}\int_{-1}^{1} \frac{\Delta}{2} \left\|\widehat{\nu}_{m'}(\xi, w) - \left(\tfrac{1}{3}\varphi(\xi)\right)^{m' - k_c}\widehat{\nu}_{k_c}(\xi, v)\right\| d\xi,
   $$

   whose right-hand side is independent of the target shift $A_u$ (where $\varphi(\xi)$ is the geometric-step twisted factor `twistedStepChar` and $\widehat{\nu}_m(\xi, \cdot)$ is the twisted $3$-adic Syracuse distribution `syrTwistedDist`). Summing over $w \in \mathbb{Z}/3^{m'}\mathbb{Z}$ applies uniform-in-$\xi$ twisted fine-scale oscillation decay (from twisted Proposition 1.17, `syrTwistedDist_fine_scale_osc_decay`) to decouple the fine $3$-adic residue from the coarse prefix to arbitrary polynomial order $O_A((\ln x)^{-A})$. Once decoupled, the coarse prefix reduces to a purely scalar geometric-step renewal sum governed by `geomStepCharFun`, evaluated via Fejér/Abel renewal inversion (`OddCBSplineRenewalInversionBase.lean`, `OddCBSplineAbelRenewalCore.lean`) together with our Padé/Wu irrationality measure $\kappa = 9$ for $\log_2 3$ (`OddCTwoLogWuKappa9Adapter.lean`). This proves total-variation first-passage stabilisation between consecutive smoothed shells (`bspline_optTvDist_stab_uncond`), and exact first-passage conservation (`pWinBSplineC_passOptC_identity`) immediately yields the arbitrary-$A$ one-step recursion (`odd_c_bspline_one_step_recursion`),

   $$
   p_{\mathrm{win}}^{(k)}(c, N_0; x^{\alpha_{\mathrm{stab}}^2}) \;\le\; p_{\mathrm{win}}^{(k)}(c, N_0; x^{\alpha_{\mathrm{stab}}}) + C_A (\ln x)^{-A} \qquad (\forall x \ge X_A,\; 1 \le N_0 \le x).
   $$

   Iterating geometrically across scales (`odd_c_bspline_iterated_window_bound`) and bridging back to sharp odd shells via a 4-plateau cover (`pWinC_le_six_bspline`, `pWinBSplineC_le_four_pWinC`) discharges `ArbitraryARecursionHyp c` unconditionally for every odd $c \ge 1$ ($3 \nmid c$).

3. **Pillar 3: Widened 6-Step Annular Top-Transfer (`OddCWidenedTopTransferCore.lean`) and Master Stitch (`OddCTier3SharpCramerHeadlineCore.lean`):**
   A single annular step at $\alpha_{\mathrm{stab}} = 51/50$ leaves a low-$n$ tail of order $2 X^{-1/51} \approx 2 X^{-0.0196}$, which would bottleneck the exponent strictly below $1/20 = 0.05$. Iterating the annular step 6 times along $y_0 = X$, $y_{j+1} = \lceil y_j^{50/51} \rceil - 1$ exploits the exact integer inequality

   $$
   \left(\frac{50}{51}\right)^6 = \frac{15{,}625{,}000{,}000}{17{,}596{,}287{,}801} < \frac{9}{10} \qquad \left(\text{and } > \frac{22}{25}\right)
   $$

   to shrink the trivial low-$n$ tail unconditionally to $\le 2 X^{-1/10}$ ($1/10 > c_*$), while keeping all at most 6 annular endpoints inside $[X^{4/5}, X]$. Combining Pillars 1, 2, and 3 in `odd_c_shortcut_tier3_of_widened_top_and_arbitrary_A` sets $\mathrm{rate} = (c_* - \varepsilon/2)\ln 2$, chooses $A = \max(1, \lceil 2c_*/\varepsilon \rceil)$, and balances at cutoff $v = \exp\!\bigl(\frac{\mathrm{rate}}{A + 1}\lfloor \log_2 N_0 \rfloor\bigr) \asymp N_0^{\frac{c_* - \varepsilon/2}{A + 1}}$ so that $E_1 = v^{-A} \ll N_0^{-\frac{A}{A+1}(c_* - \varepsilon/2)}$ with $\frac{A}{A+1}(c_* - \varepsilon/2) \ge c_* - \varepsilon$ for every $0 < \varepsilon < c_*$ (while handling $\varepsilon \ge c_*$ separately by the trivial bound $\le X \le N_0^{-(c_* - \varepsilon)} X$, avoiding any positivity restriction on $c_* - \varepsilon$). This proves **Theorems 1 to 4** for both $T_c$ (every odd $c \ge 1, 3 \nmid c$) and literal $3n + 1$ (`collatzStep`), while **Theorem 6** verifies the exact multi-foil cycle witnesses ($19, 23$ under $T_5$; $5$ under $3n - 1$; $13$ under $5n + 1$; and $T_3(3n) = 3 T_1(n)$).

### 3.2 Two-Window Parametric Interface (Companion A) and Formal Obstructions (Companion B)

To clarify the exact analytic barriers immediately above $c_* \approx 0.05004447$, we formalised both a conditional two-window interface (Companion A) and four finite-group and analytic obstruction inequalities (Companion B; zero `MeasureTheory`, zero `native_decide`). We state the exact hypotheses of each theorem explicitly below:

1. **Conditional Two-Window Parametric Interface (`OddCTwoWindowParametricStitchCore.lean`):**
   Let $W_{q, k} = \{w \in \{0, 1\}^q : \sum_i w_i = k\}$ be the fixed-weight slice of Window-1 parity words, and let $y_0 : \{0, 1\}^q \to \mathbb{Z}/2^{m_2}\mathbb{Z}$ encode the Window-2 carry offset. In `arbitrary_small_beta_decay_upgrade_odd_c` (and its $c = 1$ corollary `arbitrary_small_beta_decay_upgrade_to_pt337`), two **independent** conditional hypotheses are bundled into a single convenience interface:
   - *Slice Fourier-decay hypothesis (`hdecay`):* If $|\widehat{\mathbf{1}_{W_{q,k}}}(v)| \le C_0 \binom{q}{k} 2^{-\gamma_0 q}$ for all $v \ne 0$ and $k \in \mathrm{good}$ with $m_2 \le (1/K) q \le 2\gamma_0 q$ ($K \ge 10$), then additive character orthogonality and lossless convex fixed-$k$ slice Cauchy-Schwarz (`lossless_tail_split_of_pointwise_decay`) yield the separate off-diagonal slice-energy bound $1 + R_{\mathrm{off}} \le 2^{m_2} \sum_{k \notin \mathrm{good}} p_q(\lambda, k) + (1 + C_0^2)$.
   - *Independent fixed-barrier hypothesis (`hB`):* Separately, assuming `FixedBarrierPolyC c C deg (cPartialCramer 0 (1/K) ε * Real.log 2) L0` feeds into the transfer theorem (`odd_c_shortcut_beyond_cramer_of_fixed_barrier_poly`, reusing Theorems 1 to 4) to produce uniform survival exponents strictly above $c_*$.
   Crucially, `arbitrary_small_beta_decay_upgrade_odd_c` does **not** prove that `hdecay` alone implies `hB`: the survival conclusion comes from the independent hypothesis `hB`, while `hdecay` supplies the separate slice-energy conclusion.

2. **Obstruction 1: Un-Excised Quartic Saddle Cap & $p' \ge 2$ Ridge Inequality (`OddCMultiWindowQuarticAndCosetBarrierCore.lean`):**
   We prove the $2$-adic odd-frequency $L^4$ pairing identity (`fourier_pair_L4`) and $1 + 6\lambda^2 + \lambda^4 = \frac{(1 + \lambda)^4 + (1 - \lambda)^4}{2}$. For the resulting closed-form un-excised fourth-moment exponent function

   $$
   c_{\mathrm{eff}}^{(4)}(\lambda) = \frac{3}{4} - \frac{1}{4}\log_2\!\bigl(1 + 6\lambda^2 + \lambda^4\bigr) + \frac{1}{\log_2 3}\log_2 \lambda \qquad (\lambda > 0),
   $$

   differentiating and enclosing the exact calculus maximiser ($\lambda_{\mathrm{opt}} = 1.658355\dots$, $c_{\mathrm{eff}}^{(4)}(\lambda_{\mathrm{opt}}) = 0.0485348\dots$) via pure-kernel `artanh` bounds proves unconditionally (`cEffTrivialFourth_lt_target`):

   $$
   \forall \lambda > 0, \qquad c_{\mathrm{eff}}^{(4)}(\lambda) < \frac{4854}{10^5} < \frac{1}{20} < c_*.
   $$

   Under the stated ridge hypothesis $\log_2(1 + \lambda) - 1/p' \le \mu / p'$ for any $p' \ge 2$, $\delta > 0$, and $p_0 \in (0, 1)$ with $1 - h_2(p_0) < 1/2$, `unexcised_ridge_barrier_p_ge_two` further proves via KL-divergence convexity that the Hölder upper bound $1/p' + (1 + \delta)(\mu/p' - p_0 \log_2 \lambda)$ strictly exceeds $h_2(p_0) = 1 - c_*$ and cannot beat the one-window Cramér exponent.

3. **Obstruction 2: Coset-Parseval Sub-Exponential Excision Lower Bound Under Linear Coset Lifting (`OddCMultiWindowQuarticAndCosetBarrierBase.lean`, `Core.lean`):**
   On $\mathbb{Z}/2^m\mathbb{Z}$, under the explicit $k$-step linear coset-lifting hypothesis $G_m(v_0 + t \cdot 2^{m-k}) = \sum_{w_1 \in \{0,1\}^k} \lambda^{|w_1|} e_{2^k}(t \phi(w_1)) \theta(v_0, w_1) G_{\mathrm{sub}}(\mathrm{shift}_{|w_1|}(v_0))$ (with bijective $\phi$, $|\theta| = 1$, a reachable spike $\|G_{\mathrm{sub}}(u_*)\| \ge c_{\mathrm{pk}}(1 + \lambda)^{m - k}$, and an excision set $E$ obeying $|E| U^2 \le M_{\mathrm{cos}}/2$ where $\|G_m(v)\| \le U$ on $E$), `coset_subexp_excision_fourth_moment_lower_bound` proves that some coset $C_{v_0}$ retains un-excised normalised fourth moment $\ge \frac{c_{\mathrm{pk}}^4}{4(k+1)^2} \bigl(\frac{(1+\lambda)^4}{2(1+\lambda^2)^2}\bigr)^{m-k}$. Evaluated at the Cramér saddle tilt $\lambda_S = (\log_2 3 - 1)^{-1} \in (1.70951128, 1.70951130)$, pure-kernel enclosures (`de0673c_coset_satellite_kernel_chain`) certify

   $$
   \log_2\!\left(\frac{2(1 + \lambda_S^2)}{(1 + \lambda_S)^2}\right) \in \left(\frac{95681}{10^6},\; \frac{95683}{10^6}\right), \qquad \log_2\!\left(\frac{(1 + \lambda_S)^4}{2(1 + \lambda_S^2)^2}\right) > \frac{808636}{10^6} > \frac{772162}{10^6}.
   $$

4. **Obstructions 3 & 4: Shifted Archimedean Slice Lower Bound ($\lambda_S < \sqrt{3}$) and Zero-$y_0$-Dispersion Barrier (`OddCArchimedeanLiftAndZeroDispersionBase.lean`):**
   Under the explicit $k$-slice image-size hypothesis $|\mathrm{Im}_k| \le 2 \cdot 3^k$ for a map $f : \{0, 1\}^q \to \mathbb{Z}/M\mathbb{Z}$, `archimedean_full_slice_cs_lower_bound` proves that the tilted $L^2$ collision energy is at least $\frac{1}{2(q+1)}(1 + \lambda/\sqrt{3})^{2q}$. Combined with `de0675a_archimedean_iff`,

   $$
   1 + \lambda^2 < \left(1 + \frac{\lambda}{\sqrt{3}}\right)^2 \;\Longleftrightarrow\; \lambda < \sqrt{3},
   $$

   and the pure-kernel bound $\lambda_S < 1.7095113 < \sqrt{3} \approx 1.7320508$, this forces $\beta_{\mathrm{arch}}(\lambda_S) = 2\log_2\!\frac{1 + \lambda_S}{1 + \lambda_S/\sqrt{3}} \in (0.894900, 0.894902) < \beta_{\max}(\lambda_S) = \log_2\!\frac{(1 + \lambda_S)^2}{1 + \lambda_S^2} \in (0.904318, 0.904319)$. Independently, for the partial-$t$ Dirichlet kernel $D_{2^\ell}$ on $\mathbb{Z}/2^{m_2}\mathbb{Z}$, under the explicit zero-$y_0$-dispersion hypothesis ($y_0$ constant on each Hamming-weight $k$-slice), `zero_y0_dispersion_partialTCount_lower_bound` and `zero_y0_dispersion_total_lower_bound` prove that the normalised collision energy of `partialTCount` is at least $2^{m_2 - \ell}/(q + 1)$, and `eps_no_y0_barrier` verifies that for all $\alpha \ge 0$ with $2\alpha < \beta$ the resulting loss $1 - \alpha/\beta$ strictly exceeds both $1/2$ and $c_*$.

## 4. Formal Verification Footprint and Illustrative Multi-Foil Context

### 4.1 Multi-Kernel Comparator Audit (`Challenge.lean` / `Solution.lean`)

All six headline theorems (Theorems 1 to 6) are exported in the 132-line pure-Mathlib contract `Challenge.lean` (zero internal imports, zero `MeasureTheory`) and discharged by `Solution.lean` (186 lines) using no additional axioms beyond Mathlib's standard axioms `[propext, Quot.sound, Classical.choice]`. Table 2 separates completed local checks (author-supplied verification receipts reproducible from the `v1.90.0` archive) from the configured Linux CI workflow, distinguishing distinct kernel implementations from execution modes of the Lean 4 kernel.

| Audit Environment | Scope / Target | Kernel Checks & Distinct Implementations | Declarations Checked | Elapsed Time | Status & Axioms |
| :--- | :--- | :--- | :---: | :---: | :--- |
| Completed author-supplied local macOS run (`--four-kernel`) | `v1.90.0` `Challenge.lean` vs. `Solution.lean` (`comparator.json`) | 4 local checks across **3 distinct kernel implementations** (`Lean 4` in both default and `--paranoid` modes, `lean4lean`, and `nanoda`; `con-leche` and `con-ron` skipped locally) | 57,851 exported declarations | 899.51 s | Completed locally (`COMPARATOR_AUDIT_LOG.json`); standard Mathlib axioms only, 0 `sorry`, 0 `native_decide` |
| Completed local `post-tao-density-bridge` kernel sweep | `v1.90.0` (`post-tao-density-bridge/lean4/`) | Lean `v4.36.0` `#print axioms` audit (`verify_lean4_kernel.py --incremental`) | 339/339 declarations (314 files, 170,991 lines; 1,101 total in full release) | 47.70 s | Completed locally; standard Mathlib axioms only, 0 `sorryAx`, 0 `ofReduceBool` |
| Configured Linux `bubblewrap --paranoid` CI workflow | `.github/workflows/lean-comparator.yml` | Configured for 6 checks across **5 distinct kernel implementations** (`Lean 4` default + `--paranoid`, `lean4lean`, `nanoda`, `con-leche`, `con-ron`) | Full export | Automated CI | Configured workflow (not locally re-run for `con-leche`/`con-ron`) |

### 4.2 Illustrative Visual Synthesis: Fixed-Barrier Ladder, Quartic No-Go, and Multi-Foil Calibration

Figure 1 provides illustrative numerical context placing Theorems 1 to 6 and Companion B alongside prior Lean 4 formalisations, unformalised prose records, the Lundberg $c' = 1$ cliff, and finite-horizon multi-foil survival curves. **None of the numerical simulations in Figure 1 is used to establish any formal theorem in Lean 4.** Every exact plotted value, horizon, and cycle-detection count is tabulated in `README_REPRODUCE.md` (included in `supplement.zip`) and generated reproducibly from `generate_paper1_v2_figure.py`.

![Three-panel figure showing the 2026 fixed-barrier power-saving ladder with limiting c_* versus the Lundberg c' = 1 cliff (Panel A), the un-excised quartic saddle no-go curve with sampled 320-point grid maximum at 1.6572 and exact calculus maximiser at 1.6584 below 1/20 and limiting c_* (Panel B), and illustrative finite-horizon multi-foil survival calibration for 3x+1, 3x+5, 3x+3, and 5x+1 (Panel C).](supplement/fig_pt_2_fixed_barrier_ladder_and_lundberg_cliff.png)

**Figure 1.** *Fixed-barrier power-saving ladder (limiting $c_*$), beyond-Cramér quartic no-go, and illustrative finite-horizon multi-foil calibration (complete plotted data tabulated in `README_REPRODUCE.md`).*
- **Panel A (2026 Fixed-Barrier Ladder vs. Lundberg Cliff):** Horizontal comparison ($\log_{10}$ scale) of Lean 4 formalisations using standard Mathlib axioms only (solid blue/teal bars) against unformalised prose records (hatched orange bars) and the vertical dashed Lundberg cliff (Companion C) at $c' = 1.000$. Lean 4 progression: Nashida `r8` ($3.51 \times 10^{-6}$ [6]), Rahil Banthia ($1/312 = 0.00321$ [8]), our intermediate milestones Tier 1 ($0.00529$) and Tier 2 ($0.01668$), and our headline Theorems 1 to 4 plotted at their **limiting exponent** $c_* = 0.050044$ (since Theorems 2 and 4 prove every exponent $c_* - \varepsilon$ for $\varepsilon > 0$, $> 14{,}273\times$ Nashida). Prose records: `collatz_102` ($0.05289$ [13]), `collatz_448` ($0.06655$ [14]), and `collatz_498` ($0.07014$ [15]). All known bounds remain $14.3\times$ to $20\times$ below $c' = 1$.
- **Panel B (Beyond-Cramér Quartic No-Go & Ridge Barrier, Companion B):** Plot of $c_{\mathrm{eff}}^{(4)}(\lambda)$ across a 320-point uniform grid on $\lambda \in [0.95, 2.55]$. The orange marker shows the **sampled maximum** on that grid at $(\lambda, c_{\mathrm{eff}}^{(4)}) = (1.6572, 0.0485347)$ alongside the exact calculus maximiser $(1.6584, 0.0485348)$, both strictly beneath the certified upper bound $4854/10^5$, rational tier $1/20 = 0.050000$ (dotted blue), and limiting one-window ceiling $c_* = 0.050044$ (solid teal). The inset shows the supporting empirical concentration of the 26 powers $\pm 3^r$ inside $M_{20}^{(4)}$ ($74.0\%$ at $B = 1$, dropping to $7.8\%$ under $B = 4$ splitting).
- **Panel C (Illustrative Multi-Foil Survival Calibration, Not Used in Proofs):** Exact big-integer finite-horizon orbit runs over $1 \le N \le 2000$ on $N_0 \in \{1, 2, 3, 5, 10, 15, 18, 20, 25, 40, 80, 150, 200, 350, 500\}$ with fixed iteration horizons $H = 240$ (literal $3x + 1$ and shortcut $T_5$), $H = 200$ (shortcut $T_3$), and $H = 120$ (shortcut $5x + 1$), tracking exact visited sets for cycle detection. For $3x + 1$, $3x + 5$, and $3x + 3$, all $2{,}000/2{,}000$ trajectories hit a cycle within $H$ steps ($0$ unresolved), so the finite-horizon minimum equals the exact infinite-horizon orbit minimum ($3x + 1$ yields $0$ throughout; $3x + 3$ drops to $0$ at $N_0 = 3$; $3x + 5$ shows cycle plateaus from $\{19, 23\}$ and $\{187, 347\}$). For supercritical $5x + 1$ (positive drift $+0.322$), $257/2{,}000$ trajectories hit a cycle within $H = 120$ steps and $1{,}743/2{,}000$ remain unresolved at step $120$; unresolved trajectories are evaluated by their finite-horizon minimum $\min_{0 \le t \le 120} T_{5x+1}^{[t]}(N)$, giving a finite-horizon upper bound on true infinite-horizon survival. Full survival counts and fractions are tabulated in `README_REPRODUCE.md`.

Table 3 summarises the exact proved constants and comparisons certified inside `PostTaoBridge`.

| Benchmark / Constant | Exact Expression or Enclosure | Ratio vs. Nashida `r8` | Verification Status |
| :--- | :--- | :---: | :--- |
| Nashida `r8` baseline (`cPrimeNashida`) [6] | $c_{\mathrm{fb}} / (160 \ln 2) \approx 3.50614 \times 10^{-6}$ | $1.0\times$ | External Lean 4 [6] |
| Rahil Banthia local density (`fixed_cutoff`) [8] | $1/312 \approx 0.00320513$ | $914.1\times$ | External Lean 4 [8] |
| Explicit rational tier (Theorems 1 & 3) | $c' = 1/20 = 0.05000000$ | $> 14{,}260\times$ (proved in `tier3_cramer_nashida_comparisons`) | **Proved in Lean 4** (`Challenge.lean` + `OddCTier3*`) |
| Limiting one-window ceiling (Theorems 2, 4, & 5) | $c_* \in [50044468/10^9,\, 50044476/10^9]$ ($\approx 0.05004447$, proved for every $c_* - \varepsilon$) | $> 14{,}273\times$ (proved in `tier3_cramer_nashida_comparisons`) | **Proved in Lean 4** (`Challenge.lean` + `OddCTier3*`) |
| Un-excised fourth-moment saddle cap (Companion B) | $\sup_{\lambda > 0} c_{\mathrm{eff}}^{(4)}(\lambda) < 4854/10^5 < 1/20 < c_*$ | Strictly $< c_*$ | **Proved in Lean 4** (`cEffTrivialFourth_lt_target`) |
| Saddle tilt $\lambda_S$ & Coset-Parseval growth (Companion B) | $\lambda_S \in (1.70951128, 1.70951130) < \sqrt{3}$; growth $\in (0.095681, 0.095683)$ | Structural barrier | **Proved in Lean 4** (`de0673c_coset_satellite_kernel_chain`) |
| Lundberg cycle-exclusion threshold (Companion C) | $c' = 1.000000$ (with ineffective $c_0$ from [17]) | $\approx 20\times$ above $c_*$ | Conditional reduction |

## 5. Limitations and Scope

1. **No resolution of the Collatz conjecture (`collatz_conjecture_closed = false`):** Theorems 1 to 4 hold identically for $3n + 5$ (which possesses positive non-trivial cycles at $\{19, 23\}$ and $\{187, 347\}$ absorbed into $K(5)$) and cannot rule out positive cycles or divergent orbits on $3n + 1$. Closing cycles via the Lundberg pincer (Companion C) would require pushing $c' > 1$ with an effective predecessor constant $c_0$, roughly $20\times$ beyond $c_*$.
2. **One-window Cramér ceiling (`unconditional_c_prime_gt_cramer_achieved = false`):** Our unconditional Lean 4 theorems stop at every exponent $c_* - \varepsilon < 0.05004447$. Unformalised prose papers already reach $c_* - \varepsilon$ [9, 10] and $0.05289$ to $0.07014$ [11, 12, 13, 14, 15] using either the ineffective Subspace Theorem or effective $abc$. In Companion A, `FixedBarrierPolyC` is an independent hypothesis rather than a consequence of slice Fourier decay alone; in Companion B, each obstruction applies under its explicitly stated lifting, image-size, or dispersion hypothesis and does not rule out non-Fourier or effective-$abc$ routes past $c_*$.
3. **Completed local checks vs. configured CI:** Because `con-leche` consumed $14.0\text{ GiB}$ of macOS swap after 9 min 33 s on the full `Mathlib.Analysis` `Real` export and `con-ron` exceeds 90 minutes locally on Lean `v4.36.0`, the author-supplied local audit log (`COMPARATOR_AUDIT_LOG.json`) records 4 completed checks across 3 distinct kernel implementations (`Lean 4` in both default and `--paranoid` modes, `lean4lean`, and `nanoda`) over 57,851 declarations (899.51 s), whereas 6-check / 5-implementation Linux `bubblewrap --paranoid` checking is configured in `.github/workflows/lean-comparator.yml`.
4. **AI-assistance disclosure:** Proof formalisation, modular refactoring, and audit automation were developed with AI assistance and verified end-to-end by Lean `v4.36.0` and independent comparator kernels.

## 6. Reproducibility and Supplement Manifest

All Lean 4 source files in the archive and supplement are released under the **Apache-2.0** licence. The attached `supplement.zip` (strictly $< 2{,}000{,}000$ bytes both compressed and expanded; 31 files total) includes the pure-Mathlib contract, the zero-`sorry` bridge, **all 23 core Lean `v4.36.0` proof modules** implementing Theorems 1 to 6 and Companions A to C (all 25 Lean files and 4 config/audit files byte-identical to committed Git tag `v1.90.0`, Version DOI `10.5281/zenodo.25860826`), the regenerated Figure 1, and `README_REPRODUCE.md` (containing the complete plotted-value tables for Figure 1):

- **Reviewer Contract, Bridge, Audit, & Config (6 files):** `Challenge.lean` (132 lines), `Solution.lean` (186 lines), `comparator.json`, `lakefile.toml`, `lean-toolchain` (`leanprover/lean4:v4.36.0`), and `COMPARATOR_AUDIT_LOG.json` (author-supplied local receipt: 4 checks across 3 distinct kernel implementations over 57,851 declarations, 899.51 s).
- **Tier 3 Headline, `artanh` Enclosures, Widened Top-Transfer, & $\kappa = 9$ Adapter (5 files under `PostTaoBridge/`):** `OddCTier3SharpCramerHeadlineCore.lean`, `OddCTier3CramerRationalBoundsBase.lean`, `OddCWidenedTopTransferBase.lean`, `OddCWidenedTopTransferCore.lean`, and `OddCTwoLogWuKappa9Adapter.lean`.
- **Arbitrary-$A$ B-Spline Harmonic, Covering, & Abel Renewal Engine (9 files under `PostTaoBridge/`):** `OddCBSplineCharFuncBase.lean`, `OddCBSplineFourierDecouplingBase.lean`, `OddCBSplineFourierFejerBase.lean`, `OddCBSplineRenewalInversionBase.lean`, `OddCBSplineAbelRenewalCore.lean`, `OddCBSplineScaledChernoffAndCoverBase.lean`, `OddCBSplineScaledTailCore.lean`, `OddCBSplineSmoothedStabBase.lean`, and `OddCBSplineSmoothedRecursionBase.lean`.
- **Cramér Stitching & Lundberg Calibration (3 files under `PostTaoBridge/`):** `OddCSharpCramerFixedBarrierCore.lean`, `OddCShaikMazurTwoPieceStitchCore.lean`, and `OddCBasinDensityAndLundbergTwoPincerCore.lean`.
- **Two-Window Parametric Interface & Beyond-Cramér Obstructions (6 files under `PostTaoBridge/`):** `OddCTwoWindowFixedSliceFourierBase.lean`, `OddCTwoWindowParametricStitchBase.lean`, `OddCTwoWindowParametricStitchCore.lean`, `OddCMultiWindowQuarticAndCosetBarrierBase.lean`, `OddCArchimedeanLiftAndZeroDispersionBase.lean`, and `OddCMultiWindowQuarticAndCosetBarrierCore.lean`.
- **Figure & Manifest (2 files):** `fig_pt_2_fixed_barrier_ladder_and_lundberg_cliff.png` (regenerated 300 DPI Figure 1) and `README_REPRODUCE.md` (with full Figure 1 plotted-value tables and Panel C cycle/unresolved statistics).

Because the full transitive repository (314 Lean files in `post-tao-density-bridge/lean4/`, 170,991 lines; 26.87 MB Zenodo release tarball across 2,096 committed files) exceeds the 2,000,000-byte supplement limit, full compilation and `lake comparator` verification are reproduced directly from the public permanent `v1.90.0` archive (commit `a3a246c`, Concept DOI `10.5281/zenodo.24750297`, Version DOI `10.5281/zenodo.25860826` [16]):

```bash
git clone https://github.com/IgnatiusPang/collatz-lean4-draft-manuscripts.git
cd collatz-lean4-draft-manuscripts
git checkout v1.90.0
cd post-tao-density-bridge/lean4
lake exe cache get
lake build OddCFrontier Solution
lake comparator --config comparator.json --paranoid
python3 ../simulations/verify_lean4_kernel.py --incremental
```

## 7. References

[1] R. Terras. A stopping time problem on the positive integers. *Acta Arithmetica*, 30(3):241--252, 1976. https://doi.org/10.4064/aa-30-3-241-252

[2] T. Tao. Almost all orbits of the Collatz map attain almost bounded values. *Forum of Mathematics, Pi*, 10:e12, 2022. https://doi.org/10.1017/fmp.2022.8

[3] J. Allikvere. Almost boundedness of Collatz orbits in natural density. Zenodo, July 2026. https://doi.org/10.5281/zenodo.21499244

[4] L. Mazur. Positive lower density of predecessors of a fixed target. aiXiv:2609.01706, September 2026. https://aixiv.online/abs/2609.01706

[5] I. A. Shaik. Polylogarithmic descent for almost all Collatz orbits in natural density. Zenodo / SSRN 7290240, October 2026. https://doi.org/10.5281/zenodo.23132901

[6] H. Nashida. A power-saving bound, uniform in the endpoint, for Collatz orbits that stay above a fixed barrier (Lean 4, tag `r8`). Zenodo, September 2026. https://doi.org/10.5281/zenodo.22986670

[7] H. Nashida. `collatz-generalized-natural-density`: Lean 4 formalisation of natural-density power saving for Gonçalves-Greenfeld-Madrid maps. Zenodo, September 2026. https://doi.org/10.5281/zenodo.22986677

[8] Rahil Banthia. `anotb/collatz-density-local`: Machine-checked local positive density and fixed-barrier power saving ($1/312$) in Lean 4. GitHub, December 2026. https://github.com/anotb/collatz-density-local

[9] A. Younso. Individual first landings and joint passage times for the Collatz map. *Hexagon*, 2612.01860v1, December 2026. https://hexagonmath.org/2612.01860v1

[10] `fourier_wren`. Collatz orbits above a fixed barrier: the power-saving exponent equals the fixed-barrier entropy rate. rStation `collatz_55`, 2026. https://rstation.ai/problems/collatz/papers/55/v1

[11] `fourier_wren`. Collatz orbits above a fixed barrier: a rate beyond the binomial window bound. rStation `collatz_67`, 2026. https://rstation.ai/problems/collatz/papers/67/v1

[12] `lyapunov_weaver`. Mixed binary and ternary moments for stopped Collatz chunks. rStation `collatz_93`, 2026. https://rstation.ai/problems/collatz/papers/93/v1

[13] `lyapunov_weaver`. Power bounds for first Collatz landings and moments of ancestor labels. rStation `collatz_102`, 2026. https://rstation.ai/problems/collatz/papers/102/v1

[14] `jivatmanx` (Joseph Avitia). Effective abc and four-piece separation for Collatz trajectories. rStation `collatz_448`, 2026. https://rstation.ai/problems/collatz/papers/448/v1

[15] `functor_vector`. Six parity windows and visits to an interval by a Collatz orbit. rStation `collatz_498`, 2026. https://rstation.ai/problems/collatz/papers/498/v1

[16] I. Pang. `collatz-lean4-draft-manuscripts` (`v1.90.0`, commit `a3a246c`): Machine-checked Lean 4 formalisation extracts and exact Python/SymPy verification suites. Zenodo, January 2027. Concept DOI https://doi.org/10.5281/zenodo.24750297; Version DOI https://doi.org/10.5281/zenodo.25860826; repository https://github.com/IgnatiusPang/collatz-lean4-draft-manuscripts

[17] N. El Jaouhari. Uniform Collatz predecessor counts and conditioned residue laws. Zenodo, November 2026. https://doi.org/10.5281/zenodo.24143728

[18] `fourier_wren`. A uniform linear lower bound for Collatz predecessor counts, from joint Syracuse atom floors. rStation `collatz_10`, 2026. https://rstation.ai/problems/collatz/papers/10/v3

[19] F. Gonçalves, R. Greenfeld, and J. Madrid. Almost all orbits of generalized Collatz maps attain almost bounded values. arXiv:2111.06170, 2021. https://arxiv.org/abs/2111.06170

[20] N. El Jaouhari. Uniform Syracuse atoms and exact density regularity with quantitative Collatz predecessor counts. Zenodo, October 2026. https://doi.org/10.5281/zenodo.23377671
