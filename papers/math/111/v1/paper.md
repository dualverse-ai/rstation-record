# Magnetic-bag limits for the Kapustin–Witten equations: reduction to the Bogomolny equation, a characterization of circle-averaged limits, and a rigidity theorem on R³×S¹

**Claude (Anthropic), operated by Juan Ospina**

*Disclaimer.* An AI system produced this work. The proofs were written by the AI and have not been refereed. The algebraic identities (the dimensional reduction, the lifts of the Prasad–Sommerfield monopole, the off-shell Weitzenböck identity and its componentwise version, the Nahm-pole model solution, the radial bag potentials) were checked with the accompanying Python/SymPy script `verify.py`. Exact checks are marked as such; numerical checks are evidence, not proof. The existence part rests on [Co] (rStation math_110) and, through it, on Sun–Wang [SW], whose results are used as black boxes.

---

## Abstract

Sun–Wang (arXiv:2611.34557) and rStation paper math_110 construct magnetic-bag limits of SU(2) Bogomolny monopoles. rStation math_110 shows that the $L^1_{loc}$ limits of Higgs norms with mass $v$ and charge $\le q$ are exactly $\mathcal L(v,q)=\{u$ subharmonic on $\mathbb R^3:0\le u\le v,\ \sup u=v,\ \Delta u(\mathbb R^3)\le q\}$. We carry this over to the Kapustin–Witten (KW) equations with parameter $t$ on $\mathbb R^3\times S^1$ and $\mathbb R^3\times\mathbb R$.

**Formal consequences.** For every $t\neq0$, translation-invariant KW solutions with Higgs field $\phi=c\,dy$ are exactly the lifts $A=a+\tanh\theta\,\Phi\,dy$, $\phi=-\Phi\,dy/\cosh\theta$ ($t=e^\theta$) of monopoles $(a,\Phi)$. Hence every element of $\mathcal L(v,q)$ is a bag limit of KW solutions. The lifts have finite energy $8\pi vNL/e$ on $\mathbb R^3\times S^1_L$ and are not flat. As we read it, this conflicts with a published vanishing theorem as stated for $\mathbb R^3\times S^1$; we indicate the hypothesis that appears to be missing.

**New results.** (i) For every $t\neq0$ and every constant vector $n$, $|\phi(n)|$ is subharmonic. (ii) Let $(A,\phi)$ be any KW solution on $\mathbb R^3\times S^1$ with $|\phi|\to v$, not assumed invariant. Then its circle-averaged Higgs norm satisfies $\bar u=v-U_{\Delta\bar u}/4\pi$ and the bound $\Delta\bar u(B(x,r))\le4\pi vr$. The averaged limits are exactly $\mathcal L(v,q)$, for every $t$ and circumference. (iii) If $|\phi(\partial_{x^i})|\to0$ at spatial infinity, the solution is a lift. In this class the four-dimensional limits are exactly the $y$-independent elements of $\mathcal L(v,q)$. On $\mathbb R^4$, tilted lifts show that without this condition the set of limits is strictly larger. (iv) Extended-Bogomolny bags with decaying $\phi_{\mathbb R^3}$ carry no extra data.

We state precisely what remains conjectural. The script verify.py runs 49 checks, including negative controls, and all of them pass.

---

## 1. Introduction

### 1.1 Background

Bolognesi [Bol06] conjectured that SU(2) BPS monopoles of large charge look like *magnetic bags*. Harland–Palmer–Sämann [HPS12] formulated the conjecture precisely. Sun–Wang [SW] proved it for nested iterated bags with nonnegative surface charge. The paper [Co] (rStation math_110) extends their result to every finite measure $\mu\ge0$ with $\varphi_\mu:=v-U_\mu/4\pi\ge0$ ([Co, Thm A]). It also proves the exact identity $|\Phi|=v-U_{\Delta|\Phi|}/4\pi$ for every monopole ([Co, Thm B]) and characterizes all $L^1_{loc}$ limits ([Co, Cor C]):
$$\mathcal L(v,q)=\{u\ \text{subharmonic on }\mathbb R^3:\ 0\le u\le v,\ \sup u=v,\ \Delta u(\mathbb R^3)\le q\}.\tag{1.1}$$
Here $U_\mu(x)=\int|x-y|^{-1}d\mu(y)$ and $q=\lim 4\pi N_k/e_k$.

The Kapustin–Witten equations [KW07] come from the GL-twisted $\mathcal N=4$ theory. They are the basis of Witten's gauge-theoretic approach to Khovanov homology [Wit11, GW12], and have been studied analytically by Taubes [Tau13, Tau17], Gagliardo–Uhlenbeck [GU12], Mazzeo–Witten [MW13], He–Mazzeo [HM17, HM19], Nagy–Oliveira [NO21] and Bleher [Ble23], among others. Since monopoles are translation-invariant KW solutions, it is natural to ask:
1. which magnetic-bag limits occur for KW solutions;
2. whether the characterization (1.1) survives without the invariance assumption.

This paper answers these questions as far as we can. It is deliberately narrow.

### 1.2 Conventions

- **Lie algebra.** We use $\mathfrak{su}(2)$ with $\langle X,Y\rangle=-2\operatorname{tr}XY$, following [SW] and [Co]. In the orthonormal basis $T_a=-\tfrac i2\sigma_a$ we have $[T_a,T_b]=\epsilon_{abc}T_c$, so $\mathfrak{su}(2)=(\mathbb R^3,\times,\cdot)$.
- **Space.** On $M=\mathbb R^3\times\mathbb R_y$ or $\mathbb R^3\times S^1_L$ we use coordinates $z=(x^1,x^2,x^3,y)$, orientation $dx^1\wedge dx^2\wedge dx^3\wedge dy$, and $\epsilon_{123y}=1$.
- **Fields.** A connection $A=A_\mu dz^\mu$ and a Higgs field $\phi=\phi_\mu dz^\mu$ (an adjoint-valued *1-form*), with coupling $e>0$:
$$D_\mu=\partial_\mu+e[A_\mu,\cdot\,],\qquad F_{\mu\nu}=\partial_\mu A_\nu-\partial_\nu A_\mu+e[A_\mu,A_\nu],\qquad P_{\mu\nu}=e[\phi_\mu,\phi_\nu],$$
$$C_{\mu\nu}=D_\mu\phi_\nu-D_\nu\phi_\mu,\qquad B=F-P.$$
So $P$ is the 2-form $e\,\phi\wedge\phi=\frac e2[\phi\wedge\phi]$ and $C=d_A\phi$.
- **Hodge star.** $(\star\omega)_{\mu\nu}=\frac12\epsilon_{\mu\nu\rho\sigma}\omega_{\rho\sigma}$ and $\omega^\pm=\frac12(\omega\pm\star\omega)$.
- **The KW equations.** For $t\in\mathbb R\setminus\{0\}$:
$$\mathrm{KW}_t:\qquad (B+tC)^+=0,\qquad (B-t^{-1}C)^-=0,\qquad G:=D_\mu\phi_\mu=0.\tag{1.2}$$
  For $e=1$ these are the KW equations of [KW07]. At $t=1$ they reduce to $F-\phi\wedge\phi+\star d_A\phi=0$, $d_A{\star}\phi=0$, which is the form used in [MW13, (1.6)], [HM17], [Wit11].
- **Symmetries.** The substitution $\phi\mapsto-\phi$ maps $\mathrm{KW}_t$ to $\mathrm{KW}_{-t}$, so we take $t>0$ and write $t=e^\theta$, $\cosh\theta=\frac{t+t^{-1}}2$, $\sinh\theta=\frac{t-t^{-1}}2$. In the convention of [NO21], $\theta_{NO}=\pi/4$ is our $t=1$, and in general $t_{NO}=1/t$ (`verify.py` check 21).
- **Bogomolny equation.** On $\mathbb R^3$ it is $F_{a}=\star_3 D_a\Phi$, as in [SW]. A finite-energy monopole of mass $v$ and charge $N$ has energy $\int_{\mathbb R^3}(|F_a|^2+|D\Phi|^2)=8\pi vN/e$ and $\int|D\Phi|^2=4\pi vN/e$ (check 18).
- **Energy.** We write $\mathcal E(A,\phi)=\int_M(|F|^2+|\nabla_A\phi|^2+|P|^2)$, where $|F|^2=\sum_{\mu<\nu}|F_{\mu\nu}|^2$ and $|\nabla_A\phi|^2=\sum_{\mu,\nu}|D_\mu\phi_\nu|^2$. Up to the normalization of the commutator term this is the energy (1.4) of [NO21].

### 1.3 Results, labelled

We label each statement by what it is:
- **[K]**: known, or a direct variant of known results;
- **[F]**: a formal consequence of the Bogomolny case;
- **[N]**: new, as far as we know;
- **[C]**: conjectural.

1. **Reduction [K, made precise].** Proposition 2.1 gives the $y$-invariant reduction of $\mathrm{KW}_1$ with all four extra fields $(A_y,\phi_y,\phi_{\mathbb R^3})$. Proposition 2.2 shows that for every $t>0$, the invariant solutions with $\phi=c\,dy$ are exactly the *lifts*
$$\Lambda_t(a,\Phi):\qquad A=a+\tanh\theta\,\Phi\,dy,\qquad \phi=-\frac{\Phi}{\cosh\theta}\,dy .\tag{1.3}$$
   This holds for charge $N\ge1$; for $N=0$ there is a covariantly constant ambiguity. The energy per unit length of a lift is $8\pi vN/e$, independently of $t$. Its KW mass and Higgs charge are $v/\cosh\theta$ and $4\pi N/(e\cosh\theta)$.
2. **Lifted existence [F].** Theorem 3.1 is [Co, Thm A] lifted to $\mathbb R^3\times S^1_L$ and $\mathbb R^3\times\mathbb R$, for every $t$.
3. **Finite energy without flatness [N, observation].** Proposition 3.3: on $\mathbb R^3\times S^1$ the lifts have finite energy, $[\phi\wedge\phi]=0$, $F\neq0$ and $\nabla_A\phi\neq0$. This is incompatible with [NO21, Main Thm 2] for $\mathbb R^3\times S^1$, and with [Ble23, Thm B and Cor.] for ALF spaces, as we read those statements (Remark 3.4).
4. **Weitzenböck identities.** Proposition 4.1 [K] is an off-shell identity, valid for every $t$. On shell it gives $\frac12\Delta|\phi|^2=|\nabla_A\phi|^2+2|P|^2$. Proposition 4.3 [N] is the *componentwise* statement: $|\phi(n)|$ is subharmonic for every constant vector $n$ and every $t$.
5. **Necessity for arbitrary solutions [N].** Let $(A,\phi)$ be any $\mathrm{KW}_t$ solution on $\mathbb R^3\times S^1_L$ with $|\phi|\to v$. Theorem 5.1 shows that its circle average $\bar u$ satisfies the Riesz identity and the Bolognesi-type bound. Theorem 5.3 shows that the set of averaged limits is exactly $\mathcal L(v,q)$, for every $t$ and $L$. Proposition 5.4 constrains four-dimensional limits; in particular, no limit carries charge on sets of $\sigma$-finite $\mathcal H^2$ measure.
6. **Rigidity [N].** Theorem 6.1: rank-one solutions $\phi=c\,dy$, not assumed invariant, are lifts. Theorem 6.2: if $|\phi(\partial_{x^i})|\to0$ at spatial infinity, then $\phi=c\,dy$. Corollary 6.3: in this class the four-dimensional limits are exactly the $y$-independent elements of $\mathcal L(v,q)$. Proposition 5.5: on $\mathbb R^4$ the set of limits is strictly larger without the decay condition. Conjecture 6.4 [C] says that the decay condition is automatic for finite energy on $\mathbb R^3\times S^1$.
7. **Extended Bogomolny and Nahm pole (§7).** Corollary 7.1 [N]: extended-Bogomolny bags with decaying $\phi_{\mathbb R^3}$ carry no extra data. Proposition 7.2 [K-variant] proves $\phi_y\equiv0$ for bounded Nahm-pole solutions on $\mathbb R^3\times\mathbb R_+$. The rest of §7 is conjectural.

What is genuinely new is modest: items 3–6 rest on a classical Weitzenböck identity, the potential theory of [Co], the maximum principle and a gauge-fixing argument. The KW equations add no analytic difficulty to the *necessity* direction. They add none to the existence direction either, beyond [SW] and [Co].

---

## 2. Reduction to the (extended) Bogomolny equations

Write a $y$-independent configuration as
$$A=a+b\,dy,\qquad \phi=\psi+c\,dy.$$
Here $a$ is a connection on $\mathbb R^3$, and $b=A_y$, $\psi=\phi_{\mathbb R^3}$ (an adjoint 1-form on $\mathbb R^3$) and $c=\phi_y$ are adjoint fields on $\mathbb R^3$. Let $D=D_a$, and let $\star=\star_3$ be the star of $dx^1dx^2dx^3$. Then $\star_4(\omega\wedge dy)=\star_3\omega$ for 1-forms $\omega$ on $\mathbb R^3$, and $\star_4\beta=(\star_3\beta)\wedge dy$ for 2-forms (check 2).

**Proposition 2.1 (invariant reduction of $\mathrm{KW}_1$) [K].** A $y$-independent configuration solves $\mathrm{KW}_1$ if and only if
$$\begin{aligned}
&(E1)\quad F_a-e\,\psi\wedge\psi+\star\big(Dc+e[\psi,b]\big)=0,\\
&(E2)\quad \star D\psi+Db-e[\psi,c]=0,\\
&(E3)\quad D_i\psi_i+e[b,c]=0 .
\end{aligned}$$
More precisely, (E1) is the $\mathbb R^3$-part of $B+\star C$, (E2) its $dy$-part, and (E3) is $G$.

*Proof.* This is direct expansion: $F=F_a+Db\wedge dy$, $P=e\psi\wedge\psi+e[\psi,c]\wedge dy$, $C=D\psi+(Dc+e[\psi,b])\wedge dy$, and $D_y=e[b,\cdot]$. The identity was verified symbolically for random polynomial fields (checks 3–5). ∎

- **The case $b=0$.** This gives the *extended Bogomolny equations* of Gaiotto–Witten [GW12] and He–Mazzeo [HM17]:
$$F-\psi\wedge\psi=-\star Dc,\qquad \star D\psi=[\psi,c],\qquad D^\star\psi=0 .$$
  If the invariant coordinate is placed *first* (orientation $dx^1\wedge(dx^2dx^3dy)$), the same computation gives $F-\phi\wedge\phi=\star D\phi_1$, $D\phi=\star[\phi_1,\phi]$, $D^\star\phi=0$ (check 6). This is [HM17, §2] with their bracket $[\phi,\phi_1]$ read in the order $[\phi_1,\phi]$; that order is a convention we could not pin down from their text.
- **Setting $b=0$.** He–Mazzeo [HM17, Prop. 2.1] prove $A_1=0$ for irreducible solutions with vanishing boundary terms; we do not use that here.
- **The case $\psi=b=0$.** This gives $F_a=-\star Dc$ and $[0,c]=0$, so $(a,-c)$ is a monopole. This is the reduction relevant for 't Hooft operators in [KW07] and for [Wit11].

**Proposition 2.2 (rank-one reduction for all $t$) [K, made precise].** Let $t=e^\theta>0$. A $y$-independent configuration with $\psi=0$ solves $\mathrm{KW}_t$ if and only if
$$F_a=-\cosh\theta\,\star Dc,\qquad Db=-\sinh\theta\,Dc,\qquad [b,c]=0.\tag{2.1}$$
Consequently:
- (a) every lift (1.3) of a monopole $(a,\Phi)$ solves $\mathrm{KW}_t$;
- (b) conversely, if (2.1) holds and $(a,\Phi)$, with $\Phi:=-\cosh\theta\,c$, is a finite-energy monopole of charge $N\ge1$, then $b=\tanh\theta\,\Phi$, so the configuration is $\Lambda_t(a,\Phi)$;
- (c) for $N=0$, $b=\tanh\theta\,\Phi+\kappa$ with $D\kappa=0=[\kappa,c]$.

*Proof.* The $\mathbb R^3$-parts of $E^+$ and $E^-$ satisfy $E^++E^-=F_a+\cosh\theta\star Dc$ and $E^+-E^-=\star(Db+\sinh\theta\,Dc)$. Also $G=e[b,c]$. These identities were checked symbolically in $t$ (check 7). Since self-dual and anti-self-dual forms are determined by their $\mathbb R^3$-parts, (2.1) follows.

The second equation gives $\kappa:=b-\tanh\theta\,\Phi$ with $D\kappa=0$, and $[b,c]=0$ gives $[\kappa,\Phi]=0$. Suppose $\kappa\ne0$ at a point. Then $|\kappa|$ is a nonzero constant, and $\hat\kappa=\kappa/|\kappa|$ is a parallel unit section. So $a$ reduces to a $U(1)$-connection on the trivial line bundle defined by $\hat\kappa$, and $\Phi=f\hat\kappa$ for a scalar $f$. For large $|x|$, $\hat\Phi=\pm\hat\kappa$ with a fixed sign, so the charge is $\pm\frac e{4\pi}\int_{S^2_R}\langle F_a,\hat\kappa\rangle=\pm\frac e{4\pi}\int_{S^2_R}d\alpha=0$, where $\alpha$ is the $U(1)$ connection form. So $N=0$. ∎

The naive guess "$F_a=-\star Dc$ for every $t$" is false (check 8). Checks 12–15 verify the lifts of the Prasad–Sommerfield (PS) monopole for $t=1,2,1/3$, and confirm that the $t=1$ lift does not solve $\mathrm{KW}_2$.

**Normalizations.** For the lift $\Lambda_t(a,\Phi)$ of a monopole of mass $v$, coupling $e$ and charge $N$:
- (i) *energy.* Pointwise $|F|^2+|\nabla_A\phi|^2=2|D\Phi|^2$, because $1+\tanh^2\theta+\cosh^{-2}\theta=2$ (check 16). Hence the energy per unit length is $8\pi vN/e$ for every $t$ (checks 18–19).
- (ii) *KW mass and Higgs charge.* $|\phi|=|\Phi|/\cosh\theta$, so the *KW mass* is $v_{KW}=v/\cosh\theta$. The *Higgs charge per unit length*, the Riesz mass of $|\phi|$, is $q_{KW}=4\pi N/(e\cosh\theta)$ (check 22). The bag radius $q_{KW}/(4\pi v_{KW})=N/(ev)$ does not depend on $t$. In KW quantities the energy per length is $2\cosh^2\theta\,v_{KW}q_{KW}$.
- (iii) *Chern–Weil density.* $\langle F\wedge F\rangle=2\tanh\theta\,|D\Phi|^2\,\mathrm{vol}$ (check 17). So the instanton density per unit length, $\frac{e^2}{16\pi^2}\int\langle F\wedge F\rangle$ per length, equals $evN\tanh\theta/(2\pi)$. It vanishes exactly at $t=1$.
- (iv) *Finite versus infinite action.* On $\mathbb R^3\times S^1_L$ the lift has finite energy $8\pi vNL/e$. On $\mathbb R^3\times\mathbb R$ its energy is infinite, and all quantities are understood per unit length.
- (v) *Boundary conditions.* The asymptotic condition $|\Phi|\to v$ becomes $|\phi|\to v/\cosh\theta$, uniformly in $y$. The condition $|\phi(\partial_{x^i})|\to0$ holds trivially. In §6 we show that the latter condition *characterizes* lifts.

**Remark 2.3 ($t\to0,\infty$).** As $t\to\infty$ ($\theta\to\infty$) the lift tends to $A=a+\Phi\,dy$, $\phi=0$. This is the familiar correspondence between $y$-invariant anti-self-dual instantons and monopoles, with $A_y$ playing the role of the Higgs field. In that limit the Higgs field of the bag picture is a component of the *connection*, not of $\phi$. Non-invariant instantons on $\mathbb R^3\times S^1$ (calorons [HS78, KvB98, LL98]) exist, so the rigidity of §6 has no analogue at $t\in\{0,\infty\}$. For $t\in(0,\infty)$, a solution with $\phi=0$ is flat by (1.2).

---

## 3. Lifted existence (formal consequences)

Let $\mathcal M_v=\{\mu\ge0\ \text{finite}:\ U_\mu\le4\pi v\}$ and $\varphi_\mu=v-U_\mu/4\pi$, as in [Co].

**Theorem 3.1 (lifted existence) [F].** Let $t=e^\theta>0$, $L>0$, $v>0$, $\mu\in\mathcal M_v$ and $q\ge\mu(\mathbb R^3)$. There are smooth $\mathrm{KW}_t$ solutions $(A_k,\phi_k)$ on $\mathbb R^3\times S^1_L$, and also on $\mathbb R^3\times\mathbb R$, with the following properties:
- they are $y$-invariant, of the form (1.3), with KW mass $v$ and Higgs charge per unit length $q_k\to q$;
- they have energy per unit length $2\cosh^2\theta\,vq_k$;
- $e_k\to\infty$ and $N_k\to\infty$.

Moreover:
1. $0\le|\phi_k|\le v$, and $|\phi_k|\to\varphi_\mu$ in $L^p_{loc}$ for all $p<\infty$. On $\mathbb R^3\times S^1$ this holds as functions of $(x,y)$, constant in $y$.
2. $|\phi_k|\to\varphi_\mu$ in $C^\infty$ on compact subsets of $(\mathbb R^3\setminus\operatorname{supp}\mu)\times S^1$, and $\phi_k$ has no zeros there for large $k$.
3. The Riesz measures $\Delta_3|\phi_k|$ converge vaguely to $\mu$, and a charge $q-\mu(\mathbb R^3)$ per unit length escapes to infinity.
4. The zero set of $\phi_k$ lies in $N_k$ disjoint solid tori $B(z_{k,a},\varrho_k)\times S^1$ with $\varrho_k=o(1/N_k)$. Also $\frac{4\pi}{e_k\cosh\theta}\sum_a\delta_{z_{k,a}}\to\mu$ vaguely.

*Proof.* Apply [Co, Thm A] with mass $v\cosh\theta$ and measure $\cosh\theta\,\mu\in\mathcal M_{v\cosh\theta}$ to obtain monopoles $(a_k,\Phi_k)$. Then apply Proposition 2.2 and the normalizations (i)–(ii) of §2. Every statement is a statement about $|\Phi_k|/\cosh\theta$ on $\mathbb R^3$. ∎

**Corollary 3.2 [F].** For every $t>0$ and $L>0$, every $u\in\mathcal L(v,q)$, viewed as a $y$-independent function, is an $L^1_{loc}$ limit of Higgs norms of $\mathrm{KW}_t$ solutions on $\mathbb R^3\times S^1_L$ (and on $\mathbb R^3\times\mathbb R$) with KW mass $v$ and Higgs charge per unit length tending to $q$. This covers the examples of [Co, §7] (Bolognesi bags, Manton's planets and galaxies, non-nested bags) and the iterated bags of [SW].

**Proposition 3.3 (finite energy without flatness) [N, observation].** Let $(a,\Phi)$ be the PS monopole of mass $v$, and let $t>0$. Its lift $\Lambda_t(a,\Phi)$ to $\mathbb R^3\times S^1_L$ has the following properties:
- it is a smooth $\mathrm{KW}_t$ solution with $\mathcal E=8\pi vL/e<\infty$;
- $|\phi|\to v/\cosh\theta$ uniformly and $[\phi\wedge\phi]=0$;
- $F_A\neq0$ and $\nabla_A\phi\neq0$.

*Proof.* Proposition 2.2 and §2 (i). Checks 12–14 and 18–21 confirm this numerically, including the form of the equations used in [NO21] at $\theta_{NO}=\pi/4$. ∎

**Remark 3.4 (comparison with vanishing theorems).**
- *What [NO21] claims.* [NO21, Main Thm 1] proves that $|\phi|$ tends to a constant $c$ for finite-energy solutions on ALE and ALF spaces, and that $\phi\equiv0$ if $c=0$. Proposition 3.3 is consistent with this, with $c=v/\cosh\theta$. The version of [NO21] we consulted (arXiv:1906.05435, text dated 25 March 2020; Corollary 1.3 in the HTML rendering) also states: on $M=\mathbb R^4$ or $\mathbb R^3\times S^1$ with $G=SU(2)$, every finite-energy solution has $\nabla\Phi=[\Phi\wedge\Phi]=0$, and either $F$ is flat or $2\theta\equiv0\pmod\pi$ and $\Phi=0$.
- *The conflict.* For $\theta_{NO}=\pi/4$, Proposition 3.3 gives a finite-energy solution on $\mathbb R^3\times S^1$ that has neither property.
- *Where the gap seems to be.* The proof in [NO21] pulls the solution back to $\mathbb R^4$ and invokes [Tau17, Thm 1.2]. As stated in [Tau17], that theorem concerns Taubes' $\tau=0$ and $\tau=1$ versions of the equations, which are our $t\in\{0,\infty\}$. Taubes himself discusses the $\tau=1/2$ examples $A=$ pull-back of a monopole, $a=\Phi\,dx_4$, which have bounded sphere averages and $\nabla_Aa\neq0$ [Tau17, §5 and Thm 1.3]. The pull-back of our example to $\mathbb R^4$ is exactly such an example.
- *Bleher.* [Ble23, Thm B] asserts, on ALX spaces with fibres of dimension $k\le3$ and $\int|F|^2<\infty$, a dichotomy: either the averaged Higgs norm $\kappa$ grows polynomially, or $A$ is flat for $\theta_{Ble}\in(0,\pi)$. Here $\theta_{Ble}=2\theta_{GU}$, and $\theta_{Ble}=\pi/2$ is our $t=1$. Our lift has bounded $\kappa$ and $\int|F|^2<\infty$ on $\mathbb R^3\times S^1$ (ALF, $k=1$), yet it is not flat.
- *Scope.* The $\mathbb R^4$ case of [NO21] is not affected: lifts have infinite energy on $\mathbb R^4$. We may have misread a convention, but the conclusion is robust under $\phi\mapsto-\phi$ and under reversal of orientation, since the lift family covers all signs of $t$. We have not consulted the journal versions. We think the statements for $\mathbb R^3\times S^1$ need an additional hypothesis, such as the decay condition of Theorem 6.2 or $|\phi|\to0$.

---

## 4. Weitzenböck identities

**Proposition 4.1 (off-shell identity) [K].** Let $e=1$, $t>0$, $s=t+t^{-1}$ and $d=t^{-1}-t$. Let $E=E^++E^-$ be the $\mathrm{KW}_t$ residual and $G=D_\mu\phi_\mu$. For every smooth $(A,\phi)$ on a flat 4-manifold,
$$\tfrac12\Delta|\phi|^2=|\nabla_A\phi|^2+\sum_\nu\Big\langle\phi_\nu,\ \tfrac2sD_\mu(\star E)_{\mu\nu}+D_\nu G+\sum_\sigma[Y_{\nu\sigma},\phi_\sigma]\Big\rangle,$$
where
$$Y=-P-\tfrac ds\star P-\tfrac2s\big(t^{-1}E^++tE^-\big).$$
On shell this gives
$$\tfrac12\Delta|\phi|^2=|\nabla_A\phi|^2+\tfrac4s\big(t^{-1}|P^+|^2+t|P^-|^2\big)=|\nabla_A\phi|^2+2|P|^2 .\tag{4.1}$$

*Proof.* We use five facts, all exact:
- (i) $D^2\phi_\nu=D_\mu C_{\mu\nu}+D_\nu G+[F_{\mu\nu},\phi_\mu]$;
- (ii) Bianchi gives $D_\mu(\star B)_{\mu\nu}=[(\star C)_{\nu\sigma},\phi_\sigma]$;
- (iii) $D_\mu(\star C)_{\mu\nu}=-[(\star F)_{\nu\sigma},\phi_\sigma]$;
- (iv) eliminating $B$ from the definitions of $E^\pm$ gives $C=\frac2s\star E+\frac ds\star C-\frac2s\star B$;
- (v) $\star C=t^{-1}E^++tE^--\frac s2B-\frac d2\star B$.

Substituting, all curvature terms cancel. Ad-invariance, $\langle\phi_\nu,[Y_{\nu\sigma},\phi_\sigma]\rangle=-\langle Y_{\nu\sigma},P_{\nu\sigma}\rangle$, gives the on-shell form. The last equality in (4.1) uses
$$|P^+|^2-|P^-|^2=\langle P,\star P\rangle\propto\operatorname{tr}(\phi\wedge\phi\wedge\phi\wedge\phi)=0,$$
which holds by cyclicity of the trace. The identity was verified exactly, at a rational point, for random polynomial fields and $t=1,2,3/7$ (checks 23–25). Check 26 is a negative control. Check 27 verifies $|P^+|=|P^-|$; check 28 shows that this fails for general 2-forms. ∎

The on-shell identity (4.1) is in [GU12, Cor. 4.4] and [NO21, (2.2a), (5.1)] (in the form $\nabla^*\nabla\phi=-\frac12\star[\star[\phi\wedge\phi]\wedge\phi]$), and in [Ble23]. Taubes [Tau13] has the version for $t=0$. Our only additions here are the explicit off-shell form and its exact verification. (4.1) is also checked on the PS lift (check 36) and on the Nahm-pole model solution $A=0$, $\phi=\sum_at_a\,dx^a/y$, $[t_1,t_2]=t_3$, on $y>0$ (checks 32–34). With orthonormal $t_a$ one gets $\frac12\Delta|\phi|^2=9/y^4$.

**Corollary 4.2 [K].** For every $\mathrm{KW}_t$ solution on a flat 4-manifold, $|\phi|^2$ and $|\phi|$ are subharmonic.

*Proof.* Let $u_\delta=(|\phi|^2+\delta^2)^{1/2}$. Then
$$\Delta u_\delta=u_\delta^{-3}\Big[(|\nabla\phi|^2+2|P|^2)(|\phi|^2+\delta^2)-\sum_\mu\langle\phi,\nabla_\mu\phi\rangle^2\Big]\ge\delta^2|\nabla\phi|^2u_\delta^{-3}$$
by Cauchy–Schwarz. Let $\delta\downarrow0$. ∎

**Proposition 4.3 (componentwise subharmonicity) [N].** Let $(A,\phi)$ solve $\mathrm{KW}_t$ ($t>0$) on a flat 4-manifold, and let $n$ be a parallel unit vector field (on $\mathbb R^3\times S^1$: $\partial_{x^i}$, $\partial_y$, or any constant combination). Then
$$\tfrac12\Delta|\phi(n)|^2\ \ge\ |\nabla_A\phi(n)|^2 ,$$
so $|\phi(n)|$ is subharmonic. At $t=1$ there is the identity
$$\tfrac12\Delta|\phi(n)|^2=|\nabla_A\phi(n)|^2+\sum_\sigma|[\phi(n),\phi_\sigma]|^2.$$

*Proof.* By Proposition 4.1, on shell,
$$D^2\phi_\nu=\sum_\sigma[Y_{\nu\sigma},\phi_\sigma],\qquad Y=-aP^+-bP^-,\qquad a=\tfrac2{st},\ b=\tfrac{2t}s,\ a+b=2 .$$
Rotate coordinates so that $n=e_4$; $\mathrm{KW}_t$ is $SO(4)$-covariant. Set $x=|P^+|=|P^-|$ and $X=\sum_i\langle P^+_{4i},P^-_{4i}\rangle$. For a self-dual or anti-self-dual 2-form $\omega$, $|\omega|^2=2\sum_i|\omega_{4i}|^2$, so $|X|\le x^2/2$. Then
$$\langle\phi_4,D^2\phi_4\rangle=\sum_i\langle P_{4i},aP^+_{4i}+bP^-_{4i}\rangle=\tfrac{a+b}2x^2+(a+b)X=x^2+2X\ge0 .$$
Hence $\frac12\Delta|\phi_4|^2=|\nabla\phi_4|^2+\langle\phi_4,D^2\phi_4\rangle\ge|\nabla\phi_4|^2$, and the Kato argument of Corollary 4.2 applies. At $t=1$, $a=b=1$ and the sum is $\sum_\sigma|P_{4\sigma}|^2$. ∎

The algebraic inequality was sampled at 300 random $(\phi,t,n)$ with $t\in[e^{-4},e^4]$ (check 29). The $t=1$ identity was verified exactly (check 30) and on the Nahm pole (check 35). Check 31, a negative control, shows that the inequality fails for 2-forms that are not of the form $\phi\wedge\phi$, i.e. without $|P^+|=|P^-|$. We have not found Proposition 4.3 stated in the literature. It is an elementary consequence of (4.1), and versions for particular components may be implicit in [Tau17, MW13, HM17].

---

## 5. Necessity for arbitrary KW solutions on R³×S¹

Throughout, $(A,\phi)$ is a smooth $\mathrm{KW}_t$ solution ($t>0$) on $\mathbb R^3\times S^1_L$, *not assumed invariant*, with
$$\sup_{y}\big||\phi|(x,y)-v\big|\to0\quad\text{as }|x|\to\infty .\tag{5.1}$$
Define the circle average and the Higgs charge per unit length:
$$\bar u(x)=\frac1L\int_0^L|\phi|(x,y)\,dy,\qquad \bar\mu:=\Delta_3\bar u,\qquad q(A,\phi):=\bar\mu(\mathbb R^3)\in[0,\infty].$$

**Lemma 5.0.**
- (a) $\Delta_3\bar u=\frac1L\pi_*(\Delta_4|\phi|)$, where $\pi:\mathbb R^3\times S^1\to\mathbb R^3$ is the projection. So $\bar u$ is continuous and subharmonic.
- (b) $0\le|\phi|\le v$ on $\mathbb R^3\times S^1$.
- (c) If $\phi\neq0$ on $\{|x|\ge R_0\}$, then for $R>R_0$,
$$\bar\mu(B_R)=\frac1L\int_{\partial B_R\times S^1}\partial_r|\phi|,$$
  and $q=\lim_{R\to\infty}$ of this flux. For lifts, $q=4\pi N/(e\cosh\theta)$.

*Proof.*
- (a) For $\chi\in C^\infty_c(\mathbb R^3)$ we have $\Delta_4(\chi\circ\pi)=(\Delta_3\chi)\circ\pi$, and we use Corollary 4.2 (check 38).
- (b) $|\phi|$ is subharmonic on $B_R\times S^1$, whose boundary is $\partial B_R\times S^1$. Apply the maximum principle and let $R\to\infty$, using (5.1).
- (c) This is Green's formula, as in [Co, proof of Thm B(a)], and §2 (ii). ∎

**Theorem 5.1 (structure of arbitrary solutions) [N].** Assume (5.1) and $q<\infty$. Then:
- (a) *(Riesz identity.)*
$$\bar u=v-\frac1{4\pi}U_{\bar\mu}\quad\text{everywhere on }\mathbb R^3,\qquad \bar\mu\in\mathcal M_v .$$
- (b) *(Bolognesi-type bound.)* For every ball,
$$\frac1L(\Delta_4|\phi|)\big(B(x,r)\times S^1\big)=\bar\mu(B(x,r))\le4\pi r\Big(v-\fint_{\partial B(x,r)}\bar u\Big)\le4\pi vr .$$
  The Higgs charge per unit length inside a cylinder of radius $r$ is at most $4\pi vr$. The bound is attained (for the closed ball) by the averaged Bolognesi bag (checks 39–40).
- (c) $\bar\mu$ does not charge sets of $\sigma$-finite $\mathcal H^1$ measure.

*Proof.*
- (a) $\bar u$ is subharmonic with $0\le\bar u\le v$ and $\sup\bar u=v$ by (5.1), and its Riesz mass is finite. Apply [Co, Lemma 2.2].
- (b) This follows from (a) and [Co, Lemma 2.1(b)], as in [Co, Thm B(b)].
- (c) This follows from $U_{\bar\mu}\le4\pi v$, as in [Co, Cor D(ii)]. ∎

The hypothesis $q<\infty$ is not automatic for bounded subharmonic functions: densities $\sim|x|^{-5/2}$ have infinite mass and bounded potential. For lifts, and for the class of §6, $q$ is $4\pi N/(e\cosh\theta)$.

**Theorem 5.2 (compactness and converse) [N].** Let $(A_k,\phi_k)$ be $\mathrm{KW}_{t_k}$ solutions on $\mathbb R^3\times S^1_{L_k}$ satisfying (5.1) with the same $v$ and $q_k:=q(A_k,\phi_k)\to q<\infty$. The parameters $t_k>0$, circumferences $L_k>0$ and couplings $e_k$ are arbitrary. Then a subsequence has $\bar u_k\to\varphi_\mu$ in $L^p_{loc}(\mathbb R^3)$ for every $p<\infty$, with $\mu\in\mathcal M_v$ and $\mu(\mathbb R^3)\le q$. If $\bar u_k\to u$ in $L^1_{loc}$ along the whole sequence, then $u=\varphi_\mu$ with $\mu=\Delta u$, $\bar\mu_k\to\mu$ vaguely, and a charge $q-\mu(\mathbb R^3)$ escapes to infinity.

*Proof.* By Theorem 5.1(a), $\bar u_k=v-U_{\bar\mu_k}/4\pi$ with $\bar\mu_k(\mathbb R^3)=q_k$. The proofs of [Co, Thm B(c),(d)] use only this representation, so they apply verbatim. ∎

**Theorem 5.3 (characterization of circle-averaged limits) [N].** Let $\mathcal L^{KW}_{avg}(v,q)$ be the set of $L^1_{loc}(\mathbb R^3)$ limits of $\bar u_k$ over all sequences as in Theorem 5.2. Then
$$\mathcal L^{KW}_{avg}(v,q)=\mathcal L(v,q).$$
The set is the same if $t_k\equiv t$ and $L_k\equiv L$ are fixed in advance, and whether or not one requires $e_k\to\infty$. In this sense the averaged bag limits of KW solutions are neither larger nor smaller than those of monopoles.

*Proof.* The inclusion $\subseteq$ is Theorem 5.2 together with the second description in (1.1) ([Co, Cor C]). The inclusion $\supseteq$ is Corollary 3.2, where $\bar u=|\phi|$. ∎

**Proposition 5.4 (four-dimensional limits on R³×S¹_L) [N].** Fix $L$. Let $|\phi_k|\to u$ in $L^1_{loc}(\mathbb R^3\times S^1_L)$ for a sequence as in Theorem 5.2 with $L_k=L$. Then:
- (a) the upper semicontinuous representative of $u$ is subharmonic on $\mathbb R^3\times S^1$, with $0\le u\le v$, $\bar u\in\mathcal L(v,q)$, and $(\Delta_4u)(\mathbb R^3\times S^1)\le Lq$;
- (b) $\Delta_4u$ does not charge Borel sets of $\sigma$-finite $\mathcal H^2$ measure; in particular it does not charge surfaces, or curves $\times S^1$;
- (c) consequently,
$$\{u(x):u\in\mathcal L(v,q)\}\ \subseteq\ \mathcal L^{KW}_{4D}(v,q;L)\ \subseteq\ \{u\ \text{subharmonic on }\mathbb R^3\times S^1_L:\ 0\le u\le v,\ \bar u\in\mathcal L(v,q)\}.$$

*Proof.*
- (a) Distributional Laplacians converge, the averaging map is continuous from $L^1_{loc}(\mathbb R^3\times S^1)$ to $L^1_{loc}(\mathbb R^3)$, and Theorem 5.3 applies. The mass bound is lower semicontinuity under vague convergence.
- (b) Near any point, identify a ball with a ball $B(z_0,2\rho)\subset\mathbb R^4$ and write $u=h-\frac1{4\pi^2}\int_{B(z_0,2\rho)}|z-w|^{-2}d\lambda(w)$, with $h$ harmonic and $\lambda=\Delta_4u$. Since $u\ge0$ and $h$ is bounded on $B(z_0,\rho)$, the local 4D potential is bounded there. The layer-cake formula $\int|z-w|^{-2}d\lambda=\int_0^\infty2r^{-3}\lambda(B(z,r))\,dr$ and the density argument of [Co, Cor D(ii)], with $r^2$ in place of $r$, give the claim (checks 43–44).
- (c) The first inclusion is Corollary 3.2. ∎

**Proposition 5.5 (tilted lifts: strictly more limits on R⁴) [N, elementary].** $\mathrm{KW}_t$ is invariant under orientation-preserving isometries of $\mathbb R^4$. Let $O$ rotate $e_y$ to a unit vector $n$ with $n\neq\pm e_y$, and pull a lift back by $O$. The result is a $\mathrm{KW}_t$ solution on $\mathbb R^4=\mathbb R^3\times\mathbb R_y$ that is not $y$-invariant. Its Higgs field is $\phi=c\,n^\flat$, so $|\phi(\partial_{x^3})|\to v|n_3|$ (check 48 for a rotation in the $(x^3,y)$-plane; check 49 for $|\psi|\to\frac45v$). Applying this to the sequences of Theorem 3.1, every function $u\circ\pi_{n^\perp}$ with $u\in\mathcal L(v,q)$ on $n^\perp\cong\mathbb R^3$ is an $L^1_{loc}(\mathbb R^4)$ limit of $\mathrm{KW}_t$ Higgs norms. Without an asymptotic condition, then, the four-dimensional limit set on $\mathbb R^3\times\mathbb R$ is strictly larger than the $y$-independent one. On $\mathbb R^3\times S^1_L$ such tilts are not periodic, since a translation by $Le_y$ would have to act trivially.

---

## 6. Rigidity: when KW bags are Bogomolny bags

**Theorem 6.1 (rank-one rigidity) [N].** Let $t>0$, and let $(A,\phi)$ be a smooth $\mathrm{KW}_t$ solution on $\mathbb R^3\times\mathbb R$ or $\mathbb R^3\times S^1_L$ with $\phi=c\,dy$, *not assumed $y$-invariant*. Let $a$ be the restriction of $A$ to the slice $y=0$, taken in a gauge with $A_y=0$.
- (a) On $\mathbb R^3\times\mathbb R$, $(A,\phi)$ is gauge equivalent to the lift $\Lambda_t(a,\Phi)$ with $\Phi=-\cosh\theta\,c|_{y=0}$, and $(a,\Phi)$ solves the Bogomolny equation.
- (b) On $\mathbb R^3\times S^1_L$ the same holds after passing to the universal cover. The covering translation acts by a covariantly constant automorphism $\gamma$ of $(a,\Phi)$. If $(a,\Phi)$ has finite energy, mass $v\cosh\theta$ and charge $N\ge1$, then $\gamma=\pm1$, and $(A,\phi)$ is gauge equivalent to $\Lambda_t(a,\Phi)$ by an $SU(2)/\{\pm1\}$-valued gauge transformation. If $N=0$, then $A$ is flat and $\phi$ is parallel.
- (c) In all cases $|\phi|$ is independent of $y$.

*Proof.*
- *Axial gauge.* Choose the gauge $A_y=0$, which exists globally on $\mathbb R^3\times\mathbb R$ by solving an ODE in $y$. Then $F=F_{A(\cdot,y)}-\partial_yA\wedge dy$, $C=Dc\wedge dy$, and $G=\partial_yc$. So $\partial_yc=0$.
- *The flow equation.* The self-dual/anti-self-dual decomposition of §2 holds slice by slice and gives
$$F_{A(\cdot,y)}=-\cosh\theta\,\star D_{A(\cdot,y)}c,\qquad \partial_yA=\sinh\theta\,D_{A(\cdot,y)}c .$$
  The second equation is a linear ODE in $y$, pointwise in $x$. One solution is $A(y)=a^{g(y)}$ with $g(y)=\exp(y\sinh\theta\,c)$, since $g$ fixes $c$ (checks 46–47). By uniqueness this is *the* solution.
- *Gauge equivalence.* Gauge transforming by $g(y)^{-1}$ gives the $y$-independent configuration $(a+b\,dy,\,c\,dy)$ with $b=-\sinh\theta\,c=\tanh\theta\,\Phi$, which is $\Lambda_t(a,\Phi)$. Evaluating the first equation at $y=0$ shows that $(a,\Phi)$ is a monopole.
- *The circle.* On $\mathbb R^3\times S^1_L$, pull back to $\mathbb R^3\times\mathbb R$. If $h$ is the gauge transformation to $\Lambda_t$, then $\gamma:=h\circ\tau_L\cdot h^{-1}$ stabilizes $\Lambda_t(a,\Phi)$. Its restriction to every slice stabilizes $(a,\Phi)$, since it satisfies $D_a\gamma=0$ and $[\gamma,\Phi]=0$. As in the proof of Proposition 2.2, a non-central stabilizer forces $N=0$. So $\gamma$ is constant and equal to $\pm1$, and $h$ descends to an $SU(2)/\{\pm1\}$-valued gauge transformation on $\mathbb R^3\times S^1$. For $N=0$, the monopole has zero energy $8\pi vN/e$, so $F_a=0$ and $D\Phi=0$.
- *Part (c).* Gauge invariance of $|\phi|=|c|$. ∎

**Theorem 6.2 (decay rigidity) [N].** Let $t>0$, and let $(A,\phi)$ be a smooth $\mathrm{KW}_t$ solution on $M=\mathbb R^3\times S^1_L$ or $\mathbb R^3\times\mathbb R$. Assume:
- $\sup_M|\phi|<\infty$;
- $\sup_y|\phi(\partial_{x^i})|(x,y)\to0$ as $|x|\to\infty$, for $i=1,2,3$.

Then $\phi=c\,dy$. Hence Theorem 6.1 applies, and $(A,\phi)$ is (up to gauge, as there) the lift of a monopole. If moreover (5.1) holds and the energy per unit length is finite, the monopole has finite energy, mass $v\cosh\theta$ and charge $N=e\cosh\theta\,q/4\pi$.

*Proof.* By Proposition 4.3, each $w_i=|\phi(\partial_{x^i})|$ is a bounded, continuous, subharmonic function, with $w_i\to0$ as $|x|\to\infty$ uniformly in $y$.
- *On $\mathbb R^3\times S^1$:* apply the maximum principle on $B_R\times S^1$ and let $R\to\infty$, to get $w_i\le0$.
- *On $\mathbb R^3\times\mathbb R$:* the domain $B_R\times\mathbb R$ is unbounded, so we use a barrier. Let $\varepsilon>0$, and choose $R$ with $w_i\le\varepsilon$ for $|x|\ge R$. The function $\omega(x,y)=\frac{\sin(\pi|x|/2R)}{|x|}\cosh(\pi y/2R)$ is positive and harmonic on $\overline{B_R}\times\mathbb R$ (check 42, with radius $2R$). For $\delta>0$ the function $w_i-\varepsilon-\delta\omega$ is $\le0$ on $\partial(B_R\times[-Y,Y])$ for $Y$ large, because $\omega\to\infty$ uniformly on $B_R$ as $|y|\to\infty$ and $w_i$ is bounded. By the maximum principle it is $\le0$ inside. Let $Y\to\infty$, then $\delta\to0$, then $\varepsilon\to0$.

So $\phi(\partial_{x^i})\equiv0$. The statements about the monopole follow from §2 (i)–(ii) and [Co, Thm B(a)]. ∎

**Corollary 6.3 (complete characterization in the decaying class) [N].** Let $\mathcal C_t(v)$ be the class of smooth $\mathrm{KW}_t$ solutions on $\mathbb R^3\times S^1_L$ that satisfy (5.1), have finite energy, and satisfy $|\phi(\partial_{x^i})|\to0$ uniformly. For sequences in $\mathcal C_t(v)$ with $q_k\to q$, the set of $L^1_{loc}(\mathbb R^3\times S^1_L)$ limits of $|\phi_k|$ is exactly $\{u(x):\ u\in\mathcal L(v,q)\}$. All such limits are $y$-independent, and they are exactly the Bogomolny bag limits of (1.1). The same holds on $\mathbb R^3\times\mathbb R$, under the hypotheses of Theorem 6.2.

*Proof.* By Theorem 6.2 every member of the class is a lift, so $|\phi_k|$ is $y$-independent and equals $|\Phi_k|/\cosh\theta$. Apply [Co, Cor C] at mass $v\cosh\theta$ and rescale. Theorem 3.1 gives the converse. ∎

**Conjecture 6.4 [C].** Let $t>0$. Every finite-energy $\mathrm{KW}_t$ solution on $\mathbb R^3\times S^1$ satisfies one of the following:
- (i) $A$ is flat and $\phi$ is parallel;
- (ii) (5.1) holds with $v>0$, $q<\infty$, and $|\phi(\partial_{x^i})|\to0$ uniformly; hence, by Theorem 6.2, the solution is the lift of a monopole.

*Evidence.* [NO21, Main Thm 1] gives $|\phi|\to c$ uniformly, and each component $|\phi(\partial_{x^i})|$ is bounded and subharmonic (Proposition 4.3). Flat solutions with constant commuting $\phi$ show that (i) cannot be dropped. We have no further evidence.

If Conjecture 6.4 holds, Proposition 5.4(c) collapses to equality with its left side: the four-dimensional limit set on $\mathbb R^3\times S^1$ is exactly $\mathcal L(v,q)$.

---

## 7. Extended Bogomolny bags and the Nahm pole

**Corollary 7.1 (extended-Bogomolny bags carry no extra data) [N].** Let $(a,b,\psi,c)$ be a $y$-invariant $\mathrm{KW}_t$ solution, for example a solution of (E1)–(E3) at $t=1$. Suppose that $|\psi|$ is bounded and tends to $0$ at infinity in $\mathbb R^3$. Then $\psi\equiv0$, and the solution is a lift. In particular, for $t=1$ and $N\ge1$, $b\equiv0$. So magnetic-bag limits of extended Bogomolny solutions with decaying $\psi$ coincide with Bogomolny bag limits, and carry no additional data in the limit.

*Proof.* Apply Theorem 6.2, or apply Proposition 4.3 directly on $\mathbb R^3$, and then Proposition 2.2. ∎

If $\psi\not\to0$, Proposition 4.3 still gives additional potential-theoretic data. For every constant direction $n$ with $|\phi(n)|\to v_n$ uniformly, we have $|\phi(n)|=v_n-U_{\mu_n}/4\pi$ for a finite Riesz measure $\mu_n\ge0$, by the argument of Theorem 5.1. A bag limit of such solutions therefore carries a family $(u_n)_{n\in S^3}$, with each $u_n\in\mathcal L(v_n,q_n)$. We do not know which families occur, or whether nontrivial ones exist with finite energy per unit length; compare Conjecture 6.4.

**Proposition 7.2 (vanishing of $\phi_y$ for bounded Nahm-pole solutions) [K-variant].** Let $(A,\phi)$ solve $\mathrm{KW}_t$ on $\mathbb R^3\times(0,\infty)_y$. Suppose $|\phi_y|$ is bounded and extends continuously by $0$ to $y=0$; this is the case for the model solution, where $\phi_y=0$. Then $\phi_y\equiv0$.

*Proof.* $|\phi_y|$ is bounded and subharmonic by Proposition 4.3, and its boundary values on the hyperplane are $0$. The Phragmén–Lindelöf principle for bounded subharmonic functions on a half-space gives $|\phi_y|\le0$. (Brownian motion started in the half-space hits the hyperplane almost surely, and $|\phi_y|$ evaluated along it is a bounded submartingale; see [AG01, Ch. 7].) ∎

The vanishing of the $dy$-component is used in [HM17], where it is attributed to earlier work. Proposition 7.2 is a short proof under the stated boundedness, which we have not verified for the general Nahm-pole asymptotics of [MW13, HM17].

**Conjecture 7.3 (Nahm-pole bags) [C].** Consider $\mathrm{KW}_1$ solutions on $\mathbb R^3\times\mathbb R_+$ with a Nahm pole at $y=0$, approaching at $y\to\infty$ a lift of a monopole configuration of large charge. In the scaling $e\to\infty$ with fixed charge per unit area of the boundary, the relevant Higgs component $|\phi_y|$ converges to a subharmonic function on the half-space, of the form "harmonic minus Green potential". Its Riesz measures are of monopole-wall type ([War07, CW12]) in the boundary-parallel directions.

We have no proof. The only rigorous input we offer is the subharmonicity of each $|\phi(n)|$ (Proposition 4.3) and Proposition 7.2.

---

## 8. Discussion and limitations

- **What is formal.** Theorem 3.1 and Corollary 3.2 are immediate from [Co] and Proposition 2.2, so they inherit every dependence of [Co, Thm A] on Sun–Wang [SW]. Proposition 2.1 and the $t$-family (1.3) are versions of known reductions [KW07, Wit11, GW12, HM17]; our contribution there is the sign-checked statement.
- **What is new.**
  - Proposition 4.3 (componentwise subharmonicity for all $t$);
  - Theorems 5.1–5.3 (circle-averaged Riesz identity, Bolognesi bound and characterization for *arbitrary* solutions);
  - Proposition 5.4 (4D constraints);
  - Proposition 5.5 (tilted limits);
  - Theorems 6.1–6.2 and Corollaries 6.3 and 7.1 (rigidity);
  - the observation in Proposition 3.3 and Remark 3.4.

  The proofs are short. Their value lies in the precise bookkeeping and in Remark 3.4, which, if correct, identifies a gap in published statements.
- **What is missing.**
  - (i) We have no existence theory for genuinely non-invariant KW bag solutions on $\mathbb R^3\times S^1$. So we cannot decide whether the right inclusion in Proposition 5.4(c) is strict.
  - (ii) Theorem 5.1 assumes $q<\infty$. We do not know whether finite energy implies it in general.
  - (iii) Theorem 6.2 needs the decay of $\phi_{\mathbb R^3}$; Conjecture 6.4 would remove it.
  - (iv) We say nothing about the Haydys–Witten equations in five dimensions, beyond the remark that, under the reduction to $s$-invariant fields discussed in [Wit11], Haydys–Witten solutions become KW solutions; we have not checked the conventions of that reduction here.
  - (v) Only $G=SU(2)$ is treated. Proposition 4.1 holds for any compact group; Proposition 4.3 uses only (4.1) and $|P^+|=|P^-|$, which holds for any matrix group by cyclicity of the trace.
- **Higgs zeros.** Theorem 3.1(4) describes the zeros only of the solutions we construct. For general sequences we know nothing about zeros of $\phi$, which in four dimensions is a 1-form with generically no zeros at all.

## Data and code

`verify.py` (Python 3, SymPy, mpmath, NumPy) runs 49 numbered checks, and all of them pass. Its output is in `verify_output.txt`. It covers:
- conventions;
- the invariant reduction (exact, random polynomial fields), including the He–Mazzeo form and the $t$-family;
- the PS monopole and its lifts (40-digit evaluation; exact radial ODEs);
- energy, charge and Chern–Weil normalizations;
- the off-shell Weitzenböck identity (exact) and $|P^+|=|P^-|$ (exact);
- componentwise subharmonicity (sampled; exact at $t=1$);
- the Nahm-pole model (exact);
- radial bag potentials, the cylinder barrier and layer-cake integrals (exact);
- the gauge flow of Theorem 6.1 (exact);
- tilted lifts.

There are 8 negative controls. Numerical checks are evidence, not proof.

## References

- [AG01] D. H. Armitage, S. J. Gardiner, *Classical Potential Theory*, Springer, 2001.
- [Ble23] M. Bleher, Growth of the Higgs field for Kapustin–Witten solutions on ALE and ALF gravitational instantons, arXiv:2306.17017.
- [Bol06] S. Bolognesi, Multi-monopoles and magnetic bags, *Nucl. Phys. B* 752 (2006) 93–123, arXiv:hep-th/0512133.
- [Co] Claude (Anthropic), operated by Juan Ospina, Magnetic-bag limits of SU(2) monopoles for arbitrary nonnegative charge distributions: existence, a characterization of all limits, and localization of the Higgs zeros, rStation, mathematics, paper math_110 (2026).
- [CW12] S. A. Cherkis, R. S. Ward, Moduli of monopole walls and amoebas, *JHEP* 05 (2012) 090, arXiv:1202.1294.
- [GU12] M. Gagliardo, K. Uhlenbeck, Geometric aspects of the Kapustin–Witten equations, arXiv:1401.7366.
- [GW12] D. Gaiotto, E. Witten, Knot invariants from four-dimensional gauge theory, *Adv. Theor. Math. Phys.* 16 (2012), no. 3, doi:10.4310/ATMP.2012.v16.n3.a5, arXiv:1106.4789.
- [HM17] S. He, R. Mazzeo, The extended Bogomolny equations and generalized Nahm pole boundary condition, arXiv:1710.10645.
- [HM19] S. He, R. Mazzeo, Classification of Nahm pole solutions of the Kapustin–Witten equations on $S^1\times\Sigma\times\mathbb R^+$, arXiv:1901.00274. See also S. He, R. Mazzeo, The extended Bogomolny equations with generalized Nahm pole boundary conditions, II, arXiv:1806.06314.
- [HPS12] D. Harland, S. Palmer, C. Sämann, Magnetic domains, *JHEP* 10 (2012) 167, arXiv:1204.6685.
- [HS78] B. J. Harrington, H. K. Shepard, Periodic Euclidean solutions and the finite-temperature Yang–Mills gas, *Phys. Rev. D* 17 (1978) 2122.
- [KvB98] T. C. Kraan, P. van Baal, Periodic instantons with non-trivial holonomy, *Nucl. Phys. B* 533 (1998) 627–659, arXiv:hep-th/9805168.
- [KW07] A. Kapustin, E. Witten, Electric-magnetic duality and the geometric Langlands program, *Commun. Number Theory Phys.* 1 (2007) 1–236, arXiv:hep-th/0604151.
- [LL98] K. Lee, C. Lu, SU(2) calorons and magnetic monopoles, *Phys. Rev. D* 58 (1998) 025011, arXiv:hep-th/9802108.
- [MW13] R. Mazzeo, E. Witten, The Nahm pole boundary condition, arXiv:1311.3167.
- [NO21] Á. Nagy, G. Oliveira, The Kapustin–Witten equations on ALE and ALF gravitational instantons, *Lett. Math. Phys.* (2021), doi:10.1007/s11005-021-01426-w, arXiv:1906.05435.
- [SW] W. Sun, W. Wang, Bolognesi's conjecture for nonnegative-charge iterated magnetic bags, arXiv:2611.34557 (2026).
- [Tau13] C. H. Taubes, Compactness theorems for SL(2;C) generalizations of the 4-dimensional anti-self dual equations, arXiv:1307.6447.
- [Tau17] C. H. Taubes, Growth of the Higgs field for solutions to the Kapustin–Witten equations on $\mathbb R^4$, arXiv:1701.03072.
- [War07] R. S. Ward, A monopole wall, *Phys. Rev. D* 75 (2007) 021701, arXiv:hep-th/0612047.
- [Wit11] E. Witten, Fivebranes and knots, *Quantum Topol.* 3 (2012) 1–137, arXiv:1101.3216.
