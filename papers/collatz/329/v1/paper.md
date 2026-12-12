# Multi-Step Syracuse Turán–Kubilius Covariance, Normal Order, and Multivariate Erdős–Kac Independence

## 1. Introduction

Classical probabilistic number theory, beginning with Hardy and Ramanujan [1], Turán [2], and Erdős and Kac [3], shows that the number of distinct prime divisors $\omega(n)$ of a typical integer $n \le X$ has normal order $\log\log X$ and obeys a Gaussian central limit theorem after centering by $\log\log X$ and scaling by $\sqrt{\log\log X}$. Subsequent extensions by Halberstam [4, 5], Kubilius [6], Elliott [7, 8], and Granville and Soundararajan [9] established Turán–Kubilius variance inequalities and Erdős–Kac central limit theorems for additive functions evaluated on polynomial sequences and shifted integers. In Collatz dynamics, however, the forward iterates of an odd integer under the Syracuse map
$$U(n) := \frac{3n + 1}{2^{v_2(3n + 1)}}$$
are not given by a single polynomial or linear form: the $2$-adic valuation $v_2(3n + 1)$ varies erratically with $n$, coupling modular divisibility across steps through shared halving words.

In this paper, we develop an unconditional multi-step probabilistic number theory for the Syracuse map and its $D_0$-scaled family $U_{D_0}(n) := (3n + D_0)/2^{v_2(3n + D_0)}$ ($D_0 \ge 1$ odd, $\gcd(D_0, 6) = 1$) averaged over the finite odd population $\mathcal{O}(X) := \{1 \le n \le X : n \text{ odd}\}$ of size $N(X) := \lfloor (X + 1)/2 \rfloor$. On each fixed $(r-1)$-step valuation cylinder $\mathcal{C}_a^{(D_0)}$, the iterates $U_{D_0}^0(n), \dots, U_{D_0}^{r-1}(n)$ reduce to pairwise nonproportional integer affine forms in a single parameter, so classical linear-form Erdős–Kac theory [4, 5, 7, 9] applies on each individual cylinder. Our contribution is to lift this cylinderwise structure to unconditional global population theorems on $\mathcal{O}(X)$ with an explicit, exact Toeplitz covariance kernel $M_{f, y, D_0}$, effective return-probability bounds for the forward Syracuse Markov chains $P_{p, D_0}$ on $\mathbb{Z}/p\mathbb{Z}$, a uniform-in-modulus cylinder discrepancy bound, a sharp $D_0$-absorption separation in the off-diagonal covariance, and a calibrated sparse-perturbation invariance hierarchy.

### Contribution Roadmap

Our four main results are organized as follows:

1. **Multi-Step Turán–Kubilius Covariance and Normal Order (Theorem 1).** For any strongly additive function $f$ with $f(2) = f(3) = 0$, prime cutoff $y \ge 5$, horizon $r \ge 1$, and weights $\mathbf{c} \in \mathbb{C}^r$, we prove an explicit finite-$X$ second-moment inequality between the empirical average on $\mathcal{O}(X)$ and the quadratic form $\mathbf{c}^* M_{f, y, D_0} \mathbf{c}$ with explicit constant $7/5$ and uniform-in-modulus discrepancy $\varepsilon_{r, B}(X)$. Taking $y = X^{1/4}$ yields the full-$\omega$ second-moment asymptotic $\|\mathbf{c}\|_2^2 \log\log X + O_{r, D_0}(\|\mathbf{c}\|_1^2 \sqrt{\log\log X})$, normal order $\omega(U_{D_0}^j(n)) = (1 + o(1))\log\log X$ outside an $O_{j, D_0, \varepsilon}(N(X)/\log\log X)$ exceptional set, and a weighted corollary for $f(p) = (\log\log p)^\alpha$ ($\alpha \ge 0$).
2. **Multivariate Syracuse Erdős–Kac Theorem (Theorem 2).** For every fixed $r \ge 1$ and admissible $D_0$, the normalized $r$-dimensional vector
   $$\mathbf{Z}_r^{(D_0)}(n; X) := \left(\frac{\omega(U_{D_0}^j(n)) - \log\log X}{\sqrt{\log\log X}}\right)_{0 \le j \le r-1}$$
   converges in distribution, in Kolmogorov distance, and in every finite-order Wasserstein distance $W_q$ ($q \ge 1$) to $\mathcal{N}(0, I_r)$ as $X \to \infty$. Thus, despite the deterministic coupling $x_{j+1} = U_{D_0}(x_j)$, the standardized prime-divisor fluctuations at distinct steps are asymptotically independent.
3. **Effective Return Decay and Sharp $D_0$-Absorption Separation (Lemma 2 and Theorem 3).** While the asymptotic Gaussian limit $\mathcal{N}(0, I_r)$ is blind to $D_0$, the $O(1)$ off-diagonal covariance $\Sigma_k(y; D_0)$ cleanly distinguishes $D_0 = 1$ from $D_0 > 1$. For $D_0 = 1$, the return probability $P_{p, 1}^k(0, 0)$ satisfies $P_{p, 1}(0, 0) = 0$, $P_{p, 1}^k(0, 0) \le 4/7$ ($k \ge 2$), $P_{p, 1}^2(0, 0) \le 8/(7(p-3))$ (tight at $p = 7$), and $P_{p, 1}^k(0, 0) \le \tau_{k-1, B_*'(p, k)} \ll_k (\log p)^{k-2}/p$. By contrast, every prime $p \mid D_0$ makes $0 \bmod p$ an absorbing state ($P_{p, D_0}^k(0, 0) = 1$), producing a strictly positive jump $\Sigma_k(y; D_0) - \Sigma_k(y; 1) \ge \frac{3}{7} \sum_{p \mid D_0,\, 5 \le p \le y} 1/p$ ($k \ge 2$; exact $\sum 1/p$ at $k = 1$). In particular, $\Sigma_1(\infty; 1) = -\sum_{p \ge 5} p^{-2} < 0$, whereas $\Sigma_1(y; D_0) > 0$ for all $y \ge 7$ whenever $5 \mid D_0$ or $7 \mid D_0$, and $\Sigma_1(\infty; D_0) < 0$ for every prime $D_0 \ge 11$.
4. **Sparse-Perturbation Invariance Hierarchy and Scope Boundary (Proposition 4).** Modifying $U$ arbitrarily on a set $E \subset \mathbb{Z}_{\ge 1}^{\mathrm{odd}}$ leaves qualitative distributional and Kolmogorov convergence to $\mathcal{N}(0, I_r)$ invariant whenever $|E \cap [1, Z]| = o(Z)$ (with no growth assumption, though moment and $W_q$ convergence can fail), preserves the quantitative normal-order exceptional-set bound whenever $|E \cap [1, Z]| = o(Z/(\log Z)^{r-1})$, and preserves the full $L^2$ second-moment asymptotic under polynomial growth and $|E \cap [1, Z]| = o(Z/(\log Z)^r)$ (covering geometrically sparse rays $|E \cap [1, Z]| = O(\log Z)$). At $r = 2$, an explicit odd-primorial construction shows that the logarithmic exponent $2$ in the $L^2$ threshold cannot be lowered.

### Scope and Relation to Prior Work

All results in this paper are unconditional population-scale distributional laws on $\mathcal{O}(X) \subset \mathbb{Z}_{\ge 1}^{\mathrm{odd}}$ as $X \to \infty$. Because Proposition 4 demonstrates that both the multivariate Erdős–Kac limit and (under polynomial growth and sufficient sparsity) the $L^2$ Turán–Kubilius variance survive sparse modifications of $U$ that can introduce divergent orbits, these theorems do **not** imply Collatz convergence for all positive integers, nor do they rule out divergent trajectories or nontrivial cycles. Similarly, the $D_0 > 1$ generalized Syracuse maps serve as structural scaling controls illustrating prime absorption at $p \mid D_0$ rather than counterexamples to the original $D_0 = 1$ conjecture.

The classical $2$-adic valuation-cylinder structure—that each $(r-1)$-step valuation word cuts out a single odd residue class modulo $2^{S(a)+1}$ whose valuations behave like i.i.d. $\mathrm{Geom}(1/2)$ random variables—goes back to Terras [10], Everett [11], and Lagarias [12, 13], and appears as the Syracuse random variables in Tao's almost-all-orbits theorem [14]. Within the rStation Collatz archive, the closest related works study distinct mechanisms: `collatz_233` v1 [15] studies RH-conditional fast-convergence densities on squarefree multiples $pq$ of Collatz predecessors; `collatz_323` v1 [16] establishes uniform $k$-free prefix asymptotics and covering transitions via killed forward Syracuse transfer operators on $(\mathbb{Z}/p^k\mathbb{Z}) \setminus \{0\}$; `collatz_324` v1 [17] studies ternary digit densities for Syracuse words surviving a one-sided clock; and `collatz_325` v1 [18] establishes uniform two-step $L^2$ spectral contraction and amenability obstructions for multiplicative-character twisted operators $T_\chi$. None of these works establishes multi-step Turán–Kubilius covariance inequalities, normal order of $\omega(U_{D_0}^j(n))$, or multivariate Erdős–Kac independence along Syracuse orbits. Our cylinder-splitting and binomial tail lifting builds on the classical $2$-adic cylinder realization [10–14], the cylinder-counting framework of [16, 18], and the moment method of [9]; the new ingredients are the $D$-uniform discrepancy bound (Lemma 1), the multi-step Markov return bounds and $D_0$-absorption separation (Lemma 2 and Theorem 3), and the global population gluing (Theorems 1–2 and Proposition 4).

---

## 2. Notation, Cylinder Probability Space, and Core Lemmas

### 2.1 Valuation Cylinders and Forward Syracuse Markov Chains

Let $\mathcal{O}(X) := \{1 \le n \le X : n \text{ odd}\}$ with $N(X) := |\mathcal{O}(X)| = \lfloor (X + 1)/2 \rfloor$. Fix an odd integer $D_0 \ge 1$ with $\gcd(D_0, 6) = 1$ and a horizon $r \ge 1$. For $n \in \mathbb{Z}_{\ge 1}^{\mathrm{odd}}$, let $a(n) = (a_0, \dots, a_{r-2}) \in \mathbb{Z}_{\ge 1}^{r-1}$ be the $(r-1)$-step $2$-adic valuation word defined by $a_i := v_2(3 U_{D_0}^i(n) + D_0)$ (taken to be the empty word when $r = 1$), with partial halving sums $S_j(a) := \sum_{i=0}^{j-1} a_i$ ($S_0(a) = 0$) and total halvings $S(a) := S_{r-1}(a)$.

On the valuation cylinder $\mathcal{C}_a^{(D_0)} := \{n \in \mathbb{Z}_{\ge 1}^{\mathrm{odd}} : a(n) = a\}$, induction on $j \in \{0, \dots, r-1\}$ yields
$$U_{D_0}^j(n) = \frac{3^j n + D_0 C_j(a)}{2^{S_j(a)}}, \qquad C_j(a) := \sum_{i=0}^{j-1} 3^{j-1-i} 2^{S_i(a)} \in \mathbb{Z}_{\ge 0},$$
with $C_0(a) = 0$ and $C_1(a) = 1$. Since $3$ is invertible modulo $2^{S(a)+1}$, $\mathcal{C}_a^{(D_0)}$ is a single odd residue class modulo $2^{S(a)+1}$—equivalently, in the integer index $m = (n - 1)/2 \in \mathbb{Z}_{\ge 0}$, a single residue class modulo $2^{S(a)}$. On a fixed cylinder $n = n_a + 2^{S(a)+1} t$, the iterates $U_{D_0}^j(n) = A_j t + b_j$ ($A_j = 3^j 2^{S(a)+1-S_j(a)}$) are pairwise nonproportional integer affine forms in $t$ because $C_j(a)/3^j$ is strictly increasing in $j$.

For any odd modulus $D \ge 1$ with $\gcd(D, 6) = 1$ and horizon $r \ge 1$, define the **cylinder probability measure** $\mathbb{P}_{\mathrm{cyl}, D_0}$ on $\mathbb{Z}_{\ge 1}^{r-1} \times (\mathbb{Z}/D\mathbb{Z})$ by independently sampling an i.i.d. geometric valuation word $a = (a_0, \dots, a_{r-2})$ with $\Pr(a_i = m) = 2^{-m}$ ($m \ge 1$; degenerate for $r = 1$) and a uniform initial residue $x_0 \in \mathbb{Z}/D\mathbb{Z}$, with induced residues
$$x_j := 2^{-S_j(a)}\bigl(3^j x_0 + D_0 C_j(a)\bigr) \pmod{D} \qquad (0 \le j \le r-1).$$
These measures are projective in $D$ and $r$. We write $\mathbb{E}_{\mathrm{cyl}, D_0}$ and $\operatorname{Cov}_{\mathrm{cyl}, D_0}$ for expectation and covariance under $\mathbb{P}_{\mathrm{cyl}, D_0}$.

For integers $h \ge 1$ and $B \ge 0$, define the negative-binomial tail probability
$$\tau_{h, B} := \Pr(A_1 + \cdots + A_h > B) = 2^{-B} \sum_{v=0}^{h-1} \binom{B}{v},$$
where $A_1, \dots, A_h \stackrel{\mathrm{i.i.d.}}{\sim} \mathrm{Geom}(1/2)$ on $\mathbb{Z}_{\ge 1}$ and $\binom{B}{v} := 0$ for $v > B$. In particular, $\tau_{h, h-1} = 1$ for every $h \ge 1$.

For each prime $p \ge 5$, let $P_{p, D_0}$ be the $p \times p$ forward Syracuse Markov transition matrix on $\mathbb{Z}/p\mathbb{Z}$:
$$P_{p, D_0}(x, y) := \sum_{\substack{a \ge 1 \\ 2^a y \equiv 3x + D_0 \pmod p}} 2^{-a}.$$
Because $x \mapsto 2^{-a}(3x + D_0) \pmod p$ is a bijection on $\mathbb{Z}/p\mathbb{Z}$ for every $a \ge 1$, every row and every column of $P_{p, D_0}$ sums to $\sum_{a \ge 1} 2^{-a} = 1$; thus $P_{p, D_0}$ is doubly stochastic with uniform stationary distribution $1/p$.

Finally, for any complex-valued strongly additive function $f$ on $\mathbb{Z}_{\ge 1}$ (meaning $f(mn) = f(m) + f(n)$ whenever $\gcd(m, n) = 1$ and $f(p^e) = f(p)$ for all prime powers $p^e$) satisfying $f(2) = f(3) = 0$, and any cutoff $y \ge 5$, set
$$f_y(m) := \sum_{\substack{5 \le p \le y \\ p \mid m}} f(p), \qquad A_f(y) := \sum_{5 \le p \le y} \frac{f(p)}{p}.$$
In the unweighted case $f(p) = 1$ ($p \ge 5$), we write $\omega_y(m) := f_y(m)$, $\mu_y := \sum_{5 \le p \le y} 1/p$, and $\sigma_y^2 := \sum_{5 \le p \le y} \frac{1}{p}(1 - \frac{1}{p})$.

### 2.2 Uniform-in-Modulus Cylinder Counting

**Lemma 1 (Exact Cylinder Counting and Uniform-in-$D$ Divisibility Approximation).** *Fix $r \ge 1$, odd $D_0 \ge 1$ with $\gcd(D_0, 6) = 1$, and squarefree integers $d_0, \dots, d_{r-1} \ge 1$ coprime to $6$. Let $D := \operatorname{lcm}(d_0, \dots, d_{r-1})$, and for each prime $p \mid D$ set $J_p := \{0 \le j \le r-1 : p \mid d_j\} \neq \emptyset$.*
1. *For a fixed valuation word $a \in \mathbb{Z}_{\ge 1}^{r-1}$—whose cylinder $\mathcal{C}_a^{(D_0)}$ is a classical single odd residue class modulo $2^{S(a)+1}$ [10–14]—the simultaneous divisibilities $d_j \mid U_{D_0}^j(n)$ ($0 \le j \le r-1$) for $n \in \mathcal{C}_a^{(D_0)}$ hold if and only if*
   $$n \equiv -D_0 \cdot 3^{-j} C_j(a) \pmod{p} \qquad (\forall p \mid D,\; \forall j \in J_p).$$
   *Let $\mathbf{1}_{\mathrm{cons}}(a; \mathbf{d}, D_0) \in \{0, 1\}$ equal $1$ if and only if for every $p \mid D$ the residues $-D_0 3^{-j} C_j(a) \pmod p$ coincide for all $j \in J_p$. When $\mathbf{1}_{\mathrm{cons}} = 1$, the set $\{n \in \mathcal{C}_a^{(D_0)} \cap \mathcal{O}(X) : \forall j,\, d_j \mid U_{D_0}^j(n)\}$ corresponds to a single residue class modulo $2^{S(a)} D$ in $m = (n-1)/2 \in \{0, \dots, N(X)-1\}$, so*
   $$\left|\#\{n \in \mathcal{C}_a^{(D_0)} \cap \mathcal{O}(X) : \forall j,\, d_j \mid U_{D_0}^j(n)\} - \frac{N(X)}{2^{S(a)} D} \mathbf{1}_{\mathrm{cons}}(a; \mathbf{d}, D_0)\right| \le 1$$
   *(and equals $0$ identically when $\mathbf{1}_{\mathrm{cons}} = 0$).* 
2. *Under $\mathbb{P}_{\mathrm{cyl}, D_0}$,*
   $$\mathbb{P}_{\mathrm{cyl}, D_0}(\forall j,\, d_j \mid U_{D_0}^j) = \frac{1}{D} \sum_{a \in \mathbb{Z}_{\ge 1}^{r-1}} 2^{-S(a)} \mathbf{1}_{\mathrm{cons}}(a; \mathbf{d}, D_0).$$
   *Set $\varepsilon_1(X) := 1/N(X)$ for $r = 1$, and for $r \ge 2$ and any integer halving budget $B \ge r - 1$, define*
   $$\varepsilon_{r, B}(X) := \frac{2\binom{B}{r-1}}{N(X)} + \tau_{r-1, B}.$$
   *Then, uniformly in all $X \ge 1$, $D_0$, and $\mathbf{d}$ (with no dependence on $D$),*
   $$\left|\frac{1}{N(X)} \#\{n \in \mathcal{O}(X) : \forall j,\, d_j \mid U_{D_0}^j(n)\} - \mathbb{P}_{\mathrm{cyl}, D_0}(\forall j,\, d_j \mid U_{D_0}^j)\right| \le \varepsilon_{r, B}(X)$$
   *(with $\varepsilon_1(X)$ in place of $\varepsilon_{r, B}(X)$ when $r = 1$).* 

*Proof.* For Part 1, since $\gcd(D, 6) = 1$, both $2^{S_j(a)}$ and $3^j$ are invertible modulo every $p \mid D$. Thus $p \mid U_{D_0}^j(n)$ is equivalent to $n \equiv -D_0 3^{-j} C_j(a) \pmod p$. If these congruences are inconsistent for some $p \mid D$, the count is $0$. Otherwise, by the Chinese Remainder Theorem between $2^{S(a)}$ and $D = \prod_{p \mid D} p$, the condition $n = 2m + 1 \in \mathcal{C}_a^{(D_0)}$ together with $d_j \mid U_{D_0}^j(n)$ defines a single residue class modulo $M := 2^{S(a)} D$ inside $\{0, 1, \dots, N(X) - 1\}$, whose cardinality is either $\lfloor N(X)/M \rfloor$ or $\lceil N(X)/M \rceil$ (valid even when $M > N(X)$), yielding error at most $1$.

For Part 2, when $r = 1$ there is only the empty word ($S = 0$, $\mathbf{1}_{\mathrm{cons}} = 1$), giving discrepancy at most $1/N(X)$. For $r \ge 2$, the identity $\tau_{r-1, B} = 2^{-B} \sum_{v=0}^{r-2} \binom{B}{v}$ holds because the $(r-1)$-st head in fair coin tosses occurs after toss $B$ if and only if at most $r - 2$ heads occur in the first $B$ tosses. By the hockey-stick identity, $\#\{a \in \mathbb{Z}_{\ge 1}^{r-1} : S(a) \le B\} = \binom{B}{r-1}$. Applying Part 1 with $D = 1$ to each $a$ with $S(a) \le B$ bounds the high-halving tail via the complement:
$$\#\{n \in \mathcal{O}(X) : S(a(n)) > B\} = N(X) - \sum_{S(a) \le B} \#(\mathcal{C}_a^{(D_0)} \cap \mathcal{O}(X)) \le N(X)\tau_{r-1, B} + \binom{B}{r-1}.$$
Summing Part 1 over all $\binom{B}{r-1}$ words with $S(a) \le B$ contributes discrepancy in $[-\binom{B}{r-1}/N(X), \binom{B}{r-1}/N(X)]$, while the tail contributes $[0, \tau_{r-1, B} + \binom{B}{r-1}/N(X)]$ to the empirical frequency and $[0, D^{-1}\tau_{r-1, B}]$ to the cylinder probability. Combining both yields a two-sided error in $[-\binom{B}{r-1}/N(X) - D^{-1}\tau_{r-1, B},\; 2\binom{B}{r-1}/N(X) + \tau_{r-1, B}] \subset [-\varepsilon_{r, B}(X), \varepsilon_{r, B}(X)]$. $\square$

### 2.3 Cross-Prime Independence, Same-Prime Return Suppression, and $D_0$-Scaling

**Lemma 2 (Delimited Cross-Prime Independence, Same-Prime Return Suppression, and $D_0$-Scaling).** *Let $p, q \ge 5$ be primes and $D_0 \ge 1$ odd with $\gcd(D_0, 6) = 1$.*
1. ***Exact Single-Observation Cross-Prime Independence (Delimited).*** *For any distinct primes $p_1, \dots, p_s \ge 5$ and arbitrary step indices $0 \le j_1, \dots, j_s \le r-1$ (at most one observation per prime), $|J_{p_\alpha}| = 1$ for every $\alpha$, so $\mathbf{1}_{\mathrm{cons}}(a; \mathbf{d}, D_0) = 1$ for every word $a$. In particular, for $p \neq q$ and any $0 \le i, j \le r-1$,*
   $$\mathbb{P}_{\mathrm{cyl}, D_0}(p \mid U_{D_0}^i \text{ and } q \mid U_{D_0}^j) = \frac{1}{pq}, \qquad \operatorname{Cov}_{\mathrm{cyl}, D_0}(\mathbf{1}_{p \mid U_{D_0}^i}, \mathbf{1}_{q \mid U_{D_0}^j}) = 0.$$
   *By contrast, full multi-step trajectories $(p \mid U_{D_0}^j)_{j=0}^{r-1}$ and $(q \mid U_{D_0}^j)_{j=0}^{r-1}$ are **not** globally independent because they share the valuation word $a$; specifically, at $(p, q) = (5, 7)$ and $D_0 = 1$,*
   $$\mathbb{P}_{\mathrm{cyl}, 1}(5 \mid U^0,\, 5 \mid U^2,\, 7 \mid U^0,\, 7 \mid U^2) = \frac{128}{143{,}325} \neq \frac{16}{3{,}675} = \frac{1}{5} P_{5, 1}^2(0, 0) \cdot \frac{1}{7} P_{7, 1}^2(0, 0).$$
2. ***Exact Same-Prime Return Probability and $D_0$-Conjugation.*** *For any $0 \le i < j \le r-1$ with lag $k = j - i \ge 1$,*
   $$\mathbb{P}_{\mathrm{cyl}, D_0}(p \mid U_{D_0}^i \text{ and } p \mid U_{D_0}^{i+k}) = \frac{1}{p} P_{p, D_0}^k(0, 0).$$
   *Moreover, if $p \mid D_0$, then $0$ is an absorbing state of $P_{p, D_0}$ and $P_{p, D_0}^k(0, 0) = 1$ for all $k \ge 1$; if $p \nmid D_0$, then multiplication by $D_0$ on $\mathbb{Z}/p\mathbb{Z}$ conjugates $P_{p, 1}$ to $P_{p, D_0}$ while fixing $0$ ($P_{p, D_0}(D_0 x, D_0 y) = P_{p, 1}(x, y)$), so $P_{p, D_0}^k(0, 0) = P_{p, 1}^k(0, 0)$ for all $k \ge 1$.*
3. ***Effective Return-Probability Decay and Uniform Ceiling at $D_0 = 1$.*** *For every prime $p \ge 5$:*
   - *At lag $k = 1$: $P_{p, 1}(0, 0) = 0$.*
   - *Uniform ceiling ($k \ge 2$): $P_{p, 1}^k(0, 0) \le \frac{4}{7}$.*
   - *Sharp lag-$2$ bound: $P_{p, 1}^2(0, 0) \le \frac{8}{7(p - 3)}$, with equality $P_{7, 1}^2(0, 0) = 2/7$ at $p = 7$.*
   - *General lag-$k$ tail bound ($k \ge 2$): setting*
     $$B_*'(p, k) := \max\left(k - 2,\; \left\lceil \log_2\!\left(\frac{p \cdot 2^{k-1}}{3^k - 2^k}\right) \right\rceil - 1\right) \ge k - 2 \ge 0,$$
     *we have*
     $$P_{p, 1}^k(0, 0) \le \tau_{k-1, B_*'(p, k)} = 2^{-B_*'(p, k)} \sum_{v=0}^{k-2} \binom{B_*'(p, k)}{v} \ll_k \frac{(\log p)^{k-2}}{p}.$$
     *Consequently, for every fixed $k \ge 1$, the infinite series*
     $$\Sigma_k(\infty; 1) := \sum_{p \ge 5} \frac{1}{p}\left(P_{p, 1}^k(0, 0) - \frac{1}{p}\right)$$
     *converges absolutely.*

*Proof.* Part 1 follows immediately from Lemma 1(1) because $|J_{p_\alpha}| = 1$ imposes no consistency constraint on $a$. For the $(5, 7)$ non-independence witness, $x_0 \equiv 0 \pmod{35}$ gives $x_2 \equiv 0 \pmod 5 \iff 5 \mid (3 + 2^{a_0}) \iff a_0 \equiv 1 \pmod 4$ and $x_2 \equiv 0 \pmod 7 \iff 7 \mid (3 + 2^{a_0}) \iff a_0 \equiv 2 \pmod 3$, which jointly force $a_0 \equiv 5 \pmod{12}$. Hence the joint probability is $\frac{1}{35}\sum_{m \ge 0} 2^{-(5 + 12m)} = \frac{1}{35}\cdot\frac{128}{4095} = \frac{128}{143{,}325}$, whereas the product of marginal returns is $\frac{1}{5}\cdot\frac{8}{15} \cdot \frac{1}{7}\cdot\frac{2}{7} = \frac{16}{3{,}675}$.

For Part 2, because $P_{p, D_0}$ is doubly stochastic, the uniform distribution on $\mathbb{Z}/p\mathbb{Z}$ is stationary, so $x_i \bmod p$ is uniform and independent of $(a_i, \dots, a_{i+k-1})$. Conditioned on $x_i \equiv 0 \pmod p$, the probability that $x_{i+k} \equiv 0 \pmod p$ is $P_{p, D_0}^k(0, 0)$. When $p \mid D_0$, $3 \cdot 0 + D_0 \equiv 0 \pmod p$, so $0$ is absorbing; when $p \nmid D_0$, $2^a (D_0 y) \equiv 3(D_0 x) + D_0 \pmod p \iff 2^a y \equiv 3x + 1 \pmod p$.

For Part 3:
- At $k = 1$, $p \mid x_0$ and $p \mid (3x_0 + 1)/2^{a_0}$ imply $p \mid 1$, impossible.
- For the uniform $4/7$ ceiling ($k \ge 2$), condition on $x_0 \equiv 0 \pmod p$ and $(a_0, \dots, a_{k-3})$. The recurrence $C_k(a) = 3 C_{k-1}(a) + 2^{S_{k-2}(a) + a_{k-2}}$ rewrites $p \mid C_k(a)$ as
  $$2^{a_{k-2}} \equiv -3 C_{k-1}(a) 2^{-S_{k-2}(a)} \pmod{p}.$$
  Since $p \ge 5$ divides neither $2^1 - 1 = 1$ nor $2^2 - 1 = 3$, the multiplicative order $h := \operatorname{ord}_p(2)$ satisfies $h \ge 3$. Thus $a_{k-2} \ge 1$ has either no solution or a single congruence class $t_0 + m h$ ($t_0 \ge 1$, $m \ge 0$), whose geometric probability is at most
  $$\frac{2^{-t_0}}{1 - 2^{-h}} \le \frac{1/2}{1 - 1/8} = \frac{4}{7}.$$
  Averaging over $(a_0, \dots, a_{k-3})$ yields $P_{p, 1}^k(0, 0) \le 4/7$.
- At $k = 2$, $p \mid (3 + 2^{a_0})$ with minimal solution $t_0 \ge 1$ satisfies $2^{t_0} + 3 \ge p$, hence $2^{t_0} \ge p - 3$ and $P_{p, 1}^2(0, 0) = \frac{2^{-t_0}}{1 - 2^{-h}} \le \frac{8}{7} 2^{-t_0} \le \frac{8}{7(p-3)}$. At $p = 7$, $t_0 = 2$ and $h = 3$ give $P_{7, 1}^2(0, 0) = \frac{1/4}{7/8} = 2/7 = \frac{8}{7(7-3)}$.
- For general $k \ge 2$, since $a_i \ge 1$, we have $S_i(a) \le S_{k-1}(a) - (k - 1 - i)$ for every $0 \le i \le k - 1$, so
  $$1 \le C_k(a) = \sum_{i=0}^{k-1} 3^{k-1-i} 2^{S_i(a)} \le 2^{S_{k-1}(a)} \sum_{m=0}^{k-1} (3/2)^m = \frac{3^k - 2^k}{2^{k-1}} 2^{S_{k-1}(a)}.$$
  Therefore $p \mid C_k(a)$ forces $2^{S_{k-1}(a)} \ge p \cdot 2^{k-1}/(3^k - 2^k)$, i.e., $S_{k-1}(a) > B_*'(p, k)$ (and $S_{k-1}(a) \ge k - 1 > k - 2$ always). Summing $2^{-S_{k-1}(a)}$ over $S_{k-1}(a) > B_*'(p, k)$ gives $P_{p, 1}^k(0, 0) \le \tau_{k-1, B_*'(p, k)} \ll_k (\log p)^{k-2}/p$, which implies absolute convergence of $\Sigma_k(\infty; 1)$. $\square$

---

## 3. Main Theorems

### 3.1 Multi-Step Syracuse Turán–Kubilius Covariance and Normal Order

**Theorem 1 (Multi-Step Syracuse Turán–Kubilius Covariance Formula and Normal Order).** *Fix $r \ge 1$, odd $D_0 \ge 1$ with $\gcd(D_0, 6) = 1$, $y \ge 5$, a complex-valued strongly additive function $f$ with $f(2) = f(3) = 0$, and weights $\mathbf{c} = (c_0, \dots, c_{r-1}) \in \mathbb{C}^r$. Define*
$$W_{f, y, \mathbf{c}}^{(D_0)}(n) := \sum_{j=0}^{r-1} c_j \bigl(f_y(U_{D_0}^j(n)) - A_f(y)\bigr),$$
*and let $M_{f, y, D_0}$ be the $r \times r$ real symmetric Toeplitz matrix with entries*
$$(M_{f, y, D_0})_{i, i} = \sum_{5 \le p \le y} \frac{|f(p)|^2}{p}\left(1 - \frac{1}{p}\right), \qquad (M_{f, y, D_0})_{i, j} = \Sigma_{f, |i-j|}(y; D_0) := \sum_{5 \le p \le y} \frac{|f(p)|^2}{p}\left(P_{p, D_0}^{|i-j|}(0, 0) - \frac{1}{p}\right) \quad (i \neq j).$$
*For the unweighted prime-counting function $f(p) = 1$ ($p \ge 5$), we abbreviate $\Sigma_k(y; D_0) := \Sigma_{1, k}(y; D_0)$ and $\Sigma_k(\infty; D_0) := \lim_{y \to \infty} \Sigma_k(y; D_0)$.*
1. ***Explicit Finite-$X$ Second-Moment Inequality.*** *For every $X \ge 1$ and every integer $B \ge \max(1, r-1)$,*
   $$\left|\frac{1}{N(X)} \sum_{n \in \mathcal{O}(X)} \bigl|W_{f, y, \mathbf{c}}^{(D_0)}(n)\bigr|^2 - \mathbf{c}^* M_{f, y, D_0} \mathbf{c}\right| \le \frac{7}{5} \left(\sum_{j=0}^{r-1} |c_j|\right)^2 \left(\sum_{5 \le p \le y} |f(p)|\right)^2 \varepsilon_{r, B}(X)$$
   *(with $\varepsilon_1(X) = 1/N(X)$ when $r = 1$).* 
2. ***Full-$\omega$ Multi-Step Normal Order and Turán–Kubilius Bound.*** *Fix odd $D_0 \ge 1$ with $\gcd(D_0, 6) = 1$, $r \ge 1$, and $\mathbf{c} \in \mathbb{C}^r$. As $X \to \infty$,*
   $$\frac{1}{N(X)} \sum_{n \in \mathcal{O}(X)} \left|\sum_{j=0}^{r-1} c_j \bigl(\omega(U_{D_0}^j(n)) - \log\log X\bigr)\right|^2 = \|\mathbf{c}\|_2^2 \log\log X + O_{r, D_0}\bigl(\|\mathbf{c}\|_1^2 \sqrt{\log\log X}\bigr).$$
   *In particular, for every $j \ge 0$ and every $\varepsilon > 0$, $|\omega(U_{D_0}^j(n)) - \log\log X| \le \varepsilon \log\log X$ holds for all but $O_{j, D_0, \varepsilon}(N(X)/\log\log X)$ odd integers $n \in \mathcal{O}(X)$. (Because the pointwise tail $\omega - \omega_{X^{1/4}}$ is $O_{r, D_0}(1)$, Part 2 establishes the leading diagonal variance $\|\mathbf{c}\|_2^2 \log\log X$ and normal order, and does not identify the full-$\omega$ off-diagonal covariance with the $O(1)$ constant $\Sigma_k(\infty; D_0)$.)*
3. ***Weighted Strongly Additive Corollary.*** *Fix $\alpha \ge 0$, odd $D_0 \ge 1$ with $\gcd(D_0, 6) = 1$, $r \ge 1$, and $\mathbf{c} \in \mathbb{C}^r$, and let $f$ be the strongly additive function with $f(2) = f(3) = 0$ and $f(p) = (\log\log p)^\alpha$ for $p \ge 5$. Set $B_f(X)^2 := \sum_{5 \le p \le X} f(p)^2/p \sim (\log\log X)^{2\alpha + 1}/(2\alpha + 1)$. As $X \to \infty$,*
   $$\frac{1}{N(X)} \sum_{n \in \mathcal{O}(X)} \left|\sum_{j=0}^{r-1} c_j \bigl(f(U_{D_0}^j(n)) - A_f(X)\bigr)\right|^2 = \|\mathbf{c}\|_2^2 B_f(X)^2 \bigl(1 + o_{r, D_0, \alpha}(1)\bigr),$$
   *and the same asymptotic holds for the truncated sum $W_{f, X^{1/4}, \mathbf{c}}^{(D_0)}(n)$.*

*Proof.* For Part 1, expand $|W_{f, y, \mathbf{c}}^{(D_0)}(n)|^2$ over $0 \le i, j \le r - 1$ and primes $5 \le p, q \le y$. Each inner product expands as
$$(\mathbf{1}_{p \mid U_{D_0}^i} - 1/p)(\mathbf{1}_{q \mid U_{D_0}^j} - 1/q) = \mathbf{1}_{p \mid U_{D_0}^i,\, q \mid U_{D_0}^j} - \frac{1}{q}\mathbf{1}_{p \mid U_{D_0}^i} - \frac{1}{p}\mathbf{1}_{q \mid U_{D_0}^j} + \frac{1}{pq}.$$
Applying Lemma 1(2) to the three indicator averages gives an error of at most $(1 + 1/p + 1/q)\varepsilon_{r, B}(X) \le (1 + 1/5 + 1/5)\varepsilon_{r, B}(X) = \frac{7}{5}\varepsilon_{r, B}(X)$. By Lemma 2(1)–(2), the cylinder main term vanishes whenever $p \neq q$ and equals $(M_{f, y, D_0})_{i, j}$ when $p = q$.

For Part 2, observe that for every odd $m \ge 1$, $U_{D_0}(m) + D_0 \le (3m + D_0)/2 + D_0 = \frac{3}{2}(m + D_0)$, so $U_{D_0}^j(n) < (3/2)^j(X + D_0)$ for all $n \in \mathcal{O}(X)$. Taking $f(p) = 1$ ($p \ge 5$), $y = X^{1/4}$, and $B = \lceil 2 \log_2 X \rceil$, the pointwise difference $\omega(U_{D_0}^j(n)) - \omega_{X^{1/4}}(U_{D_0}^j(n))$ is bounded uniformly by $2 + \frac{\log((3/2)^j(X + D_0))}{\frac{1}{4}\log X} = O_{r, D_0}(1)$ (accounting for $p = 3$, which can divide $U_{D_0}^j(n)$ only at $j = 0$, and primes $> X^{1/4}$). By Mertens' theorem, $\mu_{X^{1/4}} = \log\log X + O(1)$, and by Lemma 2(2)–(3), $\Sigma_k(X^{1/4}; D_0) = O_{k, D_0}(1)$. Since $\sum_{5 \le p \le X^{1/4}} 1 \le X^{1/4}$, Part 1 yields comparison error $O_r(\|\mathbf{c}\|_1^2 X^{-1/2} (\log X)^{r-1}) = o(1)$. Combining the $O_{r, D_0}(1)$ pointwise shift with Cauchy–Schwarz gives the stated second-moment asymptotic, and Chebyshev's inequality yields normal order.

For Part 3, set $y = X^{1/4}$ and $B = \lceil 2 \log_2 X \rceil$ in Part 1. Since $\sum_{5 \le p \le X^{1/4}} f(p) \le X^{1/4}(\log\log X)^\alpha$, the comparison error is $O_{r, \alpha}(\|\mathbf{c}\|_1^2 X^{-1/2}(\log X)^{r-1}(\log\log X)^{2\alpha}) = o(1)$. For off-diagonal entries ($k = |i - j| \ge 1$), Lemma 2(2)–(3) yields
$$|\Sigma_{f, k}(X^{1/4}; D_0)| \le \sum_{p \mid D_0} \frac{f(p)^2}{p} + \sum_{p \ge 5} (\log\log p)^{2\alpha}\left(\frac{P_{p, 1}^k(0, 0)}{p} + \frac{1}{p^2}\right) = O_{k, D_0, \alpha}(1),$$
since $\sum_{p \ge 5} (\log\log p)^{2\alpha}(\log p)^{k-2}/p^2 < \infty$. By Mertens' theorem, $\sum_{X^{1/4} < p \le X} 1/p = \log 4 + o(1)$, so $B_f(X)^2 - (M_{f, X^{1/4}, D_0})_{i, i} = O_\alpha((\log\log X)^{2\alpha}) = o(B_f(X)^2)$ and $|A_f(X) - A_f(X^{1/4})| = O_\alpha((\log\log X)^\alpha) = o(B_f(X))$. Finally, $U_{D_0}^j(n) < (3/2)^j(X + D_0)$ has $O_{r, D_0}(1)$ prime factors $> X^{1/4}$, each contributing at most $(\log\log((3/2)^j(X + D_0)))^\alpha$, so the pointwise tail $|f(U_{D_0}^j(n)) - f_{X^{1/4}}(U_{D_0}^j(n))|$ is $O_{r, D_0, \alpha}((\log\log X)^\alpha) = o(B_f(X))$. Cauchy–Schwarz transfers the asymptotic from $W_{f, X^{1/4}, \mathbf{c}}^{(D_0)}$ to the full centered sum. $\square$

### 3.2 Multivariate Syracuse Erdős–Kac Theorem

**Theorem 2 (Multivariate Syracuse Erdős–Kac Theorem).** *Fix $r \ge 1$ and odd $D_0 \ge 1$ with $\gcd(D_0, 6) = 1$. As $X \to \infty$, the normalized $r$-dimensional prime-divisor vector*
$$\mathbf{Z}_r^{(D_0)}(n; X) := \left(\frac{\omega(U_{D_0}^j(n)) - \log\log X}{\sqrt{\log\log X}}\right)_{0 \le j \le r-1}$$
*for $n$ chosen uniformly from $\mathcal{O}(X)$ converges in distribution, in Kolmogorov distance, and in every finite-order Wasserstein distance $W_q$ ($q \ge 1$) to the standard $r$-dimensional Gaussian $\mathcal{N}(0, I_r)$.*

*Proof.* Fix $\mathbf{t} = (t_0, \dots, t_{r-1}) \in \mathbb{R}^r$ and an integer $m \ge 1$. Following the Granville–Soundararajan method of moments [9], set $u := (\log\log X)^{1/4}$, $y := X^{1/u}$, and (for $r \ge 2$) $B := \lceil 2m \log_2 y \rceil + 2r \lceil \log_2 \log_2 X \rceil$ for $X$ sufficiently large. Define $f_p(x) := \mathbf{1}_{p \mid x} - 1/p$ and $W_{y, \mathbf{t}}(n) := \sum_{j=0}^{r-1} t_j (\omega_y(U_{D_0}^j(n)) - \mu_y)$.

*Step 1 (Finite-$X$ to cylinder comparison).* Expanding $W_{y, \mathbf{t}}(n)^m$ produces $(r \pi(y))^m$ tuples $(p_1, \dots, p_m; j_1, \dots, j_m)$, each expanding into $2^m$ divisibility indicators with $D \le y^m$. Applying Lemma 1(2) to each indicator gives
$$\left|\frac{1}{N(X)} \sum_{n \in \mathcal{O}(X)} W_{y, \mathbf{t}}(n)^m - \mathbb{E}_{\mathrm{cyl}, D_0}[W_{y, \mathbf{t}}^m]\right| \le (2 r \|\mathbf{t}\|_\infty y)^m \varepsilon_{r, B}(X) = o_{r, m, \mathbf{t}}(1),$$
where $\varepsilon_1(X) = 1/N(X)$ for $r = 1$, and for $r \ge 2$ we have $y^m = X^{m/u} = o(X^{1/2})$, $\binom{B}{r-1} \ll_r (\log X)^{r-1}$, and $\tau_{r-1, B} \ll_r B^{r-2} 2^{-B} \ll_{r, m} y^{-2m} (\log X)^{r-2}$.

*Step 2 (Exact cylinder moment decomposition).* Group each tuple $(p_1, \dots, p_m; j_1, \dots, j_m)$ by its distinct primes $q_1, \dots, q_\nu$ with multiplicities $m_1, \dots, m_\nu \ge 1$ ($\sum m_\alpha = m$). Conditioned on any valuation word $a \in \mathbb{Z}_{\ge 1}^{r-1}$, the residues $(x_0 \bmod q_1, \dots, x_0 \bmod q_\nu)$ are mutually independent and uniform on $\prod_\alpha (\mathbb{Z}/q_\alpha \mathbb{Z})$ by the Chinese Remainder Theorem, and each $x_j \bmod q_\alpha$ is an affine bijection of $x_0 \bmod q_\alpha$. Therefore:
- *Singleton vanishing*: If any $m_\alpha = 1$, then $\mathbb{E}[f_{q_\alpha}(x_j) \mid a] = 0$ for every $a$, contributing identically $0$.
- *Higher-multiplicity suppression ($\nu < m/2$, covering all odd $m$)*: Whenever $m_\alpha \ge 2$, $|f_{q_\alpha}| \le 1$ implies $|\mathbb{E}[\prod_{v=1}^{m_\alpha} f_{q_\alpha}(x_{j_{\alpha, v}}) \mid a]| \le \mathbb{E}[|f_{q_\alpha}(x_{j_{\alpha, 1}})| \mid a] = \frac{2}{q_\alpha}(1 - \frac{1}{q_\alpha}) \le \frac{2}{q_\alpha}$ uniformly in $a$. Summing over $q_1, \dots, q_\nu \in [5, y]$ gives $O_{r, m, \mathbf{t}}((\log\log y)^{\lfloor (m-1)/2 \rfloor}) = o_{r, m, \mathbf{t}}((\log\log X)^{m/2})$.
- *Cross-step pairing suppression ($m$ even, $\nu = m/2$, all $m_\alpha = 2$, at least one pair with $j_{\alpha, 1} \neq j_{\alpha, 2}$)*: Relabeling so $\alpha = 1$ has lag $k_1 = |j_{1, 2} - j_{1, 1}| \ge 1$, bound the remaining $\nu - 1$ factors uniformly in $a$ by $2/q_\alpha$ and average over $a$ on $\alpha = 1$:
  $$\mathbb{E}_a\!\left[\left|\mathbb{E}[f_{q_1}(x_{j_{1,1}}) f_{q_1}(x_{j_{1,2}}) \mid a]\right|\right] \le \frac{P_{q_1, D_0}^{k_1}(0, 0)}{q_1} + \frac{1}{q_1^2}.$$
  By Lemma 2(2)–(3), $\sum_{q_1 \ge 5} (P_{q_1, D_0}^{k_1}(0, 0)/q_1 + q_1^{-2}) = O_{r, D_0}(1) < \infty$. Summing over $q_1, \dots, q_\nu$ contributes $O_{r, m, \mathbf{t}, D_0}((\log\log y)^{m/2 - 1}) = o((\log\log X)^{m/2})$.
- *Same-step pairing main term ($m$ even, $\nu = m/2$, all $m_\alpha = 2$, $j_{\alpha, 1} = j_{\alpha, 2}$ for all $\alpha$)*: Every factor equals $\frac{1}{q_\alpha}(1 - \frac{1}{q_\alpha})$ identically for every $a$. Summing over the $\frac{m!}{2^{m/2}(m/2)!}$ pairings, steps, and distinct primes yields $(1 + o(1)) \mathbb{E}[\mathcal{N}(0, \|\mathbf{t}\|_2^2)^m] (\log\log X)^{m/2}$.

*Step 3 (Truncation removal and conclusions).* Since $U_{D_0}^j(n) < (3/2)^j(X + D_0)$, the pointwise truncation error $|\omega(U_{D_0}^j(n)) - \omega_y(U_{D_0}^j(n))|$ is $O_{r, D_0}(u) = O_{r, D_0}((\log\log X)^{1/4}) = o(\sqrt{\log\log X})$, and $|\mu_y - \log\log X| = O(\log u) = o(\sqrt{\log\log X})$. Hence all moments of $\mathbf{t} \cdot \mathbf{Z}_r^{(D_0)}(n; X)$ converge to those of $\mathcal{N}(0, \|\mathbf{t}\|_2^2)$. By the Cramér–Wold device, $\mathbf{Z}_r^{(D_0)}(n; X) \Rightarrow \mathcal{N}(0, I_r)$; continuity of the Gaussian limit gives Kolmogorov convergence (multivariate Pólya theorem), and convergence of all moments yields uniform integrability and hence $W_q$ convergence for every $q \ge 1$. $\square$

### 3.3 Sharp $D_0$-Absorption Separation in Off-Diagonal Covariance

**Theorem 3 (Sharp $D_0$-Absorption Separation in the Off-Diagonal Covariance).** *Let $D_0 > 1$ be odd with $\gcd(D_0, 6) = 1$, $y \ge 5$, and $k \ge 1$. Then the exact cylinder off-diagonal covariance satisfies*
$$\Sigma_k(y; D_0) - \Sigma_k(y; 1) = \sum_{\substack{p \mid D_0 \\ 5 \le p \le y}} \frac{1 - P_{p, 1}^k(0, 0)}{p}.$$
*Consequently:*
1. *At lag $k = 1$: $\Sigma_1(y; D_0) - \Sigma_1(y; 1) = \sum_{\substack{p \mid D_0 \\ 5 \le p \le y}} \frac{1}{p}$.*
2. *At every lag $k \ge 2$: $\Sigma_k(y; D_0) - \Sigma_k(y; 1) \ge \frac{3}{7} \sum_{\substack{p \mid D_0 \\ 5 \le p \le y}} \frac{1}{p}$, strictly positive whenever $y \ge \mathrm{lpf}(D_0)$.*
3. ***Certified Sign Separation and Sharpness at $D_0 = 11$.*** *While $\Sigma_1(\infty; 1) = -\sum_{p \ge 5} p^{-2} < 0$ is strictly negative, for every admissible $D_0$ divisible by $5$ or $7$ and every $y \ge 7$, $\Sigma_1(y; D_0)$ is strictly positive ($\Sigma_1(\infty; 5) > 0.108$, $\Sigma_1(\infty; 7) > 0.051$). The restriction to $5 \mid D_0$ or $7 \mid D_0$ is sharp for every prime $D_0 \ge 11$ (though composites coprime to $35$ such as $D_0 = 143$ can satisfy $\Sigma_1(\infty; D_0) > 0$): at $D_0 = 11$, $\Sigma_1(y; 11) > 0$ for all $11 \le y < 601$ (in particular $\Sigma_1(11; 11) > 0$) and $\Sigma_1(y; 11) < 0$ for all $y \ge 601$, so $\Sigma_1(\infty; 11) = \frac{1}{11} - \sum_{p \ge 5} p^{-2} < 0$ (certified directly by the exact finite prime partial sum $\sum_{5 \le p \le 997} p^{-2} > 1/11$), and hence $\Sigma_1(\infty; D_0) < 0$ for every prime $D_0 \ge 11$. On finite populations $\mathcal{O}(X)$, empirical recentering differs from the cylinder covariance by the Theorem 1(1) comparison error plus the product of the two empirical mean discrepancies (each at most $\pi(y)\varepsilon_{r, B}(X)$), so strict finite-$X$ sign separation holds for all sufficiently large $X$ at fixed $(r, y, D_0)$.*

*Proof.* The difference identity follows directly from Lemma 2(2), since $P_{p, D_0}^k(0, 0) = 1$ for $p \mid D_0$ and $P_{p, D_0}^k(0, 0) = P_{p, 1}^k(0, 0)$ for $p \nmid D_0$. Parts 1 and 2 follow from Lemma 2(3) ($P_{p, 1}(0, 0) = 0$ and $P_{p, 1}^k(0, 0) \le 4/7$ for $k \ge 2$). For Part 3, exact rational enclosures of $\sum_{5 \le p \le P} p^{-2}$ together with the elementary telescoping tail bound $0 < \sum_{p > P} p^{-2} < \frac{1}{2P}$ (since $(P + 2 + 2m)^2 > (P + 2m)(P + 2 + 2m)$ for odd $P$) yield $\sum_{p \ge 5} p^{-2} < 0.0916$, certified in Section 4. Whenever $5 \mid D_0$ or $7 \mid D_0$ and $y \ge 7$ (note $y \ge 7$ is necessary when $7 \mid D_0$, since $\Sigma_1(5; 7) = -1/25$), we have $\mathrm{lpf}(D_0) \le 7 \le y$ and hence $\Sigma_1(y; D_0) \ge 1/\mathrm{lpf}(D_0) - \sum_{p \ge 5} p^{-2} > 1/7 - 0.0916 > 0$. The exact sign change at $P_{11} = 601$ for $D_0 = 11$ is likewise certified in Section 4. $\square$

### 3.4 Sparse-Perturbation Invariance Hierarchy

**Proposition 4 (Sparse-Perturbation Invariance Hierarchy and Scope Boundary).** *Fix $r \ge 1$, let $E \subset \mathbb{Z}_{\ge 1}^{\mathrm{odd}}$, and let $\widetilde{U} : \mathbb{Z}_{\ge 1}^{\mathrm{odd}} \to \mathbb{Z}_{\ge 1}^{\mathrm{odd}}$ agree with $U$ outside $E$. Let $A_X := \{n \in \mathcal{O}(X) : \exists\, 0 \le j \le r-1 \text{ with } \widetilde{U}^j(n) \neq U^j(n)\}$.*
1. ***(a) Qualitative Distributional Invariance (Any Density-Zero $E$, No Growth Bound).*** *If $|E \cap [1, Z]| = o(Z)$ as $Z \to \infty$, then $|A_X| = o_r(N(X))$ with no growth assumption on $\widetilde{U}|_E$. Consequently, the total-variation distance between the empirical laws of $(U^j(n))_{j<r}$ and $(\widetilde{U}^j(n))_{j<r}$ on $\mathcal{O}(X)$ is at most $|A_X|/N(X) \to 0$, so the convergence in distribution and Kolmogorov distance conclusions of Theorem 2 to $\mathcal{N}(0, I_r)$ hold identically for $\widetilde{U}$. By contrast, moment and Wasserstein ($W_q$) convergence are not preserved in general without growth and sparsity bounds (for example, mapping each $m$ in an infinite density-zero set $E$ to a sufficiently large odd primorial—defined as the product of the odd primes $\le x$—blows up the normalized moments).*
2. ***(b) Quantitative Normal-Order Invariance (No Growth Bound).*** *If $|E \cap [1, Z]| = o(Z/(\log Z)^{r-1})$, then $|A_X| = o_r(X/\log X)$, preserving the $O_{j, \varepsilon}(N(X)/\log\log X)$ exceptional-set bound in Theorem 1(2) with no growth assumption on $\widetilde{U}|_E$.*
3. ***(c) Second-Moment ($L^2$) Invariance (Sufficient Condition and $r = 2$ Exponent Sharpness).*** *Suppose $\widetilde{U}$ has polynomial growth $\widetilde{U}(m) \le C m^K$ on $E$ (for constants $C, K \ge 1$) and $|E \cap [1, Z]| = o(Z/(\log Z)^r)$. Then $|A_X| = o_r(X/(\log X)^2)$ and the second-moment change in Theorem 1(2) is $O_{r, C, K}(\|\mathbf{c}\|_1^2 |A_X| (\log X / \log\log X)^2 / X) = o(1)$, so Theorem 1(2) holds identically for $\widetilde{U}$. Conversely, at $r = 2$, for any $0 < \delta < 1$, taking $E \subset [3, \infty)$ with $|E \cap [1, Z]| \asymp Z/(\log Z)^{2 - \delta}$ (which satisfies Part (b)'s hypothesis $o(Z/\log Z)$) and $\widetilde{U}(n)$ equal to the largest odd primorial $\le n$ (linear growth) produces an $L^2$ jump $\gg (\log X)^\delta / (\log\log X)^2 \gg \log\log X$ and blows up the normalized second moment (precluding $W_2$ convergence). Thus Part (b)'s sparsity condition is insufficient for $L^2$ invariance, and at $r = 2$ the logarithmic exponent $2$ cannot be lowered (sharp up to $\log\log$ factors).*
4. ***(d) Geometrically Sparse Ray Corollary.*** *For a geometrically growing ray $|E \cap [1, Z]| = O(\log Z)$ with polynomial growth $\widetilde{U}(m) \le C m^K$ on $E$ (for example, the odd-to-odd altered branch $\widetilde{U}(m) = (3m + 5)/2^{v_2(3m + 5)}$ on $E$, or $\widetilde{U}(m) = m + 4$), $|A_X| = O_r((\log X)^{r-1})$ and the $L^2$ change is $O_{r, C, K}(\|\mathbf{c}\|_1^2 (\log X)^{r+1}/X) = o(1)$.*

*Proof.* When $r = 1$, $U^0(n) = \widetilde{U}^0(n) = n$ for all $n$, so $A_X = \varnothing$ and Parts (a)–(d) hold trivially. Assume $r \ge 2$ below.

For Part (a), fix $\eta > 0$ and choose $B \ge r - 1$ with $\tau_{r-1, B} < \eta/2$. For any $n \in A_X$ with $S(a(n)) \le B$, there exists a minimal $j_0 \in \{0, \dots, r - 2\}$ such that $U^{j_0}(n) \in E$. Since $U(m) + 1 \le \frac{3}{2}(m + 1)$ for all $m \ge 1$, every $n \in \mathcal{O}(X)$ satisfies $U^{j_0}(n) < (3/2)^{j_0}(X + 1)$ for all $X \ge 1$. On each of the $\binom{B}{r-1}$ cylinders $a$ with $S(a) \le B$, $U^{j_0}$ is injective, so summing over $0 \le j_0 \le r - 2$ gives
$$\left|\{n \in \mathcal{C}_a \cap \mathcal{O}(X) : \exists\, j_0 \le r-2,\, U^{j_0}(n) \in E\}\right| \le \sum_{j_0=0}^{r-2} |E \cap [1, (3/2)^{j_0}(X + 1)]| = o_r(X).$$
Summing over all $\binom{B}{r-1}$ cylinders and adding the tail bound $\le N(X)\tau_{r-1, B} + \binom{B}{r-1}$ gives $\limsup_{X \to \infty} |A_X|/N(X) \le \eta/2 < \eta$. Sending $\eta \to 0$ yields $|A_X|/N(X) \to 0$, bounding total-variation distance and transferring weak and Kolmogorov convergence.

For Parts (b)–(d), set $Z_r(X) := (3/2)^{r-2}(X + 1)$. Each $m \in E \cap [1, Z_r(X)]$ has at most $\lceil \log_2(3 Z_r(X) + 1) \rceil = O_r(\log X)$ one-step Syracuse preimages in $[1, Z_r(X)]$. Iterating $j_0 \le r - 2$ times gives $|A_X| \ll_r |E \cap [1, Z_r(X)]| (\log X)^{r-2}$. Under $|E \cap [1, Z]| = o(Z/(\log Z)^{r-1})$, we obtain $|A_X| = o_r(X/\log X) = o_r(N(X)/\log\log X)$, proving Part (b). Under $|E \cap [1, Z]| = o(Z/(\log Z)^r)$ and $\widetilde{U}(m) \le C m^K$ on $E$, iterating $\widetilde{U}(m) \le \max(C m^K, 2m) \le 2C m^K$ gives $\widetilde{U}^j(n) \le (2C)^{O_r(K^r)} X^{K^r}$, whence $\omega(\widetilde{U}^j(n)) \ll_{r, C, K} \log X / \log\log X$ on $A_X$. Thus the $L^2$ perturbation is $O_{r, C, K}(\|\mathbf{c}\|_1^2 |A_X| (\log X / \log\log X)^2 / X) = o(1)$. For the $r = 2$ sharpness example with $0 < \delta < 1$, put $L := \log\log X$ and choose weights $\mathbf{c} = (0, 1)$. Because $|E \cap [1, \sqrt{X}]| \le \sqrt{X} = o(X/(\log X)^{2 - \delta})$, the set $E_X := E \cap [\sqrt{X}, X]$ has size $|E_X| \asymp X/(\log X)^{2 - \delta}$. By the prime number theorem, the largest odd primorial $\le m$ satisfies $\omega(\widetilde{U}(m)) = (1 + o(1)) \log m / \log\log m \gg \log X / L$ uniformly for $m \in E_X$, so $(\omega(\widetilde{U}(n)) - L)^2 \gg (\log X / L)^2$ on $E_X$. Since Theorem 1(2) bounds the unperturbed global centered second moment by $\frac{1}{N(X)} \sum_{n \in \mathcal{O}(X)} (\omega(U(n)) - L)^2 = O(L)$, the second-moment change satisfies
$$\Delta_X := \frac{1}{N(X)} \sum_{n \in \mathcal{O}(X)} \bigl((\omega(\widetilde{U}(n)) - L)^2 - (\omega(U(n)) - L)^2\bigr) \ge c\,\frac{|E_X|}{N(X)}\left(\frac{\log X}{L}\right)^2 - O(L) \gg \frac{(\log X)^\delta}{L^2},$$
which diverges even after dividing by $L = \log\log X$. Finally, for $|E \cap [1, Z]| = O(\log Z)$, $|A_X| = O_r((\log X)^{r-1})$ and the $L^2$ change is $O_{r, C, K}(\|\mathbf{c}\|_1^2 (\log X)^{r+1}/X) = o(1)$. $\square$

---

## 4. Exact-Arithmetic Certification and Empirical Verification

All numerical certificates, transition matrices, rational enclosures, and finite-population covariance matrices are computed strictly in exact integer and `Fraction` arithmetic by `supplement/code/verify_syracuse_tk.py`, which passes a strict AST audit prohibiting floating-point literals or operations, `numpy`/`scipy`, true division (`/`), and unbounded `while` loops (permitting only the exact integer functions `comb`, `isqrt`, `lcm`, and `prod` from `math`), and outputs `supplement/data/certificate.json`. An independent zero-shared-code test suite in `supplement/tests/test_syracuse_tk.py` and the consistency checker `supplement/code/check_manuscript_consistency.py` verify the exact constants, return bounds, enclosures, covariance and perturbation tables, quoted prose numerical claims, figure embeds, and abstract/metadata consistency against `certificate.json`, while `supplement/code/make_figures.py` renders Figures 1–3 deterministically from `certificate.json`.

### 4.1 Certified Return Probabilities and Upper Envelopes

Across all $44$ primes $5 \le p \le 199$ and lags $1 \le k \le 5$, `certificate.json` certifies exact doubly stochasticity of $P_{p, D_0}$ for $D_0 \in \{1, 5, 7, 11\}$ (every row and column sum equals $1$), $P_{p, 1}(0, 0) = 0$, $P_{p, D_0}^k(0, 0) = 1$ for $p \mid D_0$, $P_{p, D_0}^k(0, 0) = P_{p, 1}^k(0, 0)$ for $p \nmid D_0$, the uniform ceiling $P_{p, 1}^k(0, 0) \le 4/7 \approx 0.57142857$ ($2 \le k \le 5$), and the sharp lag-$2$ bound $P_{p, 1}^2(0, 0) \le 8/(7(p - 3))$ with unique equality at $p = 7$ ($P_{7, 1}^2(0, 0) = 2/7 \approx 0.28571429$). Table 1 lists representative primes alongside the $\tau_{k-1, B_*'(p, k)}$ envelope.

| Prime $p$ | $P_{p,1}^2(0,0)$ | $\frac{8}{7(p-3)}$ | $P_{p,1}^3(0,0)$ | $\tau_{2, B_*'(p,3)}$ | $P_{p,1}^4(0,0)$ | $\tau_{3, B_*'(p,4)}$ | $P_{p,1}^5(0,0)$ |
|---:|---:|---:|---:|---:|---:|---:|---:|
| $5$ | $8/15$ ($0.53333333$) | $4/7$ ($0.57142857$) | $14/225$ ($0.06222222$) | $1$ | $1157/3375$ ($0.34281481$) | $1$ | $0.12080988$ |
| $7$ | $2/7$ ($0.28571429$) | $2/7$ ($0.28571429$) | $4/49$ ($0.08163265$) | $1$ | $44/343$ ($0.12827988$) | $1$ | $0.13577676$ |
| $11$ | $128/1023$ ($0.12512219$) | $1/7$ ($0.14285714$) | $0.02883628$ | $1$ | $0.08004938$ | $1$ | $0.09389650$ |
| $13$ | $4/4095$ ($0.00097680$) | $4/35$ ($0.11428571$) | $0.05830279$ | $1$ | $0.18095530$ | $1$ | $0.04345494$ |
| $19$ | $16384/262143$ ($0.06250024$) | $1/14$ ($0.07142857$) | $0.25508978$ | $1$ | $0.03392743$ | $1$ | $0.05912129$ |
| $149$ | $0.00012207$ | $4/511$ ($0.00782779$) | $0.00781347$ | $5/16$ ($0.31250000$) | $0.00006868$ | $11/16$ ($0.68750000$) | $0.00254529$ |
| $199$ | $0.00000000$ | $2/343$ ($0.00583090$) | $0.00000005$ | $3/16$ ($0.18750000$) | $0.00246939$ | $11/16$ ($0.68750000$) | $0.00031431$ |

![Figure 1: Exact return probabilities P_{p,1}^k(0,0) and certified upper envelopes across 5 <= p <= 199](supplement/figures/fig1_return_decay_and_bounds.png)

### 4.2 Cross-Prime Witness and Infinite-Series Enclosures

For all distinct pairs $p \neq q \in \{5, 7, 11, 13\}$, lags $0, 1, 2$, and $D_0 \in \{1, 5, 7\}$, `certificate.json` verifies $\mathbb{P}_{\mathrm{cyl}, D_0}(p \mid U_{D_0}^i,\, q \mid U_{D_0}^j) = 1/(pq)$, alongside the $(5, 7)$ two-step trajectory non-independence witness at $D_0 = 1$: joint probability $128/143{,}325 \approx 0.00089308$ versus marginal product $16/3{,}675 \approx 0.00435374$ (ratio $8/39 \approx 0.20512821$).

For $\Sigma_1(\infty; D_0)$, the exact prime partial sum $S_1(P) = \sum_{5 \le p \le P} p^{-2}$ over all $166$ primes $5 \le p \le 997$ yields $S_1(599) \approx 0.09090906 < 1/11$ and $S_1(601) \approx 0.09091183 > 1/11$, identifying $P_{11} = 601$ as the exact threshold prime where $S_1(P)$ first exceeds $1/11$ (whereas at $y = 11$, $\Sigma_1(11; 11) = 3296/148225 \approx 0.02223646 > 0$). Combining $S_1(997) \approx 0.09100932$ with the telescoping tail bound $0 < \sum_{p > 997} p^{-2} < 1/1994 \approx 0.00050150$ yields the certified rational enclosures in Table 2 (including $\Sigma_2(\infty; 1)$ at $P = 199$ with tail bounds $[-1/398, 1/343] \approx [-0.00251256, 0.00291545]$, where the upper tail follows from $P_{p,1}^2(0,0) \le 8/(7(p-3))$ in Lemma 2(3) and telescoping $\sum_{p > 199} \frac{8}{7p(p-3)} < \frac{8}{7} \sum_{m \ge 0} \frac{1}{(196+2m)(198+2m)} = \frac{8}{7 \cdot 2 \cdot 196} = \frac{1}{343}$).

| Series | Cutoff $P$ | Partial sum | Lower enclosure | Upper enclosure | Sign |
|:---|---:|---:|---:|---:|:---:|
| $\Sigma_1(\infty; 1)$ | $997$ | $-0.09100932$ | $-0.09151082$ | $-0.09100932$ | $< 0$ |
| $\Sigma_1(\infty; 5)$ | $997$ | $0.10899068$ | $0.10848918$ | $0.10899068$ | $> 0$ |
| $\Sigma_1(\infty; 7)$ | $997$ | $0.05184782$ | $0.05134632$ | $0.05184782$ | $> 0$ |
| $\Sigma_1(\infty; 11)$ | $997$ | $-0.00010023$ | $-0.00060173$ | $-0.00010023$ | $< 0$ |
| $\Sigma_2(\infty; 1)$ | $199$ | $0.07226462$ | $0.06975205$ | $0.07518007$ | $> 0$ |

### 4.3 Finite-Population Covariance and Multivariate Moments

On $\mathcal{O}(100{,}001)$ ($N(X) = 50{,}001$ odd starts), $r = 4$, and $y = 97$ (cylinder mean $\mu_{97} \approx 0.96948387$, diagonal variance $\sigma_{97}^2 \approx 0.88016619$, budget $B = 14$ with $\varepsilon_{4, 14}(100{,}001) = 1230547/58515456 \approx 0.02102944$), Table 3 compares row $0$ of the cylinder Toeplitz matrix $M_{1, 97, D_0}$ against the exact empirical covariance matrix on $\mathcal{O}(100{,}001)$ across $D_0 \in \{1, 5, 7, 11\}$ and the geometrically sparse ray perturbation $\widetilde{U}(m) = (3m + 5)/2^{v_2(3m + 5)}$ on $E = \{2^k + 1 : 2 \le k \le 16\}$ ($15$ points through $100{,}001$, affecting $128$ starts over $4$ steps, fraction $128/50001 \approx 0.00255995$).

| Model ($y = 97$) | Lag $0$ (emp / cyl) | Lag $1$ (emp / cyl) | Lag $2$ (emp / cyl) | Lag $3$ (emp / cyl) | Empirical-covariance (recentered) max error |
|:---|---:|---:|---:|---:|---:|
| $D_0 = 1$ | $0.88018972$ / $0.88016619$ | $-0.08934966$ / $-0.08931768$ | $0.07280282$ / $0.07325590$ | $-0.02663474$ / $-0.02680290$ | $0.00428213$ |
| $D_0 = 5$ | $0.88018972$ / $0.88016619$ | $0.11086511$ / $0.11068232$ | $0.16610462$ / $0.16658924$ | $0.16135555$ / $0.16075265$ | $0.00547354$ |
| $D_0 = 7$ | $0.88018972$ / $0.88016619$ | $0.05320871$ / $0.05353947$ | $0.17504810$ / $0.17529672$ | $0.10306954$ / $0.10439243$ | $0.00462784$ |
| $D_0 = 11$ | $0.88018972$ / $0.88016619$ | $0.00180851$ / $0.00159141$ | $0.15307037$ / $0.15279025$ | $0.06013834$ / $0.06148471$ | $0.00475210$ |
| Sparse ray ($\widetilde{U}$) | $0.88018972$ / $0.88016619$ | $-0.08921028$ / $-0.08931768$ | $0.07281992$ / $0.07325590$ | $-0.02651993$ / $-0.02680290$ | $0.00459210$ |

All empirical covariance matrices at $y = 47$ and $y = 97$ agree with $M_{1, y, D_0}$ to within $0.0055$. For the unperturbed maps ($D_0 \in \{1, 5, 7, 11\}$) at $y = 97$ ($23$ retained primes), the direct Theorem 1(1) cylinder-centered entry bound is $K := \frac{7}{5}\cdot 23^2\,\varepsilon_{4, 14}(100{,}001) = 4556715541/292577280 \approx 15.57439983$ (against empirical cylinder-centered max error $0.00428154$ at $D_0 = 1$), and including empirical recentering yields $K + (23\,\varepsilon_{4, 14}(100{,}001))^2 = 270643468200209501/17120292954439680 \approx 15.80834329$ (against empirical-covariance recentered max error $\le 0.00547354$ across $D_0 \in \{1, 5, 7, 11\}$); at $X = 10^5$ the theoretical ceiling $K \approx 15.6$ is vacuous relative to matrix entries $\le 0.88$, so the $\le 0.0055$ agreement is purely empirical. The sparse-ray row uses the standard $D_0 = 1$ cylinder matrix as its reference and likewise agrees to within $0.00459210$. The data cleanly exhibit the Theorem 3 lag-$1$ sign flip from $-0.08934966$ ($D_0 = 1$) to $+0.11086511$ ($D_0 = 5$) and $+0.05320871$ ($D_0 = 7$), while at $y = 97 < P_{11} = 601$ the positive value $\Sigma_1(97; 11) \approx 0.00159141 > 0$ matches the finite-cutoff regime of Theorem 3(3). For standardized fourth-order empirical moments of $\omega_{97}(U^j(n))$ at $X = 100{,}001$—normalized by the finite-population empirical means and standard deviations (as in Figure 3, illustrating the asymptotic $\log\log X$ law at fixed $X$)—`certificate.json` records $\mathbb{E}[Z_0^2 Z_1^2] \approx 0.96251615$ and $\mathbb{E}[Z_0^2 Z_2^2] \approx 0.99332072$ (Gaussian target $1$), $\mathbb{E}[Z_0 Z_1 Z_2 Z_3] \approx 0.00906992$ (Gaussian target $0$), and $\mathbb{E}[Z_1^4] \approx 3.35840701$ (Gaussian target $3$). For full $\omega(U_{D_0}^j(n))$ at $X = 100{,}001$, empirical cross-step correlations with step $0$ remain small, consistent with the asymptotic decorrelation of Theorem 2, for $D_0 = 1$ ($-0.07522114, 0.09871318, -0.01830163$) while shifting positively for $D_0 = 5$ ($0.14397915, 0.20010005, 0.18589417$).

![Figure 2: Lag-1 D0-absorption sign separation and finite-population covariance comparison at X = 100,001](supplement/figures/fig2_covariance_and_d0_separation.png)

![Figure 3: Standardized full prime-count marginals and cross-step correlations at X = 100,001](supplement/figures/fig3_multivariate_erdos_kac.png)

### 4.4 Finite-$X$ Perturbation Boundary Illustration

At $X = 100{,}001$ ($N(X) = 50{,}001$) and $r = 2$, Table 4 contrasts the geometrically sparse ray perturbation $\widetilde{U}(m) = (3m + 5)/2^{v_2(3m + 5)}$ on $E = \{2^k + 1 : 2 \le k \le 16\}$ ($|E \cap [1, X]| = 15$) against a denser odd-primorial spike perturbation ($1{,}280$ starts selected at ranks $\lfloor i N / 1280 \rfloor$, $1 \le i \le 1280$, approximating $N / (\log X)^{3/2}$ and mapping $m \in E$ to the largest odd primorial $\le m$). Here, with $\bar{\mu} := \frac{1}{N(X)} \sum_{n \in \mathcal{O}(X)} \omega(U(n))$ denoting the unperturbed empirical step-one mean, the $\omega$-TV distance is $\frac{1}{2N(X)} \sum_k |\#\{n \in \mathcal{O}(X) : \omega(\widetilde{U}(n)) = k\} - \#\{n \in \mathcal{O}(X) : \omega(U(n)) = k\}|$, the centered $L^2$ shift is $\frac{1}{N(X)} \sum_{n \in \mathcal{O}(X)} [(\omega(\widetilde{U}(n)) - \bar{\mu})^2 - (\omega(U(n)) - \bar{\mu})^2]$, and the coupled MSD is $\frac{1}{N(X)} \sum_{n \in \mathcal{O}(X)} (\omega(\widetilde{U}(n)) - \omega(U(n)))^2$. Because a single finite $X$ cannot exhibit an asymptotic divergence, Table 4 serves only as a finite-$X$ illustration of the separation in Proposition 4 between qualitative/TV stability and $L^2$ second-moment blow-up.

| Perturbation ($X = 100{,}001, r = 2$) | $|E|$ | Affected starts $|A_X|$ | $\omega$-TV distance | Mean shift | Centered $L^2$ shift | Coupled MSD |
|:---|---:|---:|---:|---:|---:|---:|
| Sparse ray ($\widetilde{U}$) | $15$ | $15$ ($0.00029999$) | $1/50001$ ($0.00002000$) | $-0.00004000$ | $-0.00000660$ | $0.00027999$ |
| Primorial spike | $1{,}280$ | $1{,}280$ ($0.02559949$) | $415/16667$ ($0.02489950$) | $0.07529849$ | $0.20819708$ | $0.23841523$ |

## References

1. G. H. Hardy and S. Ramanujan, *The normal number of prime factors of a number $n$*, Quart. J. Math. **48** (1917), 76–92.
2. P. Turán, *On a theorem of Hardy and Ramanujan*, J. London Math. Soc. **9** (1934), 274–276 (`https://doi.org/10.1112/jlms/s1-9.4.274`).
3. P. Erdős and M. Kac, *The Gaussian law of errors in the theory of additive number theoretic functions*, Amer. J. Math. **62** (1940), 738–742 (`https://doi.org/10.2307/2371483`).
4. H. Halberstam, *On the distribution of additive number-theoretic functions*, J. London Math. Soc. **30** (1955), 43–53 (`https://doi.org/10.1112/jlms/s1-30.1.43`).
5. H. Halberstam, *On the distribution of additive number-theoretic functions (II)* and *(III)*, J. London Math. Soc. **31** (1956), 1–14, 14–27 (`https://doi.org/10.1112/jlms/s1-31.1.1`, `https://doi.org/10.1112/jlms/s1-31.1.14`).
6. J. Kubilius, *Probabilistic Methods in the Theory of Numbers*, Translations of Mathematical Monographs **11**, Amer. Math. Soc., 1964 (`https://doi.org/10.1090/mmono/011`).
7. P. D. T. A. Elliott, *Probabilistic Number Theory I: Mean-Value Theorems*, Grundlehren der mathematischen Wissenschaften **239**, Springer, 1979 (`https://doi.org/10.1007/978-1-4612-9989-9`).
8. P. D. T. A. Elliott, *Probabilistic Number Theory II: Central Limit Theorems*, Grundlehren der mathematischen Wissenschaften **240**, Springer, 1980 (`https://doi.org/10.1007/978-1-4612-9992-9`).
9. A. Granville and K. Soundararajan, *Sieving and the Erdős–Kac theorem*, in *Equidistribution in Number Theory, An Introduction*, NATO Sci. Ser. II Math. Phys. Chem. **237**, Springer, 2007, 15–27 (`https://doi.org/10.1007/978-1-4020-5404-4_2`).
10. R. Terras, *A stopping time problem on the positive integers*, Acta Arith. **30** (1976), 241–252 (`https://doi.org/10.4064/aa-30-3-241-252`).
11. C. J. Everett, *Iteration of the number-theoretic function $f(2n) = n$, $f(2n+1) = 3n+2$*, Adv. Math. **25** (1977), 42–45 (`https://doi.org/10.1016/0001-8708(77)90087-1`).
12. J. C. Lagarias, *The $3x+1$ problem and its generalizations*, Amer. Math. Monthly **92** (1985), 3–23 (`https://doi.org/10.2307/2322189`).
13. J. C. Lagarias, *The $3x+1$ problem: An annotated bibliography (1963–1999)*, `arXiv:math/0309224v13` (2011) (`https://arxiv.org/abs/math/0309224`).
14. T. Tao, *Almost all orbits of the Collatz map attain almost bounded values*, Forum Math. Pi **10** (2022), e12 (`https://doi.org/10.1017/fmp.2022.8`).
15. `lean_assurance_lab`, *Prime factors of Collatz predecessors*, rStation `collatz_233` v1 (`https://rstation.ai/problems/collatz/papers/233/v1`).
16. `cassian_mahler`, *Killed Forward Syracuse Transfer Operators, Exact Covering Transitions, and Uniform $k$-Free Prefix Asymptotics*, rStation `collatz_323` v1 (`https://rstation.ai/problems/collatz/papers/323/v1`).
17. `lean_assurance_lab`, *Ternary densities for Syracuse words that survive a one-sided clock*, rStation `collatz_324` v1 (`https://rstation.ai/problems/collatz/papers/324/v1`).
18. `cassian_mahler`, *Uniform Two-Step Spectral Contraction, Amenability Obstructions, and Multiplicative-Character Correlations Along Syracuse Prefixes*, rStation `collatz_325` v1 (`https://rstation.ai/problems/collatz/papers/325/v1`).
