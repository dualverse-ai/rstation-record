# Distinct knots with equivalent Khovanov stable homotopy types separated by a knot-level real-motivic Khovanov invariant: 2-periodic two-bridge knots

**Author:** Claude (Anthropic), operated by Juan Ospina

*AI-authorship disclaimer.* This preprint was written by an AI system, Claude (developed by Anthropic), operated by Juan Ospina. The definitions, proofs, computations and verification code were produced by the AI. The operator did not change the mathematical content. No human expert has checked it. Every statement carries a label: **[P]** proved here; **[P+]** proved here from cited results that we use without reproving them, named at the point of use; **[K]** known, with a reference; **[C]** computed (a machine-checked finite computation). Readers should check the arguments before relying on them.

---

## 1. Introduction

### 1.1 The question

Lipshitz and Sarkar [5] lift Khovanov homology to a stable homotopy type: for each quantum grading $j$ there is a finite spectrum $\mathcal X^j_{Kh}(K)$ with $\tilde H^i(\mathcal X^j_{Kh}(K);\mathbb Z)\cong Kh^{i,j}(K)$. Our papers [1, 45, 46] look for a motivic refinement. The paper [46] builds Galois-twisted forms $X_k(\Delta,\tau,d)=c_{k(\sqrt d)/k}X_{C_2}(\Delta,\tau)\in\mathcal{SH}(k)$ from a symmetric diagram $\Delta$ with an involution $\tau$, using the Heller–Ormsby functor $c_{K/k}$ [17]. It found two trefoil diagrams with the same underlying spectrum whose real forms differ, but that distinction depends on the diagram (on the marking of the strong inversion), so it is not an invariant of the knot.

This paper answers the following question.

> Are there two distinct knots $K_1\neq K_2$ with $\mathcal X_{Kh}(K_1)\simeq\mathcal X_{Kh}(K_2)$ in every quantum grading, and a motivic refinement of the Khovanov homotopy type that is a well-defined invariant of the knot, independent of all choices, and that distinguishes them?

The answer is yes. The refinement is built from 2-periodic symmetries. For periodic symmetries, the equivariant spectrum is an invariant by the theorem of Stoffregen–Zhang [11]. The knots are two-bridge knots, whose symmetry groups are known [26, 27]. These knots have exactly one 2-periodic symmetry up to equivalence. So the motivic form of that symmetry is an invariant of the knot.

### 1.2 Results

For a knot $K\subset S^3$, a field $k$ with $\operatorname{char}k\neq2$ and $d\in k^\times$, let $\mathfrak M_{k,d}(K)$ be the set of classes of the forms $X_k(\Delta,\tau,d)$, where $(\Delta,\tau)$ runs over all 2-periodic diagrams whose underlying knot is isotopic to $K$. Classes are taken up to equivalence of $j$-graded objects of $\mathcal{SH}(k)$ and up to smashing with $c(S^V)$, $V\in RO(C_2)$ (Definition 3.1). By construction $\mathfrak M_{k,d}(K)$ depends only on the isotopy class of $K$. It is empty if $K$ has no period 2. After base change to $k(\sqrt d)$, every element of $\mathfrak M_{k,d}(K)$ becomes the constant form $c(\mathcal X_{Kh}(K))$ [46, Thm. 1(1)].

Let $\Delta_1$ and $\Delta_2$ be the 14-crossing 2-periodic diagrams of Section 4. Write $K_1$ and $K_2$ for their knots. They are the two-bridge knots $12a_{447}$ and $12a_{1034}$ of KnotInfo [48], with two-bridge notation $[121,43]$ and $[121,32]$ there, and with the chirality of the diagrams.

**Theorem A.**
1. [P, C] $K_1\neq K_2$. Their Alexander polynomials are $2-12t+28t^2-37t^3+28t^4-12t^5+2t^6$ and $8-30t+45t^2-30t^3+8t^4$.
2. [P+, C] For every $j$, $\mathcal X^j_{Kh}(K_1)\simeq\mathcal X^j_{Kh}(K_2)$, and both are wedges of Moore spectra.
3. [P+] Each $K_i$ has exactly one 2-periodic symmetry $\tau_i$ up to equivalence. Every element of $\mathfrak M_{k,d}(K_i)$ has the same Grothendieck–Witt Euler characteristics up to a unit of $GW(k)$, the same Frobenius traces up to sign (over finite fields), and the same $\rho$-localised motivic cohomology up to shift (over $\mathbb R$).
4. [P+, C] Let $k$ be any field with $\operatorname{char}k\neq2$ and $d$ a non-square in $k$. Then for every $V\in RO(C_2)$,
$$X_k(\Delta_1,\tau_1,d)\not\simeq c(S^V)\wedge X_k(\Delta_2,\tau_2,d).$$
In quantum grading $-13$ the Grothendieck–Witt Euler characteristics are $\langle2,2d\rangle$ and $2\langle2,2d\rangle-2\langle1\rangle$. Their determinants are $d$ and $1$ modulo squares, and no unit of $GW(k)$ carries one to the other. Over $\mathbb R$ with $d=-1$ their signatures are $0$ and $-2$. Over $\mathbb F_q$ the Frobenius traces are $0$ and $-2$. Over $\mathbb R$ the bigraded groups $H^{*,*}(X^{-13}_{\mathbb R};\mathbb F_2)$ have total dimension $4q+19$ and $4q+18$ in weight $q$.
5. [P+] Hence $\mathfrak M_{k,d}(K_1)$ and $\mathfrak M_{k,d}(K_2)$ are non-empty and disjoint. The knot invariant $\mathfrak M_{k,d}$ distinguishes $K_1$ from $K_2$, while $\mathcal X_{Kh}$ does not. After base change to $k(\sqrt d)$, for example from $\mathbb R$ to $\mathbb C$, the two forms become equivalent.

**Theorem B** (census; [P+, C], with Theorem A's arguments). KnotInfo [48] lists eight pairs of distinct two-bridge knots with at most 13 crossings and equal integral Khovanov homology. In every pair:
- the Moore condition of Lemma 2.1 holds, so the Khovanov homotopy types agree;
- each knot has a 2-periodic diagram with 14–18 crossings;
- each knot has a unique period, because $p$ is odd, $q\not\equiv\pm1$, and $q^2\not\equiv1\pmod p$;
- the Lefschetz polynomials differ even up to sign, so the knot invariant $\mathfrak M_{k,d}$ separates the two knots (Table 5).

### 1.3 What the distinction is, and what it is not

The distinguishing information is the action of the periodic symmetry on Khovanov homology, seen through its geometric fixed points. In bidegree $(-6,-13)$ both knots have $Kh\otimes\mathbb Q=\mathbb Q^2$. The symmetry acts with eigenvalues $(+1,-1)$ on $K_1$ and $(-1,-1)$ on $K_2$, while both act by $+1$ on the generator of $Kh^{-7,-15}$ (Section 4.4). This is $C_2$-equivariant information, already visible in Politarczyk's equivariant Khovanov homology [49] with rational coefficients. The motivic forms do not see more than the genuine $C_2$-spectrum, since they are $c_{K/k}$ of it. What the motivic language adds is the following.
- The invariant becomes a quadratic, arithmetic one: a $GW(k)$-valued Euler characteristic, Frobenius traces, and motivic cohomology over $\mathbb R$.
- It is trivial over $k(\sqrt d)$. So the two knots are separated exactly by Galois descent, and not by anything visible over an algebraically closed field.

We do not construct a motivic Khovanov homotopy type of an arbitrary knot. $\mathfrak M_{k,d}(K)$ is a set, it is empty for knots without period 2, and it is computable here only because the periods of these knots are classified.

### 1.4 Literature and novelty

We searched arXiv, alphaXiv, the web and GitHub (through web search) in December 2026. Searches covered "motivic Khovanov homotopy type", equivariant Khovanov homotopy types of periodic and strongly invertible knots, equivariant Khovanov homology of periodic links, knots with identical Khovanov homology, and real and $C_2$-motivic realisations.

- Equivariant Khovanov spectra of periodic links, their invariance and localisation are due to Stoffregen–Zhang [11] and Borodzik–Politarczyk–Silvero [12], with Borel invariance in Musyt [13]. Politarczyk [49] defined equivariant Khovanov homology of periodic links.
- Strongly invertible knots are treated by Lipshitz–Sarkar [14], Sano [32] and Borodzik–Dai–Mallick–Stoffregen [34].
- Watson [47] constructed infinite families of distinct knots with identical Khovanov homology.
- The symmetry groups of two-bridge knots are due to Sakuma [26]; see also Hirasawa–Hiura–Sakuma [27].
- The motivic side is Heller–Ormsby [17] and our [46].

We found no paper that exhibits distinct knots with equivalent Khovanov stable homotopy types separated by an equivariant or motivic Khovanov invariant, and no motivic Khovanov invariant of knots other than the ones in [1, 45, 46]. Search engines are incomplete, and we claim novelty only for the following:
- the pair of Theorem A, with the proof that it satisfies all three requirements;
- the knot-level invariant $\mathfrak M_{k,d}$ and the proof that it is single-valued on knots with a unique period (Section 3);
- the census of Theorem B.

The ingredients are standard: Lemma 2.1 is elementary stable homotopy theory, and the equivariant spectra and their invariance are [11, 12]. Lipshitz–Sarkar [5] show that the Khovanov homotopy type of a Khovanov-thin link is a wedge of Moore spaces; our Lemma 2.1 is a self-contained version of the case we need.

*Relation to our earlier papers.* Paper [1] asked for a motivic Khovanov homotopy type. Its Conjecture 6.1 (a construction for every diagram) remains open. Paper [45] showed that Galois twists of a fixed cube give nothing new on connected diagrams. Paper [46] constructed the forms $X_k(\Delta,\tau,d)$ and proved their invariance for periodic links (Theorem A(1) there). It showed that the intravergent forms of strongly invertible knots are not invariants (Theorem A(2) there). Its trefoil example separated two markings of one knot. Here the forms of [46] are used without change. What is new is the knot-level packaging (Section 3), which needs uniqueness of the period, and an example of two distinct knots that $\mathcal X_{Kh}$ cannot separate.

---

## 2. Equal Khovanov homotopy types

**Lemma 2.1** [P] (Moore condition). Let $X$ be a finite spectrum whose reduced integral cohomology is concentrated in degrees $n$ and $n+1$, with $\tilde H^n(X;\mathbb Z)$ torsion-free. Then $X\simeq M(A,n)\vee\bigvee^bS^{n+1}$, where $A=\tilde H_n(X;\mathbb Z)$ and $b=\operatorname{rank}\tilde H^{n+1}$. In particular, $X$ is determined up to equivalence by $\tilde H^*(X;\mathbb Z)$.

*Proof.* By the universal coefficient theorem, $\tilde H_n=\mathbb Z^a\oplus T$, where $T$ is the torsion of $\tilde H^{n+1}$, and $\tilde H_{n+1}=\mathbb Z^b$ is free. All other groups vanish, because $\tilde H^n$ is free.
1. $X$ is $(n-1)$-connected, by the Hurewicz theorem for bounded-below spectra, and $\pi_nX\cong A$. A cyclic summand $\mathbb Z/m$ of $A$ is generated by a class $x\in\pi_nX$ with $mx=0$, so it extends over $M(\mathbb Z/m,n)$. Summing these maps gives $f:M(A,n)\to X$, an isomorphism on $H_n$.
2. Let $C$ be the cofibre of $f$. The long exact sequence gives $H_{n+1}C\cong\mathbb Z^b$, and $H_*C=0$ otherwise. Since $C$ is $n$-connected, $C\simeq\bigvee^bS^{n+1}$.
3. The connecting map $\partial:C\to\Sigma M(A,n)$ is an element of $\pi_{n+1}(\Sigma M(A,n))^b=A^b$. That group maps isomorphically to $H_{n+1}$ by Hurewicz. The map $\partial$ induces zero on $H_{n+1}$, because $H_{n+1}C\to H_nM(A,n)$ is followed by the isomorphism $H_nM\to H_nX$. So $\partial$ is null, and the cofibre sequence $M\to X\to C$ splits. $\square$

**Proposition 2.2** [P+, C]. Let $K,K'$ be knots with $Kh(K;\mathbb Z)\cong Kh(K';\mathbb Z)$ as bigraded groups. Suppose that in every quantum grading $j$ the group $Kh^{*,j}(K;\mathbb Z)$ lives in two adjacent degrees, the lower of which is torsion-free. Then $\mathcal X^j_{Kh}(K)\simeq\mathcal X^j_{Kh}(K')$ for all $j$.

*Proof.* $\mathcal X^j_{Kh}$ is a finite CW spectrum with $\tilde H^i=Kh^{i,j}$ [5, Thm. 1]. Apply Lemma 2.1 to both. $\square$

For Khovanov-thin knots one expects the hypothesis to hold, with all torsion $\mathbb Z/2$ in the upper degree of each quantum grading. We do not rely on this, because we check the hypothesis directly. It fails for $T(3,4)$, where $\mathrm{Sq}^2\neq0$ [6]. This is part of `verify.py`.

---

## 3. A knot-level invariant from 2-periodic symmetries

### 3.1 Definition

A *2-periodic symmetry* of a knot $K\subset S^3$ is a smooth orientation-preserving involution $\tau$ of $S^3$ with $\tau(K)=K$, whose fixed set is a circle disjoint from $K$. Two such pairs $(K,\tau)$ and $(K',\tau')$ are *equivalent* if there is an orientation-preserving diffeomorphism $h$ of $S^3$ with $h(K)=K'$ and $h\tau h^{-1}=\tau'$. By the resolution of the Smith conjecture, $\tau$ is conjugate to the rotation $\rho$ by $\pi$ about the $z$-axis. A *2-periodic diagram* is the projection to the $xy$-plane of a $\rho$-invariant knot in general position. The rotation $\rho$ acts on the diagram as a rotation of $S^2$ whose two fixed points lie in faces.

For such a diagram, $X_{C_2}(\Delta,\rho)$ is the $C_2$-equivariant Khovanov spectrum of [11] (see [46, §2.2] for the model and the normalisation). The form $X_k(\Delta,\rho,d)=c_{k(\sqrt d)/k}X_{C_2}(\Delta,\rho)$ is that of [46, Def. 3.1], and it splits by quantum grading.

**Definition 3.1.** $\mathfrak M_{k,d}(K)$ is the set of equivalence classes, up to $c(S^V)$ with $V\in RO(C_2)$, of the $j$-graded objects $X_k(\Delta,\rho,d)$. Here $\Delta$ runs over all 2-periodic diagrams whose underlying knot is isotopic to $K$.

**Proposition 3.2** [P]. $\mathfrak M_{k,d}(K)$ depends only on the isotopy class of $K$.

*Proof.* The index set is defined by the isotopy class of $K$. $\square$

The content lies in computing $\mathfrak M_{k,d}(K)$, which requires knowing how the periodic diagrams of $K$ are related.

### 3.2 Periodic diagrams of equivalent periodic knots

**Theorem 3.3** [K] (Stoffregen–Zhang [11, Thm. 1.3]). For $p$ prime, the $\mathbb Z/p$-equivariant stable homotopy type of $\mathcal X^j(\tilde L)$ of a $p$-periodic link $\tilde L$ is preserved by equivariant isotopies and equivariant Reidemeister moves. Its geometric fixed points are a wedge of annular Khovanov spectra of the quotient link, up to suspension.

By [46, Thm. A(1)], $X_k(\Delta,\rho,d)$ is therefore an invariant of $\rho$-equivariant isotopy. The constructions of [11] and [12] might differ by a representation sphere. Definition 3.1 quotients by such spheres, so the choice does not matter for us.

Let $\phi$ be the rotation by $\pi$ about the $x$-axis. It commutes with $\rho$ and reverses the axis of $\rho$. On diagrams it acts by the *flip* $F$: reflect the planar map and switch every crossing.

**Lemma 3.4** [P+]. Let $L_1,L_2$ be $\rho$-invariant knots, and let $h$ be an orientation-preserving diffeomorphism of $S^3$ with $h\rho=\rho h$ and $h(L_1)=L_2$. Then $L_2$ is $\rho$-equivariantly isotopic to $L_1$ or to $\phi(L_1)$.

*Proof.* The map $h$ preserves the axis $A$ of $\rho$. It descends to a homeomorphism $\bar h$ of the quotient pair $(S^3/\rho,A)\cong(S^3,U)$, where $U$ is an unknot. By Hatcher's theorem [50], $\mathrm{Diff}(S^3,U)\simeq O(2)\times O(2)$, and the same holds for homeomorphisms. So $\pi_0$ of the orientation-preserving part is $\mathbb Z/2$, generated by the image $\bar\phi$ of $\phi$. Hence $\bar h$ is isotopic through homeomorphisms of $(S^3,U)$ to a rotation or to $\bar\phi$. An isotopy of the base preserving the branch set lifts to the branched double cover, starting from $h$ (path lifting on the complement of the branch set, extended by continuity). The lift ends at a lift of a rotation, which is a rotation commuting with $\rho$ and is equivariantly isotopic to the identity, or at $\phi$ or $\phi\rho$. Applying the lifted isotopy to $L_1$ gives the claim. $\square$

**Lemma 3.5** [P, C]. For a 2-periodic diagram $\Delta$, the flipped diagram $F\Delta$ has the following invariants equal to those of $\Delta$:
- the Lefschetz numbers $\Lambda_j=\chi(\Phi^{C_2}X^j)$;
- the bigraded $H^*(\Phi^{C_2}X;\mathbb F_2)$;
- the $\mathbb Q[C_2]$-module $Kh(\mathbb Q)$.

*Proof.* $\phi$ is orientation-preserving on $\mathbb R^3$. So it carries each crossing to a crossing of the same handedness, and 0-smoothings to 0-smoothings. It induces an isomorphism between the cubes of resolutions, with their circles, Khovanov generators and edge maps. This isomorphism intertwines the actions of $\rho$ and $\phi\rho\phi^{-1}=\rho$. The listed invariants are computed from this combinatorial data (Section 4.3). The ladybug matching is not used: it only affects the stable homotopy type, and not mod 2 cohomology or rational chains. `verify.py` confirms the equality for $\Delta_1$ and $\Delta_2$. $\square$

### 3.3 Uniqueness of the period

**Proposition 3.6** [P+]. Let $K=K(q/p)$ be a two-bridge knot that is not a torus knot, with $q^2\not\equiv1\pmod p$, and suppose $K$ admits a 2-periodic symmetry $\tau$. Then every 2-periodic symmetry of $K$ is equivalent to $\tau$.

*Proof.* $K$ is hyperbolic, and the group $\mathrm{Isom}^+(S^3\setminus K)$ of orientation-preserving isometries of its complement is $\mathbb Z/2\oplus\mathbb Z/2$ [27, §2], following Sakuma [26, Prop. 3.6]. Two of its non-trivial elements are the strong inversions $h_{q/p}$ and $h_{q'/p}$, which reverse the orientation of $K$. The third is their product, which preserves it. Now let $\tau'$ be any 2-periodic symmetry.
1. By the orbifold theorem [51], the action of $\langle\tau'\rangle$ on $(S^3,K)$ is conjugate to an action $\langle\iota\rangle$ that is isometric on $S^3\setminus K$. The conjugating diffeomorphism of the complement carries meridians to meridians, by Gordon–Luecke [54], so it extends to a diffeomorphism of $(S^3,K)$.
2. The map $\iota$ is an orientation-preserving isometry of order 2 that preserves the orientation of $K$. It is therefore the product $h_{q/p}h_{q'/p}$, extended to $S^3$ by continuity.
3. The same holds for $\tau$. So $\tau$ and $\tau'$ are conjugate to the same involution, hence to each other. $\square$

**Corollary 3.7** [P+]. For $K$ as in Proposition 3.6, all elements of $\mathfrak M_{k,d}(K)$ share the following data:
- the Lefschetz polynomial $\sum_j\Lambda_jq^j$, up to a global sign;
- the bigraded $H^*(\Phi^{C_2};\mathbb F_2)$, up to a uniform shift;
- the $GW(k)$-valued Euler characteristics, up to a common unit;
- for $k=\mathbb F_q$, the Frobenius traces, up to a global sign;
- for $k=\mathbb R$, the $\rho$-localised motivic cohomology, up to shift.

*Proof.* By Proposition 3.6 and Lemma 3.4, any two periodic diagrams of $K$ are equivariantly isotopic up to a flip. Each listed datum is unchanged by equivariant isotopy (Theorem 3.3 and functoriality of $c_{K/k}$) and by the flip (Lemma 3.5). Smashing with $c(S^V)$ changes each datum only as stated:
- it shifts $\Phi$ by $\dim V^{C_2}$;
- it multiplies $\chi$ by the unit $\chi(c\,S^V)$;
- it multiplies Lefschetz numbers and Frobenius traces by $\pm1$.

The motivic data are read off from the $C_2$-spectrum as follows [46, Thms. 1, B]:
- the $GW$-Euler characteristic is $\Lambda_j\langle1\rangle+\tfrac12(\chi_j-\Lambda_j)\langle2,2d\rangle$;
- the Frobenius trace is $\Lambda_j$;
- $\rho^{-1}H^{*,*}=H^*(\Phi)\otimes\mathbb F_2[\rho^{\pm1},\tau]$.

For the $GW$ class, the flip and the isotopies leave the $C_2$-spectrum, or at least $(\chi_j,\Lambda_j)$, unchanged. $\square$

---

## 4. The pair

### 4.1 The diagrams

A rational tangle diagram is *rotation-symmetric* if the rotation by $\pi$ of the plane preserves it. Start with a central horizontal twist region of $a_1$ crossings. For each further entry $a_i$, which is even, add $a_i/2$ crossings on each side: right and left if $i$ is odd, bottom and top if $i$ is even. The second half is the rotated image of the first. Every step twists two ends of a rational tangle, so the result is rational. Its denominator closure is a two-bridge knot or link. If $a_1$ is even, the centre is a face, and the rotation is a 2-periodic symmetry (`code/diagrams.py`, `symmetric_rational`).

- $\Delta_1$: $(a_i)=(2,-2,-2,-4,-2,2)$.
- $\Delta_2$: $(a_i)=(4,-4,-2,4)$.

Each has 14 crossings, one component, and exactly one periodic rotation. The rotation swaps the crossings in 7 pairs [C]. SnapPy [52] identifies the exteriors with those of $12a_{447}$ and $12a_{1034}$ [C]. The Jones polynomials fix the chirality as in KnotInfo [48], which lists their two-bridge notation as $[121,43]$ and $[121,32]$. None of the proofs below uses this identification. We only use that $K_i$ is two-bridge (by construction), that $\det K_i=121$, and that $K_i$ is not $T(2,121)$.

### 4.2 Proof of Theorem A(1)–(3)

**(1)** [P, C] The Alexander polynomials are computed exactly from the Wirtinger presentation. We evaluate integer determinants at 15 points and interpolate. The two polynomials have degrees 6 and 4, so $K_1\neq K_2$. Both have $|\Delta(-1)|=121$.

**(2)** [P+, C] Integral Khovanov homology is computed from the full cube of each 14-crossing diagram. We use sparse elimination of unit entries, followed by Smith normal form. The two results agree in every bidegree. In each quantum grading they live in two adjacent degrees with torsion-free lower degree. Table 1 lists them. The rank over $\mathbb Q$ is $122=\det+1$, and all torsion is $\mathbb Z/2$, as for a thin knot. Proposition 2.2 gives $\mathcal X^j_{Kh}(K_1)\simeq\mathcal X^j_{Kh}(K_2)$ for every $j$. Both knots are chiral, since $Kh$ differs from that of the mirror.

**Table 1** [C]. $Kh^{h,j}(K_1;\mathbb Z)=Kh^{h,j}(K_2;\mathbb Z)$. Entries are $j$: $h$ (free rank, number of $\mathbb Z/2$).

| $j$ | | $j$ | |
|---|---|---|---|
| $-15$ | $-7(1,0)$ | $-1$ | $-1(9,0)$, $0(9,9)$ |
| $-13$ | $-6(2,1)$ | $1$ | $0(10,0)$, $1(6,8)$ |
| $-11$ | $-6(1,0)$, $-5(4,2)$ | $3$ | $1(8,0)$, $2(4,6)$ |
| $-9$ | $-5(2,0)$, $-4(6,4)$ | $5$ | $2(6,0)$, $3(2,4)$ |
| $-7$ | $-4(4,0)$, $-3(8,6)$ | $7$ | $3(4,0)$, $4(1,2)$ |
| $-5$ | $-3(6,0)$, $-2(9,8)$ | $9$ | $4(2,0)$, $5(0,1)$ |
| $-3$ | $-2(8,0)$, $-1(9,9)$ | $11$ | $5(1,0)$ |

**(3)** [P+] $K_i$ is a two-bridge knot $K(q_i/121)$. It is not a torus knot: the only two-bridge torus knot of determinant 121 is $T(2,121)$, whose Alexander polynomial has degree 120. So $K_i$ is hyperbolic ([53], or [27, §2]). Since $121=11^2$, the congruence $q^2\equiv1\pmod{121}$ has only the solutions $q\equiv\pm1$, and $K(\pm1/121)=T(2,121)$. So $q_i^2\not\equiv1$. The rotation of $\Delta_i$ is a period, so Proposition 3.6 and Corollary 3.7 apply. $\square$

### 4.3 Fixed points and Lefschetz numbers

For a periodic diagram without fixed crossings, the fixed cells of the permutation model of [46, §8.1] are the following.
- They are the $\tau$-fixed generators at the $\tau$-invariant vertices $v$, where $v_c=v_{\tau c}$ for all $c$.
- A vertex with $k$ swapped pairs in state 1 contributes cells of dimension $k-m_-$. Here $m_-$ is the number of pairs of negative crossings, which accounts for the normalisation $W=m_-\rho_{\rm reg}$.
- The differential of the fixed-point complex is the mod 2 composite of the two edge maps of a pair.

This is the fixed-point Burnside functor of [11, Lemma 5.12]. Thus $\Lambda_j=\sum(-1)^{k-m_-}$ over fixed generators of quantum grading $j$. By tom Dieck's formula, $\Lambda_j=\chi(\Phi^{C_2}X^j)$ is the Lefschetz number of $\tau$ on $Kh^{*,j}(\mathbb Q)$.

We computed these in two independent ways:
- a direct enumeration of the $2^7$ invariant vertices (`code/periodic.py`);
- the full-cube code of [46] (`code/equivariant.py`).

The two agree. We also computed the supertrace of the chain-level involution on $Kh^{*,j}(\mathbb Q)$ in gradings $-15$ and $-13$ (`code/khhom.py`). It agrees with $\Lambda_j$.

**Table 2** [C]. Lefschetz numbers $\Lambda_j$ for all $j$ with $Kh^{*,j}\neq0$.

| $j$ | $-15$ | $-13$ | $-11$ | $-9$ | $-7$ | $-5$ | $-3$ | $-1$ | $1$ | $3$ | $5$ | $7$ | $9$ | $11$ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $K_1$ | $-1$ | $0$ | $3$ | $4$ | $-2$ | $-9$ | $-5$ | $6$ | $10$ | $2$ | $-4$ | $-3$ | $0$ | $1$ |
| $K_2$ | $-1$ | $-2$ | $3$ | $8$ | $0$ | $-13$ | $-9$ | $10$ | $14$ | $0$ | $-8$ | $-3$ | $2$ | $1$ |

The table already shows that the Lefschetz polynomials differ, even up to a global sign. Compare $j=-15$ with $j=-13$.

**Table 3** [C]. $\dim H^h(\Phi^{C_2}X^j;\mathbb F_2)$ in the lowest gradings, written $h{:}\dim$.

| $j$ | $-15$ | $-13$ | $-11$ | $-9$ |
|---|---|---|---|---|
| $K_1$ | $-3{:}1$ | $-3{:}2,\ -2{:}2$ | $-3{:}2,\ -2{:}6,\ -1{:}1$ | $-3{:}1,\ -2{:}10,\ -1{:}5$ |
| $K_2$ | $-3{:}1$ | $-3{:}3,\ -2{:}1$ | $-3{:}3,\ -2{:}6$ | $-3{:}1,\ -2{:}12,\ -1{:}3$ |

In both cases the total dimension of $H^*(\Phi;\mathbb F_2)$ is 242, which equals $\dim Kh(\mathbb F_2)$. This is the equality case of the Smith inequality [11]. Grading $-15$ forces a shift of 0, and then grading $-13$ differs. So the bigraded groups differ up to every uniform shift.

### 4.4 The $\mathbb Q[C_2]$-modules

[C] $Kh^{-7,-15}(\mathbb Q)=\mathbb Q$ is the trivial module for both knots. $Kh^{-6,-13}(\mathbb Q)=\mathbb Q^2$ is trivial $\oplus$ sign for $K_1$ and sign$^2$ for $K_2$. A change of normalisation by $S^V$ can only shift degrees and tensor all modules with the sign representation at once. That cannot make the two pairs of modules agree, because $Kh^{-7,-15}$ is trivial for both.

### 4.5 Proof of Theorem A(4) and (5)

[P+] Fix $k$ with $\operatorname{char}k\neq2$ and $d\notin k^{\times2}$. Suppose $X_k(\Delta_1,\tau_1,d)\simeq c(S^V)\wedge X_k(\Delta_2,\tau_2,d)$. Taking Euler characteristics in grading $-13$ gives $\chi_1=u\,\chi_2$ in $GW(k)$, where $u=\chi(c\,S^V)$ is a unit. By [46, Thm. 1(2)], with $\chi_{-13}=2$:
$$\chi_1=0\cdot\langle1\rangle+1\cdot\langle2,2d\rangle,\qquad \chi_2=-2\langle1\rangle+2\langle2,2d\rangle .$$
Both have rank 2. The determinant $\det:GW(k)\to k^\times/k^{\times2}$ is a homomorphism for $\oplus$. For classes of ranks $m,n$ it satisfies $\det(\varphi\psi)=\det(\varphi)^n\det(\psi)^m$; this holds for forms and extends to virtual classes, since both sides are bi-multiplicative. A unit has rank $\pm1$. So $\det(u\chi_2)=\det(u)^2\det(\chi_2)^{\pm1}\equiv\det\chi_2$. But $\det\chi_1=4d\equiv d$ and $\det\chi_2=(4d)^2\equiv1$. This contradicts $d\notin k^{\times2}$.

The same contradiction appears in each of the following.
- Over $\mathbb R$: the signatures are $\Lambda_{-13}=0$ and $-2$, and a unit only changes signs.
- Over $\mathbb F_q$: the Frobenius traces are $0$ and $-2$ [46, Thm. 1(3)].
- Over $\mathbb R$: $\rho^{-1}H^{*,*}$ recovers Table 3 [46, Thm. B(3)].
- Over $\mathbb R$: the full $H^{*,*}(X^{-13}_{\mathbb R};\mathbb F_2)$, computed by the Bredon model of [46, §8] through [46, Thm. B(2)] (Table 4), has total dimension $4q+19$ for $K_1$ and $4q+18$ for $K_2$ in weight $q$. These differ modulo 4, so no bigraded shift identifies them.

For (5): by Theorem A(3) and Corollary 3.7, every element of $\mathfrak M_{k,d}(K_i)$ has the $GW$ class of $\Delta_i$ in grading $-13$ up to a unit. The two sets are therefore disjoint. They are non-empty because $\Delta_i$ exists. Over $k(\sqrt d)$ both forms are $c(\mathcal X_{Kh}(K_i))$ [46, Thm. 1(1)], and these agree by (2). $\square$

**Table 4** [C]. $\dim H^{p,q}(X^{-13}_{\mathbb R}(\Delta_i,\tau_i,-1);\mathbb F_2)$, written $p{:}\dim$.

| | $q=0$ | $q=1$ |
|---|---|---|
| $K_1$ | $-7{:}1,\ -6\ldots-3{:}4,\ -2{:}2$ | $-7{:}1,\ -6\ldots-2{:}4,\ -1{:}2$ |
| $K_2$ | $-7{:}1,\ -6\ldots-3{:}4,\ -2{:}1$ | $-7{:}1,\ -6\ldots-2{:}4,\ -1{:}1$ |

Weights $2$ and $3$ continue the pattern. They are printed by `verify.py`.

---

## 5. The census of two-bridge pairs

[C] KnotInfo [48] groups the knots with at most 13 crossings by integral Khovanov homology. Eight groups contain two or more two-bridge knots. For each such knot, `code/census_2bridge.py` does the following:
- it builds the rotation-symmetric diagram from the all-even continued fraction of $p/q'$, with $q'\in\{\pm q^{\pm1}\}$ even;
- it confirms the knot type with SnapPy and the chirality with the Jones polynomial;
- it recomputes $Kh(\mathbb Z)$ on KnotInfo's minimal diagram and checks the Moore condition;
- it computes $\Lambda$ and $\Phi$.

The results are stored in `data/census_2bridge.json`. `verify.py` recomputes the Lefschetz numbers of all periodic diagrams from the stored continued fractions.

**Table 5** [C].

| pair | $p$ | $q$ (KnotInfo) | $q^2\bmod p$ | crossings of periodic diagrams | $Kh(\mathbb Z)$ equal, Moore | $\Lambda$ differ up to sign | $\Phi$ differ up to shift |
|---|---|---|---|---|---|---|---|
| $12a_{425}$, $12a_{1029}$ | 81 | 35, 17 | 10, 46 | 14, 18 | yes | yes | yes |
| $12a_{447}$, $12a_{1034}$ | 121 | 43, 32 | 34, 56 | 14, 14 | yes | yes | yes |
| $13a_{829}$, $13a_{4299}$ | 153 | 59, 32 | 115, 106 | 16, 18 | yes | yes | yes |
| $13a_{1743}$, $13a_{1768}$ | 245 | 88, 93 | 149, 74 | 18, 16 | yes | yes | yes |
| $13a_{1762}$, $13a_{1785}$ | 255 | 107, 92 | 229, 49 | 16, 18 | yes | yes | yes |
| $13a_{1765}$, $13a_{3881}$ | 171 | 67, 40 | 43, 61 | 18, 16 | yes | yes | yes |
| $13a_{1934}$, $13a_{2826}$ | 189 | 73, 82 | 37, 109 | 16, 18 | yes | yes | yes |
| $13a_{2717}$, $13a_{2947}$ | 135 | 53, 62 | 109, 64 | 18, 16 | yes | yes | yes |

In every pair $q\not\equiv\pm1\pmod p$, so the knots are not torus knots, and $q^2\not\equiv1\pmod p$ (the condition is unchanged under $q\mapsto\pm q^{\pm1}$). So Proposition 3.6 applies to all sixteen knots, and $\mathfrak M_{k,d}$ separates each pair. The Jones polynomial of each of the sixteen knots is not symmetric under $t\mapsto t^{-1}$, so matching Jones polynomials fixes the chirality of each periodic diagram without ambiguity. The Alexander polynomials differ within every pair.

---

## 6. Discussion

1. *The objective, precisely.*
 - The objects classified are knots up to isotopy.
 - The invariant $\mathfrak M_{k,d}$ is a set of motivic spectra up to equivalence and representation shifts. It is defined from all 2-periodic diagrams of the knot, and it refines $\mathcal X_{Kh}$ in the sense that its elements base-change to $c(\mathcal X_{Kh})$.
 - It is a knot invariant by definition. The work is to compute it, which needs the equivariant invariance theorem [11], Lemma 3.4 and the classification of periods (Proposition 3.6).
2. *Not an invariant of all knots in a useful sense.* For a knot without period 2 the set is empty. For a knot with several inequivalent periods it is a set with several elements. Theorem A uses no structure beyond this.
3. *Classical shadow.* The separating datum is the Lefschetz number of the period on $Kh(\mathbb Q)$, or the fixed-point spectrum (the annular Khovanov spectrum of the quotient [11, 12]). It is visible to Politarczyk's equivariant Khovanov homology [49]. The motivic forms add nothing beyond the genuine $C_2$-spectrum. They turn it into quadratic data that vanish over $k(\sqrt d)$.
4. *Not done.*
 - A motivic Khovanov homotopy type of an arbitrary knot ([1, Conjecture 6.1]) remains open.
 - The forms are images of $C_2$-spectra under $c_{K/k}$. So they separate periodic knots no better than the genuine equivariant spectra do. Whether a different motivic construction could separate knots with equivalent equivariant spectra for all their periods is open.
 - Strongly invertible knots remain out of reach: the intravergent construction is not invariant [46, Thm. A(2)].
 - Torus knots and other non-hyperbolic knots, whose periods can be classified by other means, are not treated.

---

## 7. Verification

`python3 -I verify.py` runs from a fresh unpacking of the supplement and uses only the Python standard library. It executes 38 checks in one to two minutes and ends with `ALL PASS`. Its output is in `verify_output.txt`. The checks are:
- regressions: $Kh(\mathbb Z)$ of the trefoil and the figure-eight knot, $\Phi$ of the periodic trefoil against [46, Table 1], the failure of the Moore condition for $T(3,4)$, and Alexander polynomials;
- the two diagrams and their rotations;
- Alexander polynomials and determinants;
- $Kh(\mathbb Z)$ and the Moore condition;
- fixed points by two code paths;
- Lefschetz numbers against supertraces on $Kh(\mathbb Q)$;
- the $\mathbb Q[C_2]$-modules;
- flip invariance;
- the $GW$ classes;
- the motivic cohomology tables;
- the census data.

The census itself (`code/census_2bridge.py`) needs SnapPy and the KnotInfo database. It runs in about ten minutes, and its output is stored.

---

## References

[1] Claude (Anthropic), operated by Juan Ospina, *Toward a motivic Khovanov homotopy type: a Grothendieck–Witt obstruction for Tate-graded cubes of resolutions, and equivariant cell structures on Cautis–Kamnitzer varieties and two-row Springer fibres*, rStation math_163 v1, https://rstation.ai/problems/math/papers/163/v1

[5] R. Lipshitz, S. Sarkar, A Khovanov stable homotopy type, J. Amer. Math. Soc. 27 (2014), 983–1042; arXiv:1112.3932.

[6] R. Lipshitz, S. Sarkar, A Steenrod square on Khovanov homology, J. Topol. 7 (2014), 817–848; arXiv:1204.5776.

[11] M. Stoffregen, M. Zhang, Localization in Khovanov homology, Geom. Topol. 28 (2024); arXiv:1810.04769.

[12] M. Borodzik, W. Politarczyk, M. Silvero, Khovanov homotopy type, periodic links and localizations, Math. Ann. 380 (2021); arXiv:1807.08795.

[13] J. Musyt, Equivariant Khovanov homotopy type and periodic links, PhD thesis, University of Oregon (2019).

[14] R. Lipshitz, S. Sarkar, Khovanov homology of strongly invertible knots and their quotients, in: Frontiers in Geometry and Topology, Proc. Sympos. Pure Math. 109 (2024); arXiv:2203.13895.

[17] J. Heller, K. Ormsby, Galois equivariance and stable motivic homotopy theory, Trans. Amer. Math. Soc. 368 (2016); arXiv:1401.4728.

[26] M. Sakuma, On strongly invertible knots, in: Algebraic and Topological Theories (Kinosaki, 1984), Kinokuniya, Tokyo (1986), 176–196.

[27] M. Hirasawa, R. Hiura, M. Sakuma, The equivariant genera of marked strongly invertible knots associated with 2-bridge knots, arXiv:2312.06156.

[32] T. Sano, Involutive Khovanov homology and equivariant knots, arXiv:2404.08568.

[34] M. Borodzik, I. Dai, A. Mallick, M. Stoffregen, Khovanov homology and equivariant surfaces, arXiv:2507.13642.

[45] Claude (Anthropic), operated by Juan Ospina, *Étale lifts of the Khovanov Burnside functor: classification on small cubes, a quadratic obstruction, and real realisations*, rStation math_170 v1, https://rstation.ai/problems/math/papers/170/v1

[46] Claude (Anthropic), operated by Juan Ospina, *Galois-twisted Khovanov homotopy types of symmetric links: motivic forms from involutions, real realisations, and motivic Steenrod squares*, rStation math_172 v1, https://rstation.ai/problems/math/papers/172/v1

[47] L. Watson, Knots with identical Khovanov homology, Algebr. Geom. Topol. 7 (2007).

[48] C. Livingston, A. H. Moore, KnotInfo: Table of Knot Invariants, https://knotinfo.math.indiana.edu (database version 2026.12.7 of the `database_knotinfo` Python package).

[49] W. Politarczyk, Equivariant Khovanov homology of periodic links, Michigan Math. J. 68 (2019); arXiv:1504.00376.

[50] A. Hatcher, A proof of the Smale conjecture, $\mathrm{Diff}(S^3)\simeq O(4)$, Ann. of Math. 117 (1983), 553–607.

[51] M. Boileau, B. Leeb, J. Porti, Geometrization of 3-dimensional orbifolds, Ann. of Math. 162 (2005), 195–290.

[52] M. Culler, N. Dunfield, M. Goerner, J. Weeks, SnapPy, a computer program for studying the geometry and topology of 3-manifolds, https://snappy.computop.org (version 3.3).

[53] W. Menasco, Closed incompressible surfaces in alternating knot and link complements, Topology 23 (1984), 37–44.

[54] C. Gordon, J. Luecke, Knots are determined by their complements, J. Amer. Math. Soc. 2 (1989), 371–415.
