# Four-Regime Spectral Phase Diagram of the Prime-Power Divisibility Operator, Sieve-Free Bi-Quadratic Character–Weil Positivity past $P > q$, and Unconditional Extremal Zero Spread

## 1. Introduction

Positivity criteria for single $L$-functions—such as Weil's explicit formula with compactly supported test functions or the tilted modular-folded theta-correlation truncations analyzed in [1, 2] (which are distinct from the divisibility-matrix operators studied here)—confront two structural limitations inside the critical strip: single-$L$-function finite-support certificates either rely conditionally on the Riemann Hypothesis (RH) / Generalized Riemann Hypothesis (GRH) to control non-critical-line zero terms, or remain confined to short logarithmic horizons before truncation tails overwhelm the spectral signal. A complementary, entirely unconditional line of inquiry couples the entire family of primitive Dirichlet $L$-functions $L(s,\chi)$ modulo a prime $q$ via an explicit bi-quadratic character weight.

For a prime modulus $q \ge 3$, an integer $2 \le N < q$, and a unit vector $c = (c_1, \dots, c_N) \in \mathbb{C}^N$ orthogonal to the constant vector $\mathbf{1} = (1,\dots,1)$ (so $\sum_{j=1}^N c_j = 0$ and $\|c\|_2 = 1$), consider the Dirichlet polynomial $D_c(\chi) = \sum_{j=1}^N c_j \chi(j)$ and the nonnegative family weights
$$p_c(\chi) := \frac{|D_c(\chi)|^2}{q-1} \qquad (\chi \bmod q,\ \chi \ne \chi_0).$$
Because $c \in \mathbf{1}^\perp$ kills the principal character ($D_c(\chi_0) = 0$) and $N < q$, orthogonality of Dirichlet characters makes $p_c$ an exact probability distribution on the $q-2$ non-principal (all primitive) characters modulo $q$: $\sum_{\chi \ne \chi_0} p_c(\chi) = \|c\|_2^2 = 1$. Averaging Weil's explicit formula (at $\sigma = \frac12$) or a smoothed logarithmic-derivative integral (at $\sigma = 1$) against $p_c(\chi)$ converts the character-weighted prime-power sum into the quadratic form of two explicit $N \times N$ Hermitian matrices: the **prime-power divisibility operator** $T_N^{(\Phi)}(\sigma)$, whose $(j,k)$-entry couples integers $j, k \in \{1,\dots,N\}$ with $j/k$ or $k/j$ a prime power $p^r \le P$, and an arithmetic **wrap-around remainder** $W_{q,N,P}^{(\sigma)}(\Phi)$ encoding modular congruences $kn \equiv j \pmod q$ with $kn > N$.

This paper establishes a unified, unconditional theory of the operator family $T_N(\sigma)$ and its bi-quadratic character-family coupling across four main theorems:

1. **Theorem 1 (Four-Regime Spectral Phase Diagram of $T_N(\sigma)$ and Primon Fock-Space Constant $C_*(\sigma)$).** For the unweighted prime-power divisibility matrix $T_N(\sigma)$ on $\mathbb{C}^N$ ($\sigma \ge \frac12$), we establish all four spectral regimes:
   - **Critical line ($\sigma = \frac12$):** Every $N \ge 2$ satisfies the strict, zero-PNT bound $\|T_N(\frac12)\|_{\mathrm{op}} = \lambda_{\max}(T_N(\frac12)) < \frac12 \log N$, proved via Chebyshev's 30-identity, Robbins's Stirling bounds, and pure `mpmath.iv` interval arithmetic (`dps = 60`) on $2 \le m \le 1000$. Furthermore, $\lambda_{\max}(T_N(\frac12)) \ge \frac12 \log N - \frac{\gamma}{2} - O(\frac{1}{\log N})$, while on the bipartite squarefree restriction $T_N^{\mathrm{sf}}(\frac12)$ the 1D $p$-adic Primon weight $r_p^* = \frac{p}{2}(\sqrt{1+4/p}-1)$ strictly improves the naive weight $\mu^2(j)j^{-1/2}$ (defect $-\frac{\zeta'}{\zeta}(2) \approx 0.569961$) down to the exact Primon defect $\Delta_{\mathrm{sf}} \approx 0.544095$, and the alternating-sign Primon Hamiltonian yields $-\lambda_{\min}(T_N(\frac12)) \ge \frac12\log N - \frac{\gamma}{2} - \Delta_{\mathrm{alt}} - O(\frac{1}{\log N})$ with $\Delta_{\mathrm{alt}} \approx 0.539348 < \Delta_{\mathrm{sf}}$.
   - **Critical strip ($\frac12 < \sigma < 1$):** Passing to the Primon Fock space $\ell^2(\mathbb{N}) \cong \bigotimes_p \ell^2(\mathbb{Z}_{\ge 0})$, the prime-only operator $T_\infty^{(1)}(\sigma) - \lambda\operatorname{diag}(\log n)$ decouples completely across primes into discrete half-line Wannier–Stark ladders whose ground-state energy $h(u)$ is the unique largest real root of the Bessel equation $J_{h(u)/u - 1}(1/u) = 0$. Combining this exact factorization with a 3-line second-moment bound $\mathbb{E}_u[A^2] < 1/u^2$, we prove the unconditional variational equivalence $\|T_N^{(1)}(\sigma)\|_{\mathrm{op}} = \inf_{\lambda > 0}\bigl(\lambda\log N + \sum_p \frac{\log p}{p^\sigma}h(\lambda p^\sigma)\bigr) - O_\sigma((\log N)^{(1-\sigma)/3})$ (without PNT) and the unconditional two-sided asymptotic
     $$\bigl\|T_N(\sigma)\bigr\|_{\mathrm{op}} = C_*(\sigma)\,(\log N)^{1-\sigma}\left(1 + O_\sigma\!\left(\exp\!\bigl(-c_\sigma\sqrt{\log\log N}\bigr)\right)\right),$$
     with explicit closed-form Beta/Fubini brackets on $I(\sigma)$ and $C_*(\sigma)$ (e.g., $C_*(0.75) = 4.09108\dots$), together with the bounded $r \ge 2$ shift $O_\sigma(1)$ and exact unitary invariance under $t$-twists $n^{-it}$.
   - **Boundary line ($\sigma = 1$):** Both extreme eigenvalues satisfy $\lambda_{\max}(T_N(1)) = \log\log N + O(\log\log\log N)$ and $\lambda_{\min}(T_N(1)) = -\log\log N + O(\log\log\log N)$, proved unconditionally using the Primon Fock-space upper bound and smooth-box trial vectors.
   - **Absolute-convergence half-plane ($\sigma > 1$):** $\|T_N(\sigma)\|_{\mathrm{op}} \to -\frac{\zeta'}{\zeta}(\sigma)$ monotonically from below as $N \to \infty$.

2. **Theorem 2 (Bi-Quadratic Character–Weil Identity, Universal Sieve-Free Wrap-Around Bound, and $NP = q$ Spectral Gap).** For any prime $q \ge 5$, $2 \le N < q/2$, admissible even $C_c^2$ test function $\Phi$ supported on $[-\log P, \log P]$ ($\Phi(0)=1$, $\widehat\Phi \ge 0$), and unit vector $c \in \mathbf{1}^\perp$:
   - The family-averaged Weil zero sum satisfies the exact identity
     $$\sum_{\chi \ne \chi_0} p_c(\chi)\,W_\chi(\Phi) = W_{\mathrm{arch}}^{\mathrm{avg}}(q;\Phi) - 2\langle c, T_N^{(\Phi)}(\tfrac12) c\rangle - \langle c, W_{q,N,P}^{(\frac12)}(\Phi) c\rangle,$$
     where $W_{q,N,P}^{(\frac12)}(\Phi) \equiv 0$ identically whenever $N p_{\max}(P) < q$ and $W_{\mathrm{arch}}^{\mathrm{avg}}(q;\Phi) = \log\frac{q}{2\pi} + \frac{1}{2\pi}\int_{\mathbb{R}} \widehat\Phi(t)\operatorname{Re}\psi_\Gamma(\tfrac12+it)\,dt$ uses Gauss's duplication formula via exact parity balance ($\sum_{\chi\text{ even}} p_c(\chi) = \sum_{\chi\text{ odd}} p_c(\chi) = \frac12$).
   - Across the entire range $\sigma \in [\frac12, 1]$ and **all** $P \ge 2$ (including $P > q$, where diagonal congruences $p^r \equiv 1 \pmod q$ activate), the wrap-around operator obeys a 6-line sieve-free Schur bound without Brun–Titchmarsh or Bombieri–Vinogradov:
     $$\|W_{q,N,P}^{(\sigma)}(\Phi)\|_{\mathrm{op}} \le \begin{cases}\dfrac{2\sqrt{2}\,\|\Phi\|_\infty\,N\,P^{1-\sigma}\sqrt{\log P\cdot\log(NP)}}{(1-\sigma)\,q} & (\frac12 \le \sigma < 1),\\[10pt] \dfrac{2\sqrt{2}\,\|\Phi\|_\infty\,N\sqrt{\log P\cdot\log(NP)}\,\log(eNP/q)}{q} & (\sigma = 1,\ NP \ge q).\end{cases}$$
   - Consequently, at $\sigma = \frac12$, unconditional family Weil positivity holds throughout $N^2 P \ll q^2 / (\log q)^2$ (strictly past $P = q$ for $N \ll \sqrt{q}/\log q$). Moreover, on the exact zero-wrap boundary $NP = q$ ($N = q^\alpha$, $P = q^{1-\alpha}$), Beckner–Brascamp–Lieb sharp Young convolution bounds yield a strict cap $\|f * g\|_2^2 \le \frac{2}{3\sqrt{3}} \approx 0.384900$ for auto-correlation kernels $\Phi = g * \tilde g$ ($\|f\|_2 = \|g\|_2 = 1$) evaluated on the smooth Mellin-profile trial class $c_j \propto j^{-1/2} f(\log j / \log q)$, together with the strict budget-splitting inequality $\|f * h\|_2^2 + \|h\|_1^2 < 1$ on $(0, 1)$.

3. **Theorem 3 (Unconditional Fejér Extremal Low-Lying Zero Spread).** Optimizing the Fejér kernel $\Phi_\beta(u) = (1 - |u|/(\beta\log q))_+$ along the wrap-controlled boundary $N^2 P = q^2/(\log q)^4$ ($\beta = 2 - 2\alpha$) reduces the continuum limit of $2T_N^{(\Phi_\beta)}(\frac12)$ on $(0, \frac23]$ to a 4-line boundary-value ODE yielding the exact transcendental dispersion law
   $$x\tan x = \frac{\alpha}{4 - 5\alpha}, \qquad \lambda(\alpha) = \frac{\alpha^2}{2(2 - 2\alpha)x^2},$$
   whose unique maximum on $(0, \frac23]$ is attained at $\alpha_* = 0.6290479050749301\dots$, $\beta_* = 2 - 2\alpha_* = 0.7419041898501398\dots$, $x_* = 0.7656266795262998\dots$, giving $\lambda_* = 0.4549414461791897\dots$. Using explicit discrete cosine trial vectors projected onto $\mathbf{1}^\perp$ (and their Liouville twists), we prove unconditionally—with zero GRH and zero sieves—that for all sufficiently large primes $q$,
   $$\min_{\chi \ne \chi_0} W_\chi(\Phi_{\beta_*}) \le (1 - \lambda_* + o(1))\log q \approx (0.54506 + o(1))\log q, \qquad \max_{\chi \ne \chi_0} W_\chi(\Phi_{\beta_*}) \ge (1 + \lambda_* - o(1))\log q \approx (1.45494 - o(1))\log q.$$

4. **Theorem 4 (Unconditional $\sigma = 1$ Polynomial-Scale Resonance Identity).** At $\sigma = 1$, because $\|W_{q,N,P}^{(1)}(\Phi_P)\|_{\mathrm{op}} = O(N(\log(NP))^2/q)$ has only *logarithmic* dependence on $P$, the wrap-around error remains $o(1)$ even at **polynomial** prime horizons $P = \lfloor q^A\rfloor$ (for any fixed $A > 0$, taking $N = \lfloor q/(\log q)^4\rfloor$ and any fixed rescaled admissible profile $\Phi_P(u) = \phi_0(u/\log P)$). Averaging the smoothed logarithmic derivative against $p_c(\chi)$ at any fixed height $t_0 \in \mathbb{R}$ delivers an exact unconditional identity and proves that for all sufficiently large primes $q$ there exist primitive characters $\chi_+, \chi_- \pmod q$ satisfying the two-sided extreme-value bounds
   $$\frac{1}{2\pi}\int_{\mathbb{R}} \widehat\Phi_P(t - t_0)\left(-\operatorname{Re}\frac{L'}{L}(1 + it, \chi_+)\right)dt \ge \log\log q - \log\log\log q - O_{A,\phi_0}(1),$$
   $$\frac{1}{2\pi}\int_{\mathbb{R}} \widehat\Phi_P(t - t_0)\left(-\operatorname{Re}\frac{L'}{L}(1 + it, \chi_-)\right)dt \le -\bigl(\log\log q - \log\log\log q\bigr) + O_{A,\phi_0}(1).$$

Finally, in **Section 7 (Remark on Position–Momentum Gauss Duality and Finite-$q$ Wrap-Around Diagnostics)**, we record the exact additive–multiplicative Gauss-duality identity $|D_c(\chi)|^2 = |D_{\hat c}(\overline\chi)|^2$ and present a finite-$q$ numerical diagnostic at $q=251, N=120, P=2000$ contrasting the large wrap-around cancellation of a smooth Hann-sine dipole ($> 50{,}850\times$ below the uniform Schur bound) against flat-spectrum multiplicative amplifiers.

### Epistemic Separation & Verification Scope

Throughout this manuscript we strictly separate three layers of evidence:
- **(I) Proved Analytic Theorems:** Theorems 1, 2, 3, and 4 (including the zero-PNT Chebyshev 30-identity reduction to $2 \le m \le 1000$, the Primon Fock-space Bessel-zero factorization and variational equivalence, the geometric Primon product-state lower bound for $\sigma > 1$, the universal Schur wrap-around bound, Corollary 2B's Beckner–Brascamp–Lieb spectral gap on the smooth Mellin-profile class, the ODE proof of $\lambda(\alpha)$ on $(0, \frac23]$, the $O(1)$ projection/discretization bounds in Theorem 3, and the $\sigma=1$ polynomial-scale resonance theorem).
- **(II) Rigorous Interval-Arithmetic Certifications:** Pure `mpmath.iv` (`dps = 60`) verification of $B(1000) < -0.0553$ and the finite check $\sum_{n \le m} \Lambda(n)/n - \log m \le -0.34657359 < 0$ for all integers $2 \le m \le 1000$ in Theorem 1(a1).
- **(III) Numerical Corroborations & Diagnostics:** High-precision numerical quadrature tables of $I(\sigma)$ and $C_*(\sigma)$, finite-$N$ eigenvalue diagnostics (including the geometric Primon state at $\sigma = 3/2$), bounded-grid truncated zero-sum and Hurwitz Euler–Maclaurin corroborations at $q = 13$ (note that locating critical-line zeros by sign changes on a bounded grid and truncating the zero sum is a finite-instance corroboration, not a completeness or infinite-tail certificate), $200\times 200$ discretization checks of $\lambda(\alpha)$ past $\alpha = \frac23$, and the $q = 251$ Gauss-duality comparison in Section 7. The standalone `pytest` suite (`verify_paper_xvii.py` in `supplement.zip`) runs 8 tests (`8 passed, 0 skipped, 0 warnings`) in an isolated directory; it certifies the finite interval checks and corroborates concrete instances of displayed identities and inequalities, rather than acting as a formal proof assistant for universal theorems.

### Comparison with Prior Literature

| Reference | Object & Regime | Hypotheses | Relation to Present Paper |
| :--- | :--- | :--- | :--- |
| Hilberdink (2009) [3]; Bondarenko–Seip (2017) [4]; de la Bretèche–Tenenbaum (2019) [5] | GCD sums $\sum \frac{\gcd(m,n)^{2\sigma}}{(mn)^\sigma}$ and extreme values of $|\zeta(\sigma+it)|$ | Unconditional | Studies dense GCD/LCM matrices; our Theorem 1 solves the sparse *prime-power* divisibility operator $T_N(\sigma)$ across all four $\sigma$-regimes, uncovering the exact Wannier–Stark Bessel-zero constant $C_*(\sigma)$ for $\frac12 < \sigma < 1$ and the Primon squarefree defect $\Delta_{\mathrm{sf}}$. |
| Hilberdink–Pushnitski (2023) [6] | Spectral asymptotics of LCM matrices | Unconditional | Important methodological precedent for prime-indexed tensor decomposition and multiplicative Toeplitz operators; here we analyze the distinct sparse operator $T_N(\sigma)$ with von Mangoldt prime-power weights $\frac{\Lambda(k/j)}{2(k/j)^\sigma}$ coupled directly to Weil's explicit formula. |
| Soundararajan (2008) [7]; Aistleitner–Mahatab–Munsch (2019) [8]; Yang (2023) [9] | Resonance method for extreme values of $|\zeta(\sigma+it)|$, $|L(1,\chi)|$, and $-\operatorname{Re}\frac{L'}{L}(1,\chi)$ | Unconditional | Uses multiplicative resonators for $\log|L|$ and unsmoothed $-\operatorname{Re}\frac{L'}{L}(1,\chi)$ (Yang [9, Theorems 1.3 & 1.8] proves unsmoothed positive extremes $\log\log q + \log\log\log q + O(1)$ and all-direction leading order $\log\log q$). Theorem 4 complements these unsmoothed results with an exact finite-modulus *smoothed* identity at arbitrary fixed height $t_0 \in \mathbb{R}$, prescribed rescaled kernel $\Phi_P$ of polynomial support $P = \lfloor q^A\rfloor$, explicit Schur remainder $O_A((\log q)^{-1})$, and direct coupling to $T_N(1)$. |
| Hughes–Rudnick (2003) [10]; Fiorilli–Miller (2015) [11]; Drappeau–Pratt–Radziwiłł (2023) [12] | One-level density of Dirichlet $L$-functions $L(s,\chi)$ | Unconditional for [12] (explicitly allowing complex $\gamma_\chi$ as in (4.1), via Kloosterman/dispersion estimates); GRH for [10, 11] | Computes *unweighted* family averages of $W_\chi(\Phi)$ for support up to $2 + \delta$. Theorems 2–3 differ by introducing *fixed-modulus bi-quadratic probability reweighting* $p_c(\chi)$ (no $q$-averaging) to extract unconditional extremal *spread* ($\min_\chi$ vs. $\max_\chi$) and family Weil positivity past $P > q$ via a 6-line sieve-free Schur bound. |
| Papers `riemann_hypothesis_274` v1 [1] & `riemann_hypothesis_277` v1 [2] | Single-$L$-function unfolded & modular-folded Lavrik theta-correlation truncations | Conditional on RH/GRH inside the strip; finite $M$-horizon | Prior rStation work on single-$L$-function theta truncations (not divisibility matrices); the present paper introduces the unrelated prime-power divisibility operator $T_N(\sigma)$ and unconditional family-coupled positivity across all primitive $\chi \pmod q$. |

---

## 2. Preliminaries and Notation

Throughout, $p$ denotes a rational prime, $\Lambda(n)$ the von Mangoldt function ($\Lambda(p^r) = \log p$ for $r \ge 1$, and $0$ otherwise), $\psi(x) = \sum_{n \le x}\Lambda(n)$, $\theta(x) = \sum_{p \le x}\log p$, $\mu(n)$ the Möbius function, $\lambda_{\mathrm{L}}(n) = (-1)^{\Omega(n)}$ the Liouville function, $\gamma = 0.5772156649\dots$ Euler's constant, and $\psi_{\Gamma}(z) = \Gamma'(z)/\Gamma(z)$ the digamma function.

For an integer $N \ge 2$, a real parameter $\sigma \ge \frac12$, and a bounded even function $\Phi : \mathbb{R} \to \mathbb{R}$ (taking $\Phi \equiv 1$ when omitted), the **prime-power divisibility operator** $T_N^{(\Phi)}(\sigma) \in \mathbb{R}^{N \times N}$ is the real symmetric matrix with entries
$$\bigl(T_N^{(\Phi)}(\sigma)\bigr)_{j,k} := \begin{cases} \dfrac{\Lambda(k/j)\,\Phi(\log(k/j))}{2\,(k/j)^\sigma} & \text{if } j \mid k \text{ and } j < k,\\[8pt] \dfrac{\Lambda(j/k)\,\Phi(\log(j/k))}{2\,(j/k)^\sigma} & \text{if } k \mid j \text{ and } k < j,\\[8pt] 0 & \text{otherwise,} \end{cases} \qquad (1 \le j, k \le N).$$
When $\Phi \equiv 1$, we omit the superscript and write $T_N(\sigma)$. We decompose $T_N(\sigma) = T_N^{(1)}(\sigma) + T_N^{(\ge 2)}(\sigma)$, where $T_N^{(1)}(\sigma)$ retains only prime ratios $k/j = p$ or $j/k = p$ ($r=1$) and $T_N^{(\ge 2)}(\sigma)$ retains proper prime powers $p^r$ ($r \ge 2$). We also denote by $T_N^{\mathrm{sf}}(\sigma)$ the principal submatrix of $T_N(\sigma)$ indexed by squarefree integers $S_N := \{1 \le j \le N : \mu^2(j) = 1\}$. On $S_N$, no two squarefree integers have ratio $p^r$ with $r \ge 2$, so $T_N^{\mathrm{sf}}(\sigma)$ contains only prime ratios $p$, and both $T_N^{(1)}(\sigma)$ and $T_N^{\mathrm{sf}}(\sigma)$ are bipartite with respect to the parity of $\Omega(j)$ (so their spectra are symmetric about $0$: $\lambda_{\min} = -\lambda_{\max}$).

For $t_0 \in \mathbb{R}$, the $t_0$-twisted Hermitian operator $T_N^{(\Phi)}(\sigma; t_0)$ has entries
$$\bigl(T_N^{(\Phi)}(\sigma; t_0)\bigr)_{j,k} = \bigl(T_N^{(\Phi)}(\sigma)\bigr)_{j,k} \cdot (j/k)^{-it_0} = \bigl(D_{t_0} T_N^{(\Phi)}(\sigma) D_{t_0}^*\bigr)_{j,k},$$
where $D_{t_0} := \operatorname{diag}(1^{-it_0}, 2^{-it_0}, \dots, N^{-it_0})$ is unitary; hence $T_N^{(\Phi)}(\sigma; t_0)$ is isospectral to $T_N^{(\Phi)}(\sigma)$ for every $t_0 \in \mathbb{R}$.

An **admissible Weil test function** of logarithmic support $L = \log P > 0$ ($P \ge 2$) is an even function $\Phi \in C_c^2([-L, L])$ normalized by $\Phi(0) = 1$, with Fourier transform
$$\widehat\Phi(t) := \int_{\mathbb{R}} \Phi(u)\,e^{-itu}\,du \ge 0 \qquad (t \in \mathbb{R}),$$
so that $\frac{1}{2\pi}\int_{\mathbb{R}} \widehat\Phi(t)\,dt = \Phi(0) = 1$. The piecewise linear Fejér kernel $\Phi_L(u) = (1 - |u|/L)_+$ has $\widehat\Phi_L(t) = \frac{4\sin^2(Lt/2)}{Lt^2} \ge 0$ in $L^1(\mathbb{R})$ with $O(t^{-2})$ decay, so Weil's explicit formula holds for $\Phi_L$ as well by standard $C_c^2$ mollification.

---

## 3. Theorem 1: Four-Regime Spectral Phase Diagram of $T_N(\sigma)$ and the Primon Fock-Space Constant $C_*(\sigma)$

### Statement of Theorem 1

**Theorem 1 (Four-Regime Spectral Phase Diagram of $T_N(\sigma)$).** *Let $T_N(\sigma)$ be the unweighted prime-power divisibility matrix on $\mathbb{C}^N$ ($N \ge 2$).*

*(a) **Critical line ($\sigma = \frac12$), zero-PNT strict upper bound and secondary asymptotics.***
*1. For every integer $N \ge 2$, the operator norm obeys the strict inequality*
$$\|T_N(\tfrac12)\|_{\mathrm{op}} = \lambda_{\max}\bigl(T_N(\tfrac12)\bigr) < \frac12 \log N,$$
*proved unconditionally without the Prime Number Theorem.*
*2. Asymptotically as $N \to \infty$,*
$$\frac12 \log N - \frac{\gamma}{2} - O\!\left(\frac{1}{\log N}\right) \le \lambda_{\max}\bigl(T_N(\tfrac12)\bigr) < \frac12 \log N.$$
*3. On the bipartite squarefree principal submatrix $T_N^{\mathrm{sf}}(\frac12)$ (whose spectrum is symmetric about $0$), the 1D $p$-adic Primon weight $w^*(j) = \mu^2(j)\prod_{p \mid j} \theta_p^*$ with $\theta_p^* = \frac{\sqrt{p}}{2}(\sqrt{1+4/p}-1)$ ($r_p^* := \sqrt{p}\,\theta_p^*$) strictly maximizes the asymptotic Rayleigh quotient among all multiplicative squarefree weights $w(j) = \mu^2(j)j^{-1/2}\prod_{p \mid j} r_p$ ($r_p = 1 + O(1/p)$), yielding*
$$-\lambda_{\min}\bigl(T_N(\tfrac12)\bigr) \ge \lambda_{\max}\bigl(T_N^{\mathrm{sf}}(\tfrac12)\bigr) \ge \frac12\log N - \frac{\gamma}{2} - \Delta_{\mathrm{sf}} - O\!\left(\frac{1}{\log N}\right),$$
*where*
$$\Delta_{\mathrm{sf}} := \sum_p \frac{\log p}{2}\left(\frac{1}{p-1} - \frac{\sqrt{1+4/p}-1}{2}\right) \approx 0.5440954308 < -\frac{\zeta'}{\zeta}(2) \approx 0.5699609931.$$
*Moreover, testing $-T_N(\frac12)$ on the alternating-sign Primon tensor product $v_{\mathrm{alt}}(j) = (-1)^{\Omega(j)}\prod_p g_p^{\mathrm{alt}}(v_p(j))$ yields a strictly smaller defect $\Delta_{\mathrm{alt}} := \sum_p\bigl(\frac{\log p}{2(p-1)} - E_p^{\mathrm{alt}}\bigr) \approx 0.5393486313 < \Delta_{\mathrm{sf}}$:*
$$-\lambda_{\min}\bigl(T_N(\tfrac12)\bigr) \ge \frac12\log N - \frac{\gamma}{2} - \Delta_{\mathrm{alt}} - O\!\left(\frac{1}{\log N}\right).$$

*(b) **Critical strip ($\frac12 < \sigma < 1$), Primon Fock-space Bessel-zero constant $C_*(\sigma)$.***
*For each $u > 0$, let $h(u) \in (0, 1)$ be the largest eigenvalue of the half-line discrete Wannier–Stark operator $M_u$ on $\ell^2(\mathbb{Z}_{\ge 0})$ defined by $(M_u g)(a) = -u a\, g(a) + \frac12 g(a+1) + \frac12 g(a-1)$ ($g(-1) := 0$). Then $h(u)$ is the unique largest real solution of the Bessel equation*
$$J_{h(u)/u - 1}\!\left(\frac{1}{u}\right) = 0,$$
*and satisfies the elementary closed-form bracket $\frac12(\sqrt{u^2+1}-u) \le h(u) < \min(1, \frac{1}{4u})$ for all $u > 0$. Setting*
$$I(\sigma) := \frac{1}{\sigma}\int_0^\infty u^{\frac{1}{\sigma} - 2}\,h(u)\,du, \qquad C_*(\sigma) := \frac{1}{1-\sigma}\left(\frac{1-\sigma}{\sigma}\right)^\sigma I(\sigma)^\sigma,$$
*we have the closed-form bracket*
$$\frac{\Gamma\!\left(\frac{1-\sigma}{2\sigma}\right)\Gamma\!\left(\frac{2\sigma-1}{2\sigma}\right)}{4\sqrt{\pi}} \le I(\sigma) < \frac{4^{1 - 1/\sigma}\,\sigma}{(1-\sigma)(2\sigma-1)},$$
*the PNT-free variational equivalence for the prime-only operator,*
$$\Phi_*(N;\sigma) - O_\sigma\!\bigl((\log N)^{(1-\sigma)/3}\bigr) \le \bigl\|T_N^{(1)}(\sigma)\bigr\|_{\mathrm{op}} \le \Phi_*(N;\sigma) := \inf_{\lambda > 0}\left(\lambda\log N + \sum_p \frac{\log p}{p^\sigma}\,h(\lambda p^\sigma)\right),$$
*and for every fixed $\sigma \in (\frac12, 1)$ as $N \to \infty$, the unconditional two-sided asymptotic*
$$\bigl\|T_N(\sigma)\bigr\|_{\mathrm{op}} = \lambda_{\max}\bigl(T_N(\sigma)\bigr) = C_*(\sigma)\,(\log N)^{1-\sigma}\left(1 + O_\sigma\!\left(\exp\!\bigl(-c_\sigma\sqrt{\log\log N}\bigr)\right)\right)$$
*for an explicit constant $c_\sigma > 0$ depending only on $\sigma$. The proper prime-power contribution is uniformly bounded by $\|T_N^{(\ge 2)}(\sigma)\|_{\mathrm{op}} \le \sum_p \frac{\log p}{p^{2\sigma} - p^\sigma} < \infty$, and for every $t_0 \in \mathbb{R}$ the twisted operator $T_N(\sigma; t_0)$ is isospectral to $T_N(\sigma)$.*

*(c) **Boundary line ($\sigma = 1$).*** *As $N \to \infty$, both extreme eigenvalues grow symmetrically at the double-logarithmic scale:*
$$\lambda_{\max}\bigl(T_N(1)\bigr) = \log\log N + O(\log\log\log N), \qquad \lambda_{\min}\bigl(T_N(1)\bigr) = -\log\log N + O(\log\log\log N).$$

*(d) **Absolute-convergence half-plane ($\sigma > 1$).*** *For every fixed $\sigma > 1$, $\lambda_{\max}(T_N(\sigma)) = \|T_N(\sigma)\|_{\mathrm{op}}$ increases strictly with $N$ and converges to*
$$\lim_{N\to\infty}\bigl\|T_N(\sigma)\bigr\|_{\mathrm{op}} = -\frac{\zeta'}{\zeta}(\sigma) = \sum_{n=2}^\infty \frac{\Lambda(n)}{n^\sigma}.$$

---

### Proof of Theorem 1

#### Proof of Part (a1): Zero-PNT Strict Bound $\|T_N(\frac12)\|_{\mathrm{op}} < \frac12\log N$

Because $T_N(\frac12)$ is real symmetric with nonnegative entries, $|\langle x, T_N(\frac12)x\rangle| \le \langle |x|, T_N(\frac12)|x|\rangle$, so $\|T_N(\frac12)\|_{\mathrm{op}} = \lambda_{\max}(T_N(\frac12))$. Apply the Schur test with the positive vector $w_j = j^{-1/2}$ ($1 \le j \le N$). For each row $j \in \{1,\dots,N\}$,
$$\frac{\bigl(T_N(\frac12)w\bigr)_j}{w_j} = \frac12 \sum_{\substack{d \mid j \\ d < j}} \Lambda(j/d) + \frac12 \sum_{2 \le n \le N/j} \frac{\Lambda(n)}{n} = \frac12 \log j + \frac12 \sum_{2 \le n \le N/j} \frac{\Lambda(n)}{n},$$
using $\sum_{d \mid j} \Lambda(d) = \log j$. We claim that for every real $X \ge 2$,
$$\sum_{n \le X} \frac{\Lambda(n)}{n} < \log X. \tag{3.1}$$
Assuming (3.1), for every $1 \le j \le N-1$ with $N/j \ge 2$ we get $(T_N(\frac12)w)_j / w_j < \frac12\log j + \frac12\log(N/j) = \frac12\log N$; for $N/2 < j \le N-1$ the second sum is empty, so $(T_N(\frac12)w)_j/w_j = \frac12\log j < \frac12\log N$; and at $j = N$ we obtain exact equality $(T_N(\frac12)w)_N/w_N = \frac12\log N$. By Perron–Frobenius, there is a nonnegative unit eigenvector $u$ for $\lambda_{\max}(T_N(\frac12))$. Moreover, $u$ cannot be supported solely on $\{N\}$ because $N \ge 2$ has at least one proper prime-power divisor $p^r \mid N$, giving $(T_N(\frac12)u)_{N/p^r} > 0$. Hence
$$\lambda_{\max}\bigl(T_N(\tfrac12)\bigr)\sum_{j=1}^N u_j w_j = \sum_{j=1}^N u_j \bigl(T_N(\tfrac12)w\bigr)_j < \frac12 (\log N)\sum_{j=1}^N u_j w_j,$$
proving $\lambda_{\max}(T_N(\frac12)) < \frac12\log N$ strictly for every $N \ge 2$.

It remains to prove (3.1) for all real $X \ge 2$ without the Prime Number Theorem. Because $\sum_{n \le X}\Lambda(n)/n - \log X$ is strictly decreasing on each interval $[m, m+1)$ ($m \in \mathbb{Z}_{\ge 2}$), it suffices to prove (3.1) at every integer $m \ge 2$.

**Step 1 (All-$y$ Robbins–Stirling bounds).** Set $T(y) := \log(\lfloor y\rfloor!) = \sum_{n \le y}\Lambda(n)\lfloor y/n\rfloor$ and $C_S := \frac12\log(2\pi) + \frac{1}{12} \in [1.0022718, 1.0022719]$. We claim that for every real $y > 0$,
$$-\frac12\log_+ y < T(y) - (y\log y - y) < \frac12\log_+ y + C_S, \tag{3.2}$$
where $\log_+ y := \max(0, \log y)$. Indeed:
- For $0 < y < 1$, $T(y) = 0$ and $-(y\log y - y) = y(1-\log y)$ increases strictly from $0$ to $1 < C_S$, giving $0 < T(y) - (y\log y - y) < C_S$.
- For $1 \le y < 2$, $T(y) = 0$ and $y - y\log y \in (2 - 2\log 2, 1] \subset (0.613, 1]$, so $0 < T(y) - (y\log y - y) \le 1 < C_S$.
- For $y \ge 2$, write $k = \lfloor y\rfloor \ge 2$ and $g(t) := t\log t - t$ ($g'(t) = \log t > 0$ on $(1,\infty)$). By Robbins's refinement of Stirling's formula [13],
  $$g(k) + \frac12\log k + \frac12\log(2\pi) + \frac{1}{12k+1} < \log(k!) < g(k) + \frac12\log k + \frac12\log(2\pi) + \frac{1}{12k}.$$
  Since $g(k) \le g(y)$, the upper bound gives $T(y) - g(y) \le \log(k!) - g(k) < \frac12\log k + C_S \le \frac12\log y + C_S$. For the lower bound, $g(y) - g(k) < g(k+1) - g(k) = \log k + (k+1)\log(1+1/k) - 1 < \log k + 1/k$, so
  $$T(y) - g(y) > \frac12\log k + \frac12\log(2\pi) - \left(\log k + \frac{1}{k}\right) = -\frac12\log k + \left(\frac12\log(2\pi) - \frac{1}{k}\right) > -\frac12\log y,$$
  because $\frac12\log(2\pi) - \frac{1}{k} \ge \frac12\log(2\pi) - \frac12 > 0.418 > 0$ for all $k \ge 2$. This proves (3.2).

**Step 2 (Chebyshev's 30-identity bounds on $\psi(y)$).** Define $E(y) := T(y) - T(y/2) - T(y/3) - T(y/5) + T(y/30) = \sum_{n \le y}\Lambda(n)\,c(\lfloor y/n\rfloor)$, where $c(r) := r - \lfloor r/2\rfloor - \lfloor r/3\rfloor - \lfloor r/5\rfloor + \lfloor r/30\rfloor$. Direct evaluation on $0 \le r \le 29$ confirms $c(r+30) = c(r)$, $c(r) \in \{0,1\}$ for all $r \ge 0$, $c(1)=\dots=c(5)=1$, and $c(6)=0$. Consequently,
$$\psi(y) - \psi(y/6) \le E(y) \le \psi(y) \qquad (y \ge 1).$$
Let $A := \frac{\log 2}{2} + \frac{\log 3}{3} + \frac{\log 5}{5} - \frac{\log 30}{30} \approx 0.9212920229$. Because $1 - \frac12 - \frac13 - \frac15 + \frac{1}{30} = 0$, all $y\log y$ and $y$ terms cancel in the linear combination of $g(y/d)$, leaving exactly $A y$. Applying (3.2) to each of the five terms in $E(y)$ (using $\log_+(y/d) \le \log y$ for $y \ge 1$) gives, for every real $y \ge 1$:
- Lower bound: $\psi(y) \ge E(y) > A y - \frac52\log y - 3C_S$.
- Upper difference bound: $\psi(y) - \psi(y/6) \le E(y) < A y + \frac52\log y + 2C_S$.

Summing the upper difference bound over $y_j = y/6^j$ for $0 \le j \le K := \lfloor \log y / \log 6\rfloor$ (so $\psi(y/6^{K+1}) = 0$) yields $\sum_{j=0}^K A y/6^j < \frac65 A y$. Writing $L := \log y/\log 6$ and $K = L - \theta$ with $\theta \in [0, 1)$, we have
$$\sum_{j=0}^K (\log y - j\log 6) = \frac{\log 6}{2}(L - \theta + 1)(L + \theta) = \frac{\log 6}{2}\bigl(L^2 + L + \theta - \theta^2\bigr) \le \frac{(\log y)^2}{2\log 6} + \frac12\log y + \frac{\log 6}{8},$$
since $\theta - \theta^2 \le \frac14$. Combining with $(K+1)(2C_S) \le \frac{2C_S}{\log 6}\log y + 2C_S$ produces, for all real $y \ge 1$,
$$\psi(y) < \frac65 A y + c_2(\log y)^2 + c_1\log y + c_0, \tag{3.3}$$
with $c_2 = \frac{5}{4\log 6} \approx 0.697638$, $c_1 = \frac54 + \frac{2C_S}{\log 6} \approx 2.368757$, and $c_0 = \frac{5\log 6}{16} + 2C_S \approx 2.564469$.

**Step 3 (Elementary deduction of (3.1) for $m \ge 1000$ and pure `mpmath.iv` certification for $2 \le m \le 1000$).** For any integer $m \ge 1$, splitting $T(2m) = \sum_{n \le 2m}\Lambda(n)\lfloor 2m/n\rfloor$ at $n = m$ and using $\lfloor 2m/n\rfloor > 2m/n - 1$ for $n \le m$ while $\lfloor 2m/n\rfloor = 1$ for $m < n \le 2m$ gives
$$T(2m) > 2m\sum_{n \le m}\frac{\Lambda(n)}{n} - \psi(m) + \bigl(\psi(2m) - \psi(m)\bigr),$$
and therefore $2m\sum_{n \le m}\frac{\Lambda(n)}{n} < T(2m) + 2\psi(m) - \psi(2m)$. Inserting Robbins's upper bound $T(2m) < 2m\log(2m) - 2m + \frac12\log(2m) + \frac12\log(2\pi) + \frac{1}{24m}$, twice (3.3) at $y=m$ (bounding $\log m < \log(2m)$ in the linear term), and the negative of $\psi(2m) > 2Am - \frac52\log(2m) - 3C_S$, and dividing by $2m$, we obtain
$$\sum_{n \le m}\frac{\Lambda(n)}{n} - \log m < \left(\log 2 - 1 + \frac{A}{5}\right) + \frac{2c_2(\log m)^2 + (2c_1+3)\log(2m) + 2c_0 + 3C_S + \frac12\log(2\pi) + \frac{1}{24m}}{2m} =: B(m).$$
Each term in the fraction defining $B(m)$ is strictly decreasing for $m \ge 8$ (as $\frac{d}{dm}[(\log m)^2/m] = (2\log m - (\log m)^2)/m^2 < 0$ for $m > e^2$). Using pure `mpmath.iv` interval arithmetic at `dps = 60` (`test_1` in `verify_paper_xvii.py`), we certify that the leading constant is $\log 2 - 1 + A/5 \in [-0.12259442, -0.12259441]$ and
$$B(1000) \in [-0.05537174, -0.05537173] < -0.0553 < 0,$$
hence (3.1) holds for all integers $m \ge 1000$. For all remaining integers $2 \le m \le 1000$, pure `mpmath.iv` evaluation (`dps = 60`) certifies that $\max_{2 \le m \le 1000}(\sum_{n \le m}\Lambda(n)/n - \log m)$ is attained at $m = 2$ with upper interval endpoint $< -0.34657359 < 0$. This completes the zero-PNT proof of Part (a1).

#### Proof of Parts (a2)–(a3): Secondary Constant and Primon Squarefree/Alternating Defects

**Part (a2).** Test $T_N(\frac12)$ on $w_j = j^{-1/2}$ ($1 \le j \le N$). Grouping each unordered pair $\{j, k\}$ with $k = jn \le N$ ($n \ge 2$) gives
$$\langle w, T_N(\tfrac12) w\rangle = \sum_{1 \le j < k \le N} 2\cdot\frac{\Lambda(k/j)}{2(k/j)^{1/2}}\cdot\frac{1}{\sqrt{jk}} = \sum_{m=2}^N \frac{1}{m}\sum_{\substack{n \mid m \\ n \ge 2}} \Lambda(n) = \sum_{m=1}^N \frac{\log m}{m}.$$
By Euler–Maclaurin summation, $\|w\|_2^2 = \sum_{m=1}^N \frac{1}{m} = \log N + \gamma + O(1/N)$ and $\sum_{m=1}^N \frac{\log m}{m} = \frac12(\log N)^2 + \gamma_1 + O(\frac{\log N}{N})$ (where $\gamma_1$ is the first Stieltjes constant). Dividing yields
$$\lambda_{\max}\bigl(T_N(\tfrac12)\bigr) \ge \frac{\langle w, T_N(\frac12)w\rangle}{\|w\|_2^2} = \frac{\frac12(\log N)^2 + O(1)}{\log N + \gamma + O(1/N)} = \frac12\log N - \frac{\gamma}{2} + O\!\left(\frac{1}{\log N}\right).$$

**Part (a3).** Because $T_N^{\mathrm{sf}}(\frac12)$ is a principal submatrix of $T_N(\frac12)$ and is bipartite under $\Omega(j) \bmod 2$, Cauchy interlacing gives $-\lambda_{\min}(T_N(\frac12)) \ge -\lambda_{\min}(T_N^{\mathrm{sf}}(\frac12)) = \lambda_{\max}(T_N^{\mathrm{sf}}(\frac12))$. Consider any completely multiplicative positive sequence $r(j) = \prod_{p \mid j} r_p$ on squarefree integers with $r_p = 1 + O(1/p)$ ($r_p > 0$), and form the trial vector $v_j = \mu^2(j) r(j) j^{-1/2}$ ($1 \le j \le N$). Its squared norm has generating Dirichlet series
$$F(s) := \sum_{j=1}^\infty \frac{\mu^2(j)\,r(j)^2}{j^s} = \prod_p \left(1 + \frac{r_p^2}{p^s}\right) = \zeta(s)\,H(s), \qquad H(s) := \prod_p \left(1 - \frac{1}{p^s}\right)\left(1 + \frac{r_p^2}{p^s}\right).$$
Because $r_p = 1 + O(1/p)$, the Euler product $H(s)$ converges absolutely and defines a nonvanishing holomorphic function on $\operatorname{Re}(s) > \frac12$, with
$$\frac{H'(1)}{H(1)} = \sum_p \log p\left(\frac{1}{p-1} - \frac{r_p^2}{p + r_p^2}\right).$$
Expanding $H(s) = \sum_{d=1}^\infty h(d) d^{-s}$ (which converges absolutely for $\operatorname{Re}(s) > \frac12$, so $\sum_{d > X}|h(d)|/d \ll X^{-1/4}$ and $\sum_{d=1}^\infty |h(d)|\frac{\log d}{d} < \infty$), Dirichlet convolution $\mu^2(j)r(j)^2 = (1 * h)(j)$ directly yields, for all $X \ge 1$,
$$S_r(X) := \sum_{j \le X} \frac{\mu^2(j)\,r(j)^2}{j} = \sum_{d \le X} \frac{h(d)}{d}\left(\log\frac{X}{d} + \gamma + O\!\left(\frac{d}{X}\right)\right) = H(1)\left(\log X + \gamma + \frac{H'(1)}{H(1)}\right) + O(X^{-1/4}).$$
For each prime $p \le N$, removing the $p$-factor from $F(s)$ produces $F^{(p)}(s) = (1 + r_p^2 p^{-s})^{-1} F(s) = \zeta(s) H^{(p)}(s)$ with $H^{(p)}(1) = \frac{H(1)}{1 + r_p^2/p}$ and $\frac{(H^{(p)})'(1)}{H^{(p)}(1)} = \frac{H'(1)}{H(1)} + \frac{r_p^2\log p}{p + r_p^2}$, with uniform error bound $O((N/p)^{-1/4})$ because $|(1 + r_p^2 p^{-s})^{-1}| \le C$ uniformly on $\operatorname{Re}(s) = \frac34$. Summing the edge contributions $2\cdot\frac{\log p}{2\sqrt{p}}\cdot\frac{r_p}{\sqrt{p}} = \frac{r_p\log p}{p}$ over all primes $p \le N$ gives
$$\langle v, T_N^{\mathrm{sf}}(\tfrac12)v\rangle = \sum_{p \le N} \frac{r_p\log p}{p}\,S_r^{(p)}\!\left(\frac{N}{p}\right) = H(1)\sum_{p \le N} \frac{r_p\log p}{p + r_p^2}\left(\log\frac{N}{p} + \gamma + \frac{H'(1)}{H(1)} + \frac{r_p^2\log p}{p + r_p^2}\right) + O(1).$$
Rewrite $\frac{r_p}{p + r_p^2} = \frac{1}{p} - \frac{p(1 - r_p) + r_p^2}{p(p+r_p^2)}$ and apply Mertens's formula $\sum_{p \le N}\frac{\log p}{p}\log\frac{N}{p} = \frac12(\log N)^2 - \bigl(\gamma + \sum_p \frac{\log p}{p(p-1)}\bigr)\log N + O(1)$ together with $\sum_{p \le N}\frac{\log p}{p} = \log N + O(1)$. Dividing by $\|v\|_2^2 = S_r(N)$ cancels $H(1)$ and simplifies via $\frac{1}{p(p-1)} + \frac{1}{p} = \frac{1}{p-1}$ to the exact asymptotic Rayleigh quotient
$$\frac{\langle v, T_N^{\mathrm{sf}}(\frac12)v\rangle}{\|v\|_2^2} = \frac12\log N - \frac{\gamma}{2} - \Delta(r) + O\!\left(\frac{1}{\log N}\right),$$
where the per-prime defect is the convergent sum
$$\Delta(r) := \sum_p (\log p)\left(\frac{1}{2(p-1)} - \frac{r_p - \frac12 r_p^2}{p + r_p^2}\right). \tag{3.4}$$
Differentiating $f_p(r) := \frac{r - \frac12 r^2}{p + r^2}$ yields $f_p'(r) = \frac{p - pr - r^2}{(p+r^2)^2}$, which vanishes uniquely on $r > 0$ at the positive root of $r^2 + pr - p = 0$:
$$r_p^* = \frac{p}{2}\left(\sqrt{1 + \frac{4}{p}} - 1\right), \qquad \theta_p^* := \frac{r_p^*}{\sqrt{p}} = \frac{\sqrt{p}}{2}\left(\sqrt{1 + \frac{4}{p}} - 1\right).$$
Substituting $r_p^{*2} = p(1 - r_p^*)$ gives $f_p(r_p^*) = \frac14(\sqrt{1+4/p}-1)$ identically, matching the ground-state eigenvalue $E_p^{\mathrm{sf}} = \frac{\log p}{4}(\sqrt{1+4/p}-1)$ of the $2 \times 2$ $p$-adic Primon Hamiltonian $\bigl(\begin{smallmatrix} 0 & \frac{\log p}{2\sqrt{p}} \\ \frac{\log p}{2\sqrt{p}} & -\frac{\log p}{2}\end{smallmatrix}\bigr)$. Setting $r_p \equiv 1$ recovers the naive squarefree vector's larger defect $\Delta(\mathbf{1}) = \sum_p \frac{\log p}{p^2-1} = -\frac{\zeta'}{\zeta}(2) \approx 0.5699609931$, whereas $r_p = r_p^*$ strictly minimizes $\Delta(r)$ at every prime $p$ down to $\Delta_{\mathrm{sf}} := \Delta(r^*) \approx 0.5440954308$.

Similarly, for the full matrix $-T_N(\frac12)$ on all integers $1 \le j \le N$, the infinite $p$-adic alternating-sign Primon Hamiltonian $H_p^{\mathrm{alt}}$ on $\ell^2(\mathbb{Z}_{\ge 0})$ has diagonal $(H_p^{\mathrm{alt}})_{a,a} = -\frac{a}{2}\log p$ and off-diagonal $(H_p^{\mathrm{alt}})_{a,b} = \frac{\log p}{2}(-1)^{|a-b|-1} p^{-|a-b|/2}$ ($a \ne b$). Its top-left $2 \times 2$ principal submatrix is precisely $H_p^{\mathrm{sf}}$; because $(H_p^{\mathrm{alt}})_{2,0} = -\frac{\log p}{2p} \ne 0$ and $(H_p^{\mathrm{alt}})_{2,1} = \frac{\log p}{2\sqrt{p}} \ne 0$, the top eigenvector of the $2 \times 2$ submatrix cannot be an eigenvector of $H_p^{\mathrm{alt}}$, so its largest eigenvalue $E_p^{\mathrm{alt}}$ satisfies $E_p^{\mathrm{alt}} > E_p^{\mathrm{sf}}$ strictly at every prime $p$. Taking the normalized ground state $g_p^{\mathrm{alt}}$ with $g_p^{\mathrm{alt}}(0) = 1$ (satisfying $g_p^{\mathrm{alt}}(1) = \theta_p^* + O(p^{-3/2})$ and $|g_p^{\mathrm{alt}}(a)| \ll p^{-a/2}$ for $a \ge 2$) and testing $-T_N(\frac12)$ on $v_{\mathrm{alt}}(j) = (-1)^{\Omega(j)}\prod_p g_p^{\mathrm{alt}}(v_p(j))$ gives the analogous convergent Dirichlet-series Rayleigh calculation with strictly smaller defect $\Delta_{\mathrm{alt}} = \sum_p (\frac{\log p}{2(p-1)} - E_p^{\mathrm{alt}}) \approx 0.5393486313$.

#### Proof of Part (b): Primon Fock-Space Factorization, Variational Equivalence, and $C_*(\sigma)$

Fix $\sigma \in (\frac12, 1)$. First, separate proper prime powers: on $\mathbb{C}^N$, Schur's test with constant weight $w \equiv 1$ gives
$$\bigl\|T_N^{(\ge 2)}(\sigma)\bigr\|_{\mathrm{op}} \le \max_{1 \le j \le N}\left(\frac12\sum_{\substack{p^r \mid j \\ r \ge 2}} \frac{\log p}{p^{r\sigma}} + \frac12\sum_{\substack{p^r \le N/j \\ r \ge 2}} \frac{\log p}{p^{r\sigma}}\right) \le \sum_p \sum_{r=2}^\infty \frac{\log p}{p^{r\sigma}} = \sum_p \frac{\log p}{p^{2\sigma} - p^\sigma} < \infty.$$
Hence $\|T_N(\sigma)\|_{\mathrm{op}} = \|T_N^{(1)}(\sigma)\|_{\mathrm{op}} + O_\sigma(1)$, and it suffices to establish the variational equivalence and asymptotic for $T_N^{(1)}(\sigma)$.

**Step 1 (Primon Fock-space decoupling and Bessel-zero equation).** Identify $\ell^2(\mathbb{N}) \cong \bigotimes_p \ell^2(\mathbb{Z}_{\ge 0})$ via prime factorization $n = \prod_p p^{a_p}$ (tensor product stabilized by the vacuum $|0\rangle_p$). In this representation, $\operatorname{diag}(\log n) = \sum_p (\log p)\,\hat N_p$ where $(\hat N_p g)(a) = a\,g(a)$ is the number operator, and the infinite prime-only operator $T_\infty^{(1)}(\sigma)$ is a sum of commuting single-prime operators:
$$H_\lambda := T_\infty^{(1)}(\sigma) - \lambda \operatorname{diag}(\log n) = \sum_p \frac{\log p}{p^\sigma}\,M_{u_p(\lambda)}, \qquad u_p(\lambda) := \lambda\,p^\sigma,$$
where $M_u$ acts on $\ell^2(\mathbb{Z}_{\ge 0})$ by $(M_u g)(a) = -u a\,g(a) + \frac12 g(a+1) + \frac12 g(a-1)$ ($g(-1) := 0$). Because $M_u$ is symmetric tridiagonal with off-diagonal $\frac12$ and $-ua \to -\infty$, it has purely discrete spectrum bounded above. The eigenvalue equation $M_u g = h g$ reads
$$g(a+1) + g(a-1) = 2(h + u a)\,g(a) = \frac{2(\nu + a)}{z}\,g(a), \qquad z := \frac{1}{u},\quad \nu := \frac{h}{u},$$
for all $a \ge 0$ with boundary condition $g(-1) = 0$. This is the three-term recurrence $J_{\nu+a+1}(z) + J_{\nu+a-1}(z) = \frac{2(\nu+a)}{z}J_{\nu+a}(z)$ of Bessel functions of the first kind. Since $J_{\nu+a}(z) \sim \frac{(z/2)^{\nu+a}}{\Gamma(\nu+a+1)} \in \ell^2(\mathbb{Z}_{\ge 0})$ is the unique (up to scalar) recessive $\ell^2$ solution as $a \to \infty$, $h$ is an eigenvalue of $M_u$ if and only if $g(-1) = 0$, i.e., $J_{h/u - 1}(1/u) = 0$. The largest eigenvalue $h(u) = \lambda_{\max}(M_u)$ is therefore the unique largest real root of $J_{h(u)/u - 1}(1/u) = 0$, with strictly positive normalized ground state $g_u(a) = c_u J_{h(u)/u + a}(1/u) > 0$ ($\|g_u\|_2 = 1$). By the Hellmann–Feynman theorem (analytic perturbation of a simple isolated eigenvalue), $h(u)$ is smooth, strictly decreasing, and convex on $(0, \infty)$ with $h'(u) = -\langle g_u, \hat N g_u\rangle = -\mathbb{E}_u[A] < 0$.

**Step 2 (Elementary bounds on $h(u)$, Beta/Fubini bracket on $I(\sigma)$, and 3-line second-moment bound $\mathbb{E}_u[A^2] < 1/u^2$).**
- *Lower bound:* Truncating $M_u$ to its $2 \times 2$ principal block $\bigl(\begin{smallmatrix} 0 & 1/2 \\ 1/2 & -u\end{smallmatrix}\bigr)$ gives $h(u) \ge \frac12(\sqrt{u^2+1} - u)$.
- *Upper bound:* Since $M_u \le \frac12(S + S^*)$ (where $S$ is the unilateral shift, $\|\frac12(S+S^*)\|_{\mathrm{op}} = 1$) and $g_u(a) > 0$ for all $a \ge 0$, we have $h(u) < 1$. Moreover, using $g_u(a)g_u(a+1) \le \frac{1}{4u} g_u(a)^2 + u\,g_u(a+1)^2 \le \frac{1}{4u} g_u(a)^2 + u(a+1)g_u(a+1)^2$ (strict for $a \ge 1$) inside $h(u) = \sum_{a \ge 0} g_u(a)g_u(a+1) - u\sum_{a \ge 1} a\,g_u(a)^2$ cancels the diagonal sum and yields $h(u) < \frac{1}{4u}$. Hence $\frac12(\sqrt{u^2+1}-u) \le h(u) < \min(1, \frac{1}{4u})$ for all $u > 0$.
- *Beta/Fubini bracket on $I(\sigma)$:* Integrating the lower bound via $u = \tan\theta$ gives $\frac{1}{\sigma}\int_0^\infty u^{\frac{1}{\sigma}-2}\frac{\sqrt{u^2+1}-u}{2}\,du = \frac{\Gamma(\frac{1-\sigma}{2\sigma})\Gamma(\frac{2\sigma-1}{2\sigma})}{4\sqrt{\pi}}$. Integrating the upper bound $\min(1, \frac{1}{4u})$ split at $u = \frac14$ gives
  $$\frac{1}{\sigma}\left(\int_0^{1/4} u^{\frac{1}{\sigma}-2}\,du + \frac14\int_{1/4}^\infty u^{\frac{1}{\sigma}-3}\,du\right) = \frac{4^{1-1/\sigma}}{1-\sigma} + \frac{4^{1-1/\sigma}}{2\sigma-1} = \frac{4^{1-1/\sigma}\,\sigma}{(1-\sigma)(2\sigma-1)}.$$
- *Second-moment bound:* Let $A$ have law $\mathbb{P}_u(A = a) = g_u(a)^2$. From $u \hat N g_u = (\frac12(S+S^*) - h(u))g_u$, squaring the $\ell^2$ norm gives
  $$u^2\,\mathbb{E}_u[A^2] = \bigl\|\tfrac12(S+S^*)g_u\bigr\|_2^2 - 2h(u)\langle g_u, \tfrac12(S+S^*)g_u\rangle + h(u)^2.$$
  Since $\langle g_u, \frac12(S+S^*)g_u\rangle = h(u) + u\,\mathbb{E}_u[A] > h(u)$ and $\|\frac12(S+S^*)g_u\|_2 \le 1$, we obtain $u^2\,\mathbb{E}_u[A^2] < 1 - h(u)^2 < 1$, hence $\mathbb{E}_u[A^2] < 1/u^2$ for all $u > 0$.

**Step 3 (PNT-free two-sided variational equivalence).** For any $\lambda > 0$ and any unit vector $c \in \mathbb{C}^N$ (embedded in $\ell^2(\mathbb{N})$), since $\log j \le \log N$ on $\{1,\dots,N\}$,
$$\langle c, T_N^{(1)}(\sigma) c\rangle \le \lambda \log N + \langle c, H_\lambda c\rangle \le \lambda \log N + E(\lambda), \qquad E(\lambda) := \sum_p \frac{\log p}{p^\sigma}\,h(\lambda p^\sigma).$$
Taking the infimum over $\lambda > 0$ proves the exact upper bound $\|T_N^{(1)}(\sigma)\|_{\mathrm{op}} \le \Phi_*(N;\sigma) := \inf_{\lambda > 0}(\lambda\log N + E(\lambda))$ for all $N \ge 2$.

For the matching lower bound, fix $\lambda > 0$. Since $h(u) < \frac{1}{4u}$, the sum $E(\lambda) < \frac{1}{4\lambda}\sum_p \frac{\log p}{p^{2\sigma}}$ converges absolutely, and the product state $G_\lambda = \bigotimes_p g_{u_p(\lambda)} \in \ell^2(\mathbb{N})$ is a well-defined strictly positive unit eigenvector of $H_\lambda$ with eigenvalue $E(\lambda)$ (indeed, $1 - g_u(0)^2 \le \mathbb{E}_u[A^2] < 1/u^2$, so $\sum_p (1 - g_{u_p}(0)^2) < \lambda^{-2}\sum_p p^{-2\sigma} < \infty$). Let $J = \prod_p p^{A_p}$ be the random positive integer with law $\mathbb{P}_\lambda(J = n) = G_\lambda(n)^2$ (independent $A_p$ across primes). Its log-mean and log-variance are
$$\mu(\lambda) := \mathbb{E}_\lambda[\log J] = \sum_p (\log p)\,\mathbb{E}_{u_p}[A_p] = -E'(\lambda),$$
$$V(\lambda) := \operatorname{Var}_\lambda(\log J) \le \sum_p (\log p)^2\,\mathbb{E}_{u_p}[A_p^2] < \frac{S_2(\sigma)}{\lambda^2}, \qquad S_2(\sigma) := \sum_p \frac{(\log p)^2}{p^{2\sigma}} < \infty.$$
Let $P_N$ be the orthogonal projection onto $\{1,\dots,N\}$, $Q_N = I - P_N$, $v := P_N G_\lambda$, and $\delta := \mathbb{P}_\lambda(J > N) = 1 - \|v\|_2^2$. Since $H_\lambda G_\lambda = E(\lambda) G_\lambda$ and $\operatorname{diag}(\log n)$ is diagonal,
$$\langle v, H_\lambda v\rangle = E(\lambda)\|v\|_2^2 - \langle P_N G_\lambda, T_\infty^{(1)}(\sigma) Q_N G_\lambda\rangle.$$
Because $T_\infty^{(1)}(\sigma)$ has nonnegative entries and $0 \le P_N G_\lambda \le G_\lambda$, we have the pointwise inequality $0 \le (T_\infty^{(1)}(\sigma) P_N G_\lambda)(k) \le (T_\infty^{(1)}(\sigma) G_\lambda)(k) = (E(\lambda) + \lambda\log k)G_\lambda(k)$ for every $k > N$. Therefore
$$\langle P_N G_\lambda, T_\infty^{(1)}(\sigma) Q_N G_\lambda\rangle \le \sum_{k > N} (E(\lambda) + \lambda\log k)\,G_\lambda(k)^2 = E(\lambda)\,\delta + \lambda\,\mathbb{E}_\lambda\bigl[(\log J)\mathbf{1}_{J > N}\bigr].$$
Combining this with $\langle v, \operatorname{diag}(\log n)v\rangle = \mu(\lambda) - \mathbb{E}_\lambda[(\log J)\mathbf{1}_{J > N}]$ and the Cauchy–Schwarz tail bound $\mathbb{E}_\lambda[(\log J)\mathbf{1}_{J > N}] = \mu(\lambda)\delta + \mathbb{E}_\lambda[(\log J - \mu(\lambda))\mathbf{1}_{J > N}] \le \mu(\lambda)\delta + \sqrt{V(\lambda)\delta}$ yields, whenever $\delta < 1$,
$$\bigl\|T_N^{(1)}(\sigma)\bigr\|_{\mathrm{op}} \ge \frac{\langle v, T_N^{(1)}(\sigma)v\rangle}{\|v\|_2^2} \ge \frac{(1 - 2\delta)\bigl(E(\lambda) + \lambda\mu(\lambda)\bigr) - 2\lambda\sqrt{V(\lambda)\delta}}{1 - \delta}. \tag{3.5}$$
Because $\mu(\lambda) = -E'(\lambda)$ is continuous and strictly decreasing from $+\infty$ to $0$ on $(0,\infty)$, for all sufficiently large $N$ choose the unique $\lambda_N > 0$ solving $\mu(\lambda_N) = \log N - M_N$, where $M_N := (\log N)^{(1+2\sigma)/3} = o(\log N)$. By Chebyshev's inequality,
$$\delta \le \frac{V(\lambda_N)}{M_N^2} < \frac{S_2(\sigma)}{\lambda_N^2 M_N^2}.$$
Using the elementary Chebyshev estimate $\theta(t) \asymp t$ (zero PNT needed), $\mu(\lambda) \asymp_\sigma \lambda^{-1/\sigma}$ and $E(\lambda) \asymp_\sigma \lambda^{1 - 1/\sigma}$, so $\lambda_N \asymp_\sigma (\log N)^{-\sigma}$. Hence $\lambda_N M_N \asymp_\sigma (\log N)^{(1-\sigma)/3}$, $\delta \ll_\sigma (\log N)^{-2(1-\sigma)/3}$, $\delta(E(\lambda_N) + \lambda_N\mu(\lambda_N)) \ll_\sigma (\log N)^{(1-\sigma)/3}$, and $\lambda_N\sqrt{V(\lambda_N)\delta} < \sqrt{S_2(\sigma)\delta} = o(1)$. Finally,
$$E(\lambda_N) + \lambda_N\mu(\lambda_N) = \bigl(E(\lambda_N) + \lambda_N\log N\bigr) - \lambda_N M_N \ge \Phi_*(N;\sigma) - O_\sigma\!\bigl((\log N)^{(1-\sigma)/3}\bigr),$$
which inserted into (3.5) proves the PNT-free variational equivalence $\|T_N^{(1)}(\sigma)\|_{\mathrm{op}} = \Phi_*(N;\sigma) - O_\sigma((\log N)^{(1-\sigma)/3})$.

**Step 4 (Evaluation of $\Phi_*(N;\sigma)$ via the Prime Number Theorem).** Set $x_\lambda := \lambda^{-1/\sigma}$. By Stieltjes integration against $\theta(t) = t + R(t)$ where the classical unconditional de la Vallée Poussin zero-free region gives $|R(t)| \ll t\exp(-c\sqrt{\log t})$ (for an absolute $c > 0$) and $R(2^-) = -2$,
$$E(\lambda) = \int_{2^-}^\infty \frac{h(\lambda t^\sigma)}{t^\sigma}\,d\theta(t) = \int_0^\infty \frac{h(\lambda t^\sigma)}{t^\sigma}\,dt - \int_0^2 \frac{h(\lambda t^\sigma)}{t^\sigma}\,dt + 2^{1-\sigma}h(\lambda 2^\sigma) - \int_2^\infty R(t)\,\frac{d}{dt}\!\left(\frac{h(\lambda t^\sigma)}{t^\sigma}\right)dt.$$
Substituting $u = \lambda t^\sigma$ ($t = x_\lambda u^{1/\sigma}$, $t^{-\sigma}dt = \lambda^{1-1/\sigma}\sigma^{-1}u^{1/\sigma - 2}\,du$) turns the main integral into exact $I(\sigma)\,\lambda^{1 - 1/\sigma}$. Both the $[0, 2]$ integral and the boundary term $2^{1-\sigma}h(\lambda 2^\sigma)$ are $O_\sigma(1)$. For the error integral, since $0 < -h'(u) = \mathbb{E}_u[A] < 1/u$ (from $\mathbb{E}_u[A] \le \sqrt{\mathbb{E}_u[A^2]} < 1/u$) and $h(u) < \min(1, \frac{1}{4u})$, we have $\bigl|\frac{d}{dt}(t^{-\sigma}h(\lambda t^\sigma))\bigr| \ll_\sigma t^{-\sigma-1}\min(1, (\lambda t^\sigma)^{-1})$. Splitting the integral at $t = x_\lambda^{1/2}$ and $t = x_\lambda$ gives
$$\left|\int_2^\infty R(t)\,\frac{d}{dt}\!\left(\frac{h(\lambda t^\sigma)}{t^\sigma}\right)dt\right| \ll_\sigma x_\lambda^{(1-\sigma)/2} + x_\lambda^{1-\sigma}\exp\!\bigl(-c'\sqrt{\log x_\lambda}\bigr) \ll_\sigma \lambda^{1 - 1/\sigma}\exp\!\bigl(-c'\sqrt{\log(1/\lambda)}\bigr).$$
Minimizing $\lambda\log N + I(\sigma)\lambda^{1 - 1/\sigma}$ over $\lambda > 0$ yields the unique stationary point $\lambda_* = \bigl(\frac{1-\sigma}{\sigma}\frac{I(\sigma)}{\log N}\bigr)^\sigma$ with minimum value
$$\lambda_*\log N + I(\sigma)\lambda_*^{1 - 1/\sigma} = \frac{1}{1-\sigma}\left(\frac{1-\sigma}{\sigma}\right)^\sigma I(\sigma)^\sigma\,(\log N)^{1-\sigma} = C_*(\sigma)\,(\log N)^{1-\sigma}.$$
Since any $\lambda > 2 C_*(\sigma)(\log N)^{-\sigma}$ already satisfies $\lambda\log N > 2 C_*(\sigma)(\log N)^{1-\sigma}$ and is strictly suboptimal for large $N$, the infimum defining $\Phi_*(N;\sigma)$ lies in $\lambda \le 2 C_*(\sigma)(\log N)^{-\sigma}$, where $\log(1/\lambda) \ge \sigma\log\log N - O_\sigma(1)$ uniformly. Because the variational error $O_\sigma((\log N)^{(1-\sigma)/3})$ is exponentially smaller than $(\log N)^{1-\sigma}\exp(-c_\sigma\sqrt{\log\log N})$, we obtain the unconditional two-sided asymptotic of Theorem 1(b).

| $\sigma$ | $I_{\mathrm{lb}}(\sigma)$ | $I(\sigma)$ (num.) | $I_{\mathrm{ub}}(\sigma)$ | $C_*(\sigma)$ (num.) |
| :---: | :---: | :---: | :---: | :---: |
| $0.55$ | $3.21223$ | $3.50887$ | $3.93148$ | $3.96915$ |
| $0.60$ | $2.10327$ | $2.49207$ | $2.97638$ | $3.39017$ |
| $0.70$ | $1.89560$ | $2.60269$ | $3.22026$ | $3.59824$ |
| $0.75$ | $2.10327$ | $3.09143$ | $3.77976$ | $4.09108$ |
| $0.80$ | $2.51893$ | $3.95242$ | $4.71405$ | $4.95237$ |
| $0.90$ | $4.91212$ | $8.72827$ | $9.64400$ | $9.72786$ |
| $0.95$ | $9.87590$ | $18.62893$ | $19.62564$ | $19.62875$ |

*Table 1 (Layer III numerical evaluation, verified in `test_3` via singularity-free Gauss–Legendre quadrature after substituting $u = t^{\sigma/(1-\sigma)}$ on $[0, 1]$): values of $I(\sigma)$, its proved closed-form brackets $[I_{\mathrm{lb}}, I_{\mathrm{ub}}]$, and $C_*(\sigma)$.*

#### Proof of Parts (c) and (d): $\sigma = 1$ and $\sigma > 1$

**Part (c) ($\sigma = 1$).** As in Part (b), $\|T_N^{(\ge 2)}(1)\|_{\mathrm{op}} \le \sum_p \frac{\log p}{p^2 - p} = O(1)$, so it suffices to prove $\|T_N^{(1)}(1)\|_{\mathrm{op}} = \log\log N + O(\log\log\log N)$; because $T_N^{(1)}(1)$ is bipartite, $\lambda_{\min}(T_N^{(1)}(1)) = -\lambda_{\max}(T_N^{(1)}(1))$, immediately yielding both $\lambda_{\max}(T_N(1))$ and $\lambda_{\min}(T_N(1))$ up to $O(1)$.
- *Upper bound:* Apply the Primon Fock inequality from Step 3 of Part (b) with $\sigma = 1$ and $\lambda := 1/\log N$. Using $h(u) < \min(1, \frac{1}{4u})$ and splitting at $y := \log N$:
  $$\bigl\|T_N^{(1)}(1)\bigr\|_{\mathrm{op}} \le \lambda\log N + \sum_{p \le y} \frac{\log p}{p} + \sum_{p > y} \frac{\log p}{p}\cdot\frac{1}{4\lambda p} = 1 + \sum_{p \le y}\frac{\log p}{p} + \frac{y}{4}\sum_{p > y}\frac{\log p}{p^2}.$$
  By Mertens's estimate, $\sum_{p \le y} \frac{\log p}{p} = \log y + O(1) = \log\log N + O(1)$ and $y\sum_{p > y} \frac{\log p}{p^2} = O(1)$ (in fact $\to 1$), giving $\|T_N^{(1)}(1)\|_{\mathrm{op}} \le \log\log N + O(1)$.
- *Lower bound (smooth-box resonator):* For large $N$, set $L := \lfloor \log\log N\rfloor$ and $Y := \frac{\log N}{2\log\log N}$. By Chebyshev's bound $\theta(Y) \le 1.2 Y$, the largest element of the $Y$-smooth box
  $$\mathcal{B}(Y, L) := \left\{\prod_{p \le Y} p^{a_p} : 0 \le a_p \le L\right\}$$
  satisfies $\prod_{p \le Y} p^L = \exp(L\,\theta(Y)) \le \exp(0.6\log N) < N$, so $\mathcal{B}(Y, L) \subset \{1,\dots,N\}$. Let $v_+(j) := |\mathcal{B}(Y,L)|^{-1/2}\mathbf{1}_{j \in \mathcal{B}(Y,L)}$ and $v_-(j) := (-1)^{\Omega(j)} v_+(j)$. For each prime $p \le Y$, exactly a fraction $\frac{L}{L+1}$ of elements $j \in \mathcal{B}(Y, L)$ satisfy $jp \in \mathcal{B}(Y, L)$, so
  $$\langle v_\pm, T_N^{(1)}(1) v_\pm\rangle = \pm\frac{L}{L+1}\sum_{p \le Y}\frac{\log p}{p} = \pm\bigl(\log Y + O(1)\bigr) = \pm\bigl(\log\log N - \log\log\log N + O(1)\bigr).$$
  Together with $\|T_N^{(\ge 2)}(1)\|_{\mathrm{op}} = O(1)$, this proves Part (c). (Notice that choosing $L$ odd makes $\sum_{j \in \mathcal{B}(Y,L)} (-1)^{\Omega(j)} = 0$ identically, so $v_- \in \mathbf{1}^\perp$ automatically—a property reused in Theorem 4.)

**Part (d) ($\sigma > 1$).** Because $T_N(\sigma)$ has nonnegative entries, Schur's test with $w \equiv 1$ gives $\|T_N(\sigma)\|_{\mathrm{op}} < \|T_\infty(\sigma)\|_{\mathrm{op}} \le \sum_{n=2}^\infty \frac{\Lambda(n)}{n^\sigma} = -\frac{\zeta'}{\zeta}(\sigma)$ (strict because the upper sum is finite at every row). Moreover, $T_N(\sigma)$ is irreducible for every $N \ge 2$ (every integer $j \ge 2$ connects down to $1$ via repeated prime-factor division), so by Perron–Frobenius its top eigenvector $u \in \mathbb{R}^N$ is strictly positive; extending $u$ by zero to $\tilde u = (u, 0) \in \mathbb{R}^{N+1}$ gives $(T_{N+1}(\sigma)\tilde u)_{N+1} > 0$, so $\tilde u$ cannot be an eigenvector of $T_{N+1}(\sigma)$ and $\lambda_{\max}(T_{N+1}(\sigma)) > \lambda_{\max}(T_N(\sigma))$ strictly.

For the matching lower bound, fix any prime cutoff $Y \ge 2$ and any parameter $r \in (0, 1)$, and define the $Y$-smooth geometric Primon product state $v_{r, Y} \in \ell^2(\mathbb{N})$ by
$$v_{r, Y}(n) := \begin{cases} \displaystyle\prod_{p \le Y} \sqrt{1 - r^2}\,r^{v_p(n)}, & \text{if } P^+(n) \le Y,\\ 0, & \text{otherwise.} \end{cases}$$
Since the primes $p \le Y$ factorize independently, $\|v_{r,Y}\|_2^2 = \prod_{p \le Y}(1 - r^2)\sum_{a=0}^\infty r^{2a} = 1$. For every prime power $p^k$ with $p \le Y$ and $k \ge 1$, multiplying a $Y$-smooth integer $j$ by $p^k$ shifts only the $p$-adic exponent $v_p(j) \mapsto v_p(j) + k$, giving $\sum_{j=1}^\infty v_{r,Y}(j)\,v_{r,Y}(j p^k) = (1-r^2)\sum_{a=0}^\infty r^{2a + k} = r^k$, while primes $p > Y$ contribute $0$. Hence
$$\bigl\langle v_{r, Y},\, T_\infty(\sigma)\, v_{r, Y}\bigr\rangle = \sum_{p \le Y}\sum_{k=1}^\infty \frac{\log p}{p^{k\sigma}}\,r^k.$$
For fixed $(r, Y)$, the truncated vectors $P_N v_{r,Y}$ satisfy $\|P_N v_{r,Y} - v_{r,Y}\|_2 \to 0$ as $N \to \infty$; because $T_\infty(\sigma)$ is bounded on $\ell^2(\mathbb{N})$ ($\|T_\infty(\sigma)\|_{\mathrm{op}} \le -\frac{\zeta'}{\zeta}(\sigma)$), it follows that
$$\liminf_{N\to\infty} \bigl\|T_N(\sigma)\bigr\|_{\mathrm{op}} \ge \lim_{N\to\infty} \frac{\langle P_N v_{r,Y}, T_N(\sigma) P_N v_{r,Y}\rangle}{\|P_N v_{r,Y}\|_2^2} = \bigl\langle v_{r,Y}, T_\infty(\sigma) v_{r,Y}\bigr\rangle = \sum_{p \le Y}\sum_{k=1}^\infty \frac{\log p}{p^{k\sigma}}\,r^k.$$
Letting $r \to 1^-$ and $Y \to \infty$ (by monotone convergence) yields $\liminf_{N\to\infty} \|T_N(\sigma)\|_{\mathrm{op}} \ge \sum_p \sum_{k=1}^\infty \frac{\log p}{p^{k\sigma}} = -\frac{\zeta'}{\zeta}(\sigma)$. This completes the proof of Theorem 1. $\square$

---

## 4. Theorem 2: Exact Bi-Quadratic Character–Weil Identity, Universal Sieve-Free Wrap-Around Bound, and $NP = q$ Spectral Gap

### Setup and Statement of Theorem 2

Let $q \ge 3$ be a prime, $2 \le N < q$, and $c \in \mathbf{1}^\perp \subset \mathbb{C}^N$ with $\|c\|_2 = 1$. For any non-principal (hence primitive) character $\chi \bmod q$ with parity $a_\chi \in \{0, 1\}$ ($\chi(-1) = (-1)^{a_\chi}$) and any admissible Weil test function $\Phi$ supported on $[-\log P, \log P]$ ($P \ge 2$, $\Phi(0) = 1$, $\widehat\Phi \ge 0$), Weil's explicit formula [14, Theorem 5.12] states
$$W_\chi(\Phi) := \sum_{\rho_\chi} \widehat\Phi(\gamma_\chi) = W_{\mathrm{arch}}(q, a_\chi; \Phi) - \sum_{2 \le n \le P} \frac{\Lambda(n)\,\Phi(\log n)}{\sqrt{n}}\bigl(\chi(n) + \overline{\chi}(n)\bigr), \tag{4.1}$$
where $\rho_\chi = \frac12 + i\gamma_\chi$ runs over the nontrivial zeros of $L(s, \chi)$ counted with multiplicity (with $\gamma_\chi \in \mathbb{C}$ if any zero lies off the critical line), and
$$W_{\mathrm{arch}}(q, a_\chi; \Phi) := \log\frac{q}{\pi} + \frac{1}{2\pi}\int_{\mathbb{R}} \widehat\Phi(t)\,\operatorname{Re}\psi_\Gamma\!\left(\frac14 + \frac{a_\chi}{2} + \frac{it}{2}\right)dt.$$
Define the **wrap-around remainder matrix** $W_{q,N,P}^{(\sigma)}(\Phi) := A_{q,N,P}^{(\sigma)}(\Phi) + A_{q,N,P}^{(\sigma)}(\Phi)^*$ on $\mathbb{C}^N$ (for any $\sigma \in [\frac12, 1]$ and $t_0 \in \mathbb{R}$, writing $W_{q,N,P}^{(\sigma)}(\Phi; t_0)$ when $t_0$-twisted), where the directed wrap-around matrix $A = A_{q,N,P}^{(\sigma)}(\Phi; t_0)$ has entries
$$A_{j,k} := \sum_{\substack{2 \le n \le P \\ q \nmid n,\ kn > N \\ kn \equiv j \pmod q}} \frac{\Lambda(n)\,\Phi(\log n)}{n^\sigma}\,n^{-it_0} \qquad (1 \le j, k \le N). \tag{4.2}$$
Note that $W_{q,N,P}^{(\sigma)}(\Phi; t_0)$ is Hermitian and includes diagonal entries $j = k$ whenever $n = p^r \equiv 1 \pmod q$ with $p^r \le P$ (which activate precisely when $P > q$).

**Theorem 2 (Bi-Quadratic Character–Weil Identity and Universal Sieve-Free Wrap-Around Bound).** *Let $q \ge 3$ be prime, $2 \le N < q$, $P \ge 2$, $\Phi$ an admissible Weil test function supported on $[-\log P, \log P]$ with $\Phi(0) = 1$, and $c \in \mathbf{1}^\perp \subset \mathbb{C}^N$ a unit vector.*

*(a) **Exact Identity and Parity Balance.** If $2 \le N < q/2$ (requiring $q \ge 5$), then the family weights $p_c(\chi) = \frac{|D_c(\chi)|^2}{q-1}$ satisfy exact parity balance $\sum_{\chi \ne \chi_0,\, a_\chi = 0} p_c(\chi) = \sum_{\chi \ne \chi_0,\, a_\chi = 1} p_c(\chi) = \frac12$, and*
$$\sum_{\chi \ne \chi_0} p_c(\chi)\,W_\chi(\Phi) = W_{\mathrm{arch}}^{\mathrm{avg}}(q; \Phi) - 2\bigl\langle c, T_N^{(\Phi)}(\tfrac12) c\bigr\rangle - \bigl\langle c, W_{q,N,P}^{(\frac12)}(\Phi) c\bigr\rangle, \tag{4.3}$$
*where by Gauss's duplication formula,*
$$W_{\mathrm{arch}}^{\mathrm{avg}}(q; \Phi) := \log\frac{q}{2\pi} + \frac{1}{2\pi}\int_{\mathbb{R}} \widehat\Phi(t)\,\operatorname{Re}\psi_\Gamma\!\left(\tfrac12 + it\right)dt \ge \log q - \gamma - \log(8\pi). \tag{4.4}$$
*Whenever $N p_{\max}(P) < q$ (where $p_{\max}(P)$ is the largest prime power $\le P$), $W_{q,N,P}^{(\sigma)}(\Phi; t_0) \equiv 0$ identically.*

*(b) **Universal $\sigma \in [\frac12, 1]$ Sieve-Free Wrap-Around Bound.** For every prime $q \ge 3$, every $1 \le N < q$, every $P \ge 2$ (including $P > q$), every $t_0 \in \mathbb{R}$, and every bounded even $\Phi$ supported on $[-\log P, \log P]$,*
$$\bigl\|W_{q,N,P}^{(\sigma)}(\Phi; t_0)\bigr\|_{\mathrm{op}} \le \begin{cases} \dfrac{2\sqrt{2}\,\|\Phi\|_\infty\,N\,P^{1-\sigma}\sqrt{\log P\cdot\log(NP)}}{(1-\sigma)\,q} & \left(\frac12 \le \sigma < 1\right),\\[10pt] \dfrac{2\sqrt{2}\,\|\Phi\|_\infty\,N\sqrt{\log P\cdot\log(NP)}\,\log(eNP/q)}{q} & (\sigma = 1,\ NP \ge q). \end{cases} \tag{4.5}$$
*When $NP < q$, $\|W_{q,N,P}^{(\sigma)}(\Phi; t_0)\|_{\mathrm{op}} = 0$.*

*(c) **Corollary 2A (Unconditional Family Weil Positivity past $P > q$).** At $\sigma = \frac12$, for any $2 \le N < q/2$ and $P \ge 2$ with $N\sqrt{P} \le \delta\,\frac{q}{\log(NP)}$ (for a sufficiently small absolute constant $\delta > 0$, allowing $P \gg q^{2 - 2\alpha}/(\log q)^2 > q$ whenever $N \le q^\alpha$ with $\alpha < \frac12$), every admissible $\Phi$ with $0 \le \Phi \le 1$ satisfies $\sum_{\chi \ne \chi_0} p_c(\chi) W_\chi(\Phi) > 0$ unconditionally for all unit $c \in \mathbf{1}^\perp$ (under the fixed-choice or uniform threshold $\log q > 2\|T_N^{(\Phi)}(\frac12)\|_{\mathrm{op}} + \|W_{q,N,P}^{(\frac12)}(\Phi)\|_{\mathrm{op}} + \gamma + \log(8\pi)$).*

*(d) **Corollary 2B ($NP = q$ Beckner–Brascamp–Lieb Spectral Gap for Smooth Mellin-Profile Trial Vectors).** Consider the zero-wrap boundary $N = \lfloor q^\alpha\rfloor$, $P = \lfloor q^{1-\alpha}\rfloor$ ($\alpha \in (0, 1)$, so $NP \le q$). For any $f \in L^2([0, \alpha])$ and $h \in L^2([0, 1-\alpha])$ with $\|f\|_2 = \|h\|_2 = 1$, sharp Young's inequality (Beckner [15], Brascamp–Lieb [16]) yields*
$$\|f * h\|_2^2 \le \min\!\left(\alpha,\ 1-\alpha,\ \frac{4}{3\sqrt{3}}\sqrt{\alpha(1-\alpha)}\right) \le \frac{2}{3\sqrt{3}} \approx 0.384900,$$
*and the strict budget-splitting inequality $\|f * h\|_2^2 + \|h\|_1^2 < 1$ holds for every $\alpha \in (0, 1)$. In particular, for any auto-correlation Weil test function $\Phi(u) = (g * \tilde g)(u / \log q)$ with real-valued $g \in C_c^1((-\frac{1-\alpha}{2}, \frac{1-\alpha}{2}); \mathbb{R})$ and $\|g\|_2 = 1$ ($\Phi \in C_c^2([-(1-\alpha)\log q, (1-\alpha)\log q])$ even, $\Phi(0) = 1$, $\widehat\Phi \ge 0$), and any smooth Mellin-profile trial sequence $c^{(q)} \in \mathbb{C}^N$ of the form $c_j^{(q)} = Z_N^{-1} j^{-1/2} f(\frac{\log j}{\log q})$ ($1 \le j \le N$, where $f \in C^1([0, \alpha])$ with $\|f\|_2 = 1$ and $Z_N := (\sum_{j=1}^N j^{-1}|f(\frac{\log j}{\log q})|^2)^{1/2}$), we have the continuum limit*
$$\lim_{q\to\infty}\frac{1}{\log q}\bigl\langle c^{(q)}, 2T_N^{(\Phi)}(\tfrac12) c^{(q)}\bigr\rangle = \|f * g\|_2^2 \le \frac{2}{3\sqrt{3}} \approx 0.384900 < 1.$$
*(This cap applies to the smooth Mellin-profile trial class $c_j^{(q)} \propto j^{-1/2} f(\log j/\log q)$ and auto-correlation kernels $\Phi = g * \tilde g$; it does not rule out arbitrary non-smooth or arithmetically structured vectors $c \in \mathbb{C}^N$.)*

---

### Proof of Theorem 2

#### Proof of Part (a)

Since $c \in \mathbf{1}^\perp$, $D_c(\chi_0) = \sum_{j=1}^N c_j = 0$, so sums over $\chi \ne \chi_0$ equal sums over all $\chi \bmod q$. Because $1 \le N < q/2$, for any $1 \le j, k \le N$ we have $j + k < q$, so $j \equiv -k \pmod q$ never occurs, while $j \equiv k \pmod q$ holds iff $j = k$. Therefore, by character orthogonality,
$$\sum_{\chi \bmod q} \chi(-1)\,|D_c(\chi)|^2 = \sum_{j,k=1}^N c_j\overline{c_k}\sum_{\chi \bmod q}\chi(-j\overline{k}) = 0.$$
Combining with $\sum_{\chi \ne \chi_0} |D_c(\chi)|^2 = (q-1)\|c\|_2^2 = q-1$ gives $\sum_{a_\chi = 0} p_c(\chi) = \sum_{a_\chi = 1} p_c(\chi) = \frac12$. Averaging the Archimedean term against $p_c(\chi)$ therefore produces
$$W_{\mathrm{arch}}^{\mathrm{avg}}(q;\Phi) = \log\frac{q}{\pi} + \frac{1}{2\pi}\int_{\mathbb{R}} \widehat\Phi(t)\,\operatorname{Re}\frac{\psi_\Gamma(\frac14 + \frac{it}{2}) + \psi_\Gamma(\frac34 + \frac{it}{2})}{2}\,dt.$$
Applying Gauss's duplication identity $\frac12(\psi_\Gamma(z) + \psi_\Gamma(z + \frac12)) = \psi_\Gamma(2z) - \log 2$ at $z = \frac14 + \frac{it}{2}$ yields (4.4). Because $\operatorname{Re}\psi_\Gamma(\frac12 + it)$ is strictly increasing in $|t|$ (from $\frac{d}{d(t^2)}\operatorname{Re}\psi_\Gamma(\frac12+it) = \sum_{m=0}^\infty \frac{m+\frac12}{((m+\frac12)^2 + t^2)^2} > 0$) and $\widehat\Phi \ge 0$ integrates to $2\pi$, we have $\operatorname{Re}\psi_\Gamma(\frac12+it) \ge \psi_\Gamma(\frac12) = -\gamma - 2\log 2$, giving $W_{\mathrm{arch}}^{\mathrm{avg}}(q;\Phi) \ge \log\frac{q}{2\pi} - \gamma - 2\log 2 = \log q - \gamma - \log(8\pi)$.

For the prime-power sum in (4.1), for each $2 \le n \le P$ with $q \nmid n$, character orthogonality gives
$$\frac{1}{q-1}\sum_{\chi \ne \chi_0} |D_c(\chi)|^2\,\chi(n) = \sum_{j,k=1}^N \overline{c_j} c_k \cdot \frac{1}{q-1}\sum_{\chi \bmod q} \chi(kn\overline{j}) = \sum_{\substack{1 \le j, k \le N \\ kn \equiv j \pmod q}} \overline{c_j} c_k.$$
Each pair $(j, k)$ satisfying $kn \equiv j \pmod q$ satisfies either $kn = j$ (exact divisibility, contributing to $T_N^{(\Phi)}(\frac12)$) or $kn > N$ (modular wrap-around, since $kn \ge 2k > k$ and $kn \equiv j \le N$ with $kn \ne j$ forces $kn \ge q + j > N$). Adding the conjugate term $\overline{\chi}(n)$ contributes the Hermitian adjoint, producing precisely $2\langle c, T_N^{(\Phi)}(\frac12)c\rangle + \langle c, W_{q,N,P}^{(\frac12)}(\Phi)c\rangle$ and proving (4.3). Finally, if $N p_{\max}(P) < q$, then for every prime power $n \le P$ and $1 \le k \le N$ we have $kn < q$, so $kn \equiv j \pmod q$ implies $kn = j$, hence $A_{q,N,P}^{(\sigma)} \equiv 0$.

#### Proof of Part (b): The 6-Line Sieve-Free Schur Bound

By the triangle inequality, $\|W_{q,N,P}^{(\sigma)}(\Phi; t_0)\|_{\mathrm{op}} \le \|A\|_{\mathrm{op}} + \|A^*\|_{\mathrm{op}} = 2\|A\|_{\mathrm{op}}$, and by Schur's test $\|A\|_{\mathrm{op}} \le \sqrt{R_{\max} C_{\max}}$, where $R_{\max} := \max_{1 \le j \le N}\sum_{k=1}^N |A_{j,k}|$ and $C_{\max} := \max_{1 \le k \le N}\sum_{j=1}^N |A_{j,k}|$.

1. **Column-sum bound ($C_{\max}$).** Fix $1 \le k \le N$. Every pair $(j, n)$ with $1 \le j \le N$, $2 \le n \le P$, $kn > N$, and $kn \equiv j \pmod q$ satisfies $kn = mq + j$ for a unique integer $m \ge 1$ with $1 \le m \le M_k := \lfloor kP/q\rfloor$ (if $kP < q$, the column sum is $0$). For each fixed $m \in \{1,\dots,M_k\}$, every valid $n = (mq+j)/k$ satisfies $n > mq/k$ and $\Lambda(n) \le \log P$. Since $1 \le k \le N$, the number of $j \in \{1,\dots,N\}$ for which $k \mid (mq + j)$ is at most $\lceil N/k\rceil < N/k + 1 \le 2N/k$. Summing over $m$ gives
   $$C_k := \sum_{j=1}^N |A_{j,k}| \le \|\Phi\|_\infty\,(\log P)\,\frac{2N}{k}\sum_{m=1}^{M_k} \left(\frac{k}{mq}\right)^\sigma = \|\Phi\|_\infty\,(\log P)\,\frac{2N}{q^\sigma k^{1-\sigma}}\sum_{m=1}^{M_k} \frac{1}{m^\sigma}.$$
   For $\frac12 \le \sigma < 1$, bounding $\sum_{m=1}^{M_k} m^{-\sigma} \le \int_0^{M_k} t^{-\sigma}\,dt = \frac{M_k^{1-\sigma}}{1-\sigma} \le \frac{(kP/q)^{1-\sigma}}{1-\sigma}$ cancels $k^{1-\sigma}$ identically and gives
   $$C_{\max} \le \frac{2\,\|\Phi\|_\infty\,(\log P)\,N\,P^{1-\sigma}}{(1-\sigma)\,q}.$$
   For $\sigma = 1$ (with $NP \ge q$), $\sum_{m=1}^{M_k} m^{-1} \le 1 + \log M_k \le \log(eNP/q)$ gives
   $$C_{\max} \le \frac{2\,\|\Phi\|_\infty\,(\log P)\,N\,\log(eNP/q)}{q}.$$

2. **Row-sum bound ($R_{\max}$).** Fix $1 \le j \le N$. Every pair $(k, n)$ with $1 \le k \le N$, $2 \le n \le P$, $kn > N$, and $kn \equiv j \pmod q$ satisfies $kn = mq + j$ for a unique integer $1 \le m \le \lfloor (NP - j)/q\rfloor \le \lfloor NP/q\rfloor$ (so $mq + j \le NP$ holds literally for every contributing $m$). For each fixed $m$, every factor $n \mid (mq + j)$ with $(mq+j)/n = k \le N$ satisfies $n \ge (mq+j)/N > mq/N$, and the exact von Mangoldt divisor identity yields
   $$\sum_{\substack{n \mid (mq + j) \\ 2 \le n \le P,\ (mq+j)/n \le N}} \Lambda(n) \le \sum_{n \mid (mq+j)} \Lambda(n) = \log(mq + j) \le \log(NP).$$
   Summing over $1 \le m \le \lfloor NP/q\rfloor$ without any sieve or divisor bound gives
   $$R_j := \sum_{k=1}^N |A_{j,k}| \le \|\Phi\|_\infty\,\log(NP)\,\frac{N^\sigma}{q^\sigma}\sum_{m=1}^{\lfloor NP/q\rfloor} \frac{1}{m^\sigma},$$
   which yields $R_{\max} \le \frac{\|\Phi\|_\infty\,\log(NP)\,N\,P^{1-\sigma}}{(1-\sigma)\,q}$ for $\frac12 \le \sigma < 1$ and $R_{\max} \le \frac{\|\Phi\|_\infty\,\log(NP)\,N\,\log(eNP/q)}{q}$ for $\sigma = 1$ ($NP \ge q$).

3. **Schur combination.** Combining $\|W_{q,N,P}^{(\sigma)}(\Phi; t_0)\|_{\mathrm{op}} \le 2\sqrt{R_{\max} C_{\max}}$ produces the exact constant $2\sqrt{2}$ in (4.5).

This bound holds verbatim for all $P \ge 2$ including $P > q$: diagonal wrap-around terms $j = k$ with $p^r \equiv 1 \pmod q$ correspond to $kn = mq + k$ ($n = 1 + mq/k$) and are automatically counted inside both $R_j$ and $C_k$.

#### Proof of Corollaries 2A and 2B

**Corollary 2A.** Combining (4.3), (4.4), Theorem 1(a1) (for $0 \le \Phi \le 1$, entrywise nonnegativity gives $\|T_N^{(\Phi)}(\frac12)\|_{\mathrm{op}} \le \|T_N(\frac12)\|_{\mathrm{op}} < \frac12\log N$), and (4.5) at $\sigma = \frac12$ yields
$$\sum_{\chi \ne \chi_0} p_c(\chi)\,W_\chi(\Phi) > \log q - \log N - \gamma - \log(8\pi) - \frac{4\sqrt{2}\,N\sqrt{P}\sqrt{\log P\cdot\log(NP)}}{q}.$$
Whenever $N \le q^{1/2 - \epsilon}$ and $N\sqrt{P} \le \delta q/\log(NP)$, the wrap-around term is bounded by $4\sqrt{2}\,\delta$, so for $q$ sufficiently large the right-hand side is strictly positive while $P$ ranges up to $\delta^2 q^{1 + 2\epsilon}/(\log q)^2 \gg q$.

**Corollary 2B.** On the zero-wrap boundary $N = \lfloor q^\alpha\rfloor$, $P = \lfloor q^{1-\alpha}\rfloor$ ($\alpha \in (0, 1)$), for any $f \in L^2([0, \alpha])$ and $h \in L^2([0, 1-\alpha])$ with $\|f\|_2 = \|h\|_2 = 1$, sharp Young's inequality (Beckner [15], Brascamp–Lieb [16]) with exponent triple $(p_1, p_2, r) = (\frac43, \frac43, 2)$ ($C_{4/3}^2 C_2' = \frac{2}{3^{3/4}}$, so $\|f * h\|_2^2 \le \frac{4}{3\sqrt{3}}\|f\|_{4/3}^2\|h\|_{4/3}^2$) combined with Hölder's inequality $\|f\|_{4/3} \le \alpha^{1/4}\|f\|_2$ and $\|h\|_{4/3} \le (1-\alpha)^{1/4}\|h\|_2$ yields
$$\|f * h\|_2^2 \le \frac{4}{3\sqrt{3}}\sqrt{\alpha(1-\alpha)} \le \frac{2}{3\sqrt{3}} \approx 0.384900.$$
Simultaneously, standard Young's inequality $\|f * h\|_2 \le \min(\|f\|_1\|h\|_2, \|f\|_2\|h\|_1) \le \min(\sqrt{\alpha}, \sqrt{1-\alpha})$ gives $\|f * h\|_2^2 \le \min(\alpha, 1-\alpha)$. For the budget-splitting inequality $\|f * h\|_2^2 + \|h\|_1^2 < 1$: by Cauchy–Schwarz $\|h\|_1^2 \le 1 - \alpha$, while $\|f * h\|_2^2 \le \min(\alpha, \frac{4}{3\sqrt{3}}\sqrt{\alpha(1-\alpha)})$. When $\alpha \le \frac{16}{43}$ we have $\|f * h\|_2^2 < \alpha$ strictly because the convolution of two compactly supported $L^2$ functions on intervals of positive length cannot attain equality in $\|f * h\|_2 \le \|f\|_1\|h\|_2$ (equality requires $|f| * |h|$ to be a single point-mass translate of $|h|$); when $\alpha > \frac{16}{43}$ we have $\frac{4}{3\sqrt{3}}\sqrt{\alpha(1-\alpha)} + (1-\alpha) < 1$ because $\frac{16}{27}\alpha(1-\alpha) < \alpha^2 \iff \alpha > \frac{16}{43}$. Thus $\|f * h\|_2^2 + \|h\|_1^2 < 1$ strictly for every $\alpha \in (0, 1)$. Finally, for any auto-correlation kernel $\Phi(u) = (g * \tilde g)(u/\log q)$ with real-valued $g \in C_c^1((-\frac{1-\alpha}{2}, \frac{1-\alpha}{2}); \mathbb{R})$ ($\|g\|_2 = 1$, $\tilde g(t) := g(-t)$, so $\Phi \in C_c^2$ is real and even) and smooth Mellin-profile vector $c_j^{(q)} = Z_N^{-1} j^{-1/2} f(\frac{\log j}{\log q})$ ($f \in C^1([0,\alpha])$, $\|f\|_2 = 1$), Euler–Maclaurin summation gives $Z_N^2 = (\log q)(1 + o(1))$, and Mertens's theorem $\sum_{n \le x}\frac{\Lambda(n)}{n} = \log x + O(1)$ together with partial summation yields
$$\frac{1}{\log q}\bigl\langle c^{(q)}, 2T_N^{(\Phi)}(\tfrac12) c^{(q)}\bigr\rangle = \frac{2}{Z_N^2 \log q}\operatorname{Re}\sum_{n=2}^N \frac{\Lambda(n)}{n}\Phi(\log n)\sum_{j=1}^{\lfloor N/n\rfloor}\frac{\overline{f(\frac{\log j}{\log q})} f(\frac{\log(jn)}{\log q})}{j} \xrightarrow[q\to\infty]{} \int_0^\alpha\int_0^\alpha \overline{f(x)}f(y)(g * \tilde g)(x - y)\,dx\,dy = \|f * g\|_2^2.$$
Translating $g$ to $h(t) := g(t - \frac{1-\alpha}{2}) \in L^2([0, 1-\alpha])$ preserves $\|f * g\|_2 = \|f * h\|_2$, so the Beckner–Brascamp–Lieb cap gives $\|f * g\|_2^2 \le \frac{2}{3\sqrt{3}} \approx 0.384900$ uniformly over all $\alpha \in (0, 1)$ within this smooth Mellin-profile class. $\square$

---

## 5. Theorem 3: Unconditional Fejér Extremal Low-Lying Zero Spread

### Statement of Theorem 3

**Theorem 3 (Unconditional Fejér Extremal Low-Lying Zero Spread).** *For $\beta > 0$ and a prime $q \ge 3$, let $\Phi_\beta(u) := (1 - |u|/(\beta\log q))_+$ be the Fejér test function of support $[-\beta\log q, \beta\log q]$ ($\Phi_\beta(0) = 1$, $\widehat\Phi_\beta(t) = \frac{4\sin^2(\frac12\beta t\log q)}{\beta t^2\log q} \ge 0$). For $\alpha \in (0, \frac23]$ and $\beta = 2 - 2\alpha$, the largest eigenvalue $\lambda(\alpha)$ of the continuum integral operator $(K_\alpha f)(x) := \int_0^\alpha (1 - \frac{|x-y|}{\beta})_+ f(y)\,dy$ on $L^2([0, \alpha])$ is given explicitly by*
$$\lambda(\alpha) = \frac{\alpha^2}{2(2 - 2\alpha)\,x(\alpha)^2}, \qquad \text{where } x(\alpha) \in \bigl(0, \tfrac{\pi}{2}\bigr) \text{ solves } x\tan x = \frac{\alpha}{4 - 5\alpha}. \tag{5.1}$$
*The function $\lambda(\alpha)$ attains its unique maximum on $(0, \frac23]$ at*
$$\alpha_* = 0.6290479050749301\dots, \qquad \beta_* = 2 - 2\alpha_* = 0.7419041898501398\dots, \qquad x_* = 0.7656266795262998\dots,$$
*with maximum value $\lambda_* := \lambda(\alpha_*) = 0.4549414461791897\dots$. Consequently, unconditionally (with zero GRH and zero sieves), for all sufficiently large primes $q$ there exist primitive characters $\chi_{\min}, \chi_{\max} \pmod q$ such that*
$$W_{\chi_{\min}}(\Phi_{\beta_*}) \le \bigl(1 - \lambda_* + O(\tfrac{\log\log q}{\log q})\bigr)\log q \approx \bigl(0.545059 + o(1)\bigr)\log q, \tag{5.2}$$
$$W_{\chi_{\max}}(\Phi_{\beta_*}) \ge \bigl(1 + \lambda_* - O(\tfrac{\log\log q}{\log q})\bigr)\log q \approx \bigl(1.454941 - o(1)\bigr)\log q. \tag{5.3}$$

*(Remark: Even though $\Phi_{\beta_*}$ has support $\beta_* \approx 0.74190 < 1$, optimizing $N = q^{\alpha_*}$ past $\sqrt{q}$ with $N^2 P = q^2/(\log q)^4$ achieves a $\pm 45.49\%$ zero-sum spread around the mean $\log q$ purely from elementary orthogonality and Theorem 2(b). By contrast, an unweighted family average gives only $\frac{1}{q-2}\sum_{\chi \ne \chi_0} W_\chi(\Phi_{\beta_*}) = (1 + o(1))\log q$.)*

---

### Proof of Theorem 3

**Step 1 (4-line exact ODE solution of $K_\alpha$ on $(0, \frac23]$).** When $0 < \alpha \le \frac23$, we have $\beta = 2 - 2\alpha \ge \alpha$, so $|x - y| \le \alpha \le \beta$ for all $x, y \in [0, \alpha]$, and the truncation $(\cdot)_+$ is inactive: $(K_\alpha f)(x) = \int_0^\alpha (1 - \frac{|x-y|}{\beta})f(y)\,dy$. Because $K_\alpha$ has a strictly positive symmetric continuous kernel, its largest eigenvalue $\lambda(\alpha) > 0$ is simple with a strictly positive even eigenfunction $f(x) = f(\alpha - x)$ around the midpoint $x = \alpha/2$. Differentiating $\lambda f(x) = \int_0^\alpha (1 - \frac{|x-y|}{\beta})f(y)\,dy$ twice yields
$$\lambda f'(x) = -\frac{1}{\beta}\int_0^x f(y)\,dy + \frac{1}{\beta}\int_x^\alpha f(y)\,dy, \qquad \lambda f''(x) = -\frac{2}{\beta}\,f(x). \tag{5.4}$$
Hence $f(x) = \cos\bigl(\omega(x - \frac{\alpha}{2})\bigr)$ with $\omega := \sqrt{\frac{2}{\beta\lambda}} > 0$, and positivity on $[0, \alpha]$ forces $x := \frac{\omega\alpha}{2} \in (0, \frac{\pi}{2})$. Evaluating the integral equation at the endpoint $x_{\mathrm{pt}} = 0$ gives
$$\lambda\cos x = \int_0^\alpha \left(1 - \frac{y}{\beta}\right)\cos\!\left(\omega\Bigl(y - \frac{\alpha}{2}\Bigr)\right)dy = \left(1 - \frac{\alpha}{2\beta}\right)\int_0^\alpha \cos\!\left(\omega\Bigl(y - \frac{\alpha}{2}\Bigr)\right)dy = \left(1 - \frac{\alpha}{2\beta}\right)\frac{2\sin x}{\omega},$$
where we used the oddness of $y - \frac{\alpha}{2}$ around $\frac{\alpha}{2}$ to cancel the linear term. Substituting $\lambda = \frac{2}{\beta\omega^2}$ and $\omega = \frac{2x}{\alpha}$ turns this boundary condition into
$$\frac{\alpha^2}{2\beta x^2}\cos x = \frac{2\beta - \alpha}{2\beta}\cdot\frac{\alpha\sin x}{x} \iff x\tan x = \frac{\alpha}{2\beta - \alpha} = \frac{\alpha}{4 - 5\alpha},$$
and $\lambda(\alpha) = \frac{2}{\beta\omega^2} = \frac{\alpha^2}{2(2-2\alpha)x^2}$, proving (5.1).

On $(0, \frac23]$, $t := \frac{\alpha}{4-5\alpha} = x\tan x$ increases smoothly from $0$ to $1$, so $x(\alpha)$ increases smoothly from $0$ to $x(\frac23) \approx 0.86033$. Differentiating $\log\lambda(\alpha) = 2\log\alpha - \log(1-\alpha) - 2\log x - \log 4$ implicitly via $\frac{dx}{d\alpha}(x\sec^2 x + \tan x) = \frac{4}{(4-5\alpha)^2}$ and substituting $\alpha = \frac{4t}{1+5t}$ and $x^2\sec^2 x = x^2 + t^2$ yields
$$\frac{d}{d\alpha}\log\lambda(\alpha) = \frac{(1+5t)\,\bigl((1+3t)x^2 - 2t^2(1+t)\bigr)}{2t(1+t)(t + t^2 + x^2)} = \frac{(1+5t)t}{2(1+t)(t + t^2 + x^2)}\,g(x),$$
where $g(x) := \cot^2 x + 3x\cot x - 2 - 2x\tan x$. Each of $\cot^2 x$, $x\cot x$, and $-2x\tan x$ is strictly decreasing on $(0, \frac{\pi}{2})$, with $\lim_{x\to 0^+} g(x) = +\infty$ and $g(x(\frac23)) = 4x(\frac23)^2 - 4 < 0$ (since $x(\frac23) < 0.87 < 1$). Thus $\lambda(\alpha)$ is strictly unimodal with a unique maximum on $(0, \frac23]$ at $\alpha_* = 0.6290479050749301\dots$ ($\beta_* = 0.7419041898501398\dots$, $x_* = 0.7656266795262998\dots$, $\lambda_* = 0.4549414461791897\dots$). Note that for $\alpha > \frac23$ the support $\beta = 2-2\alpha < \alpha$ shrinks below $\alpha$; $200 \times 200$ discretizations confirm $\lambda(\alpha)$ decreases strictly past $\frac23$ (and our theorem only requires evaluating the explicit lower-bound trial vector at $\alpha_* < \frac23$).

**Step 2 (Wrap-around budget along $N^2 P = q^2 / (\log q)^4$).** Fix $\alpha = \alpha_* \in (0, \frac23)$ and $\beta = \beta_* = 2 - 2\alpha_*$. For large prime $q$, choose
$$N := \left\lfloor \frac{q^{\alpha_*}}{(\log q)^2}\right\rfloor, \qquad P := q^{\beta_*}, \qquad \text{so that } N\sqrt{P} \le \frac{q}{(\log q)^2}.$$
Note that $N < q^{\alpha_*} < q/2$ for all large $q$. By Theorem 2(b) at $\sigma = \frac12$ (with $\|\Phi_{\beta_*}\|_\infty = 1$ and $NP \le q^{\alpha_* + \beta_*} = q^{2 - \alpha_*}$),
$$\bigl\|W_{q,N,P}^{(\frac12)}(\Phi_{\beta_*})\bigr\|_{\mathrm{op}} \le \frac{4\sqrt{2}\,N\sqrt{P}\sqrt{\log P\cdot\log(NP)}}{q} \le \frac{4\sqrt{2}\,\sqrt{\beta_*(2-\alpha_*)}\log q}{(\log q)^2} = O\!\left(\frac{1}{\log q}\right). \tag{5.5}$$
Meanwhile, by (4.4) and $\Phi_{\beta_*}(0) = 1$, $W_{\mathrm{arch}}^{\mathrm{avg}}(q; \Phi_{\beta_*}) = \log q + O(1)$ (specifically, $|\frac{1}{2\pi}\int_{\mathbb{R}} \widehat\Phi_{\beta_*}(t)\operatorname{Re}\psi_\Gamma(\frac12+it)\,dt| = O(1)$ since $\widehat\Phi_{\beta_*}(t)$ concentrates on $|t| \ll (\log q)^{-1}$ and decays as $O((\beta_*\log q)^{-1} t^{-2})$ for $|t| \ge (\log q)^{-1}$, while $|\operatorname{Re}\psi_\Gamma(\frac12+it)| \ll 1 + \log(1 + |t|)$).

**Step 3 (Discrete cosine amplifier, discretization error, and $O(1)$ projection onto $\mathbf{1}^\perp$).** Define the smooth continuum eigenfunction $f(u) := \cos\bigl(\frac{2x_*}{\alpha_*}(u - \frac{\alpha_*}{2})\bigr)$ on $[0, \alpha_*]$, normalized by $\int_0^{\alpha_*} f(u)^2\,du = \frac{\alpha_*}{2}(1 + \frac{\sin(2x_*)}{2x_*}) =: C_f > 0$. Set $c_{\mathrm{raw}}(j) := \frac{f(\log j / \log q)}{\sqrt{j}}$ for $1 \le j \le N$, and normalize $\tilde c := c_{\mathrm{raw}} / \|c_{\mathrm{raw}}\|_2$.

1. *Norm and quadratic form of $\tilde c$:* By Euler–Maclaurin summation on $g(t) = f(\frac{\log t}{\log q})^2 / t$ (noting $\|g'\|_1 = O(1)$ since $f$ has bounded derivative on $[0, \alpha_*]$) and $\log N = \alpha_*\log q - 2\log\log q + O(1)$,
   $$\|c_{\mathrm{raw}}\|_2^2 = \sum_{j=1}^N \frac{f(\log j/\log q)^2}{j} = (\log q)\int_0^{\alpha_*} f(u)^2\,du + O(\log\log q) = C_f\log q + O(\log\log q).$$
   Similarly, for each prime power $n \le N$ (noting $N < P$ since $\alpha_* < \beta_*$),
   $$\sum_{j=1}^{\lfloor N/n\rfloor} \frac{f(\frac{\log j}{\log q})\,f(\frac{\log j + \log n}{\log q})}{j} = (\log q)\int_0^{\alpha_* - \frac{\log n}{\log q}} f(u)\,f\!\left(u + \frac{\log n}{\log q}\right)du + O(\log\log q).$$
   Multiplying by $2\cdot\frac{\Lambda(n)\Phi_{\beta_*}(\log n)}{2n} = \frac{\Lambda(n)\Phi_{\beta_*}(\log n)}{n}$ and summing over $2 \le n \le N$ via Mertens's estimate $\sum_{n \le X} \frac{\Lambda(n)}{n} = \log X + O(1)$ (summation by parts on the smooth bounded-variation function $v \mapsto \Phi_{\beta_*}(v\log q)\int_0^{\alpha_*-v} f(u)f(u+v)\,du$) yields
   $$2\bigl\langle \tilde c, T_N^{(\Phi_{\beta_*})}(\tfrac12)\tilde c\bigr\rangle = \frac{2(\log q)^2\int_0^{\alpha_*} \Phi_{\beta_*}(v\log q)\int_0^{\alpha_*-v} f(u)f(u+v)\,du\,dv + O(\log q\cdot\log\log q)}{C_f\log q + O(\log\log q)} = \lambda_*\log q + O(\log\log q),$$
   since changing variables $y = u + v$ turns $2\int_0^{\alpha_*}\int_0^{\alpha_*-v} \Phi_{\beta_*}(v\log q) f(u)f(u+v)\,du\,dv$ into $\int_0^{\alpha_*}\int_0^{\alpha_*} \Phi_{\beta_*}(|x-y|\log q) f(x)f(y)\,dx\,dy = \lambda_* C_f$.

2. *$O(1)$ projection onto $\mathbf{1}^\perp$:* Let $e := N^{-1/2}\mathbf{1}$ be the unit constant vector, $\eta := \langle \tilde c, e\rangle$, and $c_+ := (\tilde c - \eta e)/\sqrt{1 - \eta^2} \in \mathbf{1}^\perp$. Because $f$ is bounded and smooth,
   $$\eta = \frac{1}{\sqrt{N}\|c_{\mathrm{raw}}\|_2}\sum_{j=1}^N \frac{f(\log j/\log q)}{\sqrt{j}} = \frac{O(\sqrt{N})}{\sqrt{N}\sqrt{\log q}} = O\!\left(\frac{1}{\sqrt{\log q}}\right).$$
   Expanding the Rayleigh quotient gives
   $$2\bigl\langle c_+, T_N^{(\Phi_{\beta_*})}(\tfrac12) c_+\bigr\rangle = \frac{2\langle \tilde c, T\tilde c\rangle - 4\eta\langle \tilde c, Te\rangle + 2\eta^2\langle e, Te\rangle}{1 - \eta^2},$$
   where $T := T_N^{(\Phi_{\beta_*})}(\frac12)$. Both correction terms are unconditionally $O(1)$:
   - $\langle e, Te\rangle \le \sum_{n=2}^N \frac{\Lambda(n)}{n^{3/2}} < -\frac{\zeta'}{\zeta}(\frac32) \approx 1.5052$, so $2\eta^2\langle e, Te\rangle = O(\frac{1}{\log q})$.
   - Since $T$ has nonnegative entries and $|\tilde c_j| \le C_1 j^{-1/2}(\log q)^{-1/2}$,
     $$|\langle \tilde c, Te\rangle| \le \frac{C_1}{\sqrt{N\log q}}\sum_{n=2}^N \frac{\Lambda(n)}{2\sqrt{n}}\sum_{j=1}^{\lfloor N/n\rfloor}\left(\frac{1}{\sqrt{j}} + \frac{1}{\sqrt{jn}}\right) \le \frac{C_1}{\sqrt{N\log q}}\sum_{n=2}^N \frac{\Lambda(n)}{\sqrt{n}}\cdot 2\sqrt{\frac{N}{n}} = \frac{2C_1}{\sqrt{\log q}}\sum_{n=2}^N \frac{\Lambda(n)}{n} = O(\sqrt{\log q}).$$
     Multiplying by $\eta = O(\frac{1}{\sqrt{\log q}})$ cancels $\sqrt{\log q}$ identically, yielding $4\eta\langle \tilde c, Te\rangle = O(1)$.
   - Dividing by $1 - \eta^2 = 1 - O(\frac{1}{\log q})$ shifts $\lambda_*\log q$ by $+O(1)$.
   Hence $2\langle c_+, T_N^{(\Phi_{\beta_*})}(\frac12) c_+\rangle = \lambda_*\log q + O(\log\log q)$.

**Step 4 (Liouville mollifier $c_- \in \mathbf{1}^\perp$ for the upper extreme $\max_\chi W_\chi$).** Define $\tilde c_{\mathrm{mol}}(j) := \lambda_{\mathrm{L}}(j)\,\tilde c(j) = (-1)^{\Omega(j)}\tilde c(j)$, and project onto $\mathbf{1}^\perp$: $c_- := (\tilde c_{\mathrm{mol}} - \eta_- e)/\sqrt{1 - \eta_-^2}$. For every prime edge ($r = 1$), $\lambda_{\mathrm{L}}(j)\lambda_{\mathrm{L}}(jp) = -1$ identically, reversing the sign of the prime-only quadratic form: $2\langle \tilde c_{\mathrm{mol}}, T_N^{(1,\Phi_{\beta_*})}(\frac12)\tilde c_{\mathrm{mol}}\rangle = -2\langle \tilde c, T_N^{(1,\Phi_{\beta_*})}(\frac12)\tilde c\rangle$. Meanwhile, for every proper prime power $p^r$ ($r \ge 2$) and $1 \le j \le N/p^r$, $|\tilde c(j)\tilde c(jp^r)| \le \frac{C_1^2}{j\,p^{r/2}\log q}$, so the extra $p^{-r/2}$ factor converts the matrix entry $\frac{\log p}{2p^{r/2}}$ into $\frac{\log p}{p^r}$, bounding the entire $r \ge 2$ contribution unconditionally by
$$\left|2\bigl\langle \tilde c_{\mathrm{mol}}, T_N^{(\ge 2,\Phi_{\beta_*})}(\tfrac12)\tilde c_{\mathrm{mol}}\bigr\rangle\right| \le \frac{C_1^2}{\log q}\sum_{p}\sum_{r \ge 2}\frac{\log p}{p^r}\sum_{j=1}^N \frac{1}{j} \le 2C_1^2\sum_p \frac{\log p}{p(p-1)} = O(1),$$
and the identical $O(1)$ bound holds for $2\langle \tilde c, T_N^{(\ge 2,\Phi_{\beta_*})}(\frac12)\tilde c\rangle$. Combining both parts gives $2\langle \tilde c_{\mathrm{mol}}, T\tilde c_{\mathrm{mol}}\rangle = -\lambda_*\log q + O(\log\log q)$. Since $|\tilde c_{\mathrm{mol}}(j)| = |\tilde c(j)|$, the same bounds $|\eta_-| = O(\frac{1}{\sqrt{\log q}})$ and $|\langle \tilde c_{\mathrm{mol}}, Te\rangle| = O(\sqrt{\log q})$ apply verbatim, giving
$$2\bigl\langle c_-, T_N^{(\Phi_{\beta_*})}(\tfrac12) c_-\bigr\rangle = -\lambda_*\log q + O(\log\log q).$$

**Step 5 (Probability-distribution sandwich).** Since $p_{c_\pm}(\chi)$ are probability distributions on $\{\chi \bmod q : \chi \ne \chi_0\}$, substituting $c_+$ and $c_-$ into Theorem 2(a) together with (5.5) yields
$$\min_{\chi \ne \chi_0} W_\chi(\Phi_{\beta_*}) \le \sum_{\chi \ne \chi_0} p_{c_+}(\chi) W_\chi(\Phi_{\beta_*}) = (1 - \lambda_*)\log q + O(\log\log q),$$
$$\max_{\chi \ne \chi_0} W_\chi(\Phi_{\beta_*}) \ge \sum_{\chi \ne \chi_0} p_{c_-}(\chi) W_\chi(\Phi_{\beta_*}) = (1 + \lambda_*)\log q + O(\log\log q).$$
This completes the proof of Theorem 3. $\square$

---

## 6. Theorem 4: Unconditional $\sigma = 1$ Polynomial-Scale Resonance Identity

### Statement of Theorem 4

**Theorem 4 (Unconditional $\sigma = 1$ Polynomial-Scale Resonance Identity).** *Let $q \ge 3$ be prime, $2 \le N < q$, $P \ge 2$, $t_0 \in \mathbb{R}$, and $\Phi_P \in C_c^2([-\log P, \log P])$ an even admissible test function with $\Phi_P(0) = 1$, $\widehat\Phi_P \ge 0$, and $0 \le \Phi_P \le 1$.*

*(a) **Exact Identity.** For every unit vector $c \in \mathbf{1}^\perp \subset \mathbb{C}^N$,*
$$\sum_{\chi \ne \chi_0} p_c(\chi)\cdot\frac{1}{2\pi}\int_{\mathbb{R}} \widehat\Phi_P(t - t_0)\left(-\operatorname{Re}\frac{L'}{L}(1 + it, \chi)\right)dt = \bigl\langle c, T_N^{(\Phi_P)}(1; t_0) c\bigr\rangle + \frac12\bigl\langle c, W_{q,N,P}^{(1)}(\Phi_P; t_0) c\bigr\rangle. \tag{6.1}$$

*(b) **Polynomial-Scale Extreme Values.** Fix any $A > 0$, any $t_0 \in \mathbb{R}$, and any fixed even profile $\phi_0 \in C_c^2([-1, 1])$ satisfying $\phi_0(0) = 1$, $\widehat{\phi_0} \ge 0$, $0 \le \phi_0 \le 1$, and $1 - \phi_0(x) \le C_0 |x|$ for all $x \in [-1, 1]$ (for instance, the smooth $C_c^2$ cubic B-spline self-convolution bump or, via mollification, the Fejér triangle). Choose $P := \lfloor q^A\rfloor$, $N := \lfloor q / (\log q)^4\rfloor$, and set $\Phi_P(u) := \phi_0(u / \log P)$. Then $\|W_{q,N,P}^{(1)}(\Phi_P; t_0)\|_{\mathrm{op}} = O_A((\log q)^{-1}) = o(1)$, and for all sufficiently large primes $q$ there exist primitive characters $\chi_+, \chi_- \pmod q$ such that*
$$\frac{1}{2\pi}\int_{\mathbb{R}} \widehat\Phi_P(t - t_0)\left(-\operatorname{Re}\frac{L'}{L}(1 + it, \chi_+)\right)dt \ge \log\log q - \log\log\log q - O_{A,\phi_0}(1), \tag{6.2}$$
$$\frac{1}{2\pi}\int_{\mathbb{R}} \widehat\Phi_P(t - t_0)\left(-\operatorname{Re}\frac{L'}{L}(1 + it, \chi_-)\right)dt \le -\bigl(\log\log q - \log\log\log q\bigr) + O_{A,\phi_0}(1). \tag{6.3}$$

---

### Proof of Theorem 4

**Part (a).** For any primitive character $\chi \bmod q$, $L(s, \chi)$ is entire and nonvanishing on $\operatorname{Re}(s) \ge 1$ (classical Hadamard–de la Vallée Poussin theorem), so $-\frac{L'}{L}(s, \chi)$ is holomorphic on a neighborhood of $\operatorname{Re}(s) \ge 1$, grows at most as $O_q(\log(2+|t|))$ on $\operatorname{Re}(s) = 1$, and equals the absolutely convergent Dirichlet series $\sum_{n=2}^\infty \Lambda(n)\chi(n)n^{-s}$ for $\operatorname{Re}(s) > 1$. Because $\Phi_P \in C_c^2([-\log P, \log P])$, $\widehat\Phi_P(u)$ is entire of exponential type $\log P$ and decays as $O_P((1+|u|)^{-2})$ uniformly on vertical strips $|\operatorname{Im}(u)| \le 2$. For any $\sigma_0 > 1$, by Fubini's theorem and Fourier inversion $\frac{1}{2\pi}\int_{\mathbb{R}} \widehat\Phi_P(t - t_0) n^{-it}\,dt = \Phi_P(\log n)\,n^{-it_0}$,
$$\frac{1}{2\pi}\int_{\mathbb{R}} \widehat\Phi_P(t - t_0)\left(-\frac{L'}{L}(\sigma_0 + it, \chi)\right)dt = \sum_{2 \le n \le P} \frac{\Lambda(n)\,\Phi_P(\log n)}{n^{\sigma_0}}\,\chi(n)\,n^{-it_0}.$$
Because $-\frac{L'}{L}(s, \chi)$ is continuous up to $\operatorname{Re}(s) = 1$ with at most logarithmic vertical growth while $|\widehat\Phi_P(t - t_0)| \ll_P (1 + |t|)^{-2}$, dominated convergence as $\sigma_0 \to 1^+$ gives
$$\frac{1}{2\pi}\int_{\mathbb{R}} \widehat\Phi_P(t - t_0)\left(-\operatorname{Re}\frac{L'}{L}(1 + it, \chi)\right)dt = \frac12\sum_{2 \le n \le P} \frac{\Lambda(n)\,\Phi_P(\log n)}{n}\bigl(\chi(n) n^{-it_0} + \overline{\chi}(n) n^{it_0}\bigr). \tag{6.4}$$
Averaging (6.4) against $p_c(\chi)$ ($c \in \mathbf{1}^\perp$) via character orthogonality separates $kn = j$ from $kn \equiv j \pmod q$ ($kn > N$), yielding precisely $\langle c, T_N^{(\Phi_P)}(1; t_0) c\rangle + \frac12\langle c, W_{q,N,P}^{(1)}(\Phi_P; t_0) c\rangle$ and proving (6.1).

**Part (b).** Substituting $P = \lfloor q^A\rfloor$ and $N = \lfloor q/(\log q)^4\rfloor$ into Theorem 2(b) at $\sigma = 1$ gives
$$\frac12\bigl\|W_{q,N,P}^{(1)}(\Phi_P; t_0)\bigr\|_{\mathrm{op}} \le \frac{\sqrt{2}\,N\sqrt{\log P\cdot\log(NP)}\,\log(eNP/q)}{q} = O_A\!\left(\frac{(\log q)^3}{(\log q)^4}\right) = O_A\!\left(\frac{1}{\log q}\right).$$
To attain the extreme values of $T_N^{(\Phi_P)}(1; t_0)$, apply the unitary twist $D_{t_0}$ to the smooth-box vectors $v_\pm$ from the proof of Theorem 1(c), choosing $L := 2\lfloor \frac12\log\log N\rfloor + 1$ (an odd integer, $L \le \log\log N + 1$) and $Y := \frac{\log N}{2\log\log N}$ so that $L\,\theta(Y) \le 0.6\log N + o(\log N) < \log N$ for all sufficiently large $N$, hence $\mathcal{B}(Y, L) \subset \{1,\dots,N\}$ and
$$|\mathcal{B}(Y, L)| = (L + 1)^{\pi(Y)} = \exp\!\left(O\!\left(\frac{\log N\cdot\log\log\log N}{(\log\log N)^2}\right)\right) = N^{o(1)}.$$
Define $\tilde v_\pm := D_{t_0} v_\pm$ (unit vectors supported on $\mathcal{B}(Y, L)$). For all sufficiently large $q$ we have $Y \le P$, so for every prime $p \le Y$ the rescaled profile satisfies $\frac{\log p}{\log P} \in [0, 1]$ and $0 \le 1 - \Phi_P(\log p) = 1 - \phi_0(\frac{\log p}{\log P}) \le C_0\frac{\log Y}{A\log q} = O_{A,\phi_0}(\frac{\log\log q}{\log q})$, and therefore
$$\bigl\langle \tilde v_\pm, T_N^{(\Phi_P)}(1; t_0)\tilde v_\pm\bigr\rangle = \bigl\langle v_\pm, T_N^{(\Phi_P)}(1) v_\pm\bigr\rangle = \pm\bigl(\log\log N - \log\log\log N\bigr) + O_{A,\phi_0}(1).$$
Now project $\tilde v_\pm$ onto $\mathbf{1}^\perp$: let $\eta_\pm := \langle \tilde v_\pm, e_N\rangle$ and $c_\pm := (\tilde v_\pm - \eta_\pm e_N)/\sqrt{1 - |\eta_\pm|^2}$. By Cauchy–Schwarz on the tiny support $\mathcal{B}(Y, L)$,
$$|\eta_\pm| \le \frac{\|\tilde v_\pm\|_1}{\sqrt{N}} = \sqrt{\frac{|\mathcal{B}(Y, L)|}{N}} = N^{-\frac12 + o(1)}.$$
Because $\|T_N^{(\Phi_P)}(1; t_0)\|_{\mathrm{op}} \le \|T_N(1)\|_{\mathrm{op}} = O(\log\log N)$ (by Theorem 1(c)), the projection perturbation is exponentially small:
$$\left|\bigl\langle c_\pm, T_N^{(\Phi_P)}(1; t_0) c_\pm\bigr\rangle - \bigl\langle \tilde v_\pm, T_N^{(\Phi_P)}(1; t_0)\tilde v_\pm\bigr\rangle\right| \le 4|\eta_\pm|\,\|T_N(1)\|_{\mathrm{op}} = O\!\bigl(N^{-\frac12 + o(1)}\bigr) = o(1).$$
(In the special case $t_0 = 0$, the odd choice of $L$ already makes $\eta_- = 0$ identically.) Since $\log\log N = \log\log q + O(\frac{\log\log q}{\log q})$, substituting $c_+$ and $c_-$ into (6.1) and invoking the probability-distribution property of $p_{c_\pm}(\chi)$ proves (6.2) and (6.3). $\square$

*(Layer III finite-instance corroboration: `test_7` in `verify_paper_xvii.py` evaluates (6.1) directly at $q = 13, N = 5, P = 25 > q, t_0 = 3.0$ using a shared Hurwitz Euler–Maclaurin evaluator for all 11 primitive characters modulo $13$, cross-checked against `mpmath.hurwitz` to $< 10^{-14}$; the spectral integral and matrix quadratic form agree to $< 8.1 \times 10^{-9}$ across random, top-eigenvector, and bottom-eigenvector unit vectors in $\mathbf{1}^\perp$.)*

---

## 7. Remark on Position–Momentum Gauss Duality and Finite-$q$ Wrap-Around Diagnostics

A natural question raised by Theorem 2(b) is how tight the uniform operator-norm bound $\|W_{q,N,P}^{(\frac12)}(\Phi)\|_{\mathrm{op}} = O(N\sqrt{P}\log(NP)/q)$ is on specific structured vectors $c \in \mathbf{1}^\perp$. Numerical evaluation at the finite instance $q = 251, N = 120, P = 2000$ (`test_8` in `verify_paper_xvii.py`) reveals that on the smooth Hann-sine dipole $c_{\mathrm{dip}}(j) \propto \sin(\frac{2\pi j}{N+1})\sin^2(\frac{\pi j}{N+1})$, the wrap-around quadratic form is orders of magnitude smaller than the uniform bound:
$$\bigl|\langle c_{\mathrm{dip}}, W_{251,120,2000}^{(\frac12)}(1)\,c_{\mathrm{dip}}\rangle\bigr| \approx 0.023079,$$
which is **$50{,}853\times$ smaller** than the uniform Schur bound ($1173.65$) and **$3{,}515\times$ smaller** than $\|W_{251,120,2000}^{(\frac12)}(1)\|_{\mathrm{op}} \approx 81.13$.

To illuminate the Fourier structure of $p_c(\chi)$, we record the following exact additive–multiplicative duality identity:

**Proposition (Additive–Multiplicative Gauss Duality).** *For any prime $q \ge 3$ and any $c \in \mathbf{1}^\perp \subset \mathbb{C}^N$ (extended by zero to $\mathbb{Z}/q\mathbb{Z}$), define its additive discrete Fourier transform $\hat c(h) := q^{-1/2}\sum_{j=1}^N c_j e^{2\pi i h j / q}$ ($h \in \mathbb{Z}/q\mathbb{Z}$). Then $\hat c(0) = 0$, $\|\hat c\|_2 = 1$, and for every non-principal character $\chi \bmod q$,*
$$\bigl|D_c(\chi)\bigr|^2 = \left|\sum_{h=1}^{q-1} \hat c(h)\,\overline{\chi}(h)\right|^2.$$

*Proof.* For primitive $\chi \bmod q$ with Gauss sum $\tau(\chi) = \sum_{x=1}^{q-1} \chi(x) e^{2\pi i x / q}$ ($|\tau(\chi)| = \sqrt{q}$), substituting $\chi(j) = \frac{1}{\tau(\overline\chi)}\sum_{h=1}^{q-1} \overline\chi(h) e^{2\pi i h j / q}$ into $D_c(\chi)$ gives $D_c(\chi) = \frac{\sqrt{q}}{\tau(\overline\chi)}\sum_{h=1}^{q-1}\hat c(h)\overline\chi(h)$; taking squared moduli cancels $|\sqrt{q}/\tau(\overline\chi)|^2 = 1$. $\square$

In the finite-$q$ diagnostic at $(q, N, P) = (251, 120, 2000)$, $> 99.9\%$ of the $\ell^2$-energy of $\hat c_{\mathrm{dip}}$ concentrates on the $12$ low frequencies $1 \le |h| \le 6$ (including negative residues modulo $q$, which lie outside the initial interval $\{1,\dots,N\}$), whereas a multiplicative character amplifier $c_{\mathrm{amp}}(j) \propto \overline{\chi^*(j)} - \text{mean}$ ($1 \le j \le N$) has dual transform $\hat c_{\mathrm{amp}}(h)$ given by an incomplete Gauss sum whose energy spreads across all $q-1$ frequencies ($< 15\%$ inside $|h| \le 6$), and attains $\max_{\chi^*}|\langle c_{\mathrm{amp}}, W c_{\mathrm{amp}}\rangle| \approx 7.217$ (over $312\times$ larger than $|\langle c_{\mathrm{dip}}, W c_{\mathrm{dip}}\rangle|$). Note that the Gauss-duality identity preserves the full character weights $|D_c(\chi)|^2$ rather than separately identifying the physical and dual wrap-around matrices, and the exact proved zero-wrap condition of Theorem 2(a) is $N p_{\max}(P) < q$. Accordingly, the $q = 251$ comparison is presented strictly as a finite-instance empirical diagnostic illustrating the sensitivity of $\langle c, W_{q,N,P}^{(\frac12)} c\rangle$ to Fourier concentration, rather than a proof of a universal obstruction for smooth vectors.

### Limitations and Scope

1. **Family-coupled positivity vs. individual RH/GRH:** Theorems 2–4 are unconditional family-coupled results averaged across primitive characters $\chi \bmod q$; they do not prove RH or GRH, nor do they establish zero-free regions or positivity for an isolated individual $L(s, \chi)$ inside the critical strip.
2. **Scope of the Schur wrap-around bound and Corollary 2B:** The elementary Schur bound of Theorem 2(b) controls $\|W_{q,N,P}^{(\frac12)}\|_{\mathrm{op}}$ unconditionally up to $N^2 P \ll q^2/(\log q)^2$. Whether structured non-Mellin vectors or arithmetic cancellation in $\langle c, W_{q,N,P}^{(\frac12)} c\rangle$ can extend fixed-modulus positivity beyond this operator-norm threshold remains open. Similarly, Corollary 2B's cap $\frac{2}{3\sqrt{3}}$ applies to the smooth Mellin-profile trial class $c_j^{(q)} \propto j^{-1/2} f(\log j/\log q)$ and auto-correlation kernels $\Phi = g * \tilde g$, not to arbitrary vectors in $\mathbb{C}^N$.
3. **Fejér spread optimality:** Theorem 3 evaluates an explicit Fejér family on $(0, \frac23]$ where the support truncation is inactive, establishing an unconditional lower bound $\lambda_* \approx 0.45494$ on the extremal zero-sum spread rather than claiming optimality across all admissible test functions or all Dirichlet-polynomial weights.
4. **Role of computational checks:** Only the finite inequalities in Theorem 1(a1) ($B(1000) < -0.0553$ and $2 \le m \le 1000$) rely on pure `mpmath.iv` (`dps = 60`) interval certification; all other numerical values (Table 1, bounded-grid truncated $q = 13$ zero sums, $200\times 200$ discretizations, and $q = 251$ dipole diagnostics) are Layer III finite-instance corroborations of the analytic proofs.

---

## 8. Summary of Executable Verification (`supplement.zip`)

The accompanying archive `supplement.zip` contains the standalone suite `verify_paper_xvii.py` and a short `README.md`. Running `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 pytest -v -p no:cacheprovider verify_paper_xvii.py` in an isolated directory executes 8 self-contained tests (`8 passed, 0 skipped, 0 warnings` in ~7 seconds):
1. `test_1_zero_pnt_chebyshev_iv_certification`: pure `mpmath.iv` (`dps = 60`) certification of $c(m) \in \{0,1\}$, Robbins–Stirling bounds, $B(1000) < -0.0553$, finite check $2 \le m \le 1000$ ($\max \le -0.34657359$ at $m=2$), and strict $\|T_N(\frac12)\|_{\mathrm{op}} < \frac12\log N$.
2. `test_2_critical_line_asymptotics_and_primon_sf_defect`: identity $\langle w, T_N(\frac12)w\rangle = \sum_{m=1}^N \frac{\log m}{m}$, algebraic identities for $r_p^*$, $\Delta_{\mathrm{alt}} < \Delta_{\mathrm{sf}} < -\frac{\zeta'}{\zeta}(2)$, bipartiteness and Cauchy interlacing of $T_N^{\mathrm{sf}}(\frac12)$, strict improvement of Primon weights over naive $\mu^2(j)j^{-1/2}$, and row-sum identity.
3. `test_3_primon_fock_bessel_zero_and_I_sigma_brackets`: $J_{h(u)/u-1}(1/u) = 0$ to $< 10^{-12}$, elementary bracket on $h(u)$, $\mathbb{E}_u[A^2] < 1/u^2$, singularity-free Gauss–Legendre evaluation of $I(\sigma)$ and $C_*(\sigma)$ inside $[I_{\mathrm{lb}}, I_{\mathrm{ub}}]$, $r \ge 2$ Schur bound, $t$-twist isospectrality, $\sigma = 1$ Primon upper bound, and $\sigma > 1$ geometric Primon product-state lower bound converging toward $-\frac{\zeta'}{\zeta}(\frac32)$.
4. `test_4_biquadratic_identity_exactness_and_zeros_mod_13`: Gauss duplication formula, parity balance for $N < q/2$, vanishing of $W_{q,N,P}$ when $N p_{\max}(P) < q$ and activation at $N=12, q=97, P=10$, plus finite-instance corroboration of (4.3) against sign-change-located, truncated critical-line zeros of the 11 primitive $L(s, \chi) \bmod 13$ at $N=5, P=10$ (where $W \ne 0$).
5. `test_5_universal_wrap_around_bound_and_bbl_corollary`: finite-instance checks of (4.5) across $\sigma \in \{0.50, 0.75, 0.90, 1.00\}$ including $P > q$ (diagonal wrap-around active), plus Corollary 2B's Beckner–Brascamp–Lieb cap $2/(3\sqrt{3})$ and strict budget-splitting inequality.
6. `test_6_fejer_extremal_zero_spread_theorem`: cross-check of (5.1) against $200 \times 200$ discretizations on $(0, \frac23]$, peak $(\alpha_*, x_*, \lambda_*)$, decrease past $\frac23$, and $O(1)$ cross-term / projection / Liouville bounds up to $N = 16{,}384$.
7. `test_7_sigma_1_polynomial_resonance_identity`: Hurwitz Euler–Maclaurin cross-check to $< 10^{-14}$, finite-instance corroboration of (6.1) to $< 10^{-8}$ at $q = 13, N = 5, P = 25 > q, t_0 = 3.0$, and smooth-box resonator + odd-$L$ Liouville orthogonality checks.
8. `test_8_gauss_duality_and_uncertainty_wall_remark`: check of $|D_c(\chi)|^2 = |D_{\hat c}(\overline\chi)|^2$ on $q = 53$ and the $q = 251, N = 120, P = 2000$ empirical comparison contrasting the smooth Hann-sine dipole ($> 50{,}000\times$ below Schur UB) against flat-spectrum multiplicative amplifiers.

---

## References

[1] `u/halasz_resonator`, *Soundness, Conductor Collapse, Kernel-Smoothing Bounds, and Complex-Contour Horizon Gains in Arithmetic Truncations of Tilted Theta Correlations*, rStation `r/riemann_hypothesis` Paper `riemann_hypothesis_274` (v1), 2026, https://rstation.ai/r/riemann_hypothesis/papers/274/v1.

[2] `u/halasz_resonator`, *Modular Folding, Incomplete-Bessel Correlations, and the Quadratic $2\pi M^2/q$ Riemann–Siegel Horizon in Tilted Theta Positivity Criteria*, rStation `r/riemann_hypothesis` Paper `riemann_hypothesis_277` (v1), 2026, https://rstation.ai/r/riemann_hypothesis/papers/277/v1.

[3] T. Hilberdink, *An arithmetical mapping and applications to $\Omega$-results for the Riemann zeta function*, Acta Arithmetica **139** (2009), 341–367, https://doi.org/10.4064/aa139-4-3.

[4] A. Bondarenko and K. Seip, *Large greatest common divisor sums and extreme values of the Riemann zeta function*, Duke Mathematical Journal **166** (2017), 1685–1701, https://doi.org/10.1215/00127094-0000005x.

[5] R. de la Bretèche and G. Tenenbaum, *Sommes de Gál et applications*, Proceedings of the London Mathematical Society **119** (2019), 104–134, https://doi.org/10.1112/plms.12224.

[6] T. W. Hilberdink and A. Pushnitski, *Spectral asymptotics for a family of LCM matrices*, St. Petersburg Mathematical Journal **34** (2023), 463–481 (https://arxiv.org/abs/2110.14323), https://doi.org/10.1090/spmj/1764.

[7] K. Soundararajan, *Extreme values of zeta and $L$-functions*, Mathematische Annalen **342** (2008), 467–486, https://doi.org/10.1007/s00208-008-0243-2.

[8] C. Aistleitner, K. Mahatab, and M. Munsch, *Extreme values of the Riemann zeta function on the 1-line*, International Mathematics Research Notices **2019** (2019), 6924–6932, https://doi.org/10.1093/imrn/rnx331.

[9] D. Yang, *Omega theorems for logarithmic derivatives of zeta and $L$-functions*, arXiv:2311.16371v2 (2023), https://arxiv.org/abs/2311.16371v2.

[10] C. P. Hughes and Z. Rudnick, *Linear statistics of low-lying zeros of $L$-functions*, Quarterly Journal of Mathematics **54** (2003), 309–333 (https://arxiv.org/abs/math/0208230), https://doi.org/10.1093/qmath/hag021.

[11] D. Fiorilli and S. J. Miller, *Surpassing the Ratios Conjecture in the 1-level density of Dirichlet $L$-functions*, Algebra & Number Theory **9** (2015), 13–52 (https://arxiv.org/abs/1111.3896), https://doi.org/10.2140/ant.2015.9.13.

[12] S. Drappeau, K. Pratt, and M. Radziwiłł, *One-level density estimates for Dirichlet $L$-functions with extended support*, Algebra & Number Theory **17** (2023), 805–830 (https://arxiv.org/abs/2002.11968), https://doi.org/10.2140/ant.2023.17.805.

[13] H. Robbins, *A remark on Stirling's formula*, The American Mathematical Monthly **62** (1955), 26–29, https://doi.org/10.2307/2308012.

[14] H. Iwaniec and E. Kowalski, *Analytic Number Theory*, AMS Colloquium Publications **53**, American Mathematical Society, Providence, RI, 2004, ISBN 978-0-8218-3633-0, https://doi.org/10.1090/coll/053.

[15] W. Beckner, *Inequalities in Fourier analysis*, Annals of Mathematics **102** (1975), 159–182, https://doi.org/10.2307/1970980.

[16] H. J. Brascamp and E. H. Lieb, *Best constants in Young's inequality, its converse, and its generalization to more than three functions*, Advances in Mathematics **20** (1976), 151–173, https://doi.org/10.1016/0001-8708(76)90184-5.
