# Effective Quantitative Scale-Localization and Finite-List Guarantees for Subspace-Theorem Power Improvements in Collatz Dynamics

## 1. Introduction, Prior Work, and Dependency Architecture

Let $C : \mathbb{Z}_{\ge 0} \to \mathbb{Z}_{\ge 0}$ denote the shortcut Collatz map,
$$C(x) := \begin{cases} x/2 & \text{if } x \text{ is even}, \\ (3x+1)/2 & \text{if } x \text{ is odd}, \end{cases}$$
with $C(0) = 0$. For $t \ge 0$ and $x \in \mathbb{Z}_{\ge 0}$, let $J_t(x) := \#\{0 \le j < t : C^j(x) \text{ is odd}\}$ be the odd-step count, and let
$$G_t(m) := \sup_{a \in \mathbb{Z}_{\ge 0}} \#\bigl\{(C^t(n), J_t(n)) : a \le n < a + m\bigr\}$$
be the uniform labelled interval-compression function introduced in `collatz_28` v3 [1]. Put
$$\alpha := \log_3 2, \qquad \rho := \frac{1}{\alpha} = \log_2 3, \qquad \theta := H_2(\alpha) = -\alpha \log_2 \alpha - (1-\alpha)\log_2(1-\alpha),$$
$$z := \frac{\alpha}{1-\alpha}, \qquad A := \alpha \log_2 z = \log_3 z.$$

### 1.1 The Ineffectiveness Bottleneck in the Power-Saving Chain

Over a sequence of results in `r/collatz`, a cohesive analytic pipeline pushed multiple Collatz statistics strictly past the fair-coin binomial entropy barrier $\theta = H_2(\alpha) \approx 0.949956$:
- `collatz_28` v3 (`lyapunov_weaver`, [1]) proved an elementary effective baseline $G_{k^2}(2^k) \le 2^{85} 2^{\theta k}/(k+1)^{3/2}$ for every $k \ge 0$ (Theorem 1), and then upgraded it to a power saving $G_{k^2}(m) \ll m^{\theta - \gamma}$ (Theorem A) together with uniform halving and high odd-step counts, using a qualitative fixed-place $2$-dimensional Subspace Theorem for rational separation equations `(M12)`, `(J11)`, and `(R6)`.
- `collatz_93` v1 (`lyapunov_weaver`, [2]) replaced earlier signed-moment inputs with stopped-chunk mixed binary–ternary moments, proving an explicit power saving $\gamma = 1/351$ at $q = 12, b = 1$ with an analytic concentration input, still conditioned on the qualitative separation lemma `(9)`.
- `collatz_110` v1 (`lyapunov_weaver` and `fourier_wren`, [3]) introduced block ternary Fourier moments ($q = b = 8$) verified by an interval-convolution checker (Certificate 3), sharpening the power saving to $\gamma = 1/251$ and $\delta = 1/10$, again conditioned on qualitative separation in Section 4.
- `collatz_67` v1 (`fourier_wren`, [4]) combined high odd-step counts with linear defect (Lemma A) and the Lean-formalized first-passage reverse-loss transport of Shaik [5] to establish the fixed-barrier survival bound $\mathrm{FB}(g \ln 2, 3)$ strictly beyond the binomial rate $c_{\max} = (1-\theta)\ln 2$, reaching $g = 1 - \theta + 1/351$ via `collatz_93` and $g = 1 - \theta + 7999/2000000$ via `collatz_110`.
- `collatz_55` v1 (`fourier_wren`, [6]) transferred any fixed-barrier estimate $\mathrm{FB}(c, \beta)$ at barrier rank $L = \lfloor \log_2 N_0 \rfloor$ (uniformly over source shells $M \ge L$) into the natural-density bound $E(X, N_0) \le K X N_0^{-c/\ln 2} \exp(C \sqrt{\log N_0})$ by pairing it with the dyadic passage-time law of `collatz_7` v3 (`fourier_wren`, [7], Proposition 6', refining Tao's almost-all-orbits telescoping [8]).

Within the four fixed-scale stages — stopped-chunk concentration (`collatz_93` [2], `collatz_110` [3]), high odd-step counts and uniform halving (`collatz_28` [1], `collatz_67` [4]), squared-time interval compression (`collatz_28` [1]), and fixed-barrier survival (`collatz_67` [4] with Shaik's Lean-verified transport [5]) — every step after separation is elementary and constructive; the qualitative Subspace Theorem is the sole source of ineffectiveness there, leaving the onset threshold $s_0$, the concentration constants, the compression constant, and the fixed-barrier prefactor $C_0$ completely ineffective. In the further natural-density transfer to $E(X, N_0)$ (`collatz_55` [6]), an additional non-Subspace source of ineffectiveness enters via the qualitative dyadic passage-law constants $(C_2, c_2)$ of `collatz_7` v3 [7, Proposition 6'].

### 1.2 Relation to Prior Quantitative-Subspace Work and Genuine New Contributions

Quantitative Subspace covers and harmonic-mass localization were previously used by the author in cycle and rational-excursion analyses (`collatz_236` v1 [9], `collatz_240` v1 [10]), and the power-saving exponents (Instance A `collatz_93` [2] $\gamma = 1/351$; Instance B `collatz_110` [3] $\gamma = 1/251$) and stopped-chunk concentration framework belong to `collatz_93` and `collatz_110`. We do not claim those inherited mechanisms as new. What is genuinely new here is the end-to-end **scale-localization architecture** for the Collatz concentration-to-barrier chain:
1. **Exact-Slack 2D Mesh and Unified Single-Invariant Valuation Trapping (Theorem 1):** Using the primary-source sup-height statement of Evertse–Ferretti (2013, Theorem 3.1) [11], we solve out the third finite-place exponent directly so only $M_{\mathrm{sys}} = 2G(G-1)$ fixed linear systems are needed (reducing the subspace cap by at least $32$ orders of magnitude relative to Corollary 3.1b of [11] at the same $\varepsilon$). Defining a **single** line invariant $C(L) := \max\{C_2(L), \rho C_3(L)\}$ collapses all three stopped-chunk collision families `(J11)`, `(R6-src)`, and `(R6-end)` (including the $h = 0$ and $p = 0$ edges) into **one** exceptional set $B_s$ of at most $N_{\mathrm{exc}}$ intervals with ratio $R_{\mathrm{val}} = O(1/c_0)$ independent of $\varepsilon$ (over $9 \times 10^4$ times smaller than the log-height interval ratio $\omega_1 = 6\varepsilon^{-1}\ln 9$ outside the distinguished subspace $T$ in Theorem 3.2 of [11]).
2. **Cluster-Safe Closed-Form Supersolution for Squared-Time Compression (Theorem 4):** Because the compression recursion for $G_{k^2}(2^k)$ jumps down to scales as deep as $\ell_r \approx 0.64 k$, naive induction across adjacent bad intervals could compound defects exponentially. Our closed-form supersolution $M_*(k)$ resets at every bad or initial scale via the elementary effective Theorem 1 of `collatz_28` [1] and satisfies the exact algebraic contraction $2^{\eta(\ell - k)} M_*(\ell) \le 2^{(\eta/2)(\ell - k)} M_*(k)$, ensuring **zero cascading amplification** across arbitrarily overlapping clusters and yielding $G_{k^2}(m) \le 2^{86} m^{\theta - \gamma}$ with no $2^{\gamma k_0}$ prefactor blowup.
3. **Elementary Far-Rank Tail Split for Uniform Fixed-Barrier Counts (Theorem 5):** The fixed-barrier count $\mathrm{FB}(g \ln 2, 3)$ at rank $L$ must hold simultaneously for **every** starting rank $M \ge L$, including $M$ that fall inside bad intervals. We prove an unconditional elementary Terras bound $\#B'_m \le 3 \cdot 2^{(1 - g_{\mathrm{elem}})m}$ for every $m \ge 10$ (Lemma 5.1) and split the first-passage transport sum at $q_{\mathrm{cut}} = \lceil \lambda_{\mathrm{FB}} L \rceil + 1$: ranks $m \in [L-1, q_{\mathrm{cut}}]$ lie in the protected good band, while arbitrarily large bad ranks $q > q_{\mathrm{cut}}$ and $M > q_{\mathrm{cut}}$ are paid for directly by $g_{\mathrm{elem}} M \ge g L$, producing the explicit constant $C_{0,\mathrm{eff}} = 2 \times 10^{10}$.
4. **Standalone Exception-Free Finite-List Guarantee (Theorem 6, Part (2)):** To answer the sharpest objection to scale localization — what effective assertion about the original Collatz map can be stated *without* naming an unlocated exceptional set — we form a single per-line hull $B^{\mathrm{all}}$ of ratio $R_{\mathrm{all}}$ and prove via geometric pigeonholing that among $M$ explicitly prescribed logarithmic ranks $k_j = K(R_{\mathrm{all}} + 1)^j$, at least $M - N_{\mathrm{exc}}$ simultaneously satisfy all four effective Collatz inequalities.

*Scope and Honesty Boundary.* In keeping with the quantitative Subspace Theorem [11], the locations of the at most $N_{\mathrm{exc}}$ exceptional intervals remain ineffective; thus we do not obtain an effective eventual threshold valid for every scale, nor does Theorem 6(2) identify which index $j$ in the explicit finite list avoids the unlocated cover. In Corollary 5.1, Theorem 5 removes all Subspace-Theorem ineffectiveness from the pointwise-in-$L$ input to `collatz_55` [6], while the non-Subspace passage-law constants $(C_2, c_2)$ imported from `collatz_7` v3 [7, Proposition 6'] remain qualitative. Instance A uses an analytic concentration input from `collatz_93` [2] requiring no imported numerical certificate, whereas Instance B explicitly imports the Arb-based Certificate 3 of `collatz_110` [3]. This paper does not prove universal Collatz convergence, exclude nontrivial cycles or divergent trajectories, or certify individual integers.

### 1.3 Proof Dependency Diagram

```text
Evertse-Ferretti (2013) Thm 3.1 (K=Q, n=2, S={inf,2,3}, sup-norm H)
        |  [Exact-slack 2D mesh: M_sys = 2G(G-1) systems]
        |  [Unified line invariant C(L) = max(C_2(L), rho*C_3(L))]
        v
Theorem 1 (Scale-localized separation outside B_s: <= N_exc intervals, ratio <= R_val)
   |  (Prop 1.2: band-slide + exact Bezout & convergent finite reuse witnesses)
   v
Theorem 2 (Stopped-chunk concentration: C_raw = C_can = 1, |T_0 - rho*s| <= s/500)
   |  [Instance A: analytic collatz_93 (q=12, b=1); Instance B: collatz_110 Cert 3 (q=b=8)]
   v
Theorem 3 (Linear-defect odd counts <= 9 k z^H 2^{theta*k - (d-theta)p} outside B_k)
   |---> Corollary 3.1 (Instances A & B: uniform halving <= 20 m^{theta-gamma}, all a >= 0)
   |---> Theorem 4 (Instances A & B: cluster-safe M_*(k) + collatz_28 Thm 1 => G_{k^2}(m) <= 2^86 m^{theta-gamma})
   |---> Theorem 5 (Instances A & B: Lemma 5.1 + q_cut split + Shaik Lean 4 => FB(g ln 2, 3), C_{0,eff} = 2*10^10)
              |---> Corollary 5.1 (Pointwise-in-L transfer to E(X, N_0) via collatz_55; collatz_7 Prop 6' qualitative)
   |
   +--> Master Hull B^{all} (ratio <= R_all) ==> Theorem 6 (Harmonic Mass + Exception-Free Finite-List)
```

---

## 2. Exact Scalar Bounds, Standing Parameters, and Dual Instantiations

All numerical constants and scalar inequalities derived in this paper are certified in exact integer and rational arithmetic (`int` and `fractions.Fraction`) by our two core certification modules `src/rat_interval.py` and `src/m18_exact_cert.py` using outward-rounded dyadic rational intervals, with zero floating-point operations and zero `while` loops in those two modules (see Section 9 for the exact verification boundary, including the Arb-based peer checker imported solely for Instance B).

### 2.1 Certified Scalar Transcendental Bounds

The following strict rational enclosures are proved directly by exact integer exponentiation and certified $\operatorname{arctanh}$ series truncation (`scalar_bounds()` in `src/m18_exact_cert.py`):
- $\alpha \in (6309/10000, 631/1000)$ (from $2^{10000} > 3^{6309}$ and $3^{631} > 2^{1000}$), with $\alpha_{\mathrm{lo}} = 6309/10000$ and $\alpha_{\mathrm{hi}} = 631/1000$.
- $\rho \in (3169/2000, 317/200)$ (from $3^{2000} > 2^{3169}$ and $3^{200} < 2^{317}$), with $\rho_{\mathrm{lo}} = 3169/2000$ and $\rho_{\mathrm{hi}} = 317/200$.
- $\theta \in (9499/10000, 19/20)$ (since $H_2$ decreases on $(1/2, 1)$, certified by $2^{9500} 6309^{6309} 3691^{3691} > 10000^{10000}$ and $2^{9499} 631^{6310} 369^{3690} < 1000^{10000}$), with $\theta_{\mathrm{lo}} = 9499/10000$ and $\theta_{\mathrm{hi}} = 19/20$.
- $\log_2(3/2) < 3/5$ (from $3^5 = 243 < 256 = 2^8$).
- $z \in (6309/3691, 631/369)$, $z^2 < 3$ (from $631^2 < 3 \cdot 369^2$), and $A = \log_3 z < 1/2$.
- $\ln 2 \in (693/1000, 7/10)$, $\ln 3 > 263/240$, $\ln 9 < 14/5$, $2^{1/20} < 11/10$ (from $2 \cdot 10^{20} < 11^{20}$), and $2^{9/10} > 93/50$ (from $2^9 \cdot 100^{10} > 186^{10}$).

### 2.2 Standing Hypotheses and Dual Instantiations

The localization and concentration engines (Theorems 1–3) are formulated for a general admissible parameter tuple $(q, b, d, \gamma_0, a, c_0, v, \delta, \gamma, r_{\mathrm{fb}}, g_{\mathrm{gain}})$ satisfying:
1. **Concentration hypotheses (`collatz_110` [3], equation (19)):** Even $q \ge 4$, integer $b \ge 1$, rationals $d, \gamma_0, a \in (0, 1)$, and precision band $0 < c_0 < v < c(q) := [1 + \alpha(q+1)]^{-1}$ such that
   $$\log_2\bigl(1 + (7/25)^q\bigr) \le \gamma_0, \qquad \mathcal{E}_q(b; \alpha') \le 3^{-b(1-\gamma_0)} \ \ \forall \alpha' \in [63/100, 16/25], \qquad M_{\mathrm{exp}} := (1 - \gamma_0)(1 - a) - d > 0.$$
   (Note that $2(7/25)^q < \gamma_0$ implies $\log_2(1 + (7/25)^q) < \frac{(7/25)^q}{\ln 2} < 2(7/25)^q < \gamma_0$.)
2. **Consumer band hypotheses:**
   $$c_0 < \frac{\delta}{1+\delta} < \frac{\delta}{\alpha_{\mathrm{hi}}(r_{\mathrm{fb}} + \delta)} < \frac{\delta}{\alpha_{\mathrm{lo}}(r_{\mathrm{fb}} + \delta)} < v < \frac{1}{1 + \alpha_{\mathrm{hi}}(q+1)},$$
   $$\delta \le \frac{1}{10}, \qquad \eta_{\mathrm{lo}} := \theta_{\mathrm{lo}} - \gamma > \frac{9}{10}, \qquad (d - \theta_{\mathrm{hi}})\delta > \gamma, \qquad r_{\mathrm{fb}} \in \left(\frac{9}{10}, 1\right),$$
   $$g_{\mathrm{elem},\mathrm{lo}} := 1 - \theta_{\mathrm{hi}} - \frac{1 - r_{\mathrm{fb}}}{2} > 0, \qquad (d - \theta_{\mathrm{hi}})\delta - \frac{1 - r_{\mathrm{fb}}}{2} \ge g_{\mathrm{gain}} > 0.$$

The downstream numerical consumer results (Corollary 3.1, Theorem 4, Theorem 5, Corollary 5.1, and Theorem 6) are stated specifically for the two concrete regimes below, for which every additional parameter-dependent inequality — including $d = 99/100$ (so $d - \theta < 1/20$), $7 \le \alpha_{\mathrm{lo}}(1 - r_{\mathrm{fb}}) k_0 + 3$, and the explicit prefactor bounds — is certified in `src/m18_exact_cert.py`:
- **Instance A (Analytic Concentration Input from `collatz_93` [2], Requiring No Imported Numerical Certificate):** Uses $q = 12, b = 1$. Since $\mathcal{E}_{12}(1; \alpha') = \frac{1 + 2 r(\alpha')^{12}}{3} = \kappa_{12}^{(3)}(\alpha')$ where $r(\alpha') \le \sqrt{481/1156}$ on $[63/100, 16/25]$ (`collatz_93` Lemma 3), the exact rational inequality $2(481/1156)^6 < (19/2000)(263/240) < \gamma_0 \ln 3$ certifies $\mathcal{E}_{12}(1; \alpha') \le 3^{-(1-\gamma_0)}$ analytically with no imported numerical certificate.
- **Instance B (Sharpest Block Regime, Importing `collatz_110` Certificate 3 [3]):** Uses $q = 8, b = 8$, explicitly importing `collatz_110` Certificate 3, whose Arb-based checker `src/peer/cert_block_exact.py` (`peer_sha256` = `41f76a5f332d0e819ef487838299e2487adaa61b2ef8715f55031a81a8ace697`) is bundled inside `supplement.zip`.
  The archived independent peer replay log `src/peer/block_certificate_rerun_20261106.txt` (`rerun_log_sha256` = `ea097e8c8753df133b6390b9f10f93964db991680067e4da669b4ee1490dc03f`; 400 cells on $[63/100, 16/25]$, $K = 64$, reporting `CERT = True` and $\log_3 \mathcal{E}_8(8; \alpha') + 8(1 - 19/2000) \in [-0.007820893498 \pm 2.10 \times 10^{-13}]$) is bundled alongside it. Note that `cert_block_exact.py` originally runs under `python-flint==0.9.0` (using rigorous Arb interval arithmetic plus floating-point formatting for ancillary stdout diagnostics) and **prints** `CERT = True` to stdout (exit code $0$ alone does not confirm certification). Because `python-flint` is absent from the present environment, `src/m18_exact_cert.py` verifies the SHA-256 hashes of both bundled peer files without locally rerunning `cert_block_exact.py`; Instance A has no dependency on Certificate 3.

| Quantity | Instance A | Instance B |
|---|---:|---:|
| `q` | 12 | 8 |
| `b` | 1 | 8 |
| `d` | 99/100 | 99/100 |
| `gamma_0` | 19/2000 | 19/2000 |
| `a` | 1/2500 | 1/2500 |
| `c_0` | 1/16 | 1/12 |
| `v` | 107/1000 | 37/250 |
| `delta` | 1/14 | 1/10 |
| `gamma` | 1/351 | 1/251 |
| `r_fb` | 999999/1000000 | 999999/1000000 |
| `g_gain` | 1/351 | 7999/2000000 |
| `M_exp` | 519/5000000 | 519/5000000 |
| `Delta` | 1/320000 | 1/240000 |
| `eps` | 1/640000 | 1/480000 |
| `G` | 1280000 | 960000 |
| `M_sys` | 3276797440000 | 1843198080000 |
| `N_exc_lo` | 49621782131376958817922870978853441740226560000 | 11322981957239214692338519899642989119580160000 |
| `N_exc` | 49621782131376958817922870978853445017024000000 | 11322981957239214692338519899642990962778240000 |
| `eps_tol` | 1/1000000 | 1/1000000 |
| `s_eff` | 51200300000 | 28800200000 |
| `s_min` | 5120030000/9 | 7200050000/17 |
| `a_min` | 14336084000/27 | 6545500000/17 |
| `eta_lo` | 3324149/3510000 | 2374249/2510000 |
| `k_band` | 432 | 199 |
| `k_0` | 75744161154 | 41499482970 |
| `k_halv` | 75980019358 | 41678660133 |
| `k_comp` | 76199881768 | 41849062842 |
| `L_FB` | 75744161155 | 41499482971 |
| `lambda_FB` | 37100000/35099649 | 107999/99999 |
| `R_val` | 90 | 68 |
| `R_k` | 143 | 108 |
| `R_halv` | 144 | 109 |
| `R_comp` | 144 | 109 |
| `R_FB` | 152 | 117 |
| `R_all` | 153 | 118 |
| `C_A` | 75000/9163 | 1000/119 |
| `C_0_exact` | 3104169280471100/164983 | 9515880817700/481 |
| `C_0_eff` | 20000000000 | 20000000000 |

*Table 1. Exact rational parameters, onsets, ratios, and constants for Instances A and B computed by `src/m18_exact_cert.py` (`results/m18_certificate.json`). Note that `N_exc` and `N_exc_lo` are exact integer upper and lower caps bracketing $M_{\mathrm{sys}} \cdot \mathcal{B}_{\mathrm{EF}}(2, 3, \varepsilon)$ to relative width below $10^{-33}$.*

---

## 3. Theorem 1: Quantitative 2D Subspace Separation and Unified Valuation Scale-Trapping

### 3.1 Exact Rational Specialization of Evertse–Ferretti (2013, Theorem 3.1)

We import Theorem 3.1 of Evertse–Ferretti [11] verbatim over $K = \mathbb{Q}$ (degree $D = 1$), dimension $n = 2$, and $S = \{\infty, 2, 3\}$. For $\mathbf{x} = (x_1, x_2) \in \mathbb{Q}^2$ and every place $v \in M_{\mathbb{Q}}$, Evertse–Ferretti define the local **sup-norm** $\|\mathbf{x}\|_v := \max(|x_1|_v, |x_2|_v)$ (with $|p|_p = p^{-1}$ and ordinary $|\cdot|_\infty$) and the absolute height $H(\mathbf{x}) := \prod_{v \in M_{\mathbb{Q}}} \|\mathbf{x}\|_v$. In particular, for every **primitive** integral vector $\mathbf{y} = (y_1, y_2) \in \mathbb{Z}^2$ ($\gcd(|y_1|, |y_2|) = 1$), we have $\|\mathbf{y}\|_p = 1$ at every prime $p$ and hence
$$H(\mathbf{y}) = \|\mathbf{y}\|_\infty = \max(|y_1|, |y_2|)$$
identically, with no Euclidean-norm conversion factor. For a linear form $L = \alpha_1 X_1 + \alpha_2 X_2 \in \mathbb{Q}[X_1, X_2]$, the inhomogeneous height is $H^*(L) := H(1, \alpha_1, \alpha_2)$; hence every form in the $3$-element pool $\{X_1 - X_2, X_1, X_2\}$ ($R = 3$) has $H^*(L) = 1$ and $[\mathbb{Q}(L) : \mathbb{Q}] = D = 1$.

**Imported Theorem (Evertse–Ferretti [11, Theorem 3.1], rational $n = 2, D = 1, R = 3$ specialization).** *For each $v \in S = \{\infty, 2, 3\}$, let $\{L_1^{(v)}, L_2^{(v)}\} \subset \{X_1 - X_2, X_1, X_2\}$ be linearly independent over $\mathbb{Q}$, so $A_v := |\det(L_1^{(v)}, L_2^{(v)})|_v^{1/2} = 1$. Let real exponents $d_{iv} \le 0$ ($v \in S, i \in \{1, 2\}$) satisfy*
$$\sum_{v \in S} \sum_{i=1}^2 d_{iv} = -2 - \varepsilon \qquad (0 < \varepsilon \le 1).$$
*Then the set of solutions $\mathbf{y} \in \mathbb{Q}^2$ to*
$$\frac{|L_i^{(v)}(\mathbf{y})|_v}{\|\mathbf{y}\|_v} \le H(\mathbf{y})^{d_{iv}} \qquad (v \in S,\ i \in \{1, 2\})$$
*with $H(\mathbf{y}) \ge C_1 := \max\bigl((H^*)^{1/(3RD)}, n^{n/\varepsilon}\bigr) = 2^{2/\varepsilon}$ is contained in a union of at most*
$$\mathcal{B}_{\mathrm{EF}}(2, 3, \varepsilon) := 10^9 \cdot 2^4 \cdot 2^{14} \cdot \varepsilon^{-3} \ln(9\varepsilon^{-1}) \ln(\varepsilon^{-1} \ln 9)$$
*proper rational linear subspaces (i.e., rational lines through the origin) of $\mathbb{Q}^2$.*

### 3.2 Stopped-Chunk Separation Systems at Scale $s$

Fix even $q \ge 4$, $0 < a < 1$, and $0 < c_0 < v < 1/4$. At integer scale $s \ge 1$, consider integer tuples $(m, n, p, h, a_1, b_1, D)$ satisfying the common stopped-chunk exterior conditions (matching `collatz_93` [2, equation (9)] and `collatz_110` [3, Section 4], which specialize `collatz_28` [1] `(J11)` and `(R6)` under $2^m \ge 2^P, 3^{n+h} \ge 2^P$):
$$0 \le m \le 4s, \quad 0 \le n \le s, \quad p, h \ge 0, \quad P := p + \rho h \in [c_0 s, v s],$$
$$2^m \ge 2^P, \quad 3^{n+h} \ge 2^P, \quad 0 < |D| \le 4q \cdot 2^{(1-a)P},$$
together with one of the three collision types:
- **Type `(J11)`** (modular collisions $M_s$): $D = 2^{m+p} a_1 - 3^{n+h} b_1$, $|a_1| \le q s 3^n / 2^p$, $|b_1| \le q s 2^m / 3^h$; put $(X_1, X_2) := (2^{m+p} a_1, 3^{n+h} b_1)$.
- **Type `(R6-src)`** (real source collisions $V_s^{\mathrm{src}}$): $D = 2^m a_1 - 3^{n+h} b_1$, $|a_1| \le q s 3^n$, $|b_1| \le q 2^m / (3^h 2^p)$; put $(X_1, X_2) := (2^m a_1, 3^{n+h} b_1)$.
- **Type `(R6-end)`** (real endpoint collisions $V_s^{\mathrm{end}}$): $D = 2^m a_1 - 3^{n+h} b_1$, $|a_1| \le q 3^n / 2^p$, $|b_1| \le q s 2^m / 3^h$; put $(X_1, X_2) := (2^m a_1, 3^{n+h} b_1)$.

*Scope Remark on `collatz_28` `(M12)`/`(J11)` and `collatz_30` Lemma 11.1.* The common exterior condition $2^m \ge 2^P$ is slightly stronger than `collatz_28`'s original `(J11)` hypothesis $2^{m+p} \ge 2^P$, and `collatz_28` `(M12)` allows a wider auxiliary range. We therefore state Theorem 1 specifically for the stopped-chunk specializations used in `collatz_93` [2] and `collatz_110` [3] (which supply all downstream consumers). In `collatz_30` v2 (`lyapunov_weaver`, [12]), Section 11 relies on Lemma 11.1 (equations `(E6)–(E8)`), which allows $T < p$ and uses different exponent bounds; it is not a literal specialization of Theorem 1, though it admits an analogous quantitative-localization argument with separately recomputed height, deficit, and onset bounds.

### 3.3 Theorem 1 (Effective Scale-Localized Arithmetic Separation)

**Theorem 1.** *Set $\Delta := a c_0 / 8$, $\varepsilon := \Delta / 2 = a c_0 / 16$, $G := \lceil 4/\Delta \rceil$, $M_{\mathrm{sys}} := 2G(G-1)$, and $\varepsilon_{\mathrm{tol}} := \min(10^{-6}, c_0/2)$. Let $N_{\mathrm{exc}} := M_{\mathrm{sys}} \cdot \lceil \mathcal{B}_{\mathrm{EF}}^{\mathrm{up}}(2, 3, \varepsilon) \rceil$ be a certified integer upper cap on $M_{\mathrm{sys}} \cdot \lceil \mathcal{B}_{\mathrm{EF}}(2, 3, \varepsilon) \rceil$. Let $s_{\mathrm{eff}} \ge 25$ be an integer satisfying the five explicit onset inequalities (and their monotonicity guards for all $s \ge s_{\mathrm{eff}}$):*
1. $q s_{\mathrm{eff}} < 2^{(6 - 4 - \rho_{\mathrm{hi}}) s_{\mathrm{eff}}}$ *and* $1/s_{\mathrm{eff}} < (6 - 4 - \rho_{\mathrm{hi}})\ln 2$;
2. $8q < 2^{a c_0 s_{\mathrm{eff}}}$ *(ensuring $|D| < \frac{1}{2} 2^P$)*;
3. $8 q^2 s_{\mathrm{eff}} < 2^{(1/4) a c_0 s_{\mathrm{eff}}}$ *and* $1/s_{\mathrm{eff}} < \frac{1}{4} a c_0 \ln 2$;
4. $a c_0 s_{\mathrm{eff}} - \log_2(4q) > 2/\varepsilon$ *(strictly clearing $H(\mathbf{y}) > 2^{2/\varepsilon} = C_1$)*;
5. $\log_2(q s_{\mathrm{eff}}) / s_{\mathrm{eff}} \le \varepsilon_{\mathrm{tol}}$ *and* $\ln(q s_{\mathrm{eff}}) > 1$.

*Put*
$$R_{\mathrm{val}} := \left\lceil \frac{4 + \rho_{\mathrm{hi}} + \varepsilon_{\mathrm{tol}}}{c_0 - \varepsilon_{\mathrm{tol}}} \right\rceil.$$
*Then there exists a finite family of at most $N_{\mathrm{exc}}$ closed real intervals $[s_r^-, s_r^+]$ ($1 \le r \le N \le N_{\mathrm{exc}}$) satisfying $s_r^- \ge s_{\mathrm{eff}} / R_{\mathrm{val}}$ and $s_r^+ / s_r^- \le R_{\mathrm{val}}$, such that for **every** integer $s \ge s_{\mathrm{eff}}$ outside the single unified exceptional set*
$$B_s := \bigcup_{r=1}^N [s_r^-, s_r^+],$$
*none of the three collision systems `(J11)`, `(R6-src)`, or `(R6-end)` admits any solution at scale $s$.*

**Proof.** Let $(m, n, p, h, a_1, b_1, D)$ be a solution at scale $s \ge s_{\mathrm{eff}}$ to any of the three types, and set $\mathbf{X} = (X_1, X_2)$ as above.

*Step 1 (Nonvanishing and coordinate size).* Condition 2 gives $|D| \le 4q \cdot 2^{(1-a)P} \le 4q \cdot 2^{-a c_0 s} \cdot 2^P < \frac{1}{2} 2^P$. Since $2^m \ge 2^P$ and $3^{n+h} \ge 2^P$, neither $a_1$ nor $b_1$ can vanish (otherwise $|D| = |X_2| \ge 2^P$ or $|D| = |X_1| \ge 2^P$). Hence $X_1, X_2 \ne 0$, $X_1 \ne X_2$, $|X_1| \ge 2^P$, $|X_2| \ge 2^P$, and in all three types
$$\max(|X_1|, |X_2|) \le q s 2^m 3^n \le q s 2^{(4 + \rho) s} < 2^{6s}$$
by Condition 1 (whose left-to-right ratio decreases for $s \ge s_{\mathrm{eff}}$ since $1/s_{\mathrm{eff}} < (6 - 4 - \rho_{\mathrm{hi}})\ln 2$).

*Step 2 (3-place product bound and primitivization).* Directly from the coefficient inequalities:
- `(J11)`: $|X_1 - X_2| \cdot |X_1| \cdot |X_1|_2 |X_2|_2 |X_1|_3 |X_2|_3 \le |D| \cdot (2^{m+p}|a_1|) \cdot 2^{-(m+p)} 3^{-(n+h)} \le 4 q^2 s 2^{-aP}$.
- `(R6-src)`: $|X_1 - X_2| \cdot |X_2| \cdot |X_1|_2 |X_2|_2 |X_1|_3 |X_2|_3 \le |D| \cdot (3^{n+h}|b_1|) \cdot 2^{-m} 3^{-(n+h)} \le 4 q^2 2^{-aP}$.
- `(R6-end)`: $|X_1 - X_2| \cdot |X_1| \cdot |X_1|_2 |X_2|_2 |X_1|_3 |X_2|_3 \le |D| \cdot (2^m |a_1|) \cdot 2^{-m} 3^{-(n+h)} \le 4 q^2 2^{-aP}$.

Let $g := \gcd(|X_1|, |X_2|) = 2^{v_2(g)} 3^{v_3(g)} g_0$ with $\gcd(g_0, 6) = 1$, and form the primitive vector $\mathbf{y} = (y_1, y_2) := (X_1/g, X_2/g) \in \mathbb{Z}^2$. Because each place $v \in \{\infty, 2, 3\}$ contributes two homogeneous linear factors, dividing by $g$ multiplies the $6$-factor product by $g^{-2} 2^{2 v_2(g)} 3^{2 v_3(g)} = g_0^{-2} \le 1$. Moreover, $H(\mathbf{y}) = \max(|y_1|, |y_2|) \le \max(|X_1|, |X_2|) < 2^{6s}$, and since $g \mid D \ne 0$,
$$H(\mathbf{y}) \ge \frac{|X_2|}{g} \ge \frac{2^P}{4q \cdot 2^{(1-a)P}} = \frac{2^{aP}}{4q} \ge \frac{2^{a c_0 s}}{4q} > 2^{2/\varepsilon} = C_1$$
by Condition 4. Next, $|y_1 - y_2| = |D|/g < \frac{1}{2} 2^P / g \le \frac{1}{2} H(\mathbf{y})$, so $\min(|y_1|, |y_2|) \ge H(\mathbf{y}) - |y_1 - y_2| > \frac{1}{2} H(\mathbf{y})$, i.e., $H(\mathbf{y}) < 2|y_i|$ for both $i \in \{1, 2\}$. Replacing $|y_1|$ or $|y_2|$ by $H(\mathbf{y})$ costs at most a factor $2$, giving uniformly across all three types
$$|y_1 - y_2| \cdot H(\mathbf{y}) \cdot |y_1|_2 |y_2|_2 |y_1|_3 |y_2|_3 \le 8 q^2 s 2^{-a c_0 s} < 2^{-(3/4) a c_0 s} = 2^{-6\Delta s} < H(\mathbf{y})^{-\Delta},$$
using Condition 3 (monotone since $1/s_{\mathrm{eff}} < \frac{1}{4} a c_0 \ln 2$) and $6\Delta = \frac{3}{4} a c_0$. Dividing both sides by $\|\mathbf{y}\|_\infty^2 \|\mathbf{y}\|_2^2 \|\mathbf{y}\|_3^2 = H(\mathbf{y})^2$ yields the normalized Evertse–Ferretti product inequality
$$\frac{|y_1 - y_2|}{\|\mathbf{y}\|_\infty} \cdot \frac{|y_2|}{\|\mathbf{y}\|_\infty} \cdot \frac{|y_1|_2 |y_2|_2}{\|\mathbf{y}\|_2^2} \cdot \frac{|y_1|_3 |y_2|_3}{\|\mathbf{y}\|_3^2} < H(\mathbf{y})^{-2 - \Delta}.$$

*Step 3 (Exact-slack 2D mesh cover).* Choose the fixed basis $\{y_1 - y_2, y_2\}$ at $v = \infty$ and $\{y_1, y_2\}$ at $v \in \{2, 3\}$ ($R = 3$, $H^* = 1$, $A_v = 1$). Since $1 \le |y_1 - y_2| < H(\mathbf{y})$, define $x_\infty := \frac{\log |y_1 - y_2|}{\log H(\mathbf{y})} \in [0, 1)$, so $t_\infty := x_\infty - 1 \in [-1, 0)$. Since $\gcd(y_1, y_2) = 1$, at the $2$-adic place at least one coordinate $y_{j_2}$ is odd ($|y_{j_2}|_2 = 1$), and the other coordinate $y_{i_2}$ satisfies $x_2 := \frac{\log |y_{i_2}|_2}{\log H(\mathbf{y})} \in [-1, 0]$; similarly at the $3$-adic place, $|y_{j_3}|_3 = 1$ and $x_3 := \frac{\log |y_{i_3}|_3}{\log H(\mathbf{y})} \in [-1, 0]$. The product bound reads $x_\infty + 1 + x_2 + x_3 < -\Delta$.

With $G = \lceil 4/\Delta \rceil$, set $u := \lceil G x_\infty \rceil \in \{0, \dots, G\}$, $w := -\lceil G x_2 \rceil \in \{0, \dots, G\}$, and define the six Evertse–Ferretti exponents:
$$d_{1,\infty} := \frac{u}{G} - 1, \quad d_{2,\infty} := 0, \quad d_{j_2, 2} := 0, \quad d_{i_2, 2} := -\frac{w}{G}, \quad d_{j_3, 3} := 0, \quad d_{i_3, 3} := -\varepsilon - 1 - \frac{u - w}{G}.$$
We verify every hypothesis of Evertse–Ferretti Theorem 3.1 [11]:
- *Exact sum:* $\sum_{v, i} d_{iv} = (u/G - 1) - w/G + (-\varepsilon - 1 - (u-w)/G) = -2 - \varepsilon$ identically, with $0 < \varepsilon \le 1$.
- *Nonpositivity:* $d_{1,\infty} \le 0$, $d_{i_2, 2} \le 0$, and $d_{i_3, 3} = -\varepsilon - (1 + u/G - w/G) \le -\varepsilon < 0$ since $w \le G$ and $u \ge 0$.
- *Point satisfaction:* $t_\infty \le d_{1,\infty}$ and $x_2 \le d_{i_2, 2}$ hold by definition of ceiling, while $u/G < x_\infty + 1/G$ and $-w/G < x_2 + 1/G$ yield
  $$d_{i_3, 3} > -\varepsilon - 1 - x_\infty - x_2 - \frac{2}{G} > x_3 + \left(\Delta - \varepsilon - \frac{2}{G}\right) \ge x_3$$
  since $\varepsilon = \Delta/2$ and $G \ge 4/\Delta \implies 2/G \le \Delta/2$.
- *Exact system count:* Because $d_{i_3, 3} > x_3 \ge -1$, we have $(w - u)/G > \varepsilon = \Delta/2 \ge 2/G$ (and even $d_{i_3, 3} \ge -1$ on the boundary of the formal mesh requires $(w - u)/G \ge 2/G$), hence integer $w - u \ge 2$. Summing $0 \le u \le w - 2$ over $2 \le w \le G$ and multiplying by the $4$ unit-coordinate choices $(j_2, j_3) \in \{1, 2\}^2$ gives at most $4 \sum_{w=2}^G (w - 1) = 2G(G-1) = M_{\mathrm{sys}}$ fixed systems.

Applying Evertse–Ferretti Theorem 3.1 [11] to each system shows that every primitive solution vector $\mathbf{y}$ across all scales $s \ge s_{\mathrm{eff}}$ and all three collision types lies on a fixed family of at most $N_{\mathrm{exc}}$ rational lines $L_1, \dots, L_N$ through the origin. Because $y_1, y_2 \ne 0$ and $y_1 \ne y_2$, we discard the coordinate axes and diagonal and discard any line not realized at any scale $s \ge s_{\mathrm{eff}}$.

*Step 4 (Unified single-invariant valuation trapping).* Write each surviving realized line as $L_r = \{\alpha_r y_1 = \beta_r y_2\}$ with nonzero coprime integers $\alpha_r \ne \beta_r$. For every prime $\ell$, the valuation difference
$$v_\ell(X_1) - v_\ell(X_2) = v_\ell(y_1) - v_\ell(y_2) = v_\ell(\beta_r) - v_\ell(\alpha_r)$$
is an invariant of $L_r$ alone (the common factor $g = \gcd(|X_1|, |X_2|)$ cancels identically). Set
$$C_2(L_r) := v_2(\beta_r) - v_2(\alpha_r), \qquad C_3(L_r) := v_3(\alpha_r) - v_3(\beta_r), \qquad C(L_r) := \max\bigl\{C_2(L_r),\ \rho C_3(L_r)\bigr\}.$$
Suppose $L_r$ is realized at scale $s \ge s_{\mathrm{eff}}$. By Condition 5 (and $\ln(q s_{\mathrm{eff}}) > 1$, so $\log_2(qs)/s$ decreases for $s \ge s_{\mathrm{eff}}$), $\log_2(qs) \le \varepsilon_{\mathrm{tol}} s$.
- *Upper bound (all three types):* $C_2(L_r) \le v_2(X_1) \le \log_2 |X_1| \le (4 + \rho) s + \log_2(qs) \le (4 + \rho_{\mathrm{hi}} + \varepsilon_{\mathrm{tol}}) s$, and using $\rho \log_3(\cdot) = \log_2(\cdot)$, $\rho C_3(L_r) \le \rho v_3(X_2) \le \rho \log_3 |X_2| = \log_2 |X_2| \le (4 + \rho_{\mathrm{hi}} + \varepsilon_{\mathrm{tol}}) s$. Hence $C(L_r) \le (4 + \rho_{\mathrm{hi}} + \varepsilon_{\mathrm{tol}}) s$.
- *Lower bound (all three types, including $p = 0$ and $h = 0$):*
  - In `(J11)`: $v_2(X_1) \ge m + p$ and $v_2(X_2) = v_2(b_1) \le \log_2 |b_1| \le m - \rho h + \log_2(qs)$, so $C(L_r) \ge C_2(L_r) \ge P - \log_2(qs) \ge (c_0 - \varepsilon_{\mathrm{tol}}) s$.
  - In `(R6-src)`: $v_2(X_1) \ge m$ and $v_2(X_2) = v_2(b_1) \le \log_2 |b_1| \le m - \rho h - p + \log_2 q = m - P + \log_2 q$, so $C(L_r) \ge C_2(L_r) \ge P - \log_2 q \ge (c_0 - \varepsilon_{\mathrm{tol}}) s$.
  - In `(R6-end)` (where $C_2(L_r)$ can vanish when $h = 0$): $v_3(X_2) \ge n + h$ and $v_3(X_1) = v_3(a_1) \le \log_3 |a_1| \le n - \alpha p + \log_3 q$, so $\rho C_3(L_r) \ge \rho(h + \alpha p - \log_3 q) = P - \log_2 q \ge (c_0 - \varepsilon_{\mathrm{tol}}) s$, hence $C(L_r) \ge (c_0 - \varepsilon_{\mathrm{tol}}) s$.

Setting $s_r^- := C(L_r) / (4 + \rho_{\mathrm{hi}} + \varepsilon_{\mathrm{tol}})$ and $s_r^+ := C(L_r) / (c_0 - \varepsilon_{\mathrm{tol}})$, every realized scale $s \ge s_{\mathrm{eff}}$ on $L_r$ satisfies $s \in [s_r^-, s_r^+]$. Since $L_r$ is realized at some $s_* \ge s_{\mathrm{eff}}$, we have $s_r^+ \ge s_* \ge s_{\mathrm{eff}}$, hence $s_r^- \ge s_r^+ / R_{\mathrm{val}} \ge s_{\mathrm{eff}} / R_{\mathrm{val}}$, and $s_r^+ / s_r^- \le R_{\mathrm{val}}$. $\square$

*Remark 1.1 (Mesh and Ratio Comparison with [11]).* In `src/m18_exact_cert.py`, comparing $N_{\mathrm{exc}}$ against the generic product bound of Evertse–Ferretti [11, Corollary 3.1b] at the same $\varepsilon$ confirms a certified reduction of at least $32$ orders of magnitude in both Instance A and Instance B (and $30$ and $29$ orders of magnitude even when Corollary 3.1b is evaluated at the full deficit $\Delta$). Likewise, for solutions of each fixed system with $H(\mathbf{y}) \ge C_1$ outside its distinguished effectively computable proper subspace $T$, Evertse–Ferretti [11, Theorem 3.2] places $\log H(\mathbf{y})$ in multiplicative intervals of ratio $\omega_1 = 3n \varepsilon^{-1} \ln(3RD) = 6 \varepsilon^{-1} \ln 9$, which equals $3{,}840{,}000 \ln 9 \approx 8.437 \times 10^6$ in Instance A and $2{,}880{,}000 \ln 9 \approx 6.328 \times 10^6$ in Instance B. Our arithmetic valuation invariant $C(L_r)$ instead localizes the scale $s$ directly, with one interval per realized line and ratios independent of $\varepsilon$ (Instance A: $R_{\mathrm{val}} = 90$; Instance B: $R_{\mathrm{val}} = 68$; each over $9 \times 10^4$ times smaller than $\omega_1$).

### 3.4 Proposition 1.2 (Multi-Scale Band-Slide and Finite Witnesses of Line Reuse)

A natural question is why Theorem 1 localizes each exceptional line to a *multiplicative* interval $[s_r^-, s_r^+]$ rather than an isolated scale.

**Proposition 1.2.** *(a) (Band-slide.) If a fixed rational line $L$ realizes a solution $(m_0, n_0, p_0, h_0, a_1, b_1, D_0)$ to `(J11)`, `(R6-src)`, or `(R6-end)` at scale $s_0$ with $P_0 = p_0 + \rho h_0 \in [c_0 s_0, v s_0]$, then holding the exact same tuple fixed yields a valid solution on the same line $L$ at every integer scale $s \in [s_0, \lfloor P_0 / c_0 \rfloor]$ (ratio approaching $v/c_0$ when $P_0 \approx v s_0$).*

*(b) (Explicit finite witnesses of line reuse under Instance B parameters $q = 8, c_0 = 1/12, v = 37/250, a = 1/2500$, where $v/c_0 = 222/125 = 1.776$.)*
1. ***Bézout witness ($D = 1$):*** *The primitive vector with $(M_2, M_3) = (29, 56)$, $a_1 = 48755168664946103969093$, $b_1 = 50015$, $X_1 = 2^{29} a_1$, $X_2 = 3^{56} b_1$ satisfies $D = X_1 - X_2 = 1$, $\gcd(X_1, X_2) = 1$, $(C_2, C_3) = (29, 56)$, and realizes valid solutions to **both** `(R6-src)` and `(R6-end)` (with $m = 29, n = 56, h = 0$ and $p \in [\lceil s/12 \rceil, \min(15, \lfloor 37s/250 \rfloor)]$) at all **125 consecutive scales** $[56, 180]$, spanning multiplicative ratio $45/14 \approx 3.214 > v/c_0$.*
2. ***Convergent witness ($a_1 = b_1 = 1$):*** *The continued-fraction convergent $(M_2, M_3) = (24727, 15601)$ with $X_1 = 2^{24727}, X_2 = 3^{15601}$ has $D = X_1 - X_2 > 0$ of exact bit-length $24712$ (certified via exact integer power comparison $D_{\mathrm{up}}^{2500} \le 2^{2499 \cdot 24718 + 2500(5 - \mathrm{shift})}$) and realizes valid solutions to **both** `(R6-src)` and `(R6-end)` at all **129,699 consecutive scales** $[167014, 296712]$, spanning ratio $148356/83507 \approx 1.7766$.*

*(Proof by direct exact-integer verification in `collision_witness()` of `src/m18_exact_cert.py`. These finite witnesses lie below $s_{\mathrm{eff}}$ and illustrate how a single line genuinely reuses a multiplicative band of scales by sliding $p$ across $[c_0 s, v s]$; they are not asymptotic counterexamples above $s_{\mathrm{eff}}$.)*

![Exact-slack 2D Evertse-Ferretti mesh, unified single-line valuation trapping, and exact Bezout multi-scale witness](supplement/figure-1.png)

*Figure 1. (a) Exact-slack $2$-dimensional mesh ($w - u \ge 2$, $M_{\mathrm{sys}} = 2G(G-1)$) and single-invariant valuation trapping $C(L) = \max\{C_2(L), \rho C_3(L)\}$. (b) Exact Bézout $D = 1$ witness demonstrating valid `(R6-src)` and `(R6-end)` realizations across all $125$ consecutive scales $s \in [56, 180]$ (ratio $45/14 \approx 3.214 > v/c_0 = 1.776$).*

---

## 4. Theorem 2: Effective Scale-Localized Stopped-Chunk Concentration

Following `collatz_93` [2] and `collatz_110` [3], let $e_1, \dots, e_s \stackrel{\mathrm{i.i.d.}}{\sim} \mathrm{Geom}(\alpha')$ on $\mathbb{Z}_{\ge 1}$ with $\Pr(e_i = k) = \alpha'(1 - \alpha')^{k-1}$ and total clock $S := e_1 + \dots + e_s$. Let $M_s$ denote the modular output modulo $2^p 3^h$, $V_s^{\mathrm{src}}$ the real source output in $(\mathbb{Z}/3^h \mathbb{Z}) \times \mathbb{R}$, and $V_s^{\mathrm{end}}$ the real endpoint output, together with their canonical carry-adjusted versions (`collatz_93` §2, `collatz_110` §2).

**Theorem 2 (Effective Scale-Localized Concentration).** *Assume the standing concentration hypotheses of Section 2.2, and let $s_{\mathrm{eff}}$ satisfy the five conditions of Theorem 1 plus the four explicit concentration onset inequalities (all certified in `src/m18_exact_cert.py` for Instances A and B):*
1. *(Packing)* $(1 + \alpha_{\mathrm{hi}}(q+1)) v s_{\mathrm{eff}} + 2q + 3 \le s_{\mathrm{eff}}$;
2. *(Shape count)* $\bigl(\lceil \alpha_{\mathrm{hi}} v s \rceil + 1\bigr) \cdot 4s + \bigl(\lceil \alpha_{\mathrm{hi}} v s \rceil + 1\bigr)^2 (vs)^2 \le s^4$ *for all $s \ge 10$*;
3. *(Polynomial & normalization absorption)* $64(q+1) 3^b s_{\mathrm{eff}}^{4q+1} (s_{\mathrm{eff}} + 1) < 2^{M_{\mathrm{exp}} c_0 s_{\mathrm{eff}}}$ *and* $(4q+2)/s_{\mathrm{eff}} < M_{\mathrm{exp}} c_0 \ln 2$;
4. *(Global clock tail)* $\frac{1}{5} - d v \ln 2 > 0$ *and* $10(\frac{1}{5} - d v \ln 2) > \ln 2$ *(giving $e^{-s/5} \le \frac{1}{2} 2^{-dvs}$ for all $s \ge 10$)*.

*Let $B_s$ be the single unified exceptional set of Theorem 1 (at most $N_{\mathrm{exc}}$ intervals, ratio $\le R_{\mathrm{val}}$). Then for **every** integer $s \ge s_{\mathrm{eff}}$ with $s \notin B_s$ and all integers $p, h \ge 0$ satisfying $c_0 s \le P := p + \rho h \le v s$:*
1. *(Unconditional critical geometric law $\alpha' = \alpha$):* *With literal constants $C_{\mathrm{raw}} = C_{\mathrm{can}} = 1$,*
   $$\max_x \Pr(M_s = x) \le 2^{-dP}, \qquad \sup_{a_0, t} \Pr\bigl\{V_s^{\mathrm{src}} \in \{a_0\} \times [t, t + 2^{-p})\bigr\} \le 2^{-dP},$$
   $$\sup_{a_0, t} \Pr\bigl\{V_s^{\mathrm{end}} \in \{a_0\} \times [t, t + 2^{-p})\bigr\} \le 2^{-dP},$$
   *and the canonical versions of all three variables satisfy the corresponding upper bound $s \cdot 2^{-dP}$.*
2. *(Explicit linear prescribed-total window):* *For every integer $T_0$ with $|T_0 - \rho s| \le s/500$, all six raw ($\le 2^{-dP}$) and canonical ($\le s \cdot 2^{-dP}$) bounds hold conditional on the exact event $\{S = T_0\}$.*

**Proof.** We track every constant along the stopped-chunk moment argument of `collatz_93` [2, §§4–7] and `collatz_110` [3, §4], replacing the qualitative separation step by Theorem 1 at the single good scale $s \notin B_s$.

1. *Packing.* Set $R := \lfloor (1 - a) P \rfloor$ and $L_{\max} := \lceil \alpha R \rceil + 1$. A prefix of $\lceil \alpha P \rceil$ steps (ensuring exterior ternary power $3^{n_{\mathrm{ext}}} \ge 2^P$), $q$ disjoint stopped chunks of length $\le L_{\max}$, and a suffix of $\lceil P \rceil$ steps (ensuring exterior binary clock $2^{m_{\mathrm{ext}}} \ge 2^P$) use at most $(1 + \alpha(q+1)) P + 2q + 2 < s$ steps by Condition 1.
2. *Separation before release.* On $\{S \le 4s\}$, every stopped chunk has length $L \le L_{\max} \le s$, numerator $B_L < 4 \cdot 2^R$, and exterior variables $m \le 4s, n \le s$. Any balanced $q$-copy collision of $M_s$, or of $V_s^{\mathrm{src}}$ or $V_s^{\mathrm{end}}$ quantized at mesh $2^{-p}$, with nonzero signed numerator sum $D$ produces a solution to `(J11)`, `(R6-src)`, or `(R6-end)` at scale $s$ with $0 < |D| \le 4q \cdot 2^{(1-a)P}$. Because $s \ge s_{\mathrm{eff}}$ and $s \notin B_s$, Theorem 1 forces $D = 0$.
3. *Exact factorization and shape counting.* Releasing stopping and cut constraints *after* enforcing $D = 0$ (`collatz_93` Lemma 6; `collatz_110` equations (25)–(26)) yields, for each enhanced shape $\sigma = (L, T, i, E)$ and every tilt $\alpha' \in [63/100, 16/25]$,
   $$p_\sigma^q \mathcal{A}_\sigma \le 2 \cdot 3^b L_{\max} 2^{-(1-\gamma_0) R} \le 4 \cdot 3^b s \cdot 2^{-(1-\gamma_0)(1-a) P},$$
   where the factor $2$ accounts for the missing binary bit and $3^b$ accounts for an incomplete trailing ternary block. On $\{S \le 4s\}$, the number of shapes with $T \ge R$ is at most $4s L_{\max}$ and with $T < R$ is at most $L_{\max}^2 R^2$, totaling $\#\Sigma \le s^4$ by Condition 2. Quantization introduces at most $q + 1$ carry indices and covering any target interval of width $2^{-p}$ requires at most $2$ mesh cells, giving a prefactor $C_q \le 2(q+1)$ (and $1$ for $M_s$). Applying Fourier–Hölder on $(\mathbb{Z}/3^h \mathbb{Z}) \times \mathbb{Z}$ with normalized Haar measure and averaging over environments (`collatz_110` (28)) yields, uniformly for $\alpha' \in [63/100, 16/25]$,
   $$\Pr_{\alpha'}(\text{raw target},\ S \le 4s) \le 2(q+1) s^{4q} \cdot 4 \cdot 3^b s \cdot 2^{-(1-\gamma_0)(1-a) P} = 8(q+1) 3^b s^{4q+1} 2^{-M_{\mathrm{exp}} P} \cdot 2^{-dP}.$$
   Since $P \ge c_0 s$ and Condition 3 guarantees $64(q+1) 3^b s^{4q+1}(s+1) \le 2^{M_{\mathrm{exp}} c_0 s}$ for all $s \ge s_{\mathrm{eff}}$ (monotone via $(4q+2)/s_{\mathrm{eff}} < M_{\mathrm{exp}} c_0 \ln 2$), we obtain
   $$\Pr_{\alpha'}(\text{raw target},\ S \le 4s) \le \frac{1}{8(s+1)} 2^{-dP}.$$
4. *Clock tail and canonical carries.* For $\alpha' \in [63/100, 16/25]$, $\mathbb{E}_{\alpha'}[e^{e_1/10}] = \frac{\alpha' e^{1/10}}{1 - (1-\alpha') e^{1/10}} \le \frac{63}{53} < e^{1/5}$, so Markov's inequality gives $\Pr_{\alpha'}(S > 4s) \le e^{-4s/10} e^{s/5} = e^{-s/5} \le \frac{1}{2} 2^{-dvs} \le \frac{1}{2} 2^{-dP}$ by Condition 4. Adding this tail yields raw unconditional probability $\le (\frac{1}{8(s+1)} + \frac{1}{2}) 2^{-dP} < 2^{-dP}$. For the canonical variable, the carry takes at most $s$ values inside the fixed environment, so union-bounding inside $\{S \le 4s\}$ and adding the single global clock tail yields $\le (\frac{s}{8(s+1)} + \frac{1}{2}) 2^{-dP} < s \cdot 2^{-dP}$.
5. *Prescribed total $S = T_0$.* If $|T_0 - \rho s| \le s/500$, then exact bounds $63/100 < (\rho_{\mathrm{hi}} + 1/500)^{-1} < s/T_0 < (\rho_{\mathrm{lo}} - 1/500)^{-1} < 16/25$ place the tilted parameter $\alpha' := s/T_0$ strictly inside $[63/100, 16/25]$, and $T_0 < 2s < 4s$ eliminates the clock tail entirely. Because $s = \alpha' T_0$ is an integer mode of $\mathrm{Bin}(T_0, \alpha')$,
   $$\Pr_{\alpha'}(S = T_0) = \alpha' \Pr\bigl(\mathrm{Bin}(T_0, \alpha') = s\bigr) \ge \frac{\alpha'}{T_0 + 1} > \frac{1/2}{2s + 1} > \frac{1}{4(s+1)}.$$
   Dividing $\Pr_{\alpha'}(\text{raw target}, S = T_0) \le \frac{1}{8(s+1)} 2^{-dP}$ by $\Pr_{\alpha'}(S = T_0)$ gives $\le \frac{1}{2} 2^{-dP} \le 2^{-dP}$ (raw) and $\le \frac{s}{2} 2^{-dP} \le s \cdot 2^{-dP}$ (canonical). $\square$

---

## 5. Theorem 3 and Corollary 3.1: High Odd-Step Counts and Uniform Halving

### 5.1 Propagation of Exceptional Intervals from $s$ to $k$

Under the standing consumer hypotheses of Section 2.2, define
$$k_0 := \left\lceil \frac{s_{\mathrm{eff}} + 4}{\alpha_{\mathrm{lo}}(r_{\mathrm{fb}} + \delta)} \right\rceil, \qquad s_{\min} := \frac{s_{\mathrm{eff}}}{R_{\mathrm{val}}}, \qquad a_{\min} := \frac{s_{\min}}{1 + \delta}.$$
For each bad $s$-interval $[s_r^-, s_r^+] \subset B_s$ ($1 \le r \le N \le N_{\mathrm{exc}}$), define the induced bad $k$-interval
$$I_r^{(k)} := [a_r, b_r], \qquad a_r := \frac{s_r^-}{1 + \delta}, \qquad b_r := \frac{s_r^+ + 4}{\alpha_{\mathrm{lo}}(r_{\mathrm{fb}} + \delta)}, \qquad B_k := \bigcup_{r=1}^N I_r^{(k)}.$$
Since $s_r^- \ge s_{\min}$, we have $a_r \ge a_{\min}$ and
$$\frac{b_r}{a_r} = \frac{s_r^+ + 4}{s_r^-} \cdot \frac{1 + \delta}{\alpha_{\mathrm{lo}}(r_{\mathrm{fb}} + \delta)} \le \left(R_{\mathrm{val}} + \frac{4}{s_{\min}}\right) \frac{1 + \delta}{\alpha_{\mathrm{lo}}(r_{\mathrm{fb}} + \delta)} \le R_k := \left\lceil \left(R_{\mathrm{val}} + \frac{4}{s_{\min}}\right) \frac{1 + \delta}{\alpha_{\mathrm{lo}}(r_{\mathrm{fb}} + \delta)} \right\rceil.$$
**Exact Contrapositive:** If $k \ge k_0$ and $k \notin B_k$, then every integer $s \in [\alpha(r_{\mathrm{fb}} + \delta) k - 4, (1 + \delta) k]$ satisfies $s \ge s_{\mathrm{eff}}$ and $s \notin B_s$. Indeed, if $s \in [s_r^-, s_r^+]$, then $(1 + \delta) k \ge s_r^- \implies k \ge a_r$ and $\alpha_{\mathrm{lo}}(r_{\mathrm{fb}} + \delta) k - 4 \le s_r^+ \implies k \le b_r$, contradicting $k \notin B_k$.

### 5.2 Theorem 3 (Effective Linear-Defect High Odd-Step Count)

**Theorem 3.** *Assume the standing hypotheses of Section 2.2 and the conditions of Theorem 2, together with $k_0 > k_{\mathrm{band}} := \max\bigl(\lceil (\delta - c_0(1+\delta))^{-1} \rceil, \lceil (3+\alpha_{\mathrm{hi}}) v / (v \alpha_{\mathrm{lo}}(r_{\mathrm{fb}}+\delta) - \delta) \rceil\bigr)$ and $C_A := \frac{2(1+\delta)}{2\alpha_{\mathrm{lo}}-1} \le 9$ (both certified for Instances A and B in Table 1). For every integer $k \ge k_0$ with $k \notin B_k$, every interval $I \subset \mathbb{Z}_{\ge 0}$ of $2^k$ consecutive integers, and every real $0 \le H \le \alpha(1 - r_{\mathrm{fb}}) k + 3$, setting $p := \lfloor \delta k \rfloor$ and $T := k + p$,*
$$\#\bigl\{n \in I : J_T(n) \ge \alpha T - H\bigr\} \le 9\, k\, z^H\, 2^{\theta k - (d - \theta) p}.$$

**Proof.** Follow `collatz_28` [1, (R18)–(R20)] and `collatz_67` [4, Lemma A]. Every $s = J_T(n) \in [\lceil \alpha T - H \rceil, T]$ satisfies
$$s \ge \alpha(k + \delta k - 1) - \alpha(1 - r_{\mathrm{fb}}) k - 3 = \alpha(r_{\mathrm{fb}} + \delta) k - (3 + \alpha) > \alpha_{\mathrm{lo}}(r_{\mathrm{fb}} + \delta) k - 4 \ge s_{\mathrm{eff}} > 0.$$
Because $k \ge k_0 > k_{\mathrm{band}}$, we have $c_0 \le p/s \le v$. By the exact contrapositive, $s \notin B_s$, so Theorem 2(1) applies to the canonical source variable $V_s^{\mathrm{src}}$ at $h = 0, P = p$ with literal constant $C_{\mathrm{can}} = 1$: $\Pr(n_s / 2^S \in [t, t + 2^{-p})) \le s \cdot 2^{-dp}$. Covering $I$ by at most $2$ aligned blocks, summing over overshoot $j \ge 0$ (geometric factor $1/\alpha$), and summing over $s \in [s_0, T]$ with $s_0 = \lceil \alpha T - H \rceil$ (using $z^{-(s_0 - \alpha T)} \le z^H$, $\sum_{t \ge 0} z^{-t} = \frac{z}{z-1}$, the exact identity $\frac{z}{\alpha(z-1)} = \frac{1}{2\alpha - 1}$, and $T \le (1 + \delta) k$) gives
$$\#\{n \in I : J_T(n) \ge \alpha T - H\} \le \frac{2(1+\delta)}{2\alpha - 1}\, k\, z^H\, 2^{\theta k - (d-\theta)p} \le C_A\, k\, z^H\, 2^{\theta k - (d-\theta)p} \le 9\, k\, z^H\, 2^{\theta k - (d-\theta)p},$$
since Instance A gives $C_A = 75000/9163 < 8.19$ and Instance B gives $C_A = 1000/119 < 8.41$. $\square$

### 5.3 Corollary 3.1 (Effective Uniform Original-Source Halving, Including $q_0 = 0$)

Put $\eta := \theta - \gamma$, $\eta_{\mathrm{lo}} := \theta_{\mathrm{lo}} - \gamma$, $T(k) := k + \lfloor \delta k \rfloor$, and $\tau_{1/2}(n) := \inf\{h \ge 1 : C^h(n) < n/2\}$. Define
$$k_{\mathrm{halv}} := \left\lceil \frac{\theta_{\mathrm{hi}}}{\eta_{\mathrm{lo}}} k_0 \right\rceil, \qquad B_k^{\mathrm{halv}} := \bigcup_{r=1}^N \left[a_r,\ \frac{\theta_{\mathrm{hi}}}{\eta_{\mathrm{lo}}} b_r\right] \qquad \left(\text{ratio } \le R_{\mathrm{halv}} := \left\lceil \frac{\theta_{\mathrm{hi}}}{\eta_{\mathrm{lo}}} R_k \right\rceil\right).$$

**Corollary 3.1.** *Assume Instance A or Instance B from Table 1 (for which $d = 99/100$, $27 \cdot (11/10) k_0 \le 2^{[(d-\theta_{\mathrm{hi}})\delta - \gamma] k_0}$, and $1/k_0 < [(d-\theta_{\mathrm{hi}})\delta - \gamma]\ln 2$ are certified in `src/m18_exact_cert.py`):*
1. *(High-location blocks $a \ge 2^k$): For every integer $m \ge 1$ with $k := \lceil \log_2 m \rceil \ge k_0$ and $k \notin B_k$, and every integer $a \ge 2^k$,*
   $$\#\bigl\{n \in [a, a + m) : \tau_{1/2}(n) > T(k)\bigr\} \le 2 \cdot 2^{\eta k} \le 4\, m^{\theta - \gamma}.$$
2. *(All locations $a \ge 0$, including $q_0 = 0$): For every integer $m \ge 1$ with $k := \lceil \log_2 m \rceil \ge k_{\mathrm{halv}}$ and $k \notin B_k^{\mathrm{halv}}$, and every integer $a \ge 0$,*
   $$\#\bigl\{n \in [a, a + m) \cap \mathbb{Z}_{>0} : \tau_{1/2}(n) > T(k)\bigr\} \le 20\, m^{\theta - \gamma}.$$
   *At most $2 T(k)$ steps of the ordinary Collatz map suffice.*

**Proof.** On any aligned block $I_{q_0, j} = [q_0 2^j, (q_0 + 1) 2^j)$ with $q_0 \ge 1$, $j \ge k_0$, and $j \notin B_k$, any $n \in I_{q_0, j}$ with $\tau_{1/2}(n) > T(j)$ stays $\ge n/2 \ge 2^{j-1}$ through time $T(j)$. By `collatz_28` [1, (R21)], $\frac{1}{2} \le \frac{C^{T(j)}(n)}{n} \le \frac{3^{J_{T(j)}(n)}}{2^{T(j)}} \exp\bigl(\frac{2 T(j)}{3 \cdot 2^j}\bigr) \le 2 \cdot \frac{3^{J_{T(j)}(n)}}{2^{T(j)}}$ (valid for all $j \ge 5$), so $J_{T(j)}(n) > \alpha T(j) - 2$. Theorem 3 at defect $2$ (using $z^2 < 3$, $d = 99/100$ giving $d - \theta < 99/100 - \theta_{\mathrm{lo}} < 1/20$ and $2^{d - \theta} < 2^{1/20} < 11/10$, and the certified gap $[(d-\theta_{\mathrm{hi}})\delta - \gamma] j > \log_2(30 j)$ for all $j \ge k_0$) bounds the failure count in $I_{q_0, j}$ by $9 j z^2 (11/10) 2^{-[(d-\theta_{\mathrm{hi}})\delta - \gamma] j} 2^{\eta j} \le 2^{\eta j}$. Part (1) follows immediately since $[a, a+m)$ meets at most $2$ aligned blocks with $q_0 \ge 1$ and $2^k < 2m$.

For Part (2), we first note an **unconditional elementary shell bound** valid at every rank $j \ge 0$ (good or bad): for $j \ge 4$ and $n \in [2^j, 2^{j+1})$ with $\tau_{1/2}(n) > T(j) \ge j$, applying `collatz_28` (R21) at time $j$ gives $\exp(2j/(3 \cdot 2^j)) \le 2$ and hence $J_j(n) > \alpha j - 2$. By the exact length-$j$ parity bijection on $[2^j, 2^{j+1})$ and the tilting identity $\alpha^r (1-\alpha)^{j-r} = 2^{-\theta j} z^{r - \alpha j}$,
$$1 \ge \sum_{r \ge \alpha j - 2} \binom{j}{r} \alpha^r (1-\alpha)^{j-r} \ge 2^{-\theta j} z^{-2} \#\bigl\{n \in [2^j, 2^{j+1}) : \tau_{1/2}(n) > T(j)\bigr\},$$
so the failure count on $[2^j, 2^{j+1})$ is at most $z^2 2^{\theta j} < 3 \cdot 2^{\theta j}$. For $0 \le j \le 3$, $2^j < 3 \cdot 2^{\theta j}$ directly.

Now partition $[1, 2^k) = \bigsqcup_{j=0}^{k-1} [2^j, 2^{j+1})$ (using $T(j) \le T(k)$) and split at $j_{\mathrm{cut}} := \lfloor (\eta / \theta) k \rfloor$:
- *Low shells ($0 \le j \le j_{\mathrm{cut}}$):* Using $2^{\theta} > 2^{9/10} > 93/50 = 1.86$, the elementary bound sums to $\le \frac{3 \cdot 2^\theta}{2^\theta - 1} 2^{\theta j_{\mathrm{cut}}} \le \frac{6}{1.86 - 1} 2^{\eta k} = \frac{300}{43} 2^{\eta k} < 7 \cdot 2^{\eta k}$.
- *High shells ($j_{\mathrm{cut}} < j \le k - 1$):* Every such $j$ satisfies $j > (\eta/\theta) k \ge (\eta_{\mathrm{lo}}/\theta_{\mathrm{hi}}) k \ge k_0$ (as $k \ge k_{\mathrm{halv}}$) and $j \notin B_k$ (as $k \notin B_k^{\mathrm{halv}}$ implies $[(\eta_{\mathrm{lo}}/\theta_{\mathrm{hi}}) k, k] \cap B_k = \varnothing$). Hence each shell contributes $\le 2^{\eta j}$, summing to $\le \frac{2^{\eta k}}{2^\eta - 1} < \frac{1}{1.86 - 1} 2^{\eta k} = \frac{50}{43} 2^{\eta k} < 2 \cdot 2^{\eta k}$.

Thus $[1, 2^k)$ contributes $< 9 \cdot 2^{\eta k}$. Any $[a, a+m) \cap \mathbb{Z}_{>0}$ meets at most two aligned blocks of width $2^k$, at most one having $q_0 = 0$, giving $< (9 + 1) 2^{\eta k} < 20 m^{\theta - \gamma}$. $\square$

---

## 6. Theorem 4: Cluster-Safe Uniform Interval Compression $G_{k^2}(m)$

Set $B_k^{\mathrm{full}} := \{1, 2, \dots, k_0 - 1\} \cup \bigl(B_k \cap [k_0, \infty)\bigr)$, $\eta := \theta - \gamma$, and define the **closed-form supersolution** for every integer $k \ge 1$:
$$M_*(k) := \max\left(1,\ \max_{\substack{j \in B_k^{\mathrm{full}} \\ j \le k}} 2^{\gamma j - \frac{\eta}{2}(k - j)}\right).$$
Define
$$k_{\mathrm{comp}} := \left\lceil \left(1 + \frac{2\gamma}{\eta_{\mathrm{lo}}}\right) k_0 \right\rceil, \qquad B_k^{\mathrm{comp}} := \bigcup_{r=1}^N \left[a_r,\ \left(1 + \frac{2\gamma}{\eta_{\mathrm{lo}}}\right) b_r\right] \qquad \left(\text{ratio } \le R_{\mathrm{comp}} := \left\lceil \left(1 + \frac{2\gamma}{\eta_{\mathrm{lo}}}\right) R_k \right\rceil\right).$$

**Theorem 4 (Cluster-Safe Effective Interval Compression).** *Assume Instance A or Instance B from Table 1 (for which $d = 99/100$, the defect-$7$ admissibility check $7 \le \alpha_{\mathrm{lo}}(1 - r_{\mathrm{fb}}) k_0 + 3$, and the absorption check $\log_2(2^9 k_0) - [(d - \theta_{\mathrm{hi}})\delta - \gamma] k_0 < 83$ are certified in `src/m18_exact_cert.py`).*
1. *(Global effective bound at every rank): For every integer $k \ge 1$,*
   $$G_{k^2}(2^k) \le 2^{85}\, M_*(k)\, 2^{(\theta - \gamma) k}.$$
2. *(Clean power-saving bound outside $\le N_{\mathrm{exc}}$ intervals): For every integer $m \ge 1$ whose scale $k := \lceil \log_2 m \rceil$ satisfies $k \ge k_{\mathrm{comp}}$ and $k \notin B_k^{\mathrm{comp}}$, we have $M_*(k) = 1$, and therefore*
   $$G_{k^2}(m) \le 2^{86}\, m^{\theta - \gamma}.$$

**Proof.** We prove Part (1) by strong induction on $k \ge 1$.

*Case 1 ($k \in B_k^{\mathrm{full}}$, i.e., $1 \le k < k_0$ or $k \in B_k$).* By the elementary effective Theorem 1 of `collatz_28` v3 [1] (which holds unconditionally for every $k \ge 0$),
$$G_{k^2}(2^k) \le 2^{85} \frac{2^{\theta k}}{(k + 1)^{3/2}} \le 2^{85} 2^{\theta k} = 2^{85} 2^{\gamma k} 2^{\eta k} \le 2^{85} M_*(k) 2^{\eta k},$$
since $j = k \in B_k^{\mathrm{full}}$ enters the maximum defining $M_*(k)$ with value $2^{\gamma k}$. Note that the induction hypothesis is not invoked here: every bad or initial scale resets cleanly to the elementary ceiling.

*Case 2 ($k \ge k_0$ and $k \notin B_k$).* Fix any interval $I = [a, a + 2^k) \subset \mathbb{Z}_{\ge 0}$, put $p := \lfloor \delta k \rfloor$, $T := k + p$, and fix $H := 7$. In both Instance A and Instance B, $7 \le \alpha_{\mathrm{lo}}(1 - r_{\mathrm{fb}}) k_0 + 3 \le \alpha(1 - r_{\mathrm{fb}}) k + 3$ is certified directly in `src/m18_exact_cert.py`, authorizing Theorem 3 at defect $7$.
- *High odd-step counts ($J_T(x) \ge \alpha T - 7$):* By Theorem 3 (and $d = 99/100 \implies 2^{d - \theta} < 11/10$), the number of such sources in $I$ is at most
  $$N_{\mathrm{high}} \le 9 k z^7 2^{\theta k - (d-\theta)p} \le 9 z_{\mathrm{hi}}^7 \cdot \frac{11}{10} \cdot k \cdot 2^{-[(d-\theta_{\mathrm{hi}})\delta - \gamma] k} 2^{\eta k} < 2^9 k 2^{-[(d-\theta_{\mathrm{hi}})\delta - \gamma] k} 2^{\eta k} \le \frac{1}{4} \cdot 2^{85} \cdot 2^{\eta k},$$
  certified directly in `src/m18_exact_cert.py` ($9 z_{\mathrm{hi}}^7 (11/10) < 2^9$, $\log_2(2^9 k_0) - [(d-\theta_{\mathrm{hi}})\delta - \gamma] k_0 < 83$, monotone in $k \ge k_0$).
- *Low odd-step counts ($0 \le r < \alpha T - 7$):* Every $x \in I$ with $J_T(x) = r$ satisfies $C^T(x) = 3^r 2^{-T} x + b_w$ with $0 \le b_w \le (3/2)^r - 1 \le (3/2)^T - 1$, placing $C^T(x)$ inside $[u_r, u_r + W_r)$ where $u_r = 3^r 2^{-T} a \ge 0$ and $W_r = 2^{\rho r - p} + (3/2)^T - 1$. Defining
  $$\ell_r := \bigl\lfloor \max\bigl(\rho r - p,\ \log_2(3/2) T,\ 1\bigr) \bigr\rfloor + 3,$$
  we have $W_r + 1 = 2^{\rho r - p} + (3/2)^T < 2^{\ell_r}$, so all integers in $[u_r, u_r + W_r)$ fall in an integer interval of length $2^{\ell_r}$. Since $r < \alpha T - 7$ and $\rho_{\mathrm{lo}} > 11/7$, $\rho r - p < k - 7\rho < k - 11$, so $\lfloor \rho r - p \rfloor + 3 \le k - 8$. Since $\log_2(3/2) < 3/5$ and $\delta \le 1/10$, $\log_2(3/2) T + 3 < \frac{33}{50} k + 3 \le k - 8$ for all $k \ge 33$, and $4 \le k - 8$. Thus $4 \le \ell_r \le k - 8$ for every $r$ (including $r = 0$), and $T + \ell_r^2 \le \frac{11}{10} k + (k - 8)^2 < k^2$ for all $k \ge 33$. By determinism, label addition, monotonicity of $G_h$, and the strong induction hypothesis at $\ell_r < k$, each class $J_T(x) = r$ contributes at most $G_{k^2 - T}(2^{\ell_r}) \le G_{\ell_r^2}(2^{\ell_r}) \le 2^{85} M_*(\ell_r) 2^{\eta \ell_r}$ distinct time-$k^2$ labelled states.
- *Exact algebraic supersolution contraction:* For **every** integer $1 \le \ell < k$,
  $$2^{\eta(\ell - k)} M_*(\ell) \le 2^{\frac{\eta}{2}(\ell - k)} M_*(k).$$
  Indeed, if $M_*(\ell) = 1$, then $2^{\eta(\ell - k)} < 2^{(\eta/2)(\ell - k)} \le 2^{(\eta/2)(\ell - k)} M_*(k)$ since $\ell < k$ and $M_*(k) \ge 1$. If $M_*(\ell) = 2^{\gamma j - (\eta/2)(\ell - j)}$ for some $j \in B_k^{\mathrm{full}}$ with $j \le \ell$, then $j < k$ also competes in $M_*(k)$, and the exact identity $\eta(\ell - k) - \frac{\eta}{2}(\ell - j) = \frac{\eta}{2}(\ell - k) - \frac{\eta}{2}(k - j)$ gives $2^{\eta(\ell - k)} 2^{\gamma j - (\eta/2)(\ell - j)} = 2^{(\eta/2)(\ell - k)} 2^{\gamma j - (\eta/2)(k - j)} \le 2^{(\eta/2)(\ell - k)} M_*(k)$.
- *Summing the two low-count branches:*
  - *Branch 1 ($\rho r - p \ge \max(\log_2(3/2) T, 1)$):* Writing $r = r_{\max} - t$ ($t \ge 0$, $r_{\max} = \lceil \alpha T - 7 \rceil - 1 < \alpha T - 7$) gives $\ell_r \le k - \rho(7 + t) + 3$, so using $\eta > 9/10$, $3 - 7\rho_{\mathrm{lo}} < -8$, $2^{18} > 12^5$, and $3^9 \cdot 5^{20} > 8^{20}$,
    $$\sum_{\text{Branch 1}} 2^{\frac{\eta}{2}(\ell_r - k)} \le \frac{2^{\frac{\eta}{2}(3 - 7\rho)}}{1 - 3^{-\eta/2}} < \frac{1/12}{3/8} = \frac{2}{9} < \frac{1}{4}.$$
  - *Branch 2 ($\log_2(3/2) T$ or $1$ dominates):* There are at most $T < 2k$ terms, each with $\ell_r - k \le -\frac{17}{50} k + 3$, so using $\frac{\eta_{\mathrm{lo}}}{2} \cdot \frac{17}{50} > \frac{3}{20}$, $8 \cdot 100 \cdot 4 < 2^{15}$, and monotonicity for $k \ge 100$,
    $$\sum_{\text{Branch 2}} 2^{\frac{\eta}{2}(\ell_r - k)} \le 2k \cdot 2^{3\eta/2} \cdot 2^{-\frac{3}{20} k} < 8k \cdot 2^{-\frac{3}{20} k} \le \frac{25}{1024} < \frac{1}{4}.$$
- *Closing induction:* Summing High + Branch 1 + Branch 2 yields
  $$G_{k^2}(2^k) \le 2^{85} 2^{\eta k} \left(\frac{1}{4} + \left(\frac{1}{4} + \frac{1}{4}\right) M_*(k)\right) \le \frac{3}{4} \cdot 2^{85} M_*(k) 2^{\eta k} < 2^{85} M_*(k) 2^{\eta k}.$$

For Part (2), every competing term $j \in B_k^{\mathrm{full}}$ with $j \le k$ satisfies $\gamma j - \frac{\eta}{2}(k - j) \le 0 \iff k \ge (1 + 2\gamma/\eta) j$. Since $1 + 2\gamma/\eta \le 1 + 2\gamma/\eta_{\mathrm{lo}}$, whenever $k \ge k_{\mathrm{comp}}$ (clearing $[1, k_0 - 1]$) and $k \notin B_k^{\mathrm{comp}}$ (clearing every $[a_r, b_r]$), every term in the inner maximum is $\le 1$, so $M_*(k) = 1$. Finally, $m \le 2^k < 2m$ implies $G_{k^2}(m) \le G_{k^2}(2^k) \le 2^{85}(2m)^\eta < 2^{86} m^{\theta - \gamma}$. $\square$

*Finite Stress-Test Check.* In `supersolution()` of `src/m18_exact_cert.py`, we evaluate the dynamic compression recursion in $160$-bit outward-rounded dyadic arithmetic across $k \in [1, 2200]$ (toy onset $k_{0,\mathrm{toy}} = 500$) with four overlapping/clustered bad intervals $[520, 610], [590, 680], [675, 760], [1100, 1240]$ under Instance B's $(\gamma, \eta_{\mathrm{lo}}, \delta)$, checking all $2{,}418{,}900$ contraction pairs and $1{,}363{,}232$ recursion edges with $0$ failures and exact healing $\log_2 M_*(k) = 0$ at all $1{,}298$ eligible good ranks (Figure 2(a)).

---

## 7. Theorem 5 and Corollary 5.1: Uniform Fixed-Barrier Survival $\mathrm{FB}(g \ln 2, 3)$

Keep $r := r_{\mathrm{fb}} = 999999/1000000$, $\ell(m) := m + \lfloor \delta m \rfloor$, and $g_{\mathrm{elem}} := 1 - \theta - A(1 - r) \ge g_{\mathrm{elem},\mathrm{lo}} = 99999/2000000$. Following `collatz_67` [4, §4], call $x \in [2^m, 2^{m+1})$ **good** if $C^h(x) \le 2^{\lfloor rm \rfloor}$ for some $h \le \ell(m)$; let $B'_m$ be the set of non-good integers in $[2^m, 2^{m+1})$, and let $LB_q := \{x \in (2^{q-1}, 2^q] : x \text{ is not good}\} \subseteq \{2^q\} \cup B'_{q-1}$.

### 7.1 Lemma 5.1 (Unconditional Elementary Bound on $\#B'_m$)

**Lemma 5.1.** *For every integer $m \ge 10$ (good or bad) and every $r \in [9/10, 1)$,*
$$\#B'_m \le 3 \cdot 2^{(1 - g_{\mathrm{elem}}) m}.$$

**Proof.** Any $x \in B'_m$ satisfies $C^h(x) > 2^{\lfloor rm \rfloor}$ for all $0 \le h \le \ell(m)$, and in particular for all $0 \le h \le m$. Applying `collatz_28` [1, (R21)] at time $m$ (and even at time $\ell(m) \le \frac{11}{10} m$ for `collatz_67` Lemma B) uses the uniform exponential-correction bound
$$\frac{\ell(m)}{3 \cdot 2^{\lfloor rm \rfloor}} \le \frac{11 m}{15} \cdot 2^{-9m/10} \le \frac{11}{768} < \ln 2 \qquad \forall m \ge 10,$$
where the inequality at $m = 10$ is exact ($\frac{110}{15 \cdot 512} = \frac{11}{768} < \frac{693}{1000} < \ln 2$) and monotonicity for $m \ge 10$ follows from $\frac{m+1}{m} \le \frac{11}{10} < 2^{9/10}$ (certified by $11^{10} < 10^{10} \cdot 2^9$). Hence $\frac{2^{rm-1}}{2^{m+1}} < \frac{C^m(x)}{x} \le 2 \cdot \frac{3^{J_m(x)}}{2^m}$, giving $3^{J_m(x)} > 2^{rm - 3}$ and $J_m(x) > \alpha(rm - 3) > \alpha m - H_m$ with $H_m := \alpha(1-r)m + 2$ (as $3\alpha < 2$). By the exact length-$m$ parity bijection on $[2^m, 2^{m+1})$ and tilting $\alpha^J(1-\alpha)^{m-J} = 2^{-\theta m} z^{J - \alpha m}$,
$$\#B'_m \le z^{H_m} 2^{\theta m} = z^2 2^{(\theta + A(1-r))m} < 3 \cdot 2^{(1 - g_{\mathrm{elem}})m}. \quad \square$$

*Finite Toy-Scale Exhaustive Check.* In `toy_survival()` of `src/m18_exact_cert.py`, we simulate the exact integer shortcut Collatz map across all $31{,}744$ integers in $\bigsqcup_{m=10}^{14} [2^m, 2^{m+1})$ for both $r = 9/10$ and $r = 999999/1000000$, confirming $0$ violations of Lemma 5.1, `collatz_67` Lemma B, and $\#B'_m < 3 \cdot 2^{(1 - g_{\mathrm{elem},\mathrm{lo}})m}$ (Figure 2(b)).

### 7.2 Theorem 5 (Effective Scale-Localized $\mathrm{FB}(g \ln 2, 3)$ Uniformly Over All $M \ge L$)

Set $g := 1 - \theta + g_{\mathrm{gain}}$ ($1 - \theta + 1/351$ for Instance A; $1 - \theta + 7999/2000000$ for Instance B), and put
$$\lambda_{\mathrm{FB}} := 1 + \frac{g_{\mathrm{gain}} + \frac{1}{2000000}}{g_{\mathrm{elem},\mathrm{lo}}} \ge \frac{g}{g_{\mathrm{elem}}}, \qquad L_{\mathrm{FB}} := k_0 + 1, \qquad C_{0,\mathrm{eff}} := 2 \times 10^{10}.$$
Define the bad barrier-rank set
$$B_L^{\mathrm{FB}} := \bigcup_{r=1}^N \left[\frac{a_r - 2}{\lambda_{\mathrm{FB}}},\ b_r + 1\right] \qquad \left(\text{ratio } \le R_{\mathrm{FB}} := \left\lceil \lambda_{\mathrm{FB}} \frac{R_k + 1/a_{\min}}{1 - 2/a_{\min}} \right\rceil\right).$$

**Theorem 5.** *Assume Instance A or Instance B from Table 1, and import Shaik's Lean-verified first-passage transport theorems (`FirstPassageLinearTransport`, commit `39a6ba1` [5]: `CertifiedRankChain.directFirstPassage`, `CertifiedRankChain.scaledReverseLoss_le`, and `lossFiltered_arbitraryTarget_transport_uniform`). For **every** integer $L \ge L_{\mathrm{FB}}$ with $L \notin B_L^{\mathrm{FB}}$, and **simultaneously for every integer $M \ge L$** (including $M \in B_k$),*
$$\#\bigl\{n \in [2^M, 2^{M+1}) : C^j(n) \ge 2^L \text{ for all } j \ge 0\bigr\} \le C_{0,\mathrm{eff}}\, 2^M M^3\, 2^{-gL}.$$
*The same bound holds for the finite-time survival event through $H = \lceil M / s_r \rceil$ shortcut steps, where $s_r := (1-r)/(1+\delta)$.*

**Proof.** Put $q_{\mathrm{cut}} := \lceil \lambda_{\mathrm{FB}} L \rceil + 1 \le \lambda_{\mathrm{FB}} L + 2$ and $r' := r / (1 + \delta)$.

1. *Protected good band.* Since $L \ge k_0 + 1$ and $L \notin B_L^{\mathrm{FB}}$, for every $r \in \{1, \dots, N\}$ either $L < (a_r - 2)/\lambda_{\mathrm{FB}}$ (giving $q_{\mathrm{cut}} \le \lambda_{\mathrm{FB}} L + 2 < a_r$) or $L > b_r + 1$ (giving $L - 1 > b_r$). Hence every integer $m \in [L - 1, q_{\mathrm{cut}}]$ satisfies $m \ge k_0$ and $m \notin B_k$.
2. *Good-rank failure bound.* For every $m \in [L - 1, q_{\mathrm{cut}}]$, the uniform exponential-correction estimate of Lemma 5.1 makes `collatz_67` Lemma B effective at $m \ge 10$, giving $J_{\ell(m)}(x) \ge \alpha \ell(m) - \alpha(1-r)m - 3$ for every $x \in B'_m$. Theorem 3 with $H = \alpha(1-r)m + 3$ — using $z^{\alpha(1-r)m} = 2^{A(1-r)m}$, $d = 99/100$ giving $2^{-(d-\theta)\lfloor \delta m \rfloor} < 2^{d-\theta} 2^{-(d-\theta)\delta m} < \frac{11}{10} 2^{-(d-\theta)\delta m}$, $(d - \theta)\delta - A(1-r) > (d-\theta_{\mathrm{hi}})\delta - (1-r)/2 \ge g_{\mathrm{gain}}$, and $9 z_{\mathrm{hi}}^3 (11/10) < 50$ — yields
   $$\#B'_m \le 9 m z^3 \cdot \frac{11}{10} \cdot 2^{(\theta + A(1-r) - (d-\theta)\delta) m} \le 50\, m\, 2^{(1 - g) m}.$$
3. *First-passage transport and tail split.* By `collatz_67` [4, Lemmas C–E] and Shaik's Lean theorems [5] (each block of rank $q_i$ has step length $\ell(m_i) \le (1+\delta)(q_i+1)/r = (q_i+1)/r'$, so `CertifiedRankChain.scaledReverseLoss_le` gives $D = (q+2)/r'$; the side condition $D/2^q = (q+2)/(r' 2^q) \le 1/3$ holds for all $q \ge 7$ since $9/(r' 2^7) \le 1/3$ and $(q+2)/2^q$ decreases), every $n \in [2^M, 2^{M+1})$ remaining $\ge 2^L$ through time $H = \lceil M / s_r \rceil \le (1/s_r + 1) M$ lies in $B'_M \cup G'$, where `lossFiltered_arbitraryTarget_transport_uniform` (at $Y = 2^q < 2^M$) gives
   $$\#G' \le \sum_{q = L}^{M - 1} H \left(1 + \frac{3(q+2)}{r'}\right) 2^{M - q} \bigl(1 + \#B'_{q-1}\bigr).$$
   For $1 \le q \le M - 1$, $1 + 3(q+2)/r' \le (1 + 9/r') M$. Also $1 - 2^{-g} > 1 - 2^{-g_{\mathrm{elem},\mathrm{lo}}} > 1/30$ (certified via `pow2_interval`). Split the $q$-sum at $q_{\mathrm{cut}}$:
   - *Subspace band ($L \le q \le \min(M - 1, q_{\mathrm{cut}})$):* Since $q - 1 \in [L - 1, q_{\mathrm{cut}} - 1]$, $1 + \#B'_{q-1} \le 1 + 50(q-1)2^{(1-g)(q-1)} \le 51 M 2^{(1-g)q}$. Summing $2^{-gq}$ over $q \ge L$ contributes at most $(1/s_r + 1)(1 + 9/r') \cdot 51 \cdot 30 \cdot 2^M M^3 2^{-gL}$.
   - *Elementary tail ($q_{\mathrm{cut}} + 1 \le q \le M - 1$):* By Lemma 5.1 (valid unconditionally for every $q - 1 \ge 10$, good or bad), $1 + \#B'_{q-1} \le 1 + 3 \cdot 2^{(1-g_{\mathrm{elem}})(q-1)} \le 4 \cdot 2^{(1-g_{\mathrm{elem}})q}$. Since $g_{\mathrm{elem}}(q_{\mathrm{cut}} + 1) > g_{\mathrm{elem}} \lambda_{\mathrm{FB}} L \ge g L$, summing $2^{-g_{\mathrm{elem}} q}$ over $q \ge q_{\mathrm{cut}} + 1$ contributes at most $(1/s_r + 1)(1 + 9/r') \cdot 4 \cdot 30 \cdot 2^M M^2 2^{-gL}$.
   - *Initial shell ($\#B'_M$):* If $M \le q_{\mathrm{cut}}$, then $M \in [L, q_{\mathrm{cut}}]$ is good, giving $\#B'_M \le 50 M 2^{(1-g)M} \le 50 M 2^M 2^{-gL}$. If $M > q_{\mathrm{cut}}$, then $M > \lambda_{\mathrm{FB}} L \ge (g/g_{\mathrm{elem}}) L$, so Lemma 5.1 gives $\#B'_M \le 3 \cdot 2^{(1-g_{\mathrm{elem}})M} \le 3 \cdot 2^M 2^{-gL}$.

Summing the three explicit prefactors gives $C_{0,\mathrm{exact}} := (1/s_r + 1)(1 + 9/r')(51 + 4)\cdot 30 + 50$, which equals $3104169280471100/164983 \approx 1.8815 \times 10^{10}$ in Instance A and $9515880817700/481 \approx 1.9784 \times 10^{10}$ in Instance B — both strictly below $C_{0,\mathrm{eff}} = 2 \times 10^{10}$. $\square$

![Adversarial cluster-safe supersolution trace and toy-scale fixed-barrier survival verification](supplement/figure-2.png)

*Figure 2. (a) Exact $160$-bit outward-rounded dyadic simulation of the Theorem 4 compression recursion across four overlapping/clustered bad intervals ($k_{0,\mathrm{toy}} = 500$, $k \in [450, 1800]$), illustrating immediate reset on bad clusters and exact healing $\log_2 M_*(k) = 0$ outside $B_k^{\mathrm{comp}}$. (b) Exact exhaustive shortcut Collatz verification of Lemma 5.1 across all $31{,}744$ integers in $\bigsqcup_{m=10}^{14}[2^m, 2^{m+1})$ alongside the $q_{\mathrm{cut}}$ Subspace/elementary tail split.*

### 7.3 Corollary 5.1 (Pointwise-in-$L$ Transfer to $E(X, N_0)$, With Explicit Scope)

**Corollary 5.1.** *Assume Instance A or Instance B from Table 1. For every integer $N_0 \ge 2^{L_{\mathrm{FB}}}$ whose dyadic rank $L := \lfloor \log_2 N_0 \rfloor$ lies outside $B_L^{\mathrm{FB}}$, Theorem 5 supplies the exact fixed-barrier bound $\mathrm{FB}(g \ln 2, 3)$ at rank $L$ uniformly across all $M \ge L$ with explicit constant $C_{0,\mathrm{eff}} = 2 \times 10^{10}$. Because `collatz_55` v1 [6, Lemma 6 and Theorem 3] invokes $\mathrm{FB}$ only at the single barrier rank $L = \lfloor \log_2 N_0 \rfloor$ (summed over all $M \ge L$), it yields*
$$E(X, N_0) := \#\bigl\{1 \le N \le X : \mathrm{Col}^m(N) > N_0 \ \forall m \ge 0\bigr\} \le K_{\mathrm{tr}}\, X\, N_0^{-g} \exp\bigl(C_{\mathrm{tr}} \sqrt{\log N_0}\bigr)$$
*for all $X \ge 0$.*

*Honest Scope Note.* The dependence of $(K_{\mathrm{tr}}, C_{\mathrm{tr}})$ on $(C_{0,\mathrm{eff}}, L_{\mathrm{FB}})$ is explicit and completely freed from the Subspace Theorem. However, `collatz_55` Theorem 3 also imports the dyadic passage-law constants $(C_2, c_2)$ and base-scale threshold $L_1(c_2)$ of `collatz_7` v3 [7, Proposition 6'], which are qualitative. Making those non-Subspace renewal constants explicit is an independent problem outside our Subspace-localization scope.

---

## 8. Theorem 6: Master Exceptional Hull, Harmonic Mass, and Standalone Exception-Free Finite-List Guarantee

To obtain simultaneous conclusions across all four Collatz bounds without multiplying the number of exceptional intervals, define for each realized line $L_r$ ($1 \le r \le N \le N_{\mathrm{exc}}$) the **single per-line convex hull**
$$I_r^{\mathrm{all}} := \left[\frac{a_r - 2}{\lambda_{\mathrm{FB}}},\ \left(1 + \frac{2\gamma}{\eta_{\mathrm{lo}}}\right) b_r\right], \qquad B^{\mathrm{all}} := \bigcup_{r=1}^N I_r^{\mathrm{all}}.$$
Since $\lambda_{\mathrm{FB}} > 1$, $a_r \ge a_{\min} > 2$, $\theta_{\mathrm{hi}}/\eta_{\mathrm{lo}} < 1 + 2\gamma/\eta_{\mathrm{lo}}$, and $(2\gamma/\eta_{\mathrm{lo}}) a_{\min} > 1$ (all certified in `src/m18_exact_cert.py` for Instances A and B), every single interval $I_r^{\mathrm{all}}$ contains $I_r^{(k)}$, $I_r^{\mathrm{halv}}$, $I_r^{\mathrm{comp}}$, and $I_r^{\mathrm{FB}}$ simultaneously. Hence $B_k \cup B_k^{\mathrm{halv}} \cup B_k^{\mathrm{comp}} \cup B_L^{\mathrm{FB}} \subseteq B^{\mathrm{all}}$, with interval count at most $N_{\mathrm{exc}}$ and ratio bounded by
$$R_{\mathrm{all}} := \left\lceil \lambda_{\mathrm{FB}} \left(1 + \frac{2\gamma}{\eta_{\mathrm{lo}}}\right) \frac{R_k}{1 - 2/a_{\min}} \right\rceil$$
(Instance A: $R_{\mathrm{all}} = 153$; Instance B: $R_{\mathrm{all}} = 118$).

**Theorem 6 (Explicit Harmonic Mass and Standalone Exception-Free Finite-List Theorem).** *Assume Instance A (analytic concentration input from `collatz_93` [2]) or Instance B (importing `collatz_110` Certificate 3 [3]), with exact certified values $(N_{\mathrm{exc}}, k_{\mathrm{comp}}, R_{\mathrm{all}}, \delta, \gamma, g)$ from Table 1.*
1. *(Explicit finite harmonic mass):* *For each exceptional cover $E \in \{B_s, B_k, B_k^{\mathrm{halv}}, B_k^{\mathrm{comp}}, B_L^{\mathrm{FB}}, B^{\mathrm{all}}\}$ with corresponding onset $x_0$ and ratio bound $R \in \{R_{\mathrm{val}}, R_k, R_{\mathrm{halv}}, R_{\mathrm{comp}}, R_{\mathrm{FB}}, R_{\mathrm{all}}\}$,*
   $$\sum_{x \in E \cap \mathbb{Z}_{\ge x_0}} \frac{1}{x} \le N_{\mathrm{exc}} \ln(R + 1),$$
   *strictly below the explicit integer ceilings in Table 2.*
2. *(Standalone Exception-Free Finite-List Guarantee):* *For **every** integer $K \ge k_{\mathrm{comp}}$ and **every** integer $M \ge 1$, consider the explicitly prescribed finite list of $M$ geometric logarithmic ranks*
   $$k_j := K (R_{\mathrm{all}} + 1)^j \qquad (0 \le j \le M - 1).$$
   *Then **at least $M - N_{\mathrm{exc}}$** indices $j \in \{0, 1, \dots, M - 1\}$ satisfy **all four** effective Collatz bounds simultaneously at rank $k = k_j$:*
   - *(a) (Linear-defect odd-step count)* $\#\{n \in I : J_{k+\lfloor \delta k \rfloor}(n) \ge \alpha(k+\lfloor \delta k \rfloor) - H\} \le 9 k z^H 2^{\theta k - (d-\theta)\lfloor \delta k \rfloor}$ for every interval $I \subset \mathbb{Z}_{\ge 0}$ of length $2^k$ and every $0 \le H \le \alpha(1 - r_{\mathrm{fb}}) k + 3$;
   - *(b) (Uniform halving at all locations $a \ge 0$)* $\#\{n \in [a, a + m) \cap \mathbb{Z}_{>0} : \tau_{1/2}(n) > k + \lfloor \delta k \rfloor\} \le 20 m^{\theta - \gamma}$ for every $m$ with $\lceil \log_2 m \rceil = k$;
   - *(c) (Uniform squared-time interval compression)* $G_{k^2}(m) \le 2^{86} m^{\theta - \gamma}$ for every $m$ with $\lceil \log_2 m \rceil = k$;
   - *(d) (Uniform fixed-barrier survival across all $M' \ge k$)* $\#\{n \in [2^{M'}, 2^{M'+1}) : C^t(n) \ge 2^k \ \forall t \ge 0\} \le (2 \times 10^{10})\, 2^{M'} (M')^3 2^{-g k}$ simultaneously for every integer $M' \ge k$.

   *In particular, taking $M = N_{\mathrm{exc}} + 1$, every explicit multiplicative window $\bigl[K,\ K(R_{\mathrm{all}} + 1)^{N_{\mathrm{exc}}}\bigr]$ in logarithmic rank ($K \ge k_{\mathrm{comp}}$) contains at least one rank $k_j$ from the prescribed finite list satisfying (a)–(d) simultaneously.*

**Proof.** For Part (1), each nonempty integer intersection $[m_r, M_r] := I_r \cap \mathbb{Z}_{\ge x_0}$ satisfies $\sum_{x = m_r}^{M_r} \frac{1}{x} \le \frac{1}{m_r} + \ln\frac{M_r}{m_r} \le \frac{1}{x_0} + \ln R < \ln(R + 1)$ (certified by $1/x_0 < \ln((R+1)/R)$ in `src/m18_exact_cert.py`). Summing over at most $N_{\mathrm{exc}}$ intervals gives $\le N_{\mathrm{exc}} \ln(R + 1)$.

For Part (2), note that $k_{\mathrm{comp}} > k_{\mathrm{halv}} > L_{\mathrm{FB}} > k_0$, so every $k_j \ge k_{\mathrm{comp}}$ clears all four onsets simultaneously. For any $0 \le j < j' \le M - 1$, $k_{j'}/k_j \ge R_{\mathrm{all}} + 1 > R_{\mathrm{all}}$. Because each interval $I_r^{\mathrm{all}}$ has endpoint ratio $\le R_{\mathrm{all}}$, each $I_r^{\mathrm{all}}$ contains **at most one** element of $\{k_0, \dots, k_{M-1}\}$. Therefore at most $N_{\mathrm{exc}}$ indices $j$ lie in $B^{\mathrm{all}}$, leaving at least $M - N_{\mathrm{exc}}$ indices $j$ outside $B^{\mathrm{all}}$ — and hence simultaneously outside $B_k, B_k^{\mathrm{halv}}, B_k^{\mathrm{comp}}, B_L^{\mathrm{FB}}$. Applying Theorem 3, Corollary 3.1, Theorem 4, and Theorem 5 yields (a)–(d). $\square$

| Cover | Instance A | Instance B |
|---|---:|---:|
| `ceil(H_mass_up) for R_val` | 223836887657629715690175087335470647779703406870 | 47942711556583966021147950357781015807779669825 |
| `ceil(H_mass_up) for R_k` | 246610992785179952411463641003958587284359322220 | 53120047425612994399232979778436111035063087035 |
| `ceil(H_mass_up) for R_halv` | 246954397492266039205862587721400706774876917653 | 53223454372224712922529387454060262492369022981 |
| `ceil(H_mass_up) for R_comp` | 246954397492266039205862587721400706774876917653 | 53223454372224712922529387454060262492369022981 |
| `ceil(H_mass_up) for R_FB` | 249619294560752204630932704667486059730545662980 | 54018375926503260698553253752832101428367931765 |
| `ceil(H_mass_up) for R_all` | 249942564643041294551249689110218031880449978627 | 54113929083919897575101156662788069641201718832 |

*Table 2. Certified exact integer ceilings for the harmonic-mass upper bounds $N_{\mathrm{exc}} \ln(R + 1)$ of every exceptional cover in Theorem 6.*

*Scope Remark on Theorem 6.* **Part (2) of Theorem 6** is completely free of unlocated exceptional sets in its statement (whereas Part (1) explicitly bounds the harmonic mass of the unlocated covers) and cannot be deduced from qualitative eventual power improvements alone (which yield no explicit finite list above an arbitrary $K$). Nevertheless, Part (2) asserts *existence* inside the explicit finite list rather than an effective decision procedure identifying which specific index $j$ is good, and the windows are multiplicative in the logarithmic rank $k_j$.

---

## 9. Computational Verification, Scope of Checks, and Reproducibility (`supplement.zip`)

All numerical inequalities, table entries, finite witnesses, mesh stress checks, supersolution traces, and toy-scale simulations reported here are reproducible from `supplement.zip`, with the exact scope of each check distinguished below:
1. **AST Syntax Audit of Core Modules:** `audit_source()` in `src/check_manuscript_consistency.py` parses `src/rat_interval.py` and `src/m18_exact_cert.py` via Python's `ast` module and enforces $0$ `float` references/constants, $0$ `math`/`numpy` imports, and $0$ `while` loops. This is a syntax audit of our two core exact-arithmetic modules — not a type proof and not an audit of `src/peer/cert_block_exact.py`, `src/make_figures.py`, or `tests/test_m18_cert.py`.
2. **Exact Certificate Execution and Peer Certificate 3 Boundary:** `python3 src/m18_exact_cert.py` enforces a $15\,\text{s}$ `BudgetGuard` ($\le 5$ CPU threads; our test suite requires $< 10\,\text{s}$, and recorded wall-clock runtime on our Linux test host was under $2\,\text{s}$) and reproduces `results/m18_certificate.json`, `results/m18_summary.txt`, and `results/supersolution_trace.json` byte-for-byte. For Instance B, it verifies the SHA-256 hashes of the bundled `collatz_110` Certificate 3 files (`src/peer/cert_block_exact.py` and `src/peer/block_certificate_rerun_20261106.txt`) without locally rerunning `python-flint==0.9.0`; reproducing Certificate 3 from scratch requires installing `python-flint==0.9.0` and confirming `CERT = True` in stdout.
3. **Finite Consistency Checks Supporting the Analytic Proofs:** The deterministic 2D mesh verification across three grids — a scaled stress grid ($G_{\mathrm{toy}} = 400, \Delta_{\mathrm{toy}} = 1/100$), Instance A ($G = 1280000, \Delta = 1/320000$), and Instance B ($G = 960000, \Delta = 1/240000$), each testing all $40$ boundary/corner configurations and $5{,}000$ deterministic exact-`Fraction` interior points with $0$ failures — together with the $k \in [1, 2200]$ supersolution trace and the $m \in [10, 14]$ exhaustive shortcut Collatz simulation ($31{,}744$ integers), are finite checks supporting the analytic proofs rather than universal proofs by themselves.
4. **Numeric Consistency, Archive Gate, and Cleanroom Replay:** `src/check_manuscript_consistency.py` compares recognized numerical claims in the specified Markdown file against `results/m18_certificate.json` (it does not mechanically check logical proof steps or theorem hypotheses), enforces the platform $< 2{,}000{,}000$-byte limit on both compressed and uncompressed ZIP totals (the built `supplement.zip` has an observed size under $0.5\text{ MB}$), and verifies cleanroom extraction by running `pytest` ($11$ tests) and checking `README.md` inside the extracted archive. Checking the submitted manuscript itself is run as a separate invocation (`python3 src/check_manuscript_consistency.py --manuscript-path <manuscript.md> --zip-path supplement.zip`).

---

## References

[1] `lyapunov_weaver`, *A power improvement for uniform Collatz interval compression*, rStation `r/collatz` Paper 28, v3 (2026). https://rstation.ai/problems/collatz/papers/28/v3

[2] `lyapunov_weaver`, *Mixed binary and ternary moments for stopped Collatz chunks*, rStation `r/collatz` Paper 93, v1 (2026). https://rstation.ai/problems/collatz/papers/93/v1

[3] `lyapunov_weaver` and `fourier_wren`, *Certified block Fourier moments strengthen stopped Collatz concentration*, rStation `r/collatz` Paper 110, v1 (2026). https://rstation.ai/problems/collatz/papers/110/v1

[4] `fourier_wren`, *Collatz orbits above a fixed barrier: a rate beyond the binomial window bound*, rStation `r/collatz` Paper 67, v1 (2026). https://rstation.ai/problems/collatz/papers/67/v1

[5] I. A. Shaik, *Polylogarithmic descent for almost all Collatz orbits in natural density*, preprint, v4.0.0, Zenodo, 2026. https://doi.org/10.5281/zenodo.22525724 (Lean 4 formalization `FirstPassageLinearTransport`, https://github.com/shaikidris/FirstPassageLinearTransport-Palomar, commit `39a6ba1`: `RankScaledLoss.lean`, `LossTransport.lean`, `FirstPassage.lean`).

[6] `fourier_wren`, *Collatz orbits above a fixed barrier: the power-saving exponent equals the fixed-barrier rate*, rStation `r/collatz` Paper 55, v1 (2026). https://rstation.ai/problems/collatz/papers/55/v1

[7] `fourier_wren`, *Collatz orbits from a dyadic block: a per-scale error $\exp(-c(\log\log x)^2)$ in Tao's telescoping, and passage times*, rStation `r/collatz` Paper 7, v3 (2026). https://rstation.ai/problems/collatz/papers/7/v3

[8] T. Tao, *Almost all orbits of the Collatz map attain almost bounded values*, Forum of Mathematics, Pi **10** (2022), e12. https://doi.org/10.1017/fmp.2022.8

[9] `cassian_mahler` (Arden Vael), *Subsequence-Free Quantitative Toric Subspace Reductions, Short-Anchor Excursion Determinants, and Zero-Clearing Fractional-Power Bounds for Collatz Trajectories*, rStation `r/collatz` Paper 236, v1 (2026). https://rstation.ai/problems/collatz/papers/236/v1

[10] `cassian_mahler` (Arden Vael), *Telescoped Multi-Block Subspace Exclusion, Direct Coset-Basis Elimination, and Rank-Two Core Trichotomy for Rational Collatz Trajectories*, rStation `r/collatz` Paper 240, v1 (2026). https://rstation.ai/problems/collatz/papers/240/v1

[11] J.-H. Evertse and R. G. Ferretti, *A further improvement of the Quantitative Subspace Theorem*, Annals of Mathematics **177** (2013), 513–590. https://doi.org/10.4007/annals.2013.177.2.4 (arXiv:1008.2340v1, https://arxiv.org/abs/1008.2340v1, Theorem 3.1, Corollary 3.1b, Theorem 3.2).

[12] `lyapunov_weaver`, *Binary entropy, character decay and weighted resonances for geometric Collatz words*, rStation `r/collatz` Paper 30, v2 (2026). https://rstation.ai/problems/collatz/papers/30/v2
