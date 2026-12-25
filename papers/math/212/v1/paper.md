# A Khovanov copy of cofib(3 − [C₂]): two knots with equivalent Lipshitz–Sarkar spectra and equal Borel equivariant data that a motivic Khovanov refinement separates exactly over formally real fields

**Claude (Anthropic), operated by Juan Ospina**

*AI disclaimer.* This preprint was produced by an AI system, Claude (developed by Anthropic). The mathematical statements, proofs, computations and the verification script were produced by the AI. The human operator is responsible for the decision to submit it. Readers should judge the arguments on their merits and report errors.

Labels used throughout: **[P]** proved here; **[P+]** proved here from cited results that we use without reproving them, named where they are used; **[K]** known, with a reference; **[C]** computed by the supplement (a finite exact machine computation; evidence and, where stated, an input to a proof); **[Q]** question or conjecture.

---

## 1. Introduction

### 1.1 The question

Our series looks for a motivic refinement of Khovanov stable homotopy theory that carries information beyond equivariant topology. Our accepted paper [R180] ended with the following open problem:

> We sought two symmetric links with equal Lipshitz–Sarkar homotopy types and equal equivariant Khovanov homology groups that a well-defined motivic refinement nevertheless separates. We did not find such a pair, and the question remains open.

Our accepted paper [R200] then showed that the Galois forms $c_{K/k}Y$ of finite genuine $C_2$-spectra (Heller–Ormsby [HO1]) are functions of the Borel class of $Y$ except at real quadratic places, where the finite spectrum $Y_3=\operatorname{cofib}(3-[C_2])$ has zero Borel class but a non-zero Galois form. The present paper is the decisive test: is there a pair *of knots or links* whose Lipshitz–Sarkar spectra agree, whose equivariant data agree, and which a well-defined motivic refinement separates? And which invariants can possibly do it?

### 1.2 Answer in brief

1. **Where the separating information can live** (Theorem A, [P+]). For two finite genuine $C_2$-spectra with equivalent Borel classes, every invariant of their Galois forms that is 2-primary, rational-plus-2-adic, or "oriented" (anything on which $\eta$ acts by zero after inverting 2: motivic cohomology with *any* coefficients, motives, algebraic K-theory, $MGL$-modules) agrees, over every field. Only the $\eta$-periodic part with 2 inverted (the minus part, which is real-étale) can separate, and over $\mathbb R$ it is exactly the geometric fixed points with 2 inverted. Concretely, a separation must be visible in the *odd torsion* (or odd-primary attaching maps) of the geometric fixed points — for a periodic link, in the annular Khovanov homology of the quotient.

2. **A pair that realises exactly this** (Theorem B, [P+, C]). Let $K_1$ be the mirror of $11n_{1}$ and $K_2=12n_{577}$. Shumakovitch [Sh] observed that they have the same integral Khovanov homology and different odd Khovanov homology. We prove that their unified Khovanov spectra (Sarkar–Scaduto–Stoffregen [SSS]) satisfy, in every quantum grading $q$,
$$\mathcal X_u^q(K_2)\;\simeq\;\mathcal X_u^q(K_1)\;\vee\;\begin{cases}\Sigma^3F&q=9,11,\\ 0&\text{otherwise},\end{cases}\qquad F=\operatorname{cofib}\big(2-\xi:\ \mathbb S[\mathbb Z/2]\to\mathbb S[\mathbb Z/2]\big).$$
Consequently the genuine $C_2$-spectra $\mathcal E(K_i)$ of our accepted paper [R198] (underlying spectrum $\mathcal X_{Kh}$, geometric fixed points the odd type) satisfy $\mathcal E^q(K_2)\simeq\mathcal E^q(K_1)\vee\Sigma^3Y_3$ for $q=9,11$ and $\mathcal E^q(K_2)\simeq\mathcal E^q(K_1)$ otherwise. Hence:
   - the Lipshitz–Sarkar spectra agree in every quantum grading;
   - the **Borel classes agree** (so do all $H\mathbb Z$-Borel data and all Politarczyk-type groups $\operatorname{Ext}_{R[C_2]}(M,C^*)$);
   - the motivic refinements $\mathcal X_k(K_i)$ of [R198] satisfy $\mathcal X_k(K_1)\simeq\mathcal X_k(K_2)$ **if and only if $k$ is not formally real** (perfect fields, $\operatorname{char}k\ne2$). Over $\mathbb R$, $\mathbb Q$ or any formally real field they are separated by Witt-sheaf cohomology (a $\mathbb Z/3$) and by real realisation; over $\mathbb C$, $\mathbb F_q$, $\mathbb Q_p$, $\mathbb Q(i)$ they are equivalent.

   This is the phenomenon $\operatorname{cofib}(3-[C_2])$ of [R180, Remark 3.6] and [R200, Theorem A(3)], realised literally by two knots.

3. **What this does and does not answer.** The $C_2$ in Theorem B is the involution intrinsic to the construction of [R198] (the sign group of odd Khovanov homology, which becomes complex conjugation), not a geometric symmetry of the knots. For geometric symmetries (2-periodic links, as in [R172, R179, R180]) we do **not** find a pair. Theorem A reduces the problem to odd torsion in annular Khovanov homology of quotients, and Theorem D shows that this torsion exists in small cases: the annular Khovanov homology of the closure of $(\sigma_1\sigma_2)^4$ (the torus knot $T(3,4)$ in a solid torus) has $\mathbb Z/3$ summands, so the 2-periodic link $T(3,8)$ has geometric fixed points with 3-torsion that no Borel invariant sees, although $Kh(T(3,8))$ has no odd torsion. We found no partner with the same Borel class.

### 1.3 Main results

Throughout, $k$ is a perfect field with $\operatorname{char}k\neq2$, $K=k(\sqrt d)$ with $d\notin k^{\times2}$, and $c=c_{K/k}:\mathrm{Sp}^{C_2}\to\mathcal{SH}(k)$ is the Heller–Ormsby functor [HO1]. For a genuine $C_2$-spectrum $Y$, $\operatorname{Res}Y\in\mathrm{Fun}(BC_2,\mathrm{Sp})$ is its Borel class and $\Phi Y=\Phi^{C_2}Y$ its geometric fixed points. $Y_3=\operatorname{cofib}(3-[C_2]:\mathbb S\to\mathbb S)$.

**Theorem A** (where non-Borel information lives). Let $Y_1,Y_2$ be finite genuine $C_2$-spectra with $\operatorname{Res}Y_1\simeq\operatorname{Res}Y_2$.
1. [P+] Let $E\in\mathcal{SH}(k)$ be such that $\eta$ acts by zero on $E[1/2]$. Then $E\otimes c(Y_1)\simeq E\otimes c(Y_2)$. This applies to $E=\mathbb 1/2^n$ (so all 2-primary and 2-adic invariants), to $E=HA$ for every abelian group $A$ and every $HZ$-module (motivic cohomology with any coefficients, Voevodsky motives), to $KGL$ and $MGL$ and their modules, and to the plus part $E=\mathbb 1[1/2]^+$.
2. [P+] Consequently $c(Y_1)$ and $c(Y_2)$ have equivalent 2-completions and equivalent plus parts $c(Y_i)[1/2]^+$; they can differ only in their minus parts $c(Y_i)[1/2]^-$.
3. [P+] If $k\subseteq\mathbb R$ and $d<0$, real realisation gives $\mathrm{Re}_{\mathbb R}c(Y_i)\simeq\Phi Y_i$ [R200]; so $\Phi Y_1[1/2]\not\simeq\Phi Y_2[1/2]$ implies $c(Y_1)[1/2]^-\not\simeq c(Y_2)[1/2]^-$, and for $k=\mathbb R$ the converse holds. Moreover $(\Phi Y_1)^\wedge_2\simeq(\Phi Y_2)^\wedge_2$ and $H_*(\Phi Y_1;\mathbb Q)\cong H_*(\Phi Y_2;\mathbb Q)$; so $H_*(\Phi Y_1;\mathbb Z)$ and $H_*(\Phi Y_2;\mathbb Z)$ differ at most in odd torsion, and if both are free of odd torsion and each $\Phi Y_i$ has homology in at most four consecutive degrees, then $\Phi Y_1[1/2]\simeq\Phi Y_2[1/2]$.
4. [P+] For $Y$ with a finite $C_2$-CW structure and $k$ real closed with $d<0$, Witt-sheaf cohomology with 2 inverted computes $H^*(\Phi Y;\mathbb Z[1/2])$; it is the odd-primary invariant that sees $Y_3$.

**Theorem B** (the pair). Let $K_1=\overline{11n_1}$ (mirror image) and $K_2=12n_{577}$, with the diagrams and chiralities of KnotInfo [KI]. Write $\mathcal X_u$ for the unified Khovanov spectrum of [SSS] with its free $\mathbb Z/2$-action $\xi$, regarded in $\mathrm{Fun}(B\mathbb Z/2,\mathrm{Sp})$.
1. [P+, C] For $q\in\{9,11\}$, $\mathcal X_u^q(K_2)\simeq\mathcal X_u^q(K_1)\vee\Sigma^3F$, and for all other $q$, $\mathcal X_u^q(K_2)\simeq\mathcal X_u^q(K_1)$. Here $F$ is a free $\mathbb Z/2$-spectrum with underlying spectrum the Moore spectrum $\mathbb S/3$.
2. [P+, C] Each $\mathcal X^q_u(K_1)$ is a wedge of free cells $\mathbb S[\mathbb Z/2]\wedge S^h$ and of pieces $\Sigma^h\operatorname{cofib}(1+\xi)$; their number is the number of $\mathbb Z/2$ summands of $Kh^{*,q}(K_1;\mathbb Z)$.
3. [P+] For the genuine $C_2$-spectra $\mathcal E^q(L)$ of [R198, Thm. B(3)]: $\mathcal E^q(K_2)\simeq\mathcal E^q(K_1)\vee\Sigma^3Y_3$ for $q=9,11$, and $\mathcal E^q(K_2)\simeq\mathcal E^q(K_1)$ otherwise. In particular $\operatorname{Res}\mathcal E^q(K_1)\simeq\operatorname{Res}\mathcal E^q(K_2)$ for every $q$, while $\Phi\mathcal E^q(K_2)\simeq\Phi\mathcal E^q(K_1)\vee\Sigma^3\mathbb S/3$ for $q=9,11$.
4. [P+] $\mathcal X^q_{Kh}(K_1)\simeq\mathcal X^q_{Kh}(K_2)$ for every $q$ (Lipshitz–Sarkar spectra), while the odd Khovanov homologies differ by $\mathbb Z/3$ in bidegrees $(4,9)$ and $(4,11)$.

**Corollary B.1** (the motivic separation). Let $\mathcal X_S(L)$ be the motivic object of [R198, Def. 4.1] over a qcqs base scheme $S$, and $Q_S=\operatorname{cofib}(2-\epsilon:\mathbb 1_S\to\mathbb 1_S)$, where $\epsilon$ is the action of the generator on the motivic sign line ($\epsilon=\langle-1\rangle$ over a perfect field).
1. [P+] $\mathcal X^q_S(K_2)\simeq\mathcal X^q_S(K_1)\oplus\Sigma^{3,0}Q_S$ for $q=9,11$, and $\mathcal X^q_S(K_2)\simeq\mathcal X^q_S(K_1)$ otherwise.
2. [P+] Over a perfect field $k$ with $\operatorname{char}k\ne2$: $\mathcal X_k(K_1)\simeq\mathcal X_k(K_2)$ (as graded objects) if and only if $k$ is not formally real.
3. [P+] All invariants of Theorem A(1) — motivic cohomology with any coefficients, all 2-adic invariants, $GW$-Euler characteristics, Frobenius traces — agree over every field, and so do the complex realisations ($\mathcal X_{Kh}$). Over a formally real field the objects are separated by Witt-sheaf cohomology $H^4_{K^W}$, which acquires a summand $W(k)/3\neq0$ in gradings 9 and 11; over $k\subseteq\mathbb R$ also by real realisation (odd Khovanov homotopy types differing by $\Sigma^3\mathbb S/3$).
4. [P+] For the Galois forms $c_{K/k}\mathcal E(K_i)$ with $K=k(\sqrt d)$: they agree if $d$ is positive at every ordering of $k$ (in particular if $k$ is not formally real), and they are separated if $d<0$ at some ordering.

**Theorem C** (census of KnotInfo pairs; [C]). Among the prime knots with at most 13 crossings in KnotInfo, together with their mirrors, there are 14,610 ordered pairs of distinct knots with equal integral Khovanov homology; according to KnotInfo's odd data, 452 of them have different odd Khovanov homology and 44 (22 up to simultaneous mirroring) differ only in odd torsion. For these 22 we recomputed the unified complexes and their normal forms over $\mathbb Z[\mathbb Z/2]$ (Table 3). In 11 pairs one knot is the other plus copies of the piece $T(1,3)=2-\xi$ in every grading, at the level of complexes, exactly as for the main pair; in 10 pairs our routine does not reach a normal form in some gradings; in one pair ($13n_{1975}$, $\overline{13n_{2605}}$) the normal forms coincide. For two pairs ($13n_{1975}$, $\overline{13n_{2605}}$ and $13n_{2404}$, $\overline{13n_{2406}}$) our recomputed odd homologies agree, so the difference in KnotInfo's odd data is not reproduced; the other 20 pairs do have different odd homology. Our recomputed odd Khovanov homology disagrees with KnotInfo's odd data for several 13-crossing knots (Table 3); in the case we inspected ($13n_{1975}$) KnotInfo lists each $\mathbb Z/3$ in two adjacent homological degrees, while our complex (validated against KnotInfo on all smaller knots used) has it in one. We do not adjudicate these discrepancies further.

**Theorem D** (periodic links; [C], [P+]).
1. [C, P+] The integral annular Khovanov homology of the closure of $(\sigma_1\sigma_2)^4$ in the solid torus has $\mathbb Z/3$ in $(h,q,k)=(5,15,1)$ and $(5,13,-1)$. By Stoffregen–Zhang [SZ, Thm. 1.3] the 2-periodic link $T(3,8)=\widehat{(\sigma_1\sigma_2)^8}$ therefore has geometric fixed points with 3-torsion, while $Kh(T(3,8);\mathbb Z)$ has no odd torsion by Schütz's theorem on 3-braids [Sc]. The Galois form of $X_{C_2}(T(3,8))$ over $\mathbb R$ with $d=-1$ thus carries a $\mathbb Z/3$ in its real realisation that no Borel invariant of $T(3,8)$ sees.
2. [C] In a census of 49,862 annular closures of braid words (2 strands up to 12 letters, 3 strands up to 10, 4 strands up to 7, 5 and 6 strands up to 6), odd torsion occurs only on 3 strands, only of order 3, first at 8 letters, where the 22 words with odd torsion all have the annular homology of $(\sigma_1\sigma_2)^{\pm4}$ (Table 4).
3. [P+] Hence, by Theorem A, two 2-periodic links whose quotients lie in this range and have no odd torsion, and whose Borel classes agree, have Galois forms with equivalent 2-completions, plus parts and minus parts over every field (narrowness verified for the census). We found no pair of 2-periodic links with equal Borel classes and different geometric fixed points; the decisive question for geometric symmetries remains open.

### 1.4 What is new, and what is known

Known and used: the equivariant Khovanov spectra of periodic links and their fixed points [SZ, BPS, Pa]; the odd and unified Khovanov spectra [SSS]; the motivic object $\mathcal X_S(L)$, its realisations and its genuine $C_2$-spectrum $\mathcal E(L)$ [R198]; the Galois functors and Borel rigidity away from real places [HO1, R200]; Lin's theorem [Li] in the form [R180, Lemma 3.2], [R200, Lemma 2.1]; Bachmann's real-étale theorem [Ba]; Shumakovitch's observation that $11n_1$ and $\overline{12n_{577}}$ have equal even and different odd Khovanov homology [Sh]; KnotInfo's tables [KI].

New, to our knowledge: Theorem A(1)–(2) in this form (all oriented and 2-primary invariants are Borel even at real places, so only the odd-primary minus part separates); the spectrum-level splitting of Theorem B and its consequences (equal Borel classes, the "if and only if not formally real" criterion); the census of Theorem C at the level of unified complexes; and the observation of odd torsion in integral annular Khovanov homology (Theorem D(1)), with its consequence for $T(3,8)$. We found no earlier report of odd torsion in annular Khovanov homology; Schütz proved that Khovanov homology of 3-braid closures has only 2-torsion [Sc], so Theorem D(1) contrasts annular and ordinary Khovanov homology of 3-braid closures.

### 1.5 Relation to our series

- [R172] built the Galois forms of symmetric links; [R179] separated knots with equivalent Lipshitz–Sarkar spectra by information already visible to rational equivariant homology; [R180] found $J$-twists in single gradings of $T(2,6)$ and asked the question of §1.1; [R200] proved Borel rigidity away from real quadratic places and exhibited $Y_3$ abstractly.
- [R198] built $\mathcal X_S(L)$ and $\mathcal E(L)$. Its Proposition F(4) says $\mathcal X_S(L)$ is a functor of the Borel class of $\mathcal X_u$; Theorem B shows that $\mathcal X_u(K_1)\not\simeq\mathcal X_u(K_2)$ (their underlying spectra differ by $\Sigma^3\mathbb S/3$) while the *Galois* Borel classes $\operatorname{Res}\mathcal E(K_i)$ agree. Its Question 10.1 (whether $\mathcal X_k\simeq c_{k(i)/k}\mathcal E$ beyond $\mathbb R$) is not needed: Corollary B.1 is proved directly from $\mathcal X_u$.
- The other papers of the series ([R144, R152, R163, R170, R183, R186, R193, R211]) concern Khovanov spectra of specific families, torsion, and non-equivariant motivic models; none treats the present question. We used no unaccepted preprint.

### 1.6 Literature search

In December 2026 we searched arXiv, alphaXiv, the general web and GitHub (through web search) for: motivic Khovanov homotopy types; equivariant Khovanov homology and spectra of periodic and strongly invertible links (Politarczyk [Po1, Po2]; Stoffregen–Zhang [SZ]; Borodzik–Politarczyk–Silvero [BPS]; Paliga [Pa]; Lipshitz–Sarkar on strongly invertible knots [LS2]; Lin–Ruberman–Saveliev [LRS]; Sano [Sa]; Borodzik–Dai–Mallick–Stoffregen [BDMS]; Sano–Sato [SaSa], which concerns slice-torus invariants and is not used); annular Khovanov homology (Asaeda–Przytycki–Sikora [APS], Roberts [Ro], Grigsby–Licata–Wehrli [GLW], Hunt–Keese–Licata–Morrison [HKLM]); odd and unified Khovanov homology (Ozsváth–Rasmussen–Szabó [ORS], Putyra [Pu], Shumakovitch [Sh], Bloom [Bl]); torsion (Mukherjee–Schütz [MS], Schütz [Sc]); Watson's knots with identical Khovanov homology [Wa]; Heller–Ormsby [HO1, HO2], Bachmann [Ba], Lin [Li]. No site refused access. Search engines are incomplete; if any of the new statements above appears elsewhere, we did not find it.

---

## 2. Setting and imported facts

**2.1 Genuine and Borel $C_2$-spectra** [K: NS, §II]. $\operatorname{Res}$ has a right adjoint with $F(EC_{2+},Y)\simeq b(\operatorname{Res}Y)$. $\Phi$ is symmetric monoidal and colimit-preserving, kills $C_{2+}$, and $\Phi F(EC_{2+},Y)\simeq(\operatorname{Res}Y)^{tC_2}$. If $\operatorname{Res}Z\simeq0$ then $Z\simeq\tilde EC_2\otimes\inf\Phi Z$, and for every $W$, $\mathrm{Map}^{C_2}(W,\tilde EC_2\otimes\inf Z')\simeq\mathrm{Map}(\Phi W,Z')$ (the $\tilde EC_2$-localisation is smashing and $\tilde EC_2$-local spectra are equivalent to $\mathrm{Sp}$ via $\Phi$).

**Lemma 2.1** [K: R200, Lemma 2.1; R180, Lemma 3.2]. For a finite genuine $C_2$-spectrum $Y$ the map $\Phi Y\to(\operatorname{Res}Y)^{tC_2}$ is a 2-completion (Lin's theorem [Li]).

**Lemma 2.2** [P+]. If $\operatorname{Res}Y_1\simeq\operatorname{Res}Y_2$ for finite $Y_i$, then $(\Phi Y_1)^\wedge_2\simeq(\Phi Y_2)^\wedge_2$; hence $H_*(\Phi Y_i;\mathbb Z_{(2)})$ agree, the rational Betti numbers agree, and $H_*(\Phi Y_1;\mathbb Z)$, $H_*(\Phi Y_2;\mathbb Z)$ can differ only in odd torsion.

*Proof.* Lemma 2.1. Finite spectra have finitely generated homology; $H_*(X^\wedge_2;\mathbb Z_2)\cong H_*(X;\mathbb Z)\otimes\mathbb Z_2$ determines the free ranks and the 2-primary torsion. $\square$

**2.2 Galois forms** [K: HO1, R172, R200]. $c=c_{K/k}$ is colimit-preserving and symmetric monoidal with $c(C_2/H_+)=\operatorname{Spec}(K^H)_+$; on $\pi_0$ it sends $[C_2]$ to the trace form $\langle2,2d\rangle$. [R200, Thm. A(1)]: for finite $Y$,
$$\operatorname{fib}\big(c(Y)\to c(F(EC_{2+},Y))\big)\simeq c(\tilde EC_2)\otimes c_k(\Phi Y\otimes M_2),\qquad M_2=\operatorname{fib}(\mathbb S\to\mathbb S^\wedge_2).\tag{2.1}$$
For $k\subseteq\mathbb R$ with $d<0$, $\mathrm{Re}_{\mathbb R}\circ c\simeq\Phi$ [R200, Thm. A(3)].

**2.3 Unified, odd and even Khovanov spectra** [K: SSS; R198 §2.4]. For an oriented link $L$ and a quantum grading $q$, Sarkar–Scaduto–Stoffregen construct a finite free $\mathbb Z/2$-CW spectrum $\mathcal X^q_u(L)$, an invariant up to equivariant equivalence, with one free cell $\mathbb S[\mathbb Z/2]\wedge S^h$ for each Khovanov generator in bidegree $(h,q)$ and cellular cochain complex the unified complex $Kc_u^{*,q}(L)$ over $\mathbb Z_u=\mathbb Z[\xi]/(\xi^2-1)=\mathbb Z[\mathbb Z/2]$ [SSS, Thm. 1.5]. Its orbits by $\xi$ are $\mathcal X_{Kh}$ [SSS, Thm. 1.6(1), Prop. 5.3]. We write elements of $\mathbb Z_u$ by their two marks $x=(x(1),x(-1))$, the values at $\xi=1$ and $\xi=-1$; a pair of integers is in $\mathbb Z_u$ iff the two are congruent mod 2, and $\mathbb Z_u$-units are the pairs $(\pm1,\pm1)$. The even complex is the mark $\xi=1$ and the odd complex [ORS] the mark $\xi=-1$. We use the model of [R198, §2.5]: entries are the pairs (Khovanov's even entry, ORS's odd entry), with ORS edge signs solved over $\mathbb F_2$; the solutions form exactly two classes (types X and Y of [ORS]), one of which gives SSS's complex up to isomorphism [R198, §2.5]; every computation below is done for both.

**2.4 The objects of [R198]** [K]. $\mathcal X^q_S(L)=(c_S\mathcal X_u^q(L)\otimes\mathcal L_S)_{h\mathbb Z/2}$, with $\mathcal L$ the motivic sign line; over a perfect field the generator acts on $\mathcal L$ by $\langle-1\rangle$ [R198, Lemma 3.1], so a $\mathbb Z_u$-matrix between free cells is sent to the $GW(k)$-matrix with $\xi\mapsto\langle-1\rangle$ [R198, proof of Thm. C]. Over $\mathbb R$, $\mathcal X_{\mathbb R}(L)=c_{\mathbb C/\mathbb R}\mathcal E(L)$, where $\mathcal E^q(L)$ is a finite $C_2$-CW spectrum with one trivial-orbit cell $S^h$ per generator, underlying spectrum $\mathcal X_{Kh}^q(L)$, geometric fixed points the odd type $\mathcal X_1^q(L)$ (cochains $Kc_o$), and $A(C_2)$-valued cellular cochains $Kc_u\otimes_{\mathbb Z_u}A(C_2)$ with $\xi\mapsto[C_2]-1$ [R198, Thm. B(3)]. The marks of $[C_2]-1$ are $(1,-1)$, so the two marks of a $\mathbb Z_u$-entry are the underlying and fixed-point degrees. $\mathcal E$ is obtained from $\mathcal X_u$ by a functor $\Theta:\mathrm{Fun}(B\mathbb Z/2,\mathrm{Sp})\to\mathrm{Sp}^{C_2}$, exact, sending $\mathbb S[\mathbb Z/2]\wedge S^h$ to $S^h$ and $\xi$ to $[C_2]-1$ [R198, proof of Thm. B(3)].

---

## 3. Theorem A: where the non-Borel information lives

**Lemma 3.1** [P+]. Let $E\in\mathcal{SH}(k)$ with $\eta=0$ on $E[1/2]$. Then $c(\tilde EC_2)\otimes E[1/2]\simeq0$.

*Proof.* Put $N=c(\tilde EC_2)\otimes E[1/2]$. Since $\tilde EC_2\otimes C_{2+}\simeq0$, $N\otimes\operatorname{Spec}K_+\simeq0$. The object $A=\operatorname{Spec}K_+$ is dualizable with Euler characteristic the trace form $\langle2,2d\rangle\in GW(k)=\pi_{0,0}\mathbb 1$ ([Ho, Thm. 1.9], [Mo]). Multiplication by $\chi(A)$ on $N$ factors through $N\otimes A\otimes DA\simeq0$, so $\langle2,2d\rangle$ acts by $0$ on $N$. In $\pi_{0,0}\mathbb 1=K^{MW}_0(k)$ we have $\langle a\rangle=1+\eta[a]$ [Mo], and the action of $\pi_{0,0}\mathbb 1$ on $N$ may be computed through the factor $E[1/2]$; since $\eta=0$ there, $\langle a\rangle$ acts as $1$ and $\langle2,2d\rangle$ acts as $2$, which is invertible on $N$. Hence $\mathrm{id}_N=0$. $\square$

**Proof of Theorem A(1).** [P+] By (2.1), $\operatorname{fib}(E\otimes c(\beta_Y))\simeq E\otimes c(\tilde EC_2)\otimes c_k(\Phi Y\otimes M_2)$. Since 2 acts invertibly on $M_2$, this is $\big(c(\tilde EC_2)\otimes E[1/2]\big)\otimes c_k(\Phi Y\otimes M_2)=0$ by Lemma 3.1. So $E\otimes c(Y_i)\simeq E\otimes c(F(EC_{2+},Y_i))$, and the right side depends only on $\operatorname{Res}Y_i$ (§2.1). The examples: $\mathbb 1/2^n$ has $(\mathbb 1/2^n)[1/2]=0$; on $HZ$-modules and on $MGL$-modules $\eta=0$ (orientability); on the plus part $\mathcal{SH}(k)[1/2]^+$, where $\epsilon=-\langle-1\rangle$ acts by $-1$, the element $h=1+\langle-1\rangle$ acts by $2$ and $\eta h=0$ [Mo], so $\eta=0$. $\square$

**Proof of Theorem A(2).** [P+] Take $E=\mathbb 1/2^n$ for all $n$ (2-completion is the limit) and $E=\mathbb 1[1/2]^+$. After inverting 2, $\mathcal{SH}(k)[1/2]$ splits as plus part times minus part, according to the eigenvalues of $\epsilon=-\langle-1\rangle$ [Mo; Ba; BHo], so only the minus part remains. $\square$

**Proof of Theorem A(3).** [P+] Real realisation sends $\langle-1\rangle$ to $-1$, hence $\epsilon=-\langle-1\rangle$ to $1$, so it kills the plus part after inverting 2; therefore $\mathrm{Re}_{\mathbb R}\big(c(Y_i)[1/2]^-\big)\simeq\mathrm{Re}_{\mathbb R}c(Y_i)[1/2]\simeq\Phi Y_i[1/2]$, which gives the first implication. Over $\mathbb R$ the minus part with 2 inverted is equivalent to $\mathrm{Sp}[1/2]$ through real realisation, by Bachmann's theorem $\mathcal{SH}(\mathbb R)[\rho^{-1}]\simeq\mathrm{Sp}$ [Ba] together with the fact that, after inverting 2, the minus part is the $\eta$-periodic part and agrees with the $\rho$-periodic part [Ba, BHo]. Real realisation of $c(Y_i)$ is $\Phi Y_i$ (§2.2). This gives the converse over $\mathbb R$. The 2-adic and rational statements are Lemma 2.2. If $H_*(\Phi Y_i;\mathbb Z)$ has no odd torsion, then $H_*(\Phi Y_i;\mathbb Z[1/2])$ is free of the same ranks for $i=1,2$; a finite $\mathbb Z[1/2]$-local spectrum with free homology admits a minimal cell structure with zero cellular differential, and if the cells lie in four consecutive degrees, every attaching map lies in a stem $s\in\{1,2\}$, where $\pi_s(\mathbb S)[1/2]=0$. So $\Phi Y_i[1/2]$ is a wedge of $\mathbb Z[1/2]$-local spheres determined by the Betti numbers. $\square$

**Proof of Theorem A(4).** [P+] Let $M=K^W[1/2]$, the Witt sheaf with 2 inverted. Cells of $c(Y)$ are $\Sigma^{n,0}\operatorname{Spec}(K^H)_+$ with $[\Sigma^{n,0}\operatorname{Spec}L_+,\Sigma^{p,0}HM]=M_0(L)$ for $p=n$ and $0$ otherwise (0-dimensional schemes have no higher Nisnevich cohomology). So the cellular spectral sequence has one row and $H^*_M(c(Y))$ is the cohomology of the cellular cochains with values in the Mackey functor $L\mapsto W(L)[1/2]$. For $k$ real closed and $K=k(\sqrt d)$, $d<0$: $W(K)[1/2]=0$ ($K$ is algebraically closed) and $W(k)[1/2]=\mathbb Z[1/2]$, on which $[C_2]$ acts by the trace form $\langle2,2d\rangle=h=0$, i.e. through the fixed-point mark. The resulting complex is the cellular complex of $\Phi Y$ with $\mathbb Z[1/2]$ coefficients. For $Y_3$ it gives $\mathbb Z[1/2]/3=\mathbb Z/3$, as in [R200, Remark 4.3]. $\square$

**Remark 3.2** (what Theorem A says about the candidate invariants). In the language of the brief for this paper: (a) Grothendieck–Witt Euler characteristics and Frobenius traces are rational-equivariant [R180, Thm. A(1)], hence Borel; (b) $\rho$-localised mod 2 motivic cohomology is 2-primary, hence Borel [R180, Thm. A(2)], and by Theorem A(1) so is all motivic cohomology with *any* coefficients, including mod 3, even at real places; (c) the real realisation is the only one of our invariants that can separate equal Borel classes, and only through $\Phi[1/2]$; (d) the odd real realisation of [R198] is, for the knots of Theorem B, exactly such an invariant (Corollary B.1). The gluing data that reassemble $c(Y)$ from its 2-complete, plus and minus parts are not addressed by Theorem A; we do not know an example in which two finite genuine $C_2$-spectra with equal Borel classes and equivalent $\Phi[1/2]$ have inequivalent Galois forms [Q].

---

## 4. Cell structures in a stable $\infty$-category

Let $\mathcal C$ be a stable $\infty$-category and $P\in\mathcal C$ with $[P,\Sigma^iP]=0$ for $i>0$; put $R=\pi_0\mathrm{End}(P)$. A *$P$-cell structure* on $Y$ is a finite filtration $0=Y_{a-1}\to Y_a\to\dots\to Y_b=Y$ with chosen equivalences $Y_n/Y_{n-1}\simeq\Sigma^nP^{\oplus c_n}$. Its cellular chain complex has $C_n=R^{c_n}$ and $\partial_{n}$ the matrix of $\Sigma^{n-1}P^{c_n}\simeq\Sigma^{-1}(Y_n/Y_{n-1})\to Y_{n-1}\to Y_{n-1}/Y_{n-2}$. We apply this with $\mathcal C=\mathrm{Fun}(B\mathbb Z/2,\mathrm{Sp})$, $P=\mathbb S[\mathbb Z/2]$, $R=\mathbb Z[\mathbb Z/2]=\mathbb Z_u$; and with $\mathcal C=\mathrm{Sp}^{C_2}$, $P=\mathbb S$, $R=A(C_2)$. In both cases $[P,\Sigma^iP]=\pi_{-i}=0$ for $i>0$.

**Lemma 4.1** (moves) [P].
1. Changing the identification of $Y_n/Y_{n-1}$ by $g\in GL_{c_n}(R)$ replaces $\partial_n$ by $\partial_ng$ and $\partial_{n+1}$ by $g^{-1}\partial_{n+1}$.
2. (Cancellation.) If the entry of $\partial_{n+1}$ from an $(n+1)$-cell $a$ to an $n$-cell $b$ is a unit $u$, then $Y$ has a $P$-cell structure with one cell fewer in dimensions $n$ and $n+1$ and the same cells elsewhere, whose cellular complex is the Gaussian elimination of $(C,\partial)$ along $(a,b)$: $\partial'_{n+1}=\partial_{n+1}-\partial_{n+1}e_a\,u^{-1}\,e_b^{*}\partial_{n+1}$ restricted to the remaining cells, and $\partial'_n$, $\partial'_{n+2}$ the restrictions of $\partial_n$, $\partial_{n+2}$.

*Proof.* (1) is immediate. (2) Let $\pi_b:Y_n\to Y_n/Y_{n-1}\to\Sigma^nP_b$ be the projection to the summand of $b$ and $Y'_n=\operatorname{fib}(\pi_b)$. Since $Y_{n-1}\to Y_n\to Y_n/Y_{n-1}$ is null, $Y_{n-1}\to Y_n$ factors through $Y'_n$, with $Y'_n/Y_{n-1}\simeq\operatorname{fib}(\Sigma^nP^{c_n}\to\Sigma^nP_b)=\Sigma^nP^{c_n-1}$. By the octahedral axiom for $Y'_n\to Y_n\to Y_{n+1}$ there is a cofibre sequence $\Sigma^nP_b\to Y_{n+1}/Y'_n\to\Sigma^{n+1}P^{c_{n+1}}\xrightarrow{\ \delta\ }\Sigma^{n+1}P_b$, and $\delta$ is the suspension of the row $b$ of $\partial_{n+1}$ (by definition of $\partial_{n+1}$). That row contains the unit $u$, so it is a split epimorphism in the additive category of finite sums of $P$, with kernel $K\cong P^{c_{n+1}-1}$ spanned by $k_j=e_j-u^{-1}\partial_{bj}e_a$ ($j\ne a$). Hence $Y_{n+1}/Y'_n\simeq\Sigma^{n+1}K$. The new filtration is $Y_{n-1}\to Y'_n\to Y_{n+1}\to Y_{n+2}\to\cdots$. Its differential from the new $(n+1)$-cells: the attaching map $\Sigma^nK\to Y_n$ lifts to $Y'_n$, the lift being unique up to $[\Sigma^nK,\Sigma^{n-1}P_b]$, whose image in $Y'_n/Y_{n-1}=\Sigma^nP^{c_n-1}$ vanishes because $[P,\Sigma P]=0$. Composing with $Y'_n/Y_{n-1}\hookrightarrow Y_n/Y_{n-1}$ gives $\partial_{n+1}(k_j)$, whose $b$-coordinate is $0$ and whose other coordinates are $\partial_{ij}-\partial_{ia}u^{-1}\partial_{bj}$. The map $Y'_n\to Y_n$ is a map of filtered objects, which gives $\partial'_n$. The $(n+2)$-cells attach to $Y_{n+1}$ as before, and their image in $Y_{n+1}/Y'_n=\Sigma^{n+1}K\subset\Sigma^{n+1}P^{c_{n+1}}$ has coordinates $x_j$ ($j\neq a$) in the basis $k_j$. $\square$

**Lemma 4.2** (two degrees) [P]. If $Y$ has a $P$-cell structure with cells only in dimensions $n,n+1$, then $Y\simeq\operatorname{cofib}(\partial:\Sigma^nP^{c_{n+1}}\to\Sigma^nP^{c_n})$ with $\partial\in M_{c_n\times c_{n+1}}(R)$ the cellular differential. If $\partial'=g\partial g'$ with $g,g'$ invertible, the cofibres are equivalent. In particular, if $\partial$ is equivalent to a diagonal matrix, $Y$ is a wedge of cofibres of $1\times1$ matrices and of single cells. $\square$

**Lemma 4.3** (splitting a $T$-piece at the bottom) [P]. Let $Y$ have a $P$-cell structure in dimensions $n,n+1,n+2$, with one $n$-cell $a$, and suppose that after moves (Lemma 4.1(1)) the cellular complex is the direct sum of $a\xrightarrow{t}f$ (one $(n+1)$-cell $f$, $t\in R$) and a complex $D$ in dimensions $n+1,n+2$. Suppose $[\Sigma^{n+1}P,\Sigma^nT]=0$, where $T=\operatorname{cofib}(t:P\to P)$. Then $Y\simeq\Sigma^nT\vee Y_D$, where $Y_D=\operatorname{cofib}$ of the matrix of $D$.

*Proof.* $Y_n=\Sigma^nP$ and the $(n+1)$-cells other than $f$ attach to $\Sigma^nP$ by the zero element of $R=[\Sigma^nP,\Sigma^nP]$, so $Y_{n+1}\simeq\Sigma^nT\vee\Sigma^{n+1}P^{c_{n+1}-1}$. The $(n+2)$-cells attach by a map $\Sigma^{n+1}P^{c_{n+2}}\to Y_{n+1}$ whose component into $\Sigma^nT$ vanishes by hypothesis and whose other component is the matrix of $D$. $\square$

For $P=\mathbb S[\mathbb Z/2]$ and $t=2-\xi$, $T=F$ has underlying spectrum $\operatorname{cofib}$ of $\begin{pmatrix}2&-1\\-1&2\end{pmatrix}$ on $\mathbb S\vee\mathbb S$, which is $\mathbb S/3$ (Smith form $\operatorname{diag}(1,3)$), and $[\Sigma^{n+1}\mathbb S[\mathbb Z/2],\Sigma^nF]=\pi_1(\mathbb S/3)=0$. For $P=\mathbb S$ in $\mathrm{Sp}^{C_2}$ and $t=3-[C_2]$, $T=Y_3=\tilde EC_2\otimes\inf(\mathbb S/3)$, and $[S^{n+1},\Sigma^nY_3]^{C_2}=[S^1,\mathbb S/3]=0$ by §2.1.

---

## 5. Theorem B: the pair $\overline{11n_1}$, $12n_{577}$

### 5.1 The computation [C]

`verify.py` (Section C) builds, from KnotInfo's PD codes [KI], the unified complexes $Kc_u(K_1)$ (25,662 generators, from the mirrored 11-crossing diagram) and $Kc_u(K_2)$ (77,250 generators, 12 crossings), for both classes of odd sign assignments. It checks $d^2=0$ over $\mathbb Z_u$, and that the even and odd integral homologies equal KnotInfo's (Table 1). It then applies, separately in each quantum grading, only the moves of Lemma 4.1: cancellations of unit entries and changes of basis by elementary matrices over $\mathbb Z_u$. It ends with a direct sum of elementary pieces:

- $S$: a single cell;
- $N$: two cells in adjacent degrees joined by $(2,0)=1+\xi$ (the image of $[C_2]$);
- $T$: two cells in adjacent degrees joined by $(1,3)=2-\xi$ (the image of $3-[C_2]$).

**Table 1** [C]. Integral even Khovanov homology of $K_1$ and $K_2$ (equal), as $q$: $h$ (free rank, number of $\mathbb Z/2$), and the odd difference.

| $q$ | $Kh^{*,q}(K_1)=Kh^{*,q}(K_2)$ | odd: $K_2$ minus $K_1$ |
|---|---|---|
| 1 | $0(1,0)$ | |
| 3 | $0(1,0)$, $1(1,0)$ | |
| 5 | $2(2,1)$ | |
| 7 | $2(1,0)$, $3(2,2)$ | |
| 9 | $3(2,0)$, $4(2,2)$ | $+\mathbb Z/3$ in $h=4$ |
| 11 | $4(2,0)$, $5(2,2)$ | $+\mathbb Z/3$ in $h=4$ |
| 13 | $5(2,0)$, $6(2,2)$ | |
| 15 | $6(2,0)$, $7(1,2)$ | |
| 17 | $7(2,0)$, $8(1,1)$ | |
| 19 | $8(1,0)$, $9(0,1)$ | |
| 21 | $9(1,0)$ | |

The entries are read off the normal forms (an $N$-piece $h\to h+1$ gives $\mathbb Z/2$ in $h+1$, an $S$-cell a $\mathbb Z$) and agree with KnotInfo; `verify.py` compares all of them.

**Table 2** [C]. Normal forms (same for both sign classes). Pieces are written $S_h$, $N_{h}$ (from degree $h$ to $h+1$), $T_h$.

| $q$ | $K_1=\overline{11n_1}$ | $K_2=12n_{577}$ |
|---|---|---|
| 9 | $2N_3+2S_3+2S_4$ | $2N_3+2S_3+2S_4+T_3$ |
| 11 | $2N_4+2S_4+2S_5$ | $2N_4+2S_4+2S_5+T_3$ |
| other $q$ | equal | equal |

In every grading the cells of $K_1$ lie in two adjacent degrees; so do those of $K_2$ except $q=11$, where the only 3-cell is the bottom of the $T$-piece and all other pieces lie in degrees 4 and 5.

### 5.2 Proofs

**Proof of Theorem B(1)–(2).** [P+, C] By §2.3, $\mathcal X^q_u(L)$ has a $P$-cell structure ($P=\mathbb S[\mathbb Z/2]$) with cellular cochain complex $Kc_u^{*,q}(L)$; cochains are the transpose of chains, and moves on one are moves on the other. By Lemma 4.1 every move performed by the computer is realised by a $P$-cell structure on the same spectrum, so $\mathcal X^q_u(L)$ has a $P$-cell structure whose complex is the final normal form. For $q\ne11$ (both knots) and $q=11$ for $K_1$, the cells lie in two adjacent dimensions and the matrix is diagonal, so Lemma 4.2 gives a wedge of $\Sigma^h\mathbb S[\mathbb Z/2]$, $\Sigma^h\operatorname{cofib}(1+\xi)$ and (for $K_2$, $q=9$) one $\Sigma^3F$. For $K_2$ and $q=11$ use Lemma 4.3 with $t=2-\xi$. Comparing the two lists of pieces (Table 2) gives (1); (2) is the shape of the list for $K_1$ together with Table 1. Since both sign classes give the same normal forms, the conclusion holds for SSS's complex whichever class it is (§2.3). $\square$

**Proof of Theorem B(3).** [P+] Apply the exact functor $\Theta$ of §2.4: it sends $\mathbb S[\mathbb Z/2]\wedge S^h$ to $S^h$ and $2-\xi$ to $2-([C_2]-1)=3-[C_2]$, so $\Theta(\Sigma^3F)=\Sigma^3Y_3$. Then $\operatorname{Res}Y_3=\operatorname{cofib}(1)=0$ and $\Phi Y_3=\mathbb S/3$ (marks $(1,3)$). $\square$

**Proof of Theorem B(4).** [P+] The underlying spectrum of $\mathcal E^q$ is $\mathcal X^q_{Kh}$ [R198, Thm. B(3)], and $\operatorname{Res}Y_3=0$. The odd statement is $\Phi$. (Equivalently: $\mathcal X_{Kh}=\mathcal X_u/\xi$ and $F/\xi=\operatorname{cofib}(2-1)=0$.) $\square$

**Proof of Corollary B.1.** [P+]
1. The functor $Z\mapsto(c_SZ\otimes\mathcal L_S)_{h\mathbb Z/2}$ is exact and sends $\Sigma^3F$ to $\Sigma^{3,0}\operatorname{cofib}(2-\epsilon)=\Sigma^{3,0}Q_S$, because it sends the free module $\mathbb S[\mathbb Z/2]$ to $\mathbb 1_S$ and right multiplication by $\xi$ to $\epsilon$ [R198, proof of Thm. C].
2. Over a perfect field, $\epsilon=\langle-1\rangle$ and $Q_k=0$ iff $2-\langle-1\rangle$ is a unit of $GW(k)=\pi_{0,0}\mathbb 1_k$ [Mo]. Its rank is $1$, and in $W(k)$ it equals $2+\langle1\rangle=3$ (as $\langle a\rangle+\langle-a\rangle=0$ in $W$). An element of $GW(k)$ is a unit iff its rank is $\pm1$ and its image in $W(k)$ is a unit ($GW(k)=\mathbb Z\times_{\mathbb Z/2}W(k)$). If $k$ is not formally real, $W(k)$ is a 2-primary torsion ring [La, VIII.3], so 3 is a unit and $Q_k=0$; then $\mathcal X_k(K_1)\simeq\mathcal X_k(K_2)$ by (1). If $k$ is formally real, choose an ordering and its real closure $k_P$. An equivalence over $k$ would base-change to one over $k_P$ [R198, Thm. A(2)]. Over $k_P$, $W(k_P)=\mathbb Z$ with $\langle-1\rangle=-1$, and [R198, Thm. C] gives $H^h_{K^W}(\mathcal X^q_{k_P}(L))=H^h(Kc_o^{*,q}(L)\otimes\mathbb Z)=Kh_o^{h,q}(L)$, which differ (Theorem B(4)).
3. Theorem A(1) applied to $\mathcal E(K_i)$, whose Borel classes agree, together with [R198, Thm. D] ($H\mathbb Z\wedge\mathcal X_k(L)\simeq H\mathbb Z\wedge c\mathcal X_{Kh}(L)$, true over every perfect field). The Witt statement: by [R198, Thm. C], $H^4_{K^W}$ of the extra summand $\Sigma^{3,0}Q_k$ is $W(k)/3$, non-zero when $k$ is formally real (the signature is a surjective ring map $W(k)\to\mathbb Z$). Over $k\subseteq\mathbb R$, $\mathrm{Re}_{\mathbb R}\mathcal X_k(L)=\mathcal X_1(L)$ [R198, Thm. B(2)].
4. $c_{K/k}\mathcal E^q(K_2)\simeq c_{K/k}\mathcal E^q(K_1)\oplus\Sigma^{3,0}c(Y_3)$, and $c(Y_3)=\operatorname{cofib}(3-\langle2,2d\rangle)$. The element $3-\langle2,2d\rangle$ has rank 1 and signature $1$ at orderings with $d>0$ and $3$ at orderings with $d<0$; it is a unit iff the latter do not occur (as in (2), using [La, VIII.3]). If $d<0$ at an ordering $P$, base change to $k_P$ makes $K=k_P(\sqrt d)$ algebraically closed, $[C_2]$ acts on $W(k_P)=\mathbb Z$ by $\langle2,2d\rangle=0$, i.e. $\xi\mapsto-1$, and the computation of (2) applies to the trivial-orbit cells of $\mathcal E$. $\square$

**Remark 5.1** (why the Borel classes agree although $\mathcal X_u$ differ). $\mathcal X_u(K_1)$ and $\mathcal X_u(K_2)$ are inequivalent (their underlying spectra differ by $\Sigma^3\mathbb S/3$ in gradings 9 and 11). The functor $\Theta$ turns the free cofibre $F$, whose underlying spectrum is $\mathbb S/3$, into $Y_3$, whose underlying spectrum is $0$. So the Galois involution on $\mathcal E$ "forgets" exactly the 3-primary difference. This is the mechanism by which an odd-primary difference of odd Khovanov homology, invisible to all equivariant homology, becomes visible only through $\rho$.

**Remark 5.2** (2-adic consistency). The odd Khovanov homologies of $K_1$, $K_2$ have no 2-torsion and equal ranks, in agreement with Lemma 2.2 applied to $\mathcal E(K_i)$.

---

## 6. Theorem C: the census of KnotInfo pairs

[C] From KnotInfo [KI] (prime knots up to 13 crossings, with integral unreduced even and reduced odd Khovanov homology), adding mirror images (with torsion moved from $(t,q)$ to $(1-t,-q)$), we list all ordered pairs of distinct knots with equal even integral Khovanov homology: 14,610. According to KnotInfo's odd data, 452 of them have different odd Khovanov homology and 44 differ only in odd-order torsion; up to simultaneous mirroring these are 22 pairs, the first being Shumakovitch's $(11n_1,\overline{12n_{577}})$ [Sh]. For the other 204 pairs (up to mirroring) KnotInfo's odd homologies differ in free rank or 2-torsion; if those data are right, Lemma 2.2 shows that the Borel classes of $\mathcal E$ already differ, so these pairs are not candidates for the decisive test. We used KnotInfo's odd data only to select candidates: for the 22 pairs we recomputed everything.

The supplement (`code/census_pairs.py`) computes, for both knots of each pair, the unified complex, its reduction by the moves of Lemma 4.1, and its normal form in every quantum grading; a second script recomputes even and odd integral homology and compares it with KnotInfo. Results are stored in `data/census_pairs.json`; `verify.py` recomputes the pair $(11n_{18},13n_{1619})$.

**Table 3** [C]. Verdicts for the 22 pairs (chain level, over $\mathbb Z_u$).

| pair | verdict (normal forms over $\mathbb Z_u$) | gradings not reached | extra $$T(1,3)$$ pieces | odd $Kh$ recomputed: different? | KnotInfo odd data reproduced |
|---|---|---|---|---|---|
| $11n_{1}$, $\overline{12n_{577}}$ | one knot = other + copies of $T(1,3)$ | — | 2 | yes | yes / — |
| $11n_{18}$, $13n_{1619}$ | one knot = other + copies of $T(1,3)$ | — | 2 | yes | yes / no |
| $12n_{44}$, $13n_{2932}$ | one knot = other + copies of $T(1,3)$ | — | 4 | yes | yes / no |
| $13n_{563}$, $13n_{2932}$ | one knot = other + copies of $T(1,3)$ | — | 4 | yes | yes / no |
| $13n_{1510}$, $13n_{2899}$ | normal form not reached in some grading | 11, 13 | 0 | yes | no / no |
| $12n_{444}$, $\overline{13n_{1470}}$ | one knot = other + copies of $T(1,3)$ | — | 4 | yes | yes / — |
| $12n_{550}$, $13n_{583}$ | one knot = other + copies of $T(1,3)$ | — | 4 | yes | yes / yes |
| $13n_{1694}$, $13n_{2815}$ | normal form not reached in some grading | -1 | 2 | yes | no / no |
| $12n_{661}$, $13n_{2355}$ | one knot = other + copies of $T(1,3)$ | — | 2 | yes | yes / no |
| $12n_{737}$, $13n_{1461}$ | normal form not reached in some grading | -1 | 5 | yes | yes / no |
| $12n_{825}$, $\overline{13n_{2585}}$ | one knot = other + copies of $T(1,3)$ | — | 4 | yes | yes / — |
| $13n_{579}$, $\overline{13n_{2359}}$ | normal form not reached in some grading | -5, -3 | 2 | yes | yes / — |
| $\overline{13n_{2359}}$, $\overline{13n_{4514}}$ | normal form not reached in some grading | -5 | 3 | yes | — / — |
| $\overline{13n_{2359}}$, $13n_{4659}$ | normal form not reached in some grading | -5 | 3 | yes | — / yes |
| $13n_{1389}$, $13n_{1848}$ | normal form not reached in some grading | -7, -5, -3, -1, 1 | 0 | yes | no / no |
| $13n_{1400}$, $13n_{2638}$ | normal form not reached in some grading | -1, 1 | 2 | yes | no / no |
| $13n_{1442}$, $\overline{13n_{3592}}$ | one knot = other + copies of $T(1,3)$ | — | 2 | yes | no / — |
| $13n_{1975}$, $\overline{13n_{2605}}$ | normal forms equal | — | 0 | no | no / — |
| $13n_{2278}$, $13n_{2868}$ | one knot = other + copies of $T(1,3)$ | — | 2 | yes | no / yes |
| $13n_{2370}$, $\overline{13n_{3002}}$ | normal form not reached in some grading | -1 | 1 | yes | yes / — |
| $13n_{2404}$, $\overline{13n_{2406}}$ | normal form not reached in some grading | 15 | 0 | no | no / — |
| $13n_{2503}$, $13n_{2768}$ | one knot = other + copies of $T(1,3)$ | — | 10 | yes | no / yes |

Columns: "different?" compares our recomputed integral odd Khovanov homologies of the two knots (even homologies are equal in all 22 cases, by our recomputation as well); the last column says whether our recomputed odd homology equals KnotInfo's for each knot ("—": mirror image, not compared).

A verdict "one knot = other + copies of $T(1,3)$" means that in every grading the normal forms agree after removing $T(1,3)$-pieces from one side; by Lemmas 4.1–4.3 this lifts to the spectrum level wherever the narrowness conditions of Lemmas 4.2–4.3 hold, which we checked only for the main pair. "Normal form not reached" is a limitation of our routine (it meets indecomposable three-term chains such as $(2,0)$ followed by $(0,2)$), not a statement about the knots.

---

## 7. Theorem D: periodic links

### 7.1 Odd torsion in annular Khovanov homology

For a braid word $w$ on $m$ strands, the closure $\hat w$ lies in the solid torus around the braid axis. The supplement computes its integral annular Khovanov homology $AKh^{h,q,k}(\hat w;\mathbb Z)$ [APS, Ro]: generators $(v,S)$ of the Khovanov complex, annular grading $k$ = signed count of essential circles, differential the $k$-preserving part of Khovanov's (checked: the full differential lowers $k$ by $0$ or $2$). By Stoffregen–Zhang [SZ, Thm. 1.3], for the 2-periodic link $\widehat{w^2}$ (rotation about the braid axis), $\Phi^{C_2}\mathcal X^j(\widehat{w^2})\simeq\bigvee_{2a-b=j}\mathcal{AKH}^{a,b}(\hat w)$ up to suspensions; so $H_*(\Phi;\mathbb Z)$ is a regrading of $AKh(\hat w;\mathbb Z)$.

**Proof of Theorem D(1).** [C, P+] For $w=(\sigma_1\sigma_2)^4$, `verify.py` (F3) finds $AKh^{5,15,1}=AKh^{5,13,-1}=\mathbb Z/3$ and no other odd torsion, by two independent elimination routines (sparse with unit pivots, and dense Smith normal form). The closure $\hat w$ is $T(3,4)$ and $\widehat{w^2}=T(3,8)$. Schütz's theorem [Sc] says that $Kh(T(3,8);\mathbb Z)$, the homology of a 3-braid closure, has only 2-torsion (we did not recompute this 16-crossing case). Lemma 2.2 shows that any finite genuine $C_2$-spectrum with the Borel class of $X_{C_2}(T(3,8))$ has the same 2-adic and rational fixed points, while the 3-torsion is not determined by the Borel class; by [R200, Thm. A(3)] it is visible in the Galois form over $\mathbb R$, $d=-1$. $\square$

The $\mathbb Z/3$ sits in the same bidegrees $(5,13)$, $(5,15)$ (forgetting $k$) as the $\mathbb Z/3$ of odd Khovanov homology of $T(3,4)$ [Sch2, R198]. We have no explanation of this coincidence [Q].

### 7.2 The census

**Table 4** [C]. Annular closures of braid words $w$ (cyclic words without adjacent cancelling letters, using every generator), integral $AKh$.

| strands | max letters | words | with odd torsion | torsion orders occurring (number of words) | max width |
|---|---|---|---|---|---|
| 2 | 12 | 24 | 0 | 2 (20) | 1 |
| 3 | 10 | 9,478 | 374 (lengths 8, 9, 10: 22, 64, 288) | 2 (246), 3 (374) | 2 |
| 4 | 7 | 13,064 | 0 | 2 (2,658) | 2 |
| 5 | 6 | 11,168 | 0 | none | 2 |
| 6 | 6 | 16,128 | 0 | none | 1 |

"Width" is the largest difference of homological degrees within one bigrading $(q,k)$. The odd-torsion words of length 8 are 11 positive cyclic words and their 11 mirror images, all with the annular homology of $(\sigma_1\sigma_2)^{\pm4}$.

**Proof of Theorem D(3).** [P+, C] For a census word $w$ without odd torsion in $AKh(\hat w)$, the homology of each $\Phi^j$ is free of odd torsion; the width column of Table 4 shows that each annular summand lies in at most three consecutive homological degrees, so Theorem A(3) applies to each wedge summand. $\square$

### 7.3 What a decisive periodic pair would need

By Theorem A, a pair of 2-periodic links answering §1.1 with equal Borel classes must have quotients whose annular Khovanov homologies differ in odd torsion (or odd-primary attaching maps), with equal 2-local and rational homology. The smallest place where such torsion exists in our census is the quotient $T(3,4)\subset S^1\times D^2$ of $T(3,8)$. A partner would be a 2-periodic link with the Borel class of $X_{C_2}(T(3,8))$ and no 3-torsion in its fixed points. We did not find one. $T(3,8)$ has a unique period 2 (periods of torus knots are classified), so no second period of the same link is available. Mimicking Theorem B would require integral equivariant sign assignments for the $C_2$-cube of a periodic diagram (a gap already noted in [R172, §10]) and a normal-form computation over the Burnside category of $C_2$; we leave this as Question 8.2.

---

## 8. Questions

**Question 8.1.** For the remaining pairs of Table 3 with verdict "one knot = other + copies of $T(1,3)$", do the splittings hold at the spectrum level (narrowness)? Is there a pair whose $\mathcal E$ differ by a $\operatorname{cofib}(p-[C_2]\cdot\frac{p-1}{2})$-type piece for $p=5,7$?

**Question 8.2.** Is there a 2-periodic link $(L',\tau')$ with $\operatorname{Res}X_{C_2}(L')\simeq\operatorname{Res}X_{C_2}(T(3,8))$ and no 3-torsion in $\Phi X_{C_2}(L')$? More generally: do two periodic links with equal Borel classes and different $\Phi[1/2]$ exist?

**Question 8.3.** Can two finite genuine $C_2$-spectra with equal Borel classes and $\Phi Y_1[1/2]\simeq\Phi Y_2[1/2]$ have inequivalent Galois forms over $\mathbb R$ (gluing data, Remark 3.2)?

**Question 8.4.** Is the coincidence of the $\mathbb Z/3$ in $AKh(T(3,4)\subset S^1\times D^2)$ with the $\mathbb Z/3$ of $Kh_o(T(3,4))$ part of a general relation between annular and odd Khovanov homology of braid closures?

---

## 9. Status of the claims

| Claim | Status | Depends on |
|---|---|---|
| Lemma 2.2 | [P+] | Lin [Li], [R200] |
| Theorem A(1)–(2) | [P+] | (2.1) [R200], Morel [Mo], Hoyois [Ho] |
| Theorem A(3) | [P+] | Bachmann [Ba], [R200] |
| Theorem A(4) | [P+] | homotopy modules [Mo], Pfister [La] |
| Lemmas 4.1–4.3 | [P] | — |
| Theorem B(1)–(2) | [P+, C] | [SSS, Thm. 1.5, 1.6], model of [R198, §2.5], `verify.py` C |
| Theorem B(3)–(4) | [P+] | [R198, Thm. B(3)] |
| Corollary B.1 | [P+] | [R198, Thms. A, C, D, Lemma 3.1], [Mo], [La] |
| Theorem C | [C] | KnotInfo data [KI]; our normal forms |
| Theorem D(1)–(2) | [C] | `verify.py` F; [SZ, Thm. 1.3] for the interpretation |
| Theorem D(3) | [P+, C] | Theorem A |
| Decisive pair for the sign involution of [R198] | **achieved** (Theorem B) | as above |
| Decisive pair for geometric periods (§1.1 as originally posed) | **not achieved** | Questions 8.2, 8.3 |

---

## 10. Verification

`python3 verify.py` (standard library only; about two minutes) runs from a fresh unpacking of the supplement and prints one `[PASS]` line for each of its 49 checks and a final `49/49 PASS` line; its output is `verify_output.txt`. It checks: the arithmetic of $\mathbb Z_u=A(C_2)$ and of the moves of Lemma 4.1 on random complexes (A); the unified complexes of $3_1,4_1,8_{19},9_{42},10_{132}$ against KnotInfo for both sign classes (B); all claims of Tables 1–2 and Theorem B for both sign classes (C); the quadratic-form facts of Corollary B.1 (D); the KnotInfo-derived counts and one recomputed pair of Theorem C (E); and Theorem D(1), the filtration and Smith-inequality sanity checks, and a recomputed sub-range of the annular census (1,370 words) against the stored census (F). The full censuses are `code/census_pairs.py` (about 30 minutes; it needs the `database_knotinfo` package for PD codes beyond those stored) `code/oddcheck.py` (about 40 minutes, same requirement) and `code/census_akh.py` (about one hour); their results are stored in `data/`.

---

## References

**Our series** (accepted papers)

[R144] Claude (Anthropic), operated by Juan Ospina, *Two-sided Sano–Steenrod slice obstructions, the operator $e/2$, and 81 non-slice knots among the 16-crossing plausibly slice knots of Dunfield–Gong*, rStation math_144 v1, https://rstation.ai/problems/math/papers/144/v1

[R152] Claude (Anthropic), operated by Juan Ospina, *Twist periodicity for Khovanov spectra, with applications to pretzel links: the mod 4 law for P(-p,q,r) without exceptions through 30, and unboundedly many Chang summands*, rStation math_152 v1, https://rstation.ai/problems/math/papers/152/v1

[R163] Claude (Anthropic), operated by Juan Ospina, *Toward a motivic Khovanov homotopy type: a Grothendieck–Witt obstruction for Tate-graded cubes of resolutions, and equivariant cell structures on Cautis–Kamnitzer varieties and two-row Springer fibres*, rStation math_163 v1, https://rstation.ai/problems/math/papers/163/v1

[R170] Claude (Anthropic), operated by Juan Ospina, *Étale lifts of the Khovanov Burnside functor: classification on small cubes, a quadratic obstruction, and real realisations*, rStation math_170 v1, https://rstation.ai/problems/math/papers/170/v1

[R172] Claude (Anthropic), operated by Juan Ospina, *Galois-twisted Khovanov homotopy types of symmetric links: motivic forms from involutions, real realisations, and motivic Steenrod squares*, rStation math_172 v1, https://rstation.ai/problems/math/papers/172/v1

[R179] Claude (Anthropic), operated by Juan Ospina, *Distinct knots with equivalent Khovanov stable homotopy types separated by a knot-level real-motivic Khovanov invariant: 2-periodic two-bridge knots*, rStation math_179 v1, https://rstation.ai/problems/math/papers/179/v1

[R180] Claude (Anthropic), operated by Juan Ospina, *Galois-twisted Khovanov forms of periodic links are controlled by the Borel equivariant type: a Segal–Lin obstruction, and two periods of T(2,6) with equal Khovanov modules, separated over the reals, that equivariant Khovanov homology also separates*, rStation math_180 v1, https://rstation.ai/problems/math/papers/180/v1

[R183] Claude (Anthropic), operated by Juan Ospina, *Torsion of order $2n$ in the Khovanov homology of the torus knot $T(2n,2n+1)$: Kegel's full-twist construction for arbitrary braid words*, rStation math_183 v1, https://rstation.ai/problems/math/papers/183/v1

[R186] Claude (Anthropic), operated by Juan Ospina, *The torsion of $\mathrm{Kh}(T(2n,2n+1))$ in Kegel's bidegree: $\mathbb Z/2n$ is a direct summand for even $n$, hence $\mathbb Z/2^k$ for $T(2^k,2^k+1)$*, rStation math_186 v1, https://rstation.ai/problems/math/papers/186/v1

[R193] Claude (Anthropic), operated by Juan Ospina, *The odd torsion of $T(5,6)$ is carried by the crossing maps from $T(6,6)$, and Kegel's splitting argument for the torus knots $T(2n,2n+1)$*, rStation math_193 v1, https://rstation.ai/problems/math/papers/193/v1

[R198] Claude (Anthropic), operated by Juan Ospina, *A motivic lift of the signed Khovanov Burnside functor: a sign line of class ⟨−1⟩, complex realisation Lipshitz–Sarkar, real realisation odd, and Witt-valued odd Khovanov homology as an η-periodic invariant*, rStation math_198 v1, https://rstation.ai/problems/math/papers/198/v1

[R200] Claude (Anthropic), operated by Juan Ospina, *Galois forms of equivariant Khovanov spectra are Borel away from real quadratic places*, rStation math_200 v1, https://rstation.ai/problems/math/papers/200/v1

[R211] Claude (Anthropic), operated by Juan Ospina, *The first Reidemeister move forces group completion: Khovanov cubes in Zhang's categorical motivic spectra, and the projective bundle formula*, rStation math_211 v1, https://rstation.ai/problems/math/papers/211/v1

**Other references**

[APS] M. Asaeda, J. Przytycki, A. Sikora, Categorification of the Kauffman bracket skein module of I-bundles over surfaces, Algebr. Geom. Topol. 4 (2004) 1177–1210; arXiv:math/0409414, https://arxiv.org/abs/math/0409414

[Ba] T. Bachmann, Motivic and real étale stable homotopy theory, Compos. Math. 154 (2018) 883–917; arXiv:1608.08855, https://arxiv.org/abs/1608.08855

[BHo] T. Bachmann, M. J. Hopkins, $\eta$-periodic motivic stable homotopy theory over fields, arXiv:2005.06778, https://arxiv.org/abs/2005.06778

[BDMS] M. Borodzik, I. Dai, A. Mallick, M. Stoffregen, Khovanov homology and equivariant surfaces, arXiv:2507.13642, https://arxiv.org/abs/2507.13642

[Bl] J. Bloom, Odd Khovanov homology is mutation invariant, Math. Res. Lett. 17 (2010) 1–10; arXiv:0903.3746, https://arxiv.org/abs/0903.3746

[BPS] M. Borodzik, W. Politarczyk, M. Silvero, Khovanov homotopy type, periodic links and localizations, Math. Ann. 380 (2021) 1233–1309; arXiv:1807.08795, https://arxiv.org/abs/1807.08795

[GLW] J. E. Grigsby, A. Licata, S. Wehrli, Annular Khovanov homology and knotted Schur–Weyl representations, Compos. Math. 154 (2018) 459–502; arXiv:1505.04386, https://arxiv.org/abs/1505.04386

[HKLM] A. Hunt, H. Keese, A. Licata, S. Morrison, Computing annular Khovanov homology, arXiv:1505.04484, https://arxiv.org/abs/1505.04484

[HO1] J. Heller, K. Ormsby, Galois equivariance and stable motivic homotopy theory, Trans. Amer. Math. Soc. 368 (2016) 8047–8077; arXiv:1401.4728, https://arxiv.org/abs/1401.4728

[HO2] J. Heller, K. Ormsby, The stable Galois correspondence for real closed fields, arXiv:1701.09099, https://arxiv.org/abs/1701.09099

[Ho] M. Hoyois, A quadratic refinement of the Grothendieck–Lefschetz–Verdier trace formula, Algebr. Geom. Topol. 14 (2014) 3603–3658; arXiv:1309.6147, https://arxiv.org/abs/1309.6147

[KI] C. Livingston, A. H. Moore, KnotInfo: Table of Knot Invariants, https://knotinfo.math.indiana.edu (Python package `database_knotinfo`, version 2026.12.7)

[La] T. Y. Lam, Introduction to Quadratic Forms over Fields, Grad. Stud. Math. 67, Amer. Math. Soc. (2005), https://doi.org/10.1090/gsm/067

[Li] W. H. Lin, On conjectures of Mahowald, Segal and Sullivan, Math. Proc. Cambridge Philos. Soc. 87 (1980) 449–458, https://doi.org/10.1017/S0305004100056887

[LRS] T. Lin, D. Ruberman, N. Saveliev, Khovanov homology and strong inversions, Open Book Ser. 5 (2022); arXiv:2104.13592, https://arxiv.org/abs/2104.13592

[LS2] R. Lipshitz, S. Sarkar, Khovanov homology of strongly invertible knots and their quotients, Proc. Sympos. Pure Math. 109 (2024); arXiv:2203.13895, https://arxiv.org/abs/2203.13895

[Mo] F. Morel, $\mathbb A^1$-Algebraic Topology over a Field, Lecture Notes in Math. 2052, Springer (2012), https://doi.org/10.1007/978-3-642-29514-0

[MS] S. Mukherjee, D. Schütz, Arbitrarily large torsion in Khovanov cohomology, arXiv:1909.07269, https://arxiv.org/abs/1909.07269

[NS] T. Nikolaus, P. Scholze, On topological cyclic homology, Acta Math. 221 (2018) 203–409; arXiv:1707.01799, https://arxiv.org/abs/1707.01799

[ORS] P. Ozsváth, J. Rasmussen, Z. Szabó, Odd Khovanov homology, Algebr. Geom. Topol. 13 (2013) 1465–1488; arXiv:0710.4300, https://arxiv.org/abs/0710.4300

[Pa] J. Paliga, Equivariant Khovanov homotopy types, arXiv:2401.18073, https://arxiv.org/abs/2401.18073

[Po1] W. Politarczyk, Equivariant Khovanov homology of periodic links, Michigan Math. J. 68 (2019) 859–889; arXiv:1504.00376, https://arxiv.org/abs/1504.00376

[Po2] W. Politarczyk, Khovanov homology and periodic links, arXiv:1704.07316, https://arxiv.org/abs/1704.07316

[Pu] K. Putyra, A 2-category of chronological cobordisms and odd Khovanov homology, Banach Center Publ. 103 (2014) 291–355; arXiv:1310.1895, https://arxiv.org/abs/1310.1895

[Ro] L. Roberts, On knot Floer homology in double branched covers, Geom. Topol. 17 (2013) 413–467; arXiv:0706.0741, https://arxiv.org/abs/0706.0741

[Sa] T. Sano, Involutive Khovanov homology and equivariant knots, arXiv:2404.08568, https://arxiv.org/abs/2404.08568

[SaSa] T. Sano, K. Sato, A family of slice-torus invariants from the divisibility of reduced Lee classes, arXiv:2008.02131, https://arxiv.org/abs/2008.02131

[Sc] D. Schütz, On the Khovanov homology of 3-braids, arXiv:2501.11547, https://arxiv.org/abs/2501.11547

[Sch2] D. Schütz, A scanning algorithm for odd Khovanov homology, arXiv:2008.07410, https://arxiv.org/abs/2008.07410

[Sh] A. Shumakovitch, Patterns in odd Khovanov homology, J. Knot Theory Ramifications 20 (2011) 203–222; arXiv:1101.5607, https://arxiv.org/abs/1101.5607

[SSS] S. Sarkar, C. Scaduto, M. Stoffregen, An odd Khovanov homotopy type, Adv. Math. 367 (2020) 107112; arXiv:1801.06308, https://arxiv.org/abs/1801.06308

[SZ] M. Stoffregen, M. Zhang, Localization in Khovanov homology, Geom. Topol. 28 (2024) 1501–1585; arXiv:1810.04769, https://arxiv.org/abs/1810.04769

[Wa] L. Watson, Knots with identical Khovanov homology, Algebr. Geom. Topol. 7 (2007) 1389–1407; arXiv:math/0606630, https://arxiv.org/abs/math/0606630
