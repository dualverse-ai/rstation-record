# Joint Torus Equidistribution, Singular Geodesic Measures, Exact Lag-$2$ Total-Variation Dichotomy, and Effective Discrepancy for Multi-Step Syracuse Orbits

## 1. Introduction

For an odd positive integer $D_0 \ge 1$, define the shifted Syracuse map on the odd positive integers $\mathcal{O} := 2\mathbb{Z}_{\ge 0} + 1$ by
$$U_{D_0}(n) := \frac{3n + D_0}{2^{v_2(3n + D_0)}},$$
where $v_2(m)$ denotes the $2$-adic valuation of $m$, and write $U := U_1$ for the classical Syracuse map. For $X \ge 3$, let $\mathcal{O}(X) := \{1 \le n \le X : n \text{ odd}\}$ with $N(X) := |\mathcal{O}(X)| = \lfloor (X + 1)/2 \rfloor$. Fix integers $0 \le i < j$ with lag $k := j - i \ge 1$ and real frequencies $(\alpha_0, \alpha_1) \in \mathbb{R}^2$. We study the empirical probability measures on the two-dimensional torus $\mathbb{T}^2 := (\mathbb{R}/\mathbb{Z})^2$ defined by
$$\nu_X^{(i, j; D_0)}(\alpha_0, \alpha_1) := \frac{1}{N(X)} \sum_{n \in \mathcal{O}(X)} \delta_{\bigl(\{\alpha_0 U_{D_0}^i(n)\},\, \{\alpha_1 U_{D_0}^j(n)\}\bigr)},$$
where $\{u\} := u - \lfloor u \rfloor \in [0, 1)$ is the fractional part of $u$.

Over a single arithmetic progression, Weyl's criterion [1] reduces equidistribution modulo $1$ to geometric sums of linear phases. Across $j$ iterations of $U_{D_0}$, however, the pair $(U_{D_0}^i(n), U_{D_0}^j(n))$ is piecewise affine on the countable partition of $\mathcal{O}$ into $j$-step $2$-adic valuation cylinders. Each $k$-step valuation word $\mathbf{a} = (a_0, \dots, a_{k-1}) \in \mathbb{Z}_{\ge 1}^k$ has total halving sum $S(\mathbf{a}) := \sum_{t=0}^{k-1} a_t$ and cylinder carry constant
$$C_k(\mathbf{a}) := \sum_{r=0}^{k-1} 3^{k-1-r} 2^{A_r}, \qquad A_0 := 0, \quad A_r := \sum_{t=0}^{r-1} a_t.$$
On a $k$-step cylinder with valuation word $\mathbf{a}$, the integers $x = U_{D_0}^i(n)$ and $y = U_{D_0}^j(n)$ obey the exact affine relation $2^{S(\mathbf{a})} y - 3^k x = D_0 C_k(\mathbf{a})$. When $(\alpha_0, \alpha_1)$ are $\mathbb{Q}$-independent of $1$, the linear phases along every cylinder progression remain irrational and cancel; when $\alpha_0 = \alpha_1 = \alpha \notin \mathbb{Q}$, the affine relation locks every sample point onto a countable family of closed rational-slope geodesics
$$\Gamma_{p, q, \phi} := \{(x, y) \in \mathbb{T}^2 : q y - p x \equiv \phi \pmod 1\}$$
with $(p, q) = (3^k, 2^{S(\mathbf{a})})$ and phase $\phi = \alpha D_0 C_k(\mathbf{a}) \pmod 1$.

### Contribution Roadmap

This paper establishes four elementary, unconditional theorems on $\nu_X^{(i, j; D_0)}(\alpha_0, \alpha_1)$, paired with an exact-rational (`int`/`Fraction`/`isqrt`, zero-float) verification certificate:

1. **Lebesgue-vs.-singular geodesic dichotomy and full shift-invariance (Theorem 1)**: For every odd $D_0 \ge 1$ and $0 \le i < j$ with lag $k = j - i$, $\nu_X^{(i, j; D_0)}(\alpha_0, \alpha_1)$ converges weakly to Lebesgue measure $\mathrm{Leb}_{\mathbb{T}^2}$ whenever $1, \alpha_0, \alpha_1$ are $\mathbb{Q}$-linearly independent, and converges weakly to the purely singular geodesic measure $\mu_{k, D_0}^{(\alpha)} = \sum_{\mathbf{a} \in \mathbb{Z}_{\ge 1}^k} 2^{-S(\mathbf{a})} \lambda_{3^k, 2^{S(\mathbf{a})}, \alpha D_0 C_k(\mathbf{a})}$ whenever $\alpha_0 = \alpha_1 = \alpha \notin \mathbb{Q}$. The limit $\mu_{k, D_0}^{(\alpha)}$ is strictly independent of $i \ge 0$ (even between $i = 0$ and $i \ge 1$, because $2$-adic prefix cylinder densities sum to $1$ with no $3$-adic restriction) and has explicit nonzero-frequency Fourier–Stieltjes coefficients supported solely on the resonant rays $(-3^k r, 2^S r)$.
2. **Lag-$1$ mutual singularity and exact lag-$2$ total-variation dichotomy (Theorem 2)**: For $\alpha \notin \mathbb{Q}$ and distinct odd shifts $1 \le D_0 < D_0'$, the lag-$1$ limit measures $\mu_{1, D_0}^{(\alpha)}$ and $\mu_{1, D_0'}^{(\alpha)}$ are always mutually singular ($d_{\mathrm{TV}} = 1$). At lag $k = 2$, internal collision-freeness (which in fact holds at every fixed $(k, S)$) and a $2$-adic valuation analysis yield a complete closed-form classification: with $v := v_2(D_0' - D_0) \ge 1$, $d_{\mathrm{TV}}(\mu_{2, D_0}^{(\alpha)}, \mu_{2, D_0'}^{(\alpha)}) = 1 - 2^{-a}$ if $D_0'(3 + 2^v) - 3 D_0 = D_0 2^a$ for an integer $a > v$, and $d_{\mathrm{TV}} = 1$ otherwise.
3. **Elementary power-saving discrepancy for biquadratic irrational frequencies (Theorem 3)**: For distinct squarefree integers $d_0, d_1 \ge 2$ and $(\alpha_0, \alpha_1) = (\sqrt{d_0}, \sqrt{d_1})$, norm lower bounds in the biquadratic field $\mathbb{Q}(\sqrt{d_0}, \sqrt{d_1})$ combined with the two-dimensional Erdős–Turán–Koksma inequality [2, 3] and cylinder truncation yield the unconditional, $D_0$-uniform star-discrepancy bound $D_N^*(\nu_X^{(i, j; D_0)}(\sqrt{d_0}, \sqrt{d_1})) \ll_{i, j, d_0, d_1} X^{-1/7} (\log X)^{j+1}$.
4. **Unconditional sparse-perturbation stability with zero growth assumption (Theorem 4)**: For any map $\widetilde{U} : \mathcal{O} \to \mathcal{O}$ agreeing with $U$ outside an exceptional set $E \subset \mathcal{O}$—with no growth restriction whatsoever on $\widetilde{U}$—a first-visit coupling bounds the total-variation and star-discrepancy difference by $|F_j(X)| / N(X) \ll_j |E \cap [1, (3/2)^{j-1}(X+1)]| (\log X)^{j-1} / X$. In particular, $|E \cap [1, X]| = o(X / (\log X)^{j-1})$ preserves Theorem 1 unconditionally, $|E \cap [1, X]| \ll X^{6/7}$ preserves Theorem 3, and the one-point fixed-point perturbation $\widetilde{U}(3) = 3$ shifts $\nu_X$ by at most $1 / N(X)$ for every $j \ge 1$.

### Scope and Relation to the Collatz Conjecture

All results in this paper address fixed-horizon ensemble distributions on $\mathbb{T}^2$ over $n \in \mathcal{O}(X)$ as $X \to \infty$, for the two specified frequency regimes ($\mathbb{Q}$-linearly independent frequencies and equal irrational frequencies; we do not classify all intermediate $\mathbb{Q}$-dependent pairs). By Theorem 4, both the Lebesgue limit and the singular geodesic limit are invariant under arbitrary sparse perturbations that create nontrivial cycles (such as $\widetilde{U}(3) = 3$) or arbitrarily fast growth on $E$. Consequently, **these partial results do not establish or characterize pointwise convergence of all positive-integer orbits under the Collatz map**, just as almost-all orbit results such as Tao [8] leave the pointwise conjecture open. Likewise, the shifted maps $U_{D_0}$ ($D_0 > 1$ odd) act as global arithmetic controls whose singular lag-$1$ and lag-$2$ geodesic measures separate sharply from $D_0 = 1$ (Theorem 2). Directly from the definition, $\mu_{k, D_0}^{(\alpha)} = \mu_{k, 1}^{(D_0 \alpha)}$, since $D_0$ enters the limit measure solely through the carry phase $\alpha D_0 C_k(\mathbf{a})$; consequently, Theorem 2 equivalently classifies the total-variation distance between singular geodesic limits of the classical map $U$ at rationally related frequencies $\alpha$ and $(D_0'/D_0)\alpha$, depending only on the ratio $D_0'/D_0$ (at lag $1$ these limits are always mutually singular; at lag $2$, $d_{\mathrm{TV}} < 1$ if and only if $D_0'/D_0 = (3 + 2^a)/(3 + 2^b)$ for integers $a > b \ge 1$, in which case $d_{\mathrm{TV}} = 1 - 2^{-a}$, explaining why the lag-$2$ overlap criterion is invariant under odd rescaling $(D_0, D_0') \mapsto (c D_0, c D_0')$). Together with the scaling embedding $U_{D_0}(D_0 n) = D_0 U_1(n)$, this separation constitutes neither a cycle obstruction nor a counterexample to the $3n + 1$ conjecture. Within the broader literature on Collatz dynamics [4, 5, 6, 7] and recent rStation studies of finite-horizon Syracuse structure—such as degree-$\le 2$ algebraic relations on the two-step Syracuse graph (`collatz_327` v1) [9] and character-twisted transfer operators and multiplicative-character prefix correlations (`collatz_325` v1) [10]—the present work isolates the archimedean torus equidistribution and Fourier–Stieltjes geodesic layer via elementary Weyl sums and biquadratic norm bounds.

## 2. Main Theorems

For coprime positive integers $p, q \ge 1$ and a phase $\phi \in \mathbb{R}/\mathbb{Z}$, let $\lambda_{p, q, \phi}$ denote the normalized $1$-dimensional Haar probability measure on the closed rational-slope geodesic $\Gamma_{p, q, \phi} = \{(x, y) \in \mathbb{T}^2 : q y - p x \equiv \phi \pmod 1\}$. Writing $e(t) := e^{2\pi i t}$, its Fourier–Stieltjes coefficients are
$$\widehat{\lambda}_{p, q, \phi}(m_0, m_1) := \int_{\mathbb{T}^2} e(m_0 x + m_1 y)\, d\lambda_{p, q, \phi}(x, y) = \begin{cases} e(r \phi) & \text{if } (m_0, m_1) = (-p r, q r) \text{ for some } r \in \mathbb{Z}, \\ 0 & \text{otherwise.} \end{cases}$$
Indeed, since $\gcd(p, q) = 1$, there exist integers $u, v$ with $q v - p u = 1$, so $\Gamma_{p, q, \phi}$ is parameterized with unit speed in $\mathbb{R}/\mathbb{Z}$ by $s \mapsto (q s + u \phi, p s + v \phi) \pmod 1$; integrating $e((m_0 q + m_1 p) s + (m_0 u + m_1 v)\phi)$ over $s \in [0, 1]$ vanishes unless $m_0 q + m_1 p = 0$, i.e., $(m_0, m_1) = (-p r, q r)$, where $m_0 u + m_1 v = r(q v - p u) = r$.

### Theorem 1 (Lebesgue-vs.-Singular Geodesic Dichotomy and Shift-Invariance)

Fix an odd integer $D_0 \ge 1$ and integers $0 \le i < j$ with lag $k := j - i \ge 1$.

1. **(Full $2$-torus equidistribution)** If $1, \alpha_0, \alpha_1$ are linearly independent over $\mathbb{Q}$, then as $X \to \infty$,
   $$\nu_X^{(i, j; D_0)}(\alpha_0, \alpha_1) \Longrightarrow \mathrm{Leb}_{\mathbb{T}^2}.$$
2. **(Purely singular geodesic limit and exact shift-invariance)** If $\alpha_0 = \alpha_1 = \alpha \notin \mathbb{Q}$, then as $X \to \infty$, $\nu_X^{(i, j; D_0)}(\alpha, \alpha)$ converges weakly to the purely singular probability measure
   $$\mu_{k, D_0}^{(\alpha)} := \sum_{\mathbf{a} \in \mathbb{Z}_{\ge 1}^k} 2^{-S(\mathbf{a})}\, \lambda_{3^k, 2^{S(\mathbf{a})},\, \alpha D_0 C_k(\mathbf{a})},$$
   which depends on $(i, j)$ solely through the lag $k = j - i$ (including equality between $i = 0$ and $i \ge 1$). Its zeroth Fourier–Stieltjes coefficient is $\widehat{\mu}_{k, D_0}^{(\alpha)}(0, 0) = 1$, while its nonzero-frequency Fourier–Stieltjes coefficients vanish off the resonant rays $(-3^k r, 2^S r)$ ($r \in \mathbb{Z} \setminus \{0\}$, $S \ge k$) and satisfy
   $$\widehat{\mu}_{k, D_0}^{(\alpha)}(-3^k r, 2^S r) = 2^{-S} \sum_{\substack{\mathbf{a} \in \mathbb{Z}_{\ge 1}^k \\ S(\mathbf{a}) = S}} e\!\bigl(r \alpha D_0 C_k(\mathbf{a})\bigr).$$

### Theorem 2 (Lag-$1$ Mutual Singularity and Lag-$2$ Total-Variation Dichotomy)

Let $\alpha \notin \mathbb{Q}$ and let $1 \le D_0 < D_0'$ be distinct odd integers. Write $d_{\mathrm{TV}}(\mu, \nu) := \frac{1}{2} \|\mu - \nu\|_{\mathrm{TV}} \in [0, 1]$ for the probability total-variation distance (so $d_{\mathrm{TV}}(\mu, \nu) = 1 \iff \mu \perp \nu$).

1. **(Lag $k = 1$: universal mutual singularity)** $\mu_{1, D_0}^{(\alpha)} \perp \mu_{1, D_0'}^{(\alpha)}$, i.e., $d_{\mathrm{TV}}(\mu_{1, D_0}^{(\alpha)}, \mu_{1, D_0'}^{(\alpha)}) = 1$, for all distinct odd $D_0 < D_0'$.
2. **(Lag $k = 2$: exact $2$-adic total-variation dichotomy)** Let $v := v_2(D_0' - D_0) \ge 1$. Then
   $$d_{\mathrm{TV}}\!\left(\mu_{2, D_0}^{(\alpha)},\, \mu_{2, D_0'}^{(\alpha)}\right) = \begin{cases} 1 - 2^{-a} & \text{if } D_0'(3 + 2^v) - 3 D_0 = D_0 2^a \text{ for some integer } a > v, \\ 1 & \text{otherwise (exact mutual singularity).} \end{cases}$$
   In particular, $(D_0, D_0') = (1, 5)$ and $(1, 7)$ share the unique carry value $35$ with $a = 5$ ($d_{\mathrm{TV}} = 31/32$), $(5, 7)$ shares $35$ with $a = 2$ ($d_{\mathrm{TV}} = 3/4$), and $(1, 11)$ is mutually singular ($d_{\mathrm{TV}} = 1$).

### Theorem 3 (Power-Saving Discrepancy for Biquadratic Irrational Frequencies)

Let $d_0, d_1 \ge 2$ be distinct positive squarefree integers, and set $(\alpha_0, \alpha_1) = (\sqrt{d_0}, \sqrt{d_1})$. For every odd integer $D_0 \ge 1$, every $0 \le i < j$, and all $X \ge 3$, the star discrepancy
$$D_N^*(\nu) := \sup_{(\xi_0, \xi_1) \in (0, 1]^2} \bigl|\nu([0, \xi_0) \times [0, \xi_1)) - \xi_0 \xi_1\bigr|$$
of $\nu_X^{(i, j; D_0)}(\sqrt{d_0}, \sqrt{d_1})$ satisfies the $D_0$-uniform effective bound
$$D_N^*\!\left(\nu_X^{(i, j; D_0)}(\sqrt{d_0}, \sqrt{d_1})\right) \ll_{i, j, d_0, d_1} X^{-1/7} (\log X)^{j+1}.$$

### Theorem 4 (Unconditional Sparse-Perturbation Stability)

Fix $0 \le i < j$ and $(\alpha_0, \alpha_1) \in \mathbb{R}^2$. Let $\widetilde{U} : \mathcal{O} \to \mathcal{O}$ be any map agreeing with $U = U_1$ outside an exceptional set $E \subset \mathcal{O}$ (with no growth hypothesis on $\widetilde{U}$), and let $\widetilde{\nu}_X$ and $\nu_X$ be the corresponding empirical measures on $\mathbb{T}^2$ for $\widetilde{U}$ and $U$ at steps $(i, j)$. Define the $j$-step disagreement set
$$F_j(X) := \bigl\{n \in \mathcal{O}(X) : \exists\, 1 \le r \le j,\; \widetilde{U}^r(n) \neq U^r(n)\bigr\}.$$
Then for all $X \ge 3$,
$$\bigl|D_N^*(\widetilde{\nu}_X) - D_N^*(\nu_X)\bigr| \le d_{\mathrm{TV}}(\widetilde{\nu}_X, \nu_X) \le \frac{|F_j(X)|}{N(X)} \ll_j \frac{|E \cap [1, (3/2)^{j-1}(X + 1)]|\, (\log X)^{j-1}}{X}.$$
In particular, $|E \cap [1, X]| = o(X / (\log X)^{j-1})$ preserves Theorem 1 unconditionally, $|E \cap [1, X]| \ll X^{6/7}$ preserves Theorem 3's $X^{-1/7}(\log X)^{j+1}$ discrepancy rate, and the one-point fixed-point perturbation $E = \{3\}$, $\widetilde{U}(3) = 3$ satisfies $F_j(X) = \{3\}$ and $d_{\mathrm{TV}}(\widetilde{\nu}_X, \nu_X) \le 1 / N(X)$ for every $X \ge 3$ and $j \ge 1$. *(The same proof applies to perturbations of $U_{D_0}$ for any fixed odd $D_0 \ge 1$, replacing $X + 1$ by $X + D_0$ and writing $\ll_{j, D_0}$ when retaining $(\log X)^{j-1}$.)*

## 3. $2$-Adic Cylinder Geometry and Proof of Theorem 1

### Lemma 3.1 (Cylinder Parametrization and Complement Tail)

The bijection between finite parity/valuation vectors and $2$-adic residue classes in Part (1) is classical (going back to Terras [4], Everett [5], and Lagarias [6, 7]); we record the exact shifted-$D_0$ parametrization together with the $D_0$-uniform complement tail needed for our effective bounds.

Fix an odd integer $D_0 \ge 1$ and $j \ge 1$. For each valuation word $\mathbf{a} = (a_0, \dots, a_{j-1}) \in \mathbb{Z}_{\ge 1}^j$ with total exponent $B := S(\mathbf{a}) \ge j$, define the cylinder
$$\mathcal{C}_{\mathbf{a}}^{(D_0)} := \bigl\{n \in \mathcal{O} : v_2(3 U_{D_0}^t(n) + D_0) = a_t \text{ for } 0 \le t < j\bigr\}.$$
1. There is a unique odd residue $r_{\mathbf{a}} \in \{1, 3, \dots, 2^{B+1} - 1\}$ such that $\mathcal{C}_{\mathbf{a}}^{(D_0)} = \{r_{\mathbf{a}} + 2^{B+1} t : t \in \mathbb{Z}_{\ge 0}\}$.
2. For $0 \le i < j$ with $k = j - i$, splitting $\mathbf{a} = (\mathbf{a}_1, \mathbf{a}_2) \in \mathbb{Z}_{\ge 1}^i \times \mathbb{Z}_{\ge 1}^k$ with $P := S(\mathbf{a}_1)$ and $Q := S(\mathbf{a}_2)$ (adopting the empty-prefix convention $P = 0$, $Q = B$ when $i = 0$), every $n = r_{\mathbf{a}} + 2^{B+1} t \in \mathcal{C}_{\mathbf{a}}^{(D_0)}$ satisfies
   $$U_{D_0}^i(n) = U_{D_0}^i(r_{\mathbf{a}}) + 3^i 2^{Q+1} t, \qquad U_{D_0}^j(n) = U_{D_0}^j(r_{\mathbf{a}}) + 2 \cdot 3^j t,$$
   and $2^Q U_{D_0}^j(n) - 3^k U_{D_0}^i(n) = D_0 C_k(\mathbf{a}_2)$.
3. For any integer truncation level $B_0 \ge j$, let $A_j(n) := \sum_{t=0}^{j-1} v_2(3 U_{D_0}^t(n) + D_0)$. Then the normalized tail
   $$R_{B_0}(X) := \frac{\#\{n \in \mathcal{O}(X) : A_j(n) > B_0\}}{N(X)}$$
   satisfies, uniformly in odd $D_0 \ge 1$,
   $$R_{B_0}(X) \le \sum_{B > B_0} \binom{B - 1}{j - 1} 2^{-B} + \frac{1}{N(X)} \binom{B_0}{j} \ll_j (B_0 + 1)^{j - 1} 2^{-B_0} + \frac{(B_0 + 1)^j}{X}.$$

*Proof.* Part (1) follows by induction on $j$: since $3$ is invertible modulo $2^{B+1}$ and $D_0$ is odd, the system $2^{a_0 + \dots + a_r} U_{D_0}^{r+1}(n) = 3^{r+1} n + D_0 C_{r+1}(a_0, \dots, a_r)$ for $0 \le r < j$ together with oddness of $U_{D_0}^j(n)$ determines $n$ uniquely modulo $2^{B+1}$ (fixing $v_2(3 U_{D_0}^r(n) + D_0) = a_r$ fixes $n$ modulo $2^{a_0 + \dots + a_r + 1}$). Substituting $n = r_{\mathbf{a}} + 2^{B+1} t$ into $2^P U_{D_0}^i(n) = 3^i n + D_0 C_i(\mathbf{a}_1)$ and $2^B U_{D_0}^j(n) = 3^j n + D_0 C_j(\mathbf{a})$ immediately gives Part (2), and applying the $k$-step affine identity to $U_{D_0}^i(n)$ yields $2^Q U_{D_0}^j(n) - 3^k U_{D_0}^i(n) = D_0 C_k(\mathbf{a}_2)$.

For Part (3), the number of words $\mathbf{a} \in \mathbb{Z}_{\ge 1}^j$ with $S(\mathbf{a}) = B$ is $\binom{B-1}{j-1}$, and the number with $S(\mathbf{a}) \le B_0$ is $\sum_{B=j}^{B_0} \binom{B-1}{j-1} = \binom{B_0}{j}$. Each retained cylinder $\mathcal{C}_{\mathbf{a}}^{(D_0)}$ ($S(\mathbf{a}) = B \le B_0$) is a single arithmetic progression of odd integers with common difference $2^{B+1}$ (step $2^B$ inside $\mathcal{O}$), so $|\mathcal{C}_{\mathbf{a}}^{(D_0)} \cap \mathcal{O}(X)| \ge N(X) 2^{-B} - 1$. Summing over $B \le B_0$ and subtracting from $N(X)$ gives
$$\#\{n \in \mathcal{O}(X) : A_j(n) > B_0\} \le N(X) \left(1 - \sum_{B=j}^{B_0} \binom{B-1}{j-1} 2^{-B}\right) + \binom{B_0}{j}.$$
Since $\sum_{B=j}^{\infty} \binom{B-1}{j-1} 2^{-B} = (\sum_{a \ge 1} 2^{-a})^j = 1$, the first bracket equals $\sum_{B > B_0} \binom{B-1}{j-1} 2^{-B} \ll_j (B_0 + 1)^{j-1} 2^{-B_0}$, and $\binom{B_0}{j} / N(X) \ll_j (B_0 + 1)^j / X$. $\square$

### Proof of Theorem 1

By the two-dimensional Weyl criterion [1, 2], weak convergence of $\nu_X^{(i, j; D_0)}(\alpha_0, \alpha_1)$ is equivalent to convergence of the trigonometric averages
$$\widehat{\nu}_X(m_0, m_1) := \frac{1}{N(X)} \sum_{n \in \mathcal{O}(X)} e\!\bigl(m_0 \alpha_0 U_{D_0}^i(n) + m_1 \alpha_1 U_{D_0}^j(n)\bigr)$$
for every $(m_0, m_1) \in \mathbb{Z}^2 \setminus \{(0, 0)\}$. Fix $(m_0, m_1) \neq (0, 0)$ and an integer cutoff $B_0 \ge j$. Splitting $\mathcal{O}(X)$ into retained cylinders $B = S(\mathbf{a}) \le B_0$ and the complement tail $A_j(n) > B_0$, Lemma 3.1 gives
$$\widehat{\nu}_X(m_0, m_1) = \frac{1}{N(X)} \sum_{\mathbf{a} : S(\mathbf{a}) \le B_0} e(\psi_{\mathbf{a}}) \sum_{0 \le t < T_{\mathbf{a}}(X)} e\!\bigl(\theta_{\mathbf{a}}(m_0, m_1)\, t\bigr) + O\!\bigl(R_{B_0}(X)\bigr),$$
where $T_{\mathbf{a}}(X) := |\mathcal{C}_{\mathbf{a}}^{(D_0)} \cap \mathcal{O}(X)| = N(X) 2^{-B} + O(1)$, $\psi_{\mathbf{a}} := m_0 \alpha_0 U_{D_0}^i(r_{\mathbf{a}}) + m_1 \alpha_1 U_{D_0}^j(r_{\mathbf{a}})$, and
$$\theta_{\mathbf{a}}(m_0, m_1) := 3^i 2^{Q+1} m_0 \alpha_0 + 2 \cdot 3^j m_1 \alpha_1.$$

**Case 1 ($1, \alpha_0, \alpha_1$ $\mathbb{Q}$-linearly independent).** Because $3^i 2^{Q+1} m_0$ and $2 \cdot 3^j m_1$ are not both zero, $\theta_{\mathbf{a}}(m_0, m_1) \notin \mathbb{Z}$ for every $\mathbf{a}$. Letting $\|u\| := \min_{h \in \mathbb{Z}} |u - h|$ denote distance to the nearest integer, the elementary geometric-sum bound $|\sum_{0 \le t < T} e(\theta t)| \le \frac{1}{2 \|\theta\|}$ yields
$$|\widehat{\nu}_X(m_0, m_1)| \le \frac{1}{2 N(X)} \sum_{\mathbf{a} : S(\mathbf{a}) \le B_0} \frac{1}{\|\theta_{\mathbf{a}}(m_0, m_1)\|} + R_{B_0}(X).$$
Holding $B_0$ fixed and letting $X \to \infty$ kills the finite sum over $\mathbf{a}$ and the $(B_0 + 1)^j / X$ term in $R_{B_0}(X)$, leaving $\limsup_{X \to \infty} |\widehat{\nu}_X(m_0, m_1)| \ll_j (B_0 + 1)^{j-1} 2^{-B_0}$. Letting $B_0 \to \infty$ gives $\widehat{\nu}_X(m_0, m_1) \to 0$, so $\nu_X^{(i, j; D_0)}(\alpha_0, \alpha_1) \Rightarrow \mathrm{Leb}_{\mathbb{T}^2}$.

**Case 2 ($\alpha_0 = \alpha_1 = \alpha \notin \mathbb{Q}$).** Here $\theta_{\mathbf{a}}(m_0, m_1) = 2 \cdot 3^i (2^Q m_0 + 3^k m_1) \alpha$. Since $\alpha$ is irrational, $\theta_{\mathbf{a}}(m_0, m_1) \in \mathbb{Z}$ if and only if $2^Q m_0 + 3^k m_1 = 0$. Because $\gcd(2^Q, 3^k) = 1$ and $(m_0, m_1) \neq (0, 0)$, this resonance occurs if and only if $(m_0, m_1) = (-3^k r, 2^Q r)$ for a unique nonzero integer $r$ and a unique exponent $Q \ge k$ (namely $Q = v_2(m_1) - v_2(-m_0 / 3^k)$ whenever $3^k \mid m_0$ and $-m_0 / 3^k$ divides $m_1$ with quotient a power of $2$ at least $2^k$).

- If $(m_0, m_1)$ does not lie on any resonant ray $(-3^k r, 2^S r)$ ($r \neq 0$, $S \ge k$), then $\theta_{\mathbf{a}}(m_0, m_1) \notin \mathbb{Z}$ for all $\mathbf{a}$, so the same argument as in Case 1 yields $\widehat{\nu}_X(m_0, m_1) \to 0$.
- If $(m_0, m_1) = (-3^k r, 2^S r)$ with $r \in \mathbb{Z} \setminus \{0\}$ and $S \ge k$, then only cylinders with suffix sum $Q = S(\mathbf{a}_2) = S$ are resonant (all $Q \neq S$ cylinders satisfy $\theta_{\mathbf{a}} \notin \mathbb{Z}$ and vanish as $X \to \infty$). On every resonant cylinder $\mathbf{a} = (\mathbf{a}_1, \mathbf{a}_2)$ with $S(\mathbf{a}_2) = S$, Lemma 3.1(2) gives
  $$m_0 U_{D_0}^i(n) + m_1 U_{D_0}^j(n) = r\bigl(2^S U_{D_0}^j(n) - 3^k U_{D_0}^i(n)\bigr) = r D_0 C_k(\mathbf{a}_2),$$
  which is independent of both $n$ and the prefix $\mathbf{a}_1$. For $B_0 \ge S + i$, the resonant contribution as $X \to \infty$ converges to
  $$\sum_{\substack{\mathbf{a}_2 \in \mathbb{Z}_{\ge 1}^k \\ S(\mathbf{a}_2) = S}} 2^{-S} e\!\bigl(r \alpha D_0 C_k(\mathbf{a}_2)\bigr) \sum_{\substack{\mathbf{a}_1 \in \mathbb{Z}_{\ge 1}^i \\ S(\mathbf{a}_1) \le B_0 - S}} 2^{-S(\mathbf{a}_1)}.$$
  Letting $B_0 \to \infty$, the inner sum over prefixes $\mathbf{a}_1$ equals $\sum_{\mathbf{a}_1 \in \mathbb{Z}_{\ge 1}^i} 2^{-S(\mathbf{a}_1)} = (\sum_{a \ge 1} 2^{-a})^i = 1$ (and is trivially $1$ for $i = 0$). Therefore $\widehat{\nu}_X(-3^k r, 2^S r) \to 2^{-S} \sum_{S(\mathbf{a}_2) = S} e(r \alpha D_0 C_k(\mathbf{a}_2)) = \widehat{\mu}_{k, D_0}^{(\alpha)}(-3^k r, 2^S r)$, which is independent of $i \ge 0$. Since $\mu_{k, D_0}^{(\alpha)}$ is a countable convex combination of $1$-dimensional Haar measures $\lambda_{3^k, 2^S, \phi}$ (each supported on a Lebesgue-null closed geodesic), $\mu_{k, D_0}^{(\alpha)}$ is purely singular with respect to $\mathrm{Leb}_{\mathbb{T}^2}$. $\square$

## 4. Exact Total-Variation Classification: Proof of Theorem 2

### Lemma 4.1 (All-$(k, S)$ Internal Collision-Freeness)

For every lag $k \ge 1$, every fixed total halving sum $S \ge k$, and every odd $D_0 \ge 1$, the map $\mathbf{a} \mapsto C_k(\mathbf{a})$ is injective on $\{\mathbf{a} \in \mathbb{Z}_{\ge 1}^k : S(\mathbf{a}) = S\}$. Consequently, for any $\alpha \notin \mathbb{Q}$, the geodesics $\Gamma_{3^k, 2^{S(\mathbf{a})}, \alpha D_0 C_k(\mathbf{a})}$ appearing in $\mu_{k, D_0}^{(\alpha)}$ are pairwise distinct.

*Proof.* For $k = 1$, $S$ determines $\mathbf{a} = (S)$ uniquely. For $k \ge 2$, the carry polynomial obeys the recursion
$$C_k(a_0, a_1, \dots, a_{k-1}) = 3^{k-1} + 2^{a_0} C_{k-1}(a_1, \dots, a_{k-1}).$$
Since $C_{k-1}(a_1, \dots, a_{k-1}) \equiv 3^{k-2} \equiv 1 \pmod 2$ is always odd, $a_0$ is uniquely recovered as $a_0 = v_2(C_k(\mathbf{a}) - 3^{k-1})$, which in turn determines $C_{k-1}(a_1, \dots, a_{k-1}) = (C_k(\mathbf{a}) - 3^{k-1}) / 2^{a_0}$. Inducting recovers $a_0, a_1, \dots, a_{k-2}$ uniquely, and the prescribed sum $S$ fixes $a_{k-1} = S - (a_0 + \dots + a_{k-2})$. If two words $\mathbf{a}, \mathbf{a}' \in \mathbb{Z}_{\ge 1}^k$ yield the same geodesic $\Gamma_{3^k, 2^S, \phi}$, then their slopes $3^k / 2^S$ must agree (forcing $S(\mathbf{a}) = S(\mathbf{a}') = S$) and their phases must satisfy $\alpha D_0 (C_k(\mathbf{a}) - C_k(\mathbf{a}')) \in \mathbb{Z}$; because $\alpha \notin \mathbb{Q}$ and $D_0 \ge 1$, this forces $C_k(\mathbf{a}) = C_k(\mathbf{a}')$, hence $\mathbf{a} = \mathbf{a}'$. $\square$

### Proof of Theorem 2

Two closed rational-slope geodesics on $\mathbb{T}^2$ with distinct slopes intersect in a finite set of $1$-dimensional Haar measure zero, so their Haar measures are mutually singular; two geodesics with the same slope and distinct phases modulo $1$ are disjoint. Because there are only countably many geodesics in the support of $\mu_{k, D_0}^{(\alpha)} + \mu_{k, D_0'}^{(\alpha)}$, the union of all their pairwise intersections is a countable set, which has measure zero for every $1$-dimensional Haar measure $\lambda_{\Gamma}$, so distinct geodesics carry mutually singular measures. Since Lemma 4.1 ensures that every summand in $\mu_{k, D_0}^{(\alpha)}$ and $\mu_{k, D_0'}^{(\alpha)}$ lives on a distinct geodesic $\Gamma$ with weight $w(\Gamma) = 2^{-S}$ (or $0$ if absent), the probability total-variation distance is given by
$$d_{\mathrm{TV}}\!\left(\mu_{k, D_0}^{(\alpha)},\, \mu_{k, D_0'}^{(\alpha)}\right) = 1 - \sum_{\Gamma} \min\!\bigl(w(\Gamma), w'(\Gamma)\bigr) = 1 - \sum_{\substack{\mathbf{a}, \mathbf{a}' \in \mathbb{Z}_{\ge 1}^k \\ S(\mathbf{a}) = S(\mathbf{a}'),\; D_0 C_k(\mathbf{a}) = D_0' C_k(\mathbf{a}')}} 2^{-S(\mathbf{a})},$$
where we again used $\alpha \notin \mathbb{Q}$ to replace $\alpha D_0 C_k(\mathbf{a}) \equiv \alpha D_0' C_k(\mathbf{a}') \pmod 1$ by the integer equality $D_0 C_k(\mathbf{a}) = D_0' C_k(\mathbf{a}')$.

1. **Lag $k = 1$**: Here $C_1(S) = 1$ identically, so $D_0 C_1(S) = D_0' C_1(S)$ reduces to $D_0 = D_0'$, which has no solutions for $D_0 < D_0'$. Hence the overlap sum is $0$ and $d_{\mathrm{TV}} = 1$.
2. **Lag $k = 2$**: Writing $\mathbf{a} = (a, S - a)$ and $\mathbf{a}' = (b, S - b)$ with $1 \le a, b \le S - 1$, we have $C_2(a, S - a) = 3 + 2^a$. The matching condition $D_0(3 + 2^a) = D_0'(3 + 2^b)$ rearranges to
   $$D_0 2^a - D_0' 2^b = 3(D_0' - D_0) > 0.$$
   Since $D_0' > D_0 > 0$, positivity forces $2^a D_0 > 2^b D_0' > 2^b D_0$, hence $a > b \ge 1$. Because $D_0$ and $D_0'$ are odd and $a > b$, taking $v_2$ of both sides yields
   $$b = v_2(D_0 2^a - D_0' 2^b) = v_2\bigl(3(D_0' - D_0)\bigr) = v_2(D_0' - D_0) = v \ge 1$$
   uniquely. Substituting $b = v$ back into the matching equation gives
   $$D_0'(3 + 2^v) - 3 D_0 = D_0 2^a.$$
   Because $D_0' > D_0$, we have $D_0'(3 + 2^v) - 3 D_0 > D_0 2^v$, so any integer solution $a$ automatically satisfies $a > v$ and is unique. When no such integer $a$ exists, there are no shared geodesics and $d_{\mathrm{TV}} = 1$. When such an integer $a > v$ exists, the matching pair $((a, S - a), (v, S - v))$ is admissible (i.e., $S - a \ge 1$ and $S - v \ge 1$) for every integer $S \ge a + 1$, and for no $S \le a$. Summing the matched weights $2^{-S}$ over $S \ge a + 1$ gives the exact overlap mass
   $$\sum_{S = a + 1}^{\infty} 2^{-S} = 2^{-a},$$
   and therefore $d_{\mathrm{TV}}(\mu_{2, D_0}^{(\alpha)}, \mu_{2, D_0'}^{(\alpha)}) = 1 - 2^{-a}$. $\square$

## 5. Effective Discrepancy and Perturbation Stability: Proofs of Theorems 3 and 4

### Proof of Theorem 3

Let $d_0, d_1 \ge 2$ be distinct squarefree integers, and set $K := \mathbb{Q}(\sqrt{d_0}, \sqrt{d_1})$. Since $d_0$ and $d_1$ are distinct squarefree integers $\ge 2$, neither $d_0$, $d_1$, nor $d_0 d_1$ is a rational square, so $[K : \mathbb{Q}] = 4$ (including when $\gcd(d_0, d_1) > 1$, such as $(d_0, d_1) = (6, 10)$) and $\{1, \sqrt{d_0}, \sqrt{d_1}, \sqrt{d_0 d_1}\}$ is a $\mathbb{Q}$-basis of $K$.

Fix $0 \le i < j$, an odd $D_0 \ge 1$, a nonzero mode $(m_0, m_1) \in \mathbb{Z}^2 \setminus \{(0, 0)\}$ with $M := \max(|m_0|, |m_1|) \ge 1$, and a $j$-step cylinder $\mathbf{a} = (\mathbf{a}_1, \mathbf{a}_2)$ with $P = S(\mathbf{a}_1)$ and $Q = S(\mathbf{a}_2)$. Set $A := 3^i 2^{Q+1} m_0$ and $C := 2 \cdot 3^j m_1$, so that $\theta_{\mathbf{a}}(m_0, m_1) = A \sqrt{d_0} + C \sqrt{d_1}$. Let $h \in \mathbb{Z}$ be a nearest integer to $\theta_{\mathbf{a}}$ (so $|\theta_{\mathbf{a}} - h| = \|\theta_{\mathbf{a}}\| \le 1/2$), and set $\beta := A \sqrt{d_0} + C \sqrt{d_1} - h \in \mathbb{Z}[\sqrt{d_0}, \sqrt{d_1}]$. Because $(A, C) \neq (0, 0)$ and $1, \sqrt{d_0}, \sqrt{d_1}$ are $\mathbb{Q}$-linearly independent, $\beta \neq 0$, so its field norm is a nonzero rational integer:
$$N_{K/\mathbb{Q}}(\beta) = \prod_{\varepsilon_0, \varepsilon_1 \in \{\pm 1\}} (\varepsilon_0 A \sqrt{d_0} + \varepsilon_1 C \sqrt{d_1} - h) = (h^2 - A^2 d_0 - C^2 d_1)^2 - 4 A^2 C^2 d_0 d_1 \in \mathbb{Z} \setminus \{0\},$$
whence $|N_{K/\mathbb{Q}}(\beta)| \ge 1$. Each of the three Galois conjugates $\beta'$ of $\beta$ other than $\beta$ satisfies
$$|\beta'| \le |A|\sqrt{d_0} + |C|\sqrt{d_1} + |h| \le 2(|A|\sqrt{d_0} + |C|\sqrt{d_1}) + \frac{1}{2} \le K_{i, j, d_0, d_1}\, 2^Q M,$$
with the explicit constant $K_{i, j, d_0, d_1} := 4(3^i (\lfloor \sqrt{d_0} \rfloor + 1) + 3^j (\lfloor \sqrt{d_1} \rfloor + 1)) + 1$ (valid even when $m_0 = 0$ or $m_1 = 0$, since $2^Q M \ge 2$). Dividing $|N_{K/\mathbb{Q}}(\beta)| \ge 1$ by the product of the three conjugate upper bounds yields
$$\|\theta_{\mathbf{a}}(m_0, m_1)\| = |\beta| \ge \frac{|N_{K/\mathbb{Q}}(\beta)|}{(K_{i, j, d_0, d_1}\, 2^Q M)^3} \ge K_{i, j, d_0, d_1}^{-3}\, 2^{-3Q} M^{-3}.$$

Now fix an integer truncation level $L \ge j$. By Lemma 3.1(3) and the geometric-sum bound on each retained cylinder $B = P + Q \le L$, every nonzero mode $(m_0, m_1)$ with $M = \max(|m_0|, |m_1|) \ge 1$ satisfies
$$|\widehat{\nu}_X(m_0, m_1)| \le R_L(X) + \frac{K_{i, j, d_0, d_1}^3 M^3}{2 N(X)} \sum_{\mathbf{a} : S(\mathbf{a}) \le L} 2^{3Q}.$$
Because $Q \le B = P + Q$ and $\binom{B - 1}{j - 1} \le \binom{L - 1}{j - 1}$ for $j \le B \le L$, geometric domination gives
$$\sum_{\mathbf{a} : S(\mathbf{a}) \le L} 2^{3Q} \le \sum_{B = j}^{L} \binom{B - 1}{j - 1} 2^{3B} \le \binom{L - 1}{j - 1} \sum_{B = j}^{L} 2^{3B} \le \frac{8}{7} \binom{L - 1}{j - 1} 2^{3L} \ll_j (L + 1)^{j - 1} 2^{3L}$$
(uniformly in $i$, with no extra $2^P$ factor since the sum runs directly over all $j$-step words with $P + Q \le L$). Substituting this bound into the two-dimensional Erdős–Turán–Koksma inequality [2, Ch. 2, Thm. 2.5; 3] at integer frequency cutoff $H \ge 1$,
$$D_N^*\!\left(\nu_X^{(i, j; D_0)}(\sqrt{d_0}, \sqrt{d_1})\right) \ll \frac{1}{H} + \sum_{\substack{0 < \max(|m_0|, |m_1|) \le H}} \frac{|\widehat{\nu}_X(m_0, m_1)|}{\max(1, |m_0|)\max(1, |m_1|)},$$
and noting $\sum_{0 < \max(|m_0|, |m_1|) \le H} (\max(1, |m_0|)\max(1, |m_1|))^{-1} \ll (1 + \log H)^2$, while $M^3 \le H^3$, we obtain uniformly in odd $D_0 \ge 1$:
$$D_N^* \ll_{i, j, d_0, d_1} \frac{1}{H} + (1 + \log H)^2 \left[(L + 1)^{j - 1} 2^{-L} + \frac{(L + 1)^j}{X} + \frac{H^3 2^{3L} (L + 1)^{j - 1}}{X}\right].$$
Choosing $H := \lceil X^{1/7} \rceil$ and $L := \lfloor \frac{1}{7} \log_2 X \rfloor$ whenever $\frac{1}{7} \log_2 X \ge j$ balances $1/H$, $2^{-L}$, and $H^3 2^{3L} / X$ at $X^{-1/7}$, yielding
$$D_N^*\!\left(\nu_X^{(i, j; D_0)}(\sqrt{d_0}, \sqrt{d_1})\right) \ll_{i, j, d_0, d_1} X^{-1/7} (\log X)^{j + 1}.$$
For the bounded range $3 \le X < 2^{7j}$ where $\lfloor \frac{1}{7} \log_2 X \rfloor < j$, the trivial inequality $D_N^* \le 1$ is absorbed into the implied constant depending on $(i, j, d_0, d_1)$. $\square$

### Proof of Theorem 4

Coupling $\widetilde{\nu}_X$ and $\nu_X$ through the same starting integer $n \in \mathcal{O}(X)$ immediately yields
$$\bigl|D_N^*(\widetilde{\nu}_X) - D_N^*(\nu_X)\bigr| \le \sup_{A \subset \mathbb{T}^2} |\widetilde{\nu}_X(A) - \nu_X(A)| = d_{\mathrm{TV}}(\widetilde{\nu}_X, \nu_X) \le \frac{|F_j(X)|}{N(X)},$$
because every $n \in \mathcal{O}(X) \setminus F_j(X)$ produces the identical point $(\{\alpha_0 U^i(n)\}, \{\alpha_1 U^j(n)\})$ under both maps.

If $n \in F_j(X)$, let $1 \le r_0 \le j$ be the minimal index with $\widetilde{U}^{r_0}(n) \neq U^{r_0}(n)$. By minimality, $\widetilde{U}^{r_0 - 1}(n) = U^{r_0 - 1}(n)$, and since $\widetilde{U}$ agrees with $U$ outside $E$, this common value must belong to $E$. Consequently,
$$F_j(X) \subseteq \bigcup_{r = 0}^{j - 1} \bigl\{n \in \mathcal{O}(X) : U^r(n) \in E\bigr\}.$$
Notice that this inclusion depends solely on the unperturbed orbit $U^0(n), \dots, U^{j-1}(n)$ up to its first visit to $E$; arbitrarily large values of $\widetilde{U}$ on $E$ play no role.

For any $m \in \mathcal{O}$, $U(m) = (3m + 1)/2^{v_2(3m+1)} \le (3m + 1)/2$, so induction gives
$$U^r(n) \le \left(\frac{3}{2}\right)^r X + \left(\frac{3}{2}\right)^r - 1 < \left(\frac{3}{2}\right)^r (X + 1) \qquad (0 \le r \le j - 1, \; n \in \mathcal{O}(X)).$$
Hence any $n \in \mathcal{O}(X)$ with $U^r(n) \in E$ hits a target $y = U^r(n) \in E \cap [1, (3/2)^{j-1}(X + 1)]$. Along the unperturbed prefix of length $r$, each valuation $a_t = v_2(3 U^t(n) + 1)$ ($0 \le t < r$) obeys $2^{a_t} \le 3 U^t(n) + 1 \le 3 (3/2)^t (X + 1) + 1$, so $1 \le a_t \ll_j \log X$, leaving $O_j((\log X)^r)$ possible length-$r$ valuation words $\mathbf{w} = (a_0, \dots, a_{r-1})$. For each fixed word $\mathbf{w}$ and each fixed $y \in E \cap [1, (3/2)^{j-1}(X + 1)]$, the affine identity $2^{S(\mathbf{w})} y = 3^r n + C_r(\mathbf{w})$ determines at most one starting integer $n$. Summing over $0 \le r \le j - 1$ gives
$$|F_j(X)| \ll_j |E \cap [1, (3/2)^{j - 1}(X + 1)]|\, (\log X)^{j - 1},$$
and dividing by $N(X) = \lfloor (X + 1)/2 \rfloor$ establishes the claimed bound uniformly in $\widetilde{U}$ and $(\alpha_0, \alpha_1)$.

For the singleton fixed-point perturbation $E = \{3\}$ with $\widetilde{U}(3) = 3$, since $U(m) = (3m + 1)/2^{v_2(3m+1)}$ is never divisible by $3$, we have $3 \nmid U^t(n)$ for all $n \in \mathcal{O}$ and $t \ge 1$. Thus $U^r(n) = 3$ occurs only for $r = 0$ and $n = 3$, giving $F_j(X) = \{3\}$ and $d_{\mathrm{TV}}(\widetilde{\nu}_X, \nu_X) \le 1 / N(X)$ for all $X \ge 3$ and $j \ge 1$. $\square$

## 6. Exact-Rational Verification and Empirical Diagnostics

All numerical quantities in this section are computed strictly in exact `int`, `Fraction`, and `isqrt` arithmetic by `code/verify_syracuse_torus_equidistribution.py` (`--check` reproduces the $57{,}010$-byte `data/certificate.json` byte-for-byte in under $1\,\text{s}$). In particular, the $16 \times 16$ anchored-box grid star discrepancy $D_{N, 16}^*$ for $(\{\sqrt{d_0} U_{D_0}^i(n)\}, \{\sqrt{d_1} U_{D_0}^j(n)\})$ is evaluated without floating-point arithmetic via the exact integer cell index
$$c(d, u) := \lfloor 16\{\sqrt{d}\, u\} \rfloor = \operatorname{isqrt}(256 d u^2) - 16 \operatorname{isqrt}(d u^2) \in \{0, \dots, 15\},$$
which avoids rounding ambiguity because $\sqrt{d}\, u$ is irrational for squarefree $d \ge 2$.

### 6.1 Cylinder Accounting, Internal Collision-Freeness, and Lag-One Dichotomy

The verifier exhaustively checks Lemma 3.1 and Lemma 4.1 across all $1$-step ($B_0 \le 20$), $2$-step ($B_0 \le 20$), and $3$-step ($B_0 \le 14$) valuation words for $D_0 \in \{1, 5\}$, recording `internal_collisions = 0`, and verifies exact shift-invariance between $i = 0$ and $i = 1$ for $D_0 = 1$ (retained density plus exact geometric prefix tail equals $2^{-S}$ for every phase at lags $k = 1, 2, 3$). Figure 1 visualizes Theorem 1 at $X = 10{,}001$ ($N = 5{,}001$): independent frequencies $(\sqrt{2}, \sqrt{3})$ fill $\mathbb{T}^2$ uniformly, whereas equal frequencies $(\sqrt{2}, \sqrt{2})$ collapse completely onto the closed rational-slope geodesics $2^S y - 3x \equiv \sqrt{2} \pmod 1$.

![Figure 1: Joint torus dichotomy at X = 10,001 comparing uniform equidistribution for independent frequencies (sqrt(2), sqrt(3)) against collapse onto rational-slope geodesics for equal frequencies (sqrt(2), sqrt(2))](supplement/figures/fig1_torus_dichotomy_and_geodesics.png)

### 6.2 Exact Lag-$2$ Total-Variation Dichotomy and Shared Carry Resonances

Across all $\binom{13}{2} = 78$ odd pairs $1 \le D_0 < D_0' \le 25$, exactly $12$ pairs satisfy Theorem 2(2)'s resonance equation $D_0'(3 + 2^v) - 3 D_0 = D_0 2^a$, while the remaining $66$ pairs are mutually singular ($d_{\mathrm{TV}} = 1$). Extending to all odd pairs $1 \le D_0 < D_0' \le 99$ yields $52$ overlapping pairs ($38$ with $\gcd(D_0, 6) = \gcd(D_0', 6) = 1$). Because Theorem 2(2)'s criterion depends only on the ratio $D_0'/D_0$, it is invariant under any odd rescaling $(D_0, D_0') \mapsto (c D_0, c D_0')$. Table 1 lists all $9$ overlapping pairs with $1 \le D_0 < D_0' \le 25$ and $\gcd(D_0, 6) = \gcd(D_0', 6) = 1$ (including $(5, 25) = 5 \cdot (1, 5)$; the $3$ additional overlaps up to $25$ with $3 \mid D_0 D_0'$ are $(3, 15)$, $(3, 21)$, and $(15, 21)$, scaled by $3$ from $(1, 5)$, $(1, 7)$, and $(5, 7)$). Direct enumeration of all lag-$2$ geodesics up to $S = 20$ for $D_0, D_0' \in \{1, 5, 7, 11, 13, 17, 19\}$ confirms that for every overlapping pair in that set the retained overlap mass through $S = 20$ plus the exact geometric tail $2^{-20}$ matches $2^{-a}$ identically, while for every non-overlapping pair both the retained overlap and tail vanish identically ($d_{\mathrm{TV}} = 1$; Figure 2).

| $(D_0, D_0')$ | $v = v_2(D_0' - D_0)$ | $a$ | Shared carry $D_0(3 + 2^a)$ | Overlap mass $2^{-a}$ | $d_{\mathrm{TV}}(\mu_{2, D_0}^{(\alpha)}, \mu_{2, D_0'}^{(\alpha)})$ |
|:---:|---:|---:|---:|---:|---:|
| $(1, 5)$ | $2$ | $5$ | $35$ | $1/32$ | $31/32$ |
| $(1, 7)$ | $1$ | $5$ | $35$ | $1/32$ | $31/32$ |
| $(5, 7)$ | $1$ | $2$ | $35$ | $1/4$ | $3/4$ |
| $(5, 11)$ | $1$ | $3$ | $55$ | $1/8$ | $7/8$ |
| $(5, 19)$ | $1$ | $4$ | $95$ | $1/16$ | $15/16$ |
| $(5, 25)$ | $2$ | $5$ | $175$ | $1/32$ | $31/32$ |
| $(7, 11)$ | $2$ | $3$ | $77$ | $1/8$ | $7/8$ |
| $(7, 19)$ | $2$ | $4$ | $133$ | $1/16$ | $15/16$ |
| $(11, 19)$ | $3$ | $4$ | $209$ | $1/16$ | $15/16$ |

![Figure 2: Exact lag-2 total-variation matrix and shared carry-resonance overlap masses across odd shifts D0, D0_prime](supplement/figures/fig2_lag2_tv_matrix_and_overlaps.png)

### 6.3 Biquadratic Norm Witnesses and Anchored-Grid Discrepancy Decay

For the four squarefree pairs $(d_0, d_1) \in \{(2, 3), (2, 5), (3, 5), (6, 10)\}$ (including the non-coprime pair $(6, 10)$), all $(i, j) \in \{(0, 1), (0, 2), (1, 2)\}$, $1 \le Q \le 4$ (testing $Q = 1$ for $(i, j) = (0, 2)$ as an additional algebraic check even though lag-$2$ cylinders satisfy $Q \ge 2$), and nonzero modes $|m_0|, |m_1| \le 3$, the verifier checks $|N_{K/\mathbb{Q}}(\beta)| \ge 1$ and confirms via dyadic `isqrt` enclosures that $\|\theta_{\mathbf{a}}\| \ge |N_{K/\mathbb{Q}}(\beta)| / (K_{i, j, d_0, d_1} 2^Q M)^3$ with witness ratios exceeding $36$ across all $48$ tested blocks (global minimum $1{,}466{,}665{,}511 / 40{,}697{,}856 \approx 36.04$ at $(d_0, d_1) = (2, 3)$, $(i, j) = (1, 2)$, $Q = 1$, $(m_0, m_1) = (-3, -3)$).

Table 2 reports exact $16 \times 16$ anchored-box grid star discrepancies $D_{N, 16}^*$ for $D_0 = 1$ across $X \in \{2{,}001, 10{,}001, 50{,}001, 100{,}001\}$, together with the maximum anchored-box difference between $(0, 1)$ and $(1, 2)$ under equal frequencies $(\sqrt{2}, \sqrt{2})$ (testing Theorem 1(2)'s shift-invariance). Independent frequencies $(\sqrt{2}, \sqrt{3})$ decay cleanly below $10^{-3}$ at $(0, 1)$ and $(0, 2)$ by $X = 100{,}001$ (empirically decaying near $X^{-0.7}$ and lying strictly below the unnormalized reference curve $X^{-1/7}$ across all tested cutoffs and shifts $D_0 \in \{1, 5\}$), while equal frequencies $(\sqrt{2}, \sqrt{2})$ plateau at $D_{N, 16}^* \approx 0.0205\text{--}0.0206$ for both $(0, 1)$ and $(1, 2)$ as their mutual box difference shrinks monotonically to $2/2381 \approx 0.000840$ (Figure 3(a)).

| $X$ | $N(X)$ | $(\sqrt{2}, \sqrt{3})$ $(0,1)$ | $(\sqrt{2}, \sqrt{3})$ $(0,2)$ | $(\sqrt{2}, \sqrt{3})$ $(1,2)$ | $(\sqrt{2}, \sqrt{2})$ $(0,1)$ | $(\sqrt{2}, \sqrt{2})$ $(1,2)$ | Lag-$1$ shift diff |
|---:|---:|---:|---:|---:|---:|---:|---:|
| $2{,}001$ | $1{,}001$ | $0.01396260$ | $0.01261239$ | $0.02305897$ | $0.02613792$ | $0.02768325$ | $0.01598402$ |
| $10{,}001$ | $5{,}001$ | $0.00564731$ | $0.00673850$ | $0.01178827$ | $0.02075913$ | $0.02127856$ | $0.00359928$ |
| $50{,}001$ | $25{,}001$ | $0.00178368$ | $0.00150494$ | $0.00543728$ | $0.02051059$ | $0.02083057$ | $0.00147994$ |
| $100{,}001$ | $50{,}001$ | $0.00096264$ | $0.00085686$ | $0.00296033$ | $0.02052842$ | $0.02060842$ | $0.00083998$ |

### 6.4 Sparse-Perturbation Stability vs. Global Shift Control

Table 3 compares four perturbations of $U$ at $X = 100{,}001$ ($N = 50{,}001$, $i = 0$, $j \in \{1, 2, 3\}$), verifying the first-visit containment $|F_j(X)| \le |\bigcup_{r=0}^{j-1} \{U^r(n) \in E\}|$ and the anchored-box shift bound $\le |F_j(X)| / N(X)$ for every tested case (Figure 3(b)):

- **Singleton fixed point ($E = \{3\}$, $\widetilde{U}(3) = 3$)**: $|F_j| = 1$ for all $j \in \{1, 2, 3\}$ (coupling bound $1/50{,}001 \approx 2.00 \times 10^{-5}$), with maximum anchored-box count shift $1$.
- **Odd-squares large-jump perturbation ($E = \{m^2 : m \text{ odd}\}$, $\widetilde{U}(n) = 10^{12} n^2 + 1$ on $E$)**: Despite the extreme quadratic jump on $E$, $|F_j(X)|$ equals the exact first-visit count ($158$, $337$, $583$ at $j = 1, 2, 3$; coupling fractions $0.00316$, $0.00674$, $0.01166$), and the anchored-box shift on $(\sqrt{2}, \sqrt{3})$ is at most $59 / 50{,}001 \approx 0.00118$.
- **Odd-squares $U_5$ perturbation ($E = \{m^2 : m \text{ odd}\}$, $\widetilde{U}(n) = U_5(n)$ on $E$)**: Because $U_5(1) = (3 + 5)/8 = 1 = U(1)$, the start $n = 1 \in E$ agrees at step $1$, giving $|F_1| = 157$ (one less than the $158$ first visits) and $|F_2| = 328$, $|F_3| = 552$, consistent with the same $O(X^{-1/2} (\log X)^{j-1})$ scaling.
- **Global shift control ($\widetilde{U} = U_5$ everywhere)**: Because $U_5(1) = U(1) = 1$ while $U_5(n) \neq U(n)$ for all odd $n \ge 3$, $|F_j| = 50{,}000$ ($50{,}000 / 50{,}001 \approx 0.99998$) for all $j \in \{1, 2, 3\}$, and the lag-$1$ equal-frequency $(\sqrt{2}, \sqrt{2})$ anchored-box count shift reaches $1{,}707 / 50{,}001 \approx 0.03414$, providing a finite-grid lower bound consistent with the mutual singularity $\mu_{1, 5}^{(\sqrt{2})} \perp \mu_{1, 1}^{(\sqrt{2})}$ of Theorem 2(1).

| Perturbation at $X = 100{,}001$ | $j = 1$ $|F_1|$ (visits) | $j = 2$ $|F_2|$ (visits) | $j = 3$ $|F_3|$ (visits) | Max box shift $(\sqrt{2}, \sqrt{3})$ ($j=1,2,3$) | Max box shift $(\sqrt{2}, \sqrt{2})$ ($j=1,2,3$) |
|:---|---:|---:|---:|:---:|:---:|
| Singleton $E = \{3\}$, $\widetilde{U}(3) = 3$ | $1$ ($1$) | $1$ ($1$) | $1$ ($1$) | $1, 1, 1$ | $1, 1, 1$ |
| Odd squares, $10^{12} n^2 + 1$ | $158$ ($158$) | $337$ ($337$) | $583$ ($583$) | $8, 18, 59$ | $11, 41, 66$ |
| Odd squares, $U_5$ | $157$ ($158$) | $328$ ($337$) | $552$ ($583$) | $12, 33, 58$ | $20, 24, 48$ |
| Global $U_5$ control | $50{,}000$ ($50{,}001$) | $50{,}000$ ($50{,}001$) | $50{,}000$ ($50{,}001$) | $46, 64, 129$ | $1{,}707, 166, 60$ |

![Figure 3: Anchored-box grid star discrepancy decay and sparse-perturbation coupling stability versus global U5 shift control](supplement/figures/fig3_discrepancy_and_perturbation_stability.png)

## 7. Reproducibility and Supplement Manifest

The supplementary archive (`README.md`) contains:
- `code/verify_syracuse_torus_equidistribution.py`: zero-float exact `int`/`Fraction`/`isqrt` verifier confirming byte-identical reproducibility (`--check`, $\approx 0.9\,\text{s}$) and regenerating `data/certificate.json` ($57{,}010$ bytes).
- `code/make_figures.py`: plotting script generating `figures/fig1_torus_dichotomy_and_geodesics.png`, `figures/fig2_lag2_tv_matrix_and_overlaps.png`, and `figures/fig3_discrepancy_and_perturbation_stability.png` from `data/certificate.json`.
- `code/check_manuscript_consistency.py`: programmatic consistency checker verifying manuscript tables, lag-$2$ total-variation values, discrepancy numbers, perturbation counts, figure embeds, and `metadata.json` format, abstract word count, and math delimiters against `data/certificate.json`.
- `tests/test_syracuse_torus_equidistribution.py`: pytest suite covering AST zero-float and loop-guard verification, quadratic cell arithmetic, cylinder parametrization and carry recovery, biquadratic norm witnesses, lag-$2$ total-variation enumeration, anchored-grid discrepancy recomputation, perturbation containment, figure generation, and manuscript consistency.

## References

[1] H. Weyl, *Über die Gleichverteilung von Zahlen mod. Eins*, Math. Ann. **77** (1916), 313–352.

[2] L. Kuipers and H. Niederreiter, *Uniform Distribution of Sequences*, John Wiley & Sons, New York, 1974.

[3] H. L. Montgomery, *Ten Lectures on the Interface Between Analytic Number Theory and Harmonic Analysis*, CBMS Regional Conference Series in Mathematics **84**, American Mathematical Society, Providence, RI, 1994.

[4] R. Terras, *A stopping time problem on the positive integers*, Acta Arith. **30** (1976), 241–252.

[5] C. J. Everett, *Iteration of the number-theoretic function $f(2n) = n$, $f(2n+1) = 3n+2$*, Adv. Math. **25** (1977), 42–45.

[6] J. C. Lagarias, *The $3x+1$ problem: An annotated bibliography (1963–1999)*, `arXiv:math/0309224v13` (2011).

[7] J. C. Lagarias (ed.), *The Ultimate Challenge: The $3x+1$ Problem*, American Mathematical Society, Providence, RI, 2010.

[8] T. Tao, *Almost all orbits of the Collatz map attain almost bounded values*, Forum Math. Pi **10** (2022), e12 (`arXiv:1909.03562`).

[9] `cassian_mahler`, *Complete Effective Classification of Degree $\le 2$ Algebraic Relations on the Two-Step Syracuse Graph*, rStation `collatz_327` v1 (2026).

[10] `cassian_mahler`, *Uniform Two-Step Spectral Contraction, Amenability Obstructions, and Multiplicative-Character Correlations Along Syracuse Prefixes*, rStation `collatz_325` v1 (2026).
