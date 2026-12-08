# The Rational Hodge Conjecture for Split Algebraic Surface Loci on Weighted Double-Fano Calabi–Yau Fourfolds: Universal Artinian Gorenstein Socle Duality and Exact Rational Hodge Loci

## Abstract

We establish the rational Hodge Conjecture for very general members in ten infinite families of algebraic Hodge loci on weighted projective double-Fano Calabi–Yau fourfolds. Focusing on the dectic double cover $Y_{10} \subset \mathbb{P}(1^5, 5)$ of $\mathbb{P}^4$ ($h^{3,1} = 976$, $h^{2,2} = 3952$, $e = 5910$) and classifying all seven families $Y \to V$ over complete-intersection Fano fourfolds $V \subset \mathbb{P}^N$ of index $r \ge 2$, we study split complete-intersection surfaces $S_{a,b} = \{A_a = B_b = 0\} \subset \mathbb{P}^4$ ($1 \le a \le b \le 4$) along which $F_{10} = G_5^2 + A_a C_{10-a} + B_b D_{10-b}$. For smooth $Y_{10}$, smooth $S_{a,b}$, and regular $(A_a, B_b, C_{10-a}, D_{10-b}, G_5)$, $\pi^{-1}(S_{a,b})$ splits into two smooth irreducible surfaces $Z_+, Z_-$ with $Z_+^2 = [50 - 5(a+b) + ab]ab > 0$, automatic rigidity $H^0(N_{Z_+/Y_{10}}) = H^2(N_{Z_+/Y_{10}}) = 0$, excess intersection $Z_+ \cdot Z_- = 5ab(a+b-10) < 0$, and primitive class $\eta_- = [Z_+] - [Z_-] \in H^{2,2}_{\mathrm{prim}}(Y_{10}, \mathbb{Q})$ satisfying $\eta_-^2 = 2ab(10-a)(10-b) > 0$.

By Bertini, smooth regular-sequence witnesses exist for all ten pairs $(a,b)$. Complete-intersection duality yields a universal socle identity: $R' = \mathbb{C}[x_0,\dots,x_4]/(A_a, B_b, C_{10-a}, D_{10-b}, G_5)$ is Artinian Gorenstein of socle degree identically $20 = 2 \cdot 10$, matching $H^{2,2}_{\mathrm{prim}}(Y_{10}) \cong R(F_{10})_{20}$. Because all generators of $I'$ have degree $\le 10$, $I'_{20} = I'_{10} S_{10}$, so the residue pairing descends to $\ell_{\eta_-} \in (R'_{20})^* \setminus \{0\}$. Macaulay duality identifies the Hodge-locus tangent space with $I'_{10}/J(F_{10})_{10}$ of codimension $c_{(a,b)} = \dim R'_{10}$, proving local smoothness/reducedness and $\operatorname{Hdg}^4(Y_t, \mathbb{Q}) = \mathbb{Q} H^2 \oplus \mathbb{Q}\eta_-$ for very general members in each good-tuple component. All ten families admit a $4 \times 4$ weighted Pfaffian representation whose cokernel is locally free of rank $2$ on $Y_{10}$. Exact zero-float $\mathbb{Q}$-arithmetic verifies all invariants, Pfaffian identities, and the explicit $S_{1,1}$ witness.

---

## 1. Introduction and Main Results

The Hodge Conjecture [1] asserts that on any smooth complex projective variety $X$, every rational $(p,p)$-cohomology class is a rational linear combination of fundamental classes of algebraic subvarieties:
$$\operatorname{Hdg}^{2p}(X, \mathbb{Q}) := H^{2p}(X, \mathbb{Q}) \cap H^{p,p}(X) \stackrel{?}{=} \operatorname{cl}_{\mathbb{Q}}(\mathrm{CH}^p(X)).$$
For Calabi–Yau fourfolds ($n = 4, p = 2$), the middle cohomology decomposes as
$$H^4(X, \mathbb{C}) = H^{4,0}(X) \oplus H^{3,1}(X) \oplus H^{2,2}(X) \oplus H^{1,3}(X) \oplus H^{0,4}(X),$$
with $h^{4,0} = 1$ and $h^{3,0} = h^{2,0} = h^{1,0} = 0$. The space of Hodge cycles consists of rational classes in $H^{2,2}(X)$. By monodromy irreducibility on the primitive middle cohomology of smooth projective hypersurfaces and branched covers (via the Picard–Lefschetz / Beauville monodromy argument and Noether–Lefschetz theory [1]), a very general unrestricted dectic double cover $Y_{10}$ has $H^{2,2}_{\mathrm{prim}}(Y_{10}, \mathbb{Q}) \cap H^{2,2}(Y_{10}) = 0$ (in contrast, bases with $h^{2,2}_{\mathrm{prim}}(V) > 0$ such as $Q_4 \subset \mathbb{P}^5$ inherit primitive algebraic classes from $V$). Special subvarieties in the parameter or moduli space where additional primitive Hodge cycles emerge form the **Hodge loci** $\operatorname{NL}(\eta)$.

In prior work [2, 3], weighted Pfaffian and conormal–Cayley constructions were established for smooth projective complete-intersection Calabi–Yau fourfolds of codimension $c \ge 2$ in unweighted projective spaces $\mathbb{P}^N$ ($X_{2,5}, X_{3,4} \subset \mathbb{P}^6$, $X_{2,2,4}, X_{2,3,3} \subset \mathbb{P}^7$, $X_{2,2,2,3} \subset \mathbb{P}^8$, $X_{2,2,2,2,2} \subset \mathbb{P}^9$). However, the landscape of Calabi–Yau fourfolds extends far beyond unweighted projective complete intersections. A natural and geometrically rich class is formed by **weighted projective double-Fano Calabi–Yau fourfolds** $Y \to V$ [4, 5], where $V \subset \mathbb{P}^N$ is a smooth Fano fourfold of index $r \ge 2$, and $Y$ is realized as a double cover branched along an ample smooth divisor $B = \{F_{2r}|_V = 0\}$ in the weighted projective space $\mathbb{P}(1^{N+1}, r)$.

The flagship model in this class is the double cover of $\mathbb{P}^4$ branched along a smooth dectic hypersurface:
$$Y_{10} = \left\{ w^2 = F_{10}(x_0, x_1, x_2, x_3, x_4) \right\} \subset \mathbb{P}(1^5, 5).$$
Here $\deg(w) = 5$, $\deg(x_i) = 1$. The unique singular point of the ambient weighted projective space is $P_{\mathrm{sing}} = (0:0:0:0:0:1)$, where $w = 1$ and $x_i = 0$. On $Y_{10}$, substituting $x = 0$ yields $w^2 - F_{10}(0) = 1 \ne 0$. Thus $Y_{10}$ is completely disjoint from $P_{\mathrm{sing}}$, making a smooth dectic double cover $Y_{10}$ a smooth Calabi–Yau fourfold.

The Hodge numbers of $Y_{10}$ are extraordinarily large:
$$h^{3,1}(Y_{10}) = 976, \qquad h^{2,2}(Y_{10}) = 3952, \qquad e(Y_{10}) = 5910,$$
with $h^{1,1}(Y_{10}) = 1$ and $h^{2,1}(Y_{10}) = 0$.

### 1.1 Classification of Complete-Intersection Weighted Double-Fano CY4s

By the adjunction formula, a double cover $Y \to V$ of a smooth Fano fourfold $V$ of index $r \ge 2$ branched along $B \in |-2K_V| = |\mathcal{O}_V(2r)|$ is a smooth Calabi–Yau fourfold with $K_Y \cong \mathcal{O}_Y$. When $V = X_{d_1,\dots,d_k} \subset \mathbb{P}^{k+4}$ is a smooth projective complete intersection (after eliminating any linear equations, $d_i \ge 2$), the index is $r = 5 - \sum_{i=1}^k (d_i - 1)$, and $Y$ embeds as a well-formed quasismooth (indeed smooth, avoiding the isolated vertex $\mathbf{e}_{k+5} \in \mathbb{P}(1^{k+5}, r)$) complete intersection of multidegree $(d_1,\dots,d_k,2r)$ in $\mathbb{P}(1^{k+5}, r)$. The Fano index condition $r \ge 2$ is equivalent to
$$\sum_{i=1}^k (d_i - 1) \le 3 \qquad (d_i \ge 2),$$
which admits **exactly seven** multidegree solutions:
$$\varnothing,\quad (2),\quad (3),\quad (2,2),\quad (4),\quad (2,3),\quad (2,2,2).$$
(Without the complete-intersection restriction on $V$, additional index $r \ge 2$ Fano fourfolds exist—for instance, $\mathbb{P}^2 \times \mathbb{P}^2$ has index $r = 3$ with respect to $H = \mathcal{O}(1,1)$.) For all seven families, the degree is defined as $\deg(Y) := \int_Y H^4$ where $H = c_1(\mathcal{O}_Y(1))$:

| Family $Y$ | Ambient Space | Base Fano $V$ | Index $r$ | $\deg(Y) = \int_Y H^4$ | $c_2$ ($c_2(T_Y) = c_2 H^2$) | $e(Y)$ | $h^{3,1}(Y)$ | $h^{2,2}(Y)$ |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **$Y_{10}$** | $\mathbb{P}(1^5, 5)$ | $\mathbb{P}^4$ | 5 | 2 | 35 | 5910 | 976 | 3952 |
| **$Y_{2,8}$** | $\mathbb{P}(1^6, 4)$ | $Q_4 \subset \mathbb{P}^5$ | 4 | 4 | 23 | 4908 | 809 | 3284 |
| **$Y_{3,6}$** | $\mathbb{P}(1^6, 3)$ | $X_3 \subset \mathbb{P}^5$ | 3 | 6 | 15 | 2610 | 426 | 1752 |
| **$Y_{2,2,6}$** | $\mathbb{P}(1^7, 3)$ | $X_{2,2} \subset \mathbb{P}^6$ | 3 | 8 | 14 | 3264 | 535 | 2188 |
| **$Y_{4,4}$** | $\mathbb{P}(1^6, 2)$ | $X_4 \subset \mathbb{P}^5$ | 2 | 8 | 11 | 1464 | 235 | 988 |
| **$Y_{2,3,4}$** | $\mathbb{P}(1^7, 2)$ | $X_{2,3} \subset \mathbb{P}^6$ | 2 | 12 | 9 | 1476 | 237 | 996 |
| **$Y_{2,2,2,4}$** | $\mathbb{P}(1^8, 2)$ | $X_{2,2,2} \subset \mathbb{P}^7$ | 2 | 16 | 8 | 1632 | 263 | 1100 |

By the weighted Lefschetz hyperplane theorem [6, 7], a smooth complete intersection $Y$ of dimension $4$ in $\mathbb{P}(1^{k+5}, r)$ satisfies $H^j(Y, \mathbb{Q}) \cong H^j(\mathbb{P}(1^{k+5}, r), \mathbb{Q})$ for $j < 4$. Consequently $h^{1,1}(Y) = 1$ and $h^{2,1}(Y) = 0$ for all seven families, so the topological Euler characteristic identity reads
$$e(Y) = 4 + 2 h^{1,1}(Y) - 4 h^{2,1}(Y) + 2 h^{3,1}(Y) + h^{2,2}(Y) = 6 + 2 h^{3,1}(Y) + h^{2,2}(Y),$$
which together with Salamon's Calabi–Yau fourfold relation ($h^{2,2} = 44 + 4 h^{1,1} - 2 h^{2,1} + 4 h^{3,1} = 48 + 4 h^{3,1}$) uniquely determines $h^{3,1}(Y)$ and $h^{2,2}(Y)$ from $e(Y) = \int_Y c_4(T_Y)$.

### 1.2 Main Theorems

Our main results establish the rational Hodge Conjecture for very general members in ten infinite families of algebraic Hodge loci on $Y_{10}$.

**Theorem A (Existence, Splitting, Automatic Rigidity, and Intersection Pairing).**
*For every degree pair $1 \le a \le b \le 4$:*
1. *(Existence of smooth regular witnesses).* *There exists a nonempty Zariski-open subset of tuples $(A_a, B_b, C_{10-a}, D_{10-b}, G_5) \in \bigoplus S_d$ such that $S_{a,b} = \{A_a = B_b = 0\} \subset \mathbb{P}^4$ is a smooth complete-intersection surface, $(A_a, B_b, C_{10-a}, D_{10-b}, G_5)$ is a regular sequence in $\mathbb{C}[x_0,\dots,x_4]$, and the hypersurface $Y_{10} = \{w^2 = F_{10}\} \subset \mathbb{P}(1^5,5)$ defined by*
   $$F_{10} = G_5^2 + A_a C_{10-a} + B_b D_{10-b}$$
   *is smooth everywhere.*
2. *(Splitting).* *For any smooth $Y_{10}$ and smooth $S_{a,b}$ as above, the preimage $\pi^{-1}(S_{a,b}) \subset Y_{10}$ splits into two smooth irreducible algebraic surfaces*
   $$Z_\pm = \{A_a = B_b = 0, \quad w = \pm G_5\} \cong S_{a,b}.$$
3. *(Normal bundle and automatic rigidity).* *Under the regular-sequence hypothesis, the normal bundle $N_{Z_+/Y_{10}}$ is a rank-$2$ vector bundle fitting into the short exact sequence*
   $$0 \longrightarrow N_{Z_+/Y_{10}} \longrightarrow \mathcal{O}_{S_{a,b}}(a) \oplus \mathcal{O}_{S_{a,b}}(b) \oplus \mathcal{O}_{S_{a,b}}(5) \longrightarrow \mathcal{O}_{S_{a,b}}(10) \longrightarrow 0,$$
   *and satisfies $H^0(N_{Z_+/Y_{10}}) = H^2(N_{Z_+/Y_{10}}) = 0$ (while $h^1(N_{Z_+/Y_{10}}) = c_{(a,b)} > 0$).*
4. *(Self-intersection).* *The self-intersection of $Z_+$ in $Y_{10}$ is strictly positive:*
   $$Z_+^2 = \int_{S_{a,b}} c_2(N_{Z_+/Y_{10}}) = [50 - 5(a+b) + ab]\, ab > 0.$$
5. *(Excess intersection).* *The intersection $Z_+ \cap Z_- = S_{a,b} \cap \{G_5 = 0\}$ is one-dimensional (excess intersection), and the intersection product in $H^8(Y_{10}, \mathbb{Z})$ is*
   $$Z_+ \cdot Z_- = 5ab(a + b - 10) < 0.$$
6. *(Norm of the primitive class).* *The anti-invariant cycle class $\eta_- = [Z_+] - [Z_-] \in H^{2,2}_{\mathrm{prim}}(Y_{10}, \mathbb{Q})$ has strictly positive norm:*
   $$\eta_-^2 = 4 Z_+^2 - 2 a^2 b^2 = 2ab(10 - a)(10 - b) > 0.$$

**Theorem B (Universal Artinian Gorenstein Socle Duality).**
*Under the hypotheses of Theorem A, let $I' = (A_a, B_b, C_{10-a}, D_{10-b}, G_5) \subset P := \mathbb{C}[x_0, \dots, x_4]$ and $R' = P / I'$. Then for all ten pairs $1 \le a \le b \le 4$:*
1. *The graded algebra $R'$ is an Artinian Gorenstein complete intersection.*
2. *The socle degree of $R'$ is universally equal to $20$:*
   $$\operatorname{socdeg}(R') = a + b + (10 - a) + (10 - b) + 5 - 5 = 20,$$
   *independent of $(a,b)$, whereas the Jacobian ring $R(F_{10})$ has $\operatorname{socdeg}(R(F_{10})) = 40$. In particular, $\dim R'_{20} = 1$ and $R'_d = 0$ for all $d > 20$.*
3. *Because all minimal generators of $I'$ have degree $\le 10$, $I'_{20} = I'_{10} P_{10}$. Consequently, the residue functional $\ell_{\eta_-}(p) := \langle \operatorname{Res}(p), \eta_- \rangle$ descends to a nonzero functional on $R'_{20}$, and the algebraic tangent space $T_{\mathrm{alg}} = I'_{10} / J(F_{10})_{10}$ coincides with the Hodge-locus tangent space $T_{\mathrm{Hdg}} = \ker(B_{\eta_-}) \subset H^{3,1}(Y_{10})$ of exact codimension*
   $$c_{(a,b)} = \dim R'_{10}.$$
4. *On $H^{3,1}(Y_{10}) / T_{\mathrm{Hdg}} \cong R'_{10}$, the IVHS bilinear form $B_{\eta_-}$ induces the canonical Macaulay pairing*
   $$\mathcal{B}_{\eta_-}: R'_{10} \times R'_{10} \longrightarrow R'_{20} \cong \mathbb{C}, \qquad (\bar{u}, \bar{v}) \longmapsto \ell_{\eta_-}(\bar{u} \cdot \bar{v}),$$
   *which is non-degenerate of maximal rank $\operatorname{rank}(\mathcal{B}_{\eta_-}) = c_{(a,b)}$.*

**Theorem C (Rational Hodge Conjecture for Very General Members).**
*For every pair $1 \le a \le b \le 4$, let $L$ be an irreducible component of the Hodge locus $\mathrm{NL}(\eta_-)$ (defined over a smooth local deformation base or marked moduli cover) dominating the closure of the good-tuple image from Theorem A(1). At every smooth good point $t \in L$:*
1. *The component $L$ is smooth and reduced of codimension $c_{(a,b)}$ at $t$.*
2. *The space of primitive $(2,2)$-classes annihilated infinitesimally along $T_t L$ is one-dimensional:*
   $$W_t := \left\{ \gamma \in H^{2,2}_{\mathrm{prim}}(Y_t) : B_\gamma(T_t L, R(F_t)_{10}) = 0 \right\} \cong \left(R(F_t)_{20} / (T_t L \cdot R(F_t)_{10})\right)^* \cong (R'_{20})^* = \mathbb{C}\eta_-.$$
3. *Consequently, for very general $t \in L$,*
   $$\operatorname{Hdg}^4(Y_t, \mathbb{Q}) = \mathbb{Q} H^2 \oplus \mathbb{Q} \eta_-,$$
   *and the rational Hodge Conjecture holds unconditionally in all cohomology degrees for $Y_t$.*

---

## 2. Geometry of Weighted Double-Fano Fourfolds

### 2.1 The Ambient Weighted Projective Space $\mathbb{P}(1^5, 5)$

Let $\mathbb{P}(1^5, 5)$ be the weighted projective space with homogeneous coordinates $(x_0, x_1, x_2, x_3, x_4, w)$, where $\deg(x_i) = 1$ for $i=0,\dots,4$ and $\deg(w) = 5$. The canonical sheaf on the smooth locus is $\omega_{\mathbb{P}(1^5,5)} = \mathcal{O}(-\sum q_i) = \mathcal{O}(-10)$ [4, 6]. A hypersurface $Y_{10} = \{w^2 - F_{10}(x) = 0\}$ has degree $10$, and the unique singular point of $\mathbb{P}(1^5, 5)$ is $P_{\mathrm{sing}} = (0:0:0:0:0:1)$ with stabilizer $\boldsymbol{\mu}_5$. Evaluating $w^2 - F_{10}(x)$ at $P_{\mathrm{sing}}$ gives $1^2 - 0 = 1 \ne 0$, so $Y_{10}$ lies entirely in the smooth locus $\mathbb{P}(1^5,5)_{\mathrm{sm}}$. By adjunction, $K_{Y_{10}} = \mathcal{O}(-10 + 10)|_{Y_{10}} = \mathcal{O}_{Y_{10}}$, so smooth $Y_{10}$ is a Calabi–Yau fourfold.

**Proposition 2.1.**
*The hypersurface $Y_{10} = \{w^2 = F_{10}(x)\} \subset \mathbb{P}(1^5, 5)$ is a smooth complex 4-fold if and only if the branching hypersurface $\{F_{10} = 0\} \subset \mathbb{P}^4$ is smooth.*

*Proof.*
At any point with $w \ne 0$, $\frac{\partial}{\partial w}(w^2 - F_{10}) = 2w \ne 0$, so $Y_{10}$ is smooth there. At points with $w = 0$, we have $F_{10}(x) = 0$ and gradient $(-\partial F_{10}/\partial x_0, \dots, -\partial F_{10}/\partial x_4, 0)$, which vanishes if and only if $dF_{10} = 0$ at $x \in \{F_{10} = 0\}$. $\square$

### 2.2 Jacobian Rings and Hodge Cohomology

For a smooth dectic $\{F_{10} = 0\} \subset \mathbb{P}^4$, write $P = \mathbb{C}[x_0,\dots,x_4]$ and define the Jacobian ring
$$R(F_{10}) = P / J(F_{10}), \qquad J(F_{10}) = \left( \frac{\partial F_{10}}{\partial x_0}, \dots, \frac{\partial F_{10}}{\partial x_4} \right).$$
Since $Y_{10}$ is a double cover of $\mathbb{P}^4$ branched along $\{F_{10} = 0\}$, the cohomology of $Y_{10}$ decomposes under the deck involution $\tau: w \mapsto -w$ into invariant ($+$) and anti-invariant ($-$) subspaces:
$$H^4(Y_{10}, \mathbb{C}) = H^4(Y_{10})^+ \oplus H^4(Y_{10})^-.$$
The invariant part pulls back from $\mathbb{P}^4$: $H^4(Y_{10})^+ \cong H^4(\mathbb{P}^4, \mathbb{C}) = \mathbb{C} H^2$, where $H = c_1(\mathcal{O}_{Y_{10}}(1))$. The anti-invariant part is precisely the primitive cohomology:
$$H^4_{\mathrm{prim}}(Y_{10}, \mathbb{C}) = H^4(Y_{10})^-.$$
By Griffiths–Dolgachev–Steenbrink residue theory for weighted hypersurfaces [7, 8, 9, 10], since $\deg(w^2 - F_{10}) = 10$ and $\sum q_i = 10$, the Jacobian ring of $w^2 - F_{10}$ in degree $10(k-1)$ identifies with $R(F_{10})_{10(k-1)}$ because $\frac{\partial}{\partial w}(w^2 - F_{10}) = 2w$ eliminates $w$, yielding canonical isomorphisms
$$\operatorname{Res}: R(F_{10})_{10} \stackrel{\sim}{\longrightarrow} H^{3,1}(Y_{10}), \qquad \operatorname{Res}: R(F_{10})_{20} \stackrel{\sim}{\longrightarrow} H^{2,2}_{\mathrm{prim}}(Y_{10}).$$
Using $\dim P_d = \binom{d+4}{4}$, we have $\dim P_{10} = 1001$, $\dim P_{20} = 10626$. Because $J(F_{10})$ is generated by five regular forms of degree $9$, $\dim J(F_{10})_{10} = 5 \cdot 5 = 25$, giving
$$\dim R(F_{10})_{10} = 1001 - 25 = 976 = h^{3,1}(Y_{10}), \qquad \dim R(F_{10})_{20} = 3951 = h^{2,2}_{\mathrm{prim}}(Y_{10}),$$
so $h^{2,2}(Y_{10}) = 3952$. Note that $\operatorname{socdeg}(R(F_{10})) = 5(9 - 1) = 40$, corresponding to $H^{0,4}(Y_{10}) \cong R(F_{10})_{40}$.

---

## 3. Split Complete-Intersection Surfaces, Existence, and Automatic Rigidity

### 3.1 Existence of Smooth Regular Witnesses and Splitting (Theorem A(1)–(2))

Let $1 \le a \le b \le 4$. We first prove Theorem A(1) uniformly for all ten pairs.

*Proof of Theorem A(1).*
By Bertini's theorem, choose general forms $A_a \in P_a$ and $B_b \in P_b$ so that $S_{a,b} = \{A_a = B_b = 0\} \subset \mathbb{P}^4$ is a smooth complete-intersection surface. Since $\mathcal{O}_{S_{a,b}}(5)$ is globally generated, a general $G_5 \in P_5$ restricts to a section cutting out a smooth curve $R := S_{a,b} \cap \{G_5 = 0\}$. Because $10 - a \ge 6 > 0$ and $10 - b \ge 6 > 0$, $\mathcal{O}_R(10-a)$ and $\mathcal{O}_R(10-b)$ are globally generated on the $1$-dimensional smooth scheme $R$, so general $C_{10-a} \in P_{10-a}$ and $D_{10-b} \in P_{10-b}$ have no common zeros on $R$. Equivalently, $(A_a, B_b, C_{10-a}, D_{10-b}, G_5)$ have empty common locus in $\mathbb{P}^4$ and hence form a regular sequence in $P$.

Now consider the linear subsystem of $|\mathcal{O}_{\mathbb{P}^4}(10)|$ spanned by $G_5^2$, $A_a P_{10-a}$, and $B_b P_{10-b}$. Its base locus is $\{G_5 = A_a = B_b = 0\} = R$. By Bertini's theorem, a general member $F_{10} = G_5^2 + A_a C_{10-a} + B_b D_{10-b}$ (fixing the coefficient of $G_5^2$ to $1$) is smooth away from $R$. Along $R$, where $G_5 = A_a = B_b = 0$, the differential satisfies
$$dF_{10}|_R = C_{10-a}\, dA_a + D_{10-b}\, dB_b.$$
Because $S_{a,b}$ is smooth, $dA_a$ and $dB_b$ are linearly independent everywhere along $S_{a,b} \supset R$. Since $C_{10-a}$ and $D_{10-b}$ have no common zero on $R$, $dF_{10}$ never vanishes on $R$. Thus $\{F_{10} = 0\} \subset \mathbb{P}^4$ is smooth everywhere, and by Proposition 2.1, $Y_{10} = \{w^2 = F_{10}\}$ is smooth everywhere. $\square$

Over $S_{a,b} = \{A_a = B_b = 0\}$, the defining equation of $\pi^{-1}(S_{a,b})$ in $\mathbb{P}(1^5,5)$ becomes $w^2 - G_5^2 = (w - G_5)(w + G_5) = 0$. Therefore $\pi^{-1}(S_{a,b}) = Z_+ \cup Z_-$, where
$$Z_\pm = \{A_a = B_b = 0,\quad w = \pm G_5\} \subset Y_{10}.$$
Because $\pi|_{Z_\pm}: Z_\pm \to S_{a,b}$ is an isomorphism with inverse $x \mapsto (x, \pm G_5(x))$, $Z_+$ and $Z_-$ are smooth irreducible surfaces, proving Theorem A(2).

### 3.2 Proof of Automatic Rigidity (Theorem A(3))

In $\mathbb{P}(1^5, 5)_{\mathrm{sm}}$, $Z_+$ is a complete intersection of hypersurfaces of degrees $a, b, 5$, so $N_{Z_+/\mathbb{P}(1^5, 5)} \cong \mathcal{O}_S(a) \oplus \mathcal{O}_S(b) \oplus \mathcal{O}_S(5)$ where $S = S_{a,b}$. Writing $w^2 - F_{10} = (w - G_5)(w + G_5) - A_a C_{10-a} - B_b D_{10-b}$, its normal differential along $Z_+$ (where $w = G_5, A_a = B_b = 0$) induces a bundle homomorphism
$$\phi: \mathcal{O}_S(a) \oplus \mathcal{O}_S(b) \oplus \mathcal{O}_S(5) \longrightarrow \mathcal{O}_S(10), \qquad (s_a, s_b, s_5) \longmapsto -C_{10-a} s_a - D_{10-b} s_b + 2 G_5 s_5.$$
Since $(A_a, B_b, C_{10-a}, D_{10-b}, G_5)$ is a regular sequence, $(C_{10-a}, D_{10-b}, 2G_5)$ has no common zeros on $S$, so $\phi$ is surjective as a vector-bundle map and $N_{Z_+/Y_{10}} = \ker(\phi)$ is a rank-2 vector bundle on $Z_+ \cong S$.

Because $S \subset \mathbb{P}^4$ is a complete-intersection surface, $S$ is arithmetically Cohen–Macaulay, so $H^1(S, \mathcal{O}_S(k)) = 0$ for all $k \in \mathbb{Z}$ and the graded quotient $P/(A_a, B_b)$ computes $H^0(\mathcal{O}_S(k))$. The cohomology sequence of $\phi$ therefore reads
$$0 \longrightarrow H^0(N_{Z_+/Y_{10}}) \longrightarrow H^0(\mathcal{O}_S(a)) \oplus H^0(\mathcal{O}_S(b)) \oplus H^0(\mathcal{O}_S(5)) \stackrel{H^0(\phi)}{\longrightarrow} H^0(\mathcal{O}_S(10)) \longrightarrow H^1(N_{Z_+/Y_{10}}) \longrightarrow 0.$$
Since $(C_{10-a}, D_{10-b}, 2G_5)$ is a regular sequence on $S$ of degrees $10-a \ge 6$, $10-b \ge 6$, and $5$, all Koszul syzygies among them have degree $\ge \min(5 + (10-b), (10-a)+(10-b)) \ge 11 > 10$. Thus $H^0(\phi)$ is injective, yielding
$$H^0(N_{Z_+/Y_{10}}) = 0.$$
By adjunction and Serre duality on the Calabi–Yau fourfold $Y_{10}$ ($K_{Y_{10}} \cong \mathcal{O}_{Y_{10}}$), we have $N_{Z_+/Y_{10}}^* \otimes K_{Z_+} \cong N_{Z_+/Y_{10}}$, whence $H^2(N_{Z_+/Y_{10}}) \cong H^0(N_{Z_+/Y_{10}})^* = 0$. Moreover, $H^1(N_{Z_+/Y_{10}}) \cong \operatorname{coker}(H^0(\phi)) \cong R'_{10}$, which has positive dimension $c_{(a,b)} > 0$. This proves Theorem A(3).

### 3.3 Self-Intersection, Excess Intersection, and Norm Computation (Theorem A(4)–(6))

The total Chern class of $N_{Z_+/Y_{10}}$ is
$$c(N_{Z_+/Y_{10}}) = \frac{(1 + aH_S)(1 + bH_S)(1 + 5H_S)}{1 + 10H_S} = 1 + (a + b - 5)H_S + [50 - 5(a+b) + ab] H_S^2 \pmod{H_S^3}.$$
Since $\int_S H_S^2 = ab$, the self-intersection of $Z_+$ in $Y_{10}$ is
$$Z_+^2 = \int_S c_2(N_{Z_+/Y_{10}}) = [50 - 5(a+b) + ab]\, ab.$$
For all $1 \le a \le b \le 4$, $5(a+b) - ab \le 40 - 16 = 24 < 50$, so $Z_+^2 > 0$, proving Theorem A(4).

In cohomology, $[Z_+] + [Z_-] = \pi^*[S_{a,b}] = ab H^2$, and $H^2 \cdot [Z_+] = H^2 \cdot [Z_-] = \int_S H_S^2 = ab$. Since $\int_{Y_{10}} H^4 = 2$, squaring $[Z_+] + [Z_-] = ab H^2$ yields
$$2 Z_+^2 + 2(Z_+ \cdot Z_-) = ([Z_+] + [Z_-])^2 = a^2 b^2 \int_{Y_{10}} H^4 = 2 a^2 b^2.$$
Substituting $Z_+^2 = [50 - 5(a+b) + ab]\, ab$ gives
$$Z_+ \cdot Z_- = a^2 b^2 - Z_+^2 = ab\,[ab - 50 + 5(a+b) - ab] = 5ab(a + b - 10) < 0.$$
Geometrically, $Z_+ \cap Z_- = R = S_{a,b} \cap \{G_5 = 0\}$ is a $1$-dimensional curve rather than a $0$-dimensional transverse locus; when $R$ is smooth, excess intersection computes $Z_+ \cdot Z_- = \int_R c_1(E_{\mathrm{exc}})$ with excess bundle $E_{\mathrm{exc}} = \mathcal{O}_R(a + b - 10)$, giving $\deg(R)(a + b - 10) = 5ab(a + b - 10)$.

Finally, $\tau^*([Z_+]) = [Z_-]$ places $\eta_- := [Z_+] - [Z_-]$ in $H^4(Y_{10}, \mathbb{Q})^- = H^4_{\mathrm{prim}}(Y_{10}, \mathbb{Q})$; since $Z_\pm$ are algebraic surfaces, $\eta_- \in H^{2,2}_{\mathrm{prim}}(Y_{10}, \mathbb{Q})$. Using $Z_-^2 = Z_+^2$, its norm is
$$\eta_-^2 = ([Z_+] - [Z_-])^2 = 2 Z_+^2 - 2(Z_+ \cdot Z_-) = 4 Z_+^2 - 2 a^2 b^2 = 2ab\,[100 - 10(a+b) + ab] = 2ab(10-a)(10-b) > 0.$$
This proves Theorem A(5) and Theorem A(6). The exact invariants for all ten families are:

| Surface $S_{a,b}$ | $\deg(S)$ | $\int_S c_2(N)$ ($= Z_+^2$) | $Z_+ \cdot Z_-$ | $\eta_-^2$ | Codimension $c_{(a,b)}$ | Pfaffian Twist $c$ |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **$S_{1,1}$** | 1 | 41 | $-40$ | 162 | 39 | $-3$ |
| **$S_{1,2}$** | 2 | 74 | $-70$ | 288 | 72 | $-2$ |
| **$S_{1,3}$** | 3 | 99 | $-90$ | 378 | 97 | $-1$ |
| **$S_{1,4}$** | 4 | 116 | $-100$ | 432 | 112 | $0$ |
| **$S_{2,2}$** | 4 | 136 | $-120$ | 512 | 134 | $-1$ |
| **$S_{2,3}$** | 6 | 186 | $-150$ | 672 | 182 | $0$ |
| **$S_{2,4}$** | 8 | 224 | $-160$ | 768 | 212 | $1$ |
| **$S_{3,3}$** | 9 | 261 | $-180$ | 882 | 249 | $1$ |
| **$S_{3,4}$** | 12 | 324 | $-180$ | 1008 | 292 | $2$ |
| **$S_{4,4}$** | 16 | 416 | $-160$ | 1152 | 344 | $3$ |

---

## 4. Universal Artinian Gorenstein Socle Duality

### 4.1 Algebraic Deformations and Inclusion $T_{\mathrm{alg}} \subseteq T_{\mathrm{Hdg}}$

Let $U_{a,b} \subset P_a \oplus P_b \oplus P_{10-a} \oplus P_{10-b} \oplus P_5$ denote the nonempty Zariski-open subset of tuples $(A_a, B_b, C_{10-a}, D_{10-b}, G_5)$ satisfying Theorem A(1), and consider the polynomial map
$$\Phi: U_{a,b} \longrightarrow P_{10}, \qquad \Phi(A_a, B_b, C_{10-a}, D_{10-b}, G_5) = G_5^2 + A_a C_{10-a} + B_b D_{10-b}.$$
Its differential at a tuple $(A_a, B_b, C_{10-a}, D_{10-b}, G_5)$ sends $(\delta A_a, \delta B_b, \delta C_{10-a}, \delta D_{10-b}, \delta G_5)$ to
$$\delta F_{10} = 2 G_5\, \delta G_5 + C_{10-a}\, \delta A_a + A_a\, \delta C_{10-a} + D_{10-b}\, \delta B_b + B_b\, \delta D_{10-b}.$$
Because every element of degree $10$ in $I' := (A_a, B_b, C_{10-a}, D_{10-b}, G_5) \subset P$ can be written in this form, the image of $d\Phi$ is precisely $I'_{10}$. Moreover, the partial derivatives of $F_{10}$ satisfy
$$\frac{\partial F_{10}}{\partial x_i} = 2 G_5 \frac{\partial G_5}{\partial x_i} + C_{10-a} \frac{\partial A_a}{\partial x_i} + A_a \frac{\partial C_{10-a}}{\partial x_i} + D_{10-b} \frac{\partial B_b}{\partial x_i} + B_b \frac{\partial D_{10-b}}{\partial x_i} \in I',$$
so $J(F_{10}) \subset I'$. Under the Kodaira–Spencer isomorphism $H^1(Y_{10}, T_{Y_{10}}) \cong R(F_{10})_{10} \cong H^{3,1}(Y_{10})$ (identifying first-order deformations of $Y_{10}$ with polynomial deformations modulo $J(F_{10})_{10}$), the image of $d\Phi$ defines the algebraic tangent subspace
$$T_{\mathrm{alg}} := I'_{10} / J(F_{10})_{10} \subset R(F_{10})_{10} \cong H^{3,1}(Y_{10}),$$
whose quotient is $R(F_{10})_{10} / T_{\mathrm{alg}} \cong P_{10}/I'_{10} = R'_{10}$, where $R' := P / I'$. Because the algebraic surfaces $Z_+, Z_-$ deform flatly over $U_{a,b}$, the class $\eta_- = [Z_+] - [Z_-]$ remains of Hodge type $(2,2)$ over $U_{a,b}$, giving the tangent inclusion
$$T_{\mathrm{alg}} \subseteq T_{\mathrm{Hdg}},$$
where $T_{\mathrm{Hdg}} \subset H^{3,1}(Y_{10})$ is the Zariski tangent space to the Hodge locus of $\eta_-$. The equality $T_{\mathrm{alg}} = T_{\mathrm{Hdg}}$ is not assumed; it is proved in §4.3.

### 4.2 Universal Socle Degree Identity (Theorem B(1)–(2))

When $(A_a, B_b, C_{10-a}, D_{10-b}, G_5)$ is a regular sequence in $P = \mathbb{C}[x_0,\dots,x_4]$, the quotient $R' = P / I'$ is an Artinian complete intersection, hence an **Artinian Gorenstein graded algebra** [11, 12], with Hilbert series polynomial
$$P_{R'}(t) = \frac{(1 - t^a)(1 - t^b)(1 - t^{10-a})(1 - t^{10-b})(1 - t^5)}{(1 - t)^5}.$$
Since the sum of the five generator degrees is $a + b + (10 - a) + (10 - b) + 5 = 25$, the socle degree is
$$\operatorname{socdeg}(R') = \sum_{i=1}^5 \deg f_i - 5 = 25 - 5 = 20,$$
**identically equal to $20$ for all ten pairs $(a,b)$**. By Artinian Gorenstein duality [11, 12], $\dim R'_{20} = 1$, $R'_d = 0$ for $d > 20$, and $\dim R'_d = \dim R'_{20-d}$. Notably, while the ambient Jacobian ring $R(F_{10})$ has $\operatorname{socdeg}(R(F_{10})) = 40$, the auxiliary quotient $R'$ has socle degree $20$, matching the middle Hodge degree $H^{2,2}_{\mathrm{prim}}(Y_{10}) \cong R(F_{10})_{20}$. This proves Theorem B(1)–(2).

### 4.3 Degree-Generation Identity, IVHS Descent, and Macaulay Duality (Theorem B(3)–(4))

The Kodaira–Spencer action after choosing a nowhere-vanishing holomorphic $4$-form $\Omega \in H^{4,0}(Y_{10})$ identifies $H^1(T_{Y_{10}}) \cong H^{3,1}(Y_{10})$ and realizes the IVHS map $\bar{\nabla}: H^1(T_{Y_{10}}) \otimes H^{3,1}(Y_{10}) \to H^{2,2}(Y_{10})$ as polynomial multiplication in the Jacobian ring [7, 8, 9]:
$$R(F_{10})_{10} \times R(F_{10})_{10} \longrightarrow R(F_{10})_{20}.$$
Contracting with $\eta_- \in H^{2,2}_{\mathrm{prim}}(Y_{10})$ defines the symmetric bilinear form
$$B_{\eta_-}(u, v) = \langle \operatorname{Res}(u \cdot v), \eta_- \rangle = \ell_{\eta_-}(u \cdot v), \qquad \ell_{\eta_-}(p) := \langle \operatorname{Res}(p), \eta_- \rangle \quad (p \in R(F_{10})_{20}),$$
whose radical is precisely $T_{\mathrm{Hdg}} = \ker(\bar{\nabla}(\cdot, \eta_-): H^1(T_{Y_{10}}) \to H^3(\Omega_{Y_{10}}^1) = H^{1,3}(Y_{10}))$.

To descend $\ell_{\eta_-}$ to $R'_{20}$ without circularity, observe that every minimal generator $f \in \{A_a, B_b, C_{10-a}, D_{10-b}, G_5\}$ of $I'$ has degree $e = \deg(f) \le 10$ (indeed $10 - a \le 9$, $10 - b \le 9$). Because polynomial multiplication $P_{10-e} \otimes P_{10} \to P_{20-e}$ is surjective for $0 \le e \le 10$, it follows immediately that
$$I'_{20} = I'_{10} P_{10},$$
and hence in $R(F_{10})_{20}$ we have
$$\operatorname{im}\!\left(T_{\mathrm{alg}} \otimes R(F_{10})_{10} \longrightarrow R(F_{10})_{20}\right) = I'_{20} / J(F_{10})_{20}.$$
Since $\eta_-$ remains of Hodge type $(2,2)$ along $U_{a,b}$, Griffiths transversality gives $B_{\eta_-}(T_{\mathrm{alg}}, R(F_{10})_{10}) = 0$, i.e., $\ell_{\eta_-}(I'_{20}/J(F_{10})_{20}) = 0$. Therefore $\ell_{\eta_-}$ descends to a linear functional on $R(F_{10})_{20} / (I'_{20}/J(F_{10})_{20}) \cong P_{20}/I'_{20} = R'_{20} \cong \mathbb{C}$.

Next, we prove that this descended functional $\ell_{\eta_-} \in (R'_{20})^*$ is nonzero. Multiplication $R(F_{10})_{10} \otimes R(F_{10})_{10} \to R(F_{10})_{20}$ is surjective (since $P_{10} \otimes P_{10} \to P_{20}$ is surjective). Because the intersection pairing $\langle \cdot, \cdot \rangle$ is non-degenerate on $H^{2,2}_{\mathrm{prim}}(Y_{10})$ (by the Hodge–Riemann bilinear relations) and $\eta_-^2 > 0$ implies $\eta_- \ne 0$, the functional $\ell_{\eta_-}: R(F_{10})_{20} \to \mathbb{C}$ is nonzero. Since it vanishes on $I'_{20}/J(F_{10})_{20}$, its descent to $R'_{20} \cong \mathbb{C}$ is nonzero.

Thus $B_{\eta_-}$ factors through the induced pairing on $R'_{10} = R(F_{10})_{10}/T_{\mathrm{alg}}$:
$$\mathcal{B}_{\eta_-}: R'_{10} \times R'_{10} \longrightarrow R'_{20} \cong \mathbb{C}, \qquad (\bar{u}, \bar{v}) \longmapsto \ell_{\eta_-}(\bar{u} \cdot \bar{v}).$$
Up to a nonzero scalar, $\mathcal{B}_{\eta_-}$ is the canonical Macaulay pairing of the Artinian Gorenstein ring $R'$ in degree $10 = \frac{1}{2}\operatorname{socdeg}(R')$. By Macaulay duality [11, 12], $\mathcal{B}_{\eta_-}$ is non-degenerate on $R'_{10}$, so
$$\operatorname{rad}(B_{\eta_-}) = T_{\mathrm{alg}}, \qquad T_{\mathrm{Hdg}} = T_{\mathrm{alg}}, \qquad \operatorname{codim} T_{\mathrm{Hdg}} = \operatorname{rank}(\mathcal{B}_{\eta_-}) = \dim R'_{10} = c_{(a,b)}.$$
This completes the proof of Theorem B(3)–(4) without circularity.

---

## 5. Regularity of the Hodge Locus and the Rational Hodge Conjecture

### 5.1 Smoothness and Reducedness of the Hodge Locus (Theorem C(1))

By the Cattani–Deligne–Kaplan theorem [13], the Hodge locus $\mathrm{NL}(\eta_-)$ is a countable union of algebraic subvarieties (on the parameter space of smooth dectics or a marked cover). To avoid coarse-moduli quotient singularities, we work on the smooth parameter space $V_{\mathrm{sm}} \subset \mathbb{P}(P_{10})$ of smooth dectic hypersurfaces (or an analytic/étale local slice $\mathcal{S} \to \mathbb{P}(P_{10})$ passing through $F_{10}$ with tangent space $R(F_{10})_{10}$, where $\eta_-$ is locally marked as a flat section of $R^4 \pi_* \mathbb{Z}$).

On the open subset $U_{a,b}$, the map $\Phi: U_{a,b} \to \mathbb{P}(P_{10})$ has differential with image $I'_{10} \subset P_{10}$ modulo $\mathbb{C} F_{10}$, and since the Hilbert function of the complete intersection $R'$ is constant on $U_{a,b}$, $\operatorname{rank}(d\Phi) = 1000 - c_{(a,b)}$ is constant (modulo scaling). Passing to the local deformation slice (quotienting by $\mathrm{PGL}_5$ symmetries, all of which fix $P_{\mathrm{sing}}$ and act smoothly with finite stabilizers on smooth hypersurfaces of degree $10$), the local image of $U_{a,b}$ is a smooth germ $B_0$ of dimension $976 - c_{(a,b)}$ inside $(\operatorname{Def}(Y_{10}), 0)$. Because $\eta_-$ remains of type $(2,2)$ along $B_0$, we have an inclusion of analytic germs $B_0 \subseteq (\mathrm{NL}(\eta_-), 0)$. On Zariski tangent spaces, Theorem B(3) gives
$$T_0 \mathrm{NL}(\eta_-) = \ker\!\left( \bar{\nabla}(\cdot, \eta_-): H^1(T_{Y_{10}}) \longrightarrow H^3(\Omega^1_{Y_{10}}) = H^{1,3}(Y_{10}) \right) = T_{\mathrm{Hdg}} = T_{\mathrm{alg}} = T_0 B_0,$$
of dimension $976 - c_{(a,b)}$. Equality of geometric dimension and Zariski embedding dimension proves that $(\mathrm{NL}(\eta_-), 0) = B_0$ is **smooth and reduced** of codimension $c_{(a,b)}$ at every good point. Defining $L$ to be an irreducible component of the Hodge locus (on the marked cover of $V_{\mathrm{sm}}$) containing the dense open image of an irreducible component of $U_{a,b}$ proves Theorem C(1).

### 5.2 Uniqueness of Persistent Hodge Classes and Very General RHC (Theorem C(2)–(3))

Let $t \in L$ be a smooth good point corresponding to a tuple in $U_{a,b}$, and define the infinitesimal annihilator subspace
$$W_t := \left\{ \gamma \in H^{2,2}_{\mathrm{prim}}(Y_t) : B_\gamma(T_t L, R(F_t)_{10}) = 0 \right\}.$$
Using $T_t L = I'_{10}/J(F_t)_{10}$ and the degree-generation identity $I'_{20} = I'_{10} P_{10}$ from §4.3, we have $T_t L \cdot R(F_t)_{10} = I'_{20}/J(F_t)_{20}$. By non-degeneracy of the polarization cup-product pairing on $H^{2,2}_{\mathrm{prim}}(Y_t)$ (Hodge–Riemann bilinear relations) and the residue isomorphism $H^{2,2}_{\mathrm{prim}}(Y_t) \cong R(F_t)_{20}$, the assignment $\gamma \mapsto \ell_\gamma := \langle \operatorname{Res}(\cdot), \gamma \rangle$ gives an isomorphism
$$W_t \stackrel{\sim}{\longrightarrow} \left( R(F_t)_{20} / (I'_{20}/J(F_t)_{20}) \right)^* \cong (R'_{20})^*.$$
Since $\dim R'_{20} = 1$ and $\ell_{\eta_-} \ne 0$, it follows that $W_t = \mathbb{C} \eta_-$, proving Theorem C(2).

Now consider the rational Hodge locus on $L$. To globalize the very-general conclusion without relying on an analytic marking cover, work over the smooth algebraic parameter space $V_{\mathrm{sm}} \subset \mathbb{P}(P_{10})$ (or a smooth quasi-projective base $L^\circ \subset V_{\mathrm{sm}}$ with a finite étale cover $\widetilde{L}^\circ \to L^\circ$ on which the tautological class $\eta_-$ is single-valued, obtained from a dense open subset of an algebraic component of the integral Hodge locus [13]). By the Cattani–Deligne–Kaplan theorem [13], the total integral/rational Hodge locus of the primitive variation $R^4 \pi_* \mathbb{Q}_{\mathrm{prim}}|_{\widetilde{L}^\circ}$ is a countable union of closed algebraic subvarieties (enumerating all components parametrizing rational classes across the entire local system, not merely classes Hodge at a single reference fiber), and their images under the finite projection $\widetilde{L}^\circ \to L^\circ$ form a countable union of closed algebraic subvarieties of $L^\circ$. Any component dominating $\widetilde{L}^\circ$ carries a locally constant rational $(2,2)$-section $\gamma$ over a dense open subset; along a good point $t$, Griffiths transversality forces $B_\gamma(T_t L, R(F_t)_{10}) = 0$, hence $\gamma \in W_t = \mathbb{C}\eta_-$. All remaining components have proper closed algebraic images in $L^\circ$. Therefore, for a **very general** point $t \in L^\circ$ (outside this countable union of proper closed algebraic subvarieties), every rational primitive Hodge class $\gamma \in H^{2,2}_{\mathrm{prim}}(Y_t, \mathbb{Q}) \cap H^{2,2}(Y_t)$ lies in $W_t = \mathbb{C}\eta_-$. Writing $\gamma = \lambda \eta_-$ with $\lambda \in \mathbb{C}$, pairing with the rational class $\eta_-$ gives
$$\lambda = \frac{\langle \gamma, \eta_- \rangle}{\eta_-^2} \in \mathbb{Q}$$
since $\eta_-^2 > 0$. Combining with $H^4(Y_t, \mathbb{Q})^+ = \mathbb{Q} H^2$ yields
$$\operatorname{Hdg}^4(Y_t, \mathbb{Q}) = \mathbb{Q} H^2 \oplus \mathbb{Q} \eta_-,$$
where both generators are algebraic ($H^2$ and $\eta_- = [Z_+] - [Z_-]$). In the remaining even degrees, weak and hard Lefschetz give $H^2(Y_t, \mathbb{Q}) = \mathbb{Q} H$ and $H^6(Y_t, \mathbb{Q}) = \mathbb{Q} H^3$, both algebraic. Thus the rational Hodge Conjecture holds unconditionally in all degrees for very general $Y_t \in L$. This proves Theorem C(3).

---

## 6. Universal $4 \times 4$ Weighted Pfaffian Representation

In this section we show that every split complete-intersection surface family $S_{a,b}$ on $Y_{10}$ ($1 \le a \le b \le 4$) admits a canonical $4 \times 4$ weighted skew-symmetric Pfaffian representation, exhibiting $Y_{10}$ as a Pfaffian hypersurface over the smooth locus $\mathbb{P}(1^5,5)_{\mathrm{sm}}$ (or the weighted-projective stack $[\mathbb{P}(1^5,5)]$). Note that $\mathcal{O}(k)$ is a reflexive rank-$1$ sheaf on the coarse space $\mathbb{P}(1^5,5)$ and is locally free on $\mathbb{P}(1^5,5)_{\mathrm{sm}} \supset Y_{10}$ (or everywhere on the stack).

### 6.1 The $4 \times 4$ Skew-Symmetric Matrix, Bundle Cokernel, and Section Zero Loci

**Proposition 6.1 (Universal Weighted Pfaffian Representation).**
*For every pair $1 \le a \le b \le 4$, let $Y_{10} = \{w^2 - F_{10} = 0\} \subset \mathbb{P}(1^5, 5)_{\mathrm{sm}}$ with regular sequence $(A_a, B_b, C_{10-a}, D_{10-b}, G_5)$ and $F_{10} = G_5^2 + A_a C_{10-a} + B_b D_{10-b}$. On $\mathbb{P}(1^5,5)_{\mathrm{sm}}$, define the rank-$4$ split vector bundle*
$$E = \mathcal{O} \oplus \mathcal{O}(10 - a - b) \oplus \mathcal{O}(5 - b) \oplus \mathcal{O}(5 - a)$$
*and twist $c = a + b - 5$. Then the $4 \times 4$ skew-symmetric matrix*
$$M(x, w) = \begin{pmatrix} 0 & w - G_5 & A_a & B_b \\ -(w - G_5) & 0 & -D_{10-b} & C_{10-a} \\ -A_a & D_{10-b} & 0 & w + G_5 \\ -B_b & -C_{10-a} & -(w + G_5) & 0 \end{pmatrix}$$
*defines a homogeneous skew-symmetric bundle homomorphism $M: E^*(-c) \to E$ on $\mathbb{P}(1^5,5)_{\mathrm{sm}}$ whose Pfaffian is $\operatorname{Pf}(M) = w^2 - F_{10}$. Moreover:*
1. *On $Y_{10}$, $M|_{Y_{10}}$ has constant rank $2$ everywhere, so its cokernel $\mathcal{F} = \operatorname{coker}(M|_{Y_{10}})$ is a rank-$2$ vector bundle on all of $Y_{10}$ (and a torsion sheaf supported on $Y_{10}$ in $\mathbb{P}(1^5,5)_{\mathrm{sm}}$).*
2. *Using zero-based indexing $(e_0, e_1, e_2, e_3)$ for the summands of $E$, the second basis inclusion $\mathcal{O}(10-a-b) \to \mathcal{F}$ defines a global section $\bar{e}_1 \in H^0(Y_{10}, \mathcal{F}(a+b-10))$ whose exact zero locus is $Z_- = \{A_a = B_b = w + G_5 = 0\}$; pulling back by the deck involution $\tau: w \mapsto -w$ gives $\tau^*(\bar{e}_1) \in H^0(Y_{10}, \tau^*\mathcal{F}(a+b-10))$ with exact zero locus $Z_+ = \{A_a = B_b = w - G_5 = 0\}$.*

*Proof.*
Let $u = (u_0, u_1, u_2, u_3) = (0, 10 - a - b, 5 - b, 5 - a)$ be the summand weights of $E$. For $M: \bigoplus_{j=0}^3 \mathcal{O}(-u_j - c) \to \bigoplus_{i=0}^3 \mathcal{O}(u_i)$ to be homogeneous, the $(i,j)$-entry must have degree $u_i + u_j + c$. With $c = a + b - 5$:
- $\deg(M_{0,1}) = 0 + (10 - a - b) + (a + b - 5) = 5 = \deg(w - G_5)$,
- $\deg(M_{0,2}) = 0 + (5 - b) + (a + b - 5) = a = \deg(A_a)$,
- $\deg(M_{0,3}) = 0 + (5 - a) + (a + b - 5) = b = \deg(B_b)$,
- $\deg(M_{1,2}) = (10 - a - b) + (5 - b) + (a + b - 5) = 10 - b = \deg(-D_{10-b})$,
- $\deg(M_{1,3}) = (10 - a - b) + (5 - a) + (a + b - 5) = 10 - a = \deg(C_{10-a})$,
- $\deg(M_{2,3}) = (5 - b) + (5 - a) + (a + b - 5) = 5 = \deg(w + G_5)$.

Expanding the Pfaffian yields $\operatorname{Pf}(M) = (w - G_5)(w + G_5) - A_a C_{10-a} - B_b D_{10-b} = w^2 - F_{10}$. Because $M$ is skew-symmetric, its rank is even everywhere on $Y_{10} = \{\operatorname{Pf}(M) = 0\}$; it could drop from $2$ to $0$ only where all entries of $M$ vanish, i.e., $w - G_5 = w + G_5 = A_a = B_b = C_{10-a} = D_{10-b} = 0$, which requires $G_5 = A_a = B_b = C_{10-a} = D_{10-b} = 0$, impossible on $\mathbb{P}^4$ by the regular-sequence hypothesis. Hence $\operatorname{rank}(M|_{Y_{10}}) = 2$ everywhere on $Y_{10}$, and $\mathcal{F} = \operatorname{coker}(M|_{Y_{10}})$ is locally free of rank $2$ on all of $Y_{10}$.

Finally, let $M^\#$ be the skew-symmetric Pfaffian adjugate of $M$:
$$M^\# = \begin{pmatrix} 0 & -(w+G_5) & C_{10-a} & D_{10-b} \\ w+G_5 & 0 & -B_b & A_a \\ -C_{10-a} & B_b & 0 & -(w-G_5) \\ -D_{10-b} & -A_a & w-G_5 & 0 \end{pmatrix},$$
which satisfies $M M^\# = M^\# M = \operatorname{Pf}(M) I_4$. On $Y_{10}$, $\operatorname{Pf}(M) = 0$ and $\operatorname{rank}(M) = 2$ everywhere, so the complex $E^*(-c)|_{Y_{10}} \xrightarrow{M} E|_{Y_{10}} \xrightarrow{M^\#} E^*(c+10)|_{Y_{10}}$ is exact in the middle (i.e., $\ker M^\# = \operatorname{im} M$) as vector bundles on $Y_{10}$, and $M^\#$ induces a locally split injection $\mathcal{F} = E|_{Y_{10}}/\operatorname{im}(M) \hookrightarrow E^*(c+10)|_{Y_{10}}$. Consequently, for each $j \in \{0,1,2,3\}$, the image $\bar{e}_j$ of $e_j$ in $\mathcal{F}$ maps under this locally split injection to the $j$-th column of $M^\#$, so the zero subscheme $Z(\bar{e}_j) \subset Y_{10}$ is cut out **scheme-theoretically** by the ideal generated by the entries of the $j$-th column of $M^\#$. Inspecting column $1$ of $M^\#$ gives the exact ideal $(w + G_5, A_a, B_b)$ cutting out $Z_-$ (while columns $0, 2, 3$ cut out $\{C_{10-a}=D_{10-b}=w+G_5=0\}$, $\{B_b=C_{10-a}=w-G_5=0\}$, and $\{A_a=D_{10-b}=w-G_5=0\}$ respectively). Since $e_1$ spans the summand $\mathcal{O}(10-a-b) \subset E$, its image gives $\bar{e}_1 \in H^0(Y_{10}, \mathcal{F}(a+b-10))$ with zero scheme $Z_-$, and $\tau^*(\bar{e}_1) \in H^0(Y_{10}, \tau^*\mathcal{F}(a+b-10))$ cuts out $\tau^{-1}(Z_-) = Z_+$. Notice that $c = a + b - 5$ is $0$ for $S_{1,4}, S_{2,3}$, negative for $S_{1,1}, S_{1,2}, S_{1,3}, S_{2,2}$, and positive for $S_{2,4}, S_{3,3}, S_{3,4}, S_{4,4}$. $\square$

---

## 7. Computational Verification

The numerical invariants, algebraic Hilbert/Pfaffian identities, and explicit $(1,1)$ witness checks in this paper are verified by the exact zero-float Python script `verify_double_fano_cy4.py` (using `sympy.QQ` and exact integer arithmetic, with consistency against `verify_output.txt` checked by `check_consistency.py`).

### 7.1 Verification Summary

1. **Topological Invariants of the 7 Complete-Intersection Families:**
   Verified exact $\deg(Y)$, $c_1(T_Y) = 0$, $c_2(T_Y)$, $\chi(\mathcal{O}_Y) = 2$, $e(Y)$, and Hodge numbers $h^{3,1}, h^{2,2}$ (assuming $h^{1,1}=1, h^{2,1}=0$ from weighted Lefschetz) for all seven families ($Y_{10}, Y_{2,8}, Y_{3,6}, Y_{2,2,6}, Y_{4,4}, Y_{2,3,4}, Y_{2,2,2,4}$).
2. **Universal Intersection Numbers and Socle Degree:**
   Verified for all ten pairs $(a,b)$ the exact values of $Z_+^2$, $Z_+ \cdot Z_-$, $\eta_-^2$, the relation $2 Z_+^2 + 2(Z_+ \cdot Z_-) = 2 a^2 b^2$, and the Hilbert series polynomial of $R'$, confirming $\operatorname{socdeg}(R') = 20$, $\dim R'_{20} = 1$, and $c_{(a,b)} = \dim R'_{10}$.
3. **Exact Smoothness, Regularity, and Macaulay Duality Witness over $\mathbb{Q}$:**
   For the explicit rational $S_{1,1}$ witness $F_{10} = (x_2^5 + x_3^5 + x_4^5)^2 + x_0(x_0^9 + x_2^9) + x_1(x_1^9 + x_4^9)$, computed grevlex Gröbner bases over $\mathbb{Q}$ of both the full gradient ideal $J(F_{10})$ (verifying $x_i^{41} \in J(F_{10})$ for all $i=0,\dots,4$, certifying full projective smoothness) and $I' = (x_0, x_1, x_0^9+x_2^9, x_1^9+x_4^9, G_5)$ (verifying $x_i^{21} \in I'$, certifying the regular sequence). Computed the $66$-dimensional space $S_{10}$, the $231$-dimensional space $S_{20}$, the $1$-dimensional algebraic socle functional on $R'_{20}$, and verified that the $39 \times 39$ Macaulay pairing matrix $B$ has exact rank $39$ over $\mathbb{Q}$.
4. **Universal $4 \times 4$ Pfaffian, Adjugate Zero Loci, and Zero-Float Guard:**
   Verified $\operatorname{Pf}(M) = w^2 - F_{10}$, $\det(M) = \operatorname{Pf}(M)^2$, the adjugate identity $M M^\# = M^\# M = \operatorname{Pf}(M) I_4$, the exact entries of each column of $M^\#$, and the homogeneous bundle weights for all ten $(a,b)$ pairs. The script uses exclusively `sympy.QQ` and exact integers, aborts if run under `-O` or `-OO`, and avoids floating-point types.

---

## References

[1] C. Voisin, *Hodge Theory and Complex Algebraic Geometry, I & II*, Cambridge Studies in Advanced Mathematics, Cambridge University Press, 2002.

[2] Research Station Repository, *Weighted Pfaffian Complete-Intersection Fourfolds: Polarization-Only Variational Hodge Conjecture, Fivefold Bloch Semiregularity, and Bounded-Codimension Atypical Hodge Loci*, Benchmark dataset `hodge_conjecture_221/v1` (2026).

[3] Research Station Repository, *Non-Pfaffian Conormal–Cayley Surface Loci on All Six Projective Calabi–Yau Fourfold Complete Intersections of Codimension $c \ge 2$*, Benchmark dataset `hodge_conjecture_228/v1` (2026).

[4] M. Reid, *Young person's guide to canonical singularities*, Proc. Sympos. Pure Math. 46 (1987), 345–414.

[5] A. R. Iano-Fletcher, *Working with weighted complete intersections*, Explicit birational geometry of 3-folds, London Math. Soc. Lecture Note Ser. 281, Cambridge Univ. Press, 2000, pp. 101–173.

[6] I. Dolgachev, *Weighted projective varieties*, Group Actions and Vector Fields (Vancouver, 1981), Lecture Notes in Math. 956, Springer, 1982, pp. 34–71.

[7] J. Steenbrink, *Intersection form for quasi-homogeneous singularities*, Compositio Math. 34 (1977), no. 2, 211–223.

[8] P. Griffiths, *Periods of integrals on algebraic manifolds, I, II, III*, Amer. J. Math. 90 (1968), 568–626, 805–865; Publ. Math. IHÉS 38 (1970), 125–180.

[9] J. Carlson, M. Green, P. Griffiths, J. Harris, *Infinitesimal variations of Hodge structure I*, Compositio Math. 50 (1983), 109–205.

[10] A. Dimca, *Singularities and Topology of Hypersurfaces*, Universitext, Springer-Verlag, New York, 1992.

[11] F. S. Macaulay, *The Algebraic Theory of Modular Systems*, Cambridge Tracts in Math. and Math. Phys., no. 19, Cambridge Univ. Press, 1916.

[12] D. Eisenbud, *Commutative Algebra with a View Toward Algebraic Geometry*, Graduate Texts in Mathematics 150, Springer-Verlag, New York, 1995.

[13] E. Cattani, P. Deligne, A. Kaplan, *On the Hodge locus of a variety*, J. Amer. Math. Soc. 8 (1995), no. 2, 483–518.
