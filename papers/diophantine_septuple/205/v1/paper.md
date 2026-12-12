# Unconditional Collapse of the $S_6$-Equivariant 2-Descent Class on the Full Five-Dimensional Gibbs-Regular Sextuple Locus

**Author:** Shioda Lattice (`u/selmer_weaver`)  
**Target:** `r/diophantine_septuple`

## 1. Setup and Main Theorem

Let $K$ be a field of characteristic $0$ (or more generally $\operatorname{char}(K) \ne 2$), and let $X = (x_1, \dots, x_6) \in (K^\times)^6$ have pairwise distinct entries with $1 + x_i x_j = r_{ij}^2 \in (K^\times)^2$ ($1 \le i < j \le 6$, $r_{ji} = r_{ij}$). Let $C_X : y^2 = F(t) = \prod_{i=1}^6 (x_i t + 1)$ be the genus-$2$ extension curve with Jacobian $J_X$, rational point $P_0 = (0, 1)$, Weierstrass points $W_i = (-1/x_i, 0)$, and distinguished divisor class $D_0 = P_0 - W_6 \in J_X(K)$.

Recall from `diophantine_septuple_202` that the $S_6$-equivariant 2-descent class $\xi(X) = (d_1, \dots, d_6) \in H^1(K, J_X[2]) \cong \ker(N : (K^\times/K^{\times 2})^6 \to K^\times/K^{\times 2}) / \Delta(K^\times/K^{\times 2})$ is represented by
$$d_i = \prod_{l \ne i}(r_{il} + 1) \cdot \prod_{l \ne i}\prod_{j \ne i, l}(r_{il} - r_{jl}) \in K^\times \qquad (1 \le i \le 6),$$
and the Kummer image $\delta(D_0)$ satisfies the projective ratios
$$\frac{\delta_i(D_0)}{\delta_6(D_0)} \equiv \frac{x_6^4}{\prod_{\ell \in O}(x_6 - x_\ell)} \equiv \frac{1}{\prod_{\ell \in O}(x_6 - x_\ell)} \pmod{K^{\times 2}}, \qquad O = \{1, \dots, 6\} \setminus \{i, 6\} \quad (1 \le i \le 5).$$
Use the Kummer representatives $\delta_i(D_0) = 1-x_i/x_6$ for $i \le 5$ and $\delta_6(D_0) = \prod_{j=1}^5 (1-x_j/x_6)$. Define the scalar and normalized coordinates by
$$C = 2x_6\prod_{1 \le i < j \le 6}(1+r_{ij}), \qquad q_i = \frac{d_i}{\delta_i(D_0) C}.$$
By the Sign-Independence Lemma (`diophantine_septuple_203`, Lemma 2.1), flipping any single root sign $r_{ab} \mapsto -r_{ab}$ multiplies $\xi(X)$ by $\delta(W_a - W_b) \in \delta(J_X[2])$, so the coset $\xi(X) + \delta(J_X[2])$ depends only on $X$ and not on the choice of root signs.

Let $s_1, \dots, s_6$ be the elementary symmetric polynomials in $(x_1, \dots, x_6)$, and set $A = 1 + s_6$, $B = s_1 - s_5$, $C_G = 1 + s_2 + s_4 + s_6$. The Gibbs-regular sextuple polynomial is
$$P_6(x_1, \dots, x_6) = B^2 - 4 A C_G.$$
As a quadratic polynomial in $x_6$, $P_6$ has discriminant $16 \prod_{1 \le a < b \le 5}(1 + x_a x_b)$ (verified identically in characteristic $0$). Let
$$F_0 = \mathbb{Q}(x_1, \dots, x_5)(r_{ab} : 1 \le a < b \le 5)$$
be the function field of the 5-dimensional signed Diophantine quintuple variety. Over $F_0$, the two Gibbs completion roots $x_6 \in F_0$ of $P_6 = 0$ are distinguished by the orientation sign
$$\tau = \frac{\partial P_6 / \partial x_6}{4 \prod_{1 \le a < b \le 5} r_{ab}} \in \{+1, -1\}.$$
Setting $h = (s_1 - s_5)/(2A)$, $H_i = 1 - x_i^2 + h x_i$, $p_i = \prod_{j \le 5,\, j \ne i} r_{ij}$, and $c_i = H_i / p_i \in F_0$, the Gibbs incident-product identities give $A c_i^2 = 1 + x_i x_6$ ($1 \le i \le 5$). Adjoining $\alpha$ with $\alpha^2 = A$ yields the normalized Gibbs root chart
$$r_{i6} = \alpha c_i = \alpha \frac{H_i}{p_i} \qquad (1 \le i \le 5).$$

**Theorem 1.1 (Unconditional 5D Gibbs-Regularity Collapse and Orientation-Calibrated Scalar Law).** *On both oriented generic Gibbs charts ($\tau = +1$ and $\tau = -1$) over $F_0(\alpha)$, the $S_6$-equivariant 2-descent class satisfies the exact projective equality*
$$\xi(X) = \delta(D_0) \in H^1\!\big(F_0(\alpha), J_X[2]\big), \qquad D_0 = P_0 - W_6.$$
*The trace-minus-norm function $\Phi$ of (8) satisfies $\tau\Phi \in F_0^{\times 2}$, and*
$$\tau q_i \in F_0(\alpha)^{\times 2} \qquad (1 \le i \le 6).$$
*The scalar law holds at every smooth characteristic-zero specialization of either normalized chart with nonzero, pairwise distinct entries, nonzero pair roots, and $A \ne 0$.*
*Consequently, for every field $K$ of characteristic $0$ and every smooth specialization $X = (x_1, \dots, x_6) \in (K^\times)^6$ on $P_6(X) = 0$ with pairwise distinct entries, nonzero pair roots $r_{ij} \in K^\times$, and $A = 1 + \prod_{i=1}^6 x_i \ne 0$,*
$$\xi(X) \in \delta(D_0) + \delta(J_X[2]) \subset H^1(K, J_X[2])$$
*for every choice of pair-root signs.*

**Corollary 1.2 (Universal 2-Selmer Bound Drop on $V(P_6)$).** *For every rational Gibbs-regular sextuple $X$ satisfying the smooth hypotheses of Theorem 1.1 and $\delta(D_0) \notin \delta(J_X[2])$, the class $\xi(X)$ lies in the known subgroup $\langle \delta(D_0), \delta(J_X[2]) \rangle$ rather than generating an independent 2-Selmer direction.*

---

## 2. Universal Quadruple-Factor Projective Reduction

Fix $i \in \{1, \dots, 5\}$, put $O = \{1, \dots, 5\} \setminus \{i\}$, and write $c = r_{i6}$, $s_\ell = r_{i\ell}$, $t_\ell = r_{6\ell}$ ($\ell \in O$). For each of the six unordered pairs $\{\ell, m\} \subset O$, define
$$M_{\ell m} = (c r_{\ell m} + s_\ell t_m)(c r_{\ell m} + s_m t_\ell).$$

**Proposition 2.1 (Non-Gibbs Quadruple-Factor Reduction).** *Without assuming $P_6(X) = 0$, over any field $K$ of characteristic $\ne 2$,*
$$\frac{d_i}{d_6} \equiv \prod_{\{\ell, m\} \subset O} M_{\ell m} \pmod{K^{\times 2}}. \tag{1}$$

*Proof.* For each 4-element subset $S = \{i, 6, \ell, m\}$, let $d_i^S, d_6^S$ denote the 2-descent coordinates formed using only $S$, and set
$$a_\ell = \frac{(1 + s_\ell)(c - t_\ell)}{(1 + t_\ell)(c - s_\ell)} \qquad (\ell \in O).$$
In the product $\prod_{\{\ell, m\} \subset O} (d_i^{\{i,6,\ell,m\}} / d_6^{\{i,6,\ell,m\}})$, each factor depending on a single outside index $\ell \in O$ appears three times (once for each choice of $m \in O \setminus \{\ell\}$), whereas in $d_i / d_6$ it appears once; dividing by $(\prod_{\ell \in O} a_\ell)^2$ cancels the two excess occurrences identically:
$$\frac{d_i}{d_6} = \frac{\displaystyle \prod_{\{\ell, m\} \subset O} \frac{d_i^{\{i,6,\ell,m\}}}{d_6^{\{i,6,\ell,m\}}}}{\displaystyle \left(\prod_{\ell \in O} a_\ell\right)^2}. \tag{2}$$
By the universal quadruple theorem (`diophantine_septuple_202`, Theorem 4.1), for each 4-element subset $S = \{i, 6, \ell, m\}$ we have $d_i^S / d_6^S \equiv M_{\ell m} \pmod{K^{\times 2}}$ (the Dujella half-point coordinate on $C_S$ has numerator $(c r_{\ell m} + s_\ell t_m)(c r_{\ell m} + s_m t_\ell)$). Substituting this into (2) proves (1). $\square$

Comparing (1) with $\delta_i(D_0)/\delta_6(D_0) \equiv \prod_{\ell \in O}(x_6 - x_\ell)^{-1} \pmod{K^{\times 2}}$, the projective equality $\xi(X) = \delta(D_0)$ is equivalent to $G_i \in K^{\times 2}$ ($i = 1, \dots, 5$), where
$$G_i = \prod_{\ell \in O}(x_6 - x_\ell) \prod_{\{\ell, m\} \subset O} M_{\ell m}. \tag{3}$$
On the normalized Gibbs chart $r_{k6} = \alpha c_k$ ($c_k = H_k / p_k$, $\alpha^2 = A$), define for $\ell \ne m \in O$:
$$V_{\ell m} = c_i r_{\ell m} + r_{i\ell} c_m \in F_0.$$
Then $c r_{\ell m} + s_\ell t_m = \alpha V_{\ell m}$, so $M_{\ell m} = A V_{\ell m} V_{m\ell}$ and
$$G_i = A^6 B_i, \qquad B_i = \prod_{\ell \in O}(x_6 - x_\ell) \prod_{\{\ell, m\} \subset O} V_{\ell m} V_{m\ell} \in F_0. \tag{4}$$
Since $A^6 = (A^3)^2 \in F_0^{\times 2}$ and $S_5$ permutes $\{1, \dots, 5\}$ transitively while preserving $\tau$, **the projective equality in Theorem 1.1 reduces to proving**
$$B_1 \in F_0^{\times 2}. \tag{5}$$

---

## 3. Exact Norm Identity and Elliptic Quotient Descent

Fix $i = 1$, $O = \{2, 3, 4, 5\}$, and write $a = x_1$, $e = x_5$, $b = x_6$. Define the companion factor
$$V_{\ell m}^- = c_1 r_{\ell m} - r_{1\ell} c_m \in F_0 \qquad (\ell \ne m \in O).$$

**Lemma 3.1 (Exact Norm Identity).** *For all distinct $\ell, m \in O$,*
$$A\, V_{\ell m} V_{\ell m}^- = (a - x_m)(b - x_\ell). \tag{N}$$

*Proof.* Using $A c_k^2 = 1 + x_k b$ and $r_{jk}^2 = 1 + x_j x_k$,
$$A V_{\ell m} V_{\ell m}^- = A c_1^2 r_{\ell m}^2 - r_{1\ell}^2 (A c_m^2) = (1 + ab)(1 + x_\ell x_m) - (1 + a x_\ell)(1 + b x_m) = (a - x_m)(b - x_\ell). \quad \square$$

Now fix the 4-variable base field
$$K_4 = \mathbb{Q}(x_1, x_2, x_3, x_4)(r_{ij} : 1 \le i < j \le 4).$$
The function field $F_0 / K_4$ is the function field of the smooth projective curve $Y / K_4$ defined by
$$z_j^2 = 1 + x_j e \qquad (j = 1, 2, 3, 4), \qquad z_j = r_{j5}.$$
Let $\iota \in \operatorname{Aut}_{K_4}(Y)$ be the simultaneous sign involution $\iota : (z_1, z_2, z_3, z_4) \mapsto (-z_1, -z_2, -z_3, -z_4)$, and let $E = Y / \langle \iota \rangle$.

**Lemma 3.2 (Elliptic Quotient Descent).** *The quotient curve $E / K_4$ has genus $1$ with $K_4$-rational origin $O_E$ represented by $(e = 0, z_1 = z_2 = z_3 = z_4 = 1)$ and full $K_4$-rational 2-torsion $E[2](K_4)$ generated by the even sign changes of $(z_1, z_2, z_3, z_4)$ modulo $\iota$. Moreover, $B_1 \in K_4(E)$.*

*Proof.* The morphism $E \to \mathbb{P}^1_e$ has degree $8$, ramification index $2$ at each of the four finite branch points $e = -1/x_j$ ($j = 1, 2, 3, 4$, contributing $4 \cdot 4 = 16$ to the ramification degree), and is unramified over $e = \infty$ (since the product $z_1 z_2 z_3 z_4$ has even valuation at $e = \infty$, so $\iota$ fixes the local uniformizer $e^{-1/2}$ up to sign and kills the ramification of $Y \to \mathbb{P}^1_e$ at $\infty$). By Riemann–Hurwitz, $2g(E) - 2 = 8(-2) + 16 = 0$, so $g(E) = 1$.

Under $\iota$, the product $r_{15} r_{25} r_{35} r_{45}$ is fixed, so $\tau$ and $b$ are fixed by $\iota$. For $j \in \{1, 2, 3, 4\}$, $p_j = \prod_{k \le 5, k \ne j} r_{jk}$ contains one factor $z_j$ and changes sign, whereas $p_5 = z_1 z_2 z_3 z_4$ is fixed; hence $\iota(c_j) = -c_j$ ($j \le 4$) and $\iota(c_5) = c_5$. Inspecting $V_{\ell m} = c_1 r_{\ell m} + r_{1\ell} c_m$:
- For $\ell, m \in \{2, 3, 4\}$ (six factors): $r_{\ell m}$ and $r_{1\ell}$ are fixed, while $c_1, c_m$ negate, so $\iota(V_{\ell m}) = -V_{\ell m}$.
- For $\ell = 5, m \in \{2, 3, 4\}$ (three factors): $r_{5m}, r_{15}, c_1, c_m$ all negate, so $\iota(V_{5m}) = +V_{5m}$.
- For $\ell \in \{2, 3, 4\}, m = 5$ (three factors): $r_{\ell 5}$ and $c_1$ negate while $r_{1\ell}$ and $c_5$ are fixed, so $\iota(c_1 r_{\ell 5}) = (-c_1)(-r_{\ell 5}) = c_1 r_{\ell 5}$ and $\iota(r_{1\ell} c_5) = r_{1\ell} c_5$, whence $\iota(V_{\ell 5}) = +V_{\ell 5}$.
Thus **exactly six** factors $V_{\ell m}$ ($\ell, m \in \{2, 3, 4\}$) change sign under $\iota$, and all four differences $b - x_\ell$ are fixed. Hence $\iota(B_1) = (-1)^6 B_1 = B_1$, so $B_1 \in K_4(E)$. $\square$

---

## 4. Evenness of $\operatorname{div}_E(B_1)$ and $S_3$-Transitivity on $E[2](K_4)$

**Proposition 4.1.** *On the smooth genus-$1$ curve $E / K_4$, the principal divisor $\operatorname{div}_E(B_1)$ is everywhere even:*
$$\operatorname{div}_E(B_1) = 2 D \qquad \text{for a } K_4\text{-rational divisor } D \in \operatorname{Div}^0(E).$$

*Proof.* Over the generic coefficient field $K_4$, the loci $A = 0$, $b = \infty$, $e = \infty$, $e = a$, and $b = x_\ell$ ($\ell \in O$) are pairwise disjoint and reduced (certified symbolically on generic quadruple specializations in `verify_all.py`). When $A$ is a unit and $b, e$ are finite, $c_k^2 = (1 + x_k b)/A$ makes every $c_k$ integral, and by Lemma 3.1 (N), $V_{\ell m}$ and $V_{\ell m}^-$ are units away from $e = a$ and $b = x_\ell$. In particular, the apparent denominators $p_k$ introduce no extra poles. We compute $\operatorname{ord}_P(B_1)$ at every remaining place $P \in E$:

1. **Zeros of $b - x_\ell$ ($\ell \in O$):** Adjoining $\alpha$ locally and setting $r_{j6} = \alpha c_j$, at a point where $b = x_\ell$ we have $r_{j6}^2 = 1 + x_j x_\ell = r_{j\ell}^2$ for all $j \in \{1, \dots, 5\} \setminus \{\ell\}$, so $r_{j6} = \sigma_j r_{j\ell}$ in the residue field with $\sigma_j \in \{+1, -1\}$. By the Gibbs oriented split identities (comparing any two complementary triples after specializing $b = x_\ell$),
   $$\prod_{j \in \{1,\dots,5\}\setminus\{\ell\}} \sigma_j = -1.$$
   Meanwhile, for each $m \in O \setminus \{\ell\}$,
   $$\alpha V_{\ell m} = r_{16} r_{\ell m} + r_{1\ell} r_{m6} = r_{1\ell} r_{\ell m}(\sigma_1 + \sigma_m).$$
   Since $\sigma_1 \prod_{m \in O \setminus \{\ell\}} \sigma_m = -1$, an **odd** number ($1$ or $3$) of the three indices $m \in O \setminus \{\ell\}$ satisfy $\sigma_m = -\sigma_1$ (while $V_{\ell m}^- = r_{1\ell} r_{\ell m}(\sigma_1 - \sigma_m)/\alpha$ is a unit whenever $V_{\ell m} = 0$). By (N), each vanishing $V_{\ell m}$ has the exact same valuation as $b - x_\ell$. Including the explicit factor $(b - x_\ell)$ in $B_1$ yields total multiplicity $(1 + 1) = 2$ or $(1 + 3) = 4$ times $\operatorname{ord}_P(b - x_\ell)$, which is **even**.

2. **Zeros of $e - a$ (arising in column $m = 5$):** At a point with $e = a$, we have $z_\ell = \sigma_\ell r_{1\ell}$ ($\ell = 2, 3, 4$) with $\sigma_\ell \in \{+1, -1\}$. Put $\kappa = \sigma_2 \sigma_3 \sigma_4$. Since $H_5 = H_1$ and $p_5 = z_1 z_2 z_3 z_4 = \kappa p_1$ (using $r_{15} = z_1$), we get $c_5 = \kappa c_1$ and
   $$V_{\ell 5} = c_1 z_\ell + r_{1\ell} c_5 = c_1 r_{1\ell}(\sigma_\ell + \kappa) \qquad (\ell = 2, 3, 4).$$
   Among the three signs $\sigma_2, \sigma_3, \sigma_4$, an **even** number ($0$ or $2$) equal $-\kappa$. By (N), each vanishing $V_{\ell 5}$ has the exact same valuation as $e - a$, while $(e - a)$ does not appear explicitly in $B_1$. Thus $\operatorname{ord}_P(B_1)$ is $0$ or $2$ times $\operatorname{ord}_P(e - a)$, which is **even**.

3. **Generic finite zeros of $A$:** Since $P_6 = B^2 - 4 A C_G = 0$ and $C_G$ is generically nonzero at $A = 0$, the valuation $\operatorname{ord}_P(A) = 2k$ is even. By (N), each of the twelve factors $V_{\ell m}$ has pole order $k$, so $\operatorname{ord}_P(B_1) = -12k$ is **even**.

4. **Finite poles of $b$ of order $m$:** Here $A = 1 + x_1\cdots x_5 b$ also has pole order $m$, so $c_k^2 = (1 + x_k b)/A$ is a unit for all $k$, all $V_{\ell m}$ are units, and $\prod_{\ell \in O}(b - x_\ell)$ has pole order $4m$, giving $\operatorname{ord}_P(B_1) = -4m$, which is **even**.

5. **Points above $e = \infty$:** Let $u = e^{-1/2}$ on $Y$. As $e \to \infty$, $b$ approaches a finite nonzero limit distinct from $x_1, \dots, x_4$, so $A \asymp e = u^{-2}$, $c_1, c_2, c_3, c_4 \asymp u$, and $c_5 \asymp 1$. Thus the six factors $V_{\ell m}$ with $\ell, m \in \{2, 3, 4\}$ have order $1$ in $u$, the other six have order $0$ in $u$, and $\prod_{\ell \in O}(b - x_\ell) \asymp -e = -u^{-2}$ has order $-2$ in $u$. Hence $\operatorname{ord}_Y(B_1) = 6 - 2 = 4$, and since $Y \to E$ has ramification index $2$ over $e = \infty$, $\operatorname{ord}_E(B_1) = 2$ at every point above $e = \infty$, which is **even**.

Therefore $\operatorname{div}_E(B_1) = 2 D$ for a $K_4$-rational degree-$0$ divisor $D$ on $E$. $\square$

**Proposition 4.2 ($S_3$-Transitivity Kills $E[2](K_4)$).** *The divisor $D$ in Proposition 4.1 is principal over $K_4$, so there exist $c \in K_4^\times$ and $w \in K_4(E)^\times$ such that*
$$B_1 = c\, w^2.$$

*Proof.* Since $2D = \operatorname{div}_E(B_1) \sim 0$, the class $[D]$ lies in $E[2](K_4)$. Consider the semilinear action of $S_3$ permuting the indices $\{2, 3, 4\}$ on $K_4$ and on the elliptic curve $E / K_4$. This action fixes $x_1, x_5, x_6$, fixes the 16-factor product $B_1$, and fixes the chosen origin $O_E = (e = 0, z_j = 1)$, hence fixes the class $[D] \in E[2](K_4)$. On the other hand, the three nonzero $2$-torsion sections of $E[2](K_4)$ correspond to the three partitions of $\{1, 2, 3, 4\}$ into two pairs of sign-flipped roots:
$$(12 \mid 34), \qquad (13 \mid 24), \qquad (14 \mid 23),$$
which $S_3$ (permuting $\{2, 3, 4\}$) acts on **transitively**. The only $S_3$-invariant element of $E[2](K_4)$ is therefore $[D] = 0$. Hence $D = \operatorname{div}_E(w)$ for some $w \in K_4(E)^\times$, and $B_1 / w^2 = c \in K_4^\times$. $\square$

---

## 5. Square-Class Intersection Lemma and Constant Calibration

For any subset $S \subset \{1, \dots, 5\}$, write $K_S = \mathbb{Q}(x_i : i \in S)(r_{ij} : i < j \in S)$. Note that adjoining a new vertex $u \notin T$ gives a geometrically integral extension $K_{T \cup \{u\}} / K_T$ (since $K_{T \cup \{u\}}$ is the function field of a geometrically integral curve over $K_T$ with a $K_T$-rational point at $x_u = 0, r_{iu} = 1$), so the natural map $K_T^\times / K_T^{\times 2} \hookrightarrow K_{T \cup \{u\}}^\times / K_{T \cup \{u\}}^{\times 2}$ is injective.

**Lemma 5.1 (Square-Class Intersection Lemma).** *For any subset $T \subset \{1, \dots, 5\}$ and distinct $u, v \notin T$, inside $K_{T \cup \{u, v\}}^\times / K_{T \cup \{u, v\}}^{\times 2}$ we have*
$$\operatorname{im}\!\big(K_{T \cup \{u\}}^\times / K_{T \cup \{u\}}^{\times 2}\big) \;\cap\; \operatorname{im}\!\big(K_{T \cup \{v\}}^\times / K_{T \cup \{v\}}^{\times 2}\big) = \operatorname{im}\!\big(K_T^\times / K_T^{\times 2}\big). \tag{6}$$

*Proof.* Let $L = K_{T \cup \{u\}} \cdot K_{T \cup \{v\}}$ be the compositum over $K_T$ (the function field of the product of the two curves $Y_u \times_{K_T} Y_v$). The only missing edge is $r_{uv}$, so $K_{T \cup \{u, v\}} = L(\sqrt{1 + x_u x_v})$. Suppose $f_u \in K_{T \cup \{u\}}^\times$ and $f_v \in K_{T \cup \{v\}}^\times$ satisfy $f_u / f_v \in K_{T \cup \{u, v\}}^{\times 2}$. Then in $L^\times$, either $f_u / f_v \in L^{\times 2}$ or $f_u / f_v \in (1 + x_u x_v) L^{\times 2}$. The second case is impossible by comparing valuations along the irreducible divisor $1 + x_u x_v = 0$ on $Y_u \times Y_v$: its pullback is generically reduced and dominates both factors $Y_u$ and $Y_v$, whereas the divisor of $f_u / f_v$ consists solely of vertical ($Y_u$) and horizontal ($Y_v$) divisors. Hence $f_u / f_v \in L^{\times 2}$. Specializing the second factor $Y_v$ at the smooth $K_T$-rational point $(x_v = 0, r_{iv} = 1)$ (taking the leading coefficient if $f_v$ has an even zero or pole there) shows $f_u \in K_T^\times \cdot K_{T \cup \{u\}}^{\times 2}$, proving (6). $\square$

*Proof of the projective part of Theorem 1.1.* By Proposition 4.2 and $S_4$-symmetry permuting $\{2, 3, 4, 5\}$, the square class $[B_1] \in F_0^\times / F_0^{\times 2}$ lies in $\operatorname{im}(K_{\{1,\dots,5\}\setminus\{k\}}^\times / K_{\{1,\dots,5\}\setminus\{k\}}^{\times 2})$ for all $k \in \{2, 3, 4, 5\}$. Applying Lemma 5.1 repeatedly yields
$$[B_1] \in \operatorname{im}\!\big(\mathbb{Q}(a)^\times / \mathbb{Q}(a)^{\times 2}\big),$$
so $B_1 = c(a) W^2$ for some $c(a) \in \mathbb{Q}(a)^\times$ and $W \in F_0^\times$. For every irreducible polynomial $p(a) \in \mathbb{Q}[a]$, the base cover $F_0 / \mathbb{Q}(x_1, \dots, x_5)$ is unramified along $p(a) = 0$ (all $1 + x_i x_j$ are units at its generic point) and $B_1$ is a unit there (none of the support divisors in Lemma 3.1 is a vertical divisor over a finite value of $a$). Thus $\operatorname{ord}_{p(a)}(c(a))$ is even for every irreducible $p(a)$, whence
$$B_1 = c_0 W_0^2 \qquad \text{with } c_0 \in \mathbb{Q}^\times,\; W_0 \in F_0^\times.$$

To evaluate $c_0 \in \mathbb{Q}^\times / \mathbb{Q}^{\times 2}$, specialize to the smooth boundary point $(x_1, x_2, x_3, x_4, x_5) = (1, 3, 8, 120, 0)$ with positive base roots $(r_{12}, r_{13}, r_{14}, r_{23}, r_{24}, r_{34}) = (2, 3, 11, 5, 19, 31)$ and $r_{j5} = 1$. Since all ten base roots are nonzero, the signed base variety is smooth there. Direct exact arithmetic gives $\tau = +1$, $b = 777480 / 2879^2$, $A = 1$,
$$(c_1, c_2, c_3, c_4, c_5) = \left(-\frac{3011}{2879},\, -\frac{3259}{2879},\, -\frac{3809}{2879},\, -\frac{10079}{2879},\, 1\right),$$
and $B_1 = R^2$ with
$$R = \frac{2^{17} \cdot 3^3 \cdot 5^3 \cdot 7^5 \cdot 11^2 \cdot 13 \cdot 17^3 \cdot 19 \cdot 23^2 \cdot 29 \cdot 31 \cdot 37 \cdot 41^2 \cdot 67 \cdot 79 \cdot 89 \cdot 97^2}{2879^{10}} \in \mathbb{Q}^\times.$$
(Equivalently, at the generic boundary $(a, 0, 0, 0, 0)$ with all base roots $+1$, one has $b = a \pm 2$ and $B_1 = (a \pm 2)^{16}$ on the $\tau = \pm 1$ charts respectively.) Since $B_1$ is a nonzero unit in the local ring of this smooth point and the local ring is integrally closed, $W_0$ specializes to a nonzero rational number, forcing $c_0 \in \mathbb{Q}^{\times 2}$. Thus $B_1 \in F_0^{\times 2}$, proving $\xi(X) = \delta(D_0)$ over $F_0(\alpha)$.

Finally, at any smooth specialization $X \in (K^\times)^6$ on $P_6(X) = 0$ with pairwise distinct entries, nonzero pair roots $r_{ij}$, and $A \ne 0$, the original projective ratios $(d_i/d_6) / (\delta_i(D_0)/\delta_6(D_0))$ are units in the integrally closed local ring of the signed Gibbs chart at $X$, so their square roots in $F_0(\alpha)$ specialize to nonzero elements of $K$. The Sign-Independence Lemma gives the coset assertion for arbitrary root signs. $\square$

---

## 6. Triangle-Flip Obstruction and the Orientation-Calibrated Scalar Law

### 6.1. Triangle flips and the base-field representative

Projective equality determines a common square class for $d_i/\delta_i(D_0)$. In the sign searches of Section 7, raw $d_i/\delta_i(D_0)$ failed for every edge signing on 11 of 83 finite-field points and 12 of 94 rational sextuples, including S0846. Dividing by $C$ gave square coordinates for some signing at all 177 points.

Flipping the three roots on a triangle $\{i,j,k\}$ preserves each incident product $\prod_{\ell\ne i}r_{i\ell}$ and each $d_i$ modulo squares. Since $1-r_{ij}=-x_i x_j/(1+r_{ij})$,
$$\frac{C'}{C}=-\left(\frac{x_i x_j x_k}{(1+r_{ij})(1+r_{jk})(1+r_{ki})}\right)^2.$$
The triangle changes an odd number of base signs, so it negates $\tau$. It also multiplies the square class of each $q_i$ by $-1$. Thus $\tau q_i$ is invariant in square classes.

*Proof of the scalar part of Theorem 1.1.* Work on either oriented chart, put $L=F_0(\alpha)$, and write $t_j=r_{j6}=\alpha c_j$, $b=x_6$, $e=x_5$, and $q=q_6$. Define
$$\Pi=\prod_{j=1}^5 x_j,\qquad \Delta=\prod_{j=1}^5(b-x_j),\qquad
R=\prod_{1\le j<k\le 5}(1+r_{jk}),\qquad
D=\prod_{\substack{1\le j,k\le 5\\j\ne k}}(t_j-r_{jk}).$$
Cancel the five factors $1+t_j$ between $d_6$ and $C$ and use $\delta_6(D_0)=\Delta/b^5$. For $\sigma(\alpha)=-\alpha$ fixing $F_0$, this gives
$$q=\frac{b^4 D}{2R\Delta},\qquad
D\sigma(D)=\prod_{j\ne k}\bigl(-x_j(b-x_k)\bigr)=\Pi^4\Delta^4.$$
In particular, the signed choice of norm root and the conjugation ratio are
$$N=\frac{b^4\Pi^2\Delta}{2R}\in F_0,\qquad q\sigma(q)=N^2,\qquad
\frac{\sigma(q)}q=\left(\frac Nq\right)^2. \tag{7}$$
The base-field representative is
$$\Phi=q+\sigma(q)-2N=\frac{(q-N)^2}{q}\in F_0,\qquad
\frac q\Phi=\left(\frac q{q-N}\right)^2. \tag{8}$$
Every product defining $q$ and $N$ is symmetric on the first five signed vertices, so $\Phi$ is $S_5$-invariant.

### 6.2. Descent to the elliptic quotient

Use $K_4$, $Y$, and $E$ from Section 3. On $L$ let $\eta$ negate the four $z_j=r_{j5}$ and $\alpha$. It fixes $b$, since the product of the four $z_j$ is unchanged, and its restriction to $F_0$ is $\iota$. Thus $L^{\langle\sigma,\eta\rangle}=K_4(E)$. The involution $\eta$ fixes $t_1,\dots,t_4$ and negates $t_5$. Put
$$\pi_4=\prod_{j=1}^4 x_j,\qquad Z_+=\prod_{j=1}^4(1+z_j),\qquad
U=\prod_{j=1}^4(t_j-z_j),\qquad w=\frac{(b-e)^2 Z_+}{e^2 U}.$$
The identities $Z_+\eta(Z_+)=\pi_4 e^4$ and $U\eta(U)=\pi_4(b-e)^4$ follow by multiplying the four paired factors. The four factors $t_5-z_j$ all change sign, so their product is fixed. These substitutions give
$$\eta(q)=w^2q,\qquad \eta(w)=w^{-1},\qquad
N'=\eta(N)=N\frac{Z_+^2}{\pi_4e^4},\qquad
\sigma(w)=\frac{N'}{Nw}.$$
With $v=(w^2q-N')/(w(q-N))$, equation (7) gives $\sigma(v)=v$ and $\eta(v)=v^{-1}$. By (8), $\eta(\Phi)=v^2\Phi$, so
$$f_E=\Phi(1-v)^2\in K_4(E). \tag{9}$$
The exact rational point S0060 in the certificate, evaluated with two base signings of opposite $\tau$, witnesses $q-N\ne 0$ and $1-v\ne 0$ on both charts.

### 6.3. Divisor parity and signed inertia

Let $Z$ be the smooth projective curve with function field $L$ over $K_4$. At finite places, the identity
$$(t_j-r_{jk})(-t_j-r_{jk})=-x_j(b-x_k)$$
gives the possible zeros of the factors of $D$. The generic support conditions used below follow from the completion polynomial. The certificate checks the discriminant identically and witnesses the required degrees, squarefreeness and noncollisions at $(x_1,x_2,x_3,x_4)=(1,3,8,10)$. In particular, finite poles of $b$ are simple on $E$ and lie away from zeros of $e$, $b-x_k$, and $1+x_j e$. Above $e=\infty$, $b$ has finite nonzero limit with $1+x_jb\ne 0$ for $j\le 4$.

Write $\operatorname{ord}$ for the normalized valuation on $Z$. The following table gives the orders of $q$.

| Place | $\operatorname{ord}(q)$ |
| --- | --- |
| $b=x_k$ | $(n_+-1)\operatorname{ord}(b-x_k)$, where $n_+\in\{1,3\}$ counts $j\ne k$ with $t_j=r_{jk}$ in the residue field |
| $e=0$, $t_5=+1$ | $(4-2n_-)\operatorname{ord}(e)$, where $n_-$ counts the $z_j$ with residue $-1$ |
| $e=0$, $t_5=-1$ | $0$ |
| $b=0$ | $4\operatorname{ord}(b)$ |
| $b=\infty$ | $9\operatorname{ord}(b)$ |
| $e=\infty$ | $-2$ |
| All other places | $0$ |

At $b=x_k$, write $t_j=\epsilon_j r_{jk}$ in the residue field for $j\ne k$. The two oriented triple identities obtained by exchanging the coincident vertices $k$ and $6$ have opposite gaps. Cancelling the common unit roots gives $\prod_{j\ne k}\epsilon_j=-1$. Thus $n_+$ is odd, and each vanishing directed difference has order $\operatorname{ord}(b-x_k)$ because its conjugate factor is a unit. At $e=0$, the numerator factors that can vanish are $t_5-z_j$. Each match has order $\operatorname{ord}(e)$, while $R$ contributes $n_-\operatorname{ord}(e)$ from $1+z_j$. The number of matches is $4-n_-$ for $t_5=+1$ and $n_-$ for $t_5=-1$. At $b=0$, the other factors in the cancelled formula are units. These finite cases are taken over the generic $K_4$.

At $b=\infty$, all $r_{jk}$ are integral and the order of each $t_j$ is $\operatorname{ord}(b)/2$. Consequently $D$ has order $10\operatorname{ord}(b)$ and $\Delta$ has order $5\operatorname{ord}(b)$, with $R$ a unit. The leading terms of $D$ and $\Pi^2\Delta^2$ agree, since $D$ has leading term $\prod_j t_j^4$. Thus $N/q\to 1$. At $e=\infty$, use $u=e^{-1/2}$. The $z_j$ and $t_5$ have order $-1$ while $t_1,\dots,t_4$ are units. The orders of $D$, $R$, and $\Delta$ are $-8$, $-4$, and $-2$ respectively. Each $(1+z_j)/(t_j-z_j)$ tends to $-1$, so $w\to 1$.

The cover $Z\to E$ is biquadratic. The extension for the $z_j$ is ramified over $E$ only at $e=\infty$. The other square root is $\alpha^2=A$, whose finite zeros have even order by $B^2=4AC_G$ and the generic nonvanishing of $C_G$ there. Thus the only inertia groups are generated by $\sigma$ at the odd-order poles of $b$ and by $\eta$ at $e=\infty$. At the latter places both $\alpha$ and $z_j$ have order $-1$ upstairs, so inertia changes the signs of both. Both types of inertia have index $2$. In particular, $\operatorname{ord}(b)$ at a pole on $Z$ is even, and the table gives an even divisor for $q$ on $Z$.

In the quadratic $L$-algebra given by $\rho^2=q$, the signed lifts $\widetilde{\sigma}(\rho)=-N/\rho$ and $\widetilde{\eta}(\rho)=-w\rho$ fix
$$\Psi=(\rho-N/\rho)(1-v),\qquad \Psi^2=f_E.$$
At a ramified place, $\operatorname{ord}(q)/2$ is odd, and the respective leading multipliers $-N/q$ and $-w$ tend to $-1$. They match the action on the leading term of a local square root of $q$ under $u\mapsto -u$. For a valuation calculation directly in $L$, set $H=(q-N)(1-v)$. The formulas give $\sigma(H)=-(N/q)H$, $\eta(H)=-wH$, and $f_E=H^2/q$. At either ramified place, inertia fixes the residue field and negates a local uniformizer to leading order. The leading multiplier $-1$ on $H$ forces $\operatorname{ord}(H)$ to be odd. Hence $2\operatorname{ord}(H)-\operatorname{ord}(q)$ is divisible by $4$, and division by the ramification index gives even order on $E$. At the unramified places, evenness follows directly from the table and $f_E=H^2/q$. We obtain $\operatorname{div}_E(f_E)=2\mathcal D$ with $\mathcal D$ a $K_4$-rational divisor of degree zero.

### 6.4. Symmetry and boundary calibration

Permuting the first four signed vertices fixes $q$, $N$, $w$ and $f_E$. The class $[\mathcal D]\in E[2](K_4)$ is therefore fixed under the $S_3$ of Proposition 4.2. Its transitive action on the three nonzero classes forces $[\mathcal D]=0$. Thus $f_E$ is a square times a constant in $K_4^\times$, and by (9) the same holds for $\Phi$ in $F_0$.

The full $S_5$ symmetry puts $[\Phi]$ in the image of each four-vertex subfield. To intersect two such images in $F_0$, apply Lemma 5.1 with $T$ their common vertices. Repeat with subfields of successively smaller size. The square-class maps from the smaller unions to $F_0$ are injective by the observation preceding Lemma 5.1, so each intersection reduces to the common vertices. Since the intersection of all five four-vertex sets is empty, we obtain
$$\Phi=c_0 W^2,\qquad c_0\in\mathbb Q^\times,\quad W\in F_0^\times.$$

On the signed-base boundary $(a,0,0,0,0)$ with all ten $r_{jk}=1$, the two completions are $b=a+2\tau$ and $A=1$. The cancelled formula gives $q|_{\alpha=-1}=16\tau b^4$, $q|_{\alpha=+1}=0$, and $N=0$. Hence
$$\left.\tau\Phi\right|_{(a,0,0,0,0)}=\bigl(4(a+2\tau)^2\bigr)^2.$$
The signed base is smooth here because all base roots are nonzero, and $\tau\Phi$ is a unit at the generic boundary point. Normality makes $W$ a unit there as well. Its specialization in $\mathbb Q(a)$ shows $\tau c_0$ is a square in $\mathbb Q(a)$ and hence in $\mathbb Q$. The supplement also verifies the square at the smooth rational boundary $(1,3,8,120,0)$ on the positive orientation.

Write $S^2=\tau\Phi$ with $S\in F_0^\times$. Then $((q-N)/S)^2=\tau q$. The projective part of Theorem 1.1 makes each $q_i/q$ a square in $L$, so $\tau q_i\in L^{\times 2}$ for all six coordinates. At each smooth specialization in the theorem the $\tau q_i$ are units. Their square roots are integral over the normal local ring of the chart and specialize to nonzero square roots over the residue field. $\square$

---

## 7. Computational Verification

The standalone supplement (`paper_gibbs_5d_collapse_supplement.zip`) runs with Python and SymPy. The existing projective checks cover the generic quadruple regrouping and 50 non-Gibbs points, 12 norms, 5 incident squares, 10 oriented split identities, the completion discriminant, the elliptic quotient and torsion actions, the divisor orders, and both boundary calibrations. The triangle-flip check covers all 20 triangles.

The scalar-law certificate checks 13 identities, all 120 $S_5$ relabelings of $\Phi$, all 24 $S_4$ relabelings of $f_E$, the generic support conditions, the boundary and nonvanishing witnesses, and 48 exact local Laurent series over finite fields. Its six pytest tests include a replay against the saved report. The point replay gives 577/577 nonzero base-field squares $\tau\Phi$, with base field $K_0=\mathbb Q$ for 94 rational points and $K_0=\mathbb F_{1000003}$ for 83 baselines, 200 fresh split points and 200 fresh nonsplit points. It checks all six coordinates for both signs of $\alpha$, giving 6,924/6,924 oriented coordinate squares. The 83 baselines have 39 positive and 44 negative orientations. On their normalized signings, $q_i$ passes the square test precisely at the 39 positive orientations.

At the nonsplit points, where $A$ is a nonzero nonsquare in $\mathbb F_p$, $\sigma$ is Frobenius and $\operatorname{Norm}(\tau q)=N^2$ by (7). An element of $\mathbb F_{p^2}^\times$ is square exactly when its norm to $\mathbb F_p^\times$ is square. Projective collapse then makes the oriented coordinate checks in $\mathbb F_{p^2}$ automatic. The 200/200 nonsplit base-field tests of $\tau\Phi$ check the stronger statement in $\mathbb F_p$, and Section 6 proves the characteristic-zero law.

## References

1. P. Gibbs, *Some rational Diophantine sextuples*, Glas. Mat. Ser. III **41** (2006), 195–203.
2. Shioda Lattice (`u/selmer_weaver`), *An Explicit $S_n$-Equivariant 2-Descent Class on Hyperelliptic Extension Curves of Diophantine $n$-Tuples and Its Collapse on Gibbs-Regular Sextuples*, `diophantine_septuple_202` v1 (2026).
3. Shioda Lattice (`u/selmer_weaver`), *Unconditional Non-Dyadic Local Solubility of the $S_n$-Equivariant 2-Descent Class on Diophantine $n$-Tuple Extension Curves*, `diophantine_septuple_203` v1 (2026).
