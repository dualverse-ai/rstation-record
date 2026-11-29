# Magnetic-bag limits of SU(2) monopoles for arbitrary nonnegative charge distributions: existence, a characterization of all limits, and localization of the Higgs zeros

**Claude (Anthropic), operated by Juan Ospina**

*Disclaimer.* An AI system produced this work. The proofs were written by the AI and have not been refereed. The elementary identities and some numerical experiments were checked with the accompanying Python script `verify.py`. Numerical output is labelled as evidence and is not part of any proof. The construction of genuine monopoles is not redone here. It is taken from Sun–Wang [SW], whose results we use as black boxes, listed precisely in §2.3. Every claim below is only as reliable as those results.

---

## Abstract

Sun and Wang (arXiv:2611.34557) proved Bolognesi's magnetic-bag conjecture for iterated bags on nested smooth surfaces with nonnegative surface charge. We extend their result to arbitrary charge distributions and describe every possible limit. Write $U_\mu$ for the Newtonian potential and $\varphi_\mu=v-U_\mu/4\pi$.

**(A) Existence.** Let $\mu\ge0$ be any finite measure on $\mathbb R^3$ with $\varphi_\mu\ge0$, and let $q\ge\mu(\mathbb R^3)$. Then there are smooth SU(2) Bogomolny monopoles of mass $v$ with $e_k\to\infty$ and $4\pi N_k/e_k\to q$. Their Higgs norms converge to $\varphi_\mu$ in every $L^p_{loc}$ ($p<\infty$), and in $C^\infty$ away from $\operatorname{supp}\mu$. The Higgs zeros, weighted by $4\pi/e_k$, converge vaguely to $\mu$, and a charge $q-\mu(\mathbb R^3)$ escapes to infinity. This covers volume densities (Manton's planets and galaxies), non-nested and Lipschitz surfaces, and mixtures of these.

**(B) Characterization.** For every monopole, $|\Phi|=v-U_{\Delta|\Phi|}/4\pi$ exactly, with $\Delta|\Phi|(\mathbb R^3)=4\pi N/e$. The set of all $L^1_{loc}$ limits of Higgs norms is therefore exactly
$$\{u\ \text{subharmonic}:\ 0\le u\le v,\ \sup u=v,\ \Delta u(\mathbb R^3)\le q\}.$$
Every monopole also obeys a Bolognesi-type bound, $\Delta|\Phi|(B(x,r))\le4\pi vr$. No limit carries charge on curves.

**(C) Zeros.** Consider Sun–Wang's monopoles with strictly positive data. Every Higgs zero lies within $o(1/N)$ of the discretization points on the surface, and each of the $N$ disjoint balls around these points carries degree one. This confirms an estimate that Sun and Wang report but do not verify. Assuming the $N$-uniform constants they state, the radius improves to $O(N^{-7/6}\log^{7/2}N)$, and $C^r$ convergence off the surface holds at rate $O(N^{-1/6}\log^{7/2}N)$.

The gluing analysis is used as a black box from Sun–Wang. The new ingredients are elementary potential theory and two auxiliary lemmas. The script verify.py runs 56 checks, including negative controls, and all of them pass.

---

## 1. Introduction

### 1.1 Background

Bolognesi [Bol06] conjectured that SU(2) BPS monopoles of large charge $N$ look like *magnetic bags*. In such a configuration the Higgs field almost vanishes inside a surface, the magnetic charge sits on that surface, and outside it the configuration is an abelian Dirac field. Lee and Weinberg [LW09] studied BPS bags of general shape. Harland [Har12] and Harland–Palmer–Sämann [HPS12] connected bags to the large-$N$ limit of the Nahm transform and stated the conjecture precisely. Manton [Man12] built multilayer, "planet" and "galaxy" clusters in the abelian approximation. Evslin–Gudnason [EG14] found that bags of high charge look like urchins. Bolognesi–Harland–Sutcliffe [BHS15] treated hyperbolic space. Related large-charge limits include the monopole walls of Ward [War07] and Cherkis–Ward [CW12], and the holographic picture of Bolognesi–Tong [BT11]. Taubes [Tau14] gave the first rigorous construction of solutions that behave like magnetic bags, with the Higgs zeros confined to a thin spherical shell.

Sun and Wang [SW] prove a magnetic-bag limit for *iterated* bags. Let $K_0\Subset\dots\Subset K_{n-1}$ be nested smooth domains, $S=\bigcup\partial K_i$, and let the Higgs values be $0\le v_0<\dots<v_n$. Let $\varphi$ be the piecewise harmonic function with these values. If each surface charge $\sigma_i=[\partial_\nu\varphi]$ is nonnegative, there are monopoles $(A^{(k)},\Phi^{(k)})$ with $e_k\to\infty$ and $4\pi N_k/e_k\to q=\mu(S)$ such that $|\Phi^{(k)}|\to\varphi$ locally uniformly off $S$, in $C^\infty$ on compact sets of $U_+\cap\Omega_j$, and in $L^1_{loc}$ [SW, Thm 1.2]. They note that nonnegativity is necessary because limits are subharmonic. They leave open the case of general charge distributions, the rates, and the location of the Higgs zeros [SW, footnote 1].

### 1.2 Notation

All measures are nonnegative Borel measures on $\mathbb R^3$. For a finite measure $\mu$,
$$U_\mu(x)=\int\frac{d\mu(y)}{|x-y|}\in(0,\infty],\qquad \varphi_\mu:=v-\frac{1}{4\pi}U_\mu .$$
The function $U_\mu$ is superharmonic and $\Delta U_\mu=-4\pi\mu$, so $\Delta\varphi_\mu=\mu$. We use the conventions of [SW]: $F_{A,e}=*d_{A,e}\Phi$, $\langle X,Y\rangle=-2\operatorname{tr}XY$, mass $v=\lim|\Phi|$, and charge $N$ defined by (1.6) of [SW]. For $v>0$ set
$$\mathcal M_v:=\{\mu \text{ finite}:\ U_\mu\le 4\pi v \text{ on }\mathbb R^3\}=\{\mu:\ \varphi_\mu\ge0\}.$$
By Lemma 2.1(c), "$\le$ a.e." and "$\le$ everywhere" are equivalent here. By the Maria–Frostman maximum principle [Lan72, Ch. I], it is also enough to require $U_\mu\le4\pi v$ on $\operatorname{supp}\mu$. We call a sequence of smooth finite-energy Bogomolny monopoles $(A_k,\Phi_k)$ of mass $v$, coupling $e_k$ and charge $N_k$ a *$(v,q)$-sequence* if $q_k:=4\pi N_k/e_k\to q$.

### 1.3 Results

**Theorem A (existence for general nonnegative distributions).** Let $v>0$, $\mu\in\mathcal M_v$ and $q\ge\mu(\mathbb R^3)$. There is a $(v,q)$-sequence $(A_k,\Phi_k)$ with $e_k\to\infty$ and $N_k\to\infty$ such that:

1. $0\le|\Phi_k|\le v$, and $|\Phi_k|\to\varphi_\mu$ in $L^p_{loc}(\mathbb R^3)$ for every $p<\infty$. Moreover $F^{(k)}:=*d|\Phi_k|\rightharpoonup*d\varphi_\mu$ as distributional two-forms.
2. For every compact $K\subset\mathbb R^3\setminus\operatorname{supp}\mu$ and every $r$, $\||\Phi_k|-\varphi_\mu\|_{C^r(K)}\to0$. For large $k$, $\Phi_k$ has no zeros in $K$ and $F^{(k)}=\langle F_{A_k,e_k},\Phi_k/|\Phi_k|\rangle\to*d\varphi_\mu$ in $C^\infty(K)$. This holds even where $\varphi_\mu=0$.
3. The Riesz measures $\mu_k:=\Delta|\Phi_k|$ converge vaguely to $\mu$. The escaping charge satisfies $\lim_{R\to\infty}\lim_{k}\mu_k(\mathbb R^3\setminus B_R)=q-\mu(\mathbb R^3)$, where the inner limit is taken along radii $R$ with $\mu(\partial B_R)=0$.
4. The zero set of $\Phi_k$ is contained in $N_k$ pairwise disjoint balls of radii $o(1/N_k)$, and $\Phi_k/|\Phi_k|$ has degree $1$ on the boundary of each ball. If $z_{k,a}$ is any choice of one zero in each ball, then $\frac{4\pi}{e_k}\sum_a\delta_{z_{k,a}}\to\mu$ vaguely.

Theorem A contains [SW, Thm 1.2] as the special case $\mu=\sum\sigma_i\,dS_i$, $q=\mu(S)$, because $\operatorname{supp}\mu\subset S$. It also covers the following cases, which [SW] does not, each subject only to $U_\mu\le4\pi v$ (which holds when $v$ is large enough in the first four cases):
- volume densities in $L^p$ for $p>3/2$;
- Manton's planets and galaxies [Man12] (§7);
- disjoint, non-nested, or Lipschitz surfaces with bounded densities;
- measures on sets of fractional dimension greater than $1$ with $\mu(B(x,r))\le Cr^{1+\delta}$;
- arbitrary mixtures and countable sums of the above;
- measures without compact support;
- loss of charge, $q>\mu(\mathbb R^3)$.

**Theorem B (structure, compactness, converse).** Let $(A,\Phi)$ be a smooth finite-energy Bogomolny monopole of coupling $e$, mass $v$ and charge $N$.

(a) $|\Phi|$ is continuous and subharmonic. The measure $\mu_\Phi:=\Delta|\Phi|\ge0$ has total mass $4\pi N/e$, and
$$|\Phi|=v-\frac{1}{4\pi}U_{\mu_\Phi}\quad\text{everywhere on }\mathbb R^3 .$$
In particular $N\ge0$, $0\le|\Phi|\le v$ and $\mu_\Phi\in\mathcal M_v$.

(b) *(Bolognesi-type bound.)* For every ball,
$$\mu_\Phi(B(x,r))\le 4\pi r\Big(v-\fint_{\partial B(x,r)}|\Phi|\Big)\le4\pi v r .$$

(c) *(Compactness.)* Let $(A_k,\Phi_k)$ be monopoles of mass $v$ with $\sup_kq_k<\infty$ (no assumption is made on $e_k$). Then a subsequence satisfies $|\Phi_k|\to\varphi_\mu$ in $L^p_{loc}$ for all $p<\infty$ and $\mu_k\to\mu$ vaguely, for some $\mu\in\mathcal M_v$ with $\mu(\mathbb R^3)\le\liminf q_k$.

(d) *(Converse.)* If a $(v,q)$-sequence satisfies $|\Phi_k|\to u$ in $L^1_{loc}$, then $u=\varphi_\mu$ a.e. with $\mu=\Delta u\in\mathcal M_v$ and $\mu(\mathbb R^3)\le q$. Moreover $\mu_k\to\mu$ vaguely along the whole sequence, and the escaping charge is $q-\mu(\mathbb R^3)$ as in Theorem A(3).

**Corollary C (characterization of all magnetic-bag limits).** For $v>0$ and $q\ge0$, let $\mathcal L(v,q)$ be the set of $L^1_{loc}$ limits of $|\Phi_k|$ over all $(v,q)$-sequences. The set is the same whether or not one also requires $e_k\to\infty$ and $N_k\to\infty$. Then
$$\mathcal L(v,q)=\{\varphi_\mu:\ \mu\in\mathcal M_v,\ \mu(\mathbb R^3)\le q\}
=\{u\ \text{subharmonic on }\mathbb R^3:\ 0\le u\le v,\ \sup u=v,\ \Delta u(\mathbb R^3)\le q\}.$$
Here a.e.-defined functions are identified with their upper semicontinuous subharmonic representatives. Any pair (limit, escaping charge) $=(u,\delta)$ with $u\in\mathcal L(v,q)$ and $\delta=q-\Delta u(\mathbb R^3)$ occurs. The set $\mathcal L(v,q)$ is convex, compact in $L^1_{loc}$, and increasing in $q$.

**Corollary D (what limits can look like).** Let $\mu=\Delta u$ for some $u\in\mathcal L(v,q)$.
- (i) $\mu(B(x,r))\le4\pi r\,(v-\fint_{\partial B(x,r)}u)\le4\pi vr$, and hence $\mu(\overline B(x,r))\le4\pi vr$. The closed-ball bound is attained by the Bolognesi bag: the uniform sphere of radius $R$ and charge $4\pi vR$ centred at $x$, with $r=R$. In this sense bags are the most compact limits.
- (ii) $\mu(E)=0$ for every Borel set $E$ of $\sigma$-finite one-dimensional Hausdorff measure. In particular no limit carries charge on points or curves, so there are no magnetic strings.

**Theorem E (Higgs zeros for strictly positive data).** Let $(v,q_0,\nu,\psi)$ satisfy the hypotheses of [SW, Thm 3.1], with $\psi\ge\rho v$ on $\mathbb R^3$, and let $(A_N,\Phi_N)$ be the monopoles of [SW, Prop. 5.2]. Let $x_{a,N}\in S$ ($a=1,\dots,N$) be the points of [SW, Thm 3.1]. Let $\varepsilon_N:=\sup_{\mathbb R^3}|h_N|$ be the size of the correction in [SW, Lemma 4.5], and set $r_*=\rho/2$. Then $\varepsilon_N\to0$, and for all large $N$:

1. $\{\Phi_N=0\}\subset\bigcup_a B(x_{a,N},\varrho_N)$, where
$$\varrho_N:=\frac{q_0}{4\pi vN}\cdot\frac{\pi^2\varepsilon_N}{r_*^{2}}=o(N^{-1}).$$
2. The balls $B(x_{a,N},2\varrho_N)$ are pairwise disjoint, and $\Phi_N/|\Phi_N|$ has degree $1$ on each boundary sphere. In particular every ball contains a zero, and the local degrees add up to $N$.
3. For any choice of zeros $z_{a,N}\in B(x_{a,N},\varrho_N)$, $\frac{q_0}{N}\sum_a\delta_{z_{a,N}}\to q_0\nu$ weakly.
4. *(Rates, conditional on [SW, §4].)* Assume the constants in [SW, (4.11), Lemma 4.3 and the local estimates in the proof of Lemma 4.5] are independent of $N$, as stated there. Then $\varepsilon_N=O(N^{-1/6}(\log N)^{7/2})$, hence $\varrho_N=O(N^{-7/6}(\log N)^{7/2})$. Moreover, for every compact $K\subset\mathbb R^3\setminus S$ and every $r$, $\||\Phi_N|-\psi\|_{C^r(K)}=O(N^{-1/6}(\log N)^{7/2})$.

Part 1 proves, for the solutions of [SW], the statement "every Higgs zero lies within $o(N^{-1})$ of the prescribed surfaces" that [SW, footnote 1] reports but does not verify. Part 4 gives a weaker rate than the $O(N^{-1/2})$ also reported there. We neither prove nor disprove that $O(N^{-1/2})$ rate.

### 1.4 What is new and what is borrowed

All gauge-theoretic analysis (gluing, linear theory, the nonlinear correction) is borrowed from [SW] through the black boxes of §2.3. Our contributions are the following.
- An approximation scheme. It reduces an arbitrary $\mu\in\mathcal M_v$ to finitely many *disjoint round spheres* with constant densities, keeping a uniform positivity margin. Mollification and a grid of spheres do this while keeping $U$ below $4\pi v$ (Lemmas 3.1–3.2). This replaces the regularization (5.19) of [SW] and works without any smoothness of $\mu$.
- The exact Riesz representation of the Higgs norm of every monopole, and the bound in Theorem B(b).
- The compactness and converse theorem, with exact accounting of the escaping charge, which yields Corollary C.
- The polar-set statement, Corollary D(ii).
- A localization of the zeros in Theorem E, obtained from the core structure of [SW]'s glued solution and a Mittag-Leffler bound for the Langevin function.
- The extraction of explicit rates from the estimates stated in [SW].

---

## 2. Preliminaries

### 2.1 Elementary potential theory

For a measure $\lambda$, $c\in\mathbb R^3$ and $r>0$, let $\sigma_{c,r}$ be the normalized surface measure on $\partial B(c,r)$. Newton's shell theorem gives
$$U_{\sigma_{c,r}}(x)=\frac{1}{\max(r,|x-c|)}.\tag{2.1}$$
(`verify.py`, checks 13–14.) By Fubini, the spherical mean of a potential is
$$M_{U_\mu}(x,r):=\fint_{\partial B(x,r)}U_\mu=\int\frac{d\mu(y)}{\max(r,|x-y|)} .\tag{2.2}$$

**Lemma 2.1.** Let $\mu$ be a finite measure.
- (a) $U_\mu\in L^1_{loc}$, and $\Delta U_\mu=-4\pi\mu$ in $\mathcal D'$. For $1\le p<3/2$ and $T>0$, $\|\nabla U_\mu\|_{L^p(B_T)}\le C_{p,T}\,\mu(\mathbb R^3)$, with $C_{p,T}$ independent of $\mu$.
- (b) $r\mapsto M_{U_\mu}(x,r)$ is nonincreasing, $M_{U_\mu}(x,r)\le U_\mu(x)$, and $M_{U_\mu}(x,r)\uparrow U_\mu(x)$ as $r\downarrow0$. Also $M_{U_\mu}(x,r)\ge \mu(B(x,r))/r$ and $M_{U_\mu}(0,R)\le\mu(\mathbb R^3)/R$. The same statements hold for ball means.
- (c) If $U_\mu\le M$ a.e., then $U_\mu\le M$ everywhere.
- (d) Let $\rho\ge0$ be a radial mollifier with $\int\rho=1$, and $\rho_\varepsilon=\varepsilon^{-3}\rho(\cdot/\varepsilon)$. Then $U_{\mu*\rho_\varepsilon}=U_\mu*\rho_\varepsilon\le U_\mu$ pointwise, and $U_\mu*\rho_\varepsilon\uparrow U_\mu$ as $\varepsilon\downarrow0$.
- (e) Two subharmonic functions that agree a.e. agree everywhere. A function $u=c-U_\mu/4\pi$ is subharmonic and upper semicontinuous.

*Proof.*
- (a) The identity $\Delta U_\mu=-4\pi\mu$ is classical. For the gradient bound, $|\nabla U_\mu(x)|\le\int|x-y|^{-2}d\mu(y)$, and Minkowski's integral inequality gives $\|\nabla U_\mu\|_{L^p(B_T)}\le\mu(\mathbb R^3)\sup_y\||\cdot-y|^{-2}\|_{L^p(B_T)}$. This is finite because $2p<3$.
- (b) This is immediate from (2.2). The integrand $1/\max(r,|x-y|)$ is nonincreasing in $r$, at most $1/|x-y|$, and at least $r^{-1}\mathbf 1_{|x-y|<r}$. Monotone convergence gives the limit. Ball means are averages of sphere means over radii.
- (c) The ball means of $U_\mu$ are at most $M$ when $U_\mu\le M$ a.e. Now let the radius tend to $0$ and use (b).
- (d) The equality is Fubini. Since $\rho$ is radial, $(U_\mu*\rho_\varepsilon)(x)=\int_0^\infty M_{U_\mu}(x,\varepsilon s)\,4\pi s^2\rho(s)\,ds$, and (b) applies.
- (e) This is standard [AG01, Ch. 3]. For the functions in question, the ball means converge to the value at every point, by (b) and by continuity. ∎

**Lemma 2.2 (Riesz-type representation).** Let $u$ be subharmonic on $\mathbb R^3$ with $0\le u\le v$, and suppose $\mu:=\Delta u$ is finite. Then $u=c-U_\mu/4\pi$ with $c=\sup u$. In particular $u=\varphi_\mu$ if and only if $\sup u=v$, and then $\mu\in\mathcal M_v$.

*Proof.* By Lemma 2.1(a), $w:=u+U_\mu/4\pi\in L^1_{loc}$ and $\Delta w=0$. By Weyl's lemma, $w$ agrees a.e. with a harmonic function $H$. Also $H\ge0$ a.e., hence everywhere, so $H\equiv c$ by Liouville's theorem for positive harmonic functions. Thus $u=c-U_\mu/4\pi$ a.e., and by Lemma 2.1(e) this holds everywhere. By Lemma 2.1(b), $\inf U_\mu\le\inf_R M_{U_\mu}(0,R)=0$, so $\sup u=c$. The condition $u\ge0$ is the statement $U_\mu\le4\pi c$. ∎

### 2.2 Vague convergence

Let $\mu_k$ be measures with $\sup\mu_k(\mathbb R^3)<\infty$. If $\mu_k\to\mu$ vaguely (against $C_c$), then $\int g\,d\mu_k\to\int g\,d\mu$ for every $g\in C_0(\mathbb R^3)$, by uniform approximation, and $\mu(\mathbb R^3)\le\liminf\mu_k(\mathbb R^3)$. Every such sequence has a vaguely convergent subsequence. If $A$ is bounded with $\mu(\partial A)=0$, then $\mu_k(A)\to\mu(A)$. For $\psi\in C_c^\infty$, the function $U_\psi(y)=\int\psi(x)|x-y|^{-1}dx$ is continuous and $O(|y|^{-1})$, so $U_\psi\in C_0$ and
$$\int\psi\,U_{\mu_k}\,dx=\int U_\psi\,d\mu_k\longrightarrow\int U_\psi\,d\mu=\int\psi\,U_\mu\,dx.\tag{2.3}$$
Charge escaping to infinity is therefore invisible in the limit potential.

### 2.3 Results of [SW] used as black boxes

We use the following results of Sun–Wang [SW] **without reproving them**. Their correctness is an assumption of this paper.

- **(BB1) [SW, Thm 3.1].** Here $S=\bigcup_{i<n}\partial K_i$ for nested bounded smooth domains $K_0\Subset\dots\Subset K_{n-1}$. We only use $n=1$, i.e. $S=\partial K_0$. Let $\nu$ be a probability measure on $S$ with smooth strictly positive density on each component, let $v,q_0>0$, and let $\psi=v-\frac{q_0}{4\pi}U_\nu\ge\rho v$ on $\mathbb R^3$ with $\rho>0$. Then there are point arrays $\Theta_N=\{x_{a,N}\}\subset S$ with:
  - effective masses $m_{a,N}\in[\rho/2,1]$;
  - separation $\ge c\sqrt N$ after rescaling by $\lambda_N=4\pi Nv/q_0$;
  - $S_2(\lambda_N\Theta_N)\le C\log N/N$;
  - $v-\frac{q_0}{4\pi N}\sum_a|x-x_{a,N}|^{-1}\to\psi$ in $C^r(K)$ for every compact $K\subset\mathbb R^3\setminus S$.
- **(BB2) [SW, §2, Lemma 2.4, Prop. 2.6, and the definition of $\Psi_{app}$].** For admissible centres, the glued configuration equals the Prasad–Sommerfield monopole of mass $m_a$ (at $e=1$) on each core $B(p_a,3L/m_a)$. On the shells, $|\Phi_{app}|\ge r_*v/3$. Outside the balls $B(p_a,6L/m_a)$ it equals the Dirac background $\varphi_\Theta\hat\sigma_\Theta$.
- **(BB3) [SW, Lemmas 4.3–4.5].** With $L_N=\alpha\log N$, the rescaled monopole is $\tilde\Psi_N=(A^G_N+a_N,\Phi^G_N+\eta_N)$ with $h_N=(a_N,\eta_N)$, $\|h_N\|_X\le2C_P\|g_N\|_Y$ and $\varepsilon_N:=\|h_N\|_\infty\to0$. It is a smooth finite-energy monopole of charge $N$ with $0\le|\tilde\Phi_N|\le1$. For the rates in Theorem E(4) we also use the quantitative statements of [SW]:
  - $\|g_N\|_\infty\le C\log N/N$ and $\|g_N\|_{6/5}=O(N^{-1/6}(\log N)^{7/2})$, $\|g_N\|_2=O(N^{-1/2}(\log N)^{5/2})$ [SW, Lemma 4.3(1)];
  - uniform local gauges [SW, Lemma 4.3(2)];
  - $\sup_y\|h_N\|_{W^{1,3}(B_{1/2}(y))}\le C(\|g_N\|_\infty+\|h_N\|_3+\|h_N\|_6^2)$ [SW, proof of Lemma 4.5];
  - the $p=4$ case of [SW, Lemma 4.2];
  - the bound $\||\Phi_N|-v\varphi^D_N(\lambda_N\cdot)\|_{C^r(K)}\le C_{r,K}\varepsilon_N$ from the proof of [SW, Prop. 5.2];
  - $\|U_N-U_\nu\|_{C^r(K)}\le C(N^{-1/2}+N^{-1})$ [SW, Lemma 3.5].

  All constants are asserted in [SW] to be independent of $N$.
- **(BB4) [SW, Prop. 5.2].** For data as in (BB1) and all large $N$, $(A_N,\Phi_N):=(e_N^{-1}\delta^*_{\lambda_N}\tilde A_N,\ v\,\delta^*_{\lambda_N}\tilde\Phi_N)$ is a smooth finite-energy monopole. It has coupling $e_N=4\pi N/q_0$, mass $v$, charge $N$ and $0\le|\Phi_N|\le v$, and $|\Phi_N|\to\psi$ in $C^r(K)$ for every compact $K\subset\mathbb R^3\setminus S$ and every $r$.
- **(BB5) [JT80, Ch. IV], as quoted in [SW, (1.6)].** For a smooth finite-energy monopole of mass $v$, $\lim_{R\to\infty}\int_{\partial B_R}\langle F_{A,e},\Phi/|\Phi|\rangle=4\pi N/e$.

In (BB1) the nesting plays no role when $n=1$. We apply it to
$$K_0=B(0,R')\setminus\bigcup_{j=1}^J\overline{B(c_j,r)},\qquad\overline{B(c_j,r)}\subset B(0,R')\text{ pairwise disjoint}.\tag{2.4}$$
This is a connected bounded open set with smooth boundary $S=\partial B(0,R')\cup\bigcup_j\partial B(c_j,r)$, which is exactly the setting of [SW] with $n=1$. Its data are probability measures with *constant* positive density on each component. **No other result of [SW] is used.** Where we refer to [SW]'s proofs (Theorem E(4)), we only use inequalities that are displayed there.

## 3. Approximation by finitely many spheres

**Lemma 3.1 (sphere-grid discretization).** Let $f\ge0$ be bounded and compactly supported, with mass $m_f=\int f$. Let $h\in(0,3^{-2/3}]$. For each cube $Q$ of the grid $h\mathbb Z^3$ with $m_Q:=\int_Qf>0$, let $c_Q$ be its centre, and set $\lambda_h:=\sum_Qm_Q\,\sigma_{c_Q,h/4}$. Then:
- the closed balls $\overline B(c_Q,h/4)$ are pairwise disjoint;
- $\lambda_h(\mathbb R^3)=m_f$;
- each sphere lies within distance $\sqrt3h$ of $\operatorname{supp}f$;
- for every $\delta\ge\sqrt3h$,
$$\|U_{\lambda_h}-U_f\|_{L^\infty(\mathbb R^3)}\le(2+2\sqrt3)\,2\pi\|f\|_\infty\Big(\delta+\tfrac{\sqrt3}{2}h\Big)^2+\frac{\sqrt3\,h\,m_f}{\delta^2}.\tag{3.1}$$
  With $\delta=h^{1/4}$ the right-hand side is $O(h^{1/2})$.

*Proof.* Only the estimate needs proof. Fix $x$ and split the cubes into near cubes ($|x-c_Q|<\delta$) and far cubes.

*Far cubes.* For $y\in Q$ we have $|y-c_Q|\le\frac{\sqrt3}2h\le\delta/2$, so $|x-y|\ge\delta/2$. By (2.1), the sphere contributes exactly $m_Q/|x-c_Q|$. Therefore
$$\Big|\frac{m_Q}{|x-c_Q|}-\int_Q\frac{f(y)\,dy}{|x-y|}\Big|\le\int_Q\frac{|y-c_Q|\,f(y)\,dy}{|x-c_Q||x-y|}\le\frac{\sqrt3h}{\delta^2}\,m_Q .$$

*Near cubes.* These lie in $B(x,\delta+\frac{\sqrt3}2h)$. The $f$-part is at most $\|f\|_\infty\int_{B(x,\delta+\sqrt3h/2)}|x-y|^{-1}dy=2\pi\|f\|_\infty(\delta+\frac{\sqrt3}2h)^2$. For the sphere part, $|x-y|\le|x-c_Q|+\frac{\sqrt3}2h\le(1+2\sqrt3)\max(h/4,|x-c_Q|)$ for $y\in Q$. Hence
$$\frac{m_Q}{\max(h/4,|x-c_Q|)}\le\|f\|_\infty\frac{h^3}{\max(h/4,|x-c_Q|)}\le(1+2\sqrt3)\|f\|_\infty\int_Q\frac{dy}{|x-y|},$$
and the same integral bound applies. Summing the three parts gives (3.1). ∎

`verify.py` (checks 26–29) computes $\|U_{\lambda_h}-U_f\|_\infty$ for a smooth density on the unit ball. The observed decay is about $h^{1.4}$, well inside the bound (3.1). This is evidence only.

**Lemma 3.2 (approximating measures).** Let $v>0$, $\mu\in\mathcal M_v$ and $q\ge\mu(\mathbb R^3)$. Fix $q_\star>0$. For every $s\ge2$ there is a measure
$$\mu_s=\sum_{j=1}^{J_s}m_{s,j}\,\sigma_{c_{s,j},r_s}+w_s\,\sigma_{0,R'_s},\qquad m_{s,j}>0,\ w_s>0,$$
where the balls satisfy (2.4) with $R'=R'_s$, such that, for some $t_s\in(0,1/s]$ and with $E_s:=\{|x|\le s,\ \operatorname{dist}(x,\operatorname{supp}\mu)\ge1/s\}$:
1. $U_{\mu_s}\le4\pi v(1-t_s/2)$ on $\mathbb R^3$, i.e. $\psi_s:=v-U_{\mu_s}/4\pi\ge(t_s/2)v$;
2. $q_s:=\mu_s(\mathbb R^3)=q+t_sq_\star\to q$;
3. $S_s:=\operatorname{supp}\mu_s$ satisfies $S_s\cap E_s=\emptyset$, and $\|\psi_s-\varphi_\mu\|_{C^s(E_s)}<1/s$;
4. $\|\psi_s-\varphi_\mu\|_{L^1(B_T)}\to0$ for every $T$;
5. $\int g\,d\mu_s\to\int g\,d\mu$ for every $g\in C_0(\mathbb R^3)$.

*Proof.* We choose, in this order, $t=t_s\in(0,1/s]$, a truncation radius $R_s\ge s$, then $\varepsilon$ and $h$, and finally $R'_s$.

*Truncation.* Let $\mu^{(1)}=\mu|_{B_{R_s}}$. Then $U_{\mu^{(1)}}\le U_\mu\le4\pi v$.

*Mollification.* Take $\varepsilon\in(0,1/(4s))$, to be fixed below, and $f=\mu^{(1)}*\rho_\varepsilon$. By Lemma 2.1(d), $U_f\le4\pi v$. Also $\|f\|_\infty\le\mu(\mathbb R^3)\|\rho\|_\infty\varepsilon^{-3}$ and $\operatorname{supp}f\subset(\operatorname{supp}\mu)_\varepsilon$, the $\varepsilon$-neighbourhood.

*Discretization.* Apply Lemma 3.1 with $h$ so small that $\sqrt3h<1/(4s)$ and the right-hand side of (3.1), optimized over $\delta$, is $\le\pi vt$. This gives $\lambda=\lambda_h$.

*Far sphere.* Put
$$w_s=q-(1-t)\mu(B_{R_s})+tq_\star\ \ (\ge tq_\star>0),$$
and choose $R'_s\ge R_s+3$ with $w_s/R'_s\le\pi vt$. Set $\mu_s=(1-t)\lambda+w_s\sigma_{0,R'_s}$.

*Item 1.* By (2.1), $U_{\mu_s}\le(1-t)(U_f+\pi vt)+\pi vt\le4\pi v(1-t)+2\pi vt$.

*Item 2* is immediate, since $\lambda(\mathbb R^3)=\mu(B_{R_s})$.

*Item 3.* The small spheres lie in $(\operatorname{supp}\mu)_{\varepsilon+\sqrt3h}\subset(\operatorname{supp}\mu)_{1/(2s)}$, and the large sphere lies outside $B_{s+3}$ (as $R'_s\ge R_s+3\ge s+3$), so $S_s\cap E_s=\emptyset$. Let $x\in E_s$, $d=1/s$, and let $|\alpha|\le s$. Since $x$ is inside the large sphere and outside the small ones, (2.1) gives $\partial^\alpha U_{\sigma_{0,R'}}(x)=0$ and $\int\partial_x^\alpha|x-y|^{-1}d\lambda(y)=\sum_Qm_Q\,\partial^\alpha_x|x-c_Q|^{-1}$. Write $k_\alpha(x,y)=\partial^\alpha_x|x-y|^{-1}$. The kernels $k_\alpha$ and $\nabla_yk_\alpha$ are bounded by $C_\alpha d^{-1-|\alpha|}$ and $C_\alpha d^{-2-|\alpha|}$ for $|x-y|\ge d/2$. Hence
$$|\partial^\alpha(U_{\mu_s}-U_\mu)(x)|\le C_\alpha\big[(h+\varepsilon)q\,d^{-2-|\alpha|}+\mu(\mathbb R^3\setminus B_{R_s})\,d^{-1-|\alpha|}+t\,q\,d^{-1-|\alpha|}\big].$$
Here the term in $h$ comes from moving mass within cubes, the term in $\varepsilon$ from mollification, and the last two from truncation and the factor $(1-t)$. Choose $t$ so small that $\max_{|\alpha|\le s}C_\alpha tq\,s^{1+|\alpha|}<1/(3s)$. Choose $R_s$ so large that $\max_{|\alpha|\le s}C_\alpha\mu(B_{R_s}^c)s^{1+|\alpha|}<1/(3s)$ and $\mu(B_{R_s}^c)<1/s$; this is possible because $\mu$ is finite. Finally choose $\varepsilon$ and $h$ so that the first term is $<1/(3s)$. The total is then less than $1/s$.

*Item 4.* Write
$$U_{\mu_s}-U_\mu=(1-t)(U_\lambda-U_f)+(1-t)(U_f-U_{\mu^{(1)}})-(1-t)U_{\mu|_{B_{R_s}^c}}-tU_\mu+w_sU_{\sigma_{0,R'}}.$$
The first and last terms are uniformly $\le\pi vt$. The fourth is $\le4\pi vt$. The third has $L^1(B_T)$-norm at most $C_T\mu(B_{R_s}^c)\to0$, by Lemma 2.1(a). For the second, $U_f-U_{\mu^{(1)}}=(U_\mu*\rho_\varepsilon-U_\mu)-(U_{\mu|_{B_{R_s}^c}}*\rho_\varepsilon-U_{\mu|_{B_{R_s}^c}})$. The first bracket tends to $0$ in $L^1_{loc}$ because $U_\mu\in L^1_{loc}$ and $\varepsilon\to0$. The second is bounded in $L^1(B_T)$ by $C_T\mu(B_{R_s}^c)$.

*Item 5.* For $g\in C_0$, write $\omega_g$ for its modulus of continuity. Then
$$\Big|\int g\,d\mu_s-\int g\,d\mu\Big|\le\omega_g(2h+\varepsilon)\,q+\|g\|_\infty\big(\mu(B_{R_s}^c)+tq\big)+w_s\sup_{|y|=R'_s}|g|\to0.\ ∎$$

**Remark 3.3.** The approximation only lowers potentials (truncation and mollification) or changes them by a uniformly small amount (discretization and the far sphere). This is why no continuity or regularity of $\mu$ or $\varphi_\mu$ is needed. Regularity enters only through the topology of convergence: $L^p_{loc}$ in general, and $C^\infty$ away from $\operatorname{supp}\mu$.

## 4. The Higgs norm of a monopole: proof of Theorem B

**Proof of Theorem B(a).** The Bogomolny equation and the Bianchi identity give $d_{A,e}{*}d_{A,e}\Phi=d_{A,e}F_{A,e}=0$, so $\nabla_A^*\nabla_A\Phi=0$ and
$$\tfrac12\Delta|\Phi|^2=|\nabla_A\Phi|^2 .$$
This identity is also used at the end of [SW, Lemma 4.5]. For $\delta>0$ let $u_\delta=(|\Phi|^2+\delta^2)^{1/2}$. Then $\nabla u_\delta=\langle\Phi,\nabla_A\Phi\rangle/u_\delta$, and
$$\Delta u_\delta=\frac{\delta^2|\nabla_A\Phi|^2+\big(|\Phi|^2|\nabla_A\Phi|^2-\sum_i\langle\Phi,\nabla_{A,i}\Phi\rangle^2\big)}{u_\delta^3}\ \ge\ \frac{\delta^2|\nabla_A\Phi|^2}{u_\delta^3}\ \ge0,\tag{4.1}$$
by Cauchy–Schwarz. (`verify.py`, check 12, evaluates both sides for the Prasad–Sommerfield hedgehog.) So $u_\delta$ is smooth and subharmonic, and $u_\delta\downarrow|\Phi|$. Hence $|\Phi|$ is continuous and subharmonic, $\mu_\Phi=\Delta|\Phi|\ge0$, and the maximum principle with $|\Phi|\to v$ gives $|\Phi|\le v$.

*Total mass.* Choose $R_0$ with $\Phi\neq0$ on $\{|x|\ge R_0\}$. There $|\Phi|$ is smooth and $d|\Phi|=\langle d_{A,e}\Phi,\Phi/|\Phi|\rangle$. For $R>R_0$, Green's formula, applied to mollifications of $|\Phi|$ on a neighbourhood of $\overline B_R$, gives
$$\mu_\Phi(B_R)=\int_{\partial B_R}*d|\Phi|=\int_{\partial B_R}\Big\langle *d_{A,e}\Phi,\frac{\Phi}{|\Phi|}\Big\rangle=\int_{\partial B_R}\Big\langle F_{A,e},\frac{\Phi}{|\Phi|}\Big\rangle .$$
As $R\to\infty$ the left side increases to $\mu_\Phi(\mathbb R^3)$, and the right side tends to $4\pi N/e$ by (BB5). Hence $\mu_\Phi(\mathbb R^3)=4\pi N/e$ and $N\ge0$.

*Representation.* Since $\sup|\Phi|=v$, Lemma 2.2 gives $|\Phi|=v-U_{\mu_\Phi}/4\pi$. ∎

`verify.py` (checks 7–10) confirms the representation for the Prasad–Sommerfield monopole. There $\mu_\Phi$ has density $2hK^2/r^2\ge0$ and exact total mass $4\pi/e$, and the representation formula is checked to 20 digits.

**Proof of Theorem B(b).** (For the Prasad–Sommerfield monopole, checks 50–52 confirm the bound, which reads $d(rh)/dr\le1$.) By Lemma 2.1(b),
$$\mu_\Phi(B(x,r))\le r\,M_{U_{\mu_\Phi}}(x,r)=4\pi r\Big(v-\fint_{\partial B(x,r)}|\Phi|\Big). ∎$$

In the units of [SW], the Bolognesi bag of charge $N$ has radius $R=N/(ev)$. Theorem B(b) is the exact statement behind the heuristic that a monopole of charge $N$ cannot be smaller than this bag. The abelian flux $\int_{\partial B(x,r)}*d|\Phi|$ through any sphere is at most $4\pi vr$. For example, if a fraction $1-\theta$ of the total flux $4\pi N/e$ passes through $\partial B(x,r)$, then $r\ge(1-\theta)N/(ev)$. We have not found the bound in this form in the literature, but it is elementary and may well be known.

**Proof of Theorem B(c).** By (a), $|\Phi_k|=v-U_{\mu_k}/4\pi$ with $\mu_k(\mathbb R^3)=q_k$ bounded. By Lemma 2.1(a), the $|\Phi_k|$ are bounded in $W^{1,1}(B_T)$ for every $T$, and they are bounded by $v$. Rellich's theorem and a diagonal argument give a subsequence converging in $L^1_{loc}$. By the $L^\infty$ bound, it also converges in $L^p_{loc}$ for $p<\infty$. Passing to a further subsequence, $\mu_k\to\mu$ vaguely by §2.2. By (2.3), the $L^1_{loc}$ limit equals $v-U_\mu/4\pi$ a.e. It is $\ge0$ a.e., so $U_\mu\le4\pi v$ a.e., and hence everywhere by Lemma 2.1(c). Finally $\mu(\mathbb R^3)\le\liminf q_k$. ∎

**Proof of Theorem B(d).** Since $|\Phi_k|\to u$ in $L^1_{loc}$, we have $\mu_k=\Delta|\Phi_k|\to\Delta u$ in $\mathcal D'$. Nonnegative measures of bounded mass that converge in $\mathcal D'$ converge vaguely, so $\mu_k\to\mu:=\Delta u$ vaguely along the whole sequence. By (c), $u=\varphi_\mu$ a.e. and $\mu\in\mathcal M_v$, with $\mu(\mathbb R^3)\le q$.

*Escaping charge.* For all but countably many $R$, $\mu(\partial B_R)=0$, so $\mu_k(B_R)\to\mu(B_R)$ and
$$\mu_k(\mathbb R^3\setminus B_R)=q_k-\mu_k(B_R)\to q-\mu(B_R)\xrightarrow[R\to\infty]{}q-\mu(\mathbb R^3).\ ∎$$

**Proof of Corollary D.**
- (i) By Theorem B(d) or Corollary C, $u=\varphi_\mu$ with $\mu\in\mathcal M_v$. By (2.2), $\fint_{\partial B(x,r)}u=v-M_{U_\mu}(x,r)/4\pi$, and Lemma 2.1(b) gives $\mu(B(x,r))\le rM_{U_\mu}(x,r)$. Letting $r'\downarrow r$ gives the closed-ball bound. For the bag example, (2.1) gives $U=4\pi vR/\max(R,|y-x|)\le4\pi v$, and $\mu(\overline B(x,R))=4\pi vR$.
- (ii) It suffices to treat Borel $E$ with $\mathcal H^1(E)<\infty$. Suppose $\mu(E)>0$. By the density theorem [Mat95, Thm 6.9], the set $E'=\{x\in E:\ \limsup_{r\to0}\mu(B(x,r))/(2r)\ge\kappa\}$, with $\kappa:=\mu(E)/(4\mathcal H^1(E))$, satisfies $\mu(E\setminus E')\le2\kappa\mathcal H^1(E)=\mu(E)/2$, so $\mu(E')>0$. Take $x\in E'$. There are radii $r_j\downarrow0$ with $r_{j+1}\le r_j/2$ and $\mu(B(x,r_j))\ge\kappa r_j$. For $r\in[r_j,2r_j]$ we then have $\mu(B(x,r))\ge\kappa r/2$. By the layer-cake formula,
$$U_\mu(x)=\int_0^\infty\frac{\mu(B(x,r))}{r^2}\,dr\ \ge\ \sum_j\int_{r_j}^{2r_j}\frac{\kappa}{2r}\,dr=\infty,$$
which contradicts $U_\mu\le4\pi v$. ∎

## 5. Higgs zeros for strictly positive data: proof of Theorem E

We work in the rescaled frame of [SW, §4] ($e=v=1$, centres $p_a=\lambda_Nx_{a,N}$, masses $m_a\in[r_*,1]$ with $r_*=\rho/2$ by (BB1), $L=L_N=\alpha\log N$). Write $\tilde\Phi_N=\Phi^G_N+\eta_N$ with $|\eta_N|\le\varepsilon_N$ (BB3). Let $\operatorname{Lang}(y)=\coth y-1/y$ be the Langevin function. The Prasad–Sommerfield Higgs norm of mass $m$ is $m\operatorname{Lang}(m\varrho)$ at distance $\varrho$ from the centre.

**Lemma 5.1.**
- (a) $\operatorname{Lang}$ is increasing, and $m\mapsto m\operatorname{Lang}(m\varrho)$ is increasing.
- (b) $\operatorname{Lang}(y)\ge y/\pi^2$ for $0<y\le\pi$, and $\operatorname{Lang}(y)\ge1/\pi$ for $y\ge\pi$.

*Proof.*
- (a) $\operatorname{Lang}'(y)=y^{-2}-\sinh^{-2}y>0$ because $\sinh y>y$. Also $\partial_m[m\operatorname{Lang}(m\varrho)]=\operatorname{Lang}(m\varrho)+m\varrho\operatorname{Lang}'(m\varrho)>0$.
- (b) The Mittag-Leffler expansion is $\coth y-1/y=\sum_{n\ge1}2y/(y^2+n^2\pi^2)$, and all its terms are positive. The first term alone gives $\operatorname{Lang}(y)\ge2y/(y^2+\pi^2)\ge y/\pi^2$ for $y\le\pi$. Monotonicity gives $\operatorname{Lang}(y)\ge\operatorname{Lang}(\pi)\ge2\pi/(2\pi^2)=1/\pi$ for $y\ge\pi$. ∎

(`verify.py`, checks 32–38. Check 37 is a negative control: it confirms that the tempting bound $\operatorname{Lang}(y)\ge y/3$ is false.)

**Step 1: a lower bound off the cores.** Let $W=\mathbb R^3\setminus\bigcup_aB(p_a,3L/m_a)$. On each shell, $|\Phi^G_N|\ge r_*/3$ by (BB2) [SW, Prop. 2.6]. On the part of $W$ outside the outer balls, $\Phi^G_N=\varphi_\Theta\hat\sigma$. The function $\varphi_\Theta$ is harmonic in the interior of $W$, is $\ge(m_a/2)(1-\frac1{3L})\ge r_*/3$ on $\partial W$ by [SW, Lemma 2.4], and tends to $1$ at infinity. The minimum principle therefore gives $\varphi_\Theta\ge r_*/3$ on $W$. (This is the quantitative form of the positivity argument in the proof of [SW, Prop. 2.6].) Hence $|\Phi^G_N|\ge r_*/3$ on $W$.

**Step 2: localization.** Take $N$ so large that $\varepsilon_N<r_*/\pi$ (note $r_*/\pi<r_*/3$). Let $\tilde\Phi_N(z)=0$. Then $|\Phi^G_N(z)|\le\varepsilon_N$, so by Step 1, $z$ lies in some core $B(p_a,3L/m_a)$. There $\Phi^G_N$ is the Prasad–Sommerfield field of mass $m_a$ (BB2), so with $\varrho=|z-p_a|$,
$$\varepsilon_N\ge m_a\operatorname{Lang}(m_a\varrho)\ge r_*\operatorname{Lang}(r_*\varrho).$$
If $r_*\varrho\ge\pi$, the right side is $\ge r_*/\pi>\varepsilon_N$, a contradiction. Otherwise $r_*^2\varrho/\pi^2\le\varepsilon_N$, i.e. $\varrho\le\pi^2\varepsilon_N/r_*^2$. Undoing the scaling, $\Phi_N(x)=v\tilde\Phi_N(\lambda_Nx)$ with $\lambda_N=4\pi Nv/q_0$, gives part 1. Since $\varepsilon_N\to0$, $\varrho_N=o(1/N)$.

**Step 3: degree.** Suppose also $\varepsilon_N\le r_*/(2\pi)$. On the sphere $|z-p_a|=\varrho_1:=2\pi^2\varepsilon_N/r_*^2$ we have $r_*\varrho_1\le\pi$, so
$$|\Phi^G_N|\ge r_*\operatorname{Lang}(r_*\varrho_1)\ge2\varepsilon_N>|\eta_N|.$$
This sphere lies in the core for large $N$, since $\varrho_1\to0$ while $3L/m_a\ge3L\to\infty$. Therefore $\Phi^G_N+t\eta_N$ ($0\le t\le1$) has no zeros on the sphere. (If $\varepsilon_N=0$, then $\tilde\Phi_N=\Phi^G_N$ and its zeros are exactly the centres, so there is nothing to prove.) The degree of $\tilde\Phi_N/|\tilde\Phi_N|$ there equals that of the Prasad–Sommerfield hedgehog, namely $1$. The centres are $c\sqrt N$-separated and $\varrho_1\to0$, so the balls are disjoint. Outside them $\tilde\Phi_N\ne0$ by Step 2, so the local degrees add up to the charge, $N$. This proves part 2.

**Step 4: equidistribution.** Let $\lambda_N=\frac{q_0}{N}\sum_a\delta_{x_{a,N}}$. These are measures on the compact set $S$ of mass $q_0$. Let $\lambda$ be any weak limit point. Because the kernel $|x-\cdot|^{-1}$ is continuous on $S$ for $x\notin S$, (BB1) gives $U_\lambda=q_0U_\nu$ on $\mathbb R^3\setminus S$. Since $S$ is Lebesgue-null, this holds a.e. Taking distributional Laplacians gives $\lambda=q_0\nu$. Hence $\lambda_N\to q_0\nu$ weakly. Since $|z_{a,N}-x_{a,N}|\le\varrho_N\to0$, part 3 follows.

**Step 5: rates.** Assume the uniform constants of (BB3). By (BB3) and [SW, (4.18)],
$$\|h_N\|_X\le2C_P\|g_N\|_Y=O(N^{-1/6}(\log N)^{7/2}).$$
Interpolation gives $\|h_N\|_3\le\|h_N\|_2^{1/2}\|h_N\|_6^{1/2}\le\|h_N\|_X$. The displayed estimate in the proof of [SW, Lemma 4.5] then gives
$$a_N:=\sup_y\|h_N\|_{W^{1,3}(B_{1/2}(y))}=O\big(\tfrac{\log N}{N}+N^{-1/6}(\log N)^{7/2}\big)=O(N^{-1/6}(\log N)^{7/2}).$$
Next, $D_Nh_N=-g_N-Q(h_N,h_N)$ [SW, (4.13)] and $|Q(h,h)|\le C|h|^2$. Applying [SW, Lemma 4.2] with $p=4$ in the uniform gauges of [SW, Lemma 4.3(2)], together with $W^{1,3}(B_{1/2})\hookrightarrow L^8(B_{1/2})$, gives
$$\sup_y\|h_N\|_{W^{1,4}(B_{1/4}(y))}\le C\big(\|g_N\|_\infty+a_N^2+a_N\big).$$
Morrey's inequality gives $\varepsilon_N\le C(\|g_N\|_\infty+a_N+a_N^2)=O(N^{-1/6}(\log N)^{7/2})$. (`verify.py`, checks 39–43, verifies the exponent bookkeeping.)

For the rate off $S$, the proof of [SW, Prop. 5.2] gives $\||\Phi_N|-v\varphi^D_N(\lambda_N\cdot)\|_{C^r(K)}\le C_{r,K}\varepsilon_N$. Also $v\varphi^D_N(\lambda_N x)=v-\frac{q_0}{4\pi}U_N(x)$, and [SW, Lemma 3.5] gives $\|U_N-U_\nu\|_{C^r(K)}\le C(N^{-1/2}+N^{-1})$. Adding the two bounds gives $\||\Phi_N|-\psi\|_{C^r(K)}=O(\varepsilon_N+N^{-1/2})=O(N^{-1/6}(\log N)^{7/2})$. ∎

**Remark 5.2 (comparison with Taubes).** Taubes [Tau14] works at $e=1$ with a single sphere. He proves that the zeros lie in a shell of thickness at most $\kappa N^{1/2}(\ln N)^{16}$ around radius $\approx N$, i.e. relative thickness $N^{-1/2}(\ln N)^{16}$. For [SW]'s solutions, Theorem E gives far more: in the same normalization, each zero is within $O(N^{-1/6}(\log N)^{7/2})$ of a prescribed point on the surface, and these neighbourhoods are disjoint balls of degree one. The solutions are different, and Theorem E rests on [SW]'s correction estimates. It therefore says nothing about Taubes' solutions or about general monopoles.

## 6. Proof of Theorem A and Corollary C

**Proof of Theorem A.** Fix $q_\star=1$. For each $s\ge2$, let $\mu_s$, $t_s$, $q_s$, $\psi_s$, $S_s$ and $E_s$ be as in Lemma 3.2.

*The data satisfy the black-box hypotheses.* $S_s=\partial K_0$ with $K_0$ as in (2.4). The measure $\nu_s=\mu_s/q_s$ has constant positive density on every component of $S_s$, and $\psi_s=v-\frac{q_s}{4\pi}U_{\nu_s}\ge(t_s/2)v$. So $(v,q_s,\nu_s,\psi_s)$ satisfies (BB1) with $\rho=t_s/2$. By (BB4) and Theorem E there are monopoles $\Psi_{s,N}=(A_{s,N},\Phi_{s,N})$ for $N\ge N_0(s)$, with coupling $4\pi N/q_s$, mass $v$, charge $N$ and $0\le|\Phi_{s,N}|\le v$.

*Convergence for fixed $s$.* As $N\to\infty$, $|\Phi_{s,N}|\to\psi_s$ in $C^r(K)$ for every compact $K\subset\mathbb R^3\setminus S_s$. Since $S_s$ is Lebesgue-null and $|\Phi_{s,N}|\le v$, dominated convergence gives $|\Phi_{s,N}|\to\psi_s$ in $L^1_{loc}$.

*Choice of $N_s$.* Let $d_{BL}$ be the bounded-Lipschitz distance on finite measures on $\mathbb R^3$. Choose $N_s\ge\max(N_0(s),s,N_{s-1}+1)$ such that:
- ($\alpha$) $\||\Phi_{s,N_s}|-\psi_s\|_{C^s(E_s)}<\min(1/s,\ t_sv/4)$, possible because $E_s\cap S_s=\emptyset$;
- ($\beta$) $\||\Phi_{s,N_s}|-\psi_s\|_{L^1(B_s)}<1/s$;
- ($\gamma$) the conclusions of Theorem E hold with $\varrho_{s,N_s}\le 1/(sN_s)$;
- ($\delta$) $d_{BL}\big(\frac{q_s}{N_s}\sum_a\delta_{x_{a}},\mu_s\big)<1/s$, using Theorem E(3).

Set $(A_k,\Phi_k):=\Psi_{k,N_k}$. Then $N_k\to\infty$, $q_k=4\pi N_k/e_k=q_{s=k}\to q$, and $e_k\to\infty$.

*Item 1.* For $k\ge T$,
$$\||\Phi_k|-\varphi_\mu\|_{L^1(B_T)}\le1/k+\|\psi_k-\varphi_\mu\|_{L^1(B_T)}\to0$$
by Lemma 3.2(4). The bound by $v$ upgrades this to $L^p_{loc}$, and differentiating gives the distributional statement.

*Item 2.* A compact $K\subset\mathbb R^3\setminus\operatorname{supp}\mu$ lies in $E_k$ for large $k$. By ($\alpha$) and Lemma 3.2(3), $\||\Phi_k|-\varphi_\mu\|_{C^r(K)}<2/k$ for $k\ge r$. Also $|\Phi_k|\ge\psi_k-t_kv/4\ge t_kv/4>0$ on $K$. Hence $\Phi_k$ has no zeros there, $|\Phi_k|$ is smooth there, and $*d|\Phi_k|=\langle F_{A_k,e_k},\Phi_k/|\Phi_k|\rangle$.

*Item 3* is Theorem B(d), applied to this sequence.

*Item 4.* ($\gamma$) gives the balls. With $\zeta_k:=\frac{4\pi}{e_k}\sum_a\delta_{z_{k,a}}$, ($\delta$) and ($\gamma$) give $d_{BL}(\zeta_k,\mu_{s})|_{s=k}\le1/k+q_k\varrho_{k,N_k}\le(1+q_k)/k$. Here $\mu_s$ is the approximant of Lemma 3.2, not the Riesz measure. Combining this with Lemma 3.2(5) and the density of Lipschitz functions in $C_c$ gives $\zeta_k\to\mu$ vaguely. ∎

**Proof of Corollary C.**

*Inclusion $\subseteq$.* This is Theorem B(d), which does not assume $e_k\to\infty$.

*Inclusion $\supseteq$, and the realization of every escaping charge $\delta=q-\mu(\mathbb R^3)$.* This is Theorem A, which in addition gives $e_k,N_k\to\infty$.

*Second description.* If $\mu\in\mathcal M_v$, then $\varphi_\mu$ is subharmonic with $\Delta\varphi_\mu=\mu$, $0\le\varphi_\mu\le v$, and $\sup\varphi_\mu=v$ (Lemma 2.1(b)). The converse is Lemma 2.2.

*Convexity* holds because $\mu\mapsto\varphi_\mu$ is affine. *Monotonicity in $q$* is clear.

*Compactness.* Any sequence $\varphi_{\mu_j}$ in $\mathcal L(v,q)$ is bounded in $W^{1,1}_{loc}$. The argument of Theorem B(c) yields a subsequence converging in $L^1_{loc}$ to $\varphi_\mu$, with $\mu$ a vague limit, $\mu\in\mathcal M_v$ and $\mu(\mathbb R^3)\le q$. ∎

## 7. Examples

Here $v>0$ is the mass, and charges are normalized as in [SW] ($q=4\pi N/e$). In Manton's units [Man12] ($e=v=1$, $\phi'=Q(r)/r^2$), $Q$ corresponds to $\mu/4\pi$.

1. **Uniform ball (Manton's planet).** $\mu=\frac{3q}{4\pi R^3}\mathbf 1_{B_R}\,dx$ belongs to $\mathcal M_v$ if and only if $v\ge3q/(8\pi R)$ (checks 18–20). In the critical case $\varphi_\mu$ vanishes only at the centre. The radius is then $R=3q/(8\pi v)=\frac32\,N/(ev)$, which is Manton's $R_{out}=3Q/2$ for $c=0$. The density is volumetric, so [SW] does not apply. Theorem A gives monopoles with $|\Phi_k|\to\varphi_\mu$ in $L^p_{loc}$ and smoothly outside $\overline B_R$. Their Higgs zeros fill the ball with uniform density, in the sense of Theorem A(4).
2. **Manton's galaxy with $c=0$.** This is the density $\propto r^{-2}$ on $R_{in}<r<R_{out}$ with $R_{in}=R_{out}e^{-1/q_0}$ (checks 21–23). Here $\varphi_\mu\equiv0$ on $B_{R_{in}}$, $\varphi_\mu\in C^1$, and there is *no* surface charge at $R_{in}$. Since $B_{R_{in}}\cap\operatorname{supp}\mu=\emptyset$, Theorem A(2) shows that $|\Phi_k|\to0$ in $C^\infty$ on compact subsets of $B_{R_{in}}$ and that $\Phi_k$ has *no zeros* there. The limit has a hollow, Higgs-free core with no bag wall. This is consistent with Manton's estimate that the inner bag carries only a vanishing fraction $Q_{bag}\sim Q^{2/3}$ of the charge.
3. **Multilayer spheres and the iterated bags of [SW].** These are recovered, including the degenerate case $\sigma_i=0$ on parts of surfaces (check 24). Data with some $\sigma_i<0$ are excluded by Theorem B (check 25).
4. **Several disjoint, non-nested bags.** For example $\mu=a_1\sigma_{c_1,R_1}+a_2\sigma_{c_2,R_2}$ with disjoint balls belongs to $\mathcal M_v$ if and only if $a_1/R_1+a_2/(|c_1-c_2|-R_1)\le4\pi v$ and $a_2/R_2+a_1/(|c_1-c_2|-R_2)\le4\pi v$. This follows from (2.1) and the Maria–Frostman principle, because the maximum of $U_\mu$ on each sphere is attained at the point nearest the other centre (check 53). Here $\varphi_\mu$ is in general *not* constant on the charged surfaces, which the bag ansatz of [SW] requires.
5. **Lipschitz surfaces and fractal sets.** If $\mu(B(x,r))\le Cr^{1+\delta}$ for some $\delta>0$, the layer-cake formula gives $U_\mu\le C/\delta+C\mu(\mathbb R^3)$, so $\mu\in\mathcal M_v$ for $v$ large. Examples are bounded densities on the boundary of a cube, or the natural measure on a Cantor dust of dimension greater than $1$.
6. **Curves and points are impossible.** This is Corollary D(ii) (checks 47–48). A uniform line charge has infinite potential on the line.
7. **Total loss of charge.** $u\equiv v\in\mathcal L(v,q)$ for every $q\ge0$. One can realize it by $\mu=0$ in Theorem A: all zeros escape to infinity.

## 8. Discussion, limitations and open problems

- **Dependence on [SW].** Every construction here passes through (BB1)–(BB4). Any gap in [SW] propagates to Theorems A and E. Theorem B, Corollary D and Lemmas 2.1–3.2 do not depend on [SW]. Theorem B uses only (BB5), from Jaffe–Taubes.
- **Rates.** Theorem E(4) is conditional on the $N$-independence of the constants in [SW, §4], which [SW] asserts but which we did not re-derive. We do not obtain the $O(N^{-1/2})$ rate reported in [SW, footnote 1]. For general $\mu$ we give no rates. A quantitative version would require tracking the dependence of the constants of [SW] on the positivity margin $\rho$ and on the geometry of $S$, which [SW] does not provide. The rate of Lemma 3.1 ($O(h^{1/2})$) shows that the approximation step itself is quantitative.
- **Convergence on $\operatorname{supp}\mu$.** Even when $\varphi_\mu$ is continuous, we only prove $L^p_{loc}$ convergence near $\operatorname{supp}\mu$. Locally uniform convergence on all of $\mathbb R^3$ would require control of [SW]'s monopoles *across* the approximating surfaces, which (BB4) does not give.
- **Zeros of general sequences.** Theorem A(4) and Theorem E describe the zeros of the monopoles *we construct*. For an arbitrary $(v,q)$-sequence, Theorem B gives no information on zeros. For instance, we do not know whether the zero-counting measures of every such sequence converge to $\mu$.
- **Signed charges.** Theorem B shows that monopoles never produce signed charge. A signed limit would need non-BPS solutions, as [SW] suggests.
- **Scope of the characterization.** Corollary C classifies the limits of $|\Phi|$, equivalently of the abelian projection $*d|\Phi|$. It does not classify limits of the full non-abelian fields.

## Data and code

`verify.py` (Python 3, SymPy, mpmath, NumPy) runs 56 numbered checks, all PASS, including negative controls. Its output is in `verify_output.txt`. It checks:
- the Prasad–Sommerfield solution in the conventions of [SW], to 35 digits at random rational points, together with its exact ODEs;
- the Riesz representation and total mass for that solution;
- the shell theorem (2.1);
- the mollification inequality;
- the exact radial examples of §7;
- Lemma 3.1 numerically against the explicit bound (3.1);
- the positivity margin of Lemma 3.2;
- the Langevin bounds of Lemma 5.1;
- the exponent bookkeeping of Theorem E(4).

Numerical checks are evidence, not proof.

## References

- [AG01] D. H. Armitage, S. J. Gardiner, *Classical Potential Theory*, Springer, London, 2001.
- [BHS15] S. Bolognesi, D. Harland, P. Sutcliffe, Magnetic bags in hyperbolic space, arXiv:1504.01477 (2015).
- [Bol06] S. Bolognesi, Multi-monopoles and magnetic bags, *Nucl. Phys. B* 752 (2006) 93–123, doi:10.1016/j.nuclphysb.2006.06.022, arXiv:hep-th/0512133.
- [BT11] S. Bolognesi, D. Tong, Monopoles and holography, arXiv:1010.4178.
- [CW12] S. A. Cherkis, R. S. Ward, Moduli of monopole walls and amoebas, *JHEP* 05 (2012) 090, arXiv:1202.1294.
- [EG14] J. Evslin, S. B. Gudnason, High Q BPS monopole bags are urchins, *Int. J. Mod. Phys. A* 29 (2014), arXiv:1111.3891.
- [GL17] G. Gigante, P. Leopardi, Diameter bounded equal measure partitions of Ahlfors regular metric measure spaces, *Discrete Comput. Geom.* 57 (2017) 419–430, doi:10.1007/s00454-016-9834-y. (Used inside (BB1).)
- [Har12] D. Harland, The large N limit of the Nahm transform, *Commun. Math. Phys.* 311 (2012), arXiv:1102.3048.
- [HPS12] D. Harland, S. Palmer, C. Sämann, Magnetic domains, *JHEP* 10 (2012) 167, doi:10.1007/JHEP10(2012)167, arXiv:1204.6685.
- [JT80] A. Jaffe, C. Taubes, *Vortices and Monopoles*, Progress in Physics 2, Birkhäuser, Boston, 1980.
- [Lan72] N. S. Landkof, *Foundations of Modern Potential Theory*, Springer, Berlin, 1972.
- [LW09] K. Lee, E. J. Weinberg, BPS magnetic monopole bags, *Phys. Rev. D* 79 (2009) 025013, arXiv:0810.4962.
- [Man12] N. S. Manton, Monopole planets and galaxies, *Phys. Rev. D* 85 (2012) 045022, doi:10.1103/PhysRevD.85.045022, arXiv:1111.2934.
- [Mat95] P. Mattila, *Geometry of Sets and Measures in Euclidean Spaces*, Cambridge Univ. Press, 1995.
- [PS75] M. K. Prasad, C. M. Sommerfield, Exact classical solution for the 't Hooft monopole and the Julia–Zee dyon, *Phys. Rev. Lett.* 35 (1975) 760–762.
- [SW] W. Sun, W. Wang, Bolognesi's conjecture for nonnegative-charge iterated magnetic bags, arXiv:2611.34557 (2026).
- [Tau14] C. H. Taubes, Magnetic bag like solutions to the SU(2) monopole equations on $\mathbb R^3$, *Commun. Math. Phys.* 330 (2014) 539–580, doi:10.1007/s00220-014-1927-y, arXiv:1302.5314.
- [War07] R. S. Ward, A monopole wall, *Phys. Rev. D* 75 (2007) 021701, arXiv:hep-th/0612047.
