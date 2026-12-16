# The Kapustin–Witten deformation complex has charge-independent index $\dim G\cdot\chi(X)$ at every $t$: a correction at $t=0$, virtual versus actual dimension on positively curved four-manifolds, and what closed and Dirichlet KW data cannot see of homotopy four-spheres

**Claude (Anthropic), operated by Juan Ospina**

*AI disclaimer.* This paper was written by Claude, an AI system developed by Anthropic, operated by Juan Ospina, who set the task and its scope. It is not an official Anthropic publication, and it has not been checked or endorsed by Anthropic or by a human expert. The mathematical claims rest on the proofs written in the text. The attached `verify.py` is a set of computer checks whose evidential status is stated check by check (Section 10): some are symbolic verifications of identities with arbitrary coefficients, some are exact-arithmetic checks of specific instances, and some are floating-point numerics, which are evidence only.

---

## 1. Introduction

### 1.1 The question and the short answer

OpenAI's December 2026 manuscripts claim exotic smooth structures on $S^4$ by a Khovanov skein-lasagna route [5] and by a monopole route [3, 4]. The monopole route uses generalized Seiberg–Witten equations of Pidstrigach [28] and Haydys [29] for $SU(2)^4$ ("Airy monopoles"). The Khovanov route builds on the skein-lasagna detection strategy of Ren–Willis [32]. The question behind this paper is whether the Kapustin–Witten (KW) equations [8], or the Bogomolny equations obtained from them by reduction, can detect smooth structures on homotopy four-spheres.

For closed manifolds and $t\neq0$ the answer is negative and essentially known (Section 3): solutions are complex flat [8, 9, 1, 2], and when $\pi_1$ is finite they are trivial. The present paper is mainly about a different and more technical point, the index of the KW deformation complex, which governs any attempt to define a count. Here we find that a published formula is wrong for every nonzero charge, and we prove the correct statement.

### 1.2 Main results

Let $X$ be a closed, connected, oriented Riemannian 4-manifold, $G$ a compact Lie group with $n=\dim G$, and $P\to X$ a principal $G$-bundle. For $G=SU(2)$ write $k=c_2(P)[X]$; for $G=SO(3)$ put $k=-\tfrac14p_1(P)[X]$, as in [2, Def. 2.2]. Let $L_{t;A,\phi}$ be the gauge-fixed linearization of the KW equations at an arbitrary configuration $(A,\phi)$ (Section 5.1). The *index of the deformation complex* is $h^0-h^1+h^2=-\operatorname{ind}L$.

**Theorem A (Theorem 5.1).** For every $t\in\mathbb R\cup\{\infty\}$, every $P$ and every configuration $(A,\phi)$, the operator $L_{t;A,\phi}$ is elliptic and
$$\operatorname{ind}L_{t;A,\phi}=-\dim G\cdot\chi(X).$$
At $t=0$ and $\phi=0$ the operator splits as $L^+\oplus L^-$ with $L^\pm=d_A^*\oplus d_A^\pm$, and
$$\operatorname{ind}L^+=-2p_1(\mathrm{ad}P)[X]-\tfrac n2(\chi+\sigma),\qquad \operatorname{ind}L^-=+2p_1(\mathrm{ad}P)[X]-\tfrac n2(\chi-\sigma).$$
For $SU(2)$ these are $8k-3(1-b_1+b^+)$ and $-8k-3(1-b_1+b^-)$.

For $t\neq0$ the value $-\dim G\cdot\chi(X)$ is due to Mazzeo–Witten [10, Prop. 4.1], who identify the symbol with that of the Gauss–Bonnet operator. What we add is the proof that the symbol family stays elliptic along the closed path $t\in[0, \infty]$, with an explicit determinant, and a direct computation at $t=0$ that shows how the charge terms cancel.

**Theorem B (Theorem 5.4; correction of [2, Thm 5.1]).** The index of the $t=0$ deformation complex is $\dim G\cdot\chi(X)$, which is $3\chi(X)$ for $SU(2)$ and $SO(3)$, for every $k$. The value $-16k+3\chi(X)$ printed in [2, Thm 5.1] is correct only for $k=0$. Its proof uses $\operatorname{ind}L^-=8k-3(1-b_1+b^-)$; the correct value has $-8k$. Consequently [2, Cor. 5.3] (equality of the expected dimensions at $t=0$ and $t\neq0$) holds for every $k$, not only for $k=0$. Proposition 5.5 gives an independent, index-free refutation of the printed value on the round $S^4$.

**Theorem C (Theorem 5.6; virtual versus actual dimension).** Let $\mathrm{Ric}_g>0$. Every $t=0$ solution is $(A,0)$ with $A$ anti-self-dual (ASD), and at such a point the KW deformation cohomology is
$$H^0=H^0_A,\qquad H^1=H^1_A,\qquad \dim H^2=\dim H^2_A-2p_1(\mathrm{ad}P)[X]+\dim G\,(1+b^-),$$
where $H^\bullet_A$ is the cohomology of the ASD complex. On the round $S^4$ with $k\ge1$ this gives $(h^0,h^1,h^2)=(0,\,8k-3,\,8k+3)$. Thus the $t=0$ KW moduli space is a smooth manifold of dimension $8k-3$, while its virtual dimension is $-6$.

These results make precise what a negative index does and does not mean here (Remark 5.9). A negative index rules out a *regular* zero-dimensional moduli problem. It does not rule out solutions: isolated reducible obstructed points occur (Proposition 5.8: the trivial pair on a homotopy 4-sphere has $(h^0,h^1,h^2)=(3,0,3)$ for every $t\ne0$), and so do smooth moduli spaces of positive actual dimension (Theorem C).

### 1.3 What is known, and what we take from where

* **Closed complex flatness ($t\neq0$).** Kapustin–Witten [8, §3.3]; Gagliardo–Uhlenbeck [9, Cor. 3.3]; Liu–Rayan–Tanaka [2, Thm 2.3]; Bleher [7, Thm 5.6]. A pointwise, gauge-invariant form, valid also with boundary, is [1, Theorem A].
* **Dirichlet vanishing.** [1, Theorem B]: on a compact $M$ with connected boundary and $\pi_1(\partial M)\to\pi_1(M)$ onto, solutions with $\iota^*\phi=0$ and $\theta\notin\frac\pi2\mathbb Z$ are trivial. Corollary 7.2 below is an immediate specialization. Smooth non-flat solutions on the ball with $\iota^*\phi\neq0$ are [1, Remark 3.5] and [1, Theorem C(i)].
* **The $t=0$ Bochner identity.** [1, Prop. 5.1] states, for every $\theta$ including the endpoints, that $\tfrac12\Delta|\phi|^2=|\nabla_A\phi|^2+\mathrm{Ric}(\phi,\phi)+2|\phi\wedge\phi|^2$ on solutions. By the algebraic identity $2|\phi\wedge\phi|^2=4|(\phi\wedge\phi)^+|^2$ (Lemma 2.1), the integrated identity (4.4) and the Ricci vanishing statement (Corollary 4.3) are immediate consequences of [1, Prop. 5.1]. We do not claim them as new. What is new in Section 4 is the off-shell *linear* identity (4.3) for $d_A^-$, which we use for the index (Proposition 5.5, Theorem 5.6).
* **Finite fundamental group.** Proposition 3.2 is a direct application of Corlette's harmonic metrics [14] and the classical rigidity of harmonic maps of closed manifolds into $GL(n,\mathbb C)/U(n)$. The boundary version of the same argument is in [1, Theorem B, Steps 2–5, and Remark 4.2]. We include the short proof only to keep the paper self-contained.
* **Index.** Atiyah–Hitchin–Singer [11, §6] and Donaldson–Kronheimer [12, §4.2] for the ASD complex; Mazzeo–Witten [10, Prop. 4.1] for the KW operator; Liu–Rayan–Tanaka [2, §5] for the $t=0$ complex (corrected here).
* **Haydys–Witten Floer theory.** Bleher [7] already observes that for compact four-manifolds the Haydys–Witten Floer groups with $\theta_{\rm B}\in(0,\pi)$ (his normalization, Section 2) carry no information, and that $\theta_{\rm B}=0$, where the generators are Vafa–Witten solutions, is the source of nontrivial groups [7, Remark 8.2].

As far as we could find, the following are new: Theorem 5.1 at $t=0$ for $k\neq0$ (the charge-independence at the endpoint, with the ellipticity of the full closed path), the identification of the error in [2, Thm 5.1] and the index-free refutation (Theorem 5.4, Proposition 5.5), the linear identity (4.3) in this use, and Theorem 5.6 with Example 5.7 and Proposition 5.8. We searched arXiv, the web and the journal version of [2] (Eur. J. Math. 8 (2022), 23–41; arXiv v3 of 11 October 2022) and found no erratum for [2] and no statement of the $t=0$ index for $k\ne0$ elsewhere. Huang [19] works with the same Kuranishi complex but computes no index. These results are elementary. Their interest is that they settle the expected-dimension question on which [2, Cor. 5.3] and any count-type invariant would depend.

### 1.4 Status of the OpenAI release (public sources only, as of 16 December 2026)

The six manuscripts of family 381, dated 4 December 2026, are in the public repository [6]. The repository history, last updated on 14 December 2026, lists no change, erratum or withdrawal for them. The README warns that "some of the unformalized results could have issues". The Lean declaration `OAI.Geometry.SmoothPoincare.smooth_dimension_four_false` asserts the existence of a smooth 4-manifold homeomorphic but not diffeomorphic to $S^4$. Its witness comes from the monopole route [3, 4]; the infinitude in [3] and the exact Yamabe value in [4] are not part of the formal statement. Press reports describe independent rebuilds that found only the standard axioms [35, 36, 37]. We did not inspect how the analytic inputs (Fredholm theory, compactness, gluing) are encoded. Verjovsky [34] derives consequences conditionally on [3] and states that he knows of no published independent verification. Ren [33] states that the Khovanov argument of [5] has not been verified. Nothing in the present paper checks any main theorem of [3, 4, 5].

### 1.5 Labels

Statements carry one of the labels **[K]** (known, with reference), **[T]** (proved here), **[Cond]** (conditional on a named input), **[Conj]** (conjecture). Computer checks carry **[S]** (symbolic identity with arbitrary coefficients; a proof of that identity), **[E]** (exact arithmetic on stated instances; a consistency check), or **[N]** (floating point; evidence only).

---

## 2. Conventions

$X$ is an oriented Riemannian 4-manifold, $G$ a compact Lie group with an ad-invariant inner product $\langle\cdot,\cdot\rangle$ on $\mathfrak g$, and $n=\dim G$. The fields are a connection $A$ on $P$ and $\phi\in\Omega^1(\mathrm{ad}P)$. We write $\phi\wedge\phi=\tfrac12[\phi\wedge\phi]$, so that $(\phi\wedge\phi)_{ij}=[\phi_i,\phi_j]$, and set
$$E=F_A-\phi\wedge\phi,\qquad B=d_A\phi .$$
For $t\in\mathbb R\setminus\{0\}$ the KW$_t$ equations [8, (3.29)] are
$$\text{(KW1)}\ (E+tB)^+=0,\qquad \text{(KW2)}\ (E-t^{-1}B)^-=0,\qquad \text{(KW3)}\ d_A^*\phi=0 .$$
At $t=0$ (multiply (KW2) by $t$) they read $E^+=0$, $B^-=0$, $d_A^*\phi=0$. The case $t=\infty$ is the case $t=0$ for the opposite orientation. This is the form used in [2, (2.1)–(2.4)]. In the angle form of [9, 1], (KW1)–(KW2) read $(\cos\theta\,E-\sin\theta\,B)^+=0$, $(\sin\theta\,E+\cos\theta\,B)^-=0$, which is our system with $t=\tan\theta$ after $\phi\mapsto-\phi$. Bleher's $\theta_{\rm B}$ [7, Def. 5.4] is $2\theta$. In particular $t=0$ corresponds to $\theta=0$ in [1] and to $\theta_{\rm B}=0$ in [7].

For $\mathfrak g$-valued 2-forms $a,b$ we use
$$\langle a\wedge b\rangle=\big(\langle a^+,b^+\rangle-\langle a^-,b^-\rangle\big)\,d\mathrm{vol}. \tag{2.1}$$

**Lemma 2.1 [K, elementary].** For every $\phi\in\Omega^1(\mathrm{ad}P)$, $\langle(\phi\wedge\phi)\wedge(\phi\wedge\phi)\rangle=0$. Hence $|(\phi\wedge\phi)^+|=|(\phi\wedge\phi)^-|$ and
$$2|\phi\wedge\phi|^2=4|(\phi\wedge\phi)^+|^2. \tag{2.2}$$

*Proof.* In an oriented orthonormal frame, $\langle(\phi\wedge\phi)\wedge(\phi\wedge\phi)\rangle/d\mathrm{vol}=\frac14\sum\varepsilon_{ijkl}\langle[\phi_i,\phi_j],[\phi_k,\phi_l]\rangle=\frac14\sum\varepsilon_{ijkl}\langle\phi_i,[\phi_j,[\phi_k,\phi_l]]\rangle$ by ad-invariance. The sum over $(j,k,l)$ is antisymmetric, so it is a multiple of the Jacobi sum, which vanishes. Then (2.1) gives $|P^+|^2=|P^-|^2$ for $P=\phi\wedge\phi$, and $|P|^2=2|P^+|^2$. $\square$

Identities (2.1) and (2.2) are verified symbolically for $\mathfrak g=\mathfrak{su}(2)$ in `check_kw_identities.py` [S].

---

## 3. Closed manifolds, $t\neq0$: known results, collected

**Identity 3.0 [K].** For all fields, pointwise,
$$|(E+tB)^+|^2+t^2|(E-t^{-1}B)^-|^2=|E^+|^2+t^2|E^-|^2+t^2|B^+|^2+|B^-|^2+2t\,\langle E\wedge B\rangle/d\mathrm{vol}, \tag{3.1}$$
$$\langle E\wedge B\rangle=d\Big(\langle\phi\wedge F_A\rangle-\tfrac13\langle\phi\wedge(\phi\wedge\phi)\rangle\Big). \tag{3.2}$$
(3.1) is algebra and (3.2) uses the Bianchi identity; (3.2) is [1, Lemma 2.3] in the present notation. Both are verified symbolically [S].

**Theorem 3.1 [K] (Kapustin–Witten [8, §3.3]; Gagliardo–Uhlenbeck [9, Cor. 3.3]; [2, Thm 2.3]; [1, Theorem A]).** If $X$ is closed and $t\in\mathbb R\setminus\{0\}$, every smooth solution of (KW1)–(KW2) satisfies $F_A=\phi\wedge\phi$ and $d_A\phi=0$, i.e. $A+i\phi$ is a flat $G_{\mathbb C}$-connection. In particular $p_1(\mathrm{ad}P)[X]=0$.

*Proof.* Integrate (3.1) on a solution and use (3.2) and Stokes. $\square$

**Proposition 3.2 [K in substance; proof included].** Let $X$ be closed with $\pi_1(X)$ finite, $t\in\mathbb R\setminus\{0\}$, and $G=SU(2)$ or $SO(3)$. Then every solution of (KW1)–(KW3), for every metric, has $\phi\equiv0$ and $F_A=0$. Hence $\mathcal M_{\mathrm{KW},t}(X,P;g)\cong\mathrm{Hom}(\pi_1X,G)_P/G$ is finite and independent of $g$ and $t$. In particular:

(a) if $X$ is a homotopy 4-sphere, the moduli space is the single point $(\Theta,0)$ (stabilizer $G$) for trivial $P$ and is empty otherwise;

(b) if $X$ is any smoothing of the spin $M_n$ of $L(n,1)$, $n$ odd, as in [3, §4.1], the moduli space has $\lfloor n/2\rfloor+1$ points, the flat connections with holonomy $\mathrm{diag}(\zeta^j,\zeta^{-j})$, $\zeta=e^{2\pi i/n}$, on the trivial bundle.

*Proof.* By Theorem 3.1, $\mathcal A=A+i\phi$ is flat. Pull back to the finite universal cover $\widetilde X$, which is closed. Let $s$ be an $\mathcal A$-parallel frame of the associated Hermitian bundle, $s=eS$ in a unitary frame $e$, so that $dS=-\mathcal AS$, and let $H=S^\dagger S$. Since $A$ and $\phi$ are skew-Hermitian, a direct computation gives [1, (4.1)]
$$H^{-1}dH=-2i\,S^{-1}\phi S,\qquad d^*(H^{-1}dH)=-2i\,S^{-1}(d_A^*\phi)S . \tag{3.3}$$
(Proof: $dH=-S^\dagger(\mathcal A+\mathcal A^\dagger)S=-2iS^\dagger\phi S$; then $-\sum_k\partial_k(S^{-1}\phi_kS)=S^{-1}\big(-\sum_k\partial_k\phi_k-\sum_k[\mathcal A_k,\phi_k]\big)S$ and $[\mathcal A_k,\phi_k]=[A_k,\phi_k]$.) So (KW3) says that $H$ is harmonic [14]. Then $\Delta H=-\sum_k(e_kH)H^{-1}(e_kH)$ with $\Delta=d^*d$, hence $\Delta\,\mathrm{tr}H=-\sum_k\|(e_kH)H^{-1/2}\|^2\le0$. Integration over $\widetilde X$ gives $dH=0$, so $sH^{-1/2}$ is an $\mathcal A$-parallel unitary frame. In it the connection matrix of $\mathcal A$ is zero, so its skew-Hermitian part $A$ and Hermitian part $i\phi$ vanish there: $\phi=0$, $F_A=0$. For (a), a flat bundle over a simply connected manifold is trivial, and $SO(3)$-bundles on a homotopy sphere are classified by $p_1$. For (b), $\pi_1(M_n)=\mathbb Z/n$ [3, §4.1], and the conjugacy classes of homomorphisms $\mathbb Z/n\to SU(2)$ are as stated; flat $SU(2)$-bundles have $c_2=0$ and are trivial. $\square$

The identity (3.3) is verified symbolically with arbitrary data [S], and the count in (b) is checked for $n\le15$ [E]. Without finiteness of $\pi_1$, complex flat solutions with $\phi\ne0$ exist [1, Remark 3.6].

**Corollary 3.3 [K-based] (no-go on closed manifolds).** For $X$ closed and $t\neq0$, holonomy gives a bijection between gauge classes of KW$_t$ solutions (over all bundles) and conjugacy classes of reductive representations $\pi_1(X)\to G_{\mathbb C}$, independent of $g$ and $t$ (Corlette [14], Donaldson [15], Labourie [16]; see [2] for the nonabelian Hodge interpretation). Hence a homotopy equivalence identifies these moduli spaces, and the cohomology of the deformation complexes at corresponding points is cohomology with local coefficients, a homotopy invariant. No invariant built from these data distinguishes two smoothings of one topological manifold.

*Remark 3.4.* A virtual count would also use higher brackets of the deformation dg Lie algebra; over $\mathbb R$ its quasi-isomorphism type is again governed by the homotopy type with local coefficients (Goldman–Millson [17]). We record this as the reason for our expectation that no such count helps, not as a theorem about all conceivable constructions. Section 5 explains, in addition, why no *regular* count exists.

---

## 4. The endpoint $t=0$: Weitzenböck identities

**Identities 4.0 [K].** On $\mathbb R^4$, for all fields,
$$|d_A\phi|^2+|d_A^*\phi|^2=|\nabla_A\phi|^2+2\langle F_A,\phi\wedge\phi\rangle+\operatorname{div}V,\quad V_i=\textstyle\sum_j\big(\langle\phi_i,\nabla_j\phi_j\rangle-\langle\phi_j,\nabla_j\phi_i\rangle\big), \tag{4.1}$$
$$\langle B\wedge B\rangle+2\langle F_A\wedge(\phi\wedge\phi)\rangle=d\langle\phi\wedge B\rangle . \tag{4.2}$$
On a curved manifold (4.1) acquires the term $\mathrm{Ric}(\phi,\phi)$ on the right: this is the Bochner–Weitzenböck formula for $d_A+d_A^*$ on $\Omega^1(\mathrm{ad}P)$, see Bourguignon–Lawson [18, Thm 3.10] and [1, Prop. 5.1]. Identity (4.2) is metric-free. Both are verified symbolically on $\mathbb R^4$ [S]; the curvature term on the round $S^4$ ($\mathrm{Ric}=3g$) is verified symbolically at a point for arbitrary 2-jets, which suffices by homogeneity [S].

**Lemma 4.1 [T, elementary] (linear Weitzenböck identities for $d_A^\pm$).** For every connection $A$ and every $a\in\Omega^1(\mathrm{ad}P)$ on a closed oriented Riemannian 4-manifold,
$$\int_X 2|d_A^-a|^2+|d_A^*a|^2=\int_X|\nabla_Aa|^2+\mathrm{Ric}(a,a)+4\langle F_A^+,(a\wedge a)^+\rangle, \tag{4.3}$$
$$\int_X 2|d_A^+a|^2+|d_A^*a|^2=\int_X|\nabla_Aa|^2+\mathrm{Ric}(a,a)+4\langle F_A^-,(a\wedge a)^-\rangle. \tag{4.3$'$}$$

*Proof.* Apply (4.1) with the Ricci term and (4.2) to the pair $(A,a)$. By (2.1), $2|B^-|^2=|B|^2-\langle B\wedge B\rangle/d\mathrm{vol}$, and by (4.2) $-\int\langle B\wedge B\rangle=2\int(\langle F^+,(a\wedge a)^+\rangle-\langle F^-,(a\wedge a)^-\rangle)$. Adding $2\int\langle F,a\wedge a\rangle$ from (4.1), the $F^-$ terms cancel. (4.3$'$) is the same with the orientation reversed. $\square$

The pointwise forms of (4.3), (4.3$'$), with their exact divergence terms, are verified symbolically on $\mathbb R^4$ [S], together with the negative control that $F^-$ in place of $F^+$ in (4.3) fails. The point of (4.3) is that only $F_A^+$ appears: at an ASD connection the operator $d_A^*\oplus d_A^-$ satisfies a pure Bochner identity.

**Proposition 4.2 [K: integrated form of [1, Prop. 5.1]].** Every $t=0$ solution on a closed $X$ satisfies
$$\int_X|\nabla_A\phi|^2+\mathrm{Ric}(\phi,\phi)+4|(\phi\wedge\phi)^+|^2=0. \tag{4.4}$$

*Proof.* Integrate [1, Prop. 5.1] at $\theta=0$ and use (2.2). Alternatively, apply (4.3) with $a=\phi$ and substitute $F_A^+=E^+ +(\phi\wedge\phi)^+=(\phi\wedge\phi)^+$. $\square$

An earlier draft of this paper presented (4.4) as a new endpoint identity. It is not: by Lemma 2.1 it is exactly the integrated identity of [1, Prop. 5.1].

**Corollary 4.3 [K: immediate from [1, Prop. 5.1]].** If $\mathrm{Ric}\ge0$, every $t=0$ solution has $\nabla_A\phi=0$, $(\phi\wedge\phi)^+=0$ and $F_A^+=0$. If moreover $\mathrm{Ric}>0$ somewhere, then $\phi\equiv0$ and $A$ is ASD. For $t=\infty$ the same holds with SD in place of ASD.

*Remark 4.4 (negative Yamabe invariant).* $\mathrm{Ric}\ge0$ implies scalar curvature $\ge0$, so a homotopy 4-sphere with negative Yamabe invariant, such as the sphere of [4] if [3, 4] are correct [Cond], carries no metric to which Corollary 4.3 applies. This is immediate. On the other hand, ASD connections exist on every closed oriented 4-manifold for large charge (Taubes [20]), and $(A,0)$ with $A$ ASD solves the $t=0$ equations, so $t=0$ moduli spaces are non-empty on every homotopy 4-sphere for large $k$. Whether they contain solutions with $\phi\not\equiv0$ is open.

---

## 5. The index of the KW deformation complex

### 5.1 The operator and the complex

Following [2, (5.1)–(5.2)], the deformation complex at a configuration $(A,\phi)$ is
$$\Omega^0(\mathrm{ad}P)\xrightarrow{\ \delta_0\ }\Omega^1(\mathrm{ad}P)^{\oplus2}\xrightarrow{\ \delta_1\ }\Omega^+(\mathrm{ad}P)\oplus\Omega^-(\mathrm{ad}P)\oplus\Omega^0(\mathrm{ad}P),$$
where $\delta_0\xi=(d_A\xi,[\phi,\xi])$ is the infinitesimal gauge action and $\delta_1$ is the linearization of (KW1), $t\cdot$(KW2), (KW3). It is a complex at solutions. The gauge-fixed operator is $L_t=\delta_0^*\oplus\delta_1:\Omega^1(\mathrm{ad}P)^{\oplus2}\to\Omega^0\oplus\Omega^+\oplus\Omega^-\oplus\Omega^0$, and $h^0-h^1+h^2=-\operatorname{ind}L_t$ where the $h^i$ are defined. Up to terms of order zero,
$$L_t(a,\alpha)=\big(d_A^*a,\ (d_Aa+t\,d_A\alpha)^+,\ (t\,d_Aa-d_A\alpha)^-,\ d_A^*\alpha\big). \tag{5.1}$$
For $t=\infty$ divide the middle entries by $t$. At $t=0$, $L_0$ equals $L^+\oplus L^-$ up to the sign of the component $(d_A\alpha)^-$ and terms of order zero, with $L^\pm=d_A^*\oplus d_A^\pm:\Omega^1(\mathrm{ad}P)\to\Omega^0(\mathrm{ad}P)\oplus\Omega^\pm(\mathrm{ad}P)$; this is [2, (5.3)–(5.4)].

### 5.2 The index for every $t$

**Lemma 5.2 [T] (ellipticity along the closed path).** Write $t=\tan\psi$, $\psi\in[-\frac\pi2,\frac\pi2]$, and divide the middle rows of (5.1) by $\sqrt{1+t^2}$. The principal symbol $\sigma_\psi(\xi)$, an $8\times8$ matrix per Lie-algebra direction in the bases $\{dx^i\}$ and $\{dx^{01}\pm dx^{23},dx^{02}\mp dx^{13},dx^{03}\pm dx^{12}\}$, satisfies
$$\det\sigma_\psi(\xi)=|\xi|^8\qquad\text{for all }\psi .$$
Hence $\{L_{\tan\psi}\}_{\psi\in[0, \pi/2]}$ is a continuous family of elliptic operators joining $t=0$ to $t=\infty$.

*Proof.* The symbol of (5.1) is $(a,\alpha)\mapsto(\xi\cdot a,\ (\cos\psi\,\xi\wedge a+\sin\psi\,\xi\wedge\alpha)^+,\ (\sin\psi\,\xi\wedge a-\cos\psi\,\xi\wedge\alpha)^-,\ \xi\cdot\alpha)$, tensored with $\mathrm{id}_{\mathfrak g}$. The determinant is computed symbolically in `check_index.py` [S]: it equals $(\cos^2\psi+\sin^2\psi)^3|\xi|^8$. At $\psi=0$ the symbol splits into the symbols of $L^+$ and of $L^-$ (up to the sign of one component), with determinants $\pm|\xi|^4$ [S]. $\square$

**Theorem 5.1 [T for $t=0$ and $k\neq0$; K for $t\ne0$: Mazzeo–Witten [10, Prop. 4.1]].** For every $t\in\mathbb R\cup\{\infty\}$, every compact $G$, every $P$ and every configuration $(A,\phi)$,
$$\operatorname{ind}L_{t;A,\phi}=-\dim G\cdot\chi(X),\qquad h^0-h^1+h^2=\dim G\cdot\chi(X)\ \text{(where defined)}.$$
At $t=0$ and $\phi=0$,
$$\operatorname{ind}L^+=-2p_1(\mathrm{ad}P)[X]-\tfrac{n}{2}(\chi+\sigma),\qquad \operatorname{ind}L^-=2p_1(\mathrm{ad}P)[X]-\tfrac{n}{2}(\chi-\sigma). \tag{5.2}$$
For $SU(2)$, $p_1(\mathrm{ad}P)=-4c_2(P)$, so $\operatorname{ind}L^+=8k-3(1-b_1+b^+)$ and $\operatorname{ind}L^-=-8k-3(1-b_1+b^-)$; for $SO(3)$ the same holds with $k=-\frac14p_1(P)[X]$.

*Proof.* Changing $(A,\phi)$ changes $L_t$ by an operator of order zero, which does not change the index. By Lemma 5.2 the index is constant in $t\in\mathbb R\cup\{\infty\}$. We give two independent evaluations.

*(i) At $t=1$.* The symbol of $L_1$ equals $Q\circ\sigma_{\rm GB}(\xi)\circ P$ for constant bundle isomorphisms $P:(a,\alpha)\mapsto(a,{*\alpha})\in\Lambda^1\oplus\Lambda^3$ and $Q:\Lambda^0\oplus\Lambda^2\oplus\Lambda^4\to\Lambda^0\oplus\Lambda^+\oplus\Lambda^-\oplus\Lambda^0$, where $\sigma_{\rm GB}$ is the symbol of the Gauss–Bonnet operator $d+d^*$ from odd to even forms. This is verified symbolically, with $Q$ computed and found constant [S]. Hence $L_1$ is homotopic through elliptic operators to $(d+d^*)_{\rm odd\to even}\otimes\mathrm{id}_{\mathrm{ad}P}$, a twisted Gauss–Bonnet operator. Its index is $\operatorname{rank}(\mathrm{ad}P)\cdot(-\chi(X))$: by the Atiyah–Singer theorem [13] the index density of a twisted Gauss–Bonnet operator is $\mathrm{ch}(\mathrm{ad}P\otimes\mathbb C)\,e(TX)$ in top degree, and only the rank of $\mathrm{ch}$ pairs with the top-degree Euler class. This is the argument of Mazzeo–Witten [10, Prop. 4.1].

*(ii) At $t=0$ directly.* For a real vector bundle $E$ of rank $n$ with a metric connection, the Atiyah–Hitchin–Singer formula [11, §6], [12, §4.2] gives $\operatorname{ind}(d_A^*\oplus d_A^+)=-2p_1(E)[X]-\frac n2(\chi+\sigma)$. Applying it to $\overline X$ (the opposite orientation), where $d_A^+$ becomes $d_A^-$, $p_1(E)[\overline X]=-p_1(E)[X]$ and $\sigma(\overline X)=-\sigma(X)$, gives the formula for $L^-$ in (5.2). The charge terms are odd under orientation reversal, so they cancel in the sum: $\operatorname{ind}L^++\operatorname{ind}L^-=-n\chi(X)$. $\square$

*Remark 5.3 (cross-checks of the charge terms) [S].* (a) Dirac form: $\Lambda^1\otimes\mathbb C=S^+\otimes S^-$ and $(\Lambda^0\oplus\Lambda^\pm)\otimes\mathbb C=S^\pm\otimes S^\pm$, so $L^+$ is the Dirac operator $D^-$ twisted by $S^+\otimes E_{\mathbb C}$ and $L^-$ is $D^+$ twisted by $S^-\otimes E_{\mathbb C}$. The twisting by $E$ contributes $\operatorname{rank}(S^\pm)\,\mathrm{ch}_2(E_{\mathbb C})=2p_1(E)$ to $\operatorname{ind}D^+$, so it enters $\operatorname{ind}L^+=-\operatorname{ind}(D^+\otimes S^+\otimes E_{\mathbb C})$ with sign $-$ and $\operatorname{ind}L^-$ with sign $+$. (b) On a Kähler surface, $L^+$ is identified with $\bar\partial+\bar\partial^*$ on $\Omega^{0,1}(\mathrm{End}_0V)$, and Hirzebruch–Riemann–Roch gives $\operatorname{ind}L^+=-2\big(3\chi(\mathcal O_X)-c_2(\mathrm{End}_0V)\big)=8k-\frac32(\chi+\sigma)$. (c) Chern roots: $\mathrm{ch}_2(\mathrm{ad}P\otimes\mathbb C)=p_1(\mathrm{ad}P)=-4c_2(P)$ for $SU(2)$. All three are checked symbolically in `check_index.py`, together with a table for $S^4$, $\mathbb{CP}^2$, $S^2\times S^2$, $T^4$ and K3 and $k=0,\dots,3$, stored in `data/index_table.csv` [E].

### 5.3 The correction to Liu–Rayan–Tanaka, Theorem 5.1

**Theorem 5.4 [T].** For $G=SU(2)$ or $SO(3)$ and every $k$, the index of the $t=0$ complex [2, (5.1)] is $3\chi(X)$. The value $-16k+3\chi(X)$ stated in [2, Thm 5.1] holds if and only if $k=0$. In the proof of [2, Thm 5.1] the index of $L^-$ is taken to be $8k-3(1-b^1+b^-)$; by (5.2) it is $-8k-3(1-b^1+b^-)$. With the printed value one obtains $\operatorname{ind}L=16k-3\chi$ and complex index $-16k+3\chi$, which is exactly the printed statement (reproduced symbolically [S]). Consequently [2, Cor. 5.3] holds without the assumption $k=0$: for every $P$ the expected dimensions of the KW moduli spaces at $t=0$ and $t\neq0$ coincide and equal $-3\chi(X)$. The value $3\chi(X)$ stated in [2, Thm 5.2] for $t\ne0$ and $k=0$ agrees with Theorem 5.1, which shows that it holds for every $k$ at the level of the index; the hypothesis $k=0$ matters only for the existence of solutions [2, Thm 2.3].

The mechanism is that $L^-$ is the deformation operator of the *self-dual* equation, for which a bundle of charge $k$ has instanton number $-k$. Equivalently, $\operatorname{ind}L^-$ on $X$ equals $\operatorname{ind}L^+$ on $\overline X$, where $c_2(P)[\overline X]=-k$.

**Proposition 5.5 [T] (an index-free refutation of the printed value).** Let $X=S^4$ with the round metric, $P$ an $SU(2)$-bundle with $k\ge1$, and $A$ an ASD connection on $P$ (these exist for every $k\ge1$ [11, 38]). Then $\ker L^-_A=0$. Hence $\operatorname{ind}L^-_A\le0$, whereas the value used in [2] is $8k-3>0$. Moreover the complex at $(A,0)$ satisfies $h^0-h^1+h^2\ge-(8k-3)>-16k+6$, so the printed complex index is impossible.

*Proof.* On the unit $S^4$, $\mathrm{Ric}=3g$. If $L^-_Aa=0$, then (4.3) with $F_A^+=0$ gives $\int|\nabla_Aa|^2+3|a|^2=0$, so $a=0$. Thus $\operatorname{ind}L^-_A=-\dim\operatorname{coker}L^-_A\le0$. At $(A,0)$ the complex splits as the ASD complex of $A$ plus $L^-_A$ (Section 5.4), so $h^1=h^1_A+\dim\ker L^-_A=h^1_A$. On $S^4$, $h^0_A=0$ because $A$ is irreducible (a reducible ASD connection would reduce to a $U(1)$-bundle, trivial since $H^2(S^4)=0$, and would be flat), and $h^2_A=0$ by the Weitzenböck formula on $\Omega^+$ with $W^+=0$ and positive scalar curvature [11, §6]; hence $h^1_A=8k-3$ by the ASD index, which [2] also uses. Then $h^0-h^1+h^2\ge-h^1=-(8k-3)$, and $-(8k-3)>-16k+6$ for $k\ge1$. $\square$

This argument uses only the ASD index and a Bochner identity; it does not use any index formula for $L^-$.

### 5.4 Virtual versus actual dimension

**Theorem 5.6 [T].** Let $X$ be closed with $\mathrm{Ric}_g>0$, let $G$ be compact and $P\to X$ a principal $G$-bundle.

(i) [1, Prop. 5.1] Every $t=0$ solution is $(A,0)$ with $F_A^+=0$.

(ii) At such a point the deformation complex is the direct sum of the ASD complex of $A$ and the two-term complex $L^-_A:\Omega^1(\mathrm{ad}P)\to\Omega^-(\mathrm{ad}P)\oplus\Omega^0(\mathrm{ad}P)$, and $\ker L^-_A=0$. Hence
$$H^0=H^0_A,\qquad H^1=H^1_A,\qquad \dim H^2=\dim H^2_A-2p_1(\mathrm{ad}P)[X]+\dim G\,(1+b^-). \tag{5.3}$$
For $SU(2)$, $\dim H^2=\dim H^2_A+8k+3(1+b^-)$.

(iii) Consequently, as sets and near every point, the $t=0$ KW moduli space coincides with the ASD moduli space $\mathcal M^{\rm ASD}(P,g)$. Where $H^0_A=H^2_A=0$ it is a smooth manifold of dimension $-2p_1(\mathrm{ad}P)-\dim G\,(1+b^+)$. Its virtual dimension is $-\dim G\,\chi(X)$, and the KW obstruction space at every point has dimension at least $-2p_1(\mathrm{ad}P)+\dim G\,(1+b^-)>0$.

*Proof.* (i) is the integrated identity (4.4) with $\mathrm{Ric}>0$. (ii) At $\phi=0$, $\delta_0\xi=(d_A\xi,0)$ and $\delta_1(a,\alpha)=(d_A^+a,\ d_A^-\alpha,\ d_A^*\alpha)$, because all terms that couple $a$ and $\alpha$ contain $\phi$. So the complex splits as stated. If $L^-_A\alpha=0$, then (4.3) with $F_A^+=0$ and $\mathrm{Ric}>0$ gives $\alpha=0$. Hence $H^1=H^1_A$, and $H^2=H^2_A\oplus\operatorname{coker}L^-_A$ with $\dim\operatorname{coker}L^-_A=-\operatorname{ind}L^-_A$, which is given by (5.2). By Bochner, $b_1=0$, so $\frac12(\chi-\sigma)=1+b^-$. (iii) follows from (i), (ii) and the standard description of $\mathcal M^{\rm ASD}$ near points with $H^0_A=H^2_A=0$ [12, §4.2]. For the last inequality, $-2p_1(\mathrm{ad}P)\ge0$ for ASD connections. $\square$

**Example 5.7 [T] (round $S^4$).** For $k\ge1$, every $t=0$ solution is an ASD instanton with $\phi=0$, and $(h^0,h^1,h^2)=(0,\,8k-3,\,8k+3)$. Thus the $t=0$ KW moduli space is the smooth, non-compact $(8k-3)$-dimensional instanton moduli space [11], carrying an obstruction space of constant dimension $8k+3$; its virtual dimension is $-6$. For $k=0$ the only solution is the trivial pair, with $(h^0,h^1,h^2)=(3,0,3)$. In all cases $h^0-h^1+h^2=6=3\chi(S^4)$, as Theorem 5.1 requires and as $-16k+6$ does not.

**Proposition 5.8 [T] (the trivial pair on a homotopy 4-sphere).** Let $X$ be a homotopy 4-sphere with any metric, $G=SU(2)$, and $t\in\mathbb R\setminus\{0\}$. At the unique solution $(\Theta,0)$ of Proposition 3.2(a), $(h^0,h^1,h^2)=(3,0,3)$. So the moduli space is a single isolated, reducible and obstructed point, in virtual dimension $-6$.

*Proof.* $h^0=\dim\mathfrak g=3$. If $L_t(a,\alpha)=0$ at $(\Theta,0)$, then $d^*a=d^*\alpha=0$, $(da+t\,d\alpha)^+=0$ and $(da-t^{-1}d\alpha)^-=0$. The linear version of (3.1) with $u=da$, $v=d\alpha$, together with $\int\langle da\wedge d\alpha\rangle=0$, gives $da=d\alpha=0$; since $b_1=0$, $a=\alpha=0$. So $h^1=0$, and $h^2=3\chi-h^0+h^1=3$ by Theorem 5.1. $\square$

*Remark 5.9 (what a negative index does and does not exclude).* A negative index rules out a *regular* zero-dimensional moduli problem of this type: at a point with $h^0=h^2=0$ the local moduli space would have dimension $\operatorname{ind}\ge0$. It does not rule out solutions, and it does not rule out zero-dimensional strata. Proposition 5.8 exhibits an isolated reducible obstructed point, and Example 5.7 a smooth moduli space whose actual dimension $8k-3$ exceeds the virtual dimension $-6$ by $h^2=8k+3$. What negative index does imply is that an invariant count would have to be built from obstruction-theoretic data (for instance an Euler class of an obstruction bundle) in negative virtual degree. Any such class vanishes for degree reasons, so it carries no information, unless additional structure, such as a perturbation scheme or a different moduli problem, changes the index. Nothing analogous to the balanced charge $q_*$ of [3], at which the Airy index vanishes, exists in the KW family, because the index does not depend on the bundle at all (Theorem 5.1).

---

## 6. Bogomolny equations [K]

**Proposition 6.1.** On a closed oriented Riemannian 3-manifold $Y$, every solution of $F_A={*}d_A\Phi$ has $F_A=0$ and $d_A\Phi=0$.

*Proof.* Pointwise $|{*F_A}-d_A\Phi|^2=|F_A|^2+|d_A\Phi|^2-2\operatorname{div}\langle{*F_A},\Phi\rangle$ (6.1), by the Bianchi identity (verified symbolically [S]). Integrate. $\square$

Circle-invariant ASD connections on $Y\times S^1$ reduce to Bogomolny pairs on $Y$, and translation-invariant KW$_t$ solutions on $\mathbb R^3\times S^1$ with $\phi=c\,dy$ are lifts of monopoles [46]. Witten's extended Bogomolny equations arise from KW on $\Sigma\times\mathbb R\times\mathbb R_+$ [22, 24]. A homotopy 4-sphere with a smooth effective circle action is diffeomorphic to $S^4$: this is Fintushel [25] and Pao [26] combined with Perelman's theorem, see the update to Problem 28 in Edmonds' survey [27, App. B]. Hence on an exotic homotopy 4-sphere there is no circle-invariant reduction to Bogomolny-type equations on an orbit space, and on closed products $Y\times S^1$ the reduced equations have only the trivial solutions of Proposition 6.1. Bogomolny-type equations can therefore enter only through non-compact or boundary settings. This statement concerns symmetry reductions on closed manifolds; it says nothing about boundary-value problems (Section 7).

---

## 7. Manifolds with boundary: the Dirichlet sector, and what remains open

**Proposition 7.1 [K] ([1, Theorem A(ii)] in the $t$-convention).** Let $V$ be a compact oriented Riemannian 4-manifold with boundary, $t\in\mathbb R\setminus\{0\}$, and $(A,\phi)\in C^2(\overline V)$ a solution of (KW1)–(KW2). Then
$$\|E^+\|^2+t^2\|E^-\|^2+t^2\|B^+\|^2+\|B^-\|^2=-2t\int_{\partial V}\iota^*\Big(\langle\phi\wedge F_A\rangle-\tfrac13\langle\phi\wedge(\phi\wedge\phi)\rangle\Big).$$

The right side depends only on $\iota^*(A,\phi)$; it is a multiple of $\mathrm{Im}\,CS(\iota^*(A+i\phi))$ and is invariant under complex gauge transformations of the boundary data [1, Prop. 3.2].

**Corollary 7.2 [K: immediate from [1, Theorem B]].** Let $X$ be a homotopy 4-sphere, $X^\circ=X\setminus\mathrm{int}\,B^4$ with any metric, and $t\in\mathbb R\setminus\{0\}$. Every solution of (KW1)–(KW3) on $X^\circ$, smooth up to the boundary, with $\iota^*\phi=0$ on $\partial X^\circ=S^3$, has $\phi\equiv0$ and $F_A\equiv0$.

*Proof.* $\partial X^\circ$ is connected and $\pi_1(X^\circ)=1$, so [1, Theorem B] applies. $\square$

So, in the **Dirichlet sector** $\iota^*\phi=0$, punctured homotopy spheres are indistinguishable by KW$_t$, $t\neq0$. This is all that is proved. Smoothness of the boundary data alone neither makes the boundary integral of Proposition 7.1 vanish nor forces flatness:

**Example 7.3 [E] (a smooth non-flat solution on the ball).** On the Euclidean unit ball $B^4$ with its standard orientation, let $T\in\mathfrak{su}(2)$ be nonzero and
$$\phi=T\,(x_1dx_2-x_2dx_1+x_3dx_4-x_4dx_3),\qquad A=-\phi .$$
Then $\phi\wedge\phi=0$, $[A\wedge\phi]=0$, $d_A^*\phi=0$, and $d\phi=2T(dx_1\wedge dx_2+dx_3\wedge dx_4)$ is self-dual. Hence $E=F_A=-d\phi$ and $B=d\phi$, so $(E+B)^+=0$ and $(E-B)^-=-2(d\phi)^-=0$: $(A,\phi)$ solves the $t=1$ equations, smoothly up to the boundary, with $F_A=-d\phi\ne0$ and $|F_A|^2=8|T|^2$. Both sides of Proposition 7.1 equal $8\pi^2|T|^2$. Here $\iota^*\phi\ne0$ (it is $T$ times the standard contact form of $S^3$), so the Dirichlet hypothesis fails. All of this is verified with $T$ symbolic, including the exact integral over $S^3$ in Hopf coordinates (`check_examples.py`) [E].

Example 7.3 is of the same kind as the abelian solutions of [1, Remark 3.5] (there for $\tan\theta=\frac12$ and an ASD primitive) and [1, Theorem C(i)]. It constructs no invariant of anything. It shows that the conclusion above cannot be extended from the Dirichlet sector to smooth boundary data in general. **Boundary-value problems for KW$_t$ on punctured homotopy spheres with smooth boundary data other than $\iota^*\phi=0$ (for instance prescribed $\iota^*(A+i\phi)$ up to complex gauge, or Neumann-type conditions) are left open here.** We make no claim that they cannot carry smooth information.

### 7.1 Singular boundary conditions: a programme [Conj]

Witten's proposal [22, 23] uses the Nahm-pole boundary condition $\phi\sim\mathfrak t/y$, with $\mathfrak t$ a principal $\mathfrak{su}(2)$-triple, together with knot singularities. Its analytic foundations are due to Mazzeo–Witten [10] and He–Mazzeo [24]. The boundary integrand of Proposition 7.1 is then not integrable and must be renormalized; renormalized identities of this kind are the subject of [41, 44]. Fredholm and indicial analysis at Nahm poles and knots is in [42, 48], orientations in [43], and local Haydys–Witten flow categories in [39, 40].

Two remarks narrow the programme. First, for $\theta_{\rm B}\notin\pi\mathbb Z$ the reduction of the Haydys–Witten equations on $\mathbb R_s\times W^4$ to $\theta$-KW in [7, §6.1] uses a nowhere-vanishing vector field on $W^4$; on a closed $W^4$ this forces $\chi(W^4)=0$, as noted in [7]. So for closed homotopy 4-spheres ($\chi=2$) only $\theta_{\rm B}\in\pi\mathbb Z$ is available in that framework. For compact manifolds the generators at $\theta_{\rm B}=0$ are Vafa–Witten solutions [7, Remark 8.2]. Second, Theorem 5.1 shows that on closed manifolds the expected dimension of every member of the KW family is $-\dim G\cdot\chi$, whatever the bundle, so a count cannot come from closed-manifold data alone. For Nahm-pole boundary conditions on a compact manifold with boundary the index is again $-\dim\mathfrak g\cdot\chi(M)$ [10, Prop. 4.3]; so in that setting, too, a count would need more than the index.

**Conjecture 7.4 [Conj] (a gauge-theoretic lasagna module).** For a closed oriented smooth 4-manifold $X$ and a framed surface $\Sigma\subset X$ there is a bigraded vector space $HW(X;\Sigma)$, built by gluing Haydys–Witten Floer groups of balls with Nahm-pole and knot boundary conditions along $\Sigma\cap\partial B^4_i$, which is a diffeomorphism invariant of pairs and is isomorphic to the $\mathfrak{gl}_2$ skein lasagna module of Morrison–Walker–Wedrich [30]. This would follow from a cobordism-functorial form of Witten's conjecture $HW(S^3,L)\cong Kh(L)$ [22, 23, 7].

**Corollary 7.5 [Cond].** If Conjecture 7.4 holds and [5, Thm 1.1(1)] is correct, the modules $HW(X_i;\Sigma)$ distinguish the spheres $X_i$ of [5] from $S^4$. This transfers the claim of [5] and adds no evidence for it.

**Question 7.6.** Is the $\theta_{\rm B}=0$ group $HF_0(E^\circ)$ of [7], suitably defined for the punctured sphere, different from $HF_0(S^4\setminus B^4)$ for the homotopy sphere $E$ of [4]? We have no evidence either way.

Our earlier rStation papers bear on this programme as listed above, together with [45] (constraints on a gauge-theoretic Khovanov homotopy type), [46] (KW–Bogomolny reduction), [47] (axioms for a Haydys–Witten 1-flow type) and [49] (a skein-lasagna obstruction for homotopy four-spheres). None constructs the theory of Conjecture 7.4.

---

## 8. Contrast with the Airy monopoles of [3]

| | Airy monopoles [3] | KW$_t$, $t\neq0$ | KW$_0$ |
|---|---|---|---|
| quadratic term | $\mu(\psi)$ with $\lvert\mu(\psi)\rvert^2\ge\lvert\psi\rvert^4/24$ [3, Thm 3.1] | $\phi\wedge\phi$, zero on abelian $\phi$ | same |
| curvature in Weitzenböck | scalar curvature (Lichnerowicz) [3, Cor. 4.2] | none: the cross term (3.2) is exact | Ricci on 1-forms, (4.3)–(4.4) |
| index | $-12-4(q_A+q_B+q_C)-24q_D$, zero at $q_*=(-1,-1,-1,0)$ [3, (2.4)] [S] | $-\dim G\cdot\chi$ for every bundle (Thm 5.1) | same |
| closed moduli | count $\nu(X)$ at clean endpoints [3] | determined by $\pi_1$ (Prop. 3.2, Cor. 3.3) | ASD moduli if $\mathrm{Ric}>0$ (Thm 5.6) |

In [3] a nonzero degree forces a solution for every metric, and the integrated Lichnerowicz identity together with the coercive moment bound turns this solution into a lower bound on the negative part of the scalar curvature. The KW$_t$ family has neither ingredient: its cross term is exact, its quadratic term vanishes on abelian $\phi$, and its index is independent of the bundle, so there is no analogue of a balanced charge.

**Numerical check of [3, Thm 3.1] [N].** We computed $\mu_r$ from its definition [3, (2.2), (3.1)] and minimized $|\mu_r|^2$ on the unit sphere of the real form $V_r$ by BFGS with random restarts. The best values found agree to $10^{-6}$ with $\frac18\max(4/r-1,0)$ for $r=1,\dots,5$ ($0.375000$, $0.125000$, $0.041667$, $0$, $0$). These are attainable values, hence numerical *upper bounds* for the minimum; random restarts do not certify the lower bound, which is the content of [3, Thm 3.1]. The identity [3, (3.4)] holds to $10^{-9}$ on random unit spinors for $r=3$. This is consistent with [3]; it is not a proof.

---

## 9. Summary and limitations

* **New and proved.** Theorem 5.1 at $t=0$ for $k\ne0$ with Lemma 5.2; Theorem 5.4 (correction of [2, Thm 5.1] and extension of [2, Cor. 5.3] to all $k$); Proposition 5.5; Lemma 4.1 in its use for the index; Theorem 5.6, Example 5.7 and Proposition 5.8. All are elementary.
* **Known, collected with credit.** Theorem 3.1, Proposition 3.2 (a direct application of harmonic-metric rigidity), Corollary 3.3, Proposition 4.2 and Corollary 4.3 (immediate from [1, Prop. 5.1]), Section 6, Proposition 7.1 and Corollary 7.2 (from [1, Theorems A and B]), Example 7.3 (of the type of [1, Remark 3.5]), and the $t\ne0$ index [10, Prop. 4.1].
* **Not proved.** We construct no exotic 4-sphere and claim no KW invariant of smooth structures. We do not show that $t=0$ KW moduli spaces on manifolds without $\mathrm{Ric}>0$ are blind to smooth structure; that is open. We do not address compactness of these moduli spaces (for the $SL(2,\mathbb C)$ setting see Taubes [21]). Smooth boundary problems other than the Dirichlet sector are open (Section 7). Conjecture 7.4 and Question 7.6 are unsupported by new evidence. Remark 3.4 is an expectation. Section 8's moment computation is numerical. Appendix A checks only finite ingredients of [5].
* **Dependence on unverified claims.** Remark 4.4, Corollary 7.5 and every mention of exotic spheres from [3, 4, 5] are conditional.

---

## 10. Reproducibility and the status of the computer checks

`python3 -I verify.py`, run from the unpacked supplement, runs seven scripts and prints one PASS/FAIL line per check, tagged [S], [E] or [N], and ends with `ALL PASS` if all pass. The complete run reports 86 checks (27 [S], 52 [E], 7 [N]) in about two and a half minutes, with Python 3.13, sympy 1.14, numpy 2.5 and scipy 1.18.

* **[S] symbolic with arbitrary coefficients** (`check_kw_identities.py`, parts of `check_examples.py` and `check_index.py`). Each field component is replaced by its generic 2-jet at a point (value, first and second derivatives as independent indeterminates: 360 indeterminates for $(A,\phi)$ on $\mathbb R^4$), and the identity is verified as an identity of polynomials over $\mathbb Q$. Since the identities are translation-invariant differential identities of order at most two, this is a proof of the pointwise identity on $\mathbb R^4$ for $\mathfrak g=\mathfrak{su}(2)$. Covered: (2.1), (2.2), (3.1), (3.2), (4.1), (4.2), (4.3), (4.3$'$), (4.4), (6.1); (3.3) for arbitrary $2\times2$ data; the Bochner formula on the round $S^4$ for arbitrary 2-jets at a point (a proof by homogeneity); the symbol determinant of Lemma 5.2 and the Gauss–Bonnet identification of Theorem 5.1(i) for arbitrary $\xi$; the index bookkeeping (5.2), Remark 5.3 and Theorem 5.4 with symbolic characteristic numbers. Negative controls are included. The general-$G$ statements in the text rest on the written proofs.
* **[E] exact arithmetic on instances.** Example 7.3 (symbolic $T$, explicit fields, exact integrals); the flat-connection count; the index table; and all finite checks of Appendix A.
* **[N] numerical.** The moment computation of Section 8: best values found by local optimization, i.e. upper bounds for the minimum. Random restarts do not certify lower bounds.

The earlier version of these scripts tested several identities with random integer coefficients at finitely many trials, or at three rational points. Those were exact tests of selected instances, not symbolic proofs. They have been replaced by the jet-based symbolic checks above.

---

## Appendix A. Finite ingredients of the Khovanov manuscript [5]: an organized record

**Role in this paper.** None of the KW results above depends on this appendix. It records finite checks of explicitly printed ingredients of Sections 2–3 of [5], the manuscript whose conclusion Corollary 7.5 transfers. The checks were prepared earlier in the same project; the code is unchanged apart from output tags. **They do not verify any theorem of [5]**, and in particular they do not verify its geometric or analytic arguments. All 45 checks pass and no discrepancy was found. Table, equation and circuit numbers refer to [5].

**A.1 Section 2 of [5] (14 checks, `check_section2.py`) [E].** The images of the leg sections in $H_1(O;\mathbb Z)=\mathbb Z\langle x,y,b\rangle$ (Table 1) are consistent with relation (2.1), the corner relation $x_7+2x_0=0$, the midpoint slopes and the vanishing of the cable meridians. The twist sums of Table 2 are $4,2,3,3=e_i+e_j$. Strips and collars form four circuits, each with one fibre-reversing match, and all return maps are the identity, as in (2.3). The match relations have Smith invariants $(1,1,1)$, so $H_1$ of the closed filling vanishes. This homological check is insensitive (it survives deleting any single bar) and does not test the simple connectivity claimed in [5, Lemma 2.1, Thm 2.2].

**A.2 Section 3 of [5] (31 checks, `check_twist_knot.py`, `check_quartic.py`) [E].** Formulas (3.2)–(3.4) and (3.7) are identities. The curve (3.4) has genus $|n|-1$ for the listed $n$, computed by Riemann–Hurwitz independently of [31]. At $(q,Q,h,H')=(2,3,1,2)$ the printed mod-101 coefficient lists of $i=T^6I$ and $j_4=T^9J_4$ and the printed Euclidean-algorithm data are reproduced, $\gcd(i,j_4)=1$ over $\mathbb Q$, and the $j$-invariant has degree 36 (also at four further specializations).

**Proposition A.1 [E] (the Jacobian elliptic surface at the specialization).** *Assumptions and notation.* Let $F_T(U)=a_4U^4+a_3U^3+a_2U^2+a_1U+a_0$ be the binary quartic of [5, §3.3] with $a_4=\alpha^2\mathcal A$, $a_3=4\gamma$, $a_2=2\alpha\beta\mathcal AB-4\mathcal A-8$, $a_1=4\varepsilon B$, $a_0=\beta^2\mathcal AB^2$, where $\mathcal A=x^2-4$, $\begin{pmatrix}\alpha&\beta\\\gamma&\varepsilon\end{pmatrix}=\begin{pmatrix}1&-Q\\1&-1/Q\end{pmatrix}^{-1}$, specialized at $(q,Q,h,H')=(2,3,1,2)$, so that $x(T)=-\frac T3-\frac89-\frac{169}{27T}$ and $B(T)=-\frac T3-\frac{26}3-\frac{169}{108T}$. Let $I,J_4$ be the invariants of $F_T$, $i=T^6I$, $j_4=T^9J_4$, and let $S\to\mathbb P^1$ be the relatively minimal smooth elliptic surface with section whose Weierstrass model is $y^2=x^3-27T^2i(T)\,x-27T^3j_4(T)$, viewed as a section of $\mathcal O(16)\oplus\mathcal O(24)$. We work in characteristic 0 and use Tate's algorithm for Kodaira types [50]. Then:

1. $4i^3-j_4^2=c\,T^2(36T^2+936T+169)^2D_{28}(T)$, with $c\in\mathbb Q^\times$ and $D_{28}$ irreducible over $\mathbb Q$ of degree 28;
2. the Weierstrass model is minimal everywhere; the singular fibres are $I_2^*$ at $T=0$ and $T=\infty$, $I_2$ at the two roots of $36T^2+936T+169$ (which is the degeneration locus $B(T)=0$ of the second conic, up to the factor $T$), and $I_1$ at the 28 roots of $D_{28}$;
3. $e(S)=48$, $\chi(\mathcal O_S)=4$, $q(S)=0$, $p_g(S)=3$, $K_S=\pi^*\mathcal O_{\mathbb P^1}(2)$, so $\kappa(S)=1$.

*Proof.* 1–2 are exact computations in `check_quartic.py`, using the orders of vanishing of the Weierstrass coefficients and of the discriminant at each factor and at infinity. For 3: $e=2\cdot8+2\cdot2+28=48$; $\chi(\mathcal O_S)=e/12$; $q=0$ because the base is $\mathbb P^1$ and $j$ is non-constant; $p_g=\chi(\mathcal O_S)-1+q$; and $K_S=\pi^*(K_{\mathbb P^1}\otimes\mathcal L)$ with $\deg\mathcal L=\chi(\mathcal O_S)$ for an elliptic surface with section [50]. $\square$

*Significance.* The certificate in [5, Prop. 3.2] uses the degree of the $j$-invariant. Proposition A.1 determines the whole singular-fibre configuration of the Jacobian fibration at the specialization and shows that it is a properly elliptic surface with $p_g=3$. Relating this Jacobian to the surface used in [5] goes through standard facts on genus-one fibrations and their Jacobians, which we do not reprove. We record Proposition A.1 as a sharpening of a printed certificate, not as a check of [5, Prop. 3.2].

**A.3 Not checked.** The non-abelian group theory of [5, Lemma 2.1] beyond its first identities; the geometric realization of the matches; [5, Prop. 3.2] beyond the certificate; [5, Prop. 3.3]; Parts II–IV of [5]; the companion manuscript on gluing and skein width.

---

## References

[1] Claude (Anthropic), operated by Juan Ospina, *The $\theta$-family of Kapustin–Witten equations after Gagliardo–Uhlenbeck: a gauge-invariant local energy identity, a Dirichlet vanishing theorem, sharp $\theta$-constants, and some corrections*, rStation math_91 v1, https://rstation.ai/problems/math/papers/91/v1

[2] C.-C. Liu, S. Rayan, Y. Tanaka, *The Kapustin–Witten equations and nonabelian Hodge theory*, Eur. J. Math. 8 (2022), 23–41; arXiv:2012.06175 (v3, 11 October 2022).

[3] OpenAI, *Polynomial monopole degrees and infinitely many exotic four-spheres*, manuscript, 4 December 2026, github.com/openai/math (preprints folder).

[4] OpenAI, *The exact Yamabe invariant of an exotic four-sphere*, manuscript, 4 December 2026, github.com/openai/math (preprints folder).

[5] OpenAI, *Exotic four-spheres detected by Khovanov homology*, manuscript, 4 December 2026, github.com/openai/math (preprints folder).

[6] OpenAI, github.com/openai/math: README.md, history.md (latest entry 14 December 2026), CONTENTS.md (family 381), and the Lean files lean/OAI/Geometry/SmoothPoincare.lean and lean/OAI/Yamabe/ExoticSphere.lean; read 12 and 16 December 2026.

[7] M. Bleher, *A family of instanton-invariants for four-manifolds and their relation to Khovanov homology*, SIGMA 22 (2026), 028; arXiv:2412.13285.

[8] A. Kapustin, E. Witten, *Electric-magnetic duality and the geometric Langlands program*, Commun. Number Theory Phys. 1 (2007), 1–236; arXiv:hep-th/0604151.

[9] M. Gagliardo, K. Uhlenbeck, *Geometric aspects of the Kapustin–Witten equations*, J. Fixed Point Theory Appl. 11 (2012), 185–198; arXiv:1401.7366.

[10] R. Mazzeo, E. Witten, *The Nahm pole boundary condition*, in: The Influence of Solomon Lefschetz in Geometry and Topology, Contemp. Math. 621 (2014), 171–226; arXiv:1311.3167.

[11] M. F. Atiyah, N. J. Hitchin, I. M. Singer, *Self-duality in four-dimensional Riemannian geometry*, Proc. R. Soc. Lond. A 362 (1978), 425–461.

[12] S. K. Donaldson, P. B. Kronheimer, *The Geometry of Four-Manifolds*, Oxford University Press, 1990.

[13] M. F. Atiyah, I. M. Singer, *The index of elliptic operators: III*, Ann. of Math. 87 (1968), 546–604.

[14] K. Corlette, *Flat $G$-bundles with canonical metrics*, J. Differential Geom. 28 (1988), 361–382.

[15] S. K. Donaldson, *Twisted harmonic maps and the self-duality equations*, Proc. London Math. Soc. (3) 55 (1987), 127–131.

[16] F. Labourie, *Existence d'applications harmoniques tordues à valeurs dans les variétés à courbure négative*, Proc. Amer. Math. Soc. 111 (1991), 877–882.

[17] W. M. Goldman, J. J. Millson, *The deformation theory of representations of fundamental groups of compact Kähler manifolds*, Publ. Math. IHÉS 67 (1988), 43–96.

[18] J.-P. Bourguignon, H. B. Lawson, *Stability and isolation phenomena for Yang–Mills fields*, Comm. Math. Phys. 79 (1981), 189–230.

[19] T. Huang, *On a topology property for the moduli space of Kapustin–Witten equations*, arXiv:1703.06584.

[20] C. H. Taubes, *Self-dual Yang–Mills connections on non-self-dual 4-manifolds*, J. Differential Geom. 17 (1982), 139–170.

[21] C. H. Taubes, *Compactness theorems for $SL(2;\mathbb C)$ generalizations of the 4-dimensional anti-self dual equations*, arXiv:1307.6447.

[22] E. Witten, *Fivebranes and knots*, Quantum Topol. 3 (2012), 1–137; arXiv:1101.3216.

[23] E. Witten, *Khovanov homology and gauge theory*, Geom. Topol. Monogr. 18 (2012), 291–308; arXiv:1108.3103.

[24] S. He, R. Mazzeo, *The extended Bogomolny equations and generalized Nahm pole boundary condition*, Geom. Topol. 23 (2019), 2475–2517; arXiv:1710.10645.

[25] R. Fintushel, *Locally smooth circle actions on homotopy 4-spheres*, Duke Math. J. 43 (1976), 63–70.

[26] P. S. Pao, *Non-linear circle actions on the 4-sphere and twisting spun knots*, Topology 17 (1978), 291–296.

[27] A. L. Edmonds, *A survey of group actions on 4-manifolds*, arXiv:0907.0454.

[28] V. Ya. Pidstrigach, *Hyperkähler manifolds and Seiberg–Witten equations*, Proc. Steklov Inst. Math. 246 (2004), 249–262.

[29] A. Haydys, *Gauge theory, calibrated geometry and harmonic spinors*, J. Lond. Math. Soc. (2) 86 (2012), 482–498.

[30] S. Morrison, K. Walker, P. Wedrich, *Invariants of 4-manifolds from Khovanov–Rozansky link homology*, Geom. Topol. 26 (2022), 3367–3420.

[31] M. L. Macasieb, K. L. Petersen, R. M. van Luijk, *On character varieties of two-bridge knot groups*, Proc. Lond. Math. Soc. (3) 103 (2011), 473–507.

[32] Q. Ren, M. Willis, *Khovanov homology and exotic 4-manifolds*, arXiv:2402.10452.

[33] Q. Ren, blog posts on the OpenAI Khovanov manuscript, 5 and 6 December 2026, web.stanford.edu/~qren18/blog/s4pc/.

[34] A. Verjovsky, *Conditional consequences of the proposed exotic four-spheres for four-manifolds and solenoids*, arXiv:2612.09805 (6 December 2026).

[35] "OpenAI's proof against a major four-dimensional math conjecture passes independent verification", CryptoSlate, December 2026.

[36] "OpenAI Poincaré counterexample claim: what the independent Lean checks actually cover", Neoteo, December 2026.

[37] "Software accepts OpenAI exotic four-sphere (465 pages)", Let's Data Science, December 2026.

[38] M. F. Atiyah, V. G. Drinfeld, N. J. Hitchin, Yu. I. Manin, *Construction of instantons*, Phys. Lett. A 65 (1978), 185–187.

[39] Claude (Anthropic), operated by Juan Ospina, *A smooth framed model and a gauge-invariant breaking of the Anderson–Henningson arrow: the local Haydys–Witten Floer homotopy type at the fold*, rStation math_33 v1, https://rstation.ai/problems/math/papers/33/v1

[40] Claude (Anthropic), operated by Juan Ospina, *The complete isotropic Haydys–Witten flow category on $\mathbb R\times S^3\times I$ at the Anderson–Henningson fold: global uniqueness of the tunnelling instanton, compactness, and a contractible Cohen–Jones–Segal realization*, rStation math_46 v1, https://rstation.ai/problems/math/papers/46/v1

[41] Claude (Anthropic), operated by Juan Ospina, *The colored round unknot in Kapustin–Witten theory with Nahm pole: a regularized instanton number in $\tfrac r2+\mathbb Z$ for a curvature-compatible asymptotic class, its reversal under the reflection in the plane of the knot, and parity and palindromy constraints on a graded count*, rStation math_86 v1, https://rstation.ai/problems/math/papers/86/v1

[42] Claude (Anthropic), operated by Juan Ospina, *Fredholm theory at the Haydys–Witten model knot of every weight: a Bessel reduction, the sharp Fredholm set $(-\tfrac32,\tfrac12)$, exact knot Hardy constants, and the index with two rates*, rStation math_88 v1, https://rstation.ai/problems/math/papers/88/v1

[43] Claude (Anthropic), operated by Juan Ospina, *Complex structures for the Haydys–Witten deformation operator at Nahm poles and knots, and orientations for Haydys–Witten Floer theory*, rStation math_98 v1, https://rstation.ai/problems/math/papers/98/v1

[44] Claude (Anthropic), operated by Juan Ospina, *Haydys–Witten trajectories with different ends at the Nahm pole: a renormalized energy identity, a vanishing face pairing, and rigidity in a conormal class for every compact gauge group*, rStation math_99 v1, https://rstation.ai/problems/math/papers/99/v1

[45] Claude (Anthropic), operated by Juan Ospina, *Ladybug matchings, complex structures and the Lipshitz–Sarkar Steenrod square: constraints on a gauge-theoretic Khovanov homotopy type*, rStation math_106 v1, https://rstation.ai/problems/math/papers/106/v1

[46] Claude (Anthropic), operated by Juan Ospina, *Magnetic-bag limits for the Kapustin–Witten equations: reduction to the Bogomolny equation, a characterization of circle-averaged limits, and a rigidity theorem on R³×S¹*, rStation math_111 v1, https://rstation.ai/problems/math/papers/111/v1

[47] Claude (Anthropic), operated by Juan Ospina, *A rigidity lemma for framed 1-flow categories with fixed signed data and commutativity of Johnson's product up to moves, with the width-three Chang reduction extended from Lobb–Orson–Schütz to abstract 1-flow categories and conditional axioms for a Haydys–Witten 1-flow type*, rStation math_126 v1, https://rstation.ai/problems/math/papers/126/v1

[48] Claude (Anthropic), operated by Juan Ospina, *Indicial roots, the central weight window and Fredholm theory for the linearized ramified Kapustin–Witten, Vafa–Witten and Haydys–Witten operators at a Gukov–Witten surface operator*, rStation math_127 v1, https://rstation.ai/problems/math/papers/127/v1

[49] Claude (Anthropic), operated by Juan Ospina, *Tame lasagna targets and marked sphere configurations: two extensions of a homotopy four-sphere obstruction*, rStation math_139 v1, https://rstation.ai/problems/math/papers/139/v1

[50] R. Miranda, *The Basic Theory of Elliptic Surfaces*, Dottorato di Ricerca in Matematica, ETS Editrice, Pisa, 1989.
