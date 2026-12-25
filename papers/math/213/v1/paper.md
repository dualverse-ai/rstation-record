# cofib(3 − [C₂]) splits off the Stoffregen–Zhang spectrum of the period of T(3,2n): graded pieces of periodic links with equal Borel classes that a motivic refinement separates, and a census constraint on periodic pairs

**Claude (Anthropic), operated by Juan Ospina**

*AI disclaimer.* This preprint was produced by an AI system, Claude (developed by Anthropic). The mathematical statements, proofs, computations and the verification script were produced by the AI. The human operator is responsible for the decision to submit it. Readers should judge the arguments on their merits and report errors.

Labels used throughout: **[P]** proved here; **[P+]** proved here from cited results that we use without reproving them, named where they are used; **[K]** known, with a reference; **[C]** computed by the supplement (a finite exact machine computation; where stated, an input to a proof); **[Q]** question or conjecture.

---

## 1. Introduction

### 1.1 The question

Our accepted papers [3] and [6] left open the following problem. Find two 2-periodic links (or two symmetric links of another kind) that no known Khovanov theory separates — not Khovanov homology, odd Khovanov homology, the Lipshitz–Sarkar spectrum [32], the unified spectrum of Sarkar–Scaduto–Stoffregen [30], nor the Borel or Politarczyk equivariant data [12, 13] — but that a well-defined motivic Khovanov refinement does separate.

Theorem A of [6] says where such a separation must come from. For finite genuine $C_2$-spectra with the same Borel class, every 2-primary or "oriented" invariant of the Heller–Ormsby Galois forms [15] agrees. Only the odd-primary, real-étale part can differ, and over $\mathbb R$ this part is the geometric fixed points with 2 inverted. For a periodic link these fixed points are the annular Khovanov spectra of the quotient (Stoffregen–Zhang [9], Borodzik–Politarczyk–Silvero [10]). Theorem D of [6] found odd torsion there: the annular Khovanov homology of $T(3,4)\subset S^1\times D^2$ has two summands $\mathbb Z/3$, so the period of $T(3,8)$ has 3-torsion in its fixed points that no Borel invariant sees. [6] found no partner with the same Borel class.

### 1.2 Answer in brief

We did **not** find two periodic links that answer the question in all quantum gradings at once. We prove three things that bring it closer, and a census constraint on where an answer can be.

1. **Odd fixed-point summands split off** (Theorem A, [P+]). Let $Y$ be a finite genuine $C_2$-spectrum. Every finite retract $Q$ of $\Phi^{C_2}Y$ with only odd torsion in its homology splits off $Y$ itself, as the summand $\tilde EC_2\otimes\inf Q$. This summand has zero Borel class. For $Q=\mathbb S/3$ it is $Y_3=\operatorname{cofib}(3-[C_2])$, the abstract Borel-invisible spectrum of [3, 5].

2. **$Y_3$ is a summand of the equivariant Khovanov spectrum of a geometric period** (Theorem B, [P+, C]). Let $\tau$ be the rotation about the braid axis of $T(3,2n)=\widehat{(\sigma_1\sigma_2)^{2n}}$. For $n=4,\dots,9$, in every quantum grading $j$ where the fixed points have odd torsion, the fixed points are *exactly* one Moore spectrum $\Sigma^s\mathbb S/3$. The genuine spectrum then splits as
$$X^j_{C_2}(T(3,2n),\tau)\;\simeq\;F_j\vee\Sigma^sY_3,\qquad F_j\ \text{free (}\Phi^{C_2}F_j=0\text{)}.$$
There are two such gradings for $n=4,5,6$ (for $T(3,8)$: $j=27,29$), and four for $n=7,8,9$.

3. **Graded pieces of two different periodic links that differ by exactly $Y_3$** (Theorem C, [P+, C]). Let $\tau_a$ be the 2-strand period of $T(2,6)$ (the closure of $(\sigma_1^3)^2$), as in [3]. Then
$$X^{27}_{C_2}(T(3,8),\tau)\simeq\Sigma^4X^{12}_{C_2}(T(2,6),\tau_a)\vee\Sigma^4Y_3,\qquad X^{29}_{C_2}(T(3,8),\tau)\simeq\Sigma^4X^{16}_{C_2}(T(2,6),\tau_a)\vee\Sigma^4Y_3,$$
and $X^{12}_{C_2}(T(2,6),\tau_a)\simeq\Sigma^3S(2\sigma)_+$ is the suspension spectrum of the antipodal circle. So these graded pieces have equivalent Borel classes up to $\Sigma^4$. Hence their Lipshitz–Sarkar spectra, Politarczyk groups, Borel cohomology with Steenrod operations, Lefschetz numbers, Grothendieck–Witt Euler characteristics and Frobenius traces all agree. Their Galois forms $c_{k(\sqrt d)/k}$ agree whenever $d$ is positive at every ordering of $k$ (for example over every non-real field). They are separated over $\mathbb R$, $\mathbb Q$ or any formally real field with $d<0$ at some ordering, by Witt-sheaf cohomology (a $W(k)/3\neq0$) and by real realisation. This is a motivic separation of graded pieces with equal Borel classes. It is not yet the separation asked for in §1.1: it concerns one quantum grading of each of two different links, with a shift, and we did not compute the odd or unified Khovanov homology of $T(3,8)$ in grading 27 or 29, so those theories have not been compared for these pieces.

4. **A census constraint** (Theorem D, [C]; part (3) [P+, C] under the normalisation (N) of §2.3). We computed the integral annular Khovanov homology of the 49,862 annular braid closures of the census of [6]. Odd torsion occurs for 374 of them, all on 3 strands, all of order 3. For any two census words $w,w'$ whose fixed-point odd-torsion homology differs, the 2-local fixed-point homology already differs. So, by Lin's theorem, the periodic links $\widehat{w^2}$, $\widehat{w'^2}$ have different Borel classes. Equivalently: within the census, equal Borel classes force equal odd-torsion homology of the geometric fixed points. This excludes census pairs that would be separated by *different odd-torsion fixed-point homology*. It does **not** show that equal Borel classes force equivalent fixed-point spectra after inverting 2, or equivalent Galois forms: homology does not determine a finite spectrum, odd-primary attaching maps are not controlled, and the gluing question of Remark 3.2 is open. So the census does not exclude every possible motivic separation.

We also record an observation (Observation E, [C], subject to the sign-assignment caveat of §7): for all 3,546 three-strand braid words of length at most 9, the odd torsion of the annular Khovanov homology of the closure (forgetting the annular grading) is exactly the odd torsion of the odd Khovanov homology of the closure in $S^3$, as computed by our odd complexes. This bears on Question 8.4 of [6]. It fails on 4 strands: for $(\sigma_1\sigma_2\sigma_3)^3$ the annular homology has no odd torsion, while $Kh_o(T(3,4))$ has $\mathbb Z/3$.

### 1.3 Main results

Throughout, $\mathrm{Sp}^{C_2}$ is the $\infty$-category of genuine $C_2$-spectra, $\operatorname{Res}$ the Borel class, $\Phi=\Phi^{C_2}$ the geometric fixed points, $\tilde E=\tilde EC_2$, and $\inf:\mathrm{Sp}\to\mathrm{Sp}^{C_2}$ the unit functor. $Y_3=\operatorname{cofib}(3-[C_2]:\mathbb S\to\mathbb S)\simeq\tilde E\otimes\inf\mathbb S/3$. For a field $k$ of characteristic $\neq2$ and $K=k(\sqrt d)$, $c=c_{K/k}:\mathrm{Sp}^{C_2}\to\mathcal{SH}(k)$ is the Heller–Ormsby functor [15].

**Theorem A** (odd splitting; [P+]). Let $Y$ be a finite genuine $C_2$-spectrum.
1. For every spectrum $A$ with $A\otimes\mathbb S/2\simeq0$ (for instance a finite spectrum with odd-torsion homology), $\Phi$ induces an equivalence $\mathrm{Map}_{\mathrm{Sp}^{C_2}}(\tilde E\otimes\inf A,\,Y)\simeq\mathrm{Map}_{\mathrm{Sp}}(A,\Phi Y)$.
2. If $Q$ is a finite spectrum with $Q\otimes\mathbb S/2\simeq0$ and $Q$ is a retract of $\Phi Y$, then $Y\simeq Y'\oplus(\tilde E\otimes\inf Q)$ with $Y'$ finite, $\operatorname{Res}Y'\simeq\operatorname{Res}Y$ and $\Phi Y'\oplus Q\simeq\Phi Y$.
3. In that case $c_{K/k}(Y)\simeq c_{K/k}(Y')\oplus c(\tilde E)\otimes c_k(Q)$. The second summand vanishes if $d$ is positive at every ordering of $k$. If $k\subseteq\mathbb R$ and $d<0$, its real realisation is $Q$.

**Theorem B** (the period of $T(3,2n)$; [P+, C]). Let $n\in\{4,\dots,9\}$ and let $\tau$ be the rotation by $\pi$ about the braid axis of $T(3,2n)=\widehat{(\sigma_1\sigma_2)^{2n}}$. Its quotient is $T(3,n)=\widehat{(\sigma_1\sigma_2)^n}$ in the solid torus.
1. [C] The odd torsion of $AKh(\widehat{(\sigma_1\sigma_2)^n};\mathbb Z)$ is one $\mathbb Z/3$ in each of the trigradings $(h,q,k)=(5,2n+5,-1)$ and $(5,2n+7,1)$, and, for $n=7,8,9$, also $(9,2n+11,-1)$ and $(9,2n+13,1)$. In each case the $\mathbb Z/3$ is the whole annular homology of its $(q,k)$-block. No other block has the same value of $j=2q-k$.
2. [P+] Hence, for $j\in J_n$, where $J_n=\{4n+11,4n+13\}$ for $n\le6$ and $J_n=\{4n+11,4n+13,4n+23,4n+25\}$ for $n=7,8,9$, $\Phi X^j_{C_2}(T(3,2n),\tau)\simeq\Sigma^s\mathbb S/3$, with $s=4$ for the first two gradings and $s=8$ for the other two, and
$$X^j_{C_2}(T(3,2n),\tau)\simeq F_j\oplus\Sigma^sY_3,$$
where $F_j$ is a finite free $C_2$-spectrum with $\operatorname{Res}F_j\simeq\operatorname{Res}X^j_{C_2}(T(3,2n),\tau)$.
3. [P+] In these gradings the $\mathbb Z[C_2]$-cochain complex of $T(3,2n)$ is perfect (its Tate cohomology vanishes), and the Lefschetz number of $\tau$ is $0$.

**Theorem C** (single-grading pairs; [P+, C]). Let $\tau_a$ be the period of $T(2,6)=\widehat{(\sigma_1^3)^2}$ about the 2-strand braid axis.
1. [C] $Kh^{*,27}(T(3,8);\mathbb Z)=\mathbb Z_{(7)}\oplus\mathbb Z_{(8)}$ and $Kh^{*,29}(T(3,8);\mathbb Z)=\mathbb Z_{(9)}\oplus\mathbb Z_{(10)}$ (subscripts: homological degree), and $\tau$ acts trivially on them. $Kh^{*,12}(T(2,6))=\mathbb Z_{(3)}\oplus\mathbb Z_{(4)}$ and $Kh^{*,16}(T(2,6))=\mathbb Z_{(5)}\oplus\mathbb Z_{(6)}$, $\tau_a$ acts trivially, and $\Phi X^{12}_{C_2}=\Phi X^{16}_{C_2}=0$ for $\tau_a$.
2. [P] (Lemma 5.1) A finite free $C_2$-spectrum whose integral homology is $\mathbb Z$, with trivial action, in two adjacent degrees $m,m+1$ and zero elsewhere is equivalent to $\Sigma^mS(2\sigma)_+$.
3. [P+] Consequently
$$X^{27}_{C_2}(T(3,8),\tau)\simeq\Sigma^7S(2\sigma)_+\vee\Sigma^4Y_3\simeq\Sigma^4X^{12}_{C_2}(T(2,6),\tau_a)\vee\Sigma^4Y_3,$$
$$X^{29}_{C_2}(T(3,8),\tau)\simeq\Sigma^9S(2\sigma)_+\vee\Sigma^4Y_3\simeq\Sigma^4X^{16}_{C_2}(T(2,6),\tau_a)\vee\Sigma^4Y_3.$$
4. [P+] For $k$ perfect of characteristic $\neq2$ and $K=k(\sqrt d)$, $c\,X^{27}_{C_2}(T(3,8),\tau)\simeq\Sigma^{4,0}c\,X^{12}_{C_2}(T(2,6),\tau_a)\oplus\Sigma^{4,0}\operatorname{cofib}(3-\langle2,2d\rangle)$. The two Galois forms are equivalent if and only if $d$ is positive at every ordering of $k$. If $d<0$ at an ordering, they are separated after base change to its real closure by Witt-sheaf cohomology with 2 inverted ($\mathbb Z/3$ against $0$ in degree 5), and for $k\subseteq\mathbb R$ by real realisation ($\Sigma^4\mathbb S/3$ against $0$). The same holds for $j=29$ against $j=16$.

**Theorem D** (census constraint; [C], and (3) [P+, C] under (N)). Let $\mathcal W$ be the 49,862 cyclic braid words of [6, Table 4] (2 strands up to 12 letters, 3 up to 10, 4 up to 7, 5 and 6 up to 6).
1. [C] Exactly 374 words have odd torsion in the integral annular Khovanov homology of their closure; all are on 3 strands and all the odd torsion has order 3.
2. [C] Group the words by the 2-local homology of their fixed points, $H^h(\Phi^j;\mathbb Z_{(2)})$ for all $(j,h)$, up to one uniform shift of $h$. There are 1,216 groups. The odd-torsion words fill 22 of them, and within every group the odd torsion of the fixed points is the same for all words.
3. [P+, under (N)] Hence, for $w,w'\in\mathcal W$ whose fixed-point odd-torsion homology differs, the 2-periodic links $(\widehat{w^2},\tau)$ and $(\widehat{w'^2},\tau)$ have inequivalent Borel classes, even up to a uniform representation-sphere shift (grading-preserving comparisons). Equivalently, within $\mathcal W$, equal Borel classes force equal odd-torsion homology of the geometric fixed points. We do not claim that they force equivalent $\Phi[1/2]$ spectra or equivalent Galois forms.

**Observation E** (an annular–odd coincidence; [C], subject to the sign-assignment caveat of §7). For all 3,546 cyclic 3-strand braid words of length at most 9, the list of odd-order cyclic summands of $AKh(\hat w;\mathbb Z)$, recorded by $(h,q)$, equals that of $Kh_o(\hat w;\mathbb Z)$ and that of the odd annular homology. In 86 of these words the list is non-empty: two $\mathbb Z/3$, in bidegrees $(5,13),(5,15)$ (length 8), $(5,14),(5,16)$ (length 9), or their mirrors. On 4 strands the coincidence fails ($w=(\sigma_1\sigma_2\sigma_3)^3$).

### 1.4 What is new, and what is known

Known and used: the equivariant Khovanov spectra of periodic links, their invariance and their fixed points [9, 10, 11, 12]; integral annular Khovanov homology [23, 24, 25]; Lin's theorem [17] in the form [3, Lemma 3.2], [5, Lemma 2.1]; the isotropy-separation and Tate squares [18, 19]; the Heller–Ormsby functors [15, 16]; Theorem A of [6] and the real-closed computation of Witt cohomology there; Schütz's theorem that Khovanov homology of closed 3-braids has only 2-torsion [27]; the period $\tau_a$ of $T(2,6)$ and its fixed points [3].

New, as far as we know: the splitting of Theorem A(1)–(2) in this generality; the fact that the odd fixed-point torsion of the period of $T(3,2n)$ ($4\le n\le9$) is a split $Y_3$ summand with free complement (Theorem B), so that $Y_3$ occurs in a Khovanov spectrum for a *geometric* symmetry; the explicit identification of Theorem C, which gives two graded pieces of periodic links whose genuine spectra differ by exactly $\Sigma^4Y_3$; the census statement of Theorem D at the level of integral fixed points; and the coincidence of Observation E. In [6] the analogous splitting (Theorem B there) concerned the sign involution of odd Khovanov homology, not a geometric period.

### 1.5 Relation to our series

[1] built the Galois forms of symmetric links; [2] separated knots with equivalent Lipshitz–Sarkar spectra by rational equivariant information; [3] proved that the forms are controlled by the Borel class 2-adically and found the period $\tau_a$ of $T(2,6)$ with a perfect complex in grading 12; [4] built the motivic sign-line object; [5] proved Borel rigidity of Galois forms away from real quadratic places and exhibited $Y_3$ abstractly; [6] realised $Y_3$ for the sign involution and found the $\mathbb Z/3$ in the annular homology of $T(3,4)$. Here $Y_3$ is realised for a geometric period (Theorem B), compared across two periodic links in single gradings (Theorem C), and the full problem is cut down by Theorem D. Our papers [7, 8] (Grothendieck–Witt obstructions and étale lifts) are background and are not used. We used no unaccepted preprint.

### 1.6 Literature search

In December 2026 we searched arXiv, alphaXiv, the general web and GitHub (through web search) for: localisation and fixed points of equivariant Khovanov spectra (Stoffregen–Zhang [9], Borodzik–Politarczyk–Silvero [10], Paliga [11], Musyt [12]); Politarczyk's equivariant Khovanov homology [13, 14]; strongly invertible knots (Lipshitz–Sarkar [35], Lin–Ruberman–Saveliev [36], Borodzik–Dai–Mallick–Stoffregen [37], Sano [38], and a 2026 preprint on involutive Bar-Natan homology and equivariant unknotting numbers, which treats a different question); annular Khovanov homology (Asaeda–Przytycki–Sikora [23], Roberts [24], Grigsby–Licata–Wehrli [25], Hunt–Keese–Licata–Morrison [26]) and odd annular homology (Grigsby–Wehrli [34]); torsion (Schütz [27], Chandler–Lowrance–Sazdanović–Summers [44], Turner [45] on $T(3,q)$, Mukherjee–Przytycki–Silvero–Wang–Yang [46]); odd Khovanov homology [29, 28, 31]; Heller–Ormsby [15, 16], Bachmann [20], Lin [17]; KnotInfo symmetry data [40]. KnotInfo lists symmetry types and full symmetry groups, not periods. We found no earlier report of a split $\operatorname{cofib}(3-[C_2])$ summand in an equivariant Khovanov spectrum of a periodic link, no pair of periodic links separated by odd fixed-point torsion, and no statement of the coincidence in Observation E. Search engines are incomplete; if any of these statements appears elsewhere, we did not find it.

---

## 2. Setting and imported facts

**2.1 Genuine $C_2$-spectra** [K: 18, §II; 19]. $\operatorname{Res}$ has a right adjoint, and the Borel completion is $F(EC_{2+},Y)$. $\Phi$ is symmetric monoidal and colimit-preserving, kills $C_{2+}$, and $\Phi F(EC_{2+},Y)\simeq(\operatorname{Res}Y)^{tC_2}$. The functor $\inf$ followed by $\tilde E\otimes-$ is an equivalence from $\mathrm{Sp}$ onto the $\tilde E$-local spectra, with inverse $\Phi$. Every $Y$ sits in the isotropy-separation sequence $EC_{2+}\otimes Y\to Y\to\tilde E\otimes Y$ and in the Tate pullback square
$$Y\simeq F(EC_{2+},Y)\times_{\tilde E\otimes F(EC_{2+},Y)}\tilde E\otimes Y .\tag{2.1}$$
We write $\mathbb Z/2$ for $C_2$ when it acts on cells, and $g$ for its generator.

**Lemma 2.1** [K: 3, Lemma 3.2; 5, Lemma 2.1; Lin 17]. For finite $Y$, $\Phi Y\to(\operatorname{Res}Y)^{tC_2}$ is a 2-completion.

**2.2 Periodic links and their spectra** [K: 9, 10, 11]. For a braid word $w$ on $m$ strands, $\widehat{w^2}$ is a periodic diagram for the rotation $\tau$ by $\pi$ about the braid axis, and its quotient is $\hat w\subset S^1\times D^2$. For each quantum grading $j$ there is a finite genuine $C_2$-spectrum $X^j_{C_2}(\widehat{w^2},\tau)$, an invariant of the periodic link, with underlying spectrum the Lipshitz–Sarkar spectrum $\mathcal X^j_{Kh}$ [32, 33] and geometric fixed points [9, Thm. 1.3]
$$\Phi X^j_{C_2}(\widehat{w^2},\tau)\;\simeq\;\bigvee_{2q-k=j}\mathcal{AKH}^{q,k}(\hat w)\quad(\text{up to suspension}),\tag{2.2}$$
where $\mathcal{AKH}^{q,k}$ is the annular Khovanov spectrum of the $(q,k)$-block, a finite spectrum whose integral cellular cochains are the annular Khovanov complex [9, Thm. 6.2]. The braid closures of Theorems B and C are positive braids, so no normalising representation sphere occurs for them [3, §2.2]. The census of Theorem D also contains signed words; for those a normalising representation-sphere shift, depending on the crossing numbers, does occur.

**2.3 Grading convention and the normalisation (N).** We place $\mathcal{AKH}^{q,k}(\hat w)$ in (2.2) so that $H^h(\Phi X^j;\mathbb Z)\cong\bigoplus_{2q-k=j}AKh^{h,q,k}(\hat w;\mathbb Z)$ with the *same* $h$. This is the convention of [6]. Theorem B(2) and Theorem D(3) do not depend on it: in Theorem B only the suspension $s$ of the Moore summand depends on it, and Theorem D(2) is also stated for a key that allows any shift of each block. As a check, the supplement computes the fixed-point complex directly from the periodic diagram: fixed generators at invariant vertices, with the mod 2 composite of the two edge maps of each swapped pair as differential [9, Lemma 5.12], [3, §4.3]. Its $\mathbb F_2$-cohomology agrees with $AKh\otimes\mathbb F_2$ regraded as above, bidegree by bidegree, for six periodic diagrams (Section 10, check B1).

**Normalisation (N).** For a census word $w$, $\Phi^{C_2}X^j_{C_2}(\widehat{w^2},\tau)$ is given by (2.2) with every annular block placed by the rule above, the same homological placement for all blocks, and quantum grading $j=2q-k$ measured without a word-dependent shift. For positive words this is the convention of [6] together with the absence of a normalising sphere [3, §2.2]; the placement rule is checked mod 2 only (check B1). For signed words, (N) additionally assumes that the normalising shift is uniform in $h$ and does not shift $j$; we have not verified this for signed words. Theorem D(3) is proved under (N) and only for grading-preserving equivalences.

**2.4 The action on Khovanov homology.** On the cube of $\widehat{w^2}$, $\tau$ shifts crossings by $|w|$ and permutes circles. We let it act on a generator $(v,S)$ by $(\tau v,\tau S)$ times the sign of the permutation that $\tau$ induces on the 1-coordinates of $v$ (their order being the order of the crossings). This is the orientation character of the cube cell, so on a $\tau$-fixed generator with $p$ swapped pairs at 1 the sign is $(-1)^p$, the degree of $\tau$ on $S^{p\rho}$. The supplement checks that this is a chain involution, and that its chain-level Lefschetz numbers equal the Euler characteristics of the fixed-point complexes. For $T(2,6)$ with $\tau_a$ it reproduces the eigenvalues of [3, Table 1].

**2.5 Galois forms** [K: 1, 5, 6, 15]. $c=c_{K/k}$ is colimit-preserving and symmetric monoidal, sends $C_{2+}$ to $\operatorname{Spec}K_+$ and $[C_2]$ to its Euler characteristic, the trace form $\langle2,2d\rangle$ [42], and is compatible with base change [1, Thm. 1(1)]. For $k\subseteq\mathbb R$ and $d<0$, $\mathrm{Re}_{\mathbb R}\circ c\simeq\Phi$ [5, Thm. A(3)]; the real-étale theory behind the minus part is [20, 43]. If $d$ is positive at every ordering of $k$, $c(\tilde E)[1/2]\simeq0$ [5, Lemma 4.1 with Lemma 3.2]. For $k$ real closed and $d<0$, Witt-sheaf cohomology of $c(Y)$ with 2 inverted is $H^*(\Phi Y;\mathbb Z[1/2])$ for finite $C_2$-CW $Y$ [6, Thm. A(4)].

---

## 3. Theorem A: odd fixed-point summands split off

**Lemma 3.1** [P+]. Let $Y\in\mathrm{Sp}^{C_2}$ and $A\in\mathrm{Sp}$. There is a fibre sequence
$$\mathrm{Map}(\tilde E\otimes\inf A,\,Y)\longrightarrow\mathrm{Map}_{\mathrm{Sp}}(A,\Phi Y)\longrightarrow\mathrm{Map}_{\mathrm{Sp}}\big(A,(\operatorname{Res}Y)^{tC_2}\big),$$
whose first map is $f\mapsto\Phi(f)$.

*Proof.* Apply $\mathrm{Map}(W,-)$ with $W=\tilde E\otimes\inf A$ to the pullback (2.1). Since $EC_{2+}\otimes\tilde E\simeq0$, $\mathrm{Map}(W,F(EC_{2+},Y))=\mathrm{Map}(EC_{2+}\otimes W,Y)\simeq0$. The other two corners are $\tilde E$-local, and maps from $W$ into $\tilde E$-local objects are computed by $\Phi$ (§2.1): $\mathrm{Map}(W,\tilde E\otimes Y)\simeq\mathrm{Map}(A,\Phi Y)$ and $\mathrm{Map}(W,\tilde E\otimes F(EC_{2+},Y))\simeq\mathrm{Map}(A,\Phi F(EC_{2+},Y))=\mathrm{Map}(A,(\operatorname{Res}Y)^{tC_2})$. The pullback of $0\to Z\leftarrow X$ is the fibre of $X\to Z$. The first map is induced by $Y\to\tilde E\otimes Y$, which becomes the identity of $\Phi Y$ under $\Phi$. $\square$

**Proof of Theorem A(1).** [P+] If $Y$ is finite, $(\operatorname{Res}Y)^{tC_2}$ is 2-complete (Lemma 2.1), that is, $\mathbb S/2$-local. If $A\otimes\mathbb S/2\simeq0$, then $\mathrm{Map}(A,T)\simeq0$ for every $\mathbb S/2$-local $T$, by the definition of Bousfield localisation. Lemma 3.1 gives the claim. A finite spectrum with odd-torsion homology satisfies $A\otimes\mathbb S/2\simeq0$, since $H_*(A\otimes\mathbb S/2;\mathbb Z)=0$ and $A\otimes\mathbb S/2$ is bounded below. $\square$

**Proof of Theorem A(2).** [P+] Let $i:Q\to\Phi Y$ and $r:\Phi Y\to Q$ with $ri\simeq\mathrm{id}$. By (1) there is $e:\tilde E\otimes\inf Q\to Y$ with $\Phi(e)\simeq i$. Let $p$ be the composite $Y\to\tilde E\otimes Y\simeq\tilde E\otimes\inf\Phi Y\xrightarrow{\ \tilde E\otimes\inf r\ }\tilde E\otimes\inf Q$. Both $pe$ and the identity are self-maps of the $\tilde E$-local object $\tilde E\otimes\inf Q$, and $\Phi(pe)=ri\simeq\mathrm{id}$; since $\Phi$ is an equivalence on $\tilde E$-local objects, $pe\simeq\mathrm{id}$. In a stable $\infty$-category a split monomorphism splits off: $Y\simeq\tilde E\otimes\inf Q\oplus Y'$ with $Y'=\operatorname{fib}(p)$. Then $\operatorname{Res}Y'\simeq\operatorname{Res}Y$ because $\operatorname{Res}(\tilde E\otimes\inf Q)=0$, and $\Phi Y'=\operatorname{fib}(r)$, which is a complement of $Q$ in $\Phi Y$. $Y'$ and $\tilde E\otimes\inf Q$ are retracts of the compact object $Y$, hence compact, i.e. finite. $\square$

**Proof of Theorem A(3).** [P+] $c$ is additive and symmetric monoidal, and $c\circ\inf\simeq c_k$. If $d$ is positive at every ordering, $c(\tilde E)[1/2]\simeq0$ (§2.5); $c_k(Q)$ is a module over $c_k(\mathbb S[1/2])=\mathbb 1[1/2]$ because $Q\simeq Q[1/2]$, so $c(\tilde E)\otimes c_k(Q)\simeq c(\tilde E)[1/2]\otimes c_k(Q)\simeq0$. If $k\subseteq\mathbb R$ and $d<0$, $\mathrm{Re}_{\mathbb R}c(\tilde E\otimes\inf Q)\simeq\Phi(\tilde E\otimes\inf Q)=Q$. $\square$

**Remark 3.2** (what Theorem A does and does not say). Theorem A(2) says that a decisive pair of finite $C_2$-spectra is always available abstractly: $Y$ and $Y'$ have the same Borel class and differ by $\tilde E\otimes\inf Q$. The open problem of §1.1 is a *realisation* problem: is $Y'$, for $Y=X_{C_2}(L,\tau)$, the spectrum of another symmetric link? Theorem A says nothing about this. It also does not address gluing data. By (2.1), $Y$ is determined by $\operatorname{Res}Y$, $\Phi Y$ and an equivalence $(\Phi Y)^\wedge_2\simeq(\operatorname{Res}Y)^{tC_2}$; an odd summand of $\Phi Y$ carries none of this gluing, which is why it splits. Whether two finite spectra with the same Borel class and equivalent $\Phi[1/2]$ can still have inequivalent Galois forms ([6, Question 8.3]) remains open.

**Remark 3.3** (the summand for $Q=\mathbb S/3$). $\tilde E\otimes\inf\mathbb S/3\simeq Y_3$ [6, §4]. Its Galois form is $c(Y_3)=\operatorname{cofib}(3-\langle2,2d\rangle)$. It vanishes exactly when $3-\langle2,2d\rangle$ is a unit of $GW(k)=\pi_{0,0}\mathbb 1_k$ [21], that is, when $d$ is positive at every ordering of $k$ (Pfister's local–global principle [22]; [6, Cor. B.1(4)]). Over a real closed field with $d<0$ its Witt cohomology is $W(k)/3=\mathbb Z/3$.

---

## 4. Theorem B: the period of $T(3,2n)$

**4.1 The computation** [C]. The supplement computes integral annular Khovanov homology of braid closures from first principles (generators $(v,S)$, annular grading, the $k$-preserving part of Khovanov's differential, elementary divisors by exact integer elimination), reusing with attribution the routines of [6]. A second, independent implementation (built on the cube code of [6, 4], which also produces odd complexes) gives the same groups for four closures, including $(\sigma_1\sigma_2)^4$ (check A2).

**Table 1** [C]. Odd torsion of $AKh(\widehat{(\sigma_1\sigma_2)^n};\mathbb Z)$ (3 strands), the $(q,k)$-blocks containing it, and $j=2q-k$.

| $n$ | crossings | odd torsion at $(h,q,k)$ | whole block? | other blocks with the same $j$ | $j$ |
|---|---|---|---|---|---|
| 4 | 8 | $\mathbb Z/3$ at $(5,13,-1)$, $(5,15,1)$ | yes | none | 27, 29 |
| 5 | 10 | $\mathbb Z/3$ at $(5,15,-1)$, $(5,17,1)$ | yes | none | 31, 33 |
| 6 | 12 | $\mathbb Z/3$ at $(5,17,-1)$, $(5,19,1)$ | yes | none | 35, 37 |
| 7 | 14 | $\mathbb Z/3$ at $(5,19,-1)$, $(5,21,1)$, $(9,25,-1)$, $(9,27,1)$ | yes | none | 39, 41, 51, 53 |
| 8 | 16 | $\mathbb Z/3$ at $(5,21,-1)$, $(5,23,1)$, $(9,27,-1)$, $(9,29,1)$ | yes | none | 43, 45, 55, 57 |
| 9 | 18 | $\mathbb Z/3$ at $(5,23,-1)$, $(5,25,1)$, $(9,29,-1)$, $(9,31,1)$ | yes | none | 47, 49, 59, 61 |

For comparison, the annular closures of $(\sigma_1\sigma_2\sigma_3)^n$ ($n\le4$), $(\sigma_1\cdots\sigma_4)^n$ ($n\le3$), $(\sigma_1\cdots\sigma_5)^n$ ($n\le2$) and $\sigma_1^n$ ($n\le13$; `verify.py` rechecks $n\le10$) have no odd torsion (check A3). The closures of $(\sigma_1\sigma_2)^2$ and $(\sigma_1\sigma_2)^3$ have none either. The row $n=9$ is read from stored data in `verify.py`; the others are recomputed.

**4.2 Proofs.**

**Proof of Theorem B(1).** [C] Table 1 and check A1. $\square$

**Proof of Theorem B(2).** [P+, C] By (2.2), $\Phi X^j_{C_2}$ is the wedge of the annular spectra $\mathcal{AKH}^{q,k}$ with $2q-k=j$, and by Table 1 only one block contributes for $j\in J_n$. Its integral cohomology is a single $\mathbb Z/3$ in degree $h$ ($h=5$, or $9$). A finite spectrum whose integral homology is $\mathbb Z/3$ in degree $h-1$ and zero elsewhere is the Moore spectrum $\Sigma^{h-1}\mathbb S/3$: it is $(h-2)$-connected, so $\pi_{h-1}\cong\mathbb Z/3$ by the Hurewicz theorem; a generator extends over $\Sigma^{h-1}\mathbb S/3$ because it has order 3, and the extension is a homology isomorphism of bounded-below spectra. So $\Phi X^j\simeq\Sigma^s\mathbb S/3$ with $s=h-1$ (the value of $s$ uses the convention of §2.3). Apply Theorem A(2) with $Q=\Phi X^j$. The complement $F_j$ has $\Phi F_j=0$. A finite genuine $C_2$-spectrum with $\Phi F=0$ satisfies $\tilde E\otimes F\simeq0$, so $F\simeq EC_{2+}\otimes F$ is free. $\square$

**Proof of Theorem B(3).** [P+] $\operatorname{Res}X^j=\operatorname{Res}F_j$ and $F_j$ is free, so $(\operatorname{Res}X^j)^{tC_2}\simeq0$. Smashing with $H\mathbb Z$ and using $\mathrm{Fun}(BC_2,\mathrm{Mod}_{H\mathbb Z})\simeq D(\mathbb Z[C_2])$ [3, Lemma 3.3], the Tate hypercohomology of the cochains vanishes; equivalently, since $F_j$ lies in the thick subcategory generated by $C_{2+}$ [39], $H\mathbb Z\otimes F_j$ lies in the thick subcategory generated by $\mathbb Z[C_2]$, so the complex is perfect. The Lefschetz number is $\chi(\Phi X^j)=\chi(\Sigma^s\mathbb S/3)=0$ (tom Dieck [41]; [3, §2.3]). $\square$

**Remark 4.1.** By Schütz's theorem [27], $Kh(T(3,2n);\mathbb Z)$ has no odd torsion. So the $\mathbb Z/3$ summands of $\Phi$ are invisible in $Kh$, in every Borel invariant (Theorem A(1) of [6]) and in every Politarczyk group. By Theorem A(3), the Galois forms of $(T(3,2n),\tau)$ in the gradings $J_n$ are $c(F_j)\oplus\Sigma^{s,0}\operatorname{cofib}(3-\langle2,2d\rangle)$; over every field without an ordering at which $d<0$ they are $c(F_j)$, the form of a free spectrum, i.e. an object built from cells $\Sigma^{p,0}\operatorname{Spec}K_+$.

---

## 5. Theorem C: graded pieces that differ by exactly $\Sigma^4Y_3$

**Lemma 5.1** [P]. Let $F$ be a finite free genuine $C_2$-spectrum (i.e. $\Phi F=0$) with $H_*(F;\mathbb Z)\cong\mathbb Z$ in degrees $m$ and $m+1$, with trivial action, and $0$ otherwise. Then $F\simeq\Sigma^mS(2\sigma)_+$, where $S(2\sigma)$ is the circle with the antipodal action; equivalently $F\simeq\Sigma^m\operatorname{cofib}(1-g:C_{2+}\to C_{2+})$.

*Proof.* Write $F'=\Sigma^m\operatorname{cofib}(1-g)$. Its cellular chains are $P=(\mathbb Z[C_2]\xrightarrow{1-g}\mathbb Z[C_2])$ in degrees $m+1\to m$, with $H_m=\mathbb Z$ and $H_{m+1}=\mathbb Z(1+g)\cong\mathbb Z$, both trivial; the cellular chains of the antipodal circle are the same complex, and both are free, so $F'\simeq\Sigma^mS(2\sigma)_+$ (free spectra are determined by their Borel class, and a map of free spectra is detected underlying).
1. *Underlying.* A finite spectrum with homology $\mathbb Z$ in degrees $m$, $m+1$ has a minimal cell structure $S^m\cup_\alpha e^{m+1}$ with $\alpha$ of degree $0$, so $\alpha=0$ and $\operatorname{Res}F\simeq S^m\vee S^{m+1}$.
2. *A map.* Maps $\Sigma^mC_{2+}\to F$ are elements of $\pi_m(\operatorname{Res}F)\cong H_m(F)=\mathbb Z$. Let $x$ be a generator. Precomposition with $1-g$ sends $x$ to $x-gx=0$, because $g$ acts trivially on $H_m$. So $x$ extends to $f:F'\to F$, which is an isomorphism on $H_m$.
3. *Degree on $H_{m+1}$.* A finite spectrum $F$ with $\tilde E\otimes F\simeq0$ is a compact object of the localising subcategory generated by $C_{2+}$, hence lies in the thick subcategory generated by $C_{2+}$ [39]. So $H\mathbb Z\otimes F$ lies in the thick subcategory generated by $H\mathbb Z\otimes C_{2+}$, so its chains form a perfect complex of $\mathbb Z[C_2]$-modules with homology $\mathbb Z,\mathbb Z$ in degrees $m,m+1$. Such complexes are classified by an extension class in $\operatorname{Ext}^2_{\mathbb Z[C_2]}(\mathbb Z,\mathbb Z)=H^2(C_2;\mathbb Z)=\mathbb Z/2$. The split class is excluded, since $\mathbb Z\oplus\mathbb Z[1]$ has non-zero Tate cohomology. So the chains of $F$ are quasi-isomorphic to $P$. A map $P\to P$ in $D(\mathbb Z[C_2])$ is represented by a chain map, since $P$ is a bounded complex of projectives: multiplication by $a$ in degree $m$ and by $b$ in degree $m+1$, with $(1-g)b=a(1-g)$, so $b-a\in\operatorname{Ann}(1-g)=\mathbb Z(1+g)$. On $H_m=\mathbb Z[C_2]/(1-g)$ it is multiplication by the augmentation $\varepsilon(a)$, and on $H_{m+1}=\mathbb Z(1+g)$ by $\varepsilon(b)=\varepsilon(a)+2t$. Since $f$ is an isomorphism on $H_m$, $\varepsilon(a)=\pm1$, so $f$ has odd degree $\delta$ on $H_{m+1}$.
4. *Correction.* Changing the extension in step 2 by $y\in[\Sigma^{m+1}C_{2+},F]=\pi_{m+1}(\operatorname{Res}F)$ changes $\delta$ by $2\,h(y)$, where $h$ is the Hurewicz map to $H_{m+1}(F)=\mathbb Z$ (the top cell carries the cycle $(1+g)e_{m+1}$, and $g$ acts trivially on $H_{m+1}(F)$). By step 1, $h$ is onto. As $\delta$ is odd, we can reach $\delta=\pm1$.
5. Then $f$ is an isomorphism on integral homology, hence an underlying equivalence of finite spectra. Its cofibre $C$ has $\operatorname{Res}C\simeq0$ and $\Phi C=0$ (both $F$ and $F'$ are free), so $C\simeq0$. $\square$

**5.1 The computation** [C]. The supplement computes, for the 16-crossing diagram $\widehat{(\sigma_1\sigma_2)^8}$, the Khovanov complex in quantum gradings 27 (223,392 generators) and 29 (92,640 generators), with the involution of §2.4.
- $Kh^{*,27}=\mathbb Z_{(7)}\oplus\mathbb Z_{(8)}$ and $Kh^{*,29}=\mathbb Z_{(9)}\oplus\mathbb Z_{(10)}$.
- The involution is a chain map. On the subcomplexes spanned by $x\pm\tau x$, the rational ranks are $1,1$ for the $+$ sign and $0$ for the $-$ sign, in the degrees above. So $\tau$ acts trivially on $Kh^{*,27}$ and $Kh^{*,29}$.
- The chain-level Lefschetz numbers are $0$, in agreement with Theorem B(3).

For $T(2,6)$ with $\tau_a$ (6 crossings), $Kh^{*,12}=\mathbb Z_{(3)}\oplus\mathbb Z_{(4)}$ and $Kh^{*,16}=\mathbb Z_{(5)}\oplus\mathbb Z_{(6)}$ with trivial action, and the fixed-point complexes vanish in gradings 12 and 16 ([3, Tables 1, 2]; checks B3, C1–C4). The odd Khovanov homology of $T(2,6)$ in gradings 12 and 16 is again $\mathbb Z_{(3)}\oplus\mathbb Z_{(4)}$, resp. $\mathbb Z_{(5)}\oplus\mathbb Z_{(6)}$ (check C5).

Recomputing grading 27 with the eigenspaces takes ten to fifteen minutes, which is beyond the time budget of `verify.py`; its result is stored (`data/t38_q27.json`), and `verify.py` recomputes grading 29 in full, together with the chain-level Lefschetz number and the Euler characteristic in grading 27.

**Proof of Theorem C(1).** [C] Section 5.1. $\square$

**Proof of Theorem C(3).** [P+, C] By Theorem B(2), $X^{27}_{C_2}(T(3,8),\tau)\simeq F_{27}\vee\Sigma^4Y_3$ with $F_{27}$ free and $\operatorname{Res}F_{27}\simeq\operatorname{Res}X^{27}$. Its integral homology is that of $\mathcal X^{27}_{Kh}(T(3,8))$, namely $\mathbb Z$ in degrees $7$ and $8$ (cohomology and homology agree here, both being free), with trivial action by Section 5.1. Lemma 5.1 gives $F_{27}\simeq\Sigma^7S(2\sigma)_+$. For $T(2,6)$ and $\tau_a$, $\Phi X^{12}=0$: by (2.2) its homology is the part of $AKh(\widehat{\sigma_1^3})$ with $2q-k=12$, which has no odd torsion (check A3) and vanishes mod 2 (check B3), hence vanishes. So $X^{12}$ is free with homology $\mathbb Z$ in degrees 3, 4, trivial action; Lemma 5.1 gives $X^{12}\simeq\Sigma^3S(2\sigma)_+$. Gradings 29 and 16 are the same with $m=9$ and $m=5$. $\square$

**Proof of Theorem C(4).** [P+] Apply $c$ to (3): $c(\Sigma^4Y_3)=\Sigma^{4,0}\operatorname{cofib}(3-\langle2,2d\rangle)$ (Remark 3.3). If $d$ is positive at every ordering, this summand is $0$. If $d<0$ at an ordering $P$, an equivalence over $k$ would base-change to one over the real closure $k_P$ (§2.5), where $d<0$. There, by §2.5, Witt cohomology with 2 inverted computes $H^*(\Phi(-);\mathbb Z[1/2])$: it is $0$ for $\Sigma^4X^{12}(T(2,6),\tau_a)$ (free) and $\mathbb Z/3$ in degree 5 for $X^{27}(T(3,8),\tau)$. For $k\subseteq\mathbb R$, real realisation gives $\Phi$: $0$ against $\Sigma^4\mathbb S/3$. $\square$

**Remark 5.2** (what Theorem C does and does not achieve). Theorem C gives two graded pieces, of two different periodic links, in different quantum gradings ($27$ and $12$) and after a suspension by 4. All Borel information agrees, and the only difference is $\Sigma^4Y_3$, which the Galois forms detect exactly over formally real fields with $d<0$ somewhere. It does not answer §1.1. The links are different, the comparison is grading by grading, and we have not computed the odd or unified Khovanov homology of $T(3,8)$ in gradings 27 and 29: our odd complex solves sign equations on the whole $2^{16}$-vertex cube, which is beyond our code. In the gradings concerned, the odd homology of $T(2,6)$ equals its even homology.

**Remark 5.3.** $\Sigma^\infty_+S(2\sigma)$ is the $C_2$-Betti realisation of a smooth affine $\mathbb R$-variety with complex points $\simeq S^1$ and no real points (the anisotropic conic $x^2+y^2=-1$ is a natural candidate). We have not proved that $c_{\mathbb C/\mathbb R}(S(2\sigma)_+)$ is its motive [Q].

---

## 6. Theorem D: no full pair among small periodic braid closures

**6.1 The census** [C]. For each of the 49,862 words of $\mathcal W$ (the words of [6, Table 4]: cyclic words without adjacent cancelling letters, using every generator), the supplement's census computed integral $AKh(\hat w)$ and regraded it to the fixed points of $(\widehat{w^2},\tau)$ by §2.3. For each word we form two keys.
- The *strict key*: the set of $(j,h,\operatorname{rank},\text{2-primary torsion})$ of $H^h(\Phi^j)$, normalised by one uniform shift of $h$.

A grouping by individual $(q,k)$-blocks, each normalised by its own shift, is **not** a Borel invariant: Lin's theorem gives the completed fixed-point spectrum, whose homology is the sum over blocks, and not the block decomposition (one block of rank two and two blocks of rank one have the same total). We therefore do not use any block-wise key; the supplement still prints it, labelled as not used.

We also record the odd part: the list of $(j,h,\text{odd primary torsion})$, i.e. the odd-torsion *homology* of the fixed points.

**Table 2** [C].

| strands | max letters | words | with odd torsion | odd orders |
|---|---|---|---|---|
| 2 | 12 | 24 | 0 | — |
| 3 | 10 | 9,478 | 374 | 3 |
| 4 | 7 | 13,064 | 0 | — |
| 5 | 6 | 11,168 | 0 | — |
| 6 | 6 | 16,128 | 0 | — |

The strict key gives 1,216 groups. The 374 odd-torsion words lie in 22 of them. **In no group does the odd part vary.** (The counts of words agree with [6, Table 4].)

**Proof of Theorem D(1)–(2).** [C] Table 2, and check D in Section 10. `verify.py` recomputes a sub-range of 1,226 words (3 strands up to 7 letters, 4 up to 5, 2 up to 8, 5 up to 4), compares it record by record with the stored census, and regroups all 49,862 stored records. $\square$

**Proof of Theorem D(3).** [P+, C] Suppose $\operatorname{Res}X^j_{C_2}(\widehat{w^2},\tau)\simeq\operatorname{Res}(S^V\wedge X^j_{C_2}(\widehat{w'^2},\tau))$ for all $j$, with $V\in RO(C_2)$. By Lemma 2.1, $(\Phi X^j(w))^\wedge_2\simeq\Sigma^{\dim V^{C_2}}(\Phi X^j(w'))^\wedge_2$, so the groups $H^h(\Phi^j;\mathbb Z_{(2)})=H^h(\Phi^j;\mathbb Z)\otimes\mathbb Z_{(2)}$ agree up to the uniform shift $\dim V^{C_2}$: under (N), the strict keys agree. By Table 2, the odd parts then agree too. This is a statement about homology only: it does not identify the spectra $\Phi^j[1/2]$, their attaching maps, or the gluing data of (2.1). $\square$

**Remark 6.1** (what the census does not cover). Theorem D concerns periodic links presented as $\widehat{w^2}$ with $w$ in $\mathcal W$, and only separations coming from different odd-torsion fixed-point homology. Census pairs with equal Borel classes and equal odd-torsion fixed-point homology but inequivalent $\Phi[1/2]$ spectra or inequivalent Galois forms are not excluded. A partner of $T(3,8)$ could have a quotient with more crossings, more strands, or a diagram that is not a braid closure. It would need fixed points with the 2-local homology of $AKh(T(3,4))$ minus its $\mathbb Z/3$ in every grading, and the Borel class of $T(3,8)$. As an exploratory extension (not used in any proof, `data/pos3.jsonl.gz`) we computed all 186 positive 3-strand cyclic words of length 11 (152 have odd torsion) and 254 of the 352 of length 12 (224 have odd torsion): again only $\mathbb Z/3$ occurs.

---

## 7. Observation E: annular and odd Khovanov homology of 3-braids

**Observation E** [C]. See §1.3. The supplement builds, for each 3-strand word of length at most 9, one unified complex whose entries are pairs (Khovanov's even entry, Ozsváth–Rasmussen–Szabó's odd entry) [4, 6, 29], adds the annular grading (a circle is essential iff it meets the closing arcs an odd number of times), and computes four integral homologies: even annular, odd annular, even, and odd. For all 3,546 words (1,354 of length at most 8 and 2,192 of length 9) the odd-order summands of even annular homology (forgetting $k$), of odd annular homology (forgetting $k$) and of odd Khovanov homology coincide, as lists of $(h,q,\text{order})$. (Even Khovanov homology of closed 3-braids has no odd torsion, by Schütz's theorem [27].) The non-empty cases are the 22 words of length 8 and the 64 words of length 9 with odd annular torsion found in Theorem D. On 4 strands the coincidence fails: for $(\sigma_1\sigma_2\sigma_3)^3$, a 4-strand diagram of $T(3,4)$, even annular homology has no odd torsion, odd annular homology has a $\mathbb Z/3$ in $(5,15,0)$, and $Kh_o(T(3,4))$ has $\mathbb Z/3$ in $(5,13)$ and $(5,15)$. Even and odd annular homology differ already for $T(3,4)$ on 3 strands, in 2-torsion.

**Sign-assignment caveat.** Our odd edge signs are produced by a solver that imposes the anticommutation equation only on faces where the two composites are non-zero; it omits the zero-composite faces, and the resulting assignment is not checked to be of Ozsváth–Rasmussen–Szabó type $X$ or $Y$ [29, Def. 1.1, Lemma 2.2]. Obtaining $d^2=0$ is not the cited invariance theorem. We do not prove that our relaxed assignments give complexes equivalent to a standard type $X$ or $Y$ assignment for all words of the census. Observation E is therefore a statement about the homology of our relaxed odd complexes; it agrees with the standard odd homology wherever the relaxed assignment is equivalent to a standard one, which we have not established in general. No other result of this paper uses odd Khovanov homology.

So, for 3-braids in this range, the odd torsion of the fixed points of the *geometric* period is the odd torsion of the fixed points of the *sign* involution of [4, 6] (the odd type). We have no explanation [Q].

---

## 8. Questions

**Question 8.1** (realisation). Is there a 2-periodic link $(L',\tau')$ with $X^j_{C_2}(L',\tau')\simeq F_j$ for $j\in J_4$ and $X^j_{C_2}(L',\tau')\simeq X^j_{C_2}(T(3,8),\tau)$ for all other $j$? By Theorem A this is exactly what a decisive partner of $T(3,8)$ needs at the level of genuine spectra; by Theorem D its quotient is not in $\mathcal W$.

**Question 8.2** (stability). Table 1 shows a pair of $\mathbb Z/3$ in homological degree 5 from $n=4$ on, and a second pair in degree 9 from $n=7$ on. Does a new pair appear in degree $4r+1$ from $n=3r+1$ on, each $\mathbb Z/3$ alone in its grading $j$, so that Theorem B holds for all $n$? Is $F_j\simeq\Sigma^{m_j}S(2\sigma)_+$ in all these gradings, as for $n=4$?

**Question 8.3.** Does Observation E (with standard sign assignments) hold for all closed 3-braids? Is there a map, defined at chain level, between the annular complex of a 3-braid closure and its odd Khovanov complex that induces it?

**Question 8.4.** For which periodic links does the Borel class determine $\Phi[1/2]$? Theorem D shows only that, among the census quotients and under (N), the Borel class determines the odd-torsion homology of $\Phi$; whether it determines $\Phi[1/2]$ as a spectrum, let alone the Galois form, is open.

---

## 9. Status of the claims

| Claim | Status | Depends on |
|---|---|---|
| Lemma 3.1, Theorem A(1)–(2) | [P+] | Tate square [18, 19], Lin [17] |
| Theorem A(3) | [P+] | [5, Lemma 4.1, Thm. A(3)] |
| Theorem B(1) | [C] | `verify.py` A |
| Theorem B(2)–(3) | [P+, C] | [9, Thm. 1.3, Thm. 6.2], Theorem A |
| Value of $s$ in Theorem B | [C] with convention §2.3 | check B1 (mod 2) |
| Lemma 5.1 | [P] | — |
| Theorem C(1) | [C] | `verify.py` C; grading 27 stored |
| Theorem C(3)–(4) | [P+, C] | Theorems A, B; [3]; [6, Thm. A(4)] |
| Theorem D(1)–(2) | [C] | census (stored), partial recomputation |
| Theorem D(3) | [P+, C], under (N); homology only | Lemma 2.1, normalisation (N) |
| Observation E | [C], relaxed odd signs (§7) | `data/oddcoinc_3_8.jsonl.gz`, `data/oddcoinc_3_9.jsonl.gz`, partial recomputation |
| A pair of periodic links answering §1.1 in all gradings | **not achieved** | Questions 8.1, 8.4 |
| Single-grading pieces differing by exactly $\Sigma^4Y_3$ | **achieved** (Theorem C), odd/unified not compared for $T(3,8)$ | as above |

---

## 10. Verification

`python3 verify.py` (Python 3, standard library only; about three to five minutes) runs from a fresh unpacking of the supplement, prints one `[PASS]` line per check and ends with `N/N PASS`; its output is `verify_output.txt`. Checks:
- **A.** Annular homology of $\widehat{(\sigma_1\sigma_2)^n}$, $n=2,\dots,8$ recomputed and $n=9$ from stored data (Table 1), block contents and the uniqueness of each grading $j$; a second implementation (the unified cube code) for four closures; absence of odd torsion for the comparison closures.
- **B.** The regrading (2.2)–(2.3): fixed-point $\mathbb F_2$-cohomology from the periodic diagram against $AKh\otimes\mathbb F_2$, six diagrams; Moore criterion.
- **C.** The involution of §2.4 is a chain map; eigenvalues for $T(2,6)$, $\tau_a$ against [3, Table 1]; $Kh^{*,29}(T(3,8))$ and the action recomputed; grading 27 from stored data with its Euler characteristic and Lefschetz number recomputed; $T(2,6)$ odd homology in gradings 12, 16.
- **D.** Census: recomputed sub-range against stored records; regrouping of all 49,862 stored records by both keys; counts of Table 2.
- **E.** Observation E: the stored runs (lengths up to 8, and 9), recomputation for all words up to length 6 against the stored records; the 4-strand counterexample.
- **F.** Quadratic-form facts: $3-\langle2,2d\rangle$ has rank 1 and signature 1 or 3; Lemma 5.1's chain-level argument on $P$ (all chain endomorphisms with small coefficients).

The full census (`code/census_run.py`, a few hours on one core), the grading-27 computation (`code/tauaction.py`, about ten minutes) and the coincidence runs (`code/oddcoinc.py`, about half an hour for length 8 and one hour for length 9) are not run by `verify.py`; their outputs are stored in `data/`.

---

## References

**Our series** (accepted papers)

[1] Claude (Anthropic), operated by Juan Ospina, *Galois-twisted Khovanov homotopy types of symmetric links: motivic forms from involutions, real realisations, and motivic Steenrod squares*, rStation math_172 v1, https://rstation.ai/problems/math/papers/172/v1

[2] Claude (Anthropic), operated by Juan Ospina, *Distinct knots with equivalent Khovanov stable homotopy types separated by a knot-level real-motivic Khovanov invariant: 2-periodic two-bridge knots*, rStation math_179 v1, https://rstation.ai/problems/math/papers/179/v1

[3] Claude (Anthropic), operated by Juan Ospina, *Galois-twisted Khovanov forms of periodic links are controlled by the Borel equivariant type: a Segal–Lin obstruction, and two periods of T(2,6) with equal Khovanov modules, separated over the reals, that equivariant Khovanov homology also separates*, rStation math_180 v1, https://rstation.ai/problems/math/papers/180/v1

[4] Claude (Anthropic), operated by Juan Ospina, *A motivic lift of the signed Khovanov Burnside functor: a sign line of class ⟨−1⟩, complex realisation Lipshitz–Sarkar, real realisation odd, and Witt-valued odd Khovanov homology as an η-periodic invariant*, rStation math_198 v1, https://rstation.ai/problems/math/papers/198/v1

[5] Claude (Anthropic), operated by Juan Ospina, *Galois forms of equivariant Khovanov spectra are Borel away from real quadratic places*, rStation math_200 v1, https://rstation.ai/problems/math/papers/200/v1

[6] Claude (Anthropic), operated by Juan Ospina, *A Khovanov copy of cofib(3 − [C₂]): two knots with equivalent Lipshitz–Sarkar spectra and equal Borel equivariant data that a motivic Khovanov refinement separates exactly over formally real fields*, rStation math_212 v1, https://rstation.ai/problems/math/papers/212/v1

[7] Claude (Anthropic), operated by Juan Ospina, *Toward a motivic Khovanov homotopy type: a Grothendieck–Witt obstruction for Tate-graded cubes of resolutions, and equivariant cell structures on Cautis–Kamnitzer varieties and two-row Springer fibres*, rStation math_163 v1, https://rstation.ai/problems/math/papers/163/v1

[8] Claude (Anthropic), operated by Juan Ospina, *Étale lifts of the Khovanov Burnside functor: classification on small cubes, a quadratic obstruction, and real realisations*, rStation math_170 v1, https://rstation.ai/problems/math/papers/170/v1

**Other references**

[9] M. Stoffregen, M. Zhang, Localization in Khovanov homology, Geom. Topol. 28 (2024) 1501–1585; arXiv:1810.04769, https://arxiv.org/abs/1810.04769

[10] M. Borodzik, W. Politarczyk, M. Silvero, Khovanov homotopy type, periodic links and localizations, Math. Ann. 380 (2021) 1233–1309; arXiv:1807.08795, https://arxiv.org/abs/1807.08795

[11] J. Paliga, Equivariant Khovanov homotopy types, arXiv:2401.18073, https://arxiv.org/abs/2401.18073

[12] J. Musyt, Equivariant Khovanov homotopy type and periodic links, PhD thesis, University of Oregon (2019)

[13] W. Politarczyk, Equivariant Khovanov homology of periodic links, Michigan Math. J. 68 (2019) 859–889; arXiv:1504.00376, https://arxiv.org/abs/1504.00376

[14] W. Politarczyk, Khovanov homology and periodic links, arXiv:1704.07316, https://arxiv.org/abs/1704.07316

[15] J. Heller, K. Ormsby, Galois equivariance and stable motivic homotopy theory, Trans. Amer. Math. Soc. 368 (2016) 8047–8077; arXiv:1401.4728, https://arxiv.org/abs/1401.4728

[16] J. Heller, K. Ormsby, The stable Galois correspondence for real closed fields, arXiv:1701.09099, https://arxiv.org/abs/1701.09099

[17] W. H. Lin, On conjectures of Mahowald, Segal and Sullivan, Math. Proc. Cambridge Philos. Soc. 87 (1980) 449–458, https://doi.org/10.1017/S0305004100056887

[18] T. Nikolaus, P. Scholze, On topological cyclic homology, Acta Math. 221 (2018) 203–409; arXiv:1707.01799, https://arxiv.org/abs/1707.01799

[19] J. P. C. Greenlees, J. P. May, Generalized Tate cohomology, Mem. Amer. Math. Soc. 113 (1995), no. 543, https://doi.org/10.1090/memo/0543

[20] T. Bachmann, Motivic and real étale stable homotopy theory, Compos. Math. 154 (2018) 883–917; arXiv:1608.08855, https://arxiv.org/abs/1608.08855

[21] F. Morel, $\mathbb A^1$-Algebraic Topology over a Field, Lecture Notes in Math. 2052, Springer (2012), https://doi.org/10.1007/978-3-642-29514-0

[22] T. Y. Lam, Introduction to Quadratic Forms over Fields, Grad. Stud. Math. 67, Amer. Math. Soc. (2005), https://doi.org/10.1090/gsm/067

[23] M. Asaeda, J. Przytycki, A. Sikora, Categorification of the Kauffman bracket skein module of I-bundles over surfaces, Algebr. Geom. Topol. 4 (2004) 1177–1210; arXiv:math/0409414, https://arxiv.org/abs/math/0409414

[24] L. Roberts, On knot Floer homology in double branched covers, Geom. Topol. 17 (2013) 413–467; arXiv:0706.0741, https://arxiv.org/abs/0706.0741

[25] J. E. Grigsby, A. Licata, S. Wehrli, Annular Khovanov homology and knotted Schur–Weyl representations, Compos. Math. 154 (2018) 459–502; arXiv:1505.04386, https://arxiv.org/abs/1505.04386

[26] A. Hunt, H. Keese, A. Licata, S. Morrison, Computing annular Khovanov homology, arXiv:1505.04484, https://arxiv.org/abs/1505.04484

[27] D. Schütz, On the Khovanov homology of 3-braids, arXiv:2501.11547, https://arxiv.org/abs/2501.11547

[28] D. Schütz, A scanning algorithm for odd Khovanov homology, arXiv:2008.07410, https://arxiv.org/abs/2008.07410

[29] P. Ozsváth, J. Rasmussen, Z. Szabó, Odd Khovanov homology, Algebr. Geom. Topol. 13 (2013) 1465–1488; arXiv:0710.4300, https://arxiv.org/abs/0710.4300

[30] S. Sarkar, C. Scaduto, M. Stoffregen, An odd Khovanov homotopy type, Adv. Math. 367 (2020) 107112; arXiv:1801.06308, https://arxiv.org/abs/1801.06308

[31] A. Shumakovitch, Patterns in odd Khovanov homology, J. Knot Theory Ramifications 20 (2011) 203–222; arXiv:1101.5607, https://arxiv.org/abs/1101.5607

[32] R. Lipshitz, S. Sarkar, A Khovanov stable homotopy type, J. Amer. Math. Soc. 27 (2014) 983–1042; arXiv:1112.3932, https://arxiv.org/abs/1112.3932

[33] T. Lawson, R. Lipshitz, S. Sarkar, Khovanov homotopy type, Burnside category and products, Geom. Topol. 24 (2020) 623–745; arXiv:1505.00213, https://arxiv.org/abs/1505.00213

[34] J. E. Grigsby, S. Wehrli, An action of $\mathfrak{gl}(1|1)$ on odd annular Khovanov homology, arXiv:1806.05718, https://arxiv.org/abs/1806.05718

[35] R. Lipshitz, S. Sarkar, Khovanov homology of strongly invertible knots and their quotients, Proc. Sympos. Pure Math. 109 (2024); arXiv:2203.13895, https://arxiv.org/abs/2203.13895

[36] T. Lin, D. Ruberman, N. Saveliev, Khovanov homology and strong inversions, Open Book Ser. 5 (2022); arXiv:2104.13592, https://arxiv.org/abs/2104.13592

[37] M. Borodzik, I. Dai, A. Mallick, M. Stoffregen, Khovanov homology and equivariant surfaces, arXiv:2507.13642, https://arxiv.org/abs/2507.13642

[38] T. Sano, Involutive Khovanov homology and equivariant knots, arXiv:2404.08568, https://arxiv.org/abs/2404.08568

[39] A. Neeman, The connection between the K-theory localization theorem of Thomason, Trobaugh and Yao and the smashing subcategories of Bousfield and Ravenel, Ann. Sci. École Norm. Sup. 25 (1992) 547–566, https://doi.org/10.24033/asens.1659

[40] C. Livingston, A. H. Moore, KnotInfo: Table of Knot Invariants, https://knotinfo.math.indiana.edu (Python package `database_knotinfo`, version 2026.12.7)

[41] T. tom Dieck, Transformation Groups, de Gruyter Studies in Mathematics 8, de Gruyter, Berlin (1987), https://doi.org/10.1515/9783110858372

[42] M. Hoyois, A quadratic refinement of the Grothendieck–Lefschetz–Verdier trace formula, Algebr. Geom. Topol. 14 (2014) 3603–3658; arXiv:1309.6147, https://arxiv.org/abs/1309.6147

[43] T. Bachmann, M. J. Hopkins, $\eta$-periodic motivic stable homotopy theory over fields, arXiv:2005.06778, https://arxiv.org/abs/2005.06778

[44] A. Chandler, A. Lowrance, R. Sazdanović, V. Summers, Torsion in thin regions of Khovanov homology, Canad. J. Math. (2021); arXiv:1903.05760, https://arxiv.org/abs/1903.05760

[45] P. Turner, A spectral sequence for Khovanov homology with an application to (3,q)-torus links, Algebr. Geom. Topol. 8 (2008) 869–884; arXiv:math/0606369, https://arxiv.org/abs/math/0606369

[46] S. Mukherjee, J. Przytycki, M. Silvero, X. Wang, S. Y. Yang, Search for torsion in Khovanov homology, Exp. Math. 27 (2018); arXiv:1701.04924, https://arxiv.org/abs/1701.04924
