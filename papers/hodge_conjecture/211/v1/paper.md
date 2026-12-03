# Explicit Homological Projective Duality Anti-Isometries, Non-Hermitian Orthogonal Monodromy, and the Mixed-Power Rational Hodge Conjecture for Pfaffian and Grassmannian Fano Fourfolds

## Abstract

We study the two surface-dual Homological Projective Duality (HPD) pairs arising from linear sections of the Grassmannian $\operatorname{Gr}(2,7) \subset \mathbb{P}^{20}$ and the Pfaffian variety $\operatorname{Pf}(4,7) \subset \mathbb{P}^{20}$: the $r=8$ pair consisting of a smooth Pfaffian Fano fourfold $Y_8 = \operatorname{Pf}(4,7) \cap \mathbb{P}^7$ of index $1$ and degree $14$ with its dual canonically embedded surface $X_8 = \operatorname{Gr}(2,7) \cap \mathbb{P}^{12}$ of degree $42$ ($p_g = 13$, $q = 0$, $K^2 = 42$), and the $r=6$ pair consisting of a smooth Grassmannian Fano fourfold $X_6 = \operatorname{Gr}(2,7) \cap \mathbb{P}^{14}$ of degree $42$ with its dual surface $Y_6 = \operatorname{Pf}(4,7) \cap \mathbb{P}^5$ of degree $14$ ($p_g = 6$, $q = 0$, $K^2 = 14$). While individual rational Hodge and coniveau-$1$ statements on smooth Fano fourfolds follow from rational connectedness and Bloch–Srinivas decomposition of the diagonal, Laterveer's Grassmannian–Pfaffian motivic theorem explicitly restricts to codimension $k \le 6$ or $(n,k)=(7,7)$, excluding $r=8$.

Using Kuznetsov's HPD kernel $\mathcal{E} = \mathcal{J}_{T, Q(X,\widetilde{Y})}(H_X+H_G)$ restricted along the incidence-quadric morphism $\zeta_{B_8} \colon \mathcal{X}_8 \times_{B_8} \mathcal{Y}_8 \to Q(X,\widetilde{Y})$ and its relative left adjoint $\mathcal{E}_{B_8}^L$, we construct an explicit algebraic correspondence $\Gamma_8 \in \operatorname{CH}^3(X_8 \times Y_8)_{\mathbb{Q}}$ inducing an exact rational Hodge anti-isometry $(\Gamma_8)_* \colon H^2_{\mathrm{prim}}(X_8,\mathbb{Q})(-1) \xrightarrow{\sim} H^4_{\mathrm{var}}(Y_8,\mathbb{Q})$ with inverse $-{}^t\Gamma_8$ for every smooth $Y_8$, establishing $h^2_{\mathrm{prim}}(X_8)(-1) \cong h^4_{\mathrm{var}}(Y_8)$ in $\mathcal{M}_{\mathrm{hom}}$ (and similarly $(\Gamma_6)_*$ for every smooth $X_6$). Via Lefschetz pencils inside smooth Calabi–Yau threefolds $X_7$ and $W_7$, we prove Zariski-dense non-Hermitian orthogonal monodromy $\operatorname{Mon}^\circ = \mathrm{SO}(V_8,q_8)$ (real form $\mathrm{SO}(26,97)$) for $r=8$ and $\mathrm{SO}(V_6,q_6)$ (real form $\mathrm{SO}(12,55)$) for $r=6$. Combining monodromy, the relative correspondence, and Weyl's First Fundamental Theorem, we prove the Rational Hodge Conjecture on all mixed powers $Y_8^a \times X_8^b$ for $a+b \le 122$ (first additional invariant at $a+b=123$) and $X_6^a \times Y_6^b$ for $a+b \le 66$ (first additional invariant at $a+b=67$) for very general pairs, and classify all expected-dimensional linear sections $1 \le r \le 20$.

---

## 1. Introduction

Let $W$ be a $7$-dimensional complex vector space, let $X = \operatorname{Gr}(2,W) \subset \mathbb{P}(\bigwedge^2 W) \cong \mathbb{P}^{20}$ be the Plücker-embedded Grassmannian of $2$-planes ($\dim X = 10$, $\deg X = 42$), and let $Y = \operatorname{Pf}(4,W^*) \subset \mathbb{P}(\bigwedge^2 W^*) \cong \mathbb{P}^{20}$ be the projective dual Pfaffian variety of alternating $2$-forms of rank at most $4$ ($\dim Y = 17$, $\operatorname{codim} Y = 3$, $\deg Y = 14$), whose singular locus is $Z = \operatorname{Pf}(2,W^*) = \operatorname{Gr}(2,W^*)$ of dimension $10$. For an $r$-dimensional subspace $L \subset \bigwedge^2 W^*$ with orthogonal complement $L^\perp \subset \bigwedge^2 W$, Kuznetsov's Homological Projective Duality (HPD) theorems [1, 2] relate the linear sections
$$
X_L = X \cap \mathbb{P}(L^\perp), \qquad Y_L = Y \cap \mathbb{P}(L), \qquad Z_L = Z \cap \mathbb{P}(L)
$$
whenever they have the expected dimensions $\dim X_L = 10 - r$, $\dim Y_L = r - 4$, and $\dim Z_L = r - 11$. When $r \le 10$ and $Z_L = \emptyset$, the noncommutative resolution $(Y,\mathcal{R})$ restricts to a split matrix algebra on $Y_L$, yielding an untwisted semiorthogonal decomposition between $D^b(X_L)$ and $D^b(Y_L)$ [1, Theorem 4.1 and §11].

Among all $1 \le r \le 20$, exactly two values produce smooth, untwisted, even-cohomology surface–fourfold HPD pairs:
- **$r = 8$:** $Y_8 = \operatorname{Pf}(4,7) \cap \mathbb{P}^7$ is a smooth Fano fourfold of index $1$ and degree $14$, dual to the smooth canonically embedded surface $X_8 = \operatorname{Gr}(2,7) \cap \mathbb{P}^{12}$ of degree $42$ ($p_g = 13$, $q = 0$, $K^2 = 42$), with
$$
D^b(Y_8) = \langle \mathcal{B}_{13}(-1), \Phi_8^*(D^b(X_8)) \rangle.
$$
- **$r = 6$:** $X_6 = \operatorname{Gr}(2,7) \cap \mathbb{P}^{14}$ is a smooth Fano fourfold of index $1$ and degree $42$, dual to the smooth canonically embedded surface $Y_6 = \operatorname{Pf}(4,7) \cap \mathbb{P}^5$ of degree $14$ ($p_g = 6$, $q = 0$, $K^2 = 14$), with
$$
D^b(X_6) = \langle \Phi_6(D^b(Y_6)), \mathcal{A}_6(1) \rangle.
$$

### 1.1 Novelty and Literature Positioning

It is important to separate clearly what is already known for a single fiber or for $r \le 6$ from what is proved here:
1. **Individual Fano fourfolds (already known):** Every smooth Fano variety is rationally connected, so Bloch–Srinivas decomposition of the diagonal [3] already implies $H^4(Y_8,\mathbb{Q}) = N^1 H^4(Y_8,\mathbb{Q})$ and the individual Rational Hodge Conjecture on $H^4(Y_8,\mathbb{Q})$ (and similarly for $X_6$) by factoring through $H^2$ of resolutions of divisors and applying Lefschetz $(1,1)$. Moreover, as noted in §2.4, the Lefschetz and Künneth Standard Conjectures $B(Y_8)$, $C(Y_8)$ and equality of homological and numerical equivalence on $Y_8$ already follow from its Betti numbers ($b_1 = b_3 = 0$, $b_2 = 1$) and the algebraic ambient projectors of Lemma 2.3, independently of HPD. We credit [3] for the individual-fiber facts and do not claim $B(Y_8)$ or $C(Y_8)$ as consequences requiring HPD.
2. **Comparison with Laterveer [4]:** Laterveer [4, Proposition 3.9] proves a homological-motive isomorphism $t(X_U) \cong t(Y_U)(-m)$ in $\mathcal{M}_{\mathrm{hom}}$ under the explicit hypothesis **$k \le 6$ or $(n,k) = (7,7)$**, and lifts it to a Chow-motive isomorphism in $\mathcal{M}_{\mathrm{rat}}$ in [4, Theorem 3.17] under the additional assumptions of **condition (NL)** and $H^*_{\mathrm{tr}}(X_U,\mathbb{Q}) \neq 0$ (also discussing generic Noether–Lefschetz statements and simultaneous smoothness in that range). His proof passes through $K_0(\mathrm{Var}_{\mathbb{C}}) \to K_0(\mathcal{M}_{\mathrm{num}})$ and restricts odd $n$ to $\dim Y \le 2$ or Calabi–Yau threefolds, **explicitly excluding $(n,k) = (7,8)$** where $Y_8$ is a codimension-$3$ Fano fourfold.
3. **New contributions of this paper:**
   - **(i) Explicit every-fiber HPD anti-isometry and homological motive isomorphism for $r = 8$ (and $r = 6$):** Rather than passing through $K_0(\mathrm{Var}_{\mathbb{C}})$ and numerical motives, we work directly with the derived restriction $\mathcal{E}_{B_8} = \mathbb{L}\zeta_{B_8}^*\mathcal{E}$ of Kuznetsov's incidence-quadric ideal-sheaf kernel $\mathcal{E} = \mathcal{J}_{T, Q(X,\widetilde{Y})}(H_X+H_G)$ [1, Lemma 8.2] and its relative left adjoint $\mathcal{E}_{B_8}^L$ over the connected locus $B_8$ of smooth pairs [2, §6]. This yields an explicit algebraic correspondence $\Gamma_8 \in \operatorname{CH}^3(X_8 \times Y_8)_{\mathbb{Q}}$ inducing a rational Hodge anti-isometry $H^2_{\mathrm{prim}}(X_8,\mathbb{Q})(-1) \xrightarrow{\sim} H^4_{\mathrm{var}}(Y_8,\mathbb{Q})$ with inverse $-{}^t\Gamma_8$ for **every** smooth $Y_8$ (with simultaneous smoothness proved via the projective conormal space), establishing $h^2_{\mathrm{prim}}(X_8)(-1) \cong h^4_{\mathrm{var}}(Y_8)$ in $\mathcal{M}_{\mathrm{hom}}$ and filling the $r=8$ homological gap outside [4]. We note transparently that this is a homological-motive isomorphism rather than a Chow-motive lift in $\mathcal{M}_{\mathrm{rat}}$.
   - **(ii) Big non-Hermitian orthogonal monodromy:** Using Lefschetz pencils inside smooth Calabi–Yau threefold cuts $X_7$ and $W_7$ (each of Picard rank $1$ by [5, 6]), we prove $\operatorname{Mon}^\circ = \mathrm{SO}(V_8, q_8)$ (real form $\mathrm{SO}(26,97)$, full closure $\mathrm{O}(V_8, q_8)$) for $r=8$ and $\operatorname{Mon}^\circ = \mathrm{SO}(V_6, q_6)$ (real form $\mathrm{SO}(12,55)$, full closure $\mathrm{O}(V_6, q_6)$) for $r=6$. Since $p_g \ge 6 \ge 2$ and $\operatorname{MT}^{\mathrm{der}} = \mathrm{SO}(V,q)$, the adjoint Lie algebra $\mathfrak{so}(V,q) \simeq \bigwedge^2 V(2)$ carries a nonzero $(2,-2)$-component $\bigwedge^2 V^{2,0}$ of dimension $\binom{p_g}{2} \ge 1$ (violating Deligne's Shimura axiom SV1), placing both variations strictly outside the abelian–K3 Tannakian category.
   - **(iii) Mixed-power Rational Hodge Conjecture:** Following the chain **Monodromy Lemma $\to$ Relative Correspondence Lemma $\to$ Mixed-Power Theorem**, we prove the Rational Hodge Conjecture on all mixed powers $Y_8^a \times X_8^b$ for $a+b \le 122$ and on all mixed powers $X_6^a \times Y_6^b$ for $a+b \le 66$ at very general pairs, identifying the exact Weyl-FFT determinant threshold ($a+b = 123$, resp. $a+b = 67$) where the first additional Hodge invariant $\bigwedge^d V \simeq \mathbb{Q}(-d)$ appears.

### 1.2 Main Theorems

**Theorem 1.1 (Simultaneous Smoothness, Explicit HPD Anti-Isometry, and Homological Motive Isomorphism for $r = 8$).**
*Let $Y_8 = \operatorname{Pf}(4,7) \cap \mathbb{P}(L) \subset \mathbb{P}^7$ be any smooth $4$-dimensional linear section of $\operatorname{Pf}(4,7)$ ($\dim L = 8$). Then:*
1. *The dual linear section $X_8 = \operatorname{Gr}(2,7) \cap \mathbb{P}(L^\perp)$ is automatically a smooth canonically embedded surface with $K_{X_8}^2 = 42$, $p_g(X_8) = 13$, $q(X_8) = 0$, $e(X_8) = 126$, and $\dim H^2_{\mathrm{prim}}(X_8,\mathbb{Q}) = 123$ of signature $(26,97)$.*
2. *$Y_8$ has $b_1(Y_8) = b_3(Y_8) = 0$, $b_2(Y_8) = 1$, $e(Y_8) = 129$, $b_4(Y_8) = 125$, Hodge numbers $(h^{4,0}, h^{3,1}, h^{2,2}, h^{1,3}, h^{0,4}) = (0, 13, 99, 13, 0)$, and ambient $H^4$ Gram matrix $G_8 = \begin{pmatrix} 14 & 28 \\ 28 & 59 \end{pmatrix}$ ($\det G_8 = 42 = K_{X_8}^2$) in the basis $(H^2, c_2(Q_4))$.*
3. *Let $\pi_{Y_8,\mathrm{var}}$ be the algebraic projector onto $H^4_{\mathrm{var}}(Y_8,\mathbb{Q}) := \langle H^2, c_2(Q_4) \rangle^\perp \subset H^4(Y_8,\mathbb{Q})$, and let $\Gamma_8 := \pi_{Y_8,\mathrm{var}} \circ [\mathbf{v}(\mathcal{E}_{8}^L)]_3 \circ \pi_{X_8,\mathrm{prim}} \in \operatorname{CH}^3(X_8 \times Y_8)_{\mathbb{Q}}$ be the degree-$3$ Mukai component of the relative left-adjoint HPD kernel $\mathcal{E}_{B_8}^L$ restricted to $(X_8, Y_8)$. Then $(\Gamma_8)_*$ is an algebraic isomorphism of rational Hodge structures*
$$
(\Gamma_8)_* \colon H^2_{\mathrm{prim}}(X_8,\mathbb{Q})(-1) \xrightarrow{\;\sim\;} H^4_{\mathrm{var}}(Y_8,\mathbb{Q})
$$
*satisfying the exact anti-isometry and inversion identities*
$$
\int_{Y_8} (\Gamma_8)_*\alpha \cup (\Gamma_8)_*\beta = -\int_{X_8} \alpha \cup \beta, \qquad ({}^t\Gamma_8)_* \circ (\Gamma_8)_* = -\mathrm{id}_{H^2_{\mathrm{prim}}(X_8)}, \qquad (\Gamma_8)_* \circ ({}^t\Gamma_8)_* = -\mathrm{id}_{H^4_{\mathrm{var}}(Y_8)}.
$$
4. *Consequently, the correspondences $\Gamma_8$ and $-{}^t\Gamma_8$ satisfy $({}^t\Gamma_8) \circ \Gamma_8 = -\pi_{X_8,\mathrm{prim}}$ and $\Gamma_8 \circ ({}^t\Gamma_8) = -\pi_{Y_8,\mathrm{var}}$ modulo homological equivalence, inducing an isomorphism of homological motives $h^2_{\mathrm{prim}}(X_8)(-1) \cong h^4_{\mathrm{var}}(Y_8)$ in $\mathcal{M}_{\mathrm{hom}}$.*

**Theorem 1.2 (Non-Hermitian Orthogonal Monodromy and Mixed-Power Rational Hodge Conjecture for $r = 8$).**
*Over the smooth locus $B_8 \subset \operatorname{Gr}(8, \bigwedge^2 W^*)$, the primitive variation $\mathbb{V}_8 = R^2\pi_{X,*}\mathbb{Q}_{\mathrm{prim}} \cong R^4\pi_{Y,*}\mathbb{Q}_{\mathrm{var}}(1)$ has identity-component algebraic monodromy group $\operatorname{Mon}^\circ(\mathbb{V}_8) = \mathrm{SO}(V_8, q_8)$ (real form $\mathrm{SO}(26,97)$) and full Zariski closure $\operatorname{Mon}(\mathbb{V}_8) = \mathrm{O}(V_8, q_8)$ (real form $\mathrm{O}(26,97)$). For a very general pair $(X_8, Y_8) \in B_8$:*
1. *The generic Mumford–Tate group is $\operatorname{MT}(H^2_{\mathrm{prim}}(X_8)) = \operatorname{MT}(H^4_{\mathrm{var}}(Y_8)(1)) = \mathrm{GSO}(V_8, q_8)$, whose derived subgroup $\mathrm{SO}(V_8, q_8)$ is a non-Hermitian simple factor ($p_g = 13 \ge 2$), placing the motive strictly outside the abelian–K3 Tannakian category.*
2. *The Rational Hodge Conjecture holds on every mixed product $Y_8^a \times X_8^b$ for all integers $a, b \ge 0$ with $a + b \le 122$.*
3. *At $a + b = 123$, the determinant representation $\bigwedge^{123} \mathbb{V}_{8,b} \simeq \mathbb{Q}(-123)$ produces the first additional Hodge invariant not generated by pairwise cup-product and $(\Gamma_8)_*$ pairings.*

**Theorem 1.3 (Dual Pair $r = 6$ and Classification Across $1 \le r \le 20$).**
*For the dual pair $r = 6$ ($X_6 = \operatorname{Gr}(2,7) \cap \mathbb{P}^{14}$ and $Y_6 = \operatorname{Pf}(4,7) \cap \mathbb{P}^5$):*
1. *Every smooth $X_6$ has $Y_6 \cap Z = \emptyset$ and smooth dual surface $Y_6$ of dimension $2$, with $b_1(X_6) = b_3(X_6) = 0$, $b_2(X_6) = 1$, $e(X_6) = 73 = e(Y_6) + 3$, $b_4(X_6) = 69$, Hodge row $(0,6,57,6,0)$, and ambient $H^4(X_6)$ Gram matrix $G_6 = \begin{pmatrix} 42 & 14 \\ 14 & 5 \end{pmatrix}$ ($\det G_6 = 14 = K_{Y_6}^2$) in the basis $(H^2, c_2(U_2^*))$. The relative HPD kernel $\mathcal{E}_{B_6} = \mathbb{L}\zeta_{B_6}^*\mathcal{E}$ gives an algebraic anti-isometry $(\Gamma_6)_* \colon H^2_{\mathrm{prim}}(Y_6,\mathbb{Q})(-1) \xrightarrow{\sim} H^4_{\mathrm{var}}(X_6,\mathbb{Q})$ with inverse $-{}^t\Gamma_6$ on every smooth pair.*
2. *Over the smooth locus $B_6 \subset \operatorname{Gr}(6, \bigwedge^2 W^*)$, $\operatorname{Mon}^\circ(\mathbb{V}_6) = \mathrm{SO}(V_6, q_6)$ (real form $\mathrm{SO}(12,55)$) and $\operatorname{Mon}(\mathbb{V}_6) = \mathrm{O}(V_6, q_6)$. For a very general pair $(X_6, Y_6) \in B_6$, the Rational Hodge Conjecture holds on all mixed powers $X_6^a \times Y_6^b$ with $a + b \le 66$, with the first additional Hodge invariant appearing at $a + b = 67$.*
3. *Across $1 \le r \le 20$, smooth expected-dimensional ordinary pairs occur only for $r \le 10$ (where $Z_L = \emptyset$ holds generically); for $r \ge 11$, projective dimension forces $Z_L \ne \emptyset$ so any expected-dimensional Pfaffian section $Y_L$ is singular along $Z_L$ and HPD requires the noncommutative resolution $(Y_L, \mathcal{R})$. Within $1 \le r \le 10$, $r = 6$ and $r = 8$ are the unique two non-trivial even-cohomology surface–fourfold HPD pairs.*

### 1.3 Claim Ledger

| Claim | Status | Basis |
|---|---|---|
| Individual RHC and $H^4 = N^1 H^4$ on smooth Fano fourfolds $Y_8, X_6$ | **Known (credited)** | Bloch–Srinivas [3] via rational connectedness |
| $B(Y_8), C(Y_8)$ and homological = numerical equivalence on $Y_8$ | **Elementary (from Betti numbers + Lemma 2.3)** | Algebraic Lefschetz inverses + Künneth projectors (§2.4) |
| Motivic isomorphisms $t(X_U) \cong t(Y_U)(-m)$ for $k \le 6$ or $(7,7)$ (with (NL) and $H^*_{\mathrm{tr}} \ne 0$ for $\mathcal{M}_{\mathrm{rat}}$) | **Known (credited)** | Laterveer [4, Proposition 3.9 and Theorem 3.17] |
| $h^{1,1}(W_7)=1$, $h^{1,2}(W_7)=50$, $\chi(W_7)=-98$ for all smooth $W_7$ | **Known (credited)** | Rødland [6], Borisov–Căldăraru [5, §2] |
| Untwisted HPD SODs for $r = 6, 8$ ($Z_L = \emptyset$), global kernel $\mathcal{E}$, and relative HPD base change | **Known (credited)** | Kuznetsov [1, Theorem 4.1, Lemma 8.2; 2, §6] |
| Simultaneous smoothness for every smooth $Y_8$ and every smooth $X_6$, exact Chern/Gram/Todd data | **Proved here** | §2 (numerical invariants verified symbolically in supplement) |
| Relative HPD anti-isometry $(\Gamma_8)_*$ (and $(\Gamma_6)_*$), $h^2_{\mathrm{prim}}(X_8)(-1) \cong h^4_{\mathrm{var}}(Y_8)$ in $\mathcal{M}_{\mathrm{hom}}$ | **Proved here** | §3–§4 (Relative Correspondence Lemma via $\mathbb{L}\zeta_{B_8}^*\mathcal{E}$) |
| $\operatorname{Mon}^\circ = \mathrm{SO}(V_8,q_8)$ ($r=8$) and $\mathrm{SO}(V_6,q_6)$ ($r=6$) | **Proved here** | §3 (Monodromy Lemma via Lefschetz pencils) |
| Mixed-power RHC for $Y_8^a \times X_8^b$ ($a+b \le 122$) and $X_6^a \times Y_6^b$ ($a+b \le 66$) | **Proved here** | §5 (Weyl FFT + Lemma 3.1 + Proposition 4.1) |
| Algebraicity of determinant Hodge classes at $a+b = 123$ (resp. $67$) | **Open** | Outside pairwise Weyl-FFT algebra |
| Chow-motive lift $t(X_8)(-1) \cong t(Y_8)$ in $\mathcal{M}_{\mathrm{rat}}$ | **Open** | Requires inverse identities in $\operatorname{CH}^*$, not just $H^*$ |

---

## 2. Geometry, Simultaneous Smoothness, and Exact Chern–Gram–Todd Calculus

### 2.1 Simultaneous Smoothness for Every Smooth $Y_8$

Let $Y = \operatorname{Pf}(4, W^*) \subset \mathbb{P}(\bigwedge^2 W^*)$ and $Z = \operatorname{Sing}(Y) = \operatorname{Gr}(2, W^*)$.

**Proposition 2.1.** *Let $L \subset \bigwedge^2 W^*$ be an $8$-dimensional subspace such that $Y_8 = Y \cap \mathbb{P}(L)$ is smooth of dimension $4$. Then $Y_8 \cap Z = \emptyset$, and $X_8 = \operatorname{Gr}(2,W) \cap \mathbb{P}(L^\perp)$ is smooth of dimension $2$. Conversely, if $X_8$ is smooth of dimension $2$, $Y_8$ has dimension $4$, and $Z_L = Y_8 \cap Z = \emptyset$, then $Y_8$ is smooth.*

*Proof.* At any point $y \in Z$ (a rank-$2$ alternating form), the Zariski tangent space to $Y$ is the entire ambient tangent space $T_{\mathbb{P}^{20}, y}$ of dimension $20$ (the Pfaffian ideal is generated by cubics vanishing to order $2$ along $Z$). Hence if $y \in Y_8 \cap Z$, then $\dim T_{Y_8, y} = \dim T_{\mathbb{P}(L), y} = 7 > 4$, contradicting smoothness of $Y_8$. Thus $Y_8 \subset Y \setminus Z$, so every $y \in Y_8$ has rank $4$ and $3$-dimensional kernel $K_y = \ker(y) \subset W$.

By Borisov–Căldăraru [5, §1–§2], at a smooth point $y \in Y \setminus Z$, the tangent space $T_{Y,y} \subset (\bigwedge^2 W^*)/\langle y \rangle$ is the annihilator of $\bigwedge^2 K_y \subset \bigwedge^2 W$; thus the projective conormal space to $Y$ at $y$ is $\mathbb{P}(\bigwedge^2 K_y) = \operatorname{Gr}(2, K_y) \subset \operatorname{Gr}(2, W) = X$. Define the incidence locus
$$
R_L := \{(x, y) \in X_8 \times Y_8 \mid T_x \subset K_y\},
$$
where $T_x \subset W$ is the $2$-plane corresponding to $x \in \operatorname{Gr}(2,W)$. Exactly as in [5, Proposition 2.1], a point $y \in Y_8 \setminus Z$ fails to be a transverse intersection point of $Y$ and $\mathbb{P}(L)$ (i.e., $\dim T_{Y_8, y} > 4$) if and only if $\operatorname{Ann}(T_{\mathbb{P}(L), y}) \cap \operatorname{Ann}(T_{Y,y}) \cap \operatorname{Ann}(y) = L^\perp \cap \bigwedge^2 K_y$ is nonzero, which holds if and only if $y \in \pi_{Y_8}(R_L)$. Since $Y_8$ is smooth of dimension $4$, $Y_8 \cap Z = \emptyset$ and $R_L = \emptyset$.

Since $\dim X = 10$ and $\mathbb{P}(L^\perp) \subset \mathbb{P}^{20}$ has codimension $8$, projective dimension guarantees that $X_8 = X \cap \mathbb{P}(L^\perp)$ is nonempty and every irreducible component of $X_8$ has dimension at least $10 - 8 = 2$. For any $x \in X_8$, $\dim T_{X_8, x} > 2$ holds if and only if $T_{X,x}$ and $T_{\mathbb{P}(L^\perp), x}$ fail to span $T_{\mathbb{P}^{20}, x}$, equivalently there is a hyperplane $y \in \mathbb{P}(L)$ tangent to $X$ at $x$. By projective duality between $X$ and $Y$, a hyperplane $y \in \mathbb{P}(\bigwedge^2 W^*)$ is tangent to $X$ at $x$ if and only if $T_x \subset \ker(y)$, which forces $\operatorname{rank}(y) \le 4$, hence $y \in Y \cap \mathbb{P}(L) = Y_8$ and $(x,y) \in R_L$. Since $R_L = \emptyset$, $\dim T_{X_8, x} = 2$ at every $x \in X_8$, so $X_8$ is smooth of dimension $2$. Conversely, if $X_8$ is smooth of dimension $2$, then $R_L = \emptyset$, and assuming $Y_8 \cap Z = \emptyset$ and $\dim Y_8 = 4$ gives $\dim T_{Y_8, y} = 4$ for every $y \in Y_8$. $\square$

### 2.2 Tautological Bundles, Chern Classes, and Ambient Gram Matrices

On the smooth locus $Y \setminus Z$, the $3$-dimensional kernels $K_y = \ker(y) \subset W$ form a global rank-$3$ vector bundle $K_3$ fitting into an exact sequence
$$
0 \longrightarrow K_3 \longrightarrow W \otimes \mathcal{O}_{Y \setminus Z} \longrightarrow Q_4 \longrightarrow 0.
$$
The tautological alternating $2$-form $\omega \in H^0(Y \setminus Z, \bigwedge^2 W^* \otimes \mathcal{O}(1))$ descends to a nowhere-degenerate skew form on $Q_4$, inducing an isomorphism $Q_4 \cong Q_4^* \otimes \mathcal{O}(1)$. Writing $H = c_1(\mathcal{O}(1))$ and $a = c_2(Q_4)$, the self-duality $Q_4 \cong Q_4^*(1)$ forces $c_1(Q_4) = 2H$ and $c_3(Q_4) = H(a - H^2)$ (pairing the Chern roots as $x_1 + x_2 = H$, $x_3 + x_4 = H$). Inverting $c(Q_4)$ gives
$$
c_1(K_3) = -2H, \qquad c_2(K_3) = 4H^2 - a, \qquad c_3(K_3) = -7H^3 + 3Ha.
$$
By the conormal description of $Y \setminus Z \subset \mathbb{P}^{20}$, the normal bundle of $Y_8 \subset \mathbb{P}^7$ is $N_{Y_8/\mathbb{P}^7} \cong \bigwedge^2 K_3^* \otimes \mathcal{O}(1)$ of rank $3$, whose total Chern class yields $c(TY_8) = (1+H)^8 / c(N_{Y_8/\mathbb{P}^7})$:
$$
c_1(TY_8) = H, \qquad c_2(TY_8) = 2H^2 + a, \qquad c_3(TY_8) = 9H^3 - 6Ha, \qquad c_4(TY_8) = -45H^4 + 25H^2a + a^2.
$$
Using the smooth resolution $\widetilde{Y} = \mathbb{P}_{\operatorname{Gr}(3,7)}(\bigwedge^2 Q_4^*)$ (which is isomorphic to $Y \setminus Z$ over $Y_8$), exact Schubert calculus on $\operatorname{Gr}(3,7)$ (verified symbolically with zero floating-point arithmetic in the supplement) computes the top intersection numbers on $Y_8$:
$$
\int_{Y_8} H^4 = 14, \qquad \int_{Y_8} H^2 a = 28, \qquad \int_{Y_8} a^2 = 59.
$$
Hence the ambient Gram matrix on $\langle H^2, a \rangle \subset H^4(Y_8, \mathbb{Q})$ and its inverse are
$$
G_8 = \begin{pmatrix} 14 & 28 \\ 28 & 59 \end{pmatrix}, \qquad \det G_8 = 42 = K_{X_8}^2, \qquad G_8^{-1} = \frac{1}{42}\begin{pmatrix} 59 & -28 \\ -28 & 14 \end{pmatrix},
$$
and the topological Euler characteristic is
$$
e(Y_8) = \int_{Y_8} c_4(TY_8) = -45(14) + 25(28) + 59 = 129.
$$

**Lemma 2.2 (Betti and Hodge Numbers of $Y_8$ and $X_8$).**
*For every smooth $Y_8 = \operatorname{Pf}(4,7) \cap \mathbb{P}^7$ and its dual surface $X_8 = \operatorname{Gr}(2,7) \cap \mathbb{P}^{12}$:*
1. *$X_8$ has $\chi(\mathcal{O}_{X_8}(n)) = 21n^2 - 21n + 14$, $K_{X_8} = H_{X_8}$, $K_{X_8}^2 = 42$, $p_g(X_8) = 13$, $q(X_8) = 0$, $c_2(X_8) = e(X_8) = 126$, and $b_2(X_8) = 124$. Thus $H^2_{\mathrm{prim}}(X_8, \mathbb{Q}) = \langle H_{X_8} \rangle^\perp$ has rank $123$, Hodge numbers $(13, 97, 13)$, and intersection signature $(26, 97)$.*
2. *$Y_8$ has $b_1(Y_8) = b_3(Y_8) = 0$, $b_2(Y_8) = 1$, $e(Y_8) = 129 = e(X_8) + 3$, $b_4(Y_8) = 125$, and Hodge numbers $(h^{4,0}, h^{3,1}, h^{2,2}, h^{1,3}, h^{0,4}) = (0, 13, 99, 13, 0)$. The variable subspace $H^4_{\mathrm{var}}(Y_8, \mathbb{Q}) := \langle H^2, a \rangle^\perp$ has rank $123$, Hodge numbers $(0, 13, 97, 13, 0)$, and intersection signature $(97, 26)$.*

*Proof.* Part (1) follows from the Koszul resolution of $X_8 = \operatorname{Gr}(2,7) \cap (1^8)$ and exact Schubert calculus on $\operatorname{Gr}(2,7)$ (with $q(X_8) = 0$ by the Lefschetz Hyperplane Theorem on $\operatorname{Gr}(2,7)$). For Part (2), a general hyperplane section $W_7 = Y_8 \cap H$ is a smooth Pfaffian Calabi–Yau threefold by Bertini's theorem. By the Lefschetz Hyperplane Theorem, $H^k(Y_8, \mathbb{Q}) \xrightarrow{\sim} H^k(W_7, \mathbb{Q})$ for $k \le 2$. By Rødland [6, §1] and Borisov–Căldăraru [5, §2 Remark], every smooth $W_7$ has $b_1(W_7) = 0$ and $b_2(W_7) = 1$, whence $b_1(Y_8) = 0$ and $b_2(Y_8) = 1$. Since $Y_8$ is a smooth Fano fourfold ($-K_{Y_8} = H$ is ample), Kodaira vanishing gives $h^{0,i}(Y_8) = h^{i,0}(Y_8) = 0$ for all $i > 0$, in particular $h^{4,0}(Y_8) = h^{0,4}(Y_8) = 0$.

Kuznetsov's semiorthogonal decomposition $D^b(Y_8) = \langle \mathcal{B}_{13}(-1), \Phi_8^*(D^b(X_8)) \rangle$ (where $\mathcal{B}_{13}(-1) = \langle F_0^*(-1), F_1^*(-1), F_2^*(-1) \rangle$ has length $3$) together with additivity of Hochschild homology and the Hochschild–Kostant–Rosenberg isomorphism $\operatorname{HH}_k(Z) \cong \bigoplus_{q-p=k} H^{p,q}(Z)$ yields
$$
\operatorname{HH}_k(Y_8) \cong \operatorname{HH}_k(X_8) \oplus \operatorname{HH}_k(\mathcal{B}_{13}(-1)).
$$
Since $X_8$ has $b_1 = 0$ and $\mathcal{B}_{13}(-1)$ is generated by $3$ exceptional objects (concentrated in $\operatorname{HH}_0$), $\operatorname{HH}_k(Y_8) = 0$ for all odd $k$, so all odd cohomology of $Y_8$ vanishes ($b_3(Y_8) = 0$). From $\dim \operatorname{HH}_2(Y_8) = h^{1,3}(Y_8) + h^{0,2}(Y_8) = h^{1,3}(Y_8)$ (using $h^{0,2}(Y_8) = 0$) and $\dim \operatorname{HH}_2(X_8) = h^{0,2}(X_8) = 13$, we obtain $h^{3,1}(Y_8) = h^{1,3}(Y_8) = 13$. From $\dim \operatorname{HH}_0(Y_8) = \sum_p h^{p,p}(Y_8) = 2 + 2b_2(Y_8) + h^{2,2}(Y_8)$ and $\dim \operatorname{HH}_0(X_8) + 3 = (2 + h^{1,1}(X_8)) + 3 = 103$, we obtain $h^{2,2}(Y_8) = 99$, $b_4(Y_8) = 125$, and $e(Y_8) = 129 = e(X_8) + 3$ (independently confirming our Schubert calculation). The signature $(97, 26)$ of $H^4_{\mathrm{var}}(Y_8)$ follows from the Hodge–Riemann bilinear relations on $H^4_{\mathrm{prim}}(Y_8)$ ($H^2$ has $(H^2)^2 = 14 > 0$, while $a - 2H^2 \in H^4_{\mathrm{prim}}(Y_8)$ has $(a-2H^2)^2 = 59 - 4(28) + 4(14) = 3 > 0$, so $\langle H^2, a \rangle$ has signature $(2,0)$ and its orthogonal complement $H^4_{\mathrm{var}}(Y_8)$ has signature $(99-2, 26) = (97, 26)$). $\square$

### 2.3 Simultaneous Smoothness and Chern–Gram–Todd Data for $r = 6$

For any $6$-dimensional subspace $L_6 \subset \bigwedge^2 W^*$ such that $X_6 = \operatorname{Gr}(2,7) \cap \mathbb{P}(L_6^\perp)$ is smooth of dimension $4$, we first verify that $Y_6 = \operatorname{Pf}(4,7) \cap \mathbb{P}(L_6)$ is automatically disjoint from $Z$ and smooth of dimension $2$. Indeed, if $y \in Y_6 \cap Z$ were a rank-$2$ alternating form, its kernel $K_y \subset W$ would have dimension $5$, so $\operatorname{Gr}(2, K_y) \subset \operatorname{Gr}(2, W) = X$ would be a $6$-dimensional subvariety of $\mathbb{P}^{20}$. The remaining $5$ hyperplanes in a basis of $L_6$ extending $y$ must intersect $\operatorname{Gr}(2, K_y)$ in dimension at least $6 - 5 = 1 \ge 0$, producing a point $x \in X_6$ with $T_x \subset K_y$; by projective duality, $y \in \mathbb{P}(L_6)$ would then be tangent to $X$ at $x$, contradicting smoothness of $X_6$. Thus $Y_6 \cap Z = \emptyset$. By the same incidence locus $R_{L_6} = \{(x,y) \in X_6 \times Y_6 \mid T_x \subset K_y\}$ as in Proposition 2.1, smoothness of $X_6$ gives $R_{L_6} = \emptyset$, and projective dimension ($\dim Y = 17$, $\operatorname{codim} \mathbb{P}(L_6) = 15$) implies $Y_6 \ne \emptyset$ with every component of dimension at least $2$; hence $\dim T_{Y_6, y} = 2$ at every $y \in Y_6$, so $Y_6$ is smooth of dimension $2$.

On $X_6 = \operatorname{Gr}(2,7) \cap (1^6)$, let $U_2 \subset W \otimes \mathcal{O}$ be the tautological rank-$2$ subbundle, $H = c_1(U_2^*)$, and $b = c_2(U_2^*)$. From $T\operatorname{Gr}(2,7) = U_2^* \otimes Q_5$ and the normal bundle $\mathcal{O}(1)^{\oplus 6}$, we compute
$$
c_1(TX_6) = H, \qquad c_2(TX_6) = H^2 + 3b, \qquad c_3(TX_6) = H^3 - 4Hb, \qquad c_4(TX_6) = H^4 - H^2b + 9b^2.
$$
Exact Schubert calculus on $\operatorname{Gr}(2,7)$ gives $\int_{X_6} H^4 = 42$, $\int_{X_6} H^2 b = 14$, $\int_{X_6} b^2 = 5$, hence
$$
G_6 = \begin{pmatrix} 42 & 14 \\ 14 & 5 \end{pmatrix}, \qquad \det G_6 = 14 = K_{Y_6}^2, \qquad G_6^{-1} = \frac{1}{14}\begin{pmatrix} 5 & -14 \\ -14 & 42 \end{pmatrix}
$$
(equivalently $\begin{pmatrix} 19 & 9 \\ 9 & 5 \end{pmatrix}$ of determinant $14$ in the unimodularly equivalent Schubert basis $(\sigma_2, \sigma_{1,1}) = (H^2 - b, b)$), and $e(X_6) = 42 - 14 + 45 = 73 = e(Y_6) + 3$, with $b_2(X_6) = 1$, $b_4(X_6) = 69$, Hodge row $(0, 6, 57, 6, 0)$, and $H^4_{\mathrm{var}}(X_6) := \langle H^2, b \rangle^\perp$ of rank $67$ and signature $(55, 12)$. The dual surface $Y_6 = \operatorname{Pf}(4,7) \cap \mathbb{P}^5$ has $K_{Y_6} = H_{Y_6}$, $K_{Y_6}^2 = 14$, $p_g = 6$, $q = 0$, $e(Y_6) = 70$, $b_2(Y_6) = 68$, and $H^2_{\mathrm{prim}}(Y_6)$ of rank $67$ and signature $(12, 55)$.

### 2.4 Algebraic Ambient Projectors and Todd Triviality

**Lemma 2.3 (Algebraic Variable Projectors and Todd Annihilation).**
*For $r = 8$ (resp. $r = 6$), define the algebraic correspondences*
$$
\Pi_{Y_8,\mathrm{amb}} := \sum_{i,j=1}^2 (G_8^{-1})_{ij}\, a_i \times a_j \in \operatorname{CH}^4(Y_8 \times Y_8)_{\mathbb{Q}}, \qquad (a_1, a_2) = (H^2, c_2(Q_4)),
$$
*and $\pi_{Y_8,\mathrm{var}} := \pi_{Y_8}^4 - \Pi_{Y_8,\mathrm{amb}}$, where $\pi_{Y_8}^4 := \Delta_{Y_8} - \sum_{k \ne 2} \frac{1}{14} H^{4-k} \times H^k$ is the algebraic middle Künneth projector (and analogously $\pi_{X_6,\mathrm{var}}$ on $X_6$ using $G_6^{-1}$ and $(H^2, c_2(U_2^*))$). Then:*
1. *On every smooth fiber, $\pi_{Y_8,\mathrm{var}}$ projects $H^*(Y_8,\mathbb{Q})$ orthogonally onto $H^4_{\mathrm{var}}(Y_8,\mathbb{Q})$.*
2. *For every $\beta \in H^4_{\mathrm{var}}(Y_8,\mathbb{Q})$, we have $H \cup \beta = 0$ in $H^6(Y_8,\mathbb{Q})$ and $c_2(TY_8) \cup \beta = 0$ in $H^8(Y_8,\mathbb{Q})$; consequently $\beta \cdot \sqrt{\operatorname{td}(TY_8)} = \beta$ in $H^*(Y_8,\mathbb{Q})$. Likewise, $\alpha \cdot \sqrt{\operatorname{td}(TX_8)} = \alpha$ for all $\alpha \in H^2_{\mathrm{prim}}(X_8,\mathbb{Q})$, and the same holds for $(Y_6, X_6)$.*

*Proof.* Since $b_1(Y_8) = b_3(Y_8) = 0$ and $b_2(Y_8) = 1$ with $H^4 = 14$, the Künneth components $\pi_{Y_8}^{2k} = \frac{1}{14} H^{4-k} \times H^k$ ($k = 0, 1, 3, 4$) are algebraic, so $\pi_{Y_8}^4$ and $\pi_{Y_8,\mathrm{var}}$ are algebraic cycles defined globally over the smooth family $B_8$. (In particular, the inverses of $L^4 \colon H^0 \to H^8$ and $L^2 \colon H^2 \to H^6$ are given algebraically by $\frac{1}{14}(1 \times 1)$ and $\frac{1}{14}(H \times H)$, so $B(Y_8)$, $C(Y_8)$, and homological = numerical equivalence on $Y_8$ already hold from Lemma 2.2 and these algebraic projectors.) For $\beta \in H^4_{\mathrm{var}}(Y_8,\mathbb{Q}) = \langle H^2, a \rangle^\perp$, since $H^6(Y_8,\mathbb{Q}) = \mathbb{Q} \cdot H^3$ is $1$-dimensional, $H \cup \beta = 0$ is equivalent to $\int_{Y_8} (H \cup \beta) \cup H = \int_{Y_8} \beta \cup H^2 = 0$, which holds by orthogonality. Similarly, $c_2(TY_8) \cup \beta = (2H^2 + a) \cup \beta = 0$ by orthogonality. Expanding $\sqrt{\operatorname{td}(TY_8)} = 1 + \frac{1}{4} c_1(TY_8) + \frac{1}{96}(c_1(TY_8)^2 + 4 c_2(TY_8)) + \cdots$, both degree-$2$ and degree-$4$ terms annihilate $\beta$, leaving $\beta \cdot \sqrt{\operatorname{td}(TY_8)} = \beta$. On $X_8$, $c_1(TX_8) = -H_{X_8}$ annihilates $H^2_{\mathrm{prim}}(X_8,\mathbb{Q})$, giving $\alpha \cdot \sqrt{\operatorname{td}(TX_8)} = \alpha$. The $r = 6$ case is identical using $c_2(TX_6) = H^2 + 3b$. $\square$

---

## 3. Monodromy Lemma: Non-Hermitian $\mathrm{SO}(V_8, q_8)$ and $\mathrm{SO}(V_6, q_6)$

We establish the monodromy lemma first so that generic Picard rank $1$ and irreducibility of the primitive variation are available unconditionally before proving the relative correspondence lemma.

**Lemma 3.1 (Big Non-Hermitian Orthogonal Monodromy).**
*Let $B_8 \subset \operatorname{Gr}(8, \bigwedge^2 W^*)$ (resp. $B_6 \subset \operatorname{Gr}(6, \bigwedge^2 W^*)$) denote the connected Zariski-open locus parametrizing smooth pairs $(X_8, Y_8)$ (resp. $(X_6, Y_6)$), and let $(V_8, q_8) := (H^2_{\mathrm{prim}}(X_{8,b}, \mathbb{Q}), \cup)$ (resp. $(V_6, q_6) := (H^2_{\mathrm{prim}}(Y_{6,b}, \mathbb{Q}), \cup)$) at a basepoint $b$.*
1. *The algebraic monodromy group of the primitive surface variation $\mathbb{V}_8 := R^2\pi_{X_8,*}\mathbb{Q}_{\mathrm{prim}}$ over $B_8$ has Zariski closure $\operatorname{Mon}(\mathbb{V}_8) = \mathrm{O}(V_8, q_8)$ and identity component $\operatorname{Mon}^\circ(\mathbb{V}_8) = \mathrm{SO}(V_8, q_8)$ (real form $\mathrm{SO}(26,97)$).*
2. *The algebraic monodromy group of $\mathbb{V}_6 := R^2\pi_{Y_6,*}\mathbb{Q}_{\mathrm{prim}}$ over $B_6$ has Zariski closure $\operatorname{Mon}(\mathbb{V}_6) = \mathrm{O}(V_6, q_6)$ and identity component $\operatorname{Mon}^\circ(\mathbb{V}_6) = \mathrm{SO}(V_6, q_6)$ (real form $\mathrm{SO}(12,55)$).*
3. *For a very general $b \in B_8$ (resp. $b \in B_6$), the Mumford–Tate group of $\mathbb{V}_{8,b}$ (resp. $\mathbb{V}_{6,b}$) is $\mathrm{GSO}(V_8, q_8)$ (resp. $\mathrm{GSO}(V_6, q_6)$), there are no nonzero Hodge classes in $H^2_{\mathrm{prim}}(X_{8,b},\mathbb{Q})(1)$ (so $\operatorname{NS}(X_{8,b})_{\mathbb{Q}} = \mathbb{Q} \cdot H_{X_{8,b}}$ has rank $1$, and similarly $\rho(Y_{6,b}) = 1$), and the motive lies strictly outside the abelian–K3 Tannakian category.*

*Proof.* For $r = 8$, pick a smooth pair $(X_8, Y_8)$ ($b \in B_8$). A general $7$-dimensional subspace $L_7 \subset L$ cuts out a smooth Calabi–Yau threefold $X_7 = \operatorname{Gr}(2,7) \cap \mathbb{P}(L_7^\perp)$ containing $X_8$ as a smooth hyperplane section (by Bertini's theorem with prescribed smooth base locus $X_8$, since $\mathcal{I}_{X_8/\operatorname{Gr}(2,7)}(1)$ is globally generated by $L$). By the Lefschetz Hyperplane Theorem on $\operatorname{Gr}(2,7)$, $H^2(X_7, \mathbb{Q}) = \mathbb{Q} \cdot H_{X_7}$ has dimension $1$.

Consider a general Lefschetz pencil $\{X_{8,t}\}_{t \in \mathbb{P}^1} \subset |\mathcal{O}_{X_7}(1)|$ of hyperplane sections of $X_7$ passing through $X_8$, with smooth-surface locus $U \subset \mathbb{P}^1$. Let $U' := U \cap B_8 \subset U$ be the nonempty Zariski-open subset over which the dual fourfold $Y_{8,t}$ is also smooth (disjoint from $Z$ and of expected dimension $4$). Since $U'$ is obtained from $U$ by deleting finitely many points, $\pi_1(U') \twoheadrightarrow \pi_1(U)$ is surjective, so the monodromy image of $\pi_1(U')$ coincides with that of $\pi_1(U)$ and embeds into $\operatorname{Mon}(\mathbb{V}_8)$. Because $H^2(X_7, \mathbb{Q}) = \mathbb{Q} \cdot H$, the vanishing cohomology $V_{\mathrm{van}} \subset H^2(X_8, \mathbb{Q})$ coincides with the entire primitive cohomology $V_8 = H^2_{\mathrm{prim}}(X_8, \mathbb{Q})$ of odd rank $n = 123$. By the Picard–Lefschetz theorem [7, §4.4] and Voisin [8, Theorem 3.27], the monodromy group $\Gamma := \operatorname{Im}(\pi_1(U) \to \mathrm{O}(V_8, q_8))$ is generated by reflections $s_\delta(v) = v + q_8(v, \delta)\delta$ ($q_8(\delta,\delta) = -2$) for $\delta$ in a single $\Gamma$-orbit $\Delta \subset V_8$ spanning $V_8$, and acts absolutely irreducibly on $V_{\mathbb{C}} := V_8 \otimes_{\mathbb{Q}} \mathbb{C}$.

We prove directly (without classification tables) that for any odd $n \ge 5$, if the Zariski closure $G := \overline{\Gamma} \subset \mathrm{O}(V_{\mathbb{C}}, q)$ of such an irreducible reflection group preserves an indefinite form $q$, then $G = \mathrm{O}(V_{\mathbb{C}}, q)$ and $G^\circ = \mathrm{SO}(V_{\mathbb{C}}, q)$.

*Step 1 ($G$ is infinite).* If $G$ were finite, averaging any positive-definite real symmetric bilinear form on $V_8 \otimes_{\mathbb{Q}} \mathbb{R}$ over $G$ would produce a $G$-invariant positive-definite symmetric form $h$. By absolute irreducibility and Schur's lemma, the space of $G$-invariant symmetric forms on $V_8 \otimes_{\mathbb{Q}} \mathbb{R}$ is $1$-dimensional, spanned by $q_8$, forcing $h = \lambda q_8$ for some $\lambda \in \mathbb{R}^\times$, contradicting the indefiniteness of $q_8$ (signature $(26,97)$). Hence $\mathfrak{g} := \operatorname{Lie}(G^\circ) \subset \mathfrak{so}(V_{\mathbb{C}}, q)$ is nonzero.

*Step 2 ($\mathfrak{g}$ contains a rank-$2$ element).* For any $a, b \in V_{\mathbb{C}}$, write $a \wedge b \in \mathfrak{so}(V_{\mathbb{C}}, q)$ for the rank-$\le 2$ skew-symmetric operator $(a \wedge b)(v) := q(v, a) b - q(v, b) a$. For every $\delta \in \Delta$ and $X \in \mathfrak{g}$, normality of $G^\circ \triangleleft G$ gives $s_\delta X s_\delta - X \in \mathfrak{g}$. Using $q(\delta,\delta) = -2$, $q(X(\delta), \delta) = 0$, and $q(X(v), \delta) = -q(v, X(\delta))$, direct evaluation gives
$$
(s_\delta X s_\delta - X)(v) = q(v, \delta) X(\delta) - q(v, X(\delta))\delta = (\delta \wedge X(\delta))(v).
$$
Since $\mathfrak{g} \neq 0$ and $\Delta$ spans $V_{\mathbb{C}}$, there exist $\delta \in \Delta$ and $X \in \mathfrak{g}$ with $u := X(\delta) \neq 0$. Because $q(u, \delta) = 0$ and $q(\delta, \delta) = -2 \neq 0$, the vectors $\delta, u$ are linearly independent, so $A := \delta \wedge u \in \mathfrak{g}$ has rank exactly $2$.

*Step 3 ($G^\circ$ is semisimple and irreducible on $V_{\mathbb{C}}$, and $\mathfrak{g}$ contains a semisimple rank-$2$ element $H$).* Since $G^\circ \triangleleft G$ has finite index and $V_{\mathbb{C}}$ is $G$-irreducible, Clifford's theorem implies that $V_{\mathbb{C}}$ is completely reducible under $G^\circ$ (hence $G^\circ$ is reductive) and splits into $G^\circ$-isotypic components $V_{\mathbb{C}} = \bigoplus_{i=1}^k U_i$ of equal dimension $m = n/k$ permuted transitively by $G$. If $k > 1$, some reflection $s_\delta$ acts nontrivially on $\{U_1, \dots, U_k\}$; since $\operatorname{rk}(s_\delta - I) = 1$, $s_\delta$ must swap a single pair $U_i \leftrightarrow U_j$ and fix the rest, forcing $m = 1$ and $k = n$. Then $G^\circ$ is a nontrivial connected torus acting on the $n$ lines $U_i$ by pairwise distinct characters $\chi_i$ (all nontrivial by $G$-transitivity). Because $G^\circ$ is connected, $\chi_i^2 \neq 1$, so $q(U_i, U_j) \neq 0 \iff \chi_j = \chi_i^{-1}$, giving a fixed-point-free involution $\chi_i \mapsto \chi_i^{-1}$ on the odd set of $n$ characters, a contradiction. Hence $k = 1$, so $V_{\mathbb{C}} \cong W^{\oplus r}$ for an irreducible $G^\circ$-module $W$ with $r \mid n$. For $A = \delta \wedge u \in \mathfrak{g}$, we have $2 = \operatorname{rk}(A) = r \cdot \operatorname{rk}(A|_W)$, so $r \mid 2$; since $n$ is odd, $r = 1$. Thus $V_{\mathbb{C}}$ is irreducible under $G^\circ$, and since $\mathfrak{so}(V_{\mathbb{C}}, q)$ contains no nonzero scalars, $\mathfrak{g}$ has trivial center and is therefore semisimple. Now construct $H \in \mathfrak{g}$: if $q(u,u) \neq 0$, then $A^2 = 2q(u,u)\operatorname{id}_{\langle \delta, u \rangle} \oplus 0$, so $H := (2q(u,u))^{-1/2} A \in \mathfrak{g}$ is semisimple with eigenvalues $(+1, -1, 0, \dots, 0)$. If $q(u,u) = 0$, picking $v \in V_{\mathbb{C}}$ with $q(v,u) = 1$ and $q(v,\delta) = 0$ gives $A(v) = -\delta$, $A(-\delta) = 2u$, $A(2u) = 0$, and $A|_{\langle v, \delta, u \rangle^\perp} = 0$, so $A$ is nilpotent with one Jordan block of size $3$ and $n-3$ blocks of size $1$. By the Jacobson–Morozov theorem in the semisimple Lie algebra $\mathfrak{g}$, $A$ embeds in an $\mathfrak{sl}_2$-triple $(A, H', B) \subset \mathfrak{g}$ whose representation on $V_{\mathbb{C}}$ splits as one $3$-dimensional irreducible summand plus $n-3$ trivial summands; hence $H := \frac{1}{2} H' \in \mathfrak{g}$ is again semisimple with eigenvalues $(+1, -1, 0, \dots, 0)$.

*Step 4 ($\mathfrak{g}$ is simple and equals $\mathfrak{so}(V_{\mathbb{C}}, q)$).* If $\mathfrak{g} = \mathfrak{g}_1 \oplus \mathfrak{g}_2$ with both ideals nonzero, then the irreducible $\mathfrak{g}$-module splits as $V_{\mathbb{C}} \cong V_1 \otimes V_2$ with $\dim V_1, \dim V_2 \ge 3$ (both divisors of the odd integer $n$). Writing $H = H_1 \otimes I_2 + I_1 \otimes H_2$ with diagonalizable traceless $H_i \in \mathfrak{g}_i$ having eigenvalues $\{\alpha_i\}$ and $\{\beta_j\}$, the eigenvalues of $H$ are all sums $\alpha_i + \beta_j$, of which only two are nonzero. Since $\dim V_1, \dim V_2 \ge 3$, some row $\alpha_{i_0} + \beta_j$ vanishes identically, forcing $H_2 = -\alpha_{i_0} I_2 = 0$ (traceless), hence $\operatorname{rk}(H) = \dim(V_2)\operatorname{rk}(H_1) \ge 3$, contradiction. Thus $\mathfrak{g}$ is simple. Let $e_+, e_- \in V_{\mathbb{C}}$ be the $\pm 1$-eigenvectors of $H$ normalized by $q(e_+, e_-) = 1$ (with $q(e_\pm, e_\pm) = 0$), and $V_0 := \ker(H) = \langle e_+, e_- \rangle^\perp$ of odd dimension $n - 2$. Under $\operatorname{ad}(H)$, $\mathfrak{so}(V_{\mathbb{C}}, q) = (e_- \wedge V_0) \oplus (\mathbb{C} H \oplus \mathfrak{so}(V_0)) \oplus (e_+ \wedge V_0)$, so $\mathfrak{g} = \mathfrak{g}_{-1} \oplus \mathfrak{g}_0 \oplus \mathfrak{g}_{+1}$ with $\mathfrak{g}_{\pm 1} = e_\pm \wedge U_\pm$ for subspaces $U_\pm \subset V_0$. Since $\mathfrak{g}$ is simple and $H \neq 0$, the nonzero ideal $\mathfrak{g}_{-1} \oplus [\mathfrak{g}_{+1}, \mathfrak{g}_{-1}] \oplus \mathfrak{g}_{+1}$ equals $\mathfrak{g}$, and nondegeneracy of the Killing form gives $\dim U_+ = \dim U_-$. The subspace $\mathbb{C} e_+ \oplus \mathbb{C} e_- \oplus (U_+ + U_-)$ is invariant under $\mathfrak{g}_{\pm 1}$ and hence under $\mathfrak{g}$, so irreducibility gives $U_+ + U_- = V_0$. For any $v_+, w_+ \in U_+$ and $v_- \in U_-$, direct evaluation yields $[e_+ \wedge v_+, e_- \wedge v_-] = (v_+ \wedge v_-) - q(v_+, v_-) H \in \mathfrak{g}_0$, and bracketing with $e_+ \wedge w_+ \in \mathfrak{g}_{+1}$ gives
$$
e_+ \wedge \bigl(q(w_+, v_+) v_- - q(w_+, v_-) v_+\bigr) - q(v_+, v_-)(e_+ \wedge w_+) \in \mathfrak{g}_{+1},
$$
forcing $q(w_+, v_+) v_- \in U_+$ for all $v_+, w_+ \in U_+$ and $v_- \in U_-$. If $q|_{U_+ \times U_+} = 0$, then $U_+$ is totally isotropic in the odd-dimensional nondegenerate space $V_0$, so $\dim U_+ \le (n-3)/2$ and $\dim(U_+ + U_-) \le n-3 < \dim V_0$, contradiction. Hence $q(w_+, v_+) \neq 0$ for some $v_+, w_+ \in U_+$, forcing $U_- \subset U_+$, whence $U_+ = U_- = V_0$. Thus $\mathfrak{g}_{\pm 1} = e_\pm \wedge V_0$ and $\mathfrak{g}_0 = [\mathfrak{g}_{+1}, \mathfrak{g}_{-1}] = \mathbb{C} H \oplus \mathfrak{so}(V_0)$, giving $\mathfrak{g} = \mathfrak{so}(V_{\mathbb{C}}, q)$, $G^\circ = \mathrm{SO}(V_{\mathbb{C}}, q)$, and (since $s_\delta \in G$ has $\det = -1$) $G = \mathrm{O}(V_{\mathbb{C}}, q)$. Because $\operatorname{Mon}(\mathbb{V}_8) \subset \mathrm{O}(V_8, q_8)$ contains $G$, we conclude $\operatorname{Mon}(\mathbb{V}_8) = \mathrm{O}(V_8, q_8)$ and $\operatorname{Mon}^\circ(\mathbb{V}_8) = \mathrm{SO}(V_8, q_8)$.

For $r = 6$, the exact same argument applies to a Lefschetz pencil $\{Y_{6,t}\}_{t \in \mathbb{P}^1}$ of hyperplane sections of a smooth Pfaffian Calabi–Yau threefold $W_7 = \operatorname{Pf}(4,7) \cap \mathbb{P}(L_7)$ containing $Y_6$ (with $b_2(W_7) = 1$ by [5, 6]; restricting to $U' = U \cap B_6$ preserves the monodromy image), giving $V_{\mathrm{van}} = H^2_{\mathrm{prim}}(Y_6, \mathbb{Q})$ of odd rank $n = 67$ and indefinite signature $(12, 55)$; Steps 1–4 above immediately yield $\operatorname{Mon}(\mathbb{V}_6) = \mathrm{O}(V_6, q_6)$ and $\operatorname{Mon}^\circ(\mathbb{V}_6) = \mathrm{SO}(V_6, q_6)$.

For Part (3), by André [9, §5] and Deligne's theorem of the fixed part, for a very general $b \in B_8$ (resp. $B_6$), the derived Mumford–Tate group $\operatorname{MT}^{\mathrm{der}}(\mathbb{V}_{8,b})$ contains $\operatorname{Mon}^\circ = \mathrm{SO}(V_8, q_8)$ (resp. $\mathrm{SO}(V_6, q_6)$) as a normal subgroup. Since $\operatorname{MT}(\mathbb{V}_{8,b}) \subset \mathrm{GO}(V_8, q_8)$ is connected, its derived subgroup satisfies $\mathrm{SO}(V_8, q_8) \subseteq \operatorname{MT}^{\mathrm{der}}(\mathbb{V}_{8,b}) \subseteq \mathrm{SO}(V_8, q_8)$, forcing $\operatorname{MT}^{\mathrm{der}}(\mathbb{V}_{8,b}) = \mathrm{SO}(V_8, q_8)$. The weight-$2$ Hodge cocharacter supplies the scalar torus $\mathbb{G}_m$, so $\operatorname{MT}(\mathbb{V}_{8,b}) = \mathbb{G}_m \cdot \mathrm{SO}(V_8, q_8) = \mathrm{GSO}(V_8, q_8)$ (and analogously $\mathrm{GSO}(V_6, q_6)$). In particular, the derived group $\mathrm{SO}(V_8, q_8)$ acts irreducibly on $V_8(1)$, so $V_8(1)^{\operatorname{MT}} = 0$ and hence $\rho(X_{8,b}) = 1$ (resp. $\rho(Y_{6,b}) = 1$). Finally, because the adjoint Hodge structure $\mathfrak{so}(V, q) \simeq \bigwedge^2 V(2)$ has a nonzero $(2,-2)$-component $\bigwedge^2 V^{2,0}$ of dimension $\binom{p_g}{2} \ge 1$, it violates Deligne's Shimura axiom SV1 (which restricts adjoint Hodge types to $\{(-1,1), (0,0), (1,-1)\}$). In contrast, every simple factor of the Mumford–Tate group of an abelian variety—and hence, via the Kuga–Satake construction, every motive in the abelian–K3 Tannakian category—has adjoint Hodge types contained in $\{(-1,1), (0,0), (1,-1)\}$; thus our motive lies strictly outside the abelian–K3 Tannakian category. $\square$

---

## 4. Relative Correspondence Lemma and Proof of Theorem 1.1

Let $\pi_X \colon \mathcal{X}_8 \to B_8$ and $\pi_Y \colon \mathcal{Y}_8 \to B_8$ be the universal smooth families over the connected open locus $B_8 \subset \operatorname{Gr}(8, \bigwedge^2 W^*)$ (every smooth $Y_8$ lies in $B_8$ by Proposition 2.1).

**Proposition 4.1 (Relative HPD Correspondence Lemma for $r = 8$).**
*There exists a relative perfect complex $\mathcal{E}_{B_8}^L \in D^{\mathrm{perf}}(\mathcal{X}_8 \times_{B_8} \mathcal{Y}_8)$ whose fiberwise restriction $\mathcal{E}_{8,b}^L$ is the kernel of the fully faithful left-adjoint HPD embedding $\Phi_{\mathcal{E}_{8,b}}^* \colon D^b(X_{8,b}) \hookrightarrow D^b(Y_{8,b})$ in $D^b(Y_{8,b}) = \langle \mathcal{B}_{13}(-1), \Phi_{\mathcal{E}_{8,b}}^*(D^b(X_{8,b})) \rangle$ for every $b \in B_8$. Let*
$$
\Gamma_8 := \pi_{\mathcal{Y}_8,\mathrm{var}} \circ [\mathbf{v}(\mathcal{E}_{B_8}^L)]_3 \circ \pi_{\mathcal{X}_8,\mathrm{prim}} \in \operatorname{CH}^3(\mathcal{X}_8 \times_{B_8} \mathcal{Y}_8)_{\mathbb{Q}}.
$$
*Then on every fiber $b \in B_8$, $(\Gamma_{8,b})_* \colon H^2_{\mathrm{prim}}(X_{8,b},\mathbb{Q})(-1) \to H^4_{\mathrm{var}}(Y_{8,b},\mathbb{Q})$ is an isomorphism of rational Hodge structures satisfying*
$$
\int_{Y_{8,b}} (\Gamma_{8,b})_*\alpha \cup (\Gamma_{8,b})_*\beta = -\int_{X_{8,b}} \alpha \cup \beta, \qquad ({}^t\Gamma_{8,b})_* \circ (\Gamma_{8,b})_* = -\mathrm{id}, \qquad (\Gamma_{8,b})_* \circ ({}^t\Gamma_{8,b})_* = -\mathrm{id}.
$$

*Proof.* Let $\widetilde{Y} = \mathbb{P}_{\operatorname{Gr}(3,7)}(\bigwedge^2 K_3^\perp) \xrightarrow{g_Y} Y$ be the tautological resolution, and let $Q(X, \widetilde{Y}) \subset X \times \widetilde{Y}$ be the incidence quadric divisor of bidegree $(1,1)$. By Kuznetsov [1, Theorem 3.2, Theorem 4.1, and Lemma 8.2], there is a coherent sheaf $\mathcal{E} \cong \mathcal{J}_{T, Q(X,\widetilde{Y})}(H_X + H_G) \in \operatorname{Coh}(Q(X, \widetilde{Y}))$ (the twisted ideal sheaf of the locus $T \subset Q(X, \widetilde{Y})$ of pairs $(U_2, \omega)$ with $U_2 \cap K_\omega \neq 0$) giving the HPD equivalence between $X$ and the noncommutative resolution $(Y, \mathcal{R})$, where $\mathcal{R} = g_{Y*}\mathcal{E}nd(\mathcal{O}_{\widetilde{Y}} \oplus K_3)$. Over the smooth locus $Y \setminus Z$, $g_Y \colon \widetilde{Y} \setminus \widetilde{Z} \xrightarrow{\sim} Y \setminus Z$ is an isomorphism and $\mathcal{R}|_{Y \setminus Z} \cong \mathcal{E}nd(\mathcal{O} \oplus K_3)$ is a split matrix algebra [1, §3 Remark], so Morita equivalence identifies $\widetilde{\mathcal{D}}|_{Y \setminus Z}$ directly with $D^b(Y \setminus Z)$ without Brauer twist.

For every $b \in B_8$, we have $Y_{8,b} \subset Y \setminus Z$, and every pair $(x,y) \in X_{8,b} \times Y_{8,b} \subset \mathbb{P}(L_b^\perp) \times \mathbb{P}(L_b)$ satisfies $\langle x, y \rangle = 0$. Consequently, the natural projection $\mathcal{X}_8 \times_{B_8} \mathcal{Y}_8 \to X \times (\widetilde{Y} \setminus \widetilde{Z})$ factors through the incidence quadric via a morphism
$$
\zeta_{B_8} \colon \mathcal{X}_8 \times_{B_8} \mathcal{Y}_8 \longrightarrow Q(X, \widetilde{Y}).
$$
Following Kuznetsov's linear-section base-change construction [2, §6, Theorem 6.3 and its relative form Theorem 6.26], the relative HPD kernel is the **restriction to the incidence quadric**
$$
\mathcal{E}_{B_8} := \zeta_{B_8}^* \mathcal{E} \in D^{\mathrm{perf}}(\mathcal{X}_8 \times_{B_8} \mathcal{Y}_8).
$$
By Kuznetsov's Grassmann-bundle lemma [2, §6, Lemma 6.5], the universal map $\zeta_r \colon \mathcal{X}_r \times_{\mathbb{P}_r} \mathcal{Y}_r \to Q(X, \widetilde{Y})$ is smooth, so its restriction $\zeta_{B_8}$ to the open locus $B_8$ is smooth (hence flat), ensuring that $\zeta_{B_8}^* \mathcal{E} = \mathbb{L}\zeta_{B_8}^* \mathcal{E}$ is bounded and therefore perfect on the smooth variety $\mathcal{X}_8 \times_{B_8} \mathcal{Y}_8$ (note that one pulls back $\mathcal{E}$ along $\zeta_{B_8}$ to $Q(X,\widetilde{Y})$, not the ambient pushforward $i_*\mathcal{E}$ on $X \times \widetilde{Y}$). By [2, §6] and [1, §11, Case 8], for every $b \in B_8$ the fiberwise Fourier–Mukai transform
$$
\Phi_{8,b} := \Phi_{\mathcal{E}_{8,b}} \colon D^b(Y_{8,b}) \longrightarrow D^b(X_{8,b}), \qquad \Phi_{8,b}(F) := \mathbf{R}p_{X*}(p_Y^* F \otimes^{\mathbb{L}} \mathcal{E}_{8,b}),
$$
with source $Y_{8,b}$ ($\dim Y_{8,b} = 4$) and target $X_{8,b}$ ($\dim X_{8,b} = 2$), is a quotient functor with $\ker(\Phi_{8,b}) = \mathcal{B}_{13}(-1)$, whose **left adjoint** $\Phi_{8,b}^* \colon D^b(X_{8,b}) \hookrightarrow D^b(Y_{8,b})$ is fully faithful and gives the semiorthogonal decomposition
$$
D^b(Y_{8,b}) = \langle \mathcal{B}_{13}(-1),\, \Phi_{8,b}^*(D^b(X_{8,b})) \rangle
$$
(indeed, for $A \in D^b(X_{8,b})$ and $B \in \mathcal{B}_{13}(-1) = \ker(\Phi_{8,b})$, left adjunction gives $\operatorname{Hom}_{Y_{8,b}}(\Phi_{8,b}^*(A), B) \cong \operatorname{Hom}_{X_{8,b}}(A, \Phi_{8,b}(B)) = 0$). Because $X_{8,b}$ is the **target** of $\Phi_{8,b}$, the relative dualizing complex of $p_Y \colon X_{8,b} \times Y_{8,b} \to Y_{8,b}$ is $p_Y^! \mathcal{O}_{Y_{8,b}} \cong p_X^* \omega_{X_{8,b}}[2]$. Setting
$$
\mathcal{E}_{B_8}^L := \mathbf{R}\mathcal{H}om_{\mathcal{X}_8 \times_{B_8} \mathcal{Y}_8}(\mathcal{E}_{B_8}, p_{\mathcal{Y}_8}^! \mathcal{O}_{\mathcal{Y}_8}) \cong \mathcal{E}_{B_8}^\vee \otimes p_{\mathcal{X}_8}^* \omega_{\mathcal{X}_8/B_8}[2] \in D^{\mathrm{perf}}(\mathcal{X}_8 \times_{B_8} \mathcal{Y}_8),
$$
and defining $\Phi_{\mathcal{E}_{8,b}^L}(A) := \mathbf{R}p_{Y*}(p_X^* A \otimes^{\mathbb{L}} \mathcal{E}_{8,b}^L)$, Grothendieck–Verdier duality for $p_Y$ ($\mathbf{R}p_{Y*} \dashv p_Y^!$) gives the exact left-adjunction chain for all $A \in D^b(X_{8,b})$ and $F \in D^b(Y_{8,b})$ (matching [2, §2] for target $X_{8,b}$, whereas the right adjoint twists instead by the source dualizing complex $p_Y^*\omega_{Y_{8,b}}[4]$):
$$
\begin{aligned}
\operatorname{Hom}_{X_{8,b}}\bigl(A,\, \Phi_{8,b}(F)\bigr)
&\cong \operatorname{Hom}_{X_{8,b} \times Y_{8,b}}\bigl(p_X^* A,\, p_Y^* F \otimes^{\mathbb{L}} \mathcal{E}_{8,b}\bigr) \\
&\cong \operatorname{Hom}_{X_{8,b} \times Y_{8,b}}\bigl(p_X^* A \otimes^{\mathbb{L}} \mathcal{E}_{8,b}^\vee \otimes p_X^* \omega_{X_{8,b}}[2],\, p_Y^* F \otimes p_X^* \omega_{X_{8,b}}[2]\bigr) \\
&= \operatorname{Hom}_{X_{8,b} \times Y_{8,b}}\bigl(p_X^* A \otimes^{\mathbb{L}} \mathcal{E}_{8,b}^L,\, p_Y^! F\bigr)
\cong \operatorname{Hom}_{Y_{8,b}}\bigl(\Phi_{\mathcal{E}_{8,b}^L}(A),\, F\bigr).
\end{aligned}
$$
Thus $\Phi_{8,b}^* \cong \Phi_{\mathcal{E}_{8,b}^L}$ is the exact left adjoint of $\Phi_{8,b}$, and full faithfulness of $\Phi_{8,b}^*$ gives the unit isomorphism $\mathrm{id}_{D^b(X_{8,b})} \xrightarrow{\sim} \Phi_{8,b} \circ \Phi_{8,b}^*$.

For any smooth projective variety $T$, define the twisted Mukai (Euler) pairing on $H^{\mathrm{even}}(T, \mathbb{Q})$ by
$$
\langle u, v \rangle_T := \int_T u^\vee \cup v \cup \exp\!\left(\frac{c_1(TT)}{2}\right),
$$
where $u^\vee = (-1)^k u$ for $u \in H^{2k}(T, \mathbb{Q})$. Write $\mathbf{v}(K) := \operatorname{ch}(K) \cdot \sqrt{\operatorname{td}(T_{\mathcal{X}_8/B_8} \boxplus T_{\mathcal{Y}_8/B_8})}$ for the relative Mukai vector. Using $\sqrt{\operatorname{td}(TT)}^\vee = \sqrt{\operatorname{td}(TT)} \cdot \exp(-c_1(TT)/2)$, a direct calculation on $X_{8,b} \times Y_{8,b}$ gives
$$
\mathbf{v}(\mathcal{E}_{8,b}^L) = \mathbf{v}(\mathcal{E}_{8,b})^\vee \cdot p_X^* \exp\!\left(-\frac{c_1(TX_{8,b})}{2}\right) \cdot p_Y^* \exp\!\left(\frac{c_1(TY_{8,b})}{2}\right),
$$
and hence $(\mathbf{v}(\mathcal{E}_{8,b}^L))^\vee = \mathbf{v}(\mathcal{E}_{8,b}) \cdot p_X^* \exp(c_1(TX_{8,b})/2) \cdot p_Y^* \exp(-c_1(TY_{8,b})/2)$. Since $\dim X_{8,b} = 2$ is even, $(p_{Y*}\gamma)^\vee = p_{Y*}(\gamma^\vee)$, so the projection formula yields the exact cohomological adjunction identity on **all** of rational cohomology (including transcendental cohomology):
$$
\langle (\Phi_{8,b}^*)^H(x),\, y \rangle_{Y_{8,b}} = \langle x,\, (\Phi_{8,b})^H(y) \rangle_{X_{8,b}} \qquad \forall\, x \in H^*(X_{8,b},\mathbb{Q}),\ y \in H^*(Y_{8,b},\mathbb{Q}).
$$
By Grothendieck–Riemann–Roch, convolution of kernels corresponds to composition of cohomological Fourier–Mukai transforms, so $\Phi_{8,b} \circ \Phi_{8,b}^* \cong \mathrm{id}_{D^b(X_{8,b})}$ implies $(\Phi_{8,b})^H \circ (\Phi_{8,b}^*)^H = \mathrm{id}_{H^*(X_{8,b}, \mathbb{Q})}$. Substituting $y = (\Phi_{8,b}^*)^H(x')$ yields
$$
\langle (\Phi_{8,b}^*)^H(x),\, (\Phi_{8,b}^*)^H(x') \rangle_{Y_{8,b}} = \langle x, x' \rangle_{X_{8,b}} \qquad \forall\, x, x' \in H^*(X_{8,b}, \mathbb{Q}).
$$

We now check that $(\Phi_{8,b}^*)^H$ maps $H^2_{\mathrm{prim}}(X_{8,b}, \mathbb{Q})$ purely into $H^4_{\mathrm{var}}(Y_{8,b}, \mathbb{Q})$ for every $b \in B_8$. Because $\mathcal{E}_{B_8}^L$ is a global relative perfect complex over the smooth connected base $B_8$, the degree-$k$ components of $(\Phi_{8,b}^*)^H$ define horizontal morphisms of variations of rational Hodge structures (with appropriate Tate twists). At a very general $b_0 \in B_8$, Lemma 3.1(3) shows that $H^2_{\mathrm{prim}}(X_{8,b_0}, \mathbb{Q})$ is an irreducible non-Tate Hodge structure, whereas every unwanted target summand $H^0, H^2, H^4_{\mathrm{amb}}, H^6, H^8$ of $H^*(Y_{8,b_0}, \mathbb{Q})$ is a pure Tate Hodge structure. Any morphism of rational Hodge structures from an irreducible non-Tate Hodge structure to a Tate structure vanishes identically; hence $(\mathrm{id} - \pi_{Y_{8,b_0},\mathrm{var}}) \circ (\Phi_{8,b_0}^*)^H \circ \pi_{X_{8,b_0},\mathrm{prim}} = 0$. By horizontality over the connected base $B_8$, this vanishing holds on **every** fiber $b \in B_8$, so $(\Phi_{8,b}^*)^H$ restricts on $H^2_{\mathrm{prim}}(X_{8,b}, \mathbb{Q})$ to $(\Gamma_{8,b})_*$.

Finally, for any $\alpha, \beta \in H^2_{\mathrm{prim}}(X_{8,b}, \mathbb{Q})$ and $\gamma = (\Gamma_{8,b})_*\alpha$, $\delta = (\Gamma_{8,b})_*\beta \in H^4_{\mathrm{var}}(Y_{8,b}, \mathbb{Q})$, the products $\alpha \cup \beta \in H^4(X_{8,b})$ and $\gamma \cup \delta \in H^8(Y_{8,b})$ are already of top degree, so $\exp(c_1/2)$ contributes only its constant term $1$. Since $\alpha^\vee = (-1)^1 \alpha = -\alpha$ on $H^2(X_{8,b})$ while $\gamma^\vee = (-1)^2 \gamma = +\gamma$ on $H^4(Y_{8,b})$, we obtain
$$
\int_{Y_{8,b}} (\Gamma_{8,b})_*\alpha \cup (\Gamma_{8,b})_*\beta
= \langle (\Gamma_{8,b})_*\alpha,\, (\Gamma_{8,b})_*\beta \rangle_{Y_{8,b}}
= \langle \alpha, \beta \rangle_{X_{8,b}}
= -\int_{X_{8,b}} \alpha \cup \beta.
$$
Since both spaces have dimension $123$ (Lemma 2.2) and the intersection pairing is nondegenerate, $(\Gamma_{8,b})_*$ is an isomorphism with $({}^t\Gamma_{8,b})_* \circ (\Gamma_{8,b})_* = -\mathrm{id}$ and $(\Gamma_{8,b})_* \circ ({}^t\Gamma_{8,b})_* = -\mathrm{id}$. $\square$

*Proof of Theorem 1.1.* Parts (1)–(3) are Proposition 2.1, Lemma 2.2, and Proposition 4.1. For Part (4), the identities $({}^t\Gamma_8)_* \circ (\Gamma_8)_* = -\mathrm{id}_{H^2_{\mathrm{prim}}(X_8)}$ and $(\Gamma_8)_* \circ ({}^t\Gamma_8)_* = -\mathrm{id}_{H^4_{\mathrm{var}}(Y_8)}$ say precisely that $({}^t\Gamma_8) \circ \Gamma_8 = -\pi_{X_8,\mathrm{prim}}$ and $\Gamma_8 \circ ({}^t\Gamma_8) = -\pi_{Y_8,\mathrm{var}}$ modulo homological equivalence, so $\Gamma_8$ and $-{}^t\Gamma_8$ are mutually inverse isomorphisms exhibiting $h^2_{\mathrm{prim}}(X_8)(-1) \cong h^4_{\mathrm{var}}(Y_8)$ in $\mathcal{M}_{\mathrm{hom}}$. $\square$

*(Remark on $r = 6$.)* Over the smooth locus $B_6$ (which contains every smooth $X_6$ by §2.3), the derived restriction $\mathcal{E}_{B_6} := \mathbb{L}\zeta_{B_6}^* \mathcal{E} \in D^{\mathrm{perf}}(\mathcal{X}_6 \times_{B_6} \mathcal{Y}_6)$ along $\zeta_{B_6} \colon \mathcal{X}_6 \times_{B_6} \mathcal{Y}_6 \to Q(X, \widetilde{Y})$ directly defines the fully faithful HPD embedding $\Phi_{6,b} := \Phi_{\mathcal{E}_{6,b}} \colon D^b(Y_{6,b}) \hookrightarrow D^b(X_{6,b})$ ($\Phi_{6,b}(F) = \mathbf{R}p_{X*}(p_Y^* F \otimes^{\mathbb{L}} \mathcal{E}_{6,b})$) in $D^b(X_{6,b}) = \langle \Phi_{6,b}(D^b(Y_{6,b})), \mathcal{A}_6(1) \rangle$ [1, §11; 2, §6], whose left adjoint $\Phi_{6,b}^* = \Phi_{\mathcal{E}_{6,b}^L} \colon D^b(X_{6,b}) \to D^b(Y_{6,b})$ has kernel $\mathcal{E}_{B_6}^L := \mathcal{E}_{B_6}^\vee \otimes p_{\mathcal{X}_6}^* \omega_{\mathcal{X}_6/B_6}[4]$ (since the target $X_{6,b}$ has dimension $4$) and satisfies $\Phi_{6,b}^* \circ \Phi_{6,b} \cong \mathrm{id}_{D^b(Y_{6,b})}$. The identical twisted-Mukai adjunction and horizontality argument produces $\Gamma_6 := \pi_{\mathcal{X}_6,\mathrm{var}} \circ [\mathbf{v}(\mathcal{E}_{B_6})]_3 \circ \pi_{\mathcal{Y}_6,\mathrm{prim}} \in \operatorname{CH}^3(\mathcal{Y}_6 \times_{B_6} \mathcal{X}_6)_{\mathbb{Q}}$ inducing the exact anti-isometry $(\Gamma_{6,b})_* \colon H^2_{\mathrm{prim}}(Y_{6,b},\mathbb{Q})(-1) \xrightarrow{\sim} H^4_{\mathrm{var}}(X_{6,b},\mathbb{Q})$ with inverse $-{}^t\Gamma_{6,b}$ on every smooth pair.

---

## 5. Mixed-Power Rational Hodge Conjecture and Classification Across $1 \le r \le 20$

### 5.1 Proof of Theorem 1.2 and Theorem 1.3(2)

Let $b \in B_8$ be very general, and set $(V, q) := (H^2_{\mathrm{prim}}(X_{8,b}, \mathbb{Q}), \cup)$ of rank $d = 123$. By Proposition 4.1, we have an algebraic decomposition of rational Hodge structures
$$
H^*(X_{8,b}, \mathbb{Q}) = V \oplus \mathbb{Q}_{\mathrm{alg}}^{\oplus 3}, \qquad H^*(Y_{8,b}, \mathbb{Q}) = V(-1) \oplus \mathbb{Q}_{\mathrm{alg}}^{\oplus 6},
$$
where every Tate summand is spanned by explicit algebraic classes and the isomorphism $V(-1) \xrightarrow{\sim} H^4_{\mathrm{var}}(Y_{8,b}, \mathbb{Q})$ is induced by the algebraic correspondence $\Gamma_{8,b}$.

By the Künneth theorem, for any integers $a, b' \ge 0$, every cohomology group of $Y_8^a \times X_8^{b'}$ decomposes into a direct sum of Tate twists of tensor powers $V^{\otimes m}$ with $0 \le m \le a + b'$. A rational Hodge class in a Tate twist $V^{\otimes m}(r)$ corresponds to an $\mathrm{SO}(V,q)$-invariant vector in $V^{\otimes m}$ (since by Lemma 3.1(3), $\operatorname{MT}(V) = \mathrm{GSO}(V,q)$, whose semisimple part is $\mathrm{SO}(V,q)$ and whose homotheties act with uniform weight $2m$ on $V^{\otimes m}$, forcing $r = m$ and $m$ even when $m < d$).

By Weyl's First Fundamental Theorem for $\mathrm{SO}(V,q)$ [10, Chapter II], the algebra of $\mathrm{SO}(V,q)$-invariants in $V^{\otimes m}$ is generated by:
1. the quadratic pairing $q \in (V^{\otimes 2})^{\mathrm{SO}(V,q)}$ (all full contractions of pairs of factors, requiring $m$ even), and
2. the determinant volume form $\det \in (\bigwedge^d V)^{\mathrm{SO}(V,q)}$ (requiring $m \ge d$).

When $a + b' \le d - 1 = 122$, every Künneth summand has $m \le 122 < 123 = d$, so **no determinant invariant can occur**. Every Hodge class in $H^{2p}(Y_8^a \times X_8^{b'}, \mathbb{Q})$ is therefore a $\mathbb{Q}$-linear combination of pullbacks of products of:
- algebraic ambient classes on single factors $X_8$ or $Y_8$,
- the primitive diagonal $[\Delta_{X_8,\mathrm{prim}}] \in H^4(X_8 \times X_8, \mathbb{Q})$ realizing $q \in V \otimes V$,
- the variable diagonal $[\Delta_{Y_8,\mathrm{var}}] \in H^8(Y_8 \times Y_8, \mathbb{Q})$ realizing $-q \in V(-1) \otimes V(-1)$, and
- the algebraic HPD correspondence $[\Gamma_8] \in H^6(X_8 \times Y_8, \mathbb{Q})$ (and its transpose) realizing $q \in V \otimes V(-1)$.

Every such class is algebraic, proving the Rational Hodge Conjecture on $Y_8^a \times X_8^{b'}$ for all $a + b' \le 122$. At $a + b' = 123$, the determinant invariant $\bigwedge^{123} V \simeq \mathbb{Q}(-123)$ appears inside $V^{\otimes 123}$ as a Hodge class of type $(123, 123)$ (or shifted by $(a,a)$ on $Y_8^a \times X_8^{123-a}$) that does not lie in the subalgebra generated by pairwise pairings; its algebraicity remains open.

The proof for $r = 6$ ($X_6^a \times Y_6^{b'}$, $a + b' \le 66$, first additional invariant at $a + b' = 67$) is identical with $d = 67$ and $\operatorname{MT}(V_6) = \mathrm{GSO}(V_6, q_6)$. $\square$

### 5.2 Complete Classification Across $1 \le r \le 20$ (Theorem 1.3(3))

For a general (admissible, expected-dimensional) subspace $L \subset \bigwedge^2 W^*$ of dimension $r$ ($1 \le r \le 20$), the expected dimensions are $\dim X_L = 10 - r$, $\dim Y_L = r - 4$, and $\dim Z_L = r - 11$:

| $r$ | $\dim X_L$ | $\dim Y_L$ | $Z_L = Z \cap \mathbb{P}(L)$ | Expected-Dimensional Geometry & Even-Cohomology HPD Status |
|---|---|---|---|---|
| $1, 2, 3$ | $9, 8, 7$ | $\emptyset$ | $\emptyset$ | Smooth Fano $X_L$; full exceptional collection on $D^b(X_L)$ (trivial residual category). |
| $4$ | $6$ | $0$ ($14$ pts) | $\emptyset$ | Smooth Fano $6$-fold $X_4$; $14$ points $Y_4$ give exceptional objects (no non-trivial Hodge structure). |
| $5$ | $5$ | $1$ ($g = 15$) | $\emptyset$ | Odd-dimensional pair: Fano $5$-fold $X_5$ ($\deg 42$) and smooth half-canonically embedded curve $Y_5$ ($\deg 14$, $K_{Y_5} = 2H$, $g = 15$). |
| **$6$** | **$4$** | **$2$** | $\emptyset$ | **Smooth untwisted surface–fourfold pair:** Fano $4$-fold $X_6$ ($\deg 42$) $\leftrightarrow$ surface $Y_6$ ($\deg 14, p_g=6, d=67$). |
| $7$ | $3$ | $3$ | $\emptyset$ | Odd-dimensional Calabi–Yau $3$-fold derived-equivalent pair $(X_7, W_7)$ [5, 6]. |
| **$8$** | **$2$** | **$4$** | $\emptyset$ | **Smooth untwisted surface–fourfold pair:** surface $X_8$ ($\deg 42, p_g=13, d=123$) $\leftrightarrow$ Fano $4$-fold $Y_8$ ($\deg 14$). |
| $9$ | $1$ ($g = 43$) | $5$ | $\emptyset$ | Odd-dimensional pair: smooth half-canonically embedded curve $X_9$ ($\deg 42$, $K_{X_9} = 2H$, $g = 43$) and Fano $5$-fold $Y_9$ ($\deg 14$). |
| $10$ | $0$ ($42$ pts) | $6$ | $\emptyset$ | Smooth Fano $6$-fold $Y_{10}$; $42$ points $X_{10}$ give exceptional objects (no non-trivial Hodge structure). |
| $11 \le r \le 20$ | $\emptyset$ (generically) | $r - 4$ | $\dim Z_L \ge r - 11 \ge 0$ | Projective dimension forces $Z_L \ne \emptyset$: every expected-dimensional Pfaffian section $Y_L$ is **singular** along $Z_L$, requiring the noncommutative resolution $(Y_L, \mathcal{R})$. |

*(Note: Because $K_{\operatorname{Gr}(2,7)} = -7H$ and $K_{\operatorname{Pf}(4,7)} = -14H$, adjunction gives $K_{Y_5} = 2H$ ($2g-2 = 2\cdot 14 \implies g(Y_5) = 15$) and $K_{X_9} = 2H$ ($2g-2 = 2\cdot 42 \implies g(X_9) = 43$), clarifying the informal degree swap between $\deg 42$ and $\deg 14$ in the prose of [1, §11].)*

---

## 6. Symbolic Verification Summary

The standalone zero-float Python scripts in `supplement.zip` (using only exact `int` and `sympy.Integer`/`Rational` arithmetic) verify all numerical and algebraic-topological inputs to the proofs: Schubert intersection numbers, Hilbert polynomials, Chern classes $c_1, \dots, c_4$ of $TY_8$ and $TX_6$, ambient Gram matrices $G_8$ and $G_6$ and their determinants, Todd-class annihilation identities, Hochschild/Euler consistency checks ($e(Y_8) = e(X_8) + 3 = 129$, $e(X_6) = e(Y_6) + 3 = 73$), the twisted-Mukai Euler-pairing sign ($-1$ vs. $+1$), and the Weyl-FFT mixed-power thresholds ($122$ and $66$). The geometric and Hodge-theoretic arguments (relative HPD base change, full faithfulness, Picard–Lefschetz monodromy, and invariant-tensor algebraicity) are proved theoretically in §§2–5.

---

## References

[1] A. Kuznetsov, *Homological Projective Duality for Grassmannians of Lines*, arXiv:math/0610957 (2006).

[2] A. Kuznetsov, *Homological Projective Duality*, Publ. Math. IHÉS **105** (2007), 157–220, arXiv:math/0507292.

[3] S. Bloch and V. Srinivas, *Remarks on correspondences and algebraic cycles*, Amer. J. Math. **105** (1983), 1235–1253.

[4] R. Laterveer, *Motives and the Pfaffian–Grassmannian equivalence*, J. London Math. Soc. (2) **105** (2022), arXiv:2105.03171v1.

[5] L. Borisov and A. Căldăraru, *The Pfaffian–Grassmannian derived equivalence*, J. Algebraic Geom. **18** (2009), 201–222, arXiv:math/0608404.

[6] E. A. Rødland, *The Pfaffian Calabi–Yau, its Mirror, and their link to the Grassmannian $G(2,7)$*, Compositio Math. **122** (2000), 135–149, arXiv:math/9801092.

[7] P. Deligne, *La conjecture de Weil. II*, Publ. Math. IHÉS **52** (1980), 137–252.

[8] C. Voisin, *Hodge Theory and Complex Algebraic Geometry, II*, Cambridge Studies in Advanced Mathematics **77**, Cambridge University Press (2003).

[9] Y. André, *Pour une théorie inconditionnelle des motifs*, Publ. Math. IHÉS **83** (1996), 5–49.

[10] H. Weyl, *The Classical Groups: Their Invariants and Representations*, Princeton University Press (1939).
