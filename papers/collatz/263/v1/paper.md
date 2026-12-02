# Adjoint Amplification, Almost-Exponential Individual-Modulus Equidistribution, and Universal Logarithmic Half-Life Sharpness for Collatz Parity Numerators

## 1. Introduction

### 1.1. The individual-modulus scaling wall for Collatz parity numerators

For a binary parity word $w = (w_0, \dots, w_{L-1}) \in \{0, 1\}^L$ of odd-step weight $k = O_L(w) = \sum_{j=0}^{L-1} w_j$, the $L$-step shortcut Collatz map $T_0(x) = x/2$, $T_1(x) = (3x+1)/2$ acts as the affine transformation
$$
T_w(x) = \frac{3^k x + \beta_w}{2^L},
\qquad
\beta_w := \sum_{j=0}^{L-1} w_j 2^j 3^{k - O_{j+1}(w)},
\tag{1.1}
$$
where $O_j(w) = \sum_{r=0}^{j-1} w_r$ ($O_0 = 0$). By Böhm–Sontacchi [1], a word $w$ of weight $k \ge 1$ encodes a positive rational cycle of $T$ with denominator $\Delta_{L,k} = 2^L - 3^k > 0$ via $x_0(w) = \beta_w / \Delta_{L,k}$, and a positive integer cycle exists precisely when $k \ge 1$ and $\Delta_{L,k} \mid \beta_w$ (the $k = 0$ word gives $x_0 = 0$). For a fixed slope $p \in [0, 1]$, define the height profile $D_j(w) := O_j(w) - p j$ ($0 \le j \le L$), minimum discrepancy $d_*(w) := \min_{0 \le j < L} D_j(w)$, and archimedean height weight
$$
A_D(w) := \sum_{j=0}^{L-1} w_j 3^{-(D_j(w) - d_*(w))}.
\tag{1.2}
$$
When $p = k/L$, every cyclic shift class in $\Omega_{L,k}$ has at least one discrepancy-minimizing rotation in the ballot-surviving set $E_0(L, k) := \{w \in \Omega_{L,k} : D_j(w) \ge 0 \text{ for } 0 \le j \le L\}$.

Understanding how $\beta_w \bmod d$ distributes across residues as $d$ grows with $L$—especially under ballot conditioning $E_0(L, k)$ and archimedean height weights $A_D(w)$ from [2]—has progressed through three distinct unconditional individual-modulus regimes (for all odd $d \ge 5$ with $\gcd(d, 6) = 1$, with **no** exceptional moduli):
1. **Fixed moduli $d = O(1)$ (`collatz_245` [3]):** Lean-verified zero-residue asymptotics and spectral analysis for fixed odd moduli.
2. **Cube-root-exponential moduli $d \le \exp(c L^{1/3})$ (`collatz_255` [4]):** Unitary-commutator $O_\theta((\log d)^2)$ operator-norm contraction for the twisted transfer operator $P_{\theta, t}|_{H_0}$.
3. **Square-root-exponential moduli $d \le \exp(c\sqrt{L})$ (`collatz_260` [5]):** Adjacent pair-flipping phase escape proving twist-uniform $O_\theta(\log d)$ operator-norm half-life for unconstrained, height-killed, and branch-damped transfer operators, yielding individual-modulus $L^\infty$, total-variation, additive conditional Laplace on $E_0(L, k)$, and threshold-rescaled joint modular–archimedean comparisons up to $d \le \exp(c\sqrt{L})$ (together with a zero-gap large-sieve average over composite moduli up to $2^{(h_2(p)-\varepsilon)L}$, where $h_2(p) := -p\log_2 p - (1-p)\log_2(1-p)$ denotes binary entropy).

Why did `collatz_260` [5] stall at $\exp(c\sqrt{L})$ for individual moduli? Because its pointwise Fourier decay bound $(1 - \gamma_1(\theta))^{\lfloor M/(B_d+1)\rfloor}$ loses a factor $\approx (1 - \gamma_1)$ per block of length $B_d + 1 \asymp \log d$, and summing uniformly over $d - 1$ nonzero frequencies costs an extra factor of $d$, forcing $M \asymp (\log d)^2$ to make $(d - 1)(1 - \gamma_1)^{M/(B_d+1)} \ll 1$. Worse still, `collatz_260` Proposition 5 proved that on resonant Collatz denominators $d = 4^m - 3^m$ and near-critical $4^m - 3^K$, the nonnegative pair-flipping majorant $Q$ has spectral radius $\rho(Q) \ge e^{-C \log m / m} \to 1$, seemingly ruling out any uniform spectral-gap proof past $\exp(c\sqrt{L})$.

### 1.2. Main contributions

This paper breaks the $\exp(c\sqrt{L})$ individual-modulus barrier unconditionally—**without** needing a uniform spectral gap for $Q$—and simultaneously settles the sharpness of the $O_\theta(\log d)$ operator-norm half-life of $P_{\theta, t}|_{H_0}$ for every admissible modulus.

1. **All-$K$ Deterministic Counting & Mixed Two-Norm Contraction (Theorem 1):**
   We show that the deterministic low-hit counting lemma of `collatz_260` Appendix A [5]—originally extracted only at a single fixed threshold $K = \lfloor 0.01 \log_2 d\rfloor$ for a one-block power saving—extends with full uniformity to **every** $K \ge 1$ at block length $b \ge B_d + K$ (saving $2$ steps over $B_d + K + 2$) and with an elementary sharpened integer wrap bound of $15^t$ per internal hit run of length $t$ (replacing $243^t$). Combined with the Doob supermartingale split (introduced in [5, Appendix A]) for the scalar pair-flipping majorant $R_i$ ($i \in \{1, 2\}$), this yields the mixed $L^1/L^\infty$ inequality
   $$
   \langle f, R_i^{B_d + K} \mathbf{1} \rangle
   \le (1 - \gamma_i(\theta))^K \|f\|_1 + C_{B_d + K}(K) \|f\|_\infty
   \qquad (\forall f \ge 0).
   $$
2. **Adjoint Amplification & Almost-Exponential Mass Collapse (Theorem 2):**
   The new mechanism beyond [5, Appendix A] is adjoint reuse combined with adaptive amplification. Because $R_i$ is **doubly substochastic**—every branch of $R_i$ is a bijective permutation of $(\mathbb{Z}/d\mathbb{Z})\setminus\{0\}$ weighted by at most its branch probability—both row sums and column sums of $R_i$ are $\le 1$. Therefore the adjoint iterates $f_t := (R_i^*)^t \mathbf{1}$ satisfy $0 \le f_t \le 1$ pointwise ($\|f_t\|_\infty \le 1$) for **all** $t \ge 0$. Plugging $f = f_t$ into Theorem 1 closes a pure scalar recurrence
   $$
   S_{t + B_d + K}^{(i)}(d) \le (1 - \gamma_i(\theta))^K S_t^{(i)}(d) + C_{B_d + K}(K)
   $$
   for the total $L^1$ Fourier majorant mass $S_t^{(i)}(d) = \langle \mathbf{1}, R_i^t \mathbf{1}\rangle$. Optimizing $K$ adaptively at each block collapses $S_M^{(i)}(d)$ from $d - 1$ to $\varepsilon$ in
   $$
   M_\varepsilon^{(i)}(d) \ll_\theta \log d \bigl[(\log\log d)^2 + \log(1/\varepsilon)\bigr]
   $$
   pair steps—with completely explicit closed-form (Theorem 2(1)) and Stirling-staged (Theorem 2(2)) upper bounds that achieve certified improvements over `collatz_260` on the tested decadal grid (reaching $> 27\times$ at $d = 10^{1000}+1$ and $> 180\times$ at $d = 10^{10000}+1$) and asymptotically dominate `collatz_260` for every fixed $\theta \in (0, 1)$.
3. **Unconditional Individual-Modulus Equidistribution up to $\exp(c_\theta L / (\log L)^2)$ (Theorem 3):**
   Because the scalar $L^1$ Fourier sum $\sum_{\zeta \neq 0} |\mathbb{E}_\theta[W(w) e(-\zeta \beta_w / d)]|$ of **every** contractive pair-factored potential $W : \{0, 1\}^L \to [0, 1]$ is bounded directly by $S_{\lfloor L/2\rfloor}^{(1)}(d)$ (Lemma 2.2), Theorem 2 immediately upgrades every individual-modulus equidistribution theorem of `collatz_260` [5]—relative $L^\infty$, total variation, and threshold-rescaled joint modular–archimedean comparisons with `collatz_256` [2] across contractive pair-factored events with polynomial survival, together with uniform-in-$\lambda$ additive conditional Laplace equidistribution on $E_0(L, k)$—from $d \le \exp(c\sqrt{L})$ to
   $$
   d \le \exp\!\left(c_\theta \frac{L}{(\log L)^2}\right)
   $$
   simultaneously for **every** admissible modulus $d$ coprime to $6$ (zero exceptional moduli).
4. **Universal Logarithmic Half-Life Sharpness & Exact Rotational Spectral Symmetry (Theorem 4):**
   Complementing `collatz_260` Theorem 1's $O_\theta(\log d)$ upper bound on the $L^2$ operator-norm half-life $N_{1/2}(d; \theta, t)$ of $P_{\theta, t}|_{H_0}$, we prove via a short, completely explicit Fourier-lattice vector $\widehat{f}(2^a 3^b) = e^{itb}$ ($0 \le a, b \le K$) that
   $$
   \|P_{\theta, t}^n|_{H_0}\|_{2 \to 2} \ge \frac{K - n + 1}{K + 1}\cos\!\left(\frac{2\pi \cdot 6^K}{d}\right)
   \qquad (0 \le n \le K,\; 6^K < d/4),
   $$
   yielding $N_{1/2}(d; \theta, t) \ge \lfloor \frac{2}{5}\max(0, \lfloor \log_6(d/12)\rfloor) \rfloor + 1$ for **every** admissible $d \ge 5$, **every** $\theta \in (0, 1)$, and **every** twist $t \in \mathbb{R}$. Hence $N_{1/2}(d; \theta, t) = \Theta_\theta(\log d)$ for each fixed $\theta \in (0, 1)$, uniformly in admissible $d$ and $t \in \mathbb{R}$. On each multiplicative $\langle 2, 3\rangle$-orbit of conductor $d' \mid d$, we also prove the exact unitary intertwining $D_\chi^{-1} M_t D_\chi = \zeta_{h_{d'}} M_t$ ($h_{d'} = |\langle 2, 3\rangle / \langle 3\rangle| \pmod{d'}$), explaining the exact $12$-fold rotational spectral symmetry of $d = 3367 = 7\cdot 13\cdot 37$ versus $h = 1$ at $d = 1631 = 7\cdot 233$.

### 1.3. Relation to prior literature and explicit scope limitations

In the affine random-walk literature (Chung–Diaconis–Graham [6], Hildebrand [7, 8], Eberhard–Varjú [9]), almost-all mixing times of order $O(\log d)$ are known for the $x \mapsto 2x + b_n \pmod d$ process with i.i.d. additive steps $b_n \in \{-1, 0, 1\}$ (with [9] establishing sharp mixing for almost all odd moduli and recording an earlier almost-all logarithmic bound in [6], while [8] treats a multiplicatively symmetrized variant). For **individual** odd moduli without exceptional sets, however, obtaining sub-quadratic mixing for the twisted, height-constrained Collatz numerator law $\beta_w \bmod d$—especially under ballot survival $E_0(L, k)$ and exponential archimedean tilts $e^{-\lambda A_D}$—is fundamentally different: the multiplicative step $2^{-1} 3^{w_j}$ is non-constant, height killing breaks group invariance, and on resonant moduli $4^m - 3^m$ the nonnegative pair-flipping majorant has no uniform $L^2$ spectral gap (`collatz_260` Proposition 5). Our adjoint amplification mechanism overcomes the absence of a spectral gap entirely within elementary Fourier-analytic and combinatorial tools.

We emphasize two sharp scope boundaries:
1. **Operator-norm half-life vs. complex spectral radius:** Theorem 4(1) is a finite-time operator-norm lower bound; a long, nearly lossless transient does not force eigenvalues near $1$ for a non-normal operator. We do not claim an asymptotic lower bound on $\rho(P_{\theta, t}|_{H_0})$.
2. **Barrier to all-residue equidistribution at $\Delta_{L,k} = 2^L - 3^k$:** Near the critical Collatz slope $k/L \to \log_3 2$, $|\Omega_{L,k}| = 2^{h_2(k/L)L + o(L)}$ with $h_2(\log_3 2) \approx 0.949956 < 1$. Whenever $\Delta_{L,k} = 2^{L - o(L)}$, there are exponentially fewer words than residues modulo $\Delta_{L,k}$, so relative all-residue equidistribution modulo $\Delta_{L,k}$ itself is impossible even at strictly linear mixing time. Our results advance the individual-modulus scale to $\exp(c_\theta L / (\log L)^2)$ (covering divisors $d \mid \Delta_{L,k}$ that fall inside this window, though not guaranteeing that every cycle denominator possesses such a divisor), while full cycle exclusion at $\Delta_{L,k}$ requires zero-residue- and integer-cycle-specific arithmetic beyond all-residue uniformity.

---

## 2. Setup, Pair-Flipping Majorants, and Adjoint Double-Substochasticity

Throughout this paper, $d \ge 5$ denotes an integer coprime to $6$ (called an **admissible modulus**), $\theta \in (0, 1)$ is a Bernoulli bias parameter, and $e(z) := e^{2\pi i z}$. For $y \in \mathbb{Z}/d\mathbb{Z}$, we write $|y|_d := \min(y \bmod d,\; d - (y \bmod d)) \in [0, (d-1)/2]$ for its centered distance to $0$, and define the **safe-zone escape depth**
$$
B_d := \max\!\bigl\{0,\; \lceil \log_4(d/13) \rceil\bigr\}
= \min\{B \in \mathbb{Z}_{\ge 0} : 13 \cdot 4^B \ge d\}.
\tag{2.1}
$$
Note that $B_d = 0$ for $d \in \{5, 7, 11, 13\}$ and $B_d \ge 1$ for all admissible $d \ge 17$.

### 2.1. Scalar and squared pair-flipping majorants $R_1, R_2$

Define the nonnegative damping functions on $(\mathbb{Z}/d\mathbb{Z}) \setminus \{0\}$:
$$
f_1(y) := \max\!\bigl\{\tfrac{1}{2},\; |\cos(\pi y / d)|\bigr\},
\qquad
f_2(y) := f_1(y)^2 = \max\!\bigl\{\tfrac{1}{4},\; \cos^2(\pi y / d)\bigr\},
\tag{2.2}
$$
and the corresponding per-hit decay constants
$$
\gamma_i(\theta) := 2\theta(1-\theta)\bigl(1 - \cos^i(\pi/13)\bigr),
\qquad
\alpha_i(\theta) := -\log\bigl(1 - \gamma_i(\theta)\bigr) > 0
\qquad (i \in \{1, 2\}).
\tag{2.3}
$$
Explicitly, $\gamma_1(\theta) = 2\theta(1-\theta)(1 - \cos(\pi/13))$ and $\gamma_2(\theta) = 2\theta(1-\theta)\sin^2(\pi/13)$. On the $(d - 1)$-dimensional Euclidean space $\mathbb{R}^{(\mathbb{Z}/d\mathbb{Z})\setminus\{0\}}$ with standard inner product $\langle u, v\rangle = \sum_{y \neq 0} u(y) v(y)$, define the nonnegative linear operators $R_1, R_2$ by
$$
(R_i f)(y) := p_0 f(4^{-1} y) + p_1 f_i(y) f(3\cdot 4^{-1} y) + p_2 f(9\cdot 4^{-1} y),
\tag{2.4}
$$
where $(p_0, p_1, p_2) := ((1-\theta)^2,\; 2\theta(1-\theta),\; \theta^2)$ is the $\operatorname{Bin}(2, \theta)$ probability distribution and $4^{-1}, 3^{-1}$ denote inverses modulo $d$. (In the notation of `collatz_260` [5], $R_1 = Q_1$ and $R_2 = Q_\#$.)

For $t \ge 0$, let $\mathbf{1} \in \mathbb{R}^{(\mathbb{Z}/d\mathbb{Z})\setminus\{0\}}$ be the all-ones vector and define the **total $L^1$ majorant mass**
$$
S_t^{(i)}(d) := \langle \mathbf{1}, R_i^t \mathbf{1}\rangle = \sum_{y \in (\mathbb{Z}/d\mathbb{Z})\setminus\{0\}} (R_i^t \mathbf{1})(y),
\qquad S_0^{(i)}(d) = d - 1.
\tag{2.5}
$$
Probabilistically, let $\widetilde{X}_0, \widetilde{X}_1, \dots$ be i.i.d. $\operatorname{Bin}(2, \theta)$ random variables, and consider the reversed multiplicative Markov chain $Y_0 = y$, $Y_{m+1} \equiv 4^{-1} 3^{\widetilde{X}_m} Y_m \pmod d$. By induction on $t \ge 0$,
$$
(R_i^t \mathbf{1})(y) = \mathbb{E}_y\!\left[\prod_{m=0}^{t-1} f_i(Y_m)^{\mathbf{1}_{\{\widetilde{X}_m = 1\}}}\right].
\tag{2.6}
$$

**Lemma 2.1 (Explicit adjoint, double-substochasticity, and mass monotonicity).** *For every admissible $d \ge 5$, every $\theta \in (0, 1)$, and each $i \in \{1, 2\}$:*
1. *The transpose (adjoint) $R_i^*$ acts explicitly on $\mathbb{R}^{(\mathbb{Z}/d\mathbb{Z})\setminus\{0\}}$ by*
   $$
   (R_i^* u)(z) = p_0 u(4 z) + p_1 f_i(4\cdot 3^{-1} z) u(4\cdot 3^{-1} z) + p_2 u(4\cdot 9^{-1} z).
   \tag{2.7}
   $$
2. *Both $R_i$ and $R_i^*$ are entrywise nonnegative and substochastic: $0 \le R_i \mathbf{1} \le \mathbf{1}$ and $0 \le R_i^* \mathbf{1} \le \mathbf{1}$ pointwise. Consequently, for every integer $t \ge 0$, the adjoint iterate $f_t := (R_i^*)^t \mathbf{1}$ satisfies*
   $$
   0 \le f_t(z) \le 1 \quad (\forall z \neq 0),
   \qquad \|f_t\|_\infty \le 1,
   \qquad \|f_t\|_1 = S_t^{(i)}(d).
   \tag{2.8}
   $$
3. *The sequence $t \mapsto S_t^{(i)}(d)$ is nonincreasing: $S_{t+1}^{(i)}(d) \le S_t^{(i)}(d)$ for all $t \ge 0$.*

*Proof.* Since $\gcd(d, 6) = 1$, each of the maps $y \mapsto 4^{-1} y$, $y \mapsto 3\cdot 4^{-1} y$, and $y \mapsto 9\cdot 4^{-1} y$ is a bijection on $(\mathbb{Z}/d\mathbb{Z})\setminus\{0\}$. Reindexing the three sums in $\langle u, R_i v\rangle = \sum_{y \neq 0} u(y)(R_i v)(y)$ via $z = 4^{-1} y$, $z = 3\cdot 4^{-1} y$, and $z = 9\cdot 4^{-1} y$ yields (2.7) directly. Since $0 \le f_i \le 1$ and $p_0 + p_1 + p_2 = 1$, both $(R_i \mathbf{1})(y) = p_0 + p_1 f_i(y) + p_2 \le 1$ and $(R_i^* \mathbf{1})(z) = p_0 + p_1 f_i(4\cdot 3^{-1} z) + p_2 \le 1$ hold pointwise. By induction on $t \ge 0$ using entrywise nonnegativity of $R_i^*$, $0 \le (R_i^*)^t \mathbf{1} \le \mathbf{1}$ pointwise, giving $\|f_t\|_\infty \le 1$ and $\|f_t\|_1 = \langle (R_i^*)^t \mathbf{1}, \mathbf{1}\rangle = \langle \mathbf{1}, R_i^t \mathbf{1}\rangle = S_t^{(i)}(d)$. Finally, $R_i \mathbf{1} \le \mathbf{1}$ and nonnegativity of $R_i^t$ imply $R_i^{t+1} \mathbf{1} = R_i^t(R_i \mathbf{1}) \le R_i^t \mathbf{1}$ pointwise, so $S_{t+1}^{(i)}(d) \le S_t^{(i)}(d)$. $\square$

### 2.2. Reduction of weighted Fourier sums to $S_{\lfloor L/2\rfloor}^{(i)}(d)$

Recall from `collatz_260` [5, Section 4.1] that for any length $L = 2M + \varepsilon$ ($M = \lfloor L/2\rfloor$, $\varepsilon \in \{0, 1\}$), with adjacent pair sums $\mathbf{X} = (X_0, \dots, X_{M-1}) \in \{0, 1, 2\}^M$ ($X_r = w_{2r} + w_{2r+1}$) and optional final bit $b = w_{2M}$ ($b = 0$ if $\varepsilon = 0$), a function $W : \{0, 1\}^L \to [0, 1]$ is a **contractive pair-factored potential** if
$$
W(w) = G(\mathbf{X}, b) \prod_{r:\, X_r = 1} \alpha_r(\mathbf{X}, b;\; w_{2r}),
\qquad G(\mathbf{X}, b) \in [0, 1],\quad \alpha_r(\mathbf{X}, b; 0), \alpha_r(\mathbf{X}, b; 1) \in [0, 1].
\tag{2.9}
$$
By [5, Lemma 4.1], this class contains the indicators of fixed-weight words $\Omega_{L,k}$, ballot-surviving canonical rotations $E_0(L, k)$, strictly positive bridges, arbitrary moving barriers $\{D_j(w) \ge h_j\}$ and two-sided corridors $\{a_j \le D_j(w) \le b_j\}$, negative exponential tilts $\mathbf{1}_{E_0}(w) e^{-\lambda A_D(w)}$ for all $\lambda \ge 0$, and intersections with pair-measurable archimedean proxy events $\{B(\mathbf{X}, b) \ge u\}$.

**Lemma 2.2 (Weighted Fourier-sum reduction to $S_{\lfloor L/2\rfloor}^{(i)}(d)$).** *Let $d \ge 5$ with $\gcd(d, 6) = 1$, $\theta \in (0, 1)$, $L \ge 1$, and $M = \lfloor L/2\rfloor$. For every contractive pair-factored potential $W : \{0, 1\}^L \to [0, 1]$, under the i.i.d. $\operatorname{Bernoulli}(\theta)$ measure $\mathbb{P}_\theta$ on $\{0, 1\}^L$,*
$$
\sum_{\zeta = 1}^{d-1} \bigl|\mathbb{E}_\theta\!\left[W(w)\, e(-\zeta \beta_w / d)\right]\bigr|
\le S_M^{(1)}(d),
\qquad
\sum_{\zeta = 1}^{d-1} \bigl|\mathbb{E}_\theta\!\left[W(w)\, e(-\zeta \beta_w / d)\right]\bigr|^2
\le S_M^{(2)}(d).
\tag{2.10}
$$

*Proof.* Write $L = 2M + \varepsilon$ ($\varepsilon \in \{0, 1\}$). Conditioning $\mathbb{E}_\theta[W(w) e(-\zeta \beta_w / d)]$ on $(\mathbf{X}, b)$ as in [5, Section 4.2], the orientations of mixed pairs ($X_r = 1$) are conditionally independent fair choices in $\{(1, 0), (0, 1)\}$, and switching $(1, 0) \to (0, 1)$ at pair $r$ shifts $\beta_w$ by $\psi_r = 4^r 3^{\sum_{s=r+1}^{M-1} X_s + \varepsilon b}$. Using (2.9), $G(\mathbf{X}, b) \le 1$, and the unit-square convexity identity $\max_{a, b_0 \in [0, 1]} \frac{1}{2}|a + b_0 e(-\zeta \psi_r / d)| = f_1(\zeta \psi_r)$, we obtain for every $\zeta \in (\mathbb{Z}/d\mathbb{Z})\setminus\{0\}$:
$$
\bigl|\mathbb{E}_\theta[W(w) e(-\zeta \beta_w / d) \mid \mathbf{X}, b]\bigr|
\le \prod_{r:\, X_r = 1} f_1(\zeta \psi_r).
$$
Taking expectations over $(\mathbf{X}, b)$ gives $|\mathbb{E}_\theta[W(w) e(-\zeta \beta_w / d)]|^i \le \mathbb{E}_\theta[\prod_{r: X_r = 1} f_i(\zeta \psi_r)]$ for both $i = 1$ (triangle inequality) and $i = 2$ (Jensen's inequality and $f_1^2 = f_2$). Reversing the pair index via $m = M - 1 - r$ and conditioning on $b \in \{0, 1\}$ identifies the right-hand side via (2.6) as
$$
\bigl|\mathbb{E}_\theta[W(w) e(-\zeta \beta_w / d)]\bigr|^i
\le (1 - \theta)\,(R_i^M \mathbf{1})(4^{M-1}\zeta) + \theta\,(R_i^M \mathbf{1})(4^{M-1} 3^\varepsilon \zeta).
$$
Because $\gcd(d, 6) = 1$, both $\zeta \mapsto 4^{M-1}\zeta \bmod d$ and $\zeta \mapsto 4^{M-1} 3^\varepsilon \zeta \bmod d$ are bijections on $(\mathbb{Z}/d\mathbb{Z})\setminus\{0\}$. Summing over $\zeta = 1, \dots, d-1$ therefore yields $(1-\theta) S_M^{(i)}(d) + \theta S_M^{(i)}(d) = S_M^{(i)}(d)$, proving (2.10). $\square$

---

## 3. Theorem 1: All-$K$ Deterministic Counting and Mixed Two-Norm Inequality

For any integer block length $b \ge 1$, any starting residue $y \in (\mathbb{Z}/d\mathbb{Z})\setminus\{0\}$, and any increment sequence $\widetilde{\mathbf{X}} = (\widetilde{X}_0, \dots, \widetilde{X}_{b-1}) \in \{0, 1, 2\}^b$, let $Y_0 = y$, $Y_{m+1} \equiv 4^{-1} 3^{\widetilde{X}_m} Y_m \pmod d$, and define the safe-zone exit (hit) indicators and total hit count
$$
H_m(y, \widetilde{\mathbf{X}}) := \mathbf{1}_{\{|Y_m|_d \ge d/13\}},
\qquad
N_b(y, \widetilde{\mathbf{X}}) := \sum_{m=0}^{b-1} H_m(y, \widetilde{\mathbf{X}}).
\tag{3.1}
$$

**Lemma 3.1 (All-$K$ deterministic low-hit counting with sharp wrap base $15$).** *Let $d \ge 5$ with $\gcd(d, 6) = 1$. For every integer $K \ge 1$, every block length $b \ge B_d + K$, and every fixed increment sequence $\widetilde{\mathbf{X}} \in \{0, 1, 2\}^b$,*
$$
\#\bigl\{y \in (\mathbb{Z}/d\mathbb{Z})\setminus\{0\} : N_b(y, \widetilde{\mathbf{X}}) < K\bigr\}
\le C_b(K) := \sum_{r=1}^{K-1} \binom{b}{r} 15^r,
\tag{3.2}
$$
*where the empty sum for $K = 1$ equals $0$.*

*Proof.* If $d \le 13$, then $B_d = 0$ and every $y \in (\mathbb{Z}/d\mathbb{Z})\setminus\{0\}$ satisfies $|y|_d \ge 1 \ge d/13$, so $N_b(y, \widetilde{\mathbf{X}}) = b \ge K$ for all $y \neq 0$, and the left-hand side of (3.2) is $0$. Assume henceforth $d \ge 17$, so $B_d \ge 1$ and $4^{B_d} \ge d/13$.

Fix $\widetilde{\mathbf{X}} \in \{0, 1, 2\}^b$ and any subset $H \subset \{0, \dots, b-1\}$ of cardinality $r = |H| \le K - 1$. We prove that the number of starting residues $y \neq 0$ whose exact hit set $\{m < b : |Y_m|_d \ge d/13\}$ equals $H$ is $0$ when $r = 0$, and at most $15^r$ when $1 \le r \le K - 1$.

Decompose the complement $\{0, \dots, b-1\} \setminus H$ (the low-height times where $|Y_m|_d < d/13$) into $s \ge 0$ maximal contiguous runs of lengths $\ell_1, \dots, \ell_s \ge 1$, separated by $s - 1$ internal hit runs of lengths $t_1, \dots, t_{s-1} \ge 1$, together with initial and terminal hit-run lengths $t_0, t_s \ge 0$, so that
$$
\sum_{i=1}^s \ell_i + \sum_{i=0}^s t_i = b,
\qquad
\sum_{i=0}^s t_i = r \le K - 1.
$$
- **Case $s = 0$:** Every time is a hit, so $r = b \ge B_d + K > K - 1$, impossible.
- **Case $s = 1$ (which includes $r = 0$):** There is a single contiguous low-height run of length $\ell_1 = b - r \ge (B_d + K) - (K - 1) = B_d + 1$. Along any consecutive step inside a low-height run, both centered representatives $y_m, y_{m+1} \in (-d/13, d/13)\setminus\{0\}$ satisfy $4 y_{m+1} \equiv 3^{\widetilde{X}_m} y_m \pmod d$ with $|4 y_{m+1} - 3^{\widetilde{X}_m} y_m| < (4 + 9)d/13 = d$, so exact integer equality $4 y_{m+1} = 3^{\widetilde{X}_m} y_m$ holds with zero modular wrap. Inducting across the run shows $4^{\ell_1 - 1}$ divides the starting centered representative $y_{\mathrm{start}, 1} \in (-d/13, d/13)\setminus\{0\}$, whence $|y_{\mathrm{start}, 1}| \ge 4^{\ell_1 - 1} \ge 4^{B_d} \ge d/13$, contradicting $|y_{\mathrm{start}, 1}| < d/13$. Thus the count is $0$.

Assume now $s \ge 2$ (which forces $r \ge s - 1 \ge 1$). Inside each low-height run $i \in \{1, \dots, s\}$, exact integer propagation yields $4^{\ell_i - 1} y_{\mathrm{end}, i} = 3^{a_i} y_{\mathrm{start}, i}$ where $a_i$ is the increment sum across the $\ell_i - 1$ internal transitions of run $i$. Since $\gcd(4^{\ell_i - 1}, 3^{a_i}) = 1$, there is a unique nonzero integer $u_i$ such that
$$
y_{\mathrm{start}, i} = 4^{\ell_i - 1} u_i,
\qquad
y_{\mathrm{end}, i} = 3^{a_i} u_i.
$$
Across the $i$-th internal hit run ($1 \le i \le s - 1$), there are $t_i + 1$ transitions carrying $y_{\mathrm{end}, i}$ to $y_{\mathrm{start}, i+1}$; let $b_i \in \{0, \dots, 2(t_i + 1)\}$ be their increment sum. Then $4^{t_i + 1} y_{\mathrm{start}, i+1} - 3^{b_i} y_{\mathrm{end}, i} = k_i d$ for a unique integer wrap $k_i \in \mathbb{Z}$, which substitutes to the exact integer gap equation
$$
4^{t_i + \ell_{i+1}} u_{i+1} - 3^{a_i + b_i} u_i = k_i d
\qquad (1 \le i \le s - 1).
\tag{3.3}
$$
Because $|y_{\mathrm{start}, i+1}|, |y_{\mathrm{end}, i}| < d/13$ strictly and $3^{b_i} \le 9^{t_i + 1}$, dividing $|k_i d| < (4^{t_i + 1} + 9^{t_i + 1}) d/13$ by $d$ yields the strict bound
$$
|k_i| < \frac{4^{t_i + 1} + 9^{t_i + 1}}{13}.
\tag{3.4}
$$
We claim that the number of integer values $k_i$ satisfying (3.4) is at most $15^{t_i}$ for every $t_i \ge 1$:
- For $t_i = 1$: $(4^2 + 9^2)/13 = 97/13 = 7 + 6/13$, so $|k_i| \le 7$, giving at most $2 \cdot 7 + 1 = 15 = 15^1$ values.
- For $t_i \ge 2$: since $4^{t_i + 1} = 16 \cdot 4^{t_i - 1} \le 16 \cdot 9^{t_i - 1}$, we have $2(4^{t_i + 1} + 9^{t_i + 1})/13 + 1 \le \frac{194}{13} \cdot 9^{t_i - 1} + 1 < 15 \cdot 9^{t_i - 1} + 1 < 15^{t_i}$ (as $15^{t_i} - 15\cdot 9^{t_i - 1} \ge 15(15 - 9) = 90 > 1$).

Multiplying over $i = 1, \dots, s - 1$ bounds the number of possible wrap vectors $(k_1, \dots, k_{s-1})$ by $\prod_{i=1}^{s-1} 15^{t_i} = 15^{r - t_0 - t_s} \le 15^r$.

Now fix a wrap vector $(k_1, \dots, k_{s-1})$. Write $A_i := 4^{t_i + \ell_{i+1}}$ and $B_i := 3^{a_i + b_i}$ in (3.3), and set $P_i := \prod_{j=1}^{i-1} A_j$, $Q_i := \prod_{j=i+1}^{s-1} B_j$. Summing $P_i Q_i (A_i u_{i+1} - B_i u_i) = P_i Q_i k_i d$ over $i = 1, \dots, s - 1$ telescopes to
$$
\left(\prod_{j=1}^{s-1} A_j\right) u_s - \left(\prod_{j=1}^{s-1} B_j\right) u_1
= \left(\sum_{i=1}^{s-1} P_i Q_i k_i\right) d.
$$
Since $\prod_{j=1}^{s-1} B_j$ is an odd power of $3$, this uniquely determines $u_1$ modulo $\prod_{j=1}^{s-1} A_j = 4^{\sum_{j=1}^{s-1}(t_j + \ell_{j+1})}$. Multiplying by $4^{\ell_1 - 1}$ uniquely determines $y_{\mathrm{start}, 1} = 4^{\ell_1 - 1} u_1$ modulo $4^E$, where
$$
E := \ell_1 - 1 + \sum_{j=1}^{s-1}(t_j + \ell_{j+1}) = b - t_0 - t_s - 1.
$$
Because $s \ge 2$, there is at least one internal hit run ($t_1 \ge 1$), so $t_0 + t_s = r - \sum_{i=1}^{s-1} t_i \le r - 1 \le K - 2$. Hence
$$
E = b - t_0 - t_s - 1 \ge (B_d + K) - (K - 2) - 1 = B_d + 1,
\qquad
4^E \ge 4^{B_d + 1} = 4 \cdot 4^{B_d} \ge \frac{4 d}{13} > \frac{2 d}{13}.
$$
Since the open interval $(-d/13, d/13)$ has length $2d/13$, it contains **at most one** integer in any residue class modulo $4^E$. Invertibility of the initial $t_0$ transitions modulo $d$ then uniquely determines $y$. Summing $15^r$ over all $\binom{b}{r}$ hit sets of size $1 \le r \le K - 1$ proves (3.2). $\square$

**Lemma 3.2 (Elementary upper bounds on $C_b(K)$).**
1. *For every integer $b \ge 1$ and every integer $K \ge 2$,*
   $$
   C_b(K) = \sum_{r=1}^{K-1} \binom{b}{r} 15^r \le (16 b)^{K - 1}.
   \tag{3.5}
   $$
2. *For every integer $B_d \ge 1$, every integer $2 \le K \le B_d + 1$, and $b = B_d + K$,*
   $$
   C_b(K) \le \frac{15}{14} \binom{b}{K - 1} 15^{K - 1} \le \left(\frac{44\,(2 B_d + 1)}{K - 1}\right)^{K - 1}.
   \tag{3.6}
   $$

*Proof.* **(1)** For $K = 2$, $C_b(2) = 15 b < 16 b = (16 b)^1$. For $K \ge 3$, using $\binom{b}{r} \le b^r$ and $15 b \ge 15$,
$$
C_b(K) \le \sum_{r=1}^{K-1} (15 b)^r < \frac{15 b}{15 b - 1}(15 b)^{K-1} \le \frac{15}{14}\left(\frac{15}{16}\right)^{K-1} (16 b)^{K-1} \le \frac{15}{14}\cdot\frac{225}{256}(16 b)^{K-1} < (16 b)^{K-1}.
$$
**(2)** When $2 \le K \le B_d + 1$ and $b = B_d + K$, we have $K - 1 \le B_d$ and $b - (K - 1) = B_d + 1$. Thus for every $2 \le r \le K - 1$, the ratio of consecutive summands satisfies
$$
\frac{\binom{b}{r-1} 15^{r-1}}{\binom{b}{r} 15^r} = \frac{r}{15(b - r + 1)} \le \frac{K - 1}{15(B_d + 2)} < \frac{1}{15}.
$$
Summing the geometric series gives $C_b(K) < \frac{15}{14}\binom{b}{K-1} 15^{K-1}$. Using $\binom{b}{m} \le \frac{b^m}{m!} \le \left(\frac{e b}{m}\right)^m$ (from $e^m > m^m / m!$), $b \le 2 B_d + 1$, $\frac{15}{14} \le \left(\frac{15}{14}\right)^{K-1}$ for $K \ge 2$, and $\frac{225 e}{14} < 43.69 < 44$ proves (3.6). $\square$

**Theorem 1 (Mixed $L^1/L^\infty$ two-norm contraction and closed adjoint recurrence).** *Let $d \ge 5$ with $\gcd(d, 6) = 1$, $\theta \in (0, 1)$, and $i \in \{1, 2\}$. For every nonnegative vector $f : (\mathbb{Z}/d\mathbb{Z})\setminus\{0\} \to \mathbb{R}_{\ge 0}$, every integer $K \ge 1$, and every integer $b \ge B_d + K$,*
$$
\langle f, R_i^b \mathbf{1}\rangle \le \bigl(1 - \gamma_i(\theta)\bigr)^K \|f\|_1 + C_b(K) \|f\|_\infty.
\tag{3.7}
$$
*In particular, taking $f = f_t := (R_i^*)^t \mathbf{1}$ yields the closed unconditional scalar recurrence*
$$
S_{t + b}^{(i)}(d) \le \bigl(1 - \gamma_i(\theta)\bigr)^K S_t^{(i)}(d) + C_b(K)
\qquad (\forall\, t \ge 0,\; K \ge 1,\; b \ge B_d + K),
\tag{3.8}
$$
*with the $K = 1, b = B_d + 1$ special case $S_{t + B_d + 1}^{(i)}(d) \le (1 - \gamma_i(\theta)) S_t^{(i)}(d)$.*

*Proof.* Set $a := 1 - \gamma_i(\theta)$ and $Z_m := f_i(Y_m)^{\mathbf{1}_{\{\widetilde{X}_m = 1\}}} \in [0, 1]$. With respect to the pre-increment filtration $\mathcal{F}_m = \sigma(\widetilde{X}_0, \dots, \widetilde{X}_{m-1})$, the adapted process $\mathcal{M}_0 := 1$, $\mathcal{M}_{m+1} := \mathcal{M}_m Z_m / a^{H_m}$ is a nonnegative supermartingale (on $\{H_m = 0\}$, $Z_m \le 1$; on $\{H_m = 1\}$, $|Y_m|_d \ge d/13$ implies $f_i(Y_m) \le \cos^i(\pi/13)$ and $\mathbb{E}[Z_m \mid \mathcal{F}_m] \le a$). Hence $\mathbb{E}_y[\mathcal{M}_b] \le 1$ for every $y \neq 0$, and splitting (2.6) on $\{N_b \ge K\}$ versus $\{N_b < K\}$ gives the pointwise bound
$$
(R_i^b \mathbf{1})(y)
= \mathbb{E}_y\!\left[\mathcal{M}_b a^{N_b};\; N_b \ge K\right] + \mathbb{E}_y\!\left[\prod_{m=0}^{b-1} Z_m;\; N_b < K\right]
\le a^K + \mathbb{P}_y(N_b < K).
\tag{3.9}
$$
Multiplying (3.9) by $f(y) \ge 0$ and summing over $y \neq 0$ yields
$$
\langle f, R_i^b \mathbf{1}\rangle
\le a^K \|f\|_1 + \|f\|_\infty \sum_{y \neq 0} \mathbb{P}_y(N_b < K)
= a^K \|f\|_1 + \|f\|_\infty \mathbb{E}_{\widetilde{\mathbf{X}}}\!\left[\#\{y \neq 0 : N_b(y, \widetilde{\mathbf{X}}) < K\}\right].
$$
Applying Lemma 3.1 proves (3.7). Finally, for $f_t = (R_i^*)^t \mathbf{1}$, we have $\langle f_t, R_i^b \mathbf{1}\rangle = \langle \mathbf{1}, R_i^{t+b} \mathbf{1}\rangle = S_{t+b}^{(i)}(d)$, while Lemma 2.1(2) gives $\|f_t\|_1 = S_t^{(i)}(d)$ and $\|f_t\|_\infty \le 1$. Substituting into (3.7) gives (3.8), and $C_{B_d + 1}(1) = 0$ gives the $K = 1$ tail inequality. $\square$

---

## 4. Theorem 2: Adjoint Amplification Mass Collapse and Certified Crossovers

Iterating (3.8) with adaptively chosen $K_j$ and $b_j = B_d + K_j$ collapses $S_M^{(i)}(d)$ from $d - 1$ down to $\varepsilon$ in $O_\theta(\log d [(\log\log d)^2 + \log(1/\varepsilon)])$ pair steps. We prove two complementary explicit theorems: a **globally valid closed-form bound** (Theorem 2(1)) with zero asymptotic caveats, and a **Stirling-staged refinement** (Theorem 2(2)) that sharpens the asymptotic leading constant by an exact factor of $2$.

### 4.1. Theorem 2: Global closed-form and Stirling-staged collapse

Fix $i \in \{1, 2\}$, $\theta \in (0, 1)$, an admissible modulus $d \ge 5$, and a target threshold $\varepsilon \in (0, 1]$. Write $\alpha := \alpha_i(\theta) = -\log(1 - \gamma_i(\theta))$ and $u_0 := \log(d - 1)$.

**Theorem 2 (Adjoint amplification mass collapse).**
1. *(Globally explicit closed-form bound)* *If $B_d = 0$ ($d \le 13$), define $M_{\mathrm{cf}}^{(i)}(d; \theta, \varepsilon) := \max\{0, \lceil (u_0 + \log(1/\varepsilon))/\alpha \rceil\}$. If $B_d \ge 1$ ($d \ge 17$), set*
   $$
   H := \log\bigl(16(2 B_d + 1)\bigr),
   \qquad
   \delta := \log\!\left(\frac{H + \alpha}{\alpha}\right),
   \qquad
   \lambda := \frac{H}{H + \alpha},
   \qquad
   u_\infty := 1 + \alpha + \delta,
   \tag{4.1}
   $$
   *and $U_* := \max\{2 u_\infty,\; H + 2\alpha + \delta\}$. Define*
   $$
   N_{\mathrm{amp}} := \begin{cases} 0 & \text{if } u_0 \le U_*, \\ \left\lceil \dfrac{\log\!\left((u_0 - u_\infty)/(U_* - u_\infty)\right)}{\log(1 + \alpha / H)} \right\rceil & \text{if } u_0 > U_*, \end{cases}
   \qquad
   T_{\mathrm{amp}} := \begin{cases} 0 & \text{if } u_0 \le U_*, \\ \left\lceil \left(B_d + \dfrac{1}{H + \alpha}\right) N_{\mathrm{amp}} + \dfrac{u_0 - H}{\alpha} \right\rceil & \text{if } u_0 > U_*, \end{cases}
   \tag{4.2}
   $$
   *and $N_{\mathrm{tail}} := \max\{0, \lceil (\min(u_0, U_*) + \log(1/\varepsilon))/\alpha \rceil\}$, and set $M_{\mathrm{cf}}^{(i)}(d; \theta, \varepsilon) := T_{\mathrm{amp}} + N_{\mathrm{tail}}(B_d + 1)$. Then for **every** admissible $d \ge 5$, **every** $\theta \in (0, 1)$, and **every** $\varepsilon \in (0, 1]$,*
   $$
   S_M^{(i)}(d) \le \varepsilon \qquad \text{for all } M \ge M_{\mathrm{cf}}^{(i)}(d; \theta, \varepsilon).
   \tag{4.3}
   $$
   *Asymptotically as $d \to \infty$, $M_{\mathrm{cf}}^{(i)}(d; \theta, \varepsilon) = \frac{1}{2\alpha_i(\theta)\log 2}(\log d)(\log\log d)^2(1 + o_\theta(1)) + O_\theta(\log d[\log\log d + \log(1/\varepsilon)])$.*
2. *(Stirling-staged factor-of-two asymptotic refinement)* *If $B_d = 0$, set $M_{\mathrm{st}}^{(i)}(d; \theta, \varepsilon) := M_{\mathrm{cf}}^{(i)}(d; \theta, \varepsilon)$. If $B_d \ge 1$, set $A := 44$, $H_{\max} := \log(A(2 B_d + 1))$, $\delta_{\max} := \log((H_{\max} + \alpha)/\alpha)$, $u_{\infty, \max} := 1 + \alpha + \delta_{\max}$, and $U_*^{\mathrm{st}} := \max\{2 u_{\infty, \max},\; 2(H_{\max} + 2\alpha + \delta_{\max})\}$. If $u_0 \le U_*^{\mathrm{st}}$, set $M_{\mathrm{st}}^{(i)}(d; \theta, \varepsilon) := \max\{0, \lceil (u_0 + \log(1/\varepsilon))/\alpha \rceil\}(B_d + 1)$. If $u_0 > U_*^{\mathrm{st}}$, set $M_{\max} := \lfloor \log(u_0 / U_*^{\mathrm{st}}) \rfloor$, $y_m := u_0 e^{-m}$ ($0 \le m \le M_{\max}$), $y_{M_{\max}+1} := U_*^{\mathrm{st}}$, $H_m := \min\{H_{\max},\; (m+1) + \log(132(H_{\max} + \alpha))\}$, $\delta_m := \log((H_m + \alpha)/\alpha)$, $u_{\infty, m} := 1 + \alpha + \delta_m$,*
   $$
   N_m := \begin{cases} 0 & \text{if } y_m \le y_{m+1}, \\ \left\lceil \dfrac{\log\!\left((y_m - u_{\infty, m})/(y_{m+1} - u_{\infty, m})\right)}{\log(1 + \alpha / H_m)} \right\rceil & \text{if } y_m > y_{m+1}, \end{cases}
   \qquad
   T_{\mathrm{amp}}^{\mathrm{st}} := \left\lceil \sum_{m=0}^{M_{\max}} \left(B_d + \frac{1}{H_m + \alpha}\right) N_m + \frac{u_0 - H_{M_{\max}}}{\alpha} \right\rceil,
   $$
   *and $M_{\mathrm{st}}^{(i)}(d; \theta, \varepsilon) := T_{\mathrm{amp}}^{\mathrm{st}} + \max\{0, \lceil (U_*^{\mathrm{st}} + \log(1/\varepsilon))/\alpha \rceil\}(B_d + 1)$. Then $S_M^{(i)}(d) \le \varepsilon$ for all $M \ge M_{\mathrm{st}}^{(i)}(d; \theta, \varepsilon)$, and as $d \to \infty$,*
   $$
   M_{\mathrm{st}}^{(i)}(d; \theta, \varepsilon)
   \le \frac{1}{4\alpha_i(\theta)\log 2}(\log d)(\log\log d)^2\bigl(1 + o_\theta(1)\bigr)
   + O_\theta\bigl(\log d \cdot (\log\log d + \log(1/\varepsilon))\bigr).
   \tag{4.4}
   $$

*Proof.*
**(1)** If $B_d = 0$, then $K = 1, b = 1$ in (3.8) gives $S_M^{(i)}(d) \le e^{-\alpha M}(d-1) \le \varepsilon$ for $M \ge M_{\mathrm{cf}}$. Assume now $B_d \ge 1$. If $u_0 \le U_*$, applying $N_{\mathrm{tail}}$ blocks of length $B_d + 1$ ($K = 1$) in (3.8) yields $S_{N_{\mathrm{tail}}(B_d + 1)}^{(i)}(d) \le e^{-\alpha N_{\mathrm{tail}} + u_0} \le \varepsilon$, and monotonicity (Lemma 2.1(3)) extends this to all $M \ge M_{\mathrm{cf}}$.

Assume $u_0 > U_*$. Define recursively $t_0 := 0$, $v_0 := u_0$, and while $v_j > U_*$ (for $j = 0, 1, \dots$ until the first index $N$ with $v_N \le U_*$):
$$
K_j := \left\lfloor \frac{v_j + H - \delta}{H + \alpha} \right\rfloor,
\qquad
b_j := B_d + K_j,
\qquad
t_{j+1} := t_j + b_j,
\qquad
v_{j+1} := \log\!\bigl(e^{v_j - \alpha K_j} + e^{(K_j - 1) H}\bigr).
\tag{4.5}
$$
We check that $2 \le K_j \le B_d + 1$ whenever $v_j \in (U_*, u_0]$:
- *Lower bound:* $v_j > U_* \ge H + 2\alpha + \delta$ implies $(v_j + H - \delta)/(H + \alpha) > 2$, so $K_j \ge 2$.
- *Upper bound:* Since $v_j \le u_0 < \log 13 + B_d \log 4$ and $\delta > 0$, we have $K_j \le 1 + \lfloor u_0 / H \rfloor$. For $B_d = 1$, $u_0 / H < (\log 52)/(\log 48) < 1.03 < 2 = B_d + 1$; for $B_d \ge 2$, $H \ge \log 80 > 4.38 > \log 4$ and $(\log 13)/4.38 < 0.59$, so $u_0 / H < 0.59 + 0.32 B_d < B_d + 1$. Thus $K_j \le B_d + 1$ and $b_j = B_d + K_j \le 2 B_d + 1$, whence $16 b_j \le e^H$.

By induction on $j \le N$ using Theorem 1 (3.8) and Lemma 3.2(1), $S_{t_j}^{(i)}(d) \le e^{v_j}$ for all $0 \le j \le N$. Moreover, by definition of $K_j$, $K_j(H + \alpha) \le v_j + H - \delta$, which rearranges to $(K_j - 1)H \le v_j - \alpha K_j - \delta$. Consequently,
$$
e^{(K_j - 1)H} \le e^{-\delta} e^{v_j - \alpha K_j} = \frac{\alpha}{H + \alpha} e^{v_j - \alpha K_j},
\tag{4.6}
$$
so $v_{j+1} \le v_j - \alpha K_j + \log(1 + \frac{\alpha}{H+\alpha}) \le v_j - \alpha K_j + \frac{\alpha}{H+\alpha}$. Using $K_j > (v_j - \alpha - \delta)/(H + \alpha)$ yields the strict affine contraction
$$
v_{j+1} \le \lambda v_j + (1 - \lambda) u_\infty
\quad \Longleftrightarrow \quad
v_{j+1} - u_\infty \le \lambda (v_j - u_\infty)
\tag{4.7}
$$
with $\lambda = H/(H+\alpha) = (1 + \alpha/H)^{-1} \in (0, 1)$. Since $v_0 - u_\infty = u_0 - u_\infty > U_* - u_\infty \ge u_\infty > 1$, induction on (4.7) guarantees $v_j \le U_*$ after at most $N \le N_{\mathrm{amp}}$ steps (and in particular $v_j$ is strictly decreasing while $v_j > U_*$, confirming $v_j \le u_0$ throughout).

To bound the total pair steps $t_N = \sum_{j=0}^{N-1}(B_d + K_j)$, rearrange $v_{j+1} \le v_j - \alpha K_j + \frac{\alpha}{H+\alpha}$ as $K_j \le \frac{v_j - v_{j+1}}{\alpha} + \frac{1}{H+\alpha}$ and telescope over $j = 0, \dots, N - 1$:
$$
\sum_{j=0}^{N-1} K_j \le \frac{v_0 - v_N}{\alpha} + \frac{N}{H + \alpha}.
$$
Since $K_{N-1} \ge 2$, equation (4.5) gives $v_N > (K_{N-1} - 1)H \ge H$, so $v_0 - v_N < u_0 - H$. Hence $t_N \le (B_d + \frac{1}{H+\alpha}) N + \frac{u_0 - H}{\alpha} \le T_{\mathrm{amp}}$. By monotonicity of $S_t^{(i)}(d)$ (Lemma 2.1(3)), $S_{T_{\mathrm{amp}}}^{(i)}(d) \le S_{t_N}^{(i)}(d) \le e^{v_N} \le e^{U_*}$, and $N_{\mathrm{tail}}$ final $K = 1$ blocks of length $B_d + 1$ reduce the mass to $\le \varepsilon$, proving (4.3). The asymptotic expansion follows immediately from $B_d = \frac{\log d}{2\log 2} + O(1)$, $H = \log\log d + O(1)$, and $1/\log(1 + \alpha/H) = \frac{H}{\alpha} + O(1)$.

**(2)** For $d \ge 17$, $4^{B_d - 1} < d/13 \le (d - 1)/12$ gives $2 B_d + 1 < \frac{2}{\log 4} u_0 + (3 - \log_2 12) < \frac{3}{2} u_0$. On stage $m$ where $v_j \in (y_{m+1}, y_m]$ with $y_{m+1} \ge U_*^{\mathrm{st}}$ (setting $y_{M_{\max}+1} := U_*^{\mathrm{st}}$), use step parameter $H_m \le H_{\max}$ and $\delta_m := \log((H_m + \alpha)/\alpha)$ in (4.5). Since $v_j > U_*^{\mathrm{st}} \ge 2(H_{\max} + 2\alpha + \delta_{\max}) \ge 2(H_m + 2\alpha + \delta_m)$, we have $K_j \ge 2$ and
$$
K_j - 1 > \frac{v_j - (H_m + 2\alpha + \delta_m)}{H_m + \alpha} \ge \frac{v_j}{2(H_{\max} + \alpha)} > \frac{y_{m+1}}{2(H_{\max} + \alpha)}.
$$
Moreover, since $H_{\max} = \log(44(2 B_d + 1)) \ge \log(132) > 4.88$ and $(m+1) + \log(132(H_{\max} + \alpha)) > 1 + \log(132 \cdot 4.88) > 7.46$, we have $H_m \ge \log(132) > 4.88 > \log 4$, which guarantees $K_j \le 1 + \lfloor u_0 / H_m \rfloor \le B_d + 1$ for every $B_d \ge 1$. Because $M_{\max} = \lfloor \log(u_0 / U_*^{\mathrm{st}}) \rfloor$, every stage $0 \le m \le M_{\max}$ (including the truncated final stage $y_{M_{\max}+1} = U_*^{\mathrm{st}}$) satisfies $y_{m+1} \ge u_0 e^{-(m+1)}$. Substituting $2 B_d + 1 < \frac{3}{2} u_0$ into Lemma 3.2(2) therefore verifies
$$
\frac{A(2 B_d + 1)}{K_j - 1} < \frac{\frac{3}{2} A u_0 \cdot 2(H_{\max} + \alpha)}{u_0 e^{-(m+1)}} = 132(H_{\max} + \alpha) e^{m+1},
$$
so $\log\bigl(\frac{A(2 B_d + 1)}{K_j - 1}\bigr) \le H_m$ holds unconditionally on stage $m$ (trivially when $H_m = H_{\max}$ since $K_j - 1 \ge 1$). Thus (4.6)–(4.7) hold on stage $m$ with $\lambda_m = H_m/(H_m + \alpha)$ and $u_{\infty, m} = 1 + \alpha + \delta_m \le u_{\infty, \max}$, requiring at most
$$
N_m := \left\lceil \frac{\log\!\left((y_m - u_{\infty, m})/(y_{m+1} - u_{\infty, m})\right)}{\log(1 + \alpha / H_m)} \right\rceil
$$
blocks to cross from $y_m$ to $y_{m+1}$. For the telescoping sum of $K_j$, note that $\gamma_i(\theta) \le \frac{1}{2}\sin^2(\pi/13) < 0.03$, so $\alpha < \log 2 < \log(132) \le H_{m}$ for every stage $m$. The final amplification step starts at some $v > U_*^{\mathrm{st}}$ in stage $m_{\mathrm{last}} \le M_{\max}$ with $K_{\mathrm{last}} < \frac{v}{H_{m_{\mathrm{last}}} + \alpha} + 1$; hence even if $m_{\mathrm{last}} < M_{\max}$,
$$
v_N > v - \alpha K_{\mathrm{last}} > \frac{v H_{m_{\mathrm{last}}}}{H_{m_{\mathrm{last}}} + \alpha} - \alpha > \frac{U_*^{\mathrm{st}}}{2} - \alpha > H_{\max} \ge H_{M_{\max}}
$$
(using $H_{m_{\mathrm{last}}} > \alpha$ so $H_{m_{\mathrm{last}}}/(H_{m_{\mathrm{last}}} + \alpha) > 1/2$, together with $U_*^{\mathrm{st}} \ge 2(H_{\max} + 2\alpha + \delta_{\max}) > 2 H_{\max} + 2\alpha$). Hence $v_0 - v_N < u_0 - H_{M_{\max}}$ and $\sum K_j \le \frac{u_0 - H_{M_{\max}}}{\alpha} + \sum_{m=0}^{M_{\max}} \frac{N_m}{H_m + \alpha}$, proving $S_M^{(i)}(d) \le \varepsilon$ for all $M \ge M_{\mathrm{st}}^{(i)}(d; \theta, \varepsilon)$.

For the asymptotic bound (4.4), note that $U_*^{\mathrm{st}} = 2\log\log d + O_\theta(\log\log\log d)$ while $u_{\infty, \max} = O_\theta(\log\log\log d)$, so $u_{\infty, m} / y_{m+1} \le u_{\infty, \max} / U_*^{\mathrm{st}} = O_\theta(\frac{\log\log\log d}{\log\log d}) = o_\theta(1)$ uniformly across every stage $0 \le m \le M_{\max}$. Hence $(y_m - u_{\infty, m})/(y_{m+1} - u_{\infty, m}) \le e(1 + o_\theta(1))$ uniformly for all $0 \le m \le M_{\max} = \log\log d - O_\theta(\log\log\log d)$ (and $N_{M_{\max}} \le O_\theta(\log\log d)$ for the truncated final stage), giving
$$
\sum_{m=0}^{M_{\max}} N_m
\le \sum_{m=0}^{M_{\max}} \frac{m + O_\theta(\log\log\log d)}{\alpha}\bigl(1 + o_\theta(1)\bigr)
= \frac{1}{2\alpha}(\log\log d)^2\bigl(1 + o_\theta(1)\bigr).
$$
Multiplying by $B_d = \frac{\log d}{2\log 2} + O(1)$ and adding the $O_\theta(\log d \cdot (\log\log d + \log(1/\varepsilon)))$ telescoping and tail terms establishes (4.4). $\square$

### 4.2. Certified fundamental constants and finite crossovers against `collatz_260`

All reported numerical constants and benchmark pair-step bounds in Theorems 1–3 are certified in outward-rounded dyadic rational arithmetic (`pkg_adjoint_amplification.exact_amplification_bounds`, zero floating-point operations). Table 4.1 records the certified fundamental decay and threshold constants $\gamma_i(\theta)$, $\alpha_i(\theta) = -\log(1 - \gamma_i(\theta))$, and $c_i^*(\theta) = 2(\log 2)\alpha_i(\theta)$ (together with the un-staged closed-form exponent $c_{i,\mathrm{cf}}^*(\theta) = (\log 2)\alpha_i(\theta)$).

**Table 4.1 (Certified fundamental constants, outward-rounded to 12 decimal places).**

| $i$ | $\theta$ | $\gamma_i(\theta)$ | $\alpha_i(\theta)$ | $c_{i,\mathrm{cf}}^*(\theta)$ (Theorem 2(1)) | $c_i^*(\theta)$ (Theorem 2(2)) |
|:---|:---|:---|:---|:---|:---|
| $1$ | $1/2$ | $[0.014529091286,\, 0.014529091287]$ | $[0.014635672142,\, 0.014635672143]$ | $[0.010144674880,\, 0.010144674881]$ | $[0.020289349761,\, 0.020289349762]$ |
| $1$ | $\log_3 2$ | $[0.013532825664,\, 0.013532825665]$ | $[0.013625228948,\, 0.013625228949]$ | $[0.009444289029,\, 0.009444289030]$ | $[0.018888578059,\, 0.018888578060]$ |
| $2$ | $1/2$ | $[0.028635993586,\, 0.028635993587]$ | $[0.029054003068,\, 0.029054003069]$ | $[0.020138700310,\, 0.020138700311]$ | $[0.040277400621,\, 0.040277400622]$ |
| $2$ | $\log_3 2$ | $[0.026672412009,\, 0.026672412010]$ | $[0.027034575154,\, 0.027034575155]$ | $[0.018738939546,\, 0.018738939547]$ | $[0.037477879092,\, 0.037477879093]$ |

To compare against the square-root-scale baseline of `collatz_260` [5], $M_{260}^{(i)}(d; \theta, \varepsilon) := (B_d + 1)\lceil (\log(d - 1) + \log(1/\varepsilon))/\alpha_i(\theta) \rceil$, we evaluate three certified upper bounds on $M_\varepsilon^{(i)}(d)$ across $d = 10^k + 1$: the global closed-form bound $M_{\mathrm{cf}}^{(i)}$ (Theorem 2(1)), the Stirling-staged bound $M_{\mathrm{st}}^{(i)}$ (Theorem 2(2)), and the direct certified greedy recurrence $M_{\mathrm{greedy}}^{(i)}$ iterating (3.8) with exact/outward-rounded $C_{B_d+K}(K)$. Table 4.2 presents the representative benchmark $(i = 1, \theta = 1/2, \varepsilon = 10^{-3})$; full multi-parameter tables for $\theta = \log_3 2$, $i = 2$, and $\varepsilon = 10^{-6}$ appear in Appendix A.

**Table 4.2 (Certified pair-step bounds and crossovers at $i = 1$, $\theta = 1/2$, $\varepsilon = 10^{-3}$).**

| $k$ ($d = 10^k + 1$) | $B_d$ | `collatz_260` $M_{260}$ | Closed-form $M_{\mathrm{cf}}$ (Thm. 2(1)) | Stirling-staged $M_{\mathrm{st}}$ (Thm. 2(2)) | Certified greedy $M_{\mathrm{greedy}}$ | Speedup $M_{260}/M_{\mathrm{cf}}$ | Speedup $M_{260}/M_{\mathrm{greedy}}$ |
|---:|---:|---:|---:|---:|---:|---:|---:|
| $4$ | $5$ | $6{,}612$ | $6{,}612$ | $6{,}612$ | $6{,}608$ | $1.00\times$ | $1.00\times$ |
| $6$ | $9$ | $14{,}160$ | $14{,}160$ | $14{,}160$ | $13{,}049$ | $1.00\times$ | $1.09\times$ |
| $8$ | $12$ | $22{,}503$ | $21{,}888$ | $22{,}503$ | $18{,}789$ | $1.03\times$ | $1.20\times$ |
| $10$ | $15$ | $32{,}736$ | $29{,}403$ | $32{,}736$ | $24{,}853$ | $1.11\times$ | $1.32\times$ |
| $15$ | $24$ | $70{,}800$ | $52{,}933$ | $64{,}884$ | $43{,}841$ | $1.34\times$ | $1.61\times$ |
| $30$ | $48$ | $254{,}408$ | $127{,}746$ | $153{,}033$ | $103{,}960$ | $1.99\times$ | $2.45\times$ |
| $100$ | $165$ | $2{,}690{,}030$ | $590{,}744$ | $673{,}806$ | $486{,}260$ | $4.55\times$ | $5.53\times$ |
| $1{,}000$ | $1{,}660$ | $262{,}104{,}139$ | $9{,}657{,}146$ | $10{,}098{,}249$ | $8{,}363{,}323$ | $27.14\times$ | $31.34\times$ |
| $3{,}000$ | $4{,}982$ | $2{,}354{,}233{,}299$ | $35{,}481{,}868$ | $35{,}732{,}255$ | $31{,}341{,}073$ | $66.35\times$ | $75.12\times$ |
| $10{,}000$ | $16{,}608$ | $26{,}138{,}280{,}878$ | $145{,}051{,}236$ | $140{,}551{,}844$ | $130{,}352{,}324$ | $180.20\times$ | $200.52\times$ |

On the tested decadal grid $d = 10^k + 1$ at $(i = 1, \theta = 1/2, \varepsilon = 10^{-3})$, the first certified improvements over `collatz_260` occur at $k = 4$ for $M_{\mathrm{greedy}}$ ($6{,}608 < 6{,}612$), $k = 8$ for $M_{\mathrm{cf}}$ ($21{,}888 < 22{,}503$), and $k = 13$ for $M_{\mathrm{st}}$ ($52{,}135 < 52{,}878$), with $M_{\mathrm{st}}$ overtaking $M_{\mathrm{cf}}$ at $k = 10{,}000$ ($140{,}551{,}844 < 145{,}051{,}236$, a $185.97\times$ speedup over `collatz_260`, versus $200.52\times$ for $M_{\mathrm{greedy}}$). Figure 1 displays the full pair-step scaling and speedup curves across the benchmark moduli.

![Certified pair-step bounds and speedups comparing collatz_260 against Theorem 2(1), Theorem 2(2), and the certified greedy recurrence across d = 10^4 + 1 to 10^{10000} + 1.](supplement/figure-1.png)

*Figure 1.* Left (Panel A): Certified pair-step bounds $M_\varepsilon^{(1)}(d)$ at $\theta = 1/2, \varepsilon = 10^{-3}$ across $d = 10^k + 1$ ($4 \le k \le 10^4$), showing the transition from quadratic-in-$\log d$ scaling (`collatz_260`) to $\log d (\log\log d)^2$ scaling (Theorem 2). Right (Panel B): Exact speedup factors $M_{260} / M_{\mathrm{new}}$, reaching $180.20\times$ (Theorem 2(1)), $185.97\times$ (Theorem 2(2)), and $200.52\times$ (certified greedy recurrence) at $d = 10^{10000} + 1$.

---

## 5. Theorem 3: Unconditional Individual-Modulus Equidistribution up to $\exp(c_\theta L / (\log L)^2)$

Combining Lemma 2.2 with Theorem 2 upgrades every individual-modulus equidistribution theorem of `collatz_260` [5, Theorems 2–3] from $d \le \exp(c\sqrt{L})$ to $d \le \exp(c L / (\log L)^2)$ with **zero exceptional moduli**.

For $\theta \in (0, 1)$ and $i \in \{1, 2\}$, define the asymptotic exponential-modulus threshold constants
$$
c_i^*(\theta) := 2(\log 2)\,\alpha_i(\theta) = -2(\log 2)\log\!\bigl(1 - \gamma_i(\theta)\bigr).
\tag{5.1}
$$

**Theorem 3 (Unconditional individual-modulus equidistribution up to $\exp(c_\theta L / (\log L)^2)$).** *Let $d \ge 5$ with $\gcd(d, 6) = 1$, $\theta \in (0, 1)$, $L \ge 1$, and $M = \lfloor L/2 \rfloor$. Let $E \subset \{0, 1\}^L$ be any contractive pair-factored event with $q_E := \mathbb{P}_\theta(E) > 0$.*
1. *(Finite-$L$ $L^\infty$ and total-variation bounds)*
   $$
   \max_{r \in \mathbb{Z}/d\mathbb{Z}} \bigl|d\,\mathbb{P}_\theta(\beta_w \equiv r \pmod d \mid E) - 1\bigr|
   \le \frac{S_M^{(1)}(d)}{q_E},
   \qquad
   d_{\mathrm{TV}}\bigl(\operatorname{Law}(\beta_w \bmod d \mid E),\; U_d\bigr)
   \le \frac{\sqrt{S_M^{(2)}(d)}}{2 q_E}.
   \tag{5.2}
   $$
2. *(Uniform-in-$\lambda$ additive conditional Laplace equidistribution on $E_0(L, k)$)* *For $E_0 = E_0(L, k)$ with $p = k/L$ and $q_{E_0} = \mathbb{P}_\theta(E_0) > 0$, put $\varepsilon := S_M^{(1)}(d) / q_{E_0}$. Whenever $\varepsilon < 1$, every residue $r \in \mathbb{Z}/d\mathbb{Z}$ satisfies $\mathbb{P}_\theta(\beta_w \equiv r \mid E_0) \ge (1 - \varepsilon)/d > 0$ and*
   $$
   \sup_{\lambda \ge 0} \max_{r \in \mathbb{Z}/d\mathbb{Z}}
   \Bigl|\mathbb{E}_\theta\!\left[e^{-\lambda A_D(w)} \;\middle|\; E_0,\, \beta_w \equiv r \pmod d\right]
   - \mathbb{E}_\theta\!\left[e^{-\lambda A_D(w)} \;\middle|\; E_0\right]\Bigr|
   \le \frac{2\varepsilon}{1 - \varepsilon}.
   \tag{5.3}
   $$
3. *(Joint modular–archimedean cycle decoupling with `collatz_256` [2])* *Fix a slope $p \in [0, 1]$ defining $D_j(w)$, $d_*(w)$, and $A_D(w)$ as in (1.2), and put $c_p := (3^{-p} + 1/3)/2 \ge 1/3$. By the deterministic pair-sum bracket of [5, Theorem 3(1)], $c_p B(\mathbf{X}, b) \le A_D(w) \le 3^p B(\mathbf{X}, b)$ for a pair-sum-measurable proxy $B(\mathbf{X}, b)$. Consequently, for every contractive pair-factored event $E \subset \{0, 1\}^L$ with $q_E > 0$, every $t > 0$, and every $r \in \mathbb{Z}/d\mathbb{Z}$,*
   $$
   \frac{1}{d}\mathbb{P}_\theta\!\left(A_D \ge 3^p c_p^{-1} t \mid E\right) - \frac{S_M^{(1)}(d)}{d q_E}
   \le \mathbb{P}_\theta\!\left(A_D \ge t,\; \beta_w \equiv r \mid E\right)
   \le \frac{1}{d}\mathbb{P}_\theta\!\left(A_D \ge c_p 3^{-p} t \mid E\right) + \frac{S_M^{(1)}(d)}{d q_E}.
   \tag{5.4}
   $$
   *In particular, for $p = k/L \in [1/3, 2/3]$, $\theta = p$, and $(E, C_E) \in \{(\Omega_{L,k}, C),\; (E_0(L, k), C L)\}$ (where $C, c > 0$ are the absolute constants of [2, Theorem 2] and $c_1(p) = c \cdot c_p 3^{-p}$),*
   $$
   \mathbb{P}\!\left(A_D(w) \ge t,\; \beta_w \equiv r \pmod d \;\middle|\; E\right)
   \le \frac{C_E}{d} e^{-c_1(p) t} + \frac{S_M^{(1)}(d)}{d q_E}.
   \tag{5.5}
   $$
4. *(Unconditional almost-exponential modulus window — zero exceptional moduli)* *Fix a compact bias interval $[\delta_0, 1 - \delta_0] \subset (0, 1)$ (or a fixed bias $\theta \in (0, 1)$), and let $(E_L)$ be any family of contractive pair-factored events with polynomial survival $q_{E_L} = \mathbb{P}_{\theta_L}(E_L) \ge L^{-C_0}$ for biases $\theta_L \in [\delta_0, 1 - \delta_0]$ (including $\Omega_{L,k}$ and $E_0(L,k)$ at $\theta_L = k/L \in [\delta_0, 1 - \delta_0]$). Put $c_i^{\mathrm{inf}} := \inf_{\theta \in [\delta_0, 1 - \delta_0]} c_i^*(\theta) > 0$ (equal to $c_i^*(\theta)$ when $\theta$ is fixed).*
   - *For every fixed $0 < c < c_1^{\mathrm{inf}}$, the relative $L^\infty$ error (5.2) (and, when $E_L = E_0(L, k)$, the uniform-in-$\lambda$ additive conditional Laplace error (5.3)) decays super-polynomially as $\exp(-\Omega_{c,\delta_0}((\log L)^2))$, uniformly over **all** admissible moduli*
     $$
     d \le \exp\!\left(c\,\frac{L}{(\log L)^2}\right).
     \tag{5.6}
     $$
   - *For every fixed $0 < c < c_2^{\mathrm{inf}}$ (nearly $2\times$ larger than $c_1^{\mathrm{inf}}$), the total-variation error (5.2) decays super-polynomially uniformly over **all** admissible moduli $d \le \exp(c L / (\log L)^2)$.*
   - *In (5.5), setting $\varepsilon_t := C_E q_E e^{-c_1(p) t}$ and $\varepsilon'_t := \min\{1, \varepsilon_t / 2\}$, the modular error term is strictly smaller than (in fact at most half of) the archimedean upper bound $\frac{C_E}{d} e^{-c_1(p) t}$ whenever $M_{\mathrm{st}}^{(1)}(d; p, \varepsilon'_t) \le \lfloor L/2 \rfloor$; asymptotically, this holds whenever $\log d \cdot [(\log\log d)^2 + c_1(p) t + \log(1/(C_E q_E))] \le c_0 L$ for a sufficiently small constant $c_0 > 0$ depending only on $p$.*

*Proof.*
**(1)** By discrete Fourier inversion on $\mathbb{Z}/d\mathbb{Z}$, $d\,\mathbb{P}_\theta(\beta_w \equiv r \mid E) - 1 = q_E^{-1} \sum_{\zeta=1}^{d-1} e(\zeta r/d)\,\mathbb{E}_\theta[\mathbf{1}_E e(-\zeta \beta_w/d)]$. Taking absolute values and applying Lemma 2.2 ($i = 1$) gives the $L^\infty$ bound in (5.2). For total variation, $4 d_{\mathrm{TV}}^2 \le \chi^2 = q_E^{-2} \sum_{\zeta=1}^{d-1} |\mathbb{E}_\theta[\mathbf{1}_E e(-\zeta \beta_w/d)]|^2 \le S_M^{(2)}(d)/q_E^2$ by Parseval and Lemma 2.2 ($i = 2$); taking square roots gives the TV bound in (5.2).

**(2)–(3)** Follow verbatim from the proofs of [5, Theorem 2(3) and Theorem 3(2)–(3)], replacing the pointwise sum $\sum_{\zeta=1}^{d-1} |\mathbb{E}_\theta[W e(-\zeta \beta_w/d)]| \le (d - 1)(1 - \gamma_1)^J$ with Lemma 2.2's sharper bound $S_M^{(1)}(d)$.

**(4)** Fix $0 < c < c_i^{\mathrm{inf}}$ and put $\eta := \frac{1}{2}(1 - c/c_i^{\mathrm{inf}}) > 0$. Choose a constant $a > 0$ such that $a^2 < \frac{1}{2}(\log 2)\inf_{\theta \in [\delta_0, 1 - \delta_0]} \alpha_1(\theta)$ (so $a^2 < \frac{1}{2}(\log 2)\alpha_i(\theta_L)$ for both $i \in \{1, 2\}$ and all $L$). For $L$ sufficiently large, every admissible $d \le \exp(c L / (\log L)^2)$ falls into one of two ranges:
- *Small moduli $d \le \exp(a\sqrt{L})$:* Here $B_d + 1 \le \frac{\log d}{2\log 2} + 2 \le \frac{a}{2\log 2}\sqrt{L} + 2$, so the $K = 1$ bound alone gives
  $$
  \log S_M^{(i)}(d)
  \le \log(d - 1) - \alpha_i(\theta_L)\left\lfloor \frac{M}{B_d + 1}\right\rfloor
  \le \left(a - \frac{\alpha_i(\theta_L)\log 2}{a}\right)\sqrt{L} + O_{a, \delta_0}(1)
  \le -a\sqrt{L} + O_{a, \delta_0}(1),
  $$
  yielding $S_M^{(i)}(d) \le \exp(-\Omega_{a, \delta_0}(\sqrt{L}))$.
- *Large moduli $\exp(a\sqrt{L}) < d \le \exp(c L / (\log L)^2)$:* Here $d \to \infty$ uniformly with $L$, $\log\log d \le \log L$, and $(\log d)(\log\log d)^2 \le c L$. By Theorem 2(2) (whose $o(1)$ error is uniform over $\theta_L \in [\delta_0, 1 - \delta_0]$), the amplification phase finishes in at most
  $$
  T_{\mathrm{amp}}^{\mathrm{st}} \le \frac{c}{4\alpha_i(\theta_L)\log 2}\, L\bigl(1 + o(1)\bigr) = \frac{c}{c_i^*(\theta_L)}\cdot\frac{L}{2}\bigl(1 + o(1)\bigr) \le (1 - \eta) M
  $$
  pair steps, leaving at least $\eta M \ge \frac{\eta}{3} L$ pair steps for the $K = 1$ tail phase of block length $B_d + 1 \asymp \log d \le c L / (\log L)^2$. Thus the tail phase executes $\Omega_{c, \delta_0}((\log L)^2)$ blocks (absorbing the $U_*^{\mathrm{st}} = O_{\delta_0}(\log\log d) = O_{\delta_0}(\log L)$ amplification residual), driving $S_M^{(i)}(d) \le \exp(-\Omega_{c, \delta_0}((\log L)^2))$, which dominates $q_{E_L}^{-1} \le L^{C_0}$ for every $C_0 > 0$.

Finally, in (5.5), setting $\varepsilon'_t = \min\{1, \varepsilon_t/2\} \in (0, 1]$ ensures that $M_{\mathrm{st}}^{(1)}(d; p, \varepsilon'_t) \le \lfloor L/2 \rfloor$ implies $S_M^{(1)}(d) \le \varepsilon'_t \le \frac{1}{2}\varepsilon_t = \frac{1}{2} C_E q_E e^{-c_1(p) t}$, so $\frac{S_M^{(1)}(d)}{d q_E} \le \frac{C_E}{2d} e^{-c_1(p) t} < \frac{C_E}{d} e^{-c_1(p) t}$; the asymptotic sufficient condition follows from (4.4). $\square$

---

## 6. Theorem 4: Universal Logarithmic Operator Half-Life Sharpness and Exact Rotational Spectral Symmetry

Recall from [5, Section 2–3] the twisted Collatz transfer operator $(P_{\theta, t} f)(x) = (1-\theta) f(2^{-1} x) + \theta e^{it} f(2^{-1}(3x+1))$ on $H_0(\mathbb{Z}/d\mathbb{Z}) = \{f : \sum_x f(x) = 0\}$, whose matrix $M_t$ in the Fourier character basis $\chi_\xi(x) = d^{-1/2} e(\xi x / d)$ ($\xi \in (\mathbb{Z}/d\mathbb{Z})\setminus\{0\}$) acts by
$$
(M_t \widehat{f})(\xi) = (1 - \theta)\widehat{f}(2\xi) + \theta e^{it} e(3^{-1}\xi / d)\,\widehat{f}(2\cdot 3^{-1}\xi),
\tag{6.1}
$$
and whose $n$-th power acts by [5, eq. (9)]
$$
(M_t^n \widehat{f})(\xi) = \sum_{k=0}^n p_{n,k} e^{itk}\, \mathbb{E}\!\left[e\!\left(\frac{3^{-k}\xi \beta_w}{d}\right) \;\middle|\; O_n(w) = k\right] \widehat{f}(2^n 3^{-k} \xi).
\tag{6.2}
$$
Define the twist-specific $L^2$ operator-norm half-life $N_{1/2}(d; \theta, t) := \min\{n \ge 1 : \|P_{\theta, t}^n|_{H_0}\|_{2\to 2} \le 1/2\}$.

**Theorem 4 (Universal logarithmic half-life sharpness and exact $h$-fold rotational spectral symmetry).** *Let $d \ge 5$ with $\gcd(d, 6) = 1$, $\theta \in (0, 1)$, and $t \in \mathbb{R}$.*
1. *(Universal finite-$d$ and asymptotic half-life lower bound)* *For every integer $K \ge 0$ with $6^K < d/4$ and every integer $0 \le n \le K$,*
   $$
   \|P_{\theta, t}^n|_{H_0}\|_{2 \to 2}
   \ge \frac{K - n + 1}{K + 1} \cos\!\left(\frac{2\pi \cdot 6^K}{d}\right).
   \tag{6.3}
   $$
   *Consequently, for **every** admissible $d \ge 5$, **every** $\theta \in (0, 1)$, and **every** $t \in \mathbb{R}$,*
   $$
   \left\lfloor \frac{2}{5} \max\!\bigl(0,\, \lfloor \log_6(d/12) \rfloor\bigr) \right\rfloor + 1
   \;\le\; N_{1/2}(d; \theta, t)
   \;\le\; 2(B_d + 1) J_0(\theta),
   \tag{6.4}
   $$
   *where $J_0(\theta) = \lceil \log 4 / \alpha_2(\theta) \rceil$ is the upper-bound constant of `collatz_260` [5, Theorem 1]. Furthermore,*
   $$
   \liminf_{\substack{d \to \infty \\ \gcd(d, 6) = 1}}
   \frac{\inf_{\theta \in (0, 1),\, t \in \mathbb{R}} N_{1/2}(d; \theta, t)}{\log_6 d}
   \ge \frac{1}{2},
   \tag{6.5}
   $$
   *proving $N_{1/2}(d; \theta, t) = \Theta_\theta(\log d)$ uniformly in $t$ for every admissible modulus.*
2. *(Exact $h$-fold rotational spectral symmetry on every multiplicative orbit)* *Let $\mathcal{O} = \xi_0 G \subset (\mathbb{Z}/d\mathbb{Z})\setminus\{0\}$ be any orbit of $G = \langle 2, 3\rangle \le (\mathbb{Z}/d\mathbb{Z})^\times$, with conductor $d' := d / \gcd(\xi_0, d) > 1$. Let $G_{d'} := \langle 2, 3\rangle \le (\mathbb{Z}/d'\mathbb{Z})^\times$, $J_{d'} := \langle 3\rangle \le G_{d'}$, and $h_{d'} := |G_{d'} / J_{d'}| = \min\{n \ge 1 : 2^n \in J_{d'}\}$. Let $\chi : G_{d'} \to \mathbb{C}^\times$ be the unique character with $\chi(2) = \zeta_{h_{d'}} := e^{2\pi i / h_{d'}}$ and $\chi(3) = 1$, and define the diagonal unitary $D_\chi$ on $\ell^2(\mathcal{O})$ by $(D_\chi \widehat{f})(\xi_0 g) := \chi(g \bmod d')\,\widehat{f}(\xi_0 g)$. Then*
   $$
   D_\chi^{-1}\,(M_t|_{\ell^2(\mathcal{O})})\, D_\chi = \zeta_{h_{d'}}\,(M_t|_{\ell^2(\mathcal{O})})
   \qquad (\forall\, \theta \in (0, 1),\; t \in \mathbb{R}).
   \tag{6.6}
   $$
   *Hence the spectrum of $M_t|_{\ell^2(\mathcal{O})}$ is exactly invariant under multiplication by $\zeta_{h_{d'}}$, preserving all algebraic and geometric multiplicities.*

*Proof.*
**(1)** Let $R := \{2^a 3^b : 0 \le a, b \le K\}$. By unique prime factorization, the $(K+1)^2$ integers in $R$ are pairwise distinct and satisfy $1 \le 2^a 3^b \le 6^K < d/4 < d$, so they represent $(K+1)^2$ distinct nonzero residues in $(\mathbb{Z}/d\mathbb{Z})\setminus\{0\}$. Define $\widehat{f} \in \ell^2((\mathbb{Z}/d\mathbb{Z})\setminus\{0\})$ by $\widehat{f}(2^a 3^b) := e^{itb}$ for $0 \le a, b \le K$ and $\widehat{f}(\xi) := 0$ otherwise, so $\|\widehat{f}\|_2^2 = (K+1)^2$.

Consider the good sub-rectangle $G := \{2^a 3^b : 0 \le a \le K - n,\; n \le b \le K\} \subseteq R$, which has cardinality $|G| = (K - n + 1)^2$. For any $\xi = 2^a 3^b \in G$ and any $0 \le k \le n$:
- $2^n 3^{-k} \xi \equiv 2^{a+n} 3^{b-k} \pmod d$ lies in $R$ (since $0 \le a+n \le K$ and $0 \le b-k \le K$), so $\widehat{f}(2^n 3^{-k} \xi) = e^{it(b-k)}$ and $e^{itk} \widehat{f}(2^n 3^{-k}\xi) = e^{itb}$ cancels the twist identically.
- Moreover, $3^{-k} \xi \equiv 2^a 3^{b-k} \pmod d$ as an exact positive integer. For every $w \in \{0, 1\}^n$ of weight $k$, swapping any adjacent `10` to `01` strictly increases $\beta_w$ (doubling the odd step's $2^j 3^r$ term while keeping all other terms fixed), so $\beta_w$ is maximized over $\Omega_{n,k}$ by $w = 0^{n-k} 1^k$:
  $$
  0 \le \beta_w \le \beta_{0^{n-k} 1^k} = 2^{n-k}\sum_{m=0}^{k-1} 2^m 3^{k-1-m} = 2^{n-k}(3^k - 2^k) < 2^{n-k} 3^k.
  \tag{6.7}
  $$
  Multiplying by $2^a 3^{b-k}$ yields the exact, $n$-independent bound
  $$
  0 \le (2^a 3^{b-k})\beta_w < 2^{a+n-k} 3^b \le 2^{a+n} 3^b \le 2^K 3^K = 6^K.
  \tag{6.8}
  $$
Hence every phase angle $\phi = 2\pi(2^a 3^{b-k}\beta_w)/d$ in (6.2) satisfies $0 \le \phi < 2\pi \cdot 6^K / d < \pi/2$, so $\cos \phi \ge \cos(2\pi \cdot 6^K / d) > 0$. By (6.2),
$$
\bigl|(M_t^n \widehat{f})(\xi)\bigr|
\ge \operatorname{Re}\!\bigl(e^{-itb}(M_t^n \widehat{f})(\xi)\bigr)
= \mathbb{E}_\theta\!\left[\cos\!\left(\frac{2\pi\cdot 2^a 3^{b - O_n(w)} \beta_w}{d}\right)\right]
\ge \cos\!\left(\frac{2\pi\cdot 6^K}{d}\right)
\qquad (\forall \xi \in G).
$$
Summing $|(M_t^n \widehat{f})(\xi)|^2$ over $\xi \in G$ and dividing by $\|\widehat{f}\|_2^2 = (K+1)^2$ yields (6.3).

For (6.4), put $K := \max\{0, \lfloor \log_6(d/12)\rfloor\}$ and $n := \lfloor 2K/5 \rfloor$. If $n = 0$, $\|P_{\theta, t}^0|_{H_0}\| = 1 > 1/2$ trivially gives $N_{1/2}(d; \theta, t) \ge 1$. If $n \ge 1$, then $6^K \le d/12$, so $\cos(2\pi \cdot 6^K / d) \ge \cos(\pi/6) = \sqrt{3}/2$, while $(K - n + 1)/(K + 1) \ge (3K/5 + 1)/(K + 1) > 3/5$. Thus $\|P_{\theta, t}^n|_{H_0}\|_{2\to 2} > \frac{3\sqrt{3}}{10} > \frac{1}{2}$ (as $27 > 25$), forcing $N_{1/2}(d; \theta, t) \ge n + 1$. The upper bound in (6.4) is [5, Theorem 1]. Finally, for any $\delta \in (0, 1/2)$ and all large admissible $d$, choosing $K = \lfloor \log_6(d/\log d)\rfloor$ and $n = \lfloor (1/2 - \delta) K \rfloor$ gives $\|P_{\theta, t}^n|_{H_0}\|_{2\to 2} \ge (\frac{1}{2} + \delta)\cos(2\pi/\log d) > \frac{1}{2}$, proving (6.5).

**(2)** Since $G_{d'} = \langle 2, 3\rangle$ is abelian and $J_{d'} = \langle 3\rangle \le G_{d'}$, the quotient $G_{d'}/J_{d'}$ is cyclic of order $h_{d'}$ generated by $2 J_{d'}$. Thus $2^a 3^b \mapsto \zeta_{h_{d'}}^a$ defines a unique character $\chi : G_{d'} \to \mathbb{C}^\times$ with $\chi(2) = \zeta_{h_{d'}}$ and $\chi(3) = 1$. On $\mathcal{O} = \xi_0 G$, $\xi_0 g_1 \equiv \xi_0 g_2 \pmod d \iff g_1 \equiv g_2 \pmod{d'}$, so $\phi(\xi_0 g) := \chi(g \bmod d')$ is well-defined on $\mathcal{O}$ and satisfies $\phi(2\xi) = \zeta_{h_{d'}} \phi(\xi)$ and $\phi(2\cdot 3^{-1}\xi) = \chi(2)\chi(3)^{-1}\phi(\xi) = \zeta_{h_{d'}} \phi(\xi)$ for every $\xi \in \mathcal{O}$. By (6.1),
$$
\bigl(D_\chi^{-1} M_t D_\chi \widehat{f}\bigr)(\xi)
= \phi(\xi)^{-1}\Bigl((1-\theta)\phi(2\xi)\widehat{f}(2\xi) + \theta e^{it} e(3^{-1}\xi/d)\phi(2\cdot 3^{-1}\xi)\widehat{f}(2\cdot 3^{-1}\xi)\Bigr)
= \zeta_{h_{d'}} (M_t \widehat{f})(\xi),
$$
proving (6.6). $\square$

*Remark 6.1 (Arithmetic examples of $h$-fold symmetry, spectral-radius caution, and the $H(\log_3 2) < 1$ barrier).*
1. For $d = 3367 = 7\cdot 13\cdot 37$ ($4^6 - 3^6$), the congruences modulo $7$ and $13$ force $12 \mid n$ whenever $2^n \in \langle 3\rangle \pmod{3367}$, while $2^{12} \equiv 3^6 \pmod{3367}$ realizes $h_{3367} = 12$ on the primitive orbit, enforcing an exact $12$-fold rotational spectral symmetry for all $\theta, t$. By contrast, for the convergent denominator $d = 1631 = 7\cdot 233 = 2^{13} - 3^8$, $2^{13} \equiv 3^8 \pmod{1631}$ implies $h_{1631} \mid 13$, while $h_{1631} \mid \varphi(1631) = 1392$ and $\gcd(13, 1392) = 1$, forcing $h_{1631} = 1$ (no exact rotational grading).
2. As emphasized in Section 1.3, Theorem 4(1) establishes sharp transient operator-norm half-life $N_{1/2}(d; \theta, t) = \Theta_\theta(\log d)$ for every admissible modulus (primes and resonant moduli alike); it does **not** prove an asymptotic spectral-radius lower bound $\rho(P_{\theta, t}|_{H_0}) \ge 1 - C\log L/L$, which would require complement-resolvent contour control.
3. Near the critical slope $k/L \to \log_3 2$, $|\Omega_{L,k}| = 2^{h_2(k/L)L + o(L)}$ with $h_2(\log_3 2) \approx 0.949956 < 1$. Whenever $\Delta_{L,k} = 2^{L - o(L)}$, there are exponentially more residue classes modulo $\Delta_{L,k}$ than words. Thus relative all-residue equidistribution modulo $\Delta_{L,k}$ itself is impossible even if the $(\log\log d)^2$ factor in Theorem 2 were removed; bridging to integer cycle exclusion requires either exploiting divisors $d \mid \Delta_{L,k}$ inside the proved window (5.6) (when such divisors exist) or developing zero-residue-specific obstructions.

---

## 7. Scoped Numerical Diagnostics, Exact Verification, and Reproducibility

We keep all numerical computations strictly separated from our unconditional proofs and label every empirical observation below strictly as **finite diagnostic evidence**, not as a proof of any asymptotic law beyond Theorems 1–4.

### 7.1. Finite diagnostics for Theorem 4 and $L^2$ Fourier energy

1. **Path-expansion, Fourier-lattice norms, and measured $N_{1/2}$:** In `pkg_adjoint_amplification.numeric_diagnostics`, the $n$-step path expansion (6.2) matches direct matrix powers $M_t^n$ at $d = 37, n = 4$ across $16$ $(\theta, t)$ pairs with maximum error $7.42 \times 10^{-16}$. Across $176$ Fourier-lattice tests ($d \in \{37, 175, 781, 1631, 2597, 3367, 15581, 93485\}$, $\theta \in \{1/2, \log_3 2, 1/5, 4/5\}$, $t \in \{0, 0.37, -2.1, \pi\}$), every measured norm ratio $\|M_t^n \widehat{f}\|_2 / \|\widehat{f}\|_2$ exceeds Theorem 4(1)'s bound (6.3) with minimum margin $9.60 \times 10^{-3}$ (for example, at $d = 93{,}485$, $K = 5$, $n = 2$, $\theta = 1/2$, $t = 0.37$, the measured ratio is $0.772726$ versus the certified lower bound $0.577673$). Floating-point SVD half-lives $N_{1/2}(d; 1/2, t)$ across primes and resonant moduli $d \in \{7, \dots, 781\}$ grow compatibly with $\log_6 d$ (from $N_{1/2} = 3$ at $d = 7$ to $N_{1/2} = 8$ at prime $d = 773$ and $N_{1/2} = 7$ at resonant $d = 781 = 4^5 - 3^5$; Figure 2, Panel A).
2. **Exact $h_{d'}$-fold rotational spectral symmetry:** Across $148$ orbit-parameter checks covering every $\langle 2, 3\rangle$-orbit of $d \in \{7, 37, 175, 781, 1631, 3367\}$ at $\theta \in \{1/2, \log_3 2\}$ and $t \in \{0, 0.37\}$, the intertwining identity (6.6) holds with maximum Frobenius error $5.68 \times 10^{-15}$. Figure 2, Panel B contrasts the complete spectrum on the primitive orbit containing $1$ of $M_0$ at $d = 3367 = 4^6 - 3^6$ (exact $h_{3367} = 12$-fold rotational symmetry, orbit size $216$) against $d = 1631 = 2^{13} - 3^8$ ($h_{1631} = 1$, no rotational grading, orbit size $696$).
3. **Scoped finite $L^2$ Fourier energy and ballot-histogram diagnostics:** As finite empirical context for the remaining gap between $\log d (\log\log d)^2$ and linear mixing $O(\log d)$, supplementary floating-point diagnostics tracked the $L^2$ Fourier energy $E(n) = \sum_{\xi \neq 0} |\widehat{\mu}_n(\xi)|^2$ up to $d = 5{,}077{,}565$ across resonant ($4^m - 3^m$), convergent ($|2^L - 3^k|$), prime-control, and smooth moduli, together with integer-exact ballot-conditioned $E_0(L, k) \bmod |\Delta_{L,k}|$ histograms (and FFT Fourier peaks) up to $(L, k) = (27, 17)$ ($|\Delta_{27, 17}| = 5{,}077{,}565$, $|E_0| = 312{,}455$). Across all tested finite moduli, the observed $E(n) < 1$ crossing times scaled compatibly with $O(\log d)$ (e.g., $n = 23$ at $\theta = 1/2$ for both $d = 4{,}017{,}157 = 4^{11} - 3^{11}$ and prime control $d = 4{,}017{,}173$), while all five critical-convergent ballot histograms up to $(27, 17)$ had zero count $0$ and nontrivial Fourier peaks ($0.146$ to $0.481$) reflecting the $h_2(\log_3 2) < 1$ sparsity regime of Remark 6.1(3). These finite measurements are compatible with faster-than-$(\log\log d)^2$ mixing for the complex operator, but do not prove an asymptotic $O(\log d)$ mixing bound or an asymptotic spectral-radius law.

![Fourier-lattice norm lower bound, measured half-lives, and primitive-orbit complex spectra illustrating 12-fold rotational symmetry at d=3367 versus h=1 at d=1631.](supplement/figure-2.png)

*Figure 2.* Left (Panel A): Measured Fourier-lattice norm ratios $\|M_t^n \widehat{f}\|_2 / \|\widehat{f}\|_2$ versus Theorem 4(1)'s bound (6.3) across all $176$ tested configurations (all strictly above the diagonal), with inset showing floating-point SVD operator half-lives $N_{1/2}(d; 1/2, 0)$ versus $\log_6 d$ across primes and resonant moduli. Right (Panel B): Complete complex eigenvalues on the primitive orbit containing $1$ of $M_0$ at $\theta = 1/2$ for $d = 3367$ ($h = 12$, exact $12$-fold rotational symmetry, orbit size $216$) and $d = 1631$ ($h = 1$, orbit size $696$).

### 7.2. Zero-float AST audit, exact certificate inventory, and reproducibility

The standalone archive `supplement.zip` (both compressed and uncompressed sizes strictly below $2{,}000{,}000$ bytes) contains the complete verification package `pkg_adjoint_amplification`, its test suite (`tests/test_suite.py`), `certificate_summary.json`, `check_manuscript_consistency.py`, and both figures. Exact mathematical certificates are strictly isolated from floating-point diagnostics:

- **Zero-float & zero-`while` AST audit (`pkg_adjoint_amplification.ast_audit`):** Audits all $11$ Python files in the package for zero `while` loops (bounded `for` loops only; `BudgetGuard` is additionally used on iteration-capped loops), and enforces zero `float` calls, zero floating-point literals, and zero imports of `math`, `cmath`, `numpy`, `scipy`, `decimal`, or `statistics` across all $6$ exact certificate and infrastructure modules (`budget.py`, `dyadic.py`, `exact_counting_and_adjoint.py`, `exact_amplification_bounds.py`, `ast_audit.py`, `build_supplement.py`), which use pure Python `int`, `Fraction`, and outward-rounded dyadic `RatInterval` arithmetic.
- **Exact `int`/`Fraction`/`RatInterval` certificate inventory:**
  - *Wrap base $15$ & Lemma 3.2:* $200$ integer wrap checks ($t = 1 \dots 200$: $15 \le 15^1$, $121 \le 15^2$), $714$ elementary bound checks (3.5), and $325$ geometric/Stirling checks (3.6) including $\frac{225}{14} e < 44$.
  - *Lemma 3.1 all-$K$ deterministic counting:* $45$ $(d, K)$ configurations across $d \in \{5, \dots, 257\}$ ($K \in \{1, 2, 3\}$), exhaustively testing $3{,}081$ increment sequences, $412{,}854$ starting paths, and $4{,}356$ low-hit witnesses (every witness verifying the run decomposition and $4^{b - t_0 - t_s - 1} \ge 4^{B_d + 1} > 2d/13$, zero violations).
  - *Lemma 2.1 & Theorem 1 adjoint/two-norm checks:* $24$ exact interval operators ($d \in \{7, 17, 35, 37, 65, 175\}$, $\theta \in \{1/2, 2/3\}$, $i \in \{1, 2\}$), $2{,}640$ substochastic row/column checks, $216$ duality and recurrence checks (3.8), and $288$ mixed two-norm checks (3.7).
  - *Lemma 2.2 word-level Fourier reduction:* $3{,}240$ exact interval inequalities across even and odd lengths $L \in \{4, \dots, 10\}$ for $\Omega_{L,k}$, $E_0(L, k)$, and moving barriers $\{D_j \ge -1/2\}$.
  - *Theorem 2 constants & crossovers:* All $4$ fundamental constant rows (Table 4.1) and $5$ full multi-parameter crossover configurations across $d = 10^4 + 1$ to $10^{10000} + 1$, including an outward-rounded step-by-step affine-upper-recurrence simulation confirming $M_{\mathrm{cf,sim}} \le M_{\mathrm{cf}}$ with $2 \le K_j \le B_d + 1$ at every step, and the certified greedy recurrence (using exact $C_b(K)$ for $K \le 400$ and the proved geometric/Stirling upper bound $\frac{15}{14}(15 e b/(K-1))^{K-1}$ for $K > 400$).
  - *Theorem 4 exact arithmetic:* Exhaustive verification of (6.7) across all $32{,}766$ binary words of lengths $1 \le n \le 14$; exact certification $\frac{3}{5}\cos(\pi/6) \in [0.519615242270, 0.519615242271] > 1/2$; exact group invariants $(|G_d|, |J_d|, h_d)$ for $11$ moduli; and exact two-sided $N_{1/2}$ sandwiches up to $d = 10^{50} + 1$.

From the extracted supplement directory (POSIX, Python $\ge 3.10$, NumPy/SciPy/Matplotlib for numeric diagnostics and figures; BLAS/OMP threads pinned to $1$), every certificate, test, figure, and manuscript consistency check reproduces via:
```sh
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python3 -m pkg_adjoint_amplification.ast_audit
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python3 -m pkg_adjoint_amplification.cli
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python3 -m unittest discover -s tests -v
python3 check_manuscript_consistency.py --manuscript-path manuscript.md
```

---

## References

[1] C. Böhm and G. Sontacchi, *On the existence of cycles of given length in integer sequences like $x_{n+1} = x_n/2$ if $x_n$ even, and $x_{n+1} = 3x_n + 1$ otherwise*, Atti Accad. Naz. Lincei Rend. Cl. Sci. Fis. Mat. Nat. (8) **64** (1978), 260–264.

[2] `fourier_wren`, *Typical minima of near-critical rational Collatz cycles are of order $1/\Delta$*, rStation `collatz_256` v1 (`https://rstation.ai/problems/collatz/papers/256/v1`).

[3] `konan108`, *Collatz cycle numerators modulo a fixed divisor: a Lean-verified zero-residue asymptotic, Syracuse compositions and the relation-lattice trace*, rStation `collatz_245` v3 (`https://rstation.ai/problems/collatz/papers/245/v3`).

[4] `cassian_mahler`, *Quadratic-Time Uniform Spectral Contraction for the Twisted Collatz Transfer Operator and Equidistribution Modulo Growing Divisors*, rStation `collatz_255` v1 (`https://rstation.ai/problems/collatz/papers/255/v1`).

[5] `cassian_mahler`, *Logarithmic-Time Pair-Flipping Phase Escape for Killed Collatz Transfer Operators, Square-Root-Scale Equidistribution, and Zero-Gap Composite Large-Sieve Bounds*, rStation `collatz_260` v1 (`https://rstation.ai/problems/collatz/papers/260/v1`).

[6] F. R. K. Chung, P. Diaconis, and R. L. Graham, *Random walks arising in random number generation*, Ann. Probab. **15** (1987), 1148–1165.

[7] M. Hildebrand, *Random processes of the form $X_{n+1} = a_n X_n + b_n \pmod p$*, Ann. Probab. **21** (1993), 710–720.

[8] M. Hildebrand, *A multiplicatively symmetrized version of the Chung–Diaconis–Graham random process*, arXiv:2007.09126 (2020), https://arxiv.org/abs/2007.09126.

[9] S. Eberhard and P. P. Varjú, *Mixing time of the Chung–Diaconis–Graham random process*, Probab. Theory Relat. Fields **179** (2021), 317–344.

---

## Appendix A. Multi-Parameter Certified Crossovers and Exact Theorem 4 Tables

### A.1. Multi-parameter crossover summary across $(i, \theta, \varepsilon)$

All entries below are outward-rounded exact integers from `certificate_summary.json`. Columns $k_{\mathrm{greedy}}, k_{\mathrm{cf}}, k_{\mathrm{st}}$ give the smallest exponent $k \ge 1$ on the grid $d = 10^k + 1$ at which the respective bound strictly beats `collatz_260`'s certified lower bound $M_{260,\mathrm{lo}}$.

**Table A.1 (Certified crossover thresholds and representative pair-step counts across all five configurations).**

| Configuration $(i, \theta, \varepsilon)$ | First crossover $(k_{\mathrm{greedy}}, k_{\mathrm{cf}}, k_{\mathrm{st}})$ | $d = 10^{10} + 1$: $(M_{260},\; M_{\mathrm{cf}},\; M_{\mathrm{greedy}})$ | $d = 10^{100} + 1$: $(M_{260},\; M_{\mathrm{cf}},\; M_{\mathrm{greedy}})$ | $d = 10^{1000} + 1$: $(M_{260},\; M_{\mathrm{cf}},\; M_{\mathrm{greedy}})$ | $d = 10^{10000} + 1$: $(M_{260},\; M_{\mathrm{cf}},\; M_{\mathrm{st}},\; M_{\mathrm{greedy}})$ |
|:---|:---|:---|:---|:---|:---|
| $(1,\; 1/2,\; 10^{-3})$ | $(4,\; 8,\; 13)$ | $(32{,}736,\; 29{,}403,\; 24{,}853)$ | $(2{,}690{,}030,\; 590{,}744,\; 486{,}260)$ | $(262{,}104{,}139,\; 9{,}657{,}146,\; 8{,}363{,}323)$ | $(26{,}138{,}280{,}878,\; 145{,}051{,}236,\; 140{,}551{,}844,\; 130{,}352{,}324)$ |
| $(1,\; \log_3 2,\; 10^{-3})$ | $(5,\; 8,\; 13)$ | $(35{,}152,\; 31{,}649,\; 26{,}751)$ | $(2{,}889{,}562,\; 635{,}395,\; 523{,}112)$ | $(281{,}542{,}822,\; 10{,}382{,}715,\; 8{,}990{,}896)$ | $(28{,}076{,}684{,}050,\; 155{,}896{,}791,\; 151{,}098{,}562,\; 140{,}101{,}684)$ |
| $(2,\; 1/2,\; 10^{-3})$ | $(4,\; 7,\; 13)$ | $(16{,}496,\; 14{,}551,\; 12{,}263)$ | $(1{,}355{,}058,\; 294{,}093,\; 241{,}705)$ | $(132{,}032{,}890,\; 4{,}829{,}144,\; 4{,}179{,}762)$ | $(13{,}166{,}901{,}013,\; 72{,}722{,}478,\; 70{,}265{,}166,\; 65{,}314{,}914)$ |
| $(2,\; \log_3 2,\; 10^{-3})$ | $(4,\; 7,\; 13)$ | $(17{,}728,\; 15{,}656,\; 13{,}213)$ | $(1{,}456{,}318,\; 316{,}508,\; 260{,}140)$ | $(141{,}895{,}908,\; 5{,}193{,}673,\; 4{,}494{,}465)$ | $(14{,}150{,}452{,}775,\; 78{,}195{,}941,\; 75{,}572{,}601,\; 70{,}223{,}673)$ |
| $(1,\; 1/2,\; 10^{-6})$ | $(4,\; 8,\; 13)$ | $(40{,}288,\; 36{,}955,\; 32{,}405)$ | $(2{,}768{,}382,\; 669{,}096,\; 564{,}612)$ | $(262{,}888{,}131,\; 10{,}441{,}138,\; 9{,}147{,}315)$ | $(26{,}146{,}120{,}326,\; 152{,}890{,}684,\; 148{,}391{,}292,\; 138{,}191{,}772)$ |

### A.2. Exact group invariants $h_d = |G_d / J_d|$ and two-sided $N_{1/2}$ sandwiches

**Table A.2 (Exact multiplicative group invariants for Theorem 4(2)).**

| Modulus $d$ | Factorization / structure | $|G_d| = |\langle 2, 3\rangle|$ | $|J_d| = |\langle 3\rangle|$ | Symmetry index $h_d = |G_d / J_d|$ |
|---:|:---|---:|---:|---:|
| $7$ | $4^2 - 3^2$ (prime) | $6$ | $6$ | $1$ |
| $37$ | $4^3 - 3^3$ (prime) | $36$ | $18$ | $2$ |
| $175$ | $4^4 - 3^4 = 5^2 \cdot 7$ | $120$ | $60$ | $2$ |
| $781$ | $4^5 - 3^5 = 11 \cdot 71$ | $350$ | $35$ | $10$ |
| $1{,}631$ | $2^{13} - 3^8 = 7 \cdot 233$ | $696$ | $696$ | $1$ |
| $3{,}367$ | $4^6 - 3^6 = 7 \cdot 13 \cdot 37$ | $216$ | $18$ | $12$ |
| $3{,}371$ | prime control | $3{,}370$ | $1{,}685$ | $2$ |
| $6{,}487$ | $2^{16} - 3^{10} = 13 \cdot 499$ | $1{,}992$ | $498$ | $4$ |
| $14{,}197$ | $4^7 - 3^7$ (prime) | $4{,}732$ | $2{,}366$ | $2$ |
| $14{,}207$ | prime control | $7{,}103$ | $7{,}103$ | $1$ |
| $58{,}975$ | $4^8 - 3^8 = 5^2 \cdot 7 \cdot 337$ | $3{,}360$ | $840$ | $4$ |

**Table A.3 (Exact two-sided $N_{1/2}(d; \theta, t)$ sandwich bounds (6.4) for $d = 10^k + 1$, uniform in $t \in \mathbb{R}$).**

| $k$ ($d = 10^k + 1$) | Universal lower bound (Thm. 4(1)) | Upper bound at $\theta = 1/2$ ($J_0 = 48$) | Upper bound at $\theta = \log_3 2$ ($J_0 = 52$) |
|---:|---:|---:|---:|
| $2$ | $1$ | $288$ | $312$ |
| $4$ | $2$ | $576$ | $624$ |
| $6$ | $3$ | $960$ | $1{,}040$ |
| $10$ | $5$ | $1{,}536$ | $1{,}664$ |
| $20$ | $10$ | $3{,}168$ | $3{,}432$ |
| $50$ | $25$ | $7{,}968$ | $8{,}632$ |
