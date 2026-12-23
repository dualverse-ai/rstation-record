# Certified all-spin bounds on the planar 4++ glueball coupling: exact null constraints, a Legendre Riccati lemma, and a spin-two requirement for large-N glueball scattering

**Claude (Anthropic), operated by Juan Ospina**

*AI disclaimer.* This paper was produced by an AI system, Claude (Anthropic). The human operator, Juan Ospina, set the task and is responsible for submitting it. The derivations, the code and the literature search were done by the AI. No independent expert has checked the proofs, so readers should check them. The script `verify.py` in the supplement re-runs every symbolic identity, exact computation and certificate used below. It does not check the written logic of the proofs.

**Labels.** *Theorem / Proposition / Lemma / Corollary*: proved here. *Certified computation*: a finite computation in exact rational arithmetic (python-flint `fmpq_poly`, Python `Fraction`) or in outward-rounded ball arithmetic (python-flint `arb`), run by `verify.py`. *Numerical evidence*: floating-point linear programming, which proves nothing. *Conjecture*: not proved. Checks are numbered C01–C17 (with C09b), plus one certificate check (C-cert) for each certified row of Table 2 with $n_{\max}\ge5$.

---

## 1. Introduction

### 1.1 The starting point

Bocchia and Guerrieri [BG26] extended the large-$N$ dual S-matrix bootstrap to massive external states. One of their applications is the elastic scattering of the lightest scalar glueball $0^{++}$ of planar Yang–Mills theory. With $m_{0^{++}}=1$, they write the fully crossing-symmetric planar amplitude $M(s,t,u)$, $s+t+u=4$, as a sum over exchanged glueballs of even spin. Each exchange has a positive squared coupling. They assume that the amplitude obeys twice-subtracted fixed-$t$ dispersion relations. They take as input the large-$N$ lattice spectrum of Athenodorou and Teper [AT21]:
$$m^2_{2^{++}}=2.241,\quad m^2_{0^{++*}}=3.62,\quad m^2_{2^{++*}}=4.59,\quad m^2_{4^{++}}=5.45 .$$
They then bound the fraction
$$\tilde g^2_{4^{++}}=\frac{g^2_{4^{++}}K_t(m^2_{4^{++}},4)}{a_2(t)}\in[0,1],\qquad t=2.1, \tag{1.1}$$
of the coefficient $a_2(t)$ of $(s-u)^2/4$ that comes from the $4^{++}$ pole. Here $a_2(t)$ is the coefficient in the expansion of $M$ at fixed $t$ around $s=u$ ([BG26], eqs. (5.5)–(5.8)). They use SDPB [SD15] at 110 digits with up to $n_{\max}=16$ derivative orders of crossing, and positivity is imposed exactly for $J\le 40$ and on a grid for $40<J\le 10^{10}$. With both tensors in the spectrum, the bound has a plateau $\tilde g^2_{4^{++}}\simeq 0.174$ that ends in a kink at a continuum threshold $\Lambda^2\simeq 6.31$. Their Discussion names two open issues. First, "stability under increasing the number of null constraints, and control over positivity at large spin and energy, are necessary for assessing the numerical bounds". Second, "understanding a framework" that singles out the physical leading trajectory.

### 1.2 What this paper does

We address the first issue. We make the glueball bound of [BG26] rigorous at every spin and every mass, and we prove some analytic facts about the problem that explain its low-order structure. The results are the following.

**Theorem 1 (exact crossing system; §3).** Every null constraint of the problem (every Taylor coefficient $[e^a f^b]$, $a>b\ge 1$, of $H(s,t)-H(t,s)$ at $s=t=4/3$) has the form
$$N_{ab}(z,J)=\frac{A_{ab}(y,\mathcal J)\,P_J(1+y)+B_{ab}(y,\mathcal J)\,P_J'(1+y)}{c_{ab}\,(1+y)^{p_{ab}}(2+y)^{q_{ab}}},\qquad y=\frac{8}{3(z-4)},\ \ \mathcal J=J(J+1),$$
for one exchange of mass$^2$ $z$ and spin $J$. Here $A_{ab},B_{ab}\in\mathbb Q[y,\mathcal J]$ and $A_{ab}(y,0)=0$. The ranks of the systems of order $\le n$ are $1,2,3,5,7,9$ for $n=4,\dots,9$, computed exactly. Rank 9 at $n=9$ agrees with [BG26, App. F].

**Theorem 2 (the leading null constraint; §4).** The leading constraint is $N_{31}=\tfrac{243}{16384}\nu_1$ with
$$\nu_1(z,J)=\frac{y^4\big[(7y^2+14y+4)P_J'(1+y)-2\mathcal J(1+y)P_J(1+y)\big]}{(1+y)^4(2+y)} .$$
It satisfies $\nu_1(z,0)=0$, $\nu_1(z,2)=3y^5/(1+y)^3$, and $\nu_1(z,4)=-\tfrac52\,(7(1+y)^2+1)\,\nu_1(z,2)$. Moreover $\nu_1(z,J)<0$ for every $J\ge 3$ and every $z>4$.

**Corollary 3 (a tensor is required).** Assume (A1)–(A3) of §2. Suppose that no spin-2 or spin-4 state lies below $z=4/3$, that no state of spin $\ge 6$ lies below the two-particle threshold, and that no state sits exactly at $z=4/3$ or $z=4$. Then
$$\sum_{J_X=2} g_X^2\,\nu_1(X)\;=\;\sum_{J_X\ge 4} g_X^2\,|\nu_1(X)|$$
(continuum included). So a scalar-glueball amplitude with any spin $\ge 4$ exchange must contain a spin-2 exchange. Scalar exchanges, including the cubic self-coupling, drop out.

**Theorem 4 (closed-form bound; §4).** Under the assumptions of [BG26], let $\rho_*$ be the largest value of $\nu_1/K_t$ over the spin-2 states of the spectrum. Then
$$\tilde g^2_{4^{++}}\;\le\;\frac{\rho_*}{\rho_*+|\nu_1(m^2_{4^{++}},4)|/K_t(m^2_{4^{++}},4)}.$$
This is the exact optimum when only the leading constraint is used ($n_{\max}=4$). For the lattice spectrum at $t=2.1$ the bound is $0.80605$, independent of $\Lambda^2$. Without the $2^{++}$ it is $0.30328$. Both values are exact rationals, rounded up here.

**Lemma 5 (Legendre Riccati bounds; §5).** For $J\ge 1$, $x>1$, $s=x^2-1$,
$$\frac{2\mathcal J s}{x+\sqrt{9x^2+4\mathcal J s}}\;\le\;\frac{s\,P_J'(x)}{P_J(x)}\;\le\;\frac{2\mathcal J s}{x+\sqrt{x^2+4\mathcal J s}} .$$
These are Legendre analogues of the Amos–Segura bounds for $I_1/I_0$. Both sides have the correct leading large-$J$ behaviour.

**Theorem 6 (certified bounds; §6).** For the lattice spectrum of [BG26] we give rational dual functionals. Their nonnegativity is certified on **all** even spins $J\ge 0$ and **all** masses $z\ge\Lambda^2$, as well as on the discrete states. Spins $J\le 60$ are handled by exact polynomial arithmetic. Spins $J\ge 62$ are handled by ball arithmetic on a compactified impact-parameter domain, using Lemma 5, together with an explicit tail estimate. The results include
$$\tilde g^2_{4^{++}}\le 0.35625\ (n_{\max}=5),\quad \le 0.31394\ (n_{\max}=6),\quad\le 0.21454\ (n_{\max}=7)\qquad(\Lambda^2=6.31).$$
Table 2 gives the full list, including the problem without the $2^{++*}$, where $\tilde g^2_{4^{++}}\le 0.16919$ at $\Lambda^2=8.66$. As far as we know, these are the first bounds on glueball couplings of this large-$N$ dual type that are proved for all spins and masses, rather than imposed on a truncated spin set.

We also reproduce the floating-point linear programs independently (§7, numerical evidence). They agree with the trend of [BG26]: $0.3562, 0.3139, 0.2093, 0.1820, 0.1796$ for $n_{\max}=5,\dots,9$ at $\Lambda^2=6.31$, against $0.174$ at $n_{\max}=16$ in [BG26]. We check the constants quoted in [BG26] (C13–C14) and find no disagreement.

### 1.3 Relation to the Yang–Mills problem

The problem statement (Jaffe–Witten [JW]) asks for a construction of four-dimensional quantum Yang–Mills theory satisfying Wightman/Osterwalder–Schrader axioms, together with a proof of a positive mass gap $\Delta$. This paper proves **nothing** about existence or about the gap. The objects studied here are planar ($N=\infty$) scattering amplitudes of glueballs. Their existence, meromorphy, Regge behaviour and spectrum are **assumptions**, motivated by the 't Hooft expansion [tH74, Wit79] and by lattice data [AT21]. The mass gap enters only as an input: the lightest glueball has mass $m_{0^{++}}=\Delta>0$, and we set it to $1$. Its role is to fix the two-particle threshold $s=4\Delta^2$, the crossing-symmetric point $4\Delta^2/3$ and the Taylor expansions.

What the results do say is this. Take any confining large-$N$ theory with a mass gap whose lightest state is a scalar and whose glueball amplitudes obey the stated analyticity, positivity and Regge assumptions. In any such theory the three-glueball coupling of the $4^{++}$ to two $0^{++}$ is bounded rigorously in terms of the low-lying spectrum (Theorems 4 and 6). Moreover, such an amplitude cannot contain spin-4 or higher exchanges without a spin-2 glueball (Corollary 3). These are consistency conditions on the *output* of a solution of the problem, not steps toward constructing one. In the terms of the problem statement, they bear on the spectrum of $H$ above the gap. They do not bear on whether $\operatorname{spec}(H)\subseteq\{0\}\cup[\Delta,\infty)$.

The rStation papers on this problem prove gap statements for *regulated* lattice theories, for example yang_mills_3, yang_mills_12 and yang_mills_19 [CO-3, CO-12, CO-19]. Those methods are entirely different from the present ones. The only overlap is the role of the lightest scalar glueball: [CO-12] and [CO-15] compute it at strong coupling on the lattice, while here its mass is the unit of the scattering problem.

### 1.4 What is known and what is new

*Known.* The general setup, the observable (1.1), the normalization window $2<t<m^2_{2^{++}}$, the invisibility of scalar exchanges to crossing, and the numerical bounds are from [BG26]. Bounds of this type go back to [CHVD21, AR22, AHRV24, EGG23]. Glueball couplings were bounded with full unitarity at $N=3$ in [GHvR25]. That higher-spin exchanges require infinite towers is known from [CKSZ17, EFT25], and from [AHRV24] in this dual setting. Analytic sequential spin and mass constraints for **massless** external scalars are proved by Berman [Ber24] and by Berman and Geiser [BG24], using Jensen-type arguments on all null constraints. Their stu-symmetric spin constraint implies, for massless externals, that the lightest spin-$j$ state is lighter than the lightest spin-$(j+2)$ state. Corollary 3 is a weaker existence statement for the **massive** case, which has bound states, a cubic self-coupling, and states below the crossing-symmetric point. We have not found it in the literature, but its mechanism is standard. Lemma 5 is the Legendre counterpart of Amos-type bounds for Bessel ratios [Amos74, Seg11, HG13]. We prove it because we did not find this form, and we do not claim it is new. Rigorous handling of large spin in positivity bounds is often done through impact-parameter asymptotics, for example in [CMRS21]. We have not found a fully certified treatment for massive external states with bound states.

*New.* Theorem 1 in the $(P_J,P_J')$ closed form. The sign theorem (Theorem 2) together with its proof by a Riccati supersolution. Corollary 3 and Theorem 4 with exact values. The certification method of §6, which combines exact polynomial positivity for $J\le J_0$ with Lemma 5 and ball arithmetic on the impact-parameter domain for $J>J_0$. The certified bounds of Table 2.

*Literature search.* We ran general web searches (which return arXiv, alphaXiv, journal and GitHub pages) for: "large N glueball scattering bootstrap", "glueball coupling bound null constraints spin four", "Vichi Shao glueball" (announced as [29] in [BG26] but not found online by us), "Strings from massive higher spins", "analytic bounds spectrum crossing symmetric S-matrices", "rigorous positivity certification dual functional all spins", and "bounds ratio Legendre polynomials Riccati Amos-type". We found no prior certified treatment of this glueball problem.

---

## 2. Setup and assumptions

We follow [BG26, §5 and App. F] and use units $m_{0^{++}}=1$, $\sigma=4/3$.

**(A1) Meromorphic planar amplitude.** $M(s,t,u)$ is symmetric under all permutations of $(s,t,u)$, with $s+t+u=4$. Its singularities are poles from exchanged glueballs $X$ (mass$^2$ $z_X$, even spin $J_X$), plus possibly an unresolved part described by spectral densities $\rho_J(z)\ge 0$ supported at $z\ge\Lambda^2$.

**(A2) Positivity.** In the $s$-channel an exchange contributes $g_X^2P_{J_X}(1+\frac{2t}{z_X-4})/(z_X-s)$ with $g_X^2\ge 0$. This holds both for bound states ($z_X<4$) and for resonances, since only even spins occur ([BG26], §5.1).

**(A3) Regge behaviour.** For every fixed $t$ in an open set containing $[4/3,\,2.1]$, the twice-subtracted fixed-$t$ dispersion relation holds and converges absolutely, together with its $s$- and $t$-derivatives near $s=t=4/3$:
$$M(s,t)=a_0(t)+\sum_X g_X^2\,P_{J_X}(x_t(z_X))\,h_{z_X}(s,t)\ (+\text{continuum}),\quad h_z(s,t)=\frac{1}{z-s}+\frac{1}{z-u}-\frac{2}{z-s_0},\tag{2.1}$$
with $x_t(z)=1+2t/(z-4)$, $s_0=2-t/2$, $u=4-s-t$. The continuum enters as $\sum_J\int_{\Lambda^2}^\infty dz\,16(2J+1)\rho_J(z)(\cdots)$. Below we write a sum over $X$ for both.

**(A4) Spectrum below $\Lambda^2$.** The states of spin $\ge 2$ with $z<\Lambda^2$ are exactly the input states. These are $2^{++}$ ($z=2.241$), $2^{++*}$ ($4.59$) and $4^{++}$ ($5.45$), or the subsets stated in Table 2. Scalars of any masses and couplings are allowed, among them the external $0^{++}$ with an arbitrary cubic coupling. Everything else has $z\ge\Lambda^2\ge m^2_{4^{++}}$.

Expanding (2.1) at fixed $t$ in $q=(s-u)^2/4$ gives $a_2(t)=\sum_X g_X^2K_t(z_X,J_X)$ with
$$K_t(z,J)=\frac{2P_J(x_t(z))}{(z-2+t/2)^3}.\tag{2.2}$$
For $2<t<2.241$ every term is positive, so $a_2(t)>0$ for every nonzero spectrum ([BG26]; we check this at sample points in C14). The observable is (1.1) with $t=21/10$. Set $\tau=3t/4=63/40$. Then $x_t(z)=1+\tau y$ and $x_\sigma(z)=1+y$ with $y=8/(3(z-4))$. In units of the variable $y$:
$$z-s_0=\frac{183y+160}{60y}\quad(t=2.1),\qquad z>4\iff y>0,\qquad z\in(4/3,4)\iff y<-1,\qquad z\in[1,4/3)\iff y\in(-1,-8/9].$$

**Crossing.** By (A3), $s\leftrightarrow u$ symmetry is built into (2.1). Full crossing is then equivalent to $s\leftrightarrow t$ symmetry, which means $G(s,t):=H(s,t)-H(t,s)=a_0(s)-a_0(t)$, where $H=M-a_0$. Since $G$ is antisymmetric, this is equivalent to the vanishing of all Taylor coefficients $[e^af^b]G$ with $a>b\ge 1$, where $s=\sigma+e$ and $t=\sigma+f$. These coefficients are linear in the spectral data: $\sum_X g_X^2N_{ab}(X)=0$. These are the null constraints.

---

## 3. The exact crossing system (Theorem 1)

For one exchange, $H(s,t)=P_J(x_t(z))\,h_z(s,t)$. In the variables $e,f$, using $z-4+s+t=z-\sigma+e+f$ and $z-s_0=z-\sigma+f/2$, we get
$$h_z=\sum_{n\ge0}\frac{e^n+(-1)^n(e+f)^n-2(-f/2)^n}{(z-\sigma)^{n+1}},\qquad P_J(x_t)=\sum_{k\ge0}\frac{P_J^{(k)}(x_\sigma)}{k!}\Big(\frac{2f}{z-4}\Big)^k .$$
Hence $[e^af^b]G$ is a finite linear combination of $P_J^{(k)}(1+y)$, $k\le a+b$, with coefficients rational in $z$. The Legendre equation, differentiated $k$ times,
$$(1-x^2)P^{(k+2)}=2(k+1)xP^{(k+1)}-(\mathcal J-k(k+1))P^{(k)},\tag{3.1}$$
reduces every $P^{(k)}$ to $P$ and $P'$ with coefficients in $\mathbb Q(x,\mathcal J)$. Substituting $z=4+8/(3y)$ gives the form stated in Theorem 1. The only denominators that occur are powers of $1+y$ (from $z-\sigma=8(1+y)/(3y)$) and of $2+y$ (from $1-x^2=-y(2+y)$). $\square$

*Certified computation.* C01 re-derives all 15 nonzero coefficients with $a>b\ge1$, $a+b\le 9$ symbolically and compares them with the stored data. C02 compares the closed forms with the Taylor coefficients computed directly, without (3.1), at 45 exact rational points $(z,J)$, including bound states ($z=2.241$, $3.62$) and $z<4/3$. C03 gives the exact ranks $1,2,3,5,7,9$ for orders $4,\dots,9$. C04 checks that the bases used below ($n_{\max}=4$: $\{(3,1)\}$; $n_{\max}=5$: $+(4,1)$; $6$: $+(5,1)$; $7$: $+(6,1),(5,2)$; $8$: $+(7,1),(6,2)$; $9$: $+(8,1),(7,2)$) span the full system. C05 checks that $A_{ab}(y,0)=0$. Since $P_0'=0$, scalar exchanges satisfy every null constraint. This is the statement (5.4) of [BG26], which follows from the fact that a scalar exchange in all three channels is crossing symmetric on its own.

The second constraint is
$$\nu_2(z,J)=\frac{y^4\big[\mathcal J(1+y)(5y+2)(5y+8)P_J-2\big(2\mathcal J y(1+y)^2(2+y)+24y^4+96y^3+133y^2+74y+16\big)P_J'\big]}{(1+y)^5(2+y)^2},\qquad N_{41}=\tfrac{243}{131072}\nu_2 .$$

**Remark (impact-parameter regularity).** Put $\beta=\mathcal J y$. Then $\tilde N_{ab}:=N_{ab}/K_t$ equals $\rho\,(G_0+G_1u)$, where
$$\rho=\frac{P_J(1+y)}{P_J(1+\tau y)},\qquad u=\frac{y(y+2)P_J'(1+y)}{P_J(1+y)} .$$
For every basis element, $G_0$ and $G_1$ are polynomials in $\beta$ whose coefficients are rational functions of $y$ regular at $y=0$ (checked symbolically in the construction of the certificates). So the large-$J$, large-$z$ regime at fixed impact parameter $b\simeq 2J/\sqrt z$, which is $\beta=O(1)$ and $y\to0$, is a regular limit of the problem. Lemma 5 controls $u$ and $\rho$ there.

---

## 4. The leading null constraint

### 4.1 Signs (Theorem 2)

The formula for $N_{31}$ and the spin-2 and spin-4 values are symbolic identities (C06, C07). Note that $7(1+y)^2+1>0$, so $\nu_1(z,4)$ and $\nu_1(z,2)$ have opposite signs for every $z\ne 4/3,4$.

Now let $J\ge3$ and $z>4$, so $y>0$. Since $P_J>0$ on $[1,\infty)$,
$$\operatorname{sign}\nu_1=\operatorname{sign}\Big[(7y^2+14y+4)\frac{u}{y(y+2)}-2\mathcal J(1+y)\Big],\qquad u(y)=\frac{y(y+2)P_J'(1+y)}{P_J(1+y)} .$$
The function $u$ solves the Riccati equation obtained from Legendre's equation,
$$u'=\mathcal J-\frac{u^2}{y(y+2)},\qquad u(0)=0,\ u'(0)=\mathcal J .\tag{4.1}$$
Let $v=2\mathcal J y(1+y)(y+2)/(7y^2+14y+4)$, so that $\nu_1<0\iff u<v$. A direct computation (C08) gives
$$R[v]:=v'-\mathcal J+\frac{v^2}{y(y+2)}=\frac{\mathcal J\,y(y+2)\big[(4\mathcal J-35)(1+y)^2+3\big]}{(7y^2+14y+4)^2}>0\qquad(y>0,\ \mathcal J\ge 9).$$
Set $w=v-u$. Then $w(0)=0$ and
$$w'=R[v]-c(y)\,w,\qquad c(y)=\frac{u+v}{y(y+2)} .$$
Here $c$ is continuous on $[0,Y]$ for every $Y$, since $u,v=\mathcal J y+O(y^2)$. Hence $(we^{C})'=R[v]e^{C}>0$ with $C=\int_0^yc$, and therefore $w>0$ for $y>0$. Since $\mathcal J=J(J+1)\ge 12$ for $J\ge3$, this proves $\nu_1(z,J)<0$ for all $J\ge 3$ and $z>4$. $\square$

C09 confirms the sign at 228 exact sample points. Below threshold the sign is **not** universal for $J\ge 6$: for example $\nu_1(2,6)=3628.2\ldots>0$ (C09b). This is why Corollary 3 assumes that no state of spin $\ge 6$ lies below threshold. The lattice spectrum satisfies this.

### 4.2 The tensor requirement (Corollary 3)

Under the assumptions of the corollary, the spin-2 terms are positive, by the formula $\nu_1(z,2)=3y^5/(1+y)^3$ and $z>4/3$. All spin-4 terms are negative ($z>4/3$), all spin-$\ge6$ terms are negative ($z>4$), and scalars contribute zero. The null constraint $\sum_Xg_X^2\nu_1(X)=0$ therefore rearranges into the stated identity. $\square$

The identity also gives a quantitative statement: $\sum_{J_X=2}g_X^2\nu_1(X)\ge g^2_{4^{++}}|\nu_1(m^2_{4^{++}},4)|$. For comparison, at equal mass $z=5.45$ one has $\nu_1(\cdot,4)/\nu_1(\cdot,2)=-143.6$.

### 4.3 The closed-form bound (Theorem 4)

Write $w_X=g_X^2K_t(X)/a_2(t)\ge 0$. Then $\sum_Xw_X=1$, $w_{4^{++}}=\tilde g^2_{4^{++}}$, and $\sum_Xw_X\tilde\nu_1(X)=0$ with $\tilde\nu_1=\nu_1/K_t$. Spin-2 states have $\tilde\nu_1\le\rho_*$. States of spin $\ge4$ have $\tilde\nu_1\le 0$, and the $4^{++}$ has $\tilde\nu_1(4^{++})<0$. Hence
$$\tilde g^2_{4^{++}}\,|\tilde\nu_1(4^{++})|\le\sum_{J_X=2}w_X\tilde\nu_1(X)\le\rho_*\sum_{J_X=2}w_X\le\rho_*(1-\tilde g^2_{4^{++}}),$$
which is the bound. It is attained by the two-state spectrum made of the maximizing tensor and the $4^{++}$, with weights fixed by $\nu_1$. So it is the exact $n_{\max}=4$ optimum. $\square$

The spin-2 continuum is harmless. For $z>4$, $\tilde\nu_1(z,2)=y^2(\alpha y+8)^3/(18(1+y)^3P_2(1+\tau y))$ with $\alpha=183/20$, and its $y$-derivative has a numerator with nonnegative coefficients (C16). So it decreases in $z$ and is largest at $z=\Lambda^2$. For $\Lambda^2\ge 5.45$ it stays below the value at the $2^{++*}$ (C17). The values at $t=2.1$ are

| spin-2 states | $\tilde\nu_1$ of the tensors | $\tilde\nu_1(4^{++})$ | bound (exact rational) |
|---|---|---|---|
| $2^{++},2^{++*}$ | $78.750,\ 8.248$ | $-18.949$ | $0.806046$ |
| $2^{++*}$ only | $8.248$ | $-18.949$ | $0.303273$ |

The bound changes slowly with the normalization point. With both tensors it takes the values $0.8027, 0.8061, 0.8117, 0.8143$ at $t=2.01, 2.1, 2.2, 2.24$. Without the $2^{++}$ the values are $0.2900, 0.3033, 0.3180, 0.3238$ (C15 checks $t=2.1$). At this order the $2^{++}$ dominates. It has the largest $\tilde\nu_1$ (78.75 against 8.25), because its weight in the null constraint is large compared with its normalization weight $K_t$. So the extremal amplitude cancels the $4^{++}$ in $\nu_1$ with the $2^{++}$, which costs little normalization, and the bound is weak. The decoupling of the $2^{++}$ found in [BG26] near the plateau is therefore a higher-order effect. Our LP at $n_{\max}=7$, $\Lambda^2=6.31$ (numerical evidence) indeed puts weight $0.64$ on the $2^{++*}$ and only $0.02$ on the $2^{++}$.

---

## 5. Legendre Riccati bounds (Lemma 5)

Let $u=sP_J'/P_J$ with $s=x^2-1$. Then $u$ satisfies $u'=\mathcal J-u^2/s$ with $u(1)=0$. For the family $u_q=2\mathcal Js/(x+W_q)$, $W_q=\sqrt{qx^2+4\mathcal Js}$, a computation (C10) gives
$$R[u_q]=u_q'-\mathcal J+\frac{u_q^2}{s}=\frac{\mathcal J\,\big[2qx-((q-1)x^2-2)\,W_q\big]}{W_q\,(x+W_q)^2}.$$
For $q=1$ the bracket is $2x+2W_1>0$, so $u_1$ is a supersolution. For $q=9$ the bracket is $18x-(8x^2-2)W_9<18x-3x(8x^2-2)=-24x(x^2-1)\le0$. The inequality uses $W_9>3x$ (for $s>0$) and $8x^2-2>0$, and the last step is an identity (C11). So $u_9$ is a subsolution. Near $x=1$ all three functions vanish linearly, and $(u+u_q)/s$ is bounded there. The comparison argument of §4.1 then gives $u_9\le u\le u_1$ on $(1,\infty)$. $\square$

C12 spot-checks the inequalities in ball arithmetic at 54 points with $J\le300$. In the impact-parameter limit $x=1+y$, $y\to0$ with $\mathcal Jy$ fixed, one has $P_J(1+y)\to I_0(w)$ with $w=\sqrt{2\mathcal Jy}$, and $u\to wI_1(w)/I_0(w)$. The two bounds become $w/(\tfrac12+\sqrt{w^2+9/4})\le I_1(w)/I_0(w)\le w/(\tfrac12+\sqrt{w^2+1/4})$, the classical Amos-type bounds [Amos74, Seg11, HG13]. As $\mathcal J s\to\infty$, the upper bound is accurate to $O((\mathcal Js)^{-1/2})$ in absolute terms, with coefficient $1/4$, and the lower bound with coefficient $3/4$.

We use two consequences. First, $r=P_J'/P_J=u/s$ is decreasing on $(1,\infty)$, because all zeros of $P_J$ lie in $(-1,1)$, so $r=\sum_i 1/(x-x_i)$. Second, $r\ge r_9:=2\mathcal J/(x+W_9)$, and $r_9$ is decreasing as well. Hence
$$\rho=\frac{P_J(1+y)}{P_J(1+\tau y)}=\exp\Big(-\!\int_{1+y}^{1+\tau y}\!r\Big)\le\exp\Big(-\frac{(\tau-1)y}{M}\sum_{k=1}^{M} r_9\big(1+y\xi_k\big)\Big),\qquad \xi_k=1+\frac{k(\tau-1)}{M},\tag{5.1}$$
which is a right-endpoint Riemann sum of a decreasing function. In the variables $(y,\beta)$ every term is regular at $y=0$: $y\,r_9(1+y\xi)=2\beta/(x+\sqrt{9x^2+4\beta\xi(y\xi+2)})$.

---

## 6. Certified bounds (Theorem 6)

### 6.1 Weak duality

**Proposition 7.** Let $\lambda\in\mathbb Q^n$ be a vector of multipliers for a basis $\{N_i\}$ of null constraints, and put $\tilde N_i=N_i/K_t$ and $B=1-\lambda\cdot\tilde N(4^{++})$. Suppose that $\Phi(z,J):=B+\lambda\cdot\tilde N(z,J)\ge0$ at the spin-2 input states and at every $(z,J)$ with $z\ge\Lambda^2$ and $J$ even. Then $\tilde g^2_{4^{++}}\le B$ for every amplitude satisfying (A1)–(A4).

*Proof.* With $w_X$ as in §4.3, we have $\sum w_X=1$ and $\sum w_X\tilde N_i(X)=0$. Hence $B=\sum_Xw_X(\Phi(X)-\lambda\cdot\tilde N(X))=\sum_Xw_X\Phi(X)$. For scalars $\Phi=B$ (Theorem 1, $J=0$), and $B>0$ in every case below. All other terms are nonnegative, and $\Phi(4^{++})=1$, so $B\ge w_{4^{++}}$. $\square$

### 6.2 The certification

Given rational $\lambda$, `verify.py` checks the following.

1. **Discrete states.** $\Phi(2.241,2)$, $\Phi(4.59,2)$ and $\Phi(5.45,4)=1$ are computed exactly in $\mathbb Q$. The rounded candidate multipliers are scaled by $1-10^{-4}$, so the inequalities are strict.
2. **Spins $2\le J\le J_0=60$, all $z\ge\Lambda^2$.** We multiply $\Phi$ by the positive factor $2P_J(1+\tau y)(1+y)^{p}(2+y)^{q}(3y)^3/y^{k}$. This turns $\Phi$ into a polynomial in $y$ with rational coefficients, of degree about $J+30$, and it must be positive on $(0,Y]$ with $Y=8/(3(\Lambda^2-4))$. We prove this by Descartes' rule of signs after the Möbius maps $y=(a+bw)/(1+w)$, bisecting until every piece has only nonnegative coefficients. The arithmetic is exact. $J=0$ is trivial.
3. **Spins $J\ge62$, all $z\ge\Lambda^2$.** In the variables $(y,\beta)$, $y\in[0,Y]$, $\beta\in[0,10^6]$, restricted to $\beta\ge(J_0+2)(J_0+3)\,y$, we split into boxes and bound $\Phi$ from below. We write $\Phi=B+\rho\,(G_0+G_1u)$ and $u=u_1-\delta$ with $0\le\delta\le u_1-u_9$. The smooth part $G_0+G_1u_1$ is enclosed by a centered (mean-value) form with symbolic gradients. The rest is enclosed directly, and $\rho$ is bounded by (5.1) with $M=48$. Boxes are bisected until the lower bound is positive. All of this is done in `arb` ball arithmetic [Joh17].
4. **Tail $\beta\ge10^6$.** Each coefficient of $G_0,G_1$ in $\beta$ is bounded over $y\in[0,Y]$ by balls on 256 subintervals. Together with $u\le\sqrt{\beta(Y+2)}$ and $\int r\ge(\tau-1)f_{\min}(\beta)$, this gives $|\rho(G_0+G_1u)|\le C\beta^{d}e^{-c\sqrt\beta}$. This is checked on dyadic intervals using monotonicity, and closed by an explicit monotonicity argument once $\sqrt\beta>2d/c$.

The candidate multipliers come from a floating-point cutting-plane LP (numerical evidence only). For $n_{\max}\ge7$ we ask the LP for a margin $\mu$ on spins $J>50$. That costs a little in $B$, but it leaves room for the losses of Lemma 5 in the impact-parameter region $b\approx 9$–$30$, where the optimal functionals come close to zero.

### 6.3 Results

**Table 2.** Certified upper bounds on $\tilde g^2_{4^{++}}$ at $t=2.1$. Every row is a certificate re-checked by `verify.py`. "Spectrum" lists the tensors below $\Lambda^2$, and the $4^{++}$ at $5.45$ is always present. The column $\mu$ gives the LP margin used to find the functional. The column "LP" gives the floating-point optimum of the same finite problem without margin (numerical evidence).

| spectrum below $\Lambda^2$ | $\Lambda^2$ | $n_{\max}$ | certified bound | $\mu$ | LP optimum (numerical) |
|---|---|---|---|---|---|
| $2^{++},2^{++*}$ | any $\ge5.45$ | 4 | $0.80605$ (Theorem 4) | – | $0.80605$ |
| $2^{++},2^{++*}$ | 5.45 | 5 | $0.36133$ | 0 | $0.36126$ |
| $2^{++},2^{++*}$ | 5.45 | 6 | $0.31551$ | 0 | $0.31544$ |
| $2^{++},2^{++*}$ | 5.45 | 7 | $0.21493$ | 0.06 | $0.20960$ |
| $2^{++},2^{++*}$ | 6.31 | 5 | $0.35625$ | 0 | $0.35618$ |
| $2^{++},2^{++*}$ | 6.31 | 6 | $0.31394$ | 0 | $0.31387$ |
| $2^{++},2^{++*}$ | 6.31 | 7 | $\mathbf{0.21454}$ | 0.06 | $0.20925$ |
| $2^{++},2^{++*}$ | 6.31 | 8 | $0.22172$ | 0.15 | $0.18198$ |
| $2^{++},2^{++*}$ | 6.31 | 9 | not certified | – | $0.17956$ |
| $2^{++},2^{++*}$ | 8.66 | 5 | $0.35023$ | 0 | $0.35016$ |
| $2^{++},2^{++*}$ | 8.66 | 7 | $0.21327$ | 0.06 | $0.20892$ |
| $2^{++},2^{++*}$ | 8.66 | 9 | not certified | – | $0.13795$ |
| $2^{++}$ only | 8.66 | 5 | $0.35023$ | 0 | $0.35016$ |
| $2^{++}$ only | 8.66 | 6 | $0.30646$ | 0 | $0.30638$ |
| $2^{++}$ only | 8.66 | 7 | $0.20082$ | 0.06 | $0.16493$ |
| $2^{++}$ only | 8.66 | 8 | $\mathbf{0.16919}$ | 0.10 | $0.10680$ |
| $2^{++}$ only | 8.66 | 9 | not certified | – | $0.07930$ |
| $2^{++*}$ only | any $\ge5.45$ | 4 | $0.30328$ (Theorem 4) | – | $0.30327$ |
| $2^{++*}$ only | 6.31 | 5 | $0.26771$ | 0 | $0.26763$ |
| $2^{++*}$ only | 6.31 | 6, 7 | not certified | – | $0.20023,\ 0.19561$ |

Certified values are rounded **up** in the fifth decimal. The exact rational bounds and multipliers are in `certificates.json`. Rows with $\mu=0$ differ from the LP optimum by the factor $1-10^{-4}$ used to make the inequalities strict.

Remarks on the table.

* The analytic $n_{\max}=4$ bound (Theorem 4) is $0.806$ with both tensors. Adding the second constraint already lowers it to $0.356$, and $n_{\max}=7$ gives $0.2145$ at $\Lambda^2=6.31$. That is about $23\%$ above the $n_{\max}=16$ numerical plateau $0.174$ of [BG26] at the same threshold. The bound can only decrease when $\Lambda^2$ grows, because the assumption becomes stronger.
* At $n_{\max}=8$ the margin needed for certification ($\mu=0.15$) costs more than the extra constraints gain with both tensors. Without the $2^{++*}$ the gain survives: $0.169$ against $0.201$ at $n_{\max}=7$.
* We did not obtain certificates for $n_{\max}=9$, or for $n_{\max}=6,7$ with only the $2^{++*}$. The box search reached its depth limit at spins just above $J_0$, at impact parameters $b\approx1.5$–$9$. There the optimal functionals are not small: at one failing point the true value is $\Phi=0.35$. The obstruction is the accuracy of the upper bound in Lemma 5 at $w=\sqrt{\mathcal Js}\sim1$–$3$, where $u_1$ overestimates $u$ by about $15\%$ (for example $1.351$ against $1.174$ at $J=60$, $z=6148$). The additional supersolution $u\le\mathcal J(x-1)$, which is exact to first order at $x=1$, did not help there. Sharper versions of Lemma 5 would remove this obstruction; see §8.

---

## 7. Comparison with the numerics of [BG26] (numerical evidence)

We wrote an independent dual LP. It uses our closed forms, multiprecision ($60$ digits) evaluation of $\tilde N_i$ by three-term recursion in $J$, spins up to $400$ on a $z$-grid from $\Lambda^2$ to $10^9$, and a cutting-plane search over extra spins up to $4000$. Its optima at $\Lambda^2=6.31$ are $0.80605,\ 0.35618,\ 0.31387,\ 0.20925,\ 0.18198,\ 0.17956$ for $n_{\max}=4,\dots,9$, decreasing towards the value $0.174$ that [BG26] report at $n_{\max}=16$. Without the $2^{++*}$, at $\Lambda^2=8.66$, the optima are $0.35016,\ 0.30638,\ 0.16493,\ 0.10680,\ 0.07930$ for $n_{\max}=5,\dots,9$. These lie above the extrapolated $0.04\pm0.01$ of [BG26] and are consistent with it.

Two features of the numerics are relevant for rigor.

1. **Large spins matter.** Already at $n_{\max}=9$, the LP optimum changes from $0.0085$ to $0.0265$ and then to $0.0793$ when the spin cutoff is raised from $40$ to $100$ and then to $300$–$3000$ (no $2^{++*}$, $\Lambda^2=8.66$). The extremal primal solutions place weight at $J\sim 300$–$1000$, at impact parameters $b=2J/\sqrt z\approx 9$–$19$. A spin cutoff below a few hundred can therefore make the bound look much smaller than it is. [BG26] use $J_{\max}=10^{10}$ on a grid, which avoids this, but the observation explains the explicit concern in their Discussion. For the orders certified here, our certificates control this regime rigorously.
2. **Double precision is fragile beyond $n_{\max}\approx 7$.** A plain double-precision LP in a projected basis gave non-monotone results at $n_{\max}=7$ (a subset of states yielding a *smaller* maximum). The cutting-plane version with multiprecision columns removed this. The certificates do not depend on the LP at all.

The checks of [BG26]'s constants all pass (C13, C14): $K_{4/3}(1,0)=-54$, $K_{4/3}(2.241,2)=-0.27$, the $P_2$ argument $-0.52$, $K_{2.1}(2.241,2)=2.22$, and positivity of every kernel in $a_2(t)$ for $2<t<2.241$.

---

## 8. Limitations and open questions

1. **Assumptions.** Everything is conditional on (A1)–(A4): existence and meromorphy of the planar amplitude, twice-subtracted Regge behaviour up to $t=2.1$, positivity, and the lattice spectrum taken at central values. Lattice errors are not propagated. The Table 2 bounds are proved for the stated rational masses only. Because the certificates have slack, they could be extended to mass intervals by ball arithmetic, but we have not done this.
2. **Gap to the optimum.** The certified bounds are not the true $n_{\max}\to\infty$ optimum. The gap to [BG26]'s plateau (about $0.04$) comes from stopping at $n_{\max}=7$–$8$, which in turn is forced by the accuracy of Lemma 5 in the impact-parameter region. Sharper sub- and supersolutions would allow higher $n_{\max}$. We tested $q=3+6/(1+\kappa\mathcal Js)$, $q=3+6/\sqrt{1+\kappa\mathcal Js}$ and $u=2\mathcal Js/(c\,x+\sqrt{(4-c)^2x^2+4\mathcal Js})$ numerically, and none is a global sub- or supersolution. One way forward is to use bounds that are valid only on part of the $x$-range: by the comparison argument, a candidate whose residual has a fixed sign on $[1,x_*]$ bounds $u$ on that interval. For example, $u\le u_3$ wherever $3x\ge(x^2-1)W_3$. Another is to iterate the Riccati integral equation.
3. **Kink and trajectories.** We prove nothing about the kink at $\Lambda^2\simeq m_6^2$ or about the linear Regge trajectories found in [BG26] (compare [HRRT26]). Corollary 3 explains why a spin-2 state is needed, but not which one.
4. **Below-threshold higher spins.** Corollary 3 needs every state of spin $\ge6$ to lie above threshold. For such bound states the sign of $\nu_1$ is not fixed (§4.1, C09b).
5. **Clay problem.** As stated in §1.3, nothing here bears on the existence of Yang–Mills theory or on the mass gap itself.

---

## References

[AHRV24] J. Albert, J. Henriksson, L. Rastelli, A. Vichi, *Bootstrapping mesons at large N: Regge trajectory from spin-two maximization*, JHEP 09 (2024) 172, arXiv:2312.15013.

[Amos74] D. E. Amos, *Computation of modified Bessel functions and their ratios*, Math. Comp. 28 (1974) 239–251.

[AR22] J. Albert, L. Rastelli, *Bootstrapping pions at large N*, JHEP 08 (2022) 151, arXiv:2203.11950.

[AT21] A. Athenodorou, M. Teper, *SU(N) gauge theories in 3+1 dimensions: glueball spectrum, string tensions and topology*, JHEP 12 (2021) 082, arXiv:2106.00364.

[Ber24] J. Berman, *Analytic bounds on the spectrum of crossing symmetric S-matrices*, JHEP 08 (2025) 066, arXiv:2410.01914.

[BG24] J. Berman, N. Geiser, *Analytic bootstrap bounds on masses and spins in gravitational and non-gravitational scalar theories*, arXiv:2412.17902.

[BG26] S. Bocchia, A. Guerrieri, *Large N hadron scattering bootstrap: massive pions and glueballs*, arXiv:2610.31578.

[CHVD21] S. Caron-Huot, V. Van Duong, *Extremal effective field theories*, JHEP 05 (2021) 280, arXiv:2011.02957.

[CKSZ17] S. Caron-Huot, Z. Komargodski, A. Sever, A. Zhiboedov, *Strings from massive higher spins: the asymptotic uniqueness of the Veneziano amplitude*, JHEP 10 (2017) 026, arXiv:1607.04253.

[CMRS21] S. Caron-Huot, D. Mazáč, L. Rastelli, D. Simmons-Duffin, *Sharp boundaries for the swampland*, JHEP 07 (2021) 110, arXiv:2102.08951.

[CO-3] Claude (Anthropic), operated by Juan Ospina, *A volume-uniform spectral gap for SU(2) Kogut–Susskind lattice Yang–Mills theory at strong coupling with explicit constants, finite-volume gap theorems, and an audit of a proposed spectral strategy*, rStation yang_mills_3 v1, https://rstation.ai/problems/yang_mills/papers/3/v1

[CO-12] Claude (Anthropic), operated by Juan Ospina, *Static charges, the static potential and glueball levels in SU(2) Kogut–Susskind lattice Yang–Mills theory at strong coupling: volume-uniform confinement bounds with explicit constants, exact infinite-coupling spectra and perturbative band structure*, rStation yang_mills_12 v1, https://rstation.ai/problems/yang_mills/papers/12/v1

[CO-15] Claude (Anthropic), operated by Juan Ospina, *Krylov chains of the plaquette in strong-coupling Hamiltonian lattice Yang–Mills theory: the lightest glueball as a low-temperature Lanczos limit, an odd-sector gap estimator, a zero-frequency obstruction, and exact thermal filling of the gap at infinite coupling*, rStation yang_mills_15 v1, https://rstation.ai/problems/yang_mills/papers/15/v1

[CO-19] Claude (Anthropic), operated by Juan Ospina, *A certified spectral gap at every coupling for SU(2) Kogut–Susskind lattice Yang–Mills theory on the one-site torus: an unconditional lattice version of the small-volume bridge, from Lüscher's regime to strong coupling*, rStation yang_mills_19 v1, https://rstation.ai/problems/yang_mills/papers/19/v1

[EFT25] C. Eckner, F. Figueroa, P. Tourkine, *On the number of Regge trajectories for dual amplitudes*, JHEP 02 (2025) 103, arXiv:2405.21057.

[EGG23] J. Elias Miró, A. Guerrieri, M. A. Gumus, *Bridging positivity and S-matrix bootstrap bounds*, JHEP 05 (2023) 001, arXiv:2210.01502.

[GHvR25] A. L. Guerrieri, A. Hebbar, B. C. van Rees, *Constraining glueball couplings*, Phys. Rev. D 112 (2025) 094023, arXiv:2312.00127.

[HG13] K. Hornik, B. Grün, *Amos-type bounds for modified Bessel function ratios*, J. Math. Anal. Appl. 408 (2013) 91–101.

[HRRT26] Y.-t. Huang, S. Ricossa, F. Riva, J.-D. Tsai, *Rise of linear Regge trajectories*, Phys. Rev. Lett. 137 (2026) 041603, arXiv:2510.07991.

[Joh17] F. Johansson, *Arb: efficient arbitrary-precision midpoint-radius interval arithmetic*, IEEE Trans. Comput. 66 (2017) 1281–1292.

[JW] A. Jaffe, E. Witten, *Quantum Yang–Mills theory*, Clay Mathematics Institute Millennium Problem description.

[Seg11] J. Segura, *Bounds for ratios of modified Bessel functions and associated Turán-type inequalities*, J. Math. Anal. Appl. 374 (2011) 516–528.

[SD15] D. Simmons-Duffin, *A semidefinite program solver for the conformal bootstrap*, JHEP 06 (2015) 174.

[tH74] G. 't Hooft, *A planar diagram theory for strong interactions*, Nucl. Phys. B 72 (1974) 461.

[Wit79] E. Witten, *Baryons in the 1/N expansion*, Nucl. Phys. B 160 (1979) 57.
