# Non-Pfaffian Conormal–Cayley Surface Loci on All Six Projective Calabi–Yau Fourfold Complete Intersections of Codimension $c \ge 2$: Finite-Module DVR Lifting, Exact Liaison Decompositions, and Rational Square-Class Noncoincidence

## Abstract

We prove the rational Hodge Conjecture for very general members in twenty-four non-Pfaffian
algebraic surface loci across all six projective Calabi–Yau complete-intersection fourfold types
of codimension $c \ge 2$ ($X_{2,5}, X_{3,4} \subset \mathbb{P}^6$; $X_{2,2,4}, X_{2,3,3} \subset
\mathbb{P}^7$; $X_{2,2,2,3} \subset \mathbb{P}^8$; $X_{2,2,2,2,2} \subset \mathbb{P}^9$). The
surfaces include rigid rational surfaces (scrolls $S_{1,2} \subset \mathbb{P}^4, S_{2,2} \subset
\mathbb{P}^5$ and Veronese surfaces $V_4 = v_2(\mathbb{P}^2) \subset \mathbb{P}^5$) and surfaces
with positive moduli (determinantal Bordiga surfaces $S_6 \cong \mathrm{Bl}_{10}(\mathbb{P}^2)
\subset \mathbb{P}^4$ with $\dim(T_0/W_{\mathrm{fix}}) = 12$, and complete-intersection K3
surfaces with $\dim(T_0/W_{\mathrm{fix}}) = 19$). For any smooth surface $Z$ in a smooth CY4,
rank-2 Serre self-duality gives $N_{Z/X}^* \otimes K_Z \cong N_{Z/X}$, forcing $h^2(N_{Z/X}) =
h^0(N_{Z/X})$. When $H^0(K_Z(-1)) = 0$ and $H^1(\mathcal{O}_Z(d_a)) = 0$, automatic rigidity
$H^0(N_{Z/X}) = H^2(N_{Z/X}) = 0$ holds with $h^1(N_{Z/X}) = c_Z = Z^2 - 2\chi(\mathcal{O}_Z)$.
When all minimal generators of $I_Z$ have degree $\le \min d_a$, the fixed tangent space satisfies
$W_{\mathrm{fix}} V_1 = \operatorname{im}(I_Z S[y])_{(2,0)}$ in the Cayley Jacobian ring,
yielding $K_{W_{\mathrm{fix}}} \cong Q_Z(2,0)^\vee$. Over the discrete valuation ring $D =
\mathbb{Z}_{(10009)}$, finite-module presentation of $M_D = Q_Z(2,0)_D$ certifies torsion-free
lifting $M_D \cong D$ from $\dim_{\mathbb{F}_p} Q_Z(2,0) = 1$, lifting a full-rank minor of the
IVHS pairing on raw polynomial representatives to characteristic zero. For Bordiga surfaces on
$X_{2,3,3}$, the quadric has rank 6 with ruling $Y = S_6 \cup R_3$; relative Hilbert–Burch liaison
over $D$ identifies $R_3 \cong S_{1,2}$, separate lifting of the Artinian CI ruling quotient
(Hilbert function $(1,2,3,2,1)$) and $Q_{R_3}(2,0)$ proves primitive rank 2 (Gram determinant
108), and block-diagonal symmetry on $U = V_1/T_0$ certifies codimension 26. All 24 components are
verified noncoincident with the 29 Pfaffian components of prior benchmarks (via codimension,
generic rank, or nonsquare norm ratios $439/432, 519/512 \notin (\mathbb{Q}^\times)^2$) and are
BKU-atypical.

---

## 1. Introduction and Main Results

The Hodge Conjecture [1] for smooth complex projective fourfolds $X$ asserts that every rational cohomology class in $\operatorname{Hdg}^2(X, \mathbb{Q}) = H^4(X, \mathbb{Q}) \cap H^{2,2}(X)$ is an algebraic cycle class in $\mathrm{CH}^2(X)_{\mathbb{Q}}$. For Calabi–Yau complete-intersection fourfolds (where $K_X \cong \mathcal{O}_X$ and $h^{1,0} = h^{2,0} = h^{3,0} = 0$, $h^{4,0} = 1$), the primitive cohomology $H^4_{\mathrm{prim}}(X, \mathbb{Q})$ carries the middle-dimensional variation of Hodge structures (IVHS) governed by the infinitesimal Torelli theorems of Konno [2], Terasoma [3], and Nagel [4]. While complete-intersection surfaces in $X$ span only multiples of the complete-intersection polarization $H^2$, non-complete-intersection surfaces $Z \subset X$ give rise to non-trivial primitive rational Hodge classes
$$\eta_Z := [Z] - \frac{\deg Z}{\deg X} H^2 \in H^{2,2}_{\mathrm{prim}}(X, \mathbb{Q}),$$
with primitive self-intersection norm
$$\eta_Z^2 = Z^2 - \frac{(\deg Z)^2}{\deg X}.$$
A central line of inquiry concerns whether such algebraic cycles deform with the fourfold, whether their Hodge loci in deformation space are smooth and reduced, and whether very general members of these Hodge loci have their primitive rational Hodge space spanned by the deformees of $Z$.

In prior work on complete-intersection fourfolds, structured algebraic cycles have primarily been obtained via **Pfaffian hypersurfaces** or rank-drop degeneracy loci of skew-symmetric bundle morphisms [5, 6]. On the six projective Calabi–Yau complete-intersection fourfold types of codimension $c \ge 2$ (classified by multidegrees $(2,5), (3,4) \subset \mathbb{P}^6$; $(2,2,4), (2,3,3) \subset \mathbb{P}^7$; $(2,2,2,3) \subset \mathbb{P}^8$; and $(2,2,2,2,2) \subset \mathbb{P}^9$), weighted Pfaffian constructions yield 29 labelled components [5, 6]. However, large swaths of algebraic surfaces in projective space are **not Pfaffian**: they include classical rational ruled surfaces (rational normal scrolls $S_{1,2}$ and $S_{2,2}$), Veronese surfaces $V_4 = v_2(\mathbb{P}^2) \subset \mathbb{P}^5$, determinantal surfaces such as the Bordiga surface $S_6 \subset \mathbb{P}^4$ (given by the $3 \times 3$ minors of a $3 \times 4$ linear matrix, isomorphic to $\mathbb{P}^2$ blown up at 10 points), and complete-intersection K3 surfaces $K3_{2,2,2} \subset \mathbb{P}^5$.

The goal of this paper is to establish an unconditional, uniform theory of **non-Pfaffian Conormal–Cayley surface loci** across all six Calabi–Yau complete-intersection fourfold types of codimension $c \ge 2$. We introduce three key mathematical techniques:
1. **CY4 Rank-2 Serre Self-Duality and Automatic Rigidity:** We show that on any Calabi–Yau fourfold, adjunction and Serre duality force $N_{Z/X}^* \otimes K_Z \cong N_{Z/X}$ for every smooth embedded surface $Z \subset X$. Under concrete vanishings $H^0(Z, K_Z(-1)) = 0$ and $H^1(Z, \mathcal{O}_Z(d_a)) = 0$, we establish $H^0(N_{Z/X}) = H^2(N_{Z/X}) = 0$ unconditionally at every smooth pair $(Z \subset X)$, computing $h^1(N_{Z/X}) = c_Z = Z^2 - 2\chi(\mathcal{O}_Z)$.
2. **Finite-Module DVR Lifting of Conormal–Cayley Quotients:** For any surface whose defining ideal $I_Z$ is generated in degrees $\le \min_a d_a$, the fixed tangent space $W_{\mathrm{fix}}$ interacts with the degree-$(1,0)$ Cayley Jacobian space $V_1 = R_{(1,0)}$ such that $W_{\mathrm{fix}} V_1 = \operatorname{im}(I_Z S[y])_{(2,0)}$. Over the discrete valuation ring $D = \mathbb{Z}_{(10009)}$, we bypass the requirement of integral Cayley-ring duality by forming the finitely presented module $M_D = P_{2,D}/(J_D + I_{Z,D} S_D[y])_{(2,0)}$. Because $\dim_{\mathbb{F}_p} (M_D \otimes \mathbb{F}_p) = 1$ and $\eta_Z^2 > 0$, the structure theorem over $D$ forces $M_D \cong D$. Evaluating the pairing on raw degree-$(1,0)$ polynomial representatives in $P_{1,D} = \bigoplus_a y_a S_{d_a,D}$ lifts full-rank minors to $\mathbb{Q}$ without base change on $T_0$ or freeness of $R_{(2,0)}$.
3. **Exact Bordiga Liaison and Block-Diagonal Decomposition on $X_{2,3,3}$:** When $I_Z$ has generators of degree strictly exceeding $\min_a d_a$—as in the case of the Bordiga surface $S_6 \subset \mathbb{P}^4$ on $X_{2,3,3}$—we prove an exact geometric dichotomy. Standard Bordiga surfaces cannot exist on smooth members of four of the six types ($(2,5), (2,2,4), (2,2,2,3), (2,2,2,2,2)$) by a determinantal height bound on the normal Jacobian matrix of quadrics. On $X_{2,3,3}$, $S_6$ forces the ambient quadric to have rank 6, yielding a complete-intersection ruling $Y = \mathbb{P}^4 \cap V(F_1, F_2) = S_6 \cup R_3$. Relative Hilbert–Burch liaison over $D$ establishes that the residual $R_3$ is a smooth cubic scroll $S_{1,2}$ at the witness and on a Zariski-open neighborhood. We construct the ruling tangent quotient $R_{(2,0)} / W_Y V_1 \cong y_0^2(k[x_0,\dots,x_4]/(\ell_1,\ell_2,\ell_3,f_1,f_2))_4$, which is an Artinian complete intersection of degrees $(1,1,1,3,3)$ with palindromic Hilbert function $(1,2,3,2,1)$. By lifting the ruling and residual functional lines separately and bounding the raw integral fixed-product module $M_{\mathrm{fix},D} = P_{2,D}/(J_D + I_{L,D} S_D[y] + (y_1 I_{S_6,D} + y_2 I_{S_6,D}) S_D[y])_{(2,0)}$ via $\dim_{\mathbb{F}_p}(M_{\mathrm{fix},D} \otimes \mathbb{F}_p) = 2$, a block-diagonal symmetry argument on $U = V_1/T_0$ proves that the Bordiga Hodge locus has codimension 26, Bloch semiregularity [7] is injective, and very general members carry a rank-2 rational primitive Hodge space with Gram matrix $\begin{pmatrix} 26 & 3 \\ 3 & 9/2 \end{pmatrix}$ and determinant $108$.

### 1.1 Main Theorems

Our main results are summarized in the following four theorems:

**Theorem A (Rank-2 Serre Self-Duality and Automatic Rigidity on CY4s).**
*Let $X \subset \mathbb{P}^N$ be a smooth complete-intersection Calabi–Yau fourfold of multidegree $(d_1, \dots, d_c)$ ($K_X \cong \mathcal{O}_X$), and let $Z \subset X$ be a smooth complex projective surface.*
1. *The normal bundle $N_{Z/X}$ satisfies the rank-$2$ Serre self-duality isomorphism*
   $$N_{Z/X}^* \otimes K_Z \cong N_{Z/X},$$
   *which implies $h^2(N_{Z/X}) = h^0(N_{Z/X})$ and $\chi(N_{Z/X}) = 2\chi(\mathcal{O}_Z) - Z^2$.*
2. *If $H^0(Z, K_Z(-1)) = 0$ and $H^1(Z, \mathcal{O}_Z(d_a)) = 0$ for all $a = 1, \dots, c$, then*
   $$H^0(Z, N_{Z/X}) = H^2(Z, N_{Z/X}) = 0,$$
   *and $h^1(Z, N_{Z/X}) = c_Z := Z^2 - 2\chi(\mathcal{O}_Z)$ unconditionally at every smooth pair $(Z \subset X)$.*

**Theorem B (Conormal–Cayley Quotient, DVR Lifting, and 23 Rank-1 Families).**
*Let $Z \subset \mathbb{P}^s \subset \mathbb{P}^N$ be an arithmetically Cohen–Macaulay (ACM) surface of depth $3$ such that all minimal generators of $I_Z$ have degree $\le \min_a d_a$. Let $P_1 = \bigoplus_{a=1}^c y_a S_{d_a} \twoheadrightarrow V_1 = R_{(1,0)}$ be the natural surjection from raw degree-$(1,0)$ polynomial variations onto the degree-$(1,0)$ space of the Konno–Nagel–Terasoma Cayley Jacobian ring $R$. Define $T_0, W_{\mathrm{fix}} \subset V_1$.*
1. *In degree $(2,0)$, polynomial multiplication gives $W_{\mathrm{fix}} V_1 = \operatorname{im}(I_Z S[y])_{(2,0)}$, and characteristic-zero Hodge polarization identifies the common annihilator $K_{W_{\mathrm{fix}}} = \{\alpha \in H^{2,2}_{\mathrm{prim}}(X) : W_{\mathrm{fix}} \cdot \alpha = 0\}$ with $Q_Z(2,0)^\vee = (R_{(2,0)} / W_{\mathrm{fix}} V_1)^\vee$.*
2. *Let $D = \mathbb{Z}_{(10009)}$ and let $M_D = P_{2,D}/(J_D + I_{Z,D} S_D[y])_{(2,0)}$ be the finitely presented $D$-module of degree-$(2,0)$ quotient relations (including the integral Cayley Jacobian ideal $J_D$). If $\dim_{\mathbb{F}_p} (M_D \otimes \mathbb{F}_p) = 1$ and $\eta_Z^2 > 0$ on the smooth generic fiber, then $M_D \cong D$ is free of rank $1$, and any non-zero certified $c_Z \times c_Z$ minor of the IVHS pairing evaluated on raw polynomial representatives $P_{1,D}$ lifts to $\mathbb{Q}$, certifying $\operatorname{rk}(B_{\eta_Z}) \ge c_Z$. For smooth $Z \subset X$ with $H^0(N_{Z/X}) = 0$, $H^1(\mathcal{O}_Z(d_a)) = 0$, $H^1(N_{Z/\mathbb{P}^N}) = 0$, and $H^1(\mathbb{P}^N, I_Z(d_a)) = 0$, the obstruction sequence $0 \to T_0 \to V_1 \xrightarrow{\operatorname{obs}_Z} H^1(N_{Z/X}) \to 0$ is exact and $B_{\eta_Z}$ annihilates $T_0$, forcing $\operatorname{rk}(B_{\eta_Z}) = c_Z$.*
3. *Across twenty-three families spanning all six Calabi–Yau complete-intersection types of codimension $c \ge 2$ (comprising 18 rigid rational families $S_{1,2}, S_{2,2}, V_4$; Bordiga $S_6$ on $X_{3,4}$; and 4 complete-intersection $K3_{2,2,2}$ families on $X_{3,4}, X_{2,2,4}, X_{2,3,3}, X_{2,2,2,2,2}$), at the certified witness $(Z_0, X_0)$:*
   - *Quotienting equation redundancies and taking a transverse coordinate slice gives a smooth immersed incidence image germ $(B_Z, 0) \subset (\operatorname{Def}(X_0), 0)$ of codimension $c_Z$;*
   - *Bloch's compatibility $\mu_{\eta_Z} = \pi \circ \operatorname{obs}_Z$ holds for $\operatorname{obs}_Z \colon V_1 \twoheadrightarrow H^1(N_{Z/X})$ and $\mu_{\eta_Z} \colon V_1 \to H^{1,3}(X)$, and $\operatorname{rk}(\mu_{\eta_Z}) = \operatorname{rk}(B_{\eta_Z}) = c_Z = \dim H^1(N_{Z/X})$ proves injectivity of $\pi \colon H^1(N_{Z/X}) \hookrightarrow H^{1,3}(X)$;*
   - *The marked local Hodge locus $(\mathrm{NL}(\eta_Z), 0)$ is smooth and reduced and equals $(B_Z, 0)$ scheme-theoretically, since $\dim B_Z \le \dim \mathcal{O}_{\mathrm{NL},0} \le \operatorname{edim} \mathcal{O}_{\mathrm{NL},0} = \dim B_Z$;*
   - *Any additional class persisting along the incidence-image component $B$ would lie in $K_{T_0} \cong \mathbb{C} \eta_Z$; by Cattani–Deligne–Kaplan [8], very general members $X \in B$ satisfy $\operatorname{Hdg}^2_{\mathrm{prim}}(X, \mathbb{Q}) = \mathbb{Q} \eta_Z$, and the rational Hodge Conjecture holds in all degrees on $X$.*

**Theorem C (Bordiga Existence Dichotomy and Rank-2 Relative Liaison on $X_{2,3,3}$).**
1. *No smooth Calabi–Yau complete-intersection fourfold of type $(2,5)$, $(2,2,4)$, $(2,2,2,3)$, or $(2,2,2,2,2)$ contains a standard Bordiga surface $S_6 \subset \mathbb{P}^4$.*
2. *On $X_{2,3,3}$, every smooth member containing $S_6 \subset \mathbb{P}^4$ has $\operatorname{rk}(F_0) = 6$ with ruling $Y = \mathbb{P}^4 \cap V(F_1, F_2) = S_6 \cup R_3$. At the certified witness (seed 331102) and on a Zariski-open neighborhood in the incidence space, relative Hilbert–Burch liaison over $D = \mathbb{Z}_{(10009)}$ identifies $R_3 \cong S_{1,2}$ as a smooth cubic scroll.*
3. *The ruling tangent quotient satisfies $R_{(2,0)}/W_Y V_1 \cong y_0^2(k[x_0,\dots,x_4]/(\ell_1,\ell_2,\ell_3,f_1,f_2))_4$, where the underlying graded ring $k[x_0,\dots,x_4]/(\ell_1,\ell_2,\ell_3,f_1,f_2)$ is an Artinian complete intersection of degrees $(1,1,1,3,3)$ with Hilbert function $(1, 2, 3, 2, 1)$ and the displayed degree-$4$ quotient is its one-dimensional socle piece, defining a functional of rank $3$. Combined with the residual functional from $Q_{R_3}(2,0)$ of rank $23$, the stacked rank on $V_1$ is $26$.*
4. *The raw integral presentation $M_{\mathrm{fix},D} = P_{2,D}/(J_D + I_{L,D} S_D[y] + (y_1 I_{S_6,D} + y_2 I_{S_6,D}) S_D[y])_{(2,0)}$ satisfies $\dim_{\mathbb{F}_p}(M_{\mathrm{fix},D} \otimes \mathbb{F}_p) = 2$, proving $\dim K_{T_0} = 2$. Block-diagonal symmetry on $U = V_1/T_0$ proves that $\operatorname{rk}(a B_Y + b B_{R_3}) = 26$ for all $a, b \neq 0$, certifying that $(\mathrm{NL}(\eta_{S_6}), 0) = (B_{S_6}, 0)$ is smooth and reduced of codimension $26$, Bloch semiregularity is injective, and very general $X$ in the incidence-image component $B_{S_6}$ satisfy $\operatorname{Hdg}^2_{\mathrm{prim}}(X, \mathbb{Q}) = \mathbb{Q}\eta_{S_6} \oplus \mathbb{Q}\eta_Y$ with rational primitive Gram matrix $\begin{pmatrix} 26 & 3 \\ 3 & 9/2 \end{pmatrix}$ and determinant $108$.*

**Theorem D (Noncoincidence with All 29 `hc_221` Pfaffian Loci and BKU Atypicality).**
*All twenty-four certified Hodge-locus components on complete intersections of codimension $c \ge 2$ are strictly noncoincident with all twenty-nine labelled Pfaffian components of prior benchmarks:*
1. *Twenty-one components are distinguished by codimension.*
2. *The two equal-codimension rank-one cases ($S_{1,2}$ on $X_{2,2,2,3}$ at codim 20, and $S_{1,2}$ on $X_{2,2,4}$ at codim 26) are distinguished by noncoincidence of rational square-classes with Pfaffians of twice-weights $(1^3, 3)$ and $(1^3, 5)$:*
   $$\frac{\eta_{S_{1,2}}^2}{\eta_{\mathrm{Pf}}^2} = \frac{173/8}{64/3} = \frac{519}{512} \notin (\mathbb{Q}^\times)^2, \qquad \frac{\eta_{S_{1,2}}^2}{\eta_{\mathrm{Pf}}^2} = \frac{439/16}{27} = \frac{439}{432} \notin (\mathbb{Q}^\times)^2.$$
3. *The Bordiga component on $X_{2,3,3}$ at codimension 26 is distinguished from the Pfaffian codimension-26 component of twice-weights $(1^6)$ by having generic primitive Hodge rank $2$ rather than $1$ (it sits as a codimension-23 sublocus of the codimension-3 rank-6 quadric Pfaffian locus).*
4. *Every component is BKU-atypical in the sense of Baldi–Klingler–Ullmo [9]: by Beauville [10], generic orthogonal monodromy is $\mathrm{SO}(H^4_{\mathrm{prim}}(X, \mathbb{Q}))$, so the single-class Noether–Lefschetz locus in the period domain $\mathcal{D}$ has codimension $\operatorname{codim}_{\mathcal{D}} \mathcal{D}_\eta = h^{3,1}(X) + 1$ (and additional generic Hodge tensors can only increase the relevant domain codimension). By infinitesimal Torelli [2, 3, 4], the period-image codimension is $\operatorname{codim}_{\Phi(S)} \Phi(B) = c_Z$, giving single-class atypicality defect $\operatorname{codim}_{\mathcal{D}} \mathcal{D}_\eta - \operatorname{codim}_{\Phi(S)} \Phi(B) = h^{3,1}(X) + 1 - c_Z \ge 128 > 0$ (cf. Theorem D of [5]).*

---

## 2. Automatic Rigidity and Rank-2 Serre Self-Duality

### 2.1 The Rank-2 Duality Isomorphism

Let $X$ be a smooth complex projective fourfold with trivial canonical bundle $K_X \cong \mathcal{O}_X$, and let $Z \subset X$ be a smooth, connected, closed algebraic surface. The normal bundle $N_{Z/X}$ is a holomorphic vector bundle of rank $2$ on $Z$. By the adjunction formula,
$$\det N_{Z/X} \cong K_Z \otimes (K_X|_Z)^* \cong K_Z.$$
For any rank-$2$ holomorphic vector bundle $\mathcal{E}$ on a smooth variety, the natural wedge pairing $\mathcal{E} \otimes \mathcal{E} \to \det \mathcal{E}$ induces a canonical isomorphism $\mathcal{E}^* \cong \mathcal{E} \otimes (\det \mathcal{E})^*$. Applying this to $\mathcal{E} = N_{Z/X}$ yields
$$N_{Z/X}^* \cong N_{Z/X} \otimes K_Z^*, \qquad \text{or equivalently} \qquad N_{Z/X}^* \otimes K_Z \cong N_{Z/X}.$$
By Serre duality on the smooth surface $Z$,
$$H^i(Z, N_{Z/X}) \cong H^{2-i}(Z, N_{Z/X}^* \otimes K_Z)^* \cong H^{2-i}(Z, N_{Z/X})^*.$$
In particular, for $i = 0$ and $i = 2$:
$$h^2(Z, N_{Z/X}) = h^0(Z, N_{Z/X}).$$
By the Hirzebruch–Riemann–Roch theorem for rank-$2$ vector bundles on surfaces:
$$\chi(N_{Z/X}) = \operatorname{rk}(N_{Z/X}) \chi(\mathcal{O}_Z) + \frac{1}{2}(c_1(N_{Z/X})^2 - 2c_2(N_{Z/X})) - \frac{1}{2} c_1(N_{Z/X}) \cdot K_Z.$$
Substituting $\operatorname{rk}(N_{Z/X}) = 2$, $c_1(N_{Z/X}) = K_Z$, and $c_2(N_{Z/X}) = Z^2$ (the self-intersection of $Z$ in $X$), we find:
$$\chi(N_{Z/X}) = 2\chi(\mathcal{O}_Z) + \frac{1}{2} K_Z^2 - Z^2 - \frac{1}{2} K_Z^2 = 2\chi(\mathcal{O}_Z) - Z^2.$$
Since $\chi(N_{Z/X}) = h^0(N_{Z/X}) - h^1(N_{Z/X}) + h^2(N_{Z/X}) = 2h^0(N_{Z/X}) - h^1(N_{Z/X})$, we obtain:
$$h^1(Z, N_{Z/X}) = 2h^0(Z, N_{Z/X}) + Z^2 - 2\chi(\mathcal{O}_Z).$$

### 2.2 Proof of Automatic Rigidity (Theorem A)

Now let $X \subset \mathbb{P}^N$ be a smooth complete-intersection fourfold cut out by hypersurfaces $F_1, \dots, F_c$ of degrees $d_1, \dots, d_c$, so $\sum_{a=1}^c d_a = N + 1$ and $K_X \cong \mathcal{O}_X$. The normal bundle sequences for $Z \subset X \subset \mathbb{P}^N$ fit into the commutative diagram with exact rows and columns:
$$0 \longrightarrow N_{Z/X} \longrightarrow N_{Z/\mathbb{P}^N} \longrightarrow N_{X/\mathbb{P}^N}|_Z \longrightarrow 0.$$
Here $N_{X/\mathbb{P}^N}|_Z \cong \bigoplus_{a=1}^c \mathcal{O}_Z(d_a)$. Dualizing and tensoring with $K_Z$ gives the exact sequence:
$$0 \longrightarrow \bigoplus_{a=1}^c K_Z(-d_a) \longrightarrow N_{Z/\mathbb{P}^N}^* \otimes K_Z \longrightarrow N_{Z/X} \longrightarrow 0.$$
Taking global sections yields:
$$0 \longrightarrow \bigoplus_{a=1}^c H^0(Z, K_Z(-d_a)) \longrightarrow H^0(Z, N_{Z/\mathbb{P}^N}^* \otimes K_Z) \longrightarrow H^0(Z, N_{Z/X}) \longrightarrow \bigoplus_{a=1}^c H^1(Z, K_Z(-d_a)).$$
By Serre duality on $Z$, $H^1(Z, K_Z(-d_a)) \cong H^1(Z, \mathcal{O}_Z(d_a))^*$. Furthermore, the conormal sequence for $Z \subset \mathbb{P}^N$ is
$$0 \longrightarrow N_{Z/\mathbb{P}^N}^* \longrightarrow \Omega_{\mathbb{P}^N}^1|_Z \longrightarrow \Omega_Z^1 \longrightarrow 0.$$
Tensoring with $K_Z$ yields the injection $H^0(Z, N_{Z/\mathbb{P}^N}^* \otimes K_Z) \hookrightarrow H^0(Z, \Omega_{\mathbb{P}^N}^1|_Z \otimes K_Z)$. The restricted Euler sequence
$$0 \longrightarrow \Omega_{\mathbb{P}^N}^1|_Z \otimes K_Z \longrightarrow K_Z(-1)^{\oplus (N+1)} \longrightarrow K_Z \longrightarrow 0$$
shows that if $H^0(Z, K_Z(-1)) = 0$, then $H^0(Z, \Omega_{\mathbb{P}^N}^1|_Z \otimes K_Z) = 0$, whence $H^0(Z, N_{Z/\mathbb{P}^N}^* \otimes K_Z) = 0$.

If in addition $H^1(Z, \mathcal{O}_Z(d_a)) = 0$ for each $a$, the boundary map is zero, forcing
$$H^0(Z, N_{Z/X}) = 0.$$
By rank-2 Serre self-duality, $H^2(Z, N_{Z/X}) = 0$ as well, and therefore
$$h^1(Z, N_{Z/X}) = Z^2 - 2\chi(\mathcal{O}_Z) =: c_Z.$$
This completes the proof of Theorem A. Notice that this automatic rigidity holds at **every** smooth pair $(Z \subset X)$, completely independently of moduli or deformation arguments.

### 2.3 The Five Structural Surface Models

We implement five concrete projective surface models $Z \subset \mathbb{P}^s \subset \mathbb{P}^N$:
1. **$S_{1,2}$ (Cubic scroll in $\mathbb{P}^4$):** Rational ruled surface $S(1,2) \cong \mathbb{F}_1$ of degree $3$ cut out by 3 quadrics (the $2 \times 2$ minors of a $2 \times 3$ linear matrix). It has $\chi(\mathcal{O}_Z) = 1$, $K_Z^2 = 8$, regularity $2$, and normal sheaf cohomology $(h^0, h^1)(N_{Z/\mathbb{P}^4}) = (18, 0)$.
2. **$S_{2,2}$ (Quartic scroll in $\mathbb{P}^5$):** Rational ruled surface $S(2,2) \cong \mathbb{P}^1 \times \mathbb{P}^1$ of degree $4$ cut out by 6 quadrics (the $2 \times 2$ minors of a $2 \times 4$ linear matrix). It has $\chi(\mathcal{O}_Z) = 1$, $K_Z^2 = 8$, regularity $2$, and $(h^0, h^1)(N_{Z/\mathbb{P}^5}) = (29, 0)$.
3. **$V_4$ (Veronese surface in $\mathbb{P}^5$):** Rational surface $V_4 = v_2(\mathbb{P}^2) \subset \mathbb{P}^5$ of degree $4$ cut out by the 6 quadrics defining the $2 \times 2$ minors of a symmetric $3 \times 3$ matrix of linear forms. It has $(H^2, HK, K^2, \chi(\mathcal{O}_Z), h^0(N_{Z/\mathbb{P}^5})) = (4, -6, 9, 1, 27)$ and $h^1(N_{Z/\mathbb{P}^5}) = 0$.
4. **$S_6$ (Bordiga surface in $\mathbb{P}^4$):** Rational surface of degree $6$ cut out by the four $3 \times 3$ minors of a $3 \times 4$ linear matrix, isomorphic to $\mathbb{P}^2$ blown up at 10 general points. It has $\chi(\mathcal{O}_Z) = 1$, $K_Z^2 = -1$, regularity $3$, and $(h^0, h^1)(N_{Z/\mathbb{P}^4}) = (36, 0)$.
5. **$K3_{2,2,2}$ (Complete-intersection K3 surface in $\mathbb{P}^5$):** Surface cut out by three quadrics in $\mathbb{P}^5$, of degree $8$. It has $\chi(\mathcal{O}_Z) = 2$, $K_Z \cong \mathcal{O}_Z$, regularity $4$, and $(h^0, h^1)(N_{Z/\mathbb{P}^5}) = (54, 0)$.

All five models satisfy $S/I_Z$ ACM of depth $3$, $H^1(\mathcal{O}_Z(d)) = 0$ for all $d \ge 1$, $H^1(N_{Z/\mathbb{P}^N}) = 0$, and $H^0(K_Z(-1)) = 0$.

---

## 3. Flag Incidences, Tangent Redundancies, and Coordinate Actions

### 3.1 The Flag Incidence Scheme

Let $\mathcal{H}_Z$ denote the Hilbert scheme of surfaces in $\mathbb{P}^N$ with the Hilbert polynomial of $Z$, and let $\mathcal{H}_X$ denote the Hilbert scheme of complete intersections of multidegree $(d_1, \dots, d_c)$ in $\mathbb{P}^N$. The embedded flag incidence scheme is
$$\mathcal{I} = \{(Z, X) \in \mathcal{H}_Z \times \mathcal{H}_X : Z \subset X\}.$$
To parametrize equations concretely, consider the ordered equation space $\mathcal{F} = \prod_{a=1}^c H^0(\mathbb{P}^N, \mathcal{O}(d_a))$ and the ordered incidence
$$\widetilde{\mathcal{I}} = \{(Z, (F_1, \dots, F_c)) \in \mathcal{H}_Z \times \mathcal{F} : F_a|_Z = 0 \text{ for } a = 1, \dots, c\}.$$
Over the smooth locus of $\mathcal{H}_Z$—which contains every smooth point $Z$ with $H^1(Z, N_{Z/\mathbb{P}^N}) = 0$—the fiber of $\widetilde{\mathcal{I}} \to \mathcal{H}_Z$ over $Z$ is the vector space $\bigoplus_{a=1}^c H^0(\mathbb{P}^N, I_Z(d_a))$. Since $H^1(\mathbb{P}^N, I_Z(d_a)) = 0$ for all $a$, the dimension of this fiber is locally constant, so $\widetilde{\mathcal{I}}$ is a smooth vector bundle locally over $\mathcal{H}_Z$.

Projecting $\widetilde{\mathcal{I}}$ to $\mathcal{F}$ retains equation-presentation redundancies (action of $\mathrm{GL}$ mixing equations of the same degree and additions $F_a \mapsto F_a + \sum_b A_{ab} F_b$) and projective automorphisms ($\mathfrak{pgl}_{N+1}$). Taking compatible transverse slices to the $\mathrm{PGL}_{N+1}$-action and quotienting by equation redundancies yields the Kuranishi deformation space $(\operatorname{Def}(X), 0)$ with tangent space
$$H^1(X, T_X) \cong R_{(1,0)}.$$
For any of our five certified models, $H^1(N_{Z/\mathbb{P}^N}) = 0$, $H^1(\mathbb{P}^N, I_Z(d_a)) = 0$, and Theorem A gives $H^0(N_{Z/X}) = 0$; hence the differential of the induced map from the quotiented incidence germ to $(\operatorname{Def}(X), 0)$ is injective (an immersion), defining a smooth image germ $(B_Z, 0) \subset (\operatorname{Def}(X), 0)$ of codimension $c_Z$.

### 3.2 Coordinate Actions and Dimension of $T_0/W_{\mathrm{fix}}$

Write $A = H^0(Z, N_{Z/\mathbb{P}^N})$, $E = \bigoplus_{a=1}^c H^0(Z, \mathcal{O}_Z(d_a))$, and $C = H^0(Z, T_{\mathbb{P}^N}|_Z)$. Taking global sections of the normal bundle sequence (with $H^0(N_{Z/X}) = 0$ and $H^1(N_{Z/\mathbb{P}^N}) = 0$) gives
$$0 \longrightarrow A \longrightarrow E \longrightarrow H^1(Z, N_{Z/X}) \longrightarrow 0.$$
Let $P_1 = \bigoplus_{a=1}^c y_a S_{d_a}$ denote the space of raw polynomial variations, with canonical surjection $P_1 \twoheadrightarrow V_1 = R_{(1,0)}$ (whose kernel is spanned by equation redundancies and coordinate actions $\mathfrak{pgl}_{N+1}$). Restriction to $Z$ is defined on raw variations as a map $P_1 \to E$, which is surjective because $H^1(\mathbb{P}^N, I_Z(d_a)) = 0$. Equation-redefinition directions restrict to zero in $E$, while coordinate-action directions $\mathfrak{pgl}_{N+1} = H^0(\mathbb{P}^N, T_{\mathbb{P}^N})$ restrict surjectively onto $C$ (since $Z$ is linearly normal and $H^1(Z, \mathcal{O}_Z) = 0$) and hence map into the image of $C \to A \subset E$. Therefore, the composite $P_1 \to E \to H^1(Z, N_{Z/X})$ vanishes on $\ker(P_1 \twoheadrightarrow V_1)$ and descends to a well-defined surjective obstruction map $\operatorname{obs}_Z \colon V_1 \twoheadrightarrow H^1(Z, N_{Z/X})$ with kernel $T_0$:
$$0 \longrightarrow T_0 \longrightarrow V_1 \xrightarrow{\operatorname{obs}_Z} H^1(Z, N_{Z/X}) \longrightarrow 0,$$
so $V_1 / T_0 \cong H^1(Z, N_{Z/X})$ of dimension $c_Z$, and
$$T_0 / W_{\mathrm{fix}} \cong \operatorname{coker}(C \to A) \cong \ker\bigl(H^1(Z, T_Z) \to H^1(Z, T_{\mathbb{P}^N}|_Z)\bigr).$$

For the five models:
- For the rational surfaces $S_{1,2}, S_{2,2}, V_4$, we have $H^1(Z, T_Z) = 0$, so $\dim(T_0/W_{\mathrm{fix}}) = 0$.
- For the Bordiga surface $S_6 \cong \mathrm{Bl}_{10}(\mathbb{P}^2)$, $h^1(Z, T_Z) = 2 \times 10 - 8 = 12$ (the moduli of 10 points in $\mathbb{P}^2$ up to $\mathrm{PGL}_3$), and $H^1(T_{\mathbb{P}^4}|_Z) = 0$, so the kernel in the preceding isomorphism is all of $H^1(Z, T_Z)$, giving $\dim(T_0/W_{\mathrm{fix}}) = 12$.
- For the complete-intersection K3 surface $K3_{2,2,2} \subset \mathbb{P}^5$, $h^1(Z, T_Z) = 20$. The map $H^1(Z, T_Z) \to H^1(Z, T_{\mathbb{P}^5}|_Z)$ is the polarization obstruction map onto a one-dimensional space, giving $\dim(T_0/W_{\mathrm{fix}}) = 20 - 1 = 19$, which matches the dimension of the polarized K3 deformation space.

---

## 4. Conormal–Cayley Quotients and Finite-Module DVR Lifting

### 4.1 The Conormal–Cayley Product Quotient

In the Konno–Nagel–Terasoma Cayley Jacobian ring $R = S[y_1, \dots, y_c]/J$, where $J = (\partial_{x_i} H, F_a)_{i,a}$ and $H = \sum_{a=1}^c y_a F_a$, the degree-$(1,0)$ space is $V_1 = R_{(1,0)}$. The raw polynomial variations are $P_1 = \bigoplus_{a=1}^c y_a S_{d_a} \twoheadrightarrow V_1$. The fixed tangent subspace is
$$W_{\mathrm{fix}} = \operatorname{im}\left(\bigoplus_{a=1}^c y_a (I_Z)_{d_a} \longrightarrow R_{(1,0)}\right) = \operatorname{im}(I_Z S[y])_{(1,0)} \subset V_1.$$

**Lemma 4.1 (Degree Generation).**
*If every minimal generator of $I_Z$ has degree $e \le \min_a d_a$, then*
$$W_{\mathrm{fix}} V_1 = \operatorname{im}(I_Z S[y])_{(2,0)} \subset R_{(2,0)}.$$

*Proof.* For any generator $g \in I_Z$ of degree $e \le \min_a d_a$, surjectivity of polynomial multiplication $S_{d_a - e} \times S_{d_b} \to S_{d_a + d_b - e}$ gives
$$y_a y_b g S_{d_a + d_b - e} = (y_a g S_{d_a - e})(y_b S_{d_b})$$
as vector spans. Summing over all pairs $(a, b)$ and all generators proves the claim.

By characteristic-zero Hodge polarization, the IVHS pairing satisfies $\langle u \alpha, v \rangle = -\langle \alpha, uv \rangle$ for $u, v \in R_{(1,0)}$ and $\alpha \in H^{2,2}_{\mathrm{prim}}(X)$. Perfect pairing between $H^{1,3}(X)$ and $H^{3,1}(X)$ identifies the common annihilator $K_{W_{\mathrm{fix}}} = \{\beta \in H^{2,2}_{\mathrm{prim}}(X) : W_{\mathrm{fix}} \cdot \beta = 0\}$ with $(R_{(2,0)} / W_{\mathrm{fix}} V_1)^\vee \cong Q_Z(2,0)^\vee$.

### 4.2 Structural Integral Models and Finite-Module DVR Lifting over $\mathbb{Z}_{(10009)}$

To transfer rank certificates from the prime $p = 10009$ to characteristic zero, we first construct exact integral models over the discrete valuation ring $D = \mathbb{Z}_{(10009)}$. In the verifier (`model()` and `witness()`), each of the five structural surfaces $Z_D \subset \mathbb{P}^s_D \subset \mathbb{P}^N_D$ is defined by explicit integral equations (maximal minors of integral linear matrices for $S_{1,2}, S_{2,2}, S_6$; the $2 \times 2$ minors of the standard symmetric $3 \times 3$ matrix of linear forms for $V_4$; and three explicit integral quadrics for $K3_{2,2,2}$), and each fourfold $X_D \subset \mathbb{P}^N_D$ is defined by exact integral linear combinations $F_a = \sum_j m_{aj} g_j \in I_{Z,D}$ of the structural generators $g_j$ of $I_{Z,D}$ (including the ambient linear forms $x_s, \dots, x_N$). Over the special fiber $\mathbb{F}_p$, `certify()` and `case()` verify that $Z_{\mathbb{F}_p}$ is smooth of the expected codimension with ACM depth-3 free resolution and that $X_{\mathbb{F}_p}$ is a smooth complete intersection of codimension $c$. For $V_4$, the defining $2 \times 2$ minors of the standard symmetric $3 \times 3$ matrix of linear forms cut out the kernel of $D[x_0,\dots,x_5] \twoheadrightarrow D[u,v,w]^{(2)} = \bigoplus_{m \ge 0} D[u,v,w]_{2m}$; each graded piece of this second Veronese subring is free over $D$, and its $\operatorname{Proj}$ is $\mathbb{P}^2_D$ embedded by $\mathcal{O}(2)$, which is directly flat and smooth over $D$. For $S_{1,2}, S_{2,2}, S_6$ and $K3_{2,2,2}$ (as well as each fourfold $X_D$), the special-fiber height conditions ensure that the defining Hilbert–Burch, Eagon–Northcott, and Koszul resolutions remain exact over $D$, making $Z_D \to \operatorname{Spec} D$ and $X_D \to \operatorname{Spec} D$ flat with $Z_D \subset X_D$. By properness and openness of smoothness over $D$, smoothness of the special fibers implies smoothness of the generic fibers $Z_{\mathbb{Q}} \subset X_{\mathbb{Q}}$, supplying the characteristic-zero geometric pair $(Z_{\mathbb{C}} \subset X_{\mathbb{C}})$.

To lift the IVHS rank without assuming integral Cayley-ring duality or base change for $T_0$, let $P_{2,D} = \bigoplus_{a \le b} y_a y_b S_{d_a+d_b,D}$ be the free $D$-module of raw degree-$(2,0)$ polynomials, and let $J_D = (\partial_{x_i} H, F_a)_{i,a} \subset S_D[y]$ be the integral Cayley Jacobian ideal. Define the finitely presented $D$-module
$$M_D = (Q_Z)_{(2,0),D} = \frac{P_{2,D}}{(J_D + I_{Z,D} S_D[y])_{(2,0)}}$$
(equivalently, $R_{(2,0),D} / \operatorname{im}(I_{Z,D} S_D[y])_{(2,0)}$), which is directly computed modulo $p$ via `std(J + I)`.

By the structure theorem for finitely generated modules over a discrete valuation ring,
$$M_D \cong D^r \oplus \bigoplus_{i} D/(p^{k_i}).$$
Its generic rank is $\dim_{\mathbb{Q}} (M_D \otimes \mathbb{Q}) = r$, while its special-fiber dimension is $\dim_{\mathbb{F}_p} (M_D \otimes \mathbb{F}_p) = r + \#\{i\}$.
The characteristic-zero geometric cycle $\eta_Z$ on the smooth generic fiber gives $\dim_{\mathbb{Q}} (M_D \otimes \mathbb{Q}) \ge 1$ whenever $\eta_Z^2 > 0$. The modular certificate over $\mathbb{F}_{10009}$ evaluates $\dim_{\mathbb{F}_p} (M_D \otimes \mathbb{F}_p) = 1$. Therefore:
$$1 \le \dim_{\mathbb{Q}}(M_D \otimes \mathbb{Q}) \le \dim_{\mathbb{F}_p}(M_D \otimes \mathbb{F}_p) = 1,$$
which forces $r = 1$ and no torsion summands: **$M_D \cong D$ is a free rank-$1$ module over $D$**.

Choosing a generator $\lambda \in M_D^\vee$, its reduction modulo $p$ is a non-zero multiple of the computed quotient functional. Evaluating
$$B_\lambda(G, H) = \lambda(GH)$$
on the free $D$-module of raw degree-$(1,0)$ polynomial representatives $P_{1,D} = \bigoplus_a y_a S_{d_a,D}$ yields an integral matrix. Modulo $p$, this matrix agrees with the certified modular matrix up to a non-zero scalar. Hence any non-zero certified $c_Z \times c_Z$ minor lifts to a non-zero minor over $\mathbb{Q}$, proving $\operatorname{rk}(B_{\eta_Z}) \ge c_Z$.

For any smooth surface $Z \subset X$ satisfying our model vanishings $H^0(N_{Z/X}) = 0$, $H^1(\mathcal{O}_Z(d_a)) = 0$, $H^1(N_{Z/\mathbb{P}^N}) = 0$, and $H^1(\mathbb{P}^N, I_Z(d_a)) = 0$, §3.2 shows that the obstruction sequence $0 \to T_0 \to V_1 \xrightarrow{\operatorname{obs}_Z} H^1(N_{Z/X}) \to 0$ is exact, so $\operatorname{codim}(T_0 \subset V_1) = c_Z$. Because the Hodge class $\eta_Z$ remains of type $(2,2)$ along the entire incidence germ $(B_Z, 0)$, $B_{\eta_Z}$ must annihilate $T_0$, which supplies the reverse bound $\operatorname{rk}(B_{\eta_Z}) \le \operatorname{codim}(T_0 \subset V_1) = c_Z$. Together, these inequalities force
$$\operatorname{rk}(B_{\eta_Z}) = c_Z$$
unconditionally in characteristic zero.

### 4.3 Summary of the 23 Rank-1 Families

Across all six Calabi–Yau complete-intersection fourfold types of codimension $c \ge 2$, this DVR lifting mechanism establishes the rational Hodge Conjecture for twenty-three rank-one families, detailed in Table 4.1.

**Table 4.1: Twenty-three Certified Non-Pfaffian Rank-1 Hodge-Locus Families on CY4 Complete Intersections**
| Surface $Z$ | Fourfold $X$ | Seed | $h^{3,1}$ | $\dim \mathcal{H}_Z$ | $\dim W_{\mathrm{fix}}$ | $\dim T_0$ | $\dim(T_0/W_{\mathrm{fix}})$ | $Z^2$ | $\eta_Z^2$ | $c_Z$ | BKU gap | minor $\neq 0$ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $S_{1,2}$ | $X(2, 2, 2, 2, 2)$ | 331050 | 151 | 43 | 134 | 134 | 0 | 19 | 599/32 | 17 | 135 | 760 |
| $S_{2,2}$ | $X(2, 2, 2, 2, 2)$ | 331051 | 151 | 53 | 129 | 129 | 0 | 24 | 47/2 | 22 | 130 | 1646 |
| $V_4$ | $X(2, 2, 2, 2, 2)$ | 331052 | 151 | 51 | 127 | 127 | 0 | 26 | 51/2 | 24 | 128 | 7505 |
| $K3$ | $X(2, 2, 2, 2, 2)$ | 331304 | 151 | 78 | 120 | 139 | 19 | 16 | 14 | 12 | 140 | 5835 |
| $S_{1,2}$ | $X(2, 2, 2, 3)$ | 331040 | 183 | 38 | 163 | 163 | 0 | 22 | 173/8 | 20 | 164 | 8264 |
| $S_{2,2}$ | $X(2, 2, 2, 3)$ | 331041 | 183 | 47 | 157 | 157 | 0 | 28 | 82/3 | 26 | 158 | 9896 |
| $V_4$ | $X(2, 2, 2, 3)$ | 331042 | 183 | 45 | 155 | 155 | 0 | 30 | 88/3 | 28 | 156 | 3990 |
| $S_{1,2}$ | $X(2, 2, 4)$ | 331020 | 263 | 33 | 237 | 237 | 0 | 28 | 439/16 | 26 | 238 | 2422 |
| $S_{2,2}$ | $X(2, 2, 4)$ | 331021 | 263 | 41 | 229 | 229 | 0 | 36 | 35 | 34 | 230 | 3490 |
| $V_4$ | $X(2, 2, 4)$ | 331022 | 263 | 39 | 227 | 227 | 0 | 38 | 37 | 36 | 228 | 3985 |
| $K3$ | $X(2, 2, 4)$ | 331302 | 263 | 66 | 208 | 227 | 19 | 40 | 36 | 36 | 228 | 3485 |
| $S_{1,2}$ | $X(2, 3, 3)$ | 331030 | 192 | 33 | 169 | 169 | 0 | 25 | 49/2 | 23 | 170 | 3570 |
| $S_{2,2}$ | $X(2, 3, 3)$ | 331031 | 192 | 41 | 162 | 162 | 0 | 32 | 280/9 | 30 | 163 | 3476 |
| $V_4$ | $X(2, 3, 3)$ | 331032 | 192 | 39 | 160 | 160 | 0 | 34 | 298/9 | 32 | 161 | 4791 |
| $K3$ | $X(2, 3, 3)$ | 331303 | 192 | 66 | 145 | 164 | 19 | 32 | 256/9 | 28 | 165 | 3622 |
| $S_{1,2}$ | $X(2, 5)$ | 331000 | 356 | 28 | 321 | 321 | 0 | 37 | 361/10 | 35 | 322 | 1813 |
| $S_{2,2}$ | $X(2, 5)$ | 331001 | 356 | 35 | 310 | 310 | 0 | 48 | 232/5 | 46 | 311 | 4595 |
| $V_4$ | $X(2, 5)$ | 331002 | 356 | 33 | 308 | 308 | 0 | 50 | 242/5 | 48 | 309 | 7386 |
| $S_{1,2}$ | $X(3, 4)$ | 331010 | 237 | 28 | 208 | 208 | 0 | 31 | 121/4 | 29 | 209 | 8478 |
| $S_{2,2}$ | $X(3, 4)$ | 331011 | 237 | 35 | 199 | 199 | 0 | 40 | 116/3 | 38 | 200 | 2756 |
| $V_4$ | $X(3, 4)$ | 331012 | 237 | 33 | 197 | 197 | 0 | 42 | 122/3 | 40 | 198 | 7065 |
| $S_6$ | $X(3, 4)$ | 331101 | 237 | 46 | 187 | 199 | 12 | 40 | 37 | 38 | 200 | 835 |
| $K3$ | $X(3, 4)$ | 331301 | 237 | 60 | 174 | 193 | 19 | 48 | 128/3 | 44 | 194 | 4979 |

## 5. Bordiga Existence Dichotomy and Rank-2 Relative Liaison on $X_{2,3,3}$

### 5.1 The Bordiga Existence Dichotomy

Let $S_6 \subset \mathbb{P}^4$ be a standard Bordiga surface, cut out by four cubics $G_0, G_1, G_2, G_3$. In $X_{d_1, \dots, d_c}$, whenever there is a quadric equation $F_a = 0$ ($d_a = 2$), containment $S_6 \subset V(F_a)$ forces $F_a|_{\mathbb{P}^4} \in (I_{S_6})_2 = 0$. Hence $F_a$ must vanish identically on $\mathbb{P}^4$: the linear space $L = \mathbb{P}^4$ is contained in the quadric hypersurface $Q_a = V(F_a)$.

Let $q$ denote the number of quadric equations, and let $c = N - 4$ be the codimension of $L = \mathbb{P}^4$ in $\mathbb{P}^N$. The normal Jacobian matrix of the quadrics along $L$ is a $q \times c$ matrix of linear forms on $L \cong \mathbb{P}^4$. By determinantal height bounds (the Thom–Porteous–Eagon–Northcott theorem), the height of the ideal $I_q$ of maximal $q \times q$ minors satisfies
$$\operatorname{ht}(I_q) \le c - q + 1.$$
Consequently, the projective degeneracy locus of this quadric normal Jacobian in $L = \mathbb{P}^4$ has dimension
$$\dim V(I_q) \ge 4 - (c - q + 1) = 3 - c + q.$$
We evaluate this dimension across the Calabi–Yau complete-intersection types with quadrics:
- For $(2,5) \subset \mathbb{P}^6$: $q = 1, c = 2$, so $\dim V(I_q) \ge 3 - 2 + 1 = 2$. Intersecting with the remaining degree-5 equation leaves a degeneracy locus of dimension $\ge 2 - 1 = 1 \ge 1$.
- For $(2,2,4) \subset \mathbb{P}^7$: $q = 2, c = 3$, so $\dim V(I_q) \ge 3 - 3 + 2 = 2$. Intersecting with the remaining degree-4 equation leaves dimension $\ge 2 - 1 = 1$.
- For $(2,2,2,3) \subset \mathbb{P}^8$: $q = 3, c = 4$, so $\dim V(I_q) \ge 3 - 4 + 3 = 2$. Intersecting with the remaining cubic equation leaves dimension $\ge 2 - 1 = 1$.
- For $(2,2,2,2,2) \subset \mathbb{P}^9$: $q = 5, c = 5$, so the quadric normal Jacobian is a square $5 \times 5$ matrix with $\operatorname{ht}(I_5) \le 1$, yielding a degeneracy locus of dimension $\ge 4 - 1 = 3 \ge 1$.

In all four cases, linear dependence among the quadric normal derivatives on $L$ forces the full complete-intersection Jacobian of $X$ to drop rank on a non-empty locus of dimension at least 1, ruling out smooth fourfolds. Thus, no smooth Calabi–Yau complete-intersection fourfold of type $(2,5)$, $(2,2,4)$, $(2,2,2,3)$, or $(2,2,2,2,2)$ contains a standard Bordiga surface.

### 5.2 Relative Hilbert–Burch Liaison on $X_{2,3,3}$

On $X_{2,3,3} \subset \mathbb{P}^7$, there is a single quadric ($q = 1, c = 3$). Because $Q_0 = V(F_0) \subset \mathbb{P}^7$ contains the 4-plane $L = \mathbb{P}^4$ (a 5-dimensional totally isotropic subspace in $\mathbb{C}^8$), we have $\operatorname{rk}(F_0) \le 2(8 - 5) = 6$. Conversely, the normal Jacobian of $F_0$ along $L$ consists of the three linear forms $\ell_j = \partial_{x_{4+j}} F_0|_L$ ($j = 1, 2, 3$); for $X_{2,3,3}$ to be smooth, $V(\ell_1, \ell_2, \ell_3) \cap V(f_1, f_2)$ must be empty in $L = \mathbb{P}^4$, which forces $\operatorname{ht}(\ell_1, \ell_2, \ell_3) = 3$, i.e., linear independence of $\ell_1, \ell_2, \ell_3$ and hence $\operatorname{rk}(F_0) \ge 6$. Thus $\operatorname{rk}(F_0) = 6$ universally for every smooth $X_{2,3,3}$ containing $S_6 \subset \mathbb{P}^4$, with ruling $L = \mathbb{P}^4$ missing the vertex $V(\ell_1, \ell_2, \ell_3) \cap L \cong \mathbb{P}^1$ along $Y$. The complete intersection of the two cubics on $\mathbb{P}^4$ defines a degree-9 surface
$$Y = \mathbb{P}^4 \cap V(F_1, F_2) = S_6 \cup R_3,$$
where $R_3$ is a residual degree-3 surface.

At the certified witness (seed 331102), `witness()` and `linkage()` construct $F_0, F_1, F_2$ as exact integral linear combinations of $(x_5, x_6, x_7)$ and the four signed $3 \times 3$ minors of the integral $3 \times 4$ linear matrix $A$ defining $S_{6,D} \subset \mathbb{P}^4_D$. Restricting $F_1, F_2$ to $L = \mathbb{P}^4$ expresses $(f_1, f_2)$ as the first two rows of an integral $4 \times 4$ matrix $U$ applied to the signed minors of $A$, with $\det U \equiv 5543 \pmod{10009} \neq 0$, so $U \in \mathrm{GL}_4(D)$ over $D = \mathbb{Z}_{(10009)}$. Setting $\widetilde{A} = A \operatorname{adj}(U)$, the verifier confirms the exact integral identity that the first two signed $3 \times 3$ minors of $\widetilde{A}$ equal $(\det U)^2 (f_1, f_2)$ over $\mathbb{Z}$. Let $I_{R_3,D}$ be the ideal generated by the three $2 \times 2$ minors of the complementary $3 \times 2$ submatrix (columns 3 and 4 of $\widetilde{A}$). Over the special fiber $\mathbb{F}_p$, `linkage()` verifies that $I_{Y,\mathbb{F}_p} = (f_1, f_2)$ and $I_{R_3,\mathbb{F}_p}$ both have height $2$ (affine cone dimension $3$), $R_{3,\mathbb{F}_p}$ is smooth with Hilbert numerator $(1, 2)$, $I_{Y,\mathbb{F}_p} = I_{S_6,\mathbb{F}_p} \cap I_{R_3,\mathbb{F}_p}$, and $(I_{Y,\mathbb{F}_p} : I_{S_6,\mathbb{F}_p}) = I_{R_3,\mathbb{F}_p}$. Because height $2$ on the special fiber implies exactness of the relative Koszul resolution for $Y_D$ and the relative Hilbert–Burch resolution for $R_{3,D}$ over $D$, both $Y_D$ and $R_{3,D}$ are flat over $D$, and the linkage identity $I_{Y,D} = I_{S_6,D} \cap I_{R_3,D}$ holds over $D$. By properness and openness of smoothness over $D$, smoothness of $R_{3,\mathbb{F}_p}$ implies that the generic fiber $R_{3,\mathbb{Q}}$ is a smooth cubic scroll $R_3 \cong S_{1,2}$—and hence $R_3$ remains a smooth cubic scroll on a Zariski-open neighborhood of the witness in the incidence space.

### 5.3 Artinian CI Ruling Quotient and Block-Diagonal Decomposition

The ruling tangent allows arbitrary cubic variations:
$$W_Y = \operatorname{im}\bigl(y_0(I_L)_2 + y_1 S_3 + y_2 S_3\bigr) \subset R_{(1,0)}.$$
The ruling quotient is
$$R_{(2,0)} / W_Y V_1 \cong (R / (I_L, y_1, y_2))_{(2,0)} \cong y_0^2 \bigl(k[x_0, \dots, x_4] / (\ell_1, \ell_2, \ell_3, f_1, f_2)\bigr)_4.$$
Because the vertex misses $Y$, the quotient ring is an Artinian complete intersection of degrees $(1,1,1,3,3)$ with socle degree 4. Eliminating the three linear forms leaves an Artinian complete intersection in two variables with palindromic Hilbert function $(1, 2, 3, 2, 1)$. Its degree-2 multiplication pairing has rank 3.

To control the primitive Hodge space, note that in the ambient ring the fixed-tangent ideal in degree $(2,0)$ is generated by $I_{L,D} S_D[y]$ (since $I_{L,D} = (x_5, x_6, x_7)$ is generated in degree $1 \le \min_a d_a$) together with $y_1 I_{S_6,D} + y_2 I_{S_6,D}$ (since $(I_{S_6,D})_2 = 0$). Form the finitely presented $D$-module
$$M_{\mathrm{fix},D} = \frac{P_{2,D}}{\bigl(J_D + I_{L,D} S_D[y] + (y_1 I_{S_6,D} + y_2 I_{S_6,D}) S_D[y]\bigr)_{(2,0)}},$$
which is defined directly on raw polynomial generators together with $J_D$ (equivalently, after setting $x_5 = x_6 = x_7 = 0$ in the restricted ring $D[x_0,\dots,x_4][y_0,y_1,y_2]$, computed modulo $p$ via `std(J + y1*I + y2*I)` in the verifier) and therefore base-changes cleanly to both $\mathbb{C}$ and $\mathbb{F}_p$. By exact computation over $\mathbb{F}_p$, $\dim_{\mathbb{F}_p}(M_{\mathrm{fix},D} \otimes \mathbb{F}_p) = 2$. Semicontinuity over $D$ bounds the characteristic-zero annihilator:
$$\dim K_{T_0} \le \dim_{\mathbb{C}}(M_{\mathrm{fix},D} \otimes \mathbb{C}) \le \dim_{\mathbb{F}_p}(M_{\mathrm{fix},D} \otimes \mathbb{F}_p) = 2.$$
Because the two relative cycles $\eta_Y$ and $\eta_{R_3}$ satisfy $T_0 \cdot \eta_Y = T_0 \cdot \eta_{R_3} = 0$, both classes lie in $K_{T_0}$, proving $\dim K_{T_0} = 2$ and $K_{T_0} = \mathbb{C} \eta_Y \oplus \mathbb{C} \eta_{R_3}$.

Lifting the ruling functional line (rank 3) and the residual scroll functional line from $Q_{R_3}(2,0)$ (rank 23) separately over $D$ gives a stacked rank of 26 on $V_1$. On the 26-dimensional quotient space $U = V_1 / T_0$, the two functional forms $B_Y$ and $B_{R_3}$ satisfy $\operatorname{rk}(B_Y) = 3$ and $\operatorname{rk}(B_{R_3}) = 23$. Since their common radical on $U$ is trivial,
$$U = \operatorname{rad}(B_{R_3}) \oplus \operatorname{rad}(B_Y).$$
Symmetry forces the off-diagonal blocks to vanish identically, making the forms simultaneously block diagonal. Consequently, every non-trivial linear combination $a B_Y + b B_{R_3}$ with $a, b \neq 0$ has rank exactly 26. Since $\eta_{S_6} = \eta_Y - \eta_{R_3}$, its IVHS pairing has rank 26, proving that $(\mathrm{NL}(\eta_{S_6}), 0)$ has codimension 26.

Away from the quadric vertex, the normal bundle sequence of $L = \mathbb{P}^4$ in $Q_0$ gives $c_2(N_{L/Q_0}) = H^2$, which yields $Y^2 = 9$ and $S_6 \cdot Y = 6$. The resulting primitive intersection Gram matrix on the rational primitive span $\mathbb{Q}\eta_{S_6} \oplus \mathbb{Q}\eta_Y$ is
$$\begin{pmatrix} \eta_{S_6}^2 & \eta_{S_6} \cdot \eta_Y \\ \eta_{S_6} \cdot \eta_Y & \eta_Y^2 \end{pmatrix} = \begin{pmatrix} 26 & 3 \\ 3 & 9/2 \end{pmatrix}, \qquad \det = 108 > 0.$$
This establishes Theorem C.

---

## 6. Noncoincidence with `hc_221` Pfaffian Loci and Very General Hodge Conjecture

### 6.1 Noncoincidence via Codimension, Generic Rank, and Square-Classes

We compare the 24 certified non-Pfaffian components with all 29 labelled weighted Pfaffian components from `hodge_conjecture_221/v1` [6].
1. **Codimension Distinction (21 cases):** In 21 of the comparisons, the codimension $c_Z$ differs from the Pfaffian codimension $\operatorname{codim} W_{\mathrm{Pf}}$.
2. **Generic Rank Distinction (1 case):** On $X_{2,3,3}$, the Bordiga locus has codimension 26, which matches the codimension of the Pfaffian locus of twice-weights $(1^6)$ at $d_1 = 3$. However, the Bordiga locus has generic primitive Hodge rank 2 (generated by $\eta_{S_6}$ and $\eta_Y$), whereas the Pfaffian locus has generic primitive rank 1. In fact, the Bordiga locus sits as a codimension-23 sublocus inside the codimension-3 rank-6 quadric Pfaffian locus.
3. **Rational Square-Class Noncoincidence (2 cases):** In the two remaining equal-codimension rank-one cases:
   - For $S_{1,2}$ on $X_{2,2,2,3}$, $\operatorname{codim} = 20$, matching the Pfaffian locus of twice-weights $(1^3, 3)$ at $d_1 = 3$. The ratio of their primitive norms is:
     $$\frac{\eta_{S_{1,2}}^2}{\eta_{\mathrm{Pf}}^2} = \frac{173/8}{64/3} = \frac{519}{512} = \frac{3 \times 173}{2^9} \notin (\mathbb{Q}^\times)^2.$$
   - For $S_{1,2}$ on $X_{2,2,4}$, $\operatorname{codim} = 26$, matching the Pfaffian locus of twice-weights $(1^3, 5)$ at $d_1 = 4$. The ratio of their primitive norms is:
     $$\frac{\eta_{S_{1,2}}^2}{\eta_{\mathrm{Pf}}^2} = \frac{439/16}{27} = \frac{439}{432} = \frac{439}{2^4 \times 3^3} \notin (\mathbb{Q}^\times)^2.$$
   Because the ratio of primitive norms is not a rational square, the one-dimensional rational Hodge lines cannot coincide under any rational rescaling.

### 6.2 Semiregularity, Regularity of Hodge Germs, and Very General Hodge Conjecture

For each certified surface locus $(Z_0 \subset X_0)$, §3.2 provides the exact obstruction sequence
$$0 \longrightarrow T_0 \longrightarrow V_1 \xrightarrow{\operatorname{obs}_Z} H^1(N_{Z_0/X_0}) \longrightarrow 0.$$
Bloch's semiregularity map [7] $\pi \colon H^1(N_{Z_0/X_0}) \to H^{1,3}(X_0)$ fits into the commutative compatibility diagram
$$\mu_{\eta_Z} = \pi \circ \operatorname{obs}_Z,$$
where $\mu_{\eta_Z} \colon V_1 \to H^{1,3}(X_0)$ is the infinitesimal variation of the Hodge class (which vanishes on $T_0$). Because $\operatorname{obs}_Z$ is surjective and $\operatorname{rk}(\mu_{\eta_Z}) = \operatorname{rk}(B_{\eta_Z}) = c_Z = \dim H^1(N_{Z_0/X_0})$, the semiregularity map $\pi$ is injective.

By §3.1, the quotiented incidence germ maps by an immersion into $(\operatorname{Def}(X_0), 0)$, defining a smooth image germ $(B_Z, 0)$ of dimension $\dim \operatorname{Def}(X_0) - c_Z$. Because the Hodge class $\eta_Z$ remains of Hodge type $(2,2)$ along $B_Z$, we have an inclusion of analytic germs $(B_Z, 0) \subset (\mathrm{NL}(\eta_Z), 0)$. On Zariski tangent spaces, $T_0(\mathrm{NL}(\eta_Z)) = \ker(B_{\eta_Z}) = T_0(B_Z)$, which has codimension $c_Z$. Therefore:
$$\dim B_Z \le \dim \mathcal{O}_{\mathrm{NL},0} \le \operatorname{edim} \mathcal{O}_{\mathrm{NL},0} = \dim T_0(B_Z) = \dim B_Z.$$
This equality of dimension and embedding dimension proves that the local ring $\mathcal{O}_{\mathrm{NL},0}$ is regular, and that $(\mathrm{NL}(\eta_Z), 0) = (B_Z, 0)$ scheme-theoretically.

To deduce the Hodge Conjecture for very general members, let $B$ denote the selected irreducible incidence-image component (of codimension $c_Z > 0$ in the fourfold parameter space) containing the witness, and pass to a smooth marked cover (or étale/analytic neighborhood) $\widetilde{B} \to B$ carrying the universal family of surfaces (and, for Bordiga on $X_{2,3,3}$, the linked scroll and ruling). Any additional rational Hodge class $\alpha \in \operatorname{Hdg}^2_{\mathrm{prim}}(X, \mathbb{Q})$ that persists over a dominating locus of $\widetilde{B}$ remains Hodge along the germ $(B_Z, 0)$, so it must satisfy $T_0 \cdot \alpha = 0$ and therefore lie in the common annihilator $K_{T_0}$. In the 23 rank-one families, $\dim K_{T_0} = 1$, so $\alpha$ is a rational multiple of $\eta_Z$. In the Bordiga family, $\dim K_{T_0} = 2$, so $\alpha \in \mathbb{Q} \eta_{S_6} \oplus \mathbb{Q} \eta_Y$. By Cattani–Deligne–Kaplan [8], the locus of points in $\widetilde{B}$ carrying any additional rational Hodge class not persisting across all of $\widetilde{B}$ is a countable union of proper algebraic subvarieties. Thus, for very general $X \in B$, the primitive Hodge space is exactly spanned by the certified algebraic cycle classes. Since $H^2(X, \mathbb{Q}) = \mathbb{Q} H$ and $H^6(X, \mathbb{Q}) = \mathbb{Q} H^3$, the rational Hodge Conjecture holds in all degrees for very general members of all 24 components.

---

## References

[1] W. V. D. Hodge, The topological invariants of algebraic varieties, *Proc. Int. Congr. Math.* **1** (1950), 181–192.

[2] K. Konno, On the variational Torelli problem for complete intersections, *Compositio Math.* **78** (1991), 271–296.

[3] T. Terasoma, Infinitesimal variation of Hodge structures and the weak global Torelli theorem for complete intersections, *Ann. of Math. (2)* **132** (1990), 213–235.

[4] J. Nagel, The Abel–Jacobi map for complete intersections, *Indag. Math. (N.S.)* **8** (1997), 95–113.

[5] Research Station Repository, *Weighted Pfaffian Complete-Intersection Fourfolds: Polarization-Only Variational Hodge Conjecture, Fivefold Bloch Semiregularity, and Bounded-Codimension Atypical Hodge Loci*, Track 27 Paper, `papers/ci_pfaffian_vhc/paper.md` (2026).

[6] Research Station Repository, *Pfaffian Hodge loci and Cayley Jacobian pairings*, Benchmark dataset `hodge_conjecture_221/v1` (2026).

[7] S. Bloch, Semi-regularity and de Rham cohomology, *Invent. Math.* **17** (1972), 51–66.

[8] E. Cattani, P. Deligne, and A. Kaplan, On the locus of Hodge classes, *J. Amer. Math. Soc.* **8** (1995), 483–506.

[9] G. Baldi, B. Klingler, and E. Ullmo, On the distribution of the Hodge locus, *Invent. Math.* **235** (2024), 441–487.

[10] A. Beauville, Le groupe de monodromie des familles universelles d'hypersurfaces et d'intersections complètes, in *Complex Analysis and Algebraic Geometry* (Göttingen, 1985), Lecture Notes in Math. **1194**, Springer, 1986, pp. 8–18.
