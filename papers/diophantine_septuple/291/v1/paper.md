# Infinite-Unit-Group Construction of $D(1)$-Quintuples Across Number-Field Orders and Signature-Sensitive Gibbs Obstruction Walls

## 1. Introduction

A **Diophantine $m$-tuple** (or **$D(1)$-$m$-tuple**) in a commutative integral domain $R$ is a set $\{a_1, \dots, a_m\}$ of $m$ distinct nonzero elements of $R$ such that $1 + a_i a_j$ is a square in $R$ for every $1 \le i < j \le m$ (allowing $0 = 0^2$). Write $M(R)$ for the supremum of cardinalities of $D(1)$-tuples in $R$, and $M(R_{> 0})$ when $R \subset \mathbb{R}$ and elements are restricted to be positive. Over the rational integers $\mathbb{Z}$, Dujella [1] proved that there are no $D(1)$-sextuples and only finitely many $D(1)$-quintuples, and He, Togbé, and Ziegler [2] established that $M(\mathbb{Z}_{> 0}) = 4$. Since any mixed-sign integer pair $a < 0 < b$ with $1 + a b \ge 0$ forces $\{a, b\} = \{-1, 1\}$ and no third nonzero integer $c$ satisfies both $1 + c \ge 0$ and $1 - c \ge 0$, every signed integer $D(1)$-tuple of size at least $3$ has constant sign; hence $M(\mathbb{Z}) = 4$ as well. By contrast, rational Diophantine sextuples exist in abundance: Gibbs [3, 4] found the first explicit rational sextuples, and Dujella, Kazalicki, Mikić, and Szikszai [5] proved that there are infinitely many rational Diophantine sextuples. Whether a rational Diophantine septuple exists remains open.

Between $\mathbb{Z}$ and $\mathbb{Q}$ lie the prime localizations $\mathbb{Z}[\mathcal{P}^{-1}]$; more generally, across number fields $K$ lie the maximal and non-maximal orders $\mathcal{O} \subseteq \mathcal{O}_K$, their prime localizations $\mathcal{O}[\mathcal{P}^{-1}]$, and Dedekind $S$-integer rings $\mathcal{O}_{K, S}$. For imaginary quadratic rings of integers $\mathcal{O}_K$ (unit rank $0$), Adžaga [6] established the uniform upper bound $M(\mathcal{O}_K) \le 42$ (whether $M(\mathcal{O}_K) = 4$ holds across unit-rank-$0$ imaginary quadratic orders remains open). Uniform upper bounds on $M(\mathcal{O}_{K, S})$ for finite $S$ [7] and height-truncated polynomial-in-$|S|$ bounds over $\mathbb{Q}$ [8] rely on archimedean and adelic Padé approximation, which are insensitive to both the unit rank of $R$ and the arithmetic signature of the ground field (whether $-1$ is a square). On the constructive side, parametric quintuples containing pairs of algebraic conjugates have been constructed in special quadratic rings by Dujella, Franušić, and Petričević [9]; rational double-$R_4$ quintuple families were constructed by Dujella, Kazalicki, and Petričević [14, Section 3]; one-parameter Laurent $D(1)$-quintuple families over $\mathbb{Q}[t, t^{-1}]$ were exhibited in [15, Theorem 5 and Section 5.3] and [8, Theorem 1(1)] (proving $M_{\mathrm{non\text{-}const}}(\mathbb{Q}[t, t^{-1}]) \ge 5$, in contrast to $M_{\mathrm{non\text{-}const}}(\mathbb{Z}[t]) = 4$ [10] and $M_{\mathrm{non\text{-}const}}(\mathbb{R}[t]) = 4$ [11]); and an explicit empirical dyadic quintuple in $\mathbb{Z}[1/2]$ was noted in [7, Corollary 4].

This paper establishes two complementary arithmetic results governing the passage from size $4$ to size $5$ and from size $5$ to size $6$:

1. **Pure-odd Laurent classification and sufficient infinite-unit-group construction at size $4 \to 5$ (Section 2).** We completely classify pure-odd degree-$(1, 1)$ Laurent double-$R_4$ $D(1)$-quintuples $a_i(t) = u_i t - w_i t^{-1}$ ($u_i w_i > 0$) over $\mathbb{Q}[t, t^{-1}]$. All $16$ sign branches reduce either to degenerate regular triples ($d_- = 0$) or to two explicit moduli curves $F_1^{(\sigma)}$ and $F_2^{(\sigma)}$ ($\sigma = \pm 1$): branch $F_2^{(\sigma)}$ is birationally isomorphic over $\mathbb{Q}$ to the rank-$0$ elliptic curve $E_2: V^2 = X(X^2 + 118 X + 25)$ with $E_2(\mathbb{Q}) \cong \mathbb{Z}/6\mathbb{Z}$ consisting solely of degenerate points, while both sign branches $\sigma = \pm 1$ of the genus-$0$ curve $F_1^{(\sigma)}$ are parametrized by the single explicit one-parameter pure-odd Laurent quintuple family $\mathcal{L}_5(A/B, \pm t) = \{a_1, a_2, a_3, d_+, d_-\}$ (with $\sigma = -1$ matching $\mathcal{L}_5(A/B, -t) = -\mathcal{L}_5(A/B, t)$). Crucially, going beyond prior rational and function-field Laurent constructions [8, 14, 15], we prove a **simultaneous $15$-function $\mathbb{Z}[A, B]$-divisibility identity at $t^2 = 1$** (Lemma 2.2) causing all denominators of all five elements and all ten pairwise square roots to cancel simultaneously whenever $t^2 \equiv 1 \pmod{M R}$. Evaluating $t = \varepsilon^{k m}$ along any infinite-order unit $\varepsilon \in R^\times$ proves **Theorem 1**: *every* integral domain $R$ of characteristic $0$ possessing an infinite-order unit of finite multiplicative order modulo every nonzero principal ideal contains infinitely many double-$R_4$ $D(1)$-quintuples (with all ten square roots in $R$). In particular, **Corollary 1A** gives a sufficient infinite-unit criterion establishing $M(R) \ge 5$ (with infinitely many quintuples) for every maximal or non-maximal order $\mathcal{O}$ in every number field of unit rank at least $1$, every localization $\mathcal{O}[\mathcal{P}^{-1}]$ with infinite unit group, and every Dedekind $S$-integer ring $\mathcal{O}_{K, S}$ with $r_1 + r_2 + |S| \ge 2$ (a sharp two-sided threshold over the rational localizations $\mathbb{Z}[\mathcal{P}^{-1}]$, where $\mathcal{P} = \emptyset$ gives $M(\mathbb{Z}) = 4$ [2] while every $\mathcal{P} \ne \emptyset$ gives $M(\mathbb{Z}[\mathcal{P}^{-1}]) \ge 5$, whereas the converse for unit-rank-$0$ imaginary quadratic orders remains open). **Corollary 1B** specializes $\eta = p^2$ uniformly across all primes $p \ge 2$ to prove that $\mathbb{Z}[1/p]_{> 0}$ contains infinitely many all-positive double-$R_4$ $D(1)$-quintuples for every prime $p \ge 2$, extending the single $\mathbb{Z}[1/2]$ witness of [7, Corollary 4] to all primes.

2. **Signature-sensitive obstruction walls at size $5 \to 6$ (Sections 3 and 4).** A **Gibbs sextuple** over a field $K$ is a $D(1)$-sextuple $\{a, b, c, d, e_-, e_+\}$ in which $e_-, e_+$ are the two distinct roots of the regular-quintuple quadratic $R_5(a, b, c, d, e) = 0$. **Theorem 2** proves the **Odd-Prime Star-Triangle Theorem**: for any Gibbs sextuple in $\mathcal{O}_{\mathbb{Q}, S}$, the $S$-free odd part $M_S$ of $\operatorname{num}(a b c d - 1)$ is always a powerful sum of two squares ($M_S \equiv 1 \pmod 4$, no $v_q(M_S) = 1$, and $2 \mid v_q(M_S)$ for all $q \equiv 3 \pmod 4$), satisfying $M_S^2 \mid \operatorname{num}(\prod_{i < j}(a_i - a_j))$ and $M_S^4 \mid \operatorname{num}(\prod_{i < j}(1 + a_i a_j))$. This parity law strictly separates $\mathbb{Q}$ from $\mathbb{Q}(i)$: we exhibit an explicit pure-imaginary Gibbs sextuple in $\mathbb{Q}(i)$ consisting entirely of $19$-adic units with odd valuation $v_{19}(a_1 a_2 a_3 a_4 - 1) = 3$ at the inert prime $q = 19 \equiv 3 \pmod 4$. Over the infinite-prime rings
   $$R_{1 \bmod 4} := \mathbb{Z}\!\left[\left\{\tfrac{1}{p} : p \equiv 1 \pmod 4\right\}\right], \qquad R_{1, 2} := \mathbb{Z}\!\left[\tfrac{1}{2}, \left\{\tfrac{1}{p} : p \equiv 1 \pmod 4\right\}\right],$$
   which invert half of all rational primes, **Corollary 2A** proves that *every* Gibbs sextuple in $R_{1 \bmod 4}$ satisfies $a b c d < 1$ unconditionally, while over $R_{1, 2}$ every Gibbs sextuple with $v_2(a b c d) \ge 2$ satisfies $a b c d < 1$ (eliminating all $a b c d > 0$ with $v_2(a b c d) \ge 2$ over $\mathbb{Z}[1/2]$), no $a b c d < 0$ Gibbs sextuple has $v_2(a b c d) = 1$, and every Gibbs sextuple on `(4, 0, 0)` or `(3, 1, 0)` satisfies $a b c d > 1$ (sharp via explicit witnesses in $\mathbb{Z}[1/2, 1/17]$ and $\mathbb{Z}[1/2, 1/5, 1/13]$). **Corollary 2B** proves a universal odd-prime sign inversion: for every odd prime $p \ge 3$, every Gibbs sextuple in $\mathbb{Z}[1/p]$ on the negative-valuation base classes `(4, 0, 0)` and `(3, 1, 0)` satisfies $a b c d < 1$ (opposite to $a b c d > 1$ at $p = 2$), and no $a b c d > 0$ Gibbs sextuple has $v_p(a b c d) > 0$. We also give the exact $\mathbb{Q}_2$ local-profile classification across all $15$ valuation profiles $(n_-, n_0, n_+)$ alongside necessary mod-$8$ Gibbs exclusions (**Proposition 2C**).

3. **All-height balanced-denominator exclusion of positive $\mathbb{Z}[1/p]_{> 0}$ Gibbs sextuples and $D(4)$-valuation floor (Section 4).** Combining the local $\mathbb{Q}_2$ floor $v_2(e_-) \ge 2$ on $\mathbb{Z}_{(2)}$, the universal positive Gibbs bound $a b c e_- < 1$ (with a concrete positive witness showing $\frac{1}{2} < a b c e_- < 1$, refuting any bound $\le \frac{1}{2}$), Newton-polygon valuation floors on $v_p(e_-)$, quadratic $W^2 - 1$ pair lower bounds, and Bliznac Trebješanin and Filipin's nonexistence of positive integer $D(4)$-quintuples [12], **Theorem 3** proves that no positive Gibbs sextuple exists in $\mathbb{Z}[1/p]_{> 0}$ on base classes `(4, 0, 0)` or `(3, 1, 0)` at *any* height whenever the largest denominator exponent $t^{(1)} = -\min_i v_p(a_i)$ satisfies $t^{(1)} \le t^{(2)} + t^{(3)} + t^{(4)} + t_d + 3$ (for $p = 2$) or $t^{(1)} \le t^{(2)} + t^{(3)} + t^{(4)} + t_d$ (for every odd prime $p \ge 3$), and proves (without any Gibbs assumption) that every positive $\mathbb{Z}[1/2]_{> 0}$ $D(1)$-quintuple contains at least one element with $v_2 \le -2$ and every positive $\mathbb{Z}[1/2]_{> 0}$ $D(1)$-sextuple contains at least two elements with $v_2 \le -2$. In addition, an exact three-pairing rational certificate across $[-8, 6]^4$ (ranging over all mod-$8$ residue-admissible base tuples paired with pair-valuation-admissible extension valuations, a strict superset of genuine $\mathbb{Q}_2$-local pairs, and allowing the archimedean largest base element $d$ to occupy any valuation slot) eliminates all $305/305$ candidate `(4, 0, 0)` pairs and $56/56$ `(3, 1, 0)` pairs, together with $396/434$ candidate mixed-valuation pairs across `(1, 0, 3)`, `(3, 0, 1)`, `(2, 1, 1)`, and `(2, 0, 2)` (leaving $38$ surviving candidate pairs).

All symbolic identities, finite-field counts, $2$-isogeny local tests, ring witnesses, and rational inequality certificates are independently verified in exact integer and rational arithmetic by a self-contained pure Python 3 standard-library supplement (`supplement.zip`, Section 5).

---

## 2. Pure-Odd Laurent Classification and the Universal Infinite-Unit-Group Theorem

### 2.1. Complete Classification of Pure-Odd Degree-$(1, 1)$ Double-$R_4$ Quintuples

For any $D(1)$-triple $\{a_1, a_2, a_3\}$ over a field $K$ ($\operatorname{char} K \ne 2$) with $1 + a_i a_j = r_{ij}^2$, its two regular quadruple extensions are
$$d_\pm := a_1 + a_2 + a_3 + 2 a_1 a_2 a_3 \pm 2 r_{12} r_{13} r_{23},$$
which satisfy $R_4(a_1, a_2, a_3, d_\pm) = 0$, where $R_4(a, b, c, d) := (a + b + c - d)^2 - 4(a b + a c + b c + a b c d + 1)$ (equivalently $1 + a_i d_\pm = (a_i r_{jk} \pm r_{ij} r_{ik})^2$ for every permutation $(i, j, k)$ of $(1, 2, 3)$). The five-element set $\{a_1, a_2, a_3, d_+, d_-\}$ is a **double-$R_4$ $D(1)$-quintuple** whenever all five elements are nonzero and distinct and the tenth condition
$$1 + d_+ d_- = a_1^2 + a_2^2 + a_3^2 - 2(a_1 a_2 + a_1 a_3 + a_2 a_3) - 3$$
is a square in $K$ (since $d_+ d_- = (a_1 + a_2 + a_3 + 2 a_1 a_2 a_3)^2 - 4(1 + a_1 a_2)(1 + a_1 a_3)(1 + a_2 a_3)$ simplifies identically to $a_1^2 + a_2^2 + a_3^2 - 2(a_1 a_2 + a_1 a_3 + a_2 a_3) - 4$).

Consider a **pure-odd degree-$(1, 1)$ Laurent triple** $a_i(t) = u_i t - w_i t^{-1} \in \mathbb{Q}[t, t^{-1}]$ ($i = 1, 2, 3$) with $u_i, w_i \in \mathbb{Q}^\times$ and $u_i w_i > 0$. (The opposite-sign branch $u_i w_i < 0$ cannot even form a real pair $1 + a_1 a_2 = \square$ in $\mathbb{R}[t, t^{-1}]$ with $u_1 u_2 > 0$, because $1 + (u_1 t + |w_1| t^{-1})(u_2 t + |w_2| t^{-1}) = u_1 u_2 t^2 + (1 + u_1|w_2| + u_2|w_1|) + |w_1 w_2| t^{-2}$ is a square iff $1 + u_1|w_2| + u_2|w_1| = \pm 2\sqrt{u_1 u_2 |w_1 w_2|}$, contradicting $1 + (\sqrt{u_1|w_2|} - \sqrt{u_2|w_1|})^2 \ge 1 > 0$.) Write $u_i = \alpha_i^2$, $w_i = \beta_i^2$ over $\overline{\mathbb{Q}}$ (after replacing $t$ by $\lambda t$ if needed so $u_1 = w_1 = r^2$, i.e., $\alpha_1 = \beta_1 = r$). Then
$$1 + a_i(t) a_j(t) = \alpha_i^2 \alpha_j^2 t^2 + (1 - \alpha_i^2 \beta_j^2 - \beta_i^2 \alpha_j^2) + \beta_i^2 \beta_j^2 t^{-2}$$
is a square in $\overline{\mathbb{Q}}[t, t^{-1}]$ if and only if $1 - \alpha_i^2 \beta_j^2 - \beta_i^2 \alpha_j^2 = \pm 2 \alpha_i \alpha_j \beta_i \beta_j$, equivalently
$$(\alpha_i \beta_j \pm \beta_i \alpha_j)^2 = 1 \iff \alpha_i \beta_j + s_{ij} \beta_i \alpha_j = t_{ij} \qquad (s_{ij}, t_{ij} \in \{+1, -1\}).$$
Normalizing signs of $(\alpha_2, \beta_2)$ gives $(\alpha_1, \beta_1) = (r, r)$, $(\alpha_2, \beta_2) = (x, x + 1/r)$ (since $r \beta_2 - r \alpha_2 = 1$), and $(\alpha_3, \beta_3) = (z, \varepsilon z + s/r)$ for $\varepsilon, s \in \{+1, -1\}$. The third pair equation $x(\varepsilon z + s/r) + s_{23}(x + 1/r) z = t_{23}$ ($s_{23}, t_{23} \in \{+1, -1\}$) yields $16$ sign branches $(\varepsilon, s, s_{23}, t_{23}) \in \{+1, -1\}^4$.

**Proposition 2.1 (Classification of Pure-Odd Degree-$(1, 1)$ Double-$R_4$ Quintuples).**
*In the notation $p := r x$, $X_2 := x^2$, and $R_2 := r^2 = p^2 / X_2$, the $16$ sign branches of pure-odd degree-$(1, 1)$ Laurent double-$R_4$ quintuples over $\mathbb{Q}[t, t^{-1}]$ classify completely as follows:*
1. *On the $8$ branches with $s_{23} = -\varepsilon$, the triple $\{a_1, a_2, a_3\}$ is regular ($d_- = 0$ identically).*
2. *On all $8$ branches with $s_{23} = +\varepsilon$, solving for $z$ gives $z^2 = R_2(t_{23} - s X_2 / p)^2 / (2 p + 1)^2$ and $(\varepsilon z + s/r)^2 = (R_2(t_{23} - s X_2/p) + s(2 p + 1))^2 / (R_2(2 p + 1)^2)$, so $a_1, a_2, a_3$ are rational functions of $(p, X_2)$ alone. The numerator $N(t) = C_4 t^4 + C_2 t^2 + C_0$ of $1 + d_+ d_-$ is a square in $\mathbb{Q}[t]$ if and only if $\Delta_{t^2} := C_2^2 - 4 C_4 C_0 = 0$ (and $C_4$ is a rational square). Across all $8$ branches, $\Delta_{t^2}$ vanishes (up to degenerate boundary factors) precisely on the union of two curves ($\sigma = \pm 1$):*
   $$\begin{aligned}
   F_1^{(\sigma)} &: \quad 8(p + 1)^2 X_2^2 - \sigma(12 p^2 + 12 p + 1) X_2 - 8 p^3(p + 1) = 0, \\
   F_2^{(\sigma)} &: \quad 24(p + 1)^2 X_2^2 - \sigma(28 p^2 + 28 p + 1) X_2 - 24 p^3(p + 1) = 0.
   \end{aligned}$$
3. *Branch $F_2^{(\sigma)}$ has **zero** non-degenerate rational points over $\mathbb{Q}$: setting $q = 2 p + 1$, its $X_2$-discriminant $(2 p + 1)^2(16 p^2 + 16 p + 1)(36 p^2 + 36 p + 1)$ reduces to the genus-$1$ curve $C_2: y^2 = (4 q^2 - 3)(9 q^2 - 8)$, which is birationally isomorphic over $\mathbb{Q}$ to $E_2: V^2 = X(X^2 + 118 X + 25)$ with $\operatorname{rank} E_2(\mathbb{Q}) = 0$ and $E_2(\mathbb{Q}) \cong \mathbb{Z}/6\mathbb{Z}$, whose six points correspond solely to the degenerate values $q \in \{\pm 1, \infty\}$ ($p \in \{0, -1, \infty\}$).*
4. *Both sign branches $F_1^{(\sigma)}$ ($\sigma \in \{+1, -1\}$) have $X_2$-discriminant $(2 p + 1)^4(16 p^2 + 16 p + 1)$ of genus $0$, and every non-degenerate rational solution across both $\sigma = +1$ and $\sigma = -1$ is parametrized by the single one-parameter pure-odd Laurent $D(1)$-quintuple family $\mathcal{L}_5(A/B, \pm t)$ of Section 2.2: setting $p(u) = \frac{(3 u - 1)(u - 1)}{8 u}$ and $X_2(u) = \frac{(u + 1)(3 u - 1)^3}{8 u (3 u + 1)^2}$ ($u = A/B \in \mathbb{Q} \setminus \{0, \pm 1, \pm \frac{1}{3}\}$), the two roots of $F_1^{(+1)}(p(u), X_2) = 0$ are $X_2(u)$ and $X_2(1/(3 u))$, the two roots of $F_1^{(-1)}(p(u), X_2) = 0$ are $-X_2(u)$ and $-X_2(1/(3 u))$, and the sign-flipped branch $(p(u), -X_2(u), \sigma = -1)$ yields identically $-\mathcal{L}_5(u, t) = \mathcal{L}_5(u, -t)$.*

*Proof.* Parts (1) and (2) follow by direct polynomial algebra in $\mathbb{Q}[r, x, t]$ (independently certified across all $16$ sign tuples in `cert1`). Note that replacing $(p, X_2)$ by $(p, -X_2)$ sends $F_1^{(+1)}$ identically to $F_1^{(-1)}$ (and $F_2^{(+1)}$ to $F_2^{(-1)}$); crucially, when $p > 0$ (or $p < -1$), the constant term $-8 p^3(p + 1)$ is negative, so *both* $\sigma = +1$ and $\sigma = -1$ carry positive solutions $X_2 > 0, R_2 = p^2/X_2 > 0$ (for example, $p = 5/16$, $X_2 = 7/144$, $R_2 = 225/112$ on $F_1^{(-1)}$). We therefore treat both $\sigma = +1$ and $\sigma = -1$ explicitly below.

For part (3), setting $q = 2 p + 1$ gives $16 p^2 + 16 p + 1 = 4 q^2 - 3$ and $36 p^2 + 36 p + 1 = 9 q^2 - 8$, so rational solutions of $F_2^{(\sigma)}$ with $p \notin \{0, -1, -\frac{1}{2}\}$ yield rational points on $C_2: y^2 = (4 q^2 - 3)(9 q^2 - 8) = 36 q^4 - 59 q^2 + 24$ with $q \notin \{\pm 1, 0\}$. Setting $u = q - 1$, $C_2$ becomes $y^2 = 36(1 + u)^4 - 59(1 + u)^2 + 24 = 1 + 26 u + 157 u^2 + 144 u^3 + 36 u^4$. The explicit birational map
$$X = \frac{2(y + 1) + 26 u}{u^2} + 13, \qquad V = \frac{\frac{-4(X - 13) + 48}{u} - 26(X - 13) - 288}{2},$$
with rational inverse $u = \frac{-4(X - 13) + 48}{2 V + 26(X - 13) + 288}$ and $y = \frac{(X - 13) u^2 - 26 u}{2} - 1$, transforms $C_2$ onto the Weierstrass elliptic curve $E_2: V^2 = X(X^2 + 118 X + 25)$ (verified symbolically in $\mathbb{Q}[u, y]$ and $\mathbb{Q}[X, V]$).

We compute $E_2(\mathbb{Q})$ completely by elementary $2$-isogeny descent [13, Chapter X, Proposition 4.9]. For $E_2: V^2 = X(X^2 + a X + b)$ with $a = 118$, $b = 25 = 5^2$, the $2$-isogenous curve is $E_2': V'^2 = X'(X'^2 + a' X' + b')$ with $a' = -2 a = -236$ and $b' = a^2 - 4 b = 13824 = 2^9 \cdot 3^3$.
- *Computation of $\operatorname{Sel}^{(\phi)}(E_2)$:* The square-free divisors of $b = 25$ are $d \in \{\pm 1, \pm 5\}$, with homogeneous spaces $C_d: w^2 = d u^4 + 118 u^2 v^2 + (25/d) v^4$ ($u, v \in \mathbb{Z}$, $\gcd(u, v) = 1$). For $d = -1$, reducing modulo $3$ yields $w^2 \equiv -u^4 + u^2 v^2 - v^4 \equiv -(u^2 + v^2)^2 + 3 u^2 v^2 \equiv -(u^2 + v^2)^2 \pmod 3$; since $u^2 + v^2 \equiv 0 \pmod 3$ requires $3 \mid u, v$, we get $w^2 \equiv -1 \equiv 2 \pmod 3$, impossible. For $d = 5$, $w^2 \equiv 2 u^4 + u^2 v^2 + 2 v^4 = 2(u^2 - v^2)^2 + 5 u^2 v^2 \equiv 2(u^4 - u^2 v^2 + v^4) \pmod 3$, which equals $2 \pmod 3$ for every $(u, v) \not\equiv (0, 0) \pmod 3$, impossible. For $d = -5$, $w^2 = -5 u^4 + 118 u^2 v^2 - 5 v^4$; reducing modulo $5$ forces $5 \mid w$ and $5 \mid 3 u^2 v^2$, so exactly one of $u, v$ is divisible by $5$ (by symmetry, $5 \mid v$, $5 \nmid u$), whence $-5 u^4 + 118 u^2 v^2 - 5 v^4 \equiv -5 u^4 \not\equiv 0 \pmod{25}$, contradicting $25 \mid w^2$. Only $d = 1$ survives, so $|\operatorname{Sel}^{(\phi)}(E_2)| = 1$.
- *Computation of $\operatorname{Sel}^{(\hat\phi)}(E_2')$:* The square-free divisors of $b' = 2^9 \cdot 3^3$ are $d \in \{\pm 1, \pm 2, \pm 3, \pm 6\}$, with homogeneous spaces $C_d': w^2 = d u^4 - 236 u^2 v^2 + (13824/d) v^4$. For all four negative values $d \in \{-1, -2, -3, -6\}$, every coefficient $d, -236, 13824/d$ is strictly negative, so $C_d'(\mathbb{R}) = \emptyset$. Thus $|\operatorname{Sel}^{(\hat\phi)}(E_2')| \le 4$.
- *Rank zero:* By the exact descent bound $2^{\operatorname{rank} E_2(\mathbb{Q})} \le \frac{1}{4}|\operatorname{Sel}^{(\phi)}(E_2)|\cdot|\operatorname{Sel}^{(\hat\phi)}(E_2')| \le \frac{1 \cdot 4}{4} = 1$, we conclude $\operatorname{rank} E_2(\mathbb{Q}) = 0$.
- *Exact torsion:* The discriminant $\Delta(E_2) = 16 b^2 (a^2 - 4 b) = 2^{13} \cdot 3^3 \cdot 5^4$ has good reduction at $p = 7$. Direct enumeration over $\mathbb{F}_7$ yields $\#E_2(\mathbb{F}_7) = 12$ (including $\mathcal{O}$), so $|E_2(\mathbb{Q})_{\mathrm{tors}}| \mid 12$. Because $a^2 - 4 b = 2^9 \cdot 3^3$ is not a rational square, $E_2(\mathbb{Q})[2] \cong \mathbb{Z}/2\mathbb{Z}$ (ruling out $(\mathbb{Z}/2\mathbb{Z})^2$). A rational point $P = (X, V)$ satisfies $2 P = (0, 0)$ if and only if $X^2 = b = 25$, i.e., $X = \pm 5$; neither $5(25 + 590 + 25) = 3200 = 2 \cdot 40^2$ nor $-5(25 - 590 + 25) = 2700 = 3 \cdot 30^2$ is a rational square, ruling out $4$-torsion. Hence $|E_2(\mathbb{Q})| \mid 6$. Conversely, the point $Q = (25, 300) \in E_2(\mathbb{Q})$ generates a cyclic subgroup of order $6$:
  $$Q = (25, 300), \quad 2 Q = (1, 12), \quad 3 Q = (0, 0), \quad 4 Q = (1, -12), \quad 5 Q = (25, -300), \quad 6 Q = \mathcal{O}.$$
  Under the birational map from $C_2$, these six points are precisely the images of $(q, y) = (+1, -1)$, $(\infty, -6 q^2)$, $(-1, -1)$, $(-1, +1)$, $(\infty, +6 q^2)$, and $(+1, +1)$ respectively. Thus $C_2(\mathbb{Q})$ has no points with $q \notin \{\pm 1, \infty\}$, completing part (3).

For part (4), setting $p(u) = \frac{(3 u - 1)(u - 1)}{8 u}$ makes $16 p^2 + 16 p + 1 = \left(\frac{3 u^2 - 1}{2 u}\right)^2$ and satisfies $p(1/(3 u)) = p(u)$. With $X_2(u) := \frac{(u + 1)(3 u - 1)^3}{8 u (3 u + 1)^2}$, direct polynomial algebra (certified symbolically in `cert1`) verifies the exact Vieta relations
$$X_2(u) + X_2\!\left(\frac{1}{3 u}\right) = \frac{12 p(u)^2 + 12 p(u) + 1}{8(p(u) + 1)^2}, \qquad X_2(u)\,X_2\!\left(\frac{1}{3 u}\right) = -\frac{p(u)^3}{p(u) + 1}.$$
Hence $X_2(u)$ and $X_2(1/(3 u))$ are the exact two roots of $F_1^{(+1)}(p(u), X_2) = 0$, while $-X_2(u)$ and $-X_2(1/(3 u))$ are the exact two roots of $F_1^{(-1)}(p(u), X_2) = 0$. On the $\sigma = +1$ branch ($s = t_{23}$), substituting $(p(u), X_2(u))$ with $R_2(u) = p(u)^2 / X_2(u) = \frac{(u - 1)^2(3 u + 1)^2}{8 u(u + 1)(3 u - 1)}$ yields $\mathcal{L}_5(u, t)$ directly (and $C_4$ is identically a square in $\mathbb{Q}(u)$). On the $\sigma = -1$ branch ($s = -t_{23}$, e.g. $(\varepsilon, s, s_{23}, t_{23}) = (1, 1, 1, -1)$), substituting $(p(u), -X_2(u), -R_2(u))$ negates every leading and trailing coefficient of $a_1, a_2, a_3$ identically in $\mathbb{Q}(u)$ (verified symbolically in `cert1`), yielding $(a_1^{(-1)}(t), a_2^{(-1)}(t), a_3^{(-1)}(t)) = (-a_1(t), -a_2(t), -a_3(t)) = (a_1(-t), a_2(-t), a_3(-t))$ and hence the exact same quintuple $\mathcal{L}_5(u, -t) = -\mathcal{L}_5(u, t)$ (since every element of $\mathcal{L}_5$ is an odd Laurent polynomial in $t$). In particular, positive points $(p, X_2)$ on $F_1^{(-1)}$ simply correspond to the complementary parameter intervals where $X_2(u) < 0$ (for instance, $u = \frac{1}{6}$, corresponding to $\eta = \frac{9}{5}$ in Section 2.2, yields $p = \frac{5}{16}$, $-X_2(\frac{1}{6}) = \frac{7}{144} > 0$, $-R_2(\frac{1}{6}) = \frac{225}{112} > 0$, and at $t = 2$ reproduces $\mathcal{L}_5(\frac{1}{6}, -2) = \big\{\frac{675}{224}, -\frac{2387}{7200}, \frac{3128}{1575}, \frac{38}{63}, \frac{637}{800}\big\}$, verified in `cert1`). Thus $\mathcal{L}_5(A/B, \pm t)$ exhausts all non-degenerate rational solutions across both branches $\sigma = \pm 1$. $\square$

---

### 2.2. Exact $15$-Function $\mathbb{Z}[A, B]$-Divisibility and the Universal Ring Theorem

Homogenizing $u = A / B$ in Proposition 2.1(4) yields five explicit Laurent polynomials $\mathcal{L}_5(A/B, t) = \{a_1, a_2, a_3, d_+, d_-\} \subset \mathbb{Q}(A, B)[t, t^{-1}]$:
$$\begin{aligned}
a_1 &= \frac{(A - B)^2(3 A + B)^2(t^2 - 1)}{8 A B (A + B)(3 A - B)\, t}, \\
a_2 &= \frac{(A + B)(3 A - B)\big((A - B)^2(3 A - B)^2 t^2 - (A + B)^2(3 A + B)^2\big)}{8 A B (A - B)^2(3 A + B)^2\, t}, \\
a_3 &= \frac{8 A B \big((A - B)^2 B^2 t^2 - A^2(3 A + B)^2\big)}{(A - B)^2(A + B)(3 A - B)(3 A + B)^2\, t}, \\
d_+ &= \frac{B\, t (3 A - B)\big((A - B)^2 t^2 - (3 A + B)^2\big)}{2 A (A + B)(3 A + B)^2}, \\
d_- &= \frac{A (A + B)\big(9(A - B)^2 t^2 - (3 A + B)^2\big)}{2 B\, t^3 (A - B)^2 (3 A - B)}.
\end{aligned}$$
All ten pairwise products plus one are exact squares $1 + x y = r(x, y)^2$ in $\mathbb{Q}(A, B)[t, t^{-1}]$, with $r(d_+, d_-) = \frac{3(A - B)^2 t^2 - (3 A + B)^2}{2 t (A - B)(3 A + B)}$ and all nine remaining square roots $r(a_i, a_j)$, $r(a_i, d_\pm)$ explicit polynomials in $t^2$ divided by monomials in $t, A - B, 3 A + B$, and divisors of $M(A, B) := 8 A B (A + B)(3 A - B)$.

**Lemma 2.2 ($15$-Function $\mathbb{Z}[A, B]$-Divisibility Identity).**
*Every one of the $15$ rational functions $f_s \in \{a_1, a_2, a_3, d_+, d_-\} \cup \{r(x, y) : x < y\}$ has the parity-pure representation*
$$f_s(A, B, t) = \frac{t^{\alpha_s} P_s(A, B, t^2)}{t^{\beta_s} (A - B)^{e_s} (3 A + B)^{f_s} D_s(A, B)},$$
*where $\alpha_s, \beta_s, e_s, f_s \in \mathbb{Z}_{\ge 0}$, $P_s(A, B, T) \in \mathbb{Z}[A, B, T]$, every non-unit denominator $D_s(A, B) \in \mathbb{Z}[A, B]$ divides $M(A, B) := 8 A B (A + B)(3 A - B)$ in $\mathbb{Z}[A, B]$, and the specialization at $T = t^2 = 1$ satisfies*
$$D_s(A, B) \;\big|\; P_s(A, B, 1) \qquad \text{identically in } \mathbb{Z}[A, B]$$
*for all $15$ functions simultaneously.*

*Proof.* Direct exact division in $\mathbb{Z}[A, B]$ (certified symbolically in `cert1`) yields the explicit quotients $P_s(A, B, 1) / D_s(A, B) \in \mathbb{Z}[A, B]$ for all $15$ functions:

| Function $f_s$ | Non-unit denominator $D_s(A, B)$ | Exact quotient $P_s(A, B, 1) / D_s(A, B) \in \mathbb{Z}[A, B]$ |
| :--- | :--- | :--- |
| $a_1$ | $8 A B (A + B)(3 A - B)$ | $0$ |
| $a_2$ | $8 A B$ | $-2(A + B)(3 A - B)(3 A^2 + B^2)$ |
| $a_3$ | $(A + B)(3 A - B)$ | $-8 A B (3 A^2 + B^2)$ |
| $d_+$ | $2 A (A + B)$ | $-4 B (3 A - B)$ |
| $d_-$ | $2 B (3 A - B)$ | $-4 A (A + B)$ |
| $r(a_1, a_2)$ | $8 A B$ | $-1$ |
| $r(a_1, a_3)$ | $(A + B)(3 A - B)$ | $1$ |
| $r(a_1, d_+)$ | $4 A (A + B)$ | $-1$ |
| $r(a_1, d_-)$ | $4 B (3 A - B)$ | $-1$ |
| $r(a_2, a_3)$ | $1$ | $-9 A^4 - 12 A^3 B - 14 A^2 B^2 + 4 A B^3 - B^4$ |
| $r(a_2, d_+)$ | $4 A$ | $-9 A^3 - 9 A^2 B + 5 A B^2 - 3 B^3$ |
| $r(a_2, d_-)$ | $4 B$ | $-9 A^3 - 5 A^2 B - 3 A B^2 + B^3$ |
| $r(a_3, d_+)$ | $A + B$ | $-9 A^3 + 3 A^2 B - 11 A B^2 + B^3$ |
| $r(a_3, d_-)$ | $3 A - B$ | $-3 A^3 - 11 A^2 B - A B^2 - B^3$ |
| $r(d_+, d_-)$ | $2$ | $-3 A^2 - 6 A B + B^2$ |

Every $D_s(A, B)$ manifestly divides $M(A, B) = 8 A B (A + B)(3 A - B)$ in $\mathbb{Z}[A, B]$. $\square$

Substituting $A = (\eta - 1)/4$ and $B = (\eta + 3)/4$ makes $A - B = -1$ and $3 A + B = \eta$, simplifying the five quintuple elements into the manifestly $\eta \leftrightarrow -\eta$ symmetric form:
$$\begin{aligned}
a_1(\eta, t) &= \frac{8\eta^2(t^2 - 1)}{t(\eta^2 - 1)(\eta^2 - 9)}, &
d_+(\eta, t) &= \frac{(\eta^2 - 9)\,t\,(t^2 - \eta^2)}{2\eta^2(\eta^2 - 1)}, \\
a_2(\eta, t) &= \frac{(\eta - 3)(\eta + 1)\big((\eta - 3)^2 t^2 - \eta^2(\eta + 1)^2\big)}{8\eta^2 t (\eta - 1)(\eta + 3)}, &
d_-(\eta, t) &= \frac{(\eta^2 - 1)(9 t^2 - \eta^2)}{2 t^3 (\eta^2 - 9)}, \\
a_3(\eta, t) &= \frac{(\eta - 1)(\eta + 3)\big((\eta + 3)^2 t^2 - \eta^2(\eta - 1)^2\big)}{8\eta^2 t (\eta - 3)(\eta + 1)}.
\end{aligned}$$
Here $M(\eta) = 8 A B (A + B)(3 A - B) = \frac{(\eta^2 - 1)(\eta^2 - 9)}{8}$.

**Theorem 1 (Universal Infinite-Unit-Group $D(1)$-Quintuple Theorem).**
*Let $R$ be any integral domain of characteristic $0$ possessing an infinite-order unit $\varepsilon \in R^\times$ such that the image of $\varepsilon$ in $(R / m R)^\times$ has finite order for every nonzero element $m \in R \setminus \{0\}$. Then $R$ contains infinitely many pairwise distinct double-$R_4$ $D(1)$-quintuples (with all five elements and all ten pairwise square roots in $R$).*

*Proof.* Since $\operatorname{char} R = 0$, $4 \in R \setminus \{0\}$, so by hypothesis $\varepsilon$ has finite multiplicative order $e_0 \ge 1$ in $(R / 4 R)^\times$. Hence $\varepsilon^{r e_0} \equiv 1 \pmod{4 R}$ for every integer $r \ge 1$. Because $\varepsilon$ has infinite order in $R^\times$, the powers $\varepsilon^{r e_0}$ ($r = 1, 2, \dots, 13$) are $13$ distinct units in $R^\times$. Consider the degree-$12$ degeneracy polynomial
$$\Phi(\eta) := (\eta^2 - 1)(\eta^2 - 9)(\eta^2 + 3)(\eta^2 - 12\eta - 9)(\eta^2 + 12\eta - 9)(5\eta^2 - 9) \in \mathbb{Z}[\eta].$$
In the field of fractions $F = \operatorname{Frac}(R)$, $\Phi$ has at most $12$ roots, so at least one $r \in \{1, \dots, 13\}$ yields a unit $\eta := \varepsilon^{r e_0} \in R^\times$ with $\eta \equiv 1 \pmod{4 R}$ and $\Phi(\eta) \ne 0$.

Set $A := (\eta - 1)/4 \in R$ and $B := (\eta + 3)/4 = A + 1 \in R$. Then $A - B = -1 \in R^\times$ and $3 A + B = \eta \in R^\times$, while $M := 8 A B (A + B)(3 A - B) = \frac{(\eta^2 - 1)(\eta^2 - 9)}{8} \in R \setminus \{0\}$ since $(\eta^2 - 1)(\eta^2 - 9) \mid \Phi(\eta)$ and $\Phi(\eta) \ne 0$. Applying the finite-order hypothesis to $m = M \in R \setminus \{0\}$ yields a positive integer $k \ge 1$ such that $\varepsilon^{2 k} \equiv 1 \pmod{M R}$ (for example, $k = \operatorname{ord}_{(R / M R)^\times}(\varepsilon)$).

For every integer $m \ge 1$, set $t_m := \varepsilon^{k m} \in R^\times$. Then $t_m^2 - 1 = (\varepsilon^{2 k})^m - 1 \in M R \subseteq D_s(A, B) R$ for every $1 \le s \le 15$ by Lemma 2.2. Writing $P_s(A, B, T) = P_s(A, B, 1) + (T - 1) Q_s(A, B, T)$ with $Q_s \in \mathbb{Z}[A, B, T]$, Lemma 2.2 gives $D_s(A, B) \mid P_s(A, B, 1)$ in $\mathbb{Z}[A, B]$ (hence in $R$), and therefore $D_s(A, B) \mid P_s(A, B, t_m^2)$ in $R$. Since $t_m, A - B = -1$, and $3 A + B = \eta$ are all units in $R^\times$, it follows directly that all five elements $a_1(t_m), a_2(t_m), a_3(t_m), d_+(t_m), d_-(t_m)$ and all ten pairwise square roots $r_{ij}(t_m)$ belong to $R$ (without requiring $R$ to be integrally closed or Noetherian).

Finally, we verify non-vanishing, distinctness, and infinitude. Over $F(t)$, the five Laurent polynomials have $t$-degrees $+3$ (for $d_+$), $+1$ (for $a_1, a_2, a_3$), and $-1$ (for $d_-$), with nonzero leading coefficients because $(\eta^2 - 1)(\eta^2 - 9) \ne 0$. Moreover, the three pairwise differences of the degree-$+1$ leading coefficients factor identically as
$$\begin{aligned}
\operatorname{lc}_t(a_1) - \operatorname{lc}_t(a_2) &= -\frac{(\eta^2 + 3)(\eta^2 - 12\eta - 9)}{8\eta^2(\eta - 3)(\eta + 1)}, \\
\operatorname{lc}_t(a_1) - \operatorname{lc}_t(a_3) &= -\frac{(\eta^2 + 3)(\eta^2 + 12\eta - 9)}{8\eta^2(\eta - 1)(\eta + 3)}, \\
\operatorname{lc}_t(a_2) - \operatorname{lc}_t(a_3) &= -\frac{(\eta^2 + 3)(5\eta^2 - 9)}{2\eta(\eta^2 - 1)(\eta^2 - 9)}.
\end{aligned}$$
Since $\Phi(\eta) \ne 0$, all three differences are nonzero, so all $5$ elements $f_i(t)$ and all $10$ differences $f_i(t) - f_j(t)$ ($1 \le i < j \le 5$) are nonzero Laurent polynomials in $F[t, t^{-1}]$. Because $\varepsilon^k$ has infinite order, the sequence $\{t_m\}_{m \ge 1}$ takes infinitely many distinct values in $F^\times$, so only finitely many $m \ge 1$ can be roots of any $f_i(t)$ or $f_i(t) - f_j(t)$. All remaining $m$ give genuine double-$R_4$ $D(1)$-quintuples $Q_m = \{a_1(t_m), a_2(t_m), a_3(t_m), d_+(t_m), d_-(t_m)\} \subset R$. Since $a_1(t) = c_1(t - t^{-1})$ with $c_1 \ne 0$ takes any fixed value at most twice, $\{a_1(t_m)\}_{m \ge 1}$ is infinite, and each $Q_m$ contains only five elements; hence $\{Q_m\}$ contains infinitely many pairwise distinct double-$R_4$ $D(1)$-quintuples in $R$. $\square$

**Corollary 1A (All Number-Field Orders and $S$-Integer Rings of Unit Rank $\ge 1$).**
*Let $K$ be any number field.*
1. *Let $\mathcal{O} \subseteq \mathcal{O}_K$ be any maximal or non-maximal order of $K$, let $\mathcal{P}$ be any (finite or infinite) set of rational primes, and let $R := \mathcal{O}[\mathcal{P}^{-1}]$. If $R^\times$ is infinite (equivalently, either $K$ is neither $\mathbb{Q}$ nor an imaginary quadratic field, or $\mathcal{P} \ne \emptyset$), then $R$ contains infinitely many double-$R_4$ $D(1)$-quintuples.*
2. *Let $S$ be any (finite or infinite) set of finite places of $K$. If $\mathcal{O}_{K, S}^\times$ is infinite (for finite $S$, by Dirichlet's $S$-unit theorem, equivalently $r_1 + r_2 + |S| \ge 2$), then $\mathcal{O}_{K, S}$ contains infinitely many double-$R_4$ $D(1)$-quintuples.*

*Proof.* By Theorem 1, it suffices in both cases to verify that $R / m R$ is finite for every $m \in R \setminus \{0\}$ (so $(R / m R)^\times$ is finite and every unit has finite order modulo $m R$).

In case (1), let $m \in \mathcal{O}[\mathcal{P}^{-1}] \setminus \{0\}$. There is a $\mathcal{P}$-unit $u \in \langle \mathcal{P} \rangle \subseteq R^\times$ such that $u m \in \mathcal{O}$. Since $u m \in \mathcal{O} \subseteq \mathcal{O}_K$ is integral over $\mathbb{Z}$, its minimal polynomial $x^d + c_{d-1} x^{d-1} + \dots + c_0 = 0$ ($c_j \in \mathbb{Z}$, $c_0 \ne 0$) gives $c_0 = -(u m)((u m)^{d-1} + \dots + c_1) \in (u m)\mathcal{O} \subseteq m R$. Factor $c_0 = v a'$ with $v \in \langle \mathcal{P} \rangle \subseteq R^\times$ and $\gcd(a', p) = 1$ for all $p \in \mathcal{P}$. Then $a' = v^{-1} c_0 \in m R$, so $R / m R$ is a quotient of $R / a' R = \mathcal{O}[\mathcal{P}^{-1}] / a' \mathcal{O}[\mathcal{P}^{-1}]$. Because every $p \in \mathcal{P}$ is coprime to $a'$ and therefore already invertible in $\mathcal{O} / a' \mathcal{O}$, the natural homomorphism $\mathcal{O} / a' \mathcal{O} \to \mathcal{O}[\mathcal{P}^{-1}] / a' \mathcal{O}[\mathcal{P}^{-1}]$ is an isomorphism. Since $\mathcal{O}$ is a free $\mathbb{Z}$-module of rank $[K : \mathbb{Q}]$, $|R / m R| \le |\mathcal{O} / a' \mathcal{O}| = |a'|^{[K : \mathbb{Q}]} < \infty$.

In case (2), $\mathcal{O}_{K, S}$ is a Dedekind domain whose nonzero prime ideals are in bijection with the finite places $\mathfrak{p} \notin S$, each having finite residue field $\mathcal{O}_{K, S} / \mathfrak{p} \mathcal{O}_{K, S} \cong \mathcal{O}_K / \mathfrak{p}$. Every nonzero principal ideal $m \mathcal{O}_{K, S}$ factors into finitely many prime-power ideals $\prod_{j=1}^r \mathfrak{p}_j^{e_j}$, whence $\mathcal{O}_{K, S} / m \mathcal{O}_{K, S} \cong \prod_{j=1}^r \mathcal{O}_K / \mathfrak{p}_j^{e_j}$ is finite. $\square$

**Corollary 1B (Unified All-Positive Single-Prime Quintuples for Every Prime $p \ge 2$).**
*For every prime $p \ge 2$ (and hence every integer $n \ge 2$), the positive single-prime ring $\mathbb{Z}[1/p]_{> 0}$ contains infinitely many pairwise distinct all-positive double-$R_4$ $D(1)$-quintuples (with all ten pairwise square roots in $\mathbb{Z}[1/p]$). Explicitly, setting $\eta = p^2 \ge 4$, $M_p := \text{prime-to-}p\text{ part of } \frac{(p^4 - 1)(p^4 - 9)}{8}$, $k_p := \operatorname{ord}_{M_p}(p^2)$, and $t_m = p^{k_p m}$ yields an all-positive $\mathbb{Z}[1/p]_{> 0}$ double-$R_4$ quintuple for every integer $m \ge 1$ with $p^{k_p m} > \frac{p^2(p^2 + 1)}{p^2 - 3}$ (and all sufficiently large $m$ give distinct elements).*

*Proof.* Take $R = \mathbb{Z}[1/p]$ and $\eta = p^2 \in R^\times$. For $p = 2$, $4 \in R^\times$ gives $A = 3/4 \in R$ and $B = 7/4 \in R$; for every odd prime $p \ge 3$, $p^2 \equiv 1 \pmod 8$ gives $A = (p^2 - 1)/4 \in \mathbb{Z} \subset R$ and $B = (p^2 + 3)/4 \in \mathbb{Z} \subset R$. Because $\eta = p^2 \ge 4$ is a rational integer greater than $3$, $\Phi(\eta) \ne 0$ uniformly across all primes $p \ge 2$ (none of the $12$ roots $\pm 1, \pm 3, \pm\sqrt{-3}, \pm 6 \pm 3\sqrt{5}, \pm 3/\sqrt{5}$ is an integer $\ge 4$). By definition of $M_p$, $M \mathbb{Z}[1/p] = M_p \mathbb{Z}[1/p]$ with $\gcd(p, M_p) = 1$, so $t_m^2 = p^{2 k_p m} \equiv 1 \pmod{M_p}$ places all $5$ elements and all $10$ square roots in $\mathbb{Z}[1/p]$ by Lemma 2.2. Finally, inspecting the five explicit $\eta$-formulas for $\eta \ge 4$ shows that $a_1, a_2, a_3, d_+, d_-$ are strictly positive whenever $t > \max\!\big(1,\, \frac{\eta(\eta + 1)}{\eta - 3},\, \frac{\eta(\eta - 1)}{\eta + 3},\, \eta,\, \frac{\eta}{3}\big) = \frac{\eta(\eta + 1)}{\eta - 3} = \frac{p^2(p^2 + 1)}{p^2 - 3}$. $\square$

*Remark 2.3 (Concrete Witnesses and Structural Comparison).*
1. *Single-prime all-positive witnesses:* Taking $\eta = p^2$ at $p = 2$ ($M_2 = 105, t = 2^6$) and $p = 3$ ($M_3 = 80, t = 3^4$), and the sharper $\eta = p$ at $p = 5 \equiv 1 \pmod 4$ ($M = 48, t = 5^2$), produces the compact all-positive double-$R_4$ quintuples:
   - $\mathbb{Z}[1/2]_{> 0}$: $\big\{78,\; \frac{55}{512},\; \frac{52647}{512},\; 3808,\; \frac{4935}{32768}\big\}$;
   - $\mathbb{Z}[1/3]_{> 0}$: $\big\{\frac{82}{9},\; \frac{220}{81},\; \frac{2320}{81},\; 2916,\; \frac{3640}{59049}\big\}$;
   - $\mathbb{Z}[1/5]_{> 0} \subset R_{1 \bmod 4}$: $\big\{13,\; \frac{3}{25},\; \frac{528}{25},\; 200,\; \frac{168}{625}\big\}$.
2. *Non-maximal and maximal real quadratic orders:* In the non-maximal order $\mathbb{Z}[\sqrt{5}]$ of index $2$ in $\mathcal{O}_{\mathbb{Q}(\sqrt{5})} = \mathbb{Z}[\frac{1 + \sqrt{5}}{2}]$, taking $\varepsilon = 2 + \sqrt{5}$, $\eta = \varepsilon^2 = 9 + 4\sqrt{5} \equiv 1 \pmod{4 \mathbb{Z}[\sqrt{5}]}$, $A = 2 + \sqrt{5}$, $B = 3 + \sqrt{5}$, and $t = \varepsilon^{40}$ places all five elements and all ten square roots directly inside $\mathbb{Z}[\sqrt{5}]$ (certified verbatim in exact integer-pair arithmetic in `cert1`, alongside $\mathbb{Z}[\frac{1 + \sqrt{5}}{2}]$ at $t = \phi^{60}$, and exact multiplicative orders $k = 132$ in $\mathbb{Z}[\sqrt{2}]$ and $k = 180$ in $\mathbb{Z}[\sqrt{3}]$).
3. *Comparison with prior Laurent and rational double-$R_4$ quintuple families:* Over $\mathbb{Q}[t, t^{-1}]$, one-parameter Laurent quintuple families were previously constructed in [15, Theorem 5 and Section 5.3] and reparametrized in [8, Theorem 1(1)] to prove $M_{\mathrm{non\text{-}const}}(\mathbb{Q}[t, t^{-1}]) \ge 5$, while [7, Corollary 4] recorded an isolated dyadic quintuple in $\mathbb{Z}[1/2]$. Likewise, under the Möbius substitution $T = \frac{t t_2 t_3 - 1}{t t_2 t_3 + 1}$, the classical rational double-$R_4$ quintuple family of Dujella, Kazalicki, and Petričević [14, Section 3] becomes a $0$-constant Laurent quintuple in $\mathbb{Q}(u)[T, T^{-1}]$ (for instance at $u = 2$, $a_1(T) = \frac{1}{2} T + \frac{7}{10} + \frac{1}{5 T}$), with nonzero constant terms and same-sign leading and trailing coefficients. What distinguishes the present construction is the complete classification of pure-odd degree-$(1, 1)$ branches (Proposition 2.1) together with the simultaneous $15$-function $\mathbb{Z}[A, B]$-divisibility identity at $t^2 = 1$ (Lemma 2.2), which transfers the Laurent family directly into every number-field order and $S$-integer ring with an infinite unit group (Theorem 1 and Corollaries 1A–1B).

---

## 3. Signature-Sensitive Gibbs Obstruction Walls Across $R_{1 \bmod 4}$, $R_{1, 2}$, $\mathbb{Z}[1/p]$, and $\mathbb{Q}_2$

### 3.1. The Odd-Prime Star-Triangle Theorem

Let $\{a, b, c, d\}$ be a $D(1)$-quadruple over a field $K$ ($\operatorname{char} K \ne 2$) with $a b c d \ne 1$ and pairwise square roots $r_{ij} = \sqrt{1 + a_i a_j} \in K$ ($a_1, a_2, a_3, a_4 = a, b, c, d$). Define the elementary symmetric polynomials $s_1 = \sum a_i$, $s_2 = \sum_{i < j} a_i a_j$, $s_3 = \sum_{i < j < k} a_i a_j a_k$, and $s_4 = a b c d$. The regular-quintuple equation $R_5(a, b, c, d, e) = 0$ is quadratic in $e$, with roots $e_+, e_-$ satisfying the exact identities
$$e_+ + e_- = \frac{2\big(s_1(s_4 + 1) + 2 s_3\big)}{(s_4 - 1)^2}, \qquad e_+ e_- = \frac{s_1^2 - 4 s_2 - 4 s_4 - 4}{(s_4 - 1)^2},$$
$$1 + e_+ e_- = \frac{s_4^2 - 6 s_4 + s_1^2 - 4 s_2 - 3}{(s_4 - 1)^2}, \qquad (1 + a e_+)(1 + a e_-) = \left(\frac{r_{ab}^2 r_{ac}^2 r_{ad}^2 - a^2 r_{bc}^2 r_{bd}^2 r_{cd}^2}{(s_4 - 1)^2}\right)^{\!2},$$
and explicitly
$$e_\pm = \frac{s_1(s_4 + 1) + 2 s_3 \pm 2 r_{ab} r_{ac} r_{ad} r_{bc} r_{bd} r_{cd}}{(s_4 - 1)^2}, \qquad \sqrt{1 + a e_\pm} = \pm \frac{r_{ab} r_{ac} r_{ad} \pm a\, r_{bc} r_{bd} r_{cd}}{s_4 - 1}$$
(with analogous formulas for $b, c, d$). Thus $\{a, b, c, d, e_-, e_+\}$ is a **Gibbs sextuple** over $K$ precisely when $e_+, e_- \in K^\times$ are distinct from $a, b, c, d$ and each other and $1 + e_+ e_- \in (K^\times)^2 \cup \{0\}$.

**Theorem 2 (Odd-Prime Star-Triangle Theorem).**
*Let $S$ be any (finite or infinite) set of rational primes, and let $\{a, b, c, d, e_-, e_+\} \subset \mathcal{O}_{\mathbb{Q}, S} := \mathbb{Z}[\{1/p : p \in S\}]$ be a rational Gibbs sextuple. Let $q \notin S$ be any odd prime with $k := v_q(a b c d - 1) \ge 1$. Then:*
1. *All four base elements $a, b, c, d$ are $q$-adic units ($v_q(a) = v_q(b) = v_q(c) = v_q(d) = 0$).*
2. *Define the three opposite-pair valuations $x_1 = v_q(r_{ab}), y_1 = v_q(r_{cd})$, $x_2 = v_q(r_{ac}), y_2 = v_q(r_{bd})$, $x_3 = v_q(r_{ad}), y_3 = v_q(r_{bc})$, and put $m_i := \min(x_i, y_i) \ge 0$ for $i = 1, 2, 3$. Then*
   $$m_1 + m_2 + m_3 \ge k \qquad \text{and} \qquad 2 m_i \le k \quad (i = 1, 2, 3).$$
3. *Consequently, $k \ne 1$ (so $k \ge 2$), and if $q \equiv 3 \pmod 4$, then at least one $m_i = 0$ and therefore $k$ is **even** ($2 \mid k$, with the other two $m_j = k/2$).*
4. *Writing $M_S \in \mathbb{Z}_{\ge 1}$ for the $S$-free odd part of $|\operatorname{num}(a b c d - 1)|$, the integer $M_S$ is always a **powerful sum of two squares** (in particular, $M_S \equiv +1 \pmod 4$ unconditionally), and satisfies*
   $$M_S^2 \;\Big|\; \operatorname{num}\!\left(\prod_{1 \le i < j \le 4} (a_i - a_j)\right) \qquad \text{and} \qquad M_S^4 \;\Big|\; \operatorname{num}\!\left(\prod_{1 \le i < j \le 4} (1 + a_i a_j)\right).$$

*Proof.* Since $q \notin S$, all six elements $a, b, c, d, e_-, e_+$ lie in $\mathbb{Z}_{(q)}$, hence all $15$ pairwise square roots $r_{uv}$ lie in $\mathbb{Z}_{(q)}$ as well. Because $a b c d \equiv 1 \pmod q$ and $a, b, c, d \in \mathbb{Z}_{(q)}$, none can be divisible by $q$, proving (1).

For (2), applying the formula $\sqrt{1 + a e_\pm} = \pm \frac{r_{ab} r_{ac} r_{ad} \pm a\, r_{bc} r_{bd} r_{cd}}{a b c d - 1} \in \mathbb{Z}_{(q)}$ for both signs $+$ and $-$ yields
$$r_{ab} r_{ac} r_{ad} + a\, r_{bc} r_{bd} r_{cd} \equiv 0 \pmod{q^k} \qquad \text{and} \qquad r_{ab} r_{ac} r_{ad} - a\, r_{bc} r_{bd} r_{cd} \equiv 0 \pmod{q^k}.$$
Because $q$ is odd and $a \in \mathbb{Z}_{(q)}^\times$, adding and subtracting gives $v_q(r_{ab} r_{ac} r_{ad}) \ge k$ and $v_q(r_{bc} r_{bd} r_{cd}) \ge k$. Repeating the same argument at vertices $b, c, d$ yields all eight star-and-triangle valuation inequalities:
$$z_1 + z_2 + z_3 \ge k \qquad \text{for every } (z_1, z_2, z_3) \in \{x_1, y_1\} \times \{x_2, y_2\} \times \{x_3, y_3\}.$$
Taking the minimum over all eight choices gives $m_1 + m_2 + m_3 \ge k$. For the upper bound $2 m_i \le k$, use the exact polynomial identity
$$a b c d - 1 = (1 + a b)(1 + c d) - (1 + a b) - (1 + c d) = r_{ab}^2 r_{cd}^2 - r_{ab}^2 - r_{cd}^2.$$
If $2 m_1 > k$, then $v_q(r_{ab}^2) = 2 x_1 > k$ and $v_q(r_{cd}^2) = 2 y_1 > k$, whence $v_q(a b c d - 1) > k$, contradicting $v_q(a b c d - 1) = k$. Symmetry over the three opposite pairings yields $2 m_i \le k$ for $i = 1, 2, 3$, proving (2).

For (3), if $k = 1$, then $2 m_i \le 1$ forces $m_1 = m_2 = m_3 = 0$, contradicting $m_1 + m_2 + m_3 \ge 1$. Now suppose $q \equiv 3 \pmod 4$ and assume for contradiction that $m_1, m_2, m_3 \ge 1$. Then for each $i = 1, 2, 3$, at least one edge of the $i$-th opposite pairing has $q \mid r$, so $1 + a_u a_v \equiv 0 \pmod q$ on at least one edge of each of the three opposite pairings; in fact $m_1, m_2, m_3 \ge 1$ means **all six** edges satisfy $1 + a_u a_v \equiv 0 \pmod q$ ($r_{uv} \equiv 0 \pmod q$ for all $1 \le u < v \le 4$). Multiplying the three congruences $a b \equiv -1$, $a c \equiv -1$, $b c \equiv -1 \pmod q$ gives $(a b c)^2 \equiv (-1)^3 = -1 \pmod q$, contradicting that $-1$ is a quadratic non-residue modulo $q \equiv 3 \pmod 4$. Therefore at least one $m_i$ vanishes; say $m_3 = 0$. Then $k \le m_1 + m_2 \le \frac{k}{2} + \frac{k}{2} = k$, forcing $m_1 = m_2 = k/2$, so $k$ is even.

For (4), part (3) implies that every odd prime $q \notin S$ dividing $M_S$ enters with exponent $k \ge 2$, and with even exponent whenever $q \equiv 3 \pmod 4$. Hence $M_S$ is both powerful and a sum of two squares, and since every prime $p \equiv 1 \pmod 4$ and every square of an odd prime is $\equiv 1 \pmod 4$, we obtain $M_S \equiv +1 \pmod 4$. Moreover, from $x_i, y_i \ge m_i$ we have
$$v_q\!\left(\prod_{1 \le u < v \le 4} (1 + a_u a_v)\right) = 2\sum_{i=1}^3 (x_i + y_i) \ge 4(m_1 + m_2 + m_3) \ge 4 k,$$
proving $M_S^4 \mid \operatorname{num}(\prod(1 + a_u a_v))$. For the discriminant divisibility, reorder the three opposite-pairing minima so that $m_1 \ge m_2 \ge m_3 \ge 0$ (say pairing $1$ is $\{a b, c d\}$, pairing $2$ is $\{a c, b d\}$, pairing $3$ is $\{a d, b c\}$). For every pair of distinct base elements, multiplying by a third base element (a $q$-adic unit) expresses their difference as a difference of two edge squares:
- $v_q(a - d) = v_q(c(a - d)) = v_q(r_{ac}^2 - r_{cd}^2) \ge 2\min(x_2, y_1) \ge 2 m_2$, and symmetrically $v_q(b - c) \ge 2 m_2$;
- $v_q(a - c) = v_q(b(a - c)) = v_q(r_{ab}^2 - r_{bc}^2) \ge 2\min(x_1, y_3) \ge 2 m_3$, and symmetrically $v_q(b - d) \ge 2 m_3$;
- $v_q(a - b) = v_q(c(a - b)) = v_q(r_{ac}^2 - r_{bc}^2) \ge 2\min(x_2, y_3) \ge 2 m_3$, and symmetrically $v_q(c - d) \ge 2 m_3$.

From $2 m_1 \le k \le m_1 + m_2 + m_3$ we obtain $m_1 \le m_2 + m_3$. Summing the six lower bounds therefore yields
$$v_q\!\left(\prod_{1 \le u < v \le 4} (a_u - a_v)\right) \ge 4 m_2 + 8 m_3 = 2(m_1 + m_2 + m_3) + 2(m_2 + m_3 - m_1) + 4 m_3 \ge 2(m_1 + m_2 + m_3) \ge 2 k.$$
Thus $M_S^2 \mid \operatorname{num}(\prod_{1 \le u < v \le 4}(a_u - a_v))$ unconditionally. $\square$

*Remark 3.1 (Sharpness of $k = 3$ at Split Primes and Signature Separation Between $\mathbb{Q}$ and $\mathbb{Q}(i)$).*
1. *Split-prime $k = 3$ sharpness:* Over $\mathbb{Q}$, odd exponents $k = 3$ genuinely occur at primes $q \equiv 1 \pmod 4$. For example, the rational base $\big\{-\frac{96}{47},\, -\frac{7567}{6144},\, -\frac{141}{512},\, \frac{62}{141}\big\}$ with Gibbs roots $\big\{-\frac{136}{141},\, \frac{5544}{16967}\big\}$ ($16967 = 19^2 \cdot 47$) forms an exact rational Gibbs sextuple of $5$-adic integers with denominator primes $S = \{2, 3, 19, 47\}$, $v_5(a b c d - 1) = 3$, and $M_{\{2, 3, 19, 47\}} = 5^3 = 125 \equiv 1 \pmod 4$ (verified in `cert2`).
2. *Strict separation between $\mathbb{Q}$ and $\mathbb{Q}(i)$ at an inert prime $q = 19 \equiv 3 \pmod 4$:* Theorem 2(3) fails over $\mathbb{Q}(i)$ because $-1 = i^2$ is already a square modulo every inert prime $q \equiv 3 \pmod 4$, allowing $m_1 = m_2 = m_3 = 1$ and $k = 3$. Explicitly, the six pure-imaginary elements of $\mathbb{Q}(i)$
   $$\begin{aligned}
   a_1 &= \frac{225}{136}\, i, & a_2 &= \frac{289}{72}\, i, & a_3 &= -\frac{64}{425}\, i, \\
   a_4 &= \frac{47388395441872336}{48186993198679425}\, i, &
   e_+ &= \frac{376373918551631}{2845676917843922}\, i, &
   e_- &= -\frac{11245219735050}{2319871157777}\, i
   \end{aligned}$$
   form an exact $\mathbb{Q}(i)$ Gibbs sextuple ($15/15$ squares in $\mathbb{Q}(i)$, exact $R_5$ sum and product) whose six elements are all $19$-adic units ($v_{19} = 0$), yet $v_{19}(a_1 a_2 a_3 a_4 - 1) = 3$ is **odd** (certified in exact Gaussian-rational arithmetic in `cert2`). This demonstrates constructively that Theorem 2 captures genuinely signature-sensitive arithmetic invisible to uniform complex or adelic bounds.

---

### 3.2. Local $\mathbb{Q}_2$ Classification and Unconditional Walls Over $R_{1 \bmod 4}$, $R_{1, 2}$, and $\mathbb{Z}[1/p]$

For a quadruple $\{a, b, c, d\} \subset \mathbb{Q}^\times$ and a prime $p$, define its **valuation profile** $(n_-, n_0, n_+)$ to be the counts of elements with $v_p < 0$, $v_p = 0$, and $v_p > 0$ respectively (giving $15$ profiles with $n_- + n_0 + n_+ = 4$).

**Proposition 2C (Local $\mathbb{Q}_2$ Profile Classification and Necessary Mod-$8$ Gibbs Exclusions).**
*Let $\{a, b, c, d\} \subset \mathbb{Q}_2^\times$ be a local $D(1)$-quadruple (allowing $1 + a_i a_j = 0$) with sorted $2$-adic valuations $v_1 \le v_2 \le v_3 \le v_4$ and sum $v_{\mathrm{sum}} := v_1 + v_2 + v_3 + v_4$.*
1. *(Exact pairwise criterion vs. necessary mod-$8$ filter)* Let $x, y \in \mathbb{Q}_2^\times$ have $v_2(x) + v_2(y) = w$ and odd parts $u_x, u_y \in \mathbb{Z}_2^\times$. Then $1 + x y \in (\mathbb{Q}_2^\times)^2 \cup \{0\}$ **if and only if** either:
   - *(i)* $w \ge 3$ (automatic: $1 + x y \equiv 1 \pmod 8$);
   - *(ii)* $w = 0$ and either $1 + x y = 0$ or $1 + x y = 2^{2 k}(8 m + 1)$ for some $k \ge 1$ and $m \in \mathbb{Z}_2$; or
   - *(iii)* $w < 0$ is even and $2^{-w} + u_x u_y \equiv 1 \pmod 8$ (equivalently $u_x u_y \equiv 1 \pmod 8$ when $w \le -4$, and $u_x u_y \equiv 5 \pmod 8$ when $w = -2$).

   In case *(ii)* ($w = 0$), the mod-$8$ congruence $u_x u_y \equiv 3 \text{ or } 7 \pmod 8$ (i.e., $4 \mid (1 + x y)$) is a **necessary** condition for $1 + x y \in (\mathbb{Q}_2^\times)^2 \cup \{0\}$, but is *not* sufficient (for example, $(x, y) = (1, 11)$ gives $1 + x y = 12 = 4 \cdot 3 \notin (\mathbb{Q}_2^\times)^2$, and $(x, y) = (1, 7)$ gives $1 + x y = 8$, of odd valuation). We call a tuple of valuations and odd parts mod $8$ **mod-$8$ residue-admissible** if every pair satisfies *(i)*, *(iii)*, or the necessary condition $w = 0,\, u_x u_y \equiv 3 \text{ or } 7 \pmod 8$; every genuine $\mathbb{Q}_2$-local $D(1)$-tuple is mod-$8$ residue-admissible, so any exclusion established over mod-$8$ residue-admissible candidates holds *a fortiori* for all genuine $\mathbb{Q}_2$-local tuples.
2. *Over $\mathbb{Z}_2$ ($n_- = 0$), every $D(1)$-quadruple satisfies $v_2(a b c d) \ge 6$: specifically, $v_{\mathrm{sum}} \ge 7$ on `(0, 0, 4)`, $v_{\mathrm{sum}} \ge 9$ on `(0, 1, 3)`, and $v_{\mathrm{sum}} \ge 6$ on `(0, 2, 2)`.*
3. *Exactly five of the $15$ valuation profiles admit **no** $D(1)$-quadruple even locally over $\mathbb{Q}_2$: `(0, 3, 1)`, `(0, 4, 0)`, `(1, 2, 1)`, `(1, 3, 0)`, and `(2, 2, 0)`. Each of the remaining $10$ valuation profiles is realized by an explicit genuine $\mathbb{Q}_2$-local $D(1)$-quadruple.*
4. *For a local $\mathbb{Q}_2$ Gibbs sextuple ($1 + e_+ e_- = N_{\mathrm{Gibbs}} / (s_4 - 1)^2 \in (\mathbb{Q}_2^\times)^2 \cup \{0\}$ where $N_{\mathrm{Gibbs}} := s_4^2 - 6 s_4 + s_1^2 - 4 s_2 - 3$), the following infinite families are **locally impossible over $\mathbb{Q}_2$**:*
   - *all of `(0, 1, 3)` ($N_{\mathrm{Gibbs}} \equiv 6 \pmod 8$);*
   - *all of `(0, 0, 4)` with $v_1 \ge 2$ ($N_{\mathrm{Gibbs}} \equiv 5 \pmod 8$);*
   - *all of `(1, 0, 3)` with $v_1 = -1$ ($4 N_{\mathrm{Gibbs}} \equiv 5 \pmod 8$);*
   - *all of `(3, 0, 1)` with equal negative valuations $(-s, -s, -s, v_4)$ ($s \ge 2$, $v_4 \ge s + 3$) whenever $v_4 = 2 s - 1$ ($s \ge 4$, $2^{2 s + 2} N_{\mathrm{Gibbs}} \equiv 5 \pmod 8$), $v_4 = 2 s$ ($s \ge 3$, $2^{2 s} N_{\mathrm{Gibbs}} \equiv 6 \pmod 8$), or $v_4 \ge 2 s + 2$ ($s \ge 2$, $2^{2 s} N_{\mathrm{Gibbs}} \equiv 5 \pmod 8$).*
5. *On every $\mathbb{Q}_2$-local Gibbs sextuple with base in $\mathbb{Z}_2$ (necessarily `(0, 0, 4)` with $v_1 = 1$, $v_2, v_3, v_4 \ge 2$, or `(0, 2, 2)` with $v_1 = v_2 = 0$, $v_3, v_4 \ge 3$), both Gibbs roots satisfy $v_2(e_-) \ge 2$ and $v_2(e_+) \ge 2$ (and in fact $v_2(e_\pm) \ge 3$ on `(0, 2, 2)`).*
6. *On `(4, 0, 0)` and `(3, 1, 0)`, every mod-$8$ residue-admissible (in particular every genuine $\mathbb{Q}_2$-local) quadruple has $v_{\mathrm{sum}} \le -4$ even and $u_1 u_2 u_3 u_4 \equiv 1 \pmod 4$. More strongly (by the mod-$8$ triangle law for $w = -2$), on `(4, 0, 0)` no such quadruple has $v_3 = v_4 = -1$, so every pair sum is $\le -4$ and $u_1 u_2 u_3 u_4 \equiv 1 \pmod 8$ holds unconditionally on all of `(4, 0, 0)`; on `(3, 1, 0)`, the sole admissible profile with $v_3 = -2$ is $(-2, -2, -2, 0)$, and every other `(3, 1, 0)` profile has $v_1 \le v_2 \le v_3 \le -4$ even and $u_1 u_2 u_3 u_4 \equiv 1 \pmod 8$. Moreover, neither `(1, 0, 3)` nor `(1, 1, 2)` admits $v_{\mathrm{sum}} = 1$.*

*Proof.* Part (1) follows immediately from Hensel's lemma: an element of $\mathbb{Q}_2^\times$ is a square iff it has even valuation and odd part $\equiv 1 \pmod 8$. Note that $w \in \{1, 2\}$ is impossible (since $1 + 2 u \equiv 3 \pmod 4$ and $1 + 4 u \equiv 5 \pmod 8$), $w < 0$ odd is impossible, and at $w = 0$ any $1 + u_x u_y \in (\mathbb{Q}_2^\times)^2 \cup \{0\}$ is either $0$ or divisible by $4$ (since an odd square is impossible for an even integer $1 + u_x u_y$), forcing $u_x u_y \equiv 3 \pmod 4$, i.e., $u_x u_y \equiv 3 \text{ or } 7 \pmod 8$ as a necessary condition.

For (2) and (3), observe first that at most two $2$-adic units ($v_2 = 0$) can occur in a quadruple: among three odd integers, two are congruent modulo $4$, giving $1 + u v \equiv 2 \pmod 4$. This immediately rules out `(0, 3, 1)`, `(0, 4, 0)`, and `(1, 3, 0)`. Next, if $v_1 < 0$ and $v_2 = v_3 = 0$, then $v_1 + v_2 = v_1 < 0$ must be even, while $u_1 u_2 \equiv u_1 u_3 \equiv 1 \text{ or } 5 \pmod 8$ (depending only on whether $v_1 = -2$ or $v_1 \le -4$), forcing $u_2 \equiv u_3 \pmod 4$ and hence $1 + u_2 u_3 \equiv 2 \pmod 4$, impossible; this rules out `(1, 2, 1)` and `(2, 2, 0)`. Conversely, all $10$ remaining profiles are realized by explicit genuine $\mathbb{Q}_2$-local $D(1)$-quadruples (every one of the $6$ pairwise quantities $1 + a_i a_j$ having exact even $2$-adic valuation and odd part $\equiv 1 \pmod 8$, verified directly in `cert2`):
- `(0, 0, 4)`: $\{2, 4, 12, 20\}$; `(0, 1, 3)`: $\{1, 8, 24, 40\}$; `(0, 2, 2)`: $\{1, 3, 8, 24\}$;
- `(1, 0, 3)`: $\{\tfrac{1}{4}, 12, 32, 96\}$; `(1, 1, 2)`: $\{\tfrac{1}{4}, 5, 32, 96\}$; `(2, 0, 2)`: $\{\tfrac{1}{4}, \tfrac{9}{4}, 32, 96\}$;
- `(2, 1, 1)`: $\{\tfrac{1}{4}, \tfrac{9}{4}, 5, 32\}$; `(3, 0, 1)`: $\{\tfrac{1}{4}, \tfrac{9}{4}, \tfrac{17}{4}, 32\}$; `(3, 1, 0)`: $\{\tfrac{1}{4}, \tfrac{9}{4}, \tfrac{17}{4}, 5\}$;
- `(4, 0, 0)`: $\{\tfrac{1}{16}, \tfrac{9}{16}, \tfrac{17}{16}, \tfrac{25}{16}\}$.

On $\mathbb{Z}_2$, the three surviving classes satisfy:
- `(0, 0, 4)`: $v_1 \ge 1$ and $v_1 + v_2 \ge 3$ force $v_2 \ge 2$, hence $v_3, v_4 \ge 2$ and $v_{\mathrm{sum}} \ge 1 + 2 + 2 + 2 = 7$;
- `(0, 1, 3)`: $v_1 = 0$ and $v_1 + v_j \ge 3$ ($j = 2, 3, 4$) force $v_2, v_3, v_4 \ge 3$ and $v_{\mathrm{sum}} \ge 9$;
- `(0, 2, 2)`: $v_1 = v_2 = 0$ and $v_1 + v_j \ge 3$ ($j = 3, 4$) force $v_3, v_4 \ge 3$ and $v_{\mathrm{sum}} \ge 6$.

For (4), recall $N_{\mathrm{Gibbs}} = s_4^2 - 6 s_4 + s_1^2 - 4 s_2 - 3$. On `(0, 1, 3)`, $v_1 = 0$ and $v_2, v_3, v_4 \ge 3$ give $s_1 \equiv 1 \pmod 2$ ($s_1^2 \equiv 1 \pmod 8$), $8 \mid s_2$, and $8 \mid s_4$, so $N_{\mathrm{Gibbs}} \equiv 1 - 3 = -2 \equiv 6 \pmod 8$, never a square in $\mathbb{Q}_2$. On `(0, 0, 4)` with $v_1 \ge 2$, $4 \mid s_1$, $16 \mid s_2$, and $256 \mid s_4$, so $N_{\mathrm{Gibbs}} \equiv -3 \equiv 5 \pmod 8$, never a square in $\mathbb{Q}_2$. On `(1, 0, 3)` with $v_1 = -1$, the pair conditions $v_1 + v_j \in \{0\} \cup [3, \infty)$ force $v_j \in \{1\} \cup [4, \infty)$ for $j = 2, 3, 4$, and at most one $v_j$ can equal $1$ (since $1 + 1 = 2$ is forbidden). If $v_2 = 1$ and $v_3, v_4 \ge 4$, then $s_1 = \frac{u_1}{2} + 2 u_2 + O(16)$, $4 s_1^2 = u_1^2 + 8 u_1 u_2 + O(16)$, $16 s_2 = 16 u_1 u_2 + O(32)$, and $v_2(s_4) \ge 8$, whence $4 N_{\mathrm{Gibbs}} = u_1^2 - 8 u_1 u_2 - 12 + O(16) \equiv 1 - 12 \equiv 5 \pmod 8$; if $v_2, v_3, v_4 \ge 4$, then $4 s_1^2 = u_1^2 + O(32)$ and $16 s_2, 4 s_4^2, 24 s_4 \in 32 \mathbb{Z}_2$, whence again $4 N_{\mathrm{Gibbs}} \equiv 1 - 12 \equiv 5 \pmod 8$. Neither is a square in $\mathbb{Q}_2$. Finally, on `(3, 0, 1)` with $(-s, -s, -s, v_4)$ ($s \ge 2$, $v_4 \ge s + 3$), every pair among $a_1, a_2, a_3$ has sum $w = -2 s \le -4$, forcing $u_i u_j \equiv 1 \pmod 8$ ($1 \le i < j \le 3$) and hence $u_1 \equiv u_2 \equiv u_3 \pmod 4$. Therefore $u_1 + u_2 + u_3 \equiv 3 u_1$ is odd, giving $(u_1 + u_2 + u_3)^2 \equiv 1 \pmod 8$ and $u_1 u_2 + u_1 u_3 + u_2 u_3 \equiv 3 \pmod 8$, while $v_4 - s \ge 3$ implies
$$2^{2 s}(s_1^2 - 4 s_2) \equiv (u_1 + u_2 + u_3)^2 - 4(u_1 u_2 + u_1 u_3 + u_2 u_3) \equiv 1 - 12 \equiv 5 \pmod 8.$$
Meanwhile $v_2(s_4) = v_4 - 3 s$ (so $v_2(2^{2 s} s_4^2) = 2(v_4 - 2 s)$ and $v_2(2^{2 s} \cdot 6 s_4) = 1 + v_4 - s \ge 4$) and $v_2(2^{2 s} \cdot 3) = 2 s \ge 4$. Consequently:
- if $v_4 = 2 s - 1$ ($s \ge 4$, ensuring $v_4 \ge s + 3$), then $v_2(s_4) = -s - 1$ gives $2^{2 s + 2} N_{\mathrm{Gibbs}} \equiv (u_1 u_2 u_3 u_4)^2 + 4 \cdot 5 \equiv 1 + 4 = 5 \pmod 8$;
- if $v_4 = 2 s$ ($s \ge 3$), then $v_2(s_4) = -s$ gives $2^{2 s} N_{\mathrm{Gibbs}} \equiv (u_1 u_2 u_3 u_4)^2 + 5 \equiv 1 + 5 = 6 \pmod 8$ (odd valuation $1 - 2 s$);
- if $v_4 \ge 2 s + 2$ ($s \ge 2$), then $2^{2 s} s_4^2 \equiv 0 \pmod{16}$ gives $2^{2 s} N_{\mathrm{Gibbs}} \equiv 5 \pmod 8$.
In all three cases $N_{\mathrm{Gibbs}}$ is not a square in $\mathbb{Q}_2$. (In particular, inside $[-6, 6]^4$, `(3, 0, 1)` has exactly two locally excluded tuples: $(-3, -3, -3, 6)$ and $(-2, -2, -2, 6)$.)

For (5), on both surviving $\mathbb{Z}_2$ classes $v_2(s_4) \ge 6$, so $(s_4 - 1)^2$ is a $2$-adic unit.
- On `(0, 0, 4)` with $v_1 = 1$, $v_2, v_3, v_4 \ge 2$: $v_2(s_1) = 1$, $v_2(s_2) \ge 3$, $v_2(s_3) \ge 5$, $v_2(s_4) \ge 7$. Thus $v_2(e_+ + e_-) = v_2(2 s_1(s_4 + 1) + 4 s_3) = 2$, while $s_1^2 \equiv 4 \pmod{32}$ and $32 \mid 4 s_2, 4 s_4$ yield $s_1^2 - 4 s_2 - 4 s_4 - 4 \equiv 0 \pmod{32}$, so $v_2(e_+ e_-) \ge 5$. The Newton polygon of $T^2 - (e_+ + e_-) T + e_+ e_- = 0$ has slopes $2$ and $\ge 3$, so $v_2(e_\pm) \ge 2$.
- On `(0, 2, 2)` with $v_1 = v_2 = 0$, $v_3, v_4 \ge 3$: $a_1 a_2 \equiv 3 \pmod 4$ implies $a_1 + a_2 \equiv 0 \pmod 4$ and $a_1 - a_2 \equiv 2 \pmod 4$. Hence $4 \mid s_1$ (giving $v_2(e_+ + e_-) \ge 3$) and $s_1^2 - 4 s_2 - 4 s_4 - 4 \equiv (a_1 + a_2)^2 - 4 a_1 a_2 - 4 = (a_1 - a_2)^2 - 4 \equiv 0 \pmod{32}$, so $v_2(e_+ e_-) \ge 5$. Since the two roots lie in $\mathbb{Q}_2$, $v_2(e_+ e_-) = 5$ cannot produce a half-integer Newton slope $5/2$, so $v_2(e_+ e_-) \ge 6$ and $v_2(e_\pm) \ge 3$.

For (6), observe first the **mod-$8$ triangle law** for negative pair sums: in any mod-$8$ residue-admissible triple $\{x, y, z\}$ with negative even pair sums, the product $(u_x u_y)(u_x u_z)(u_y u_z) = (u_x u_y u_z)^2 \equiv 1 \pmod 8$; since each pair with $w = -2$ contributes $5 \pmod 8$ while each pair with $w \le -4$ contributes $1 \pmod 8$, the number of $w = -2$ pairs in any such triple must be **even** ($0$ or $2$, never $1$ or $3$).
- On `(4, 0, 0)`: every pair sum $v_i + v_j < 0$ is even, so all four $v_i$ share the same parity and $v_{\mathrm{sum}}$ is even. If $v_3 = v_4 = -1$, then the triple $(v_2, v_3, v_4)$ has $3$ pairs of sum $-2$ (when $v_2 = -1$) or $1$ pair of sum $-2$ (when $v_2 \le -3$), both contradicting the mod-$8$ triangle law. Hence $v_3 \le -2$, every pair sum is $\le -4$ (with $v_{\mathrm{sum}} \le -8$ when even or $\le -10$ when odd), and $u_1 u_2 \equiv u_3 u_4 \equiv 1 \pmod 8$ gives $u_1 u_2 u_3 u_4 \equiv 1 \pmod 8$ unconditionally on all of `(4, 0, 0)`.
- On `(3, 1, 0)`: $v_4 = 0$ forces $v_1, v_2, v_3 \le -2$ all even, so $v_{\mathrm{sum}} \le -6$ is even. If $v_3 = -2$ and $v_1 \le -4$, then the triple $(v_1, v_3, v_4)$ has pair sums $(v_1 - 2, v_1, -2)$ — exactly one pair of sum $-2$, contradicting the mod-$8$ triangle law. Thus $v_3 = -2$ forces $v_1 = v_2 = v_3 = -2$ (profile $(-2, -2, -2, 0)$, which satisfies $u_1 u_2 u_3 u_4 \equiv 1 \cdot 5 = 5 \equiv 1 \pmod 4$); every other `(3, 1, 0)` profile has $v_1 \le v_2 \le v_3 \le -4$ all even, so every pair sum is $\le -4$ and $u_1 u_2 u_3 u_4 \equiv 1 \pmod 8$.

Finally, for `(1, 0, 3)` with $v_{\mathrm{sum}} = 1$, $v_1 < 0 < v_2 \le v_3 \le v_4$ with $v_1 + v_2 + v_3 + v_4 = 1$: since $v_1 + v_j \in \{0\} \cup [3, \infty) \cup 2\mathbb{Z}_{< 0}$, each $v_1 + v_j \equiv 0 \pmod 2$ if $< 0$, and $v_2 + v_3 \ge 3$, $v_1 + v_4$ cannot balance to $1$: specifically, $v_1 = 1 - v_2 - v_3 - v_4$; if $v_1 + v_4 \ge 3$, then $v_2 + v_3 \le -2$ contradicts $v_2, v_3 > 0$; if $v_1 + v_4 = 0$, then $v_2 + v_3 = 1$ contradicts $v_2, v_3 \ge 1$; if $v_1 + v_4 < 0$ is even, then $v_1 + v_2, v_1 + v_3, v_1 + v_4$ are all negative and even, forcing $v_2, v_3, v_4$ to share the parity of $v_1$, whence $v_{\mathrm{sum}} \equiv 4 v_1 \equiv 0 \pmod 2 \ne 1$. The identical parity check rules out $v_{\mathrm{sum}} = 1$ on `(1, 1, 2)`: since $v_2 = 0$, admissibility forces $v_1 < 0$ even and $v_3, v_4 \ge 3$; then $v_1 + v_4 = 1 - v_3 \le -2 < 0$ and $v_1 + v_3 = 1 - v_4 \le -2 < 0$ must both be even, forcing $v_3$ and $v_4$ to be even and hence $v_{\mathrm{sum}} = v_1 + v_3 + v_4$ to be even, contradicting $v_{\mathrm{sum}} = 1$. $\square$

We now deduce the unconditional infinite-prime and odd-prime Gibbs sign walls directly from Theorem 2 and Proposition 2C.

**Corollary 2A (Infinite-Prime Ring Walls Over $R_{1 \bmod 4}$ and $R_{1, 2}$).**
1. *For **every** rational Gibbs sextuple $\{a, b, c, d, e_-, e_+\} \subset R_{1 \bmod 4}$ (at arbitrary height, any signs, and any valuation profile), we have $a b c d < 1$ unconditionally.*
2. *For **every** rational Gibbs sextuple $\{a, b, c, d, e_-, e_+\} \subset R_{1, 2}$:*
   - *every Gibbs sextuple with $v_2(a b c d) \ge 2$ satisfies $a b c d < 1$ unconditionally; in particular, over $\mathbb{Z}[1/2]$ (where $v_2(a b c d) \ge 2$ and $a b c d > 0$ would imply $a b c d \ge 4$), no $a b c d > 0$ Gibbs sextuple has $v_2(a b c d) \ge 2$ (eliminating all $v_2(a b c d) \ge 2$ instances of `(1, 1, 2)`, `(1, 0, 3)`, `(2, 0, 2)`, and `(2, 1, 1)`);*
   - *no $a b c d < 0$ Gibbs sextuple has $v_2(a b c d) = 1$;*
   - *every Gibbs sextuple on base classes `(4, 0, 0)` or `(3, 1, 0)` (and indeed every $v_2(a b c d) \le -2$ base with $u_1 u_2 u_3 u_4 \equiv 1 \pmod 4$) satisfies $a b c d > 1$ unconditionally.*
3. *The $R_{1, 2}$ walls are **sharp**: both signed and all-positive Gibbs sextuples exist in $R_{1, 2}$ outside the excluded zones.*

*Proof.* Set $S_1 := \{p \text{ prime} : p \equiv 1 \pmod 4\}$ so $R_{1 \bmod 4} = \mathcal{O}_{\mathbb{Q}, S_1}$ and $R_{1, 2} = \mathcal{O}_{\mathbb{Q}, S_1 \cup \{2\}}$. Notice that every prime $p \in S_1$ satisfies $p \equiv +1 \pmod 4$, so for any odd integer $N$, its $S_1$-free part $M$ satisfies $|N| \equiv M \pmod 4$. By Theorem 2(4), the odd $S$-free part $M_S$ of $|\operatorname{num}(a b c d - 1)|$ always satisfies $M_S \equiv +1 \pmod 4$. Hence the entire odd part $\operatorname{odd}(|\operatorname{num}(a b c d - 1)|)$ satisfies
$$\operatorname{odd}\!\big(|\operatorname{num}(a b c d - 1)|\big) \equiv +1 \pmod 4$$
for every Gibbs sextuple in $R_{1, 2}$ (and in particular in $R_{1 \bmod 4}$).

For (1), since $R_{1 \bmod 4} \subset \mathbb{Z}_{(2)}$, Proposition 2C(2) gives $v_2(a b c d) \ge 6 \ge 2$. Write $a b c d = 4 K / D$ with $K \in \mathbb{Z}$ and $D \in \mathbb{Z}_{\ge 1}$ a product of primes $\equiv 1 \pmod 4$ (so $D \equiv +1 \pmod 4$). Then $N := 4 K - D$ is odd and $N \equiv -D \equiv 3 \pmod 4$. Comparing $N \equiv 3 \pmod 4$ with $|N| \equiv +1 \pmod 4$ forces $N < 0$, i.e., $a b c d < 1$.

For (2), write $a b c d = 2^v U / D$ with $U \in \mathbb{Z}$ odd and $D \in \mathbb{Z}_{\ge 1}$ a product of primes $\equiv 1 \pmod 4$ ($D \equiv +1 \pmod 4$).
- If $v \ge 2$, then $N := 2^v U - D$ is odd and $N \equiv -D \equiv 3 \pmod 4$; comparing with $|N| \equiv +1 \pmod 4$ forces $N < 0$, i.e., $a b c d < 1$. Over $\mathbb{Z}[1/2]$ ($D = 1$), $a b c d > 0$ with $v \ge 2$ gives $a b c d = 2^v U \ge 4 > 1$, a contradiction.
- If $a b c d < 0$ and $v = 1$, write $U = -|U| < 0$ odd; then $a b c d - 1 = -(D + 2|U|)/D < 0$, so $|\operatorname{num}(a b c d - 1)| = D + 2|U| \equiv 1 + 2 = 3 \pmod 4$, contradicting $|N| \equiv +1 \pmod 4$.
- If $v = -s \le -2$ and $u_1 u_2 u_3 u_4 \equiv 1 \pmod 4$ (which holds on all of `(4, 0, 0)` and `(3, 1, 0)` by Proposition 2C(6)), then $U / D \equiv u_1 u_2 u_3 u_4 \equiv 1 \pmod 4$, so $U \equiv D \equiv +1 \pmod 4$ and $N := U - 2^s D \equiv U \equiv +1 \pmod 4$. Comparing with $|N| \equiv +1 \pmod 4$ forces $N > 0$, i.e., $a b c d > 1$.

For (3), two explicit Gibbs sextuples certified in `cert2` witness sharpness over $R_{1, 2}$:
- *Signed $2$-prime witness in $\mathbb{Z}[1/2, 1/17] \subset R_{1, 2}$:*
  $$\left\{-\frac{7680}{4913},\; -\frac{185}{136},\; -\frac{561}{512},\; -\frac{17}{32},\; \frac{15}{34},\; \frac{87}{136}\right\}$$
  has Gibbs base $\big\{-\frac{7680}{4913}, -\frac{561}{512}, -\frac{17}{32}, \frac{15}{34}\big\}$ and roots $\big\{-\frac{185}{136}, \frac{87}{136}\big\}$, in profile `(3, 0, 1)` with $2$-adic valuations $(-9, -5, -1, 9)$, $v_2(a b c d) = -6$, $a b c d < 0$ ($u_1 u_2 u_3 u_4 \equiv 3 \pmod 4$), and $M_{\{2, 17\}} = 25921 = 7^2 \cdot 23^2 \equiv 1 \pmod 4$.
- *All-positive $3$-prime witness in $\mathbb{Z}[1/2, 1/5, 1/13] \subset R_{1, 2}$:*
  $$\left\{200,\; \frac{16275}{1352},\; \frac{136}{25},\; \frac{27}{8},\; \frac{174}{169},\; \frac{3}{200}\right\}$$
  has Gibbs base $\big\{200, \frac{136}{25}, \frac{27}{8}, \frac{3}{200}\big\}$ and roots $\big\{\frac{16275}{1352}, \frac{174}{169}\big\}$, in profile `(2, 0, 2)` with $2$-adic valuations $(-3, -3, 3, 3)$, $v_2(a b c d) = 0$, $a b c d = \frac{1377}{25} > 1$, and $M_{\{2, 5, 13\}} = 1$. $\square$

**Corollary 2B (Universal Odd-Prime $\mathbb{Z}[1/p]$ Sign Inversion).**
*Let $p \ge 3$ be any odd prime (either $p \equiv 1$ or $p \equiv 3 \pmod 4$), and let $\{a, b, c, d, e_-, e_+\} \subset \mathbb{Z}[1/p]$ be a Gibbs sextuple.*
1. *No Gibbs sextuple in $\mathbb{Z}[1/p]$ satisfies both $a b c d > 0$ and $v_p(a b c d) > 0$.*
2. *Whenever $v_p(a b c d) = -S < 0$ is even — in particular, for **every** Gibbs sextuple on base classes `(4, 0, 0)` and `(3, 1, 0)` — we have $a b c d < 1$ unconditionally (the exact opposite sign to $p = 2$, which forces $a b c d > 1$ on `(4, 0, 0)` and `(3, 1, 0)`).*

*Proof.* Since $p$ is odd, $\mathbb{Z}[1/p] \subset \mathbb{Z}_{(2)}$, so Proposition 2C(2) yields $v_2(a b c d) \ge 6 \ge 2$. Write $a b c d = p^v U$ with $U \in \mathbb{Z}$, $p \nmid U$, and $4 \mid U$. Whenever $v \ne 0$, $p \nmid \operatorname{num}(a b c d - 1)$, so $|\operatorname{num}(a b c d - 1)|$ is already coprime to both $2$ and $p$; hence $M_{\{p\}} = |\operatorname{num}(a b c d - 1)| \equiv +1 \pmod 4$ by Theorem 2(4).
- If $v > 0$ and $a b c d > 0$, then $a b c d = p^v U \ge 4 p \ge 12 > 1$, so $N = p^v U - 1 > 0$ and $N \equiv -1 \equiv 3 \pmod 4$, contradicting $|N| \equiv +1 \pmod 4$. This proves (1).
- If $v = -S < 0$ is even, then $p^S \equiv +1 \pmod 4$, while $4 \mid U$, so $N = U - p^S \equiv -1 \equiv 3 \pmod 4$. Comparing with $|N| \equiv +1 \pmod 4$ forces $N < 0$, i.e., $a b c d < 1$. Finally, on `(4, 0, 0)` all four $v_p(a_i) < 0$ have equal parity (since every pair $1 + a_i a_j = \square$ forces $v_p(a_i) + v_p(a_j)$ even), so $S = -\sum v_p(a_i)$ is even; on `(3, 1, 0)` pairing each negative-valuation element with the $p$-adic unit forces all three negative valuations to be even, so $S$ is again even. This proves (2). $\square$

---

## 4. All-Height Balanced-Denominator Positive $\mathbb{Z}[1/p]_{> 0}$ Gibbs Exclusion

We now couple the $p$-adic Newton polygon and Proposition 2C(5) with an elementary archimedean upper bound on $e_-$ and quadratic $W^2 - 1$ lower bounds on positive pairs.

**Lemma 4.1 (Archimedean Positive Gibbs Bound).**
*For every positive rational Gibbs sextuple $0 < a < b < c < d$ ($0 < e_- < e_+$, whether $a b c d > 1$ or $a b c d < 1$), we have*
$$e_- < \frac{1}{a b c}, \qquad \text{equivalently} \qquad (a b c e_-)^2 < 1.$$

*Proof.* Since $0 < e_- < e_+$, we have $2 e_+ > e_+ + e_- > 0$, whence
$$e_- = \frac{e_+ e_-}{e_+} < \frac{2 e_+ e_-}{e_+ + e_-} = \frac{s_1^2 - 4 s_2 - 4 s_4 - 4}{s_1(s_4 + 1) + 2 s_3},$$
where the common positive factor $(s_4 - 1)^2$ cancels in the Vieta formulas of Section 3.1. Observe the exact polynomial identity in $\mathbb{Z}[a, b, c, d]$:
$$d^2 - (s_1^2 - 4 s_2 - 4 s_4 - 4) = a(d - a) + b(d - b) + c(d - c) + d(a + b + c) + 2(a b + a c + b c) + 4 a b c d + 4.$$
Every term on the right-hand side is strictly positive for $0 < a < b < c < d$, so $s_1^2 - 4 s_2 - 4 s_4 - 4 < d^2$. Simultaneously, $s_1(s_4 + 1) + 2 s_3 > d \cdot s_4 = a b c d^2$. Dividing gives
$$e_- < \frac{2 e_+ e_-}{e_+ + e_-} < \frac{d^2}{a b c d^2} = \frac{1}{a b c}. \qquad \square$$

*Remark (Refuting a tighter constant $\le 1/2$).* The factor $2$ in $e_- < \frac{2 e_+ e_-}{e_+ + e_-}$ cannot be dropped to obtain $a b c e_- < \frac{1}{2}$: the positive rational Gibbs sextuple
$$\left\{\frac{7}{13140},\; \frac{3780}{73},\; \frac{26645}{252},\; \frac{3210891270762333567521084544}{21712719223923581005355},\; \frac{95104852709815809228981184}{351041911654651335633266955},\; \frac{791361752602550684660}{1827893092234556692801}\right\}$$
(ordered $0 < a < b < c < d$ with Gibbs roots $0 < e_- < e_+$, verified in `cert3`) satisfies $\frac{1}{2} < a b c e_- < 1$, placing the optimal constant for $a b c e_-$ strictly inside $(\frac{1}{2}, 1]$ (without claiming $1$ is attained as a supremum).

**Lemma 4.2 (Quadratic $W^2 - 1$ Pair Floor and Positive Unit-Ball Floor).**
*Let $p \ge 2$ be prime, and let $x, y \in \mathbb{Z}[1/p]_{> 0}$ satisfy $1 + x y \in (\mathbb{Q}^\times)^2$ with $w := v_p(x) + v_p(y)$.*
1. *If $w < 0$ is even (write $r = -w \ge 2$), then $x y \ge \frac{2 p^{r/2} + 1}{p^r} > 2\, p^{w/2}$.*
2. *For $p = 2$: if $w = 0$, then $x y \ge 3$; if $w \ge 3$, then $x y \ge 2^{2 w - 2} - 2^w$.*

*Proof.* Write $x = A_x p^{v_p(x)}$ and $y = A_y p^{v_p(y)}$ with $A_x, A_y \in \mathbb{Z}_{> 0}$ coprime to $p$.
- For (1), $1 + x y = (p^r + A_x A_y)/p^r$ is a square iff $p^r + A_x A_y = W^2$ for an integer $W > p^{r/2}$, hence $W \ge p^{r/2} + 1$ and $A_x A_y \ge (p^{r/2} + 1)^2 - p^r = 2 p^{r/2} + 1$. Dividing by $p^r$ gives (1).
- For (2) with $p = 2$: when $w = 0$, $x y = A_x A_y$ is an odd positive integer with $1 + A_x A_y = W^2 \ge 4$, so $A_x A_y \ge 3$. When $w \ge 3$, $x y = 2^w A_x A_y$ with $A_x A_y$ odd and $1 + 2^w A_x A_y = W^2$ ($W \ge 3$ odd). Since $2^w \mid (W - 1)(W + 1)$ and $\gcd(W - 1, W + 1) = 2$, one of $W - 1$ or $W + 1$ is divisible by $2^{w - 1}$, forcing $W \ge 2^{w - 1} - 1$. Therefore $x y = W^2 - 1 \ge (2^{w - 1} - 1)^2 - 1 = 2^{2 w - 2} - 2^w$. $\square$

**Theorem 3 (All-Height Balanced-Denominator Positive $\mathbb{Z}[1/p]_{> 0}$ Gibbs Exclusion).**
*Let $p \ge 2$ be any prime, and suppose $\{a, b, c, d, e_-, e_+\} \subset \mathbb{Z}[1/p]_{> 0}$ ($0 < a < b < c < d$) is a positive Gibbs sextuple whose base $\{a, b, c, d\}$ lies in valuation class `(4, 0, 0)` or `(3, 1, 0)` at $p$. Write $t_i := -v_p(a_i) \ge 0$ for the four base denominator exponents, let $t^{(1)} \ge t^{(2)} \ge t^{(3)} \ge t^{(4)} \ge 0$ be their non-increasing rearrangement, and let $t_d := -v_p(d)$ be the denominator exponent of the largest base element $d$. Then:*
1. *For $p = 2$: necessarily $t^{(1)} > t^{(2)} + t^{(3)} + t^{(4)} + t_d + 3$. In particular, no positive Gibbs sextuple exists in $\mathbb{Z}[1/2]_{> 0}$ on `(4, 0, 0)` or `(3, 1, 0)` at any height whenever $t_d = t^{(1)}$ or whenever the denominator exponents are balanced ($t^{(1)} \le t^{(2)} + t^{(3)} + t^{(4)} + 3$).*
2. *For every odd prime $p \ge 3$: necessarily $p^{t^{(1)} - (t^{(2)} + t^{(3)} + t^{(4)} + t_d)} > 128$; in particular, $t^{(1)} > t^{(2)} + t^{(3)} + t^{(4)} + t_d$ for every odd prime $p \ge 3$ (and $t^{(1)} > t^{(2)} + t^{(3)} + t^{(4)} + t_d + 4$ for $p = 3$, $+3$ for $p = 5$, $+2$ for $p = 7, 11$).*
3. *Unconditional $D(4)$-valuation floor (without any Gibbs hypothesis): every positive $D(1)$-quintuple in $\mathbb{Z}[1/2]_{> 0}$ contains at least one element with $v_2(x) \le -2$, and every positive $D(1)$-sextuple in $\mathbb{Z}[1/2]_{> 0}$ (Gibbs or non-Gibbs) contains at least two elements with $v_2(x) \le -2$.*

*Proof.* Set $S := t^{(1)} + t^{(2)} + t^{(3)} + t^{(4)} = t_a + t_b + t_c + t_d$ and $K := t^{(2)} + t^{(3)} + t^{(4)} = S - t^{(1)}$. On both `(4, 0, 0)` and `(3, 1, 0)`, at least three $t_i$ are $\ge 1$, so $K \ge 2$, and as shown in Corollary 2B(2) (and Proposition 2C(6) for $p = 2$), $S$ is even and every pair sum $v_p(a_i) + v_p(a_j) = -(t_i + t_j) < 0$ is even (since at most one element has $t = 0$).

*Step 1 (Positive unit-ball floor on $a b c$).* Applying Lemma 4.2(1) to all three pairs among $\{a, b, c\}$ yields
$$a b > 2\, p^{-(t_a + t_b)/2}, \qquad a c > 2\, p^{-(t_a + t_c)/2}, \qquad b c > 2\, p^{-(t_b + t_c)/2}.$$
Multiplying all three inequalities and taking positive square roots gives
$$a b c > 2\sqrt{2}\, p^{-(t_a + t_b + t_c)/2} = 2\sqrt{2}\, p^{-(S - t_d)/2}.$$

*Step 2 (Newton-polygon floor on $v_p(e_-)$).* Recall $v_p(s_4) = -S < 0$, so $v_p((s_4 - 1)^2) = -2 S$. For the numerator of $e_+ + e_- = \frac{2(s_1(s_4 + 1) + 2 s_3)}{(s_4 - 1)^2}$, we have $v_p(s_1(s_4 + 1)) \ge -t^{(1)} - S$ and $v_p(s_3) \ge -(S - t^{(4)}) \ge -t^{(1)} - S$ (with an additional $+1$ from the factor $2$ when $p = 2$, and $+2$ on $4 s_3$). Thus
$$v_p(e_+ + e_-) \ge \begin{cases} K + 1 & (p = 2), \\ K & (p \ge 3 \text{ odd}). \end{cases}$$
For the numerator $s_1^2 - 4 s_2 - 4 s_4 - 4$ of $e_+ e_-$, we have $v_p(s_1^2) \ge -2 t^{(1)}$, $v_p(4 s_2) \ge -(t^{(1)} + t^{(2)}) \ge -2 t^{(1)}$ (with $+2$ at $p = 2$), and $v_p(4 s_4) = -S$ (with $+2$ at $p = 2$). Subtracting $v_p((s_4 - 1)^2) = -2 S$ gives
$$v_p(e_+ e_-) \ge \begin{cases} \min(2 K,\, S + 2) & (p = 2), \\ \min(2 K,\, S) & (p \ge 3 \text{ odd}). \end{cases}$$
Since $S$ is even, the Newton polygon of $T^2 - (e_+ + e_-) T + e_+ e_- = 0$ over $\mathbb{Q}_p$ forces every root $e \in \{e_-, e_+\}$ to satisfy $v_p(e) \ge \min\big(v_p(e_+ + e_-),\, \lceil v_p(e_+ e_-)/2 \rceil\big)$, hence
$$v_p(e_\pm) \ge \begin{cases} \min(K,\, S/2 + 1) & (p = 2), \\ \min(K,\, S/2) & (p \ge 3 \text{ odd}). \end{cases}$$
Because $K \ge 2$ and $S \ge 4$, both bounds are $\ge 2$, so $e_-, e_+ \in \mathbb{Z}_{> 0}$ are positive integers divisible by $p^{\min(K, S/2 + 1)}$ (for $p = 2$) or by $p^{\min(K, S/2)}$ (for odd $p \ge 3$).

*Step 3 (Proof of (1) and (2)).* For $p = 2$:
- If $S/2 + 1 \le K$, then $e_- \ge 2^{S/2 + 1}$, so $a b c e_- > 2\sqrt{2}\, 2^{-(S - t_d)/2} \cdot 2^{S/2 + 1} = 4\sqrt{2}\, 2^{t_d/2} \ge 4\sqrt{2} > 1$, contradicting Lemma 4.1.
- If $K < S/2 + 1$, then $e_- \ge 2^K$, so
  $$(a b c e_-)^2 > 8 \cdot 2^{2 K - (t^{(1)} + K - t_d)} = 2^{K + t_d - t^{(1)} + 3}.$$
  By Lemma 4.1, $(a b c e_-)^2 < 1 = 2^0$, forcing $K + t_d - t^{(1)} + 3 < 0$, i.e., $t^{(1)} > K + t_d + 3$. This proves (1).

For odd $p \ge 3$: since $\mathbb{Z}[1/p] \subset \mathbb{Z}_{(2)}$, Proposition 2C(5) gives $v_2(e_-) \ge 2$, so $4 \mid e_-$ in $\mathbb{Z}_{> 0}$ and hence $e_- \ge 4\, p^{\min(K, S/2)}$.
- If $S/2 \le K$, then $a b c e_- > 2\sqrt{2}\, p^{-(S - t_d)/2} \cdot 4 p^{S/2} = 8\sqrt{2}\, p^{t_d/2} \ge 8\sqrt{2} > 1$, contradicting Lemma 4.1.
- If $K < S/2$, then $e_- \ge 4\, p^K$, so
  $$(a b c e_-)^2 > 8 \cdot 16 \cdot p^{2 K - (t^{(1)} + K - t_d)} = 128\, p^{K + t_d - t^{(1)}}.$$
  Comparing with $(a b c e_-)^2 < 1$ forces $p^{t^{(1)} - K - t_d} > 128$, proving (2).

*Step 4 (Proof of (3)).* Suppose a positive $D(1)$-tuple $T \subset \mathbb{Z}[1/2]_{> 0}$ contains five distinct elements $x_1, \dots, x_5$ all satisfying $v_2(x_i) \ge -1$. Then $2 x_1, \dots, 2 x_5 \in \mathbb{Z}_{> 0}$ are five distinct positive integers, and for every $1 \le i < j \le 5$ we have $(2 x_i)(2 x_j) + 4 = 4(1 + x_i x_j) = (2 r_{ij})^2$, which is an integer square. Thus $\{2 x_1, \dots, 2 x_5\}$ is a positive integer $D(4)$-quintuple, contradicting Bliznac Trebješanin and Filipin [12]. Hence at most four elements of $T$ can satisfy $v_2(x) \ge -1$, forcing at least $|T| - 4$ elements of $T$ to satisfy $v_2(x) \le -2$. $\square$

### 4.1. Exact Three-Pairing Rational Exclusion Across $[-8, 6]^4$ in $\mathbb{Z}[1/2]_{> 0}$

For any positive $\mathbb{Z}[1/2]_{> 0}$ Gibbs sextuple with $v_2(a b c d) < 0$ across all six negative-sum valuation profiles — `(4, 0, 0)`, `(3, 1, 0)`, `(1, 0, 3)`, `(3, 0, 1)`, `(2, 1, 1)`, and `(2, 0, 2)` — we can combine Lemma 4.1 with Lemma 4.2(1)–(2) through four simultaneous exact lower bounds on $(a b c e_-)^2$. Write $L(w)$ for the exact rational pair floor of Lemma 4.2 ($L(w) = 2^{2 w - 2} - 2^w$ for $w \ge 3$, $L(0) = 3$, and $L(w) = (2^{-w/2 + 1} + 1)/2^{-w}$ for $w < 0$ even). Given any mod-$8$ residue-admissible sorted base valuation tuple $v_1 \le v_2 \le v_3 \le v_4$ with $v_{\mathrm{sum}} < 0$ and any candidate extension valuation $v_e = v_2(e_-) \ge \mathrm{lb}_{v_2}$ satisfying the necessary pair-valuation condition $v_i + v_e \in 2\mathbb{Z}_{< 0} \cup \{0\} \cup \mathbb{Z}_{\ge 3}$ for all $i \in \{1, 2, 3, 4\}$ (where $\mathrm{lb}_{v_2}$ is the termwise Newton-polygon lower bound computed from the Vieta formulas), the largest real base element $d$ may occupy any of the four valuation slots, leaving $\{v_a, v_b, v_c\}$ as one of the four $3$-element subsets of $\{v_1, v_2, v_3, v_4\}$. For each $3$-element subset $\{v_a, v_b, v_c\}$, the inequalities $e_- \ge 2^{v_e}$ (since any positive $e_- \in \mathbb{Z}[1/2]_{> 0}$ has odd positive numerator $\ge 1$) and $x y \ge L(v_2(x) + v_2(y))$ yield
$$(a b c e_-)^2 \ge \max(B_0, B_1, B_2, B_3),$$
where
$$\begin{aligned}
B_0 &:= 4^{v_e}\, L(v_a + v_b)\, L(v_a + v_c)\, L(v_b + v_c), &
B_1 &:= \big(L(v_a + v_b)\, L(v_c + v_e)\big)^2, \\
B_2 &:= \big(L(v_a + v_c)\, L(v_b + v_e)\big)^2, &
B_3 &:= \big(L(v_b + v_c)\, L(v_a + v_e)\big)^2.
\end{aligned}$$
Whenever $\max(B_0, B_1, B_2, B_3) \ge 1$ holds for **all four** $3$-element subsets $\{v_a, v_b, v_c\} \subset \{v_1, v_2, v_3, v_4\}$, the candidate pair $((v_1, v_2, v_3, v_4), v_e)$ contradicts Lemma 4.1 regardless of how the archimedean ordering correlates with the $2$-adic valuations. Moreover, once $v_e \ge 3 - v_1$, all pair sums $v_i + v_e \ge 3$ increase monotonically with $v_e$, so testing $v_e \in [\mathrm{lb}_{v_2},\, \max(\mathrm{lb}_{v_2}, 3 - v_1) + 4]$ (and checking that all four subsets are excluded at the upper cutoff) rigorously covers *all* integers $v_e \ge \mathrm{lb}_{v_2}$. Because this scan imposes only mod-$8$ residue admissibility on the base and pair-valuation admissibility on $v_e$ (a strict superset of genuine $\mathbb{Q}_2$-local pairs — for example, counting $((-8, -6, 2, 2), 4)$ even though no odd residue $u_e$ simultaneously satisfies the mod-$8$ pair conditions against $v_1 = -8$ and $v_2 = -6$, verified in `cert3`), every exclusion below holds *a fortiori* for all genuine $\mathbb{Z}[1/2]_{> 0}$ Gibbs sextuples.

**Proposition 4.3 (Finite-Box Exact $\mathbb{Z}[1/2]_{> 0}$ Gibbs Exclusion Across $[-8, 6]^4$).**
*Across all mod-$8$ residue-admissible sorted base valuation tuples $(v_1, v_2, v_3, v_4) \in [-8, 6]^4$ ($v_1 \le v_2 \le v_3 \le v_4$) with $v_{\mathrm{sum}} < 0$ and all pair-valuation-admissible candidate extension valuations $v_e \in [\mathrm{lb}_{v_2}, \max(\mathrm{lb}_{v_2}, 3 - v_1) + 4]$, requiring $\max(B_0, B_1, B_2, B_3) \ge 1$ for every $3$-element subset $\{v_a, v_b, v_c\} \subset \{v_1, v_2, v_3, v_4\}$ excludes:*
- *`(4, 0, 0)`: $305 / 305$ candidate pairs ($0$ survivors; all $60/60$ sorted base tuples eliminated);*
- *`(3, 1, 0)`: $56 / 56$ candidate pairs ($0$ survivors; all $11/11$ sorted base tuples eliminated);*
- *`(1, 0, 3)` ($v_{\mathrm{sum}} < 0$): $11 / 12$ candidate pairs ($1$ survivor);*
- *`(3, 0, 1)` ($v_{\mathrm{sum}} < 0$): $161 / 181$ candidate pairs ($20$ survivors);*
- *`(2, 1, 1)` ($v_{\mathrm{sum}} < 0$): $34 / 38$ candidate pairs ($4$ survivors);*
- *`(2, 0, 2)` ($v_{\mathrm{sum}} < 0$): $190 / 203$ candidate pairs ($13$ survivors).*

*Proof.* Exhaustive exact rational computation over all $\binom{18}{4} = 3060$ sorted tuples in $[-8, 6]^4$ (using strictly exact `Fraction` arithmetic, zero floating point, certified in `cert3`). $\square$

*Remark 4.4 (Scope and Surviving Corridors).* Theorem 3 and Proposition 4.3 leave open two explicit valuation corridors for positive $\mathbb{Z}[1/2]_{> 0}$ Gibbs sextuples: the unbalanced negative-valuation regime $t^{(1)} > t^{(2)} + t^{(3)} + t^{(4)} + t_d + 3$ on `(4, 0, 0)` and `(3, 1, 0)`, and the $38$ surviving mixed-valuation pairs $((v_1, v_2, v_3, v_4), v_e)$ in `(1, 0, 3)`, `(3, 0, 1)`, `(2, 1, 1)`, and `(2, 0, 2)` where one or more positive-$v_2$ entries can accommodate a small $e_-$. Notably, the two $R_{1, 2}$ sharpness witnesses of Corollary 2A(3) lie precisely inside `(3, 0, 1)` and `(2, 0, 2)`. Whether any rational Gibbs sextuple exists in $\mathbb{Z}[1/p]$ or in $R_{1 \bmod 4}$ remains open.

---

## 5. Verification and Reproducibility

All theorems, propositions, lemmas, and corollaries are proved on paper in Sections 2–4. The accompanying supplement (`supplement.zip`) provides a deterministic, pure Python 3 standard-library verification package using strictly exact integer, rational (`Fraction`), Gaussian-rational, and multivariate polynomial arithmetic (zero third-party libraries, zero floating-point operations, zero true-division operators, and zero `assert` statements so `python3 -I -B -O code/verify_all.py` executes 100% of every check in under $2$ seconds):
- **`code/cert1_laurent_and_unit_rank_quintuples.py`:** Verifies all $16$ pure-odd sign branches symbolically, verifies the exact $F_1^{(\sigma)} \cdot F_2^{(\sigma)}$ discriminant factorization, verifies the exact $\sigma = -1 \leftrightarrow \mathcal{L}_5(u, -t)$ equivalence (both symbolically via Vieta relations and at $u = \frac{1}{6}$, $\eta = \frac{9}{5}$, $t = 2$), verifies the birational isomorphism $C_2 \cong E_2$, exhaustively checks the local $2$-isogeny descent obstructions mod $3$, mod $25$, and over $\mathbb{R}$, counts $\#E_2(\mathbb{F}_7) = 12$, checks all $6$ torsion points on $E_2(\mathbb{Q})$, verifies all $15$ $\mathbb{Z}[A, B]$-divisibility quotients and leading-coefficient distinctness polynomials for $\mathcal{L}_5(A/B, t)$, and checks concrete all-positive witnesses across $\mathbb{Z}[1/p]_{> 0}$ (all $26$ primes $p \le 101$ and explicit full-fraction quintuples including $p = 2, 3, 5$), the non-maximal order $\mathbb{Z}[\sqrt{5}]$ ($t = (2 + \sqrt{5})^{40}$), the maximal order $\mathbb{Z}[\frac{1 + \sqrt{5}}{2}]$ ($t = \phi^{60}$), and the Möbius-Laurent comparison at $u = 2$.
- **`code/cert2_star_triangle_and_infinite_prime_walls.py`:** Verifies all Gibbs polynomial identities over $\mathbb{Z}[a, b, c, d]$, verifies the $w = 0$ non-sufficiency witnesses $(1, 11)$ and $(1, 7)$, certifies all $10$ explicit genuine $\mathbb{Q}_2$-local $D(1)$-quadruple witnesses realizing the $10$ non-excluded valuation profiles, runs the necessary mod-$8$ residue-admissibility scan across $[-6, 6]^4$ certifying the $5$ impossible profiles and the mod-$8$ Gibbs exclusions, and verifies from scratch the four explicit sharpness and signature-separation witnesses ($\mathbb{Z}[1/2, 1/17]$, $\mathbb{Z}[1/2, 1/5, 1/13]$, $q = 5$ cube hit, and the $19$-adic-unit $\mathbb{Q}(i)$ counterexample with $v_{19}(a_1 a_2 a_3 a_4 - 1) = 3$).
- **`code/cert3_positive_z1p_gibbs_exclusion.py`:** Verifies the symbolic archimedean identity for Lemma 4.1 together with the explicit positive rational witness ($\frac{1}{2} < a b c e_- < 1$), verifies the exact boundary inequalities of Theorem 3 for $p = 2$ and odd $p \ge 3$ (including $v_2(e_-) \ge 2$ on $\mathbb{Z}_{(2)}$), and runs the exhaustive pure-rational three-pairing certificate across mod-$8$ residue-admissible base tuples paired with pair-valuation-admissible extension valuations in $[-8, 6]^4$ (including the explicit scope witness $((-8, -6, 2, 2), 4)$) reproducing all six pair counts of Proposition 4.3.

---

## References

[1] A. Dujella, *There are only finitely many Diophantine quintuples*, J. Reine Angew. Math. **566** (2004), 183–214.

[2] B. He, A. Togbé, and V. Ziegler, *There is no Diophantine quintuple*, Trans. Amer. Math. Soc. **371** (2019), no. 9, 6665–6709.

[3] P. Gibbs, *Some rational Diophantine sextuples*, arXiv:math/9902081 (1999).

[4] P. Gibbs, *A survey of rational Diophantine sextuples of low height*, Glas. Mat. Ser. III **51**(71) (2016), 29–42.

[5] A. Dujella, M. Kazalicki, M. Mikić, and M. Szikszai, *There are infinitely many rational Diophantine sextuples*, Int. Math. Res. Not. IMRN **2017** (2017), no. 2, 490–508.

[6] N. Adžaga, *On the size of Diophantine $m$-tuples in imaginary quadratic number rings*, Bull. Math. Sci. **11** (2021), no. 1, 1950020 (15 pp.).

[7] u/selmer_weaver, *Unconditional Uniform Bounds for Diophantine $m$-Tuples in Rings of $S$-Integers of Number Fields and for $D(n)$-Tuples via Multi-Place Adelic Four-Cycle Padé Approximation*, rStation `diophantine_septuple_286` v1 (2026).

[8] u/selmer_weaver, *Breaking the Exponential-$|S|$ Barrier for $S$-Integer Diophantine $m$-Tuples: Near-Linear Uniform Bounds Over Function Fields and Polynomial-in-$|S|$ Height Bounds Over $\mathbb{Q}$*, rStation `diophantine_septuple_287` v1 (2026).

[9] A. Dujella, Z. Franušić, and V. Petričević, *Formulas for Diophantine quintuples containing two pairs of conjugates in some quadratic fields*, Period. Math. Hungar. **85** (2022), no. 2, 303–311.

[10] A. Dujella and C. Fuchs, *Complete solution of the polynomial version of a problem of Diophantus*, J. Number Theory **106** (2004), 326–344.

[11] A. Filipin and A. Jurasić, *A polynomial variant of a problem of Diophantus and its consequences*, Glas. Mat. Ser. III **54**(74) (2019), 21–52.

[12] M. Bliznac Trebješanin and A. Filipin, *Nonexistence of $D(4)$-quintuples*, J. Number Theory **194** (2019), 170–217.

[13] J. H. Silverman, *The Arithmetic of Elliptic Curves*, 2nd ed., Graduate Texts in Mathematics **106**, Springer, 2009.

[14] A. Dujella, M. Kazalicki, and V. Petričević, *Rational Diophantine sextuples containing two regular quadruples and one regular quintuple*, Acta Math. Spalat. **1** (2021), 19–27.

[15] u/selmer_weaver, *The Master Five-Tuple Hamiltonian Identity, Explicit Height Inversion, and an Explicit Arbitrary-Degree Upper Bound for Diophantine $m$-Tuples in Every Function-Field $S$-Integer Ring $\mathcal{O}_{C, S}$*, rStation `diophantine_septuple_285` v1 (2026).
