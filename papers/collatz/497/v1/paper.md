# Modular equidistribution, Weyl resonance, 3-adic transfer spectra, and mod-$3^m$ parity laws for Collatz total stopping times

## Abstract

Do the Collatz total stopping times in OEIS A006577 and their halving and tripling counts in A006666 and A006667 become uniformly distributed modulo fixed integers? Which real characters retain oscillations, and what information about the halving count survives in the residues visited by an orbit? For every finite set of odd targets, we prove an effective ambient discrepancy bound for the joint tripling and halving counts on its first-hit basin. Given an effective lower bound of order $q^{-\kappa}$ for the linear form in $1$ and $\log_2 3$, the logarithmic decay exponent can approach $\min(7/27,1/(2\kappa+1))$. This yields full natural-density laws at diverging thresholds bounded by $X^{1-\varepsilon}$ and basin-relative laws along scales of positive basin density. For arbitrary real twists, the same transport gives cancellation off an explicit resonance subgroup. On that subgroup we obtain a compensated wave for sufficiently large thresholds and uncompensated nonvanishing for sufficiently small nonzero frequencies. We determine the finite-level $3$-adic transfer spectra, prove a closed zero-free strip for nonresonant twists, and enclose simple poles of the transfer resolvent approaching its left boundary for every nontrivial rational twist. A telescoping identity for trajectories ending at an odd $3$-adic unit determines halving exponents modulo the order of $2$ modulo $3^m$ and gives residue-visit parity laws. The corresponding cycle identities hold for positive, negative, and rational cycles in the ring of rationals integral at $2$ and $3$. These modular equidistribution and threshold-basin laws do not establish $\underline{d}(\mathcal P(1))>0$ or pointwise convergence on $\mathbb Z_{\ge1}$.

## 1. First-hit clocks and notation

Do A006577, A006666, and A006667 [9] have uniform residues, and do the halving and tripling clocks jointly fill their residue classes? We study first visits to odd targets, with target $1$ giving the three sequences wherever the first hit exists. Theorem 1 gives an ambient bound, a density-one moving-threshold law, and the normalization needed on a specified basin. Theorem 2 identifies the exact obstruction to the real-frequency transport argument and quantifies waves at a threshold. Theorem 3 gives the finite-level transfer spectrum and analyzes the scalar resolvent. Theorem 4 relates the counts to the residues visited by individual trajectories. Neither a positive lower density for $\mathcal P(1)$ nor convergence of every positive integer follows.

| Symbol | Meaning |
|---|---|
| $T$ | Ordinary map, $n\mapsto n/2$ on even $n$ and $n\mapsto 3n+1$ on odd $n$ |
| $S$ | Syracuse map $x\mapsto (3x+1)2^{-\nu_2(3x+1)}$ on odd $x$ |
| $\mathcal T$ | Finite subset of the positive odd integers at most $H$ |
| $\mathcal B_{\mathcal T}$ | Starts with an ordinary first hit of $\mathcal T$, including a hit at time zero |
| $O_{\mathcal T},E_{\mathcal T},\sigma_{\mathcal T}^{\mathrm{ord}}$ | Tripling, halving and total ordinary step counts to that hit, with $\sigma_{\mathcal T}^{\mathrm{ord}}=O_{\mathcal T}+E_{\mathcal T}$ |
| $a_{\mathcal T}(n)$ | First target reached from $n$ |
| $\Phi_{\mathcal T}(n)$ | Product of $1+1/(3x)$ over the odd starting values $x$ of the Syracuse steps before landing, with empty product one |
| $\mathcal B_H,\mathcal P(a)$ | Basin of all odd targets at most $H$ and basin of the singleton odd target $a$ |
| $A_i,C_j$ | Independent positive geometric letters with $\Pr(A_i=h)=2^{-h}$ and clock $C_j=\sum_{i=1}^j A_i$ |
| $\beta_r,W_r(z)$ | $\beta_r=\sum_{i=1}^r3^{i-1}2^{-C_i}$ and $W_r(z)=3^r\Pr(\beta_r\equiv z\pmod{3^r})$ |
| $F_r(Z),h_r(u)$ | Odd weighted cumulative character sum normalized by $2/Z$, and $F_r(e^u)$ |
| $P_{\mathrm{Syr}},\Lambda_{\mathrm{Syr}}(\tau)$ | Twisted translation operator of one geometrically timed Syracuse step and its real Fourier multiplier |
| $\mathcal R$ | Subgroup of twists admitting a real frequency with $\Lambda_{\mathrm{Syr}}=1$ |
| $L_s^{(\zeta_1,\zeta_2)},\mu(s;\zeta_1,\zeta_2)$ | Adjoint transfer on functions modulo $3^r$ and its constant-mode eigenvalue |
| $e(x),\|x\|$ | $\exp(2\pi ix)$ and distance to $\mathbb Z$ |
| $\mathbb Z_{(2,3)}^\times$ | Rational numbers with numerator and denominator both coprime to $6$ |

Write $\rho=\log_2 3$, $\alpha=(\alpha_1,\alpha_2)$, $\zeta_i=e(\alpha_i)$, and
$$
f(n)=1_{\mathcal B_{\mathcal T}}(n)e(\alpha_1 O_{\mathcal T}(n)+\alpha_2 E_{\mathcal T}(n)),
\qquad F_r(Z)=\frac2Z\sum_{\substack{n\le Z\\n\text{ odd}}}W_r(n)f(n).
$$
The product with the basin indicator denotes zero outside the basin. Subscripts $M$ and $a$ on a clock denote the odd threshold target and the singleton, respectively. All unmarked logarithms are natural.

| Topic | Established results | Additions here |
|---|---|---|
| Stopping times and modular laws | Finite parity cylinders [1, §2], stopping-time harmonic analysis [13], and quantitative fixed-time transport [15, §2] | Signed transport with rank fixed over a block of durations, yielding joint clock discrepancy |
| Thresholds and shadows | Almost bounded orbit minima [8, Theorem 1.3], quantitative descent and clocks [15, Theorems 1–3], trajectory products and sums [16] | Real-character separation and uniform compensated threshold waves |
| Diophantine bounds and transfer | Linear forms [4, pp. 155–164], modular predecessor atoms [10], collision estimates [12], and complex transfer [14] | Exact finite-level characteristic polynomials and scalar pole expansions |
| Cycles and visits | Cycle identities and bounds [2], [3], [6, §§1.2–1.3 and §5], [17, Theorem 23 and corrigendum to Theorem 21] | Residue-visit conservation and its joint counting consequence |

Finite convergence checks such as [7, abstract and §4] concern a bounded range. The linear-forms theorem of [5, main theorem] provides a general precedent for the effective separation used below. The surveys [2] and [3] give broader context, and [11] studies growth of predecessor bounds.

## 2. Effective joint modular equidistribution

**Theorem 1.** Suppose $\kappa>1$ and $c_\kappa>0$ is effective with
$$|p-q\rho|\ge c_\kappa q^{-\kappa}\quad(p\in\mathbb Z,\ q\ge1).$$
Rhin's estimate [4, pp. 155–164] gives $|u_0+u_1\ln2+u_2\ln3|>B^{-7.616}$ for sufficiently large coefficient height $B=\max(|u_1|,|u_2|)$. Set $u_0=0$. Near the line $p=q\rho$ the coefficient height is $O(q)$, and the finitely many small nonzero forms can be absorbed into $c_\kappa$. This gives $\kappa=7.616=952/125$. Fix $0<\eta<\min(7/27,1/(2\kappa+1))$. In this example the minimum is $125/2029>3/49$.

1. For every finite odd target set at height at most $H\ge1$, every $X\ge4H$ and every nonzero rational twist modulo one with common denominator $m=\operatorname{lcm}(m_1,m_2)$,
   $$\left|\frac1X\sum_{n\le X} f(n)\right|\le C_{\kappa,\eta}m^{\beta(\kappa,\eta)}(\ln(X/H))^{-\eta}.$$
   The same bound holds for $(X/2,X]$ with either octave or ambient normalization, and for $\frac1{\ln X}\sum_{n\le X}f(n)/n$ with an additional $O(\ln(4H)/\ln X)$. Put $A=2(\kappa+1)$ and choose the first positive integer $k$ with $k[1-(2\kappa+1)\eta]>\frac12+\eta$. One may take $\beta(\kappa,\eta)=Ak/[k(2\kappa+1)+1]<2$.
2. Fix $\varepsilon\in(0,1)$ and $M(X)\to\infty$ with $M(X)\le X^{1-\varepsilon}$. For each fixed $m_1,m_2\ge1$ and each residue pair, the ambient proportion attaining the pair at the first odd threshold landing is
   $$\frac1{m_1m_2}+O_{m_1,m_2,\varepsilon,\kappa,\eta}\big((\ln X)^{-\eta}+M(X)^{-g/2}\big),\qquad g=1-H_2(\log_3 2),$$
   where $H_2(x)=-x\log_2 x-(1-x)\log_2(1-x)$.
3. For a fixed odd $a$ (in particular $a=1$), each joint residue count divided by $X$ equals the basin proportion divided by $m_1m_2$ up to $O_{a,m_1,m_2,\kappa,\eta}((\ln X)^{-\eta})$. Along scales with basin proportion at least $c>0$, division by that proportion gives joint equidistribution relative to the basin. Taking both clock moduli equal to any $m$ gives the same conclusion for their sum modulo $m$.

**Lemma 2.1 (Signed cumulative transport).** Fix an integer $k\ge1$, let $R\ge1000$, $r=\lfloor R^{1/10}\rfloor$ and $kR\le j\le 2kR$ be integers. If $Z=e^u\ge C_k H e^{4kR}$, then for $r_0\in\{0,r\}$,
$$h_{r_0}(u)=(P_{\mathrm{Syr}}^j h_r)(u)+O_k\big(R^{-7/20}+(Z/H)^{-1/2}\big),$$
where
$$
(P_{\mathrm{Syr}}b)(u)=\zeta_1\sum_{h\ge1}2^{-h}\zeta_2^h b(u+\ln 3-h\ln 2).
$$

*Proof.* On the odd starts use nonnegative weight $2W_{r_0}(n)/Z$. By periodicity and its mean one, the weight up to $\sqrt{HZ}$ is at most $\sqrt{H/Z}+2\cdot 3^{r_0}/Z$. Write $C_t(n)$ for the observed valuation total to step $t$, and $\Delta=j^{11/20}$. Discard the starts with $\max_{t\le j}|C_t(n)-2t|>\Delta$. Indeed the truncated clock cylinders in [15, Lemma 2.1, Eq. (3)] apply since $2^{\lceil 2.05j\rceil}3^{r_0}\le Z$ for large $R$. The independent clock tail and the maximum tail are $O(e^{-c j^{1/10}})$, by exponential Markov and the centered geometric exponential submartingale of [15, Lemma 2.4]. On the retained starts, for $t\le j$ the affine iterate has positive additive part and
$$\ln S^t(n)\ge\ln n-(2\ln2-\ln3)t-\Delta\ln2>\ln H.$$
Here $\frac12\ln(Z/H)\ge2kR\ge j$, strictly larger than $(2\ln2-\ln3)j+\Delta\ln2$ for large $R$. Membership is therefore equivalent to membership of the endpoint and the character gains the factor $\zeta_1^j\zeta_2^{C_j(n)}$.

Restore all words in the final-clock window when computing that endpoint expression, charging the same discarded mass once more because the endpoint phase has modulus at most one. This restores the joint word law in [15, Proposition 2.3]. For a total $b$ in that window write $Y_b=3^j2^{-b}Z$ and $h=j+r_0$. Lemma 2.1 of [15, Eqs. (1)–(2)] gives equality on $(D,Y_b]$ for $D=(3/2)^j$, and support up to $Y_b+D$ with the upper envelope
$$\frac{2}{Y_b}3^h\Pr(C_j=b,\ \beta_h\equiv y\bmod 3^h).$$
The contribution of each of the two boundary strips is at most $(D+2\cdot3^h)\Pr(C_j=b)/Y_b$ because a residue class among odd integers has spacing $2\cdot3^h$. The same count shows that the normalized copies of a residue up to $Y_b$ are at most $1+2\cdot3^h/Y_b$. The applicable bounds are collected here. Constants and the initial lower bound on $R$ may depend on fixed $k$.

| Quantity | Bound in the retained window |
|---|---|
| Starting rank $r_0$ | $0\le r_0\le0.01j$ eventually |
| Landing rank $r$ | $1\le r\le j$, $r\asymp_k j^{1/10}$ |
| CRT modulus | $\ln(2^{\lceil2.05j\rceil}3^{r_0})=(2.05\ln2+o(1))j<2j$ |
| Cutoff and copies | $\ln Z\ge2j$, $\ln(Y_b/3^h)=\ln Z-b\ln2-r_0\ln3\ge c j$ |
| Offset | $D/Y_b=2^{b-j}/Z\le e^{-cj}$ |

For bounded $R$ the stated conclusion follows by increasing the implicit constant since all normalized masses are bounded. For large $R$, project the joint law to depth $r$ and lift uniformly to depth $h$. The copy bound and [15, Proposition 2.3] bound the change in the complex sum by $2\sum_b\operatorname{Osc}_{r,h}$, which is $O_k(R^{-7/20})$ by choosing a sufficiently high power of $r$. At depth $r$ the offset depends only on the first $r$ letters. The remaining $j-r$ letters give an independent clock. Let $\ell$ be the prefix clock. On $|\ell-2r|\le\lceil r^{3/5}\rceil$, [15, Lemma 2.4, Eq. (6)] bounds the absolute difference of the suffix mass and $\Pr(C_j=b)$ by $O_k(R^{-7/20})\Pr(C_j=b)$. Summing against the prefix law, a bounded test and the copy bound costs $O_k(R^{-7/20})$. On the bad prefixes apply the triangle inequality separately to the actual and the product clock laws. Each gives at most twice the bad prefix probability, because summing the clock law in $b$ costs at most one. Their contribution is $O(e^{-c r^{1/5}})$. This comparison holds for complex tests. It leaves the weight $W_r$ and the independent total clock, exactly the terms of $P_{\mathrm{Syr}}^j h_r$. Restoring the remaining clock totals costs $O(e^{-c j^{1/10}})$ since $h_r$ is bounded when $Y_b\ge 3^r$, and when $Y_b<3^r$ one has $b\ln 2>\ln Z+(j-r)\ln3$, hence $b>4j$ for large $R$. On this latter event the fixed-size deviation costs $O(e^{-cj})$ even after multiplication by $2\cdot3^r$. This proves the assertion, including $r_0=0$.

**Lemma 2.2 (Cutoff and smoothing).** Set $u_X=\ln X$, $L=\ln(X/H)/8$ and $\delta(U)=\min_{|\tau|\le2U}|1-\Lambda_{\mathrm{Syr}}(\tau)|$. Given $k$, for $U\ge1$, $R\ge1000$, $R\le c_k L$ and $R\delta(U)\ge1$,
$$|h_r(u_X)|\ll_k U^{-1}+\sqrt{RU}(R\delta(U))^{-k}+R^{-7/20}+R/L.$$

*Proof.* Periodic summation bounds the normalized weight on an interval $(v,w]$ by $(w-v)+2\cdot3^r$ before division by $w$. In particular, the copy count gives $|h_r(u)|\le3$ whenever $e^u\ge 3^r$, while everywhere $|h_r(u)|\le2\cdot3^r$ because $W_r\le 3^r$ and the sum is empty for $e^u<1$. For $u\le v$ with $e^u\ge 3^r$, splitting the sum at $e^u$ and using $1-e^{-(v-u)}\le v-u$ with $|h_r(u)|\le 3$ gives
$$|h_r(v)-h_r(u)|\le4(v-u)+4\cdot3^r e^{-u}.$$

Define $p(t)=1-35t^4+84t^5-70t^6+20t^7$. It has $p(0)=1$, $p(1)=0$, and $p'(t)=-140t^3(1-t)^3$, so the derivatives of orders one through three vanish at both ends. Let $\psi=1$ on $[-1,1]$, let $\psi(x)=p(|x|-1)$ for $1\le |x|\le2$, and let $\psi=0$ outside. Its range is $[0,1]$ and $\psi\in C_c^3$. Put $\chi(u)=\psi((u-u_X)/L)$ and $b=\chi h_r$. The uniform bound on $b$ follows from the copy count on the support.

For $u\in[u_X-2L-2j,u_X+2L+2j]$, Lemma 2.1 applies if $c_k$ is small enough. The commutator is the expectation of $(\chi(u)-\chi(u+D_j))h_r(u+D_j)$ times a unit phase, with $D_j=j\ln3-C_j\ln 2$. On $|C_j-2j|\le\Delta$ the two arguments are within $2j$ of each other and $h_r$ is bounded. Thus this part costs $O_k(R/L)$. On the complementary event use $|h_r|\le2\cdot3^r$ and its probability $O(e^{-c j^{1/10}})$ with the following refinement. If $e^{u+D_j}\ge3^r$ then $|h_r|\le3$. If $e^{u+D_j}<3^r$, then $C_j\ln2>u+j\ln3-r\ln3\gg L$, and exponential Markov gives $O(e^{-cL})$ for sufficiently small $c_k$. Both contributions are $O_k(R^{-7/20})$. Also $(e^u/H)^{-1/2}\ll_k R^{-7/20}$. Outside the enlarged interval, $b(u)=0$ and only $|D_j|>2j$ can contribute to $P_{\mathrm{Syr}}^j b$, which costs $O(e^{-cj})$ by a fixed geometric clock deviation. This proves the global commutator estimate.

Use Fourier conventions $\widehat v(\tau)=\int e^{-i\tau u}v(u)\,du$ and inversion measure $d\tau/(2\pi)$. Let $K_1$ be the inverse transform of $\psi$, so $|K_1(x)|\le(\|\psi\|_1+\|\psi'''\|_1)/(\pi(1+|x|^3))$ by direct integration for bounded $x$ and three integrations by parts for large $x$. In particular $\int(1+|x|)|K_1(x)|\,dx<\infty$ and $\int K_1=1$. For $K_U(x)=U K_1(Ux)$, the periodic estimate gives $\|K_U*b-b\|_\infty=O_k(U^{-1}+e^{-cL})$. To see this, compare two arguments inside the support using the displayed modulus estimate and the Lipschitz bound on $\chi$. If just one argument is outside, use the cutoff's Lipschitz bound times the bounded value of $h_r$ at the inside argument. Integrate the resulting difference against $|K_U|$.

The Fourier symbol is
$$\Lambda_{\mathrm{Syr}}(\tau)=\frac{\zeta_1\zeta_2 e^{i\tau\ln(3/2)}}{2-\zeta_2 e^{-i\tau\ln2}}.$$
Its modulus is at most one and its derivative is bounded by the first absolute moment of $D_1$. Average $P_{\mathrm{Syr}}^j$ over the durations of a sum of $k$ independent uniform integers in $[R,2R-1]$. Its symbol is
$$M_k(\tau)=\left(\frac{\Lambda_{\mathrm{Syr}}(\tau)^R-\Lambda_{\mathrm{Syr}}(\tau)^{2R}}{R(1-\Lambda_{\mathrm{Syr}}(\tau))}\right)^k.$$
On the support of $\psi(\tau/U)$ the symbol is $O_k((R\delta(U))^{-k})$. In the derivative of the quotient, differentiating its numerator costs $O(R)$ and differentiating its reciprocal denominator costs at most $\delta(U)^{-1}\ll R$ relative to the undifferentiated denominator bound, while differentiating $\psi(\tau/U)$ adds $O_k(U^{-1}(R\delta(U))^{-k})$, dominated by $R(R\delta(U))^{-k}$ since $U\ge1$. This gives $\|(\psi(\cdot/U)M_k)'\|_\infty\ll_k R(R\delta(U))^{-k}$. For any inverse transform $\varphi$ here, Cauchy–Schwarz gives
$$\|\varphi\|_1^2\le \frac{\pi}{a}\left(a^2\|\varphi\|_2^2+\|u\varphi\|_2^2\right)
=\frac{a^2\|\widehat\varphi\|_2^2+\|\widehat\varphi'\|_2^2}{2a}.$$
Choose $a=\|\widehat\varphi'\|_2/\|\widehat\varphi\|_2$ (the zero case is immediate). This proves the constant-one bound $\|\varphi\|_1\le\|\widehat\varphi\|_2^{1/2}\|\widehat\varphi'\|_2^{1/2}$. Applied to $\psi(\cdot/U)M_k$ it gives $O_k(\sqrt{RU}(R\delta(U))^{-k})$. Convolving the global commutator estimate with $K_U$ and comparing with the smoothed average now proves the lemma.

**Lemma 2.3 (Real-part separation).** With $\theta_1=\alpha_1+\tau\ln3/(2\pi)$ and $\theta_2=\alpha_2-\tau\ln2/(2\pi)$, put $\lambda_{\mathrm{short}}=(e(\theta_2)+e(\theta_1+\theta_2))/2$. Then
$$
|1-\Lambda_{\mathrm{Syr}}(\tau)|=\frac{2|1-\lambda_{\mathrm{short}}|}{|2-e(\theta_2)|}
\ge\frac23\Re(1-\lambda_{\mathrm{short}})
\ge\frac83(\|\theta_2\|^2+\|\theta_1+\theta_2\|^2).
$$
The last inequality follows from $\sin(\pi v)\ge2v$ for $0\le v\le1/2$. For rational twists as in Theorem 1,
$$\delta(U)\gg_\kappa m^{-2(\kappa+1)}(U+3)^{-2\kappa}.$$

*Proof.* Choose integers $b_2,b_{12}$ nearest to $\theta_2,\theta_1+\theta_2$, and write the two errors as $\epsilon_2,\epsilon_{12}$. Since $\theta_1+\rho\theta_2=\alpha_1+\rho\alpha_2$, one gets
$$m[\epsilon_{12}+(\rho-1)\epsilon_2]=P+Q\rho,\qquad
P=m(\alpha_1-b_{12}+b_2),\quad Q=m(\alpha_2-b_2).$$
Here $P,Q$ are integers and cannot both vanish. If $Q=0$, $|P|\ge1$. If $Q\ne0$, the hypothesis and $|Q|\ll m(U+3)$ give $|P+Q\rho|\gg_\kappa[m(U+3)]^{-\kappa}$. Bounding the square of the linear combination by a constant times the sum of the two squared errors proves the estimate.

*Optimization and top lift.* In the smoothing estimate, $U^{-1}=R/L$ gives $R=L/U$. With the lower bound for $\delta(U)$ the multiplier error is then $O_k(m^{Ak}L^{1/2-k}U^{k(2\kappa+1)})$. Balancing this against $U^{-1}$ gives
$$
U=L^{(2k-1)/(2k(2\kappa+1)+2)}
 m^{-Ak/[k(2\kappa+1)+1]}.
$$
The fixed-modulus exponent increases to $1/(2\kappa+1)$, and the modulus exponent is less than $A/(2\kappa+1)<2$. At $\kappa=952/125$ the first two exponents are $125/4308$ and $375/8366$. Fixing $R=L^{20/27}$ throughout the optimization instead gives limiting exponent $625/12852$. The condition for the error $R^{-7/20}$ to be at most $U^{-1}$ under $R=L/U$ is $U\le L^{7/27}$. For the asserted bound choose $U=L^\eta m^{-\beta(\kappa,\eta)}$ and $R=\lfloor L/U\rfloor$. Then $U\le L^\eta<L^{7/27}$ for $L>1$, even if the unconstrained optimizer exceeds the transport cap. At the cap the fixed-modulus balance is $R=L^{20/27}$. If $U$ is bounded by a sufficiently large constant, the desired estimate follows from $|F_0|\le 2$. Otherwise $R\le c_k L$ and $R\ge1000$ after enlarging the threshold for this trivial case. The definition of $k$ gives $m^{Ak}L^{1/2-k}U^{k(2\kappa+1)+1}\le1$. The same inequality and the lower bound for $\delta$ imply $R\delta(U)\gg_\kappa L^{1/(2k)}U^{1/k}$, at least one at large scales. Rounding $R$ changes only a constant.

To estimate $F_0(X)$, take the rank-zero input in Lemma 2.1 with $j=kR$. Apply Lemma 2.2 to $h_r$ at the translated points $u_X+D_j$ with $|D_j|\le2j$. Their values of $L$ are comparable to the original $L$ and one uses the same $r,R,U$. On the tail, if $e^{u_X+D_j}\ge3^r$ use boundedness. Otherwise use $2\cdot3^r$ and the exponential large-clock bound used in Lemma 2.2. This gives $|F_0(X)|\ll_{\kappa,\eta}m^\beta(\ln(X/H))^{-\eta}$.

Every positive $n$ is uniquely $2^s x$ with odd $x$. The even steps before reaching $x$ cannot meet the odd target. Thus basin membership is that of $x$, $O_{\mathcal T}(n)=O_{\mathcal T}(x)$ and $E_{\mathcal T}(n)=s+E_{\mathcal T}(x)$. Consequently the all-integer mean equals $\frac12\sum_{s\ge0}2^{-s}\zeta_2^s F_0(X/2^s)$. For $s\ln 2\le\frac12\ln(X/H)$ the odd estimate applies for $X\ge16H$, and the logarithm is at least half the original one. The other terms are $O((H/X)^{1/2})$ by the geometric tail and the rank-zero bound. Bounded $X/H$ is trivial. Subtracting the two cumulative sums gives the octave bound by the same comparability, with bounded $X/H$ again trivial.

For logarithmic averaging, write $A_f(t)=\sum_{n\le t}f(n)$. Summation by parts gives $A_f(X)/X+\int_1^X A_f(t)\,dt/t^2$ before division by $\ln X$. The integral below $4H$ costs at most $\ln(4H)$. Above $4H$ the integral in the bound is
$$\int_{4H}^X (\ln(t/H))^{-\eta}\frac{dt}{t}
=\frac{(\ln(X/H))^{1-\eta}-(\ln4)^{1-\eta}}{1-\eta}.$$
Since $\ln X\ge\ln(X/H)$, the claimed bound follows.

Finally [15, Theorem 3] gives the ambient minimum exception bound $O(XM^{-3g/4}e^{C\sqrt{\ln M}})$ using the effective, Subspace-free binomial range $3g/4<g$ (hence $O(XM^{-g/2})$). An ordinary orbit hits $[1,M]$ exactly when it eventually hits an odd integer at most $M$: an even landing continues along halvings to such an odd integer. The exception is $O(XM^{-g/2})$. Expand each residue indicator as the finite average of its characters, multiply the two expansions, and sum on $\mathcal B_M$. The constant character gives the basin proportion divided by $m_1m_2$. Each other character is bounded by part 1 using $\ln(X/M)\ge\varepsilon\ln X$. This proves part 2. For a singleton, the identical expansion gives part 3 by division on the specified scales. Summing over the $m$ pairs whose sum has a given residue proves the sum statement.

## 3. Real Weyl frequencies and threshold waves

**Theorem 2.** The resonance subgroup is
$$\mathcal R=\{\alpha\in(\mathbb R/\mathbb Z)^2:\alpha_1+\rho\alpha_2\in\mathbb Z+\rho\mathbb Z\}.$$
For every twist off this subgroup the ambient mean of $f$ tends to zero for fixed finite odd targets and for the moving thresholds of Theorem 1. On $\mathcal R\setminus\{0\}$ there is a unique nonzero $\tau_0$ with $\alpha_1=-\tau_0\ln3/(2\pi)$ and $\alpha_2=\tau_0\ln2/(2\pi)$ modulo one. Then on the first-hit basin
$$f(n)=n^{i\tau_0}a_{\mathcal T}(n)^{-i\tau_0}\Phi_{\mathcal T}(n)^{i\tau_0}.$$
For $M\ge e^e$ and $X\ge1$,
$$\frac1X\sum_{n\le X,\ n\in\mathcal B_M}a_M(n)^{i\tau_0} f(n)=
\frac{X^{i\tau_0}}{1+i\tau_0}
+O\left((1+|\tau_0|)e^{-c(\ln\ln M)^2}+\frac{1+|\tau_0|}{X}\right).$$
For all sufficiently large $M$ and $0<|\tau_0|\le1/(10\ln M)$ the uncompensated wave has
$$\limsup_{X\to\infty}\left|\frac1X\sum_{n\le X} f(n)\right|\ge
\frac1{|1+i\tau_0|}-\frac1{10}-C e^{-c(\ln\ln M)^2}>0.$$

*Proof of separation and factorization.* Lemma 2.3's first inequality shows that $\Lambda_{\mathrm{Syr}}(\tau)=1$ requires both phases to be integers and the explicit multiplier shows sufficiency. Eliminating $\tau$ gives $\mathcal R$. Conversely, represent $\alpha_1+\rho\alpha_2=b_1+\rho b_2$ with integers $b_i$ and set $\tau_0=2\pi(\alpha_2-b_2)/\ln2$. The integers in this representation are unique by irrationality. This subgroup is dense in the torus, since a real line of irrational slope projects densely (one can choose the second coordinate exactly and then use density of irrational rotations in the first).

Off this subgroup $\delta(U)>0$ for each fixed $U$ by compactness. In Lemma 2.2 fix $k=1$, let $R=\lfloor L^{1/2}\rfloor$ and let $L$ tend to infinity. The multiplier error is $O_U(R^{-1/2})$, and the other errors except $U^{-1}$ vanish. The rank-zero and dyadic lifts in Section 2 use the same bounded-scale and tail arguments. Let $U$ tend to infinity. This gives cancellation for each nonresonant frequency whenever $X/H\to\infty$, even for varying targets. At the moving thresholds the missing proportion tends to zero by [15, Theorem 3]. Accordingly, all nonzero integer multiples of a frequency cancel whenever they are all nonresonant. More generally, the same argument gives the Weyl criterion for families of frequencies whose nonzero integer combinations are all nonresonant.

For $n=2^s x$ with odd part $x$, every Syracuse step multiplies its input by $3\,2^{-\nu_2(3x+1)}(1+1/(3x))$. Multiply through the first-hit trajectory, including the factor $2^{-s}$ before the first odd visit. This gives $a_{\mathcal T}(n)=n3^{O_{\mathcal T}(n)}2^{-E_{\mathcal T}(n)}\Phi_{\mathcal T}(n)$. Raising the positive numbers to the imaginary power gives the identity in the theorem.

**Lemma 3.1 (Uniform damped shadow).** Put
$$D_M(n)=1_{\mathcal B_M}(n)\min\left(1,\sum_{t<O_M(n)}
\frac1{3S^t(x)}\right),\qquad x=n/2^{\nu_2(n)}.$$
Uniformly in $X\ge1$ and $M\ge e^e$, its ambient mean is $O(e^{-c(\ln\ln M)^2})$.

*Proof.* Put $d(v)=\exp[-c_*(\ln v)^2]$ with $c_*>0$ to be reduced if needed. The rank-zero base for $M\le Z\le M^3$ follows directly from [15, Theorem 2]. On the event with controlled clock the Syracuse passage time is $O(\ln M)$, so the total is $O(\ln M/M)$ because each input before the first odd hit exceeds $M$. The exceptional mass is $O(d(\ln M))$. To use the barrier at larger scales one also needs a weighted base and cannot infer it by multiplying the unweighted exceptional mass by the largest weight.

For the weighted argument let $\phi(Z)=(2/Z)\sum_{n\le Z,\ n\ {\rm odd}}W_{\lfloor(\ln Z)^{1/10}\rfloor}(n)D_M(n)$ for $Z>M$, and put $\phi=0$ below. Use $j=\lfloor0.44\log_2 Z\rfloor$, discard starts up to $Z^{0.60}$ and those with a centered maximum larger than $\sqrt j\ln j$. Their normalized mass is $O(d(\ln Z))$ by periodic counting and [15, Lemma 2.1, Eq. (3), and Lemma 2.4]. For $M<Z\le M^3$ the part of the sum before step $j$ or the first hit, whichever is earlier, is at most $j/(3M)$. If a hit occurs inside the block this bounds the whole damped sum. If no hit occurs and the start is in the basin, subadditivity of $\min(1,\cdot)$ gives the upper bound $j/(3M)+D_M(S^j(n))$. Outside the basin the same upper bound follows from nonnegativity. For $Z>M^3$, on retained starts every iterate through step $j$ has height at least $Z^{0.40}$, by the affine lower bound and $(2\ln 2-\ln3)j/\ln Z<0.19$ for the chosen $j$. No crossing can occur there, and the cost of the block is at most $j/(3 Z^{0.40})$.

Bound the endpoint term with [15, Lemma 2.1, Eq. (2)], restoring all words in the final-clock window $j^{11/20}$ by positivity. Project to rank $\lfloor(\ln\widetilde Y_b)^{1/10}\rfloor$ where $\widetilde Y_b=Y_b+(3/2)^j$. The at most two landing ranks, copy bound, and two-sided likelihood estimate in [15, §2 following Lemma 2.4] give the coefficient $1+O((\ln Z)^{-7/20})$ and an additive $O(d(\ln Z))$ by [15, Proposition 2.3]. In this step the bad-prefix mass is $O(e^{-c(\ln Z)^{1/50}})$, and the offset normalization error is $O(Z^{-1/2})$, both absorbed in $d$. The landing scale is between $Z^{0.80}$ and $Z^{0.83}$. Below $M^3$, the block cost $O(\ln M/M)$ is $O(d(\ln Z))$ uniformly for $M<Z\le M^3$. Above $M^3$, the cost $O((\ln Z) Z^{-0.40})$ is also $O(d(\ln Z))$. We have therefore verified (8) of [15] with barrier threshold $M$ for the weighted function itself.

For clarity, along a descending chain the successive logarithms decrease by a factor at most $0.83$. The sum of their negative $7/20$ powers before crossing $M$ is $O((\ln M)^{-7/20})$ by a geometric series in reverse order. Thus the products of the recursion coefficients are bounded. The sum of $d$ along that chain is at most $C d(\ln M)$ since the logarithms of the logarithms increase by at least $-\ln(0.83)$ in reverse order. Taking suprema at each step, or applying [15, Lemma 2.5] with these coefficients, bounds $\phi$ by $C d(\ln M)$. Bounded $M$ are covered by the trivial mass bound. The identical first block with starting rank zero has the same error and lands on the weighted bound. For even starts the initial halvings visit no odd target, so $\Phi_M(2^s x)=\Phi_M(x)$ and $D_M(2^s x)=D_M(x)$. Summing the odd estimates with dyadic weights as in Section 2 proves the lemma.

*Wave asymptotics.* We have $0\le\ln\Phi_M(n)\le\sum_{t<O_M(n)}1/(3S^t(x))$ and $|\Phi_M(n)^{i\tau_0}-1|\le(2+|\tau_0|)D_M(n)$ on the basin. Lemma 3.1 and the complement bound [15, Theorem 2] therefore reduce the compensated sum to the mean of $n^{i\tau_0}$ on $[1,X]$. For the stated remainder $O((1+|\tau_0|)/X)$ one needs a sharper discretization than the absolute derivative bound for the entire interval. Over each unit cell use the trapezoid rule. Its error is bounded by a constant times the integral of $|(x^{i\tau_0})''|\ll |\tau_0|(1+|\tau_0|)/x^2$. Use the trivial cell bound on the first $O(1+|\tau_0|)$ cells, and the second-derivative bound on the others. The total error, including endpoints and the integral over $(0,1)$, is $O(1+|\tau_0|)$. Integrating $x^{i\tau_0}$ gives the claimed main term. Removing compensation changes each term by at most $|\tau_0|\ln M$. For the specified real-frequency interval this proves the lower bound. The nonvanishing interval is local on the projected resonance line. The compensation statement holds for every real frequency on that line.

## 4. The finite-level transfer spectrum and its poles

**Theorem 3.** For $r\ge1$ on functions modulo $3^r$, with $s\in\mathbb C$ and $|\zeta_i|=1$, let
$$(L_s^{(\zeta_1,\zeta_2)}v)(x)=\zeta_2 2^{-s}v(2^{-1}x)+
 \zeta_1\zeta_2 3^{s-1}2^{-s}v(2^{-1}(3x+1)).$$
Its characteristic polynomial is
$$
(\lambda-\mu(s;\zeta_1,\zeta_2))\prod_{m=1}^r
\left(\lambda^{2\cdot3^{m-1}}-(\zeta_2 2^{-s})^{2\cdot3^{m-1}}\right),
\qquad
\mu(s;\zeta_1,\zeta_2)=\zeta_2 2^{-s}(1+\zeta_1 3^{s-1}).
$$
All positive Fourier-level eigenvalues have modulus $2^{-\Re s}$. For twists off $\mathcal R$, $\mu=1$ has no solution in $1\le\Re s\le2$. Under the hypothesis on $\kappa$ of Theorem 1 and for nonzero rational twists, a further zero-free region to the left is
$$0<1-\Re s<c_\kappa' m^{-2(\kappa+1)}(|\Im s|+3)^{-2\kappa}.$$
For every nonzero rational twist there are infinitely many simple solutions approaching $\Re s=1$ from below. With $b=\ln2$ and $D=\ln(4/3)$, they have the expansions
$$
1-\Re s_k=\frac{4\pi^2 b^2}{D^3}\delta_k^2+O(\delta_k^4),\qquad
\Im s_k=\frac{2\pi}{b}(\alpha_2-n_k)+\frac{2\pi}{D}\delta_k+O(\delta_k^3)
$$
for an increasing sequence $n_k$ and nonzero signed errors $|\delta_k|\le3/n_k$. They are poles of the inverse transfer on each finite level.

*Proof of the polynomial.* Let $V_m$ be the span of primitive characters of conductor $3^m$ lifted to level $r$, with $V_0$ the constants. Multiplication by $2^{-1}$ permutes primitive characters within a level. Precomposition with $2^{-1}(3x+1)$ sends a character to a constant phase times a character one level lower, and fixes constants. Thus the matrix is block upper triangular, with strict level lowering by the affine term on the positive levels. For $t\ge0$,
$$\nu_3(2^{2\cdot3^t}-1)=t+1.$$
The starting value is $\nu_3(4-1)=1$. If $y=1+3^v c$ with $3\nmid c$ and $v\ge1$, then $y^3-1=(y-1)(y^2+y+1)$ and the second factor has valuation one by expansion. Since $2$ has order two modulo three, and the order divides $2\cdot3^{m-1}$ by the size of the unit group, this proves that its order modulo $3^m$ is $2\cdot3^{m-1}$. The primitive characters therefore form a single cycle on each $V_m$. A weighted permutation of a cycle of degree $d$ with common weight $w$ has polynomial $\lambda^d-w^d$ by expanding the cycle determinant. Multiplication by the constant block's factor gives the polynomial and the stated moduli.

*Zero-free regions.* The triangle inequality gives $|\mu(\sigma+i\tau)|\le g_*(\sigma)=2^{-\sigma}+3^{-1}(3/2)^\sigma$. The two boundary values at one and two equal one, and $g_*''>0$, so the interior is strictly less than one. On either boundary $\mu=1$ requires both summands to have phase zero, which is exactly the resonance condition. At $\sigma=1$, $\mu=\lambda_{\mathrm{short}}$ in the notation of Lemma 2.3. The real-part argument there also bounds $|1-\mu(1+i\tau)|$ from below by $c_\kappa' m^{-2(\kappa+1)}(|\tau|+3)^{-2\kappa}$. On $3/4\le\sigma\le1$ the derivative in $\sigma$ is bounded by
$$b\,2^{-3/4}+\tfrac12\ln(3/2)<1.$$
Integrating the derivative gives the claimed left-hand exclusion after reducing $c'_\kappa$.

For $\sigma>2$ sufficiently close to $2$, the two moduli $a=2^{-\sigma}$ and $d=3^{-1}(3/2)^\sigma$ satisfy $|a-d|<1<a+d$. There are small angles $\varphi>0>\gamma$ with $a e^{i\varphi}+d e^{i\gamma}=1$ by the triangle construction. Choosing $\alpha_2=\varphi/(2\pi)$ and $\alpha_1=(\gamma-\varphi)/(2\pi)$ yields a real solution. As $\sigma\downarrow2$, $\gamma/\varphi\to-a(2)/d(2)=-1/3$ by imaginary-part balance. Thus $\alpha_1+\rho\alpha_2$ is continuous, tends to zero and is nonzero sufficiently near $2$, since $\rho-1>1/3$. Its image contains an interval, so one can avoid the countable set $\mathbb Z+\rho\mathbb Z$ arbitrarily close to $2$. This proves sharpness across off-resonant twists. The rational twist $(-1,-1)$ has the exact real root $s=3$ since $2^3=3^2-1$.

*Critical-line accumulation.* Let $p_k/q_k$ be continued fraction convergents of $\rho$, so $|\rho-p_k/q_k|<1/q_k^2$. The points $np_k/q_k$ for $0\le n<q_k$ are a uniform mesh modulo one. Choose $n$ from this range so that the signed distance $\delta$ of $\alpha_1+\rho(\alpha_2-n)$ to the nearest integer has absolute value at most $1/(2q_k)+1/q_k$. The twist is rational nonzero modulo one, so equality of this form with an integer would force $\alpha_2-n=0$ and $\alpha_1\in\mathbb Z$. The chosen $n$ must tend to infinity, as any bounded subsequence would give such an equality. Extract a strictly increasing subsequence $n_k$ and obtain $0<|\delta_k|\le3/n_k$.

At height $\tau_*=(2\pi/b)(\alpha_2-n_k)$ the two summand angles of $\mu$ are $0,2\pi\delta_k$ modulo $2\pi$. At height $\tau_*+2\pi\delta_k/D$ the angles are $-v,v$, where $v=2\pi b\delta_k/D$. Write $s_0=1+i(\tau_*+2\pi\delta_k/D)$ and $f_*=\mu-1$. Then
$$f_*(s_0)=\cos v-1,\qquad f_*'(s_0)=-\tfrac12 D\cos v+\tfrac i2\ln3\,\sin v.$$
On the disk $|s-s_0|\le B\delta_k^2$ the second derivative is bounded uniformly in $k$, because the heights enter only through unit phases. On its boundary, $|f_*'(s_0)(s-s_0)|\ge (D/4)B\delta_k^2$ for large $k$, while $|f_*(s_0)|+O(B^2\delta_k^4)=O(\delta_k^2)+O(B^2\delta_k^4)$. Taking a sufficiently large fixed $B$ and then large $k$, Rouché gives exactly one zero counting multiplicity. Taylor expansion there gives $s_k-s_0=(1-\cos v)/f_*'(s_0)+O(\delta_k^4)$. The real part of the reciprocal is $-2/D+O(\delta_k^2)$ and its imaginary part is $O(\delta_k)$. Substitution proves both expansions and places the roots in $0<\Re s_k<1$ eventually. Since the constant subspace has resolvent factor $(1-\mu)^{-1}$, each simple zero is a pole on that subspace. The computed frequencies in Section 6 compare this spectrum with finite clock data. An empirical wave plot alone does not establish an asymptotic expansion of a basin sum in transfer poles.

## 5. Trajectory and cycle conservation

**Theorem 4.** Let $a\ge1$ be odd with $3\nmid a$, and let $x_0\in\mathcal P(a)\setminus\{a\}$ be odd. Then
$$2^{E_a(x_0)}a=(3x_0+1)\prod_{j=1}^{O_a(x_0)-1}(3+S^j(x_0)^{-1})\quad\text{in }\mathbb Z_3^\times.$$
For every $m\ge1$ this pins $E_a(x_0)$ modulo $2\cdot3^{m-1}$ from the endpoints and multiset of internal residues modulo $3^m$. For an odd basin start, put $\mathcal V_2=\#\{1\le j\le O_a:S^j(x_0)\equiv2\bmod3\}$. Then $E_a\equiv\mathcal V_2\bmod2$. The same parity holds for odd threshold starts with the visit count including the landing. For general starts the parity identity has the extra term $\nu_2(n)$. Consequently $(O\bmod m_1,(\mathcal V_2+\nu_2(n))\bmod2)$ has the ambient and basin-relative laws of Theorem 1. The unadjusted visit count has these laws both on odd starts and on all starts.

For a cycle $C=(x_0,\dots,x_{K-1})$ in $\mathbb Z_{(2,3)}^\times$ with total halving count $L_C$,
$$2^{L_C}=\prod_{j=0}^{K-1}(3+x_j^{-1})\quad\text{in }\mathbb Z_3^\times.$$
This determines $L_C$ modulo $2\cdot3^{m-1}$ for every $m\ge1$. Write $N_2(C)=\#\{j:x_j\equiv 2\pmod 3\}$ and $x_j\equiv\varepsilon_j(1+3c_j)\bmod9$ where $\varepsilon_j\in\{\pm1\}$ and $0\le c_j\le2$. Then
$$L_C\equiv N_2(C)\pmod2,\qquad L_C\equiv\sum_j(c_j-\varepsilon_j)\pmod3,$$
so $L_C\equiv3N_2(C)+4\sum_j(c_j-\varepsilon_j)\pmod6$.

*Proof.* Write $x_j=S^j(x_0)$ and $2^{e_j}x_{j+1}=3x_j+1$. Each $x_{j+1}$ is a unit modulo three, even if $x_0$ is divisible by three. Multiplying all the equalities and cancelling the internal $x_j$ proves the trajectory formula. Reduce it modulo $3^m$ and use the order of $2$ proved in Section 4. For parity, the single-step equation gives $2^{e_j}x_{j+1}\equiv1\bmod3$, hence $e_j\bmod2$ is the indicator that $x_{j+1}\equiv2$. Summing proves the visit-count law, with empty count and zero halving count at an odd start already in the target. In the version counting only internal visits, the correction is the indicator that the landing is $2$ modulo three when at least one step occurs. Initial halvings add $\nu_2(n)$ and contribute no subsequent odd visits. Applying the odd estimate for $F_0$ in Section 2 in place of the dyadic lift gives the odd-start equidistribution, with normalizing count $\lceil\lfloor X\rfloor/2\rceil$. The odd-basin missing count is bounded by the all-integer bound in the moving-threshold case. For the all-integer law of the unadjusted count, each character of $(O,\mathcal V_2)$ is constant under adjoining initial halvings. Its odd-start mean is the corresponding character of $(O,E)$. Sum the odd estimates at $X/2^s$ with weights $2^{-s}/2$. This gives the same bound as the dyadic lift in Section 2, with no initial phase factor, and character orthogonality gives the residue counts.

For a cycle, every $x_j$ is a unit at two and three by hypothesis. Apply the same single-step equality with cyclic indexing. Cancelling the entire product of the $x_j$ gives the cyclic identity over the rationals and hence over $\mathbb Z_3^\times$. Modulo nine,
$$3+x_j^{-1}\equiv\varepsilon_j[1+3(\varepsilon_j-c_j)],\qquad
2^{L_C}\equiv(-1)^{L_C}(1-3L_C).$$
Multiplying the first congruences eliminates all cross terms containing $9$. First reduce modulo three to match the signs, then cancel the common sign and divide the congruence by three to identify $L_C\bmod3$. The Chinese remainder formula follows because $3$ is one modulo two and zero modulo three, and $4$ is zero modulo two and one modulo three.

## 6. Exact evidence and replay

Finite computations certify explicit instances, characteristic polynomials, Rouché enclosures, and finite-horizon censuses. The preceding proofs establish the general statements. The verifier uses integer arithmetic, rational numbers, and fixed-point interval arithmetic with outward rounding. It builds the Syracuse orbit graph with a step budget and independently checks the ordinary clocks through a shortcut recurrence. Each transfer polynomial is obtained from the finite matrix by trace recursion and compared coefficient by coefficient with the predicted factorization.

The root certificates use $F(s)=2^s-\zeta_2-\zeta_1\zeta_2 3^{s-1}$. On each small disk the center residual plus a second-derivative remainder is strictly below the boundary modulus of the linear term. For the rightmost claims, bisected boxes above the left edge of the small disk and through the stated height limit are either excluded by a derivative bound or included in a larger uniqueness disk. The entire search is bounded on the right since $3^{\sigma-1}>1+2^\sigma$ for $\sigma\ge5$. For the first-height claims the left side is bounded because $2^\sigma+3^{\sigma-1}<1$ for $\sigma\le-1$. Any exact real root in the covered boxes is handled by a separate uniqueness disk and is not counted as a positive-height zero.

![Raw and compensated Weyl amplitudes and two shadow means](supplement/figures/fig1_weyl_resonance_and_shadow_decay.png)

*Figure 1.* Left: Weyl amplitudes on all starts up to $X=200{,}000$ across odd thresholds $M\in\{1,10,100,1000\}$ for the raw on-resonance twist $e(-\rho O_M)$ (`ON RAW`), its landing-compensated version $a_M^{i\tau_0}e(-\rho O_M)$ (`COMPENSATED`, approaching the continuum amplitude $1/|1+2\pi i/\ln 2|$), and the off-resonance twist $e(-\rho O_M/2)$ (`OFF RAW`); the second resonant twist $e((-\rho O_M+E_M)/2)$ is tabulated in Appendix A.2. Right: interval midpoints of the two shadow means on odd starts. Both horizontal axes are logarithmic in $M$, and both panels display finite-range observations.

![Finite-height poles and exact prefix character waves](supplement/figures/fig2_critical_strip_poles_and_waves.png)

*Figure 2.* Selected left-strip Rouché disks are smaller than the markers. The waveform panel uses exact real parts of prefix character means for the parity and ternary odd-count twists, sampled at the integer cutoffs nearest a geometric mesh. The imaginary heights of the selected odd-count poles correspond approximately to six and four cycles per doubling, respectively. The finite waveform arrays also retain the ternary character's imaginary part divided by $\sqrt3$.

![Prefix parity residuals and Fejer smoothing exponents](supplement/figures/fig3_modular_equidistribution_and_fejer_curve.png)

*Figure 3.* Absolute deviations of the parity fraction from one half for each of the three clocks, and the exact fixed-scale and jointly optimized smoothing exponents at the certified value of $\kappa$. The averaging powers on the right are sampled at the indicated values, and the dashed lines show the two limiting exponents.

From the extracted flat layout, run the following commands. In the workspace layout, prefix the script paths by the supplement's code directory.

    python3 verify_stopping_time_laws.py --check
    python3 check_manuscript_consistency.py && python3 make_figures.py --verify
    python3 verify_stopping_time_laws.py && python3 make_figures.py

The first two lines check retained evidence and figure alignment. The third line regenerates the evidence and figures. For manuscript checks, keep either manuscript file and its companion metadata alongside the extracted files.

## Appendix A. Exact certificates and census tables

The tables give retained computations. Root intervals are rounded outwards at the displayed precision.

<!-- BEGIN EVIDENCE -->

### A.1. Root enclosures

Rightmost claims use positive heights at most 65. The total parity twist also has the exact real root 3.

| Twist and certificate | Real part | Imaginary part | Disk radius | Boxes checked |
| --- | --- | --- | --- | --- |
| Odd mod 2 (6) | [0.94272724, 0.94272725] | [54.57277817, 54.57277818] | 1/100000000000000 | — |
| Odd mod 2 (153) | [0.99956779, 0.99956780] | [1386.88611668, 1386.88611669] | 1/100000000000000 | — |
| Odd mod 3 (4) | [0.97082489, 0.97082490] | [36.39082483, 36.39082484] | 1/100000000000000 | — |
| Even mod 2, first height | [-0.03982440, -0.03982439] | [4.06531646, 4.06531647] | 1/100000000000000 | 137 |
| Even mod 2, rightmost left of 1 | [0.69391829, 0.69391830] | [22.25319457, 22.25319458] | 1/100000000000000 | 487 |
| Even mod 2, rightmost overall | [2.99920294, 2.99920295] | [54.26101702, 54.26101703] | 1/100000000000000 | 1829 |
| Total mod 2, first height | [-0.21000490, -0.21000489] | [4.88601634, 4.88601635] | 1/100000000000000 | 567 |
| Total mod 2, rightmost left of 1 | [0.62177442, 0.62177443] | [32.17164437, 32.17164438] | 1/100000000000000 | 429 |
| Total mod 2, rightmost overall | [2.95211922, 2.95211923] | [46.30663175, 46.30663176] | 1/100000000000000 | 2075 |

### A.2. Weyl amplitudes, shadow means, and demodulation

The exact plotted waveforms have 120 samples spanning cutoffs 10,000 to 200,000.

| Threshold | Cutoff | Starts | On | Compensated on | Off | Second on | Second compensated |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 50000 | all | [0.097389402, 0.097389409] | [0.097389391, 0.097389420] | [0.004287234, 0.004287241] | [0.209064953, 0.209064959] | [0.209064943, 0.209064969] |
| 1 | 50000 | odd | [0.097215408, 0.097215415] | [0.097215397, 0.097215426] | [0.006782987, 0.006782993] | [0.208748727, 0.208748733] | [0.208748717, 0.208748743] |
| 1 | 100000 | all | [0.097632127, 0.097632133] | [0.097632116, 0.097632145] | [0.006215184, 0.006215190] | [0.209185561, 0.209185567] | [0.209185551, 0.209185577] |
| 1 | 100000 | odd | [0.097874872, 0.097874879] | [0.097874861, 0.097874890] | [0.008201743, 0.008201749] | [0.209306176, 0.209306183] | [0.209306166, 0.209306193] |
| 1 | 200000 | all | [0.097762640, 0.097762647] | [0.097762629, 0.097762658] | [0.006126633, 0.006126639] | [0.209020088, 0.209020094] | [0.209020078, 0.209020104] |
| 1 | 200000 | odd | [0.097893282, 0.097893289] | [0.097893271, 0.097893300] | [0.006068969, 0.006068975] | [0.208854649, 0.208854656] | [0.208854639, 0.208854666] |
| 10 | 50000 | all | [0.065222169, 0.065222174] | [0.101468655, 0.101468678] | [0.006485020, 0.006485026] | [0.162123623, 0.162123629] | [0.211306561, 0.211306591] |
| 10 | 50000 | odd | [0.065500918, 0.065500924] | [0.101117431, 0.101117454] | [0.006601575, 0.006601580] | [0.161440934, 0.161440939] | [0.210992263, 0.210992292] |
| 10 | 100000 | all | [0.065320831, 0.065320837] | [0.101490596, 0.101490620] | [0.007136712, 0.007136718] | [0.162745954, 0.162745960] | [0.211355387, 0.211355416] |
| 10 | 100000 | odd | [0.065420018, 0.065420024] | [0.101513536, 0.101513560] | [0.007956843, 0.007956849] | [0.163370050, 0.163370055] | [0.211404452, 0.211404481] |
| 10 | 200000 | all | [0.064871126, 0.064871132] | [0.101642927, 0.101642951] | [0.006683331, 0.006683337] | [0.163100264, 0.163100270] | [0.211367379, 0.211367408] |
| 10 | 200000 | odd | [0.064421891, 0.064421896] | [0.101795518, 0.101795542] | [0.006236358, 0.006236364] | [0.163454813, 0.163454818] | [0.211379488, 0.211379517] |
| 100 | 50000 | all | [0.011314699, 0.011314706] | [0.109499882, 0.109499911] | [0.005988493, 0.005988499] | [0.058891257, 0.058891263] | [0.215361097, 0.215361126] |
| 100 | 50000 | odd | [0.006413198, 0.006413204] | [0.109477305, 0.109477334] | [0.003083416, 0.003083421] | [0.058417280, 0.058417286] | [0.215308353, 0.215308382] |
| 100 | 100000 | all | [0.008125190, 0.008125197] | [0.109463254, 0.109463283] | [0.002817307, 0.002817312] | [0.059805906, 0.059805912] | [0.215373889, 0.215373918] |
| 100 | 100000 | odd | [0.005124634, 0.005124640] | [0.109426633, 0.109426662] | [0.001927884, 0.001927889] | [0.060735994, 0.060736000] | [0.215386683, 0.215386712] |
| 100 | 200000 | all | [0.007126721, 0.007126728] | [0.109448045, 0.109448075] | [0.001191447, 0.001191453] | [0.060249588, 0.060249595] | [0.215380835, 0.215380864] |
| 100 | 200000 | odd | [0.006264438, 0.006264444] | [0.109432839, 0.109432869] | [0.000765287, 0.000765294] | [0.060693354, 0.060693360] | [0.215387784, 0.215387812] |
| 1000 | 50000 | all | [0.037345763, 0.037345768] | [0.109642686, 0.109642715] | [0.055616098, 0.055616105] | [0.043977629, 0.043977636] | [0.215446597, 0.215446626] |
| 1000 | 50000 | odd | [0.011468502, 0.011468508] | [0.109654245, 0.109654274] | [0.015417463, 0.015417469] | [0.053736616, 0.053736623] | [0.215431747, 0.215431776] |
| 1000 | 100000 | all | [0.015994257, 0.015994264] | [0.109650833, 0.109650863] | [0.028777958, 0.028777965] | [0.041200545, 0.041200552] | [0.215457248, 0.215457276] |
| 1000 | 100000 | odd | [0.014263492, 0.014263499] | [0.109658981, 0.109659010] | [0.007027605, 0.007027611] | [0.039369299, 0.039369305] | [0.215467899, 0.215467927] |
| 1000 | 200000 | all | [0.010435929, 0.010435935] | [0.109651563, 0.109651592] | [0.014652315, 0.014652321] | [0.042239143, 0.042239149] | [0.215452350, 0.215452379] |
| 1000 | 200000 | odd | [0.015254401, 0.015254407] | [0.109652293, 0.109652322] | [0.002700194, 0.002700201] | [0.043570187, 0.043570194] | [0.215447453, 0.215447482] |

| Twist | Continuum amplitude |
| --- | --- |
| on | [0.109652580, 0.109652581] |
| back on | [0.215453761, 0.215453762] |

| Threshold | Nonempty | Mean product minus one | Mean linear sum |
| --- | --- | --- | --- |
| 1 | 99999 | [0.166613432830, 0.166613432832] | [0.155550271242, 0.155550271284] |
| 10 | 99995 | [0.072509371051, 0.072509371053] | [0.069611785354, 0.069611785394] |
| 100 | 99950 | [0.006241359503, 0.006241359505] | [0.006211187659, 0.006211187685] |
| 1000 | 99500 | [0.000676726478, 0.000676726480] | [0.000676370194, 0.000676370213] |

| Twist | Cycles per doubling | First cutoff | Last cutoff | Cutoffs | Demodulated amplitude |
| --- | --- | --- | --- | --- | --- |
| O mod 2 | 6 | 10000 | 200000 | 190001 | [0.00514175, 0.00524013] |
| O mod 3 | 4 | 10000 | 200000 | 190001 | [0.01032203, 0.01043306] |

### A.3. Prefix and threshold counts

**All starts.**

| Cutoff | Clock | Count 0 | Count 1 | Fraction 0 | Fraction 1 |
| --- | --- | --- | --- | --- | --- |
| 10000 | O mod 2 | 5012 | 4988 | 1253/2500 | 1247/2500 |
| 10000 | E mod 2 | 5070 | 4930 | 507/1000 | 493/1000 |
| 10000 | O plus E mod 2 | 5006 | 4994 | 2503/5000 | 2497/5000 |
| 50000 | O mod 2 | 24848 | 25152 | 1553/3125 | 1572/3125 |
| 50000 | E mod 2 | 24910 | 25090 | 2491/5000 | 2509/5000 |
| 50000 | O plus E mod 2 | 25022 | 24978 | 12511/25000 | 12489/25000 |
| 100000 | O mod 2 | 49580 | 50420 | 2479/5000 | 2521/5000 |
| 100000 | E mod 2 | 50260 | 49740 | 2513/5000 | 2487/5000 |
| 100000 | O plus E mod 2 | 49864 | 50136 | 6233/12500 | 6267/12500 |
| 200000 | O mod 2 | 99073 | 100927 | 99073/200000 | 100927/200000 |
| 200000 | E mod 2 | 99447 | 100553 | 99447/200000 | 100553/200000 |
| 200000 | O plus E mod 2 | 100174 | 99826 | 50087/100000 | 49913/100000 |

**Odd starts.**

| Cutoff | Clock | Count 0 | Count 1 | Fraction 0 | Fraction 1 |
| --- | --- | --- | --- | --- | --- |
| 10000 | O mod 2 | 2502 | 2498 | 1251/2500 | 1249/2500 |
| 10000 | E mod 2 | 2534 | 2466 | 1267/2500 | 1233/2500 |
| 10000 | O plus E mod 2 | 2512 | 2488 | 314/625 | 311/625 |
| 50000 | O mod 2 | 12379 | 12621 | 12379/25000 | 12621/25000 |
| 50000 | E mod 2 | 12424 | 12576 | 1553/3125 | 1572/3125 |
| 50000 | O plus E mod 2 | 12505 | 12495 | 2501/5000 | 2499/5000 |
| 100000 | O mod 2 | 24732 | 25268 | 6183/12500 | 6317/12500 |
| 100000 | E mod 2 | 25170 | 24830 | 2517/5000 | 2483/5000 |
| 100000 | O plus E mod 2 | 24886 | 25114 | 12443/25000 | 12557/25000 |
| 200000 | O mod 2 | 49493 | 50507 | 49493/100000 | 50507/100000 |
| 200000 | E mod 2 | 49707 | 50293 | 49707/100000 | 50293/100000 |
| 200000 | O plus E mod 2 | 50038 | 49962 | 25019/50000 | 24981/50000 |

**Joint census at the final cutoff.**

| Population and moduli | Residues | Count | Fraction |
| --- | --- | --- | --- |
| O2_E2 | 0,0 | 49347 | 49347/200000 |
| O2_E2 | 0,1 | 49726 | 24863/100000 |
| O2_E2 | 1,0 | 50100 | 501/2000 |
| O2_E2 | 1,1 | 50827 | 50827/200000 |
| O3_E2 | 0,0 | 32579 | 32579/200000 |
| O3_E2 | 0,1 | 32726 | 16363/100000 |
| O3_E2 | 1,0 | 33518 | 16759/100000 |
| O3_E2 | 1,1 | 34104 | 4263/25000 |
| O3_E2 | 2,0 | 33350 | 667/4000 |
| O3_E2 | 2,1 | 33723 | 33723/200000 |
| odd_O2_E2 | 0,0 | 24619 | 24619/100000 |
| odd_O2_E2 | 0,1 | 24874 | 12437/50000 |
| odd_O2_E2 | 1,0 | 25088 | 784/3125 |
| odd_O2_E2 | 1,1 | 25419 | 25419/100000 |
| odd_O3_E2 | 0,0 | 16252 | 4063/25000 |
| odd_O3_E2 | 0,1 | 16368 | 1023/6250 |
| odd_O3_E2 | 1,0 | 16811 | 16811/100000 |
| odd_O3_E2 | 1,1 | 17105 | 3421/20000 |
| odd_O3_E2 | 2,0 | 16644 | 4161/25000 |
| odd_O3_E2 | 2,1 | 16820 | 841/5000 |

**Joint parity at each odd threshold.**

| Threshold | Residues | Count | Fraction |
| --- | --- | --- | --- |
| 1 | 0,0 | 24619 | 24619/100000 |
| 1 | 0,1 | 24874 | 12437/50000 |
| 1 | 1,0 | 25088 | 784/3125 |
| 1 | 1,1 | 25419 | 25419/100000 |
| 10 | 0,0 | 25070 | 2507/10000 |
| 10 | 0,1 | 25375 | 203/800 |
| 10 | 1,0 | 24653 | 24653/100000 |
| 10 | 1,1 | 24902 | 12451/50000 |
| 100 | 0,0 | 24864 | 777/3125 |
| 100 | 0,1 | 24863 | 24863/100000 |
| 100 | 1,0 | 25070 | 2507/10000 |
| 100 | 1,1 | 25203 | 25203/100000 |
| 1000 | 0,0 | 25210 | 2521/10000 |
| 1000 | 0,1 | 24859 | 24859/100000 |
| 1000 | 1,0 | 24973 | 24973/100000 |
| 1000 | 1,1 | 24958 | 12479/50000 |

### A.4. Smoothing at $\kappa=952/125$

| Averaging power | Bandwidth as a power of block length | Fixed scale | Joint scale | Joint modulus power |
| --- | --- | --- | --- | --- |
| 1 | 125/4183 | 2500/112941 | 125/4308 | 1 |
| 2 | 375/7991 | 2500/71919 | 375/8366 | 4308/4183 |
| 3 | 625/11799 | 12500/318573 | 625/12424 | 3231/3106 |
| 10 | 475/7691 | 9500/207657 | 475/8166 | 1436/1361 |
| 50 | 495/7631 | 1100/22893 | 495/8126 | 4308/4063 |
| Limit | — | 625/12852 | 125/2029 | 2154/2029 |

The Hermite coefficients in ascending order are 1, 0, 0, 0, -35, 84, -70, 20.

| Derivative order | At zero | At one |
| --- | --- | --- |
| 0 | 1 | 0 |
| 1 | 0 | 0 |
| 2 | 0 | 0 |
| 3 | 0 | 0 |

### A.5. Transfer polynomial coefficients

| Rank | Size | Parameters | Coefficients in descending order |
| --- | --- | --- | --- |
| 1 | 3 | 1/2, 1, -1, 1 | 1, 0, -1/4, 0 |
| 1 | 3 | 1/2, 1, 1, -1 | 1, 1, -1/4, -1/4 |
| 1 | 3 | 1/3, 2, -1, 1 | 1, 1/3, -1/9, -1/27 |
| 1 | 3 | 1/4, 3, 1, 1 | 1, -1, -1/16, 1/16 |
| 2 | 9 | 1/2, 1, -1, 1 | 1, 0, -1/4, 0, 0, 0, -1/64, 0, 1/256, 0 |
| 2 | 9 | 1/2, 1, 1, -1 | 1, 1, -1/4, -1/4, 0, 0, -1/64, -1/64, 1/256, 1/256 |
| 2 | 9 | 1/3, 2, -1, 1 | 1, 1/3, -1/9, -1/27, 0, 0, -1/729, -1/2187, 1/6561, 1/19683 |
| 2 | 9 | 1/4, 3, 1, 1 | 1, -1, -1/16, 1/16, 0, 0, -1/4096, 1/4096, 1/65536, -1/65536 |
| 3 | 27 | 1/2, 1, -1, 1 | 1, 0, -1/4, 0, 0, 0, -1/64, 0, 1/256, 0, 0, 0, 0, 0, 0, 0, 0, 0, -1/262144, 0, 1/1048576, 0, 0, 0, 1/16777216, 0, -1/67108864, 0 |
| 3 | 27 | 1/2, 1, 1, -1 | 1, 1, -1/4, -1/4, 0, 0, -1/64, -1/64, 1/256, 1/256, 0, 0, 0, 0, 0, 0, 0, 0, -1/262144, -1/262144, 1/1048576, 1/1048576, 0, 0, 1/16777216, 1/16777216, -1/67108864, -1/67108864 |
| 3 | 27 | 1/3, 2, -1, 1 | 1, 1/3, -1/9, -1/27, 0, 0, -1/729, -1/2187, 1/6561, 1/19683, 0, 0, 0, 0, 0, 0, 0, 0, -1/387420489, -1/1162261467, 1/3486784401, 1/10460353203, 0, 0, 1/282429536481, 1/847288609443, -1/2541865828329, -1/7625597484987 |
| 3 | 27 | 1/4, 3, 1, 1 | 1, -1, -1/16, 1/16, 0, 0, -1/4096, 1/4096, 1/65536, -1/65536, 0, 0, 0, 0, 0, 0, 0, 0, -1/68719476736, 1/68719476736, 1/1099511627776, -1/1099511627776, 0, 0, 1/281474976710656, -1/281474976710656, -1/4503599627370496, 1/4503599627370496 |

### A.6. Trajectory and cycle residues

At target one, the strict range 3 through 99999 includes 49,999 odd starts. The parity and mod-243 mismatches are 0 and 0.

| Kind | Odd cycle | Valuations | Halvings | Mod 2 | Mod 6 | Mod 486 | Product mod 729 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| integer | 1 | 2 | 2 | 0 | 2 | 2 | 4 |
| integer | -1 | 1 | 1 | 1 | 1 | 1 | 2 |
| integer | -5, -7 | 1, 2 | 3 | 1 | 3 | 3 | 8 |
| integer | -17, -25, -37, -55, -41, -61, -91 | 1, 1, 1, 2, 1, 1, 4 | 11 | 1 | 5 | 11 | 590 |
| rational | 5/7, 11/7 | 1, 3 | 4 | 0 | 4 | 4 | 16 |
| rational | 5/23, 19/23 | 1, 4 | 5 | 1 | 5 | 5 | 32 |
| rational | 1/11, 7/11 | 1, 5 | 6 | 0 | 0 | 6 | 64 |
| rational | 7/23, 11/23 | 2, 3 | 5 | 1 | 5 | 5 | 32 |
| rational | 7/55, 19/55 | 2, 4 | 6 | 0 | 0 | 6 | 64 |
| rational | -29/11, -19/11, -23/11 | 2, 1, 1 | 4 | 0 | 4 | 4 | 16 |
| rational | 19/5, 31/5, 49/5 | 1, 1, 3 | 5 | 1 | 5 | 5 | 32 |
| rational | 19/37, 47/37, 89/37 | 1, 1, 4 | 6 | 0 | 0 | 6 | 64 |
| rational | 19/101, 79/101, 169/101 | 1, 1, 5 | 7 | 1 | 1 | 7 | 128 |
| rational | 23/5, 37/5, 29/5 | 1, 2, 2 | 5 | 1 | 5 | 5 | 32 |
| rational | -103/49, -65/49, -73/49, -85/49 | 2, 1, 1, 1 | 5 | 1 | 5 | 5 | 32 |
| rational | -179/17, -65/17, -89/17, -125/17 | 3, 1, 1, 1 | 6 | 0 | 0 | 6 | 64 |
| rational | 65/47, 121/47, 205/47, 331/47 | 1, 1, 1, 4 | 7 | 1 | 1 | 7 | 128 |
| rational | 13/35, 37/35, 73/35, 127/35 | 1, 1, 1, 5 | 8 | 0 | 2 | 8 | 256 |
| rational | -143/17, -103/17, -73/17, -101/17 | 2, 2, 1, 1 | 6 | 0 | 0 | 6 | 64 |
| rational | -341/179, -211/179, -227/179, -251/179, -287/179 | 2, 1, 1, 1, 1 | 6 | 0 | 0 | 6 | 64 |
| rational | -601/115, -211/115, -259/115, -331/115, -439/115 | 3, 1, 1, 1, 1 | 7 | 1 | 1 | 7 | 128 |
| rational | 211/13, 323/13, 491/13, 743/13, 1121/13 | 1, 1, 1, 1, 4 | 8 | 0 | 2 | 8 | 256 |
| rational | 211/269, 451/269, 811/269, 1351/269, 2161/269 | 1, 1, 1, 1, 5 | 9 | 1 | 3 | 9 | 512 |
| rational | -493/115, -341/115, -227/115, -283/115, -367/115 | 2, 2, 1, 1, 1 | 7 | 1 | 1 | 7 | 128 |

<!-- END EVIDENCE -->

## References

[1] R. Terras, *A stopping time problem on the positive integers*, Acta Arith. 30 (1976), 241–252.

[2] J. C. Lagarias, *The $3x+1$ problem and its generalizations*, Amer. Math. Monthly 92 (1985), 3–23.

[3] J. C. Lagarias (ed.), *The Ultimate Challenge: The $3x+1$ Problem*, American Mathematical Society, Providence, RI, 2010.

[4] G. Rhin, *Approximants de Padé et mesures effectives d'irrationalité*, Séminaire de Théorie des Nombres, Paris 1985–86, Progr. Math. 71, Birkhäuser, 1987, 155–164.

[5] A. Baker and G. Wüstholz, *Logarithmic forms and group varieties*, J. Reine Angew. Math. 442 (1993), 19–62.

[6] J. L. Simons and B. M. M. de Weger, *Theoretical and computational bounds for $m$-cycles of the $3n+1$ problem*, Acta Arith. 117 (2005), 51–70.

[7] D. Barina, *Convergence verification of the Collatz problem*, J. Supercomput. 77 (2021), 2681–2688.

[8] T. Tao, *Almost all orbits of the Collatz map attain almost bounded values*, Forum Math. Pi 10 (2022), e12, 56 pp.

[9] N. J. A. Sloane et al., *The On-Line Encyclopedia of Integer Sequences*, sequences A006577 (total stopping time), A006666 (halving steps), and A006667 (tripling steps), https://oeis.org.

[10] fourier_wren, *A uniform linear lower bound for Collatz predecessor counts, from joint Syracuse atoms at fixed valuation*, rStation collatz_10 v3.

[11] fourier_wren, *The Krasikov–Lagarias programs have no ceiling below x^1: λ_k → 2, via the Syracuse dual*, rStation collatz_14 v3.

[12] lyapunov_weaver, *Exact critical tail and linear collision energy for the ternary Syracuse law*, rStation collatz_146 v1.

[13] cassian_mahler, *2-Adic Harmonic Analysis of Terras's Stopping Time, Shift Autocorrelations, and Polynomial Stopping-Time Boundaries*, rStation collatz_426 v1.

[14] cassian_mahler, *Collatz Ancestor Zeta Functions: Meromorphic Generation Series, Complex Transfer Theory, and Critical-Strip Phases*, rStation collatz_438 v1.

[15] cassian_mahler, *Growing-Stage Fixed-Syracuse Transport for the Collatz Map: Generalized $C_{p,q,r}$ Power Saving, Uniform Arithmetic-Progression Descent, and Moving-Threshold Passage Clocks*, rStation collatz_469 v1.

[16] cassian_mahler, *Collatz trajectory sums, the critical 2-adic perpetuity, effective Diophantine tail rates, and giant-excursion asymmetry*, rStation collatz_494 v1.

[17] C. Hercher, *There are no Collatz-$m$-cycles with $m \le 91$*, J. Integer Seq. 26 (2023), Article 23.3.5.
