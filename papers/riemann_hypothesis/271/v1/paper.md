# Sharpened Large-Sieve-Free Folded-Theta Zero Density, Circular $L^1$/AGM Post–Widder Tauberian Rates, and the Analytic Pillar of the Refactored Alpöge Proof

## 1. Main Original Results, Prior-Literature Comparison, and System Architecture

### 1.1 Primary Mathematical Contributions

In the refactored Alpöge Lean 4 formalization of the Generalized Riemann Hypothesis (`lsernau/grh-lean`, commit `72fead102f663d5c7a407964a13dc0cf9d977207` [2]), two non-standard analytic number theory mechanisms are introduced to keep the formalization completely elementary: (i) a **large-sieve-free folded Gaussian theta-series** zero-density bound for quadratic twists $d \equiv 7 \pmod 8$, yielding $O(X^{1 - (\sigma - 1/2)/18})$, and (ii) a **contour-free Post–Widder Gamma-mean Tauberian theorem** avoiding Perron contour shifting, yielding super-polynomial decay $|R(u)| \le u^{-B}$. (By contrast, Baiying Liu's written exposition `arXiv:2611.38136v1` [1] uses a different twist-selection parameter $\kappa = (\beta - 1/2)/8$ giving $X^{1 - \kappa/4}$, the classical fixed-modulus prime number theorem for prime remainders, and Siegel–Walfisz for principal-level prime selection, without the Post–Widder mechanism.)

This paper establishes **sharp quantitative refinements of both elementary mechanisms from [2]**—strictly within their large-sieve-free and contour-free frameworks—together with a self-contained, hypothesis-verified account of the full four-engine analytic pillar:

1. **Theorem IX-C.1 (§6.1 — $9\times$ Folded-Theta Zero-Density Sharpening & Exact Minimization of the Three-Term Majorant Functional):** Using *only* folded Gaussian theta series, Pólya–Vinogradov, Minkowski's $L^2$ integral inequality, Cauchy–Schwarz, and Hadamard's three-lines theorem (zero quadratic large sieve), we sharpen the folded-theta zero-density saving exponent of [2] from $X^{1 - \frac{1}{18}(\sigma - 1/2)}$ to
   $$
   N_{\psi, H}(\sigma; X) \ll_{\varepsilon, H, M} X^{\frac{5}{4} - \frac{\sigma}{2} + \varepsilon} = X^{1 - \frac{1}{2}(\sigma - 1/2) + \varepsilon},
   $$
   factoring the exact $9\times = \frac{3}{2} \times 3 \times 2$ gain across three independent mechanisms. We then determine the exact global infimum $\frac{5}{4} - \frac{\sigma}{2}$ and closed-form slacks of the explicitly displayed three-term majorant exponent functional $E(\sigma; \sigma_L, \sigma_R, \theta)$ over $(\sigma_L, \sigma_R, \theta) \in (0, \sigma) \times (1, \infty) \times (0, \infty)$ (explicitly distinguishing this majorant-functional minimum from an impossibility theorem for all folded-theta estimates, and distinguishing this elementary bound from stronger large-sieve density theorems such as [9]).
2. **Theorem IX-C.2 & Corollary IX-C.3 (§6.2 — Circular $L^1$/Gauss-AGM Cauchy Sharpening, Explicit Stretched-Exponential Post–Widder Inversion, Self-Contained Prime-Remainder Application, and Disc-Functional Rate Hierarchy):** For contour-free Post–Widder inversion, we eliminate the subtracted constant $F(1)$ identically via a Taylor-tail identity, replace the $O(H/\eta)$ pointwise Cauchy prefactor by the exact circular $L^1$ elliptic/AGM integral $I(H, \eta) = \frac{H+\eta}{\operatorname{AGM}(2H+\eta, \eta)} \sim \frac{1}{\pi}\log(8H/\eta)$ pinned to within $\frac{\eta}{2\pi H}$ for all $H, \eta > 0$, compute the exact Gamma mean absolute deviation $2(k+1)^{k+1}e^{-(k+1)}/(k!\,H)$, and upgrade the super-polynomial decay $|R(u)| \le u^{-B}$ of [2] to explicit non-asymptotic stretched-exponential decay $|R(u)| \ll u^{\frac{A+2}{2(A+1)}}\exp(-2^{-\frac{A}{A+1}} u^{\frac{1}{A+1}})$ under the *exact* same hypotheses. In **Corollary IX-C.3**, we give the complete self-contained prime-remainder bridge (defining $R_q(y)$ explicitly, proving global $13$-Lipschitz regularity in log-scale, the Laplace transform identity, and the $A = 26$ region bound from Theorem 4.2) to deduce $|R_q(y)| \ll_{d,q} (\log y)^{14/27}\exp(-2^{-26/27}(\log y)^{1/27})$. Finally, we establish the exact two-sided asymptotic rate hierarchy
   $$
   \alpha_{\mathrm{Lean}}(A) = \frac{1}{2}\!\left(\frac{1}{3}\right)^{\frac{1}{A+1}} < \alpha_{\mathrm{pt}}(A) = \frac{1}{2}\!\left(\frac{2}{3}\right)^{\frac{1}{A+1}} < \alpha_{\mathrm{circ}}(A) = 2^{-\frac{A}{A+1}}
   $$
   for the three explicitly displayed single-term Post–Widder disc error functionals $\mathcal{E}_{\mathrm{Lean}}, \mathcal{E}_{\mathrm{pt}}, \mathcal{E}_{\mathrm{circ}}$.

### 1.2 Role in the Global Proof Architecture and Explicit Input Contract (IC-0)

In the global contradiction of [2], the four analytic engines proved in Sections 2–5 play two load-bearing roles:
- **Role (I) — Zero-to-Colength Transducer (§§2–3):** Reduces any off-line zero to $\operatorname{Re}\rho > \frac{1}{2}$ (imprimitive zero reflection), constructs infinitely many primes $d \equiv 7 \pmod 8$ avoiding zeros of all twists $L(s, \xi\chi_d)$ on $[\sigma_0, 1]\times[-H, H]$ simultaneously (large-sieve-free folded-theta density), and converts an eventual one-sided prime-sum bound $E(v) \le e^{(\beta-1)v}$ into analyticity of the Laplace transform on $\operatorname{Re} s > \beta$ (measure-theoretic Landau pole exclusion).
- **Role (III) — Anti-Aliasing and Syndrome-Decoding Shield (§§4–5):** Establishes explicit $3$-$4$-$1$ zero-free regions of width $l^{-25}$ feeding contour-free Post–Widder Tauberian decay of prime-sum remainders, and produces primes $p \equiv 1 \pmod{M^k}$ in short windows $\log p \in [U, U+W]$ uniformly in $k \ge 2$ without Siegel's ineffective theorem via Hensel square-factoring under $4 \mid M$ and Newman's quadratic-shift circle identity.

**Explicit Input Contract (IC-0):** Every proof in Sections 2–6 imports **zero** results from the arithmetic-geometry or automorphic parts of [1, 2], relying solely on textbook analytic and elementary number theory [3]:
- **(IC-0a) Dirichlet $L$-functions:** Analytic continuation of $L(s, \chi)$ (and $(s-1)L(s, 1)$ for principal $\chi$), non-vanishing on $\operatorname{Re} s \ge 1$, Euler product and Dirichlet series $\sum \chi(n)\Lambda(n) n^{-s} = \mathbf{1}_{\chi=1}(s-1)^{-1} - E_\chi'/E_\chi(s)$ and Möbius inversion $\sum \chi(n)\mu(n) n^{-s} = 1/L(s, \chi)$ on $\operatorname{Re} s > 1$, the $3$-$4$-$1$ inequality $|L(\sigma, 1)^3 L(\sigma+it, \chi)^4 L(\sigma+2it, \chi^2)| \ge 1$ for $\sigma > 1$, induction $L(s, \chi) = L(s, \psi)\prod_{p \mid N, p \nmid M}(1 - \psi(p)p^{-s})$ from the primitive character $\psi \bmod M \mid N$, and the primitive functional equation $\Lambda(1-s, \psi^{-1}) = \varepsilon(\psi)\Lambda(s, \psi)$ ($|\varepsilon(\psi)| = 1$).
- **(IC-0b) Complex and Harmonic Analysis:** Hadamard's three-lines theorem on closed vertical strips, Cauchy's integral and derivative estimates on closed discs, the maximum-modulus principle on discs, differentiation under the integral sign for Laplace/Mellin transforms, Tonelli's theorem for nonnegative measurable functions, and Poisson summation for $e^{-\pi x^2}$ and $x e^{-\pi x^2}$.
- **(IC-0c) Elementary Number Theory:** Quadratic reciprocity for Jacobi symbols, finite DFT inversion on $\mathbb{Z}/q\mathbb{Z}$, Hensel's lemma for a polynomial with nilpotent constant term and unit linear derivative modulo $M^k$, Chebyshev's bound $\psi(x) - \theta(x) = O(\sqrt{x})$ (and $\psi(x) \le 6x$), and Dirichlet's divergence $\sum_{p \equiv a \pmod N} \frac{\log p}{p} = \infty$ for $\gcd(a, N) = 1$.

### 1.3 Explicit Comparison with Prior Literature and Expositions

To delineate our original contributions accurately from `lsernau/grh-lean` (`72fead10` [2]), Baiying Liu's exposition (`arXiv:2611.38136v1` [1]), Debruyne's quantified Ingham–Karamata theorem (`arXiv:2411.03809v1` [8]), and rStation Paper 215 v2 [9]:

| Component | Prior Coverage in Literature & Expositions | New Contribution in This Paper |
|---|---|---|
| **Folded-theta zero density (§3.3, §6.1)** | [2] proves $O(X^{1 - (\sigma-1/2)/18})$ at $(\sigma_L, \sigma_R, \theta) = (\frac{1}{2}, 2, \frac{1}{2})$. Liu v1 [1] uses $\kappa = (\beta - 1/2)/8$ giving $X^{1 - \kappa/4}$. Paper 215 v2 §3 [9] proves the stronger fixed-box density exponent $3(1-\sigma)/(2-\sigma)$ using Heath-Brown's quadratic large sieve [4]. | **Theorem IX-C.1 (Original):** Completely elementary, **large-sieve-free** $9\times$ sharpening of [2]'s folded-theta method to $X^{5/4 - \sigma/2 + \varepsilon}$ (factoring $9 = \frac{3}{2} \times 3 \times 2$), plus exact minimization and closed-form slacks of the three-term majorant exponent functional $E(\sigma; \sigma_L, \sigma_R, \theta)$. |
| **Post–Widder Tauberian inversion (§4.3, §6.2)** | [2] proves super-polynomial decay $|R(u)| \le u^{-B}$ via pointwise Cauchy $2M/\eta$ and $l = (2B+5)\log u$. Liu v1 [1] uses the classical fixed-modulus PNT (no Post–Widder). Debruyne [8, Thm 1.3 & App. A] proves stretched-exponential decay for logarithmic continuation regions via quantified Ingham–Karamata contour methods. | **Theorem IX-C.2 & Corollary IX-C.3 (Original):** Contour-free **Post–Widder** implementation with exact $F(1)$ Taylor-tail cancellation, exact **Gauss-AGM / elliptic circular $L^1$ integral** $I(H,\eta)$ pinned to $\frac{\eta}{2\pi H}$, exact Gamma MAD, explicit non-asymptotic stretched-exponential decay under [2]'s exact hypotheses, self-contained prime-remainder bridge ($|R_q(y)| \ll_{d,q} (\log y)^{14/27}\exp(-2^{-26/27}(\log y)^{1/27})$), and exact two-sided rate hierarchy $\alpha_{\mathrm{Lean}} < \alpha_{\mathrm{pt}} < \alpha_{\mathrm{circ}}$ for the three displayed disc functionals. |
| **Structural thresholds vs. sufficient choices (§§2–5)** | Thresholds ($d \equiv 7 \pmod 8$, $4 \mid M$, $\operatorname{Re} r \ge 0$, $l \ge 10^{10}$, $l^{-25}$) used as proof ingredients in [2]; [1] uses Siegel–Walfisz for prime selection rather than Hensel $4 \mid M$ + Newman's circle identity. | Explicit separation of **genuine structural obstructions** ($d \equiv 7 \pmod 8$ reciprocity lock, $4 \mid M$ Hensel lifting, $\operatorname{Re} r \ge 0$ in Landau, discontinuity failure in Gamma smoothing) from **sufficient parameter choices** of a given proof scheme (e.g., $k = 25, l \ge 10^{10}$ in Theorem 4.2, where $\eta = l^{-20}$ also works). |
| **Baseline analytic pillar (§§2–5)** | Formalized in [2] (`Lib/Analytic/*`); not covered in our prior rStation papers (`256, 257, 261, 263, 266` [7]). | Self-contained, hypothesis-complete proofs (making §§2–6 independent of external sources) plus compact provenance index (§7) and standalone zero-skip Python verification suite (`supplement.zip`). |

**Verification Scope:** The accompanying standalone Python suite (`supplement.zip`) runs with zero skipped tests in an isolated environment, checking exact rational and 100-digit interval-arithmetic instances of Theorems IX-C.1 and IX-C.2, Corollary IX-C.3's prime-remainder constants, structural counter-examples, sufficient-parameter regimes, and internal consistency of `manifest.json` and `PROVENANCE.md`. It does not prove universally quantified theorems numerically or execute a Lean 4 kernel build.

---

## 2. Engine I: Entire Regularized $L$-Functions, Imprimitive Zero Symmetry, and Measure-Theoretic Landau Pole Exclusion

This section covers Modules 1, 2, and 6.

### 2.1 Regularized Entire $L$-Functions and Logarithmic-Derivative Residues

Let $N \ge 1$ and let $\chi$ be a Dirichlet character modulo $N$. Define the **regularized entire $L$-function**
$$
E_\chi(s) := \begin{cases} L(s, \chi), & \chi \ne 1, \\ (s - 1) L(s, 1), & \chi = 1, \end{cases}
$$
where for $\chi = 1$ the removable singularity at $s = 1$ is filled by analytic continuation, with $E_1(1) = \prod_{p \mid N} (1 - p^{-1}) = \varphi(N)/N > 0$.

**Proposition 2.1 (Analyticity, Boundary Non-Vanishing, and Logarithmic Derivative).**
1. $E_\chi$ is entire on $\mathbb{C}$ and satisfies $E_\chi(s) \ne 0$ for all $\operatorname{Re} s \ge 1$.
2. For all $\operatorname{Re} s > 1$, the Dirichlet series converges absolutely to
   $$
   \sum_{n=1}^\infty \chi(n) \Lambda(n) n^{-s} = \frac{\mathbf{1}_{\chi=1}}{s - 1} - \frac{E_\chi'(s)}{E_\chi(s)}.
   $$
3. At every $\rho \in \mathbb{C}$, $E_\chi$ is not identically zero near $\rho$, so its vanishing order $m_\rho := \operatorname{ord}_\rho(E_\chi) \in \mathbb{N}$ is finite, satisfies $m_\rho = 0 \iff E_\chi(\rho) \ne 0$, and gives
   $$
   \lim_{z \to \rho} (z - \rho) \frac{E_\chi'(z)}{E_\chi(z)} = m_\rho.
   $$
4. For any odd prime $d$ with $\gcd(d, N) = 1$, the quadratic twist $\chi_d(n) := \chi(n)\left(\frac{n}{d}\right)$ is a non-principal Dirichlet character modulo $N d$.

*Proof.*
(1) Entirety follows from IC-0a. On $\operatorname{Re} s \ge 1$, $L(s, \chi) \ne 0$ for $\chi \ne 1$ and $L(s, 1) \ne 0$ for $s \ne 1$, while $E_1(1) = \varphi(N)/N > 0$.
(2) For $\operatorname{Re} s > 1$, logarithmic differentiation of the Euler product gives $\sum_{n \ge 1} \chi(n)\Lambda(n) n^{-s} = -L'(s, \chi)/L(s, \chi)$. For $\chi \ne 1$, $E_\chi = L(\cdot, \chi)$. For $\chi = 1$, $E_1(s) = (s-1)L(s, 1)$ gives $E_1'/E_1 = (s-1)^{-1} + L'/L$, hence $-L'/L = (s-1)^{-1} - E_1'/E_1$.
(3) Since $E_\chi(2) \ne 0$ and $\mathbb{C}$ is connected, $E_\chi \not\equiv 0$, so $E_\chi(z) = (z - \rho)^{m_\rho} h(z)$ near $\rho$ with $h$ holomorphic and $h(\rho) \ne 0$. Differentiating yields $(z - \rho) E_\chi'(z)/E_\chi(z) = m_\rho + (z - \rho) h'(z)/h(z) \to m_\rho$ as $z \to \rho$.
(4) Since $d$ is an odd prime, the Legendre symbol $(\cdot/d)$ takes the value $-1$ at some $a \in (\mathbb{Z}/d\mathbb{Z})^\times$. Because $\gcd(d, N) = 1$, the Chinese Remainder Theorem provides $n$ with $n \equiv 1 \pmod N$ and $n \equiv a \pmod d$; then $\chi_d(n) = \chi(1)\left(\frac{a}{d}\right) = -1 \ne 1$, so $\chi_d$ is non-principal. $\square$

### 2.2 Imprimitive Zero Symmetry

A subtle point in proving GRH for *all* Dirichlet characters (not merely primitive ones) is that imprimitive Euler factors $1 - \psi(p)p^{-s}$ vanish on $\operatorname{Re} s = 0$, but never inside the open critical strip.

**Lemma 2.2 (Non-Vanishing of Imprimitive Euler Factors).** Let $\psi$ be a Dirichlet character modulo $M \ge 1$. For every $s \in \mathbb{C}$ with $\operatorname{Re} s \ne 0$ and every finite set $S$ of primes,
$$
\prod_{p \in S} (1 - \psi(p) p^{-s}) \ne 0.
$$

*Proof.* Suppose $1 - \psi(p) p^{-s} = 0$ for some prime $p$. Then $\psi(p) \ne 0$, so $\psi(p)$ is a root of unity and $|\psi(p)| = 1$. Hence $p^{\operatorname{Re} s} = |p^s| = |\psi(p)| = 1$, forcing $\operatorname{Re} s = 0$, contradiction. $\square$

**Theorem 2.3 (Imprimitive Zero Reflection).** Let $\chi$ be any Dirichlet character modulo $N \ge 1$, induced by a primitive character $\psi$ modulo $M \mid N$, with archimedean gamma factor $\gamma_\chi(s) := \pi^{-(s+a)/2}\Gamma\!\left(\frac{s+a}{2}\right)$ where $a \in \{0, 1\}$ satisfies $\chi(-1) = (-1)^a$. Suppose $s \in \mathbb{C}$ satisfies $L(s, \chi) = 0$, $\operatorname{Re} s \ne 0$, and $s \ne 1$. Then either $s$ is a pole of $\gamma_\chi$ (i.e., $s = -a - 2m$ for some integer $m \ge 0$, corresponding to a trivial zero on $\operatorname{Re} s \le 0$) or $L(1 - s, \chi^{-1}) = 0$.

*Proof.* By IC-0a, $L(s, \chi) = L(s, \psi)\prod_{p \mid N, p \nmid M}(1 - \psi(p)p^{-s})$. Since $\operatorname{Re} s \ne 0$, Lemma 2.2 implies the finite product is nonzero, so $L(s, \psi) = 0$. Moreover, $\chi(-1) = \psi(-1)$, so $\gamma_\chi = \gamma_\psi$. Assume $s$ is not a pole of $\gamma_\chi$; since $\operatorname{Re} s \ne 0$, we also have $s \ne 0$. Then $\gamma_\psi(s)$ is finite and nonzero, so the completed $L$-function $\Lambda(s, \psi) = \gamma_\psi(s) L(s, \psi)$ vanishes at $s$. Because $\psi^{-1}$ is also primitive modulo $M$, the functional equation $\Lambda(1-s, \psi^{-1}) = \varepsilon(\psi)\Lambda(s, \psi)$ with $|\varepsilon(\psi)| = 1$ (IC-0a) yields $\Lambda(1-s, \psi^{-1}) = 0$. Since $1 - s \ne 0$ and the reciprocal gamma factor $\gamma_{\psi^{-1}}(z)^{-1}$ is entire on $\mathbb{C}$ (finite everywhere, even at poles of $\gamma_{\psi^{-1}}$), the identity $L(1-s, \psi^{-1}) = \Lambda(1-s, \psi^{-1})/\gamma_{\psi^{-1}}(1-s)$ forces $L(1-s, \psi^{-1}) = 0$. Finally, $L(1-s, \chi^{-1}) = L(1-s, \psi^{-1})\prod_{p \mid N, p \nmid M}(1 - \psi^{-1}(p)p^{s-1}) = 0$. $\square$

### 2.3 Measure-Theoretic Landau Pole Exclusion

We say a measurable function $E : \mathbb{R} \to \mathbb{R}$ is **polar with residue function $r : \mathbb{C} \to \mathbb{C}$** if:
1. There exists $C \ge 0$ such that $|E(v)| \le C e^v$ for all $v \ge 0$;
2. There exists a function $\Phi : \mathbb{C} \to \mathbb{C}$ meromorphic on $\{\operatorname{Re} z > 0\}$ such that $\Phi(s) = \int_0^\infty E(v) e^{(1-s)v}\,dv$ for all $\operatorname{Re} s > 2$, and $\lim_{z \to \rho} (z - \rho)\Phi(z) = r(\rho)$ for every $\rho$ with $\operatorname{Re}\rho > 0$.

*(Check on absolute integrability:* For $\operatorname{Re} s > 2$, $|E(v) e^{(1-s)v}| \le C e^{(2-\operatorname{Re} s)v} \in L^1([0, \infty))$.)

**Lemma 2.4 (Tonelli Taylor Continuation for Nonpositive Exponents).** Let $\mu$ be a $\sigma$-finite (nonnegative) measure on $\mathbb{R}$ supported on $[0, \infty)$, and let $M(s) := \int_0^\infty e^{-sv}\,d\mu(v)$ be its Laplace transform. Suppose $z \in \mathbb{R}$ lies in the domain of absolute convergence $S_\mu := \{\sigma \in \mathbb{R} : \int_0^\infty e^{-\sigma v}\,d\mu(v) < \infty\}$. If $\sigma \le z$ and the power series
$$
\sum_{k=0}^\infty \frac{(z - \sigma)^k}{k!} \int_0^\infty v^k e^{-zv}\,d\mu(v) < \infty,
$$
then $\sigma \in S_\mu$ and $M(\sigma) = \sum_{k=0}^\infty \frac{(z - \sigma)^k}{k!} \int_0^\infty v^k e^{-zv}\,d\mu(v)$.

*Proof.* Since $z - \sigma \ge 0$ and $v \ge 0$ on $\operatorname{supp}\mu$, every term $f_k(v) := \frac{((z-\sigma)v)^k}{k!} e^{-zv}$ is nonnegative and measurable, with $\sum_{k=0}^\infty f_k(v) = e^{(z-\sigma)v} e^{-zv} = e^{-\sigma v}$. By Tonelli's theorem (IC-0b),
$$
\int_0^\infty e^{-\sigma v}\,d\mu(v) = \sum_{k=0}^\infty \int_0^\infty f_k(v)\,d\mu(v) = \sum_{k=0}^\infty \frac{(z-\sigma)^k}{k!}\int_0^\infty v^k e^{-zv}\,d\mu(v) < \infty. \qquad \square
$$

**Lemma 2.5 (Sign-Locked Real-Pole Exclusion).** Let $\mu$ be a nonnegative measure on $[0, \infty)$ with Laplace transform $M(s) = \int_0^\infty e^{-sv}\,d\mu(v)$ convergent for $\operatorname{Re} s > a$ ($a \in \mathbb{R}$). Suppose $\Psi$ is meromorphic on a neighborhood of $a$, agrees with $M$ on $\{\operatorname{Re} s > a\}$ near $a$, and satisfies $\lim_{z \to a} (z - a)\Psi(z) = c$ with $\operatorname{Re} c \le 0$. Then $\Psi$ is analytic at $a$ and there exists $\varepsilon > 0$ such that $(a - \varepsilon, \infty) \subset S_\mu$.

*Proof.* For real $x > a$, $\Psi(x) = M(x) = \int_0^\infty e^{-xv}\,d\mu(v) \ge 0$, so $(x - a)\Psi(x) \ge 0$. Letting $x \to a^+$ yields $c \in [0, \infty)$. Combined with $\operatorname{Re} c \le 0$, this forces $c = 0$. Since $(z - a)\Psi(z) \to 0$ as $z \to a$ and $\Psi$ is meromorphic near $a$, $a$ is a removable singularity of $\Psi$; thus $\Psi$ extends holomorphically to an open disc $B(a, 2\varepsilon)$. Choose $z_0 := a + \frac{1}{2}\varepsilon > a$. Then $B(z_0, \frac{3}{2}\varepsilon) \subset B(a, 2\varepsilon)$, so the Taylor series of $\Psi$ at $z_0$ converges absolutely at every $\sigma \in (a - \varepsilon, z_0]$. On the other hand, for $z_0 \in S_\mu$, differentiation under the integral sign gives $\Psi^{(k)}(z_0) = M^{(k)}(z_0) = (-1)^k \int_0^\infty v^k e^{-z_0 v}\,d\mu(v)$, so $\frac{(z_0 - \sigma)^k}{k!}\int_0^\infty v^k e^{-z_0 v}\,d\mu(v) = \frac{(\sigma - z_0)^k}{k!}\Psi^{(k)}(z_0)$. By Lemma 2.4, $(a - \varepsilon, z_0] \subset S_\mu$, and monotonicity of $e^{-\sigma v}$ gives $(a - \varepsilon, \infty) \subset S_\mu$. $\square$

**Theorem 2.6 (Measure-Theoretic Landau Pole-Exclusion Theorem).** Let $E : \mathbb{R} \to \mathbb{R}$ be polar with residue function $r$, let $\beta > 0$, and suppose:
1. $E(v) \le e^{(\beta - 1)v}$ for all sufficiently large $v \ge 0$;
2. $\operatorname{Re} r(x) \ge 0$ for every real $x > \beta$.
Then $r(\rho) = 0$ for every $\rho \in \mathbb{C}$ with $\operatorname{Re}\rho > \beta$.

*Proof.* By (1) and the growth hypothesis $|E(v)| \le C e^v$ on $[0, \infty)$, there exists $v_0 \ge 0$ such that $E(v)e^v \le e^{\beta v}$ for $v \ge v_0$, while on $[0, v_0]$ we have $E(v)e^v \le C e^{2v_0} \le K e^{\beta v}$ for $K := \max(1, C e^{2v_0})$. Hence $h(v) := K e^{\beta v} - E(v) e^v \ge 0$ for all $v \ge 0$. Define the nonnegative measure $d\mu(v) := h(v)\,dv$ on $[0, \infty)$. For $\operatorname{Re} s > \max(\beta, 2) + 1$,
$$
M(s) = \int_0^\infty (K e^{\beta v} - E(v)e^v) e^{-sv}\,dv = \frac{K}{s - \beta} - \Phi(s) =: \Psi(s),
$$
where $\Psi$ is meromorphic on $\{\operatorname{Re} s > 0\}$ and its residue at any $z$ with $\operatorname{Re} z > \beta$ is $\lim_{w \to z}(w - z)\Psi(w) = -r(z)$. Let $a := \sup(\{\beta\} \cup (\mathbb{R} \setminus S_\mu))$. Since $(\max(\beta, 2)+1, \infty) \subset S_\mu$, $a$ is finite and $a \ge \beta$. By definition of $a$, $(a, \infty) \subset S_\mu$, so $M$ is holomorphic on $\{\operatorname{Re} s > a\}$ and agrees with $\Psi$ there by identity theorem. If $a > \beta$, then $\lim_{z \to a}(z - a)\Psi(z) = -r(a)$ has real part $-\operatorname{Re} r(a) \le 0$ by (2); Lemma 2.5 then gives $(a - \varepsilon, \infty) \subset S_\mu$, contradicting the definition of $a$. Therefore $a = \beta$, so $M$ is holomorphic on $\{\operatorname{Re} s > \beta\}$ and agrees with $\Psi$ on $\{\operatorname{Re} s > \beta\}$. Consequently $\Phi(s) = K/(s-\beta) - M(s)$ is holomorphic on $\{\operatorname{Re} s > \beta\}$, forcing $r(\rho) = 0$ for every $\rho$ with $\operatorname{Re}\rho > \beta$. $\square$

> **Remark 2.7 (Genuine Obstruction Without the Real-Residue Sign Hypothesis):** Forming the nonnegative measure $d\mu(v) = (K e^{\beta v} - E(v)e^v)\,dv$ reverses the sign of $\Phi$ in $\Psi = K/(s-\beta) - \Phi$, sending residue $r(a)$ to $-r(a)$. Because $M(x) \ge 0$ for real $x > a$ only rules out *negative* residues of $\Psi$, the hypothesis $\operatorname{Re} r(x) \ge 0$ for real $x > \beta$ is genuinely required in Theorem 2.6: taking $E(v) = -e^{(\gamma-1)v}$ with $\gamma > \beta > 0$ gives $E(v) \le 0 \le e^{(\beta-1)v}$ everywhere while $\Phi(s) = -1/(s-\gamma)$ has residue $r(\gamma) = -1 < 0$, so $r(\rho) = 0$ fails at $\rho = \gamma > \beta$.

---

## 3. Engine II: Pólya–Vinogradov, Folded Gaussian Theta Series, and Large-Sieve-Free Quadratic-Twist Zero Density

This section covers Modules 3, 4, and 5.

### 3.1 Pólya–Vinogradov via Discrete Fourier Inversion and Möbius Sieving

**Theorem 3.1 (Pólya–Vinogradov for Arbitrary Non-Principal Characters).** Let $q \ge 1$ and let $\chi$ be any non-principal Dirichlet character modulo $q$ (not necessarily primitive). Then for every $N \in \mathbb{N}$,
$$
\left|\sum_{n=1}^{N} \chi(n)\right| \le 2\sqrt{q}(1 + \log q).
$$
When $\chi$ is primitive modulo $q$, the tighter bound $\sqrt{q}(1 + \log q)$ holds.

*Proof.*
*Step 1 (Primitive case).* Suppose $\chi$ is primitive modulo $q > 1$. Define the discrete Fourier transform $\hat{\chi}(k) := \sum_{a \bmod q} \chi(a) e^{-2\pi i ak/q}$ and Gauss sum $\tau(\chi) := \hat{\chi}(-1) = \sum_{a \bmod q} \chi(a) e^{2\pi i a/q}$. By primitivity, $\hat{\chi}(k) = \overline{\chi(k)}\tau(\chi)$ for all $k$, and finite DFT inversion (IC-0c) gives $|\tau(\chi)|^2 = q$, hence $|\tau(\chi)| = \sqrt{q}$. Using $\chi(n) = \frac{1}{q}\sum_{k=1}^{q-1} \hat{\chi}(k) e^{2\pi i nk/q}$ (the $k = 0$ term vanishes because $\overline{\chi(0)} = 0$), summing over $1 \le n \le N$ gives
$$
\left|\sum_{n=1}^N \chi(n)\right| \le \frac{|\tau(\chi)|}{q}\sum_{k=1}^{q-1} \left|\sum_{n=1}^N e^{2\pi i nk/q}\right| \le \frac{1}{\sqrt{q}}\sum_{k=1}^{q-1} \frac{2}{|e^{2\pi i k/q} - 1|}.
$$
For $x = k/q \in (0, 1)$, concavity of $\sin$ on $[0, \pi/2]$ gives $\sin(\pi x/2) \ge x$ and $\cos(\pi x/2) = \sin(\pi(1-x)/2) \ge 1 - x$, hence
$$
|e^{2\pi i x} - 1| = 2\sin(\pi x) = 4\sin(\pi x/2)\cos(\pi x/2) \ge 4x(1 - x).
$$
Thus $\frac{2}{|e^{2\pi i k/q} - 1|} \le \frac{q}{2k(q-k)} \cdot q = \frac{q}{2}\left(\frac{1}{k} + \frac{1}{q-k}\right)$, and summing over $1 \le k \le q-1$ yields
$$
\left|\sum_{n=1}^N \chi(n)\right| \le \sqrt{q}\sum_{k=1}^{q-1}\frac{1}{k} \le \sqrt{q}(1 + \log q).
$$

*Step 2 (Imprimitive case via Möbius sieve).* Write $q = M r$ where $\chi$ is induced by a primitive character $\psi$ modulo $M > 1$. For any $n \ge 1$, $\chi(n) = \psi(n)\mathbf{1}_{\gcd(n,r)=1} = \psi(n)\sum_{d \mid \gcd(n,r)} \mu(d)$. Interchanging summation gives
$$
\sum_{n=1}^N \chi(n) = \sum_{d \mid r} \mu(d)\psi(d)\sum_{m=1}^{\lfloor N/d \rfloor} \psi(m).
$$
Applying Step 1 to each inner sum yields $\left|\sum_{n=1}^N \chi(n)\right| \le d(r)\sqrt{M}(1 + \log M)$, where $d(r)$ is the divisor count of $r$. Pairing each divisor $d \mid r$ with $r/d$ shows that at least one of $d, r/d$ lies in $[1, \sqrt{r}]$, so $d(r) \le 2\sqrt{r}$. Hence $d(r)\sqrt{M}(1 + \log M) \le 2\sqrt{rM}(1 + \log q) = 2\sqrt{q}(1 + \log q)$. $\square$

### 3.2 Parity-$j$ Gaussian Theta Series and The Fold

For parity $j \in \{0, 1\}$ and an arithmetic function $c : \mathbb{N} \to \mathbb{C}$ with $|c(n)| \le 1$, define:
$$
w_j(x) := x^j e^{-\pi x^2}, \qquad G_j(c, u) := \sum_{n=1}^\infty c(n)\,w_j(nu), \qquad \theta_{j,c}(u) := \sqrt{u}\,G_j(c, u),
$$
and the archimedean Mellin factor $\Gamma_j(s) := \int_0^\infty w_j(x) x^{s-1}\,dx = \frac{1}{2}\pi^{-(s+j)/2}\Gamma\left(\frac{s+j}{2}\right)$.

**Lemma 3.2 (Elementary Decay and Mellin Identities).**
1. For all $t \ge 0$ and $j \in \{0, 1\}$, $0 \le w_j(t) \le 3 e^{-2t}$.
2. Whenever $|c(n)| \le 1$ for all $n \ge 1$, the series $G_j(c, t)$ converges absolutely for $t > 0$ with $|G_j(c, t)| \le \frac{3 e^{-t}}{t}$ and $|\theta_{j,c}(t)| \le \frac{3 e^{-t}}{\sqrt{t}}$.
3. For $\operatorname{Re} s > 1$ and $|c(n)| \le 1$,
   $$
   \int_0^\infty \theta_{j,c}(u)\,u^{s - 1/2}\,\frac{du}{u} = \Gamma_j(s) L(s, c).
   $$
   In particular, for any Dirichlet character $\chi$ and $c = \chi\mu$, $\int_0^\infty \theta_{j,\chi\mu}(u)\,u^{s-1/2}\,\frac{du}{u} = \Gamma_j(s)/L(s, \chi)$.

*Proof.*
(1) Since $t^j \le t + 1 \le e^t$ and $\pi > 3$, $e < 3$, we have $w_j(t) e^{2t} \le e^{3t - 3t^2} = e^{1 - 3(t-1/2)^2 - 1/4} \le e < 3$.
(2) By (1) and $\sum_{n=1}^\infty e^{-2nt} = \frac{e^{-2t}}{1 - e^{-2t}} \le \frac{e^{-t}}{t}$ (since $e^t - e^{-t} \ge 2t > t$ for $t > 0$), $|G_j(c, t)| \le 3 e^{-t}/t$, and multiplying by $\sqrt{t}$ gives $|\theta_{j,c}(t)| \le 3 e^{-t}/\sqrt{t}$.
(3) Absolute convergence on $\operatorname{Re} s > 1$ lets us integrate term-by-term: $\int_0^\infty w_j(nu) u^{s-1}\,du = n^{-s}\Gamma_j(s)$, summing to $\Gamma_j(s)\sum_{n \ge 1} c(n)n^{-s} = \Gamma_j(s)L(s, c)$. Specializing to $c = \chi\mu$ uses IC-0a ($\sum \chi(n)\mu(n)n^{-s} = 1/L(s, \chi)$). $\square$

**Theorem 3.3 (Class-by-Class Poisson Summation, Analytic Continuation, and The Fold).** Let $\chi$ be a non-principal Dirichlet character modulo $q > 1$ of parity $j \in \{0, 1\}$ (meaning $\chi(-1) = (-1)^j$).
1. *(Poisson summation in modulus):* For all $t > 0$,
   $$
   t\,|G_j(\chi, t)| = \left|G_j\left(\mathcal{F}^-\chi,\, \frac{1}{qt}\right)\right|,
   $$
   where $(\mathcal{F}^-\chi)(m) = \frac{1}{q}\sum_{a \bmod q} \chi(a) e^{-2\pi i am/q}$.
2. *(Global exponential decay and Mellin continuation):* For all $t > 0$, $|G_j(\chi, t)| \le 3 e q e^{-t}$. Consequently, $\int_0^\infty \theta_{j,\chi}(u) u^{s-1/2}\frac{du}{u} = \Gamma_j(s) L(s, \chi)$ holds for **all** $\operatorname{Re} s > 0$.
3. *(Root-number-free functional equation & The Fold):* If $\chi$ is **primitive** modulo $q$, then for all $t > 0$,
   $$
   \left|\theta_{j,\chi}\!\left(\frac{1}{qt}\right)\right| = |\theta_{j,\chi}(t)|, \qquad\text{and}\qquad \int_0^\infty |\theta_{j,\chi}(u)|\,\frac{du}{u} = 2\int_{q^{-1/2}}^\infty |\theta_{j,\chi}(u)|\,\frac{du}{u}.
   $$

*Proof.*
(1) Since $\chi(-1) = (-1)^j$ and $w_j(-x) = (-1)^j w_j(x)$, we have $2 G_j(\chi, t) = \sum_{n \in \mathbb{Z}} \chi(n) w_j(nt)$ (the $n = 0$ term vanishes because $\chi(0) = 0$). Splitting into residue classes $n = qm + a$ and applying Poisson summation to $w_j(qt(m + a/q))$ (IC-0b) gives
$$
\sum_{m \in \mathbb{Z}} w_j(qt(m + a/q)) = \frac{(-i)^j}{qt}\sum_{k \in \mathbb{Z}} e^{2\pi i ak/q} w_j\!\left(\frac{k}{qt}\right).
$$
Multiplying by $\chi(a)$ and summing over $a \bmod q$ produces $2 G_j(\chi, t) = \frac{(-i)^j}{t}\sum_{k \in \mathbb{Z}} (\mathcal{F}^-\chi)(k) w_j(k/(qt))$. Since $\chi \ne 1$, $(\mathcal{F}^-\chi)(0) = 0$, and parity again folds $\mathbb{Z} \setminus \{0\}$ onto $2\mathbb{N}_{>0}$. Taking absolute values removes $(-i)^j$, giving $t|G_j(\chi, t)| = |G_j(\mathcal{F}^-\chi, (qt)^{-1})|$.
(2) For $t \ge 1$, Lemma 3.2(2) gives $|G_j(\chi, t)| \le 3 e^{-t}/t \le 3 e^{-t} \le 3eq e^{-t}$. For $0 < t < 1$, since $|(\mathcal{F}^-\chi)(k)| \le 1$, (1) and Lemma 3.2(2) give $|G_j(\chi, t)| \le \frac{1}{t}\cdot 3 q t e^{-1/(qt)} \le 3 q \le 3eq e^{-t}$. Hence $|\theta_{j,\chi}(u)| \le 3eq\sqrt{u} e^{-u}$, so $\int_0^\infty \theta_{j,\chi}(u) u^{s-1/2}\frac{du}{u}$ defines a holomorphic function on $\operatorname{Re} s > 0$, agreeing with the entire function $\Gamma_j(s)L(s,\chi)$ on $\operatorname{Re} s > 1$ and therefore on all $\operatorname{Re} s > 0$.
(3) When $\chi$ is primitive, $(\mathcal{F}^-\chi)(k) = \frac{\tau(\chi)}{q}\overline{\chi(k)}$ with $|\tau(\chi)|/q = q^{-1/2}$. Thus
$$
|\theta_{j,\chi}(t)| = \sqrt{t}|G_j(\chi, t)| = \frac{1}{\sqrt{qt}}|G_j(\overline{\chi}, (qt)^{-1})| = \left|\theta_{j,\chi}\!\left(\frac{1}{qt}\right)\right|,
$$
since $|G_j(\overline{\chi}, u)| = |\overline{G_j(\chi, u)}| = |G_j(\chi, u)|$. Changing variables $u \mapsto (qu)^{-1}$ maps $(0, q^{-1/2})$ bijectively onto $(q^{-1/2}, \infty)$ while preserving $du/u$ and $|\theta_{j,\chi}(u)|$, yielding the Fold identity. $\square$

### 3.3 Large-Sieve-Free Zero Density for Quadratic Twists ($d \equiv 7 \pmod 8$)

For $T \ge 1$, parity $j \in \{0, 1\}$, and an arithmetic function $c$ with $|c(n)| \le 1$, define the **tail integral** and **truncated theta mollifier**:
$$
J_j(c, T) := \int_{1/T}^\infty \bigl(|\theta_{j,c}(u)| + |\theta_{j,\mu c}(u)|\bigr)\,\frac{du}{u}, \qquad \mathcal{M}_j(c, T, s) := \int_{1/T}^\infty \theta_{j,\mu c}(u)\,u^{s - 1/2}\,\frac{du}{u}.
$$

**Proposition 3.4 (Three-Lines Zero Detection).** Fix $j \in \{0, 1\}$, $H > 0$, and $\delta \in (0, 1/18)$. There exists $T_0 = T_0(j, H, \delta) \ge 1$ such that for every $T \ge T_0$ and every primitive Dirichlet character $\chi$ of parity $j$ and conductor $q \le T^2$: if $L(s, \chi) = 0$ for some $s$ with $\frac{1}{2} + 9\delta \le \operatorname{Re} s \le 1$ and $|\operatorname{Im} s| \le H$, then
$$
J_j(\chi, T) > T^{2\delta}.
$$

*Proof.* Set $\Psi(z) := \Gamma_j(z) L(z, \chi) \mathcal{M}_j(\chi, T, z) - \Gamma_j(z)^2$, which is holomorphic and bounded on the strip $\frac{1}{2} \le \operatorname{Re} z \le 2$. Let $G := \sup_{\frac{1}{2} \le \operatorname{Re} z \le 2} |\Gamma_j(z)| < \infty$ and $C := 9 + G^2$. Suppose for contradiction that $J_j(\chi, T) \le T^{2\delta}$.
- *Left edge ($\operatorname{Re} z = \tfrac12$):* Trivially $|\mathcal{M}_j(\chi, T, z)| \le \int_{1/T}^\infty |\theta_{j,\mu\chi}(u)|\frac{du}{u} \le J_j(\chi, T)$. Since $q \le T^2$, we have $T^{-1} \le q^{-1/2}$, so Theorem 3.3(2)–(3) (**The Fold**) yields
  $$
  |\Gamma_j(z) L(z, \chi)| \le \int_0^\infty |\theta_{j,\chi}(u)|\,\frac{du}{u} = 2\int_{q^{-1/2}}^\infty |\theta_{j,\chi}(u)|\,\frac{du}{u} \le 2 J_j(\chi, T).
  $$
  Hence $|\Psi(z)| \le 2 J_j(\chi, T)^2 + G^2 \le (2 + G^2) T^{4\delta} \le C T^{4\delta}$.
- *Right edge ($\operatorname{Re} z = 2$):* By Lemma 3.2(2)–(3), $|\Gamma_j(z) L(z, \chi)| \le \int_0^\infty 3 u e^{-u}\,du = 3$, and
  $$
  \left|\frac{\Gamma_j(z)}{L(z, \chi)} - \mathcal{M}_j(\chi, T, z)\right| = \left|\int_0^{1/T} \theta_{j,\mu\chi}(u)\,u^{z-3/2}\,du\right| \le \int_0^{1/T} 3\,du = \frac{3}{T}.
  $$
  Multiplying by $\Gamma_j(z) L(z, \chi)$ gives $|\Psi(z)| \le 9/T \le C T^{-1}$.
- *Hadamard three-lines:* At a zero $s$ with $\sigma := \operatorname{Re} s \in [\frac{1}{2} + 9\delta, 1]$, we have $\Psi(s) = -\Gamma_j(s)^2$ and interpolation weight $w := \frac{\sigma - 1/2}{3/2} \ge 6\delta$. Therefore
  $$
  |\Gamma_j(s)|^2 = |\Psi(s)| \le (C T^{4\delta})^{1-w} (C T^{-1})^w = C\,T^{4\delta(1-w) - w} \le C\,T^{-2\delta},
  $$
  because $4\delta(1 - w) - w = 4\delta - (1 + 4\delta)w \le 4\delta - 6\delta = -2\delta$. By compactness of $[\frac{1}{2}, 1] \times [-H, H]$ and non-vanishing of $\Gamma_j$ on $\operatorname{Re} z > 0$, there is $c_0(j, H) > 0$ with $|\Gamma_j(s)|^2 \ge c_0$. For $T > (C/c_0)^{1/(2\delta)}$, this is a contradiction. $\square$

For any odd integer $m \ge 1$, write $n^\circ$ for the odd part of $n$ (obtained by dividing out the maximal power of $2$).

**Proposition 3.5 (Dual-Exponent Gaussian Mean Square Without the Large Sieve).** Fix $j \in \{0, 1\}$, $\delta > 0$, and an arithmetic function $\alpha : \mathbb{N} \to \mathbb{C}$ with $|\alpha(n)| \le 1$. Write $\theta_v(u) := \theta_{j, n \mapsto \alpha(n)(-v/n^\circ)}(u)$. Then there exists $C = C(j, \delta) > 0$ such that for all $T \ge 1$ and all $u \ge 1/T$,
$$
\sum_{1 \le v \le T^2} |\theta_v(u)|^2 \le C\,T^2\,u^{-2\delta}.
$$
Consequently, $\sum_{1 \le v \le T^2} J_j(n \mapsto \alpha(n)(-v/n^\circ), T) \le C'(j, \delta)\,T^{2 + \delta}$.

*Proof.* First note that for any $A > 0$, $x^A w_j(x) = x^{A+j} e^{-\pi x^2} \le 3 A^A$ for all $x > 0$ (via $y^A e^{-y} \le A^A$ and $w_j(x) \le 3 e^{-x}$), so $u |w_j(nu)| |w_j(mu)| \le 9 A^{2A} u^{1 - 2A} (nm)^{-A}$. Expanding $|\theta_v(u)|^2$ and interchanging sums gives
$$
\sum_{1 \le v \le T^2} |\theta_v(u)|^2 \le \sum_{n, m \ge 1} u |w_j(nu)| |w_j(mu)| \left|\sum_{1 \le v \le T^2} \left(\frac{-v}{(nm)^\circ}\right)\right|.
$$
Split the double sum over $(n, m)$ into two regimes:
1. **Diagonal pairs ($(nm)^\circ$ is a perfect square):** Here $nm = l^2$ or $2l^2$; factoring out $a = \gcd(n, m)$ writes $n = ab^2, m = ac^2$ (or $2ab^2, ac^2$, etc.), so $\sum_{(nm)^\circ = \square} (nm)^{-\sigma} < \infty$ for every $\sigma > \frac{1}{2}$. Choosing the **first Gaussian exponent** $A_1 := \frac{1}{2} + \delta$ and the trivial bound $\le T^2$ on the $v$-sum gives
   $$
   \sum_{(nm)^\circ = \square} \le 9 A_1^{2A_1} T^2 u^{-2\delta} \sum_{(nm)^\circ = \square} (nm)^{-(1/2+\delta)} = C_1(\delta)\,T^2 u^{-2\delta}.
   $$
2. **Off-diagonal pairs ($(nm)^\circ$ is not a square):** For odd non-square $k = (nm)^\circ$, the Jacobi symbol $v \mapsto (-v/k)$ is a non-principal Dirichlet character modulo $k$, so Theorem 3.1 (Pólya–Vinogradov) yields
   $$
   \left|\sum_{1 \le v \le T^2} \left(\frac{-v}{k}\right)\right| \le 2\sqrt{k}(1 + \log k) \le 2\!\left(1 + \frac{2}{\delta}\right) (nm)^{\frac{1}{2} + \frac{\delta}{2}}.
   $$
   Choosing the **second Gaussian exponent** $A_2 := \frac{3}{2} + \delta$ gives $u^{1 - 2A_2} = u^{-2 - 2\delta} \le T^2 u^{-2\delta}$ (since $u \ge 1/T$) and $(nm)^{-A_2 + \frac{1}{2} + \frac{\delta}{2}} = (nm)^{-1 - \delta/2}$, which is summable in $(n, m)$:
   $$
   \sum_{(nm)^\circ \ne \square} \le 18 A_2^{2A_2}\!\left(1 + \frac{2}{\delta}\right) T^2 u^{-2\delta} \left(\sum_{n \ge 1} n^{-1-\delta/2}\right)^2 = C_2(\delta)\,T^2 u^{-2\delta}.
   $$
Adding the two regimes proves $\sum_{v \le T^2} |\theta_v(u)|^2 \le C T^2 u^{-2\delta}$. By Cauchy–Schwarz over $v \le T^2$, $\sum_{v \le T^2} |\theta_v(u)| \le \sqrt{C} T^2 u^{-\delta}$. Integrating $\int_{1/T}^\infty u^{-\delta - 1}\,du = T^\delta/\delta$ and applying the bound to both $\alpha$ and $\alpha\mu$ yields $\sum_{v \le T^2} J_j(\cdot, T) \le \frac{2\sqrt{C}}{\delta} T^{2+\delta}$. $\square$

**Theorem 3.6 (Quadratic-Twist Zero Density and Simultaneous Box Non-Vanishing).**
1. *(Zero density):* Fix $N \ge 1$, $H > 0$, and $\delta \in (0, 1/18)$. The number of primes $d \le X$ with $d \equiv 7 \pmod 8$ and $\gcd(d, N) = 1$ for which there exists a Dirichlet character $\xi \bmod N$ and $s \in [\frac{1}{2} + 9\delta, 1] \times [-H, H]$ with $L(s, \xi\chi_d) = 0$ is $O_{N, H, \delta}(X^{1 - \delta/2})$.
2. *(Simultaneous box non-vanishing):* For any $N \ge 1$, any $a$ with $\gcd(a, N) = 1$ and $a \equiv 7 \pmod{\gcd(N, 8)}$ (in particular, $8 \mid N$ and $a \equiv 7 \pmod 8$), any $\sigma_0 > \frac{1}{2}$, and any $H > 0$, there exist infinitely many primes $d \equiv a \pmod N$ (and $d \equiv 7 \pmod 8$) such that for *every* Dirichlet character $\xi \bmod N$, $E_{\xi\chi_d}(s) \ne 0$ on $[\sigma_0, 1] \times [-H, H]$.

*Proof.*
(1) For any prime $d \equiv 7 \pmod 8$, quadratic reciprocity (IC-0c) gives $\left(\frac{2}{d}\right) = 1$ and $\left(\frac{-1}{d}\right) = -1$, so writing $n = 2^r n^\circ$,
$$
\left(\frac{n}{d}\right) = \left(\frac{n^\circ}{d}\right) = (-1)^{\frac{n^\circ - 1}{2}\cdot \frac{d-1}{2}}\left(\frac{d}{n^\circ}\right) = \left(\frac{-1}{n^\circ}\right)\left(\frac{d}{n^\circ}\right) = \left(\frac{-d}{n^\circ}\right),
$$
independently of $n^\circ \bmod 4$. Each $\xi \bmod N$ is induced by a primitive character $\psi_\xi \bmod M_\xi \mid N$; since $\gcd(d, N) = 1$, $\psi_\xi\chi_d$ is primitive modulo $M_\xi d$, has parity opposite to $\psi_\xi$, and shares all critical-strip zeros with $\xi\chi_d$ (Lemma 2.2). Setting $T = \sqrt{NX}$, we have $M_\xi d \le T^2$ for all $d \le X$. By Proposition 3.4, every bad prime $d \le X$ for $\xi$ satisfies $J_{1-j_\xi}(\psi_\xi\chi_d, T) > T^{2\delta}$. By Markov's inequality and Proposition 3.5 (with $\alpha = \psi_\xi$), the number of bad primes $d \le X$ for $\xi$ is at most $C' T^{2+\delta}/T^{2\delta} = C' T^{2-\delta} = O_{N,H,\delta}(X^{1-\delta/2})$. Summing over the $\varphi(N)$ characters $\xi \bmod N$ proves (1).
(2) Choose $\delta \in (0, 1/18)$ with $\frac{1}{2} + 9\delta \le \sigma_0$. By (1) and summation by parts, the sum $\sum_{d \text{ bad}} d^{-(1 - \delta/4)}$ converges, and hence $\sum_{d \text{ bad}} \frac{\log d}{d} < \infty$. On the other hand, by CRT there is a residue class modulo $\operatorname{lcm}(N, 8)$ refining both $d \equiv a \pmod N$ and $d \equiv 7 \pmod 8$, and by Dirichlet's theorem (IC-0c) the sum $\sum \frac{\log d}{d}$ over primes in that class diverges. Therefore infinitely many primes in that class are not bad. $\square$

> **Remark 3.7 (Dual-Exponent Gaussian Cutoff and $d \equiv 7 \pmod 8$ Reciprocity Lock):** (a) Smooth Gaussian decay $|w_j(x)| \ll_A x^{-A}$ allows selecting two different decay exponents $A_1 = \frac{1}{2} + \delta$ on diagonal squares and $A_2 = \frac{3}{2} + \delta$ on off-diagonals within Proposition 3.5's proof, converting $u^{1-2A_2} = u^{-2-2\delta} \le T^2 u^{-2\delta}$ into a $T^2$ factor without a quadratic large sieve (any single fixed exponent $A$ in that displayed bound either diverges on off-diagonals for $A \le 1$ or incurs $u^{1-2A}$ on diagonals for $A > \frac{1}{2}+\delta$). (b) Fixing $d \equiv 7 \pmod 8$ is a genuine arithmetic lock for the uniform reciprocity identity $(n/d) = (-d/n^\circ)$: it simultaneously enforces $(2/d) = 1$ and $(-1/d) = -1$, whereas $d \equiv 1, 3, 5 \pmod 8$ violates $(n/d) = (-d/n^\circ)$ explicitly at $n = 2$ or $n = 3$. In Proposition 3.4's three-lines interpolation on $[\frac{1}{2}, 2]$, $4\delta(1 - w) - w \le -2\delta$ holds iff $w \ge \frac{6\delta}{1 + 4\delta}$, for which $w \ge 6\delta \iff \sigma \ge \frac{1}{2} + 9\delta$ is a clean sufficient choice.

---

## 4. Engine III: Hadamard Three-Lines Growth, $3$-$4$-$1$ Zero-Free Regions, and Contour-Free Post–Widder Tauberian Inversion

This section covers Modules 7, 8, and 9.

### 4.1 Regularized Growth and Derivative Bounds

For any Dirichlet character $\chi$ modulo $N \ge 1$, define the **regularized $L$-function**
$$
f_\chi(s) := \frac{E_\chi(s)}{u_\chi(s)}, \qquad u_\chi(s) := \begin{cases} s, & \chi = 1, \\ 1, & \chi \ne 1. \end{cases}
$$
Clearly $f_\chi$ is holomorphic on $\operatorname{Re} s > 0$, and for $\operatorname{Re} s \ge \frac{1}{2}$ we have $|s - 1| \le |s|$ (since $\operatorname{Re} s \ge \frac{1}{2} \iff (x-1)^2 \le x^2$).

**Proposition 4.1 (Partial Summation, Three-Lines Growth, and Cauchy Derivative Bound).**
1. *(Linear growth on $\operatorname{Re} s \ge \frac{1}{2}$):* Let $\kappa_\chi := \frac{1}{N}\sum_{a \bmod N} \chi(a) \in \{0, \varphi(N)/N\}$ and $r(t) := \sum_{1 \le n \le t} \chi(n) - \kappa_\chi t$. Then $|r(t)| \le 2N$ for all $t \ge 1$, and for all $\operatorname{Re} s \ge \frac{1}{2}$,
   $$
   |f_\chi(s)| \le 1 + 4N|s|.
   $$
2. *(Right-half-plane bound):* For $\operatorname{Re} s \ge 1 + A^{-1}$ ($A > 0$), $|L(s, \chi)| \le \zeta(\operatorname{Re} s) \le 1 + A$.
3. *(Three-lines growth):* Let $l \ge 10^{10}$ and $N \le e^l$. For all $s \in \mathbb{C}$ with $\operatorname{Re} s \ge 1 - l^{-1}$ and $|s| \le 3 e^l$,
   $$
   |f_\chi(s)| \le l^2.
   $$
4. *(Cauchy derivative bound):* Under the same hypotheses, for all $s$ with $\operatorname{Re} s \ge 1 - \frac{1}{2l}$ and $|s| \le 2 e^l$,
   $$
   |f_\chi'(s)| \le 2 l^3.
   $$

*Proof.*
(1) Periodicity of $\chi$ modulo $N$ makes $r(t)$ periodic of period $N$, and on $[0, N]$ we have $|\sum_{n \le t} \chi(n)| \le N$ and $|\kappa_\chi t| \le N$, so $|r(t)| \le 2N$. Summation by parts on $\operatorname{Re} s > 1$ gives $L(s, \chi) = \frac{\kappa_\chi s}{s - 1} + s\int_1^\infty r(t) t^{-(s+1)}\,dt$. Dividing by $u_\chi(s)$ (and multiplying by $s-1$ when $\chi = 1$) yields
$$
f_\chi(s) = \kappa_\chi + (s - \mathbf{1}_{\chi=1})\int_1^\infty r(t) t^{-(s+1)}\,dt,
$$
which continues analytically to $\operatorname{Re} s > 0$. On $\operatorname{Re} s \ge \frac{1}{2}$, $|s - \mathbf{1}_{\chi=1}| \le |s|$ and $\int_1^\infty t^{-3/2}\,dt = 2$, so $|f_\chi(s)| \le 1 + 4N|s|$.
(2) $|L(s, \chi)| \le \sum_{n=1}^\infty n^{-(1+1/A)} \le 1 + \int_1^\infty t^{-(1+1/A)}\,dt = 1 + A$.
(3) Fix $s$ with $\operatorname{Re} s \ge 1 - l^{-1}$ and $|s| \le 3e^l$. If $\operatorname{Re} s \ge 1 + l^{-1}$, then (2) directly gives $|f_\chi(s)| \le 1 + l \le l^2$ (using $|(s-1)/s| \le 1$ when $\chi = 1$). Otherwise, let $a := \operatorname{Re} s + \frac{2}{l} - \frac{1}{3} \ge \frac{2}{3} + \frac{1}{l} > \frac{1}{2}$, and apply Hadamard's three-lines theorem to $g(z) := \frac{f_\chi(z)}{z - (s - 2)}$ on the strip $a \le \operatorname{Re} z \le a + \frac{1}{3}$.
- On $\operatorname{Re} z = a$: $|z - (s-2)| \ge 2 - \frac{1}{3} > 1$, while by (1) and $N \le e^l$, $|f_\chi(z)| \le 1 + 4 e^l(|z - s| + |s|)$, and $|g(z)| \le e^{3l}$.
- On $\operatorname{Re} z = a + \frac{1}{3} = \operatorname{Re} s + \frac{2}{l} \ge 1 + \frac{1}{l}$: $|z - (s-2)| \ge 2 > 1$ and (2) gives $|g(z)| \le 1 + l$.
- At $z = s$: the interpolation weight from the left edge is $1 - \theta = \frac{(a + 1/3) - \operatorname{Re} s}{1/3} = \frac{6}{l}$. Hence
  $$
  |f_\chi(s)| = 2|g(s)| \le 2 (e^{3l})^{6/l} (1 + l) = 2 e^{18} (1 + l) < 2 \cdot 3^{18} (1 + l) \le l^2,
  $$
  since $2 \cdot 3^{18} = 774{,}840{,}978$ and $l \ge 10^{10}$.
(4) For $\operatorname{Re} s \ge 1 - \frac{1}{2l}$ and $|s| \le 2 e^l$, the closed disc $\overline{B}(s, \frac{1}{2l})$ lies inside $\{\operatorname{Re} z \ge 1 - l^{-1}, |z| \le 3 e^l\}$. By Cauchy's derivative estimate and (3), $|f_\chi'(s)| \le \frac{l^2}{1/(2l)} = 2 l^3$. $\square$

### 4.2 Explicit $3$-$4$-$1$ Zero-Free Region (Width $l^{-25}$)

**Theorem 4.2 (Zero-Free Region and Logarithmic-Derivative Bound).** Fix $N \ge 1$ and $\chi \bmod N$. There exists $l_0(\chi) \ge 10^{10}$ such that for all $l \ge l_0(\chi)$ and all $s \in \mathbb{C}$ with $\operatorname{Re} s \ge 1 - l^{-25}$ and $|s| \le e^l$, we have $E_\chi(s) \ne 0$ and
$$
\left|\frac{E_\chi'(s)}{E_\chi(s)}\right| \le 2 l^{25}.
$$
*(Uniformity for non-quadratic characters:* Whenever $\chi^2 \ne 1$, the bound holds uniformly for **all** $l \ge \max(10^{10}, \log N)$, with $l_0$ independent of $\chi$ and $N$.)

*Proof.*
*Step 1 ($3$-$4$-$1$ lower bound on $\operatorname{Re} s \ge 1 + \eta$).* Let $l \ge 10^{10}$, $N \le e^l$, $0 < \eta \le 1$, and $s = \sigma + it$ with $\sigma \ge 1 + \eta$ and $|s| \le \frac{3}{2} e^l$. Assume either $\chi^2 \ne 1$ or $|s - 1| \ge 1/l$. Set $s_2 := \sigma + 2it$. Then $|s_2| \le |s| + |t| \le 2|s| \le 3e^l$, and $|s_2 - 1|^2 = |s - 1|^2 + 3t^2 \ge |s - 1|^2$, so $\chi^2 = 1 \implies |s_2 - 1| \ge 1/l$. By IC-0a, $|L(\sigma, 1)|^3 |L(s, \chi)|^4 |L(s_2, \chi^2)| \ge 1$:
- By Proposition 4.1(2) and $\eta \le 1$, $|L(\sigma, 1)| \le 1 + \eta^{-1} \le 2/\eta$.
- For any character $\xi \bmod N$ and any $z$ with $\operatorname{Re} z > 1$ (and $|z - 1| \ge 1/l$ if $\xi = 1$), $|L(z, \xi)| \le 2l |f_\xi(z)|$: this is trivial ($1 \le 2l$) for $\xi \ne 1$, while for $\xi = 1$, $|z/(z-1)| \le 1 + |z - 1|^{-1} \le 1 + l \le 2l$. Applying this to $\chi$ at $s$ gives $|L(s, \chi)| \le 2l |f_\chi(s)|$, and applying it together with Proposition 4.1(3) to $\chi^2$ at $s_2$ gives $|L(s_2, \chi^2)| \le 2l |f_{\chi^2}(s_2)| \le 2l^3$.

Combining these three bounds yields
$$
\eta^3 \le \eta^3 \left(\frac{2}{\eta}\right)^3 (2l |f_\chi(s)|)^4 (2l^3) = 256 l^7 |f_\chi(s)|^4.
$$
Now specialize to $\eta := l^{-25} \le 1$. Since $256 \cdot 12^4 = 5{,}308{,}416 \le 10^{60} \le l^6$ for $l \ge 10^{10}$, we obtain
$$
256 l^7 \left(\frac{12}{l^{22}}\right)^4 = \frac{256 \cdot 12^4}{l^{81}} \le \frac{l^6}{l^{81}} = \frac{1}{l^{75}} = \eta^3 \le 256 l^7 |f_\chi(s)|^4 \implies |f_\chi(s)| \ge \frac{12}{l^{22}}.
$$
Moreover, if $\chi^2 = 1$ and we assume $|f_\chi(z)| \ge 1/l$ for all $|z - 1| \le 1/l$, then for $|s - 1| < 1/l$ we directly have $|f_\chi(s)| \ge 1/l \ge 12/l^{22}$ as well.

*Step 2 (Cauchy shift across $\operatorname{Re} s = 1$).* Assume $l \ge 10^{10}$, $N \le e^l$, and (if $\chi^2 = 1$) $|f_\chi(z)| \ge 1/l$ on $|z - 1| \le 1/l$. Let $\operatorname{Re} s \ge 1 - l^{-25}$ and $|s| \le e^l$. Set $\eta := l^{-25}$ and $v := s + 2\eta$. Every $z \in \overline{B}(s, 2\eta)$ satisfies $\operatorname{Re} z \ge 1 - 3\eta \ge 1 - \frac{1}{2l}$ and $|z| \le e^l + 2\eta \le 2e^l$, so Proposition 4.1(4) gives $|f_\chi'(z)| \le 2l^3$ on $\overline{B}(s, 2\eta)$. By the mean value inequality on the convex ball $\overline{B}(s, 2\eta)$,
$$
|f_\chi(v) - f_\chi(s)| \le 2 l^3 \cdot 2\eta = \frac{4}{l^{22}}.
$$
Since $\operatorname{Re} v \ge 1 + \eta$ and $|v| \le \frac{3}{2} e^l$, Step 1 gives $|f_\chi(v)| \ge \frac{12}{l^{22}}$, hence $|f_\chi(s)| \ge \frac{12 - 4}{l^{22}} = \frac{8}{l^{22}} > 0$ and
$$
\left|\frac{f_\chi'(s)}{f_\chi(s)}\right| \le \frac{2 l^3}{8 l^{-22}} = \frac{l^{25}}{4} \le l^{25}.
$$
Since $E_\chi(s) = u_\chi(s) f_\chi(s)$ with $|s| \ge \operatorname{Re} s \ge 1 - l^{-25} \ge \frac{1}{2}$ giving $|u_\chi'/u_\chi(s)| \le 2 \le l^{25}$, we get $E_\chi(s) \ne 0$ and $|E_\chi'/E_\chi(s)| \le 2 l^{25}$.

*Step 3 (Eliminating the near-$1$ assumption for fixed $\chi$).* Since $E_\chi(1) \ne 0$ (Proposition 2.1(1)) and $f_\chi$ is continuous at $1$ with $|f_\chi(1)| = |E_\chi(1)| > 0$, there exists $r_0 = r_0(\chi) > 0$ such that $|f_\chi(z)| \ge r_0 \ge r$ whenever $|z - 1| \le r$ for all $0 < r \le r_0$. Taking $l_0(\chi) := \max(10^{10}, N, r_0^{-1})$ guarantees $N \le e^l$ and $|f_\chi(z)| \ge 1/l$ on $|z - 1| \le 1/l$ for all $l \ge l_0(\chi)$. $\square$

> **Remark 4.3 (Sufficient Choices vs. Genuine Obstructions in $l \ge 10^{10}$ and $(k, m) = (25, 22)$):** In Proposition 4.1(3), the three-lines constant $2 \cdot 3^{18}(1+l) \approx 7.75\times 10^8(1+l)$ fits under $l^2$ already for $l \ge 10^9$ (while failing at $l = 10^8$), so $l \ge 10^{10}$ is a convenient **sufficient** threshold rather than a sharp obstruction. Likewise, in Theorem 4.2, the condition $4m \ge 3k + 13$ with $m = k - 3$ (yielding $k \ge 25, m \ge 22$) arises *solely* from the optional algebraic shortcut of absorbing the numerical constant $256 \cdot 12^4 = 5{,}308{,}416$ into $l^6$. Keeping the displayed $3$-$4$-$1$ inequality $\eta^3 \le 256 l^7 |f_\chi(s)|^4$ directly without that absorption already supports $\eta = l^{-20}$ for all $l \ge 10^{10}$: indeed $256 l^7 (12 l^{-17})^4 = 5{,}308{,}416\, l^{-61} \le l^{-60} = \eta^3$, giving $|f_\chi| \ge 12 l^{-17}$ on $\operatorname{Re} s \ge 1 + \eta$, shift error $\le 4 l^3 \eta = 4 l^{-17}$, and $|f_\chi'/f_\chi| \le l^{20}/4$. Thus $(k, m) = (25, 22)$ is a clean sufficient choice of the constant-absorption scheme in [2], not a structural lower bound of the $3$-$4$-$1$ method.

### 4.3 Contour-Free Post–Widder Gamma-Mean Tauberian Theorem

**Theorem 4.3 (Contour-Free Post–Widder Tauberian Theorem).** Let $R : [0, \infty) \to \mathbb{R}$ be measurable and $L$-Lipschitz ($L \ge 0$), let $F : \mathbb{C} \to \mathbb{C}$, and suppose that for $\operatorname{Re} s > 2$,
$$
\Phi(s) := \frac{F(s) - F(1)}{s - 1} = \int_0^\infty R(v)\,e^{(1-s)v}\,dv.
$$
Suppose there exist $A > 0$ and $l_0 \ge 2$ such that for every $l \ge l_0$, $F$ is holomorphic and satisfies $|F(s)| \le l^A$ on $\Omega_A(l) := \{\operatorname{Re} s \ge 1 - l^{-A},\, |s| \le e^l\}$. Then for every $B \ge 0$, there exists $u_0$ such that for all $u \ge u_0$,
$$
|R(u)| \le u^{-B}.
$$

*Proof.* For any $u > 0$, $k \in \mathbb{N}$, and $H := (k+1)/u > 1$, differentiating $\Phi(s)$ $k$ times under the integral sign at $s = 1 + H > 2$ gives $\Phi^{(k)}(1+H) = \int_0^\infty (-v)^k R(v) e^{-Hv}\,dv$. Multiply by $\frac{(-H)^k H}{k!}$ to form the normalized Post–Widder coefficient
$$
c_k(H) := \frac{(-H)^k H}{k!}\Phi^{(k)}(1 + H) = \int_0^\infty p_{k,H}(v)\,R(v)\,dv, \qquad p_{k,H}(v) := \frac{H^{k+1}}{k!} v^k e^{-Hv}.
$$
The density $p_{k,H}$ is $\mathrm{Gamma}(k+1, H)$ with total mass $1$, mean $\frac{k+1}{H} = u$, and variance $\frac{k+1}{H^2} = \frac{u^2}{k+1}$.
1. *Gamma smoothing error:* For any $\delta > 0$, AM-GM gives $|v - u| \le \delta + \frac{(v - u)^2}{\delta}$. Since $R$ is $L$-Lipschitz,
   $$
   |c_k(H) - R(u)| \le L\int_0^\infty p_{k,H}(v)|v - u|\,dv \le L\!\left(\delta + \frac{u^2}{(k+1)\delta}\right).
   $$
2. *Pointwise Cauchy bound:* Suppose $1 + 2H + \eta \le e^l$ with $\eta = l^{-A} \le H$, so $\overline{B}(1+H, H+\eta) \subset \Omega_A(l)$. On the boundary circle $|s - (1+H)| = H + \eta$, we have $|s - 1| \ge \eta$ and $|F(s) - F(1)| \le 2 l^A$, so $|\Phi(s)| \le 2 l^A/\eta$. By Cauchy's estimate, $\frac{1}{k!}|\Phi^{(k)}(1+H)| \le \frac{2l^A}{\eta}(H+\eta)^{-k}$, whence
   $$
   |c_k(H)| \le \frac{2l^A H}{\eta}\left(\frac{H}{H+\eta}\right)^k = \frac{2l^A(H+\eta)}{\eta}\left(\frac{H}{H+\eta}\right)^{k+1} \le \frac{4 l^A H}{\eta}\exp\!\left(-\frac{(k+1)\eta}{2H}\right),
   $$
   using $\frac{H}{H+\eta} = (1 + \frac{\eta}{H})^{-1} \le e^{-\eta/(2H)}$ for $0 < \eta/H \le 1$.
3. *Parameter selection:* Choose $k := \lfloor u^{2B+4}\rfloor$, $H := (k+1)/u$, $\delta := u^{-(B+1)}$, $l := (2B+5)\log u$, and $\eta := l^{-A}$. For sufficiently large $u$, $H \in (u^{2B+3}, 2 u^{2B+3}]$, $1 + 2H + \eta \le u^{2B+5} = e^l$, and $l^{2A} \le u$. The Gamma error is $\le 2L u^{-(B+1)}$, while $\frac{(k+1)\eta}{2H} = \frac{u}{2l^A} \ge \frac{\sqrt{u}}{2}$ and $\frac{4 l^A H}{\eta} \le u^{3B+7} \le e^{\sqrt{u}/2}/u^{B+1}$, so $|c_k(H)| \le u^{-(B+1)}$. Therefore $|R(u)| \le (1 + 2L) u^{-(B+1)} \le u^{-B}$. $\square$

> **Remark 4.4 (Gamma Concentration and Sufficient Scaling):** The $\mathrm{Gamma}(k+1, H)$ density has standard deviation $u/\sqrt{k+1}$; driving it below $u^{-(B+1)}$ in the baseline polynomial scheme uses $k + 1 \ge u^{2B+4}$ and hence $e^l \ge 2H \asymp u^{2B+4}$, giving the sufficient choice $l = (2B+5)\log u$. By contrast, continuity/Lipschitz regularity is a genuine structural hypothesis: a discontinuous step function $R(v) = \mathbf{1}_{v \ge u}$ fails uniform Gamma-mean convergence at the jump ($|c_k(H) - R(u)| \to \frac{1}{2}$).

---

## 5. Engine IV: Elementary Totient Bound and Siegel-Zero-Free Prime Existence Modulo $M^k$

This section covers Module 10.

### 5.1 Elementary Totient Lower Bound

**Proposition 5.1 (Totient Bound).** For every integer $n \ge 1$,
$$
n \le \varphi(n)(2\log n + 1).
$$

*Proof.* We first prove by induction on $\#S$ that for any **positive integer** $a \ge 1$ and any finite set $S$ of integers with $p > a$ for all $p \in S$,
$$
\prod_{p \in S}\left(1 - \frac{1}{p}\right) \ge \frac{a}{a + \#S}.
$$
The base case $S = \emptyset$ is trivial. For $S \ne \emptyset$, let $p_0 = \min S$. Since $a$ and $p_0$ are integers with $p_0 > a$, we have $p_0 \ge a + 1$, and every $p \in S' := S \setminus \{p_0\}$ satisfies $p \ge p_0 + 1 > a + 1$. Applying the induction hypothesis to $S'$ with the integer $a + 1$ gives
$$
\prod_{p \in S}\left(1 - \frac{1}{p}\right) \ge \left(1 - \frac{1}{p_0}\right)\frac{a+1}{a + 1 + (\#S - 1)} \ge \frac{a}{a+1}\cdot\frac{a+1}{a + \#S} = \frac{a}{a + \#S},
$$
using $p_0 \ge a + 1 \implies 1 - 1/p_0 \ge a/(a+1)$. Applying this to the set $S$ of prime divisors of $n$ with $a = 1$ yields $\varphi(n)/n = \prod_{p \in S}(1 - 1/p) \ge 1/(1 + \omega(n))$. Since $2^{\omega(n)} \le n$, we have $\omega(n) \le \frac{\log n}{\log 2} \le 2\log n$, giving $n \le \varphi(n)(2\log n + 1)$. $\square$

### 5.2 Hensel Square-Factoring Under $4 \mid M$ and Siegel-Zero-Free Prime Existence

The core obstruction to finding primes $p \equiv 1 \pmod{M^k}$ in short windows $[U, U+W]$ uniformly in $k$ is a potential Siegel zero of a real Dirichlet character $\chi \bmod M^k$. The following algebraic lemma eliminates all new real characters beyond $M^2$.

**Lemma 5.2 (Hensel Square-Factoring Under $4 \mid M$).** Let $M \ge 1$ satisfy $4 \mid M$ (write $M = 4m$) and let $k \ge 2$. Every unit $u \in (\mathbb{Z}/M^k\mathbb{Z})^\times$ with $u \equiv 1 \pmod{M^2}$ is a square in $(\mathbb{Z}/M^k\mathbb{Z})^\times$. Consequently, every quadratic Dirichlet character $\chi$ modulo $M^k$ ($\chi^2 = 1$) factors through $(\mathbb{Z}/M^2\mathbb{Z})^\times$ and has the same regularized $L$-function as a character $\chi_0$ modulo $M^2$.

*Proof.* Write $u = 1 - M^2 t = 1 - 4M m t$ in $\mathbb{Z}/M^k\mathbb{Z}$. Consider $P(c) := c^2 + c + M m t \in (\mathbb{Z}/M^k\mathbb{Z})[c]$. Its constant term $M m t$ is nilpotent (since $M^k = 0$) and $P'(0) = 1$ is a unit. By Hensel's lemma (IC-0c), there exists $c \in \mathbb{Z}/M^k\mathbb{Z}$ with $c^2 + c + M m t = 0$. Then
$$
(1 + 2c)^2 = 1 + 4(c^2 + c) = 1 - 4M m t = u,
$$
and $1 + 2c$ is a unit because $u$ is a unit. If $\chi^2 = 1$, then $\chi(u) = \chi(1 + 2c)^2 = 1$ for every $u \equiv 1 \pmod{M^2}$, so $\chi$ is induced by a character $\chi_0$ modulo $M^2$. Because $M^k$ and $M^2$ have the exact same prime factors, $\chi$ and $\chi_0$ agree on all integers, so $E_\chi = E_{\chi_0}$. $\square$

**Corollary 5.3 (Uniform Zero-Free Disc Around $s = 1$).** Fix $M \ge 1$ with $4 \mid M$ and $A > 0$. There exists $X_0(M, A)$ such that for all $X \ge X_0$, all $k \ge 2$ with $M^k \le X^A$, all $\chi \bmod M^k$, and all $s \in \mathbb{C}$ with $|s - 1| \le X^{-1}$, we have $E_\chi(s) \ne 0$ and $|E_\chi'(s)/E_\chi(s)| \le X$.

*Proof.* For non-quadratic $\chi$ ($\chi^2 \ne 1$), apply Theorem 4.2 with $l := (A + 1)\log X$: since $M^k \le X^A < e^l$ and $X^{-1} < l^{-25}$ for large $X$, we obtain $|E_\chi'/E_\chi(s)| \le 2 l^{25} \le X$ uniformly in $k$. For quadratic $\chi$ ($\chi^2 = 1$), Lemma 5.2 identifies $E_\chi$ with $E_{\chi_0}$ for one of the *finitely many* characters $\chi_0 \bmod M^2$; taking $X_0$ large enough to cover the finite maximum of their thresholds $l_0(\chi_0)$ yields the same bound. $\square$

**Lemma 5.4 (Newman's Quadratic-Shift Circle Identity).** For any $X > 0$, $U \in \mathbb{R}$, and $z \in \mathbb{C}$ with $|z| = 1/X$, define $t(z) := \frac{X^2}{2}(1 + X\operatorname{Re} z)$. Then $t(z) \in [0, X^2]$ and
$$
\operatorname{Re}\!\left(2 - U z - \frac{X}{4}(1 + Xz)^2\right) = 2 - (U + t(z))\operatorname{Re} z.
$$

*Proof.* Write $z = x + iy$ with $x^2 + y^2 = X^{-2}$, so $X^2(x^2 - y^2) = 2 X^2 x^2 - 1$. Then
$$
\operatorname{Re}((1 + Xz)^2) = 1 + 2Xx + X^2(x^2 - y^2) = 2Xx + 2X^2 x^2 = 2Xx(1 + Xx).
$$
Multiplying by $-X/4$ gives $-\frac{X}{4}\operatorname{Re}((1+Xz)^2) = -\frac{X^2}{2}(1 + Xx)x = -t(z)\operatorname{Re} z$. Since $|x| \le |z| = 1/X$, we have $1 + Xx \in [0, 2]$ and hence $t(z) \in [0, X^2]$. $\square$

**Theorem 5.5 (Siegel-Zero-Free Prime Existence Modulo $M^k$).** Fix $M \ge 1$ with $4 \mid M$ and $A \in \mathbb{N}_{>0}$. There exists $W_0(M, A)$ such that for all $W \ge W_0$, all $k \ge 2$, and all $U \in [W, W^A]$ satisfying $M^k \le W^A$, there exists a prime $p \equiv 1 \pmod{M^k}$ with $\log p \in [U, U + W]$.

*Proof.* Set $X := \sqrt{W}$, $q := M^k$, and $b(n) := \mathbf{1}_{n \text{ non-prime}}\,\Lambda(n)$. By IC-0c, $C := \sum_{n=1}^\infty b(n) n^{-3/4} < \infty$. Choose $W_0(M, A)$ large enough that $X \ge \max(200, C, X_0(M, 2A))$ (from Corollary 5.3) and $e^{X/4} > 3 e^2 X^{4A}$. Then $q \le X^{2A}$ and $X^2 \le U \le X^{2A}$. Define $a(n) := \mathbf{1}_{n \equiv 1 \pmod q}\Lambda(n) \ge 0$ and
$$
\widetilde{F}(z) := \frac{1}{\varphi(q)}\left(1 - z\sum_{\chi \bmod q}\frac{E_\chi'(1+z)}{E_\chi(1+z)}\right),
$$
so that $\widetilde{F}(z)/z = \sum_{n=1}^\infty a(n) n^{-1-z}$ for $\operatorname{Re} z > 0$, $\widetilde{F}$ is holomorphic on $|z| \le 1/X$ with $\widetilde{F}(0) = 1/\varphi(q)$, and $|\widetilde{F}(z)| \le \frac{1}{\varphi(q)}(1 + \varphi(q)\cdot \frac{1}{X}\cdot X) \le 2$ on $|z| \le 1/X$ by Corollary 5.3. In particular, at $z = U^{-1} \le X^{-1}$,
$$
\sum_{n=1}^\infty a(n) n^{-1 - U^{-1}} = U\,\widetilde{F}(U^{-1}) \le 2U, \qquad\text{so}\qquad \sum_{n=1}^\infty \bigl(a(n) n^{-1-U^{-1}} + b(n) n^{-3/4}\bigr) \le 2U + C \le 3U.
$$

Suppose for contradiction that no prime $p \equiv 1 \pmod q$ satisfies $\log p \in [U, U + X^2]$; then $a(n) \le b(n)$ whenever $\log n \in [U, U + X^2]$. Let $P(z) := \sum_{n < \lceil e^U \rceil} a(n) n^{-1-z}$, and define the holomorphic function on $|z| \le 1/X$:
$$
G(z) := \bigl(\widetilde{F}(z) - z P(z)\bigr)\exp\!\left(U z + \frac{X}{4}(1 + Xz)^2 - 2\right).
$$
Then $|G(0)| = \frac{e^{X/4 - 2}}{\varphi(q)}$. On the circle $|z| = 1/X$, set $E := \operatorname{Re}\!\left(2 - Uz - \frac{X}{4}(1+Xz)^2\right)$; by Lemma 5.4, $E = 2 - (U + t)\operatorname{Re} z$ for $t = t(z) \in [0, X^2]$. Since $t \le X^2 \le U$ and $|z| = X^{-1} \le \frac{1}{200}$, we claim $|\widetilde{F}(z) - z P(z)| \le 3U e^E$ (i.e., $|G(z)| \le 3U$):
- *Case 1 ($\operatorname{Re} z \le U^{-1}$):* Here $U\operatorname{Re} z \le 1$ and $t\operatorname{Re} z \le t/U \le 1$, so $E = 2 - (U + t)\operatorname{Re} z \ge 0$. For every $n < \lceil e^U \rceil$ we have $\log n \le U$, hence $(\log n)(U^{-1} - \operatorname{Re} z) \le U(U^{-1} - \operatorname{Re} z) = 1 - U\operatorname{Re} z \le 2 - (U+t)\operatorname{Re} z = E$ (as $t\operatorname{Re} z \le 1$). Thus $|a(n) n^{-1-z}| \le e^E a(n) n^{-1 - U^{-1}}$, giving $|P(z)| \le 3U e^E$, and therefore
  $$
  |\widetilde{F}(z) - z P(z)| \le 2 + \frac{1}{200}\cdot 3U e^E \le 3U e^E,
  $$
  since $e^E \ge 1$ and $U \ge X^2 \ge 40{,}000$.
- *Case 2 ($\operatorname{Re} z > U^{-1}$):* Here $\widetilde{F}(z) - z P(z) = z \sum_{n \ge \lceil e^U \rceil} a(n) n^{-1-z}$ with $|z| \le 1$. For each $n \ge \lceil e^U \rceil$, we have $\log n \ge U$:
  - If $\log n \in [U, U + X^2]$, then $a(n) \le b(n)$ and $t\operatorname{Re} z \le U/200$, so $(\log n)(-\frac{1}{4} - \operatorname{Re} z) \le U(-\frac{1}{4} - \operatorname{Re} z) \le 2 - (U+t)\operatorname{Re} z = E$, giving $|a(n) n^{-1-z}| \le e^E b(n) n^{-3/4}$.
  - If $\log n > U + X^2 \ge U + t$, then since $U^{-1} - \operatorname{Re} z < 0$, $(\log n)(U^{-1} - \operatorname{Re} z) \le (U + t)(U^{-1} - \operatorname{Re} z) = 1 + \frac{t}{U} - (U+t)\operatorname{Re} z \le 2 - (U+t)\operatorname{Re} z = E$, giving $|a(n) n^{-1-z}| \le e^E a(n) n^{-1 - U^{-1}}$.
  Summing over $n \ge \lceil e^U \rceil$ yields $|\widetilde{F}(z)/z - P(z)| \le 3U e^E$ and hence $|\widetilde{F}(z) - z P(z)| \le 3U e^E$.

By the maximum-modulus principle on $|z| \le 1/X$, $\frac{e^{X/4 - 2}}{\varphi(q)} = |G(0)| \le 3U$, whence $e^{X/4} \le 3 e^2 U \varphi(q) \le 3 e^2 X^{4A}$, contradicting the choice of $W_0$. $\square$

> **Remark 5.6 (Genuine Obstruction at $4 \nmid M$ in Lemma 5.2):** Solving $(1+2c)^2 = 1 + 4(c^2+c) = 1 - M^2 t$ by Hensel lifting requires dividing $M^2 t$ by $4$ while keeping the quotient nilpotent modulo $M^k$, which holds precisely when $4 \mid M$ ($M = 4m \implies M^2 t/4 = M m t$ is nilpotent). When $4 \nmid M$ (e.g., $M = 2, k = 3$), Lemma 5.2 genuinely fails: $u = 5 \equiv 1 \pmod{2^2}$ is *not* a square modulo $8$ (the squares in $(\mathbb{Z}/8\mathbb{Z})^\times$ are $\{1\}$ only), and the real character $\chi_8(n) = (-1)^{(n^2-1)/8}$ modulo $8$ does *not* factor through $M^2 = 4$.

---

## 6. Original Quantitative Sharpenings (Demarcated Novel Contributions)

The theorems in this section are original quantitative refinements of the elementary mechanisms in `lsernau/grh-lean` (`72fead10` [2]), absent from both [2] and Baiying Liu's exposition (`arXiv:2611.38136v1` [1]). Both operate strictly within Input Contract IC-0 (§1.2).

### 6.1 Theorem IX-C.1: $9\times$ Sharpening of Large-Sieve-Free Folded-Theta Zero Density and Minimization of the Three-Term Majorant Functional

In Theorem 3.6(1) (matching [2]), the folded-theta zero-density saving exponent at $\sigma = \frac{1}{2} + 9\delta$ is $\frac{\delta}{2} = \frac{1}{18}(\sigma - \frac{1}{2})$. Without introducing Heath-Brown's quadratic large sieve [4] (which already yields the stronger fixed-box density exponent $3(1-\sigma)/(2-\sigma)$ in rStation Paper 215 v2 §3 [9]), we show using *only* folded Gaussian theta series, Pólya–Vinogradov, Minkowski's $L^2$ integral inequality, Cauchy–Schwarz, and Hadamard's three-lines theorem that this elementary saving improves by an exact factor of **$9\times$** to $X^{\frac{5}{4} - \frac{\sigma}{2} + \varepsilon}$, and we determine the exact infimum and closed-form slacks of the explicitly displayed three-term majorant exponent functional $E(\sigma; \sigma_L, \sigma_R, \theta)$.

**Theorem IX-C.1 (Sharpened Large-Sieve-Free Folded-Theta Zero Density & Majorant-Functional Minimum).**
Let $\psi$ be a primitive Dirichlet character of conductor $M$, $H > 0$, $\sigma \in (\frac{1}{2}, 1)$, and $\varepsilon > 0$ (both parts extend trivially to $\sigma = 1$, where $L(1+it, \psi\chi_d) \ne 0$).

**(a) ($9\times$ Sharpened Elementary Zero-Density Bound).** Using only folded Gaussian theta series (Theorem 3.3), Pólya–Vinogradov (Theorem 3.1), Minkowski's $L^2$ integral inequality, Cauchy–Schwarz, and Hadamard's three-lines theorem across $[\frac{1}{2}, \sigma_R]$ with $\sigma_R := 1 + \varepsilon^{-1}$, the count of bad primes
$$
N_{\psi, H}(\sigma; X) := \#\bigl\{d \le X \text{ prime},\, d \equiv 7 \pmod 8,\, \gcd(d, M) = 1 : \exists s \in [\sigma, 1]\times[-H, H],\, L(s, \psi\chi_d) = 0\bigr\}
$$
satisfies
$$
N_{\psi, H}(\sigma; X) \ll_{\varepsilon, H, M} X^{\frac{5}{4} - \frac{\sigma}{2} + \varepsilon} = X^{1 - \frac{1}{2}(\sigma - 1/2) + \varepsilon}.
$$
The $9\times$ improvement over $\frac{1}{18}(\sigma - \frac{1}{2})$ factors into three exact multiplicative gains:
1. Shifting the right vertical line $\sigma_R = 2 \to 1 + \varepsilon^{-1}$: $\frac{3}{2}\times$ ($\frac{\sigma_R - 1}{\sigma_R - \sigma}: \frac{2}{3} \to 1 - O(\varepsilon)$);
2. Direct product detection $|\Psi(\frac{1}{2}+it)| \le 2\widetilde{J}_1 J_2 + G^2$ with exact Hadamard balance $M_L \gg M_R^{-w/(1-w)}$ vs. uniform threshold $J \le T^{2\delta}$ at $w \ge 6\delta$: $3\times$;
3. Minkowski $L^2$ + Cauchy–Schwarz $\sum \widetilde{J}_1 J_2 \ll_\eta T^{2 + 2\eta}$ vs. $L^2 \to L^1$ drop + Markov on $J$: $2\times$.
Total gain: $\frac{3}{2} \times 3 \times 2 = 9\times$.

**(b) (Exact Minimization of the Three-Term Majorant Exponent Functional).** Consider the explicitly defined three-parameter majorant exponent functional on $(\sigma_L, \sigma_R, \theta) \in (0, \sigma) \times (1, \infty) \times (0, \infty)$ (corresponding to left vertical line $\sigma_L > 0$, right vertical line $\sigma_R > 1$, and mollifier cutoff $U = X^\theta$ on dyadic shells $d \in (X/2, X]$ under the Proposition 3.5 diagonal/off-diagonal majorants):
$$
e_1(\sigma_L) := \max\!\left(\frac{1}{2},\, 1 - \sigma_L\right), \qquad e_2(\sigma_L, \theta) := \begin{cases} \max(\frac{1}{2}, \theta) + \theta(\frac{1}{2} - \sigma_L), & \sigma_L \le \frac{1}{2}, \\ \max\!\left(\frac{1}{2},\, \theta(\frac{3}{2} - \sigma_L)\right), & \sigma_L > \frac{1}{2}, \end{cases}
$$
and $g(\sigma; \sigma_L, \sigma_R, \theta) := \theta\frac{\sigma_R - 1}{\sigma_R - \sigma}(\sigma - \sigma_L)$, with total majorant exponent
$$
E(\sigma; \sigma_L, \sigma_R, \theta) := e_1(\sigma_L) + e_2(\sigma_L, \theta) - \theta\,\frac{\sigma_R - 1}{\sigma_R - \sigma}(\sigma - \sigma_L).
$$
Then:
1. For every $\sigma \in (\frac{1}{2}, 1)$, $\inf_{(\sigma_L, \sigma_R, \theta)} E(\sigma; \sigma_L, \sigma_R, \theta) = \frac{5}{4} - \frac{\sigma}{2}$, with strict inequality $E > \frac{5}{4} - \frac{\sigma}{2}$ at every finite point and unique minimizing limit $(\sigma_L, \theta, \sigma_R) \to (\frac{1}{2}, \frac{1}{2}, \infty)$.
2. On the $\sigma_R \to \infty$ envelope $E_\infty(\sigma; \sigma_L, \theta) := e_1(\sigma_L) + e_2(\sigma_L, \theta) - \theta(\sigma - \sigma_L)$, the exact closed-form slack above $\frac{5}{4} - \frac{\sigma}{2}$ is:
   $$
   \min_{\theta > 0} E_\infty(\sigma; \sigma_L, \theta) - \left(\frac{5}{4} - \frac{\sigma}{2}\right) = \begin{cases} \frac{1}{2} - \sigma_L & \text{for } \sigma_L \in (0, \frac{1}{2}] \text{ (uniquely at } \theta = \frac{1}{2}\text{)}, \\ \dfrac{(3 - 2\sigma)(\sigma_L - \frac{1}{2})}{2(3 - 2\sigma_L)} & \text{for } \sigma_L \in (\frac{1}{2}, \sigma) \text{ (uniquely at } \theta = \dfrac{1}{3 - 2\sigma_L}\text{)}. \end{cases}
   $$
3. At $\sigma = 1$, $\frac{\sigma_R - 1}{\sigma_R - \sigma} \equiv 1$ for all $\sigma_R > 1$, so the infimum $\frac{3}{4}$ is attained at $(\sigma_L, \theta) = (\frac{1}{2}, \frac{1}{2})$ for every $\sigma_R > 1$.

*Scope Remark on Part (b):* Part (b) optimizes the specific majorant functional $E$ produced by combining Proposition 3.5's diagonal/off-diagonal upper bounds with Hadamard three-lines; it is **not** an unconditional lower bound over all possible folded-theta estimates. For instance, on $\frac{1}{2} < \sigma_L < 1$, the elementary pointwise bound $|\theta_{j,\mu\chi}(u)| \ll u^{-1/2}$ directly yields $(\sum_d J_2(d)^2)^{1/2} \ll X^{1/2 + \theta(1 - \sigma_L)}$, which gives exponent $1$ at $(\sigma_L, \theta) = (\frac{3}{4}, 2)$ compared to $e_2(\frac{3}{4}, 2) = \frac{3}{2}$. Thus Part (b) characterizes the exact optimum within the Proposition 3.5 majorant scheme, not a barrier against sharper theta-moment bounds or large-sieve methods [9].

*Proof.*
**(a)** Cover $d \le X$ by $O(\log X)$ dyadic shells $d \in (Y/2, Y]$ ($Y \le X$) and set $T := \sqrt{MY}$, $j := 1 - j_\psi$, $\eta > 0$ small, and $\sigma_R := 1 + \varepsilon^{-1}$ (without loss of generality $\varepsilon \in (0, 1)$). For each primitive $\chi = \psi\chi_d$ of conductor $q = Md \le T^2$, define the separate tail integrals
$$
\widetilde{J}_1(\chi) := \int_{q^{-1/2}}^\infty |\theta_{j,\chi}(u)|\,\frac{du}{u}, \qquad J_2(\chi, T) := \int_{1/T}^\infty |\theta_{j,\mu\chi}(u)|\,\frac{du}{u}.
$$
Consider $\Psi(z) := \Gamma_j(z) L(z, \chi)\mathcal{M}_j(\chi, T, z) - \Gamma_j(z)^2$ on the strip $\frac{1}{2} \le \operatorname{Re} z \le \sigma_R$:
- On $\operatorname{Re} z = \frac{1}{2}$: Theorem 3.3(3) gives $|\Gamma_j(z) L(z, \chi)| \le 2\widetilde{J}_1(\chi)$ and $|\mathcal{M}_j(\chi, T, z)| \le J_2(\chi, T)$, so $|\Psi(z)| \le 2\widetilde{J}_1(\chi) J_2(\chi, T) + G_{\sigma_R}^2 =: M_L(\chi)$.
- On $\operatorname{Re} z = \sigma_R > 1$: $|\Gamma_j(z) L(z, \chi)| \le C(\sigma_R)$ and
  $$
  \left|\frac{\Gamma_j(z)}{L(z, \chi)} - \mathcal{M}_j(\chi, T, z)\right| \le \int_0^{1/T} 3 u^{\sigma_R - 2}\,du = \frac{3}{\sigma_R - 1} T^{1 - \sigma_R},
  $$
  so $|\Psi(z)| \le C_R T^{1 - \sigma_R} =: M_R$.
- At a zero $s$ with $\operatorname{Re} s \ge \sigma$ and $|\operatorname{Im} s| \le H$, Hadamard's three-lines theorem with $w = \frac{\operatorname{Re} s - 1/2}{\sigma_R - 1/2} \ge \frac{\sigma - 1/2}{\sigma_R - 1/2}$ gives
  $$
  c_0(j, H) \le |\Gamma_j(s)|^2 = |\Psi(s)| \le M_L(\chi)^{1-w} M_R^w \implies M_L(\chi) \ge c_1\,T^{(\sigma_R - 1)\frac{w}{1-w}}.
  $$
  Note that $\frac{w}{1-w} = \frac{\operatorname{Re} s - 1/2}{\sigma_R - \operatorname{Re} s} \ge \frac{\sigma - 1/2}{\sigma_R - \sigma}$, so $M_L(\chi) \ge c_1\,T^{\frac{\sigma_R - 1}{\sigma_R - \sigma}(\sigma - 1/2)}$. For large $T$, the constant $G_{\sigma_R}^2$ is negligible compared to $M_L(\chi)$, forcing $\widetilde{J}_1(\chi) J_2(\chi, T) \ge c_2\,T^{\frac{\sigma_R - 1}{\sigma_R - \sigma}(\sigma - 1/2)}$.

Now bound $\sum_{d \in (Y/2, Y]} \widetilde{J}_1(\psi\chi_d) J_2(\psi\chi_d, T)$ directly in $L^2$: by Cauchy–Schwarz in $d$ and Minkowski's integral inequality in $u$,
$$
\left(\sum_{d \in (Y/2, Y]} J_2(\psi\chi_d, T)^2\right)^{1/2} \le \int_{1/T}^\infty \left(\sum_{d \le T^2} |\theta_{j,\mu\psi\chi_d}(u)|^2\right)^{1/2} \frac{du}{u} \le \sqrt{C_\eta}\,T \int_{1/T}^\infty u^{-\eta - 1}\,du = \frac{\sqrt{C_\eta}}{\eta} T^{1 + \eta},
$$
by Proposition 3.5 (with $\delta = \eta$), and identically $\left(\sum_{d \in (Y/2, Y]} \widetilde{J}_1(\psi\chi_d)^2\right)^{1/2} \le \frac{\sqrt{C_\eta}}{\eta} T^{1+\eta}$ since $q^{-1/2} \ge 1/T$. Hence Cauchy–Schwarz over $d$ gives
$$
\sum_{d \in (Y/2, Y]} \widetilde{J}_1(\psi\chi_d) J_2(\psi\chi_d, T) \ll_\eta T^{2 + 2\eta}.
$$
Markov's inequality bounds the number of bad primes in $(Y/2, Y]$ by
$$
\ll_{\varepsilon, \eta, H, M} T^{2 + 2\eta - \frac{\sigma_R - 1}{\sigma_R - \sigma}(\sigma - 1/2)} \ll Y^{1 + \eta - \frac{1}{2}\frac{\sigma_R - 1}{\sigma_R - \sigma}(\sigma - 1/2)}.
$$
Since $\frac{\sigma_R - 1}{\sigma_R - \sigma} = \frac{1}{1 + \varepsilon(1 - \sigma)} \ge 1 - \varepsilon(1 - \sigma)$, choosing $\eta = \varepsilon/4$ yields $O_{\varepsilon, H, M}(X^{\frac{5}{4} - \frac{\sigma}{2} + \varepsilon})$.

**(b)** For general $(\sigma_L, \sigma_R, \theta) \in (0, \sigma) \times (1, \infty) \times (0, \infty)$ with cutoff $U = X^\theta$ on the dyadic shell $d \in (X/2, X]$ ($q \asymp X$):
- *Exponent $e_1(\sigma_L)$:* Splitting $\int_0^\infty |\theta_{j,\chi}(u)| u^{\sigma_L - 1/2}\frac{du}{u}$ at $q^{-1/2}$ and reflecting $(0, q^{-1/2})$ via $|\theta_{j,\chi}((qu)^{-1})| = |\theta_{j,\chi}(u)|$ produces two integrals over $[q^{-1/2}, \infty)$ with weights $u^{\sigma_L - 1/2}$ and $q^{1/2 - \sigma_L} u^{1/2 - \sigma_L}$. Applying Minkowski's inequality and Proposition 3.5 (diagonal $X^{1/2}$, off-diagonal $u^{-1} \le q^{1/2} \asymp X^{1/2}$) yields $L^2$-norm exponents $\max(\frac{1}{2}, \frac{3}{4} - \frac{\sigma_L}{2})$ and $\max(1 - \sigma_L, \frac{3}{4} - \frac{\sigma_L}{2})$, whose maximum is $e_1(\sigma_L) = \max(\frac{1}{2}, 1 - \sigma_L)$.
- *Exponent $e_2(\sigma_L, \theta)$:* On $[X^{-\theta}, \infty)$ with weight $u^{\sigma_L - 1/2}$, the diagonal $L^2$ contribution scales as $X^{1/2}\int_{X^{-\theta}}^1 u^{\sigma_L - 3/2}\,du \asymp X^{\frac{1}{2} + \theta(\frac{1}{2} - \sigma_L)_+}$, while the off-diagonal Pólya–Vinogradov contribution scales as $\int_{X^{-\theta}}^1 u^{\sigma_L - 5/2}\,du \asymp X^{\theta(\frac{3}{2} - \sigma_L)_+}$ (valid for $\sigma_L < \frac{3}{2}$, which includes $(0, \sigma)$). Taking the maximum yields $e_2(\sigma_L, \theta)$.
- *Hadamard gain:* On $\operatorname{Re} z = \sigma_R$, the truncation tail is $O(X^{-\theta(\sigma_R - 1)})$, so Hadamard three-lines between $\sigma_L$ and $\sigma_R$ gives $M_L \gg X^{\theta\frac{\sigma_R - 1}{\sigma_R - \sigma}(\sigma - \sigma_L)}$.
- *Exact minimization:* Since $\frac{\sigma_R - 1}{\sigma_R - \sigma} < 1$ for $\sigma < 1$ and strictly increases to $1$ as $\sigma_R \to \infty$, we have $E(\sigma; \sigma_L, \sigma_R, \theta) > E_\infty(\sigma; \sigma_L, \theta)$ at every finite point. Fix $\sigma_L \in (0, \sigma)$:
  1. If $\sigma_L \in (0, \frac{1}{2}]$: $e_1 = 1 - \sigma_L$ and $E_\infty$ is piecewise linear in $\theta$ with slope $(\frac{1}{2} - \sigma_L) - (\sigma - \sigma_L) = \frac{1}{2} - \sigma < 0$ on $(0, \frac{1}{2})$ and slope $1 + (\frac{1}{2} - \sigma_L) - (\sigma - \sigma_L) = \frac{3}{2} - \sigma > 0$ on $(\frac{1}{2}, \infty)$. Hence $\theta = \frac{1}{2}$ is the unique minimizer, giving
     $$
     \min_{\theta > 0} E_\infty = (1 - \sigma_L) + \frac{1}{2} + \frac{1}{2}\!\left(\frac{1}{2} - \sigma_L\right) - \frac{1}{2}(\sigma - \sigma_L) = \left(\frac{5}{4} - \frac{\sigma}{2}\right) + \left(\frac{1}{2} - \sigma_L\right).
     $$
  2. If $\sigma_L \in (\frac{1}{2}, \sigma)$: $e_1 = \frac{1}{2}$ and $E_\infty$ is piecewise linear in $\theta$ with slope $-(\sigma - \sigma_L) < 0$ for $\theta < \frac{1}{3 - 2\sigma_L}$ and slope $(\frac{3}{2} - \sigma_L) - (\sigma - \sigma_L) = \frac{3}{2} - \sigma > 0$ for $\theta > \frac{1}{3 - 2\sigma_L}$. Hence $\theta_* = \frac{1}{3 - 2\sigma_L}$ is the unique minimizer, giving
     $$
     \min_{\theta > 0} E_\infty = 1 - \frac{\sigma - \sigma_L}{3 - 2\sigma_L} = \left(\frac{5}{4} - \frac{\sigma}{2}\right) + \frac{(3 - 2\sigma)(\sigma_L - \frac{1}{2})}{2(3 - 2\sigma_L)}.
     $$
  Both slacks are strictly positive for $\sigma_L \ne \frac{1}{2}$ and vanish uniquely at $\sigma_L = \frac{1}{2}$, $\theta = \frac{1}{2}$. Part (3) is immediate since $\frac{\sigma_R - 1}{\sigma_R - 1} = 1$. $\square$

### 6.2 Theorem IX-C.2: Circular $L^1$ / Gauss-AGM Cauchy-Integral Sharpening and Exact Stretched-Exponential Rates for the Post–Widder Tauberian Theorem

Theorem 4.3 proves only super-polynomial decay $|R(u)| \le u^{-B}$ because of three coarsenings: (i) bounding $|(F(s)-F(1))/(s-1)| \le 2M/\eta$ pointwise on $|s - (1+H)| = H + \eta$ introduces an exponentially large prefactor $4H/\eta$; (ii) replacing $H/(H+\eta)$ by $\exp(-\eta/(2H))$ discards half the exponential decay rate; and (iii) setting $l = (2B+5)\log u$ caps the radius polynomially. We eliminate all three coarsenings and determine the exact rate hierarchy of single-term Post–Widder disc functionals.

**Theorem IX-C.2 (Circular $L^1$ / AGM Cauchy Bound, Exact Gamma MAD, Stretched-Exponential Post–Widder Theorem, and Rate Hierarchy).**

**(Part I — Residue Cancellation and Exact Circular $L^1$ / AGM Cauchy Bound).** Let $H > 0$, $\eta > 0$, $M \ge 0$, and $k \in \mathbb{N}$. Suppose $F$ is continuous on $\overline{B}(1+H, H+\eta)$ and holomorphic on $B(1+H, H+\eta)$ with $|F(s)| \le M$. Set $z_0 := -\frac{H}{H+\eta} \in (-1, 0)$ and $g(z) := F(1+H+(H+\eta)z) = \sum_{n=0}^\infty a_n z^n$. Then:
1. *(Exact Taylor-tail identity & $F(1)$-cancellation):* With $\Phi(s) = (F(s)-F(1))/(s-1)$,
   $$
   c_k(H) := \frac{(-H)^k H}{k!}\Phi^{(k)}(1+H) = -\sum_{n=k+1}^\infty a_n z_0^n = -\frac{z_0^{k+1}}{2\pi}\int_{-\pi}^{\pi} F\!\left(1+H+(H+\eta)e^{i\phi}\right)\frac{e^{-i(k+1)\phi}}{1 - z_0 e^{-i\phi}}\,d\phi.
   $$
   Hence $F(1)$ drops out identically and $|c_k(H)| \le M \left(\frac{H}{H+\eta}\right)^{k+1} I(H, \eta)$, where
   $$
   I(H, \eta) := \frac{1}{2\pi}\int_{-\pi}^{\pi} \frac{H+\eta}{|H + (H+\eta)e^{i\phi}|}\,d\phi.
   $$
2. *(Exact Gauss AGM & elliptic-integral representation):* For all $H > 0$ and $\eta > 0$,
   $$
   I(H, \eta) = \frac{2(H+\eta)}{\pi(2H+\eta)}\,K\!\left(\frac{4H(H+\eta)}{(2H+\eta)^2}\right) = \frac{H+\eta}{\operatorname{AGM}(2H+\eta,\, \eta)},
   $$
   where $K(m) = \int_0^{\pi/2}(1 - m\sin^2 u)^{-1/2}\,du$ and $\operatorname{AGM}$ is Gauss's arithmetic–geometric mean.
3. *(All-parameters elementary two-sided bound):* For all $H > 0$ and $\eta > 0$,
   $$
   U(H, \eta) - \frac{\eta}{2\pi H} \;\le\; I(H, \eta) \;<\; U(H, \eta), \qquad U(H, \eta) := \frac{1}{\pi}\sqrt{1 + \frac{\eta}{H}}\,\log\!\left(\frac{2(\sqrt{H+\eta}+\sqrt{H})^2}{\eta}\right).
   $$
   In particular, $I(H, \eta) = \frac{1}{\pi}\log\frac{8H}{\eta} + O\!\left(\frac{\eta}{H}\log\frac{H}{\eta}\right)$ as $\eta/H \to 0^+$, replacing the $O(H/\eta)$ pointwise prefactor by $O(\log(H/\eta))$.

**(Part II — Exact Gamma Mean Absolute Deviation).** For every $L \ge 0$, $u > 0$, $k \in \mathbb{N}$, and $H = (k+1)/u > 1$, over all $L$-Lipschitz functions $R : [0, \infty) \to \mathbb{R}$,
$$
\sup_{\|R\|_{\mathrm{Lip}} \le L}\left|\int_0^\infty p_{k,H}(v)(R(v) - R(u))\,dv\right| = L\cdot\frac{2(k+1)^{k+1} e^{-(k+1)}}{k!\,H} < L\sqrt{\frac{2}{\pi}}\sqrt{\frac{u}{H}},
$$
attained on the class of $L$-Lipschitz functions by $R(v) = L|v - u|$ (without asserting analytic continuation of its Laplace transform), with ratio tending to $1$ as $k \to \infty$ (improving the AM-GM constant $2L\sqrt{u/H}$ by $\sqrt{2\pi} \approx 2.5066\times$).

**(Part III — Explicit Stretched-Exponential Post–Widder Tauberian Theorem).** Under the exact hypotheses of Theorem 4.3 ($A > 0$, $l_0 \ge 2$, $L \ge 0$), define
$$
l_1(u) := (2u)^{\frac{1}{A+1}}, \qquad l(u) := l_1(u) - \frac{1}{A+1}\log u, \qquad \eta(u) := l(u)^{-A}.
$$
For every $u \ge 1$ with $l(u) \ge \max(l_0, 4)$, setting $k := \lfloor u(e^{l(u)} - 1 - \eta(u))/2\rfloor - 1$ and $H := (k+1)/u$ yields $H > 1$, $\overline{B}(1+H, H+\eta(u)) \subset \Omega_A(l(u))$, and
$$
|R(u)| \le \left(L\sqrt{\frac{4}{\pi(1 - 4e^{-l(u)})}} + \frac{2}{\pi}\sqrt{1 + \frac{\eta(u)}{H}}\!\left(1 + \frac{A\log l(u) + \log 4}{l(u)}\right)\exp\!\left(\frac{u\,\eta(u)^2}{2H}\right)\right) u^{\frac{A+2}{2(A+1)}}\exp\!\left(-2^{-\frac{A}{A+1}} u^{\frac{1}{A+1}}\right).
$$
As $u \to \infty$, $|R(u)| \le \left(\frac{2}{\sqrt{\pi}} L + \frac{2}{\pi} + o(1)\right) u^{\frac{A+2}{2(A+1)}} \exp\!\left(-2^{-\frac{A}{A+1}} u^{\frac{1}{A+1}}\right)$. *(Contextual note: Debruyne [8, Theorem 1.3 & Appendix A] establishes stretched-exponential decay for logarithmic continuation regions via quantified Ingham–Karamata contour methods; Part III supplies a completely contour-free Post–Widder proof with explicit non-asymptotic constants under the exact hypotheses of [2].)*

**(Part IV — Exact Two-Sided Rate Hierarchy for the Three Displayed Disc Functionals).** For $A > 0$, $L > 0$, and $u \ge 1$, let $\mathcal{D}_A(u) := \{(l, k, H) : l \ge l_0,\, k \in \mathbb{N},\, H = \frac{k+1}{u} > 1,\, 1 + 2H + l^{-A} \le e^l\}$, and consider the three explicitly displayed single-term Post–Widder disc upper-bound functionals:
$$
\begin{aligned}
\mathcal{E}_{\mathrm{Lean}}(l, H; u) &:= 2L\sqrt{\frac{u}{H}} + 4 l^{2A} H \exp\!\left(-\frac{u}{2 l^A}\right), \\
\mathcal{E}_{\mathrm{pt}}(l, H; u) &:= L\sqrt{\frac{2}{\pi}}\sqrt{\frac{u}{H}} + 2 l^{2A}(H + l^{-A})\left(\frac{H}{H+l^{-A}}\right)^{uH}, \\
\mathcal{E}_{\mathrm{circ}}(l, H; u) &:= L\sqrt{\frac{2}{\pi}}\sqrt{\frac{u}{H}} + l^A I(H, l^{-A})\left(\frac{H}{H+l^{-A}}\right)^{uH}.
\end{aligned}
$$
Then for every $A > 0$ and $L > 0$, the exact asymptotic decay rates $\alpha_\bullet(A) := \lim_{u \to \infty} \frac{-\log \inf_{\mathcal{D}_A(u)} \mathcal{E}_\bullet(l, H; u)}{u^{1/(A+1)}}$ exist and satisfy the strict hierarchy
$$
\alpha_{\mathrm{Lean}}(A) = \frac{1}{2}\!\left(\frac{1}{3}\right)^{\frac{1}{A+1}} \;<\; \alpha_{\mathrm{pt}}(A) = \frac{1}{2}\!\left(\frac{2}{3}\right)^{\frac{1}{A+1}} \;<\; \alpha_{\mathrm{circ}}(A) = 2^{-\frac{A}{A+1}}.
$$
Thus circular $L^1$ integration improves the exact optimal decay constant of these single-term Post–Widder disc functionals by $3^{\frac{1}{A+1}}\times$ over sharp pointwise Cauchy and by $6^{\frac{1}{A+1}}\times$ over Lean's pointwise functional ($1.7321\times$ / $2.4495\times$ at $A = 1$; $1.0415\times$ / $1.0686\times$ at $A = 26$). *(Note: Part IV characterizes the exact optima of the three displayed upper-bound functionals $\mathcal{E}_{\mathrm{Lean}}, \mathcal{E}_{\mathrm{pt}}, \mathcal{E}_{\mathrm{circ}}$, not a general impossibility bound over all admissible $(R, F)$ pairs or contour-shifting Tauberian methods such as Perron/Ingham–Karamata [8].)*

*Proof.*
*(Part I)* Under $s(z) = 1 + H + (H+\eta)z$, we have $s(z_0) = 1$ and
$$
\Phi(s(z)) = \frac{g(z) - g(z_0)}{(H+\eta)(z - z_0)} = \frac{1}{H+\eta}\sum_{j=0}^\infty\left(\sum_{n=j+1}^\infty a_n z_0^{n-1-j}\right) z^j.
$$
Reading the $k$-th Taylor coefficient at $z = 0$ and multiplying by $(-H)^k H = -(H+\eta)^{k+1} z_0^{k+1}$ gives $c_k(H) = -\sum_{n=k+1}^\infty a_n z_0^n$. Substituting $a_n = \frac{1}{2\pi}\int_{-\pi}^\pi g(\rho e^{i\phi})\rho^{-n} e^{-in\phi}\,d\phi$ for $\rho \in (|z_0|, 1)$, summing the geometric series, and letting $\rho \uparrow 1$ by uniform continuity on $\overline{\mathbb{D}}$ yields the circular integral representation and $|c_k(H)| \le M(H/(H+\eta))^{k+1} I(H, \eta)$.

Substituting $\phi = \pi - 2t$ ($t \in [0, \pi/2]$) and $B := 2\sqrt{H(H+\eta)}$ gives $|H + (H+\eta)e^{i(\pi-2t)}|^2 = \eta^2 + B^2\sin^2 t$, so
$$
I(H, \eta) = \frac{2(H+\eta)}{\pi}\int_0^{\pi/2}\frac{dt}{\sqrt{\eta^2 + B^2\sin^2 t}} = \frac{2(H+\eta)}{\pi(2H+\eta)} K(m) = \frac{H+\eta}{\operatorname{AGM}(2H+\eta, \eta)},
$$
where $m = B^2/(2H+\eta)^2$ and we used $t = \frac{\pi}{2} - u$ and Gauss's AGM identity $K(1 - (k')^2) = \frac{\pi}{2\operatorname{AGM}(1, k')}$. Splitting $1 = \cos t + (1 - \cos t)$ evaluates the first integral exactly:
$$
\int_0^{\pi/2}\frac{\cos t\,dt}{\sqrt{\eta^2 + B^2\sin^2 t}} = \frac{1}{B}\operatorname{arcsinh}\!\left(\frac{B}{\eta}\right) = \frac{1}{B}\log\!\left(\frac{(\sqrt{H+\eta}+\sqrt{H})^2}{\eta}\right).
$$
For the second integral, $\int_0^{\pi/2}\frac{1-\cos t}{\sin t}\,dt = \log 2$ and $\sqrt{\eta^2 + B^2\sin^2 t} > B\sin t$ give the strict upper bound $\frac{\log 2}{B}$, while $1 - (1 + x^2)^{-1/2} \le x$ ($x = \eta/(B\sin t)$) gives
$$
0 < \frac{\log 2}{B} - \int_0^{\pi/2}\frac{1-\cos t}{\sqrt{\eta^2 + B^2\sin^2 t}}\,dt \le \frac{\eta}{B^2}\int_0^{\pi/2}\frac{1-\cos t}{\sin^2 t}\,dt = \frac{\eta}{B^2}\left[\tan\frac{t}{2}\right]_0^{\pi/2} = \frac{\eta}{B^2}.
$$
Multiplying by $\frac{2(H+\eta)}{\pi}$ yields $U(H, \eta) - \frac{\eta}{2\pi H} \le I(H, \eta) < U(H, \eta)$.

*(Part II)* Substituting $x = Hv$ and $m = k + 1 = uH$ into $\int_0^\infty p_{k,H}(v)|v-u|\,dv$ and integrating $\frac{d}{dx}(-x^m e^{-x}) = (x - m)x^{m-1}e^{-x}$ on $[0, m]$ and $[m, \infty)$ yields $\frac{2 m^m e^{-m}}{H\cdot k!}$; Stirling's strict inequality $(k+1)! > \sqrt{2\pi(k+1)}((k+1)/e)^{k+1}$ gives $< \sqrt{\frac{2}{\pi}}\sqrt{\frac{u}{H}}$.

*(Part III)* Let $l = l(u) = l_1 + \Delta \ge \max(l_0, 4)$ ($\Delta = -\frac{1}{A+1}\log u \le 0$) and $H_{\max} = \frac{e^l - 1 - \eta}{2}$. Then $\frac{e^l}{2}(1 - 4e^{-l}) \le H \le H_{\max}$, giving Gamma error $< L\sqrt{\frac{4}{\pi(1 - 4e^{-l})}} u^{\frac{A+2}{2(A+1)}} e^{-l_1/2}$. For the Cauchy term, $H + \eta \le \frac{e^l}{2}$ gives $U(H, \eta) \le \frac{1}{\pi}\sqrt{1+\eta/H}(l + A\log l + \log 4)$, while $l \le l_1 \implies l^{A+1} \le 2u$, $\log(1+\eta/H) \ge \frac{\eta}{H} - \frac{\eta^2}{2H^2}$, and convexity of $x \mapsto x^{-A}$ at $l_1$ gives $-\frac{u}{l^A} \le -\frac{u}{l_1^A} + \frac{Au}{l_1^{A+1}}\Delta = -\frac{l_1}{2} - \frac{A}{2(A+1)}\log u$. Combining both bounds yields Part III.

*(Part IV)* Upper bounds on $\inf \mathcal{E}_\bullet$ follow by taking $l = (2u)^{\frac{1}{A+1}}$ (Part III), $l = (\frac{2}{3}u)^{\frac{1}{A+1}}$, and $l = (\frac{1}{3}u)^{\frac{1}{A+1}}$ with $H \sim \frac{1}{2}e^l$. For the matching lower bounds over *all* $(l, k, H) \in \mathcal{D}_A(u)$, use $H \le \frac{1}{2}e^l$, $(H/(H+l^{-A}))^{uH} \ge \exp(-u/l^A)$, and $I(H, l^{-A}) > \frac{1}{2}$:
- For $\mathcal{E}_{\mathrm{circ}} = T_1 + T_2$: if $l \le l_c := (2u)^{\frac{1}{A+1}}$, $T_1 \ge L\sqrt{4/\pi}\sqrt{u}\,e^{-l_c/2}$; if $l > l_c$, $T_2 \ge \frac{1}{2}l_0^A e^{-u/l_c^A} = \frac{1}{2}l_0^A e^{-l_c/2}$.
- For $\mathcal{E}_{\mathrm{pt}} = T_1 + T_2$: if $l \le l_p := (\frac{2}{3}u)^{\frac{1}{A+1}}$, $T_1 \ge L\sqrt{4/\pi}\sqrt{u}\,e^{-l_p/2}$; if $l > l_p$, AM-GM $T_1 + T_2 \ge 3(\frac{1}{4}T_1^2 T_2)^{1/3}$ eliminates $H$ identically, giving $T_1^2 T_2 \ge \frac{4L^2}{\pi} u l^{2A} e^{-u/l^A} \ge \frac{4L^2}{\pi} u l_p^{2A} e^{-\frac{3}{2}l_p}$, hence $T_1 + T_2 \ge 3(L^2 u l_p^{2A}/\pi)^{1/3} e^{-l_p/2}$.
- For $\mathcal{E}_{\mathrm{Lean}} = T_1 + T_2$: the identical AM-GM elimination at $l_L := (\frac{1}{3}u)^{\frac{1}{A+1}}$ gives $T_1^2 T_2 = 16 L^2 u l^{2A} e^{-u/(2l^A)} \ge 16 L^2 u l_L^{2A} e^{-\frac{3}{2}l_L}$.
Taking $-\log(\cdot)/u^{\frac{1}{A+1}}$ as $u \to \infty$ establishes all three exact limits. $\square$

| $A$ (regime) | $\alpha_{\mathrm{Lean}}(A)$ | $\alpha_{\mathrm{pt}}(A)$ | $\alpha_{\mathrm{circ}}(A)$ | $\alpha_{\mathrm{circ}}/\alpha_{\mathrm{pt}}$ | $\alpha_{\mathrm{circ}}/\alpha_{\mathrm{Lean}}$ |
|---:|---:|---:|---:|---:|---:|
| $1$ (classical width $l^{-1}$) | $0.288675$ | $0.408248$ | $0.707107$ | $1.73205\times$ | $2.44949\times$ |
| $2$ | $0.346681$ | $0.436790$ | $0.629961$ | $1.44225\times$ | $1.81712\times$ |
| $5$ | $0.416342$ | $0.467332$ | $0.561231$ | $1.20094\times$ | $1.34801\times$ |
| $25$ (zero-free region) | $0.479311$ | $0.492261$ | $0.513510$ | $1.04317\times$ | $1.07135\times$ |
| $26$ (PNT remainder) | $0.480062$ | $0.492544$ | $0.513001$ | $1.04153\times$ | $1.06861\times$ |

*Remark on finite-degree Blaschke numerical witnesses:* On the degree-$N$ Landau Blaschke product $g_N(z) = z^N Q_N(1/z)/Q_N(z)$ ($Q_N(z) = \sum_{j=0}^N \binom{2j}{j}4^{-j} z^j$, $\|g_N\|_{H^\infty(\mathbb{D})} = 1$), the normalized tail $|\sum_{m\ge 0} a_{N+1+m} r^m|$ reaches $73.1\%$ of $I(H, \eta)$ at $r = 0.9$ ($N = 30$) and $82.0\%$ at $r = 0.99$ ($N = 299$), illustrating at finite degree that the circular $L^1$ integral $I(H, \eta)$ is tight up to a modest constant factor for individual bounded holomorphic functions on $\mathbb{D}$ (without claiming an asymptotic lower bound for all $r \uparrow 1$).

**Corollary IX-C.3 (Self-Contained Stretched-Exponential Prime-Remainder Application).**
Fix an odd prime $d$ and an integer $q \ge 1$ with $\gcd(d, q) = 1$, and let $\chi_K(n) := \left(\frac{-d}{n}\right)$ be the Kronecker symbol of $K = \mathbb{Q}(\sqrt{-d})$. Define the arithmetic weight, unsmoothed counting error, and logarithmic prime remainder for $y \ge 1$ by
$$
\lambda_{d, q}(n) := \mathbf{1}_{n \equiv 1 \pmod q}\bigl(1 - \chi_K(n)\bigr)\Lambda(n), \qquad \mathcal{E}_q(t) := \sum_{1 \le n \le t} \lambda_{d, q}(n) - \frac{t}{\varphi(q)},
$$
$$
G_q(s) := -\frac{1}{\varphi(q)} + \frac{1}{\varphi(q)}\sum_{\psi \bmod q}\left(\frac{E_{\psi\chi_K}'}{E_{\psi\chi_K}}(s) - \frac{E_\psi'}{E_\psi}(s)\right), \qquad c_q := \operatorname{Re} G_q(1),
$$
$$
R_q(y) := \sum_{1 \le n \le y} \frac{\lambda_{d, q}(n)}{n} - \frac{1}{y}\sum_{1 \le n \le y}\lambda_{d, q}(n) - \frac{\log y}{\varphi(q)} - c_q.
$$
Then $v \mapsto R_q(e^v)$ is globally $13$-Lipschitz on $[0, \infty)$, its Laplace transform satisfies $\frac{F(s) - F(1)}{s - 1} = \int_0^\infty R_q(e^v) e^{(1-s)v}\,dv$ for $\operatorname{Re} s > 2$ with $F(s) := G_q(s)/s$, $F$ is holomorphic and satisfies $|F(s)| \le l^{26}$ on $\Omega_{26}(l)$ for all sufficiently large $l \ge l_0(d, q)$, and therefore Theorem IX-C.2 Part III gives
$$
|R_q(y)| \ll_{d, q} (\log y)^{\frac{14}{27}}\exp\!\left(-2^{-\frac{26}{27}}(\log y)^{\frac{1}{27}}\right) \qquad (y \ge e).
$$

*Proof.*
1. *(Global $13$-Lipschitz regularity):* Since $0 \le \lambda_{d, q}(n) \le 2\Lambda(n)$ and Chebyshev's bound (IC-0c) gives $\sum_{n \le t}\Lambda(n) \le 6t$, we have $|\mathcal{E}_q(t)| \le 12t + t/\varphi(q) \le 13t$ for all $t \ge 0$. By Abel summation on $[1, y]$, $\sum_{1 \le n \le y} \frac{\lambda_{d,q}(n)}{n} - \frac{1}{y}\sum_{1 \le n \le y}\lambda_{d,q}(n) = \int_1^y (\sum_{n \le t}\lambda_{d,q}(n)) t^{-2}\,dt$, so subtracting $\frac{\log y}{\varphi(q)} = \int_1^y \frac{t/\varphi(q)}{t^2}\,dt$ and $c_q$ yields $R_q(y) = \int_1^y \mathcal{E}_q(t) t^{-2}\,dt - c_q$. Hence for all $0 \le u \le v$,
   $$
   |R_q(e^v) - R_q(e^u)| = \left|\int_{e^u}^{e^v} \frac{\mathcal{E}_q(t)}{t^2}\,dt\right| \le \int_{e^u}^{e^v} \frac{13}{t}\,dt = 13(v - u).
   $$
2. *(Laplace transform identity and reality of $G_q(1)$):* Because $d$ is an odd prime coprime to $q$, $\psi\chi_K$ is never principal for any $\psi \bmod q$. Summing IC-0a over $\psi \bmod q$ gives $\sum_{n=1}^\infty \lambda_{d,q}(n) n^{-s} = \frac{s}{\varphi(q)(s-1)} + G_q(s)$ for $\operatorname{Re} s > 1$. For $\operatorname{Re} s > 2$, integrating $\sum_{n \le e^v} \lambda_{d,q}(n) n^{-r}$ ($r \in \{0, 1\}$) against $e^{(1-s)v}\,dv$ gives $\frac{1}{s-1}$ and $\frac{1}{s}$ times $\frac{s}{\varphi(q)(s-1)} + G_q(s)$ respectively; subtracting (using $\frac{1}{s-1} - \frac{1}{s} = \frac{1}{s(s-1)}$) and subtracting $\int_0^\infty (\frac{v}{\varphi(q)} + c_q) e^{(1-s)v}\,dv = \frac{1}{\varphi(q)(s-1)^2} + \frac{c_q}{s-1}$ cancels the double pole identically and yields $\int_0^\infty R_q(e^v) e^{(1-s)v}\,dv = \frac{G_q(s)/s - c_q}{s-1}$. Since $R_q(e^v) \in \mathbb{R}$ and $G_q(s)/s$ is holomorphic on a neighborhood of $[1, \infty)$ (by Proposition 2.1(1)), the identity principle forces $G_q(1) \in \mathbb{R}$, so $F(1) = G_q(1) = c_q$.
3. *($A = 26$ region bound from Theorem 4.2):* Intersecting Theorem 4.2 over the finitely many characters $\{\psi, \psi\chi_K : \psi \bmod q\}$ and taking $l \ge \max(8\varphi(q) + 2, \max_\chi l_0(\chi))$, every $s \in \Omega_{26}(l) \subset \Omega_{25}(l)$ has $\operatorname{Re} s \ge 1 - 2^{-25} \ge \frac{1}{2}$ (so $|s| \ge \frac{1}{2}$ and $F(s) = G_q(s)/s$ is holomorphic) and $|G_q(s)| \le 4\varphi(q) l^{25} + 1$, whence $|F(s)| \le 2(4\varphi(q) l^{25} + 1) \le (8\varphi(q) + 2) l^{25} \le l^{26}$.
4. *(Conclusion):* Applying Theorem IX-C.2 Part III with $A = 26$ and $L = 13$ at $u = \log y$ yields $|R_q(y)| \ll_{d, q} (\log y)^{\frac{26 + 2}{2(26 + 1)}} \exp(-2^{-\frac{26}{27}}(\log y)^{\frac{1}{27}}) = (\log y)^{\frac{14}{27}} \exp(-2^{-\frac{26}{27}}(\log y)^{\frac{1}{27}})$. $\square$

### 6.3 Worked Numerical Illustration of Theorems IX-C.1 and IX-C.2

1. **Folded-Theta Density at $\sigma = \frac{3}{4}$ (Theorem IX-C.1):**
   - The baseline bound (Theorem 3.6(1)) takes $\delta = \frac{1}{9}(\sigma - \frac{1}{2}) = \frac{1}{36}$, yielding exponent $1 - \frac{\delta}{2} = \frac{71}{72} \approx 0.986111$ (saving $\frac{1}{72} \approx 0.013889$).
   - Theorem IX-C.1(a) improves the exponent to $\frac{5}{4} - \frac{3}{8} = \frac{7}{8} = 0.875$ (saving $\frac{1}{8} = 0.125 = 9 \times \frac{1}{72}$). At a concrete finite right line $\sigma_R = 11$ ($\varepsilon = 0.1$), the Hadamard ratio is $\frac{\sigma_R - 1}{\sigma_R - \sigma} = \frac{10}{10.25} = \frac{40}{41}$, giving $E(\frac{3}{4}; \frac{1}{2}, 11, \frac{1}{2}) = 1 - \frac{1}{8}\cdot\frac{40}{41} = \frac{288}{328} = \frac{36}{41} \approx 0.878049$, within $0.003049$ of the global infimum $0.875$. Shifting the left line away from $\frac{1}{2}$ incurs positive slack: at $\sigma_L = \frac{1}{4}$ ($\theta = \frac{1}{2}$), the $\sigma_R \to \infty$ slack is $\frac{1}{2} - \frac{1}{4} = \frac{1}{4}$; at $\sigma_L = \frac{5}{8}$ ($\theta_* = \frac{4}{7}$), the slack is $\frac{(3/2)(1/8)}{2(7/4)} = \frac{3}{56} \approx 0.053571$.
2. **Circular $L^1$ / AGM Cauchy Bound at $(H, \eta) = (1000, 0.01)$ (Theorem IX-C.2):**
   - Pointwise Cauchy prefactor: $2\frac{H + \eta}{\eta} = 200{,}002.0$.
   - Exact circular $L^1$ / AGM prefactor: $I(1000, 0.01) = \frac{1000.01}{\operatorname{AGM}(2000.01, 0.01)} \approx 4.326608$, a factor of **$46{,}226\times$** smaller than the pointwise bound, pinned by our elementary two-sided bracket $[U - \frac{\eta}{2\pi H}, U) = [4.3266064, 4.3266080)$ to within $1.592 \times 10^{-6}$.
   - For the exact Gamma MAD at $k = 60$, $H = 4.3$ ($u = \frac{61}{4.3}$): $\mathrm{MAD}_{\mathrm{exact}} \approx 1.447249 < \sqrt{\frac{2}{\pi}}\sqrt{\frac{u}{H}} \approx 1.449227$ (ratio $0.998635$), improving the AM-GM constant $2\sqrt{u/H} \approx 3.632674$ by $2.510\times$.

---

## 7. Compact Provenance Table and Machine-Auditable Output Contract

### 7.1 Pinned Source Manifest (`lsernau/grh-lean`, commit `72fead102f663d5c7a407964a13dc0cf9d977207`)

Full declaration-by-declaration line anchors are recorded in `supplement.zip:manifest.json` and `supplement.zip:PROVENANCE.md`.

| # | Module (`grh/src/Lib/Analytic/...`) | Lines | Bytes | Decls | SHA-256 (16 hex) | Section |
|---:|---|---:|---:|---:|---|---|
| 1 | `EntireLFunction.lean` | 209 | 11,791 | 12 | `b5b25bafdf1e21b3` | §2.1 |
| 2 | `ZeroSymmetry.lean` | 82 | 4,808 | 4 | `da1b6829fc6b28be` | §2.2 |
| 3 | `PolyaVinogradov.lean` | 205 | 12,316 | 9 | `69bd61736f3bf654` | §3.1 |
| 4 | `DirichletTheta.lean` | 527 | 33,965 | 34 | `9b2b914da35ab6e6` | §3.2 |
| 5 | `QuadraticTwist.lean` | 837 | 55,420 | 33 | `d97852c781670616` | §3.3, §6.1 |
| 6 | `Landau.lean` | 261 | 17,547 | 7 | `7a009fb612b9e7b2` | §2.3 |
| 7 | `PrimeNumberTheorem/LFunctionGrowth.lean` | 388 | 22,291 | 18 | `67ca4b8a91bc2cfb` | §4.1 |
| 8 | `PrimeNumberTheorem/ZeroFreeRegion.lean` | 205 | 13,119 | 6 | `b16af6455026ba9b` | §4.2 |
| 9 | `PrimeNumberTheorem/Tauberian.lean` | 378 | 24,279 | 12 | `8d2a6c811003dcaf` | §4.3, §6.2 |
| 10 | `Primes.lean` | 453 | 28,958 | 14 | `3b9a0d19a223f004` | §5.1–§5.2 |
| **Total** | **10 files** | **3,545** | **224,494** | **149** | **Bit-exact verified** | **§2–§6** |

### 7.2 Machine-Auditable Output Contract

Under Input Contract **IC-0** (§1.2), this paper exports the following exact statements to the downstream global assembly:
1. **OC-1 (Entire $L$-functions & Imprimitive Zero Reflection — §2.1–§2.2):** For every Dirichlet character $\chi \bmod N$, $E_\chi$ is entire, non-vanishing on $\operatorname{Re} s \ge 1$, satisfies $\sum \chi(n)\Lambda(n)n^{-s} = \mathbf{1}_{\chi=1}(s-1)^{-1} - E_\chi'/E_\chi(s)$ on $\operatorname{Re} s > 1$, has residue $\operatorname{ord}_\rho(E_\chi) \in \mathbb{N}$ at every $\rho$, and reflects non-trivial zeros across $\operatorname{Re} s = \frac{1}{2}$ (Theorem 2.3).
2. **OC-2 (Measure-Theoretic Landau Pole Exclusion — §2.3):** Every polar function $E$ with $E(v) \le e^{(\beta-1)v}$ eventually ($\beta > 0$) and $\operatorname{Re} r(x) \ge 0$ for real $x > \beta$ satisfies $r(\rho) = 0$ for all $\operatorname{Re}\rho > \beta$ (Theorem 2.6).
3. **OC-3 (Simultaneous Quadratic-Twist Box Non-Vanishing — §3.3):** For any $N \ge 1$, $a$ coprime to $N$ with $a \equiv 7 \pmod{\gcd(N, 8)}$, $\sigma_0 > \frac{1}{2}$, and $H > 0$, infinitely many primes $d \equiv a \pmod N$ satisfy $E_{\xi\chi_d}(s) \ne 0$ on $[\sigma_0, 1] \times [-H, H]$ simultaneously for all $\xi \bmod N$ (Theorem 3.6(2); sharpened quantitatively by Theorem IX-C.1).
4. **OC-4 (Zero-Free Region & Super-Polynomial / Stretched-Exponential Tauberian Inversion — §4.2–§4.3, §6.2):** Every $\chi \bmod N$ satisfies $E_\chi(s) \ne 0$ and $|E_\chi'/E_\chi(s)| \le 2l^{25}$ on $\{\operatorname{Re} s \ge 1 - l^{-25}, |s| \le e^l\}$ for all $l \ge l_0(\chi)$ (Theorem 4.2), and every $L$-Lipschitz $R$ whose Laplace transform extends to $\Omega_A(l)$ with $|F| \le l^A$ satisfies $|R(u)| \le u^{-B}$ (Theorem 4.3) and indeed $|R(u)| \ll u^{\frac{A+2}{2(A+1)}} \exp(-2^{-\frac{A}{A+1}} u^{\frac{1}{A+1}})$ (Theorem IX-C.2).
5. **OC-5 (Totient Bound & Siegel-Zero-Free Prime Existence Modulo $M^k$ — §5.1–§5.2):** Every $n \ge 1$ satisfies $n \le \varphi(n)(2\log n + 1)$ (Proposition 5.1), and for fixed $4 \mid M$ and $A \in \mathbb{N}_{>0}$, all sufficiently large $W$ with $k \ge 2$, $M^k \le W^A$, and $U \in [W, W^A]$ admit a prime $p \equiv 1 \pmod{M^k}$ with $\log p \in [U, U + W]$ (Theorem 5.5).

Together, **OC-1 through OC-5** discharge **100% of Input Contract IC-6** of our companion Apex Endgame paper and **100% of the analytic prime-existence and totient Input Contracts** of our companion Admissible Data paper.

---

## 8. References

1. B. Liu, *On a complete written proof of the Riemann Hypothesis*, arXiv:2611.38136v1, submitted 27 November 2026.
2. L. Sernau et al., *Refactored Alpöge Lean 4 formalization of the Generalized Riemann Hypothesis* (`lsernau/grh-lean`), commit `72fead102f663d5c7a407964a13dc0cf9d977207`.
3. H. L. Montgomery and R. C. Vaughan, *Multiplicative Number Theory I: Classical Theory*, Cambridge Studies in Advanced Mathematics 97, Cambridge University Press, 2007.
4. D. R. Heath-Brown, *A mean value estimate for real character sums*, Acta Arith. 72 (1995), 235–275.
5. D. J. Newman, *Simple analytic proof of the prime number theorem*, Amer. Math. Monthly 87 (1980), 693–696.
6. E. L. Post, *Generalized differentiation*, Trans. Amer. Math. Soc. 32 (1930), 723–781; D. V. Widder, *The Laplace Transform*, Princeton University Press, 1941.
7. `u/halasz_resonator`, Companion rStation papers on `72fead10`: `riemann_hypothesis_256` (Theorem C), `riemann_hypothesis_257` (Selmer twisting), `riemann_hypothesis_261` (non-commutative first-order Ribet), `riemann_hypothesis_263` (triangular Taylor–Wiles primes), and `riemann_hypothesis_266` (first-order deformed norms and auxiliary clearing).
8. G. Debruyne, *A general quantified Ingham–Karamata Tauberian theorem*, arXiv:2411.03809v1 (2024), Theorem 1.3 and Appendix A.
9. *A fourth-power criterion for zeta zeros with changing auxiliary primes*, rStation, `riemann_hypothesis_215`, version 2, Section 3.
