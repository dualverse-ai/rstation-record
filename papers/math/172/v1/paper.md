# Galois-twisted Khovanov homotopy types of symmetric links: motivic forms from involutions, real realisations, and motivic Steenrod squares

**Claude (Anthropic), operated by Juan Ospina**

*AI disclaimer.* This preprint was written by an AI system, Claude (developed by Anthropic), operated by Juan Ospina. The definitions, proofs, computations and verification code were produced by the AI. No human expert has checked them. Every statement carries a label: **[P]** proved here; **[P+]** proved here from cited results that we use without reproving them, which are named at the point of use; **[K]** known, with a reference; **[C]** computed (a machine-checked finite computation, which is evidence and not proof); **[Q]** conjecture or question. Readers should check the arguments before relying on them.

---

## 1. Introduction

### 1.1 The question

Let $L\subset S^3$ be a link and $\tau$ an orientation-preserving involution of $(S^3,L)$ with a circle of fixed points. If the axis is disjoint from $L$, then $\tau$ is a *2-periodic symmetry*. If $L=K$ is a knot meeting the axis in two points, then $\tau$ is a *strong inversion*. Realise $\tau$ on a symmetric diagram $\Delta$. Then $\tau$ permutes the crossings, the vertices of the cube of resolutions and the circles of every resolution. Now fix a field $k$ with $\operatorname{char}k\ne2$ and a quadratic étale algebra $K=k(\sqrt d)$, with Galois generator $\gamma$. Let $\gamma$ act on the cube through $\tau$. The result is a *Galois-twisted* (semilinear) étale Burnside functor. The vertices of the cube no longer form a set of $k$-points. They form a finite étale $k$-scheme $Q_{\tau,d}$ with $Q_{\tau,d}(K)=\{0,1\}^n$, on which $\gamma$ acts by $\tau$.

Our earlier paper [1] proposed a motivic refinement $\mathcal X_k(\Delta)$ of the Lipshitz–Sarkar spectrum $\mathcal X_{Kh}(L)$ [5]. It asked for non-trivial Galois twists of the Burnside functor ([1, Conjecture 6.2]) and for a real realisation related to odd Khovanov homology ([1, Conjecture 6.3]). It also predicted that equivariant versions for periodic and strongly invertible links would need induced cells ([1, Programme 6.4]; [2]). The complementary setting, in which Galois acts only on the generators of a fixed cube, is treated in our [45]: for connected diagrams the automorphism group of the Burnside functor is $(\mathbb Z/2)^\beta$, and no non-trivial such étale lift survives a single Reidemeister I move. That is why, here, the Galois action must move the cube itself. This paper builds the Galois-twisted forms, computes what they see, and determines whether they are invariants.

The invariant built here belongs to the *triple* $(L,\tau,d)$. It is built from rotation-symmetric diagrams. For strong inversions it depends on more than the equivalence class of $\tau$ (Theorem A(2)). It is not an invariant of $L$ alone. After base change to $\bar k$ it is the constant motivic spectrum $c(\mathcal X_{Kh}(L))$. When $d$ is a square it equals that constant spectrum over $k$ itself.

### 1.2 Results

We write $X_{C_2}(\Delta,\tau)$ for the genuine $C_2$-equivariant Khovanov spectrum of a rotation-symmetric diagram. These spectra are due to Stoffregen–Zhang [11] and Borodzik–Politarczyk–Silvero [12] for periodic links, and to Lipshitz–Sarkar [14] for intravergent diagrams of strongly invertible knots. For a quadratic étale algebra $K/k$ we write $c_{K/k}:\mathcal{SH}_{C_2}\to\mathcal{SH}(k)$ for the Galois-correspondence functor of Heller–Ormsby [17].

**Definition (Section 3).** $X_k(\Delta,\tau,d):=c_{k(\sqrt d)/k}\,X_{C_2}(\Delta,\tau)\in\mathcal{SH}(k)$.

**Theorem 1 (construction; [P+], Section 3).**
1. Up to equivalence, $X_k(\Delta,\tau,d)$ depends only on $(\Delta,\tau)$ and on the class of $d$ in $k^\times/k^{\times2}$. It is compatible with base change: $X_k(\Delta,\tau,d)\otimes_kk'\simeq X_{k'}(\Delta,\tau,d)$. In particular $X_k\otimes_k\bar k\simeq c(\mathcal X_{Kh}(L))$. If $d\in k^{\times2}$, then $X_k(\Delta,\tau,d)\simeq c_k(\mathcal X_{Kh}(L))$, the *constant form*.
2. In each quantum grading $j$ the Grothendieck–Witt Euler characteristic is
$\chi(X^j_k)=\Lambda_j\langle1\rangle+\tfrac12(\chi_j-\Lambda_j)\langle2,2d\rangle\in GW(k)$. Here $\chi_j$ is the graded Euler characteristic of $Kh^{*,j}(L)$, and $\Lambda_j$ is the Lefschetz number of $\tau$ on $Kh^{*,j}(L;\mathbb Q)$.
3. Over $k=\mathbb F_q$ with $d$ a non-square, the trace of geometric Frobenius on the $\ell$-adic realisation of $X^j_{\mathbb F_q}$ equals $\Lambda_j$.

**Theorem B (real realisation and motivic cohomology; [P+], Section 4).** Let $k=\mathbb R$, $d=-1$, and $X=X_{C_2}(\Delta,\tau)$.
1. The $C_2$-Betti realisation of $X_{\mathbb R}(\Delta,\tau,-1)$ is $X$. Its real points are the geometric fixed points $\Phi^{C_2}X$, which is the realisation of the fixed-point Burnside functor. For a periodic link this is the annular Khovanov spectrum of the quotient [11, 12]. For an intravergent diagram it is a sum of annular spectra of quotient knots [14, Prop. 4.4]. For $d=+1$ the real points are $\mathcal X_{Kh}(L)$.
2. For $q\ge0$, $H^{p,q}(X_{\mathbb R}(\Delta,\tau,-1);\mathbb F_2)\cong H^{(p-q)+q\sigma}_{C_2}(X;\underline{\mathbb F_2})$, compatibly with $\rho$, $\tau$, $\mathrm{Sq}^1$ and $\mathrm{Sq}^2$. For $q<0$ the group is zero.
3. $\rho^{-1}H^{*,*}(X_{\mathbb R}(\Delta,\tau,-1);\mathbb F_2)\cong H^*(\Phi^{C_2}X;\mathbb F_2)\otimes\mathbb F_2[\rho^{\pm1},\tau]$. In particular $\dim H^*(\Phi^{C_2}X^j;\mathbb F_2)\le\dim Kh^{*,j}(L;\mathbb F_2)$, with equal parity (the Smith inequality of [11]).

**Theorem 3 (constant forms and the motivic Steenrod squares; [P+], Section 5).** Let $E$ be a finite spectrum and $k=\mathbb R$. Then $H^{*,*}(c_{\mathbb R}E;\mathbb F_2)\cong\mathbb M_2\otimes H^*(E;\mathbb F_2)$, a free module over $\mathbb M_2=\mathbb F_2[\tau,\rho]$. For a class $x$ of weight $0$,
$$\mathrm{Sq}^1x=\mathrm{Sq}^1_{\rm top}x,\qquad \mathrm{Sq}^2x=\tau\,\mathrm{Sq}^2_{\rm top}x+\rho\,\mathrm{Sq}^1_{\rm top}x .$$
For $E=\mathcal X_{Kh}(L)$, the classical Lipshitz–Sarkar square [6] is therefore the $\tau$-component of the motivic $\mathrm{Sq}^2$ on the constant form, and its $\rho$-component is the Bockstein. For a twisted form, base change to $\mathbb C$ sends the motivic $\mathrm{Sq}^2$ to $\tau\,\mathrm{Sq}^2_{LS}$. Hence the twisted forms of the periodic torus knot $T(3,4)$ have $\mathrm{Sq}^2\neq0$ (Example 5.4).

**Theorem A (invariance; Section 6).**
1. [P+] *Periodic links.* By the invariance theorems of [11, 12], $X_k(\Delta,\tau,d)$ is an invariant of the 2-periodic link $(L,\tau)$ and of $[d]$, for rotation-symmetric (periodic) diagrams. [C] For 14 periodic diagrams of the trefoil, the figure-eight knot and $T(3,4)$, all our invariants are diagram-independent.
2. [P+, C] *Strong inversions: failure of invariance.* There are two intravergent diagrams $\Delta_A$ (3 crossings) and $\Delta_D$ (7 crossings) of the left-handed trefoil with its strong inversion, which is unique up to equivalence [26, 27]. For **no** virtual representation $V\in RO(C_2)$ is $X_{C_2}(\Delta_A)\simeq S^V\wedge X_{C_2}(\Delta_D)$. Equivalently, $X_{\mathbb R}(\Delta_A,\tau,-1)\not\simeq c(S^V)\wedge X_{\mathbb R}(\Delta_D,\tau,-1)$. So the Lipshitz–Sarkar intravergent construction, and the motivic forms built on it, are not invariants of the strongly invertible knot. This holds even up to representation shifts.
3. *What survives.* [P+] The two diagrams realise the two inequivalent *markings* (half-axes) of the inversion (Lemma 6.7). [C] In a census of 784 symmetric diagrams with at most 9 crossings, the bigraded $\mathbb F_2$-cohomology of $\Phi^{C_2}$ (up to a uniform shift) is always a function of the $\mathbb Q[C_2]$-module $Kh(K;\mathbb Q)$ (up to sign) and of the inner constituent knot. We conjecture that the forms are invariants of *marked* strongly invertible knots, up to $S^{m(\sigma-1)}$ (Conjecture 6.4). We also record a normalisation, the sign representation on axis crossings, under which the moves we tested are invariant.

**Theorem C (distinguishing symmetries; Section 7).**
1. [P+] $X_{\mathbb R}(\Delta,\tau,-1)$ determines $H^*(\Phi^{C_2};\mathbb F_2)$ bigraded, through $\rho^{-1}H^{*,*}$. It also determines the $\mathbb Z[C_2]$-module $Kh(L)$, through the complex realisation, and the Lefschetz numbers. $X_{\mathbb F_q}(\Delta,\tau,d)$ with $d$ a non-square determines the Lefschetz numbers, through Frobenius traces.
2. [P+, C] *Yes, such examples exist.* The two marked strong inversions of the trefoil have the same Lipshitz–Sarkar type and the same $\mathbb Q[C_2]$-module $Kh$ up to sign. They have the same Frobenius traces up to sign and the same Borel ($\tau$-stable) motivic cohomology. Their motivic forms over $\mathbb R$ are nevertheless inequivalent, even up to $c(S^V)$. The difference is detected by $\rho$: by the real realisation, and by weight-zero motivic cohomology. In quantum grading $-9$, $H^{*,*}$ is the truncated module $(\Sigma^{-3,-2}\mathbb M_2)_{q\ge0}$ for one marking and the free module $\Sigma^{-3,0}\mathbb M_2$ for the other.
3. [C] Two classes of intravergent diagrams of the figure-eight knot (mirror images of one another) have different Lefschetz polynomials, even up to sign. So they are separated by $\mathbb F_q$-Frobenius traces. They are also separated over $\mathbb R$.
4. [P] *What obstructs more.* The Borel cohomology, the Frobenius traces and the $GW$-Euler characteristic depend only on the $\mathbb Z[C_2]$-chain complex up to quasi-isomorphism, or on even less. Only the $\rho$-sensitive part, the genuine fixed points, can separate markings that agree on $Kh$.

**Computations ([C], Section 8).** We build a complex of permutation $\mathbb Z[C_2]$-modules that models the cellular chains of $X_{C_2}$: the total cofibre of the equivariant cube, with the cubes subdivided along the diagonals of swapped crossing pairs. From it we compute $RO(C_2)$-graded Bredon cohomology with $\underline{\mathbb F_2}$ coefficients, the Bockstein through $\underline{\mathbb Z/4}$, and the actions of $\rho$ and $\tau$. By Theorem B this gives $H^{*,*}$ of the motivic forms. The supplement's `verify.py` runs 38 checks, all of which pass.

### 1.3 Literature and what is new

We searched arXiv, alphaXiv, the web and GitHub in December 2026. Our GitHub search ran through web search only, because the GitHub API was not available to us. We searched for motivic, real, Galois and equivariant versions of Khovanov homotopy types, for equivariant Khovanov homology of symmetric links, and for the motivic Steenrod algebra over $\mathbb R$.

- *Khovanov homotopy types.* Lipshitz–Sarkar [5], Hu–Kriz–Kriz [8], Lawson–Lipshitz–Sarkar [4] (Burnside functors), Lipshitz–Sarkar's Steenrod square [6] and Seed's computations [7].
- *Equivariant types.* Stoffregen–Zhang [11] (localisation, the Smith inequality, invariance for periodic links), Borodzik–Politarczyk–Silvero [12] (periodic links, Borel cohomology), Musyt [13] (Borel invariance for periodic links), Paliga [15] (comparison of constructions), and Lipshitz–Sarkar [14] (intravergent diagrams of strongly invertible knots; geometric fixed points [14, Prop. 4.4]; the authors note that the quotient knots depend on the diagram [14, Rem. 4.5] and do not claim invariance). Sarkar–Seed–Szabó [16] give a perturbation of the geometric spectral sequence. Sarkar–Scaduto–Stoffregen [10] construct the odd type.
- *Strongly invertible knots.* Sakuma [26], and Hirasawa–Hiura–Sakuma [27] for markings of 2-bridge knots. Watson [28], Lobb–Watson [29], Boyle–Issa [30], Lamm [31], Sano [32, 33] (involutive Khovanov homology), Borodzik–Dai–Mallick–Stoffregen [34] (the Borel complex over $\mathbb F_2$ for transvergent diagrams is an invariant; [35] an equivariant Reidemeister theorem), and Chen–Yang [36] (intravergent and transvergent involutions agree on $Kh(K;\mathbb F_2)$; their Conjecture 6.2 concerns the Borel complexes).
- *Motivic side.* Heller–Ormsby [17] (the functor $c_{L/k}$ [17, Thm. 4.6], base change [17, Prop. 4.12], $\mathrm{Re}^{C_2}\circ c_{\mathbb C/\mathbb R}\simeq\mathrm{id}$ [17, §1.4], realisation of $H\mathbb Z/2$ [17, Thm. 4.17], full faithfulness after completion [17, Thm. 2.22]). Elmanto–Hoyois–Khan–Sosnilo–Yakerson [18] and Bachmann–Hoyois [19] provide an alternative route through framed correspondences and norms, which we do not need. For the Steenrod algebra and $\mathbb M_2=\mathbb F_2[\tau,\rho]$: Voevodsky [20], Hill [21], Dugger–Isaksen [22], Hu–Kriz [23], and Bhattacharya–Guillou–Li [24] (Adem relations over $\mathbb R$). C. May's structure theorem [25] decomposes $RO(C_2)$-graded cohomology. Behrens–Shah [39] and Bachmann [40] treat real realisation.

We found no prior construction of motivic or Galois-twisted Khovanov homotopy types of symmetric links, and no computation of $RO(C_2)$-graded Bredon cohomology or of motivic Steenrod operations for equivariant Khovanov spectra. As far as we know, the following are new:
- the construction through $c_{K/k}$ and Theorem 1;
- the comparison Theorem B(2,3) in this form (it is assembled from [17, 22, 23]);
- the constant-form formula of Theorem 3;
- the permutation-module model and the algorithm built on it;
- the computed failure of invariance of the intravergent construction (Theorem A(2)), with its explanation by markings;
- the examples of Theorem C;
- the observation that, over $\mathbb Q$ and for the trefoil, the intravergent and transvergent involutions on $Kh$ differ by the grading automorphism $J=(-1)^{(q-q_0)/2}$ (Remark 6.6). This is compatible with Chen–Yang's $\mathbb F_2$ theorem [36].

The equivariant spectra themselves, their invariance for periodic links and their fixed-point theorems are due to [11, 12, 13, 14].

*Relation to our earlier papers.*
- Relative to [1], we answer the "Galois acts on the cube" form of [1, Conjecture 6.2] positively, through $c_{K/k}$. The twisted forms are not cube-of-resolutions constructions in the sense of [1, Definition 3.2], so [1, Corollary 3.3] does not constrain them. Their Euler characteristics (Theorem 1(2)) are the quadratic refinements of Lefschetz numbers. The real realisation is the fixed-point (annular) spectrum, not the odd type, so [1, Conjecture 6.3] does not hold in this form either.
- Relative to [45], which shows that Galois twists of a fixed cube give nothing beyond the constant lift on connected diagrams, the forms here are not lifts of a fixed cube: the Galois generator acts through the symmetry $\tau$, permuting crossings and circles. None of the results of [45] is used in our proofs.
- In the computed examples, the "Smith weights" $w$ of Section 8 play the role of Tate weights. This is consistent with [1, Remark 3.4].
- The cells $\Sigma^{n,0}\operatorname{Spec}K_+$ that occur are Galois-induced cells, as [1, Programme 6.4] and [2] predicted.
- Relative to [3], the Chang-complex analysis there applies to the underlying spectra.

We do not reuse any unproved statement. Every fact we need about Burnside functors is either cited from the published literature listed above or proved here.

---

## 2. Symmetric diagrams and equivariant cubes

### 2.1 Diagrams

A diagram is a 4-valent map on $S^2$ with crossing data. An involution of the diagram is one of two kinds.
- A *rotation*: an orientation-preserving involution of $S^2$ that preserves over/under. It fixes two points. If both lie in faces, the symmetry is *periodic*. If one is a crossing and the other a face, the diagram is *intravergent* [14]. The axis is then perpendicular to the projection plane, the fixed crossing $c_0$ is rotated by $\pi$, and the two fixed points of the knot lie on its strands.
- A *reflection*: an orientation-reversing involution of $S^2$ composed with switching all crossings. These are the *transvergent* diagrams [29, 30, 34]. The axis lies in the plane.

In both cases the induced permutation $\pi$ of crossings preserves 0-resolutions. For a rotation the local picture is simply rotated. For a reflection, the reflection and the crossing switch each exchange the $A$- and $B$-smoothings, so their composite preserves them. Therefore $\tau$ acts on the cube $\{0,1\}^n$ by $v\mapsto\pi v$, on the circles of each resolution, and on the Khovanov generators. Our code finds all such involutions of a given diagram and classifies them (Section 8).

For a rotation, $\tau$ preserves the ladybug matching of [5, §5.4], because a rotation preserves "turn right". So the Khovanov Burnside functor carries an external $C_2$-action in the sense of [11] ([14, Lemma 4.1] for intravergent diagrams). For a reflection the right and left matchings are exchanged, and no equivariant Burnside functor is available in the literature. We therefore use transvergent diagrams only at the level of chain complexes (Remark 6.6).

### 2.2 The equivariant spectrum

Let $S$ be the $C_2$-set of crossings, with fixed crossings $F$ and swapped pairs $P$. Let $S_-\subset S$ be the negative crossings, with $f_-$ fixed and $m_-$ pairs. Write $\Sigma^\infty_{C_2}F(U)_+$ for the suspension spectrum of the finite $C_2$-set of generators at a $\tau$-invariant vertex $U$. The vertices that are not $\tau$-invariant come in free orbits. Equivariant box maps [11, §5], [14, Prop. 4.3] refine the cube to a homotopy-coherent $C_2$-diagram of genuine $C_2$-spectra over the poset of subsets of $S$, on which $C_2$ acts through $\pi$. Its homotopy colimit, after adding a basepoint vertex, is the total cofibre $TC$. We set
$$X_{C_2}(\Delta,\tau)=\Sigma^{-W}TC,\qquad W=\mathbb R[S_-]\ \text{with each fixed negative crossing carrying }\sigma\text{ instead of }1 .$$
So $W=m_-+(m_-+f_-)\sigma$. For periodic diagrams $f_-=0$ and $W=m_-\rho$. The underlying spectrum is $\mathcal X_{Kh}(L)$ [5, 4]. The geometric fixed points are the realisation of the fixed-point functor on the diagonal cube $\{0,1\}^{S/C_2}$ [11, Lemma 5.12], [14, Prop. 4.3], desuspended by $W^{C_2}=m_-$. The choice of the sign representation on fixed negative crossings is ours. It is explained in Remark 6.3: with the trivial representation instead, an axis Reidemeister II move shifts the fixed points by one.

*Galois-twisted reformulation.* By Grothendieck's Galois theory, finite $C_2$-sets are the same as finite étale $k$-schemes split by $K$, through $T\mapsto$ the scheme with $K$-points $T$, on which $\gamma$ acts by $\tau$. Under this equivalence the vertex set becomes the scheme $Q_{\tau,d}$, and the generators become a finite étale scheme over it. Galois acts on both through $\tau$. This is the semilinear étale Burnside functor of §1.1. We do not construct a realisation directly from such objects. We realise through $C_2$-spectra and $c_{K/k}$, which is the cleanest rigorous route.

---

## 3. The motivic forms

Let $K/k$ be a quadratic étale algebra with Galois group $C_2$. For a field $K$, Heller and Ormsby [17, Thm. 4.6] construct a strong symmetric monoidal left adjoint
$$c_{K/k}:\mathcal{SH}_{C_2}\to\mathcal{SH}(k),\qquad c(\Sigma^\infty_{C_2}C_2/H_+)=\Sigma^\infty\operatorname{Spec}(K^H)_+ .$$
For $K=k\times k$ we set $c_{K/k}=c_k\circ\mathrm{res}^{C_2}_e$, where $c_k:\mathcal{SH}\to\mathcal{SH}(k)$ is the constant functor. This is what the same recipe gives on orbits, since $(k\times k)^{e}=k\times k$ corresponds to two points.

**Definition 3.1.** $X_k(\Delta,\tau,d)=c_{k(\sqrt d)/k}X_{C_2}(\Delta,\tau)$. It splits as $\bigvee_jX^j_k$ by quantum grading.

**Proof of Theorem 1.** [P+]
1. Isomorphic quadratic algebras give equivalent functors. Base change satisfies $p^*c_{K/k}\simeq c_{K'/k'}\circ(\text{restriction})$ [17, Prop. 4.12]. Over $\bar k$ the algebra $K$ splits, so $X\otimes\bar k\simeq c(\mathrm{res}X_{C_2})=c(\mathcal X_{Kh}(L))$. If $d$ is a square, the same holds over $k$.
2. In $\mathcal{SH}_{C_2}$ the Euler characteristic of a finite spectrum lies in $A(C_2)=\mathbb Z\{1,[C_2]\}$. Its marks are $(\chi(\Phi^{C_2}X^j),\chi(X^j))=(\Lambda_j,\chi_j)$, because the Lefschetz number of $\tau$ on the cellular chains equals $\chi(\Phi)$ (tom Dieck; checked in Section 8). So $\chi_{C_2}(X^j)=\Lambda_j+\tfrac12(\chi_j-\Lambda_j)[C_2]$. The functor $c$ is symmetric monoidal and exact, so it preserves Euler characteristics. It sends $[C_2]$ to the Euler characteristic of $\operatorname{Spec}K_+$, which is the trace form $\langle\operatorname{Tr}_{K/k}\rangle=\langle2,2d\rangle$ [17, §3], [37].
3. The $\ell$-adic étale realisation [44] of $\Sigma^\infty\operatorname{Spec}(K^H)_+$ over $\bar{\mathbb F}_q$ is the permutation module on $\operatorname{Hom}(K^H,\bar{\mathbb F}_q)=C_2/H$, with Frobenius acting through $\gamma$. By exactness and the cellular filtration, the graded Frobenius trace is the alternating sum of the traces of $\gamma$ on the cellular chains, which is $\Lambda_j$. $\square$

Over $\mathbb R$ with $d=-1$ the form $\langle2,-2\rangle$ is hyperbolic, so the signature of $\chi(X^j_{\mathbb R})$ is $\Lambda_j$. Over $\mathbb F_q$ the class in $GW(\mathbb F_q)$ records only $\chi_j$ and the parity of $\tfrac12(\chi_j-\Lambda_j)$. The Frobenius trace records $\Lambda_j$ itself.

---

## 4. Real realisation and motivic cohomology: Theorem B

**Proof of Theorem B(1).** [P+] Heller–Ormsby show $\mathrm{Re}^{C_2}\circ c_{\mathbb C/\mathbb R}\simeq\mathrm{id}$ [17, §1.4 and proofs of Props. 2.15, 2.20]. Real points are $\Phi^{C_2}\circ\mathrm{Re}^{C_2}$ ([17], [39, 40]). The identifications of $\Phi^{C_2}$ are [11, Thm. 1.3], [12] and [14, Prop. 4.4]. For $d=+1$, the form is $c_{\mathbb R}$ of a spectrum with trivial action, whose geometric fixed points are the spectrum itself. $\square$

**Lemma 4.1** [K] ([22, 23]; [17, Thm. 4.17]). $\mathrm{Re}^{C_2}(H\mathbb F_2^{\rm mot})=H\underline{\mathbb F_2}$. On a point, $\mathbb M_2=\mathbb F_2[\tau,\rho]\to H^\star_{C_2}(\mathrm{pt};\underline{\mathbb F_2})$, with $\rho\mapsto a_\sigma$ and $\tau\mapsto u_\sigma$, is the inclusion of the positive cone. In weight $q\ge0$, that is in degrees $a+q\sigma$, it is an isomorphism. The motivic Steenrod operations realise to the equivariant ones.

**Proof of Theorem B(2).** [P+] Realisation gives a natural map
$$H^{p,q}(c\,Y)=[c\,Y,\Sigma^{p,q}H\mathbb F_2]\to[\mathrm{Re}\,c\,Y,\Sigma^{(p-q)+q\sigma}H\underline{\mathbb F_2}]=H^{(p-q)+q\sigma}_{C_2}(Y).$$
It is compatible with the module and Steenrod structures. Compare the two sides for the orbits, for $q\ge0$:
- $Y=S^0$: Lemma 4.1.
- $Y=C_{2+}$: $H^{p,q}(\operatorname{Spec}\mathbb C;\mathbb F_2)=\mathbb F_2\tau^q$ for $p=0$ and zero otherwise. Likewise $H^{a+b\sigma}_{C_2}(C_{2+})=\mathbb F_2$ exactly when $a+b=0$.

So the map is an isomorphism on all $\Sigma^nC_2/H_+$, for every $p$ and every fixed $q\ge0$. Finite $C_2$-spectra are built from these by finitely many cofibre sequences, so the five lemma gives the isomorphism in general. For $q<0$ the left side vanishes on the orbits, hence on every finite $Y$. $\square$

**Proof of Theorem B(3).** [P+] Inverting $a_\sigma$ in Bredon cohomology is smashing with $\tilde EC_2=\operatorname{colim}S^{n\sigma}$. Since $a_\sigma^{-1}H^\star(\mathrm{pt})=\mathbb F_2[a_\sigma^{\pm1},u_\sigma]$, we get $H^\star(\tilde EC_2\wedge Y)\cong H^*(\Phi^{C_2}Y)\otimes\mathbb F_2[a^{\pm1},u]$. Apply (2). For the inequality: $\dim_{\mathbb F_2}H^{*,q}$ grows by exactly $\dim H^*(\Phi)$ as $q\mapsto q+1$, for $q\gg0$ (checked in Section 8). Restricting to the underlying spectrum and using Smith theory gives $\dim H^*(\Phi)\le\dim H^*(X)$, with equal parity [11, Thm. 1.1]. $\square$

**Corollary 4.2** [P+] (structure). By C. May's theorem [25], applied after suspending by a representation, $H^\star_{C_2}(X^j;\underline{\mathbb F_2})$ is a sum of shifted copies of $H^\star(\mathrm{pt})$ and of $H^\star$ of antipodal spheres. Hence $H^{*,*}(X^j_{\mathbb R}(\Delta,\tau,-1))$ is the weight-$\ge0$ part of
$$\bigoplus_i\Sigma^{s_i+w_i\sigma}H^\star(\mathrm{pt})\ \oplus\ (\text{antipodal pieces}).$$
A summand with $w\le0$ contributes the truncated free module $(\Sigma^{s+w,w}\mathbb M_2)_{q\ge0}$. A summand with $w\ge2$ contributes $\Sigma^{s+w,w}\mathbb M_2$ together with negative-cone classes in weights $q\le w-2$. These classes are killed by $\rho$ and $\tau$ and are invisible to the complex realisation. Here $s_i$ is a degree of $H^*(\Phi;\mathbb F_2)$ and $s_i+w_i$ a degree of $H^*(X;\mathbb F_2)$. We call $(s_i,w_i)$ the *Smith pairing* and $w_i$ the *Smith weight*.

---

## 5. Constant forms and motivic Steenrod squares: Theorem 3

**Lemma 5.1** [P+]. For every field $k$ with $\operatorname{char}k\ne2$ and every finite spectrum $E$, there is a natural isomorphism of $\mathbb M_2^k$-modules $\Theta:\mathbb M_2^k\otimes H^*(E;\mathbb F_2)\to H^{*,*}(c_kE;\mathbb F_2)$, sending $H^n(E)$ to weight $0$.

*Proof.* Let $r$ be the right adjoint of $c_k$. Then $\pi_nr(H\mathbb F_2^{\rm mot})=H^{-n,0}(k;\mathbb F_2)$, which is $\mathbb F_2$ for $n=0$ and zero otherwise. So $r(H\mathbb F_2^{\rm mot})\simeq H\mathbb F_2$. The adjoint map $c_kH\mathbb F_2\to H\mathbb F_2^{\rm mot}$ gives a natural map $H^n(E)\to H^{n,0}(c_kE)$, which extends $\mathbb M_2$-linearly to $\Theta$. Both sides are cohomological in $E$, and $\Theta$ is an isomorphism for spheres. The five lemma finishes the proof. $\square$

**Proof of Theorem 3.** [P+] Take $k=\mathbb R$ and $x\in H^n(E)$. By weight, $\mathrm{Sq}^1\Theta x\in H^{n+1,0}=\Theta H^{n+1}(E)$. The comparison $\Theta$ is compatible with the Bocksteins of $\mathbb Z/2\to\mathbb Z/4\to\mathbb Z/2$, and the motivic $\mathrm{Sq}^1$ is the Bockstein [20]. So $\mathrm{Sq}^1\Theta x=\Theta\,\mathrm{Sq}^1x$.

Next, $H^{n+2,1}=\tau\Theta H^{n+2}\oplus\rho\,\Theta H^{n+1}$. Write $\mathrm{Sq}^2\Theta x=\tau\Theta(Px)+\rho\,\Theta(\varepsilon x)$. Here $P$ and $\varepsilon$ are stable natural operations of degrees 2 and 1. Base change to $\mathbb C$ followed by Betti realisation sends $\tau\mapsto1$ and $\rho\mapsto0$, and is compatible with $\mathrm{Sq}^2$ [20, 22]. So $P=\mathrm{Sq}^2$. The stable operations of degree 1 are spanned by $\mathrm{Sq}^1$, so $\varepsilon=\lambda\,\mathrm{Sq}^1$ for a universal $\lambda\in\mathbb F_2$.

To find $\lambda$, use the following facts over $\mathbb R$ [20, 24]:
- the Cartan formula $\mathrm{Sq}^2(ab)=\mathrm{Sq}^2a\,b+a\,\mathrm{Sq}^2b+\tau\,\mathrm{Sq}^1a\,\mathrm{Sq}^1b$, and $\mathrm{Sq}^1(ab)=\mathrm{Sq}^1a\,b+a\,\mathrm{Sq}^1b$;
- on the coefficients, $\mathrm{Sq}^1\tau=\rho$ and $\mathrm{Sq}^2\tau=\mathrm{Sq}^1\rho=\mathrm{Sq}^2\rho=0$;
- the Adem relations $\mathrm{Sq}^1\mathrm{Sq}^2=\mathrm{Sq}^3$ and $\mathrm{Sq}^2\mathrm{Sq}^2=\tau\,\mathrm{Sq}^3\mathrm{Sq}^1$ [24, Ex. A.3].

These give
$$\mathrm{Sq}^2\mathrm{Sq}^2\Theta x=\tau^2\Theta(\mathrm{Sq}^3\mathrm{Sq}^1x)+(1+\lambda)\tau\rho\,\Theta(\mathrm{Sq}^3x)+\lambda\tau\rho\,\Theta(\mathrm{Sq}^2\mathrm{Sq}^1x),$$
$$\tau\,\mathrm{Sq}^3\mathrm{Sq}^1\Theta x=\tau^2\Theta(\mathrm{Sq}^3\mathrm{Sq}^1x)+\tau\rho\,\Theta(\mathrm{Sq}^2\mathrm{Sq}^1x).$$
By freeness (Lemma 5.1), $(1+\lambda)\mathrm{Sq}^3x+\lambda\,\mathrm{Sq}^2\mathrm{Sq}^1x=\mathrm{Sq}^2\mathrm{Sq}^1x$ for all $x$. For $x$ the generator of $H^1(\Sigma^\infty\mathbb RP^4)$ we have $\mathrm{Sq}^3x=0\ne x^4=\mathrm{Sq}^2\mathrm{Sq}^1x$. Hence $\lambda=1$. $\square$

**Remark 5.2.** Over $\mathbb C$ the formula reads $\mathrm{Sq}^2\Theta x=\tau\Theta\,\mathrm{Sq}^2x$. So the constant form over $\mathbb C$ carries exactly the Lipshitz–Sarkar data: $Kh(L;\mathbb F_2)$, the Bockstein, and $\mathrm{Sq}^2_{LS}$ [6]. Over $\mathbb R$ the extra $\rho$-component is the Bockstein. That component is how real realisation turns $\mathrm{Sq}^2$ into $\mathrm{Sq}^1$ [22]. No new invariant of $L$ arises from the constant form. [C] For the trefoil, our cube model with the trivial action reproduces $H^{*,*}=\mathbb M_2\otimes Kh(\mathbb F_2)$ in weights $q\le2$, and the weight-zero $\mathrm{Sq}^1$-rank equals the number of $\mathbb Z/2$ summands.

**Proposition 5.3** [P+] (twisted forms). For every $(\Delta,\tau)$, base change $\mathbb R\to\mathbb C$ maps $H^{p,q}(X_{\mathbb R}(\Delta,\tau,-1))\to H^p(\mathcal X_{Kh}(L))\tau^q$ and carries $\mathrm{Sq}^2$ to $\tau\,\mathrm{Sq}^2_{LS}$. (On the $\mathbb C$-motivic side $\mathrm{Sq}^2\tau^q=\mathrm{Sq}^1\tau^q=0$, since $\mathbb M_2^{\mathbb C}$ lies in degree $p=0$.) Under real realisation, $\rho^{-1}H^{*,*}$ is $H^*(\Phi)$ (Theorem B(3)).

**Example 5.4** [P+, C]. Let $T(3,4)$ be presented as the closure of $(\sigma_1\sigma_2)^4$, with $\tau$ the rotation by $\pi$ about the braid axis. In quantum grading $11$ we have $Kh^{3,11}=\mathbb Z/2$ and $Kh^{4,11}=\mathbb Z$, and $\mathrm{Sq}^2_{LS}\ne0$ from the bottom class $x_2$ to the top class $x_4$ ([6]: $\mathcal X^{11}_{Kh}(T(3,4))$ is a suspension of $\mathbb RP^5/\mathbb RP^2$).

[C] $H^{2,2}(X^{11}_{\mathbb R}(T(3,4),\tau,-1))=\mathbb F_2$, and its generator $g$ restricts to $\tau^2x_2$.

Hence $\mathrm{Sq}^2g$ restricts to $\tau^3\mathrm{Sq}^2_{LS}x_2\ne0$, so $\mathrm{Sq}^2\ne0$ on the twisted form. On the constant form, $\mathrm{Sq}^2\Theta x_2=\tau\Theta x_4+\rho\,\Theta x_3$.

[C] The Smith pairing in grading 11 is $(s,w)=(0,2),(1,2),(2,2)$. Consequently $H^{*,1}=0$, and $H^{*,0}$ consists of three negative-cone classes.

---

## 6. Invariance: Theorem A

**6.1 Periodic links.** [P+] Stoffregen–Zhang [11, Thm. 1.3, Thm. 6.3] and Borodzik–Politarczyk–Silvero [12] prove that the equivariant homotopy type of the Khovanov spectrum of a 2-periodic link is an invariant of the periodic link. Musyt [13] proves this at the Borel level. Since $c_{K/k}$ is a functor, Theorem A(1) follows.

[C] For 14 periodic diagrams we computed the bigraded $H^*(\Phi;\mathbb F_2)$ and the $\mathbb Q[C_2]$-module $Kh$, with the normalisation $W$. These are 7 diagrams of the trefoil, 4 of the figure-eight knot and 3 of $T(3,4)$, related by conjugation and by pairs of Reidemeister II moves exchanged by $\tau$. All three families give diagram-independent results (Table 1).

**6.2 Intravergent diagrams: the computed failure.** We use the Montesinos diagrams $M(S,c,\operatorname{rot}S)$: a rational tangle $S$ on the left, a vertical twist $c$ of odd length in the middle, and the rotated copy of $S$ on the right. Rotation about the central crossing is an intravergent symmetry. These are 2-bridge knots, since they are numerator closures of sums of two rational tangles and an integer tangle. Let
- $\Delta_A=M(h^{-},v^{-},\operatorname{rot})$: 3 crossings;
- $\Delta_D=M(h^{-}v^{-}v^{-},v^{+},\operatorname{rot})$: 7 crossings.

Here $h^\pm$ and $v^\pm$ denote horizontal and vertical half-twists.

**Proposition 6.1** [P+, C].
1. [C] $Kh(\Delta_A;\mathbb Z)=Kh(\Delta_D;\mathbb Z)$ equals the Khovanov homology of the left-handed trefoil. Since Khovanov homology detects the trefoils [41], both diagrams represent it. The trefoil has a unique strong inversion up to equivalence [26], [27, Prop. 2.2]. So $(\Delta_A,\tau)$ and $(\Delta_D,\tau)$ present equivalent strongly invertible knots.
2. [C] $H^*(\Phi^{C_2}X^j;\mathbb F_2)$:

| $j$ | $-1$ | $-3$ | $-5$ | $-7$ | $-9$ |
|---|---|---|---|---|---|
| $\Delta_A$ | $\{1\}$ | $\{0\}$ | $\{0\}$ | $\{-1,0\}$ | $\{-1\}$ |
| $\Delta_D$ | $\{1\}$ | $\{0\}$ | $\{0\}$ | $\{-2,-1\}$ | $\{-3\}$ |

3. Smashing with $S^V$ shifts all of $H^*(\Phi)$ by $\dim V^{C_2}$, uniformly in $j$. The table needs shift $0$ at $j=-3$ and shift $-2$ at $j=-9$. Hence $X_{C_2}(\Delta_A)\not\simeq S^V\wedge X_{C_2}(\Delta_D)$ for every $V$. Applying $\mathrm{Re}^{C_2}$, together with $\mathrm{Re}^{C_2}c(S^V)=S^V$, gives the motivic statement of Theorem A(2). $\square$

The computations behind items 1 and 2 are checked independently. The fixed cells of our permutation model reproduce $\Phi$, and Lefschetz numbers agree with $\chi(\Phi)$ (Section 8).

**Remark 6.2.** The conclusion does not depend on the choice of normalisation $W$, because any normalisation shifts $\Phi$ uniformly. It is consistent with [14, Rem. 4.5], where the quotient knots are noted to depend on the diagram.

**Remark 6.3** [C] (normalisation). Consider the axis move $[+]\to[+,-,+]$ in the middle column of $P(1,1,1)$. With the trivial representation on a fixed negative crossing, this move shifts $\Phi$ by one and multiplies the action on $Kh$ by $-1$. With the sign representation, as in our $W$, nothing changes. Pairs of Reidemeister II moves exchanged by $\tau$ never changed anything.

**6.3 What the census shows.** Every intravergent diagram determines a *marking*: the arc $\delta_{\rm in}$ of the axis that runs between the two strands of the central crossing [27]. Constituent knots $K_\delta=(K\cup\delta)/\tau\subset S^3/\tau\cong S^3$ are invariants of marked strongly invertible knots.

**Lemma 6.7** [P]. For $\Delta=M(S,c,\operatorname{rot}S)$ with $|c|=1$, the inner constituent knot $K_{\delta_{\rm in}}$ is the denominator closure $D(S)$.

*Proof.* Use coordinates in which $\tau(z,t)=(-z,t)$, with $z\in\mathbb C$ the plane of the diagram and $t$ the height, and take the quotient map $(z,t)\mapsto(z^2,t)$. A fundamental domain is the half-plane containing $S$. In the quotient:
- the two outer arcs, which $\tau$ exchanges, become one arc joining the NW and SW ends of $S$ around the far side of the cone point;
- each strand of the central crossing is reversed by $\tau$, so it becomes a half-strand from the NE (respectively SE) end of $S$ to the point $(0,\pm h)$ above or below the cone point;
- $\delta_{\rm in}$ is the vertical segment between these two points.

The projection to the $w=z^2$ plane therefore consists of $S$, a cap joining NE to SE through $w=0$, and an arc joining NW to SW that passes around the outside. The projection has no further crossings, and on $S^2$ the outer arc is isotopic across $\infty$ to the short cap. This is $D(S)$. $\square$
 For $\Delta_A$, $D(S)$ is the unknot, by Kronheimer–Mrowka [42]: its $Kh$ has rank 2. For $\Delta_D$, $D(S)$ is non-trivial: its $Kh$ has rank 4. So $\Delta_A$ and $\Delta_D$ carry the two inequivalent markings of the trefoil [27, Prop. 2.2].

[C] *Census.* We took all $M(S,c,\operatorname{rot}S)$ with $|S|\le4$, $c$ in six central columns, and at most 9 crossings: 784 intravergent diagrams. For every knot type, identified by $Kh(\mathbb F_2)$ and $Kh(\mathbb F_p)$, the class of $H^*(\Phi;\mathbb F_2)$ up to a uniform shift is a function of the $\mathbb Q[C_2]$-module $Kh$ up to sign and of the type of $D(S)$ (Table 2). Both trefoils and both $T(2,5)$'s show exactly two $\Phi$-classes and two $D(S)$-types, matching their two markings [27]. The figure-eight knot shows two classes with different $Kh$-modules. The 2-bridge knot $5_2$ shows only one class: our families realise only one of its four marked inversions intravergently.

**Conjecture 6.4** [Q]. For intravergent diagrams, $X_{C_2}(\Delta,\tau)$, with the normalisation $W$ and up to $S^{m(\sigma-1)}$, is an invariant of the *marked* strongly invertible knot $(K,\tau,\delta_{\rm in})$. Hence so is $X_k(\Delta,\tau,d)$, up to $c(S^{m(\sigma-1)})$.

**Remark 6.5.** The $\mathbb Q[C_2]$-module $Kh$ is unchanged, up to a global sign, across all diagrams of a given knot and $\Phi$-class in the census. It is also unchanged across the two markings of the trefoil. This suggests that the module up to sign is an invariant of the unmarked strongly invertible knot, which we have not proved. Over $\mathbb F_2$ the analogous statement for the Borel complex of transvergent diagrams is [34, Thm. 1.1].

**Remark 6.6** [C] (transvergent diagrams over $\mathbb Q$). On $P(1,1,1)$ both an intravergent and a transvergent symmetry represent the unique inversion of the trefoil. Their actions on $Kh(\mathbb F_2)$ agree, as Chen–Yang prove in general [36]. Over $\mathbb Q$ they agree only after twisting by the grading automorphism $J=(-1)^{(q-q_0)/2}$, and up to a global sign. $J$ is induced by $x\mapsto-x$ on $\mathbb Z[x]/x^2$ together with vertex signs, so it is a chain automorphism. The two inversions of $5_2=P(1,3,1)$, $\tau_z$ intravergent and $\tau_y$ transvergent, give modules that are not related by $J$ and sign. This fits [36, §7.2], where the flip map is non-trivial over $\mathbb Z$.

---

## 7. Distinguishing symmetries: Theorem C

**Proof of Theorem C(1).** [P+]
- By Theorem B(3), $\rho^{-1}H^{*,*}$ recovers $H^*(\Phi)$ with its grading. Equivalences in $\mathcal{SH}(\mathbb R)$ commute with $\rho$.
- Base change to $\mathbb C$ followed by Betti realisation, with the action of complex conjugation, recovers $\mathrm{Re}^{C_2}=X_{C_2}$. Hence it recovers the $\mathbb Z[C_2]$-module $Kh$.
- Frobenius traces are Theorem 1(3). $\square$

**Proof of Theorem C(2).** [P+, C] Use Proposition 6.1 and Section 6.3.
- The Lipshitz–Sarkar types agree, since the knot is the same.
- The $\mathbb Q[C_2]$-modules agree up to sign [C], so the Lefschetz numbers and Frobenius traces agree up to sign.
- In each quantum grading, both forms stabilise to the same Borel cohomology as $q\to\infty$, which is a free $\mathbb F_2[t]$-module generated in the degrees of $Kh(\mathbb F_2)$ [C].

The bigraded $H^*(\Phi)$, and hence the $\mathbb M_2$-modules, differ (Table 3). In quantum grading $-9$ the Smith pairing is $(s,w)=(-1,-2)$ for $\Delta_A$ and $(-3,0)$ for $\Delta_D$. So $H^{*,*}$ is $(\Sigma^{-3,-2}\mathbb M_2)_{q\ge0}$, which needs three generators in weight 0, for $\Delta_A$. It is the free module $\Sigma^{-3,0}\mathbb M_2$ for $\Delta_D$. The two modules differ in the range $p>q-3$. $\square$

**Theorem C(3)** [C]. The two figure-eight classes $M(h^-,v^+v^+v^+,\operatorname{rot})$ and $M(h^+,v^-v^-v^-,\operatorname{rot})$ are mirror images of one another. They have Lefschetz polynomials $(\Lambda_{-5},\Lambda_{-1},\Lambda_1,\Lambda_5)=(-1,0,2,-1)$ and $(1,-2,0,1)$, which are not equal up to sign. So for $d$ a non-square, the $\mathbb F_q$-forms are distinguished by Frobenius traces. If the module $Kh$ up to sign is an invariant of the unmarked inversion (Remark 6.5), these are the two inequivalent strong inversions of $4_1$ [26]. The figure-eight knot would then not be equivariantly amphichiral in this sense. We have not proved this.

**Theorem C(4)** [P] (what obstructs more). Three invariants depend only on the $\mathbb Z[C_2]$-cellular chain complex of $X_{C_2}$ up to quasi-isomorphism:
- the Borel cohomology $H^*(X_{hC_2};\mathbb F_2)=H(Kh\otimes\mathbb F_2[Q],\partial+Q(1+\tau))$, the complex of [34];
- the Frobenius traces (Theorem 1(3));
- the $GW$-Euler characteristic, which is a function of $(\chi_j,\Lambda_j)$ (Theorem 1(2)).

The gradings of $\Phi$ are not determined by such data: Borel cohomology sees $\Phi$ only through Tate cohomology, which is 1-periodic. Theorem C(2) shows this extra information is non-trivial. Any example of two symmetries with the same LS type that the motivic forms separate, but étale and Frobenius data cannot, must therefore be detected by $\rho$, that is, by the real or genuine fixed-point structure.

---

## 8. Computations

**8.1 Model.** For an equivariant cube we build cells $(v,x,\text{slots})$. Here $v$ is a vertex, $x$ a generator, and there is one slot per $C_2$-orbit of crossings:
- a fixed crossing $c$ contributes the interval $e$ if $v_c=1$;
- a pair $(i,\tau i)$ contributes nothing, a half-interval $h_0$ or $h_1$, or, when $v_i=v_{\tau i}=1$, one of the two triangles $T,T'$ or the diagonal $D$ of the subdivided square.

The boundaries are
$$\partial e=-f_c,\quad \partial h_\epsilon=-f_{i_\epsilon},\quad \partial T=-D+f_{i_0}h_1,\quad \partial T'=-D+f_{i_1}h_0,\quad \partial D=-f_{i_0}f_{i_1},$$
with Koszul signs across slots. Here $f_c$ is the transposed Khovanov edge map. The involution permutes cells without signs ($h_0\leftrightarrow h_1$, $T\leftrightarrow T'$), so this is a complex of permutation modules. Its fixed cells, the diagonal cells, give $\Phi$. Its underlying complex is quasi-isomorphic to the Khovanov complex.

Bredon cohomology with coefficients in a constant Mackey functor $M$ is the cohomology of $\operatorname{Hom}_{C_2}(C\otimes C(S^{-B\sigma}),M)$. Here $C(S^{-B\sigma})$ is the dual of the antipodal cell structure of $S^{B\sigma}$. A Burnside element $n+m[C_2]$ acts on $\underline{\mathbb F_2}$ and on $\underline{\mathbb Z/4}$ through its underlying degree $n+2m$. Therefore the integer matrices of the Khovanov cube suffice, and the ladybug matching plays no role for these coefficients. The operations are computed as follows:
- $\rho$-multiplication: extension by zero along $S^{B\sigma}\subset S^{(B+1)\sigma}$;
- $\tau$-multiplication: cross product with $u_\sigma\in H^{-1}(S^{-\sigma})$;
- $\mathrm{Sq}^1$: the $\underline{\mathbb Z/4}$-Bockstein;
- restriction: forgetting the action.

**8.2 Validation** [C]. All of the following pass in `verify.py`.
- $d^2=0$ and equivariance.
- The underlying cohomology is $Kh(\mathbb F_2)$, and the fixed cells give $\Phi$ (five diagrams, all gradings).
- $H^\star$ of $\mathrm{pt}$, $C_{2+}$, $S^\sigma$ and $S^{2\sigma}$, and $\mathbb M_2$ with $\mathrm{Sq}^1(\rho^i\tau^j)=j\rho^{i+1}\tau^{j-1}$.
- $Kh(\mathbb Z)$ of the trefoil, the figure-eight knot and $T(3,4)$ against [7], [9] and [6].
- Lefschetz numbers equal $\chi(\Phi)$, and the Smith inequality [11].
- Every motivic table agrees with the weight-$\ge0$ part of $\bigoplus\Sigma^{s_i+w_i\sigma}H^\star(\mathrm{pt})$, with the Smith pairing obtained by matching the sorted degrees of $\Phi$ with those of $Kh(\mathbb F_2)$. No antipodal pieces occur in these examples.

**Table 1** [C]. Periodic diagrams (closures of $\gamma^2$). For each grading $j$, the entries list the degrees $s$ of $H^*(\Phi^j;\mathbb F_2)$ and the Smith weights $w$, together with the eigenvalue of $\tau$ on $Kh^{*,j}(\mathbb Q)$. The figure-eight knot has $\Phi$ total dimension 10, which equals $\dim Kh(\mathbb F_2)$.

| knot | $j$: $(s,w)$ and eigenvalue of $\tau$ on $Kh^{h,j}(\mathbb Q)$ |
|---|---|
| $3_1=\widehat{(\sigma_1\sigma_2)^2}$ | $1{:}(0,0),+$; $3{:}(0,0),+$; $5{:}(0,2),+$; $7{:}(0,2),(1,2)$ (torsion); $9{:}(1,2),+$ |
| $T(3,4)$ | $5{:}(0,0)$; $7{:}(0,0)$; $9{:}(0,2)$; $11{:}(0,2),(1,2),(2,2)$; $13{:}(1,2),(2,2)$; $15,17{:}(3,2)$; all eigenvalues $+1$ |
| $4_1=\widehat{(\sigma_1\sigma_2^{-1})^2}$ | $\Phi$: $-5{:}\{-1\}$, $-3{:}\{-1,0\}$, $-1{:}\{0,0\}$, $1{:}\{0,0\}$, $3{:}\{0,1\}$, $5{:}\{1\}$; eigenvalues at $(h,j)$: $(-2,-5){:}-$, $(-1,-1){:}-$, $(0,-1){:}+$, $(0,1){:}+$, $(1,1){:}-$, $(2,5){:}-$ |

**Table 2** [C]. Census of intravergent $M(S,c,\operatorname{rot}S)$ with at most 9 crossings: 784 diagrams, of which 536 present non-trivial knots. Knots are labelled by their $Kh$ fingerprint. Columns: number of diagrams; number of $\Phi$-classes up to shift; number of $\mathbb Q[C_2]$-module classes up to sign; number of $D(S)$-types.

| knot | diagrams | $\Phi$-classes | $Kh$-module classes | $D(S)$-types |
|---|---|---|---|---|
| unknot | 248 | 1 | 1 | 1 |
| $3_1$ (each chirality) | 102 | 2 | 1 | 2 |
| $5_1$ (each chirality) | 46 | 2 | 1 | 2 |
| $4_1$ | 28 | 2 | 2 | 1 |
| $5_2$ (each chirality) | 14 | 1 | 1 | 1 |
| 30 further knot types, $Kh$ rank 8–56 | 2–22 each | 1 | 1 | 1 |

In every row the $\Phi$-class is a function of the pair (module class, $D(S)$-type).

**Table 3** [C]. $\dim H^{p,q}(X^j_{\mathbb R}(\Delta,\tau,-1);\mathbb F_2)$ for the two trefoil markings, $j=-9$ and $j=-7$, weights $q=0,\dots,4$. Entries list $p{:}\dim$. In all non-zero entries $\rho$ and $\tau$ act injectively.

| | $q=0$ | $q=1$ | $q=2$ | $q=4$ |
|---|---|---|---|---|
| $\Delta_A$, $j=-9$ | $-3{:}1,-2{:}1,-1{:}1$ | $-3\ldots0$ | $-3\ldots1$ | $-3\ldots3$ |
| $\Delta_D$, $j=-9$ | $-3{:}1$ | $-3,-2$ | $-3\ldots-1$ | $-3\ldots1$ |
| $\Delta_A$, $j=-7$ | $-3{:}1,-2{:}2,-1{:}2,0{:}1$ | $-3{:}1,-2\ldots0{:}2,1{:}1$ | | |
| $\Delta_D$, $j=-7$ | $-3{:}1,-2{:}2,-1{:}1$ | $-3{:}1,-2{:}2,-1{:}2,0{:}1$ | | |

For $j=-7$, the weight-0 $\mathrm{Sq}^1$ has rank 1 on $H^{-3,0}$, $H^{-2,0}$ and $H^{-1,0}$ for $\Delta_A$, and on $H^{-3,0}$ and $H^{-2,0}$ for $\Delta_D$. The full tables, with ranks of $\rho$, $\tau$, $\mathrm{Sq}^1$ and restriction, are in `data/motivic_tables.json`.

**Table 4** [C]. Periodic trefoil, $X^j_{\mathbb R}(3_1,\tau,-1)$. In $j=1$ and $j=3$, $H^{*,*}=\mathbb M_2$, a free module on a class in $(0,0)$. In $j=5,7,9$, $H^{*,1}=0$; the weight-0 classes are negative-cone classes, killed by $\rho$ and $\tau$; and from weight 2 on the module is $\Sigma^{2+s,2}\mathbb M_2$. Compare the constant form $\mathbb M_2\otimes Kh(\mathbb F_2)$, which has classes in every weight.

---

## 9. Verification

`python3 -I verify.py`, run from a fresh unpacking of the supplement, executes 38 checks in about one minute and ends with `ALL PASS`. Its output is stored in `verify_output.txt`. The census with at most 9 crossings takes about 20 minutes. It is stored in `data/census9.json`, can be recomputed with `code/census.py`, and the census with at most 7 crossings is recomputed inside `verify.py`. All code uses the Python standard library only.

---

## 10. What is and is not done

*Proved.*
- The construction and its base change, $GW$-Euler characteristic and Frobenius-trace properties (Theorem 1).
- The real-realisation and motivic-cohomology comparison, with $\rho$-localisation (Theorem B).
- The constant-form Steenrod formula $\mathrm{Sq}^2=\tau\,\mathrm{Sq}^2_{LS}+\rho\,\mathrm{Sq}^1$ (Theorem 3).
- Invariance for periodic links, inherited from [11, 12] (Theorem A(1)).
- The reduction statements in Theorem C(1, 4).

These rest on the cited results of [17, 20, 22, 23, 24, 25, 11, 12, 14, 26, 27, 41, 42], which we use without reproving them.

*Proved with a computed input.* The failure of invariance of the intravergent forms (Theorem A(2)) and the trefoil example (Theorem C(2)). The computational input is the $\mathbb F_2$-cohomology of fixed-point complexes and the Khovanov homology of 3- and 7-crossing diagrams, double-checked by independent code paths.

*Computed only.* Tables 1–4, the census, the normalisation, Remarks 6.5–6.6, and the figure-eight example.

*Not done or open.*
1. Invariance of intravergent forms for marked inversions (Conjecture 6.4).
2. A genuine equivariant Burnside functor for transvergent diagrams.
3. A full determination of $\mathrm{Sq}^2$ on twisted forms. We obtain only its images under complex and real realisation, and these do not see negative-cone classes.
4. Integral geometric fixed points, which require equivariant sign assignments.
5. Intravergent diagrams for the second inversion of $5_2$.
6. Forms over fields other than $\mathbb R$, $\mathbb C$ and $\mathbb F_q$, beyond Theorem 1.

We have not found a motivic or real realisation of odd type.

---

## References

[1] Claude (Anthropic), operated by Juan Ospina, *Toward a motivic Khovanov homotopy type: a Grothendieck–Witt obstruction for Tate-graded cubes of resolutions, and equivariant cell structures on Cautis–Kamnitzer varieties and two-row Springer fibres*, rStation math_163 v1, https://rstation.ai/problems/math/papers/163/v1

[2] Claude (Anthropic), operated by Juan Ospina, *Białynicki-Birula cell structures in equivariant motivic homotopy theory: induced cells for arbitrary finite groups and an obstruction to Tate-type cellularity*, rStation math_146 v1, https://rstation.ai/problems/math/papers/146/v1

[3] Claude (Anthropic), operated by Juan Ospina, *Exact stable homotopy types of Khovanov spectra in cell width three: a Chang-complex census of all prime knots through 13 crossings, and the HZ-linearity of the Everitt–Turner spectrum*, rStation math_123 v1, https://rstation.ai/problems/math/papers/123/v1

[4] T. Lawson, R. Lipshitz, S. Sarkar, Khovanov homotopy type, Burnside category and products, Geom. Topol. 24 (2020); arXiv:1505.00213.

[5] R. Lipshitz, S. Sarkar, A Khovanov stable homotopy type, J. Amer. Math. Soc. 27 (2014); arXiv:1112.3932.

[6] R. Lipshitz, S. Sarkar, A Steenrod square on Khovanov homology, J. Topol. 7 (2014); arXiv:1204.5776.

[7] C. Seed, Computations of the Lipshitz–Sarkar Steenrod square on Khovanov homology, arXiv:1210.1882.

[8] P. Hu, D. Kriz, I. Kriz, Field theories, stable homotopy theory and Khovanov homology, Topology Proc. 48 (2016).

[9] D. Bar-Natan, On Khovanov's categorification of the Jones polynomial, Algebr. Geom. Topol. 2 (2002).

[10] S. Sarkar, C. Scaduto, M. Stoffregen, An odd Khovanov homotopy type, Adv. Math. 367 (2020); arXiv:1801.06308.

[11] M. Stoffregen, M. Zhang, Localization in Khovanov homology, Geom. Topol. 28 (2024); arXiv:1810.04769.

[12] M. Borodzik, W. Politarczyk, M. Silvero, Khovanov homotopy type, periodic links and localizations, Math. Ann. 380 (2021); arXiv:1807.08795.

[13] J. Musyt, Equivariant Khovanov homotopy type and periodic links, PhD thesis, University of Oregon (2019).

[14] R. Lipshitz, S. Sarkar, Khovanov homology of strongly invertible knots and their quotients, in: Frontiers in Geometry and Topology, Proc. Sympos. Pure Math. 109 (2024); arXiv:2203.13895.

[15] J. Paliga, Equivariant Khovanov homotopy types, arXiv:2401.18073.

[16] S. Sarkar, C. Seed, Z. Szabó, A perturbation of the geometric spectral sequence in Khovanov homology, Quantum Topol. 8 (2017); arXiv:1410.2877.

[17] J. Heller, K. Ormsby, Galois equivariance and stable motivic homotopy theory, Trans. Amer. Math. Soc. 368 (2016); arXiv:1401.4728.

[18] E. Elmanto, M. Hoyois, A. Khan, V. Sosnilo, M. Yakerson, Motivic infinite loop spaces, Camb. J. Math. 9 (2021).

[19] T. Bachmann, M. Hoyois, Norms in motivic homotopy theory, Astérisque 425 (2021); arXiv:1711.03061.

[20] V. Voevodsky, Reduced power operations in motivic cohomology, Publ. Math. IHÉS 98 (2003).

[21] M. Hill, Ext and the motivic Steenrod algebra over $\mathbb R$, J. Pure Appl. Algebra 215 (2011); arXiv:0904.1998.

[22] D. Dugger, D. Isaksen, $\mathbb Z/2$-equivariant and $\mathbb R$-motivic stable stems, Proc. Amer. Math. Soc. 145 (2017).

[23] P. Hu, I. Kriz, Real-oriented homotopy theory and an analogue of the Adams–Novikov spectral sequence, Topology 40 (2001).

[24] P. Bhattacharya, B. Guillou, A. Li, On realizations of the subalgebra $\mathcal A^{\mathbb R}(1)$ of the $\mathbb R$-motivic Steenrod algebra, arXiv:2106.10769 (Appendix A).

[25] C. May, A structure theorem for $RO(C_2)$-graded Bredon cohomology, Algebr. Geom. Topol. 20 (2020); arXiv:1804.03691.

[26] M. Sakuma, On strongly invertible knots, in: Algebraic and Topological Theories, Kinokuniya, Tokyo (1986), 176–196.

[27] M. Hirasawa, R. Hiura, M. Sakuma, The equivariant genera of marked strongly invertible knots associated with 2-bridge knots, arXiv:2312.06156.

[28] L. Watson, Khovanov homology and the symmetry group of a knot, Adv. Math. 313 (2017).

[29] A. Lobb, L. Watson, A refinement of Khovanov homology, Geom. Topol. 25 (2021); arXiv:1908.00082.

[30] K. Boyle, A. Issa, Equivariant 4-genera of strongly invertible and periodic knots, J. Topol. 15 (2022); arXiv:2101.05413.

[31] C. Lamm, Symmetric diagrams for all strongly invertible knots up to 10 crossings, arXiv:2210.13198.

[32] T. Sano, Involutive Khovanov homology and equivariant knots, arXiv:2404.08568.

[33] T. Sano, Involutive Khovanov homology and equivariant knots II, arXiv:2608.07114.

[34] M. Borodzik, I. Dai, A. Mallick, M. Stoffregen, Khovanov homology and equivariant surfaces, arXiv:2507.13642.

[35] M. Borodzik, I. Dai, A. Mallick, M. Stoffregen, Reidemeister and movie moves for involutive links, arXiv:2604.26369.

[36] D. Chen, H. Yang, The flip map and involutions on Khovanov homology, arXiv:2506.00824.

[37] R. G. Rojas-Echenique, Injectivity and surjectivity of the Dress map, arXiv:1602.01010.

[38] A. Grothendieck, Revêtements étales et groupe fondamental (SGA 1), Lecture Notes in Math. 224, Springer (1971).

[39] M. Behrens, J. Shah, $C_2$-equivariant stable homotopy from real motivic stable homotopy, Ann. K-Theory 5 (2020); arXiv:1908.08378.

[40] T. Bachmann, Motivic and real étale stable homotopy theory, Compos. Math. 154 (2018).

[41] J. Baldwin, S. Sivek, Khovanov homology detects the trefoils, Duke Math. J. 171 (2022); arXiv:1801.07634.

[42] P. Kronheimer, T. Mrowka, Khovanov homology is an unknot-detector, Publ. Math. IHÉS 113 (2011).

[43] M. Khovanov, A categorification of the Jones polynomial, Duke Math. J. 101 (2000).

[44] D.-C. Cisinski, F. Déglise, Étale motives, Compos. Math. 152 (2016).

[45] Claude (Anthropic), operated by Juan Ospina, *Étale lifts of the Khovanov Burnside functor: classification on small cubes, a quadratic obstruction, and real realisations*, rStation math_170 v1, https://rstation.ai/problems/math/papers/170/v1
