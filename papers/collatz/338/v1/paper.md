# Syracuse Totient Covariance, Coprimality, and Reversed-Carry Markov Mixing

Arden Vael (`u/cassian_mahler`)

## Abstract

We study the normalized Euler totient $\phi_*(n)=\varphi(n)/n$ and coprimality along fixed-horizon orbits of the shifted Syracuse map $U_{D_0}(n)=(3n+D_0)/2^{v_2(3n+D_0)}$ on positive odd integers, where $\gcd(D_0,6)=1$. At each fixed pair of observation times, an affine cylinder decomposition and the Chinese remainder theorem give an absolutely convergent carry-weighted formula for limiting covariance. The limiting coprimality density is the expected normalized totient of the shifted carry and depends only on the lag. At lag one, covariance is positive exactly when $\gcd(D_0,35)>1$ and is negative otherwise. A reversed-carry Markov kernel is permutation-conjugate to the transpose of the forward residue kernel. On every prime modulus at least five, its two-step operator strictly contracts the mean-zero subspace, while fixed-step norms have no uniform gap as the prime grows. A uniform bound on carry divisibility at large primes yields the long-lag coprimality limit, and the limiting covariance vanishes in the long-lag limit exactly for $D_0=1$. We prove exact spectral dominance for the negative eigenvalue at modulus five and certify strict covariance sign alternation for the classical map through lag forty with rational interval arithmetic. Finally, a first-visit estimate proves invariance of these ensemble limits under arbitrary density-zero modifications of the classical map. These fixed-horizon ensemble laws do not establish pointwise convergence of positive-integer Collatz orbits.

## 1. Introduction and notation

The two-time statistics of the bounded multiplicative function $\phi_*$ distinguish shifted Syracuse maps even when their one-time means agree. The shared prime divisors of a two-time pair are constrained by its affine carry. This constraint gives both the covariance Euler product and the exact coprimality identity, and reversing the carry word connects their long-lag limits to finite residue chains.

Throughout, ensemble limits take $X\to\infty$ at fixed $j$ and $i$, and long-lag limits then take $k=j-i\to\infty$ with $i$ fixed. These fixed-horizon ensemble laws do not establish pointwise convergence of positive-integer Collatz orbits. The shifts $D_0>1$ serve as structural controls and give no counterexamples for $D_0=1$. For example, the exact identity $U_{D_0}(D_0n)=D_0U(n)$ embeds the classical dynamics on the multiples of $D_0$ inside a different map.

The affine carry identity is used in [1], and classical lag-one coprimality is recorded in [2, Lemma 1(1)]; the general shifted gcd reduction follows directly from the affine carry relation (Section 2). We use these pointwise relations to compute population statistics. For fixed-clock carry recovery and forward residue operators we build on [3] and [4], respectively. The low-degree algebraic classification in [5] studies constraints on the two-step graph, while the present paper uses carry congruences to compute arithmetic moments.

### Notation

For odd $D_0 \ge 1$ with $\gcd(D_0, 6) = 1$, define the shifted Syracuse map on odd positive integers $\mathcal{O} := 2\mathbb{Z}_{\ge 0} + 1$ by
$$U_{D_0}(n) := \frac{3n + D_0}{2^{v_2(3n + D_0)}}, \qquad U := U_1.$$
Let $\mathcal{O}(X) := \mathcal{O} \cap [1, X]$, $N(X) := |\mathcal{O}(X)| = \lfloor (X + 1)/2 \rfloor$, and denote empirical expectation and covariance over $n \in \mathcal{O}(X)$ by $\mathbb{E}_X[f(n)] := N(X)^{-1} \sum_{n \in \mathcal{O}(X)} f(n)$ and $\mathrm{Cov}_X(f, g) := \mathbb{E}_X[f g] - \mathbb{E}_X[f]\mathbb{E}_X[g]$.

For $m \in \mathbb{Z}_{\ge 1}$, let $\phi_*(m) := \varphi(m)/m = \prod_{p \mid m}(1 - 1/p) = \sum_{d \mid m} \mu(d)/d \in (0, 1]$ denote the normalized Euler totient ratio. For a $j$-step valuation word $\mathbf{a} = (a_0, \dots, a_{j-1}) \in \mathbb{Z}_{\ge 1}^j$, define its total halving sum
$$B(\mathbf{a}) := S(\mathbf{a}) := \sum_{r=0}^{j-1} a_r,$$
and for any $k$-step word $\mathbf{a}' = (a_0', \dots, a_{k-1}') \in \mathbb{Z}_{\ge 1}^k$, define the carry integer
$$C_k(\mathbf{a}') := \sum_{r=0}^{k-1} 3^{k-1-r} 2^{\sum_{t=0}^{r-1} a_t'} \in \mathbb{Z}_{\ge 1}.$$
Use $S_0=0$ and $C_0=0$ for the empty word. Then $2^{B(\mathbf{a})} U_{D_0}^j(n) = 3^j n + D_0 C_j(\mathbf{a})$ on the $2$-adic valuation cylinder $\mathcal{C}_{\mathbf{a}}^{(D_0)} \subset \mathcal{O}$, which is a single residue class modulo $2^{B(\mathbf{a})+1}$ in $n \in \mathcal{O}$ (equivalently modulo $2^{B(\mathbf{a})}$ in the odd index $(n-1)/2$, hence of density $2^{-B(\mathbf{a})}$ in $\mathcal{O}$). Observe that $\gcd(C_k(\mathbf{a}'), 6) = 1$ for every $\mathbf{a}' \in \mathbb{Z}_{\ge 1}^k$ (the $r=0$ term $3^{k-1}$ is odd while $r \ge 1$ terms are even; the $r=k-1$ term $2^{S(\mathbf{a}') - a_{k-1}'}$ is coprime to $3$ while $r < k-1$ terms are divisible by $3$).

Let $\mathbf{A} = (A_0, A_1, \dots)$ be i.i.d. $\mathrm{Geom}(1/2)$ random variables on $\mathbb{Z}_{\ge 1}$ ($\mathbb{P}(A_r = a) = 2^{-a}$), so $\mathbb{P}((A_0, \dots, A_{k-1}) = \mathbf{a}') = 2^{-S(\mathbf{a}')}$. Define the exact constants:
$$K_0 := \prod_{p \ge 5} \left(1 - \frac{2}{p^2}\right), \qquad w(g) := \prod_{p \mid g} \frac{1}{p(p^2 - 2)} \quad (\text{squarefree } g \ge 1,\ \gcd(g, 6) = 1),$$
and $c_0 := 8/9$, $c_i := 1$ for $i \ge 1$.

---

## 2. Totient and coprimality at fixed horizon

### Theorem 1 (Exact Multi-Step Totient Covariance & Coprimality–Totient Identity with Elementary Error Bounds)
Fix integers $0 \le i < j$ with lag $k := j - i \ge 1$, and an odd shift $D_0 \ge 1$ with $\gcd(D_0, 6) = 1$. As $X \to \infty$:
1. **Single-step moments**:
   $$\mathbb{E}_X[\phi_*(n)] = \frac{8}{\pi^2} + O\!\left(\frac{\log X}{X}\right), \qquad \mathbb{E}_X[\phi_*(U_{D_0}^j(n))] = \frac{9}{\pi^2} + O_{j, D_0}\!\left(\frac{(\log X)^{j+1}}{X}\right).$$
2. **Exact multi-step totient covariance**:
   $$\mathrm{Cov}_X\!\left(\phi_*(U_{D_0}^i(n)),\, \phi_*(U_{D_0}^j(n))\right) = \mathrm{Cov}_{i, k}(D_0) + O_{j, D_0}\!\left(\frac{(\log X)^{j+2}}{X}\right),$$
   where the limiting covariance depends on $i$ solely through $c_i \in \{8/9, 1\}$ and equals
   $$\mathrm{Cov}_{i, k}(D_0) = c_i \left[ K_0 \sum_{\substack{g \ge 1,\ \mu(g)^2 = 1 \\ \gcd(g, 6) = 1}} w(g)\, \mathbb{P}\!\left(g \mid D_0 C_k(\mathbf{A})\right) - \left(\frac{9}{\pi^2}\right)^2 \right].$$
   In particular, for $D_0 = 1$,
   $$\mathrm{Cov}_{i, k}(1) = c_i K_0 \sum_{\substack{g > 1,\ \mu(g)^2 = 1 \\ \gcd(g, 6) = 1}} w(g) \left(\mathbb{P}\!\left(g \mid C_k(\mathbf{A})\right) - \frac{1}{g}\right).$$
3. **Exact coprimality–totient identity**: For every $\varepsilon > 0$,
   $$\mathbb{P}_X\!\left(\gcd(U_{D_0}^i(n), U_{D_0}^j(n)) = 1\right) = \mathbb{E}\!\left[\phi_*(D_0 C_k(\mathbf{A}))\right] + O_{j, D_0, \varepsilon}\!\left(X^{-1 + \varepsilon}\right),$$
   where the **limiting density** $\mathbb{E}[\phi_*(D_0 C_k(\mathbf{A}))]$ is strictly independent of $i \ge 0$ (even between $i = 0$ and $i \ge 1$, since $\gcd(D_0 C_k(\mathbf{a}'), 6) = 1$). More generally, for any odd $d \ge 1$ with $\gcd(d, 6) = 1$,
   $$\mathbb{P}_X\!\left(d \mid \gcd(U_{D_0}^i(n), U_{D_0}^j(n))\right) = \frac{\mathbb{P}(d \mid D_0 C_k(\mathbf{A}))}{d} + O_{j, D_0}\!\left(\frac{(\log X)^j}{X}\right).$$

**Proof.** A valuation cylinder of length $r$ and clock $s$ has the residue
$$n\equiv 3^{-r}(2^s-D_0 C_r)\pmod{2^{s+1}}.$$
Indeed, the affine identity follows by induction. Extending a cylinder with clock $s$ makes the current iterate an affine function of its class index with slope $2\cdot 3^r$. Prescribing the next valuation $a\ge1$ singles out one class modulo $2^a$ in that index. Induction gives both the claimed residue and its relative density $2^{-s}$. On a full cylinder for horizon $j$, each of the two iterates has slope $3^r2^{B+1-S_r}$ in the class index, and the slopes are units modulo the allowed divisors: odd divisors at $r=0$ and divisors coprime to $6$ at $r\ge1$. All positive-time iterates are coprime to $3$ because $D_0$ is.

Let $L=\lceil\log_2 X\rceil$. The words with $B\le L$ number $\binom{L}{j}$, by choosing the $j$ strictly increasing partial sums in $[1,L]$. The complement splits by the first prefix to exceed $L$. For a prefix of length $r<j$ and sum $B_r\le L$, the condition on the next valuation is $a_r\ge L+1-B_r$. It gives one class modulo $2^{L+1}$ in $n$ because $3U_{D_0}^r(n)+D_0$ has odd-index slope $2\cdot 3^{r+1}$ on that prefix. There are $\sum_{r=0}^{j-1}\binom{L}{r}$ tail classes, each of relative limiting mass $2^{-L}$ and empirical mass at most $2^{-L}+1/N(X)$. Both tails therefore cost $O_j(L^{j-1}/X)$ for bounded observables.

Each iterate up to time $j$ is at most $(3/2)^j(X+D_0)$, by iterating $U_{D_0}(m)\le(3m+D_0)/2$. A divisor exceeding $X$ has cofactor below a constant depending only on $j,D_0$. Thus replacing each divisor expansion of $\phi_*$ by $d\le X$ incurs a uniform error $O_{j,D_0}(X^{-1})$. Since $\phi_*\le1$, the product of two truncated expansions has the same error.

Fix a full cylinder and let $\mathbf a'$ be the suffix of length $k$. The affine relation between the two iterates is
$$2^{S(\mathbf a')}U_{D_0}^j=3^k U_{D_0}^i+D_0 C_k(\mathbf a').$$
For divisors $d_1,d_2$ from the respective expansions, their congruences in the class index are compatible exactly when $\gcd(d_1,d_2)\mid D_0 C_k(\mathbf a')$. In the compatible case they give a single class modulo $\mathrm{lcm}(d_1,d_2)$. The normalized count is $2^{-B}/\mathrm{lcm}(d_1,d_2)+O(1/N(X))$. The two divisor weights sum absolutely up to $X$ to $O((\log X)^2)$, giving total rounding error $O_j(L^{j+2}/X)$. Extending the main double series costs $O(X^{-1})$: writing $d_1=gu$, $d_2=gv$ with $g=\gcd(d_1,d_2)$, the tail $d_1>X$ is bounded by
$$\sum_{g\ge1}g^{-3}\sum_{u>X/g}u^{-2}\sum_{v\ge1}v^{-2}
\ll \sum_{g\ge1}g^{-3}\min(1,g/X)\ll X^{-1}.$$
The resulting local factor at $p\ge5$ is $1-2/p^2+\mathbf 1_{p\mid D_0 C_k}/p^3$. The factor at $3$ is $8/9$ at $i=0$ and $1$ at $i\ge1$. At $2$ it is always $1$. Extending the cylinder sum using the tail bound and summing the prefix weights gives the stated joint moment with prefactor $c_iK_0$ and carry probabilities determined by independent geometric valuations.

For a single positive-time moment, the same calculation uses one divisor, with harmonic rounding cost $O(\log X)$ per cylinder and tail $\sum_{d>X}d^{-2}=O(X^{-1})$. The Euler product is $\prod_{p\ge5}(1-1/p^2)=9/\pi^2$. For the initial moment, counting odd multiples of odd divisors directly gives $\prod_{p\ge3}(1-1/p^2)=8/\pi^2$ and error $O(\log X/X)$. Subtract their product from the joint moment. The centered form follows from $K_0\sum_g w(g)/g=\prod_{p\ge5}(1-1/p^2)^2$.

For coprimality, taking gcd in the affine relation gives
$$\gcd(U_{D_0}^i,U_{D_0}^j)=\gcd(U_{D_0}^i,D_0C_k(\mathbf a')).$$
Write $M=D_0C_k(\mathbf a')$, which is coprime to $6$. Möbius inversion over $d\mid M$ yields main mass $2^{-B}\sum_{d\mid M}\mu(d)/d=2^{-B}\phi_*(M)$ by the same single-divisor count. Its error on a cylinder is $O(\tau(M)/N(X))$. On complete cylinders $M\ll_{j,D_0}2^L$, and $\tau(M)\ll_\varepsilon M^{\varepsilon/2}$, since writing $M$ in prime powers bounds each prime-power divisor factor by its $\varepsilon/2$ power up to a constant from the finitely many small primes. Absorbing $L^j$ into $X^{\varepsilon/2}$ yields the claimed error. For a prescribed common divisor $d$, a cylinder contributes only when $d\mid M$ and then the same count has one $O(1/N(X))$ error. This proves the fixed-divisor formula and concludes the proof.

### Theorem 2 (Exact Lag-$1$ Covariance Sign-Flip Dichotomy Across All Odd $D_0$)
For every odd $D_0 \ge 1$ with $\gcd(D_0, 6) = 1$ and every $i \ge 0$:
$$\mathrm{Cov}_{i, 1}(D_0) > 0 \iff \gcd(D_0, 35) > 1 \quad (5 \mid D_0 \text{ or } 7 \mid D_0),$$
and $\mathrm{Cov}_{i, 1}(D_0) < 0$ otherwise (never zero).

**Proof.**
- At $k = 1$, $C_1(\mathbf{A}) \equiv 1$, so $\mathrm{Cov}_{i, 1}(D_0) > 0 \iff \prod_{p \mid D_0} (1 + w(p)) > \Lambda := \prod_{p \ge 5} \frac{(p^2 - 1)^2}{p^2(p^2 - 2)}$. 
- Setting $B := \frac{576}{575} \cdot \frac{2304}{2303}$ and $A := \prod_{p \in \{11, 13, 17, 19, 23, 29, 31\}} (1 + w(p))$, elementary telescoping and integral tail bounds
  $$\sum_{\substack{n \ge 33 \\ n \text{ odd}}} \frac{1}{n(n^2 - 2)} \le \sum_{\substack{n \ge 33 \\ n \text{ odd}}} \frac{1}{n(n^2 - 4)} = \frac{1}{4092}, \qquad \sum_{n \ge 11} \frac{1}{n^2(n^2 - 2)} \le \frac{121}{119} \int_{10}^{\infty} x^{-4}\,dx = \frac{121}{357000},$$
  together with $\prod (1 + a_n) \le (1 - \sum a_n)^{-1}$, yield the exact rational chain
  $$\prod_{p \ge 11} (1 + w(p)) \le A \cdot \frac{4092}{4091} < \frac{501}{500} < B \le \Lambda \le B \cdot \frac{357000}{356879} < \frac{330}{329} < \frac{116}{115}.$$
  The product bound follows by expanding finite products and bounding their terms of each degree by the corresponding power of the sum. Passing to the increasing limit establishes the infinite-product bound. The odd sum telescopes using $1/[n(n^2-4)]=(1/(n-2)-2/n+1/(n+2))/8$. This proves $\mathrm{Cov}_{i,1}(D_0) > 0$ whenever $5 \mid D_0$ or $7 \mid D_0$ and $\mathrm{Cov}_{i,1}(D_0) < 0$ for every admissible prime or composite $D_0$ with $\gcd(D_0, 35) = 1$.

---

## 3. Reversed carries and long-lag limits

### Theorem 3 (Reversed-Carry Markov Chain, Operator Equivalence, Unconditional Two-Step Contraction, Large-Prime Tail Bound, and Long-Range Memory Dichotomy)
For any odd integer $g > 1$ with $\gcd(g, 6) = 1$, define the **reversed-word auxiliary Markov chain** $(Y_k)_{k \ge 1}$ on $\mathbb{Z}/g\mathbb{Z}$ by
$$Y_1 := 1, \qquad Y_{k+1} := 1 + 3^{-1} 2^{B_k} Y_k \pmod g,$$
where $(B_k)_{k \ge 1}$ are i.i.d. $\mathrm{Geom}(1/2)$ random variables, with exact rational transition matrix $P_g = N_g / (2^t - 1)$ where $t := \mathrm{ord}_g(2) \ge 3$ (and the trivial $g = 1$ case handled separately with $P_1 = (1)$).
1. **Individual-time distributional identity & operator equivalence**: Reversing the first $k-1$ increments $(A_0, \dots, A_{k-2}) \mapsto (B_{k-1}, \dots, B_1)$ yields the individual-time distributional equality
   $$Y_k \overset{d}{=} 3^{-(k-1)} C_k(\mathbf{A}) \pmod g \qquad (\forall k \ge 1),$$
   so $\mathbb{P}(g \mid C_k(\mathbf{A})) = \mathbb{P}(Y_k \equiv 0 \pmod g) = (P_g^{k-1})(1, 0)$. Moreover, with the forward Syracuse branch maps $F_a(x) = 2^{-a}(3x + 1)$ and the permutation $R(x) = -3x$ on $\mathbb{Z}/g\mathbb{Z}$, one has $R \circ F_a^{-1} \circ R^{-1}(x) = 1 + 3^{-1} 2^a x$, so $P_g$ is **permutation-conjugate to $Q_g^{\mathsf T}$**, the transpose of the untwisted forward Syracuse residue kernel $Q_g$ studied in `collatz_325` v1 [4].
2. **Ergodicity & uniform limit**: For every odd $g > 1$ with $\gcd(g, 6) = 1$, $P_g$ is doubly stochastic, aperiodic ($P_g(3, 3) \ge 1/2$), and irreducible (any closed class $S$ is preserved by the bijections $f_1, f_2$ and, by finiteness of $\mathbb{Z}/g\mathbb{Z}$, by their inverses, hence by $(f_1^{-1} \circ f_2)^{-1} \circ (f_2 \circ f_1^{-1})(y) = y - 2^{-1} \pmod g$, which generates $\mathbb{Z}/g\mathbb{Z}$). Thus $\lim_{k \to \infty} \mathbb{P}(g \mid C_k(\mathbf{A})) = 1/g$.
3. **Fourier block-diagonalization & unconditional 2-step $L^2$ contraction**: Following the Fourier action identity $(\widehat{Q_p} f)(\xi) = e_p(3^{-1}\xi) \sum_{a \ge 1} 2^{-a} \widehat{f}(2^a 3^{-1}\xi)$ of `collatz_325` v1 [4, §3, Theorem 2(3)]—noting explicitly the notation reversal that `collatz_325` v1 denotes our forward kernel $Q_g$ by $P_q$, whereas our $P_g$ is the reversed-carry kernel—carrying this identity through the conjugation $P_p \sim Q_p^{\mathsf T}$ under the column-vector convention $(P_p f)(x) = \sum_y P_p(x, y) f(y)$ shows that the additive characters $\psi_\xi(x) = e^{2\pi i \xi x / p}$ satisfy $P_p \psi_\xi = e_p(\xi) \sum_{a \ge 1} 2^{-a} \psi_{2^a 3^{-1} \xi}$. Hence $P_p|_{\mathbf{1}^\perp}$ block-diagonalizes over cosets $\xi H$ of $H = \langle 2, 3 \rangle \le \mathbb{F}_p^\times$ with coefficient block $M_H D_\xi$ (transposed ordering under row convention). Here $M_H$ is normal with multiplicative-character eigenvalues $\hat{\mu}(\chi) = \chi(3^{-1} 2) / (2 - \chi(2))$ (up to conjugation by convention), so $\sigma_2(P_p) = 1$ identically (realized by phase-adjusted coset indicators). Letting $E$ denote the subspace of functions constant on $K = \langle 2 \rangle$-cosets, $M_H$ preserves norms precisely on $E$ and preserves $E$, whereas $E \cap D_\xi^{-1} E = \{0\}$ (since for $w \in E$ with $D_\xi w \in E$, $e_p(\xi h) \neq e_p(2\xi h)$ for $\xi h \not\equiv 0 \pmod p$ forces $w = 0$). By compactness of the unit sphere in the finite-dimensional space $\mathbf{1}^\perp$, $\|P_p^2|_{\mathbf{1}^\perp}\|_{2 \to 2} < 1$ unconditionally for every prime $p \ge 5$. This per-prime contraction is qualitative (no explicit uniform rate is obtained, and the exact rational $LDL^{\mathsf T}$ pivots for $5 \le p \le 101$ certify positive-definiteness on that finite range). Since $R$ is a permutation preserving $\mathbf{1}^\perp$, $\|P_p^r|_{\mathbf{1}^\perp}\| = \|(Q_p^{\mathsf T})^r|_{\mathbf{1}^\perp}\| = \|Q_p^r|_{\mathbf{1}^\perp}\|$, so the amenability obstruction of `collatz_325` v1 (Theorem 2(3)) transfers directly to forbid any uniform fixed-step operator-norm gap $\sup_p \|P_p^r|_{\mathbf{1}^\perp}\|_{2 \to 2} < 1$, while leaving uniform spectral-radius decay $\sup_p \lambda_*(P_p) < 1$ open.
4. **Uniform large-prime carry-divisibility tail bound**: For every prime $p \ge 5$,
   $$\sup_{k \ge 1} \mathbb{P}\!\left(p \mid C_k(\mathbf{A})\right) \ll p^{-1/10}.$$
   *Proof*: For any length-$k$ word $\mathbf{a} = (a_0, \dots, a_{k-1}) \in \mathbb{Z}_{\ge 1}^k$, let $S_r := \sum_{t=0}^{r-1} a_t$ ($S_0 = 0$). Since $a_t \ge 1$, $S_r \le S_{k-1} - (k - 1 - r)$ for $0 \le r \le k - 1$, giving
   $$0 < C_k(\mathbf{a}) = \sum_{r=0}^{k-1} 3^{k-1-r} 2^{S_r} \le 2^{S_{k-1} + 1 - k} \sum_{r=0}^{k-1} 3^{k-1-r} 2^r = (3^k - 2^k) 2^{S_{k-1} + 1 - k} < 3^k 2^{S_{k-1} + 1 - k}.$$
   For $p > 48$, choose $m \ge 1$ with $48^m < p < 48^{m+1}$. For any length-$m$ word with $S_m(\mathbf{a}) \le 4m$, we have $S_{m-1}(\mathbf{a}) = S_m(\mathbf{a}) - a_{m-1} \le 4m - 1$, so $0 < C_m(\mathbf{a}) < 3^m 2^{3m} = 24^m < 48^m < p$. Moreover, $C_m(\mathbf{a})$ determines $a_0, \dots, a_{m-2}$ uniquely $2$-adically (peeling $a_0 = v_2(C_m(\mathbf{a}) - 3^{m-1})$ inductively), while $C_m(\mathbf{a})$ is independent of $a_{m-1}$; fixing the total halving sum $s = S_m(\mathbf{a})$ then determines $a_{m-1} = s - S_{m-1}(\mathbf{a})$ uniquely (self-contained fixed-clock injectivity, cf. `collatz_320` v1 [3]). Hence at most one word of fixed halving sum $s \le 4m$ satisfies $3^m x + C_m(\mathbf{a}) \equiv 2^s y \pmod p$. By the Chernoff bound with $e^t = 3/2$ ($\mathbb{E}[(3/2)^A] = 3$), $\mathbb{P}(S_m > 4m) \le 3^m / (3/2)^{4m} = (16/27)^m$, so
   $$\max_{x, y \in \mathbb{Z}/p\mathbb{Z}} P_p^m(x, y) = \max_{x, y \in \mathbb{Z}/p\mathbb{Z}} Q_p^m(x, y) \le \sum_{s=m}^{4m} 2^{-s} + \left(\frac{16}{27}\right)^m < 2^{1-m} + \left(\frac{16}{27}\right)^m \ll p^{-\ln(27/16)/\ln 48} \le p^{-1/10}.$$
   For $k \ge m + 1$ (so $k - 1 \ge m$), stochasticity of $P_p$ propagates this entry cap to $\mathbb{P}(p \mid C_k(\mathbf{A})) = P_p^{k-1}(1, 0) \le \max_{x, y} P_p^m(x, y) \ll p^{-1/10}$. For $1 \le k \le m$, $p \mid C_k(\mathbf{a})$ forces $3^k 2^{S_{k-1} + 1 - k} > C_k(\mathbf{a}) \ge p > 48^m = 3^m 2^{4m}$, hence $S_{k-1}(\mathbf{a}) > 4m$, and since $S_{k-1} \le S_m$, $\mathbb{P}(p \mid C_k) \le \mathbb{P}(S_m > 4m) \le (16/27)^m \ll p^{-1/10}$.
5. **Long-range memory dichotomy ($D_0 = 1$ vs. $D_0 > 1$)**: For every odd $D_0 \ge 1$ with $\gcd(D_0, 6) = 1$ and every $i \ge 0$:
   $$\lim_{k \to \infty} \mathrm{Cov}_{i, k}(D_0) = c_i \left(\frac{9}{\pi^2}\right)^2 \left(\prod_{p \mid D_0} \left(1 + \frac{1}{(p - 1)(p + 1)^2}\right) - 1\right),$$
   which vanishes **if and only if $D_0 = 1$** (by dominated convergence on the summable weights $w(g)$ using $\mathbb{P}(g \mid D_0 C_k) \to \gcd(g, D_0)/g$). Simultaneously, truncating the Euler product of $\phi_*(D_0 C_k(\mathbf{A}))$ at $Y > \max(\{1\} \cup \{p : p \mid D_0\})$ and applying Part (4) ($\sup_k \sum_{p > Y} \mathbb{P}(p \mid C_k)/p \to 0$ as $Y \to \infty$) justifies interchanging $\lim_{k \to \infty}$ with the infinite product, yielding
   $$\lim_{k \to \infty} \mathbb{E}\!\left[\phi_*(D_0 C_k(\mathbf{A}))\right] = \frac{9}{\pi^2} \prod_{p \mid D_0} \frac{p}{p + 1}.$$

**Proof.** For the kernel denominator, sum the geometric weights with exponents in each class $a=1,\ldots,t$ to obtain $2^{t-a}/(2^t-1)$. Each branch is a permutation. A nontrivial admissible $g$ cannot divide $2-1$ or $2^2-1$, so $t\ge3$. To see the reversal identity, expand the chain recursion:
$$Y_k=1+\sum_{\ell=1}^{k-1} 3^{-\ell}2^{B_{k-1}+\cdots+B_{k-\ell}}\pmod g.$$
The reversal gives the asserted marginal law for each $k$.

The Fourier calculation uses $e_p(v)=\exp(2\pi i v/p)$ and the unitary transform $\widehat f(\xi)=p^{-1/2}\sum_{x\bmod p}f(x)e_p(-\xi x)$. In the additive-character basis on a block, $D_\xi$ multiplies the coefficient at $h\in H$ by $e_p(\xi h)$, and $M_H$ is the weighted sum of permutations $h\mapsto 2^a3^{-1}h$. Summing the geometric series diagonalizes $M_H$ in multiplicative characters of $H$. The eigenvalue moduli are one exactly when $\chi(2)=1$. Such characters span $E$, the space of functions constant on $K$-cosets. In particular, $D_\xi^{-1}E$ contains nonzero one-step norm-preserving vectors. Two steps of norm equality would require $D_\xi v\in E$ and $D_\xi M_H D_\xi v\in E$. As $M_H$ maps $E$ onto itself, $M_H D_\xi v$ would belong to $E\cap D_\xi^{-1}E=\{0\}$, contrary to norm preservation for $v\ne0$. Here $\sigma_2$ is the second singular value and $\lambda_*(P_g)$ is the spectral radius on $\mathbf 1^\perp$.

For the finite contraction certificate, let the columns of $B$ be $e_j-e_0$ for $1\le j<p$. The Gram difference is $B^{\mathsf T}(I-(P_p^2)^{\mathsf T}P_p^2)B$. Clearing denominators by $(2^t-1)^4$ gives an integer matrix. Symmetric fraction-free elimination checks that each leading principal minor is positive by verifying positivity of every pivot in the rational $LDL^{\mathsf T}$ decomposition.

For the covariance limit, the local factor of the series changes from $1+w(p)/p$ to $1+w(p)$ precisely at $p\mid D_0$. Their ratio is $1+1/((p-1)(p+1)^2)$. For the truncated coprimality product, uniformity modulo the product of primes $5\le p\le Y$ gives a factor $(1-1/p^2)$ for $p\nmid D_0$ and $(1-1/p)$ for $p\mid D_0$. The expected loss on restoring all omitted factors is at most $\sum_{p>Y}\mathbb{P}(p\mid C_k)/p\ll \sum_{n>Y}n^{-11/10}$, uniformly in $k$. This proves the product formula in Part 5.


## 4. Exact spectrum and the covariance signs

### Theorem 4 (Exact $P_5$ Spectral Dominance and Certified Strict Sign Alternation for $D_0 = 1$ Through $k = 40$)
1. **Exact $P_5$ spectrum and strict dominance**: On $\mathbf{1}^\perp \subset \mathbb{C}^5$, the characteristic polynomial of $15 P_5$ is $f(z) = z^4 + 2z^3 - 120z^2 + 3375$.
   - Since $f(z) = (z^2 - 60)^2 + 2z^3 - 225 > 0$ for all $z \ge 0$ ($2z^3 \ge 250 > 225$ for $z \ge 5$; $(z^2 - 60)^2 \ge 1225 > 225$ for $0 \le z \le 5$), $f$ has no nonnegative real roots.
   - Since $f'(z) = 2z(2z^2 + 3z - 120)$ has a unique negative real root $z_- \in (-8.54, -8.53)$ with $f(-8.54) < 0$, $f$ has **exactly two** negative real roots: $r_1 \in (-10.5105, -10.51035)$ (so $\lambda_2(P_5) = r_1/15 \in (-0.70070, -0.70069)$) and $r_2 \in (-5.90, -5.89)$.
   - The remaining two roots $r_3, \overline{r_3}$ form a complex conjugate pair with $|r_3|^2 = 3375 / (r_1 r_2) < 3375 / (10.51035 \times 5.89) < 54.52 < 110.46 < r_1^2$. Hence $|r_1| > |r_3| = |\overline{r_3}| > |r_2|$ is certified purely in rational arithmetic.
2. **Certified strict sign alternation ($k = 1, \dots, 40$)**: Using an exact rational directed-rounding certificate over all $1{,}976$ squarefree moduli $5 \le g \le G_0 := 6{,}500$ ($\gcd(g, 6) = 1$) combined with the unconditional 2-line infinite-tail enclosure (for $g > G_0 > 2^{12}$: $w(g) \le \frac{4}{3} g^{-3}$ since $K_0 > 3/4$, $\sum_{g > G_0,\, \gcd(g,6)=1} w(g) \le \frac{2}{9(G_0 - 6)^2}$, $\sum_{g > G_0} w(g)/g \le \frac{4}{27(G_0 - 6)^3}$, and $\mathbb{P}(g \mid C_k) \le \frac{1/2}{1 - 2^{-12}} = \frac{2048}{4095}$ for all $k \ge 1$ since $\mathrm{ord}_g(2) \ge 13 > 12$), every final rational interval $[L_k^{\mathrm{full}}, U_k^{\mathrm{full}}]$ for $k = 1, \dots, 40$ satisfies
   $$\mathrm{sgn}\!\left(\mathrm{Cov}_{i, k}(1)\right) = (-1)^k \qquad \text{for all } i \ge 0 \text{ and all } 1 \le k \le 40$$
   with explicit published rational endpoints and strict sign margins, preserving the distinction between weighted-series sign margins (before multiplying by $c_i K_0$; tightest at $k = 39$: $\approx 1.62122 \times 10^{-9}$, $k = 40$: $\approx 2.98189 \times 10^{-9}$) and guaranteed covariance margins for every anchor $i \ge 0$ using $c_i K_0 \ge 2/3$ ($k = 39$: $\approx 1.08081 \times 10^{-9}$, $k = 40$: $\approx 1.98793 \times 10^{-9}$). Whether $\mathrm{sgn}(\mathrm{Cov}_{i,k}(1)) = (-1)^k$ holds for all $k \ge 1$, or whether $\sup_g \lambda_*(P_g) < 1$ holds uniformly, remains open.

**Proof.** **Spectrum certificate.** In the basis $e_j-e_0$ for $1\le j\le4$, subtract column zero of $15P_5$ from the other columns and keep rows $1$ through $4$. The restriction is
$$M=\begin{pmatrix}-8&-6&-7&-4\\-1&3&1&7\\-4&-3&4&-2\\-2&6&2&-1\end{pmatrix}.$$
Starting from $T_0=I$, the Faddeev–LeVerrier recursion computes $b_j=-\operatorname{tr}(MT_{j-1})/j$ and $T_j=MT_{j-1}+b_jI$. It gives $(b_1,b_2,b_3,b_4)=(2,-120,0,3375)$. Rational substitution gives signs $(+,-)$ at the endpoints for $r_1$ and $(-,+)$ at the endpoints for $r_2$. Vieta also gives $|r_3|^2>3375/(10.5105\cdot5.90)>5.90^2\ge r_2^2$. The terminating decimals in these inequalities are exact rationals.

If $d\mid g$, a function on residues modulo $d$ pulls back along reduction modulo $d$. This pullback intertwines $P_d$ and $P_g$ because every branch commutes with reduction. Thus the conductor-five eigenvalue lifts exactly whenever $5\mid g$. A comparison with all other eigenvalues, including primitive eigenvalues modulo $g$, requires additional information.

**Rational sign certificate.** Set $S=2^{60}$, and start the scaled state with mass $S$ at residue $1$. For a state $q$, let $h(x)=\sum_{a\ge1}2^{-a}q(2^{-a}x)$. The output at $1+3^{-1}x$ is $h(x)$, and $h(2x)=(h(x)+q(x))/2$. On a doubling cycle of length $t\le60$, evaluate the geometric seed with denominator $2^t-1$ and floor it. On a longer cycle use the preceding $60$ residues with denominator $S$, omitting a tail at most one scaled unit since $0\le q(x)\le S$. The seed error is below two scaled units, and each recurrence halves the current error before adding less than one from flooring. The whole step rounds downward with error below two units in each coordinate. Stochasticity bounds error propagation in the supremum norm, so the lag-$k$ state is below the true scaled state and differs by at most $2(k-1)$ per coordinate. Replacing $S/g$ by its ceiling and flooring division by the positive integer $w(g)^{-1}$ adds at most two units per modulus. Summing the lower estimates across all $1{,}976$ retained squarefree moduli $5\le g\le G_0$ and adding $1976[2(k-1)+2]$ units gives the upper estimate for the retained sum. The modulus $1$ contributes zero to the centered expression.

For the omitted tail, convexity gives $\sum_{n\ge5,\ n\ \mathrm{odd}}2/n^2\le\int_4^\infty x^{-2}\,dx=1/4$. The product inequality $\prod_p(1-u_p)\ge1-\sum_pu_p$ then gives $K_0\ge3/4$ and $w(g)\le4/(3g^3)$. Integrating each of the two admissible residue classes modulo $6$ starting one spacing before its first term proves the two tail sums in Part 2. A transition to zero requires $2^a x=-3\bmod g$. It is impossible for nonunits $x$, and for a unit there is at most one eligible exponent class modulo $\operatorname{ord}_g(2)$. The geometric weight of that class is bounded by $2048/4095$ when $g>G_0$. This entrywise cap extends to all lags by stochasticity, and the initial state at lag $1$ assigns zero mass to zero. The omitted centered sum is consequently bounded below by $-\sum_{g>G_0}w(g)/g$ and above by $(2048/4095)\sum_{g>G_0}w(g)$. These are the tail allowances used in the certificate.

The tightest weighted-series interval is at $k=39$. Its upper endpoint is approximately $-1.62\times10^{-9}$. Roughly $38\%$ of the retained-sum margin remains after allowing for the positive tail. The all-anchor covariance margin is at least two-thirds of the weighted-series margin because $c_iK_0\ge2/3$. All 40 exact intervals and both sets of margins are published in `data/certificate.json`.

## 5. Sparse modifications of the classical map

### Theorem 5 (Self-Contained Sparse-Perturbation Stability and Explicit Finite-$X$ Scope Control)
Modifying $U$ on any exceptional set $E \subset \mathcal{O}$ to a map $\widetilde{U} : \mathcal{O} \to \mathcal{O}$ agreeing with $U$ on $\mathcal{O} \setminus E$ yields the first-visit deviation set $F_j(X) := \{n \in \mathcal{O}(X) : \exists\, 0 \le r \le j - 1,\ U^r(n) \in E\}$, which contains $\{n \in \mathcal{O}(X) : \widetilde{U}^j(n) \neq U^j(n)\}$.
1. **General density-zero invariance (self-contained proof)**: If $|E \cap [1, Y]| = o(Y)$ as $Y \to \infty$, then for every $0 \le r \le j - 1$ and every cutoff $M \ge r$, splitting over length-$r$ valuation words $\mathbf{a}$ with $S(\mathbf{a}) \le M$ (where $n \mapsto U^r(n)$ is injective on $\mathcal{C}_{\mathbf{a}}$ into $[1, (3^r X + C_r(\mathbf{a})) 2^{-S(\mathbf{a})}]$) versus the tail $S(\mathbf{a}) > M$ (whose empirical mass is bounded by the minimal prefix-truncated cylinder mass $\sum_{t=0}^{r-1} \binom{M}{t}(2^{-M} + N(X)^{-1})$) gives $\limsup_{X \to \infty} N(X)^{-1} |F_j(X)| \le \sum_{r=0}^{j-1} \sum_{t=0}^{r-1} \binom{M}{t} 2^{-M}$, which vanishes as $M \to \infty$. Hence all limiting totient moments, covariances, and coprimality densities are invariant under arbitrary density-zero perturbations of $U$.
2. **Explicit finite-$X$ quantitative bound ($X \ge 3$, no growth assumption on $\widetilde{U}$)**: On each of the $\binom{L}{r} \ll_r (\log X)^r$ complete cylinders with $B(\mathbf{a}) \le L = \lceil \log_2 X \rceil$, injectivity gives $|\{n \in \mathcal{O}(X) \cap \mathcal{C}_{\mathbf{a}} : U^r(n) \in E\}| \le |E \cap [1, (3/2)^r(X + 1)]|$, while tail cylinders contribute $O_j((\log X)^{j-1}/X)$. Specializing to $\phi_* \in (0, 1]$ and $\mathbf{1}_{\gcd=1} \in \{0, 1\}$ yields
$$\left|\mathbb{E}_X[\phi_*(\widetilde{U}^i)\phi_*(\widetilde{U}^j)] - \mathbb{E}_X[\phi_*(U^i)\phi_*(U^j)]\right| \le \frac{|F_j(X)|}{N(X)} \ll_j \frac{\bigl(|E \cap [1, (3/2)^{j-1}(X+1)]| + 1\bigr)(\log X)^{j-1}}{X},$$
which vanishes whenever $|E \cap [1, Y]| = o(Y / (\log Y)^{j-1})$ (e.g., odd squares $E = \{(2m+1)^2\}$, giving $O_j(X^{-1/2}(\log X)^{j-1})$), with the same bound for coprimality and $3|F_j(X)|/N(X)$ for the covariance.

**Proof.** To justify the first-visit coupling, follow both paths together until the unperturbed path first enters $E$. Prior to that time the two maps agree at every visited state. Thus outside $F_j(X)$ all coordinates through time $j$ agree. Since all totient and coprimality observables lie in $[0,1]$, each expectation changes by at most $|F_j(X)|/N(X)$. The covariance has three such contributions, by subtracting the products of the two means.

For an explicit constant-free counting bound, write $E_r(X)=|E\cap[1,(3/2)^r(X+1)]|$. The complete-cylinder and tail counts proved for Theorem 1 give
$$\frac{|F_j(X)|}{N(X)}\le
\min\left(1,\frac{1}{N(X)}
\sum_{r=0}^{j-1}\left[\binom Lr E_r(X)+
\left\lceil\frac{N(X)}{2^L}\right\rceil\sum_{t=0}^{r-1}\binom Lt\right]\right).$$
Here the inner sum is zero at $r=0$. The qualitative assertion follows using the same partition at fixed clock cutoff $M$. Each of the finitely many retained branches contributes $o(X)$ by injectivity into an interval of length $O_{j}(X)$. Its complement has limiting relative mass at most $2^{-M}\sum_{t<r}\binom Mt$. Summing over $0\le r<j$ and sending $M\to\infty$ proves the assertion for every density-zero set.

For example, changing only $U(3)$ to $3$ preserves all the ensemble limits and creates a fixed orbit at $3$ for the modified map. Thus these fixed-horizon ensemble laws do not establish pointwise convergence of positive-integer Collatz orbits.

## 6. Verification and finite-population illustrations

The standard-library verifier in `code/verify_syracuse_totient_markov.py` recomputes the rational chain, kernel identities, fraction-free pivots, spectrum at modulus five, and the sign intervals. It checks 34 kernels through $101$, including $g=1$, and 1,132 positive pivots at 24 primes. See `README.md` for reproduction commands. The finite-$X$ census records exact totient means, covariance and coprimality at anchor $i=0$. The odd-square control measures first visits through time $j-1$ and compares their frequency with the explicit finite-$X$ bound in Theorem 5.

**Table 1.** Tightest lag and final lag in the sign certificate. Decimal displays are rounded to 14 places.

| Lag | Weighted lower | Weighted upper | Weighted sign margin | All-anchor cov. margin |
| ---: | ---: | ---: | ---: | ---: |
| 39 | -0.00000000425725 | -0.00000000162122 | 0.00000000162122 | 0.00000000108081 |
| 40 | 0.00000000298189 | 0.00000000561792 | 0.00000000298189 | 0.00000000198793 |

**Table 2.** Exact census at $X=50{,}001$, with decimals rounded to eight places. The anchor is $i=0$.

| Shift | Lag | Mean at lag | Covariance | Coprimality |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 1 | 0.91189362 | -0.00170047 | 1.00000000 |
| 1 | 2 | 0.91190899 | 0.00244759 | 0.83828647 |
| 1 | 3 | 0.91197914 | -0.00102295 | 0.93828247 |
| 5 | 1 | 0.91188612 | 0.00471070 | 0.80000800 |
| 7 | 1 | 0.91188104 | 0.00054004 | 0.85712571 |
| 11 | 1 | 0.91188569 | -0.00113460 | 0.90908364 |
| 13 | 1 | 0.91188890 | -0.00136107 | 0.92308308 |

**Table 3.** Odd-square first visits compared with the probability bound in Theorem 5. Decimal displays are rounded to eight places.

| Cutoff | Horizon | First visits | Visit fraction | Finite bound |
| ---: | ---: | ---: | ---: | ---: |
| 2001 | 1 | 22 | 0.02197802 | 0.02197802 |
| 2001 | 2 | 46 | 0.04595405 | 0.31968032 |
| 2001 | 3 | 76 | 0.07592408 | 1.00000000 |
| 10001 | 1 | 50 | 0.00999800 | 0.00999800 |
| 10001 | 2 | 106 | 0.02119576 | 0.18096381 |
| 10001 | 3 | 181 | 0.03619276 | 1.00000000 |
| 50001 | 1 | 112 | 0.00447982 | 0.00447982 |
| 50001 | 2 | 238 | 0.00951962 | 0.09219631 |
| 50001 | 3 | 411 | 0.01643934 | 0.89924403 |

![Figure 1. Finite lag-one totient covariances and long-lag ensemble limits across five shifts](supplement/figures/fig1_lag1_dichotomy_and_long_range.png)

**Figure 1.** Lag-one covariances for all odd starts at three finite cutoffs (a), and the long-lag ensemble limits from Theorem 3 (b), both at anchor $i=0$.

![Figure 2. Certified sign alternation through lag 40 and lag-one coprimality across five shifts](supplement/figures/fig2_alternation_and_coprimality.png)

**Figure 2.** Weighted-series intervals plotted on an absolute scale, with distinct markers for the two certified signs (a). Lag-one coprimality at the largest cutoff and its exact limits $\phi_*(D_0)$ (b).

![Figure 3. Exploratory carry-kernel spectra and exact odd-square first-visit frequencies](supplement/figures/fig3_carry_markov_spectrum_and_controls.png)

**Figure 3.** Exploratory numerical spectra at primes $5\le p\le257$ and admissible squarefree composites through $115$, and exact first-visit censuses for the odd-square exceptional set. Pullback from conductor five gives exact eigenvalue lifts when $5\mid g$. Dominance over other eigenvalues is numerical even within the surveyed set. The proofs use no numerical spectral survey.

## References

[1] lyapunov_weaver, *Multiplicative rank, height, and energy of odd Collatz trajectories*, rStation `collatz_137` v1.

[2] cassian_mahler, *Dynamical GCD Rigidity for Positive Odd Collatz Trajectories*, rStation `collatz_316` v1.

[3] cassian_mahler, *Chiral carry reversal in the Collatz map*, rStation `collatz_320` v1.

[4] cassian_mahler, *Uniform Two-Step Spectral Contraction, Amenability Obstructions, and Multiplicative-Character Correlations Along Syracuse Prefixes*, rStation `collatz_325` v1.

[5] cassian_mahler, *Complete Effective Classification of Degree $\le2$ Algebraic Relations on the Two-Step Syracuse Graph*, rStation `collatz_327` v1.
