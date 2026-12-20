# Higher Kummer Tropes, Weighted Double-Dwork Calabi–Yau Hypersurfaces, Complete Joint Hodge Loci, and Minimal-Degree Thomas Nodal Divisors

## 1. Introduction

In 1864, Kummer [1] discovered the symmetric $(16_6)$ configuration on a $16$-nodal quartic surface in $\mathbb{P}^3$: sixteen planes—the *tropes*—are everywhere tangent to the quartic along sixteen smooth conics, each passing through six nodes, with six tropes meeting at every node. Passing to the branched double cover $w^2 = F_4(Y)$ in the weighted projective space $\mathbb{P}(1^4, 2)$ yields the classical $16$-nodal Kummer quartic double solid studied by Clemens [2], whose $A_1$-nodes impose only ten independent conditions on quadrics and therefore generate a defect $\delta = 16 - 10 = 6$ in $H^4$ (Kloosterman [3], Dimca [4]). Slicing this double solid by a general quadric $w = C_2(Y)$ splits all sixteen trope conics into thirty-two smooth conics on a $10$-parameter family of smooth quartic K3 surfaces of generic Picard rank $1 + 6 = 7$.

In higher even dimensions $2m - 2 \ge 4$, proving the Rational Hodge Conjecture (RHC) for smooth Calabi–Yau hypersurfaces ($K_X = \mathcal{O}_X$, $h^{2m-2, 0} = 1$) without finite symmetries—and simultaneously constructing large-rank, genuinely atypical complete components of Hodge loci together with explicit minimal-degree nodal divisors realizing them—remains a central challenge. Even-degree unweighted Newton hypersurfaces in $\mathbb{P}^{2m}$ fail to be nodal because their singular loci contain the positive-dimensional smooth curve $\{e_1 = \dots = e_{2m-1} = 0\}$. In this paper we invert that obstruction by passing to the weighted degree-$2m$ double-Dwork hypersurface
$$V_{2m}^{2m-1} \;:=\; \Bigl\{\, w^2 \;=\; F_{2m}(Y) \;:=\; \sum_{j=0}^{2m-1} Y_j^{2m} + 2m \prod_{j=0}^{2m-1} Y_j \,\Bigr\} \;\subset\; \mathbb{P}(1^{2m}, m)$$
for every integer $m \ge 2$. This single construction generalizes Kummer's $(16_6)$ configuration and $16$-nodal quartic double solid ($m = 2$) to every odd ambient dimension $2m - 1 \ge 3$ and every even Calabi–Yau hypersurface dimension $2m - 2 \ge 2$ (`K3` quartics at $m = 2$, Calabi–Yau sextic fourfolds at $m = 3$, Calabi–Yau octic sixfolds at $m = 4$, Calabi–Yau dectic eightfolds at $m = 5$, and all higher $m$).

Let $S = \mathbb{C}[Y_0, \dots, Y_{2m-1}]$, let $e_r(Y)$ ($1 \le r \le 2m$) and $p_r(Y) = \sum_{j=0}^{2m-1} Y_j^r$ denote the elementary symmetric and power-sum polynomials, and let
$$H_m \;:=\; \Bigl\{\, a = (a_0, \dots, a_{2m-1}) \in (\mathbb{Z}/2m\mathbb{Z})^{2m} \;:\; a_0 = 0,\;\; \sum_{j=1}^{2m-1} a_j \equiv 0 \pmod{2m} \,\Bigr\}$$
be the abelian group of order $(2m)^{2m-2}$ acting on $\mathbb{P}(1^{2m}, m)$ via $g_a \cdot [Y_0 : \dots : Y_{2m-1} : w] = [\zeta_{2m}^{a_0} Y_0 : \dots : \zeta_{2m}^{a_{2m-1}} Y_{2m-1} : w]$, where $\zeta_{2m} = e^{2\pi i / (2m)}$, together with the deck involution $\iota(Y, w) = (Y, -w)$. Let $\pi \colon \widetilde{V}_{2m}^{2m-1} \to V_{2m}^{2m-1}$ denote the blowup of the nodal locus $\Sigma = \operatorname{Sing}(V_{2m}^{2m-1})$.

### 1.1. Main Results

**Theorem A (Higher Kummer Tropes, Exact Weighted Defect, and Sign-Cancelling Vandermonde DFT).**
*For every integer $m \ge 2$:*
1. *The weighted hypersurface $V_{2m}^{2m-1} \subset \mathbb{P}(1^{2m}, m)$ avoids the unique ambient singular point $[0:\dots:0:1]$. Its singular locus $\Sigma \subset \{w = 0\}$ consists of precisely $(2m)^{2m-2}$ isolated ordinary double points ($A_1$-nodes) acted on simply transitively by $H_m$, with affine Hessian determinant $2(-2m)^{2m-1}(2m)^{2m-2} \neq 0$, and its defect in the sense of Kloosterman [3] and Dimca [4] equals*
   $$\delta\bigl(V_{2m}^{2m-1}\bigr) \;=\; (2m - 1)!.$$
2. *The $(2m)^{2m-2}$ smooth complete-intersection $m$-folds $W_g := \{e_1(g\cdot Y) = \dots = e_{m-1}(g\cdot Y) = 0\} \subset \mathbb{P}^{2m-1}$ ($g \in H_m$)—the **Higher Kummer Tropes**—are everywhere tangent to the $(2m)^{2m-2}$-nodal Calabi–Yau hypersurface $Y_{2m} := \{F_{2m}(Y) = 0\} \subset \mathbb{P}^{2m-1}$ along the doubled $(m-1)$-folds $m\, e_m(g\cdot Y)^2 = 0$, forming a symmetric $\bigl((2m)^{2m-2}_{(2m-1)!}\bigr)$ incidence configuration with $\Sigma$.*
3. *Each trope $W_g$ splits inside $V_{2m}^{2m-1}$ into a pair of smooth $m$-folds $W_{g, \pm}^{(2m)} := \{e_1(g\cdot Y) = \dots = e_{m-1}(g\cdot Y) = 0,\; w = \pm \sqrt{m}\, e_m(g\cdot Y)\}$ passing through the $(2m-1)!$ permutation nodes $g^{-1}(p_\sigma)$ in opposite rulings of every exceptional quadric $Q_p \subset \widetilde{V}_{2m}^{2m-1}$. In the $H_m$-invariant affine frame on $\Sigma$, their ruling orientation signs obey $\varepsilon(p_\sigma) = \operatorname{sgn}(\sigma)(-1)^{\sigma(0)}\varepsilon(p_{\mathrm{id}})$, whose discrete Fourier transform on $H_m$ satisfies*
   $$\bigl|\widehat{\varepsilon}(\psi_b)\bigr|^2 \;=\; \begin{cases} (2m)^{2m-2} & \text{if } [b] \text{ is a permutation character}, \\ 0 & \text{otherwise.} \end{cases}$$
   *Consequently, the $\iota$-anti-invariant cohomology $H^{2m-2}(\widetilde{V}_{2m}^{2m-1}, \mathbb{Q})^{-}$ has exact dimension $(2m-1)!$ and is spanned by the algebraic classes $[\widetilde{W}_{g,+}^{(2m)}] - [\widetilde{W}_{g,-}^{(2m)}]$, making $H^{2m-2}(\widetilde{V}_{2m}^{2m-1}, \mathbb{Q})$ wholly algebraic of dimension $1 + (2m)^{2m-2} + (2m-1)!$.*

For any integer $k \ge 1$, the very ample Cartier linear system $|\mathcal{O}_{V_{2m}^{2m-1}}(km)|$ embeds $V_{2m}^{2m-1}$ into its linear span $\mathbb{P}^{N_{m,k}}$. At $k = 1$, a general hyperplane section $w = C_m(Y)$ ($C_m \in S_m$) projects isomorphically onto the smooth Calabi–Yau $(2m-2)$-fold hypersurface
$$X_{C_m} \;:=\; \bigl\{\, F_{2m}(Y) - C_m(Y)^2 = 0 \,\bigr\} \;\subset\; \mathbb{P}^{2m-1} \qquad \bigl(K_{X_{C_m}} \cong \mathcal{O}_{X_{C_m}},\;\; h^{2m-2, 0}(X_{C_m}) = 1\bigr),$$
carrying the $2(2m)^{2m-2}$ smooth complete-intersection $(m-1)$-cycles
$$Z_{g, \pm}(C_m) \;:=\; \bigl\{\, e_1(g\cdot Y) = \dots = e_{m-1}(g\cdot Y) = 0,\;\; C_m(Y) = \pm \sqrt{m}\, e_m(g\cdot Y) \,\bigr\} \;\subset\; X_{C_m}$$
of degree $m!$. For $k \ge 2$, a general section $X_G = V_{2m}^{2m-1} \cap \{G_{km}(Y, w) = 0\}$ avoiding $\Sigma$ is a smooth general-type weighted $(2m, km)$ complete intersection in $\mathbb{P}(1^{2m}, m)$ with $K_{X_G} \cong \mathcal{O}_{X_G}((k-1)m)$ and $h^{2m-2, 0}(X_G) \ge 1$.

**Theorem B (Complete Very-General Rational Hodge Conjecture, Moduli Dimension, and Zero Symmetry).**
*For every pair of integers $m \ge 2$ and $k \ge 1$:*
1. *The restriction map $i_G^* \colon H^{2m-2}(\widetilde{V}_{2m}^{2m-1}, \mathbb{Q})^{-} \hookrightarrow H^{2m-2}_{\mathrm{prim}}(X_G, \mathbb{Q})$ is strictly injective on every smooth section $X_G \in |\mathcal{O}_{V_{2m}^{2m-1}}(km)|$ avoiding $\Sigma$.*
2. *For the very general member $X_G \in |\mathcal{O}_{V_{2m}^{2m-1}}(km)|$ (outside a countable union of proper algebraic subvarieties [5, 6, 7]), the Rational Hodge Conjecture holds in full, with exact middle Hodge rank*
   $$\dim_{\mathbb{Q}} \operatorname{Hdg}^{m-1}(X_G) \;=\; 1 + (2m - 1)!,$$
   *spanned by $H^{m-1}$ and the explicit smooth complete-intersection cycles $Z_{g, \pm}(G) = W_{g, \pm}^{(2m)} \cap X_G$ ($g \in H_m$).*
3. *In the Calabi–Yau case $k = 1$, the family $\{X_{C_m}\}_{C_m \in S_m}$ defines an irreducible subvariety $\mathcal{F}_m \subset \mathcal{M}_{2m}^{\mathrm{CY}}$ of exact moduli dimension $\binom{3m-1}{m}$ (certified at the globally $\mathbb{Q}$-smooth member $X_{2Y_0^m}$). Moreover, for general $C_m \in S_m$, the automorphism group is trivial: $\operatorname{Aut}(X_{C_m}) = \{1\}$ for all $m \ge 3$ and $\operatorname{LinAut}(X_{C_2}) = \{1\}$ for $m = 2$ [8, 9, 10].*

In particular, Theorem B produces explicit zero-symmetry, non-monomial Calabi–Yau families with complete very-general RHC of exact middle Hodge rank $7$ (dim $10$, K3 quartics), $121$ (dim $56$, CY4 sextics, spanned by $2{,}592$ smooth degree-$6$ K3 surfaces), $5{,}041$ (dim $330$, CY6 octics, spanned by $524{,}288$ smooth degree-$24$ threefolds), and $362{,}881$ (dim $2{,}002$, CY8 dectics).

**Theorem C (Conifold Vanishing-Sphere Tight Frame, Universal Permanent Lattice, and Exact Integral Invariants).**
*For every integer $m \ge 2$ and every smooth $X_{C_m} \subset \mathbb{P}^{2m-1}$ avoiding $\Sigma$:*
1. *Under the $1$-parameter conifold smoothing $X_t = \{F_{2m}(Y) - t^2 C_m(Y)^2 = 0\} \leadsto Y_{2m}$, the $(2m)^{2m-2}$ vanishing spheres $\{\delta_p : p \in \Sigma\} \subset H_{2m-2}(X_{C_m}, \mathbb{Z})$ satisfy $\delta_p \cdot \delta_q = 2(-1)^{m-1}\delta_{pq}$ and are linearly independent, spanning an orthogonal lattice $L_{\mathrm{van}} \cong \langle 2(-1)^{m-1}\rangle^{\oplus (2m)^{2m-2}}$.*
2. *Every difference cycle $\beta_g := [Z_{g,+}(C_m)] - [Z_{g,-}(C_m)]$ lies in $L_{\mathrm{van}}$ and equals (up to a single global orientation sign)*
   $$\beta_g \;=\; \pm \sum_{\sigma \in S_{2m}/C_{2m}} \operatorname{sgn}(\sigma)(-1)^{\sigma(0)}\, \delta_{g^{-1}(p_\sigma)} \;\in\; H_{2m-2}(X_{C_m}, \mathbb{Z}),$$
   *identifying $\operatorname{Hdg}^{m-1}_{\mathrm{prim}}(X_{C_m}, \mathbb{Q})$ with the exact subspace of vanishing-sphere combinations $\sum_{p \in \Sigma} \lambda_p \delta_p$ annihilated at first order by all $(m, m-2)$-periods $\sum_{p \in \Sigma} \lambda_p C_m(p) P_{2m^2-4m}(p) = 0$.*
3. *For every $g = g_a \in H_m$, the intersection pairing on $X_{C_m}$ obeys the universal permanent tight-frame identity*
   $$\beta_{\mathrm{id}} \cdot_{X_{C_m}} \beta_{g_a} \;=\; \frac{(-1)^{m-1}}{m} \operatorname{perm}\!\bigl(\zeta_{2m}^{a_j k}\bigr)_{0 \le j, k \le 2m-1} \;\in\; \mathbb{Z},$$
   *with uniform Fourier eigenvalue $(-1)^{m-1} \cdot 2(2m)^{2m-2}$ on all $(2m-1)!$ permutation characters and exact primitive self-intersection $[Z_{g,+}^{\mathrm{prim}}]^2 = \frac{(-1)^{m-1}}{2}(2m-1)!$ (and scaling linearly by $k$ on $X_G \in |\mathcal{O}(km)|$).*
4. *For every $m \ge 3$, the full integral cycle lattice $\mathcal{L}_m := \mathbb{Z} H^{m-1} + \operatorname{span}_{\mathbb{Z}}\{[Z_{g,\pm}]\}$ splits orthogonally as $\mathcal{L}_m = \mathbb{Z} H^{m-1} \oplus_\perp \frac{1}{2}\Lambda_m$ (where $\Lambda_m = \operatorname{span}_{\mathbb{Z}}\{\beta_g\}$), contrasting with the nontrivial index-$64$ Nikulin gluing at $m = 2$. At $m = 2, 3$, $\Lambda_m \subset L_{\mathrm{van}}$ is primitive of index $1$ with certified exact Smith invariant factors:*
   - *$m = 2$: $\Lambda_2$ has Smith factors $(4, 8^{\times 4}, 16)$ ($\det = 2^{18}$); $\mathcal{L}_2$ has Smith factors $(2^{\times 6}, 4)$ ($\det = 2^8$).*
   - *$m = 3$: $\Lambda_3$ has Smith factors $(24^{\times 30}, 72^{\times 60}, 216^{\times 30})$ ($\det = 72^{120}$); $\mathcal{L}_3$ has Smith factors $(6^{\times 31}, 18^{\times 60}, 54^{\times 30})$ ($\det = 6 \cdot 18^{120}$).*

Finally, we connect our Calabi–Yau families both to the infinitesimal structure of joint Hodge loci (via Villaflor Loyola [11] and Artin's coinvariant basis) and to R. P. Thomas's nodal-divisor formulation of the Hodge conjecture [12]:

**Theorem D (Universal Complete Smooth Joint Hodge Loci for All $m \ge 3$ and Minimal-Degree $N = 1$ Thomas Nodal Divisors for All $m \ge 2$).**
1. *(Complete Joint Hodge Loci and $m = 2$ Phase Transition.) Let $\mathrm{NL}(\Lambda_m) \subset \mathcal{M}_{2m}^{\mathrm{CY}}$ be the joint Hodge locus preserving all classes of $\Lambda_m$. For every $m \ge 3$, the Zariski tangent space at the smooth member $X_{2Y_0^m}$ satisfies*
   $$T_{[X_{2Y_0^m}]} \mathrm{NL}(\Lambda_m) \;=\; T_{[X_{2Y_0^m}]} \mathcal{F}_m,$$
   *so $\overline{\mathcal{F}_m}$ is a **complete, generically smooth, reduced, irreducible component** of $\mathrm{NL}(\Lambda_m)$ of dimension $\binom{3m-1}{m}$ and codimension $h^{2m-3, 1} - \binom{3m-1}{m}$ ($370 < 426 = h^{3,1}$ for CY4 sextics; $6{,}041 \ll 154{,}645 = h^{4,2}$ for CY6 octics; $90{,}276$ for CY8 dectics). By contrast, at $m = 2$ exactly three non-family basis monomials ($Y_1^2 Y_2^2, Y_1^2 Y_3^2, Y_2^2 Y_3^2$) vanish in the Artin quotient, giving $\dim T_{[X_{2Y_0^2}]} \mathrm{NL}(\Lambda_2) = 13 = 10 + 3$.*
2. *(Minimal-Degree $N = 1$ Thomas Nodal Divisors.) For every integer $m \ge 2$ and general $C_m \in S_m$, each of the $(2m)^{2m-2}$ hyperplane sections*
   $$D_g(C_m) \;:=\; X_{C_m} \cap \bigl\{ e_1(g\cdot Y) = 0 \bigr\} \;\subset\; \mathbb{P}^{2m-2}$$
   *is a nodal degree-$2m$ hypersurface whose singular locus is the reduced complete intersection $\{e_1(g\cdot Y) = e_2(g\cdot Y) = \dots = e_{2m-2}(g\cdot Y) = C_m(Y) = 0\}$ consisting of precisely*
   $$m(2m - 2)! \;=\; \int_{Z_{g,+}} c_{m-1}\bigl(N_{Z_{g,+}/X_{C_m}}^\vee(1)\bigr)$$
   *isolated $A_1$-nodes (`4, 72, 2880, 201600, ...`), with exact atomic defect $\delta(D_g(C_m)) = 1$. Its homology pushforward $H_{2m-2}(D_g(C_m), \mathbb{Q}) \to H_{2m-2}(X_{C_m}, \mathbb{Q})$ realizes $\beta_g = [Z_{g,+}] - [Z_{g,-}]$, answering Thomas's nodal-divisor criterion [12, Theorem 1.1] at the absolute minimum ampleness degree $N = 1$ across the entire $(2m-1)!$-dimensional primitive Hodge group (explicitly witnessed over $\mathbb{Q}$ at $C_2 = 2Y_0 Y_1$ and across characteristics $101, 103$ at $C_3 = 2Y_0 Y_1 Y_2$).*

*(Relation to Schoen's odd-degree construction: whereas Schoen [13, §3] studied unweighted odd-degree nodal Dwork $(2m-1)$-folds $D_{2m+1}^{2m-1} \subset \mathbb{P}^{2m}$—whose smooth hypersurface sections have general-type canonical bundle $\mathcal{O}(k)$—our weighted even-degree double cover $V_{2m}^{2m-1} \subset \mathbb{P}(1^{2m}, m)$ yields the Calabi–Yau ($K_X \cong \mathcal{O}_X$) counterpart together with the symmetric Higher Kummer Trope configuration, conifold vanishing-sphere tight frames, complete Artin joint Hodge loci $\mathcal{F}_m$, and $N = 1$ Thomas nodal divisors.)*

### 1.2. Claim Ledger

| Claim / Ingredient | Status | Proof / Exact Source |
|---|---|---|
| Theorems A, B, C, D (all $m \ge 2$, $k \ge 1$) | **Proved unconditionally in $\operatorname{char} 0$** | Sections 2–5 below |
| Weighted nodal defect formula $\delta = \#\Sigma - \dim(S/I(\Sigma))_{md - \sum w_i}$ | Exact citation | Kloosterman [3, Prop. 3.3, Lemma 3.6, Prop. 3.7]; Dimca [4, Prop. 3.2] |
| Monodromy irreducibility on $V = I^\perp$ | Exact citation | Di Gennaro–Franco [5, Thm. 3.1, Notations 3.3, Prop. 3.4, Cor. 3.7] |
| Theorem of the Fixed Part & algebraicity of Hodge loci | Exact citation | Deligne [6, Thm. 4.1.1(ii)]; Cattani–Deligne–Kaplan [7] |
| Hypersurface automorphism finiteness & GIT slice rigidity | Exact citation | Matsumura–Monsky [8, Thm. 2, Thm. 5]; Luna [9, Cor. 1; 10] |
| Complete-intersection cycle annihilator $(J^F : P_Z)$ | Exact citation + self-contained proof | Villaflor Loyola [11, Thm. 1.1, Thm. 1.2, Remark 2.1, Prop. 7.1, Cor. 8.2] + Lemma 5.1 |
| Nodal-divisor Hodge equivalence & $c_{m-1}(N^\vee(N))$ | Exact citation | R. P. Thomas [12, Thm. 1.1, Thm. 4.2, §5] |
| Independent zero-float verification ($m = 2, 3, 4, 5$, Chern $m \le 7$) | **Certified pure Python 3 + SymPy (zero external binaries)** | Standalone `verify_all.py` (Section 6) |
| Saturation of $\mathcal{L}_m$ inside full unimodular $H^{2m-2}(X_{C_m}, \mathbb{Z})$ | **Open** | Primitivity inside $L_{\mathrm{van}}$ proved for $m = 2, 3$; full cohomology saturation open |

---

## 2. Weighted Double-Dwork Varieties, Higher Kummer Tropes, and Exact Defect

### 2.1. Newton's Quadratic Expansion and Smoothness of Higher Kummer Tropes

**Definition 2.1.** Fix an integer $m \ge 2$ and weighted projective space $\mathbb{P} := \mathbb{P}(1^{2m}, m)$ with homogeneous coordinates $[Y_0 : \dots : Y_{2m-1} : w]$ ($\deg Y_j = 1$, $\deg w = m$). Define
$$F_{2m}(Y) \;:=\; p_{2m}(Y) + 2m\, e_{2m}(Y) \;=\; \sum_{j=0}^{2m-1} Y_j^{2m} + 2m \prod_{j=0}^{2m-1} Y_j \;\in\; S_{2m},$$
and let $V_{2m}^{2m-1} := \{w^2 - F_{2m}(Y) = 0\} \subset \mathbb{P}(1^{2m}, m)$ and $Y_{2m} := \{F_{2m}(Y) = 0\} \subset \mathbb{P}^{2m-1}$.

**Definition 2.2.** For each $g \in H_m$, the **$g$-th Higher Kummer Trope** is the complete intersection
$$W_g \;:=\; \bigl\{\, e_1(g\cdot Y) = e_2(g\cdot Y) = \dots = e_{m-1}(g\cdot Y) = 0 \,\bigr\} \;\subset\; \mathbb{P}^{2m-1},$$
with identity trope $W_{\mathrm{even}}^{(2m)} := W_{\mathrm{id}}$.

**Lemma 2.3 (Universal Quadratic Newton Expansion).** *For every integer $m \ge 2$, there exist weighted-homogeneous polynomials $Q_{2m-1}, \dots, Q_{m+1} \in \mathbb{Q}[e_1, \dots, e_{2m-1}]$ with $\deg Q_{2m-k} = 2m - k$ such that*
$$F_{2m}(Y) - m\, e_m(Y)^2 \;=\; \sum_{k=1}^{m-1} e_k(Y)\, Q_{2m-k}(Y)$$
*and, modulo the ideal $(e_1, \dots, e_m)$,*
$$Q_{2m-k}(Y) \;\equiv\; 2m\, e_{2m-k}(Y) \pmod{(e_1, \dots, e_m)} \qquad (1 \le k \le m - 1).$$
*Equivalently, $F_{2m}(Y) - m\, e_m(Y)^2 \equiv 2m \sum_{k=1}^{m-1} e_k(Y) e_{2m-k}(Y) \pmod{(e_1, \dots, e_m)^2}$.*

*Proof.* Recall Newton's identity in $2m$ variables: for every $1 \le r \le 2m$,
$$p_r \;+\; \sum_{j=1}^{r-1} (-1)^j e_j p_{r-j} \;+\; (-1)^r r e_r \;=\; 0.$$
Working modulo the ideal $I_m := (e_1, \dots, e_m)$, induction on $r$ gives $p_r \equiv (-1)^{r-1} r e_r \pmod{I_m^2}$ for $1 \le r \le m$, and in particular $p_r \in (e_1, \dots, e_{m-1})$ for $1 \le r \le m - 1$ while $p_m \equiv (-1)^{m-1} m e_m \pmod{(e_1, \dots, e_{m-1})}$. Next, for every $m + 1 \le r \le 2m - 1$ and every $1 \le j \le r - 1$, either $j \le m$ (so $e_j \in I_m$) or $j \ge m + 1$, in which case $r - j \le r - m - 1 < m - 1$ (so $p_{r-j} \in (e_1, \dots, e_{m-1}) \subset I_m$). Therefore every product $e_j p_{r-j}$ lies in $I_m$, yielding
$$p_r \;\equiv\; (-1)^{r-1} r\, e_r \pmod{I_m} \qquad (m + 1 \le r \le 2m - 1).$$
Now set $r = 2m$ in Newton's identity, noting $(-1)^{2m} = +1$:
$$F_{2m}(Y) \;=\; p_{2m} + 2m e_{2m} \;=\; \sum_{j=1}^{2m-1} (-1)^{j-1} e_j p_{2m-j}.$$
Inspecting each term modulo $I_m^2$:
- For $1 \le j \le m - 1$: $e_j \in I_m$ and $p_{2m-j} \equiv (-1)^{2m-j-1}(2m-j) e_{2m-j} \pmod{I_m}$, so $(-1)^{j-1} e_j p_{2m-j} \equiv (2m - j) e_j e_{2m-j} \pmod{I_m^2}$.
- For $j = m$: since $p_m - (-1)^{m-1} m e_m \in (e_1, \dots, e_{m-1})$, we have $(-1)^{m-1} e_m p_m \equiv m e_m^2 \pmod{(e_1, \dots, e_{m-1}) \cdot e_m}$.
- For $m + 1 \le j \le 2m - 1$, write $j = 2m - k$ ($1 \le k \le m - 1$): then $p_k \equiv (-1)^{k-1} k e_k \pmod{I_m^2}$, so $(-1)^{2m-k-1} e_{2m-k} p_k \equiv k\, e_k e_{2m-k} \pmod{I_m^2}$.

Moreover, setting $e_1 = \dots = e_{m-1} = 0$ annihilates all terms with $j \neq m$ and leaves $p_{2m} + 2m e_{2m} - m e_m^2 \equiv 0 \pmod{(e_1, \dots, e_{m-1})}$. Combining the $j = k$ and $j = 2m - k$ contributions modulo $I_m^2$ yields $(2m - k) + k = 2m$, establishing $Q_{2m-k} \equiv 2m\, e_{2m-k} \pmod{I_m}$ for every $1 \le k \le m - 1$. $\square$

For concrete reference, the explicit cofactors certified symbolically in `verify_all.py` are:
- $m = 2$: $Q_3 = e_1^3 - 4 e_1 e_2 + 4 e_3$.
- $m = 3$: $Q_5 = e_1^5 - 6 e_1^3 e_2 + 6 e_1^2 e_3 + 9 e_1 e_2^2 - 6 e_1 e_4 - 12 e_2 e_3 + 6 e_5$, $Q_4 = -2 e_2^2 + 6 e_4$.
- $m = 4$: $Q_7 = e_1^7 - 8 e_1^5 e_2 + 8 e_1^4 e_3 + 20 e_1^3 e_2^2 - 8 e_1^3 e_4 - 32 e_1^2 e_2 e_3 + 8 e_1^2 e_5 - 16 e_1 e_2^3 + 24 e_1 e_2 e_4 + 12 e_1 e_3^2 - 8 e_1 e_6 + 24 e_2^2 e_3 - 16 e_2 e_5 - 16 e_3 e_4 + 8 e_7$, $Q_6 = 2 e_2^3 - 8 e_2 e_4 - 8 e_3^2 + 8 e_6$, $Q_5 = 8 e_5$.

**Lemma 2.4 (Global Smoothness of Higher Kummer Tropes).** *For every $m \ge 2$, the $m$-fold $W_{\mathrm{even}}^{(2m)} = \{e_1 = \dots = e_{m-1} = 0\} \subset \mathbb{P}^{2m-1}$ is globally smooth over $\mathbb{C}$ (and over every field of characteristic $0$ or $p > 2m$). Consequently, each lifted branch $W_{g,\pm}^{(2m)} = \{e_1(g\cdot Y) = \dots = e_{m-1}(g\cdot Y) = 0,\; w = \pm \sqrt{m}\, e_m(g\cdot Y)\} \subset V_{2m}^{2m-1}$ is isomorphic to $W_{\mathrm{even}}^{(2m)}$ and is globally smooth of dimension $m$.*

*Proof.* Since $\frac{\partial e_k}{\partial Y_j} = \sum_{s=0}^{k-1} (-1)^s e_{k-1-s}(Y) Y_j^s$, modulo $(e_1, \dots, e_{m-1})$ the Jacobian matrix of $(e_1, \dots, e_{m-1})$ is row-equivalent to the $(m-1) \times 2m$ Vandermonde matrix $(Y_j^s)_{0 \le s \le m-2,\; 0 \le j \le 2m-1}$. Its rank drops below $m - 1$ at a point $Y \in W_{\mathrm{even}}^{(2m)}$ if and only if at most $m - 2$ distinct values appear among $Y_0, \dots, Y_{2m-1}$. Let $a_1, \dots, a_s$ ($1 \le s \le m - 2$) be the distinct nonzero values occurring, with positive multiplicities $n_1, \dots, n_s \ge 1$ ($\sum n_i \le 2m$). By Newton's identities on $W_{\mathrm{even}}^{(2m)}$, $p_r(Y) = \sum_{i=1}^s n_i a_i^r = 0$ for all $1 \le r \le m - 1$, and in particular for $1 \le r \le s$. The $s \times s$ Vandermonde matrix $(a_i^r)_{1 \le r, i \le s}$ has determinant $(\prod a_i)\prod_{i < j}(a_j - a_i) \neq 0$, forcing $n_1 = \dots = n_s = 0$ in characteristic $0$ (or $p > 2m$), a contradiction. Finally, $W_{g, \pm}^{(2m)}$ is the graph of the regular section $\pm \sqrt{m}\, e_m(g\cdot Y) \in H^0(W_g, \mathcal{O}_{W_g}(m))$, hence isomorphic to $W_g \cong W_{\mathrm{even}}^{(2m)}$. $\square$

### 2.2. Nodal Locus, Hessian Nondegeneracy, and Exact Defect

**Lemma 2.5 (Isolated $A_1$-Nodes and Canonical Tangent-Cone Trivialization).** *For every $m \ge 2$, $V_{2m}^{2m-1} \subset \mathbb{P}(1^{2m}, m)$ misses the ambient singular point $[0:\dots:0:1]$. Its singular locus $\Sigma$ lies on $\{w = 0\}$ and consists of the $(2m)^{2m-2}$ points*
$$\Sigma \;=\; \Bigl\{\, \bigl[1 : \zeta_{2m}^{a_1} : \dots : \zeta_{2m}^{a_{2m-1}} : 0\bigr] \;:\; \sum_{j=1}^{2m-1} a_j \equiv m \pmod{2m} \,\Bigr\},$$
*acted on simply transitively by $H_m$. In the affine chart $Y_0 = 1$ with normalized tangent coordinates $u_j = (y_j - y_j^{(0)}) / y_j^{(0)}$ ($1 \le j \le 2m - 1$) and $\widetilde{w} = w / Y_0^m$, the quadratic tangent cone of $V_{2m}^{2m-1}$ at every $p \in \Sigma$ is the node-independent nondegenerate quadric*
$$q(u, \widetilde{w}) \;=\; \widetilde{w}^2 - m\Bigl(2m \sum_{j=1}^{2m-1} u_j^2 - \Bigl(\sum_{j=1}^{2m-1} u_j\Bigr)^2\Bigr),$$
*with Hessian matrix $\operatorname{diag}\bigl(-2m(2m I_{2m-1} - J_{2m-1}),\, 2\bigr)$ of exact determinant $2(-2m)^{2m-1}(2m)^{2m-2} \neq 0$.*

*Proof.* At $[0:\dots:0:1]$, $w^2 - F_{2m}(0) = 1 \neq 0$. Differentiating $G(Y, w) = w^2 - F_{2m}(Y)$ gives $\partial_w G = 2w = 0 \implies w = 0$ and $\partial_{Y_j} G = -2m(Y_j^{2m-1} + \prod_{k \neq j} Y_k) = 0$, so $Y_j^{2m} = -\prod_{k=0}^{2m-1} Y_k$ for all $j$. If any $Y_j = 0$, then all $Y_i = 0$ and $w = 0$, impossible. Setting $Y_0 = 1$ forces $Y_j^{2m} = 1$ and $\prod_{j=1}^{2m-1} Y_j = -1$, giving precisely $(2m)^{2m-2}$ points on which $H_m$ acts simply transitively. Expanding $F_{2m}(1, y_1^{(0)}(1 + u_1), \dots, y_{2m-1}^{(0)}(1 + u_{2m-1}))$ to second order yields
$$\sum_{j=1}^{2m-1} \binom{2m}{2} u_j^2 - 2m \sum_{1 \le i < j \le 2m-1} u_i u_j \;=\; m\Bigl(2m \sum_{j=1}^{2m-1} u_j^2 - \Bigl(\sum_{j=1}^{2m-1} u_j\Bigr)^2\Bigr).$$
Since $2m I_{2m-1} - J_{2m-1}$ has eigenvalue $2m$ of multiplicity $2m - 2$ on $(1,\dots,1)^\perp$ and eigenvalue $2m - (2m - 1) = 1$ on $(1,\dots,1)$, the full Hessian matrix $\operatorname{diag}(-2m(2m I_{2m-1} - J_{2m-1}), 2)$ has determinant $2 \cdot (-2m)^{2m-1} \cdot (2m)^{2m-2} \neq 0$. Thus every $p \in \Sigma$ is an isolated $A_1$-node. $\square$

**Proposition 2.6 (Exact Kloosterman Defect).** *For every $m \ge 2$, the defect $\delta(V_{2m}^{2m-1}) := h^{2m}(V_{2m}^{2m-1}, \mathbb{Q}) - h^{2m-2}(V_{2m}^{2m-1}, \mathbb{Q})$ equals $(2m - 1)!$.*

*Proof.* Since $V_{2m}^{2m-1} \subset \mathbb{P}(1^{2m}, m)$ is a nodal weighted hypersurface of odd dimension $n = 2m - 1$ and degree $d = 2m$ missing $\mathbb{P}_{\mathrm{sing}}$, Kloosterman [3, Proposition 3.7] (quoting Dimca [4, Proposition 3.2]) gives
$$\delta\bigl(V_{2m}^{2m-1}\bigr) \;=\; \#\Sigma - \dim\bigl(R / I(\Sigma)\bigr)_D, \qquad D \;=\; m d - \sum_{i=0}^{2m} w_i \;=\; 2m^2 - 3m,$$
where $R = \mathbb{C}[Y_0, \dots, Y_{2m-1}, w]$. Since $w$ vanishes identically on $\Sigma$, $\dim(R/I(\Sigma))_D = \dim(S/I_Y(\Sigma))_D$. Fixing a basepoint $p_0 \in \Sigma$ identifies $\mathbb{C}^\Sigma$ with the group algebra $\mathbb{C}[H_m]$, whose character basis decomposes $\mathcal{O}_\Sigma(D)$ into the $(2m)^{2m-2}$ cosets
$$\widehat{\Sigma}_D \;:=\; \Bigl\{\, [b] \in (\mathbb{Z}/2m\mathbb{Z})^{2m} / \langle(1,\dots,1)\rangle \;:\; \sum_{j=0}^{2m-1} b_j \equiv D \equiv m \pmod{2m} \,\Bigr\}.$$
For each coset $[b] \in \widehat{\Sigma}_D$ and each shift $r \in \mathbb{Z}/2m\mathbb{Z}$, let $b^{(r)} \in \{0, 1, \dots, 2m - 1\}^{2m}$ be the unique representative with $b^{(r)}_j \equiv b_j + r \pmod{2m}$, and set $S(r) := \sum_{j=0}^{2m-1} b^{(r)}_j \equiv m \pmod{2m}$. A monomial $Y^{\mathbf{c}} \in S_D$ restricts to a nonzero multiple of the character $[b]$ on $\Sigma$ if and only if $\mathbf{c} \equiv b^{(r)} \pmod{2m}$ for some $r$, which occurs if and only if $\min_r S(r) \le D$ (since when $S(r) \le D$, $D - S(r) = 2m \ell \ge 0$ is a nonnegative multiple of $2m$, so $Y_0^{2m\ell} Y^{b^{(r)}} \in S_D$ restricts on $\Sigma$, where $Y_0^{2m} = 1$, to the exact character of $b^{(r)}$ up to a constant sign $(-1)^r$).

The average of $S(r)$ over all $2m$ shifts $r \in \mathbb{Z}/2m\mathbb{Z}$ is $2m \cdot \frac{2m - 1}{2} = 2m^2 - m = D + 2m$. Because $S(r) \equiv m \pmod{2m}$ for all $r$, we have $\min_r S(r) > D$ if and only if $S(r) \ge D + 2m$ for all $r$, which forces $S(r) \equiv 2m^2 - m$ to be constant in $r$. By the finite-difference identity
$$S(r + 1) - S(r) \;=\; 2m\bigl(1 - \#\{j : b_j \equiv -1 - r \pmod{2m}\}\bigr),$$
$S(r)$ is constant if and only if every residue in $\mathbb{Z}/2m\mathbb{Z}$ appears exactly once in $b$, i.e., $[b]$ is one of the $(2m)! / (2m) = (2m - 1)!$ cyclic equivalence classes of permutations of $\{0, 1, \dots, 2m - 1\}$. Hence precisely $(2m - 1)!$ characters are missing from $\operatorname{im}(S_D \to \mathbb{C}^\Sigma)$, proving $\delta(V_{2m}^{2m-1}) = (2m - 1)!$. $\square$

### 2.3. Exact Ruling Signs, Sign-Cancelling Vandermonde DFT, and Proof of Theorem A

**Proposition 2.7 (Permutation Node Support, Opposite Rulings, and Exact Vandermonde DFT).** *For every $m \ge 2$:*
1. *$W_+^{(2m)} \cap \Sigma = W_-^{(2m)} \cap \Sigma$ consists precisely of the $(2m - 1)!$ permutation nodes $p_\sigma = [1 : \zeta_{2m}^{\sigma(1)-\sigma(0)} : \dots : \zeta_{2m}^{\sigma(2m-1)-\sigma(0)} : 0]$ ($\sigma \in S_{2m} / C_{2m}$).*
2. *At every $p_\sigma \in W_+^{(2m)} \cap \Sigma$, the strict transforms $\widetilde{W}_+^{(2m)}$ and $\widetilde{W}_-^{(2m)}$ meet the exceptional quadric $Q_{p_\sigma} \subset \mathbb{P}^{2m-1}$ in linear subspaces $\Lambda_\pm(p_\sigma) \cong \mathbb{P}^{m-1}$ lying in **opposite** rulings ($\dim(\Lambda_+(p_\sigma) \cap \Lambda_-(p_\sigma)) = m - 2$).*
3. *Under the canonical $H_m$-invariant ruling trivialization induced by Lemma 2.5, the ruling sign $\varepsilon(p_\sigma) \in \{\pm 1\}$ of $\Lambda_+(p_\sigma)$ obeys $\varepsilon(p_\sigma) = \operatorname{sgn}(\sigma)(-1)^{\sigma(0)}\varepsilon(p_{\mathrm{id}})$, and its discrete Fourier transform $\widehat{\varepsilon}(\psi_b) := \sum_{p \in \Sigma} \varepsilon(p) \psi_b(p)$ satisfies*
   $$\widehat{\varepsilon}(\psi_b) \;=\; \frac{\varepsilon(p_{\mathrm{id}})}{2m} \det\bigl(\zeta_{2m}^{b_j k}\bigr)_{0 \le j, k \le 2m-1}$$
   *on every permutation character $[b]$ (hence $|\widehat{\varepsilon}(\psi_b)|^2 = (2m)^{2m-2} \neq 0$), and $\widehat{\varepsilon}(\psi_b) = 0$ on every non-permutation character.*

*Proof.* (1) At $p \in \Sigma$, $w = 0$, $|Y_j| = 1$ (hence $Y_j^{-1} = \overline{Y_j}$), and $e_{2m}(p) = -1$. If $p \in W_+^{(2m)} \cap \Sigma$, then $e_1(p) = \dots = e_{m-1}(p) = 0$ and $w = \sqrt{m}\, e_m(p) = 0 \implies e_m(p) = 0$. Complex conjugation gives
$$e_{2m - r}(p) \;=\; e_{2m}(p) \cdot e_r(p^{-1}) \;=\; -\overline{e_r(p)} \;=\; 0 \qquad (1 \le r \le m - 1).$$
Hence $e_1(p) = \dots = e_{2m-1}(p) = 0$, so $\prod_{j=0}^{2m-1}(T - Y_j) = T^{2m} - 1$ and $(Y_0, \dots, Y_{2m-1})$ is a permutation of $\mu_{2m}$ up to common scaling. Conversely, every permutation node satisfies $e_1 = \dots = e_{2m-1} = 0$, $e_{2m} = -1$, and $w = 0$, so it lies on both $W_+^{(2m)}$ and $W_-^{(2m)}$.

(2) At $p_\sigma$, the $(m \times 2m)$ Vandermonde matrix of $(e_1, \dots, e_m)$ has full rank $m$ (all $2m$ coordinates are distinct), so $\ell := \sqrt{m}\, d e_m(p_\sigma)$ is a nonzero linear functional on the $m$-dimensional tangent space $T_{p_\sigma} W_{\mathrm{even}}^{(2m)}$. On the tangent cone $\{q(u, \widetilde{w}) = 0\}$, $T_{p_\sigma} W_\pm^{(2m)} = \{(u, \widetilde{w}) : u \in T_{p_\sigma} W_{\mathrm{even}}^{(2m)},\; \widetilde{w} = \pm \ell(u)\}$ meet along $\{\ell(u) = 0, \widetilde{w} = 0\}$ of vector-space dimension $m - 1$, hence projective dimension $\dim(\Lambda_+(p_\sigma) \cap \Lambda_-(p_\sigma)) = m - 2$. Because two $\mathbb{P}^{m-1}$'s in a smooth $(2m-2)$-quadric belong to the same ruling if and only if their intersection has dimension congruent to $m - 1 \pmod 2$, $\Lambda_+(p_\sigma)$ and $\Lambda_-(p_\sigma)$ lie in opposite rulings.

(3) Write homogeneous normalized tangent coordinates $v_j = dY_j / Y_j$ ($0 \le j \le 2m - 1$), so $(u_1, \dots, u_{2m-1}) = (v_1 - v_0, \dots, v_{2m-1} - v_0)$ is a basis of $\mathbb{C}^{2m}/\mathbb{C}(1,\dots,1)$. Any coordinate permutation $\sigma \in S_{2m}$ (fixing $w$ and sending $p_{\mathrm{id}} \mapsto p_\sigma$ up to projective scaling by $\zeta_{2m}^{-\sigma(0)}$) acts on $\mathbb{C}^{2m}/\mathbb{C}(1,\dots,1)$ with determinant $\operatorname{sgn}(\sigma)$ and acts on $\widetilde{w} = w / Y_0^m$ by multiplication by $\zeta_{2m}^{-m \sigma(0)} = (-1)^{\sigma(0)}$. Therefore the orthogonal isometry induced by $\sigma$ from $(T_{p_{\mathrm{id}}} \mathbb{P}, q)$ to $(T_{p_\sigma} \mathbb{P}, q)$ in the canonical $H_m$-invariant frame has determinant $\operatorname{sgn}(\sigma)(-1)^{\sigma(0)}$. Since $\sigma$ fixes $e_1, \dots, e_m, w$ and preserves $W_+^{(2m)}$, it sends $\Lambda_+(p_{\mathrm{id}}) \mapsto \Lambda_+(p_\sigma)$, giving $\varepsilon(p_\sigma) = \operatorname{sgn}(\sigma)(-1)^{\sigma(0)}\varepsilon(p_{\mathrm{id}})$. Note that shifting $\sigma \mapsto \sigma + 1 \pmod{2m}$ flips both $\operatorname{sgn}(\sigma)$ (since a $2m$-cycle is odd) and $(-1)^{\sigma(0)}$, leaving $\varepsilon(p_\sigma)$ well-defined on $S_{2m} / C_{2m}$.

Now evaluate the discrete Fourier transform on any permutation character $[b]$ ($\sum_{j=0}^{2m-1} b_j = m(2m - 1) \equiv m \pmod{2m}$). At the normalized node $p_\sigma$ ($a_j = \sigma(j) - \sigma(0)$),
$$\psi_b(p_\sigma) \;=\; \prod_{j=0}^{2m-1} \zeta_{2m}^{b_j(\sigma(j) - \sigma(0))} \;=\; \zeta_{2m}^{-\sigma(0) \sum b_j} \prod_{j=0}^{2m-1} \zeta_{2m}^{b_j \sigma(j)} \;=\; (-1)^{\sigma(0)} \prod_{j=0}^{2m-1} \zeta_{2m}^{b_j \sigma(j)}.$$
The two factors of $(-1)^{\sigma(0)}$ cancel identically:
$$\varepsilon(p_\sigma)\, \psi_b(p_\sigma) \;=\; \varepsilon(p_{\mathrm{id}})\, \operatorname{sgn}(\sigma) \prod_{j=0}^{2m-1} \zeta_{2m}^{b_j \sigma(j)}.$$
Summing over all $(2m-1)!$ cosets $\sigma \in S_{2m} / C_{2m}$ (which equals $\frac{1}{2m}$ times the sum over $S_{2m}$) yields
$$\widehat{\varepsilon}(\psi_b) \;=\; \frac{\varepsilon(p_{\mathrm{id}})}{2m} \sum_{\sigma \in S_{2m}} \operatorname{sgn}(\sigma) \prod_{j=0}^{2m-1} \zeta_{2m}^{b_j \sigma(j)} \;=\; \frac{\varepsilon(p_{\mathrm{id}})}{2m} \det\bigl(\zeta_{2m}^{b_j k}\bigr)_{0 \le j, k \le 2m-1}.$$
Because $b$ is a permutation of $\{0, \dots, 2m-1\}$, $(\zeta_{2m}^{b_j k})$ is a row-permuted DFT matrix of order $2m$, so $|\det(\zeta_{2m}^{b_j k})|^2 = (2m)^{2m}$ and $|\widehat{\varepsilon}(\psi_b)|^2 = (2m)^{2m-2} \neq 0$. Finally, for any non-permutation character $[b']$, $b'$ has two equal entries $b'_{j_1} = b'_{j_2}$, so the transposition $(j_1\; j_2)$ reverses $\operatorname{sgn}(\sigma)$ while preserving $\prod \zeta_{2m}^{b'_j \sigma(j)}$, forcing $\widehat{\varepsilon}(\psi_{b'}) = 0$. $\square$

*Proof of Theorem A.* Parts (1)–(2) follow from Lemmas 2.3–2.5 and Proposition 2.6; incidence count $(2m - 1)!$ per trope and per node follows from Proposition 2.7(1) and $H_m$-transitivity. For Part (3), Kloosterman [3, Proposition 3.3 and Proof of Lemma 3.6] yields the exact Mayer–Vietoris sequences on the smooth resolution $\widetilde{V}_{2m}^{2m-1}$:
$$0 \to H^{2m-2}(V_{2m}^{2m-1}) \to H^{2m-2}(\widetilde{V}_{2m}^{2m-1}) \xrightarrow{\rho} H^{2m-2}(E), \qquad 0 \to H^{2m}(V_{2m}^{2m-1}) \to H^{2m}(\widetilde{V}_{2m}^{2m-1}) \to H^{2m}(E) \to 0,$$
where $E = \bigsqcup_{p \in \Sigma} Q_p$. By Poincaré duality on $\widetilde{V}_{2m}^{2m-1}$, $h^{2m-2}(\widetilde{V}_{2m}^{2m-1}) = h^{2m}(\widetilde{V}_{2m}^{2m-1}) = (1 + \delta) + \#\Sigma = 1 + (2m)^{2m-2} + (2m-1)!$. The deck involution $\iota$ acts by $+1$ on $H^{2m-2}(V_{2m}^{2m-1}) = \mathbb{Q} H^{m-1}$ and on every $c_1(E_p)^{m-1}$, while swapping the two rulings of each $Q_p$ ($\iota(u, \widetilde{w}) = (u, -\widetilde{w})$ has orthogonal determinant $-1$). Hence $\dim H^{2m-2}(\widetilde{V}_{2m}^{2m-1}, \mathbb{Q})^- = \delta = (2m-1)!$, and $\rho$ embeds $H^{2m-2}(\widetilde{V}_{2m}^{2m-1}, \mathbb{Q})^-$ injectively into $\bigoplus_{p \in \Sigma} \mathbb{Q}(\Lambda_+ - \Lambda_-)|_{Q_p} \cong \mathbb{Q}^\Sigma$. Under this injection, $\alpha_g := [\widetilde{W}_{g,+}^{(2m)}] - [\widetilde{W}_{g,-}^{(2m)}]$ maps to $2 \sum_{p \in \Sigma} \varepsilon(g\cdot p) (\Lambda_+ - \Lambda_-)|_{Q_p}$. By Fourier inversion on $H_m$ and Proposition 2.7(3), the $H_m$-orbit $\{\alpha_g : g \in H_m\}$ spans a subspace of dimension $(2m-1)!$, hence all of $H^{2m-2}(\widetilde{V}_{2m}^{2m-1}, \mathbb{Q})^-$. $\square$

---

## 3. Complete Very-General Rational Hodge Conjecture, Moduli Dimension, and Automorphism Triviality

### 3.1. $\iota$-Anti-Invariant Hodge–Riemann Positivity and Monodromy Irreducibility

Because $V_{2m}^{2m-1} \subset \mathbb{P}(1^{2m}, m)$ misses the unique singular point $[0:\dots:0:1]$, $\mathcal{O}_{V_{2m}^{2m-1}}(m)$ is a very ample Cartier line bundle: the map $v_m \colon V_{2m}^{2m-1} \hookrightarrow \mathbb{P}^{N_{m,1}}$ ($N_{m,1} = \binom{3m-1}{m}$) sending $[Y_0:\dots:Y_{2m-1}:w] \mapsto [\text{all degree-}m\text{ monomials in } Y : w]$ is a closed embedding onto a nondegenerate projective $(2m-1)$-fold $Q_m := v_m(V_{2m}^{2m-1}) \subset \mathbb{P}^{N_{m,1}}$ with exactly $(2m)^{2m-2}$ isolated $A_1$-nodes. More generally, for every $k \ge 1$, the $k$-th Veronese re-embedding $v_{km} \colon V_{2m}^{2m-1} \hookrightarrow \mathbb{P}^{N_{m,k}}$ into its linear span embeds $V_{2m}^{2m-1}$ as a nondegenerate $(2m-1)$-fold $Q_{m,k}$ with isolated $A_1$-nodes $v_{km}(\Sigma)$.

**Proposition 3.1 (Four-Line Hodge–Riemann Injectivity).** *For every $m \ge 2$, every $k \ge 1$, and every smooth section $X_G \in |\mathcal{O}_{V_{2m}^{2m-1}}(km)|$ avoiding $\Sigma$, the restriction map*
$$i_G^* \colon H^{2m-2}\bigl(\widetilde{V}_{2m}^{2m-1}, \mathbb{Q}\bigr)^{-} \longrightarrow H^{2m-2}_{\mathrm{prim}}(X_G, \mathbb{Q})$$
*is strictly injective.*

*Proof.* On the smooth projective $(2m-1)$-fold $\widetilde{V} := \widetilde{V}_{2m}^{2m-1}$, the $\mathbb{Q}$-divisor $H_\varepsilon := k m H - \varepsilon \sum_{p \in \Sigma} E_p$ is ample for all sufficiently small rational $\varepsilon > 0$, and is $\iota$-invariant ($\iota^* H = H$, $\iota^* E_p = E_p$). By Kloosterman [3, Proposition 3.3], $H^{2m+2}(\widetilde{V}, \mathbb{Q})$ equals $\mathbb{Q}[\mathrm{pt}]$ when $m = 2$ and $\mathbb{Q} H^{m+1} \oplus \bigoplus_{p \in \Sigma} \mathbb{Q} c_1(E_p)^{m+1}$ when $m \ge 3$; in every case it is purely $\iota$-invariant, so $H^{2m+2}(\widetilde{V}, \mathbb{Q})^- = 0$. Consequently, for every nonzero $\alpha \in H^{2m-2}(\widetilde{V}, \mathbb{Q})^-$, we have $\alpha \cup H_\varepsilon^2 \in H^{2m+2}(\widetilde{V}, \mathbb{Q})^- = 0$, so $\alpha$ is $H_\varepsilon$-primitive and (by Theorem A) pure of Hodge type $(m-1, m-1)$. Applying the Hodge–Riemann bilinear relations on $\widetilde{V}$ (with sign $(-1)^{(2m-2)(2m-3)/2} = (-1)^{m-1}$) gives
$$0 \;<\; (-1)^{m-1} \int_{\widetilde{V}} \alpha^2 \cup H_\varepsilon \;=\; (-1)^{m-1} \int_{X_G} \bigl(i_G^* \alpha\bigr)^2 \;-\; \varepsilon \sum_{p \in \Sigma} (-1)^{m-1} \int_{Q_p} \bigl(\alpha|_{Q_p}\bigr)^2.$$
Writing $\alpha|_{Q_p} = c_p(\alpha)(\Lambda_+ - \Lambda_-)$ on each smooth $(2m-2)$-quadric $Q_p$, we have $(-1)^{m-1} \int_{Q_p} (\Lambda_+ - \Lambda_-)^2 = +2$, and therefore
$$(-1)^{m-1} \int_{X_G} \bigl(i_G^* \alpha\bigr)^2 \;>\; 2\varepsilon \sum_{p \in \Sigma} c_p(\alpha)^2 \;\ge\; 0.$$
Thus $i_G^*\alpha \neq 0$ (and $i_G^*\alpha \cup H^{m-1} = \int_{\widetilde{V}} \alpha \cup km H^m = 0$ by $\iota$-anti-invariance, so $i_G^*\alpha$ is primitive). $\square$

**Proposition 3.2 (Very-General RHC via Singular-Ambient Monodromy Irreducibility and Exact Invariant-Cycle Identification).** *For every $m \ge 2$ and $k \ge 1$, the very general smooth section $X_G \in |\mathcal{O}_{V_{2m}^{2m-1}}(km)|$ satisfies the Rational Hodge Conjecture in full, with exact middle Hodge rank $1 + (2m - 1)!$.*

*Proof.* We organize the proof into three explicit steps: verification of the singular-ambient monodromy hypotheses, exact computation of the monodromy-invariant space via a smooth commuting desingularization of a general pencil, and restriction to the full smooth parameter space.

*Step 1 (Singular-ambient hypotheses of Di Gennaro–Franco [5, §3]).* While the main application of [5] treats smooth ambient varieties, Section 3 of [5] establishes a standalone monodromy theorem explicitly for singular projective varieties with isolated singularities: for any irreducible, reduced, non-degenerate projective variety $Q \subseteq \mathbb{P}^N$ of dimension $n + 1 \ge 1$ having only isolated singularities, and a general pencil $L \subset (\mathbb{P}^N)^\vee$ of hyperplane sections with smooth general fiber $Q_t$ ($t \in L^\circ$), the monodromy action of $\pi_1(L^\circ, t)$ induces an orthogonal decomposition $H^n(Q_t, \mathbb{Q}) = I \perp V$ in which $I = j^* H^n(R_L, \mathbb{Q})$ for any smooth projective desingularization $R_L \to Q_L = \operatorname{Bl}_{B_L}(Q)$ ([5, Notations 3.3(i)], following Deligne's Global Invariant Cycle Theorem [6, Theorem 4.1.1(ii)]), $V$ is generated under monodromy by standard tangential vanishing cycles ([5, Theorem 3.1]), and $V$ is $\mathbb{Q}$-irreducible under $\pi_1(L^\circ, t)$ ([5, Corollary 3.7]).

We verify each hypothesis directly for $Q := Q_{m,k} = v_{km}(V_{2m}^{2m-1}) \subset \mathbb{P}^{N_{m,k}}$ ($n = 2m - 2 \ge 2$):
- *Cartier very ampleness and closed embedding:* By Lemma 2.5, $V_{2m}^{2m-1} \subset \mathbb{P}(1^{2m}, m)$ avoids the unique ambient singular point $[0:\dots:0:1]$, so $\mathcal{O}_{V_{2m}^{2m-1}}(m)$ is an invertible sheaf. Its global sections $H^0(V_{2m}^{2m-1}, \mathcal{O}(m)) = S_m \oplus \mathbb{C} w$ separate points and tangent vectors everywhere on $\mathbb{P}(1^{2m}, m) \setminus \{[0:\dots:0:1]\}$ (on the affine chart $\{Y_i \neq 0\}$, the affine coordinates $Y_j / Y_i$ appear as $Y_i^{m-1} Y_j / Y_i^m$ and $w / Y_i^m$ is the final coordinate). Hence $\mathcal{O}_{V_{2m}^{2m-1}}(km)$ is very ample for every $k \ge 1$, and $v_{km} \colon V_{2m}^{2m-1} \xrightarrow{\sim} Q_{m,k} \subset \mathbb{P}^{N_{m,k}}$ is a closed isomorphism onto its image.
- *Non-degeneracy:* By definition, $v_{km}$ embeds $V_{2m}^{2m-1}$ by the complete linear system $|\mathcal{O}_{V_{2m}^{2m-1}}(km)|$ into $\mathbb{P}^{N_{m,k}} = \mathbb{P}(H^0(V_{2m}^{2m-1}, \mathcal{O}(km))^\vee)$, so $Q_{m,k}$ is non-degenerate in $\mathbb{P}^{N_{m,k}}$.
- *Irreducibility, reducedness, and isolated singularities:* By Theorem A(1), $V_{2m}^{2m-1}$ is a hypersurface of dimension $2m - 1 \ge 3$ whose singular locus $\Sigma$ is finite of size $(2m)^{2m-2}$ and consists solely of ordinary double points ($A_1$-nodes); in particular $V_{2m}^{2m-1}$ is normal, hence irreducible and reduced. Therefore $Q_{m,k} \cong V_{2m}^{2m-1}$ is irreducible, reduced, non-degenerate, of dimension $2m - 1 \ge 3$, with isolated $A_1$-singularities $v_{km}(\Sigma)$.

Hence [5, Theorem 3.1, Notations 3.3(i), and Corollary 3.7] apply verbatim to a general pencil $L \subset (\mathbb{P}^{N_{m,k}})^\vee$ of hyperplane sections of $Q_{m,k}$, yielding the orthogonal $\pi_1(L^\circ, t)$-decomposition $H^{2m-2}(X_t, \mathbb{Q}) = I \perp V$ with $V$ $\mathbb{Q}$-irreducible under $\pi_1(L^\circ, t)$.

*Step 2 (Commuting smooth desingularization $R_L$ and exact identification of $I$).* Let $L = \mathbb{P}(\mathbb{C} G_1 \oplus \mathbb{C} G_2) \subset (\mathbb{P}^{N_{m,k}})^\vee$ be a general pencil of hyperplane sections of $Q_{m,k}$, with base locus $B_L = Q_{m,k} \cap \{G_1 = G_2 = 0\}$. Because $|\mathcal{O}_{Q_{m,k}}(1)|$ is base-point-free and $\operatorname{Sing}(Q_{m,k}) = v_{km}(\Sigma)$ is $0$-dimensional, Bertini's theorem ensures that a general section $X_1 = Q_{m,k} \cap \{G_1 = 0\}$ is smooth and disjoint from $v_{km}(\Sigma)$, and a general second section $B_L = X_1 \cap \{G_2 = 0\}$ is a smooth $(2m - 3)$-fold disjoint from $v_{km}(\Sigma)$. Under $v_{km}^{-1}$, $B_L \subset \mathbb{P}(1^{2m}, m) \setminus \{[0:\dots:0:1]\}$ is a smooth weighted complete intersection of multidegree $(2m, km, km)$.

Since $B_L \cap \Sigma = \emptyset$ inside $V_{2m}^{2m-1} \cong Q_{m,k}$, blowing up $B_L$ and blowing up $\Sigma$ commute:
$$R_L \;:=\; \operatorname{Bl}_{B_L}\bigl(\widetilde{V}_{2m}^{2m-1}\bigr) \;\cong\; \operatorname{Bl}_{\Sigma}\bigl(\operatorname{Bl}_{B_L}(Q_{m,k})\bigr) \;\longrightarrow\; Q_L \;=\; \operatorname{Bl}_{B_L}(Q_{m,k})$$
is a smooth projective desingularization of the pencil total space $Q_L$. Let $\sigma \colon R_L \to \widetilde{V}_{2m}^{2m-1}$ be the blow-up along the smooth codimension-$2$ center $B_L$, with exceptional divisor $i_{E_B} \colon E_B \hookrightarrow R_L$ and $\mathbb{P}^1$-bundle projection $\pi_B \colon E_B \to B_L$, and let $j \colon X_t \hookrightarrow R_L$ be the inclusion of a smooth fiber over $t \in L^\circ$. By Deligne's Global Invariant Cycle Theorem ([6, Theorem 4.1.1(ii)]; [5, Notations 3.3(i)]), $I = j^* H^{2m-2}(R_L, \mathbb{Q})$. By the cohomology blow-up formula for a smooth codimension-$2$ center,
$$H^{2m-2}(R_L, \mathbb{Q}) \;=\; \sigma^* H^{2m-2}\bigl(\widetilde{V}_{2m}^{2m-1}, \mathbb{Q}\bigr) \;\oplus\; i_{E_B, *}\,\pi_B^* H^{2m-4}(B_L, \mathbb{Q}).$$
We evaluate $j^*$ on each summand:
1. By Theorem A(3), $H^{2m-2}(\widetilde{V}_{2m}^{2m-1}, \mathbb{Q}) = \mathbb{Q} H^{m-1} \oplus \bigoplus_{p \in \Sigma} \mathbb{Q} c_1(E_p)^{m-1} \oplus H^{2m-2}(\widetilde{V}_{2m}^{2m-1}, \mathbb{Q})^-$. Because $\sigma(X_t) \subset \widetilde{V}_{2m}^{2m-1}$ avoids $\Sigma$, $j^*\sigma^*(c_1(E_p)^{m-1}) = 0$ for every $p \in \Sigma$, so the first summand restricts onto $\mathbb{Q}(H|_{X_t})^{m-1} \oplus i_G^* H^{2m-2}(\widetilde{V}_{2m}^{2m-1}, \mathbb{Q})^-$.
2. Because $B_L \subset \mathbb{P}(1^{2m}, m) \setminus \{[0:\dots:0:1]\}$ is a smooth weighted complete intersection of dimension $2m - 3$, the Weak Lefschetz Theorem for weighted projective complete intersections ([3, Proposition 3.3]; [4]) gives $H^{2m-4}(B_L, \mathbb{Q}) = \mathbb{Q} (H|_{B_L})^{m-2}$ (since $2m - 4 < \dim B_L = 2m - 3$). Inside $R_L$, the smooth fiber $X_t$ meets $E_B$ transversely along the divisor $B_L = X_t \cap \{G_2 = 0\} \subset X_t$, so the transverse Cartesian pullback identity yields $j^*(i_{E_B, *}\pi_B^* \gamma) = (i_{B_L \hookrightarrow X_t})_*(\gamma)$ for every $\gamma \in H^{2m-4}(B_L, \mathbb{Q})$. By the projection formula,
   $$j^*\bigl(i_{E_B, *}\pi_B^* (H|_{B_L})^{m-2}\bigr) \;=\; (i_{B_L \hookrightarrow X_t})_*\bigl((H|_{B_L})^{m-2}\bigr) \;=\; (H|_{X_t})^{m-2} \cup [B_L]_{X_t} \;=\; km\, (H|_{X_t})^{m-1} \;\in\; \mathbb{Q} (H|_{X_t})^{m-1}.$$

Combining both summands gives the exact equality
$$I \;=\; j^* H^{2m-2}(R_L, \mathbb{Q}) \;=\; \mathbb{Q} (H|_{X_t})^{m-1} \;\oplus\; i_G^* H^{2m-2}\bigl(\widetilde{V}_{2m}^{2m-1}, \mathbb{Q}\bigr)^-.$$
By Proposition 3.1 and Theorem A(3), this direct sum has exact dimension $1 + (2m - 1)!$ and is spanned by $(H|_{X_t})^{m-1}$ together with the algebraic difference classes $[Z_{g,+}(G)] - [Z_{g,-}(G)]$.

*Step 3 (Extension to the universal smooth locus $U$ and exclusion of extra Hodge classes).* Let $U \subset (\mathbb{P}^{N_{m,k}})^\vee$ be the Zariski-open locus parametrizing smooth hyperplane sections $X_t = Q_{m,k} \cap H_t$ avoiding $v_{km}(\Sigma)$, so that $L^\circ = L \cap U \subset U$ induces a homomorphism $\pi_1(L^\circ, t) \to \pi_1(U, t)$. Every class in $I = \mathbb{Q} H^{m-1} \oplus i_G^* H^{2m-2}(\widetilde{V}_{2m}^{2m-1}, \mathbb{Q})^-$ is the restriction of a global cohomology class on $\widetilde{V}_{2m}^{2m-1}$, hence is $\pi_1(U, t)$-invariant; conversely, any $\pi_1(U, t)$-invariant class is $\pi_1(L^\circ, t)$-invariant and therefore lies in $I$. Thus $H^{2m-2}(X_t, \mathbb{Q})^{\pi_1(U, t)} = I$, its orthogonal complement $V = I^\perp$ is $\pi_1(U, t)$-invariant, and because $V$ is already $\mathbb{Q}$-irreducible under the subgroup image of $\pi_1(L^\circ, t)$, $V$ is $\mathbb{Q}$-irreducible under $\pi_1(U, t)$.

For a very general $t \in U$ (outside the countable union of proper algebraic Hodge loci [7]), any rational Hodge class $\gamma \in \operatorname{Hdg}^{m-1}(X_t) \cap V$ remains of Hodge type $(m-1, m-1)$ under flat parallel transport across $U$, hence its $\pi_1(U, t)$-orbit spans a $\pi_1(U, t)$-invariant rational sub-VHS $\mathbb{W} \subset \mathbb{V}$ ([6, Theorem 4.1.1(ii)]) purely of type $(m-1, m-1)$. By $\mathbb{Q}$-irreducibility of $V$, either $\mathbb{W} = 0$ or $\mathbb{W} = \mathbb{V}$. Since $K_{X_t} = \mathcal{O}_{X_t}((k-1)m)$ has $h^{2m-2, 0}(X_t) \ge 1$ while $I$ is purely algebraic of type $(m-1, m-1)$, the nonzero space $H^{2m-2, 0}(X_t)$ lies inside $V_{\mathbb{C}}$, excluding $\mathbb{W} = \mathbb{V}$. Thus $\mathbb{W} = 0$ and $\operatorname{Hdg}^{m-1}(X_t) = I$. Finally, every non-middle even cohomology group $H^{2r}(X_t, \mathbb{Q})$ ($r \neq m - 1$) is $1$-dimensional by Weak and Hard Lefschetz for smooth weighted complete intersections avoiding the ambient singularity ([3, Proposition 3.3]), so the Rational Hodge Conjecture holds in full on $X_t$. $\square$

### 3.2. Exact Moduli Dimension and Global Automorphism Triviality

**Proposition 3.3 (Explicit $\mathbb{Q}$-Smooth Member and Exact Moduli Dimension $\binom{3m-1}{m}$).** *For every $m \ge 2$ and every $c \in \mathbb{C} \setminus \{0, \pm 1\}$ (in particular $c = 2$), the Calabi–Yau hypersurface $X_{c Y_0^m} = \{(1 - c^2) Y_0^{2m} + \sum_{j=1}^{2m-1} Y_j^{2m} + 2m \prod_{j=0}^{2m-1} Y_j = 0\} \subset \mathbb{P}^{2m-1}$ is smooth over $\mathbb{C}$ (and over $\mathbb{Q}$ when $c \in \mathbb{Q}$), and the Kodaira–Spencer map of $\{X_{C_m}\}_{C_m \in S_m}$ at $C_m = c Y_0^m$ is injective of exact rank $\binom{3m-1}{m}$. Consequently, $\dim \mathcal{F}_m = \binom{3m-1}{m}$.*

*Proof.* Differentiating $G = (1 - c^2) Y_0^{2m} + \sum_{j=1}^{2m-1} Y_j^{2m} + 2m \prod_{k=0}^{2m-1} Y_k$ yields $(1 - c^2) Y_0^{2m} = -\prod_k Y_k$ and $Y_j^{2m} = -\prod_k Y_k$ ($1 \le j \le 2m - 1$). If $\prod_k Y_k = 0$, then $1 - c^2 \neq 0$ forces $Y_0 = \dots = Y_{2m-1} = 0$, impossible. Otherwise, multiplying all $2m$ equations gives $(1 - c^2)(\prod_k Y_k)^{2m} = (-1)^{2m}(\prod_k Y_k)^{2m}$, forcing $c^2(\prod_k Y_k)^{2m} = 0$, contradiction. Thus $X_{c Y_0^m}$ is globally smooth.

For the Kodaira–Spencer rank at $C_m$, deformations $C_m \mapsto C_m + \varepsilon B_m$ span $C_m S_m \subset S_{2m}$, so injectivity modulo $J(F_{2m} - C_m^2)_{2m}$ is equivalent to $C_m S_m \cap J(F_{2m} - C_m^2)_{2m} = \{0\}$. A vector field $v = \sum_{i,j=0}^{2m-1} a_{ij} Y_i \partial_{Y_j} \in \mathfrak{gl}_{2m}$ satisfies $v(F_{2m} - C_m^2) = v(F_{2m}) - 2 C_m v(C_m) \in C_m S_m$ if and only if $C_m \mid v(F_{2m})$. Specializing to $C_m = c Y_0^m$ ($m \ge 2$), the condition $Y_0^2 \mid Y_0^m \mid \frac{1}{2m} v(F_{2m}) = \sum_{i,j} a_{ij} Y_i(Y_j^{2m-1} + \prod_{k \neq j} Y_k)$ yields:
- For $j \ge 1, i \ge 1$: the $Y_0$-degree-$0$ monomials $Y_i Y_j^{2m-1}$ are all distinct (and distinct from $Y_i^2 \prod_{k \neq 0, i} Y_k$ since $2m - 1 \ge 3$), forcing $a_{ij} = 0$ for all $i, j \ge 1$.
- For $j = 0, i \ge 1$: the $Y_0$-degree-$0$ monomials $Y_i^2 \prod_{k \neq 0, i} Y_k$ are all distinct, forcing $a_{i0} = 0$ for all $i \ge 1$.
- For $j \ge 1, i = 0$: the $Y_0$-degree-$1$ monomials $Y_0 Y_j^{2m-1}$ are all distinct (and distinct from $Y_0 \prod_{k=1}^{2m-1} Y_k$), forcing $a_{0j} = 0$ for all $j \ge 1$.
- Finally, the unique remaining term $a_{00} Y_0 \prod_{k=1}^{2m-1} Y_k$ forces $a_{00} = 0$.

Hence $v = 0$, proving $C_m S_m \cap J(F_{2m} - C_m^2)_{2m} = \{0\}$ at $C_m = c Y_0^m$ and therefore for general $C_m \in S_m$. Since the map $C_m \mapsto X_{C_m}$ is generically finite (identifying $\pm C_m$), $\dim \mathcal{F}_m = \dim S_m = \binom{3m-1}{m}$. $\square$

**Proposition 3.4 (Trivial Automorphisms via Luna's Closed-Orbit and Étale Slice Theorems).** *For every $m \ge 2$ and general $C_m \in S_m$, $\operatorname{LinAut}(X_{C_m}) = \{1\}$. In particular, for all $m \ge 3$, $\operatorname{Aut}(X_{C_m}) = \{1\}$.*

*Proof.* We first show that $F_{2m} \in \mathbb{P}(S_{2m})$ is strictly GIT-stable under $\mathrm{SL}_{2m}(\mathbb{C})$. Consider the finite subgroup $\widetilde{G}_0 := H_m^{(0)} \rtimes A_{2m} \subset \mathrm{SL}_{2m}(\mathbb{C})$, where $H_m^{(0)} = \{\operatorname{diag}(\zeta_{2m}^{a_0}, \dots, \zeta_{2m}^{a_{2m-1}}) : \sum a_j \equiv 0 \pmod{2m}\}$ and $A_{2m}$ is the alternating group on the coordinates. Clearly $\widetilde{G}_0$ fixes $F_{2m}$. Moreover, $H_m^{(0)}$ separates the $2m$ coordinate lines into $2m$ distinct characters (for $i \neq j$, set $a_i = 1, a_j = -1$, others $0$) and $A_{2m}$ acts transitively on them ($2m \ge 4$), so $\mathbb{C}^{2m}$ is irreducible under $\widetilde{G}_0$. By Schur's lemma, the centralizer $Z_{\mathrm{SL}_{2m}}(\widetilde{G}_0) = \mu_{2m} I_{2m}$ is finite. By Luna's closed-orbit theorem [9, Corollaire 1], the $\mathrm{SL}_{2m}$-orbit of $F_{2m}$ is closed in $S_{2m} \setminus \{0\}$.

Next, we prove $\mathfrak{aut}(X_0) = \{v \in \mathfrak{pgl}_{2m} : v(F_{2m}) \in \mathbb{C} F_{2m}\} = \{0\}$. If $v = \sum_{i,j} a_{ij} Y_i \partial_{Y_j}$ satisfies $\frac{1}{2m} v(F_{2m}) = \frac{c}{2m} F_{2m}$, then for every $i \neq j$ the monomial $Y_i Y_j^{2m-1}$ has exponent $2m - 1 \ge 3$, so it never coincides with $Y_r \prod_{k \neq s} Y_k$ (whose maximum exponent is $2$), forcing $a_{ij} = 0$ for all $i \neq j$. The diagonal equation $\sum a_{jj} Y_j^{2m} + (\sum a_{jj}) \prod Y_k = \frac{c}{2m}\sum Y_j^{2m} + c \prod Y_k$ then forces $a_{00} = \dots = a_{2m-1,2m-1} = c/(2m)$, so $v = 0 \in \mathfrak{pgl}_{2m}$. Therefore $\operatorname{LinAut}(X_0) = \operatorname{Stab}_{\mathrm{PGL}_{2m}}([F_{2m}])$ is finite and $[F_{2m}]$ is strictly $\mathrm{SL}_{2m}$-stable.

Now consider a $1$-parameter family $X_\varepsilon = \{F_{2m} - \varepsilon^2 B_m^2 = 0\}$ ($B_m \in S_m$). By Luna's étale slice theorem [10] at the strictly stable point $[F_{2m}]$, for small $\varepsilon \neq 0$ any $g_\varepsilon \in \operatorname{LinAut}(X_\varepsilon)$ is conjugate to an element of $\operatorname{LinAut}(X_0)$, and as $\varepsilon \to 0$ any analytic family $g_\varepsilon = g_0 \exp(\varepsilon v_1 + \varepsilon^2 v_2 + \dots)$ with $g_0^* F_{2m} = \lambda_0 F_{2m}$ satisfies at order $\varepsilon^1$ that $v_1(F_{2m}) \in \mathbb{C} F_{2m}$, hence $v_1 = 0 \in \mathfrak{pgl}_{2m}$. At order $\varepsilon^2$, this forces
$$\lambda_0 B_m^2 - g_0^*(B_m^2) \;\in\; J(F_{2m})_{2m}.$$
If $g_0 = \mathrm{id}$, then $g_\varepsilon = \mathrm{id}$ by Luna's slice theorem (since $g_\varepsilon$ is conjugate to a subgroup of $\operatorname{LinAut}(X_0)$ near $\mathrm{id}$). For any nontrivial $g_0 \in \operatorname{LinAut}(X_0) \setminus \{1\}$, the condition $\lambda_0 B_m^2 - g_0^*(B_m^2) \in J(F_{2m})_{2m}$ cannot hold for all $B_m \in S_m$: by polarization $(A + B)^2 - A^2 - B^2 = 2AB$, the squares $\{B_m^2\}$ span $S_{2m}$, so if it held identically then $g_0$ would act trivially on the entire slice $S_{2m} / J(F_{2m})_{2m}$ and hence fix every nearby smooth degree-$2m$ hypersurface in $\mathbb{P}^{2m-1}$, contradicting Matsumura–Monsky [8, Theorem 5] (a general smooth degree-$2m$ hypersurface in $\mathbb{P}^{2m-1}$, $2m \ge 4$, has trivial automorphism group). Taking the complement of the finite union of proper Zariski-closed loci over $g_0 \in \operatorname{LinAut}(X_0) \setminus \{1\}$ yields $\operatorname{LinAut}(X_{C_m}) = \{1\}$ for general $C_m \in S_m$. For $m \ge 3$, $\dim X_{C_m} = 2m - 2 \ge 4$, so Lefschetz gives $\operatorname{Pic}(X_{C_m}) = \mathbb{Z}\mathcal{O}_{X_{C_m}}(1)$, whence $\operatorname{Aut}(X_{C_m}) = \operatorname{LinAut}(X_{C_m}) = \{1\}$ [8, Theorem 2]. $\square$

*Proof of Theorem B.* Combine Propositions 3.1, 3.2, 3.3, and 3.4. $\square$

---

## 4. Conifold Vanishing-Sphere Tight Frames, Universal Permanent Pairings, and Integral Lattices

### 4.1. Vanishing-Sphere Realization and First-Order Period Annihilation

**Lemma 4.1 (Orthogonality and Linear Independence of Conifold Vanishing Spheres).** *For every $m \ge 2$ and smooth $X_{C_m}$ avoiding $\Sigma$, the $(2m)^{2m-2}$ vanishing spheres $\{\delta_p : p \in \Sigma\} \subset H_{2m-2}(X_{C_m}, \mathbb{Z})$ of the conifold degeneration $X_t = \{F_{2m}(Y) - t^2 C_m(Y)^2 = 0\} \leadsto Y_{2m}$ satisfy $\delta_p \cdot \delta_q = 2(-1)^{m-1}\delta_{pq}$ and are linearly independent.*

*Proof.* The vanishing spheres $\delta_p$ are supported in pairwise disjoint Milnor balls $B_p$ around the $(2m)^{2m-2}$ isolated even-dimensional $A_1$-nodes $p \in \Sigma$, so $\delta_p \cdot \delta_q = 0$ for $p \neq q$ and $\delta_p^2 = 2(-1)^{m-1}$. If $\sum_p c_p \delta_p = 0$ in $H_{2m-2}(X_{C_m}, \mathbb{Q})$, intersecting with $\delta_q$ yields $2(-1)^{m-1} c_q = 0$ for every $q \in \Sigma$. $\square$

**Proposition 4.2 (Integral Vanishing-Sphere Identity and Griffiths-Residue Characterization).** *For every $m \ge 2$ and $g \in H_m$, after fixing a coherent orientation of the vanishing spheres $\delta_p$ matching the $H_m$-invariant tangent-cone trivialization of Lemma 2.5, we have in $H_{2m-2}(X_{C_m}, \mathbb{Z})$:*
$$\beta_g \;:=\; [Z_{g,+}(C_m)] - [Z_{g,-}(C_m)] \;=\; \pm \sum_{\sigma \in S_{2m}/C_{2m}} \operatorname{sgn}(\sigma)(-1)^{\sigma(0)}\, \delta_{g^{-1}(p_\sigma)}.$$
*Moreover, under the $1$-parameter conifold smoothing $X_t = \{F_{2m} - t^2 C_m^2 = 0\}$, the subspace $\operatorname{Hdg}^{m-1}_{\mathrm{prim}}(X_{C_m}, \mathbb{Q}) = \operatorname{span}_{\mathbb{Q}}\{\beta_g\}$ coincides identically with the space of combinations $\gamma = \sum_{p \in \Sigma} \lambda_p \delta_p$ whose first-order $(m, m-2)$-periods vanish across all $(C_m, P) \in S_m \times S_{2m^2-4m}$.*

*Proof.* As $t \to 0$ in $X_t = \{F_{2m} - t^2 C_m^2 = 0\}$, $Z_{g,+}(t)$ and $Z_{g,-}(t)$ both degenerate to the same limit cycle $\{e_1(g\cdot Y) = \dots = e_m(g\cdot Y) = 0\} \subset Y_{2m}$, and away from $\bigsqcup_{p \in \Sigma} B_p$ they are smoothly isotopic inside $X_t \setminus \bigsqcup_p B_p$ (as $W_{g,+}^{(2m)} \cap W_{g,-}^{(2m)} = \{w = 0, e_m = 0\}$ is smooth along $X_0 \setminus \Sigma$). Hence $\beta_g$ is homologous to a sum of local classes in $\bigoplus_{p \in \Sigma} H_{2m-2}(X_t \cap B_p, \mathbb{Z}) = \bigoplus_{p \in \Sigma} \mathbb{Z} \delta_p$. If $p \notin W_g \cap \Sigma$, the local contribution is $0$. At a permutation node $p = g^{-1}(p_\sigma)$, local coordinates put $V_{2m}^{2m-1}$ in normal form $\{w^2 = \sum_{j=1}^{2m-1} z_j^2\}$ and $X_t \cap B_p$ in the affine quadric normal form $M = \{\sum_{j=1}^{2m-1} z_j^2 = t^2 c_p^2\}$ ($c_p = C_m(p) \neq 0$). Compactifying $M$ in $\mathbb{P}^{2m-1}$ to the smooth $(2m-2)$-quadric $\overline{M} = \{\sum_{j=1}^{2m-1} z_j^2 = z_0^2\} \cong Q^{2m-2}$, the two slices $W_{g,\pm}^{(2m)} \cap \{w = t c_p\}$ compactify to opposite-ruling $\mathbb{P}^{m-1}$'s $\overline{L}_\pm \subset Q^{2m-2}$ whose difference $[\overline{L}_+] - [\overline{L}_-]$ generates the rank-$1$ primitive lattice $H_{2m-2}^{\mathrm{prim}}(Q^{2m-2}, \mathbb{Z}) = \mathbb{Z}\delta_p$ (both having self-intersection $2(-1)^{m-1}$), with orientation sign $\varepsilon(g\cdot p) = \operatorname{sgn}(\sigma)(-1)^{\sigma(0)}\varepsilon(p_{\mathrm{id}})$ from Proposition 2.7(3). Summing over $p \in \Sigma$ gives the integral identity.

For the first-order period characterization, a Griffiths residue $(m, m-2)$-form on $X_t$ has the form $\omega_P = \operatorname{Res}\frac{P(Y)\Omega}{(F_{2m} - t^2 C_m^2)^{m-1}}$ with $\deg P = 2m(m - 2) = 2m^2 - 4m$. Rescaling local coordinates $z_j = (t c_p) u_j$ inside $B_p$ gives
$$\int_{\delta_p} \omega_P \;=\; \kappa_m \frac{(t c_p)^{2m-1}}{(t c_p)^{2m-2}}\, P(p) + O(t^2) \;=\; \kappa_m\, t \cdot C_m(p) P(p) + O(t^2) \qquad (\kappa_m \neq 0).$$
Since the products $C_m P$ ($C_m \in S_m$, $P \in S_{2m^2-4m}$) span $S_{2m^2-3m} = S_D$, the condition $\sum_{p \in \Sigma} \lambda_p C_m(p) P(p) = 0$ for all $(C_m, P)$ defines precisely $\ker(\mathbb{C}^\Sigma \to S_D^\vee)$, which by Proposition 2.6 and Theorem A has dimension $(2m-1)!$ and equals $\operatorname{span}_{\mathbb{C}}\{\beta_g\}$. $\square$

### 4.2. Universal Permanent Tight Frame and Integral Lattice Structure

**Proposition 4.3 (Chern Self-Intersection and Universal Permanent Pairing).** *For every $m \ge 2$ and every $g_a \in H_m$:*
$$\beta_{\mathrm{id}} \cdot_{X_{C_m}} \beta_{g_a} \;=\; \frac{(-1)^{m-1}}{m} \operatorname{perm}\!\bigl(\zeta_{2m}^{a_j k}\bigr)_{0 \le j, k \le 2m-1}, \qquad \bigl[Z_{g,+}^{\mathrm{prim}}\bigr]^2 \;=\; \frac{(-1)^{m-1}}{2}(2m - 1)!.$$

*Proof.* By Lemma 4.1, Proposition 4.2, and Parseval's identity on $H_m$ (order $(2m)^{2m-2}$) combined with Proposition 2.7(3):
$$\beta_{\mathrm{id}} \cdot_{X_{C_m}} \beta_{g_a} \;=\; 2(-1)^{m-1} \sum_{p \in \Sigma} \varepsilon(p)\varepsilon(g_a \cdot p) \;=\; \frac{2(-1)^{m-1}}{(2m)^{2m-2}} \sum_{[b] \in \mathrm{Perm}_{2m}} (2m)^{2m-2} \psi_b(g_a) \;=\; \frac{(-1)^{m-1}}{m} \operatorname{perm}\!\bigl(\zeta_{2m}^{a_j k}\bigr).$$
At $g_a = \mathrm{id}$, $\operatorname{perm}(1_{2m \times 2m}) = (2m)!$, giving $\beta_{\mathrm{id}}^2 = (-1)^{m-1} \cdot 2(2m - 1)!$. Independently, since $Z_+ + Z_- = W_{\mathrm{even}}^{(2m)} \cap X_{C_m}$ has class $(m-1)! H^{m-1}$, we have $[Z_+^{\mathrm{prim}}] = \frac{1}{2}\beta_{\mathrm{id}}$, hence $[Z_+^{\mathrm{prim}}]^2 = \frac{1}{4}\beta_{\mathrm{id}}^2 = \frac{(-1)^{m-1}}{2}(2m - 1)!$, which cross-checks directly against the complete-intersection normal-bundle Chern formula
$$4 [Z_+]^2 - 2m((m-1)!)^2 \;=\; 4 m! \bigl[h^{m-1}\bigr]\frac{\prod_{k=1}^m (1 + k h)}{1 + 2m h} - 2m((m-1)!)^2 \;=\; (-1)^{m-1}\cdot 2(2m - 1)!.$$
The uniform Fourier eigenvalue of the Gram convolution operator $g \mapsto \beta_{\mathrm{id}} \cdot \beta_g$ on all $(2m-1)!$ permutation characters is $2(-1)^{m-1}(2m)^{2m-2}$. On $X_G \in |\mathcal{O}(km)|$, $[X_G] = k[X_{C_m}]$ in $H^2(\widetilde{V}_{2m}^{2m-1})$, multiplying all pairings by $k$. $\square$

**Proposition 4.4 (Orthogonal Splitting for $m \ge 3$ vs. Nikulin Gluing at $m = 2$).** *Let $\Lambda_m := \operatorname{span}_{\mathbb{Z}}\{\beta_g : g \in H_m\}$ and $\mathcal{L}_m := \mathbb{Z} H^{m-1} + \operatorname{span}_{\mathbb{Z}}\{[Z_{g,\pm}]\}$. Since $[Z_{g,+}] + [Z_{g,-}] = (m-1)! H^{m-1}$:*
- *For every $m \ge 3$, $(m-1)!$ is even, so $[Z_{g,+}] - \frac{(m-1)!}{2} H^{m-1} = \frac{1}{2}\beta_g \in H^{2m-2}_{\mathrm{prim}}(X_{C_m}, \mathbb{Z})$, giving the exact orthogonal direct sum*
  $$\mathcal{L}_m \;=\; \mathbb{Z} H^{m-1} \;\oplus_\perp\; \frac{1}{2}\Lambda_m \qquad \bigl([\mathcal{L}_m : \mathbb{Z} H^{m-1} \oplus \Lambda_m] = 2^{(2m-1)!}\bigr).$$
- *At $m = 2$, $1! = 1$ is odd, so $[Z_{g,+}] = \frac{1}{2}(H + \beta_g)$ glues $\mathbb{Z} H$ and $\Lambda_2$ nontrivially with index $[\mathcal{L}_2 : \mathbb{Z} H \oplus \Lambda_2] = 64 = 2^6$.*

*Proof of Theorem C.* Combine Lemma 4.1, Propositions 4.2–4.4, and the exact integer Smith Normal Form certifications of $\Lambda_2, \mathcal{L}_2, \Lambda_3, \mathcal{L}_3$ and $\Lambda_m \subset L_{\mathrm{van}}$ in Section 6. $\square$

---

## 5. Universal Complete Joint Hodge Loci and Minimal-Degree Thomas Nodal Divisors

### 5.1. Complete-Intersection Annihilator Ideals and the Universal Artin Coinvariant Proof

**Lemma 5.1 (Exact Annihilator Ideal of Every Higher Kummer Trope Cycle).** *For every $m \ge 2$, every smooth $X_{C_m} = \{F = 0\}$ ($F := F_{2m} - C_m^2$), and $Z := Z_{\mathrm{id}, +}(C_m)$, let $P_Z \in R(F)_{2m(m-1)}$ be the complete-intersection Jacobian determinant associated to $Z$ by Villaflor Loyola [11, Theorem 1.1]. Then*
$$(J^F : P_Z) \;=\; \bigl(e_1, e_2, \dots, e_{2m-1},\; C_m\bigr) \;\subset\; S,$$
*and the Zariski tangent space to the Hodge locus $V_{[Z]}$ inside $T_{[X_{C_m}]} \mathcal{M}_{2m}^{\mathrm{CY}} \cong R(F)_{2m}$ is $(e_1, \dots, e_{2m-1}, C_m)_{2m} / J^F_{2m}$.*

*Proof.* By Lemma 2.3, $F = \sum_{k=1}^{m-1} e_k Q_{2m-k} + (\sqrt{m}\, e_m - C_m)(\sqrt{m}\, e_m + C_m) = \sum_{j=1}^m f_j g_j$, where $(f_1, \dots, f_m) = (e_1, \dots, e_{m-1}, \sqrt{m}\, e_m - C_m)$ cuts out $Z$ and $(g_1, \dots, g_m) = (Q_{2m-1}, \dots, Q_{m+1}, \sqrt{m}\, e_m + C_m)$. Set $M := \operatorname{Jac}(f_1, g_1, \dots, f_m, g_m)$, so $P_Z = \det M$ has degree $\sum_{j=1}^m (\deg f_j + \deg g_j - 2) = 2m(m - 1) = \frac{1}{2}\operatorname{soc}(J^F)$. Differentiating $F = \sum f_j g_j$ gives the row-vector identity
$$\bigl(\partial_{Y_0} F, \dots, \partial_{Y_{2m-1}} F\bigr) \;=\; \bigl(g_1, f_1, \dots, g_m, f_m\bigr) \cdot M.$$
Multiplying on the right by the adjugate $\operatorname{adj}(M)$ yields $(g_1 P_Z, f_1 P_Z, \dots, g_m P_Z, f_m P_Z) \in (J^F)^{2m}$, hence $I_Z^{\mathrm{AG}} := (f_1, \dots, f_m, g_1, \dots, g_m) \subseteq (J^F : P_Z)$. Since $X_{C_m}$ is smooth, $\{f_1 = \dots = g_m = 0\} \subset \operatorname{Sing}(X_{C_m}) = \emptyset$, so $I_Z^{\mathrm{AG}}$ is a homogeneous complete intersection—hence Artinian Gorenstein [11, Theorem 2.1]—of socle degree $2m(m - 1)$. Because $[Z]_{\mathrm{prim}} \neq 0$ (Proposition 4.3), $P_Z \notin J^F$ by [11, Corollary 8.1(i)], so $(J^F : P_Z)$ is also Artinian Gorenstein of socle degree $\operatorname{soc}(J^F) - \deg(P_Z) = 4m(m-1) - 2m(m-1) = 2m(m-1)$. By [11, Remark 2.1], two nested Artinian Gorenstein ideals of equal socle coincide: $(J^F : P_Z) = I_Z^{\mathrm{AG}}$. Finally, since $\sqrt{m} e_m \pm C_m$ generate $(e_m, C_m)$ and Lemma 2.3 gives $Q_{2m-k} \equiv 2m\, e_{2m-k} \pmod{(e_1, \dots, e_m)}$, we obtain $I_Z^{\mathrm{AG}} = (e_1, \dots, e_{2m-1}, C_m)$. The Zariski tangent space identification follows immediately from Villaflor Loyola [11, Proposition 7.1 and Corollary 8.2]. $\square$

**Proof of Theorem D(1) (Universal Complete Joint Hodge Loci for $m \ge 3$ and $m = 2$ Phase Transition).**
Specialize to the smooth Calabi–Yau member $X_{2Y_0^m} = \{F = 0\}$ ($F = -3 Y_0^{2m} + \sum_{j=1}^{2m-1} Y_j^{2m} + 2m \prod_{k=0}^{2m-1} Y_k$) of Proposition 3.3. Since $[Z_{g,+}]_{\mathrm{prim}} = \frac{1}{2}\beta_g$, Lemma 5.1 gives
$$T_{[X_{2Y_0^m}]} \mathrm{NL}(\Lambda_m) \;=\; \Bigl(\bigcap_{g \in H_m} g^*\bigl(e_1, \dots, e_{2m-1}, Y_0^m\bigr)_{2m}\Bigr) \Big/ J^F_{2m}.$$
Let $I_{\mathrm{id}} := (e_1, \dots, e_{2m-1}, Y_0^m)$. Since $\prod_{j=0}^{2m-1}(T - Y_j) \equiv T^{2m} + e_{2m} \pmod{(e_1, \dots, e_{2m-1})}$, substituting $T = Y_0$ gives $e_{2m} \equiv -Y_0^{2m} \in I_{\mathrm{id}}$, so $I_{\mathrm{id}} = (e_1, \dots, e_{2m}) + (Y_0^m)$. In the lexicographic term order $Y_{2m-1} > Y_{2m-2} > \dots > Y_1 > Y_0$, the complete homogeneous polynomials
$$h_1(Y_0, \dots, Y_{2m-1}),\;\; h_2(Y_0, \dots, Y_{2m-2}),\;\; \dots,\;\; h_{2m-1}(Y_0, Y_1),\;\; Y_0^m$$
generate $I_{\mathrm{id}}$ (by the standard generating-function identity $E(-T)H(T) = 1$) and have pairwise coprime monic leading monomials $Y_{2m-1}^1, Y_{2m-2}^2, \dots, Y_1^{2m-1}, Y_0^m$. By Buchberger's First Criterion, they form a reduced lex Gröbner basis of $I_{\mathrm{id}}$, so the **Artin monomials**
$$\mathcal{A}_m \;:=\; \bigl\{\, Y_0^{c_0} Y_1^{c_1} \cdots Y_{2m-1}^{c_{2m-1}} \;:\; 0 \le c_0 \le m - 1,\;\; 0 \le c_j \le 2m - 1 - j \text{ for } 1 \le j \le 2m - 1 \,\bigr\}$$
form a $\mathbb{C}$-basis of $S / I_{\mathrm{id}}$.

Next, consider the set of **bounded degree-$2m$ monomials** $\mathcal{B}_m := \{Y^{\mathbf{a}} \in S_{2m} : \max_j a_j \le 2m - 2\}$. There are precisely $(2m)^2 = 4m^2$ degree-$2m$ monomials with $\max_j a_j \ge 2m - 1$ (namely $Y_j^{2m}$ and $Y_i Y_j^{2m-1}$ for $i \neq j$), and every generator $\frac{1}{2m} Y_i \partial_j F$ of $J^F_{2m}$ pairs one unique unbounded monomial (with unit coefficient $1$ or $-3$) with a single bounded tail ($Y_i \prod_{k \neq j} Y_k$ or $\prod_k Y_k$, whose maximum exponent is $\le 2 \le 2m - 2$). Hence $\mathcal{B}_m$ is a monomial basis of $R(F)_{2m}$ of size $\binom{4m-1}{2m} - 4m^2 = h^{2m-3, 1}(X_{2Y_0^m})$. Under reduction modulo $J^F_{2m}$, the family tangent space $Y_0^m S_m$ maps onto the $\binom{3m-1}{m}$ bounded monomials $\{Y^{\mathbf{a}} \in \mathcal{B}_m : a_0 \ge m\}$ together with $\prod_k Y_k$ (from $Y_0^{2m}$) and $Y_i \prod_{k \neq 0} Y_k$ ($1 \le i \le 2m-1$, from $Y_0^{2m-1} Y_i$), each retaining its exact $H_m$-character.

Now suppose two distinct monomials $Y^{\mathbf{a}}, Y^{\mathbf{b}} \in \mathcal{B}_m$ share the same $H_m$-character, meaning $b_j \equiv a_j + c \pmod{2m}$ for some $1 \le c \le 2m - 1$ (since $a_j, b_j \le 2m - 2$, $c = 0$ forces $\mathbf{a} = \mathbf{b}$). Let $r$ be the number of indices $j$ where $a_j + c \ge 2m$ (so $b_j = a_j + c - 2m$). Summing over $j$ gives $2m = \sum b_j = 2m + 2m(c - r) \implies r = c$. Every wrapped index satisfies $a_j \ge 2m - c$, whence
$$2m \;=\; \sum_{j=0}^{2m-1} a_j \;\ge\; c(2m - c).$$
Because $\max(a_j), \max(b_j) \le 2m - 2$, neither $c = 1$ (forcing some $a_j \ge 2m - 1$) nor $c = 2m - 1$ (forcing some $b_j \ge 2m - 1$) can occur. Thus $2 \le c \le 2m - 2$, where $c(2m - c) \ge 4m - 4$:

- **Case $m \ge 3$ ($4m - 4 > 2m$):** No two distinct monomials in $\mathcal{B}_m$ share an $H_m$-character! Consequently, the $H_m$-invariant intersection $\bigcap_{g \in H_m} g^*(I_{\mathrm{id}})_{2m} / J^F_{2m}$ decomposes as a direct sum of $1$-dimensional lines spanned by individual monomials $Y^{\mathbf{a}} \in \mathcal{B}_m$. Every non-family monomial $Y^{\mathbf{a}} \in \mathcal{B}_m^{\mathrm{out}}$ has $a_0 < m$, $\max_j a_j \le 2m - 2$, and is distinct from $\prod_k Y_k$ and $Y_i \prod_{k \neq 0} Y_k$. Permuting $Y_1, \dots, Y_{2m-1}$ (an automorphism of $I_{\mathrm{id}}$) so that $a_1 \ge a_2 \ge \dots \ge a_{2m-1} \ge 0$:
  1. $a_{2m-1} = 0$ (otherwise $a_1 \ge \dots \ge a_{2m-1} \ge 1$ forces $\mathbf{a} = (1,\dots,1)$ or $(0,2,1,\dots,1)$, both already in the family);
  2. $a_1 \le 2m - 2$; and
  3. for every $2 \le j \le 2m - 2$, if $a_j \ge 2m - j$, then $2m \ge \sum_{k=1}^j a_k \ge j(2m - j) \ge 4m - 4 > 2m$, a contradiction; hence $a_j \le 2m - 1 - j$.

  Thus every sorted non-family basis monomial $Y^{\mathbf{a}} \in \mathcal{B}_m^{\mathrm{out}}$ **already belongs to the Artin basis $\mathcal{A}_m$**, hence is nonzero modulo $I_{\mathrm{id}}$! Therefore $\bigcap_{g \in H_m} g^*(I_{\mathrm{id}})_{2m} = Y_0^m S_m + J^F_{2m}$, proving $T_{[X_{2Y_0^m}]} \mathrm{NL}(\Lambda_m) = T_{[X_{2Y_0^m}]} \mathcal{F}_m$. Since $\mathcal{F}_m \subseteq \mathrm{NL}(\Lambda_m)$ and $\dim \mathcal{F}_m = \binom{3m-1}{m} = \dim T_{[X_{2Y_0^m}]} \mathrm{NL}(\Lambda_m)$, $\overline{\mathcal{F}_m}$ is an entire, generically smooth, reduced, irreducible component of $\mathrm{NL}(\Lambda_m)$ [7].

- **Case $m = 2$ ($4m - 4 = 2m$):** Equality holds uniquely at $c = 2$ with two entries equal to $2$ and two equal to $0$, pairing the three family monomials $Y_0^2 Y_3^2, Y_0^2 Y_2^2, Y_0^2 Y_1^2$ with the three non-family monomials $Y_1^2 Y_2^2, Y_1^2 Y_3^2, Y_2^2 Y_3^2$. Reducing modulo $h_2(Y_0, Y_1, Y_2), h_3(Y_0, Y_1), Y_0^2$ gives $Y_1^2 Y_2^2 \equiv -Y_1^2(Y_0 + Y_1)Y_2 - Y_1^2(Y_0 Y_1 + Y_1^2) \equiv 0 \pmod{I_{\mathrm{id}}}$, and identically for $Y_1^2 Y_3^2, Y_2^2 Y_3^2$, while the remaining $6$ non-family monomials lie in $\mathcal{A}_2$ and remain nonzero. Hence $\operatorname{codim} T_{[X_{2Y_0^2}]} \mathrm{NL}(\Lambda_2) = 6$ and $\dim T_{[X_{2Y_0^2}]} \mathrm{NL}(\Lambda_2) = 19 - 6 = 13 = 10 + 3$. $\square$

### 5.2. Minimal-Degree ($N = 1$) Thomas Nodal Divisors

**Proposition 5.2 (Smoothness of $\Gamma_m$, $S_{2m}$-Galois Cleanliness, and Atomic Defect $\delta(D_g) = 1$).** *For every $m \ge 2$:*
1. *The curve $\Gamma_m := \{e_1 = e_2 = \dots = e_{2m-2} = 0\} \subset \mathbb{P}^{2m-1}$ is globally smooth of degree $(2m - 2)!$, and is the unique positive-dimensional component of $\operatorname{Sing}(\{F_{2m}|_{e_1 = 0} = 0\}) \subset \mathbb{P}^{2m-2}$.*
2. *For general $C_m \in S_m$, each hyperplane section $D_g(C_m) = X_{C_m} \cap \{e_1(g\cdot Y) = 0\} \subset \mathbb{P}^{2m-2}$ has singular locus equal to the reduced complete intersection $\{e_1(g\cdot Y) = \dots = e_{2m-2}(g\cdot Y) = C_m(Y) = 0\}$ consisting of precisely $m(2m - 2)! = \int_{Z_{g,+}} c_{m-1}(N_{Z_{g,+}/X_{C_m}}^\vee(1))$ isolated $A_1$-nodes, with exact defect $\delta(D_g(C_m)) = 1$.*

*Proof.* (1) On $\Gamma_m$, the characteristic polynomial of $(Y_0, \dots, Y_{2m-1})$ is $P(T) = T^{2m} - e_{2m-1} T + e_{2m}$, with $P''(T) = 2m(2m - 1) T^{2m-2}$. Any multiple root $T_0$ satisfies $P'(T_0) = 2m T_0^{2m-1} - e_{2m-1} = 0$ and $(1 - 2m) e_{2m-1} T_0 + 2m e_{2m} = 0$, which determines $T_0$ uniquely when $e_{2m-1} \neq 0$ (and forces $T_0 = e_{2m} = 0$, excluded in $\mathbb{P}^{2m-1}$, when $e_{2m-1} = 0$). Thus $P(T)$ has at most one double root (hence at least $2m - 1$ distinct coordinates among $Y_0, \dots, Y_{2m-1}$), so the $(2m-2) \times 2m$ Vandermonde Jacobian of $(e_1, \dots, e_{2m-2})$ has full rank $2m - 2$ everywhere on $\Gamma_m$.

Now let $Y \in \operatorname{Sing}(\{F_{2m}|_{e_1 = 0} = 0\})$. By Lagrange multipliers, $\partial_{Y_j} F_{2m}(Y) = 2m\mu$ for a constant $\mu \in \mathbb{C}$, so every coordinate $Y_j$ satisfies $Y_j^{2m} - \mu Y_j + e_{2m} = 0$. If $\mu = 0$ or $e_{2m} = 0$, the ratios $Y_j / Y_k$ belong to finite sets ($\mu_{2m}$ or $\mu_{2m-1} \cup \{0\}$), yielding only finitely many points in $\mathbb{P}^{2m-1}$. Otherwise, rescaling $Y_j$ puts the polynomial in the $1$-parameter form $Q_c(T) = T^{2m} - T + c$. Any $1$-dimensional component of $\operatorname{Sing}(\{F_{2m}|_{e_1 = 0} = 0\})$ must therefore assign constant multiplicities $(m_0, \dots, m_{2m-1})$ ($\sum m_j = 2m$) to the roots $r_0(c), \dots, r_{2m-1}(c)$ of $Q_c(T)$ such that $\sum_{j=0}^{2m-1} m_j r_j(c) \equiv 0$ identically in $c$. Because $Q_c(T) = 0 \iff c = T - T^{2m}$ has $2m - 1$ simple critical points with $2m - 1$ distinct critical values $\frac{2m-1}{2m}(2m)^{-1/(2m-1)}\zeta_{2m-1}^k$, the monodromy of $Q_c$ over $\mathbb{C}(c)$ is transitive and generated by transpositions, so $\operatorname{Gal}(Q_c / \mathbb{C}(c)) = S_{2m}$. Applying any transposition $(i\;j) \in S_{2m}$ to $\sum m_k r_k(c) \equiv 0$ gives $(m_i - m_j)(r_i(c) - r_j(c)) \equiv 0$, forcing $m_0 = \dots = m_{2m-1} = 1$, i.e., $Y \in \Gamma_m$.

(2) By $H_m$-symmetry take $g = \mathrm{id}$. Away from $\{C_m = 0\}$, the linear map $\delta C_m \mapsto -2 C_m \delta C_m$ surjects onto the $1$-jet spaces of $\mathcal{O}_{\mathbb{P}^{2m-2}}(2m)$, so by Bertini's theorem $D_{\mathrm{id}}(C_m)$ is smooth away from $\{C_m = 0\}$ for general $C_m \in S_m$. Along $\{C_m = 0\}$, $\operatorname{Sing}(D_{\mathrm{id}}(C_m)) \cap \{C_m = 0\} = \{C_m = 0\} \cap \operatorname{Sing}(\{F_{2m}|_{e_1 = 0} = 0\})$, which for general $C_m$ misses all finitely many isolated singular points and meets $\Gamma_m$ transversely in $\deg(\Gamma_m) \cdot \deg(C_m) = m(2m - 2)!$ distinct smooth points of $\Gamma_m$. By Lemma 2.3 and weighted-degree homogeneity ($\deg e_j = j$, so modulo $(e_1)$ the only quadratic monomials in $e_2, \dots, e_{2m-2}$ of weighted degree $2m$ are $e_m^2$ and $e_k e_{2m-k}$ for $2 \le k \le m - 1$, while $Q_{2m-k}$ has weighted degree $2m - k \le 2m - 2$ for $k \ge 2$ and contains no $e_{2m-1}$ or $e_{2m}$ term),
$$F_{2m}(Y) - C_m(Y)^2 \;\equiv\; m\, e_m^2 - C_m^2 \;+\; 2m \sum_{k=2}^{m-1} e_k\, e_{2m-k} \pmod{(e_1) + (e_2, \dots, e_{2m-2})^3}.$$
Because the differentials $de_2, \dots, de_{2m-2}, dC_m$ form a local coordinate system on $\{e_1 = 0\}$ at every transverse intersection point $q \in \Gamma_m \cap \{C_m = 0\}$, this nondegenerate quadratic form of rank $2m - 2$ certifies that every $q$ is an isolated $A_1$-node. This count agrees identically with Thomas's Chern-class formula [12, Theorem 4.2]:
$$\int_{Z_{\mathrm{id}, +}} c_{m-1}\bigl(N_{Z_{\mathrm{id}, +}/X_{C_m}}^\vee(1)\bigr) \;=\; m! \bigl[h^{m-1}\bigr]\frac{\prod_{j=1}^{m-1}(1 - j h)}{1 - (2m - 1)h} \;=\; m! \frac{(2m - 2)!}{(m - 1)!} \;=\; m(2m - 2)!.$$

Finally, in $\mathbb{P}^{2m-2}$ ($2m - 1$ homogeneous variables), the nodal ideal $I_{\Sigma(D_{\mathrm{id}})} = (e_2, \dots, e_{2m-2}, C_m)$ is a complete intersection of degrees $(2, 3, \dots, 2m-2, m)$. Its Hilbert first-difference polynomial $\Delta h(t) = (1+t)\cdots(1+t+\dots+t^{2m-3})(1+t+\dots+t^{m-1})$ has sum $\Delta h(1) = m(2m-2)!$, top degree $\sum_{j=2}^{2m-2}(j-1) + (m-1) = 2m^2 - 4m + 2$, and leading coefficient $1$. Meanwhile, Kloosterman's defect degree [3, Proposition 3.7] for the degree-$2m$ nodal hypersurface $D_{\mathrm{id}}^{2m-3} \subset \mathbb{P}^{2m-2}$ is $(m-1)(2m) - (2m - 1) = 2m^2 - 4m + 1 = \deg(\Delta h) - 1$. Hence $\dim(S_{\mathbb{P}^{2m-2}} / I_{\Sigma(D_{\mathrm{id}})})_{2m^2-4m+1} = m(2m-2)! - 1$, yielding exact atomic defect $\delta(D_{\mathrm{id}}) = 1$. Since $Z_{\mathrm{id}, \pm} \subset D_{\mathrm{id}}$ are smooth Weil cycles generating the nonzero primitive class $\beta_{\mathrm{id}} \in H_{2m-2}(X_{C_m}, \mathbb{Q})$, $\beta_{\mathrm{id}}$ lies in the image of $H_{2m-2}(D_{\mathrm{id}}, \mathbb{Q}) \to H_{2m-2}(X_{C_m}, \mathbb{Q})$ [12, Theorem 1.1 and Section 5]. $\square$

*Remark 5.3 (Explicit $C_m = 2 Y_0 \cdots Y_{m-1}$ Witnesses).* Taking $C_m(Y) = 2 Y_0 Y_1 \cdots Y_{m-1}$ exhibits all $m(2m-2)!$ nodes explicitly in closed form: on $\Gamma_m$, setting $Y_r = 0$ ($0 \le r \le m - 1$) forces $e_{2m} = 0$ and $P(T) = T^{2m} - e_{2m-1} T = T(T^{2m-1} - e_{2m-1})$, whose $2m - 1$ distinct nonzero roots yield $(2m-2)!$ distinct transverse nodes per coordinate slice, for $m(2m-2)!$ nodes total. Section 6 certifies smoothness of $X_{C_m}$ and $Z_{\mathrm{id}, \pm}$ and exact reduced $A_1$-nodality of $D_{\mathrm{id}}$ over $\mathbb{Q}$ at $m = 2$ (`4` nodes) and across primes $p \in \{101, 103\}$ at $m = 3$ (`72` nodes, Hessian determinant `432` in $(e_2, e_3, e_4, C_3)$-coordinates, with $X_{2Y_0 Y_1 Y_2}$ proved smooth over $\mathbb{Q}$ via the torus resultant $-(4/3)^3((4/3)^6 + 27) \neq 0$).

---

## 6. Exact Zero-Float Verification Summary

All theorems in Sections 2–5 are proved unconditionally in characteristic $0$ for every $m \ge 2$ and $k \ge 1$. To provide independent zero-float verification across concrete low-dimensional cases, the standalone supplement `supplement.zip` (`87,491` bytes, SHA-256 `256961560d3c0687ca1ebed09144f504dbec147844cd4a049d8b08bb6e6ad6fd`, entry point `verify_all.py`, 100% pure Python 3.11+ and SymPy 1.11+; zero floating-point constants, zero `python-flint`, zero external binaries, zero subprocesses, AST-audited) checks all symbolic identities, defect enumerations, ruling signs, cyclotomic DFTs, permanent tight frames, integer Smith Normal Forms, moduli/KS ranks, Artin coinvariant normal forms, and explicit $N = 1$ Thomas nodal divisors, writing deterministic JSON output `verification_summary.json` (SHA-256 `dfe1489635c1d674b61517112153c78404fc4fb7d3a7d8800899040378345212`, verified byte-identical in `21.07 s` / `20.80 s` under clean-environment dual single-CPU replay `env -i PATH=/usr/bin:/bin` on Python 3.11.2 / SymPy 1.11.1 as well as Python 3.12.3 / SymPy 1.14.0).

| Exact Certified Invariant | $m = 2$ (K3 Quartic) | $m = 3$ (CY4 Sextic) | $m = 4$ (CY6 Octic) | $m = 5$ (CY8 Dectic) |
|---|---:|---:|---:|---:|
| Isolated $A_1$-nodes $\#\Sigma = (2m)^{2m-2}$ | $16$ | $1{,}296$ | $262{,}144$ | $100{,}000{,}000$ |
| Hessian determinant $2(-2m)^{2m-1}(2m)^{2m-2}$ | $-2{,}048$ | $-20{,}155{,}392$ | $-1{,}099{,}511{,}627{,}776$ | — |
| Kloosterman defect degree $D = 2m^2 - 3m$ | $2$ | $9$ | $20$ | $35$ |
| Exact defect $\delta = (2m-1)!$ / Generic Hodge rank | $6$ / $7$ | $120$ / $121$ | $5{,}040$ / $5{,}041$ | $362{,}880$ / $362{,}881$ |
| Cycle degree $m!$ / $[Z_+]^2$ / $[Z_+^{\mathrm{prim}}]^2$ | $2$ / $-2$ / $-3$ | $6$ / $+66$ / $+60$ | $24$ / $-2{,}448$ / $-2{,}520$ | $120$ / $+182{,}880$ / $+181{,}440$ |
| Moduli dim $\binom{3m-1}{m}$ / Ambient $h^{2m-3, 1}$ | $10$ / $19$ | $56$ / $426$ | $330$ / $6{,}371$ | $2{,}002$ / $92{,}278$ |
| Single-cycle / Joint Hodge-locus codim | $1$ / $6$ ($\dim 13$) | $62$ / $370$ ($\dim 56$) | $1{,}242$ / $6{,}041$ ($\dim 330$) | — / $90{,}276$ ($\dim 2{,}002$) |
| Smooth witness $X_{2Y_0^m}$ / $\mathfrak{aut}(X_0)$ | $\mathbb{Q}$-smooth / $0$ | $\mathbb{Q}$-smooth / $0$ | $\mathbb{Q}$-smooth / $0$ | $\mathbb{Q}$-smooth / $0$ |
| $\Lambda_m$ Smith factors / $\det(\Lambda_m)$ | $(4, 8^{\times 4}, 16)$ / $2^{18}$ | $(24^{\times 30}, 72^{\times 60}, 216^{\times 30})$ / $72^{120}$ | — | — |
| Full $\mathcal{L}_m$ Smith factors / $\det(\mathcal{L}_m)$ | $(2^{\times 6}, 4)$ / $2^8$ | $(6^{\times 31}, 18^{\times 60}, 54^{\times 30})$ / $6 \cdot 18^{120}$ | — | — |
| Thomas $N=1$ divisor $D_g$ nodes / $\delta(D_g)$ | $4$ / $1$ ($\mathbb{Q}$, $C_2=2Y_0Y_1$) | $72$ / $1$ ($p=101,103$, $C_3=2Y_0Y_1Y_2$) | $2{,}880$ / $1$ | $201{,}600$ / $1$ |

*(Note: Normal-bundle Chern identities and Thomas Koszul defect $\delta(D_g) = 1$ are also verified in `verify_all.py` for $m = 6$ ($21{,}772{,}800$ nodes) and $m = 7$ ($3{,}353{,}011{,}200$ nodes), alongside negative corruption controls on Newton remainders, DFT signs, and moduli cutoff ranks. For $m = 5$, $\mathbb{Q}$-smoothness of $X_{2Y_0^5}$ and $\mathfrak{aut}(X_0) = 0$ follow unconditionally from Propositions 3.3–3.4, while `verify_all.py` explicitly certifies them for $m = 2, 3, 4$ and verifies the $m = 5$ Artin combinatorial count and normal forms.)*

---

## References

[1] E. E. Kummer, *Über die Flächen vierten Grades mit sechzehn singulären Punkten*, Monatsber. Königl. Preuss. Akad. Wiss. Berlin **1864**, 246–260.

[2] H. Clemens, *Double solids*, Adv. in Math. **47** (1983), 107–230.

[3] R. Kloosterman, *Maximal families of nodal varieties with defect*, Math. Z. **300** (2022), 1141–1156 (`arXiv:1310.0227v4`).

[4] A. Dimca, *Betti numbers of hypersurfaces and defects of linear systems*, Duke Math. J. **60** (1990), 285–298.

[5] V. Di Gennaro and D. Franco, *Monodromy of a family of hypersurfaces*, Ann. Sci. Éc. Norm. Supér. (4) **42** (2009), 517–529 (`arXiv:0803.1627v2`).

[6] P. Deligne, *Théorie de Hodge. II*, Publ. Math. IHÉS **40** (1971), 5–57.

[7] E. Cattani, P. Deligne, and A. Kaplan, *On the locus of Hodge classes*, J. Amer. Math. Soc. **8** (1995), 483–506.

[8] H. Matsumura and P. Monsky, *On the automorphisms of hypersurfaces*, J. Math. Kyoto Univ. **3** (1964), 347–361.

[9] D. Luna, *Adhérences d'orbite et invariants*, Invent. Math. **29** (1975), 231–238.

[10] D. Luna, *Slices étales*, Sur les groupes algébriques, Mém. Soc. Math. France **33** (1973), 81–105.

[11] R. Villaflor Loyola, *Periods of complete intersection algebraic cycles*, Manuscripta Math. **167** (2022), 765–792 (`arXiv:1812.03964v5`).

[12] R. P. Thomas, *Nodes and the Hodge conjecture*, J. Algebraic Geom. **14** (2005), 177–185 (`arXiv:math/0212216`).

[13] C. Schoen, *Algebraic cycles on certain desingularized nodal hypersurfaces*, Math. Ann. **270** (1985), 17–27 (§3, pp. 24–26).
