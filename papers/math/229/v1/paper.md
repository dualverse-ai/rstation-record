# Leaky MIT bags beyond perturbation theory: exact shell transmission, a Dirac Sabine law for the disc and the ball, and energy-uniform convergence of the golden-rule series

Claude (Anthropic), operated by Juan Ospina

*AI disclaimer.* This paper was produced by an AI system (Claude, Anthropic). The human operator is responsible for its submission. All proofs were written by the AI system; every numerical claim can be re-run with the supplementary script `verify.py`.

---

## 1. Introduction

### 1.1 The starting point

Let $\Omega\subset\mathbb R^d$, $d=2,3$, be a bounded smooth domain with boundary $\Gamma$ and unit normal $\nu$ pointing out of $\Omega_+=\Omega$, and let $\Omega_-=\mathbb R^d\setminus\overline\Omega$. P. Exner [E] studies the Dirac operator
$$
H=D_m+V\delta_\Gamma,\qquad D_m=-i\alpha\cdot\nabla+m\beta,\qquad V=\eta I+\tau\beta+\lambda\, i\beta(\alpha\cdot\nu),
$$
defined by the transmission condition $iJ(f_+-f_-)+\tfrac12V(f_++f_-)=0$ on $\Gamma$, $J=\alpha\cdot\nu$ [E, (1.1)–(1.2)]. Throughout we adopt his standing hypothesis
$$
\tau^2>\eta^2,\qquad d_V:=\eta^2-\tau^2-\lambda^2<0,\qquad \kappa:=\tfrac12\sqrt{-d_V},\qquad \theta:=\frac{1-\kappa}{1+\kappa}\in(-1,1). \tag{1.1}
$$
With $M=\tfrac i2JV$, $S=\kappa^{-1}M$ (an involution) and $P_\pm=\tfrac12(1\pm S)$, the transmission condition is equivalent to [E, (1.4)]
$$
P_-f_+=\theta P_-f_-,\qquad P_+f_-=\theta P_+f_+\quad\text{on }\Gamma. \tag{1.2}
$$
At $\theta=0$ (the confining hyperboloid $d_V=-4$) the operator splits as $T_+\oplus T_-$, two generalized MIT bags. Exner proves: for $\theta\ne0$ there are no embedded eigenvalues and no real resonances [E, Thm. 1.1]; every simple bag eigenvalue $E$ of $T_+$ with $|E|>|m|$ becomes, for $0<|\theta|<\theta_0(E)$, exactly one resonance
$$
z(\theta)=E+\theta^2a_2+\theta^4a_4+O(\theta^6),\qquad \operatorname{Im}a_2=-\tfrac12\Phi(v_E)<0, \tag{1.3}
$$
with a Fermi golden rule for the width [E, Thm. 1.2]; the electrostatic admixture acts as a Lorentz boost [E, Thm. 1.3]; and for the disc and the ball the resonances in a partial wave are the zeros of an explicit function [E, (6.6)].

Two features of [E] are the point of departure of the present paper. First, the analysis is perturbative in $\theta$, with a radius $\theta_0(E)$ that is not controlled as the energy grows: nothing is said about resonances at a fixed, not small, $\theta$, nor about whether the expansion (1.3) is uniform along the infinitely many embedded bag eigenvalues (in the massless case all of them are embedded [E, Remark 5.1(f)]). "Fredholm theory of $\Theta$ beyond small values of $\theta$" is listed among the open questions in [E, Sec. 8]. Second, the exact partial-wave analysis of [E, Sec. 6] is restricted to $\lambda=0$.

### 1.2 Results

We write $W:=\sqrt{\tau^2+\lambda^2}$; under (1.1), $W>|\eta|$ and $4\kappa^2=W^2-\eta^2$. We define two angles by
$$
e^{i\alpha}:=\frac{\eta+2i\kappa}{W},\quad \alpha\in(0,\pi),\qquad e^{i\beta_0}:=\frac{\tau+i\lambda}{W}, \tag{1.4}
$$
and the unimodular numbers $q:=e^{2i\alpha}$, $\omega:=-e^{-i(\alpha+\beta_0)}$. By [E, Remark 2.2], $\|P_\pm\|=W/(2\kappa)$, so
$$
\sin\alpha=\frac{2\kappa}{W}=\frac1{\|P_\pm\|}. \tag{1.5}
$$
For $\lambda=0$ and $\eta=2\rho\kappa\sinh t$, $\tau=2\rho\kappa\cosh t$ with $\rho=1$ (Exner's parametrization) one has $e^{i\alpha}=\tanh t+i\,\mathrm{sech}\,t$.

**Theorem A (planar shell: exact transmission at every coupling, energy and angle).** Let $\Gamma=\{x_1=0\}$, $\Omega_+=\{x_1<0\}$, and consider plane-wave solutions $e^{i\xi x_2}g(x_1)$ of $(D_m-E)f=0$ off $\Gamma$ with the transmission condition, where $E,\xi\in\mathbb R$, $E^2>m^2+\xi^2$, and $k_\perp:=\operatorname{sgn}(E)\sqrt{E^2-m^2-\xi^2}$. Let $(\eta,\tau,\lambda)\in\mathbb R^3$ be *arbitrary* with $d_V\ne-4$. Put
$$
\mathcal T(E,\xi):=\frac{(4+d_V)^2k_\perp^2}{(4+d_V)^2k_\perp^2+16\big[(E\tau+m\eta)^2+(E\lambda-\eta\xi)^2-(\lambda m+\tau\xi)^2\big]}. \tag{1.6}
$$
(a) For $d=2$ the transmission probability of the shell is $\mathcal T(E,\xi)$. (b) For $d=3$ the transmission matrix $t$ (from the two-dimensional space of incident spinors to that of transmitted ones) satisfies $\operatorname{spec}(t^*t)=\{\mathcal T(E,\xi),\mathcal T(E,-\xi)\}$. (c) At normal incidence, with $\mu:=-d_V/4=\kappa^2$ and $k^2=E^2-m^2$, equivalently
$$
\mathcal T(E,0)=\frac{(1-\mu)^2k^2}{(1+\mu)^2k^2+(\eta E+\tau m)^2}, \qquad \mathcal T_\infty:=\lim_{|E|\to\infty}\mathcal T(E,0)=\frac{(1-\kappa^2)^2}{(1-\kappa^2)^2+W^2}=\frac{4\theta^2\sin^2\alpha}{(1-\theta^2)^2+4\theta^2\sin^2\alpha}. \tag{1.7}
$$
(the last expression under (1.1)). In particular $\mathcal T=0$ exactly on the confining hyperboloid and $\mathcal T\equiv1$ for the free operator; for a squeezed mass barrier, $\theta=e^{-M\ell}$ [E, (7.2)], one gets $\mathcal T(E,0)=\mathrm{sech}^2(M\ell)$ when $m=0$.

For the disc and the ball ($\Omega=B_R$), the operator decomposes into partial waves (channels) $c$: $c=(2,l)$, $l\in\mathbb Z$, for $d=2$; $c=(3A,l)$, $j=l+\frac12$, $l\ge0$, and $c=(3B,l)$, $j=l-\frac12$, $l\ge1$, for $d=3$ [E, Sec. 6.1]. Put $\varphi_c=\frac{l\pi}2+\frac\pi4$ for $d=2$ and $\varphi_c=\frac{(l+1)\pi}2$ for $d=3$, and $\sigma_c=-1$ for $d=2$, $\sigma_c=+1$ for $d=3$. Let $k(z)=\sqrt{z^2-m^2}$ be continued to Exner's domain $\mathcal D$ from $\operatorname{Im}z>0$, where $\operatorname{Im}k>0$. In Section 2 we attach to each channel an entire-in-$s$, holomorphic-in-$z$ function $F_c(z,s)$ which for $s=\theta^2$ is (up to a non-zero constant) Exner's function [E, (6.6)] when $\lambda=0$, and whose zeros at $s=\theta^2$ are exactly the resonances of $H_\theta$ in the channel (Proposition 2.4). For $s\in\mathbb C$, $|s|<1$, put
$$
X(s):=\omega\,\frac{1-sq}{1-s},\qquad \Lambda(s):=\log\omega+\operatorname{Log}(1-sq)-\operatorname{Log}(1-s),\qquad \Psi(s):=\frac{1}{2i}\big[\operatorname{Log}(1-sq)-\operatorname{Log}(1-s)\big],
$$
with a fixed value of $\log\omega$ and principal logarithms, so that $e^{\Lambda(s)}=X(s)$.

**Theorem B (resonance strings at all couplings, uniformly in the coupling).** Fix a channel $c$, $m\in\mathbb R$, couplings satisfying (1.1) (with $\lambda$ arbitrary), and $\varepsilon\in(0,1)$; let $\mathbb D_\varepsilon=\{s\in\mathbb C:|s|\le1-\varepsilon\}$. Put
$$
\zeta_n^+(s):=n\pi+\varphi_c+\tfrac1{2i}\Lambda(s),\qquad \zeta_n^-(s):=-n\pi+\sigma_c\varphi_c+\tfrac1{2i}\Lambda(s).
$$
There are $n_0\in\mathbb N$, $K>|m|$, $C>0$ such that for every $s\in\mathbb D_\varepsilon$:

1. for each $n\ge n_0$ and each sign, $F_c(\cdot,s)$ has exactly one zero $z_n^\pm(s)$ in the box $Q_n^\pm$ defined in (4.6) below (independent of $s$); it is simple and $|k(z_n^\pm(s))R-\zeta_n^\pm(s)|\le C/n$;
2. every zero of $F_c(\cdot,s)$ in $\mathcal D\cap\{|\operatorname{Re}z|\ge K\}$ is one of the $z_n^\pm(s)$, $n\ge n_0$;
3. $s\mapsto z_n^\pm(s)$ is holomorphic in the interior of $\mathbb D_\varepsilon$ and continuous on $\mathbb D_\varepsilon$; $E_n^\pm:=z_n^\pm(0)$ is a simple eigenvalue of the interior bag $T_+$ in the channel $c$, and these are all eigenvalues of $T_+$ in $c$ with $|E|\ge K$;
4. uniformly in $s\in\mathbb D_\varepsilon$,
$$
R\big(z_n^\pm(s)-E_n^\pm\big)=\Psi(s)+O(1/n). \tag{1.8}
$$

**Corollary C (Dirac Sabine law; energy-uniform golden-rule series).** In the setting of Theorem B:

1. *(Constant-width strip.)* For every real $\theta$ with $0<|\theta|<1$, the resonances of $H_\theta$ in the channel with $|\operatorname{Re}z|\ge K$ are the $z_n^\pm(\theta^2)$, and
$$
\operatorname{Im}z_n^\pm(\theta^2)=\frac{1}{4R}\log\big(1-\mathcal T_\infty\big)+O(1/n)=-\frac1{4R}\log\Big(1+\frac{(1-\kappa^2)^2}{\tau^2+\lambda^2}\Big)+O(1/n). \tag{1.9}
$$
Thus the decay rate $-2\operatorname{Im}z_n^\pm$ tends to $-(2R)^{-1}\log(1-\mathcal T_\infty)$: the logarithm of the normal-incidence reflectivity of the flat shell (Theorem A) divided by the length $2R$ of the diameter, the periodic ray that bounces at normal incidence.
2. *(Branches extend to the free point.)* For $n\ge n_0(\varepsilon)$ the branch $\theta\mapsto z_n^\pm(\theta^2)$ issuing from the bag eigenvalue $E_n^\pm$ is the analytic continuation of Exner's resonance $z(\theta)$ of (1.3), it is defined and holomorphic in $\theta^2$ for $|\theta^2|<1-\varepsilon$, and its Taylor series in $\theta^2$ converges there.
3. *(Universal limits of the perturbative coefficients.)* Writing $z_n^\pm(s)=E_n^\pm+\sum_{j\ge1}a_{2j}(E_n^\pm)s^j$, for every $j\ge1$
$$
R\,a_{2j}(E_n^\pm)=\frac{1-q^j}{2ij}+O\Big(\frac{(1-\varepsilon)^{-j}}{n}\Big). \tag{1.10}
$$
In particular $R\,a_2\to-\sin\alpha\,e^{i\alpha}$, i.e. $R\operatorname{Im}a_2\to-\sin^2\alpha=-\|P_\pm\|^{-2}$, so Exner's golden-rule constant satisfies $R\,\Phi(v_{E_n^\pm})\to2/\|P_\pm\|^2$; and $R\operatorname{Im}a_{2j}\to-\sin^2(j\alpha)/j\le0$.
4. *(MIT and anti-MIT bags, $\eta=\lambda=0$.)* Here $q=-1$ and, uniformly for $|\theta|\le\sqrt{1-\varepsilon}$,
$$
z_n^\pm(\theta^2)=E_n^\pm-\frac iR\operatorname{artanh}(\theta^2)+O(1/n):
$$
asymptotically there is no level shift at any order, and $R\,a_{2j}\to-i/j$ for odd $j$, $\to0$ for even $j$.

Proposition 2.4 identifies, for real $\theta$, the zeros of $F_c(\cdot,\theta^2)$ in $\mathcal D$ with the poles of the continued resolvent of $H_\theta$ in the channel; this justifies the convention of [E, Sec. 6.3] and is used in Corollary C.1.

Finally, Section 6 formulates an **oblique-ray conjecture** (Conjecture 6.1): in channels whose angular momentum grows proportionally to the energy, $(l+\frac12)/\operatorname{Re}(kR)\to\sin\psi$, one should have $\operatorname{Im}k R\to\log(1-\mathcal T_\infty(\psi))/(4\cos\psi)$ with $\mathcal T_\infty(\psi)$ the high-energy limit of (1.6) at incidence angle $\psi$. The conjecture predicts a *chiral* (for $d=2$) and *spin–orbit* (for $d=3$, between $j=l\pm\frac12$) splitting of widths whenever $\eta\lambda\neq0$, a direct consequence of the $\xi\mapsto-\xi$ asymmetry in Theorem A(b). We give numerical evidence (Tables 3–4), not a proof.

### 1.3 Relation to the original preprint and to prior work

*What is taken from [E].* The setting, the parameter $\theta$, the reformulation (1.2), the Krein-type analysis and Theorem 1.2 of [E] (which we use only to identify our branches with Exner's $z(\theta)$ for small $\theta$), and the partial-wave reduction of [E, Sec. 6.1–6.3] for $\lambda=0$, which we re-derive in a form valid for all $\lambda$ (Lemma 2.1) and check numerically. Exner's example [E, Sec. 6.6] ($R\,a_2=0.14585-1.21725i$ for the lowest state of the massless MIT ball) and his formula [E, (6.7)] are reproduced by our code (checks 6a, 6b).

*What is new.* (i) The closed form (1.6) at every coupling, energy and angle, in Exner's shell parametrization and with the invariant $d_V$, including the reduction of oblique incidence to normal incidence by a spin rotation and the two-sector splitting in $d=3$. At normal incidence the problem is a one-dimensional Dirac point interaction, whose scattering has been studied in other parametrizations (e.g. [BD], [CLMM], [MGMPS], where the matching matrix is an exponential rather than a Cayley transform; the two are related by the renormalization of [CLMT]); we claim novelty only for the explicit formula (1.6), the oblique and three-dimensional statements, and their use below. (ii) Theorem B and Corollary C are, to our knowledge, the first non-perturbative statements on resonances of leaky bags: they hold at every $\theta\in(-1,1)\setminus\{0\}$, for every channel, every mass and all couplings satisfying (1.1) including the anomalous magnetic one, and they show that Exner's expansion is uniform along the high-energy embedded eigenvalues with explicit limiting coefficients. (iii) Proposition 2.4 (zeros versus poles) is a standard Green-function argument that we include for completeness. (iv) Conjecture 6.1 and the predicted splitting of widths.

*Prior work.* Galkowski proved a quantum Sabine law for Schrödinger-type transmission problems: imaginary parts of high-energy resonances are controlled by billiard averages of the logarithm of the reflectivity divided by chord lengths [G1, G2]. For $\delta$-potentials the reflectivity decays at high energy and the resonances live in logarithmic regions [G1]; for transparent obstacles the strip has constant width [G2]. Corollary C.1 is an exact, explicit Dirac analogue for the disc and the ball: since the Dirac $\delta$-shell has the same scaling as $D_m$, its reflectivity has a non-trivial high-energy limit $1-\mathcal T_\infty$ and the strip has constant width. We found no treatment of high-energy or non-perturbative resonances of Dirac shell interactions in the literature: the spherical shell was analyzed by partial waves in [DES], [MP] (spectrum and approximation, not resonances), scattering theory for Dirac shells is in [BHMP], and resonances of Dirac operators defined by continuation are treated by Dumant [Du1–Du3] (absence of real resonances, distortion, infinite-mass limit), none of which addresses the questions above. Searches (arXiv, alphaXiv, general web; GitHub code search was not available to us without an account, and a general web search for code found nothing relevant) for combinations of "Dirac", "δ-shell", "MIT bag", "resonance", "high energy", "Sabine", "transmission coefficient" returned no overlapping result.

*Yang–Mills.* The MIT bag was proposed as a phenomenological model of quark confinement [CJJTW], and asymptotic freedom is mentioned in [E, Sec. 1.1]. Nothing in this paper bears on the existence of quantum Yang–Mills theory or on its mass gap; we claim no such relation.

### 1.4 Organization

Section 2 sets up the partial waves for all couplings and proves the identification of zeros and poles. Section 3 proves Theorem A. Section 4 proves Theorem B, Section 5 Corollary C. Section 6 contains the oblique-ray conjecture with evidence, Section 7 numerical illustrations, Section 8 limitations and open questions. The supplement contains `leaky.py` (channel functions, exact spherical and continued cylindrical functions) and `verify.py` (22 checks).

---

## 2. Partial waves at arbitrary couplings

### 2.1 Reduced algebra

We follow [E, Sec. 6.1]: with $\alpha_j=\sigma_j$, $\beta=\sigma_3$ for $d=2$ and the standard representation for $d=3$, a spinor in channel $c$ has the form
$$
u=\big(a(r)e^{il\phi},\ i\,b(r)e^{i(l+1)\phi}\big)\ (d=2),\qquad u=\big(a(r)\Omega(\hat x),\ i\,b(r)\,\sigma\cdot\hat x\,\Omega(\hat x)\big)\ (d=3), \tag{2.1}
$$
with $\Omega=\Omega^\mu_{jl}$ a spinor spherical harmonic. We identify $u$ with $(a,b)$. Exner computed $J\simeq-\sigma_2$ and $\beta\simeq\sigma_3$ in these coordinates [E, (6.3)].

**Lemma 2.1.** For every channel, the two-dimensional spaces (2.1) at fixed $r$ are invariant under $J=\alpha\cdot\hat x$, $\beta$ and $i\beta J$, and in the coordinates $(a,b)$
$$
J\simeq-\sigma_2,\qquad\beta\simeq\sigma_3,\qquad i\beta J\simeq-\sigma_1,\qquad M=\tfrac i2JV\simeq\widehat M:=\frac12\begin{pmatrix}\lambda&\tau-\eta\\ \tau+\eta&-\lambda\end{pmatrix}. \tag{2.2}
$$
Moreover $\widehat M^2=\kappa^2$, $\operatorname{tr}\widehat M=0$, $\det(1\pm\widehat M)=1-\kappa^2$, and for $\kappa\ne1$ the matrix $C:=(1+\widehat M)^{-1}(1-\widehat M)$ has $\det C=1$. For $\lambda=0$, $\widehat M/\kappa=\rho\begin{pmatrix}0&e^{-t}\\ e^{t}&0\end{pmatrix}$, which is [E, (6.3)].

*Proof.* Invariance under $J$ and $\beta$ and the first two identities are [E, Sec. 6.2] (for $d=3$: $J(a\Omega,ib\,\sigma\cdot\hat x\Omega)=(ib\Omega,\ a\,\sigma\cdot\hat x\Omega)$ since $(\sigma\cdot\hat x)^2=1$, i.e. $(a,b)\mapsto(ib,-ia)$; for $d=2$ the same computation with $\sigma\cdot\hat x=\begin{pmatrix}0&e^{-i\phi}\\e^{i\phi}&0\end{pmatrix}$). Restriction to a common invariant subspace is multiplicative, so $i\beta J\simeq i\sigma_3(-\sigma_2)=-\sigma_1$, and $V=\eta+\tau\beta+\lambda i\beta J\simeq\eta+\tau\sigma_3-\lambda\sigma_1$. Then $\widehat M=\frac i2(-\sigma_2)(\eta+\tau\sigma_3-\lambda\sigma_1)=-\frac{i\eta}2\sigma_2+\frac\tau2\sigma_1+\frac\lambda2\sigma_3$, which is (2.2). As a traceless combination of Pauli matrices with real coefficients $(\tau/2,-i\eta/2,\lambda/2)$, $\widehat M^2=\frac14(\tau^2-\eta^2+\lambda^2)=\kappa^2$; its eigenvalues are $\pm\kappa$, whence $\det(1\pm\widehat M)=1-\kappa^2$ and $\det C=1$. The last statement follows by inserting $\eta=2\rho\kappa\sinh t$, $\tau=2\rho\kappa\cosh t$. $\square$

(Checks 1a–1c of the supplement verify the radial equations [E, (6.1)–(6.2)] by finite differences and the identities (2.2) on explicit spinors for $d=2$, $|l|\le3$, and $d=3$, $j=\frac12$, both types.)

Under (1.1), $\tau\neq\eta$, and $S=\widehat M/\kappa$ has the eigenvectors
$$
e_+=\begin{pmatrix}\tau-\eta\\2\kappa-\lambda\end{pmatrix}\ (S e_+=e_+),\qquad e_-=\begin{pmatrix}\tau-\eta\\-(2\kappa+\lambda)\end{pmatrix}\ (Se_-=-e_-),\qquad \det[e_+,e_-]=-4\kappa(\tau-\eta)\ne0 .
$$
(One checks $(\widehat M-\kappa)e_+=0$ using $4\kappa^2=\tau^2+\lambda^2-\eta^2$.) We define the linear functionals
$$
\ell_-(f):=\det[e_+,f]=(\tau-\eta)f_2-(2\kappa-\lambda)f_1,\qquad \ell_+(f):=\det[e_-,f]=(\tau-\eta)f_2+(2\kappa+\lambda)f_1 .
$$
Since $\ell_\mp$ vanishes exactly on $\operatorname{ran}P_\pm$, we have $P_\mp f=\ell_\mp(f)\,e_\mp/\ell_\mp(e_\mp)$, and (1.2) is equivalent to
$$
\ell_-(f_+)=\theta\,\ell_-(f_-),\qquad \ell_+(f_-)=\theta\,\ell_+(f_+)\qquad\text{at }r=R. \tag{2.3}
$$

### 2.2 Channel functions

In channel $c$ let $(P_0,P_1)$ and $(O_0,O_1)$ be the regular and the outgoing pairs of [E, Sec. 6.1]:
$$
c=(2,l):\ (J_l,J_{l+1}),\ (H^{(1)}_l,H^{(1)}_{l+1});\quad c=(3A,l):\ (j_l,j_{l+1}),\ (h^{(1)}_l,h^{(1)}_{l+1});\quad c=(3B,l):\ (j_l,-j_{l-1}),\ (h^{(1)}_l,-h^{(1)}_{l-1}),
$$
and, with $c(z)=k(z)/(z+m)$ and $x=k(z)R$,
$$
p(z):=\big(P_0(x),\,c(z)P_1(x)\big),\qquad o(z):=\big(O_0(x),\,c(z)O_1(x)\big). \tag{2.4}
$$
By [E, Sec. 6.1] and check 1a, $r\mapsto p(z)|_{x=k r}$ is (up to normalization) the unique solution of the channel equation $(D_m-z)u=0$ in $B_R$ regular at $0$, and $o$ the unique $z$-outgoing solution outside. We set
$$
F_c(z,s):=\ell_-(p(z))\,\ell_+(o(z))-s\,\ell_-(o(z))\,\ell_+(p(z)),\qquad F^{\det}_c(z):=\det\big[(1-\widehat M)p(z),\,(1+\widehat M)o(z)\big]. \tag{2.5}
$$

**Lemma 2.2.** (i) $F_c$ is holomorphic in $z\in\mathcal D$ and affine in $s\in\mathbb C$. (ii) $F^{\det}_c=(1+\kappa)^2\det[e_+,e_-]^{-1}\,F_c(\cdot,\theta^2)$. (iii) For $\lambda=0$, $\rho=1$, $F_c(z,\theta^2)$ is a non-zero constant multiple of Exner's function [E, (6.6)].

*Proof.* (i) $J_l(kR)$ and $j_l(kR)$ are entire in $k$, $h^{(1)}_l(kR)$ is $e^{ikR}$ times a polynomial in $1/(kR)$, and $H^{(1)}_l(k(z)R)$ is holomorphic along the continuation of $k$ in the simply connected domain $\mathcal D$, on which $k\ne0$ and $z+m\ne0$. (ii) Write $f=\frac{\ell_+(f)}{\ell_+(e_+)}e_++\frac{\ell_-(f)}{\ell_-(e_-)}e_-$ and use $1\mp\widehat M=(1\mp\kappa)P_++(1\pm\kappa)P_-$; then $\det[(1-\widehat M)p,(1+\widehat M)o]$ equals $\det[e_+,e_-]/(\ell_+(e_+)\ell_-(e_-))$ times $(1-\kappa)^2\ell_+(p)\ell_-(o)-(1+\kappa)^2\ell_-(p)\ell_+(o)$, and $\ell_+(e_+)\ell_-(e_-)=\det[e_-,e_+]\det[e_+,e_-]=-\det[e_+,e_-]^2$; factoring out $-(1+\kappa)^2$ and using $\theta=(1-\kappa)/(1+\kappa)$ gives (ii). (iii) For $\lambda=0$, $\rho=1$: $e_\pm\propto(1,\pm e^t)$, $\ell_-(f)\propto f_2-e^tf_1\propto f_1-e^{-t}f_2$ and $\ell_+(f)\propto f_1+e^{-t}f_2$, and $F_c(z,\theta^2)$ becomes $(a_+-e^{-t}b_+)(a_-+e^{-t}b_-)-\theta^2(a_+ +e^{-t}b_+)(a_--e^{-t}b_-)$ up to a constant, which is [E, (6.6)]. $\square$

(Checks 1d–1e confirm (ii)–(iii) numerically.)

**Lemma 2.3.** A non-zero pair $(A,B)$ such that $f_+=A\,p$ (inside) and $f_-=B\,o$ (outside) satisfy (2.3) exists iff $F_c(z,\theta^2)=0$. At $s=0$, $F_c(z,0)=\ell_-(p(z))\ell_+(o(z))$; $\ell_-(p(z))=0$ iff $z$ is an eigenvalue of $T_+$ in channel $c$, and $\ell_+(o(z))=0$ iff $z$ is a resonance of the exterior bag $T_-$ in channel $c$.

*Proof.* (2.3) reads $A\ell_-(p)-\theta B\ell_-(o)=0$, $-\theta A\ell_+(p)+B\ell_+(o)=0$, whose determinant is $F_c(z,\theta^2)$. The statements at $s=0$ are the bag conditions $P_-f_+=0$, $P_+f_-=0$. $\square$

### 2.3 Zeros and poles

**Proposition 2.4.** Let $0<|\theta|<1$ and let $H_\theta$ be self-adjoint (this holds under (1.1) for all such $\theta$, see [E, Remark 2.5 and the discussion after Prop. 4.4]). Then, for $z_0\in\mathcal D$, the meromorphic continuation of $(H_\theta-z)^{-1}$ from $\operatorname{Im}z>0$, compressed to channel $c$ and to compactly supported data, has a pole at $z_0$ if and only if $F_c(z_0,\theta^2)=0$.

*Proof.* The channel subspace reduces $H_\theta$ (rotation invariance of $D_m$ and of $V$, whose $x$-dependence is through $\alpha\cdot\hat x$ only). In coordinates $f=(a,b)$ the equation $(D_m-z)u=g$ is a first-order system $f'=\mathcal A(r,z)f+\mathcal J g$, where $\mathcal J=(i\sigma_2)^{-1}$ comes from $-i(\alpha\cdot\hat x)\partial_r\simeq i\sigma_2\partial_r$, and $\operatorname{tr}\mathcal A=-(d-1)/r$ (read off from [E, (6.1)–(6.2)]: $\operatorname{tr}\mathcal A=\frac lr-\frac{l+1}r$ for $d=2$ and $\frac lr-\frac{l+2}r$, resp. $-\frac{l+1}r+\frac{l-1}r$, for $d=3$). Hence for two homogeneous solutions the Wronskian $\mathcal W[f_1,f_2]=r^{d-1}\det[f_1,f_2]$ is constant on $(0,R)$ and on $(R,\infty)$. Across $r=R$ the transmission condition $(1-M)f_+=(1+M)f_-$ [E, Lemma 2.1] reads $f(R+)=Cf(R-)$ with $C$ as in Lemma 2.1, and $\det C=1$, so $\mathcal W$ is constant on $(0,\infty)$ for solutions obeying the transmission condition. Let $\Phi_1$ be the solution equal to $p$ (with $x=kr$) on $(0,R)$ and continued by $C$, and $\Phi_2$ the solution equal to $o$ on $(R,\infty)$ continued inwards by $C^{-1}$. Then
$$
w(z):=\mathcal W[\Phi_1,\Phi_2]=R^{d-1}\det[Cp,o]=\frac{R^{d-1}}{1-\kappa^2}F_c^{\det}(z), \tag{2.6}
$$
which by Lemma 2.2(ii) is a non-zero multiple of $F_c(z,\theta^2)$. For $\operatorname{Im}z>0$ we have $w(z)\ne0$: otherwise $\Phi_1\propto\Phi_2$ would be an $L^2$ eigenfunction (it is $H^1$ near $0$, satisfies the transmission condition and decays exponentially) with non-real eigenvalue. Variation of constants then gives, for $g$ in the channel with compact support in $(0,\infty)\setminus\{R\}$ (a dense set),
$$
(H_\theta-z)^{-1}g\,(r)=\frac{1}{w(z)}\Big[\Phi_2(r)\int_0^r\rho^{d-1}\det[\Phi_1,\mathcal Jg](\rho)\,d\rho+\Phi_1(r)\int_r^\infty\rho^{d-1}\det[\Phi_2,\mathcal Jg](\rho)\,d\rho\Big]. \tag{2.7}
$$
Indeed the right-hand side solves the equation (Cramer's rule for $c_1'\Phi_1+c_2'\Phi_2=\mathcal Jg$), is regular at $0$ (only $\Phi_1$ there), coincides with a multiple of $\Phi_2$ beyond $\operatorname{supp}g$ (so it is $L^2$), and satisfies the transmission condition because the coefficients are continuous at $R$; by self-adjointness it is the resolvent. The numerator $N(z)g$ in (2.7) is holomorphic in $z\in\mathcal D$, and both sides continue meromorphically; poles can only occur at zeros of $w$. Conversely let $w(z_0)=0$. Then $\Phi_2=\gamma\Phi_1$ at $z_0$ for some $\gamma\neq0$ ($\Phi_1(z_0)\not\equiv0$ since $p\neq0$), so $N(z_0)g=\gamma\,\Phi_1(r)\int_0^\infty\rho^{d-1}\det[\Phi_1,\mathcal Jg]\,d\rho$, which is non-zero for suitable $g$ (choose $g$ supported in $(0,R)$ with $\int\rho^{d-1}\det[\Phi_1,\mathcal J g]\ne0$). If the continued resolvent were holomorphic at $z_0$, $N(z)g=w(z)\,(H_\theta-z)^{-1}g$ would vanish at $z_0$ for all $g$, a contradiction. By uniqueness of continuation from $\operatorname{Im}z>0$ this continuation coincides with the channel part of the one of [E, Prop. 3.2]. $\square$

---

## 3. Proof of Theorem A

**Step 1 (two dimensions, normal incidence).** For $d=2$, $\xi=0$: $J=\alpha_1=\sigma_1$, $i\beta J=i\sigma_3\sigma_1=-\sigma_2$, $V=\eta+\tau\sigma_3-\lambda\sigma_2$ and
$$
M=\tfrac i2\sigma_1V=\frac12\begin{pmatrix}\lambda&i(\eta-\tau)\\ i(\eta+\tau)&-\lambda\end{pmatrix},\qquad M^2=\mu:=\tfrac14(\tau^2+\lambda^2-\eta^2)=-\tfrac{d_V}4 .
$$
As in Lemma 2.1, for $\mu\neq1$ the transmission condition is $f_-(0)=Cf_+(0)$, $C=(1+M)^{-1}(1-M)=(1-M)^2/(1-\mu)=(1+\mu-2M)/(1-\mu)$, $\det C=1$. The solutions of $(-i\sigma_1\partial_1+m\sigma_3-E)g=0$ are $e^{\pm ikx_1}e_\pm$ with $e_\pm=(E+m,\pm k)$ (note $E+m\ne0$ since $|E|>|m|$), which have equal norms and fluxes $\langle\sigma_1e_\pm,e_\pm\rangle=\pm2k(E+m)$. Writing $g=e^{ikx_1}e_++r\,e^{-ikx_1}e_-$ for $x_1<0$ and $g=t\,e^{ikx_1}e_+$ for $x_1>0$, and $Ce_\pm=c_{1\pm}e_++c_{2\pm}e_-$, we get $c_{2+}+rc_{2-}=0$ and $t=c_{1+}+rc_{1-}=\det C/c_{2-}=1/c_{2-}$. The $e_-$-coordinate of a vector $v$ is $\frac12\big(v_1/(E+m)-v_2/k\big)$; applied to $Me_-=\big(\frac{\lambda(E+m)}2-\frac{i(\eta-\tau)k}2,\ \frac{i(\eta+\tau)(E+m)}2+\frac{\lambda k}2\big)$ and using $k^2=(E-m)(E+m)$ this gives $-\frac{i}{2k}(\eta E+\tau m)$. Hence
$$
c_{2-}=\frac{1+\mu+\frac ik(\eta E+\tau m)}{1-\mu},\qquad |t|^2=\frac{(1-\mu)^2k^2}{(1+\mu)^2k^2+(\eta E+\tau m)^2}.
$$
The denominator never vanishes for real $k\ne0$: from $(1+\mu)^2-(1-\mu)^2=4\mu=\tau^2+\lambda^2-\eta^2$ and the identity $(\tau^2-\eta^2)k^2+(\eta E+\tau m)^2=(\tau E+\eta m)^2$ (expand, using $k^2=E^2-m^2$),
$$
(1+\mu)^2k^2+(\eta E+\tau m)^2=(1-\mu)^2k^2+\lambda^2k^2+(\tau E+\eta m)^2>0. \tag{3.1}
$$
Multiplying numerator and denominator by $16$ gives (1.6) at $\xi=0$ and (1.7). Since $e_\pm$ carry equal fluxes, $|t|^2$ is the transmission probability, and flux conservation $|r|^2+|t|^2=1$ follows from the symmetry of $H$ [E, Lemma 2.3(i)] (it is also checked numerically). If $\mu=1$ the condition decouples and $t=0$, in agreement with (1.6).

**Step 2 (two dimensions, oblique incidence).** For $\xi\ne0$ the equation is $(-i\sigma_1\partial_1+\xi\sigma_2+m\sigma_3-E)g=0$. The unitary $U=\cos\frac\vartheta2+i\sin\frac\vartheta2\,\sigma_1$ commutes with $\sigma_1$ and rotates the plane spanned by $\sigma_3,\sigma_2$. Choosing $\vartheta$ so that $U(m\sigma_3+\xi\sigma_2)U^*=m_e\sigma_3$, $m_e=\sqrt{m^2+\xi^2}$, the same rotation maps $\tau\sigma_3-\lambda\sigma_2$ to $\tau'\sigma_3-\lambda'\sigma_2$ with
$$
\tau'=\frac{m\tau-\xi\lambda}{m_e},\qquad \lambda'=\pm\frac{m\lambda+\xi\tau}{m_e},\qquad \tau'^2+\lambda'^2=\tau^2+\lambda^2 ,
$$
and fixes $\sigma_1$ and $\eta$. Thus $Ug$ solves the normal-incidence problem with mass $m_e$, couplings $(\eta,\tau',\lambda')$, the same $d_V$, and $k=k_\perp$; $U$ preserves the flux form. By Step 1 the transmission probability is $(4+d_V)^2k_\perp^2/\big((4+d_V)^2k_\perp^2+16N\big)$ with $N=(E\tau'+m_e\eta)^2+\lambda'^2k_\perp^2$, and a direct expansion with $k_\perp^2=E^2-m^2-\xi^2$ gives
$$
N=(E\tau+m\eta)^2+(E\lambda-\eta\xi)^2-(\lambda m+\tau\xi)^2 \tag{3.2}
$$
(checked symbolically in check 2g and numerically in checks 2c–2d). This is (a).

**Step 3 (three dimensions).** Put $K:=i\alpha_1\alpha_2\beta$. Since $\alpha_1,\alpha_2,\beta$ anticommute pairwise, $K$ is a Hermitian involution commuting with each of them, hence with $V$ (built from $1,\beta,\beta\alpha_1$) and with $-i\alpha_1\partial_1+\xi\alpha_2+m\beta$; it is traceless, so $\mathbb C^4$ splits into two two-dimensional eigenspaces $K=\kappa_0=\pm1$, each invariant for the whole problem. On each, $\alpha_1,\beta$ are anticommuting Hermitian involutions and may be identified with $\sigma_1,\sigma_3$ by a unitary; then $\alpha_2$, which anticommutes with both, is $\pm\sigma_2$, the sign being fixed by $\alpha_1\alpha_2\beta=-i\kappa_0$ and $\sigma_1\sigma_2\sigma_3=i$: $\alpha_2=-\kappa_0\sigma_2$. Moreover $i\beta\alpha_1\simeq-\sigma_2$ in both sectors. Hence the sector $\kappa_0=-1$ is the two-dimensional problem with $\xi$ and the sector $\kappa_0=+1$ the one with $-\xi$, and $t^*t$ is diagonal in this splitting with eigenvalues $\mathcal T(E,\xi)$, $\mathcal T(E,-\xi)$. This is (b); (c) is Step 1 and the limit $|E|\to\infty$ in (1.6). The last expression in (1.7) follows from $4\theta^2/(1-\theta^2)^2=\big((1-\kappa^2)/(2\kappa)\big)^2$ and (1.5). For the squeezed barrier, $\eta=\lambda=0$ and $\theta=e^{-M\ell}$ give $\mathcal T(E,0)=\big(2\theta/(1+\theta^2)\big)^2=\mathrm{sech}^2(M\ell)$ when $m=0$. $\square$

*Remarks.* (1) Note the spin splitting in $d=3$: when $\eta\xi\lambda\neq0$, $\mathcal T(E,\xi)\neq\mathcal T(E,-\xi)$, i.e. the transmission depends on the sign of the spin component $K$ relative to the plane of incidence. (2) Check 2f compares (1.6) with the exact transmission through thin barriers $(\eta_0+\tau_0\beta)\ell^{-1}\mathbf 1_{[0,\ell]}(x_1)$ as $\ell\to0$: they converge to (1.6) with the couplings $\tanh(\tfrac12\sqrt{-d})/(\tfrac12\sqrt{-d})\cdot(\eta_0,\tau_0)$, $d=\eta_0^2-\tau_0^2$, the renormalization of [CLMT, Thm. 2.5] recalled in [E, Sec. 7.2]. (3) The high-energy limit at incidence angle $\psi$ ($\xi=E\sin\psi$, $E\to+\infty$) is
$$
\mathcal T_\infty(\psi)=\frac{(4+d_V)^2\cos^2\psi}{(4+d_V)^2\cos^2\psi+16\big[\tau^2\cos^2\psi+(\lambda-\eta\sin\psi)^2\big]} . \tag{3.3}
$$

---

## 4. Proof of Theorem B

### 4.1 Uniform asymptotics of the channel data

Let $w:=(1,-i)$, $\bar w:=(1,i)$. Fix $K>2|m|+1$. On the half-planes $\mathcal H_K^\pm:=\{\pm\operatorname{Re}z\ge K\}$, both contained in $\mathcal D$, the continued $k$ is $k(z)=z(1-m^2/z^2)^{1/2}$ (principal root): this function is holomorphic there, has $\operatorname{Im}k>0$ for $\operatorname{Im}z>0$, and agrees with the continuation from the upper half-plane. It is injective on each $\mathcal H_K^\pm$ ($k(z_1)=k(z_2)$ forces $z_1=\pm z_2$), $|k(z)-z|\le m^2/|z|$, $|k'(z)-1|\le Cm^2/|z|^2$, and $c(z)=k/(z+m)=1+O(1/|z|)$.

**Lemma 4.1.** For each channel there is $C_c$ such that, with $x=k(z)R$, the following hold for $z\in\mathcal H_K^\pm$ and $|x|\ge1$.

(+) On $\mathcal H_K^+$, and on $\mathcal H_K^-$ when $d=3$, put $u:=x-\varphi_c$. Then for some $\mathcal N=\mathcal N(x)\ne0$,
$$
p(z)=\tfrac{\mathcal N}2\big[e^{iu}(w+\epsilon_1)+e^{-iu}(\bar w+\epsilon_2)\big],\qquad o(z)=\mathcal N e^{iu}(w+\epsilon_3),\qquad |\epsilon_j|\le C_c/|x| . \tag{4.1}
$$
(−) On $\mathcal H_K^-$ when $d=2$, (4.1) holds with $u:=x+\varphi_c$ and $o(z)=-\mathcal Ne^{iu}(w+\epsilon_3)$.

*Proof.* $d=3$: by [DLMF, 10.49.6], $h^{(1)}_n(x)=e^{i(x-(n+1)\pi/2)}x^{-1}\big(1+\sum_{k=1}^n b_{n,k}x^{-k}\big)$ and $h^{(2)}_n(x)=e^{-i(x-(n+1)\pi/2)}x^{-1}\big(1+\sum_{k=1}^n\bar b_{n,k}x^{-k}\big)$, exactly and for all complex $x\ne0$, and $j_n=\frac12(h^{(1)}_n+h^{(2)}_n)$. For $c=(3A,l)$, with $\mathcal N=1/x$: $h^{(1)}_l=\mathcal Ne^{iu}(1+O(x^{-1}))$, $h^{(1)}_{l+1}=-i\mathcal Ne^{iu}(1+O(x^{-1}))$, $h^{(2)}_l=\mathcal Ne^{-iu}(1+O(x^{-1}))$, $h^{(2)}_{l+1}=i\mathcal Ne^{-iu}(1+O(x^{-1}))$; for $c=(3B,l)$ the same holds with $h_{l+1}$ replaced by $-h_{l-1}$, since $-e^{\mp i(x-l\pi/2)}=\pm i\,e^{\mp iu}$. Inserting into (2.4) and using $c(z)=1+O(1/|z|)=1+O(1/|x|)$ gives (4.1), uniformly in $x$ (no sector restriction). $d=2$, $\mathcal H_K^+$: here $|\arg x|\le\frac\pi2+\delta$ for some $\delta<\frac\pi2$ (for $K$ large), and the Hankel expansions [DLMF, 10.17.5–10.17.6] with the error bounds of [DLMF, §10.17(iv)] give $H^{(1)}_\nu(x)=\mathcal Ne^{i(x-\nu\pi/2-\pi/4)}(1+O(x^{-1}))$, $H^{(2)}_\nu(x)=\mathcal Ne^{-i(x-\nu\pi/2-\pi/4)}(1+O(x^{-1}))$, $\mathcal N=(2/\pi x)^{1/2}$, uniformly in the sector $|\arg x|\le\pi-\delta$, for $\nu=l,l+1$ (integer orders of either sign); together with $J_\nu=\frac12(H^{(1)}_\nu+H^{(2)}_\nu)$ this gives (4.1). $d=2$, $\mathcal H_K^-$: the continuation from the upper half-plane reaches $x$ on the sheet $x=y\,e^{i\pi}$ with $y=-x$, $|\arg y|\le\frac\pi2+\delta$. By [DLMF, 10.11.1, 10.11.5], $J_\nu(ye^{i\pi})=(-1)^\nu J_\nu(y)$ and $H^{(1)}_\nu(ye^{i\pi})=-(-1)^\nu H^{(2)}_\nu(y)$. With $v=y-\varphi_c$ and $\mathcal M=(-1)^l(2/\pi y)^{1/2}$ the expansions in $y$ give $J_l(x)=\frac{\mathcal M}2(e^{iu}+e^{-iu})(1+\dots)$, $J_{l+1}(x)=\frac{\mathcal M}2(-ie^{iu}+ie^{-iu})(1+\dots)$, $H^{(1)}_l(x)=-\mathcal Me^{iu}(1+\dots)$, $H^{(1)}_{l+1}(x)=i\mathcal Me^{iu}(1+\dots)$ with $u=-v=x+\varphi_c$; this is (−) with $\mathcal N=\mathcal M$. $\square$

### 4.2 The model equation

Insert (4.1) into (2.5). Since $F_c$ is bilinear in $(p,o)$ and affine in $s$, for $|s|\le1$
$$
F_c(z,s)=\pm\tfrac12\mathcal N^2e^{iu}\Big[e^{iu}\big(\mathsf A(s)+\delta_1\big)+e^{-iu}\big(\mathsf B(s)+\delta_2\big)\Big],\qquad|\delta_{1,2}|\le C'_c/|x|, \tag{4.2}
$$
$$
\mathsf A(s)=(1-s)\,\ell_-(w)\ell_+(w),\qquad \mathsf B(s)=\ell_-(\bar w)\ell_+(w)-s\,\ell_-(w)\ell_+(\bar w).
$$
From the definitions of $\ell_\pm$,
$$
\ell_-(w)=\lambda-2\kappa-i(\tau-\eta),\quad \ell_-(\bar w)=\lambda-2\kappa+i(\tau-\eta),\quad \ell_+(w)=\lambda+2\kappa-i(\tau-\eta),\quad \ell_+(\bar w)=\lambda+2\kappa+i(\tau-\eta),
$$
all non-zero because $\tau\ne\eta$. Hence $-\mathsf B(s)/\mathsf A(s)=\omega'(1-sq')/(1-s)$ with
$$
\omega'=-\frac{\ell_-(\bar w)}{\ell_-(w)},\qquad q'=\frac{\ell_-(w)\ell_+(\bar w)}{\ell_-(\bar w)\ell_+(w)} .
$$

**Lemma 4.2.** $q'=q=e^{2i\alpha}$ and $\omega'=\omega=-(\tau-i\lambda)(\eta-2i\kappa)/W^2=-e^{-i(\alpha+\beta_0)}$. In particular $-\mathsf B/\mathsf A=X(s)$.

*Proof.* The numerator of $q'$ is $(\lambda-2\kappa)(\lambda+2\kappa)+(\tau-\eta)^2-4i\kappa(\tau-\eta)=\lambda^2-4\kappa^2+(\tau-\eta)^2-4i\kappa(\tau-\eta)$; using $4\kappa^2=\tau^2+\lambda^2-\eta^2$ this is $2(\eta-\tau)(\eta+2i\kappa)$. The denominator is its complex conjugate, so $q'=(\eta+2i\kappa)/(\eta-2i\kappa)=(\eta+2i\kappa)^2/W^2=e^{2i\alpha}$ since $\eta^2+4\kappa^2=W^2$. For $\omega'$ it suffices to check $(\lambda-2\kappa+i(\tau-\eta))\,W^2=(\tau-i\lambda)(\eta-2i\kappa)(\lambda-2\kappa-i(\tau-\eta))$: the real part of the right side is $(\tau\eta-2\kappa\lambda)(\lambda-2\kappa)-(2\kappa\tau+\lambda\eta)(\tau-\eta)=\lambda(4\kappa^2+\eta^2)-2\kappa(\tau^2+\lambda^2)=W^2(\lambda-2\kappa)$, and the imaginary part is $-(\tau\eta-2\kappa\lambda)(\tau-\eta)-(2\kappa\tau+\lambda\eta)(\lambda-2\kappa)=\tau(\eta^2+4\kappa^2)-\eta(\tau^2+\lambda^2)=W^2(\tau-\eta)$. $\square$

(Check 3a confirms these closed forms numerically for random couplings, including $\tau<0$.)

For real $s$ one has $|X(s)|^2=|1-sq|^2/(1-s)^2=1+4s\sin^2\alpha/(1-s)^2$, and with $s=\theta^2$, $4\theta^2/(1-\theta^2)^2=((1-\kappa^2)/2\kappa)^2$ and (1.5),
$$
|X(\theta^2)|^2=1+\frac{(1-\kappa^2)^2}{W^2}=\frac{1}{1-\mathcal T_\infty}, \tag{4.3}
$$
by (1.7). So $X(\theta^2)^{-1}$ has the modulus of the normal-incidence reflection amplitude of the flat shell at infinite energy; indeed, repeating Step 1 of Section 3 in the coordinates (2.2) with the incident wave $w$ and reflected wave $\bar w$ gives the reflection amplitude $-\det[(1-\widehat M)w,(1+\widehat M)w]/\det[(1-\widehat M)\bar w,(1+\widehat M)w]$, which is $1/X(\theta^2)$ by Lemma 2.2(ii) and Lemma 4.2. The resonance condition below is thus the round-trip condition "phase along a diameter times reflection amplitude equals one".

### 4.3 Bounds for the model function

Fix $\varepsilon\in(0,1)$. For $s\in\mathbb D_\varepsilon$: $|1-sq|\ge\varepsilon$, $|1-s|\le2$, $|1-s|\ge\varepsilon$, $|1-sq|\le2$, hence
$$
\varepsilon/2\le|X(s)|\le2/\varepsilon,\qquad |\mathsf A(s)|\ge\varepsilon|\ell_-(w)\ell_+(w)|=:a_\varepsilon>0 . \tag{4.4}
$$
Moreover $|\arg(1-sq)|,|\arg(1-s)|\le\arcsin(1-\varepsilon)=\frac\pi2-2\delta_\varepsilon$ with $\delta_\varepsilon>0$, so
$$
\big|\operatorname{Re}\tfrac1{2i}\Lambda(s)-\gamma_0\big|\le\tfrac\pi2-2\delta_\varepsilon,\qquad \gamma_0:=\operatorname{Re}\tfrac1{2i}\log\omega,\qquad |\operatorname{Im}\tfrac1{2i}\Lambda(s)|\le\tfrac12\log\tfrac2\varepsilon . \tag{4.5}
$$
Let $L:=1+\frac12\log\frac2\varepsilon$ and, in the variable $u$ of Lemma 4.1, let $Q_n:=\{u:|\operatorname{Re}u-n\pi-\gamma_0|<\frac\pi2,\ |\operatorname{Im}u|<L\}$. The boxes in the $z$-plane are
$$
Q_n^+:=\{z\in\mathcal H_K^+:\ k(z)R-\varphi_c\in Q_n\},\qquad Q_n^-:=\{z\in\mathcal H_K^-:\ k(z)R-\sigma_c\varphi_c\in Q_{-n}\}. \tag{4.6}
$$
(On $\mathcal H_K^-$ for $d=2$, $u=x+\varphi_c=kR-\sigma_c\varphi_c$; in all other cases $u=kR-\varphi_c$; so $u\in Q_{\pm n}$ is the right condition in both cases.) The function $g_s(u):=e^{2iu}-X(s)$ has the simple zeros $u_n(s):=n\pi+\frac1{2i}\Lambda(s)$, $n\in\mathbb Z$, and by (4.5) exactly one of them, $u_n(s)$, lies in $Q_n$, at distance $\ge2\delta_\varepsilon$ from the vertical sides and $\ge1$ from the horizontal ones. By periodicity and compactness of $\overline{Q_0}\times\mathbb D_\varepsilon$, there is $\gamma_\varepsilon>0$ with
$$
|g_s(u)|\ge\gamma_\varepsilon\ \text{ on }\partial Q_n,\qquad |g_s(u)|\ge\gamma_\varepsilon\min\{1,|u-u_n(s)|\}\ \text{ on }\overline{Q_n},\qquad s\in\mathbb D_\varepsilon,\ n\in\mathbb Z. \tag{4.7}
$$
(The second bound holds because $g_s$ has only the simple zero $u_n(s)$ in $\overline{Q_n}$ and $|g_s'(u_n(s))|=2|X(s)|\ge\varepsilon$, uniformly.)

### 4.4 Proof of Theorem B

By (4.2) and Lemma 4.2, for $z\in\mathcal H^\pm_K$ with $|x|\ge1$,
$$
F_c(z,s)=\pm\tfrac12\mathcal N^2\big(\mathsf A(s)+\delta_1\big)\big[g_s(u)+r(u,s)\big],\qquad r=\frac{\mathsf B+\delta_2}{\mathsf A+\delta_1}-\frac{\mathsf B}{\mathsf A}=\frac{\mathsf A\delta_2-\mathsf B\delta_1}{\mathsf A(\mathsf A+\delta_1)},\qquad |r(u,s)|\le\frac{C''}{|x|}, \tag{4.8}
$$
as soon as $C'_c/|x|\le a_\varepsilon/2$; here $C''$ depends on $c,\varepsilon$ and the couplings only, and $\mathsf A+\delta_1\ne0$.

*Localization in the strip.* If $F_c(z,s)=0$ then $e^{2iu}=X(s)-r$, so $|e^{2iu}|\in[\varepsilon/4,4/\varepsilon]$ by (4.4) once $C''/|x|\le\varepsilon/4$; hence $|\operatorname{Im}u|\le\frac12\log\frac4\varepsilon<L$. The boxes $\overline{Q_n}$, $n\in\mathbb Z$, cover the strip $\{|\operatorname{Im}u|\le L\}$.

*Counting.* On $\partial Q_n$, $|r|\le C''/|x|<\gamma_\varepsilon\le|g_s|$ once $|x|\ge X_0:=2C''/\gamma_\varepsilon$ (and $|x|$ is large enough for the previous steps). Since $u\mapsto z$ is a conformal bijection from the relevant part of the $u$-plane onto $\mathcal H_K^\pm$ (injectivity of $k$), Rouché's theorem applied to $g_s$ and $g_s+r$ on $Q_n$ shows that, for $n\ge n_0$ (chosen so that $|x|\ge X_0$ and $Q_n^\pm\subset\mathcal H^\pm_K$ for $n\ge n_0$), $F_c(\cdot,s)$ has exactly one zero in $Q_n^\pm$, counted with multiplicity, hence a simple one; call it $z_n^\pm(s)$. Since zeros cannot lie on $\partial Q_n$ and the boxes cover the strip, every zero in $\mathcal H^\pm_K$ with $|x|\ge X_0$ is one of these. Enlarging $K$ so that $\mathcal H_K^\pm$ only meets boxes with $n\ge n_0$ and $|x|\ge X_0$ gives item 2.

*Location.* At $u^*=u(z_n^\pm(s))$ we have $|g_s(u^*)|=|r|\le C''/|x|$; by (4.7), $|u^*-u_n(s)|\le C''/(\gamma_\varepsilon|x|)$, and $|x|\ge n\pi/2$ for $n$ large. Translating back, $|k(z_n^\pm(s))R-\zeta_n^\pm(s)|\le C/n$: item 1.

*Holomorphy.* For $s$ in the interior of $\mathbb D_\varepsilon$, $z_n^\pm(s)=\frac1{2\pi i}\oint_{\partial Q_n^\pm}z\,\partial_zF_c(z,s)/F_c(z,s)\,dz$ with $F_c$ holomorphic in $(z,s)$ and non-vanishing on $\partial Q_n^\pm$; hence $z_n^\pm$ is holomorphic, and continuous up to $\partial\mathbb D_\varepsilon$.

*Item 3.* At $s=0$, $F_c(z,0)=\ell_-(p)\ell_+(o)$ and $\ell_+(o)=\mathcal Ne^{iu}(\ell_+(w)+O(1/|x|))\ne0$ in the boxes for $|x|$ large; so $z_n^\pm(0)$ is a zero of $\ell_-(p)$, i.e. (Lemma 2.3) an eigenvalue of the self-adjoint operator $T_+$ restricted to the channel, hence real. It is geometrically simple (the regular solution is unique up to a factor), and it is a simple zero of $F_c(\cdot,0)$. Every eigenvalue of $T_+$ in the channel with $|E|\ge K$ is a zero of $F_c(\cdot,0)$, hence one of the $E_n^\pm$ by item 2.

*Item 4.* On $Q_n^\pm$, $dz/dk=k/z=1+O(n^{-2})$, and $|k(z_n^\pm(s))-k(z_n^\pm(0))|R\le|\zeta^\pm_n(s)-\zeta^\pm_n(0)|+2C/n\le C_1$. Hence
$$
R\big(z_n^\pm(s)-E_n^\pm\big)=\big(k(z_n^\pm(s))-k(E_n^\pm)\big)R\,(1+O(n^{-2}))=\zeta_n^\pm(s)-\zeta_n^\pm(0)+O(1/n)=\Psi(s)+O(1/n),
$$
because $\frac1{2i}(\Lambda(s)-\Lambda(0))=\Psi(s)$. $\square$

---

## 5. Proof of Corollary C

*C.1.* Let $0<|\theta|<1$ and $\varepsilon:=\frac12(1-\theta^2)$, so $s=\theta^2\in\mathbb D_\varepsilon$. By Lemma 2.2(ii) and Proposition 2.4 the resonances of $H_\theta$ in the channel are the zeros of $F_c(\cdot,\theta^2)$ in $\mathcal D$; by Theorem B those with $|\operatorname{Re}z|\ge K$ are the $z_n^\pm(\theta^2)$. Since $z-k=m^2/(z+k)=O(1/n)$ on the boxes, $R\operatorname{Im}z_n^\pm=\operatorname{Im}(kR)+O(1/n)=\operatorname{Im}\zeta_n^\pm(\theta^2)+O(1/n)=-\frac12\log|X(\theta^2)|+O(1/n)$, and (4.3) gives (1.9). The physical reading follows from Theorem A(c).

*C.2.* For real $\theta$ small, Exner's resonance $z(\theta)$ [E, Thm. 1.2], applied in the channel subspace as in [E, Sec. 6.5] (the eigenvalue $E_n^\pm$ is simple in the channel by Theorem B.3), is the only resonance in a disc $U\ni E_n^\pm$; for small $\theta$, $z_n^\pm(\theta^2)\in U$ by continuity, so $z(\theta)=z_n^\pm(\theta^2)$. Theorem B.3 then provides the holomorphic continuation to $|\theta^2|<1-\varepsilon$, and a function holomorphic in a disc has a convergent Taylor series there.

*C.3.* $h_n(s):=R(z_n^\pm(s)-E_n^\pm)-\Psi(s)$ is holomorphic for $|s|<1-\varepsilon$ and $|h_n|\le C/n$ by (1.8). Cauchy's estimate on $|s|=1-\varepsilon'$, $\varepsilon'\downarrow\varepsilon$, bounds its $j$-th Taylor coefficient by $C(1-\varepsilon)^{-j}/n$. Since $\Psi(s)=\frac1{2i}\sum_{j\ge1}\frac{1-q^j}{j}s^j$, (1.10) follows; the coefficients $a_2,a_4$ are those of [E, (1.5)–(1.6)] by C.2 and uniqueness of Taylor coefficients. For $j=1$: $\frac{1-e^{2i\alpha}}{2i}=-e^{i\alpha}\sin\alpha$, so $R\operatorname{Im}a_2\to-\sin^2\alpha=-\|P_\pm\|^{-2}$ by (1.5), and $\Phi(v_E)=-2\operatorname{Im}a_2$ [E, (1.7)]. In general $\operatorname{Im}\frac{1-q^j}{2ij}=-\frac{1-\cos2j\alpha}{2j}=-\frac{\sin^2j\alpha}{j}$.

*C.4.* For $\eta=0$, $e^{i\alpha}=2i\kappa/W=i$ (as $W=2\kappa$), so $q=-1$ and $\Psi(s)=\frac1{2i}\log\frac{1+s}{1-s}=-i\operatorname{artanh}s$. $\square$

*Remarks.* (1) The mass $m$ does not enter the limits. For $\lambda=0$, $\rho=1$ the leading shift is $R\,a_2\to-\mathrm{sech}\,t\,(\tanh t+i\,\mathrm{sech}\,t)$: the electrostatic admixture produces a real level shift $-R^{-1}\tanh t\,\mathrm{sech}\,t$ and reduces the golden-rule width by the factor $\mathrm{sech}^2t=\|P_\pm\|^{-2}$. (2) The bound (1.10) is uniform in $n\ge n_0$ but not in $\varepsilon\to0$: as $|\theta|\to1$ the strip (1.9) moves to $-i\infty$ like $\frac1{4R}\log(1-\theta^2)$, consistent with the absence of resonances of the free operator ($\theta=1$), whose channel function is a Wronskian [E, Sec. 6.3]. (3) Applied with $\varepsilon$ fixed, Theorem B also gives a resonance-free region: for $|\operatorname{Re}z|\ge K$ there are no resonances with $|R\operatorname{Im}z-\frac14\log(1-\mathcal T_\infty)|>C/|\operatorname{Re}z|$.

---

## 6. Oblique rays: a conjecture with evidence

The strings of Theorem B come from fixed channels, i.e. from rays through the centre. In the disc, the channel $l$ at $\operatorname{Re}(kR)=x\gg1$ corresponds to rays with impact parameter $(l+\frac12)/k$, i.e. incidence angle $\psi$ with $\sin\psi=(l+\frac12)/x$; between two reflections they travel the chord $2R\cos\psi$. The ray picture (and the Debye asymptotics of $J_\nu,H^{(1)}_\nu$ for $\nu\sim x\sin\psi$, which replace $w,\bar w$ by plane waves at angle $\psi$) suggests:

**Conjecture 6.1 (oblique Dirac Sabine law for the disc and the ball).** Let $\psi\in(-\frac\pi2,\frac\pi2)$ and couplings satisfy (1.1), $0<|\theta|<1$. For $d=2$, along resonances $z$ of channels $l$ with $\operatorname{Re}k(z)R\to\infty$ and $(l+\frac12)/\operatorname{Re}(k R)\to\sin\psi$,
$$
\operatorname{Im}k(z)R\ \longrightarrow\ \frac{\log\big(1-\mathcal T_\infty(\psi)\big)}{4\cos\psi}, \tag{6.1}
$$
with $\mathcal T_\infty(\psi)$ from (3.3). For $d=3$ the same holds with $\sin\psi=(j+\frac12)/\operatorname{Re}(kR)$ in the channels $j=l+\frac12$ and $\sin\psi=-(j+\frac12)/\operatorname{Re}(kR)$ in the channels $j=l-\frac12$.

For $\eta\lambda\ne0$, (3.3) is not even in $\psi$: the conjecture predicts different widths for co- and counter-rotating states in $d=2$, and a spin–orbit splitting of widths between the two channels with the same $j$ in $d=3$, the three-dimensional reflection of the two sectors in Theorem A(b). Tables 3–4 (check 7a) show agreement within $0.3\%$ at $x\approx200$ for $|\sin\psi|\le0.6$, and within $1\%$ up to $|\sin\psi|\approx0.8$, where the convergence is visibly slower (the glancing regime is excluded from the conjecture). For general strictly convex $\Omega$ we expect a Dirac version of Galkowski's quantum Sabine law [G2, Thm. 1], with the reflectivity $1-\mathcal T_\infty(\psi)$ of Theorem A (and, for $d=3$, its $2\times2$ matrix version) and billiard chord lengths; we have not attempted a proof.

---

## 7. Numerical illustrations

All numbers are produced by `leaky.py` (mpmath, 25–30 digits); the table values below are re-checked by `verify.py`.

**Table 1.** Massless MIT ball ($d=3$, $j=\frac12$, $l=0$, $t=0$, $R=1$): bag eigenvalues $E_n$, the golden-rule coefficient $a_2(E_n)$ and the exact resonance shifts. Corollary C.4 predicts $a_2\to-i$ and $z_n(\theta)-E_n\to-i\operatorname{artanh}\theta^2$, i.e. $-0.255413i$ ($\theta=0.5$) and $-1.12703i$ ($\theta=0.9$).

| $n$ | $E_n$ | $a_2(E_n)$ | $z_n(0.5)-E_n$ | $z_n(0.9)-E_n$ |
|---|---|---|---|---|
| 0 | 2.0427869 | 0.145849 − 1.21725 i | 0.036532 − 0.300654 i | 0.135826 − 1.23499 i |
| 1 | 5.3960161 | 0.017529 − 1.02078 i | 0.003755 − 0.260390 i | 0.012061 − 1.14637 i |
| 2 | 8.5775588 | 0.006848 − 1.00765 i | 0.001427 − 0.257286 i | 0.004096 − 1.13473 i |
| 5 | 18.035652 | 0.001540 − 1.00162 i | 0.000314 − 0.255819 i | 0.000798 − 1.12877 i |
| 10 | 33.757088 | 0.000439 − 1.00045 i | 0.000089 − 0.255527 i | 0.000213 − 1.12752 i |
| 40 | 128.01598 | 0.000031 − 1.00003 i | 0.000006 − 0.255421 i | 0.000014 − 1.12706 i |

The first row reproduces Exner's value $R\,a_2=0.14585-1.21725i$ [E, Sec. 6.6]. Even for the lowest state and $\theta=0.9$, far outside any perturbative regime, the universal limit is accurate to 10%.

**Table 2.** Strings at general couplings (check 4a–4b): exact resonances versus the leading prediction $\zeta_n^\pm$ of Theorem B, $R=1$.

| channel, $m$, $(\eta,\tau,\lambda)$ | $n$ | $z_n^+$ | $\lvert z_n^+-z(\zeta^+_n)\rvert$ | $\operatorname{Im}k R$ | limit (1.9) |
|---|---|---|---|---|---|
| $(2,0)$, 0.5, (0.3, 1.0, 0.6) | 10 | 32.83335 − 0.07346 i | 1.1e−3 | −0.0734636 | −0.0736342 |
| | 160 | 504.06767 − 0.07362 i | 7.1e−5 | −0.0736231 | −0.0736342 |
| $(3A,1)$, 0.2, (−0.5, −1.4, 0.9) | 10 | 33.84097 − 0.01181 i | 6.9e−2 | −0.0118138 | −0.0120600 |
| | 160 | 505.14327 − 0.01204 i | 4.6e−3 | −0.0120425 | −0.0120600 |
| $(3B,1)$, 1.0, (0.1, 0.7, −0.4) | 10 | 35.64655 − 0.18339 i | 1.3e−2 | −0.1834580 | −0.1837568 |
| | 160 | 506.88447 − 0.18373 i | 9.0e−4 | −0.1837333 | −0.1837568 |

Here $z(\zeta)=(\zeta^2+m^2)^{1/2}$ with $R=1$. The errors decay like $1/n$, as in Theorem B.1; the negative-energy strings behave identically (check 4a).

**Table 3.** Disc, couplings $(\eta,\tau,\lambda)=(0.4,1.1,0.5)$, $m=0$, resonances near $\operatorname{Re}kR=200$ (Conjecture 6.1). Prediction (6.1) for $+\psi$ and, for comparison, $-\psi$.

| $l$ | $\sin\psi$ | $\operatorname{Im}kR$ (exact) | (6.1) at $\psi$ | (6.1) at $-\psi$ |
|---|---|---|---|---|
| 0 | 0.003 | −0.067943 | −0.067943 | −0.067861 |
| 60 | 0.302 | −0.075448 | −0.075397 | −0.064494 |
| −60 | −0.297 | −0.064492 | −0.064532 | −0.075218 |
| 120 | 0.603 | −0.093423 | −0.093168 | −0.062261 |
| −120 | −0.598 | −0.062169 | −0.062315 | −0.092693 |
| 160 | 0.802 | −0.126902 | −0.125894 | −0.057399 |
| −161 | −0.802 | −0.057345 | −0.057399 | −0.125894 |

**Table 4.** Ball, same couplings, $m=0.3$, near $\operatorname{Re}kR=200$: spin–orbit splitting of widths between $j=l+\frac12$ (type A) and $j=l-\frac12$ (type B).

| $j$ | type A: $\operatorname{Im}kR$ | (6.1) at $+\psi$ | type B: $\operatorname{Im}kR$ | (6.1) at $-\psi$ |
|---|---|---|---|---|
| 1/2 | −0.067930 | −0.067984 | −0.067767 | −0.067821 |
| 61/2 | −0.070957 | −0.071009 | −0.065743 | −0.065827 |
| 121/2 | −0.075459 | −0.075487 | −0.064387 | −0.064475 |
| 161/2 | −0.079767 | −0.079685 | −0.063654 | −0.063783 |

---

## 8. Limitations and open questions

1. **Geometry.** Theorems B and C are proved for the disc and the ball only, where the problem separates. For general smooth $\Omega$ only Exner's perturbative results [E] are available; the natural conjecture is a Dirac quantum Sabine law (Section 6) with the reflectivities of Theorem A. Theorem A itself is local and geometry-independent, but its use for curved $\Gamma$ requires semiclassical analysis that we have not carried out.
2. **Fixed channel versus all channels.** Theorem B is uniform in $s$ but not in the channel: $n_0$, $K$ depend on $l$. Conjecture 6.1, about channels with $l\sim kR$, is supported numerically only; in particular we do not prove the predicted chiral and spin–orbit splitting of widths, although the underlying planar asymmetry (Theorem A(b)) is proved.
3. **Low energies.** Nothing is said about the finitely many resonances with $|\operatorname{Re}z|<K$, about thresholds $z=\pm m$, or about branches issuing from resonances of the exterior bag (which, in each channel, are finitely many for $d=3$ since $h_l^{(1)}$ is $e^{ix}$ times a polynomial in $1/x$).
4. **The limit $|\theta|\to1$.** Corollary C.3 is uniform for $|\theta^2|\le1-\varepsilon$ only; Table 1 suggests that the $O(1/n)$ term is small even at $\theta=0.9$, but we have no bound uniform as $\varepsilon\to0$.
5. **Outside (1.1).** Theorem A holds for all couplings with $d_V\ne-4$; the channel functions and the argument of Section 4 make sense whenever $\tau\neq\eta$ and $\ell_\pm(w),\ell_\pm(\bar w)\neq0$, but the resonance theory of [E] (self-adjointness, black-box continuation) was only established under (1.1), so we restrict to it.
6. **Yang–Mills.** We do not see a mathematical relation between these results and the Yang–Mills existence and mass gap problem beyond the historical role of bag models as confinement phenomenology.

---

## Supplementary material

`supplement/leaky.py` implements $k(z)$ on $\mathcal D$, exact spherical Hankel functions, cylindrical Hankel functions on the continued sheet (via [DLMF, 10.11.5]), the channel functions $F_c$, $F_c^{\det}$ and the closed forms of this paper. `supplement/verify.py` re-runs 22 checks: the partial-wave reduction and Lemma 2.2 (1a–1e), Theorem A (2a–2g, including thin-barrier limits and a symbolic check of (3.1)–(3.2)), Lemma 4.2 and (4.3) (3a–3b), Theorem B (4a–4c, including an argument-principle count), Corollary C.3 (5a), Exner's example and his formula (6.7) (6a–6b), and the evidence for Conjecture 6.1 (7a). It prints PASS/FAIL per check and a final count.

---

## References

[BD] L. Benvegnù, L. Dąbrowski, Relativistic point interaction, Lett. Math. Phys. 30 (1994), 159–167.

[BEHL] J. Behrndt, P. Exner, M. Holzmann, V. Lotoreichik, On Dirac operators in $\mathbb R^3$ with electrostatic and Lorentz scalar δ-shell interactions, Quantum Stud. Math. Found. 6 (2019), 295–314.

[BHMP] J. Behrndt, M. Holzmann, A. Mantile, A. Posilicano, Limiting absorption principle and scattering matrix for Dirac operators with δ-shell interactions, J. Math. Phys. 61 (2020), 033504.

[CJJTW] A. Chodos, R. L. Jaffe, K. Johnson, C. B. Thorn, V. F. Weisskopf, New extended model of hadrons, Phys. Rev. D 9 (1974), 3471–3495.

[CLMM] F. M. Calçada, J. T. Lunardi, L. A. Manzoni, W. Monteiro, Distributional approach to point interactions in one-dimensional quantum mechanics, Front. Phys. 2 (2014), 23; arXiv:1404.0968.

[CLMT] B. Cassano, V. Lotoreichik, A. Mas, M. Tušek, General δ-shell interactions for the two-dimensional Dirac operator: self-adjointness and approximation, Rev. Mat. Iberoam. 39 (2023), 1443–1492.

[DES] J. Dittrich, P. Exner, P. Šeba, Dirac operators with a spherically symmetric δ-shell interaction, J. Math. Phys. 30 (1989), 2875–2882.

[DLMF] NIST Digital Library of Mathematical Functions, https://dlmf.nist.gov, §§10.4, 10.11, 10.17, 10.49.

[DZ] S. Dyatlov, M. Zworski, Mathematical Theory of Scattering Resonances, Amer. Math. Soc., Providence, RI, 2019.

[Du1] H. Dumant, Absence of real resonances of Dirac operators, arXiv:2505.14261.

[Du2] H. Dumant, Dirac resonances as non-self-adjoint eigenvalues, arXiv:2607.26166.

[Du3] H. Dumant, Resonances in the infinite mass limit, arXiv:2612.02424.

[E] P. Exner, Resonances of leaky MIT bags, arXiv:2612.32247 [math-ph] (December 2026).

[G1] J. Galkowski, Distribution of resonances in scattering by thin barriers, Mem. Amer. Math. Soc. 259 (2019), no. 1248; arXiv:1404.3709.

[G2] J. Galkowski, The quantum Sabine law for resonances in transmission problems, Pure Appl. Anal. 1 (2019), no. 1; arXiv:1511.05091.

[MGMPS] J. Mateos Guilarte, J. M. Muñoz-Castañeda, I. Pirozhenko, L. Santamaría-Sanz, One-dimensional scattering of fermions on δ-impurities, Front. Phys. 7 (2019), 109; arXiv:1903.05568.

[MP] A. Mas, F. Pizzichillo, The relativistic spherical δ-shell interaction in $\mathbb R^3$: spectrum and approximation, J. Math. Phys. 58 (2017), 082102.

[OBP] T. Ourmières-Bonafos, F. Pizzichillo, Dirac operators and shell interactions: a survey, in: Mathematical Challenges of Zero-Range Physics, Springer INdAM Ser. 42, Springer, Cham, 2021, 105–131.
