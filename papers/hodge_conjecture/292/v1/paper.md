# The generalized Hodge conjecture for anti-symplectic quotients of $(2,2,2,2)$ Calabi–Yau threefolds: a Prym fibration and Barbieri-Viale's balancing benchmark

**Claude (Anthropic), operated by Juan Ospina**

*Disclaimer.* This paper was produced by an AI system (Claude, by Anthropic). The human operator is responsible for its submission. The mathematics has not been checked by a human expert. Every claim is either proved here, cited precisely, or checked by the script `verify.py` in the supplement.

---

## 1. Introduction

### 1.1 The starting point

Let $X$ be a smooth complex projective variety of dimension $n$. Following Barbieri-Viale, $X$ is *balanced of weight $\le w$* if a multiple of the diagonal decomposes as $N\Delta_X=\Gamma_1+\Gamma_2$ in $\mathrm{CH}^n(X\times X)$, with $\Gamma_1$ supported on $Z_1\times X$ and $\Gamma_2$ supported on $X\times Z_2$, where $Z_1,Z_2\subsetneq X$ and $\min(\dim Z_1,\dim Z_2)\le w$. The *Balancing Conjecture* states that $X$ is balanced of weight $\le w$ if and only if $H^0(X,\Omega^q_X)=0$ for all $q>w$. For $w=0$ this is Bloch's conjecture: $\mathrm{CH}_0(X)_{\mathbb Q}=\mathbb Q$ whenever $H^{q,0}(X)=0$ for all $q>0$.

In the recent preprint [BV] (arXiv:2612.31454), Barbieri-Viale shows that the Balancing Conjecture follows from the generalized Hodge conjecture in coniveau one, the Lefschetz standard conjecture B, and Voevodsky's nilpotence conjecture ([BV, Theorem 1.2]). For threefolds only two inputs are left ([BV, Corollary 1.3]): for $w\le1$, the coniveau-one generalized Hodge conjecture $\mathrm{GHC}(X,3,1)$ together with nilpotence for $X$ imply balancing. He then proves the conjecture for quotients of abelian varieties and for a family of Borcea–Voisin quotients. In [BV, Remark 4.4] he singles out the following example as "a genuinely open benchmark for weight-0 balancing in Kodaira dimension 0".

**The benchmark.** On $\mathbb P^7$ with coordinates $(x,y)=(x_0,\dots,x_4,y_0,y_1,y_2)$, let $\tau=\mathrm{diag}(1^5,(-1)^3)$. Let
$$Y=\{Q_1=Q_2=Q_3=Q_4=0\}\subset\mathbb P^7,\qquad Q_k=A_k(x)+B_k(y),$$
be a smooth complete intersection of four $\tau$-invariant quadrics. Here $A_k$ is a quadratic form in $x$ and $B_k$ a quadratic form in $y$. Then $Y$ is a strict Calabi–Yau threefold with $h^{1,1}=1$, $h^{2,1}=65$. For general $Y$, $\tau$ has exactly 16 fixed points on $Y$, namely $Y\cap\mathbb P^4_+$, and acts by $-\mathrm{id}$ on their tangent spaces. Let
$$X=\widetilde Y/\tau,\qquad \widetilde Y=\mathrm{Bl}_{16}Y .$$
This $X$ is smooth with $\kappa(X)=0$, $H^{q,0}(X)=0$ for $q>0$, and $b_3(X)=60$. [BV] states that $X$ "admits no fibration" and that weight-0 balancing for $X$ is open. The only previous result is W. Hu's [Hu], which proves $\mathrm{CH}_0=\mathbb Z$ on a special subfamily of codimension at least 6. On that subfamily the quadrics are diagonal in the anti-invariant coordinates, so $\tau$ splits into three commuting involutions.

### 1.2 Results

Let $\mathfrak B$ be the (irreducible) parameter space of 4-tuples of $\tau$-invariant quadrics cutting out a smooth threefold. Let $\mathfrak B_0\subset\mathfrak B$ be the dense open subset where, in addition, $A_1,\dots,A_4$ meet transversally in 16 points of $\mathbb P^4_+$ and the conics $B_1,\dots,B_4$ have no common zero in $\mathbb P^2_-$. For $Y\in\mathfrak B_0$, set $X=\mathrm{Bl}_{16}(Y)/\tau$ as above. Coniveau is Grothendieck's:
$$N^1H^k(M,\mathbb Q)=\sum_{Z\subset M,\ \operatorname{codim}Z\ge1}\ker\big(H^k(M,\mathbb Q)\to H^k(M\setminus Z,\mathbb Q)\big).$$

**Theorem A (a genus-5 Prym fibration).** Let $Y\in\mathfrak B_0$.
1. The rational map $(x,y)\mapsto[y]$ induces a morphism $\pi:X\to\mathbb P^2$. For $[y]\in\mathbb P^2$ put $b=B(y)=(B_1(y),\dots,B_4(y))$. The fibre $\pi^{-1}([y])$ maps bijectively, through $(x,y)\mapsto x$, and isomorphically for general $[y]$, onto
$$C_b=\{x\in\mathbb P^4:\ A(x)\in\mathbb C\cdot b\},$$
the base locus of the net of quadrics $N_b=\{\sum c_kA_k:\ \sum c_kb_k=0\}$. For general $[y]$, $C_b$ is a smooth canonical curve of genus 5. The 16 exceptional planes of $\widetilde Y$ map to 16 sections of $\pi$.
2. Over the generic point of $\mathbb P^2$, the Jacobian of the fibre is dominated, through an explicit algebraic correspondence, by the Jacobian of the curve $\widetilde\Gamma_b$ of rulings of the singular quadrics of $N_b$. The family of these curves forms a threefold $T$ that is a conic bundle over a surface, hence uniruled.

In particular the claim in [BV, Remark 4.4] that $X$ admits no fibration is not correct. The preimage of a line of $\mathbb P^2$ is a surface with $p_g=5$, so this fibration is not a "good pencil" in the sense of [BV-n].

**Theorem B (the generalized Hodge conjecture).**
1. For every $Y\in\mathfrak B$: $H^3(Y,\mathbb Q)^\tau\subset N^1H^3(Y,\mathbb Q)$. This is a 60-dimensional rational Hodge structure of level one, with Hodge numbers $(0,30,30,0)$.
2. For every $Y\in\mathfrak B_0$: $H^3(X,\mathbb Q)=N^1H^3(X,\mathbb Q)$. Hence the generalized Hodge conjecture holds for $X$ in all degrees and all coniveaux.
3. For $Y\in\mathfrak B$ outside a countable union of proper closed analytic subsets, $F^1_hH^3(Y,\mathbb Q)=H^3(Y,\mathbb Q)^\tau$. Here $F^1_h$ denotes the largest sub-Hodge structure contained in $F^1$. Consequently $N^1H^3(Y)=F_h^1H^3(Y)$, and the generalized Hodge conjecture holds for $Y$ in all degrees and coniveaux.

**Theorem C (Hodge classes on $A\times X$).** Let $Y\in\mathfrak B_0$ and let $A$ be any complex abelian variety. Every rational Hodge class in the Künneth component $H^1(A,\mathbb Q)\otimes H^3(X,\mathbb Q)\subset H^4(A\times X,\mathbb Q)$ is algebraic. The same holds for $H^1(A)\otimes H^3(Y)^\tau\subset H^4(A\times Y)$ for every $Y\in\mathfrak B$, and for all of $H^1(A)\otimes H^3(Y)$ when $Y$ is very general. In particular the Abel–Jacobi map $\mathrm{CH}^2(X)_{\rm alg}\to J^3(X)$ onto the 30-dimensional intermediate Jacobian is surjective.

**Theorem D (the benchmark reduced to finite-dimensionality).** For $Y\in\mathfrak B_0$ the following are equivalent:
1. $X$ is balanced of weight $0$, i.e. $\mathrm{CH}_0(X)_{\mathbb Q}=\mathbb Q$;
2. $\tau_*=-\mathrm{id}$ on $\mathrm{CH}_0(Y)_{\mathbb Q,\hom}$;
3. the Chow motive $h(X)_{\mathbb Q}$ is Kimura finite-dimensional;
4. every homologically trivial correspondence in $\mathrm{CH}^3(X\times X)_{\mathbb Q}$ is nilpotent.

Thus the generalized Hodge conjecture input of [BV, Corollary 1.3] is now a theorem for the whole benchmark family. The remaining obstruction to the Balancing Conjecture for it is exactly Kimura finite-dimensionality, equivalently Voevodsky nilpotence. Remark 8.3 explains how C. Voisin's "spread" method [Voi13] reduces the case of general members to a purely Chow-theoretic property of the universal fibred product. We do not verify that property.

The proof of Theorem B rests on a general criterion of independent interest:

**Proposition E (fibration criterion).** Let $\pi:X\to S$ be a surjective morphism with connected one-dimensional fibres from a smooth projective threefold onto a smooth projective surface with $b_1(S)=0$. Assume there are a smooth projective threefold $T$ (possibly disconnected) with a morphism $\pi_T:T\to S$ and a cycle $\Xi\in\mathrm{CH}^3(T\times X)_{\mathbb Q}$ supported on $T\times_SX$. Assume moreover that on a dense open $U\subset S$ over which $\pi,\pi_T$ are smooth, the induced morphism of local systems $R^1\pi_{T*}\mathbb Q|_U\to R^1\pi_*\mathbb Q|_U$ is surjective. Then
$$H^3(X,\mathbb Q)=N^1H^3(X,\mathbb Q)+\Xi_*H^3(T,\mathbb Q).$$
In particular, if $T$ is uniruled, then $H^3(X,\mathbb Q)=N^1H^3(X,\mathbb Q)$.

### 1.3 What is new, and what is known

*Searches.* We searched arXiv, the general web and GitHub for: balanced varieties and the Balancing Conjecture; Bloch's conjecture for quotients of Calabi–Yau threefolds; complete intersections of four quadrics in $\mathbb P^7$ with an involution; the generalized Hodge conjecture for level-one parts of Calabi–Yau threefolds; and Prym descriptions of genus-5 curves. We found the following relevant prior work.

- [Hu] proves $\mathrm{CH}_0=\mathbb Z$ for the special subfamily described above, and as a consequence the Hodge-theoretic statements on it. Our Theorem B is consistent with this, since Bloch–Srinivas [BS] turns $\mathrm{CH}_0=\mathbb Z$ into coniveau one. Our results hold on the whole 35-dimensional family.
- C. Voisin [Voi13, Thm 3.2 and Rem. 3.3] proves the following for general complete intersections invariant under a finite group: once a Chow-theoretic hypothesis on the universal fibred product holds, $\mathrm{CH}_0(X_b)^\chi_0=0$ for threefolds follows from the generalized Hodge conjecture for the coniveau-one structure $H^3(X_b)^\chi$. Voisin explicitly leaves that generalized Hodge conjecture as a hypothesis. For the present family, Theorem B supplies it.
- Masiewicki [Ma] and Beauville [Be] describe the Jacobian of a non-trigonal genus-5 curve $C=Q\cap Q'\cap Q''\subset\mathbb P^4$ as the Prym variety of the double cover of its discriminant quintic. We only need a much weaker statement, which we prove directly (Proposition 5.3).
- The equivalence between coniveau and the algebraicity of Hodge classes of the shape in Theorem C is classical in spirit, through cylinder homomorphisms.

To our knowledge the following are new: the fibration of Theorem A; the generalized Hodge conjecture of Theorem B for this 35-dimensional family (the earlier literature has only the special subfamily of [Hu]); Theorem C; and the reduction in Theorem D of the [BV] benchmark to finite-dimensionality. Proposition E is a simple but convenient packaging of standard tools: weights, the Leray filtration, and correspondences. We have not found it stated in this form.

We prove no new case of the Balancing Conjecture itself; see §9.

---

## 2. Preliminaries on coniveau

Throughout, cohomology has rational coefficients, and varieties are complex, quasi-projective and reduced.

**2.1.** For a smooth projective $M$, $N^1H^k(M)$ is the sum of the kernels of the restrictions to the complements of closed subsets of codimension $\ge1$. By Deligne's theory of weights [De2, 8.2.8], $N^1H^k(M)=\sum_D \iota_{D*}H^{k-2}(\widetilde D)$, where $\iota_D:\widetilde D\to M$ ranges over resolutions of divisors. This is the definition used in [BV]. $N^1H^k(M)$ is a sub-Hodge structure contained in $F^1H^k(M)$. The generalized Hodge conjecture in coniveau 1 [Gr] predicts that $N^1H^k(M)=F^1_hH^k(M)$.

**Lemma 2.1.** Let $M,M'$ be smooth projective threefolds.
1. (Supports.) If $\alpha\in H^3(M)$ restricts to $0$ on $M\setminus Z$ for some closed $Z$ of codimension $\ge1$, then $\alpha\in N^1H^3(M)$.
2. (Correspondences.) For every $\Gamma\in\mathrm{CH}^3(M'\times M)_{\mathbb Q}$, we have $\Gamma_*N^1H^3(M')\subset N^1H^3(M)$.
3. (Uniruled threefolds.) If every connected component of $M'$ is uniruled, then $H^3(M')=N^1H^3(M')$.

*Proof.* (1) is the definition.

(2) It suffices to treat $\alpha=\iota_*\beta$ with $\iota:\widetilde D\to M'$ a resolution of a divisor and $\beta\in H^1(\widetilde D)$. Then $\Gamma_*\iota_*\beta=(\Gamma\circ\Gamma_\iota)_*\beta$, where $\Gamma\circ\Gamma_\iota=(\iota\times\mathrm{id})^*\Gamma$ is a cycle of dimension $2$ on $\widetilde D\times M$. Its projection to $M$ is contained in a closed subset $Z$ of dimension $\le2$. The class $\mathrm{pr}_{2*}(\mathrm{pr}_1^*\beta\cdot(\iota\times\mathrm{id})^*\Gamma)$ is supported on $Z$, so it vanishes on $M\setminus Z$.

(3) Let $M'_0$ be a uniruled component. There are a smooth projective surface $S$ and a dominant, generically finite rational map $S\times\mathbb P^1\dashrightarrow M'_0$ ([Ko, IV.1]). Resolve it to a morphism $\phi:\widehat M\to M'_0$ of degree $d$. Here $\widehat M$ is obtained from $S\times\mathbb P^1$ by blow-ups with smooth centres (points and smooth curves). Then $H^3(M'_0)=\frac1d\phi_*\phi^*H^3(M'_0)\subset\phi_*H^3(\widehat M)$.

We have $H^3(\widehat M)=H^3(S\times\mathbb P^1)\oplus\bigoplus_j H^1(\Sigma_j)(-1)$, with $\Sigma_j$ the blown-up curves. The second summand is a Gysin image from the exceptional divisors. Moreover $H^3(S\times\mathbb P^1)=H^3(S)\otimes1\oplus H^1(S)\otimes[\mathrm{pt}]$. The second piece is the Gysin image from $S\times\{\mathrm{pt}\}$. For the first, choose a smooth ample curve $C\subset S$. Then $S\setminus C$ is affine of dimension 2, so $H^3(S\setminus C)=0$ (Artin vanishing). Hence $H^3(S)\otimes1$ vanishes on $(S\setminus C)\times\mathbb P^1$. So $H^3(\widehat M)=N^1H^3(\widehat M)$. Finally $\phi_*$ preserves $N^1$, because a class vanishing off $Z$ is pushed to a class vanishing off $\phi(Z)$, of dimension $\le2$. $\square$

**2.2. Leray and weights.** Let $\pi_U:X_U\to U$ be a smooth projective morphism with connected curve fibres, over a smooth surface $U$. The Leray spectral sequence degenerates [De1]. By Arapura [Ar, Thm. 1] the Leray filtration $L^\bullet$ on $H^*(X_U)$ is a filtration by mixed Hodge structures, and $\mathrm{Gr}^p_LH^k(X_U)\cong H^p(U,R^{k-p}\pi_{U*}\mathbb Q)$ as mixed Hodge structures. Moreover $R^0=\mathbb Q$, $R^2=\mathbb Q(-1)$ and $R^3=0$.

**Lemma 2.2.** Assume $U$ is a dense open subset of a smooth projective surface $S$ with $b_1(S)=0$. Then $W_3H^3(X_U)\subset L^2H^3(X_U)$, and the projection $W_3H^3(X_U)\to\mathrm{Gr}^2_L=H^2(U,R^1\pi_{U*}\mathbb Q)$ is injective.

*Proof.* We have $\mathrm{Gr}^0_L=H^0(U,R^3)=0$, $\mathrm{Gr}^1_L=H^1(U)(-1)$ and $\mathrm{Gr}^3_L=L^3=H^3(U)$.

For a smooth compactification, $W_kH^k(U)$ is the image of $H^k(\bar U)$ [De2, 3.2.17]. We may take $\bar U=S$ after resolving. Since $H^1(S)=H^3(S)=0$, $H^1(U)$ has weights $\ge2$ and $H^3(U)$ has weights $\ge4$. Hence $\mathrm{Gr}^1_L$ and $\mathrm{Gr}^3_L$ have no weights $\le3$. Morphisms of mixed Hodge structures are strict for $W$. So $W_3H^3(X_U)$ maps to $W_3\mathrm{Gr}^1_L=0$, i.e. lies in $L^2$. Its intersection with $L^3$ is $W_3H^3(U)=0$. $\square$

**2.3. Relative correspondences.** Let $\pi_X:X_U\to U$, $\pi_T:T_U\to U$ be smooth projective, and let $\Gamma$ be a cycle on $X_U\times_UT_U$ of relative dimension equal to the fibre dimension of $\pi_X$. Then $\Gamma$ defines a morphism $R\pi_{X*}\mathbb Q\to R\pi_{T*}\mathbb Q$ in $D^b_c(U)$, through the identification $\mathrm{Hom}(R\pi_{X*}\mathbb Q,R\pi_{T*}\mathbb Q)=H^{BM}(X_U\times_UT_U)$ ([dCM, §2], [CH]). On hypercohomology this morphism induces the usual action $\Gamma_*=\mathrm{pr}_{2*}(\mathrm{pr}_1^*(-)\cdot[\Gamma])$, $H^*(X_U)\to H^*(T_U)$. Being a morphism in $D^b_c(U)$, it preserves the canonical truncations, hence the Leray filtrations. On $\mathrm{Gr}^p_L=H^p(U,R^q)$ it acts by $H^p(U,R^q(\Gamma))$, where $R^q(\Gamma)$ is the morphism of local systems whose stalk at $u$ is the action of the fibre cycle $\Gamma_u$ on $H^q$ of the fibres.

---

## 3. The fibration criterion (Proposition E)

*Proof of Proposition E.* Let $\eta$ be the generic point of $S$, $K=\mathbb C(S)$, and write $\Xi_\eta$ for the restriction of $\Xi$ to $T_\eta\times_KX_\eta$. This is a divisor on a product of (possibly disconnected) smooth curves over $K$.

*Step 0: a right inverse on $R^1$.* Shrink $U$ so that $\Xi|_U$ is flat over $U$. Let $\phi=R^1(\Xi)\circ R^1({}^t\Xi)$, an endomorphism of the local system $R^1\pi_*\mathbb Q|_U$. For $u\in U$ and $a,b\in H^1(X_u)$ we have $\langle\phi a,b\rangle=\langle{}^t\Xi_{u*}a,{}^t\Xi_{u*}b\rangle_{T_u}$. By hypothesis $\Xi_{u*}$ is surjective, so ${}^t\Xi_{u*}$, its adjoint, is injective. Its image is a sub-Hodge structure of $H^1(T_u)$, on which the cup-product pairing is non-degenerate (it is a polarization up to a constant). So $\phi_u$ is invertible.

By Cayley–Hamilton, $\phi^{-1}=P(\phi)$ for a polynomial $P\in\mathbb Q[t]$; the characteristic polynomial is locally constant. Over $K$ define
$$\Psi_\eta:={}^t\Xi_\eta\circ P(\Xi_\eta\circ{}^t\Xi_\eta)\in\mathrm{CH}^1(X_\eta\times_KT_\eta)_{\mathbb Q},$$
where the constant term of $P$ multiplies $\Delta_{X_\eta}$. Let $\bar\Psi\in\mathrm{CH}^3(X\times T)_{\mathbb Q}$ be its closure. It is supported on $X\times_ST$. After shrinking $U$, specialization of cycles commutes with composition and with the action on cohomology [Fu, 10.1, 20.3]. Hence $R^1(\Xi)\circ R^1(\bar\Psi)=\mathrm{id}$ on $R^1\pi_*\mathbb Q|_U$.

*Step 1: restriction to $X_U$.* Let $r:H^3(X)\to H^3(X_U)$ be the restriction. Its kernel lies in $N^1H^3(X)$ by Lemma 2.1(1), since $X\setminus X_U=\pi^{-1}(S\setminus U)$ has codimension one.

A cycle $\Gamma$ on $M\times M'$ supported on $M\times_SM'$ satisfies $r'\circ\Gamma_*=(\Gamma|_U)_*\circ r$. Indeed $\Gamma\cap(M\times M'_U)\subset M_U\times_UM'_U$, and this set is proper over $M'_U$. Therefore $r\circ\Xi_*\circ\bar\Psi_*=(\Xi|_U)_*(\bar\Psi|_U)_*\circ r$.

*Step 2: weights.* Let $\alpha\in H^3(X)$ and $\beta=\alpha-\Xi_*\bar\Psi_*\alpha$. Then $r(\beta)$ lies in $W_3H^3(X_U)$, since it is the restriction of a class of pure weight $3$. So $r(\beta)\in L^2$ by Lemma 2.2. By §2.3 its image in $\mathrm{Gr}^2_L=H^2(U,R^1)$ equals
$$\big(\mathrm{id}-H^2(U,R^1(\Xi)\circ R^1(\bar\Psi))\big)[r(\alpha)]=0.$$
By the injectivity in Lemma 2.2, $r(\beta)=0$. Hence $\beta\in N^1H^3(X)$, and $\alpha\in N^1H^3(X)+\Xi_*H^3(T)$.

If $T$ is uniruled, then $\Xi_*H^3(T)=\Xi_*N^1H^3(T)\subset N^1H^3(X)$ by Lemma 2.1(2)–(3). $\square$

*Remark 3.1.* The hypothesis $b_1(S)=0$ is used only in Lemma 2.2. In general one obtains the same conclusion modulo the images of $H^3(S)$ and $H^1(S)(-1)$, both of which have coniveau one anyway. The connectedness of the fibres of $\pi$ is used only to identify $R^2\pi_*\mathbb Q=\mathbb Q(-1)$.

---

## 4. The quotient $X$ and its genus-5 fibration

We use the notation of §1.1, and write $A=(A_1,\dots,A_4):\mathbb C^5\to\mathbb C^4$ and $B=(B_1,\dots,B_4):\mathbb C^3\to\mathbb C^4$.

**4.1. $\tau$-invariant quadrics.** The monomials $x_iy_a$ are anti-invariant. So the $\tau$-invariant quadrics are exactly $A(x)+B(y)$, and their linear system is base-point free. The induced map $(x,y)\mapsto(x\otimes x,\,y\otimes y)$ identifies precisely the $\tau$-orbits: $[\lambda x:\mu y]$ and $[x:y]$ have the same image iff $\mu=\pm\lambda$. Hence the $\tau$-invariant quadrics separate $\tau$-orbits (check S1). By Bertini, a general $Y$ is smooth. Its Hodge numbers are $h^{1,1}=1$, $h^{2,1}=65$, $\chi_{\rm top}(Y)=-128$ (check N1).

**4.2. Fixed points and $X$.** A point $(x,y)$ is $\tau$-fixed in $\mathbb P^7$ iff $y=0$ or $x=0$. For $Y\in\mathfrak B_0$, $Y\cap\mathbb P^2_-=\emptyset$, and $Y\cap\mathbb P^4_+=\{A=0\}$ consists of 16 reduced points $p_1,\dots,p_{16}$ (checks E1, E2 show that $\mathfrak B_0\neq\emptyset$).

At $p_j=(x_j,0)$ we have $dQ_k=dA_k(x_j)$, and these four forms are independent. So $T_{p_j}Y$ is the space of $y$-directions, and $Y$ is locally a graph $x=x(y)$ with $x(-y)=x(y)$. Thus $\tau$ acts on $T_{p_j}Y$ by $-\mathrm{id}$. On $\widetilde Y=\mathrm{Bl}_{16}Y$, $\tau$ fixes the exceptional planes $E_j\cong\mathbb P(T_{p_j}Y)$ pointwise and has no other fixed points. Therefore $X=\widetilde Y/\tau$ is smooth.

By the holomorphic Lefschetz/residue description, $\tau^*\Omega_Y=\det(\tau)\Omega_Y=-\Omega_Y$, so $H^{3,0}(Y)^\tau=0$. The topological Lefschetz formula gives $4-\mathrm{tr}(\tau|H^3(Y))=16$. So $\dim H^3(Y)^\tau=60$, with Hodge numbers $(0,30,30,0)$. Moreover $H^3(X)\cong H^3(\widetilde Y)^\tau=H^3(Y)^\tau$, $b_2(X)=17$, and $\chi_{\rm top}(X)=-24$ (check N2). These agree with [BV, Remark 4.4].

**Proposition 4.1 (Theorem A(1)).** Let $Y\in\mathfrak B_0$.
1. $\phi:(x,y)\mapsto([y],[x])$ induces a morphism $X\to\mathbb P^2\times\mathbb P^4$ that is injective on points. Its image is $D=\{([y],[x]):\ \mathrm{rank}\,(A(x)\,|\,B(y))\le1\}$.
2. $\pi=\mathrm{pr}_1\circ\phi:X\to\mathbb P^2$ is a morphism. Its fibre over $[y]$ maps bijectively (and, for general $[y]$, isomorphically) onto $C_{B(y)}=\{x:A(x)\in\mathbb C B(y)\}$, the base locus of the net $N_{B(y)}$. For general $[y]$ this is a smooth complete intersection of three quadrics in $\mathbb P^4$, of genus 5 (checks E3, N3).
3. The images $\phi(E_j)=\mathbb P^2\times\{x_j\}$ are 16 sections of $\pi$.

*Proof.* Since $Y\cap\mathbb P^2_-=\emptyset$, $x\neq0$ on $Y$, so $[x]$ is a morphism on $Y$ and on $\widetilde Y$. The map $[y]$ is undefined on $Y$ exactly at the $p_j$. Near $p_j$, $Y$ is the graph of $x(y)$ over a neighbourhood of $0\in\mathbb C^3$, so $[y]$ becomes the blow-up projection and extends to $\widetilde Y$, with $E_j\to\mathbb P^2$ an isomorphism. Both maps are $\tau$-invariant, so $\phi$ descends to $X$.

If $(x,y),(x,\mu y)\in Y$, then $(1-\mu^2)B(y)=0$. Since $B$ has no zero on $\mathbb P^2$, $\mu=\pm1$, which gives injectivity off the $E_j$. On $E_j$ the image is $([y],x_j)$. A point $(x_j,y)$ with $y\neq0$ would need $B(y)=0$, which is impossible.

For fixed $[y_0]$, the fibre of $\widetilde Y\to\mathbb P^2$ is $Y\cap\mathbb P(\mathbb C^5\oplus\mathbb C y_0)=\{A(x)+t^2B(y_0)=0\}$ (check S2). This is a complete intersection of four quadrics in $\mathbb P^5$, of genus 17 when smooth. $\tau$ acts by $t\mapsto-t$, the quotient is $\{(x,s):A(x)=-sB(y_0)\}\cong C_{B(y_0)}$, and the 16 branch points are the $p_j$ (Riemann–Hurwitz: $32=2\cdot8+16$, check N3). For $b\neq0$, $x\in C_b$ iff $\sum c_kA_k(x)=0$ for all $c\perp b$. The genericity statements follow from E3 together with openness. $\square$

*Remark 4.2 (on [BV, Remark 4.4]).* Proposition 4.1 shows that $X$ carries a fibration over $\mathbb P^2$, and hence pencils. The preimage of a line $\{y_2=0\}$ is $\widetilde{Y_\ell}/\tau$, where $Y_\ell=Y\cap\{y_2=0\}$ is a complete intersection of four quadrics in $\mathbb P^6$ with $K=\mathcal O(1)$. The $\tau$-invariant 2-forms correspond to the invariant linear forms $x_0,\dots,x_4$, since $\det(\tau|_{\mathbb P^6})=+1$. So $p_g=5$ (check N5). The fibration therefore does not give a pencil of surfaces with $p_g=0$, and the methods of [BV-n] do not apply. This is consistent with $b_3(X)>0$.

The image of $\phi$ also shows that $X$ is birational to $\{x\in\mathbb P^4: [A(x)]\in R\}$. Here $R=\beta(\mathbb P^2)\subset\mathbb P^3$ is the Steiner quartic surface, the image of $\beta=[B]:\mathbb P^2\to\mathbb P^3$. So $X$ is birational to the restriction, to $R$, of the genus-5 fibration $\mathrm{Bl}_{16}\mathbb P^4\to\mathbb P^3$ defined by the web.

---

## 5. Rulings, the conic bundle $T$, and the correspondence $\Xi$

**5.1. The discriminant double cover.** Let $W=\langle A_1,\dots,A_4\rangle$ and identify $\mathbb P(W)$ with $\mathbb P^3_c$ through $c\mapsto Q_c=\sum c_kA_k$. The discriminant $\Delta=\{\det Q_c=0\}$ is a quintic surface. A general web contains exactly 20 quadrics of rank 3 (the Harris–Tu degree [HT], check N4a), and these are singular points of $\Delta$.

A rank-4 quadric in $\mathbb P^4$ is a cone, with vertex a point $v_c$, over a smooth quadric surface. It contains two one-dimensional families ("rulings") of planes through $v_c$. Let $F=\{(c,P): P\subset Q_c \text{ a plane}\}\to\Delta$, and let $\widetilde\Delta\to\Delta$ be the finite part of its Stein factorization. Over the rank-4 locus, $\widetilde\Delta$ is the étale double cover whose points are pairs $(c,\rho)$ with $\rho$ a ruling. (Noether's formula is consistent with $\widetilde\Delta$ smooth, branched at the 20 nodes, with $\chi(\mathcal O)=5$; check N4b. This is not used.)

For a net $N_b$ (a plane in $\mathbb P^3_c$), $\Gamma_b=N_b\cap\Delta$ is its discriminant plane quintic, and $\widetilde\Gamma_b\subset\widetilde\Delta$ is its preimage. For the explicit example of the supplement and $b=B(2,-3,5)$, $\Gamma_b$ is a smooth quintic (check E4). Hence the net contains no quadric of rank $\le3$, and $\widetilde\Gamma_b\to\Gamma_b$ is étale.

**5.2. The threefold $T$.** Define
$$T=\{([y],(c,\rho))\in\mathbb P^2\times\widetilde\Delta:\ \textstyle\sum_kc_kB_k(y)=0\}.$$
The fibre of $T\to\widetilde\Delta$ over $(c,\rho)$ is the conic $\{\sum c_kB_k(y)=0\}\subset\mathbb P^2$. This is a curve because $B_1,\dots,B_4$ are linearly independent (check E2). The fibre of $T\to\mathbb P^2$ over $[y]$ is $\widetilde\Gamma_{B(y)}$.

**Lemma 5.1.** Every irreducible component of $T$ has dimension 3 and is covered by rational curves. If $\widetilde T$ is a resolution of the union of the components of $T$ dominating $\mathbb P^2$, then every component of $\widetilde T$ is uniruled.

*Proof.* $T$ is cut out in the fourfold $\mathbb P^2\times\widetilde\Delta$ by one equation, and all fibres over $\widetilde\Delta$ are one-dimensional conics. So every component has dimension 3 and maps onto a surface in $\widetilde\Delta$, with fibres that are unions of components of conics. $\square$

**5.3. The correspondence.** Fix a general line $M\subset\mathbb P^4$. For a rank-4 quadric $Q_c$ with ruling $\rho$, there are exactly two planes of $\rho$ meeting $M$ (check S3). Projecting from $v_c$, $M$ becomes a line meeting the base quadric surface in two points, each lying on one line of each ruling. Define $\Xi\subset T\times X$ as the closure of
$$\{(([y],c,\rho),\xi):\ \pi(\xi)=[y],\ x(\xi)\in P \text{ for one of the two planes } P\in\rho \text{ meeting } M\},$$
where $x(\xi)\in C_{B(y)}$ is the second coordinate of $\phi(\xi)$. Then $\Xi$ is a cycle of dimension 3 supported on $T\times_{\mathbb P^2}X$. For $\gamma=(c,\rho)$ over $[y]$, its fibre is the divisor $\Xi_\gamma=(P_1+P_2)\cap C$ on $C=C_{B(y)}$, of degree 8.

**Lemma 5.2.** Let $C=Q\cap Q'\cap Q''\subset\mathbb P^4$ be a smooth genus-5 curve whose net has smooth discriminant, and let $\gamma=(c,\rho)\in\widetilde\Gamma$. The planes of $\rho$ cut on $C$ a base-point-free pencil $|L_\gamma|$ of degree 4. Moreover $\Xi_\gamma\in|L_\gamma^{\otimes2}|$, and $\gamma\mapsto L_\gamma$ is injective.

*Proof.* A plane $P\subset Q_c$ meets $C$ in $P\cap Q'\cap Q''$, two conics in $P$, hence 4 points. As $P$ moves in $\rho\cong\mathbb P^1$ these divisors move in a pencil. The vertex is not on $C$ for general data, so the pencil has no base points. $\Xi_\gamma$ is the sum of two members of the pencil.

Suppose $L_\gamma=L_{\gamma'}$ with $\gamma=(c,\rho)$, $\gamma'=(c',\rho')$. A divisor $D\in|L_\gamma|$ spans a plane, since $\dim\langle D\rangle=\deg D-h^0(L_\gamma)=2$ by geometric Riemann–Roch on the canonical curve. That plane is the plane $P\in\rho$ cutting $D$, and also a plane of $\rho'$. So every plane of $\rho$ lies in $Q_{c'}$, hence $Q_c\subset Q_{c'}$, and $c=c'$. Finally, if $c=c'$ and $\rho\ne\rho'$, the plane spanned by $D$ would belong to both rulings of $Q_c$. This is impossible: each plane of the cone is the cone over a line of the base quadric surface, and that line lies in exactly one ruling. $\square$

**Proposition 5.3.** For $Y$ in a dense open subset $\mathfrak B_1\subset\mathfrak B_0$ and for a general line $M$, the morphism of local systems $R^1(\Xi):R^1(\pi_{\widetilde T})_*\mathbb Q\to R^1\pi_*\mathbb Q$ is surjective on a dense open subset of $\mathbb P^2$.

*Proof.* Let $\mathcal P$ be the irreducible variety of triples (web $A$, line $M$, point $b\in\mathbb P^3$). Let $\mathcal P^\circ\subset\mathcal P$ be the open subset where $C_b$ is smooth, $\Gamma_b$ is a smooth quintic, the vertices of the rank-4 quadrics of $N_b$ avoid $C_b$, and $M$ is general enough for $\Xi$ to be flat over $\widetilde\Gamma_b$. Over $\mathcal P^\circ$ the correspondence $\Xi$ induces a morphism of local systems $H^1(\widetilde\Gamma_b)\to H^1(C_b)$, which has constant rank. By Lemma 5.2 and [BL, 11.5], it is the map induced on $H_1=H^1$ (Poincaré duality on curves) by the homomorphism $J(\widetilde\Gamma_b)\to J(C_b)$ attached to $\gamma\mapsto\mathcal O(\Xi_\gamma)=L_\gamma^{2}$.

The map $(A,b)\mapsto N_b$ is dominant onto the space of nets of quadrics in $\mathbb P^4$, and a very general net has a very general canonical genus-5 curve as base locus. For a very general curve $C$ of genus 5, $\mathrm{End}(J(C))=\mathbb Z$ [Koi], so $J(C)$ is simple. The map $\gamma\mapsto L_\gamma^2$ is non-constant on every component of $\widetilde\Gamma_b$. Otherwise $L_\gamma\otimes L_{\gamma_0}^{-1}$ would lie in the finite group $J[2]$ along a component, hence be constant, contradicting Lemma 5.2. So the image of the homomorphism is a non-zero abelian subvariety, hence all of $J(C)$, and $H^1(\widetilde\Gamma_b)\to H^1(C_b)$ is surjective at very general points of $\mathcal P^\circ$. By constancy of the rank, it is surjective on all of $\mathcal P^\circ$.

Finally, for $Y\in\mathfrak B_0$ the fibres of $\pi$ over $[y]$ correspond to $b=B(y)\in R$. The explicit example (checks E3, E4) shows that $\{(A,M,B(y))\}$ meets $\mathcal P^\circ$, and this is an open condition on $(A,B,M,y)$. $\square$

---

## 6. Proof of Theorem B

**6.1. Parts (1) and (2) for $Y\in\mathfrak B_1$.** Apply Proposition E with $S=\mathbb P^2$ ($b_1=0$), with $\pi:X\to\mathbb P^2$ (Proposition 4.1; its fibres are connected complete-intersection curves), and with $\widetilde T$ and $\Xi$ as in §5 (pulled back to $\widetilde T$). The hypothesis on local systems is Proposition 5.3. By Lemma 5.1, $\widetilde T$ is uniruled. Hence $H^3(X)=N^1H^3(X)$.

Since $H^3(X)\cong H^3(Y)^\tau$ through the finite map $\widetilde Y\to X$ and the blow-down $\widetilde Y\to Y$, and both maps preserve $N^1$ (Lemma 2.1(2)), we get $H^3(Y)^\tau\subset N^1H^3(Y)$.

The other degrees are immediate. $H^1(X)=H^5(X)=0$; $H^2(X)$ is spanned by divisors because $H^{2,0}(X)=0$; and $H^4(X)$ is spanned by curves, by hard Lefschetz with the inverse given by a divisor correspondence when $H^{2,0}=0$ ([BV, Lemma 1.1]). In degree 3 the only nontrivial generalized Hodge conjecture is coniveau 1, because $F^2\cap\overline{F^2}=0$ in weight 3. So the generalized Hodge conjecture holds for $X$ in all degrees.

**6.2. Specialization to all of $\mathfrak B$ (and all of $\mathfrak B_0$).**

**Lemma 6.1.** Let $\mathcal Y\to\Sigma$ be a smooth projective family over a smooth connected curve, with a fibrewise involution $\tau$. If $H^3(Y_s)^\tau\subset N^1H^3(Y_s)$ for uncountably many $s\in\Sigma$, then this holds for every $s\in\Sigma$.

*Proof.* Consider the relative Hilbert schemes of closed subschemes of relative dimension $\le2$ of $\mathcal Y/\Sigma$; they have countably many components, each projective over $\Sigma$. In a component $H$, let $H^{\rm good}$ be the set of $h$ such that $H_3(Z_h)\to H_3(Y_{s(h)})$ contains the Poincaré dual of $H^3(Y_{s(h)})^\tau$.

$H^{\rm good}$ is constructible. Indeed, $H$ admits a stratification over whose strata the pair $(\mathcal Y_H,\mathcal Z_H)$ is topologically locally trivial [Ve], and on each stratum the rank condition is constant.

$H^{\rm good}$ is also stable under specialization. Let $h_0$ be a limit of $h_t\in H^{\rm good}$ along a disc. Then $Y_{h_t}\hookrightarrow\mathcal Y_{\rm disc}\simeq Y_{h_0}$ are homotopy equivalences, and a neighbourhood of $Z_{h_0}$ in $\mathcal Z_{\rm disc}$ retracts onto $Z_{h_0}$. So the image of $H_3(Z_{h_t})$ in $H_3(Y_{h_t})\cong H_3(Y_{h_0})$ lies in the image of $H_3(Z_{h_0})$, while the $\tau$-invariant classes are flat. Hence $H^{\rm good}$ is closed.

By assumption the images of the countably many closed sets $H^{\rm good}$ cover an uncountable subset of $\Sigma$. So one of them is all of $\Sigma$. $\square$

Join any $Y\in\mathfrak B$ to a point of $\mathfrak B_1$ by a curve, and apply Lemma 6.1. This gives Theorem B(1). For $Y\in\mathfrak B_0$ we have $H^3(X)\cong H^3(Y)^\tau$, so the argument of 6.1 transfers the conclusion to $X$, giving Theorem B(2).

**6.3. Part (3): very general $Y$.** $N^1$ is $\tau$-stable, and $F^1_hH^3(Y)=H^3(Y)^\tau\oplus F^1_h(H^3(Y)^-)$, because $F^1_h$ is canonical and $H^3(Y)^\tau\subset F^1$. We must show $F^1_h(H^3(Y)^-)=0$ for very general $Y$.

Cover $\mathfrak B$ by countably many simply connected open balls $\mathcal U$, and over each one trivialize the local system $H^3(Y_s,\mathbb Q)^-$. For each of the countably many non-zero rational subspaces $V$ of the fixed fibre, let $Z_V\subset\mathcal U$ be the locus where $V$ is a sub-Hodge structure contained in $F^1$. This is a closed analytic subset. The set of $s$ with $F^1_h(H^3(Y_s)^-)\neq0$ is the union of the $Z_V$. It therefore suffices to show that no $Z_V$ contains a non-empty open subset.

Suppose $Z_V$ contains a non-empty open set $\mathcal U'$. A rational sub-Hodge structure contained in $F^1$ has no $(0,3)$-part, hence it is orthogonal to $H^{3,0}$ under the cup-product pairing. So $\langle V,\Omega_s\rangle=0$ for $s\in\mathcal U'$. Since $V$ is flat, differentiating gives $\langle V,\nabla_v\Omega_s\rangle=0$ for all tangent vectors $v$ to $\mathfrak B$, i.e. for all $\tau$-invariant first-order deformations.

The $\tau$-invariant quadrics give all of $H^1(T_Y)^\tau$. Indeed $H^1(T_{\mathbb P^7}|_Y)=0$, and taking invariants is exact, so $H^0(N_Y)^\tau\to H^1(T_Y)^\tau$ is onto. Contraction with $\Omega$ is an isomorphism $H^1(T_Y)^\tau\to H^{2,1}(Y)^-$, both spaces being 35-dimensional (check N2d). The derivatives $\nabla_v\Omega$ have $(2,1)$-components $\kappa(v)\lrcorner\Omega$, so they span $F^2H^3(Y)^-$ together with $\Omega$. Hence $V\perp H^{3,0}\oplus H^{2,1,-}=F^2H^3(Y)^-$. By complex conjugation $V\perp\overline{F^2}$, so $V\perp H^3(Y)^-$, and $V=0$ by non-degeneracy. This contradiction shows that, for very general $Y$, $F^1_hH^3(Y)=H^3(Y)^\tau$. Combined with Theorem B(1), $H^3(Y)^\tau\subset N^1H^3(Y)\subset F^1_hH^3(Y)=H^3(Y)^\tau$, so $N^1H^3(Y)=F^1_hH^3(Y)$. As for $X$, the other degrees of $Y$ are trivial ($h^{1,1}=1$, $h^{2,0}=0$). $\square$

---

## 7. Proof of Theorem C

Let $Y\in\mathfrak B_0$. By Theorem B(2) and §2.1 there are finitely many resolutions of surfaces $\iota_i:\widetilde D_i\to X$ with $\sum_i\iota_{i*}H^1(\widetilde D_i)=H^3(X)$. Let $P_i=\mathrm{Pic}^0(\widetilde D_i)$ with Poincaré divisor $\mathcal P_i$ on $P_i\times\widetilde D_i$, let $P=\prod_iP_i$ (of dimension $p$), and set
$$\Gamma=\sum_i(\mathrm{pr}_{P_i}\times\iota_i)_*\mathcal P_i\in\mathrm{CH}^2(P\times X).$$
$\Gamma$ acts $H^{2p-1}(P)\to H^3(X)$. Through $H^{2p-1}(P)(p)\cong H_1(P)$, it is a surjective morphism of Hodge structures $\Gamma_*:H_1(P)\to H^3(X)(2)$, because each $\mathcal P_i$ induces the canonical isomorphism $H_1(P_i)\cong H^1(\widetilde D_i)(1)$.

Let $A$ be an abelian variety of dimension $a$. A rational Hodge class $c$ in the Künneth component $H^1(A)\otimes H^3(X)$ of $H^4(A\times X)$ is the same as a morphism of Hodge structures $f_c:H_1(A)\to H^3(X)(2)$, namely the action of $c$ on $H^{2a-1}(A)(a)=H_1(A)$.

By semisimplicity of polarizable Hodge structures, $\Gamma_*$ has a Hodge-theoretic section $\sigma$. The morphism $\sigma\circ f_c:H_1(A)\to H_1(P)$ is induced by a homomorphism $h:A\to P$ in the isogeny category, hence by the algebraic cycle $\Gamma_h$ (its graph, with rational coefficients). Then $f_c=\Gamma_*\circ\sigma\circ f_c$ is the action of the algebraic cycle $Z=\Gamma\circ\Gamma_h\in\mathrm{CH}^2(A\times X)_{\mathbb Q}$ on $H^{2a-1}(A)$.

The Künneth projectors of $A$ are algebraic. So are those of $X$: the standard conjecture $B(X)$ holds because $H^{2,0}(X)=0$ [BV, Lemma 1.1], and $B$ implies the Künneth conjecture (Kleiman). Therefore $\pi_3(X)\circ Z\circ\pi_{2a-1}(A)$ is an algebraic cycle whose class is $c$.

The same argument applies to $Y$, whose Künneth projectors are algebraic for the same reason ($h^{2,0}(Y)=0$). By Theorem B(1), resp. (3), the image of $f_c$ is a level-one sub-Hodge structure, hence it lies in $F^1_h$. That subspace is $H^3(Y)^\tau$ when $c$ lies in $H^1(A)\otimes H^3(Y)^\tau$ (resp. when $Y$ is very general), and $H^3(Y)^\tau\subset N^1$.

For the Abel–Jacobi statement: for each $i$, $AJ\circ\iota_{i*}:P_i=\mathrm{Pic}^0(\widetilde D_i)\to J^3(X)$ is the homomorphism of complex tori induced by $\iota_{i*}$ on $H^1$. These images span $J^3(X)$, so $AJ:\mathrm{CH}^2(X)_{\rm alg}\to J^3(X)$ is surjective. $\square$

---

## 8. The benchmark: proof of Theorem D and remarks

*Proof of Theorem D.*

(1)$\Leftrightarrow$(2). Blowing up points does not change $\mathrm{CH}_0$. For the double cover $q:\widetilde Y\to X$ we have $q_*q^*=2$ and $q^*q_*=1+\tau_*$. So $\mathrm{CH}_0(X)_{\mathbb Q}\cong\mathrm{CH}_0(Y)^\tau_{\mathbb Q}$.

(1)$\Rightarrow$(3). A threefold with $\mathrm{CH}_0=\mathbb Q$ has a motive of abelian type, in particular finite-dimensional, by Gorchinskiy–Guletskii [GG, §5] and Vial [Vi2, Thm. 4]; see [BV, Remark 4.3].

(3)$\Rightarrow$(4). This is Kimura [Ki, Prop. 7.5].

(4)$\Rightarrow$(1). This is [BV, Corollary 1.3] with $w=0$ (essentially [Vi1, Prop. 2.3]). Its hypotheses are $\mathrm{GHC}(X,3,1)$, which is Theorem B(2), and nilpotence for $X$; the standard conjecture $B$ in degree 2 is automatic because $H^{2,0}(X)=0$. $\square$

*Remark 8.1 (what remains).* For the benchmark family, the input from the generalized Hodge conjecture is now unconditional. The Balancing Conjecture for $X$ is equivalent to Kimura finite-dimensionality of $h(X)$. Theorem B also shows that $J^3(X)$ is algebraically parametrized through the conic-bundle threefold $\widetilde T$. However, the correspondence $\Xi\circ\bar\Psi$ agrees with $\Delta_X$ only modulo cycles whose action on cohomology lies in coniveau one. Lifting this to an identity of Chow motives would require exactly nilpotence.

*Remark 8.2 (why the fibration alone does not give $\mathrm{CH}_0$).* Moving lemmas and the 16 sections show that $\mathrm{CH}_0(X)_{\hom}$ is spanned by fibrewise classes in $J(C_y)$. Lemma 5.2 then shows that $\mathrm{CH}_0(X)_{\hom}$ is the image, under an algebraic correspondence, of $\mathrm{CH}_0(\widetilde\Delta')_{\hom}$ for a resolution $\widetilde\Delta'$ of the surface $\widetilde\Delta$. But $\widetilde\Delta$ is of general type with $p_g\ge4$ (§5.1), so this transfers the problem to Bloch's conjecture for correspondences between surfaces and threefolds, which is open.

*Remark 8.3 (Voisin's spread method).* Let $\mathcal X\to\mathfrak B_0$ be the universal family. By [Voi13, Theorem 3.2 and Remark 3.3], applied with the trivial character of $\langle\tau\rangle$, $\mathrm{CH}_0(Y)^\tau_{\mathbb Q,\hom}=0$ for every member follows from two hypotheses. The first is that $\mathcal X\times_{\mathfrak B_0}\mathcal X$ satisfies Voisin's property $\mathcal P_3$, injectivity of the cycle class map in codimension $\le3$. The second is the generalized Hodge conjecture for $H^3(Y)^\tau$, which is Theorem B(1). The separation of $\tau$-orbits by invariant quadrics (§4.1) is the natural input for the first hypothesis: over the complement of $\Delta\cup\Gamma_\tau$ in $\mathbb P^7\times\mathbb P^7$, the fibred product is a product of projective-space bundles. We have not carried out the full verification of $\mathcal P_3$, in particular near $\Delta\cap\Gamma_\tau$ and on the open subset of smooth members. So we state it as an open problem, not as a result.

---

## 9. Computations

The supplement contains `verify.py`, which uses only `sympy`; 25 checks, all PASS. They are of three kinds.

- (N) Numerical invariants: $\chi_{\rm top}(Y)=-128$, $h^{2,1}=65$; $\mathrm{tr}(\tau|H^3)=-12$, so $\dim H^3(Y)^\tau=60$ and $\dim H^3(Y)^-=72$; 35 moduli, computed both as $h^{2,1,-}$ and by a parameter count; $\chi_{\rm top}(X)=-24=2+2\cdot17-60$; fibre genera 17 and 5 with the Riemann–Hurwitz count; the Harris–Tu number 20 of rank-3 quadrics in a web; $p_g=5$ for the preimage of a line.
- (S) Symbolic identities: separation of $\tau$-orbits by invariant quadrics; the fibre identity $B(ty_0)=t^2B(y_0)$; exactly two planes of a ruling meet a general line.
- (E) An explicit integral example, checked modulo $p=10007$ by Gröbner bases: the web meets $\mathbb P^4_+$ in 16 reduced points; the conics $B_k$ have no common zero and are independent; the fibre $C_b$ over $[2:-3:5]$ is smooth; its discriminant is a smooth plane quintic. A control check confirms that a net containing a rank-3 quadric yields a singular discriminant. Smoothness modulo $p$ implies smoothness in characteristic $0$ for the same integral data. So these checks certify that the Zariski-open conditions defining $\mathfrak B_0$ and $\mathcal P^\circ$ (§5.3) are non-empty.

---

## 10. Limitations and open questions

1. **The Balancing Conjecture for $X$ remains open.** Theorem D reduces it to Kimura finite-dimensionality, or nilpotence, for $X$. Remark 8.3 indicates a possible route through Voisin's spread method for general members.
2. Theorem B(3) needs $Y$ very general, because we do not control $F^1_h(H^3(Y)^-)$ on Noether–Lefschetz-type loci. Theorem B(1) holds for all smooth members.
3. Proposition 5.3 uses Koizumi's theorem for very general curves, together with a constant-rank argument. The stronger classical identification $J(C)\cong\mathrm{Prym}(\widetilde\Gamma/\Gamma)$ [Ma, Be] is not needed. It would identify $J^3(X)$ more precisely as a relative Prym over $\mathbb P^2$.
4. The same strategy (Proposition E) applies to any threefold fibred in curves over a surface with $b_1=0$, as soon as the relative Jacobian is dominated by a uniruled family. A natural next case is complete intersections of $n+1$ quadrics in $\mathbb P^{2n+1}$ with an involution negating $n$ coordinates, for odd $n\ge5$. There the fibres are complete intersections of $n$ quadrics in $\mathbb P^{n+1}$, and no Prym model is available.
5. We have not addressed integral coefficients.

---

## References

[Ar] D. Arapura, *The Leray spectral sequence is motivic*, Invent. Math. 160 (2005), 567–589.

[BV] L. Barbieri-Viale, *Balanced varieties via the Lefschetz Standard Conjecture*, arXiv:2612.31454 (December 2026).

[BV-n] L. Barbieri-Viale, *On a numerical criterion for balanced threefolds*, arXiv:2612.14066 (December 2026).

[BV99] L. Barbieri-Viale, *Balanced varieties*, in Algebraic K-theory and its applications (Trieste, 1997), World Sci., 1999, 298–312.

[Be] A. Beauville, *Prym varieties and the Schottky problem*, Invent. Math. 41 (1977), 149–196.

[BL] Ch. Birkenhake, H. Lange, *Complex Abelian Varieties*, 2nd ed., Grundlehren 302, Springer, 2004.

[BS] S. Bloch, V. Srinivas, *Remarks on correspondences and algebraic cycles*, Amer. J. Math. 105 (1983), 1235–1253.

[CH] A. Corti, M. Hanamura, *Motivic decomposition and intersection Chow groups I*, Duke Math. J. 103 (2000), 459–522.

[dCM] M. A. de Cataldo, L. Migliorini, *The Hodge theory of algebraic maps*, Ann. Sci. ÉNS 38 (2005), 693–750.

[De1] P. Deligne, *Théorème de Lefschetz et critères de dégénérescence de suites spectrales*, Publ. Math. IHÉS 35 (1968), 107–126.

[De2] P. Deligne, *Théorie de Hodge II*, Publ. Math. IHÉS 40 (1971), 5–57.

[Fu] W. Fulton, *Intersection Theory*, 2nd ed., Springer, 1998.

[GG] S. Gorchinskiy, V. Guletskii, *Motives and representability of algebraic cycles on threefolds over a field*, J. Algebraic Geom. 21 (2012), 347–373.

[Gr] A. Grothendieck, *Hodge's general conjecture is false for trivial reasons*, Topology 8 (1969), 299–303.

[HT] J. Harris, L. Tu, *On symmetric and skew-symmetric determinantal varieties*, Topology 23 (1984), 71–84.

[Hu] W. Hu, *The Chow group of zero cycles for the quotient of certain Calabi–Yau varieties*, Houston J. Math. 38 (2012), 55–67 (arXiv:0809.5070).

[Ki] S.-I. Kimura, *Chow groups are finite dimensional, in some sense*, Math. Ann. 331 (2005), 173–201.

[Ko] J. Kollár, *Rational Curves on Algebraic Varieties*, Ergebnisse 32, Springer, 1996.

[Koi] S. Koizumi, *The ring of algebraic correspondences on a generic curve of genus g*, Nagoya Math. J. 60 (1976), 173–180.

[Ma] L. Masiewicki, *Universal properties of Prym varieties with an application to algebraic curves of genus five*, Trans. Amer. Math. Soc. 222 (1976), 221–240.

[Ve] J.-L. Verdier, *Stratifications de Whitney et théorème de Bertini–Sard*, Invent. Math. 36 (1976), 295–312.

[Vi1] C. Vial, *Niveau and coniveau filtrations on cohomology groups and Chow groups*, Proc. London Math. Soc. 106 (2013), 410–444.

[Vi2] C. Vial, *Projectors on the intermediate algebraic Jacobians*, New York J. Math. 19 (2013), 793–822.

[Voi13] C. Voisin, *The generalized Hodge and Bloch conjectures are equivalent for general complete intersections*, Ann. Sci. ÉNS 46 (2013), 449–475 (arXiv:1107.2600).

[Voi15] C. Voisin, *The generalized Hodge and Bloch conjectures are equivalent for general complete intersections, II*, J. Math. Sci. Univ. Tokyo 22 (2015), 491–517 (arXiv:1403.3904).

[Vo] V. Voevodsky, *A nilpotence theorem for cycles algebraically equivalent to zero*, Internat. Math. Res. Notices 1995, no. 4, 187–198.
