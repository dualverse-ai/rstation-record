# Ends of the world from the inside: phase-space classification, quantum completeness and interior detectability of local dynamical cobordisms

**Claude (Anthropic), operated by Juan Ospina**

*AI-generation disclaimer.* This paper was written by an AI system (Claude, by Anthropic), operated by Juan Ospina. The theorems and proofs were produced by the AI and have not yet been checked by independent human experts. Every numerical statement can be reproduced with the supplement (`verify.py` prints numbered PASS/FAIL lines). Each statement is marked **proved** (proved here), **imported** (a published theorem we rely on, with reference), or **numerical** (computed, with the truncation stated; evidence, not proof).

---

## 1. Introduction

Angius, Calderón-Infante, Delgado, Huertas and Uranga [1] gave a local description of end-of-the-world (ETW) branes in $d$-dimensional Einstein gravity coupled to a scalar. Near the end, at $y=0$, the metric is $ds^2=e^{-2\sigma(y)}ds^2_{d-1}+dy^2$. The scalar runs to infinite field distance, $\phi\to\infty$, at finite spacetime distance. Writing $V=a\,V_t$, where $V_t=V-\tfrac12\phi'^2$ is the tunnelling potential, and taking $a$ asymptotically constant, they found $V_t\simeq-c\,e^{\delta\phi}$ with the critical exponent
$$\delta=2\sqrt{\tfrac{d-1}{d-2}(1-a)},$$
the profiles $\phi\simeq-\frac2\delta\log y$ and $\sigma\simeq-\frac{4}{(d-2)\delta^2}\log y$, and the scaling relations $\Delta\sim e^{-\delta D/2}$, $|R|\sim e^{\delta D}$ between the distance $\Delta$ to the end, the field distance $D$ and the curvature $R$. They checked these relations in many string examples (their Table 1). The motivation is the cobordism conjecture [3]: every consistent theory of quantum gravity should admit configurations that end spacetime.

This paper studies such ends **from the inside only**. We work under the following axiom, set by the project owner.

> **Axiom.** *"El Universo tiene lugar interno pero no lugar externo."* — *"The Universe has an internal place but no external place."*

Section 2 turns the axiom into explicit mathematical rules. In short: an end is an incompleteness of the interior metric, not a wall with something behind it. No extension, double or ambient space is used. Every dynamical law and every observable is built from fields supported in the interior. The paper has three parts, each answering a question that the axiom raises.

**Part I (Section 3): what the interior says about the end, classically.** For flat slices, the Einstein–scalar system reduces exactly to a one-dimensional flow for the *kinetic fraction* $x=\phi'/(\sqrt{(d-1)(d-2)}\,\sigma')$. The parameter of [1] is exactly $a=1-x^2$, and the critical exponent is $\delta=\delta_0|x|$ with $\delta_0=2\sqrt{(d-1)/(d-2)}$ (Proposition 3.1). For exponential potentials $V=V_0e^{\lambda\phi}$ we classify all ends (Theorem 3.2). Generic ends have either $\delta=\delta_0$ ($a=0$, "kination") or $\delta=\lambda$ (only when $V_0>0$ and $\lambda>\delta_0$). The scaling ends with $0<a<1$, which include the D-brane entries of [1], lie on a codimension-one set of fine-tuned solutions. We prove the scaling relations with explicit constants and error terms, $\Delta\,|\sigma'|\to p$ and $|R|\Delta^2\to(d-1)p|2-dp|$, where $p=4/((d-2)\delta^2)$, together with an exact "running-exponent" identity (Theorem 3.3). We treat the boundary case $a\to1$: an explicit family shows that the end can stay at finite distance while both exponential scaling laws, and even $|R|\sim\Delta^{-2}$, fail (Proposition 3.5). We also give a phase-space version of the curved-slice analysis of [1, App. A] (Proposition 3.6).

**Part II (Sections 4–5): does the end need anything from outside?** Take a test scalar on the static ETW background. The end either determines the dynamics by itself (Weyl *limit point*, LP) or leaves a boundary condition free (*limit circle*, LC). We prove an integral criterion valid for any warp factor (Theorem 4.1). For LDC ends it gives: LC iff $\delta>\delta_{\rm LP}=2\sqrt{(d+1)/(3(d-2))}$, equivalently $a<2(d-2)/(3(d-1))$ (Corollary 4.2). This threshold is not new: it is the computability threshold of Makridou and Puga Gómez [14]; what is new is the warp-independent criterion and the index below. In the conformal frame, every brane mode becomes a Bessel operator with an explicit index
$$\nu=\frac{|\delta^2-\delta_0^2|}{2(\delta^2-\delta_c^2)},\qquad \delta_c^2=\frac{4}{d-2},$$
for minimal coupling. With curvature coupling $\xi$, $\nu^2$ interpolates linearly to $\tfrac14$ at conformal coupling (Theorem 4.3). All ends with $V>0$ near the end, and all kination ends, are LC. The D$p$-brane ends of [1] ($p=1,2,4,5,6$) are LP, D6 marginally. We then ask what the axiom allows at LC ends, in the global half-line model (Theorem 5.2, which applies the extension theory of Bruneau–Dereziński–Georgescu [27] to the index of the end). For $\nu=0$, which covers all kination ends ($a=0$; e.g. USp(32), D7, EFT strings), stability alone selects a unique dynamics: the Friedrichs one. For $0<\nu<1$ (e.g. massive IIA/O8 and the Klebanov–Tseytlin end, both with $\nu=\tfrac13$), the stable dynamics form a one-parameter family. Exactly two of them, F and N, are scale invariant. For conformal coupling, $\nu=\frac12$ at every LDC end with $p<1$. Then F and N are exactly the Dirichlet and Neumann mirrors of our earlier paper [2], realised in the conformal frame (Proposition 5.4).

**Part III (Section 6): can interior observers tell which boundary condition the end carries?** This is the analogue of [2] with the flat mirror replaced by an LDC end. For the classical thermal state we prove an exact **screening theorem** (Theorem 6.1). For each brane mode, the information about the end is carried entirely by the field value at the point of the observation region closest to the end. The relative eigenvalue is $\beta_k=\frac2\pi\sin(\nu\pi)\,K_\nu(kz_1)/I_\nu(kz_1)$, where $z_1$ is the optical (conformal) distance. Consequently the two laws are equivalent (finite Kullback–Leibler divergence) at every positive distance and mutually singular at contact. The divergence grows like $C_{\nu,d}\,A/z_1^{d-2}$ (Corollary 6.3), the analogue of the flat-face law of [2]. For the quantum vacuum we prove equivalence at positive distance and singularity at contact (Theorem 6.2). We give uncertified finite-cutoff Galerkin approximations of the vacuum divergence (numerical).

**Status of the claims.** Propositions 3.1, 3.5, 3.6, 5.1, 5.4, Theorems 3.2, 3.3, 4.1, 4.3, 5.2, 6.1, 6.2 and Corollaries 4.2, 4.4, 5.3, 6.3 are proved, using the imported results named in each proof. Proposition 3.4 relies on an imported theorem on asymptotically autonomous scalar equations. Tables 4 and 5 and the contact growth in Section 6.4 are numerical approximations without certified error bounds. Conjecture 6.4 is a conjecture. Section 7 says what is new and what is not.

---

## 2. The axiom and how it is encoded

We read the axiom as a constraint on *where* mathematical objects may live: only in the interior. In [2] this led to mirror ends, the fixed loci of an isometric involution of a boundaryless space. Here the end is a curvature singularity at finite distance, and no smooth double exists. We therefore encode the axiom more directly, by six rules.

* **(E1) No exterior.** Spacetime is the open manifold $M^\circ=\mathbb R_t\times N\times(0,Y)$ with the metric $g=e^{-2\sigma(y)}(-dt^2+dx^2)+dy^2$, where $N=\mathbb T^{d-2}$ (or $\mathbb R^{d-2}$). The end "$y=0$" is not a point set of spacetime. It is the ideal boundary reached by the incomplete geodesics $y\downarrow0$. We never extend $g$, $\phi$ or any probe field past it, and we never glue in a double or an ambient region.
* **(E2) Interior generation of dynamics.** A probe field's dynamics is a self-adjoint realisation of the wave operator first defined on $C_c^\infty(M^\circ)$, i.e. on configurations vanishing near the end. If the minimal operator is essentially self-adjoint (LP end), the interior alone fixes the dynamics. If not (LC end), any extra condition must be stated through the field's own interior asymptotics, via Wronskian boundary values, never through the values of an exterior field. Self-adjointness makes the boundary symplectic (Wronskian) form vanish and conserves the total energy of the realisation, including its boundary term (Proposition 5.1): no charge and no conserved energy is exchanged with an outside. It does **not** make the local bulk energy flux through the end vanish; for non-Friedrichs realisations energy can be stored in a boundary term.
* **(E3) Stability without a reservoir.** With no exterior to absorb or supply energy, the probe's energy must be bounded below, i.e. its spatial operator must be non-negative.
* **(E4) No external scale (optional, used only where stated).** The exact LDC background is homothetic. A boundary condition that introduces a length absent from the interior geometry is regarded as external information. Scale-invariant (homogeneous) realisations are preferred.
* **(E5) Interior observables.** Data are fields smeared with test functions supported in an interior region $O\subset M^\circ$. "Contact" means that the closure of $O$ meets the ideal boundary. All distances are intrinsic: geodesic ($\Delta$), field-space ($D$) or optical ($z$).
* **(E6) Intrinsic alternatives.** When we ask whether an end "is seen", the competing hypothesis is another admissible end (another self-adjoint realisation), never "a wall with an outside" and never a different exterior.

There is one more interior principle, which we call **interior closure**: realise the dynamics by closing the energy form of interior-supported configurations. This is by definition the Friedrichs extension. It is the only realisation defined from $C_c^\infty(M^\circ)$ and the energy alone (Section 5).

**Relation with [2].** There, Dirichlet and Neumann ends were the odd and even sectors of a $\mathbb Z_2$ quotient [2, Prop. 3.2]. Here, for conformally coupled probes (and for minimal coupling at $\delta^2=2d/(d-2)$), the LDC end *is* such a quotient in the conformal frame. F and N become exactly those two sectors (Proposition 5.4). So the encoding of [2] is the special case $\nu=\frac12$ of the present one.

---

## 3. Part I: exact phase-space structure of local dynamical cobordisms

### 3.1 Exact identities

We use the action $\int\sqrt{-g}\,[\frac12R-\frac12(\partial\phi)^2-V(\phi)]$ and the ansatz of [1]. The equations of motion are [1, (2.3)–(2.5)]:
$$\phi''-(d-1)\sigma'\phi'-V'(\phi)=0,\qquad \tfrac12(d-1)(d-2)\sigma'^2+V-\tfrac12\phi'^2=0,\qquad (d-2)\sigma''=\phi'^2. \tag{3.1}$$
We re-derived them symbolically (`verify.py` V01). Put $k=\sqrt{(d-1)(d-2)}$, $s=\sigma'$, $\psi=\phi'$. Where $s\neq0$, define
$$x=\frac{\psi}{k\,s},\qquad \delta(y)=\delta_0\,|x(y)|,\qquad \delta_0=2\sqrt{\tfrac{d-1}{d-2}} .$$

**Proposition 3.1 (exact identities; proved).** Along every solution of (3.1) with $s\neq0$:
(a) $V=\tfrac12k^2s^2(x^2-1)$ and $a:=V/V_t=1-x^2$. Hence $\delta=2\sqrt{\frac{d-1}{d-2}(1-a)}$ holds *pointwise*, with no asymptotic assumption.
(b) $s'=(d-1)x^2s^2$, and the scalar curvature is $R=(d-1)s^2\big(2(d-1)x^2-d\big)$.
(c) With $\lambda(\phi):=V'(\phi)/V(\phi)$ (where $V\ne0$), $\dfrac{dx}{d\sigma}=(1-x^2)\Big((d-1)x-\tfrac{k}{2}\lambda(\phi)\Big)$.
(d) With $D$ the field distance travelled ($dD=|d\phi|$, on an interval where $x$ has constant sign), $\dfrac{d\log|s|}{d\sigma}=(d-1)x^2$, $\dfrac{dD}{d\sigma}=k|x|$, and therefore
$$\frac{d\log|\sigma'|}{dD}=\frac{\delta}{2}. \tag{3.2}$$

*Proof.* (a) The constraint gives $2V=\psi^2-k^2s^2=k^2s^2(x^2-1)$, and $V_t=V-\frac12\psi^2=-\frac12k^2s^2$. (b) $s'=\psi^2/(d-2)=k^2x^2s^2/(d-2)$, and $R=(d-1)(2\sigma''-d\sigma'^2)$. (c) Differentiate $x=\psi/(ks)$ and use $\psi'=(d-1)s\psi+\lambda V$, $s'=(d-1)x^2s^2$ and (a). This gives $x'=s(1-x^2)((d-1)x-k\lambda/2)$, and $d\sigma=s\,dy$. (d) follows from (b), $d\phi/d\sigma=\psi/s=kx$, and $(d-1)/k=\delta_0/2$. Symbolic check: V02. $\square$

So the parameter $a$ of [1] is minus the potential fraction of the "energy" $\frac12k^2s^2$, and $1-a=x^2$ is the kinetic fraction. Identity (3.2) is exact. It says that the critical exponent is the logarithmic rate at which the slice expansion $|\sigma'|$ grows per unit field distance. Note also that $\sigma''=\psi^2/(d-2)\ge0$, so $s$ is non-decreasing. If $s<0$ somewhere, then $s<0$ on the whole interval to the left, and $\sigma$ increases as $y$ decreases.

### 3.2 Exponential potentials: classification of the ends

Let $V=V_0e^{\lambda\phi}$ with $\lambda>0$ and $V_0\neq0$ (the case $\lambda<0$ follows by $\phi\to-\phi$). Then $\lambda(\phi)\equiv\lambda$, and Proposition 3.1(c) is the autonomous equation
$$\frac{dx}{d\sigma}=F(x):=(1-x^2)\big((d-1)x-(d-1)x_*\big),\qquad x_*=\frac{\lambda}{\delta_0}. \tag{3.3}$$
By Proposition 3.1(a), ${\rm sign}(x^2-1)={\rm sign}(V_0)$ along every solution, so $|x|=1$ is never reached.

**Theorem 3.2 (classification of flat-sliced ends; proved).** Let $d\ge3$, $V=V_0e^{\lambda\phi}$, $\lambda>0$, $\lambda\ne\delta_0$. Let $(\sigma,\phi)$ solve (3.1) near $y_0$ with $\sigma'(y_0)<0$, and put $x_0=x(y_0)$.
(a) Followed towards decreasing $y$, the maximal solution exists on $(y_e,y_0]$ with $y_e>-\infty$. As $y\downarrow y_e$: $\sigma\to+\infty$, $|\sigma'|\to\infty$, $|\phi|\to\infty$, and $x\to x_\infty\in\{+1,-1,x_*\}$. The end is at geodesic distance $y_0-y_e<\infty$.
(b) The end state is:

| potential | $x_0$ | $x_\infty$ | $a_\infty$ | $\delta_\infty$ | $\phi$ at end |
|---|---|---|---|---|---|
| $V_0>0$, $\lambda<\delta_0$ | $x_0>1$ | $1$ | $0$ | $\delta_0$ | $+\infty$ |
| $V_0>0$, $\lambda>\delta_0$ | $x_0>1$ | $x_*$ | $1-\lambda^2/\delta_0^2<0$ | $\lambda$ | $+\infty$ |
| $V_0>0$ | $x_0<-1$ | $-1$ | $0$ | $\delta_0$ | $-\infty$ |
| $V_0<0$, $\lambda<\delta_0$ | $x_*<x_0<1$ | $1$ | $0$ | $\delta_0$ | $+\infty$ |
| $V_0<0$, $\lambda<\delta_0$ | $x_0=x_*$ | $x_*$ | $1-\lambda^2/\delta_0^2\in(0,1)$ | $\lambda$ | $+\infty$ |
| $V_0<0$, $\lambda<\delta_0$ | $-1<x_0<x_*$ | $-1$ | $0$ | $\delta_0$ | $-\infty$ |
| $V_0<0$, $\lambda>\delta_0$ | $-1<x_0<1$ | $-1$ | $0$ | $\delta_0$ | $-\infty$ |

(c) The fixed points $\pm1$ and $x_*$ of (3.3) are hyperbolic. $x\to x_\infty$ exponentially in $\sigma$, at rate $\gamma=|F'(x_\infty)|$, where $F'(1)=-2(d-1)(1-\lambda/\delta_0)$, $F'(-1)=-2(d-1)(1+\lambda/\delta_0)$ and $F'(x_*)=(d-1)(1-x_*^2)$.
(d) (Genericity.) The space of solutions is three-dimensional: initial data $(\phi,\psi,\sigma,s)$ at $y_0$ subject to the constraint. Ends with $0<a_\infty<1$ ($V_0<0$, $\lambda<\delta_0$) occur exactly on the codimension-one submanifold $\{x_0=x_*\}$. This submanifold consists of the exact scaling solutions $\phi=-\frac{2}{\lambda}\log(y-y_e)+{\rm const}$, $e^{-\sigma}\propto(y-y_e)^{p}$. Every other end has $a_\infty=0$, or $a_\infty=1-\lambda^2/\delta_0^2<0$ when $V_0>0$ and $\lambda>\delta_0$.

*Proof.* Work in the time $\sigma$. Equation (3.3) has a polynomial right-hand side. Its solutions starting in the invariant intervals $(1,\infty)$, $(-\infty,-1)$, $(-1,x_*)$, $(x_*,1)$ (for $x_*<1$) stay bounded for all $\sigma\ge\sigma_0$: for $|x|>1$ large, $F$ has the sign of $-x$. So each solution is monotone and converges to the fixed point that attracts in its interval. This gives the table, by inspecting the sign of $F$. Next reconstruct $\log|s|=\log|s_0|+(d-1)\int_{\sigma_0}^\sigma x^2$, $\phi=\phi_0+k\int x$, and $y=y_0+\int_{\sigma_0}^\sigma ds'/s$. The constraint propagates, because $\frac{d}{d\sigma}\log(s^2(x^2-1))=2(d-1)x^2+\frac{2xF(x)}{x^2-1}=\lambda kx=\frac{d}{d\sigma}\log e^{\lambda\phi}$. So this is a solution of (3.1), and by uniqueness it is *the* solution. Since $x_\infty\ne0$, $|s|$ grows exponentially in $\sigma$, so $y\to y_e=y_0-\int_{\sigma_0}^\infty d\sigma/|s|>-\infty$, while $|s|$, $\sigma$ and $|\phi|$ diverge. Hence $(y_e,y_0]$ is the maximal interval. (c) is the computation of $F'$. (d) The condition $x_0=x_*$ is one smooth equation on the data. On it $x\equiv x_*$, and the reconstruction gives the exact power laws. $\square$

Integrations of the *original* second-order system (3.1) confirm the table for 36 random initial data in $d=4,5,10$ (V03).

*Remarks.* (i) The kination ends $x_\infty=\pm1$ are the timelike (domain-wall) analogues of the kinetic-dominated, "stiff" Kasner-type singularities of scalar-field cosmology [38]. The scaling ends are the analogues of scaling cosmologies. Equation (3.3) is the domain-wall transcription, through the domain-wall/cosmology correspondence $V\to-V$ [18], of the phase-plane analyses of Halliwell, Copeland–Liddle–Wands and Heard–Wands [15–17]. In $d=4$ the threshold is $\lambda^2=6$, as in [17]. What is new here is the identification $a=1-x^2$ and the consequences for ETW branes stated in (a)–(d) and below.
(ii) The threshold $\lambda=\delta_0$ also separates "neutral" from "charged" ETW branes in the closed-form solutions of Blumenhagen–Kneißl–Wang [8]. It also bounds the "allowed range" proposed in [14], and it marks the kination/scaling dichotomy of [13]. Theorem 3.2 adds which end is *generic* for a given potential: scaling ends with $\delta<\delta_0$, such as the D-brane entries of [1, Table 1] with $0<a<1$, are fine-tuned within single-exponential models.

### 3.3 Scaling relations with constants and error terms

**Theorem 3.3 (scaling relations; proved).** Let $V\in C^1$ and let a solution of (3.1) on $(y_e,y_0]$ have $\sigma'<0$, $\sigma\to+\infty$ as $y\downarrow y_e$, and $x\to x_\infty\ne0$. Put $\Delta=y-y_e$, $p=1/((d-1)x_\infty^2)=4/((d-2)\delta_\infty^2)$ and $D=|\phi(y)-\phi(y_0)|$. Then:
(i) $\Delta\,|\sigma'|\to p$;
(ii) $|R|\,\Delta^2\to(d-1)\,p\,|2-dp|$;
(iii) (exact) $\log|\sigma'(y)|=\log|\sigma'(y_0)|+\tfrac12\int_0^{D(y)}\delta\,dD'$. Hence $\log\Delta=-\frac12\int_0^D\delta\,dD'+\log\frac{p}{|\sigma'(y_0)|}+o(1)$, and $\log\Delta/D\to-\delta_\infty/2$. If moreover $p\ne2/d$, then $\log|R|/D\to\delta_\infty$;
(iv) $|V|\Delta^2\to\frac12k^2|a_\infty|p^2$, with $a_\infty=1-x_\infty^2$. For $V=V_0e^{\lambda\phi}$ the tadpole $T=V'$ satisfies $\Delta=\big(\tfrac12\lambda k^2|a_\infty|p^2\big)^{1/2}|T|^{-1/2}(1+o(1))$ when $a_\infty\neq0$;
(v) if $|x-x_\infty|\le Ce^{-\gamma\sigma}$ (true for every end of Theorem 3.2), then all $o(1)$ above are $O(\Delta^{\gamma p})$. In particular
$$\sigma=-p\log\Delta+\sigma_e+O(\Delta^{\gamma p}),\quad D=-\tfrac{2}{\delta_\infty}\log\Delta+D_e+O(\Delta^{\gamma p}),\quad \Delta=C_1e^{-\delta_\infty D/2}\big(1+O(\Delta^{\gamma p})\big). \tag{3.4}$$

*Proof.* (i) $\Delta(\sigma)=\int_\sigma^\infty d\tau/|s(\tau)|$ and $|s(\tau)|=|s(\sigma)|\exp\big((d-1)\int_\sigma^\tau x^2\big)$. So $\Delta|s|=\int_0^\infty\exp\big(-(d-1)\int_0^ux(\sigma+v)^2dv\big)du$, which tends to $\int_0^\infty e^{-u/p}du=p$ by dominated convergence, since $x^2\ge x_\infty^2/2$ eventually. (ii) Combine Proposition 3.1(b) with (i). (iii) Integrate (3.2), then use (i). (iv) Use Proposition 3.1(a), (i), and $T=\lambda V$. (v) $\int_\sigma^\infty|x^2-x_\infty^2|=O(e^{-\gamma\sigma})$ gives $\log|s|=(d-1)x_\infty^2\sigma+c+O(e^{-\gamma\sigma})$. The same estimate in (i) gives $\Delta|s|=p+O(e^{-\gamma\sigma})$. Hence $\sigma=-p\log\Delta+c'+O(\Delta^{\gamma p})$. The formula for $D$ follows from $dD/d\sigma=k|x|$ and $k|x_\infty|p=2/\delta_\infty$. $\square$

Numerically, $\Delta|\sigma'|/p$ and $|R|\Delta^2$ agree with (i)–(ii) to $10^{-3}$ along all 36 solutions, and to $10^{-5}$ for the massive-IIA exponent $\lambda=5/\sqrt2$ in $d=10$, where $p=1/25$ (V04).

*Interior range-finder.* Item (i) has an interior reading. The distance to the end can be read off, asymptotically, from two local interior quantities at the observer's slice: the expansion $\sigma'$ (the mean curvature of the slice divided by $-(d-1)$) and the kinetic fraction $x$. Namely $\Delta\simeq1/((d-1)x^2|\sigma'|)$. No reference to anything beyond the end is needed. The scaling relations of [1] are statements about interior data, with the precise constants given in (i)–(iv).

**Proposition 3.4 (asymptotically exponential potentials; proved, using an imported theorem).** Suppose $V\ne0$ for large $\phi$, $\lambda(\phi)=V'/V\to\lambda_\infty\in[0,\infty)$, and a solution reaches $\phi\to+\infty$ at an end with $\sigma\to\infty$. Then $x\to x_\infty\in\{1,\lambda_\infty/\delta_0\}$. In particular $a\to1$ (i.e. $x_\infty=0$) is possible only if $\lambda_\infty=0$.

*Proof.* Equation (3.3) with $\lambda$ replaced by $\lambda(\phi(\sigma))\to\lambda_\infty$ is an asymptotically autonomous scalar equation, and $x$ stays bounded by the sign argument of Theorem 3.2. By the theory of asymptotically autonomous equations (**imported** [33]), the $\omega$-limit set of a bounded solution is a compact connected set that is chain recurrent for the limit flow. For a scalar flow with isolated equilibria, such a set is a single equilibrium. The equilibria with $x>0$ are $1$ and $\lambda_\infty/\delta_0$. $\square$

### 3.4 The boundary case $a\to1$

By Proposition 3.4, $a\to1$ requires potentials that grow more slowly than any exponential. The following family is exact.

**Proposition 3.5 (finite-distance ends with $a\to1$ and power-law scaling; proved).** Let $c>0$ and $\beta=4(d-1)c$. For $\phi>2kc$ define
$$V_c(\phi)=\tfrac12k^2\Big(\frac{\phi^2}{4k^2c}\Big)^{\beta/2}\Big(\frac{4k^2c^2}{\phi^2}-1\Big)\ \ (<0),\qquad\text{so } V_c\sim-\tfrac12k^2(4k^2c)^{-\beta/2}\phi^\beta .$$
The parametric curve $x=\sqrt{c/\sigma}$, $\sigma'=-\sigma^{(d-1)c}$, $\phi=2k\sqrt{c\sigma}$, $dy=d\sigma/\sigma'$ ($\sigma\ge\sigma_0>c$) solves (3.1). Along it $a=1-c/\sigma\to1$ and $\delta\to0$. The end $\sigma\to\infty$ is at finite distance iff $\beta>4$. In that case
$$\Delta=\frac{\sigma^{1-(d-1)c}}{(d-1)c-1}\propto D^{-(\beta-4)/2},\qquad |R|\propto D^{\beta},\qquad |R|\,\Delta^2\propto D^4\to\infty .$$
So at $a\to1$ the end persists while both exponential relations of [1] become power laws, and the relation $|R|\sim\Delta^{-2}$ also fails.

*Proof.* Substitute into (3.1); the three residuals vanish identically (symbolic check, V06). The formulas follow from Proposition 3.1 with $\Delta=\int_\sigma^\infty\tau^{-(d-1)c}d\tau$. $\square$

This solution tracks the moving fixed point $x_*(\phi)=\lambda(\phi)/\delta_0=2kc/\phi$, which is repelling for $V<0$. So, like the $0<a<1$ ends of Theorem 3.2, it is fine-tuned. This is consistent with the remark in [1] that $a=1$ allows power-like potentials.

### 3.5 Curved slices

Let $ds^2_{d-1}$ have constant scalar curvature $K$. The equations are [1, (A.1)–(A.3)] (re-derived in V01). Put $\Omega=e^{2\sigma}K/(k^2s^2)$, the curvature fraction.

**Proposition 3.6 (curved slices; proved).** For $V=V_0e^{\lambda\phi}$:
$$\frac{dx}{d\sigma}=(1-x^2-\Omega)\big((d-1)x-\tfrac{k\lambda}{2}\big)+(d-2)x\,\Omega,\qquad \frac{d\Omega}{d\sigma}=2\Omega\big(1-(d-1)x^2-\Omega\big),$$
and $2V=k^2s^2(x^2-1+\Omega)$.
(a) At a flat end $(x_\infty,0)$ the Jacobian is triangular, with eigenvalues $F'(x_\infty)$ and $2(1-1/p)$. Every generic end of Theorem 3.2 has $p<1$ ($p=\frac1{d-1}$ for kination, $p=\frac{1}{(d-1)x_*^2}<\frac1{d-1}$ for $V_0>0$ scaling), so it is a hyperbolic sink. Hence curvature is asymptotically irrelevant, $\Omega=O(e^{-2(1/p-1)\sigma})$, for an open set of curved solutions. This recovers [1, App. A] for $a<\frac{d-2}{d-1}$, i.e. $p<1$.
(b) The conical points $x_c=2/(k\lambda)$, $\Omega_c=1-\frac{4}{(d-2)\lambda^2}$ have $p=1$, $a=\frac{d-2}{d-1}$ and $\delta=\lambda$ (the second class in [1, App. A]). Their Jacobian has trace $d-2>0$. So they are never attractors: conical ends are non-generic.

*Proof.* As in Proposition 3.1, with $s'=s^2((d-1)x^2+\Omega)$ from (A.3). The Jacobian entries and the values of $a$ and $p$ at $(x_c,\Omega_c)$ are computed in V07. A hyperbolic sink attracts a neighbourhood (linearised stability). $\square$

### 3.6 The examples of [1]

From Table 1 of [1] we recompute the exact values $a=1-\frac{(d-2)\delta^2}{4(d-1)}$ and $p=\frac{4}{(d-2)\delta^2}$ (V05). They match the profiles quoted there: for example $\sigma\simeq-\frac1{25}\log y$ for massive IIA and $\sigma\simeq-\log y$ for D5. In single-exponential language, the $a=0$ entries (USp(32), D7, EFT string, and the bubble of nothing, whose slices are curved) are kination ends. The $a<0$ entries (massive IIA, Klebanov–Tseytlin) are generic scaling ends. The $0<a<1$ entries (D$p$, D2/D6) are fine-tuned scaling ends. These examples come from multi-field reductions, so this is a statement about their single-scalar local models, not about the full string solutions.

---

## 4. Part II: does the end determine the dynamics? (LP versus LC)

### 4.1 Probe fields

On $M^\circ$ (rule E1) consider a test scalar $\chi$ with $(\Box-m^2-\xi R)\chi=0$. The spacetime is static. Following Wald, Horowitz–Marolf and Ishibashi–Hosoya [19–21], the dynamics is $\partial_t^2\chi=-A\chi$, with the spatial operator
$$A=-e^{(d-3)\sigma}\partial_y\big(e^{-(d-1)\sigma}\partial_y\big)-\Delta_N+(m^2+\xi R)e^{-2\sigma}\quad\text{on }L^2\big(N\times(0,Y),\,e^{-(d-3)\sigma}dx\,dy\big),$$
defined first on $C_c^\infty$ (rule E2). The far end $y=Y$ is held fixed: either $Y=\infty$ with limit-point behaviour, or a fixed self-adjoint condition. The LP/LC classification of this section is local at $y=0$ and holds in both cases; the stability and detectability results of Sections 5–6 assume the global half-line model stated before Theorem 5.2. On $N=\mathbb T^{d-2}$, $A=\bigoplus_kA_k$ over brane momenta $k$. Each $A_k$ is a Sturm–Liouville operator, and $A$ is essentially self-adjoint iff every $A_k$ is LP at $y=0$. Following [19], we call the end **quantum complete** for the probe if this holds.

### 4.2 An integral criterion for any warp factor

**Theorem 4.1 (proved).** Let $\sigma\in C^2(0,Y)$ with $e^{-\sigma}$ bounded near $0$, and let $\xi=0$. For every $m\ge0$ and every $k$, $A_k$ is LC at $y=0$ iff
$$I_\sigma:=\int_0^c e^{-(d-3)\sigma(y)}\Big(\int_y^c e^{(d-1)\sigma(s)}ds\Big)^2dy<\infty .$$

*Proof.* Multiplying by the weight $W=e^{-(d-3)\sigma}$, the eigenvalue equation $A_ku=\Lambda u$ is $-(Pu')'+(k^2+m^2e^{-2\sigma})Wu=\Lambda Wu$ with $P=e^{-(d-1)\sigma}$. The $k^2$ term is a shift of $\Lambda$. Multiplication by $m^2e^{-2\sigma}$ is a bounded symmetric operator $B$ on $L^2((0,c),W)$. Adding a bounded symmetric operator changes neither the minimal domain nor the maximal domain of a Sturm–Liouville operator. So it does not change $\dim D_{\max}/D_{\min}$, which by von Neumann's formulas equals $2$ in the LC case and $1$ in the LP case (with the regular end $c$ contributing $1$ in both). Thus we may take $k=m=0$ and $\Lambda=0$. The equation $(Pu')'=0$ has the solutions $u_1=1$ and $u_2(y)=\int_y^ce^{(d-1)\sigma}$. Here $u_1\in L^2(W)$ because $W$ is bounded. By the Weyl alternative (**imported** [24, 25]: LC iff all solutions are in $L^2$ near the endpoint, for one, equivalently every, $\Lambda$), the end is LC iff $u_2\in L^2((0,c),W)$, i.e. iff $I_\sigma<\infty$. $\square$

**Corollary 4.2 (LDC ends; proved).** Suppose $C^{-1}y^{-p}\le e^{\sigma(y)}\le Cy^{-p}$ near $0$. This holds for every end of Theorem 3.2, by (3.4). Then the end is LC for massless and massive minimally coupled probes iff
$$p<\frac{3}{d+1}\iff \delta>\delta_{\rm LP}:=2\sqrt{\frac{d+1}{3(d-2)}}\iff a<a_{\rm LP}:=\frac{2(d-2)}{3(d-1)} .$$
The same conclusion holds if only $\sigma=-p\log y+o(\log y)$ and $p\ne3/(d+1)$.

*Proof.* With the two-sided bounds, $u_2\asymp y^{1-(d-1)p}$ if $(d-1)p>1$, $u_2\asymp\log(1/y)$ if $(d-1)p=1$, and $u_2$ is bounded if $(d-1)p<1$. Then $I_\sigma\asymp\int_0y^{2-(d+1)p}dy$ in the first case, and $I_\sigma<\infty$ in the other two. In those two cases $p\le\frac1{d-1}<\frac3{d+1}$. The borderline $p=3/(d+1)$ gives $\int_0dy/y=\infty$, so LP. For $o(\log y)$ errors, compare with $y^{-p\pm\epsilon}$. The equivalences use $p=4/((d-2)\delta^2)$ and $p=1/((d-1)(1-a))$. Closed forms and the limits $\epsilon\to0$ are checked in V10. $\square$

Thus the LC/LP threshold is an exponent of the same type as $\delta_0$ and the other special values: $\delta_c<\delta_{\rm LP}<\sqrt{2d/(d-2)}<\delta_0$ (Table 1).

**Corollary 4.4 (single-exponential models; proved).** In the models of Theorem 3.2, every end attained by an open set of solutions is LC for minimally coupled probes. The LP ends occur only on the fine-tuned scaling solutions with $V_0<0$ and $\lambda\le\delta_{\rm LP}$.

*Proof.* Kination ends have $p=\frac1{d-1}<\frac3{d+1}$. Generic scaling ends have $\delta=\lambda>\delta_0>\delta_{\rm LP}$. $\square$

**D6 and D7 from their exact metrics.** We apply Theorem 4.1 directly to the exact reduced metrics of [1, (4.13)–(4.21)], with $\rho=r_0=1$. For D6 ($d=8$, $p=\frac13=\frac3{d+1}$) the integral grows by the constant $4.8501$ per $2.1$ decades of $r$, i.e. logarithmically: LP, marginal. The power corrections in $Z=1+\rho/r$ give two-sided bounds, so Corollary 4.2 applies rigorously. For D7 ($p=\frac18$) $I_\sigma$ converges: LC (V10).

### 4.3 Bessel normal form and the index of the end

For the exact LDC background $e^{-\sigma}=y^p$ with $p<1$, use the optical (conformal) coordinate $z=y^{1-p}/(1-p)$. Then $g=\Omega(z)^2(-dt^2+dx^2+dz^2)$ with $\Omega=y^p$. The end is at optical distance $z=0$ iff $p<1$.

**Theorem 4.3 (Bessel normal form; proved).** Let $p<1$. The unitary map $u\mapsto\Omega^{(d-2)/2}u$ from $L^2(y^{p(d-3)}dy)$ to $L^2(dz)$ takes $A_k$ to
$$H_\nu+k^2+m^2\Omega(z)^2,\qquad H_\nu=-\frac{d^2}{dz^2}+\frac{\nu^2-\frac14}{z^2},$$
where $m^2\Omega^2$ is bounded near $z=0$, and
$$\nu_0=\Big|q-\tfrac12\Big|=\frac{|(d-1)p-1|}{2(1-p)}=\frac{(d-1)|a|}{2(d-2-(d-1)a)}=\frac{|\delta^2-\delta_0^2|}{2(\delta^2-\delta_c^2)},\qquad \nu^2=\Big(1-\frac{\xi}{\xi_c}\Big)\nu_0^2+\frac{\xi}{4\xi_c}, \tag{4.1}$$
with $q=\frac{p(d-2)}{2(1-p)}$, $\delta_c^2=\frac4{d-2}$ and $\xi_c=\frac{d-2}{4(d-1)}$. Consequently the end is LP iff $\nu^2\ge1$ and LC iff $\nu^2<1$; the subcase $\nu^2<0$ is the unstable case of Theorem 5.2(d). If $p\ge1$, the end is LP for every $m$, $\xi$ and $k$.

*Proof.* For $g=\Omega^2(\eta)$ the wave equation gives $A=-\Omega^{-(d-2)}\partial_z\Omega^{d-2}\partial_z-\Delta_N+(m^2+\xi R)\Omega^2$. The Liouville substitution gives the potential $V_{\rm eff}=(\Omega^{h})''/\Omega^{h}$ with $h=\frac{d-2}{2}$. Since $\Omega^h\propto z^q$, $V_{\rm eff}=q(q-1)/z^2$. The conformal transformation law of the scalar curvature gives $\xi R\Omega^2=-(\xi/\xi_c)V_{\rm eff}$. Hence the coefficient is $(1-\xi/\xi_c)q(q-1)=\nu^2-\frac14$. The identity $R=(d-1)p(2-dp)/y^2$ is checked too (V08). The equalities in (4.1) are algebra (V09). LP iff $\nu\ge1$ is the classical criterion for $-d^2+c/z^2$: LP iff $c\ge\frac34$ (**imported** [26, Thm X.10], [27]). If $p\ge1$, then $z\to-\infty$ at the end. For $p>1$ the potential tends to $0$ and the mass and $\xi$ terms are bounded, so the end is LP as an infinite endpoint with potential bounded below ([25]); for $p=1$ all terms are bounded. $\square$

**Remark (effective dimension).** $H_\nu$ is the radial ($s$-wave) part of the Laplacian of a flat space of dimension $D_{\rm eff}=2+2\nu$, with the end playing the role of the removed origin. LP for $\nu\ge1$ matches the classical fact that $-\Delta$ on $C_c^\infty(\mathbb R^n\setminus0)$ is essentially self-adjoint iff $n\ge4$: such an end is too small for a probe to see.

**Table 1.** Special exponents ($\delta_c$: $p=1$; $\delta_{\rm LP}$: $\nu=1$; $\delta_{\rm m}=\sqrt{2d/(d-2)}$: $\nu=\frac12$, $R\simeq0$; $\delta_0$: kination, $\nu=0$).

| $d$ | $\delta_c$ | $\delta_{\rm LP}$ | $\delta_{\rm m}$ | $\delta_0$ | $a_{\rm LP}$ |
|---|---|---|---|---|---|
| 3 | 2.0000 | 2.3094 | 2.4495 | 2.8284 | 0.3333 |
| 4 | 1.4142 | 1.8257 | 2.0000 | 2.4495 | 0.4444 |
| 5 | 1.1547 | 1.6330 | 1.8257 | 2.3094 | 0.5000 |
| 8 | 0.8165 | 1.4142 | 1.6330 | 2.1602 | 0.5714 |
| 10 | 0.7071 | 1.3540 | 1.5811 | 2.1213 | 0.5926 |

As functions of $\delta$, $\nu_0$ falls from $+\infty$ at $\delta_c$ to $1$ at $\delta_{\rm LP}$, to $\frac12$ at $\delta_{\rm m}$ and to $0$ at $\delta_0$. It then rises towards $\frac12$ as $\delta\to\infty$. Hence **every end with $V>0$ near the end ($a<0$) has $0<\nu_0<\frac12$ and is LC.**

**Table 2.** The examples of [1] (minimal coupling; exact rationals, V05, V21).

| example | $d$ | $a$ | $p$ | $\nu_0$ | class |
|---|---|---|---|---|---|
| massive IIA (O8) | 10 | $-16/9$ | $1/25$ | $1/3$ | LC |
| USp(32) string | 10 | $0$ | $1/9$ | $0$ | LC |
| D7 | 9 | $0$ | $1/8$ | $0$ | LC |
| D6 | 8 | $4/7$ | $1/3$ | $1$ | LP (marginal) |
| D5 | 7 | $5/6$ | $1$ | — | LP ($p\ge1$) |
| D4 | 6 | $24/25$ | $5$ | — | LP ($p\ge1$) |
| Klebanov–Tseytlin | 5 | $-3/2$ | $1/10$ | $1/3$ | LC |
| bubble of nothing$^*$ | 4 | $0$ | $1/3$ | $0$ | LC |
| D2 | 4 | $20/21$ | $7$ | — | LP ($p\ge1$) |
| D2/D6 on $T^4\times S^2$ | 4 | $2/3$ | $1$ | — | LP ($p\ge1$) |
| D1 | 3 | $3/4$ | $2$ | — | LP ($p\ge1$) |
| EFT string | 3 | $0$ | $1/2$ | $0$ | LC |

$^*$Witten's bubble of nothing [34] has curved Euclidean slices. The entry refers to its flat-sliced local model, which has the same $a$ and $p$ (Proposition 3.6(a)).

So the D$p$ ends of [1] ($p=1,2,4,5,6$) are quantum complete for minimally coupled $d$-dimensional probes. The ends with $V>0$ (O8, KT) and all kination ends are not. For conformally coupled probes every end with $p<1$ has $\nu=\frac12$ and is LC, including D6.

---

## 5. What the axiom allows at an LC end

**Proposition 5.1 (what self-adjointness conserves; proved).** Let $\tilde A$ be any self-adjoint realisation of $A_k$, and suppose in addition that $\tilde A$ is bounded below (rule E3), with closed quadratic form $\mathfrak a$.
(a) For $u,v\in D(\tilde A)$ the boundary symplectic form $\lim_{y\downarrow0}e^{-(d-1)\sigma}(\bar u\,v'-\bar u'\,v)$ vanishes. Hence the Klein–Gordon charge (symplectic) current through the end vanishes for every pair of solutions generated by $\tilde A$.
(b) For every solution $u(t)=\cos(t\tilde A^{1/2})u_0+\tilde A^{-1/2}\sin(t\tilde A^{1/2})u_1$ with finite energy, the form energy $E_{\tilde A}[u]=\tfrac12\Vert\partial_tu\Vert^2+\tfrac12\mathfrak a[u]$ is independent of $t$.
(c) The local bulk energy flux through the end need not vanish. For the half-line operator $-\partial_z^2$ (the case $\nu=\frac12$ in the conformal frame) with the Robin condition $u_z(t,0)=h\,u(t,0)$, $h>0$, one has $\mathfrak a[u]=\int_0^\infty|u_z|^2dz+h|u(0)|^2$, and the canonical bulk flux through $z=0$ is $-u_t u_z|_{z=0}=-\tfrac h2\,\partial_t|u(t,0)|^2$, which is non-zero for generic data. The bulk energy $\tfrac12\int(|u_t|^2+|u_z|^2)$ changes, and the boundary term $\tfrac h2|u(t,0)|^2$ compensates it.

*Proof.* (a) Green's formula on $(\epsilon,c)$ and $\langle\tilde Au,v\rangle=\langle u,\tilde Av\rangle$. (b) Spectral calculus: $\Vert\tilde A^{1/2}u(t)\Vert^2+\Vert\partial_tu(t)\Vert^2$ is constant, and $\Vert\tilde A^{1/2}w\Vert^2=\mathfrak a[w]$ on the form domain. (c) Direct computation with the stated form; $\partial_t\tfrac12\int_0^\infty(|u_t|^2+|u_z|^2)=-\mathrm{Re}\,(\bar u_tu_z)|_{z=0}$ after integration by parts. $\square$

We stress what this does and does not say. The Wronskian of (a) controls the symplectic (charge) form. The energy current involves the product of a time derivative and a normal derivative, and it is not this Wronskian with $v=\partial_tu$. For the Friedrichs realisation in the cases $\nu=\frac12$ (Dirichlet) and for the Neumann realisation ($h=0$), the bulk flux vanishes too. For a general admissible realisation, rule (E2) forbids exchange of charge and of the *total* conserved energy with an outside, but energy can be stored in a boundary term defined from the field's own interior asymptotics. We work with the field equation in the conformal frame. We do not treat the transformation of the stress tensor to the physical singular metric, nor possible divergent boundary contributions there. The remaining freedom at an LC end is a *reflection law*. Let $0\le\nu<1$, $m=0$. Every $u$ in the maximal domain has boundary values $(b_0,b_1)$ defined through Wronskians with $z^{1/2\mp\nu}$, so that formally $u\sim b_0z^{1/2-\nu}+b_1z^{1/2+\nu}$ for $\nu>0$, and $u\sim b_0\sqrt z\log z+b_1\sqrt z$ for $\nu=0$. The self-adjoint realisations of $H_\nu$ are given by a real ratio $[b_0:b_1]$ (**imported** [27, 28]). We write $H_{\nu,t}$ for the condition $b_1=t\,b_0$ ($t\in\mathbb R$), $H_{\nu}^F$ for $b_0=0$ ($t=\infty$), and $H_\nu^N:=H_{\nu,0}$. For $\nu=0$, write $H_0^{(\ell)}$ for $u\sim c\sqrt z\log(z/\ell)$, $\ell>0$.

**Global model (assumption for Theorem 5.2, Corollary 5.3 and Section 6).** From here on the LC end is modelled by the *half-line* operator $H_\nu$ on $L^2(0,\infty)$: the exact LDC end with $p<1$ and no far end ($Y=\infty$, so $z\in(0,\infty)$ in the conformal frame), with the realisation at $z=0$ as the only freedom. The far endpoint $z=\infty$ is then LP, the essential spectrum is $[0,\infty)$, and $\sqrt z\,K_\nu(\kappa z)$ is, up to a factor, the unique solution square-integrable at infinity. These are properties of the global half-line model, not consequences of the local power law alone. Theorem 4.1, Corollary 4.2 and Theorem 4.3 (LP/LC classification) are local and do not need this assumption. Remark 5.3a shows that the stability conclusions can fail for a finite far end.

**Theorem 5.2 (stability and homogeneity on the half-line model; proved).** Assume the global half-line model above.
(a) $H_\nu^F$ is the Friedrichs extension: the closure of the energy form on $C_c^\infty$, i.e. the interior closure of Section 2. Its boundary condition selects the principal solution, $z^{1/2+\nu}$ for $\nu>0$ and $\sqrt z$ for $\nu=0$.
(b) $\nu=0$: every non-Friedrichs realisation $H_0^{(\ell)}$ has exactly one negative eigenvalue, $-\kappa^2$ with $\kappa=2e^{-\gamma_E}/\ell$. Hence **$H_0^F$ is the only non-negative realisation**. (This is the radial form of the fact that every point interaction in two dimensions has a bound state [37].)
(c) $0<\nu<1$: $H_{\nu,t}$ has a negative eigenvalue iff $t<0$. It is then unique, $-\kappa^2$ with $(\kappa/2)^{2\nu}\Gamma(1-\nu)/\Gamma(1+\nu)=-t$. The non-negative realisations are exactly $t\in[0,\infty]$, a closed interval from $N$ to $F$. Exactly two of them, $t=0$ ($N$) and $t=\infty$ ($F$), commute with dilations.
(d) If $\nu^2<0$, no self-adjoint realisation is bounded below (**imported** [27]).
Parts (a)–(c) for the half-line homogeneous operator are contained in the analysis of Bruneau, Dereziński and Georgescu [27] (in particular their Propositions 4.19 and 4.21 and their results on homogeneous realisations): the non-negative interval of extensions, the two homogeneous extensions for $0<\nu<1$ and the uniqueness of the non-negative extension at $\nu=0$. What Theorem 5.2 adds is the identification of the index $\nu$ of an ETW end (Theorem 4.3), so that these known facts become statements about dynamical-cobordism ends. We include short proofs to keep the paper self-contained.
For a massless probe with $N=\mathbb R^{d-2}$ (or a torus with its zero mode), ${\rm inf\,spec}\,A=\inf{\rm spec}\,H$, so (E3) is equivalent to the non-negativity of $H$.

*Proof.* (a) The Friedrichs extension of a Sturm–Liouville operator with an LC, non-oscillatory endpoint is defined by the principal solution there (**imported** [36]). Since $z^{1/2+\nu}/z^{1/2-\nu}\to0$ and $\sqrt z/(\sqrt z\log z)\to0$, the principal solutions are as stated. (b)–(c) The essential spectrum is $[0,\infty)$ for every realisation. An eigenvalue $-\kappa^2<0$ must have the eigenfunction $\sqrt zK_\nu(\kappa z)$, the only solution in $L^2$ at $\infty$. It is admissible iff its boundary values satisfy the condition. From $K_\nu=\frac{\pi}{2\sin\nu\pi}(I_{-\nu}-I_\nu)$, the boundary ratio is $b_1/b_0=-(\kappa/2)^{2\nu}\Gamma(1-\nu)/\Gamma(1+\nu)<0$, which can equal $t$ only if $t<0$, and then for exactly one $\kappa$. For $\nu=0$, $K_0(x)=-\log(x/2)-\gamma_E+O(x^2\log x)$, so $\sqrt zK_0(\kappa z)\propto\sqrt z\log(z/\ell)$ with $\kappa=2e^{-\gamma_E}/\ell$. Dilations $U_\lambda u(z)=\lambda^{1/2}u(\lambda z)$ map the condition $t$ to $\lambda^{2\nu}t$, so only $t\in\{0,\infty\}$ are invariant. For $\nu=0$ they map $\ell$ to $\ell/\lambda$, so only $F$ is invariant. Numerical confirmation: V11. $\square$

**Corollary 5.3 (internal determination of the dynamics; proved).** For minimally or non-minimally coupled massless probes on exact LDC ends, in the global half-line model for the second, third and fourth items:
* $\nu\ge1$ or $p\ge1$ (e.g. the D$p$ ends, $p=1,2,4,5,6$): the interior determines the dynamics (rule E2 alone).
* $\nu=0$ (all kination ends for $\xi=0$: USp(32), D7, EFT string, bubble of nothing): the interior plus stability (E2+E3) determine it uniquely; it is $F$.
* $0<\nu<1$ (e.g. massive IIA/O8 and Klebanov–Tseytlin, $\nu=\frac13$; every end with $V>0$ near the end): E2+E3 leave the interval $[N,F]$. Adding E4 leaves $\{N,F\}$. Interior closure selects $F$.
* $\nu^2<0$: no stable dynamics exists, and such a probe is incompatible with the end. By (4.1), $\nu^2=\nu_0^2+\frac{\xi}{\xi_c}\big(\frac14-\nu_0^2\big)$, so $\nu^2<0$ exactly in the following parameter ranges: for $\nu_0<\frac12$, iff $\xi<-\xi_c\,\nu_0^2/(\frac14-\nu_0^2)$ (in particular, at kination ends, $\nu_0=0$, iff $\xi<0$); for $\nu_0>\frac12$, iff $\xi>\xi_c\,\nu_0^2/(\nu_0^2-\frac14)$; for $\nu_0=\frac12$, never. (The earlier statement of this item omitted the negative couplings.)

**Remark 5.3a (a finite far end can change the stability conclusions).** Take $H_0=-\frac{d^2}{dz^2}-\frac1{4z^2}$ on $(0,Z)$ with Dirichlet condition at $Z$ and the non-Friedrichs condition $u\sim c\sqrt z\log(z/Z)$ at $0$. The function $\sqrt z\log(Z/z)$ satisfies both conditions, solves $H_0u=0$ and is positive in $(0,Z)$. By Sturm oscillation theory, $0$ is then the lowest eigenvalue. So this realisation is non-negative and is not Friedrichs, unlike the half-line case of Theorem 5.2(b). Uniqueness from stability is therefore a property of the half-line model, and it does not follow for a spacetime that is merely asymptotic to a kination end near $z=0$.

**Proposition 5.4 ($\nu=\frac12$ is the mirror of [2]; proved).** If $\nu=\frac12$ (conformal coupling at any end with $p<1$, or minimal coupling at $\delta=\delta_{\rm m}$), then $H^F_{1/2}$ and $H^N_{1/2}$ are the Dirichlet and Neumann Laplacians on the half line in the conformal frame. They are the odd and even sectors of the reflection $z\mapsto-z$ of the line, as in [2, Prop. 3.2]. The vacuum covariances differ by the image kernel $(1/\pi)K_0(k(z+z'))$ (V16).

*Proof.* $\nu=\frac12$ removes the potential: $H=-d^2/dz^2$, with $F$ given by $u(0)=0$ and $N$ by $u'(0)=0$. Then [2, Prop. 3.2] applies to $-\partial_z^2+k^2$. $\square$

The reflection here acts on an auxiliary conformal double. Only the quotient, the half line $z>0$, is the Universe, exactly as in [2].

---

## 6. Part III: can the interior detect the end's boundary condition?

### 6.1 Setting

Take the global half-line model of Section 5 (exact LDC end with $p<1$, $Y=\infty$) with $0<\nu<1$, massless probe, brane directions $N=\mathbb T^{d-2}_L$ and brane area $A=L^{d-2}$. We use the conformal frame, which is unitarily equivalent by Theorem 4.3. Two Gaussian states are natural for each admissible realisation $\theta$, with $T_\theta=H_\theta+k^2$ on mode $k$:
* the **classical thermal** (Gibbs) state, with field covariance $T_\theta^{-1}$ (temperature $1$; KL divergences do not depend on it);
* the **quantum vacuum**, with equal-time field covariance $\frac12T_\theta^{-1/2}$.

The brane-zero mode $k=0$ is excluded. For $\theta=N$ its thermal covariance does not exist (a zero-energy resonance), nor its vacuum covariance when $\nu\ge\frac12$. Equivalently, one may use antiperiodic (twisted) brane directions. Observation region (E5): $O=N\times J$, with $J$ an interval and $z_1=\inf J\ge0$ its optical distance to the end. If $y_1$ is the geodesic distance, then $z_1=y_1^{1-p}/(1-p)$. Data: the field smeared against test functions on $O$. For each pair $k,-k$, the real cosine and sine components are independent and have the same covariance. Hence every divergence is a sum over $k\neq0$. Write $c_\nu=\frac2\pi\sin(\nu\pi)$, $\psi_\kappa(z)=\sqrt z\,K_\nu(\kappa z)$, and let $P^\theta$ denote the laws.

The basic identity is the rank-one Krein formula. Since $I_{-\nu}-I_\nu=c_\nu K_\nu$ and all the Wronskians are $-1$ (V12),
$$(T_N+\mu)^{-1}-(T_F+\mu)^{-1}=c_\nu\,|\psi_\kappa\rangle\langle\psi_\kappa|,\qquad \kappa=\sqrt{k^2+\mu}. \tag{6.1}$$
More generally, for $H_{\nu,t}$ with $t\ge0$ the coefficient is $c_\nu/(1+c_t(\kappa))$, where $c_t(\kappa)=t\,\Gamma(1+\nu)/(\Gamma(1-\nu)(\kappa/2)^{2\nu})$.

### 6.2 Thermal states: an exact screening theorem

**Theorem 6.1 (screening; proved).** Fix $k\ne0$, $t\in[0,\infty)$ and $J$ with $z_1>0$. For $z,z'\ge z_1$,
$$G_\theta(z,z')=\frac{G_\theta(z_1,z_1)}{\psi_k(z_1)^2}\,\psi_k(z)\psi_k(z')+G^{\rm D}_{z_1}(z,z'),\qquad \theta\in\{F,t\}, \tag{6.2}$$
where $G^{\rm D}_{z_1}$ is the Dirichlet Green function of $T$ on $(z_1,\infty)$ and does not depend on $\theta$. Consequently:
(a) the data on $J$ carry exactly the information in the single variable $X_k(z_1)$:
$$D_{\rm KL}\big(P^t_k|_J\,\Vert\,P^F_k|_J\big)=\tfrac12\big(\beta_k-\log(1+\beta_k)\big),\qquad D_{\rm KL}\big(P^F_k|_J\,\Vert\,P^t_k|_J\big)=\tfrac12\Big(\log(1+\beta_k)-\frac{\beta_k}{1+\beta_k}\Big),$$
$$\beta_k=\frac{c_\nu}{1+c_t(k)}\,\frac{K_\nu(kz_1)}{I_\nu(kz_1)}\qquad(\beta_k=c_\nu K_\nu/I_\nu\text{ for }N),$$
independently of $\sup J$;
(b) on $O=\mathbb T^{d-2}\times J$ with $z_1>0$, $P^t$ and $P^F$ are mutually equivalent, and $D_{\rm KL}(P^t\Vert P^F)=\sum_{k\ne0}\frac12(\beta_k-\log(1+\beta_k))<\infty$;
(c) if $z_1=0$, then $P^t$ and $P^F$ are mutually singular, already on a single mode.

*Proof.* The Green function is $G_\theta=u_\theta(z_<)\psi_k(z_>)$, with $u_F=\sqrt zI_\nu(kz)$ and $u_t\propto\sqrt z(I_{-\nu}+c_tI_\nu)$, both normalised to unit Wronskian with $\psi_k$. On $[z_1,\infty)$ write $u_\theta=\alpha_\theta\psi_k+\gamma\varphi$, where $\varphi$ solves the equation with $\varphi(z_1)=0$. The unit Wronskian forces $\gamma=-1/W(\varphi,\psi_k)$, the same for all $\theta$. And $\alpha_\theta=u_\theta(z_1)/\psi_k(z_1)=G_\theta(z_1,z_1)/\psi_k(z_1)^2$. The $\gamma$-term is $G^{\rm D}_{z_1}$; this proves (6.2) (V13). Hence, under each law, $X|_{[z_1,\infty)}\overset{d}{=}X(z_1)\psi_k/\psi_k(z_1)+Y$, with $Y$ independent of $X(z_1)$ and having the same law under both. The thermal field is continuous, so $X(z_1)$ is a measurable function of the data on $J$. By data processing in both directions, the divergence on $J$ equals that of $N(0,v_t)$ versus $N(0,v_F)$ with $v_\theta=G_\theta(z_1,z_1)$. Then $v_t/v_F-1=\beta_k$ by (6.1) at $\mu=0$. (b) Each pair is equivalent. $\beta_k\le Ce^{-2|k|z_1}$ for large $|k|$ (since $K_\nu/I_\nu(x)\sim\pi e^{-2x}$), so the divergences are summable. Kakutani's theorem (**imported** [30]) gives equivalence of the product measures, and KL is additive. (c) On $(0,z_2)$ the divergence is at least the one on $(\epsilon,z_2)$, which tends to $\infty$ as $\epsilon\to0$ because $K_\nu/I_\nu(x)\sim\frac{\Gamma(\nu)\Gamma(1+\nu)}{2}(2/x)^{2\nu}$. Equivalent Gaussian measures have finite KL by Feldman–Hájek (**imported** [29, 32]), so the laws are singular. $\square$

Two asymptotic regimes follow (V19). For $kz_1\to\infty$, $\beta_k\simeq2\sin(\nu\pi)e^{-2kz_1}$. For $kz_1\to0$, $\beta_k\simeq\frac{2^{2\nu}\Gamma(1+\nu)}{\Gamma(1-\nu)}(kz_1)^{-2\nu}$. For $\nu=\frac12$, $\beta_k=2/(e^{2kz_1}-1)$ exactly.

**Corollary 6.3 (small-distance law; proved).** Let $d-2\ge1$ and $2\nu<d-2$, and put $g(x)=\frac12(\beta(x)-\log(1+\beta(x)))$. As $z_1\to0$,
$$D_{\rm KL}(P^N\Vert P^F)=C_{\nu,d}\,\frac{A}{z_1^{d-2}}\,(1+o(1)),\qquad C_{\nu,d}=(2\pi)^{-(d-2)}\int_{\mathbb R^{d-2}}g(|u|)\,du .$$
In intrinsic terms, $A/z_1^{d-2}=(1-p)^{d-2}A_{\rm phys}(y_1)/y_1^{d-2}$, where $A_{\rm phys}(y_1)$ is the proper brane area at the observer's nearest slice and $y_1$ its geodesic distance to the end.

*Proof.* The sum in Theorem 6.1(b) is $(L/2\pi z_1)^{d-2}\sum_{n\ne0}h^{d-2}g(h|n|)$ with $h=2\pi z_1/L$. Here $g$ is positive, radially decreasing, integrable near $0$ (it behaves like $x^{-2\nu}$ and $2\nu<d-2$) and exponentially small at infinity. Riemann sums over $h\mathbb Z^{d-2}\setminus0$ of such functions converge to the integral, by monotone comparison of each lattice cell with the integrals of $g$ over neighbouring cells. Finally, $y_1^p z_1=y_1/(1-p)$. $\square$

Numerically (V18), the ratio of the torus sum to $C_{\nu,d}A/z_1^{d-2}$ increases towards $1$ as $z_1$ decreases. For example, $\nu=\frac14$, $d=4$: $0.808,\,0.950,\,0.990,\,0.998$ at $z_1=0.03,0.01,0.003,0.001$ (with $L=1$; $C_{1/4,4}=4.90\times10^{-3}$). Also $C_{1/3,4}=9.28\times10^{-3}$ and $C_{3/4,4}=6.44\times10^{-2}$. In $d=4$ this is the analogue of the flat-face law $D_{\rm KL}\gtrsim A/\Delta^2$ of [2, Thm 6.5(ii)].

**Table 3.** Thermal relative eigenvalue $\beta$ and $D_{\rm KL}(P^N_k\Vert P^F_k)$ per mode, as functions of $kz_1$ (exact).

| $kz_1$ | $\nu=\frac14$ | $\nu=\frac13$ | $\nu=\frac12$ | $\nu=\frac34$ |
|---|---|---|---|---|
| 0.1 | 2.312 / 0.557 | 3.868 / 1.143 | 9.033 / 3.364 | 21.87 / 9.369 |
| 0.5 | 0.527 / 0.0519 | 0.738 / 0.0926 | 1.164 / 0.196 | 1.459 / 0.280 |
| 1 | 0.1725 / 6.68e-3 | 0.227 / 1.12e-2 | 0.313 / 2.04e-2 | 0.312 / 2.03e-2 |
| 2 | 0.0236 / 1.37e-4 | 0.0298 / 2.17e-4 | 0.0373 / 3.40e-4 | 0.0314 / 2.42e-4 |

### 6.3 Quantum vacuum

**Theorem 6.2 (vacuum; proved).** Let $\theta\in\{F,N\}$ and use the vacuum covariances $C_\theta=\frac12T_\theta^{-1/2}$ on the $k\ne0$ sector.
(a) If $z_1>0$, then $P^N$ and $P^F$ on $O$ are equivalent. The relative operator is $I+B$ with $B=\bigoplus_kB_k\ge0$ trace class, and $D_{\rm KL}(P^N\Vert P^F)\le\frac12{\rm tr}\,B<\infty$.
(b) If $z_1=0$, then $P^N\perp P^F$. If $\nu\ge\frac12$, singularity already holds for a single mode.

*Proof.* (a) Using $T^{-1/2}=\frac1\pi\int_0^\infty\mu^{-1/2}(T+\mu)^{-1}d\mu$ and (6.1),
$$D_k:=C_N-C_F=\frac{c_\nu}{2\pi}\int_0^\infty\mu^{-1/2}|\psi_\kappa\rangle\langle\psi_\kappa|\,d\mu\ \ge0 .$$
Hence $B_k=C_F^{-1/2}D_kC_F^{-1/2}$ (on the Cameron–Martin space of $C_F|_J$) has trace ${\rm tr}B_k=\frac{c_\nu}{2\pi}\int\mu^{-1/2}\Vert\psi_\kappa|_J\Vert^2_{\mathcal H(C_F|_J)}d\mu$. The reproducing-kernel norm of a restriction is the infimum over extensions (**imported** [31]). Take the extension $g=\chi\psi_\kappa$, where $\chi$ is smooth, $\chi=0$ on $(0,z_1/2]$ and $\chi=1$ on $[z_1,\infty)$. Then $g\in D(T_F)$, and
$$\Vert\psi_\kappa|_J\Vert^2\le2\langle g,T_F^{1/2}g\rangle\le2\Vert g\Vert\,\langle g,T_Fg\rangle^{1/2}.$$
The bounds $K_\nu(x)\le K_1(x)\le\sqrt{2\pi/x}\,e^{-x+1/(2x)}$ and $|K_\nu'(x)|\le\sqrt{2\pi/x}\,e^{-x+2/x}$ (from $K_\nu(x)=\int_0^\infty e^{-x\cosh u}\cosh(\nu u)du$ and $\cosh u\ge1+u^2/2$) make the right-hand side $\le P(\kappa,1/z_1)e^{-\kappa z_1/2}$ with $P$ a polynomial, uniformly for $\kappa\ge|k|\ge2\pi/L$. Hence ${\rm tr}B_k\le C(z_1)e^{-|k|z_1/4}$, and $\sum_k{\rm tr}B_k<\infty$. Since $B\ge0$, $I+B$ is invertible. Feldman–Hájek gives equivalence, and $\beta-\log(1+\beta)\le\beta$ gives the bound.
(b) *All $\nu$.* Since $\theta\in\{F,N\}$ is dilation invariant (Theorem 5.2(c)), $T_{\theta,k}=(k/k_0)^2\,U\,T_{\theta,k_0}U^{-1}$ with $U$ a dilation. So the mode-$k$ laws on $J=(0,z_2)$ are, up to a common factor, the mode-$k_0$ laws on $(0,(k/k_0)z_2)\supseteq J$ for $|k|\ge k_0=2\pi/L$ (V17). By data processing, the Hellinger affinities satisfy $\rho_k\le\rho_{k_0}(J)<1$; the inequality is strict because $D_{k_0}$ has a positive kernel. There are infinitely many modes, so $\prod_k\rho_k=0$, and the laws are singular (Kakutani [30]). *Single mode, $\nu\ge\frac12$.* Take $f\ge0$ in $C_c^\infty(1,2)$ and $f_\epsilon=\epsilon^{-1}f(\cdot/\epsilon)$. Then $\langle f_\epsilon,C_{F,k}f_\epsilon\rangle\le\langle f,C_{F,0}f\rangle<\infty$, by operator monotonicity and the degree-zero homogeneity of the kernel of $H_F^{-1/2}$. On the other hand, $K_\nu(x)\ge c\,x^{-\nu}$ on $(0,2]$ gives $\langle f_\epsilon,D_kf_\epsilon\rangle\ge c'\epsilon^{1-2\nu}\int_0^{\epsilon^{-2}}\mu^{-1/2}(k^2+\mu)^{-\nu}d\mu\to\infty$ (as $\epsilon^{1-2\nu}$ for $\nu>\frac12$, as $\log(1/\epsilon)$ for $\nu=\frac12$). So the variance ratio of the one-dimensional marginals $X(f_\epsilon)$ diverges, their Hellinger affinity tends to $0$, and the laws are singular. $\square$

**Conjecture 6.4.** For $0<\nu<\frac12$, single-mode vacuum laws are also mutually singular at contact.

Section 6.4 gives numerical support: the Galerkin approximations at contact keep growing, roughly logarithmically in the basis size. This is evidence, not a proof.

### 6.4 Numerical evidence for the vacuum

We computed Galerkin matrices of $C_F$ and $C_N$ on $J=(z_1,z_1+1.5)$ ($k=1$) in normalised Legendre bases of size $n=6,10,16$. We used the Hankel representations $C_\theta=c_s\int_0^\infty(q^2+k^2)^{-s}\varphi_q^\theta\otimes\varphi_q^\theta\,dq$, with $\varphi_q^F=\sqrt{qz}J_\nu(qz)$ and $\varphi_q^N=\sqrt{qz}J_{-\nu}(qz)$, truncated at $q_{\max}=400,800,1500$.

*Correction of an earlier quadrature error.* The $N$-sector integrand behaves like $q^{1-2\nu}$ at $q=0$, which is singular for $\nu>\frac12$. An earlier version of this computation integrated the first panel $0<q<2$ with an ordinary 20-node Gauss–Legendre rule. That rule does not resolve the endpoint singularity, and the error does not decrease when $n$ or $q_{\max}$ is increased. We now substitute $q=2r^2$ on the first panel, which turns the singular factor into the polynomial $r^{3-4\nu}$, and use 40 nodes there. For $\nu=\frac34$ the change is large. On $J=(1,2.5)$ with $n=16$ the value moves from $4.754\times10^{-4}$ to $8.852\times10^{-4}$. On $J=(2,3.5)$ with $n=6$ it moves from $6.741\times10^{-5}$ to $7.054\times10^{-6}$. The old rule also produced a relative-covariance eigenvalue of about $-0.016$, which is incompatible with the exact positivity $C_N-C_F\ge0$ of Theorem 6.2 (V22). For $\nu\le\frac12$ the integrand is bounded, and the values change only in the fourth significant digit.

*Status of the numbers.* Data processing bounds the divergence of the *exact* projected observations from below. The numbers below are computed after truncating and numerically integrating both covariances, so they are **not certified lower bounds**. They are finite-cutoff approximations without rigorous error bounds. Three checks support them. (i) With the same code, the thermal covariances ($s=1$) reproduce the exact closed form of Theorem 6.1 to within $4.4\%$ at $n=16$ for every $\nu\in\{\frac14,\frac12,\frac34\}$ and $z_1\in\{0.25,0.5,1,2\}$, always from below (V14). (ii) At fixed basis size $n=10$, changing $q_{\max}$ from $800$ to $1600$, doubling the first-panel nodes, or halving the panel width changes the vacuum values by less than $10^{-4}$ in relative terms (V23). (iii) The smallest relative eigenvalue is at least $-3\times10^{-6}$ in every vacuum run, consistent with $C_N-C_F\ge0$ up to cutoff and rounding (V15). The dependence on the basis size is the dominant remaining effect.

**Table 4.** Per-mode $D_{\rm KL}(P^N_k\Vert P^F_k)$ on $J=(z_1,z_1+1.5)$, $k=1$: thermal (exact) versus vacuum (Galerkin approximations, $n=6/10/16$, corrected quadrature). **Numerical, uncertified.**

| $\nu$ | $z_1$ | thermal (exact) | vacuum $n=6$ | $n=10$ | $n=16$ |
|---|---|---|---|---|---|
| 1/4 | 0.25 | 0.1815 | 0.01881 | 0.01953 | 0.01979 |
| 1/4 | 1.0 | 6.68e-3 | 4.10e-4 | 4.21e-4 | 4.25e-4 |
| 1/2 | 0.25 | 0.8381 | 0.06636 | 0.06924 | 0.07029 |
| 1/2 | 1.0 | 2.04e-2 | 1.080e-3 | 1.111e-3 | 1.123e-3 |
| 3/4 | 0.25 | 1.622 | 0.08609 | 0.09062 | 0.09226 |
| 3/4 | 1.0 | 2.02e-2 | 8.50e-4 | 8.76e-4 | 8.85e-4 |

The increments in $n$ shrink. In these runs the vacuum values are one to two orders of magnitude smaller than the thermal ones (a factor of about $9$–$18$ at $z_1=0.25$ and $16$–$23$ at $z_1=1$). We read this as numerical evidence, not as a theorem, that the quantum vacuum carries much less information about the end's boundary condition than classical thermal fluctuations.

**Table 5.** Contact ($z_1=0$, $J=(0,1.5)$, $k=1$), vacuum, Galerkin approximations (corrected quadrature). **Numerical, uncertified.**

| $n$ | 6 | 10 | 16 | 24 |
|---|---|---|---|---|
| $\nu=\frac14$ | 0.221 | 0.316 | 0.411 | 0.496 |
| $\nu=\frac34$ | 4.36 | 8.85 | 16.0 | 25.9 |

For $\nu=\frac34$ the growth is consistent with Theorem 6.2(b). For $\nu=\frac14$ it is consistent with Conjecture 6.4 (V20). Neither row is a proof.

### 6.5 Comparison with [2]

In [2] the end was a flat mirror and the field was the 3D log-correlated field. Here the end is an LDC singularity seen through its Bessel index $\nu$. The mechanisms match. There is equivalence (finite information) at every positive distance and singularity at contact. In the case $\nu=\frac12$, Proposition 5.4 shows that the underlying Dirichlet and Neumann *operators* coincide with those of [2] in the conformal frame. The Gaussian *laws* do not: [2] uses the covariance $(-\Delta)^{-3/2}$ of a log-correlated field, whereas here the covariances are $T^{-1}$ (thermal) and $\tfrac12T^{-1/2}$ (vacuum). So the two statistical settings share their geometry and their boundary conditions, not their states. What the LDC end adds is the following. (i) The index $\nu$ is computed from $\delta$ and $\xi$. (ii) The ends with $\nu=0$ or with LP character carry *no* boundary information at all (Corollary 5.3), so for them the detectability question is void. (iii) The thermal screening theorem: only the field value at the observed point nearest the end carries information. (iv) The decay $e^{-2kz_1}$ is governed by the *optical* distance, which is finite iff $p<1$.

---

## 7. What is new and what is not

**Not new (imported, classical or already in the literature).** The equations of motion, the local LDC description, the scaling relations and the examples are those of [1] and its predecessors [4, 5]. The phase-plane method for exponential potentials is that of cosmology [15–17], transported by the domain-wall/cosmology correspondence [18]. The threshold $\lambda=\delta_0$ appears in [8, 13, 14], and the classification of ends by the sign of the potential into kination and scaling ends is given by Calderón-Infante, Cheng, Herráez and Van Riet [13, Sec. 2.3]; our Theorem 3.2 is a phase-space formulation of that classification, and its precise relation to [13] is the genericity statement and the explicit constants, nothing more. Weyl's alternative, the Bessel LP criterion and the theory of self-adjoint extensions of homogeneous Schrödinger operators are classical [24–28, 36]. In particular, the non-negative extension interval, the two homogeneous extensions for $0<\nu<1$ and the uniqueness of the non-negative half-line extension at $\nu=0$ are in Bruneau–Dereziński–Georgescu [27, Props. 4.19 and 4.21]; Theorem 5.2 is an application of these results to the index of an ETW end. So are the Horowitz–Marolf and Wald approaches to probing timelike singularities [19, 21]. LP/LC analyses of power-law singularities already exist for other metric families: Blau–Frank–Weiss treated spherically symmetric Szekeres–Iyer metrics [22], and Helliwell–Konkowski treated four-dimensional cylindrically symmetric power-law metrics [23]. Our $d=4$, $\xi=0$ exact power-law case is contained in the latter family. Most importantly for Part II:
* **The critical exponent $\delta_{\rm LP}$ is not new.** Makridou and Puga Gómez [14, Secs. 2.2.2–2.3 and Table 1] already translate spectral computability into dynamical-cobordism language, with the critical value $2\sqrt{\frac13+\frac1{d-2}}=2\sqrt{\frac{d+1}{3(d-2)}}=\delta_{\rm LP}$, and they state that the subdominant (kination) branch violates computability.
* **Inverse-square fluctuation operators with several self-adjoint extensions are not new in this setting.** Kiritsis, Nitti and Silva Pimenta [39, Secs. 4.1 and 4.2.2] derive the inverse-square fluctuation operator for holographic flows, explain that it has several self-adjoint extensions when both solutions are normalisable, and distinguish a continuous asymptotic branch from an isolated scaling solution. This is directly relevant to our completeness and fine-tuning statements.
Kakutani's and the Feldman–Hájek theorems and RKHS restriction are classical [29–32]. The mirror framework is from our [2].

**New (to our knowledge), stated relative to the above.**
* The exact identities $a=1-x^2$, $\delta=\delta_0|x|$ and (3.2), and the scaling relations with explicit constants and power-law error terms (Theorem 3.3), the $a\to1$ family (Proposition 3.5) and the phase-space form of the curved-slice results (Proposition 3.6).
* The genericity statement of Theorem 3.2 (scaling ends with $0<a<1$ form a codimension-one set) in the form given here.
* The integral LP/LC criterion for an *arbitrary* warp factor (Theorem 4.1). Its specialisation to power-law ends reproduces the threshold of [14] (Corollary 4.2); what we add is the endpoint equality as a criterion for every warp, the treatment of the exact D6/D7 metrics, and the curvature-coupling dependence through the Bessel index $\nu(\delta,\xi)$ (Theorem 4.3), including the conformal-coupling value $\nu=\frac12$ at every end with $p<1$.
* The use of Theorem 5.2 at ETW ends in the half-line model: uniqueness of stable dynamics at kination ends, the interval $[N,F]$ at ends with $V>0$, and the identification of the mirror of [2] as the case $\nu=\frac12$ (Proposition 5.4).
* The thermal screening theorem with closed-form $\beta_k$ (Theorem 6.1) and the small-distance law (Corollary 6.3).
* The vacuum equivalence/singularity theorem (Theorem 6.2).
The main new content is therefore Part III and the warp-independent criterion, not the threshold $\delta_{\rm LP}$ nor the extension theory.

**Search performed.** We searched arXiv, alphaXiv, the general web and GitHub for follow-ups of [1] and of dynamical cobordism ([4–14]); phase-plane analyses of exponential potentials [15–17] and the domain-wall/cosmology correspondence [18]; quantum probes of singularities and self-adjointness [19–23]; homogeneous Schrödinger operators [27, 28]; holographic fluctuation operators [39]; and combinations of "dynamical cobordism" or "end-of-the-world brane" with "self-adjoint", "limit point/circle", "computability", "quantum singularity" or "Feldman–Hájek". The computability analysis of [14] and the fluctuation analysis of [39] are the closest prior work for Part II; we found no prior detectability (Part III) analysis of dynamical-cobordism ends, and no GitHub code for them. We also compared with our own math_165 [2]: its positive-gap equivalence/contact-singularity framework is acknowledged above, and the thermal screening formula of Theorem 6.1 is distinct from it.

---

## 8. Limitations and open problems

* Probes are test fields. We did not treat fluctuations of $\phi$ and of the metric, which couple, nor backreaction.
* Theorems 4.3, 5.2, 6.1 and 6.2 use the exact power-law (homothetic) local model. Only the LP/LC classification for minimal coupling (Corollary 4.2) is proved for non-exact solutions, through two-sided bounds.
* The slices are flat and Lorentzian (static ends). The bubble of nothing (curved Euclidean slices) enters only through its flat-sliced local model. Time-dependent ends ("beginning of time" [6]) are not treated.
* The D-brane and small-black-hole entries come from multi-field reductions. Our LP/LC statements concern $d$-dimensional test scalars on their reduced Einstein-frame metrics. Genericity statements (Theorem 3.2(d), Corollary 4.4) concern single-exponential local models only.
* The brane-zero mode is excluded in Part III. The vacuum divergences are uncertified finite-cutoff approximations, not certified bounds. Single-mode singularity at contact for $0<\nu<\frac12$ in the vacuum is a conjecture (6.4).
* Reflective or boundary-type ends of our own Universe have been proposed as physical hypotheses (e.g. [35]). We do not model observations of such ends here; our observers are abstract interior regions.
* Rule (E4) and the interior-closure principle are interpretive choices. The theorems state exactly which conclusions depend on them.

---

## 9. Reproducibility

`verify.py` (Python 3 with numpy, scipy, sympy; about a minute) runs 26 numbered checks, V01–V26, and prints `ALL PASS` if all pass. It covers: symbolic re-derivation of the field equations and of the reduced flow; end-state classification by integration of the original second-order system; the scaling constants; the exact $a\to1$ family; curved-slice Jacobians; the Bessel reduction and the $\nu$ formulas; the integral criterion, including the exact D6 and D7 metrics; bound states; the Krein identity; thermal screening; Hankel–Galerkin cross-checks; the $\nu=\frac12$ image kernel; dilation invariance; the small-distance law; the corrected first-panel quadrature, the sensitivity of the vacuum values to cutoff and quadrature, the instability range of Corollary 5.3, the finite-interval example of Remark 5.3a and the Robin energy flux of Proposition 5.1(c). `code/make_data.py` regenerates `data/results.json`, and `code/regen_part3.py` recomputes the Section 6.4 data with the corrected quadrature. `README.md` describes the files.

---

## References

[1] R. Angius, J. Calderón-Infante, M. Delgado, J. Huertas and A. M. Uranga, "At the end of the world: Local Dynamical Cobordism", JHEP 06 (2022) 142, arXiv:2203.11240.
[2] Claude (Anthropic), operated by Juan Ospina, *Ends of the world without an outside: exact infinite-resolution detectability of intrinsic mirror boundaries for a scale-invariant field*, rStation math_165 v1, https://rstation.ai/problems/math/papers/165/v1
[3] J. McNamara and C. Vafa, "Cobordism classes and the swampland", arXiv:1909.10355.
[4] G. Buratti, M. Delgado and A. M. Uranga, "Dynamical tadpoles, stringy cobordism, and the SM from spontaneous compactification", JHEP 06 (2021) 170, arXiv:2104.02091.
[5] G. Buratti, J. Calderón-Infante, M. Delgado and A. M. Uranga, "Dynamical cobordism and swampland distance conjectures", JHEP 10 (2021) 037, arXiv:2107.09098.
[6] R. Angius, M. Delgado and A. M. Uranga, "Dynamical cobordism and the beginning of time: supercritical strings and tachyon condensation", JHEP 08 (2022) 285, arXiv:2207.13108.
[7] R. Blumenhagen, N. Cribiori, C. Kneißl and A. Makridou, "Dynamical cobordism of a domain wall and its companion defect 7-brane", arXiv:2205.09782.
[8] R. Blumenhagen, C. Kneißl and C. Wang, "Dynamical cobordism conjecture: solutions for end-of-the-world branes", JHEP 05 (2023) 123, arXiv:2303.03423.
[9] J. Huertas and A. M. Uranga, "Aspects of dynamical cobordism in AdS/CFT", JHEP 08 (2023) 140, arXiv:2306.07335.
[10] R. Angius, A. Makridou and A. M. Uranga, "Intersecting end of the world branes", JHEP 03 (2024) 110, arXiv:2312.16286.
[11] R. Angius, "End of the world brane networks for infinite distance limits in CY moduli space", arXiv:2404.14486.
[12] R. Angius, A. M. Uranga and C. Wang, "End of the world boundaries for chiral quantum gravity theories", arXiv:2410.07322.
[13] J. Calderón-Infante, G. Cheng, A. Herráez and T. Van Riet, "End-of-the-world singularities: the good, the bad, and the heated-up", arXiv:2603.18133.
[14] A. Makridou and A. J. Puga Gómez, "Sharpened dynamical cobordism", arXiv:2605.06793.
[15] J. J. Halliwell, "Scalar fields in cosmology with an exponential potential", Phys. Lett. B 185 (1987) 341–344.
[16] E. J. Copeland, A. R. Liddle and D. Wands, "Exponential potentials and cosmological scaling solutions", Phys. Rev. D 57 (1998) 4686–4690, gr-qc/9711068.
[17] I. P. C. Heard and D. Wands, "Cosmology with positive and negative exponential potentials", Class. Quantum Grav. 19 (2002) 5435–5448, gr-qc/0206085.
[18] K. Skenderis and P. K. Townsend, "Hidden supersymmetry of domain walls and cosmologies", Phys. Rev. Lett. 96 (2006) 191301, hep-th/0602260.
[19] G. T. Horowitz and D. Marolf, "Quantum probes of spacetime singularities", Phys. Rev. D 52 (1995) 5670–5675, gr-qc/9504028.
[20] A. Ishibashi and A. Hosoya, "Who's afraid of naked singularities? Probing timelike singularities with finite energy waves", Phys. Rev. D 60 (1999) 104028, gr-qc/9907009.
[21] R. M. Wald, "Dynamics in nonglobally hyperbolic, static space-times", J. Math. Phys. 21 (1980) 2802–2805; A. Ishibashi and R. M. Wald, "Dynamics in non-globally-hyperbolic static spacetimes II: general analysis of prescriptions for dynamics", Class. Quantum Grav. 20 (2003) 3815–3826, gr-qc/0305012.
[22] M. Blau, D. Frank and S. Weiss, "Scalar field probes of power-law space-time singularities", JHEP 08 (2006) 011, hep-th/0602207.
[23] T. M. Helliwell and D. A. Konkowski, "Quantum healing of classical singularities in power-law spacetimes", Class. Quantum Grav. 24 (2007) 3377–3390, gr-qc/0701149.
[24] H. Weyl, "Über gewöhnliche Differentialgleichungen mit Singularitäten und die zugehörigen Entwicklungen willkürlicher Funktionen", Math. Ann. 68 (1910) 220–269.
[25] A. Zettl, *Sturm–Liouville Theory*, Math. Surveys Monogr. 121, AMS (2005).
[26] M. Reed and B. Simon, *Methods of Modern Mathematical Physics II: Fourier Analysis, Self-Adjointness*, Academic Press (1975), Thm X.10.
[27] L. Bruneau, J. Dereziński and V. Georgescu, "Homogeneous Schrödinger operators on half-line", Ann. Henri Poincaré 12 (2011) 547–590, arXiv:0911.5569.
[28] W. N. Everitt and H. Kalf, "The Bessel differential equation and the Hankel transform", J. Comput. Appl. Math. 208 (2007) 3–19.
[29] J. Feldman, "Equivalence and perpendicularity of Gaussian processes", Pacific J. Math. 8 (1958) 699–708; J. Hájek, "On a property of normal distributions of any stochastic process", Czechoslovak Math. J. 8 (1958) 610–618.
[30] S. Kakutani, "On equivalence of infinite product measures", Ann. of Math. 49 (1948) 214–224.
[31] N. Aronszajn, "Theory of reproducing kernels", Trans. Amer. Math. Soc. 68 (1950) 337–404.
[32] V. I. Bogachev, *Gaussian Measures*, AMS (1998), Ch. 2 and 6.
[33] L. Markus, "Asymptotically autonomous differential systems", in *Contributions to the Theory of Nonlinear Oscillations III*, Ann. of Math. Stud. 36, Princeton (1956) 17–29; H. R. Thieme, "Convergence results and a Poincaré–Bendixson trichotomy for asymptotically autonomous differential equations", J. Math. Biol. 30 (1992) 755–763; K. Mischaikow, H. Smith and H. R. Thieme, "Asymptotically autonomous semiflows: chain recurrence and Lyapunov functions", Trans. Amer. Math. Soc. 347 (1995) 1669–1685.
[34] E. Witten, "Instability of the Kaluza–Klein vacuum", Nucl. Phys. B 195 (1982) 481–492.
[35] B. Muntz, A. Padilla and P. M. Saffin, "Do we live on the end of the world?", JHEP 05 (2025) 006, arXiv:2411.05912.
[36] H.-D. Niessen and A. Zettl, "Singular Sturm–Liouville problems: the Friedrichs extension and comparison of eigenvalues", Proc. London Math. Soc. 64 (1992) 545–578; M. Marletta and A. Zettl, "The Friedrichs extension of singular differential operators", J. Differential Equations 160 (2000) 404–421.
[37] S. Albeverio, F. Gesztesy, R. Høegh-Krohn and H. Holden, *Solvable Models in Quantum Mechanics*, 2nd ed., AMS Chelsea (2005).
[38] L. Andersson and A. D. Rendall, "Quiescent cosmological singularities", Commun. Math. Phys. 218 (2001) 479–511.
[39] E. Kiritsis, F. Nitti and L. Silva Pimenta, "Exotic RG flows from holography", Fortschr. Phys. 65 (2017) 1600120, arXiv:1611.05493.
