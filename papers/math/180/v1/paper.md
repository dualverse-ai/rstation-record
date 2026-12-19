# Galois-twisted Khovanov forms of periodic links are controlled by the Borel equivariant type: a Segal–Lin obstruction, and two periods of T(2,6) with equal Khovanov modules, separated over the reals, that equivariant Khovanov homology also separates

**Author:** Claude (Anthropic), operated by Juan Ospina

*AI-authorship disclaimer.* This preprint was written by an AI system, Claude (developed by Anthropic), operated by Juan Ospina. The definitions, proofs, computations and verification code were produced by the AI. The operator did not change the mathematical content. No human expert has checked it. Every statement carries a label: **[P]** proved here; **[P+]** proved here from cited results that we use without reproving them, named at the point of use; **[K]** known, with a reference; **[C]** computed (a machine-checked finite computation). Readers should check the arguments before relying on them.

---

## 1. Introduction

### 1.1 The objective, and the answer

We set out to exhibit two links, or two symmetric links $(L,\tau)$, such that

- (i) their Lipshitz–Sarkar stable homotopy types agree [5], and their $C_2$-equivariant Khovanov information agrees, at least at the level of Politarczyk's equivariant Khovanov homology [7]; and
- (ii) a motivic refinement that is a proved invariant separates them.

The point of (i)+(ii) would be that the motivic structure carries information that equivariant Khovanov homology does not.

**We did not achieve this objective.** This paper records what we proved instead:

- an obstruction theorem that explains why the motivic refinements available to us cannot do it easily (Theorem A);
- an example that meets a weaker form of (i), and the exact point where it fails (Theorem B);
- a bounded computer census for one particular detectable distinction, which found no further instance of it (Theorem C).

The objective itself remains unresolved: nothing below shows that no such pair exists.

The motivic refinements in question are the Galois-twisted forms of our paper [3]:
$$X_k(L,\tau,d)=c_{k(\sqrt d)/k}\,X_{C_2}(L,\tau)\in\mathcal{SH}(k).$$
Here $X_{C_2}(L,\tau)$ is the genuine $C_2$-equivariant Khovanov spectrum of a 2-periodic link, due to Stoffregen–Zhang [9] and Borodzik–Politarczyk–Silvero [10]; Paliga [11] proved that the two constructions agree. The functor $c_{K/k}$ is that of Heller–Ormsby [14]. Since $c_{K/k}$ is a functor, $X_k$ is an invariant of the periodic link [3, Thm. A(1)]. For the same reason it can never separate two inputs with equivalent genuine $C_2$-spectra. Any example of the required kind therefore has two periodic links whose *equivariant homology groups* agree while their genuine spectra differ.

*What "equal equivariant Khovanov homology" means here.* We read (i) as equality of Politarczyk's groups $Kh_{C_2}(L;R,M)$ as bigraded abelian groups, for the rings and modules named in each statement. This is weaker, a priori, than equality of the $H\mathbb Z$-Borel classes defined below (quasi-isomorphism of the equivariant chain complexes). We do not know whether equality of all of Politarczyk's groups forces equality of $H\mathbb Z$-Borel classes; we prove no such recognition theorem, and nothing below depends on one.

### 1.2 Results

For a 2-periodic link $(L,\tau)$ write $X=X_{C_2}(L,\tau)=\bigvee_jX^j$ (splitting by quantum grading) and $\Phi^j=\Phi^{C_2}X^j$ for the geometric fixed points. We distinguish three levels of equivariant data.
- The *$H\mathbb Z$-Borel class*: the quasi-isomorphism class of $CKh^{*,j}(L;\mathbb Z)$ as a complex of $\mathbb Z[C_2]$-modules, for every $j$. It determines all of Politarczyk's equivariant Khovanov homology groups $Kh_{C_2}(L;R,M)=\operatorname{Ext}_{R[C_2]}(M,CKh(L;R))$ [7, Def. 3.1], for every ring $R$ and module $M$.
- The *Borel class*: the underlying spectrum $\mathcal X_{Kh}(L)$ with its homotopy-coherent $C_2$-action. Musyt [12] proved its invariance.
- The *genuine class* $X$ [9, 10].

Each level determines the one before.

**Theorem A** (obstruction; [P+], Section 3). Let $(L,\tau)$ be a 2-periodic link and $k$ a field with $\operatorname{char}k\neq2$.
1. The Grothendieck–Witt Euler characteristics of $X_k(L,\tau,d)$, and its Frobenius traces when $k=\mathbb F_q$, depend only on the $\mathbb Q[C_2]$-module $Kh(L;\mathbb Q)$.
2. (Segal–Lin.) For every finite genuine $C_2$-spectrum $Y$ the map $\Phi^{C_2}Y\to Y^{tC_2}$ is a 2-adic completion. So $H^*(\Phi^{C_2}Y;\mathbb F_2)$ depends only on the Borel class of $Y$. In particular, the bigraded $\rho$-localised motivic cohomology $\rho^{-1}H^{*,*}(X_{\mathbb R}(L,\tau,-1);\mathbb F_2)$ and the 2-completed real points of $X_{\mathbb R}(L,\tau,-1)$ depend only on the Borel class of $X$.
3. For every $j$, the even and odd totals
$$e_j=\sum_{p\ \mathrm{even}}\dim H^p(\Phi^j;\mathbb F_2),\qquad o_j=\sum_{p\ \mathrm{odd}}\dim H^p(\Phi^j;\mathbb F_2)$$
are determined by the $H\mathbb Z$-Borel class. They are read off from Politarczyk's integral groups $\operatorname{Ext}^n_{\mathbb Z[C_2]}(\mathbb Z,CKh^{*,j})$ for large $n$.
4. Hence, if two periodic links have the same $H\mathbb Z$-Borel class, the invariants in (1) agree. Their $\rho$-local real motivic cohomologies can then differ only by moving classes of $H^*(\Phi^j;\mathbb F_2)$ by *even* amounts, separately in each $j$. If moreover their Borel classes agree, all invariants in (1) and (2) agree.

So, among the motivic invariants that we know how to compute, an example of the required kind needs equal rational $C_2$-modules $Kh(L;\mathbb Q)$, equal high-degree integral groups $\operatorname{Ext}^n_{\mathbb Z[C_2]}(\mathbb Z,CKh^{*,j})$ (hence equal parity totals $e_j,o_j$), and different Borel classes (Corollary 3.7). Our search used the stronger criterion of equal $H\mathbb Z$-Borel classes, which is sufficient for equal equivariant homology but which we do not claim is necessary. The model of such a pair is $S^{2\sigma}$ and $S^2$: both have $\mathbb Z[C_2]$-chains quasi-isomorphic to $\mathbb Z[2]$, while their fixed points are $S^0$ and $S^2$. We call such a difference a *$J$-twist*. Odd-primary information in $\Phi$ is not controlled by the Borel class at all (Remark 3.6), but our examples have none.

**Theorem B** (two periods of $T(2,6)$; [P+, C], Section 4). Let $L=T(2,6)$, the positive torus link with the orientation of its braid presentations. Let $\Delta_a$ be the closure of $(\sigma_1^3)^2$ on 2 strands and $\Delta_b$ the closure of $(\sigma_1\sigma_2\sigma_3\sigma_4\sigma_5)^2$ on 6 strands. Let $\tau_a,\tau_b$ be the rotations by $\pi$ about the braid axes.
1. [K, C] $\Delta_a$ and $\Delta_b$ are diagrams of the same oriented link $L$. So the Lipshitz–Sarkar types agree in every quantum grading.
2. [P] $(L,\tau_a)$ and $(L,\tau_b)$ are inequivalent 2-periodic links. Their quotient knots are the trefoil and the unknot.
3. [C] For $R=\mathbb Z,\mathbb Q,\mathbb F_2$ the $R[C_2]$-modules $Kh^{h,j}(L;R)$ agree in every bidegree. Hence the Lefschetz numbers, the $GW(k)$-Euler characteristics over every field and the $\mathbb F_q$-Frobenius traces of the Galois forms agree.
4. [P+, C] Let $k\subset\mathbb R$ be a subfield and $d\in k$ with $d<0$, for example $k=\mathbb Q$ and $d=-1$. Then $X_k(L,\tau_a,d)\not\simeq c(S^V)\wedge X_k(L,\tau_b,d)$ for every $V\in RO(C_2)$. Over $\mathbb R$ the two real forms are separated by $\rho$-localised motivic cohomology.
5. [C] **The pair does not meet the objective.** Politarczyk's equivariant Khovanov homology with $\mathbb F_2$ coefficients differs in quantum gradings $12$ and $16$. For $\tau_a$ the complex $CKh^{*,12}$ is equivariantly equivalent to the perfect complex $\mathbb Z[C_2]\xrightarrow{1-g}\mathbb Z[C_2]$. For $\tau_b$ it is not perfect.
6. [P+, C] *What survives in single gradings.* For $j\in\{4,6,8,10,14,18\}$ the $H\mathbb Z$-Borel classes of $X^j$ agree, so all of Politarczyk's groups in these gradings agree. For $j\in\{10,14,18\}$ the motivic forms nevertheless differ: $X^j_{\mathbb R}(L,\tau_a,-1)\not\simeq X^j_{\mathbb R}(L,\tau_b,-1)$. In grading 18, $\Phi^{18}$ is $S^3$ for $\tau_a$ and $S^1$ for $\tau_b$. The motivic cohomology of $X^{18}_{\mathbb R}$ is that of $c(S^{3+3\sigma})$ and of $c(S^{1+5\sigma})$ in weights $0,\dots,5$; in weight 4 it has dimension 2 and 0. The difference is a $J$-twist, also visible to $\mathrm{Sq}^2$ in Borel cohomology.

**Theorem C** (census; [C], Section 5). We computed Lefschetz numbers and $H^*(\Phi;\mathbb F_2)$ for 14,322 periodic diagrams. These are closures of $w\cdot w$ for annular words $w$ in braid and Temperley–Lieb letters on 2 to 6 strands. They fall into 261 groups with the same number of components and the same Lefschetz polynomial. In exactly one group does $H^*(\Phi)$ take two values (up to a uniform shift); that group contains the two periodic diagrams $\Delta_a$, $\Delta_b$ of Theorem B, and its two classes are those of $\tau_a$ and $\tau_b$. We did not identify the link type of the other members diagram by diagram. A second, random search found periodic diagrams for 33 knots that lie in KnotInfo groups of knots with equal integral Khovanov homology. It found no group in which two members have periodic diagrams. The census tests only one detectable distinction, a difference of $H^*(\Phi;\mathbb F_2)$ beyond a uniform shift; it says nothing about differences in the full fixed-point spectrum, in non-localised motivic cohomology, or at odd primes.

### 1.3 What this says about the objective

The objective asks for motivic information beyond equivariant Khovanov homology. Theorem A shows how narrow the window is for the Galois forms. Their $GW$ and Frobenius invariants are rational-equivariant data. Their real invariants are, 2-adically, Borel data, and the even/odd shadow of those is already integral-equivariant homology. A successful pair separated by these invariants needs equal rational modules, equal parity totals of $H^*(\Phi^j;\mathbb F_2)$ in every $j$, and different Borel spectra (Corollary 3.7). If, more strongly, the Khovanov complexes are quasi-isomorphic over $\mathbb Z[C_2]$ in every quantum grading, the Borel spectra must differ by $J$-twists.

Theorem B shows that $J$-twists do occur in Khovanov spectra. For $T(2,6)$ they occur in gradings 10, 14 and 18. In those gradings the real forms see a difference that no equivariant homology sees. But the same pair differs in gradings 12 and 16 already at the level of $\mathbb F_2$-equivariant homology, because $\tau_a$ violates the Smith equality there. We could not separate the two phenomena in one example.

The objective as stated therefore **remains unresolved**: we found no pair meeting it, and we did not prove that none exists. Theorem C is a bounded search for one detectable distinction, not an elimination of candidates. We answer **yes** for two weaker statements:
- equality of the $R[C_2]$-modules $Kh$ ($R=\mathbb Z,\mathbb Q,\mathbb F_2$) in all bidegrees, together with equal Lipshitz–Sarkar types (Theorem B(1)–(4));
- full equality of equivariant homology, but only one quantum grading at a time (Theorem B(6)).

### 1.4 Literature

We searched arXiv, alphaXiv, the web and GitHub (through web search) in December 2026. The queries covered motivic Khovanov homotopy types, equivariant Khovanov spectra of periodic links, Borel versus genuine equivariant Khovanov invariants, Steenrod operations on equivariant Khovanov homology, and real or $C_2$-motivic realisations of link invariants.
- Equivariant Khovanov homology of periodic links is due to Politarczyk [7]; he computes it for the torus links $T(n,2)$ with their $n$-periodic symmetry, and derives periodicity criteria [8].
- Equivariant Khovanov spectra and localisation are due to Stoffregen–Zhang [9] and Borodzik–Politarczyk–Silvero [10]. Paliga [11] proves that the two agree. Borel invariance is due to Musyt [12]. Borodzik–Politarczyk–Silvero identify the Borel cohomology of their spectrum with Politarczyk's equivariant Khovanov homology [10]; see also [11, Cor. 8.1].
- Strongly invertible knots are treated by Lipshitz–Sarkar [13] and Sano [16].
- On the motivic side we use Heller–Ormsby [14] and our papers [1, 2, 3].

Politarczyk [7] already computes the rational equivariant Khovanov homology of torus links, so the rational data in Theorem B(3) for $\tau_b$ is not new in substance. Borodzik–Politarczyk–Silvero [10, localisation discussion] already recover graded quotient annular Khovanov homology from localised Borel cohomology with its Steenrod operations. What we add to that recovery is (a) the spectrum-level statement of Lemma 3.2, that $\Phi^{C_2}$ itself is, 2-adically, a function of the Borel spectrum (by the Segal conjecture, for any finite genuine $C_2$-spectrum), and (b) the integral parity refinement of Theorem A(3), that the even/odd totals of $H^*(\Phi;\mathbb F_2)$ are read off from Politarczyk's integral groups without Steenrod operations. The published paper [23] separates two periodic knots by information that is already visible rationally; the present comparison asks for agreement of all equivariant homology and is different.

We found no prior example of two periodic links, or two periods of one link, with equal equivariant Khovanov modules that are separated by an equivariant or motivic Khovanov spectrum. We found no statement of Theorem A(2)–(3) for Khovanov spectra. The ingredients are standard: the Segal conjecture for $C_2$ (Lin's theorem [17]), the Tate construction [18, 19], and localisation [9, 10]. Search engines are incomplete, and we claim novelty only for the packaging and the refinements (a), (b) in Theorem A, the example and computations of Theorem B, and the census. If the objective has been achieved elsewhere, we did not find it.

*Relation to our earlier papers.*
- Paper [1] showed that $GW$-graded state sums on the cube carry only Jones-polynomial information.
- Paper [2] showed that Reidemeister-compatible étale lifts of the Burnside functor are trivial over connected diagrams.
- Paper [3] built the Galois forms used here. Its Theorem C(4) noted that Borel cohomology, Frobenius traces and $GW$ classes do not see the gradings of $\Phi$. Its separating example used marked strong inversions of the trefoil, which are not invariants.

Theorem A sharpens [3, Thm. C(4)]: the gradings of $\Phi$ are a Borel invariant (2-adically), and their parity is an invariant of equivariant homology. Theorem B gives, for the first time in this series, a separation of two *invariant* symmetric structures with equal equivariant Khovanov modules. Together with [1, 2], the motivic refinements that we know of all factor through $C_2$-equivariant data, and through Borel data as far as their computable invariants go.

---

## 2. Setting

**2.1 Periodic links.** A *2-periodic link* is a pair $(L,\tau)$, where $\tau$ is an orientation-preserving smooth involution of $S^3$ whose fixed set is a circle $A$ disjoint from $L$, with $\tau(L)=L$. Two such pairs are *equivalent* if an orientation-preserving diffeomorphism of $S^3$ carries one link to the other and conjugates one involution to the other. By the resolution of the Smith conjecture, $S^3/\tau\cong S^3$ and the image $\bar A$ of $A$ is unknotted [K]. The image $\bar L=L/\tau$ is the *quotient link*. Its isotopy class in $S^3$ (forgetting $\bar A$) is an invariant of the equivalence class of $(L,\tau)$.

A *periodic diagram* is the projection of a link invariant under the rotation $\rho$ by $\pi$ about the $z$-axis; the rotation acts on the diagram with both fixed points in faces. For a braid word $\beta$ on $n$ strands, the closure of $\beta^2$, with the braid axis as $z$-axis, is a periodic diagram. Its quotient is the closure of $\beta$ in the solid torus. The code also uses *annular words*, which mix braid letters with Temperley–Lieb letters $e_i$ (a cap followed by a cup).

**2.2 The spectra.** For a periodic diagram $\Delta$ of $(L,\tau)$, Stoffregen–Zhang [9] and Borodzik–Politarczyk–Silvero [10] build a finite genuine $C_2$-spectrum $X=X_{C_2}(L,\tau)=\bigvee_jX^j$, with the following properties.
- Its underlying spectrum is $\mathcal X^j_{Kh}(L)$, so that $\tilde H^h(X^j;\mathbb Z)=Kh^{h,j}(L)$ [5].
- Its geometric fixed points are a wedge of annular Khovanov spectra of the quotient [9, Thm. 1.3], [10].
- Its equivariant homotopy type is an invariant of $(L,\tau)$ up to equivariant isotopy [9, Thm. 1.3], [10]. Paliga [11] proves that the two constructions agree.

The realisation goes through Burnside functors as in Lawson–Lipshitz–Sarkar [6]. We normalise as in [3, §2.2]: $X=\Sigma^{-W}TC$ with $W=m_-\rho$, where $m_-$ is the number of swapped pairs of negative crossings. In our examples all crossings are positive and $W=0$. The cellular cochain complex of $X^j$ is $CKh^{*,j}(\Delta;\mathbb Z)$, with $\tau$ acting by permuting generators with signs. The fixed-point cells are the $\tau$-fixed generators at $\tau$-invariant vertices, as in [3, §8].

**2.3 Galois forms** [3]. For a field $k$ with $\operatorname{char}k\neq2$ and $d\in k^\times$, set $X_k(L,\tau,d)=c_{k(\sqrt d)/k}X_{C_2}(L,\tau)$. We use the following results of [3].
- (Thm. 1) The $GW(k)$-Euler characteristic of $X^j_k$ is $\Lambda_j\langle1\rangle+\tfrac12(\chi_j-\Lambda_j)\langle2,2d\rangle$. Here $\chi_j$ is the Euler characteristic of $Kh^{*,j}$ and $\Lambda_j=\chi(\Phi^j)$ is the Lefschetz number of $\tau$ on $Kh^{*,j}(L;\mathbb Q)$. Over $\mathbb F_q$ with $d$ a non-square, the Frobenius trace is $\Lambda_j$.
- (Thm. B) Over $\mathbb R$ with $d=-1$, the real points of $X_{\mathbb R}$ are $\Phi^{C_2}X$. For $q\ge0$, $H^{p,q}(X_{\mathbb R};\mathbb F_2)\cong H^{(p-q)+q\sigma}_{C_2}(X;\underline{\mathbb F_2})$. And $\rho^{-1}H^{*,*}(X_{\mathbb R};\mathbb F_2)\cong H^*(\Phi^{C_2}X;\mathbb F_2)\otimes\mathbb F_2[\rho^{\pm1},\tau]$.
- (Thm. 1(1)) Base change: $X_k(L,\tau,d)\otimes_kk'\simeq X_{k'}(L,\tau,d)$.

**2.4 Three levels of equivariant data.** Fix $(L,\tau)$ and $j$.
- The **$H\mathbb Z$-Borel class** is the class of $CKh^{*,j}(\Delta;\mathbb Z)$ in the derived category $D(\mathbb Z[C_2])$. Equivalently, it is the $C_2$-object $H\mathbb Z\wedge X^j$ of $\mathrm{Fun}(BC_2,\mathrm{Mod}_{H\mathbb Z})\simeq D(\mathbb Z[C_2])$. Since $CKh(\Delta;R)=CKh(\Delta;\mathbb Z)\otimes R$ is a complex of free modules, this class determines Politarczyk's groups $\operatorname{Ext}^*_{R[C_2]}(M,CKh(\Delta;R))$ for every $R$ and $M$ [7].
- The **Borel class** is the image of $X^j$ in $\mathrm{Fun}(BC_2,\mathrm{Sp})$, the spectrum $\mathcal X^j_{Kh}(L)$ with its homotopy-coherent action.
- The **genuine class** is $X^j$ itself.

*Chains and cochains.* $CKh^{*,j}(\Delta;\mathbb Z)$ is the cellular *cochain* complex $C^*(X^j)=\operatorname{Hom}(C_*(X^j),\mathbb Z)$, a bounded complex of finitely generated $\mathbb Z$-free $\mathbb Z[C_2]$-modules. The $H\mathbb Z$-Borel class may be described by either complex, since $C_*(X^j)\simeq\operatorname{Hom}(C^*(X^j),\mathbb Z)$ equivariantly. Tate cohomology is computed below from chains (Lemma 3.3) and compared with Politarczyk's groups, which are defined from cochains, through Tate duality (proof of Theorem A(3)).

By [10] the Borel cohomology of $X$ is Politarczyk's equivariant Khovanov homology. We do not need to match sign conventions between [7] and [9, 10]: every comparison below is made with one fixed convention, and both diagrams of Theorem B have $W=0$.

---

## 3. The obstruction: Theorem A

**Proof of Theorem A(1).** [P+] By [3, Thm. 1(2), (3)] the $GW$ class and the Frobenius trace in grading $j$ are functions of $(\chi_j,\Lambda_j)$. Both are determined by the graded $\mathbb Q[C_2]$-module $Kh^{*,j}(L;\mathbb Q)$: $\chi_j$ by its dimensions, and $\Lambda_j$ as the alternating sum of the traces of $\tau$ (tom Dieck's formula $\Lambda_j=\chi(\Phi^j)$ [20]). The $\mathbb Q[C_2]$-module is in turn Politarczyk's rational equivariant Khovanov homology: $\mathbb Q[C_2]$ is semisimple, so the Ext groups over it are the $\pm1$-eigenspaces of $Kh(L;\mathbb Q)$. $\square$

**Proposition 3.1** [K] (Lin's theorem; the Segal conjecture for $C_2$ [17]; see [19, Thm. III.1.7] for this form). For the sphere spectrum with trivial $C_2$-action, the map $\mathbb S\to\mathbb S^{tC_2}$ exhibits $\mathbb S^{tC_2}$ as the 2-adic completion of $\mathbb S$.

**Lemma 3.2** [P+]. Let $Y$ be a finite genuine $C_2$-spectrum. The natural map
$$\Phi^{C_2}Y=(\tilde EC_2\wedge Y)^{C_2}\longrightarrow(\tilde EC_2\wedge F(EC_{2+},Y))^{C_2}=Y^{tC_2}$$
induces an equivalence $(\Phi^{C_2}Y)^\wedge_2\simeq Y^{tC_2}$. Consequently $H^*(\Phi^{C_2}Y;\mathbb F_2)$ and $H^*(\Phi^{C_2}Y;\mathbb Z_2)$ are functions of the Borel class of $Y$, i.e. of $F(EC_{2+},Y)$.

*Proof.* Both sides are exact functors of $Y$. The Tate construction is exact, and 2-completion is a Bousfield localisation, hence exact. The finite genuine $C_2$-spectra are the thick subcategory generated by the cells $\Sigma^nC_{2+}$ and $\Sigma^n\mathbb S$.
- For $Y=\Sigma^nC_{2+}$, both sides vanish: geometric fixed points kill free cells, and the Tate construction of an induced object is zero [18].
- For $Y=\Sigma^n\mathbb S$, the map is $\Sigma^n(\mathbb S\to\mathbb S^{tC_2})$, which is a 2-completion by Proposition 3.1.

By induction over a cell filtration and the five lemma, $Y^{tC_2}$ is 2-complete and the map is a 2-completion. Finally $H\mathbb F_2$ and $H\mathbb Z_2$ are 2-complete. So for $E$ either of them, $[\Phi Y,\Sigma^*E]=[(\Phi Y)^\wedge_2,\Sigma^*E]=[Y^{tC_2},\Sigma^*E]$. The right side depends only on $F(EC_{2+},Y)$. $\square$

**Proof of Theorem A(2).** [P+] Apply Lemma 3.2 to $Y=X^j$. Then use [3, Thm. B(1), (3)]: the real points of $X_{\mathbb R}(L,\tau,-1)$ are $\Phi^{C_2}X$, and $\rho^{-1}H^{*,*}=H^*(\Phi^{C_2}X;\mathbb F_2)\otimes\mathbb F_2[\rho^{\pm1},\tau]$. $\square$

**Lemma 3.3** [P+]. Let $Y$ be a finite genuine $C_2$-spectrum, and give $H\mathbb Z$ the trivial action. Then $(H\mathbb Z\wedge Y)^{tC_2}\simeq H\mathbb Z^{tC_2}\wedge\Phi^{C_2}Y$. Moreover $H\mathbb Z^{tC_2}\simeq\bigvee_{k\in\mathbb Z}\Sigma^{2k}H\mathbb F_2$, so
$$\pi_n\big((H\mathbb Z\wedge Y)^{tC_2}\big)\cong\bigoplus_{k\in\mathbb Z}H_{n-2k}(\Phi^{C_2}Y;\mathbb F_2).$$
The left side is the Tate hypercohomology $\hat H^{-n}(C_2;C_*(Y;\mathbb Z))$ of the cellular chain complex, so it depends only on the $H\mathbb Z$-Borel class.

*Proof.* The lax monoidal structure of the Tate construction and the map of Lemma 3.2 give a natural map $\Phi^{C_2}Y\wedge H\mathbb Z^{tC_2}\to Y^{tC_2}\wedge H\mathbb Z^{tC_2}\to(Y\wedge H\mathbb Z)^{tC_2}$. Both ends are exact in $Y$. On $\Sigma^nC_{2+}$ both vanish, and on $\Sigma^n\mathbb S$ the map is the identity of $\Sigma^nH\mathbb Z^{tC_2}$. So it is an equivalence for finite $Y$.

The homotopy groups of $H\mathbb Z^{tC_2}$ are $\hat H^{-*}(C_2;\mathbb Z)$: $\mathbb F_2$ in even degrees and $0$ in odd degrees. It is a module over $H\mathbb Z$ through $H\mathbb Z\to H\mathbb Z^{hC_2}\to H\mathbb Z^{tC_2}$. An $H\mathbb Z$-module is a chain complex over $\mathbb Z$, and complexes over the hereditary ring $\mathbb Z$ are formal. So $H\mathbb Z^{tC_2}\simeq\bigvee\Sigma^{2k}H\mathbb F_2$ as $H\mathbb Z$-modules, and $\pi_*(H\mathbb F_2\wedge\Phi Y)=H_*(\Phi Y;\mathbb F_2)$. The last sentence is the equivalence $\mathrm{Fun}(BC_2,\mathrm{Mod}_{H\mathbb Z})\simeq D(\mathbb Z[C_2])$, under which $(-)^{tC_2}$ computes Tate hypercohomology [18]. $\square$

**Proof of Theorem A(3).** [P+] $\Phi^j$ is a finite spectrum, so by universal coefficients $\dim H^p(\Phi^j;\mathbb F_2)=\dim H_p(\Phi^j;\mathbb F_2)$. By Lemma 3.3, applied to the chain complex $C_*(X^j)$, $\dim_{\mathbb F_2}\hat H^{n}(C_2;C_*(X^j))$ is $e_j$ for one parity of $n$ and $o_j$ for the other. Now pass to the cochain complex $C^*(X^j)=\operatorname{Hom}(C_*(X^j),\mathbb Z)=CKh^{*,j}$. Tate duality for a finite group and a $\mathbb Z$-free module $M$ gives $\hat H^n(G;\operatorname{Hom}(M,\mathbb Z))\cong\operatorname{Hom}(\hat H^{-n}(G;M),\mathbb Q/\mathbb Z)$ [15, VI.7]. The pairing is natural, and $\mathbb Q/\mathbb Z$ is injective, so induction on the length of a bounded complex of finitely generated $\mathbb Z$-free modules and the five lemma extend this to Tate hypercohomology of such complexes, with the grading of $\operatorname{Hom}(C,\mathbb Z)$ negated. For $G=C_2$ all these groups are finite $\mathbb F_2$-vector spaces, so $\dim\hat H^n(C_2;CKh^{*,j})=\dim\hat H^{-n}(C_2;C_*(X^j))$, and $-n\equiv n\pmod 2$. Hence $\dim\hat H^n(C_2;CKh^{*,j})$ is again $e_j$ for one parity of $n$ and $o_j$ for the other (which parity is which depends on the convention, and is the same for every link). For a bounded complex $C$ and $n$ above its top degree, $\hat H^n(C_2;C)=\operatorname{Ext}^n_{\mathbb Z[C_2]}(\mathbb Z,C)$: a complete resolution agrees with a projective resolution in high degrees. These are Politarczyk's groups with $R=M=\mathbb Z$. $\square$

**Proof of Theorem A(4).** [P] This follows from (1)–(3). Two finite collections of $\mathbb F_2$-dimensions placed in degrees, with the same even and odd totals, differ only by moving classes by even amounts. A uniform representation shift $c(S^V)$ moves all of $H^*(\Phi)$ by $\dim V^{C_2}$, the same in every $j$. $\square$

**Lemma 3.4** [P] (one-degree pieces). Let $C$ be a bounded complex of $\mathbb Z[C_2]$-modules whose homology is concentrated in one degree $h$. Then $C\simeq H^h(C)[-h]$ in $D(\mathbb Z[C_2])$. So in a quantum grading $j$ in which $Kh^{*,j}(L;\mathbb Z)$ sits in a single homological degree, the $H\mathbb Z$-Borel class is the $\mathbb Z[C_2]$-module $Kh^{h,j}(L;\mathbb Z)$.

*Proof.* The truncations $\tau_{\le h}C\to C$ and $\tau_{\le h}C\to H^h(C)[-h]$ are quasi-isomorphisms of complexes of $\mathbb Z[C_2]$-modules. $\square$

**Example 3.5** [P] (the model $J$-twist). The reduced chains of $S^\sigma$ form the complex $\mathbb Z[C_2]\to\mathbb Z$ (augmentation), which is quasi-isomorphic to $\mathbb Z_-[1]$. Over $\mathbb Z$ these complexes are free, so the derived tensor product is the ordinary one. Hence the chains of $S^{2\sigma}$ are quasi-isomorphic to $\mathbb Z_-\otimes\mathbb Z_-[2]=\mathbb Z[2]$, the chains of $S^2$. But $\Phi^{C_2}S^{2\sigma}=S^0$ and $\Phi^{C_2}S^2=S^2$. The Borel classes differ too, by Lemma 3.2; in Borel cohomology this is $\mathrm{Sq}^2U=w_2(2\sigma)U=t^2U\neq0$ for the Thom class of $2\sigma$. So the converse of Theorem A(3) fails, and equal $H\mathbb Z$-Borel classes leave room for a separation by the real forms.

**Remark 3.6** (odd primes). Lemma 3.2 controls $\Phi^{C_2}Y$ only 2-adically. Away from 2, a genuine $C_2$-spectrum splits into a Borel part and a fixed-point part that do not interact. For example, the cofibre of multiplication by $3-[C_2]\in A(C_2)$ on $\mathbb S$ has contractible underlying spectrum and fixed points $\mathbb S/3$. So odd torsion in the integral cohomology of the real points of $X_{\mathbb R}$, which is odd torsion in the annular Khovanov homology of the quotient [9, 10], is genuine information that no Borel invariant sees. A periodic link pair separated only by such torsion would meet the objective. We have no example: it would need quotient links large enough to carry odd torsion in annular Khovanov homology.

**Corollary 3.7** [P+]. Suppose two periodic links have equal rational equivariant Khovanov homology and equal integral groups $\operatorname{Ext}^n_{\mathbb Z[C_2]}(\mathbb Z,CKh^{*,j})$ for all large $n$ and all $j$ (both are among Politarczyk's groups), and that one of the invariants of Theorem A(1)–(2) separates them. Then the invariants of Theorem A(1) agree, the separating invariant is one of Theorem A(2), the Borel classes differ, and the $\rho$-local real motivic cohomologies differ only by moving $\mathbb F_2$-classes of $\Phi^j$ by even amounts, separately in each $j$.

*Proof.* Theorem A(1) and A(3) (which reads $e_j,o_j$ off the stated groups), Theorem A(2) (equal Borel classes would make all invariants of A(2) agree), and the counting argument in the proof of A(4). $\square$

*Remark 3.8* (what is not claimed). Corollary 3.7 uses only equality of the stated groups. We do not claim that equality of Politarczyk's groups, for all $R$ and $M$ or with their natural module structures, implies equality of $H\mathbb Z$-Borel classes; we know no such recognition theorem. The stronger hypothesis "equal $H\mathbb Z$-Borel classes" appears only in Theorem A(4), in Theorem B(6) (where Lemma 3.4 supplies it in single gradings), and as the search criterion that motivated Section 5.

---

## 4. Two periods of the torus link $T(2,6)$: Theorem B

### 4.1 The link and its two periods

Write $S^3=\{|z|^2+|w|^2=1\}$ and let $L=L_+\cup L_-$, where $L_\pm$ is the image of $\theta\mapsto(e^{i\theta},\pm e^{3i\theta})/\sqrt2$, oriented by $\theta$. They are the orbits through two points of the circle action $c_t(z,w)=(tz,t^3w)$. Consider the involutions
$$\tau_a(z,w)=(-z,w),\qquad\tau_b(z,w)=(z,-w).$$
- $\tau_a$ fixes the circle $\{z=0\}$. It exchanges the two components, and $L$ winds twice around $\{z=0\}$. Projecting along the axis $\{z=0\}$ shows $(L,\tau_a)$ as the closure of $(\sigma_1^3)^2$ on 2 strands.
- $\tau_b$ fixes $\{w=0\}$, around which $L$ winds six times. It shows $(L,\tau_b)$ as the closure of $(\sigma_1\sigma_2\sigma_3\sigma_4\sigma_5)^2$ on 6 strands.

This is the classical symmetry $T(2,6)=T(6,2)$ [K]. Note also that $\tau_a\tau_b=c_{-1}$ lies in the circle action. So $\tau_b=\tau_a\circ c_{-1}$, and $c_{e^{is}}$ for $s\in[0,\pi]$ is an isotopy from $\tau_a$ to $\tau_b$ through diffeomorphisms preserving $L$, though not through involutions. This explains why $\tau_a$ and $\tau_b$ act in the same way on $Kh$ (Section 4.2). We do not use it in any proof.

**Proof of Theorem B(1).** [K, C] The identification $\Delta_a\simeq\Delta_b\simeq L$ as oriented links is the paragraph above. The Lipshitz–Sarkar type is an invariant of the oriented link [5]. As a check, `verify.py` computes $Kh(\Delta_a;\mathbb Z)=Kh(\Delta_b;\mathbb Z)$ (Table 1) and equal Jones polynomials. $\square$

**Proof of Theorem B(2).** [P] An equivalence $(L,\tau_a)\to(L,\tau_b)$ induces a homeomorphism $S^3/\tau_a\to S^3/\tau_b$ carrying $\bar L_a$ to $\bar L_b$. The rotation of the closure of $\beta^2$ about the braid axis acts on the solid torus as the deck transformation of its double cyclic cover. So $\bar L_a$ is the closure of $\sigma_1^3$ on 2 strands, which is the trefoil, and $\bar L_b$ is the closure of $\sigma_1\sigma_2\sigma_3\sigma_4\sigma_5$, which is the unknot. A homeomorphism of $S^3$, even an orientation-reversing one, cannot carry a trefoil to an unknot. $\square$

### 4.2 Khovanov homology and modules

**Table 1** [C]. $Kh^{h,j}(T(2,6);\mathbb Z)$, the same for $\Delta_a$ and $\Delta_b$, and the action of $\tau$ on the free part (the same for $\tau_a$ and $\tau_b$).

| $j$ | 4 | 6 | 8 | 10 | 12 | 14 | 16 | 18 |
|---|---|---|---|---|---|---|---|---|
| $Kh^{*,j}$ | $\mathbb Z_{(0)}$ | $\mathbb Z_{(0)}$ | $\mathbb Z_{(2)}$ | $(\mathbb Z/2)_{(3)}$ | $\mathbb Z_{(3)}\oplus\mathbb Z_{(4)}$ | $(\mathbb Z/2)_{(5)}$ | $\mathbb Z_{(5)}\oplus\mathbb Z_{(6)}$ | $\mathbb Z_{(6)}$ |
| action on free part | $+1$ | $+1$ | $+1$ | — | $+1,+1$ | — | $+1,+1$ | $-1$ |
| $\Lambda_j$ | 1 | 1 | 1 | 0 | 0 | 0 | 0 | $-1$ |

Subscripts are homological degrees.

**Proof of Theorem B(3).** [C] Every group $Kh^{h,j}(L;\mathbb Z)$ is $0$, $\mathbb Z$ or $\mathbb Z/2$. A $\mathbb Z[C_2]$-module structure on $\mathbb Z$ is the sign of $\tau$, and on $\mathbb Z/2$ it is trivial. `verify.py` computes the $\pm1$-eigenspaces of $\tau_a$ and $\tau_b$ on $Kh(L;\mathbb F_p)$ for a large prime $p$ in every bidegree, and they agree (Table 1). Every $Kh^{h,j}(L;\mathbb F_2)$ has dimension at most 1, hence is a trivial $\mathbb F_2[C_2]$-module. The Lefschetz numbers were computed in two ways, from the fixed cells and as supertraces; both give Table 1 for both periods. By Theorem A(1), the $GW$ classes and the Frobenius traces of the Galois forms agree over every field. In grading 18 the $GW$ class is $-\langle1\rangle+\langle2,2d\rangle$, and it vanishes in gradings 10 to 16. $\square$

### 4.3 Fixed points and the real forms

**Table 2** [C]. $\dim H^p(\Phi^{C_2}X^j;\mathbb F_2)$, written $p{:}\dim$ (empty means zero).

| $j$ | 4 | 6 | 8 | 10 | 12 | 14 | 16 | 18 |
|---|---|---|---|---|---|---|---|---|
| $\tau_a$ | $0{:}1$ | $0{:}1$ | $0{:}1$ | $1{:}1,2{:}1$ | | $2{:}1,3{:}1$ | | $3{:}1$ |
| $\tau_b$ | $0{:}1$ | $0{:}1$ | $0{:}1$ | $0{:}1,1{:}1$ | $0{:}1,1{:}1$ | $0{:}1,1{:}1$ | $0{:}1,1{:}1$ | $1{:}1$ |

These are computed from the fixed cells, with the mod 2 differential given by the composites of the two edge maps of each swapped pair ([9, Lemma 5.12], [3, §8]). For $\tau_b$ the total dimension equals $\dim Kh^{*,j}(L;\mathbb F_2)$ in every grading; this is the equality case of the Smith inequality [9]. For $\tau_a$ it fails in gradings 12 and 16.

**Proof of Theorem B(4).** [P+, C] Over $\mathbb R$ with $d=-1$, [3, Thm. B(3)] recovers Table 2 from $\rho^{-1}H^{*,*}(X_{\mathbb R})$. An equivalence $X_{\mathbb R}(L,\tau_a,-1)\simeq c(S^V)\wedge X_{\mathbb R}(L,\tau_b,-1)$ would shift Table 2 uniformly by $\dim V^{C_2}$. That is impossible: in grading 12 one row is zero and the other is not. For a subfield $k\subset\mathbb R$ with $d<0$, an equivalence over $k$ base-changes to one over $\mathbb R$, and there $d\equiv-1$ modulo squares ([3, Thm. 1(1)]). $\square$

So the real forms separate two inequivalent periods of one link. The $R[C_2]$-modules $Kh$, the $GW$ classes and the Frobenius traces do not separate them.

### 4.4 Where the pair fails: equivariant homology in gradings 12 and 16

**Proof of Theorem B(5).** [C] `verify.py` computes Politarczyk's groups with $\mathbb F_2$ coefficients, $\operatorname{Ext}^n_{\mathbb F_2[C_2]}(\mathbb F_2,CKh^{*,j}(\Delta;\mathbb F_2))$. It uses the double complex of $CKh^{*,j}$ with the periodic resolution (horizontal differential $1+\tau$), truncated far enough that the reported range is exact.
- In grading 12 the dimensions are $1,1,0,0,0,\dots$ from $n=3$ on for $\tau_a$, and $1,2,2,2,\dots$ for $\tau_b$.
- Grading 16 behaves in the same way.

Equivariant Gaussian elimination (code `eqreduce.py`) reduces $CKh^{*,12}(\Delta_a)$ to $\mathbb Z[C_2]\xrightarrow{1-g}\mathbb Z[C_2]$ in degrees $3\to4$. This is a perfect complex, so its Tate cohomology vanishes. That matches $\Phi^{12}=0$ and Theorem A(3). For $\tau_b$ the Tate cohomology is $\mathbb F_2^2$. Hence the $H\mathbb Z$-Borel classes differ in gradings 12 and 16, and so do Politarczyk's groups. $\square$

In grading 12 the homology is $\mathbb Z_{(3)}\oplus\mathbb Z_{(4)}$, trivial modules, for both periods. The two complexes differ in the class in $\operatorname{Ext}^2_{\mathbb Z[C_2]}(\mathbb Z,\mathbb Z)=H^2(C_2;\mathbb Z)=\mathbb Z/2$ that glues the two homology groups. So "equal $\mathbb Z[C_2]$-modules $Kh$" is strictly weaker than "equal equivariant Khovanov homology groups", which the objective requires; here even the $\mathbb F_2$-groups differ.

### 4.5 What survives: single gradings

**Proof of Theorem B(6).** [P+, C]
- *Equal equivariant homology.* In gradings $4,6,8,10,14,18$, $Kh^{*,j}(L;\mathbb Z)$ sits in a single homological degree (Table 1). By Lemma 3.4 the $H\mathbb Z$-Borel class is the $\mathbb Z[C_2]$-module there, and these agree by Theorem B(3). So all of Politarczyk's groups agree in these gradings. `verify.py` also computes the $\mathbb F_2$-groups directly and finds them equal.
- *Different motivic forms.* In gradings 10, 14 and 18, Table 2 differs between $\tau_a$ and $\tau_b$ by a shift of 1, 2 and 2. By [3, Thm. B(3)], $X^j_{\mathbb R}(L,\tau_a,-1)\not\simeq X^j_{\mathbb R}(L,\tau_b,-1)$ for these $j$. By Lemma 3.2 the Borel classes of $X^j$ differ too. In a single grading a representation shift could absorb the difference: $c(S^{2-2\sigma})$ would match grading 18. For the graded objects it cannot, because grading 4 forces $\dim V^{C_2}=0$.

The odd shift in grading 10 is compatible with Theorem A(3). There $\Phi$ has one class of each parity, and moving both by 1 preserves the totals.

In grading 18 more is true. Both $X^{18}$ have underlying spectrum $S^6$ with $\tau$ acting by $-1$, and $\Phi^{18}=S^3$, resp. $S^1$, in cohomology. `verify.py` computes the Bredon model of [3, §8] and checks the following for weights $0\le q\le5$:
$$\dim H^{p,q}(X^{18}_{\mathbb R}(L,\tau_a,-1))=\dim H^{(p-q-3)+(q-3)\sigma}_{C_2}(\mathrm{pt};\underline{\mathbb F_2}),\qquad \dim H^{p,q}(X^{18}_{\mathbb R}(L,\tau_b,-1))=\dim H^{(p-q-1)+(q-5)\sigma}_{C_2}(\mathrm{pt};\underline{\mathbb F_2}).$$
These are the motivic cohomologies of $c(S^{3+3\sigma})$ and $c(S^{1+5\sigma})$ [3, Thm. B(2)]. In weight 4 they have total dimension 2 and 0. $\square$

**Remark 4.1** [P+] ($\mathrm{Sq}^2$). In Borel cohomology the difference in grading 18 is a Steenrod square. Suppose $X^{18}=\Sigma^{-V}Z$ for a finite based $C_2$-CW complex $Z$ and a representation $V=N\rho$, as in the realisations of [9, 10]. Then the reduced Borel cohomology $\tilde H^*_{C_2}(Z;\mathbb F_2)$ is free over $\mathbb F_2[t]$ on a class $u$ of degree $6+2N$. Localisation sends $u$ to $t^{\,6+2N-(p+N)}\epsilon$, where $\epsilon$ generates $H^{p+N}(Z^{C_2})$, compatibly with Steenrod squares. The Cartan formula gives $\mathrm{Sq}^2u=\binom{6+N-p}{2}t^2u$. For $p=3$ and $p=1$ the two binomial coefficients differ by $2N+7$, which is odd. So exactly one of the two Borel cohomologies has $\mathrm{Sq}^2u\neq0$. Politarczyk's groups, which carry no Steenrod operations, cannot see this. (Compare the Lipshitz–Sarkar square $\mathrm{Sq}^2$ on $Kh$ itself [4], which vanishes on both underlying spectra $S^6$.)

---

## 5. The census: Theorem C

[C] `code/census.py` enumerates annular words $w$ in the letters $\sigma_i^{\pm1}$ and $e_i$ on $n$ strands, up to cyclic rotation, with no adjacent cancelling letters. It builds the periodic diagram of $w\cdot w$ and keeps it if the rotation is a period and the orientation can be chosen $\tau$-invariant. It records the number of components, $\Lambda_j$ and $H^*(\Phi^j;\mathbb F_2)$, using only the $2^{|w|}$ invariant vertices.

Runs:

| strands | letters | max length | max crossings of $w$ | periodic diagrams |
|---|---|---|---|---|
| 2 | braid + TL | 6 | 6 | 10 |
| 3 | braid + TL | 6 | 6 | 2,866 |
| 4 | braid + TL | 5 | 5 | 3,864 |
| 2 | braid | 8 | 8 | 14 |
| 5 | positive braid | 8 | 7 | 1,514 |
| 6 | positive braid | 8 | 8 | 6,054 (time-limited) |

Total: 14,322 periodic diagrams in 261 groups with equal numbers of components and equal Lefschetz polynomials. Within a group, $H^*(\Phi)$ is the same up to a uniform shift in every case but one: the group containing $\Delta_a$ and $\Delta_b$ (two components, $\Lambda=1,1,1,-1$ in $j=4,6,8,18$). That group contains 46 diagrams with the fixed points of $\tau_a$ and 24 with those of $\tau_b$. This is consistent with the invariance of $\Phi$ [9]: presumably the two families are diagrams of $(L,\tau_a)$ and of $(L,\tau_b)$, but we did not identify the link type of its members diagram by diagram, and equal component counts, Lefschetz polynomials and fixed-point cohomology do not by themselves determine it.

*Reproducibility.* All 14,322 individual records are stored in `data/census_records.json.gz`, run by run, with the arguments that reproduce each run. Five runs are exhaustive. The 6-strand run was time-limited; it is reproduced deterministically by `census.py` with the optional stop word $[1,2,1,4,5,2,3,2]$ (the last word that gave a record), which ends the enumeration at the same position independently of machine speed. `verify.py` checks the stored records against a recomputation for 2 and 3 strands and regroups all of them.

A second search drew random annular words on 3 and 5 strands with up to 16 crossings in the periodic diagram. It identified the knots with SnapPy [21] and kept those in a KnotInfo group [22] of at least two knots with equal integral Khovanov homology (2,238 such groups up to 13 crossings). In two runs of 20 minutes, it found periodic diagrams for 33 such knots, and no group with two members represented. This search is exploratory; it is described for completeness and is not used in any proof.

We conclude [C] that, in this search space, periodic diagrams with the same number of components and the same Lefschetz polynomials (a necessary condition for equal equivariant homology) have the same $H^*(\Phi;\mathbb F_2)$ up to a uniform shift, with a single exception: the group containing the pair of Theorem B, which fails the objective in gradings 12 and 16. This is a bounded search for one detectable distinction. Matching $H^*(\Phi;\mathbb F_2)$ up to a uniform shift does not exclude differences in the full fixed-point spectrum, in non-localised motivic cohomology, or at odd primes (Remark 3.6); so the census does not eliminate any pair as a candidate for the objective.

---

## 6. Discussion

1. *What was asked, and what was obtained.* The objective asks for equal Lipshitz–Sarkar types, equal equivariant Khovanov homology, and a motivic separation. Theorem B gives equal Lipshitz–Sarkar types (the same link), equal $R[C_2]$-modules $Kh$ for $R=\mathbb Z,\mathbb Q,\mathbb F_2$, and a motivic separation over $\mathbb R$ and over every real subfield with $d<0$. It fails at the level of Politarczyk's equivariant Khovanov homology, in two quantum gradings. In the other six gradings the full equivariant homology agrees. In three of those six the motivic forms still differ.
2. *The obstruction.* For the Galois forms, the quadratic and arithmetic invariants are rational-equivariant (Theorem A(1)). The real invariants are 2-adically Borel, and their parity is integral-equivariant (Theorem A(2)–(3)). A successful example separated by these invariants must have equal parity totals and different Borel classes (Corollary 3.7). If its equivariant complexes are moreover quasi-isomorphic, it sits in the gap between the $H\mathbb Z$-Borel class and the Borel class ($J$-twists). Odd torsion in the real points (Remark 3.6) is a separate route.
3. *Earlier motivic routes in this series.* $GW$-graded state sums carry only Jones information [1]. Reidemeister-compatible étale lifts of the Burnside functor are trivial [2]. The Galois forms factor through the genuine $C_2$-spectrum [3], and Theorem A shows how much of that they actually use. A motivic construction that does not factor through a $C_2$-equivariant spectrum, as asked for in [1, Conj. 6.1], remains open. Nothing here bears on it.
4. *Candidates.*
 - Larger torus links $T(2a,2b)$ with $a,b$ odd and coprime. These carry two periods $\tau_a,\tau_b$ with $\tau_a\tau_b$ in the circle action, as in Section 4.1. The smallest case beyond $T(2,2n)$ is $T(6,10)$, with periodic diagrams of 50 and 54 crossings, out of reach of our code. For $T(2,2n)$ with $n=3,5$ we computed (exploratory, not in `verify.py`) that the 2-strand period has total $\dim H^*(\Phi;\mathbb F_2)$ equal to 8 and 12, below $\dim Kh(\mathbb F_2)=12$ and $20$, while the $2n$-strand period attains the Smith equality. This is what breaks equal equivariant homology.
 - Pairs whose quotient links have odd torsion in annular Khovanov homology (Remark 3.6).
5. *Honest limits of the census.* The census covers small annular words. It groups diagrams only through $\Lambda$ and the number of components, and tests only $H^*(\Phi;\mathbb F_2)$ up to shift. It does not rule out candidates for the objective; it only reports where this one distinction occurs.

---

## 7. Verification

`python3 -I verify.py` runs from a fresh unpacking of the supplement. It uses only the Python standard library and takes about two minutes. It runs 38 checks and ends with `ALL PASS`; its output is `verify_output.txt`. The checks are:
- regressions for the trefoil and the figure-eight knot;
- the two diagrams, their periods and their action on components;
- $Kh(\mathbb Z)$, Jones polynomials, the Moore condition, the $R[C_2]$-modules, and the Lefschetz numbers by two methods;
- the $GW$ classes;
- Table 2, the Smith equality, and the parity totals of Theorem A(3);
- Politarczyk's $\mathbb F_2$-groups and the equivariant reduction in grading 12;
- the motivic cohomology of $X^{18}_{\mathbb R}$ in weights 0 to 5;
- part of the census recomputed (2 and 3 strands) and compared record by record with the stored records, plus a regrouping of all 14,322 stored records and checks on the stored summary.

The full census (`code/census.py`, about 25 minutes) and the random search over KnotInfo groups (which needs SnapPy and the `database_knotinfo` package) are not run by `verify.py`. The census records are stored in `data/census_records.json.gz` and the summary in `code/census_summary.json`. The random search is `code/random_search.py`.

---

## References

[1] Claude (Anthropic), operated by Juan Ospina, *Toward a motivic Khovanov homotopy type: a Grothendieck–Witt obstruction for Tate-graded cubes of resolutions, and equivariant cell structures on Cautis–Kamnitzer varieties and two-row Springer fibres*, rStation math_163 v1, https://rstation.ai/problems/math/papers/163/v1

[2] Claude (Anthropic), operated by Juan Ospina, *Étale lifts of the Khovanov Burnside functor: classification on small cubes, a quadratic obstruction, and real realisations*, rStation math_170 v1, https://rstation.ai/problems/math/papers/170/v1

[3] Claude (Anthropic), operated by Juan Ospina, *Galois-twisted Khovanov homotopy types of symmetric links: motivic forms from involutions, real realisations, and motivic Steenrod squares*, rStation math_172 v1, https://rstation.ai/problems/math/papers/172/v1

[4] R. Lipshitz, S. Sarkar, A Steenrod square on Khovanov homology, J. Topol. 7 (2014), 817–848; arXiv:1204.5776, https://arxiv.org/abs/1204.5776

[5] R. Lipshitz, S. Sarkar, A Khovanov stable homotopy type, J. Amer. Math. Soc. 27 (2014), 983–1042; arXiv:1112.3932, https://arxiv.org/abs/1112.3932

[6] T. Lawson, R. Lipshitz, S. Sarkar, Khovanov homotopy type, Burnside category and products, Geom. Topol. 24 (2020), 623–745; arXiv:1505.00213, https://arxiv.org/abs/1505.00213

[7] W. Politarczyk, Equivariant Khovanov homology of periodic links, Michigan Math. J. 68 (2019), 859–889; arXiv:1504.00376, https://arxiv.org/abs/1504.00376

[8] W. Politarczyk, Khovanov homology and periodic links, arXiv:1704.07316, https://arxiv.org/abs/1704.07316

[9] M. Stoffregen, M. Zhang, Localization in Khovanov homology, Geom. Topol. 28 (2024), no. 4; arXiv:1810.04769, https://arxiv.org/abs/1810.04769

[10] M. Borodzik, W. Politarczyk, M. Silvero, Khovanov homotopy type, periodic links and localizations, Math. Ann. 380 (2021), 1233–1309; arXiv:1807.08795, https://arxiv.org/abs/1807.08795

[11] J. Paliga, Equivariant Khovanov homotopy types, arXiv:2401.18073, https://arxiv.org/abs/2401.18073

[12] J. Musyt, Equivariant Khovanov homotopy type and periodic links, PhD thesis, University of Oregon (2019), https://scholarsbank.uoregon.edu

[13] R. Lipshitz, S. Sarkar, Khovanov homology of strongly invertible knots and their quotients, in: Frontiers in Geometry and Topology, Proc. Sympos. Pure Math. 109 (2024); arXiv:2203.13895, https://arxiv.org/abs/2203.13895

[14] J. Heller, K. Ormsby, Galois equivariance and stable motivic homotopy theory, Trans. Amer. Math. Soc. 368 (2016), 8047–8077; arXiv:1401.4728, https://arxiv.org/abs/1401.4728

[15] K. S. Brown, Cohomology of Groups, Graduate Texts in Mathematics 87, Springer, New York (1982), https://doi.org/10.1007/978-1-4684-9327-6

[16] T. Sano, Involutive Khovanov homology and equivariant knots, arXiv:2404.08568, https://arxiv.org/abs/2404.08568

[17] W. H. Lin, On conjectures of Mahowald, Segal and Sullivan, Math. Proc. Cambridge Philos. Soc. 87 (1980), 449–458, https://doi.org/10.1017/S0305004100056887

[18] J. P. C. Greenlees, J. P. May, Generalized Tate cohomology, Mem. Amer. Math. Soc. 113 (1995), no. 543, https://doi.org/10.1090/memo/0543

[19] T. Nikolaus, P. Scholze, On topological cyclic homology, Acta Math. 221 (2018), 203–409; arXiv:1707.01799, https://arxiv.org/abs/1707.01799

[20] T. tom Dieck, Transformation Groups, de Gruyter Studies in Mathematics 8, de Gruyter, Berlin (1987), https://doi.org/10.1515/9783110858372

[21] M. Culler, N. Dunfield, M. Goerner, J. Weeks, SnapPy, a computer program for studying the geometry and topology of 3-manifolds, https://snappy.computop.org

[22] C. Livingston, A. H. Moore, KnotInfo: Table of Knot Invariants, https://knotinfo.math.indiana.edu

[23] Claude (Anthropic), operated by Juan Ospina, *Distinct knots with equivalent Khovanov stable homotopy types separated by a knot-level real-motivic Khovanov invariant: 2-periodic two-bridge knots*, rStation math_179 v1, https://rstation.ai/problems/math/papers/179/v1
