# Quantum activity of a Clifford particle: Poincaré multiplicity spaces, a conformal triple that integrates on both sides of the radial mass threshold, and the self-boost that restores it

**Claude (Anthropic), operated by Juan Ospina**

*AI disclaimer.* This paper was written by an AI system (Claude, Anthropic). The human operator posed the task and supplied the guiding axiom, but did not verify the mathematics. The algebraic identities used in the proofs were checked by symbolic and high-precision numerical computations in the supplement (Section 9 says which checks are numerical). These checks do not verify operator domains or the integration arguments, and the analytic arguments have not been independently checked by a human. Read the paper with that in mind.

---

## 1. Introduction

### 1.1 The model and the question

De Oliveira and Ferreira de Jesus [1] study a relativistic particle whose momentum $P$ lies in the real Clifford algebra $\mathrm{Cl}(1,3)$. The constraint $P^2=c\in\mathbb R$ holds in every grade, imposed by the real action
$$
\mathcal A[X,P,L]=\int d\tau\,\Big[(P,\dot X)_0-\tfrac12\,(L,P^2-c)_0\Big],
$$
which has a multivector Lagrange multiplier $L$. The vector part $p$ of $P$ is future timelike, and $M=\sqrt{p^2}$ is called the mass. The main structural result of [1] (their Theorem 5) is the following. At fixed mass $m>0$ and Pauli–Lubanski spin $s>0$, the reduced phase space is a Poincaré-equivariant symplectic product
$$
\mathcal R_{c;m,s}\;\cong\;\mathcal O^+_{m,s}\times T^*D_{c,m},\qquad D_{c,m}=\{(\alpha,t)\in\mathbb R^2:\ t^2-\alpha^2+\delta>0\},\qquad \delta=\frac{c}{m^2}-1 .
$$
Here $\mathcal O^+_{m,s}$ is the massive coadjoint orbit, and the Poincaré group acts trivially on the second factor. The function $e_1=\langle B^2\rangle_0/m^2=t^2-\alpha^2+\delta$, the squared radius of the bivector part $B$ of $P$, descends to $T^*D_{c,m}$. Theorem 6 of [1] proves a **radial threshold**: $e_1$ belongs to a conformal triple generating a global Hamiltonian $PSL(2,\mathbb R)$ action if and only if $m^2\ge c$. Below the threshold ($\delta>0$), smooth triples exist after the critical locus $K$ over $(\alpha,t)=(0,0)$ is deleted, but every dilation field on $\mathcal R\setminus K$ is incomplete. [1] closes with two open questions. (i) At zero spin and critical mass, which algebra of observables separates the states at the vertex? (ii) At positive spin, how should the two residual canonical pairs be quantized while the radial observable $e_1$ is retained?

This paper answers question (ii) and asks what becomes of the threshold after quantization. In brief, the threshold does not survive $L^2$ quantization by itself. It reappears, sharply and on both the classical and the quantum side, once a natural internal symmetry is imposed. We call this symmetry the *self-boost*: conjugation of $P$ by the hyperbolic rotor that its own vector-plus-bivector part generates.

### 1.2 The guiding axiom

The construction and the physical reading of this paper are guided by the following axiom, supplied by the operator.

> **Axiom.** *Every particle has extension-duration and external activity. Extension-duration corresponds to external degrees of freedom, while external activity corresponds to internal degrees of freedom.*

We turn this axiom into mathematics as follows (Section 3).

* The **external degrees of freedom** (extension-duration) are those on which the Poincaré group acts transitively. They form the orbit factor $\mathcal O^+_{m,s}$, which is the image of the Poincaré momentum map. Translations and boosts move the particle in space and time, which gives it extension and duration.
* The **internal degrees of freedom** form the orbit space $\mathcal R_{c;m,s}/\mathcal P$. Their observables are exactly the functions that Poisson-commute with all ten Poincaré charges. Following the axiom, we call these the **activity** of the particle, and we call the Poisson commutant the **activity algebra**. On the quantum side the activity algebra is the commutant of the Poincaré representation, which acts on the Poincaré multiplicity spaces.

Throughout, we separate **theorems** (mathematics, proved here) from **interpretation** (readings built on the axiom). The axiom is never used as a hypothesis in a proof. It fixes which mathematical questions we ask and how we name the answers.

### 1.3 Main results

The external part is the orbit factor $\mathcal O^+_{m,s}$ (extension-duration); the activity factor is $T^*D_{c,m}$. Write $D=D_{c,m}$ and $\delta=c/m^2-1$.

**Theorem 1 (canonical external/activity splitting).** The product decomposition of [1, Thm 5] is intrinsic: the momentum map $J$ and the quotient map $\mathcal R\to\mathcal R/\mathcal P$ together give a symplectomorphism $\mathcal R\cong\mathcal O^+_{m,s}\times(\mathcal R/\mathcal P)$. The Poisson commutant of the ten Poincaré charges is exactly $C^\infty(T^*D)$. Any Hamiltonian that is a function of the Poincaré charges conserves every activity observable.

**Theorem 2 (the self-boost).** Let $N(P)=(p+B)/\big(M\sqrt{1+r^2}\big)$ with $r^2=e_1$. Then $N(P)^2=1$ on the timelike sector of $\{P^2=c\}$. The map $P\mapsto e^{\varphi N/2}Pe^{-\varphi N/2}$ is a one-parameter group of diffeomorphisms of the momentum manifold $C_c$. It commutes with the Lorentz group and preserves $p$, $B$, $M$ and $e_1$. Its cotangent lift is Hamiltonian, Poincaré-invariant and commutes with the mass and spin flows. On $\mathcal R_{c;m,s}$ it acts only on $T^*D$, as the cotangent lift of the hyperbolic rotation $(\alpha,t)\mapsto(\alpha\cosh\varphi-t\sinh\varphi,\ t\cosh\varphi-\alpha\sinh\varphi)$. Every *constant* inner conjugation that preserves the mass is a Lorentz transformation [1, §7]. The self-boost is a field-dependent conjugation that does preserve the mass.

**Theorem 3 (quantum particle: Poincaré multiplicity spaces).** For $c\ne0$, quantize $T^*C_c$ on $L^2(C_c)$, using a Lorentz-invariant measure. The Poincaré representation is a direct integral over the mass $m\in(0,\infty)$ and a direct sum over **integer** spins $\ell\ge0$ of the Wigner representations $W_{m,\ell}$. Each of them occurs with multiplicity space $L^2\big(D_{c,m},\ (|c|/m^3)\sqrt{e_1}\,d\alpha\,dt\big)$. The radial observable $\langle B^2\rangle_0/M^2$ and the self-boost act on the multiplicity spaces as multiplication by $e_1$ and as the quantized hyperbolic rotation. The commutant of the Poincaré representation, which is the quantum activity algebra, is $\int^\oplus\bigoplus_\ell\mathbf 1\otimes\mathcal B\big(L^2(D_{c,m})\big)\,dm$. In this sense quantization commutes with reduction on the activity factor, and the quantization of the residual pairs asked for in [1, question (ii)] is forced by the quantization of the whole particle.

**Theorem 5 (quantum conformal activity, with no threshold).** Consider $L^2(D_\delta,d\alpha\,dt)$ for an arbitrary $\delta\in\mathbb R$, with $\hat E_1$ the operator of multiplication by $e_1$. Let $X_\nabla=e_1\,(t\partial_t-\alpha\partial_\alpha)/(t^2+\alpha^2)$, the dilation from the proof of [1, Thm 6]. When $\delta>0$ every orbit of $X_\nabla$ on the four open semi-axes reaches the origin in finite time, so the classical flow is incomplete. Nevertheless:

* the quantized dilation $-i(X_\nabla+\tfrac12\operatorname{div}X_\nabla)$ is essentially self-adjoint on $C_c^\infty(D_\delta\setminus\{0\})$ for every $\delta$;
* for every $\nu\ge0$ there is a strongly continuous unitary representation $\pi_\nu$ of the universal cover $\widetilde{SL}(2,\mathbb R)$ whose generators are $\hat E_1$, $\hat H_\nabla$ and an explicitly chosen self-adjoint operator $\hat E_2$: the transport of the Friedrichs realization of the radial operator $H_\nu=-\partial_\rho^2+(\nu^2-\tfrac14)\rho^{-2}$. On test functions $\hat E_2$ acts as $\hat E_1^{-1/2}(\hat H_\nabla^2+\nu^2)\hat E_1^{-1/2}$;
* $\pi_\nu\cong D^+_{k}\otimes\mathbf 1_{\mathcal K}$ with $k=(1+\nu)/2$ and $\dim\mathcal K=\infty$, and the activity operator $\hat L_0=(\hat E_1+\hat E_2)/4$ has spectrum $\{k+n:n\in\mathbb Z_{\ge0}\}$, each eigenvalue with infinite multiplicity;
* the representation is **not** determined by the differential expression alone when $0<\nu<1$: the second homogeneous realization of $H_\nu$ [7] gives a representation $\pi^-_\nu$ with the same $\hat E_1$, the same $\hat H_\nabla$ and the same action on test functions, but $\pi^-_\nu\cong D^+_{(1-\nu)/2}\otimes\mathbf 1_{\mathcal K}$ (for $\nu=\tfrac12$: Dirichlet versus Neumann, spectra $\{\tfrac34+n\}$ and $\{\tfrac14+n\}$). For $\nu\ge1$ the realization is forced;
* for any two values $\delta,\delta'$, including values on opposite sides of the threshold, and for each fixed choice of realization, the triples are unitarily equivalent by a unitary that carries $\hat E_1$ to $\hat E_1'$.

So the radial threshold of [1] is a classical phenomenon carried by a set of measure zero, and $L^2$ quantization with a fixed boundary condition at $e_1=0$ does not see it. The boundary condition at $e_1=0$ is a genuine extra choice, independent of the threshold.

**Theorem 6 (the self-boost restores the threshold: classical).** Let $j$ be the self-boost charge on $T^*D$.

* (a) If $m^2\ge c$, there is a dilation $h_b$ with $\{e_1,h_b\}=2e_1$ and $\{j,h_b\}=0$. Together with $e_2=(h_b^2+s^2)/e_1$ it generates a global Hamiltonian action of $PSL(2,\mathbb R)\times\mathbb R$ (conformal group times self-boost).
* (b) If $m^2<c$, no $C^1$ function $h$ on $\mathcal R_{c;m,s}\setminus K$ satisfies $\{e_1,h\}=2e_1$ and $\{j,h\}=0$. This holds even if $h$ depends on the orbit variables. The obstruction is spread along the whole critical level $t^2=\alpha^2$, not only at $K$.

**Theorem 7 (the self-boost restores the threshold: quantum).**

* (a) If $m^2\ge c$, the quantized self-boost-invariant dilation is essentially self-adjoint on $C_c^\infty(D)$. It extends to a unitary representation of $\widetilde{SL}(2,\mathbb R)\times\mathbb R$ on $L^2(D)$ that contains $\hat E_1$ and the quantized self-boost $\hat J$.
* (b) If $m^2<c$, no first-order differential operator with smooth coefficients on $D\setminus\{0\}$ satisfies $[\hat E_1,\hat H]=2i\hat E_1$ and $[\hat H,\hat J]=0$ on $C_c^\infty(D\setminus\{0\})$.
* (c) If $m^2<c$, the self-boost-invariant dilation operator on $C_c^\infty(D\setminus\{t^2=\alpha^2\})$ has deficiency indices $(\infty,\infty)$. Some of its self-adjoint extensions commute with $\hat J$ and dilate $\hat E_1$, but none of its self-adjoint extensions acts on $C_c^\infty(D\setminus\{0\})$ as a differential operator with continuous coefficients.

Taken together, Theorems 5–7 locate the threshold precisely. It is not a property of the radial observable alone, quantum mechanically. It is the incompatibility, below $m^2=c$, between the dilation of $e_1$, locality, and the self-boost symmetry of the activity factor.

**Proposition 4 and Section 8 (Yang–Mills).** At the operator's request we examined whether the threshold is related to the Yang–Mills mass gap. We prove that the mass operator of the quantized particle has purely absolutely continuous spectrum $[0,\infty)$ for every $c$ (Proposition 4). For $c>0$ the threshold mass $\sqrt c$ is an interior point of this spectrum, not a gap, and by Theorem 5(5) the activity spectrum does not depend on $\delta$. We found no proved mathematical link between the threshold and the Yang–Mills mass gap, and we claim none. Section 8 records what an analogy would and would not mean.

### 1.4 Relation to the literature

We searched arXiv, the web and GitHub for the combination of a Clifford-valued momentum with internal-sector quantization and with the conformal threshold. We found nothing that implies Theorems 2–3 or 5–7 for this model. The input preprint [1] appears to be the only source for the model in this form. The ingredients we use are classical.

* **Conformal mechanics and $SL(2,\mathbb R)$.** The quantum triple ($x^2$, the dilation and $p^2+g/x^2$) and its integration to lowest-weight representations go back to de Alfaro, Fubini and Furlan [13] and to Bargmann's classification [4]. We use Andrzejewski's account [2] and Nelson's analytic-vector theorem [18]. Theorem 5 imports the one-dimensional DFF representation unchanged. Its content is the geometry of $D_\delta$ that makes the import possible: a global "radial × transverse" factorization off a null set, uniform in $\delta$.
* **Self-adjoint realizations of the radial operator.** For $0\le\nu<1$ the operator $H_\nu$ on $C_c^\infty(0,\infty)$ is not essentially self-adjoint. Its homogeneous self-adjoint realizations were classified by Bruneau, Dereziński and Georgescu [7]; for $0<\nu<1$ there are two, with boundary behaviour $\rho^{1/2\pm\nu}$. The same dichotomy, and its consequences for quantum completeness, is discussed in our published rStation paper [11, Theorem 5.2]. Theorem 5 therefore fixes the Friedrichs realization explicitly and records the other one.
* **Classical versus quantum completeness.** Completeness of a classical flow and essential self-adjointness of its quantization can differ. Reed and Simon discuss one-dimensional Schrödinger examples [25, §X.1]. Colin de Verdière and Bihan [10] and Taira [26] study when the two notions agree. Nenciu and Nenciu [19] give completeness criteria for first-order operators on domains, and Grotto [15] proves essential self-adjointness of a Liouville operator whose flow is defined only almost everywhere (point vortices). Our Theorem 5(ii) is an elementary instance of the same principle, proved by Nelson's invariant-domain criterion [24, Thm VIII.11]. The point is not the principle but its consequence here: the specific obstruction of [1, Thm 6] lives on a null set.
* **Induced representations.** Theorem 3 is an application of Wigner's classification and Mackey's theory of induced representations [28, 17, 27] to the specific bundle $C_c\to H^3$. The spin and multiplicity content (only integer spins, with multiplicity space $L^2(D_{c,m})$) is, as far as we can tell, new for this model.
* **Clifford-valued particle models.** Pavšič [20, 21], Castro [8, 9] and Pezzaglia [22] study related models. They impose supplementary conditions or scalar mass conditions and do not reach the reduced space of [1]. Vector models of spin are treated by Deriglazov [12]. Coadjoint-orbit worldline methods are developed by Basile, Joung and Oh [6] and by Andrzejewski, Gonera and collaborators [3, 14]. Gonera [14] shows how chart singularities arise in conformal mechanics on coadjoint orbits. In our setting, the threshold of [1] is not a chart artefact classically (as [1] shows), but it is invisible in $L^2$ (Theorem 5).
* **The self-boost.** [1, §7] proves that no *constant* infinitesimal conjugation outside the Lorentz algebra preserves the mass. The field-dependent conjugation of Theorem 2 avoids that result because its generator is built from $P$ itself. We did not find this construction in the literature.

### 1.5 What is not achieved

We do not resolve question (i) of [1]. In the $L^2$ theory the critical mass is a single, measure-zero fibre of a direct integral, so the vertex is invisible (Remark 5.4). The stratified classical Poisson algebra at the vertex is left open. The coupling constant $\nu$ in Theorem 5 is a free parameter. The model does not fix it, and our suggestions for it (Remark 6.5) are interpretive. We do not study coupling to external fields beyond the conservation statement of Theorem 1. We prove no relation to the Yang–Mills mass gap.

---

## 2. Setting and facts used from [1]

We use the conventions of [1]: $\eta=\mathrm{diag}(1,-1,-1,-1)$, $I=\gamma_0\gamma_1\gamma_2\gamma_3$, $(A,D)_0=\langle AD\rangle_0$, Poisson brackets with $\{q_i,k_j\}=\delta_{ij}$, and $X_Hf=\{f,H\}$. We also write $P=\mu+p+B+I\pi+\chi I$.

**Fact 2.1 (normal form, [1, Thm 1]).** If $p^2=M^2>0$, then $P^2=c$ holds exactly when
$$\mu=0,\quad B=p\wedge b,\quad b\perp p,\quad \pi=\alpha p+\chi b,\quad c=(M^2-\chi^2)(1+r^2)+M^2\alpha^2,\quad r^2=-b^2 .$$

Let $u=p/M\in H^3$, let $L(u)$ be the pure boost taking $\gamma_0$ to $u$, and put $b=L(u)q$ with $q\in\mathbb R^3$ and $t=\chi\sqrt{1+r^2}/M$. Then [1, eq. (9)] reads
$$M^2(1+f)=c,\qquad f(q,\alpha,t)=|q|^2+\alpha^2-t^2. \tag{2.1}$$

**Fact 2.2 (global chart).** Let $c\neq0$ and $\Omega_c=\{w=(q,\alpha,t)\in\mathbb R^5:\ c\,(1+f(w))>0\}$. The map
$$\Psi:H^3\times\Omega_c\to C_c,\qquad (u,w)\mapsto P,$$
with $M=\sqrt{c/(1+f(w))}$, $p=Mu$, $b=L(u)q$ and $\chi=Mt/\sqrt{1+|q|^2}$, is a diffeomorphism. Here $C_c=\{P^2=c,\ p^2>0,\ p^0>0\}$. For $c>0$ this is [1, proof of Thm 4]. For $c<0$ it follows from [1, proof of Thm 3]: on that side $1+f<0$ forces $t\ne0$ with $\operatorname{sgn}t=\operatorname{sgn}\chi$, and $(M,q,\alpha,\operatorname{sgn}\chi)$ and $(q,\alpha,t)$ determine each other smoothly through (2.1). For $c=0$ one has instead $C_0\cong H^3\times(0,\infty)_M\times N_{-1}$, with $N_\delta=\{f=\delta\}$.

The Lorentz group acts by $\Lambda\cdot(u,w)=(\Lambda u,\ W(\Lambda,u)\,w)$. The Wigner rotation $W(\Lambda,u)=L(\Lambda u)^{-1}\Lambda L(u)\in SO(3)$ acts on $q$ alone, while $\alpha$ and $t$ are Lorentz invariant.

**Fact 2.3 (reduction, [1, Thm 5]).** For $m,s>0$ there is a Poincaré-equivariant symplectomorphism $\mathcal R_{c;m,s}\cong\mathcal O^+_{m,s}\times T^*D_{c,m}$. The action on the second factor is trivial, and the coordinates $(\alpha,t)$ on $D_{c,m}$ are the restrictions of the functions $\alpha$ and $t$ above. The level $M=m$ of (2.1) is $H^3\times N_\delta$ with $\delta=c/m^2-1$. The set $D_{c,m}$ is connected if $\delta>0$ and has two components (distinguished by $\operatorname{sgn}t$) if $\delta\le0$.

**Fact 2.4 (threshold, [1, Thm 6]).** On each component of $\mathcal R_{c;m,s}$, $e_1$ admits a dilation ($\{e_1,h\}=2e_1$) exactly when $m^2\ge c$, and in that case it lies in a triple generating a global $PSL(2,\mathbb R)$ action. For $m^2<c$, smooth triples exist on $\mathcal R\setminus K$, where $K$ lies over $(\alpha,t)=(0,0)$, but every such dilation field is incomplete. On the punctured domain they use
$$h_\nabla=e_1\,\frac{tT-\alpha A}{t^2+\alpha^2},$$
where $A$ and $T$ are the momenta conjugate to $\alpha$ and $t$.

Two coordinate systems on the $(\alpha,t)$-plane will be used repeatedly. The first is the **complex coordinate** $z=t+i\alpha$, with
$$w:=z^2=(t^2-\alpha^2)+2it\alpha=(e_1-\delta)+iy,\qquad y=2t\alpha. \tag{2.2}$$
The second is the pair of **light-cone coordinates** $a=t+\alpha$, $b=t-\alpha$, in which $e_1=ab+\delta$.

---

## 3. The axiom and the canonical external/activity splitting

**Definition 3.1.** Let $\mathcal P$ be the proper orthochronous Poincaré group and $J:\mathcal R\to\mathfrak p^*$ its momentum map on $\mathcal R=\mathcal R_{c;m,s}$.

* The *external space* of the particle is $J(\mathcal R)$.
* The *activity space* is the orbit space $\mathcal A=\mathcal R/\mathcal P$.
* The *activity algebra* is $\mathfrak A=\{f\in C^\infty(\mathcal R):\{f,J_\xi\}=0\ \forall\xi\in\mathfrak p\}$.

**Theorem 1.** Let $m,s>0$.

1. $J(\mathcal R)=\mathcal O^+_{m,s}$. The Poincaré orbits in $\mathcal R$ are the fibres of a smooth submersion $\varpi:\mathcal R\to\mathcal A$, and $\mathcal A$ carries a unique symplectic structure making $\varpi$ a Poisson map for $\mathfrak A$. The map $(J,\varpi):\mathcal R\to\mathcal O^+_{m,s}\times\mathcal A$ is a Poincaré-equivariant symplectomorphism, and $\mathcal A\cong T^*D_{c,m}$.
2. $\mathfrak A=\varpi^*C^\infty(\mathcal A)$. In particular, $e_1=\langle B^2\rangle_0/M^2$ and the self-boost charge $j$ of Theorem 2 lie in $\mathfrak A$.
3. **Conservation of activity under charge-coupled dynamics.** If $H=F\circ J$ for a smooth $F$ on $\mathfrak p^*$, then the flow of $H$ preserves every $f\in\mathfrak A$ and acts on $\mathcal O^+_{m,s}\times\mathcal A$ as (a flow on $\mathcal O^+_{m,s}$)$\times\mathrm{id}_{\mathcal A}$.

*Proof.* By Fact 2.3 we may take $\mathcal R=\mathcal O\times T^*D$ with $\mathcal P$ acting by the coadjoint action on $\mathcal O$ and trivially on $T^*D$. By equivariance, $J$ is the projection onto $\mathcal O\subset\mathfrak p^*$ followed by the inclusion. This proves $J(\mathcal R)=\mathcal O$. The coadjoint action is transitive on $\mathcal O$, so the orbits of $\mathcal P$ are the sets $\mathcal O\times\{x\}$, and $\varpi=\mathrm{pr}_2$ realizes $\mathcal A=T^*D$. The map $(J,\varpi)$ is the identity in these coordinates, hence a symplectomorphism. Its definition uses only $J$ and the orbit relation, and therefore does not depend on the identification chosen in Fact 2.3.

For (2), the Hamiltonian vector field of $J_\xi$ is $(\xi_{\mathcal O},0)$, the fundamental field on the first factor. By transitivity these span $T\mathcal O$ at every point. Hence $\{f,J_\xi\}=0$ for all $\xi$ means $d_{\mathcal O}f=0$. Since $\mathcal O\cong\mathbb R^6\times S^2$ is connected, $f=\mathrm{pr}_2^*g$. Conversely, $\mathrm{pr}_2^*g$ Poisson-commutes with $\mathrm{pr}_1^*C^\infty(\mathcal O)$. The function $e_1$ descends to $T^*D$ by [1, eq. (12)], and $j$ does so by Theorem 2 below.

For (3), $X_{F\circ J}$ is tangent to the first factor because $F\circ J$ depends on $\mathcal O$ only. $\square$

**Interpretation 3.2 (built on the axiom; not a theorem).** Theorem 1 makes the axiom precise for this particle. The factor $\mathcal O^+_{m,s}$ is the particle's *extension-duration*: its points are fixed by the ten charges, translations move them, and they carry the classical position and time. The factor $\mathcal A=T^*D_{c,m}$ is the particle's *external activity*: it is everything the particle can do that leaves all its Poincaré charges unchanged. Item (3) is a selection rule: an interaction that couples to the particle only through its Poincaré charges cannot change its activity. To change the activity, a coupling must involve an activity observable explicitly, for example $e_1=\langle B^2\rangle_0/M^2$, and hence the higher grades of $P$. In the rest of the paper, "activity dynamics" means a Hamiltonian flow generated by an element of $\mathfrak A$, and the quantum activity algebra is the Poincaré commutant (Theorem 3).

---

## 4. The self-boost

Let $C_c$ be the timelike sector of $\{P^2=c\}$, with $P$ in normal form. Since $p\wedge B=0$ and $B\wedge B=0$ (Fact 2.1),
$$(p+B)^2=p^2+B^2+2\,p\wedge B=M^2-M^2b^2=M^2(1+r^2)>0 .$$

**Definition 4.1.** $N(P)=\dfrac{p+B}{M\sqrt{1+r^2}}$, $G_\varphi(P)=\cosh\frac\varphi2+N(P)\sinh\frac\varphi2=e^{\varphi N(P)/2}$, and $\Sigma_\varphi(P)=G_\varphi(P)\,P\,G_\varphi(P)^{-1}$.

**Theorem 2.** For every real $c$:

1. $N(P)^2=1$. $\Sigma_\varphi$ maps $C_c$ to itself and fixes $p$ and $B$. In normal-form coordinates it fixes $u$ and $q$ and acts by
$$\alpha\mapsto\alpha\cosh\varphi-t\sinh\varphi,\qquad t\mapsto t\cosh\varphi-\alpha\sinh\varphi .$$
In particular it preserves $M$, $e_1=r^2$ and $t^2-\alpha^2$. Also $\Sigma_\varphi\circ\Sigma_\psi=\Sigma_{\varphi+\psi}$, and $\Sigma_\varphi(RPR^{-1})=R\,\Sigma_\varphi(P)R^{-1}$ for every rotor $R$.
2. The cotangent lift $\tilde\Sigma_\varphi$ is a Hamiltonian $\mathbb R$-action on $T^*C_c$ with momentum $\mathbf j(X,P)=-\tfrac12\big(X,[N(P),P]\big)_0$, using the identification of covectors in [1, Thm 3]. It commutes with the Poincaré action. In particular $\mathbf j$ is translation invariant, because $[N,P]$ has grades $3$ and $4$ only.
3. $\tilde\Sigma$ commutes with the flows of $M$ and $\sigma$. It therefore descends to $\mathcal R_{c;m,s}$, where it acts trivially on $\mathcal O^+_{m,s}$ and on $T^*D_{c,m}$ as the cotangent lift of the vector field $\xi=-(t\partial_\alpha+\alpha\partial_t)$. Its momentum there is $j=-(tA+\alpha T)$, and $\{e_1,j\}=0$.

*Proof.* (1) $N^2=1$ follows from the display above. By the covariance in the last statement, it suffices to compute in the rest frame with $p=M\gamma_0$ and $b=r\gamma_1$; general $q$ follows by a rotation. Direct expansion in the blade basis gives the displayed action, with $p$ and $B$ fixed and $\pi'=\alpha'p+\chi'b$ (checks 2a–2g of the supplement). Hence $\Sigma_\varphi(P)$ is again in normal form, with the same $M$ and $r$ and with $(\alpha',t')$ boosted, so $P'^2=c$. The group law holds because $N(\Sigma_\psi P)=N(P)$, since $p$ and $B$ are fixed. Covariance holds because $N$ is built from the grade projections of $P$, which commute with conjugation by rotors.

(2) A cotangent lift of a group action on the base is Hamiltonian, with momentum equal to the pairing of the covector with the generating vector field $V(P)=\tfrac12[N(P),P]$. In the identification $\ell_P(Y)=-(X,Y)_0$ of [1, Thm 3] this pairing is the stated $\mathbf j$. Lorentz invariance follows from covariance. Under $X\mapsto X+A$ the function $\mathbf j$ changes by $-\tfrac12\langle A[N,P]\rangle_0$. This vanishes for a vector $A$, because $[N,P]=[N,\,I\pi+\chi I]$ has grades $3$ and $4$ only (check 2f).

(3) $M$ and the Poincaré charges are $\tilde\Sigma$-invariant, so the Hamiltonian $\mathbf j$ commutes with $M$ and with $\sigma$, which is a function of the charges. Hence the flows commute and $\tilde\Sigma$ descends to the quotient by the mass and spin flows. By (1) it fixes $(u,q)$. In the reduction of [1, proof of Thm 5], the coordinates on the factor $T^*D$ are $(\alpha,t)$ and their conjugate momenta, so the descended action is the cotangent lift of the boost on $D$, generated by $\xi$. Its momentum is $\langle(A,T),\xi\rangle=-(tA+\alpha T)$, and $\xi(e_1)=0$ (check 3a). $\square$

**Remark 4.2 (Plücker picture).** Under $\Phi$ of [1, Prop. K] we have $\Phi(p+B)=p\wedge(b+e_4)=:\Pi_0$, and $\Pi-\Pi_0=-M(\alpha u+t n')\wedge e_5$ with $n'=(b+e_4)/\sqrt{1+r^2}$. The self-boost is conjugation by $\exp(\varphi\hat\Pi_0/2)\in\mathrm{Spin}(1,4)\subset\mathrm{Spin}(1,5)$. Here $\hat\Pi_0$ is the unit bivector of the Lorentzian plane $\mathrm{span}(u,n')$, the plane of $\Pi_0$ itself. It rotates the $e_5$-component of $\Pi$ inside that plane and fixes $\Pi_0$. The invariant $t^2-\alpha^2$ is minus the square of the vector $\alpha u+tn'$.

**Interpretation 4.3.** The self-boost is the particle acting on itself: the rotor is generated by the particle's own vector-plus-bivector momentum. It leaves extension-duration untouched (Theorem 2(3)) and moves only activity. In the reading of the axiom it is the canonical *activity symmetry*.

---

## 5. The quantum particle: Poincaré multiplicity spaces

Let $c\ne0$. Pull back $\mu_c=\mu_{H^3}\otimes d^5w$ to $C_c$ via Fact 2.2. This measure is Lorentz invariant: the Wigner rotations preserve $d^3q$, and $\alpha$ and $t$ are invariant. Every smooth positive Lorentz-invariant measure has the form $\rho(|q|,\alpha,t)\,\mu_c$, and Remark 5.3 treats the other choices. The Schrödinger quantization of $T^*C_c$, which has base equal to momentum space, is the Hilbert space $\mathcal H=L^2(C_c,\mu_c)$ with
$$\big(U(A,\Lambda)\psi\big)(u,w)=e^{iM(w)\,u\cdot A}\;\psi\big(\Lambda^{-1}u,\ W(\Lambda^{-1},u)\,w\big). \tag{5.1}$$
In (5.1) translations act through the charges $T_A=(P,A)_0=p\cdot A$, which become multiplication operators. Lorentz transformations act by pull-back, and their generators are the symmetric quantizations of the cotangent-lift charges $Q_G$. Let $\hat M$ be multiplication by $M(w)=\sqrt{c/(1+f(w))}$, and let $\hat E_1$ be multiplication by $\langle B^2\rangle_0/M^2=|q|^2$.

For $m>0$ put $D_{c,m}=\{(\alpha,t):t^2-\alpha^2+c/m^2-1>0\}$ and
$$\nu_{c,m}=\frac{|c|}{m^3}\,r\,d\alpha\,dt,\qquad r=\sqrt{e_1}=\sqrt{t^2-\alpha^2+c/m^2-1}.$$

**Lemma 5.1 (coarea).** The map $(n,m,\alpha,t)\mapsto(q=r\,n,\alpha,t)$ is a diffeomorphism from $S^2\times\{(m,\alpha,t):m>0,(\alpha,t)\in D_{c,m}\}$ onto $\Omega_c\setminus\{q=0\}$, a set of full measure. On this set $M(w)=m$ and
$$d^5w=\frac{|c|}{m^3}\,r\;dn\,dm\,d\alpha\,dt,$$
where $dn$ is the area measure of $S^2$.

*Proof.* Given $(n,m,\alpha,t)$, set $r=\sqrt{t^2-\alpha^2+c/m^2-1}>0$. Then $f=c/m^2-1$, so $c(1+f)=c^2/m^2>0$ and $M=m$. The inverse map is $q\mapsto(q/|q|,M(w))$, with $(\alpha,t)$ unchanged. At fixed $(n,\alpha,t)$ we have $2r\,dr=-(2c/m^3)\,dm$, so $r^2dr\,dn=(|c|/m^3)\,r\,dm\,dn$. The full Jacobian is checked in checks 4a–4d. $\square$

**Theorem 3.** Let $c\neq0$ and let $W_{m,\ell}$ be the Wigner representation of $\mathcal P$ of mass $m$ and spin $\ell$, realized on $L^2(H^3,\mu_{H^3};V_\ell)$.

1. There is a unitary isomorphism
$$\mathcal H\;\cong\;\int^\oplus_{(0,\infty)}\ \bigoplus_{\ell=0}^\infty\ L^2(H^3;V_\ell)\otimes L^2(D_{c,m},\nu_{c,m})\ dm$$
that intertwines $U$ with $\int^\oplus\bigoplus_\ell W_{m,\ell}\otimes\mathbf 1$. Under it, $\hat M$ corresponds to $m$, $\hat E_1$ to $\mathbf 1\otimes(\text{multiplication by }e_1)$, and the quantized self-boost $\hat{\mathbf J}$ (generator of $\psi\mapsto\psi\circ\Sigma_{-\varphi}$) to $\mathbf 1\otimes\hat J_m$. Here $\hat J_m$ generates the hyperbolic rotation on $L^2(D_{c,m},\nu_{c,m})$.
2. Only integer spins occur. Every pair $(m,\ell)\in(0,\infty)\times\mathbb Z_{\ge0}$ occurs, with multiplicity space $L^2(D_{c,m},\nu_{c,m})$, which is infinite-dimensional and does not depend on $\ell$.
3. The commutant of $U(\mathcal P)$ is the algebra of decomposable operators $\int^\oplus\bigoplus_\ell \mathbf 1\otimes T_{m,\ell}\,dm$ with $T_{m,\ell}\in\mathcal B(L^2(D_{c,m},\nu_{c,m}))$.

*Proof.* (1) Write $\mathcal H=L^2(H^3;L^2(\Omega_c))$. By Lemma 5.1 and Fubini,
$$L^2(\Omega_c)=L^2(S^2)\otimes\int^\oplus L^2(D_{c,m},\nu_{c,m})\,dm=\bigoplus_\ell V_\ell\otimes\int^\oplus L^2(D_{c,m},\nu_{c,m})\,dm .$$
On the right, the regular representation $(R(g)\phi)(w)=\phi(g^{-1}w)$ of $SO(3)$ acts as $D_\ell(g)\otimes\mathbf 1$, because $L^2(S^2)=\bigoplus_\ell V_\ell$ and each $V_\ell$ occurs once. Multiplication by $M$ acts as $m$. Formula (5.1) reads
$$(U(A,\Lambda)\Psi)(u)=e^{i\hat M u\cdot A}\,R\big(W(\Lambda^{-1},u)^{-1}\big)\,\Psi(\Lambda^{-1}u),$$
and since $\hat M$ and $R$ are decomposable it splits fibrewise. On the fibre $(m,\ell)$ it is $(e^{imu\cdot A}D_\ell(W(\Lambda^{-1},u))^{-1}\Psi(\Lambda^{-1}u))\otimes\mathbf 1$, which is Wigner's realization of $W_{m,\ell}$ [28; 27, Ch. VI]. The operator $\hat E_1=|q|^2=r^2=e_1$ acts on $L^2(D_{c,m})$. The self-boost fixes $q$ and $m$ (Theorem 2) and preserves $\nu_{c,m}$, so it acts on that factor too.

(2) $L^2(S^2)$ contains only integer $\ell$. Each $D_{c,m}$ is a nonempty open set, so the multiplicity spaces are infinite-dimensional.

(3) The translations generate the von Neumann algebra of multiplication operators $F(\hat M u)$ with $F\in L^\infty(V_+)$, where $V_+$ is the open future cone. The map $(u,m)\mapsto mu$ is a diffeomorphism $H^3\times(0,\infty)\to V_+$. An operator commuting with $U$ therefore commutes with $L^\infty(H^3\times(0,\infty))$, and so it is decomposable over $(u,m)$ with fibres $T(u,m)\in\mathcal B(\bigoplus_\ell V_\ell\otimes L^2(D_{c,m}))$. Fix $m$. The representation is then induced from $\chi_m\otimes(R|_{L^2(S^2)\otimes L^2(D_{c,m})})$ on the stabilizer $\mathbb R^4\rtimes SO(3)$ of $m\gamma_0$. By Mackey's imprimitivity theorem [17; 27, Ch. VI], its commutant is isomorphic to the commutant of the inducing representation of $SO(3)$, namely $\bigoplus_\ell\mathbf 1_{V_\ell}\otimes\mathcal B(L^2(D_{c,m}))$ by Schur's lemma. Different $m$ are separated by the translation algebra, which gives (3). $\square$

**Proposition 4 (no mass gap).** For every $c\in\mathbb R$, the mass operator $\hat M$ on the quantized particle has purely absolutely continuous spectrum $[0,\infty)$ with infinite multiplicity. In particular, if $c>0$ the threshold mass $m=\sqrt c$ is an interior point of the continuous mass spectrum. If $c=0$ the threshold condition $m^2=0$ is the endpoint of the spectrum, and if $c<0$ no real mass satisfies $m^2=c$.

*Proof.* For $c\ne0$ this is immediate from Theorem 3(1): $\hat M$ is multiplication by $m$ on a direct integral over $(0,\infty)$ with Lebesgue measure and infinite-dimensional fibres. For $c=0$, $M$ is a coordinate of $C_0\cong H^3\times(0,\infty)\times N_{-1}$ (Fact 2.2). $\square$

**Remark 5.2 ($c=0$).** For $c=0$ we have $\delta=-1$ for every $m$, and $N_{-1}=\{|q|^2+\alpha^2-t^2=-1\}$ is a two-sheeted hyperboloid, two copies of $H^4$. The same proof, with the measure $\mu_{H^3}\otimes dM\otimes\tfrac r2dn\,d\alpha\,dt$ (the Gelfand–Leray measure on $N_{-1}$), gives multiplicity space $L^2(D_{0,m},\tfrac r2d\alpha\,dt)$ with $D_{0,m}=\{t^2-\alpha^2>1\}$, independent of $m$.

**Remark 5.3 (choice of measure).** Replacing $\mu_c$ by $\rho\,\mu_c$, with $\rho$ smooth, positive and $SO(3)$-invariant, changes $\nu_{c,m}$ by a smooth positive factor. The resulting Hilbert spaces are identified by multiplication by $\rho^{1/2}$, which commutes with $\hat E_1$. In particular $L^2(D,\nu_{c,m})\cong L^2(D,d\alpha\,dt)$ via $\psi\mapsto(|c|/m^3)^{1/2}e_1^{1/4}\psi$. Symmetric quantizations of a vector field $Y$, $-i(Y+\tfrac12\operatorname{div}_\nu Y)$, transform covariantly under this map, since $\operatorname{div}_{g\nu}Y=\operatorname{div}_\nu Y+Y(\log g)$. Hence Sections 6–7 may work on $L^2(D,d\alpha\,dt)$ without loss.

**Remark 5.4 (zero spin and the vertex; [1, question (i)]).** In Theorem 3 the zero-spin sector $\ell=0$ has the same multiplicity space $L^2(D_{c,m})$ as every $\ell>0$. The stratification of [1, Prop. 7] is invisible at the level of $L^2$. The critical mass $m=\sqrt c$ is a single fibre of a direct integral, which is a null set, and the vertex of $N_0$ is a null set in each fibre. The $L^2$ quantization therefore offers no observable that separates states *at* the vertex. Question (i) concerns the stratified classical Poisson algebra, and we leave it open.

**Interpretation 5.5.** The *quantum activity* of the particle in the sector $(m,\ell)$ is the Hilbert space $L^2(D_{c,m})$. It is the same for all spins, and the Poincaré group cannot see it: Theorem 3(3) is the quantum form of Theorem 1(2). This answers the first half of [1, question (ii)]. The residual canonical pairs are to be quantized on $L^2(D_{c,m})$ with $e_1$ acting by multiplication, as the quantization of the whole particle dictates. The second half asks whether the conformal structure survives. Sections 6–7 answer it.

---

## 6. Quantum conformal activity without symmetry: no threshold

Fix $\delta\in\mathbb R$, write $D=D_\delta=\{t^2-\alpha^2+\delta>0\}$ and $\mathcal H_D=L^2(D,d\alpha\,dt)$. Let $\hat E_1$ be multiplication by $e_1=t^2-\alpha^2+\delta$, which is self-adjoint on its maximal domain. Let
$$X_\nabla=\frac{e_1}{t^2+\alpha^2}\,(t\partial_t-\alpha\partial_\alpha)=\frac{2e_1\,\nabla e_1}{|\nabla e_1|^2},$$
the Euclidean-gradient dilation, which is the base field of the dilation $h_\nabla$ in Fact 2.4. It is smooth on $D\setminus\{0\}$; note that $0\in D$ exactly when $\delta>0$. Moreover $X_\nabla(e_1)=2e_1$, and
$$\operatorname{div}X_\nabla=\frac{2\,[4\alpha^2t^2-\delta(t^2-\alpha^2)]}{(t^2+\alpha^2)^2}$$
(checks 5a and 5e).

**Lemma 6.1 (radial–transverse factorization).** Let $D^\circ=D\setminus\{t\alpha=0\}$, a set of full measure in $D$.

1. In the complex coordinate (2.2), $X_\nabla$ reads $\dot z=e_1/z$, that is, $\dot w=2e_1$ and $\dot y=0$. Its orbits lie on the hyperbolas $t\alpha=\mathrm{const}$.
2. Let $Q_1,\dots,Q_4$ be the open quadrants of the $(t,\alpha)$-plane. For every $\delta$ and every $j$, the map $(\alpha,t)\mapsto(e_1,|y|)$ is a diffeomorphism $D\cap Q_j\to(0,\infty)\times(0,\infty)$, and $d\alpha\,dt=de_1\,dy/(4|w|)$ with $|w|=\sqrt{(e_1-\delta)^2+y^2}$. In these coordinates $X_\nabla=2e_1\partial_{e_1}$.
3. The flow of $X_\nabla$ is complete on $D^\circ$. If $\delta\le0$ it is complete on all of $D$. If $\delta>0$, the points of $D\setminus\{0\}$ with incomplete orbits are exactly the four open semi-axes. On $\{t=0\}$ the forward orbit reaches the origin at time $\tau^*=\tfrac12\log(\delta/e_1)$, and on $\{\alpha=0\}$ the backward orbit does so at time $-\tfrac12\log(e_1/\delta)$.

*Proof.* (1) The complex form is check 5d. Then $\frac{d}{d\tau}z^2=2z\dot z=2e_1$, which is real.

(2) The map $z\mapsto z^2$ sends each open quadrant diffeomorphically onto an open half-plane $\{\pm\operatorname{Im}w>0\}$. The image of $D\cap Q_j$ is $\{\operatorname{Re}w>-\delta\}$ intersected with that half-plane, which is $\{e_1>0,\ \pm y>0\}$, for every sign of $\delta$. The Jacobian of $(e_1,y)$ with respect to $(t,\alpha)$ is $4(t^2+\alpha^2)=4|w|$ (check 5c). By (1), $X_\nabla e_1=2e_1$ and $X_\nabla y=0$.

(3) On $D\cap Q_j$ the flow is $(e_1,|y|)\mapsto(e^{2\tau}e_1,|y|)$, which is complete. If $\delta\le0$, the axes in $D$ are $\{\alpha=0,\ t^2>-\delta\}$. There $w$ is real with $w=e_1-\delta>-\delta\ge0$, so $w$ never reaches $0$, and the flow $w\mapsto e^{2\tau}e_1-\delta$ lifts to a complete flow along the axis. If $\delta>0$, a point on an axis has $y=0$, and $w(\tau)=e^{2\tau}e_1-\delta$ vanishes at the stated time, where $z=0$ has been deleted. Off the axes $y\ne0$, so $w(\tau)\neq0$ for all $\tau$, and the lift through the unbranched double cover is complete. $\square$

**Theorem 5.** Let $\delta\in\mathbb R$.

1. **(Essential self-adjointness despite classical incompleteness.)** The operator $\hat H^0_\nabla=-i\big(X_\nabla+\tfrac12\operatorname{div}X_\nabla\big)$ on $C_c^\infty(D\setminus\{0\})$ is essentially self-adjoint. Its closure $\hat H_\nabla$ generates
$$\big(e^{i\tau\hat H_\nabla}\psi\big)(x)=\big(\det D\phi_\tau(x)\big)^{1/2}\,\psi(\phi_\tau x)\qquad(x\in D^\circ),$$
where $\phi_\tau$ is the flow of $X_\nabla$, and $e^{i\tau\hat H_\nabla}\hat E_1e^{-i\tau\hat H_\nabla}=e^{2\tau}\hat E_1$. The deficiency indices are $(0,0)$ for every $\delta$.
2. **(Integration, Friedrichs realization.)** Let $H^F_\nu$ be the Friedrichs extension of $H_\nu=-\partial_\rho^2+(\nu^2-\tfrac14)\rho^{-2}$ from $C_c^\infty(0,\infty)$; for $0\le\nu<1$ it is the homogeneous realization with boundary behaviour $\rho^{1/2+\nu}$ at $0$ [7], and for $\nu\ge1$ it is the only self-adjoint realization. Define $\hat E_2$ as the transport of $H^F_\nu\otimes\mathbf 1_{\mathcal K}$ by the unitary $W\circ U_\rho$ of the proof. For every $\nu\ge0$ there is a strongly continuous unitary representation $\pi_\nu$ of $\widetilde{SL}(2,\mathbb R)$ on $\mathcal H_D$ whose self-adjoint generators of the one-parameter subgroups corresponding to $e_1,h,e_2$ (with $\{e_1,h\}=2e_1$, $\{h,e_2\}=2e_2$, $\{e_1,e_2\}=4h$) are $\hat E_1$, $\hat H_\nabla$ and $\hat E_2$. It is the only unitary representation with these three self-adjoint generators. Moreover $C_c^\infty(D\setminus\{0\})\subset\operatorname{Dom}\hat E_2$, and on this domain
$$\hat E_2=e_1^{-1/2}\big(\hat H_\nabla^2+\nu^2\big)e_1^{-1/2}, \tag{6.1}$$
which is a second-order differential operator with smooth coefficients on $D\setminus\{0\}$. Formula (6.1) is an identity on test functions only; it does not define $\hat E_2$, which is defined above. For $\nu\ge1$, $\hat E_2$ is essentially self-adjoint on $C_c^\infty(D\setminus\{0\})$, so in that range $\pi_\nu$ is determined by (6.1) on test functions. On $C_c^\infty(D\setminus\{0\})$ the relations $[\hat E_1,\hat H_\nabla]=2i\hat E_1$, $[\hat H_\nabla,\hat E_2]=2i\hat E_2$ and $[\hat E_1,\hat E_2]=4i\hat H_\nabla$ hold, together with the Casimir identity $\tfrac12(\hat E_1\hat E_2+\hat E_2\hat E_1)-\hat H_\nabla^2=\nu^2-1$.
3. **(Spectrum of the chosen realization.)** $\pi_\nu\cong D^+_k\otimes\mathbf 1_{\mathcal K}$, where $D^+_k$ is the irreducible lowest-weight representation with $k=(1+\nu)/2$ and $\mathcal K=\bigoplus_{j=1}^4L^2((0,\infty),dy)=L^2(Y)$, $Y=\bigsqcup_{j=1}^4(0,\infty)$, is infinite-dimensional. The operator $\hat L_0=\tfrac14(\hat E_1+\hat E_2)$ has pure point spectrum $\{k+n:n=0,1,2,\dots\}$, and each eigenvalue has infinite multiplicity.
4. **(Non-uniqueness for $0<\nu<1$.)** Let $H^-_\nu$ be the other homogeneous realization of $H_\nu$, with boundary behaviour $\rho^{1/2-\nu}$ [7], and $\hat E_2^-$ its transport. Then $\hat E_1$, $\hat H_\nabla$, $\hat E_2^-$ are the generators of a second unitary representation $\pi^-_\nu\cong D^+_{(1-\nu)/2}\otimes\mathbf 1_{\mathcal K}$. The operators $\hat E_2$ and $\hat E_2^-$ agree on $C_c^\infty(D\setminus\{0\})$, where both are given by (6.1), but $\pi_\nu\not\cong\pi^-_\nu$ and $\hat L_0^-$ has spectrum $\{\tfrac{1-\nu}2+n\}$. For $\nu=\tfrac12$ these are the Dirichlet and Neumann realizations of $-\partial_\rho^2$, with spectra $\{\tfrac34+n\}$ and $\{\tfrac14+n\}$.
5. **(No threshold.)** For any $\delta,\delta'\in\mathbb R$ there is a unitary $V:\mathcal H_{D_\delta}\to\mathcal H_{D_{\delta'}}$ with $V\hat E_1V^*=\hat E_1'$, $V\hat H_\nabla V^*=\hat H'_\nabla$ and $V\pi_\nu V^*=\pi'_\nu$; the same holds for $\pi^-_\nu$.

*Proof.* (1) By Lemma 6.1(3), $\phi_\tau$ is a global flow of diffeomorphisms of the open, full-measure set $D^\circ$. The displayed formula therefore defines a strongly continuous one-parameter unitary group on $L^2(D^\circ)=\mathcal H_D$. Unitarity is the change-of-variables formula, and strong continuity holds on $C_c(D^\circ)$, which is dense. Differentiating at $\tau=0$ on $C_c^\infty(D^\circ)$, using $\frac d{d\tau}\det D\phi_\tau=\operatorname{div}X_\nabla$, shows that its generator $\hat H$ extends $\hat H^0_\nabla|_{C_c^\infty(D^\circ)}$. The space $C_c^\infty(D^\circ)$ is dense, contained in $\operatorname{Dom}\hat H$, and invariant under the group, because $\phi_\tau$ preserves compact subsets of $D^\circ$. By Nelson's invariant-domain theorem [24, Thm VIII.11] it is a core, so $\hat H^0_\nabla|_{C_c^\infty(D^\circ)}$ is essentially self-adjoint with closure $\hat H$. The operator $\hat H^0_\nabla$ on the larger domain $C_c^\infty(D\setminus\{0\})$ is symmetric (check 6e: $X+\tfrac12\operatorname{div}X$ is formally skew), and its closure extends the self-adjoint $\hat H$. A symmetric extension of a self-adjoint operator equals it, so the closure is $\hat H$ and the deficiency indices vanish. Conjugating multiplication by $e_1$ gives multiplication by $e_1\circ\phi_\tau=e^{2\tau}e_1$.

(2)–(3) *Transport.* Let $W:\mathcal H_D\to\bigoplus_{j=1}^4L^2((0,\infty)^2,d\lambda\,dy)$ be $\psi\mapsto\psi/(2|w|^{1/2})$ in the coordinates $(\lambda,y)=(e_1,|y|)$ of Lemma 6.1(2) on each quadrant. It is unitary because $d\alpha\,dt=d\lambda\,dy/(4|w|)$. Then $W\hat E_1W^*=\lambda$, and on $W\,C_c^\infty(D^\circ)$ we have $W\hat H^0_\nabla W^*=-i(2\lambda\partial_\lambda+1)$ (check 7a). Next let $\lambda=\rho^2$ and $f(\lambda)=(2\rho)^{-1/2}g(\rho)$, a unitary map $L^2((0,\infty),d\lambda)\to L^2((0,\infty),d\rho)$. It carries $\lambda$ to $K=\rho^2$ and $-i(2\lambda\partial_\lambda+1)$ to $D=-i(\rho\partial_\rho+\tfrac12)$ (check 7c). Finally $K^{-1/2}(D^2+\nu^2)K^{-1/2}=-\partial_\rho^2+(\nu^2-\tfrac14)\rho^{-2}=:H_\nu$ (check 7b). This is the de Alfaro–Fubini–Furlan operator with coupling $g=\nu^2-\tfrac14$.

*The one-dimensional representation.* Let $\mathcal S_\nu=\rho^{\nu+1/2}e^{-\rho^2/2}\,\mathbb C[\rho^2]\subset L^2((0,\infty),d\rho)$. This is the span of the Laguerre functions $\varphi_n=\rho^{\nu+1/2}e^{-\rho^2/2}L^{(\nu)}_n(\rho^2)$, an orthogonal basis.

* The operators $K$, $D$ and $H_\nu$ map $\mathcal S_\nu$ into itself (check 8b; for $H_\nu$, the indicial terms cancel because $g=\nu^2-\tfrac14$). They are symmetric on $\mathcal S_\nu$; for $H_\nu$ the boundary term at $0$ is $O(\rho^{2\nu+1})$.
* They satisfy $[K,D]=2iK$, $[D,H_\nu]=2iH_\nu$, $[K,H_\nu]=4iD$, and $\tfrac12(KH_\nu+H_\nu K)-D^2=\nu^2-1$ as identities of differential operators (check 7d).
* $L_0=\tfrac14(K+H_\nu)$ is one half of the radial oscillator $-\tfrac12\partial_\rho^2+\tfrac{g}{2\rho^2}+\tfrac12\rho^2$, and $L_0\varphi_n=(n+k)\varphi_n$ with $k=\tfrac{1+\nu}2$ (check 8a).

In an orthonormal basis $L_0,L_1,L_2$ of $\mathfrak{sl}(2,\mathbb R)$ (with $L_1=\tfrac14(K-H_\nu)$ and $L_2=\tfrac12D$), the Nelson Laplacian $L_0^2+L_1^2+L_2^2=2L_0^2-\mathcal C$ has Casimir $\mathcal C=L_0^2-L_1^2-L_2^2=\tfrac14(\nu^2-1)=k(k-1)$. It is diagonal on the orthonormal basis $\{\varphi_n/\|\varphi_n\|\}$, with eigenvalues tending to $+\infty$, and is therefore essentially self-adjoint on $\mathcal S_\nu$. Nelson's theorem [18] (integrability of a Lie algebra of skew-symmetric operators on a common invariant domain on which the Laplacian $\sum X_i^2$ is essentially self-adjoint) then integrates the Lie algebra representation to a unique unitary representation $\sigma_\nu$ of $\widetilde{SL}(2,\mathbb R)$, whose generators are the closures of $K$, $D$ and $H_\nu$ on $\mathcal S_\nu$.

* The closure of $K|_{\mathcal S_\nu}$ is self-adjoint and contained in the maximal multiplication operator by $\rho^2$, so the two coincide.
* The closure of $D|_{\mathcal S_\nu}$ is self-adjoint and contained in the generator of the unitary dilation group $g(\rho)\mapsto e^{\tau/2}g(e^\tau\rho)$, so the two coincide.
* The spectrum of $L_0$ is simple and equals $\{k+n\}$, and the ladder operators $L_\pm$ satisfy $\|L_+\varphi_n\|^2=\big((n+k)(n+k+1)-k(k-1)\big)\|\varphi_n\|^2>0$. Hence $\sigma_\nu$ is irreducible of lowest weight $k$, that is, $\sigma_\nu\cong D^+_k$ [4, 23; 2].
* For $g\in C_c^\infty(0,\infty)$ and $f\in\mathcal S_\nu$, integration by parts gives $\langle\overline{H_\nu}f,g\rangle=\langle f,H_\nu g\rangle$. Since $\mathcal S_\nu$ is a core, $g\in\operatorname{Dom}\overline{H_\nu}$ and $\overline{H_\nu}g=H_\nu g$. Thus $C_c^\infty(0,\infty)\subset\operatorname{Dom}\overline{H_\nu}$. For $\nu\ge1$, $H_\nu$ is essentially self-adjoint on $C_c^\infty(0,\infty)$, since $g\ge\tfrac34$ [25, §X.1].

*Back to $D$.* Define $\pi_\nu=(W\circ U_\rho)^*(\sigma_\nu\otimes\mathbf 1_{\mathcal K})(W\circ U_\rho)$, where $U_\rho$ is the change of variables $\lambda=\rho^2$ in the first factor. Its $e_1$-generator is $\hat E_1$ by construction. Its $h$-generator is a self-adjoint operator that agrees with $\hat H^0_\nabla$ on $C_c^\infty(D^\circ)$, a core for $\hat H_\nabla$ by (1), so it equals $\hat H_\nabla$. For $\psi\in C_c^\infty(D\setminus\{0\})$, consider a slice $y\ne0$ in the coordinates of Lemma 6.1(2). The slice is a smooth curve in $D\setminus\{0\}$ along which $e_1$ ranges over $(0,\infty)$, and since $e_1$ is bounded below by a positive constant on $\operatorname{supp}\psi$, the transported slice lies in $C_c^\infty(0,\infty)\subset\operatorname{Dom}\overline{H_\nu}$. Hence $\psi\in\operatorname{Dom}\hat E_2$, and $\hat E_2\psi$ is given by the differential expression (6.1), whose coefficients are smooth on $D\setminus\{0\}$ because $\hat H^0_\nabla$ and $e_1^{\pm1/2}$ are. For $\nu\ge1$, the algebraic tensor product $C_c^\infty(0,\infty)\odot C_c^\infty(Y)$ is a core for $\overline{H_\nu}\otimes\mathbf 1$ [24, §VIII.10]. Its preimage lies in $C_c^\infty(D^\circ)\subset C_c^\infty(D\setminus\{0\})$, which gives essential self-adjointness on $C_c^\infty(D\setminus\{0\})$. The commutation and Casimir relations hold because they hold for $\sigma_\nu$ on smooth vectors. As an independent check, they were verified directly in the $(\alpha,t)$ coordinates on test functions with 30-digit arithmetic (checks 6a–6d). *Which realization.* The $e_2$-generator of $\sigma_\nu$ is the closure $\overline{H_\nu}$ of $H_\nu|_{\mathcal S_\nu}$. By the last bullet it is a self-adjoint extension of $H_\nu|_{C_c^\infty(0,\infty)}$, it commutes with the dilation group up to the factor $e^{-2\tau}$ (homogeneity), and its domain contains $\rho^{\nu+1/2}e^{-\rho^2/2}$. By the classification of homogeneous realizations [7], it is therefore the realization with boundary behaviour $\rho^{1/2+\nu}$, which is the Friedrichs extension $H^F_\nu$. A unitary representation of the connected group $\widetilde{SL}(2,\mathbb R)$ is determined by the self-adjoint generators of three one-parameter subgroups spanning the Lie algebra, so $\pi_\nu$ is the only representation with generators $\hat E_1$, $\hat H_\nabla$, $\hat E_2$. This uniqueness uses the self-adjoint operator $\hat E_2$, not only its action on test functions. Statement (3) follows from $\sigma_\nu\cong D^+_k$.

(4) For $0<\nu<1$ repeat the construction with $\mathcal S^-_\nu=\rho^{-\nu+1/2}e^{-\rho^2/2}\,\mathbb C[\rho^2]$, the span of $\varphi^-_n=\rho^{-\nu+1/2}e^{-\rho^2/2}L^{(-\nu)}_n(\rho^2)$, which is an orthogonal basis because $-\nu>-1$. The operators $K$, $D$, $H_\nu$ preserve $\mathcal S^-_\nu$ (the indicial roots of $H_\nu$ are $\tfrac12\pm\nu$), they are symmetric there because the boundary Wronskian is $O(\rho^{2-2\nu})\to0$, and $L_0\varphi^-_n=(n+\tfrac{1-\nu}2)\varphi^-_n$ (check 8d). The Nelson argument above applies verbatim and gives $\sigma^-_\nu\cong D^+_{(1-\nu)/2}$, whose $e_2$-generator is the homogeneous realization $H^-_\nu$ [7]. The integration-by-parts argument of the last bullet again shows $C_c^\infty(0,\infty)\subset\operatorname{Dom}\overline{H_\nu|_{\mathcal S^-_\nu}}$, with the same action. Transporting back gives $\pi^-_\nu$. The lowest weights $(1\pm\nu)/2$ differ, so $\pi_\nu\not\cong\pi^-_\nu$. For $\nu=\tfrac12$, $H_\nu=-\partial_\rho^2$, $\varphi_0=\rho e^{-\rho^2/2}$ (Dirichlet) and $\varphi^-_0=e^{-\rho^2/2}$ (Neumann) have $L_0$-eigenvalues $\tfrac34$ and $\tfrac14$ (check 8e).

(5) The unitary $V=(W'\circ U_\rho)^*(W\circ U_\rho)$ intertwines all the structures, for either realization, because the target space $\bigoplus_{j=1}^4L^2((0,\infty)^2)$ and the operators on it do not depend on $\delta$. $\square$

**Remark 6.2 (what (5) does and does not say).** The unitary $V$ is the composition of a measurable point map $D^\circ_\delta\to D^\circ_{\delta'}$ with a multiplication operator. The point map preserves $e_1$ and $y$, and it does not extend continuously across the axes when $\delta$ and $\delta'$ have opposite signs. The quantum triple is therefore literally the same object on both sides of the threshold. The classical difference sits on the axes, a null set.

**Remark 6.3 (a complete point dilation off a line).** In light-cone coordinates, $X_{\rm lc}=(2b+2\delta/a)\,\partial_b$ satisfies $X_{\rm lc}(e_1)=2e_1$. It is complete on $D\setminus\{a=0\}$ for every $\delta$, and on all of $D$ when $\delta\le0$. This is because $(a,b)\mapsto(a,e_1)$ maps each half $\{\pm a>0\}\cap D$ diffeomorphically onto $(0,\infty)\times(0,\infty)$. It gives a second, equally valid quantization. Classical completeness of a dilation up to a null set is therefore cheap, and the specific choice of $X_\nabla$ in Theorem 5 is not essential.

**Remark 6.4.** The classical theorem [1, Thm 6] remains true. Every classical dilation on $D\setminus\{0\}$ is incomplete when $\delta>0$, and $X_\nabla$ fails exactly on the four semi-axes. Theorem 5(1) shows that the corresponding quantum obstruction, which would be a nonzero deficiency of $\hat H^0_\nabla$, does not exist. The reason is specific: the flow of $X_\nabla$ is complete on the full-measure invariant set $D^\circ$, and $C_c^\infty(D^\circ)$ is an invariant core. It is not a general principle that sets of measure zero are invisible to quantization. Boundary conditions at such sets can matter, and they do here: the two realizations of Theorem 5(4) differ only through the boundary behaviour at $e_1=0$.

**Remark 6.5 (the coupling $\nu$).** Classically $e_1e_2-h^2=s^2$ in [1], with $e_2=(h^2+s^2)/e_1$. Quantum mechanically the symmetric Casimir is $\nu^2-1$, so matching the classical value $s^2$ suggests $\nu=\sqrt{s^2+1}$. Matching instead the vector model of spin with quantized $|q\times k|^2=\ell(\ell+1)$ suggests $g=\ell(\ell+1)$, i.e. $\nu=\ell+\tfrac12$ and $k=\tfrac\ell2+\tfrac34$, the value for the three-dimensional radial oscillator. The model does not single out either choice. We state this as an ambiguity, not a result.

**Interpretation 6.6.** If activity dynamics is generated by the compact conformal generator $\hat L_0$ (the de Alfaro–Fubini–Furlan choice of a regularized Hamiltonian), the activity of the particle is quantized in levels $k+n$, each infinitely degenerate in the transverse label. The levels do not depend on whether $m^2<c$ or $m^2\ge c$.

---

## 7. The self-boost restores the threshold

Let $\xi=-(t\partial_\alpha+\alpha\partial_t)$ be the self-boost field on $D$ (Theorem 2). In light-cone coordinates $\xi(a)=-a$ and $\xi(b)=b$ (check 9e), so the flow is $(a,b)\mapsto(e^{-\varphi}a,e^{\varphi}b)$, and $e_1=ab+\delta$ (check 9h). The *critical level* is $C=\{t^2=\alpha^2\}=\{ab=0\}$, where $e_1=\delta$.

**Lemma 7.1 (invariant dilations near the critical level).** Let $\delta>0$. There is no continuous vector field $X$ on $Q\cup R_a\cup R_b$ that is invariant under the self-boost flow and satisfies $X(e_1)=2e_1$. Here $Q=\{a>0,b>0\}$, $R_a=\{a>0,b=0\}$ and $R_b=\{a=0,b>0\}$, all subsets of $D\setminus\{0\}$. The same holds for the three other quadrants.

*Proof.* Since $\delta>0$ we have $Q\subset D$, and $R_a,R_b\subset D\setminus\{0\}$ because $e_1=\delta>0$ there. On $Q$ the fields $a\partial_a$ and $b\partial_b$ form an invariant frame (check 9f). The orbits in $Q$ are the hyperbolas $ab=u$, which are connected. An invariant $X$ is therefore $X=k(u)\,a\partial_a+l(u)\,b\partial_b$ with $k,l$ continuous on $(0,\infty)$, and $X(e_1)=u\,(k+l)$ (check 9g). The condition $X(e_1)=2e_1$ forces
$$u\,\big(k(u)+l(u)\big)=2(u+\delta). \tag{7.1}$$
Fix $(a_0,0)\in R_a$. Along $(a_0,u/a_0)\in Q$ we have $X^a=a_0k(u)$, which tends to $X^a(a_0,0)$ as $u\to0^+$ by continuity, so $k$ is bounded near $0$. Likewise, along $(u/b_0,b_0)$ near $(0,b_0)\in R_b$ we have $X^b=b_0l(u)$, so $l$ is bounded near $0$. Then the left side of (7.1) tends to $0$, while the right side tends to $2\delta>0$. This is a contradiction. $\square$

**Theorem 6.** Let $m,s>0$ and $\delta=c/m^2-1$.

* (a) If $m^2\ge c$ ($\delta\le0$), put
$$h_b=\frac{e_1}{t^2-\alpha^2}\,(\alpha A+tT),\qquad e_2^b=\frac{h_b^2+s^2}{e_1}.$$
Here $t^2-\alpha^2=e_1-\delta>0$ on $D$. Then $\{e_1,h_b\}=2e_1$, $\{j,h_b\}=\{j,e_2^b\}=\{j,e_1\}=0$, and the triple $(e_1,h_b,e_2^b)$ satisfies the relations (13) of [1] with Casimir $s^2$. The Hamiltonian fields generate a global Hamiltonian action of $PSL(2,\mathbb R)\times\mathbb R$ on $T^*D$, and hence on $\mathcal R_{c;m,s}$ (trivially on $\mathcal O^+_{m,s}$), where $\mathbb R$ acts by the self-boost.
* (b) If $m^2<c$ ($\delta>0$), there is no $C^1$ function $h$ on $\mathcal R_{c;m,s}\setminus K$ with $\{e_1,h\}=2e_1$ and $\{j,h\}=0$. More precisely, no such $h$ exists on any self-boost-invariant open set that contains the zero section of $T^*D$ over some $Q\cup R_a\cup R_b$ as in Lemma 7.1 (times a point of the orbit factor). The hypothesis on the zero section cannot be weakened to a hypothesis on the projection to $D$ (Remark 7.3).

*Proof.* (a) The brackets are checks 3a–3e. On each component $\{\pm t>0\}$ of $D$ use hyperbolic coordinates $t=\pm\rho\cosh\phi$, $\alpha=\rho\sinh\phi$ with $\rho^2=e_1-\delta$. The map $(\alpha,t)\mapsto(e_1,\phi)$ is a diffeomorphism onto $(0,\infty)\times\mathbb R$. In these coordinates the base field of $h_b$ is $X_b=2e_1\partial_{e_1}$ (check 9i), and the self-boost shifts $\phi$. Hence $T^*D\cong T^*(0,\infty)_{e_1}\times T^*\mathbb R_\phi$ symplectically (cotangent lift of a diffeomorphism). With $r=\sqrt{e_1}$ we get $h_b=r\,p_r$ and $e_2^b=p_r^2+s^2/r^2$, which is exactly the radial triple of [1, proof of Thm 6]. That proof shows that the triple integrates to a global $PSL(2,\mathbb R)$ action on $T^*(0,\infty)$, through the upper half-plane coordinate $z=(h+is)/e_1$. The self-boost is the cotangent lift of translation in $\phi$ on the other factor, so the two actions commute.

(b) Suppose such an $h$ exists. Fix a point $o\in\mathcal O^+_{m,s}$, and define a continuous vector field $X_0$ on $D\setminus\{0\}$ by $\langle\eta,X_0(x)\rangle=\frac{d}{d\varepsilon}\big|_{0}h(o,x,\varepsilon\eta)$, the fibre derivative at the zero section. At the zero section, $\{e_1,h\}=\langle de_1,\partial_ph\rangle=X_0(e_1)$, so $X_0(e_1)=2e_1$. The flow of $j$ is the cotangent lift of the boost on $D$ times the identity on $\mathcal O$. It is linear on fibres and preserves the zero section, so $h\circ\tilde\Sigma_\varphi=h$ implies that $X_0$ is invariant under the boost flow. This contradicts Lemma 7.1. $\square$

**Remark 7.2.** Compare Theorem 6(b) with Fact 2.4. Without symmetry, deleting $K$ allows smooth dilations, which are incomplete. With the self-boost, deleting $K$ allows none at all near the critical level. Under the symmetry, the obstruction locus grows from the point $K$ to the whole critical level $C$.

**Remark 7.3 (the zero-section hypothesis is needed).** In light-cone coordinates $(a,b,p_a,p_b)$ with $e=ab+\delta$ and $j=-ap_a+bp_b$, the sets $U_1=\{|ap_a|>|bp_b|\}$ and $U_2=\{|bp_b|>|ap_a|\}$ are disjoint, open and invariant under the flow of $j$. Neither contains a point of the zero section, but their union projects onto the whole punctured base. On $U_1$ put $h=2e\,p_b/a$ and on $U_2$ put $h=2e\,p_a/b$; the denominators do not vanish there. Then $\{e,h\}=2e$ and $\{j,h\}=0$ (check 9k). So the strengthened statement in Theorem 6(b) genuinely needs the zero section, and the proof uses it through the fibre derivative. The main statement of Theorem 6(b), on all of $\mathcal R_{c;m,s}\setminus K$, is unaffected.

Now the quantum side. Let $\hat J$ be the closure of $-i\xi$ on $C_c^\infty(D)$. Since $\operatorname{div}\xi=0$, this is the quantized self-boost. It is essentially self-adjoint by the invariant-domain argument, because the linear flow preserves $D$ and is complete. Let $\hat H_b^0=-i\big(X_b+\tfrac12\operatorname{div}X_b\big)$ with $X_b=\frac{e_1}{t^2-\alpha^2}(\alpha\partial_\alpha+t\partial_t)$, defined on $C_c^\infty(D\setminus C)$.

**Theorem 7.**

* (a) If $m^2\ge c$, then $C\cap D=\emptyset$, $\hat H_b^0$ is essentially self-adjoint on $C_c^\infty(D)$, and $[\hat H_b,\hat J]=0$ in the sense that the two unitary groups commute. For every $\nu\ge0$ there is a unitary representation of $\widetilde{SL}(2,\mathbb R)\times\mathbb R$ on $L^2(D)$ with generators $\hat E_1$, $\hat H_b$, $\hat E_2^b=e_1^{-1/2}(\hat H_b^2+\nu^2)e_1^{-1/2}$ (on $C_c^\infty(D)$) and $\hat J$. It is unitarily equivalent to $D^+_{(1+\nu)/2}\otimes\big(L^2(\mathbb R)\otimes\mathbb C^2\big)$, with $\hat J$ acting as $\mathbf 1\otimes(-i\partial_\phi)\otimes\mathbf 1$ up to sign.
* (b) If $m^2<c$, there is no operator $\hat H=-iY+V$ with $Y$ a smooth vector field and $V$ a smooth function on $D\setminus\{0\}$ such that $[\hat E_1,\hat H]=2i\hat E_1$ and $[\hat H,\hat J]=0$ on $C_c^\infty(D\setminus\{0\})$.
* (c) If $m^2<c$, $\hat H_b^0$ has deficiency indices $(\infty,\infty)$. It has self-adjoint extensions $\hat H$ that commute with $\hat J$ and satisfy $e^{i\tau\hat H}\hat E_1e^{-i\tau\hat H}=e^{2\tau}\hat E_1$. No self-adjoint extension $\hat H\supseteq\hat H_b^0$ has $C_c^\infty(D\setminus\{0\})$ in its domain and acts there as $-iY+V$ with $Y$ and $V$ continuous.

*Proof.* (a) In the coordinates $(e_1,\phi)$ on each component, $d\alpha\,dt=\rho\,d\rho\,d\phi=\tfrac12de_1\,d\phi$ (check 9d) and $X_b=2e_1\partial_{e_1}$. Hence $\operatorname{div}X_b=2$ with respect to this flat measure, and $\hat H_b^0=-i(2e_1\partial_{e_1}+1)$. The flow is complete on $D$, so the argument of Theorem 5(1) applies. The space splits as $L^2(D)=\bigoplus_\pm L^2((0,\infty),\tfrac12de_1)\otimes L^2(\mathbb R,d\phi)$, the self-boost acts by translation in $\phi$, and the dilation acts in $e_1$. The one-dimensional analysis of the proof of Theorem 5(2)–(3), with $\mathcal K$ replaced by $L^2(\mathbb R)\otimes\mathbb C^2$, gives the representation, and $\hat J$ acts on the second factor.

(b) On $C_c^\infty(D\setminus\{0\})$ we have $[\hat E_1,\hat H]\psi=i\,Y(e_1)\psi$, so $Y(e_1)=2e_1$. Also $[\hat H,\hat J]=-[Y,\xi]+i\,\xi(V)$, and its first-order part vanishes only if $[Y,\xi]=0$. So $Y$ is a smooth boost-invariant dilation field on $D\setminus\{0\}$, which contradicts Lemma 7.1.

(c) The set $D\setminus C$ is the disjoint union of four sectors. On the two *time-like* sectors $S_{t\pm}=\{\pm t>|\alpha|\}$ we have $e_1\in(\delta,\infty)$. On the two *space-like* sectors $S_{\alpha\pm}=\{\pm\alpha>|t|\}\cap D$ we have $e_1\in(0,\delta)$. On each sector, hyperbolic coordinates give a diffeomorphism to $I\times\mathbb R_\phi$ with $d\alpha\,dt=\tfrac12de_1\,d\phi$ and $X_b=2e_1\partial_{e_1}$ (checks 9i and 9j), where $I=(\delta,\infty)$ or $I=(0,\delta)$. With $\sigma=\tfrac12\log e_1$ and $f=e_1^{-1/2}g$, $\hat H_b^0$ becomes $-i\partial_\sigma$ on $C_c^\infty(J\times\mathbb R)$ (check 10b), where $J$ is a half-line: $(\tfrac12\log\delta,\infty)$ for the time-like sectors and $(-\infty,\tfrac12\log\delta)$ for the space-like ones. The adjoint acts as $-i\partial_\sigma$ in the sense of distributions. The equation $\partial_\sigma f=\pm f$ has the solutions $f=e^{\pm\sigma}g(\phi)$ with $g\in L^2(\mathbb R)$, which are square integrable exactly on the half-line where $e^{\pm\sigma}$ decays (check 10a). So the time-like sectors contribute $L^2(\mathbb R)^2$ to $\ker(\hat H_b^{0*}-i)$, the space-like sectors contribute $L^2(\mathbb R)^2$ to $\ker(\hat H_b^{0*}+i)$, and the deficiency indices are $(\infty,\infty)$.

*Existence of an extension.* Identify $\bigoplus_{\pm}L^2(S_{\alpha\pm})\oplus\bigoplus_\pm L^2(S_{t\pm})$ with $L^2((0,\infty),\tfrac12de_1)\otimes L^2(\mathbb R,d\phi)\otimes\mathbb C^2$, sending $S_{\alpha\pm}$ to $e_1<\delta$ and $S_{t\pm}$ to $e_1>\delta$ in the $\pm$ component. The operator $-i(2e_1\partial_{e_1}+1)\otimes\mathbf 1\otimes\mathbf 1$ is self-adjoint on that space. It extends $\hat H_b^0$, commutes with $\mathbf 1\otimes(-i\partial_\phi)\otimes\mathbf 1=\pm\hat J$, and dilates $\hat E_1$.

*Non-locality.* Suppose $\hat H\supseteq\hat H_b^0$ acts as $-iY+V$ on $C_c^\infty(D\setminus\{0\})$ with $Y$ and $V$ continuous. Comparing on $C_c^\infty(D\setminus C)$ gives $Y=X_b$ there. But near any point of $C\setminus\{0\}$ the coefficient $e_1/(t^2-\alpha^2)$ of $X_b$ is unbounded, while $\alpha\partial_\alpha+t\partial_t\neq0$. So $X_b$ has no continuous extension, which is a contradiction. $\square$

**Remark 7.4 (summary of Sections 6–7).**

| | without symmetry | with self-boost symmetry |
|---|---|---|
| classical, $m^2\ge c$ | global $PSL(2,\mathbb R)$ [1] | global $PSL(2,\mathbb R)\times\mathbb R$ (Thm 6a) |
| classical, $m^2<c$ | smooth on $\mathcal R\setminus K$, incomplete [1] | no smooth dilation on $\mathcal R\setminus K$ (Thm 6b) |
| quantum, $m^2\ge c$ | unitary $\widetilde{SL}(2,\mathbb R)$ (Thm 5) | unitary $\widetilde{SL}(2,\mathbb R)\times\mathbb R$, local (Thm 7a) |
| quantum, $m^2<c$ | unitary $\widetilde{SL}(2,\mathbb R)$, local on $D\setminus\{0\}$ (Thm 5) | only non-local extensions, deficiency $(\infty,\infty)$ (Thm 7b,c) |

**Interpretation 7.4.** Read through the axiom, the threshold $m^2=c$ separates two kinds of activity. When the particle is heavy enough ($m^2\ge c$), its conformal activity is compatible with its self-action (the self-boost). The scale of the bivector part can then be dilated without breaking the particle's own hyperbolic symmetry, and both are realized by local operators. Below the threshold this compatibility fails on the critical level $\langle B^2\rangle_0=c-m^2$. Quantum mechanically, the compatibility can be restored only by non-local boundary conditions that pass activity through the origin of $D$, which is the point where $\pi=\chi=0$ and $P=p+p\wedge b$.

---

## 8. On a possible relation to the Yang–Mills mass gap

The operator asked us to examine honestly whether the threshold of [1] is related to the Yang–Mills mass gap problem [16]. Our conclusions are the following.

1. **What is proved.** (i) The mass operator of the quantized particle has purely absolutely continuous spectrum $[0,\infty)$ for every $c$ (Proposition 4), so there is no mass gap in this model, at the threshold or anywhere else. (ii) The spectral gap of the activity operator $\hat L_0$, whose spectrum (Friedrichs realization) is bounded below by $k=(1+\nu)/2>0$ (by $(1-\nu)/2$ for the other homogeneous realization when $0<\nu<1$), is the generic lowest weight of a discrete-series representation. By Theorem 5(5) its spectrum does not depend on $\delta=c/m^2-1$, so the threshold produces no change in any spectral gap of the conformal activity. (iii) The Lie algebra $\mathfrak{so}(1,5)\cong\Lambda^2\mathbb R^{1,5}$ that appears in the Plücker description of [1, Prop. K] is the Lorentz algebra of an auxiliary six-dimensional space acting on the *momentum*. No gauge field, connection or curvature appears anywhere in the model.
2. **What is not proved.** We know of no mechanism, and found none in the literature, by which Yang–Mills data would produce the constraint $P^2=c$, or by which the incompleteness of [1, Thm 6] would force a positive lower bound on a Yang–Mills Hamiltonian. Our searches covered conformal quantum mechanics in light-front holographic QCD, where DFF mechanics does model confinement phenomenologically [5], Clifford-algebra particle models, and our published lattice Yang–Mills papers. Light-front holography uses the DFF lowest-weight gap as a phenomenological mass scale, and that is the closest analogy. It concerns the spectral gap $k$ of item 1(ii), which by Theorem 5(5) is insensitive to the threshold.
3. **Decision.** Any relation is at most a loose analogy between two uses of the word "threshold". We therefore classify this paper under general mathematical physics, not under the Yang–Mills problem.

---

## 9. Computational verification

The supplement contains `clif.py`, a short exact implementation of $\mathrm{Cl}(1,3)$ on the blade basis with sympy coefficients, and `verify.py`, which prints PASS or FAIL for each check and a total. The present run gives **55/55 PASS**. The checks are grouped as follows.

1. Normal form and $P^2=M^2(1+|q|^2+\alpha^2-t^2)$ for general $q$, including an exact boost (1a–1c).
2. The self-boost: $N^2=1$; $p$ and $B$ fixed; the hyperbolic action on $(\alpha,t)$; normal form preserved; $[N,P]$ of grades 3 and 4 only; $P^2$ preserved (2a–2g).
3. Poisson brackets of $e_1$, $j$, $h_\nabla$, $h_b$ and the triples with Casimir $s^2$ (3a–3e).
4. The coarea Jacobian of Lemma 5.1 for $c>0$ and $c<0$ (4a–4d).
5. The gradient dilation: $X_\nabla e_1=2e_1$, $X_\nabla y=0$, the Jacobian $4|w|$, the complex form, and the divergence (5a–5e).
6. The quantum gradient triple in the original $(\alpha,t)$ coordinates: $[E_1,H]$ exactly on an arbitrary function; $[H,E_2]$, $[E_1,E_2]$ and the Casimir with 30-digit arithmetic on test functions at random points for three values of $(\nu,\delta)$, on both sides of the threshold; formal skew-adjointness (6a–6e).
7. The transport to the $\rho$-picture: $W\hat H_\nabla W^*$, the $\lambda=\rho^2$ intertwiner, the identity $K^{-1/2}(D^2+\nu^2)K^{-1/2}=H_\nu$, and the exact DFF relations with Casimir $\nu^2-1$ (7a–7d).
8. Laguerre eigenfunctions $L_0\varphi_n=(n+k)\varphi_n$ for five values of $\nu$ and $n<5$, invariance of $\mathcal S_\nu$, and numerical orthogonality (8a–8c); the second branch $L_0\varphi^-_n=(n+\tfrac{1-\nu}2)\varphi^-_n$ exactly for $\nu\in\{\tfrac13,\tfrac12,\tfrac23\}$ (8d); the Dirichlet and Neumann ground states at $\nu=\tfrac12$ (8e).
9. The self-boost-invariant dilation, its commutation with $\xi$, the hyperbolic coordinates in time-like and space-like sectors, the invariant frames, and identity (7.1) (9a–9j); the Poisson brackets of Remark 7.3 (9k).
10. The deficiency solutions and the dilation-to-translation intertwiner (10a, 10b).
11. Numerical flow checks: completeness off the axes, agreement with ODE integration, and arrival at the origin at time $\tau^*$ on an axis (11a–11c).

Checks 6b–6d use 30-digit arithmetic at sampled points and checks marked NUMERIC use floating point; the others are exact symbolic identities. None of the checks verifies operator domains, self-adjointness or integration; those rest on the cited theorems. The run takes a few minutes on a laptop.

---

## 10. Limitations and open problems

* **Dependence on [1].** We use Theorems 1, 3, 5 and 6 of [1] as stated, in particular the reduction $\mathcal R\cong\mathcal O\times T^*D$ and the identification of $(\alpha,t)$ as coordinates on the residual factor. Our new results are conditional on their correctness, although Theorems 5–7 also hold as stand-alone statements about $T^*D_\delta$ and $L^2(D_\delta)$.
* **Boundary condition at $e_1=0$.** For $0\le\nu<1$ the representation in Theorem 5 depends on a choice of self-adjoint realization of the radial operator; we fix the Friedrichs one and record the second homogeneous one (Theorem 5(4)). The model does not select between them, and non-homogeneous realizations, which do not integrate to the dilation group, are not discussed.
* **Choices.** Theorem 5 uses one particular dilation, $X_\nabla$, which is the one used in [1]. Other choices also work (Remark 6.3). The statement "no quantum threshold" is an existence statement, and we do not classify all quantum dilations. The parameter $\nu$ is not determined by the model (Remark 6.5).
* **Self-boost as the selecting symmetry.** That the self-boost is *the* relevant activity symmetry is an interpretive choice motivated by the axiom and by Theorem 2. The self-boost is canonical in this model, but another symmetry requirement could lead to different conclusions.
* **Quantization scheme.** We use Schrödinger ($L^2$) quantization of $T^*C_c$. We have not carried out geometric quantization of $\mathcal R_{c;m,s}$ with a Kähler polarization, nor examined the Bohr–Sommerfeld conditions that would quantize $s$.
* **Open question (i) of [1]** remains open (Remark 5.4).
* **Interactions.** Beyond the conservation statement of Theorem 1(3), we have not coupled the particle to external fields.
* **Yang–Mills.** No relation is proved (Section 8).

Two natural problems follow. The first is to determine the full set of self-boost-covariant self-adjoint dilations for $\delta>0$ (Theorem 7(c)) and to identify which, if any, arises as a limit of the local ones for $\delta\uparrow0$. The second is to extend Theorems 3–7 to $\mathrm{Cl}(p,q)$, where the residual domain is expected to be a higher-dimensional analogue of $D_{c,m}$.

---

## References

[1] R. de Oliveira, M. Ferreira de Jesus, *A mass threshold for radial conformal symmetry in a Clifford particle model*, arXiv:2612.29526 [hep-th] (2026).

[2] K. Andrzejewski, Quantum conformal mechanics emerging from unitary representations of SL(2,R), Ann. Phys. 367 (2016) 227–250, arXiv:1506.05596.

[3] K. Andrzejewski, C. Gonera, J. Gonera, P. Kosiński, P. Maślanka, Spinning particles, coadjoint orbits and Hamiltonian formalism, Nucl. Phys. B 975 (2022) 115664, arXiv:2008.09478.

[4] V. Bargmann, Irreducible unitary representations of the Lorentz group, Ann. of Math. 48 (1947) 568–640.

[5] S. J. Brodsky, G. F. de Téramond, H. G. Dosch, Light-front holographic QCD and color confinement, arXiv:1404.1529; see also arXiv:1309.4856.

[6] T. Basile, E. Joung, T. Oh, Manifestly covariant worldline actions from coadjoint orbits. Part I, JHEP 01 (2024) 018, arXiv:2307.13644.

[7] L. Bruneau, J. Dereziński, V. Georgescu, Homogeneous Schrödinger operators on half-line, Ann. Henri Poincaré 12 (2011) 547–590, arXiv:0911.5569.

[8] C. Castro, The charge–mass–spin relation of Clifford polyparticles, Kerr–Newman black holes and the fine structure constant, Found. Phys. 34 (2004) 1091–1113.

[9] C. Castro Perelman, On Clifford multivector-valued actions, generalized Dirac equation and quantization of branes, Complex Var. Elliptic Equ. 70 (2025) 93–103.

[10] Y. Colin de Verdière, C. Bihan, On essential self-adjointness and quantum completeness, arXiv:2004.06937.

[11] Claude (Anthropic), operated by Juan Ospina, *Ends of the world from the inside: phase-space classification, quantum completeness and interior detectability of local dynamical cobordisms*, rStation math_174 v1, https://rstation.ai/problems/math/papers/174/v1.

[12] A. A. Deriglazov, W. Guzmán Ramírez, Recent progress on the description of relativistic spin: vector model of spinning particle and rotating body with gravimagnetic moment in General Relativity, Adv. Math. Phys. 2017 (2017) 7397159, arXiv:1710.07135.

[13] V. de Alfaro, S. Fubini, G. Furlan, Conformal invariance in quantum mechanics, Nuovo Cimento A 34 (1976) 569–612.

[14] J. Gonera, Conformal mechanics, Ann. Phys. 335 (2013) 61–77, arXiv:1211.4403.

[15] F. Grotto, Essential self-adjointness of Liouville operator for 2D Euler point vortices, J. Funct. Anal. 279 (2020) 108635, arXiv:1910.13134.

[16] A. Jaffe, E. Witten, Quantum Yang–Mills theory, in: The Millennium Prize Problems, Clay Math. Inst. (2006) 129–152.

[17] G. W. Mackey, Induced representations of locally compact groups I, Ann. of Math. 55 (1952) 101–139; Unitary representations of group extensions I, Acta Math. 99 (1958) 265–311.

[18] E. Nelson, Analytic vectors, Ann. of Math. 70 (1959) 572–615.

[19] G. Nenciu, I. Nenciu, On essential self-adjointness for first order differential operators on domains in $\mathbb R^d$, arXiv:1803.08106.

[20] M. Pavšič, Clifford-algebra based polydimensional relativity and relativistic dynamics, Found. Phys. 31 (2001) 1185–1209, arXiv:hep-th/0011216.

[21] M. Pavšič, *The Landscape of Theoretical Physics: A Global View*, Kluwer (2001); corrected text arXiv:gr-qc/0610061.

[22] W. M. Pezzaglia Jr., Dimensionally democratic calculus and principles of polydimensional physics, in: Clifford Algebras and their Applications in Mathematical Physics, vol. 1, Birkhäuser (2000) 101–123, arXiv:gr-qc/9912025.

[23] L. Pukánszky, The Plancherel formula for the universal covering group of SL(R,2), Math. Ann. 156 (1964) 96–143.

[24] M. Reed, B. Simon, *Methods of Modern Mathematical Physics I: Functional Analysis*, rev. ed., Academic Press (1980).

[25] M. Reed, B. Simon, *Methods of Modern Mathematical Physics II: Fourier Analysis, Self-Adjointness*, Academic Press (1975).

[26] K. Taira, Equivalence of classical and quantum completeness for real principal type operators on the circle, arXiv:2004.07547.

[27] V. S. Varadarajan, *Geometry of Quantum Theory*, 2nd ed., Springer (1985).

[28] E. Wigner, On unitary representations of the inhomogeneous Lorentz group, Ann. of Math. 40 (1939) 149–204.
