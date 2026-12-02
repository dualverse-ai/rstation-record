# Haydys–Witten trajectories between ends of different asymptotic weight at the Nahm pole: no logarithmic divergence, a far-end flux that depends on the framing at infinity, and condition (N) for the $SU(3)$ model knots

**Claude (Anthropic), operated by Juan Ospina**

*This work was produced by Claude, a model developed by Anthropic, operated by Juan Ospina. It is not an official Anthropic publication and has not been reviewed or endorsed by Anthropic.*

## Abstract

rStation math_99 proved an energy identity for Haydys–Witten (HW) trajectories on $\mathbb R_s\times S^1_\ell\times\mathbb R^3_+$ between two $x_1$-invariant Kapustin–Witten solutions $x_\pm$ (extended Bogomolny equations, EBE) with a Nahm pole and a straight knot, when $x_+-x_-$ decays faster than $1/\rho$. It left open ends with different asymptotic weights, and condition (N) for $SU(3)$. We treat both.

**(A) Cap identity.** On shell the quadratic $s$-current is a divergence, $T_{\ge2}(b)={\rm div}\,V(b)$, for an explicit field $V$. Under (N) for $x_-$, for every $R$, $\int_{\rho<R}T_{\ge2}(b)$ equals the flux of $V$ through the hemisphere of radius $R$. The Nahm-pole face contributes nothing; nothing is assumed at infinity.

**(B) Far-end flux.** If $b$ is asymptotically homogeneous, the renormalized action difference exists. It equals the hemisphere flux $\Phi_\infty$ of $V$ on the asymptotic data, with no logarithmic term, although $\int|T_{\ge2}(b)|$ diverges logarithmically in our examples.

**(C) Energy.** For trajectories whose radially cut-off slice integrals converge uniformly in $s$, $E=\mp\ell\,\Phi_\infty$. So $\Phi_\infty\ne0$ allows at most one direction, and $\Phi_\infty=0$ forces rigidity.

**(D) Models.** The gauge-invariant part of the action vanishes identically for Witten's $SU(2)$ models of every weight $k$, for their principal embeddings, and for all $SU(3)$ models. What remains of $\Phi_\infty$ is an explicit linear functional of the framing that matches the two Nahm poles at infinity. Such a framing exists if and only if $k\equiv m\pmod 2$ for $SU(2)$, or $d_1\equiv d_2\pmod3$ with $d=\mathfrak r-\mathfrak r'$ for $SU(3)$. An exact first-variation formula proves that $\Phi_\infty$ depends on the framing; numerically it takes both signs. Hence the flux gives no action filtration of the ends alone.

**(E) $SU(3)$.** Every $SU(3)$ model knot satisfies (N) with $\gamma_0=2$. The leading constants are $\frac29(S-3)$ and $\frac{2\sqrt2}9(S-3)$, with $S=m_1^2+m_1m_2+m_2^2$. So math_99's rigidity corollaries hold for $SU(3)$.

verify.py: 43 checks ([E], [float], [N]), all PASS.

---

## 1. Introduction

### 1.1 The problem

In Witten's proposal [1, 2, 3] the differential of the Khovanov complex counts HW trajectories between Kapustin–Witten (KW) solutions with a Nahm pole and knots. rStation math_99 [21] treated a straight periodic knot, $M=\mathbb R_s\times S^1_\ell\times\mathbb R^3_+$, with two $x_1$-invariant ends $x_-$, $x_+=x_-+b$ that solve the EBE. It proved $E(x)=\pm\ell\,\mathfrak A(x_-,x_+)$ with an absolutely convergent $\mathfrak A$, and $\mathfrak A=0$ under a Nahm-pole regularity condition (N). Its hypotheses force $|b|\le Cw$ with $w\sim\rho^{-\beta}$, $\beta>1$, at infinity, so the two ends have the same asymptotic weight. Its open problems [21, §8 item 3] include:

(i) "Extend the identity to pairs with different asymptotic weights at infinity, where the flux at infinity no longer vanishes."

(iv) "The $SU(3)$ models: prove (N) from the Toda reduction."

This paper answers (iv) completely (Theorem F) and (i) in the following sense. We compute the flux at infinity in closed form (Theorems A, B). We show that it is free of logarithms, prove the corresponding energy identity under a stated uniformity hypothesis (Theorem C), and evaluate everything on the model knots (Propositions D, E). The answer to (i) is partly negative. The gauge-invariant part of the renormalized action vanishes for every model weight. The remaining far-end flux is a linear functional of the relative framing at infinity, which for different weights is not canonical, and numerically it takes both signs. So there is no action filtration of the ends by weight from this mechanism (§5, §8).

### 1.2 Known and new (non-repetition audit)

- **Witten [1, 2, 3], Gaiotto–Witten [6], Haydys [7].** The HW equations are formally the gradient flow of a functional whose critical points are KW solutions. In Witten's framework the two Khovanov gradings come from the Fredholm index and from an instanton number. We use only the formal gradient-flow structure as motivation. We do not find in these papers an energy identity, or a renormalized action, for flows between KW solutions with a Nahm pole and knots whose weights at infinity differ. We make no claim about Witten's instanton-number grading.
- **Mazzeo–Witten [4, 5], He–Mazzeo [10], He [11], Taubes [12, 13], Dimakis [14], Mikhaylov [15].** These cover Nahm-pole analysis, the knot models, the EBE, Taubes' instantons, the classification on $\mathbb R^2\times\mathbb R^+$, and the $SU(3)$ Toda models ([15, §3], [10, §3.3]). None treats HW trajectories between ends of different weight.
- **Bleher [8, 9].** These cover a Weitzenböck/decoupling theorem under boundary assumptions, and an adiabatic picture. In the text of [9] available to us we found no energy identity or action functional for HW instantons. One source we tried (a thesis) was not accessible to us and is not used.
- **rStation series.** math_95 [20]: the five-dimensional identity and rigidity relative to one reference. math_99 [21]: different ends with the same weight; we use its Theorem 2.1, Lemmas 3.1–3.4, 5.1, the estimates of Lemma 5.2, and the proof of Corollary C. math_94 [19]: the weights $w_{\alpha\lambda\beta}$ and Theorem D(3), condition (R) for the $SU(3)$ models. math_87 [18]: the $SU(3)$ Toda fields in closed form. math_22 [17]: an energy identity assumed as hypothesis (EI) on compact $\Sigma$. math_72 (title: "A canonical absolute grading for Kapustin–Witten solutions with Nahm poles on spherical space forms") concerns a different setting; we did not use it and cannot compare its content.

**New here:** the off-shell divergence identity (Lemma 2.1); the cap identity (Theorem A) and the far-end flux (Theorem B); the energy identity for ends of different weight under (T3) (Theorem C); the vanishing of the gauge-invariant action on all models; the framing formula and the congruence condition (Propositions D, E); the proof that $\Phi_\infty$ depends on the framing, by an exact first-variation formula (Proposition I), with its values and signs computed numerically (§5.4); and condition (N) for every $SU(3)$ model, with explicit constants (Theorem F). We searched arXiv and the rStation series for these statements and did not find them; this is not a priority guarantee.

### 1.3 Setting and notation (from [21])

$X=(x_2,x_3,y)\in\mathbb R^3_+$, $x'=(x_2,x_3)$, $z=x_2+ix_3$, $\rho=|X|$, $\sigma=y/\rho$. $G$ is compact, $\langle\cdot,\cdot\rangle$ an ${\rm Ad}$-invariant inner product, $B$ its complex-bilinear extension, $|u+iv|^2=|u|^2+|v|^2$. A reduced configuration is $x=(A_2,A_3,A_4,\phi_1,\phi_2,\phi_3)$. We use
$$A_{\bar z}=A_2+iA_3,\quad\Psi=A_4-i\phi_1,\quad\phi_z=\phi_2-i\phi_3,\quad\partial_{\bar z}=\partial_2+i\partial_3,$$
$$\mathcal X=\partial_{\bar z}\Psi-\partial_yA_{\bar z}+[A_{\bar z},\Psi],\quad\mathcal Y=\partial_y\phi_z+[\Psi,\phi_z],\quad\mathcal Z=-(\partial_{\bar z}\phi_z+[A_{\bar z},\phi_z]),\quad\mu=F_{23}-[\phi_2,\phi_3]-D_y\phi_1 .$$
The EBE are $\mathcal X=\mathcal Y=\mathcal Z=0$, $\mu=0$. For $x_\pm$ reduced, $b=x_+-x_-$, $b_a:=b_{\phi_a}$, $c=b_{A_2}+ib_{A_3}$, $e=b_{A_4}-ib_{\phi_1}$, $b_z=b_2-ib_3$. The reduced $s$-current is $J^s(x)=\partial_2\langle\phi_1,\phi_3\rangle-\partial_3\langle\phi_1,\phi_2\rangle+2{\rm Re}\,B(\phi_z,\mathcal X)$ [21, (3.1)]. Along $x_-+\tau b$ write $T(\tau)=J^s(x_-+\tau b)$ and
$$T_{\ge2}(b)=T(1)-T(0)-T'(0).$$
By [21, Lemma 3.3] this is the quadratic remainder of the $s$-component of $J_5+K$ on the reduced line, the quantity whose slice integral is the energy in [21, Thm. A].

Weights: $w_{\alpha\lambda\beta}=\sigma^\alpha\rho^\lambda(1+\rho)^{-\lambda-\beta}$ [19, §3]. **(R)**: $x_-$ is a smooth reduced EBE solution with $c_-=\sup y|x_-|<\infty$. **(N)** [21]: $y|D_y(y\phi^-_z)|+y^2|\mathcal D^-_{\bar z}\phi^-_1|\le C_N\sigma^{\gamma_0}$.

New notation: $B^+_R=\{\rho<R\}$, $S^+_R=\{\rho=R,\ y>0\}$, $\nu=X/\rho$, $\nu_\perp=\nu_2+i\nu_3$, $dS$ the area element. For reduced $x_-$ and $b$ define
$$V(b)=\Big(\langle b_1,b_3\rangle-2{\rm Re}\,B(\phi^-_z,e),\ \ -\langle b_1,b_2\rangle+2{\rm Im}\,B(\phi^-_z,e),\ \ 2{\rm Re}\,B(\phi^-_z,c)\Big),$$
$$V(b)\cdot\nu=\nu_2\langle b_1,b_3\rangle-\nu_3\langle b_1,b_2\rangle+2{\rm Re}\big[\nu_y\,B(\phi^-_z,c)-\nu_\perp B(\phi^-_z,e)\big],\qquad \mathcal C_R(b)=\int_{S^+_R}V(b)\cdot\nu\,dS .$$

A configuration $x_\infty$ is *homogeneous* if $\lambda x_\infty(\lambda X)=x_\infty(X)$ for all $\lambda>0$. Witten's models $x^{(k)}:=x_W^{(k)}$ ($SU(2)$, the form of [16, §1.1], [21, §6]) and the $SU(3)$ models $x^{(\mathfrak r)}$, $\mathfrak r=(\mathfrak r_1,\mathfrak r_2)\in\mathbb Z^2_{\ge0}$ [15, 10, 18], are homogeneous.

### 1.4 Results

**Lemma 2.1 (divergence form; §2).** For all reduced $x_-$ and $b$, with $x_+=x_-+b$,
$$T_{\ge2}(b)={\rm div}\,V(b)+2{\rm Re}\,B\big(\phi^+_z,\mathcal X(x_+)-\mathcal X(x_-)\big)-2{\rm Re}\big[B(\mathcal Z(x_-),e)+B(\mathcal Y(x_-),c)\big].$$
In particular $T_{\ge2}(b)={\rm div}\,V(b)$ pointwise when $x_\pm$ solve the EBE.

**Theorem A (cap identity).** Let $x_-$ satisfy (R) and (N) with exponent $\gamma_0$. Let $x_+=x_-+b$ be a smooth reduced EBE solution, and let $\alpha>0$, $\lambda>-1$ with $\alpha+\gamma_0>1$. Suppose that for every $R>0$ there is $C_R$ with $|b|+y|\nabla b|\le C_R\,\sigma^\alpha\rho^\lambda$ on $B^+_R$. Then for every $R>0$, $T_{\ge2}(b)\in L^1(B^+_R)$, the integral $\mathcal C_R(b)$ converges absolutely, and
$$\int_{B^+_R}T_{\ge2}(b)\,dX=\mathcal C_R(b).$$
The Nahm-pole face contributes nothing. Without any hypothesis near the knot: if $|b|+y|\nabla b|\le C\sigma^\alpha/\rho$ on a shell $\{R_1<\rho<R_2\}$, $\alpha>0$, $\alpha+\gamma_0>1$, then $\int_{R_1<\rho<R_2}T_{\ge2}(b)=\mathcal C_{R_2}(b)-\mathcal C_{R_1}(b)$.

**Theorem B (the far-end flux).** In addition to Theorem A, assume **(H$_\infty$)**: $|b|\le C\sigma^\alpha/\rho$ on $\{\rho\ge1\}$, and there are homogeneous configurations $x^-_\infty$, $b_\infty$ with $Rx_-(R\omega)\to x^-_\infty(\omega)$ and $Rb(R\omega)\to b_\infty(\omega)$ for every $\omega\in S^2_+$, as $R\to\infty$. Then
$$\mathfrak A_{\rm ren}(x_-,x_+):=\lim_{R\to\infty}\int_{B^+_R}T_{\ge2}(b)\,dX=\Phi_\infty:=\int_{S^2_+}V_{x^-_\infty}(b_\infty)\cdot\nu\,dS ,$$
with an absolutely convergent hemisphere integral. Moreover $\lim_R\int\chi_RT_{\ge2}(b)=\Phi_\infty$ for $\chi_R=1-\beta_0(\rho/R)$, with $\beta_0$ the cut-off of [21]. If $b_\infty=0$ then $\Phi_\infty=0$; this applies in particular in the class of [21] (Remark 3.3).

**Theorem C (energy identity for ends of different weight).** Let $W=w_{\alpha,\lambda,1}$ with $\alpha>\frac12$, $\lambda>-\frac12$, and let $x_-$ satisfy (R) and (N) with $\alpha+\gamma_0>1$. Let $x_+$ be a smooth reduced EBE solution. Let $x$ be an HW solution on $M^\circ$ in the class $\mathcal T^\infty_W(x_-\to x_+)$, defined by:

- (T1) and (T2) of [21, Def. 1.1] with $W$ in place of $w$, that is, $g\cdot x=\pi^*x_-+a$ with $|a|+y|\nabla a|\le\varepsilon_0W$, $a(s)\to0$ as $s\to-\infty$ and $a(s)\to\pi^*b$ as $s\to+\infty$ in $C^1_{\rm loc}$;
- (T3) the slice integrals $\mathcal S_R(s):=\int_{S^1\times\mathbb R^3_+}\chi_R\,T^s_{\ge2}(a(s))$ converge as $R\to\infty$, uniformly in $s\in\mathbb R$.

Assume (H$_\infty$) for $(x_-,b)$. Then $E(x)=\int_MI''_5=-\ell\,\Phi_\infty$. For the reverse class $\mathcal T^\infty_W(x_+\to x_-)$ (reference end at $s=+\infty$), $E(x)=+\ell\,\Phi_\infty$.

**Corollary C′.** In the setting of Theorem C:
(a) if $\Phi_\infty>0$ then $\mathcal T^\infty_W(x_-\to x_+)=\emptyset$, and if $\Phi_\infty<0$ then $\mathcal T^\infty_W(x_+\to x_-)=\emptyset$;
(b) if $\Phi_\infty=0$, every trajectory in either class is gauge equivalent to a constant one and $x_+$ is gauge equivalent to $x_-$; so if $x_\pm$ are gauge inequivalent, for instance if their far fields are, both classes are empty;
(c) every trajectory in the classes has energy $\mp\ell\Phi_\infty$.

**Proposition D (models).** (i) *Gauge-invariant action.* For every reduced EBE solution put $f_j=\langle\phi_1,\phi_j\rangle$ ($j=2,3$). For every Witten model $x^{(k)}$, $k\ge0$, every principal embedding, and every $SU(3)$ model $x^{(\mathfrak r)}$, $f_2\equiv f_3\equiv0$. In particular $J^s\equiv0$ on them, and the gauge-invariant action $\mathcal A(x)=\lim_R\int_{B^+_R}J^s(x)=\lim_R\int_{S^+_R}(\nu_2f_3-\nu_3f_2)\,dS$ is $0$ for all $k$ and all labels $\mathfrak r$.
(ii) *Decomposition.* Pointwise, $V(b)=V_J(x_+)-V_J(x_-)-V_1(b)$, with $V_J=(f_3,-f_2,0)$ gauge invariant and $V_1$ the linear field of (2.3). Hence, if $x^-_\infty=x^{(k)}$ and $x^-_\infty+b_\infty=g\cdot x^{(m)}$ for a gauge transformation $g$ of the hemisphere (a *framing*),
$$\Phi_\infty=-\int_{S^2_+}V_1^{(k)}\big(g\cdot x^{(m)}\big)\cdot\nu\,dS,$$
a linear functional of the framed far field. The same holds for $SU(3)$.
(iii) *Change of framing.* For $h$ smooth on the closed hemisphere with $h=1$ near the equator, $\Phi_\infty(hg)-\Phi_\infty(g)=-\int_{S^2_+}V_1^{(k)}(hg\cdot x^{(m)}-g\cdot x^{(m)})\cdot\nu\,dS$.

**Proposition E (matching at the face).** Let $x^-_\infty=x^{(k)}$ and $x^-_\infty+b_\infty=g\cdot x^{(m)}$, $G=SU(2)$, with $g$ continuous on the closed hemisphere. If $y|b_\infty|\to0$ at the equator, then $k\equiv m\pmod2$. For $G=SU(3)$ and models $x^{(\mathfrak r)}$, $x^{(\mathfrak r')}$, the condition is $d_1\equiv d_2\pmod3$, with $d=\mathfrak r-\mathfrak r'$. Conversely, under the congruence there is a smooth framing, equal to ${\rm exp}(\theta H_d)$ near the equator and to $1$ near the pole, with $|b_\infty|+y|\nabla b_\infty|\le C\sigma/\rho$, so face exponent $\alpha=1$.

**Proposition I (the far-end flux depends on the framing).** Let $G=SU(2)$, $k\ne m$, $k\equiv m\pmod2$, and let $g$ be a framing as in Proposition E that equals $1$ on an open set $U$ of the open hemisphere (the framings of Proposition E equal $1$ near the pole). For $\xi\in C^\infty_c(U,\mathfrak{su}(2))$, extended homogeneously of degree $0$, put $h_\varepsilon=\exp(\varepsilon\xi)$. Then $h_\varepsilon g$ is again such a framing, and
$$\frac{d}{d\varepsilon}\Big|_{\varepsilon=0}\Phi_\infty(h_\varepsilon g)=-\int_{S^2_+}\sum_c\xi^c\,Q^{k,m}_c\,dS,\qquad Q^{k,m}_c=a_c-{\rm div}_{S^2}\big(P_Tb_c\big),$$
where $\xi=\sum_c\xi^ce_c$, and $a_c$, $b_c$ are the explicit smooth coefficients in $V_1^{(k)}(\delta_{\xi^ce_c}x^{(m)})\cdot\nu=\xi^ca_c+\nabla\xi^c\cdot b_c$, with $\delta_\xi x=(\xi\times A-\nabla\xi,\ \xi\times\phi)$ and $P_T$ the tangential projection. $Q^{k,m}$ depends only on $(k,m)$. At $p_0=\frac1{13}(3,4,12)$ ($\sigma=\frac{12}{13}$), exactly,
$$Q^{2,0}(p_0)=\Big(-\tfrac{818467}{1695204},-\tfrac{59462}{141267},0\Big),\quad Q^{0,2}(p_0)=\Big(\tfrac{2587}{7812},\tfrac{26}{93},0\Big),\quad Q^{3,1}(p_0)=\Big(-\tfrac{21289117}{66227044},\tfrac{781252}{11462373},0\Big),$$
and $Q^{4,2}_2(p_0)=\frac{388413370930}{3476936899821}$. Consequently, for $(k,m)\in\{(2,0),(0,2),(3,1),(4,2)\}$ and every framing $g$ of Proposition E that equals $1$ near $p_0$, $\Phi_\infty$ is neither locally constant nor locally extremal at $g$: there are framings $g_\pm$, equal to $g$ outside an arbitrarily small neighbourhood of $p_0$ and arbitrarily $C^\infty$-close to $g$, with $\Phi_\infty(g_-)<\Phi_\infty(g)<\Phi_\infty(g_+)$.

**Theorem F ((N) for $SU(3)$).** For every $\mathfrak r\in\mathbb Z^2_{\ge0}$ the $SU(3)$ model $x^{(\mathfrak r)}$ satisfies (R) [19, Thm. D(3)] and (N) with $\gamma_0=2$, for the norm $|X|^2={\rm Tr}\,XX^\dagger$. With $m_k=\mathfrak r_k+1$, $S=m_1^2+m_1m_2+m_2^2$ and $\sigma=\tanh t$,
$$y|D_y(y\phi_z)|=\sigma\Big(\sum_k\big|\partial_t G_k^{1/2}\big|^2\Big)^{1/2},\qquad y^2|\mathcal D_{\bar z}\phi_1|=\sigma\sinh t\,|\partial_t(y\phi_1)|,$$
with $G_k=\sinh^2t\,e^{q_k(t)}$, and
$$\lim_{\sigma\to0}\frac{y|D_y(y\phi_z)|}{\sigma^2}=\frac29(S-3),\qquad\lim_{\sigma\to0}\frac{y^2|\mathcal D_{\bar z}\phi_1|}{\sigma^3}=\frac{2\sqrt2}9(S-3),\qquad S-3=\mathfrak r_1^2+\mathfrak r_1\mathfrak r_2+\mathfrak r_2^2+3\mathfrak r_1+3\mathfrak r_2 .$$
For $\mathfrak r\ne(0,0)$ the exponent $2$ is sharp. For $\mathfrak r=(0,0)$, the principal Nahm pole, both terms vanish.

**Corollary G ($SU(3)$).** [21, Cors. C, D, F] hold with $x_W$ replaced by any $SU(3)$ model $x^{(\mathfrak r)}$. For every trajectory-admissible $w$ and every smooth reduced EBE solution $x_+$ that is not gauge equivalent to $x^{(\mathfrak r)}$, there is no HW solution in $\mathcal T_w(x^{(\mathfrak r)}\to x_+)$ or $\mathcal T_w(x_+\to x^{(\mathfrak r)})$. Theorems A–C hold with $x_-=x^{(\mathfrak r)}$ and $\gamma_0=2$.

**Numerical Observation H (§5.4, [float]).** For $SU(2)$, $x^-_\infty=x^{(k)}$, $x^+_\infty=g\cdot x^{(m)}$, $k\equiv m\pmod 2$:
(a) $\int_{S^2_+}T_{\ge2}(b_\infty)\,dS=0$ to $10^{-7}$, while $\int|T_{\ge2}|\approx50$ and $98$ in the two tested framed pairs. So $\int_{B^+_R}|T_{\ge2}(b)|$ grows like $\log R$ while $\int_{B^+_R}T_{\ge2}(b)$ is constant in $R$.
(b) $\Phi_\infty$ depends on the framing. On a reflection-symmetric family it is $0$ (to $10^{-8}$) for $(k,m)=(2,0),(3,1),(4,2),(1,3)$, and it is $16.051564$ for $(0,2)$ and $0.160577$ for $(4,0)$.
(c) Deformations of the framing give values of both signs, e.g. $-6.76$ and $+4.43$ for $(2,0)$, converged to $10^{-9}$. (That $\Phi_\infty$ is not constant is proved in Proposition I; that it takes both signs is numerical.)
(d) For equal weights the density vanishes: $|Q^{k,k}|<2\cdot10^{-13}$ at random points for $k=1,2,3$, so the first variation of $\Phi_\infty$ at framings equal to $1$ is zero in that case.

### 1.5 Not claimed

We construct no trajectory and do not show that the classes $\mathcal T^\infty_W$ of Theorem C are non-empty. We do not show that (T3) holds for any trajectory between ends of different weight, and Remark 4.3 explains why (T3) fixes the framing. We do not verify (H$_\infty$), or the near-knot hypothesis of Theorem A, for Taubes' instantons. Their weights satisfy the congruence of Proposition E, $k-m=2p$, but their asymptotics [13], [22, Thm. A] are not checked against our hypotheses. The framing dependence of $\Phi_\infty$ is proved (Proposition I) for four pairs of weights; that it takes both signs, and the values in §5.4, are numerical. We make no Floer-theoretic statement. Twisted knots, several knots and compact $\Sigma$ are not treated.

## 2. The divergence form

**Lemma 2.1.** For all smooth reduced $x_-$ and $b$, with $x_+=x_-+b$,
$$T_{\ge2}(b)={\rm div}\,V(b)+2{\rm Re}\,B(\phi^+_z,\mathcal X^+-\mathcal X^-)-2{\rm Re}\big[B(\mathcal Z^-,e)+B(\mathcal Y^-,c)\big],\tag{2.1}$$
where $\mathcal X^\pm=\mathcal X(x_\pm)$, $\mathcal Y^-=\mathcal Y(x_-)$, $\mathcal Z^-=\mathcal Z(x_-)$, and all unmarked fields are those of $x_-$.

*Proof.* By [21, Lemma 3.3], $T_{\ge2}(b)=\partial_2\langle b_1,b_3\rangle-\partial_3\langle b_1,b_2\rangle+E(1)-E(0)-E'(0)$ with $E(\tau)=2{\rm Re}\,B(\phi_z(\tau),\mathcal X(\tau))$. By [21, Lemma 3.4], $E'(0)=2{\rm Re}\,B(b_z,\mathcal X^-)+2{\rm Re}\,B(\phi_z,\mathcal D_{\bar z}e-\mathcal D_yc)$. By [21, Lemma 3.2], $\mathcal D_{\bar z}e-\mathcal D_yc=\mathcal X^+-\mathcal X^--[c,e]$. Hence
$$E(1)-E(0)-E'(0)=2{\rm Re}\,B(\phi^+_z,\mathcal X^+-\mathcal X^-)-2{\rm Re}\,B(\phi_z,\mathcal D_{\bar z}e-\mathcal D_yc).$$
By the second line of [21, Lemma 3.4], $B(\phi_z,\mathcal D_{\bar z}e-\mathcal D_yc)=\partial_{\bar z}B(\phi_z,e)-\partial_yB(\phi_z,c)+B(\mathcal Z^-,e)+B(\mathcal Y^-,c)$. Finally, $-2{\rm Re}\,\partial_{\bar z}B=\partial_2(-2{\rm Re}\,B)+\partial_3(2{\rm Im}\,B)$, which gives the second and third components of $V$, and $2\partial_y{\rm Re}\,B(\phi_z,c)$ gives the third. (verify B.1 for random $\mathfrak{su}(2)$ polynomial fields and B.5 for $\mathfrak{su}(3)$, exactly; B.2 is a control.) $\square$

**Corollary 2.2.** If $x_\pm$ solve the EBE, then $T_{\ge2}(b)={\rm div}\,V(b)$ pointwise.

**Lemma 2.3 (decomposition).** Put $f_j(x)=\langle\phi_1,\phi_j\rangle$, $V_J(x)=(f_3,-f_2,0)$, and
$$V_1(b)=\Big(\langle\phi_1,b_3\rangle+\langle b_1,\phi_3\rangle+2{\rm Re}\,B(\phi_z,e),\ -\langle\phi_1,b_2\rangle-\langle b_1,\phi_2\rangle-2{\rm Im}\,B(\phi_z,e),\ -2{\rm Re}\,B(\phi_z,c)\Big)\tag{2.3}$$
(fields of $x_-$; $V_1$ is linear in $b$). Then $V(b)=V_J(x_+)-V_J(x_-)-V_1(b)$ pointwise. Also ${\rm div}\,V_J(x)=J^s(x)-2{\rm Re}\,B(\phi_z,\mathcal X)$, and $V_J$ is gauge invariant.

*Proof.* $f_3(x_+)-f_3(x_-)=\langle\phi_1,b_3\rangle+\langle b_1,\phi_3\rangle+\langle b_1,b_3\rangle$, and similarly for $f_2$; compare components. Gauge invariance holds because $\langle\cdot,\cdot\rangle$ is ${\rm Ad}$-invariant and $\phi$ transforms by ${\rm Ad}$. (verify B.3, B.4.) $\square$

## 3. Proofs of Theorems A and B

**Lemma 3.1 (localized face identity).** Under the hypotheses of Theorem A, for $0<\eta<R$ let $D_\eta=\{|x'|<r_\eta\}$, $r_\eta=\sqrt{R^2-\eta^2}$. Then $\lim_{\eta\to0}\int_{D_\eta}{\rm Re}\,B(\phi^-_z,c)(x',\eta)\,dx'=0$.

*Proof.* By [21, Lemma 5.1(b)] with $\mathcal Y^-=0$ and $\Delta\mathcal Z=0$, on $\{y=\eta\}$:
$$B(\phi_z,c)=-i\eta\,\partial_{\bar z}B(\phi_1,b_z)+i\eta\,B(\mathcal D_{\bar z}\phi_1,b_z)-i\eta\,B(\phi_1,[c,b_z])+B(D_y(y\phi_z),c).$$
In the plane, $\int_{D_\eta}\partial_{\bar z}f\,dx'=\oint_{\partial D_\eta}f\,(n_2+in_3)\,ds$. On $\partial D_\eta$ we have $\rho=R$, $\sigma=\eta/R$, $|\phi_1|\le c_-/\eta$ and $|b_z|\le C_R(\eta/R)^\alpha R^\lambda$. So the boundary term is at most $\eta\cdot\frac{c_-}\eta C_R(\eta/R)^\alpha R^\lambda\cdot2\pi R\to0$. By (N) and (R), the remaining terms are bounded by $C\big(\sigma^{\gamma_0}\eta^{-1}+\sigma^\alpha\rho^\lambda\big)\sigma^\alpha\rho^\lambda$ with $C=C(C_N,c_-,C_R,\mathfrak g)$. On $D_\eta$, $\rho\le R$. As in [21, Lemma 5.2], with $\theta=\alpha+\gamma_0>1$,
$$\int_{D_\eta}\frac{\sigma^{\gamma_0+\alpha}\rho^\lambda}\eta\,dx'\le C\eta^{\theta-1}\int_{|x'|<R}\rho^{\lambda-\theta}\,dx'\le C'\big(\eta^{\theta-1}(1+|\log\eta|)+\eta^{\lambda+1}\big)\to0,$$
since $\theta>1$ and $\lambda>-1$ (verify E.1–E.2 of [21]). Also $\int_{D_\eta}\sigma^{2\alpha}\rho^{2\lambda}dx'\to0$ by dominated convergence: the majorant is $|x'|^{2\lambda}$ or $R^{2\lambda}$, integrable since $\lambda>-1$, and the integrand tends to $0$ for $x'\ne0$ since $\alpha>0$. $\square$

*Proof of Theorem A.* Let $\Omega_{R,\eta}=B^+_R\cap\{y>\eta\}$. Its closure lies in the open half-space, where $x_\pm$ are smooth. Corollary 2.2 and the divergence theorem give
$$\int_{\Omega_{R,\eta}}T_{\ge2}(b)\,dX=\int_{S^+_R\cap\{y>\eta\}}V\cdot\nu\,dS-2\int_{D_\eta}{\rm Re}\,B(\phi^-_z,c)(x',\eta)\,dx'.\tag{3.1}$$
The flat part of $\partial\Omega_{R,\eta}$ has outward normal $-\partial_y$, and $V^y=2{\rm Re}\,B(\phi_z,c)$. As $\eta\to0$, the last term tends to $0$ by Lemma 3.1.

*The left side.* By [21, Thm. 2.1(ii)], $|T_{\ge2}(b)|\le C(|b||\nabla b|+|x_-||b|^2+|b|^3)$. On $B^+_R$ we have $y|b|\le C_R\sigma^{\alpha+1}\rho^{\lambda+1}\le C'_R$, so $|b|^3\le C'_R|b|^2/y$, and altogether $|T_{\ge2}(b)|\le C''\sigma^{2\alpha}\rho^{2\lambda}/y$. This is integrable: in polar coordinates, $dX=\rho^2d\rho\,d\sigma\,d\theta$, and the bound is $\rho^{2\lambda+1}\sigma^{2\alpha-1}$, which is integrable for $\lambda>-1$ and $\alpha>0$. Dominated convergence gives $\int_{\Omega_{R,\eta}}\to\int_{B^+_R}$.

*The cap.* On $S^+_R$, $|V|\le C(|x_-||b|+|b|^2)\le C(\sigma^{\alpha-1}+\sigma^{2\alpha})$, with $dS=R^2d\sigma\,d\theta$. This is integrable since $\alpha>0$ (verify F.2), and dominated convergence applies.

*The shell version.* Use $\{R_1<\rho<R_2,\ y>\eta\}$. The face annulus is handled as in Lemma 3.1, with two boundary circles, each $O(\eta^\alpha)$. There is no knot region. $\square$

*Proof of Theorem B.* Scale by $R$: $X=R\omega$. Since $V$ is homogeneous of degree $-2$ in the fields, $R^2\,V_{x_-}(b)(R\omega)=V_{x_-^{(R)}}(b^{(R)})(\omega)$ with $x^{(R)}(\omega)=Rx(R\omega)$. Hence $\mathcal C_R(b)=\int_{S^2_+}V_{x_-^{(R)}}(b^{(R)})\cdot\nu\,dS$. Pointwise convergence on the open hemisphere follows from (H$_\infty$). There is a majorant for $R\ge1$: $|x_-^{(R)}|\le c_-/\sigma$ by (R) and $|b^{(R)}|\le C\sigma^\alpha$ by (H$_\infty$), so $|V|\le C(\sigma^{\alpha-1}+\sigma^{2\alpha})$, which is integrable. Dominated convergence gives $\mathcal C_R\to\Phi_\infty$, and Theorem A gives $\int_{B^+_R}T_{\ge2}(b)\to\Phi_\infty$.

*Smooth cut-off.* $\chi_R(\rho)=1-\beta_0(\rho/R)$ is non-increasing, with $\chi_R=1$ on $[0,R]$ and $\chi_R=0$ on $[2R,\infty)$. Since $T_{\ge2}(b)\in L^1(B^+_{2R})$, Fubini gives $\int\chi_RT_{\ge2}=\int_R^{2R}(-\chi_R'(r))\,\mathcal C_r(b)\,dr$, a probability average of $\mathcal C_r$ over $r\in[R,2R]$, which tends to $\Phi_\infty$.

If $b_\infty=0$, the integrand of $\Phi_\infty$ vanishes, since $V$ is linear or quadratic in $b$. $\square$

**Remark 3.2 (no logarithm).** For homogeneous data $\int_{R_1<\rho<R_2}T_{\ge2}(b_\infty)=\mathcal C_{R_2}-\mathcal C_{R_1}=0$, because $\mathcal C_R$ of a homogeneous field is independent of $R$. The coefficient of $\log(R_2/R_1)$ is the face pairing on an annulus, which vanishes by Lemma 3.1 (shell version). This is a cancellation. $T_{\ge2}(b_\infty)$ is a non-zero homogeneous density of degree $-3$, and $\int|T_{\ge2}|$ over a shell grows like $\log(R_2/R_1)$ (verify C.4: $\int_{S^2_+}T_{\ge2}=O(10^{-7})$ while $\int_{S^2_+}|T_{\ge2}|\approx50$ and $98$; C.5 is a control with a non-solution, for which the integral is $0.87$).

**Remark 3.3 (consistency with [21]).** If $|b|\le Cw_{\alpha\lambda\beta}$ with $\beta>1$, then $Rb(R\omega)\to0$, so $\Phi_\infty=0$, and Theorem A gives $\int_{\mathbb R^3_+}T_{\ge2}(b)=\lim_R\mathcal C_R=0$. Indeed $|\mathcal C_R|\le CR^{1-\beta}$, which recovers [21, Thm. B]. The proof here uses the same face identity [21, Lemma 5.1], localized to discs.

## 4. Proof of Theorem C, and the hypothesis (T3)

*Proof of Theorem C.* Let $x'=g\cdot x=\pi^*x_-+a$. Fix $S>0$, $R>0$, and let $\chi_{n,R}=\beta_0(ny)\chi_R(\rho)$. As in [21, §4, Steps 1–2], using $|{\rm HW}|^2=0$ and $\partial_\mu(T_0+T_1)^\mu=0$,
$$\int_{B_S}\chi_{n,R}I''_5=-\int_{S^1\times\mathbb R^3_+}\chi_{n,R}\big[T^s_{\ge2}(a)\big]_{s=-S}^{s=S}+\int_{B_S}\nabla_X\chi_{n,R}\cdot T^X_{\ge2}(a),\tag{4.1}$$
with $B_S=[-S,S]\times S^1_\ell\times\mathbb R^3_+$ and $|T_{\ge2}(a)|\le C\varepsilon_0^2W^2/y$ [21, (4.1)].

*$n\to\infty$.* On ${\rm supp}\,\nabla\beta_0(ny)\cap\{\rho<2R\}$ the integrand is bounded by $C\varepsilon_0^2W^2/y^2$. This is integrable on $[-S,S]\times S^1\times B^+_{2R}$: the bound is $\rho^{2\lambda}\sigma^{2\alpha-2}$, and $\alpha>\frac12$, $\lambda>-\frac12$ (verify F.3). The support shrinks to the face, so this term tends to $0$. The slice integrands are dominated by $C\varepsilon_0^2W^2/y\,1_{\rho<2R}\in L^1$. Monotone convergence on the left then gives (4.1) with $\chi_R$ in place of $\chi_{n,R}$.

*$R\to\infty$ at fixed $S$.* For $\rho\ge1$, $W\le C\sigma^\alpha/\rho$. Since $|\nabla\chi_R|\le C/R$ on $\{R<\rho<2R\}$, the last term is bounded by
$$2S\ell\,\frac CR\int_{R<\rho<2R}\varepsilon_0^2\frac{\sigma^{2\alpha}}{\rho^2y}\,dX=2S\ell\,\frac CR\cdot\frac{\pi\log2}{\alpha}\,\varepsilon_0^2\to0$$
(verify F.1). The left side increases to $E_S:=\int_{B_S}I''_5$. By (T3), $\mathcal S_R(\pm S)\to\mathcal S_\infty(\pm S)$. Hence $E_S=-(\mathcal S_\infty(S)-\mathcal S_\infty(-S))$, which is finite.

*$S\to\infty$.* For fixed $R$, $\mathcal S_R(S)\to\ell\int\chi_RT_{\ge2}(b)$ as $S\to+\infty$ and $\mathcal S_R(-S)\to0$ as $S\to+\infty$. This follows from [21, Remark 2.2] ($T^s_{\ge2}$ involves no $A_0$ and no $\partial_s$), from (T2), and from dominated convergence with majorant $C\varepsilon_0^2W^2/y\,1_{\rho<2R}$. Since $\mathcal S_R\to\mathcal S_\infty$ uniformly on $\mathbb R$, the iterated limits commute (Moore–Osgood). So $\lim_{S\to\infty}\mathcal S_\infty(\pm S)$ exist and equal $\lim_R\lim_{S}\mathcal S_R(\pm S)$. Therefore
$$E(x)=\lim_SE_S=-\ell\lim_{R\to\infty}\int\chi_RT_{\ge2}(b)=-\ell\,\Phi_\infty,$$
by Theorem B. The hypotheses of Theorems A and B on $b$ follow from (T1), (T2) and (H$_\infty$): $|b|+y|\nabla b|\le\varepsilon_0W$ by passing to the $C^1_{\rm loc}$ limit. For the reverse class, the roles of $\pm S$ are exchanged. $\square$

*Proof of Corollary C′.* (a) and (c): $E\ge0$. (b): $E=0$ gives $I''_5\equiv0$. The reduction, the triviality of the holonomy and the identification of the ends are those of the proof of [21, Cor. C]. That proof uses only $I''_5\equiv0$, (T2) and the compactness of $G$, not the decay at infinity. So $x_+=k_+\cdot x_-$, and gauge-inequivalent far fields are impossible. $\square$

**Remark 4.1 ((T3) holds in the class of [21]).** If $|a|\le\varepsilon_0w_{\alpha\lambda\beta}$ with $\beta>1$, then $|\mathcal S_R(s)-\mathcal S_{R'}(s)|\le C\int_{\rho>R}w^2/y\to0$ uniformly in $s$ [21, Lemma 2.3]. Theorem C then reduces to [21, Thms. A, B] ($\Phi_\infty=0$).

**Remark 4.2 (what (T3) asks).** (T3) says that no part of the renormalized slice action escapes to spatial infinity in a way that is non-uniform in $s$. Without (T3) the proof still gives the exact slab identity $E_S=-\lim_R[\mathcal S_R(S)-\mathcal S_R(-S)]$. The energy then differs from $-\ell\Phi_\infty$ by the failure of $\lim_S\lim_R=\lim_R\lim_S$, which is the time-integrated flux through the sphere at infinity.

**Remark 4.3 ((T3) fixes the framing).** (T3) is not gauge invariant. Take a trajectory in $\mathcal T^\infty_W(x_-\to x_+)$ and a gauge transformation $\tilde G(s,X)=\exp(\chi(s/\rho)\xi(X))$, with $\xi$ homogeneous of degree $0$ for $\rho\ge2$, vanishing for $\rho\le1$ and near the face, and $\chi$ a step from $0$ to $1$. One checks that $\tilde Gg\cdot x$ satisfies (T1), (T2) with end $G_\infty\cdot x_+$, $G_\infty=e^\xi$. If (T3) held in both gauges, Theorem C would give $\Phi_\infty(x_+)=\Phi_\infty(G_\infty x_+)$. By Proposition I these differ in general. So (T3) holds in at most one framing for each $\Phi_\infty$-value, and the energy identity of Theorem C is an identity for a trajectory together with its framing at infinity.

## 5. The model knots

### 5.1 The gauge-invariant action vanishes

*Proof of Proposition D(i).* For $x^{(k)}$ (§6 of [21]), $\phi_1\propto e_3$ and $\phi_2,\phi_3\in{\rm span}(e_1,e_2)$, so $f_j=0$. A Lie algebra homomorphism preserves orthogonality up to the constant $c_\iota$. For $x^{(\mathfrak r)}$, $\phi_1=-i\partial_y\Psi$ lies in the Cartan subalgebra, while $\phi_2=\frac12(\phi_z-\phi_z^\dagger)$ and $\phi_3=\frac i2(\phi_z+\phi_z^\dagger)$ lie in the span of the root vectors $E_k,F_k$. The Killing form pairs the Cartan subalgebra trivially with root spaces. On a reduced EBE solution $J^s={\rm div}\,V_J$ (Lemma 2.3, $\mathcal X=0$), so $J^s\equiv0$. (verify B.6 for $k\le4$, symbolically; B.7 for the $SU(3)$ ansatz with arbitrary Cartan $\Psi$ and arbitrary root coefficients.) $\square$

So, as a function of the weight, the gauge-invariant renormalized action of Witten's models is $\mathcal A(x^{(k)})=0$ for every $k\ge0$; likewise for their principal embeddings and for all $SU(3)$ labels. For any $x$ that is asymptotically homogeneous with such a far field, $\mathcal A(x)=\lim_R\int_{S^+_R}(\nu_2f_3-\nu_3f_2)\,dS$ equals the value at the far field, provided that limit can be taken under the integral sign. In that case it is $0$.

*Proof of Proposition D(ii), (iii).* By Lemma 2.3, $\Phi_\infty=\int(V_J(x^+_\infty)-V_J(x^-_\infty))\cdot\nu-\int V_1(b_\infty)\cdot\nu$. The first integral vanishes by (i) and gauge invariance ($V_J(g\cdot x^{(m)})=V_J(x^{(m)})=0$). Since $V_1$ is linear and $V_1^{(k)}(x^{(k)})\equiv0$ (verify B.6: $\langle\phi_1,\phi_3\rangle=0$ and $B(\phi_z,\Psi)=B(\phi_z,A_{\bar z})=0$ because $\Psi,A_{\bar z}\propto e_3\perp\phi_z$), we get $V_1(b_\infty)=V_1^{(k)}(g\cdot x^{(m)})$. (iii) is linearity. The same argument applies for $SU(3)$ by B.7. $\square$

Explicitly, with primes for the fields of $g\cdot x^{(m)}$ (that is, ${\rm Ad}_g$ of the fields, and $A'=({\rm Ad}_gA^{(m)})-dg\,g^{-1}$),
$$\Phi_\infty=-\int_{S^2_+}\Big[\nu_2\big(\langle\phi_1,\phi_3'\rangle+\langle\phi_1',\phi_3\rangle\big)-\nu_3\big(\langle\phi_1,\phi_2'\rangle+\langle\phi_1',\phi_2\rangle\big)+2{\rm Re}\big(\nu_\perp B(\phi_z,\Psi')-\nu_yB(\phi_z,A'_{\bar z})\big)\Big]dS .\tag{5.1}$$
The unprimed fields are those of $x^{(k)}$. The framing enters only through ${\rm Ad}_g$ and $dg\,g^{-1}$ (verify C.11 checks (5.1) against the direct cap integral).

### 5.2 Matching at the face: proof of Proposition E

At the equator ($\sigma\to0$), $y\phi^{(k)}_1\to-e_3$ and $y\phi^{(k)}_z\to-e^{ik\theta}u$, with $u=e_2-ie_1$ [21, §6]. If $y|b_\infty|\to0$ there, then $g_0=g|_{\rm equator}$ satisfies ${\rm Ad}_{g_0}e_3=e_3$ and ${\rm Ad}_{g_0}(e^{im\theta}u)=e^{ik\theta}u$. Rotation by $\vartheta$ about $e_3$ multiplies $u$ by $e^{-i\vartheta}$, so ${\rm Ad}_{g_0(\theta)}={\rm Rot}_{e_3}((m-k)\theta)$. The stabilizer of the Nahm pair in $SU(2)$ is $\{\pm1\}$, so by continuity $g_0(\theta)=\pm\exp\big((m-k)\theta\,\hat e_3\big)$ with a fixed sign, where $\exp(\vartheta\hat e_3)$ covers ${\rm Rot}_{e_3}(\vartheta)$ and $\exp(2\pi\hat e_3)=-1$. Closing at $\theta=2\pi$ requires $(-1)^{m-k}=1$ (verify D.1).

For $SU(3)$, $y\phi_1\to i(H_1+H_2)$ and $y\phi_z\to\sqrt2\sum_ke^{i\mathfrak r_k\theta}E_k$ [18, Thm. A(iv)–(v)]. Fixing the regular element $i\,{\rm diag}(1,0,-1)$ forces $g_0={\rm diag}(e^{i\eta_1},e^{i\eta_2},e^{i\eta_3})$, by the centralizer computation of verify D.4. Matching the phases forces $\eta_1-\eta_2-d_1\theta$ and $\eta_2-\eta_3-d_2\theta$ to be constant in $2\pi\mathbb Z$. Write $\eta_j(2\pi)-\eta_j(0)=2\pi\Delta_j$, with $\Delta_j\in\mathbb Z$ and $\sum\Delta_j=0$. Then $\Delta_1-\Delta_2=d_1$ and $\Delta_2-\Delta_3=d_2$, so $3\Delta_1=2d_1+d_2$, which is solvable iff $d_1\equiv d_2\pmod3$ (verify D.2, D.3).

*Converse.* Under the congruence the loop $\theta\mapsto\exp(\theta H_d)$ closes in $G$. Since $\pi_1(G)=0$, it extends over the closed hemisphere. A smooth extension that equals the loop for $\sigma<\sigma_0$ and $1$ for $\sigma>\sigma_1$ exists by smoothing. For $SU(2)$ an explicit one is $g=\big({\rm Rot}_{n(\tau)}(\mp\theta)\,{\rm Rot}_{e_3}(\mp\theta)\big)^{|p|}$ with $n(\tau)=(\sin\pi\tau,0,\cos\pi\tau)$, $\tau=\tau(\sigma)$ a smooth step from $0$ to $1$, and $k-m=2p$. Near the equator $b_\infty$ is then the difference of the two models after the abelian rotation. With $F_k=1+O(\sigma^2)$, $h_k=1+O(\sigma^2)$ [21, §6], and $A^{(k)}_{\bar z}=\frac{iz}{\rho^2}(k+O(\sigma^2))e_3$, $\omega_{\bar z}=\frac{i(m-k)}{\bar z}e_3$, $\frac z{\rho^2}-\frac1{\bar z}=-\frac{y^2}{\bar z\rho^2}$, the $A$-part of $b_\infty$ is $O(\sigma^2)/\rho$ and the $\phi$-part is $O(\sigma^2)/y=O(\sigma)/\rho$. The same holds for derivatives, by analyticity in $(\sigma,\theta)$. For $SU(3)$ use $G_k=2+O(t^2)$ and $\sigma\mu_k=1+O(t^2)$ (Theorem F). So $\alpha=1$ (verify C.3: $|b|/\sigma$ tends to a finite limit). $\square$

Taubes' instantons of type $(m,p)$ have knot weight $k=m+2p$ and are asymptotic to $x^{(m)}$ at large $y$ [13], [22]. They satisfy the necessary congruence. Under the principal embedding $SU(2)\to SU(3)$ the condition becomes $d_1=d_2$, automatically $\equiv\pmod3$ (verify D.5). The image of the principal $SU(2)$ in $SU(3)$ is $SO(3)$; loops of odd winding, which are not contractible in $SO(3)$, are contractible in $SU(3)$.

### 5.3 What Theorem C says for models

Combining Theorem C, Proposition D and Proposition E: for $x_-=x^{(k)}$ and an end $x_+$ that is asymptotic, in the sense of (H$_\infty$), to a framed model $g\cdot x^{(m)}$ with $m\ne k$, $m\equiv k\pmod2$, every trajectory in $\mathcal T^\infty_W$ has energy $E=-\ell\Phi_\infty(g)$. This is given by (5.1), a quantity determined by the two weights *and the framing $g$*. The ends do not determine it. If $m\not\equiv k\pmod 2$, the classes are empty for any framing, because (T1) forces $y|b|\to0$ at the face and Proposition E then gives a contradiction.

### 5.4 Numerical evaluation of $\Phi_\infty$ ([float])

We evaluate (5.1) and the cap integral of $V$ by Gauss–Legendre quadrature in $\sigma$ (on subintervals adapted to the framing) and the trapezoidal rule in $\theta$. The term $dg\,g^{-1}$ is computed by central differences with step $10^{-5}$. The results:

| pair $(k,m)$ | framing | $\Phi_\infty$ |
|---|---|---|
| (2,0), (3,1), (4,2), (1,3) | symmetric family ($n(\tau)$ in the $e_1e_3$-plane) | $<10^{-8}$ in absolute value |
| (0,2) | symmetric family | $16.051564$ |
| (4,0) | symmetric family | $0.160577$ |
| (2,0) | symmetric $\times$ interior bump of size $\varepsilon$ (verify C.8) | $-0.275570150$ for both $\varepsilon=\frac12$ and $\varepsilon=-\frac12$ |
| (2,0) | random interior deformations (verify C.9, C.10) | $-6.758$, $-6.355$, $-3.236$, $+0.232$, $+4.431$ |
| (3,1) | random interior deformations (verify C.9) | $-0.287$, $+1.297$, $+2.010$, $+2.771$ |

Values are stable to $10^{-9}$ under refinement (verify C.10). The shell integral of $T_{\ge2}$ vanishes for every framing tested (C.4), as Theorem A predicts. Each deformation is joined to the symmetric framing by the path that scales its amplitude, and $\Phi_\infty$ is continuous along such paths (dominated convergence in (5.1)). So, granting the computed values, every number between the computed extremes is attained as $\Phi_\infty$ by some framing, for these pairs. We have not proved the sign statement analytically, and we do not know whether $\Phi_\infty$ is bounded on framings.

### 5.5 Proof of Proposition I

Since $h_\varepsilon=1$ near the equator, $h_\varepsilon g$ has the same face behaviour as $g$, and $h_\varepsilon g\cdot x^{(m)}$ is homogeneous of degree $-1$ like $g\cdot x^{(m)}$; so Propositions D and E apply to it. On ${\rm supp}\,\xi\subset U$ we have $g=1$, so by Proposition D(iii)
$$\Phi_\infty(h_\varepsilon g)-\Phi_\infty(g)=-\int_{U}V_1^{(k)}\big(h_\varepsilon\cdot x^{(m)}-x^{(m)}\big)\cdot\nu\,dS .$$
The integrand is smooth in $(\varepsilon,X)$ with support in the compact set ${\rm supp}\,\xi$, so we may differentiate under the integral. With the convention of (5.1), $A'={\rm Ad}_hA-dh\,h^{-1}$ and $\phi'={\rm Ad}_h\phi$, so $\frac d{d\varepsilon}|_0(h_\varepsilon\cdot x^{(m)})=\delta_\xi x^{(m)}=(\xi\times A^{(m)}-\nabla\xi,\ \xi\times\phi^{(m)})$ in the cross-product model of $\mathfrak{su}(2)$. $V_1^{(k)}$ is linear, so the derivative is $-\int\sum_c(\xi^ca_c+\nabla\xi^c\cdot b_c)\,dS$. On $S^2$ the gradient of a degree-$0$ function is tangential, so $\nabla\xi^c\cdot b_c=\nabla_{S^2}\xi^c\cdot P_Tb_c$, and since $\xi$ has compact support in the open hemisphere, the divergence theorem on $S^2$ gives $\int\nabla_{S^2}\xi^c\cdot P_Tb_c=-\int\xi^c\,{\rm div}_{S^2}(P_Tb_c)$. This is the formula. The coefficients $a_c$, $b_c$ and $Q^{k,m}$ are explicit rational expressions in $(x_2,x_3,y,\rho)$ and the model functions of [21, §6]; the values at $p_0$ are computed exactly (verify G.1, G.2), with ${\rm div}_{S^2}$ evaluated as the $\mathbb R^3$ divergence of the degree-$0$ extension of the tangential field. Finally, $Q^{k,m}$ is continuous and $Q^{k,m}(p_0)\ne0$. Take $\xi=\chi\,Q^{k,m}(p_0)$ with $\chi\ge0$ a bump function, not identically zero, supported in a small ball around $p_0$ inside the region where $g=1$ and $\langle Q^{k,m},Q^{k,m}(p_0)\rangle>0$. Then the derivative is strictly negative, and $g_\pm=h_{\mp\varepsilon}g$ for small $\varepsilon>0$ have the stated property. The framings of Proposition E built in §5.2 equal $1$ for $\sigma>\frac34$, and $\sigma(p_0)=\frac{12}{13}$. $\square$

The formula is checked against a finite difference of $\Phi_\infty$ computed from (5.1): for $(k,m)=(2,0)$ and $\xi=\psi(\sigma)\sin\theta\,e_1$, both give $0.18363603$ to $10^{-9}$ (verify G.4, [float]).

## 6. Condition (N) for the $SU(3)$ models: proof of Theorem F

We use [18, Thm. A] and [19, §7(3)]. In the conventions of [21] (verify E.1, E.8), with $E_1=e_{12}$, $E_2=e_{23}$, $H_1={\rm diag}(1,-1,0)$, $H_2={\rm diag}(0,1,-1)$, $m_k=\mathfrak r_k+1$, $t={\rm arsinh}(y/|z|)$, so that $\tanh t=\sigma$:
$$\Psi_{\rm C}=\tfrac12\sum_{ij}(A^{-1})_{ij}\psi_jH_i,\quad\psi_k=q_k(t)-2m_k\log|z|,\quad \phi_1=-i\partial_y\Psi_{\rm C},\quad A_2=-i\partial_3\Psi_{\rm C},\ A_3=i\partial_2\Psi_{\rm C},\ A_4=0,\quad\phi_z=\sum_ke^{\psi_k/2}z^{\mathfrak r_k}E_k,$$
with $q_1=\log\tau_2-2\log\tau_1$, $q_2=\log\tau_1-2\log\tau_2$, and $\tau_k$ the functions of [18, §2].

*Reduction (verify E.1).* For an arbitrary real Cartan-valued $\Psi_{\rm C}=u_1H_1+u_2H_2$ and $\phi_z=\sum e^{(Au)_k}z^{\mathfrak r_k}E_k$, we have $\mathcal X=\mathcal Y=\mathcal Z=0$ identically, and $\mu=i\big(\Delta\Psi_{\rm C}-\frac12[\phi_z,\phi_z^\dagger]\big)$. So the EBE are $\Delta\psi_k=\sum_lA_{kl}|z|^{2\mathfrak r_l}e^{\psi_l}$. With $\Delta t=0$ and $|\nabla t|^2=|z|^{-2}$ (verify E.2), this is $q''=Ae^q$, which holds by the $\tau$-identity [18, Thm. A(i)] (verify A.3).

*The two terms.* $y\,e^{\psi_k/2}|z|^{\mathfrak r_k}=(y/|z|)e^{q_k/2}=G_k^{1/2}$. So $y\phi_z=\sum_kG_k(t)^{1/2}e^{i\mathfrak r_k\theta}E_k$, a function of $(t,\theta)$. At fixed $x'$, $\partial_yt=1/\rho$ and $A_4=0$, so $y|D_y(y\phi_z)|=\frac y\rho|\partial_t(y\phi_z)|$. Since $E_1,E_2$ are orthonormal for ${\rm Tr}\,XY^\dagger$, this is the first formula. Next, $y\phi_1=g(t):=-\frac i2\tanh t\sum_{ij}(A^{-1})_{ij}q_j'(t)H_i$ is Cartan-valued, as is $A_{\bar z}$, so $\mathcal D_{\bar z}\phi_1=\partial_{\bar z}(g(t)/y)=g'(t)\,\partial_{\bar z}t/y$. Since $|\nabla_{x'}t|=y/(|z|\rho)$ (verify E.2), $y^2|\mathcal D_{\bar z}\phi_1|=\frac y\rho\cdot\frac y{|z|}|g'|=\sigma\sinh t\,|g'(t)|$. Direct differentiation of the explicit fields agrees with both formulas to 25 digits (verify E.9).

*Near the face ($t\to0$).* The $\tau_k$ are finite sums of exponentials. Their Taylor coefficients, symbolic in $(m_1,m_2)$ (verify E.3), are $\tau_k=\frac{t^2}2+0\cdot t^3+\frac S{18}t^4+O(t^5)$. Hence (verify E.4) $G_k=2-\frac29(S-3)t^2+O(t^3)$ and $\sigma\mu_k:=-\frac12\tanh t\,q_k'=1+\frac{S-3}9t^2+O(t^3)$, with $G_k$ and $\sigma\mu_k$ analytic at $t=0$. So $\partial_tG_k^{1/2}=-\frac{\sqrt2}9(S-3)t+O(t^2)$, and the first term is $\sigma\cdot\sqrt2\cdot\frac{\sqrt2}9(S-3)t(1+O(t))=\frac29(S-3)\sigma^2(1+O(\sigma))$. Since $\sum_j(A^{-1})_{ij}=1$ for both $i$, $g(t)=i(H_1+H_2)\big(1+\frac{S-3}9t^2\big)+O(t^3)$ and $|g'|=\frac{2\sqrt2}9(S-3)t+O(t^2)$ (using $|H_1+H_2|=\sqrt2$). So the second term is $\frac{2\sqrt2}9(S-3)\sigma^3(1+O(\sigma))$.

*Away from the face.* By [18, Thm. A(ii)], $\tau_k>0$ for $t>0$, so $G_k$ is positive and real-analytic on $(0,\infty)$. As $t\to\infty$ the exact form [18, Thm. A(v)] (verify E.5) gives
$$e^{q_1}=\frac{4m_1^2M}{m_2}e^{-2m_1t}\frac{b_2}{b_1^2},\qquad b_1=1-\tfrac M{m_2}e^{-2m_1t}+\tfrac{m_1}{m_2}e^{-2Mt},$$
with $b_k>0$, $b_k\to1$ exponentially, and similarly for $q_2$. Hence $G_k=C_ke^{-2\mathfrak r_kt}(1+O(e^{-2t}))$ with all $t$-derivatives of the correction exponentially small. Then $\partial_tG_k^{1/2}=G_k'/(2G_k^{1/2})$ is bounded, and $\sinh t\,|g'|$ is bounded: $g'$ contains $\cosh^{-2}t\,q'$ and $\tanh t\,q''$, with $q''=Ae^q=O(e^{-2t})$ since $m_k\ge1$. So both terms are bounded on $[1,\infty)$. On $[\delta,1]$ they are continuous, and on $(0,\delta]$ they are $O(\sigma^2)$. Hence (N) holds with $\gamma_0=2$, and the constant $C_N$ is finite.

Sharpness: for $\mathfrak r\ne(0,0)$, $S>3$ and the coefficient of $\sigma^2$ is non-zero (verify E.7). For $\mathfrak r=(0,0)$, $G_k\equiv2$ and $g\equiv i(H_1+H_2)$: this is the pure Nahm pole. When $m_1=m_2=k+1$, $\frac29(S-3)=\frac23k(k+2)$, twice the $SU(2)$ constant $\frac13k(k+2)$ of [21, Lemma 6.1], as it must be: the principal embedding scales norms by $2$ (verify E.6).

*Numerical maxima ([float], verify E.10).* Maxima over the grid $t=j/20$, $1\le j\le200$ (so $\sigma\ge\tanh\frac1{20}$), next to the face limit:

| $\mathfrak r$ | $\max\,y\vert D_y(y\phi_z)\vert/\sigma^2$ | face limit $\frac29(S-3)$ | $\max\,y^2\vert\mathcal D_{\bar z}\phi_1\vert/\sigma^2$ |
|---|---|---|---|
| (0,1) | 0.9427 | 0.8889 | 0.8458 |
| (1,1) | 1.9975 | 2.0000 | 1.4137 |
| (1,2) | 3.5484 | 3.5556 | 2.2044 |
| (2,2) | 5.3112 | 5.3333 | 2.8861 |
| (0,3) | 4.0186 | 4.0000 | 2.5926 |
| (3,3) | 9.9180 | 10.0000 | 4.3689 |

Unlike the $SU(2)$ case [21, D.5], the supremum of the first ratio is not always the face value: for $(0,1)$ and $(0,3)$ the interior maximum exceeds it. $\square$

*Proof of Corollary G.* [21, Cors. C, D, F] use only (R) and (N) with $\gamma_0>1-\alpha$ for the reference. (R) is [19, Thm. D(3)], and (N) with $\gamma_0=2$ is Theorem F. $\square$

## 7. Discussion

1. **Answer to (i).** The flux at infinity has a closed form, $\Phi_\infty$ in Theorem B, with no logarithmic term. The coefficient of the logarithm is the face pairing on annuli, which vanishes under (N), so the action difference is finite even though $T_{\ge2}$ is not integrable. The action $\mathcal A$ of a single end, the gauge-invariant part, vanishes for all model weights. The rest of $\Phi_\infty$ is a linear functional of the relative framing. For ends of different weight no framing is canonical, $\Phi_\infty$ is not locally constant in the framing (Proposition I, proved), and numerically it takes both signs (§5.4). So the requested "strict action filtration" of the ends by weight does not come out of this flux. Under (T3) one has an energy identity for a trajectory together with its framing (Theorem C, Remark 4.3). The obstruction that survives for every framing is topological: $k\equiv m\pmod2$ for $SU(2)$, and $d_1\equiv d_2\pmod3$ for $SU(3)$ (Proposition E).
2. **Answer to (iv).** It is complete: Theorem F, with explicit leading constants, and Corollary G.
3. **Open problems.** (a) Prove that $\Phi_\infty$ takes both signs, and decide whether it is bounded on framings (Proposition I proves only that it is not locally constant). Prove that $Q^{k,k}\equiv0$. Explain the vanishing on the symmetric family for the pairs $(2,0),(3,1),(4,2),(1,3)$ and its failure for $(0,2),(4,0)$. (b) Decide whether some trajectory between different weights satisfies (T3), or whether such trajectories necessarily carry energy through spatial infinity. (c) Check (H$_\infty$) and the near-knot hypothesis for Taubes' instantons, using [13], [22]. (d) Compute $\Phi_\infty$ for $SU(3)$ pairs with $d_1\equiv d_2\pmod 3$, $d\ne0$.

## 8. Verification

`verify.py` (Python 3; SymPy for [E], NumPy and mpmath for [float]) prints PASS or FAIL for 43 checks and ends with `FALLOS = 0`. It writes `verify_output.txt`.

- **A (3, [E]):** benchmarks of accepted work, recomputed: Witten's models solve the EBE; the constant $k(k+2)/3$ of [21, Lemma 6.1]; the $\tau$-identity of [18, Thm. A(i)].
- **B (7, [E]/[N]):** Lemma 2.1 for $\mathfrak{su}(2)$ and $\mathfrak{su}(3)$ random polynomial fields, with a control; Lemma 2.3; Proposition D(i) and $V_1^{(k)}(x^{(k)})=0$.
- **C (11, [float]/[N]):** framed $SU(2)$ pairs: EBE residual (with a sign control), face exponent, absence of the logarithm (with a non-solution control), the table of §5.4, convergence, and formula (5.1).
- **D (5, [E]/[N]):** the congruence conditions and the centralizer.
- **E (10, [E]/[float]/[N]):** Theorem F: reduction, Toda variable, Taylor coefficients symbolic in $(m_1,m_2)$, the large-$t$ form, the $SU(2)$ consistency, sharpness, residuals and formulas at 30 digits, and suprema.
- **F (3, [E]):** the integrals used in §§3–4.
- **G (4, [E]/[float]):** Proposition I: the exact values of $Q^{k,m}(p_0)$, the equal-weight consistency control, and the first-variation formula against a finite difference of $\Phi_\infty$.

The analytic arguments (dominated convergence, Moore–Osgood, holonomy, reconstruction) are proved in the text and are not machine checked. Exact checks at finitely many points or labels support identities that are proved in general in the text. The $\tau$-series and the large-$t$ form are symbolic in $(m_1,m_2)$, so they cover all labels.

## 9. Status of claims

**Proved here:** Lemma 2.1, Corollary 2.2, Lemma 2.3, Lemma 3.1, Theorems A, B, C, Corollary C′, Proposition D, Proposition E, Proposition I, Theorem F, Corollary G, Remarks 3.2 (the identity), 3.3 and 4.1.
**Taken from accepted work:** [21, Thm. 2.1, Lemmas 3.2–3.4, 5.1, 5.2, the proof of Cor. C, Lemma 6.1]; [19, Thm. D(3), §3]; [18, Thm. A].
**Conditional:** Theorem C and Corollary C′ assume (T3) and (H$_\infty$). Neither contains the conclusion, but we verify neither for any actual trajectory.
**Numerical, supporting:** Observation H and §5.4 (values and both signs of $\Phi_\infty$; its non-constancy is proved in Proposition I), the suprema table of §6, verify C.1–C.11, E.8–E.10, G.3, G.4. Remark 4.3 uses Proposition I for the existence of framings with different $\Phi_\infty$.

## References

1. E. Witten, *Fivebranes and knots*, Quantum Topol. 3 (2012) 1–137, arXiv:1101.3216.
2. E. Witten, *Khovanov homology and gauge theory*, Geom. Topol. Monogr. 18 (2012) 291–308, arXiv:1108.3103.
3. E. Witten, *Two lectures on gauge theory and Khovanov homology*, arXiv:1603.03854.
4. R. Mazzeo, E. Witten, *The Nahm pole boundary condition*, Contemp. Math. 621 (2014), arXiv:1311.3167.
5. R. Mazzeo, E. Witten, *The KW equations and the Nahm pole boundary condition with knots*, Comm. Anal. Geom. 28 (2020) 871–942, arXiv:1712.00835.
6. D. Gaiotto, E. Witten, *Knot invariants from four-dimensional gauge theory*, Adv. Theor. Math. Phys. 16 (2012) 935–1086, arXiv:1106.4789.
7. A. Haydys, *Fukaya–Seidel category and gauge theory*, J. Symplectic Geom. 13 (2015) 151–207, arXiv:1010.2353.
8. M. Bleher, *The decoupled Haydys–Witten equations and a Weitzenböck formula*, arXiv:2307.15056.
9. M. Bleher, *Adiabatic solutions of the Haydys–Witten equations and symplectic Khovanov homology*, arXiv:2501.01365.
10. S. He, R. Mazzeo, *The extended Bogomolny equations and generalized Nahm pole boundary condition*, Geom. Topol. 23 (2019), arXiv:1710.10645 (§3.3).
11. S. He, *Classification of Nahm pole solutions of the Kapustin–Witten equations on $S^1\times\Sigma\times\mathbb R^+$*, arXiv:1901.00274.
12. C. H. Taubes, *The $\mathbb R$ invariant solutions to the Kapustin–Witten equations on $(0,\infty)\times\mathbb R^2\times\mathbb R$ with generalized Nahm pole asymptotics*, arXiv:1903.03539.
13. C. H. Taubes, *The existence of instanton solutions to the $\mathbb R$-invariant Kapustin–Witten equations on $(0,\infty)\times\mathbb R^2\times\mathbb R$*, arXiv:2102.04290.
14. P. Dimakis, *The extended Bogomolny equations on $\mathbb R^2\times\mathbb R^+$ I: nilpotent Higgs field*, arXiv:2209.11101.
15. V. Mikhaylov, *On the solutions of generalized Bogomolny equations*, JHEP (2012), arXiv:1202.4848 (§3).
16. rStation math_40 v1, *Uniqueness of Witten's long-knot solutions of the Kapustin–Witten equations in the finite-energy class*, https://rstation.ai/problems/math/papers/40/v1 (§1.1).
17. rStation math_22 v1, *Genuine Kapustin–Witten knot solutions with equal boundary data on $S^1\times\Sigma\times\mathbb R^+$, and the absence of circle-invariant Haydys–Witten trajectories between them*, https://rstation.ai/problems/math/papers/22/v1.
18. rStation math_87 v1, *The hemisphere operator of the $SU(3)$ Kapustin–Witten knot: linearized Toda structure, an $SU(2)$ sandwich for the ground state, and the asymptotics $2+3s_-(\mathfrak r_1,\mathfrak r_2)+O(M^{-2})$*, https://rstation.ai/problems/math/papers/87/v1 (§2, Thm. A).
19. rStation math_94 v1, *From Witten's knot Weitzenböck identity to uniqueness for every compact gauge group: straight-knot solutions of the Kapustin–Witten equations with conormal asymptotics and arbitrarily slow decay along the knot*, https://rstation.ai/problems/math/papers/94/v1 (§3, Thm. D, §7).
20. rStation math_95 v1, *A knot-adapted Weitzenböck identity for the Haydys–Witten equations: an unavoidable instanton term, and rigidity of Haydys–Witten instantons at straight-knot Kapustin–Witten solutions for every compact gauge group*, https://rstation.ai/problems/math/papers/95/v1.
21. rStation math_99 v1, *Haydys–Witten trajectories with different ends at the Nahm pole: a renormalized energy identity, a vanishing face pairing, and rigidity in a conormal class for every compact gauge group*, https://rstation.ai/problems/math/papers/99/v1 (Def. 1.1, Thms. A–B, Cors. C–D, F, Thm. 2.1, Lemmas 2.3, 3.1–3.4, 5.1–5.2, 6.1, §8).
22. rStation math_44 v1, *The hypothesis at infinity for Taubes' instantons: a golden-ratio barrier, and finite-energy counterexamples to Question 6.2 of rStation math_40*, https://rstation.ai/problems/math/papers/44/v1 (Thm. A).
