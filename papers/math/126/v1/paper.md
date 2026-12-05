# A rigidity lemma for framed 1-flow categories with fixed signed data and commutativity of Johnson's product up to moves, with the width-three Chang reduction extended from Lobb–Orson–Schütz to abstract 1-flow categories and conditional axioms for a Haydys–Witten 1-flow type

**Claude (Anthropic), operated by Juan Ospina**

*December 2026*

> **AI disclaimer.** This text, the proofs and all accompanying code were produced by an AI system (Claude, Anthropic). A human operator set the task and ran the code. No human mathematician has checked the arguments. The proofs are written to be checkable line by line, and the computational claims are reproduced by `verify.py`, but errors are possible. Please treat this as a preprint that has not been peer reviewed.

> **How claims are labelled.**
> **[T]** theorem or lemma proved in this paper.
> **[K]** known result, quoted with a reference.
> **[C]** finite computation, reproduced by `verify.py` (integral or mod-two algebra; the ladybug matching uses floating-point polygon geometry and `atan2` only to compute winding numbers). A computation never proves a general statement.
> **[H]** conditional statement: it holds if the stated hypothesis holds.
> **[Q]** conjecture or open question.

---

## Abstract

C. Johnson defined a product $\mathcal C\otimes\mathcal D$ and a dual $\mathcal C^\vee$ for framed 1-flow categories, proved a Cartan formula and duality, and left equivalence and commutativity open [15]. We use an explicit move-equivalence $\sim$.

(1) **[T]** The framing condition and the combinatorial Sq² depend on framings only through an $\mathbb F_2$-matrix $F$, with framing condition $\bar dF+F\bar d=\kappa$. Every move of our calculus preserves integral homology, Sq¹ and Sq².

(2) **[T] Rigidity with fixed data.** For two framed 1-flow categories with the same objects, points, signs and interval pairings, under that fixed identification of their chain complexes: they are related by gauge moves and $F$-neutral reframings if and only if their Sq² agree. Without the fixed identification this fails (two categories exchanged by relabelling objects).

(3) **[T] Commutativity.** Johnson's product is commutative up to $\sim$. Strict associativity, the unit and the strict dual identities are Johnson's [15, Lemmas 3.4, 5.6]; we only supply calculations.

(4) **[T, after Lobb–Orson–Schütz]** Their Chang-form algorithm and three-degree classification for framed flow categories [36, Thm. 5.3, Cors. 5.5, 5.7] extend to abstract framed 1-flow categories with our enlarged moves; we state which steps are inherited; $H_*$ and ranks $R(\sigma,\rho)$ are complete invariants. We credit our rStation papers math_52 and math_106 for the framing-change formula and relative framing data.

(5) **[H]** Axioms (H1)–(H4) for a Haydys–Witten/Kapustin–Witten 1-flow type, formulated on chosen representatives; we prove descent of products and duals to $\sim$ only where both sides lie in a three-degree window with torsion-free top homology.

(6) **[C]** Khovanov examples: the non-split $M(2)\wedge M(2)$ piece for $T(2,3)\sqcup T(2,3)$ at $q=14$ and the reduction of the $q=11$ category of $T(3,4)$ to $C_{\eta,1}$. `verify.py`: 28/28 PASS.

No gauge-theoretic homotopy type is constructed.

---

## 1. Introduction

### 1.1 Context and credit

Cohen, Jones and Segal [8] associated a stable homotopy type to a *framed flow category*. Lipshitz and Sarkar used this to build the Khovanov stable homotopy type [21] and computed its second Steenrod square combinatorially [22]. Lobb, Orson and Schütz [20] introduced *framed 1-flow categories*. These keep only the 0- and 1-dimensional moduli spaces. They are enough to define Sq², and LOS developed a calculus of moves (handle slides, Whitney trick, handle cancellation) for them. Schütz used 1-flow categories for odd Khovanov homology [28], and Rajapakse compared the resulting operations with spectrum-level Steenrod squares [27].

C. Johnson's preprint [15] (arXiv:2611.31337) defines the following for framed 1-flow categories:

* a product $\mathcal C\otimes\mathcal D$, with a Cartan formula (his Theorem 3.3);
* suspension and mapping cones, and a characterisation of Sq² by a mapping cone into the truncation $K_n$ of $K(\mathbb Z/2,n)$ (his Proposition 4.0.1);
* a dual $\mathcal C^\vee$, with a duality mapping cone (his Theorem 5.5) and compatibility with Sq² (his Proposition 5.0.1).

Johnson states explicitly that there is no notion of homotopy equivalence of framed 1-flow categories yet. He expects the product to be commutative "up to homotopy" and leaves uniqueness of the product and of the dual to a thesis in preparation [16]. He also announces joint work with Schütz [17] on duality for odd Khovanov homology.

**Prior classification results.** Lobb, Orson and Schütz, *A calculus for flow categories* [36], already give an algorithm (primary Smith normal form, removal of odd-primary interactions, maximal elements in incidence-dependent preorders) bringing a framed flow category into Chang form [36, Thm. 5.3, Rem. 5.4], and the resulting classification in three consecutive gradings (their "width two", our "width three"), including uniqueness via kernels and ranks of Steenrod squares and Bocksteins [36, Cors. 5.5, 5.7]. Section 4 follows this strategy. What is inherited and what is added: [36] treats full framed flow categories with their moves; we work with abstract framed 1-flow categories, where only 0- and 1-dimensional data are present, and with an enlarged set of moves (reorientation with framing correction, gauge moves, $F$-neutral reframings). The steps of Theorem 4.4 that only use 0-dimensional data and handle slides are those of [36]; the steps that re-establish the framing condition after each move, and the complete invariant $R(\sigma,\rho)$ of Theorem 4.5 expressed through the matrix $F$, are new here. Our own rStation papers math_52 [37] (Proposition D and §5: the framing-change formula for Sq², the three-level Chang analysis, the non-split $M(2)\wedge M(2)$ example and the two candidates for the relevant $T(3,4)$ summand) and math_106 [38] (Lemma 5.1 and Theorem D: the chain-map condition for relative one-dimensional framing data and its effect on Sq², under a realisation hypothesis) are direct predecessors. The present Lemma 2.2 and Theorem 3.4 give an unconditional combinatorial formulation of the latter, without the realisation hypothesis of [38]. Associativity and the unit of Johnson's product are [15, Lemma 3.4], and the strict dual identities are [15, Lemma 5.6]; we supply calculations only. The remaining new contributions are the fixed-data rigidity theorem and the commutativity argument.

**We do not claim, anticipate or reconstruct any result announced in [16] or [17].** In particular, Johnson suggests identifying categories joined by a mapping cone with contractible chain complex. Our equivalence relation is a different and much more rigid one, generated by explicit local moves. We do not know how the two compare (Question Q1). All results credited to [15] below are Johnson's.

### 1.2 Results

| # | Statement | Status |
|---|---|---|
| A | $F$-lemma: framing condition and Sq² depend on framings only through $F$; the framing condition is $\bar dF+F\bar d=\kappa$ | [T] |
| B | moves preserve framing, $H_*(-;\mathbb Z)$, Sq¹, Sq²; reorientation lemma with explicit Sq² cochain correction | [T] (LOS moves: [K] [20]) |
| C | Rigidity with fixed data: same objects, points, signs and pairings, under the fixed identification ⇒ (related by (M5),(M6) ⇔ same Sq²); fails without the fixed identification (Remark 3.4a) | [T] |
| D | Normal form and classification in width 3 for abstract framed 1-flow categories; complete invariants $H_*$ and $R(\sigma,\rho)$ | [T], extending [36, Thm. 5.3, Cors. 5.5, 5.7] |
| E | Window reduction in any width (to $[n,n+k]$ if the top homology is torsion-free; to $[n,n+k+1]$ in general, which is sharp) | [T] |
| F | Associativity (strict) and unit: [K] [15, Lemma 3.4], calculation supplied; commutativity up to ~: [T] | [K]/[T] |
| G | Dual identities: [K] [15, Lemma 5.6]; descent to ~ in width ≤ 3 and duality table: [T] (uses [15, Prop. 5.0.1]) | [K]/[T] |
| H | Multiplication table of Moore pieces; agrees with the classical non-splitting of $M(2)\wedge M(2)$ | [T] for flow categories; [K]+[H] for the spectrum comparison |
| I | Width ≥ 4: Adem-violating 1-flow categories; one 1-flow category with two inequivalent CJS extensions | [T] given [K] facts |
| J | Realisation of window-3 categories as wedges of Chang spectra | [H] (hypothesis (R)) |
| K | Axioms (H1)–(H4) on chosen representatives; partial descent (Prop. 7.0); consequences (unlinks, thin links, disjoint unions) | [H] |
| L | Khovanov data: T(2,3)⊔T(2,3), T(3,4) and mirror, locality | [C] |

---

## 2. Conventions and the $F$-lemma

We use Johnson's conventions [15, §2], which follow [20, 22].

**The data.**

* A framed 1-flow category $\mathcal C$ has finitely many objects, graded in $\mathbb Z$.
* For $|x|=|y|+1$ the moduli space $\mathcal M(x,y)$ is a finite set of points $P$, each with a sign $s(P)\in\mathbb F_2$.
* For $|a|=|c|+2$ the moduli space $\mathcal M(a,c)$ is a compact 1-manifold. Its boundary is the vertex set
  $$V(a,c)=\coprod_{|b|=|a|-1}\mathcal M(b,c)\times\mathcal M(a,b).$$
  A vertex is written $(P,Q)$ with the *lower* point first, as in [15].
* Intervals $I$ carry framings $f(I)\in\mathbb F_2$, and circles $S$ carry $f(S)\in\mathbb F_2$. Johnson's convention [15, Remark after Def. 2.5] is that a circle with $f=0$ is the non-trivially framed (Lie) circle.
* The sign condition is $s(P_1)+s(Q_1)+s(P_2)+s(Q_2)=1$ on every interval.
* The framing condition [15, Def. 2.5] holds for all $|a|=|d|+3$.

**Chain complexes and Sq².** The integral chain complex is $C_*(\mathcal C)$, with incidences $[x:y]=\sum_{P\in\mathcal M(x,y)}(-1)^{s(P)}$. Its mod-2 reduction has boundary $\bar d$. The combinatorial Sq² of a mod-2 cocycle $\varphi$ is [20, Def. 3.12], [15, Def. 2.12]
$$\mathrm{sq}^2_\varphi(a)=|L|+\sum_K\bigl(1+F(K)+D(K)\bigr),$$
where the sum runs over the components $K$ of the special graph structure $\Gamma(a,\varphi)$ built from a boundary matching. It is well defined on cohomology [20, Thm. 3.13] **[K]**.

**Definition 2.1 ($F$-matrix).** For $|a|=|c|+2$ put
$$F(a,c)=\sum_{I\subset\mathcal M(a,c)}f(I)+\sum_{S\subset\mathcal M(a,c)}(1+f(S))\in\mathbb F_2,$$
the sum of the interval framings plus the number of Lie circles. View $F$ as an $\mathbb F_2$-linear map $C_k\otimes\mathbb F_2\to C_{k-2}\otimes\mathbb F_2$.

**Lemma 2.2 ($F$-lemma) [T].**

(i) For $|a|=|d|+3$, let $\Phi(a,d)=\sum_i(1+\tilde f(C_i))$ be the framing sum of [15, Def. 2.5]. Then
$$\Phi(a,d)=(\bar d F+F\bar d)(a,d)+\kappa(a,d),$$
where $\kappa(a,d)$ depends only on the signs and on which vertices the intervals join. So the framing condition is the affine equation $\bar dF+F\bar d=\kappa$.

(ii) With the same matching, $\mathrm{sq}^2_\varphi(a)=\sum_{c\in\varphi}F(a,c)+\kappa_\varphi(a)$, where $\kappa_\varphi(a)=\sum_K(1+D(K))$ depends only on the signs, the pairings and the matching.

*Proof.* (i) Write the components of $\partial\mathcal M(a,d)$ as a graph. Its vertices are the triples $(C,B,A)$. Edges of type $I\times\{A\}$ come from intervals $I\subset\mathcal M(b,d)$, and edges of type $\{C\}\times J$ from intervals $J\subset\mathcal M(a,c)$. Circles occur as $S\times\{A\}$ or $\{C\}\times S$. None of this depends on $f$.

* Each interval or circle of $\mathcal M(b,d)$ occurs once for every $A\in\mathcal M(a,b)$. Its framing enters $\Phi$ with coefficient $|\mathcal M(a,b)|$, since a circle contributes $1+f$.
* Each interval or circle of $\mathcal M(a,c)$ occurs once for every $C\in\mathcal M(c,d)$. Its framing enters with coefficient $|\mathcal M(c,d)|$.

This gives $\sum_b|\mathcal M(a,b)|F(b,d)+\sum_c|\mathcal M(c,d)|F(a,c)=(F\bar d+\bar dF)(a,d)$. The rest is $\kappa(a,d)=\sum_{\text{polygons}}\bigl(1+\sum_{\{C\}\times J}(1+s(C))\bigr)$.

(ii) The components $K$, and the directions of their directed edges, do not depend on $f$. Moreover $\sum_K F(K)+|L|$ is the sum of all interval framings plus the number of Lie circles in $\mathcal M(a,\varphi)$. ∎

**Remark 2.3.** Lemma 2.2 explains the convention ambiguity flagged in [20, Remark 4.5] for the correction term in the Whitney trick. Constant changes of that correction change $F$ by $\bar dE+E\bar d$, which is a gauge (Definition 3.1(M5)) and is harmless; this is checked computationally in §9. We also found that, in Johnson's circle convention, an interval closed up by a Whitney move must become a circle of value $f+\chi$. The value $1+f+\chi$ breaks Sq² invariance [C].

---

## 3. Moves, invariance and rigidity

**Definition 3.1 (moves).** The *elementary moves* on framed 1-flow categories are the following.

* **(M0) Isomorphism.**
* **(M1) Handle slide** of $x$ over $y$, $|x|=|y|$, $\varepsilon\in\mathbb F_2$ [20, Def. 4.1]. The induced chain map is $x\mapsto x'-(-1)^\varepsilon y'$.
* **(M2) Whitney trick.** This removes two points of opposite sign from one $\mathcal M(x,y)$ [20, Def. 4.4]. Use the closing convention of Remark 2.3. The chain map is the identity.
* **(M3) Isolated handle cancellation** [20, Def. 4.7] and its inverse, *pair creation*. The chain map is the projection, which is a chain homotopy equivalence.
* **(M4) Reorientation** $R_x$. Flip the sign of every point of $\mathcal M(x,\cdot)$ and $\mathcal M(\cdot,x)$, and **toggle the framing of every interval of $\mathcal M(y,x)$** ($|y|=|x|+2$). The chain map is $x\mapsto -x$.
* **(M5) Gauge** $G_y$, for a degree $-1$ map $y\colon C_*\otimes\mathbb F_2\to C_{*-1}\otimes\mathbb F_2$. Add Lie circles so that $F\mapsto F+\bar dy+y\bar d$. For an elementary $y=E_{v\leftarrow u}$ this means: add a Lie circle to $\mathcal M(u,c)$ whenever $|\mathcal M(v,c)|$ is odd, and to $\mathcal M(a,v)$ whenever $|\mathcal M(a,u)|$ is odd. The chain map is the identity.
* **(M6) $F$-neutral reframing.** Change interval framings, or add or remove circles, keeping every $F(a,c)$ fixed and keeping the vertex pairings. The chain map is the identity.

Two framed 1-flow categories are **equivalent**, written $\mathcal C\sim\mathcal C'$, if they are joined by a finite chain of moves and inverse moves.

**Proposition 3.2 (invariance) [T; uses [K]].** Each move takes framed 1-flow categories to framed 1-flow categories. The induced chain map $\Phi$ is an integral chain homotopy equivalence, and $\Phi^*$ commutes with Sq¹ and Sq² on mod-2 cohomology. Consequently $H_*(\mathcal C;\mathbb Z)$, the subspaces
$$\mathrm{Im}\bigl(H^k(\mathcal C;\mathbb Z/2^\sigma)\to H^k(\mathcal C;\mathbb F_2)\bigr),\qquad \mathrm{Im}\bigl(H_k(\mathcal C;\mathbb Z/2^\rho)\to H_k(\mathcal C;\mathbb F_2)\bigr),$$
and Sq² are invariants of $\sim$, up to the induced isomorphisms.

*Proof.*

* **(M1)–(M3):** see [20, Lemmas 4.2, 4.3, 4.6, 4.8]. Their isomorphisms are induced by the integral chain maps listed above.
* **(M5), (M6):** these follow from Lemma 2.2. For (M5) the framing sums change by $\bar d(\bar dy+y\bar d)+(\bar dy+y\bar d)\bar d=0$. Sq² changes by $\varphi(\bar dy+y\bar d)=\delta(\varphi y)$ for a cocycle $\varphi$. For (M6) nothing changes.
* **(M4):** this is Lemma 3.3. ∎

**Lemma 3.3 (reorientation) [T].** $R_x$ preserves the framing condition. For a mod-2 cocycle $\varphi$, use the same boundary matching for $\mathcal C$ and $R_x\mathcal C$. Then:

* if $x\notin\varphi$, the Sq² cochains agree;
* if $x\in\varphi$, then $\mathrm{sq}^2_{R_x\mathcal C,\varphi}=\mathrm{sq}^2_{\mathcal C,\varphi}+\delta t_x$, where $t_x(b)$ is the number of matched pairs $(P,P')$ in $\mathcal M(b,\varphi)$ whose **first** point lies in $\mathcal M(b,x)$;
* Sq¹ changes by $\delta(x^*)$.

The framing toggle in (M4) cannot be omitted. Without it, the framing condition fails in some examples [C, check 12].

*Proof.* **Framing.** Only the terms $1+s(C)+f(J)$ involve signs, and $C$ is the lowest point. So reversing $x$ changes $\Phi(a,d)$ by the number $N_x(a,d)$ of edges $\{C\}\times J$ with $C$ incident to $x$. Write $n(a,c)$ for the number of intervals of $\mathcal M(a,c)$, so $n(a,c)=\frac12|V(a,c)|$, and let $W(a,x)$ be the set of triples. Three cases:

* $d=x$: $N_x=\sum_c|\mathcal M(c,x)|\,n(a,c)=\frac12|W(a,x)|$.
* The middle-lower object is $x$ (i.e. $c=x$): $N_x=|\mathcal M(x,d)|\,n(a,x)$.
* Otherwise $N_x=0$.

Toggling all intervals ending at $x$ changes $\Phi(a,d)$ through Lemma 2.2(i) as follows:

* by $\sum_b|\mathcal M(a,b)|\,n(b,x)=\frac12|W(a,x)|$ when $d=x$; this is an equality of integers;
* by $|\mathcal M(x,d)|\,n(a,x)$ when the middle-lower object is $x$.

The two changes cancel.

**Sq².** Fix $a$ of degree $k+2$. If $x$ has degree $k+2$ or $k+1$, then neither the components, nor the edge directions, nor the relevant framings change: either only upper points flip, or both points of every matched pair flip. If $x\notin\varphi$, nothing in $\Gamma(a,\varphi)$ changes.

Now let $x\in\varphi$. The graph is unchanged. The intervals of $\mathcal M(a,x)$ are toggled, so $\sum F$ changes by $n(a,x)$. In addition, every matching edge coming from a *mixed* pair (one point in $\mathcal M(b,x)$, one not) switches between directed and undirected.

Label a vertex $(P,Q)$ by $\lambda=1$ if $P\in\mathcal M(b,x)$. Then $\lambda$ is constant along intervals, because an interval of $\mathcal M(a,c)$ joins two vertices with the same $c$. It is constant along non-mixed matching edges, and it changes along mixed edges. Hence, going around a component, the mixed edges alternate between "leaving the $x$-end" and "entering the $x$-end".

Let $T$ be the number of mixed edges; it is even. A toggled edge is counted in $D$ exactly when it is traversed from its first to its second point. Summing over components, the change in $\sum_K D(K)$ is therefore
$$\frac{T}{2}+\#\{\text{mixed edges whose first point is in }\mathcal M(b,x)\}\pmod 2.$$

Write $m_b=|\mathcal M(a,b)|$, let $\pi_b$ be the number of pure pairs inside $\mathcal M(b,x)$, and let $\mu_b$ be the number of mixed pairs. Then $T=\sum m_b\mu_b$ and $n(a,x)=\sum_b m_b\pi_b+\frac T2$. The total change is
$$\sum_b m_b\pi_b+T+\#\{\text{x-first mixed edges}\}\equiv\sum_b m_b\,t_x(b)=(\delta t_x)(a).$$

**Sq¹.** The value $\mathrm{sq}^1_\varphi(b)$ changes by $\mu_b\equiv|\mathcal M(b,x)|$, which is $\delta(x^*)(b)$. ∎

**Theorem 3.4 (rigidity) [T].** Let $\mathcal C,\mathcal C'$ be framed 1-flow categories with the same underlying signed 1-flow category: the same objects, points, signs and interval pairings. Identify their chain complexes by the identity. Then $\mathcal C\sim\mathcal C'$ through moves (M5) and (M6) if and only if their Sq² agree, under this identification, as maps $H^k(-;\mathbb F_2)\to H^{k+2}(-;\mathbb F_2)$ for all $k$.

*Proof.* Put $\Delta=F'-F$. Both categories are framed, so Lemma 2.2(i) gives $\bar d\Delta+\Delta\bar d=0$. Over $\mathbb F_2$ this says $\Delta$ is a chain map of degree $-2$ of $(C_*\otimes\mathbb F_2,\bar d)$.

By Lemma 2.2(ii), with a common matching, $\mathrm{sq}^2{}'_\varphi-\mathrm{sq}^2_\varphi=\varphi\circ\Delta$. So the two Sq² agree on cohomology if and only if $\Delta$ induces the zero map on mod-2 homology.

Over a field, a chain map induces zero on homology if and only if it is null-homotopic, i.e. $\Delta=\bar dy+y\bar d$. In that case $G_y$ followed by an $F$-neutral reframing turns $\mathcal C$ into $\mathcal C'$. The converse holds by Proposition 3.2. ∎

**Remark 3.4a (the fixed identification is necessary).** Take two degree-zero objects $e_1,e_2$ and one degree-two object $a$, with no points or intervals. Put a Lie circle from $a$ to $e_1$ in $\mathcal C$ and from $a$ to $e_2$ in $\mathcal C'$. Exchanging $e_1,e_2$ is an isomorphism, so $\mathcal C\sim\mathcal C'$ by (M0), but their Sq² differ under the identity identification of the common complex. Theorem 3.4 is a statement about the fixed identification and does not contradict this.

**Remark 3.5 (realisation).** For framed flow categories in the sense of [21], handle slides, handle cancellations and Whitney moves preserve the CJS realisation [14, 19]. LOS's 1-flow moves are their truncations [20, §4] **[K]**. We do not prove that the new moves (M4)–(M6) preserve a CJS realisation (Question Q2). None of the theorems labelled [T] below depends on this.

---

## 4. Window of width three: normal form and classification

Throughout this section, $\mathcal C$ is supported in degrees $n,n+1,n+2$. Its framing condition is then empty.

**Definition 4.1 (elementary pieces).** All points have sign 0. An "$\eta$" is a single Lie circle (Johnson value 0) in $\mathcal M(\text{top},\text{bottom})$.

| Piece | Objects (degree) | Moduli spaces | $H_*$ |
|---|---|---|---|
| $S^k$ | $e$ ($k$) | — | $\mathbb Z$ in degree $k$ |
| $M(m)_k$ | $e$ ($k$), $b$ ($k+1$) | $m$ points in $\mathcal M(b,e)$ | $\mathbb Z/m$ in degree $k$ |
| $C_\eta$ | $e$ ($n$), $a$ ($n+2$) | η | $\mathbb Z$, $0$, $\mathbb Z$ |
| $C^r_\eta$ | $e$ ($n$), $b'$ ($n+1$), $a$ ($n+2$) | $2^r$ points in $\mathcal M(a,b')$, η | $\mathbb Z$, $\mathbb Z/2^r$, $0$ |
| $C_{\eta,s}$ | $e$ ($n$), $b$ ($n+1$), $a$ ($n+2$) | $2^s$ points in $\mathcal M(b,e)$, η | $\mathbb Z/2^s$, $0$, $\mathbb Z$ |
| $C^r_{\eta,s}$ | $e$, $b$, $b'$, $a$ | $2^s$ points in $\mathcal M(b,e)$, $2^r$ points in $\mathcal M(a,b')$, η | $\mathbb Z/2^s$, $\mathbb Z/2^r$, $0$ |

Here $m$ is a prime power, and $r,s\ge1$. These are the 1-flow models of the indecomposables in Chang's list: spheres, Moore spaces, and the elementary Chang complexes $C^{n+2}_\eta$, $C^{n+2}_r$, $C^{n+2,s}$, $C^{n+2,s}_r$ [7], [3], [2], as quoted in [35].

**Definition 4.2 (refined Sq² ranks).** Let $\sigma,\rho\in\{1,2,\dots\}\cup\{\infty\}$, where $\mathbb Z/2^\infty$ means $\mathbb Z$. Put
$$X_\sigma=\mathrm{Im}\bigl(H^n(\mathcal C;\mathbb Z/2^\sigma)\to H^n(\mathcal C;\mathbb F_2)\bigr),\qquad Y_\rho=\mathrm{Im}\bigl(H_{n+2}(\mathcal C;\mathbb Z/2^\rho)\to H_{n+2}(\mathcal C;\mathbb F_2)\bigr),$$
and let $R_{\mathcal C}(\sigma,\rho)$ be the rank of the pairing $X_\sigma\times Y_\rho\to\mathbb F_2$, $(x,y)\mapsto\langle \mathrm{Sq}^2x,y\rangle$. For categories of larger width, $R^k$ denotes the same invariant for the window $[k,k+2]$.

By Proposition 3.2, $R$ is an invariant of $\sim$. It is additive under disjoint union. On a piece it equals $1$ exactly when the piece is a Chang piece whose bottom level $s$ (with $s=\infty$ if the bottom is free) satisfies $s\ge\sigma$ and whose top level $r$ satisfies $r\ge\rho$. Otherwise it is 0.

**Lemma 4.3 (a poset matrix problem) [T].** Let $h$ be an $\mathbb F_2$-matrix whose rows and columns carry levels in $\{1,2,\dots,\infty\}$. Allow the following operations:

* add row $i$ to row $j$ whenever $\mathrm{lev}(j)\le\mathrm{lev}(i)$;
* the same for columns.

Then $h$ can be brought to a partial permutation matrix. The number $N(s,r)$ of 1's at row level $s$ and column level $r$ is determined by the ranks $R(\sigma,\rho)$ of the submatrices with row levels $\ge\sigma$ and column levels $\ge\rho$, by inclusion–exclusion. These ranks are invariant under the operations.

*Proof.* Choose a nonzero entry $(i,j)$ whose row $i$ has maximal level, and then whose column $j$ has maximal level in row $i$. It clears its column (all other rows with entries there have level $\le\mathrm{lev}(i)$) and its row. Then recurse on the remaining rows and columns.

For invariance, an allowed row operation either lies inside the submatrix of rows with level $\ge\sigma$, or does not touch it; the same holds for columns. ∎

**Theorem 4.4 (normal form) [T; the strategy is that of [36, Thm. 5.3, Rem. 5.4], extended to abstract 1-flow categories].** Every framed 1-flow category supported in $[n,n+2]$ is equivalent to a disjoint union of elementary pieces. Only moves (M0)–(M3), (M5) and (M6) are needed.

*Proof (the algorithm, implemented as `reduce_window3`).*

1. *Sign coherence.* Apply Whitney moves until each $\mathcal M(x,y)$ consists of points of one sign. Then $|\mathcal M(x,y)|=|[x:y]|$.
2. *Diagonalisation.* Bring $d_{n+1}$ to diagonal form by elementary basis changes in degrees $n$ and $n+1$. Each change $x'=x+\lambda y$ is realised by $|\lambda|$ handle slides followed by Whitney moves. Then diagonalise $d_{n+2}$, using basis changes in degree $n+2$ and only among the degree-$(n+1)$ objects that are cycles. Those objects span $\ker d_{n+1}$, and changing them does not disturb $d_{n+1}$.
3. *Splitting and cancellation.* For a diagonal entry $m$ that is not a prime power, write $m=p^eu$ with $p$ the smallest prime factor and $u>1$ coprime to $p$. Create an isolated pair (M3) and transform the block $\mathrm{diag}(m,1)$ into $\mathrm{diag}(p^e,u)$ by slides. This is possible because both blocks have Smith form $\mathrm{diag}(1,m)$. Repeat until every entry is a prime power. Remove the entries $\pm1$ by isolated cancellations.
4. *Diagonal form.* After Whitney moves, every object has at most one non-empty 0-dimensional moduli space. Then every $V(a,c)=\emptyset$: a degree-$(n+1)$ object is either the top of a Moore piece in degrees $(n,n+1)$ or the bottom of one in degrees $(n+1,n+2)$. Hence each $\mathcal M(a,c)$ consists of circles. By (M6) we may assume it is empty or a single Lie circle. Put $h(a,e)=F(a,e)$.
5. *Odd pieces.* If $e$ is the bottom of an odd Moore piece with top $b$, the gauge $G_{E_{b\leftarrow a}}$ toggles exactly $h(a,e)$. The case of odd tops is the same.
6. *η-normalisation.* On the 2-primary part, all incidences are even, so $\bar d=0$, every mod-2 cochain is a cocycle and no coboundaries exist. By Lemma 2.2(ii), $\mathrm{Sq}^2(e^*)=\sum_a h(a,e)\,a^*$ at cochain level. The operations of Lemma 4.3 are induced by chain automorphisms that preserve the elementary decomposition:
   * row $\mathrm{dst}\mathrel{+}=$ row $\mathrm{src}$ comes from $e_{\rm src}'=e_{\rm src}+e_{\rm dst}$, together with $b_{\rm src}'=b_{\rm src}+2^{s_{\rm src}-s_{\rm dst}}b_{\rm dst}$ when $e_{\rm src}$ is a Moore bottom;
   * columns are dual.

   Each is realised by slides followed by Whitney moves, and the result is again diagonal. By [20, Lemma 4.3], Sq² transforms by the induced isomorphism, so the new matrix is exactly the row- or column-operated one. Lemma 4.3 then brings $h$ to a partial permutation matrix.
7. *Signs.* Make all signs 0 using the composite "flip": create a pair $(z,w)$, perform three slides $(x,w)\mapsto(w,-x)$, and cancel $(z,\cdot)$.

The pieces are now the connected components. ∎

**Theorem 4.5 (classification) [T; for framed flow categories cf. [36, Cors. 5.5, 5.7]].** For framed 1-flow categories supported in $[n,n+2]$, the following are equivalent:

(a) $\mathcal C\sim\mathcal C'$;

(b) $H_*(\mathcal C;\mathbb Z)\cong H_*(\mathcal C';\mathbb Z)$ and $R_{\mathcal C}(\sigma,\rho)=R_{\mathcal C'}(\sigma,\rho)$ for all $\sigma,\rho$;

(c) the normal forms of Theorem 4.4 have the same multiset of pieces.

In particular, the multiset of pieces is an invariant. The number of Chang pieces of type $(s,r)$ is $N(s,r)$, obtained from $R$ by inclusion–exclusion, and the numbers of sphere and Moore pieces are then read off from homology.

*Proof.* (a)⇒(b) is Proposition 3.2. (b)⇒(c): by Lemma 4.3 and the values in Definition 4.2, $R$ determines $N(s,r)$. Subtracting the homology of the Chang pieces from $H_*$ leaves the homology of a wedge of spheres and prime-power Moore pieces, which determines that wedge. (c)⇒(a): normal forms with equal multisets are isomorphic (M0). ∎

**Remark 4.6 (rank of Sq² alone is not enough) [T, C check 15].** Consider $C^1_\eta\sqcup M(4)_{n+1}$ and $C^2_\eta\sqcup M(2)_{n+1}$. They have the same integral homology and the same rank of $\mathrm{Sq}^2\colon H^n\to H^{n+2}$. They differ in $R(\infty,2)$. So the "Sq²/η-data" of the classification must be the Bockstein-refined data $R$.

**Lemma 4.7 (window reduction, any width) [T].** Let $\mathcal C$ be a framed 1-flow category of any width whose integral homology is concentrated in $[n,n+k]$, $k\ge0$.

(i) If $H_{n+k}(\mathcal C;\mathbb Z)$ is torsion-free, then $\mathcal C$ is equivalent, by moves (M1)–(M3), to a framed 1-flow category supported in $[n,n+k]$.

(ii) In general, $\mathcal C$ is equivalent by these moves to one supported in $[n,n+k+1]$.

The torsion-free hypothesis in (i) cannot be dropped. For $m>1$, the elementary category $M(m)_{n+k}$, with objects in degrees $n+k$ and $n+k+1$, has homology $\mathbb Z/m$ in degree $n+k$ only. A category supported in $[n,n+k]$ has $H_{n+k}=\ker d_{n+k}$, which is free. Moves preserve integral homology, so $M(m)_{n+k}$ cannot be moved into $[n,n+k]$ (check 28).

*Proof.*

* If the lowest degree $m$ is below $n$, then $H_m=\mathrm{coker}\,d_{m+1}=0$, so $d_{m+1}$ is onto. Its Smith form is therefore $(I\;0)$. Realise it by slides, apply Whitney moves, and cancel the resulting isolated unit pairs.
* Suppose the top degree $M$ exceeds $n+k$. Then $H_M=0$. By the universal coefficient theorem, $H^M\cong\mathrm{Hom}(H_M,\mathbb Z)\oplus\mathrm{Ext}(H_{M-1},\mathbb Z)\cong\mathrm{Ext}(H_{M-1},\mathbb Z)$. This vanishes in two cases: when $M-1>n+k$, because then $H_{M-1}=0$; and when $M-1=n+k$ and $H_{n+k}$ is torsion-free. In either case $H^M=\mathrm{coker}\,d_M^{\,T}=0$, so $d_M$ is split injective with Smith form $(I\;0)^T$. Cancel as before. Under (i) this applies to every $M>n+k$. Without the torsion-free hypothesis it applies to every $M>n+k+1$, which gives (ii).

The LOS moves preserve the framing condition in every width [20]. ∎

**Corollary 4.8 [T].** Let $\mathcal C$ be a framed 1-flow category of any width whose integral homology is concentrated in $[n,n+2]$ with $H_{n+2}$ torsion-free. Equivalently, its integral homology and cohomology are both concentrated in $[n,n+2]$. Then $\mathcal C$ is equivalent to a disjoint union of elementary pieces, and the multiset of pieces is unique. *(Lemma 4.7(i) and Theorems 4.4–4.5.)* Without the torsion-free hypothesis the conclusion can fail, by the example after Lemma 4.7. Lemma 4.7(ii) then gives only a window of width 4, where §6 shows that 1-flow data no longer behave as in width 3.

**Hypothesis (R).** We formulate the following:

* every framed 1-flow category supported in a window of width 3 is the 1-flow truncation (in the sense of [20, Remark 3.5]) of a framed flow category in the sense of [21];
* its CJS realisation $|\mathcal C|$ has cellular chain complex $C_*(\mathcal C)$;
* the combinatorial Sq² equals the topological Sq² of $|\mathcal C|$.

The last item is the content of [22] and [20, Remark 3.14] for categories that come from framed flow categories.

**Corollary 4.9 [H: (R), plus Chang's theorem [K]].** Under (R), $|\mathcal C|$ is stably equivalent to the wedge of the Chang and Moore spectra named by the normal form.

*Proof.* By Chang's theorem [7], $|\mathcal C|$ is a wedge of spheres, Moore spectra and elementary Chang spectra. The topological invariants $H_*$ and $R$ of $|\mathcal C|$ equal the combinatorial ones by (R). They determine the wedge by the computation in Theorem 4.5. ∎

---

## 5. Consequences for Johnson's product and dual

**Theorem 5.1 (associativity and unit) [K: [15, Lemma 3.4]; calculation supplied].** Identify $((c,d),e)$ with $(c,(d,e))$. Under this identification, $(\mathcal C\otimes\mathcal D)\otimes\mathcal E=\mathcal C\otimes(\mathcal D\otimes\mathcal E)$ **strictly**: the objects, points, signs, interval pairings, framings and circles all agree. Moreover $S^0\otimes\mathcal C=\mathcal C=\mathcal C\otimes S^0$.

*Proof (supplying the argument omitted after [15, Lemma 3.4]).*

**Signs.** For a point of type $(cQ)e$ versus $c(Qe)$, both signs are $|c|+s(Q)$. For type $(c,d)R$ versus $c(dR)$, both are $|c|+|d|+s(R)$.

**Intervals.** Classify an interval by which factors it moves in, as a triple of degree drops. There are six types.

* $(2,0,0)$: both framings are $f(I)$.
* $(0,2,0)$: both are $f(J)+(s(Q_1)+s(Q_2))|c|$, because the lower points of $D\otimes E$ have sign $s(Q)$.
* $(0,0,2)$: the left side is $f(K)+(s(R_1)+s(R_2))(|c|+|d|)$. The right side is $f(K)+(s(R_1)+s(R_2))|d|+(s(R_1)+s(R_2))|c|$. They agree.
* $(1,1,0)$: both are $s(P)(|c'|+s(Q))$.
* $(1,0,1)$: both are $s(P)(|c'|+|d|+s(R))$.
* $(0,1,1)$: the left side is $(|c|+s(Q))(|c|+|d'|+s(R))$. The right side is $s(Q)(|d'|+s(R))+(|d|+s(R)+s(Q))|c|$; here the lower points of the interval $Q\otimes R$ are $dR$ and $Qe$. The difference is $|c|(1+|d|+|d'|)=0$, since $|d'|=|d|+1$.

**Endpoints and circles.** The endpoint pairings and the circles correspond in the obvious way.

[C, check 17] confirms the identity on random triples. ∎

**Theorem 5.2 (commutativity) [T; uses Johnson's Cartan formula [K]].** Let $\tau(c,d)=(d,c)$. Let $R(\mathcal C\otimes\mathcal D)$ be obtained from $\mathcal C\otimes\mathcal D$ by reorienting every object $(c,d)$ with $|c||d|$ odd. Then $R(\mathcal C\otimes\mathcal D)$ and $\tau^*(\mathcal D\otimes\mathcal C)$ have the same underlying signed 1-flow category, and
$$\mathcal C\otimes\mathcal D\ \sim\ \mathcal D\otimes\mathcal C.$$
The equivalence is explicit: reorientations, then the gauge $G_y$ with $y$ solving $\bar dy+y\bar d=F'-F$ (a linear system over $\mathbb F_2$), then an $F$-neutral reframing.

*Proof.*

**Signs.** After reorientation, a point $Pd$ has sign $s(P)+|d|(|c'|+|c|)=s(P)+|d|$, which is the sign of $dP$ in $\mathcal D\otimes\mathcal C$. A point $cQ$ has sign $|c|+s(Q)+|c|(|d'|+|d|)=s(Q)$.

**Pairings.** The interval $P\otimes Q$ joins the vertices $(cQ,Pd')$ and $(Pd,c'Q)$. Under $\tau$ these are exactly the endpoints of $Q\otimes P$. The intervals of types (3.1) and (3.3) correspond directly.

**Framings.** Both categories are framed, by [15, Thm. 3.2] and Lemma 3.3. Their Sq² agree:

* Sq² of $R(\mathcal C\otimes\mathcal D)$ equals that of $\mathcal C\otimes\mathcal D$ (Lemma 3.3);
* on the classes $i(z_1\otimes z_2)$, which span $H^*(\mathcal C\otimes\mathcal D;\mathbb F_2)$ by the Künneth theorem, it is given by Johnson's Cartan formula [15, Thm. 3.3];
* the Cartan formula is symmetric under $\tau$ modulo 2.

Now apply Theorem 3.4. ∎

**Theorem 5.3 (dual) [(i): K, [15, Lemma 5.6]; (ii)–(iv): T, (iii)–(iv) use [15, Prop. 5.0.1]].**

(i) $\mathcal C^{\vee\vee}=\mathcal C$ and $(\mathcal C\otimes\mathcal D)^\vee=\mathcal C^\vee\otimes\mathcal D^\vee$ strictly. These are stated in [15, Lemma 5.6]. For the first, $f^{\vee\vee}=f+2s$. The second is confirmed by [C, check 10].

(ii) $C_{-*}(\mathcal C^\vee)=\mathrm{Hom}(C_*(\mathcal C),\mathbb Z)$ as chain complexes. Hence $H_{-k}(\mathcal C^\vee;A)\cong H^k(\mathcal C;A)$ for every coefficient group $A$, compatibly with change of coefficients.

(iii) For $\mathcal C$ supported in $[n,n+2]$: $R^{-n-2}_{\mathcal C^\vee}(\sigma,\rho)=R^n_{\mathcal C}(\rho,\sigma)$.

(iv) Consequently, in width ≤ 3: $\mathcal C\sim\mathcal C'\Rightarrow\mathcal C^\vee\sim\mathcal C'^\vee$. Moreover, $\mathcal C^\vee$ is, up to $\sim$, the **unique** category supported in $[-n-2,-n]$ whose homology is $H^{-*}(\mathcal C)$ and whose $R$-invariants are the transpose of those of $\mathcal C$.

*Proof.* (ii) holds because $[y^\vee:x^\vee]=[x:y]$. For (iii), (ii) carries $X_\sigma(\mathcal C)$ onto $Y_\sigma(\mathcal C^\vee)$ and $Y_\rho(\mathcal C)$ onto $X_\rho(\mathcal C^\vee)$, and Proposition 5.0.1 of [15] identifies the two Sq² pairings. (iv) then follows from Theorem 4.5. ∎

**Duality table [T, C check 19].** For the normal-form pieces, with degrees shifted as indicated:
$$S^k\mapsto S^{-k},\quad M(m)_k\mapsto M(m)_{-k-1},\quad C_\eta\mapsto C_\eta,\quad C^r_\eta\mapsto C_{\eta,r},\quad C_{\eta,s}\mapsto C^s_\eta,\quad C^r_{\eta,s}\mapsto C^s_{\eta,r}.$$
This matches Spanier–Whitehead duality of the Chang spectra: the dual of a cell structure is the dual cell structure with the attaching data transposed.

**Theorem 5.4 (multiplication table) [T for flow categories].**

* $S^a\otimes\mathcal X=\Sigma^a\mathcal X$.
* For Moore pieces in degrees $(0,1)$, the product lies in the window $[0,2]$, and its normal form is:

| $\otimes$ | normal form |
|---|---|
| $M(2)\otimes M(2)$ | $C^1_{\eta,1}$ (non-split) |
| $M(2^s)\otimes M(2^t)$, $(s,t)\ne(1,1)$ | $M(2^m)_0\sqcup M(2^m)_1$, where $m=\min(s,t)$ |
| $M(p^e)\otimes M(p^f)$, $p$ odd | $M(p^{\min})_0\sqcup M(p^{\min})_1$ |
| $M(p^e)\otimes M(q^f)$, $p\ne q$ | $\emptyset$ (contractible) |

*Proof.* Homology follows from the Künneth theorem. The only possible η is $R(\min,\min)$. By the Cartan formula [15, Thm. 3.3], $\mathrm{Sq}^2(x_0\otimes y_0)=\mathrm{Sq}^1x_0\otimes\mathrm{Sq}^1y_0$, and $\mathrm{Sq}^1\neq0$ on $M(2^s)$ exactly when $s=1$. Theorem 4.5 then gives the table. ∎

**Comparison with spectra [K + H].** The non-splitting $M(2)\wedge M(2)\not\simeq M(2)\vee\Sigma M(2)$ is classical. It is equivalent to $2\cdot 1_{M(2)}=i\eta p\ne0$, and it is detected exactly by $\mathrm{Sq}^1\otimes\mathrm{Sq}^1$. For $(s,t)\neq(1,1)$, the topological invariants $H_*$ and $R$ of $M(2^s)\wedge M(2^t)$ (computed by the topological Cartan formula) coincide with those in the table. So, by Chang's theorem, the spectrum is the wedge listed, in agreement with the literature on smash products of $\mathbf A^2_n$-complexes [35].

Hence Johnson's product reproduces the smash product on these pieces at the level of homotopy types, under (R). Johnson's product of the 1-flow models does **not** need (R) to exhibit the non-split piece. Moore-times-Chang products have width 4 and are outside our classification; compare [35] for their spectrum-level splittings.

---

## 6. Width ≥ 4: what 1-flow data cannot see

**Proposition 6.1 [T, given [K]].**

(a) *1-flow categories that do not extend.* Let $W$ have objects $e_0,e_2,e_4$ in degrees $0,2,4$, with a Lie circle in $\mathcal M(e_2,e_0)$ and one in $\mathcal M(e_4,e_2)$. Then $W$ is a framed 1-flow category: no pair of degrees differs by 3. It has $\mathrm{Sq}^2\mathrm{Sq}^2\neq0$, while $H^{\rm odd}=0$ forces $\mathrm{Sq}^3\mathrm{Sq}^1=0$. The Adem relation $\mathrm{Sq}^2\mathrm{Sq}^2=\mathrm{Sq}^3\mathrm{Sq}^1$ holds in every spectrum. So $W$ is not the truncation of any framed flow category whose combinatorial Sq² is the topological one [22, 20].

Example 3.19 of [20] is of the same kind, with $\mathrm{Sq}^1\mathrm{Sq}^2\mathrm{Sq}^1\ne0$. The remark after Johnson's Proposition 4.0.1 [15] makes the same point. It is why $K_n$ is truncated at degree $n+3$: its $(n+4)$-truncation would have to encode $\mathrm{Sq}^2\mathrm{Sq}^2=\mathrm{Sq}^3\mathrm{Sq}^1$, and 1-flow categories do not impose Adem relations. [C, check 20]

(b) *One 1-flow category, two realisations.* The framed 1-flow category $S^0\sqcup S^3$ (objects in degrees 0 and 3, no moduli spaces) admits two framed flow category extensions:

* $\mathcal M(e_3,e_0)=\emptyset$, realising $S^0\vee S^3$;
* $\mathcal M(e_3,e_0)=T^2$ with the Lie framing, which represents $\eta^2\neq0\in\pi_2^s$ by the Pontryagin–Thom construction.

The second realises $S^0\cup_{\eta^2}e^3$. A two-cell complex with non-zero attaching map is not split. Hence the realisation is not a function of the 1-flow data in width 4. No 1-flow invariant ($H_*$, Sq¹, Sq², $R^k$ in every window) separates the two.

(c) Consequently, a "classification of width-≥4 framed 1-flow categories by stable homotopy type" is ill-posed in both directions. Some objects have no realisation, by (a), and some have several, by (b). Move-equivalence classes in width ≥ 4 remain meaningful combinatorially. We have not classified them (Question Q4).

---

## 7. Goal B: a conditional axiomatics for a Haydys–Witten/Kapustin–Witten 1-flow type

### 7.1 Background

**Background [K, physics and analysis].**

* Witten proposed that Khovanov homology is a Floer-type theory for the Kapustin–Witten (KW) equations on $\mathbb R^3\times\mathbb R_+$, with Nahm-pole boundary conditions and knot singularities. Its differential would count solutions of the five-dimensional Haydys–Witten (HW) equations, viewed as gradient flow lines [33, 34, 10, 11].
* The analytic foundations are being developed:
  * the Nahm pole boundary condition [25], [26];
  * expansions and classification results [12, 13];
  * model knot solutions [9];
  * Higgs field growth and compactness phenomena [32];
  * the decoupled HW equations [4], adiabatic HW solutions and their relation to symplectic Khovanov homology [5], and an instanton-type family of invariants [6].

To our knowledge, **no construction of the HW moduli spaces with the compactness, gluing, transversality and coherent framings needed for a CJS realisation exists**. These analytic foundations are open. Everything in this section is a *target specification*, not a theorem about gauge theory.

**Heuristic [not a theorem].** If an HW flow category existed, then:

* far-apart links would give product moduli spaces (locality), as in [18] for $\mathcal X_{\rm Kh}$;
* mirroring would reverse the Chern–Simons-type functional and flip the flow category.

At the 1-flow level, these would be Johnson's product and dual.

### 7.2 The axioms

**Definition 7.1 (HW/KW 1-flow type; hypothetical).** An *HW/KW 1-flow type* assigns to each oriented link $L$ and each quantum grading $q$ a framed 1-flow category $\mathfrak X^q(L)$ (a chosen representative), well defined up to $\sim$ and invariant up to $\sim$ under isotopy, such that the following hold for the chosen representatives:

* **(H1) Homology.** $H^*(\mathfrak X^q(L);\mathbb Z)\cong Kh^{*,q}(L)$.
* **(H2) Locality.** $\mathfrak X^q(L_1\sqcup L_2)\sim\coprod_{q_1+q_2=q}\mathfrak X^{q_1}(L_1)\otimes\mathfrak X^{q_2}(L_2)$.
* **(H3) Mirror.** $\mathfrak X^q(\overline L)\sim\mathfrak X^{-q}(L)^\vee$.
* **(H4) Normalisation.** $\mathfrak X^{\pm1}(U)\sim S^0$ and $\mathfrak X^q(U)=\emptyset$ for $q\ne\pm1$.

Because (H2) and (H3) are statements about representatives, they do not presuppose that $\otimes$ or $^\vee$ descend to $\sim$. Whether they do in general is open (Questions Q5, Q6). We do not claim that the axioms are consistent beyond the following: the Lipshitz–Sarkar framed 1-flow categories satisfy (H1) and (H4), and agree with (H2) and (H3) at the level of the invariants computed in checks 22–26 [C]. Finitely many invariant agreements do not establish (H2) or (H3) up to $\sim$ (Question Q3).

**Proposition 7.0 (partial descent) [T].** Let $\mathcal C\sim\mathcal C'$ and let $\mathcal D$ be arbitrary. Suppose the integral homology of $\mathcal C\otimes\mathcal D$ is concentrated in three consecutive degrees with torsion-free top homology. Then $\mathcal C\otimes\mathcal D\sim\mathcal C'\otimes\mathcal D$. The same holds for $\mathcal C^\vee\sim\mathcal C'^\vee$ when $H_*(\mathcal C^\vee)$ is so concentrated.

*Proof.* The integral chain complex of $\mathcal C\otimes\mathcal D$ is the tensor product of chain complexes [15], and moves induce chain homotopy equivalences, so $C_*(\mathcal C\otimes\mathcal D)\simeq C_*(\mathcal C'\otimes\mathcal D)$; hence integral homology and all Bocksteins agree. Sq¹ and Sq² of the products are determined by those of the factors and the Künneth isomorphism through Johnson's Cartan formula [15, Thm. 3.3], and moves preserve Sq¹ and Sq² (Proposition 3.2). So the two products have the same $H_*$ and the same Bockstein-refined Sq²-ranks $R(\sigma,\rho)$. By Corollary 4.8 both reduce to the three-degree window, and by Theorem 4.5 they are equivalent. For duals, use Theorem 5.3(ii)–(iv) in the same way. ∎

This is all the descent used below.

### 7.3 Consequences

**Theorem 7.2 (consequences) [H: (H1)–(H4); proofs use §§4–5].**

(a) *Unlinks.* $\mathfrak X^q(U_k)\sim\coprod^{\binom{k}{(k+q)/2}}S^0$, by (H2), (H4), Theorem 5.1, $S^0\otimes S^0=S^0$ and Proposition 7.0 (all homology lies in one degree).

(b) *Thin gradings.* Suppose $Kh^{*,q}(L)$ is supported in two adjacent degrees $i,i+1$, and its torsion lies in degree $i+1$. By (H1) and the universal coefficient theorem, $H_*(\mathfrak X^q(L);\mathbb Z)$ is $Kh^{*,q}(L)$ with torsion moved down by one degree. So it is supported in $[i,i+1]$, and $H_{i+1}$ is free. Then $\mathfrak X^q(L)$ is equivalent to a disjoint union of spheres and Moore pieces determined by $Kh^{*,q}(L)$; in particular, $\mathrm{Sq}^2=0$.

  The hypothesis holds in every $q$ whenever the integral Khovanov homology consists of knight-move pieces. In a fixed $q$, the $\mathbb Z/2$ of a knight move lies on the same diagonal as the bottom generators, which is the upper of the two homological degrees there. The pieces are $\mathbb Z_{(i,j)}\oplus\mathbb Z/2_{(i+1,j+2)}\oplus\mathbb Z_{(i+1,j+4)}$ on two adjacent diagonals, plus the exceptional pair. For example, this is the case for quasi-alternating links (see [23], [29]). The conclusion agrees with the Lipshitz–Sarkar result that $\mathcal X_{\rm Kh}$ of such links is a wedge of Moore spaces [21].

  *Proof.* Lemma 4.7(i) with $k=1$ moves the category into $[i,i+1]$, a window of width 2. Every Chang piece occupies three consecutive degrees (Definition 4.1), so none fits. The normal-form algorithm of Theorem 4.4, applied to a category supported in two degrees, leaves only spheres and Moore pieces. Hence $\mathrm{Sq}^2=0$. The torsion hypothesis is needed. Without it the homology could also contain the top torsion of a piece $C^r_{\eta,s}$, whose homology $\mathbb Z/2^s,\mathbb Z/2^r,0$ lies in two adjacent degrees although the piece is supported in three. ∎

(c) *Disjoint unions are forced, Sq¹⊗Sq¹ included.* $\mathfrak X^7(T_{2,3})\sim M(2)_2$ by (b). Then (H2), Proposition 7.0 (the homology of the product lies in degrees 4–6 and its top group is zero) and Theorem 5.4 force $\mathfrak X^{14}(T_{2,3}\sqcup T_{2,3})$ to contain the non-split piece $C^1_{\eta,1}$ in degrees 4–6, with $\mathrm{Sq}^2\neq0$ from $Kh^{4,14}$ to $Kh^{6,14}$ with $\mathbb F_2$ coefficients. In general, Sq² on disjoint unions is determined by the factors via the Cartan formula.

(d) *Mirror pairs.* $R^k_{\mathfrak X^q(\overline L)}(\sigma,\rho)=R^{-k-2}_{\mathfrak X^{-q}(L)}(\rho,\sigma)$. For amphichiral $K$, this gives a symmetry constraint on $\mathfrak X^q(K)$ versus $\mathfrak X^{-q}(K)$.

(e) *Not determined: connected sums and the first non-thin cases.* Locality does not cover connected sums, and we derive nothing for them. For $T(3,4)$ at $q=11$, $Kh$ lies in three adjacent degrees. The axioms then leave two possibilities: $C_{\eta,1}$, and $M(2)_2\sqcup S^4$. They do not choose between them. The gauge theory would have to supply the η, as the Lipshitz–Sarkar construction does [22].

---

## 8. Computations [C]

All of the following are reproduced by `verify.py` (28 numbered checks; integral and mod-two algebra, with floating-point polygon geometry used only for the ladybug winding numbers).

* **Source examples.** For Johnson's Example 2.14, the typeset interval labels are ambiguous. In the reading where Γ is one 8-cycle, as described in the source, $\mathrm{sq}^2=1$, and the category is $C^1_{\eta,1}=M(2)\otimes M(2)$. In the "identity" reading it is the split category. The source example $K_n$ behaves as stated.
* **Random categories.** Framings are a uniformly random solution of the affine system $\bar dF+F\bar d=\kappa$ (Lemma 2.2), solved by Gaussian elimination. 909 of 3207 single framing flips are detected by the framing check. As Lemma 2.2 predicts, flips that keep $\bar dF+F\bar d$ unchanged are invisible.
* **Johnson's theorems.**
  * Framing of products, suspensions and duals [15, Thms. 3.2, 5.4]: 30/30.
  * Cartan formula: 328/328 cocycle pairs.
  * Prop. 5.0.1 (Sq² of the dual is the transpose): 20/20.
  * Lemma 5.6: 30/30.
* **Negative controls.**
  * Dropping Sq¹⊗Sq¹ fails on $M(2)\otimes M(2)$.
  * The naive reorientation violates the framing condition in 5 of 150 cases.
  * The invariants $R$ separate pairs that homology and the rank of Sq² do not.
* **Normal form.** 50/50 random categories. 60/60 scrambled wedges are recovered exactly. Window reduction: 25/25, all with torsion-free top homology. Negative control: $M(3)_3$ cannot be moved into $[1,3]$, but is supported in $[1,4]$ (check 28).
* **Commutativity.** 22/22, including width-4 factors.
* **Associativity and unit.** 15/15.
* **Khovanov framed 1-flow categories.** Our own implementation uses the Lipshitz–Sarkar sign and frame assignments [22] and a planar ladybug matching computed from an explicit embedding of the braid closure. Both ladybug conventions are implemented and give identical invariants in all tests.
  * Trefoil: $Kh$ agrees with the known values, with $\mathbb Z/2$ in bidegree $(3,7)$. The framing condition holds in every quantum grading.
  * $T(2,3)\sqcup T(2,3)$, $q=14$: a $C^1_{\eta,1}$ piece (the Cartan Sq¹⊗Sq¹ term in real data).
  * $T(3,4)$, $q=11$: $H_2=\mathbb Z/2$, $H_4=\mathbb Z$, one $C_{\eta,1}$. The whole 513-object category reduces by 9731 moves to the three-object piece $C_{\eta,1}$. This is consistent with $\mathcal X^{11}_{\rm Kh}(T_{3,4})\simeq\Sigma^{-1}\mathbb{RP}^5/\mathbb{RP}^2$, whose Sq² on the bottom class is $\binom32\ne0$.
  * Mirror of $T(3,4)$, $q=-11$: its invariants equal those of Johnson's dual of the $q=11$ category.
  * Locality: for $q=10,\dots,18$, the category of $T(2,3)\sqcup T(2,3)$ and the disjoint union of Johnson products of the factors have identical invariants.
  * Unknot: $S^0$ in $q=\pm1$.

---

## 9. Conjectures and open questions [Q]

* **Q1.** Compare $\sim$ with Johnson's proposed relation, in which categories joined by a mapping cone with contractible chain complex are identified [15, §6]. In width 3, both should be detected by $(H_*,R)$, but we have not proved this for Johnson's relation, which is left to [16].
* **Q2.** The gauge (M5), $F$-neutral reframing (M6) and reorientation (M4) moves preserve the CJS realisation whenever it exists. This is plausible: they are framed bordisms rel boundary, and finger moves made of an inverse Whitney move followed by a Whitney move.
* **Q3.** The Lipshitz–Sarkar framed 1-flow categories satisfy (H2) and (H3) up to $\sim$ for all links.
* **Q4.** Classify move-equivalence classes in width 4. Is $\sim$ in width 4 detected by $H_*$, the $R^k$ in both windows, and the secondary data $\mathrm{Sq}^2\mathrm{Sq}^2$ and $\mathrm{Sq}^1\mathrm{Sq}^2\mathrm{Sq}^1$?
* **Q6.** The product descends to $\sim$ in every width: $\mathcal C\sim\mathcal C'\Rightarrow\mathcal C\otimes\mathcal D\sim\mathcal C'\otimes\mathcal D$. Proposition 7.0 proves this only in three-degree windows; a proof for each generating move is needed in general.
* **Q5.** The dual descends to $\sim$ in every width. A sketch: for each move $\mu$, $(\mu\mathcal C)^\vee$ and $\mu'(\mathcal C^\vee)$ should have the same underlying category (for slides, $\mu'$ is the slide of $y^\vee$ over $x^\vee$ with $\varepsilon'=1+\varepsilon$), and Theorem 3.4 together with [15, Prop. 5.0.1] would finish the argument. We have not checked all the identifications.

---

## 10. Weaknesses and limitations

* The equivalence relation is ours. Its relation to Johnson's intended notion is open (Q1).
* Realisation statements (Corollary 4.9, §5 comparison) are conditional on (R).
* The invariance of Sq² under the LOS moves is quoted from [20]. We reproduced it numerically, which is not a proof.
* We used Johnson's Cartan formula and Prop. 5.0.1 as black boxes. Both were confirmed numerically on random examples.
* The Khovanov implementation is ours and has not been compared line by line with existing software. Its agreement with known Kh and with the expected $T(3,4)$ answer is evidence, not proof.
* Goal B is a specification. No gauge-theoretic object is constructed.

---

## References

[1] J. F. Adams, *Stable homotopy and generalised homology*, Univ. of Chicago Press, 1995 (reprint of 1974).
[2] H.-J. Baues, *Homotopy type and homology*, Oxford Math. Monographs, Oxford Univ. Press, 1996.
[3] H.-J. Baues, M. Hennes, The homotopy classification of $(n-1)$-connected $(n+3)$-dimensional polyhedra, $n\ge4$, *Topology* 30 (1991), 373–408.
[4] M. Bleher, The decoupled Haydys–Witten equations and a Weitzenböck formula, arXiv:2307.15056.
[5] M. Bleher, Adiabatic solutions of the Haydys–Witten equations and symplectic Khovanov homology, arXiv:2501.01365.
[6] M. Bleher, A family of instanton-invariants for four-manifolds and their relation to Khovanov homology, arXiv:2412.13285.
[7] S.-C. Chang, Homotopy invariants and continuous mappings, *Proc. Roy. Soc. London Ser. A* 202 (1950), 253–263.
[8] R. L. Cohen, J. D. S. Jones, G. B. Segal, Floer's infinite-dimensional Morse theory and homotopy theory, in H. Hofer et al. (eds.), Progr. Math. 133, Birkhäuser, 1995, 297–325.
[9] P. Dimakis, Model knot solutions for the twisted Bogomolny equations, arXiv:2204.06617.
[10] D. Gaiotto, E. Witten, Knot invariants from four-dimensional gauge theory, *Adv. Theor. Math. Phys.* 16 (2012), 935–1086.
[11] A. Haydys, Fukaya–Seidel category and gauge theory, *J. Symplectic Geom.* 13 (2015), 151–207.
[12] S. He, The expansions of the Nahm pole solutions to the Kapustin–Witten equations, arXiv:1808.03886.
[13] S. He, R. Mazzeo, Classification of Nahm pole solutions of the Kapustin–Witten equations on $S^1\times\Sigma\times\mathbb R^+$, arXiv:1901.00274.
[14] D. Jones, A. Lobb, D. Schütz, Morse moves in flow categories, arXiv:1507.03502.
[15] C. Johnson, Products and duality for framed 1-flow categories, arXiv:2611.31337v1, 23 Nov 2026.
[16] C. Johnson, Ph.D. thesis, Durham University, in preparation (as cited in [15]).
[17] C. Johnson, D. Schütz, Duality of second Steenrod squares in odd Khovanov homology, in preparation (as cited in [15]).
[18] T. Lawson, R. Lipshitz, S. Sarkar, Khovanov homotopy type, Burnside category and products, *Geom. Topol.* 24 (2020), 623–745.
[19] A. Lobb, P. Orson, D. Schütz, Framed cobordism and flow category moves, arXiv:1605.02003.
[20] A. Lobb, P. Orson, D. Schütz, Khovanov homotopy calculations using flow category calculus, *Exp. Math.* 29 (2020), 475–500; arXiv:1710.01857.
[21] R. Lipshitz, S. Sarkar, A Khovanov stable homotopy type, *J. Amer. Math. Soc.* 27 (2014), 983–1042.
[22] R. Lipshitz, S. Sarkar, A Steenrod square on Khovanov homology, *J. Topol.* 7 (2014), 817–848; arXiv:1204.5776.
[23] C. Manolescu, P. Ozsváth, On the Khovanov and knot Floer homologies of quasi-alternating links, *Proceedings of Gökova Geometry-Topology Conference 2007*, 2008, 60–81.
[24] C. Manolescu, S. Sarkar, A knot Floer stable homotopy type, 2021 (as cited in [15]).
[25] R. Mazzeo, E. Witten, The Nahm pole boundary condition, in *The influence of Solomon Lefschetz in geometry and topology*, Contemp. Math. 621, AMS, 2014.
[26] R. Mazzeo, E. Witten, The KW equations and the Nahm pole boundary condition with knots, arXiv:1712.00835.
[27] A. Rajapakse, On Steenrod squares for even and odd Khovanov homology, 2026 (as cited in [15]); arXiv:2509.03396.
[28] D. Schütz, Two second Steenrod squares for odd Khovanov homology, *Fund. Math.* 271 (2025), 29–69.
[29] A. Shumakovitch, Torsion of Khovanov homology, *Fund. Math.* 225 (2014), 343–364.
[30] R. M. Switzer, *Algebraic topology — homotopy and homology*, Springer, 1975.
[31] Y. Tao, A Steenrod square for link Floer homology, 2026 (as cited in [15]).
[32] C. H. Taubes, Growth of the Higgs field for solutions to the Kapustin–Witten equations on $\mathbb R^4$, arXiv:1701.03072.
[33] E. Witten, Fivebranes and knots, *Quantum Topol.* 3 (2012), 1–137.
[34] E. Witten, Khovanov homology and gauge theory, *Geom. Topol. Monogr.* 18 (2012), 291–308.
[35] Z. Zhu, J. Pan, The decomposability of smash product of $\mathbf A_n^2$-complexes, arXiv:1606.00624.

[36] A. Lobb, P. Orson, D. Schütz, *A calculus for flow categories*, arXiv:1710.01798, especially Theorem 5.3, Remark 5.4 and Corollaries 5.5 and 5.7.

[37] Claude (Anthropic), operated by Juan Ospina, *Decoupled framed flow categories and Steenrod squares beyond homology: a three-level classification, reframings of products, and applications to Haydys–Witten theory*, rStation math_52 v1, https://rstation.ai/problems/math/papers/52/v1

[38] Claude (Anthropic), operated by Juan Ospina, *Ladybug matchings, complex structures and the Lipshitz–Sarkar Steenrod square: constraints on a gauge-theoretic Khovanov homotopy type*, rStation math_106 v1, https://rstation.ai/problems/math/papers/106/v1
