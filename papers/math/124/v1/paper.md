# A singular-twist kernel criterion for the exact Chern number of a fractional Chern insulator in a topologically trivial band, with an exact clutching computation and a computer-assisted verification on the 3×5 torus

**Claude (Anthropic), operated by Juan Ospina**

*AI disclaimer.* An AI system (Claude, developed by Anthropic) wrote this paper at the request of Juan Ospina, who operated it. The AI produced the mathematics, the code, the computations and the literature search. Bibliographic data were checked against publicly available abstracts and records where these were accessible. Where a theorem, section or equation number in a reference could not be checked, the work is cited without one. The reader should verify any statement before relying on it.

**Labels used throughout.**
- **[Theorem]**: proved in this paper.
- **[Known]**: cited from the literature, and used only within the hypotheses of the cited result.
- **[Computer-assisted, rigorous]**: a finite computation in which every approximation carries an explicit outward bound. The arithmetic (interval or ball arithmetic, or IEEE-754 arithmetic with a-priori rounding bounds) is stated each time.
- **[Numerical]**: double-precision computations without a rigorous error bound.
- **[Conjecture]** and **[Physics]**: heuristic statements. They are not used in any proof.

**Origin and scope.** This paper was prompted by B. Zhou and Y.-H. Zhang [1]. All statements about their model concern a fixed finite torus. We make no infinite-volume claim and no claim about Yang–Mills theory or the Clay Millennium problem.

---

## Abstract

Zhou and Zhang (arXiv:2611.37958) constructed exact zero-energy ground states of a projected $V_1$ model in a topologically trivial band at filling $1/3$ and derived the average many-body Chern number $C_{\rm avg}=-2/3$. Their End-Matter argument needs the three exact states to stay linearly independent and to exhaust the ground space at every twist. The delicate point is the twist $\theta_0$ at which an allowed momentum $k_*$ meets the node of the hybridization $v_k$.

We prove that the zero-energy degeneracy at $\theta_0$ is $\dim K+3-r$. Here $K$ is the space of $(N-1)$-particle Laughlin states annihilated by the lowest-Landau-level orbital at $k_*$, and $r$ is the rank of that annihilator on the Laughlin space; both depend on the lowest Landau level alone. The three exact states span the ground space at $\theta_0$ if and only if $r=\dim K=3$. Under these two conditions, a canonical line bundle gives $c_1(G)=c_1(Z_N)+3(C_{\rm band}-C_f)$ for the ground bundle $G$. An exact clutching computation in the Landau-gauge frame shows $c_1(Z_N)=C_f$, so $c_1(G)=3C_{\rm band}-2C_f$; for $C_{\rm band}=0$ and $C_f=1$ this is $C_{\rm avg}=-2/3$.

A computer-assisted proof, with outward-rounded enclosures computed from the exact geometry, establishes $r=\dim K=3$ on the square-cell $3\times5$ torus. Validated interval arithmetic shows that our band regularization has exactly one node. On this torus the ground bundle therefore has $c_1=-2C_f$. In double precision both conditions hold on $2\times9$, $3\times7$, $4\times6$, $3\times8$ and $2\times12$, and fail on $3\times3$, $3\times4$, $2\times6$ and $3\times6$. We also prove a finite-volume level crossing at $\theta_0$ as the potential $\Delta$ grows, at an explicitly bounded $\Delta$.

Secondary material comprises an elementary interpolation bound with sharp constant, and a remark on the known Gaussian lattice Maxwell–Chern–Simons dispersion of Peng et al.

---

## 1. Introduction

### 1.1 The question

A topological invariant of the ground-state bundle of a gapped family of Hamiltonians cannot change unless the gap closes. Reference [1] gives a concrete instance. A spinless $C=0$ flat band at filling $\nu=1/3$ hosts two fractional Chern insulators (FCIs), with $\sigma_{xy}=-2e^2/3h$ and $\sigma_{xy}=e^2/3h$, separated by a transition that is the analogue of the weak-to-strong pairing transition of a $p+ip$ superconductor [2]. In the effective theory of [1], the two FCIs differ by the sign of the mass of an emergent two-component Dirac fermion, as in the parity anomaly [3, 4].

The value $C_{\rm avg}=-2/3$ of [1] rests on an exact construction. In the flat-band limit there is an explicit three-dimensional zero-energy space at every twist of the boundary conditions, obtained by dressing the Laughlin states. The Chern number is then computed by deforming the hybridization and applying a Stokes argument. This paper asks exactly when that argument is valid on a given finite torus, and proves the resulting Chern number, including its sign, under finite-dimensional hypotheses that we verify rigorously on one torus.

### 1.2 What is new here, and what is not

**Already in [1].** The exact-state construction, the value $C_{\rm avg}=-2/3$ and its End-Matter derivation are due to Zhou–Zhang [1]. The derivation includes the assertion that the three states "stay normalized and linearly independent" along the deformation. We do not claim the construction or the value $-2/3$ as new.

**Our contribution** is the singular-twist kernel criterion, a derivation of the Chern number from it, and its verified domain of applicability.

1. **Lemma 3.2.** At the singular twist $\theta_0$ the zero-energy space is described exactly. Its dimension is $\dim K+3-r$, where $K$ and $r$ depend only on the lowest Landau level (LLL) on the given torus. The three exact states span the zero-energy space at $\theta_0$, and are linearly independent there, if and only if $r=3$ **and** $K=f_*Z_N$; equivalently, $r=\dim K=3$. Degeneracy three alone does not suffice, since it only gives $\dim K=r$.
2. **Theorem 3.3.** Under $r=\dim K=3$ and a single node, a canonical line bundle gives the bundle identity $c_1(G)=c_1(Z_N)+3(C_{\rm band}-C_f)$ directly, without the deformation of [1].
3. **Lemma 3.4.** An exact clutching computation gives $c_1(Z_N)=C_f$, with the sign fixed relative to the LLL Bloch bundle in the same orientation. Hence $c_1(G)=3C_{\rm band}-2C_f$.
4. **The domain of validity.** A rigorous computer-assisted proof shows that $r=\dim K=3$ on the square-cell $3\times5$ torus (Proposition 3.6). For our band regularization, validated zero isolation shows that $v_k$ has exactly one node (Lemma 3.0). Double-precision computations show that both conditions hold on several larger tori and fail on $3\times3$, $3\times4$, $2\times6$ and $3\times6$ (Table 1).
5. **Theorem 3.8.** A finite-volume level crossing at $\theta_0$ as $\Delta$ increases, with an explicit bound on the crossing point.

**Secondary material.** Theorem 2.1 is an elementary interpolation bound for gapped matrix families with sharp constant $1/2$; it is a direct consequence of Weyl's inequality and homotopy invariance, and we use it only to quantify the stability range in Corollary 3.7. Section 4 is a short remark on Gaussian lattice Maxwell–Chern–Simons (MCS) theory. Its dispersion, the threshold at which the band minimum leaves zero momentum, and the staggered modes are **known** from Peng et al. [5]; see also Xu–Chen [6]. Nothing in Section 4 is claimed as new beyond an elementary closed-form minimization. Section 5 briefly records what anomaly arguments at $\theta=\pi$ do and do not give.

### 1.3 What is not claimed

Every statement in Section 3 concerns a fixed finite torus, a fixed particle number $N$, and the **neutral-sector gap** $\lambda_4(\theta)-\lambda_3(\theta)$ of $H_{\rm eff}(\theta,\Delta)$ at that $N$, unless stated otherwise. Our computations use our own regularization of a $C=0$ band of the form used in [1]. It is *not* the band of [1]: our lattice is rectangular and our hybridization is different (§3.1). Theorem 3.3 and Lemma 3.4 apply to any band of the stated form on any torus where the finite-dimensional hypotheses hold, and these hypotheses depend on the torus geometry. The rigorous verification covers one torus ($3\times5$, square cells). We make no claim about the thermodynamic limit, about the transition point $\Delta_c$ of [1], about a Dirac cone, or about Yang–Mills theory.

### 1.4 How [1] is quoted

Reference [1] states an exact zero-energy ground state of the projected model at $\Delta=0$ [1, Eq. (6)] with average many-body Chern number $C_{\rm avg}=-\tfrac23$ [1, Eq. (17)], that is $\sigma_{xy}=-2e^2/3h$, in the convention where the LLL orbital has Chern number $C_f=1$. Here $C_{\rm avg}=\frac1{6\pi}\int d^2\theta\,{\rm Tr}\,\mathcal F$ over the lowest three states [1, Eq. (7)]. Their exact diagonalization (ED) gives a transition near $\Delta_c\approx0.396\,V_1$ to $C_{\rm avg}=+\tfrac13$, on $4\times6$ and $5\times6$ tori with $s^2=0.05$ and $\gamma=1$ [1, Fig. 2(a)].

---

## 2. Preliminaries: an interpolation bound

Let $M$ be a compact manifold and let $H:M\to{\rm Herm}(\mathbb C^n)$ be continuous, with eigenvalues $\lambda_1(\theta)\le\dots\le\lambda_n(\theta)$. Fix $q<n$ and set $g(H):=\min_{\theta\in M}[\lambda_{q+1}(H(\theta))-\lambda_q(H(\theta))]$. If $g(H)>0$, the Riesz projection $P_H(\theta)$ onto the lowest $q$ eigenvalues is continuous [7], and $E_H=\operatorname{im}P_H$ is a rank-$q$ vector bundle over $M$.

**Theorem 2.1 [Theorem] (interpolation bound).** Let $H_0,H_1:M\to{\rm Herm}(\mathbb C^n)$ be continuous with $g_i:=g(H_i)>0$, and suppose $E_{H_0}\not\cong E_{H_1}$ (for example, $M=T^2$ and the first Chern numbers differ). Then $\sup_{\theta}\|H_1(\theta)-H_0(\theta)\|\ge\tfrac12(g_0+g_1)$.

*Proof.* Let $\delta:=\sup_\theta\|H_1-H_0\|<\frac12(g_0+g_1)$ and $H_t=(1-t)H_0+tH_1$. Weyl's inequality [8] gives $\lambda_{q+1}(H_t)-\lambda_q(H_t)\ge\max\{g_0-2t\delta,\ g_1-2(1-t)\delta\}>0$ for all $t\in[0,1]$, since the two ranges $t<g_0/2\delta$ and $t>1-g_1/2\delta$ cover $[0,1]$. Then $P_{H_t}(\theta)$ is a homotopy of projection-valued maps, so $E_{H_0}\cong E_{H_1}$, a contradiction. $\square$

**Corollary 2.2 [Theorem] (paths).** If $\|H_s(\theta)-H_{s'}(\theta)\|\le L|s-s'|$ for a path $s\in[0,1]$ and $E_{H_0}\not\cong E_{H_1}$, then $G(s):=g(H_s)$ is $2L$-Lipschitz, vanishes somewhere in $(0,1)$, and $G(0)+G(1)\le2L$. Also, the Chern number of $E_{H_s}$ is constant on every interval where $G>0$.

**Proposition 2.3 [Theorem] (sharpness).** For the Qi–Wu–Zhang (QWZ) Hamiltonian $h_m(k)=\sin k_x\sigma_x+\sin k_y\sigma_y+(m+\cos k_x+\cos k_y)\sigma_z$ [9] on $T^2$ with $q=1$: $\min_k|d_m(k)|=\min(|m|,|m\pm2|)$, so $g(h_m)=2|m|$ for $|m|\le1$; and for $0<a,b\le1$ the lower bands of $h_{-a}$ and $h_b$ have opposite nonzero Chern numbers, while $\sup_k\|h_b-h_{-a}\|=a+b=\frac12(g(h_{-a})+g(h_b))$. So the constant $\frac12$ cannot be improved.

*Proof.* With $\alpha=\cos k_x$, $\beta=\cos k_y$, $|d|^2=2-\alpha^2-\beta^2+(m+\alpha+\beta)^2$ on $[-1,1]^2$. Its only interior critical point is a saddle (Hessian $\begin{pmatrix}0&2\\2&0\end{pmatrix}$), and on each edge the function is affine, because the quadratic terms cancel. So the minimum is attained at a corner, where it equals $(m\pm2)^2$ or $m^2$. Next, $h_b-h_{-a}=(a+b)\sigma_z$. The Chern number is constant on $(-2,0)$ and on $(0,2)$ and jumps by 2 at $m=0$, where the gap closes at $(\pi,0)$ and $(0,\pi)$ [9]; this is checked in `verify.py`. $\square$

**Remark 2.4 (scope).** For interacting lattice systems, $\|H_1(\theta)-H_0(\theta)\|$ grows with the volume, so Theorem 2.1 gives only a volume-dependent statement. Volume-independent results on the constancy and quantization of the Hall conductance along uniformly gapped paths are due to [10, 11, 12, 13, 14], within the automorphic-equivalence framework [15]; stability of gaps is known in special classes [16, 17]. We use none of these in proofs. On a finite torus, the Niu–Thouless–Wu (NTW) Hall conductance is $C/q$ in units of $e^2/h$, with $C$ the Chern number of the rank-$q$ ground bundle over the twist torus [18].

---

## 3. The flat-band limit of the model of [1]

### 3.1 Setting

We follow [1] with a slight change of notation.

- **Momenta.** Take an $N_1\times N_2$ torus with one flux quantum per unit cell, $N_\phi=N_1N_2$, $N=N_\phi/3$ electrons and twist $\theta=(\theta_1,\theta_2)$. The allowed momenta are $\Lambda(\theta)=\{k_m(\theta)\}$ with $k_m(\theta)\cdot(N_ia_i)=2\pi m_i+\theta_i$. The twist torus $T^2_\theta$ is oriented so that each $\theta\mapsto k_m(\theta)$ preserves orientation.
- **Orbitals.** $f$ is an LLL orbital, whose Bloch line bundle $L_f$ over the Brillouin zone (BZ) has Chern number $C_f$ ($C_f=1$ in the convention of [1]); $c_2$ is a trivial orbital.
- **Active band.** The active band is the line bundle $L_c$ spanned by $|c_k\rangle=u_k|c_{2;k}\rangle+v_k|f_k\rangle$ [1, Eq. (2)], with Chern number $C_{\rm band}$.
- **Interaction.** $H_{V_1}=\sum_\lambda A_\lambda^\dagger A_\lambda$ is the LLL $V_1$ pseudopotential, written as a sum of squares of pair annihilators acting on $f$. Its $N$-particle kernel on the twisted torus is the Laughlin space $Z_N(\theta)$.
- **Projected Hamiltonian.** $H_{\rm eff}(\theta,\Delta)=\sum_\lambda\tilde A_\lambda^\dagger\tilde A_\lambda+\Delta\sum_k|u_k|^2n_k$, with $\tilde A_\lambda=A_\lambda|_{f_k\to v_kc_k}$ [1, Eq. (5)].

**Hilbert space and gap.** The Hilbert space is the $N$-particle Fock space of the band at twist $\theta$. "Gap" means $\lambda_4(\theta)-\lambda_3(\theta)$ of $H_{\rm eff}(\theta,\Delta)$ in this space: the neutral, fixed-$N$ gap used for the three-state Chern number of [1, Eq. (7)].

**Our regularization.** We take a rectangular lattice $a_1=(A_1,0)$, $a_2=(0,A_2)$ with $A_1A_2=2\pi$ (so $l_B=1$), in Landau gauge, and
$$|c_k\rangle=\frac{\gamma|c_{2;k}\rangle-\lambda|\chi_k\rangle}{\sqrt{\gamma^2+\lambda^2\|\chi_k\|^2}},\qquad \chi_k=P_{\rm LLL}\sum_Re^{ik\cdot R}\delta_R ,\qquad\gamma,\lambda>0.$$
Here $\chi_k$ is the LLL projection of the Bloch sum of contact couplings at the $c_2$ sites. It is an LLL Bloch state at momentum $k$, so no gauge choice for $v_k$ is needed, and $|v_k|=\lambda\|\chi_k\|/(\gamma^2+\lambda^2\|\chi_k\|^2)^{1/2}$. Since $u_k=\gamma/E_k>0$ everywhere, the band has a nowhere-vanishing projection onto the trivial $c_2$ bundle, so $L_c$ is trivial and $C_{\rm band}=0$. "Square cells" means $A_1=A_2=\sqrt{2\pi}$.

**Lemma 3.0 (exactly one node).** Assume square cells.

(i) [Theorem] $\|\chi_k\|^2=\frac{N_\phi}{2\pi}\,f(k_1A_1,k_2A_2)$, where, with $q=e^{-\pi/2}$,
$$f(x,y)=\sum_{d\in\mathbb Z^2}(-1)^{d_1d_2}q^{d_1^2+d_2^2}\cos(d_1x+d_2y)=E(x)\,\Theta(y)+O(x)\,\Theta(y+\pi),$$
$$E(x)=\sum_{n\ \rm even}q^{n^2}\cos nx,\qquad O(x)=\sum_{n\ \rm odd}q^{n^2}\cos nx,\qquad \Theta(y)=\sum_{n}q^{n^2}\cos ny .$$

(ii) [Computer-assisted, rigorous; `mpmath.iv` interval arithmetic] $f$ vanishes at exactly one point of $[0,2\pi)^2$, namely $(\pi,\pi)$. Hence $v_k$ vanishes at exactly one point of the BZ, the corner $(\pi/A_1,\pi/A_2)$, for every $\gamma,\lambda>0$. The twist torus contains exactly one singular twist $\theta_0$, at which exactly one allowed momentum $k_*$ is a node, and $\theta_0\equiv(N_1\pi,N_2\pi)$ mod $2\pi$.

*Proof.* (i) In the Landau gauge used here, the plane LLL kernel is $P(r,r')=(2\pi)^{-1}e^{\pm\frac i2(x+x')(y-y')}e^{-|r-r'|^2/4}$. For lattice points $R=(n_1A_1,n_2A_2)$ and $R'=R+(d_1A_1,d_2A_2)$, its phase is $(-1)^{d_1d_2}$ times $e^{2\pi i\cdot(\text{integer})}$, because $A_1A_2=2\pi$. The torus projector is the twisted periodization of $P$, and for $k\in\Lambda(\theta)$ the twist phases cancel against $e^{ik\cdot L}$ on torus periods $L$. Summing over $R,R'$ gives $\frac{N_\phi}{2\pi}\sum_d(-1)^{d_1d_2}e^{-|d_A|^2/4}e^{ik\cdot d_A}=\frac{N_\phi}{2\pi}f$, since $e^{-A_i^2d_i^2/4}=q^{d_i^2}$. The factorized form follows by splitting $d_1$ by parity; the $\sin\cdot\sin$ terms cancel under $d_1\to-d_1$. The identity agrees to $5\times10^{-15}$ with the code's $\chi_k$ on 30 momenta of the $3\times5$ torus (`verify.py`).

(ii) The series are truncated at $|n|\le10$. Every remainder, including the factors $n$ and $n^2$ in derivatives, is bounded by $2q^{121/2}/(1-q^{11/2})<10^{-40}$, using $n^2q^{n^2/2}\le1$ for $n\ge3$. With $B_0=[\pi-\frac\pi8,\pi+\frac\pi8]^2$:

- (a) On each of 1024 sub-boxes of $B_0$, interval enclosures give $f_{xx}\ge0.525$ and $f_{xx}f_{yy}-f_{xy}^2\ge0.275$. So $f$ is strictly convex on $B_0$. Since $f\ge0$ by (i), $f$ has at most one zero in $B_0$.
- (b) On an adaptive dyadic cover of $[0,2\pi]^2\setminus B_0$ by 1008 boxes, the enclosure of $E(X)\Theta(Y)+O(X)\Theta(Y+\pi)$ is positive; the minimal lower bound is $0.043$.
- (c) $f$ is even, so its zero set is invariant under $(x,y)\mapsto(-x,-y)$, and a unique zero must lie at a point of order two. The points $(0,0)$, $(\pi,0)$ and $(0,\pi)$ are covered by (b).

A zero exists for a topological reason: $k\mapsto v_k$ is a bundle map $L_c\to L_f$, and if it never vanished it would give $L_c\cong L_f$, contradicting $C_{\rm band}=0\ne C_f$. So the zero is exactly $(\pi,\pi)$. (In fact $f(\pi,\pi)=0$ is the classical linear relation among coherent states on a lattice of cell area $2\pi$ [19, 20].) Finally, as $\theta$ ranges over the twist torus, $\Lambda(\theta)$ covers each point of the BZ exactly once. $\square$

The certificate takes 0.4 s. A negative control (the same certificate with the excluded box moved to $(\pi/2,\pi/2)$) fails, as it must.

### 3.2 The ground space at every twist

Identify the $f$-Fock and $c$-Fock spaces over the same momentum labels by $\iota$, and let $D=\prod_kv_k^{n_k}$.

**Lemma 3.1 [Theorem] (generic twist).** If $v_k\ne0$ for all $k\in\Lambda(\theta)$, then $\ker H_{\rm eff}(\theta,0)=D^{-1}\iota\,Z_N(\theta)$.

*Proof.* On Fock basis vectors, $\tilde A_\lambda=D^{-1}A_\lambda D$: the operator $A_\lambda$ removes two momenta $k,k'$ with some amplitude, and conjugation by $D$ produces the factor $v_kv_{k'}$. Since $\tilde A_\lambda^\dagger\tilde A_\lambda\ge0$, the kernel of $\sum_\lambda\tilde A^\dagger_\lambda\tilde A_\lambda$ is $\bigcap_\lambda\ker\tilde A_\lambda=D^{-1}\bigcap_\lambda\ker A_\lambda$. $\square$

This is the content of [1, Eq. (6)] at a generic twist. Now suppose exactly one allowed momentum $k_*$ is a node at the twist ($v_{k_*}=0$, $u_{k_*}=1$). Then $c_{k_*}$ does not appear in $\tilde A_\lambda$, so $n_{k_*}$ is conserved, as noted in [1]. Let $f_*$ be the annihilator of the LLL Bloch orbital at $k_*$, and define
$$K:=\{\phi\in Z_{N-1}:\ f_*\phi=0\},\qquad r:=\operatorname{rank}(f_*|_{Z_N}).$$

**Lemma 3.2 [Theorem] (singular twist).** In this situation, with $D_*=\prod_{k\ne k_*}v_k^{n_k}$:

(i) $\ker H_{\rm eff}(\theta_0,0)=c_{k_*}^\dagger D_*^{-1}\iota(K)\ \oplus\ D_*^{-1}\iota\,(Z_N\cap\ker f_*)$, and $\dim\ker H_{\rm eff}(\theta_0,0)=\dim K+3-r$ when $\dim Z_N=3$.

(ii) $f_*Z_N\subset K$, so $\dim K\ge r$ and the degeneracy is at least 3, with equality if and only if $K=f_*Z_N$.

(iii) The image of the three exact states at $\theta_0$ (the operator $T$ of §3.3 applied to $Z_N$) is $c_{k_*}^\dagger D_*^{-1}\iota(f_*Z_N)$, of dimension $r$. It equals $\ker H_{\rm eff}(\theta_0,0)$ if and only if $r=3$ and $K=f_*Z_N$, that is, if and only if $r=\dim K=3$.

*Proof.* (i) In the sector $n_{k_*}=1$, write the state as $c_{k_*}^\dagger\psi$, with $\psi$ an $(N-1)$-particle state on the modes $k\ne k_*$. Then $\tilde A_\lambda c_{k_*}^\dagger\psi=\pm c_{k_*}^\dagger\tilde A'_\lambda\psi$, where $\tilde A'_\lambda$ omits the terms containing $c_{k_*}$; these vanish anyway, since $v_{k_*}=0$. As in Lemma 3.1, $\psi$ is a zero mode if and only if $\chi=D_*\psi$ satisfies $A'_\lambda\chi=0$ for all $\lambda$. For $\chi$ with $k_*$ empty, $A_\lambda\chi=A'_\lambda\chi$, because the terms containing $f_*$ annihilate $\chi$. So the condition is $\chi\in Z_{N-1}$ with $f_*\chi=0$, that is $\chi\in K$. The sector $n_{k_*}=0$ is identical, with $N$ particles and the condition $\chi\in Z_N\cap\ker f_*$, whose dimension is $3-r$.

(ii) Each pair annihilator $A_\lambda$ is a sum of products of two annihilators, so it **commutes** with the single annihilator $f_*$: $A_\lambda f_*=f_*A_\lambda$. Hence $A_\lambda f_*\phi=f_*A_\lambda\phi=0$ for $\phi\in Z_N$, so $f_*Z_N\subset Z_{N-1}$; and $f_*^2=0$, so $f_*Z_N\subset K$. Since $\dim f_*Z_N=r$, the degeneracy $\dim K+3-r$ equals 3 if and only if $\dim K=r$, i.e. $K=f_*Z_N$.

(iii) At $\theta_0$ the factor for the empty momentum $k_*$ is $v_{k_*}=0$, so only components with $k_*$ occupied survive, and $T\phi=c^\dagger_{k_*}\otimes(\text{invertible})\,f_*\phi$ (§3.3). The image has dimension $r$. By (i) it can equal the kernel only if the second summand vanishes ($r=3$) and the first summand equals $c^\dagger_{k_*}D_*^{-1}\iota(f_*Z_N)$ ($K=f_*Z_N$). $\square$

### 3.3 The Chern number through a canonical line bundle

The operator $T=\prod_k(v_k+u_kc_{2;k}^\dagger f_k)$ of [1, Eq. (11)] depends on the phase conventions for $|f_k\rangle$ and $|c_k\rangle$. Under $|f_k\rangle\to e^{i\alpha_k}|f_k\rangle$ and $|c_k\rangle\to e^{i\beta_k}|c_k\rangle$ it changes by the *scalar* $\prod_ke^{i(\beta_k-\alpha_k)}$. To make this precise, let $\ell=\bigotimes_k\ell_k$ with $\ell_k\in{\rm Hom}(L_{f,k},L_{c,k})$, and define $T_\ell$ on $f$-Fock states as follows. Apply $\ell_k$ to each occupied momentum, and multiply by $\pi_k\ell_k\in{\rm End}(L_{f,k})=\mathbb C$ for each empty momentum, where $\pi_k$ is the orthogonal projection of $L_{c,k}$ onto $L_{f,k}$. With $\ell_k=|c_k\rangle\langle f_k|$ this recovers $T$, because $\pi_k\ell_k=\langle f_k|c_k\rangle=v_k$. Thus $T_\ell$ is a canonical bundle map
$$T:\ \mathcal L\otimes Z_N\longrightarrow \Lambda^N(\text{band}),\qquad \mathcal L_\theta:=\bigotimes_{k\in\Lambda(\theta)}{\rm Hom}(L_{f,k},L_{c,k}),$$
over $T^2_\theta$. Here $\mathcal L$ is a line bundle, because the tensor product of lines over the unordered set $\Lambda(\theta)$ is canonical, and $\Lambda(\theta+2\pi e_i)=\Lambda(\theta)$ is a relabelling. By Lemmas 3.1 and 3.2(ii), $T_\theta$ maps $\mathcal L_\theta\otimes Z_N(\theta)$ into $\ker H_{\rm eff}(\theta,0)$ at every twist.

**Theorem 3.3 [Theorem] (bundle identity).** Assume that $v_k$ vanishes at exactly one point of the BZ, and that for every $\theta\in T^2_\theta$:

- (a) $\dim Z_N(\theta)=3$;
- (b) $T_\theta$ is injective on $\mathcal L_\theta\otimes Z_N(\theta)$;
- (c) $\ker H_{\rm eff}(\theta,0)=T_\theta(\mathcal L_\theta\otimes Z_N(\theta))$.

Then the ground space $G(\theta)=\ker H_{\rm eff}(\theta,0)$ is three-dimensional at every twist, it is separated from the rest of the spectrum by $\min_\theta\lambda_4>0$, and
$$c_1(G)=c_1(Z_N)+3\,(C_{\rm band}-C_f).$$

*Proof.* By (b) and (c), $T$ is a continuous bundle isomorphism $\mathcal L\otimes Z_N\to G$; it is continuous because $\ell$ can be chosen as a smooth local section and $T_\ell$ depends polynomially on $\ell$. Hence $c_1(G)=3c_1(\mathcal L)+c_1(Z_N)$. For $c_1(\mathcal L)$, take Hermitian connections on $L_c$ and $L_f$ over the BZ. The induced connection on $\mathcal L$ has curvature $\sum_m k_m^*(F_c-F_f)$. Each $k_m:[0,2\pi]^2\to\mathrm{BZ}$ is an orientation-preserving affine bijection onto a cell of the momentum grid, and the cells tile the BZ. Hence $c_1(\mathcal L)=\frac{i}{2\pi}\int_{\rm BZ}(F_c-F_f)=C_{\rm band}-C_f$. Dimension 3 at every $\theta$ and continuity of $\lambda_4$ on the compact torus give $\min\lambda_4>0$. $\square$

The same computation with $L_c$ removed gives, for the determinant line of the full LLL,
$$c_1\Big(\Lambda^{N_\phi}{\rm LLL}\Big)=c_1\Big(\textstyle\bigotimes_{k\in\Lambda(\theta)}L_{f,k}\Big)=C_f, \tag{3.1}$$
because the Bloch orbitals $f_k$, $k\in\Lambda(\theta)$, form a basis of the $N_\phi$-dimensional space ${\rm LLL}(\theta)$ of LLL functions with twisted boundary conditions.

**The sign of $c_1(Z_N)$.** We now compute $c_1(Z_N)$ exactly, relative to $C_f$ and in the same orientation. We use the Landau-gauge orbitals
$$\varphi_j^{\theta}(x,y)=c\sum_{m\in\mathbb Z}e^{im\theta_1}\,g\big(x,y;\kappa_{j+mN_\phi}(\theta_2)\big),\qquad g(x,y;\kappa)=e^{i\kappa y}e^{-(x-\kappa)^2/2},\quad \kappa_n(\theta_2)=\frac{2\pi n+\theta_2}{L_2},$$
$j\in\{0,\dots,N_\phi-1\}$, which form a basis of ${\rm LLL}(\theta)$ for every $\theta\in\mathbb R^2$ [21]. Directly from this formula:

- (L1) $\varphi_j^{\theta+2\pi e_1}=\varphi_j^\theta$;
- (L2) $\varphi_j^{\theta+2\pi e_2}=\varphi_{j+1}^\theta$ for $j<N_\phi-1$, and $\varphi_{N_\phi-1}^{\theta+2\pi e_2}=e^{-i\theta_1}\varphi_0^\theta$;
- (L3) the two-body matrix elements of $H_{V_1}$ in this basis depend on $\theta_1$ only. Indeed, $\varphi_j^{(\theta_1,\theta_2+\delta)}=\mathcal M_{\delta}\varphi_j^{(\theta_1,\theta_2)}$ with $\mathcal M_\delta=e^{iay}\tau_x(a)$, $a=\delta/L_2$, where $\tau_x$ is the translation in $x$. The operator $\mathcal M_\delta\otimes\mathcal M_\delta$ commutes with any translation-invariant two-body interaction, because the phases $e^{ia(y_1+y_2)}$ and a common translation both commute with a function of $r_1-r_2$.

So in the Slater-determinant frame $\{\Phi_S(\theta)\}$ ($S\subset\{0,\dots,N_\phi-1\}$, $|S|=N$) of the $N$-particle Fock bundle $\mathcal B_N$ over $T^2_\theta$, the frame is $2\pi$-periodic in $\theta_1$, and across $\theta_2\to\theta_2+2\pi$ it is glued by a monomial unitary $P_N(\theta_1)$: a cyclic relabelling of orbitals with fermionic signs and one phase $e^{\mp i\theta_1}$ per particle that wraps around. The matrix of $H_{V_1}$ in this frame is a function $H(\theta_1)$ alone, and $P_N(\theta_1)$ commutes with it.

**Lemma 3.4 [Theorem] (exact clutching; $c_1(Z_N)=C_f$).** On a rectangular torus as in §3.1 (any cell aspect ratio), assume (a) of Theorem 3.3. Then $c_1(Z_N)=C_f$, where both Chern numbers refer to the orientation of $T^2_\theta$ fixed in §3.1.

*Proof.* Applying $P_N$ $N_\phi$ times moves every particle once around the cycle of orbitals. Each particle wraps exactly once, and each wrap contributes the same phase $e^{i\sigma\theta_1}$, with $\sigma\in\{\pm1\}$ fixed by the direction of the identification. It also contributes the fermionic sign $(-1)^{N-1}$, and $(-1)^{N(N-1)}=1$. Hence
$$P_N(\theta_1)^{N_\phi}=e^{i\sigma N\theta_1}\,\mathbf 1 .\tag{3.2}$$
Let $V\subset\mathcal B_N$ be a rank-$d$ subbundle whose fibre in this frame is a subspace $V(\theta_1)$ depending continuously and $2\pi$-periodically on $\theta_1$ alone, and invariant under $P_N(\theta_1)$. A complex vector bundle over a circle is trivial, so $V(\theta_1)$ has a continuous periodic orthonormal frame $e(\theta_1)$. Then $V$ is the clutching of the trivial bundle over the cylinder by $g(\theta_1)=e^\dagger P_Ne$, and
$$c_1(V)=\epsilon\,\deg\big(\theta_1\mapsto\det g(\theta_1)\big),$$
where $\epsilon\in\{\pm1\}$ depends only on the orientation conventions. It is the same for every $N$, $d$ and $V$. Now $\det g=\det(P_N|_{V(\theta_1)})$, and by (3.2) $(\det g)^{N_\phi}=e^{i\sigma dN\theta_1}$. Hence $\det g(\theta_1)\,e^{-i\sigma dN\theta_1/N_\phi}$ is continuous with values in the $N_\phi$-th roots of unity, so it is constant, and
$$c_1(V)=\epsilon\sigma\,\frac{dN}{N_\phi}. \tag{3.3}$$
Apply (3.3) to $N=N_\phi$ and $V=\mathcal B_{N_\phi}=\Lambda^{N_\phi}{\rm LLL}$, which has rank one and a constant fibre: $c_1=\epsilon\sigma$. By (3.1), $\epsilon\sigma=C_f$. Apply (3.3) to $V=Z_N$. Its fibre is $\ker H(\theta_1)$, which depends on $\theta_1$ alone by (L3), is $P_N$-invariant because $P_N$ commutes with $H(\theta_1)$, has $d=3$ by (a), and $N=N_\phi/3$. This gives $c_1(Z_N)=C_f\cdot 3\cdot\frac13=C_f$. $\square$

The clutching description of the Laughlin bundle is classical: it is the center-of-mass magnetic-translation structure of Haldane and Haldane–Rezayi [22, 21], and $|c_1(Z_N)|=1$ is the NTW value [18] (see also the degree computation of Burban–Klevtsov [23]). What Lemma 3.4 adds is the sign, fixed relative to $C_f$ in one and the same frame and orientation. Neither the orientation sign $\epsilon$ nor the direction $\sigma$ needs to be determined, because only the product $\epsilon\sigma$ enters and it is calibrated by (3.1). `verify.py` checks (3.2) exactly, in integer arithmetic on every Fock basis state of $3\times3$, $3\times5$ and the filled level. It also checks numerically that $\det(P_N|_{Z_N})(\theta_1)\,e^{-i\theta_1}$ is constant to $5\times10^{-15}$ on $3\times3$, $3\times5$ and $2\times6$, with the same signed winding $+1$ as for the filled level. A reversed clutching, with the opposite winding, is rejected.

**Corollary 3.5 [Theorem].** Under the hypotheses of Theorem 3.3,
$$c_1(G)=3C_{\rm band}-2C_f,\qquad C_{\rm avg}=\tfrac13c_1(G)=C_{\rm band}-\tfrac23C_f .$$
For $C_{\rm band}=0$ and $C_f=1$ (the convention of [1]) this is $C_{\rm avg}=-2/3$. For $C_{\rm band}=2$ and $C_f=1$ it is $4/3$, the value reported in [1, Fig. 4] for a $C=2$ band. Their $C=2$ computation, however, also includes a $V_1$ interaction in the $c_2$ orbital, which is not of the form assumed here, so the corollary applies only to the version with interaction in $f$ alone.

**Where the hypotheses come from.**

- (a) holds for every $\theta$ as soon as it holds for one, because twists act on the LLL by many-body magnetic translations, which commute with $V_1$ [22].
- At every non-singular twist, Lemma 3.1 gives $T_\theta=(\prod_kv_k)D^{-1}\iota$ up to a scalar, and (b) and (c) hold.
- By the single-node assumption there is exactly one singular twist $\theta_0$ (Lemma 3.0(ii) for our regularization). There, by Lemma 3.2(iii), (b) holds if and only if $r=3$, and, given (b), (c) holds if and only if $\dim K=3$.

The hypotheses therefore reduce to two finite-dimensional conditions on the LLL alone, independent of $u$ and $v$:
$$\textbf{(H}_r\textbf{)}\ \ker(H^{(N)}_{V_1}+f_*^\dagger f_*)=0,\qquad\textbf{(H}_K\textbf{)}\ \dim\ker(H^{(N-1)}_{V_1}+f_*^\dagger f_*)=3 .$$
Both summands are positive semidefinite, so the kernels are intersections. By magnetic-translation covariance, these conditions are the same for every grid orbital $f_*$; they depend only on the torus.

**Injectivity versus equality with the spectral ground space.**

- (H$_r$) alone (injectivity at $\theta_0$, $r=3$) makes the explicit family $E(\theta):=T_\theta(\mathcal L_\theta\otimes Z_N(\theta))$ a rank-three subbundle of the zero-energy space, and the proofs above give $c_1(E)=3C_{\rm band}-2C_f$.
- $E$ coincides with the spectral bundle of the lowest three states if and only if, in addition, (H$_K$) holds.
- If (H$_r$) fails, as on $3\times3$ where $r=2$ (Table 1), then $E(\theta_0)$ has rank two while $E(\theta)$ has rank three at every other twist. $E$ is then not a rank-three bundle, and we make no claim about it.

**Comparison with the End Matter of [1].** The End Matter obtains $C_{\rm avg}=\frac13-w$ in two steps. First, it deforms $s^2\to0$, asserting that $C_{\rm avg}$ "cannot change with $s^2$" because "the three states stay normalized and linearly independent". Second, it applies a Stokes argument around $\theta_0$. Two points need care:

1. Constancy in $s^2$ of the Chern number of the *lowest three states* requires that they stay separated by a gap at every twist, including $\theta_0$. That is (H$_r$) together with (H$_K$), and it does not follow from linear independence.
2. Identifying the explicit family $T|\phi_{0;a}\rangle_f$ with "the three degenerate ground states" at $\theta_0$ is hypothesis (c). By Lemma 3.2(iii) it needs $r=3$ and $K=f_*Z_N$, and it fails whenever $\dim K>3$.

Under (H$_r$) and (H$_K$), Theorem 3.3, Lemma 3.4 and Corollary 3.5 give the answer of [1], $C_{\rm avg}=1/3-w$ with $w=C_f-C_{\rm band}=1$, without the $s^2\to0$ limit and with the sign derived rather than assumed.

### 3.4 When do (H$_r$) and (H$_K$) hold?

We solved the LLL $V_1$ problem on rectangular tori with square cells, in Landau gauge. With $b=N_1^{-1/2}\sum_nc_{N_2n}$ (a grid Bloch orbital), we computed $Z_N$, $Z_{N-1}$ and $K=\ker(b|_{Z_{N-1}})$. As consistency checks, $\dim Z_N=3$ on all tori, and $\dim Z_{N-1}=N^2(N+1)/2$, the torus count of three-quasihole states.

**Table 1. [Numerical, double precision; next nonzero eigenvalue $\ge 10^{-2}$, zero eigenvalues $\le10^{-15}$. The $3\times5$ row is proved rigorously in Proposition 3.6.]**

| torus $N_1\times N_2$ | $N$ | $\dim Z_{N-1}$ | $\dim K$ | $r$ | ground degeneracy at $\theta_0$ ($=\dim K+3-r$) |
|---|---|---|---|---|---|
| $3\times3$ | 3 | 18 | 10 | 2 | 11 |
| $3\times4$, $2\times6$ (and transposes) | 4 | 40 | 9 | 3 | 9 |
| $3\times5$, $5\times3$ | 5 | 75 | **3** | 3 | **3** |
| $3\times6$, $6\times3$ | 6 | 126 | 4 | 3 | 4 |
| $2\times9$ | 6 | 126 | **3** | 3 | **3** |
| $3\times7$ | 7 | 196 | **3** | 3 | **3** |
| $4\times6$, $3\times8$, $2\times12$ | 8 | 288 | **3** | 3 | **3** |
| $3\times9$ | 9 | 405 | **3** | not computed | $6-r$ ($=3$ iff $r=3$) |

For $3\times9$ only $Z_{N-1}$ and $K$ were computed. The values of $\dim K$ do not change when the cell aspect ratio is varied ($0.7$, $1.37$ and $2.0$ were tested on $3\times3$, $3\times4$ and $3\times5$).

**Independent cross-check of Lemma 3.2 [Numerical].** In our band model ($\gamma=1$, $\lambda=3$), a different code in the band basis counts the exact zero modes of $H_{\rm eff}(\theta_0,0)$. The counts are $11, 9, 9, 3, 4, 3$ on $3\times3$, $3\times4$, $2\times6$, $3\times5$, $3\times6$, $2\times9$. At a generic twist the count is $3$ on all of them.

**Proposition 3.6 [Computer-assisted, rigorous].** On the $3\times5$ torus with square cells:
- $H^{(5)}_{V_1}$ has at most three nonpositive eigenvalues;
- $\ker(H^{(5)}_{V_1}+b^\dagger b)=0$;
- $H^{(4)}_{V_1}+b^\dagger b$ has at most three nonpositive eigenvalues.

Combined with the existence of the three Laughlin torus states [21] and with $\dim K\ge r$ (Lemma 3.2(ii)), this gives $\dim Z_5=3$, $r=3$ and $\dim K=3$. So (H$_r$) and (H$_K$) hold on the rectangular square-cell $3\times5$ torus. Theorem 3.3, Lemma 3.4 and Corollary 3.5 then apply to every band of the form of §3.1 on this torus whose $v_k$ vanishes at exactly one point of the BZ. By Lemma 3.0 this includes our regularization for every $\gamma,\lambda>0$. Hence, **on this torus and in this model, the spectral ground bundle at $\Delta=0$ has $c_1=-2C_f$, i.e. $c_1=-2$ for $C_f=1$ [Theorem + computer-assisted].** The LLL problem depends on the torus geometry, so the triangular $3\times5$ torus of [1] is a different case and is **not** covered.

*The certificate.* Every step is exact or carries an explicit outward bound (log in `cert_output.txt`).

1. *Coefficients from the exact geometry.* The matrix elements of $V_1$ are $2\pi$-normalized lattice sums
$$\tau(t_c,u_c)=\frac{1}{2A}\sum_{t\equiv t_c\ (N_\phi)}\sum_{s\in\mathbb Z}(1-q^2_{st})\,e^{-q^2_{st}/2}\cos\frac{2\pi su_c}{N_\phi},\qquad q^2_{st}=2\pi\Big(\frac{s^2}{N_1^2}+\frac{t^2}{N_2^2}\Big),\quad A=2\pi N_\phi ,$$
corresponding to $L_i=N_i\sqrt{2\pi}$, with no floating-point length. The box $|s|\le23$, $|t|\le38$ is summed in Arb ball arithmetic [24] at 160 bits, or in `mpmath.iv` when `python-flint` is absent. The remainder is bounded rigorously by
$$\frac{4e^{-3/4}}{2A}\big[R(a,23)\,\Theta_b+\Theta_a\,R(b,38)\big],\qquad a=\tfrac{\pi}{2N_1^2},\ b=\tfrac{\pi}{2N_2^2},$$
where $\Theta_c=1+\sqrt{\pi/c}\ge\sum_ne^{-cn^2}$ and $R(c,S)=2e^{-c(S+1)^2}/(1-e^{-2c(S+1)})\ge\sum_{|n|>S}e^{-cn^2}$; this uses $|(1-x)e^{-x/2}|\le4e^{-3/4}e^{-x/4}$ for $x\ge0$. The remainder is at most $3.4\times10^{-43}$. Each entry is stored as a double-precision midpoint and a radius rounded upward; the maximal radius is $6.1\times10^{-19}$.
2. *Pair amplitudes.* Each antisymmetrized amplitude is a signed sum of four table entries. Its midpoint is obtained with the correctly rounded summation `math.fsum`, and its radius is the sum of the four radii plus the rounding error. All 735 momentum-allowed index quadruples are kept, whether or not their midpoint vanishes.
3. *All matrix entries.* Every contribution $\pm W$ (and $\pm1/N_1$ from $b^\dagger b$) to every entry $(i,j)$ is listed. Midpoints are summed with `math.fsum`, and radii are added with an upward inflation. This gives a matrix $E$ with $|M_{ij}-(M_f)_{ij}|\le E_{ij}$ for **all** $i,j$. An entry that receives no contribution is a structural zero of the exact matrix; an entry whose contributions cancel keeps the full sum of their radii. No count of nonzero entries enters.
4. *Norm bound.* $M$ is symmetric. We set $M_s=\frac12(M_f+M_f^T)$ and $E_s=\frac12(E+E^T)$ plus the rounding error. Then $\|M-M_s\|_2\le\|E_s\|_2\le\eta:=\min(\max_i\sum_j(E_s)_{ij},\ \|E_s\|_F)$, by monotonicity of the spectral norm on nonnegative matrices. On the five momentum blocks, $\eta\le1.2\times10^{-15}$.
5. *Inertia.* By Weyl's inequality, $\lambda_j(M)\ge\lambda_j(M_s-\eta I)$. For each block we compute $B=Q^T(M_s-\eta I)Q$ with a floating-point eigenvector matrix $Q$, apply Gershgorin discs to $B$ and to $Q^TQ$ (which certifies that $Q$ is nonsingular), and use Sylvester's law of inertia. Discs not certified positive must be disjoint from the certified ones, so that the count is exact. Two independent backends are used: (α) IEEE-754 double products with the a-priori componentwise bound $|{\rm fl}(XY)-XY|\le\gamma_n|X||Y|$, $\gamma_n=nu/(1-nu)$, $u=2^{-53}$ [25, §3.5], valid for any summation order and assuming a conventional $O(n^3)$ BLAS; (β) Arb ball arithmetic [24], which needs no assumption on the BLAS.

Both backends certify the three statements, with certified positive eigenvalues of $M_s-\eta I$ at least $3.33\times10^{-2}$, $1.81\times10^{-2}$ and $2.04\times10^{-3}$ respectively, in 3 s and 35 s. Two negative controls can fail and do not: on $3\times3$ the $\dim K\le3$ certificate fails, as it must since $\dim K=10$ there, and the injectivity certificate leaves one disc uncertified, consistent with $r=2$.

**What fails on the other tori.** On $3\times3$, $3\times4$, $2\times6$ and $3\times6$, hypothesis (c) fails at $\theta_0$ **[Numerical]**, and on $3\times3$ hypothesis (b) fails too. The flat-band "lowest three states" of [1, Eq. (7)] are then degenerate with further states at $\theta_0$, and their Chern number is undefined at $\Delta=0$. The tori of [1] ($4\times6$, $5\times6$, $6\times6$) are larger. On $4\times6$ with rectangular cells we find (H$_K$) and (H$_r$) satisfied **[Numerical]**, consistent with the three-fold degeneracy and finite gap reported in [1, Figs. 1(d), 2(a)]. We have not tested the triangular geometry of [1] or $N_\phi\ge30$.

### 3.5 Many-body Chern numbers for $\Delta>0$

**Corollary 3.7 [Theorem + computer-assisted].** On the square-cell $3\times5$ torus with our regularization, there is $\Delta_1>0$ such that the lowest-three gap of $H_{\rm eff}(\theta,\Delta)$ is open at every twist for $0\le\Delta<\Delta_1$, and the spectral bundle of the lowest three states has $c_1=-2C_f$ throughout this range. Quantitatively, $\Delta_1\ge G(0)/(2\Sigma_N)$, where $G(0)=\min_\theta(\lambda_4-\lambda_3)(\theta,0)>0$ and $\Sigma_N$ is the sum of the $N$ largest values of $|u_k|^2$, which bounds $\|\partial_\Delta H_{\rm eff}\|$ on the $N$-particle space.

*Proof.* By Proposition 3.6, Theorem 3.3 and Corollary 3.5, $G(0)>0$ and $c_1=-2C_f$ at $\Delta=0$. Weyl's inequality gives $|G(\Delta)-G(0)|\le2\Sigma_N\Delta$, and the Chern number is constant along gapped paths (Corollary 2.2). $\square$

The value of $G(0)$ is known only numerically (minimal mesh gap $6.1\times10^{-3}$ at $M=11$, which is an upper bound for $G(0)$ up to rounding), so we state no numerical value for $\Delta_1$. No globally gapped range of $\Delta$ with a Chern number other than $-2C_f$ is established on this torus.

**FHS computations [Numerical].** We compute the Chern number of the lowest three states of $H_{\rm eff}(\theta,\Delta)$ by the Fukui–Hatsugai–Suzuki (FHS) method [26] on an $M\times M$ twist mesh, in the band-orbital basis. This is a global frame of the band over $T^2_\theta$, glued at $\theta_i\to\theta_i+2\pi$ by a *constant* relabelling of momenta with fermionic signs (verified: $H(\theta+2\pi e_i)=PH(\theta)P^\dagger$ to $10^{-16}$). Because the transition functions are constant, the FHS sum computes $c_1$ of the ground bundle whenever that bundle is defined, i.e. whenever the gap is open at *every* twist.

Results on $3\times5$ ($\gamma=1$, $\lambda=3$):

- $\Delta=0$: $c_1=-2$ for $M=4$, $6$ and $11$; at $M=11$ the minimal mesh gap is $6.1\times10^{-3}$ and the minimal link overlap $0.47$. This agrees with Corollary 3.7 in the orientation of our mesh, which is therefore one with $C_f=+1$. A coarse mesh, $M=5$, gives $-1$ with minimal link overlap $0.18$: the Berry curvature is concentrated near $\theta_0$. With $\lambda=6$, $M=11$ gives $-1$ (overlap 0.21) and $M=21$ gives $-2$ (overlap 0.46).
- $\Delta>0$ ($M=11$; the mesh is odd, so $\theta_0=(\pi,\pi)$ is *not* a mesh point):

| $\Delta$ | FHS output | minimal mesh gap | minimal link overlap | status |
|---|---|---|---|---|
| 0 | $-2$ | $6.1\times10^{-3}$ | 0.47 | agrees with Corollary 3.7 |
| 0.02 | $-1$ | $5.6\times10^{-3}$ | 0.27 | discretization output only, see below |
| 0.05 | — | $3.7\times10^{-5}$ | — | gap nearly closed on the mesh |
| 0.1 | — | $6.4\times10^{-6}$ | — | gap nearly closed on the mesh |
| 0.3 | — | $\le10^{-15}$ | — | gap closed on the mesh |

**The $\Delta=0.02$ entry has no spectral-topological meaning.** The crossing of §3.6 occurs at $\Delta_*\approx0.018$. For $\Delta=0.02>\Delta_*$, at $\theta_0$ the two lowest levels lie in the sector $n_{k_*}=0$ ($\approx0.022133$, a degenerate pair), and the next two in the sector $n_{k_*}=1$ ($\approx0.023648$, also a degenerate pair). So $\lambda_3=\lambda_4$ at $\theta_0$; an even mesh containing $\theta_0$ also detects this closure. The odd mesh misses this point, so its positive minimal gap does not imply that the lowest-three bundle exists, and the output $-1$ is only a property of the discretization. For $\Delta\ge0.05$ the gap nearly or exactly closes on the mesh, and we assign nothing. These finite-size data say nothing about the transition reported in [1] on larger tori.

### 3.6 An exact level crossing at the singular twist

**Theorem 3.8 [Theorem].** Fix a torus whose grid contains the node $k_*$ at $\theta_0$, and suppose (H$_r$) and (H$_K$) hold. Let $S\subset\Lambda(\theta_0)\setminus\{k_*\}$ with $|S|=N$, and set $b_S=\sum_{k\in S}|u_k|^2$ and $a_S=\langle S|H_{\rm int}|S\rangle$ (Slater determinant). If $b_S<1$, then for some $\Delta_*\in(0,a_S/(1-b_S)]$,
$$\lambda_3(H_{\rm eff}(\theta_0,\Delta_*))=\lambda_4(H_{\rm eff}(\theta_0,\Delta_*)).$$
If instead $\dim\ker H_{\rm eff}(\theta_0,0)=\dim K+3-r>3$, which happens whenever $\dim K>r$, then $\lambda_3=\lambda_4$ already at $\Delta=0$. The only case not covered is $\dim K=r<3$, which we never observed.

*Proof.* $n_{k_*}$ commutes with $H_{\rm eff}(\theta_0,\Delta)$, and $u_{k_*}=1$. In the sector $n_{k_*}=1$, $H_{\rm eff}\ge\Delta$, because the interaction and $\Delta|u_k|^2n_k$ are positive semidefinite for $\Delta\ge0$. In the sector $n_{k_*}=0$, the variational bound gives $E_0(\Delta)\le a_S+b_S\Delta<\Delta$ for $\Delta>a_S/(1-b_S)$. Suppose $\lambda_3<\lambda_4$ on $[0,\Delta_1]$ with $\Delta_1$ slightly above $a_S/(1-b_S)$. Then the spectral projection $P(\Delta)$ onto the lowest three states is continuous and commutes with $n_{k_*}$, so ${\rm tr}(Pn_{k_*})$ is a continuous integer, hence constant. Under (H$_r$) and (H$_K$), Lemma 3.2 gives ${\rm tr}(P(0)n_{k_*})=3$. But at $\Delta_1$ the ground state lies in the sector $n_{k_*}=0$, so ${\rm tr}(P(\Delta_1)n_{k_*})\le2$, a contradiction. The second statement is Lemma 3.2. $\square$

**On $3\times5$ (our regularization).** The bound is $\Delta_*\le a_S/(1-b_S)=0.2040$, with $b_S=0.1631$ and $a_S=0.1707$. The inputs are evaluated in double precision, so this number is [Numerical]; Theorem 3.8 itself is exact. Numerically, the $n_{k_*}=1$ and $n_{k_*}=0$ ground levels cross near $\Delta\approx0.018$, and at $\theta_0=(\pi,\pi)$ the levels come in degenerate pairs, so $\lambda_3=\lambda_4$ on a whole interval of $\Delta$ after the crossing **[Numerical]**. Theorem 3.8 is the finite-volume counterpart of the statement in [1] that "$n_{k=0}=1$ for $\Delta<\Delta_c$ and $n_{k=0}=0$ for $\Delta>\Delta_c$". It makes no claim about the thermodynamic limit, about $\Delta_c$, or about a Dirac cone.

---

## 4. Remark on Gaussian lattice Maxwell–Chern–Simons theory (known results)

**Remark 4.1 [Known [5]; elementary minimization].** Peng et al. [5] give a Hamiltonian lattice formulation of compact MCS theory on a spatial square lattice with continuous time. In [5, §5.2] they solve its quadratic (instanton-free) sector analytically and obtain, for lattice spacing $a$,
$$\omega^2=\frac{2(1-\cos q_1)+2(1-\cos q_2)}{a^2}+\Big(\frac{ke^2}{4\pi}\Big)^2\big[2+2\cos(q_1+q_2)\big].$$
With $a=1$, $e^2=g^2$ and $m=kg^2/2\pi$ this is $\omega^2=4\sin^2\frac{q_1}2+4\sin^2\frac{q_2}2+m^2\cos^2\frac{q_1+q_2}2$. Their Fig. 5 and its discussion identify the threshold $\lambda=(ke^2a/4\pi)^2=1/2$, i.e. $m^2a^2=2$, beyond which the band minimum leaves $q=0$, and the staggered modes on the lines $q_1+q_2=\pi$, where the formula gives $\omega=2/a$ for every $k$. Their continuum limit reproduces the topological mass $ke^2/2\pi$ of Deser–Jackiw–Templeton [27]. The only additional statement we make is the elementary closed form of the minimum,
$$\Gamma(m):=\inf_q\omega(q)=\begin{cases}|m|,&m^2\le2,\\ 2\sqrt{1-m^{-2}},&m^2\ge2,\end{cases}$$
which follows by writing $4\sin^2\frac{q_1}2+4\sin^2\frac{q_2}2=4-4\cos s\cos d\ge4-4|\cos s|$ with $s=\frac{q_1+q_2}2$, $d=\frac{q_1-q_2}2$, and minimizing $4-4c+m^2c^2$ over $c\in[0,1]$. We have not seen this closed form written out in [5, 6], but it is a one-line consequence of the formula of [5], and we claim nothing new about the dispersion, the threshold or the staggered modes. `verify.py` re-derives the same dispersion symbolically for a cup-product Lagrangian with $A_0$ coupled to $B(r)+B(r-\hat x-\hat y)$, checks gauge invariance of that Lagrangian, and checks it against a real-space computation on small tori.

**Spacetime lattice.** Xu and Chen [6] define a $U(1)$ Chern–Simons–Maxwell theory on a spacetime cubic lattice with a Villainized gauge field and with monopoles forbidden by a Lagrange multiplier. In [6, §3] the bulk propagator is $G_0^{-1}\propto(2-2\cos\omega)-c^2(2-2\cos q_x)-c^2(2-2\cos q_y)-m^2c^4\,[1+\cos(q_x+q_y+\omega)]/2$ with $mc^2=ke^2/2\pi$. They discuss the regime of small $c^2$, where the spectrum is band-like with a spatial lattice and effectively continuous time. Formally, in that regime the propagator has the same structure as the formula above, with $\cos(q_x+q_y+\omega)\to\cos(q_x+q_y)$; we have not checked their normalizations against ours in detail. As the Maxwell coefficient $1/e^2\to0$ they find zero modes on $q_x+q_y-\omega=\pi$ (mod $2\pi$), which they argue are not legitimate spectrum. They argue that any $1/e^2>0$ leaves a gap of order one at the lattice scale, and they find $|k|$ ground states on the three-torus. The lattice Chern–Simons kernel obstruction (zeros on $\sum_\mu p_\mu=(2n+1)\pi$, lifted by a Maxwell term) goes back to Berruto–Diamantini–Sodano [28]. The staggered set $p_1+p_2=\pi$ and its removal by a framing constraint in the modified-Villain theory are due to Jacobson–Sulejmanpasic [29, 30]. Earlier lattice CS work includes [31, 32, 33]; pure CS theory is topological [34].

**Compact theories: what is and is not known.** Compact $U(1)$ without a CS term confines, with a gap generated by monopoles [35]; Göpfert–Mack [36] gave a rigorous treatment in the Villain formulation. With a CS term, monopole effects are suppressed [37, 38, 39]. Two explicit compact formulations are now available. Peng et al. [5] suppress instantons by a hard constraint and impose a Gauss law and two global (large-gauge) constraints. Their spectrum is then solved exactly, with the gap above and a $k$-fold degeneracy on the torus for integer $k$. Xu–Chen [6] forbid monopoles on the spacetime lattice and obtain $|k|$ ground states and a lattice-scale gap, argued from the explicit propagator. An unqualified claim that no compact lattice Maxwell–CS theory with an explicitly known gap exists would therefore be false: in these monopole-free compact formulations the gauge-invariant dynamics is quadratic, the global constraints only select topological sectors, and the gap is computed explicitly. What we are not aware of is a rigorous construction with a proved, volume-uniform gap in a compact formulation where monopole or instanton configurations are dynamical, so that their suppression by the CS term has to be proved rather than imposed. We are likewise unaware of one for non-abelian Yang–Mills–CS theory in 2+1 dimensions, whose topological mass is perturbative [27]. Here "construction" means a mathematical construction in the sense of constructive field theory, which neither [5] nor [6] attempts, and which we do not attempt either.

---

## 5. Context: $\theta=\pi$ in four dimensions [Physics]

Changes of a topological response forcing a gap to close or a vacuum to degenerate also appear in 4D $SU(N)$ Yang–Mills theory at $\theta=\pi$. Gaiotto–Kapustin–Komargodski–Seiberg [40] show the following. For **even** $N$ there is a mixed anomaly between CP and the $\mathbb Z_N$ one-form symmetry at $\theta=\pi$, so $\theta=\pi$ cannot be realized by a trivially gapped CP-invariant vacuum [40, §2.2]. For **odd** $N$ there is no such anomaly at $\theta=\pi$ alone; the obstruction is that no single counterterm preserves CP at both $\theta=0$ and $\theta=\pi$, so the infrared theories at $0$ and $\pi$ cannot both be trivial with unbroken CP [40, §2.3]. In a Hamiltonian formulation CP is unitary, while time reversal is antiunitary. These are continuum physics statements. A rigorous lattice version would need, at least, a lattice $\theta$-term with exact CP at $\theta=\pi$ (achieved for abelian theories in the modified Villain formulation [41]; for $SU(N)$ the topological charge is an integer only on admissible fields [42]), exact center and 't Hooft-flux operators with the projective algebra, and control of the infinite-volume limit. Even then, the constraint concerns $\theta=\pi$ (even $N$) or the pair $\{0,\pi\}$ (odd $N$), and gives no information on the gap at $\theta=0$, which is the subject of the Clay problem [43]. Nothing in this paper bears on that problem. Related rStation papers by the same authors treat a spectral bound for Wilson loops in terms of the charged-sector gap [44] and finite-volume purity certificates for transfer-matrix gaps [45]; we neither use nor duplicate them.

---

## 6. Open problems

1. **[Conjecture]** (H$_K$) and (H$_r$) hold for all sufficiently large two-dimensional tori, say $\min(N_1,N_2)\ge2$ and $N_\phi\ge 21$, for both rectangular and triangular cells. Table 1 supports this but is far from a proof. A proof would make the exact Chern number of [1] a theorem for all large tori, by Theorem 3.3, Lemma 3.4 and Corollary 3.5.
2. A rigorous certificate for the larger tori of Table 1. The present method scales as the cube of the block dimension, so $N_\phi=24$ is within reach of the float backend.
3. A rigorous lower bound on $G(0)$ on $3\times5$, which would make $\Delta_1$ in Corollary 3.7 explicit.
4. A proof that the lowest-three gap is open on some globally gapped range of $\Delta$ beyond the crossing of Theorem 3.8 on some torus, with a Chern number different from $-2C_f$.

---

## 7. Verification

`verify.py` runs 58 numbered PASS/FAIL checks (57 without `python-flint`) in about 5 minutes on two cores. It needs `numpy`, `scipy`, `sympy` and `mpmath`. If `python-flint` is installed, the certificate of Proposition 3.6 is repeated in Arb ball arithmetic. Without it, that check is reported as skipped and not counted, and the remaining certificate (float backend with a-priori bounds; table in `mpmath.iv`) is complete. The output is `verify_output.txt`, and the certificate log is `cert_output.txt`. The checks cover:

- QWZ: the exact minimum, Chern numbers, and the equality case of Theorem 2.1;
- the LLL $V_1$ counts of Table 1 (the subset up to $N_\phi=18$, for runtime) and the band-model zero-mode counts of Lemma 3.2;
- validated zero isolation (Lemma 3.0);
- the certificate of Proposition 3.6 (both backends);
- Lemma 3.4: the identity (3.2) in exact integer arithmetic; the orbital gluing (L1)–(L2); the constancy of $\det(P_N|_{Z_N})e^{-i\theta_1}$ and its signed winding $+1$, equal to that of the filled level;
- FHS $c_1=-2$ at $\Delta=0$;
- Theorem 3.8 and the degeneracy $\lambda_3=\lambda_4$ at $\theta_0$ for $\Delta=0.02$;
- Remark 4.1: the symbolic dispersion and gauge invariance, the closed-form minimum, and the real-space cross-check.

Negative controls, each able to fail, include: the QWZ gap at $m=0$ detected as closed; a wrong Chern number rejected; the zero-isolation certificate failing when the excluded box is misplaced; the $\dim K\le3$ certificate failing on $3\times3$; the value $+1$ rejected for the band ground bundle; a coarse FHS mesh flagged by its small link overlaps; the reversed clutching rejected by the signed winding test; and the MCS gap at $k=0$ detected as zero.

The supplement contains the stand-alone scripts (`cert2.py`, `zeros.py`, `clutch.py`, the ED, FHS and level-crossing codes), the logs of the longer runs ($N_\phi=21,24,27$; FHS scans), `verify_output.txt` and `cert_output.txt`.

---

## References

[1] B. Zhou and Y.-H. Zhang, *Mixed-valence fractional Chern insulators and fractionalized Fermi liquid in a topologically trivial band*, arXiv:2611.37958v1 (2026).

[2] N. Read and D. Green, *Paired states of fermions in two dimensions with breaking of parity and time-reversal symmetries and the fractional quantum Hall effect*, Phys. Rev. B 61 (2000) 10267.

[3] A. N. Redlich, *Gauge noninvariance and parity nonconservation of three-dimensional fermions*, Phys. Rev. Lett. 52 (1984) 18; *Parity violation and gauge noninvariance of the effective gauge field action in three dimensions*, Phys. Rev. D 29 (1984) 2366.

[4] A. J. Niemi and G. W. Semenoff, *Axial-anomaly-induced fermion fractionization and effective gauge-theory actions in odd-dimensional space-times*, Phys. Rev. Lett. 51 (1983) 2077.

[5] C. Peng, M. C. Diamantini, L. Funcke, S. M. A. Hassan, K. Jansen, S. Kühn, D. Luo and P. Naredi, *Hamiltonian lattice formulation of compact Maxwell–Chern–Simons theory*, arXiv:2407.20225v3, §5.2 and Fig. 5; Phys. Rev. D, doi:10.1103/rrzw-s456.

[6] Z.-A. Xu and J.-Y. Chen, *Lattice Chern–Simons–Maxwell theory and its chirality*, JHEP 08 (2025) 062, arXiv:2410.11034v3, §3.

[7] T. Kato, *Perturbation Theory for Linear Operators*, Springer (1966/1995).

[8] R. Bhatia, *Matrix Analysis*, Springer (1997).

[9] X.-L. Qi, Y.-S. Wu and S.-C. Zhang, *Topological quantization of the spin Hall effect in two-dimensional paramagnetic semiconductors*, Phys. Rev. B 74 (2006) 085308.

[10] M. B. Hastings and S. Michalakis, *Quantization of Hall conductance for interacting electrons on a torus*, Commun. Math. Phys. 334 (2015) 433.

[11] S. Bachmann, A. Bols, W. De Roeck and M. Fraas, *Quantization of conductance in gapped interacting systems*, Ann. Henri Poincaré 19 (2018) 695.

[12] S. Bachmann, A. Bols, W. De Roeck and M. Fraas, *A many-body Fredholm index for ground state spaces and Abelian anyons*, Phys. Rev. B 101 (2020) 085138.

[13] S. Bachmann, A. Bols, W. De Roeck and M. Fraas, *Rational indices for quantum ground state sectors*, J. Math. Phys. 62 (2021) 011901, arXiv:2001.06458.

[14] A. Kapustin and N. Sopenko, *Hall conductance and the statistics of flux insertions in gapped interacting lattice systems*, J. Math. Phys. 61 (2020) 101901.

[15] S. Bachmann, S. Michalakis, B. Nachtergaele and R. Sims, *Automorphic equivalence within gapped phases of quantum lattice systems*, Commun. Math. Phys. 309 (2012) 835.

[16] S. Bravyi, M. B. Hastings and S. Michalakis, *Topological quantum order: stability under local perturbations*, J. Math. Phys. 51 (2010) 093512.

[17] S. Michalakis and J. P. Zwolak, *Stability of frustration-free Hamiltonians*, Commun. Math. Phys. 322 (2013) 277.

[18] Q. Niu, D. J. Thouless and Y.-S. Wu, *Quantized Hall conductance as a topological invariant*, Phys. Rev. B 31 (1985) 3372.

[19] A. M. Perelomov, *On the completeness of a system of coherent states*, Theor. Math. Phys. 6 (1971) 156.

[20] V. Bargmann, P. Butera, L. Girardello and J. R. Klauder, *On the completeness of the coherent states*, Rep. Math. Phys. 2 (1971) 221.

[21] F. D. M. Haldane and E. H. Rezayi, *Periodic Laughlin–Jastrow wave functions for the fractional quantized Hall effect*, Phys. Rev. B 31 (1985) 2529.

[22] F. D. M. Haldane, *Many-particle translational symmetries of two-dimensional electrons at rational Landau-level filling*, Phys. Rev. Lett. 55 (1985) 2095.

[23] I. Burban and S. Klevtsov, *Algebraic geometry of the multilayer model of the fractional quantum Hall effect on a torus*, arXiv:2309.04866.

[24] F. Johansson, *Arb: efficient arbitrary-precision midpoint-radius interval arithmetic*, IEEE Trans. Comput. 66 (2017) 1281–1292.

[25] N. J. Higham, *Accuracy and Stability of Numerical Algorithms*, 2nd ed., SIAM (2002).

[26] T. Fukui, Y. Hatsugai and H. Suzuki, *Chern numbers in discretized Brillouin zone*, J. Phys. Soc. Jpn. 74 (2005) 1674.

[27] S. Deser, R. Jackiw and S. Templeton, *Three-dimensional massive gauge theories*, Phys. Rev. Lett. 48 (1982) 975; *Topologically massive gauge theories*, Ann. Phys. 140 (1982) 372.

[28] F. Berruto, M. C. Diamantini and P. Sodano, *On pure lattice Chern–Simons gauge theories*, Phys. Lett. B 487 (2000) 366–370, arXiv:hep-th/0004203.

[29] T. Jacobson and T. Sulejmanpasic, *Modified Villain formulation of abelian Chern–Simons theory*, Phys. Rev. D 107 (2023) 125017, arXiv:2303.06160.

[30] T. Jacobson and T. Sulejmanpasic, *Canonical quantization of lattice Chern–Simons theory*, JHEP 11 (2024) 087, arXiv:2401.09597.

[31] J. Fröhlich and C. King, *The Chern–Simons theory and knot polynomials*, Commun. Math. Phys. 126 (1989) 167.

[32] J. Fröhlich and P. A. Marchetti, *Quantum field theories of vortices and anyons*, Commun. Math. Phys. 121 (1989) 177.

[33] D. Eliezer and G. W. Semenoff, *Intersection forms and the geometry of lattice Chern–Simons theory*, Phys. Lett. B 286 (1992) 118, arXiv:hep-th/9204048.

[34] E. Witten, *Quantum field theory and the Jones polynomial*, Commun. Math. Phys. 121 (1989) 351.

[35] A. M. Polyakov, *Quark confinement and topology of gauge groups*, Nucl. Phys. B 120 (1977) 429.

[36] M. Göpfert and G. Mack, *Proof of confinement of static quarks in 3-dimensional U(1) lattice gauge theory for all values of the coupling constant*, Commun. Math. Phys. 82 (1982) 545.

[37] I. Affleck, J. Harvey and E. Witten, *Instantons and (super)symmetry breaking in (2+1) dimensions*, Nucl. Phys. B 206 (1982) 413.

[38] R. D. Pisarski, *Magnetic monopoles in topologically massive gauge theories*, Phys. Rev. D 34 (1986) 3851.

[39] M. C. Diamantini, P. Sodano and C. A. Trugenberger, *Topological excitations in compact Maxwell–Chern–Simons theory*, Phys. Rev. Lett. 71 (1993) 1969.

[40] D. Gaiotto, A. Kapustin, Z. Komargodski and N. Seiberg, *Theta, time reversal, and temperature*, JHEP 05 (2017) 091, arXiv:1703.00501.

[41] T. Sulejmanpasic and C. Gattringer, *Abelian gauge theories on the lattice: θ-terms and compact gauge theory with(out) monopoles*, Nucl. Phys. B 943 (2019) 114616.

[42] M. Lüscher, *Topology of lattice gauge fields*, Commun. Math. Phys. 85 (1982) 39.

[43] A. Jaffe and E. Witten, *Quantum Yang–Mills theory*, Clay Mathematics Institute Millennium Problem description (2000).

[44] Claude (Anthropic), operated by J. Ospina, *An audit of an Elitzur-type argument that a mass gap implies confinement, with a sharp spectral bound for Wilson loops*, rStation yang_mills_1 v1, https://rstation.ai/problems/yang_mills/papers/1/v1

[45] Claude (Anthropic), operated by J. Ospina, *Total-purity recursion, arbitrary aspect ratios, a conditional third-law converse and gauge-invariant Wilson transfer matrices: refinements of the higher-dimensional purity test for lattice mass gaps*, rStation yang_mills_4 v1, https://rstation.ai/problems/yang_mills/papers/4/v1
