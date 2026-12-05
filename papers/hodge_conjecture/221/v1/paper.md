# Codimension-$c$ Weighted Pfaffian Complete-Intersection Fourfolds: Polarization-Only Variational Hodge Conjecture, Fivefold Bloch Semiregularity, Very General Rational Hodge Conjecture, and Bounded-Codimension Atypical Hodge Loci


## 1. Introduction and Main Results

Let $X = \{F_1 = \dots = F_c = 0\} \subset \mathbb{P}^{4+c}$ ($c \ge 2$, $d_a = \deg F_a \ge 2$) be a smooth complex complete-intersection fourfold, and let $\gamma \in H^{2,2}_{\mathrm{prim}}(X, \mathbb{Q})$ be a nonzero primitive rational Hodge class. The **Variational Hodge Conjecture (VHC)** [1] asserts that if $\gamma$ is algebraic on $X$, then $\gamma$ remains algebraic along every deformation of $X$ preserving its Hodge type, i.e., along the local Hodge locus $(\mathrm{NL}(\gamma), [X])$. For hypersurfaces ($c = 1$), unconditional all-degree VHC results have been established for complete-intersection cycles by Dan [2], linear cycles by Movasati–Villaflor Loyola [3], complete-intersection cycles by Villaflor Loyola [4] and Kloosterman [5], while Dan–Kaur [6] proved Bloch semiregularity [1] for a fixed smooth subvariety inside hypersurfaces of sufficiently large degree. For complete-intersection fourfolds of codimension $c \ge 2$, however, two structural obstacles arise: (i) the Konno–Nagel–Terasoma bigraded Cayley Jacobian ring $R_{\mathrm{KN}}$ [7, 8, 9] is **not Artinian** (its $y$-degree-$0$ part is $S/(F_1,\dots,F_c)$), so hypersurface Artinian-duality arguments cannot be transplanted directly; and (ii) the singular locus of a Pfaffian hypersurface $Y = \{\operatorname{Pf}(M) = 0\} \subset \mathbb{P}^{4+c}$ has codimension $6$ (dimension $c - 2 \ge 0$), so $Y$ is singular for every $c \ge 2$ and restricting a bundle resolution from $Y$ requires controlling a cohomological spectral sequence.

In this paper, we overcome both obstacles simultaneously and establish a uniform, non-asymptotic, all-degree and all-codimension theory for **weighted Pfaffian complete-intersection fourfolds** $X_{d_1,\dots,d_c} \subset \mathbb{P}^{4+c}$ ($c \ge 2$, $r \ge 2$). The key geometric observation is that because $\operatorname{codim}_{\mathbb{P}^{4+c}} V(I_M) = 6$, smoothness of $X$ forces $V(I_M, F_2, \dots, F_c) = \emptyset \subset \mathbb{P}^{4+c}$: the auxiliary complete-intersection fivefold $B := V(F_2,\dots,F_c) \subset \mathbb{P}^{4+c}$ misses the rank-drop locus $V(I_M)$ completely, even though $Y = V(\operatorname{Pf}(M))$ is singular. Consequently:
1. By generic perfection of the Józefiak–Pragacz [10] and Kleppe–Laksov [11] grade-$6$ Gorenstein resolution, $S/I_M$ is Cohen–Macaulay Gorenstein of dimension $c - 1$, and $F_2,\dots,F_c$ form a regular sequence on $S/I_M$, making $A := S/(I_M + (F_2,\dots,F_c))$ **Artinian Gorenstein** of exact socle degree $\sigma = 2d_1 + s_0$ ($s_0 := \sum_{a=1}^c d_a - (5+c)$).
2. In $R_{\mathrm{KN}}$, an elementary degree-generation lemma proves $W \cdot V_1 = L_{(2,s_0)}$ for every multidegree except $(2,2)$, so **Hodge polarization $Q$ and Artinian Gorenstein duality of $A$ alone** yield $\dim K_W = 1$ and exact tangent rigidity $T_{\mathrm{Hdg}}(\eta_X) = W$ without invoking Jacobian-ring duality on $R_{\mathrm{KN}}$.
3. Running three exact sheaf sequences directly on the ACM complete-intersection fivefold $B = V(F_2,\dots,F_c)$ (and pushing into $\mathbb{P}^{4+c}$ via the Koszul resolution of $\mathcal{O}_B$ for GRR) identifies $H^1(Z, N_{Z/X}) \cong H^2(X, \operatorname{End}_0(\mathcal{E})) \cong A_{d_1}$ uniformly across all weights, degrees, and codimensions $c \ge 2$.
4. Because $F_2,\dots,F_c$ of degrees $d_2,\dots,d_c \ge d_1 + 1$ cannot alter $F_1$ by equation-basis changes, $\operatorname{codim} W = [t^{d_1}](H_b(t)/(1-t)^{c-1})$ is **strictly constant** as $d_2,\dots,d_c \to \infty$ while $h^{3,1} + h^{4,0}$ diverges polynomially—producing infinitely many bounded-codimension, arbitrarily high-gap atypical Hodge-locus components.

### 1.1 Formal Setup

**Definition 1.1 (Weighted Pfaffian Complete-Intersection Fourfold and Associated ACM Bundle).**
Fix an integer $c \ge 2$, set $N := 4 + c$, and let $S = \mathbb{C}[x_0, \dots, x_N]$ be the homogeneous coordinate ring of $\mathbb{P}^N$. Let $r \ge 2$ be an integer and let $b = (b_1, \dots, b_{2r}) \in (\frac{1}{2}\mathbb{Z}_{>0})^{2r}$ with $b_1 \le \dots \le b_{2r}$ be a **valid Pfaffian weight vector**, meaning that all $2b_i \in \mathbb{Z}_{>0}$ have the same parity (so $b_i + b_j \in \mathbb{Z}_{\ge 1}$ for all $i < j$) and $d_1 := \sum_{i=1}^{2r} b_i \ge 2$. Note that automatically
$$d_1 - b_i - b_j = \sum_{k \notin \{i, j\}} b_k \ge r - 1 \ge 1 \qquad (\forall\, 1 \le i < j \le 2r),$$
so every sub-maximal Pfaffian cofactor has strictly positive degree (the boundary condition $2b_{2r} \ge d_1$ affects only higher syzygy shifts, never producing degree-$0$ cofactors). Fix integers $d_2, \dots, d_c \ge 2$, and set
$$s_0 := \sum_{a=1}^c d_a - (N + 1) = \sum_{a=1}^c d_a - (5 + c), \qquad D := \prod_{a=2}^c d_a.$$
Choose $\ell \in \frac{1}{2}\mathbb{Z}$ with $\ell \equiv b_i \pmod{\mathbb{Z}}$ and put $V_{\mathbb{P}^N}(\ell) := \bigoplus_{i=1}^{2r} \mathcal{O}_{\mathbb{P}^N}(\ell + b_i)$, $V_{\mathbb{P}^N}^*(\ell) := \bigoplus_{i=1}^{2r} \mathcal{O}_{\mathbb{P}^N}(\ell - b_i)$. A **weighted Pfaffian complete-intersection fourfold** of type $(b; d_2, \dots, d_c)$ is a **smooth** complete intersection
$$X = \{F_1 = \operatorname{Pf}(M) = 0,\; F_2 = 0,\; \dots,\; F_c = 0\} \subset \mathbb{P}^{4+c},$$
where $M \colon V_{\mathbb{P}^N}^*(\ell) \to V_{\mathbb{P}^N}(\ell)$ is a skew-symmetric morphism ($M_{ij} = -M_{ji} \in S_{b_i+b_j}$, $M_{ii} = 0$) and $F_a \in S_{d_a}$ ($2 \le a \le c$). We write:
- $C_{ij} := \frac{\partial \operatorname{Pf}(M)}{\partial M_{ij}} \in S_{d_1 - b_i - b_j}$ ($1 \le i < j \le 2r$) for the **signed** sub-maximal $(2r-2)\times(2r-2)$ Pfaffian cofactors (differing from the unsigned deleted-row-and-column Pfaffians by alternating signs), and $I_M := (C_{ij} : 1 \le i < j \le 2r) \subset S$;
- $G := (F_2, \dots, F_c) \subset S$, $B := V(G) \subset \mathbb{P}^N$, and $A := S / (I_M + G)$;
- $\mathcal{E} := \operatorname{coker}(M)|_X$ (locally free of rank $2$ on $X$ with $c_1(\mathcal{E}) = (2\ell + d_1)H$ by Propositions 2.1–2.2), and $\mathcal{E}_{\mathrm{norm}}$ for the **formal rational twist** of $\mathcal{E}$ by $-(\ell + d_1/2)H$ (which need not be an actual vector bundle when $\ell + d_1/2 \notin \mathbb{Z}$), defined cohomologically by $\operatorname{ch}(\mathcal{E}_{\mathrm{norm}}) := e^{-(\ell + d_1/2)H} \operatorname{ch}(\mathcal{E}) \in H^{\mathrm{even}}(X, \mathbb{Q})$. Its primitive second Chern class $\eta_X := c_2(\mathcal{E}_{\mathrm{norm}})_{\mathrm{prim}} = c_2(\mathcal{E}) - \frac{c_2(\mathcal{E}) \cdot H^2}{d_1 D} H^2 \in H^{2,2}_{\mathrm{prim}}(X, \mathbb{Q})$ is independent of $\ell$ and is an honest rational algebraic cycle class in $\mathrm{CH}^2(X)_{\mathbb{Q}}$ (since shifting Chern roots by any rational multiple of $H$ alters $c_2$ only by a multiple of $H^2$).

When $r = 2$, $I_M$ is generated by the six entries of $M$ (a complete intersection), and for $d_1 = 2$ ($2b = (1^4)$), $F_1$ is a rank-$6$ quadric whose cokernel $\mathcal{E}$ is the pullback of a spinor bundle on $\operatorname{Gr}(2,4) \subset \mathbb{P}^5$ via projection from the $\mathbb{P}^{c-2}$ vertex, yielding complete-intersection ruling surfaces $Z = \mathbb{P}^{c+1} \cap B$. For $r \ge 3$ and general $(M, F_2, \dots, F_c)$, deleting one row and column of $M$ defines a Buchsbaum–Eisenbud [12] codimension-$3$ subscheme of $B$ with $2r - 1 \ge 5$ minimal generators (and, under regular restriction of $F_2,\dots,F_c$, a codimension-$(c+2)$ surface in $\mathbb{P}^{4+c}$ with $2r + c - 2$ minimal generators), which is **not** a complete intersection; throughout, "non-CI" refers to these associated codimension-$3$ Pfaffian surfaces rather than to the ambient complete-intersection fourfold $X$.

Denote by $H_b(t) \in \mathbb{Z}[t]$ the palindromic $h$-polynomial of degree $3d_1 - 6$ of the grade-$6$ Gorenstein ideal $I_M$ (Proposition 2.1), and define the Artinian **Hilbert series**
$$H_A(t) := H_b(t) \prod_{a=2}^c \frac{1 - t^{d_a}}{1 - t}, \qquad \deg H_A = 3d_1 - 6 + \sum_{a=2}^c (d_a - 1) = 2d_1 + s_0 =: \sigma.$$

### 1.2 Main Theorems

**Theorem A (Universal Positivity, Polarization-Only Tangent Rigidity, and All-Order Local VHC).**
*Let $X = \{\operatorname{Pf}(M) = F_2 = \dots = F_c = 0\} \subset \mathbb{P}^{4+c}$ ($c \ge 2$, $r \ge 2$) be any smooth weighted Pfaffian complete-intersection fourfold of type $(b; d_2, \dots, d_c)$.*
1. *(ACM Bundle, Artinian Gorenstein Quotient, and Positivity)* One has $B \cap V(I_M) = \emptyset$, $\operatorname{ht}(I_M) = 6$, and $A = S/(I_M + G)$ is Artinian Gorenstein of socle degree $\sigma = 2d_1 + s_0$ and Hilbert series $H_A(t)$. The cokernel $\mathcal{E} = \operatorname{coker}(M)|_X$ is a locally free rank-$2$ ACM vector bundle on $X$ with $c_1(\mathcal{E}) = (2\ell + d_1)H$ and formal normalized Chern character
   $$\operatorname{ch}(\mathcal{E}_{\mathrm{norm}}) = \frac{\sum_{i=1}^{2r} \sinh(b_i H)}{\sinh(d_1 H / 2)} - \eta_X \in H^{\mathrm{even}}(X, \mathbb{Q})$$
   (truncated to cohomological degrees $\le 8$), and $\eta_X = c_2(\mathcal{E}_{\mathrm{norm}})_{\mathrm{prim}} \in H^{2,2}_{\mathrm{prim}}(X, \mathbb{Q})$ has intersection self-pairing
   $$\int_X \eta_X \cup \eta_X = D \left(\frac{d_1^5}{45} - \frac{d_1^2 p_3}{9} + \frac{p_5}{5} - \frac{p_3^2}{9 d_1}\right) = \frac{\operatorname{length}_{\mathbb{C}}(A)}{d_1} > 0, \qquad p_m := \sum_{i=1}^{2r} b_i^m.$$
2. *(All-Order Local VHC and Smooth Reduced Marked Hodge Locus)* The marked local deformation space $(\operatorname{Def}(X), 0)$ is smooth with $H^1(X, T_X) \cong R_{\mathrm{KN},(1,0)}$ and $H^2(X, T_X) = 0$. Under the forgetful morphism $(M, F_2, \dots, F_c) \mapsto V(\operatorname{Pf}(M), F_2, \dots, F_c)$ into the smooth complete-intersection Hilbert locus $\mathcal{H}_{d_1,\dots,d_c}$ and local projection to $(\operatorname{Def}(X), 0)$, a small neighborhood of $(M, F_2, \dots, F_c)$ maps onto a smooth locally closed analytic germ $(B_M, 0) \subset (\operatorname{Def}(X), 0)$ of exact codimension
   $$\operatorname{codim}\bigl(B_M \subset \operatorname{Def}(X)\bigr) = \dim_{\mathbb{C}} A_{d_1} = [t^{d_1}] H_A(t).$$
   For every multidegree $(d_1, \dots, d_c)$—including boundary weights $2b_{2r} \ge d_1$, $r = 2$, and $(2,2)$ (where $\dim A_2 = 0$)—the marked local Hodge locus $(\mathrm{NL}(\eta_X), 0)$ is **smooth and reduced** and coincides with $(B_M, 0)$ as analytic and formal schemes:
   $$(\mathrm{NL}(\eta_X), 0) = (B_M, 0) \subset (\operatorname{Def}(X), 0).$$
   In particular, the **local Variational Hodge Conjecture holds unconditionally** at $(X, \eta_X)$.

**Theorem B (Uniform Complete-Intersection Bloch Semiregularity via the Fivefold $B$).**
*For every smooth weighted Pfaffian complete-intersection fourfold $X \subset B = V(F_2,\dots,F_c) \subset \mathbb{P}^{4+c}$ ($c \ge 2$, $r \ge 2$) and any smooth regular zero surface $Z = Z(s) \subset X$ of a section $s \in H^0(X, \mathcal{E}(m))$ (for any $m \in \mathbb{Z}$ admitting a smooth regular zero locus), relative to the chosen presentation and Pfaffian sign convention there are canonical isomorphisms*
$$H^1(Z, N_{Z/X}) \cong H^2(X, \operatorname{End}(\mathcal{E})) \cong H^2(X, \operatorname{End}_0(\mathcal{E})) \cong A_{d_1}$$
*compatible with the first-order complete-intersection obstruction maps $\operatorname{obs}_Z, \operatorname{obs}_{\mathcal{E}} \colon \bigoplus_{a=1}^c S_{d_a} \twoheadrightarrow A_{d_1}$ sending $(G_1, \dots, G_c) \mapsto [G_1] \bmod (I_M + G)_{d_1}$. Consequently, **Bloch's semiregularity map** $\pi \colon H^1(Z, N_{Z/X}) \to H^{1,3}(X)$ is **injective**, so $Z$ is semiregular in $X$ uniformly across all weights, degrees, and codimensions $c \ge 2$, with no asymptotic degree hypotheses.*

**Theorem C (Unconditional Rational Hodge Conjecture for Very General Members of Each Pfaffian Locus).**
*For every valid type $(b; d_2, \dots, d_c)$ with $c \ge 2$ and $(d_1, \dots, d_c) \neq (2, 2)$, the smooth Pfaffian complete-intersection locus $\mathcal{P}(b; d_2, \dots, d_c) \subset \mathcal{H}_{d_1,\dots,d_c}$ is non-empty (Proposition 2.3), the common Hodge annihilator $K_W = \{\beta \in V_2 : W \cdot \beta = 0\}$ is **one-dimensional** spanned by $\eta_X$, and by Cattani–Deligne–Kaplan [13] a **very general** member $X$ of the specified Pfaffian locus $\mathcal{P}(b; d_2, \dots, d_c)$ (outside a countable union of proper algebraic subvarieties of a smooth dense open subset of its closure in $\mathcal{H}_{d_1,\dots,d_c}$) satisfies*
$$\dim_{\mathbb{Q}} \operatorname{Hdg}^2_{\mathrm{prim}}(X, \mathbb{Q}) = 1, \qquad \operatorname{Hdg}^2(X, \mathbb{Q}) = \mathbb{Q} \cdot H^2 \oplus \mathbb{Q} \cdot c_2(\mathcal{E}_{\mathrm{norm}})_{\mathrm{prim}},$$
*hence the rational Hodge Conjecture holds in all degrees on $X$. In particular, this applies across all **29 labelled weighted Pfaffian types** spanning all **six projective Calabi–Yau complete-intersection fourfold types of codimension $c \ge 2$**—namely $(2,5)$, $(3,4)$, $(2,2,4)$, $(2,3,3)$, $(2,2,2,3)$, and $(2,2,2,2,2)$—comprising **11 non-CI ($r \ge 3$) Pfaffian types** (Table 5.1) and 18 complete-intersection/spinor ($r = 2$) types.*

*(The unique exception $(d_1, d_2) = (2,2)$ has $h^{3,1} = 0$, $h^{2,2}_{\mathrm{prim}} = 7$, and $\dim K_W = 7 \neq 1$; see Remark 3.2.)*

**Theorem D (Bounded-Codimension Atypical Hodge Loci).**
*For every smooth complete-intersection fourfold multidegree $(d_1,\dots,d_c) \neq (2,2)$ with $h^{3,1}(X) > 0$, generic big orthogonal monodromy [14, 15] implies that the connected derived generic Mumford–Tate group of $H^4_{\mathrm{prim}}(X, \mathbb{Q})$ is $\mathrm{SO}(H^4_{\mathrm{prim}})$ (with similitude group $\mathrm{GSO}(H^4_{\mathrm{prim}})$), so the locus fixing a single nonzero primitive $(2,2)$-class in the ambient period domain has codimension $h^{3,1}(X) + h^{4,0}(X)$.*
1. *(Bounded-Codimension Stabilization)* For any fixed valid weight vector $b$ ($r \ge 2$, $d_1 \ge 3$) and any codimension $c \ge 2$, whenever $d_2, \dots, d_c \ge d_1 + 1$, the codimension of the local Pfaffian branch is **strictly constant independent of $d_2, \dots, d_c$**:
   $$\operatorname{codim}\bigl(B_M \subset \operatorname{Def}(X)\bigr) = [t^{d_1}]\!\left(\frac{H_b(t)}{(1-t)^{c-1}}\right).$$
2. *(Infinite Quintic-Gap Non-CI Tower)* For $c = 2$ and $6 \times 6$ linear skew matrices ($2b = (1^6)$, $d_1 = 3$), the smooth non-CI Pfaffian complete-intersection fourfolds $X_{3, d_2} \subset \mathbb{P}^6$ exist for every $d_2 \ge 2$ and satisfy $\operatorname{codim} W = 7 < 8$ ($d_2 = 2$), $\operatorname{codim} W = 13 < 49$ ($d_2 = 3$), and **exact constant codimension $\operatorname{codim} W = 14$ for all $d_2 \ge 4$**, whereas
   $$h^{3,1}(X_{3,d_2}) + h^{4,0}(X_{3,d_2}) = \frac{27}{40}d_2^5 - \frac{13}{4}d_2^4 + \frac{61}{8}d_2^3 - \frac{33}{4}d_2^2 + \frac{31}{5}d_2 - 2 > 14 \qquad (\forall\, d_2 \ge 4).$$
   By infinitesimal Torelli for smooth complete-intersection fourfolds [7, 8], every $X_{3, d_2}$ ($d_2 \ge 2$)—as well as all 29 Calabi–Yau Pfaffian types of Table 5.1 (with single-class domain gaps $(h^{3,1} + 1) - \operatorname{codim} W \in [146, 356]$)—yields generically smooth, reduced, **atypical** Hodge-locus components in the sense of Baldi–Klingler–Ullmo [16], with intrinsic atypicality gap bounded below by the quintically growing single-class defect $\delta_{\mathrm{BKU}}(Z) \ge P(d_2) - 14 = \Theta(d_2^5)$ at fixed codimension $14$ ($d_2 \ge 4$).

### 1.3 Claim Ledger and Scope Clarification

| Claim | Status | Mechanism / Source |
|---|---|---|
| Theorem A(1): $A$ Artinian Gorenstein, $\operatorname{ch}(\mathcal{E}_{\mathrm{norm}})$, $\int_X \eta_X^2 = \operatorname{length}(A)/d_1 > 0$ | **Proved here** (§2) | Józefiak–Pragacz [10], Kleppe–Laksov [11], GRR on $X \hookrightarrow \mathbb{P}^{4+c}$ |
| Proposition 2.3: Unconditional non-emptiness of $\mathcal{P}(b; d_2,\dots,d_c)$ for all valid $b$, $c \ge 2$, $d_a \ge 2$ | **Proved here** (§2.3) | Global generation + transversality in $\mathbb{P}^5$ + projective cone + Bertini |
| Theorem A(2): Unobstructed $\operatorname{Def}(X)$, polarization-only $\dim K_W = 1$ ($\neq (2,2)$), $T_{\mathrm{Hdg}}(\eta_X) = W$, local VHC | **Proved here** (§3) | Degree-generation lemma + Hodge polarization + Hilbert constant-rank |
| Theorem B: $H^1(N_{Z/X}) \cong H^2(\operatorname{End}_0(\mathcal{E})) \cong A_{d_1}$ and uniform Bloch semiregularity | **Proved here** (§4) | Three sequences on ACM fivefold $B = V(F_2,\dots,F_c)$ + explicit Čech proof |
| Theorem C: Very general rational HC on each $\mathcal{P}(b; d_2,\dots,d_c)$ ($\neq (2,2)$) incl. 29 CY4 labelled types | **Proved here** (§5.1) | $\dim K_W = 1$ + Cattani–Deligne–Kaplan [13] on smooth dense open of $\overline{\mathcal{P}}$ |
| Theorem D: Bounded-codimension stabilization & infinite quintic-gap atypicality for $X_{3, d_2}$ | **Proved here** (§5.2) | Exact $H_A(t)$ + Hirzebruch $\chi_y$ + Deligne–Beauville [14, 15] + [7, 8] + BKU [16] |
| $r = 2$ rank-$6$ five-quadrics $(2^5) \subset \mathbb{P}^9$ locus ($\dim 145$ in $151$, $\delta = 2\eta_X$, $\delta^2 = 32$) | **Prior + strengthened** | Geometry & generic HC in [17] (`hodge_conjecture_199/v1`, Thm. C); local VHC, Bloch semiregularity, and codim-$6$ atypicality proved here |
| Rational HC for arbitrary (non-Pfaffian) smooth Calabi–Yau and general-type CI fourfolds | **Open** | Theorems A–C apply to Pfaffian loci $\mathcal{P}(b; d_2,\dots,d_c)$, not arbitrary $X_{d_1,\dots,d_c}$ |

---

## 2. Commutative Algebra of $A = S/(I_M + G)$, GRR Positivity, and Existence

### 2.1 Smoothness, Grade-$6$ Resolution, and Artinian Gorensteinness

**Proposition 2.1.** *Let $X = \{\operatorname{Pf}(M) = F_2 = \dots = F_c = 0\} \subset \mathbb{P}^{4+c}$ be a smooth weighted Pfaffian complete-intersection fourfold. Then:*
1. $B \cap V(I_M) = \emptyset \subset \mathbb{P}^{4+c}$, $\operatorname{ht}(I_M) = 6$, and $\mathcal{E} = \operatorname{coker}(M)|_X$ is locally free of rank $2$ on $X$.
2. $S/I_M$ is Cohen–Macaulay Gorenstein of Krull dimension $c - 1$, $F_2, \dots, F_c$ form a regular sequence on $S/I_M$, and $A = S/(I_M + G)$ is Artinian Gorenstein of socle degree $\sigma = 2d_1 + s_0$ and Hilbert series
   $$H_A(t) = H_b(t) \prod_{a=2}^c \frac{1 - t^{d_a}}{1 - t},$$
   where $H_b(t) = (1 - t)^{-6} N_b(t)$ is the palindromic $h$-polynomial of degree $3d_1 - 6$ defined by the Józefiak–Pragacz numerator
   $$N_b(t) = 1 + t^{3d_1} + \sum_{\substack{1 \le i,j \le 2r \\ (i,j) \neq (1,1)}} \bigl(t^{d_1 + b_i - b_j} + t^{2d_1 - b_i + b_j}\bigr) - \sum_{1 \le i < j \le 2r} \bigl(t^{d_1 - b_i - b_j} + t^{2d_1 + b_i + b_j}\bigr) - \sum_{1 \le i \le j \le 2r} \bigl(t^{d_1 + b_i + b_j} + t^{2d_1 - b_i - b_j}\bigr)$$
   (character-theoretically deleting one diagonal copy of $t^{d_1} + t^{2d_1}$ for trace-free endomorphisms, leaving $4r^2 - 1$ pairs).

*Proof.* By the Jacobi–Pfaffian derivative identity $\partial_{x_k} F_1 = \sum_{i<j} (\partial_{x_k} M_{ij}) C_{ij}$, every partial derivative of $F_1$ lies in $I_M$, and $F_1 \in I_M$ by Euler's identity. Hence any point $p \in B \cap V(I_M)$ lies on $X$ and satisfies $dF_1(p) = 0$, contradicting smoothness of $X$. Thus $V(I_M + G) = \emptyset \subset \mathbb{P}^{4+c}$, so $\operatorname{ht}(I_M + G) = 5 + c$. Since $G$ has $c - 1$ generators and any specialized sub-maximal Pfaffian ideal has height at most its generic height $\binom{4}{2} = 6$ [10, 11], Krull's height theorem forces $\operatorname{ht}(I_M) = 6$.

Because $I_M$ achieves its generic height $6$ in the polynomial ring $S$, generic perfection of the universal grade-$6$ Gorenstein resolution of Józefiak–Pragacz [10] and Kleppe–Laksov [11] applies to arbitrary weighted specializations: the universal complex specializes to a minimal graded free resolution of $S/I_M$ over $S$, proving that $S/I_M$ is **Cohen–Macaulay Gorenstein** of Krull dimension $(5+c) - 6 = c - 1$, with Hilbert series $N_b(t)/(1-t)^{5+c} = H_b(t)/(1-t)^{c-1}$ and palindromic $h$-polynomial $H_b(t)$ of degree $3d_1 - 6$. Now, since $S/I_M$ is Cohen–Macaulay of dimension $c - 1$ and $F_2, \dots, F_c$ form a homogeneous system of parameters on $S/I_M$ (as $V(I_M + G) = \emptyset$), $(F_2, \dots, F_c)$ is a **regular sequence** on $S/I_M$. Quotienting by this regular sequence preserves the Gorenstein property, multiplies the Hilbert series by $\prod_{a=2}^c (1 - t^{d_a})$, and yields an Artinian Gorenstein ring $A = S/(I_M + G)$ with Hilbert series $H_A(t)$ of degree
$$\sigma = (3d_1 - 6) + \sum_{a=2}^c (d_a - 1) = 2d_1 + \sum_{a=1}^c d_a - (5 + c) = 2d_1 + s_0.$$
Finally, since $B \cap V(I_M) = \emptyset$, at every point of $X \subset B$ the skew matrix $M$ has rank $2r - 2$, so $\mathcal{E} = \operatorname{coker}(M)|_X$ is locally free of rank $2$ on $X$. $\square$

### 2.2 Universal GRR Chern Character via $\mathbb{P}^{4+c}$ and Positivity Identity

**Proposition 2.2.** *Under the hypotheses of Theorem A, $\mathcal{E} = \operatorname{coker}(M)|_X$ is ACM on $X$ with $c_1(\mathcal{E}) = (2\ell + d_1)H$ and formal normalized Chern character*
$$\operatorname{ch}(\mathcal{E}_{\mathrm{norm}}) = \frac{\sum_{i=1}^{2r} \sinh(b_i H)}{\sinh(d_1 H / 2)} - \eta_X \in H^{\mathrm{even}}(X, \mathbb{Q}),$$
*and $\int_X \eta_X \cup \eta_X = D \left(\frac{d_1^5}{45} - \frac{d_1^2 p_3}{9} + \frac{p_5}{5} - \frac{p_3^2}{9d_1}\right) = \frac{\operatorname{length}_{\mathbb{C}}(A)}{d_1} > 0$.*

*Proof.* On the ACM complete-intersection fivefold $B = V(F_2,\dots,F_c) \subset \mathbb{P}^{4+c}$, we have $H^q(B, \mathcal{O}_B(t)) = 0$ for $1 \le q \le 4$ and all $t \in \mathbb{Z}$. Since $B \cap V(I_M) = \emptyset$, $F_1 = \operatorname{Pf}(M)$ is a nonzerodivisor on $B$ cutting out $X \subset B$, and the skew morphism $M|_B \colon V_B^*(\ell) \to V_B(\ell)$ is injective with cokernel $i_* \mathcal{E}$ ($i \colon X \hookrightarrow B$):
$$0 \longrightarrow V_B^*(\ell) \xrightarrow{\;M|_B\;} V_B(\ell) \longrightarrow i_* \mathcal{E} \longrightarrow 0.$$
The long exact cohomology sequence immediately gives $H^q(X, \mathcal{E}(t)) = 0$ for $1 \le q \le 3$ and all $t \in \mathbb{Z}$, so $\mathcal{E}$ is ACM on $X$.

To apply Grothendieck–Riemann–Roch without assuming smoothness of $B$ away from $X$, we work on the smooth ambient space $\mathbb{P}^N$ via the closed immersion $j \colon X \hookrightarrow \mathbb{P}^N$ ($N = 4 + c$). Tensoring the Koszul resolution of $\mathcal{O}_B$ on $\mathbb{P}^N$ with the two-term resolution of $i_* \mathcal{E}$ yields a finite locally free resolution of $j_* \mathcal{E}$ on $\mathbb{P}^N$ whose Chern character is
$$\operatorname{ch}(j_* \mathcal{E}) = \Bigl(\operatorname{ch}(V_{\mathbb{P}^N}(\ell)) - \operatorname{ch}(V_{\mathbb{P}^N}^*(\ell))\Bigr) \prod_{a=2}^c \bigl(1 - e^{-d_a H}\bigr) = e^{\ell H} \sum_{i=1}^{2r} \bigl(e^{b_i H} - e^{-b_i H}\bigr) \prod_{a=2}^c \bigl(1 - e^{-d_a H}\bigr).$$
On the other hand, by GRR for the smooth embedding $j \colon X \hookrightarrow \mathbb{P}^N$ (whose normal bundle is $N_{X/\mathbb{P}^N} \cong \bigoplus_{a=1}^c \mathcal{O}_X(d_a)$, so $\operatorname{td}(N_{X/\mathbb{P}^N})^{-1} = \prod_{a=1}^c (1 - e^{-d_a H})/(d_a H)$ and $[X] = d_1 D\, H^c$), we have
$$\operatorname{ch}(j_* \mathcal{E}) = j_*\!\left(\operatorname{ch}(\mathcal{E}) \cdot \prod_{a=1}^c \frac{1 - e^{-d_a H}}{d_a H}\right).$$
Cancelling the common factor $\prod_{a=2}^c (1 - e^{-d_a H})$ and comparing ambient $H^k$-coefficients modulo $\ker(j_* \colon H^4(X, \mathbb{Q}) \to H^{4+2c}(\mathbb{P}^N, \mathbb{Q})) = H^4_{\mathrm{prim}}(X, \mathbb{Q})$ determines the ambient part of $\operatorname{ch}(\mathcal{E})$ uniquely:
$$\operatorname{ch}(\mathcal{E}) \equiv e^{(\ell + d_1/2)H} \frac{\sum_{i=1}^{2r} \sinh(b_i H)}{\sinh(d_1 H / 2)} \pmod{H^4_{\mathrm{prim}}(X, \mathbb{Q})}.$$
Expanding through degree $2$ gives $\operatorname{ch}_0(\mathcal{E}) = 2$ and $\operatorname{ch}_1(\mathcal{E}) = c_1(\mathcal{E}) = (2\ell + d_1)H$. Multiplying by $e^{-(\ell + d_1/2)H}$ yields the formal normalized Chern character $\operatorname{ch}(\mathcal{E}_{\mathrm{norm}}) = (\sum_{i=1}^{2r} \sinh(b_i H))/\sinh(d_1 H / 2) - \eta_X$ (as $\operatorname{ch}_2(\mathcal{E}_{\mathrm{norm}}) = -c_2(\mathcal{E}_{\mathrm{norm}})$).

Expanding $\sum_{i=1}^{2r} \sinh(b_i H)/\sinh(d_1 H/2) = 2 + \alpha_2 H^2 + \alpha_4 H^4 + O(H^6)$ (verified symbolically in `verify_ci_pfaffian_vhc.py`) gives
$$\alpha_2 = \frac{p_3}{3 d_1} - \frac{d_1^2}{12}, \qquad \alpha_4 = \frac{p_5}{60 d_1} - \frac{d_1 p_3}{72} + \frac{7 d_1^4}{2880}.$$
Using the formal shifted Chern roots of the rank-$2$, $c_1 = 0$ twist $\mathcal{E}_{\mathrm{norm}}$, we have $\operatorname{ch}_4(\mathcal{E}_{\mathrm{norm}}) = \frac{1}{12} c_2(\mathcal{E}_{\mathrm{norm}})^2 = \frac{1}{12}(\alpha_2^2 H^4 + \eta_X \cup \eta_X)$ (since $H^2 \cup \eta_X = 0$). Integrating over $X$ (where $\int_X H^4 = d_1 D$) yields
$$\int_X \eta_X \cup \eta_X = (12 \alpha_4 - \alpha_2^2) d_1 D = D \left(\frac{d_1^5}{45} - \frac{d_1^2 p_3}{9} + \frac{p_5}{5} - \frac{p_3^2}{9 d_1}\right).$$
Independently, expanding $N_b(e^{-z})$ through $z^6$ in terms of the power sums $p_1 = d_1, p_3, p_5$ (verified symbolically for all $r \ge 2$ in `verify_ci_pfaffian_vhc.py`) gives
$$N_b(e^{-z}) = \left(\frac{d_1^6}{45} - \frac{d_1^3 p_3}{9} + \frac{d_1 p_5}{5} - \frac{p_3^2}{9}\right) z^6 + O(z^7).$$
Dividing by $(1 - e^{-z})^6 = z^6 + O(z^7)$ and evaluating at $z = 0$ gives $H_b(1) = d_1(\frac{d_1^5}{45} - \frac{d_1^2 p_3}{9} + \frac{p_5}{5} - \frac{p_3^2}{9 d_1})$. Since $H_A(1) = D H_b(1) = \operatorname{length}_{\mathbb{C}}(A)$, we obtain $\int_X \eta_X \cup \eta_X = \operatorname{length}_{\mathbb{C}}(A)/d_1 > 0$ (strict positivity holds because $A$ is a nonzero Artinian algebra whose defining generators all have positive degree). $\square$

### 2.3 Unconditional Existence for All Valid Weights, Codimensions, and Degrees

**Proposition 2.3 (Universal Existence of Smooth Pfaffian Complete Intersections).**
*For **every** valid Pfaffian weight vector $b = (b_1, \dots, b_{2r})$ ($r \ge 2$, $d_1 = \sum b_i \ge 2$), **every** codimension $c \ge 2$, and **every** tuple $(d_2, \dots, d_c) \in \mathbb{Z}_{\ge 2}^{c-1}$, the smooth Pfaffian complete-intersection locus $\mathcal{P}(b; d_2, \dots, d_c) \subset \mathcal{H}_{d_1,\dots,d_c}$ is non-empty.*

*Proof.* First construct a smooth Pfaffian hypersurface $X_0 \subset \mathbb{P}^5$ of weight vector $b$: the vector bundle $\mathcal{W} := \bigwedge^2 V_{\mathbb{P}^5}(\ell) \otimes \mathcal{O}_{\mathbb{P}^5}(-2\ell) = \bigoplus_{i<j} \mathcal{O}_{\mathbb{P}^5}(b_i + b_j)$ is globally generated (since every $b_i + b_j \ge 1$), so its universal evaluation morphism $H^0(\mathbb{P}^5, \mathcal{W}) \times \mathbb{P}^5 \to \mathcal{W}$ is smooth. Inside the total space of $\mathcal{W}$, the corank-$\ge 4$ locus has codimension $6 > \dim \mathbb{P}^5 = 5$, and the corank-$2$ locus is smooth of codimension $1$. By Kleiman–Bertini transversality, a general global section $M_0 \in H^0(\mathbb{P}^5, \mathcal{W})$ avoids the corank-$\ge 4$ locus and meets the smooth corank-$2$ locus transversely, defining a smooth Pfaffian hypersurface fourfold $X_0 = \{\operatorname{Pf}(M_0) = 0\} \subset \mathbb{P}^5$.

Now view $M_0(x_0, \dots, x_5)$ as a skew-symmetric matrix over $S = \mathbb{C}[x_0, \dots, x_{4+c}]$. The projective cone $Y_0 = \{\operatorname{Pf}(M_0) = 0\} \subset \mathbb{P}^{4+c}$ has singular locus equal to its vertex $\Lambda = V(x_0, \dots, x_5) \cong \mathbb{P}^{c-2}$ (set-theoretically coinciding with $V(I_{M_0})$, though $I_{M_0}$ may define a non-reduced scheme structure on $\Lambda$). Since $\dim \Lambda = c - 2 < c - 1$, $c - 1$ general hypersurfaces $F_2, \dots, F_c$ of degrees $d_2, \dots, d_c \ge 2$ miss $\Lambda$ completely and cut $Y_0$ properly in the expected dimension $4$ (non-empty because $\dim Y_0 = 3 + c \ge c$). Away from $\Lambda$, $Y_0 \setminus \Lambda$ is smooth; because $|\mathcal{O}_{\mathbb{P}^{4+c}}(d_a)|$ is basepoint-free, Bertini's theorem implies that $X = Y_0 \cap V(F_2, \dots, F_c)$ is a smooth complete-intersection fourfold in $\mathbb{P}^{4+c}$. $\square$

---

## 3. Polarization-Only IVHS Rigidity and Local VHC (Proof of Theorem A(2))

### 3.1 Unobstructedness and the Bigraded Cayley Jacobian Ring

Let $R := R_{\mathrm{KN}} = S[y_1, \dots, y_c] / J_{\mathrm{KN}}$ be the bigraded Cayley Jacobian ring [7, 8, 9], with $\deg(x_i) = (0, 1)$, $\deg(y_a) = (1, -d_a)$, $H_{\mathrm{Cay}} := \sum_{a=1}^c y_a F_a$, and $J_{\mathrm{KN}} := (F_1, \dots, F_c, \partial_{x_0} H_{\mathrm{Cay}}, \dots, \partial_{x_N} H_{\mathrm{Cay}})$.

**Lemma 3.1 (Unobstructed Deformations for All Multidegrees).**
*For every smooth complete-intersection fourfold $X = \{F_1 = \dots = F_c = 0\} \subset \mathbb{P}^N$ ($N = 4+c$, $c \ge 2$, $d_a \ge 2$), one has $H^2(X, T_X) = 0$ and a canonical isomorphism $H^1(X, T_X) \cong R_{(1, 0)}$.*

*Proof.* Since $X$ is an ACM complete intersection of dimension $4$, $H^i(X, \mathcal{O}_X(t)) = 0$ for $1 \le i \le 3$ and all $t \in \mathbb{Z}$. The restricted Euler sequence $0 \to \mathcal{O}_X \to \mathcal{O}_X(1)^{N+1} \to T_{\mathbb{P}^N}|_X \to 0$ therefore gives $H^1(X, T_{\mathbb{P}^N}|_X) = H^2(X, T_{\mathbb{P}^N}|_X) = 0$. The normal bundle sequence $0 \to T_X \to T_{\mathbb{P}^N}|_X \to \bigoplus_{a=1}^c \mathcal{O}_X(d_a) \to 0$ then yields $H^2(X, T_X) = 0$ and
$$H^1(X, T_X) \cong \operatorname{coker}\!\left(H^0(X, T_{\mathbb{P}^N}|_X) \longrightarrow \bigoplus_{a=1}^c H^0(X, \mathcal{O}_X(d_a))\right) \cong R_{(1,0)}. \qquad \square$$

By the Konno–Nagel–Terasoma residue identifications [7, §2; 8, §1; 9, Thm. 1.5], normalized by the standard factorial residue scalars so that IVHS is given directly by ring multiplication, the primitive middle cohomology of $X$ is identified with the bigraded pieces
$$V_p := R_{(p, s_0)} \cong H^{4-p, p}_{\mathrm{prim}}(X) \qquad (p = 1, 2, 3),$$
compatibly with the Kodaira–Spencer contraction $\nabla \colon H^1(X, T_X) \otimes H^{4-p,p}_{\mathrm{prim}}(X) \to H^{3-p,p+1}_{\mathrm{prim}}(X)$ corresponding to multiplication $R_{(1,0)} \otimes V_p \to V_{p+1}$.

### 3.2 Degree Generation, Polarization, and the Unique $(2,2)$ Exception

Define the bigraded ideal $\widetilde{I} := (I_M, F_2, \dots, F_c, y_2, \dots, y_c) \subset S[y_1, \dots, y_c]$. Because $F_1 \in I_M$ and $\partial_{x_i} F_1 = \sum_{j<k}(\partial_{x_i} M_{jk}) C_{jk} \in I_M$, every generator $\partial_{x_i} H_{\mathrm{Cay}} = y_1 \partial_{x_i} F_1 + \sum_{a \ge 2} y_a \partial_{x_i} F_a$ lies in $\widetilde{I}$; hence $J_{\mathrm{KN}} \subseteq \widetilde{I}$ unconditionally. Put
$$L := \widetilde{I} / J_{\mathrm{KN}} \subset R, \qquad W := L_{(1,0)} \subset R_{(1,0)}, \qquad K_W := \{\beta \in V_2 : W \cdot \beta = 0 \text{ in } V_3\}.$$
Note that $R / L \cong S[y_1, \dots, y_c] / \widetilde{I} \cong A[y_1]$, where $y_1$ has bidegree $(1, -d_1)$. In particular:
$$R_{(1,0)} / W \cong A_{d_1}, \qquad V_2 / L_{(2, s_0)} \cong A_{2d_1 + s_0} = A_\sigma \cong \mathbb{C}, \qquad V_1 \twoheadrightarrow A_{d_1 + s_0} = A_{\sigma - d_1}.$$

**Remark 3.2 (Why Hypersurface Artinian Duality Is Unavailable and $(2,2)$ Is Exceptional).**
Unlike the hypersurface Jacobian ring, $R$ is not Artinian (its $y$-degree-$0$ piece is $S/(F_1,\dots,F_c)$), so hypersurface Artinian-duality arguments do not apply directly, and the tangent annihilator $K_W$ must be distinguished from the full ideal annihilator $K_{\mathrm{ideal}} = \operatorname{Ann}_R(L)_{(2,s_0)} \subseteq K_W$. For $X_{2,2} \subset \mathbb{P}^6$, $s_0 = -3$, $h^{3,1} = h^{1,3} = 0$, and $h^{2,2}_{\mathrm{prim}} = 7$, so $V_3 = 0$ and $\dim K_W = 7$. Explicitly, for $F_1 = \sum_{i=0}^5 x_i^2$ and $F_2 = \sum_{i=0}^5 \lambda_i x_i^2 + x_6^2$ ($\lambda_i$ distinct), the seven classes $x_i y_2^2$ ($0 \le i \le 5$) and $x_6 y_1^2$ span $V_2 = K_W$, whereas $K_{\mathrm{ideal}} = \mathbb{C} \cdot x_6 y_1^2$ is one-dimensional.

**Lemma 3.3 (Degree-Generation Lemma).**
*Suppose $s_0 + d_a \ge 0$ for every $a \in \{1, \dots, c\}$. (In our range $c \ge 2$, $d_a \ge 2$, this holds for **every** multidegree $(d_1,\dots,d_c) \neq (2,2)$.) Then*
$$W \cdot V_1 = L_{(2, s_0)} \subset V_2.$$

*Proof.* First check the numerical range: if $c \ge 3$, then $s_0 + \min_a d_a = \sum_{b=1}^c d_b + \min_a d_a - (5+c) \ge 2(c+1) - (5+c) = c - 3 \ge 0$; if $c = 2$, then $s_0 + \min(d_1, d_2) = d_1 + d_2 + \min(d_1, d_2) - 7 \ge 0$ precisely when $(d_1, d_2) \neq (2,2)$.

Now $W \cdot V_1 \subseteq L_{(2, s_0)}$ is immediate because $L$ is an ideal. Conversely, $L_{(2, s_0)}$ is spanned modulo $J_{\mathrm{KN}}$ by:
1. Monomials involving $y_a y_b$ with $a \ge 2$ (and $1 \le b \le c$): their $x$-degree is $s_0 + d_a + d_b = d_a + (s_0 + d_b)$ with $s_0 + d_b \ge 0$, so by surjectivity of polynomial multiplication $S_{d_a} \otimes S_{s_0 + d_b} \twoheadrightarrow S_{s_0 + d_a + d_b}$, every such monomial lies in $(y_a S_{d_a}) \cdot (y_b S_{s_0 + d_b}) \subseteq W \cdot V_1$.
2. Elements of the form $y_1^2 g h$ where $g = C_{ij} \in (I_M)_{d_1 - k}$ ($k = b_i + b_j \ge 1$) and $h \in S_{s_0 + d_1 + k}$: since $s_0 + d_1 \ge 0$, polynomial multiplication $S_k \otimes S_{s_0 + d_1} \twoheadrightarrow S_{s_0 + d_1 + k}$ factors $y_1^2 g h$ into $(y_1 g S_k) \cdot (y_1 S_{s_0 + d_1}) \subseteq W \cdot V_1$.
Elements divisible by $F_2, \dots, F_c$ vanish in $R$. Hence $W \cdot V_1 = L_{(2, s_0)}$. $\square$

**Proposition 3.4 (Polarization-Only One-Dimensional Annihilator and Tangent Rigidity).**
*For every smooth weighted Pfaffian complete-intersection fourfold $X$ with $(d_1, \dots, d_c) \neq (2,2)$:*
1. $\dim_{\mathbb{C}} K_W = 1$, and $K_W = \mathbb{C} \cdot \eta_X$;
2. The Hodge tangent space $T_{\mathrm{Hdg}}(\eta_X) := \{t \in R_{(1,0)} : t \cdot \eta_X = 0 \text{ in } V_3\}$ satisfies
   $$T_{\mathrm{Hdg}}(\eta_X) = W.$$

*Proof.* Let $Q \colon H^4_{\mathrm{prim}}(X, \mathbb{C}) \times H^4_{\mathrm{prim}}(X, \mathbb{C}) \to \mathbb{C}$ be the Hodge intersection pairing. Differentiating the orthogonality $Q(H^{2,2}_{\mathrm{prim}}, H^{3,1}_{\mathrm{prim}}) = 0$ via the Gauss–Manin connection gives, under the compatible residue normalizations above,
$$Q(t \cdot \beta, v) = -Q(\beta, t \cdot v) \qquad (\forall\, t \in R_{(1,0)},\; \beta \in V_2,\; v \in V_1).$$
Since $Q$ induces a perfect pairing between $V_3$ and $V_1$, an element $\beta \in V_2$ satisfies $W \cdot \beta = 0$ in $V_3$ if and only if $Q(\beta, W \cdot V_1) = 0$. By Lemma 3.3, $W \cdot V_1 = L_{(2, s_0)}$, so $K_W = (W \cdot V_1)^\perp = L_{(2, s_0)}^\perp \subset V_2$. Since $V_2 / L_{(2, s_0)} \cong A_\sigma \cong \mathbb{C}$ by Proposition 2.1, nondegeneracy of $Q$ on $V_2$ forces $\dim_{\mathbb{C}} K_W = 1$.

Now let $0 \neq \alpha \in K_W$. The linear functional $\varphi_\alpha := Q(\alpha, -) \colon V_2 \to \mathbb{C}$ vanishes on $L_{(2, s_0)}$ and is nonzero, so it descends to a nonzero functional $\bar{\varphi}_\alpha \colon A_\sigma \xrightarrow{\sim} \mathbb{C}$. For any $t \in R_{(1,0)}$ and $v \in V_1$,
$$Q(t \cdot \alpha, v) = -Q(\alpha, t \cdot v) = -\bar{\varphi}_\alpha(\bar{t} \cdot \bar{v}),$$
where $\bar{t} \in A_{d_1}$ and $\bar{v} \in A_{\sigma - d_1}$ are the images under $R_{(1,0)} \twoheadrightarrow A_{d_1}$ and $V_1 \twoheadrightarrow A_{\sigma - d_1}$ (surjective since $\sigma - d_1 = d_1 + s_0 \ge 0$). Because $A$ is Artinian Gorenstein of socle degree $\sigma$, the multiplication pairing $A_{d_1} \times A_{\sigma - d_1} \to A_\sigma \cong \mathbb{C}$ is perfect. Therefore $t \cdot \alpha = 0$ in $V_3$ if and only if $\bar{t} = 0$ in $A_{d_1}$, i.e., $t \in W$.

Finally, along any first-order deformation in $W = \bigl(y_1 (I_M)_{d_1} + \sum_{a \ge 2} y_a S_{d_a}\bigr) \bmod J_{\mathrm{KN}}$, the skew matrix $M$ and equations $F_2,\dots,F_c$ deform to first order while keeping $B \cap V(I_M) = \emptyset$, so the universal cokernel bundle $\mathcal{E}$ and its algebraic class $\eta_X = c_2(\mathcal{E}_{\mathrm{norm}})_{\mathrm{prim}}$ extend to first order; hence $W \cdot \eta_X = 0$, i.e., $\eta_X \in K_W$. Since $\int_X \eta_X \cup \eta_X > 0$ by Proposition 2.2, $\eta_X \neq 0$, so $K_W = \mathbb{C} \cdot \eta_X$ and $T_{\mathrm{Hdg}}(\eta_X) = W$. $\square$

### 3.3 Hilbert-Locus Constant-Rank Branch and Completion of Theorem A(2)

*Proof of Theorem A(2).* Let $\mathcal{U} \subset \operatorname{Hom}_{\mathrm{skew}}(V_{\mathbb{P}^N}^*(\ell), V_{\mathbb{P}^N}(\ell)) \times \prod_{a=2}^c S_{d_a}$ be the Zariski-open smooth parameter space of tuples $(M, F_2, \dots, F_c)$ defining smooth complete intersections $X \subset \mathbb{P}^N$, and consider the **forgetful morphism**
$$\Phi \colon \mathcal{U} \longrightarrow \mathcal{H}_{d_1,\dots,d_c}, \qquad (M, F_2, \dots, F_c) \longmapsto V(\operatorname{Pf}(M), F_2, \dots, F_c),$$
into the smooth open Hilbert locus $\mathcal{H}_{d_1,\dots,d_c}$ of smooth complete intersections of multidegree $(d_1, \dots, d_c)$ in $\mathbb{P}^N$. At any point $u = (M, F_2, \dots, F_c) \in \mathcal{U}$ with image $X = \Phi(u)$, the tangent space $T_X \mathcal{H}_{d_1,\dots,d_c} \cong H^0(X, N_{X/\mathbb{P}^N}) = \bigoplus_{a=1}^c (S/(F_1,\dots,F_c))_{d_a}$ has **constant dimension** throughout $\mathcal{H}_{d_1,\dots,d_c}$. The differential $d\Phi_u$ maps $(\dot{M}, \dot{F}_2, \dots, \dot{F}_c)$ to $\bigl(\sum_{i<j} \dot{M}_{ij} C_{ij},\, \dot{F}_2, \dots, \dot{F}_c\bigr) \bmod (F_1,\dots,F_c)$, whose cokernel in $H^0(X, N_{X/\mathbb{P}^N})$ is canonically $A_{d_1}$. By Proposition 2.1, $\dim_{\mathbb{C}} A_{d_1} = [t^{d_1}] H_A(t)$ is **constant** throughout $\mathcal{U}$ (including boundary weights $2b_{2r} \ge d_1$ and $r = 2$). Hence $d\Phi$ has constant rank on $\mathcal{U}$, so by the holomorphic constant-rank theorem a small neighborhood of $u$ maps onto a **smooth** locally closed analytic germ $(\widetilde{B}_M, [X]) \subset (\mathcal{H}_{d_1,\dots,d_c}, [X])$ of codimension $\dim_{\mathbb{C}} A_{d_1}$.

Because $\mathcal{U}$ and $\widetilde{B}_M$ are locally $\operatorname{PGL}_{N+1}$-invariant, $H^0(X, T_X) = 0$ (no nonzero projective vector field fixes a smooth complete-intersection fourfold with $c \ge 2$, $d_a \ge 2$; see [7, §2]), and $H^1(X, T_{\mathbb{P}^N}|_X) = H^2(X, T_X) = 0$ (Lemma 3.1), the forgetful morphism $(\mathcal{H}_{d_1,\dots,d_c}, [X]) \to (\operatorname{Def}(X), 0)$ onto a marked Kuranishi slice is a smooth submersion whose fibers are the local $\operatorname{PGL}_{N+1}$-orbits (of constant dimension $\dim \operatorname{PGL}_{N+1} = (N+1)^2 - 1$); intersecting $\widetilde{B}_M$ with a local transverse slice yields a **smooth** locally closed analytic germ $(B_M, 0) \subset (\operatorname{Def}(X), 0)$ of tangent space $T_0 B_M = W$ and exact codimension $\dim_{\mathbb{C}} A_{d_1}$.

Because the universal cokernel bundle $\mathcal{E}$ extends over $\mathcal{U}$, the algebraic class $\eta_X$ remains of Hodge type $(2,2)$ along $(B_M, 0)$, giving an inclusion of analytic germs $(B_M, 0) \subseteq (\mathrm{NL}(\eta_X), 0)$. For $(d_1,\dots,d_c) \neq (2,2)$, Proposition 3.4 gives $T_0 \mathrm{NL}(\eta_X) = T_{\mathrm{Hdg}}(\eta_X) = W = T_0 B_M$. For $(d_1, d_2) = (2,2)$, $\dim A_2 = 0$, so $(B_M, 0) = (\operatorname{Def}(X), 0)$ and trivially $T_0 \mathrm{NL}(\eta_X) = W = T_0 \operatorname{Def}(X)$. In every case, letting $\mathcal{O}_{\mathrm{NL}, 0} \twoheadrightarrow \mathcal{O}_{B_M, 0}$ be the surjection of local analytic rings, we obtain
$$\dim B_M \le \dim \mathcal{O}_{\mathrm{NL}, 0} \le \operatorname{edim} \mathcal{O}_{\mathrm{NL}, 0} = \dim T_0 \mathrm{NL}(\eta_X) = \dim B_M.$$
Thus $\mathcal{O}_{\mathrm{NL}, 0}$ is a regular local ring of the same Krull dimension as the regular quotient $\mathcal{O}_{B_M, 0}$, so the surjection is an isomorphism: $(\mathrm{NL}(\eta_X), 0) = (B_M, 0)$ is smooth and reduced to all orders. $\square$

---

## 4. Uniform Complete-Intersection Bloch Semiregularity via the Fivefold $B$ (Proof of Theorem B)

To compute $H^2(X, \operatorname{End}_0(\mathcal{E}))$ and Bloch's semiregularity map directly without a restriction spectral sequence from the singular hypersurface $Y = V(\operatorname{Pf}(M))$, we work on the ACM complete-intersection fivefold $B = V(F_2, \dots, F_c) \subset \mathbb{P}^{4+c}$. Set $V := V_B(\ell) = \bigoplus_{i=1}^{2r} \mathcal{O}_B(\ell + b_i)$ and $L_0 := \mathcal{O}_B(2\ell)$, so that $M|_B \colon V^* \otimes L_0 \to V$ is skew-symmetric and $i \colon X \hookrightarrow B$ is the inclusion of the Cartier divisor $X = \{F_1 = 0\} \subset B$.

**Proposition 4.1 (Three-Sequence Obstruction Identification on $B$).**
*On $B = V(F_2,\dots,F_c)$, there are three short exact sequences of coherent sheaves:*
$$0 \longrightarrow K_1 \longrightarrow \bigwedge^2 V \otimes L_0^{-1} \xrightarrow{\;\psi\;} \mathcal{O}_B(d_1) \longrightarrow 0, \tag{1}$$
$$0 \longrightarrow K_0 \longrightarrow \operatorname{End}_0(V) \xrightarrow{\;\phi\;} K_1 \longrightarrow 0, \tag{2}$$
$$0 \longrightarrow \operatorname{Sym}^2 V^* \otimes L_0 \xrightarrow{\;\iota\;} K_0 \longrightarrow i_* \operatorname{End}_0(\mathcal{E}) \longrightarrow 0, \tag{3}$$
*yielding (relative to the chosen presentation and Pfaffian convention) canonical isomorphisms*
$$H^2(X, \operatorname{End}_0(\mathcal{E})) \cong H^2(B, K_0) \cong H^1(B, K_1) \cong A_{d_1},$$
*under which the first-order bundle obstruction map $\operatorname{obs}_{\mathcal{E}} \colon \bigoplus_{a=1}^c S_{d_a} \to H^2(X, \operatorname{End}_0(\mathcal{E}))$ is identified with $(G_1, \dots, G_c) \mapsto [G_1] \bmod (I_M + G)_{d_1}$.*

*Proof.* Since $B \cap V(I_M) = \emptyset$, at every point $p \in B$ (regardless of whether $B$ is smooth at $p$ away from $X$), the skew-symmetric matrix $M|_B$ has local rank $2r$ (off $X$) or $2r - 2$ (on $X$). Locally over $\mathcal{O}_{B, p}$, a symplectic change of basis puts $M|_B$ into the alternating normal form $\operatorname{diag}(J, f J_2)$, where $J := J_{2r-2}$ is standard symplectic of size $2r - 2$ and $f \in \mathcal{O}_{B, p}$ is a local equation for $X$ (a nonzerodivisor on the Cohen–Macaulay scheme $B$, and a unit if $p \notin X$).

Define $\psi(A) := \sum_{i<j} A_{ij} C_{ij}$ (surjective on $B$ since $B \cap V(I_M) = \emptyset$), $\phi(U) := U M + M U^T$ (for $U \in \operatorname{End}_0(V)$, landing in $\ker(\psi)$ by the Pfaffian-trace identity $\operatorname{tr}(U)\operatorname{Pf}(M) = 0$), and $\iota(Q) := M Q$ (for $Q \in \operatorname{Sym}^2 V^* \otimes L_0$, landing in $\ker(\phi)$ since $(MQ)M + M(MQ)^T = MQM - MQM = 0$). Exactness of (1)–(3) is verified locally in the normal form $\operatorname{diag}(J, f J_2)$:
- *Surjectivity of $\phi \colon \operatorname{End}_0(V) \to K_1$:* An alternating block matrix $A = \begin{pmatrix} P & R \\ -R^T & a J_2 \end{pmatrix}$ lies in $K_1 = \ker(\psi)$ if and only if $a = -f q$, where $q := \frac{1}{2}\operatorname{tr}(J^{-1} P)$. Setting $U_{11} := \frac{1}{2} P J^{-1}$, $U_{22} := -\frac{q}{2} I_2$, $U_{12} := 0$, and $U_{21}^T := J^{-1} R$ defines $U \in \operatorname{End}_0(V)$ (as $\operatorname{tr}(U_{11}) = \frac{1}{2}\operatorname{tr}(P J^{-1}) = q = -\operatorname{tr}(U_{22})$) satisfying $U M + M U^T = A$.
- *Exactness of (3):* Writing $U = \begin{pmatrix} U_{11} & U_{12} \\ U_{21} & U_{22} \end{pmatrix}$ in $(2r-2, 2)$ blocks, $U M + M U^T = 0$ holds if and only if $U_{11} J + J U_{11}^T = 0$, $U_{21} J + f J_2 U_{12}^T = 0$, and $f(U_{22} J_2 + J_2 U_{22}^T) = 0$. Since $f$ is a nonzerodivisor, the induced map $K_0 \to i_* \operatorname{End}_0(\mathcal{E})$ sends $U \mapsto (U_{22} \bmod f)$ (trace-free since $\operatorname{tr}(U_{11}) = 0$ from skew-symmetry of $J$), and is surjective. An element $U \in K_0$ lies in the kernel if and only if $U_{22} = f B_0$ for $B_0$ satisfying $B_0 J_2 + J_2 B_0^T = 0$, in which case $Q_{11} := J^{-1} U_{11}$, $Q_{12} := J^{-1} U_{12}$, $Q_{21} := Q_{12}^T$, and $Q_{22} := J_2^{-1} B_0$ define a symmetric matrix $Q \in \operatorname{Sym}^2 V^* \otimes L_0$ with $M Q = U$ (checking the lower-left block: $f J_2 Q_{21} = f J_2 U_{12}^T (J^{-1})^T = -f J_2 U_{12}^T J^{-1} = U_{21}$).

Now take cohomology on $B$. Because $B$ is an ACM fivefold, $H^q(B, \mathcal{O}_B(t)) = 0$ for $1 \le q \le 4$ and all $t \in \mathbb{Z}$. Every middle bundle $\bigwedge^2 V \otimes L_0^{-1}$, $\operatorname{End}_0(V)$, and $\operatorname{Sym}^2 V^* \otimes L_0$ splits into a direct sum of line bundles $\mathcal{O}_B(t)$, so their cohomology vanishes in degrees $1 \le q \le 4$. Taking long exact sequences of (3), (2), and (1) gives
$$H^2(X, \operatorname{End}_0(\mathcal{E})) \xrightarrow{\;\sim\;} H^2(B, K_0) \xrightarrow{\;\sim\;} H^1(B, K_1) \xrightarrow{\;\sim\;} \operatorname{coker}\!\left(H^0(B, \bigwedge^2 V \otimes L_0^{-1}) \xrightarrow{\;\psi\;} H^0(B, \mathcal{O}_B(d_1))\right) \cong A_{d_1}.$$

To identify $\operatorname{obs}_{\mathcal{E}}(G_1, \dots, G_c) = [G_1] \bmod (I_M + G)_{d_1}$, note first that any first-order deformation $(0, G_2, \dots, G_c)$ deforms $B$ to $B_\varepsilon$ while keeping $M$ fixed, carrying $\mathcal{E} = \operatorname{coker}(M|_{B_\varepsilon})$ to first order; hence $(0, G_2, \dots, G_c) \in \ker(\operatorname{obs}_{\mathcal{E}})$. For $(G_1, 0, \dots, 0)$ (keeping $B$ fixed and deforming $X$ to $X_\varepsilon = \{F_1 + \varepsilon G_1 = 0\} \subset B_\varepsilon$), choose an affine open cover $\{U_\alpha\}$ of $B$ and local alternating matrices $A_\alpha \in \Gamma(U_\alpha, \bigwedge^2 V \otimes L_0^{-1})$ with $\psi(A_\alpha) = G_1|_{U_\alpha}$. Then $M_\alpha := M + \varepsilon A_\alpha$ satisfies $\operatorname{Pf}(M_\alpha) = F_1 + \varepsilon G_1$, so $\mathcal{E}_\alpha := \operatorname{coker}(M_\alpha)$ is a local rank-$2$ lift of $\mathcal{E}|_{X \cap U_\alpha}$ over $X_\varepsilon \cap U_\alpha$. On $U_{\alpha\beta}$, $A_\beta - A_\alpha \in \Gamma(U_{\alpha\beta}, K_1)$ lifts via (2) to trace-free $U_{\alpha\beta} \in \Gamma(U_{\alpha\beta}, \operatorname{End}_0(V))$ satisfying $U_{\alpha\beta} M + M U_{\alpha\beta}^T = A_\beta - A_\alpha$; equivalently, $(I + \varepsilon U_{\alpha\beta}) M_\alpha (I + \varepsilon U_{\alpha\beta}^T) = M_\beta$ modulo $\varepsilon^2$, inducing transition isomorphisms $\varphi_{\beta\alpha} \colon \mathcal{E}_\alpha|_{U_{\alpha\beta}} \xrightarrow{\sim} \mathcal{E}_\beta|_{U_{\alpha\beta}}$. On triple overlaps $U_{\alpha\beta\gamma}$, the Čech boundary $(\delta U)_{\alpha\beta\gamma} = U_{\beta\gamma} - U_{\alpha\gamma} + U_{\alpha\beta} \in \Gamma(U_{\alpha\beta\gamma}, K_0)$ maps under (3) to the $\varepsilon$-coefficient of $\varphi_{\gamma\alpha}^{-1} \varphi_{\gamma\beta} \varphi_{\beta\alpha} - \operatorname{id} \in Z^2(\{U_\alpha \cap X\}, \operatorname{End}_0(\mathcal{E}))$, which is precisely $\operatorname{obs}_{\mathcal{E}}(G_1, 0, \dots, 0)$—matching the successive connecting image of $G_1$ through (1)–(3) up to the fixed sign convention. $\square$

*Proof of Theorem B.* Let $Z = Z(s) \subset X$ be a smooth regular zero surface of a section $s \in H^0(X, \mathcal{F})$ where $\mathcal{F} := \mathcal{E}(m)$ (so $N_{Z/X} \cong \mathcal{F}|_Z$). Tensoring the Koszul resolution $0 \to \det(\mathcal{F})^{-1} \to \mathcal{F}^* \to \mathcal{O}_X \to \mathcal{O}_Z \to 0$ with $\mathcal{F}$ yields the four-term exact sequence
$$0 \longrightarrow \mathcal{F}^* \longrightarrow \operatorname{End}(\mathcal{E}) \longrightarrow \mathcal{F} \longrightarrow N_{Z/X} \longrightarrow 0.$$
By Proposition 2.2, $\mathcal{E}$ is ACM on $X$, and by Serre duality on the fourfold $X$ ($\omega_X = \mathcal{O}_X(s_0)$), $\mathcal{E}^*$ is also ACM on $X$, so $H^q(X, \mathcal{F}) = H^q(X, \mathcal{F}^*) = 0$ for $1 \le q \le 3$. Breaking the four-term sequence into two short exact sequences gives a canonical isomorphism $\delta \colon H^1(Z, N_{Z/X}) \xrightarrow{\sim} H^2(X, \operatorname{End}(\mathcal{E}))$. Since $\operatorname{End}(\mathcal{E}) \cong \mathcal{O}_X \oplus \operatorname{End}_0(\mathcal{E})$ and $H^2(X, \mathcal{O}_X) = 0$, Proposition 4.1 gives $H^1(Z, N_{Z/X}) \cong H^2(X, \operatorname{End}(\mathcal{E})) = H^2(X, \operatorname{End}_0(\mathcal{E})) \cong A_{d_1}$.

Because $\mathcal{O}_X(m)$ extends over every first-order complete-intersection deformation $X_\varepsilon$, twisting by $\mathcal{O}_X(m)$ does not alter the bundle obstruction $\operatorname{obs}_{\mathcal{F}} = \operatorname{obs}_{\mathcal{E}}$. Using the same transition convention as in Proposition 4.1—namely, over an affine cover $\{U_\alpha\}$ of $X$, local lifts $(\mathcal{F}_\alpha, s_\alpha)$ of $(\mathcal{F}, s)$ with transition isomorphisms $\varphi_{\beta\alpha} \colon \mathcal{F}_\alpha|_{U_{\alpha\beta}} \xrightarrow{\sim} \mathcal{F}_\beta|_{U_{\alpha\beta}}$ ($\varphi_{\alpha\beta} = \varphi_{\beta\alpha}^{-1}$)—the section discrepancy $\varphi_{\beta\alpha}(s_\alpha) - s_\beta$ has $\varepsilon$-coefficient restricted to $Z \cap U_{\alpha\beta}$ representing $\operatorname{obs}_Z \in H^1(Z, N_{Z/X})$. Under the compatible connecting sign of $\delta$ for the four-term sequence, $\delta(\operatorname{obs}_Z)$ is represented on $U_{\alpha\beta\gamma}$ by the $\varepsilon$-coefficient of $\varphi_{\gamma\alpha}^{-1}\varphi_{\gamma\beta}\varphi_{\beta\alpha} - \operatorname{id} \in Z^2(\{U_\alpha\}, \operatorname{End}(\mathcal{E}))$, matching Proposition 4.1 with the same sign: $\delta \circ \operatorname{obs}_Z = \operatorname{obs}_{\mathcal{E}}$.

Hence $\operatorname{obs}_Z \colon \bigoplus_{a=1}^c S_{d_a} \twoheadrightarrow H^1(Z, N_{Z/X}) \cong A_{d_1}$ is **surjective** with kernel equal to the preimage of $W$ in $\bigoplus_a S_{d_a}$. By Bloch's compatibility theorem [1] (and Buchweitz–Flenner [18]), $\pi \circ \operatorname{obs}_Z \colon H^1(X, T_X) \to H^{1,3}(X)$ coincides up to a nonzero rational scalar with the Kodaira–Spencer contraction $t \mapsto t \cdot [Z]_{\mathrm{prim}} = t \cdot \eta_X$. By Proposition 3.4 (for $(d_1,\dots,d_c) \neq (2,2)$), $\ker(t \mapsto t \cdot \eta_X) = W = \ker(\operatorname{obs}_Z)$; since $\operatorname{obs}_Z$ is surjective, $\pi \colon H^1(Z, N_{Z/X}) \to H^{1,3}(X)$ is **injective**. For $(2,2)$, $A_2 = 0$, so $H^1(Z, N_{Z/X}) = 0$ and $\pi$ is trivially injective. $\square$

---

## 5. Very General Rational Hodge Conjecture and Bounded-Codimension Atypicality

### 5.1 Proof of Theorem C and Complete CY4 Complete-Intersection Table

*Proof of Theorem C.* Fix a valid type $(b; d_2, \dots, d_c)$ with $(d_1, \dots, d_c) \neq (2,2)$. By Proposition 2.3, the smooth parameter space $\mathcal{U}$ is non-empty, and its image $\mathcal{P} := \Phi(\mathcal{U}) \subset \mathcal{H}_{d_1,\dots,d_c}$ is a constructible subset; let $U_{\mathcal{P}}$ be a smooth Zariski-dense open subset of an irreducible component of the closure $\overline{\mathcal{P}} \subset \mathcal{H}_{d_1,\dots,d_c}$ contained in $\mathcal{P}$. Consider the universal smooth complete-intersection family $\mathcal{X} \to U_{\mathcal{P}}$ and its primitive fourth-cohomology VHS $\mathcal{H}^4_{\mathrm{prim}}$.

By Cattani–Deligne–Kaplan [13], for any point $x_0 \in U_{\mathcal{P}}$ and any rank-$2$ saturated integral sublattice $\Lambda \subset H^4_{\mathrm{prim}}(X_{x_0}, \mathbb{Z})$, the Hodge locus of $\Lambda$ (the image in $U_{\mathcal{P}}$ of the locus in the monodromy cover where $\Lambda$ remains of Hodge type $(2,2)$) is a countable union of algebraic subvarieties of $U_{\mathcal{P}}$. No irreducible component $Z$ of this Hodge locus can equal $U_{\mathcal{P}}$: otherwise, over a point $u_0 \in \mathcal{U}$ with $\Phi(u_0) = x_0$, a monodromy translate $\gamma(\Lambda) \subset H^4_{\mathrm{prim}}(X_{x_0}, \mathbb{Z})$ (still of rank $2$) would remain of type $(2,2)$ to first order along $W = \operatorname{im}(\mathrm{KS} \circ d\Phi_{u_0})$, giving a $2$-dimensional subspace $\gamma(\Lambda)_{\mathbb{C}} \subseteq K_W(X_{x_0})$ and contradicting $\dim_{\mathbb{C}} K_W(X_{x_0}) = 1$ (Proposition 3.4).

Therefore, every rank-$\ge 2$ primitive Hodge locus in $U_{\mathcal{P}}$ is a countable union of **proper** algebraic subvarieties of $U_{\mathcal{P}}$. Taking the countable union over all rank-$2$ saturated sublattices $\Lambda \subset H^4_{\mathrm{prim}}(X_{x_0}, \mathbb{Z})$, every very general member $X \in U_{\mathcal{P}}$ satisfies $\operatorname{Hdg}^2_{\mathrm{prim}}(X, \mathbb{Q}) = \mathbb{Q} \cdot \eta_X$, so $\operatorname{Hdg}^2(X, \mathbb{Q}) = \mathbb{Q} \cdot H^2 \oplus \mathbb{Q} \cdot \eta_X$ is spanned by algebraic cycles. Finally, by the Lefschetz hyperplane theorem and Hard Lefschetz on the smooth complete-intersection fourfold $X$, $H^{2k}(X, \mathbb{Q}) = \mathbb{Q} \cdot H^k$ for $k \in \{0, 1, 3, 4\}$ (all algebraic), so algebraicity in degree $4$ establishes the rational Hodge Conjecture in **all** degrees on $X$. $\square$

There are exactly **six** projective Calabi–Yau complete-intersection fourfold types of codimension $c \ge 2$ ($\sum_{a=1}^c d_a = 5 + c$, $d_a \ge 2$): $(2,5)$ and $(3,4)$ in $\mathbb{P}^6$, $(2,2,4)$ and $(2,3,3)$ in $\mathbb{P}^7$, $(2,2,2,3)$ in $\mathbb{P}^8$, and $(2,2,2,2,2)$ in $\mathbb{P}^9$. Programmatic enumeration in `verify_ci_pfaffian_vhc.py` finds **exactly 29 labelled weight types** across all six CY4 types: **11 non-CI ($r \ge 3$) Pfaffian types** (listed in full in Table 5.1) and **18 complete-intersection ($r = 2$) types** (note that labelled weight types need not give 29 distinct geometric loci—for instance, on $(2,5)$ the $r = 2$ types $2b = (1,3,3,3)$ and $(2,2,2,4)$ coincide by complementary-entry duality). For the $r = 2$ rank-$6$ five-quadrics locus on $(2,2,2,2,2) \subset \mathbb{P}^9$, $\operatorname{codim} W = 6$, $h^{3,1} = 151$, and $\int_X \eta_X^2 = 8$: this recovers the $145$-dimensional locus and generic rational HC of [17, Theorem C] (whose ruling-difference class is $\delta = 2\eta_X$, explaining $\delta^2 = 32$ versus $\eta_X^2 = 8$) while adding unconditional local VHC, uniform Bloch semiregularity, and codimension-$6$ atypicality.

**Table 5.1 (All 11 Non-CI $r \ge 3$ Labelled Pfaffian Types Across Projective CY4 Complete Intersections of Codimension $c \ge 2$, plus the $r = 2$ Rank-$6$ Five-Quadrics Type).**

| CY4 type | $d_1$ | $2b$ | $r$ | $h^{3,1}$ | $h^{2,2}_{\mathrm{prim}}$ | $\operatorname{codim} W$ | Single-class gap $(h^{3,1}+1)-\operatorname{codim} W$ ($\le \delta_{\mathrm{BKU}}$) | $\int_X \eta_X^2$ |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| $(2, 5)$ | $5$ | $(1^5, 5)$ | $3$ | $356$ | $1471$ | $82$ | $275$ | $76$ |
| $(2, 5)$ | $5$ | $(1^4, 3, 3)$ | $3$ | $356$ | $1471$ | $118$ | $239$ | $512/5$ |
| $(2, 5)$ | $5$ | $(1^7, 3)$ | $4$ | $356$ | $1471$ | $140$ | $217$ | $588/5$ |
| $(2, 5)$ | $5$ | $(1^{10})$ | $5$ | $356$ | $1471$ | $162$ | $195$ | $132$ |
| $(3, 4)$ | $3$ | $(1^6)$ | $3$ | $237$ | $995$ | $14$ | $224$ | $56/3$ |
| $(3, 4)$ | $4$ | $(1^5, 3)$ | $3$ | $237$ | $995$ | $53$ | $185$ | $201/4$ |
| $(3, 4)$ | $4$ | $(1^8)$ | $4$ | $237$ | $995$ | $70$ | $168$ | $63$ |
| $(2, 2, 4)$ | $4$ | $(1^5, 3)$ | $3$ | $263$ | $1099$ | $74$ | $190$ | $67$ |
| $(2, 2, 4)$ | $4$ | $(1^8)$ | $4$ | $263$ | $1099$ | $98$ | $166$ | $84$ |
| $(2, 3, 3)$ | $3$ | $(1^6)$ | $3$ | $192$ | $815$ | $26$ | $167$ | $28$ |
| $(2, 2, 2, 3)$ | $3$ | $(1^6)$ | $3$ | $183$ | $779$ | $38$ | $146$ | $112/3$ |
| $(2, 2, 2, 2, 2)$ | $2$ | $(1^4)$ | $2$ | $151$ | $651$ | $6$ | $146$ | $8$ |

### 5.2 Proof of Theorem D (Bounded-Codimension Stabilization and Quintic Gap)

*Proof of Theorem D.* By Deligne [14] and Beauville [15, Thm. 4], for every smooth complete-intersection fourfold multidegree $(d_1,\dots,d_c) \neq (2,2)$ with $h^{3,1}(X) > 0$, the identity component of the algebraic monodromy group of the universal family is $\mathrm{SO}(H^4_{\mathrm{prim}}(X, \mathbb{Q}), Q)$, so the generic derived Mumford–Tate group is $\mathrm{SO}(H^4_{\mathrm{prim}})$ (similitude group $\mathrm{GSO}(H^4_{\mathrm{prim}})$). Inside the ambient orthogonal period domain $\mathcal{D}$ parametrizing polarized weight-$4$ Hodge flags on $V = H^4_{\mathrm{prim}}(X, \mathbb{Q})$, the locus $\mathcal{D}_\eta$ fixing a single nonzero primitive class $\eta \in V$ is cut out by $F^3 \subset \eta^\perp$; since $\dim F^3 = h^{4,0}(X) + h^{3,1}(X)$, $\operatorname{codim}_{\mathcal{D}} \mathcal{D}_\eta = h^{3,1}(X) + h^{4,0}(X)$. Any additional generic Hodge tensors along the Pfaffian component $Z$ can only shrink its generic Mumford–Tate domain $\mathcal{D}_Z \subseteq \mathcal{D}_\eta$, so the intrinsic BKU atypicality gap satisfies $\delta_{\mathrm{BKU}}(Z) \ge (h^{3,1}(X) + h^{4,0}(X)) - \operatorname{codim}_{\mathcal{P}(\operatorname{Def})} \mathcal{P}(Z)$. By infinitesimal Torelli for **every** smooth projective complete intersection of dimension $4$ with $s_0 \ge 0$ (Flenner [8, Thm. 3.1] and Konno [7, Thm. 1.1], covering all six CY4 types and all $X_{3, d_2}$ with $d_2 \ge 4$) and for every smooth Fano $X_{3,2}, X_{3,3} \subset \mathbb{P}^6$ (Flenner [8, Thm. 3.1], since $h^{3,1} > 0$ and the Koszul/Cayley criterion applies pointwise to every smooth member), the period map on the marked deformation space $(\operatorname{Def}(X), 0)$ is an immersion at every smooth Pfaffian member $X$. Hence $\operatorname{codim}_{\mathcal{P}(\operatorname{Def})} \mathcal{P}(B_M) = \operatorname{codim}(B_M \subset \operatorname{Def}(X)) = \dim_{\mathbb{C}} A_{d_1}$.

For (1), Proposition 2.1 gives $\operatorname{codim} W = [t^{d_1}]\bigl(H_b(t) \prod_{a=2}^c \frac{1 - t^{d_a}}{1 - t}\bigr)$. Whenever $d_a \ge d_1 + 1$ for all $2 \le a \le c$, each factor $1 - t^{d_a} \equiv 1 \pmod{t^{d_1 + 1}}$, so $\operatorname{codim} W = [t^{d_1}](H_b(t)/(1-t)^{c-1})$ is strictly independent of $(d_2, \dots, d_c)$ (and non-empty by Proposition 2.3).

For (2), take $c = 2$ and $2b = (1^6)$ ($r = 3$, $d_1 = 3$), for which $H_b(t) = 1 + 6t + 6t^2 + t^3$. Multiplying by $(1 - t^{d_2})/(1 - t)$ gives $[t^3] H_A(t) = 7$ for $d_2 = 2$, $13$ for $d_2 = 3$, and $1 + 6 + 6 + 1 = 14$ for **all** $d_2 \ge 4$. By the Hirzebruch $\chi_y$-genus formula for $X_{3, d_2} \subset \mathbb{P}^6$ (certified symbolically in `verify_ci_pfaffian_vhc.py`),
$$h^{4,0}(X_{3, d_2}) = \frac{(d_2 - 3)(d_2 - 2)(d_2 - 1)(3 d_2^2 - 12 d_2 + 20)}{120},$$
$$h^{3,1}(X_{3, d_2}) = \frac{39 d_2^5 - 180 d_2^4 + 395 d_2^3 - 360 d_2^2 + 226 d_2 - 60}{60},$$
so $P(d_2) := h^{3,1}(X_{3, d_2}) + h^{4,0}(X_{3, d_2}) = \frac{27}{40}d_2^5 - \frac{13}{4}d_2^4 + \frac{61}{8}d_2^3 - \frac{33}{4}d_2^2 + \frac{31}{5}d_2 - 2$. Substituting $d_2 = u + 4$ ($u \ge 0$) gives
$$P(u + 4) - 14 = \frac{27}{40}u^5 + \frac{41}{4}u^4 + \frac{509}{8}u^3 + \frac{813}{4}u^2 + \frac{1691}{5}u + 224 > 0 \qquad (\forall\, u \ge 0).$$
By Proposition 2.3 and Theorem A(2), every $X_{3, d_2}$ yields a generically smooth, reduced Hodge-locus component of codimension $14 < P(d_2)$ for $d_2 \ge 4$ (and codimensions $7 < 8$ at $d_2 = 2$, $13 < 49$ at $d_2 = 3$), hence **atypical** in the sense of [16] with intrinsic atypicality gap bounded below by the quintically growing single-class defect $P(d_2) - 14$ for $d_2 \ge 4$. $\square$

---

## 6. Exact Symbolic and Finite-Field Verification

The standalone, zero-float verification script `verify_ci_pfaffian_vhc.py` (strictly under 200 lines; `Python 3.12`, `SymPy 1.14.0`, `python-flint 0.9.0`, `Singular 4.3.2`) performs two exact algebraic verification suites (recorded in `verify_ci_pfaffian_vhc_output.txt`):

- **Part 1 (Universal Symbolic & Enumerative Proofs):** Symbolically verifies (i) the universal GRR hyperbolic-sine expansion ($\alpha_2 = \frac{p_3}{3d_1} - \frac{d_1^2}{12}$, $\alpha_4 = \frac{p_5}{60d_1} - \frac{d_1 p_3}{72} + \frac{7 d_1^4}{2880}$) and the universal formal power-sum Taylor expansion of $N_b(e^{-z})$ through $z^6$ for all $r \ge 2$, proving $(12\alpha_4 - \alpha_2^2)d_1^2 = H_b(1)$ identically; (ii) the closed-form polynomial $P(d_2) = h^{3,1}(X_{3,d_2}) + h^{4,0}(X_{3,d_2})$, verifying $P(4) = 238$, $P(5) = 854$, and strict positivity of every coefficient of $P(u + 4) - 14$; and (iii) programmatic enumeration of all **29 labelled weighted Pfaffian types** across all six CY4 complete-intersection types of codimension $c \ge 2$ (11 non-CI $r \ge 3$ and 18 CI $r = 2$), certifying exact Hirzebruch Hodge numbers, palindromicity of $H_A(t)$, $\operatorname{codim} W = [t^{d_1}]H_A(t) < h^{3,1} + 1$, and $\int_X \eta_X^2 = \operatorname{length}(A)/d_1 > 0$.
- **Part 2 (Eleven $\mathbb{F}_{101}$ Algebraic Certificates, Table 6.1):** These are modular commutative-algebra checks over $\mathbb{F}_{101}$ (`seed = 42`) supporting the complex Hodge-theoretic identifications of §§2–3 (they do not independently construct complex polarizations or prove Bloch compatibility):
  - **Cases 1–5** (`X(2,2), X(3,2), X(3,3), X(4,2), X(3,2,2)`): certify projective smoothness (`smooth cone dim = 0`), affine zero-dimensionality of $I_M + G$ (`I_M+G dim = 0`), exact Artinian Gorenstein $H_A(t)$ with `socle dim = 1`, all three Cayley Hodge-piece dimensions $(h^{3,1}, h^{2,2}_{\mathrm{prim}}, h^{1,3})$, exact $\operatorname{Def} = \dim R_{\mathrm{KN},(1,0)}$, $\dim W$, $\operatorname{codim} W = \dim A_{d_1}$, $\dim(V_2 / W \cdot V_1)$ ($7$ for $X_{2,2}$; $1$ for Cases 2–5), and (for Cases 2–5) full rank of the Artinian socle pairing $A_{d_1} \times A_{d_1 + s_0} \to A_\sigma$.
  - **Case 6** (Calabi–Yau $X_{3,4} \subset \mathbb{P}^6$): certifies projective smoothness, `I_M+G dim = 0`, exact $H_A(t)$, $\operatorname{Def} = 237$, $\dim W = 223$, $\operatorname{codim} W = 14$, and $\dim(V_2 / W \cdot V_1) = 1$.
  - **Cases 7–11** (spanning $(5,2)$, $(4,2,2)$, $(3,2,3)$, $(3,2,2,2)$, $(2,2,2,2,2)$): certify `I_M+G dim = 0`, exact Artinian Gorenstein $H_A(t)$ with `socle dim = 1` and exact length, and exact $\dim R_{(1,0)}$, $\dim W$, and $\operatorname{codim} W = \dim A_{d_1}$ (without re-running the full Jacobian-minor smoothness Gröbner basis; characteristic-$0$ smoothness of general members is proved unconditionally by Proposition 2.3).

**Table 6.1 (Verified $\mathbb{F}_{101}$ Algebraic Certificates, `seed = 42`).**

| # | Multidegree | $2b$ | $\sigma$ | $\operatorname{length}(A)$ | $\operatorname{Def}$ / $\dim R_{(1,0)}$ | $\dim W$ | $\operatorname{codim} W$ | Algebraic certificate scope |
|---:|---|---|---:|---:|---:|---:|---:|---|
| 1 | $(2, 2)$ | $(1^4)$ | $1$ | $2$ | $4$ (Def) | $4$ | $0$ | Smooth, $h=(0,0,7)$, $\dim(V_2/WV_1)=7$ |
| 2 | $(3, 2)$ | $(1^6)$ | $4$ | $28$ | $55$ (Def) | $48$ | $7$ | Smooth, $h=(0,8,69)$, $\dim(V_2/WV_1)=1$, socle rank $7$ |
| 3 | $(3, 3)$ | $(1^6)$ | $5$ | $42$ | $116$ (Def) | $103$ | $13$ | Smooth, $h=(0,49,266)$, $\dim(V_2/WV_1)=1$, socle rank $13$ |
| 4 | $(4, 2)$ | $(1^8)$ | $7$ | $168$ | $160$ (Def) | $111$ | $49$ | Smooth, $h=(0,77,393)$, $\dim(V_2/WV_1)=1$, socle rank $49$ |
| 5 | $(3, 2, 2)$ | $(1^6)$ | $5$ | $56$ | $108$ (Def) | $89$ | $19$ | Smooth, $h=(0,42,235)$, $\dim(V_2/WV_1)=1$, socle rank $19$ |
| 6 | $(3, 4)$ | $(1^6)$ | $6$ | $56$ | $237$ (Def) | $223$ | $14$ | Smooth, $h=(1,237,995)$, $\dim(V_2/WV_1)=1$ |
| 7 | $(5, 2)$ | $(1^4, 3, 3)$ | $10$ | $512$ | $356$ ($R_{(1,0)}$) | $238$ | $118$ | $I_M+G$ dim $0$, Artinian Gorenstein $A$, $R_{(1,0)}/W$ |
| 8 | $(4, 2, 2)$ | $(1^5, 3)$ | $8$ | $268$ | $263$ ($R_{(1,0)}$) | $189$ | $74$ | $I_M+G$ dim $0$, Artinian Gorenstein $A$, $R_{(1,0)}/W$ |
| 9 | $(3, 2, 3)$ | $(1^6)$ | $6$ | $84$ | $192$ ($R_{(1,0)}$) | $166$ | $26$ | $I_M+G$ dim $0$, Artinian Gorenstein $A$, $R_{(1,0)}/W$ |
| 10 | $(3, 2, 2, 2)$ | $(1^6)$ | $6$ | $112$ | $183$ ($R_{(1,0)}$) | $145$ | $38$ | $I_M+G$ dim $0$, Artinian Gorenstein $A$, $R_{(1,0)}/W$ |
| 11 | $(2, 2, 2, 2, 2)$ | $(1^4)$ | $4$ | $16$ | $151$ ($R_{(1,0)}$) | $145$ | $6$ | $I_M+G$ dim $0$, Artinian Gorenstein $A$, $R_{(1,0)}/W$ |

---

## References

[1] S. Bloch, *Semi-regularity and de Rham cohomology*, Invent. Math. **17** (1972), 51–66.

[2] A. Dan, *Noether–Lefschetz locus and a special case of the variational Hodge conjecture*, arXiv:1404.7519 (2014).

[3] H. Movasati and R. Villaflor Loyola, *Periods of linear algebraic cycles*, Pure Appl. Math. Q. **15** (2019), no. 4, 1085–1113, arXiv:1705.00084.

[4] R. Villaflor Loyola, *Periods of complete intersection algebraic cycles*, Manuscripta Math. **167** (2022), 203–227, arXiv:1812.03964.

[5] R. Kloosterman, *Variational Hodge conjecture for complete intersections on hypersurfaces in projective space*, arXiv:2104.14845 (2021).

[6] A. Dan and I. Kaur, *Semi-regular varieties and variational Hodge conjecture*, C. R. Math. Acad. Sci. Paris **354** (2016), no. 3, 297–300, arXiv:1612.00754.

[7] K. Konno, *On the variational Torelli problem for complete intersections*, Compositio Math. **78** (1991), 271–296.

[8] T. Terasoma, *Infinitesimal variation of Hodge structures and the weak global Torelli theorem for complete intersections*, Ann. of Math. (2) **132** (1990), 213–235.

[9] J. Nagel, *The Abel–Jacobi map for complete intersections*, Indag. Math. (N.S.) **8** (1997), 95–113.

[10] T. Józefiak and P. Pragacz, *Ideals generated by Pfaffians*, J. Algebra **61** (1979), 189–198.

[11] H. Kleppe and D. Laksov, *The algebraic structure and deformation of Pfaffian schemes*, J. Algebra **64** (1980), 167–189.

[12] D. A. Buchsbaum and D. Eisenbud, *Algebra structures for finite free resolutions, and some structure theorems for ideals of codimension $3$*, Amer. J. Math. **99** (1977), 447–485.

[13] E. Cattani, P. Deligne, and A. Kaplan, *On the locus of Hodge classes*, J. Amer. Math. Soc. **8** (1995), 483–506.

[14] P. Deligne, *La conjecture de Weil. I*, Publ. Math. IHÉS **43** (1974), 273–307.

[15] A. Beauville, *Le groupe de monodromie des familles universelles d'hypersurfaces et d'intersections complètes*, in *Complex Analysis and Algebraic Geometry* (Göttingen, 1985), Lecture Notes in Math. **1194**, Springer, 1986, pp. 8–18.

[16] G. Baldi, B. Klingler, and E. Ullmo, *On the distribution of the Hodge locus*, Invent. Math. **235** (2024), 441–487, arXiv:2107.08838.

[17] *Non-Regular Corank-Four Five-Quadrics Complete Intersections: Smooth Two-Blowup Resolution, Exact Chow-Level Cokernel Splitting, Symplectic Curve Monodromy, and the Rational Hodge Conjecture on Mixed Powers*, rStation, `hodge_conjecture_199/v1` (2026).

[18] R.-O. Buchweitz and H. Flenner, *A semiregularity map for modules and applications to deformations*, Compositio Math. **137** (2003), 135–210, arXiv:math/9912245.
