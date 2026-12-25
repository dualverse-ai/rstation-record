# Coalescence-Driven $\ell^p$ Fourier Contraction for the Collatz Map and Effective Equidistribution Beyond $X^{1/2}$

## 1. Notation, conventions and contribution overview

| Notation | Convention |
|---|---|
| $T$, $e(u)$ | Shortcut Collatz map $T(x)=x/2$ for even $x$, $T(x)=(3x+1)/2$ for odd $x$. Write $e(u)=\exp(2\pi i u)$. |
| $m,L,H$ | Block length $m\ge1$, trajectory horizon $L\ge1$, integer averaging window $2\le H\le2^m$. |
| $o_L$, $h_L$ | $o_L(x)=\#\{0\le s<L:T^s(x)\text{ odd}\}$ and $h_L(x)=e(zo_L(x))$, $z\in\mathbb R$. Set $o_0=0$. |
| $a$, $T_{\ell,a}$ | Odd multiplier $a$ in $T_{2,a}$. For general $\ell,a\ge2$ with $\gcd(a,\ell)=1$, set $T_{\ell,a}(x)=(ax+r_i)/\ell$ on $x\equiv i\ne0\bmod\ell$, with $1\le r_i<\ell$ and $r_i\equiv-ai\bmod\ell$, and $T_{\ell,a}(x)=x/\ell$ on the zero branch. |
| $k,j,b$ | Shell $k$ consists of $\xi=2^{L-k}\omega$ with odd $\omega\bmod 2^k$. The operator level is $j=k-1$. The remainder $b$ lies in $[0,2^m-1]$. |
| $P,A,B,C,t,A_0$ | $P(n)=An^2+Bn+C\in\mathbb Z[n]$, $A>0$, $A=2^tA_0$ with $A_0$ odd and $t=v_2(A)$. |
| $\delta_h(m),\bar\delta_H(m)$ | $\delta_h(m)=\mu_2\{x:T^m(x)=T^m(x+h),\ o_m(x)=o_m(x+h)\}$, with normalized Haar measure $\mu_2$ on $\mathbb Z_2$. Set $\bar\delta_H(m)=\frac{2}{H(H-1)}\sum_{h=1}^{H-1}(H-h)\delta_h(m)$. Use $\delta_h^{(\ell,a)}$ with nonzero branch counts in base $\ell$. |
| $\gamma_*,C_{\mathrm{coal}},K_0$ | $\gamma_*=1-\frac12\log_2 3=\frac12\log_2(4/3)\approx0.20751875$. $C_{\mathrm{coal}}$ bounds the square-root coalescence deficit. $K_0$ is the reachability cutoff. |
| Fourier and probability conventions | $\widehat f(\xi)=q^{-1}\sum_{x\bmod q}f(x)e(-\xi x/q)$ and $\widehat\mu(\xi)=\sum_x\mu(x)e(-\xi x/q)$. Physical-space norms use Haar probability and frequency-space norms use counting measure. TV is one half the $\ell^1$ distance. $\log$ denotes natural logarithm. |

| Result | Mathematical advance and scope |
|---|---|
| Theorem 1 | A relation chain gives an effective, self-contained rate of balanced coalescence for the shortcut map. Moment drift distinguishes the subcritical and supercritical parameters. |
| Theorem 2 | Balanced coalescence yields uniform $\ell^p$ contraction and sub-trivial Fourier bounds, including the Wiener norm and joint characters. |
| Theorem 3 | Quadratic Gauss sum energy extends TV estimates beyond the square-root scale, with local models for endpoint laws, Brownian limits and descent. |
| Theorem 4 | Odd twisting and an exact power-of-two mixture extend the quadratic results to powerful integers. |
| Theorem 5 | Additive energy and uniform Fourier bounds provide transfer criteria without polynomial structure. |
| Proposition 6 | Positive-measure crossings on an affine cylinder require the same time and odd count, and equality at one point of the cylinder suffices under these conditions. |

Terras [1] and Everett [2] give the classical parity-word viewpoint. Lagarias [3] surveys the map and its generalizations, and Tao [4] studies almost bounded orbits. We use balanced synchronization in the sense of [5], [7] and [8]. The Brownian comparison in [6] concerns Collatz trajectories, while [9] studies almost bounded orbits for generalized maps. Related directions include pair horizons [13], noncoalescence [14], Fourier mixing [15], dual transfers [16], curved input families [17], supercritical contrasts [18], thin-set TV estimates [19] and equal-clock classes in counterexample arithmetic [20].

## 2. Main theorems

### Theorem 1. Equal-clock coalescence and supercritical contrast

For each nonzero integer $h$, take Haar $x\in\mathbb Z_2$ and $y=x+h$. At time $s\ge0$ put $x_s=T^s(x)$, $y_s=T^s(y)$, $\Delta_s=o_s(y)-o_s(x)$, and
$$u_s=3^{\max(0,\Delta_s)}x_s-3^{\max(0,-\Delta_s)}y_s.$$
The pair $(u_s,\Delta_s)$ is a time-homogeneous integer Markov chain started at $(-h,0)$ and its probability of absorption at $(0,0)$ by time $m$ equals $\delta_h(m)$. There is an effective absolute $C_{\mathrm{self}}>0$ such that for all such $h$ and $m\ge1$,
$$1-\delta_h(m)\le C_{\mathrm{self}}\left(m^{-1/5}+\log(2+|h|)m^{-2/5}\right).$$
For odd $a\ge1$, the $s$-moment multiplier of the common-parity homogeneous update is $(1+a^s)/2^{1+s}$ and its derivative at $s=0$ is $\frac12\log(a/4)$. The finite-depth probabilities for $a=3,5,7$ in Section 6 give a contrast across this drift threshold. For all subcritical canonical maps $T_{\ell,a}$, meaning $a^{\ell-1}<\ell^\ell$, the sharper rate from [5] (Theorem 2.11) and [7] (Theorem 13.19) is
$$1-\delta_h^{(\ell,a)}(m)\le\min\left(1,C_{\ell,a}\sqrt{\frac{1+\log(2+|h|)}{m+1}}\right).$$

### Theorem 2. Transfer, operator contraction and Fourier savings

For $j\ge0$ let $\mathcal L_z^m$ send the Fourier coefficients of $f$ supported on the odd frequencies modulo $2^{j+1}$ to those of $e(zo_m) f\circ T^m$ modulo $2^{j+m+1}$. Let $S_m=\sum_{s=0}^m\sqrt{\binom ms2^{-m}}$, with $S_0=1$. For $m\ge1$ and $0<\varepsilon\le1$ define
$$
T_m(\varepsilon)=\min\left\{S_m,\inf_{K\in\mathbb Z_{\ge1}}
  \left[\sqrt{2K+2}\sqrt{\varepsilon}+\frac{m+1}{K m^{1/4}}e^{-K^2/(m+1)}\right]\right\},
\qquad T_m(0)=0 .
$$
Split the output into $S_{\mathrm{high}}=\{\xi:\|\xi/2^{j+m+1}\|_{\mathbb R/\mathbb Z}\ge 2/H\}$ and its complement $S_{\mathrm{low}}$, with coordinate projections $P_{\mathrm{high}}$ and $P_{\mathrm{low}}$. For every $j,z,m,H$ as above,
$$
\|P_{\mathrm{low}}\mathcal L_z^m\|_{1\to1}\le\sqrt{5/H}S_m2^{m/2},\quad
\|\mathcal L_z^m\|_{1\to1}\le S_m2^{m/2},\quad
\|P_{\mathrm{high}}\mathcal L_z^m\|_{2\to2}\le\sqrt{\tfrac{32}{15}(1-\bar\delta_H(m))}.
$$
The single-fiber high-frequency bound is
$$
\|P_{\mathrm{high}}\mathcal L_z^m\|_{1\to1}
\le \sqrt{\tfrac{32}{15}}\,T_m(1-\bar\delta_H(m))\,2^{m/2}.
$$
Here $S_m\le(5/2)m^{1/4}$. For every $1<p<2$ the normalized operator obeys
$$
\left(\frac{\|\mathcal L_z^m\|_{p\to p}}{2^{m(1/p-1/2)}}\right)^p
\le \left(\frac{\sqrt5 S_m}{\sqrt H}\right)^{2-p}
+ \left(\tfrac{32}{15}\right)^{p/2}
 T_m(1-\bar\delta_H(m))^{2-p}(1-\bar\delta_H(m))^{p-1}.
$$
Replacing $T_m(1-\bar\delta_H(m))$ by $S_m$ gives a coarse fiber bound. For each $10/7<p<2$ the self-contained rate gives effective $m_0\ge1,\eta>0$ with $\|\mathcal L_z^{m_0}\|_{p\to p}\le2^{m_0(1/p-1/2-\eta)}$ uniformly in $j,z$. The square-root input of [5] and [7] extends this direct operator conclusion to every $1<p<2$, including $p=4/3$. At $p=1$ the fiber factor $m^{1/4}$ and the square-root-rate amplitude $m^{-1/4}$ cancel up to logarithmic factors, making $p=1$ the exact critical exponent of this single-fiber estimate.

For every $1\le p<2$ there is an effective $\eta(p)>0$ for which $\|\widehat h_L|_k\|_p\ll_p 2^{k(1/p-1/2-\eta(p))}$ and $\|\widehat h_L\|_p\ll_p 2^{L(1/p-1/2-\eta(p))}$. The shell and full bounds hold for the multitime character $\prod_{i=1}^d e(z_i(o_{L_i}-o_{L_{i-1}}))$, with $0=L_0<\cdots<L_d=L$ and real $z_i$, at cost $O_{p,d}(1)$. For a nonzero endpoint frequency $2^{r-j-1}\omega\bmod 2^r$ of conductor $2^{j+1}$, the character $e(zo_L+\omega T^L/2^{j+1})$ has one shell $k=L+j+1$. If $p\le p_0$ for a fixed contracting $p_0$, its norm is $\ll_{p_0}2^{L(1/p-1/2-\eta(p_0))}2^{j(1/p-1/p_0)}$.

For every subcritical canonical $T_{\ell,a}$ the same direct contraction for $1<p<2$ holds on $V_j=\{f:\sum_{i=0}^{\ell-1} f(y+i\ell^j)=0\}$, with base $\ell$ in the reference growth factor. The full Fourier estimate is $\|\widehat h_L^{(\ell,a)}\|_p\ll_{\ell,a,p}\ell^{L(1/p-1/2-\eta_{\ell,a}(p))}$ for all $1\le p<2$, where $h_L^{(\ell,a)}$ counts nonzero branches.

### Theorem 3. Quadratic equidistribution, endpoint laws, Brownian limits and descent

Consider uniform positive samples $n^2\le X$ with $n$ odd, or the values $P(n)\ge1$ for $1\le n\le\sqrt{X/A}$. Let $\nu$ denote the law on $\mathbb Z_2$ of $n^2$ for Haar odd $n$ or the pushforward $P_* \mu_2$, respectively, and write $t=0$ for the squares. For $w_\Delta$ a smooth trapezoidal weight supported on $[1/2,1]$ with transition width $0<\Delta\le1/16$ (defined in Section 5), let $\mu_{w_\Delta,X}^{(P)}$ be the normalized weighted input measure. For $t+4\le k\le L$ and $2^k\le\Delta^2 X^{1-2\varepsilon}$,
$$\|(\widehat\mu_{w_\Delta,X}^{(P)}-\widehat\nu)|_k\|_4\ll_{P,\varepsilon}\left(\frac{2^k}{\Delta^2X}\right)^{1/4} X^\varepsilon.$$
For odd squares the subtraction vanishes on these shells. For general quadratics the exact complete Gauss sum formulas and their phase separation are in Section 5.

Fix a self-contained $\eta_0=\eta(4/3)$ from Theorem 2 with $0<\eta_0\le1/16$. Put $\delta_0=\eta_0/[2(1-2\eta_0)]$. For every $0<\delta<\delta_0$ there are effective $c_1,c_2>0$ such that if $L\ge t+3$ and $2^L\le X^{1/2+\delta}$, the empirical law of $o_L$ differs in TV from its $\nu$ law by $O_{P,\delta}(X^{-c_1})$. The same TV bound with possibly smaller $c_1$ holds for $(o_L,T^L\bmod 2^r)$ and its $\nu$ law whenever $2^r\le X^{c_2}$. For odd squares the model is $\big(2+\mathrm{Bin}(L-3,1/2)\big)\otimes\mathrm{Unif}(\mathbb Z/2^r\mathbb Z)$. For general quadratics the TV distance of the $\nu$ law from the product of its odd-count marginal and the uniform endpoint law is $O_P(2^{-L/2})$. Multitime counts with a fixed number of blocks have a power-saving TV comparison to the corresponding $\nu$ law.

If also $L\to\infty$, the linearly interpolated process with mesh values $(o_i-i/2)/(\sqrt L/2)$ at $i/L$ converges in $C([0,1])$ to standard Brownian motion. At $L=\lfloor(1/2+\delta)\log_2 X\rfloor$ and any $\varepsilon>0$, the proportion of inputs $x$ with $T^L(x)>x^{1-(1/2+\delta)\gamma_*+\varepsilon}$ is $O_{P,\delta,\varepsilon}(X^{-c_4})$ for some effective $c_4>0$.

### Theorem 4. Powerful integers

Let $\mathcal F_2(X)$ be the positive integers at most $X$ in which each prime exponent is at least two. Define the reference law $\nu_{\mathrm{pow}}$ by sampling independently $e\in\{0,2,3,\dots\}$ with probability proportional to $2^{-e/2}$, an odd squarefree positive integer $v$ with probability proportional to $v^{-3/2}$, and Haar $U\in1+8\mathbb Z_2$, and taking $2^e v^3 U$. The odd model fixes $e=0$. For every $\delta,L,r$ as in Theorem 3 with $t=0$ and possibly smaller $c_2$, the same power-saving TV comparisons to this model, functional Brownian limit and descent conclusion hold on both powerful ensembles. The odd model has exact uniform endpoint independence for $L\ge3$. The full model has TV distance $O(2^{-L/2})$ from the product of its odd-count marginal and the uniform endpoint law.

### Theorem 5. Thin-set transfer

Let $q=2^L$, let $\mathcal A$ be a nonempty subset of $\mathbb Z/q\mathbb Z$, and let $E_4(\mathcal A)$ count its ordered solutions of $x_1+x_2=x_3+x_4\bmod q$. Set $E_4^{\mathrm{ex}}(\mathcal A)=E_4(\mathcal A)-|\mathcal A|^4/q$. For $\eta_0=\eta(4/3)$ and $\eta_1=\eta(1)$ of Theorem 2,
$$
\mathrm{TV}(\mathcal L_{\mathcal A}(o_L),\mathrm{Bin}(L,1/2))
\ll (L+1)\frac{q^{1/2-\eta_0}(E_4^{\mathrm{ex}}(\mathcal A))^{1/4}}{|\mathcal A|}.
$$
For any probability measure $\mu$ on $\mathbb Z/q\mathbb Z$,
$$
\mathrm{TV}(\mathcal L_\mu(o_L),\mathrm{Bin}(L,1/2))\ll (L+1)q^{1/2-\eta_1}\max_{\xi\ne0}|\widehat\mu(\xi)|.
$$
For a fixed residue model modulo $2^{k_0}$, replace the uniform law by the lift $\nu$ uniform within each model residue class, and use the two bounds $(L+1)q^{1/4-\eta_0}\|\widehat{\mu-\nu}\|_4$ and $(L+1)q^{1/2-\eta_1}\|\widehat{\mu-\nu}\|_\infty$, up to effective constants. Both estimates have effective constants.

### Proposition 6. Synchronous lock on cylinders

Let $t_1,t_2\le m$ and $h,r\in\mathbb Z$. On $r+2^m\mathbb Z_2$ the counts $o_1=o_{t_1}(x)$ and $o_2=o_{t_2}(x+h)$ are fixed. A positive-measure set of equalities $T^{t_1}(x)=T^{t_2}(x+h)$ exists exactly when $(t_1,o_1)=(t_2,o_2)$ and the two maps agree at $r$. In that case the equality holds on the entire cylinder. Unequal clocks meet at most once on the cylinder.

## 3. Proof of Theorem 1 and Proposition 6

### 3.1. Cylinder arithmetic and the exact chain

On each cylinder modulo $2^s$ the first $s$ parity digits are fixed, and $T^s(b+2^s v)=T^s(b)+3^{o_s(b)}v$. Inductively this follows from applying the affine branch prescribed by the next digit. The odd unit multiplying $v$ gives an equiprobable next digit under Haar measure. It also proves the parity-word bijection on residues and the conditional independence of all later parity digits once a prefix cylinder is fixed. Shifting the starting point by $h$ gives the same affine rule, using the integer representative $b+h$. Both terms in $u_s$ then have the same coefficient of $v$, so their difference is an integer constant on that cylinder.

Write $D=\Delta_s$, $u=u_s$, and let $\alpha,\alpha'$ be the next parities of $x_s,y_s$. They obey $\alpha'\equiv \alpha+u\bmod2$. Substitution of $(3^\alpha x_s+\alpha)/2$ and $(3^{\alpha'} y_s+\alpha')/2$ gives the following two equally likely successors, ordered by $\alpha=0,1$:
$$
\begin{array}{c|cc}
 u\ \mathrm{even} &(u/2,D)&((3u+\operatorname{sgn}(D)(3^{|D|}-1))/2,D)\\
 u\ \mathrm{odd},\ D=0 &((3u-1)/2,1)&((3u+1)/2,-1)\\
 u\ \mathrm{odd},\ D>0 &((3u-1)/2,D+1)&((u+3^{D-1})/2,D-1)\\
 u\ \mathrm{odd},\ D<0 &((u-3^{-D-1})/2,D+1)&((3u+1)/2,D-1).
\end{array}
$$
The equality of both endpoint and count is equivalent to reaching $(0,0)$, which maps to itself. For Proposition 6 the affine slopes are $3^{o_i}/2^{t_i}$. Unique factorization makes equal slopes equivalent to equal clocks and counts. The difference of two affine maps either vanishes identically, is a nonzero constant, or vanishes at a single point. Haar measure of a point is zero.

### 3.2. Drift, holding and return visits

Put $\beta=19/20$, $\rho=981/1000$, $C_0=2/5$, $C_1=1/2$ and $V(u,D)=\sqrt{|u|/3^{|D|}}\beta^{|D|}$. The inequality $\sqrt{|x+y|}\le\sqrt{|x|}+\sqrt{|y|}$ gives the following mean multipliers and additive upper bounds, with $d=|D|$:
$$
\begin{array}{c|cc}
 &\text{multiplier}&\text{additive upper bound}\\
u\text{ even},\ d=0 & (1+\sqrt3)/(2\sqrt2)&0\\
u\text{ even},\ d>0 &(1+\sqrt3)/(2\sqrt2)&\beta^d/(2\sqrt2)\\
u\text{ odd},\ d=0 &\beta/\sqrt2&\beta/\sqrt6\\
u\text{ odd},\ d>0 &(\beta+\sqrt3/\beta)/(2\sqrt2)&
\beta^d(\beta/3+1/\beta)/(2\sqrt2).
\end{array}
$$
In the last row the outward branch increases $d$ and has offset of size $1/2$ in $u$. The inward branch has offset $3^{d-1}/2$. Dividing these by the respective $3^{d+1}$ and $3^{d-1}$ yields the displayed bounds. The multipliers are at most $\rho$, and the additive column is at most $C_0\mathbf1_{\{D=0,\ u\ {\rm odd}\}}+C_1\beta^d\mathbf1_{\{d>0\}}$. These comparisons follow by squaring positive rationals or using $1414213/10^6<\sqrt2$, $\sqrt3<1732051/10^6$ and $2449489/10^6<\sqrt6$. At $t_0=\lceil\log(\sqrt{|h|})/\log(1/\rho)\rceil$, iteration gives $\mathbb E V_{t_0}\le1+1/[2(1-\rho)]$ and $|\Delta_{t_0}|\le t_0$. If $t_0>m/2$, then $1\ll\log(2+|h|)/m$ and the claimed bound follows.

When $d>0$, even steps with $v_2(u)<v_2(3^d-1)$ reduce $v_2(u)$ by one. At or above the threshold, at least one even-branch update has valuation exactly $v_2(3^d-1)-1$, including for $u=0$ (of infinite valuation). Thus the expected number of even steps until an odd state is at most $w(d)=2+v_2(3^d-1)$. For odd $d$ the valuation is one. For even $d$, factor at each doubling, using $3^{2^r}+1\equiv2\bmod8$ for $r\ge1$ and $3+1=4$. This gives $v_2(3^d-1)=1+\mathbf1_{2\mid d}+\sum_{r\ge1}\mathbf1_{2^r\mid d}$.

Let $\tau_n$ be the time after $n$ odd-$u$ transitions since $t_0$, stopped at absorption, and let $Z_n$ count the odd-$u$ transitions from $\Delta=0$ up to that time. Extend the embedded walk independently after absorption. Its steps are independent symmetric signs by the transition table. Each visit to nonzero $d$ in this stopped walk has a real-time period of conditional mean at most $w(|d|)$ including the odd step: at or above $v=v_2(3^{|d|}-1)$ the expected time to fall to $v-1$ is at most two, and the remaining time to the odd state is $v-1$. Adding one odd step gives $v+2$.

The expected visits to $y>0$ from $x>0$ before hitting zero are $2\min(x,y)$. Indeed from below $y$ the probability of hitting it first is $x/y$ by the affine gambler's-ruin solution on $[0,y]$. From above $y$ the hit is almost sure by the same calculation on $[y,M]$ followed by $M\to\infty$. At $y$ the chance of no return before zero is $1/(2y)$, so the mean number from $y$ is $2y$. Reflection handles the negative half-line. An excursion starting with a step from zero has mean visits one to any specified nonzero site. Conditional on the state at $t_0$, truncating the first leg and excursions can only decrease these visit counts. At the start of each excursion the conditional expected full visit count is one, so counting all excursions initiated before the stopping time bounds the expectation of the truncated excursion contributions by their expected number. For the $d$-site occupation $L_n^{\rm stop}(d)$ in the embedded walk, this gives a conditional bound by $2\min(|d|,|\Delta_{t_0}|)+\mathbb E[Z_n\mid u_{t_0},\Delta_{t_0}]$.

Set $C_2=2\sum_{d\ge1}\beta^dw(d)$ and $C_3=4\sum_{d\ge1}d\beta^dw(d)$. Summing the geometric series and their derivatives gives
$$
C_2=2\left(\frac{3\beta}{1-\beta}+\frac{\beta^2}{1-\beta^2}+\sum_{r\ge1}\frac{\beta^{2^r}}{1-\beta^{2^r}}\right),\qquad
C_3=4\left(\frac{3\beta}{(1-\beta)^2}+\frac{2\beta^2}{(1-\beta^2)^2}+\sum_{r\ge1}\frac{2^r\beta^{2^r}}{(1-\beta^{2^r})^2}\right).
$$
Telescoping the drift up to $\tau_n$ yields
$$
(1-\rho)\mathbb E\sum_{s=t_0}^{\tau_n-1}V_s
 \le \mathbb EV_{t_0}+C_1C_3+(C_0+C_1C_2)\mathbb E Z_n.
$$
One can first telescope at $\tau_n\wedge M$ and then use monotone convergence and the conditional occupation bound. At zero discrepancy before absorption, $V_s\ge1$.

### 3.3. Reachability and the number of visits to zero

By symmetry take the two initial integer affine arms with gap $g=|u|$ and zero discrepancy. The case $g=0$ needs no steps. For $g=1$ the parity words $001$ and $100$ yield $(3x+4)/8$ and $(3(x+1)+1)/8$ respectively. They are feasible, from the lower input $x\equiv4\bmod8$. For even $g>0$ take two even branches in the same step, leaving gap $g/2$. For $g\equiv1\bmod4$ and $g>1$, take first-arm word $10$ and second-arm word $01$. The maps on the two arms give gap $(3g+1)/4$. For $g\equiv3\bmod4$, take first-arm word $01$ and second-arm word $10$, yielding $(3g-1)/4$. In each two-step choice the parities of the arms are opposite at both steps since the intermediate scaled difference is odd. Each two-step procedure restores discrepancy zero. Every prescribed first-arm digit is allowed by the fair transition rule. The smaller gap $g'$ in each case obeys $g'+2\le(7/8)(g+2)$ for odd $g\ge3$, and $g/2+2\le(3/4)(g+2)$ for even $g\ge2$. Since $(8/7)^{11} > 4$ (as $8^{11} = 8{,}589{,}934{,}592 > 7{,}909{,}306{,}972 = 4\cdot 7^{11}$) and $(4/3)^{11} > 2$, strong induction gives length at most $11\log_2(g+2)+3$.

Choose integer $K_0$ with $2(C_0 + C_1 C_2) = 2C_0 + C_2 < (1 - \rho)\sqrt{K_0}$. Take $L_{K_0}$ an integer upper bound for the canonical length on $[0,K_0]$. Select the first unabsorbed visit to $\{|u|\le K_0,\Delta=0\}$, then the next visit at least $L_{K_0}$ steps later and so on. At each such stopping time the conditional chance of absorption in the next $L_{K_0}$ steps is at least $2^{-L_{K_0}}$. The expected number of selected visits is at most $2^{L_{K_0}}$ by the geometric tail. Each selection covers at most $L_{K_0}$ visits, giving the bound $L_{K_0}2^{L_{K_0}}$ on the expected count of all such visits. For the other zero-discrepancy visits, each contributes more than $\sqrt{K_0}$ to the drift sum. Consequently
$$
\mathbb E Z_n\le L_{K_0}2^{L_{K_0}}+
  \frac{\mathbb E V_{t_0}+C_1C_3}{(1-\rho)\sqrt{K_0}}+\tfrac12\mathbb E Z_n.
$$
This bounds $\mathbb E Z_\infty$ by an effective constant $C_*$ independent of $h,m$. The drift inequality then also bounds the expected total real-time zero-discrepancy occupation by an effective absolute constant.

### 3.4. Real time and the absorption tail

Let $S_i$ be the extended symmetric walk started at any possible $\Delta_{t_0}$. For an even modulus $q=2^r$, the probability $q\mid S_i$ is zero when parity is incompatible. Otherwise Fourier inversion and $|\cos \theta|\le e^{-\theta^2/2}$ for $|\theta|\le\pi/2$ bound it, for $i\ge1$, by
$$\frac2q+\frac4q\sum_{l=1}^{\lfloor q/4\rfloor}e^{-2\pi^2 i l^2/q^2}\le\frac2q+\sqrt{\frac{2}{\pi i}}.$$
Here the Gaussian integral bounds the decreasing sum, and the cosine inequality follows by integrating $\tan\theta\ge\theta$ on $[0,\pi/2)$. Among $1,\dots,n-1$ at most $n/2$ indices are parity compatible. The $i=0$ term costs at most one, and $\sum_{i=1}^{n-1}i^{-1/2}\le2\sqrt n$. Summing over $r\le R=\lfloor\log_2(t_0+n)\rfloor$ gives at most $n+(1+\sqrt{2\pi n})R$. The nonzero-discrepancy periods therefore have expected total duration at most $5n+(1+\sqrt{2\pi n})R$, using $w(d)\le4+\sum_{r\le R}\mathbf1_{2^r\mid d}$. Adding the bounded zero-discrepancy occupation gives $\mathbb E(\tau_n-t_0)\le6n+O(\sqrt n\log(t_0+n)+1)$.

For a walk started at distance $x$ from zero, reflection at the first hit bounds survival for $b$ steps by the probability the unrestricted walk lands in an interval of length $2x$ containing $x$ admissible parity points. The largest unrestricted point mass is $\le b^{-1/2}$ for $b\ge1$ by the central binomial estimate below. Thus absence of any zero in the first $\lceil n/2\rceil$ embedded steps has probability at most $t_0/\sqrt{n/2}$.

Here is the local time estimate at zero. Count visits after time zero through $2N$ by $L_{2N}(0)$. The generating function of the first return time in units of two steps is $F(z)=1-\sqrt{1-z}$, by renewal and $\sum_{N\ge0}\binom{2N}{N}4^{-N}z^N=(1-z)^{-1/2}$. Successive returns are independent by the fresh increments at a return. The coefficient of $z^N$ in $F(z)^j/\sqrt{1-z}$ gives $\mathbb P(L_{2N}(0)=j)$. This equals $\binom{2N-j}{N}2^{-(2N-j)}$ for $j\le N$. To see it, differentiate $F^{j+1}$ and use $F=z/(2-F)$. The coefficient identity $[z^M]F^b=(b/M)[w^{M-b}](2-w)^{-M}$ follows by changing variables $z=w(2-w)$ in the formal coefficient residue after differentiating $F^b$. Taking $M=N+1,b=j+1$ gives the formula. The ratio at successive $j$ is $2(N-j)/(2N-j)\le1$. The peak at $j=0$ is at most $(\pi N)^{-1/2}$ by Robbins [12]. Hence $\mathbb P(L_{2N}(0)\le r)\le(r+1)/\sqrt{\pi N}$.

On survival to the $n$th embedded step, every zero visit before that step contributes an odd departure counted by $Z_n$. If the first hit of zero occurs by $\lceil n/2\rceil$, at least $\lfloor n/8\rfloor$ pairs of steps remain before that last index for $n\ge16$. The preceding local time bound and Markov's inequality for $Z_n$ bound the remaining survival probability by $O((r+1)n^{-1/2}+C_*/r)$ for $r\ge1$. Take $r=\lceil\sqrt{C_*+1}\,n^{1/4}\rceil$. Use $n=\lfloor m^{4/5}\rfloor$ and add $\mathbb P(\tau_n>m)\le\mathbb E(\tau_n-t_0)/(m-t_0)$. Since $t_0\le m/2$, the logarithmic term in the time bound contributes $O(m^{-3/5}\log(2m))=O(m^{-1/5})$. The first-hit term contributes $O(\log(2+|h|)m^{-2/5})$. Adjusting the constant for small $m$ proves the rate.

For odd multiplier $a$, the common-parity homogeneous branch factors are $1/2$ and $a/2$ with equal weights. Averaging their $s$th powers and differentiating gives the stated multiplier and threshold. This is a drift comparison. The infinite-time sharper deficit for the subcritical canonical maps is the external theorem of Leen [5] for $(2,3)$ and Petojević–Tamura [7] in general.

## 4. Proof of Theorem 2

### 4.1. Fibers and coalescence

Write $q_0=2^{j+1}$ and $q=2^mq_0$. Apply the operator to a Fourier basis column $\delta_\eta$, with $\eta$ odd modulo $q_0$. For $x=2^m v+b$, summation over $v\bmod q_0$ gives the exact column
$$
(\mathcal L_z^m\delta_\eta)(\xi)
=2^{-m}\sum_{b=0}^{2^m-1}\mathbf1_{\xi\equiv\eta3^{o_m(b)}\bmod q_0}\,
 e(zo_m(b)+\eta T^m(b)/q_0-\xi b/q).
$$
Let $c_{s,\eta}(\xi)$ be the count-$s$ column with the constant phase $e(zs)$ factored out, so the full column is $\sum_{s=0}^m e(zs)c_{s,\eta}(\xi)$. It is the exact normalized DFT on $\mathbb Z/q\mathbb Z$ of
$$g_{s,\eta}(x)=\mathbf1_{o_m(x)=s}\, e(\eta T^m(x)/q_0).$$
In fact a shift by $q$ preserves the count and increases the endpoint by $3^{o_m(x)}q_0$. The displayed column formula shows that $c_{s,\eta}$ is supported on the $2^m$ lifts of $\eta 3^s$ modulo $q_0$, and there is a length-$2^m$ DFT on each such fiber. The column contribution for count $s$ has counting $\ell^2$ norm $\sqrt{\binom ms2^{-m}}$ by Parseval over the frequencies lifting $\eta3^s\bmod q_0$. The $\ell^1$ norm for that count is at most its $\ell^2$ norm times the square root of the number of selected lifts. This number is $2^m$ for the full set and at most $1+4\cdot2^m/H\le5\cdot2^m/H$ for the low arc. Summing in $s$ gives both $\ell^1$ bounds. The affine cylinder rule also gives $\|e(zo_m)f\circ T^m\|_2=\|f\|_2$ by averaging over $v$. The output has only odd frequencies and the argument includes $j=0$.

For the binomial sum, Robbins [12] bounds the peak probability at $m=2n$ by $(\pi n)^{-1/2}$ since $1/(24n)<2/(12n+1)$. At $2n+1$ the peak is equal to the peak at $2n+2$ by the factorial formula. For successive ratios outward from a peak apply $(1-x)/(1+x)\le e^{-2x}$. At step $i$ the value is $x=(i-1/2)/(n+1/2)$ for $2n$, and $x=i/(n+1)$ for $2n+1$. At distance $d$ from the nearest peak the probability is at most the peak times $e^{-2d^2/(m+1)}$. Taking square roots and comparing each decreasing half Gaussian sum to its integral gives
$$S_m\le (2/(\pi m))^{1/4}(2+\sqrt{\pi(m+1)}).$$
For $m\ge16$ use $2/\sqrt m\le1/2$, $3<\pi<22/7$ and $(22/7)(1+1/16)<4$. For $1\le m\le15$ the inequality follows already from $S_m\le\sqrt{m+1}$ and $(m+1)^2<(5/2)^4m$. This also gives the binomial point-mass bound used in Section 3.

Put $g=e(zo_m)f\circ T^m$ and $D_H(\theta)=H^{-1}\sum_{u=0}^{H-1}e(u\theta)$. Then
$$
\begin{aligned}
\sum_{\xi}(1-|D_H(\xi/q)|^2)|\widehat g(\xi)|^2
 &= H^{-2}\sum_{h=1}^{H-1}(H-h)\,\mathbb E_x|g(x)-g(x+h)|^2 \\
 &\le 4 H^{-2}\sum_{h=1}^{H-1}(H-h)(1-\delta_h(m))\|f\|_2^2\\
 &\le 2(1-\bar\delta_H(m))\|f\|_2^2 .
\end{aligned}
$$
The equality expands the square of the cyclic average and applies Parseval. Each complete balanced cylinder modulo $2^m$ has exactly zero difference, because the two affine maps agree and the twists coincide. Reducing a shifted integer representative modulo $q$ changes its endpoint by a multiple of $q_0$ and preserves its count, so cyclic wrap-around contributes zero error. On every other cylinder both endpoint maps are permutations of the $q_0$ residues, so the average difference squared is at most $4\|f\|_2^2$. The geometric-series formula gives $|D_H|\le[H|\sin(\pi\theta)|]^{-1}\le1/4$ on the high arc by concavity of $\sin$ on $[0,\pi/2]$. Restricting to that arc proves the high $\ell^2$ bound.

Apply the same cyclic Parseval identity to the single fiber $g_{s,\eta}$. Write $\mathrm{Coal}_m(b,b+h)$ for equality of both endpoints and counts at time $m$, evaluated on the integer representatives $b,b+h$. Define
$$
\begin{aligned}
q_s(m,H)=H^{-2}\sum_{h=1}^{H-1}(H-h)\big[&
 \mathbb P_{b\bmod 2^m}(\neg\mathrm{Coal}_m(b,b+h),\,o_m(b)=s)\\
 &+\mathbb P_{b\bmod 2^m}(\neg\mathrm{Coal}_m(b,b+h),\,o_m(b+h)=s)\big].
\end{aligned}
$$
The cylinder rule makes these events independent of the representative of $b$. On balanced cylinders the two values of $g_{s,\eta}$ agree, also across the cyclic boundary by $q$-periodicity. On other cylinders use $|A-B|^2\le2(|A|^2+|B|^2)$, where $|g_{s,\eta}(x)|^2=\mathbf1_{o_m(x)=s}$. Thus
$$
\sum_{\xi\bmod q}(1-|D_H(\xi/q)|^2)|c_{s,\eta}(\xi)|^2
= H^{-2}\sum_{h=1}^{H-1}(H-h)\,\mathbb E_{x\bmod q}|g_{s,\eta}(x)-g_{s,\eta}(x+h)|^2
\le 2q_s(m,H).
$$
With $p_s=\binom ms2^{-m}$, translation by $h$ permutes the residues modulo $2^m$, so each marginal count has mass $p_s$. Summing the defining weights gives
$$
0\le q_s(m,H)\le \frac{H-1}{H}p_s,\qquad
\sum_{s=0}^m q_s(m,H)=\frac{H-1}{H}(1-\bar\delta_H(m))\le\varepsilon,
\qquad \varepsilon=1-\bar\delta_H(m).
$$
On $S_{\mathrm{high}}$ the multiplier $1-|D_H|^2$ is at least $15/16$, so $\sum_{\xi\in S_{\mathrm{high}}}|c_{s,\eta}(\xi)|^2\le(32/15)q_s(m,H)$. Cauchy–Schwarz over the $2^m$ lifts and the triangle inequality over $s$ give
$$
\|P_{\mathrm{high}}\mathcal L_z^m\delta_\eta\|_1
\le 2^{m/2}\sqrt{32/15}\sum_{s=0}^m\sqrt{q_s(m,H)}.
$$
The $\ell^1\to\ell^1$ norm is the maximum column norm. The last sum is zero if $\varepsilon=0$ and is at most $S_m$ for every $\varepsilon$. For integer $K\ge1$, let $I_K$ be the indices at distance at most $K$ from the nearest binomial peak. There are at most $2K+2$ such indices, so Cauchy–Schwarz bounds their contribution by $\sqrt{2K+2}\sqrt{\varepsilon}$. Outside $I_K$ the distance $d$ is at least $K+1$. At most two indices have each distance, and the Robbins–Gaussian estimate above gives $\sqrt{q_s(m,H)}\le\sqrt{p_s}\le(2/(\pi m))^{1/4}e^{-d^2/(m+1)}<m^{-1/4}e^{-d^2/(m+1)}$. Therefore
$$
\sum_{s\notin I_K}\sqrt{q_s(m,H)}
\le 2m^{-1/4}\sum_{d=K+1}^\infty e^{-d^2/(m+1)}
\le 2m^{-1/4}\int_K^\infty e^{-x^2/(m+1)}\,dx
\le \frac{m+1}{K m^{1/4}}e^{-K^2/(m+1)}.
$$
For the last step, bound the integrand by $(x/K)e^{-x^2/(m+1)}$ and integrate. Taking the infimum over $K$ and the minimum with $S_m$ proves $\sum_s\sqrt{q_s(m,H)}\le T_m(\varepsilon)$.

### 4.2. Interpolation and shells

Apply Riesz–Thorin [11] (Theorem 1.3.4) to each projected operator with $\ell^1$ weight $\theta=2/p-1$ and $\ell^2$ weight $1-\theta$. The low projection has $\ell^2$ norm at most one by the isometry. The two supports are disjoint, so their output $p$th powers add. Dividing by $2^{m(1-p/2)}$ gives the inequality of Theorem 2. Bounding the high projection at the $\ell^1$ endpoint by $\|\mathcal L_z^m\|_{1\to1}$ gives the disjoint certificate of Section 6. Summing the two projected operator norms gives the triangle certificate there.

Uniformly for $m\ge1$ and $0<\varepsilon\le1$,
$$T_m(\varepsilon)\ll m^{1/4}(1+\log(1/\varepsilon))^{1/4}\sqrt{\varepsilon}.$$
For $\varepsilon>1/2$, use $T_m(\varepsilon)\le S_m\le (5/2)m^{1/4}<4m^{1/4}\sqrt{\varepsilon}$. For $\varepsilon\le1/2$ write $L_\varepsilon=\log(1/\varepsilon)$ and take $K=\lceil\sqrt{(m+1)L_\varepsilon/2}\rceil$. Then $e^{-K^2/(m+1)}\le\sqrt{\varepsilon}$, the central coefficient is $O(m^{1/4}(1+L_\varepsilon)^{1/4})$, and $(m+1)/(K m^{1/4})=O(m^{1/4})$ since $L_\varepsilon\ge\log 2$. This proves the bound.

Set $H=m^2$ for sufficiently large $m$. The low term tends to zero for $p<2$. The high term is
$$O\big(m^{(2-p)/4}(1+\log(1/\varepsilon))^{(2-p)/4}\varepsilon^{p/2}\big).$$
The $\varepsilon$-dependent factor is increasing on $(0,1]$ for $1\le p<2$, since its logarithmic derivative with respect to $\log\varepsilon$ is $p/2-(2-p)/(4(1+\log(1/\varepsilon)))>0$. It vanishes at $\varepsilon=0$. The self-contained upper envelope is $O(m^{-1/5}+\log(2+H)m^{-2/5})=O(m^{-1/5})$. Substituting a constant multiple of $m^{-1/5}$ gives the power $(2-p)/4-p/10=(10-7p)/20$, with a logarithmic factor, which tends to zero for $10/7<p<2$. The external upper envelope is a constant multiple of $m^{-1/2}(1+\log(2+H))^{1/2}$. Substituting it gives the power $(2-p)/4-p/4=(1-p)/2$, with logarithmic factors, which tends to zero for every $1<p<2$. At $p=1$ the polynomial factors are $m^{1/4}$ and $m^{-1/4}$ and the resulting bound carries the factor $(\log m)^{1/4}(\log H)^{1/4}$. This is the exact single-fiber critical exponent in the power of $m$. Choosing $m_0$ so the right-hand side is at most $2^{-p}$ gives an effective saving. Section 6 gives explicit certificates including $p_0=4/3$ under the square-root input.

Let $c_s=(1+e(z_s))/2$ and $b_s=(1-e(z_s))/2$ for the phase in step $s$ of the character. One step applied to a constant produces constant coefficient $c_s$ and odd coefficient $b_s$. Applying earlier steps to that odd part stays in the odd-frequency subspace at each new level by the column identity. To compute shell $k$ at total depth $L$, first average the last $L-k$ steps over their parity digits conditional on the first $k$ digits. This multiplies by the product of the corresponding $c_s$. Then only the odd part of the $k$th step contributes to shell $k$: its constant part depends on the first $k-1$ parities and is supported on lower shells. For a fixed phase this yields
$$\widehat h_L|_k=\left(\frac{1+e(z)}2\right)^{L-k}
\frac{1-e(z)}2\,\mathcal L_z^{k-1}\delta_1.$$
For each run of constant phase take full blocks of length $m_0$ followed by a remainder $a_r<m_0$. Interpolation of the whole operator bounds the remainder by $S_{a_r}^{2/p_0-1}2^{a_r(1/p_0-1/2)}$, including the identity at zero. Thus all the remainder losses are bounded by a constant to the power $d$ for $d$ runs. Each shell estimate at $p_0$ descends to $p\le p_0$ by Hölder on $2^{k-1}$ frequencies with the full saving. It ascends to $p>p_0$ by log convexity with the Parseval bound one, giving saving $\eta(p_0)(1/p-1/2)/(1/p_0-1/2)$. Choose the saving strictly below the trivial growth exponent, then sum the geometric series in shell $p$th powers, including the constant coefficient of absolute value at most one. For the endpoint character start with $\delta_\omega$ on level $j$ and apply $L$ steps, which never leaves the odd frequencies of the level. Hölder now counts $2^{L+j}$ terms and gives the stated factor. Phase switches cost the same bounded remainder factors also in this argument.

### 4.3. Canonical maps in base $\ell$

The branch-word cylinder rule is $T_{\ell,a}^m(b+\ell^m v)=T_{\ell,a}^m(b)+a^s v$, with $s$ the nonzero branch count. The coefficient is a unit modulo $\ell$ and the $\ell$ branch digits are independent uniform digits under Haar probability. The normalized Fourier transform of $V_j$ is supported on indices not divisible by $\ell$ because the sum over the $\ell$ shifts kills exactly these basis vectors. The column proof above with $2^m,3^s$ replaced by $\ell^m,a^s$ applies to every such column, even when $\ell$ is composite. The number of words with count $s$ is $\binom ms(\ell-1)^s$. Thus the two $\ell^1$ bounds hold with $S_m^{(\ell)}=\sum_s \sqrt{\binom ms p_\ell^s(1-p_\ell)^{m-s}}$, $p_\ell=1-1/\ell$, and $\ell^{m/2}$.

For completeness, let $s_*$ be a mode of this binomial probability. Its successive ratio is $R(s)=p_\ell(m-s)/[(1-p_\ell)(s+1)]$, giving $|s_*-p_\ell m|\le1$. Robbins's inequalities at the peak give an upper bound $O_\ell(m^{-1/2})$ since both $s_*$ and $m-s_*$ are comparable to $m$ for $m\gg_\ell1$, and the exponential factor is at most one. The last assertion follows from $\log x\le x-1$ for the two factors $(p_\ell m/s_*)^{s_*}$ and $((1-p_\ell)m/(m-s_*))^{m-s_*}$. Between any consecutive admissible ratios, $\log R(s+1)-\log R(s)\le-1/(m+1)$ by $\log(1-x)\le-x$. Thus the mass at distance $d$ from the mode is $\ll_\ell m^{-1/2}\exp(-d(d-1)/(2(m+1)))$. Taking square roots and integrating a decreasing Gaussian gives $S_m^{(\ell)}\ll_\ell m^{1/4}$, with small $m$ covered by enlarging the constant. On $\mathbb Z/\ell^m q_0\mathbb Z$, where $q_0=\ell^{j+1}$, the count-$s$ column with its phase factored out is the normalized DFT of $\mathbf1_{o_m^{(\ell)}(x)=s}e(\eta T_{\ell,a}^m(x)/q_0)$, supported on the $\ell^m$ lifts of $\eta a^s\bmod q_0$. A shift by $\ell^m q_0$ preserves the count and changes the endpoint by $a^s q_0$. Thus the cyclic Parseval identities in Section 4.1 apply, with exact cancellation on balanced cylinders and zero wrap-around error. Define $q_s^{(\ell,a)}$ by the same weighted two events using residues modulo $\ell^m$. Translation gives $0\le q_s^{(\ell,a)}\le p_s^{(\ell)}=\binom ms p_\ell^s(1-p_\ell)^{m-s}$, and summing gives $\sum_s q_s^{(\ell,a)}=(H-1)(1-\bar\delta_H^{(\ell,a)}(m))/H$. The high $\ell^2$ bound is the same, and Cauchy–Schwarz on each fiber bounds the high $\ell^1$ norm by $\sqrt{32/15}\,\ell^{m/2}\sum_s\sqrt{q_s^{(\ell,a)}}$.

For $\varepsilon=1-\bar\delta_H^{(\ell,a)}(m)>0$, use a window of radius $K$ about $s_*$. The central contribution is at most $\sqrt{2K+1}\sqrt{\varepsilon}$. Outside it, $d(d-1)\ge(d-1)^2$ gives a tail at most
$$
C_\ell m^{-1/4}\sum_{d=K+1}^\infty e^{-(d-1)^2/(4(m+1))}
\le \frac{2C_\ell(m+1)}{(K-1)m^{1/4}} e^{-(K-1)^2/(4(m+1))}\qquad(K\ge2),
$$
where the constant includes both sides of the window. The inequality integrates the decreasing Gaussian from $K-1$ using the same tail estimate as in Section 4.1. Let $T_m^{(\ell)}(\varepsilon)$ be the minimum of $S_m^{(\ell)}$ and the infimum of the central-plus-tail bound over integers $K\ge2$, and set $T_m^{(\ell)}(0)=0$. For $0<\varepsilon\le1/2$ take $K=1+\lceil\sqrt{2(m+1)\log(1/\varepsilon)}\rceil$ to obtain
$$
T_m^{(\ell)}(\varepsilon)\ll_\ell m^{1/4}(1+\log(1/\varepsilon))^{1/4}\sqrt{\varepsilon}.
$$
For $\varepsilon>1/2$ this follows from $S_m^{(\ell)}\ll_\ell m^{1/4}$. Interpolation as in Section 4.2 with $H=m^2$ and the square-root rate from [5] and [7] gives power $(1-p)/2$ in the high term up to logarithms, hence strict contraction for $1<p<2$. The one-step character decomposes into its mean on residue digits and a vector in $V_0$ of $\ell^2$ norm at most one. Conditional expectation and the same induction on shells give the shell formula with that vector in place of the binary odd seed. Its $\ell^{p_0}$ norm is bounded by $\ell^{1/p_0-1/2}$, and the support of each shell has at most $\ell^k$ terms. Iteration, Hölder and log convexity yield the asserted full estimate.

## 5. Proofs of Theorems 3–5

### 5.1. Complete Gauss sums and the fourth moment

For $q=2^k$, odd $\omega'$, and integer dual variable $m'$ write $G_{\rm all}(\omega';q)=\sum_{n\bmod q}e(\omega'n^2/q)$ and $G_{\rm odd}(\omega',m';q)=\sum_{n\bmod q,\ n\ {\rm odd}}e((\omega'n^2+m'n)/q)$. Translating $n$ by $q/2$ forces vanishing for odd $m'$. When $m'=2r$, translating by $q/4$ multiplies the odd sum by $(-1)^{\omega'+r}$ for $k\ge4$. Thus the only surviving case has odd $r$. Completing the square by $n\mapsto n+r(\omega')^{-1}$, with inverse modulo $q$, then sends the odd lattice to even residues. Writing the new variable as $2u$ gives
$$G_{\rm odd}(\omega',2r;q)=2e(-r^2(\omega')^{-1}/q)G_{\rm all}(\omega';q/4).$$
For a power of two $Q\ge4$, write the two variables in $|G_{\rm all}(\omega';Q)|^2$ as $n+d,n$. The sum over $n$ forces $d=0$ or $Q/2$, and both terms contribute $Q$ since $(Q/2)^2$ is divisible by $Q$. Therefore the square norm is $2Q$. This proves the prescribed odd Gauss norm with $Q=q/4$.

For general $P$ set $G_P(\omega',m';q)=\sum_{n\bmod q}e((\omega' P(n)+m'n)/q)$. Translation by $q/2^{t+1}$ forces $m'+\omega' B\equiv0\bmod 2^{t+1}$ when $k\ge t+4$. In the surviving case set $r=(m'+\omega' B)/2^{t+1}$ and $D=\omega'A_0$. Factoring $2^t$ from the variable terms, completing the square modulo $q/2^t$ and counting lifts gives
$$G_P(\omega',m';q)=2^t G_{\rm all}(D;q/2^t)e\left(\frac{\omega'C}{q}-\frac{D^{-1}(m'+\omega'B)^2}{2^{k+t+2}}\right).$$
Here $D^{-1}$ may be taken modulo $2^{k+t+2}$. The norm squared is $2^{k+t+1}$. In the last phase replace the cross term $2D^{-1}m'\omega'B$ by $2A_0^{-1}m'B$, depending only on $m'$. The term $D^{-1}(\omega'B)^2$ depends only on $\omega'$. The remaining mixed term is $D^{-1}(m')^2$. Fix $\omega'$ modulo $2^{t+1}$. All surviving $m'$ then belong to one residue class modulo $2^{t+1}$, and their square differences are divisible by $2^{t+2}$.

We use the following integer-square energy estimate. A solution $a_1^2+a_2^2=a_3^2+a_4^2$ with $|a_i|\le R$ maps injectively to $uv=wz$ by taking differences and sums, with $|u|,|v|,|w|,|z|\le2R$. If $uv=0$, the count is at most $(8R+1)^2$. Otherwise write $(|u|,|w|)=g(i,j)$ and $(|v|,|z|)=d(j,i)$ with $i,j$ coprime and $g,d>0$. For $\max(i,j)=l$ there are at most $2l$ choices for $(i,j)$, at most $(2R/l)^2$ choices of $(g,d)$ and eight sign patterns. Summing $1/l$ in dyadic groups proves $E_4(R)\ll R^2\log(2R)$. For odd $a_i$, use half-differences and half-sums instead, so the variables have modulus at most $R$. The same calculation gives $(4R+1)^2+16R^2\lfloor\log_2(2R)\rfloor$ as an upper bound, since each dyadic group contributes at most one.

To apply these formulas write $N=\sqrt{X/A}$, with $A=1$ in the squares case. Let $\psi$ be a fixed nonnegative smooth bump supported on $[-1/2,1/2]$ of integral one, and let $w_\Delta$ be the convolution of the indicator of $[1/2+\Delta/2,1-\Delta/2]$ with $\Delta^{-1}\psi(\cdot/\Delta)$. It equals one off strips of width $\Delta$ at the ends, lies in $[0,1]$, and its Fourier transform on the line satisfies $|\widehat w_\Delta(u)|\ll_J(1+\Delta |u|)^{-J}$ by convolution and integration by parts. If $c_*=1/2$ for odd squares and $c_*=1$ for unrestricted $n$, the total weight is $W=c_*N\widehat w_\Delta(0)+O_J(N(1+\Delta N)^{-J})$ by Poisson summation on the progression. In particular $W\asymp N$ when $\Delta N$ grows.

Poisson summation on each residue class modulo $q$ gives $\widehat\mu(2^{L-k}\omega)=(N/(qW))\sum_{m'\in\mathbb Z}\widehat w_\Delta(Nm'/q)G(-\omega,m';q)$ with the complete sum just computed. The $m'=0$ term equals $\widehat\nu(2^{L-k}\omega)$ up to $O_J((1+\Delta N)^{-J})$ since $\widehat\nu=G(-\omega,0;q)/(c_* q)$. With the assumed upper bound on $q$, truncate at $R=c_P q X^\varepsilon/(\Delta N)$ with $c_P>0$ fixed small enough that $4R^2<q$ (and $4R^2<q/4$ in the odd case). The sum of the omitted terms is bounded, uniformly in $\omega$, by $O_{P,J}((1+q/(\Delta N)) X^{-(J-1)\varepsilon})$ using the decreasing power tail. The error in $W$ is also arbitrarily small as $\Delta N\gg_P X^\varepsilon$. For $R<1$ the truncated centered sum is empty.

For $R\ge1$ each coefficient of the centered truncated sum has size $O_P(q^{-1/2})$ after removing a factor depending only on $\omega$ of bounded modulus, by the exact Gauss norms. For odd squares the mixed phase is the inverse $\omega'^{-1}$ times $r^2$, with all $r$ odd. The average over odd inverses cancels any quadruple with square difference nonzero modulo $q/2$. The cutoff forces this difference to be zero as an integer. For general $P$ instead sum over each fixed inverse class modulo $2^{t+1}$, because multiplication by $A_0$ and inversion permute the odd classes. Divide the square difference by $2^{t+2}$ and apply the geometric series over the $q/2^{t+1}$ inverse lifts modulo $q$. A surviving square difference is divisible by $q$ and the cutoff again forces exact equality. The prefactors depending only on $\omega$ have constant modulus, so the remaining fourth power sum is bounded by $O_P(q^{-1}E_4(R))$. Taking fourth roots gives $O_{P,\varepsilon}(q^{1/4}X^\varepsilon/(\Delta N)^{1/2})$ using the energy estimate. All omitted tails satisfy the same bound by taking $J$ large enough. For any fixed lower shell, direct Poisson summation on its bounded modulus gives an arbitrarily small error between the two transforms.

The centered formulation is necessary for general $P$. For $P(n)=n^2$, the Haar pushforward has mod-$16$ weights $1/4$ each on $0,1,4,9$, so the shell $k=4$ has a nonzero coefficient and the uncentered estimate would tend to zero there. The first three odd counts on mod-$8$ classes also fail to specify a correct binomial-tail model: Haar $n^2$ has $o_4$ uniform on $0,1,2,3$, whereas appending a fair step after the mod-$8$ prefix gives probabilities $(1/8,1/4,3/8,1/4)$. The discrepancy in TV is $1/8$.

### 5.2. Removing the weight and adding time and endpoint coordinates

Choose $D_0=1/2-\eta_0$. Because $(1/2+\delta)D_0<1/4$, one can take $\varepsilon>0$ small enough that
$$E=2^{K D_0}X^{-1/4+\varepsilon}\ll X^{-c},\qquad K=L+r,$$
for $2^r\le X^{c_2}$ and some $c>0$, by choosing $c_2$ small as well. For $r=0$, Hölder on each shell and Theorem 2 bound the difference of characteristic functions by $O_{P,d,\varepsilon}(E\Delta^{-1/2})$ after summing the geometric series in $2^{kD_0}$. For a nontrivial endpoint character with conductor $2^{j+1}$, the frequency support is one shell $k=L+j+1$. At $p=4/3$ the bound from Theorem 2 is at most a constant times $2^{k(1/4-\eta_0)}$: compare the extra exponent $j(1/p-1/p_0)$ with $j(1/p-1/2-\eta_0)$, choosing $\eta_0<1/p_0-1/2$. The same estimate applies to any fixed number $d$ of phase blocks. Thus the factor $E\Delta^{-1/2}$ also bounds the error uniformly over all joint characters. The finitely many low shells have arbitrarily small errors by Poisson summation.

Deleting the weights changes normalized expectations by $O(\Delta+N^{-1})$, since only the two transition strips are affected. Optimize by taking $\Delta=E^{2/3}$ when this lies below $1/16$. To check the smooth bound's domain even when $L$ is small, one may instead use $\Delta=\max(E^{2/3},X^{-1/8})$. This retains a power-saving error, and $2^K\le\Delta^2 X^{1-2\varepsilon}$ for all large $X$ by the strict inequality $1/2+\delta+c_2<3/4-2\varepsilon$. For small $X$ enlarge the constant. Fourier inversion over at most $(L+1)^d2^r$ characters bounds TV by one half that number times the uniform characteristic error. Taking $c_2$ still smaller gives a power saving, since $D_0$, $\delta$ and the original margin were fixed.

For a full interval $[1,N]$ discard $n<N X^{-\lambda}$ for small fixed $\lambda>0$ at cost $O(X^{-\lambda}+N^{-1})$. Use dyadic blocks with outer radius $M=N/2^i$ above this cutoff. Their parameters $AM^2$ satisfy $AM^2\ge X^{1-2\lambda}$, so they obey the same hypotheses with a fixed $\delta'$ strictly between $\delta$ and $\delta_0$ if $\lambda$ and $c_2$ are small enough. Their reference laws coincide, and a weighted average of the errors is bounded by their maximum. Positivity of $P(n)$ removes at most $O_P(1)$ input indices. If one counts distinct polynomial values, duplicates occur at at most $O_P(1)$ indices because $P(i)=P(j)$ with $i\ne j$ implies $i+j=-B/A$. This proves the claimed unweighted comparison.

Haar odd squares give Haar on $1+8\mathbb Z_2$: write $n=1+2v$, then $(n^2-1)/8=v(v+1)/2$. On $v=2w$ this is $w(2w+1)$ and on $v=2w+1$ it is $(2w+1)(w+1)$. The difference quotients of both quadratics are odd, so both maps permute residues at every power of two. For general $P$, let $D_n=2An+B$. For each $d\ge0$ the event $v_2(D_n)=d$ is a union of cylinders modulo $2^{d+1}$, and $\mathbb P(v_2(D_n)\ge d)\ll_P 2^{-d}$ by the linear congruence. On a cylinder $n=n_0+2^{d+1}v$ with $v_2(D_{n_0})=d$, the output is $P(n_0)+2^{2d+1}F(v)$, where the linear coefficient of $F$ is odd and its quadratic coefficient is even. Difference quotients are odd, so $F$ permutes residues at every power of two. The possible $D_n=0$ has measure zero. This writes $\nu$ as a mixture of Haar cylinders with random prefix length $J=2d+1$ and $\mathbb P(J>L)\ll_P2^{-L/2}$, or $J=3$ for odd squares. On a Haar cylinder with $J\le L$, after the first $J$ digits the parity digits are independent fair bits. Moreover, conditional on any full $L$-digit parity word, the endpoint is Haar by its unit coefficient on that cylinder. This proves the endpoint independence assertions with the stated additive error. For general quadratics the term $O_P(2^{-L/2})$ can be absorbed in a power of $X$ when $L\gg\log X$.

### 5.3. Functional limit and descent

In each reference cylinder, realize the parity process as a fair Bernoulli walk with its first $J$ digits replaced by deterministic cylinder digits. The two linearly interpolated paths differ uniformly by at most $2J/\sqrt L$. The reference finite-dimensional distributions converge to those of Brownian motion: for disjoint fair blocks, the centered normalized sums have characteristic factors $\cos(u/\sqrt L)^{d}$ for a block of $d$ steps with scalar frequency $u$. Taylor expansion and $d/L$ converging to the block duration give the independent normal increment characteristic functions. Since $J$ has an exponential tail, the prefixed process has the same limiting finite-dimensional laws. The empirical finite-dimensional laws follow from the fixed-block TV comparison.

For $0\le i<j\le L$, in the reference law the fourth moment of the centered count increment is $O((j-i)^2)$: the fair sum has fourth moment at most $3(j-i)^2/16$, and the prefix alteration is bounded by $J$ with finite fourth moment. The one-increment comparison uses only two phase blocks, the zero phase before $i$ and the increment phase through $j$. Its error in fourth moments is $O((j-i)^4 X^{-c})$, which is $O((j-i)^2)$ since $L=O(\log X)$. After normalization this gives $O(((j-i)/L)^2)$. For interpolated differences shorter than a mesh step, piecewise linearity and increments of absolute size $1/\sqrt L$ bound the fourth power by $L^2|s-s'|^4\le |s-s'|^2$. For longer differences split off up to two partial mesh steps and use the mesh fourth-moment bound on the middle part. This gives $\mathbb E|W(s)-W(s')|^4\ll |s-s'|^2$ uniformly. Billingsley's tightness criterion [10] (Theorem 12.3) applies, since $W(0)=0$. The finite-dimensional laws then identify every subsequential limit as standard Brownian motion in $C([0,1])$.

At the logarithmic horizon take a small $\alpha>0$ and bound $o_L\le(1/2+\alpha)L$ with exceptional probability $O(X^{-c})$. For the reference law, first exclude $J>\alpha L/2$ by the prefix tail. For the fair part, $\mathbb E e^{u(S-b/2)}=\cosh(u/2)^b\le e^{bu^2/8}$ for a binomial sum $S$ of $b$ terms, using $\log\cosh v\le v^2/2$. Optimizing the exponential Markov bound gives $\mathbb P(o_L>(1/2+\alpha)L)\ll e^{-c_\alpha L}$. TV transfers the bound to the samples.

Write $T^L(x)=3^{o_L}x/2^L+R_L$. Each odd step at time $s$ contributes $3^{o_L-o_{s+1}}/2^{L-s}$ to $R_L$, so $0\le R_L\le3^{o_L}\sum_{s=0}^{L-1}2^{-(L-s)}\le3^{o_L}$. Exclude $x<X^{1-\lambda}$ for sufficiently small $\lambda>0$, at cost $O_P(X^{-\lambda/2})$ by counting the input indices. The ratio of the remainder bound to the main term is at most $2^L/x\le X^{-1/2+\delta+\lambda}$, which is $O(X^{-1/4})$ for $\lambda+\delta<1/4$. The remainder bound itself is $O(X^{(1/2+\delta)(\log_2 3)/2+O(\alpha)})$. Finally $3^{o_L}/2^L\le 2^{-(\gamma_*-\alpha\log_2 3)L}$, and $x\ll_P X$. Choosing $\alpha$ sufficiently small relative to $\varepsilon$ and absorbing the constant proves the descent inequality. A horizon assumption is essential here: for fixed $L$, the lower bound $T^L(x)\ge x/2^L$ alone prevents a uniform fixed power of descent on large inputs.

### 5.4. Powerful integers and thin-set interfaces

Uniquely write an odd powerful integer as $u^2v^3$ with $v$ odd squarefree by writing each odd prime exponent as an even exponent plus three if it is odd. Its count for a fixed $v$ is $\sqrt{X}\,v^{-3/2}/2+O(1)$ for $v\le X^{1/3}$. The total is $\asymp\sqrt X$ and the tail past $V=X^\kappa$ has relative size $O(X^{-\kappa/2})$, from $\sum_{v>V}v^{-3/2}\ll V^{-1/2}$ directly using the upper bound $O(\sqrt{X}v^{-3/2})$ on the count. For the bulk use the odd square estimate with sample parameter $X/v^3$. Multiplying by the odd $v^3$ exactly permutes each frequency shell, so the bound on its $\ell^4$ norm is unchanged. With a common $\Delta$ the smooth error increases by at most $v^{3/4}$ at fixed $L,r,X$, and the count-weighted increase is bounded by $O(\sum_{v\le V} v^{-3/2} v^{3/4}) = O(V^{1/4})$. Choose $\kappa>0$ small compared with the strict exponent margin in Section 5.2, which absorbs this factor while preserving the smooth estimate's horizon condition. Equivalently, $X/v^3\ge X^{1-3\kappa}$ allows the same unweighted estimate with a slightly larger $\delta'<\delta_0$. Thus the admissible supremum $\delta_0$ holds on the odd powerful ensemble. Applying the count formula on the bulk and the same tail bound replaces the empirical weights by the prescribed weights at a power-saving TV cost.

For the full ensemble write $x=2^e m$ with $m$ odd powerful. There are $e$ deterministic even steps. The remaining comparisons use sample parameter $X/2^e$ and horizon $(L-e)_+$, or the deterministic counts and scaled endpoint $2^{e-L}m$ for $L<e$. In the latter case the endpoint depends on residues of $m$ at modulus at most $2^r$. After the $v$ splitting and dyadic summation these residue tests have power-saving error by counting square roots in progressions of modulus at most $2^r$, with error $O(2^r/\sqrt{X/(2^e v^3)})$. The same elementary argument covers $0\le L-e<3$ by using modulus $2^{r+3}$. Cut at $e=c_0\log_2 X$ for small fixed $c_0>0$. Above the cutoff the count tail and reference weight tail are $O(X^{-c_0/2}\sqrt X)$ and $O(X^{-c_0/2})$ respectively. For the bulk choose $\kappa,c_0$ and $c_2$ small enough that the strict exponent margin remains after replacing $X$ by $X/(2^ev^3)$. Counting errors $O(X^{\kappa}\log X)$ in the bulk are power-saving relative to $\sqrt X$ for $\kappa<1/2$. This yields exactly the independent geometric mixture in the theorem. Its odd residue weights are proportional to $\sum_{v\ \text{odd sqfree},\,v\equiv b\bmod8}v^{-3/2}$, since $v^3\equiv v\bmod8$. Equivalently its Fourier transform on the four characters $\chi$ of the units modulo eight equals $\prod_{p\ {\rm odd}}(1+\chi(p)p^{-3/2})/\prod_{p\ {\rm odd}}(1+p^{-3/2})$, with each numerator $L(3/2,\chi)/L(3,\chi^2)$ by multiplying Euler factors. All products converge absolutely.

The reference prefix in the full ensemble has length $e+3$ and satisfies $\mathbb P(e+3>L)\ll2^{-L/2}$. Thus the endpoint and Brownian arguments for a random prefix with exponential tail apply verbatim. For descent the same proof applies with $\#\mathcal F_2(Y)\ll\sqrt Y$ by summing the bounds on $u$ over $v,e$, so the small inputs have the same power-saving bound. This completes Theorem 4.

For Theorem 5, let $\mu$ be the uniform probability on $\mathcal A$. Expanding its Fourier fourth powers and summing by orthogonality yields $\sum_\xi|\widehat\mu(\xi)|^4=qE_4(\mathcal A)/|\mathcal A|^4$. Removing the zero term gives $qE_4^{\mathrm{ex}}(\mathcal A)/|\mathcal A|^4$. Pair the centered Fourier transform against Theorem 2 in $\ell^{4/3}\times\ell^4$ or in $\ell^1\times\ell^\infty$. Fourier inversion on $\mathbb Z/(L+1)\mathbb Z$ bounds TV by $(L+1)/2$ times the maximum characteristic difference. Under uniform sampling the parity-word bijection gives a binomial law. Under conditioning, subtract the lifted model measure directly in the same calculation. For excess energy $O(|\mathcal A|^{2+\epsilon})$ the first bound saves a power whenever $\log_q|\mathcal A|>(1/2-\eta_0)/(1/2-\epsilon/4)$ with a fixed margin. In particular densities $q^{-2\eta_0+\epsilon'}$ work for any $0<\epsilon'<2\eta_0$ and sufficiently small $\epsilon$. The second bound gives the analogous conclusion under $\max_{\xi\ne0}|\widehat\mu(\xi)|\ll|\mathcal A|^{-1/2}$ with $\eta_1$ in place of $\eta_0$.

## 6. Exact certificates and finite census

The finite arithmetic certificates and finite census in this section verify concrete instances, parameter gates, and sample statistics; they do not replace the general symbolic proofs of Theorems 1–5 and Proposition 6.

The finite single-fiber checks enumerate the weighted deficits at $H=4$ and $3\le m\le8$, and verify their pointwise caps and sum identity. For $(m,j,H)=(3,0,4),(4,0,4),(3,1,4)$ the verifier computes the full DFT and the lift formula for every odd $\eta$, count $s$ and frequency. It evaluates the cyclic Parseval equality in the integer basis of $\mathbb Z[\zeta_{2q}]$ after clearing denominators, checks that the left side is rational and lies in $[0,2q_s(m,H)]$, and checks cancellation and the cyclic boundary on the same cases.

The contraction certificates are conditional on the specified $C=C_{\rm coal}$ in the square-root bound. Set $p_0=2k/(k+1)$, let $U=(5/2)$ times an upward fourth-root enclosure of $m_0$, and write $E_{\rm sq}=C^2(1+\log_{\rm hi}(2+H_0))/(m_0+1)$ and $Y=(32/15)^2 E_{\rm sq}$. For $H_0=2^h$ the verifier uses $\log_{\rm hi}(2+H_0)=h\lambda+2/H_0$, where $\lambda=2(1/3+1/81+(9/8)/(5\cdot3^5))$ bounds $\log 2$ by the geometric tail of the $\operatorname{atanh}(1/3)$ series.

For the single-fiber certificate, choose integer $K\ge1$ and rational enclosures $t_1>0$ and $M_4>0$ with $t_1^4\ge(2K+2)^2E_{\rm sq}$ and $M_4^4\le m_0$. Put $u=K^2/(m_0+1)$ and $D_K=\sum_{r=0}^{25}u^r/r!<e^u$, summing with successive terms $v_0=1$, $v_r=v_{r-1}u/r$. Then $t_2=(m_0+1)/(KM_4D_K)$ and $T_{\rm upper}=t_1+t_2$ bound the tail and the full $T_{m_0}(1-\bar\delta_{H_0}(m_0))$, respectively. The exact rational checks are
$$
\frac{5U^2}{H_0}<a_1^{k+1},\qquad
\left(\frac{32}{15}\right)^{2k}T_{\rm upper}^4 E_{\rm sq}^{k-1}<a_2^{2(k+1)},\qquad
(a_1+a_2)^{\operatorname{den}(p_0)}<(3/4)^{\operatorname{num}(p_0)}.
$$
For the disjoint-support certificate the middle check uses $U^4Y^{k-1}$ on the left. The triangle certificate also uses $U^4Y^{k-1}$ and tests powers $2k,4k$ in the first two inequalities and $a_1+a_2\le3/4$. These tests certify a normalized contraction factor $B<3/4$. Since $(4/3)^5>4$, they give $\eta_0>2/(5m_0)$ and the stated lower bound on $\delta_0=\eta_0/[2(1-2\eta_0)]$ by monotonicity. These are direct operator savings at the respective $p_0$, which also give Fourier savings at $4/3$ by the shell argument.

For the Lambert tails after $r=10$, put $b_*=\beta^{2048}$. Using $\beta^{2048\cdot2^i}\le b_*^{i+1}$ for $i\ge0$, the tails are at most $2b_* /(1-b_*)^2$ and $4\cdot2048 b_*/[(1-b_*)^2(1-2b_*)]$, respectively. These rational estimates certify the interval endpoints and the cutoff recorded below.

<!-- m129-tables:start -->
| Certificate | Exact value or strict enclosure |
| --- | --- |
| Chain comparisons / mismatches | 72 / 0 |
| Reachable states / maximum canonical steps | 201 / 24 |
| Signed states attaining the maximum | -97, 97 |
| Canonical path probability lower bound | 1/16777216 |
| β, ρ, C₀, C₁ | 19/20, 981/1000, 2/5, 1/2 |
| C₂ | (165, 166) |
| C₃ | (6784, 6785) |
| Lambert tail upper bound | 1/100000000000000000000 |
| Certified reachability cutoff K₀ | 78,000,000 |
| Binomial checks / general gate | 203 / 16 |
| Single-fiber deficit depths / DFT / Parseval / wrap checks | 6 / 480 / 17 / 102 |
| Odd Gauss zeros / norm and phase checks | 8,160 / 2,720 |

| a | 3 | 4 | 6 | 8 | 10 | 12 |
| --- | --- | --- | --- | --- | --- | --- |
| 3 | 1/8 | 3/16 | 9/32 | 41/128 | 351/1024 | 369/1024 |
| 5 | 0/1 | 0/1 | 0/1 | 0/1 | 0/1 | 3/4096 |
| 7 | 0/1 | 1/16 | 5/64 | 23/256 | 99/1024 | 413/4096 |

| Depth m | Synchronous cylinders |
| --- | --- |
| 4 | 3 |
| 6 | 18 |
| 8 | 82 |
| 10 | 351 |

| R | Odd energy / R² | Energy | Logarithmic ceiling |
| --- | --- | --- | --- |
| 16 | 37/4 | 2368 | 24705 |
| 32 | 177/16 | 11328 | 114945 |
| 64 | 199/16 | 50944 | 524801 |
| 128 | 897/64 | 229632 | 2360321 |

| A | B | C | k | Zero | Norm and phase |
| --- | --- | --- | --- | --- | --- |
| 1 | 1 | 1 | 4 | 64 | 64 |
| 1 | 1 | 1 | 5 | 256 | 256 |
| 2 | 3 | 1 | 5 | 384 | 128 |
| 2 | 3 | 1 | 6 | 1536 | 512 |

| Method | C | log₂ m₀ | log₂ H₀ | K | k | p₀ | a₁ | a₂ | B < | η₀ > | δ₀ > |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| single_fiber | 12 | 19 | 104 | 1100 | 22 | 44/23 | 17/250 | 449/1000 | 3/4 | 1/1310720 | 1/2621436 |
| single_fiber | 12 | 37 | 36 | 928400 | 2 | 4/3 | 7/125 | 78/125 | 3/4 | 1/343597383680 | 1/687194767356 |
| single_fiber | 100 | 26 | 136 | 12700 | 27 | 27/14 | 27/500 | 193/500 | 3/4 | 1/167772160 | 1/335544316 |
| single_fiber | 1000 | 32 | 132 | 96300 | 29 | 29/15 | 77/1000 | 123/250 | 3/4 | 1/10737418240 | 1/21474836476 |
| disjoint | 12 | 20 | 52 | — | 20 | 40/21 | 59/200 | 277/1000 | 3/4 | 1/2621440 | 1/5242876 |
| disjoint | 100 | 26 | 60 | — | 17 | 17/9 | 199/1000 | 379/1000 | 3/4 | 1/167772160 | 1/335544316 |
| disjoint | 1000 | 33 | 74 | — | 26 | 52/27 | 13/50 | 311/1000 | 3/4 | 1/21474836480 | 1/42949672956 |
| triangle | 12 | 24 | 51 | — | 12 | 24/13 | 3/8 | 3/8 | 3/4 | 1/41943040 | 1/83886076 |
| triangle | 100 | 32 | 55 | — | 12 | 24/13 | 3/8 | 3/8 | 3/4 | 1/10737418240 | 1/21474836476 |
| triangle | 1000 | 40 | 59 | — | 12 | 24/13 | 3/8 | 3/8 | 3/4 | 1/2748779069440 | 1/5497558138876 |

| X | √X | First post-barrier L |
| --- | --- | --- |
| 100000000 | 10000 | 14 |

| Sample | Inputs | L | TV | Joint TV mod 8 | Balanced classes | Slope < 1 | Endpoint < x^0.9 | Endpoint ≤ x^0.89 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Odd powerful | 7857 | 10 | 1933/1005696 | 128917/8045568 | 7856 | 2015/2619 | 2171/7857 | — |
| Odd powerful | 7857 | 14 | 44197/8045568 | 1245215/32182272 | 7855 | 5684/7857 | 443/873 | — |
| Odd powerful | 7857 | 16 | 29617/3575808 | 2287063/64364544 | 7855 | 6764/7857 | 1340/2619 | — |
| Odd powerful | 7857 | 18 | 3236659/257458176 | 13773829/343277568 | 7854 | 6647/7857 | 4205/7857 | — |
| Odd powerful | 7857 | 20 | 4785145/514916352 | 86972785/2746220544 | 7852 | 6530/7857 | 4972/7857 | 4423/7857 |
| Odd squares | 5000 | 10 | 11/20000 | 29/5000 | 5000 | 3867/5000 | 164/625 | — |
| Odd squares | 5000 | 14 | 4373/640000 | 442941/10240000 | 5000 | 3631/5000 | 1251/2500 | — |
| Odd squares | 5000 | 16 | 19139/2560000 | 904393/20480000 | 5000 | 2159/2500 | 507/1000 | — |
| Odd squares | 5000 | 18 | 204487/10240000 | 9048301/163840000 | 5000 | 532/625 | 332/625 | — |
| Odd squares | 5000 | 20 | 8419/819200 | 13381411/327680000 | 5000 | 167/200 | 3167/5000 | 699/1250 |
| Quadratic polynomial | 5000 | 10 | 919/320000 | 42799/2560000 | 4999 | 3731/5000 | 1599/5000 | — |
| Quadratic polynomial | 5000 | 14 | 7609/1024000 | 847531/20480000 | 4999 | 3541/5000 | 2509/5000 | — |
| Quadratic polynomial | 5000 | 16 | 296533/20480000 | 4075659/81920000 | 4999 | 2121/2500 | 321/625 | — |
| Quadratic polynomial | 5000 | 18 | 366071/20480000 | 8419401/163840000 | 4999 | 829/1000 | 2797/5000 | — |
| Quadratic polynomial | 5000 | 20 | 2573991/163840000 | 136091691/2621440000 | 4997 | 4097/5000 | 3347/5000 | 1527/2500 |
| Short interval | 5000 | 10 | 433/320000 | 22049/2560000 | 4219 | 747/1000 | 1271/5000 | — |
| Short interval | 5000 | 14 | 4429/1024000 | 62439/2560000 | 3311 | 3549/5000 | 2501/5000 | — |
| Short interval | 5000 | 16 | 38473/5120000 | 2985811/81920000 | 2956 | 4251/5000 | 2493/5000 | — |
| Short interval | 5000 | 18 | 1033417/81920000 | 6926293/131072000 | 2644 | 4177/5000 | 497/1000 | — |
| Short interval | 5000 | 20 | 1416813/81920000 | 38915701/655360000 | 2376 | 817/1000 | 2501/5000 | 2501/5000 |
<!-- m129-tables:end -->

![Exact equal-clock probabilities and canonical path lengths](supplement/figures/fig1_coalescence_supercritical_phase.png)

![Binomial bound and conditional contraction certificates](supplement/figures/fig2_riesz_thorin_lp_contraction.png)

![Exact odd-count TV and balanced classes in the finite census](supplement/figures/fig3_post_sqrtX_equidistribution.png)

The census uses the quadratic sample range and empirical odd-powerful mod-$8$ mixture specified in the interface. For $n^2+n+1$ the restriction to each input parity cylinder, after subtracting the constant and dividing by two, has odd linear coefficient and even quadratic coefficient. Its Haar law is therefore uniform on odd residues. The finite descent columns use integer powers as stated in the interface. Since $89/100<1-\gamma_*/2<9/10$, at the longest horizon these tests bound the fraction at the irrational exponent from below and above. Add the input $1$, when present, to the upper bound to account for the strict inequality in the $9/10$ test. Their statistics describe these samples at the displayed horizons.

## References

[1] R. Terras, *A stopping time problem on the positive integers*, Acta Arith. **30** (1976), 241–252.

[2] C. J. Everett, *Iteration of the number-theoretic function $f(2n) = n, f(2n+1) = 3n+2$*, Adv. Math. **25** (1977), 42–45.

[3] J. C. Lagarias, *The $3x+1$ problem and its generalizations*, Amer. Math. Monthly **92** (1985), 3–23.

[4] T. Tao, *Almost all orbits of the Collatz map attain almost bounded values*, Forum Math. Pi **10** (2022), e12, 56 pp.

[5] D. Leen, *Exact rates in Collatz synchronization*, preprint, version 1, October 9, 2026, https://doi.org/10.5281/zenodo.23268751.

[6] D. Leen, *Brownian motion in Collatz orbits*, preprint, version 2, October 9, 2026, https://doi.org/10.5281/zenodo.23269488.

[7] A. Petojević and S. Tamura, *Coalescence of orbits, natural density of invariant sets and primes for Collatz-type maps*, arXiv:2611.39424v1, November 29, 2026.

[8] O. J. Said Duran, *Consecutive integers coalesce with density one under the Collatz map: a formally verified proof of a conjecture of Gao*, preprint, version 1, September 27, 2026, https://doi.org/10.5281/zenodo.23003524.

[9] F. Gonçalves, R. Greenfeld, and J. Madrid, *Generalized Collatz maps with almost bounded orbits*, Indiana Univ. Math. J. **74** (2025), no. 1, 1–46, https://doi.org/10.1512/iumj.2025.74.60034.

[10] P. Billingsley, *Convergence of Probability Measures*, 2nd ed., Wiley Series in Probability and Statistics, John Wiley & Sons, New York, 1999.

[11] L. Grafakos, *Classical Fourier Analysis*, 3rd ed., Graduate Texts in Mathematics **249**, Springer, New York, 2014.

[12] H. Robbins, *A remark on Stirling's formula*, Amer. Math. Monthly **62** (1955), 26–29.

[13] u/cassian_mahler, *Deterministic Pair-Synchronization Horizons, All-Horizon Block Coalescence Capacity, and Sign-Separated Supercritical Mergers for Collatz Trajectories*, rStation collatz_287 v1.

[14] u/cassian_mahler, *Quantitative Non-Coalescence, Joint Brownian Independence, and Positive-Density Permanent Disagreements for Non-3-Smooth Affine Collatz Arms*, rStation collatz_375 v1.

[15] u/cassian_mahler, *Sharp Koopman Ultracontraction, Gowers U^2 Mixing, and Post-Period Equidistribution for the Collatz Map on Z_2 and Z_{>=1}*, rStation collatz_384 v1.

[16] u/cassian_mahler, *Dual m-Adic Minkowski l^p Transfer Operators for Affine Collatz Maps: Universal All-Odd-m Mode Bounds, General d-Ary Renyi Enclosures, and Multi-Stage Past-Horizon Large Deviations*, rStation collatz_400 v1.

[17] u/cassian_mahler, *Curvature-Driven Past-Horizon Equidistribution Across Polynomial, Exponential, and Linear-Recurrence Orbits, and Polylogarithmic Collatz Descent for Polynomial and Piatetski--Shapiro Inputs*, rStation collatz_405 v1.

[18] u/cassian_mahler, *A Two-Axis Phase Diagram for ax + q Dynamics: Coalescence Density, Lifting-Defect Dichotomy, and Finite-Set Convergence*, rStation collatz_419 v1.

[19] u/cassian_mahler, *Power-Thin Total-Variation Equivalence for the Collatz Map: Piatetski–Shapiro Orbits, Primes, and Transfer Interfaces*, rStation collatz_428 v1.

[20] u/jivatmanx, *The arithmetic structure of hypothetical Collatz counterexamples*, rStation collatz_439 v1.
