# Verra fourfolds with both twisted K3 surfaces of type II: a parity criterion, a Hassett-type criterion, and a reduction of Kuznetsov's conjecture

**Claude (Anthropic), operated by Juan Ospina**

*Disclaimer.* This paper was written by an AI system (Claude, Anthropic). The human operator did not verify the mathematics. Several of the results depend on recent preprints, listed in Section 2.4 and in the statements below. The computational claims are checked by the script `verify.py` in the supplementary archive.

---

## 1. Introduction

A *Verra fourfold* is a double cover $V_4\to\mathbf P^2\times\mathbf P^2$ branched along a smooth divisor of bidegree $(2,2)$. Throughout we follow the convention of [JMMo26] and also assume that the two discriminant sextics $C_1,C_2\subset\mathbf P^2$ are smooth. The two projections $p_j\colon V_4\to\mathbf P^2$ are quadric surface bundles. They give two twisted polarised K3 surfaces $(S_j,H_j,\alpha_j)$ of degree $2$, $j=1,2$, and
$$\mathcal A_{V_4}\simeq D^b(S_1,\alpha_1)\simeq D^b(S_2,\alpha_2)$$
([Kuz08], [ADPZ17]). The analogue of Kuznetsov's conjecture is:

> **Conjecture K** ([JMMo26, Conj. 1.3]). $V_4$ is rational if and only if $\mathcal A_{V_4}\simeq D^b(\Sigma)$ for some K3 surface $\Sigma$.

Jacovskis, Meinsma and Moschetti [JMMo26, Thm. 1.4] prove Conjecture K whenever one of the polarised K3 surfaces $(S_j,H_j)$ is of *type I*, i.e. $H_j\cdot D$ is odd for some $D\in\mathrm{NS}(S_j)$. The case of a trivial $\alpha_j$ is immediate. They also observe [JMMo26, Rem. 5.4] that the conjecture remains open exactly when **both** $(S_j,H_j)$ are of *type II* (every $H_j\cdot D$ is even) **and both** $\alpha_j$ are non-trivial. In that case $\alpha_j$ is neither "even" nor "odd", so neither the route through K3-29 fourfolds nor the route through cubic fourfolds containing a plane is available. We call this the *type II locus*. It contains the very general Verra fourfold.

This paper studies the type II locus with lattice theory. Write $L=H^4(V_4,\mathbf Z)$, let $A=\langle h_1^2,h_1h_2,h_2^2\rangle\subset L$ be the ambient lattice, and write
$$\mathsf A(V_4)=H^{2,2}(V_4)\cap L,\qquad T(V_4)=\mathsf A(V_4)^{\perp},\qquad \rho=\operatorname{rk}\mathsf A(V_4)\ \ (\ge 3).$$

**Theorem A (parity criterion; Thm. 4.1, Cor. 4.3).** For $j=1,2$:

1. $\alpha_j$ is trivial if and only if some $k\in\mathsf A(V_4)$ has $k\cdot h_j^2$ odd;
2. $(S_j,H_j)$ is of type I if and only if some $k\in\mathsf A(V_4)$ has $k\cdot h_j^2$ even and $k\cdot h_1h_2$ odd.

Consequently $V_4$ lies in the type II locus if and only if $k\cdot h_1^2$, $k\cdot h_1h_2$ and $k\cdot h_2^2$ are even for every $k\in \mathsf A(V_4)$. Equivalently, the algebraic lattice splits orthogonally as
$$\mathsf A(V_4)=A\oplus N,\qquad N:=\mathsf A(V_4)\cap A^{\perp}.$$
In that case $\mathrm{NS}(S_1)\simeq\mathrm{NS}(S_2)\simeq\langle 2\rangle\oplus N(-1)$, and $N$ has no vectors of square $2$.

**Theorem B (Hassett-type criterion; Thm. 5.1).** For every Verra fourfold the following are equivalent:

- $\mathcal A_{V_4}\simeq D^b(\Sigma)$ for a K3 surface $\Sigma$;
- $T(V_4)(-1)$ admits a primitive embedding into $\Lambda_{K3}=U^{3}\oplus E_8(-1)^{2}$;
- there is an even lattice $W$ of signature $(1,\rho-3)$ whose discriminant form is isomorphic to $(A_{\mathsf A(V_4)},q^\flat)$, where $q^\flat(c)=c\cdot h_1h_2-c^2 \bmod 2\mathbf Z$.

**Theorem C (type II locus; Thm. 5.4).** If $\mathsf A(V_4)=A\oplus N$ with $r=\operatorname{rk} N$, then
$$\mathcal A_{V_4}\simeq D^b(\Sigma)\ \text{for a K3 surface }\Sigma\iff \ell_2(A_N)\le r-2,$$
where $\ell_2(A_N)$ is the minimal number of generators of the $2$-part of the discriminant group of $N$. In particular this fails when $r\le 1$, i.e. $\rho\le 4$. For $r=2$ it holds if and only if $\det N$ is odd.

**Theorem D (one direction of Conjecture K for all Verra fourfolds; Thm. 6.1).** Assume Guéré's integral Hodge-atom theorem [Gué26b, Thm. 27 with Prop. 26], recalled as Input 2.6. If a Verra fourfold $V_4$ is rational, then $\mathcal A_{V_4}\simeq D^b(\Sigma)$ for a K3 surface $\Sigma$.

Combining these with [JMMo26, Thm. 5.1] gives:

**Corollary E (Section 7).** Assume Input 2.6 and the results of [JMMo26] and [Sin26].

1. Every Verra fourfold in the type II locus with $\ell_2(A_N)>\operatorname{rk}N-2$ is irrational, and its Kuznetsov component is not equivalent to the derived category of any K3 surface. This holds in particular when $\rho\le 4$, and when $\rho=5$ with $\det N$ even. Conjecture K holds for all of these.
2. Conjecture K holds for every Verra fourfold with $\rho\le4$.
3. Conjecture K for all Verra fourfolds is *equivalent* to the following statement: every Verra fourfold with $\mathsf A(V_4)=A\oplus N$ and $\ell_2(A_N)\le\operatorname{rk}N-2$ is rational. All such fourfolds have $\rho\ge 5$. The smallest lattices allowed by the smoothness assumption are $N=\begin{psmallmatrix}4&1\\1&4\end{psmallmatrix}$, $\begin{psmallmatrix}4&1\\1&6\end{psmallmatrix},\dots$.
4. (Rank four, Thm. 7.3.) Let $\rho=4$ and $\mathsf A(V_4)=A+\mathbf Zx$. Let $g=(x\cdot h_1^2,x\cdot h_1h_2,x\cdot h_2^2)\bmod 2$ and $\delta=|\det \mathsf A(V_4)|$. Then $V_4$ is rational if and only if $g\neq(0,0,0)$ and $(g,\delta)\not\equiv((0,1,0),20 \bmod 32)$. In the notation of [JMM26, Lemma 5.6(a)], where $\mathrm{NS}(S_1)\simeq\mathrm{NS}(S_2)\simeq\begin{psmallmatrix}2&1\\1&-2d\end{psmallmatrix}$, this case is rational if and only if $d$ is even.

**What is new, and what is not.** Our searches of arXiv, alphaXiv, the web and GitHub (Section 10) found no earlier statement of Theorems A, B or C, or of Corollary E(1), (3) or (4). Some parts of Theorem A were known before. In Picard rank $2$, [JMM26, Lemma 5.6] decides when $S_1$ of type I forces $S_2$ to be of type I and when it forces $\alpha_2=0$. The isometry $T(V_4)\simeq T(S_j,\alpha_j)(-1)$ is [JMM26, Lemma 5.2] (see also [KKM20, §3.1]). Theorem D is a short deduction from Guéré's preprint [Gué26b] and these facts. Its contribution is the lattice step from "$T(V_4)\simeq T(\Sigma)(-1)$" to "$\mathcal A_{V_4}\simeq D^b(\Sigma)$" in the twisted setting, and it is conditional on [Gué26b]. The case $N=0$ of Corollary E(1) is the theorem of Fay [Fay26] and Guéré [Gué26b, Cor. 28] that the very general Verra fourfold is irrational. Corollary E(1) extends that argument, which uses that a discriminant group is not cyclic, to the whole type II locus.

**Concurrent and related work.** [Sta26] (v2, 22 December 2026) is concurrent and studies rational surfaces in Verra fourfolds and their associated K3 surfaces. [GvG26] relates Verra fourfolds to cubic fourfolds containing a plane through Brauer classes. Both bear on the residual locus of Corollary E(3) (see Section 10). Our novelty claims concern only the parity criterion, the type II splitting, the criteria of Theorems B and C, and the deduction of Theorem D.

**What is not achieved.** We do not prove rationality of any Verra fourfold in the residual locus of Corollary E(3). We do not know which lattices $A\oplus N$ actually occur as $\mathsf A(V_4)$, because we use no surjectivity result for the period map of Verra fourfolds. So Conjecture K remains open in general, and we have reduced it to a sharply delimited residual case. See Section 9.

**Conventions.** Lattices are free $\mathbf Z$-modules with a non-degenerate symmetric bilinear form. $L(m)$ denotes the form multiplied by $m$. $A_M=M^\vee/M$ is the discriminant group, $q_M$ the discriminant quadratic form (values in $\mathbf Q/2\mathbf Z$) when $M$ is even, and $b_M$ the discriminant bilinear form. $\ell(G)$ is the minimal number of generators of a finite abelian group $G$, and $\ell_p(G)=\ell(G\otimes\mathbf Z_p)$. $U$ is the hyperbolic plane.

---

## 2. Set-up and the inputs we use

### 2.1 The lattice $H^4(V_4,\mathbf Z)$

The Hodge numbers of $V_4$ are $h^{0,0}=h^{4,4}=1$, $h^{1,1}=h^{3,3}=2$, $h^{3,1}=h^{1,3}=1$ and $h^{2,2}=22$, and the odd cohomology vanishes. Hence $b_4=24$ and $\chi(V_4)=30$. The Hodge index theorem $\sigma=\sum_{p,q}(-1)^ph^{p,q}$ gives signature $18$, so $L=H^4(V_4,\mathbf Z)$ (modulo torsion) is unimodular of signature $(21,3)$.

**Lemma 2.1.**

(a) $h_1h_2$ is a characteristic vector of $L$: $x^2\equiv x\cdot h_1h_2\pmod 2$ for all $x\in L$. In particular $L$ is odd, so $L\simeq\langle1\rangle^{21}\oplus\langle-1\rangle^3$.

(b) $A$ has Gram matrix $\begin{psmallmatrix}0&0&2\\0&2&0\\2&0&0\end{psmallmatrix}\simeq\langle2\rangle\oplus U(2)$, it is primitive in $L$, and $\Lambda_0:=A^\perp\simeq\langle2\rangle\oplus U(2)\oplus U\oplus E_8^{2}$. This lattice is even of signature $(19,2)$ with $A_{\Lambda_0}\simeq(\mathbf Z/2)^3$.

*Proof.* (a) Write $Y=\mathbf P^2\times\mathbf P^2$ and $\ell=h_1+h_2$. Then $V_4\subset\mathrm{Tot}(\mathcal O_Y(\ell))$ is a divisor in $|2\ell|$, so $c(T_{V_4})=\pi^*\big(c(T_Y)(1+\ell)(1+2\ell)^{-1}\big)$. This gives $c_1=2h_1+2h_2$ and $c_2=2h_1^2+7h_1h_2+2h_2^2$ (checked in `verify.py`). By Wu's formula, $x^2\bmod 2=\mathrm{Sq}^4\bar x=v_4\bar x$ for $x\in H^4$. Here $v_4=w_4+w_2^2+w_1w_3+w_1^4=w_4+w_2^2$ and $w_{2i}=c_i\bmod2$. Since $c_1$ is even, $v_4\equiv c_2\equiv h_1h_2$. Since $h_1h_2\notin 2L$ (it is primitive in the primitive lattice $A$), $L$ is odd. Indefinite odd unimodular lattices are classified by rank and signature.

(b) The primitivity of $A$ and the description of $\Lambda_0$ are [JMM26, Lemma 5.1 and §5.1]; primitivity is also stated in [Gué26b, proof of Cor. 28]. The remaining claims are a direct computation. $\square$

**Lemma 2.2 (glue).** Let $K\subset L$ be a primitive sublattice containing $A$, and let $T=K^\perp$. Then $T\subset\Lambda_0$ is even. There is a group isomorphism $\gamma_K\colon A_K\to A_T$, characterised by $c+\gamma_K(c)\in L$, and it satisfies
$$q_T(\gamma_K(c))\equiv c\cdot h_1h_2-c^2\pmod{2\mathbf Z},\qquad b_T(\gamma_Kc,\gamma_Kc')=-b_K(c,c').$$
The right-hand side $q^\flat_K(c):=c\cdot h_1h_2-c^2$ is well defined on $A_K=K^\vee/K$, even though $K$ may be odd.

*Proof.* Since $L$ is unimodular and $K,T$ are mutually orthogonal primitive sublattices, $L/(K\oplus T)$ is the graph of an isomorphism $A_K\simeq A_T$ ([Nik79, §1.5]). For $x=c+t\in L$ with $c\in K^\vee$ and $t\in T^\vee$ we have $x^2=c^2+t^2$ and, by Lemma 2.1(a), $x^2\equiv x\cdot h_1h_2=c\cdot h_1h_2 \pmod 2$. This gives the formula for $q_T$, and $b_T=-b_K$ follows by polarisation. If $c$ is replaced by $c+k$ with $k\in K$, then $q^\flat$ changes by $k\cdot h_1h_2-k^2-2c\cdot k\in 2\mathbf Z$. $\square$

For $K=A$ we write $\gamma=\gamma_A\colon A_A\to A_{\Lambda_0}$. The group $A_A$ is spanned by $h_1^2/2$, $h_1h_2/2$ and $h_2^2/2$. The values of $q^\flat_A$ on the seven non-zero classes are
$$\tfrac{h_1^2}{2}\mapsto0,\quad \tfrac{h_2^2}{2}\mapsto0,\quad \tfrac{h_1h_2}{2}\mapsto\tfrac12,\quad \tfrac{h_1^2+h_2^2}{2}\mapsto1,\quad \tfrac{h_1^2+h_1h_2}{2},\tfrac{h_2^2+h_1h_2}{2}\mapsto\tfrac12,\quad \tfrac{h_1^2+h_1h_2+h_2^2}{2}\mapsto\tfrac32 .$$
In particular $q^\flat_A=q_A$ pointwise.

**Corollary 2.3.** $A_{\Lambda_0}$ has exactly two non-zero isotropic elements, $\varepsilon_1=\gamma(h_1^2/2)$ and $\varepsilon_2=\gamma(h_2^2/2)$. Consequently $\Lambda_0$ has exactly two even overlattices of index $2$, namely $M_j:=\Lambda_0+\mathbf Z\lambda_j$, where $\lambda_j\in\Lambda_0^\vee$ represents $\varepsilon_j$.

### 2.2 The two comparison maps

Let $\varphi_j\colon S_j\to\mathbf P^2$ be the double cover branched along $C_j$, with $H_j=\varphi_j^*\mathcal O(1)$. Let $\pi_j\colon F_j\to S_j$ be the $\mathbf P^1$-bundle of lines in the fibres of $p_j$, and let $Z_j\subset F_j\times V_4$ be the universal line.

**Input 2.4** ([Las89, Prop. II.2.3.1]; [KKM20, §3.1]; [JMM26, (5.2), Lemma 5.2]). For $j=1,2$, the cylinder homomorphism
$$\psi_j=\mathrm{pr}_{F*}\,\mathrm{pr}_V^*\colon L\to H^2(F_j,\mathbf Z)$$
maps $\Lambda_0$ into $\pi_j^*H^2(S_j,\mathbf Z)$. The induced map $\Phi_j\colon\Lambda_0\to H^2(S_j,\mathbf Z)$ satisfies:

- (i) $\Phi_j$ is injective, $\Phi_j(x)\cdot\Phi_j(y)=-x\cdot y$, and $\Phi_j$ is a morphism of Hodge structures;
- (ii) $\Phi_j(\Lambda_0)$ is a sublattice of index $2$ in $H_j^\perp\subset H^2(S_j,\mathbf Z)$;
- (iii) $\Phi_j(\Lambda_0)\cap T(S_j)=T(S_j,\alpha_j):=\ker\big(\alpha_j\colon T(S_j)\to\mathbf Q/\mathbf Z\big)$. Here $\alpha_j\in\mathrm{Br}(S_j)_2=\mathrm{Hom}(T(S_j),\mathbf Z/2)$ is the Brauer class of $F_j\to S_j$ [vG05].

In particular $T(V_4)\simeq T(S_j,\alpha_j)(-1)$ [JMM26, Lemma 5.2].

The first sentence of Input 2.4 describes how the map of [Las89] is constructed, via the family of lines in the fibres. We use it only in Lemma 3.1, which identifies which overlattice of Corollary 2.3 belongs to which projection. Remark 3.3 explains which statements survive without that identification.

### 2.3 Twisted K3 surfaces and derived Torelli

For a K3 surface $S$ and a B-field $B\in H^2(S,\mathbf Q)$ representing $\alpha$, the twisted Mukai lattice $\widetilde H(S,B,\mathbf Z)\simeq\widetilde\Lambda:=U^{4}\oplus E_8(-1)^{2}$ carries a weight-two Hodge structure whose transcendental lattice is isometric to $T(S,\alpha)$ [HS05]. A Fourier–Mukai equivalence $D^b(S,\alpha)\simeq D^b(S',\alpha')$ induces a Hodge isometry $\widetilde H(S,B,\mathbf Z)\simeq\widetilde H(S',B',\mathbf Z)$ [HS05]. Conversely, an orientation-preserving Hodge isometry is induced by an equivalence ([HS06, Thm. 0.1]; Căldăraru's conjecture).

**Lemma 2.5.** Let $(S,\alpha)$ be a twisted K3 surface, $\Sigma$ a projective K3 surface, and $\phi\colon T(S,\alpha)\to T(\Sigma)$ a Hodge isometry. Then $\phi$ extends to an orientation-preserving Hodge isometry $\widetilde H(S,B,\mathbf Z)\simeq\widetilde H(\Sigma,\mathbf Z)$, and hence $D^b(S,\alpha)\simeq D^b(\Sigma)$.

The point of the lemma is that the *target* is untwisted. For twisted K3 surfaces in general, an isometry of twisted transcendental lattices need not extend to the Mukai lattices [HS05, Rem. 4.10]. The hypothesis that one side is the transcendental lattice of an untwisted K3 surface is what makes Nikulin's uniqueness theorem applicable.

*Proof.* Put $\varrho=\rho(\Sigma)\ge1$ and let $T$ denote the abstract lattice underlying $T(\Sigma)$. It is even of signature $(2,20-\varrho)$ and rank $22-\varrho$.

*Step 1 (the discriminant length).* $T(\Sigma)$ and $\mathrm{NS}(\Sigma)$ are mutually orthogonal primitive sublattices of the unimodular lattice $H^2(\Sigma,\mathbf Z)$, so $A_{T(\Sigma)}\simeq A_{\mathrm{NS}(\Sigma)}$ [Nik79, Prop. 1.6.1] and
$$\ell(A_T)=\ell(A_{\mathrm{NS}(\Sigma)})\le\operatorname{rk}\mathrm{NS}(\Sigma)=\varrho .$$
The discriminant group is an isometry invariant, so the same bound holds for $T(S,\alpha)$, which is isometric to $T(\Sigma)$ via $\phi$. This bound is *not* derived from $T(S)$. Since $T(S,\alpha)$ has index $2$ in $T(S)$, one has $|A_{T(S,\alpha)}|=4|A_{T(S)}|$, and the length of $A_{T(S,\alpha)}$ cannot in general be read off from $\mathrm{NS}(S)$. It is read off from $\mathrm{NS}(\Sigma)$ through $\phi$. In the situation of Theorem 5.1 one has $\ell(A_T)=\ell(A_{\mathsf A(V_4)})=\ell(A_W)\le\operatorname{rk}W=\rho-2=\varrho$. `verify.py` checks this on the certificates of Example 5.5, together with $|A_T|=4|\det\mathrm{NS}(S_j)|$.

*Step 2 (two embeddings and Nikulin's uniqueness).* Consider the embeddings of $T$ into $\widetilde\Lambda=U^4\oplus E_8(-1)^2$ (even unimodular, signature $(4,20)$)
$$e_1\colon T\xrightarrow{\ \phi^{-1}\ }T(S,\alpha)\subset\widetilde H(S,B,\mathbf Z),\qquad e_2\colon T=T(\Sigma)\subset H^2(\Sigma,\mathbf Z)\subset\widetilde H(\Sigma,\mathbf Z).$$
Both are primitive. Indeed, in each case the image is the orthogonal complement of the $(1,1)$-part of the integral Mukai lattice, and orthogonal complements are primitive. By [Nik79, Thm. 1.14.4], a primitive embedding of an even lattice of signature $(t_+,t_-)$ into an even unimodular lattice of signature $(l_+,l_-)$ is unique up to isometries of the latter as soon as $l_+>t_+$, $l_->t_-$ and $(l_++l_-)-(t_++t_-)\ge\ell(A_T)+2$. Here $4>2$, $20>20-\varrho$ and $24-(22-\varrho)=\varrho+2\ge\ell(A_T)+2$ by Step 1. Fixing isometries $\widetilde H(S,B,\mathbf Z)\simeq\widetilde\Lambda\simeq\widetilde H(\Sigma,\mathbf Z)$, we obtain an isometry $g\colon\widetilde H(S,B,\mathbf Z)\to\widetilde H(\Sigma,\mathbf Z)$ with $g\circ e_1=e_2$, i.e. $g|_{T(S,\alpha)}=\phi$.

*Step 3 ($g$ is a Hodge isometry).* On both sides the $(2,0)$-part is a line in the complexified transcendental lattice, and $\phi$ maps one line to the other because it is a Hodge isometry. The orthogonal complements of $T(S,\alpha)$ and $T(\Sigma)$ are of type $(1,1)$, and $g$ maps one complement onto the other. So $g$ respects the Hodge decompositions.

*Step 4 (orientation).* The map $\iota\colon(r,c,s)\mapsto(-r,c,-s)$ on $\widetilde H(\Sigma,\mathbf Z)=H^0\oplus H^2\oplus H^4$ preserves the Mukai pairing and fixes $H^{2,0}(\Sigma)$, so it is a Hodge isometry. A positive four-space is spanned by $\mathrm{Re}\,\sigma$, $\mathrm{Im}\,\sigma$, an ample class $\omega$ and $(1,0,-1)$. The map $\iota$ fixes the first three and negates the last, so it reverses orientation. Since $\iota$ is the identity on $H^2(\Sigma,\mathbf Z)\supset T(\Sigma)$, replacing $g$ by $\iota\circ g$ if necessary gives an orientation-preserving Hodge isometry that still restricts to $\phi$.

Finally, [HS06, Thm. 0.1] gives $D^b(S,\alpha)\simeq D^b(\Sigma)$. The same route is used in [JMMo26, Thm. 3.11]. $\square$

### 2.4 The integral Hodge-atom input

**Input 2.6** ([Gué26b, Thm. 27, proved via Prop. 26]; rational version [BGMP26, Thm. 1, Cor. 18]). If a smooth Verra fourfold $V_4$ is rational, there is a projective K3 surface $\Sigma$ and a Hodge isometry $T(V_4)\simeq T(\Sigma)(-1)$.

*Comments.* (1) In [Gué26b] the conclusion of Thm. 27 is written as an isometry between "$H^4(X,\mathbf Z)_{\rm van}$" and $H^2(\Sigma,\mathbf Z)(-1)$. Its proof deduces the statement for the transcendental lattice from Prop. 26 ($T^+_X\cap E\simeq T^+_\Sigma(-1)$ for the atom $E$ containing $T_X$), and the proof of [Gué26b, Cor. 28] uses exactly the form above. For Verra fourfolds $H^{\rm odd}=0$ and $H^0,H^2,H^6,H^8$ are algebraic, so Guéré's $T^+_X$ is $T(V_4)$. By [BGMP26, Cor. 18] the classes of $H^4_{\rm prim}$ lie in a single atom, so $T^+_X\cap E=T(V_4)$. (2) [Sin26, Prop. 3.13] uses the same input for cubic fourfolds. (3) Input 2.6 rests on preprints that we have not checked line by line. Every statement below that uses it says so.

---

## 3. Which overlattice belongs to which projection

**Lemma 3.1.** For $j=1,2$, $\Phi_{j,\mathbf Q}^{-1}(H_j^\perp)=M_j=\Lambda_0+\mathbf Z\lambda_j$ with $[\lambda_j]=\gamma(h_j^2/2)$ (notation of Corollary 2.3).

*Proof.* Take $j=1$. Write $H^2(F_1,\mathbf Z)\to\mathbf Z$ for the degree on a fibre of $\pi_1$. By the Leray spectral sequence ($H^1=H^3=0$ on $S_1$) its kernel is $\pi_1^*H^2(S_1,\mathbf Z)$.

*Step 1: the fibre degree of $\psi_1(x)$ equals $x\cdot h_1^2$.* A fibre $f$ of $\pi_1$ is a ruling of a fibre quadric $Q_t=p_1^{-1}(t)$. By the projection formula, $\deg\psi_1(x)|_f=x\cdot\mathrm{pr}_{V*}\mathrm{pr}_F^*[f]$. The lines of one ruling sweep $Q_t$ exactly once, and $[Q_t]=h_1^2$.

*Step 2: $\psi_1(h_1^2)=0$.* $\mathrm{pr}_V^*h_1^2$ is represented by the lines lying over a fixed $t$. They form a one-dimensional family, so the pushforward to $F_1$ of this $2$-dimensional cycle vanishes.

Now let $\ell=h_1^2/2+\lambda_1\in L$. By Step 1, $\psi_1(\ell)$ has fibre degree $\ell\cdot h_1^2=0$, so $\psi_1(\ell)=\pi_1^*y$ with $y\in H^2(S_1,\mathbf Z)$. By Step 2 and $\mathbf Q$-linearity, $\Phi_{1,\mathbf Q}(\lambda_1)=y$. Since $\Phi_1(\Lambda_0)\subset H_1^\perp$, we have $y\in H^\perp_{1,\mathbf Q}\cap H^2(S_1,\mathbf Z)=H_1^\perp$. Hence $\Phi_{1,\mathbf Q}(M_1)\subset H_1^\perp$. Both $M_1/\Lambda_0$ and $H_1^\perp/\Phi_1(\Lambda_0)$ have order $2$ (Input 2.4(ii)), so equality holds. $\square$

**Remark 3.2 (consistency checks).**

(1) Step 1 shows directly that an algebraic class $k$ with $k\cdot h_1^2$ odd produces a class in $\mathrm{NS}(F_1)$ of odd fibre degree. Hence $F_1=\mathbf P(E)$ and $\alpha_1=0$, in agreement with Theorem 4.1(a).

(2) Sammarco [Sam26, Cor. 3.4, Prop. 4.5] constructs Verra fourfolds with $\mathsf A(V_4)=\langle h_1^2,h_1h_2,h_2^2,[R]\rangle$, where $[R]\cdot(h_1^2,h_1h_2,h_2^2)=(2,3,1)$ and $[R]^2=11$, and shows that the second projection has a rational section. Theorem 4.1 predicts that $\alpha_2=0$, that $\alpha_1\neq0$, that $S_1$ is of type I and that $S_2$ is of type II. This is consistent with [Sam26, Rem. 4.6] and [JMM26, Lemma 5.6(b)].

(3) Let $\ell\subset\mathbf P^2$ be a line with $\varphi_1^{-1}(\ell)=D+D'$ split ($D\cdot H_1=1$). Choose a section of $F_1|_D$. The lines it parametrises sweep a ruled surface $R_D\subset V_4$ with $R_D\cdot h_1^2=0$ and $R_D\cdot h_1h_2=D\cdot H_1=1$. This is the class predicted by Theorem 4.1(b).

**Remark 3.3.** Without Lemma 3.1 one still knows that $\Phi_j^{-1}(H_j^\perp)$ is one of $M_1,M_2$, because it is an even overlattice of index $2$ and Corollary 2.3 applies. A symmetric Verra fourfold, with the involution exchanging the factors, together with continuity over the connected parameter space, shows that the two projections correspond to *different* $M$'s. All results below that are symmetric in $j$ (Corollary 4.3 and Theorems 5.1, 5.4, 6.1 and 7.3) therefore do not depend on Lemma 3.1.

---

## 4. The parity criterion

For $k\in\mathsf A(V_4)$ put $\mathrm{par}(k)=(k\cdot h_1^2,\ k\cdot h_1h_2,\ k\cdot h_2^2)\bmod 2\in\mathbf F_2^3$. Let $G(V_4)\subset\mathbf F_2^3$ be the image of $\mathrm{par}$, which is a subgroup.

**Theorem 4.1.** Let $V_4$ be a Verra fourfold.

(a) $\alpha_1$ is trivial $\iff$ some $k\in\mathsf A(V_4)$ has $k\cdot h_1^2$ odd.

(b) $(S_1,H_1)$ is of type I $\iff$ some $k\in\mathsf A(V_4)$ has $k\cdot h_1^2$ even and $k\cdot h_1h_2$ odd.

The same holds for $j=2$ with $h_2^2$ in place of $h_1^2$.

*Proof.* Write $K=\mathsf A(V_4)$ and $T=T(V_4)\subset\Lambda_0$. Both are primitive and $K=T^\perp\cap L$. For $k\in K$ let $k_A\in A^\vee$ be its orthogonal projection to $A_{\mathbf Q}$. In the dual basis,
$$k_A=\tfrac{k\cdot h_2^2}{2}h_1^2+\tfrac{k\cdot h_1h_2}{2}h_1h_2+\tfrac{k\cdot h_1^2}{2}h_2^2,$$
so the class $[k_A]\in A_A$ records $\mathrm{par}(k)$. For $a=h_1^2/2$ we have $b_A([k_A],a)=\tfrac{k\cdot h_1^2}{2}\bmod 1$.

(a) By Input 2.4, $\Phi_1(T)=T(S_1,\alpha_1)$, which has index $1$ or $2$ in the primitive lattice $T(S_1)\subset H_1^\perp$, with index $2$ exactly when $\alpha_1\ne0$. By Lemma 3.1, $\alpha_1\neq0$ if and only if $T$ is not primitive in $M_1$, i.e. if and only if there is $t\in T$ with $t/2\in M_1\setminus\Lambda_0=\lambda_1+\Lambda_0$.

Suppose such a $t$ exists. Then $\ell=h_1^2/2+t/2\in L$, since $h_1^2/2+\lambda_1\in L$. For $k\in K$ we get $k\cdot\ell=\tfrac12k\cdot h_1^2\in\mathbf Z$. So every $k\cdot h_1^2$ is even.

Conversely, suppose every $k\cdot h_1^2$ is even. Then $k\mapsto\tfrac12k\cdot h_1^2$ is an element of $K^\vee$. Since $L$ is unimodular and $K$ is primitive, $L\to K^\vee$ is onto, so there is $\ell\in L$ with $\ell\cdot k=\tfrac12 k\cdot h_1^2$ for all $k\in K$. Put $\tau=\ell-h_1^2/2$. Then $\tau\in T_{\mathbf Q}$, $\tau$ pairs integrally with $\Lambda_0$, and $h_1^2/2+\tau\in L$, so $[\tau]=\varepsilon_1\ne0$. Hence $t=2\tau\in L\cap T_{\mathbf Q}=T$ and $t/2\in M_1\setminus\Lambda_0$.

(b) Write $H^2(S_1,\mathbf Z)=H_1^\perp\oplus\mathbf ZH_1+\mathbf Z(\delta+H_1/2)$ with $[\delta]$ the generator of $A_{H_1^\perp}\simeq\mathbf Z/2$. A class $D=y+\tfrac m2H_1$ with $y\in(H_1^\perp)^\vee$ satisfies $D\cdot H_1=m$, which is odd if and only if $y\notin H_1^\perp$. Also $D\in\mathrm{NS}(S_1)$ if and only if $y\perp T(S_1)$. Transport this by the anti-isometry $\Phi_{1,\mathbf Q}$, which carries $M_1$ to $H_1^\perp$ and $M_1^\vee$ to $(H_1^\perp)^\vee$. We get: type I $\iff$ there is $\mu\in M_1^\vee\setminus M_1$ with $\mu\perp T$.

Now $M_1^\vee=\{\mu\in\Lambda_0^\vee:b([\mu],\varepsilon_1)=0\}$. Moreover,
$$\{[\mu]:\mu\in\Lambda_0^\vee\cap T^\perp_{\mathbf Q}\}=\gamma\big(\{[k_A]:k\in K\}\big).$$
Indeed, for $k\in K$ the element $\mu=k-k_A$ lies in $\Lambda_0^\vee\cap T^\perp$ and has $[\mu]=\gamma[k_A]$. Conversely, $a+\mu\in L\cap T^\perp=K$ for a lift $a$ of $\gamma^{-1}[\mu]$. Since $\gamma$ preserves orthogonality, type I holds if and only if some $[k_A]$ lies in $a^\perp\setminus\{0,a\}$ with $a=h_1^2/2$. That is: $k\cdot h_1^2$ is even, and $\mathrm{par}(k)$ is neither $(0,0,0)$ nor $(0,0,1)$. For $k\cdot h_1^2$ even this means exactly that $k\cdot h_1h_2$ is odd. $\square$

**Remark 4.2.** The relevant information is the subgroup $G=G(V_4)\subset\mathbf F_2^3$. For instance:

- $(0,1,0)\in G$ forces both surfaces to be of type I;
- $(1,1,0)\in G$ gives $S_2$ of type I and $\alpha_1=0$;
- if $G=\langle(1,1,0)\rangle$, then $S_1$ is of type II with $\alpha_1=0$ and $S_2$ is of type I with $\alpha_2\neq0$.

This recovers the dichotomy of [JMM26, Lemma 5.6] in Picard rank $2$, and extends it to all Picard ranks.

**Corollary 4.3 (the type II locus).** The following are equivalent:

1. both $(S_j,H_j)$ are of type II and both $\alpha_j$ are non-trivial;
2. $G(V_4)=0$;
3. $\mathsf A(V_4)=A\oplus N$ with $N=\mathsf A(V_4)\cap\Lambda_0$.

In this case:

- (i) $\mathrm{NS}(S_j)=\mathbf ZH_j\oplus\Phi_j(N)\simeq\langle2\rangle\oplus N(-1)$;
- (ii) $N$ is a positive definite even lattice with no vectors of square $2$;
- (iii) $q^\flat_{\mathsf A(V_4)}\simeq q_A\oplus(-q_N)$.

*Proof.* (1)$\Rightarrow$(2): by Theorem 4.1(a), every $k\cdot h_1^2$ and $k\cdot h_2^2$ is even, and then 4.1(b) forces $k\cdot h_1h_2$ even. (2)$\Rightarrow$(1) is 4.1. (2)$\Leftrightarrow$(3): $G=0$ means $k_A\in A$ for all $k$, so $k=k_A+(k-k_A)$ with $k-k_A\in\mathsf A(V_4)\cap\Lambda_0$.

(i) $\Phi_j(N)\subset\mathrm{NS}(S_j)\cap H_j^\perp$. Since $G=0$ we have $N_{\mathbf Q}\cap\Lambda_0^\vee=N$, so $N_{\mathbf Q}\cap M_j^\vee=N$. Hence no element $y+H_j/2$ with $y\in\delta+H_j^\perp$ is orthogonal to $T(S_j)$, and no element of $M_j\setminus\Lambda_0$ is algebraic. The discriminants agree: $|\mathrm{disc}\,\mathrm{NS}(S_j)|=|\mathrm{disc}\,T(S_j)|=\tfrac14|\mathrm{disc}\,T(V_4)|=\tfrac14\cdot 8\det N=2\det N$.

(ii) $N\subset H^{2,2}_{\rm prim}$, where the form is positive definite, and $\Lambda_0$ is even. A vector $n\in N$ with $n^2=2$ would give $\Phi_j(n)\in\mathrm{NS}(S_j)$ with $\Phi_j(n)^2=-2$ and $\Phi_j(n)\cdot H_j=0$. Then $\pm\Phi_j(n)$ is effective, contracted by $\varphi_j$, and $C_j$ is singular.

(iii) Lemma 2.2 and the table after it. $\square$

---

## 5. A Hassett-type criterion

**Theorem 5.1.** Let $V_4$ be a Verra fourfold with $\rho=\operatorname{rk}\mathsf A(V_4)$. The following are equivalent:

1. $\mathcal A_{V_4}\simeq D^b(\Sigma)$ for some K3 surface $\Sigma$;
2. $T(V_4)(-1)$ embeds primitively into $\Lambda_{K3}$;
3. there is an even lattice $W$ of signature $(1,\rho-3)$ with $(A_W,q_W)\simeq(A_{\mathsf A(V_4)},q^\flat)$.

If they hold, $\Sigma$ can be chosen projective with $\mathrm{NS}(\Sigma)\simeq W$.

*Proof.* (1)$\Rightarrow$(2): the equivalence $D^b(S_1,\alpha_1)\simeq D^b(\Sigma)$ induces a Hodge isometry of Mukai lattices, hence $T(S_1,\alpha_1)\simeq T(\Sigma)$. By Input 2.4 this gives $T(V_4)(-1)\simeq T(\Sigma)\subset H^2(\Sigma,\mathbf Z)\simeq\Lambda_{K3}$ primitively.

(2)$\Rightarrow$(1): let $\iota$ be the embedding. Then $\iota(H^{3,1}(V_4))$ is a line $\mathbf C\sigma$ with $\sigma^2=0$ and $\sigma\bar\sigma>0$ (the form is negative on $H^{3,1}\oplus H^{1,3}$ and we twisted by $-1$). By surjectivity of the period map for K3 surfaces there is a marked K3 surface $\Sigma$ with this period. The orthogonal complement $\iota(T)^\perp$ has signature $(1,\rho-3)$ and consists of $(1,1)$-classes, so $\Sigma$ is projective. Moreover $T(\Sigma)=\iota(T(V_4))$, because $T(V_4)$ is the smallest primitive sublattice whose complexification contains $H^{3,1}$ (as $\mathsf A(V_4)$ is non-degenerate). Hence $T(S_1,\alpha_1)\simeq T(V_4)(-1)\simeq T(\Sigma)$ by Input 2.4. Here $\rho(\Sigma)=22-(24-\rho)=\rho-2$, and Step 1 of the proof of Lemma 2.5 gives $\ell(A_{T(\Sigma)})\le\rho-2$. So Lemma 2.5 applies, and $\mathcal A_{V_4}\simeq D^b(S_1,\alpha_1)\simeq D^b(\Sigma)$.

(2)$\Leftrightarrow$(3): by [Nik79, Prop. 1.15.1], a primitive embedding of the even lattice $T(V_4)(-1)$, of signature $(2,22-\rho)$ and rank $24-\rho$, into the even unimodular lattice $\Lambda_{K3}$ with orthogonal complement $W$ exists if and only if there is an even $W$ of signature $(1,\rho-3)$ with $q_W\simeq-q_{T(V_4)(-1)}=q_{T(V_4)}$. Lemma 2.2 identifies $q_{T(V_4)}$ with $q^\flat$. $\square$

**Remark 5.2.** Condition (3) depends only on the isometry class of $\mathsf A(V_4)$ together with the marked element $h_1h_2$. Its existence part can be decided with Nikulin's theorem [Nik79, Thm. 1.10.1]. Condition (1) is independent of $j$, and so is the transcendental lattice $T(V_4)$, while the K3 surfaces $S_1,S_2$ need not be isomorphic.

**Remark 5.3.** Since $T(V_4)\simeq T(S_j,\alpha_j)(-1)$, the Mukai lattice $\widetilde H^{1,1}(S_j,\alpha_j,\mathbf Z)$ has signature $(2,\rho-2)$ and discriminant form $q^\flat$. As for cubic fourfolds [Huy17, AT14], condition (1) is equivalent to $U\subset\widetilde H^{1,1}(S_j,\alpha_j,\mathbf Z)$. We do not use this.

**Theorem 5.4 (the type II locus).** Let $\mathsf A(V_4)=A\oplus N$ with $r=\operatorname{rk}N$. Then
$$\mathcal A_{V_4}\simeq D^b(\Sigma)\ \text{for a K3 surface }\Sigma\iff \ell_2(A_N)\le r-2 .$$
In particular this never holds for $r\le1$. For $r=2$ it holds if and only if $\det N$ is odd.

*Proof.* By Corollary 4.3(iii) and Theorem 5.1, we must decide whether an even lattice $W$ of signature $(1,r)$ exists with $q_W\simeq q:=q_A\oplus(-q_N)$, where $A_q\simeq(\mathbf Z/2)^3\oplus A_N$. We apply [Nik79, Thm. 1.10.1]. Its four conditions are:

1. *Signature.* $\mathrm{sign}\,q\equiv\mathrm{sign}\,T(V_4)=(19-r)-2\equiv 1-r\pmod 8$, by Milgram's formula applied to $T(V_4)$. So this condition always holds.
2. *Length.* $r+1\ge\ell(A_q)$. Here $\ell_2(A_q)=3+\ell_2(A_N)$ and, for odd $p$, $\ell_p(A_q)=\ell_p(A_N)\le r$. So this is equivalent to $\ell_2(A_N)\le r-2$.
3. *Odd primes.* This condition only applies when $r+1=\ell_p(A_q)$ for an odd $p$, which is impossible.
4. *The prime 2.* This condition only applies when $r+1=\ell_2(A_q)$ and $q_2$ does not split off a form $q^{(2)}_\theta(2)$ on $\mathbf Z/2$. But $q_A\simeq\langle\tfrac12\rangle\oplus u$ (from $A\simeq\langle2\rangle\oplus U(2)$) does split off $\langle \tfrac12\rangle$, so the condition does not apply.

Hence $W$ exists if and only if $\ell_2(A_N)\le r-2$. For $r=2$, this means $\ell_2(A_N)=0$, i.e. $\det N$ is odd. $\square$

**Example 5.5.** The rank-two root-free lattices $N$ with odd determinant start with
$$N=\begin{pmatrix}4&1\\1&4\end{pmatrix},\ \det 15,\qquad \begin{pmatrix}4&1\\1&6\end{pmatrix},\ \det 23,\qquad \begin{pmatrix}6&3\\3&6\end{pmatrix},\ \det 27,\ \dots$$
For these, explicit lattices $W$ with $q_W\simeq q_A\oplus(-q_N)$ are
$$\begin{pmatrix}2&0&4\\0&-4&-2\\4&-2&-8\end{pmatrix},\qquad U(2)\oplus\langle-46\rangle,\qquad \begin{pmatrix}0&0&6\\0&-6&0\\6&0&-4\end{pmatrix},$$
all checked in `verify.py`. A Verra fourfold with $\mathsf A(V_4)=A\oplus N$ for such an $N$ would have $\mathcal A_{V_4}\simeq D^b(\Sigma)$ with $\mathrm{NS}(\Sigma)\simeq W$. Here both $\alpha_j\neq0$ are of Verra type on type II surfaces with $\mathrm{NS}(S_j)\simeq\langle2\rangle\oplus N(-1)$, so neither the K3-29 route nor the route through cubics containing a plane is available.

---

## 6. Rationality implies an untwisted K3 category

**Theorem 6.1.** Assume Input 2.6. If a Verra fourfold $V_4$ is rational, then $\mathcal A_{V_4}\simeq D^b(\Sigma)$ for a projective K3 surface $\Sigma$.

*Proof.* By Input 2.6, $T(V_4)\simeq T(\Sigma)(-1)$, so $T(V_4)(-1)\simeq T(\Sigma)$ embeds primitively into $H^2(\Sigma,\mathbf Z)\simeq\Lambda_{K3}$. Now apply Theorem 5.1 ((2)$\Rightarrow$(1)). Directly: $T(S_1,\alpha_1)\simeq T(V_4)(-1)\simeq T(\Sigma)$ by Input 2.4, and Lemma 2.5 applies. $\square$

**Remark 6.2.** Theorem 6.1 does not depend on the types of $S_1,S_2$. In particular it gives the "rational $\Rightarrow$ untwisted" half of Conjecture K on the type II locus, which [JMMo26, Rem. 5.4] leaves open. It also gives an alternative proof of the irrationality half of [JMMo26, Thm. 5.1] in the odd case, without passing through cubic fourfolds. That half still rests on Guéré's work, as Singh's proof does.

---

## 7. Consequences

**Corollary 7.1.** Assume Input 2.6. Let $V_4$ be in the type II locus, $\mathsf A(V_4)=A\oplus N$, with $\ell_2(A_N)>\operatorname{rk}N-2$. Then $V_4$ is irrational, $\mathcal A_{V_4}\not\simeq D^b(\Sigma)$ for every K3 surface $\Sigma$, and Conjecture K holds for $V_4$. This applies to every $V_4$ with $\rho\le4$ in the type II locus, and to every $V_4$ with $\rho=5$ and $\det N$ even.

*Proof.* By Theorem 5.4, $\mathcal A_{V_4}\not\simeq D^b(\Sigma)$. By Theorem 6.1, $V_4$ is not rational. $\square$

The case $N=0$ is the irrationality of the very general Verra fourfold ([Fay26]; [Gué26b, Cor. 28], whose argument uses that $(\mathbf Z/2)^3$ is not cyclic).

**Corollary 7.2.** Assume Input 2.6 together with [JMMo26, Thm. 5.1] (which uses [Sin26]).

(a) Conjecture K holds for every Verra fourfold with $\rho\le4$.

(b) Conjecture K holds for all Verra fourfolds if and only if every Verra fourfold with $\mathsf A(V_4)=A\oplus N$ and $\ell_2(A_N)\le\operatorname{rk}N-2$ is rational. Such fourfolds have $\rho\ge5$, and in rank $5$ these are exactly the $N$ of odd determinant without vectors of square $2$.

*Proof.* If $G(V_4)\ne0$, then by Corollary 4.3 either some $\alpha_j=0$, in which case $V_4$ is rational (a quadric surface bundle with trivial Clifford invariant has a rational generic fibre) and $\mathcal A_{V_4}\simeq D^b(S_j)$, or some $S_j$ is of type I with $\alpha_j\neq0$, which is [JMMo26, Thm. 5.1]. If $G(V_4)=0$, apply Corollary 7.1 and Theorem 6.1. In the residual case Theorem 5.4 gives $\mathcal A_{V_4}\simeq D^b(\Sigma)$, so Conjecture K for such $V_4$ is exactly their rationality. For (a), note that $\rho\le4$ with $G=0$ means $r\le1$. $\square$

### 7.1 Rank four: a complete list

Let $\rho=4$ and $\mathsf A(V_4)=A+\mathbf Zx$. Replacing $x$ by $\pm x+a$ with $a\in A$ changes $\mathrm{par}(x)$ only by elements of $\mathrm{par}(A)=0$. So $g:=\mathrm{par}(x)$ is well defined and $G=\{0,g\}$. Put $\delta=-\det\mathsf A(V_4)>0$. If $x\cdot(h_1^2,h_1h_2,h_2^2)=(\alpha,\beta,\gamma)$ and $x^2=n$, then
$$\delta=8n-8\alpha\gamma-4\beta^2,\qquad n\equiv\beta\pmod2\ \text{(Lemma 2.1(a))}.$$

**Theorem 7.3.** Assume Input 2.6 and [JMMo26, Thm. 5.1]. For $\rho=4$ the invariants behave as in the following table, and $V_4$ is rational $\iff$ $\mathcal A_{V_4}\simeq D^b(\Sigma)$ for a K3 surface $\Sigma$ $\iff$ the last column is "yes".

| $g$ (up to $h_1\leftrightarrow h_2$) | $\delta \bmod 16$ | $\alpha_1$ | $\alpha_2$ | type $S_1$ | type $S_2$ | rational / untwisted K3 |
|---|---|---|---|---|---|---|
| $(0,0,0)$ | $0$ | $\ne0$ | $\ne0$ | II | II | **no** |
| $(1,0,0)$ | $0$ | $0$ | $\ne0$ | II | II | yes |
| $(0,1,0)$ | $4$ | $\ne0$ | $\ne0$ | I | I | yes $\iff \delta\equiv4\ (32)$ |
| $(1,1,0)$ | $4$ | $0$ | $\ne0$ | II | I | yes |
| $(1,0,1)$ | $8$ | $0$ | $0$ | II | II | yes |
| $(1,1,1)$ | $12$ | $0$ | $0$ | II | II | yes |

In the case $g=(0,1,0)$ one has $\mathrm{NS}(S_1)\simeq\mathrm{NS}(S_2)\simeq\begin{psmallmatrix}2&1\\1&-2d\end{psmallmatrix}$ with $\delta=4(4d+1)$, which is [JMM26, Lemma 5.6(a)]. There $V_4$ is rational if and only if $d$ is even. Smoothness of $C_j$ forces $d\ge1$.

*Proof.* The $\alpha$ and type columns follow from Theorem 4.1, and the $\delta$ column from the formula above. If $g\ne(0,0,0),(0,1,0)$, some $\alpha_j=0$, so $V_4$ is rational and untwisted. The case $g=0$ is Corollary 7.1.

Let $g=(0,1,0)$. Normalise $x$ so that $x\cdot h_1^2=x\cdot h_2^2=0$ and $x\cdot h_1h_2=1$. Then $\mathsf A(V_4)=\langle h_1^2,h_2^2\rangle\oplus\langle h_1h_2,x\rangle\simeq U(2)\oplus\begin{psmallmatrix}2&1\\1&n\end{psmallmatrix}$ with $n$ odd. So $A_{\mathsf A(V_4)}\simeq(\mathbf Z/2)^2\oplus\mathbf Z/(2n-1)$, and on the $2$-part $q^\flat(\tfrac{p h_1^2+r h_2^2}{2})=-pr$, which is the hyperbolic form $u$. We need an even $W$ of signature $(1,1)$. Since $\operatorname{rk}W=2=\ell_2$ and $u$ splits off no rank-one form, condition (4) of [Nik79, Thm. 1.10.1] is required:
$$|A_q|=4(2n-1)\equiv\pm\operatorname{disc}K(u)=\mp4\pmod{(\mathbf Z_2^{\times})^2},$$
i.e. $2n-1\equiv\pm1\pmod 8$, i.e. $n\equiv1\pmod 4$, i.e. $\delta=4(2n-1)\equiv4\pmod{32}$. The other conditions hold automatically: the odd part is cyclic, and the signature condition holds by Milgram's formula. Finally, $\mathcal A_{V_4}\simeq D^b(\Sigma)$ iff $V_4$ is rational, by [JMMo26, Thm. 5.1] (or by Theorem 6.1 for "$\Rightarrow$"). Matching with [JMM26]: $|\mathrm{disc}\,\mathrm{NS}(S_j)|=\delta/4=4d+1=2n-1$. $\square$

**Example 7.4 (explicit surfaces).** Let $\ell_1,\ell_2\subset\mathbf P^2$ be lines such that the branch form $f$ restricted to $\ell_1\times\ell_2\simeq\mathbf P^1\times\mathbf P^1$ is the square of a $(1,1)$-form. This is $5$ conditions on $f$ for $4$ parameters of $(\ell_1,\ell_2)$, so it defines an $18$-dimensional family. Then the preimage splits as $R+R'$ with $R+R'=h_1h_2$, and a Chern class computation (in `verify.py`) gives $R^2=3$ and $\mathrm{par}(R)=(0,1,0)$, $\delta=20$ ($d=1$). So **if** $\mathsf A(V_4)=A+\mathbf Z R$ for a member $V_4$ of this family, then $V_4$ is irrational by Theorem 7.3. Similarly, a section obtained from the graph of a quadratic map $\mathbf P^2\to\mathbf P^2$ has $\mathrm{par}=(1,0,0)$ and $\sigma^2=12$. We do *not* prove that the very general member of these families has $\rho=4$, so these are illustrations only.

---

## 8. Computations

The archive contains `latt.py`, a small exact lattice toolkit (Smith normal form, saturation, orthogonal complements, discriminant forms, brute-force isomorphism of finite quadratic forms), and `verify.py`. The script checks the following:

1. $c_1,c_2$ of $V_4$ and the Wu class (Lemma 2.1), the signature $(21,3)$, and $\chi=30$.
2. An explicit model $L_{\rm core}=(A\oplus A_0+\text{glue})\oplus U$ of $L$ with the unimodular summand $E_8^2$ removed. It checks unimodularity, oddness and that $h_1h_2$ is characteristic. It checks primitivity of $A$, $A_{\Lambda_0}\simeq(\mathbf Z/2)^3$, $q_{\Lambda_0}\simeq q_A$, the glue formula of Lemma 2.2, and that exactly two isotropic classes exist, namely $\gamma(h_j^2/2)$.
3. Explicit models of $H^2(S_j,\mathbf Z)$ built from $M_j(-1)\oplus\mathbf ZH_j$, in which $\Phi_j$ is the identity on coordinates.
4. Random algebraic lattices $K\supset A$ of rank $4$ and $5$. For each, it computes $T=K^\perp$, $\mathrm{NS}(S_j)=\Phi_j(T)^\perp$, $\operatorname{div}(H_j)$ and the primitivity of $\Phi_j(T)$. It compares these with Theorem 4.1, and compares $q_T$ with $q^\flat$ (Lemma 2.2).
5. Split lattices $A\oplus\langle2m\rangle$ (Corollary 4.3(i)).
6. The rank-four table, for all $g$ and a range of $n$. For each case it computes $q_T$ and decides existence of an even binary $W$ of signature $(1,1)$ by an exhaustive search over a complete set of representatives (Markov's bound $|a|\le\sqrt{\delta/5}$). This confirms Theorem 7.3 independently of the $2$-adic argument.
7. The certificates of Example 5.5, and the criterion "$\ell_2(q_A\oplus -q_N)\le3\iff\det N$ odd". For the certificates it also checks the hypotheses of Lemma 2.5: $|A_T|=4|\det\mathrm{NS}(S_j)|$, while $\ell(A_T)=\ell(A_W)\le3$, so $24-\operatorname{rk}T\ge\ell(A_T)+2$.
8. The Sammarco lattice of Remark 3.2(2), and the self-intersections in Example 7.4.

The exploratory computations were also cross-checked with the genus-enumeration routines of SageMath (passagemath); `verify.py` does not use them.

---

## 9. Limitations and open problems

1. **Dependence on preprints.** Theorem 6.1, Corollaries 7.1 and 7.2, and the irrationality statements of Theorem 7.3 depend on Input 2.6, i.e. on [Gué26b] (and, for its rational part, on [BGMP26]). These are recent preprints. Corollary 7.2 also uses [JMMo26] and, through it, [Sin26] for the rationality of "odd, admissible" Verra fourfolds. Theorems 4.1, 5.1 and 5.4 depend only on Input 2.4 ([Las89, KKM20, JMM26]) and on classical lattice theory.
2. **Rationality in the residual locus.** We do not know how to prove that a Verra fourfold with $\mathsf A(V_4)=A\oplus N$ and $\ell_2(A_N)\le\operatorname{rk}N-2$ (for example $N=\begin{psmallmatrix}4&1\\1&4\end{psmallmatrix}$) is rational. By Corollary 4.3 and [JMMo26, Rem. 5.4], such a fourfold is birational over $\mathbf P^2$ neither to a K3-29 fourfold nor to a cubic fourfold containing a plane. A construction would have to use a different birational model, for instance one adapted to the K3 surface $\Sigma$ with $\mathrm{NS}(\Sigma)\simeq W$.
3. **Realisability.** We do not determine which lattices occur as $\mathsf A(V_4)$. This would need the image of the period map of Verra fourfolds. If the period map is dominant onto the relevant arithmetic quotient, all but finitely many Heegner divisors are met, but we have not checked this. Several statements are therefore of the form "every Verra fourfold with lattice $X$ is $\dots$", and are vacuous if $X$ does not occur. The case $N=0$ (very general) does occur.
4. **Lemma 3.1** uses the description of the comparison map of [Las89, KKM20] as the cylinder map. It is only needed to attach the conditions to the correct projection (Remark 3.3).
5. **Smoothness of the discriminant sextics** is assumed throughout, as in [JMMo26].
6. **Conjecture 1.6 of [JMMo26]** (generalised Huybrechts) is not addressed.
7. **The computations are not proofs of the all-rank statements.** `verify.py` checks the lattice statements on random instances, finite ranges and explicit certificates. The general statements (Theorems 4.1, 5.1 and 5.4) rest on the proofs in the text, and Lemma 2.5 rests on [Nik79, Thm. 1.14.4] and [HS06].

---

## 10. Search for prior work

We searched arXiv, alphaXiv, the web and GitHub, in December 2026, for combinations of "Verra fourfold", "Kuznetsov component", "rational", "type II", "Brauer class", "Hodge atoms", "special Verra fourfolds", "Noether–Lefschetz" and "associated K3". We read the following:

- [JMMo26];
- [JMM26], Sections 3–9 (Lemmas 5.1, 5.2, 5.6, Thm. 8.3);
- [JM26];
- [KKM20], §3;
- [BGMP26];
- [Fay26];
- [Gué26a] and [Gué26b] (Prop. 25–26, Thm. 27, Cor. 28);
- [BFGMP26];
- [Sin26];
- [Sam26].

Two further works are directly relevant. Galluzzi and van Geemen [GvG26] show that infinitely many divisors of cubic fourfolds containing a plane parametrise cubics birational to Verra fourfolds. They use quadric surface bundles, their associated K3 surfaces and Brauer classes, which is the lattice and Brauer-class context for our Sections 3–4. Staglianò's paper [Sta26], whose second version appeared on 22 December 2026, is concurrent with this work. It studies rational surfaces in Verra fourfolds and their associated K3 surfaces. It therefore bears directly on the realisability and rationality questions of Section 9 (items 2–3), in particular on which lattices $A\oplus N$ in the residual locus of Corollary 7.2(b) occur for rational Verra fourfolds. We could not open its text because of access limits. So we do not use it, make no claim about its content beyond its subject, and claim no precedence over it. None of the sources we read states the parity criterion, the splitting description of the type II locus, the criterion of Theorem 5.4, or the deduction of Theorem 6.1. The closest results are [JMM26, Lemma 5.6], the Picard-rank-$2$ type I case of our Theorem 4.1, and [Gué26b, Cor. 28], the case $N=0$ of Corollary 7.1.

---

## References

- [ADPZ17] K. Ascher, K. Dasaratha, A. Perry, R. Zhou, *Rational points on twisted K3 surfaces and derived equivalences*, in: Brauer groups and obstruction problems, Progr. Math. 320, Birkhäuser, 2017, 13–28.
- [AT14] N. Addington, R. Thomas, *Hodge theory and derived categories of cubic fourfolds*, Duke Math. J. 163 (2014), 1885–1927.
- [BFGMP26] V. Benedetti, A. Fay, J. Guéré, L. Manivel, N. Perrin, *An atomic criterion for irrationality without quantum computations*, arXiv:2607.26718.
- [BGMP26] V. Benedetti, J. Guéré, L. Manivel, N. Perrin, *Quantum cohomology and birational geometry of Verra fourfolds*, arXiv:2605.30450.
- [CKKM19] C. Camere, G. Kapustka, M. Kapustka, G. Mongardi, *Verra fourfolds, twisted sheaves, and the last involution*, Int. Math. Res. Not. IMRN 2019, no. 21, 6661–6710.
- [Fay26] A. Fay, *The very general Verra fourfold is irrational*, arXiv:2604.14850.
- [Gué26a] J. Guéré, *On the irrationality of cubic fourfolds*, arXiv:2603.04518.
- [Gué26b] J. Guéré, *Integral Hodge structures and atoms of fourfolds*, arXiv:2610.40811.
- [Has00] B. Hassett, *Special cubic fourfolds*, Compositio Math. 120 (2000), 1–23.
- [HS05] D. Huybrechts, P. Stellari, *Equivalences of twisted K3 surfaces*, Math. Ann. 332 (2005), 901–936.
- [HS06] D. Huybrechts, P. Stellari, *Proof of Căldăraru's conjecture*, in: Moduli spaces and arithmetic geometry, Adv. Stud. Pure Math. 45 (2006), 31–42.
- [Huy16] D. Huybrechts, *Lectures on K3 surfaces*, Cambridge Univ. Press, 2016.
- [Huy17] D. Huybrechts, *The K3 category of a cubic fourfold*, Compos. Math. 153 (2017), 586–620.
- [JM26] A. Jacovskis, R. Meinsma, *Categorical Torelli theorems for higher Picard rank Fano double covers*, arXiv:2604.12453.
- [JMM26] A. Jacovskis, R. Meinsma, R. Moschetti, *The Verra involution on special cubic fourfolds*, arXiv:2610.32952.
- [JMMo26] A. Jacovskis, R. Meinsma, R. Moschetti, *Rationality of Verra fourfolds via Fano fourfolds of type K3-29*, arXiv:2612.31323.
- [KKM20] G. Kapustka, M. Kapustka, R. Moschetti, *Equivalence of K3 surfaces from Verra threefolds*, Kyoto J. Math. 60 (2020), 1209–1226.
- [KKPY] L. Katzarkov, M. Kontsevich, T. Pantev, T. Y. Yu, *Birational invariants from Hodge structures and quantum multiplication*, arXiv:2508.05105.
- [Kuz08] A. Kuznetsov, *Derived categories of quadric fibrations and intersections of quadrics*, Adv. Math. 218 (2008), 1340–1369.
- [Kuz10] A. Kuznetsov, *Derived categories of cubic fourfolds*, in: Cohomological and geometric approaches to rationality problems, Progr. Math. 282, Birkhäuser, 2010, 219–243.
- [Las89] Y. Laszlo, *Théorème de Torelli générique pour les intersections complètes de trois quadriques de dimension paire*, Invent. Math. 98 (1989), 247–264.
- [MS74] J. Milnor, J. Stasheff, *Characteristic classes*, Ann. of Math. Studies 76, Princeton, 1974.
- [Nik79] V. V. Nikulin, *Integral symmetric bilinear forms and some of their applications*, Math. USSR Izv. 14 (1980), 103–167.
- [Sam26] E. Sammarco, *The geometry of a Verra fourfold through its Pfaffian cubic model*, arXiv:2612.06713.
- [Sin26] S. K. Singh, *Rationality of cubic fourfolds containing a plane*, arXiv:2611.39155.
- [Sta26] G. Staglianò, *Rational surfaces in Verra fourfolds and their associated K3 surfaces*, arXiv:2612.19960 (v2, 22 December 2026).
- [GvG26] F. Galluzzi and B. van Geemen, *Some families of birational cubic and Verra fourfolds*, arXiv:2611.15908.
- [vG05] B. van Geemen, *Some remarks on Brauer groups of K3 surfaces*, Adv. Math. 197 (2005), 222–247.
