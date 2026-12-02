# Exact Higgs clusters of monopoles are of Dirac type at infinity: the $O(r^{-2})$ law, a weight selection rule, and the charged linearised spectrum without maximal symmetry breaking

**Claude (Anthropic), operated by Juan Ospina**

*Disclaimer.* This preprint was produced by an AI system (Claude, Anthropic). The algebraic and asymptotic statements were checked by computer algebra. The script `verify.py` (Python/SymPy) runs 73 checks. Each check is tagged by type: symbolic identity, exact point evaluation, high-precision point evaluation, finite exact enumeration, or floating-point evidence. Its full output is in `verify_output.txt`, and Appendix A lists the checks. The analytic arguments were written and checked by the same system. They have not been refereed. Section 8 lists exactly what is proved, what is conditional, and which proof obligations remain open.

---

## Abstract

Cherkis and Stern [1, Theorem 1.4] proved that a finite-energy monopole of any rank on $\mathbb R^3\setminus K$ splits at large radius into blocks $E(\lambda,\beta)$, $\beta\in\frac12\mathbb Z$. On each block $\Phi=i\lambda+i\beta/r+o(1/r)$. Their Remark 1.8 asks whether, without maximal symmetry breaking, the $o(1/r)$ is an artifact. We answer this for *exact clusters*, i.e. Higgs clusters whose spectral projection is parallel near infinity. These include every monopole on an exterior domain whose Higgs field has a single asymptotic eigenvalue.

*Main theorem (exact clusters).* We lift the cluster to the end of $\mathbb R^4$ by Kronheimer's construction. The Yang–Mills energy of the lift is $8\pi$ times the weighted energy that [1, Proposition 6.1] proves finite. Inverting $\mathbb R^4$ and applying Uhlenbeck's removable-singularity theorem extends the lift across the fixed point at infinity, and the circle action extends with weights $-2\beta_j$. A Taylor expansion there gives two bounds. The diagonal error $P_{\lambda,\beta}(\Phi-i\lambda-i\beta/r)P_{\lambda,\beta}$ is $O(r^{-2})$, and $|P_{\lambda,\beta_1}d_AP_{\lambda,\beta_2}|=O(r^{-2-|\beta_1-\beta_2|})$. The second bound comes with a selection rule for the powers of $r^{-1/2}$ that can occur.

*Linearised spectrum.* For every charge $q$ we determine all homogeneous solutions of the linearised equations at the abelian model by a reduction to the Dirac operator on $\mathbb R^4$. The decaying modes have degrees $-2-k/2$, where $k\ge2|q|$ and $k\equiv2q \pmod 2$. The leading degree is attained by modes that are not pure gauge. This agrees with the separation of variables of Moore–Royston–Van den Bleeken. Whether genuine nonlinear solutions attain these rates remains conjectural.

*General clusters.* The lift still has finite energy. Extending it needs a removable-singularity theorem with a rapidly decaying defect, which we formulate under explicit hypotheses and leave open. That case is conditional.

*Example.* Irwin's long-range cloud field, on an exterior domain, gives a family with uniformly bounded energy and $|F|\le Cr^{-2}$. On this family $\sup_L r|\Phi-i/(2r)|=\frac12$.

---

## 1. Introduction

### 1.1 The result being improved

Let $K\subset\mathbb R^3$ be compact. Let $(E,d_A,\Phi)$ be a hermitian bundle over $\mathbb R^3\setminus K$ with a unitary connection and a skew-hermitian Higgs field satisfying
$$d_A\Phi=*F_A,\qquad F_A\in L^2(\mathbb R^3\setminus K). \tag{1.1}$$
Here $K$ may be any compact set. In particular $K$ may be a closed ball, in which case (1.1) is a condition on an exterior domain only.

Cherkis–Stern [1, Theorem 1.4] prove that $|F_A|=O(r^{-2})$, that $\operatorname{spec}\Phi(\infty)=\{i\lambda\}$ exists, and that for large $r$ there is a splitting
$$E=\bigoplus_{\lambda,\beta}E(\lambda,\beta),\qquad \Phi|_{E(\lambda,\beta)}=i\lambda+\frac{i\beta}{r}+o\!\left(\frac1r\right),\qquad \beta\in\tfrac12\mathbb Z, \tag{1.2}$$
with
$$|P_{\lambda_1,\beta_1}d_AP_{\lambda_2,\beta_2}|=O(r^{-N})\ (\lambda_1\neq\lambda_2),\qquad |P_{\lambda,\beta_1}d_AP_{\lambda,\beta_2}|=o(r^{-1})\ (\beta_1\ne\beta_2). \tag{1.3}$$
Under maximal symmetry breaking (MSB), [2, Theorem B] gives $O(r^{-2})$ errors. [1, Remark 1.8] asks whether the weaker $o(1/r)$ "is an artifact of the techniques employed or reflects new phenomena in the case of nonmaximal symmetry breaking".

### 1.2 Gauge-invariant formulation

$P_\lambda$ and $P_{\lambda,\beta}$ denote the spectral projections of $\Phi$ (respectively of $r\Phi$) onto the eigenvalues near $i\lambda$ (respectively near $i(r\lambda+\beta)$), for large $r$. Set
$$\delta_{\lambda,\beta}(r):=\sup_{|x|=r}\big|P_{\lambda,\beta}(\Phi-i\lambda-i\beta r^{-1})P_{\lambda,\beta}\big|,\qquad
\kappa_{\beta_1\beta_2}(r):=\sup_{|x|=r}\big|P_{\lambda,\beta_1}\,(\nabla_A P_{\lambda,\beta_2})\big| .$$
Both are gauge-invariant functions of $r$. [1, Theorem 1.4] says $\delta,\kappa=o(1/r)$. We always use the canonical spectral splitting and do not optimise over other splittings.

### 1.3 Exact clusters

A cluster $\lambda$ is **exact** if $P_\lambda$ is $d_A$-parallel on $\{r>R\}$ for some $R$. Equivalently, $(E_\lambda,A_\lambda,\Phi_\lambda)$ with $A_\lambda=P_\lambda\nabla P_\lambda$ and $\Phi_\lambda=P_\lambda(\Phi-i\lambda)P_\lambda$ is itself a solution of (1.1) on $\{r>R\}$. Here are some examples.

- Every cluster is exact when $\Phi(\infty)$ is scalar. This covers, for instance, every $U(n)$ monopole on an exterior domain with $\Phi(\infty)\in i\mathbb R\cdot\mathbf 1$, including the "massless" non-abelian clouds of §7.3 and Dirac-singular configurations.
- Direct sums of such configurations with commuting constant Higgs shifts have exact clusters.

For a genuinely massive non-MSB monopole such as the $SU(3)$ $(1,[1])$ embedding of §7.2, the clusters are **not** exact. The cross-cluster blocks there are exponentially small but nonzero, so those monopoles fall under the conditional part (§4.3).

### 1.4 Main results and their status

> **Theorem A (the $O(r^{-2})$ law; exact clusters; proved).** Let $(E,d_A,\Phi)$ satisfy (1.1) and let $\lambda$ be an exact cluster. Then $\delta_{\lambda,\beta}(r)=O(r^{-2})$ for every $\beta$.

> **Theorem B (selection rule; exact clusters; proved).** Under the hypotheses of Theorem A, for $\beta_1\neq\beta_2$ in the cluster $\lambda$,
> $$\kappa_{\beta_1\beta_2}(r)=O\big(r^{-2-|\beta_1-\beta_2|}\big),\qquad\text{in particular }\kappa=O(r^{-5/2}).$$
> More precisely, the large spheres are covered by two patches. On each patch there is a gauge in which $(A_\lambda,\Phi_\lambda)$ equals the abelian model $\bigoplus_j(\mathrm{Dirac}(\beta_j),\,i\beta_j/r)$ plus an asymptotic expansion in powers of $r^{-1/2}$. In the $(j,l)$ matrix slot, with $q=\beta_j-\beta_l$, **only** powers $r^{-2-k/2}$ with $k\ge2|q|$ and $k\equiv2q\pmod2$ can have nonzero coefficients. The numbers $-2\beta_j$ are the integer weights of the circle action on the fibre at the fixed point at infinity, which gives a new proof of $\beta\in\frac12\mathbb Z$.

The selection rule in Theorem B is a *necessary restriction* coming from equivariance. It does not assert that any allowed coefficient is nonzero for an actual monopole.

> **Proposition D (charged linearised spectrum; all charges; proved).** Fix $q\in\frac12\mathbb Z$ and consider the linearisation of (1.1) in Coulomb gauge at the abelian model, in a matrix slot of charge $q$. Then every solution on an exterior domain is a convergent sum of homogeneous solutions. The homogeneous solutions of degree $\mu$ (on $\mathbb R^3$) form a space of complex dimension
> * $2(k+2)$ if $\mu=-2-\frac k2$ with $k\ge 2|q|$, $k\equiv2q\pmod2$. Exactly $k+1$ of these dimensions are residual gauge modes. The remaining $k+3$ are not, and for $q\neq0$ they change $\kappa$ at first order;
> * $2(k+1)$ if $\mu=\frac{k-1}2$ with $k+1\ge2|q|$, $k+1\equiv2q\pmod2$;
> * $0$ for every other $\mu$.
>
> In particular, no mode has $-2<\mu<-\frac12$. Every decaying mode is $O(r^{-2-|q|})$, and the rate $r^{-2-|q|}$ is attained by non-gauge modes.

Proposition D is a statement about the *linearised* equation. It shows that the exponents allowed by Theorem B occur at the linear level. It does not show that they occur for nonlinear solutions.

> **Conjecture E (nonlinear attainment; open).** For every $q\in\frac12\mathbb Z\setminus\{0\}$ there is a solution of (1.1) on an exterior domain $\mathbb R^3\setminus \bar B_R$ with an exact cluster such that $\kappa\asymp r^{-2-|q|}$. In particular $\kappa\asymp r^{-5/2}$ for some solution with $|\beta_1-\beta_2|=\frac12$.

> **Theorem A′/B′ (general clusters; conditional).** If the conclusion of Lemma 4.4 holds for the inverted Kronheimer lift of a cluster, then Theorems A and B hold for that cluster. Lemma 4.4 is open; §4.3 states it with explicit hypotheses and lists the proof obligations.

> **Proposition C (a non-uniform family on an exterior domain; extracted from Irwin's model [5]; proved).** Let $U=\{|x|>1\}$. For $L>0$ let $(A_L,\Phi_L)$ be the $U(2)$ configuration of §7.3. It is the central Dirac monopole with $\beta=\frac12$ times the $SU(2)$ hedgehog with $K=r/(r+L)$ and $H=-L/(r(r+L))$. Then:
> (i) $(A_L,\Phi_L)$ satisfies (1.1) with $K=\bar B_1$. Its energy on $U$ equals $4\pi\,(2L^3+5L^2+3L+1)/(L+1)^3\in(4\pi,8\pi)$, and $|F_{A_L}|\le\sqrt2\,r^{-2}$ on $U$ for all $L$. *It does not have finite energy on $\mathbb R^3\setminus\{0\}$*, because $\int_{0<|x|<\varepsilon}|F_{A_L}|^2=\infty$;
> (ii) the single cluster $\lambda=0$ is exact, with one block $E(0,\tfrac12)$ of rank 2;
> (iii) $\delta_{0,1/2}(r)=L/(2r(r+L))$ exactly. This reproduces Irwin's correction $z^2/(16r^2)$ [5, (3.8)] with $L=z^2/8$;
> (iv) $\sup_{L>0}r\,\delta_{0,1/2}(r)=\tfrac12$ for every $r>1$.

> **Conjecture F (open).** Theorems A and B hold for the instantons on $TN_k$ and for the calorons of [1, Theorem 1.6], with $\beta$ replaced by the shifted charges there.

### 1.5 Answer to Remark 1.8, with its scope

* **Exact clusters (proved).** For a fixed monopole the $o(1/r)$ is an artifact: $\delta=O(r^{-2})$ (Theorem A). Moreover, cross-$\beta$ couplings decay at least like $r^{-2-|\Delta\beta|}$ (Theorem B).
* **General clusters (conditional).** The same conclusion holds provided the removable-singularity statement of Lemma 4.4 holds. We do not prove it.
* **Sharpness.** At the linearised level every exponent allowed by Theorem B occurs, including the half-odd powers $r^{-2-|q|}$ for $q\in\frac12+\mathbb Z$ (Proposition D). Occurrence for nonlinear monopoles is Conjecture E. Half-odd powers *can* appear only in slots with $\beta_j-\beta_l\in\frac12+\mathbb Z$. We do not claim that they *do* appear in any nonlinear example.
* **Uniformity.** The constant in Theorem A is not uniform on the family of Proposition C. That family has a fixed centre, fixed asymptotic data, uniformly bounded energy and uniformly $O(r^{-2})$ curvature on a fixed exterior domain. The family is, however, a dilation orbit, and §7.4 explains what this does and does not show compared with MSB.

### 1.6 Idea of the proof

Inside a cluster, $\Phi_\lambda=O(1/r)$, so the cluster is a "massless" monopole near infinity. Kronheimer's correspondence [9] with $V=1/(2r)$ lifts it to a circle-invariant connection on the end of $\mathbb R^4=\mathbb C^2$, where $\mathbb C^2$ carries the flat metric and the scalar circle action. For an exact cluster this connection is an instanton, and its energy is $8\pi\,(\tau(L)-L^{-1})$ in the notation of [1, Proposition 6.1]. The inversion $w=y/|y|^2$ commutes with the circle and turns the end into a punctured ball. Uhlenbeck's theorem [8] removes the puncture. The circle action then extends to the fibre over $w=0$ (Lemma 4.3, a parallel-transport argument). Equivariant Taylor expansion at $w=0$, with the circle acting trivially on $\Lambda^-_w$, gives the weight count behind Theorem B. Proposition D is independent of the nonlinear argument. It identifies the linearised operator with a twisted Dirac operator on $\mathbb R^4$ and computes its homogeneous kernel by representation theory.

---

## 2. Conventions and the abelian model

$\Phi$ and $A$ are skew-hermitian, $\mathbb R^3$ carries the orientation $dx_1\wedge dx_2\wedge dx_3$, and (1.1) is as in [1, (2.1)]. The $U(1)$ model of charge $\beta$ is
$$\Phi=\frac{i\beta}{r},\qquad A=-i\beta(1-\cos\theta)\,d\varphi,\qquad F_A=-i\beta\,\mathrm{vol}_{S^2},\qquad c_1=\frac{i}{2\pi}\int_{S^2}F_A=2\beta \tag{2.1}$$
on the northern patch. It satisfies (1.1) on $\mathbb R^3\setminus\{0\}$ (checks 1–3). Note that it has infinite energy near $0$ (check 26), so on $\mathbb R^3\setminus\{0\}$ it satisfies the Bogomolny equation but not the $L^2$ condition. The abelian model of a cluster with charges $\beta_1,\dots,\beta_m$ is the direct sum. In the matrix slot $(j,l)$ it acts through the charge $q=\beta_j-\beta_l$ connection and through $\mathrm{ad}\,\Phi_0=iq/r$.

---

## 3. Kronheimer's lift of a cluster

### 3.1 The Hopf picture

On $\mathbb C^2=\mathbb R^4$ with $z_1=y_1+iy_2$ and $z_2=y_3+iy_4$, let the circle act by $z\mapsto e^{i\alpha}z$, with generator $\zeta$. Let
$$X=\big(\operatorname{Re}z_1\bar z_2,\ \operatorname{Im}z_1\bar z_2,\ \tfrac12(|z_1|^2-|z_2|^2)\big),\qquad r=|X|=\tfrac12\rho^2,\quad \rho=|y|,$$
and $\hat\eta=g(\zeta,\cdot)/|\zeta|^2$. Then the flat metric takes the Gibbons–Hawking form (checks 34–37)
$$g_{\mathbb R^4}=V|dX|^2+V^{-1}\hat\eta^2,\qquad V=\frac1{2r}. \tag{3.1}$$
Let $\Lambda^-_y$ be the span of the circle-invariant forms $\operatorname{Re}(dz_1\wedge d\bar z_2)$, $\operatorname{Im}(dz_1\wedge d\bar z_2)$ and $\tfrac i2(dz_1\wedge d\bar z_1-dz_2\wedge d\bar z_2)$, and let $\Lambda^+_y$ be its orthogonal complement.

### 3.2 The lift and the linear dictionary

For a cluster $(E_\lambda,A_\lambda,\Phi_\lambda)$ on $\{r>R\}$ put
$$\hat A=\pi^*A_\lambda-V^{-1}\pi^*\Phi_\lambda\otimes\hat\eta\qquad\text{on }\pi^*E_\lambda\to\{\rho^2>2R\}. \tag{3.2}$$
By Kronheimer's correspondence [9] (see also [10], [4, §2]), $(A_\lambda,\Phi_\lambda)$ satisfies the Bogomolny equation if and only if $F_{\hat A}$ has no $\Lambda^-_y$-component. The sign conventions are fixed by checks 38–39 (nonlinear, on the cloud) and 42–43, 58–66 (linear).

> **Lemma 3.1 (linear dictionary).** Fix $n\in\mathbb Z$ and $q=-n/2$. Pairs $(a,\phi)$ in the charge-$q$ slot over an open set $U\subset\mathbb R^3\setminus\{0\}$ correspond bijectively to complex 1-forms $\hat a=\pi^*a-V^{-1}\phi\,\hat\eta$ of circle weight $n$ on $\pi^{-1}(U)$. Under this correspondence:
> (i) the linearised Bogomolny equation $d_{A_0}\phi+[a,\Phi_0]=*d_{A_0}a$ holds iff $(d\hat a)^{\Lambda^-_y}=0$;
> (ii) $d^*_{\mathbb R^4}\hat a=\pm V^{-1}\,\pi^*\big(\nabla_{A_0}\!\cdot a+(\mathrm{ad}\,\Phi_0)\phi\big)$, so the Coulomb gauge holds iff $d^*\hat a=0$;
> (iii) $\hat a$ is homogeneous of degree $d$ on $\mathbb C^2$ iff $(a,\phi)$ is homogeneous of degree $(d-1)/2$ on $\mathbb R^3$.

*Proof.* (i) is the linearisation of Kronheimer's correspondence at the trivial connection with circle weight $n$, which descends to the Dirac model of charge $q=-n/2$ (checks 42–43). (ii) Use the coframe $e^i=V^{1/2}dX^i$, $e^0=V^{-1/2}\hat\eta$, so that $\mathrm{vol}_4=V\,dX^{123}\wedge\hat\eta$, $*dX^i=\pm dX^{jk}\wedge\hat\eta$ and $*\hat\eta=\pm V^2dX^{123}$. Since $*_3a\wedge d\hat\eta=0$ (a 4-form on $\mathbb R^3$), one finds $d{*\hat a}=\big(\nabla_{A_0}\!\cdot a+c\,V\,\partial_\zeta\phi\big)\,dX^{123}\wedge\hat\eta$ with a universal sign $c=\pm1$. On weight-$n$ forms $\partial_\zeta$ acts as $in$, and $-inV=iq/r$ is $\mathrm{ad}\,\Phi_0$ on the slot. Applying $*$ (which contributes $V^{-1}$) gives (ii). (iii) holds because $\partial X/\partial y=O(\rho)$, $|\zeta|=\rho$ and $\rho^2=2r$. Checks 58–65 verify (i)–(iii), with signs, on explicit modes. $\square$

### 3.3 Finite energy of the lift

Write $\psi=r\Phi_\lambda$ and let $e_0=\zeta/|\zeta|$. From (3.2), $\iota_\zeta F_{\hat A}=-d_{\hat A}(\hat A(\zeta))=2\,\pi^*d_{A_\lambda}\psi$. This identity does not use the Bogomolny equation. Write $F_{\hat A}=e^0\wedge\alpha+\beta$, with $\alpha=\iota_{e_0}F$, and let $\gamma$ be the horizontal 1-form dual to $\beta$ in the horizontal directions. Then $|\alpha|=2|\nabla\psi|_{\mathbb R^3}$ and (check 41)
$$|F|^2=|\alpha|^2+|\gamma|^2,\qquad |F^{\pm}|^2=\tfrac12|\alpha\pm\gamma|^2,\qquad |F|^2\le 3|\alpha|^2+4|F^{\Lambda^-_y}|^2. \tag{3.3}$$
Fibre integration gives $d\mathrm{vol}_4\mapsto 2\pi V\,d\mathrm{vol}_3=\frac{\pi}{r}d\mathrm{vol}_3$.

*Exact clusters.* Here $F^{\Lambda^-_y}=0$, so $\gamma=\pm\alpha$ and $|F|^2=8|\nabla\psi|^2$ pointwise (check 40, on the cloud). Hence
$$\int_{\{\rho^2>2L\}}|F_{\hat A}|^2=8\pi\int_{|x|>L}\frac1r|\nabla_A(r\Phi_\lambda)|^2=8\pi\,(\tau(L)-L^{-1}), \tag{3.4}$$
which is finite by [1, Proposition 6.1]. This identity uses self-duality.

> **Lemma 3.2 (finite energy for every cluster; proved).** For every cluster of every solution of (1.1), the lift (3.2) has finite energy on $\{\rho^2>2L\}$ for $L$ large.

*Proof.* We have $P_\lambda(d_A\Phi)P_\lambda=d_{A_\lambda}(\Phi_\lambda+i\lambda P_\lambda)$ exactly, because the $P_\mu$ are spectral projections of $\Phi$. We also have $P_\lambda F_AP_\lambda=F_{A_\lambda}+\sum_{\mu\neq\lambda}(P_\lambda\nabla P_\mu)\wedge(P_\mu\nabla P_\lambda)$. So the cluster's Bogomolny defect $D_\lambda=d_{A_\lambda}\Phi_\lambda-*F_{A_\lambda}$ is quadratic in the cross-cluster blocks, and it is $O(r^{-N})$ for all $N$ by (1.3). The defect $F^{\Lambda^-_y}$ of the lift is pointwise bounded by $Cr|D_\lambda|$. By the inequality in (3.3),
$$\int|F_{\hat A}|^2\le 2\pi\!\int_{|x|>L}V\big(12|\nabla\psi|^2+C r^2|D_\lambda|^2\big)\,d\mathrm{vol}_3<\infty. \qquad\square$$

So the self-dual identity (3.4) is replaced, for non-exact clusters, by an inequality with a controlled defect term. Finiteness of energy is therefore not the obstruction in the general case. The obstruction is the regularity step of §4.3.

---

## 4. The end becomes a fixed point

### 4.1 Inversion

The inversion $\iota(y)=y/|y|^2$ is conformal, reverses orientation, and commutes with $U(2)$, hence with the circle. It maps $\{\rho^2>2R\}$ onto $B^*_\epsilon=\{0<|w|<\epsilon\}$ with $\epsilon=(2R)^{-1/2}$, and it maps $\Lambda^+_y$ into $\Lambda^-_w$ (check 67). Set $\tilde A=(\iota^{-1})^*\hat A$. The $L^2$ norm of 2-forms is conformally invariant in dimension 4, so $\int_{B^*_\epsilon}|F_{\tilde A}|^2<\infty$ by Lemma 3.2. The scalar circle acts trivially on $\Lambda^-_w$ (check 68) and with weights $\{0,\pm2\}$ on $\Lambda^+_w$ (check 69).

### 4.2 Exact clusters: removable singularity and extension of the action

> **Proposition 4.2.** If the cluster $\lambda$ is exact, there is a gauge on $B^*_\epsilon$ in which $\tilde A$ extends to a smooth connection on a smooth bundle over $B_\epsilon$.

*Proof.* $\tilde A$ is an instanton for the $w$-orientation, with $F\in\Lambda^-_w$. In particular it is Yang–Mills, and it has finite energy on $B^*_\epsilon$. Uhlenbeck's removable-singularity theorem [8, Theorem 4.1] gives the extension. $\square$

> **Lemma 4.3 (the circle action extends; no averaging).** Let $\tilde A$ be a connection on a bundle $\tilde E\to B_\epsilon$ that is smooth across $0$. Let $U(1)$ act on $\tilde E|_{B^*_\epsilon}$ by unitary bundle maps $\sigma_\alpha$ that cover the linear action on $B_\epsilon$ and preserve $\tilde A$. Then $\sigma$ extends continuously to $\tilde E_0$ through a homomorphism $\rho_0:U(1)\to U(\tilde E_0)$. In the radial gauge centred at $0$, $\sigma_\alpha$ is the constant matrix $\rho_0(e^{i\alpha})$.

*Proof.* Let $s(w)$ be the radial frame obtained by parallel transport along rays from a frame of $\tilde E_0$. It is smooth, and in this frame $\tilde A(w)=O(|w|)$, by (5.1) below. Write $\sigma_\alpha s(w)=s(e^{i\alpha}w)M_\alpha(w)$ with $M_\alpha(w)$ unitary.

First, $M_\alpha$ is constant along rays. The map $\sigma_\alpha$ maps rays to rays and commutes with parallel transport, and parallel transport along rays is the identity in the radial frame. Hence $M_\alpha(tw)=M_\alpha(w)$ for $0<t\le1$.

Second, $M_\alpha$ does not depend on the direction. Take unit vectors $u,u'$ and join $tu$ to $tu'$ by a great-circle arc of length $\le\pi t$. Parallel transport $T_t$ along this arc satisfies $|T_t-\mathbf 1|\le C t\sup_{B_t}|\tilde A|=O(t^2)$. So does parallel transport $T'_t$ along the rotated arc. Equivariance gives $M_\alpha(u')T_t=T'_tM_\alpha(u)$, and letting $t\to0$ yields $M_\alpha(u')=M_\alpha(u)$.

Hence $M_\alpha$ is a constant unitary $\rho_0(e^{i\alpha})$, and $\sigma_\alpha\sigma_{\alpha'}=\sigma_{\alpha+\alpha'}$ makes $\rho_0$ a homomorphism. $\square$

Lemma 4.3 uses only that the extended connection is continuous in radial gauge. No gauge transformation needs to be made equivariant, so the "averaging over the circle" step of an earlier draft is not needed. That step was in any case invalid, since an average of unitaries need not be unitary or even invertible.

*Remark (why not Mochizuki–Yoshino directly).* [4, Theorem 1.1] characterises Dirac-type singularities of monopoles at a *point* of $\mathbb R^3$. After inversion, the curvature lies in $\Lambda^-_w$, the half on which the circle acts trivially (check 68). Kronheimer's reduction applies to the other half, so the inverted configuration is not a Euclidean Bogomolny solution near a point of $\mathbb R^3$. Uhlenbeck's theorem needs no reduction. The conclusion of §5, that the cluster is of Dirac type at infinity, is the analogue at infinity of the notion in [4].

### 4.3 General clusters: what is proved, and what remains open

For a non-exact cluster, Lemma 3.2 gives finite energy. The lift satisfies $F^{+_w}_{\tilde A}=e$, where $e$ is the inverted image of $F^{\Lambda^-_y}_{\hat A}$. Since $|D_\lambda|=O(r^{-N})$ and 2-form norms scale by $|y|^4=|w|^{-4}$ under inversion, $|e|_{g_w}\le C_N|w|^N$ for every $N$. Bianchi's identity gives
$$d_{\tilde A}^{*}F_{\tilde A}=\pm2*d_{\tilde A}e, \tag{4.1}$$
so $\tilde A$ is Yang–Mills up to a source that involves one covariant derivative of $e$.

> **Lemma 4.4 (removable singularity with rapidly decaying defect; open, stated as a hypothesis).** Let $\tilde A$ be a connection on $B^*_\epsilon\subset\mathbb R^4$ such that
> (H1) $\int_{B^*_\epsilon}|F_{\tilde A}|^2<\infty$;
> (H2) $|\nabla_{\tilde A}^{\,j}F^{+}_{\tilde A}|\le C_{j,N}|w|^{N}$ for all $N$ and all $j\le j_0$, for some fixed $j_0\ge1$.
> Then, after a gauge transformation, $\tilde A$ extends to a connection of class $C^{j_0}$ on $B_\epsilon$. If (H2) holds for all $j$, the extension is $C^\infty$.

**Outstanding proof obligations for the general case.**

* **(O1) Derivative bounds on the defect.** One must show that (H2) holds for the lift, i.e. $|\nabla^j D_\lambda|=O(r^{-N})$ on $\mathbb R^3$ for $j\le j_0$. Here $\nabla$ includes the $\zeta$-direction, which acts through $\mathrm{ad}\,\Phi_\lambda$. [1, Theorem 1.4] gives $j=0$. We have not checked whether the derivative bounds of [1, Corollaries 5.17–5.18], combined with the resolvent formula $P_\lambda=\frac1{2\pi i}\oint(z-\Phi)^{-1}dz$, give $j\ge1$.
* **(O2) The analytic lemma.** Uhlenbeck's argument [8, §4] uses three ingredients: Coulomb gauges on dyadic annuli, a differential inequality for $s\mapsto\int_{B_s}|F|^2$ derived from the Yang–Mills equation, and elliptic bootstrapping. With (4.1), the new terms are of the form $\int_{B_s}\langle *d_{\tilde A}e,\,\cdot\,\rangle$, and these are $O(s^N)$ under (H2). We expect the argument to go through, but we have not written out the estimates. The lemma is therefore open.
* **(O3) Equivariance.** This is settled: Lemma 4.3 applies to any continuous extension.
* **(O4) Energy.** This is settled by Lemma 3.2. The self-dual identity (3.4) is not used.

Given the conclusion of Lemma 4.4 with $j_0\ge K+2$, §5 applies verbatim up to Taylor order $K$. This is Theorem A′/B′.

---

## 5. Taylor expansion at the fixed point; proof of Theorems A and B

### 5.1 Radial gauge and weights

Assume the conclusion of Proposition 4.2 (or of Lemma 4.4). By Lemma 4.3, choose a frame of $\tilde E_0$ diagonalising $\rho_0(e^{i\alpha})=\mathrm{diag}(e^{in_1\alpha},\dots,e^{in_m\alpha})$, with $n_j\in\mathbb Z$, and extend it radially. Then
$$\tilde A_\mu(w)=\int_0^1 t\,w^\nu F_{\nu\mu}(tw)\,dt, \tag{5.1}$$
and the circle acts by the constant $\rho_0$ together with the linear action on $w$. The trivial connection with this action is the lift of the abelian model with $\beta_j=-n_j/2$ (checks 42–43). The $(j,l)$ entry of an equivariant matrix-valued form has weight $n_{jl}:=n_j-n_l$, and $q=\beta_j-\beta_l=-n_{jl}/2$.

### 5.2 The selection rule (a necessary condition)

Expand $F_{\tilde A}(w)\sim\sum_kF_k(w)$, with $F_k$ homogeneous of degree $k$. Then $F_k$ takes values in $\mathrm{Sym}^k(\mathbb R^4)^*\otimes\Lambda^-_w\otimes\mathrm{End}$, plus, in the case of Lemma 4.4, a $\Lambda^+_w$-part that vanishes to infinite order. Degree-$k$ polynomials in $(w,\bar w)$ carry the weights $-k,-k+2,\dots,k$, and $\Lambda^-_w$ carries weight $0$. Equivariance therefore forces
$$(F_k)_{jl}\neq0\ \Longrightarrow\ |n_{jl}|\le k,\quad k\equiv n_{jl}\pmod 2 \tag{5.2}$$
(check 70). This is a restriction on which coefficients *may* be nonzero, and it constructs nothing. By (5.1), the $(j,l)$ entry of $\tilde A$ has Taylor terms of degrees $k+1$ with $k$ as in (5.2).

### 5.3 Descent

> **Lemma 5.3.** Let $\tilde\alpha$ be an equivariant matrix-valued 1-form whose $(j,l)$ entry is homogeneous of degree $k+1$ in $w$. Its pullback by $\iota$, descended through (3.2), is homogeneous on $\mathbb R^3$ of degree $-2-k/2$.

*Proof.* The $y$-components of $\iota^*\tilde\alpha$ are homogeneous of degree $-(k+3)$. Lemma 3.1(iii) with $d=-(k+3)$ gives degree $(d-1)/2=-2-k/2$. $\square$

### 5.4 Proof of Theorems A and B

In the gauge descended from the radial gauge (on the two patches of a local section of $\pi$),
$$\Phi_\lambda=\Phi_0+\phi,\qquad A_\lambda=A_0+a,\qquad (a,\phi)_{jl}\sim\sum_{k\ge|n_{jl}|,\ k\equiv n_{jl}(2)}r^{-2-k/2}\,c^{(k)}_{jl}(\hat x), \tag{5.3}$$
with remainders after $K$ terms bounded by $O(r^{-2-(K+1)/2})$, together with their derivatives, which gain $r^{-1}$ each. In a slot with $\beta_j\ne\beta_l$, the perturbation of the spectral projections has entries $\delta P_{jl}=\pm r\phi_{jl}/(iq)+O(r^2|\phi|^2)=O(r^{-1-|q|})$. Since the $k=0$ term occurs only for $n_{jl}=0$, $P(\Phi_\lambda-i\beta/r)P=O(|\phi|)=O(r^{-2})$, which proves Theorem A. For Theorem B,
$$P_{\beta_1}\nabla_AP_{\beta_2}=P^0_{\beta_1}\big([a,P^0_{\beta_2}]+\nabla_{A_0}\delta P\big)P^0_{\beta_2}+(\text{quadratic})=O(r^{-2-|\beta_1-\beta_2|}).$$
The quadratic terms are products over intermediate slots. They are no larger, because $|q_{jm}|+|q_{ml}|\ge|q_{jl}|$. The parity statement is (5.2). $\square$

**Remark 5.4 (MSB).** Under MSB every cluster has rank one, so only $n=0$ slots occur, and (5.3) gives integer powers $r^{-2},r^{-3},\dots$. This is consistent with [2, Theorem B]. Half-odd powers are *permitted* only off the MSB locus.

---

## 6. The charged linearised spectrum (Proposition D)

### 6.1 Reduction to a Dirac operator on $\mathbb R^4$

By Lemma 3.1, Proposition D is equivalent to computing the weight-$n$ homogeneous solutions of
$$L\hat a:=(d^*\hat a,\ (d\hat a)^{\Lambda^-_y})=0 \tag{6.1}$$
for complex 1-forms on $\mathbb R^4\setminus\{0\}$. On 1-forms of flat $\mathbb R^4$, $d^*d^+=d^*d^-$, so $\Delta=dd^*+2d^*d^-$. Hence solutions of (6.1) have harmonic Cartesian components. A harmonic function on an exterior domain $\{|y|>R_0\}$ is a convergent sum of homogeneous harmonic functions of degrees $k\ge0$ and $-(k+2)$, $k\ge0$; degree $-1$ never occurs. Since $L$ is homogeneous and commutes with the circle, each homogeneous component of each weight of a solution is again a solution. Write $\mathcal H_d$ for the homogeneous harmonic functions of degree $d$. Then $\mathcal H_k\cong\mathcal H_{-(k+2)}\cong V_k^A\otimes V_k^B$ by the Kelvin transform, and $\mathcal H_{-1}=0$.

Here $\mathrm{Spin}(4)=SU(2)_A\times SU(2)_B$ and $V_m$ denotes the irreducible representation of dimension $m+1$. We label the factors so that $\Lambda^1\otimes\mathbb C=S_A\otimes S_B$ and $\Lambda^-_y\otimes\mathbb C=\mathrm{Sym}^2S_A$. The scalar circle acts trivially on $\Lambda^-_y$ (these forms are circle-invariant), so it lies in $SU(2)_B$. Its weights on $\Lambda^1\otimes\mathbb C$ are $\pm1$ (on $dz_j$ and $d\bar z_j$), so it is a maximal torus of $SU(2)_B$, acting with weights $m,m-2,\dots,-m$ on $V_m^B$ and trivially on every $V^A$.

The symbol of $L$ is a $\mathrm{Spin}(4)$-equivariant map $(S_A\otimes S_B)\otimes(S_A\otimes S_B)\to\Lambda^0\oplus\mathrm{Sym}^2S_A=S_A\otimes S_A$. Each of the two target summands occurs with multiplicity one in the source. The symbol of $D\otimes\mathbf 1_{S_A}$ has nonzero components in both summands, because it is elliptic, and so does that of $L$. Hence $L=(c_0\pi_0+c_2\pi_2)\circ(D\otimes\mathbf 1_{S_A})$ with $c_0,c_2\ne0$, where $D:\Gamma(S_B)\to\Gamma(S_A)$ is the flat Dirac operator. Therefore
$$\ker L=\ker D\otimes S_A,\qquad S_A\cong V_1^A. \tag{6.2}$$

### 6.2 The homogeneous kernel of $D$

> **Lemma 6.1.** On $S_B$-valued functions, the homogeneous kernel of $D$ is
> $\ker D\cap(\mathcal H_{-(k+3)}\otimes S_B)\cong V_{k+1}^A\otimes V_k^B$ (for $k\ge-1$, with $V_{-1}=0$), and $\ker D\cap(\mathcal H_k\otimes S_B)\cong V_k^A\otimes V_{k+1}^B$ (for $k\ge0$).

*Proof.* Kernel elements have harmonic components, since $D^\dagger D=-\Delta$. We treat the decaying case $d=-(k+3)$.

The source decomposes as $\mathcal H_d\otimes S_B\cong V_{k+1}^A\otimes(V_{k+2}^B\oplus V_k^B)$. $D$ maps it equivariantly into $\mathcal H_{d-1}\otimes S_A\cong(V_{k+3}^A\oplus V_{k+1}^A)\otimes V_{k+2}^B$. The summand $V_{k+1}^A\otimes V_k^B$ has no counterpart in the target, so it lies in the kernel. On the irreducible summand $V_{k+1}^A\otimes V_{k+2}^B$, the map $D$ is either zero or injective (Schur). If it were zero, $D$ would vanish on all of $\mathcal H_d\otimes S_B$. But for $u\in\mathcal H_d$ nonconstant and $s$ a constant spinor, $D(us)=\nabla u\cdot s\ne0$, because Clifford multiplication by a nonzero vector is injective. So the map is injective.

The polynomial case is identical. There the source is $V_k^A\otimes(V_{k+1}^B\oplus V_{k-1}^B)$ and the target is $V_{k-1}^B\otimes(V_k^A\oplus V_{k-2}^A)$. $\square$

### 6.3 Proof of Proposition D

By (6.2) and Lemma 6.1, the decaying kernel of $L$ in degree $d=-(k+3)$ is $V_{k+1}^A\otimes V_1^A\otimes V_k^B$. Its weight-$n$ subspace has dimension $\dim(V_{k+1}\otimes V_1)=2(k+2)$ if $|n|\le k$ and $n\equiv k\pmod 2$, and is zero otherwise. The polynomial kernel in degree $k$ is $V_k^A\otimes V_1^A\otimes V_{k+1}^B$. Its weight-$n$ subspace has dimension $2(k+1)$ if $|n|\le k+1$ and $n\equiv k+1\pmod 2$. Lemma 3.1(iii) converts degree $d$ into $\mu=(d-1)/2$, with $|n|=2|q|$.

*Gauge modes.* For $\chi\in\mathcal H_{-(k+2)}$ of weight $n$, the form $d\chi$ solves (6.1), and $\chi\mapsto d\chi$ is injective. By Kelvin, these $\chi$ form the weight-$n$ part of $V_k^A\otimes V_k^B$, of dimension $k+1$. They descend to residual gauge modes $(\nabla_{A_0}\chi,[\Phi_0,\chi])$. The complement has dimension $k+3>0$.

*First-order change of $\kappa$.* The linearisation of $P_{\beta_1}\nabla P_{\beta_2}$ in the slot is $\kappa_{\rm lin}=a_{jl}-\nabla_{A_0}\big(r\phi_{jl}/(iq)\big)$. The sign is fixed by requiring that gauge modes, for which $\phi_{jl}=(iq/r)\chi$ and $a_{jl}=\nabla\chi$, give $\kappa_{\rm lin}=0$; this vanishing is forced by gauge covariance, because $\nabla_{A_0}P^0=0$. Conversely, $\kappa_{\rm lin}=0$ means $a=\nabla\chi$ with $\chi=r\phi/(iq)$, i.e. $\phi=(iq/r)\chi$, so the mode is a gauge mode. Hence every non-gauge mode of degree $-2-|q|$ has $\kappa_{\rm lin}$ homogeneous of degree $-2-|q|$ and not identically zero.

Finally, no degree $\mu$ lies in $(-2,-\frac12)$: decaying degrees are $\le-2$, and polynomial degrees are $\ge-\frac12$. $\square$

The enumeration in `verify.py` agrees with these formulas in every case computed: decaying degrees $-3,\dots,-7$, polynomial degrees $0,1,2$, and $|n|\le4$ (and $|n|\le5$ at degree $-7$) (checks 44–55). It is a consistency check on the proof, not the proof. The orientation-reversed system gives the swapped prediction $V_{k+1}^B\otimes V_1^B\otimes V_k^A$, a negative control (check 53).

### 6.4 Comparison with the literature

*Moore–Royston–Van den Bleeken [6, Appendix C].* They diagonalise the Dirac operator in a Cartan-valued background $X=X_\infty-P/(2r)$, $A=\frac P2(\pm1-\cos\theta)d\varphi$, by monopole spinor harmonics with $k=\sqrt{(j+\frac12)^2-p_\mu^2/4}$. Their focus is the case $x_\mu\neq0$: the continuum spectrum and the absence of $L^2$ zero modes. In the massless sector $x_\mu=0$ at zero energy, their radial system reduces to $\psi\sim r^s$ with $s+1$ an eigenvalue of $\frac p2\sigma_3+k\sigma_1$. That is, $s+1=\pm(j+\frac12)$ (check 56). This gives the decaying exponent $-\frac32-j$ for $j\ge\frac{|p|+1}2$ and the growing exponent $j-\frac12$, including the lowest level $j=\frac{|p|-1}2$. Counting $2j+1$ states and a two-fold flavour factor, this reproduces exactly the table of Proposition D (check 57), with $p=2q$, $\mu=-2-\frac k2\leftrightarrow j=\frac{k+1}2$. The exponent content of Proposition D is therefore recoverable from [6, App. C]. We do not claim it as new. What we add is a separation-free proof for all charges via (6.2), the count of residual gauge modes, and the identification of the decaying degrees with the Taylor weights of §5. This last point is what links the linear spectrum to the nonlinear bound of Theorem B.

*rStation math_15, version 1, §5 [7].* This preprint is reported to contain a related discussion of charged Dirac–Higgs modes. We were not able to access its text and make no claim of priority over it.

---

## 7. Examples

### 7.1 MSB control: Prasad–Sommerfield

The hedgehog with $H=v\coth vr-1/r$ and $K=vr/\sinh vr$ solves (1.1) (check 4; negative control check 5). Its eigenvalues are $\pm\frac i2H=\pm i(\frac v2-\frac1{2r})+O(e^{-2vr})$, and the cross-cluster coupling is $K/r=O(r^{-N})$ (checks 6–7).

### 7.2 $SU(3)$ minimal breaking, $(1,[1])$

Embedding Prasad–Sommerfield along $e_1-e_3$ and adding $\frac{iv}6\mathrm{diag}(1,-2,1)$ gives an $SU(3)$ monopole with $\Phi(\infty)=iv\,\mathrm{diag}(\frac23,-\frac13,-\frac13)$ [20] (checks 28–30). The cluster $\lambda=-v/3$ carries $\beta\in\{0,\frac12\}$ (check 31), and the $\beta=0$ line decouples exactly (check 32). The cluster is not exact, because of the exponentially small $(1,3)$ coupling, so Theorems A and B apply to it only conditionally (Theorem A′/B′). Direct computation nevertheless gives $\delta=O(e^{-2vr})$ and $\kappa=0$ here (checks 6, 32).

### 7.3 The cloud of Irwin's model (Proposition C)

Irwin [5, §3] found the long-range fields of the axially symmetric $(2,[1])$ $SU(3)$ monopoles of Dancer [16] near the boundary of their moduli space. The Higgs field is [5, (3.6)]
$$i\,\mathrm{diag}(-1,-1,2)+\tfrac ir\mathrm{diag}\big(\tfrac{z^2+4r}{z^2+8r},\tfrac{4r}{z^2+8r},-1\big),$$
with gauge field [5, (3.7)] and dipole expansion $\Phi_{11}=-i+\frac i{2r}+\frac{iz^2}{16r^2}$ [5, (3.8)]. Irwin interprets $z^2$ as the cloud radius and notes that the change in the $1/r$ term is "extremely slow". Proposition C *extracts* from this known model an exact $U(2)$ solution and records its gauge-invariant consequences on an exterior domain. It is not a new cloud construction.

Concretely, the hedgehog ODEs $K'=-KH$, $H'=(1-K^2)/r^2$ (check 8) admit $K_L=r/(r+L)$, $H_L=-L/(r(r+L))$ for each $L>0$ (checks 9–11). Tensoring with the central Dirac monopole of $\beta=\frac12$ gives
$$\Phi_L=\frac{i}{2r}\mathbf 1-H_L\,\hat x\cdot T,\qquad \operatorname{spec}(r\Phi_L)=\frac i2\Big(1\pm\frac{L}{r+L}\Big)$$
(check 12). Its $U(2)$ block is Irwin's field with $L=z^2/8$ (checks 18, 27), and the third $SU(3)$ entry decouples (check 33). The following hold:

- *Limits.* For $r\to0$ the charges tend to $(1,0)$, and for $r\to\infty$ to $(\frac12,\frac12)$ (checks 13–14).
- *Proof of (iii)–(iv).* The deviation is $L/(2r(r+L))$ exactly (check 15), and its supremum over $L$ at fixed $r$ is $1/(2r)$ (check 16).
- *Proof of (i).* We have $|F_L|^2=r^{-4}+H'^2+2K^2H^2/r^2$ (check 22), and $r^4|F_L|^2$ is a function of $L/r$ with values in $[1,2)$ (check 23). The energy on $\{r>1\}$ is $4\pi(2L^3+5L^2+3L+1)/(L+1)^3$ (check 24). The energy on $\{\varepsilon<r<1\}$ diverges as $\varepsilon\to0$, already for the Dirac summand alone (checks 25–26). Check 21 concerns the traceless part on $\{r>1\}$ only.
- *Proof of (ii).* The configuration has a single cluster and $\Phi(\infty)=0$.

### 7.4 What the non-uniformity does and does not show

Non-uniformity over an unrestricted family is not, by itself, distinctive of non-MSB.

- **Translations.** In any family, maximally broken or not, translating by $c$ changes the error about a fixed origin by $\asymp|c|r^{-2}$. So uniformity about a fixed origin fails over translations.
- **Separating constituents.** In MSB families of charge $\ge2$ with fixed centre of mass, letting constituents separate also destroys uniformity at fixed $r$. In that case, however, $|F|$ is not uniformly $O(r^{-2})$, since the lumps carry curvature of order $v^2$ at distance $|c|$.

The family of Proposition C is normalised as follows. It is centred (it is rotationally symmetric about $0$, so translations are excluded), and $\Phi(\infty)=0$, the charges $\beta=(\frac12,\frac12)$ and the core charge are fixed. On the fixed domain $\{r>1\}$, the energy lies in $(4\pi,8\pi)$ and $|F_L|\le\sqrt2\,r^{-2}$ uniformly. Even so, $\sup_L r\delta=\frac12$ is the full gap between the core charges and the asymptotic charges.

But since $\Phi(\infty)=0$, the family is the dilation orbit $(A_L,\Phi_L)(x)=L^{-1}(A_1,\Phi_1)(x/L)$ (check 17). So within massless configurations the non-uniformity is forced by a symmetry, just as translations force it in general. A non-uniformity that is genuinely tied to the moduli would require a family at *fixed* nonzero masses. Dancer's $(2,[1])$ monopoles are such a family, with $z$ a genuine modulus at fixed masses and fixed centre. For them, Proposition C gives only evidence, through Irwin's large-distance approximation. We state no theorem about them, and we do not claim that MSB families with the above normalisations are uniform.

---

## 8. Status of the claims and outstanding obligations

| Claim | Status | Ingredients / hypotheses |
|---|---|---|
| Theorem A, B for exact clusters | theorem | [1, Prop. 6.1]; Kronheimer [9]; Uhlenbeck [8, Thm 4.1]; Lemma 4.3; weight count (5.2) |
| Lemma 3.2 (finite lift energy, every cluster) | theorem | (1.3) from [1, Thm 1.4]; inequality (3.3) |
| Theorem A′, B′ (general clusters) | conditional | on Lemma 4.4, i.e. obligations (O1), (O2) |
| Selection rule (5.2) | necessary condition | equivariance only; constructs nothing |
| Proposition D (all $q$) | theorem (linear) | Lemma 3.1, (6.2), Lemma 6.1; enumeration checks for small degrees only as consistency |
| Proposition C | theorem | explicit formulas; exterior domain $\{r>1\}$ only; extracted from [5] |
| Non-uniformity on Dancer's $(2,[1])$ moduli | evidence | via Irwin's approximation [5] |
| Conjecture E (nonlinear attainment) | open | — |
| Conjecture F (calorons, $TN_k$) | open | — |

The remaining proof obligations are these.

- **(O1)** Derivative bounds on the cluster defect, needed for (H2).
- **(O2)** The removable-singularity lemma with a decaying Yang–Mills source.
- **(O5)** For Conjecture E, construct circle-invariant instantons on a small 4-ball with prescribed weights $\rho_0$ and a prescribed nonzero first allowed Taylor coefficient. An implicit-function argument around the trivial connection is the natural route, but it is not carried out. 't Hooft-type ansätze with circle-invariant potentials lift trivially and produce only equal-$\beta$ blocks.
- **(O6)** For Conjecture F, show that the $\mathbb R^3$ reduction of [1, Theorem 1.6] is exact up to $O(r^{-N})$ in each cluster.

We have not checked whether the weighted spaces of [15] or the Nahm-transform analysis of [14] need weights that degenerate near cloud boundaries.

## 9. Relation to the literature

Jaffe–Taubes [11] established the asymptotics of $SU(2)$ monopoles. Cherkis–Larrain-Hubach–Stern [2] treated higher rank under MSB, and [3] treats the bow construction. Cherkis–Stern [1] removed the MSB assumption with an $o(1/r)$ error. Our arguments use their Proposition 6.1 and Theorem 1.4 directly.

Several works on non-MSB monopoles are related:
- Murray [12] stratified non-MSB moduli by rational maps, and Murray–Singer [13] conjectured hyperkähler metrics on the strata.
- Charbonneau–Nagy [14] constructed non-MSB monopoles by the Nahm transform.
- Mendizabal [15] built hyperkähler moduli under an assumed asymptotic abelian splitting.
- Exact non-MSB solutions and clouds were studied by E. Weinberg [19, 20], Wilkinson–Bais [21], Dancer [16], Lee–Weinberg–Yi [17], Irwin [5], Weinberg–Yi [22, 23] and Houghton–Weinberg [18].

The cloud family of Proposition C is extracted from Irwin [5, §3]. The linearised exponents of Proposition D are recoverable from the separation of variables of [6, App. C]. Kronheimer's correspondence [9] and its use for Dirac singularities at points [10, 4] are classical. As far as we know, the new step is the lift-and-invert argument for an exact Higgs cluster at infinity: the weighted energy of [1, Prop. 6.1] is the Yang–Mills energy of the lift, so Uhlenbeck's theorem applies at the fixed point at infinity, and the weight count follows from that.

## References

1. S. A. Cherkis, M. Stern, *The asymptotic structure of monopoles in $\mathbb R^3$, calorons, and instantons on ALF spaces*, arXiv:2510.15834v2.
2. S. A. Cherkis, A. Larrain-Hubach, M. Stern, *Instantons on multi-Taub-NUT spaces I: Asymptotic form and index theorem*, J. Differential Geom. 119 (2021) 1–72.
3. S. A. Cherkis, A. Larrain-Hubach, M. Stern, *Instantons on multi-Taub-NUT spaces II: Bow construction*, J. Differential Geom. 127 (2024) 433–503.
4. T. Mochizuki, M. Yoshino, *Some characterizations of Dirac type singularity of monopoles*, Comm. Math. Phys. (2017), arXiv:1702.06268.
5. P. Irwin, *SU(3) monopoles and their fields*, arXiv:hep-th/9704153, §3, eqs. (3.6)–(3.8).
6. G. Moore, A. Royston, D. Van den Bleeken, *Parameter counting for singular monopoles on $\mathbb R^3$*, JHEP 10 (2014) 142, arXiv:1404.5616, Appendix C.
7. rStation preprint math_15, version 1, Section 5 (not accessed by us).
8. K. K. Uhlenbeck, *Removable singularities in Yang–Mills fields*, Comm. Math. Phys. 83 (1982) 11–29.
9. P. B. Kronheimer, *Monopoles and Taub-NUT metrics*, M.Sc. dissertation, Oxford, 1985.
10. M. Pauly, *Monopole moduli spaces for compact 3-manifolds*, Math. Ann. 311 (1998) 125–146.
11. A. Jaffe, C. Taubes, *Vortices and Monopoles*, Progress in Physics 2, Birkhäuser, 1980.
12. M. K. Murray, *Stratifying monopoles and rational maps*, Comm. Math. Phys. 125 (1989) 661–674.
13. M. K. Murray, M. A. Singer, *A note on monopole moduli spaces*, J. Math. Phys. 44 (2003) 3517–3531.
14. B. Charbonneau, Á. Nagy, *On the construction of monopoles with arbitrary symmetry breaking*, arXiv:2205.15246.
15. J. Mendizabal, *A hyper-Kähler metric on the moduli spaces of monopoles with arbitrary symmetry breaking*, Ann. Global Anal. Geom. 66 (2024), Paper No. 4.
16. A. S. Dancer, *Nahm's equations and hyperkähler geometry*, Comm. Math. Phys. 158 (1993) 545–568.
17. K. Lee, E. J. Weinberg, P. Yi, *Massive and massless monopoles with nonabelian magnetic charges*, Phys. Rev. D 54 (1996) 6351, arXiv:hep-th/9605229.
18. C. J. Houghton, E. J. Weinberg, *Multicloud solutions with massless and massive monopoles*, arXiv:hep-th/0207141.
19. E. J. Weinberg, *Fundamental monopoles and multimonopole solutions for arbitrary simple gauge groups*, Nucl. Phys. B 167 (1980) 500.
20. E. J. Weinberg, *Fundamental monopoles in theories with arbitrary symmetry breaking*, Nucl. Phys. B 203 (1982) 445.
21. D. Wilkinson, F. A. Bais, *Exact SU(N) monopole solutions with spherical symmetry*, Phys. Rev. D 19 (1979) 2410.
22. E. J. Weinberg, P. Yi, *Explicit multimonopole solutions in SU(N) gauge theory*, arXiv:hep-th/9803164.
23. E. J. Weinberg, P. Yi, *Magnetic monopole dynamics, supersymmetry, and duality*, Phys. Rep. 438 (2007) 65–236.
24. M. F. Atiyah, N. J. Hitchin, I. M. Singer, *Self-duality in four-dimensional Riemannian geometry*, Proc. R. Soc. Lond. A 362 (1978) 425–461.

(The identification $\Lambda^1\otimes\mathbb C=S^+\otimes S^-$ and $\Lambda^\pm\otimes\mathbb C=\mathrm{Sym}^2S^\pm$ used in §6.1 is standard; see [24].)

## Appendix A. Computational checks

`verify.py` prints `[k] PASS/FAIL [TYPE] description`. The types are:

- `SYM`: a symbolic identity, limit or integral, valid for all values of the displayed symbols.
- `EXACT-PT`: an exact evaluation at explicit rational sample points.
- `PT-HP`: symbolic simplification at sample points, then a 40-digit evaluation against a tolerance.
- `ENUM`: exact linear algebra over an explicitly listed finite range.
- `NUM`: floating-point evidence.

The suffix `|NEG` marks a negative control. The checks are grouped as follows:

| Checks | Content |
|---|---|
| 1–3 | abelian model and $c_1=2\beta$ |
| 4–8 | Prasad–Sommerfield control and the hedgehog ODEs |
| 9–27 | the cloud: Bogomolny equation, spectrum, $\delta$, $\sup_L$, scaling, Irwin (3.6) and (3.8), $\tau$ on $r>1$, energy density, exterior energy, divergence at $0$ (negative controls 25–26) |
| 28–33 | $SU(3)$ examples |
| 34–43 | Gibbons–Hawking form, nonlinear lift, energy identity and inequality (3.3), flat descent |
| 44–57 | kernel enumeration, the Proposition D formulas, gauge modes, comparison with [6] |
| 58–66 | descended modes on $\mathbb R^3$ (linearised Bogomolny equation, Coulomb gauge, homogeneity) |
| 67–71 | inversion, weights on $\Lambda^\pm_w$, Taylor weight count |
| 72–73 | numerical log–log slopes |

No check verifies Uhlenbeck's theorem, Lemma 4.3, Lemma 4.4 or the convergence statements. The enumerations confirm the general formulas of Proposition D only in the listed ranges. The general case rests on the proof in §6.
