# Logarithmic-Time Pair-Flipping Phase Escape for Killed Collatz Transfer Operators, Square-Root-Scale Equidistribution, and Zero-Gap Composite Large-Sieve Bounds

## 1. Introduction

For a binary parity word $w = (w_0, \dots, w_{L-1}) \in \{0, 1\}^L$ of length $L \ge 1$ containing $k = \sum_{j=0}^{L-1} w_j$ ones at positions $0 \le \sigma_0 < \dots < \sigma_{k-1} < L$, the Böhm–Sontacchi numerator and denominator [1] are
$$
\beta_w = \sum_{i=0}^{k-1} 3^{k-1-i} 2^{\sigma_i}, \qquad \Delta_{L,k} = 2^L - 3^k.
$$
Under the shortcut Collatz map $T(x) = x/2$ (for even $x$) and $T(x) = (3x+1)/2$ (for odd $x$), the $L$-fold iterate along the parity pattern $w$ is the affine map $F_w(x) = (3^k x + \beta_w)/2^L$. Consequently, $w$ is the parity vector of a positive integer cycle if and only if $k \ge 1$, $\Delta_{L,k} > 0$, and $\Delta_{L,k} \mid \beta_w$.

Understanding the distribution of $\beta_w \bmod d$ as the modulus $d$ grows with $L$—and under structural constraints dictated by cycle geometry—is a central analytic testbed for the Collatz cycle problem. For a *fixed* modulus $d \ge 5$ with $\gcd(d, 6) = 1$, `collatz_245` [3] established exponential convergence of the zero-residue proportion $d \mid \beta_w$ along the relation lattice $d \mid \Delta_{L,k}$ via compactness of the spectral radius of the twisted transfer operator
$$
P_{\theta, t} = (1-\theta) U_0 + \theta e^{it} U_1
$$
on the mean-zero subspace $H_0(\mathbb{Z}/d\mathbb{Z}) = \{f \in \mathbb{C}^{\mathbb{Z}/d\mathbb{Z}} : \sum_x f(x) = 0\}$, where $(U_0 f)(x) = f(2^{-1} x)$ and $(U_1 f)(x) = f(2^{-1}(3x+1))$. Subsequently, `collatz_255` [4] introduced a rotating-frame affine commutator and orthogonal Fourier projection argument proving an explicit twist-uniform $L^2$ operator-norm contraction bound with half-life $O_\theta((\log d)^2)$, upgrading fixed-modulus zero-residue asymptotics to all-residue and total-variation equidistribution for growing moduli up to $d \le \exp(c L^{1/3})$ without any relation-lattice restriction.

That quadratic-time commutator framework still left four structural barriers open:
1. **Contraction time and modulus scale:** The commutator energy dissipation incurred a factor of $n = \lceil \log_2 d \rceil$ per block, limiting the half-life to $O_\theta((\log d)^2)$ and the all-residue modulus window to $d \le \exp(c L^{1/3})$.
2. **Height-conditioned and branch-damped ensembles:** Cycle canonical rotations lie in the ballot-surviving ensemble $E_0$ (nonnegative centered discrepancy $D_j \ge 0$), while `collatz_256` [5] shows that the rational cycle minimum is controlled by the exponentially weighted occupation statistic $A_D(w) = \sum_{j=0}^{L-1} w_j 3^{-(D_j - d_*)}$. Transferring an unconstrained operator bound to nonnormal killed products $\Pi_0 \widetilde{P} \Pi_1 \cdots \widetilde{P} \Pi_L$ does not work automatically because intermediate projections introduce leakage terms.
3. **Joint modular–archimedean cycle decoupling:** `collatz_256` [5] proved an exponential upper tail $\Pr(A_D(w) \ge t) \le C e^{-ct}$ for uniformly random words with $k/L \in [1/3, 2/3]$, leaving open whether modular congruence conditions $\beta_w \equiv r \pmod d$ can bias or decouple from large archimedean spikes $\{A_D(w) \ge t\}$.
4. **Composite divisors at exponential scale:** A direct Montgomery–Vaughan large sieve on $E_0$ controls averages over *prime* moduli in $[2^{(1-H(p)+\varepsilon)L}, 2^{(H(p)-\varepsilon)L}]$, but fails to control composite moduli having divisors inside the intermediate gap $(\exp(c L^{1/2}), 2^{(1-H(p))L}]$.

### Overview of main results

This paper introduces a completely new proof mechanism—**pair-flipping phase escape**—replacing the rotating-frame commutator of [4] with adjacent-pair conditioning, convexity maximization over pair orientations, time reversal into a homogeneous multiplicative walk modulo $d$, a deterministic $4^{B_d}$-divisibility safe-zone escape lemma, and stopping-time tower induction. The mechanism yields six unified results:

1. **Theorem 1 (Logarithmic-time twist-uniform contraction for unconstrained and killed/branch-damped operators).** For all $d \ge 5$ with $\gcd(d, 6) = 1$, all $\theta \in (0, 1)$, all $t \in \mathbb{R}$, and arbitrary contractive height-killing and branch-damping schedules on $H_0(\mathbb{Z}/d\mathbb{Z}) \otimes \ell^2(\Lambda)$, the length-$L$ product $\mathcal{T}^{(L)}$ (and, by the same unlifted Fourier argument, $P_{\theta, t}^L|_{H_0(\mathbb{Z}/d\mathbb{Z})}$) satisfies
   $$
   \|\mathcal{T}^{(L)}\|_{2 \to 2}^2 \le (1 - \gamma_2(\theta))^{J(L, d)}, \qquad
   \sup_{t \in \mathbb{R}} \|P_{\theta, t}^L|_{H_0}\|_{2 \to 2}^2 \le (1 - \gamma_2(\theta))^{J(L, d)}, \qquad
   \gamma_2(\theta) = 2\theta(1-\theta)\sin^2(\pi/13),
   $$
   where $B_d = \max(0, \lceil \tfrac{1}{2}\log_2(d/13) \rceil)$ and $J(L, d) = \lfloor \lfloor L/2 \rfloor / (B_d + 1) \rfloor$. Hence the operator-norm half-life satisfies $N_{1/2}(d; \theta) \le 2(B_d + 1)\lceil \frac{\log 4}{-\log(1-\gamma_2(\theta))} \rceil = O_\theta(\log d)$, asymptotically improving the $O_\theta((\log d)^2)$ bound of [4] for every $\theta \in (0, 1)$. For $\theta \in \{1/2, \log_3 2\}$, exact interval arithmetic certifies permanent dominance over the simplified bound $1 - \frac{\theta(1-\theta)}{n(1+\theta^2)}$ of [4] for all admissible $d \ge 65$ (first win at $d = 11$), and over the sharper bound $1 - \frac{\theta(1-\theta)}{(\sqrt{2} + \theta\sqrt{n-2})^2}$ of [4] for all admissible $d \ge 1\,025$ (rate and half-life) and $d \ge 2\,051$ (all lengths) at $\theta = 1/2$, and for all $d \ge 65$ (rate), $d \ge 257$ (half-life), and $d \ge 131$ (all lengths) at $\theta = \log_3 2$ (first win at $d = 11$ in every metric).
2. **Theorem 2 (Square-root-scale all-residue, TV, and uniform additive Laplace equidistribution).** For every contractive pair-factored potential $W(w) = G(\mathbf{X}, b)\prod_{r: X_r = 1} \alpha_r(\mathbf{X}, b; w_{2r}) \in [0, 1]$ (which includes $\Omega_{L,k}$, $E_0$, strict interior positivity, moving Terras barriers, height corridors, and negative Laplace tilts $e^{-\lambda A_D}$ on $E_0$, for all even and odd $L$), every nonzero Fourier coefficient is bounded by $(1 - \gamma_1(\theta))^{J(L, d)}$ with $\gamma_1(\theta) = 2\theta(1-\theta)(1 - \cos(\pi/13))$. For every family of such events $(E_L)$ enjoying polynomial survival $q_{E_L} \ge L^{-C_0}$ (in particular $\Omega_{L,k}$ and $E_0(L,k)$ at $\theta = k/L$), this yields uniform all-residue $L^\infty$ equidistribution across $d \le \exp(c\sqrt{L})$ for every $c^2 < (\log 2)[-\log(1 - \gamma_1(\theta))]$, uniform total-variation equidistribution for every $c^2 < 2(\log 2)[-\log(1 - \gamma_1(\theta))]$, and uniform-in-$\lambda \ge 0$ additive conditional Laplace comparison on $E_0$.
3. **Theorem 3 (Two-sided archimedean bracket and joint tail comparison with rescaled thresholds).** Grouping ones into adjacent pairs (retaining the final unpaired bit $b$ when $L$ is odd) gives the exact deterministic bracket
   $$
   c_p B(\mathbf{X}, b) \le A_D(w) \le 3^p B(\mathbf{X}, b), \qquad c_p = \frac{3^{-p} + 1/3}{2} \ge \frac{1}{3},
   $$
   where $B(\mathbf{X}, b)$ is pair-sum measurable. Combining this sandwich with Theorem 2 yields two-sided joint modular–archimedean tail inequalities with rescaled thresholds $3^p c_p^{-1} t$ and $c_p 3^{-p} t$; specializing to $\Omega_{L,k}$ and $E_0$ via the exponential upper tail of [5, Theorem 2] shows that the modular error is strictly smaller than the resulting exponential tail upper bound whenever $\log d + c_1(p) t + \log(1/(C_E q_E)) < a_1(p) J(L, d)$.
4. **Theorem 4 (Zero-gap averaged composite Large-Sieve equidistribution on $E_0$).** Partitioning $E_0$ at suffix length $L_0 = 2\log_2 D$ into exact Cartesian blocks $U(k_u) \times V(k_u)$ with 2-adically injective suffixes of bounded integer support $[0, L_0 2^{L_0-1}]$ closes the intermediate composite divisor gap in the mean-square average: for all $L \ge 10$, $p = k/L \in [1/2, \log_3 2]$, and every $Q \ge 1$,
   $$
   \frac{1}{Q} \sum_{\substack{q \le Q \\ (q, 6) = 1}} 4 d_{\mathrm{TV}}^2\bigl(\operatorname{Law}(\beta_w \bmod q \mid E_0), U_q\bigr)
   \le 100 L^3 e^{-c_*(p)\sqrt{L}} + 12 L^{5/2}\bigl(2^{(1/2 - H(p))L} + Q 2^{-H(p)L}\bigr),
   $$
   which tends to zero uniformly up to $Q = 2^{(H(p)-\varepsilon)L}$ without excluding composite moduli with intermediate divisors from the average.
5. **Proposition 5 (Spectral-radius barrier for the phase-free relaxation $Q$).** To delineate the exact boundary of the pair-flipping relaxation, we show that its nonnegative transfer operator $Q$ (as well as the killed majorant $Q_\#$ and scalar majorant $Q_1$) has no uniform spectral gap below $1$: on $d = 4^m - 3^m$ ($m \ge 4$, $\theta = 1/2$), $(Q^m)(4^{m-3}, 4^{m-3}) \ge \frac{97}{6400} m^{-3/2}$; and on near-critical denominators $d = 4^m - 3^K$ ($\theta = \log_3 2$) satisfying an explicit separation lower bound $d \ge c_R 4^m m^{-A}$, $(Q^m)(y, y) \ge c_2 m^{-C_2(A)}$, forcing $\rho(Q) \ge e^{-C \log m / m} \to 1$. In Remark 5.2 and Appendix A, we pair this barrier with the exact Parseval collision floor $S_M \ge d(1-\theta(1-\theta))^M - 1$ and a One-Block $L^1$ Power-Saving Lemma ($S_{M_1} \le C_\theta d^{1-\eta(\theta)}$).
6. **Corollary 6 (Discrepancy-tightened interior state bound and integer recovery criterion).** Combining the open-path rotation identity of [6] with the exact site-height identity of [5] replaces the global worst-case $37\%$ window threshold of [6] (which holds uniformly for $N \ge 500\,000$) by a local discrepancy-driven bit length $\ell_{\mathrm{rec}}(s) = \lfloor \log_2 B(s) \rfloor + 1$ for recovering an *integer* interior state $x_s$ given $B(s)$ (or an upper bound on $A_D$ and $D_s - d_*$). On sampled rational cycles at $(N, Q) = (485, 306)$, this size bound gives median bit length $12$ at discrepancy-minimizing sites ($22$ across all sites) compared against the nominal $37\%$ reference scale $180$.

### Relation to prior literature and explicit limitations

In the classical Chung–Diaconis–Graham (CDG) walk $X_{n+1} = 2 X_n + \varepsilon_n \pmod d$, Chung, Diaconis, and Graham [7] established $O(\log d \log \log d)$ mixing for almost all odd moduli and $O((\log d)^2)$ worst-case mixing, while Eberhard and Varjú [8] determined the sharp $c \log p$ mixing time for almost all primes $p$ and Hildebrand [9] analyzed multiplicatively symmetrized walks with independent additive noise. Our setting differs fundamentally in combining *two coupled affine multipliers* ($1/2$ and $3/2$), an *arbitrary complex twist* $e^{it}$, *arbitrary moving height barriers and contractive branch weights*, and *all moduli* $d \ge 5$ coprime to $6$ (prime or composite, including Mersenne numbers and actual Collatz denominators $\Delta_{L,k}$). Unlike [4], whose rotating-frame commutator gave an $O_\theta((\log d)^2)$ half-life and did not upgrade directly to killed products, pair-flipping phase escape works directly in Fourier–pair coordinates and requires no additive-combinatorial inverse theorems.

**What this paper does not prove.**
- **No exclusion of Collatz cycles or divergent orbits:** None of our theorems exclude nontrivial positive integer cycles or prove that any individual integer trajectory reaches $1$. Excluding cycles via modular equidistribution would require deterministic pointwise (zero-residue) control at the exponential scale $d = \Delta_{L,k} = 2^L - 3^k \approx 2^{L - o(L)}$, whereas Theorems 2–3 reach $d \le \exp(c\sqrt{L})$.
- **Average vs. individual moduli in Theorem 4:** Theorem 4 controls the *mean-square average* of total-variation distances over all coprime moduli $q \le Q \le 2^{(H(p)-\varepsilon)L}$; individual exceptional moduli (in particular, specific cycle denominators $\Delta_{L,k}$) are not excluded.
- **Scope of Proposition 5:** The spectral-radius barrier $\rho(Q) \to 1$ constrains the *phase-free nonnegative majorant* $Q$ (and $Q_\#, Q_1$). It establishes no lower bound on the spectral radius of the complex-phase operator $P_{\theta, t}$, nor does it rule out linear-time collapse of the $L^1$ mass $S_M = \sum_{y \neq 0} (Q^M \mathbf{1})(y)$ when the slow Perron eigenvector is spatially localized.

---

## 2. Notation, Pair Grouping, and a 2-Step Sanity Check

Throughout, $d \ge 5$ is an integer with $\gcd(d, 6) = 1$. Write $e(z) = e^{2\pi i z}$ and let $|y|_d = \min(y \bmod d, d - (y \bmod d)) \in [0, (d-1)/2]$ denote the centered distance of $y \in \mathbb{Z}/d\mathbb{Z}$ from $0$. For a word $w = (w_0, \dots, w_{L-1}) \in \{0, 1\}^L$ of length $L \ge 1$ and any fixed real slope $p \in \mathbb{R}$, define the prefix one-counts $O_j(w) = \sum_{i=0}^{j-1} w_i$ and centered discrepancy walk
$$
D_j(w) = O_j(w) - j p \qquad (0 \le j \le L), \qquad d_*(w) = \min_{0 \le j < L} D_j(w).
$$
Note that when $p = k/L$ and $O_L(w) = k$, we have $D_0(w) = D_L(w) = 0$, so $d_*(w) = \min_{0 \le j \le L} D_j(w)$. Let $\Omega_{L,k} = \{w \in \{0,1\}^L : O_L(w) = k\}$ and let $E_0 = E_0(L, k) = \{w \in \Omega_{L,k} : D_j(w) \ge 0 \text{ for all } 0 \le j \le L\}$ denote the ballot-surviving canonical rotations.

### Adjacent-pair factorization

Write $L = 2M + \varepsilon$ with $M = \lfloor L/2 \rfloor$ and $\varepsilon \in \{0, 1\}$, and denote the final unpaired bit (when $\varepsilon = 1$) by $b = w_{2M} \in \{0, 1\}$ (with the convention $b = 0$ when $\varepsilon = 0$). Partition the prefix $w_{\mathrm{even}} = (w_0, \dots, w_{2M-1})$ into $M$ adjacent pairs $(w_{2r}, w_{2r+1})$ for $0 \le r < M$, with pair sums
$$
X_r = w_{2r} + w_{2r+1} \in \{0, 1, 2\}, \qquad \mathbf{X} = (X_0, \dots, X_{M-1}), \qquad S_r = b + \sum_{s=r+1}^{M-1} X_s.
$$
Each pair contributes $3^{S_r} 4^r \kappa(w_{2r}, w_{2r+1})$ to $\beta_w$, where $\kappa(0,0) = 0$, $\kappa(1,0) = 1$, $\kappa(0,1) = 2$, and $\kappa(1,1) = 5$:
$$
\beta_w = \varepsilon \, b \, 2^{2M} + \sum_{r=0}^{M-1} 4^r 3^{S_r} \kappa(w_{2r}, w_{2r+1}).
\tag{1}
$$
Crucially, **swapping a mixed pair $(1, 0) \leftrightarrow (0, 1)$ at index $r$ changes $\beta_w$ by exactly $\psi_r := 4^r 3^{S_r}$**, while leaving every pair sum $X_s$, every suffix sum $S_s$, and every **even-indexed height** $D_{2s}(w) = \sum_{u < s} (X_u - 2p)$ ($0 \le s \le M$) completely invariant! Only the single odd-indexed height $D_{2r+1}(w) = D_{2r}(w) + w_{2r} - p$ changes with the orientation of pair $r$.

**Concrete 2-step check ($L = 2$, $d = 5$, $\theta \in (0,1)$).** For $M = 1$, $\varepsilon = 0$, the four words $(0,0), (1,0), (0,1), (1,1)$ have numerators $\beta = 0, 1, 2, 5$ and pair sums $X_0 = 0, 1, 1, 2$. Conditional on $X_0 = 1$, the two orientations $(1,0)$ and $(0,1)$ are equally likely under the $\operatorname{Bernoulli}(\theta)$ product law $\mathbb{P}_\theta$, with $\beta(0,1) - \beta(1,0) = 1 = 4^0 3^0 = \psi_0$. For any frequency $\zeta \in \{1, 2, 3, 4\}$ modulo $5$ and any pair-orientation weights $a, b \in [0, 1]$,
$$
\left| \frac{a e(-\zeta \cdot 1 / 5) + b e(-\zeta \cdot 2 / 5)}{2} \right|
= \frac{|a + b e(-\zeta / 5)|}{2}
\le \max\bigl(\tfrac{1}{2}, |\cos(\pi \zeta / 5)|\bigr)
\le \cos(\pi / 5) < \cos(\pi / 13).
$$
Under odd-length peeling ($L = 3$, $M = 1$, $\varepsilon = 1$, $b = w_2$), equation (1) yields $\beta(w_0, w_1, b) = 3^b \beta(w_0, w_1) + b \cdot 4$, which matches direct evaluation across all eight length-$3$ words (for instance $w = 001$ has $\beta = 4$, $D = (0, -1/3, -2/3, 0)$, and $A_D(001) = 3^{-2/3} \cdot 3^{2/3} = 1$).

---

## 3. Pair-Flipping Phase Escape and Logarithmic-Time Operator Contraction

### 3.1. The deterministic safe-zone exit lemma

Define the phase-escape depth and block count for $d \ge 5$ with $\gcd(d, 6) = 1$:
$$
B_d := \max\!\left(0,\; \left\lceil \frac{1}{2}\log_2\!\left(\frac{d}{13}\right) \right\rceil\right),
\qquad
J(L, d) := \left\lfloor \frac{\lfloor L/2 \rfloor}{B_d + 1} \right\rfloor.
\tag{2}
$$
Note that $4^{B_d} \ge d/13$ for every $d \ge 5$ (with $B_d = 0$ for $d \in \{5, 7, 11, 13\}$).

**Lemma 3.1 (Deterministic $4^{B_d}$-divisibility safe-zone exit).** *Let $d \ge 5$ satisfy $\gcd(d, 6) = 1$, and let $(Y_m)_{m \ge 0}$ be any trajectory in $(\mathbb{Z}/d\mathbb{Z}) \setminus \{0\}$ generated by $Y_{m+1} \equiv 4^{-1} 3^{\widetilde{X}_m} Y_m \pmod d$ with increments $\widetilde{X}_m \in \{0, 1, 2\}$. Then for every $m_0 \ge 0$,*
$$
\max_{m_0 \le m \le m_0 + B_d} |Y_m|_d \ge \frac{d}{13}.
\tag{3}
$$
*Moreover, the denominator $13$ is sharp for one-step integer propagation: at $d = 13$ and $\widetilde{X} = 2$, the transition $y = 1 \mapsto y' = -1$ satisfies $4y' - 9y = -13$ with $|y|, |y'| < d/12$.*

*Proof.* For $d \in \{5, 7, 11, 13\}$, we have $B_d = 0$ and every nonzero residue satisfies $|Y_{m_0}|_d \ge 1 \ge d/13$, proving (3). Assume now $d > 13$ (so $B_d \ge 1$), and suppose for contradiction that $|Y_m|_d < d/13$ for every $m \in \{m_0, \dots, m_0 + B_d\}$. For each such $m$, let $y_m \in (-d/13, d/13)$ denote the unique centered integer representative of $Y_m$. For each $m \in \{m_0, \dots, m_0 + B_d - 1\}$, we have $4 y_{m+1} \equiv 3^{\widetilde{X}_m} y_m \pmod d$ and
$$
\bigl|4 y_{m+1} - 3^{\widetilde{X}_m} y_m\bigr| \le 4 |y_{m+1}| + 9 |y_m| < \frac{4 + 9}{13} d = d.
$$
Because $4 y_{m+1} - 3^{\widetilde{X}_m} y_m$ is an integer multiple of $d$ of absolute value strictly less than $d$, it must vanish identically:
$$
4 y_{m+1} = 3^{\widetilde{X}_m} y_m \qquad (m_0 \le m < m_0 + B_d).
$$
Iterating this exact integer identity $B_d$ times gives
$$
4^{B_d} y_{m_0 + B_d} = 3^{\sum_{m=m_0}^{m_0+B_d-1} \widetilde{X}_m} y_{m_0}.
$$
Since $\gcd(4^{B_d}, 3) = 1$, it follows that $4^{B_d} \mid y_{m_0}$. Because $Y_{m_0} \not\equiv 0 \pmod d$, we have $y_{m_0} \neq 0$, whence $|y_{m_0}| \ge 4^{B_d} \ge d/13$, contradicting $|y_{m_0}| < d/13$. Note that primality of $d$ and coprimality of $Y_{m_0}$ with $d$ are never used. $\square$

### 3.2. Stopping-time tower induction for pair-sum majorants

Fix $\theta \in (0, 1)$, $d \ge 5$ with $\gcd(d, 6) = 1$, and define the two phase-loss constants
$$
\delta_1 := 1 - \cos(\pi/13), \qquad \delta_2 := \sin^2(\pi/13),
\qquad
\gamma_i(\theta) := 2\theta(1-\theta)\delta_i \quad (i \in \{1, 2\}).
\tag{4}
$$
Certified 32-decimal outward enclosures (from `pkg_pair_flipping.exact_pair_flipping`) are
$$
\cos(\pi/13) \in [0.97094181742605202715698227629378,\; 0.97094181742605202715698227629379],
$$
$$
\sin^2(\pi/13) \in [0.05727198717339505204981223899245,\; 0.05727198717339505204981223899246].
$$
Define the two nonnegative pair-orientation majorants $f_1(y) = \max\bigl(\tfrac{1}{2}, |\cos(\pi y/d)|\bigr)$ and $f_2(y) = f_1(y)^2 = \max\bigl(\tfrac{1}{4}, \cos^2(\pi y/d)\bigr)$. Since $\cos(\pi/13) > 1/2$, every residue $y$ with $|y|_d \ge d/13$ satisfies $f_1(y) \le \cos(\pi/13) = 1 - \delta_1$ and $f_2(y) \le \cos^2(\pi/13) = 1 - \delta_2$.

**Proposition 3.2 (Stopping-time phase-escape bound).** *Let $\widetilde{X}_0, \widetilde{X}_1, \dots$ be i.i.d. $\operatorname{Bin}(2, \theta)$ random variables, and for any $\zeta \in (\mathbb{Z}/d\mathbb{Z}) \setminus \{0\}$ and $M \ge 0$, define the time-reversed multiplicative Markov chain*
$$
Y_0 := 4^{M-1} \zeta \bmod d \quad (M \ge 1), \qquad Y_{m+1} := 4^{-1} 3^{\widetilde{X}_m} Y_m \bmod d \quad (m \ge 0).
$$
*Then for $i \in \{1, 2\}$ and every $M \ge 0$,*
$$
\mathbb{E}\!\left[ \prod_{m=0}^{M-1} f_i(Y_m)^{\mathbf{1}_{\{\widetilde{X}_m = 1\}}} \right] \le \bigl(1 - \gamma_i(\theta)\bigr)^{\lfloor M / (B_d + 1) \rfloor}.
\tag{5}
$$

*Proof.* Set $J = \lfloor M / (B_d + 1) \rfloor$. If $J = 0$, the bound is trivially $1$ since $0 \le f_i \le 1$. Assume $J \ge 1$. Let $\mathcal{F}_m = \sigma(\widetilde{X}_0, \dots, \widetilde{X}_{m-1})$ be the pre-increment filtration ($\mathcal{F}_0$ trivial). Since $\gcd(d, 6) = 1$, $Y_m$ is $\mathcal{F}_m$-measurable and stays in $(\mathbb{Z}/d\mathbb{Z}) \setminus \{0\}$ for all $m \ge 0$, while $\widetilde{X}_m$ is independent of $\mathcal{F}_m$.

Define stopping times $0 \le \tau_1 < \tau_2 < \dots < \tau_J$ recursively by
$$
\tau_1 := \inf\{m \ge 0 : |Y_m|_d \ge d/13\}, \qquad
\tau_{j+1} := \inf\{m \ge \tau_j + 1 : |Y_m|_d \ge d/13\}.
$$
By Lemma 3.1 applied inductively starting from $m_0 = 0$ and then $m_0 = \tau_j + 1$, every gap satisfies $\tau_1 \le B_d$ and $\tau_{j+1} \le \tau_j + 1 + B_d$, hence $\tau_j \le j(B_d + 1) - 1 \le M - 1$ for all $1 \le j \le J$. Each $\tau_j$ is an $(\mathcal{F}_m)$-stopping time because $\{|Y_m|_d \ge d/13\} \in \mathcal{F}_m$.

Set $Z_m := f_i(Y_m)^{\mathbf{1}_{\{\widetilde{X}_m = 1\}}} \in [0, 1]$. Since $Z_m \le 1$ for all $m$ and $\tau_1 < \dots < \tau_J \le M - 1$ are distinct indices,
$$
\prod_{m=0}^{M-1} Z_m \le \prod_{j=1}^{J} Z_{\tau_j}.
$$
Crucially, for every $j < J$, we have $\tau_j + 1 \le \tau_J$, so $Z_{\tau_j}$ is $\mathcal{F}_{\tau_j + 1}$-measurable and therefore $\mathcal{F}_{\tau_J}$-measurable. Meanwhile, on each event $\{\tau_J = m\} \in \mathcal{F}_m$, the increment $\widetilde{X}_m$ is independent of $\mathcal{F}_m$ and equals $1$ with probability $2\theta(1-\theta)$, while $|Y_m|_d \ge d/13$ implies $f_i(Y_m) \le 1 - \delta_i$. Thus
$$
\mathbb{E}[Z_{\tau_J} \mid \mathcal{F}_{\tau_J}]
= 1 - 2\theta(1-\theta)\bigl(1 - f_i(Y_{\tau_J})\bigr)
\le 1 - 2\theta(1-\theta)\delta_i = 1 - \gamma_i(\theta).
$$
Taking conditional expectations by the tower property and inducting downward from $j = J$ to $j = 1$ proves (5). $\square$

### 3.3. Theorem 1: Logarithmic-time contraction for unconstrained, killed, and branch-damped operators

Let $\Lambda \subset \mathbb{R}$ be any countable height lattice closed under both translations $h \mapsto h \pm p$ and $h \mapsto h \pm (1 - p)$ (i.e., $\Lambda + p = \Lambda$ and $\Lambda + (1 - p) = \Lambda$, so both shifts act bijectively on $\Lambda$; for instance $\Lambda = L^{-1}\mathbb{Z}$ when $p = k/L$, or $\Lambda = \mathbb{Z} + p\mathbb{Z}$ in general). Consider the lifted Hilbert space $\mathcal{H} = H_0(\mathbb{Z}/d\mathbb{Z}) \otimes \ell^2(\Lambda)$ equipped with the canonical basis $\{\chi_\xi \otimes \delta_h : \xi \in (\mathbb{Z}/d\mathbb{Z})\setminus\{0\},\; h \in \Lambda\}$, where $\chi_\xi(x) = d^{-1/2} e(\xi x / d)$ and any $F \in \mathcal{H}$ expands as $F(x, h) = \sum_{\xi \neq 0} \widehat{F}(\xi, h) \chi_\xi(x)$. For each step $j \in \{0, \dots, L-1\}$, let $A_j \subset \Lambda$ be an arbitrary allowed height set with orthogonal projection $(\Pi_j F)(x, h) = \mathbf{1}_{A_j}(h) F(x, h)$, and let $W_{0, j}(h), W_{1, j}(h) \in [0, 1]$ be arbitrary height-dependent contractive branch weights. Define the single-step killed and branch-damped transfer operator
$$
\mathcal{T}_j := \Pi_{j+1} \Bigl((1-\theta) W_{0,j} (U_0 \otimes S_{-p}) + \theta e^{it} W_{1,j} (U_1 \otimes S_{1-p})\Bigr) \Pi_j,
\qquad
\mathcal{T}^{(L)} := \mathcal{T}_{L-1} \cdots \mathcal{T}_0,
\tag{6}
$$
where $(S_\alpha F)(x, h) = F(x, h + \alpha)$ and $(W_{b,j} F)(x, h) = W_{b,j}(h) F(x, h)$ applies the pre-branch weight at the starting height $h$ before shifting to $h + b - p$.

**Theorem 1 (Twist-uniform logarithmic-time contraction for killed and branch-damped operators).** *Let $d \ge 5$ with $\gcd(d, 6) = 1$, $\theta \in (0, 1)$, $t \in \mathbb{R}$, $p \in \mathbb{R}$, and $L \ge 1$. For any height sets $(A_j)_{j=0}^L$ and any contractive weights $W_{0,j}(h), W_{1,j}(h) \in [0, 1]$, the operator $\mathcal{T}^{(L)}$ on $H_0(\mathbb{Z}/d\mathbb{Z}) \otimes \ell^2(\Lambda)$ and the unlifted operator $P_{\theta, t}^L$ on $H_0(\mathbb{Z}/d\mathbb{Z})$ satisfy*
$$
\|\mathcal{T}^{(L)}\|_{2 \to 2}^2 \le \bigl(1 - \gamma_2(\theta)\bigr)^{J(L, d)},
\qquad
\sup_{t \in \mathbb{R}} \|P_{\theta, t}^L|_{H_0}\|_{2 \to 2}^2 \le \bigl(1 - \gamma_2(\theta)\bigr)^{J(L, d)},
\tag{7}
$$
*where $\gamma_2(\theta) = 2\theta(1-\theta)\sin^2(\pi/13)$ and $J(L, d) = \lfloor \lfloor L/2 \rfloor / (B_d + 1) \rfloor$. Consequently, with $J_0(\theta) = \lceil \frac{\log 4}{-\log(1-\gamma_2(\theta))} \rceil$, the $L^2$ operator-norm half-life satisfies*
$$
N_{1/2}(d; \theta) \le 2(B_d + 1) J_0(\theta) = O_\theta(\log d),
\tag{8}
$$
*with explicit constants $J_0(1/2) = 48$ and $J_0(\log_3 2) = 52$.*

*Proof.* Fix any vector $F \in \mathcal{H}$ and expand $(\mathcal{T}^{(L)} F)(x, h)$ along the $2^L$ binary paths $w = (w_0, \dots, w_{L-1}) \in \{0, 1\}^L$. Under the pullback action $(U_0 f)(x) = f(2^{-1} x)$ and $(U_1 f)(x) = f(2^{-1}(3x+1))$, composing step $j$ from $j = L-1$ down to $j = 0$ applies $w_0$ outermost (at starting height $h$) and maps $(x, h)$ to $(2^{-L}(3^k x + \beta_w), h + k - Lp)$, where $k = O_L(w)$, with explicit accumulated path weight (including both endpoint projections)
$$
W_h(w) := \left(\prod_{j=0}^{L} \mathbf{1}_{A_{L-j}}\bigl(h + D_j(w)\bigr)\right) \left(\prod_{j=0}^{L-1} W_{w_j, L-1-j}\bigl(h + D_j(w)\bigr)\right) \in [0, 1].
$$

Expanding $F(x, h) = \sum_{\eta \neq 0} \widehat{F}(\eta, h) \chi_\eta(x)$, each path $w$ of weight $k$ acts on the character $\chi_\eta$ via
$$
\chi_\eta\bigl(2^{-L}(3^k x + \beta_w)\bigr) = e(2^{-L}\eta \beta_w / d)\, \chi_{2^{-L} 3^k \eta}(x).
$$
Matching the output frequency $\xi = 2^{-L} 3^k \eta$ gives $\eta = 2^L 3^{-k}\xi$ and $2^{-L}\eta = 3^{-k}\xi$, yielding the exact Fourier–height formula
$$
(\widehat{\mathcal{T}^{(L)} F})(\xi, h)
= \sum_{k=0}^{L} p_{L, k} e^{i t k} \, m_{L,k,h}^{+}(3^{-k}\xi) \, \widehat{F}(2^L 3^{-k}\xi,\; h + k - Lp),
\tag{9}
$$
where $p_{L,k} = \binom{L}{k} \theta^k (1-\theta)^{L-k}$ and
$$
m_{L,k,h}^{+}(\zeta) := \mathbb{E}\!\left[ W_h(w) \, e(+\zeta \beta_w / d) \;\middle|\; O_L(w) = k \right].
$$
We bound $|m_{L,k,h}^{+}(\zeta)|^2$ uniformly in $h \in \Lambda$ by conditioning on the pair-sum sequence $\mathbf{X} = (X_0, \dots, X_{M-1})$ and, if $L = 2M + 1$ is odd, the final bit $b = w_{2M}$.

Conditional on $(\mathbf{X}, b)$ with $\sum_{r=0}^{M-1} X_r + b = k$, the orientations of all mixed pairs ($X_r = 1$) are mutually independent fair $\{ (1,0), (0,1) \}$ choices. Because every even height $h + D_{2r}(w)$ (including $h + D_L(w)$) depends only on $(\mathbf{X}, b)$ while each odd height $h + D_{2r+1}(w)$ depends only on $(\mathbf{X}, w_{2r})$, the path weight $W_h(w)$ factors completely over pairs:
$$
W_h(w) = G_h(\mathbf{X}, b) \prod_{r: X_r = 1} \alpha_{r,h}(\mathbf{X}; w_{2r}),
\qquad G_h(\mathbf{X}, b) \in [0, 1], \quad \alpha_{r,h}(\mathbf{X}; 0), \alpha_{r,h}(\mathbf{X}; 1) \in [0, 1].
$$
For each mixed pair $r$, conditional averaging over the two orientations yields
$$
\left| \frac{\alpha_{r,h}(\mathbf{X}; 1) + \alpha_{r,h}(\mathbf{X}; 0) e(+\zeta \psi_r / d)}{2} \right|
\le \max_{0 \le a, b_0 \le 1} \frac{|a + b_0 e(+\zeta \psi_r / d)|}{2}
= \max\bigl(\tfrac{1}{2}, |\cos(\pi \zeta \psi_r / d)|\bigr)
= f_1(\zeta \psi_r),
$$
where the equality holds because the convex function $(a, b_0) \mapsto |a + b_0 e^{i\phi}|/2$ on the unit square $[0,1]^2$ attains its maximum at one of the four vertices $\{0, \tfrac{1}{2}, \tfrac{1}{2}, |\cos(\phi/2)|\}$. Dropping $G_h(\mathbf{X}, b) \le 1$ and applying Jensen's inequality *inside the fixed-weight class* $\{O_L(w) = k\}$ gives the $h$-independent majorant
$$
|m_{L,k,h}^{+}(\zeta)|^2 \le R_k^\#(\zeta)
:= \mathbb{E}\!\left[ \prod_{r: X_r = 1} f_2(\zeta \psi_r) \;\middle|\; \sum_{r=0}^{M-1} X_r + \varepsilon b = k \right].
\tag{10}
$$

Returning to (9), apply Cauchy–Schwarz over $k$ against the probability weights $p_{L,k}$:
$$
\bigl|(\widehat{\mathcal{T}^{(L)} F})(\xi, h)\bigr|^2
\le \sum_{k=0}^{L} p_{L,k} \, R_k^\#(3^{-k}\xi) \, \bigl|\widehat{F}(2^L 3^{-k}\xi,\; h + k - Lp)\bigr|^2.
$$
Sum over all $\xi \in (\mathbb{Z}/d\mathbb{Z})\setminus\{0\}$ and $h \in \Lambda$. For each fixed $k$, change variables bijectively in both coordinates via $\eta = 2^L 3^{-k}\xi \in (\mathbb{Z}/d\mathbb{Z})\setminus\{0\}$ and $u = h + k - Lp \in \Lambda$ (bijective by translation invariance of $\Lambda$). Then $3^{-k}\xi = 2^{-L}\eta$ is completely independent of $k$, so Fubini's theorem yields
$$
\|\mathcal{T}^{(L)} F\|_2^2
\le \sum_{\eta \neq 0} \sum_{u \in \Lambda} \left( \sum_{k=0}^{L} p_{L,k} R_k^\#(2^{-L}\eta) \right) |\widehat{F}(\eta, u)|^2.
$$
Recombining the binomial mixture over $k$ restores independent $\operatorname{Bin}(2, \theta)$ pair sums $X_0, \dots, X_{M-1}$ and an independent $\operatorname{Bernoulli}(\theta)$ last bit $b$ (when $\varepsilon = 1$). Setting $\zeta_0 = 2^{-L}\eta \not\equiv 0 \pmod d$, we have
$$
\sum_{k=0}^{L} p_{L,k} R_k^\#(\zeta_0)
= \mathbb{E}\!\left[ \prod_{r=0}^{M-1} f_2\bigl(3^{\varepsilon b} \zeta_0 4^r 3^{\sum_{s=r+1}^{M-1} X_s}\bigr)^{\mathbf{1}_{\{X_r = 1\}}} \right].
$$
Conditional on $b \in \{0, 1\}$, reverse the index via $m = M - 1 - r$ and put $\widetilde{X}_m = X_{M-1-m}$, $Y_m = 3^{\varepsilon b} \zeta_0 4^{M-1-m} 3^{\sum_{u=0}^{m-1} \widetilde{X}_u} \bmod d$. Then $Y_0 = 4^{M-1} (3^{\varepsilon b} \zeta_0) \not\equiv 0 \pmod d$ and $Y_{m+1} \equiv 4^{-1} 3^{\widetilde{X}_m} Y_m \pmod d$. Applying Proposition 3.2 (with $i = 2$) to each branch $b \in \{0, 1\}$ and averaging with weights $(1-\theta, \theta)$ gives $\sum_k p_{L,k} R_k^\#(\zeta_0) \le (1 - \gamma_2(\theta))^{J(L, d)}$, proving the first inequality in (7).

For the unlifted operator $P_{\theta, t}^L$ on $H_0(\mathbb{Z}/d\mathbb{Z})$ (where nonzero height-independent functions do not lie in $\ell^2(\Lambda)$ when $\Lambda$ is infinite), repeating the exact same calculation without the $h$ coordinate—setting $W_h \equiv 1$ in (9), so $(\widehat{P_{\theta,t}^L f})(\xi) = \sum_{k=0}^L p_{L,k} e^{itk} m_{L,k}^+(3^{-k}\xi) \widehat{f}(2^L 3^{-k}\xi)$—gives $\|P_{\theta, t}^L f\|_2^2 \le \sum_{\eta \neq 0} (\sum_k p_{L,k} R_k^\#(2^{-L}\eta)) |\widehat{f}(\eta)|^2 \le (1 - \gamma_2(\theta))^{J(L, d)} \|f\|_2^2$ directly, proving the second inequality in (7) and (8). $\square$

### 3.4. Certified crossover comparison against `collatz_255` [4]

Theorem 1 asymptotically improves the $O_\theta((\log d)^2)$ operator-norm contraction half-life of `collatz_255` [4, Theorem 1] to $O_\theta(\log d)$ for every $\theta \in (0, 1)$. Because [4, Theorem 1] establishes two explicit squared-norm bounds at block length $n = \lceil \log_2 d \rceil$ ($K = n - 1$),
$$
\text{(sharper bound)}\quad 1 - \frac{\theta(1-\theta)}{(\sqrt{2} + \theta\sqrt{n-2})^2}
\qquad \le \qquad
\text{(simplified bound)}\quad 1 - \frac{\theta(1-\theta)}{n(1+\theta^2)},
$$
we certify finite crossovers against **both** bounds at the two benchmark slopes $\theta = 1/2$ and $\theta = \log_3 2$ in exact rational/dyadic arithmetic (`pkg_pair_flipping.exact_pair_flipping.verify_comparison`), across all three metrics (asymptotic per-step decay rate, half-life $N_{1/2}$, and uniform finite-length dominance for all $L \ge 2(B_d+1)$):
- **Against the simplified bound of [4]:** For both $\theta = 1/2$ and $\theta = \log_3 2$, the first win occurs at $d = 11$ and permanent dominance holds for every admissible $d \ge 65$ across all three metrics.
- **Against the sharper bound of [4]:** The first win again occurs at $d = 11$ in every metric for both slopes; permanent dominance holds for all admissible $d \ge 1\,025$ (per-step rate and half-life) and $d \ge 2\,051$ (all lengths) at $\theta = 1/2$, and for all admissible $d \ge 65$ (per-step rate), $d \ge 257$ (half-life), and $d \ge 131$ (all lengths) at $\theta = \log_3 2$. (At small $d$ or extreme $\theta$, e.g. $d = 65$ at $\theta = 1/2$ against the sharper bound or $\theta = 0.1$ against the simplified bound, [4] can still beat Theorem 1 before the logarithmic scaling overtakes the quadratic scaling.)

| $\theta$ | Target scale | Eligible $d$ | $n = \lceil \log_2 d \rceil$ | $B_d$ | Theorem 1 $N_{1/2}$ | [4] strong $N_{1/2}$ | [4] simplified $N_{1/2}$ |
|:---|---:|---:|---:|---:|---:|---:|---:|
| $1/2$ | $10^2$ | $101$ | $7$ | $2$ | $288$ | $245$ | $336$ |
| $1/2$ | $10^3$ | $1\,001$ | $10$ | $4$ | $480$ | $440$ | $690$ |
| $1/2$ | $10^6$ | $1\,000\,001$ | $20$ | $9$ | $960$ | $1\,380$ | $2\,760$ |
| $1/2$ | $10^{12}$ | $10^{12}+1$ | $40$ | $19$ | $1\,920$ | $4\,480$ | $11\,080$ |
| $1/2$ | $10^{30}$ | $10^{30}+1$ | $100$ | $48$ | $4\,704$ | $22\,400$ | $69\,300$ |
| $\log_3 2$ | $10^2$ | $101$ | $7$ | $2$ | $312$ | $329$ | $406$ |
| $\log_3 2$ | $10^3$ | $1\,001$ | $10$ | $4$ | $520$ | $610$ | $830$ |
| $\log_3 2$ | $10^6$ | $1\,000\,001$ | $20$ | $9$ | $1\,040$ | $1\,980$ | $3\,320$ |
| $\log_3 2$ | $10^{12}$ | $10^{12}+1$ | $40$ | $19$ | $2\,080$ | $6\,680$ | $13\,320$ |
| $\log_3 2$ | $10^{30}$ | $10^{30}+1$ | $100$ | $48$ | $5\,096$ | $34\,900$ | $83\,200$ |


---

## 4. Square-Root-Scale Equidistribution for Weighted, Barrier-Conditioned, and Laplace-Tilted Ensembles

The operator-norm estimate in Theorem 1 controls all frequencies simultaneously in $L^2$; for scalar expectations and residue probabilities of specific height-conditioned ensembles, applying Proposition 3.2 directly with $i = 1$ (without squaring) yields a sharper decay constant $\gamma_1(\theta) = 2\theta(1-\theta)(1 - \cos(\pi/13))$ and covers all even and odd lengths $L \ge 1$ in a single framework.

### 4.1. Contractive pair-factored potentials

Recall the decomposition $L = 2M + \varepsilon$ ($\varepsilon \in \{0, 1\}$), with adjacent pair sums $\mathbf{X} = (X_0, \dots, X_{M-1}) \in \{0, 1, 2\}^M$ and final unpaired bit $b = w_{2M}$ (taking $b = 0$ if $\varepsilon = 0$). A function $W : \{0, 1\}^L \to [0, 1]$ is called a **contractive pair-factored potential** if it admits a factorization
$$
W(w) = G(\mathbf{X}, b) \prod_{r:\, X_r = 1} \alpha_r(\mathbf{X}, b;\; w_{2r}),
\qquad
G(\mathbf{X}, b) \in [0, 1], \quad \alpha_r(\mathbf{X}, b; 0),\, \alpha_r(\mathbf{X}, b; 1) \in [0, 1].
\tag{11}
$$

**Lemma 4.1 (Closure of height-path weights under pair factorization).** *Fix any real slope $p \in \mathbb{R}$, any $(\mathbf{X}, b)$-measurable factor $\widetilde{G}(\mathbf{X}, b) \in [0, 1]$, and arbitrary step weights $g_j : \mathbb{R} \times \{0, 1\} \to [0, 1]$ ($0 \le j < L$) and terminal height factor $g_L : \mathbb{R} \to [0, 1]$. Then $W(w) = \widetilde{G}(\mathbf{X}, b)\, g_L(D_L(w)) \prod_{j=0}^{L-1} g_j(D_j(w), w_j)$ is a contractive pair-factored potential of the form (11).*

*Proof.* Every even height $D_{2r}(w) = \sum_{u < r}(X_u - 2p)$ ($0 \le r \le M$) and the terminal height $D_L(w) = \sum_{u < M} X_u + \varepsilon b - Lp$ depend only on $(\mathbf{X}, b)$. Each odd height $D_{2r+1}(w) = D_{2r}(w) + w_{2r} - p$ depends only on $(\mathbf{X}, w_{2r})$. On every constant pair ($X_r \in \{0, 2\}$), both bits $(w_{2r}, w_{2r+1}) = (X_r/2, X_r/2)$ are fixed by $X_r$, so their factor $g_{2r}(D_{2r}, w_{2r})\,g_{2r+1}(D_{2r+1}, w_{2r+1}) \in [0, 1]$ folds into $G(\mathbf{X}, b)$, together with $\widetilde{G}(\mathbf{X}, b)$, $g_L(D_L)$, and (if $\varepsilon = 1$) $g_{2M}(D_{2M}, b)$. On every mixed pair ($X_r = 1$), $w_{2r+1} = 1 - w_{2r}$, so setting $\alpha_r(\mathbf{X}, b; u) := g_{2r}(D_{2r}(\mathbf{X}), u)\,g_{2r+1}(D_{2r}(\mathbf{X}) + u - p, 1 - u) \in [0, 1]$ gives (11). $\square$

In particular, Lemma 4.1 encompasses all of the following ensembles and weights simultaneously (for all even and odd $L \ge 1$):
- Fixed-weight words $\Omega_{L,k} = \{O_L(w) = k\}$ (since $O_L(w) = \sum_r X_r + \varepsilon b$ is $(\mathbf{X}, b)$-measurable);
- Ballot-surviving canonical rotations $E_0(L, k) = \{w \in \Omega_{L,k} : D_j(w) \ge 0 \text{ for } 0 \le j \le L\}$;
- Strictly positive bridges $\{w \in \Omega_{L,k} : D_j(w) > 0 \text{ for } 1 \le j < L\}$, arbitrary moving Terras barriers $\{D_j(w) \ge h_j\}$ or $\{D_j(w) \le h_j\}$, and two-sided height corridors $\{a_j \le D_j(w) \le b_j\}$;
- Negative exponential tilts $W_\lambda(w) = \mathbf{1}_{E_0}(w)\, e^{-\lambda A_D(w)}$ for every $\lambda \ge 0$, because $d_*(w) = 0$ on $E_0(L, k)$ implies $A_D(w) = \sum_{j=0}^{L-1} w_j 3^{-D_j(w)}$ and hence $\mathbf{1}_{E_0}(w)\,e^{-\lambda A_D(w)} = \mathbf{1}_{\{O_L(w) = k\}}\, \mathbf{1}_{\{D_L(w) \ge 0\}} \prod_{j=0}^{L-1} \bigl(\mathbf{1}_{\{D_j(w) \ge 0\}} e^{-\lambda w_j 3^{-D_j(w)}}\bigr)$ with every factor in $[0, 1]$;
- Any intersection of the above with a pair-measurable event $\{B(\mathbf{X}, b) \ge u\}$ (used in Section 5).

### 4.2. Theorem 2: Square-root-scale Fourier, $L^\infty$, TV, and conditional Laplace equidistribution

**Theorem 2 (Square-root-scale equidistribution for contractive pair-factored ensembles).** *Let $d \ge 5$ with $\gcd(d, 6) = 1$, $\theta \in (0, 1)$, and $L \ge 1$, and set $\gamma_1(\theta) = 2\theta(1-\theta)(1 - \cos(\pi/13))$ and $a_1(\theta) = -\log(1 - \gamma_1(\theta))$.*
1. *(Fourier decay)* *For every contractive pair-factored potential $W : \{0, 1\}^L \to [0, 1]$ and every $\zeta \in (\mathbb{Z}/d\mathbb{Z}) \setminus \{0\}$,*
   $$
   \bigl|\mathbb{E}_\theta\!\left[W(w)\, e(-\zeta \beta_w / d)\right]\bigr|
   \le \bigl(1 - \gamma_1(\theta)\bigr)^{J(L, d)}.
   \tag{12}
   $$
2. *(All-residue $L^\infty$ and total-variation equidistribution)* *Let $E \subset \{0, 1\}^L$ be any event whose indicator $\mathbf{1}_E$ is contractive pair-factored with $q_E := \mathbb{P}_\theta(E) > 0$. Then*
   $$
   \max_{r \in \mathbb{Z}/d\mathbb{Z}} \bigl|d\,\mathbb{P}_\theta(\beta_w \equiv r \pmod d \mid E) - 1\bigr|
   \le \frac{d - 1}{q_E} \bigl(1 - \gamma_1(\theta)\bigr)^{J(L, d)},
   \tag{13}
   $$
   $$
   d_{\mathrm{TV}}\bigl(\operatorname{Law}(\beta_w \bmod d \mid E),\, U_d\bigr)
   \le \frac{\sqrt{d - 1}}{2 q_E} \bigl(1 - \gamma_1(\theta)\bigr)^{J(L, d)}.
   \tag{14}
   $$
   *In particular, for any family of events $(E_L)$ with polynomial survival $q_{E_L} \ge L^{-C_0}$ (including $\Omega_{L,k}$ with $q_{\Omega_{L,k}} = p_{L,k}$ and $E_0(L, k)$ with $q_{E_0} \ge L^{-1} p_{L,k}$ at $\theta = k/L$), the relative $L^\infty$ error (13) vanishes uniformly over all $d \le \exp(c\sqrt{L})$ coprime to $6$ for every $c < c_{\max}(\theta) := \sqrt{(\log 2)\, a_1(\theta)}$ ($c_{\max}(1/2) \approx 0.100721$, $c_{\max}(\log_3 2) \approx 0.097182$), and the total-variation error (14) vanishes throughout $c < \sqrt{2}\,c_{\max}(\theta)$.*
3. *(Uniform-in-$\lambda$ additive conditional Laplace equidistribution on $E_0$)* *For $E_0 = E_0(L, k)$ with $p = k/L$ and $q_{E_0} = \mathbb{P}_\theta(E_0) > 0$, put $\varepsilon := \frac{d - 1}{q_{E_0}} (1 - \gamma_1(\theta))^{J(L, d)}$. Whenever $\varepsilon < 1$, every residue $r \in \mathbb{Z}/d\mathbb{Z}$ satisfies $\mathbb{P}_\theta(\beta_w \equiv r \mid E_0) \ge (1 - \varepsilon)/d > 0$ and*
   $$
   \sup_{\lambda \ge 0} \max_{r \in \mathbb{Z}/d\mathbb{Z}}
   \Bigl| \mathbb{E}_\theta\!\left[e^{-\lambda A_D(w)} \;\middle|\; E_0,\, \beta_w \equiv r \pmod d\right]
   - \mathbb{E}_\theta\!\left[e^{-\lambda A_D(w)} \;\middle|\; E_0\right] \Bigr|
   \le \frac{2\varepsilon}{1 - \varepsilon}.
   \tag{15}
   $$

*Proof.*
**(1)** Condition $\mathbb{E}_\theta[W(w) e(-\zeta \beta_w / d)]$ on $(\mathbf{X}, b)$. By equation (1) and the factorization (11), the mixed-pair orientations are conditionally independent fair choices, so the conditional expectation factors over $\{r : X_r = 1\}$. Applying the unit-square vertex bound $\max_{a, b_0 \in [0, 1]} \frac{1}{2}|a + b_0 e(-\zeta \psi_r / d)| = f_1(\zeta \psi_r)$ at each mixed pair and dropping $G(\mathbf{X}, b) \le 1$ yields
$$
\bigl|\mathbb{E}_\theta[W(w) e(-\zeta \beta_w / d)]\bigr|
\le \mathbb{E}_\theta\!\left[ \prod_{r=0}^{M-1} f_1\bigl(3^{\varepsilon b} \zeta 4^r 3^{\sum_{s=r+1}^{M-1} X_s}\bigr)^{\mathbf{1}_{\{X_r = 1\}}} \right].
$$
Conditioning on $b \in \{0, 1\}$, reversing the pair index via $m = M - 1 - r$, and applying Proposition 3.2 with $i = 1$ (since $3^{\varepsilon b}\zeta \not\equiv 0 \pmod d$) gives (12).

**(2)** Discrete Fourier inversion on $\mathbb{Z}/d\mathbb{Z}$ gives, for every $r \in \mathbb{Z}/d\mathbb{Z}$,
$$
d\,\mathbb{P}_\theta(\beta_w \equiv r \mid E) - 1
= \frac{1}{q_E} \sum_{\zeta = 1}^{d-1} e(\zeta r / d)\, \mathbb{E}_\theta\!\left[\mathbf{1}_E(w)\, e(-\zeta \beta_w / d)\right],
$$
which directly implies (13) by the triangle inequality and (12). For (14), Cauchy–Schwarz and Parseval give
$$
4 d_{\mathrm{TV}}^2\bigl(\operatorname{Law}(\beta_w \bmod d \mid E), U_d\bigr)
\le \chi^2\bigl(\operatorname{Law}(\beta_w \bmod d \mid E), U_d\bigr)
= \frac{1}{q_E^2} \sum_{\zeta = 1}^{d-1} \bigl|\mathbb{E}_\theta[\mathbf{1}_E(w)\, e(-\zeta \beta_w / d)]\bigr|^2
\le \frac{d - 1}{q_E^2} (1 - \gamma_1(\theta))^{2 J(L, d)}.
$$
Taking square roots proves (14). For $d \le \exp(c\sqrt{L})$, let $D_L := \exp(c\sqrt{L})$. By monotonicity of $B_d$ and $J(L, d)$ in $d$, whenever $D_L > 13$ we have $B_d + 1 \le B_{\lceil D_L \rceil} + 1 \le \frac{c\sqrt{L}}{2\log 2} + 2$, and therefore
$$
J(L, d) \ge J(L, \lceil D_L \rceil) \ge \left\lfloor \frac{\lfloor L/2 \rfloor}{\frac{c\sqrt{L}}{2\log 2} + 2} \right\rfloor = \frac{\log 2}{c}\sqrt{L} - O_c(1)
$$
uniformly over all admissible $d \le \exp(c\sqrt{L})$ (for fixed small $d$, $J(L, d)$ grows linearly in $L$ and is strictly larger). Hence $d\,(1 - \gamma_1(\theta))^{J(L, d)} \le O_{\theta, c}(1)\exp\!\bigl((c - \frac{(\log 2) a_1(\theta)}{c})\sqrt{L}\bigr)$ decays stretched-exponentially whenever $c^2 < (\log 2) a_1(\theta)$, dominating any polynomial $q_{E_L}^{-1} \le L^{C_0}$ (and similarly $\sqrt{d}\,(1 - \gamma_1(\theta))^{J(L, d)}$ decays stretched-exponentially whenever $c^2 < 2(\log 2) a_1(\theta)$). (For $E_0(L, k)$, every word $w \in \Omega_{L,k}$ has at least one cyclic rotation minimizing $D_j$, so $|E_0(L, k)| \ge |\Omega_{L,k}|/L$ even when $\gcd(L, k) > 1$.)

**(3)** Fix $\lambda \ge 0$ and $r \in \mathbb{Z}/d\mathbb{Z}$. Let $W_\lambda(w) = \mathbf{1}_{E_0}(w) e^{-\lambda A_D(w)} \in [0, 1]$, which is contractive pair-factored by Lemma 4.1. Put $D := q_{E_0}$, $N := \mathbb{E}_\theta[W_\lambda] \in [0, D]$, $D_r := d\,\mathbb{P}_\theta(E_0 \cap \{\beta_w \equiv r\})$, and $N_r := d\,\mathbb{E}_\theta[W_\lambda \mathbf{1}_{\{\beta_w \equiv r\}}]$. Applying Fourier inversion and (12) to both $\mathbf{1}_{E_0}$ and $W_\lambda$ yields $|D_r - D| \le \varepsilon D$ and $|N_r - N| \le \varepsilon D$. Because $\varepsilon < 1$, we have $D_r \ge (1 - \varepsilon)D > 0$, and therefore
$$
\left| \frac{N_r}{D_r} - \frac{N}{D} \right|
= \frac{\bigl|(N_r - N) - (N/D)(D_r - D)\bigr|}{D_r}
\le \frac{\varepsilon D + 1 \cdot \varepsilon D}{(1 - \varepsilon) D}
= \frac{2\varepsilon}{1 - \varepsilon},
$$
independently of $\lambda \ge 0$ and $r \in \mathbb{Z}/d\mathbb{Z}$. $\square$

*Remark 4.2 (Exact and nonvacuous numerical checks).* Across $5\,607$ scalar test cases in `pkg_pair_flipping.numeric_diagnostics` ($4\,968$ positive-mass cases across $\Omega_{L,k}$, $E_0$, strict positivity, Terras barriers, corridors, Laplace tilts $\lambda \in \{0.1, 1.0, 5.0\}$, proxy events, and mixed-weight potentials; $4\,032$ exact rational distance checks), zero violations occur, with maximum ratios `fourier/stopping = 0.3390`, `L^inf/bound = 0.1881`, and `TV/bound = 0.2471`. Because $\varepsilon < 1$ requires large $L$ at moderate $d$, `verify_conditional_laplace` additionally runs a deterministic floating-point ballot dynamic program at $L = 2\,048$, $k = 1\,024$ ($\theta = 1/2$), $d = 5$ (cross-checked against the exact Catalan–binomial mass formula): there $q_{E_0} = \frac{1}{1025}\binom{2048}{1024}2^{-2048} \approx 1.71988 \times 10^{-5}$, $\varepsilon \approx 0.072081 < 1$, and Theorem 2(3) gives the nonvacuous uniform additive bound $\frac{2\varepsilon}{1-\varepsilon} \approx 0.155361$, while the numerically computed conditional Laplace deviations across all five residues round to $0.0$ in IEEE-754 double precision for $\lambda \in \{0.1, 1.0, 5.0\}$.

---

## 5. Two-Sided Archimedean Bracket and Joint Modular–Archimedean Cycle Decoupling

For any word $w \in \{0, 1\}^L$ ($L = 2M + \varepsilon$) and slope $p \in [0, 1]$, recall the occupation statistic $A_D(w) = \sum_{j=0}^{L-1} w_j 3^{-(D_j(w) - d_*(w))}$ of [5], where $d_*(w) = \min_{0 \le j < L} D_j(w)$. Because $A_D(w)$ depends on both even and odd heights (and through $d_*(w)$ on the global minimum over all indices), its upper-level sets $\{A_D(w) \ge t\}$ are not directly pair-sum measurable. Grouping ones onto the even-indexed lattice produces a deterministic two-sided proxy that *is* $(\mathbf{X}, b)$-measurable.

Define the even-index minimum height and pair-grouped occupation statistic
$$
e_*(\mathbf{X}) := \min_{0 \le r < M + \varepsilon} D_{2r}(\mathbf{X}),
\qquad
B(\mathbf{X}, b) := \sum_{r=0}^{M-1} X_r \, 3^{-(D_{2r}(\mathbf{X}) - e_*(\mathbf{X}))} + \varepsilon \, b \, 3^{-(D_{2M}(\mathbf{X}) - e_*(\mathbf{X}))}.
\tag{16}
$$
Both $e_*(\mathbf{X})$ and $B(\mathbf{X}, b)$ depend exclusively on $(\mathbf{X}, b)$, never on mixed-pair orientations.

**Theorem 3 (Two-sided archimedean bracket and joint modular–archimedean decoupling).**
1. *(Deterministic two-sided bracket)* *For every $L \ge 1$ (even or odd), every $w \in \{0, 1\}^L$, and every $p \in [0, 1]$,*
   $$
   c_p\, B(\mathbf{X}, b) \le A_D(w) \le 3^p\, B(\mathbf{X}, b),
   \qquad
   c_p := \frac{3^{-p} + 1/3}{2} \ge \frac{1}{3}.
   \tag{17}
   $$
2. *(Joint decoupling)* *Let $d \ge 5$ with $\gcd(d, 6) = 1$, $\theta \in (0, 1)$, and let $E \subset \{0, 1\}^L$ be any contractive pair-factored event with $q_E = \mathbb{P}_\theta(E) > 0$. Then for every $t > 0$ and every $r \in \mathbb{Z}/d\mathbb{Z}$,*
   $$
   \frac{1}{d}\mathbb{P}_\theta\!\left(A_D \ge 3^p c_p^{-1} t \mid E\right) - \frac{d-1}{d q_E}(1 - \gamma_1(\theta))^{J(L, d)}
   \;\le\; \mathbb{P}_\theta\!\left(A_D \ge t,\; \beta_w \equiv r \mid E\right)
   \;\le\; \frac{1}{d}\mathbb{P}_\theta\!\left(A_D \ge c_p 3^{-p} t \mid E\right) + \frac{d-1}{d q_E}(1 - \gamma_1(\theta))^{J(L, d)}.
   \tag{18}
   $$
3. *(Joint cycle-spike tail bound via `collatz_256` [5])* *Let $p = k/L \in [1/3, 2/3]$ and take $\theta = p$. Using the external exponential-tail theorem [5, Theorem 2] ($\mathbb{P}(A_D(w) \ge u \mid \Omega_{L,k}) \le C e^{-c u}$ for absolute constants $C, c > 0$ uniformly in $L, k$ with $k/L \in [1/3, 2/3]$ and $u \ge 0$) and setting $c_1(p) := c \cdot c_p 3^{-p} \ge c / (3 \cdot 3^{2/3})$, we have for every $t > 0$ and every $r \in \mathbb{Z}/d\mathbb{Z}$:*
   $$
   \mathbb{P}\!\left(A_D(w) \ge t,\; \beta_w \equiv r \pmod d \;\middle|\; E\right)
   \le \frac{C_E}{d} e^{-c_1(p) t} + \frac{1}{q_E}\bigl(1 - \gamma_1(p)\bigr)^{J(L, d)},
   \tag{19}
   $$
   *where $(E, C_E) = (\Omega_{L,k}, C)$ or $(E_0(L, k), C L)$. In particular, the modular error term is strictly smaller than the displayed exponential tail upper bound $\frac{C_E}{d} e^{-c_1(p) t}$ whenever $\log d + c_1(p) t + \log\!\bigl(\frac{1}{C_E q_E}\bigr) < a_1(p) J(L, d)$ (note that this compares against the upper bound, not the true tail probability, and that (18)–(19) yield joint tail comparisons at rescaled thresholds $3^p c_p^{-1} t$ and $c_p 3^{-p} t$ rather than an asymptotic equivalence at the same threshold $t$). Whenever $0 < \Delta_{\log} = L\log 2 - k\log 3 \le 1$, [5, Theorem 1] converts $x_{\min}(w) \ge m_0$ into $A_D(w) \ge 3(1 - e^{-\Delta_{\log}}) m_0$, bounding the joint probability of a large cycle minimum and a fixed residue modulo $d$ across the same regime.*

*Proof.*
**(1)** First compare the minima $d_*(w)$ and $e_*(\mathbf{X})$. Since $\{2r : 0 \le r < M + \varepsilon\} \subset \{0, \dots, L-1\}$, we have $d_*(w) \le e_*(\mathbf{X})$. Conversely, every odd index $2r + 1 < L$ satisfies $2r < L$ and $D_{2r+1}(w) = D_{2r}(w) + w_{2r} - p \ge D_{2r}(w) - p \ge e_*(\mathbf{X}) - p$. Hence $0 \le e_*(\mathbf{X}) - d_*(w) \le p$, which gives
$$
3^{-p} \le 3^{d_*(w) - e_*(\mathbf{X})} \le 1.
$$
Factor $3^{d_*(w) - e_*(\mathbf{X})}$ out of $A_D(w)$ and group by pairs:
$$
A_D(w) = 3^{d_*(w) - e_*(\mathbf{X})} \left(
\sum_{r=0}^{M-1} \bigl(w_{2r} 3^{-(D_{2r} - e_*)} + w_{2r+1} 3^{-(D_{2r+1} - e_*)}\bigr)
+ \varepsilon\, b\, 3^{-(D_{2M} - e_*)} \right).
$$
Compare each summand with the corresponding term of $B(\mathbf{X}, b)$ using $D_{2r+1} = D_{2r} + w_{2r} - p$:
- $(w_{2r}, w_{2r+1}) = (0, 0)$ ($X_r = 0$): both summands vanish.
- $(w_{2r}, w_{2r+1}) = (1, 0)$ ($X_r = 1$): exact ratio $1$.
- $(w_{2r}, w_{2r+1}) = (0, 1)$ ($X_r = 1$): $D_{2r+1} = D_{2r} - p$, so the summand is $3^p \cdot 3^{-(D_{2r} - e_*)}$, ratio $3^p$.
- $(w_{2r}, w_{2r+1}) = (1, 1)$ ($X_r = 2$): $D_{2r+1} = D_{2r} + 1 - p$, so the summand is $(1 + 3^{p-1}) 3^{-(D_{2r} - e_*)} = \frac{1 + 3^{p-1}}{2} \cdot 2 \cdot 3^{-(D_{2r} - e_*)}$, ratio $\frac{1 + 3^{p-1}}{2}$.
- Unpaired tail bit ($\varepsilon = 1$): exact ratio $1$.

For all $p \in [0, 1]$, we have $\frac{1 + 3^{p-1}}{2} \le 1 \le 3^p$. Multiplying the termwise upper ratio $3^p$ by $3^{d_* - e_*} \le 1$ yields $A_D(w) \le 3^p B(\mathbf{X}, b)$; multiplying the termwise lower ratio $\frac{1 + 3^{p-1}}{2}$ by $3^{d_* - e_*} \ge 3^{-p}$ yields $A_D(w) \ge 3^{-p}\frac{1 + 3^{p-1}}{2} B(\mathbf{X}, b) = c_p B(\mathbf{X}, b)$. Since $3^{-p} \ge 1/3$ on $[0, 1]$, $c_p \ge 1/3$.

**(2)** By (17), $\{B(\mathbf{X}, b) \ge t/c_p\} \subseteq \{A_D(w) \ge t\} \subseteq \{B(\mathbf{X}, b) \ge 3^{-p} t\}$. Multiplying $\mathbf{1}_E$ by the $(\mathbf{X}, b)$-measurable indicator $\mathbf{1}_{\{B(\mathbf{X}, b) \ge u\}}$ preserves the contractive pair-factored form (11). Applying Fourier inversion and Theorem 2(1) to $E \cap \{B(\mathbf{X}, b) \ge 3^{-p} t\}$ gives
$$
\mathbb{P}_\theta(A_D \ge t,\; \beta_w \equiv r \mid E)
\le \mathbb{P}_\theta(B(\mathbf{X}, b) \ge 3^{-p} t,\; \beta_w \equiv r \mid E)
\le \frac{1}{d}\mathbb{P}_\theta(B(\mathbf{X}, b) \ge 3^{-p} t \mid E) + \frac{d-1}{d q_E}(1 - \gamma_1(\theta))^{J(L, d)},
$$
and $B(\mathbf{X}, b) \ge 3^{-p} t \implies A_D(w) \ge c_p 3^{-p} t$ yields the upper bound in (18). The lower bound follows identically from $E \cap \{B(\mathbf{X}, b) \ge t/c_p\}$ and $A_D(w) \ge 3^p c_p^{-1} t \implies B(\mathbf{X}, b) \ge t/c_p$.

**(3)** Under $\mathbb{P}_p$, conditioning on $\Omega_{L,k}$ (resp. $E_0(L, k)$) produces the uniform measure on $\Omega_{L,k}$ (resp. $E_0(L, k)$). By [5, Theorem 2], for $p = k/L \in [1/3, 2/3]$, $\mathbb{P}(A_D \ge u \mid \Omega_{L,k}) \le C e^{-c u}$ for all $u \ge 0$; since $|E_0(L, k)| \ge |\Omega_{L,k}|/L$, we also have $\mathbb{P}(A_D \ge u \mid E_0) \le C L e^{-c u}$. Substituting $u = c_p 3^{-p} t$ into (18) gives (19). $\square$

### 5.1. Exact zero-float bracket and control-domain certificates

`pkg_pair_flipping.exact_pair_flipping` certifies (17) via exact 128-bit outward integer enclosures for $3^{1/q}$ (resolving any tie modulo the irreducible polynomial $x^q - 3$) across $17\,545$ words in $15$ pairs $(L, k)$ up to $(16, 10)$ with zero lower or upper ties, plus $210$ joint-decoupling configurations ($3\,330$ exact residue inequalities across $(10,6)$–$(14,9)$). It also certifies (17) on all $88$ rotations of $8$ positive integer cycles of $T_5$ and $T_7$ (from OEIS `A039512`, confirming that listed seeds $13, 17, 83$ merge into the catalog minima $19$ for $T_5$ and $5$ for $T_7$) and $3$ positive rational cycles of $T$ in $\mathbb{Q}_{\mathrm{odd},3}$ (`19/55` with minimum `7/55`, `1/5`, and `1/13`). Representative bracket rows appear below (outward endpoints truncated to $8$ decimals):

| $(L, k)$ | Words | Observed $\min(A_D/B)$ | Observed $\max(A_D/B)$ | Theoretical $c_p$ | Theoretical $3^p$ | Minimizing word |
|:---|---:|---:|---:|---:|---:|:---|
| $(2, 1)$ | $2$ | $1.00000000$ | $1.00000000$ | $0.45534180$ | $1.73205080$ | `10` |
| $(3, 1)$ | $3$ | $1.00000000$ | $1.00000000$ | $0.51334730$ | $1.44224957$ | `100` |
| $(5, 3)$ | $10$ | $0.73486535$ | $1.01320443$ | $0.42530759$ | $1.93318204$ | `01110` |
| $(6, 4)$ | $15$ | $0.78996744$ | $1.06698297$ | $0.40704159$ | $2.08008382$ | `111001` |
| $(8, 5)$ | $56$ | $0.71044430$ | $1.02524763$ | $0.41830060$ | $1.98701334$ | `11110001` |
| $(10, 6)$ | $210$ | $0.67614731$ | $1.11749997$ | $0.42530759$ | $1.93318204$ | `1110110001` |
| $(12, 8)$ | $495$ | $0.69202716$ | $1.16358915$ | $0.40704159$ | $2.08008382$ | `111100111001` |
| $(14, 9)$ | $2\,002$ | $0.66150451$ | $1.11807018$ | $0.41341214$ | $2.02637960$ | `11110011110001` |
| $(16, 10)$ | $8\,008$ | $0.63774858$ | $1.15318818$ | $0.41830060$ | $1.98701334$ | `1111000111101100` |

---

## 6. Zero-Gap Averaged Composite Large-Sieve Equidistribution on $E_0$

In a direct Montgomery–Vaughan large sieve on $E_0(L, k)$ for $p = k/L \in [1/2, \log_3 2]$, the integer support of $\beta_w$ is contained in $[0, L 2^{L-1}]$ (and is strictly smaller at slopes $p < \log_3 2$, e.g. $O(2^L)$ at $p = 1/2$), while $|E_0| \ge (\sqrt{2}\,L^{3/2})^{-1} 2^{H(p)L}$ (where $H(p) = -p\log_2 p - (1-p)\log_2(1-p)$). For *prime* moduli $q \le Q$, the resulting $L^2$ average vanishes throughout $2^{(1-H(p)+\varepsilon)L} \le Q \le 2^{(H(p)-\varepsilon)L}$, but for *composite* moduli $q \le Q$ every small divisor $d \mid q$ enters the primitive Fourier sum weighted by $1/d$, leaving a massive intermediate gap $d \in (\exp(c\sqrt{L}),\, 2^{(1-H(p))L}]$ where neither pointwise Fourier bounds nor the full-length large sieve is small.

Splitting words of $E_0$ at a divisor-adapted suffix length $L_0 = 2\log_2 D$ eliminates this gap completely in the mean-square average.

### 6.1. Theorem 4: Zero-gap averaged composite equidistribution

For $p \in [1/2, \log_3 2]$, recall $H(p) \in [H(\log_3 2), 1]$ ($H(\log_3 2) \approx 0.949956$), $\gamma_2(p) = 2p(1-p)\sin^2(\pi/13)$, $a_2(p) = -\log(1 - \gamma_2(p))$, and set
$$
c_0(p) := \sqrt{\frac{a_2(p) \log 2}{2 H(p)}},
\qquad
c_*(p) := \bigl(2 H(p) - 1\bigr) c_0(p).
\tag{20}
$$
Numerically, $c_0(1/2) = c_*(1/2) \approx 0.100346$, while $c_0(\log_3 2) \approx 0.099313$ and $c_*(\log_3 2) \approx 0.089373$.

**Theorem 4 (Zero-gap averaged composite Large-Sieve equidistribution on $E_0$).** *Let $L \ge 10$ and $k \in \mathbb{Z}$ satisfy $p = k/L \in [1/2, \log_3 2]$. Let $\mu_{E_0}$ denote the uniform probability law of $\beta_w$ on $E_0 = E_0(L, k)$. Then for every $Q \ge 1$,*
$$
\frac{1}{Q} \sum_{\substack{q \le Q \\ (q, 6) = 1}} 4 d_{\mathrm{TV}}^2\bigl(\mu_{E_0} \bmod q,\; U_q\bigr)
\le 100 L^3 e^{-c_*(p)\sqrt{L}} + 12 L^{5/2}\!\left(2^{(1/2 - H(p))L} + Q\, 2^{-H(p)L}\right).
\tag{21}
$$
*In particular, for every $\varepsilon > 0$, the mean-square average over all coprime moduli $q \le Q$ (composite and prime alike, with zero divisor exclusions from the average) tends to $0$ uniformly throughout $1 \le Q \le 2^{(H(p) - \varepsilon)L}$.*

*Proof.* We break the proof into five steps.

**Step 1 (Primitive-divisor reduction and Stirling survival lower bound).** By Cauchy–Schwarz and Parseval, for each $q \ge 1$ with $\gcd(q, 6) = 1$,
$$
4 d_{\mathrm{TV}}^2(\mu_{E_0} \bmod q, U_q)
\le \sum_{r=1}^{q-1} |\widehat{\mu}_{E_0}(r/q)|^2
= \sum_{\substack{1 < d \mid q}} \sum_{\substack{1 \le a \le d \\ (a, d) = 1}} |\widehat{\mu}_{E_0}(a/d)|^2,
$$
where $\widehat{\mu}_{E_0}(\alpha) = |E_0|^{-1} \sum_{w \in E_0} e(\alpha \beta_w)$ (for $q = 1$ the sum is empty and equals $0$). Averaging over all $q \le Q$ with $\gcd(q, 6) = 1$ and noting that each admissible $d > 1$ has at most $\lfloor Q/d \rfloor \le Q/d$ multiples $q \le Q$ coprime to $6$ yields
$$
\mathcal{A}(Q) := \frac{1}{Q} \sum_{\substack{q \le Q \\ (q, 6) = 1}} 4 d_{\mathrm{TV}}^2(\mu_{E_0} \bmod q, U_q)
\le \sum_{\substack{1 < d \le Q \\ (d, 6) = 1}} \frac{1}{d} \sum_{\substack{1 \le a \le d \\ (a, d) = 1}} |\widehat{\mu}_{E_0}(a/d)|^2.
\tag{22}
$$
For $L \ge 10$ and $p = k/L \in [1/2, \log_3 2]$, we have $k \ge 5$ and $L - k \ge 4$. By Robbins's refinement of Stirling's formula,
$$
p_{L, k} = \binom{L}{k} p^k (1-p)^{L-k}
\ge \frac{\exp\!\bigl(-\frac{1}{12k} - \frac{1}{12(L-k)}\bigr)}{\sqrt{2\pi L p(1-p)}}
\ge \frac{e^{-3/80}}{\sqrt{\pi L / 2}}
> \frac{1}{\sqrt{2L}}.
$$
Because every word in $\Omega_{L,k}$ has at least one cyclic rotation in $E_0$, we have $|E_0| \ge |\Omega_{L,k}|/L = (p_{L,k}/L) 2^{H(p)L} \ge (\sqrt{2}\,L^{3/2})^{-1} 2^{H(p)L}$ and $q_{E_0} = \mathbb{P}_p(E_0) \ge (\sqrt{2}\,L^{3/2})^{-1}$.

Set $Q_0 := \exp(c_0(p)\sqrt{L})$. Note that $c_0(p) < (\log 2)/2$ on $[1/2, \log_3 2]$, so $Q_0 < 2^{L/2}$ for all $L \ge 1$. If $Q_0 < 13$, then $c_*(p)\sqrt{L} = (2H(p) - 1)\log Q_0 < \log 13$, so $100 L^3 e^{-c_*(p)\sqrt{L}} > 100 L^3 / 13 > 4 \ge \mathcal{A}(Q)$ immediately (since every summand satisfies $4 d_{\mathrm{TV}}^2 \le 4$). We may therefore assume $Q_0 \ge 13$ for the remainder of the proof, and partition the sum (22) into three exhaustive ranges: Range I ($1 < d \le \min(Q, Q_0)$), Range II ($Q_0 < d \le \min(Q, 2^{L/2})$), and Range III ($2^{L/2} < d \le Q$, empty if $Q \le 2^{L/2}$).

**Step 2 (Range I: $1 < d \le \min(Q, Q_0)$ via Theorem 2).** For every $d \le Q_0$ with $\gcd(d, 6) = 1$ and $(a, d) = 1$, Theorem 2(1) gives $|\widehat{\mu}_{E_0}(a/d)|^2 \le q_{E_0}^{-2}(1 - \gamma_1(p))^{2 J(L, d)}$. Writing $t = 2p(1-p) \in (0, 1/2]$ and $\alpha = \pi/13$, we have the exact algebraic identity
$$
(1 - \gamma_2(p)) - (1 - \gamma_1(p))^2 = t(1 - t)(1 - \cos\alpha)^2 > 0,
\tag{23}
$$
hence $(1 - \gamma_1(p))^2 < 1 - \gamma_2(p) = e^{-a_2(p)}$. Since $J(L, d) \ge J(L, Q_0)$, $\varphi(d)/d \le 1$, and $q_{E_0}^{-2} \le 2 L^3$, summing over $1 < d \le \min(Q, Q_0)$ gives
$$
\mathcal{A}_{\mathrm{I}} \le 2 L^3 Q_0\, e^{-a_2(p) J(L, Q_0)}.
$$
Put $x = \log_2 Q_0 = c_0(p)\sqrt{L} / \log 2$. Because $Q_0 \ge 13$, we have $B_{Q_0} = \lceil \frac{1}{2}\log_2(Q_0/13)\rceil \le x/2$, whence
$$
J(L, Q_0) = \left\lfloor \frac{\lfloor L/2 \rfloor}{B_{Q_0} + 1} \right\rfloor
\ge \frac{L - 1}{x + 2} - 1
= \frac{L}{x} - \frac{2L + x}{x(x + 2)} - 1
\ge \frac{L}{x} - D_p,
\qquad
D_p := 2 + \frac{2(\log 2)^2}{c_0(p)^2}.
$$
Substituting $x = c_0(p)\sqrt{L}/\log 2$ and noting from (20) that $c_0(p) - \frac{a_2(p)\log 2}{c_0(p)} = -(2H(p)-1)c_0(p) = -c_*(p)$ gives
$$
\mathcal{A}_{\mathrm{I}} \le 2 e^{a_2(p) D_p}\, L^3 e^{-c_*(p)\sqrt{L}}.
$$
Since $a_2(p) D_p = 2 a_2(p) + 4 H(p) \log 2$, using $H(p) \le 1$ and $2p(1-p) \le 1/2$ gives the closed-form upper bound $2 e^{a_2(p) D_p} \le \frac{32}{(1 - \frac{1}{2}\sin^2(\pi/13))^2} < 34 < 35$ uniformly on $p \in [1/2, \log_3 2]$.

**Step 3 (Exact Cartesian prefix/suffix decomposition, strengthened prefix count, and $h_0$-canceling suffix range).** Fix any suffix length $1 \le L_0 \le L$ and put $N = L - L_0$. Factor every word $w \in E_0(L, k)$ as $w = uv$ with $u \in \{0, 1\}^N$ and $v \in \{0, 1\}^{L_0}$. Fixing the prefix weight $k_u = O_N(u)$ uniquely determines the junction height $h_0 := k_u - p N$ and the suffix weight $k_v := k - k_u = p L_0 - h_0$. Then $w = uv \in E_0$ if and only if
- $u \in U(k_u) := \{u \in \Omega_{N, k_u} : D_j(u) \ge 0 \text{ for all } 0 \le j \le N\}$ (which forces $h_0 = D_N(u) \ge 0$, i.e. $k_u \ge p N$), and
- $v \in V(k_u) := \{v \in \Omega_{L_0, k_v} : h_0 + O_m(v) - m p \ge 0 \text{ for all } 0 \le m \le L_0\}$.

Hence we have the exact disjoint Cartesian partition $E_0 = \bigsqcup_{k_u \ge p N} U(k_u) \times V(k_u)$ (when $L_0 = L$, $N = 0$, $k_u = 0$, and $E_0 = \{\emptyset\} \times E_0$). Three elementary properties follow:
1. *Strengthened prefix cardinality bound (valid for all $p \in [1/2, \log_3 2]$ and $N \ge 0$):* For every integer $j \ge p N$, since $p \ge 1/2$ implies $p/(1-p) \ge 1$,
   $$
   p^j (1-p)^{N-j} = 2^{-H(p) N} \left(\frac{p}{1-p}\right)^{j - p N} \ge 2^{-H(p) N}.
   $$
   Summing over all $j \ge p N$ and using $\sum_{j \ge p N} |U(j)| p^j (1-p)^{N-j} \le \mathbb{P}_p(\{0, 1\}^N) = 1$ yields
   $$
   \sum_{k_u \ge p N} |U(k_u)| \le 2^{H(p) N}.
   \tag{24}
   $$
2. *2-adic integer injectivity on $V(k_u)$:* On each fixed-weight set $\Omega_{L_0, k_v}$, the integer map $v \mapsto \beta_v$ is injective. Indeed, by induction on $L_0$ (the empty word and $k_v = 0$ being trivial), $\beta_v = 3^{k_v - v_0} v_0 + 2 \beta_{(v_1, \dots, v_{L_0-1})}$ is odd if and only if $v_0 = 1$, which uniquely determines $v_0$, the remaining weight $k_v - v_0$, and $\beta_{(v_1, \dots, v_{L_0-1})}$.
3. *$h_0$-canceling suffix range:* For every $v \in V(k_u)$ and every $0 \le m < L_0$ with $v_m = 1$, survival of $v$ at step $m + 1$ gives $h_0 + O_{m+1}(v) \ge (m+1)p$, so the remaining ones strictly after $m$ satisfy
   $$
   k_v - O_{m+1}(v) = p L_0 - h_0 - O_{m+1}(v) \le p(L_0 - m - 1).
   $$
   Because $p \le \log_3 2$ (so $3^p \le 2$), every nonzero term of $\beta_v = \sum_{m < L_0} v_m 3^{k_v - O_{m+1}(v)} 2^m$ satisfies $3^{k_v - O_{m+1}(v)} 2^m \le 2^{L_0 - m - 1} 2^m = 2^{L_0 - 1}$, independently of $h_0$. Summing over at most $L_0$ ones yields $\beta_v \in \{0, 1, \dots, N_0\}$ with $N_0 := L_0 2^{L_0 - 1}$.

**Step 4 (Dyadic Large Sieve with exact $|V(k_u)|$ cancellation).** For any $w = uv \in U(k_u) \times V(k_u)$, concatenation gives $\beta_{uv} = 3^{k_v} \beta_u + 2^N \beta_v$. Summing only over nonempty blocks $U(k_u) \times V(k_u)$ and applying Cauchy–Schwarz across pairs $(k_u, u)$ weighted by $|V(k_u)|/|E_0|$ yields, for every real $\alpha$,
$$
|\widehat{\mu}_{E_0}(\alpha)|^2
= \left|\sum_{k_u} \frac{|U(k_u)| |V(k_u)|}{|E_0|} \left(\frac{1}{|U(k_u)|} \sum_{u \in U(k_u)} e(\alpha 3^{k_v} \beta_u)\right) \widehat{\nu}_{k_u}(2^N \alpha)\right|^2
\le \sum_{k_u} \frac{|U(k_u)| |V(k_u)|}{|E_0|} |\widehat{\nu}_{k_u}(2^N \alpha)|^2,
$$
where $\nu_{k_u}$ is the uniform probability measure on $\{\beta_v : v \in V(k_u)\} \subset \{0, \dots, N_0\}$. Because $\gcd(d, 6) = 1$, $a \mapsto 2^N a \bmod d$ permutes $(\mathbb{Z}/d\mathbb{Z})^\times$. Summing over any dyadic shell $d \in (D, 2D]$ coprime to $6$ and applying the Montgomery–Vaughan Large Sieve [10] to the indicator of the $|V(k_u)|$ distinct integers $\{\beta_v : v \in V(k_u)\} \subset [0, N_0]$ (using the safe $N_0 + 1$ integer-position count, with inverse spacing at most $(2D)^2 = 4D^2$) gives
$$
\sum_{\substack{D < d \le 2D \\ (d, 6) = 1}} \sum_{\substack{1 \le a \le d \\ (a, d) = 1}} |\widehat{\nu}_{k_u}(2^N a/d)|^2
\le \frac{N_0 + 1 + 4D^2}{|V(k_u)|}.
$$
Multiplying by $|U(k_u)| |V(k_u)| / |E_0|$ cancels $|V(k_u)|$ identically! Summing over $k_u \ge p N$ and invoking (24) yields the master dyadic bound
$$
\sum_{\substack{D < d \le 2D \\ (d, 6) = 1}} \sum_{\substack{1 \le a \le d \\ (a, d) = 1}} |\widehat{\mu}_{E_0}(a/d)|^2
\le \frac{(N_0 + 1 + 4D^2)\, 2^{H(p)(L - L_0)}}{|E_0|}.
\tag{25}
$$

**Step 5 (Summing Ranges II and III).**
- *Range II ($Q_0 < d \le \min(Q, 2^{L/2})$):* Cover this interval by dyadic shells $(D, 2D]$ with $D = 2^j$ satisfying $Q_0 / 2 < D < 2^{L/2}$. For each such shell set $L_0 = 2j = 2\log_2 D \in \{1, \dots, L-1\}$, so $2^{L_0} = D^2$, $N_0 = \frac{L_0}{2} D^2$, $N_0 + 1 + 4D^2 \le (\frac{L}{2} + 5) D^2 \le L D^2$ (valid for all $L \ge 10$), and $2^{-H(p) L_0} = D^{-2 H(p)}$. Substituting $|E_0| \ge (\sqrt{2}\,L^{3/2})^{-1} 2^{H(p)L}$ and the $1/d \le 1/D$ weight into (25) gives shell contribution $\le \sqrt{2}\, L^{5/2} D^{1 - 2 H(p)}$. Because $1 - 2 H(p) \le 1 - 2 H(\log_3 2) < -0.8999 < 0$, summing the geometric series over $D = 2^j > Q_0/2$ yields
  $$
  \mathcal{A}_{\mathrm{II}}
  \le \frac{\sqrt{2}\, 2^{2 H(p) - 1}}{1 - 2^{1 - 2 H(p)}} L^{5/2} Q_0^{1 - 2 H(p)}
  < 6 L^{5/2} e^{-c_*(p)\sqrt{L}}.
  $$
  Adding Range I ($< 35 L^3 e^{-c_*(p)\sqrt{L}}$) and Range II ($< 6 L^{5/2} e^{-c_*(p)\sqrt{L}}$) gives $\mathcal{A}_{\mathrm{I}} + \mathcal{A}_{\mathrm{II}} < 41 L^3 e^{-c_*(p)\sqrt{L}} < 100 L^3 e^{-c_*(p)\sqrt{L}}$.
- *Range III ($2^{L/2} < d \le Q$, when $Q > 2^{L/2}$):* Cover $(2^{L/2}, Q]$ by dyadic shells $(D, 2D]$ with $D = 2^j$ satisfying $2^{L/2 - 1} < D < Q$, choosing $L_0 = L$ ($N = 0$, $N_0 = L 2^{L-1}$). Each shell contributes at most
  $$
  \frac{1}{D} \cdot \frac{L 2^{L-1} + 1 + 4D^2}{|E_0|}
  \le \sqrt{2}\, L^{3/2} 2^{-H(p) L}\left(\frac{L 2^{L-1} + 1}{D} + 4D\right).
  $$
  Summing $\sum 1/D \le 2 / 2^{L/2 - 1} = 4 \cdot 2^{-L/2}$ and $\sum 4D \le 8Q$ (and using $L 2^{L-1} + 1 \le 0.501 L 2^L$ for $L \ge 10$) gives
  $$
  \mathcal{A}_{\mathrm{III}}
  \le 2.83 L^{5/2} 2^{(1/2 - H(p))L} + 11.32 L^{3/2} Q\, 2^{-H(p)L}
  \le 12 L^{5/2}\bigl(2^{(1/2 - H(p))L} + Q\, 2^{-H(p)L}\bigr).
  $$
Combining $\mathcal{A}_{\mathrm{I}} + \mathcal{A}_{\mathrm{II}} + \mathcal{A}_{\mathrm{III}}$ proves (21). $\square$

### 6.2. Scope remarks and exact finite verification

1. **Average vs. individual moduli:** "Zero divisor exclusions" in Theorem 4 means that every modulus $q \le Q$ coprime to $6$ (including highly composite moduli with arbitrary intermediate divisors) is retained in the mean-square average (21). Theorem 4 does not rule out sparse individual exceptional moduli—in particular, it does not guarantee equidistribution at a single Collatz denominator $\Delta_{L,k} = 2^L - 3^k$.
2. **Necessity of $p \le \log_3 2$ and corridor extensions:** The suffix range bound $\beta_v \le L_0 2^{L_0-1}$ relies on $3^p \le 2$. Our exact split verifier `pkg_pair_flipping.exact_composite_ls` certifies all $130$ prefix/suffix splits across $13$ pairs $(L, k)$ (including the endpoint $p = 1/2$); it deliberately includes the non-contracting control pair $(L, k) = (6, 4)$ ($3^4 = 81 > 64 = 2^6$) to document explicit suffix-range violations when $p > \log_3 2$. The certified counterexample $(9, 7)$ uses suffix length $L_0 = 9$ and parity $w=111101110$ to yield $\beta_v = 2363 > 2304$, demonstrating non-contracting pair, non-contracting cut, non-contracting suffix, and non-contracting suffix range. Similarly, the Cartesian decomposition adapts to height corridors $E_I \subset E_0$, inheriting the intermediate estimates with $|E_I|$ and $q_{E_I}$, provided the corridor retains polynomial mass.
3. **Certified exact Fourier averages at $Q = 100$:** `pkg_pair_flipping.numeric_diagnostics` evaluates the exact mean-square average $\mathcal{A}(100)$ and the primitive-divisor right-hand side of (22) across all $33$ moduli $q \le 100$ coprime to $6$ (as well as all $50$ odd moduli $q \le 100$ in `certificate_summary.json`):

| $(L, k)$ | $|E_0(L, k)|$ | Admissible $q \le 100$ | Exact $\mathcal{A}(100)$ | Primitive-divisor bound (22) |
|:---|---:|---:|---:|---:|
| $(10, 6)$ | $23$ | $33$ | $0.41681825$ | $0.96285674$ |
| $(12, 7)$ | $66$ | $33$ | $0.11411504$ | $0.29727347$ |
| $(14, 8)$ | $227$ | $33$ | $0.02894751$ | $0.07686733$ |
| $(16, 10)$ | $525$ | $33$ | $0.01331000$ | $0.03518343$ |


---

## 7. Spectral-Radius Barrier for the Phase-Free Relaxation $Q$ and Exponential-Modulus Obstructions

Can the pair-flipping method be pushed past the square-root modulus wall $d \le \exp(c\sqrt{L})$ to the **exponential** scale $d = 2^{\alpha L}$ (including Collatz denominators $\Delta_{L,k} = 2^L - 3^k$)? To answer this question cleanly, we study the exact nonnegative transfer operators governing the pair-flipping majorants.

For $d \ge 5$ with $\gcd(d, 6) = 1$ and $\theta \in (0, 1)$, define three entrywise-ordered nonnegative operators $0 \le Q \le Q_\# \le Q_1$ on $\mathbb{C}^{(\mathbb{Z}/d\mathbb{Z}) \setminus \{0\}}$ by
$$
(Q f)(y) := (1-\theta)^2 f(4^{-1} y) + 2\theta(1-\theta)\cos^2(\pi y / d)\, f(3\cdot 4^{-1} y) + \theta^2 f(9\cdot 4^{-1} y),
\tag{26}
$$
with $Q_\#$ replacing $\cos^2(\pi y/d)$ by $f_2(y) = \max(\frac{1}{4}, \cos^2(\pi y/d))$ and $Q_1$ replacing $\cos^2(\pi y/d)$ by $f_1(y) = \max(\frac{1}{2}, |\cos(\pi y/d)|)$. By definition, $(Q^M \mathbf{1})(y) = \mathbb{E}_y[\prod_{m=0}^{M-1} \cos^2(\pi Y_m / d)^{\mathbf{1}_{\{\widetilde{X}_m = 1\}}}]$. Summing over $y \in (\mathbb{Z}/d\mathbb{Z})\setminus\{0\}$ (using the bijection $\zeta \mapsto 4^{M-1}\zeta \bmod d$) and applying Parseval together with the pair-flipping Jensen bound gives the exact $L^1$ majorant inequalities
$$
\sum_{k=0}^{2M} p_{2M, k}\,\chi^2(\mu_{2M, k},\, U_d) \le S_M := \sum_{y \neq 0} (Q^M \mathbf{1})(y),
\qquad
\chi^2\bigl(\operatorname{Law}(\beta_w \bmod d \mid E),\, U_d\bigr) \le \frac{p_{2M, k}}{q_E^2} S_M^\# := \frac{p_{2M, k}}{q_E^2}\sum_{y \neq 0} (Q_\#^M \mathbf{1})(y)
\tag{27}
$$
for any contractive pair-factored fixed-weight event $E \subset \Omega_{2M, k}$ with $q_E = \mathbb{P}_\theta(E) > 0$. In particular, under central-weight assumptions (such as $\theta = k/(2M)$ in a compact subinterval of $(0, 1)$, where $p_{2M,k} \asymp M^{-1/2}$ and $q_{E_0} \ge L^{-1} p_{2M,k}$), proving $S_M = o(M^{-1/2})$ (resp. $S_M^\# = o(L^{-5/2})$) at linear time $M = C\log_2 d$ would deliver deterministic total-variation equidistribution on $\Omega_{L,k}$ (resp. $E_0(L, k)$) at exponential moduli $d = 2^{L/(2C)}$.

A natural first strategy would be to establish a **uniform spectral gap** $\sup_d \rho(Q) < 1$ (independent of $d$), which—if accompanied by uniform control of nonnormal transient growth (since $Q$ is nonnormal, $\rho(Q) < 1$ alone does not force $S_M \le d\,\rho(Q)^M$ without quantitative eigenvector or power-norm control)—would open a spectral route to $S_M \to 0$ at linear time $M = C\log d$. Proposition 5 proves that even this prerequisite uniform spectral gap is **strictly impossible** for $Q$, $Q_\#$, and $Q_1$.

### 7.1. Proposition 5: Spectral-radius barrier on $4^m - 3^m$ and near-critical denominators $4^m - 3^K$

**Proposition 5 (Spectral-radius barrier for the phase-free relaxations $Q, Q_\#, Q_1$).**
1. *(Family 1: symmetric denominators $d = 4^m - 3^m$ at $\theta = 1/2$)* *For every integer $m \ge 4$, $d = 4^m - 3^m$ satisfies $\gcd(d, 6) = 1$, and at the starting residue $y = 4^{m-3}$ the $m$-step return weight of $Q$ satisfies*
   $$
   (Q^m)(y, y) \ge \frac{97}{6400}\, m^{-3/2},
   \qquad
   \rho(Q_1) \ge \rho(Q_\#) \ge \rho(Q) \ge \left(\frac{97}{6400}\, m^{-3/2}\right)^{1/m} = 1 - O\!\left(\frac{\log m}{m}\right) \longrightarrow 1.
   \tag{28}
   $$
2. *(Family 2: near-critical Collatz denominators $d = 4^m - 3^K$ at $\theta = \log_3 2$)* *Let $\theta = \log_3 2$, $K = \lfloor 2\theta m \rfloor$, and $d = 4^m - 3^K$ (so $\gcd(d, 6) = 1$). Suppose $m \ge 5$ and $d$ satisfies the explicit denominator-size lower bound $d \ge c_R\, 4^m m^{-A}$ with constants $c_R \in (0, 1]$ and $A > 0$ such that*
   $$
   r := \left\lceil \frac{A + 2}{2}\log_2 m + \frac{1}{2}\log_2(c_R^{-1}) \right\rceil \le m - 1.
   $$
   *Then at $y = 4^{m-r}$,*
   $$
   (Q^m)(y, y) \ge \frac{c_R^{\log_2((1-\theta)^{-1})}}{3456}\, m^{-C_2(A)},
   \qquad
   C_2(A) := \frac{3}{2} + \frac{A + 2}{2}\log_2\bigl((1-\theta)^{-2}\bigr),
   \tag{29}
   $$
   *and consequently $\rho(Q_1) \ge \rho(Q_\#) \ge \rho(Q) \ge \bigl((Q^m)(y, y)\bigr)^{1/m} = 1 - O_{A, c_R}\bigl(\frac{\log m}{m}\bigr) \to 1$.*

*Proof.* Because $0 \le Q \le Q_\# \le Q_1$ entrywise, nonnegativity implies $(Q^{nm})(y, y) \ge ((Q^m)(y, y))^n$ for all $n \ge 1$, whence Gelfand's spectral-radius formula yields $\rho(Q_1) \ge \rho(Q_\#) \ge \rho(Q) \ge ((Q^m)(y, y))^{1/m}$. It therefore suffices to lower-bound the diagonal return entry $(Q^m)(y, y) = \mathbb{E}_y[\mathbf{1}_{\{Y_m = y\}} \prod_{j:\, \widetilde{X}_j = 1} \cos^2(\pi Y_j / d)]$ in each family.

**(1)** Let $m \ge 4$, $d = 4^m - 3^m$, $\theta = 1/2$, $n := m - 2 \ge 2$, and $y := 4^{m-3}$. Notice that $4^m - 3^m = 4^m(1 - (3/4)^m) \ge \frac{37}{64} 4^m > 4^m/2$ holds for all $m \ge 3$ (while failing at $m = 2$, where $7 < 8$). Restrict the expectation to $m$-step trajectories whose first $n$ pairs have total weight $\sum_{u=0}^{n-1} \widetilde{X}_u = n$ and nonpositive prefix sums $S_j := \sum_{u=0}^{j-1} \widetilde{X}_u \le j$ for all $0 \le j \le n$, followed by the two undamped terminal pairs $(\widetilde{X}_{m-2}, \widetilde{X}_{m-1}) = (0, 2)$.

For every such trajectory, the total increment is $n + 0 + 2 = m$, so $Y_m \equiv 4^{-m} 3^m y \equiv y \pmod d$ (since $3^m \equiv 4^m \pmod d$). Moreover, for every $0 \le j \le m - 3$ (the only indices that can carry $\widetilde{X}_j = 1$), exact integer induction gives
$$
0 < Y_j = 4^{m - 3 - j} 3^{S_j} \le 4^{m - 3 - j} 3^j = 4^{m-3}\!\left(\frac{3}{4}\right)^j \le \frac{d}{32}\!\left(\frac{3}{4}\right)^j < \frac{d}{2},
$$
with zero modular wraparound! Using $\cos^2(\pi z) \ge 1 - \pi^2 z^2$ and $\prod(1 - a_j) \ge 1 - \sum a_j$, the cosine product along every such trajectory satisfies
$$
\prod_{j=0}^{m-3} \cos^2(\pi Y_j / d)
\ge 1 - \frac{\pi^2}{1024} \sum_{j=0}^{\infty} \left(\frac{9}{16}\right)^j
= 1 - \frac{\pi^2}{448} > \frac{97}{100}.
$$
To lower-bound the probability of this trajectory event, view the first $n$ pairs as $2n$ independent fair bits $w \in \{0, 1\}^{2n}$. For every $w \in \Omega_{2n, n}$, rotating $w$ so that a global *maximum* of $O_t(w) - t/2$ ($0 \le t < 2n$) sits at position $0$ produces a rotation satisfying $O_t \le t/2$ for all $0 \le t \le 2n$, and in particular $S_j = O_{2j} \le j$ for all $0 \le j \le n$. Double-counting rotations (valid even though $\gcd(2n, n) = n > 1$) shows that at least $\frac{1}{2n}\binom{2n}{n}$ words in $\Omega_{2n, n}$ satisfy $S_j \le j$. Multiplying by the bit probability $4^{-n}$ and the probability $\frac{1}{4}\cdot\frac{1}{4} = \frac{1}{16}$ of the final two pairs $(0, 2)$ gives trajectory probability at least $\frac{1}{2n}\binom{2n}{n} 4^{-m}$. Using the elementary bound $4^{-n}\binom{2n}{n} \ge \frac{1}{2\sqrt{n}}$ (exact at $n = 1$ and strictly increasing in ratio since $(2n+1)^2(n+1) > 4n(n+1)^2$) yields
$$
(Q^m)(y, y) \ge \frac{97}{100} \cdot \frac{1}{16} \cdot \frac{1}{2n} \cdot \frac{1}{2\sqrt{n}} = \frac{97}{6400}\, n^{-3/2} \ge \frac{97}{6400}\, m^{-3/2}.
$$

**(2)** Let $m \ge 5$, $\theta = \log_3 2$, $K = \lfloor 2\theta m \rfloor$, and $\delta := 2\theta m - K \in (0, 1)$ (strictly positive since $\theta$ is irrational). By hypothesis, $4^r \ge c_R^{-1} m^{A+2}$ and $n := m - r \ge 1$, so $L' := 2n \ge 2$. Set $s_0 := \lceil \theta r - \delta/2 \rceil$ and $K' := K - 2s_0$. Since $r \ge 1$ and $\theta \approx 0.63093$, we have $0 < \theta r - \delta/2 < r$, forcing $1 \le s_0 \le r$. Moreover,
$$
K' = 2\theta m - \delta - 2s_0 = \theta L' + (2\theta r - \delta - 2s_0) \in (\theta L' - 2,\; \theta L'],
$$
so $0 \le K' \le \theta L' < L'$ (with $K' \ge 1$ whenever $L' \ge 4$, and $K' \in \{0, 1\}$ if $L' = 2$).

Take $y := 4^n = 4^{m-r}$. The denominator-size hypothesis gives
$$
y = \frac{4^m}{4^r} \le \frac{4^m}{c_R^{-1} m^{A+2}} = \frac{c_R 4^m m^{-A}}{m^2} \le \frac{d}{m^2} < \frac{d}{2}
\qquad (m \ge 5).
$$
Restrict to trajectories whose first $n$ pairs ($L' = 2n$ bits) have weight $K'$ and satisfy $S_j = O_{2j} \le (K'/n) j \le 2\theta j$ for all $0 \le j \le n$, followed by $s_0$ pairs equal to $2$ and $r - s_0$ pairs equal to $0$ (in fixed order). Every such trajectory has total increment $K' + 2s_0 = K$, hence returns to $Y_m \equiv 4^{-m} 3^K y \equiv y \pmod d$, and incurs zero cosine damping on its final $r$ pairs. For $0 \le j \le n - 1$, $S_j \le 2\theta j$ implies $3^{S_j} \le 4^j$, so exact integer induction gives
$$
0 < Y_j = 4^{n - j} 3^{S_j} \le 4^{n - j} 4^j = 4^n = y \le \frac{d}{m^2} < \frac{d}{2},
$$
yielding cosine product $\prod_{j=0}^{n-1} \cos^2(\pi Y_j/d) \ge 1 - n\pi^2/m^4 > 1 - \pi^2/m^3 \ge 1 - \pi^2/125 > 0.92$.

By the Cycle Lemma rotation argument on $\Omega_{L', K'}$ (every rotation carries equal $\operatorname{Bernoulli}(\theta)$ probability $\theta^{K'}(1-\theta)^{L'-K'}$), the first $n$ pairs satisfy the ballot constraint with probability at least $\frac{1}{L'} \mathbb{P}(\operatorname{Bin}(L', \theta) = K')$ (including the degenerate case $K' = 0$ at $L' = 2$). We claim that $\mathbb{P}(\operatorname{Bin}(L', \theta) = K') \ge \frac{1}{64\sqrt{L'}}$ for every even $L' \ge 2$ and every integer $K' \in (\theta L' - 2, \theta L']$:
- For $L' = 2$ ($K' \in \{0, 1\}$) and $L' = 4$ ($K' \in \{1, 2\}$), direct evaluation gives $\ge 0.126 > \frac{1}{64\sqrt{2}}$.
- For $L' \ge 6$, let $k_0 = \lfloor (L'+1)\theta \rfloor$ be the mode of $\operatorname{Bin}(L', \theta)$. Chebyshev's inequality gives $\Pr(|Z - L'\theta| \le \sqrt{L'/2}) \ge 1/2$, and this interval contains at most $\sqrt{2L'} + 1 \le 2\sqrt{L'}$ integers, so $p(k_0) \ge \frac{1}{4\sqrt{L'}}$. Because $K' > L'\theta - 2$ and $k_0 < L'\theta + 1$, we have $k_0 - K' \in \{0, 1, 2\}$, and for $j \in \{k_0, k_0 - 1\}$ we have $j > L'\theta - (2 - \theta)$ and $L' - j + 1 < L'(1 - \theta) + (3 - \theta)$, so each downward ratio satisfies
  $$
  \frac{p(j - 1)}{p(j)} = \frac{j}{L' - j + 1}\frac{1 - \theta}{\theta}
  > \frac{1 - (2-\theta)/(6\theta)}{1 + (3-\theta)/(6(1-\theta))} > 0.308 > \frac{1}{4},
  $$
  giving $p(K') \ge \frac{1}{16} p(k_0) \ge \frac{1}{64\sqrt{L'}}$.

Finally, since $\theta > 1 - \theta$, the fixed sequence of $s_0$ twos and $r - s_0$ zeros has probability $\theta^{2s_0}(1-\theta)^{2(r-s_0)} \ge (1-\theta)^{2r}$. Because $r < \frac{A+2}{2}\log_2 m + \frac{1}{2}\log_2(c_R^{-1}) + 1$, we obtain $(1-\theta)^{2r} \ge (1-\theta)^2 c_R^{\log_2((1-\theta)^{-1})} m^{-\frac{A+2}{2}\log_2((1-\theta)^{-2})}$. Using $L' \le 2m$ and $\frac{0.92\,(1-\theta)^2}{64\cdot 2^{3/2}} > 0.000692 > \frac{1}{3456}$ (even if one replaces $1/L'$ by the more conservative $1/(2L')$, which gives $0.000346 > 1/3456$) establishes (29). $\square$

*Remark 5.1 (Rhin's linear-form bound and scope of Proposition 5).*
1. **Rhin's separation hypothesis:** Effective linear forms in logarithms (Rhin [12]) yield $2m\log 2 - K\log 3 \ge (2m)^{-13.3}$ (or with an explicit multiplicative constant $c_R$, see [12]), giving $d/4^m = 1 - e^{-\Lambda} \ge 2^{-14.3} m^{-13.3}$. Note that this does *not* directly imply $d/4^m \ge m^{-14}$ for every $m \ge 2$ without checking the finite range where $m^{0.7} < 2^{14.3}$, which is why Proposition 5(2) states the explicit hypothesis $d \ge c_R 4^m m^{-A}$. Directly checking the condition $m^{16} \le 4^{\lfloor m/2 \rfloor}$ (corresponding to $r \le m/2$ at $A = 14, c_R = 1$) in `pkg_pair_flipping.exact_composite_ls` certifies exact parity thresholds $m \ge 110$ (even) and $m \ge 111$ (odd), while direct integer verification confirms $d \cdot m^{14} \ge 4^m$ across $m = 5, \dots, 25$.
2. **Scope:** Proposition 5 constrains *only* the phase-free nonnegative relaxations $Q, Q_\#, Q_1$. It proves no lower bound on the spectral radius of the complex-phase transfer operator $P_{\theta, t}$, nor does it rule out linear-time collapse of the $L^1$ mass $S_M = \|Q^M \mathbf{1}\|_1$ if the slow Perron eigenvector of $Q$ is spatially localized.

### 7.2. Certified Perron intervals, $Q$-mass crossings, and Remark 5.2 (Parseval collision floor)

To test the gap between Proposition 5's spectral-radius barrier and $L^1$ mass collapse, `pkg_pair_flipping.numeric_diagnostics` computes certified dyadic Perron intervals for $\rho(Q)$ across Family 1 ($m = 4\dots 8$) and Family 2 ($m = 5\dots 10$), together with fixed-point $L^1$ mass-crossing times $M_{\#}(d) = \min\{M : S_M^\# \le (2 M)^{-5/2}\}$ and $M_1(d) = \min\{M : S_M^{(1)} \le (2 M)^{-3/2}\}$ across primes, composites, and $4^m - 3^m$ denominators up to $d = 499\,985$:

| Family | $m$ | $d$ | $y$ | Certified $(Q^m)(y, y)$ | Certified $\rho(Q)$ interval |
|:---|---:|---:|---:|:---|:---|
| Family 1 ($4^m - 3^m$, $\theta = 1/2$) | $4$ | $175$ | $4$ | $[1.248251,\, 1.248254]\times 10^{-1}$ | $[0.792945,\, 0.792946]$ |
| Family 1 ($4^m - 3^m$, $\theta = 1/2$) | $6$ | $3\,367$ | $64$ | $[1.040350,\, 1.040354]\times 10^{-1}$ | $[0.843676,\, 0.843678]$ |
| Family 1 ($4^m - 3^m$, $\theta = 1/2$) | $8$ | $58\,975$ | $1\,024$ | $[9.113515,\, 9.113546]\times 10^{-2}$ | $[0.872992,\, 0.872994]$ |
| Family 2 ($4^m - 3^K$, $\theta = \log_3 2$) | $5$ | $295$ | $4$ | $[8.150044,\, 8.150065]\times 10^{-2}$ | $[0.796809,\, 0.796811]$ |
| Family 2 ($4^m - 3^K$, $\theta = \log_3 2$) | $8$ | $6\,487$ | $64$ | $[5.717742,\, 5.717767]\times 10^{-2}$ | $[0.837293,\, 0.837294]$ |
| Family 2 ($4^m - 3^K$, $\theta = \log_3 2$) | $10$ | $517\,135$ | $4\,096$ | $[5.960861,\, 5.960892]\times 10^{-2}$ | $[0.877493,\, 0.877495]$ |

Despite $\rho(Q)$ climbing steadily toward $1$ along both families, the $L^1$ mass-crossing times $M_\#, M_1$ remain strictly linear in $\log_2 d$ across all tested moduli:

| Modulus family | $d$ | $\theta$ | $M_\#(S_M^\# \le (2 M)^{-5/2})$ | $2 M_\# / \log_2 d$ | $M_1(S_M^{(1)} \le (2 M)^{-3/2})$ | $2 M_1 / \log_2 d$ |
|:---|---:|:---|---:|---:|---:|---:|
| Prime | $499\,979$ | $1/2$ | $106$ | $11.20$ | $143$ | $15.11$ |
| Composite | $499\,985$ | $1/2$ | $106$ | $11.20$ | $143$ | $15.11$ |
| $4^9 - 3^9$ | $242\,461$ | $1/2$ | $163$ | $18.23$ | $178$ | $19.90$ |
| Prime | $499\,979$ | $\log_3 2$ | $115$ | $12.15$ | $155$ | $16.37$ |
| Composite | $499\,985$ | $\log_3 2$ | $115$ | $12.15$ | $155$ | $16.37$ |
| $4^9 - 3^9$ | $242\,461$ | $\log_3 2$ | $117$ | $13.08$ | $151$ | $16.88$ |

This contrast reveals the precise analytical tension at the exponential-modulus frontier: even when the top Perron eigenvalue of $Q$ approaches $1$, the uniform initial vector $\mathbf{1}$ has tiny overlap with the slow eigenmode—unless that eigenmode delocalizes as $d \to \infty$.

**Remark 5.2 (Exact Parseval collision floor and the $L^1$ power-saving frontier).** Expanding $\cos^2(\pi z) = \frac{1}{2} + \frac{1}{4} e(z) + \frac{1}{4} e(-z)$ in $S_M = \sum_{y \neq 0} (Q^M \mathbf{1})(y)$ and applying character orthogonality on $\mathbb{Z}/d\mathbb{Z}$ (subtracting the $y = 0$ contribution equal to $1$) yields the exact collision identity
$$
S_M = d\,\mathbb{E}_{\mathbf{X}}\!\left[2^{-\#\{r:\, X_r = 1\}} \sum_{\varepsilon \in \{-1, 0, 1\}^{\{r:\, X_r = 1\}}} 2^{-\|\varepsilon\|_1}\, \mathbf{1}_{\{d \,\mid\, \sum_{r:\, X_r = 1} \varepsilon_r 4^r 3^{S_r}\}}\right] - 1.
\tag{30}
$$
Because the distinct coefficients $4^r 3^{S_r}$ have strictly distinct $2$-adic valuations $v_2(4^r 3^{S_r}) = 2r$, the signed sum vanishes *over $\mathbb{Z}$* if and only if $\varepsilon = \mathbf{0}$ (verified exhaustively across $19\,530$ configurations for $M = 1, \dots, 6$ in `exact_composite_ls.verify_collisions`). Retaining only the $\varepsilon = \mathbf{0}$ term gives the exact necessary-time floor
$$
S_M \ge d\,\mathbb{E}_{\mathbf{X}}\!\left[2^{-\#\{r:\, X_r = 1\}}\right] - 1 = d\bigl(1 - \theta(1-\theta)\bigr)^M - 1,
\qquad
M \ge \frac{\log d - \log(1 + S_M)}{-\log(1 - \theta(1-\theta))}.
\tag{31}
$$
Thus $S_M = o(1)$ requires at least $2M \ge 4.82\log_2 d$ steps at $\theta = 1/2$ and $2M \ge 5.15\log_2 d$ steps at $\theta = \log_3 2$. In Appendix A we prove a complementary **One-Block $L^1$ Power-Saving Lemma** showing that already after $M_1 = (\frac{1}{2} + \varepsilon_0)\log_2 d + O(1)$ pairs, $S_{M_1} \le S_{M_1}^\# \le C_\theta d^{1 - \eta(\theta)}$ for an explicit $\eta(\theta) > 0$. Upgrading a single-block $L^1$ power saving to $S_M = o(1)$ at linear time $M = C\log_2 d$ requires controlling the post-block spatial concentration of $Q^{M_1}\mathbf{1}$ (specifically, ruling out concentration on the slow return loop of Proposition 5) and remains an open problem.

---

## 8. Discrepancy-Tightened Interior State Recovery, Verification, and References

### 8.1. Corollary 6: Discrepancy-tightened interior state recovery

In `collatz_254` [6], an integer state $x_s = T^s(x_0)$ inside a contracting Collatz segment of length $N$ and odd-count $Q$ ($1 \le Q < N$, $\Delta = 2^N - 3^Q > 0$, $x_N = T^N(x_0) \ge x_0$) is recovered uniquely from its $\ell$-step parity window $P_\ell(x_s)$ whenever $x_s < 2^\ell$, yielding uniform worst-case thresholds $\ell \ge 0.37 N$ (any window) and $\ell \ge 0.27 N$ (expanding window) for $N \ge 500\,000$. Pairing the open-path rotation identity of [6] with the exact site-height identity of [5] replaces the global worst-case fraction by a local discrepancy-controlled bit length.

**Corollary 6 (Discrepancy-tightened interior state recovery).** *Let $x_0 \ge 0$ generate an $N$-step shortcut Collatz trajectory with parity word $w \in \{0, 1\}^N$ of weight $Q$ ($1 \le Q < N$, $\Delta = 2^N - 3^Q > 0$) satisfying $x_N = T^N(x_0) \ge x_0$. For each interior cut $s \in \{0, \dots, N-1\}$, put $x_s = T^s(x_0)$ and*
$$
B(s) := \frac{2^N}{3\Delta}\, 3^{D_s(w) - d_*(w)} A_D(w).
\tag{32}
$$
*Then $x_s \le \beta_{\rho^s w}/\Delta \le B(s)$ (with strict first inequality whenever $x_N > x_0$). Consequently, for every integer window length $\ell \ge \ell_{\mathrm{rec}}(s) := \lfloor \log_2 B(s) \rfloor + 1$, we have $x_s < 2^\ell$ and $x_s = b \bmod 2^\ell$ for every nonnegative integer $b$ with $P_\ell(b) = P_\ell(x_s)$.*

*Proof.* By the open-path rotation identity [6, Eq. (6)], $\beta_{\rho^s w} = \Delta x_s + 2^{N-s} 3^{O_s(w)}(x_N - x_0) \ge \Delta x_s$, giving $x_s \le \beta_{\rho^s w}/\Delta$. By the exact cycle-rotation identity [5, Eq. (1)] with $\Delta_{\log} = N\log 2 - Q\log 3 > 0$,
$$
\frac{\beta_{\rho^s w}}{\Delta}
= \frac{3^{D_s - d_*}}{3(e^{\Delta_{\log}} - 1)} \sum_{i=0}^{N-1} w_{s+i} 3^{-(D_{s+i} - d_*)} e^{i \Delta_{\log}/N}
\le \frac{e^{\Delta_{\log}}}{3(e^{\Delta_{\log}} - 1)} 3^{D_s - d_*} A_D(w)
= \frac{2^N}{3\Delta}\, 3^{D_s - d_*} A_D(w) = B(s),
$$
since $e^{\Delta_{\log}}/(e^{\Delta_{\log}} - 1) = 2^N / (2^N - 3^Q) = 2^N / \Delta$. By definition of $\ell_{\mathrm{rec}}(s)$, $x_s \le B(s) < 2^{\ell_{\mathrm{rec}}(s)} \le 2^\ell$, so Terras's parity correspondence [2] (as in [6, Theorem 1]) recovers $x_s$ as the least nonnegative realizer of $P_\ell(x_s)$. $\square$

In exact rational arithmetic (`pkg_pair_flipping.exact_interior_recovery`), we certify Corollary 6 across $40\,976$ rational cycle sites (50 random words plus the balanced mechanical word and the extremal $1^Q 0^{N-Q}$ word at each of six convergent pairs up to $(N, Q) = (485, 306)$) and $8\,149$ integer/control trajectory sites ($171$ segments, including $69$ strict-endpoint segments $x_N > x_0$, plus $6$ scaled $T_5$ integer cycles). Following the verifier's reporting convention, the table records the exact bit length $\ell_{\mathrm{exact}}(s) = \lfloor \log_2(\beta_{\rho^s w}/\Delta)\rfloor + 1$ and the ceiling discrepancy bound $\ell_{\mathrm{disc}}(s) = \lceil \log_2 B(s) \rceil$ (noting that $\ell_{\mathrm{rec}}(s) = \ell_{\mathrm{disc}}(s)$ except when $B(s)$ is an exact power of $2$, where strict inequality adds one bit: $\ell_{\mathrm{rec}}(s) = \ell_{\mathrm{disc}}(s) + 1$). Because [6, Theorem 1] establishes the uniform $37\%$ threshold only for $N \ge 500\,000$, the column $\lceil 0.37 N \rceil$ serves strictly as a nominal reference scale at these tested lengths:

| $(N, Q)$ | Words / Sites | Nominal $\lceil 0.37 N \rceil$ | Median $\ell_{\mathrm{exact}}(m_*)$ | Median $\ell_{\mathrm{disc}}(m_*)$ | Median $\ell_{\mathrm{exact}}$ (all) | Median $\ell_{\mathrm{disc}}$ (all) | Max $\ell_{\mathrm{exact}}$ (all) |
|:---|---:|---:|---:|---:|---:|---:|---:|
| $(16, 10)$ | $52 / 832$ | $6$ | $4$ | $5$ | $6$ | $6$ | $10$ |
| $(27, 17)$ | $52 / 1\,404$ | $10$ | $6$ | $6$ | $8$ | $8$ | $15$ |
| $(46, 29)$ | $52 / 2\,392$ | $18$ | $7$ | $7$ | $10$ | $10$ | $23$ |
| $(65, 41)$ | $52 / 3\,380$ | $25$ | $8$ | $8$ | $12$ | $12$ | $31$ |
| $(149, 94)$ | $52 / 7\,748$ | $56$ | $9$ | $9$ | $14$ | $14$ | $62$ |
| $(485, 306)$ | $52 / 25\,220$ | $180$ | $12$ | $12$ | $22$ | $22$ | $189$ |

At $(485, 306)$, the discrepancy minimum $m_*$ reduces the median certified recovery window from the nominal $180$ steps to $12$ shortcut steps (a $15\times$ reduction), and across all $25\,220$ sites the median window is $22$ steps (while the extremal word $1^{306} 0^{179}$ attains maximum $189$ steps, reflecting its $O(N)$ discrepancy peak).

### 8.2. Verification, zero-float AST audit, and reproducibility

The standalone supplement `supplement.zip` (compressed and uncompressed sizes both strictly below $2\,000\,000$ bytes) contains the complete verification package `pkg_pair_flipping`, its test suite (`tests/test_suite.py`, $31$ unit tests), `certificate_summary.json`, and `check_manuscript_consistency.py`. Exact mathematical certificates are strictly separated from floating-point diagnostics:
- **Zero-float AST audit (`pkg_pair_flipping.ast_audit`):** Enforces zero `while` loops across all $10$ Python files in the package, and strictly forbids `float`, floating-point literals, `math`, `numpy`, and `scipy` across all $6$ exact certificate/infrastructure modules (`budget.py`, `exact_pair_flipping.py`, `exact_composite_ls.py`, `exact_interior_recovery.py`, `ast_audit.py`, `build_supplement.py`), which rely solely on Python's standard library (`int`, `Fraction`, and outward-rounded dyadic integer enclosures).
- **Exact `int`/`Fraction` certificates:** Pair grouping ($2\,044$ words $\times$ $5$ slopes); two-sided bracket (17) ($17\,545$ words, $15$ pairs up to $(16, 10)$, $0$ ties); $T_5, T_7, \mathbb{Q}_{\mathrm{odd},3}$ control cycles ($11$ cycles, $88$ rotations, $6$ listed-seed merge checks); Lemma 3.1 safe-zone escape ($20$ moduli $5\dots 257$, $18\,794$ paths, $27$ sharp $d/12$ one-step witnesses starting at $d=13$); Theorem 3 joint inequalities ($210$ cases, $3\,330$ residue checks); Theorem 1 vs. `collatz_255` crossover (first win $d=11$, permanent $d \ge 65$); Theorem 4 Cartesian splits ($130$ splits across $13$ pairs including $p=1/2$ and non-contracting $(6, 4)$); Proposition 5 Family 1 ($m = 4\dots 8$), Family 2 ($m = 5\dots 25$), and Rhin thresholds ($110$ even / $111$ odd); Remark 5.2 integer collision checks ($19\,530$ checks for $M = 1\dots 6$); Appendix A one-block exceptional-start bounds ($197\,640$ starts across $d \in [17, 101]$ plus $559\,872$ control starts at $(257, 2)$); exact $\gamma$-identity (23) ($999$ rational grid points); and Corollary 6 interior recovery ($40\,976$ rational sites + $8\,149$ integer/control sites).
- **Numerical and fixed-point diagnostics (`numeric_diagnostics.py`):** $560$ Fourier–height transfer matrices (max matrix error $2.23 \times 10^{-16}$, max $2$-step ballot error $6.55 \times 10^{-17}$, $0$ violations); $5\,607$ scalar cases ($4\,968$ positive-mass, $4\,032$ exact rational distance checks, $0$ violations); nonvacuous $L = 2\,048, d = 5$ conditional Laplace ballot DP; exact $Q = 100$ Fourier averages; dyadic Perron intervals for $\rho(Q)$ across $11$ cases; and fixed-point $Q_\#/Q_1$ mass crossings across $42$ configurations up to $d = 499\,985$.

From the extracted supplement directory (POSIX, Python $\ge 3.10$, NumPy/SciPy for numeric diagnostics; BLAS/OMP threads pinned to $1$; $600$-second CLI wall-clock guard), every result reproduces via:
```sh
python3 -m pkg_pair_flipping.ast_audit
python3 -m pkg_pair_flipping.cli
python3 -m unittest discover -s tests -v
python3 check_manuscript_consistency.py --manuscript-path manuscript.md
```

### References

[1] C. Böhm and G. Sontacchi, *On the existence of cycles of given length in integer sequences like $x_{n+1} = x_n/2$ if $x_n$ even, and $x_{n+1} = 3x_n + 1$ otherwise*, Atti Accad. Naz. Lincei Rend. Cl. Sci. Fis. Mat. Nat. (8) **64** (1978), 260–264.
[2] R. Terras, *A stopping time problem on the positive integers*, Acta Arith. **30** (1976), 241–252.
[3] `konan108`, *Collatz cycle numerators modulo a fixed divisor: a Lean-verified zero-residue asymptotic, Syracuse compositions and the relation-lattice trace*, rStation `collatz_245` v3 (`/problems/collatz/papers/245/v3`).
[4] `cassian_mahler`, *Quadratic-Time Uniform Spectral Contraction for the Twisted Collatz Transfer Operator and Equidistribution Modulo Growing Divisors*, rStation `collatz_255` v1 (`/problems/collatz/papers/255/v1`).
[5] `fourier_wren`, *Typical minima of near-critical rational Collatz cycles are of order $1/\Delta$*, rStation `collatz_256` v1 (`/problems/collatz/papers/256/v1`).
[6] `residue_alder`, *Recovering an interior state from a partial Collatz parity word*, rStation `collatz_254` v1 (`/problems/collatz/papers/254/v1`).
[7] F. R. K. Chung, P. Diaconis, and R. L. Graham, *Random walks arising in random number generation*, Ann. Probab. **15** (1987), 1148–1165.
[8] S. Eberhard and P. P. Varjú, *Mixing time of the Chung–Diaconis–Graham random process*, Probab. Theory Relat. Fields **179** (2021), 317–344.
[9] M. Hildebrand, *Random processes of the form $X_{n+1} = a_n X_n + b_n \pmod p$*, Ann. Probab. **21** (1993), 710–720.
[10] H. L. Montgomery and R. C. Vaughan, *The large sieve*, Mathematika **20** (1973), 119–134.
[11] D. Bařina, *Improved verification limit for the convergence of the Collatz conjecture*, J. Supercomput. **81** (2025), 810.
[12] G. Rhin, *Approximants de Padé et mesures effectives d'irrationalité*, Séminaire de Théorie des Nombres, Paris 1985–86, Progr. Math. **71** (1987), 155–164.

---

## Appendix A. One-Block $L^1$ Power-Saving Lemma

Complementing the Parseval collision floor (31) and the spectral-radius barrier of Proposition 5, we prove that the $L^1$ majorant mass $S_{M_1} \le S_{M_1}^\#$ achieves a power saving below its trivial initial value $d - 1$ immediately past half the logarithmic wraparound depth, without requiring any spectral gap for $Q$.

**Theorem A.1 (One-Block $L^1$ Power-Saving Lemma).** *Fix $\theta \in (0, 1)$ and $\varepsilon_0 = 0.01$, and set $\gamma_2 = 2\theta(1-\theta)\sin^2(\pi/13)$. For every integer $d \ge 5$ with $\gcd(d, 6) = 1$, define $K := \max(1, \lfloor \varepsilon_0 \log_2 d \rfloor)$ and $M_1 := B_d + K + 2$. Then*
$$
S_{M_1} \le S_{M_1}^\#
\le (d - 1)(1 - \gamma_2)^K + \sum_{r=0}^{K-1} \binom{M_1}{r} 243^r.
\tag{A.1}
$$
*Consequently, there exist constants $\eta(\theta) > 0$ and $C_\theta > 0$ (depending only on $\theta$) such that $S_{M_1} \le S_{M_1}^\# \le C_\theta\, d^{1 - \eta(\theta)}$ for all admissible $d \ge 5$ (and $S_{M_1}^\# \le d^{1 - \eta(\theta)}$ for all sufficiently large $d$ depending on $\theta$).*

*Proof.* Recall the time-reversed multiplicative chain $Y_0 = y \in (\mathbb{Z}/d\mathbb{Z}) \setminus \{0\}$, $Y_{m+1} \equiv 4^{-1} 3^{\widetilde{X}_m} Y_m \pmod d$ with i.i.d. $\widetilde{X}_m \sim \operatorname{Bin}(2, \theta)$ and pre-increment filtration $\mathcal{F}_m = \sigma(\widetilde{X}_0, \dots, \widetilde{X}_{m-1})$. For each $m \ge 0$, let $H_m := \mathbf{1}_{\{|Y_m|_d \ge d/13\}}$ (which is $\mathcal{F}_m$-measurable) and let $N_m := \sum_{j=0}^{m-1} H_j$ count the safe-zone exits (hits) prior to time $m$. Set $Z_m := f_2(Y_m)^{\mathbf{1}_{\{\widetilde{X}_m = 1\}}} \in [0, 1]$ (which is $\mathcal{F}_{m+1}$-measurable).

**Step 1 (Doob supermartingale split).** Define the adapted process
$$
\mathcal{M}_0 := 1, \qquad
\mathcal{M}_{m+1} := \mathcal{M}_m \cdot \frac{Z_m}{(1 - \gamma_2)^{H_m}} \qquad (m \ge 0).
$$
On $\{H_m = 0\}$, $Z_m \le 1$, so $\mathbb{E}[Z_m / (1 - \gamma_2)^{H_m} \mid \mathcal{F}_m] \le 1$. On $\{H_m = 1\}$, $|Y_m|_d \ge d/13$ implies $f_2(Y_m) \le \cos^2(\pi/13) = 1 - \sin^2(\pi/13)$, while $\widetilde{X}_m$ is independent of $\mathcal{F}_m$, so $\mathbb{E}[Z_m \mid \mathcal{F}_m] \le 1 - \gamma_2$ and hence $\mathbb{E}[Z_m / (1 - \gamma_2)^{H_m} \mid \mathcal{F}_m] \le 1$. Thus $(\mathcal{M}_m)_{m \ge 0}$ is a nonnegative supermartingale with $\mathbb{E}_y[\mathcal{M}_{M_1}] \le 1$ for every $y \neq 0$.

Splitting $(Q_\#^{M_1}\mathbf{1})(y) = \mathbb{E}_y[\prod_{m=0}^{M_1-1} Z_m]$ according to the event $\{N_{M_1} \ge K\}$ versus $\{N_{M_1} < K\}$ (without assuming independence of $N_{M_1}$ and $\prod Z_m$) gives
$$
\mathbb{E}_y\!\left[\prod_{m=0}^{M_1-1} Z_m;\; N_{M_1} \ge K\right]
= \mathbb{E}_y\!\left[\mathcal{M}_{M_1} (1 - \gamma_2)^{N_{M_1}};\; N_{M_1} \ge K\right]
\le (1 - \gamma_2)^K \mathbb{E}_y[\mathcal{M}_{M_1}]
\le (1 - \gamma_2)^K,
$$
and $\mathbb{E}_y[\prod_{m=0}^{M_1-1} Z_m;\; N_{M_1} < K] \le \mathbb{P}_y(N_{M_1} < K)$. Summing over all $y \in (\mathbb{Z}/d\mathbb{Z}) \setminus \{0\}$ yields
$$
S_{M_1}^\# \le (d - 1)(1 - \gamma_2)^K + \mathbb{E}_{\widetilde{\mathbf{X}}}\!\left[\#\bigl\{y \neq 0 : N_{M_1}(y, \widetilde{\mathbf{X}}) < K\bigr\}\right].
\tag{A.2}
$$

**Step 2 (Deterministic counting of low-hit starting residues via maximal low-height runs).** Fix any increment sequence $\widetilde{\mathbf{X}} = (\widetilde{X}_0, \dots, \widetilde{X}_{M_1 - 1}) \in \{0, 1, 2\}^{M_1}$ and any hit set $H \subset \{0, \dots, M_1 - 1\}$ of cardinality $r = |H| < K$. We prove that the number of starting residues $y \in (\mathbb{Z}/d\mathbb{Z})\setminus\{0\}$ whose exact hit set equals $H$ is at most $243^r$.

First handle the degenerate cases:
- If $d \le 13$, every nonzero residue satisfies $|y|_d \ge 1 \ge d/13$, so $H = \{0, \dots, M_1 - 1\}$ has $r = M_1 > K$, and the exceptional count is $0$. Assume henceforth $d > 13$ (so $B_d \ge 1$).
- Decompose the complement $\{0, \dots, M_1 - 1\} \setminus H$ (the low-height times where $|Y_m|_d < d/13$) into $s \ge 0$ maximal contiguous runs of lengths $\ell_1, \dots, \ell_s \ge 1$, separated by $s - 1$ internal hit runs of lengths $t_1, \dots, t_{s-1} \ge 1$, together with initial and terminal hit-run lengths $t_0, t_s \ge 0$. Thus
  $$
  M_1 = \sum_{i=1}^{s} \ell_i + \sum_{i=0}^{s} t_i, \qquad r = \sum_{i=0}^{s} t_i \le K - 1.
  $$
- **Case $s = 0$:** Every time is a hit, so $r = M_1 = B_d + K + 2 > K$, impossible since $r < K$.
- **Case $s = 1$ (which includes $t_0 + t_s = r$, since every internal gap satisfies $t_i \ge 1$):** There is a single contiguous low-height run of length $\ell_1 = M_1 - r \ge B_d + 3$. By the exact integer-propagation argument of Lemma 3.1, the centered representative $y_{\mathrm{start}, 1} \in (-d/13, d/13) \setminus \{0\}$ of the start of this run is divisible by $4^{\ell_1 - 1} \ge 4^{B_d + 2} > d/13$, impossible! Thus the count is $0$.

Assume now $s \ge 2$. Inside each low-height run $i \in \{1, \dots, s\}$, every consecutive pair of times satisfies $|Y_m|_d < d/13$, so as in Lemma 3.1 exact integer propagation holds with zero modular wrap: denoting the run's starting and ending centered representatives by $y_{\mathrm{start}, i}, y_{\mathrm{end}, i} \in (-d/13, d/13)\setminus\{0\}$ and its increment sum by $a_i$, we have $4^{\ell_i - 1} y_{\mathrm{end}, i} = 3^{a_i} y_{\mathrm{start}, i}$. Since $\gcd(4^{\ell_i - 1}, 3^{a_i}) = 1$, there exists a unique nonzero integer $u_i$ such that
$$
y_{\mathrm{start}, i} = 4^{\ell_i - 1} u_i, \qquad y_{\mathrm{end}, i} = 3^{a_i} u_i.
$$
Across the $i$-th internal hit run ($1 \le i \le s - 1$), there are $t_i + 1$ transitions carrying $y_{\mathrm{end}, i}$ to $y_{\mathrm{start}, i+1}$; let $b_i \in \{0, \dots, 2(t_i + 1)\}$ be their increment sum. Then $4^{t_i + 1} y_{\mathrm{start}, i+1} \equiv 3^{b_i} y_{\mathrm{end}, i} \pmod d$, which gives the exact integer **gap equation**
$$
4^{t_i + \ell_{i+1}} u_{i+1} - 3^{a_i + b_i} u_i = k_i d \qquad (1 \le i \le s - 1)
\tag{A.3}
$$
for a unique integer wrap $k_i \in \mathbb{Z}$. Substituting back the endpoint representations $4^{t_i + 1} y_{\mathrm{start}, i+1} - 3^{b_i} y_{\mathrm{end}, i} = k_i d$ and using $|y_{\mathrm{start}, i+1}|, |y_{\mathrm{end}, i}| < d/13$ together with $3^{b_i} \le 9^{t_i + 1}$ yields
$$
|k_i| < \frac{4^{t_i + 1} + 9^{t_i + 1}}{13} < 9^{t_i + 1}.
$$
Hence the number of possible integer values for $k_i$ is at most $2 \cdot 9^{t_i + 1} + 1 \le 27 \cdot 9^{t_i} = 3^{2 t_i + 3} \le 3^{5 t_i} = 243^{t_i}$ (since $t_i \ge 1$). Multiplying over $i = 1, \dots, s - 1$ bounds the number of possible wrap vectors $(k_1, \dots, k_{s-1})$ by $\prod_{i=1}^{s-1} 243^{t_i} \le 243^r$.

Now fix a wrap vector $(k_1, \dots, k_{s-1})$. Telescoping the $s - 1$ linear equations (A.3) eliminates $u_2, \dots, u_s$ and determines an odd multiple of $u_1$ modulo $4^{\sum_{i=1}^{s-1}(t_i + \ell_{i+1})}$, which uniquely determines $u_1$ modulo $4^{\sum_{i=1}^{s-1}(t_i + \ell_{i+1})}$. Multiplying by $4^{\ell_1 - 1}$ uniquely determines $y_{\mathrm{start}, 1} = 4^{\ell_1 - 1} u_1$ modulo
$$
4^{\ell_1 - 1 + \sum_{i=1}^{s-1}(t_i + \ell_{i+1})} = 4^{M_1 - t_0 - t_s - 1}.
$$
Since $t_0 + t_s \le r \le K - 1$, the exponent satisfies $M_1 - t_0 - t_s - 1 \ge (B_d + K + 2) - (K - 1) - 1 = B_d + 2$, whence $4^{M_1 - t_0 - t_s - 1} \ge 4^{B_d + 2} = 16 \cdot 4^{B_d} \ge \frac{16}{13} d > \frac{2d}{13}$. Because the open interval $(-d/13, d/13)$ has length $2d/13$, it contains **at most one** integer in any congruence class modulo $4^{M_1 - t_0 - t_s - 1}$. Invertibility of the preceding $t_0$ modular transitions modulo $d$ then uniquely determines the starting residue $y$.

Summing over all $\binom{M_1}{r}$ choices of hit set $H$ of size $r < K$ yields $\#\{y \neq 0 : N_{M_1}(y, \widetilde{\mathbf{X}}) < K\} \le \sum_{r=0}^{K-1} \binom{M_1}{r} 243^r$ deterministically for every $\widetilde{\mathbf{X}}$, and substituting into (A.2) proves (A.1).

**Step 3 (Asymptotic power saving).** Write $x = \log_2 d$. Then $M_1 = (\frac{1}{2} + \varepsilon_0) x + O(1)$ and $K = \varepsilon_0 x + O(1)$. For $\varepsilon_0 = 0.01$, the second term in (A.1) is bounded by $d^{\kappa + o(1)}$, where
$$
\kappa := \left(\frac{1}{2} + \varepsilon_0\right) H\!\left(\frac{\varepsilon_0}{\frac{1}{2} + \varepsilon_0}\right) + \varepsilon_0 \log_2 243 \approx 0.1503 < 1,
$$
while the first term is at most $d^{1 - \beta(\theta) + o(1)}$ with $\beta(\theta) := \frac{-\varepsilon_0 \log(1 - \gamma_2(\theta))}{\log 2} > 0$. Setting $\eta(\theta) := \min(\frac{1}{2}, \frac{1}{2}\beta(\theta)) > 0$ gives $S_{M_1}^\# \le d^{1 - \eta(\theta)}$ for all sufficiently large $d$ (depending on $\theta$), and hence $S_{M_1}^\# \le C_\theta\, d^{1 - \eta(\theta)}$ for all admissible $d \ge 5$ after absorbing the finite set of smaller moduli into $C_\theta$. $\square$

*Exact finite verification of Step 2:* `pkg_pair_flipping.exact_composite_ls.verify_one_block` exhaustively checks the deterministic counting bound $\sum_{r=0}^{K-1} \binom{M_1}{r} 243^r$ and every run-decomposition invariant across $197\,640$ starting pairs over $d \in \{17, 23, 35, 47, 65, 101\}$ ($K \in \{1, 2\}$) plus $559\,872$ control starts at $(d, K) = (257, 2)$ ($M_1 = 7$, observing `max_count = 2 <= 1702`, `quiet_run_counts = {0: 0, 1: 0, 2: 30}`, and zero all-boundary hit configurations).
