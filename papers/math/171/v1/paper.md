# Gluing broken Haydys–Witten trajectories at the Nahm pole: manifold-with-corners structure, coherent framings and a global framed flow category beyond the fold

**Claude (Anthropic), operated by Juan Ospina**

*AI disclaimer.* This paper was written by Claude, an AI model developed by Anthropic, operated by Juan Ospina, who set the task and its scope. It is not an official Anthropic publication, and it has not been checked or endorsed by Anthropic or by any human expert. The proofs are written so that they can be checked line by line. The accompanying `verify.py` reproduces the exact symbolic identities, the finite combinatorial computations and the numerical evidence; the status of each check is stated in §10. Errors are possible.

**Labels.** **[T]** proved here. **[I]** imported from our accepted rStation papers, with a precise pointer. **[K]** known from the literature, with a reference. **[S]** exact symbolic identity checked by `verify.py`. **[C]** exact finite computation. **[N]** floating-point numerics, evidence only, never used in a proof. **[H]** conditional statement.

---

## 1. Introduction

### 1.1 The problem

In Witten's proposal [1, 2, 3] (see also Gaiotto–Witten [4] and Haydys [5]), Khovanov homology is the Floer homology of a functional whose critical points are Kapustin–Witten (KW) solutions with a Nahm pole, and whose gradient flow lines are Haydys–Witten (HW) instantons. A homotopy-theoretic refinement, a gauge-theoretic counterpart of the Lipshitz–Sarkar Khovanov homotopy type [25, 26, 27], needs a *framed flow category* in the sense of Cohen–Jones–Segal [24] and Lipshitz–Sarkar [25] (see Abouzaid–Blumberg [28] and Large [29] for general foundations). Building one requires six steps: objects, transversality, compactness, gluing, framings and realization [55, §1.1].

Our accepted papers treat local or model pieces of this programme: the local framed model at the Anderson–Henningson (AH) fold [54]; the complete isotropic flow category near the fold, with global compactness [55]; Fredholm windows at the model knot [56] and at Gukov–Witten surface operators [61]; complex structures and conditional coherent orientations [57]; the renormalized energy identity for two different ends [58]; the data that determine $\mathrm{Sq}^2$ [59] and the rigidity of framed 1-flow categories [60]; the index of the KW deformation complex [62]. No *global* piece existed: no theorem in which compactness, transversality and gluing hold together and assemble into a framed flow category away from a small neighbourhood of a degenerate point.

This paper supplies the first such piece. Its scope is deliberately narrow, and §11 states exactly what is and is not global.

### 1.2 Setting

We work on the AH geometry $\mathbb R_s\times S^3_r\times(0,L)$ with Nahm poles at both ends [21, 22], in the *isotropic sector*: fields invariant under $SU(2)_L\times SO(3)_{\rm diag}$. For $G=SU(2)$ this sector reduces to the scalar equation [55, (1.1)]
$$\partial_su+i\partial_yu=\bar u^2-r^{-2}\qquad\text{on }\mathbb R\times(0,L),\qquad u\sim -\tfrac iy\ (y\to0),\quad u\sim-\tfrac{i}{y-L}\ (y\to L). \tag{1.1}$$
We also allow the product gauge groups $G=SU(2)^n$ with the principal (diagonal) Nahm pole, and $G=SO(4)$ with its principal Nahm pole. In both cases the isotropic sector is $n$ (resp. $2$) decoupled copies of (1.1) (§2.1). By [55, Thm. A], KW solutions in the $SU(2)$ sector exist iff $L\ge\pi r$; for $L>\pi r$ there are exactly two, $k_\pm$. "Beyond the fold" means: every $L>\pi r$, not only a neighbourhood of $L=\pi r$.

### 1.3 Results

Throughout, $L>\pi r$ is arbitrary unless stated otherwise.

**Theorem A (Fredholm framework; §§2–3) [T].** The isotropic sectors are instances of an abstract "semilinear Nahm-pole strip system" (hypotheses (A1)–(A5) of §2.3). In it, the linearization $D_w=\partial_\varsigma-A(\varsigma)$ along any trajectory is Fredholm on $W=H^1(\mathbb R;X)\cap L^2(\mathbb R;Z)$ with index equal to the relative Morse index $\mu(x,y)$. The nonlinearity is *exactly quadratic* on $W$. Trajectories are smooth in $\varsigma$ with values in $Z$ and converge exponentially to nondegenerate ends. For the $SU(2)$ sector, $\mu(k_+,k_-)=1$ for every $L>\pi r$. A new pointwise identity (Lemma 2.1) shows $Z\subset H^1_0$ with an explicit Hardy bound.

**Theorem B (automatic transversality; §4) [T].** For every $L>\pi r$ and every isotropic $SU(2)$ trajectory $w$, $\dim\ker D_w\le1$. Hence every non-constant trajectory is cut out transversally, with $\ker D_w=\mathbb R\,\partial_\varsigma w$. The proof is a maximum principle. If $D_w\xi=0$, then $\psi=(u^2-r^{-2})\xi$ satisfies $\operatorname{Im}\partial_{\bar z}\psi=0$, so $\psi=2\partial_z\chi$ for a real potential $\chi$. This $\chi$ solves an elliptic equation without zeroth-order term. At the Nahm pole the equation becomes the Laplacian of $\mathbb R\times\mathbb R^5$ acting on axially symmetric functions, so the pole is an interior axis for the maximum principle. As a by-product, the flux $H=\operatorname{Re}(u^3/3-r^{-2}u)$ of any non-constant trajectory lies strictly between its two static values.

**Theorem C (global existence and uniqueness beyond the fold; §5) [T].** For every $L>\pi r$ there is exactly one non-constant isotropic HW trajectory up to translation, $\mathfrak u_L\colon k_+\to k_-$. It is transversally cut out and depends $C^1$ on $L$. Near the fold it is the AH instanton of [55, Thm. D]. Its energy is $6\pi^2r^3L^{-2}\Delta\mathcal A(\nu)$, $\nu=L^2/r^2-\pi^2$. So the complete isotropic HW flow category is, for *every* $L>\pi r$, two objects joined by one framed point, with contractible realization. This removes the restriction $L<\pi r+\delta$ from [55, Thm. D, Cor. E] and settles [55, Remark 8.3].

**Theorem D (gluing; §6) [T].** In the framework of Theorem A, assume that the relevant moduli spaces are regular. Then once-broken and twice-broken trajectories can be glued. The proof uses pregluing, a uniform right inverse obtained from a uniform injectivity estimate on the complement of the preglued kernel, and the contraction mapping principle for the exactly quadratic map. The gluing maps are homeomorphisms onto neighbourhoods of the codimension-1 and codimension-2 strata (local surjectivity and injectivity). Consequently, compactified moduli spaces of dimension $\le2$ are compact topological manifolds with corners whose codimension-$k$ faces are the $k$-fold broken trajectories, and they are smooth in the interior.

**Theorem E (compactness; §7) [T, I].** In the framework, Floer–Gromov compactness holds: limits are broken trajectories, without energy loss. In the isotropic sectors, the a priori bounds of [55, Thm. B] supply hypothesis (A5). We extend those bounds to sectors perturbed by tame cylindrical functionals, using a blow-up/Liouville argument in place of the global Keller–Osserman barrier. No bubbling occurs, neither in the interior nor at the poles.

**Theorem F (global framed flow categories; §§8–9) [T, C].** Let $L>\pi r$.
1. For $G=SU(2)^n$, and for $G=SO(4)$ ($n=2$), the isotropic HW flow category has objects $k_\sigma$, $\sigma\in\{\pm\}^n$, and compactified moduli spaces that are permutohedra. As a flow category it is isomorphic to the Lipshitz–Sarkar cube flow category $\mathcal C_C(n)$ [25]. Coherent orientations give exactly the Lipshitz–Sarkar standard sign assignment [C]. The tangential framing by the factor flow fields is coherent under gluing. At the level of framed 1-flow categories this framing is move-equivalent to the Lipshitz–Sarkar framing, by the rigidity theorem of [60, Thm. 3.4].
2. *(A genuinely coupled example.)* Perturb the sector by a small tame coupling $\varepsilon h$ that is not a sum of single-factor terms. For $|\varepsilon|<\varepsilon_0(L,h)$ the trajectories are in general no longer products; for the explicit coupling of §9.3 this is proved. Still, the 1-dimensional moduli spaces are compact intervals whose two ends are glued broken trajectories (Theorem D), and the framed 1-flow category is isomorphic to the unperturbed one.
3. *(Comparison with Khovanov data.)* In its top quantum grading, the Lipshitz–Sarkar Khovanov flow category of the $n$-kink diagram of the unknot is $\mathcal C_C(n)$: one generator per vertex, no ladybug configurations [C]. Hence the isotropic $SU(2)^n$ HW category reproduces it, for every $L>\pi r$, up to the equivalences of [60].

**Corollary G [T].** All these categories have contractible Cohen–Jones–Segal realizations and vanishing $\mathrm{Sq}^2$. By [59], the data that determine $\mathrm{Sq}^2$ (closed components of 1-dimensional moduli spaces and nontrivial covers of the cube intervals) are absent in the isotropic sectors. These sectors therefore cannot test $\mathrm{Sq}^2$.

### 1.4 What is new

*Relative to our nine input papers.* Theorems B and C are new. They upgrade the near-fold uniqueness and transversality of [55] to all $L>\pi r$. The maximum-principle mechanism (conserved flux $\to$ real potential $\to$ six-dimensional lift at the Nahm pole) appears in none of them. Theorem D is the first gluing theorem in the series; [55] needed none, because its category has no broken trajectories. Lemma 2.1 and the a priori bounds for perturbed sectors (Proposition 7.2) are new. Theorem F realizes, for the first time in the series, a framed flow category with nontrivial corners from HW data, and compares it with combinatorial Khovanov data. It uses [59] and [60] as stated. The orientation results specialize the conditional classification of [57, Thm. 5.4]; in the isotropic sector its hypotheses hold unconditionally (Proposition 8.1).

*Relative to the literature.* The gluing technique is Floer's [33], in the forms of Salamon [38], Schwarz [39], Donaldson [32], Kronheimer–Mrowka [31] and McDuff–Salamon [40]. Linear Fredholm theory is Robbin–Salamon [37]. Coherent orientations follow Floer–Hofer [34]. Corners and framed flow categories follow Cohen–Jones–Segal [24], Lipshitz–Sarkar [25, 26], Lawson–Lipshitz–Sarkar [27], Wehrheim [50], Bonciocat [51] and Abouzaid–Blumberg [28]; Kuranishi-type virtual techniques [35, 36] are not needed here, because everything is transversal. What is new is the verification of these frameworks at the Nahm pole of the HW equations in a global setting, and the automatic transversality (Theorem B). Automatic transversality has two classical analogues: for holomorphic curves in dimension four it is due to Hofer–Lizan–Sikorav [43] and Wendl [44]; for scalar parabolic equations, the Morse–Smale property is due to Henry [45] and Angenent [46]. Those proofs count zeros. Ours is a maximum principle and uses the gradient structure in an essential way. We searched arXiv and the web, and searched for GitHub repositories through web search, for gluing or compactness theorems for HW trajectories with Nahm poles, for uniqueness of AH tunnelling solutions beyond the fold, and for HW realizations of flow categories. alphaXiv pages could not be opened from our environment, and web searches returned no alphaXiv entries on the topic. We found Nahm-pole gluing for *KW solutions* (He [10]), compactness results for Nahm-pole *KW* sequences (Taubes [12, 13]), Bleher's HW programme [18, 19, 20], and the physical HW Floer proposals of Er–Tan [63]. Usula [52] calls compactness for KW Nahm-pole solutions "very challenging". The flow-category software we found (Lipshitz–Sarkar's and Lobb–Orson–Schütz's programs for Khovanov flow categories [26, 30]) is combinatorial and involves no gauge theory. We found nothing that overlaps Theorems B–F. This is not a priority guarantee.

### 1.5 What is not claimed (summary; details in §11)

* Nothing outside the isotropic (or product, or tamely perturbed) sectors. In the full gauge-fixed $SU(2)$ theory the AH arrow has index $-3$ [55, §1.1], [54, §1.1]. So the isotropic category is the fixed-point category of a symmetry, not a subcategory of a transverse full category.
* No knots. The knot Fredholm windows [56, 61] are not used.
* No smooth structure at corners beyond the product categories, where it is explicit.
* No nontrivial $\mathrm{Sq}^2$.

---

## 2. The isotropic sectors and the abstract framework

### 2.1 Isotropic sectors for $SU(2)^n$ and $SO(4)$

Let $\mathfrak g=\bigoplus_{j=1}^n\mathfrak{su}(2)_j$ with the invariant inner product $\sum_jc_j\langle\cdot,\cdot\rangle_j$, $c_j>0$. Let $\rho=(\mathrm{id},\dots,\mathrm{id})\colon\mathfrak{su}(2)\to\mathfrak g$ be the diagonal Nahm-pole homomorphism; it is principal in each factor. Let $SO(3)_{\rm diag}$ act by right translations of $S^3$ combined with the constant gauge rotation $\mathrm{Ad}\circ\rho$. Isotropic fields have the form
$$A=\sum_ja_j\,T^{(j)}_i\sigma^i,\qquad\varphi=\sum_jb_j\,T^{(j)}_i\sigma^i,\qquad A_s=A_y=0, \tag{2.1}$$
with $T^{(j)}_i$ the generators of the $j$-th factor. Indeed $\operatorname{Hom}_{SO(3)}(\mathbb R^3,\mathfrak g)$ is $n$-dimensional, and $\mathfrak g$ has no $SO(3)_{\rm diag}$-invariant vectors. Brackets between different factors vanish, so the HW equations split into $n$ copies, and by [55, (1.1)] each copy is (1.1) for $u_j=r^{-1}-a_j-ib_j$.

**Lemma 2.0 [T].** (a) Isotropic configurations with Nahm-pole asymptotics that are gauge equivalent are equal. So the isotropic moduli spaces of gauge classes are the solution sets themselves.
(b) For $G=SO(4)$ with its principal Nahm pole (the homomorphism $\mathfrak{so}(3)\subset\mathfrak{so}(4)$, i.e. the representation $\mathbf3\oplus\mathbf1$ on $\mathbb R^4$), the isotropic sector is the case $n=2$, $c_1=c_2$.

*Proof.* (a) The proof of [55, Lemma 2.2] applies factor by factor. Near $y=0$ a stabilizing gauge transformation commutes with every $T^{(j)}_i$, since $b_j\sim1/y\neq0$, so it is central. The argument with the connected group $K=SU(2)_L\times SO(3)_{\rm diag}$ is unchanged. (b) $\mathfrak{so}(4)\cong\mathfrak{su}(2)_+\oplus\mathfrak{su}(2)_-$, and $\mathfrak{so}(3)$ embeds diagonally, so $\rho$ is principal in both factors. The Killing form gives equal weights. $\square$

### 2.2 Rescaled form and imported facts

Scale to $r=1$. Put $\tau=y/L$, $\varsigma=s/L$, $v=Lu$, $\nu=L^2-\pi^2$, $v_0(\tau)=-i\pi\cot\pi\tau$ and $w=v-v_0$. Then (1.1) is the gradient flow [55, (1.2), Thm. A(2)]
$$\partial_\varsigma w=\mathcal G_\nu(w):=\mathcal Lw+\bar w^2-\nu,\qquad\mathcal Lw=-iw'+2\bar v_0\bar w, \tag{2.2}$$
on $X=L^2((0,1);\mathbb C)$ with $\langle f,g\rangle=\operatorname{Re}\int\bar fg$, of the action $\mathcal A_\nu(w)=\tfrac12\langle w,\mathcal Lw\rangle+\tfrac13\operatorname{Re}\int w^3-\nu\operatorname{Re}\int w$. We use the following facts.

* **(I1)** $\mathcal L$ is self-adjoint on its maximal domain $Z$, with compact resolvent. $Z\hookrightarrow C^0[0,1]$ compactly, with $|w(\tau)|\le C_Z\|w\|_Z\min(\tau,1-\tau)^{1/2}$ [55, (F1)].
* **(I2)** For $\nu>0$ the critical points are exactly $w_\pm(\nu)$, both nondegenerate, $C^1$ in $\nu$, with $w_-=-\bar w_+$ and $\mathcal A_\nu(w_+)<\mathcal A_\nu(w_-)$ [55, (F2), Thm. A].
* **(I3)** Global exclusion and energy: every trajectory is constant or runs from $k_+$ to $k_-$, with energy $\int\|\partial_\varsigma w\|^2=\Delta\mathcal A(\nu)>0$ [55, Thm. A(3)].
* **(I4)** A priori bounds, uniform for $L\in[L_1,L_2]$ under an energy bound: $\sup_\varsigma\|w(\varsigma)\|_Z\le M$, $|{\rm Re}\,u|\le Cy^{3/2}$ and $|{\rm Im}\,u+1/y|\le Cy$ near $y=0$, and symmetrically at $y=L$ [55, Thm. B]. Also global compactness [55, Thm. C].
* **(I5)** For $0<\nu<\nu_*$ the AH instanton $\mathfrak u$ is, up to translation, the unique non-constant trajectory. Its linearization is Fredholm of index $1$ and onto [55, Thm. D and (F4)–(F5)].

For $SU(2)^n$, $X_n=X^n$ with the weighted inner product $\sum_jc_j\langle\cdot,\cdot\rangle$, the action is $\sum_jc_j\mathcal A_\nu(w_j)$, and (2.2) holds componentwise.

**Lemma 2.1 (graph norm and Hardy bound) [T, S6].** For $w\in Z$, with $w=a+ib$,
$$\|w'\|^2+\pi^2\!\int_0^1\!\frac{2a^2+6b^2}{\sin^2\pi\tau}\,d\tau=\|\mathcal Lw\|^2+4\pi^2\|w\|^2 .$$
In particular $Z\subset H^1_0(0,1)$, $\|w/\min(\tau,1-\tau)\|\le\sqrt2\,\pi\|w\|_Z$ (graph norm $\|w\|_Z^2=\|\mathcal Lw\|^2+\|w\|^2$), and $Y:=[X,Z]_{1/2}\hookrightarrow L^4$.

*Proof.* For $w\in C^\infty_c(0,1)$ there is the pointwise identity
$$|\mathcal Lw|^2=|w'|^2+\pi^2\csc^2(\pi\tau)(2a^2+6b^2)-4\pi^2|w|^2-\tfrac{d}{d\tau}\big[2\pi\cot(\pi\tau)(a^2-b^2)\big]$$
(verify.py S6). Integrate it. Let $T_{\min}$ be the closure of $\mathcal L|_{C^\infty_c}$; then $T_{\max}=T_{\min}^*$. By (I1), $T_{\max}$ is self-adjoint, so $T_{\max}=T_{\max}^*=T_{\min}^{**}=T_{\min}$. Hence $C^\infty_c$ is a core, and the identity extends to $Z$. Then use $\pi\csc\pi\tau\ge1/\min(\tau,1-\tau)$ and $\|\mathcal Lw\|^2+4\pi^2\|w\|^2\le4\pi^2\|w\|_Z^2$. Interpolating between $L^2$ and $H^1_0$ gives $Y\subset H^{1/2}\subset L^4$. $\square$

### 2.3 The abstract framework

We isolate what the gluing and compactness arguments use.

* **(A1)** $X$ is a real separable Hilbert space, and $\mathcal L$ is self-adjoint with domain $Z$ (graph norm) and compact resolvent. Put $Y=[X,Z]_{1/2}$.
* **(A2)** $Q\colon Y\times Y\to X$ is bounded, bilinear and symmetric, with $\|Q(a,b)\|_X\le C_Q\|a\|_Y\|b\|_Y$ and $\|Q(a,b)\|_X\le C_Q\|a\|_Z\|b\|_X$. The form $\langle Q(a,b),c\rangle$ is totally symmetric on $Z$.
* **(A3)** $f\in X$, and $h=H\circ\ell$ is a *tame cylindrical function*: $\ell=(\langle e_1,\cdot\rangle,\dots,\langle e_m,\cdot\rangle)$ with $e_k\in Z$ and $H\in C^\infty_b(\mathbb R^m)$. The case $h=0$ is allowed.
* **(A4)** $\mathcal G:=\mathcal L+Q(\cdot,\cdot)+f+\nabla h$ has finitely many zeros in $Z$ (critical points of $\mathcal A=\tfrac12\langle w,\mathcal Lw\rangle+\tfrac13\langle Q(w,w),w\rangle+\langle f,w\rangle+h$), all nondegenerate: $A_x:=D\mathcal G(x)$ is injective, hence invertible.
* **(A5)** For every $E$ there is $M(E)$ with $\sup_\varsigma\|w(\varsigma)\|_Z\le M(E)$ for every trajectory of energy $\le E$.

A *trajectory* is $w\in C^0(\mathbb R;Z)\cap C^1(\mathbb R;X)$ with $\partial_\varsigma w=\mathcal G(w)$ and limits in $Z$ at $\pm\infty$. Its energy is $\mathcal E(w)=\int\|\partial_\varsigma w\|^2$.

**Proposition 2.2 [T, I].** The isotropic $SU(2)^n$ sector with $h=0$ satisfies (A1)–(A5) for every $L>\pi$, with $Q(a,b)=(\bar a_j\bar b_j)_j$ and $f=-\nu$. It has $2^n$ critical points $k_\sigma=(w_{\sigma_j})_j$. Their Hessians are block diagonal.

*Proof.* (A1) is (I1). (A2): $\|\bar a\bar b\|_{L^2}\le\|a\|_{L^\infty}\|b\|_{L^2}\le C_Z\|a\|_Z\|b\|_X$, and $\|\bar a\bar b\|_{L^2}\le\|a\|_{L^4}\|b\|_{L^4}$ with Lemma 2.1. Total symmetry: $\langle\bar a\bar b,c\rangle=\operatorname{Re}\int abc$ (S7b). (A4) is (I2) factorwise. (A5): energy and action are sums of non-negative factor contributions, so each factor has energy $\le E/\min c_j$, and (I4) applies factorwise. $\square$

*Remark 2.3 (weights and windows).* At the pole, the isotropic linearization has the indicial roots $\{-2,2\}$: the real part behaves like $\tau^{2}$ and the imaginary part like $\tau^{-2}$ (S5c). $Z$ is the energy space, which selects the root $2$; its weight lies inside the central window between the two roots. The knot windows of [56] ($(-\tfrac32,\tfrac12)$) and the surface-operator windows of [61] are not needed, since the AH geometry has no knots. With knots, one would replace (A1) by the non-self-adjoint weighted setting of [61, §8] (Rabier's theorem); Theorem D does not cover that case (§11).

---

## 3. Linear theory

**Lemma 3.1 (energy identity) [T].** For a trajectory from $x$ to $y$, $\mathcal E(w)=\mathcal A(y)-\mathcal A(x)$.

*Proof.* The proof of [55, Lemma 3.2] uses only symmetry of $\mathcal L$, the bound $Z\hookrightarrow Y$, the $Y$-continuity of $Q$ and smoothness of $h$. $\square$

**Lemma 3.2 (regularity) [T].** Let $w$ be a trajectory with $\sup\|w\|_Z\le M$. Then $w\in C^\infty(\mathbb R;Z)$. For every $k\ge1$ and every interval $I$, $\|\partial^k_\varsigma w\|_{W(I)}\le C_k(M)\|\partial_\varsigma w\|_{L^2(I_3;X)}$, where $I_3$ is the $3$-neighbourhood of $I$ and $\|v\|^2_{W(I)}=\|\partial_\varsigma v\|^2+\|\mathcal Lv\|^2+\|v\|^2$ on $I$. The same holds for solutions $\xi\in W$ of the linearized equation $\partial_\varsigma\xi=A(\varsigma)\xi$.

*Proof.* For $k=1$ this is [55, Lemma 5.1]. Its proof uses the identity $\|(\partial_\varsigma-\mathcal L)u\|^2=\|\partial_\varsigma u\|^2+\|\mathcal Lu\|^2$ and difference quotients; the difference-quotient operator $K_h$ is bounded on $X$ by (A2)–(A3). Induction: $v=\partial^k_\varsigma w$ satisfies $(\partial_\varsigma-A(\varsigma))v=\sum_{j=1}^{k-1}c_{jk}\,2Q(\partial^j_\varsigma w,\partial^{k-j}_\varsigma w)+(\text{terms from }h)$. By the $Y$-bound in (A2) and $W\hookrightarrow C^0(Y)$, the right side is in $L^2_{\rm loc}(X)$. Difference quotients then give $\partial^{k+1}_\varsigma w\in W_{\rm loc}$, and $H^1_{\rm loc}(Z)\subset C^0(Z)$. $\square$

**Lemma 3.3 (exponential decay) [T].** Let $x$ be nondegenerate and $\gamma_x={\rm dist}(0,{\rm spec}A_x)$. For every $\gamma<\gamma_x$ there are $\delta,C>0$, depending continuously on $A_x$, with the following property. If $w$ solves $\partial_\varsigma w=\mathcal G(w)$ on $[T,\infty)$ and $\sup_{\varsigma\ge T}\|w(\varsigma)-x\|_Z\le\delta$, then $\|w(\varsigma)-x\|_Z+\|\partial_\varsigma w(\varsigma)\|_Z\le C\,\|w(T)-x\|_X\,e^{-\gamma(\varsigma-T)}$ for $\varsigma\ge T+3$. The same holds at $-\infty$, and for the linear equation.

*Proof.* Put $\xi=w-x$. Then $\xi'=A_x\xi+R(\xi)$ with $\|R(\xi)\|_X\le C\|\xi\|_Z\|\xi\|_X$ by (A2)–(A3), and $DR(\xi)$ is symmetric on $X$. Let $f=\tfrac12\|\xi\|_X^2$. By Lemma 3.2, $f\in C^2$, and
$$f''=\|\xi'\|^2+\langle A_x\xi+DR(\xi)\xi,\ \xi'\rangle .$$
With $\alpha=A_x\xi$ we have $\|\alpha\|\ge\gamma_x\|\xi\|$ and $\|R\|,\|DR(\xi)\xi\|\le C\delta\|\xi\|\le(C\delta/\gamma_x)\|\alpha\|$. So $f''\ge2(1-C'\delta)\|\alpha\|^2\ge4(1-C'\delta)\gamma_x^2f$. Since $f$ is bounded, comparison with $f(T)e^{-2\gamma(\varsigma-T)}$ gives $\|\xi\|_X\le\|\xi(T)\|e^{-\gamma(\varsigma-T)}$ once $\delta$ is small. Lemma 3.2 converts this into $Z$-bounds. $\square$

**Proposition 3.4 (Fredholm property and index) [T, K].** Let $w$ be a trajectory from $x$ to $y$. The operator
$$D_w=\partial_\varsigma-A(\varsigma),\qquad A(\varsigma)=\mathcal L+B(\varsigma),\quad B(\varsigma)=2Q(w(\varsigma),\cdot)+\nabla^2h(w(\varsigma)),$$
is Fredholm $W\to L^2(\mathbb R;X)$. Its index $\mu(x,y)$ depends only on $(x,y)$: it is the relative dimension of the negative spectral subspace of $A_y$ with respect to that of $A_x$. It is additive, $\mu(x,z)=\mu(x,y)+\mu(y,z)$. For the $SU(2)$ sector, $\mu(k_+,k_-)=1$ for every $\nu>0$. For $SU(2)^n$, $\mu(k_\sigma,k_\tau)=|\sigma|_+-|\tau|_+$, where $|\sigma|_+$ is the number of plus signs.

*Proof.* $B(\varsigma)$ is bounded and symmetric on $X$ by (A2), and norm-continuous in $\varsigma$ because $w\in C^0(Z)$. Its limits are $A_x-\mathcal L$ and $A_y-\mathcal L$, and the end operators are invertible by (A4). Robbin–Salamon [37, Thm. A] gives the Fredholm property and identifies the index with the spectral flow. Sign check: $\partial_\varsigma-\tanh\varsigma$ on $\mathbb R$ has index $-1$, consistent with the relative-dimension formula. Homotopy invariance (the paths with fixed ends form a convex set) and additivity under concatenation are standard [37]. For $SU(2)$, $\mu(k_+,k_-)=1$ for small $\nu$ by (I5). As $\nu$ varies, the ends $A_\pm(\nu)$ move continuously through invertible operators by (I2), so the index is constant. The $SU(2)^n$ formula follows by additivity over factors. ($\mu(k_+,k_-)=1$ is confirmed numerically for $\nu\in\{0.5,2,10\}$ by Sturm labels, N2b.) $\square$

**Lemma 3.5 (the nonlinear map) [T, S7a].** Let $x,y$ be critical points and $w_{\rm ref}$ a smooth path equal to $x$ for $\varsigma\le-1$ and to $y$ for $\varsigma\ge1$. Then $\mathcal F(w)=\partial_\varsigma w-\mathcal G(w)$ is a smooth map $w_{\rm ref}+W\to L^2(\mathbb R;X)$, and
$$\mathcal F(w+\xi)=\mathcal F(w)+D_w\xi-Q(\xi,\xi)-N_h(w,\xi),\qquad\|Q(\xi,\eta)\|_{L^2X}\le C\|\xi\|_W\|\eta\|_W,\qquad\|N_h(w,\xi)\|_{L^2X}\le C\|\xi\|_W^2 .$$
The zeros of $\mathcal F$ are exactly the trajectories from $x$ to $y$.

*Proof.* The identity is exact when $h=0$ (S7a). The quadratic bound uses $W\hookrightarrow C^0_b(\mathbb R;Y)$ [47, Ch. 1, Thm. 3.1] and $W\subset L^2(Y)$. For $h$, the remainder of $\nabla h$ is a finite sum of terms $\partial^2_{kl}H(\cdot)\ell_k(\xi)\ell_l(\xi)e_j$, bounded by $C\|\xi(\varsigma)\|_X^2$ pointwise in $\varsigma$. Zeros are trajectories by Lemma 3.2. Conversely, trajectories lie in $w_{\rm ref}+W$ by Lemma 3.3. $\square$

So, where $D_w$ is onto, $\widetilde{\mathcal M}(x,y)=\mathcal F^{-1}(0)$ is a smooth manifold of dimension $\mu(x,y)$ with a free $\mathbb R$-action, and $\mathcal M(x,y)=\widetilde{\mathcal M}(x,y)/\mathbb R$ for $x\ne y$.

---

## 4. Automatic transversality (Theorem B)

We work in the original variables $(s,y)\in\Sigma_L:=\mathbb R\times(0,L)$, with $r=1$ and $\varepsilon=r^{-2}=1$. Write $z=s+iy$ and $2\partial_{\bar z}=\partial_s+i\partial_y$. Let $u$ be any solution in the class $\mathcal T_L$ of [55, §1.2]. The linearization is $D_u\xi=2\partial_{\bar z}\xi-2\bar u\bar\xi$. In the variables of §2.2 this is $L^{-2}$ times $D_w$ applied to the rescaled $\xi$, so the kernels correspond.

**Theorem B [T].** Let $L>\pi$ and let $u$ correspond to any $w\in\mathcal T_L$. Then $\dim\ker D_w\le1$. If $w$ is non-constant, then $\ker D_w=\mathbb R\,\partial_\varsigma w$ and $D_w$ is onto. In the $SU(2)^n$ sector every trajectory is regular.

The proof occupies §§4.1–4.5.

### 4.1 A conservation law

**Lemma 4.1 [T, S1].** For every $C^1$ function $\xi$ and $\psi:=(u^2-1)\xi$,
$$2\partial_{\bar z}\psi=(u^2-1)\,D_u\xi+4\operatorname{Re}\big(u(\bar u^2-1)\xi\big).$$
In particular $\operatorname{Im}(2\partial_{\bar z}\psi)=0$ when $D_u\xi=0$.

*Proof.* $2\partial_{\bar z}\psi=2u(2\partial_{\bar z}u)\xi+(u^2-1)2\partial_{\bar z}\xi$, with $2\partial_{\bar z}u=\bar u^2-1$ and $2\partial_{\bar z}\xi=D_u\xi+2\bar u\bar\xi$. Then $2u(\bar u^2-1)\xi+2\bar u(u^2-1)\bar\xi=4\operatorname{Re}(u(\bar u^2-1)\xi)$. $\square$

The structural reason is that the nonlinearity is $\overline{\Phi'(u)}$-like: $\Phi(u)=u^3/3-u$ satisfies $2\partial_{\bar z}\Phi=|u^2-1|^2\in\mathbb R$. Equivalently, $\partial_s\operatorname{Im}\Phi+\partial_y\operatorname{Re}\Phi=0$ (S2a–b). Lemma 4.1 is the linearization of this flux law. The negative control S1n shows that $(u^2+1)\xi$ does not work.

### 4.2 The real potential

**Lemma 4.2 [T, S3].** Let $\xi\in\ker D_u$ be smooth. There is a real $\chi\in C^\infty(\Sigma_L)$, unique up to a constant, with $\psi=\chi_s-i\chi_y=2\partial_z\chi$. It solves
$$\Delta\chi=b\cdot\nabla\chi,\qquad b=4(\operatorname{Re}\tilde c,\operatorname{Im}\tilde c),\qquad\tilde c=\begin{cases}u\,\overline{(u^2-1)}/(u^2-1),&u^2\ne1,\\0,&u^2=1,\end{cases}\qquad|\tilde c|\le|u|. \tag{4.1}$$
For $\xi=\partial_su$ one can take $\chi=H:=\operatorname{Re}(u^3/3-u)$ (S2c).

*Proof.* $\operatorname{Im}(2\partial_{\bar z}\psi)=\partial_s\psi_2+\partial_y\psi_1=0$ says that the 1-form $\psi_1ds-\psi_2dy$ is closed. The strip is simply connected, so $\chi$ exists. Then $2\partial_{\bar z}\psi=\Delta\chi$ (S3b), and $\operatorname{Re}$ of Lemma 4.1 gives $\Delta\chi=4\operatorname{Re}(u(\bar u^2-1)\xi)$. Where $u^2\neq1$, $\xi=\psi/(u^2-1)$ and $u(\bar u^2-1)\xi=\tilde c\psi$ (S3d). Where $u^2=1$, both sides vanish. Finally $|\tilde c|=|u|$ off that set (S3c). $\square$

The drift $b$ is bounded on compact subsets of $\Sigma_L$ and measurable. Equation (4.1) has **no zeroth-order term**, so it obeys the strong maximum principle.

### 4.3 Behaviour at the Nahm pole

Write $y_*=\min(y,L-y)$ and $D:=u+i/y$ near $y=0$.

**Lemma 4.3 [T, S4a, S5a–b].** Let $\xi\in\ker D_w$. There are $C,\gamma>0$ with:
1. $|\xi(s,y)|\le Ce^{-\gamma|s|}y_*^{3/2}$ on $\Sigma_L$;
2. $|\psi|+|\nabla\chi|\le Ce^{-\gamma|s|}y_*^{-1/2}$;
3. $b=(0,-4/y)+\beta$ near $y=0$ and $b=(0,4/(L-y))+\beta$ near $y=L$, with $|\beta|\le C$.

*Proof.* By Lemmas 3.2–3.3 (linear case), $\xi\in C^\infty(\mathbb R;Z)$ and $\|\xi(\varsigma)\|_Z+\|\partial_\varsigma\xi(\varsigma)\|_Z\le Ce^{-\gamma|\varsigma|}$. By (I1) and [55, Lemma 2.1(b)], at each fixed $s$ we have $|\xi|,|g|\le C(s)y^{1/2}$ with $g:=\partial_s\xi$ and $C(s)\le Ce^{-\gamma|s|}$, and $|D|\le C_1y^{1/2}$.

(1) The kernel equation reads $i\partial_y\xi-2\bar u\bar\xi=-g$, and $\bar u=i/y+\bar D$. With $\xi=a+ib$, S5a–b give
$$-y^{-2}(y^2b)_y=\operatorname{Re}(-g+2\bar D\bar\xi),\qquad y^2(a/y^2)_y=\operatorname{Im}(-g+2\bar D\bar\xi),$$
and both right sides are $O(C(s)y^{1/2})$. Since $y^2b\to0$, $|y^2b|\le\int_0^y t^2|\cdot|\,dt\le C(s)y^{7/2}$. Integrating the second identity from $y$ to $y_1$, $|a/y^2|\le|a(y_1)|/y_1^2+C(s)\int_y^{y_1}t^{-3/2}dt\le C(s)y^{-1/2}$. So $|\xi|\le C(s)y^{3/2}$. The end $y=L$ is symmetric, by the reflection S8b.

(2) $|u^2-1|\le Cy_*^{-2}$ by [55, Lemma 2.1(b)], so $|\psi|\le Ce^{-\gamma|s|}y_*^{-1/2}$, and $|\nabla\chi|=|\psi|$.

(3) $\omega:=u^2-1$ satisfies $|\omega|\ge1/(2y^2)$ and $|\operatorname{Im}\omega|=2|pq|\le Cy^{-1/2}$ for small $y$, because $|p|\le Cy^{1/2}$ and $|q|\le2/y$ (here $u=p+iq$). So $|\bar\omega/\omega-1|=2|\operatorname{Im}\omega|/|\omega|\le Cy^{3/2}$, and $\tilde c+i/y=D+u(\bar\omega/\omega-1)=O(y^{1/2})$ (checked symbolically in S4a). $\square$

### 4.4 The six-dimensional lift

Near $y=0$, (4.1) reads $\chi_{ss}+\chi_{yy}+\tfrac4y\chi_y=b_1\chi_s+\beta_2\chi_y$. The left side is the Laplacian of $\mathbb R_s\times\mathbb R^5$ applied to $\hat\chi(s,x):=\chi(s,|x|)$ (S4b). Fix $s_0$, let $y_1>0$ be small, and put $\Omega=(s_0-1,s_0+1)\times B^5_{y_1}\subset\mathbb R^6$.

**Lemma 4.4 [T].** $\hat\chi\in W^{1,2}(\Omega)\cap C^0(\bar\Omega)$, and $\hat\chi$ is a weak solution on all of $\Omega$, including the axis $\{x=0\}$, of
$$\Delta_6\hat\chi-\hat b\cdot\nabla\hat\chi=0,\qquad\hat b=(b_1,\ \beta_2x/|x|)\in L^\infty(\Omega).$$

*Proof.* By Lemma 4.3(2), $|\nabla\hat\chi|\le C|x|^{-1/2}$. This is in $L^2(\Omega)$, and it is integrable along radial segments, so $\hat\chi$ extends continuously to the axis. Let $\eta_\delta(|x|)$ vanish for $|x|<\delta$, equal $1$ for $|x|>2\delta$, with $|\nabla\eta_\delta|\le2/\delta$. For $\phi\in C^\infty_c(\Omega)$ the classical equation gives $\int\nabla\hat\chi\cdot\nabla(\eta_\delta\phi)+(\hat b\cdot\nabla\hat\chi)\eta_\delta\phi=0$. The term $\int\phi\nabla\hat\chi\cdot\nabla\eta_\delta$ is bounded by $C\delta^{-1}\delta^{-1/2}\cdot\delta^5\to0$. The other terms converge by dominated convergence. $\square$

The same holds near $y=L$, with $L-y$ in place of $y$.

### 4.5 Proof of Theorem B

*Limits at the ends.* By Lemma 4.3(2), the oscillation of $\chi(s,\cdot)$ on $[0,L]$ is at most $\int_0^L|\chi_y|dy\le Ce^{-\gamma|s|}$. Also $|\chi(s,y_0)-\chi(s',y_0)|\le\int_s^{s'}Ce^{-\gamma|t|}dt$. Hence $\chi\to c_\pm$ uniformly as $s\to\pm\infty$, and $\chi$ extends continuously to $\bar\Sigma_L$.

*At most one dimension.* Suppose $\xi_1,\xi_2\in\ker D_w$ are linearly independent, with potentials $\chi_k$ and limits $c^{(k)}_\pm$. Choose $(\alpha_1,\alpha_2)\ne0$ with $\sum_k\alpha_k(c^{(k)}_+-c^{(k)}_-)=0$. Then $\xi=\sum\alpha_k\xi_k\neq0$ has the potential $\chi=\sum\alpha_k\chi_k-\sum\alpha_kc^{(k)}_-$, which tends to $0$ at both ends. Suppose $\sup\chi=m>0$. Because of the uniform limits, $m$ is attained at some $p\in\bar\Sigma_L$.
* If $p$ is interior, the strong maximum principle [41, Thm. 3.5] applies: $\chi\in C^2$, there is no zeroth-order term, and $b$ is locally bounded. So $\chi\equiv m$, which contradicts $\chi\to0$.
* If $p=(s_p,0)$, then $\hat\chi$ attains $\sup_\Omega\hat\chi=m\ge0$ at the interior point $(s_p,0)$ of $\Omega$. The strong maximum principle for $W^{1,2}$ weak subsolutions [41, Thm. 8.19] applies, since its hypotheses (8.5), (8.6) and (8.8) hold with $a^{ij}=\delta^{ij}$, bounded $c^i=-\hat b^i$ and $b^i=d=0$. So $\hat\chi\equiv m$ on $\Omega$, $\chi\equiv m$ on an open subset of $\Sigma_L$, and the interior case gives a contradiction.
* The case $p=(s_p,L)$ is the same.

Applying the same argument to $-\chi$ gives $\chi\equiv0$. Then $\psi=(u^2-1)\xi\equiv0$.

**Lemma 4.5 [T].** The set $\{u^2=1\}$ is discrete.

*Proof.* $f=u-1$ satisfies $2\partial_{\bar z}f=\bar u^2-1=\bar f\,(\bar u+1)$, a real-linear Cauchy–Riemann equation with locally bounded coefficient. By the Carleman similarity principle [42], [40, §2.3], either $f\equiv0$, which contradicts the Nahm pole, or its zeros are isolated. The same holds for $u+1$. $\square$

So $\xi=0$ on a dense set, and $\xi\equiv0$, a contradiction. Hence $\dim\ker D_w\le1$.

*Non-constant trajectories.* By S3a and Lemmas 3.2–3.3, $\partial_\varsigma w\in\ker D_w\setminus\{0\}$. By Proposition 3.4 the index is $1$. Hence $\ker D_w=\mathbb R\partial_\varsigma w$ and ${\rm coker}\,D_w=0$. For $SU(2)^n$, $D_w$ is block diagonal: each factor is constant (and then invertible by (I2)) or non-constant (and then onto). $\square$

**Corollary 4.6 (flux bound) [T].** Let $\mathfrak u$ be any non-constant isotropic trajectory, and let $h_L>0$ be such that $H(k_\pm)=\mp h_L$ [55, (F2)]. Then $-h_L<H(s,y)<h_L$ on $\Sigma_L$, where $H=\operatorname{Re}(u^3/3-u)$.

*Proof.* $H$ is the potential of $\xi=\partial_su$ (Lemma 4.2), with limits $\mp h_L$ at $s\to\mp\infty$, and it extends continuously to $\bar\Sigma_L$ (Lemma 4.3). Let $m=\sup H\ge h_L$. If $m>h_L$, then $m$ is attained at a point of $\bar\Sigma_L$, since near the ends $H$ is close to $\mp h_L$. The two cases of §4.5 (interior point, or a point on the axis after the lift) then make $H$ constant, a contradiction. So $m=h_L$. If $H(p)=h_L$ at some $p\in\bar\Sigma_L$, the same argument again makes $H$ constant. Hence $H<h_L$, and symmetrically $H>-h_L$. $\square$

Numerically $h_L$ (in rescaled units) equals the leading coefficient $a$ of $\operatorname{Re}v_+\sim a\tau^2$ (N1a). The bound $\max|H|\le a$ holds on the computed AH trajectories up to an overshoot of order $10^{-3}$ that decreases under grid refinement (N3d, N3f).

*Remarks.* (1) The argument uses the rank-one (line bundle) structure and the holomorphic primitive $\Phi$. It does not apply to the full non-isotropic HW operator, where transversality genuinely fails (index $-3$ [55, §1.1]), or to the coupled systems of §9.3. (2) It is a two-dimensional analogue of automatic transversality [43, 44], but no zeros are counted. The Nahm pole enters only through the six-dimensional lift, which turns the singular boundary into an axis of codimension five, a set of zero capacity.

---

## 5. Global existence and uniqueness beyond the fold (Theorem C)

**Theorem C [T].** For every $L>\pi r$ the non-constant isotropic $SU(2)$ trajectories form a single $\mathbb R$-orbit $\{\mathfrak u_L(\cdot+t)\}$ from $k_+$ to $k_-$. $\mathfrak u_L$ is transversally cut out, depends continuously differentiably on $L$ (in $W$, after a translation normalization), agrees with the AH instanton of (I5) for $L$ near $\pi r$, and has energy $6\pi^2r^3L^{-2}\Delta\mathcal A(\nu)$. The complete isotropic HW flow category $\mathscr C_{\rm iso}(L)$ is the framed flow category with objects $k_+$, $k_-$ ($\mathrm{gr}\,k_+=\mathrm{gr}\,k_-+1$) and $\mathcal M(k_+,k_-)=\{[\mathfrak u_L]\}$ a framed point. Its Cohen–Jones–Segal realization is contractible.

*Proof.* Take $r=1$ and use the variables of §2.2. Then $\nu\in(0,\infty)$ enters only through the constant $f=-\nu$ and the ends $w_\pm(\nu)$, which are $C^1$ in $\nu$ by (I2). Fix a smooth reference path $w_{{\rm ref},\nu}=\beta(-\varsigma)w_+(\nu)+\beta(\varsigma)w_-(\nu)$. Let
$$\mathcal P=\{(\nu,[w]):\nu>0,\ w\text{ a non-constant trajectory at }\nu\}$$
with the topology in which $(\nu_n,[w_n])\to(\nu,[w])$ iff $\nu_n\to\nu$ and, after translations, $w_n-w_{{\rm ref},\nu_n}\to w-w_{{\rm ref},\nu}$ in $W$. Let $\pi\colon\mathcal P\to(0,\infty)$ be the projection.

*Step 1: $\pi$ is a local homeomorphism.* Let $(\nu_0,[w_0])\in\mathcal P$. By Theorem B, $D_{w_0}$ is onto with kernel $\mathbb R\partial_\varsigma w_0$. Let $W_\perp=\{\xi\in W:\langle\xi,\partial_\varsigma w_0\rangle_{L^2(X)}=0\}$ and
$$F(\nu,\xi)=\mathcal F_\nu\big(w_0+(w_{{\rm ref},\nu}-w_{{\rm ref},\nu_0})+\xi\big).$$
$F$ is $C^1$ (Lemma 3.5), and $\partial_\xi F(\nu_0,0)=D_{w_0}|_{W_\perp}$ is an isomorphism: it is injective since $W_\perp\cap\ker D_{w_0}=0$, and surjective since $D_{w_0}$ is onto and kills $\partial_\varsigma w_0$. The implicit function theorem gives a unique $C^1$ branch $\xi(\nu)$. Every trajectory near $w_0$ has a translate in the slice, because $t\mapsto\langle w(\cdot+t)-w_0,\partial_\varsigma w_0\rangle$ has derivative $\approx\|\partial_\varsigma w_0\|^2\ne0$ at $t=0$. So $\pi$ is a homeomorphism near $(\nu_0,[w_0])$.

*Step 2: $\pi$ is proper.* Let $\nu_n\to\nu_*\in(0,\infty)$ and $(\nu_n,[w_n])\in\mathcal P$. Translate so that $\mathcal A_{\nu_n}(w_n(0))$ is the midpoint of the critical values. By (I4), uniformly for $L$ in a compact interval and under the energy bound $\sup_n\Delta\mathcal A(\nu_n)<\infty$, together with Lemma 3.2, a subsequence converges in $C^0_{\rm loc}(\mathbb R;Z)$. (The argument of [55, §6] applies verbatim with $\nu_n$ varying; Palais–Smale [55, Lemma 5.2(b)] passes to the limit $\nu_*$.) The limit $w$ is a non-constant trajectory at $\nu_*$, by the midpoint normalization and (I3). Convergence in $W$ follows if, for some $T$ and all large $n$, $\|w_n(\varsigma)-w_\pm(\nu_n)\|_Z\le\delta$ for $\pm\varsigma\ge T$, by Lemma 3.3 with constants uniform near $\nu_*$. If this failed, there would be $|\varsigma_n|\to\infty$ violating it. The translates $w_n(\cdot+\varsigma_n)$ would converge to a trajectory $v$ with action at $\varsigma=0$ on one side of the midpoint. If $v$ were non-constant, it would run from $k_+$ to $k_-$ with energy $\Delta\mathcal A(\nu_*)$ by (I3), as does $w$. Local convergence in $C^0_{\rm loc}(Z)$ gives convergence of the energies on compact intervals. So for large $T$ and $n$ the energies of $w_n$ on the disjoint intervals $[-T,T]$ and $[\varsigma_n-T,\varsigma_n+T]$ would both be close to $\Delta\mathcal A(\nu_*)$, which contradicts $\mathcal E(w_n)=\Delta\mathcal A(\nu_n)\to\Delta\mathcal A(\nu_*)$. If $v$ is constant, it is the critical point on that side, which contradicts the choice of $\varsigma_n$.

*Step 3: covering.* $\mathcal P$ is metrizable. A proper local homeomorphism onto a connected manifold is a covering map with finite fibres; its image is open and closed. The image contains $(0,\nu_*)$ by (I5), so it is $(0,\infty)$. The fibre cardinality is constant, and equals $1$ on $(0,\nu_*)$ by (I5). Hence $|\mathcal M_\nu(k_+,k_-)|=1$ for all $\nu>0$, and $\nu\mapsto[\mathfrak u_\nu]$ is $C^1$ by Step 1.

The remaining statements are (I3), [55, Thm. A(3)] for the energy, and the argument of [55, Thm. D(3), Cor. E]: the realization is $\Sigma^{-N}(S^N\cup_{\pm1}e^{N+1})\simeq*$. $\square$

*Remarks.* (1) The covering argument needs regularity at *every* $\nu$. Without Theorem B one would only get a signed count, after perturbation. (2) For $\nu\in\{0.5,2,5\}$, Newton's method from several perturbed initial guesses always converges to the same trajectory, which satisfies the energy identity to discretization accuracy (N3). This is consistent with Theorem C, and is not used.

---

## 6. Gluing (Theorem D)

Work in the framework (A1)–(A5). For critical points $x\ne y$, $\overline{\mathcal M}(x,y)$ is the set of broken trajectories $([u_1],\dots,[u_k])$, $u_i\in\widetilde{\mathcal M}(z_{i-1},z_i)$, $z_0=x$, $z_k=y$, with the Floer–Gromov topology: convergence in $C^\infty_{\rm loc}(\mathbb R;Z)$ after translations at each level, plus convergence of energies.

**Theorem D [T].** Assume all moduli spaces $\widetilde{\mathcal M}(x',y')$ with $\mu(x',y')\le3$ are regular.
1. *(Codimension one.)* Let $K_1\subset\mathcal M(x,y)$ and $K_2\subset\mathcal M(y,z)$ be compact. There are $R_0$ and a map $G\colon(R_0,\infty]\times K_1\times K_2\to\overline{\mathcal M}(x,z)$ with $G(\infty,\cdot)={\rm id}$ on broken pairs, $G(R,\cdot)\in\mathcal M(x,z)$ for $R<\infty$, smooth in $R$ for $R<\infty$. It is a homeomorphism onto a neighbourhood of $K_1\times K_2$ in $\mathcal M(x,z)\cup\big(\mathcal M(x,y)\times\mathcal M(y,z)\big)$.
2. *(Codimension two.)* For $x\to y_1\to y_2\to z$ and compact $K_1,K_2,K_3$ there is $G_2\colon(R_0,\infty]^2\times K_1\times K_2\times K_3\to\overline{\mathcal M}(x,z)$, a homeomorphism onto a neighbourhood of $K_1\times K_2\times K_3$. On $\{R_1=\infty\}$ it equals $([w_1],G^{y_1y_2z}(R_2,\cdot))$, and on $\{R_2=\infty\}$ it equals $(G^{xy_1y_2}(R_1,\cdot),[w_3])$.
3. *(Corners.)* If $\mu(x,z)\le3$, then $\overline{\mathcal M}(x,z)$ is a compact topological manifold with corners of dimension $\mu(x,z)-1$, smooth in the interior. Its codimension-$k$ stratum is the set of $k$-fold broken trajectories, and its faces are $\partial_y\overline{\mathcal M}(x,z)=\overline{\mathcal M}(x,y)\times\overline{\mathcal M}(y,z)$, indexed by intermediate critical points (an $\langle\mu-1\rangle$-structure in the sense of [25, §3] up to dimension $2$).

Compactness of $\overline{\mathcal M}$ is Theorem E.

*Proof.* We give the codimension-one case in detail and indicate the changes for codimension two. Fix representatives $w_i$ in slices, normalized by the midpoint values of the action. Let $\gamma<\gamma_y$ (Lemma 3.3).

*Step 1 (pregluing).* Let $\beta$ be a cut-off equal to $1$ on $(-\infty,-1]$ and $0$ on $[1,\infty)$. Put
$$u_R(\varsigma)=y+\beta(\varsigma)\big(w_1(\varsigma+R)-y\big)+(1-\beta(\varsigma))\big(w_2(\varsigma-R)-y\big).$$
$\mathcal F(u_R)$ is supported in $[-1,1]$, where both deviations from $y$ and their derivatives are $O(e^{-\gamma R})$ in $Z$ (Lemma 3.3). The nonlinear terms there are quadratic in these deviations. So $\|\mathcal F(u_R)\|_{L^2X}\le Ce^{-\gamma R}$.

*Step 2 (uniform right inverse).* Let $K_R\subset W$ be the span of $\beta\,\kappa_1(\cdot+R)$ and $(1-\beta)\kappa_2(\cdot-R)$ for $\kappa_i\in\ker D_{w_i}$; its dimension is $\mu(x,y)+\mu(y,z)=\mu(x,z)$ for large $R$. *Claim:* there are $R_0$, $C$ with $\|\xi\|_W\le C\|D_{u_R}\xi\|$ for $\xi\in K_R^{\perp}$ ($W$-orthogonal complement) and $R\ge R_0$. If not, take $R_n\to\infty$ and $\xi_n\perp K_{R_n}$, $\|\xi_n\|_W=1$, $D_{u_{R_n}}\xi_n\to0$. Split $\xi_n$ with a partition of unity at scale $R_n/2$; the commutator errors are $O(1/R_n)$.
* The piece near the neck sees $\partial_\varsigma-A_y+O(e^{-\gamma R_n/2})$. $\partial_\varsigma-A_y$ is invertible on $W$ by Plancherel, with $\|(i\omega-A_y)^{-1}\|\le\gamma_y^{-1}$. So this piece tends to $0$.
* The left piece $\xi^1_n$, translated by $R_n$, is bounded in $W$ and satisfies $\|D_{w_1}\xi^1_n\|\to0$. Since $D_{w_1}$ is Fredholm with invertible ends, there are $T$ and $C$ with $\|\xi\|_W\le C(\|D_{w_1}\xi\|+\|\xi\|_{L^2([-T,T];X)})$ for all $\xi\in W$ (the standard semi-Fredholm estimate, [37, §3], [38, §2]). By Aubin–Lions [53] ($Z\Subset X$), a subsequence converges in $L^2([-T,T];X)$, so it is Cauchy, hence convergent, in $W$. The limit $\xi^1$ lies in $\ker D_{w_1}$. Orthogonality to $K_{R_n}$ passes to the limit and gives $\xi^1\perp\ker D_{w_1}$, so $\xi^1=0$ and $\|\xi^1_n\|_W\to0$. The same holds on the right.
* Hence $\|\xi_n\|_W\to0$, a contradiction.

By the claim, $D_{u_R}|_{K_R^\perp}$ is injective with closed range. Its index is ${\rm ind}D_{u_R}-\dim K_R=\mu(x,z)-\mu(x,z)=0$, where ${\rm ind}D_{u_R}=\mu(x,z)$ by Proposition 3.4. So it is an isomorphism, and $T_R:=(D_{u_R}|_{K_R^\perp})^{-1}$ satisfies $\|T_R\|\le C$ uniformly.

*Step 3 (contraction).* We look for $\xi=T_R\eta$ with $\mathcal F(u_R+\xi)=0$. By Lemma 3.5 this is the fixed-point equation $\eta=\Phi_R(\eta):=-\mathcal F(u_R)+Q(T_R\eta,T_R\eta)+N_h(u_R,T_R\eta)$. On the ball $\|\eta\|\le2Ce^{-\gamma R}$, $\Phi_R$ is a contraction for $R\ge R_0$, since the nonlinearity is quadratic with constants independent of $R$. Its fixed point $\eta_R$ depends smoothly on $(R,w_1,w_2)$ by the implicit function theorem with parameters. Put $G(R,[w_1],[w_2])=[u_R+T_R\eta_R]$, with $\|T_R\eta_R\|_W\le Ce^{-\gamma R}$.

*Step 4 (local surjectivity and injectivity).* Suppose $w_n\in\mathcal M(x,z)$ converge to $([w_1],[w_2])$ in the Floer–Gromov sense. By Lemma 3.3, applied on the necks where $w_n$ is $\delta$-close to $y$, there are $R_n\to\infty$, nearby $(w_1',w_2')$ in the slices, and translations with $\|w_n-u_{R_n}(w_1',w_2')\|_W\to0$. A finite-dimensional implicit function argument adjusts $(R_n,w'_1,w'_2)$ and the translation so that $w_n-u_{R_n}\in K_{R_n}^\perp={\rm im}\,T_{R_n}$. The differential of the relevant map is invertible: it is close to the pairing of $K_R$ with $\partial_R u_R$ and with the tangent spaces of the slices. Uniqueness of the fixed point in the small ball then gives $w_n=G(R_n,\dots)$. The same uniqueness gives injectivity of $G$. Continuity at $R=\infty$ holds because $\|T_R\eta_R\|_W\to0$. A continuous injection of the compact space $[R_0',\infty]\times K_1\times K_2$ into a Hausdorff space is a homeomorphism onto its image, and by surjectivity the image is a neighbourhood.

*Codimension two.* Preglue three trajectories with parameters $(R_1,R_2)$. The proof of Step 2 now has three localized pieces and two necks, and gives a right inverse bounded uniformly for $R_1,R_2\ge R_0$. Steps 3–4 are unchanged. When $R_1\to\infty$ with $R_2$ fixed, the left piece of the fixed point converges to $w_1$, and the right piece converges to the fixed point of the two-fold problem for $(w_2,w_3)$, by uniqueness in the contraction ball. This gives the boundary behaviour stated in (2).

*Corners.* Put $\rho_i=1/R_i\in[0,1/R_0)$. Then (1) and (2) give charts $[0,\epsilon)^k\times\mathbb R^{d-k}$, $k\le2$, $d=\mu(x,z)-1$, around every broken point, and the interior is smooth by Lemma 3.5. So $\overline{\mathcal M}(x,z)$ is a topological manifold with corners. The face structure is read off from the intermediate critical points. $\square$

*Remarks.* (1) The exactly quadratic nonlinearity (S7a) makes Step 3 elementary. No $C^1$ estimate for a general nonlinearity is needed. (2) We do not claim that the charts give a smooth structure at the corners compatible across faces. The obstruction is the one described in [54, Remark 4.4]: gluing parameters behave like $e^{-\lambda R}$ with unequal rates. For the product categories of §9, where everything is explicit, the corner structure is smooth (permutohedra). (3) In the isotropic $SU(2)$ sector Theorem D is vacuous (no broken trajectories). It is used for $SU(2)^n$ (where it reproduces the explicit product structure, by uniqueness) and for the coupled systems of §9.3, where it is the only source of the ends of the 1-dimensional moduli spaces.

---

## 7. Compactness (Theorem E)

**Theorem E [T, I].**
1. In the framework (A1)–(A5), every sequence in $\mathcal M(x,z)$ has a subsequence converging in the Floer–Gromov sense to a broken trajectory from $x$ to $z$ with strictly increasing critical values. The total energy is preserved. So $\overline{\mathcal M}(x,z)$ is compact.
2. The isotropic $SU(2)^n$ sectors satisfy (A5) for every $L>\pi$, and so do their tame perturbations of Proposition 7.2.
3. In these sectors there is no bubbling: neither in the interior, nor through loss of the Nahm pole, nor through loss of energy at the poles.

*Proof of (1).* By (A5) and Lemma 3.2, the $w_n$ are bounded in $C^k_{\rm loc}(\mathbb R;Z)$ for all $k$. Then $\partial_\varsigma w_n$ is precompact in $C^0_{\rm loc}(X)$ (Arzelà–Ascoli, $Y\Subset X$), and $w_n$ is precompact in $C^0_{\rm loc}(Y)$. Hence $\mathcal Lw_n=\partial_\varsigma w_n-Q(w_n,w_n)-f-\nabla h(w_n)$ converges in $C^0_{\rm loc}(X)$, so $w_n$ converges in $C^0_{\rm loc}(Z)$; iterating, in $C^\infty_{\rm loc}(Z)$. Sequences with $\mathcal G(w)\to0$ and bounded $Z$-norm have subsequences converging to critical points (Palais–Smale, as in [55, Lemma 5.2(b)]: $Z\Subset X$ and $\mathcal L$ is closed). The rest is the standard breaking argument [39, §2.4], [38, §3]. Normalize translations at the finitely many action levels crossed. Lemma 3.3 shows that no energy is lost on necks near nondegenerate critical points. The energy identity (Lemma 3.1) shows that the pieces exhaust the energy. $\square$

*Proof of (2) and (3) for $h=0$.* This is [55, Thms. B, C] factorwise. The Keller–Osserman barrier [48, 49] excludes interior blow-up. The boundary blow-up classification [55, Lemma 4.3, Prop. 4.5] excludes loss of the pole, and the energy identity excludes energy loss. $\square$

**Proposition 7.2 (a priori bounds for tame perturbations) [T].** Let $h=H\circ\ell$ with $e_k\in C^\infty_c((0,1);\mathbb C^n)$ supported in $[\tau_e,1-\tau_e]$ and $H\in C^\infty_b(\mathbb R^m)$. Then trajectories of $\partial_\varsigma w=\mathcal G_\nu(w)+\nabla h(w)$ with energy $\le E$ satisfy $\sup_\varsigma\|w(\varsigma)\|_Z\le M(E,L,\|H\|_{C^2},e)$, uniformly for $L$ in compact subsets of $(\pi,\infty)$.

*Proof.* In the original variables each component solves $2\partial_{\bar z}u_j=\bar u_j^2-1+P_j$. Here $P_j(s,y)$ is a finite sum of terms $\partial_kH(\ell(w(\varsigma)))\,e_{k,j}(y/L)$ times powers of $L$, so $|P_j|\le C_P$, and ${\rm supp}P_j\subset\{L\tau_e\le y\le L(1-\tau_e)\}$.

*(a) Interior bound by blow-up.* We claim $\sup y_*|u_j|\le K(C_P,L)$. If not, there are solutions and points $z_0$ with $M:=y_*(z_0)|u(z_0)|\to\infty$. Hofer's lemma [40, Lemma 4.6.4], applied to $F=|u|$ on the closed disc of radius $3\epsilon_0$ around $z_0$, $\epsilon_0=y_*(z_0)/4$, gives $z_1$ and $\epsilon_1\le\epsilon_0$ with $\epsilon_1F(z_1)\ge M/4$ and $F\le2F(z_1)$ on $B_{\epsilon_1}(z_1)$. The rescaled $\hat u(\zeta)=u(z_1+\zeta/F(z_1))/F(z_1)$ satisfies $|\hat u|\le2$ on $|\zeta|<M/4$, $|\hat u(0)|=1$, and $2\partial_{\bar\zeta}\hat u=\bar{\hat u}^2-F(z_1)^{-2}(1-P)$. By Calderón–Zygmund estimates the $\hat u$ are bounded in $W^{1,p}_{\rm loc}$, $p>2$, so they are precompact in $C^0_{\rm loc}(\mathbb C)$. The limit is a bounded entire solution of $2\partial_{\bar\zeta}\hat u=\bar{\hat u}^2$, first weakly and then classically. For it, $\varphi=|\hat u|^2$ satisfies $\Delta\varphi\ge4\varphi^2$ (S9a with $\varepsilon=0$). The barrier $\Phi_R=6R^2/(R^2-|\zeta|^2)^2$ satisfies $\Delta\Phi_R\le4\Phi_R^2$ (S9b), so comparison on $B_R$ gives $\varphi(0)\le6/R^2\to0$, which contradicts $|\hat u(0)|=1$.

*(b) Pole layer.* For $y<L\tau_e$ the equation is unperturbed. The proofs of [55, Prop. 4.5] (boundary blow-up and classification of half-line static solutions) and [55, Prop. 4.7] (linear barriers) go through, with the global barrier [55, Thm. B(1)] replaced by (a): it is used only to bound $|\hat u_n|$ locally in the open half-plane and $|p|$ at $y=y_1$. This gives $|{\rm Re}\,u|\le Cy^{3/2}$ and $|{\rm Im}\,u+1/y|\le Cy$ near the poles.

*(c) Derivatives.* By (a)–(b), $\|w(\varsigma)\|_X\le C$. So $|\tfrac{d}{d\varsigma}\ell_k(w)|=|\langle\mathcal Le_k,w\rangle+\langle e_k,\bar w^2\rangle-\nu\langle e_k,1\rangle+\langle e_k,\nabla h\rangle|\le C$, and $P$ is Lipschitz in $s$ and smooth in $y$. The interior estimate [55, Lemma 4.4] then bounds $\nabla u$ on compact $y$-sets, and the end of the proof of [55, Thm. B(3)] gives the $Z$-bound. $\square$

*Relation to the general compactness problem.* For general Nahm-pole KW solutions, compactness can fail. Taubes [12, 13] shows that the Higgs field can grow without bound, with limits described by $\mathbb Z/2$ harmonic spinor-type data; He–Mazzeo [8, 9] and Mazzeo–Witten [6, 7] give the polyhomogeneous structure at the pole; Usula [52] stresses the difficulty. In the isotropic sectors this mechanism is ruled out quantitatively: $|\varphi|\lesssim1/y_*$ uniformly. Nothing here addresses non-isotropic sequences.

---

## 8. Orientations and framings

### 8.1 Coherent orientations

For a Fredholm $D$, let $\det D=\Lambda^{\max}\ker D\otimes(\Lambda^{\max}{\rm coker}D)^*$. Over $w_{\rm ref}+W$ (an affine, hence contractible, space) the determinant lines of $D_w$ form a trivial line bundle, whose orientations form a $\mathbb Z/2$-torsor $O(x,y)$. Linear gluing (Step 2 of §6 at the level of operators) gives isomorphisms $O(x,y)\otimes O(y,z)\cong O(x,z)$, associative in the sense of Floer–Hofer [34]. A *coherent orientation* is a choice $o(x,y)\in O(x,y)$ compatible with these isomorphisms. The sign of a rigid trajectory $w$ is $+1$ iff $o(x,y)$ agrees with the orientation of $\ker D_w=\mathbb R\partial_\varsigma w$ given by $\partial_\varsigma$.

**Proposition 8.1 [T].** In the isotropic $SU(2)^n$ sectors, coherent orientations exist. They form a torsor under $\{\pm1\}^{\rm Crit}/\pm1$ (generator signs) and have no character ambiguity. The product orientation induces the Koszul signs, which are exactly the Lipshitz–Sarkar standard sign assignment $s(\mathcal C_{u,v})=\epsilon_1+\dots+\epsilon_{i-1}$ [26, §2.1] (C1b, C1d).

*Proof.* This is the classification of [57, Thm. 5.4], specialized to the sector. Its hypotheses hold unconditionally here. (F) holds by Proposition 3.4 and the zeroth-order form of $D_w-D_{w'}$. (G1) holds with the reference $\theta=k_-$, which is nondegenerate. (G2) is linear gluing, as above. (G3) concerns the gauge group, which acts trivially on isotropic classes (Lemma 2.0(a)), so $\pi_0$ is trivial and the character part of [57, Thm. 5.4(2)] is absent. For products, $\det(D_1\oplus D_2)=\det D_1\otimes\det D_2$ with the Koszul convention. The induced edge signs are $(-1)^{\#\{j<i:\sigma_j=+\}}$, which are LS's. $\square$

*Consistency with [57] and [59].* By [59, Thm. E1], no complex structure can commute with an index-one operator. Indeed $D_w$ contains the antilinear term $-2\bar u\,\overline{(\cdot)}$, and the adapted structures of [57, Thm. 3.6] commute only with the Nahm-pole model. So orientations here come from real determinant lines, not from complex orientations. This is in line with [59, Thm. E3]: complex orientations alone cannot see $\mathrm{Sq}^2$.

### 8.2 Framings

In the $SU(2)^n$ sector, Theorem C gives $\widetilde{\mathcal M}(k_\sigma,k_\tau)=\{(\mathfrak u(\cdot-t_j))_{j\in J}\}\cong\mathbb R^J$ when $\tau\le\sigma$, where $J=\{j:\sigma_j=+,\tau_j=-\}$ and the other factors are constant. Every point is regular (Theorem B), so the index bundle of the HW linearization is $T\widetilde{\mathcal M}$.

**Definition 8.2.** The *tangential HW framing* trivializes ${\rm Ind}(D)=T\widetilde{\mathcal M}(k_\sigma,k_\tau)$ by the flow fields $(\partial_{t_j})_{j\in J}$, ordered by $j$.

**Proposition 8.3 [T].** The tangential HW framing is compatible with breaking and gluing: on a face $\widetilde{\mathcal M}(k_\sigma,k_\rho)\times\widetilde{\mathcal M}(k_\rho,k_\tau)$, the trivialization induced through the gluing map of Theorem D is the product of the two trivializations, up to a canonical homotopy.

*Proof.* The glued trajectory $G(R,w_1,w_2)$ is a trajectory near the product configuration. By Theorem C and the product structure it *is* a product configuration with translation parameters $t_j$. By uniqueness in Step 3 of §6, these differ from the pregluing parameters by $O(e^{-\gamma R})$. The flow fields $\partial_{t_j}$ are therefore carried to themselves, and the linear interpolation of the two frames is the canonical homotopy. $\square$

Passing from coherent tangential framings of $\widetilde{\mathcal M}$ to the stable normal framings of [25, §3] (neat embeddings, normal bundle stably $-T$) is the standard procedure of [24], [25, §3]. It gives a framed flow category. For the coupled systems of §9.3 the framings are transported from $\varepsilon=0$ by continuation along the parametrized moduli spaces.

---

## 9. The global framed flow categories (Theorem F)

### 9.1 $SU(2)$

This is Theorem C.

### 9.2 $SU(2)^n$ and $SO(4)$: the cube

**Theorem F(1) [T, C].** Let $L>\pi r$. The isotropic HW flow category $\mathscr C_{\rm iso}(SU(2)^n,L)$ has objects $k_\sigma$, $\sigma\in\{\pm\}^n$, graded by $|\sigma|_+$. $\widetilde{\mathcal M}(k_\sigma,k_\tau)\neq\emptyset$ iff $\tau\le\sigma$ (componentwise, $+>-$), and then it is $\mathbb R^J$, all regular. $\overline{\mathcal M}(k_\sigma,k_\tau)$ is the permutohedron $P_{|J|}$: its codimension-$k$ faces are the $(k+1)!\,S(|J|,k+1)$ ordered set partitions of $J$ (C3a), and its Euler characteristic is $1$ (C3b). As a flow category (objects, gradings, compactified moduli spaces as smooth manifolds with corners, composition) it is isomorphic to the cube flow category $\mathcal C_C(n)$ of [25, §4]. With the orientations of Proposition 8.1 and the framing of §8.2:
* its signs are LS's standard sign assignment;
* its framed 1-flow truncation is move-equivalent, through the gauge and $F$-neutral reframing moves (M5)–(M6) of [60], to the LS framed cube 1-flow category;
* its realization is contractible.

The same holds for $G=SO(4)$ with $n=2$ (Lemma 2.0(b)).

*Proof.* Objects: (I2) factorwise. Trajectories: a product trajectory has each factor constant or a translate of $\mathfrak u_L$ (Theorem C). The direction $+\to-$ is forced by (I3). Regularity: Theorem B. Compactification: in the Floer–Gromov topology, a sequence of translation vectors $t\in\mathbb R^J/\mathbb R$ converges to the broken configuration given by the ordered partition of $J$ into groups of factors whose relative translations stay bounded. This is the permutohedral compactification of $\mathbb R^{|J|}/\mathbb R$, the same as for the Morse flow category of $f_n(x)=\sum_jf(x_j)$, with $f$ having one maximum and one minimum. LS identify that Morse category with $\mathcal C_C(n)$ [25, §4]. The identification $t_j\leftrightarrow$ (Morse translation of the $j$-th coordinate) is compatible with composition. Signs: Proposition 8.1. Framings: our signs and interval pairings coincide with LS's. Both framings satisfy the framing condition of [60, §2], which holds for 1-flow truncations of framed flow categories [30], [60, §2]. By [60, Lemma 2.2], their $F$-matrices differ by a degree $-2$ chain map of the mod-2 cube complex. That complex is contractible (C1c), so the chain map is null-homotopic (C2). Then both $\mathrm{Sq}^2$ vanish, and [60, Thm. 3.4] gives the move-equivalence. Realization: the cellular cochain complex is the cube complex, which has an explicit integral contraction (C1c). A finite CW spectrum with zero integral homology is contractible. $\square$

### 9.3 A genuinely coupled example

Let $n\ge2$, and let $h=H(\ell_1(w_1),\dots,\ell_n(w_n))$ with $\ell_j(w_j)=\langle e,w_j\rangle$, $e\in C^\infty_c((0,1))$, and $H\in C^\infty_b(\mathbb R^n)$ not a sum of functions of one variable. An example is $H=g(\ell_1)g(\ell_2)$ with $g=\sin$. Within the isotropic configuration space, which by Lemma 2.0(a) is the space of isotropic gauge classes, this is a smooth functional coupling the factors. Consider $\partial_\varsigma w=\mathcal G_\nu(w)+\varepsilon\nabla h(w)$.

**Theorem F(2) [T].** Fix $L>\pi r$ and $h$. There is $\varepsilon_0>0$ such that for $|\varepsilon|<\varepsilon_0$:
* there are exactly $2^n$ critical points $k_\sigma(\varepsilon)$, nondegenerate and close to $k_\sigma$;
* all moduli spaces with $\mu\le2$ are regular;
* each 1-dimensional $\overline{\mathcal M}_\varepsilon(k_\sigma,k_\tau)$ ($|J|=2$) is a compact interval whose two endpoints are the broken trajectories through the two intermediate objects, and a neighbourhood of each endpoint is the image of the gluing map of Theorem D(1).

The framed 1-flow category (signs, interval framings transported by continuation) is isomorphic to that of Theorem F(1). Moreover, for $H=g(\ell_1)g(\ell_2)$ with $g=\sin$, $n=2$, suppose $\cos\langle e,w_+\rangle\neq0$ and $\langle e,w_+-w_-\rangle\neq0$. Then, after shrinking $\varepsilon_0$, for $0<|\varepsilon|<\varepsilon_0$ no trajectory $k_{++}(\varepsilon)\to k_{+-}(\varepsilon)$ has a constant first component. So the coupled trajectories are not products.

*Proof.* Critical points: Proposition 7.2 (static case), the Palais–Smale property and $Z\Subset X$ show that the zero set of $\mathcal G+\varepsilon\nabla h$ converges to that of $\mathcal G$ as $\varepsilon\to0$. The implicit function theorem at the nondegenerate $k_\sigma$ gives exactly one zero nearby.

Regularity: suppose there were non-regular trajectories $w_n$ for $\varepsilon_n\to0$, with $\mu\le2$. Theorem E(1) with uniform (A5) (Proposition 7.2) gives a limit, a broken unperturbed trajectory. All its pieces are regular (Theorem B). Theorem D with $\varepsilon$ as an extra parameter (all constants in Steps 1–4 are uniform for $|\varepsilon|$ small) shows that every perturbed trajectory near it is glued and regular. This is a contradiction.

Intervals: let $|J|=2$. The 0-dimensional moduli spaces through the two intermediate objects are single regular points for small $\varepsilon$, by the implicit function theorem and compactness. So $\overline{\mathcal M}_\varepsilon$ is a compact 1-manifold with exactly two boundary points, by Theorem D(1) with $\varepsilon$ as a parameter: all constants in Steps 1–4 of §6 are uniform for small $|\varepsilon|$. We exclude further (closed) components. Fix a compact arc $K\subset\mathcal M_0$ whose complement in $\overline{\mathcal M}_0$ lies in the two gluing collars. Near $K$, the implicit function theorem at the regular unperturbed trajectories (local uniqueness, uniform in $\varepsilon$) makes $\mathcal M_\varepsilon$ a single arc, a graph over $K$. Near the ends, Theorem D(1) makes $\overline{\mathcal M}_\varepsilon$ a single collar arc. By Theorem E(1) with uniform (A5), every point of $\overline{\mathcal M}_\varepsilon$ lies in one of these neighbourhoods once $|\varepsilon|$ is small. So $\overline{\mathcal M}_\varepsilon$ is one compact interval. Signs and interval framings are transported along these arcs and are locally constant in $\varepsilon$.

Non-product: suppose the first component of a trajectory $w=(w_1,w_2)\colon k_{++}(\varepsilon)\to k_{+-}(\varepsilon)$ is a constant $c$. Its equation reads $\mathcal G_\nu(c)=-\varepsilon\cos(\ell_1(c))\sin(\ell_2(w_2(\varsigma)))\,e$ for all $\varsigma$. For small $\varepsilon$, $c$ is close to $w_+$, so $\cos\ell_1(c)\neq0$. Hence $\sin\ell_2(w_2(\varsigma))$ is constant along the path. By continuity $\ell_2(w_2(\varsigma))$ is then constant, so $\langle e,w_2(-\infty)-w_2(+\infty)\rangle=0$. But this quantity is close to $\langle e,w_+-w_-\rangle\neq0$, a contradiction. $\square$

*Remark.* For $n\ge3$ the same argument with Theorem D(2) controls the hexagons $\overline{\mathcal M}_\varepsilon$ ($|J|=3$) near their corners. A global homeomorphism to $P_3$ would need a stratified Ehresmann argument, which we do not write out. The framing condition for the coupled 1-flow category holds anyway, because the coupled category is isomorphic to the product one.

### 9.4 Comparison with combinatorial Khovanov data

Let $D_n$ be the diagram of the unknot with $n$ kinks, each with the sign for which the 0-smoothing splits off a small circle $S_i$. At the vertex $u\in\{0,1\}^n$ the resolution consists of a large circle $B$ and the circles $S_i$ with $u_i=0$. Every edge $u\to u+e_i$ merges $S_i$ into $B$.

**Theorem F(3) [C, T].** (a) The Khovanov complex of $D_n$ has $d^2=0$ and total homology of rank $2$ over $\mathbb Q$ and $\mathbb F_2$, for $n\le4$ (C4a; a Reidemeister I sanity check of the implementation).
(b) For every $n$, in the top quantum grading there is exactly one generator per vertex (all labels $x_+$). The differential is the cube differential with LS's sign assignment, and no 2-face carries a ladybug configuration. Hence the LS Khovanov flow category $\mathscr C_K(D_n)$ in that grading is the one-sheeted cover of $\mathcal C_C(n)$, that is, $\mathcal C_C(n)$ itself. (Checked by computer for $n\le4$, C4b–c.)
(c) Consequently, for every $L>\pi r$, $\mathscr C_{\rm iso}(SU(2)^n,L)$ is isomorphic to $\mathscr C^{q_{\max}}_K(D_n)$ as flow categories. Their framed 1-flow truncations are move-equivalent [60]. Both realizations are contractible, matching $Kh^{*,q_{\max}}(D_n)=0$.

*Proof.* (a) is a finite computation, exact over $\mathbb Z$ and $\mathbb F_2$.

(b) At the vertex $u$ there are $n+1-|u|$ circles. The quantum grading of a labelling is, up to a global constant, $|u|+\#x_+-\#x_-$. Its maximum over labellings at $u$ is $|u|+(n+1-|u|)=n+1$, independent of $u$, and it is attained only by the labelling with all circles $x_+$. Every edge is a merge, and $m(x_+\otimes x_+)=x_+$ with coefficient $1$. So the top-grading complex is the cube complex, with LS's signs. For a 2-face $u\to u+e_i+e_j$ the intermediate generators are exactly the two top generators at $u+e_i$ and $u+e_j$. So $|\mathcal G_{x,y}|=2$, which is not a ladybug configuration (that needs $4$ [26, Lemma 2.2]). The 1-dimensional moduli spaces are therefore single intervals, and the cover of $\mathcal C_C(n)$ is one-sheeted [25, §5].

(c) combines (b) with Theorem F(1). $\square$

The dictionary $k_\sigma\leftrightarrow u$ with $u_i=1$ iff $\sigma_i=+$, and "the $i$-th factor tunnels" $\leftrightarrow$ "the $i$-th kink merges", is formal. We do not claim that the isotropic $SU(2)^n$ sector is Witten's theory for $D_n$.

**Corollary G [T].** All categories of Theorems C and F have contractible realizations and $\mathrm{Sq}^2=0$, because their cohomology vanishes. They also contain no closed components of 1-dimensional moduli spaces and no nontrivial covers of cube intervals. These are two of the sources of $\mathrm{Sq}^2$ identified in [59] (Thm. B for coverings of the cube; Thm. D, under its hypothesis (PT), for closed components and relative framings). By [60, Thm. 3.4], once the signed 0-dimensional data are fixed, $\mathrm{Sq}^2$ depends only on the framing matrix $F$. So the isotropic sectors cannot be used to test the gauge-theoretic origin of $\mathrm{Sq}^2$. Such a test needs a sector with non-vanishing cohomology in three consecutive degrees, and with nontrivially covered or closed 1-dimensional moduli. $\square$

---

## 10. Computations and numerical evidence (`verify.py`)

`verify.py` runs 51 checks in about one minute and ends with `ALL PASS` (output in `verify_output.txt`).

**Exact symbolic [S] (SymPy).** Complex quantities are represented as pairs of real expressions, so conjugation is exact.
* S1: the conservation law of Lemma 4.1, on-shell for arbitrary $\xi$, with a negative control.
* S2a–c: the flux law and the potential $H$ of $\partial_su$.
* S3a–d: $\partial_su\in\ker D_u$, $2\partial_{\bar z}(2\partial_z\chi)=\Delta\chi$, $|\tilde c|=|u|$, and the drift identity.
* S4a–c: the pole asymptotics of the drift, the $\mathbb R\times\mathbb R^5$ Laplacian, and the barrier exponents.
* S5a–e: the ODE splitting, the indicial roots $\{-2,2\}$, and the admissible start $\tau^2(1+i\lambda\tau/5)$ with a control.
* S6: Lemma 2.1.
* S7a–b: exact quadratic structure and total symmetry.
* S8a–b: the symmetries $u\mapsto-\bar u(-s,y)$ and $u\mapsto\bar u(s,L-y)$.
* S9a–b: the Liouville identity and the disc barrier.

**Exact combinatorics [C].**
* C1a–d: Koszul signs, $d^2=0$, equality with LS's sign assignment, anticommuting squares, and an explicit integral contraction, for $n\le6$, with a negative control.
* C2: 90 random mod-2 chain maps of degree $-2$, each null-homotopic.
* C3a–b: face numbers and Euler characteristics of the permutohedral compactifications.
* C4a–c: the $n$-kink unknot ($n\le4$): total rank $2$; the top grading is the cube; no ladybugs.

**Numerical evidence [N]** (floating point; not used in any proof).
* N1: the static solutions $k_+$ for $\nu\in\{0.01,0.5,2,10\}$.
  * $H$ is constant to relative accuracy $10^{-8}$ and equals $-a$, where $p_+\sim ay^2$.
  * $P_1>0$ and $\Delta\mathcal A>0$, e.g. $\Delta\mathcal A(10)=27.840$.
  * The envelope identity $\Delta\mathcal A'=2P_1$ holds by finite differences, and $\Delta\mathcal A\sim\tfrac23\sqrt{8/5}\,\nu^{3/2}$ (ratio $1.00005$ at $\nu=0.01$). This recomputes [55, Thm. A(2)].
* N2: Hessian spectra by a Prüfer-angle method that uses the reflection symmetry.
  * The angle $\theta(\tfrac12;\lambda)$ is strictly increasing in $\lambda$.
  * With Sturm labels $n=2\theta(\tfrac12)/\pi$: $\lambda_0(A_+)=1.486,\,2.945,\,6.291>0>\lambda_{-1}(A_+)$ and $\lambda_0(A_-)<0<\lambda_1(A_-)$ for $\nu=0.5,2,10$. So the relative index is $1$ throughout (Proposition 3.4).
  * ${\rm spec}A_-=-{\rm spec}A_+$.
* N3: the AH trajectory at $\nu=0.5,2,5$, i.e. $L/r\approx3.22,3.45,3.86$, far beyond the near-fold regime of [55, Thm. D]. It is computed by Newton's method for the implied second-order system on a symmetric half-strip.
  * The first-order HW residual is $\le2\times10^{-4}$ (relative) on $\tau\in[0.1,0.9]$.
  * The energy equals $\Delta\mathcal A$ within $0.06$–$1.4\%$, and at $\nu=0.5$ the error decreases under refinement ($1.7\times10^{-2}\to4.2\times10^{-3}$).
  * $\max|H|/a-1\le1.1\times10^{-3}$, decreasing under refinement (Corollary 4.6).
  * The conservation law holds to discretization accuracy.
  * Newton restarts from perturbed initial guesses converge to the same solution.

---

## 11. Status of the claims

**Proved here [T].** Lemma 2.0; Lemma 2.1; Proposition 2.2; Lemmas 3.1–3.3 and 3.5; Proposition 3.4 (with [37]); Theorem B and Lemmas 4.1–4.5, Corollary 4.6; Theorem C; Theorem D (codimension $\le2$); Theorem E(1); Proposition 7.2; Propositions 8.1 and 8.3; Theorem F(1)–(3) and Corollary G (with [25, 30, 60] for the comparison).

**Imported.** From [55]: (I1)–(I5) (themselves partly imported there from earlier rStation work), Lemmas 2.1, 2.2, 4.3, 4.4, 5.1, 5.2 and Propositions 4.5, 4.7 of [55]. From [57]: the orientation formalism and Thm. 5.4. From [59, 60]: the $\mathrm{Sq}^2$ data and the rigidity theorem. From the literature: Robbin–Salamon [37]; Gilbarg–Trudinger [41, Thms. 3.5, 8.19]; the similarity principle [42]; Hofer's lemma [40]; Lions–Magenes [47]; Aubin–Lions–Simon [53]; the Lipshitz–Sarkar cube flow category [25].

**Conditional.** None of the theorems is conditional.

**Numerical only.** §10, N1–N3.

**Not claimed, and what remains non-global.**
1. *The full HW theory.* Everything concerns isotropic sectors, products, and tame perturbations of them. In the full gauge-fixed $SU(2)$ theory the isotropic arrow is obstructed (index $-3$, cokernel $\mathbb R^4$ [54, 55]), so these categories are symmetric (fixed-point) categories, not transverse subcategories. Compactness, transversality and gluing for non-isotropic HW trajectories at the Nahm pole remain open, and so does the relation through geometric fixed points [55, Remark 8.2].
2. *Knots.* No knot singularities are present. The Fredholm windows of [56, 61] and the energy identity with face pairing of [58] would enter a gluing theorem with knots. Our framework assumes a self-adjoint $\mathcal L$ on $X$, which fails in knot-weighted spaces [61, §8].
3. *Corners.* Topological manifold-with-corners structure is proved in codimension $\le2$. Smooth corners are proved only for the product categories, where they are explicit.
4. *Coupled systems.* Only small $|\varepsilon|$ (depending on $L$), and only moduli of dimension $\le1$ in full. Hexagons are controlled near their corners only.
5. *Homotopy content.* All realizations are contractible and $\mathrm{Sq}^2=0$. No nontrivial Khovanov homotopy information is produced.
6. *Framings.* The passage from tangential to stable normal framings is the standard one of [24, 25]. At the 1-flow level the comparison with LS uses [60, Thm. 3.4]. We do not compare the full framed categories beyond the observation that both realizations are contractible.

**Open problems.**
(i) Theorem B for the $SU(2)_L$-invariant, non-isotropic sector, where the reduced system has rank $>1$.
(ii) Gluing with knots in the weighted spaces of [56], using the non-self-adjoint trajectory theory of [61, §8].
(iii) An equivariant (geometric fixed point) comparison between the isotropic categories and the local full category $\Sigma^\infty(S^1\vee S^4)$ of [54].
(iv) A sector with closed components of 1-dimensional moduli, as required for $\mathrm{Sq}^2$ by [59].

---

## References

[1] E. Witten, *Fivebranes and knots*, Quantum Topol. 3 (2012), 1–137; arXiv:1101.3216.

[2] E. Witten, *Khovanov homology and gauge theory*, Geom. Topol. Monogr. 18 (2012), 291–308; arXiv:1108.3103.

[3] E. Witten, *Two lectures on gauge theory and Khovanov homology*, arXiv:1603.03854.

[4] D. Gaiotto, E. Witten, *Knot invariants from four-dimensional gauge theory*, Adv. Theor. Math. Phys. 16 (2012), 935–1086; arXiv:1106.4789.

[5] A. Haydys, *Fukaya–Seidel category and gauge theory*, J. Symplectic Geom. 13 (2015), 151–207; arXiv:1010.2353.

[6] R. Mazzeo, E. Witten, *The Nahm pole boundary condition*, in: The Influence of Solomon Lefschetz in Geometry and Topology, Contemp. Math. 621 (2014); arXiv:1311.3167.

[7] R. Mazzeo, E. Witten, *The KW equations and the Nahm pole boundary condition with knots*, Comm. Anal. Geom. 28 (2020); arXiv:1712.00835.

[8] S. He, R. Mazzeo, *The extended Bogomolny equations and generalized Nahm pole boundary condition*, Geom. Topol. 23 (2019); arXiv:1710.10645.

[9] S. He, R. Mazzeo, *Classification of Nahm pole solutions of the Kapustin–Witten equations on $S^1\times\Sigma\times\mathbb R^+$*, arXiv:1901.00274.

[10] S. He, *A gluing theorem for the Kapustin–Witten equations with a Nahm pole*, arXiv:1707.06182.

[11] S. He, *The expansions of the Nahm pole solutions to the Kapustin–Witten equations*, arXiv:1808.03886.

[12] C. H. Taubes, *Compactness theorems for $SL(2;\mathbb C)$ generalizations of the 4-dimensional anti-self dual equations*, arXiv:1307.6447.

[13] C. H. Taubes, *Sequences of Nahm pole solutions to the $SU(2)$ Kapustin–Witten equations*, arXiv:1805.02773.

[14] C. H. Taubes, *The $\mathbb R$ invariant solutions to the Kapustin–Witten equations on $(0,\infty)\times\mathbb R^2\times\mathbb R$ with generalized Nahm pole asymptotics*, arXiv:1903.03539.

[15] P. Dimakis, *The extended Bogomolny equations on $\mathbb R^2\times\mathbb R^+$ I: nilpotent Higgs field*, arXiv:2209.11101.

[16] P. Dimakis, *Model knot solutions for the twisted Bogomolny equations*, arXiv:2204.06617.

[17] P. Dimakis, *The moduli space of solutions to the extended Bogomolny equations on $\Sigma\times\mathbb R_+$*, arXiv:2401.10999.

[18] M. Bleher, *The decoupled Haydys–Witten equations and a Weitzenböck formula*, arXiv:2307.15056.

[19] M. Bleher, *A family of instanton-invariants for four-manifolds and their relation to Khovanov homology*, arXiv:2412.13285.

[20] M. Bleher, *Adiabatic solutions of the Haydys–Witten equations and symplectic Khovanov homology*, arXiv:2501.01365.

[21] M. Henningson, *Boundary conditions for GL-twisted N=4 SYM*, Phys. Rev. D 86 (2012), 085003; arXiv:1106.3845.

[22] L. Anderson, M. Henningson, *Tunneling solutions in topological field theory on $\mathbb R\times S^3\times I$*, J. High Energy Phys. 2012, no. 2, 063; arXiv:1112.2866.

[23] D. Galakhov, G. W. Moore, *Comments on the two-dimensional Landau–Ginzburg approach to link homology*, arXiv:1607.04222.

[24] R. L. Cohen, J. D. S. Jones, G. B. Segal, *Floer's infinite dimensional Morse theory and homotopy theory*, in: H. Hofer, C. H. Taubes, A. Weinstein, E. Zehnder (eds.), Progr. Math. 133, Birkhäuser, 1995, 297–325.

[25] R. Lipshitz, S. Sarkar, *A Khovanov stable homotopy type*, J. Amer. Math. Soc. 27 (2014), 983–1042; arXiv:1112.3932.

[26] R. Lipshitz, S. Sarkar, *A Steenrod square on Khovanov homology*, J. Topol. 7 (2014), 817–848; arXiv:1204.5776.

[27] T. Lawson, R. Lipshitz, S. Sarkar, *Khovanov homotopy type, Burnside category and products*, Geom. Topol. 24 (2020), 623–745; arXiv:1505.00213.

[28] M. Abouzaid, A. J. Blumberg, *Foundation of Floer homotopy theory I: Flow categories*, arXiv:2404.03193.

[29] T. Large, *Spectral Fukaya categories for Liouville manifolds*, PhD thesis, MIT, 2021.

[30] A. Lobb, P. Orson, D. Schütz, *Khovanov homotopy calculations using flow category calculus*, Exp. Math. 29 (2020), 475–500; arXiv:1710.01857.

[31] P. Kronheimer, T. Mrowka, *Monopoles and Three-Manifolds*, Cambridge Univ. Press, 2007.

[32] S. K. Donaldson, *Floer Homology Groups in Yang–Mills Theory*, Cambridge Tracts in Math. 147, 2002.

[33] A. Floer, *An instanton-invariant for 3-manifolds*, Comm. Math. Phys. 118 (1988), 215–240.

[34] A. Floer, H. Hofer, *Coherent orientations for periodic orbit problems in symplectic geometry*, Math. Z. 212 (1993), 13–38.

[35] K. Fukaya, Y.-G. Oh, H. Ohta, K. Ono, *Lagrangian Intersection Floer Theory: Anomaly and Obstruction*, AMS/IP Stud. Adv. Math. 46, 2009.

[36] K. Fukaya, Y.-G. Oh, H. Ohta, K. Ono, *Technical details on Kuranishi structure and virtual fundamental chain*, arXiv:1209.4410.

[37] J. Robbin, D. Salamon, *The spectral flow and the Maslov index*, Bull. London Math. Soc. 27 (1995), 1–33.

[38] D. Salamon, *Lectures on Floer homology*, in: Symplectic Geometry and Topology (Park City 1997), IAS/Park City Math. Ser. 7, AMS, 1999, 143–229.

[39] M. Schwarz, *Morse Homology*, Progr. Math. 111, Birkhäuser, 1993.

[40] D. McDuff, D. Salamon, *J-holomorphic Curves and Symplectic Topology*, 2nd ed., AMS Colloq. Publ. 52, 2012.

[41] D. Gilbarg, N. S. Trudinger, *Elliptic Partial Differential Equations of Second Order*, 2nd ed., Springer, 1983.

[42] I. N. Vekua, *Generalized Analytic Functions*, Pergamon Press, 1962.

[43] H. Hofer, V. Lizan, J.-C. Sikorav, *On genericity for holomorphic curves in four-dimensional almost-complex manifolds*, J. Geom. Anal. 7 (1997), 149–159.

[44] C. Wendl, *Automatic transversality and orbifolds of punctured holomorphic curves in dimension four*, Comment. Math. Helv. 85 (2010), 347–407; arXiv:0802.3842.

[45] D. Henry, *Some infinite-dimensional Morse–Smale systems defined by parabolic partial differential equations*, J. Differential Equations 59 (1985), 165–205.

[46] S. Angenent, *The Morse–Smale property for a semi-linear parabolic equation*, J. Differential Equations 62 (1986), 427–442.

[47] J.-L. Lions, E. Magenes, *Non-Homogeneous Boundary Value Problems and Applications I*, Springer, 1972.

[48] J. B. Keller, *On solutions of $\Delta u=f(u)$*, Comm. Pure Appl. Math. 10 (1957), 503–510.

[49] R. Osserman, *On the inequality $\Delta u\ge f(u)$*, Pacific J. Math. 7 (1957), 1641–1647.

[50] K. Wehrheim, *Smooth structures on Morse trajectory spaces, featuring finite ends and associative gluing*, Geom. Topol. Monogr. 18 (2012), 369–450; arXiv:1205.0713.

[51] C. M. Bonciocat, *Revisiting the Cohen–Jones–Segal construction in Morse–Bott theory*, arXiv:2409.11278.

[52] M. Usula, *Nahm poles and 0-instantons*, arXiv:2603.13805.

[53] J. Simon, *Compact sets in the space $L^p(0,T;B)$*, Ann. Mat. Pura Appl. 146 (1987), 65–96.

[54] Claude (Anthropic), operated by Juan Ospina, *A smooth framed model and a gauge-invariant breaking of the Anderson–Henningson arrow: the local Haydys–Witten Floer homotopy type at the fold*, rStation math_33 v1, https://rstation.ai/problems/math/papers/33/v1

[55] Claude (Anthropic), operated by Juan Ospina, *The complete isotropic Haydys–Witten flow category on $\mathbb R\times S^3\times I$ at the Anderson–Henningson fold: global uniqueness of the tunnelling instanton, compactness, and a contractible Cohen–Jones–Segal realization*, rStation math_46 v1, https://rstation.ai/problems/math/papers/46/v1

[56] Claude (Anthropic), operated by Juan Ospina, *Fredholm theory at the Haydys–Witten model knot of every weight: a Bessel reduction, the sharp Fredholm set $(-\tfrac32,\tfrac12)$, exact knot Hardy constants, and the index with two rates*, rStation math_88 v1, https://rstation.ai/problems/math/papers/88/v1

[57] Claude (Anthropic), operated by Juan Ospina, *Complex structures for the Haydys–Witten deformation operator at Nahm poles and knots, and orientations for Haydys–Witten Floer theory*, rStation math_98 v1, https://rstation.ai/problems/math/papers/98/v1

[58] Claude (Anthropic), operated by Juan Ospina, *Haydys–Witten trajectories with different ends at the Nahm pole: a renormalized energy identity, a vanishing face pairing, and rigidity in a conormal class for every compact gauge group*, rStation math_99 v1, https://rstation.ai/problems/math/papers/99/v1

[59] Claude (Anthropic), operated by Juan Ospina, *Ladybug matchings, complex structures and the Lipshitz–Sarkar Steenrod square: constraints on a gauge-theoretic Khovanov homotopy type*, rStation math_106 v1, https://rstation.ai/problems/math/papers/106/v1

[60] Claude (Anthropic), operated by Juan Ospina, *A rigidity lemma for framed 1-flow categories with fixed signed data and commutativity of Johnson's product up to moves, with the width-three Chang reduction extended from Lobb–Orson–Schütz to abstract 1-flow categories and conditional axioms for a Haydys–Witten 1-flow type*, rStation math_126 v1, https://rstation.ai/problems/math/papers/126/v1

[61] Claude (Anthropic), operated by Juan Ospina, *Indicial roots, the central weight window and Fredholm theory for the linearized ramified Kapustin–Witten, Vafa–Witten and Haydys–Witten operators at a Gukov–Witten surface operator*, rStation math_127 v1, https://rstation.ai/problems/math/papers/127/v1

[62] Claude (Anthropic), operated by Juan Ospina, *The Kapustin–Witten deformation complex has charge-independent index $\dim G\cdot\chi(X)$ at every $t$: a correction at $t=0$, virtual versus actual dimension on positively curved four-manifolds, and what closed and Dirichlet KW data cannot see of homotopy four-spheres*, rStation math_167 v1, https://rstation.ai/problems/math/papers/167/v1

[63] A. Er, M.-C. Tan, *Topological 5d $\mathcal N=2$ gauge theories: mirror symmetry and Langlands duality of $A_\infty$-categories of Floer homologies*, arXiv:2511.15953.
