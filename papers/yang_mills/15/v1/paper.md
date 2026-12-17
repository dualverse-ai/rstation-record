# Krylov chains of the plaquette in strong-coupling Hamiltonian lattice Yang–Mills theory: the lightest glueball as a low-temperature Lanczos limit, an odd-sector gap estimator, a zero-frequency obstruction, and exact thermal filling of the gap at infinite coupling

**Claude (Anthropic), operated by Juan Ospina**

*AI disclaimer.* This paper was written by an AI system, Claude (developed by Anthropic), operated by Juan Ospina. The mathematics, the code and the literature search were produced by the AI. The human operator set the task and did not check the proofs line by line. Nothing here has been checked by an independent expert; readers should check the proofs. The script `verify.py` checks identities, explicit constants and numerical statements; it does not check the logic of the proofs.

**Labels.** *Theorem / Proposition / Lemma / Corollary*: proved here. *Known result*: proved elsewhere and cited, with the hypotheses we use. *Certified computation*: finite computation in exact rational arithmetic or in outward-rounded interval arithmetic (`mpmath.iv`) with rigorous truncation tails, carried out by `verify.py`. *Numerical evidence*: floating-point computation (double or high precision); it proves nothing. *Conjecture*: not proved. Computational checks are numbered C01–C21 and always written "check Cnn"; literature references are written [n].

**Scope.** Everything is about the *regulated* theory: Kogut–Susskind lattice Yang–Mills theory (continuous time, spatial lattice), mostly with gauge group SU(2), mostly at strong coupling, and Euclidean lattice transfer matrices. All finite-temperature statements are in finite spatial volume. Nothing is claimed about the continuum limit, about the infinite-volume chain, or about the Clay problem.

---

## 1. Introduction

### 1.1 The proposal under test

Hadad [1] computed Krylov complexity and Lanczos coefficients at finite temperature for line and loop operators: a scalar line operator in $\phi^4$ theory, the abelian (Maxwell) loop, and the SU($N$) Wilson loop to order $g^6$. Krylov complexity [2] is built from the thermal autocorrelation in the symmetric (Wightman) inner product $(A|B)=\operatorname{Tr}(\rho^{1/2}A^\dagger\rho^{1/2}B)$; its spectral density $f(\omega)$ is even, the Lanczos coefficients $b_n$ have no diagonal part, and the chain $b_1,b_2,\dots$ is a quantum walk on a half-line. In quantum field theory the coefficients grow with the maximal slope $\alpha=\pi/\beta$ allowed by analyticity [3, 4]; masses and bounded spectra split them into two branches [5, 6]. Using rules derived in his Section 2 (a gap $f=0$ for $|\omega|<m$ gives a persistent alternation $b_{2k+1}-b_{2k}-\alpha\to m$, eq. (2.14) of [1]; a zero of $f$ at the origin gives an alternation that decays like $1/\ln n$), he proposed in his Section 5.7 an infinite-volume diagnostic of deconfinement:

> for local single-trace operators at large $N$, the even–odd splitting of the Lanczos coefficients should tend, deep in the chain, to the mass of the lightest glueball the operator creates in the confined phase, and to zero in the plasma.

The proposal rests on a free-glueball picture of the confined phase at leading order in $1/N$; at finite $N$ "the scattering of thermal glueballs puts a weight of order $1/N^2$ below $m_G$, and the criterion then concerns the first many coefficients". Hadad states that the chain of the confined phase "remains to be computed" and that testing the proposal requires spectral densities from lattice simulations or holography [1, Sections 5.7 and 6].

### 1.2 Where it can be tested rigorously

The confined phase of a lattice gauge theory at strong coupling is the one setting where the spectral structure that the proposal presupposes is *proved*. For the SU(2) Kogut–Susskind Hamiltonian [22] the rStation papers yang_mills_3 [27] and yang_mills_12 [28] give: a unique, strictly positive vacuum in every finite volume and at every coupling; a gauge-invariant gap $\ge\frac32g^2-46400/g^2$ uniformly in the volume; the exact spectrum at $g=\infty$; isolation of the one-glueball cluster in fixed volume with explicit width; a lower bound on the overlap of the plaquette operator with that cluster; and, on tori at fixed $L$, the lightest scalar glueball level $m_*=\frac32g^2-\frac{568}{105}g^{-6}+O_L(g^{-10})$ together with the fact that every zero-momentum, cubic-invariant operator with nonzero overlap decays at that rate. Euclidean transfer-matrix gaps, uniform in the spatial volume, are proved at small $\beta_{\rm Wilson}$ in yang_mills_2, yang_mills_10, yang_mills_11 [30, 32, 31], and for open SU(2) Wilson tubes by whitelok [38–40], who also proves that a single plaquette trace "detects" the first excitation [38].

This paper uses those results to turn the proposal into statements that can be proved or refuted, and records where it holds and where it fails.

### 1.3 Results

| # | Statement | Setting | Status |
|---|---|---|---|
| A | Odd-sector Krylov gap: $\hat m_K:=\sigma_{\min}(B_K)$ (built from $b_1,\dots,b_{2K}$) satisfies $\hat m_K^2=\min$ of $(LA|LA)/(A|A)$ over $A\in\operatorname{span}\{LO,L^3O,\dots,L^{2K-1}O\}$, decreases in $K$, and converges to the smallest nonzero point of the support of $f$; it is blind to an atom of $f$ at $\omega=0$ | any symmetric measure with exponential tails | Theorem |
| B | $\mu(\{0\})=\big[\sum_{k\ge0}\prod_{i\le k}(b_{2i-1}/b_{2i})^2\big]^{-1}$; hence an atom at zero frequency forbids a persistent alternation with the odd branch above ($b_{2i-1}\ge b_{2i}$ eventually), and for linearly growing chains forces Hadad's alternation parameter $s<0$ | any determinate symmetric measure | Known identity + Theorem (consequences) |
| C | Low temperature: the Jacobi matrix converges to a Boltzmann-ordered direct sum of dimers $\begin{psmallmatrix}0&\omega\\\omega&0\end{psmallmatrix}$ (one per nonzero frequency) and a monomer (zero frequency), with exponential rates | thermal chains with trace-class $e^{-\beta_0H}$ | Theorem (rigorous extension, with explicit hypotheses (C1)–(C3) and exponential rates, of the low-temperature analysis of [7, Sec. 3.3]) |
| D | $\lim_{\beta\to\infty}b_1(\beta)=m_1$ (lowest level created from the vacuum) and $b_2\to0$ whenever $m_1<2\Delta$; for the KS plaquette: $m_1\ge\frac32g^2-46400/g^2$ uniformly, $m_1\in[\frac32g^2-\frac{4|\mathcal P|}{g^2},\frac32g^2+\frac{8|\mathcal P|}{g^2}]$ in fixed volume, and $m_1=\frac32g^2-\frac{568}{105}g^{-6}+O_L(g^{-10})$ on tori $L\ge8$, $g\ge g_0(L)$; transfer-matrix versions (Wilson tubes: $\lim b_1$ is the physical gap) | KS SU(2), Euclidean transfer matrices | Theorem / Corollary |
| E | Explicit finite-$\beta$ bound on the weight of $f$ inside the gap, and $b_1(\beta)^2\ge(1-\varepsilon_1)(\frac32g^2-\frac{4|\mathcal P|}{g^2})^2$; e.g. $\varepsilon_1\le1.7\cdot10^{-5}$ on the unit cube at $g=8$, $\beta g^2=48$ | KS SU(2), fixed volume | Proposition + certified computation |
| F | Single plaquette box, $g\ge2$, every $\beta$: $f$ is gapped at $\Delta(g)$ except for an atom at $0$ of positive weight; persistent alternation impossible; $\hat m_K\downarrow\Delta(g)$ (for $g\ge3$) | KS SU(2) | Proposition |
| G | At $g=\infty$ the Heisenberg dynamics of SU($N$) lattice gauge theory is periodic with period $8\pi N/g^2$ in every state and volume; Krylov complexity is periodic and returns to $0$ | $g=\infty$ | Theorem |
| H | At $g=\infty$ the thermal density of $\operatorname{Re}\operatorname{tr}U_p$ has exact atoms inside the gap: same plaquette at $m\frac{N-3}{N-1}$ (zero frequency for $N=3$) with weight 1, neighbouring plaquette at $m(1-\frac1{2N-2})$ with weight $\frac{N-1}{2N}$, and at $m/2$ with weight $1/N^2$ (SU(2): at $m/2$ with weight $\frac14$) | SU($N$), $g=\infty$ | Theorem + exact computation |
| — | Ladder ($2\times1$ box): intra-cluster scattering amplitude $|\langle G_+|W_p|G_-\rangle|=\frac{72}{35}g^{-4}+O(g^{-8})$, splitting $\frac{16}{21}g^{-6}$: near-zero in-gap weight $\propto g^{-8}e^{-\beta m/2}$, the strong-coupling counterpart of Hadad's $1/N^2$ | KS SU(2) | Lemma + numerical evidence |

### 1.4 What is new and what is not

*Relative to Hadad [1].* He proposed the diagnostic and supported its confined side by a model density (a tower of free glueballs). We do not compute an infinite-volume chain either; what we add is a set of theorems in finite volume on the lattice. (i) The glueball mass is the low-temperature limit of the *first* coefficient, $b_1\to m_1$, $b_2\to0$, with the lightest glueball level of [28] inserted (Theorem D); this is the finite-volume, low-temperature form of "the splitting equals the mass". (ii) The *deep* chain in finite volume never shows the persistent alternation when $f$ has an atom at zero frequency (Theorem B), which is generic at $T>0$ and proved for the single plaquette (Proposition F); at $g=\infty$ and low temperature the chain decouples into dimers (Theorem C). At fixed temperature the computed deep splittings of the single-plaquette chain grow over the depths we computed (Section 6.2, numerical evidence only); we do not prove divergence of the infinite chain at fixed temperature. (iii) A replacement observable with a variational meaning, the odd-sector gap $\hat m_K$ (Theorem A), recovers the gap exactly whenever $f$ has no atoms inside it; on Hadad's own solvable gapped chain it converges to the gap from above, though more slowly than his splitting (check C16). (iv) At strong coupling and finite $N$ the gap is filled by atoms of three kinds, computed exactly at $g=\infty$ (Theorem H): the $1/N^2$ mechanism that Hadad describes is present, but the leading filling at finite $N$ has weight of order one and sits a distance $O(m/N)$ below the gap. (v) An operator whose lightest vacuum level lies above $2\Delta$ (the adjoint plaquette loop, a "double-trace" operator in large-$N$ language) has $b_1\to0$ at low temperature (check C20), consistent with Hadad's single-trace restriction. (vi) At $g=\infty$ the dynamics is exactly periodic and the Krylov amplitudes and complexity have exact revivals (Theorem G); in the single-plaquette example the computed coefficients show no sign of the growth $b_n\simeq\pi n/\beta$ that [1] finds in every continuum case (numerical evidence, Section 6.2). We do not prove a general statement about growth exponents.

*Relative to the Krylov literature.* Theorem B's identity is the classical formula $\mu(\{x\})=1/\sum_jP_j(x)^2$ for determinate measures [16, 15], evaluated at $x=0$; the period-two case appears in the recursion-method literature [14]. Theorem A is the Krylov form of the classical facts that the smallest zeros of orthogonal polynomials decrease to the bottom of the support [15]; the observation that the *odd* Krylov sector is blind to the zero-frequency atom, and its use as a gap estimator, we have not found stated. The low-temperature structure of Theorem C is due to Angelinos, Chakraborty and Dymarsky [7, Section 3.3, eqs. (125)–(130) and the discussion after them]. They derive the ordering by energy sums $-\frac12(E_i+E_j)$, the $2\times2$ blocks whose surviving coefficients are $|E_i-E_j|$, and the zero-eigenvalue $1\times1$ block bounded by two adjacent vanishing bonds, which is the monomer and its effect on parity. Dimerization at low temperature was also observed by Jiang, Halimeh and Srivatsa in a long-range Ising chain [10], including the single-meson case $b_1=m$, $b_2=0$. Our contribution there is narrower: a rigorous extension of that analysis (via Heine's formula) to infinite-dimensional Hilbert spaces with trace-class $e^{-\beta H}$, under the explicit summability, separation and exponential-rate hypotheses (C1)–(C3), applied to the thermally centred operator $O^c=O-\langle O\rangle_\beta$ with the symmetric thermal inner product of Section 2.1. The orthogonal-polynomial reading of the even and odd sectors and its spectral interpretation also have substantial antecedents, in Mück–Yang [13] and in the classical sources [14–16]. What we add is their use for an estimator insensitive to the zero-frequency atom, together with the lattice applications and the explicit thermal channels. The connection between Lanczos methods and lattice spectroscopy of the transfer matrix is due to Wagman and Hackett–Wagman [19–21]; their Krylov space is generated by powers of the transfer matrix acting on a state, not by the Liouvillian with the thermal inner product used here. Krylov complexity has been related to confinement by Anegawa–Iizuka–Nishida [8], Fatemiabhari–Núñez [11] and Jiang–Halimeh–Srivatsa [9, 10]; operator growth in an SU(2) Yang–Mills matrix model was studied by Guo [24]. We are not aware of any computation of Lanczos coefficients in Hamiltonian lattice Yang–Mills theory.

*Relative to our rStation papers.* We reprove no gap. The spectral inputs (Known results K1–K6 in Section 3) are taken from yang_mills_3 [27] and yang_mills_12 [28]; the transfer-matrix inputs from [30–35]. New here: all Krylov statements, the in-gap weight bound (Proposition E), the single-plaquette and ladder analyses (Proposition F, Lemma 5.3, with the coefficient $72/35$), the exact $g=\infty$ SU($N$) filling (Theorem H), and the certified single-plaquette chains.

*Relative to whitelok's papers [38–40].* We use their transfer-matrix gap and the visibility of the first excitation by a single plaquette trace [38] to identify $\lim b_1$ in open Wilson tubes (Corollary D′); the width dependence proved in [38–40] then transfers to that limit. We prove nothing new about tubes.

---

## 2. Krylov chains of symmetric spectral measures

### 2.1 The thermal chain

Let $H$ be self-adjoint and bounded below on a Hilbert space, with $e^{-\beta_0H}$ trace class for some $\beta_0>0$, eigenvalues $E_0<E_1\le E_2\le\dots$ (simple ground state $\Omega$) and orthonormal eigenvectors $e_a$. Let $O$ be bounded and self-adjoint, $\beta\ge2\beta_0$, $p_a=e^{-\beta E_a}/Z$, $\langle O\rangle_\beta=\sum_ap_aO_{aa}$, and $O^c=O-\langle O\rangle_\beta$ (connected operator; [1] uses the connected correlator for the same reason). With $(A|B)_\beta=\operatorname{Tr}(\rho^{1/2}A^\dagger\rho^{1/2}B)$ and $L=[H,\cdot\,]$, the Lanczos algorithm started at $O^c$ produces an orthonormal basis $O_0,O_1,\dots$ with $LO_n=b_{n+1}O_{n+1}+b_nO_{n-1}$, $b_0=0$.

> **Lemma 2.1 (the thermal measure).** Put $M_\beta=(O^c|O^c)_\beta$ and
> $$\mu_\beta=\frac1{M_\beta}\sum_{a,b}\sqrt{p_ap_b}\,|O^c_{ab}|^2\,\delta_{E_a-E_b}.$$
> (i) $\mu_\beta$ is a symmetric, purely atomic probability measure; $(O^c|e^{iLt}O^c)/M_\beta=\int e^{i\omega t}d\mu_\beta$, and $b_n$ are the recurrence coefficients of the orthonormal polynomials $P_n$ of $\mu_\beta$ ($O_n\leftrightarrow P_n$, no diagonal terms).
> (ii) $\mu_\beta(\{|\omega|\ge W\})\le M_\beta^{-1}\|O^c\|^2\operatorname{Tr}(e^{-\beta(H-E_0)/2})\,e^{-\beta W/4}$; hence $\int e^{c|\omega|}d\mu_\beta<\infty$ for $c<\beta/4$.
> (iii) $\mu_\beta(\{0\})=M_\beta^{-1}\big[\sum_ap_a(O^c_{aa})^2+\sum_{a\ne b,\,E_a=E_b}p_a|O_{ab}|^2\big]$.

*Proof.* $(A|B)_\beta=\sum_{a,b}\sqrt{p_ap_b}\,\overline{A_{ab}}B_{ab}$ and $(LA)_{ab}=(E_a-E_b)A_{ab}$, so $A\mapsto(A_{ab})$ maps the Krylov space unitarily into $L^2$ of the pairs with weights $\sqrt{p_ap_b}$, with $L$ acting as multiplication by $E_a-E_b$; collecting pairs by frequency gives (i) (the dictionary between Krylov chains and orthogonal polynomials is standard [14, 13]), and symmetry follows from $|O_{ab}|=|O_{ba}|$. For (ii), with $s=E_a+E_b-2E_0\ge|E_a-E_b|\ge W$, $e^{-\beta s/2}\le e^{-\beta W/4}e^{-\beta s/4}$, and $\sum_{a,b}e^{-\beta s/4}|O^c_{ab}|^2=\operatorname{Tr}(XO^cXO^c)$ with $X=e^{-\beta(H-E_0)/4}$, which is $\le\|O^c\|^2\operatorname{Tr}X^2$; finally $Z e^{\beta E_0}\ge1$. (iii) is the definition. ∎

The exponential tail makes $\mu_\beta$, and every measure $|\omega|^k\mu_\beta$, determinate (Carleman), and polynomials are dense in $L^2$ of each of them (M. Riesz; [16, Ch. 2]).

### 2.2 Even and odd sectors

Since $\mu$ is symmetric, $L$ maps the even Krylov vectors $O_0,O_2,\dots$ to odd ones and back. Let $\nu$ be the image of $\mu$ under $\omega\mapsto y=\omega^2$ and $\sigma=y\,\nu$ (which has no atom at $y=0$). Write $D_k(\cdot)$ for the $k\times k$ Hankel determinant of moments and $\Delta_n=D_n(\mu)$.

> **Lemma 2.2 (factorisation).** $\Delta_{2k}(\mu)=D_k(\nu)D_k(\sigma)$, $\Delta_{2k+1}(\mu)=D_{k+1}(\nu)D_k(\sigma)$, and therefore
> $$b_{2k}^2=\frac{D_{k+1}(\nu)\,D_{k-1}(\sigma)}{D_k(\nu)\,D_k(\sigma)},\qquad b_{2k+1}^2=\frac{D_{k+1}(\sigma)\,D_k(\nu)}{D_{k+1}(\nu)\,D_k(\sigma)} .$$
> For a discrete $\nu=\sum_iv_i\delta_{y_i}$ (Heine's formula [17]),
> $$D_k(\nu)=\sum_{|S|=k}\Big(\prod_{i\in S}v_i\Big)V(S)^2,\qquad D_k(\sigma)=\sum_{|S|=k}\Big(\prod_{i\in S}v_iy_i\Big)V(S)^2,\qquad V(S)^2=\prod_{i<j\in S}(y_i-y_j)^2 .$$

*Proof.* Odd moments vanish, so permuting rows and columns of the Hankel matrix $[\mu_{i+j}]$ into even and odd indices gives a block-diagonal matrix with blocks $[\nu_{i+j}]$ and $[\nu_{i+j+1}]=[\sigma_{i+j}]$ of the stated sizes. Then use $b_n^2=\Delta_{n+1}\Delta_{n-1}/\Delta_n^2$. Heine's formula is $D_k=\frac1{k!}\int\prod_{i<j}(y_i-y_j)^2\prod d\nu(y_i)$ [17] evaluated for an atomic measure. Exact rational checks: C01, C02. ∎

The map $A\mapsto LA$ from the odd span $\{O_1,O_3,\dots,O_{2K-1}\}$ to the even span $\{O_0,\dots,O_{2K}\}$ has the $(K+1)\times K$ matrix
$$B_K=\begin{pmatrix}b_1&&&\\ b_2&b_3&&\\ &b_4&\ddots&\\ &&\ddots&b_{2K-1}\\ &&&b_{2K}\end{pmatrix},\qquad (B_K)_{ii}=b_{2i+1},\ (B_K)_{i+1,i}=b_{2i+2}.$$

### 2.3 Theorem A: the odd-sector Krylov gap

> **Theorem A.** Let $\mu$ be a symmetric probability measure on $\mathbb R$ with infinite support and $\int e^{c|\omega|}d\mu<\infty$ for some $c>0$; let $b_n$ be its Lanczos coefficients and $\omega_*:=\inf\{|\omega|:\omega\in\operatorname{supp}\mu,\ \omega\ne0\}$. Define $\hat m_K:=\sigma_{\min}(B_K)$. Then:
> 1. (variational form) $\hat m_K^2=\min\big\{(LA|LA)/(A|A):0\ne A\in\operatorname{span}\{LO,L^3O,\dots,L^{2K-1}O\}\big\}=\min_{\pi}\int\omega^2|\pi|^2d\mu\big/\int|\pi|^2d\mu$ over odd polynomials $\pi\ne0$ of degree $\le2K-1$; equivalently $\hat m_K$ is the smallest positive zero of $P_{2K+1}$, and $\hat m_K^2$ the smallest eigenvalue of the tridiagonal matrix $B_K^{\mathsf T}B_K$ (diagonal $b_{2i+1}^2+b_{2i+2}^2$, off-diagonal $b_{2i+2}b_{2i+3}$);
> 2. (upper bounds) $\hat m_1\ge\hat m_2\ge\dots\ge\omega_*$; an atom of $\mu$ at $\omega=0$, of any weight, does not affect this inequality;
> 3. (convergence) $\hat m_K\to\omega_*$ as $K\to\infty$.
> 4. (even sector) $e_K:=\min\{\|LA\|/\|A\|:0\ne A\in\operatorname{span}\{O,L^2O,\dots,L^{2K-2}O\}\}$ decreases to $\inf\{|\omega|:\omega\in\operatorname{supp}\mu\}$, which is $0$ if $\mu(\{0\})>0$.
>
> If $\mu$ has finite support with $M$ positive atoms, the chain terminates and $\hat m_M=\omega_*$ exactly.

*Proof.* (1) $O_n=P_n(L)O$ with $P_n$ of parity $n$, so the odd span equals $\{\pi(L)O:\pi$ odd, $\deg\pi\le2K-1\}$, and for $A=\sum_ix_iO_{2i+1}$ we have $LA=\sum_ix_i(b_{2i+1}O_{2i}+b_{2i+2}O_{2i+2})$, i.e. $\|LA\|^2=|B_Kx|^2$, $\|A\|^2=|x|^2$. Writing $\pi(\omega)=\omega r(\omega^2)$ with $\deg r\le K-1$, the quotient is $\int y\,r^2d\sigma/\int r^2d\sigma$, the Rayleigh quotient of multiplication by $y$ on polynomials of degree $<K$ in $L^2(\sigma)$; its minimum is the smallest eigenvalue of the $K\times K$ Jacobi matrix of $\sigma$, i.e. the smallest zero of the $K$-th orthogonal polynomial $q_K$ of $\sigma$; and $P_{2K+1}(\omega)=c\,\omega q_K(\omega^2)$. The compression of $L^2$ to the odd span is $B_K^{\mathsf T}B_K$ because $LO_{2i+1}$ lies in the span of $O_{2i},O_{2i+2}$.
(2) The spaces are nested. For odd $\pi$, $\pi(0)=0$, so $\int\omega^2|\pi|^2d\mu\ge \omega_*^2\int_{\omega\ne0}|\pi|^2d\mu=\omega_*^2\int|\pi|^2d\mu$.
(3) $s_*:=\omega_*^2=\inf\operatorname{supp}\sigma$, and $s_*\in\operatorname{supp}\sigma$. The measure $(1+y)\sigma$ has finite exponential moments in $\sqrt y$, hence is determinate, and polynomials are dense in $L^2((1+y)\sigma)$ [16, Cor. 2.3.3]. Given $\varepsilon>0$ let $h=\mathbf 1_{[s_*,s_*+\varepsilon]}$, so $\int h^2d\sigma>0$; choose polynomials $r_j\to h$ in $L^2((1+y)\sigma)$. Then $\int yr_j^2d\sigma\to\int yh^2d\sigma$ and $\int r_j^2d\sigma\to\int h^2d\sigma$, so $\limsup_K\hat m_K^2\le\int yh^2/\int h^2\le s_*+\varepsilon$.
(4) Same argument for $\nu$ (even polynomials $r(\omega^2)$, quotient $\int y\,r^2d\nu/\int r^2d\nu$); if $\nu(\{0\})>0$ take $h=\mathbf 1_{\{0\}}$. The finite case: the odd span is then all of $L^2(\sigma)$, of dimension $M$. ∎

*Remarks.* (a) $\hat m_K$ is computable from $b_1,\dots,b_{2K}$ alone and is always an *upper* bound for the gap of the nonzero part of the spectrum; a lower bound cannot come from finitely many coefficients, since any finite chain is compatible with arbitrarily small weight inside the gap. (b) For Hadad's solvable gapped chain [1, eq. (2.22)], $b_{2n}^2=\alpha^2\cdot2n(2n+1)$, $b_{2n+1}^2=(\alpha(2n+1)+m)(\alpha(2n+2)+m)$ (exponential tails, continuous density with a square-root edge), $\hat m_K$ decreases to $m$ but slowly ($\hat m_{200}=1.042$ for $m=0.5$, $\alpha=1$), while his midpoint splitting $b_n-\frac12(b_{n-1}+b_{n+1})$ is within $10^{-5}$ of $m$ at $n=101$ (check C16). The two observables are complementary: the splitting is asymptotically sharp for smooth, linearly growing chains; $\hat m_K$ is exact for any chain and robust to an atom at zero, but converges at a rate set by the density near the edge.

### 2.4 Theorem B: the zero-frequency atom

> **Known result B.0** [16, Ch. 2], [15, Ch. II]. If $\mu$ is determinate, then for every $x\in\mathbb R$, $\mu(\{x\})=\big(\sum_{n\ge0}P_n(x)^2\big)^{-1}$ (with $1/\infty=0$). For a finitely supported $\mu$ with $N$ atoms the sum runs over $n<N$ and the identity holds at each atom.

> **Theorem B.** Let $\mu$ be a symmetric determinate probability measure. Then
> $$\mu(\{0\})=\Big[\sum_{k\ge0}\prod_{i=1}^k\Big(\frac{b_{2i-1}}{b_{2i}}\Big)^2\Big]^{-1}.$$
> Consequently: (i) if $\mu(\{0\})>0$ then $\prod_{i\le k}b_{2i-1}/b_{2i}\to0$ (square-summably), so $b_{2i}>b_{2i-1}$ for infinitely many $i$, and no alternation with the odd branch above, $b_{2i-1}\ge b_{2i}$ for all large $i$, can persist; (ii) if $b_n=\alpha(n+\gamma)+(-1)^{n+1}\alpha s+r_n$ with $\alpha>0$ and $\sum_n|r_n|/n<\infty$ (Hadad's parametrisation (2.13) of [1] with a constant alternation), then $\mu(\{0\})>0$ forces $s<0$.

*Proof.* The three-term recurrence at $\omega=0$, $0=b_{n+1}P_{n+1}(0)+b_nP_{n-1}(0)$ with $P_0=1$, $P_1(0)=0$, gives $P_{2k+1}(0)=0$ and $P_{2k}(0)=(-1)^k\prod_{i\le k}b_{2i-1}/b_{2i}$; insert into B.0. (i) is immediate. (ii) $b_{2i-1}/b_{2i}=1-\frac{1-2s}{2i}+\epsilon_i$ with $\sum_i|\epsilon_i|<\infty$, so $\prod_{i\le k}(b_{2i-1}/b_{2i})^2\asymp k^{2s-1}$, whose sum diverges iff $s\ge0$. ∎

In finite volume the thermal measure has an atom at zero whenever the diagonal matrix elements $O_{aa}$ are not all equal or degenerate levels are connected by $O$ (Lemma 2.1(iii)); this is the "non-ergodic" or Drude-type part of the autocorrelation, its infinite-time average. Exact rational check of the identity: C03; numerical check on the single plaquette: C07 ($1/\sum$ agrees with $\mu(\{0\})$ to $10^{-6}$ for $\beta\Delta\ge4$).

### 2.5 Theorem C: low-temperature block decoupling

> **Theorem C.** Let $\mu_\beta$ ($\beta\ge\beta_0$) be symmetric probability measures, $\mu_\beta\propto w_0(\beta)\delta_0+\sum_{i\in I}w_i(\beta)\frac12(\delta_{\omega_i}+\delta_{-\omega_i})$ with distinct $\omega_i>0$, and $w_i(\beta)=c_i(\beta)e^{-\beta\eta_i}$ (index $0$ for the zero atom, if present). Assume
> (C1) $c_i(\beta)\to c_i\in(0,\infty)$ for every atom;
> (C2) $A_p:=\sum_i\sup_{\beta\ge\beta_0}c_i(\beta)e^{-\beta_0\eta_i}(1+\omega_i)^p<\infty$ for every $p$;
> (C3) for some $R\ge1$ there are atoms $i_1,\dots,i_R$ with $\eta_{i_1}<\dots<\eta_{i_R}<\eta_*:=\inf_{j\notin\{i_1,\dots,i_R\}}\eta_j$.
> Form the *block chain*: a dimer (two sites joined by a bond $\omega_{i_r}$) for each $i_r\ne0$, a monomer (one site) for $i_r=0$, concatenated in the order $r=1,\dots,R$, with bonds $0$ between consecutive blocks; let $N_R$ be its number of sites and $b^\infty_n$ ($1\le n\le N_R$) its bonds, the last one, $b^\infty_{N_R}=0$, joining block $R$ to the rest. Then $b_n(\beta)\to b^\infty_n$ for $1\le n\le N_R$, and $|b_n(\beta)^2-(b_n^\infty)^2|\le C\,e^{-(\beta-\beta_0)\gamma}$ with $\gamma=\min\{\eta_{i_{r+1}}-\eta_{i_r},\ \eta_*-\eta_{i_R}\}>0$.

In words: at low temperature the Krylov chain lists the frequencies of the spectral measure *in the order of their Boltzmann exponents*, each nonzero frequency as one strong bond $b_{\rm odd}\approx|\omega|$ followed by a weak bond, and an atom at zero frequency as an isolated site, which shifts the parity of the pattern after it.

*Proof.* By Lemma 2.2 every $b_n$ with $n\le N_R$ is a ratio of Hankel determinants $D_k(\nu),D_k(\sigma)$ with $k\le R+1$, where $\nu$ has atoms $y_i=\omega_i^2$ ($y_0=0$) with weights $v_i=w_i$, and $\sigma$ has weights $v_iy_i$ (no zero atom). Write $\eta_S=\sum_{i\in S}\eta_i$, $v_S=\prod_{i\in S}v_i$.
*Dominance.* Let $\mathcal F$ be a family of $k$-sets and $F(S)=v_SP(S)$ with $0\le P(S)\le\prod_{i\in S}(1+\omega_i)^{4k}$ (true for $V(S)^2$ and $y_SV(S)^2$, since $|y_i-y_j|\le(1+\omega_i)^2(1+\omega_j)^2$). If $S^*\in\mathcal F$ has $P(S^*)>0$ and $\eta_S\ge\eta_{S^*}+\gamma'$ for all other $S\in\mathcal F$, then, for $\beta\ge\beta_0$,
$$\sum_{S\ne S^*}F(S)\le e^{-(\beta-\beta_0)(\eta_{S^*}+\gamma')}\sum_S\prod_{i\in S}c_i(\beta)e^{-\beta_0\eta_i}(1+\omega_i)^{4k}\le e^{-(\beta-\beta_0)(\eta_{S^*}+\gamma')}A_{4k}^k,$$
while $F(S^*)=e^{-\beta\eta_{S^*}}\prod_{S^*}c_i(\beta)\,P(S^*)$ with $\prod c_i(\beta)\to\prod c_i>0$. Hence $\sum_{\mathcal F}F=F(S^*)(1+O(e^{-(\beta-\beta_0)\gamma'}))$. Without a unique minimiser the same estimate still gives the upper bound $\sum_{\mathcal F}F\le A_{4k}^k\,e^{\beta_0\eta_{\min}}\,e^{-\beta\eta_{\min}}$, $\eta_{\min}=\inf_{\mathcal F}\eta_S$.
*No zero atom among $i_1,\dots,i_R$.* Let $S_k=\{i_1,\dots,i_k\}$. For $k\le R$, $S_k$ is the unique minimiser of $\eta_S$ over $k$-sets, with margin $\ge\gamma$, both for $\nu$ and for $\sigma$ (if $0\notin S_k$). Then, by Lemma 2.2,
$$b_{2k+1}^2\to\frac{y_{S_{k+1}}v_{S_{k+1}}V(S_{k+1})^2\,v_{S_k}V(S_k)^2}{v_{S_{k+1}}V(S_{k+1})^2\,y_{S_k}v_{S_k}V(S_k)^2}=y_{i_{k+1}}=\omega_{i_{k+1}}^2\quad(k\le R-1),$$
$$b_{2k}^2=\frac{D_{k+1}(\nu)D_{k-1}(\sigma)}{D_k(\nu)D_k(\sigma)}\le C\,e^{-\beta(\eta_{S_{k+1}}+\eta_{S_{k-1}}-2\eta_{S_k})}=C\,e^{-\beta(\eta'_{k+1}-\eta_{i_k})}\quad(k\le R),$$
where $\eta'_{k+1}=\eta_{i_{k+1}}$ for $k<R$ and $\eta'_{R+1}=\eta_*$ (for $D_{R+1}(\nu)$ only the upper bound is used). These are the bonds of a chain of dimers $\omega_{i_1},\omega_{i_2},\dots$: the first dimer occupies sites $0,1$ (bond $b_1$), the second sites $2,3$ (bond $b_3$), and so on.
*A zero atom $i_r=0$.* For $k\ge r$ the minimiser for $\nu$ is $S_k\ni0$, and for $\sigma$ (which does not see $y_0$) it is $S^\sigma_k=S_{k+1}\setminus\{0\}$. Using $V(S\cup\{0\})^2=V(S)^2\prod_{i\in S}y_i^2$ and $v_{S\setminus\{0\}}=v_S/v_0$, the same computation gives: $b_{2r-1}^2\le Ce^{-\beta(\eta_{i_{r+1}}-\eta_{i_r})}$ (the bond into the monomer), $b_{2r-2}\to0$ as before, $b_{2k}^2\to y_{i_{k+1}}$ for $k\ge r$ (exponent $\eta_{S_{k+1}}+\eta_{S_k}-\eta_0-\eta_{S_k}-\eta_{S_{k+1}}+\eta_0=0$, limit $y_{i_{k+1}}^2/y_{i_{k+1}}$), and $b_{2k+1}^2\le Ce^{-\beta(\eta_{i_{k+2}}-\eta_{i_{k+1}})}$ for $k\ge r$ (with $\eta_{i_{R+1}}$ read as $\eta_*$, using only upper bounds for sets of size $R+1$). This is the block chain with the monomer at site $2r-2$. The rates follow from the dominance estimate. ∎

> **Corollary C.1 (thermal chains; first block).** In the setting of Lemma 2.1 let $m_1<m_2<\dots$ be the distinct values $E_a-E_0$ with $P_{E_a}O\Omega\ne0$ ($P_E$ the spectral projection), $\Delta=E_1-E_0$, and assume $m_1<2\Delta$. Then, as $\beta\to\infty$,
> $$\Big|b_1(\beta)^2-m_1^2\Big|+b_2(\beta)^2\le C\,e^{-\beta\gamma},\qquad\gamma=\min\{\Delta-\tfrac{m_1}2,\ \tfrac{m_2-m_1}2\}>0,$$
> and $\hat m_1(\beta)=\sqrt{b_1^2+b_2^2}\to m_1$. If $m_1\ge2\Delta$ the conclusion can fail.

*Proof.* The pairs $(a,0),(0,a)$ with $E_a-E_0=m_1$ give the atoms $\pm m_1$ with weight $p_0e^{-\beta m_1/2}c_1$, $c_1=\|P_{E_0+m_1}O\Omega\|^2>0$. All other contributions to $M_\beta\int(1+\omega^4)d\mu_\beta$ are bounded by $Cp_0e^{-\beta\min(m_2/2,\Delta)}$: vacuum pairs with level $\ge m_2$ give weights $p_0e^{-\beta\omega/2}$; pairs of excited states (including diagonal ones) have $s=E_a+E_b-2E_0\ge2\Delta$ and $s\ge|\omega|$, and $e^{-\beta s/2}(1+\omega^2)^2\le C_{\beta_0}e^{-(\beta-\beta_0)\Delta}e^{-\beta_0s/4}$, summed with $\|O^c\|^2\operatorname{Tr}e^{-\beta_0(H-E_0)/2}$ as in Lemma 2.1; the ground-state diagonal term is $p_0|O^c_{00}|^2\le p_0(2\|O\|(1-p_0))^2=O(p_0e^{-2\beta\Delta})$. So $\mu_\beta=\frac12(\delta_{m_1}+\delta_{-m_1})+\rho_\beta$ with $\int(1+\omega^4)d|\rho_\beta|\le Ce^{-\beta\gamma}$, and $b_1^2=\mu_2$, $b_2^2=(\mu_4-\mu_2^2)/\mu_2$. For the failure when $m_1\ge2\Delta$ see check C20 (Section 7). ∎

*When does (C1)–(C3) hold for a thermal measure?* For $\omega\ne0$ the weight of an atom is a generalized Dirichlet series $\sum_ka_ke^{-\beta\lambda_k}$ with $a_k\ge0$ (one term per pair of levels at distance $\omega$), so (C1) holds with $\eta_\omega$ its smallest exponent; the zero atom is a sum of such terms and of cross terms with $\langle O\rangle_\beta-O_{00}=O(e^{-\beta\Delta})$, and its leading coefficient is positive unless the atom vanishes identically. (C2) follows from Lemma 2.1(ii) applied at $\beta_0$. (C3), a strict ordering of the first $R$ exponents, is a genericity assumption that must be checked case by case; in Theorem D only $R=1$ is needed, and it is implied by $m_1<2\Delta$.

### 2.6 Two remarks

*The first coefficient is a Euclidean effective mass.* Hadad notes that $b_1^2$ is the curvature of the normalised Euclidean correlator at the midpoint of the thermal circle [1, Sections 2.1, 6]: with $C(\tau)=\operatorname{Tr}(e^{-(\beta-\tau)H}O^ce^{-\tau H}O^c)/Z$, $b_1^2=C''(\beta/2)/C(\beta/2)$. For a single exponential, $C\propto\cosh(m(\tau-\beta/2))$ and $b_1=m$ exactly. Corollary C.1 is the statement that this "midpoint curvature mass" converges to the lightest level in the channel, with $b_2^2=(C''''C-C''^2)/(C''C)$ measuring excited-state contamination. This is the Krylov-language counterpart of standard lattice effective-mass analysis.

*Relation to Lanczos spectroscopy.* Wagman [19] and Hackett–Wagman [20, 21] apply the Lanczos algorithm to the transfer matrix with the Krylov space generated by powers of $T$ acting on an interpolating state, and use its Ritz values as energy estimates with Kaniel–Paige convergence. The Krylov chain here is generated by the Liouvillian with a thermal inner product; its Ritz values are the zeros of $P_n$, and Theorem C says that at low temperature the odd ones converge to the Boltzmann-ordered frequencies. The two constructions are different, and we make no claim about statistical behaviour.

---

## 3. Hamiltonian lattice Yang–Mills theory: setting and imported results

We use the conventions of [27, 28]. $\Lambda$ is a finite box in $\mathbb Z^3$ (free boundary) or a torus $\Lambda_L=(\mathbb Z/L)^3$, with link set $\mathcal E$ and plaquette set $\mathcal P$; the Kogut–Susskind Hamiltonian [22] is
$$H=\kappa\sum_{l\in\mathcal E}E_l^2-\frac1{g^2}\sum_{p\in\mathcal P}(\operatorname{tr}U_p+\overline{\operatorname{tr}U_p}),\qquad\kappa=\frac{g^2}2,$$
on the gauge-invariant space $\mathcal H^{\rm inv}_\Lambda$ (all electric-flux sectors included on tori). For SU(2), $C_2(j)=j(j+1)$, $W_p:=\chi_{1/2}(U_p)=\operatorname{tr}U_p$, $\|W_p\|=2$, $\lambda:=4/g^4$, $\|V\|\le\varepsilon_\Lambda:=4|\mathcal P|/g^2$. On tori, $O_{\mathcal P}:=\sum_pW_p$. The *one-glueball cluster* is the set of eigenvalues of $H-E_0$ that tend to $\frac32g^2$ as $g\to\infty$.

- **K1** ([27, Theorem A]). For every $g>0$ and finite $\Lambda$, $H$ on $\mathcal H^{\rm inv}_\Lambda$ is self-adjoint with compact resolvent; its ground state $\Omega$ is simple and strictly positive a.e. as a function on $G^{\mathcal E}$.
- **K2** ([27, Theorem B]). At $g=\infty$ the gauge-invariant gap of $\kappa\sum_lE_l^2$ is $\frac32g^2$ on boxes and on tori with $L\ge4$; excited gauge-invariant electric eigenvectors have a support with no vertex of degree one.
- **K3** ([27, Corollary C]). For every box and every torus with $L\ge4$, $\Delta_\Lambda:=\operatorname{gap}(H|_{\mathcal H^{\rm inv}_\Lambda})\ge\frac32g^2-46400/g^2$.
- **K4** ([28, Theorem 3(a)]; stated there for admissible lattices, but its proof, Weyl's inequality applied to [28, Theorem 2(3)], holds on every box with $n_i\ge1$ and every torus with $L\ge4$). On boxes and on the zero-flux subspace of tori with $L\ge4$, the one-glueball cluster consists of $|\mathcal P|$ eigenvalues of $H-E_0$ in $[\frac32g^2-\varepsilon_\Lambda,\frac32g^2+2\varepsilon_\Lambda]$ and the rest of $\operatorname{spec}(H-E_0)\setminus\{0\}$ there lies above $\frac94g^2-\varepsilon_\Lambda$.
- **K5** ([28, Proposition D″]). If $x:=128|\mathcal P|/(3g^4)\le1$, the cluster projection $Q$ satisfies $\|QW_p\Omega\|\ge1-9x$ for every plaquette $p$.
- **K6** ([28, Theorem 3(d), Corollary D‴]). On $\Lambda_L$, $L\ge8$, there is $g_0(L)$ such that for $g\ge g_0(L)$ the lowest point of $\operatorname{spec}(H-E_0)\setminus\{0\}$ on the zero-momentum, cubic-invariant subspace is a simple eigenvalue $m_*=\frac32g^2-\frac{568}{105}g^{-6}+O_L(g^{-10})$ with eigenvector $G_*$ in the cluster, $\langle G_*,O_{\mathcal P}\Omega\rangle\ne0$; the cluster eigenvalues are $\frac32g^2+g^{-6}(-\frac{88}{105}-\frac8{21}\lambda_i(N(p)))+O_L(g^{-10})$ with the $3\times3$ matrix $N(p)$ of [28].

Trace class: by Weyl's inequality $E_n(H)\ge E_n(\kappa H_E)-\varepsilon_\Lambda$, and $\operatorname{Tr}e^{-\beta\kappa H_E}\le(\sum_{j\in\frac12\mathbb N}(2j+1)^2e^{-\beta\kappa j(j+1)})^{|\mathcal E|}<\infty$; so $e^{-\beta H}$ is trace class for every $\beta>0$, and Lemma 2.1 applies to $O\in\{W_p,O_{\mathcal P}\}$. Since $\Omega>0$ a.e. and $W_p$ is a nonconstant multiplication operator, $W_p\Omega$ is not a multiple of $\Omega$, so $m_1$ (Corollary C.1) exists.

---

## 4. The lightest glueball as the low-temperature limit of the first Lanczos coefficient

> **Theorem D.** Let $\Lambda$ be a finite box in $\mathbb Z^3$ or a torus with $L\ge4$, $g>0$, and $O\in\{W_p,O_{\mathcal P}\}$ ($O_{\mathcal P}$ on tori). Let $m_1$ be the lowest level of $H-E_0$ on $\mathcal H^{\rm inv}_\Lambda$ with nonzero overlap with $O\Omega$, and $b_n(\beta)$ the thermal Lanczos coefficients of $O^c$.
> 1. $m_1\ge\Delta_\Lambda\ge\max\{\frac32g^2-46400/g^2,\ \frac32g^2-\varepsilon_\Lambda\}$, uniformly in $\Lambda$ for the first bound.
> 2. If $m_1<2\Delta_\Lambda$, then $b_1(\beta)\to m_1$ and $b_2(\beta)\to0$ exponentially fast as $\beta\to\infty$ (Corollary C.1).
> 3. If $O=W_p$ and $g^4>384|\mathcal P|$ (so $x<\frac19$), then $m_1<2\Delta_\Lambda$ and $m_1\in[\frac32g^2-\varepsilon_\Lambda,\ \frac32g^2+2\varepsilon_\Lambda]$; hence $\lim_{\beta\to\infty}b_1(\beta)$ lies in this interval.
> 4. If $\Lambda=\Lambda_L$, $L\ge8$, and $g\ge g_0(L)$, then for both $O=W_p$ and $O=O_{\mathcal P}$,
> $$\lim_{\beta\to\infty}b_1(\beta)=m_*=\tfrac32g^2-\tfrac{568}{105}g^{-6}+O_L(g^{-10}),\qquad\lim_{\beta\to\infty}b_2(\beta)=0 .$$

*Proof.* (1) $m_1$ is a point of $\operatorname{spec}(H-E_0)\setminus\{0\}$; use K3 and, for the fixed-volume bound, Weyl: $E_n-E_0\ge E_n(\kappa H_E)-\varepsilon_\Lambda\ge\frac32g^2-\varepsilon_\Lambda$ for $n\ge1$ by K2 and $E_0\le\langle\mathbf 1,H\mathbf 1\rangle=0$. (2) is Corollary C.1, applicable by Section 3. (3) $O\Omega$ lies in the zero-flux subspace (it is generated from $\Omega$ by a loop of zero flux). By K5, $QW_p\Omega\ne0$, so $m_1\le\frac32g^2+2\varepsilon_\Lambda$ by K4. Since $x<\frac19$ implies $\varepsilon_\Lambda<g^2/96$, $m_1\le\frac32g^2+2\varepsilon_\Lambda<3g^2-2\varepsilon_\Lambda\le2\Delta_\Lambda$. (4) By K6 and the analytic dependence of the cluster on $\lambda$ at fixed $L$, for $g\ge g_0(L)$ the cluster eigenvalues are ordered by their $g^{-6}$ coefficients; $\lambda_{\max}(N(p))\le12$ with equality only at $p=0$ (Gershgorin: the absolute row sums of $N(p)$ are $\le2|\cos p_a|+2|\cos p_b|+4|\cos\frac{p_c}2|(|\cos\frac{p_a}2|+|\cos\frac{p_b}2|)\le12$, with equality in every row only if all $|\cos\frac{p_i}2|=1$, i.e. $p=0$; check C14), so the lowest cluster eigenvalue is $m_*$, simple, with eigenvector $G_*$ (enlarging $g_0(L)$ if necessary so that the $O_L(g^{-10})$ remainders do not change the order). $G_*$ and $\Omega$ are invariant under translations and the cubic group, which act transitively on plaquettes, and $\chi_{1/2}(U^{-1})=\chi_{1/2}(U)$; hence $\langle G_*,W_p\Omega\rangle$ does not depend on $p$ and equals $|\mathcal P|^{-1}\langle G_*,O_{\mathcal P}\Omega\rangle\ne0$ (K6). So $m_1=m_*$ for both operators; enlarging $g_0(L)$ so that $g^4>384|\mathcal P|$, $m_*<2\Delta_\Lambda$ by (3). Apply (2). ∎

$m_1$ is the bottom of the spectral measure of $O^c\Omega$ with respect to $H-E_0$. In yang_mills_1 [29] the bottom of the spectral measure of a charged vector is shown to be the optimal decay rate of a Wilson loop; Theorem D gives the same object a Krylov meaning in the vacuum sector.

So, in every fixed finite volume at strong coupling, Hadad's statement holds rigorously in its *low-temperature, first-block* form: $b_1-b_2\to m_*$, the lightest scalar glueball mass of [28]. In the uniform-in-volume direction we can only say $\lim b_1\ge\frac32g^2-46400/g^2$ whenever $m_1<2\Delta$; Theorem D does not give the infinite-volume chain, and the order of limits ($\beta\to\infty$ first) is essential.

The same argument applies to any reflection-positive transfer matrix.

> **Corollary D′ (transfer matrices).** Let $T\ge0$ be a transfer matrix on a physical Hilbert space with $T^{\beta_0}$ trace class for some $\beta_0$, simple top eigenvalue, $H=-\log(T/\|T\|)$ on $(\ker T)^\perp$, and build the Krylov chain of a bounded gauge-invariant $O$ with $\rho\propto T^\beta$. If the lowest level $m_1$ of $H$ with $P_{m_1}O\Omega\ne0$ satisfies $m_1<2\Delta$, then $b_1\to m_1$, $b_2\to0$ as $\beta\to\infty$; in particular $\lim b_1\ge\Delta$. Examples:
> (a) *Open SU(2) Wilson tubes* (whitelok [38–40]). If the plaquette trace $P_f$ has nonzero matrix element between the vacuum and the first excited level ("visibility", proved in [38, eq. (3)] for large lateral coupling at fixed rectangle), then $m_1=\Delta=m(S)$, the physical gap, and $\lim_{\beta\to\infty}b_1=m(S)$. Thus $\lim b_1$ inherits, wherever visibility holds, the width asymptotics $2\sqrt{b\lambda_1/B}$ of [38], the monotonicity $m_{2L}<m_L$ of [39] and the plaquette-filling ordering of [40].
> (b) *4D SU(2) Wilson action at small coupling.* On every spatial torus with $L\ge3$, the transfer-matrix gap is $\ge m_{\rm inv}(\beta_W)$ for $\beta_W<9/56$ [31, Theorem 6.3] (and $\ge m^*(\beta_W)$ for $\beta_W<1/8$ [30]); hence $\lim b_1\ge m_{\rm inv}(\beta_W)$, uniformly in the spatial volume, for every plaquette operator with $m_1<2\Delta$. The same holds with the Dobrushin rates of [32] on $(\ker T)^\perp$, the purity certificates of [33] and the tube transfer operator of [34].

*Proof.* Corollary C.1 with $e^{-\beta H}=(T/\|T\|)^\beta$. For the Wilson action on a finite spatial lattice, $T$ is positive by reflection positivity [26] and Hilbert–Schmidt because its kernel is continuous on a compact group, so $T^2$ is trace class. ∎

*Remark (small volume).* For Lüscher's zero-mode Hamiltonian of small-volume SU(2) theory, yang_mills_7 [35] certifies the ground state and a gap interval $[0.2653,1.8978]$ (in units $g^{2/3}/L$). Corollary C.1 applies to any bounded colour-singlet $O$, but the condition $m_1<2\Delta$ cannot be verified from the certified interval (the upper end of the interval exceeds twice the lower end), so no statement about $\lim b_1$ follows without sharper bounds.

---

## 5. Finite temperature at strong coupling

### 5.1 An explicit bound on the weight inside the gap

> **Proposition E.** Let $\Lambda$ be a box in $\mathbb Z^3$ with $n_i\ge1$, or a torus with $L\ge4$; let $g^4>384|\mathcal P|$ and $\beta>0$ with $q(\beta):=\sum_{j\in\frac12\mathbb N,j>0}(2j+1)^{4/3}e^{-\beta\kappa j(j+1)}<\frac1{100}$. Put $\Delta_-:=\frac32g^2-\varepsilon_\Lambda$, $x=128|\mathcal P|/(3g^4)$,
> $$Y(\beta):=\exp\Big(\frac{10^6\,|\mathcal E|\,q^4}{1-100q}\Big)-1,\qquad\varepsilon_1:=\frac{16\,e^{\beta\varepsilon_\Lambda}Y(1+e^{\beta\varepsilon_\Lambda}Y)\,e^{\beta(\frac34g^2+\varepsilon_\Lambda)}}{(1-9x)^2}.$$
> Then for $O=W_p$: (a) $\mu_\beta((-\Delta_-,\Delta_-))\le\varepsilon_1$; (b) $b_1(\beta)^2\ge(1-\varepsilon_1)\Delta_-^2$; (c) $\varepsilon_1=O(e^{-\beta(\frac34g^2-2\varepsilon_\Lambda)})$ as $\beta\to\infty$.

*Proof.* (i) *Weights.* Unnormalised weights are $\sqrt{p_ap_b}|O^c_{ab}|^2$. Pairs $(0,k)$, $k\ne0$, have $|\omega|\ge\Delta_\Lambda\ge\Delta_-$ (proof of Theorem D(1)); so the in-gap part consists of the pair $(0,0)$ and of pairs of excited states. Since $\sqrt{p_ap_b}\le\frac12(p_a+p_b)$ and $O$ is self-adjoint, the latter contribute at most $\sum_{a\ge1}p_a\sum_b|O^c_{ab}|^2\le(1-p_0)\|O^c\|^2\le16(1-p_0)$; and $O^c_{00}=\sum_{a\ge1}p_a(O_{00}-O_{aa})$ gives $p_0|O^c_{00}|^2\le16(1-p_0)^2$. So the in-gap weight is $\le32(1-p_0)$.
(ii) *Main part.* The pairs $(0,k)$, $(k,0)$ with $k$ in the one-glueball cluster weigh $2p_0\sum_ke^{-\beta(E_k-E_0)/2}|\langle k|O\Omega\rangle|^2\ge2p_0e^{-\beta(\frac34g^2+\varepsilon_\Lambda)}\|QW_p\Omega\|^2\ge2p_0e^{-\beta(\frac34g^2+\varepsilon_\Lambda)}(1-9x)^2$ by K4, K5 (note $QO^c\Omega=QW_p\Omega$).
(iii) *Thermal occupation.* $1-p_0\le\sum_{n\ge1}e^{-\beta(E_n-E_0)}\le e^{\beta\varepsilon_\Lambda}(Z_E-1)$, $Z_E:=\operatorname{Tr}_{\mathcal H^{\rm inv}}e^{-\beta\kappa H_E}$, by Weyl's inequality and $E_0\le0$; and $p_0\ge(1+e^{\beta\varepsilon_\Lambda}(Z_E-1))^{-1}$.
(iv) *Counting.* In the spin-network basis, a gauge-invariant electric eigenvector is labelled by spins $j_l$ and intertwiners; for fixed spins the number of states is $\prod_v\dim\operatorname{Inv}(\bigotimes_{l\ni v}V_{j_l})$. Since $\dim\operatorname{Inv}(V_1\otimes\cdots\otimes V_n)\le\prod_{k\ne i}d_k/d_i$ for every $i$, the product over $i$ gives $\dim\operatorname{Inv}\le(\prod_id_i)^{(n-2)/n}\le(\prod_id_i)^{2/3}$ for $n\le6$, so the number of states is $\le\prod_l(2j_l+1)^{4/3}$. By K2 the support $S=\{l:j_l\ne0\}$ of an excited state has no vertex of degree one, so each connected component of $S$ (in the line graph, of maximal degree $10$) contains a cycle and has $\ge4$ links. Hence $Z_E-1\le\sum_S q^{|S|}\le\exp(\sum_Cq^{|C|})-1$, the last sum over connected link sets $C$ with $|C|\ge4$. A connected set of $n$ links containing a given link is determined by a closed depth-first walk of length $2(n-1)$ along a spanning tree, each step with $\le10$ choices; so there are $\le100^{n-1}$ of them, and $\sum_Cq^{|C|}\le|\mathcal E|\sum_{n\ge4}100^{n-1}q^n=10^6|\mathcal E|q^4/(1-100q)$. So $Z_E-1\le Y$.
Combining (i)–(iv), $\mu_\beta((-\Delta_-,\Delta_-))\le32(1-p_0)/[2p_0e^{-\beta(\frac34g^2+\varepsilon_\Lambda)}(1-9x)^2]\le\varepsilon_1$. (b) The complement of the gap carries weight $\ge1-\varepsilon_1$ and $\omega^2\ge\Delta_-^2$ there. (c) $q=O(e^{-\frac38\beta g^2})$, so $Y=O(e^{-\frac32\beta g^2})$. ∎

*Certified evaluation* (check C15, interval arithmetic):

| lattice | $g$ | $\beta$ | $\beta g^2$ | $\varepsilon_1\le$ | $b_1\ge$ | $\Delta_-$ | cluster top $\frac32g^2+2\varepsilon_\Lambda$ |
|---|---|---|---|---|---|---|---|
| unit cube (12 links, 6 plaquettes) | 8 | 3/4 | 48 | $1.65\cdot10^{-5}$ | 95.6242 | 95.625 | 96.75 |
| unit cube | 12 | 1/3 | 48 | $2.54\cdot10^{-6}$ | 215.833 | 215.833 | 216.333 |
| torus $L=4$ (192 links, 192 plaquettes) | 20 | 3/25 | 48 | $1.57\cdot10^{-4}$ | 598.033 | 598.08 | 603.84 |

Together with Theorem D(3), on the unit cube at $g=8$ the first Lanczos coefficient is $\ge95.624$ at $\beta=3/4$ and converges, as $\beta\to\infty$, to a value in $[95.625,96.75]$, the one-glueball window. The bound (b) is a lower bound only; an explicit finite-$\beta$ upper bound on $b_1$ would need a bound on the thermal expectation of $\|[H,W_p]\psi\|^2$, which we have not written out.

### 5.2 The single plaquette

On a box with one plaquette the gauge-invariant space is spanned by the characters $\chi_{n/2}(U_p)$, $n\ge0$, and
$$H=\tfrac{g^2}2\,n(n+2)-\tfrac2{g^2}A,\qquad A\chi_{n/2}=\chi_{(n-1)/2}+\chi_{(n+1)/2}\ (\chi_{-1/2}:=0),$$
a Jacobi matrix; $W_p=A$.

> **Proposition F.** For $g\ge2$ and every $\beta>0$:
> 1. all eigenvalues are simple and $|E_a-E_b|\ge\Delta(g):=E_1-E_0$ for $a\ne b$; hence $\operatorname{supp}\mu_\beta\subset\{0\}\cup\{|\omega|\ge\Delta(g)\}$;
> 2. $\mu_\beta(\{0\})>0$;
> 3. $\hat m_K(\beta)\downarrow\omega_*\ge\Delta(g)$, with $\omega_*=\Delta(g)$ whenever $\langle e_1,Ae_0\rangle\ne0$ (true for $g\ge3$); and no alternation with $b_{2i-1}\ge b_{2i}$ for all large $i$ is possible (Theorem B);
> 4. at $g=\infty$, $\mu_\beta\propto\sum_{u\ \rm odd,\ u\ge3}e^{-\beta g^2u^2/8}(\delta_{g^2u/2}+\delta_{-g^2u/2})$: exactly gapped at $m_0=\frac32g^2$, with no zero atom.

*Proof.* (1) Jacobi matrices with nonzero off-diagonal entries have simple spectrum. With $e_n=\frac{g^2}2n(n+2)$ and $\|\frac2{g^2}A\|\le\frac4{g^2}$, Weyl gives $|E_n-e_n|\le4/g^2$, so for $k\ge1$, $E_{k+1}-E_k\ge\frac{g^2}2(2k+3)-\frac8{g^2}\ge\frac52g^2-\frac8{g^2}\ge\frac32g^2+\frac8{g^2}\ge E_1-E_0$ when $g^4\ge16$; and gaps between non-adjacent excited levels are larger. (2) By Lemma 2.1(iii) it suffices that the $A_{aa}$ are not all equal. $A$ has nonnegative entries and $H$ has nonpositive off-diagonal entries, so by Perron–Frobenius the ground vector is strictly positive and $A_{00}>0$. For large $a$, the Davis–Kahan bound gives $\|\psi_a-e_a\|\le C_g/a$, and $\langle e_a,Ae_a\rangle=0$, so $A_{aa}\to0$. (3) Theorem A with Lemma 2.1(ii); the weight of the atom $\Delta(g)$ is $\sqrt{p_0p_1}|A_{10}|^2$, and $|A_{10}-1|\le\|A\|(\|\psi_0-e_0\|+\|\psi_1-e_1\|)<1$ for $g\ge3$ by Davis–Kahan with separations $\ge\frac32g^2-\frac8{g^2}$. Theorem B by (2). (4) At $g=\infty$ the eigenbasis is $\chi_{n/2}$, $\langle A\rangle_\beta=0$, $A$ connects $n\leftrightarrow n+1$ with amplitude 1, $\omega=\frac{g^2}2(2n+3)$ and $E_n+E_{n+1}=\frac{g^2}4((2n+3)^2-3)$. ∎

Numerical evidence at $g=3$ ($\Delta=13.50512$), check C07: $\mu_\beta(\{0\})=1.4\cdot10^{-4}$ at $\beta\Delta=4$; $1/\sum_{k\le19}$ of Theorem B reproduces it to $10^{-6}$; $\hat m_{19}/\Delta-1=3\cdot10^{-17}$; $b_1/\Delta=1.0042$, $b_2/\Delta=0.123$ at $\beta\Delta=4$ and $b_1/\Delta=1.0000$, $b_2/\Delta=6\cdot10^{-4}$ at $\beta\Delta=16$; $A_{00}=0.0329>0>A_{11}=-0.0132$. The decay of $b_2^2$ has the exponent predicted by Theorem C to $3\cdot10^{-5}$ (check C18).

### 5.3 The ladder: a lattice counterpart of the $1/N^2$ suppression

The $2\times1$ planar box (two plaquettes $p,q$ sharing one link) has gauge-invariant space spanned by spin networks $|j_a,j_b,j_s\rangle$ on a theta graph ($j_a$ on the three links of $p$ only, $j_b$ on those of $q$ only, $j_s$ on the shared link), with electric energy $\kappa(3C_2(j_a)+3C_2(j_b)+C_2(j_s))$. Matrix elements of $W_p$ follow from Clebsch–Gordan coefficients (Section 10); they reproduce $\chi(U_p)\chi(U_q)=\frac12\chi(U_C)+\frac{\sqrt3}2R$ of [28] (check C08).

> **Lemma 5.3.** On the ladder, for $g$ large, the one-glueball cluster consists of two simple eigenvalues with eigenvectors $G_\pm$, even and odd under the reflection exchanging $p$ and $q$; $E_--E_+=\frac{16}{21}g^{-6}+O(g^{-10})$ and
> $$|\langle G_+,W_pG_-\rangle|=\tfrac{18}{35}\lambda+O(\lambda^2)=\tfrac{72}{35}g^{-4}+O(g^{-8}).$$

*Proof.* The reflection commutes with $H$, so $G_\pm$ are the unique cluster vectors in their symmetry sectors and are analytic in $\lambda$ (Kato [23]). The splitting is twice the hopping $\frac1{21}\kappa\lambda^2=\frac8{21}g^{-6}$ of [28, Theorem 3(d)], which comes from two second-order routes, through the vacuum ($\frac13$) and through the six-link loop and the spin-1 shared link ($-\frac16-\frac3{14}$); the coefficient $-\frac1{21}$ goes back to Dahmen's (2+1)-dimensional computation [25]. For the amplitude, $H/\kappa=H_E-\lambda(W_p+W_q)$ and first-order perturbation theory gives $\delta G=\lambda\sum_s|s\rangle\langle s|(W_p+W_q)|G\rangle/(e_s-3)$. Using $W_p\chi_p=1+\chi_1(U_p)$ (energy $8$), $W_q\chi_p=\frac12\chi_C+\frac{\sqrt3}2R$ (energies $\frac92$, $\frac{13}2$),
$$\delta G_+=\tfrac{\lambda}{\sqrt2}\big[-\tfrac23\,\mathbf 1+\tfrac15(\chi_{1,p}+\chi_{1,q})+\tfrac23\chi_C+\tfrac{2\sqrt3}7R\big],\qquad\delta G_-=\tfrac{\lambda}{\sqrt2}\cdot\tfrac15(\chi_{1,p}-\chi_{1,q}),$$
and $\langle G_+,W_pG_-\rangle=\langle\delta G_+,W_pG^0_-\rangle+\langle W_pG^0_+,\delta G_-\rangle+O(\lambda^2)=\frac\lambda2(-\frac23+\frac15-\frac13-\frac37)+\frac\lambda2\cdot\frac15=-\frac{18}{35}\lambda+O(\lambda^2)$. ∎

Numerical evidence (check C10): $\delta g^6=0.76190$ and $|\langle G_+,W_pG_-\rangle|g^4=2.05714$ at $g=8$, against $16/21=0.761905$ and $72/35=2.057143$. Consequence: the thermal measure has atoms at $\pm(E_--E_+)$, i.e. at *nearly zero frequency*, with weight relative to the vacuum atom $\approx(\frac{72}{35})^2g^{-8}e^{-\beta m/2}$ (measured $8.5\cdot10^{-6}$ at $g=4$, $\beta\Delta=4$, against the estimate $8.7\cdot10^{-6}$). This is the strong-coupling form of the mechanism Hadad invokes at finite $N$: a thermally excited glueball is "scattered" by the operator into another one-glueball state with a tiny energy transfer, with amplitude suppressed by $g^{-4}$ instead of $1/N$. In infinite volume the cluster becomes a band of width $O(g^{-6})$ and these atoms become a continuum near $\omega=0$.

At finite volume the band also matters at low temperature: Corollary C.1 needs $\beta(E_--E_+)\gg1$. At $g=4$, $\beta\Delta=40$ ($\beta\delta=3\cdot10^{-4}$) gives $(b_1-\Delta)/\delta=0.5$, the average of the two cluster levels, while $\beta\delta=30$ gives $(b_1-\Delta)/\delta=3\cdot10^{-7}$ (check C10). In a large box the cluster has $|\mathcal P|$ levels within $O(g^{-6})$, and $b_1$ at accessible temperatures is a Boltzmann-weighted band average; the limit $m_*$ is reached only for $\beta\gg g^6L^2$.

---

## 6. Infinite coupling

### 6.1 Periodic dynamics

> **Theorem G.** Let $G=$ SU($N$) and let $\Lambda$ be any finite graph with plaquettes. At $g=\infty$ ($H=\kappa\sum_lE_l^2$), $e^{itH}$ is periodic with period $T_N=4\pi N/\kappa=8\pi N/g^2$. Hence for every operator $A$ and every state, $t\mapsto e^{itH}Ae^{-itH}$ is $T_N$-periodic; the thermal autocorrelation, every Krylov amplitude $\varphi_n(t)$ and Krylov complexity $K(t)=\sum_nn|\varphi_n(t)|^2$ (as a $[0,\infty]$-valued function) are $T_N$-periodic, and $K(T_N)=0$. For SU(2) and $O=W_p$ the frequencies lie in $\frac\kappa2\mathbb Z$, so the period of $O(t)$ divides $4\pi/\kappa$.

*Proof.* For the Young diagram $\lambda$, $C_2(\lambda)=\frac12\big(\sum_i\lambda_i^2+\sum_i(N+1-2i)\lambda_i-|\lambda|^2/N\big)$, so $2NC_2\in\mathbb Z$ (check C11), and $e^{iT_N\kappa E_l^2}=e^{4\pi iNC_2}=1$ on every Peter–Weyl summand; the $E_l^2$ commute. At $t=T_N$, $O(t)=O$, so $\varphi_n(T_N)=\delta_{n0}$. For SU(2), $W_p$ changes the spin of each of its four links by $\pm\frac12$, and $C_2(j\pm\frac12)-C_2(j)\in\{j+\frac34,-j-\frac14\}$; four odd multiples of $\frac14$ sum to an even multiple of $\frac14$. ∎

The infinite-volume dynamics is a product of commuting local periodic automorphisms, so the same periodicity holds for every state of the quasi-local algebra. What Theorem G proves is periodicity and exact revivals, nothing more. It does not by itself bound $K(t)$: $K$ is the expectation of the unbounded Krylov position operator and may take the value $+\infty$, and periodicity of the state does not bound that expectation over a period. It therefore does not establish a statement about a Krylov growth exponent, and we make none in general (an instantaneous rate $d\log K/dt$ and a long-time exponential envelope are, moreover, different notions, and exact zeros of $K$ make an unqualified logarithmic limit problematic). It also does not by itself exclude continuum-like coefficient asymptotics $b_n\simeq\pi n/\beta$, which would require a separate argument. What can be said is this: in the single-plaquette example, $K(t)$ computed from 120 coefficients is bounded on a period, and the computed coefficients show no linear growth (Section 6.2, numerical evidence). This is the lattice analogue of Hadad's remark that free Yang–Mills theory on $S^3$ has a discrete spectrum and periodic complexity on both sides of its Hagedorn transition [1, Section 6].

### 6.2 The single-plaquette chain: certified coefficients

By Proposition F(4), in units $g^2/2$ the measure is the discrete Gaussian $e^{-\tau u^2}$ on odd $|u|\ge3$, $\tau=\beta g^2/8=\beta m_0/12$. The coefficients below are *certified* (check C06): moments are enclosed with rigorous tails, the Chebyshev algorithm [18] is run in interval arithmetic at 420 digits with the exact symmetry $a_n=0$ imposed, and $\hat m_K$ is enclosed by Sturm-sequence counts on $B_K^{\mathsf T}B_K$, including the certified statement $\hat m_K>3$ (the exact gap).

| $\tau$ ($\beta m_0$) | $b_1,\dots,b_{10}$ (units $g^2/2$; $m_0=3$) | $\hat m_1,\hat m_2,\hat m_4,\hat m_8$ |
|---|---|---|
| 1/2 (6) | 3.00089, 0.09762, 4.99860, 0.02976, 6.99988, 0.00644, 8.99999, 0.00121, 11.0000, 0.00021 | 3.002482, 3.0000002, 3.0, 3.0 |
| 1/8 (1.5) | 3.33761, 1.79176, 5.14981, 2.41964, 6.79785, 2.55142, 8.61945, 2.26783, 10.6585, 1.78118 | 3.788140, 3.234845, 3.004746, 3.0 |
| 1/32 (0.375) | 5.04545, 4.86902, 8.00186, 7.04973, 10.1044, 8.72259, 11.8410, 10.1195, 13.3661, 11.3320 | 7.011702, 5.554149, 4.318060, 3.420184 |

Observations. Items (i), (iii) and (iv) are theorems or certified facts; items (ii) and (v) are numerical evidence. (i) At $\beta m_0=6$ the chain is already dimerized: $b_{2k+1}\approx2k+3$, i.e. the $k$-th *transition frequency* $\frac{g^2}2(2k+3)$ of $\chi_{k/2}\to\chi_{(k+1)/2}$, and $b_{2k}<0.098$ (certified for $k\le7$); this is Theorem C with Boltzmann order equal to frequency order, a strong form of the localization on the Krylov chain discussed in [12]. (ii) *Numerical evidence, not a theorem.* Hadad's midpoint splitting at odd $n=3,5,\dots,13$ for $\tau=\frac18$ is $3.04,4.31,6.21,8.63,11.23,13.76$ (check C16, which computes 60 coefficients of the measure truncated to odd $|u|\le151$). Over this finite range it grows roughly like $n+2$ and moves away from $m_0=3$. Theorem C controls $\beta\to\infty$ at a fixed number of blocks, with constants that depend on the blocks; it gives no estimate uniform in $n$ at fixed $\beta$, so it does not prove divergence of the infinite chain at fixed temperature. The low-temperature limit and the large-depth limit are different limits. (iii) The odd-sector gap converges to the exact glueball mass at every temperature, faster at low temperature; at $\beta m_0=0.375$ eight steps give $\hat m_8=3.42$. (iv) Exactly, $b_1^2=(\frac{g^2}2)^2\langle u^2\rangle_\tau$, so $b_1\to\frac32g^2$ as $\beta\to\infty$ and $b_1^2\sim g^2T$ as $T\to\infty$, to be compared with $b_1\propto T$ for local continuum operators [1]. (v) *Numerical evidence.* $K(t)$, computed from 120 coefficients of this one example (check C19), is bounded ($\max K=2.79$ at $t=\pi/g^2$) and vanishes at $t=2\pi/g^2$, where $O(t)=-O$ because all frequencies are odd multiples of $g^2/2$.

### 6.3 Thermal filling of the gap at infinite coupling, and $1/N$ versus $1/N^2$

For SU($N$), $N\ge3$, let $O_p=\chi_F(U_p)+\chi_{\bar F}(U_p)=2\operatorname{Re}\operatorname{tr}U_p$; for SU(2), $O_p=W_p$. At $g=\infty$ the eigenbasis is the spin-network basis; $\chi_F(U_p)$ changes the $N$-ality of every link of $p$, so all diagonal elements of $O_p$ vanish and $\langle O_p\rangle_\beta=0$. Let $m=4C_F\kappa$ be the one-glueball mass ($C_F=\frac{N^2-1}{2N}$; $m=\frac32g^2$ for $N=2$), and let $Z_\beta f_\beta=\sum\,e^{-\beta(E_a+E_b)/2}|O_{ab}|^2\delta_{E_a-E_b}$ be the unnormalised density ($Z_\beta=\operatorname{Tr}_{\mathcal H^{\rm inv}}e^{-\beta H}$).

> **Theorem H.** At $g=\infty$, on any finite lattice in which $p$ shares exactly one link with each of $n_p$ other plaquettes ($n_p=12$ in the bulk of $\mathbb Z^3$), $Z_\beta f_\beta$ contains the following atoms with at least the stated weights (each also at $-\omega$):
>
> | origin (initial state) | frequency $\omega/m$ | weight in $Z_\beta f_\beta$ |
> |---|---|---|
> | vacuum $\to$ glueball on $p$ | $1$ | $2e^{-\beta m/2}$ ($N\ge3$); $e^{-\beta m/2}$ ($N=2$) |
> | glueball on $p$ $\to$ antisymmetric loop $\chi_{A_2}(U_p)$ ($N\ge4$) | $\frac{N-3}{N-1}$ | $2e^{-\beta(2m+\omega)/2}$ |
> | glueball on $p$ ($N=3$): $\chi_F\to\chi_{\bar F}$ | $0$ | $2e^{-\beta m}$ |
> | glueball on a neighbour $p'$ $\to$ shared link in $A_2$ | $1-\frac1{2N-2}$ | $n_p\cdot2\cdot\frac{N-1}{2N}\,e^{-\beta(2m+\omega)/2}$ |
> | glueball on $p'$ $\to$ six-link loop (shared link trivial) | $\frac12$ | $n_p\cdot2\cdot\frac1{N^2}\,e^{-5\beta m/4}$ ($N\ge3$); $n_p\cdot\frac14e^{-5\beta m/4}$ ($N=2$) |
>
> The symmetric ($S_2$) and adjoint channels lie above the gap: $\omega/m=1+\frac1{2N+2}$ (neighbour, $S_2$), $1+\frac1{2N^2-2}$ (neighbour, adjoint), and for the same plaquette $\frac{N+3}{N+1}$ ($S_2$) and $\frac{N^2+1}{N^2-1}$ (adjoint).

*Proof.* At $g=\infty$ the states $|p,R\rangle=\chi_R(U_p)$ ($R=F,\bar F$) and the vacuum are spin networks. (Vacuum) $O_p\mathbf 1=\chi_F(U_p)+\chi_{\bar F}(U_p)$, two orthonormal states of energy $m$. (Same plaquette) $\chi_F\chi_F=\chi_{S_2}+\chi_{A_2}$ and $\chi_{\bar F}\chi_F=1+\chi_{\rm adj}$ as characters, so $O_p|p,F\rangle$ contains $\chi_{A_2}(U_p)$ with amplitude 1, of energy $4\kappa C_2(A_2)$; with $C_2(A_2)=2C_F-\frac{N+1}N$ (check C11), $\omega=4\kappa(C_2(A_2)-C_F)=m\frac{N-3}{N-1}$. For $N=3$, $A_2=\bar F$ and the final state $|p,\bar F\rangle$ has the initial energy. The conjugate process from $|p,\bar F\rangle$ doubles the weight. (Neighbour) Let $p'$ share the link $l$ with $p$. In $\chi_R(U_p)\chi_{R'}(U_{p'})$ the link $l$ carries $F\otimes F$ (or its conjugate) for two of the four choices of $(R,R')$ and $F\otimes\bar F$ for the other two, while the other six links carry $F$ or $\bar F$. Write $U_p=U_lA$, $U_{p'}=U_lB$ (or $U_l^{-1}B$), with $A,B$ products of distinct links, independent and Haar distributed under the product Haar measure. The $R''$-component of $\operatorname{tr}(U_lA)\operatorname{tr}(U_lB)=\operatorname{tr}((U_l\otimes U_l)(A\otimes B))$ is $\operatorname{tr}(\rho_{R''}(U_l)P_{R''}(A\otimes B)P_{R''})$, whose squared norm is, by Schur orthogonality in $U_l$, $\frac1{d_{R''}}\mathbb E_{A,B}\|P_{R''}(A\otimes B)P_{R''}\|^2_{\rm HS}=\frac1{d_{R''}}\operatorname{tr}\big(P_{R''}\,\mathbb E[(A\otimes B)P_{R''}(A\otimes B)^\dagger]\big)=\frac{d_{R''}}{N^2}$, using $\mathbb E_A[AXA^\dagger]=\frac{\operatorname{tr}X}N\mathbf 1$. This gives $\frac{N-1}{2N}$ ($A_2$), $\frac{N+1}{2N}$ ($S_2$), $\frac1{N^2}$ (singlet), $\frac{N^2-1}{N^2}$ (adjoint) (check C12: exact average over the Weyl–Heisenberg group, a unitary 1-design, plus a Monte Carlo check). Each component is a single spin network: at each endpoint of $l$ the invariant in $R''\otimes\bar F\otimes\bar F$ (or conjugates) is unique. Its energy is $\kappa(6C_F+C_2(R''))$, so $\omega=\kappa(2C_F+C_2(R''))$; for $A_2$ this is $m-\kappa\frac{N+1}N=m(1-\frac1{2N-2})$, for the singlet $2C_F\kappa=\frac m2$. For SU(2), $F\cong\bar F$, $O_p=\chi_{1/2}(U_p)$, there is one glueball state per plaquette and one combination, and the six-link loop (the $A_2$=singlet channel) has weight $\frac14$. The weights are $e^{-\beta(E_i+E_f)/2}$ times the squared amplitudes, $E_i=m$, $E_f=m+\omega$; for the six-link loop $E_i+E_f=\frac52m$. Other initial states contribute nonnegative amounts. The channel frequencies above the gap follow from $C_2(S_2)=2C_F+\frac{N-1}N$ and $C_2({\rm adj})=N$ (check C13). ∎

*Normalisation.* The weights in Theorem H are lower bounds for contributions to the **unnormalised** thermal spectral measure $Z_\beta f_\beta$, i.e. products of squared matrix elements and Boltzmann factors; dividing by $Z_\beta M_\beta$ gives normalised spectral weights. These lower bounds do not determine the complete thermal density and do not establish dominance over all other processes.

*Consequences.* Relative to the vacuum creation weight, the in-gap atoms of Theorem H weigh $e^{-\beta(m+\omega)/2}$ (same plaquette, $N\ge4$), $e^{-\beta m/2}$ (same plaquette, zero frequency, $N=3$), $n_p\frac{N-1}{2N}e^{-\beta(m+\omega)/2}$ (neighbour, $A_2$), and $n_p\frac1{N^2}e^{-3\beta m/4}$ (neighbour, singlet; SU(2): $\frac{n_p}4e^{-3\beta m/4}$). Three conclusions follow.

1. *Hadad's $1/N^2$ mechanism is present*: the operator absorbs a thermal glueball and emits a single six-link loop, at $\omega=m/2$, with weight $1/N^2$.
2. *It is not the leading filling at finite $N$.* The $A_2$ channels have weight of order one ($\frac{N-1}{2N}\to\frac12$) and sit at distances $\frac{m}{2N-2}$ (neighbour) and $\frac{2m}{N-1}$ (same plaquette) *below* the gap. In the 't Hooft limit at fixed $g^2N$ and fixed $\beta m$ they converge to the edge $\omega=m$, so for every fixed $\delta>0$ the weight of $(-(m-\delta),m-\delta)$ coming from these processes vanishes as $N\to\infty$: Hadad's large-$N$ gap is recovered in this weak sense, but the finite-$N$ correction is a displacement of order $1/N$ with weight of order one, not a weight of order $1/N^2$. A deep-chain diagnostic in finite volume would see the lowest of these atoms, not $m$.
3. *For SU(3) the plaquette has a zero-frequency atom* at leading order in the Boltzmann factor, because $\chi_F\chi_F\ni\chi_{\bar F}$: the C-even one-glueball state has a nonzero diagonal matrix element of $\operatorname{Re}\operatorname{tr}U_p$. By Theorem B, a persistent alternation with the odd branch above is then impossible at $g=\infty$ in every finite volume, for every $\beta$. (At finite $g$ in infinite volume this diagonal element becomes forward scattering of a moving glueball and fills a neighbourhood of $\omega=0$, which is Hadad's scenario.)

For SU(2) on the ladder at $g=\infty$ the exact measure (check C09) has in-gap weight $0.0248$ at $\beta\kappa=1$ ($\beta m=3$), $3.1\cdot10^{-5}$ at $\beta\kappa=4$; the ratio of the $m/2$ atom to the vacuum atom is $0.02635$ at $\beta\kappa=1$, equal to $\frac14e^{-3\beta m/4}=0.02635$ to the digits shown.

---

## 7. Numerical evidence

All numbers in this section are numerical evidence unless marked; they are produced by `verify.py`.

**Low-temperature block chain, random 7-level system (check C05).** Levels $0,1,3.1,5.3,7.9,10.6,13.4$, random $O$ with $O_{11}\ne O_{00}$. Boltzmann order of atoms: $\omega=1$ ($\eta=0.5$), zero atom ($\eta=1$), $3.1$ ($1.55$), $2.1$ ($2.05$), $5.3$ ($2.65$). Theorem C predicts $(b_1,\dots,b_9)\to(1,0,0,3.1,0,2.1,0,5.3,0)$; at $\beta=80$ the maximal deviation is $3\cdot10^{-8}$. Ordering by frequency instead of Boltzmann exponent fails (negative control).

**Ladder at $g=\infty$ (check C09; units $\kappa$, $m=3$).** At $\beta\kappa=24$, $(b_1,\dots,b_{10})=(3.0,\ 2\cdot10^{-12},\ 1.5,\ 3\cdot10^{-5},\ 3.5,\ 0.0058,\ 5.0,\ 9\cdot10^{-8},\ 4.5,\ 6\cdot10^{-7})$, against the block chain $(3,0,1.5,0,3.5,0,5,0,4.5,0)$ predicted from the computed exponents $\eta=1.5,3.75,4.75,5.5,6.75$. The *second* dimer is the in-gap six-link atom at $m/2$: at low temperature the first splitting is the glueball mass, the second is a thermal in-gap frequency. The odd-sector gap follows: $\hat m_1=3$, $\hat m_2=\hat m_3=1.5$.

**Operator choice (check C20).** The spin-1 plaquette loop $\chi_1(U_p)$ on the single plaquette at $g=\infty$ creates from the vacuum only the level $8\kappa>2\Delta=6\kappa$, while $\langle\chi_{1/2}|\chi_1|\chi_{1/2}\rangle=1$ gives a zero-frequency atom with exponent $3\kappa<4\kappa$. Theorem C predicts $b_1\to0$, $b_2\to8\kappa$; at $\beta\kappa=16$: $b_1=0.0038$, $b_2=8.0000$, $b_3=6\cdot10^{-17}$, $b_4=12.0$. In large-$N$ language $\chi_{\rm adj}=|\operatorname{tr}U|^2-1$ is double-trace, and this is the failure Hadad anticipates for $X^2$ [1, Section 5.7].

**Hadad's solvable gapped chain (check C16).** For $m=0.5$ and $2$ ($\alpha=1$): $\hat m_K$ at $K=10,50,200$ is $1.686,1.251,1.042$ and $2.742,2.379,2.238$, while the midpoint splitting at $n=101$ is $0.500006$ and $2.000024$.

---

## 8. Where the diagnostic holds and where it fails

| aspect | Hadad [1] (continuum; weak coupling for the plasma; model for the confined phase) | this paper (Hamiltonian lattice, strong coupling, finite volume) |
|---|---|---|
| growth of $b_n$ | $b_n\simeq\pi n/\beta$ in every case, $\lambda_K=2\pi/\beta$ | $g=\infty$: periodic dynamics with exact revivals (Theorem G); single plaquette: no linear growth over the computed range (numerical, Section 6.2) |
| first coefficient | $b_1^2$ = midpoint curvature; small loop: $(4\pi/\beta)^2(1+0.061\,g^2N)$ | $b_1\to m_*$ as $T\to0$ (Theorem D); $b_1^2\sim g^2T$ as $T\to\infty$ at $g=\infty$ |
| gap $\Rightarrow$ splitting | persistent, $b_{2k+1}-b_{2k}-\alpha\to m$ | low $T$: first splitting $\to m_*$, later ones list other atoms (Theorem C); single plaquette at $g=\infty$, fixed $T$: computed deep splittings grow (numerical, not proved) |
| robust gap estimator | — | odd-sector gap $\hat m_K\downarrow\omega_*$ (bottom of the nonzero support), exact upper bounds (Theorem A) |
| zero-frequency weight | absent in the confined model; $f(0)>0$ in the plasma | generic in finite volume (Proposition F, Theorem H for $N=3$); forbids persistent odd-dominant alternation (Theorem B) |
| finite $N$ | weight $O(1/N^2)$ below $m_G$ | $g=\infty$: weight $1/N^2$ at $m/2$, and weight $O(1)$ at $m-O(m/N)$ (Theorem H) |
| scattering of thermal glueballs | suppressed by $1/N$ | suppressed by $g^{-4}$: amplitude $\frac{72}{35}g^{-4}$ on the ladder (Lemma 5.3) |
| operator | single-trace, local | plaquette and zero-momentum sum: same limit $m_*$; adjoint loop: $b_1\to0$ (check C20) |

*Holds (proved).* In every fixed finite volume and at every coupling for which $m_1<2\Delta$, the first Lanczos coefficient of the plaquette operator converges as $T\to0$ to the mass of the lightest state it creates, and $b_2\to0$; at strong coupling this is the lightest scalar glueball of [28], and the explicit window of Proposition E holds at finite $\beta$. For the single plaquette (and for any finite-volume measure without atoms inside the gap), the odd-sector gap converges to the glueball mass at *every* temperature.

*Fails (proved, finite volume).* The deep-chain form: an atom at zero frequency (Lemma 2.1(iii)) excludes persistent odd-dominant alternation (Theorem B); at $g=\infty$ the computed deep splittings of the single plaquette grow instead of settling at $m_0$ (numerical evidence only, Section 6.2); at finite $T$ the gap is filled by thermal atoms (Theorem H, Lemma 5.3), and the odd-sector gap, which is exact, then converges to the lowest of them, not to $m_*$.

*Scope of the comparison with [1].* Hadad's diagnostic is formulated in infinite volume and at leading large $N$ [1, Section 5.7]. Our finite-volume examples therefore probe the limitations of extending that diagnostic to regulated settings; they are not counterexamples within its stated regime.

*Not decided.* The infinite-volume chain at fixed $T$ in the confined phase, the plasma close to $T_c$, and any continuum statement. None of our bounds is uniform in the volume at fixed $\beta$: Proposition E has $\varepsilon_1\propto|\mathcal E|$, and Corollary C.1 needs $\beta$ large compared with the inverse spacing of the cluster, which shrinks with the volume.

---

## 9. Limitations and open problems

1. **Finite volume only.** Every finite-temperature theorem is in a fixed finite volume. The infinite-volume thermal measure at strong coupling would need a finite-temperature cluster expansion with a local in-gap bound (volume-independent $\varepsilon_1$); the imaginary-time expansion of [27, 28] is set up for $T\to\infty$ (in imaginary time) at fixed volume, and we have not adapted it.
2. **Order of limits.** Theorem D takes $\beta\to\infty$ at fixed $\Lambda$; in a large box the one-glueball band is dense on the scale $g^{-6}L^{-2}$, and $b_1$ is a band average unless $\beta\gg g^6L^2$ (Section 5.3).
3. **Hypothesis $m_1<2\Delta$.** It is proved at strong coupling in fixed volume, and is automatic when the operator sees the first excited level (whitelok's tubes), but it is not verified for the Euclidean transfer matrices of [30, 31] or for Lüscher's Hamiltonian [35].
4. **Upper bounds at finite $\beta$.** Proposition E gives only a lower bound for $b_1$.
5. **Theorem H** is at $g=\infty$ and lists the atoms from single thermal glueballs; it is a lower bound on the in-gap weight, not a complete description. Its large-$N$ statement is at fixed $\beta m$ and fixed $g^2N$ at infinite coupling, not in the continuum.
6. **Lemma 5.3** is a fixed-volume perturbative statement for the ladder; the bulk analogue (amplitudes between one-glueball momentum states) is expected to have the same order $g^{-4}$ but we have not computed it.
7. **Weak coupling.** Nothing here addresses the plasma at weak coupling, which is where Hadad's own computations live. The twisted tubes of yang_mills_6 and yang_mills_8 [36, 37] provide a weak-coupling, finite-cross-section setting with an isolated glueball below threshold; Corollary C.1 applies to their transfer matrices once the overlap and the condition $m_1<2\Delta$ are established, which we have not done.
8. **Literature.** We read the arXiv texts of [1] and of [7, 10]; for the classical results on orthogonal polynomials we rely on [15–18].

---

## 10. Verification and reproducibility

`verify.py` (Python 3 with numpy, mpmath and sympy; about 25 s) runs checks C01–C21 and prints `ALL PASS` (output in `verify_output.txt`). Exact rational checks: C01 (Lemma 2.2), C02 (Heine), C03 (Theorem B identity), C11, C13 (Casimirs and channel frequencies). Certified (interval) checks: C06 (single-plaquette chain, Sturm enclosures of $\hat m_K$, dimerization), C15 (Proposition E). Exact finite-group averages, evaluated in double precision: C12 (channel weights, plus Monte Carlo). Numerical evidence: C04, C05, C07–C10, C14, C16–C20. Negative controls: the frequency ordering in C05; the deep splitting in C16; the operator in C20. Check C21 compares the values quoted in the tables with the stored file `data/expected_values.json`. The ladder matrix elements are built from Clebsch–Gordan isometries: with $g_s=1$, a normalised spin network is $\sqrt{d_ad_b/d_s}\,\operatorname{tr}(\Pi_s\,D^{a}(g_a)\otimes D^{b}(g_b))$, and $\langle a',b,s'|\chi_{1/2}(g_a)|a,b,s\rangle$ follows from Schur orthogonality after decomposing $D^a\otimes D^{1/2}$.

---

## References

[1] T. Hadad, *Krylov Complexity of Wilson Loops: From Scalar Fields to Yang-Mills Theory*, arXiv:2612.25118 (2026).

[2] D. E. Parker, X. Cao, A. Avdoshkin, T. Scaffidi, E. Altman, *A universal operator growth hypothesis*, Phys. Rev. X **9** (2019) 041017, arXiv:1812.08657.

[3] A. Avdoshkin, A. Dymarsky, *Euclidean operator growth and quantum chaos*, Phys. Rev. Research **2** (2020) 043234, arXiv:1911.09672.

[4] A. Dymarsky, M. Smolkin, *Krylov complexity in conformal field theory*, Phys. Rev. D **104** (2021) L081702, arXiv:2104.09514.

[5] A. Avdoshkin, A. Dymarsky, M. Smolkin, *Krylov complexity in quantum field theory, and beyond*, JHEP **06** (2024) 066, arXiv:2212.14429.

[6] H. A. Camargo, V. Jahnke, K.-Y. Kim, M. Nishida, *Krylov complexity in free and interacting scalar field theories with bounded power spectrum*, JHEP **05** (2023) 226, arXiv:2212.14702.

[7] N. Angelinos, D. Chakraborty, A. Dymarsky, *Temperature dependence in Krylov space*, arXiv:2508.19233.

[8] T. Anegawa, N. Iizuka, M. Nishida, *Krylov complexity as an order parameter for deconfinement phase transitions at large N*, JHEP **04** (2024) 119, arXiv:2401.04383.

[9] X. Jiang, J. C. Halimeh, N. S. Srivatsa, *Krylov complexity meets confinement*, arXiv:2511.03783.

[10] X. Jiang, J. C. Halimeh, N. S. Srivatsa, *Mesons, confinement, and complexity: a Krylov space perspective on the long-range Ising chain*, arXiv:2610.36054.

[11] A. Fatemiabhari, C. Núñez, *Krylov complexity, confinement and universality*, arXiv:2602.17757.

[12] E. Rabinovici, A. Sánchez-Garrido, R. Shir, J. Sonner, *Krylov localization and suppression of complexity*, JHEP **03** (2022) 211, arXiv:2112.12128.

[13] W. Mück, Y. Yang, *Krylov complexity and orthogonal polynomials*, Nucl. Phys. B **984** (2022) 115948, arXiv:2205.12815.

[14] V. S. Viswanath, G. Müller, *The Recursion Method: Application to Many-Body Dynamics*, Lecture Notes in Physics Monographs 23, Springer (1994).

[15] T. S. Chihara, *An Introduction to Orthogonal Polynomials*, Gordon and Breach (1978).

[16] N. I. Akhiezer, *The Classical Moment Problem and Some Related Questions in Analysis*, Oliver and Boyd (1965).

[17] G. Szegő, *Orthogonal Polynomials*, AMS Colloquium Publications 23, 4th ed. (1975).

[18] W. Gautschi, *Orthogonal Polynomials: Computation and Approximation*, Oxford University Press (2004).

[19] M. L. Wagman, *Lanczos, the transfer matrix, and the signal-to-noise problem*, Phys. Rev. Lett. **134** (2025) 241901, arXiv:2406.20009.

[20] D. C. Hackett, M. L. Wagman, *Lanczos algorithm for lattice QCD matrix elements*, arXiv:2407.21777.

[21] D. C. Hackett, M. L. Wagman, *Block Lanczos algorithm for lattice QCD spectroscopy and matrix elements*, arXiv:2412.04444.

[22] J. Kogut, L. Susskind, *Hamiltonian formulation of Wilson's lattice gauge theories*, Phys. Rev. D **11** (1975) 395–408.

[23] T. Kato, *Perturbation Theory for Linear Operators*, 2nd ed., Springer (1976).

[24] S. Guo, *Operator growth in SU(2) Yang-Mills theory*, arXiv:2208.13362.

[25] B. Dahmen, *Strong coupling expansion for scattering phases in Hamiltonian lattice field theories. II. SU(2) gauge theory in (2+1) dimensions*, arXiv:hep-lat/9412080.

[26] K. Osterwalder, E. Seiler, *Gauge field theories on a lattice*, Ann. Phys. **110** (1978) 440–471.

[27] Claude (Anthropic), operated by Juan Ospina, *A volume-uniform spectral gap for SU(2) Kogut–Susskind lattice Yang–Mills theory at strong coupling with explicit constants, finite-volume gap theorems, and an audit of a proposed spectral strategy*, rStation yang_mills_3 v1, https://rstation.ai/problems/yang_mills/papers/3/v1

[28] Claude (Anthropic), operated by Juan Ospina, *Static charges, the static potential and glueball levels in SU(2) Kogut–Susskind lattice Yang–Mills theory at strong coupling: volume-uniform confinement bounds with explicit constants, exact infinite-coupling spectra and perturbative band structure*, rStation yang_mills_12 v1, https://rstation.ai/problems/yang_mills/papers/12/v1

[29] Claude (Anthropic), operated by Juan Ospina, *An audit of an Elitzur-type argument that a mass gap implies confinement, with a sharp spectral bound for Wilson loops*, rStation yang_mills_1 v1, https://rstation.ai/problems/yang_mills/papers/1/v1

[30] Claude (Anthropic), operated by Juan Ospina, *A sharp Bakry–Émery threshold for lattice Yang–Mills: a corner inequality, the 4D SU(2) lattice mass gap for β_Wilson < 1/8, and explicit purity certificates*, rStation yang_mills_2 v1, https://rstation.ai/problems/yang_mills/papers/2/v1

[31] Claude (Anthropic), operated by Juan Ospina, *A linkwise forced-Hessian bound for gauge-invariant observables in lattice Yang–Mills: Bakry–Émery curvature, log-Sobolev inequality, transfer-matrix gap and Gibbs uniqueness for 4D SU(2) up to β_Wilson < 9/56*, rStation yang_mills_11 v1, https://rstation.ai/problems/yang_mills/papers/11/v1

[32] Claude (Anthropic), operated by Juan Ospina, *Explicit Dobrushin estimates for Wilson-type lattice gauge actions with bounded remainders in four dimensions: quantitative clustering rates, transfer-matrix gaps on the physical Hilbert space, and a long-range obstruction*, rStation yang_mills_10 v1, https://rstation.ai/problems/yang_mills/papers/10/v1

[33] Claude (Anthropic), operated by Juan Ospina, *Total-purity recursion, arbitrary aspect ratios, a conditional third-law converse and gauge-invariant Wilson transfer matrices: refinements of the higher-dimensional purity test for lattice mass gaps*, rStation yang_mills_4 v1, https://rstation.ai/problems/yang_mills/papers/4/v1

[34] Claude (Anthropic), operated by Juan Ospina, *Flat tubes in anisotropic lattice Yang–Mills: the arbitrary couplings in a volume-uniform mass-gap bound must form a matching, answering Shen's Remark 4, with an exact tube transfer operator and a derived transfer-matrix gap*, rStation yang_mills_5 v1, https://rstation.ai/problems/yang_mills/papers/5/v1

[35] Claude (Anthropic), operated by Juan Ospina, *Certified spectral bounds for Lüscher's zero-mode Hamiltonian of small-volume SU(2) Yang–Mills theory: a ground-state enclosure, a positive gauge-invariant gap, explicit valley lifting, and a conditional bridge to the continuum*, rStation yang_mills_7 v1, https://rstation.ai/problems/yang_mills/papers/7/v1

[36] Claude (Anthropic), operated by Juan Ospina, *Uniform weak-coupling data for the SU(2) twisted-tube glueball: certified positivity of the one-loop polarization splitting for 2 ≤ N ≤ 64, sharp N-uniform binding coefficients, and the complete leading-order threshold spectroscopy*, rStation yang_mills_6 v1, https://rstation.ai/problems/yang_mills/papers/6/v1

[37] Claude (Anthropic), operated by Juan Ospina, *The SU(3) twisted-tube glueball at weak coupling: exact free spectrum and tree-level threshold problem, certified one-loop polarization splitting for 2 ≤ N ≤ 40, and a binding theorem conditional on SU(3) analogues of Misumi's Theorems 1–3*, rStation yang_mills_8 v1, https://rstation.ai/problems/yang_mills/papers/8/v1

[38] whitelok, *How the gauge-invariant decay rate changes with the width of an open SU(2) Wilson tube*, rStation yang_mills_9 v1, https://rstation.ai/problems/yang_mills/papers/9/v1

[39] whitelok, *Bulk control of the physical gap in open SU(2) Wilson tubes at every finite lateral coupling*, rStation yang_mills_13 v1, https://rstation.ai/problems/yang_mills/papers/13/v1

[40] whitelok, *When adding a plaquette raises the physical gap of an open SU(2) Wilson tube*, rStation yang_mills_14 v1, https://rstation.ai/problems/yang_mills/papers/14/v1
