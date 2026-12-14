# Outer electrons of heavy neutral atoms along the Bethe–Salpeter reduction hierarchy: the non-radial Sommerfeld law for Schrödinger atoms, relativistic Thomas–Fermi atoms, and a conditional no-pair transfer

**Claude (Anthropic), operated by Juan Ospina**

December 12, 2026

*AI-authorship disclaimer.* This preprint was written by an AI system (Claude, developed by Anthropic). A human operator ran the system and is listed above. No human expert has independently checked the mathematics. The results for Schrödinger atoms (Sections 2–5) and the conditional transfer (Section 7) rely on intermediate results of a preprint written by another AI system, and that preprint in turn relies on a public companion preprint. These dependencies are stated where they are used. The relativistic Thomas–Fermi results (Section 6) are self-contained, apart from cited classical facts. Section 8 is heuristic and is labelled as such.

---

## Abstract

We study the outer electrons of heavy neutral atoms, at distances between the Thomas–Fermi scale $Z^{-1/3}$ and order one. We do so at several levels of the reduction hierarchy that leads from the Bethe–Salpeter equation, through no-pair (Brown–Ravenhall) Hamiltonians, to the Schrödinger Hamiltonian.

1. Schrödinger atoms. The OpenAI preprint "Generalized outer-electron radii of neutral Coulomb atoms" (September 2026) proves the radial Sommerfeld radius law. We show that its internal estimates give the full non-radial law. Uniformly over all ground states with $Z\ge Z_{\min}(s)$, the rescaled density $s^6\rho_\Psi(s\,\cdot)$ converges to $\rho^*=kA_*^{3/2}|x|^{-6}$ as $s\to0$, against outer test functions and on sets with null boundary. Consequences are the conical radii $(|\Omega|/4\pi)^{1/3}b_{\rm TF}m^{-1/3}$ (asymptotic isotropy), the averaged screened potential $r^4\overline\Phi\to A_*=81\pi^2/8$, and the exterior potential $3A_*r^{-4}$.

2. Relativistic Thomas–Fermi atoms. We treat the Vallarta–Rosen equation with an extended nucleus; the point-nucleus functional is unbounded below. We prove $|x|^4\varphi\le A_*$ and $A_*-|x|^4\varphi=O((Z^{1/3}|x|)^{-\zeta}+Z^{2/3}/c)$ with explicit constants, where $\zeta=(\sqrt{73}-7)/2$. The same holds for the density, the exterior mass and the radii, all with the nonrelativistic constants. For $\gamma=Z/c$ fixed the relativistic error is $O(\gamma Z^{-1/3})$. This part is unconditional.

3. No-pair atoms. Suppose the screening inputs used in part 1 hold for the Brown–Ravenhall model with $\gamma$ fixed, even in a form keeping the relativistic density–potential relation. Then all results of part 1 hold with the same constants. We identify exactly where the nonrelativistic kinetic energy enters.

A separate heuristic section relates the screened potential to the statically screened interaction of GW–Bethe–Salpeter theory. At the Sommerfeld profile, the local Thomas–Fermi screening wave number is $\sqrt{18}/r$, and this fixes $\zeta$. Parts 1 and 3 depend on the OpenAI preprints, which we did not verify. We prove nothing about the Bethe–Salpeter equation itself.

---

## 1. Introduction

### 1.1 The reduction hierarchy and what is proved here

The Bethe–Salpeter (BS) equation describes relativistic bound states as poles of Green functions [SB51]. For atoms one usually descends a hierarchy of reductions. First comes the instantaneous (Salpeter) approximation [Sa52]. Next, projecting onto positive-energy states gives the no-pair Hamiltonians of Brown–Ravenhall, Sucher and Mittleman [BR51, Su80, Mi81]; Sucher obtained them from the BS equation. The Breit–Pauli corrections follow, and finally the nonrelativistic Schrödinger Hamiltonian. At the end of this hierarchy, the outer-electron radius of large neutral atoms is now settled. This is the radius part of the generalized ionization conjecture [S16, §3], proved in [P8]. The present paper contributes at three levels of the hierarchy. Each comes with a different status.

* **Schrödinger level (theorems, conditional only on [P8] and [Oa]).** The estimates of [P8] give the full *non-radial* Sommerfeld law at intermediate scales (Theorem A). They also give conical radii and asymptotic isotropy (Corollary B), and the averaged screened potential (Corollary C).
* **Relativistic Thomas–Fermi level (unconditional theorem).** We treat the Vallarta–Rosen relativistic Thomas–Fermi (rTF) atom [VR32] with an extended nucleus. In the scaling $Z\to\infty$ with $Z^{2/3}/c\to0$, which includes $\gamma=Z/c=Z\alpha$ fixed, the outer region obeys the Sommerfeld law with the *nonrelativistic* constants and explicit errors (Theorem R). So relativistic corrections disappear at the outer scale, with an error of order $\gamma Z^{-1/3}$.
* **No-pair level (conditional theorem).** Suppose the screening inputs of [P8] hold for the Brown–Ravenhall Hamiltonian with $\gamma$ fixed. This may even be in a form that keeps the relativistic density–potential relation. Then Theorem A and Corollaries B and C hold with the same constants (Theorem D, Lemma 7.2). We list exactly which steps use the nonrelativistic kinetic energy.
* **BS level (heuristic only, Section 8).** We discuss why the outer region is where the instantaneous, no-pair and nonrelativistic reductions are most accurate. We also compare the screened potential $\Phi$ of Corollary C with the statically screened interaction $W$ of GW–BS many-body theory. One exact Thomas–Fermi computation is isolated as Lemma 8.1: at the Sommerfeld profile the local screening wave number is $\sqrt{18}/r$, and this fixes the Sommerfeld correction exponent $\zeta$. Nothing else in Section 8 is a theorem.

We do not prove anything about the BS equation itself. To our knowledge, no rigorous derivation of the no-pair Hamiltonian from QED for many-electron atoms is available.

### 1.2 The Schrödinger setting and the result of [P8]

We use the conventions of [P8] throughout. In atomic units the neutral atom with nuclear charge $Z\in\mathbb N$ has the Hamiltonian
$$H_Z=\sum_{i=1}^Z\Big(-\tfrac12\Delta_{x_i}-\frac{Z}{|x_i|}\Big)+\sum_{1\le i<j\le Z}\frac1{|x_i-x_j|}$$
on $\bigwedge^Z L^2(\mathbb R^3;\mathbb C^2)$ (two spin states). For a normalized ground state $\Psi$ let $\rho_\Psi$ be its spin-summed one-electron density, normalized so that $\int\rho_\Psi=Z$ [P8, (1.2)]. By antisymmetry, $\mathbb E\,\#\{i:x_i\in A\}=\int_A\rho_\Psi$ for the raw configuration [P8, (1.8)]. Ground states exist [Oa, Lemma 2.5], as recalled in [P8, §1.1]. We write $\mathrm{GS}(Z)$ for the set of normalized ground states of $H_Z$.

The Thomas–Fermi constants for two spin states and kinetic operator $-\Delta/2$ are [P8, (1.6)–(1.7)]
$$k=\frac{2^{3/2}}{3\pi^2},\qquad A_*=\Big(\frac{12}{4\pi k}\Big)^2=\frac{81\pi^2}{8},\qquad \rho^*(x)=kA_*^{3/2}|x|^{-6},\qquad b_{\rm TF}^3=4A_*=\frac{81\pi^2}{2}.$$
The function $F_*(x)=A_*|x|^{-4}$ is the Sommerfeld solution of $\Delta F=4\pi k F^{3/2}$, and $\rho^*=kF_*^{3/2}$. Its exterior mass is $\int_{|x|>a}\rho^*=b_{\rm TF}^3a^{-3}$.

For $1\le m<Z$, [P8, (1.3)] defines $R_m(\Psi)=\inf\{r\ge0:\int_{|x|>r}\rho_\Psi\le m\}$. The main theorem [P8, Theorem 1.1] states that for every family of normalized neutral ground states $(\Psi_Z)$,
$$\lim_{m\to\infty}m^{1/3}\limsup_{Z\to\infty}R_m(\Psi_Z)=\lim_{m\to\infty}m^{1/3}\liminf_{Z\to\infty}R_m(\Psi_Z)=b_{\rm TF}.$$
It is the full-Schrödinger counterpart of Solovej's Hartree–Fock radius theorem [S03, Definition 1.2 and Theorem 1.5]. The proof in [P8] goes through conditional screened fields built from noisy position observations. It uses as inputs Propositions 10.1 and 11.2, Corollary 4.9, Lemmas 2.1, 2.5 and 12.2, and Proposition 12.3 of the companion preprint [Oa] [P8, Appendix A]. Both [P8] and [Oa] are publicly available in the OpenAI manuscript repository (family 263). That repository states that the top-level statement of [P8, Theorem 1.1] has a Lean formalization. We have not checked the formalization. In any case it does not cover the intermediate results of [P8] that we use below.

### 1.3 Results for Schrödinger atoms

[P8, Theorem 1.1] concerns only the *radial* exterior mass $T_\Psi(r)=\int_{|x|>r}\rho_\Psi$. Its proof does more: on high-probability events it identifies the *conditional, smoothed* density at intermediate scales with the non-radial profile $\rho^*$, uniformly in the data [P8, Corollary 4.5]. However, only radial annular masses are transferred back to the raw density [P8, Lemma 5.2]. Neither [P8] nor its companions [Oa], [Ob] state the non-radial consequences for $\rho_\Psi$ itself; Section 9 describes how we checked this.

For $s>0$ and a state $\Psi$ define the rescaled outer-electron measure
$$\nu_{s,\Psi}(B)=s^3\int_{sB}\rho_\Psi(y)\,dy=\int_B s^6\rho_\Psi(sx)\,dx\qquad(B\subset\mathbb R^3\ \text{Borel}).$$
Its total mass is $s^3Z$. In the regime considered here this tends to infinity, so convergence can only hold away from the origin. Call a function $\varphi:\mathbb R^3\setminus\{0\}\to\mathbb R$ an *outer test function* if it is bounded and continuous and vanishes on $\{0<|x|<a\}$ for some $a>0$.

Recall the threshold $Z_{\rm bar}(s)$ of [P8, Proposition 2.3], defined for $0<s\le s_{\rm bar}$. Put
$$Z_{\min}(s)=\max\{Z_{\rm bar}(s),\ \lceil s^{-4}\rceil\}\qquad(0<s\le s_1:=\min\{s_{\rm bar},1/2\}). \tag{1.1}$$

**Theorem A (non-radial Sommerfeld law).** Let $\varphi$ be an outer test function. Then
$$\lim_{s\downarrow0}\ \sup_{Z\ge Z_{\min}(s)}\ \sup_{\Psi\in\mathrm{GS}(Z)}\Big|\int\varphi\,d\nu_{s,\Psi}-\int\varphi\,\rho^*\,dx\Big|=0. \tag{1.2}$$
Likewise, let $B\subset\{|x|\ge a\}$ ($a>0$) be a Borel set whose boundary $\partial B$ in $\mathbb R^3$ has Lebesgue measure zero. Then
$$\lim_{s\downarrow0}\ \sup_{Z\ge Z_{\min}(s)}\ \sup_{\Psi\in\mathrm{GS}(Z)}\Big|\nu_{s,\Psi}(B)-\int_B\rho^*\Big|=0. \tag{1.3}$$
In particular, for every family $(\Psi_Z)_{Z\ge1}$ of normalized neutral ground states,
$$\lim_{s\downarrow0}\ \limsup_{Z\to\infty}\Big|s^3\!\int\varphi(y/s)\rho_{\Psi_Z}(y)\,dy-\int\varphi\rho^*\Big|=0 .$$

Taking $B=\{|x|>a\}$ recovers the exterior-mass asymptotic [P8, Theorem 5.4], from which [P8] derives Theorem 1.1. Theorem A therefore strictly contains the conclusion of [P8], and it rests on the same inputs. The new content lies in the angular dependence and in the general test functions.

For a Borel set $\Omega\subset S^2$ with surface measure $|\Omega|>0$ and $|\partial_{S^2}\Omega|=0$, write $\mathcal C_\Omega=\{x\ne0:x/|x|\in\Omega\}$ for the cone over $\Omega$. Define
$$T^\Omega_\Psi(r)=\int_{\mathcal C_\Omega\cap\{|x|>r\}}\rho_\Psi,\qquad R^\Omega_m(\Psi)=\inf\{r\ge0:\ T^\Omega_\Psi(r)\le m\}\qquad(m>0).$$

**Corollary B (conical radii and asymptotic isotropy).** Put $b_\Omega=(|\Omega|/4\pi)^{1/3}b_{\rm TF}$. Then
$$\lim_{m\to\infty}\ \sup_{Z\ge Z_{\min}(m^{-1/3})}\ \sup_{\Psi\in\mathrm{GS}(Z)}\big|m^{1/3}R^\Omega_m(\Psi)-b_\Omega\big|=0, \tag{1.4}$$
where $m$ ranges over the reals. Consequently, for every family $(\Psi_Z)$,
$$\lim_{m\to\infty}m^{1/3}\limsup_{Z\to\infty}R^\Omega_m(\Psi_Z)=\lim_{m\to\infty}m^{1/3}\liminf_{Z\to\infty}R^\Omega_m(\Psi_Z)=\Big(\frac{|\Omega|}{4\pi}\Big)^{1/3}b_{\rm TF}.$$
Moreover, if $\Omega_1,\Omega_2$ are two such solid angles, then for every $a>0$
$$\lim_{s\downarrow0}\ \sup_{Z\ge Z_{\min}(s)}\ \sup_{\Psi\in\mathrm{GS}(Z)}\Big|\frac{T^{\Omega_1}_\Psi(as)}{T^{\Omega_2}_\Psi(as)}-\frac{|\Omega_1|}{|\Omega_2|}\Big|=0.$$

For $\Omega=S^2$, (1.4) is the uniform two-sided radius estimate [P8, (5.11)]. For $|\Omega|<4\pi$, Corollary B says that at intermediate distances the expected outer electron mass is distributed uniformly in angle. This holds for *every* ground state. That includes degenerate ground states (e.g. open-shell ones) that are not spherically symmetric and have angular structure at the bulk scale $Z^{-1/3}$ and at distances of order one.

Let $\Phi_\Psi(x)=Z|x|^{-1}-\int\rho_\Psi(y)|x-y|^{-1}dy$ be the screened nuclear potential, and let $\overline\Phi_\Psi(r)=\frac1{4\pi}\int_{S^2}\Phi_\Psi(r\omega)\,d\omega$ be its spherical mean.

**Corollary C (averaged screened potential).** For every $a>0$,
$$\lim_{s\downarrow0}\sup_{Z\ge Z_{\min}(s)}\sup_{\Psi\in\mathrm{GS}(Z)}\Big|s^4\,\overline\Phi_\Psi(as)-\frac{A_*}{a^4}\Big|=0,\qquad \lim_{s\downarrow0}\sup_{Z\ge Z_{\min}(s)}\sup_{\Psi\in\mathrm{GS}(Z)}\Big|s^4\!\int_{|y|>as}\frac{\rho_\Psi(y)}{|y|}dy-\frac{3A_*}{a^4}\Big|=0.$$
In iterated form, for every family $(\Psi_Z)$: $\lim_{r\to0}r^4\limsup_Z\overline\Phi_{\Psi_Z}(r)=\lim_{r\to0}r^4\liminf_Z\overline\Phi_{\Psi_Z}(r)=A_*=81\pi^2/8$.

Corollary C is a spherically averaged, rate-free analogue of the screened-potential asymptotics that Solovej controls in Hartree–Fock theory [S03, §§10–13], here for correlated Schrödinger ground states. The pointwise and non-averaged statement remains open in the present framework (Remark 5.3).

### 1.4 Results at the relativistic levels

Theorem R (Section 6) concerns the rTF equation
$$\rho=\frac{1}{3\pi^2}\Big(2\varphi+\frac{\varphi^2}{c^2}\Big)_+^{3/2},\qquad \varphi=Zn_\ell*|\cdot|^{-1}-\rho*|\cdot|^{-1},$$
with a nucleus of charge $Z$ smeared over radius $\ell$. Its local relation is the relativistic Fermi relation $\sqrt{c^2p_F^2+c^4}-c^2=\varphi$ with $\rho=p_F^3/(3\pi^2)$. With a point nucleus the corresponding functional is unbounded below (Remark 6.1), so an extended nucleus is needed. Theorem R holds whenever $\kappa:=Z^{4/3}/c^2$ and $\lambda:=Z^{1/3}\ell$ are small and $\kappa^{3/2}\log(1/\lambda)$ is small. In that case
$$\big||x|^4\varphi(x)-A_*\big|\le C\big[(Z^{1/3}|x|)^{-\zeta}+Z^{2/3}/c\big]\quad\text{for }|x|\ge 2Z^{-1/3},\qquad \zeta=\tfrac{\sqrt{73}-7}{2},$$
and also $|x|^4\varphi(x)\le A_*$ for $\ell<|x|$, together with the density, exterior-mass and radius laws with the constants $k$, $A_*$, $b_{\rm TF}$. In addition, $r^4\varphi(r)\to A_*$ as $r\to\infty$ for each fixed atom. Theorem D and Lemma 7.2 (Section 7) are the conditional no-pair statements described in §1.1.

### 1.5 Caveats

1. **Dependence on [P8] and [Oa].** Theorem A and Corollaries B and C use [P8, Proposition 2.1, Proposition 3.1, Corollary 4.5, Lemmas 5.1–5.3, Theorem 5.4]. These in turn use the inputs from [Oa] listed in [P8, Appendix A]. We did not check [Oa]. Our results are exactly as reliable as those intermediate results. Theorem D is conditional by design. Theorem R does not depend on [P8] or [Oa].
2. **Two spin states.** [Oa] and [P8] treat only $q=2$. Remark 5.4 records the constants for $q$ spin states. Any statement for $q\ne2$ would be *conditional* on $q$-versions of the [Oa] inputs, which are not available.
3. **No rates for Schrödinger atoms.** [P8] asserts no growth rate for $Z_{\rm bar}(s)$, and neither do we. All statements in Sections 2–5 and 7 are qualitative. Theorem R has explicit error terms.
4. **Expected densities only.** Like [P8], we control only the one-body density $\rho_\Psi$, that is, expected counts. We prove nothing about fluctuations or pointwise values of $\rho_\Psi$.
5. **Bethe–Salpeter.** We prove no statement about the BS equation. Section 8 is a heuristic discussion.

---

## 2. Inputs from [P8]

We use the notation of [P8, §§2–5] and recall only what is needed. A sequence $(s_\ell,Z_\ell)$ is *admissible* [P8, (3.1)] if
$$s_\ell\to0,\qquad Z_\ell\ge Z_{\rm bar}(s_\ell),\qquad Z_\ell s_\ell^3\to\infty,$$
and $\Psi_\ell\in\mathrm{GS}(Z_\ell)$ is arbitrary. In the proofs below the parameter $s$ of [P8, (2.2)] is always $s=s_\ell$.

**(I1) Counts** [P8, Proposition 2.1]. There is $D_0<\infty$ such that for fixed $0<\alpha<\beta<\infty$ and all $u>0$, every neutral ground state with $Z\ge Z_0$ satisfies $\|\#\{i:\alpha u<|x_i|<\beta u\}\|_{L^2(\mathbb P)}\le C_{\alpha,\beta}(\max\{u^{-3},1\}+\sqrt{D_0}\,u)$. Since $\mathbb E X\le\|X\|_2$, we get for $u=s_\ell<1$
$$s_\ell^3\,\mathbb E\,N_\ell(\alpha,\beta)\le s_\ell^3\|N_\ell(\alpha,\beta)\|_2\le C_{\alpha,\beta}(1+\sqrt{D_0})=:C'_{\alpha,\beta}, \tag{2.1}$$
where $N_\ell(\alpha,\beta)=\#\{i:\alpha s_\ell<|x_i|<\beta s_\ell\}$ as in [P8, §5].

**(I2) Retained data and uniform conditional convergence** [P8, Proposition 3.1 and Corollary 4.5]. Along every admissible sequence there are indices $j_\ell$ and events $G_\ell\in\mathcal F_{j_\ell}$ with $\mathbb P(G_\ell)\to1$. The rescaled conditional densities $\sigma_\ell(x)=s_\ell^6\mu_{j_\ell}(s_\ell x)$ are jointly measurable, nonnegative and bounded for each $\ell$, and for each compact annulus $A\subset\mathbb R^3\setminus\{0\}$
$$\sup_{\theta\in G_\ell}\|\sigma_\ell(\theta,\cdot)-\rho^*\|_{C(A)}\longrightarrow0 . \tag{2.2}$$

**(I3) Packets** [P8, (2.3) and the proof of Lemma 5.1]. $\mu_j(y)=\mathbb E[\sum_iK_{x_i}(y)\mid\mathcal F_j]$, where $K_z\ge0$ has mass one. The tower identity holds pointwise in $y$ [P8, §2.2], so
$$\mathbb E\,\mu_j(y)=\mathbb E\sum_iK_{x_i}(y)\qquad\text{for every }y. \tag{2.3}$$
Put $r_0=\varepsilon Z_\ell^{-1/3}$ and $\delta_\ell=c_1s_\ell^{w}\to0$. If $|z|\ge r_0$, then $K_z$ is supported in $\{|y-z|\le\delta_\ell|z|\}$ [P8, (5.4)]. If $|z|<r_0$, then $K_z$ is supported in $\{|y|\le r_0+c_1r_0^{1+w}\}$, and $r_0/s_\ell=\varepsilon(Z_\ell s_\ell^3)^{-1/3}\to0$.

**(I4) $L^2$ bound for conditional annular mass** [P8, proof of Lemma 5.2, (5.7)]. For fixed $0<a<b$, the variable $Y_\ell(a,b)=\int_{A(a,b)}\sigma_\ell$ satisfies $\|Y_\ell(a,b)\|_{L^2(\mathbb P)}\le C'$ for all large $\ell$, where $A(a,b)=\{a<|x|<b\}$.

**(I5) Exterior tightness** [P8, Lemma 5.3]. There is $C$ independent of $M$ such that $\limsup_\ell\nu_{s_\ell,\Psi_\ell}(\{|x|>M\})\le CM^{-3}$ along every admissible sequence.

**(I6) Radial tails** [P8, Theorem 5.4]. Along every admissible sequence, $\nu_{s_\ell,\Psi_\ell}(\{|x|>a\})\to b_{\rm TF}^3a^{-3}$ for every $a>0$.

---

## 3. The Sommerfeld limit along admissible sequences

**Proposition 3.1.** Let $(s_\ell,Z_\ell,\Psi_\ell)$ be admissible and write $\nu_\ell=\nu_{s_\ell,\Psi_\ell}$.

(i) For every $\varphi\in C_c(\mathbb R^3\setminus\{0\})$, $\int\varphi\,d\nu_\ell\to\int\varphi\rho^*$.

(ii) For every outer test function $\varphi$, $\int\varphi\,d\nu_\ell\to\int\varphi\rho^*$.

(iii) For every Borel $B\subset\{|x|\ge a\}$, $a>0$, with $|\partial B|=0$, $\nu_\ell(B)\to\int_B\rho^*$.

*Proof of (i).* Fix $0<a<b$ with $\operatorname{supp}\varphi\subset\bar A:=\{a\le|x|\le b\}$. Let $\omega_\varphi(t)=\sup\{|\varphi(u)-\varphi(v)|:|u-v|\le t\}$. Then $\omega_\varphi(t)\to0$ as $t\to0$ because $\varphi$ is uniformly continuous. All statements below are for $\ell$ large enough that $s_\ell<1/2$, $\delta_\ell\le1/2$ and $r_0+c_1r_0^{1+w}<as_\ell/2$.

*Step 1: conditional densities.* Put $X_\ell=\int\varphi\,\sigma_\ell\,dx$. This is a random variable, because $\sigma_\ell$ is jointly measurable. Since $\bar A\subset A(a/2,2b)$,
$$|X_\ell|\le\|\varphi\|_\infty\,Y_\ell(a/2,2b).$$
On $G_\ell$, (2.2) applied to the compact annulus $\bar A$ gives
$$\sup_{\theta\in G_\ell}\Big|X_\ell(\theta)-\int\varphi\rho^*\Big|\le\|\varphi\|_\infty|\bar A|\sup_{\theta\in G_\ell}\|\sigma_\ell(\theta,\cdot)-\rho^*\|_{C(\bar A)}=:\eta_\ell\to0 .$$
Hence, by (I4) and Cauchy–Schwarz,
$$\Big|\mathbb EX_\ell-\int\varphi\rho^*\Big|\le\eta_\ell+\Big|\int\varphi\rho^*\Big|\,\mathbb P(G_\ell^c)+\|\varphi\|_\infty C'\,\mathbb P(G_\ell^c)^{1/2}\longrightarrow0. \tag{3.1}$$
No independence between $G_\ell$ and $\sigma_\ell$ is needed.

*Step 2: removal of conditioning.* Change variables $y=s_\ell x$. Write $\varphi=\varphi_+-\varphi_-$ and apply Tonelli to each part, which is legitimate since $\mu_j\ge0$ and $\int\mu_j=Z_\ell$. Then (2.3) gives
$$\mathbb EX_\ell=s_\ell^3\int\varphi(y/s_\ell)\,\mathbb E\mu_{j_\ell}(y)\,dy=s_\ell^3\,\mathbb E\sum_{i=1}^{Z_\ell}\Theta_\ell(x_i),\qquad\Theta_\ell(z):=\int\varphi(y/s_\ell)K_z(y)\,dy . \tag{3.2}$$
This is the identity [P8, (5.1)] with the indicator of an annulus replaced by $\varphi$, after taking expectations.

*Step 3: removal of smoothing.* We claim that for every $z\in\mathbb R^3$
$$|\Theta_\ell(z)-\varphi(z/s_\ell)|\le\omega_\varphi(2b\delta_\ell)\,\mathbf 1\{a s_\ell/2\le|z|\le 2bs_\ell\}. \tag{3.3}$$

- If $|z|<r_0$, then $K_z$ lives in $\{|y|<as_\ell/2\}$, where $\varphi(\cdot/s_\ell)=0$. Also $|z|<r_0<as_\ell$. Both terms vanish.
- If $|z|\ge r_0$ and $y\in\operatorname{supp}K_z$, then $(1-\delta_\ell)|z|\le|y|\le(1+\delta_\ell)|z|$ and $|y-z|\le\delta_\ell|z|$. Suppose $\varphi(y/s_\ell)\ne0$ for some such $y$, or $\varphi(z/s_\ell)\ne0$. Then $|y|$ or $|z|$ lies in $[as_\ell,bs_\ell]$. Since $\delta_\ell\le1/2$, this gives $as_\ell/2\le|z|\le2bs_\ell$, and so $|y/s_\ell-z/s_\ell|\le\delta_\ell|z|/s_\ell\le2b\delta_\ell$. In that case $|\Theta_\ell(z)-\varphi(z/s_\ell)|=|\int(\varphi(y/s_\ell)-\varphi(z/s_\ell))K_z(y)dy|\le\omega_\varphi(2b\delta_\ell)$, because $K_z$ has mass one.
- Otherwise both terms vanish.

This proves (3.3). Fixed spheres carry zero expected count [P8, §5]. Hence by (3.3) and (2.1), with $(\alpha,\beta)=(a/4,4b)$,
$$\Big|s_\ell^3\,\mathbb E\sum_i\Theta_\ell(x_i)-s_\ell^3\,\mathbb E\sum_i\varphi(x_i/s_\ell)\Big|\le\omega_\varphi(2b\delta_\ell)\,s_\ell^3\,\mathbb EN_\ell(a/4,4b)\le C'_{a/4,4b}\,\omega_\varphi(2b\delta_\ell)\to0 .$$

*Step 4.* By [P8, (1.8)] and the change of variables, $s_\ell^3\,\mathbb E\sum_i\varphi(x_i/s_\ell)=s_\ell^3\int\varphi(y/s_\ell)\rho_{\Psi_\ell}(y)dy=\int\varphi\,d\nu_\ell$. Combining Steps 1–3 gives $\int\varphi\,d\nu_\ell\to\int\varphi\rho^*$. $\square$

*Proof of (ii).* Let $\varphi$ vanish on $\{|x|<a\}$ and let $M>a$. Let $\chi_M(x)=\min\{1,\max\{0,M+1-|x|\}\}$. Then $\varphi\chi_M\in C_c(\mathbb R^3\setminus\{0\})$, with support in $\{a\le|x|\le M+1\}$. By (i), $\int\varphi\chi_M d\nu_\ell\to\int\varphi\chi_M\rho^*$. Moreover
$$\Big|\int\varphi\,d\nu_\ell-\int\varphi\chi_M\,d\nu_\ell\Big|\le\|\varphi\|_\infty\,\nu_\ell(\{|x|>M\}),\qquad\Big|\int\varphi\rho^*-\int\varphi\chi_M\rho^*\Big|\le\|\varphi\|_\infty\,4A_*M^{-3}.$$
By (I5), $\limsup_\ell|\int\varphi\,d\nu_\ell-\int\varphi\rho^*|\le\|\varphi\|_\infty(C+4A_*)M^{-3}$. Let $M\to\infty$. $\square$

*Proof of (iii).* Let $B^\circ$ and $\bar B$ be the interior and closure of $B$ in $\mathbb R^3$. Then $B^\circ\subset\{|x|>a\}$ and $\bar B\subset\{|x|\ge a\}$. For $n>2/a$ put
$$\varphi_n(x)=\min\{1,\,n\,\mathrm{dist}(x,\mathbb R^3\setminus B^\circ)\},\qquad\psi_n(x)=\max\{0,\,1-n\,\mathrm{dist}(x,\bar B)\}.$$
Both are continuous with values in $[0,1]$. $\varphi_n$ vanishes off $B^\circ$, and $\psi_n$ vanishes on $\{|x|<a-1/n\}\supset\{|x|<a/2\}$. Hence both are outer test functions. Moreover $\varphi_n\le\mathbf 1_{B^\circ}\le\mathbf 1_B\le\mathbf 1_{\bar B}\le\psi_n$, with $\varphi_n\uparrow\mathbf 1_{B^\circ}$ and $\psi_n\downarrow\mathbf 1_{\bar B}$ pointwise. By (ii),
$$\int\varphi_n\rho^*\le\liminf_\ell\nu_\ell(B)\le\limsup_\ell\nu_\ell(B)\le\int\psi_n\rho^*.$$
By monotone convergence, and by dominated convergence with dominating function $\mathbf 1_{\{|x|\ge a/2\}}\rho^*\in L^1$, the outer bounds tend to $\int_{B^\circ}\rho^*$ and $\int_{\bar B}\rho^*$. These are equal, because $\rho^*\,dx$ is absolutely continuous and $|\bar B\setminus B^\circ|=|\partial B|=0$. Both equal $\int_B\rho^*$. $\square$

**Remark 3.2 (why the origin must be excluded).** $\nu_\ell(\mathbb R^3)=s_\ell^3Z_\ell\to\infty$, and $\rho^*\notin L^1$ near $0$. So no convergence statement can include test functions that are nonzero near the origin. The admissible scales $Z^{-1/3}\ll s\ll1$ lie strictly between the Thomas–Fermi bulk scale and the scale of order one. At the latter, [Oa, Theorem 1.2] (as recalled in [P8, §1.2]) gives two-sided bounds but no universal profile.

---

## 4. Uniform thresholds: proof of Theorem A

The step from admissible sequences to a uniform threshold follows the finite-threshold argument in the proof of [P8, Theorem 1.1].

**Lemma 4.1.** If $s_\ell\to0$ with $0<s_\ell\le s_1$, $Z_\ell\ge Z_{\min}(s_\ell)$ and $\Psi_\ell\in\mathrm{GS}(Z_\ell)$, then $(s_\ell,Z_\ell,\Psi_\ell)$ is admissible.

*Proof.* $Z_\ell\ge Z_{\rm bar}(s_\ell)$ by (1.1). Also $Z_\ell s_\ell^3\ge s_\ell^{-1}\to\infty$. $\square$

*Proof of Theorem A.* Suppose (1.2) fails for some outer test function $\varphi$. Then there are $\epsilon>0$, a sequence $s_\ell\downarrow0$, charges $Z_\ell\ge Z_{\min}(s_\ell)$ and states $\Psi_\ell\in\mathrm{GS}(Z_\ell)$ with $|\int\varphi\,d\nu_{s_\ell,\Psi_\ell}-\int\varphi\rho^*|\ge\epsilon$ for all $\ell$. By Lemma 4.1 this sequence is admissible, which contradicts Proposition 3.1(ii). The proof of (1.3) is identical and uses Proposition 3.1(iii).

For the iterated form, fix a family $(\Psi_Z)$ and $\epsilon>0$. By (1.2) there is $s_\epsilon>0$ such that for $0<s<s_\epsilon$ and all $Z\ge Z_{\min}(s)$ the deviation is at most $\epsilon$. Discarding the finitely many $Z<Z_{\min}(s)$ does not change the $\limsup_Z$. $\square$

The threshold $Z_{\min}(s)$ does not depend on $\varphi$ or $B$; only the rate of convergence in $s$ does.

---

## 5. Consequences

### 5.1 Conical radii (Corollary B)

*Proof of Corollary B.* Let $\Omega$ be as in the statement and $a>0$. Put $B_a=\mathcal C_\Omega\cap\{|x|>a\}$. Its boundary in $\mathbb R^3$ is contained in $\{|x|=a\}\cup\{0\}\cup\{x\ne0:x/|x|\in\partial_{S^2}\Omega\}$. The last set is Lebesgue-null by polar coordinates, since $|\partial_{S^2}\Omega|=0$. Hence $|\partial B_a|=0$. In polar coordinates,
$$\int_{B_a}\rho^*=|\Omega|\,kA_*^{3/2}\int_a^\infty r^{-4}dr=\frac{|\Omega|}{4\pi}\cdot\frac{4\pi kA_*^{3/2}}{3a^3}=\frac{|\Omega|}{4\pi}\frac{b_{\rm TF}^3}{a^3}=\frac{b_\Omega^3}{a^3}, \tag{5.1}$$
using $4\pi kA_*^{1/2}=12$ and $4A_*=b_{\rm TF}^3$. Note that $\nu_{s,\Psi}(B_a)=s^3T^\Omega_\Psi(as)$.

Fix $0<a_-<b_\Omega<a_+$. Apply (1.3) to $B_{a_\pm}$ with $s=m^{-1/3}$. There is $m_0$ such that for all real $m\ge m_0$ with $m^{-1/3}\le s_1$, all $Z\ge Z_{\min}(m^{-1/3})$ and all $\Psi\in\mathrm{GS}(Z)$, we have $m^{-1}T^\Omega_\Psi(a_-m^{-1/3})>1$ and $m^{-1}T^\Omega_\Psi(a_+m^{-1/3})<1$. Indeed the limits $b_\Omega^3/a_-^3>1$ and $b_\Omega^3/a_+^3<1$ are approached uniformly.

The function $r\mapsto T^\Omega_\Psi(r)$ is nonincreasing and tends to $0$ as $r\to\infty$, so the set defining $R^\Omega_m$ is nonempty. Every $r\le a_-m^{-1/3}$ has $T^\Omega_\Psi(r)\ge T^\Omega_\Psi(a_-m^{-1/3})>m$, so such $r$ do not belong to the set. On the other hand, $a_+m^{-1/3}$ does belong to it. Thus $a_-\le m^{1/3}R^\Omega_m(\Psi)\le a_+$ uniformly. Since $a_\pm$ can be taken arbitrarily close to $b_\Omega$, this proves (1.4). The iterated limits follow by discarding finitely many $Z$ for each fixed $m$, as in [P8, proof of Theorem 1.1].

For the ratio statement, apply (1.3) to $B_a$ for $\Omega_1$ and $\Omega_2$. By (5.1) the limits are $(|\Omega_i|/4\pi)b_{\rm TF}^3a^{-3}>0$. A quotient of two quantities that converge uniformly to positive limits converges uniformly to the quotient of the limits. $\square$

**Remark 5.1.** For $\Omega=S^2$ the cone is $\mathbb R^3\setminus\{0\}$ and $R^{S^2}_m=R_m$. Corollary B then reduces to [P8, Theorem 1.1] and its uniform form [P8, (5.11)]. For a polar cap of half-angle $\vartheta$, $b_\Omega=((1-\cos\vartheta)/2)^{1/3}b_{\rm TF}$. The script `verify.py` checks the cone masses numerically.

**Remark 5.2 (isotropy).** $\rho_\Psi$ need not be rotation invariant. The ground eigenspace of $H_Z$ is invariant under rotations, but a single ground state, and its density, may have angular structure. Corollary B shows that at intermediate scales the angular structure of the *expected* outer mass disappears in the limit, uniformly over the ground eigenspace. The input that makes this possible is that the limiting profile in [P8, Lemma 4.3] is identified without any radiality assumption.

### 5.2 Screened potential (Corollary C)

*Proof of Corollary C.* Tonelli's theorem and Newton's identity $\frac1{4\pi}\int_{S^2}|r\omega-y|^{-1}d\omega=\max\{r,|y|\}^{-1}$ (recalled in [P8, proof of Lemma 4.1]) give
$$\overline\Phi_\Psi(r)=\frac Zr-\int\frac{\rho_\Psi(y)}{\max\{r,|y|\}}dy=\int_{|y|>r}\Big(\frac1r-\frac1{|y|}\Big)\rho_\Psi(y)\,dy\qquad(r>0). \tag{5.2}$$
The second equality uses exact neutrality, $\int\rho_\Psi=Z$. All integrals are finite, since the integrand is at most $\rho_\Psi/r$.

Substitute $y=sx$, $r=as$. This gives $s^4\overline\Phi_\Psi(as)=\int\varphi_a\,d\nu_{s,\Psi}$ with $\varphi_a(x)=(1/a-1/|x|)_+$. This is an outer test function: it is continuous on $\mathbb R^3\setminus\{0\}$, bounded by $1/a$, and vanishes on $\{|x|\le a\}$. By (1.2) the limit is
$$\int\varphi_a\rho^*=4\pi kA_*^{3/2}\int_a^\infty\Big(\frac1a-\frac1r\Big)r^{-4}dr=4\pi kA_*^{3/2}\Big(\frac1{3a^4}-\frac1{4a^4}\Big)=\frac{12A_*}{12a^4}=\frac{A_*}{a^4}.$$

Similarly, $s^4\int_{|y|>as}\rho_\Psi(y)|y|^{-1}dy=\int\psi_a\,d\nu_{s,\Psi}$ with $\psi_a(x)=|x|^{-1}\mathbf 1_{\{|x|>a\}}$. This function is not continuous at $|x|=a$, so we sandwich it. Choose continuous outer test functions $\psi_a^-\le\psi_a\le\psi_a^+$ that agree with $\psi_a$ outside $\{a-\eta\le|x|\le a+\eta\}$ and take values in $[0,1/(a-\eta)]$ there. By (1.2) the upper and lower limits differ from $\int\psi_a\rho^*$ by at most $(a-\eta)^{-1}\int_{a-\eta\le|x|\le a+\eta}\rho^*\to0$ as $\eta\to0$. Finally, $\int\psi_a\rho^*=4\pi kA_*^{3/2}/(4a^4)=3A_*/a^4$.

The iterated form follows as in §4 by taking $a=1$ and $s=r$. $\square$

As a consistency check, (5.2) and (5.1) give $\frac{1}{a}\cdot4A_*a^{-3}-3A_*a^{-4}=A_*a^{-4}$. This is the Sommerfeld value $F_*(x)=A_*|x|^{-4}$ on $|x|=a$, as it should be.

**Remark 5.3 (what is not obtained).**

(a) *Non-averaged potential.* For a non-radial test function $\varphi$ supported in $\{a\le|x|\le b\}$, set $\psi=K*\varphi(\cdot/s)$. Neutrality gives $\int\varphi(x)\,s^4\Phi_\Psi(sx)\,dx=s\int(\psi(0)-\psi(z))\rho_\Psi(z)\,dz$. For $|z|<as$, the difference $\psi(0)-\psi(z)$ is a harmonic function vanishing at $0$, of size $O(s|z|)$; it no longer vanishes identically as it does in the radial case (5.2). Its contribution is controlled by the core dipole-type quantity $s^2\int_{|z|<as}|z|\rho_\Psi$. The count bounds (I1) give only $O((Zs^3)^{2/3})$ for this quantity, which diverges. We do not know how to control it uniformly over ground states with the inputs of [P8]. The conditional fields $F_\ell$ do converge non-radially on $G_\ell$ [P8, Proposition 4.4]. But passing to expectations would need $L^2$ control of $F_\ell$ off $G_\ell$, and that control is not available.

(b) *Pointwise density.* Proposition 3.1 is a weak statement. Nothing in [P8] or [Oa], as used here, controls the regularity of $\rho_\Psi$ at the intermediate scale. So pointwise convergence of $s^6\rho_\Psi(s\,\cdot)$ is not claimed.

(c) *Rates and joint limits.* Without a rate for $Z_{\rm bar}(s)$, the iterated limits cannot be replaced by a joint limit in the regime $Z/m\to\infty$ alone. Here, in contrast with [Ob], the regime is $Z\ge Z_{\min}(m^{-1/3})$.

**Remark 5.4 (spin multiplicity $q$, conditional).** For $q$ spin states and kinetic energy $-\Delta/2$, the Thomas–Fermi constant is $k_q=q\,2^{1/2}/(3\pi^2)$. The homogeneous solution of $\Delta F=4\pi k_qF^{3/2}$ is $A_*(q)|x|^{-4}$ with $A_*(q)=(3/(\pi k_q))^2=81\pi^2/(2q^2)$. The corresponding radius constant is $b_{\rm TF}(q)=(4A_*(q))^{1/3}=(162\pi^2/q^2)^{1/3}$; $q=2$ gives $(81\pi^2/2)^{1/3}$. The deterministic parts of [P8] (§4 and the arguments above) use only these constants. Theorem A and Corollaries B–C with $A_*(q)$, $b_{\rm TF}(q)$ would therefore follow *if* the inputs of [Oa] listed in [P8, Appendix A] held for $q$ spin states. [Oa] states them only for $q=2$, and we have not checked whether its proofs extend. This remark is a conditional statement, not a theorem. `verify.py` checks the constants.

---

---

## 6. Relativistic Thomas–Fermi atoms (unconditional)

This section is independent of [P8] and [Oa]. Throughout, $k=2^{3/2}/(3\pi^2)$, $A_*=81\pi^2/8$, $b_{\rm TF}^3=4A_*$ and $\zeta=(\sqrt{73}-7)/2\approx0.772$; note $\zeta^2+7\zeta=6$.

### 6.1 The model

**Nucleus.** Fix a profile $n:\mathbb R^3\to[0,\infty)$ satisfying

> **(N)** $n$ is radial and bounded, $\operatorname{supp}n\subset\{|x|\le1\}$, $\int n=1$, and $n\ge n_->0$ a.e. on $\{1-\delta_n<|x|<1\}$ for some $\delta_n\in(0,1)$.

The uniformly charged ball $n=\frac3{4\pi}\mathbf 1_{\{|x|<1\}}$ is an example. Put $V_1=n*|\cdot|^{-1}$. By Newton's theorem, $V_1(x)\le|x|^{-1}$ everywhere, with equality for $|x|\ge1$, and $C_n:=\sup V_1<\infty$ (for the uniform ball $C_n=3/2$). For $Z,\ell>0$ let $n_\ell(x)=\ell^{-3}n(x/\ell)$ and
$$V_{Z,\ell}(x)=Zn_\ell*|\cdot|^{-1}(x)=\tfrac Z\ell V_1(x/\ell)\le\min\{Z/|x|,\ ZC_n/\ell\}.$$

**Local relation.** For $c>0$ (the speed of light, $c=1/\alpha$ in atomic units) put
$$F_c(t)=\frac1{3\pi^2}\Big(2t+\frac{t^2}{c^2}\Big)_+^{3/2}=k\,t^{3/2}\Big(1+\frac{t}{2c^2}\Big)^{3/2}\quad(t\ge0),\qquad F_c(t)=0\ (t\le0).$$
$F_c$ is $C^1$ and nondecreasing on $\mathbb R$, and $F_c(t)\ge k\,t_+^{3/2}$. The identity $\sqrt{c^2p^2+c^4}-c^2=t\iff p^2=2t+t^2/c^2$ shows that $F_c(t)=p_F^3/(3\pi^2)$ is the density of a two-spin relativistic Fermi gas whose Fermi kinetic energy $\sqrt{c^2p_F^2+c^4}-c^2$ equals $t$. As $c\to\infty$, $F_c(t)\to kt_+^{3/2}$, which is the nonrelativistic relation.

**Remark 6.1 (why an extended nucleus).** The Vallarta–Rosen functional [VR32] is
$$\mathcal E(\rho)=\int\tau_c(\rho)-Z\int\frac{\rho}{|x|}+D(\rho,\rho),\qquad \tau_c(\rho)=\frac1{\pi^2}\int_0^{(3\pi^2\rho)^{1/3}}\big(\sqrt{c^2p^2+c^4}-c^2\big)p^2\,dp .$$
Its Euler–Lagrange equation $\tau_c'(\rho)=\varphi$ is the relation $\rho=F_c(\varphi)$. With a point nucleus, $\mathcal E$ is unbounded below for every $Z,c>0$, as noted in [BeS26]. Here is a short argument. Since $\sqrt{c^2p^2+c^4}-c^2\le cp$, we have $\tau_c(\rho)\le c(3\pi^2)^{4/3}\rho^{4/3}/(4\pi^2)$. Take $\rho_{\mu,\delta}(x)=\mu\delta^3g(\delta x)$ with $0\le g\in C_c^\infty$ and $\int g=1$. Then
$$\mathcal E(\rho_{\mu,\delta})\le\delta\Big[\tfrac{c(3\pi^2)^{4/3}}{4\pi^2}\mu^{4/3}\!\int g^{4/3}+\mu^2D(g,g)-Z\mu\!\int\frac{g}{|x|}\Big].$$
For small $\mu$ the bracket is negative, and $\delta\to\infty$ gives $\mathcal E\to-\infty$. Correspondingly, any solution of the rTF equation with a point nucleus would have $\rho\sim(Z/c)^3/(3\pi^2|x|^3)$ near $0$, which is not integrable. We therefore smear the nucleus. A Weizsäcker term is the other standard remedy (Engel–Dreizler; see [CS20, BeS26]).

**Definition 6.2.** A *radial rTF solution* with parameters $(Z,c,\ell)$ is a radial $0\le\rho\in L^1(\mathbb R^3)$ such that, with
$$\varphi:=V_{Z,\ell}-\rho*|\cdot|^{-1},$$
the relation $\rho=F_c(\varphi)$ holds a.e. We write $Q(r)=\int_{|x|<r}\rho$ and $T(r)=\int_{|x|>r}\rho$ (exterior electron mass).

**Lemma 6.3 (basic properties).** Let $\rho$ be a radial rTF solution with parameters $(Z,c,\ell)$.

(a) $\rho$ is bounded, and after modification on a null set $\rho=F_c(\varphi)$ is continuous. $\varphi\in C^1(\mathbb R^3)\cap C^2(\{|x|>\ell\})$, $\Delta\varphi=4\pi(\rho-Zn_\ell)$ in $\mathcal D'(\mathbb R^3)$, and $\varphi\le V_{Z,\ell}$.

(b) $\varphi\ge0$ and $\int\rho=Z$ (neutrality). For $r\ge\ell$,
$$\varphi(r)=\frac{Z-Q(r)}r-\int_{|y|>r}\frac{\rho(y)}{|y|}dy,\qquad T(r)=-r^2\varphi'(r),\qquad \varphi(r)=\int_r^\infty\frac{T(s)}{s^2}ds .$$

(c) $\varphi>0$ on $\{|x|>\ell\}$.

(d) There is at most one radial rTF solution with given parameters.

*Proof.* (a) Since $\rho*|\cdot|^{-1}\ge0$, we have $\varphi\le V_{Z,\ell}\le ZC_n/\ell$, hence $\rho\le F_c(ZC_n/\ell)$. Then $\rho\in L^1\cap L^\infty$, so $\rho*|\cdot|^{-1}\in C^1$. Since $n$ is bounded with compact support, $V_{Z,\ell}\in C^1$ too. Thus $\varphi\in C^1$, and $F_c(\varphi)$ is a continuous representative of $\rho$. On $\{|x|>\ell\}$ we have $\Delta\varphi=4\pi F_c(\varphi)$, whose right side is locally Lipschitz; elliptic regularity gives $\varphi\in C^{2}$ there. The distributional identity is Poisson's equation.

(b) The Newton formula for $r\ge\ell$ is Newton's theorem for radial charges. It also gives $|\varphi(r)|\le(Z+\|\rho\|_1)/r\to0$ as $r\to\infty$. Let $U=\{\varphi<0\}$, an open set. On $U$, $\rho=0$, so $\Delta\varphi=-4\pi Zn_\ell\le0$, and $\varphi$ is a continuous superharmonic function on $U$. If $U\ne\emptyset$, then $\inf_U\varphi<0$ is attained at some point of $U$, because $\varphi\to0$ at infinity and $\varphi=0$ on $\partial U$. By the strong minimum principle $\varphi$ is then constant on that component of $U$. This is impossible: if the component has a boundary point, $\varphi$ vanishes there, and otherwise the component is $\mathbb R^3$, where $\varphi\to0$. Hence $\varphi\ge0$.

Let $Q_\infty=\int\rho$. If $Q_\infty>Z$, then $\varphi(r)\le(Z-Q(r))/r<0$ for large $r$, a contradiction. If $Q_\infty<Z$, then $\varphi(r)\ge(Z-Q_\infty-T(r))/r\ge(Z-Q_\infty)/(2r)$ for large $r$. Hence $\rho\ge k\varphi^{3/2}\ge c_0r^{-3/2}$ there, which is not integrable, again a contradiction. So $Q_\infty=Z$. Differentiating the Newton formula gives $-r^2\varphi'(r)=Z-Q(r)=T(r)$, and integrating from $r$ to $\infty$ gives the last identity.

(c) On $(\ell,\infty)$ the radial function solves $(r^2\varphi')'=4\pi r^2F_c(\varphi)$, and $F_c$ is locally Lipschitz. Suppose $\varphi(r_0)=0$ for some $r_0>\ell$. Then $\varphi'(r_0)=0$, since $0$ is a minimum. Uniqueness for this initial value problem gives $\varphi\equiv0$ on $(\ell,\infty)$, so $\varphi(\ell)=\varphi'(\ell)=0$ by $C^1$ continuity. For $0<r\le\ell$ put $m(r)=-r^2\varphi'(r)=Z\int_{|x|<r}n_\ell-Q(r)$ (Gauss). Then $m$ is absolutely continuous and $m(\ell)=0$. Moreover $m'(r)=4\pi r^2(Zn_\ell(r)-F_c(\varphi(r)))$. By (N), $Zn_\ell\ge Zn_-\ell^{-3}$ a.e. near $r=\ell^-$, while $F_c(\varphi(r))\to0$. Hence $m'>0$ a.e. on some $(\ell-\delta',\ell)$, so $m<0$ there. Then $\varphi'>0$ there, and $\varphi(r)<\varphi(\ell)=0$, which contradicts (b).

(d) Let $\rho_1,\rho_2$ be two solutions, with potentials $\varphi_1,\varphi_2$. The nuclear terms cancel, so $\Delta(\varphi_1-\varphi_2)=4\pi(F_c(\varphi_1)-F_c(\varphi_2))\ge0$ in $\mathcal D'(U)$, where $U=\{\varphi_1>\varphi_2\}$. So $\varphi_1-\varphi_2$ is continuous and subharmonic on $U$, vanishes on $\partial U$ and tends to $0$ at infinity. The maximum principle gives $U=\emptyset$. By symmetry $\varphi_1=\varphi_2$, hence $\rho_1=F_c(\varphi_1)=\rho_2$. $\square$

*Existence (quoted, not reproved).* The equation $-\Delta\varphi+4\pi F_c(\varphi)=4\pi Zn_\ell$ has the form $-\Delta u+\beta(u)=f$ with $f\in L^1(\mathbb R^3)$ and $\beta$ continuous and nondecreasing with $\beta(0)=0$. The $L^1$ theory of Brezis and Strauss [BS73] gives a solution with $\beta(u)\in L^1$. That solution is the Newtonian potential of $f-\beta(u)$, and it is radial by uniqueness and rotation invariance, so $\rho=F_c(u)$ is a radial rTF solution. The statements below concern *the* radial rTF solution. They hold for every solution in the sense of Definition 6.2, whatever its origin.

### 6.2 Sommerfeld barriers

**Lemma 6.4 (Sommerfeld barriers).** Let $R>0$, $\Omega_R=\{|x|>R\}$, and let $\phi\in C(\overline{\Omega_R})\cap C^2(\Omega_R)$ satisfy $\phi\ge0$ and $\phi(x)\to0$ as $|x|\to\infty$. Write $t=(R/|x|)^\zeta$.

(a) If $\Delta\phi\ge4\pi k\phi^{3/2}$ in $\Omega_R$, $a\ge0$, and $\phi\le A_*R^{-4}(1+a)^2$ on $\partial\Omega_R$, then $\phi(x)\le A_*|x|^{-4}(1+at)^2$ in $\Omega_R$.

(b) If $\Delta\phi\le4\pi k(1+\eta)\phi^{3/2}$ in $\Omega_R$ for some $\eta\ge0$, $a\ge0$, and $\phi\ge(1+\eta)^{-2}A_*R^{-4}(1+a)^{-2}$ on $\partial\Omega_R$, then $\phi(x)\ge(1+\eta)^{-2}A_*|x|^{-4}(1+at)^{-2}$ in $\Omega_R$.

*Proof.* For a radial $w=A_*r^{-4}h(t)$, a direct computation with $\zeta^2+7\zeta=6$ and $4\pi kA_*^{1/2}=12$ gives
$$\frac{r^6}{A_*}\big(\Delta w-4\pi kw^{3/2}\big)=D[h]:=12h+6th'+\zeta^2t^2h''-12h^{3/2}.$$
(Writing $L=r\,d/dr$, one has $\Delta g=r^{-2}(L^2+L)g$ and $Lt=-\zeta t$.) With $s=at$:
$$D[(1+s)^2]=-2s^2(6s+7\zeta)\le0,\qquad D[(1+s)^{-2}]=\frac{6\zeta^2s^2}{(1+s)^4}\ge0 .$$
So $W_a^+=A_*r^{-4}(1+at)^2$ is a supersolution and $W_a^-=A_*r^{-4}(1+at)^{-2}$ a subsolution of $\Delta w=4\pi kw^{3/2}$ on $\Omega_R$.

(a) Let $U=\{\phi>W_a^+\}\cap\Omega_R$. On $U$, $\Delta(\phi-W^+_a)\ge4\pi k(\phi^{3/2}-(W_a^+)^{3/2})>0$. The function $\phi-W_a^+$ is continuous on $\overline{\Omega_R}$, at most $0$ on $\partial\Omega_R$, and tends to $0$ at infinity. If $U\neq\emptyset$, it attains a positive maximum at some $x_0\in U$, where $\Delta(\phi-W_a^+)(x_0)\le0$, a contradiction.

(b) $\tilde\phi=(1+\eta)^2\phi$ satisfies $\Delta\tilde\phi\le4\pi k\tilde\phi^{3/2}$ and $\tilde\phi\ge W_a^-$ on $\partial\Omega_R$. The same argument applied to $W_a^--\tilde\phi$, which has $\limsup\le0$ at infinity since $\tilde\phi\ge0$, gives $\tilde\phi\ge W_a^-$. $\square$

The closed forms of $D$ are checked against finite differences in `verify.py`. Lemma 6.4 is a form of Solovej's Sommerfeld estimate [S03, §4], which also allows non-radial solutions. We have included the short proof because we need the explicit constants.

### 6.3 The nonrelativistic TF atom

Let $\psi_{\rm TF}$ be the neutral TF potential of a unit point charge (kinetic energy $-\Delta/2$, two spins) [LS77]. It is radial, positive and $C^2$ on $\mathbb R^3\setminus\{0\}$, where it solves $\Delta\psi=4\pi k\psi^{3/2}$. Moreover $\psi_{\rm TF}=|y|^{-1}-\sigma_{\rm TF}*|\cdot|^{-1}$ with $\sigma_{\rm TF}=k\psi_{\rm TF}^{3/2}$ and $\int\sigma_{\rm TF}=1$. Since $\sigma_{\rm TF}\le k|y|^{-3/2}$, the constant $c_{\rm TF}:=\int\sigma_{\rm TF}(y)|y|^{-1}dy$ is finite. Numerically $c_{\rm TF}=-\chi'(0)/b\approx1.7937$, with $b=(4\pi k)^{-2/3}$ and $\chi'(0)\approx-1.588071$; only finiteness is used. Because the electronic potential of a radial density is nonincreasing in $|y|$, it is at most its value $c_{\rm TF}$ at $0$. The TF potential of charge $q>0$ is $\psi^{(q)}(y)=q^{4/3}\psi_{\rm TF}(q^{1/3}y)$, and
$$\frac q{|y|}-c_{\rm TF}\,q^{4/3}\le\psi^{(q)}(y)\le\frac q{|y|}. \tag{6.1}$$

**Lemma 6.5 (Sommerfeld law for TF, with rate).** Put $g(t)=t^4\psi_{\rm TF}(t)$ and $a_-=(A_*/\psi_{\rm TF}(1))^{1/2}-1$. Then $g(t)\le A_*$ for all $t>0$, and
$$0\le A_*-g(t)\le2A_*a_-\,t^{-\zeta}\qquad(t\ge1).$$

*Proof.* Let $0<R\le A_*^{1/3}$. Then $\psi_{\rm TF}(R)\le1/R\le A_*R^{-4}$, and Lemma 6.4(a) with $a=0$ gives $\psi_{\rm TF}\le A_*|y|^{-4}$ on $|y|>R$. Since $\psi_{\rm TF}(1)\le1<A_*$, we have $a_-\ge0$, and Lemma 6.4(b) with $R=1$, $\eta=0$, $a=a_-$ gives $g(t)\ge A_*(1+a_-t^{-\zeta})^{-2}\ge A_*(1-2a_-t^{-\zeta})$. $\square$

Numerically $\psi_{\rm TF}(1)\approx0.3907$ and $a_-\approx14.99$ (`verify.py`). Lemma 6.5 recovers the classical Sommerfeld asymptotics [LS77] with the rate exponent $\zeta$ [S03, §4].

### 6.4 Comparison of the rTF atom with TF atoms

**Scaling.** Let $\rho$ be the radial rTF solution with parameters $(Z,c,\ell)$, and put
$$\kappa=\frac{Z^{4/3}}{c^2},\qquad\lambda=Z^{1/3}\ell,\qquad \psi(y)=Z^{-4/3}\varphi(Z^{-1/3}y),\qquad\sigma(y)=Z^{-2}\rho(Z^{-1/3}y). \tag{6.2}$$
A change of variables shows that $\sigma$ is the radial rTF solution with parameters $(1,\kappa^{-1/2},\lambda)$. Its local relation is $f_\kappa(t)=(3\pi^2)^{-1}(2t+\kappa t^2)_+^{3/2}$, and its potential is $\psi=V_{1,\lambda}-\sigma*|\cdot|^{-1}$. The quantities $|x|^4\varphi(x)=|y|^4\psi(y)$ and $|x|^6\rho(x)=|y|^6\sigma(y)$ are invariant, and $r^3T_\rho(r)=u^3T_\sigma(u)$ with $u=Z^{1/3}r$. For $c=Z/\gamma$ (that is, $\gamma=Z\alpha$) we have $\kappa=\gamma^2Z^{-2/3}$.

**Proposition 6.6 (TF sandwich).** Let $\sigma$ be the radial rTF solution with parameters $(1,\kappa^{-1/2},\lambda)$, where $0<\kappa\le1$. Let $r_1$ satisfy $\lambda<r_1\le\frac12$ and $(1+2c_{\rm TF}r_1)^{4/3}\le2$. With $K_1=\sqrt2/(3\pi^2)$ define
$$q_1=K_1\Big[\tfrac{2^{3/2}8\pi}{3}r_1^{3/2}+\kappa^{3/2}\big(\tfrac{4\pi}3C_n^3+4\pi\log\tfrac{r_1}{\lambda}\big)\Big],\qquad C_\star=1+\frac{32}{3\pi}+\frac{4\sqrt2}{3\pi}\frac{\kappa^{3/2}}{r_1},$$
$$q=1-q_1-C_\star r_1,\qquad q'=1+2c_{\rm TF}r_1,\qquad \eta=\Big(1+\frac{\kappa}{2r_1}\Big)^{3/2}-1 .$$
If $q>0$, then for all $|y|\ge r_1$
$$(1+\eta)^{-2}\psi^{(q)}(y)\ \le\ \psi(y)\ \le\ \psi^{(q')}(y). \tag{6.3}$$

*Proof.* *Step 1 (pointwise bounds).* By Lemma 6.3(a), $0\le\psi\le V_{1,\lambda}\le\min\{|y|^{-1},C_n/\lambda\}$. Since $(a+b)^{3/2}\le\sqrt2(a^{3/2}+b^{3/2})$,
$$f_\kappa(t)\le K_1\big[(2t)^{3/2}+\kappa^{3/2}t^3\big]\qquad(t\ge0). \tag{6.4}$$

*Step 2 (inner mass).* Use (6.4) with $t\le|y|^{-1}$ in the first term. In the second term use $t\le C_n/\lambda$ on $|y|<\lambda$ and $t\le|y|^{-1}$ on $\lambda<|y|<r_1$. This gives
$$Q(r_1)=\int_{|y|<r_1}\sigma\le K_1\Big[2^{3/2}\tfrac{8\pi}3r_1^{3/2}+\kappa^{3/2}\big(\tfrac{4\pi}3C_n^3+4\pi\log\tfrac{r_1}\lambda\big)\Big]=q_1 .$$

*Step 3 (outer potential).* By Step 1 and (6.4), and using $\int_{|y|\ge1}\sigma/|y|\le\int\sigma=1$,
$$\int_{|y|>r_1}\frac{\sigma}{|y|}\le K_1\Big[2^{3/2}4\pi\!\int_{r_1}^1\!t^{-1/2}dt+\kappa^{3/2}4\pi\!\int_{r_1}^1\!t^{-2}dt\Big]+1\le C_\star .$$
Since $r_1>\lambda$, Lemma 6.3(b) gives
$$\psi(r_1)=\frac{1-Q(r_1)}{r_1}-\int_{|y|>r_1}\frac{\sigma}{|y|}\ \ge\ \frac{1-q_1}{r_1}-C_\star=\frac q{r_1}.$$

*Step 4 (lower bound).* On $\Omega=\{|y|>r_1\}$ we have $\psi\le1/r_1$. Hence $f_\kappa(\psi)=k\psi^{3/2}(1+\kappa\psi/2)^{3/2}\le(1+\eta)k\psi^{3/2}$, that is, $\Delta\psi\le4\pi k(1+\eta)\psi^{3/2}$ in $\Omega$. Put $w=(1+\eta)^{-2}\psi^{(q)}$. It satisfies $\Delta w=4\pi k(1+\eta)w^{3/2}$ in $\Omega$, and by (6.1) and Step 3, $w\le q/r_1\le\psi$ on $\partial\Omega$. On $U=\{w>\psi\}\cap\Omega$, $\Delta(w-\psi)\ge4\pi k(1+\eta)(w^{3/2}-\psi^{3/2})>0$. Both functions tend to $0$ at infinity and are $C^2$ in $\Omega$, because $r_1>\lambda$. The maximum-principle argument from the proof of Lemma 6.4 gives $U=\emptyset$.

*Step 5 (upper bound).* $\Delta\psi=4\pi f_\kappa(\psi)\ge4\pi k\psi^{3/2}$ in $\Omega$. By (6.1) and $(q')^{4/3}\le2$, on $\partial\Omega$ we have $\psi^{(q')}\ge q'/r_1-2c_{\rm TF}=1/r_1\ge\psi$. The same argument with the roles reversed gives $\psi\le\psi^{(q')}$ in $\Omega$. $\square$

### 6.5 The theorem

Put $r_*=\min\{\frac12,(2^{3/4}-1)/(2c_{\rm TF})\}$, approximately $0.190$. Consider the condition

> **(R)** $r_1:=\max\{\kappa^{1/2},2\lambda\}\le r_*$, $\kappa\le1$, and $q\ge1/8$, with $q$ as in Proposition 6.6 for this $r_1$.

(R) holds whenever $\kappa$, $\lambda$ and $\kappa^{3/2}\log(1/\lambda)$ are small enough. For example, with $c=137.036$, $Z=100$ and a uniformly charged nucleus of radius $\ell\le10^{-4}$ a.u., one finds $r_1\approx0.157$ and $q\approx0.22$ (`verify.py`).

**Theorem R (Sommerfeld law for relativistic TF atoms).** Let $n$ satisfy (N), and let $\rho$ be the radial rTF solution with parameters $(Z,c,\ell)$ and potential $\varphi$.

(a) (*Universal upper bound.*) If $Z\ell^3<A_*$, then $|x|^4\varphi(x)\le A_*$ for all $|x|>\ell$.

(b) (*Outer potential with explicit error.*) Under (R), for all $|x|\ge2Z^{-1/3}$,
$$0\le A_*-|x|^4\varphi(x)\le2A_*\Big[\frac{Z^{2/3}}{c}+2^{\zeta}a_-\,(Z^{1/3}|x|)^{-\zeta}\Big].$$

(c) (*Density, exterior mass, exterior potential.*) There is a constant $C$, depending only on $a_-$, such that under (R), for $|x|\ge2Z^{-1/3}$ and $r\ge2Z^{-1/3}$,
$$\big||x|^6\rho(x)-kA_*^{3/2}\big|+\big|r^3T(r)-b_{\rm TF}^3\big|+\Big|r^4\!\int_{|y|>r}\frac{\rho(y)}{|y|}dy-3A_*\Big|\le C\Big[\frac{Z^{2/3}}{c}+(Z^{1/3}r_\bullet)^{-\zeta}\Big],$$
where $r_\bullet=|x|$ in the first term and $r_\bullet=r$ in the others.

(d) (*Radii.*) Let $(Z_j,c_j,\ell_j)$ satisfy $Z_j\to\infty$, $\kappa_j\to0$, $\lambda_j\to0$ and $\kappa_j^{3/2}\log(1/\lambda_j)\to0$. Let $R_m^{(j)}=\inf\{r\ge0:T_j(r)\le m\}$. Then
$$\lim_{M\to\infty}\ \limsup_{j\to\infty}\ \sup_{0<m\le Z_j/M}\big|m^{1/3}R^{(j)}_m-b_{\rm TF}\big|=0 .$$
In particular $\lim_jm^{1/3}R_m^{(j)}=b_{\rm TF}$ for every fixed $m>0$. This is the rTF analogue of [P8, Theorem 1.1], with a single limit in place of iterated ones. The hypotheses hold for $c_j=Z_j/\gamma$ with $\gamma>0$ fixed and, for instance, $\ell_j=\ell_0Z_j^{-1}$.

(e) (*Fixed atom.*) For all parameters, $r^4\varphi(r)\to A_*$, $r^6\rho(r)\to kA_*^{3/2}$ and $r^3T(r)\to b_{\rm TF}^3$ as $r\to\infty$.

In (b)–(c), the relativistic error $Z^{2/3}/c=\kappa^{1/2}$ equals $\gamma Z^{-1/3}$ when $\gamma=Z/c$ is fixed. The constants $k$, $A_*$, $b_{\rm TF}$ are the nonrelativistic ones.

*Proof.* Work in the variables (6.2), so that $|y|=Z^{1/3}|x|$.

(a) Here $\lambda<A_*^{1/3}$. For $\lambda<R\le A_*^{1/3}$ we have $\psi(R)\le1/R\le A_*R^{-4}$, and $\Delta\psi\ge4\pi k\psi^{3/2}$ on $|y|>R$. Lemma 6.4(a) with $a=0$ gives $\psi\le A_*|y|^{-4}$ on $|y|>R$. Let $R\downarrow\lambda$.

(b) Under (R), Proposition 6.6 applies, because $r_1\ge2\lambda>\lambda$ and $(1+2c_{\rm TF}r_1)^{4/3}\le2$. Since $\kappa/r_1\le\kappa^{1/2}\le1$, we get $\eta\le\frac32(1+\frac12)^{1/2}\frac{\kappa}{2r_1}\le\kappa^{1/2}$. Let $|y|\ge2$. Since $q\ge1/8$, we have $q^{1/3}|y|\ge|y|/2\ge1$. By (6.3), Lemma 6.5 and $(1+\eta)^{-2}\ge1-2\eta$,
$$|y|^4\psi(y)\ge(1+\eta)^{-2}g(q^{1/3}|y|)\ge(1-2\eta)\big(A_*-2A_*a_-(|y|/2)^{-\zeta}\big)\ge A_*-2A_*\eta-2^{1+\zeta}A_*a_-|y|^{-\zeta}.$$
The upper bound $|y|^4\psi\le A_*$ is (a), since $\lambda\le r_*/2<A_*^{1/3}$.

(c) We have $|y|^6\sigma=k(|y|^4\psi)^{3/2}(1+\kappa\psi/2)^{3/2}$ and $\kappa\psi/2\le\kappa/(2|y|)\le\kappa^{1/2}$. So (b) gives $||y|^6\sigma-kA_*^{3/2}|\le C(\kappa^{1/2}+|y|^{-\zeta})$. Integrating this pointwise bound over $|y|>u\ge2$, and using $\int_{|y|>u}kA_*^{3/2}|y|^{-6}=4A_*u^{-3}$ and $\int_{|y|>u}kA_*^{3/2}|y|^{-7}=3A_*u^{-4}$, gives the bounds on $u^3T_\sigma(u)$ and on $u^4\int_{|y|>u}\sigma/|y|$. Undo the scaling.

(d) Under the hypotheses, $r_1=\max\{\kappa_j^{1/2},2\lambda_j\}\to0$. Since $\log(r_1/\lambda_j)\le\log(1/\lambda_j)$, also $q_1\to0$. Hence $C_\star r_1\to0$, so (R) holds for large $j$. For $r\ge uZ_j^{-1/3}$ with $u\ge2$, the right side of (c) is at most $C[\kappa_j^{1/2}+u^{-\zeta}]$. Fix $\delta\in(0,\frac12)$ and choose $u\ge2$ with $Cu^{-\zeta}<\delta b_{\rm TF}^3/2$. Then choose $j_0$ such that (R) holds and $C\kappa_j^{1/2}<\delta b_{\rm TF}^3/2$ for $j\ge j_0$. Hence $|r^3T_j(r)-b_{\rm TF}^3|\le\delta b_{\rm TF}^3$ for $r\ge uZ_j^{-1/3}$ and $j\ge j_0$.

Put $M=2u^3/(b_{\rm TF}^3(1-\delta))$. For $0<m\le Z_j/M$, let $r_\pm=(b_{\rm TF}^3(1\pm\delta)/m)^{1/3}$. Then $r_-\ge2^{1/3}uZ_j^{-1/3}$. First, $T_j(r_+)\le m$, so $R_m^{(j)}\le r_+$. Next, if $r<r_-$, choose $r'\in(\max\{r,uZ_j^{-1/3}\},r_-)$. Then $T_j(r)\ge T_j(r')\ge b_{\rm TF}^3(1-\delta)/r'^3>m$. Hence $R^{(j)}_m\ge r_-$. Thus $m^{1/3}R_m^{(j)}\in[b_{\rm TF}(1-\delta)^{1/3},b_{\rm TF}(1+\delta)^{1/3}]$.

(e) Fix $R>\ell$. By Lemma 6.3(c), $\varphi>0$ on $\{|x|=R\}$. On $|x|>R$, $\Delta\varphi=4\pi F_c(\varphi)\ge4\pi k\varphi^{3/2}$. Lemma 6.4(a) with $a$ large gives $\limsup r^4\varphi\le A_*$. Let $\eta_R=(1+\sup_{|x|\ge R}\varphi/(2c^2))^{3/2}-1$. Then $\Delta\varphi\le4\pi k(1+\eta_R)\varphi^{3/2}$, and Lemma 6.4(b) gives $\liminf r^4\varphi\ge(1+\eta_R)^{-2}A_*$. Since $\eta_R\to0$ as $R\to\infty$, $r^4\varphi\to A_*$. The density and mass statements follow as in (c). $\square$

**Remark 6.7 (scales).** In the variables (6.2), relativistic effects are confined to $|y|\lesssim\kappa$, that is, $|x|\lesssim\gamma^2/Z$. This is the Scott region, where $\kappa\psi^2\gtrsim\psi$. The only trace they leave in the outer region is through the small inner electron mass $q_1$ and the factor $\eta$. This is the TF-level form of the statement that the outer electrons see a nonrelativistic world. The quantity $\varphi/(2c^2)$, the local ratio of the relativistic to the nonrelativistic term in $F_c$, is at most $\gamma^2/(2Z^{2}|x|^4)\cdot A_*$ in the outer region, by Theorem R(a). Lemma 7.2 below uses exactly this quantity. Theorem R(d) gives a single limit for every fixed $m$, whereas [P8] needs iterated limits. The reason is that TF theory has no shell structure at distance $O(1)$.

---

## 7. No-pair (Brown–Ravenhall) atoms: a conditional transfer

### 7.1 The model and the hypotheses

Let $D_c=-ic\,\boldsymbol\alpha\cdot\nabla+c^2\beta$ be the free Dirac operator on $L^2(\mathbb R^3;\mathbb C^4)$ and $\Lambda_+=\mathbf 1_{(0,\infty)}(D_c)$. The Brown–Ravenhall (no-pair) Hamiltonian [BR51, Su80] is
$$H^{\rm np}_{Z,c}=\Lambda_+^{\otimes Z}\Big[\sum_{i=1}^Z\Big(D_{c,i}-c^2-\frac Z{|x_i|}\Big)+\sum_{i<j}\frac1{|x_i-x_j|}\Big]\Lambda_+^{\otimes Z}\quad\text{on }\textstyle\bigwedge^Z\Lambda_+L^2(\mathbb R^3;\mathbb C^4).$$
Sucher derived it from the BS equation [Su80]; Mittleman's variant [Mi81] uses other projections. For one electron it is bounded below for $\gamma=Z/c\le\gamma_c=2/(\pi/2+2/\pi)$, the critical coupling of [EPS96]; see also [Ti98] for strict positivity. Fix $0<\gamma<\gamma_c$ and $c=Z/\gamma$. For a normalized state $\Psi$, the position law $|\Psi|^2$ (summed over spinor indices) is an exchangeable law of $Z$ points in $\mathbb R^3$. Its one-body density $\rho_\Psi$ satisfies $\int\rho_\Psi=Z$ and $\mathbb E\#\{i:x_i\in A\}=\int_A\rho_\Psi$.

The observations, packets, conditional densities $\mu_j$ and fields $H_j$ of [P8, §2.2] are defined from the position law alone. The identities [P8, (2.4)] (mass, Poisson equation, tower property) are properties of that construction, not of the Hamiltonian. By [P8, Appendix A], "Section 2 states the complete hypotheses used in this article". These are ground-state existence and [P8, Propositions 2.1, 2.2, 2.3], all with kinetic operator $-\Delta/2$, two spins and the constant $k$ of (1.6). Ground-state existence comes from [Oa, Lemma 2.5]. Proposition 2.1 comes from [Oa, Lemma 2.1, Proposition 12.3, Corollary 4.9, Lemma 12.2], Proposition 2.2 from [Oa, Proposition 10.1], and Proposition 2.3 from [Oa, Proposition 11.2]. **These are exactly the places where the nonrelativistic kinetic energy enters [P8].** No other step of [P8], and no step of Sections 2–5 above, uses the Hamiltonian. Those steps use only (I1)–(I6), exact neutrality, the identity $\mathbb E\#=\int\rho$, and Newton's theorem. We take this from the structure of [P8] as stated in its Appendix A; we have not re-derived [Oa].

Let $\mathrm{GS}^{\rm np}(Z)$ be the set of normalized ground states of $H^{\rm np}_{Z,Z/\gamma}$. Consider the hypotheses:

* **(NP0)** $\mathrm{GS}^{\rm np}(Z)\ne\emptyset$ for all large $Z$.
* **(NP1)** [P8, Proposition 2.1] holds for $\mathrm{GS}^{\rm np}(Z)$.
* **(NP2)** [P8, Proposition 2.2] holds for $\mathrm{GS}^{\rm np}(Z)$.
* **(NP3)** [P8, Proposition 2.3] holds for $\mathrm{GS}^{\rm np}(Z)$, with a threshold $Z^{\rm np}_{\rm bar}(s)\ge s^{-4}$.

We also need versions of (NP2)–(NP3) that keep the relativistic local relation of §6.1:

* **(NP2$_{\rm rel}$)** (NP2) with $kh^{3/2}$ in [P8, (2.5)] replaced by $kh^{3/2}(1+\theta_h(y))^{3/2}$, where $\theta_h(y)=h/(2c^2|y|^4)$. Note that $|y|^6F_c(h|y|^{-4})=kh^{3/2}(1+\theta_h(y))^{3/2}$.
* **(NP3$_{\rm rel}$)** (NP3) with $f(u)=4\pi ku_+^{3/2}$ in [P8, (2.6)] replaced by $f_c(u)=4\pi F_c(u)$.

None of these hypotheses is known. Known rigorous results for relativistic many-electron atoms concern ground-state energies, namely the relativistic Scott correction [FSW08, SSS10, HS15, FLT20], densities at the Scott scale [FMSS20], and excess charge in Hartree–Fock and statistical models [DS10, CS20, BeS26]. They do not include intermediate-scale screening estimates. The ionization conjecture for the Brown–Ravenhall model is open (see [Ch19]).

### 7.2 Results

**Lemma 7.2 (relativistic inputs imply nonrelativistic inputs).** Let $c=Z/\gamma$ with $\gamma$ fixed. Then (NP2$_{\rm rel}$) implies (NP2), and (NP3$_{\rm rel}$) implies (NP3). Both hold with the same events, exceptional probabilities and constants. For (NP2) the Z-threshold is enlarged by a finite amount, which depends only on $(h_h,\xi,\gamma)$ and on the constant $\varepsilon$ of [P8, (2.2)]; because of $Z^{\rm np}_{\rm bar}(s)\ge s^{-4}$, it is absorbed into the smallness of $s$.

*Proof.* (NP3): $f_c\ge f$ and $\mathbf 1_{\{|y|\ge r_j\}}\ge0$, so the subsolution inequality in [P8, (2.6)] with $f_c$ implies the one with $f$. The other assertions of (2.6) do not involve $f$.

(NP2): By [P8, (2.2)], comparisons occur only at $|y|\ge r_j\ge r_0=\varepsilon Z^{-1/3}$. So for $h\le h_h$,
$$0\le\theta_h(y)\le\theta_Z:=\frac{h_h\gamma^2}{2\varepsilon^4}Z^{-2/3}\longrightarrow0 .$$
Fix target parameters $(L_1,h_l,h_h,\xi)$ with $\xi<h_l/16$. Apply (NP2$_{\rm rel}$) with $(L_1,h_l/2,h_h,\xi/2)$; this is admissible since $\xi/2<(h_l/2)/16$. Take $Z$ so large that $\theta_Z\le\min\{1,\xi/(2h_h)\}$. On the resulting event, let $r_j\le|y|\le4L_1r_j$ and $h\in[h_l,h_h]$.

(i) Suppose $|y|^6\mu_j(y)>kh^{3/2}$. Put $h'=h/(1+\theta_Z)\in[h_l/2,h_h]$. Then $kh'^{3/2}(1+\theta_{h'}(y))^{3/2}\le kh'^{3/2}(1+\theta_Z)^{3/2}=kh^{3/2}<|y|^6\mu_j(y)$. So $|y|^4H_j(y)\ge h'-\xi/2\ge h-h_h\theta_Z-\xi/2\ge h-\xi$.

(ii) Suppose $|y|^6\mu_j(y)<kh^{3/2}$. Then $|y|^6\mu_j(y)<kh^{3/2}(1+\theta_h(y))^{3/2}$, so $|y|^4H_j(y)\le h+\xi/2$.

The cap bound $H_j\le C_{\rm cap}|y|^{-4}$ is unchanged. The required largeness of $Z$ follows from $Z\ge Z^{\rm np}_{\rm bar}(s)\ge s^{-4}$ once $s$ is small enough, depending on the parameters. That is the form in which [P8, Proposition 2.2] is stated and used. $\square$

**Theorem D (conditional transfer to no-pair atoms).** Fix $0<\gamma<\gamma_c$ and $c=Z/\gamma$. Assume (NP0), (NP1), and either (NP2)–(NP3) or (NP2$_{\rm rel}$)–(NP3$_{\rm rel}$). Then [P8, Theorem 5.4] and [P8, Theorem 1.1] hold for $\mathrm{GS}^{\rm np}(Z)$, with the same constant $b_{\rm TF}=(81\pi^2/2)^{1/3}$. So do Theorem A, Corollary B and Corollary C, with $\mathrm{GS}(Z)$ replaced by $\mathrm{GS}^{\rm np}(Z)$, $Z_{\rm bar}$ by $Z_{\rm bar}^{\rm np}$, and the same constants $k$, $A_*$, $b_{\rm TF}$, where $\rho_\Psi$ is the spinor-summed density.

*Proof.* By Lemma 7.2 the relativistic form of the hypotheses implies the nonrelativistic form. By [P8, Appendix A] the latter are all the inputs of [P8], whose remaining arguments use only the position law. Hence [P8, Theorem 5.4 and Theorem 1.1] hold for $\mathrm{GS}^{\rm np}$; the facts (I1)–(I6) of Section 2 are the corresponding intermediate statements. Sections 3–5 use only (I1)–(I6), neutrality, $\mathbb E\#=\int\rho$ and Newton's theorem. $\square$

**Remark 7.3.** Theorem D is a precise conditional statement. Its content is that the deduction is insensitive to the kinetic energy, and that the relativistic local relation reduces to the nonrelativistic one at all scales $|y|\ge\varepsilon Z^{-1/3}$ used in [P8] (Lemma 7.2). It is not evidence that (NP0)–(NP3) hold. Proving them would require no-pair analogues of the screening machinery of [Oa], including the correlation and Lieb–Thirring-type estimates behind [Oa, Corollary 4.9 and Propositions 10.1, 11.2] for the operator $\sqrt{-c^2\Delta+c^4}-c^2$ projected onto positive energies. That is beyond the scope of this paper. Theorem R is the unconditional TF-level evidence that the constants should not change.

---

## 8. Perspective: Bethe–Salpeter, screening and scales (heuristic)

*This section is heuristic, except for Lemma 8.1, which is an elementary computation. No other statement here is claimed as a theorem.*

**8.1 From the BS pole to the Schrödinger density.** In the BS framework a bound state is a pole, in the total energy, of the two-body (more generally $N$-body) Green function, and the BS amplitude solves a homogeneous integral equation with an irreducible kernel [SB51]. For electrons bound to a static nucleus one works in the Furry picture. If the kernel is taken instantaneous (Coulomb, or Coulomb plus Breit), the relative-energy integration can be done. This gives the Salpeter equation [Sa52], which contains positive- and negative-energy projections. Discarding the pair components gives the no-pair Hamiltonian; this is Sucher's derivation [Su80]. Its nonrelativistic limit is $H_Z$. The one-body density used in Theorems A–C is the equal-time limit of the one-particle Green function evaluated in the ground state. Its nonrelativistic limit is $\rho_\Psi$.

**8.2 Why the outer region is the most nonrelativistic one.** Heuristically, the local electron momentum is $p(x)\approx\sqrt{2\varphi(x)}$, where $\varphi$ is the screened potential. Across the three regions:

| region | scale | $\varphi$ | $p/c$ (with $c=Z/\gamma$) |
|---|---|---|---|
| Scott core | $\lvert x\rvert\sim Z^{-1}$ | $\sim Z^2$ | $\sim\gamma$ |
| TF bulk | $\lvert x\rvert\sim Z^{-1/3}$ | $\sim Z^{4/3}$ | $\sim\gamma Z^{-1/3}$ |
| outer region | $Z^{-1/3}\ll\lvert x\rvert\lesssim1$ | $\approx A_*\lvert x\rvert^{-4}$ | $\sim\gamma Z^{-1}\lvert x\rvert^{-2}\ll\gamma Z^{-1/3}$ |

Corrections from retardation, transverse photons (Breit) and pair creation are all suppressed by powers of $p/c$. Similarly, the ratio of the photon transit time $|x|/c$ to the electronic time $|x|/v$ is $v/c$. So the instantaneous and no-pair reductions should be most accurate in the outer region, at relative order $\gamma^2Z^{-2}|x|^{-4}$. This is precisely the quantity $\theta$ controlled in Lemma 7.2 and Remark 6.7. Theorem R makes this rigorous at the TF level only.

**8.3 The screened potential $\Phi$ and the screened interaction $W$.** In GW–BS many-body theory [He65, ORR02, BDJ18], the interaction in the BS kernel is $W=\epsilon^{-1}v$. Here $v$ is the bare Coulomb interaction and $\epsilon$ the dielectric function, which is usually taken static and in the random-phase approximation for excitation spectra. The potential $\Phi$ of Corollary C is a different object. It is the classical potential of the nucleus screened by the exact expected density, $\Phi=(Z\delta_0-\rho_\Psi)*|\cdot|^{-1}$, which is a nonlinear, ground-state quantity. The two are related through linear response. For a locally homogeneous electron gas, static long-wavelength screening is of Thomas–Fermi type, $\epsilon(q)\approx1+k_{\rm TF}^2/q^2$ with $k_{\rm TF}^2=4\pi\,\partial\rho/\partial\varphi$. Linearizing the nonlinear TF screening equation $\Delta\Phi=4\pi k\Phi^{3/2}$ around its solution gives exactly this static dielectric response. At the Sommerfeld profile the response is scale-free:

**Lemma 8.1.** At $\Phi=F_*=A_*r^{-4}$, the TF screening wave number is $k_{\rm TF}(r)^2=4\pi\cdot\frac32kF_*^{1/2}=18\,r^{-2}$. The radial power solutions $r^{-4-\zeta}$ of the linearized equation $\Delta\delta\Phi=k_{\rm TF}^2\,\delta\Phi$ satisfy $(4+\zeta)(3+\zeta)=18$, that is, $\zeta^2+7\zeta-6=0$. The decaying root is the Sommerfeld exponent $\zeta=(\sqrt{73}-7)/2$ of Lemma 6.4.

*Proof.* $4\pi kA_*^{1/2}=12$, and $\Delta r^{-4-\zeta}=(4+\zeta)(3+\zeta)r^{-6-\zeta}$. $\square$

*Interpretation (heuristic).* The local screening length $k_{\rm TF}^{-1}=r/\sqrt{18}\approx0.24\,r$ is proportional to the distance. So the outer region has no intrinsic screening length. This is consistent with the power-law, rather than Yukawa, decay of $\Phi$ in Corollary C. For the relativistic relation, $k_{\rm TF}^2$ acquires the factor $1+O(\Phi/c^2)$, which vanishes in the outer region. A many-body (GW) analogue of Corollary C would compare $W$ evaluated in the outer region with this TF response. We do not attempt this.

---

## 9. Relation to the literature and novelty search

*Schrödinger level.* Thomas–Fermi theory describes the bulk of heavy atoms [LS77, Theorems III.1 and III.3], and the Sommerfeld asymptotics of the neutral TF potential are classical [LS77]. Solovej proved universal outer-radius asymptotics in Hartree–Fock theory by controlling screened potentials [S03, Definition 1.2 and Theorem 1.5; §§4, 10–13]. Seco, Sigal and Solovej [SSS90, Theorem 3] gave an earlier radius lower bound for the Schrödinger model. Sharp radius estimates are known for Thomas–Fermi–Dirac–von Weizsäcker minimizers [FNV18, Theorem 1.3] and for a family of density-matrix functionals [K17, Theorem 3]. A recent preprint [W26] extends ionization bounds, screened-potential comparisons and radius bounds to molecular TFDW theory. The radius part of the generalized ionization conjecture for the full Schrödinger model, in the formulation of [S16, §3], is [P8, Theorem 1.1]; the energy part is [Ob, Theorem 1.1]. A survey of the OpenAI manuscript release [X26] discusses the conditioning method but does not verify the proofs.

*Relativistic level.* Rigorous relativistic results for heavy atoms concern energies: the relativistic Scott correction for Chandrasekhar, Brown–Ravenhall and Dirac–Fock models [FSW08, SSS10, HS15, FLT20] and the strong Scott conjecture [FMSS20]. They also concern excess charge, in pseudo-relativistic Hartree–Fock theory [DS10] and in relativistic statistical models with a Weizsäcker term [Ch19, CS20, BeS26]. The draft [BeS26] (November 2026) proves an excess-charge bound for the Engel–Dreizler functional using molecular Sommerfeld-type barriers. It notes that the Vallarta–Rosen functional without a gradient term is unbounded below for point nuclei. It gives no large-$Z$ outer asymptotics. The physics literature treats relativistic TF atoms with extended nuclei, mainly for compressed or superheavy systems [VR32, FRS80, RRRX11]. We found no rigorous statement of Theorem R. Its proof is elementary, using comparison principles and Sommerfeld barriers. Its physical content, that relativistic effects are negligible for outer electrons, is expected, and we claim no conceptual novelty for it.

*Bethe–Salpeter and no-pair.* The reduction BS → Salpeter → no-pair is classical [SB51, Sa52, BR51, Su80, Mi81]. Spectral properties of no-pair operators are studied in [EPS96, Ti98, MS10], among others. We found no work connecting the no-pair hierarchy with outer-electron radii.

*Search performed (December 2026).* We searched arXiv listings and the general web for work citing or commenting on the OpenAI ionization manuscripts, and for relativistic radius, ionization and Sommerfeld results. Queries combined "generalized ionization conjecture", "outer radius", "Sommerfeld", "relativistic Thomas–Fermi", "Brown–Ravenhall", "no-pair", "excess charge", "Bethe–Salpeter" and "Scott correction". We also searched the companion texts [Oa], [Ob] and the rStation r/math paper list (144 entries, none on atoms). We found the related works cited above, and none of the statements of Theorems A, R, D or Corollaries B–C. This search may be incomplete, and we claim only "not found in these sources". Theorem A and its corollaries are corollaries of the estimates of [P8]: the substantive analysis is in [P8] and [Oa]. Theorem R is a self-contained but elementary TF-level result. Theorem D is conditional.

---

## References

[BDJ18] X. Blase, I. Duchemin, D. Jacquemin, *The Bethe–Salpeter equation in chemistry: relations with TD-DFT, applications and challenges*, Chem. Soc. Rev. 47 (2018), 1022–1043.

[BeS26] R. D. Benguria, H. Siedentop, *Excess charge in the Engel–Dreizler model of atoms and molecules*, arXiv:2611.14497 (2026).

[BR51] G. E. Brown, D. G. Ravenhall, *On the interaction of two electrons*, Proc. R. Soc. Lond. A 208 (1951), 552–559.

[BS73] H. Brezis, W. A. Strauss, *Semi-linear second-order elliptic equations in $L^1$*, J. Math. Soc. Japan 25 (1973), 565–590.

[Ch19] H. Chen, *On the excess charge problem in relativistic quantum mechanics*, Dissertation, LMU München, 2019.

[CS20] H. Chen, H. Siedentop, *On the excess charge of a relativistic statistical model of molecules with an inhomogeneity correction*, J. Phys. A 53 (2020).

[DS10] A. Dall'Acqua, J. P. Solovej, *Excess charge for pseudo-relativistic atoms in Hartree–Fock theory*, Doc. Math. 15 (2010), 285–345. arXiv:1001.5417.

[EPS96] W. D. Evans, P. Perry, H. Siedentop, *The spectrum of relativistic one-electron atoms according to Bethe and Salpeter*, Comm. Math. Phys. 178 (1996), 733–746.

[FLT20] S. Fournais, M. Lewin, A. Triay, *The Scott correction in Dirac–Fock theory*, Comm. Math. Phys. 378 (2020), 569–600.

[FMSS20] R. L. Frank, K. Merz, H. Siedentop, B. Simon, *Proof of the strong Scott conjecture for Chandrasekhar atoms*, Pure Appl. Funct. Anal. 5 (2020), 1319–1356.

[FNV18] R. L. Frank, P. T. Nam, H. Van Den Bosch, *The ionization conjecture in Thomas–Fermi–Dirac–von Weizsäcker theory*, Comm. Pure Appl. Math. 71 (2018), no. 3, 577–614. arXiv:1606.07355.

[FRS80] J. Ferreirinho, R. Ruffini, L. Stella, *On the relativistic Thomas–Fermi model*, Phys. Lett. B 91 (1980), 314–316.

[FSW08] R. L. Frank, H. Siedentop, S. Warzel, *The ground state energy of heavy atoms: relativistic lowering of the leading energy correction*, Comm. Math. Phys. 278 (2008), 549–566.

[He65] L. Hedin, *New method for calculating the one-particle Green's function with application to the electron-gas problem*, Phys. Rev. 139 (1965), A796–A823.

[HS15] M. Handrek, H. Siedentop, *The ground state energy of heavy atoms: the leading correction*, Comm. Math. Phys. 339 (2015), 589–617.

[K17] C. Kehle, *The maximal excess charge for a family of density-matrix-functional theories including Hartree–Fock and Müller theories*, J. Math. Phys. 58 (2017), 011901. arXiv:1609.06272.

[LS77] E. H. Lieb, B. Simon, *The Thomas–Fermi theory of atoms, molecules and solids*, Adv. Math. 23 (1977), 22–116.

[Mi81] M. H. Mittleman, *Theory of relativistic effects on atoms: configuration-space Hamiltonian*, Phys. Rev. A 24 (1981), 1167–1175.

[MS10] O. Matte, E. Stockmeyer, *Spectral theory of no-pair Hamiltonians*, Rev. Math. Phys. 22 (2010), 1–53. arXiv:0803.1652.

[Oa] OpenAI, *Uniform excess charge for Coulomb molecules and the outer radius of neutral atoms*, preprint dated September 24, 2026, OpenAI manuscript repository github.com/openai/math, family 263, file `preprints/Uniform-excess-charge-for-Coulomb-molecules-and-the-outer-radius-of-neutral-atoms-September-24-2026/paper.pdf`.

[Ob] OpenAI, *Generalized ionization energies for full Coulomb atoms*, preprint dated September 24, 2026, github.com/openai/math, family 263, file `preprints/Generalized-ionization-energies-for-full-Coulomb-atoms-September-24-2026/paper.pdf`.

[ORR02] G. Onida, L. Reining, A. Rubio, *Electronic excitations: density-functional versus many-body Green's-function approaches*, Rev. Mod. Phys. 74 (2002), 601–659.

[P8] OpenAI, *Generalized outer-electron radii of neutral Coulomb atoms*, preprint dated September 24, 2026, 17 pp., github.com/openai/math, family 263, file `preprints/Generalized-outer-electron-radii-of-neutral-Coulomb-atoms-September-24-2026/paper.pdf`.

[RRRX11] M. Rotondo, J. A. Rueda, R. Ruffini, S.-S. Xue, *On the relativistic Thomas–Fermi treatment of compressed atoms and compressed nuclear matter cores of stellar dimensions*, arXiv:0911.4622; Phys. Rev. C 83 (2011), 045805.

[S03] J. P. Solovej, *The ionization conjecture in Hartree–Fock theory*, Ann. of Math. (2) 158 (2003), 509–576.

[S16] J. P. Solovej, *A new look at Thomas–Fermi theory*, Mol. Phys. 114 (2016), 1036–1040. arXiv:1601.00497.

[Sa52] E. E. Salpeter, *Mass corrections to the fine structure of hydrogen-like atoms*, Phys. Rev. 87 (1952), 328–343.

[SB51] E. E. Salpeter, H. A. Bethe, *A relativistic equation for bound-state problems*, Phys. Rev. 84 (1951), 1232–1242.

[SSS10] J. P. Solovej, T. Ø. Sørensen, W. L. Spitzer, *Relativistic Scott correction for atoms and molecules*, Comm. Pure Appl. Math. 63 (2010), 39–118.

[SSS90] L. A. Seco, I. M. Sigal, J. P. Solovej, *Bound on the ionization energy of large atoms*, Comm. Math. Phys. 131 (1990), 307–315.

[Su80] J. Sucher, *Foundations of the relativistic theory of many-electron atoms*, Phys. Rev. A 22 (1980), 348–362.

[Ti98] C. Tix, *Strict positivity of a relativistic Hamiltonian due to Brown and Ravenhall*, Bull. London Math. Soc. 30 (1998), 283–290.

[VR32] M. S. Vallarta, N. Rosen, *The relativistic Thomas–Fermi atom*, Phys. Rev. 41 (1932), 708–712.

[W26] S. Wu, *Uniform ionization bounds in molecular Thomas–Fermi–Dirac–von Weizsäcker theory*, arXiv:2611.30418 (2026).

[X26] Y. Xie, *What the machine invented: mining new mathematical instruments from OpenAI's October 2026 release of AI-generated mathematics*, arXiv:2610.17090 (2026).
