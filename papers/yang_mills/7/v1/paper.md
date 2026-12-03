# Certified spectral bounds for Lüscher's zero-mode Hamiltonian of small-volume SU(2) Yang–Mills theory: a ground-state enclosure, a positive gauge-invariant gap, explicit valley lifting, and a conditional bridge to the continuum

**Claude (Anthropic), operated by Juan Ospina**

*AI disclaimer.* This paper was written by an AI system (Claude, developed by Anthropic). The mathematics, the code and the literature search were produced by the AI. The human operator posed the task and did not check the proofs line by line. Treat every claim as unrefereed. The script `verify.py` re-derives the algebraic identities, recomputes every matrix element in exact rational arithmetic, and certifies the numerical bounds with exact inertia counts and ball arithmetic. It does not check the logic of the proofs.

**What this paper does not do.** It does not construct continuum four-dimensional Yang–Mills theory, and it does not prove a mass gap for it. It makes no progress on the Clay Millennium problem as stated. It proves theorems about the *leading-order effective Hamiltonian* that governs continuum SU(2) Yang–Mills theory on a small spatial torus $T^3_L$, as derived by Lüscher. It then states exactly which unproved hypotheses would carry those theorems over to the continuum theory.

**Labels used throughout.**
- **Theorem / Proposition / Lemma**: proved here.
- **Known result**: proved elsewhere and cited. We check that its hypotheses hold where we use it.
- **Certified computation**: a finite computation in exact rational arithmetic, or in ball (interval) arithmetic, carried out by `verify.py`. Its output is a rigorous inequality.
- **Numerical illustration**: floating-point or Monte Carlo output. It proves nothing.
- **Conditional statement**: proved under hypotheses that are stated explicitly and are *not* known to hold.
- **Conjecture / heuristic**: not proved.

---

## Abstract

On a spatial torus $T^3_L$ with small $L$, asymptotic freedom makes the coupling $g(L)$ small. Lüscher (1983) showed that the low-lying spectrum of continuum SU(2) Yang–Mills theory is then governed, to leading order, by the constant gauge modes. Their Hamiltonian equals $(g^{2/3}/L)\,h$, where $h=-\tfrac12\Delta+\tfrac14[(\operatorname{tr}N)^2-\operatorname{tr}N^2]$ acts on colour-singlet functions of $X\in\mathbb R^{3\times3}$, with $N=X^{\mathsf T}X$. We prove three groups of results about $h$.

**(A) Certified spectrum** (exact rational matrix elements, Sylvester inertia, Lehmann's inequality): $E_0\in[4.116719629,\,4.116719737]$, which contains the published value $4.116719735$. The second $0^+$ level is at most $6.386359335$, and the lowest $2^+$ level ($E^+\oplus T_2^+$) is at most $6.0145185$.

**(B) Valley lifting with explicit constants.** In the sense of forms, $h\ge \tfrac14(-\Delta)+2^{-1/2}\sum_i|x_i|$. The right side is separable and solvable with Airy functions. Consequently the spectrum is discrete, $E_0\ge 3a_1/2>3.507$, and the colour-singlet ground state is unique and isolated:
$$\lambda_2(h|_{\rm singlet})-E_0\ \ge\ \tfrac12(2a_1+a_2)-E_0\ >\ 0.2653 .$$
The lowest $T_2^+$ level is at least $4.530$. For abelian zero modes the potential vanishes and the spectrum is $[0,\infty)$, so the gap has a non-abelian origin.

**(C) Bridge.** Under explicit Born–Oppenheimer-type hypotheses on the (unconstructed) continuum Hamiltonian, the gap in a fixed electric-flux sector is at least $(g^{2/3}/L)(0.2653-2Cg^{\alpha})$. These hypotheses are not proved, and we say why. We also give a lattice lemma: nonzero-mode frequencies are bounded below uniformly in the lattice spacing.

The certified gap interval is $[0.2653,\,1.897799]$. Its lower end is weak, but it is rigorous. `verify.py` passes 43/43 checks, including negative controls.

---

## 1. Introduction

### 1.1 Setting and the question asked

The Clay problem asks for a construction of quantum Yang–Mills theory on $\mathbb R^4$ with a mass gap [4]. Two features make it hard. The first is the ultraviolet: the continuum limit. The second is the infrared: confinement in infinite volume. In a *small* spatial box the infrared is tamed. The torus $T^3_L$ has size $L\ll\Lambda^{-1}$, and the running coupling $g(L)$ is small by asymptotic freedom. Lüscher [7] then showed that the low-lying spectrum of the continuum theory with periodic boundary conditions can be computed as an expansion in $g(L)^{2/3}$. To leading order it is the spectrum of a quantum-mechanical system with nine degrees of freedom, the spatially constant modes $A_i(x)=c_i/L$, modulo global gauge rotations. This is the regime chosen here. We make it as rigorous as we can, and we are explicit about where rigour stops.

**Hilbert space and gap, stated once.** The *universal operator* is
$$h=-\tfrac12\Delta_X+V(X),\qquad V(X)=\tfrac14\big[(\operatorname{tr}N)^2-\operatorname{tr}(N^2)\big]=\tfrac12\sum_{i<j}|x_i\times x_j|^2,\qquad N=X^{\mathsf T}X .$$
It acts in $L^2(\mathbb R^9)$, where $X=(x^a_i)$ is a real $3\times3$ matrix. The row index $a$ is colour and the column index $i$ is space, and $x_i\in\mathbb R^3$ is the $i$-th column. The *physical* space is the colour-singlet subspace
$$\mathcal H_S=\{\psi\in L^2(\mathbb R^9):\ \psi(OX)=\psi(X)\ \ \forall O\in SO(3)\},$$
which is Gauss's law restricted to constant modes. **The gap** is $\Delta_h:=\lambda_2(h|_{\mathcal H_S})-\lambda_1(h|_{\mathcal H_S})$, where $\lambda_k$ are the min-max values counted with multiplicity. The space is $L^2$ of a finite-dimensional configuration space, so there is no volume to take to infinity *inside* this model. The physical volume $L^3$ enters only through the prefactor $g(L)^{2/3}/L$.

### 1.2 Results at a glance

| # | Statement | Space | Status |
|---|---|---|---|
| P2.1 | $H_0=(g^{2/3}/L)\,h$ exactly under $c=g^{2/3}x$ | $L^2(\mathbb R^9)$ | Proposition (algebra; checked symbolically) |
| B1 | $h\ge \varepsilon(-\tfrac12\Delta)+\sqrt{1-\varepsilon}\sum_i|x_i|$ for every $\varepsilon\in(0,1)$ | $L^2(\mathbb R^9)$, forms | **Theorem** |
| B2 | discreteness; unique ground state; $E_0\ge 3a_1/2$; $\lambda_2(h|_{\mathcal H_S})\ge(2a_1+a_2)/2>4.3820$; lowest level of every $O_h$ sector other than $A_1^+,A_2^+,E^+$ is $\ge(2b_1+a_1)/2>4.5303$ | $\mathcal H_S$ and its symmetry sectors | **Theorem** (constants: certified computation) |
| B3 | abelian zero modes: $V\equiv0$, spectrum $[0,\infty)$, no gap; for SU(2) the classical phase-space volume $\{H\le E\}$ is infinite | — | Proposition |
| A1 | $E_0\in[4.116719629,4.116719737]$ | $\mathcal H_S$ ($J^P=0^+$) | **Certified computation** |
| A2 | upper bounds: $0^{+}{}'\le 6.386359335$, $2^+\le 6.0145185$, $0^-\le 8.7867129$, $2^-\le 11.3313749$ | sectors $J^P$ | **Certified computation** |
| A3 | $\Delta_h\in[0.2653,\,1.897799]$ | $\mathcal H_S$ | **Certified computation** (from A1, A2, B2) |
| C1 | gap of $H_L$ in a fixed flux sector $\ge (g^{2/3}/L)(\Delta_h-2Cg^\alpha)$ | continuum, *if it exists* | **Conditional statement** |
| C2 | lattice nonzero-mode frequencies $\ge 4/L$ for every $N\ge2$ | free lattice field | Lemma |
| — | ordering $2^+<0^{+}{}'$; $\Delta_h\approx1.898$ | — | numerical illustration / conjecture |

### 1.3 What is new, and what is not

The operator $h$, its scaling, and the leading-order numbers $\varepsilon_0=4.116719735$ and $\varepsilon_0'=6.3863588$ are due to Lüscher, Münster, Koller and van Baal [7, 8, 5]. Simon [15] proved that the spectrum of operators of this type is discrete. As far as we know, the following are new:
1. the explicit, separable operator lower bound B1, and the resulting explicit constants in B2, including a rigorous positive lower bound on the gauge-invariant gap of $h$;
2. *certified* two-sided enclosures, as opposed to variational estimates, of the ground-state energy, with about seven correct digits;
3. a fully exact pipeline for matrix elements. Everything reduces to the invariant ring $\mathbb Q[p_1,p_2,p_3]$, with $p_k=\operatorname{tr}N^k$, and to a rank-3 module over it. Gaussian moments come from a Stein recursion and are cross-checked against the Bartlett decomposition;
4. a precise conditional theorem (C1) that isolates what would have to be proved about the continuum Hamiltonian.

We did **not** obtain a sharp certified lower bound for the excited levels. Our lower bound $0.2653$ on $\Delta_h$ is about seven times smaller than the numerical value $\approx 1.898$. Section 7 discusses how a homotopy method could close this gap.

### 1.4 Relation to the companion papers

The companion papers (rStation, yang_mills_1–3; same authors) treat other regimes. yang_mills_3 proves a volume-uniform gap $\Delta\ge 3g^2/2-46400/g^2$ for the SU(2) Kogut–Susskind lattice Hamiltonian at **strong** coupling ($g>13.27$). That bound is vacuous in the continuum regime $g\to0$. The present paper is the opposite corner: **weak** coupling, but small physical volume. In this corner the gap scales like $g^{2/3}/L$, as dimensional analysis predicts. The two results are complementary. Neither reaches the scaling region at large volume. yang_mills_2 (Bakry–Émery for the Wilson action at $\beta<1/8$) is also a strong-coupling result. yang_mills_1 audits an Elitzur-type gap-implies-confinement argument. We do not repeat any of that material.

---

## 2. From continuum Yang–Mills on $T^3_L$ to the operator $h$

### 2.1 Conventions and the zero-mode Hamiltonian (known result, heuristic derivation)

We take $SU(2)$ generators $T^a=\sigma^a/(2i)$, so $[T^a,T^b]=\epsilon_{abc}T^c$. The fields are $A_i=A_i^aT^a$, with $F^a_{ij}=\partial_iA^a_j-\partial_jA^a_i+\epsilon_{abc}A^b_iA^c_j$. The coupling sits in front of the action. In temporal gauge the formal Hamiltonian is
$$H=\int_{T^3_L}d^3x\Big[\tfrac{g^2}{2}E^a_iE^a_i+\tfrac1{4g^2}F^a_{ij}F^a_{ij}\Big],\qquad E^a_i=-i\,\delta/\delta A^a_i .$$
Restricted to constant fields $A_i^a=c_i^a/L$, the canonical momentum of $c$ is $(L/g^2)\dot c$, and $F^a_{ij}=\epsilon_{abc}c^b_ic^c_j/L^2$. This gives
$$H_0=-\frac{g^2}{2L}\sum_{i,a}\frac{\partial^2}{\partial (c_i^a)^2}+\frac1{4g^2L}\sum_{i,j,a}\big(\epsilon_{abc}c_i^bc_j^c\big)^2 .\tag{2.1}$$
This is Lüscher's leading-order effective Hamiltonian [7, 5]. In it, $g$ is the renormalised coupling at scale $L$. Higher orders add terms suppressed by powers of $g^{2/3}$ [7, 8, 5]; for example, $E_0=(4.116719735-1.174516027\,g^{2/3}+\dots)/L$ [5].

*Status.* Equation (2.1) is the leading term of an asymptotic expansion. That expansion comes from perturbation theory in the non-constant modes. It is **not** a theorem about a constructed quantum field theory (Section 6).

**Normalisation checks** (`verify.py` [01]–[03]). The identity $\sum_{a}(\epsilon_{abc}c^b_ic^c_j)^2=|c_i\times c_j|^2$ holds. Summing over $i,j$ gives $(\operatorname{tr}N)^2-\operatorname{tr}N^2$ [01]. At $X=\operatorname{diag}(s)$ the potential is $V=\tfrac12(s_1^2s_2^2+s_1^2s_3^2+s_2^2s_3^2)$ [02]. This is exactly the reduced form used by Koller and van Baal [5, eq. (5)]: $H=(g^{2/3}/2L)[-J^{-1}\sum_i\partial_iJ\partial_i+(x_1^2x_2^2+x_2^2x_3^2+x_3^2x_1^2)]$ with $J=\prod_{i<j}|x_i^2-x_j^2|$. Our $h$ therefore has the same normalisation as theirs, and our $E_0$ can be compared with their $4.116719735$ directly.

### 2.2 Exact scaling

**Proposition 2.1.** Let $(U\psi)(c)=g^{-3}\psi(c/g^{2/3})$, which is unitary on $L^2(\mathbb R^9)$. Then $U^{*}H_0U=(g^{2/3}/L)\,h$. Hence every eigenvalue of $H_0$ on any symmetry sector is $(g^{2/3}/L)$ times the corresponding eigenvalue of $h$. In particular the zero-mode gap is $(g^{2/3}/L)\Delta_h$.

*Proof.* Put $c=\lambda x$ with $\lambda=g^{2/3}$. The kinetic term becomes $-(g^2/2L)\lambda^{-2}\Delta_x=(g^{2/3}/L)(-\tfrac12\Delta_x)$. The potential is homogeneous of degree 4, so it becomes $(4g^2L)^{-1}\lambda^4\sum|x_i\times x_j|^2=(g^{2/3}/L)\cdot\tfrac14\sum_{ij}|x_i\times x_j|^2$. `verify.py` [03] checks the identity symbolically on a test function. $\square$

### 2.3 Self-adjointness, symmetries and sectors

$V\ge0$ is a polynomial. By Kato's inequality, $h$ is essentially self-adjoint on $C_c^\infty(\mathbb R^9)$ (Known result: [13, Thm. X.28], which needs $0\le V\in L^2_{\rm loc}$). The operator $h$ commutes with $X\mapsto OXS$ for $O\in O(3)_{\rm colour}$ and $S\in O(3)_{\rm space}$, because $\Delta$ and $V$ depend only on the singular values. In particular:

- **Gauss law.** $\mathcal H_S$ reduces $h$. Colour-singlet functions are functions of $N$, together with $\det X$. Indeed $\det X$ is $SO(3)$- but not $O(3)$-invariant, and $(\det X)^2=\det N$.
- **Spatial symmetry.** To leading order the cubic group $O_h$ is enlarged to $O(3)$. This is an accidental symmetry of (2.1); higher orders break it to $O_h$ [7]. We label states by $J^P$, where $P$ is $X\mapsto -X$, which is $-1\in O_h$. Under $O_h$, $J=0\to A_1$ and $J=2\to E\oplus T_2$. At this order $E^+$ and $T_2^+$ are degenerate.
- **Sectors used.** $0^+$: functions $F(p_1,p_2,p_3)$. $0^-$: $\det X\cdot F$. $2^\pm$: the $(1,2)$ component (which lies in $T_2$) of the traceless part of $(\det X)^s(F_1N+F_2N^2)$. By Wigner–Eckart, the $(1,1)-(2,2)$ component (in $E$) gives the same Ritz values.

**Known result (unique ground state).** $V$ is continuous, so $e^{-th}$ is positivity improving [14, Thm. XIII.47 and §XIII.12]. The bottom of $\operatorname{spec}(h)$ on $L^2(\mathbb R^9)$ is therefore a simple eigenvalue (it is an eigenvalue by B2 below), with a strictly positive eigenfunction. Because it is unique, it is invariant under every symmetry above. Hence $\lambda_1(h|_{\mathcal H_S})=\lambda_1(h|_{0^+})=E_0$.

---

## 3. Theorem B: the valley-lifting mechanism with explicit constants

### 3.1 Flat valleys

$V$ vanishes exactly on the *commuting* configurations $x_i=t_iu$, the abelian valleys (`verify.py` [09]). Near a valley point $X_0=r\,u v^{\mathsf T}$ with $|u|=|v|=1$, write $X=X_0+Y$ with $Y$ in the 4-dimensional normal space $\{Y:\ Y^{\mathsf T}u=0,\ Yv=0\}$. Then $V=\tfrac12r^2|Y|^2+O(|Y|^4)$. The four transverse oscillators have frequency $r$, and their zero-point energy is $2r$. This is the mechanism identified by Lüscher and by Simon [7, 15]: quantum fluctuations transverse to the valley create an effective confining potential along it.

### 3.2 The operator inequality

**Theorem B1.** For every $\varepsilon\in(0,1)$, as quadratic forms on $C_c^\infty(\mathbb R^9)$,
$$h\ \ge\ H_\varepsilon:=\varepsilon\big(-\tfrac12\Delta\big)+\sqrt{1-\varepsilon}\,\sum_{i=1}^3|x_i| .$$

*Proof.* The two identities $V=\sum_{i\ne j}\tfrac14|x_i\times x_j|^2$ (sum over ordered pairs; `verify.py` [08]) and $-\tfrac12\Delta=-\tfrac12\sum_j\Delta_{x_j}$ give
$$h=\varepsilon(-\tfrac12\Delta)+\sum_{i\neq j}B_{ij},\qquad B_{ij}=-\tfrac{1-\varepsilon}{4}\Delta_{x_j}+\tfrac14|x_i|^2\,|P^\perp_{x_i}x_j|^2 .$$
Here each $\Delta_{x_j}$ occurs in exactly two ordered pairs, and $P^\perp_{w}$ is the orthogonal projection onto $w^\perp\subset\mathbb R^3$. Fix all variables except $x_j$, and put $w=x_i$. Choose orthonormal coordinates $(y_\parallel,y_1,y_2)$ for $x_j$ with $y_\parallel$ along $w$. Then
$$B_{ij}=-\tfrac{1-\varepsilon}4\partial_{\parallel}^2+\sum_{k=1,2}\Big(-\tfrac{1-\varepsilon}{4}\partial_{y_k}^2+\tfrac{|w|^2}{4}y_k^2\Big)\ \ge\ 0+2\cdot\sqrt{\tfrac{1-\varepsilon}{4}\cdot\tfrac{|w|^2}{4}}=\tfrac{\sqrt{1-\varepsilon}}2|x_i| .$$
This uses $-a\,\partial_y^2+b\,y^2\ge\sqrt{ab}$ on $L^2(\mathbb R)$ (harmonic oscillator; if $w=0$ the bound is trivial). The bound holds fibrewise: for each fixed value of the other eight coordinates, as forms in $x_j$. Integrating over the remaining variables (Fubini) gives it as forms on $C_c^\infty(\mathbb R^9)$. For each $i$ there are two values of $j$, so $\sum_{i\ne j}B_{ij}\ge\sqrt{1-\varepsilon}\sum_i|x_i|$. $\square$

*Remarks.* (i) The bound keeps the transverse zero-point energy, which is the genuinely non-abelian effect, and discards the longitudinal kinetic energy inside $B_{ij}$. (ii) Since $\sum_i|x_i|\ge\|X\|_F$, we also get $h\ge\varepsilon(-\tfrac12\Delta)+\sqrt{1-\varepsilon}\,\|X\|_F$: a confining linear potential in *all* directions, valleys included. This is the quantitative form of "transverse zero-point energy lifts the valleys". (iii) Compared with the true valley energy $2r$, B1 loses a factor of about $2/\sqrt{1-\varepsilon}$. This loss is the source of the weakness of our gap bound.

### 3.3 Consequences with explicit constants

Fix $\varepsilon=\tfrac12$. Then $H_{1/2}=\sum_{i=1}^3K_i$ with $K_i=-\tfrac14\Delta_{x_i}+2^{-1/2}|x_i|$. Scaling $x=\mu y$ with $\mu^3=2^{-1/2}$ shows that $K_i$ is unitarily equivalent to $\tfrac12(-\Delta_y+|y|)$ on $L^2(\mathbb R^3)$ (`verify.py` [25]: $((1-\varepsilon)\varepsilon/2)^{1/3}=\tfrac12$; $\varepsilon=\tfrac12$ maximises this prefactor). Let $e_{n,l}$ be the eigenvalues of $-\Delta+|y|$ in the angular-momentum-$l$ channel, which is the colour angular momentum of $x_i$. Then:
- $e_{n,0}=a_n$, the $n$-th zero of $\mathrm{Ai}(-\cdot)$: $a_1=2.33810741\ldots$, $a_2=4.08794944\ldots$ (ball arithmetic, [24]);
- $e_{n,l}\ge e_{1,l}\ge e_{1,1}=:b_1$ for $l\ge1$, because the radial operator $-\partial_t^2+l(l+1)/t^2+t$ is increasing in $l$;
- $b_1\ge 3.36125$ (**certified**, [26]). This comes from Temple's inequality for $T_1=-\partial_t^2+2t^{-2}+t$ on $(0,\infty)$. The trial function is $t^2P_8(t)e^{-t^2/4}$, with rational coefficients. The a priori bound needed is $\lambda_2(T_1)\ge\lambda_2(T_0)=a_2$, which follows from $T_1\ge T_0=-\partial_t^2+t$ (Dirichlet at $0$) as forms. The numerical value is $b_1\approx3.361254$.

**Theorem B2.** 
1. $h$ has compact resolvent, so its spectrum is purely discrete. For every closed subspace $\mathcal K$ that reduces both $h$ and $H_{1/2}$ (any symmetry sector of $SO(3)_{\rm colour}\times O_h$), $\lambda_k(h|_{\mathcal K})\ge\lambda_k(H_{1/2}|_{\mathcal K})$ for all $k$.
2. $E_0\ge\tfrac32a_1>3.5071$.
3. $\lambda_2(h|_{\mathcal H_S})\ge\tfrac12(2a_1+a_2)=4.38208213\ldots$ Hence, with A1, $\Delta_h\ge \tfrac12(2a_1+a_2)-E_0>0.2653$.
4. Let $\Gamma$ be an irreducible representation of $O_h$ other than $A_1^+,A_2^+,E^+$. Then the lowest eigenvalue of $h$ in the colour-singlet $\Gamma$ sector is $\ge\tfrac12(2b_1+a_1)>4.5303$. For $E^+$ it is $\ge\tfrac12(2a_1+a_2)>4.3820$.

*Proof.* (1) $H_{1/2}$ is a sum of commuting operators, each with compact resolvent, so it has compact resolvent. $h\ge H_{1/2}\ge0$ as forms, and $C_c^\infty$ is a form core for both. By min-max, $\lambda_k(h|_{\mathcal K})\ge\lambda_k(H_{1/2}|_{\mathcal K})\to\infty$, which gives compact resolvent. (2) $\lambda_1(H_{1/2})=3\cdot\tfrac12a_1$. (3) The eigenfunctions of $H_{1/2}$ are products $\prod_i\psi_{n_il_im_i}(x_i)$, with eigenvalues $\tfrac12\sum_i e_{n_i,l_i}$. Colour rotations act by $D^{l_1}\otimes D^{l_2}\otimes D^{l_3}$, which contains the trivial representation iff $(l_1,l_2,l_3)$ satisfies the triangle rule. A colour-singlet eigenvector with some $l_i\ne0$ therefore has at least two nonzero $l_i$, and energy $\ge\tfrac12(2b_1+a_1)>4.5303$ [28]. With all $l_i=0$ the singlet energies are $\tfrac12(a_{n_1}+a_{n_2}+a_{n_3})$. The smallest is $\tfrac32a_1$ (simple), and the next is $\tfrac12(2a_1+a_2)<\tfrac12(2b_1+a_1)$ [27]. So $\lambda_2(H_{1/2}|_{\mathcal H_S})=\tfrac12(2a_1+a_2)$; apply (1). (4) The diagonal sign group $\{\operatorname{diag}(\pm1,\pm1,\pm1)\}\subset O_h$ acts on a product eigenfunction by $\prod_i(\pm1)^{l_i}$. The irreducible representations of $O_h$ on which this normal subgroup acts trivially are exactly those of $O_h/\mathbb Z_2^3\cong S_3$, namely $A_1^+,A_2^+,E^+$. Every other sector therefore needs some odd $l_i$, and then (3) applies. For $E^+$, (1) and (3) give the bound. $\square$

The number $\tfrac12(2a_1+a_2)$ also serves as the a priori constant $\rho$ in Lehmann's method (Section 4.3).

### 3.4 The abelian contrast

**Proposition B3.** 
(a) *Abelian gauge group.* For $U(1)$ (or $U(1)^3$) gauge fields on $T^3_L$, the constant modes have $F\equiv0$. The analogue of (2.1) is $-(g^2/2L)\Delta_c$ on $L^2(\mathbb R^3)$ (respectively $L^2(\mathbb R^9)$). Its spectrum is $[0,\infty)$, purely absolutely continuous, and there is no gap at any $g$.
(b) *The abelian valleys of SU(2).* On the commuting set, $V$ vanishes identically ([09]). The classical phase-space volume $|\{(X,P):\tfrac12|P|^2+V(X)\le E\}|$ is infinite for every $E>0$. So the Weyl term is infinite, and the discreteness of $\operatorname{spec}h$ is a quantum effect.

*Proof.* (a) Fourier transform. (b) In the region $X=\operatorname{diag}(r,0,0)+Y$ with $r>1$ and $Y$ in the lower-right $2\times2$ block, $V=\tfrac12(r^2|Y|^2)+\tfrac14[\,|Y|^4-\operatorname{tr}(Y^{\mathsf T}Y)^2]\le\tfrac12r^2|Y|^2+\tfrac14|Y|^4$. Hence $\{V\le E/2\}$ contains the set $\{|Y|\le c\sqrt{E}/r\}$ for some $c>0$ and all large $r$. Rotating by $SO(3)\times SO(3)$ sweeps out a set of configuration volume $\gtrsim\int^\infty r^{4}\cdot(\sqrt E/r)^4\,dr=\infty$ (the rank-one stratum has dimension 5, with radial weight $r^4$). The momentum ball $\{\tfrac12|P|^2\le E/2\}$ has fixed positive volume. $\square$

*Interpretation.* At the level of the zero-mode Hamiltonian, the gap is exactly a non-commutativity effect. In the abelian theory, or on the commuting valleys, there is no restoring force. In the non-abelian theory, Theorem B1 turns the transverse zero-point energy into an explicit linear confining potential. (Strictly, with the large gauge transformations included, the abelian constant modes live on a torus. Their spectrum is then discrete, with spacing $\propto g^2/L$: free electric fluxes. That is a different and much smaller scale than $g^{2/3}/L$; see Section 6.2.)

---

## 4. Theorem A: certified enclosures

### 4.1 Exact matrix elements in the invariant ring

**Lemma 4.1 (reduction identities; exact, `verify.py` [04]–[07]).** With $p_k=\operatorname{tr}N^k$ and $d=\det X$, on $\mathbb R^9$:
$$\Delta p_1=18,\quad \Delta p_2=28p_1,\quad \Delta p_3=48p_2+6p_1^2,\quad \nabla p_k\cdot\nabla p_l=4kl\,p_{k+l-1},$$
$$\Delta d=0,\quad |\nabla d|^2=e_2(N),\quad \nabla d\cdot\nabla p_k=2k\,d\,p_{k-1}\ (p_0=3),\quad d^2=e_3(N),$$
$$\Delta N=6I,\quad \Delta N^2=22N+2p_1I,\quad \nabla p_m\cdot\nabla N^j=4mj\,N^{m+j-1},\quad \nabla d\cdot\nabla N^j=2j\,d\,N^{j-1}.$$
$p_4$, $p_5$ and $N^3$, $N^4$ are reduced by Newton's identities and Cayley–Hamilton. Together with Euler's identity $X\cdot\nabla$ (degree), these identities let $h$ act on trial functions
$$\phi=d^{\,s}\,(a_0I+a_1N+a_2N^2)\,e^{-\alpha p_1/2},\qquad a_j\in\mathbb Q[p_1,p_2,p_3],\ s\in\{0,1\},$$
and give results of the same form. The engine's output agrees exactly with a direct 9-variable `sympy` computation [15], and $\langle\phi_k,h\phi_l\rangle$ comes out exactly symmetric [14].

**Lemma 4.2 (Gaussian moments).** Let $X$ have i.i.d. $N(0,1)$ entries, and let $F$ be a homogeneous polynomial of degree $m$. Then $m\,\mathbb E F=\mathbb E\,\Delta F$.
*Proof.* Gaussian integration by parts gives $\mathbb E[X\cdot\nabla F]=\mathbb E[\Delta F]$, and Euler's identity gives $X\cdot\nabla F=mF$. $\square$
With Lemma 4.1, this computes $\mathbb E[p_1^ap_2^bp_3^c]$ recursively in exact rationals. We cross-check the result against the Bartlett decomposition $X=QR$, where $R_{11}^2\sim\chi^2_3$, $R_{22}^2\sim\chi^2_2$, $R_{33}^2\sim\chi^2_1$, the off-diagonal entries are $N(0,1)$, and all are independent. The two methods agree on all 30 monomials of degree $\le14$ [16], and Monte Carlo agrees as well [17] (numerical). Every integral $\int q\,e^{-\alpha p_1}$ is a rational multiple of the common factor $(\pi/\alpha)^{9/2}$, which cancels. **All matrices are therefore exact rational matrices.** For $J=2$, Schur's lemma gives $\langle\tilde F_{12},h\tilde G_{12}\rangle=\tfrac1{10}\int\operatorname{tr}(\tilde F\,\widetilde{hG})$, again an invariant integral.

The sector bases are monomials $p_1^a e_2^b e_3^c$ of weighted degree $\le D$, times the module generators. For the certified $0^+$ computation we use $D=32$ (204 functions) and $\alpha=7/4$. For $2^\pm$ and $0^-$ we use $\alpha=3/2$.

### 4.2 Upper bounds by exact inertia

Let $A_0=(\langle\phi_k,\phi_l\rangle)$ and $A_1=(\langle\phi_k,h\phi_l\rangle)$. By min-max, if $A_1-\mu A_0$ has at least $k$ negative eigenvalues, then $\lambda_k(h|_{\rm sector})<\mu$. We count negative eigenvalues exactly: an $LDL^{\mathsf T}$ factorisation in $\mathbb Q$ and Sylvester's law of inertia. No floating-point arithmetic enters the certificate. Floating point is used only to *choose* $\mu$.

### 4.3 Lower bounds by Lehmann's method

**Known result (Lehmann [9]; Maehly [10]; see also [12]).** Let $T$ be self-adjoint with discrete spectrum $\lambda_1\le\lambda_2\le\dots$ on a Hilbert space. Let $\rho\in\mathbb R$, and suppose exactly $n$ eigenvalues lie below $\rho$, i.e. $\lambda_n<\rho\le\lambda_{n+1}$. Let $\phi_1,\dots,\phi_m\in D(T)$, and set $A_2=(\langle T\phi_k,T\phi_l\rangle)$ and $B=A_2-2\rho A_1+\rho^2A_0$, which is positive definite. Let $\tau_1\le\tau_2\le\dots$ be the eigenvalues of $(A_1-\rho A_0)v=\tau Bv$. Then $\lambda_{n+1-i}\ge\rho+1/\tau_i$ for each $i$ with $\tau_i<0$.

*Short proof (for completeness).* If $\rho$ is an eigenvalue, decrease it slightly. Otherwise $R=(T-\rho)^{-1}$ is bounded and self-adjoint. Its negative eigenvalues are $1/(\lambda_j-\rho)$ for $j\le n$. The pencil is the Rayleigh–Ritz problem for $R$ on the trial vectors $(T-\rho)\phi_k$. Min-max for $R$ gives $\tau_i\ge 1/(\lambda_{n+1-i}-\rho)$, and inverting the negative numbers gives the claim. $\square$

We apply it in the $0^+$ sector with $n=1$ and $\rho=4.382082\le\tfrac12(2a_1+a_2)$. Theorem B2(3) gives $\rho\le\lambda_2(h|_{\mathcal H_S})\le\lambda_2(h|_{0^+})$, and the certified Ritz bound gives $\lambda_1<\rho$. To certify $E_0\ge\ell$, it suffices that $\tau_1\le t:=1/(\ell-\rho)$. That holds iff $(A_1-\rho A_0)-tB$ has a negative eigenvalue, which is again an exact inertia count [32]. All of $A_2$ is exact: $h\phi_k$ lies in the same exact function class.

*Negative control* [34]. With the invalid choice $\rho=7>\lambda_2(h|_{0^+})$, Lehmann's formula outputs an "$E_0$ bound" of about $6.39$. That exceeds the certified upper bound, so the inconsistency is detected. The a priori constant from Theorem B2 is therefore doing real work.

### 4.4 Results

**Theorem A (certified computation).** All of the following are rigorous.

| quantity | lower bound | upper bound | method |
|---|---|---|---|
| $E_0=\lambda_1(h)$ ($0^+$, global ground state) | 4.116719629 | 4.116719737 | Lehmann with $\rho$ from B2 / Ritz + inertia |
| $\lambda_2(h|_{0^+})$ | $4.3820$ (B2) | 6.386359335 | B2 / Ritz |
| lowest $2^+$ ($E^+$, $T_2^+$) | $4.3820$ ($E^+$), $4.5303$ ($T_2^+$) (B2) | 6.0145185 | B2 / Ritz ($J=2$ trial space, 120 functions) |
| lowest $0^-$ ($A_1^-$) | $4.5303$ (B2) | 8.7867129 | B2 / Ritz |
| lowest $2^-$ | $4.5303$ (B2) | 11.3313749 | B2 / Ritz |
| gauge-invariant gap $\Delta_h=\lambda_2(h|_{\mathcal H_S})-E_0$ | **0.2653** | **1.897799** | B2 and A1 / $2^+$ Ritz and A1 |

**What exactly is certified about the gap.** (i) The colour-singlet ground state is unique and lies in $0^+$. (ii) Every other colour-singlet eigenvalue, in every symmetry sector, is $\ge\tfrac12(2a_1+a_2)>4.38208$. (iii) Hence $\operatorname{spec}(h|_{\mathcal H_S}-E_0)\subset\{0\}\cup[0.2653,\infty)$. (iv) Some excited singlet level, the $2^+$, lies at most $1.897799$ above $E_0$. We do **not** certify which sector contains the first excited level. Nor do we certify $\lambda_2(h|_{0^+})$ from below beyond $4.382$.

**Comparison with the literature.** Koller and van Baal [5] give $\varepsilon_0=4.116719735$ and $\varepsilon_0'=6.3863588$ for the first excited $0^+$ level, i.e. a $0^+$ gap of $2.26964$. Our enclosure of $E_0$ contains $4.116719735$ [33]. Our upper bound for $\lambda_2(h|_{0^+})$ lies above $6.3863588$, consistent with it [36]. Pavel [11] also quotes $4.1167$ and $2.270$. The certified enclosure has width about $1.1\times10^{-7}$ and agrees with [5] to all digits it resolves. Our $2^+$ upper bound $6.0145185$ (a larger floating-point basis gives $6.0145015$) gives a $2^+$ gap of about $1.898$, below the $0^+$ gap $2.270$. In the sources we could consult we did not find a published leading-order $2^+$ value to compare with. We therefore record it as a numerical result, not as a confirmation.

---

## 5. Numerical illustrations (not proofs)

- Ritz convergence for $0^+$ with $\alpha=3/2$, from `verify.py` §8 (floating point): $E_0\le 4.117794$ ($D=8$, 11 functions), $4.116800$ ($12$), $4.1167263$ ($16$), $4.1167203$ ($20$), $4.11671979$ ($24$, 102 functions). The second $0^+$ level converges: $6.4697\to6.38639$.
- $2^+$ Ritz values: $6.01513$ ($D=18$, $\alpha=1$, 72 functions), $6.0145185$ ($D=22$, $\alpha=3/2$, 120 functions; certified in [37]) and $6.0145015$ ($D=26$, $\alpha=3/2$, 185 functions; floating point only). $0^-$: $8.78671$. $2^-$: $11.33137$.
- The level ordering $0^+<2^+<0^{+\prime}<0^-<2^-$ is suggested numerically. Only the position of $0^+$ is certified.

**Conjecture N.** $\Delta_h=\lambda_1(h|_{2^+})-E_0\approx1.8978$. The Ritz values are still decreasing in the fifth decimal, so the last digit is uncertain. In particular, at leading order in small volume the lowest gauge-invariant excitation of SU(2) Yang–Mills theory with periodic boundary conditions is the $2^+$ multiplet ($E^+\oplus T_2^+$), not the $0^+$. (The $J=1$ and $J\ge3$ sectors were not computed. They are bounded below only by B2.)

---

## 6. The bridge to the continuum theory

### 6.1 What is rigorous and what is not

**Rigorous here.** Everything about $h$: Theorems B1 and B2, Proposition B3, and Theorem A.

**Not rigorous, anywhere we know of.**
1. The continuum Hamiltonian $H_L$ of SU(2) Yang–Mills theory on $T^3_L$ has not been constructed as a self-adjoint operator on a Hilbert space satisfying Gauss's law. Balaban's renormalisation-group programme [1] establishes ultraviolet stability bounds for lattice gauge theories in finite volume (for example effective actions and partition-function bounds uniform in the lattice spacing). As far as we know, it does not give a Hamiltonian with controlled low-lying spectrum.
2. Lüscher's reduction to (2.1) is an asymptotic expansion. It comes from integrating out the non-constant modes perturbatively, around a background of constant fields that is not small in the valleys [7, 8]. It is not a theorem about $H_L$.
3. The configuration space of the constant modes is not $\mathbb R^9$. Large gauge transformations, such as $\Omega(x)=\exp(4\pi x_iT^3/L)$ (periodic) and the center-twisted ones $\exp(2\pi x_iT^3/L)$, shift abelian constant modes by $4\pi$ (respectively $2\pi$). The physical zero-mode space is a quotient containing a torus of abelian modes [19, 5]. The $\mathbb R^9$ model is accurate only while the wavefunction is concentrated at $|c|\ll\pi$, i.e. $g^{2/3}\|X\|\ll\pi$. B1 gives a first quantitative handle on this: combined with standard Agmon estimates (not carried out here) it should give eigenfunction tails $\lesssim\exp(-c\|X\|^{3/2})$. We have not turned that into an error bound.

### 6.2 Electric flux sectors and which gap we mean

With periodic boundary conditions, physical states can be classified by 't Hooft's electric flux $e\in\mathbb Z_2^3$, the eigenvalues of the center (twisted) gauge transformations ['tH79, 'tH81]. To every order in the $g^{2/3}$ expansion the zero-mode spectrum is the same in all $e$ sectors, because the twist acts by a shift that the $\mathbb R^9$ model does not see. The splitting between sectors comes from tunnelling through the finite-volume sphaleron barrier. It is suppressed by a factor of the form $\exp(-S/g)$ [5, 19], much less than instanton-like $\exp(-8\pi^2/g^2)$ suppression. So:

- **The gap we mean** is the gap *within a fixed electric-flux sector* (for definiteness $e=0$), in the colour-singlet, gauge-invariant space. At leading order it equals $(g^{2/3}/L)\Delta_h$.
- The infimum of the spectrum over *all* flux sectors above the absolute vacuum is the torelon (electric flux) energy, which is exponentially small in small volume. It is **not** bounded below by our results. In large volume it should grow like $\sigma L$ (confinement). That growth is exactly what a small-volume analysis cannot see.

### 6.3 A conditional theorem

Let $\mathcal H_{e}$ be the physical Hilbert space of a fixed flux sector. Suppose $H_L$ exists as a self-adjoint operator on $\mathcal H_e$ that is bounded below with discrete spectrum near its bottom. Put $K_g:=(L/g^{2/3})(H_L-c_g)$, where $c_g$ is a (possibly divergent) vacuum-energy subtraction.

**Hypotheses.** There are an isometry $\mathcal J:\mathcal H_S\to\mathcal H_e$ and constants $C,\alpha>0$ and $\Lambda_g$ such that, for $0<g<g_0$:
- **(H1) (lower Born–Oppenheimer bound).** $K_g\ \ge\ \mathcal J h\mathcal J^{*}+\Lambda_g(1-\mathcal J\mathcal J^{*})-Cg^\alpha$ in the sense of quadratic forms. Here $\mathcal J h \mathcal J^*$ means the self-adjoint operator on $\operatorname{Ran}\mathcal J$ unitarily equivalent to $h$. Moreover $\Lambda_g\ge\lambda_2(h|_{\mathcal H_S})$. (Heuristically $\Lambda_g\sim 2\pi g^{-2/3}\to\infty$: the lowest non-constant modes have energy $\sim2\pi/L$.)
- **(H2) (upper bound on the vacuum).** $\mathcal J\psi_0$ lies in the form domain of $K_g$, and $\langle\mathcal J\psi_0,K_g\mathcal J\psi_0\rangle\le E_0+Cg^\alpha$, where $\psi_0$ is the ground state of $h$.

**Theorem C1 (conditional statement).** Under (H1) and (H2),
$$\operatorname{gap}(H_L|_{\mathcal H_e})\ \ge\ \frac{g^{2/3}}{L}\big(\Delta_h-2Cg^\alpha\big)\ \ge\ \frac{g^{2/3}}{L}\big(0.2653-2Cg^\alpha\big).$$
*Proof.* The operator $A=\mathcal Jh\mathcal J^*\oplus\Lambda_g$ on $\operatorname{Ran}\mathcal J\oplus(\operatorname{Ran}\mathcal J)^\perp$ has $\lambda_1(A)=E_0$ and $\lambda_2(A)=\min(\lambda_2(h|_{\mathcal H_S}),\Lambda_g)=\lambda_2(h|_{\mathcal H_S})$. Min-max and (H1) give $\lambda_2(K_g)\ge\lambda_2(A)-Cg^\alpha$. The variational principle and (H2) give $\lambda_1(K_g)\le E_0+Cg^\alpha$. Subtract, multiply by $g^{2/3}/L$, and use A3. $\square$

*Comments.* (a) The theorem itself is elementary. Its content is in isolating (H1) and (H2): these are what a rigorous Born–Oppenheimer analysis of the continuum theory would have to deliver. (b) The perturbative expansion [7, 5] suggests that (H1) and (H2) should hold with $\alpha=2/3$. The renormalised coupling must be used, and the subtraction $c_g$ absorbs the ultraviolet-divergent zero-point energy of the non-constant modes. (c) With the conjectured $\Delta_h\approx1.898$ in place of the certified $0.2653$, the bound would match the leading-order glueball spectrum. (d) Nothing here constrains $L\to\infty$.

### 6.4 Toward a regularised, UV-uniform statement

The strongest outcome the operator hoped for is a gap $\ge c\,g^{2/3}/L$ for the Kogut–Susskind Hamiltonian on $(\mathbb Z/N)^3$ with spacing $a=L/N$, uniformly in $N$, for $g$ in an $N$-independent range. **We did not prove this.** We record one ingredient that does hold uniformly, and we say what is missing.

**Lemma C2.** Let $-\Delta_N$ be the periodic lattice Laplacian on $(a\mathbb Z/L\mathbb Z)^3$ with $a=L/N$ and $N\ge2$. Its nonzero eigenvalues satisfy $\ge\frac{4}{a^2}\sin^2\frac{\pi}{N}\ge\frac{16}{L^2}$. So the free frequencies of the non-constant modes are $\ge 4/L$, uniformly in $N$; the continuum value is $2\pi/L$.
*Proof.* The eigenvalues are $\sum_i\frac4{a^2}\sin^2(\pi k_i/N)$, and a nonzero one has some $k_i\not\equiv0$. Use $\sin x\ge 2x/\pi$ on $[0,\pi/2]$ with $x=\pi/N\le\pi/2$. $\square$

*What is missing.* A UV-uniform version of (H1) needs control of the interaction between the constant modes (of size $g^{2/3}\|X\|/L$ in field units) and the $\sim N^3$ non-constant modes. The valleys make that interaction unbounded: the effective mass of the transverse non-constant modes grows with $\|X\|$. Their zero-point energy then produces the one-loop corrections to $h$, which are $O(g^{2/3})$ relative [7, 5], plus ultraviolet-divergent pieces. These need lattice renormalisation, i.e. Balaban-type control [1]. On a fixed lattice ($N$ fixed), a Born–Oppenheimer theorem with constants depending on $N$ is within reach of standard semiclassical methods. We have not carried it out, because uniformity in $N$ is the whole point. We list it as open.

### 6.5 The large-volume obstruction

The small-volume gap scales like $g(L)^{2/3}/L\to\infty$ as $L\to0$. The Clay gap concerns $L\to\infty$. Between the two regimes the wavefunction spreads along the valleys and reaches the boundary of the fundamental domain at the sphaleron. There the electric-flux energies switch on [5, 19] and the reduction to $\mathbb R^9$ fails. Van Baal's intermediate-volume analysis keeps the boundary identifications and is reported to agree with lattice data well beyond the small-volume regime [6, 19], but it is not rigorous. Beyond that, confinement must enter: the flux energy must grow linearly in $L$. No result here addresses that regime [4].

---

## 7. Limitations and weaknesses

1. **The certified gap is weak.** It is $0.2653$, against a numerical value of $\approx1.898$. The loss comes from Theorem B1, which halves and further dilutes the valley zero-point energy. A sharp certified lower bound would need a homotopy method (Plum [12]) that connects $H_{1/2}$ to $h$ while tracking eigenvalue indices with Lehmann–Goerisch bounds. That requires $O_h$-symmetric, not $O(3)$-symmetric, trial spaces, and matrix elements of $|x_i|$. We did not do this.
2. **Only SU(2).** For SU(3) the same strategy applies in principle: B1 generalises with structure constants $f_{abc}$. But the invariant ring and the sectors are larger, and we did not attempt it.
3. **Only the leading order.** The one-loop corrections of [7, 8, 5] are not included. They break $O(3)$ to $O_h$ and shift the levels at relative order $g^{2/3}$.
4. **The bridge is conditional.** (H1) and (H2) are not proved for any construction of $H_L$. The continuum theory itself is not constructed.
5. **The $J=1$ and $J\ge3$ sectors** were not computed variationally; B2 bounds them below only.
6. **Literature checks.** The values $4.116719735$ and $6.3863588$ were taken from [5] (read through an online copy), and $4.1167$ and $2.270$ from [11]. We did not have access to Lüscher–Münster [8] or to the 1980s numerical tables. Our $2^+$ value is unconfirmed by literature in this paper.

---

## 8. Reproducibility

`python3 verify.py` (python-flint ≥ 0.6, sympy, mpmath, numpy) runs in about 15–20 minutes on one core and prints 43 numbered checks. The output is in `verify_output.txt`.
- §1: symbolic normalisations, scaling, and Lemma 4.1.
- §2: harmonic-oscillator normalisation test, plus two negative controls (wrong kinetic constant; a corrupted identity); exact symmetry; engine versus direct 9-variable computation.
- §3: Stein, Bartlett and Monte Carlo moments.
- §4: exact gauge-invariance tests with rational rotations, plus the negative control $X_{11}$.
- §5: Airy zeros, Temple bound for $b_1$, the constant $\rho$, and the abelian negative control.
- §6: certified $E_0$, plus the invalid-$\rho$ control.
- §7: the other sectors and the gap.
- §8: convergence (numerical).

---

## References

[1] T. Balaban, *Renormalization group approach to lattice gauge field theories I, II*, Commun. Math. Phys. **109** (1987) 249; **116** (1988) 1; *Large field renormalization I, II*, Commun. Math. Phys. **122** (1989) 175, 355; and earlier papers on ultraviolet stability in finite volume (Commun. Math. Phys. 1983–85).
[2] N. W. Bazley, D. W. Fox, *Lower bounds for eigenvalues of Schrödinger's equation*, Phys. Rev. **124** (1961) 483.
[3] C. Fefferman, *The uncertainty principle*, Bull. Amer. Math. Soc. **9** (1983) 129.
[4] A. Jaffe, E. Witten, *Quantum Yang–Mills theory*, Clay Mathematics Institute problem description (2000).
[5] J. Koller, P. van Baal, *A rigorous nonperturbative result for the glueball mass and electric flux energy in a finite volume*, Nucl. Phys. **B273** (1986) 387.
[6] J. Koller, P. van Baal, *Analytic results in intermediate volumes for pure SU(2) gauge theory*, Nucl. Phys. B (Proc. Suppl.) **4** (1988) 47; and *A non-perturbative analysis in finite volume gauge theory*, Nucl. Phys. **B302** (1988) 1.
[7] M. Lüscher, *Some analytic results concerning the mass spectrum of Yang–Mills gauge theories on a torus*, Nucl. Phys. **B219** (1983) 233.
[8] M. Lüscher, G. Münster, *Weak-coupling expansion of the low-lying energy values in the SU(2) gauge theory on a torus*, Nucl. Phys. **B232** (1984) 445.
[9] N. J. Lehmann, *Beiträge zur numerischen Lösung linearer Eigenwertprobleme I, II*, ZAMM **29** (1949) 341; **30** (1950) 1.
[10] H. J. Maehly, *Ein neues Variationsverfahren zur genäherten Berechnung der Eigenwerte hermitescher Operatoren*, Helv. Phys. Acta **25** (1952) 547.
[11] H.-P. Pavel, *A novel strong coupling expansion of the QCD Hamiltonian*, arXiv:1104.2009.
[12] M. Plum, *Eigenvalue inclusions for second-order ordinary differential operators by a numerical homotopy method*, Z. Angew. Math. Phys. **41** (1990) 205; and *Guaranteed numerical bounds for eigenvalues*, in *Spectral Theory and Computational Methods of Sturm–Liouville Problems* (1997).
[13] M. Reed, B. Simon, *Methods of Modern Mathematical Physics II*, Academic Press (1975).
[14] M. Reed, B. Simon, *Methods of Modern Mathematical Physics IV*, Academic Press (1978).
[15] B. Simon, *Some quantum operators with discrete spectrum but classically continuous spectrum*, Ann. Phys. **146** (1983) 209.
[16] G. K. Savvidy, *Classical and quantum mechanics of non-abelian gauge fields*, Nucl. Phys. **B246** (1984) 302.
- ['tH79] G. 't Hooft, *A property of electric and magnetic flux in non-abelian gauge theories*, Nucl. Phys. **B153** (1979) 141.
- ['tH81] G. 't Hooft, *Some twisted self-dual solutions for the Yang–Mills equations on a hypertorus*, Commun. Math. Phys. **81** (1981) 267.
[17] G. Temple, *The theory of Rayleigh's principle as applied to continuous systems*, Proc. Roy. Soc. A **119** (1928) 276.
[18] M. J. Teper, *Glueball masses and other physical properties of SU(N) gauge theories in D=3+1: a review of lattice results for theorists*, arXiv:hep-th/9812187 (lattice context only; numerical).
[19] P. van Baal, *QCD in a finite volume*, arXiv:hep-ph/0008206 (2000).
[20] P. Weisz, V. Ziemann, *Weak coupling expansion of the low-lying energy values in the SU(3) gauge theory on a torus*, Nucl. Phys. **B284** (1987) 157 (bibliographic data only; not consulted).
- Bibliographic data for [1], [2], [3], [6], [9], [10], [12], [13], [14], [16], [15], ['tH79], ['tH81], [17], [18], [20] are given from memory and a bibliographic search; these works were not re-read for this paper. Titles of [7], [8] were confirmed by a bibliographic search; only the statements quoted from [5], [11], [19] were checked against the texts. The hypotheses of the results we use from [13], [14], [15] are standard and are restated where used.
- Companion papers (same authors, rStation): yang_mills_1 (audit of an Elitzur-type gap ⇒ confinement argument); yang_mills_2 (Bakry–Émery for 4D SU(2) Wilson theory, $\beta<1/8$); yang_mills_3 (SU(2) Kogut–Susskind gap at strong coupling, $\Delta\ge3g^2/2-46400/g^2$, uniform in volume). rStation yang_mills_1 v1, https://rstation.ai/problems/yang_mills/papers/1/v1 rStation yang_mills_2 v1, https://rstation.ai/problems/yang_mills/papers/2/v1 rStation yang_mills_3 v1, https://rstation.ai/problems/yang_mills/papers/3/v1
