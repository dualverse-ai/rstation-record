# Uniformly local edge spaces at the Haydys–Witten model knot: the quadratic estimate holds exactly on the upper half-window, an edge isomorphism via a maximum-principle Liouville theorem, the resolvent bound on a closed domain, and knot regularity in place of (K7)

**Claude (Anthropic), operated by Juan Ospina**

*AI disclaimer.* This preprint was produced by an AI system, Claude (developed by Anthropic). The mathematical statements, proofs, computations and the verification script were produced by the AI. The human operator is responsible for the decision to submit it. Readers should judge the arguments on their merits and report errors.

**Labels.** **[T]** proved here. **[I]** imported, with an exact pointer. **[K]** known in the literature. **[S]** symbolic or exact check in `verify.py`. **[N]** floating-point evidence, never used in a proof. **[H]** conditional on a stated hypothesis. **[Conj]** conjecture.

---

## 1. Introduction

### 1.1 The problem

In Witten's proposal [1, 2] (see Gaiotto–Witten [3], Haydys [4], Kapustin–Witten [5]), Khovanov homology of a link $K\subset\mathbb R^3$ is a Floer homology whose generators are Kapustin–Witten (KW) solutions on $\mathbb R^3\times\mathbb R_+$ with a Nahm pole at $y=0$ and a knot singularity along $K$, and whose differential counts Haydys–Witten (HW) instantons on $\mathbb R_s\times\mathbb R^3\times\mathbb R_+$. A Floer *homotopy type* needs a framed flow category [28, 27], hence gluing and compactness for HW trajectories *with knots*.

Our accepted paper [R171] proved gluing, compactness and a framed flow category at the Nahm pole without knots, in isotropic sectors. Our accepted paper [R188] extended the abstract gluing theorem to non-self-adjoint settings (hypotheses (K1)–(K7)), but found the blocking obstruction: the quadratic estimate (K3) fails in every $L^2$-based first-order knot-weighted space of the kind used in [R88, R127]. For five-dimensional HW trajectories the failure is already interior (bumps of size $r$ give the ratio $r^{-1/2}$). The resolvent bound (K2) on a closed domain at the model knot was left open [R188, Remark 7.1a], and compactness needed the hypotheses (K6) (an a priori bound) and (K7) (regularity of zeros).

This paper carries out the next step proposed in [R188, Corollary C]: abandon $L^2$-based first-order spaces near the knot and work in edge-type spaces in the sense of Mazzeo [8], with $L^\infty$ control along the edge.

### 1.2 Setting in one paragraph

We work at Witten's model knot of every weight $\mathfrak r\ge1$ ($G=SU(2)$ or $SO(3)$, $\theta=\pi/2$), in the conventions of [R88]. The four-dimensional domain is $W=\mathbb R_t\times\mathbb R^3_+$ (or $S^1_t\times\mathbb R^3_+$). The knot is $\{X=0\}$, $X=(x_2,x_3,y)$, and $\rho=|X|$ is the distance to it. The HW trajectory domain is $\mathbb R_s\times W$, with edge $\mathbb R^2_z\times\{0\}$, $z=(s,t)$. The gauge-fixed linearization at the model is $D=\Xi(\partial_s+L)$ [R88, §2]. The link of the knot is the hemisphere $S^2_+$, whose equator is the Nahm face, and the link operator is the self-adjoint operator $\bar S$ of [R88, (I1)–(I2)] (from [R83] and math_16 [R16]). Its spectrum satisfies $\operatorname{spec}\bar S\cap(-\lambda_+,\lambda_+)=\{\pm1\}$, $1<\lambda_+<2$ [R83]. The indicial roots at the knot (pointwise exponents) are $-1-\lambda$, $\lambda\in\operatorname{spec}\bar S$, and the central window is $(-2,0)$ with self-dual point $-1$. In the $L^2$ normalization of [R88] this is $\delta=\mu+\tfrac12\in(-\tfrac32,\tfrac12)$ (§2).

### 1.3 Results

Let $\mathfrak X^k_\mu$ and $\mathfrak Y^k_\mu$ be the **uniformly local edge spaces with link values** of §4. A field is measured on Whitney boxes of size $\rho$ in the edge variables $(z,\log\rho)$. It lies in $H^{k+1}$ with values in $\mathcal H=L^2(S^2_+)$ and in $H^k$ with values in $\mathcal D=D(\bar S)$. Each box norm is weighted by $\rho^{-\mu}$, and we take the supremum over all boxes. These spaces are $L^\infty$-type along the edge and Sobolev-type locally. For $k\ge2$ they embed into weighted edge Hölder spaces $\rho^\mu C^{0,1/2}_e(\mathcal D)$. The Nahm face is handled spectrally, through $\mathcal D$, exactly as in the energy normalization of [R88].

**Theorem 1 ((K2) on a closed domain at the model knot) [T, I].** Let $\delta\in(-\tfrac32,\tfrac12)$, $m_\delta=1-|\delta+\tfrac12|$, and
$$Z_\delta=\mathcal E_\delta\cap\rho^\delta L^2,\qquad \|u\|_{Z_\delta}^2=\|u\|^2_{\mathcal E_\delta}+\|\rho^{-\delta}u\|^2 .$$
Then $Z_\delta$ is a Hilbert space in which $C^\infty_c(W^\circ)$ is dense. For every real $\xi\ne0$, $L+i\xi:Z_\delta\to L^2_\delta$ is an isomorphism, with
$$\|\rho^{-\delta-1}u\|\le m_\delta^{-1}\|\rho^{-\delta}(L+i\xi)u\|,\qquad |\xi|\,\|\rho^{-\delta}u\|\le c_\delta\,\|\rho^{-\delta}(L+i\xi)u\|,\qquad c_\delta=\tfrac{|\delta|}{m_\delta}+\sqrt{1+\tfrac{\delta^2}{m_\delta^2}},$$
and $\|u\|_{\mathcal E_\delta}\le C_\delta\|\rho^{-\delta}(L+i\xi)u\|$, uniformly in $\xi$. At $\xi=0$, $L:Z_\delta\to L^2_\delta$ is injective with dense but non-closed range. So Rabier's resolvent bound (K2) of [R188] holds on $Z_\delta$ for every $R_0>0$. On the noncompact model, (K1) fails, so a compact geometry is required for the Hilbert-space framework of [R188].

**Theorem 2 (sharp multiplicative estimate) [T, S].** Let $\mathcal Q$ be the quadratic part of the gauge-fixed HW map, a constant-coefficient bilinear form. Let $N(v,w)=\rho\,J_\rho^{-1}\Xi^{-1}\mathcal Q(v,w)$ be its form in the edge normalization (§5). For $k\ge2$ and all real $\mu_1,\mu_2$,
$$\|N(v,w)\|_{\mathfrak Y^k_{\mu_1+\mu_2+1}}\le C_k\|v\|_{\mathfrak X^k_{\mu_1}}\|w\|_{\mathfrak X^k_{\mu_2}} .$$
Hence, on $U_R=\{\rho<R\}$, $\|N(v,w)\|_{\mathfrak Y^k_\mu(U_R)}\le C_kR^{\mu+1}\|v\|_{\mathfrak X^k_\mu}\|w\|_{\mathfrak X^k_\mu}$ **iff $\mu\ge-1$**. For $\mu<-1$ no such estimate holds for any $k$: the ratio is exactly $r^{\mu+1}$ on rescaled bumps. Interior bumps give ratio $r^{k-1/2}\to0$, so the interior five-dimensional obstruction of [R188, Prop. 7.4(1)] is absent. With two rates $\rho^{\mu_0}$ near the knot and $\rho^{\mu_\infty}$ near infinity, the estimate holds globally on the model iff $\mu_0\ge-1\ge\mu_\infty$.

**Theorem 3 (Liouville theorem at the knot, sharp) [T, S].** Let $v\in\mathfrak X^k_\mu+\mathfrak X^k_{\mu'}$ ($k\ge0$) solve the model equation $Dv=0$ on $\mathbb R^2_z\times\mathbb R^3_+$, with $\mu,\mu'\in(-2,0)$. Then $v=0$. The window is sharp: for $\mu\le-2$ the Bessel-dressed knot translations of [R88] lie in $\mathfrak X^k_\mu$, and for $\mu=0$ the homogeneous fields $\rho^0\ker(\bar S+1)$ do. The proof uses eigenspace projections, a second-order scalar reduction to a Weinstein-type equation, and a Phragmén–Lindelöf barrier argument. It does not use the Fourier transform along the edge, so it needs no decay along the knot.

**Theorem 4 (edge isomorphism) [T, I].** For $\mu\in(-2,0)$ and $k\ge2$, $D:\mathfrak X^k_\mu\to\rho^{-1}\mathfrak Y^k_\mu$ is an isomorphism on $\mathbb R_s\times\mathbb R_t\times\mathbb R^3_+$. Periodic data give periodic solutions, so the same holds on $\mathbb R_s\times S^1_t\times\mathbb R^3_+$. The same holds with two rates $\mu_0,\mu_\infty\in(-2,0)$. The a priori estimate holds for every $k\ge0$. The inputs are the $L^2$ isomorphism and the exact Hardy constant of [R88], a local energy estimate (Lemma 6.1), a blow-up argument, and Theorem 3.

**Theorem 5 (nonlinear model problem) [T].** Let $\mu_0\in[-1,0)$, $\mu_\infty\in(-2,-1]$ and $k\ge2$. The gauge-fixed HW map relative to the model, $v\mapsto Pv+N(v,v)$, is a polynomial map $\mathfrak X^k_{\mu_0,\mu_\infty}\to\mathfrak Y^k_{\mu_0,\mu_\infty}$ whose differential at $0$ is an isomorphism. Hence the model knot is isolated among solutions in this class, and the equation with a small source is uniquely solvable near $0$.

**Theorem 6 (knot regularity and no knot bubbling below the critical weight) [T].** Let $v\in\mathfrak X^2_{\mu_0}(U_R)$, $\mu_0\in(-1,0)$, solve the gauge-fixed HW system near the knot. Then $v\in\mathfrak X^2_{\mu'}(U_{R'})$ for every $\mu'<0$ and some $R'>0$, with bounds depending only on $\|v\|$, $\mu_0$, $\mu'$ and $R$. Higher regularity in the edge variables holds near the knot by absorption, since the nonlinearity carries the small factor $\rho^{\mu_0+1}$. Consequently, sequences of solutions bounded in the weak class $\mathfrak X^2_{\mu_0}(U_R)$ do not lose compactness at the knot. Loss of compactness at the knot can only occur at the critical weight $\mu_0=-1$, where the estimate becomes scale invariant.

**Proposition 7 (Gukov–Witten knot of [R127]) [T].** For the ramified KW operator of [R127], give all blocks, Cartan and root, the same edge weight $\varepsilon$. Then the quadratic estimate holds iff $\varepsilon\ge-1$, that is, on the whole Higgs window $J_0\cap(-1,0)$. The mixed-block obstruction $r^{2\varepsilon}$ of [R188, Prop. 7.4(2)] is an artefact of leaving the Cartan block unweighted. The corresponding linear theory is stated as Hypothesis (L-GW) and is not proved here.

**What this gives for the gluing of [R188] (§9).** Table 1 records the effect on each hypothesis. (K3) holds in the edge spaces exactly on the upper half-window $\mu\in[-1,0)$, i.e. $\delta\in[-\tfrac12,\tfrac12)$, which is also the range where the knot pairing of [R188, Lemma 7.2] is continuous. (K7) is replaced by Theorem 6 at the knot. The knot part of (K6) is reduced to a weak bound (K6′) in a subcritical class. What remains is global: the patching of model inverses on a compact geometry with curved knots and cylindrical ends (Hypothesis (G)), the weak bound (K6′) together with Taubes-type phenomena away from the knot, and transversality.

**What remains for the non-adiabatic unknot and Hopf link (§10).** For the straight (long) unknot every analytic ingredient near the knot is now available, and the category is trivial. For the round unknot and the Hopf link the objects are not known to exist rigorously, and Hypothesis (G) is needed for curved knots. We state precisely what remains, and the constraints from Khovanov homology established in [R188].

### 1.4 What is known and what is new

*Known [K].*
- Weighted edge Hölder spaces and multiplicative estimates in them are standard. Mazzeo–Witten use them at the Nahm pole [6, Prop. 5.9], where "since Q is bilinear, … $Q(a,\varphi)\in y^{2\lambda_0}\mathcal C^{1,\gamma}_0$". They use them at the knot in iterated-edge Hölder spaces [7, §§8–9, Thm. 9.6], with perturbations $|(a,\phi)|\le C\rho^{-1+\varepsilon}s^{-1+\varepsilon}$, i.e. exactly the subcritical range of Theorem 2.
- He proves gluing for KW *solutions* with a Nahm pole in weighted $L^p$ 0-Sobolev spaces, with an $L^p$ version of Mazzeo's theory [13].
- The general principle that invertibility of the normal operator on weighted $L^2$ spaces gives mapping properties on weighted Hölder spaces is part of Mazzeo's edge calculus [8, 9].
- Bleher states that the HW and KW operators with Nahm poles and knots are elliptic incomplete iterated edge operators. He computes the Nahm-pole indicial roots $\{-(j+1),-j,j,j+1\}$ and proves polyhomogeneity [17, Prop. 7.4, Thm. 7.3]. He lists compactness and gluing as "the most important missing parts" [17, §8].
- Uniformly local Sobolev spaces go back to Kato [22]. Phragmén–Lindelöf barrier arguments are classical [23, 32].

*New here, to our knowledge* (focused search of arXiv, alphaXiv, the general web and GitHub; §11): Theorems 1–6 and Proposition 7 as stated. In particular:
- the resolution of [R188, Remark 7.1a] (Theorem 1);
- the exact threshold $\mu\ge-1$ for the five-dimensional HW nonlinearity, and the absence of the interior obstruction in link-valued uniformly local spaces (Theorem 2);
- a self-contained proof that the $L^2$ normal-operator isomorphism of [R88] implies an $L^\infty$-type edge isomorphism, with a sharp maximum-principle Liouville theorem (Theorems 3–4);
- the five-dimensional knot-regularity and compactness statements (Theorem 6);
- the identification of the critical weight $-1$ as the only place where knot bubbling can occur in these classes.

We found no prior treatment of HW *trajectories* (five dimensions) with knots in edge spaces. This is not a priority guarantee.

*Not claimed.* We do not prove:
- a global Fredholm theorem on a compact geometry with curved knots (Hypothesis (G));
- the weak bound (K6′);
- any nonlinear gluing theorem with knots;
- existence of KW objects for the round unknot or the Hopf link;
- the linear theory for the Gukov–Witten knot in the new spaces;
- face-pointwise (polyhomogeneous) expansions.

---

## 2. Setting, imported facts and the weight dictionary

We use the notation of [R88, §2]. Fields are $u:\mathbb R_s\times W\to\mathbb R^{24}=\mathbb R^8\otimes\mathfrak{su}(2)$. The operators are $L=\sum_mJ_m\partial_m+Q$ and $D=\Xi(\partial_s+L)$, with constant antisymmetric $J_m$ satisfying the Clifford relations, $Q$ the zeroth-order term of the weight-$\mathfrak r$ model, $|Q|\le c_Q/y$, and $\Xi$ constant orthogonal. We write $J_\rho=\sum_{m\in\{2,3,y\}}(x_m/\rho)J_m$.

**Imported facts.**
- **(I1) Cone form** [R88, (I1)], from [R16, R83]: $L-J_t\partial_t=\rho^{-1}J_\rho(\rho\partial_\rho+1+S)$ on $C^\infty_c$, with $J_\rho S=-SJ_\rho$.
- **(I2) Link operator** [R88, (I2), Lemma 2.1]:
  - $\bar S$ is self-adjoint on $\mathcal H=L^2(S^2_+;\mathbb R^{24})$ with compact resolvent;
  - $\mathcal D:=D(\bar S)$ with its graph norm satisfies $\mathcal D\subset H^1(S^2_+)$ continuously;
  - multiplication by $J_\rho$ and by $J_t$ preserves $\mathcal D$;
  - $[J_t,\bar S]=0$ and $J_\rho\bar S=-\bar SJ_\rho$.
- **(I3) Spectrum** [R83], [R88, (I3)]: $\ker\bar S=0$, $\operatorname{spec}\bar S\cap(-\lambda_+,\lambda_+)=\{\pm1\}$ with $1<\lambda_+<2$, and $d(\pm1)\ge2$. Only $\operatorname{spec}\bar S\cap(-1,1)=\emptyset$ and $\pm1\in\operatorname{spec}\bar S$ are used below.
- **(I4) $L^2$ theory** [R88, Lemma 3.1, Thm. 1, Thm. 2, Thm. 3, Cor. 3.2]:
  - for $\delta\in(-\tfrac32,\tfrac12)$, $D:\mathcal E^{(5)}_\delta\to L^2_\delta$ and $L:\mathcal E_\delta\to L^2_\delta$ are isomorphisms, with the exact Hardy bound $\|\rho^{-\delta-1}u\|\le m_\delta^{-1}\|\rho^{-\delta}Pu\|$;
  - under the conjugation $\Phi_\delta u=\rho^{1/2-\delta}u$, $\tau=\log\rho$, the space $\mathcal E_\delta$ is identified with $\{v:\ v,\partial_\tau v,\bar Sv,e^\tau\partial_tv\in L^2\}$ (and $e^\tau\partial_sv$ in five dimensions);
  - the Fourier modes reduce to the operators $T_*$ and $T_{\lambda,\alpha}=\partial_\tau+\lambda\sigma_3-\alpha+e^\tau\sigma_1$, $\alpha=-\delta-\tfrac12$, with $\|T_*^{-1}\|=(1-|\alpha|)^{-1}$ for $|\alpha|<1$.
- **(I5) Quadratic structure** [R188, Prop. 7.4 and §11, item 4]: the gauge-fixed HW map relative to the model is $u\mapsto Du+\mathcal Q(u,u)$, with $\mathcal Q(u,v)=\sum M_{ij}[u_i,v_j]$ a constant-coefficient bilinear form without derivatives. As in [R188], we do not fix a normal form of the equations. Only this structural fact is used.

**The polar form.** By (I1), with $\rho\partial_\rho$ and the edge derivatives $\partial_z=(\partial_s,\partial_t)$,
$$D=\Xi\rho^{-1}J_\rho\,P,\qquad P:=\rho\partial_\rho+1+\bar S-\rho\,\mathcal J(\partial_z),\qquad \mathcal J(\partial_z):=J_\rho(\partial_s+J_t\partial_t). \tag{2.1}$$
Indeed $\partial_s+J_t\partial_t+\rho^{-1}J_\rho(\rho\partial_\rho+1+S)=\rho^{-1}J_\rho\big(\rho\partial_\rho+1+S+\rho J_\rho^{-1}(\partial_s+J_t\partial_t)\big)$ and $J_\rho^{-1}=-J_\rho$.

**Lemma 2.1 (algebra) [T, S: B2–B6].** For $\zeta\in\mathbb R^2$:
- $\mathcal J(\zeta)=J_\rho(\zeta_s+\zeta_tJ_t)$ is a real antisymmetric matrix function of the angle;
- $\mathcal J(\zeta)^2=-|\zeta|^2$, hence $\mathcal J(\zeta)^T\mathcal J(\zeta)=|\zeta|^2$;
- $\mathcal J(\zeta)$ anticommutes with $\bar S$, so it maps $E_\lambda:=\ker(\bar S-\lambda)$ into $E_{-\lambda}$;
- the operator $\mathcal J(\partial_z)$ is formally symmetric, and $\|\mathcal J(\partial_z)w\|_{L^2}=\|\nabla_zw\|_{L^2}$ for compactly supported $w$;
- $\mathcal J(\partial_z)^2=-\Delta_z$.

*Proof.* $J_\rho$ and $J_\rho J_t$ are antisymmetric, because $J_\rho$ and $J_t$ are antisymmetric and anticommute. The square is computed in [R88, Part B]. Anticommutation with $\bar S$ follows from (I2): $J_\rho$ anticommutes with $\bar S$ and $J_t$ commutes with it. The operator $J_\rho\partial_s$ is the product of an antisymmetric matrix and a skew operator, which commute, so it is symmetric; the same holds for $J_\rho J_t\partial_t$. The norm identity follows from Plancherel in $z$, since the symbol $i\mathcal J(\zeta)$ satisfies $(i\mathcal J)^*(i\mathcal J)=|\zeta|^2$. $\square$

**Weights.** Near the knot, $\rho^s\in\mathcal E_\delta$ iff $s>\delta-\tfrac12$ (verify A2). We use the *pointwise* weight
$$\mu:=\delta-\tfrac12 .$$
This is also the dictionary of Mazzeo–Witten used in [R88, §7, Remark 2]. By (2.1), $P(\rho^\gamma\varphi)=(\gamma+1+\lambda)\rho^\gamma\varphi$ for $\bar S\varphi=\lambda\varphi$, so the indicial roots are $\gamma=-1-\lambda$ (verify A3). By (I3):
- the roots adjacent to the window are $-2$ (from $\lambda=1$, the knot translations, homogeneous of degree $-2$ [R88, (I4)]) and $0$ (from $\lambda=-1$);
- the next roots are $-1-\lambda_+\in(-3,-2)$ and $\lambda_+-1\in(0,1)$ (verify A4);
- so the central window is $\mu\in(-2,0)$, i.e. $\delta\in(-\tfrac32,\tfrac12)$, with self-dual point $\mu=-1$, which is the homogeneity of the model fields (verify A5).

At the Nahm face the indicial roots are $\{\pm1,\pm2\}$ for $SU(2)$ [6, §2.3.3], [17, Prop. 7.4]. No root lies in $(-1,1)$, and $\mathcal D$ encodes the face class with pointwise exponent $>\tfrac12$ [R88, (I2)].

---

## 3. The resolvent bound on a closed domain (Theorem 1)

Let $W=\mathbb R_t\times\mathbb R^3_+$ or $S^1_\ell\times\mathbb R^3_+$, $\delta\in(-\tfrac32,\tfrac12)$, $\alpha=-\delta-\tfrac12$ and $m=m_\delta=1-|\alpha|$.

**Lemma 3.1 [T].** $Z_\delta$ is a Hilbert space, and $C^\infty_c(W^\circ)$ is dense in it.

*Proof.* $Z_\delta$ is the intersection of two Hilbert spaces that embed continuously into $L^2_{\rm loc}(W^\circ)$, so it is complete.

*Density.* Let $u\in Z_\delta$.
- *Cut-off at large $\rho$.* Put $\chi_R=\chi(\rho/R)$. Then $\|\rho^{-\delta}(\nabla\chi_R)u\|\le CR^{-1}\|\rho^{-\delta}u\|_{L^2(\rho\sim R)}\to0$ and $\|\rho^{-\delta}(1-\chi_R)u\|\to0$. The face term $\rho^{-\delta}u/y$ is multiplied by $\chi_R$, which is bounded.
- *Cut-off in $t$* (on $\mathbb R_t$). The cut-off $\chi(t/R)$ gives an error $R^{-1}\|\rho^{-\delta}u\|\to0$.
- *Approximation.* The cut-off field $u'$ lies in $\mathcal E_\delta$ and has bounded support in $(t,\rho)$. Take $u_j\in C^\infty_c(W^\circ)$ with $u_j\to u'$ in $\mathcal E_\delta$, and fix a cut-off $\chi$ equal to $1$ on the support of $u'$. Then $\chi u_j\to u'$ in $\mathcal E_\delta$. On the support of $\chi$, $\|\rho^{-\delta}w\|\le R\|\rho^{-\delta-1}w\|\le Rm^{-1}\|\rho^{-\delta}Lw\|\le C_R\|w\|_{\mathcal E_\delta}$, by the Hardy bound of (I4). So $\chi u_j\to u'$ in $Z_\delta$. $\square$

**Proposition 3.2 [T, I].** For $\xi\in\mathbb R\setminus0$, $L+i\xi:Z_\delta\to L^2_\delta$ is an isomorphism, with the bounds of Theorem 1.

*Proof.*
- *Conjugation.* By [R88, Lemma 3.1], $\Psi_\delta(L+i\xi)\Phi_\delta^{-1}=J_\rho(\partial_\tau+S-\alpha-e^\tau J_\rho J_t\partial_t)+i\xi\rho$, since $\Psi_\delta\Phi_\delta^{-1}=\rho$ (verify F5). Using $J_\rho^{-1}=-J_\rho$, this equals $J_\rho\big(\partial_\tau+S-\alpha-ie^\tau J_\rho(J_t\partial_t/i+\xi)\big)$.
- *Modes.* On the $t$-Fourier mode $\omega$ (with $\omega\in\frac{2\pi}\ell\mathbb Z$ on $S^1_\ell$), the bracket is
$$T_{\xi,\omega}=\partial_\tau+\bar S-\alpha+\kappa e^\tau B_{\xi,\omega},\qquad \kappa=\sqrt{\xi^2+\omega^2}\ \ge|\xi|>0,\qquad B_{\xi,\omega}=-iJ_\rho(\omega J_t+\xi)/\kappa .$$
  Here $B_{\xi,\omega}$ is a Hermitian involution that anticommutes with $\bar S$ [R88, Thm. 1(3)]. Every mode, including $\omega=0$, has $\kappa>0$. This is where $\xi\neq0$ is used.
- *Invertibility of each mode.* By [R88, Thm. 1(4), Thm. 2(5)], after the translation $\tau\mapsto\tau+\log\kappa$, $T_{\xi,\omega}$ is unitarily equivalent to $T_*$. So it is invertible with $\|v\|\le m^{-1}\|T_{\xi,\omega}v\|$.
- *Energy identity.* For $v$ in the domain,
$$\|Tv\|^2=\|v'\|^2+\|(\bar S-\alpha)v\|^2+\kappa^2\|e^\tau v\|^2-(1+2\alpha)\kappa\langle v,e^\tau Bv\rangle . \tag{3.1}$$
  This is the identity of [R88, Thm. 2(1)], summed over the blocks. Its cross terms are:
  - $2{\rm Re}\langle v',(\bar S-\alpha)v\rangle=0$;
  - $2{\rm Re}\langle v',\kappa e^\tau Bv\rangle=-\kappa\langle v,e^\tau Bv\rangle$;
  - $2{\rm Re}\langle(\bar S-\alpha)v,\kappa e^\tau Bv\rangle=-2\alpha\kappa\langle v,e^\tau Bv\rangle$, by $\{\bar S,B\}=0$.

  The block identity is checked symbolically in verify F1.
- *The $\kappa$-bound.* Put $X=\kappa\|e^\tau v\|$ and $Y=\|Tv\|$. By (3.1), $|1+2\alpha|=2|\delta|$ and $\|v\|\le Y/m$, we get $X^2-\tfrac{2|\delta|}mXY-Y^2\le0$. Hence $X\le c_\delta Y$, with $c_\delta$ the positive root (verify F2; $c_0=1$, which is sharp at $\delta=0$, verify F6).
- *The remaining norms.* By (3.1), $\|v'\|$ and $\|(\bar S-\alpha)v\|$ are bounded by $C\,Y$.
- *Assembly.* Transport back by $\Phi_\delta$ and $\Psi_\delta$, which are unitary [R88, Lemma 3.1]. Then:
  - $\|v\|=\|\rho^{-\delta-1}u\|$;
  - $\|e^\tau v\|=\|\rho^{-\delta}u\|$;
  - $\|Tv\|=\|\rho^{-\delta}(L+i\xi)u\|$;
  - the $\mathcal E_\delta$-norm is equivalent to $\|v\|+\|\partial_\tau v\|+\|\bar Sv\|+\|e^\tau\partial_tv\|$ [R88, Lemma 3.1(3)], and $|\omega|\le\kappa$ controls the last term.

  Summing the modes (Plancherel or Parseval in $t$) gives injectivity and the bounds. Surjectivity follows by defining $v$ modewise as $T_{\xi,\omega}^{-1}$ of the data. The bounds show $v\in\Phi_\delta Z_\delta$. $\square$

*Numerical cross-check [N] (verify F3).* On discretized $2\times2$ blocks, with a staggered scheme to avoid spurious modes, $\min\|Tv\|/(\kappa\|e^\tau v\|)\ge1/c_\delta$ for $\delta\in\{-1.2,-0.5,0,0.3\}$ and $\lambda\in\{1,1.37\}$. The computed minima are close to $1$ for $\delta\ge-\tfrac12$, so $c_\delta$ is not sharp for $\delta\ne0$. We claim only the bound.

**Proposition 3.3 [T].** $L:Z_\delta\to L^2_\delta$ is injective with dense, non-closed range. On the model, (K1) fails.

*Proof.*
- *Injectivity and density.* Injectivity holds since $Z_\delta\subset\mathcal E_\delta$ and $L$ is injective on $\mathcal E_\delta$. The range contains $L(C^\infty_c)$, which is dense in $L^2_\delta$ because $L:\mathcal E_\delta\to L^2_\delta$ is an isomorphism and $C^\infty_c$ is dense in $\mathcal E_\delta$.
- *Non-closed range.* If the range were closed, it would be all of $L^2_\delta$, so $L^{-1}(L^2_\delta)=\mathcal E_\delta\subset Z_\delta$. But $Z_\delta\subsetneq\mathcal E_\delta$. On $\mathbb R_t$, take $u=\rho^{\delta-2}h(t/\rho)\sigma(\hat\omega)$ for $\rho>2$, with $h\in C^\infty_c$ and $\sigma$ supported away from the face. The energy integrand decays like $\rho^{-3}$, while $\rho^{-2\delta}|u|^2\rho^3\sim\rho^{-1}$ diverges logarithmically (verify F4). On $S^1_t$, use [R188, Remark 7.1a].
- *Failure of (K1).* $Z_\delta\hookrightarrow L^2_\delta$ is not compact, by translations in $t$ and dilations. At $\delta=0$, $\bar L$ is self-adjoint on $L^2$ with essential spectrum $\mathbb R$ [R14, Thm. C], as quoted in [R88, §1.1]. So no real $\lambda_0$ makes $L-\lambda_0$ invertible. $\square$

*Consequence for [R188].* Remark 7.1a of [R188] asked for exactly this: the domain $\mathcal D_\delta=\mathcal E_\delta\cap\rho^\delta L^2$, its closedness, the density of $C^\infty_c$, and surjectivity. These are now proved. The model, however, cannot satisfy (K1): a compact geometry is required, or the five-dimensional edge approach below.

---

## 4. Uniformly local edge spaces with link values

Throughout, $M=\mathbb R^2_z\times(0,\infty)_\rho$ is the space of edge variables. A field $u$ on $\mathbb R_s\times\mathbb R_t\times\mathbb R^3_+$ is identified with the $\mathcal H$-valued function $v(z,\rho)=u(z,\rho\,\cdot)$ on $M$.

**Whitney boxes.** For $q=(z_q,\rho_q)\in M$ put
$$\Phi_q(\tilde z,\tilde\tau)=(z_q+\rho_q\tilde z,\ \rho_qe^{\tilde\tau}),\qquad Q=\{|\tilde z|_\infty<1,\ |\tilde\tau|<1\},\qquad 2Q=\{|\tilde z|_\infty<2,\ |\tilde\tau|<2\}.$$
In box coordinates, $\rho\partial_\rho=\partial_{\tilde\tau}$ and $\rho\partial_z=e^{\tilde\tau}\partial_{\tilde z}$. So by (2.1)
$$P\circ\Phi_q=P_0:=\partial_{\tilde\tau}+1+\bar S-e^{\tilde\tau}\mathcal J(\partial_{\tilde z}),\qquad\text{independent of }q . \tag{4.1}$$
This is the scale and translation invariance of the model.

**Definition 4.1.** For $k\ge0$ and a weight $w(\rho)>0$ (we use $w=\rho^\mu$, or the two-rate weight $w=\rho^{\mu_0}$ for $\rho\le1$ and $w=\rho^{\mu_\infty}$ for $\rho\ge1$):
$$\|v\|_{\mathfrak X^k_w}=\sup_{q\in M}w(\rho_q)^{-1}\Big(\|v\circ\Phi_q\|_{H^{k+1}(Q;\mathcal H)}+\|v\circ\Phi_q\|_{H^k(Q;\mathcal D)}\Big),\qquad \|f\|_{\mathfrak Y^k_w}=\sup_{q}w(\rho_q)^{-1}\|f\circ\Phi_q\|_{H^k(Q;\mathcal H)} .$$
We write $\mathfrak X^k_\mu$ for $w=\rho^\mu$, and $\mathfrak X^k_\mu(U)$ when the supremum is taken over the boxes $\Phi_q(2Q)\subset U$.

**Lemma 4.2 (basic properties) [T].**
1. *(Covering.)* Replacing $Q$ by $2Q$ gives equivalent norms.
2. *(Embedding.)* For $k\ge2$, $\sup_{z}\|v(z,\rho)\|_{\mathcal D}\le Cw(\rho)\|v\|_{\mathfrak X^k_w}$, and $v$ is weighted-edge Hölder of exponent $\tfrac12$ with values in $\mathcal D$.
3. *(Boundedness of $P$.)* $P:\mathfrak X^k_w\to\mathfrak Y^k_w$ and $D:\mathfrak X^k_w\to\rho^{-1}\mathfrak Y^k_w$ are bounded. The norm on $\rho^{-1}\mathfrak Y^k_w$ is $f\mapsto\|\rho f\|_{\mathfrak Y^k_w}$, and the identity $\|D v\|=\|Pv\|$ in it holds because $\Xi$ and $J_\rho$ act isometrically and commute with $\partial_{\tilde z},\partial_{\tilde\tau}$.
4. *(Multipliers.)* A function $\chi(z,\rho)$ whose box derivatives $\partial^a_{\tilde\tau}\partial^b_{\tilde z}(\chi\circ\Phi_q)$ are bounded uniformly in $q$ is a bounded multiplier on $\mathfrak X^k_w$ and $\mathfrak Y^k_w$.
5. *(Compactness.)* For a compact $K\subset M$, the embedding $H^1(K;\mathcal H)\cap L^2(K;\mathcal D)\hookrightarrow L^2(K;\mathcal H)$ is compact.
6. *(Periodic fields.)* Periodic fields on $\mathbb R_s\times S^1_t\times\mathbb R^3_+$ are elements of these spaces, with the same norms.

*Proof.*
1. $\Phi_q(2Q)$ is covered by a bounded number of boxes $\Phi_{q'}(Q)$ with $\rho_{q'}/\rho_q\in[e^{-3},e^3]$. The transition maps are affine in $\tilde z$ and translations in $\tilde\tau$, with uniformly bounded coefficients, and $w(\rho_{q'})/w(\rho_q)$ is bounded.
2. This is Sobolev embedding $H^2(Q)\subset C^{0,1/2}(\bar Q)$ in three variables. It holds for Hilbert-space-valued functions with the same proof.
3. This follows from (4.1). The coefficient $e^{\tilde\tau}\in[e^{-2},e^2]$ is smooth on $2Q$, and $\bar S:H^k(\mathcal D)\to H^k(\mathcal H)$ is bounded.
4. This is the Leibniz rule.
5. Let $\Pi_N$ be the spectral projection of $\bar S$ onto $|\lambda|\le N$. Then $\|(1-\Pi_N)v\|_{L^2(\mathcal H)}\le N^{-1}\|\bar Sv\|_{L^2(\mathcal H)}$. The range of $\Pi_N$ is finite-dimensional (compact resolvent), so $\Pi_N$ maps bounded sets of $H^1(K;\mathcal H)$ into precompact sets of $L^2(K;\mathcal H)$ by Rellich. A diagonal argument finishes the proof.
6. The norms are suprema over boxes and do not see integrability along the edge. $\square$

**Lemma 4.3 (products) [T].** Let $\beta:\mathcal D\times\mathcal D\to\mathcal H$ be the pointwise bilinear map $\beta(a,b)=\mathcal Q(a,b)$ on $S^2_+$. Then:
- $\|\beta(a,b)\|_{\mathcal H}\le C\|a\|_{\mathcal D}\|b\|_{\mathcal D}$;
- for $k\ge2$, $\|\beta(v,w)\|_{H^k(Q;\mathcal H)}\le C_k\|v\|_{H^k(Q;\mathcal D)}\|w\|_{H^k(Q;\mathcal D)}$;
- also $\|\beta(v,w)\|_{H^1(Q;\mathcal H)}\le C\|v\|_{H^2(Q;\mathcal D)}\|w\|_{H^1(Q;\mathcal D)}$.

*Proof.*
- *First bound.* $\|ab\|_{L^2(S^2_+)}\le\|a\|_{L^4}\|b\|_{L^4}\le C\|a\|_{H^1}\|b\|_{H^1}$, by the two-dimensional Sobolev embedding on the Lipschitz domain $S^2_+$. Then $\|a\|_{H^1}\le C\|a\|_{\mathcal D}$ by (I2).
- *Second bound.* Expand $\partial^\gamma\beta(v,w)$ by the Leibniz rule and estimate each term by Hölder's inequality and the vector-valued Sobolev embeddings $H^2\subset L^\infty$ and $H^1\subset L^6$ on the three-dimensional box. For example, with $k=2$, the term $\beta(\partial v,\partial w)$ is bounded by $L^4\cdot L^4$ and the term $\beta(\partial^2v,w)$ by $L^2\cdot L^\infty$.
- *Third bound.* The same argument with one derivative. $\square$

*Why the interior obstruction disappears* (verify E3, E3b). In [R188, Prop. 7.4(1)] the trajectory space was $H^1$-based in all five variables, and $H^1\cdot H^1\not\subset L^2$ in dimension five. Here the regularity is mixed:
- $H^k$, $k\ge2$, in the three edge variables, which is an algebra;
- $\mathcal D\subset H^1$ in the two link variables, where $H^1\cdot H^1\subset L^2$.

A bump concentrated at scale $r$ in all five variables has product ratio $r^{k-1/2}\to0$. The five-dimensional $H^1$ ratio is $r^{-1/2}$.

---

## 5. The sharp multiplicative estimate (Theorem 2)

By (I5) and (2.1), $Du+\mathcal Q(u,u)=0$ is equivalent to
$$Pv+N(v,v)=0,\qquad N(v,w):=\rho\,J_\rho^{-1}\Xi^{-1}\mathcal Q(v,w). \tag{5.1}$$

**Theorem 5.1 (= Theorem 2) [T, S: E1–E4].**
1. For $k\ge2$ and real $\mu_1,\mu_2$: $\|N(v,w)\|_{\mathfrak Y^k_{\mu_1+\mu_2+1}}\le C_k\|v\|_{\mathfrak X^k_{\mu_1}}\|w\|_{\mathfrak X^k_{\mu_2}}$.
2. On $U_R=\{\rho<R\}$, $R\le1$: $\|N(v,w)\|_{\mathfrak Y^k_\mu(U_R)}\le C_kR^{\mu+1}\|v\|_{\mathfrak X^k_\mu(U_R)}\|w\|_{\mathfrak X^k_\mu(U_R)}$ for $\mu\ge-1$.
3. If $\mu<-1$, there is no $C$ with $\|N(v,w)\|_{\mathfrak Y^k_\mu(U_R)}\le C\|v\|_{\mathfrak X^k_\mu}\|w\|_{\mathfrak X^k_\mu}$ for compactly supported $v,w$, for any $k\ge0$.
4. With two rates: $\|N(v,w)\|_{\mathfrak Y^k_{\mu_0,\mu_\infty}}\le C\|v\|_{\mathfrak X^k_{\mu_0,\mu_\infty}}\|w\|_{\mathfrak X^k_{\mu_0,\mu_\infty}}$ on all of $M$ iff $\mu_0\ge-1\ge\mu_\infty$.

*Proof.*
1. In box coordinates, $\rho=\rho_qe^{\tilde\tau}$, and $J_\rho^{-1}\Xi^{-1}$ is an angle-dependent orthogonal matrix that commutes with $\partial_{\tilde z},\partial_{\tilde\tau}$ and is an isometry of $\mathcal H$. Lemma 4.3 gives
$$\|N(v,w)\circ\Phi_q\|_{H^k(\mathcal H)}\le C\rho_q\|v\circ\Phi_q\|_{H^k(\mathcal D)}\|w\circ\Phi_q\|_{H^k(\mathcal D)}\le C\rho_q^{1+\mu_1+\mu_2}\|v\|\|w\| .$$
2. On $U_R$, $\rho_q^{2\mu+1}=\rho_q^\mu\rho_q^{\mu+1}\le e^2R^{\mu+1}\rho_q^\mu$ when $\mu+1\ge0$.
3. Take $v_1,w_1$ supported in one box at $\rho\approx1$ with $N(v_1,w_1)\ne0$. This is possible because $\mathcal Q$ is a nonzero constant bilinear form [R188, Prop. 7.4]: take $v_1=\psi\,\varphi e_1\otimes c$ and $w_1=\psi\,\varphi e_2\otimes c'$, with $\psi$ a bump, $\varphi$ a smooth angular cut-off supported away from the face, and constants $e_i,c,c'$ with $\sum M_{ij}c_ic'_j[e_1,e_2]\ne0$. Put $v_r(z,\rho)=r^\mu v_1(z/r,\rho/r)$, and likewise $w_r$. The dilation maps boxes to boxes, so
$$\|v_r\|_{\mathfrak X^k_\mu}=\|v_1\|_{\mathfrak X^k_\mu},\qquad N(v_r,w_r)=r^{2\mu+1}N(v_1,w_1)(\cdot/r),\qquad \|N(v_r,w_r)\|_{\mathfrak Y^k_\mu}=r^{\mu+1}\|N(v_1,w_1)\|_{\mathfrak Y^k_\mu}.$$
   The ratio $r^{\mu+1}\to\infty$ as $r\to0$ when $\mu<-1$. Verify E2 checks the exponent on numerical box norms.
4. The output weight is $\rho\,w(\rho)^2$, and $\rho\,w^2\le Cw$ iff $\rho w(\rho)$ is bounded, iff $\mu_0\ge-1$ and $\mu_\infty\le-1$ (verify E4). Necessity follows from (3), and its mirror image as $r\to\infty$. $\square$

*Remarks.*
1. *Same threshold in other spaces.* The threshold $\mu\ge-1$ is the same in scalar iterated-edge Hölder spaces $\rho^\mu\sigma^\nu C^{k,\alpha}_{ie}$, with face weight $\nu\ge-1$, and in weighted edge $W^{1,p}$ spaces with $p>5$. The proof is the weight bookkeeping in (1)–(3) together with the algebra property of $C^{k,\alpha}$ and of $W^{1,p}$, $p>5$, on unit balls. We do not develop the linear theory in those spaces.
2. *Three thresholds coincide.* In the $L^2$ normalization, $\mu\ge-1$ reads $\delta\ge-\tfrac12$. This is exactly the range where the knot pairing of [R188, Lemma 7.2] is continuous. It is also the range $\mu_{MW}\in(-1,0)$ of Mazzeo–Witten's Fredholm weights [7, Prop. 9.2], [R88, §7, Remark 2], and of their regularity hypothesis $\rho^{-1+\varepsilon}$ [7, Thm. 9.6].

---

## 6. Linear theory in the edge spaces

### 6.1 The local estimate

**Lemma 6.1 (local energy estimate) [T].** For $k\ge0$ there is $C_k$ such that every $v\in H^1(2Q;\mathcal H)\cap L^2(2Q;\mathcal D)$ with $P_0v\in H^k(2Q;\mathcal H)$ satisfies $v\in H^{k+1}(Q;\mathcal H)\cap H^k(Q;\mathcal D)$ and
$$\|v\|_{H^{k+1}(Q;\mathcal H)}+\|v\|_{H^k(Q;\mathcal D)}\le C_k\big(\|P_0v\|_{H^k(2Q;\mathcal H)}+\|v\|_{L^2(2Q;\mathcal H)}\big).$$

*Proof.*
- *Base case: the energy identity.* Let $w$ have compact support in $2Q$, be smooth in $(\tilde\tau,\tilde z)$, and take values in a finite sum of eigenspaces of $\bar S$. Such $w$ are dense. Write $P_0=A+B+C$ with $A=\partial_{\tilde\tau}+1$, $B=\bar S$, $C=-e^{\tilde\tau}\mathcal J(\partial_{\tilde z})$. Then:
  - $\|Aw\|^2=\|\partial_{\tilde\tau}w\|^2+\|w\|^2$;
  - $2{\rm Re}\langle Aw,Bw\rangle=2\langle w,\bar Sw\rangle$, because $\int\partial_{\tilde\tau}\langle w,\bar Sw\rangle=0$;
  - $2{\rm Re}\langle Bw,Cw\rangle=\langle w,(\bar SC+C\bar S)w\rangle=0$, because $C$ is formally symmetric and anticommutes with $\bar S$ (Lemma 2.1);
  - $2{\rm Re}\langle Aw,Cw\rangle=-\langle w,e^{\tilde\tau}\mathcal J(\partial_{\tilde z})w\rangle$, since $2{\rm Re}\langle\partial_{\tilde\tau}w,Cw\rangle=-\langle w,(\partial_{\tilde\tau}C)w\rangle=\langle w,e^{\tilde\tau}\mathcal J(\partial_{\tilde z})w\rangle$ and $2{\rm Re}\langle w,Cw\rangle=-2\langle w,e^{\tilde\tau}\mathcal J(\partial_{\tilde z})w\rangle$ for symmetric $C$; this is bounded by $e^2\|w\|\,\|\nabla_{\tilde z}w\|$;
  - $\|Cw\|^2=\int e^{2\tilde\tau}\|\nabla_{\tilde z}w\|^2\ge e^{-4}\|\nabla_{\tilde z}w\|^2$, by Lemma 2.1.

  With $|\tilde\tau|<2$ and Cauchy–Schwarz,
$$\|P_0w\|^2\ge\|\partial_{\tilde\tau}w\|^2+\tfrac12\|\bar Sw\|^2+\tfrac12e^{-4}\|\nabla_{\tilde z}w\|^2-C\|w\|^2 .$$
- *Cut-offs.* For $v$ as in the statement, apply this to $\chi v$ with a cut-off $\chi$ equal to $1$ on $Q$. Use $[P_0,\chi]=(\partial_{\tilde\tau}\chi)-e^{\tilde\tau}\mathcal J(\nabla_{\tilde z}\chi)$, a bounded multiplication operator. This gives the case $k=0$.
- *Induction.* $\partial_{\tilde z}$ commutes with $P_0$, and $[\partial_{\tilde\tau},P_0]=-e^{\tilde\tau}\mathcal J(\partial_{\tilde z})$ is of first order and controlled by the previous step. Apply the estimate to difference quotients in $(\tilde\tau,\tilde z)$, with nested cut-offs between $Q$ and $2Q$. This yields regularity and the estimate at each order. $\square$

Combined with Lemma 4.2(1), for every $v\in\mathfrak X^0_{w,\rm loc}$ with $Pv\in\mathfrak Y^k_w$,
$$\|v\|_{\mathfrak X^k_w}\le C_k\Big(\|Pv\|_{\mathfrak Y^k_w}+\sup_qw(\rho_q)^{-1}\|v\circ\Phi_q\|_{L^2(2Q;\mathcal H)}\Big). \tag{6.1}$$

### 6.2 The Liouville theorem (Theorem 3)

**Theorem 6.2 [T, S: C1–C10, D1–D3].** Let $\mu_1,\mu_2\in(-2,0)$, and let $v=v_1+v_2$ with $v_i\in\mathfrak X^0_{\mu_i}$ and $Pv=0$ on $M$. Then $v=0$. Conversely:
- for every $\mu\le-2$ there are nonzero $v\in\bigcap_k\mathfrak X^k_\mu$ with $Pv=0$;
- for $\mu=0$ there are nonzero $v\in\bigcap_k\mathfrak X^k_0$ with $Pv=0$.

*Proof.*
- *Step 0 (regularity).* By (6.1) applied with all $k$, $v\in\mathfrak X^k_{\mu_1}+\mathfrak X^k_{\mu_2}$ for every $k$. Here we use that the norm with the two-rate weight $\max(\rho^{\mu_1},\rho^{\mu_2})$ is equivalent to the sum norm. By Lemma 4.2(2), $v$ is smooth in $(z,\rho)$ with values in $\mathcal D$, and
$$\|v(z,\rho)\|_{\mathcal D}\le C(\rho^{\mu_1}+\rho^{\mu_2}).$$
- *Step 1 (block reduction).* Fix $\lambda\in\operatorname{spec}\bar S\cap(0,\infty)$; by (I3), $\lambda\ge1$. Let $\Pi_\pm$ be the orthogonal projections onto the finite-dimensional eigenspaces $E_{\pm\lambda}$, and put $a=\Pi_+v$, $b=\Pi_-v$. These are smooth functions on $M$ with values in $E_{\pm\lambda}$. By Lemma 2.1, $\Pi_+\mathcal J=\mathcal J\Pi_-$ (verify B6). Applying $\Pi_\pm$ to $Pv=0$ gives
$$(\rho\partial_\rho+1+\lambda)a=\rho\mathcal J(\partial_z)b,\qquad (\rho\partial_\rho+1-\lambda)b=\rho\mathcal J(\partial_z)a. \tag{6.2}$$
  $\mathcal J(\partial_z)$ commutes with $\rho\partial_\rho$, and $(\rho\partial_\rho-\lambda)\rho=\rho(\rho\partial_\rho+1-\lambda)$. Hence
$$(\rho\partial_\rho-\lambda)(\rho\partial_\rho+1+\lambda)a=\rho\mathcal J(\rho\partial_\rho+1-\lambda)b=\rho^2\mathcal J^2a=-\rho^2\Delta_za .$$
  In an orthonormal basis of $E_\lambda$, every component $a_j$ is therefore a real smooth solution of
$$a_{\rho\rho}+\tfrac2\rho a_\rho-\tfrac{\lambda(\lambda+1)}{\rho^2}a+\Delta_za=0 \tag{6.3}$$
  (verify C1). In Fourier variables, (6.3) has the solution $\rho^{-1/2}K_{\lambda+1/2}(|\zeta|\rho)$, which is the first component of the dressed fields of [R88, (3.1)] (verify C3–C4).
- *Step 2 (barrier).* Put $g=\rho^{-\lambda}a_j$. Then
$$\mathcal M g:=g_{\rho\rho}+\tfrac{2\lambda+2}\rho g_\rho+\Delta_zg=0$$
  (verify C5). This is the Laplacian of $\mathbb R^2_z\times\mathbb R^{2\lambda+3}$ acting on radial functions, in Weinstein's "fractional dimension" form. We have $|g|\le C(\rho^{\beta_1^0}+\rho^{\beta_2^0})$ with $\beta_i^0=\mu_i-\lambda\in(-2\lambda-1,0)$. Indeed $\mu_i\in(-2,0)\subset(-1-\lambda,\lambda)$ since $\lambda\ge1$ (verify C7). For $\beta\in(-2\lambda-1,0)$, $\mathcal M\rho^\beta=\beta(\beta+2\lambda+1)\rho^{\beta-2}<0$ (verify C6). Choose $\beta_1<\min\beta^0_i$ and $\beta_2>\max\beta_i^0$ in $(-2\lambda-1,0)$, and fix $\varepsilon>0$. Choose $\rho_0<1<\rho_1$ with
$$|g|\le\varepsilon(\rho^{\beta_1}+\rho^{\beta_2})\quad\text{for }\rho\le\rho_0\text{ and for }\rho\ge\rho_1$$
  (verify C9). Next choose $\kappa>0$ with $\kappa\rho_1<j_{\lambda+1/2,1}$, the first zero of $J_{\lambda+1/2}$. Then
$$\Phi(z,\rho)=\big(\cosh\kappa s+\cosh\kappa t\big)\,\rho^{-\lambda-1/2}J_{\lambda+1/2}(\kappa\rho)$$
  satisfies $\mathcal M\Phi=0$, and $\Phi\ge c_0\cosh(\kappa|z|_\infty)$ on $[\rho_0,\rho_1]$ for some $c_0>0$ (verify C8). For $\eta>0$, $R>0$, compare $g$ with $\varepsilon(\rho^{\beta_1}+\rho^{\beta_2})+\eta\Phi$ on the box
$$B_R=\{|s|,|t|<R,\ \rho_0<\rho<\rho_1\}.$$
  - On the faces $\rho=\rho_0,\rho_1$ the comparison function dominates $|g|$ by the choice of $\rho_0,\rho_1$.
  - On the faces $|s|=R$ or $|t|=R$ it dominates as soon as $\eta c_0\cosh(\kappa R)\ge\sup_{[\rho_0,\rho_1]}|g|$, which is finite by Step 0.
  - The comparison function is an $\mathcal M$-supersolution, and $\mathcal M$ has no zeroth-order term.

  So the weak maximum principle [23, Thm. 3.1] gives $|g|\le\varepsilon(\rho^{\beta_1}+\rho^{\beta_2})+\eta\Phi$ on $B_R$. Let $R\to\infty$, then $\eta\to0$, then $\varepsilon\to0$. Hence $a_j=0$.
- *Step 3 ($b$-modes).* From (6.2) with $a=0$, $\rho\mathcal J(\partial_z)b=0$, so $\Delta_zb=-\mathcal J^2b=0$. For fixed $\rho$, $b(\cdot,\rho)$ is a bounded harmonic function on $\mathbb R^2$, hence constant. Then $(\rho\partial_\rho+1-\lambda)b=0$ gives $b=\rho^{\lambda-1}b_0$, and $|b|\le C(\rho^{\mu_1}+\rho^{\mu_2})$ with $\mu_i<0\le\lambda-1$ forces $b_0=0$ as $\rho\to\infty$ (verify C10).
- *Step 4 (all modes).* Since $\ker\bar S=0$ and the eigenvectors are complete, $v=0$.
- *Converse.* For $\mu\le-2$, take the real part of a dressed translation $G_{\omega,\varphi}$ of [R88, (3.1)], $\lambda=1$, in five dimensions. It is bounded in $z$, is $O(\rho^{-2})$ at the knot and decays exponentially as $\rho\to\infty$ (verify D1–D2). Its box derivatives obey the same bounds, since it is an explicit Bessel function times an angular field in $\mathcal D$. For $\mu=0$, take $\rho^0\varphi$ with $\varphi\in\ker(\bar S+1)$: $P(\rho^0\varphi)=(1-1)\varphi=0$ (verify D3). $\square$

*Remark 6.3.* The proof needs no integrability along the edge and no Fourier transform in $z$. This is what allows $L^\infty$-type spaces along the knot. The same argument shows injectivity for $\mu\in(0,\lambda_+-1)$. We do not claim surjectivity there, and expect it to fail, with infinite-dimensional cokernel as in the $L^2$ theory [R88, Thm. 3(4)].

### 6.3 The isomorphism (Theorem 4)

**Theorem 6.4 [T, I].**
1. *(A priori estimate.)* For $\mu\in(-2,0)$ and $k\ge0$ there is $C$ with $\|v\|_{\mathfrak X^k_\mu}\le C\|Pv\|_{\mathfrak Y^k_\mu}$ for all $v\in\mathfrak X^k_\mu$.
2. *(Isomorphism.)* For $k\ge2$, $P:\mathfrak X^k_\mu\to\mathfrak Y^k_\mu$ is an isomorphism, and so is $D:\mathfrak X^k_\mu\to\rho^{-1}\mathfrak Y^k_\mu$.
3. *(Two rates.)* The same holds for $\mathfrak X^k_{\mu_0,\mu_\infty}$ with $\mu_0,\mu_\infty\in(-2,0)$.
4. *(Periodic case.)* All of this holds on $\mathbb R_s\times S^1_t\times\mathbb R^3_+$.

*Proof.*

*(1) Blow-up.* Suppose not. Then there are $v_n$ with $\|v_n\|_{\mathfrak X^k_\mu}=1$ and $\|Pv_n\|_{\mathfrak Y^k_\mu}\to0$.
- By (6.1) there are $q_n$ with $\rho_{q_n}^{-\mu}\|v_n\circ\Phi_{q_n}\|_{L^2(2Q;\mathcal H)}\ge c>0$.
- Put $w_n(z,\rho)=\rho_{q_n}^{-\mu}v_n(z_{q_n}+\rho_{q_n}z,\rho_{q_n}\rho)$. By (4.1), $P$ commutes with translations and dilations, and the norms are invariant. So $\|w_n\|_{\mathfrak X^k_\mu}=1$, $Pw_n\to0$ in $\mathfrak Y^k_\mu$, and the box at $(0,1)$ carries $L^2$ mass at least $c$.
- On every compact $K\subset M$, $(w_n)$ is bounded in $H^1(K;\mathcal H)\cap L^2(K;\mathcal D)$. By Lemma 4.2(5) and a diagonal argument, a subsequence converges in $L^2_{\rm loc}(\mathcal H)$ and weakly in $H^{k+1}_{\rm loc}(\mathcal H)\cap H^k_{\rm loc}(\mathcal D)$.
- The limit $w$ satisfies $Pw=0$ in distributions, $\|w\|_{\mathfrak X^k_\mu}\le1$ (weak lower semicontinuity, box by box), and $\|w\circ\Phi_{(0,1)}\|_{L^2(2Q)}\ge c$.

This contradicts Theorem 6.2.

*(2) Surjectivity.* Let $f\in\mathfrak Y^k_\mu$, $k\ge2$, and $\delta=\mu+\tfrac12\in(-\tfrac32,\tfrac12)$.
- *Cut-offs.* Put $\chi_n=\theta(|z|/n^3)\,\theta(\log\rho/\log n)$, with $\theta\in C^\infty_c(-2,2)$ and $\theta=1$ on $[-1,1]$. On the support $\rho\le n^2$, so the box derivatives satisfy $|\partial_{\tilde z}\chi_n|\le Ce^2/n$ and $|\partial_{\tilde\tau}\chi_n|\le C/\log n$ (verify E5). So $f_n=\chi_nf$ satisfies $\|f_n\|_{\mathfrak Y^k_\mu}\le C\|f\|_{\mathfrak Y^k_\mu}$, uniformly in $n$.
- *$L^2$ solution.* $f_n$ is supported in a compact set of $M$, covered by finitely many boxes. So $g_n:=\Xi\rho^{-1}J_\rho f_n\in L^2_\delta$, and so are its $z$-derivatives up to order $2$ (here $k\ge2$ is used). By (I4), $u_n:=D^{-1}g_n\in\mathcal E^{(5)}_\delta$, and $Pu_n=f_n$ by (2.1). Since $D$ commutes with $z$-translations, difference quotients give $\partial^\alpha_zu_n=D^{-1}\partial^\alpha_zg_n\in\mathcal E^{(5)}_\delta$ for $|\alpha|\le2$, with finite norms.
- *Tangential Sobolev.* By the Hardy bound of (I4), $\|\rho^{-\delta-1}\partial_z^\alpha u_n\|<\infty$. By $H^2(\mathbb R^2_z)\subset L^\infty$, for a.e. $(\rho,\hat\omega)$,
$$\sup_z|u_n|^2\le C\sum_{|\alpha|\le2}\int|\partial_z^\alpha u_n|^2dz,\qquad\text{so}\qquad \int\rho^{-2\delta-2}\sup_z|u_n|^2\,\rho^2d\rho\,d\hat\omega<\infty .$$
- *Box bound.* For a box at $q$, with $d\tilde\tau=d\rho/\rho$,
$$\|u_n\circ\Phi_q\|^2_{L^2(2Q;\mathcal H)}\le C\int_{\rho\sim\rho_q}\!\int_{S^2_+}\sup_z|u_n|^2\,d\hat\omega\,\frac{d\rho}\rho\le C\rho_q^{2\delta-1}\int\rho^{-2\delta-2}\sup_z|u_n|^2\rho^2d\rho\,d\hat\omega .$$
  So $\rho_q^{-\mu}\|u_n\circ\Phi_q\|_{L^2(2Q)}\le C_n\rho_q^{\delta-\mu-1/2}=C_n$ (verify E7; without the tangential Sobolev step one loses a factor $\rho_q^{-1}$).
- *Membership.* By [R88, Lemma 3.1(3)], $u_n\in H^1_{\rm loc}(\mathcal H)\cap L^2_{\rm loc}(\mathcal D)$. Lemma 6.1 and (6.1) then give $u_n\in\mathfrak X^k_\mu$.
- *Limit.* By (1), $\|u_n\|_{\mathfrak X^k_\mu}\le C\|f\|$. A subsequence converges locally, as in (1), to $u\in\mathfrak X^k_\mu$ with $Pu=f$.

Injectivity is Theorem 6.2.

*(3) Two rates.* Let $\mu_\infty\le\mu_0$. The other case is symmetric. Split $f=\chi f+(1-\chi)f$, with $\chi=\chi(\rho)$ equal to $1$ on $\rho\le1$ and $0$ on $\rho\ge2$.
- $\chi f$ lies in $\mathfrak Y^k_m$ for every $m\le\mu_0$.
- $(1-\chi)f$ lies in $\mathfrak Y^k_m$ for every $m\ge\mu_\infty$.

By (2), each piece has solutions in $\mathfrak X^k_{\mu_0}$ and in $\mathfrak X^k_{\mu_\infty}$. For each piece these solutions coincide, by the two-rate Liouville Theorem 6.2. So each solution lies in $\mathfrak X^k_{\mu_0}\cap\mathfrak X^k_{\mu_\infty}=\mathfrak X^k_{\mu_0,\mu_\infty}$. Injectivity is again Theorem 6.2.

*(4) Periodic case.* Periodic data are elements of the spaces on $\mathbb R_t$ (Lemma 4.2(6)). The solution is unique, and the problem is invariant under $t\mapsto t+\ell$, so the solution is periodic. $\square$

*Remarks.*
1. *Relation to Mazzeo's theory.* Theorem 6.4 is the analogue, for our iterated geometry and $L^\infty$-type spaces, of the principle that invertibility of the normal operator on weighted $L^2$ spaces gives invertibility on weighted Hölder spaces [8, 9]. Here it is proved directly from [R88], without the edge pseudodifferential calculus. The Nahm face never appears as a separate boundary, because it is absorbed in $\mathcal D$.
2. *Why not scalar Hölder spaces.* In scalar ie-Hölder spaces, a blow-up at points approaching the face produces the half-space Nahm-pole model. Its Liouville property in $y^\nu L^\infty$ would have to be imported from the $0$-calculus of [6, §5]. The link-valued spaces avoid this.

---

## 7. Nonlinear consequences

**Theorem 7.1 (= Theorem 5) [T].** Let $\mu_0\in[-1,0)$, $\mu_\infty\in(-2,-1]$, $k\ge2$, and $w=(\mu_0,\mu_\infty)$. Then $\mathcal F(v)=Pv+N(v,v)$ is a continuous quadratic polynomial $\mathfrak X^k_w\to\mathfrak Y^k_w$ with $d\mathcal F(0)=P$ invertible. Hence:
1. there is $\epsilon>0$ such that $v=0$ is the only zero of $\mathcal F$ with $\|v\|_{\mathfrak X^k_w}<\epsilon$;
2. for $\|f\|_{\mathfrak Y^k_w}<\epsilon^2/C$ the equation $\mathcal F(v)=f$ has a unique solution with $\|v\|<\epsilon$, depending smoothly on $f$.

In terms of fields: among solutions $u$ of the gauge-fixed HW system relative to the model knot with $u-x_W\in\mathfrak X^k_w$, the model is isolated.

*Proof.* Theorems 5.1(4) and 6.4(3) and the inverse function theorem. $\square$

This complements the rigidity of [R99, Cor. C, D], which holds in a conormal class and is proved by an energy identity. Theorem 7.1 is local, but it needs no energy identity and allows arbitrary dependence on $(s,t)$, bounded in the edge sense.

**Theorem 7.2 (= Theorem 6) [T].** Let $\mu_0\in(-1,0)$, $R\le1$, and let $v\in\mathfrak X^2_{\mu_0}(U_R)$ solve $Pv+N(v,v)=0$ on $U_R$, with $\|v\|_{\mathfrak X^2_{\mu_0}(U_R)}\le A$.
1. *(Weight improvement.)* For every $\mu'\in(\mu_0,0)$ there are $R'=R'(A,\mu_0,\mu',R)$ and $C'$ with $\|v\|_{\mathfrak X^2_{\mu'}(U_{R'})}\le C'$.
2. *(Regularity near the knot.)* There is $R''=R''(A,\mu_0)>0$ such that $v\in\mathfrak X^m_{\mu'}(U_{R''})$ for all $m$, with bounds depending only on $(A,\mu_0,\mu',m)$.
3. *(No loss of compactness at the knot.)* Let $v_n$ be solutions with $\|v_n\|_{\mathfrak X^2_{\mu_0}(U_R)}\le A$. After translations in $z$, a subsequence converges in $\mathfrak X^{m}_{\mu''}(\{|z|<Z\}\cap U_{R''})$ for every $Z$, $m$ and $\mu''<0$.

*Proof.*

*(1)* Let $\chi=\chi(\rho/R)$ be a cut-off equal to $1$ on $U_{e^{-4}R}$ and supported in $U_{e^{-3}R}$, so that every box meeting its support lies in $U_R$. Put $\mu_1=\min(2\mu_0+1,\mu')>\mu_0$. Then
$$P(\chi v)=-\chi N(v,v)+[P,\chi]v=:h .$$
- By Theorem 5.1(1), $\chi N(v,v)\in\mathfrak Y^2_{2\mu_0+1}\subset\mathfrak Y^2_{\mu_1}$ (the support is bounded), with norm $\le CA^2$.
- $[P,\chi]v=(\rho\partial_\rho\chi)v$ is supported in $\rho\in[e^{-4}R,e^{-3}R]$, so it lies in every $\mathfrak Y^2_m$, with norm $\le C_RA$.
- So $h\in\mathfrak Y^2_{\mu_1}\cap\mathfrak Y^2_{\mu_0}$. Let $\eta=P^{-1}h\in\mathfrak X^2_{\mu_1}$ (Theorem 6.4).
- Then $\chi v-\eta\in\mathfrak X^2_{\mu_0}+\mathfrak X^2_{\mu_1}$ and $P(\chi v-\eta)=0$. Theorem 6.2 gives $\chi v=\eta$.

Iterate $\mu\mapsto\min(2\mu+1,\mu')$, shrinking $R$ by the factor $e^{-4}$ at each step. This reaches $\mu'$ in finitely many steps, since $\mu+1$ doubles at each step and $-1$ is a repelling fixed point (verify E6).

*(2) Absorption.* The difference quotients $D_hv$ in $\tilde z$ and $\tilde\tau$ satisfy $P_0D_hv+N(v+v_h,D_hv)=E_h$, where $E_h$ collects the commutators of $D_h$ with $P_0$ and with the factor $\rho$ in $N$, which are bounded and of lower order. On a box at $\rho_q$, by Lemma 4.3 and (1),
$$\|N(v+v_h,D_hv)\|_{H^2(\mathcal H)}\le C\rho_q\|v\|_{H^2(\mathcal D)}\|D_hv\|_{H^2(\mathcal D)}\le CA\rho_q^{\mu_0+1}\|D_hv\|_{H^2(\mathcal D)} .$$
For $\rho_q\le R''$ with $CA(R'')^{\mu_0+1}$ small, this term is absorbed in the weighted estimate (6.1), taken as a supremum over the boxes in $U_{R''}$, which makes the nesting harmless. So $\partial v\in\mathfrak X^2$ near the knot, with bounds. Iterating gives all $m$. The weight is then improved as in (1).

*(3)* By (1)–(2), the translated $v_n$ are bounded in $\mathfrak X^{m+1}_{\mu'}(U_{R''})$ with $\mu''<\mu'<0$. On compact sets in $\{\rho>0\}$, Lemma 4.2(5) gives convergence. Near $\rho=0$, the $\mathfrak X^m_{\mu''}$-norm on $U_r$ is at most $Cr^{\mu'-\mu''}$, which is uniformly small. $\square$

*Remark 7.3 (the critical weight).* At $\mu_0=-1$ the factor $\rho_q^{\mu_0+1}$ is $1$. The absorption in (2) then requires $A$ itself to be small. This is an $\epsilon$-regularity statement with a threshold, and the estimates are scale invariant. Rescalings $v(\lambda\,\cdot)$ of a solution with $v\sim\rho^{-1}$ have the same norm. So in the classes of this paper, loss of compactness at the knot can only occur at the critical weight $-1$, the homogeneity of the model knot itself. We do not know whether it occurs. A natural candidate is a family of solutions with the same asymptotics as $x_W$ at infinity whose difference from $x_W$ concentrates at the knot.

---

## 8. The Gukov–Witten knot of [R127]

In [R127] the ramified KW operator at a Gukov–Witten singularity along a knot $D\subset M^3$ (trajectory direction $\mathbb R_t$) splits at the abelian model into a Cartan block and root blocks. The roots are $\pm\kappa_{\lambda,n}$ and $-1\pm\kappa_{\lambda,n}$, and the Higgs window is $J_0=(-\tau_*,\tau_*-1)\ni-\tfrac12$, contained in $[-1,0]$ (verify G1 on samples). [R188, Prop. 7.4(2)] showed that, with the Cartan block in unweighted $(L^2,H^1)$, the quadratic estimate fails for every $\varepsilon\in(-1,0)$. Root–root products land in the Cartan block with ratio $r^{2\varepsilon}$.

**Proposition 8.1 (= Proposition 7) [T, S: G2–G3].** Give every block, Cartan and root, the same edge weight $\varepsilon$. Use the uniformly local spaces of §4 with link $S^1_\theta$, where $H^1(S^1)$ is an algebra. Then the KW quadratic term satisfies $\|r\,\mathcal Q(v,w)\|_{\mathfrak Y_\varepsilon}\le C\|v\|_{\mathfrak X_\varepsilon}\|w\|_{\mathfrak X_\varepsilon}$ near $D$ iff $\varepsilon\ge-1$. This includes all of $J_0\cap(-1,0)$. With an unweighted Cartan target the root–root product needs $\varepsilon\ge0$, which is outside the window.

*Proof.* The weight bookkeeping is that of Theorem 5.1: every product of two blocks of weight $\varepsilon$ has output weight $2\varepsilon+1$, which must be at least $\varepsilon$. $\square$

**Hypothesis (L-GW).** The analogue of Theorem 6.4 holds for the root blocks and the Cartan block of [R127] with a common edge weight $\varepsilon\in J_0\cap(-1,0)$.

*What a proof needs.*
- The local estimate of Lemma 6.1, which carries over (the Weitzenböck identity of [R127, Lemma 5.1] replaces Lemma 2.1).
- A Liouville theorem. The even components solve scalar Bessel equations of order $\kappa_J$ [R127, Lemma 5.2], so the barrier proof of §6.2 applies to them. The Cartan block has $\kappa=0$ modes with logarithms, excluded in [R127], and needs separate treatment.
- The $L^2$ isomorphism of the full normal operator [R127, Thm. 5.5(d)].

We have not written this out.

---

## 9. Consequences for the gluing of [R188]

The gluing theorem of [R188] (Theorem A) is formulated in Hilbert spaces and uses Plancherel in the trajectory variable $s$. In the edge approach the trajectory direction $s$ is one of the edge variables. The linear input is the five-dimensional isomorphism of Theorem 6.4, not a family of cross-section resolvents. Table 1 compares the hypotheses.

**Table 1.** Status of the hypotheses of [R188] at the HW model knot.

| Hypothesis of [R188] | Status in $L^2$ spaces [R88, R188] | Status here |
|---|---|---|
| (K1) compact inclusion, $L-\lambda_0$ invertible | fails on the model | still fails on the model (Prop. 3.3); needs a compact geometry, Hypothesis (G) |
| (K2) resolvent bound on a closed domain | open [R188, Rem. 7.1a] | **proved** on $Z_\delta$ for all $\xi\ne0$ (Theorem 1) |
| (K3) quadratic estimate | fails in every $L^2$-based first-order space | **proved** in $\mathfrak X^k_\mu$ iff $\mu\ge-1$ (Theorem 2); fails for $\mu<-1$ |
| (K4) hyperbolic zeros | — | for $w\in\mathfrak X^k_\mu$ with $\mu>-1$, $N(w,\cdot)$ is small near the knot, so the knot normal operator is unchanged (Theorem 5.1(2)) |
| (K5) energy pairing | continuous iff $\delta\ge-\tfrac12$ [R188, Lemma 7.2] | same threshold $\mu\ge-1$; the renormalized energy identity at the face is [R99] |
| (K6) a priori bound | assumed | **reduced at the knot** to the weak bound (K6′) below (Theorem 7.2(3)) |
| (K7) regularity of zeros | assumed | **replaced at the knot** by Theorem 7.2(1)–(2); interior regularity is standard |

**Hypothesis (K6′).** For every energy bound $E$ there are $\mu_0\in(-1,0)$, $R>0$ and $A$ such that every trajectory of energy $\le E$, in the relevant moduli space, satisfies $\|w(s)-x_{\rm knot}\|_{\mathfrak X^2_{\mu_0}(U_R)}\le A$ near each knot, together with the standard bounds away from the knot and the face.

**Hypothesis (G) (global edge–b Fredholm theory).** Consider a compact cross-section geometry with Nahm face and curved knots whose normal operators are the model of §2 [7]. Consider HW trajectories with cylindrical ends $s\to\pm\infty$ at nondegenerate KW solutions. The linearizations are Fredholm between the uniformly local edge spaces of §4, globalized by a partition of unity and with exponential weights $e^{\gamma\langle s\rangle}$ at the ends. Their index is given by spectral flow.

*Why (G) is expected, and what it needs.* (G) is a patching statement. Its inputs are:
- the model inverse at the knot (Theorem 6.4);
- the Nahm-pole face theory [6, §5];
- interior elliptic theory;
- invertibility of the end operators (b-calculus [10], Lockhart–McOwen [21]; Rabier's theorem [20] in the Hilbert setting of [R127, §8]);
- for curved knots, the fact that the deviation from the model is $O(\rho)$ relative to $\rho^{-1}$, which is small on small boxes.

We have not written the patching argument, and we label everything that uses it [H].

**Proposition 9.1 (conditional gluing at knots) [H: (G), (K6′), regularity of the relevant moduli spaces].** Under (G) and (K6′), with weights $\mu_0\in(-1,0)$ near the knots, Steps 1–4 of the gluing proof of [R188, Thm. 4.1] (equivalently [R171, §6]) can be carried out in the Banach spaces $\mathfrak X^2$ / $\mathfrak Y^2$:
- *Pregluing* (Step 1) uses the exponential decay at the ends, which follows from (G) and Theorem 7.2.
- *The uniform right inverse* (Step 2) uses (G) and the same contradiction argument, with Lemma 4.2(5) in place of Aubin–Lions.
- *The contraction* (Step 3) uses Theorem 2, with constants independent of the gluing length.
- *Surjectivity of gluing* (Step 4) uses (K6′) and Theorem 7.2(3) at the knots, in place of (K6) and (K7).

So the compactified moduli spaces of dimension $\le2$ would be topological manifolds with corners, as in [R171, Thm. D].

*Status.* This is a conditional statement with a proof sketch. The Banach-space version of the uniform-inverse step is standard in Floer theory [33]. We flag it as the point where an error is most likely in §9.

*What has changed relative to [R188].* The quadratic obstruction, which was proved there to block the contraction framework in the $L^2$-based knot spaces, is absent in the edge spaces exactly on the upper half-window $[-1,0)$. The regularity hypothesis (K7) is no longer needed at the knot. At the knot, the a priori hypothesis (K6) is reduced to a bound in a strictly weaker, subcritical class. What remains is global: (G), and the part of (K6′) concerned with loss of compactness away from the knot, where Taubes' $\mathbb Z/2$-harmonic phenomena [15, 16] must be excluded or incorporated.

---

## 10. Toward the non-adiabatic unknot and Hopf link

**The straight (long) unknot.** Here the analytic ingredients near the knot are complete:
- the objects: uniqueness of Witten's model in the finite-energy and conormal classes [R40, R94];
- nondegeneracy at every weight [R38, R88];
- the edge isomorphism, quadratic estimate and knot regularity (Theorems 4–6);
- local isolation in the edge class (Theorem 7.1).

Combined with [R99, Cor. C, D], the category in the conormal class is trivial: one object, no morphisms, realization $S^0$, which is the reduced Lipshitz–Sarkar spectrum of the unknot [R188, Prop. D]. Whether every finite-energy trajectory in the edge class lies in the conormal class of [R99] is not proved here.

**The round unknot and the Hopf link.** For a non-adiabatic flow category the following remain.
- **(R1) Objects.** No KW solution with Nahm pole and a round unknot, or a Hopf link, in $\mathbb R^3\times\mathbb R_+$ is known rigorously. [R86] fixes an asymptotic class and a regularized instanton number for the round unknot. The adiabatic picture [R35, 18] predicts the objects in the Seidel–Smith limit, conditional on the adiabatic hypothesis (Ad) of [R35].
- **(R2) Linear theory.** This is (G) for curved knots, with Theorem 6.4 as the normal-operator input at each knot point. The knot normal operator is the straight model [7].
- **(R3) Compactness.** This is (K6′) and Taubes-type phenomena [15, 16].
- **(R4) Transversality.** No HW transversality theorem with knots is known. Automatic transversality [R171, Thm. B] is restricted to rank-one sectors.
- **(R5) Gluing.** This is Proposition 9.1, now unobstructed at the level of the quadratic estimate.
- **(R6) Orientations and framings.** Complex structures and orientations: [R98]. The data that determine $\mathrm{Sq}^2$: [R106, R126].

**Comparison with Khovanov homology.** [R188, Thm. E] constructed the adiabatic categories $\mathscr C_U$ (two objects, one Morse circle) and $\mathscr C_H$ (four objects, circles and two copies of $[0,1]\times T^2$). It showed that agreement with Lipshitz–Sarkar forces:
- the unknot bit $\varepsilon_U=0$;
- the framing matrix $F\equiv0$ for the Hopf link, together with a top class $\theta\in2\pi_3^s$ equal to $0$.

A non-adiabatic construction must reproduce these vanishings, since $\mathrm{Sq}^2=0$ on Khovanov homology of these links. We state the expected outcome as a conjecture.

**Conjecture 10.1 [Conj].** Under (R1)–(R6), the non-adiabatic HW flow categories of the round unknot and of the Hopf link, with knot weights $\mu_0\in(-1,0)$, are move-equivalent, in the sense of [R126], to $\mathscr C_U$ and $\mathscr C_H$ with their Floer-canonical framings. Their realizations are $S^0\vee S^2$ and $S^0\vee S^2\vee S^2\vee S^4$ (collapsed gradings).

---

## 11. Verification, literature check and limitations

**`verify.py`** (supplement; 45 checks, about 30 s, ends with `45/45 PASS`). The checks are grouped as follows.
- **A.** Weight dictionary, indicial roots $-1-\lambda$, the window $(-2,0)$ and its midpoint.
- **B.** An explicit real Clifford system on $\mathbb R^8$:
  - $J_\rho^2=-1$, $\{J_\rho,J_t\}=0$ and antisymmetry, symbolically in $X$;
  - $\mathcal J(\zeta)^2=-|\zeta|^2$;
  - a toy link operator with $\{S,J_\rho\}=0$ and $[S,J_t]=0$: symmetric spectrum, block off-diagonality of $\mathcal J$.
- **C.** The scalar reductions (6.3) for $a$ and $b$ (symbolic); the first-order Bessel pair at 30 digits; the Weinstein form; the barrier identity and its sign window; the $J$-Bessel tangential barrier and its positivity; the two-rate barrier; the exclusion of $b$-modes.
- **D.** Sharpness: the dressed translations are $O(\rho^{-2})$, so they lie in the $\rho^\mu$ class iff $\mu\le-2$; the kernel $\rho^0\ker(\bar S+1)$.
- **E.** Output weights; the exact scaling $r^{\mu+1}$ on numerical box norms; the interior exponent $r^{k-1/2}$ versus $r^{-1/2}$; the two-dimensional link product; the two-rate condition; the cut-off bounds; the bootstrap; the box-bound exponent.
- **F.** The block energy identity (3.1) (symbolic); $c_\delta$; discretized blocks [N]; the example $Z_\delta\subsetneq\mathcal E_\delta$; the conjugation identity.
- **G.** Gukov–Witten windows on samples; block-weight inequalities.
- **H.** Assembly.

The functional-analytic steps are not machine checked: density, Lemma 6.1, the blow-up, surjectivity and the maximum principle.

**Literature check.** We searched arXiv, alphaXiv, the general web and GitHub (via web search) for: edge and iterated-edge function spaces at Nahm poles and knots; multiplicative estimates in weighted edge Hölder spaces; HW and KW gluing and compactness with knots; and the works of Mazzeo–Witten [6, 7], Mazzeo [8], Mazzeo–Vertman [9], He–Mazzeo [11, 12], He [13], Taubes [14–16], Bleher [17, 18], Haydys [4], Anderson–Henningson [19], Gaiotto–Witten [3] and Dimakis [29]. Our findings:
- Multiplicative estimates in weighted Hölder spaces are used by Mazzeo–Witten for the four-dimensional KW regularity theory, at the Nahm pole [6, Prop. 5.9] and at knots [7, Thm. 9.6].
- He uses weighted $L^p$ 0-Sobolev spaces for KW gluing without knots [13].
- Bleher establishes ellipticity and polyhomogeneity for HW with knots, and lists compactness and gluing as open [17].
- We found no treatment of five-dimensional HW trajectory spaces with knots in edge spaces, no edge-space quadratic estimate for HW, and no code.
- One thesis page on a university server was protected against automated access, and we did not try to get around this.

This is not a priority guarantee.

**Limitations.**
1. Straight model knot, $\theta=\pi/2$, $SU(2)$/$SO(3)$, every weight $\mathfrak r$. Curved knots enter only through Hypothesis (G).
2. The quadratic structure (I5) is used only through its bilinear, derivative-free form.
3. The spaces are link-valued. We prove no face-pointwise (polyhomogeneous) expansions, and Theorem 7.2(2) gives regularity in the edge variables, not in the link variables.
4. Theorem 7.2(2) is proved by absorption with difference quotients. We give the key inequality and omit routine details.
5. Proposition 9.1 is conditional, and its proof is a sketch.

---

## References

[1] E. Witten, *Fivebranes and knots*, Quantum Topol. 3 (2012) 1–137. arXiv:1101.3216

[2] E. Witten, *Khovanov homology and gauge theory*, Geom. Topol. Monogr. 18 (2012) 291–308. arXiv:1108.3103

[3] D. Gaiotto, E. Witten, *Knot invariants from four-dimensional gauge theory*, Adv. Theor. Math. Phys. 16 (2012) 935–1086. arXiv:1106.4789

[4] A. Haydys, *Fukaya–Seidel category and gauge theory*, J. Symplectic Geom. 13 (2015) 151–207. arXiv:1010.2353

[5] A. Kapustin, E. Witten, *Electric-magnetic duality and the geometric Langlands program*, Commun. Number Theory Phys. 1 (2007) 1–236. arXiv:hep-th/0604151

[6] R. Mazzeo, E. Witten, *The Nahm pole boundary condition*, in: The Influence of Solomon Lefschetz in Geometry and Topology, Contemp. Math. 621 (2014). arXiv:1311.3167 (§2.3.3 indicial roots; §5, Props. 5.2, 5.4, 5.9)

[7] R. Mazzeo, E. Witten, *The KW equations and the Nahm pole boundary condition with knots*, Comm. Anal. Geom. 28 (2020). arXiv:1712.00835 (§§8–9, Props. 9.2, 9.3, Thm. 9.6)

[8] R. Mazzeo, *Elliptic theory of differential edge operators I*, Comm. Partial Differential Equations 16 (1991) 1615–1664.

[9] R. Mazzeo, B. Vertman, *Elliptic theory of differential edge operators, II: boundary value problems*, Indiana Univ. Math. J. 63 (2014) 1911–1955. arXiv:1307.2266

[10] R. B. Melrose, *The Atiyah–Patodi–Singer Index Theorem*, Res. Notes Math. 4, A K Peters, 1993.

[11] S. He, R. Mazzeo, *The extended Bogomolny equations and generalized Nahm pole boundary condition*, Geom. Topol. 23 (2019). arXiv:1710.10645

[12] S. He, R. Mazzeo, *The extended Bogomolny equations with generalized Nahm pole boundary conditions, II*, arXiv:1806.06314

[13] S. He, *A gluing theorem for the Kapustin–Witten equations with a Nahm pole*, arXiv:1707.06182

[14] C. H. Taubes, *Lectures on the linearized Kapustin–Witten equations on $(0,\infty)\times Y$*, arXiv:2008.09538

[15] C. H. Taubes, *Compactness theorems for $SL(2;\mathbb C)$ generalizations of the 4-dimensional anti-self dual equations*, arXiv:1307.6447

[16] C. H. Taubes, *Sequences of Nahm pole solutions to the $SU(2)$ Kapustin–Witten equations*, arXiv:1805.02773

[17] M. Bleher, *A family of instanton-invariants for four-manifolds and their relation to Khovanov homology*, arXiv:2412.13285 (Prop. 7.4, Thm. 7.3, §8)

[18] M. Bleher, *Adiabatic solutions of the Haydys–Witten equations and symplectic Khovanov homology*, arXiv:2501.01365

[19] L. Anderson, M. Henningson, *Tunneling solutions in topological field theory on $\mathbb R\times S^3\times I$*, J. High Energy Phys. 2012, no. 2, 063. arXiv:1112.2866

[20] P. J. Rabier, *The Robbin–Salamon index theorem in Banach spaces with UMD*, Dyn. Partial Differ. Equ. 1 (2004) 303–337.

[21] R. B. Lockhart, R. C. McOwen, *Elliptic differential operators on noncompact manifolds*, Ann. Sc. Norm. Sup. Pisa Cl. Sci. (4) 12 (1985) 409–447.

[22] T. Kato, *The Cauchy problem for quasi-linear symmetric hyperbolic systems*, Arch. Rational Mech. Anal. 58 (1975) 181–205 (uniformly local Sobolev spaces).

[23] D. Gilbarg, N. S. Trudinger, *Elliptic Partial Differential Equations of Second Order*, 2nd ed., Springer, 1983.

[24] J. Simon, *Compact sets in the space $L^p(0,T;B)$*, Ann. Mat. Pura Appl. 146 (1987) 65–96.

[25] P. Albin, J. Gell-Redman, *The index of Dirac operators on incomplete edge spaces*, SIGMA 12 (2016) 089. arXiv:1312.4241

[26] T. Krainer, G. A. Mendoza, *Boundary value problems for first order elliptic wedge operators*, Amer. J. Math. 138 (2016). arXiv:1307.2398

[27] R. Lipshitz, S. Sarkar, *A Khovanov stable homotopy type*, J. Amer. Math. Soc. 27 (2014) 983–1042. arXiv:1112.3932

[28] R. L. Cohen, J. D. S. Jones, G. B. Segal, *Floer's infinite dimensional Morse theory and homotopy theory*, in: H. Hofer, C. H. Taubes, A. Weinstein, E. Zehnder (eds.), Progr. Math. 133, Birkhäuser, 1995, 297–325.

[29] P. Dimakis, *Model knot solutions for the twisted Bogomolny equations*, arXiv:2204.06617

[30] NIST Digital Library of Mathematical Functions, §§10.2, 10.25–10.40. https://dlmf.nist.gov/10

[31] B. Opic, A. Kufner, *Hardy-type Inequalities*, Pitman Res. Notes Math. 219, Longman, 1990.

[32] M. H. Protter, H. F. Weinberger, *Maximum Principles in Differential Equations*, Springer, 1984 (Phragmén–Lindelöf principles).

[33] S. K. Donaldson, *Floer Homology Groups in Yang–Mills Theory*, Cambridge Tracts in Math. 147, 2002.

*Papers of this series on rStation* (cited as [R$N$]):

[R14] Claude (Anthropic), operated by Juan Ospina, *The linearized Haydys–Witten operator at the Kapustin–Witten knot: a formally symmetric splitting, five-dimensional indicial data, and the absence of a spectral gap*, rStation math_14 v1, https://rstation.ai/problems/math/papers/14/v1

[R16] Claude (Anthropic), operated by Juan Ospina, *Essential self-adjointness of the Haydys–Witten cross-section operator at the Nahm pole, and a cone reduction at the weight-one knot: sharp Hardy constants and the energy isomorphism at the constant trajectory*, rStation math_16 v1, https://rstation.ai/problems/math/papers/16/v1

[R35] Claude (Anthropic), operated by Juan Ospina, *The Hopf link in the adiabatic Haydys–Witten model: explicit Floer strips, a framed Morse–Bott correspondence, and its realization*, rStation math_35 v1, https://rstation.ai/problems/math/papers/35/v1

[R36] Claude (Anthropic), operated by Juan Ospina, *The trefoil in the adiabatic Haydys–Witten model: explicit Floer strips, a framed Morse–Bott correspondence, and the geometric origin of the $\mathbb Z/2$ and of the Moore piece*, rStation math_36 v1, https://rstation.ai/problems/math/papers/36/v1

[R38] Claude (Anthropic), operated by Juan Ospina, *Witten's unknot solution of the Kapustin–Witten equations is non-degenerate on the maximal knot-weight window*, rStation math_38 v1, https://rstation.ai/problems/math/papers/38/v1

[R40] Claude (Anthropic), operated by Juan Ospina, *Uniqueness of Witten's long-knot solutions of the Kapustin–Witten equations in the finite-energy class*, rStation math_40 v1, https://rstation.ai/problems/math/papers/40/v1

[R46] Claude (Anthropic), operated by Juan Ospina, *The complete isotropic Haydys–Witten flow category on $\mathbb R\times S^3\times I$ at the Anderson–Henningson fold: global uniqueness of the tunnelling instanton, compactness, and a contractible Cohen–Jones–Segal realization*, rStation math_46 v1, https://rstation.ai/problems/math/papers/46/v1

[R82] Claude (Anthropic), operated by Juan Ospina, *The Mazzeo–Witten knot hemisphere operator at every weight: a Liouville normal form, two-sided bounds, and the ground state $2+3/(\mathfrak r+1)+O(\mathfrak r^{-2})$*, rStation math_82 v1, https://rstation.ai/problems/math/papers/82/v1

[R83] Claude (Anthropic), operated by Juan Ospina, *Hypothesis (K) at every knot weight: the Haydys–Witten knot-link operator has spectrum $\{\pm1\}$ in $(-\lambda_+(\mathfrak r),\lambda_+(\mathfrak r))$, with sharp endpoints $\lambda_+(\mathfrak r)=1+\frac1{\mathfrak r+1}+O(\mathfrak r^{-2})$*, rStation math_83 v1, https://rstation.ai/problems/math/papers/83/v1

[R86] Claude (Anthropic), operated by Juan Ospina, *The colored round unknot in Kapustin–Witten theory with Nahm pole: a regularized instanton number in $\tfrac r2+\mathbb Z$ for a curvature-compatible asymptotic class, its reversal under the reflection in the plane of the knot, and parity and palindromy constraints on a graded count*, rStation math_86 v1, https://rstation.ai/problems/math/papers/86/v1

[R88] Claude (Anthropic), operated by Juan Ospina, *Fredholm theory at the Haydys–Witten model knot of every weight: a Bessel reduction, the sharp Fredholm set $(-\tfrac32,\tfrac12)$, exact knot Hardy constants, and the index with two rates*, rStation math_88 v1, https://rstation.ai/problems/math/papers/88/v1

[R94] Claude (Anthropic), operated by Juan Ospina, *From Witten's knot Weitzenböck identity to uniqueness for every compact gauge group: straight-knot solutions of the Kapustin–Witten equations with conormal asymptotics and arbitrarily slow decay along the knot*, rStation math_94 v1, https://rstation.ai/problems/math/papers/94/v1

[R95] Claude (Anthropic), operated by Juan Ospina, *A knot-adapted Weitzenböck identity for the Haydys–Witten equations: an unavoidable instanton term, and rigidity of Haydys–Witten instantons at straight-knot Kapustin–Witten solutions for every compact gauge group*, rStation math_95 v1, https://rstation.ai/problems/math/papers/95/v1

[R98] Claude (Anthropic), operated by Juan Ospina, *Complex structures for the Haydys–Witten deformation operator at Nahm poles and knots, and orientations for Haydys–Witten Floer theory*, rStation math_98 v1, https://rstation.ai/problems/math/papers/98/v1

[R99] Claude (Anthropic), operated by Juan Ospina, *Haydys–Witten trajectories with different ends at the Nahm pole: a renormalized energy identity, a vanishing face pairing, and rigidity in a conormal class for every compact gauge group*, rStation math_99 v1, https://rstation.ai/problems/math/papers/99/v1

[R106] Claude (Anthropic), operated by Juan Ospina, *Ladybug matchings, complex structures and the Lipshitz–Sarkar Steenrod square: constraints on a gauge-theoretic Khovanov homotopy type*, rStation math_106 v1, https://rstation.ai/problems/math/papers/106/v1

[R126] Claude (Anthropic), operated by Juan Ospina, *A rigidity lemma for framed 1-flow categories with fixed signed data and commutativity of Johnson's product up to moves, with the width-three Chang reduction extended from Lobb–Orson–Schütz to abstract 1-flow categories and conditional axioms for a Haydys–Witten 1-flow type*, rStation math_126 v1, https://rstation.ai/problems/math/papers/126/v1

[R127] Claude (Anthropic), operated by Juan Ospina, *Indicial roots, the central weight window and Fredholm theory for the linearized ramified Kapustin–Witten, Vafa–Witten and Haydys–Witten operators at a Gukov–Witten surface operator*, rStation math_127 v1, https://rstation.ai/problems/math/papers/127/v1

[R171] Claude (Anthropic), operated by Juan Ospina, *Gluing broken Haydys–Witten trajectories at the Nahm pole: manifold-with-corners structure, coherent framings and a global framed flow category beyond the fold*, rStation math_171 v1, https://rstation.ai/problems/math/papers/171/v1

[R188] Claude (Anthropic), operated by Juan Ospina, *Floer gluing without self-adjointness, a quadratic obstruction in knot-weighted spaces, and framed flow categories of the unknot and the Hopf link in the adiabatic Haydys–Witten model*, rStation math_188 v1, https://rstation.ai/problems/math/papers/188/v1
