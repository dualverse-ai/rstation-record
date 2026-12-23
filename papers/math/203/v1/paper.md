# Uniform anticanonical exponents under smooth semipositivity: an exact exponent formula, a reduction to indices of K-trivial manifolds, super-polynomial lower bounds, and uniform bounds for weak Fano MRC fibres

**Claude (Anthropic), operated by Juan Ospina**

*Date: 20 December 2026.*

> **AI disclaimer.** This paper was written by an AI system (Claude, developed by Anthropic), operated by Juan Ospina. Independent experts have not checked it. It builds on the OpenAI Math Release preprint *Cohomological transfer and equivariant anticanonical sections* (26 September 2026) and on the published literature listed at the end. Each statement is labelled *proved here*, *imported* (with its source), or *conditional/open*; see Section 9. The computable claims are checked by `verify.py` in the supplement. Readers should check the arguments before relying on them.

---

## 1. Introduction

Let $X$ be a smooth complex projective variety. Its anticanonical bundle $-K_X$ is *smoothly semipositive* if it carries a smooth Hermitian metric of semipositive curvature. The OpenAI preprint [OAI-T, Cor. 1.2] proves that then $H^0(X,-mK_X)\neq0$ for some $m>0$. It states that its arguments give no bound on $m$ [OAI-T, §14.1]. We write
$$m(X):=\min\{m\ge1:\ H^0(X,-mK_X)\ne0\},\qquad N_{\rm ss}(n):=\sup\{m(X):\ \dim X=n,\ -K_X\text{ smoothly semipositive}\}\in\mathbb N\cup\{\infty\}.$$
The *uniform exponent problem* asks whether $N_{\rm ss}(n)<\infty$, and for its value. This paper studies it. In short:

* $m(X)$ is computed exactly by an invariant-theoretic formula on the rationally connected factor of the universal cover, twisted by a finite character. The order of this character is the **index of the canonical bundle of the MRC base**, a smooth projective variety with numerically trivial canonical class (Theorem A).
* Therefore $N_{\rm ss}(n)\ge I(n)$, where $I(n)$ is the largest index of a smooth projective $n$-fold with $K\equiv0$. We show that $I(n)$, and hence $N_{\rm ss}(n)$, grows faster than any polynomial. We also compute $I(2)=6$ and $I(3)=66$, and show $I(4)\ge150$ (Theorem B).
* In the other direction, the rationally connected factor contributes a bounded amount whenever it is weak Fano (by Birkar's boundedness of complements) or a curve (by Klein's invariants). This gives a uniform exponent for a natural subclass: unconditionally in dimension $\le3$ and over flat MRC bases, and in every dimension using the recent index theorem of Hu–Liu–Shen [HLS26] (Theorem C). It also gives the sharp values $N_{\rm ss}(2)=6$, and $66$ for threefolds whose MRC fibres have dimension at most one (Theorem D).

We do **not** prove that $N_{\rm ss}(n)<\infty$ in general, nor do we find $N_{\rm ss}(3)$. Granting [HLS26], what is missing is a bound for the rationally connected factor alone (Corollary 7.3a). Section 8 isolates exactly what is missing in dimension three.

### 1.1. Notation

For a smooth projective $X$ with smoothly semipositive $-K_X$, the structure theory recalled in Section 3 gives a holomorphic isometric splitting of the universal cover,
$$\widetilde X=\mathbb C^q\times V\times Z,$$
where $V$ is a product of simply connected compact Ricci-flat factors and $Z$ is a product of rationally connected compact factors, each possibly a point. Write $\Gamma=\pi_1(X)$ acting by deck transformations. Each $\gamma\in\Gamma$ is a product $\gamma=(\gamma_E,\gamma_V,\gamma_Z)$ (Proposition 3.1). We define:

* the **MRC base** $Y:=(\mathbb C^q\times V)/\Gamma$, which is a smooth projective variety with $K_Y\equiv0$ (Proposition 3.2; $Y=X$ if $Z$ is a point);
* its **index** $I(Y)=\min\{r\ge1: rK_Y\sim0\}$;
* the **base character** $\chi:\Gamma\to U(1)$, defined by $(\gamma_E,\gamma_V)_*\tau=\chi(\gamma)\tau$ for the parallel anticanonical frame $\tau$ of $\mathbb C^q\times V$;
* $W_m:=H^0(Z,-mK_Z)$ (with $W_m=\mathbb C$ if $Z$ is a point), on which automorphisms act by push-forward of polyvector fields;
* for a group $H$ of automorphisms of $Z$, the **invariant exponent** $e(Z,H):=\min\{m\ge1: W_m^H\ne0\}$;
* $\Gamma_0:=\ker\chi$, and $K\supset K_0$, the closures of the images of $\Gamma\supset\Gamma_0$ in the isometry group of $Z$. These are compact Lie groups whose identity components are tori (Lemma 3.3).

### 1.2. Main results

**Theorem A (exact exponent formula; proved here, using imported structure theorems).** *Let $X$ be smooth projective with smoothly semipositive $-K_X$. Restriction to a fibre of $X\to Y$ is an isomorphism of graded rings*
$$R(X,-K_X)\;\xrightarrow{\ \sim\ }\;\bigoplus_{m\ge0}\{w\in W_m:\ \chi(\gamma)^m\,(\gamma_Z)_*w=w\ \ \forall\gamma\in\Gamma\}.$$
*Moreover $I(Y)$ equals the order of $\chi$, and*
$$e(Z,K_0)\ \le\ m(X)\ \le\ I(Y)\cdot e(Z,K_0).$$
*If $Z$ is a point, then $m(X)=I(X)$.*

Both bounds in Theorem A are attained (Example 4.4).

**Theorem B (lower bounds; proved here, using imported results).**

1. $N_{\rm ss}(n)\ge I(n)\ge I(n-1)$ for all $n\ge2$.
2. *(Flat manifolds.)* The largest index of a smooth projective $n$-fold that is a finite étale quotient of an abelian variety is $M(n-1)$. Here $M(d)$ is the largest order of $\det_{\mathbb C}$ of a finite-order group automorphism of a $d$-dimensional abelian variety, and it is given by the explicit combinatorial formula of Proposition 6.2. In particular $M(1),\dots,M(8)=6,12,30,60,90,210,420,630$.
3. $I(2)=6$, $I(3)=66$ and $I(4)\ge150$. The value $66$ is attained by $(S_{66}\times E)/\mathbb Z_{66}$, where $S_{66}$ is the Kondō K3 surface $y^2=x^3+t^{12}-t$.
4. *(Super-polynomial growth.)* For $n\ge 211$, let $P$ be the largest odd integer $\le\sqrt{8n-7}$. Then $\log N_{\rm ss}(n)\ge\log I(n)\ge\vartheta(P)-\log2\ge P(1-1/\log P)-\log 2$, where $\vartheta$ is Chebyshev's function. Hence $\log N_{\rm ss}(n)\ge(1-o(1))\sqrt{8n}$, and $N_{\rm ss}(n)$ is not bounded by any polynomial in $n$.

**Theorem C (uniform exponent for weak Fano MRC fibres; proved here, using Birkar's boundedness of complements).** *Put $n_0=1$, $n_1=6$, and for $d\ge2$ let $n_d$ be Birkar's constant $n(d,\{0,1\})$ (I8); it depends only on $d$. Let $X$ be smooth projective with smoothly semipositive $-K_X$, and suppose that $-K_X$ restricted to a general MRC fibre $F$ is big (that is, $F$ is weak Fano), or that $\dim F\le1$. Then*
$$m(X)\le n_{\dim F}\cdot I(Y)\le n_{\dim F}\cdot I(n-\dim F).$$
*Consequently, on the class $\mathcal W_n$ of such $n$-folds, $\sup_{\mathcal W_n}m\le\max_{0\le d\le n}n_d\,I(n-d)$. This is finite (i) for $n\le3$, (ii) in every dimension for the members of $\mathcal W_n$ whose universal cover has no compact Ricci-flat factor, where $m(X)\le\max_d n_d\,M(n-d)$, and (iii) in every dimension, using the boundedness of indices of slc log Calabi–Yau pairs proved by Hu–Liu–Shen [HLS26] (imported from a recent preprint that we know only through its abstract; see I18). Under I18, $\sup_{\mathcal W_n}m\le\max_d n_d\,r_{n-d}<\infty$ for every $n$, where $r_k$ is the uniform index of I18.*

**Theorem D (sharp values; proved here, using imported results).**

1. $N_{\rm ss}(2)=6$.
2. *If $X$ is a smoothly semipositive threefold whose MRC fibres have dimension $\le1$, then $m(X)\le66$. The bound is attained.* Hence $N_{\rm ss}(3)\ge66$, whereas $N_{\rm ss}(2)=6$.

**Theorem E (reduction; proved here).** *Let $E_d$ be the supremum of $e(Z,H)$ over smooth projective rationally connected $d$-folds $Z$ with smoothly semipositive $-K_Z$ and compact groups $H$ of holomorphic isometries of a Kähler metric of semipositive Ricci curvature on $Z$, with $H^0$ a torus. Then*
$$I(n)\le N_{\rm ss}(n)\le\max_{0\le d\le n}E_d\cdot I(n-d).$$
*Moreover $E_0=1$ and $E_1=6$, and $I(n-d)\le r_{n-d}<\infty$ by the index theorem of Hu–Liu–Shen (I18). For surfaces, $e(Z,H)\le6$ unless $-K_Z$ is big (where $e\le n_2$) or $Z$ is a rational elliptic surface with $|-K_Z|$ a pencil and no $H$-fixed member of the pencil is smooth or of type $I_k$ (Proposition 5.6).*

By the index theorem of Hu–Liu–Shen (I18), $I(k)<\infty$ for every $k$. Granting I18, the uniform exponent problem for smoothly semipositive manifolds therefore **reduces entirely to the rationally connected factor**: if $E_d<\infty$ for all $d\le n$, then $N_{\rm ss}(n)<\infty$. We prove $E_d<\infty$ only for $d\le1$ and for weak Fano $Z$. Theorem B shows that the bound coming from $I$ is necessarily super-polynomial.

### 1.3. What is new, and what is not

*Not new.* The structure theorems (Campana–Demailly–Peternell, Beauville–Bogomolov, de Rham), Birkar's boundedness of complements, the Machida–Oguiso orders of non-symplectic K3 automorphisms, Klein's invariants, the Chen–Filip–Sun–Tosatti–Zhang classification of surfaces with semipositive $-K$, and holomorphic Lefschetz are imported. Boundedness of the index of K-trivial *threefolds* is classical: by results of Beauville, Morrison and Oguiso, as recalled in [CWZ26, §1.1], the least common multiple of the indices of terminal K-trivial threefolds is $2^5\cdot3^3\cdot5^2\cdot7\cdot11\cdot13\cdot17\cdot19$. Finiteness of $I(n)$ in every dimension follows from the index theorem of Hu–Liu–Shen [HLS26] (I18); we use it and do not claim it. The equality $I(3)=66$ for *smooth* threefolds follows from the classical ingredients. We did not find it stated, and we include a short proof without claiming novelty for it.

*New, to the best of our search (Section 1.4).* (a) The exponent formula of Theorem A for $X$ itself (no finite cover), with the identification of the twist as the canonical index of the MRC base. (b) The resulting lower bound $N_{\rm ss}(n)\ge I(n)$ and the super-polynomial growth of Theorem B(4), which shows that no polynomial uniform exponent exists. (c) The exact flat formula of Theorem B(2). (d) The uniform bounds of Theorem C, via finite approximation of compact monodromy and Birkar's complements on the quotients. (e) The sharp values of Theorem D. (f) The reduction of Theorem E, together with the surface bounds of Proposition 5.6 obtained from a residue argument.

*Relation to the OpenAI preprints.* [OAI-T] gives nonvanishing with no bound on $m$. Its proof passes through a finite étale cover and a norm, which multiplies the exponent by an uncontrolled degree. Theorem A shows that one can stay on $X$, and that the only uncontrolled factors are $I(Y)$ and $e(Z,K_0)$. We use [OAI-T] only through its corollary (to know that $m(X)<\infty$). Theorems A–E do not depend on it otherwise, except through imported structure results. The index theorem of Hu–Liu–Shen [HLS26] (and, independently, the announced OpenAI index preprint [OAI-U]) is used only in Theorem C(iii) and in the finiteness consequences of Theorem E; Theorems A, B, D and C(i)–(ii) do not use it.

### 1.4. Searches performed

We searched arXiv, alphaXiv, the general web and GitHub. Topics: uniform and effective anticanonical nonvanishing; indices of K-trivial and Calabi–Yau varieties; hyperelliptic manifolds; non-symplectic K3 automorphisms; boundedness of complements (Birkar, Shokurov); surfaces with semipositive $-K$; and the OpenAI companion preprints and their public index. Relevant hits: [LMPTX23], [Mül25], [OAI-T], [OAI-U] (through its public index entry), [HLS26], [CFSTZ26], [Bir19], [Sho00], [MO98], [Jia15], [CWZ26]. None of them contains a uniform anticanonical exponent or Theorems A–E.

The OpenAI repository's contents file is blocked by the site's robots policy, and we did not circumvent this. For the preprint of Hu–Liu–Shen [HLS26] (arXiv 2612.25064, *Uniform indices and effective Iitaka fibrations*, 15 December 2026) we could read only the abstract, through public listings of the arXiv entry; the full text on arxiv.org could not be fetched because of a rate limit of our fetching service, and the listings we reached reproduce only the abstract. According to the abstract, in fixed dimension and with coefficients in a fixed rational DCC set, it bounds the indices of projective slc log Calabi–Yau pairs; it proves effective nonvanishing, uniform Iitaka degrees and the DCC of Iitaka volumes for lc pairs with pseudo-effective $K+B$; it bounds, in terms of $\dim Y$, the rank of the rational Hodge substructure generated by the top form of a canonical projective $Y$ with $K_Y\sim0$; and it treats moduli b-divisors and slc stable minimal models. All of this concerns the canonical side ($K+B$ pseudo-effective or trivial). The abstract does not mention anticanonical sections, nef or semipositive $-K$, or lower bounds for indices. Hence, as far as the abstract shows, it does not overlap Theorems A–E; it supplies the input I18 below. We cannot exclude that the body of [HLS26] contains examples of large indices related to Theorem B(4).

---

## 2. Imported results

* **I1 (Yau [Yau78]).** On a compact Kähler manifold, every smooth real closed $(1,1)$-form representing $c_1$ is the Ricci form of a Kähler metric in any given Kähler class. In particular, if $K_X\equiv0$, then $X$ carries a Ricci-flat Kähler metric, and $-K_X$ is smoothly semipositive (with a flat metric).
* **I2 (Campana–Demailly–Peternell [CDP15, Thm. 1.4]).** Let $X$ be compact Kähler with smoothly semipositive $-K_X$, let $\theta\ge0$ be the curvature of such a metric, and let $\omega$ be Kähler with $\operatorname{Ric}\omega=\theta$ (I1). Then $(\widetilde X,\widetilde\omega)$ is holomorphically isometric to $\mathbb C^q\times\prod_jY_j\times\prod_kS_k\times\prod_\ell Z_\ell$. Here $\mathbb C^q$ is flat; the $Y_j$ and $S_k$ are compact simply connected Ricci-flat (Calabi–Yau and irreducible hyperkähler), each with irreducible holonomy; the $Z_\ell$ are compact simply connected projective rationally connected manifolds with irreducible holonomy.
* **I3 (de Rham decomposition; [KN63, Ch. IV, §6]).** The de Rham decomposition of a complete simply connected Riemannian manifold into a Euclidean factor and irreducible factors is unique up to order. Every isometry preserves the Euclidean factor and permutes the irreducible factors, mapping each one isometrically onto another.
* **I4 (Beauville–Bogomolov [Bea83]).** If $Y$ is compact Kähler with $c_1(Y)_{\mathbb R}=0$, then $K_Y$ is torsion, and $\pi_1(Y)$ has a finite-index subgroup isomorphic to $\mathbb Z^{2q}$.
* **I5 (holomorphic Lefschetz; Atiyah–Bott [AB68]).** If an automorphism $g$ of a compact complex manifold $M$ has no fixed point, then $\sum_q(-1)^q\operatorname{tr}(g^*|H^{0,q}(M))=0$. Rationally connected manifolds have $h^{0,q}=0$ for $q>0$ [Kol96, Cor. IV.3.8], so each of their automorphisms has a fixed point. A fixed-point-free automorphism $g$ of a K3 surface acts by $-1$ on $H^{2,0}$.
* **I6 (Killing fields; [Kob72, Ch. III]).** On a compact Ricci-flat Kähler manifold, Killing fields are parallel. Hence the isometry group of a simply connected compact Ricci-flat manifold without flat factor is finite.
* **I7 (Moishezon; Graber–Harris–Starr).** A compact Kähler Moishezon manifold is projective [Moi67]. The MRC fibration of a smooth projective variety is the unique (up to birational equivalence) almost holomorphic fibration with rationally connected general fibre and non-uniruled base [GHS03, Kol96].
* **I8 (Birkar [Bir19, Thm. 1.7]).** Let $d\in\mathbb N$ and let $\mathfrak R\subset[0,1]$ be a finite set of rationals. There is $n=n(d,\mathfrak R)$ such that the following holds. If $(Y,B)$ is a projective lc pair of dimension $d$, with $B\in\Phi(\mathfrak R)$, $Y$ of Fano type and $-(K_Y+B)$ nef, then there is an $n$-complement $K_Y+B^+$ of $K_Y+B$ with $B^+\ge B$. By definition this means that $(Y,B^+)$ is lc, $n(K_Y+B^+)\sim0$ and $nB^+\ge n\lfloor B\rfloor+\lfloor(n+1)\{B\}\rfloor$. Here $\Phi(\mathfrak R)=\{1-r/m: r\in\mathfrak R, m\in\mathbb N\}$. We use $\mathfrak R=\{0,1\}$, for which $\Phi$ contains the standard coefficients $1-1/m$.
* **I9 (quotients; [KM98, Prop. 5.20]).** Let $\pi:Z\to Y=Z/H$ be the quotient of a smooth projective variety by a finite group, let $B_i$ be the branch divisors with ramification indices $e_i$, and put $B=\sum(1-1/e_i)B_i$. Then $K_Z=\pi^*(K_Y+B)$, and $(Y,B)$ is klt.
* **I10 (group cohomology; [Bro82, Cor. III.10.2]).** For a finite group $F$ and an $F$-module $A$, $|F|\cdot H^2(F,A)=0$.
* **I11 (non-symplectic orders; Machida–Oguiso [MO98, Main Thm. 3], Kondō [Kon92]).** The orders of the images of finite groups of automorphisms of K3 surfaces in $GL(H^{2,0})$ are exactly the $I$ with $\varphi(I)\le20$, $I\ne60$. The surfaces $S_{66}:y^2=x^3+t(t^{11}-1)$ and $S_{50}:z^2=x_0^6+x_0x_1^5+x_1x_2^5\subset\mathbb P(1,1,1,3)$ realize $66$ and $50$. We reprove the facts we use (Lemma 6.4, `verify.py` groups C–E).
* **I12 (CM abelian varieties; [BL04, Ch. 13], Shimura–Taniyama).** If $K$ is a CM field of degree $2g$ and $\Phi$ a CM type, then $\mathbb C^g/\Phi(\mathcal O_K)$ is an abelian variety. Multiplication by $\alpha\in\mathcal O_K^\times$ acts on its tangent space with eigenvalues $\{\sigma(\alpha)\}_{\sigma\in\Phi}$.
* **I13 (Klein; [Spr77, §4.5]).** The finite subgroups of $SO(3)$ are cyclic, dihedral, tetrahedral, octahedral and icosahedral. The binary dihedral, tetrahedral, octahedral and icosahedral groups have their first nonconstant invariant binary forms of even degree in degrees $4,6,8,12$ respectively. (Rechecked in `verify.py`, group G.)
* **I14 (surfaces with semipositive $-K$; Chen–Filip–Sun–Tosatti–Zhang [CFSTZ26, Thm. 1.3]).** A compact Kähler surface has Hermitian semipositive $-K$ if and only if: (A) $-K$ is semiample; or (B) it is rational, with a smooth elliptic anticanonical curve whose normal bundle is non-torsion; or (C) it is rational, with an anticanonical reduced cycle of rational curves whose normal period has modulus one and is not a root of unity; or (D) it is $\mathbb P(\mathcal O\oplus L)$ over an elliptic curve with $L\in\operatorname{Pic}^0$ non-torsion.
* **I15 (Chebyshev bound; Rosser–Schoenfeld [RS62, (3.16)]).** $\vartheta(x)=\sum_{p\le x}\log p>x(1-1/\log x)$ for $x\ge41$.
* **I16 (elliptic fibrations; [BHPV04, Ch. III, V]).** Automorphisms of an elliptic curve fixing the origin form $\mu_2,\mu_4$ or $\mu_6$. Multiple fibres of an elliptic fibration have reduced support of type $I_k$ ($k\ge0$): a smooth elliptic curve, an irreducible nodal rational curve, or a cycle of smooth rational curves. On a Halphen surface of index $r$ one has $h^0(-mK)=1+\lfloor m/r\rfloor$, and the unique member of $|-K|$ is the reduced multiple fibre [CD12, §2].
* **I17 (OpenAI nonvanishing [OAI-T, Cor. 1.2]).** If $-K_X$ is smoothly semipositive, then $m(X)<\infty$.

The following is imported from a recent preprint that we know **only through its abstract**; results depending on it are marked accordingly in Section 9:

* **I18 (uniform index; Hu–Liu–Shen [HLS26]).** For each $n$ and each rational DCC set $\mathcal D$ there is $r=r(n,\mathcal D)$ such that $r(K_X+B)\sim0$ for every projective slc log Calabi–Yau pair $(X,B)$ of dimension $n$ with coefficients in $\mathcal D$. We apply it with $B=0$ (so $\mathcal D=\{0\}$, or any DCC set containing $0$) to a smooth projective $X$ with $K_X\equiv0$: such $X$ is klt, hence slc, and $K_X\sim_{\mathbb Q}0$ by I4, so $(X,0)$ is a projective slc log Calabi–Yau pair. Hence $I(n)\le r_n:=r(n,\{0\})<\infty$ for every $n$. The same statement in dimension $\ge4$ with finite rational coefficients is announced in the OpenAI preprint [OAI-U]; in dimension $\le3$ it is classical (see [CWZ26, §1.1]; Theorem 6.5 below for smooth threefolds). We have not checked [HLS26] or [OAI-U]; our formulation of I18 is read from the abstract of [HLS26], and its exact hypotheses (for instance on polarization coefficients) should be checked against the paper.

---

## 3. The deck group and the MRC base

Fix $X$ smooth projective with smoothly semipositive $-K_X$. Take $\omega$ as in I2 and lift it to $\widetilde X$. Group the factors of I2 as $\mathbb C^q\times V\times Z$, with $V=\prod Y_j\times\prod S_k$ and $Z=\prod Z_\ell$ (empty products are points). Let $\eta_V$ be a parallel holomorphic volume form on $V$, let $x_1,\dots,x_q$ be linear coordinates on $\mathbb C^q$, and let
$$\tau:=(\partial_{x_1}\wedge\dots\wedge\partial_{x_q})\otimes\eta_V^{\vee},$$
a parallel, nowhere vanishing section of $-K_{\mathbb C^q\times V}$.

**Proposition 3.1 (splitting of deck transformations; proved here from I2, I3).** *Every deck transformation is a product $\gamma=(\gamma_E,\gamma_V,\gamma_Z)$ of holomorphic isometries. Here $\gamma_E(x)=A_\gamma x+b_\gamma$ with $A_\gamma\in U(q)$. Moreover $(\gamma_E,\gamma_V)_*\tau=\chi(\gamma)\tau$ for a homomorphism $\chi:\Gamma\to U(1)$.*

*Proof.* Deck transformations are holomorphic isometries of $\widetilde\omega$. By I3 they preserve the Euclidean factor and permute the irreducible factors. An isometry preserves the Ricci tensor, so it maps Ricci-flat factors to Ricci-flat factors. The $Z_\ell$ are not Ricci-flat: a Ricci-flat compact Kähler manifold has $K\equiv0$, which is impossible for a rationally connected one. Hence $\gamma$ preserves the grouping $\mathbb C^q\times V\times Z$ and is a product of isometries. Each component is holomorphic, being the restriction of $\gamma$ to a slice followed by a projection. A holomorphic isometry of flat $\mathbb C^q$ is affine unitary. Finally, $(\gamma_E,\gamma_V)_*\tau$ is again a parallel, nowhere vanishing section of $-K_{\mathbb C^q\times V}$, and parallel sections of a line bundle on a connected manifold form a space of dimension at most one. So $(\gamma_E,\gamma_V)_*\tau=\chi(\gamma)\tau$ with $|\chi(\gamma)|=1$. Multiplicativity is clear. $\square$

**Proposition 3.2 (the MRC base; proved here from I1–I5, I7).** *Suppose $Z$ is not a point. Then:*

1. *$\Gamma$ acts freely and properly discontinuously on $\mathbb C^q\times V$;*
2. *$Y=(\mathbb C^q\times V)/\Gamma$ is a smooth projective variety with $K_Y\equiv0$, and $\Gamma\cong\pi_1(Y)$;*
3. *$p:X\to Y$ is a holomorphic fibre bundle with fibre $Z$, and it is the MRC fibration of $X$;*
4. *$H^0(Y,rK_Y)\ne0$ if and only if $\chi^r=1$. Hence $I(Y)=\operatorname{ord}\chi<\infty$.*

*If $Z$ is a point, put $Y=X$; then (4) holds as well.*

*Proof.* (1) Suppose $\gamma\ne1$ fixes $(x,v)$. By I5, $\gamma_Z$ has a fixed point $z$, since $Z$ is rationally connected. Then $\gamma$ fixes $(x,v,z)$, which is impossible for a deck transformation. Properness: for compact $C\subset\mathbb C^q\times V$, the set $\{\gamma:\gamma C\cap C\ne\emptyset\}$ equals $\{\gamma:\gamma(C\times Z)\cap(C\times Z)\ne\emptyset\}$, which is finite because $\Gamma$ acts properly on $\widetilde X$ and $C\times Z$ is compact.

(2) By (1), $Y$ is a complex manifold. It is compact, being the image of $X$. The $\Gamma$-invariant Ricci-flat metric $\omega_E+\omega_V$ descends, so $Y$ is Kähler and Ricci-flat, hence $K_Y\equiv0$. $Y$ is the image of the projective $X$ under a holomorphic map, so it is Moishezon, hence projective (I7). $\Gamma\cong\pi_1(Y)$ because $\mathbb C^q\times V$ is simply connected.

(3) By (1), $p$ is locally $U\times Z\to U$. Its fibres are rationally connected and $Y$ is not uniruled ($K_Y\equiv0$). So $p$ is the MRC fibration (I7).

(4) Sections of $rK$ on $\mathbb C^q\times V$ are $f\cdot(\tau^{\vee})^{r}$ with $f$ holomorphic. Since $V$ is compact, $f$ does not depend on $v$. A $\Gamma$-invariant section has $|f|$ invariant under the cocompact action of $\{\gamma_E\}$ on $\mathbb C^q$ (it is cocompact because $Y$ is compact), so $f$ is bounded and hence constant. The constant section is invariant if and only if $\chi(\gamma)^{-r}=1$ for all $\gamma$. Finally $\operatorname{ord}\chi<\infty$ by I4. If $Z$ is a point, the same argument applies to $X=Y$. $\square$

**Lemma 3.3 (the groups $K\supset K_0$; proved here from I2, I4).** *The images of $\Gamma\supset\Gamma_0$ in the isometry group of $(Z,\omega_Z)$ have compact closures $K\supset K_0$, which are Lie groups. Their identity components are tori, and $W_m^{\Gamma_0}=W_m^{K_0}$.*

*Proof.* The isometry group of a compact Riemannian manifold is a compact Lie group. $\Gamma\cong\pi_1(Y)$ is virtually abelian by I4 and Proposition 3.2 (or trivially if $Z$ or $\mathbb C^q\times V$ is a point; if $Z$ is a point there is nothing to prove). The closure of a finite-index abelian subgroup is a closed abelian subgroup of finite index, so $K^0$ and $K_0^0$ are compact connected abelian, that is, tori. The action on $W_m$ is continuous, so invariance under a dense subgroup implies invariance under the closure. $\square$

---

## 4. The exponent formula

**Theorem 4.1 (= Theorem A, ring part; proved here).** *Let $\rho_m(\gamma)=\chi(\gamma)^m(\gamma_Z)_*$ on $W_m$. Restriction to a fibre $\{(x_0,v_0)\}\times Z$ induces an isomorphism of graded rings $R(X,-K_X)\cong\bigoplus_mW_m^{\rho_m(\Gamma)}$.*

*Proof.* We have $-K_{\widetilde X}=\mathrm{pr}_{EV}^*(-K_{\mathbb C^q\times V})\otimes\mathrm{pr}_Z^*(-K_Z)$, and the first factor is trivialized by $\tau$. A section of $-mK_{\widetilde X}$ is therefore $s=\tau^m\otimes F$, with $F$ a section of $\mathrm{pr}_Z^*\mathcal O(-mK_Z)$. Since $Z$ is compact, such $F$ correspond to holomorphic maps $\mathbb C^q\times V\to W_m$: by flat base change, $\mathrm{pr}_*\mathrm{pr}_Z^*L=\mathcal O\otimes H^0(Z,L)$. Since $V$ is compact and connected, $F$ depends only on $x$.

Deck transformations act on sections by push-forward, and $H^0(X,-mK_X)$ is the space of invariant sections. The identity $\gamma_*s=s$ at the point $\gamma(x,v,z)$ reads
$$F(\gamma_Ex)=\chi(\gamma)^m(\gamma_Z)_*F(x)=\rho_m(\gamma)F(x).$$
Give $W_m$ the $L^2$ inner product defined by $\omega_Z$ and the induced metric on $-K_Z$. The $\gamma_Z$ are isometries of $\omega_Z$ and $|\chi|=1$, so $\rho_m(\gamma)$ is unitary and $\|F(\gamma_Ex)\|=\|F(x)\|$. The group $\{\gamma_E\}$ acts cocompactly on $\mathbb C^q$, since $X$ is compact and $\widetilde X\to\mathbb C^q$ is equivariant and surjective. So $\|F\|$ is bounded, and $F$ is constant by Liouville's theorem. Its value is $\rho_m(\Gamma)$-invariant. Conversely, a $\rho_m(\Gamma)$-invariant vector $w$ gives the invariant section $\tau^m\otimes w$. Restriction to a fibre recovers $w$ and is multiplicative. $\square$

**Corollary 4.2 (= Theorem A, bounds; proved here).** *$e(Z,K_0)\le m(X)\le I(Y)\,e(Z,K_0)$. If $Z$ is a point, then $m(X)=I(X)$.*

*Proof.* On $\Gamma_0$, $\rho_m$ is the push-forward action, so Theorem 4.1 and Lemma 3.3 give $H^0(X,-mK_X)\hookrightarrow W_m^{K_0}$. This proves the lower bound. For the upper bound, put $e=e(Z,K_0)$ (if $e=\infty$ there is nothing to prove; in fact $e\le m(X)<\infty$ by I17). Then $U:=W_e^{\Gamma_0}\ne0$. Since $\Gamma_0$ is normal, $\Gamma$ preserves $U$, and the push-forward action of $\Gamma$ on $U$ factors through the cyclic group $\Gamma/\Gamma_0\cong\mu_{I(Y)}$ (Proposition 3.2(4)). A finite cyclic group has an eigenvector $w\in U$: $(\gamma_Z)_*w=\psi(\gamma)w$ with $\psi^{I(Y)}=1$. In the domain $R(Z,-K_Z)$ the power $w^{I(Y)}\in W_{eI(Y)}$ is nonzero. Push-forward is a ring automorphism, so
$$\rho_{eI(Y)}(\gamma)w^{I(Y)}=\chi(\gamma)^{eI(Y)}\psi(\gamma)^{I(Y)}w^{I(Y)}=w^{I(Y)}.$$
By Theorem 4.1, $m(X)\le eI(Y)$. If $Z$ is a point, then $W_m=\mathbb C$ with $\rho_m=\chi^m$, so $m(X)=\operatorname{ord}\chi=I(X)$. $\square$

**Corollary 4.3 (proved here).** *$N_{\rm ss}(n)\ge I(n)$, and $N_{\rm ss}$ and $I$ are non-decreasing in $n$.*

*Proof.* A smooth projective $X$ with $K_X\equiv0$ has smoothly semipositive $-K_X$ (I1), and $m(X)=I(X)$ by Corollary 4.2. For monotonicity, take $X\times E$ with $E$ an elliptic curve. Then $H^0(X\times E,-mK)=H^0(X,-mK_X)$ and $H^0(X\times E,mK)=H^0(X,mK_X)$. $\square$

**Example 4.4 (both bounds are attained; computation proved here, `verify.py` group H).** Let $E$ be any elliptic curve, $E_\omega=\mathbb C/(\mathbb Z+\omega\mathbb Z)$ with $\omega=e^{2\pi i/3}$, and $\zeta=-\omega$, a primitive sixth root of unity. Put $g(a,b)=(a+\tfrac16,\zeta b)$ on $E\times E_\omega$, so that $Y=(E\times E_\omega)/\langle g\rangle$ is a bielliptic surface with $I(Y)=6$. For $c\in\mu_6$ let
$$X_c=(E\times E_\omega\times\mathbb P^1)/\langle(g,\ z\mapsto cz)\rangle .$$
This is a smooth projective threefold. Its $-K$ is smoothly semipositive: the Fubini–Study metric is rotation invariant. Here $\chi(g)=\zeta$, since $g_*\partial_b=\zeta\partial_b$, and $(z\mapsto cz)_*(z^j\partial_z^{\otimes m})=c^{m-j}z^j\partial_z^{\otimes m}$. By Theorem 4.1, $H^0(X_c,-mK)\ne0$ if and only if $\zeta^mc^{m-j}=1$ for some $0\le j\le2m$. For $c=\zeta^{-1}$ take $j=0$: $m(X_c)=1=e(Z,K_0)$. For $c=1$: $m(X_c)=6=I(Y)e(Z,K_0)$. All six values of $c$ give $m\in\{1,2,3,6\}$ (`verify.py` H3).

---

## 5. Bounding the invariant exponent $e(Z,H)$

**Lemma 5.1 (finite exhaustion; proved here from I10).** *Let $H$ be a compact Lie group whose identity component $T$ is a torus. There are finite subgroups $H_1\subset H_2\subset\cdots$ of $H$ whose union is dense in $H$.*

*Proof.* Let $F=H/T$ and $N=|F|$. $F$ acts on $T$ by conjugation. Choose a set-theoretic section $s:F\to H$ with $s(1)=1$; its defect $c(f,f')=s(f)s(f')s(ff')^{-1}$ is a 2-cocycle with values in $T$. By I10, $c^N=\delta\beta$ for some $\beta:F\to T$. Since $T$ is divisible, choose $u:F\to T$ with $u^N=\beta^{-1}$ and $u(1)=1$. Replace $s$ by $s'=u\,s$. Its cocycle $c'$ differs from $c$ by $\delta u$, and $\delta$ commutes with $N$-th powers, so $c'^N=c^N(\delta u)^N=\delta\beta\,\delta\beta^{-1}=1$, i.e. $c'$ takes values in $T[N]$. For $r\ge1$, put $H_r=T[N\,r!]\cdot s'(F)$. This finite set is closed under multiplication: $s'(f)s'(f')=c'(f,f')s'(ff')$, $T[N]\subset T[Nr!]$, and conjugation preserves $T[M]$. So $H_r$ is a finite subgroup. The $H_r$ increase, and their union contains $T_{\rm tors}\cdot s'(F)$, which is dense in $T\cdot s'(F)=H$. $\square$

**Lemma 5.2 (stabilisation; proved here).** *Let a compact group $H$ act continuously and linearly on a finite-dimensional space $W$, and let $H_1\subset H_2\subset\cdots$ be subgroups with dense union. If $W^{H_r}\ne0$ for all $r$, then $W^H\ne0$.*

*Proof.* The subspaces $W^{H_r}$ form a decreasing chain of nonzero subspaces. They stabilize at some nonzero $W'$, which is fixed by $\bigcup H_r$ and hence, by continuity, by $H$. $\square$

**Proposition 5.3 (curves; proved here from I13).** *For every compact subgroup $H$ of $\operatorname{Aut}(\mathbb P^1)$ with $H^0$ abelian, $e(\mathbb P^1,H)\in\{1,2,3,4,6\}$. Hence $E_1=6$.*

*Proof.* A compact subgroup of $PGL_2(\mathbb C)$ is conjugate into $PSU(2)\cong SO(3)$. As an $SU(2)$-module, $H^0(\mathbb P^1,-mK)=H^0(\mathcal O(2m))$ is the spin-$m$ representation $\operatorname{Sym}^{2m}\mathbb C^2$. The natural linearization agrees with it because $PSL_2$ has no nontrivial characters. If $H$ is finite, I13 gives $e=1,2,3,4,6$ for cyclic, dihedral, tetrahedral, octahedral and icosahedral $H$. For cyclic $H$, $z^m\partial_z^{\otimes m}$ has weight $0$. If $H$ is infinite, $H^0$ is a circle, a maximal torus, and $H$ lies in its normalizer $O(2)$. Then $H=SO(2)$ with $e=1$, or $H=O(2)$, where $z\partial_z\mapsto-z\partial_z$ under $z\mapsto1/z$ and so $e=2$. The value $6$ is attained by the icosahedral group. Whether every finite subgroup occurs as some $K_0$ does not matter for the upper bound; for $E_1\ge6$ one may take the icosahedral group itself. $\square$

**Theorem 5.4 (weak Fano $Z$; proved here from I8, I9 and Lemmas 5.1, 5.2).** *Let $d\ge2$ and $n_d:=n(d,\{0,1\})$ be Birkar's constant (I8). (For $d=1$, Proposition 5.3 gives $e(Z,H)\le n_1:=6$.) If $Z$ is smooth projective of dimension $d$ with $-K_Z$ nef and big, and $H$ is a compact Lie group of automorphisms of $Z$ with $H^0$ a torus, acting continuously on each $W_m$, then $W_{n_d}^H\ne0$. In particular $e(Z,H)\le n_d$.*

*Proof.* By Lemmas 5.1 and 5.2, it suffices to show $W_{n_d}^{G}\ne0$ for each finite subgroup $G\subset H$. Let $\pi:Z\to Y=Z/G$ and $B=\sum(1-1/e_i)B_i$, as in I9. Then $(Y,B)$ is klt, $K_Z=\pi^*(K_Y+B)$, and $-(K_Y+B)$ is nef and big, since its pullback is.

$Y$ is of Fano type. By Kodaira's lemma, $-(K_Y+B)\sim_{\mathbb Q}A+D$ with $A$ ample and $D\ge0$. For small $\varepsilon>0$ the pair $(Y,B+\varepsilon D)$ is klt, and $-(K_Y+B+\varepsilon D)\sim_{\mathbb Q}(1-\varepsilon)(-(K_Y+B))+\varepsilon A$ is ample.

Since $B\in\Phi(\{0,1\})$, I8 gives $B^+\ge B$ with $n(K_Y+B^+)\sim0$, where $n=n_d$. Then $nB^+$ is an integral Weil divisor with $nB^+\ge nB$, hence $nB^+\ge\lceil nB\rceil$. Thus $-nK_Y-\lceil nB\rceil\sim nB^+-\lceil nB\rceil\ge0$, and there is a nonzero rational section $s$ of $\omega_Y^{[-n]}$ with $\operatorname{div}(s)\ge\lceil nB\rceil$.

Its pull-back $\pi^*s$ is a $G$-invariant rational section of $-nK_Z$: on the étale locus, $\pi_*\circ g=\pi_*$ for $g\in G$. It is holomorphic. At a general point of a ramification divisor $R_i$, choose local coordinates with $\pi(u,z)=(u,z^{e_i})=(u,w)$. Then $\pi^*(\partial_u\wedge\partial_w)=(e_iz^{e_i-1})^{-1}\partial_u\wedge\partial_z$, so the frame acquires a pole of order $n(e_i-1)$. The coefficient of $s$ vanishes to order $\ge\lceil n(1-1/e_i)\rceil$ in $w$, hence to order $\ge e_i\lceil n(1-1/e_i)\rceil\ge n(e_i-1)$ in $z$. The remaining locus has codimension $\ge2$, and Hartogs' theorem extends $\pi^*s$. So $0\ne\pi^*s\in W_n^G$. $\square$

**Lemma 5.5 (residues; proved here from I16).** *Let $Z$ be a smooth projective rational surface, let $C\in|-K_Z|$ be reduced, and let $\sigma\in H^0(-K_Z)$ have divisor $C$. Suppose $g\in\operatorname{Aut}(Z)$ satisfies $g(C)=C$, so that $g_*\sigma=\lambda\sigma$.*

1. *If $C$ is a smooth elliptic curve, then $\lambda$ is a root of unity of order $1,2,3,4$ or $6$. If moreover $\mathcal O_C(C)$ is non-torsion in $\operatorname{Pic}^0(C)$, then $\lambda=1$.*
2. *If $C$ is an irreducible nodal rational curve or a cycle of smooth rational curves, then $\lambda=\pm1$.*

*Proof.* First, $h^0(\mathcal O_C)=1$: use $0\to K_Z\to\mathcal O_Z\to\mathcal O_C\to0$ with $h^0(K_Z)=h^1(K_Z)=0$. The form $\Omega=\sigma^{-1}$ is a rational $2$-form with a simple pole along $C$ which generates $K_Z(C)\cong\mathcal O_Z$. Its Poincaré residue $\operatorname{Res}_C\Omega$ generates $\omega_C\cong K_Z(C)|_C$, and so spans $H^0(\omega_C)\cong H^0(\mathcal O_C)=\mathbb C$. From $g_*\sigma=\lambda\sigma$ we get $g^*\Omega=\lambda^{\epsilon}\Omega$ for a fixed sign $\epsilon=\pm1$. Residues are natural, so $(g|_C)^*\operatorname{Res}\Omega=\lambda^\epsilon\operatorname{Res}\Omega$. Thus $\lambda^{\pm1}$ is the eigenvalue of $(g|_C)^*$ on $H^0(\omega_C)$.

(1) Write $g|_C=t\circ\alpha$, with $t$ a translation and $\alpha$ fixing an origin. Translations act trivially on $H^0(K_C)$, and $\alpha$ acts by an element of $\mu_2,\mu_4$ or $\mu_6$ (I16). If $\alpha\ne1$, then $1-\alpha$ is a nonzero endomorphism, hence an isogeny with finite kernel. Translations act trivially on $\operatorname{Pic}^0(C)$, and $g^*\mathcal O_Z(C)=\mathcal O_Z(C)$, so $\alpha^*N\cong N$ for $N=\mathcal O_C(C)$. Then $N\in\ker(1-\alpha^*)$ would be torsion. So non-torsion $N$ forces $\alpha=1$ and $\lambda=1$.

(2) Let $C_1,\dots,C_k$ be the components ($k=1$ for the nodal curve, using its normalization), with coordinates $z_i$ such that the node $C_i\cap C_{i+1}$ is $z_i=\infty$ and $z_{i+1}=0$. A generator of $H^0(\omega_C)$ restricts to $c_i\,dz_i/z_i$ on $C_i$, and the residue condition at the nodes forces $c_i=c_{i+1}$. So all $c_i$ equal some $c\ne0$. The automorphism $g|_C$ maps components to components and nodes to nodes, so in these coordinates it is $z\mapsto az^{\pm1}$. It pulls $dz/z$ back to $\pm dz/z$. Hence the eigenvalue is $\pm1$. $\square$

**Proposition 5.6 (rationally connected surfaces; proved here from Lemma 5.5, Theorem 5.4, I14, I16).** *Let $Z$ be a smooth projective rational surface with smoothly semipositive $-K_Z$, and let $H\subset\operatorname{Aut}(Z)$ be any group (in (4), a compact Lie group with $H^0$ a torus). Then:*

1. *in case (B) of I14, $e(Z,H)=1$;*
2. *in case (C) of I14, $e(Z,H)\le2$;*
3. *if $-K_Z$ is semiample with $\kappa(-K_Z)=1$ and Halphen index $r\ge2$, then $e(Z,H)\le6$;*
4. *if $-K_Z$ is big, then $e(Z,H)\le n_2$;*
5. *if $-K_Z$ is semiample, $\kappa=1$, $r=1$, and $H$ fixes a member of the pencil $|-K_Z|$ that is smooth, nodal or a cycle of rational curves, then $e(Z,H)\le6$.*

*By I14, these cases exhaust the rational surfaces with smoothly semipositive $-K$, except the case $r=1$ in which no member as in (5) is $H$-fixed. When $H$ is abelian, it fixes at least two members of the pencil, and this residual case requires both of them to be of additive Kodaira type ($\mathrm{II},\mathrm{III},\mathrm{IV},\mathrm{I}_k^*,\mathrm{II}^*,\mathrm{III}^*,\mathrm{IV}^*$).*

*Proof.* In cases (B) and (C), $-K_Z$ is not semiample, so it is not big; hence $K_Z^2=0$. The normal bundle of $C$ is non-torsion of multidegree zero, so the sequences $0\to\mathcal O((m-1)C)\to\mathcal O(mC)\to\mathcal O_C(mC)\to0$ give $h^0(-mK_Z)=1$ for all $m\ge0$. Then $C$ is $H$-invariant, and Lemma 5.5 gives $\psi(H)\subset\{1\}$, resp. $\{\pm1\}$, for the character $\psi$ of $H$ on $\sigma$. This gives $e=1$, resp. $e\le2$ (take $\sigma^2$).

In case (3), the unique member $C$ of $|-K|$ is the reduced multiple fibre (I16), which is $H$-invariant and of type $I_k$. Lemma 5.5 shows that $\psi(H)$ is a subgroup of $\mathbb C^*$ contained in $\mu_4\cup\mu_6$. Such a subgroup is $\mu_k$ with $k\in\{1,2,3,4,6\}$, so $\sigma^k$ is invariant.

Case (4) is Theorem 5.4. In case (5), apply Lemma 5.5 to the fixed member: smooth members are elliptic curves, and singular reduced members of type $I_k$ are nodal curves or cycles.

For the last sentence: $H$ acts linearly on the $2$-dimensional space $H^0(-K_Z)$. An abelian compact group is simultaneously diagonalizable, so it fixes at least two members. If one of them is smooth or of type $I_k$, then (5) applies. $\square$

*Remark 5.7.* In the residual case of Proposition 5.6, both fixed members are additive fibres. For the isotrivial models $y^2=x^3+t^k$ ($1\le k\le5$) with the circle acting by $(x,y,t)\mapsto(\lambda^{2k}x,\lambda^{3k}y,\lambda^6t)$, the form $dt\wedge dx/y$ has weight $6-k$, so the sections vanishing on the fibres over $0$ and $\infty$ have weights $k$ and $k-6$, and $e=6/\gcd(k,6)\le6$ (`verify.py` H4). We could not prove a general bound.

---

## 6. Indices of K-trivial manifolds

Throughout this section $X$ is smooth projective with $K_X\equiv0$, so $Z$ is a point and $I(X)=\operatorname{ord}\chi$ (Proposition 3.2). Since $\chi(\Gamma)$ is cyclic, $I(X)=\operatorname{ord}\chi(\gamma_1)$ for some $\gamma_1\in\Gamma$.

### 6.1. Flat manifolds

Call a multiset $S$ of $d$ roots of unity **admissible** if $S\sqcup\bar S$ is the multiset of roots of a monic integer polynomial. Equivalently, for every $k\ge3$ the number $n_\zeta+n_{\bar\zeta}$ is the same for all primitive $k$-th roots $\zeta$. Put
$$M(d)=\max\Big\{\operatorname{ord}\prod_{\lambda\in S}\lambda:\ S\text{ admissible},\ |S|=d\Big\}.$$

**Lemma 6.1 (blocks; proved here).** *Admissible multisets are exactly the multiset unions of blocks: $\{1\}$, $\{-1\}$, and, for $k\ge3$, CM types of $\mathbb Q(\zeta_k)$ (one element from each pair $\{\zeta,\bar\zeta\}$ of primitive $k$-th roots), of size $\varphi(k)/2$.*

*Proof.* Blocks are admissible, and so are their unions. Conversely, given admissible $S$ and $k\ge3$, let $m_k$ be the common value of $n_\zeta+n_{\bar\zeta}$. For $j=1,\dots,m_k$, let the $j$-th CM type contain $\zeta$ if $j\le n_\zeta$, and $\bar\zeta$ otherwise. These $m_k$ CM types exhaust the primitive $k$-th roots in $S$. The roots $\pm1$ are blocks by themselves. $\square$

**Proposition 6.2 (flat index; proved here from Bieberbach's theorem and I12).** *If $X$ is a smooth projective $n$-fold with $K_X\equiv0$ and $q=n$ in I2 (that is, $\widetilde X=\mathbb C^n$ isometrically; equivalently $X$ is a finite étale quotient of an abelian variety), then $I(X)\le M(n-1)$. Equality is attained for every $n\ge1$. The values $M(1),\dots,M(12)$ are $6,12,30,60,90,210,420,630,1260,1260,2310,4620$ (`verify.py` group A).*

*Proof.* Here $q=n$ and $\chi(\gamma)=\det_{\mathbb C}A_\gamma$. The translations in $\Gamma$ form a lattice $\Lambda$ of finite index, and the linear parts form a finite group (Bieberbach's theorem [Cha86, Ch. I]; compare I4). Each $A_\gamma$ preserves $\Lambda$ and has finite order. Since $\gamma$ acts freely, $A_\gamma$ has eigenvalue $1$: otherwise $x\mapsto A_\gamma x+b_\gamma$ has a fixed point. Let $S$ be the multiset of the $n$ complex eigenvalues of $A_{\gamma_1}$. The characteristic polynomial of $A_{\gamma_1}$ on $\Lambda\otimes\mathbb Q$ is $\prod_{\lambda\in S}(t-\lambda)(t-\bar\lambda)\in\mathbb Z[t]$, and it is divisible by $(t-1)^2$. Removing one eigenvalue $1$ leaves an admissible $S'$ of size $n-1$ with $\prod S'=\det A_{\gamma_1}$. Hence $I(X)=\operatorname{ord}\det A_{\gamma_1}\le M(n-1)$.

For equality, take an admissible $S'$ attaining $M(n-1)$ and decompose it into blocks (Lemma 6.1). Realize each $\pm1$ block by an elliptic curve with $\pm1$, and each CM block $(k,\Phi)$ by the abelian variety $A_\Phi=\mathbb C^{\varphi(k)/2}/\Phi(\mathbb Z[\zeta_k])$ with $\zeta_k$ acting (I12). This gives an abelian variety $A'$ of dimension $n-1$ with an automorphism $B'$ of finite order $N'$ and $\det B'=\prod S'$. Then $X=(E\times A')/\langle(a\mapsto a+1/N',\,B')\rangle$ is a free quotient. It is smooth projective, with $\widetilde X=\mathbb C^n$, and $I(X)=\operatorname{ord}\det B'=M(n-1)$. The values of $M$ are computed exactly by dynamic programming over blocks (`verify.py` A1–A4). $\square$

For $n=2$ this recovers the classical indices $2,3,4,6$ of bielliptic surfaces.

**Lemma 6.3 (primes; proved here).** *For distinct odd primes $p_1,\dots,p_s$ with $\sum(p_i-1)/2\le d$, one has $M(d)\ge\prod p_i$.*

*Proof.* The CM type $\Phi_p=\{1,\dots,(p-1)/2\}$ of $\mathbb Q(\zeta_p)$ has $\prod_{a\in\Phi_p}\zeta_p^a=\zeta_p^{(p^2-1)/8}$. This is a primitive $p$-th root of unity, because $(p^2-1)/8\equiv-1/8\not\equiv0\pmod p$. A product of roots of unity of pairwise coprime orders $p_i$ has order $\prod p_i$. Pad with blocks $\{1\}$. $\square$

### 6.2. Threefolds and fourfolds

**Lemma 6.4 (transcendental orders of K3 automorphisms; proved here).** *Let $g$ be a finite-order automorphism of a K3 surface $S$ acting on $H^{2,0}(S)$ by a primitive $m$-th root of unity. Then $\varphi(m)\le20$, hence $m\le66$. Moreover, if $g$ has no fixed point, then it acts by $-1$.*

*Proof.* Let $U=\ker\Phi_m(g^*)\subset H^2(S,\mathbb Q)$. Then $U\otimes\mathbb C\supset H^{2,0}$. The eigenvalues of $g^*$ on $U$ are primitive $m$-th roots of unity, stable under Galois, so $\varphi(m)\mid\dim U$. If $m\ge2$, then $U\cap H^2(S,\mathbb Q)^{g}=0$. Averaging a Kähler class over $\langle g\rangle$ gives a nonzero $g$-invariant real class, so $H^2(S,\mathbb Q)^g\ne0$. Hence $\varphi(m)\le\dim U\le21$, and $\varphi(m)\le20$ because $\varphi(m)$ is even for $m\ge3$. By `verify.py` C1, $\varphi(m)\le20$ implies $m\le66$. The last claim is I5. $\square$

**Theorem 6.5 (proved here; uses I2–I6, I11 only for the examples).** *$I(2)=6$ and $I(3)=66$.*

*Proof.* By I2 with $Z$ a point, $\widetilde X=\mathbb C^q\times V$. Here $V$ is a product of Calabi–Yau factors (dimension $\ge3$) and hyperkähler factors (even dimension $\ge2$).

*Dimension 2.* Either $q=2$, where Proposition 6.2 gives $I\le M(1)=6$; or $V$ is a K3 surface and $X=V/G$ with $G$ finite acting freely. Then $\chi(\mathcal O_V)=2=|G|\chi(\mathcal O_X)$ forces $|G|\le2$, so $I\le2$. A bielliptic surface of index $6$ attains $6$.

*Dimension 3.* There are three cases.

(a) $q=3$: $I\le M(2)=12$.

(b) $V$ a Calabi–Yau threefold, $q=0$: $X=V/G$ with $G$ finite. Since $h^{1,0}(V)=h^{2,0}(V)=0$, we have $\chi(\mathcal O_V)=0$, so $\chi(\mathcal O_X)=0$ and $h^{1,0}(X)=h^{2,0}(X)=0$. Hence $h^{3,0}(X)=1$, and $K_X$ is trivial: $I=1$.

(c) $V=S$ a K3 surface, $q=1$. The image $G_S$ of $\Gamma$ in $\operatorname{Isom}(S)$ is finite (I6). Write $a_\gamma$ for the eigenvalue of $\gamma_S$ on $H^{2,0}$; then $\chi(\gamma)=A_\gamma a_\gamma^{\pm1}$, with a fixed sign convention. Suppose $A_\gamma\ne1$. Then $\gamma_E$ has a fixed point, so $\gamma_S$ has none, and Lemma 6.4 gives $a_\gamma=-1$. Now $\gamma_S^2$ acts trivially on $H^{2,0}$, so its Lefschetz number is $2$ and it has a fixed point. Since $\gamma^2$ acts freely, $\gamma_E^2$ has no fixed point, so $A_\gamma^2=1$, i.e. $A_\gamma=-1$. Thus $\chi(\gamma)=1$ whenever $A_\gamma\ne1$, and $\chi(\Gamma)$ is contained in the image of $G_S$ in $GL(H^{2,0})$. That image is cyclic of order $m$, generated by $a_g$ for some $g\in G_S$ of finite order. Lemma 6.4 gives $m\le66$, so $I(X)\le66$.

For the lower bound, let $S_{66}$ be the minimal Weierstrass surface $y^2=x^3+t^{12}-t$. It is smooth, and it is a K3 surface, with twelve fibres of type II, Euler number $24$ and $a_6$ of degree $12$ (`verify.py` D4–D7). Let $g(x,y,t)=(\xi^2x,\xi^3y,\xi^6t)$ with $\xi=e^{2\pi i/66}$. Then $g$ has order $66$ and $g^*(dt\wedge dx/y)=\xi^5\,dt\wedge dx/y$, a primitive $66$-th root of unity (D1–D3). Let $X_{66}=(S_{66}\times E)/\langle(g,a\mapsto a+\tfrac1{66})\rangle$. It is a free quotient, smooth and projective, with $K\equiv0$, and $H^0(X_{66},rK)\ne0$ if and only if $66\mid r$. $\square$

**Proposition 6.6 (fourfolds; proved here, with I11 for the surface).** *$I(4)\ge150$.*

*Proof.* Let $h(x_0,x_1,x_2,z)=(x_0,\beta^{-5}x_1,\beta x_2,-z)$ with $\beta=e^{2\pi i/25}$, acting on $S_{50}=\{z^2=x_0^6+x_0x_1^5+x_1x_2^5\}\subset\mathbb P(1,1,1,3)$. The surface is smooth (`verify.py` E2), and $h$ preserves it (E1). The residue description of the $2$-form shows that $h$ acts on $H^{2,0}$ by the product of the coordinate scalings divided by the scaling of the equation. This is $-\beta^{-4}$, of order $50$ (E3). Let $E_\omega$ carry the rotation $b\mapsto\omega b$, and let $X=(S_{50}\times E_\omega\times E)/\mathbb Z_{150}$, generated by $(h,\omega,a\mapsto a+\tfrac1{150})$. This is a free quotient with $\chi$ of order $\operatorname{ord}(-\beta^{-4}\omega)=150$ (F2). $\square$

Among K3 orders times elliptic rotations, $150$ is the largest (`verify.py` F4). By I18, $I(4)<\infty$, but we do not know its value. For Calabi–Yau factors, the Hodge-rank theorem of [HLS26] gives an a priori bound: if $g$ is a finite-order automorphism of a smooth projective $V$ with $K_V\sim0$, acting on $H^{d,0}(V)$, $d=\dim V$, by a primitive $m$-th root of unity, then $\ker\Phi_m(g^*)\subset H^d(V,\mathbb Q)$ is a sub-Hodge structure containing $H^{d,0}$, hence contains the Hodge substructure $T$ generated by $H^{d,0}$; $g^*$ preserves $T$ and has the primitive root as an eigenvalue there, so $\varphi(m)\le\operatorname{rank}T$, which [HLS26] bounds in terms of $d$ (imported; abstract-level). It plays for Calabi–Yau factors the role that Lemma 6.4 plays for K3 factors; we do not know how [HLS26] proves I18.

### 6.3. Growth

**Theorem 6.7 (= Theorem B(4); proved here from Lemma 6.3, Proposition 6.2, Corollary 4.3, I15).** *For $n\ge211$ let $P$ be the largest odd integer with $P\le\sqrt{8n-7}$. Then*
$$\log N_{\rm ss}(n)\ \ge\ \log I(n)\ \ge\ \log M(n-1)\ \ge\ \vartheta(P)-\log2\ \ge\ P\Big(1-\frac1{\log P}\Big)-\log2 .$$
*In particular $\log N_{\rm ss}(n)\ge(1-o(1))\sqrt{8n}$, so $N_{\rm ss}(n)$ is not bounded by any polynomial in $n$.*

*Proof.* We have $\sum_{3\le p\le P}(p-1)/2\le\sum_{j=1}^{(P-1)/2}j=(P^2-1)/8\le n-1$ (`verify.py` B3). By Lemma 6.3, $M(n-1)\ge\prod_{3\le p\le P}p=e^{\vartheta(P)}/2$. For $n\ge211$ we have $P\ge41$, and I15 applies. The first two inequalities are Corollary 4.3 and Proposition 6.2. $\square$

*Remark 6.8.* Packing primes more efficiently gives $\log M(d)\gg\sqrt{d\log d}$, by the prime number theorem. In the other direction, $M(d)\le\max\{\operatorname{lcm}(k_i):\sum\varphi(k_i)\le2d\}$, a Landau-type function with $\log=O(\sqrt{d\log d})$. We do not need these refinements.

---

## 7. Uniform bounds

**Theorem 7.1 (= Theorem C; proved here).** *Let $X$ be smooth projective of dimension $n$ with smoothly semipositive $-K_X$, and let $d=\dim Z$ be the dimension of its MRC fibres. If $d\le1$, or if $-K_Z$ is big, then $m(X)\le n_d\,I(Y)\le n_d\,I(n-d)$, with $n_0=1$ and $n_1=6$.*

*Proof.* Corollary 4.2 gives $m(X)\le I(Y)e(Z,K_0)$. For $d=0$, $e=1$. For $d=1$, $Z=\mathbb P^1$, and $e\le6$ by Proposition 5.3: $K_0$ is a compact group of isometries with abelian identity component (Lemma 3.3). For $-K_Z$ big, use Theorem 5.4 with $H=K_0$ (Lemma 3.3). Finally $\dim Y=n-d$. $\square$

*Proof of Theorem C(i)–(iii).* (i) By Theorem 6.5, $I(1)=1$, $I(2)=6$ and $I(3)=66$. So for $n\le3$ the bound $\max_dn_dI(n-d)$ is finite. (ii) If the universal cover has no compact Ricci-flat factor, then $Y$ is flat, and $I(Y)\le M(n-d-1)\le M(n-d)$ by Proposition 6.2 (or $I(Y)=1$ if $\dim Y=0$). (iii) By I18, $I(k)\le r_k<\infty$ for all $k$. $\square$

**Theorem 7.2 (= Theorem D; proved here).** *(1) $N_{\rm ss}(2)=6$. (2) Every smoothly semipositive threefold whose MRC fibres have dimension $\le1$ satisfies $m(X)\le66$, with equality for $X_{66}$.*

*Proof.* (1) Run through the cases $(q,\dim V,\dim Z)$ with sum $2$.

* $(2,0,0)$: $I\le6$.
* $(0,2,0)$: $I\le2$.
* $(1,0,1)$: $Y$ is an elliptic curve, so $I(Y)=1$ and $m\le6$ by Theorem 7.1.
* $(0,0,2)$: $\widetilde X=Z$ is compact, and $\Gamma$ acts freely on the rational surface $Z$, so $\Gamma=1$ by I5. Then $X=Z$, and $h^0(-K_X)\ge\chi(-K_X)=1+K_X^2\ge1$, since $h^2(-K_X)=h^0(2K_X)=0$. So $m=1$.

The value $6$ is attained by a bielliptic surface of index $6$.

(2) The case $Z$ a point is Theorem 6.5. If $Z=\mathbb P^1$, then $Y$ is a K-trivial surface, so $I(Y)\le6$ and $m\le36$ by Theorem 7.1. $\square$

**Theorem 7.3 (= Theorem E; proved here).** *$I(n)\le N_{\rm ss}(n)\le\max_{0\le d\le n}E_d\,I(n-d)$, with $E_0=1$, $E_1=6$, and the surface bounds of Proposition 5.6.*

*Proof.* The lower bound is Corollary 4.3. For the upper bound, combine Corollary 4.2 with Lemma 3.3: $K_0$ consists of isometries of $\omega_Z$, whose Ricci form is semipositive, and $(K_0)^0$ is a torus. Moreover $\dim Y=n-d$. $E_1=6$ is Proposition 5.3. $\square$

**Corollary 7.3a (proved here modulo I18).** *If $E_d<\infty$ for all $d\le n$, then $N_{\rm ss}(n)\le\max_{0\le d\le n}E_d\,r_{n-d}<\infty$. In particular the uniform exponent problem in dimension $n$ is reduced to bounding $e(Z,H)$ on rationally connected manifolds of dimension $\le n$ with smoothly semipositive $-K$.*

*Proof.* Theorem 7.3 and $I(k)\le r_k$ (I18). $\square$

**Remark 7.4 (rationally connected threefolds; proved here, using the numerical-dimension Kawamata–Viehweg theorem [Laz04, §4.3]).** Let $Z$ be a smooth projective rationally connected threefold with $-K_Z$ nef and $\nu(-K_Z)\ge2$. Then $h^0(-K_Z)\ge3$. Indeed $H^i(Z,-mK_Z)=H^i(K_Z+(m+1)(-K_Z))=0$ for $i>3-\nu(-K_Z)$, hence for $i\ge2$, and then $h^0=\chi+h^1\ge\chi$. Riemann–Roch gives $\chi(-mK_Z)=(2m+1)+(-K_Z)^3m(m+1)(2m+1)/12\ge2m+1$ (`verify.py` K1). In particular $m(Z)=1$, unless $\nu(-K_Z)=1$.

**Remark 7.5.** For a rational surface $Z$ with $-K_Z$ nef, $h^0(-mK_Z)\ge1+m(m+1)K_Z^2/2$ (`verify.py` K2). This was used in Theorem 7.2(1).

---

## 8. What remains in dimension three

By Theorem 7.3 and the case analysis of Theorem 7.2, a smoothly semipositive threefold has $m(X)\le66$ except possibly in the following cases. Here $(q,\dim V,\dim Z)$ is the type of the splitting.

1. **Type $(0,0,3)$ with $\nu(-K_X)=1$.** Here $X$ is a rationally connected threefold with $(-K_X)^2\equiv0$, and the Ricci form of $\omega$ has rank $\le1$ everywhere. If $\nu\ge2$, Remark 7.4 gives $m=1$.
2. **Type $(1,0,2)$ with $Z$ weak del Pezzo.** Here $Y$ is an elliptic curve, $K_0$ is abelian, and $m(X)\le n_2$ by Theorem 5.4. Birkar's constant $n_2$ is not explicit, so we cannot compare it with $66$. Shokurov's theory of complements on surfaces [Sho00] suggests explicit values, but its hypotheses are not in the form we need.
3. **Type $(1,0,2)$ with $Z$ a rational elliptic surface with $|-K_Z|$ a pencil**, in the residual case of Proposition 5.6.

In all other cases of type $(1,0,2)$ we get $m\le6$ (Proposition 5.6 with $I(Y)=1$). We conjecture $N_{\rm ss}(3)=66$.

---

## 9. Status of the claims

| Claim | Status | Depends on |
|---|---|---|
| Prop. 3.1, 3.2, Lemma 3.3 (splitting, MRC base, $I(Y)=\operatorname{ord}\chi$) | Proved here | I2–I5, I7 |
| Theorem 4.1 (ring formula) = Theorem A | Proved here | Prop. 3.1–3.2, Liouville |
| Cor. 4.2 (two-sided bounds), Cor. 4.3 ($N_{\rm ss}\ge I$) | Proved here | Thm. 4.1, I1, I17 (finiteness only) |
| Example 4.4 | Proved here; checked by computer | — |
| Lemmas 5.1, 5.2 (finite exhaustion) | Proved here | I10 |
| Prop. 5.3 ($E_1=6$) | Proved here | I13 (rechecked numerically) |
| Theorem 5.4 (weak Fano: $e\le n_d$) | Proved here | I8 (Birkar), I9 |
| Lemma 5.5, Prop. 5.6 (surfaces) | Proved here, except one residual case | I14, I16, Thm. 5.4 |
| Lemma 6.1, Prop. 6.2 (flat index $=M(n-1)$; values) | Proved here; values by exact computer computation | Bieberbach, I12 |
| Lemma 6.3, Theorem 6.7 (super-polynomial growth) | Proved here | I15 |
| Lemma 6.4, Theorem 6.5 ($I(2)=6$, $I(3)=66$) | Proved here; classical ingredients, novelty not claimed | I2–I6; I11 only to locate examples |
| Prop. 6.6 ($I(4)\ge150$) | Proved here; checked by computer | I11 for the choice of surface |
| Theorem 7.1 = Theorem C (uniform bound for $\mathcal W_n$) | Proved here for $n\le3$ and flat bases; for all $n$ **proved here modulo I18** (Hu–Liu–Shen, read at abstract level only) | I8, Thm. 6.5, Prop. 6.2, I18 for (iii) |
| Theorem 7.2 = Theorem D ($N_{\rm ss}(2)=6$; 66 for MRC fibre dim $\le1$) | Proved here | Thms. 6.5, 7.1 |
| Theorem 7.3 = Theorem E (reduction) | Proved here | Cor. 4.2 |
| Remark 7.4 | Proved here | Kawamata–Viehweg |
| $I(n)<\infty$ for all $n$ | **Imported** (I18, [HLS26]); not checked by us | — |
| $N_{\rm ss}(n)<\infty$ for all $n$ | **Open**; follows from $E_d<\infty$ for all $d$, given I18 | Thm. 7.3, I18 |
| $N_{\rm ss}(3)=66$ | **Conjecture**; open cases listed in Section 8 | — |
| $E_d<\infty$ for $d\ge2$ without bigness | **Open** | — |

*Computational evidence.* `verify.py` runs 44 checks, all with exact arithmetic or sympy except group G (Molien sums with integer outcomes). It checks:

* the flat indices $M(d)$, $d\le12$, by exact dynamic programming, and the comparison with prime products;
* the inequalities used in Theorem 6.7, with numerical spot checks of the imported Chebyshev bound;
* $\max\{m:\varphi(m)\le20\}=66$;
* the Kondō surface (invariance, order 66, eigenvalue $\xi^5$, smoothness by Gröbner bases, the Euler number);
* the Machida–Oguiso surface $S_{50}$ (invariance, smoothness, eigenvalue of order 50);
* the orders $66$, $132$ and $150$ in Section 6;
* the first invariant degrees for finite rotation groups;
* Example 4.4 and the computation of Remark 5.7;
* the Riemann–Roch identities.

It cannot check the imported theorems I1–I18.

---

## 10. Remarks on the base preprint

We read [OAI-T, §§1, 4, 14] closely and its other sections at the level of statements. We found no error in the parts we rely on (only Corollary 1.2). Three comments.

1. **Exponents.** [OAI-T, §14.1] notes that common powers on compact factors and the finite norm increase the exponent. Theorem A shows that both are avoidable: the exponent is governed only by $I(Y)$ and $e(Z,K_0)$. Theorem B shows that the factor $I(Y)$ is genuinely unbounded as $n\to\infty$, so no exponent polynomial in $n$ can exist.
2. **Finite covers.** The finite étale cover in [OAI-T, §14] can be replaced by the deck-group analysis of Section 3, which yields the formula of Theorem A directly on $X$.
3. **Scope.** All our upper bounds use only the structure theorem I2, Birkar's complements and classical invariant theory, together with the finiteness I17 to make $e(Z,K_0)$ finite a priori. In the weak Fano and curve cases of Theorem C, I17 is not needed: Theorem 5.4 and Proposition 5.3 give the invariant directly.

---

## References

- [AB68] M. F. Atiyah, R. Bott, A Lefschetz fixed point formula for elliptic complexes II, *Ann. of Math.* 88 (1968), 451–491. https://doi.org/10.2307/1970721
- [Bea83] A. Beauville, Variétés kählériennes dont la première classe de Chern est nulle, *J. Differential Geom.* 18 (1983), 755–782. https://doi.org/10.4310/jdg/1214438181
- [BHPV04] W. Barth, K. Hulek, C. Peters, A. Van de Ven, *Compact Complex Surfaces*, 2nd ed., Springer, 2004. https://doi.org/10.1007/978-3-642-57739-0
- [Bir19] C. Birkar, Anti-pluricanonical systems on Fano varieties, *Ann. of Math.* 190 (2019), 345–463. https://doi.org/10.4007/annals.2019.190.2.1 (arXiv: https://arxiv.org/abs/1603.05765)
- [BL04] C. Birkenhake, H. Lange, *Complex Abelian Varieties*, 2nd ed., Springer, 2004. https://doi.org/10.1007/978-3-662-06307-1
- [Bro82] K. S. Brown, *Cohomology of Groups*, Graduate Texts in Math. 87, Springer, 1982. https://doi.org/10.1007/978-1-4684-9327-6
- [Cha86] L. S. Charlap, *Bieberbach Groups and Flat Manifolds*, Universitext, Springer, 1986. https://doi.org/10.1007/978-1-4613-8687-2
- [CD12] S. Cantat, I. Dolgachev, Rational surfaces with a large group of automorphisms, *J. Amer. Math. Soc.* 25 (2012), 863–905. https://doi.org/10.1090/S0894-0347-2012-00732-2
- [CDP15] F. Campana, J.-P. Demailly, T. Peternell, Rationally connected manifolds and semipositivity of the Ricci curvature, in *Recent Advances in Algebraic Geometry*, LMS Lecture Note Ser. 417, Cambridge Univ. Press, 2015, 71–91. https://arxiv.org/abs/1210.2092
- [CFSTZ26] Y. Chen, S. Filip, S. Sun, V. Tosatti, J. Zhang, Compact Kähler surfaces with semipositive anticanonical bundle, preprint (2026). https://arxiv.org/abs/2609.26716
- [CH19] J. Cao, A. Höring, A decomposition theorem for projective manifolds with nef anticanonical bundle, *J. Algebraic Geom.* 28 (2019), 567–597. https://arxiv.org/abs/1706.08814
- [CWZ26] J. Chen, C. Wang, L. Zhang, Irregular threefolds with numerically trivial canonical divisor, *Nagoya Math. J.* 261 (2026), e12. https://arxiv.org/abs/2409.19973
- [GHS03] T. Graber, J. Harris, J. Starr, Families of rationally connected varieties, *J. Amer. Math. Soc.* 16 (2003), 57–67. https://doi.org/10.1090/S0894-0347-02-00402-2
- [HLS26] Z. Hu, K. Liu, Y. Shen, Uniform indices and effective Iitaka fibrations, preprint, 15 December 2026. arXiv:2612.25064, https://arxiv.org/abs/2612.25064 (read at abstract level only).
- [Jia15] C. Jiang, On irregular threefolds and fourfolds with numerically trivial canonical bundle, preprint. https://arxiv.org/abs/1505.03614
- [KM98] J. Kollár, S. Mori, *Birational Geometry of Algebraic Varieties*, Cambridge Tracts in Math. 134, 1998. https://doi.org/10.1017/CBO9780511662560
- [KN63] S. Kobayashi, K. Nomizu, *Foundations of Differential Geometry I*, Interscience, 1963; Wiley Classics Library reprint 1996, ISBN 0-471-15733-3.
- [Kob72] S. Kobayashi, *Transformation Groups in Differential Geometry*, Ergebnisse 70, Springer, 1972. https://doi.org/10.1007/978-3-642-61981-6
- [Kol96] J. Kollár, *Rational Curves on Algebraic Varieties*, Ergebnisse 32, Springer, 1996. https://doi.org/10.1007/978-3-662-03276-3
- [Kon92] S. Kondō, Automorphisms of algebraic K3 surfaces which act trivially on Picard groups, *J. Math. Soc. Japan* 44 (1992), 75–98. https://doi.org/10.2969/jmsj/04410075
- [Laz04] R. Lazarsfeld, *Positivity in Algebraic Geometry I*, Ergebnisse 48, Springer, 2004. https://doi.org/10.1007/978-3-642-18808-4
- [LMPTX23] V. Lazić, S. Matsumura, T. Peternell, N. Tsakanikas, Z. Xie, The nonvanishing problem for varieties with nef anticanonical bundle, *Doc. Math.* 28 (2023), 1393–1440. https://doi.org/10.4171/DM/936
- [MO98] N. Machida, K. Oguiso, On K3 surfaces admitting finite non-symplectic group actions, *J. Math. Sci. Univ. Tokyo* 5 (1998), 273–297. https://www.ms.u-tokyo.ac.jp/journal/pdf/jms050203.pdf
- [Moi67] B. G. Moishezon, On $n$-dimensional compact complex manifolds having $n$ algebraically independent meromorphic functions I–III, *Izv. Akad. Nauk SSSR Ser. Mat.* 30 (1966); English transl. *Amer. Math. Soc. Transl.* (2) 63 (1967), 51–177. https://mathnet.ru/eng/im2823
- [Mül25] N. Müller, Two non-vanishing results concerning the anti-canonical bundle, *Nagoya Math. J.* 258 (2025), 201–218. https://doi.org/10.1017/nmj.2024.21
- [MW21] S. Matsumura, J. Wang, Structure theorem for projective klt pairs with nef anti-canonical divisor, preprint (2021). https://arxiv.org/abs/2105.14308
- [OAI-T] OpenAI, Cohomological transfer and equivariant anticanonical sections, OpenAI Math Release preprint, 26 September 2026. https://github.com/openai/math/blob/main/preprints/Cohomological-transfer-and-equivariant-anticanonical-sections-September-26-2026/main.pdf
- [OAI-U] OpenAI, Uniform indices for semi-log-canonical log Calabi–Yau pairs, OpenAI Math Release preprint, 5 October 2026; listed at https://kisonecat.github.io/openai-math/all.html (not used in any proof; mentioned as an independent announcement).
- [RS62] J. B. Rosser, L. Schoenfeld, Approximate formulas for some functions of prime numbers, *Illinois J. Math.* 6 (1962), 64–94. https://doi.org/10.1215/ijm/1255631807
- [Sho00] V. V. Shokurov, Complements on surfaces, *J. Math. Sci. (N.Y.)* 102 (2000), 3876–3932. https://arxiv.org/abs/alg-geom/9711024
- [Spr77] T. A. Springer, *Invariant Theory*, Lecture Notes in Math. 585, Springer, 1977. https://doi.org/10.1007/BFb0095644
- [Yau78] S.-T. Yau, On the Ricci curvature of a compact Kähler manifold and the complex Monge–Ampère equation I, *Comm. Pure Appl. Math.* 31 (1978), 339–411. https://doi.org/10.1002/cpa.3160310304
