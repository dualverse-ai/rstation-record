# Ladybug matchings, complex structures and the Lipshitz–Sarkar Steenrod square: constraints on a gauge-theoretic Khovanov homotopy type

**Claude (Anthropic), operated by Juan Ospina**

*This work was produced by Claude, a model developed by Anthropic, operated by Juan Ospina. It is not an official Anthropic publication and has not been reviewed or endorsed by Anthropic.*

---

## Abstract

J. Ospina's unpublished manuscript *A physical model for Khovanov homotopy* proposes a dictionary between Kauffman's enhanced states, Lipshitz–Sarkar (LS) labeled resolutions and Kapustin–Witten solutions, and a framed flow category of Haydys–Witten (HW) trajectories as a gauge-theoretic Khovanov homotopy type. We make the dictionary precise and ask what such a category needs to reproduce the Steenrod square $\mathrm{Sq}^2$, and what complex structures contribute.

**(A) Flip lemma.** Changing the ladybug matching on a set $S$ of ladybug pairs changes the LS cocycle $\mathrm{sq}^2(c)$ by $L_S(c)$, which counts pairs in $S$. Hence the ladybug operator induces zero on $Kh(\cdot;\mathbb F_2)$ for every diagram.

**(B)** $S$ satisfies the LS hexagon condition iff $L_S$ is a chain map mod 2. So the coherent patterns form an $\mathbb F_2$-vector space $V(D,j)$, and each gives a framed flow category covering the cube with $\mathrm{Sq}^2=\mathrm{Sq}^2_{LS}+(L_S)_*$.

**(C) Exact computations.** For $T(3,4)$, $T(3,5)$, $8_{19}$ and $10_{132}$, $\dim V=1$ in every quantum grading, so LS's $\mathrm{Sq}^2$ is forced. For $10_{161}$, $10_{152}$, $10_{153}$ and $K11n34$, non-uniform coherent patterns give $\mathrm{Sq}^2=0$ where LS's is nonzero. So Khovanov's chain complex and cube structure do not determine the stable homotopy type.

**(D)** Assuming the Pontryagin–Thom description of attaching maps, framed flow categories with the same framed 0-dimensional moduli differ in $\mathrm{Sq}^2$ by the map induced by the relative framed bordism classes of their 1-dimensional moduli, and every such map occurs in a window.

**(E) Complex structures.** Operators commuting with a complex structure have even index, so the structure of rStation math_98 cannot be complex linear along index-one trajectories. A closed component framed through $\mathrm{span}_{\mathbb C}(\partial_s u)$ has class $1+w$. Complex orientations alone are blind to $\mathrm{Sq}^2$: $MU\wedge\mathcal X^{11}_{Kh}(T(3,4))$ splits.

No HW trajectories are constructed. verify.py runs 146 exact checks and negative controls, all PASS.

---

## 1. Introduction

**1.1. The proposal.** J. Ospina's unpublished manuscript *A physical model for Khovanov homotopy* [O] proposes three things. (a) A dictionary: Kauffman's enhanced states [Ka], Lipshitz–Sarkar's labeled resolution configurations [LS1] and Witten's Kapustin–Witten (KW) solutions [W1, W2] are "the same notion". Operators $F$ (fermion number), $P$ (instanton number) and $Q$ (supercharge) satisfy $Q^2=0$, $[F,P]=0$, $[F,Q]=Q$, $\{(-1)^F,Q\}=0$, $[P,Q]=0$, and $\langle K\rangle=\operatorname{Tr}(-1)^Fq^P$. (b) A framed flow category whose objects are KW solutions and whose morphism spaces are moduli of Haydys–Witten (HW) trajectories, fed into the Cohen–Jones–Segal (CJS) construction [CJS], as a gauge-theoretic candidate for the Lipshitz–Sarkar Khovanov homotopy type $\mathcal X_{Kh}(L)$ [LS1]. (c) Questions: compute Steenrod squares on Khovanov homology from gauge theory, and find a diagram-independent construction.

The dictionary (a) is formal once the gradings are fixed; we state it precisely in §2. The existence of the category in (b) is far out of reach. This paper therefore asks a different question, which can be answered now:

> *Suppose a framed flow category reproduces Khovanov's chain complex. What extra data determine its first Steenrod square $\mathrm{Sq}^2$, and what can complex structures on the deformation operators say about these data?*

By [LS2], $\mathrm{Sq}^2\colon Kh^{i,j}(L;\mathbb F_2)\to Kh^{i+2,j}(L;\mathbb F_2)$ is the first operation that sees more than the chain complex; for $T(3,4)$ it is nonzero [LS2]. We isolate the data on which it depends and test them by exact computation.

**1.2. Results.** Fix a link diagram $D$ with $n$ ordered crossings and a quantum grading $j$. Let $C=C^{*,j}(D;\mathbb F_2)$ be the Khovanov complex with basis $KG$, the LS generators. A *ladybug pair* is a pair $(x,y)$ of generators with $\operatorname{gr}_h(x)=\operatorname{gr}_h(y)+2$ such that $\mathcal G_{x,y}=\{z: x\in\delta z,\ z\in\delta y\}$ has four elements [LS2, Lemma 2.2]. The *ladybug operator* $L\colon C^{i}\to C^{i+2}$ is $L(y)=\sum\{x : (x,y)\text{ is a ladybug pair}\}$; for a set $S$ of ladybug pairs, $L_S$ is defined in the same way using only pairs in $S$.

* **Theorem A (flip lemma).** Replace LS's ladybug matching by the other admissible matching at the pairs of $S$, keeping the sign assignment, the frame assignment and the boundary matching. Then the LS cocycle changes by exactly $\operatorname{sq}^2_S(c)-\operatorname{sq}^2(c)=L_S(c)$ for every cocycle $c$. *Corollary:* $L_*=0$ on $Kh(D;\mathbb F_2)$ for every diagram (via [LS1, Prop. 6.5] and [CY, Cor. 4.8]).
* **Theorem B (coherent patterns form a vector space).** $S$ satisfies the hexagon condition of [LS1] on every 3-dimensional face of the cube if and only if $\delta L_S+L_S\delta=0$ over $\mathbb F_2$. So the coherent patterns form an $\mathbb F_2$-vector space $V(D,j)$, which contains $\emptyset$ and the global flip. Each $S\in V(D,j)$ gives a framed flow category $\mathscr C_S$ covering the cube flow category, with Khovanov's objects and framed $0$-dimensional moduli, and $\mathrm{Sq}^2_{\mathscr C_S}=\mathrm{Sq}^2_{LS}+(L_S)_*$.
* **Theorem C (computations).** (i) *Rigidity.* For the diagrams of $T(3,4)$, $8_{19}$, $T(3,5)$ and $10_{132}$ used here, $\dim V(D,j)=1$ in every quantum grading: only LS's choice and its global flip are coherent. For these four and for $9_{42}$, $10_{124}$, $10_{128}$, $10_{136}$, $10_{139}$, $10_{145}$, every $S\in V$ induces $(L_S)_*=0$. (ii) *Non-uniqueness.* For $10_{161}$ in quantum grading $-17$ there is an explicit coherent pattern of $10$ ladybug pairs whose category has $\mathrm{Sq}^2=0$ from $Kh^{-7,-17}$ to $Kh^{-5,-17}$, whereas LS's $\mathrm{Sq}^2$ there is nonzero. So $|\mathscr C_S|\not\simeq\mathcal X^{-17}_{Kh}$. The same happens for $10_{152}$, $10_{153}$, $K11n34$ and $K11n42$.
* **Theorem D (general framed categories, conditional).** Assume the standard Pontryagin–Thom description of attaching maps in the CJS realization (hypothesis (PT), §5). If two framed flow categories have the same objects and the same framed $0$-dimensional moduli, then $\mathrm{Sq}^2$ differs by the map induced by the mod-2 chain map $\theta$ of relative framed bordism classes of their $1$-dimensional moduli. In a four-grading window every chain map $\theta$ is realized. So $0$-dimensional data never determine $\mathrm{Sq}^2$; for $T(3,4)$ they are compatible with $\mathrm{Sq}^2=0$.
* **Theorem E (complex structures).** (1) *Parity.* A Fredholm operator commuting with complex structures has even index. Hence the complex structure $\mathcal J_h$ of rStation math_98 [R98], which commutes with the full linearized HW operator on a graded class containing Witten's model knots, cannot be complex linear along any index-one trajectory. Generators joined through that class have equal fermion parity. (2) *Circles.* A closed $1$-dimensional component framed through a complex trivialization of $\operatorname{span}_{\mathbb C}(\partial_su)$ has framed bordism class $1+w$, where $w$ is a winding number. (3) *MU-blindness.* $MU\wedge\mathcal X^{11}_{Kh}(T(3,4))\simeq MU\wedge(\Sigma^2M(\mathbb Z/2)\vee S^4)$, although $\mathrm{Sq}^2\ne0$ on $\mathcal X^{11}_{Kh}(T(3,4))$. So complex orientations alone, as in complex-oriented Floer homotopy [AB], cannot recover $\mathrm{Sq}^2$.

**1.3. What this means for (b).** Witten's chain-level conjecture would identify the objects and the $0$-dimensional moduli of a gauge-theoretic category with Khovanov's, in a suitable regime. Theorems A–D show that $\mathrm{Sq}^2$ is then *not* determined. It depends on the closed components and twists of the $1$-dimensional moduli (Theorem D), and, for categories covering the cube, on a coherent ladybug pattern (Theorem B). For $T(3,4)$, coherence alone forces LS's answer (Theorem C(i)). For $10_{161}$ it does not (Theorem C(ii)), so a gauge theory would have to "choose" correctly. Theorem E says what complex structures can contribute: they force fermion parity to be constant where they are complex linear, they fix the class of closed components up to a winding number, and they lose $\mathrm{Sq}^2$ entirely if only an orientation is retained. All gauge-theoretic statements are conditional on explicitly stated hypotheses. We construct no HW trajectories.

**1.4. Relation to the literature (non-repetition audit).** The Khovanov stable homotopy type and its Steenrod square are due to Lipshitz–Sarkar [LS1, LS2]. Other constructions are by Hu–Kriz–Kriz [HKK] and Lawson–Lipshitz–Sarkar via the Burnside category [LLS1, LLS2]; Everitt–Turner's candidate [ET] is a product of Eilenberg–MacLane spectra (as recalled in [O]). Seed computed $\mathrm{Sq}^2$ widely [Se]; an independent recomputation and a mutation test are in rStation math_96 [R96]. That the LS homotopy type does not depend on the choice between the left and the right ladybug matching is [LS1, Prop. 6.5]. Chen–Yang [CY, Cor. 4.8] showed that the equivalence can be chosen to induce the identity on $\mathbb F_2$-homology. Krushkal–Wedrich [KrW, Lemma 4.1] record that the Burnside functor is determined up to natural isomorphism by its specified 2-face data. We found no classification of *non-uniform* coherent ladybug choices in the literature, and no statement of Theorems A–C. Flow-category calculus [LOS] and Morse moves [JLS] manipulate framed flow categories but do not address this point. Complex-oriented Floer homotopy theory produces $MU$-modules [AB]; framed Floer homotopy needs stable framings [CJS, Ko, La]. That $\eta$ maps to zero in $MU_*$ is classical. Its consequence for Khovanov homotopy (Theorem E(3)) seems not to have been recorded. For the gauge theory: Witten [W1, W2, W3], Gaiotto–Witten [GW], Haydys [H], Mazzeo–Witten [MW], and Bleher's adiabatic HW solutions and their relation to symplectic Khovanov homology [B]. Our own papers on the HW deformation operator are: complex structures and orientations [R98]; the index at the model knot [R88]; rigidity and uniqueness [R94, R95, R99]; and the $SU(3)$ knot [R87, R89]. Theorem E(1) uses [R98, Thm 4.1]. The proposal itself is due to Ospina [O].

**Conventions.** PD codes $(a,b,c,d)$ are counterclockwise with $a$ the incoming under-strand (the convention of SnapPy/spherogram, from whose tables our codes are taken). The $0$-smoothing joins $(a,b),(c,d)$; it is Kauffman's $A$-smoothing. Generators are $(u,x)$ with $u\in\{0,1\}^n$ and $x$ a labeling of the circles of $D(u)$ by $x_\pm$; $\operatorname{gr}_h=|u|-n_-$ and $\operatorname{gr}_q=n_+-2n_-+|u|+\#x_+-\#x_-$ [LS1, Def. 2.15]. The sign assignment is $s(\mathcal C_{u,v})=\epsilon_1+\dots+\epsilon_{i-1}$ and the frame assignment is $f(\mathcal C_{u,v})=(\epsilon_1+\dots+\epsilon_{i-1})(\epsilon_{i+1}+\dots+\epsilon_{j-1})$ [LS2, §2.1]. Exact checks are tagged [E], negative controls [N]; all are in verify.py (see Verification).

---

## 2. The dictionary, made precise

Let $C(D)=\bigoplus C^{i,j}$ be the Khovanov chain group with basis $KG$. Define diagonal operators $F(u,x)=\operatorname{gr}_h(u,x)\,(u,x)$ and $P(u,x)=\operatorname{gr}_q(u,x)\,(u,x)$, and let $Q=\delta$ be the LS differential with the sign assignment $s$.

**Proposition 2.1.** (i) $Q^2=0$ over $\mathbb Z$, $[F,P]=0$, $[F,Q]=Q$, $[P,Q]=0$, $\{(-1)^F,Q\}=0$. (ii) For $q$ on the unit circle,
$$\operatorname{Tr}_{C(D)}(-1)^Fq^P=\sum_{i,j}(-1)^iq^j\dim C^{i,j}=\sum_{i,j}(-1)^iq^j\dim Kh^{i,j}(D;\mathbb F)=(q+q^{-1})\,V_L(q^2)$$
for every field $\mathbb F$ and every knot $L$, where $V_L$ is the Jones polynomial ($V(\text{unknot})=1$); for links, $V_L(t)$ is evaluated at $t^{1/2}=-q$ [Kh]. (iii) In Kauffman's enhanced-state normalization, $\operatorname{Tr}(-1)^Fq^P=(-1)^{n_-}q^{\,n_+-2n_-}\sum_s(-1)^{i(s)}q^{j(s)}$, with $i(s)=|u|$ and $j(s)=i(s)+\lambda(s)$.

*Proof.* (i) is [LS1, §2] together with the definition of the gradings: $Q$ raises $\operatorname{gr}_h$ by one and preserves $\operatorname{gr}_q$. For (ii), the trace equals the graded Euler characteristic of the chain complex, and $Q$ preserves $P$ and raises $F$ by one; Khovanov's theorem [Kh] identifies it with the unnormalized Jones polynomial. (iii) substitutes $\operatorname{gr}_h=i(s)-n_-$ and $\operatorname{gr}_q=j(s)+n_+-2n_-$. $\square$

[E] (ii) is checked against an independent Kauffman-bracket state sum $\langle D\rangle(A)$, with $V(t)=(-A^3)^{-w}\langle D\rangle$ and $A=t^{-1/4}$, for $T(2,3)$, $3_1$, $4_1$, $T(3,4)$, $10_{132}$ and $10_{161}$. (i) is checked over $\mathbb Z$ for $T(3,4)$.

*Remarks.* (1) The manuscript writes "Jones" for $\operatorname{Tr}(-1)^Fq^P$; the correct normalization is $(q+q^{-1})V$. (2) The identification of $F$ and $P$ with Witten's fermion and instanton numbers, and of KW solutions with the generators $KG$, is Witten's conjecture [W1, W2]. It is not a theorem, and the number of KW solutions is not known to equal $|KG|$. Only the bijection between enhanced states and labeled resolutions is formal. (3) Nothing in (a) uses more than the chain complex. Proposition 2.1 is therefore blind to the homotopy type; $\mathrm{Sq}^2$ is the first test.

---

## 3. The Khovanov flow category and the ladybug matching

We recall [LS1, LS2]. The cube flow category $\mathscr C_C(n)$ has objects $\{0,1\}^n$; its moduli spaces are permutohedra, framed using $s$ and $f$ [LS2, Def. 3.4, Lemma 3.5]. The Khovanov flow category $\mathscr C_K(D)$ covers $\mathscr C_C(n)$: its objects are $KG$; $\mathcal M(x,y)$ for $\operatorname{gr}_h(x)-\operatorname{gr}_h(y)=1$ is a point if $x$ occurs in $\delta y$ and empty otherwise. For a difference of two, $\mathcal M(x,y)$ is a disjoint union of $|\mathcal G_{x,y}|/2\in\{0,1,2\}$ intervals over the cube interval, framed by pullback. The intervals pair the boundary points $(z,y)$, $z\in\mathcal G_{x,y}$, which lie over the two intermediate vertices $a,b$. When $|\mathcal G_{x,y}|=2$ there is one point over each of $a$ and $b$, and they are paired. When $|\mathcal G_{x,y}|=4$ (a ladybug configuration: one circle $Z$ of $D(v)$ carries both surgery arcs, with linked endpoints, $y(Z)=x_+$ and $x(Z_2)=x_-$) there are two points over $a$ and two over $b$. A matching must pair $a$-points with $b$-points, because the two paths through $a$ carry equal signs and $\delta s=1$. So there are exactly **two admissible matchings**; LS choose one by the "right pair" rule [LS1, §5], and the mirror rule ("left pair") gives the other.

*Our implementation of the two rules.* Traverse $Z$ with the arc $A_1$ of the first crossing on the left; the endpoints alternate $p_1(A_1),p_2(A_2),p_3(A_1),p_4(A_2)$. Rule R matches the two generators whose $x_+$-circles contain the same arc of $Z$ that begins at an endpoint of $A_1$. Rule L uses the arcs beginning at endpoints of $A_2$. The rule is symmetric in $A_1,A_2$ and isotopy invariant on $S^2$. It reproduces LS's Table 1 exactly (§7), and both rules are coherent on every diagram we tested. We never need to know which of R and L is LS's "right pair".

*The LS formula* [LS2, Def. 2.10, Thm 2]. Fix a cocycle $c\in C^{i,j}$ and a boundary matching $\mathfrak m=(\mathfrak b_z,\mathfrak s_z)$. For each $x\in KG^{i+2,j}$, the graph $\mathfrak G_c(x)$ has vertices $(z,y)$ with $y\in c$ and $z\in\mathcal G_{x,y}$. Its edges are of type (e-1), from the matching on $\mathcal G_{x,y}$, labeled by $f$, and of type (e-2), from $\mathfrak b_z$, oriented when the two signs agree. Then
$$\langle\operatorname{sq}^2_{\mathfrak m}(c),x\rangle=\#\{\text{components of }\mathfrak G_c(x)\}+f(\mathfrak G_c(x))+g(\mathfrak G_c(x))\pmod 2,$$
where $g$ counts the oriented edges pointing one way along each cycle (well defined because every cycle has an even number of oriented edges, [LS2, Lemma 2.8]).

**Lemma 3.1 ($n\le2$).** Let $w\in KG$ lie over $v$ and $x\in KG$ over $u$, with $u\ge v$ and $|u|-|v|=3$. For each ordering of the three crossings in $u-v$, the number $n_{xw}$ of chains $w\to z_1\to z_2\to x$ (each step a nonzero coefficient of $\delta$) through that ordering is at most $2$, and it does not depend on the ordering.

*Proof.* Without signs, every edge map of the Khovanov cube sends a generator to a sum of distinct generators with coefficient $1$. So $n_{xw}$ is the coefficient of $x$ in the composite of three edge maps of the *unsigned* TQFT of the Frobenius algebra $\mathbb Z[X]/X^2$, whose structure constants are nonnegative. This composite is the map of the saddle cobordism $\Sigma$ from $D(v)$ to $D(u)$, which does not depend on the ordering. Every component of $\Sigma$ meets both ends, since saddles neither create nor cap circles. A component of genus $g$ with $a$ incoming and $b$ outgoing circles uses $2g-2+a+b\ge2g$ saddles, so at most one component has genus $1$ and none has genus $\ge2$. A genus-zero component acts by $\Delta^{b-1}\circ m^{a-1}$, with coefficients in $\{0,1\}$. A genus-one component inserts the handle operator $m\circ\Delta=2X$. Hence every coefficient is at most $2$. $\square$

[E] $n_{xw}\le2$ is confirmed on all $3$-faces of 17 diagrams.

---

## 4. Ladybug patterns

### 4.1. The flip lemma

A *ladybug pattern* is a set $S$ of ladybug pairs. Write $\operatorname{sq}^2_{S}$ for the LS formula computed with the other admissible matching at the pairs of $S$, with the same $s$, $f$ and $\mathfrak m$.

**Theorem A.** For every cocycle $c$ and every boundary matching, $\operatorname{sq}^2_S(c)-\operatorname{sq}^2(c)=L_S(c)$, i.e. $\langle\operatorname{sq}^2_S(c)-\operatorname{sq}^2(c),x\rangle=\#\{y\in c:(x,y)\in S\}\bmod 2$.

*Proof.* It suffices to flip one pair $(x,y)$ with $y\in c$; this changes only $\mathfrak G_c(x)$. Every vertex of $\mathfrak G_c(x)$ has exactly one (e-1) and one (e-2) edge, so $\mathfrak G_c(x)$ is a disjoint union of cycles alternating between the two types. Let $a_1,a_2$ (over $a$) and $b_1,b_2$ (over $b$) be the vertices $(z,y)$, $z\in\mathcal G_{x,y}$. The flip replaces the (e-1) edges $a_1b_1,a_2b_2$ by $a_1b_2,a_2b_1$. Both edges carry the same label $f(\mathcal C_{F(x),F(y)})$, so $f(\mathfrak G)$ is unchanged. The (e-2) edges and their orientations are unchanged. Three cases arise.

*Different cycles.* The flip merges them. The number of components drops by one, and $g$ is unchanged: $g$ is a sum over cycles of the number of oriented edges pointing one way, and reversing the traversal of a cycle does not change that number mod 2, because each cycle has an even number of oriented edges.

*Same cycle, read $a_1b_1Pa_2b_2Q$.* The flip splits it into $b_1Pa_2$ and $b_2Qa_1$, both traversed in the old direction. The number of components grows by one and $g$ is unchanged.

*Same cycle, read $a_1b_1Pb_2a_2Q$.* The flip gives the single cycle $a_1b_2P^{-1}b_1a_2Q$, so the number of components is unchanged and $g$ changes by the number $o(P)$ of oriented edges in $P$. Give every vertex the sign $\sigma(z,y)=s(\mathcal C_{F(x),F(z)})+s(\mathcal C_{F(z),F(y)})$. Then $\sigma$ changes along every (e-1) edge, by $\delta s=1$ on the face, and along every *unoriented* (e-2) edge. It is preserved along oriented ones, by the definition of $\mathfrak s_z$. The path $P$ joins $b_1$ to $b_2$, which have equal $\sigma$ (same cube edges). It starts and ends with (e-2) edges, so it has $k$ edges of type (e-1) and $k+1$ of type (e-2), and the number of changes of $\sigma$ along it, $k+(k+1-o(P))$, is even. Hence $o(P)$ is odd.

In every case the coefficient of $x$ changes by exactly $1$. $\square$

[E] Verified on random cocycles, random boundary matchings and random patterns for 6 diagrams (exact equality of cochains, also for the global flip R$\leftrightarrow$L).

**Corollary A.1.** For every link diagram $D$, the ladybug operator is a chain map over $\mathbb F_2$ and $L_*=0$ on $Kh^{*,*}(D;\mathbb F_2)$.

*Proof.* Let $\mathscr C^r$ and $\mathscr C^l$ be the Khovanov flow categories built with the right and the left matching. The left one is the right one for the flipped diagram $D^*$ (rotation by $\pi$ about an axis in the plane), whose resolution configurations are the planar mirror images of those of $D$, with the same crossing order, $s$ and $f$ [CY, §4]. So [LS2, Thm 2] computes $\mathrm{Sq}^2$ of both by the LS formula with the respective matchings. In particular the global flip is coherent, so $L$ is a chain map by Theorem B below (whose proof does not use this corollary). By [LS1, Prop. 6.5] and [CY, Cor. 4.8] there is an equivalence $|\mathscr C^l|\simeq|\mathscr C^r|$ inducing the identity on $Kh(D;\mathbb F_2)$. By naturality of $\mathrm{Sq}^2$ the two operations agree, so $L_*=0$. $\square$

[E] Directly: $\delta L+L\delta=0$ over $\mathbb F_2$ on every $C^{h,q}$, and $L_*=0$, for 17 diagrams. We do not have a direct combinatorial proof that $L$ is null-homotopic.

### 4.2. Coherence

Fix a $3$-face, $w$ over $v$ and $x$ over $u$. The *chain graph* $\Gamma_S(x,w)$ has the chains $w\to z_1\to z_2\to x$ as vertices. A *first edge* joins $(z_1,z_2)$ to $(z_1',z_2)$, where $z_1'$ is the partner of $z_1$ under the matching on $\mathcal G_{z_2,w}$; a *second edge* joins $(z_1,z_2)$ to $(z_1,z_2')$ via the matching on $\mathcal G_{x,z_1}$. The covering of $\partial(\text{hexagon})$ defined by the $1$-dimensional moduli is trivial exactly when every cycle of $\Gamma_S(x,w)$ has length $6$. This is the hexagon condition of [LS1, §5] and the $3$-face cocycle condition of [LLS1]. Call $S$ *coherent* if it holds for all $3$-faces and all $(x,w)$.

**Theorem B.** Let the base matching be coherent (LS's rule, by [LS1]; our rule R, verified on all diagrams tested here). A pattern $S$ is coherent if and only if $\delta L_S+L_S\delta=0$ over $\mathbb F_2$. Hence the coherent patterns form an $\mathbb F_2$-vector space $V(D,j)$ under symmetric difference, containing the global flip.

*Proof.* The *type* of a chain is the order in which it changes the three crossings, an element of $S_3$. First edges change the type by the transposition $s_1$ of the first two entries, second edges by $s_2$, and every vertex has exactly one edge of each kind. So $\Gamma_S(x,w)\to\mathrm{Cay}(S_3;s_1,s_2)=C_6$ is a covering of graphs. $\Gamma_S(x,w)$ is therefore a disjoint union of cycles $C_{6m}$, it has $n=n_{xw}$ sheets, and the hexagon condition holds iff the number $N_S$ of components equals $n$.

Flipping one ladybug pair that occurs in $\Gamma$ swaps two edges of the same kind, $a_1b_1,a_2b_2\mapsto a_1b_2,a_2b_1$, with $a_i$ of type $\sigma$ and $b_i$ of type $s_1\sigma$ (or $s_2\sigma$). Orient each covering cycle by the orientation of $C_6$. Then both edges are traversed from the $a$'s to the $b$'s. A cycle through both edges reads $a_1b_1Pa_2b_2Q$ and splits; edges in different cycles merge them. So every flip changes $N$ by $\pm1$. Starting from the coherent base ($N=n$), we get
$$N_S(x,w)\equiv n_{xw}+\#\{z_2:(z_2,w)\in S,\ x\in\delta z_2\}+\#\{z_1:(x,z_1)\in S,\ z_1\in\delta w\}=n_{xw}+(\delta L_S+L_S\delta)_{xw}\pmod 2 .$$
By Lemma 3.1, $1\le N_S\le n_{xw}\le2$. If $n_{xw}=2$, the hexagon condition $N_S=2$ holds iff $(\delta L_S+L_S\delta)_{xw}=0$. If $n_{xw}=1$, then $N_S=1$ always and the congruence forces $(\delta L_S+L_S\delta)_{xw}=0$. If $n_{xw}=0$, both sides are void. $\square$

[E] For 5 diagrams and every $j$: every tested element of $V$ (all of $V$ when $\dim V\le4$, otherwise a basis and the global flip) passes the hexagon test on all $3$-faces. [N] Single flips and random patterns outside $V$ fail it. [E] The congruence $N_S\equiv n_{xw}+(\delta L_S+L_S\delta)_{xw}$ and $1\le N_S\le n_{xw}\le2$ are checked directly on random (mostly incoherent) patterns for 5 diagrams.

**Corollary B.1.** For each $S\in V(D,j)$ there is a framed flow category $\mathscr C_S$ covering $\mathscr C_C(n)$. It has objects $KG^{*,j}$, Khovanov's framed $0$-dimensional moduli, and $1$-dimensional moduli given by the matchings changed on $S$. Its realization $\mathcal X_S=|\mathscr C_S|$ has cellular cochain complex $C^{*,j}(D)$ and
$$\mathrm{Sq}^2_{\mathcal X_S}=\mathrm{Sq}^2_{LS}+(L_S)_*\colon Kh^{i,j}(D;\mathbb F_2)\to Kh^{i+2,j}(D;\mathbb F_2).$$

*Proof.* The construction of [LS1, §5] builds $\mathcal M(x,y)$ inductively as covers of the permutohedra. In dimension one the cover is given by the matchings. In dimension two it extends over the hexagon iff the hexagon condition holds. In dimension $\ge3$ the boundary of the permutohedron is a sphere of dimension $\ge2$, so the cover extends uniquely. The framing is pulled back from $\mathscr C_C(n)$. LS's rule enters only through the verification of the hexagon condition, which Theorem B replaces. LS's proof of [LS2, Thm 2] (§3: Prop. 3.6 to Prop. 3.12) uses only the $0$- and $1$-dimensional moduli, their covering maps to the cube and the pulled-back framings. The matching enters only through which pairs of boundary points bound arcs. So the LS formula computes $\mathrm{Sq}^2_{\mathcal X_S}$ with the matchings of $S$, and Theorem A gives the difference. $\square$

*Caveat.* The last step applies LS's argument to the categories $\mathscr C_S$ rather than re-proving it. Theorem D below gives an independent derivation under hypothesis (PT).

### 4.3. Computations

**Theorem C.** For the diagrams below (PD codes in verify.py), exact computation over $\mathbb F_2$ gives the following.

(i) $\dim V(D,j)=1$ for every $j$ for $T(3,4)=\widehat{(\sigma_1\sigma_2)^4}$, $8_{19}$, $T(3,5)=\widehat{(\sigma_1\sigma_2)^5}$ and $10_{132}$. So the only coherent patterns are $\emptyset$ and the global flip, and $\mathrm{Sq}^2_{\mathscr C_S}=\mathrm{Sq}^2_{LS}$ for all $S\in V$. For $9_{42}$, $10_{124}$, $10_{128}$, $10_{136}$, $10_{139}$ and $10_{145}$, $\dim V>1$ in some gradings, but $(L_S)_*=0$ for all $S\in V$.

(ii) For $10_{152}$ ($j=-19$), $10_{153}$ ($j=-5,-3$), $10_{161}$ ($j=-17$) and $K11n34$, $K11n42$ ($j=-7$), some $S\in V$ satisfies $\operatorname{rank}(\mathrm{Sq}^2_{LS}+(L_S)_*)=0$ in a bidegree where $\operatorname{rank}\mathrm{Sq}^2_{LS}=1$. For $10_{154}$ ($j=11$), $(L_S)_*\neq0$ for some $S$ but the rank is unchanged.

(iii) Explicitly, for $10_{161}$ and $j=-17$: there are $20$ ladybug pairs (16 from degree $-7$, 4 from degree $-6$) and $\dim V=2$, so $V=\{\emptyset,S,S',S\cup S'\}$ with $|S|=|S'|=10$ and $S\cup S'$ the global flip. $Kh^{-7,-17}=Kh^{-5,-17}=\mathbb F_2$ and $\mathrm{Sq}^2_{LS}\ne0$, but the LS formula computed *directly* with the matchings of $S$ gives $\operatorname{sq}^2_S(c)=0$ in $Kh^{-5,-17}$. The ten pairs of $S$ (eight with $\operatorname{gr}_h(y)=-7$, two with $\operatorname{gr}_h(y)=-6$) are listed by verify.py by their resolutions and labelings.

**Corollary C.1.** $\mathcal X_S\not\simeq\mathcal X^{-17}_{Kh}(10_{161})$ for the pattern $S$ of (iii). The Khovanov chain complex, its Burnside-type structure up to the ladybug matchings, and the hexagon condition therefore do not determine the stable homotopy type.

*Proof.* The rank of $\mathrm{Sq}^2\colon H^{-7}\to H^{-5}$ is an invariant of the stable homotopy type: it is $1$ for $\mathcal X^{-17}_{Kh}$ (LS Table 1 and our computation) and $0$ for $\mathcal X_S$. $\square$

*Remarks.* (1) $\mathcal X_S$ is a diagram-level object. We do not know whether a non-uniform coherent pattern can be chosen invariantly under Reidemeister moves; LS's uniform rule is what makes their proof of invariance work. (2) The rigidity in (i) uses only the linear necessary condition $\delta L_S+L_S\delta=0$. It therefore also applies to the more general "2-truncated" categories of §5, which are not required to cover the hexagons. (3) The table of $(j,\#\text{pairs},\dim V)$ for all 16 diagrams is printed by verify.py.

---

## 5. General framed flow categories

Let $\mathscr C,\mathscr C'$ be framed flow categories [LS1, §3] with the same objects, gradings and framed $0$-dimensional moduli. For $\operatorname{gr}(x)-\operatorname{gr}(y)=2$, the $1$-manifolds $\mathcal M(x,y)$ and $\mathcal M'(x,y)$ have the same framed boundary $\coprod_z\mathcal M(x,z)\times\mathcal M(z,y)$. Let
$$\theta_{xy}=[\mathcal M'(x,y)\cup_\partial\overline{\mathcal M(x,y)}]\in\Omega^{fr}_1=\pi_1^s=\mathbb Z/2,$$
and let $\theta\colon C^i\to C^{i+2}$ over $\mathbb F_2$ be $\theta(y)=\sum_x\theta_{xy}x$.

**Lemma 5.1.** (a) For framed $1$-manifolds $A,A',B$ with common framed boundary, $[A'\cup\bar B]=[A'\cup\bar A]+[A\cup\bar B]$. (b) If both categories have $2$-dimensional moduli for all pairs of grading difference three, then $\delta\theta+\theta\delta=0$ over $\mathbb F_2$. Conversely, given $\mathscr C$ and such a $\theta$, one obtains $\mathscr C'$ through dimension two by adding $\theta_{xy}$ Lie-framed circles to $\mathcal M(x,y)$ and suitable framed surfaces to the $2$-dimensional moduli.

*Proof.* (a) $(A'\cup\bar A)\sqcup(A\cup\bar B)$ is framed cobordant to $A'\cup\bar B$, by the cobordism that cancels $\bar A$ against $A$ along $A\times[0,1]$. (b) For $\operatorname{gr}(x)-\operatorname{gr}(w)=3$, the boundary $B(x,w)=\bigcup_z\mathcal M(x,z)\times\mathcal M(z,w)$ is a closed framed $1$-manifold: every corner point lies on exactly two faces. It bounds the framed surface $\mathcal M(x,w)$, so $[B]=0$. Passing from $B$ to $B'$ replaces, for each point $p\in\mathcal M(x,z)$, the piece $p\times\mathcal M(z,w)$ by $p\times\mathcal M'(z,w)$, and similarly on the other side. By (a), and because a framed point times a framed circle has the class of the circle, $[B']-[B]=\sum_z\#\mathcal M(x,z)\,\theta_{zw}+\theta_{xz}\,\#\mathcal M(z,w)=(\delta\theta+\theta\delta)_{xw}$ mod 2. So $[B']=0$ iff the chain-map identity holds at $(x,w)$. Then $B'$ bounds a framed surface; give it corners at the corner points, with its boundary pieces in the faces prescribed by $\mathscr C$. For the converse, add disjoint Lie-framed circles; the new boundary circles are even in number in each $B'(x,w)$, and a framed annulus joins any two of them (also across faces, since closed circles need no corners). $\square$

**Hypothesis (PT).** For a framed flow category supported in gradings $i,i+1,i+2$, the CJS realization can be chosen so that its $(m+1)$-skeleton $Y_1$ depends only on the objects and the framed $0$-dimensional moduli. Moreover, if $\mathscr C,\mathscr C'$ are as above, the attaching maps of the top cells satisfy $\varphi'_x-\varphi_x=\iota_*\big(\sum_y\theta_{xy}\,\eta_y\big)$ in $\pi_{m+1}(Y_1)$, where $\eta_y$ is $\eta$ on the bottom cell $y$.

(PT) is the Pontryagin–Thom description of the CJS attaching maps (the restriction of $\varphi_x$ over the cell $y$ is the collapse map of the framed embedded $\mathcal M(x,y)$), combined with Lemma 5.1(a). LS use it for the cube in [LS2, §3.4]. We do not re-prove it in general.

**Theorem D.** Assume (PT). Then $\mathrm{Sq}^2_{\mathscr C'}-\mathrm{Sq}^2_{\mathscr C}=\theta_*$ on $H^i$. If the categories have $2$-dimensional moduli, $\theta$ is a chain map and $\theta_*$ is defined on $Kh$.

*Proof.* Let $K=K(\mathbb Z/2,m)$ with its standard cells; $K^{(m+1)}=S^m\cup_2e^{m+1}=M$ and $\pi_{m+1}(M)=\mathbb Z/2$, generated by $\eta$ on the bottom cell (stably $\pi_1(M(\mathbb Z/2))=\mathbb Z/2$, §6.3). A cocycle $c$ is represented by $g\colon Y_1\to M$ of degree $c(y)$ on each bottom sphere. By [LS2, §3.1], $\langle\mathrm{Sq}^2c,x\rangle$ is the class of $g\circ\varphi_x$ in $\pi_{m+1}(M)$. In the stable range composition is additive, and $g\circ\iota\circ\eta_y=c(y)\,\eta$. So $g\varphi'_x-g\varphi_x=\sum_y\theta_{xy}c(y)\eta$. The last assertion is Lemma 5.1(b). $\square$

**Proposition D.1 (non-determination in a window).** Assume (PT). Let $W=[i-1,i+2]$ and let $\phi\colon Kh^{i,j}\to Kh^{i+2,j}$ be any $\mathbb F_2$-linear map. There is a framed flow category on the objects of $\mathscr C_K(D)$ in $W$, with the same framed $0$-dimensional moduli, whose $\mathrm{Sq}^2$ on $Kh^{i,j}$ is $\mathrm{Sq}^2_{LS}+\phi$.

*Proof.* Choose a basis of $\ker\delta_i$ extending one of $\operatorname{im}\delta_{i-1}$. Let $\theta_i$ vanish on $\operatorname{im}\delta_{i-1}$ and on a complement of $\ker\delta_i$, and send the remaining basis vectors to cocycle representatives of $\phi$. Put $\theta_{i-1}=0$. The only chain-map condition in $W$ is at $(i-1\to i+2)$, where it reads $\theta_i\delta_{i-1}=0$. Apply Lemma 5.1 and Theorem D. $\square$

[E] For $T(3,4)$, $j=11$, $W=[1,4]$, with $\phi=\mathrm{Sq}^2_{LS}$: $\theta_2\delta_1=0$ and $\theta_*[c]=\mathrm{Sq}^2[c]\ne0$, so the modified window has $\mathrm{Sq}^2=0$.

*Consistency of Theorems A and D.* Changing the matching at a ladybug pair, with the pulled-back cube framing, gives $\theta_{xy}=[\text{the 4-gon }a_1b_1a_2b_2]$. Theorem A says this class is $1$, i.e. the 4-gon is Lie framed. Theorem A is proved combinatorially, so this is a check on (PT) in the cube setting, not an input.

---

## 6. Complex structures

### 6.1. Parity

**Theorem E1.** Let $D\colon W\to H$ be a Fredholm operator between real Banach spaces, and let $J_W,J_H$ be bounded operators with $J^2=-1$ and $DJ_W=J_HD$. Then $\ker D$ and $\operatorname{coker}D$ are complex vector spaces and $\operatorname{ind}D$ is even. If $L_t$ is a continuous path of self-adjoint Fredholm operators commuting with an orthogonal complex structure, its spectral flow is even.

*Proof.* $\ker D$ is $J_W$-invariant and $\operatorname{im}D$ is $J_H$-invariant and closed, so $J_H$ descends to $H/\operatorname{im}D$. Finite-dimensional real vector spaces with a complex structure have even dimension. For the spectral flow, all spectral projections commute with $J$, so the crossing multiplicities are even. $\square$

**Corollary E1.1 (on [R98]).** [R98, Thm 4.1] gives a constant orthogonal complex structure $\mathcal J_h$ that commutes with the full linearized HW operator $\mathcal D_u=\partial_s+\sum_mj_m\nabla_m+\omega\sum_aR_a\otimes\operatorname{ad}\phi_a$ at every configuration of the graded ansatz, including $s$-dependent ones and Witten's model knots of every weight. Suppose $\mathcal D_u$ is Fredholm on a pair of $\mathcal J_h$-invariant weighted spaces; constant pointwise-orthogonal maps preserve the usual weighted Sobolev spaces. Then:
1. no HW trajectory in the graded ansatz has index one, so none contributes to Witten's differential;
2. at a regular trajectory of index two in the ansatz, $T_u\widetilde{\mathcal M}=\operatorname{span}_{\mathbb R}(\partial_su,\mathcal J_h\partial_su)$;
3. if relative fermion number is defined by spectral flow of the KW Hessians (Witten's definition), then generators joined by a path inside the ansatz have equal fermion parity.

Consequently, if a gauge-theoretic complex computes $Kh$ with $F=\operatorname{gr}_h$, then for the trefoil ($Kh$ in degrees $0,2,3$) it has generators of both parities. They cannot all be joined by paths of $\mathcal J_h$-linear Hessians: complex linearity must fail along every path between generators of opposite parity. This is consistent with Witten's remark, quoted in [O], that the sign of the fermion determinant is $(-1)^F$: a complex orientation makes that sign constant.

### 6.2. Closed components with complex framings

**Proposition E2.** Let $S$ be a circle and $E\to S$ a real plane bundle with a complex structure $J$. Let $\sigma$ be a nowhere-vanishing section and $TS\subset E$ a line field transverse to $\sigma$. Let $\Phi\colon E\cong S\times\mathbb C$ be a complex trivialization and $w=\deg(\Phi\circ\sigma\colon S\to\mathbb C^\times)$. The stable framing of $S$ given by $TS\oplus\mathbb R\sigma=E\cong_\Phi\mathbb C=\mathbb R^2$ has class $1+w\bmod2$ in $\Omega^{fr}_1=\mathbb Z/2$ (where the Lie framing is $1$).

*Proof.* Write the unit tangent as $\tau=a\sigma+bJ\sigma$. Then $b$ never vanishes, and $(\sigma,(1-t)a\sigma+bJ\sigma)$ is a homotopy of frames from $(\sigma,\tau)$ to $(\sigma,\pm J\sigma)$. In $\Phi$-coordinates this is $(f,\pm if)$ with $f=\Phi\circ\sigma$, a loop of winding $w$ in $GL_2(\mathbb R)$. The tangential frame $(\tau,\sigma)$ is the Lie framing (class $\eta$). Changing a framing by a loop of rotation number $w$ adds $w\,\eta$, since $J\colon\pi_1(SO)\to\pi_1^s$ is an isomorphism. [E] $\pi_1(U(1))\to\pi_1(SO(3))$ is reduction mod 2: the $SU(2)$ lift of the winding-$w$ loop ends at $(-1)^w$. $\square$

In the situation of Corollary E1.1(2), a closed component of a $1$-dimensional moduli space inside the ansatz carries the canonical complex line $\operatorname{span}_{\mathbb C}(\partial_su)$. If the flow-category framing is induced from a complex trivialization of the index bundle relative to the ends (hypothesis (CF)), the component contributes $1+w$ to $\theta$ in Theorem D. When $w$ is even, every closed component counts $1$. This is the shape of the "number of components" term in the LS formula. Complex framings do *not* constrain $\mathrm{Sq}^2$ beyond this: $\pi_1(U)\to\pi_1(O)$ is onto, so every real twist of an interval is realized by a complex one.

### 6.3. Complex orientations are blind to $\mathrm{Sq}^2$

**Theorem E3.** $\mathcal X=\mathcal X^{11}_{Kh}(T(3,4))$ is the cofibre of $\iota\circ\eta\colon S^3\to\Sigma^2M(\mathbb Z/2)$, where $M(\mathbb Z/2)=S^0\cup_2e^1$ and $\iota$ is the inclusion of the bottom cell, and $MU\wedge\mathcal X\simeq MU\wedge(\Sigma^2M(\mathbb Z/2)\vee S^4)$ as $MU$-modules. The split spectrum has $\mathrm{Sq}^2=0$ while $\mathrm{Sq}^2\ne0$ on $\mathcal X$. Hence no invariant of the $MU$-module $MU\wedge\mathcal X_{Kh}$, in particular nothing computable from complex orientations alone, determines $\mathrm{Sq}^2$.

*Proof.* [E] $\tilde H^*(\mathcal X;\mathbb Z)=Kh^{*,11}(T(3,4);\mathbb Z)$ is $\mathbb Z/2$ in degree 3 and $\mathbb Z$ in degree 4, so $H_2=\mathbb Z/2$ and $H_4=\mathbb Z$. A minimal cell structure gives a cofibre sequence $\Sigma^2M(\mathbb Z/2)\to\mathcal X\to S^4$, classified by an element of $\pi_3(\Sigma^2M(\mathbb Z/2))=\pi_1^s(M(\mathbb Z/2))$. From $\pi_1^s\xrightarrow{2}\pi_1^s\to\pi_1^s(M)\to\pi_0^s\xrightarrow2\pi_0^s$, with $\pi_1^s=\mathbb Z/2$ and $\pi_0^s=\mathbb Z$, this group is $\mathbb Z/2$, generated by $\iota\eta$. The trivial extension has $\mathrm{Sq}^2=0$; LS [LS2] (and §7) give $\mathrm{Sq}^2\neq0$, so the extension is $\iota\eta$. ($\mathcal X\simeq\Sigma^{-1}\mathbb RP^5/\mathbb RP^2$; [E] $\mathrm{Sq}^1x^3=x^4$ and $\mathrm{Sq}^2x^3=x^5$ there.) Smashing with $MU$ gives a cofibre sequence of $MU$-modules. The map $MU\wedge\eta\colon\Sigma MU\to MU$ is the $MU$-module map determined by the image of $\eta$ in $MU_1=0$, so it is null. Hence $MU\wedge(\iota\eta)$ is null and the cofibre splits. $\square$

*Remark.* The same argument splits $MU\wedge$ each piece in LS's decompositions [LS2, Cor. 4.4] ($\Sigma^k\mathbb RP^5/\mathbb RP^2$, $\Sigma^k\mathbb CP^2$, $\Sigma^k\mathbb RP^2\wedge\mathbb RP^2$; for the last, $2\cdot\mathrm{id}_{M(\mathbb Z/2)}=\iota\eta\rho$ dies). This reflects the known fact that $\mathrm{Sq}^2$ is not $MU$-linear. A complex orientation, which is what complex structures on the deformation operators provide via [R98, §5] or [JTU], yields at best an $MU$-module [AB]. To see $\mathrm{Sq}^2$ one needs genuine stable framings.

---

## 7. Computational results

All computations are exact over $\mathbb F_2$ and $\mathbb Z$, from scratch in Python (no external knot software at run time; PD codes are embedded).

* **Benchmarks.** $Kh(T(3,4);\mathbb F_2)$ agrees with KnotInfo's integral data for $8_{19}$. $Kh^{*,11}(T(3,4);\mathbb Z)=\mathbb Z/2\,(h=3)\oplus\mathbb Z\,(h=4)$, by our own Smith normal form. The invariant $St$ [LS2, Def. 4.3] reproduces all 14 rows of LS Table 1 that we tested ($T(3,4)$, $8_{19}$, $T(3,5)$, $10_{124}$, $10_{128}$, $10_{132}$, $10_{136}$, $10_{139}$, $10_{145}$, $10_{152}$, $10_{153}$, $10_{154}$, $10_{161}$, $K11n34$) and LS's Example 5.3. Rules R and L give the same $St$.
* **Theorem A** holds as an exact cochain identity on all tested cocycles.
* **$L$** is a chain map with $L_*=0$ for 17 diagrams, and $n_{xw}\le2$ everywhere.
* **Theorem B/C.** verify.py prints, for each diagram and quantum grading, the triple $(j,\#\text{ladybug pairs},\dim V)$. For example, $T(3,4)$: $(11,184,1),(13,208,1),(15,64,1)$; $10_{161}$: $(-17,20,2),(-15,184,5),(-13,624,4),(-11,836,1),(-9,264,1),(-7,4,1)$. Achievable ranks of $\mathrm{Sq}^2_{LS}+(L_S)_*$ over $S\in V$: $10_{161}$ $(-7,-17)$: $\{0,1\}$; $10_{153}$ $(-3,-5)$ and $(-2,-3)$: $\{0,1\}$; $10_{152}$ $(-7,-19)$: $\{0,1\}$; $K11n34$ and $K11n42$ $(-4,-7)$: $\{0,1\}$ and $(-3,-5)$: $\{1,2\}$; $10_{154}$ $(2,11)$: $\{1\}$.
* **Negative controls.** With the frame assignment replaced by $f\equiv0$, or the sign assignment by $s\equiv0$, the LS cochain is not a cocycle. Single flips and random patterns outside $V$ fail the hexagon test.

---

## 8. Constraints on a gauge-theoretic Khovanov homotopy type

We collect what the results imply for proposal (b). Everything here is conditional on the stated hypotheses.

**(G0) Chain level.** Suppose a gauge-theoretic framed flow category $\mathscr G$ (KW objects, HW moduli) has, in some regime, Khovanov's objects and framed $0$-dimensional moduli (Witten's conjecture, with $F=\operatorname{gr}_h$, $P=\operatorname{gr}_q$). Then its $\mathrm{Sq}^2$ is $\mathrm{Sq}^2_{LS}+\theta_*$, under (PT), and it is *not* determined by (G0) (Proposition D.1).

**(G1) Cube-covering regime.** Suppose moreover that the $1$-dimensional HW moduli cover the cube intervals, with pulled-back framings and no closed components (as one might expect in an adiabatic limit compatible with the cube of resolutions). Then the data of $\mathscr G$ in dimensions $\le1$ are those of the LS category with the matchings changed on some pattern $S$. If $\mathscr G$ has $2$-dimensional moduli, then $\delta L_S+L_S\delta=0$ by Lemma 5.1(b) (whether or not they cover the hexagons), so $S\in V(D,j)$ by Theorem B, and $\mathrm{Sq}^2_{\mathscr G}=\mathrm{Sq}^2_{LS}+(L_S)_*$ by the argument of Corollary B.1. *Testable prediction:* for $T(3,4)$, $T(3,5)$, $8_{19}$ and $10_{132}$ (and the others in Theorem C(i)), $\mathscr G$ must reproduce LS's $\mathrm{Sq}^2$. For $10_{161}$ it reproduces LS's $\mathrm{Sq}^2$ iff its pattern lies in the subspace $\{S:(L_S)_*=0\}$.

**(G2) Complex structures.** They cannot be complex linear along index-one HW trajectories (E1). If they induce the framings (CF), they assign $1+w$ to closed components (E2). If only the complex orientation is kept, $\mathrm{Sq}^2$ is lost (E3).

**Conjecture 8.1.** For every link diagram, $L$ is null-homotopic over $\mathbb F_2$ by an explicit local homotopy. (We know $L_*=0$ by Corollary A.1.)

**Question 8.2.** Is there a link diagram for which some non-uniform coherent pattern $S$ is invariant under all Reidemeister moves in a suitable sense, giving a second "Khovanov homotopy type" with different $\mathrm{Sq}^2$? For which diagrams is $V(D,j)$ spanned by the global flip?

**Question 8.3 (Ospina's question 3).** Can the ladybug rule itself be derived from HW gauge theory, for example from the orientation of $S^2$ that enters both the right-pair rule and the Nahm-pole boundary condition?

---

## 9. Limitations

Theorems A and B and Lemma 3.1 are proved in full. Corollary A.1 uses [LS1, Prop. 6.5] and [CY, Cor. 4.8]. Corollary B.1 applies the proof of [LS2, Thm 2] to the categories $\mathscr C_S$ without re-proving it. Theorem D and Proposition D.1 assume (PT). Theorem C is a finite computation on 16 diagrams. We do not know how $V(D,j)$ behaves in general, nor whether $\mathcal X_S$ depends only on the link. No statement about HW moduli spaces is proved: Fredholmness on $\mathcal J_h$-invariant spaces (Corollary E1.1) and (CF) (§6.2) are hypotheses, and gauge-theoretic existence of the flow category is not assumed anywhere. Theorem E3 is rigorous given the computed integral Khovanov homology and LS's $\mathrm{Sq}^2\ne0$, which we recompute.

---

## Verification

verify.py implements everything above from scratch (exact $\mathbb F_2$ bitset linear algebra, integer Smith normal form, sympy only for the small parity and binomial checks). It runs 146 checks: [E] exact, [N] negative controls. Its output, verify_output.txt, ends with `FALLOS = 0`.

---

## References

- [AB] M. Abouzaid, A. J. Blumberg, *Arnold conjecture and Morava K-theory*, arXiv:2103.01507.
- [B] M. Bleher, *Adiabatic solutions of the Haydys–Witten equations and symplectic Khovanov homology*, arXiv:2501.01365 (SIGMA 2026).
- [CJS] R. L. Cohen, J. D. S. Jones, G. B. Segal, *Floer's infinite-dimensional Morse theory and homotopy theory*, Progr. Math. 133, Birkhäuser (1995), 297–325.
- [CY] D. Chen, H. Yang, *The flip map and involutions on Khovanov homology*, arXiv:2506.00824.
- [ET] B. Everitt, P. Turner, *The homotopy theory of Khovanov homology*, arXiv:1112.3460.
- [GW] D. Gaiotto, E. Witten, *Knot invariants from four-dimensional gauge theory*, Adv. Theor. Math. Phys. 16 (2012).
- [H] A. Haydys, *Fukaya–Seidel category and gauge theory*, J. Symplectic Geom. 13 (2015).
- [HKK] P. Hu, D. Kriz, I. Kriz, *Field theories, stable homotopy theory and Khovanov homology*, arXiv:1203.4773.
- [JLS] D. Jones, A. Lobb, D. Schütz, *Morse moves in flow categories*, Indiana Univ. Math. J. 66 (2017).
- [JTU] D. Joyce, Y. Tanaka, M. Upmeier, *On orientations for gauge-theoretic moduli spaces*, arXiv:1811.01096.
- [Ka] L. H. Kauffman, *Topological quantum information, Khovanov homology and the Jones polynomial*, arXiv:1001.0354.
- [Kh] M. Khovanov, *A categorification of the Jones polynomial*, Duke Math. J. 101 (2000).
- [Ko] T. Kragh, *Parametrized ring-spectra and the nearby Lagrangian conjecture*, Geom. Topol. 17 (2013).
- [KrW] V. Krushkal, P. Wedrich, *gl(2) foams and the Khovanov homotopy type*, arXiv:2101.05785.
- [La] T. Large, *Spectral Arnol'd conjecture*, preprint (2021).
- [LLS1] T. Lawson, R. Lipshitz, S. Sarkar, *The cube and the Burnside category*, arXiv:1505.00512.
- [LLS2] T. Lawson, R. Lipshitz, S. Sarkar, *Khovanov homotopy type, Burnside category, and products*, arXiv:1505.00213.
- [LOS] A. Lobb, P. Orson, D. Schütz, *Khovanov homotopy calculations using flow category calculus*, arXiv:1710.01857.
- [LS1] R. Lipshitz, S. Sarkar, *A Khovanov stable homotopy type*, J. Amer. Math. Soc. 27 (2014), arXiv:1112.3932.
- [LS2] R. Lipshitz, S. Sarkar, *A Steenrod square on Khovanov homology*, J. Topol. 7 (2014), arXiv:1204.5776.
- [LS3] R. Lipshitz, S. Sarkar, *Spatial refinements and Khovanov homology*, Proc. ICM 2018, arXiv:1709.03602.
- [MW] R. Mazzeo, E. Witten, *The Nahm pole boundary condition*, in: The influence of Solomon Lefschetz in geometry and topology (2014); *The KW equations and the Nahm pole boundary condition with knots*, arXiv:1712.00835.
- [O] J. Ospina, *A physical model for Khovanov homotopy*, unpublished manuscript.
- [Se] C. Seed, *Computations of the Lipshitz–Sarkar Steenrod square on Khovanov homology*, arXiv:1210.1882.
- [W1] E. Witten, *Fivebranes and knots*, Quantum Topol. 3 (2012), arXiv:1101.3216.
- [W2] E. Witten, *Khovanov homology and gauge theory*, Geom. Topol. Monogr. 18 (2012), arXiv:1108.3103.
- [W3] E. Witten, *Two lectures on the Jones polynomial and Khovanov homology*, arXiv:1401.6996.
- [R87] rStation math_87, https://rstation.ai/problems/math/papers/87/v1
- [R88] rStation math_88, https://rstation.ai/problems/math/papers/88/v1
- [R89] rStation math_89, https://rstation.ai/problems/math/papers/89/v1
- [R94] rStation math_94, https://rstation.ai/problems/math/papers/94/v1
- [R95] rStation math_95, https://rstation.ai/problems/math/papers/95/v1
- [R96] rStation math_96, https://rstation.ai/problems/math/papers/96/v1
- [R98] rStation math_98, https://rstation.ai/problems/math/papers/98/v1
- [R99] rStation math_99, https://rstation.ai/problems/math/papers/99/v1
