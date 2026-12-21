# Short-Interval Collatz Cascades, Entropy-Dimension Bridges, Bochner Spectral Phases, and Excursion Constants


## 1. Introduction

An interval image has three different measures of compression. Cardinality counts every target, Shannon entropy weights targets by their fiber masses, and Rényi collision entropy gives extra weight to the largest fibers. Theorem 2 computes the Shannon rate from the adic Syracuse measure and compares all three quantities. Theorems 3 and 4 use equal-time collision probabilities to identify the circle spectrum and its Wiener structure. Theorem 5 computes the one-excursion mass and bounds the expectation in Leen's synchronization constants [7].

The short-interval result begins where collatz_389 v1 [10] established uniform-in-$X$ coupling and $H^{o(1)}$ coalescence with error $O_A((\log H)^{-A})$. The new ingredient in Theorem 1 is a uniform tilted moment bound that permits a power saving at fixed stage count. The theorem also gives a two-stage linear event comparison using total variation, transfers to arithmetic progressions and signed $3x+q$, and gives a short-interval prime corollary. This use of short intervals differs from the natural-density estimates over initial segments in [2], [5], [11], and the logarithmic-density almost-boundedness result in [4]. See also the chronology and addenda of r/collatz/post/220 [24].

Earlier dyadic and passage-time work includes [12], [13], [14], [17], [18], and [20]. For deterministic image compression of arbitrary intervals, Leen's appendix in [8] obtained every exponent above $B(\log_3 2)$ via recursive parity-cylinder compression, and [25], [27] improved the exponent below $B(\log_3 2)$ (by $1/251$ in [27]) at quadratic horizon $k^2$ via Subspace-Theorem arithmetic separation (with ineffective onset); [26], [27] likewise lift those ineffective bounds past the single-window fixed-barrier rate $1-B(\log_3 2)$ for initial segments. By contrast, our Theorem 1 gives effective, Subspace-Theorem-free power-saving descent and synchronous $O(H^\varepsilon)$ coalescence on arbitrary short intervals $[X,X+H)$ (upgrading [10]), while Theorem 2 establishes the exact Shannon-to-$a$-adic entropy bridge, the $a=5$ Rényi–Shannon gap, the exact one-horizon $a=3$ support rate $b_3$, the all-odd-$a\ge5$ separation, and the uniform-in-$X$ linear Shannon dissipation law. Prime and almost-prime results on the convergent basin appear in [19]. Tilted Syracuse regularity and its critical collision energy are studied in [9], [15], [16], [22], and [23]. Gao [1] formulated the adjacent-pair question. Said Duran [6] and Leen [7], [8] supply the density-one coalescence input at multiplier three. The all-shift large-multiplier decay estimate used below comes from [21].

### Ranked roadmap

| Theorem | Result | Proof |
| --- | --- | --- |
| 2 | Shannon and adic entropy, with deterministic support and Rényi comparisons | Symbolic + finite certificate |
| 3 | Harmonic Bochner law and three spectral phases | Symbolic + finite certificate |
| 4 | Primitive collisions, Wiener criterion, and singularity exponents | Symbolic proof |
| 5 | First-excursion mass, holding times, and expectation bounds | Symbolic + finite certificate |
| 1 | Power-saving short-interval cascade and transfer principles | Symbolic + finite certificate |

### Notation and conventions

| Symbol | Convention |
| --- | --- |
| $a,q$ | Odd multiplier $a\ge3$ and odd additive shift $q$ with $\gcd(q,2a)=1$ |
| $T_{a,q}$ | $n\mapsto n/2$ on even inputs and $n\mapsto(an+q)/2$ on odd inputs, on $\mathbb Z$ or $\mathbb Z_2$ |
| $t,k$ | Iteration horizons. A subscript on $k$ indexes stages |
| $r,m,h_a$ | Odd-step count, adic cylinder depth, and $\operatorname{ord}_a(2)$, respectively |
| $X,H,Q$ | Left endpoint, interval length, and quotient labeling an aligned dyadic block |
| $d,\ell$ | Integer displacement for pair coalescence and arithmetic-progression modulus, respectively |
| $p,\alpha,\theta$ | Lebesgue norm exponent, Rényi order, and geometric gap parameter, respectively |
| $P_t^{(a,q)}(d),\sigma_t^{(a,q)}$ | Equal-time coalescence probability and its Bochner measure. The notation $p_t(d)$ in [7] denotes this same probability |
| $H_\alpha,B$ | Rényi entropy in bits, and binary entropy $B(u)=-u\log_2u-(1-u)\log_2(1-u)$ |
| $\gamma_0,s_*(a),\delta_*(a)$ | $1-\frac12\log_2 3$, smaller positive root of $2^s=1+a^{s-1}$ for $a\ge5$ (with $s_*(3)=1$), and $1-s_*(a)$ |
| $M,h_s(D)$ | Leen's excursion count and expected even holding time at pair state $(s,D)$ |
| $\kappa_{\mathrm{exc}},\beta_{\mathrm{exc}}$ | $2\mathbb E[M]/\sqrt{\pi}$ and $\sqrt6\,\mathbb E[M]/\sqrt{\pi}$ |

The symbol $\log$ denotes the natural logarithm. We write $\mathbb Z_a=\varprojlim_m\mathbb Z/a^m\mathbb Z$, including composite $a$. Haar probability is understood on $\mathbb Z_a$, $\mathbb Z_2$, and $\mathbb T=\mathbb R/\mathbb Z$. Let $\mathbf U_I$ be uniform on the integer points of $I$. A fixed signed $q$ can produce negative iterates, so the corresponding integer height is the absolute value.

## 2. Power-saving short-interval cascades

**Theorem 1.** Fix an odd integer $q$ coprime to $6$ and $\varepsilon\in(0,1)$. Uniformly in integers $X\ge1$ and $H\ge2$, there are constants $c,C>0$ and a deterministic $t_*\le\lceil\gamma_0^{-1}\log_2 H\rceil$ for which all but $C H^{1-c}$ inputs $N\in[X,X+H)$ satisfy
$$
|T_{3,q}^{t_*}(N)|\le X/H^{1-\varepsilon}+H^\varepsilon.
$$
The surviving inputs have at most $C H^\varepsilon$ distinct images at that one horizon. There are also a fixed $\zeta>0$ and a deterministic horizon under the same cap at which all but $CH\exp(-(\log H)^\zeta)$ inputs have at most $\exp((\log H)^{1-\zeta})$ distinct images, for sufficiently large $H$. For every residue class modulo $\ell\le H^{c/2}$, the fixed-stage conclusion holds at $t_*$ with exceptional proportion $O(H^{-c/2})$. This covers even moduli and multiples of three. For $q=1$, at most $O_\varepsilon(X^{(21/40)(1-c)})$ primes in $[X,X+X^{21/40}]$ fail the descent and synchronous image bound with $H=\lfloor X^{21/40}\rfloor+1$.

In addition, for a uniform start in a block of length $2^k$, condition on odd count $r$ with tilt $\theta=(r+1)/(k+1)\in[99/200,101/200]$. Write $\nu$ for the law of the endpoint. For every $m\le r$ sufficiently large and $E\subseteq \mathbb Z/2^j\mathbb Z$,
$$
\nu(E\bmod 2^j)\le C_q\sqrt{k}
 \left((1+2^j/3^{r-m})\, |E|/2^j+C m^{-1/20}\right).
$$
Here $\nu(E\bmod 2^j)$ denotes the probability that the endpoint residue lies in $E$. The martingale approximation gives a total-variation bound for the tilted law on canonical representatives. Conditioning transfers it to the stated linear event bound.

### 2.1. Exact packet laws and the uniform tilted estimate

The uniform-in-$X$ polylogarithmic predecessor is collatz_389 v1 [10]. We use a different estimate on the fixed-weight endpoint law. If $i_1<\cdots<i_r$ are the odd indices of a word $w$ of length $k$, set
$$
C(w)=\sum_{j=1}^r a^{r-j}2^{i_j},
\qquad
T_{a,q}^k(n)=2^{-k}(a^rn+qC(w)).
$$
For each extension of a parity word by one symbol, the two lifts of its starting residue modulo $2^k$ give opposite new parity, since their images differ by $a^r$. Thus every word has one cylinder modulo $2^k$. The endpoint at $n=2^k Q+u$ is $a^r Q+T_{a,q}^k(u)$. For $q=1$, induction gives $0\le T_{a,1}^k(u)<a^r$ for $0\le u<2^k$. In the induction the first step writes its image as $c2^{k-1}+v$ with $0\le c<a$ if the first step is odd and $c=0$ otherwise. This proves the bound for all odd $a$. For signed $q$, the uniform bound $0\le C(w)/2^k\le (a^r-1)/(a-1)$ follows by bounding each $2^{i_j-k}$ by $1$. Hence each fixed-weight image lies in an interval of length $O_q(a^r)$ and comprises at most $O_q(1)$ lifts of each residue.

Let $G_j$ be independent geometric variables on $\{1,2,\dots\}$ with parameter $\theta$, and put $L_j=G_1+\cdots+G_j$, $Y_r=\sum_{j=1}^r a^{j-1}2^{-L_j}$. The right-to-left gaps plus the final unused gap are uniform over positive compositions of $k+1$ into $r+1$ parts. Their distribution is exactly that of the independent gaps conditioned on $L_{r+1}=k+1$, for every $\theta$. At the mean-matched tilt the conditioning probability is
$$
\binom{k}{r}\theta^{r+1}(1-\theta)^{k-r}\asymp k^{-1/2}
$$
uniformly on closed windows inside $(0,1)$ by Stirling. The residue of the endpoint is $qY_r\bmod a^r$. At $a=3$, write $W_m(x)=3^m\mu_\theta(x\bmod3^m)$ for the cylinder density, where $\mu_\theta$ is the law of the adic sum. Multiplication by $q$ is a Haar isometry. The key uniform estimate is $\int f_\theta^{1+\delta_0}\,dm_3<4.20<15$ with $\delta_0=1/39802628$ and $f_\theta=d\mu_\theta/dm_3$, for $\theta\in[49/100,51/100]$.

Here are the analytic inputs and the finite inequalities for this estimate. Use Leen's decoding, prefix-information and discrete logarithmic averaging lemmas [9], with $J_n$ the conditional chi-square deficit at digit $n$ and $I_n$ the entropy increment from cylinder depth $n$ to $n+1$. They give monotone $J_n$, $I_n\le J_{n+1}$, and the row inequality with budget $\Delta(\theta)-\Phi_c(K)$, where
$$
\Delta(\theta)=B(\theta)\log 2/\theta-\log3,\qquad
\Phi_c(K)=\int_1^c\left(\log3-\tfrac43\log2\,((u-1)/u)^K\right)\,du.
$$
For this budget the concave information envelope is bounded above by $\log3-\frac43\log2\,e^{-v}$ at logarithmic ratio $v\ge0$, as in the Lin comparison in [9], [23]. For $K\ge1$, convexity of $x^K$ gives $\Phi_c(K)\le K\Phi_c(1)$, where
$$
\Phi_c(1)=(c-1)\log3-\tfrac43\log2\,(c-1-\log c).
$$
To verify the averaging hypothesis on a tilt panel $[\theta_-,\theta_+]$, choose $b_{\rm len}>1/\theta_-$, an overshoot tolerance $\delta_{\rm ov}=1/500$, and a conductor $c$ with $\Gamma=c\log3-b_{\rm len}\log2-\delta_{\rm ov}>0$. For $R\ge R_0$ the loss in the decoding row is at most
$$
\frac{\log(R/\theta_-+1)+1+\log2}{R}
 +\frac{\log2}{1-(1-\theta_-)z}\,e^{-R\mathcal I}
 +b_{\rm len}\log2\,\frac{25}{2}\,e^{-\delta_{\rm ov}R/2},
$$
where $z=(b_{\rm len}-1)/(b_{\rm len}(1-\theta_-))$ and $\mathcal I=b_{\rm len}\log z-\log(\theta_-z/(1-(1-\theta_-)z))$. The terms are the total-gap entropy, its Chernoff tail, and the real overshoot tail. For the last term, $\mathbb E[2^{-G_1/2}]=\theta/(\sqrt2-1+\theta)$ increases in $\theta\le 51/100$, so subadditivity gives $\mathbb E[Y_r^{1/2}]\le \mathbb E[2^{-G_1/2}]/(1-\sqrt3\,\mathbb E[2^{-G_1/2}])<25/2$. Each displayed loss decreases for $R\ge R_0$. The averaging costs with anchor $J_2$ are $2\log3/(R_0-1)$ and $(c-1)\log3/(R_0\log(c/(c-1)))$. The twelve panels in Appendix A certify positive slack after those costs at $R_0=160000$ and $K=101/100$. Therefore
$$
J_n\le J_2(cR_0/n)^K\quad(n\ge\lceil ceR_0\rceil).
$$

For the uniform moment, the conditional digit cap follows by taking posterior mixtures of the depth-two conditional laws, as in [9]. Put $v=1-\theta$. After a permutation the first two entries are $v^3/(1+v^2+v^4)$ and $v/(1+v^2+v^4)$. The third completes mass one. In this window the scaled cap is $8/5$ and $J_2<31/100$. The root-conditioned entropies agree by the unit scaling $x\mapsto x/2$. Convexity and the prefix mixture bound every positive-mass cylinder's conditional density entropy by the common root entropy, at most $Q_{\rm loc}=(31/100)(m_0-2+1+cR_0/(K-1))$, using the maximum conductor to choose $m_0=\lceil ceR_0\rceil$. Summability of $I_n$ supplies the density and the finite entropy needed here. Stop within a cylinder when its relative density ratio first exceeds $e^L$. Its stopped exceptional mass under $\mu_\theta$ is at most $Q_{\rm loc}/(L-1)$, by applying the nonnegative entropy function $x\log x-x+1$ to the stopped martingale. Overshoot of the log ratio is bounded by $\log(8/5)$. Restart in each stopping cylinder. The local moment is bounded by the sum of a geometric progression with initial factor $e^{\delta_0(L+\log(8/5))}$ and ratio at most that factor times $Q_{\rm loc}/(L-1)$. Take $L=19901313$, $\delta_0=1/(2(1+L))$, and bound the initial factor by $7/4$. Restoring the root density costs at most $(300/149)^{\delta_0}$. The resulting exact upper bound is below $4.20$.

For the smaller tilt window use $K=21/10$ and the 100 panels in Appendix A. To bound $\Phi_c(K)$, write $u=1+x$ and integrate $x^K(1+x)^{-K}$ on $[0,c-1]$. Jensen supplies a lower bound on that integral at the mean $(c-1)(K+1)/(K+2)$ of the normalized $x^K$ law. The chord joining the two endpoint values of $(1+x)^{-K}$ supplies an upper bound. The certified budgets yield $I_n\ll (n+1)^{-21/10}$, so Pinsker's inequality along the martingale gives $\|\mu_{\theta,r}-W_m\,dm_3\|_{\rm TV}\ll m^{-1/20}$, using the projected measure at depth $r$. For the tilted law on canonical representatives the distance of the reduction modulo $2^j$ from uniform is at most $2^j/3^{r-m}+C m^{-1/20}$. Indeed the depth-$m$ approximation is constant on each progression of step $3^m$ in a complete set of depth-$r$ representatives. Modulo $2^j$, every such progression has event probability within $2^j/3^{r-m}$ times the uniform event mass, by coprimality. For the fixed-total comparison the factor $C\sqrt{k}$ multiplies the additive error as well. Translate by the packet base and allow the bounded number of signed lifts. The fixed-weight law is dominated by $C\sqrt{k}$ times the corresponding Syracuse law. These facts give the asserted linear comparison.

### 2.2. Cascade, transfer, and terminal height

Put $\rho_0=\frac12\log_2 3$, $\eta=\delta_0/(1+\delta_0)$ and $K_H=\log_2 H$. Choose a small buffer $b>0$ and an odd-count tolerance $\tau>0$ with $\tau\log_2 3<b/2$. The stage lengths are $k_1=\lfloor (1-b)K_H\rfloor$ and $k_{j+1}=\lfloor(\rho_0-b)k_j\rfloor$. The first partition into dyadic blocks discards at most two partial blocks. In each block discard weights with $|r-k_j/2|>\tau k_j$, and also discard real gap sums $Y_r>2^{\tau k_j}$. The probability of these local failures is $O(\sqrt{k_j}\exp(-c_0\tau^2 k_j))$ for a fixed $c_0>0$, by Hoeffding and the real overshoot estimate above after conditioning.

A fixed-weight packet lies in $O_q(1)$ intervals of length $3^r$. Partition them into blocks of length $2^{k_{j+1}}$ and at most two edges per interval. The next failure set has uniform relative size $O_q(2^{k_{j+1}}/3^r+\eta_{j+1})$ in each current hull, where $\eta_{j+1}$ is the worst uniform failure on a complete next block. The moment bound and Hölder, together with pointwise domination and the bounded lifts, give
$$
\eta_j\le C_q\sqrt{k_j}\left(e^{-c_0\tau^2 k_j}
              +(2^{k_{j+1}}/3^r+\eta_{j+1})^\eta\right).
$$
In this inequality one takes the maximum of the edge ratio over retained weights. Each ratio is exponentially small in $b k_j$. For fixed stage count $J$, all stage lengths are positive multiples of $K_H+O(1)$ for large $H$, so backward substitution yields a power saving. The total $t_*=\sum_{j=1}^J k_j$ is at most $\gamma_0^{-1}K_H$. By first taking $J$ large and then $b,\tau$ small, one makes $t_*/K_H$ arbitrarily close to $\gamma_0^{-1}$.

For a retained input, stage $j$ has slope $F_j=3^{r_j}/2^{k_j}<1$ and translation $qY_{r_j}$, bounded by $|q|2^{\tau k_j}$. For each weight tuple the endpoint lies within
$$
H\,\prod_{j=1}^J F_j+|q|\sum_{j=1}^J 2^{\tau k_j}
$$
of $X\prod_j F_j$. This is $O_{q,\varepsilon}(H^{\varepsilon/2})$ if the parameters approximate the cap sufficiently closely. The coefficient on $X$ is at most $H^{-1+\varepsilon/2}$. There are at most $(1+K_H)^J$ weight tuples, proving the fixed-stage assertions by absorbing constants using the exponent slack. Bounded $H$ can be covered by increasing the exception constant.

For the subpolynomial version take $J=\lfloor v\log K_H\rfloor$, $b=K_H^{-u}$ and $\tau=b/10$, for fixed sufficiently small $v>0$ and $0<u<v|\log\rho_0|/4$. Choose $v$ so that $k_J\ge K_H^{3/4}$ and $\eta^J\ge K_H^{-1/4}$ for large $H$. Backward substitution now gives $\eta_1\le\exp(-K_H^{\zeta_1})$ for a fixed $\zeta_1>0$. Indeed each local exponent before Hölder is bounded below by a constant times $K_H^{3/4-2u}$, and the logarithmic prefactors over the recursion contribute $O(J\log K_H)$ to its logarithm. The initial discarded edges obey the same bound after reducing $\zeta_1$. The total deficit of the horizon from $\gamma_0^{-1}K_H$ is $O(bK_H+\rho_0^J K_H+J)$, by summing the geometric recursion with bounded floor errors. The endpoint radius and the number of weight tuples are thus bounded by $\exp(K_H^{1-\zeta_2})$ for some $\zeta_2>0$. Reducing $\zeta$ absorbs fixed factors and the switch to natural logarithms. These two choices of parameters give separate exception bounds.

For the arithmetic progression, intersect the full-interval exceptional set with the given class. The class contains at least $H/(2\ell)$ starts for sufficiently large $H$, yielding the stated power saving without a coprimality hypothesis on $\ell$. The direct block transfer also follows from the parity bijection for odd $\ell$ and the deterministic first $v_2(\ell)$ steps for even $\ell$. The Baker–Harman–Pintz [3] lower bound gives $\gg X^{21/40}/\log X$ primes in the forward interval. In the backward-interval convention apply it at $Y=X+X^{21/40}$ and discard at most $1+Y^{21/40}-X^{21/40}=O(1+X^{1/20})$ integers below $X$. Applying the integer bound gives an exceptional proportion tending to zero there, and the height is $O_\varepsilon(X^{19/40+\varepsilon})$ after adjusting $\varepsilon$. The prime conclusion uses the full-integer exceptional set.

## 3. Shannon entropy and deterministic image size

**Theorem 2.** For every odd $a\ge3$ and integer $Q\ge1$, let $Z_t=T_{a,1}^t(\mathbf U_{[Q2^t,(Q+1)2^t)})$. For any independent identically distributed positive gap law, the cylinder increments $\Delta_m(a)=H_1(Y_m\bmod a^m)-H_1(Y_{m-1}\bmod a^{m-1})$ increase to $(\log_2 a)\dim_e(\mu^{(a)})$. For the fair geometric law,
$$
\lim_{t\to\infty}\frac{H_1(Z_t)}t
=\frac12\sup_{m\ge1}\Delta_m(a)
=\frac{\log_2 a}{2}\dim_e(\mu_{1/2}^{(a)}).
$$
At $a=5$,
$$
\limsup_{t\to\infty}H_2(Z_t)/t<0.933445<0.943689<\lim_{t\to\infty}H_1(Z_t)/t.
$$
For $a=3$, the limit of $t^{-1}\log_2|\operatorname{supp} Z_t|$ is $b_3=\theta_{\rm ent}\log_2 3\approx0.96538444$, where $B(\theta_{\rm ent})=\theta_{\rm ent}\log_2 3$ and $\theta_{\rm ent}\in(1/2,1)$. This support result also holds for $Q=0$. For every odd $a\ge5$ and $Q\ge1$, the Shannon limit and hence the lower deterministic support rate exceed $0.965987$. For every $\varepsilon>0$ there is a fixed integer $J$ such that the full $3x+1$ image of any integer interval $[X,X+H)$ with $X\ge0$, $H\ge2$, at time $J\lceil\log_2 H\rceil$ has size $O_\varepsilon(H^{B(\log_3 2)+\varepsilon})$, with $B(\log_3 2)\approx0.94995553$. For $3x+1$, every fixed $\lambda\ge0$ also satisfies
$$
\lim_{H\to\infty}\frac{H_1(T_{3,1}^{\lfloor\lambda\log_2 H\rfloor}(\mathbf U_{[X,X+H)}))}{\log_2 H}
=\max(0,1-\gamma_0\lambda)
$$
uniformly in integer $X\ge1$.

### 3.1. Coupling entropy to adic digits

The stationary recursion is $Y\stackrel{\rm law}=2^{-G}(1+aY')$, with $Y'$ independent of $G$ and of law $\mu^{(a)}$. In particular the laws of $Y_m\bmod a^m$ are consistent projections. The affine map for a fixed independent leading gap is a bijection from a level-$m$ cylinder space to its image at level $m+1$, commuting with the respective lower projections. Thus conditioning on that gap gives
$$
\Delta_{m+1}(a)
=H_1(Y_{m+1}\bmod a^{m+1}\mid Y_{m+1}\bmod a^m)
\ge\Delta_m(a).
$$
The increments are bounded by $\log_2 a$, and their mean converges to their supremum. This proves the entropy-dimension formula with the cylinder definition of $\dim_e$.

Extend the right-to-left parity bits of a uniform word of length $t$ by an infinite independent fair tail. Let $R$ count its ones. On this coupling the endpoint residue is $Y_R\bmod a^R$. With $Q\ge1$ the bands $[a^R Q,a^R(Q+1))$ are disjoint, and the induction in Section 2 gives the endpoint as a bijective encoding of $(R,Y_R\bmod a^R)$. Put $m_-=\lfloor t/2-t^{2/3}\rfloor$ and $m_+=\lceil t/2+t^{2/3}\rceil$. Except with probability $\exp(-\Omega(t^{1/3}))$, $m_-\le R\le m_+$. On this event, $Z_t$ determines $Y_{m_-}\bmod a^{m_-}$, and the pair $(R,Y_{m_+}\bmod a^{m_+})$ determines $Z_t$. The entropy cost of disclosing the event is at most one bit. The cost of the exceptional laws is bounded by their probability times $O_a(t)$, since each variable has at most exponentially many values. Since $H_1(R)\le\log_2(t+1)$, these two couplings bound $H_1(Z_t)$ between the cylinder entropies at depths $m_-$ and $m_+$ up to $o(t)$. This gives the required limit.

For Rényi order two, the equal-weight endpoint fibers also enumerate balanced collisions in $\mathbb Z_2$, by the no-wrap identity of Section 4. Therefore $H_2(Z_t)=t-\log_2 S_t(a)$, where $S_t(a)=\sum_d P_t^{(a,1)}(d)$. The collision lower bound in Theorem 3 gives the upper rate $1-\log_2((3+\sqrt5)/5)$ at $a=5$. The certified upper enclosure for this rate and the lower bound for $\Delta_4(5)/2$ give the strict chain in the statement.

### 3.2. Full support, the comparison for all odd multipliers, and repeated contraction

For $a=3$ every weight-$r$ band contains at most $\min(\binom{t}{r},2\cdot3^{r-1})$ targets for $r>0$, since its last odd term is a unit modulo $3$. The largest exponential rate in the sum is $\max_{u\in[0,1]}\min(B(u),u\log_2 3)=b_3$. For a matching lower bound fix $\theta<\theta_{\rm ent}$ and $r=\lfloor\theta t-t^{2/3}\rfloor$. The full entropy dimension of $\mu_\theta$ from [9] gives $H_1(Y_r\bmod3^r)=r\log_2 3-o(r)$. The mean length $r/\theta$ leaves a buffer of order $t^{2/3}$ below $t$. With probability tending to one, $L_r\le t$. Filling the rest of the length-$t$ word by zeros gives an actual weight-$r$ word on this event, and each residue then gives one distinct image in the fixed $r$ band. The entropy bound for that event implies at least $2^{r\log_2 3-o(r)}$ distinct residues, also at $Q=0$. Letting $\theta$ increase to $\theta_{\rm ent}$ proves the limit.

For $h=h_a$, the first entropy increment is that of $G_1$ reduced to representatives $1,\dots,h$. Put $z=2^{-h}$. The weights are $2^{-j}/(1-z)$ with mean $2-hz/(1-z)$, so half the entropy is
$$
F(h)=1-\frac{h\,2^{-h}}{2(1-2^{-h})}+\frac12\log_2(1-2^{-h}),\qquad
F'(h)=\frac{h(\log 2)\,2^{-h}}{2(1-2^{-h})^2}.
$$
For $h\ge7$ the value at seven suffices. For smaller orders, $a$ divides one of the six integers $2^j-1$ for $1\le j\le6$. Removing $a=1,3$ yields $5,7,9,15,21,31,63$. The finite lower bounds in Appendix B use a pointwise lower vector for the child mass and a pointwise upper vector for that mass in the denominator of $\log_2(\text{parent}/\text{child})$. The child upper vector is the lower vector plus its total deficit. The replay truncates a negative logarithm estimate to zero because the true parent mass bounds the true child mass. Using $36$ gaps and downward integer rounding at scale $2^{64}$ accounts for every missing mass. The minimum of the resulting lower bounds and $F(7)$ exceeds $0.965987$.

For repeated contraction, this elementary fixed-linear-horizon $J\lceil\log_2 H\rceil$ argument recovers the $B(\log_3 2)+\varepsilon$ exponent of Leen's recursive compression [8], without invoking the ineffective quadratic-horizon Subspace-Theorem compression of [25], [27]. Cover any interval of length $H$ by at most two aligned blocks of length $2^k$, $k=\lceil\log_2 H\rceil$. The one-stage uniform support bound gives exponent $b_3$. Given a bound with exponent $b$ at a fixed multiple of $k$, choose $u\in(1/2,\log_3 2)$ solving $B(u)=b u\log_2 3$. After $k$ initial steps, the words with $r>uk$ number $O((k+1)2^{kB(u)})$. Each other weight occupies an interval of length $3^r$. Apply the previous uniform support bound in each such interval, then iterate until the common horizon, which is possible since $\lceil r\log_2 3\rceil\le k$. Subsequent maps can only decrease the size of a fixed image set. The resulting exponent is $B(u)$ up to a polynomial in $k$. Iterating the exponent map from $b_3$ decreases to its fixed point $B(\log_3 2)$, by continuity and strict decrease of $B(u)/u$ on this range. Use a finite number of stages and absorb the polynomial factors using the desired $\varepsilon$.

### 3.3. Unaligned Shannon law

For $\lambda<\gamma_0^{-1}$ run the same short-interval schedule as in Section 2, with $q=1$, but stop at the requested horizon, shortening the last stage if needed. For each fixed $\lambda>0$ the buffers may be chosen arbitrarily small with all used stages of lengths proportional to $\log_2 H$ for large $H$. At a value of $\lambda$ equal to a limiting partial sum, choose the buffers so that the final shortened stage has a positive constant fraction of $\log_2 H$. The terminal radius estimate bounds a retained image by $H^{1-\gamma_0\lambda+O(b+\tau)}$ times a polynomial in $\log H$, taking $b,\tau$ small relative to $1-\gamma_0\lambda$. The excluded probability is $O(H^{-c})$ and can contribute at most $O(H^{-c}\log H)$ to the entropy, after the one-bit event flag.

For the reverse bound, take a target set of size $H^{1-\gamma_0\lambda-\xi}$ for fixed $\xi>0$. In the last-stage input interval, let $L$ be the number of complete aligned blocks and $k_{\rm end}$ the last-stage length. For a fixed weight $r$, the $L$ image bands are pairwise disjoint since their quotients are distinct, including quotient zero. Thus the sum of intersection sizes with the target set over all these bands is at most the size of the target set. Jensen and the within-block Hölder bound give
$$
\Pr(\text{target set at the end}\mid r)
\le C\sqrt{k_{\rm end}}\big(|\text{target set}|/(L3^r)\big)^\eta
$$
for a uniform draw from the complete blocks. If the last stage starts from an interval of length $3^{r_{\rm prev}}$, then $\log_2 (L3^r)=r_{\rm prev}\log_2 3-k_{\rm end}+r\log_2 3+O(1)$, and the edge ratio is exponentially small by the schedule. With only one stage, the same expression is $\log_2 H-k_{\rm end}+r\log_2 3+O(1)$. In both cases this exponent is $(1-\gamma_0\lambda)\log_2 H+O((b+\tau)\log H)$, by the geometric stage recursion. Take $b,\tau$ small compared with $\xi$ and propagate the resulting power saving backwards by the same failure-set estimate. Applying this to the atoms with mass above $H^{-(1-\gamma_0\lambda-\xi)}$ proves the entropy lower bound. Time zero is exact. For $\lambda\ge\gamma_0^{-1}$, monotonicity in time and the limit as $\lambda$ approaches the cutoff from below give rate zero.

![Compression rates and the Shannon–Rényi separation](supplement/figures/fig1_entropy_vs_support_and_a5.png)

*Figure 1. Multiplier three separates the Shannon rate on aligned dyadic blocks, the one-horizon support rate, and the repeated-iteration support upper exponent. At multiplier five the plotted markers bound the Rényi and Shannon rates from opposite sides. The all-odd bound compares the Shannon rates for $a\ge5$ with deterministic support at $a=3$.*

## 4. The Bochner law and its three phases

**Theorem 3.** For every odd $a\ge3$ and odd $q$ coprime to $2a$, consider equal-time coalescence on $\mathbb Z_2$ with Haar initial position and fixed integral difference $d$. The limiting coalescence probability $P_\infty^{(a,q)}(d)$ is the Fourier coefficient of a probability measure $\sigma_\infty^{(a,q)}$ on $\mathbb T$. It is the normalized $|q|$-fold pullback of $\sigma_\infty^{(a,1)}$, and
$$
(\times2)_*\sigma_\infty^{(a,q)}
=\tfrac12\sigma_\infty^{(a,q)}+\tfrac12(\times a)_*\sigma_\infty^{(a,q)},
\qquad \operatorname{Atoms}(\sigma_\infty^{(a,q)})\subseteq |q|^{-1}\mathbb Z/\mathbb Z .
$$
At $a=3$, the measure is uniform on that grid. At $a=5$, the measure is atomless and admits no essentially bounded density on any neighborhood of any grid point. For every odd $a\ge7$ it has density $w_{a,q}\in H^{1/50-\varepsilon}(\mathbb T)$ for every $\varepsilon>0$. It belongs to $L^p(\mathbb T)$ for $1\le p<25/12$ and also for $1\le p<\frac12\log a$. For $q=1$, on every aligned dyadic block with $Q\ge1$, the exact-horizon fiber counts $M_t^{(a,1)}(x)$ obey
$$
\sum_x M_t^{(a,1)}(x)^2=2^t S_t(a)\ge 1+\sum_{r=1}^t\binom{t}{r}^2/\phi(a^r)
\asymp_a t^{-1/2}(1+1/\sqrt a)^{2t}.
$$
The growth factor of the lower bound exceeds $2$ exactly for $a<3+2\sqrt{2}$.

### 4.1. Positive definiteness, harmonicity, and atom support

Distinct odd counts give distinct affine slopes, so any such equality on fixed cylinders requires one value of the Haar quotient and has measure zero. Balanced equal-time merger is an equivalence relation at each depth, and the equivalence relations increase. The pointwise kernel on translates $z+n$ is thus a Gram matrix of class vectors. Integrating in $z$ makes it stationary with positive-definite coefficient sequence $P_t$, and monotone convergence gives the same properties for $P_\infty$. Bochner's theorem applies. Splitting an even displacement $2d$ according to the first parity gives
$$
P_t^{(a,q)}(2d)=\tfrac12 P_{t-1}^{(a,q)}(d)+\tfrac12 P_{t-1}^{(a,q)}(ad).
$$
Each new base is Haar because the branch slope on the quotient is an odd unit. This proves the harmonic equation. At equal odd count the word formula gives $a^r d=q(C(w)-C(w'))$, so $|q|$ divides $d$. Multiplication by signed $q$ is a Haar-preserving conjugacy from shift one to shift $q$, giving the pullback identity for every horizon.

For completeness the harmonic equation and the two-step pairing also give an atom-support proof. At an irrational frequency $\xi$, the shells $2^j a^{\mathbb Z}\xi+\mathbb Z[1/(2a)]\bmod1$ are disjoint across $j$, since $a$ is odd. Inverse doubling moves the shell index by one, and inverse multiplication by $a$ preserves it. Hence all of their masses agree and vanish. On rational frequencies the shells of strictly positive $2$-valuation of the denominator also have equal masses, so those vanish. On odd denominators, doubling preserves the valuations at all primes dividing $a$. The harmonic equation then makes the distribution of those valuations invariant under multiplication by $a$. Repeated application removes these factors from each denominator, leaving only denominators coprime to $2a$. Within a fixed such denominator, the harmonic maximum principle gives constant mass on each finite orbit under the units $2$ and $a$.

Let $F_n$ be the translate class vectors in the integrated Gram construction at infinite horizon. The cyclic Hilbert space generated by $F_0$ identifies $F_n$ with the exponential of frequency $n$ in $L^2(\sigma_\infty)$. At an atom $\xi$ of denominator coprime to $2a$, averages of $e^{-2\pi i(4n+j)\xi}F_{4n+j}$ converge in norm to the same atom projection for all residues $j$, since only one supported frequency maps to $4\xi$ under quadrupling. The equality still holds when restricting the Gram representation to $z\in4\mathbb Z_2$. On this event choose residues $(j_1,j_2)=(1,2)$ if $a+q$ is divisible by $4$ and $(2,3)$ otherwise. Their two-step images are $a(u+n)+b_j$ at $z=4u$, where the two offset pairs are $((a+q)/4,(a+q)/2)$ and $((a+q)/2,(3a+q)/4)$. Both branches have one odd step. Set $h=b_{j_2}-b_{j_1}$. In the restricted representation, the tail Gram kernel is a Haar copy at translate $an+b_j$. Its unique supported frequency over $4\xi$ under multiplication by $a$ is the atom $\upsilon=a^{-1}(4\xi)$ in the same finite orbit. The two limits therefore differ only by their phases $e^{2\pi i(b_j\upsilon-j\xi)}$ with the same nonzero norm. Their equality forces $h\upsilon=(j_2-j_1)\xi$. Multiplication by $a$ gives $(4h-a(j_2-j_1))\xi=0$, and the parenthesis equals $q$ or $-q$. This proves the claimed support.

### 4.2. The collision threshold

At $q=1$, two weight-$r$ endpoints in the canonical block lie in $[0,a^r)$. Congruence modulo $a^r$ is equality there. A balanced pair in the canonical block makes one cylinder of mass $2^{-t}$ at its difference. There are no balanced mergers with a nonzero quotient lift because the canonical endpoint difference has magnitude less than $a^r$. The bands for $Q\ge1$ separate distinct weights. This proves the fiber identity in Theorem 3. For $r>0$ all endpoints are units modulo $a^r$, since only the last odd term survives reduction modulo $a$. Apply Cauchy–Schwarz to the $\phi(a^r)$ unit cells independently for each $r$.

The weighted binomial sum without the constant factor $a/\phi(a)$ equals $(1+1/\sqrt a)^{2t}$ times the collision probability of two independent $\operatorname{Bin}(t,1/(1+\sqrt a))$ variables. This collision probability is of order $t^{-1/2}$ by Stirling, or by the Legendre identity
$$
\sum_{r=0}^t \binom{t}{r}^2 a^{-r}
=((a-1)/a)^t\,\mathcal L_t((a+1)/(a-1)),
$$
where $\mathcal L_t$ is the degree-$t$ Legendre polynomial. To see the order directly, the maximum binomial atom is $O(t^{-1/2})$ and Chebyshev followed by Cauchy–Schwarz yields the lower bound on a window of $O(\sqrt t)$ atoms. The factor exceeds $2$ if and only if $\sqrt a<1+\sqrt2$. For $a=5$, the Fejér mean at zero with length $2^{t+1}$ is at least $S_t(5)/2$, because $P_\infty\ge P_t\ge0$ and $P_t$ is supported in $|d|<2^t$. If there were a bounded density on a neighborhood of zero, the Fejér integral over that neighborhood would be bounded by its essential supremum, and the integral outside it would be bounded by the total mass times the supremum of the off-neighborhood kernel. This contradicts exponential blow-up. The normalized pullback gives the result at every grid point.

### 4.3. Pair-chain bounds and density

At $q=1$ orient the pair so that the second coordinate has the larger odd count. Write $(s,D)$ for the difference in counts and the affine offset relation $y=a^s x+D$. Haar parity gives the following two equiprobable children:
$$
\begin{array}{ll}
(s,D/2),\ (s,(aD+1-a^s)/2) & (D\ {\rm even}),\\
(s+1,(aD+1)/2),\ (s-1,(D-a^{s-1})/2) & (D\ {\rm odd},\ s>0),\\
(1,(aD+1)/2),\ (1,(1-aD)/2) & (D\ {\rm odd},\ s=0).
\end{array}
$$
The new quotient on each branch is Haar. Absorption is at $(0,0)$. For the positive function
$$
V(s,D)=\omega_s\left(b+|(a-2)D/a^s-1|\right)^{-\vartheta},
\qquad
\omega_0=g_*,\quad \omega_s=\varrho^{-s}\ (s>0),
$$
we verify $\mathbb E[V(\text{child})]\le V(s,D)$ at every nonabsorbing state. The tuples $(\vartheta,\varrho,b,g_*)$ are $(1/25,33/32,5/2,1)$ for $a=5$ and $(13/25,33/25,17/10,11/10)$ for every odd $a\ge7$.

Here is the reduction to the finite inequalities in Appendix C. For $s>0$, use $z=(a-2)D/a^s$. In the even case the children in $z$ coordinates are $z/2$ and $(az-(a-2)(1-a^{-s}))/2$. In the odd case they are $z/2+(a-2)/(2a^{s+1})$ and $(az-(a-2))/2$. Between the parent and child kinks, each child denominator divided by the parent is affine in the reciprocal parent denominator. If the parent denominator is $B_0$, the child denominators $B_i$ and the level weight ratios $v_i$, the ratio to check is
$$
\tfrac12 v_1(B_0/B_1)^\vartheta+\tfrac12 v_2(B_0/B_2)^\vartheta .
$$
It is convex in the reciprocal parent denominator on each such segment. It suffices to check the endpoints or their adjacent lattice points. For even $D$ at positive $s$, the kinks are $1$, $2$, and $z_s=1-a^{-s}(1-2/a)$. At $z=1$ the ratio is bounded by the row for the last of these three kinks: $B_0=b$ there, the first child denominator is $b+1/2$, and the second is at least $b$. For odd $D$ at $s\ge2$, the kinks are $1$ and $2-(a-2)/a^{s+1}$. The uniform bounds use $a^{-s}\le a^{-2}$ in the even case and $a^{-(s+1)}\le a^{-3}$ in the odd case, retaining the positive contribution to the second child denominator at $z=2$ for the even case. At $s=1$ and odd $D$, check the adjacent odd lattice points and the endpoints at infinity. At $s=0$ and nonzero even $D$, the nearest candidates are $\pm2$ and the endpoints at infinity. The $s=0$ odd case uses concavity of $x^\vartheta$: the average of the two ratios $B_0/B_i$ is at most $2$ if $(b-1)(a-2+2b)\ge(1+2/a)^2$. To verify this, put $u=(a-2)|D|\ge a-2$ and $B_{\rm den}=b+u/2$. The two denominators are $B_{\rm den}\pm(1/2+1/a)$ up to their signs under the absolute value, which are fixed because $u\ge3$. The larger parent denominator is $b+u+1$. The inequality $(b+u+1)B_{\rm den}/(B_{\rm den}^2-(1/2+1/a)^2)\le2$ is equivalent to $2(b-1)B_{\rm den}\ge 4(1/2+1/a)^2$.

For $a\ge9$, the table bounds the even rows, the odd kink rows, and the $s=0$ rows at $a=9$ using $z$ coordinates and the decreasing bounds on $a^{-1}$ and $1/(a-2)$. For the $s=1$ odd rows use $x=1/a\in[0,1/9]$. At $D=3$ the first denominator ratio $(b+2-6x)/(b+1/2-5x/2-x^2)$ is decreasing in $x$, and the second $(b+2-6x)/(b+1/x-3)$ is increasing. The derivative numerators are $-6(b+1/2)+(5/2)(b+2)+2(b+2)x-6x^2$ and $b+2-12x-6(b-3)x^2$ after clearing the positive denominators. At $D=1$ the parent is $b+2x$, and its child denominators are at least $b+1/2$ and $b+1$. At $D=-1$ the parent is at most $b+2$, and its child denominators at least $b+(3/2)(1-x)$ and $b+a-1$. All bounds then reduce to rational powers. The maximum at $a=5$ satisfies $0.99998445<263995896233/264000000000<0.99998446$. The bounds for $a=7$ and $a\ge9$ are below $994/1000$ and $993/1000$ respectively.

The stopped supermartingale gives $P_\infty^{(a,1)}(d)\le V(0,d)/V(0,0)=O_a(|d|^{-\vartheta})$. At $a=5$, Wiener's lemma gives atomlessness. At odd $a\ge7$, $\sum_d(1+|d|^2)^{1/50-\varepsilon}|P_\infty(d)|^2$ is finite. This proves the Sobolev statement and its $L^p$ consequence by one-dimensional embedding. For odd $a\ge25$ use the all-shift estimate of Theorem 1(2) in [21] with exponent $1-2/\log a$ and Hausdorff–Young. For $7\le a<25$ the claimed range $p<\frac12\log a$ is already covered. Pullback preserves these classes for fixed $q$. Finally [6], [7] give almost-sure absorption at multiplier three for unit displacement. Haar translation and a finite union over adjacent shifts extend it to any fixed integer displacement, giving the pure point phase.

![Three spectral phases and harmonic exponent brackets](supplement/figures/fig2_bochner_three_phase_and_singularity.png)

*Figure 2. The silver ratio is the threshold of the collision lower bound for $q=1$. The classifications extend by pullback to coprime signed $q$. The root intervals describe candidate power exponents for harmonic balance. The atomless phase at $a=5$ allows a singular measure.*

## 5. Wiener structure and harmonic singularity exponents

**Theorem 4.** For every odd $a\ge3$, put $q=1$. The coefficients $P_\infty(d)=P_\infty^{(a,1)}(d)$ satisfy an isotropic pointwise decay ceiling of one, even on odd displacements. The exact odd-ray and primitive-collision identities are
$$
\sum_{d\ge1}P_\infty(d)=2\sum_{\substack{d\ge1\\d\ {\rm odd}}}(v_a(d)+1) P_\infty(d)
$$
and
$$
\|\sigma_\infty^{(a,1)}\|_{A(\mathbb T)}
=1+4\sum_{m\ge1}
 \sum_{\substack{u_1=1,\ u'_1\ge2\\Y_m(\mathbf u)\equiv Y_m(\mathbf u')\bmod a^m}}
 2^{-\max(S(\mathbf u),S(\mathbf u'))}
\le \sup_{m\ge1}(3+2\sqrt{2})^m\sum_{x\bmod a^m}\widetilde\mu_{a,m}(x)^2.
$$
Here the norm means the extended absolute Fourier sum and $v_a(d)=\max\{j:a^j\mid d\}$, even for composite $a$. Both gap vectors lie in $\mathbb Z_{\ge1}^m$ and $S$ denotes their total length. The measure $\widetilde\mu_{a,m}$ is the level-$m$ projection of the Syracuse law with geometric ratio $2^{-1/2}$. A finite supremum implies a Wiener-algebra density. The normalized cross-energy at slope $2$ and offset $-1/2$ stays bounded below by $2^{-3/2}$ at all depths $m\ge2$. The arithmetic offsets in the exact tilted-energy increments below are separated from exact finite-prefix resonances. For odd $a\ge5$, a local power singularity of exponent in $(0,1)$ with bounded contributions from other preimages obeys the harmonic balance precisely at $s_*(a)$, dual to the decay exponent $\delta_*(a)=1-s_*(a)$. For a localized power profile with an absolutely continuous remainder of integrable derivative, its Fourier asymptotic has this complementary exponent.

### 5.1. Odd rays and the primitive sum

The two length-$(kh_a+1)$ words having a single odd step—one at the first index ($10^{kh_a}$) and the other at the last index ($0^{kh_a}1$)—both have odd count one and constants $1$ and $2^{kh_a}$, producing the odd shift $d_k=(2^{kh_a}-1)/a$. The corresponding cylinder gives
$$
P_\infty(d_k)\ge 2^{-(kh_a+1)}=\frac1{2(ad_k+1)}.
$$
The harmonic law also yields $P_\infty(2^j d)\ge2^{-j}P_\infty(d)$. These bounds rule out isotropic power decay with exponent greater than one. Iterating the harmonic law gives $P_\infty(2^k d)=2^{-k}\sum_{j=0}^k\binom{k}{j}P_\infty(a^j d)$. Sum first in $k$ using $\sum_{k\ge j}\binom{k}{j}2^{-k}=2$. Then sum over odd $d$. The multiplicity of a term indexed by odd $d'$ is exactly $v_a(d')+1$. All rearrangements use nonnegativity.

In a collision between two distinct balanced words, strip their maximal common parity suffix. Appending $0$ leaves $(r,C)$ unchanged, and appending $1$ changes it to $(r+1,aC+2^t)$ for a previous horizon $t$. Thus a common suffix preserves and reflects collision congruence. Every primitive pair ends in different bits. At primitive horizon $k$, these words have reversed gap vectors with $u_1=1$, $u'_1\ge2$ in one orientation, and $\max(S(\mathbf u),S(\mathbf u'))=k$, after common initial zeros are stripped. To account for these zeros, note that adding them multiplies both constants by the same power of two, and their number may be any nonnegative integer. The resulting sum of their weights is $\sum_{\ell\ge0}2^{-(k+\ell)}=2^{1-k}$. The two orientations double this again. At any finite horizon the choices for the common suffix cancel its weight. Using $S_t(a)=2^{-t}\sum_{r,c} M_t(r,c)^2$ from Section 4, with $M_t(r,c)$ the number of words of weight $r$ and constant $c\bmod a^r$, monotone convergence now gives the displayed primitive series.

### 5.2. Silver-ratio collision energy

Let $\mathcal R=3+2\sqrt2$. The tilted gap weights are $\pi_j=(\sqrt2-1)2^{-j/2}$ for $j\ge1$. The sum of their squares is $(\sqrt2-1)^2=\mathcal R^{-1}$. Put $I_m=\mathcal R^m\sum_x\widetilde\mu_{a,m}(x)^2$. Among tilted pairs at level $m$ with equal leading gap, the collision contribution to $I_m$ is exactly $I_{m-1}$, by this sum and the affine recursion. In the other pairs orient the smaller first gap first, and write the difference of the gaps as $j h_a$ with $j\ge1$, forced by the leading digit. For independent $Y,Y'$ of the tilted level-$(m-1)$ law, put $b_j=2^{-j h_a}$ and $\alpha_j=(b_j-1)/a$. Summing the common first-gap factor gives
$$
I_m-I_{m-1}
=2\sum_{j\ge1}2^{-j h_a/2}\mathcal R^{m-1}
 \Pr(Y\equiv b_jY'+\alpha_j\bmod a^{m-1}).
$$
Equivalently, group the off-diagonal pairs by subtracting the common initial gap shift until the smaller gap is $1$. The oriented pair terms then have weight $4\cdot2^{-(S(\mathbf u)+S(\mathbf u'))/2}$. The inequality $\max(S,S')\ge(S+S')/2$ bounds each primitive term by its counterpart. Since $I_0=1$, summing the differences proves the claimed majorant. Finite-group Parseval also gives $I_m=(\mathcal R/a)^m\sum_{\xi\bmod a^m}|\widehat{\widetilde\mu}_a(\xi/a^m)|^2$.

To see the obstruction, define the normalized cross-energy by $I_m(b,\alpha)=\mathcal R^m\Pr(Y_m\equiv bY'_m+\alpha\bmod a^m)$ for independent tilted cylinders. In $I_m(2,-1/2)$ the pair of first gaps $(1,1)$ carries normalized weight $1/2$ and leaves slope $2$ and offset zero. At the next digit, summing the branches with $u'_2=u_2+1$ carries normalized weight $2^{-1/2}$ and leaves the diagonal condition. Consequently $I_m(2,-1/2)\ge 2^{-3/2} I_{m-2}\ge2^{-3/2}$. This point has nonzero offset modulo $a$ and excludes uniform decay on the family of all nonzero-offset pairs.

An exact prefix resonance is a pair $(b,\alpha)$ with $b=2^{S(\mathbf v')-S(\mathbf v)}$ and $\alpha=Y_m(\mathbf v)-bY_m(\mathbf v')$ for two prefixes of equal length $m$. If $(b_j,\alpha_j)$ were such a pair, prepending $1$ and $1+jh_a$ would give two distinct length-$(m+1)$ gap vectors of the same total length $L$ and with identical real Syracuse sum. Reversing them into length-$L$ parity words would give identical constants $C(w)$ and identical odd count. This contradicts parity-residue bijectivity since the starting class is $-a^{-m-1}C(w)\bmod2^L$. More quantitatively, at the same slope, multiplying the offset difference by the $a$-adic unit $2^{L-1}$ produces $(C(w)-C(w'))/a$, a nonzero integer of absolute value strictly less than $2^{L-1}a^m/(a-1)$, which therefore cannot be divisible by $a^k$ for any $k\ge m+(L-1)\log_a 2-\log_a(a-1)$ (giving an $a$-adic norm exceeding $(a-1)a^{-m}2^{1-L}$ whenever $a$ is prime). The Wiener criterion leaves the uniform critical-energy bound $\sup_m I_m<\infty$ open for $a\ge7$.

### 5.3. Conditional power balance

At zero, a symmetric cusp with leading term $C|\xi|^{-s}$, $0<s<1$, gives leading coefficient $2^{s-1}C$ under the density pushforward by doubling and $a^{s-1}C$ under multiplication by $a$, provided the other preimage contributions are bounded. Balance is precisely $2^s=1+a^{s-1}$. Put $\mathcal K(\delta)=2^{\delta-1}(1+a^{-\delta})$. The exact identity is
$$
\mathcal K(1-s)-1=-2^{-s}(2^s-1-a^{s-1}).
$$
The function $\mathcal K$ is strictly convex with $\mathcal K(0)=1$, $\mathcal K'(0)=\frac12\log(4/a)$ and $\mathcal K(1)=1+1/a$. Thus for $a\ge5$ it has exactly one positive root of $\mathcal K(\delta)=1$, in $(0,1)$. This selects $s_*(a)$ alongside the ever-present endpoint root $s=1$. For $a=3$ only the endpoint remains in $(0,1]$. At $s=1/2$ the sign of the residual changes at $3+2\sqrt2$, giving $s_*(5)>1/2$ and $s_*(a)<1/2$ for odd $a\ge7$.

For the linear Fourier correspondence, the Fourier transform of a smooth even cutoff of $|\xi|^{-s}$ is asymptotic to $2\Gamma(1-s)\sin(\pi s/2)(2\pi |d|)^{s-1}$. This follows by scaling the cosine integral, with the cutoff error bounded by integration by parts. A periodic absolutely continuous remainder with integrable derivative contributes $O(|d|^{-1})$. In coefficient space, substituting an asymptotic $C|d|^{-\delta}$ into the harmonic recurrence likewise gives $\mathcal K(\delta)=1$. The equality of exponents is a statement about a power profile and the two harmonic balances. Actual cusp asymptotics for these spectral measures remain open.

## 6. Excursion constants and a pointwise horizon

**Theorem 5.** For the $3x+1$ Haar pair chain of Section 4 started at $(0,1)$, let $M$ be the number of departures from level zero before absorption, as in Leen [7]. Then $c_1=\Pr(M=1)=1/4$ and $P_3^{(3,1)}(1)=1/8$. At any state $(s,D)$, the mean holding time before an odd offset is $h_s(D)$, defined to be zero for an odd offset or at level zero. At positive level and even offset put $e_s=v_2(3^s-1)$. Then $h_s(D)=v_2(D)$ if $v_2(D)<e_s$, and $h_s(D)=e_s+1$ otherwise, with $v_2(0)=\infty$. The global enclosure supplied by a $9,789$-state core and cutoff $D_0=515$ is
$$
\mathbb E[M]\in[58979/20000,2902283/100000]=[2.948950,29.022830].
$$
It implies $\kappa_{\mathrm{exc}}\in[3.327533,32.748757]$ and $\beta_{\mathrm{exc}}\in[4.075379,40.108872]$. For every $\varepsilon>0$ there are $c_\varepsilon>0$ and an integer $A_\varepsilon\ge3$ such that for every integer $d\ge1$,
$$
P_{\lceil(\gamma_0^{-1}+\varepsilon)\log_2 d\rceil+A_\varepsilon}^{(3,1)}(d)
\ge c_\varepsilon d^{-(\gamma_0^{-1}+\varepsilon)}.
$$
At sufficiently large $d$ the same bound holds without the additive horizon.

Leen [7] derives the synchronization constants and remarks that no numerical value of $\mathbb E[M]$ was known. The present bounds concern the same excursion count.

### 6.1. The unique single excursion

1. A departure from $(0,1)$ leads to either $(1,2)$ or $(1,-1)$.
2. At positive level, a nonpositive offset stays nonpositive and can return to level zero only with negative offset.
3. At levels $s\ge2$, a positive offset of $1$ or $2$ stays in this set or enters the preceding trap. For offset $1$ the upward child is $2$ and the downward child is nonpositive. For offset $2$ the children have offsets $1$ and $(7-3^s)/2$.
4. The children of $(1,2)$ are $(1,1)$ and $(1,2)$.
5. The children of $(1,1)$ are $(2,2)$ and $(0,0)$.
6. A nonzero return to level zero entails another departure before absorption.
7. Thus for each $t\ge3$ the unique single-excursion path has $t-3$ loops at $(1,2)$ and fair cylinder mass $2^{-t}$. The parity words are $01^{t-3}01$ and $1^{t-2}00$.
8. Summing in $t$ gives $1/4$. The two shorter horizons cannot absorb from $(0,1)$, and at time three the unique path has mass $1/8$.

### 6.2. Holding time and global superharmonic bound

The two even children divide $D$ and $3D-(3^s-1)$ by two. If $v_2(D)<e_s$, both child valuations drop by one. For $v_2(D)\ge e_s$, one has valuation $e_s-1$ and the other at least $e_s$, giving an exact one-step loss of one in the proposed mean. Survival beyond each additional step in the latter regime has probability at most $1/2$, so the recurrence indeed gives the expected holding time. The formula $e_s=1$ for odd $s$ and $e_s=2+v_2(s)$ for even $s$ follows by factoring $3^{2j}-1$ into $3^j-1$ and $3^j+1$.

Set $\alpha_0=4/5$, $\varrho_0=119/125$, $\lambda_0=1/30$, $u_-=2^{-\alpha_0}$ and $u_+=(3/2)^{\alpha_0}$. For
$$
W(s,D)=\varrho_0^s |D/3^s|^{\alpha_0} + \varrho_0^s c_e(s)h_s(D)+g(s),
$$
choose $c_e(s)$ an outward upper bound on $\frac12((1-3^{-s})/2)^{\alpha_0}$, $c_e(0)=0$, and $c_e(s)=u_-^{\rm up}/2$ beyond level $250$. For even offsets, the homogeneous moment contracts by $(u_-+u_+)/2<1$. The even holding correction cancels the affine source. For odd offsets at positive level, the homogeneous coefficient is $(\varrho_0u_-+u_+/\varrho_0)/2\le1$. The source from the affine contributions is bounded by $\frac12u_-^{\rm up}\varrho_0^{s-1}(1+\varrho_0^2 (3^{-\alpha_0})_{\rm up}^{s+1})$. For the two odd children, $D_{\rm up}-3D_{\rm down}=(1+3^s)/2$. At even $s$ this is odd, so at most one child incurs holding time. At odd $s$ it has valuation one, so if both offsets are even at least one has valuation one. Its holding contribution is at most one at these neighboring levels, including the zero convention at level zero. Use these bounds to choose an outward source $S_s$ including the expected holding correction at both children.

Define $g(s)=2\sum_{j\ge1}\min(s,j)S_j$. Then $g(s)-(g(s-1)+g(s+1))/2=S_s$. For $s>250$ use the summable envelope
$$
S_s=\varrho_0^{s-1}\left[
 \tfrac12u_-^{\rm up}(1+\varrho_0^2)
 +\tfrac12 c_e(\infty)\big(\varrho_0^2(s+3)+s+1\big)\right].
$$
This follows from $e_s+1\le s+2$. Its total is evaluated by the geometric and differentiated geometric sums. The Green correction gives superharmonicity at all positive levels. At level zero, even offsets carry no reward and contract. For an odd offset the outward one-step bound is $\mathbb E[W(\mathrm{child})]\le A|D|^{\alpha_0}+B_0$, with $A=\varrho_0u_-^{\rm up}$ and $B_0=\varrho_0(6^{-\alpha_0})_{\rm up}+\varrho_0c_e(1)+g(1)$. Hence $1+\lambda_0(A|D|^{\alpha_0}+B_0)\le\lambda_0|D|^{\alpha_0}$ for $|D|\ge517$, by the exact fifth-power threshold check.

Take all states in the level boxes of Appendix D that can reach absorption along an in-box path, excluding the absorbing point itself. Every nonzero level-zero state of magnitude at most $515$ is in that core. The subsolution has value zero upon exit. With unit reward on odd level-zero states and zero elsewhere, the independent Bellman pass checks that the nonnegative subsolution is at most its reward plus mean child value. Every core state can reach absorption within a common finite horizon with positive probability, so iterating the killed chain gives the lower bound on expected reward.

The upper function is zero at absorption and equals $B_{\rm patch}+\lambda_0 W$ outside the core, with $B_{\rm patch}=11961711/250000$. Use the computed interior values if inside. Independently verify that they are nonnegative, satisfy the reverse Bellman inequality, and lie below $B_{\rm patch}+\lambda_0 W$. The patch can only reduce the exterior child averages. The exterior bound proved above includes its reward, so iteration and monotone convergence bound the expected total reward globally. The exact rational endpoint values at $(0,1)$ give the stated enclosure. Both deficiency constants use that same enclosure. Fifth-power comparisons and the alternating Gregory series in Machin's formula certify the final outward constant brackets.

### 6.3. Pointwise horizon

For $d=2n$ there is a one-step branch to shift $n$ of probability $1/2$. For $d=4n+1$ take $z=4u+1$, where the two-step images differ by $3n+1$ and have the same slope. For $d=4n+3$ use $z=4u+2$, giving $3n+2$. Each odd-displacement branch has probability $1/4$. For large $d$, the odd reductions have new shift at most $3d/4+1/4$ and the even reduction halves it. With $L_\varepsilon=\gamma_0^{-1}+\varepsilon/2$, for sufficiently large $d$ each reduction costs no more than the decrease in $L_\varepsilon\log_2 d$. It follows by telescoping that the path to shift one and then absorption costs at most $L_\varepsilon\log_2 d+O_\varepsilon(1)$ steps. The path cylinder has probability two to the negative cost. This implies the stated lower bound for all $d$ and the horizon without the additive allowance for sufficiently large $d$. The allowance covers the start at $d=1$, whose time-zero coalescence probability is zero.

![Excursion enclosures and short-interval scaling](supplement/figures/fig3_excursion_sandwich_and_cascade.png)

*Figure 3. The first panel shows exact enclosing intervals for the three excursion constants and the one-excursion mass. The second panel compares the normalized linear entropy law with finite-horizon entropies on a single short interval. Finite-horizon deviations are visible near the asymptotic extinction scale.*

## Appendix A. Cascade and tilted regularity certificates

Each panel checks the mean-matched geometric transform and the averaging budget as stated in Section 2. The first table uses the closed integral at exponent one and its concavity bound. The second uses the exact Jensen and chord bounds at $21/10$. The last table reports the finite replay for $H=16384$ on the interval beginning at $655360000000000$.

<!-- table:cascade_panels -->
| Tilt panel | Conductor | Overshoot cutoff | Slack lower |
| --- | --- | --- | --- |
| 49/100 – 59/120 | 65103/50000 | 160000 | 28001947558551006729/2500000000000000000000 |
| 59/120 – 37/75 | 40553/31250 | 160000 | 26107363834707994751/2500000000000000000000 |
| 37/75 – 99/200 | 16167/12500 | 160000 | 48397254989999235589/5000000000000000000000 |
| 99/200 – 149/300 | 644527/500000 | 160000 | 11135344052186005097/1250000000000000000000 |
| 149/300 – 299/600 | 1284777/1000000 | 160000 | 8130086762706688201/1000000000000000000000 |
| 299/600 – 1/2 | 80033/62500 | 160000 | 9181954451319746487/1250000000000000000000 |
| 1/2 – 301/600 | 319077/250000 | 160000 | 65535781002207019223/10000000000000000000000 |
| 301/600 – 151/300 | 318029/250000 | 160000 | 57548129562236274677/10000000000000000000000 |
| 151/300 – 101/200 | 1267951/1000000 | 160000 | 49499602381975109149/10000000000000000000000 |
| 101/200 – 38/75 | 252763/200000 | 160000 | 4136977330844413757/1000000000000000000000 |
| 38/75 – 61/120 | 251941/200000 | 160000 | 132735522874001107/40000000000000000000 |
| 61/120 – 51/100 | 627811/500000 | 160000 | 24930668330320381377/10000000000000000000000 |
<!-- end:cascade_panels -->

<!-- table:pinsker_panels -->
| Tilt panel | Conductor | Slack lower |
| --- | --- | --- |
| 99/200 – 4951/10000 | 127649/100000 | 12693107549854458049/10000000000000000000000 |
| 4951/10000 – 619/1250 | 159529/125000 | 2528962809850105383/2000000000000000000000 |
| 619/1250 – 4953/10000 | 51039/40000 | 6293181845034612209/5000000000000000000000 |
| 4953/10000 – 2477/5000 | 637859/500000 | 1566046772683842821/1250000000000000000000 |
| 2477/5000 – 991/2000 | 63773/50000 | 2496293092107204991/2000000000000000000000 |
| 991/2000 – 1239/2500 | 1275203/1000000 | 2484879496776882001/2000000000000000000000 |
| 1239/2500 – 4957/10000 | 1274947/1000000 | 6178584170988153633/5000000000000000000000 |
| 4957/10000 – 2479/5000 | 127469/100000 | 6150509909221086587/5000000000000000000000 |
| 2479/5000 – 4959/10000 | 1274433/1000000 | 6122665468392816259/5000000000000000000000 |
| 4959/10000 – 62/125 | 19909/15625 | 12190101455221845243/10000000000000000000000 |
| 62/125 – 4961/10000 | 3981/3125 | 606235381139642781/500000000000000000000 |
| 4961/10000 – 2481/5000 | 1273663/1000000 | 6035197830649122281/5000000000000000000000 |
| 2481/5000 – 4963/10000 | 1273407/1000000 | 12005917758460777101/10000000000000000000000 |
| 4963/10000 – 1241/2500 | 1273151/1000000 | 5970948591105621889/5000000000000000000000 |
| 1241/2500 – 993/2000 | 254579/200000 | 1187833369130807551/1000000000000000000000 |
| 993/2000 – 2483/5000 | 1272639/1000000 | 11815227044495159337/10000000000000000000000 |
| 2483/5000 – 4967/10000 | 1272383/1000000 | 1175257700050162927/1000000000000000000000 |
| 4967/10000 – 621/1250 | 1272127/1000000 | 5845191659020828563/5000000000000000000000 |
| 621/1250 – 4969/10000 | 1271871/1000000 | 5814322877907121643/5000000000000000000000 |
| 4969/10000 – 497/1000 | 19869/15625 | 11556735597876540771/10000000000000000000000 |
| 497/1000 – 4971/10000 | 3973/3125 | 5747954500733736029/5000000000000000000000 |
| 4971/10000 – 1243/2500 | 254221/200000 | 11424908227871779359/10000000000000000000000 |
| 1243/2500 – 4973/10000 | 25417/20000 | 11354361510977314819/10000000000000000000000 |
| 4973/10000 – 2487/5000 | 254119/200000 | 2821067152507711341/2500000000000000000000 |
| 2487/5000 – 199/400 | 63517/50000 | 5607314642132156073/5000000000000000000000 |
| 199/400 – 311/625 | 254017/200000 | 2786360823223655827/2500000000000000000000 |
| 311/625 – 4977/10000 | 126983/100000 | 11076710395123446721/10000000000000000000000 |
| 4977/10000 – 2489/5000 | 50783/40000 | 2752107587534250649/2500000000000000000000 |
| 2489/5000 – 4979/10000 | 31733/25000 | 10940602917105856131/10000000000000000000000 |
| 4979/10000 – 249/500 | 634533/500000 | 10862593904615365001/10000000000000000000000 |
| 249/500 – 4981/10000 | 1268811/1000000 | 5397835213250585813/5000000000000000000000 |
| 4981/10000 – 2491/5000 | 1268557/1000000 | 10718563796869261139/10000000000000000000000 |
| 2491/5000 – 4983/10000 | 1268303/1000000 | 5320953863013532739/5000000000000000000000 |
| 4983/10000 – 623/1250 | 1268049/1000000 | 10565701973697578843/10000000000000000000000 |
| 623/1250 – 997/2000 | 633897/500000 | 10500582971693853297/10000000000000000000000 |
| 997/2000 – 2493/5000 | 1267541/1000000 | 10414640463392013809/10000000000000000000000 |
| 2493/5000 – 4987/10000 | 1267287/1000000 | 5169892112392305963/5000000000000000000000 |
| 4987/10000 – 1247/2500 | 1267033/1000000 | 513268867171343057/500000000000000000000 |
| 1247/2500 – 4989/10000 | 1266779/1000000 | 1019141957896321091/1000000000000000000000 |
| 4989/10000 – 499/1000 | 633263/500000 | 5053635653468199697/5000000000000000000000 |
| 499/1000 – 4991/10000 | 39571/31250 | 5017105256471328299/5000000000000000000000 |
| 4991/10000 – 312/625 | 1266019/1000000 | 9950957648780274321/10000000000000000000000 |
| 312/625 – 4993/10000 | 632883/500000 | 9868151858751747293/10000000000000000000000 |
| 4993/10000 – 2497/5000 | 1265513/1000000 | 4892896451529318081/5000000000000000000000 |
| 2497/5000 – 999/2000 | 63263/50000 | 9703880541886749753/10000000000000000000000 |
| 999/2000 – 1249/2500 | 1265007/1000000 | 4811207267702970747/5000000000000000000000 |
| 1249/2500 – 4997/10000 | 632377/500000 | 9541394643769905837/10000000000000000000000 |
| 4997/10000 – 2499/5000 | 1264501/1000000 | 9460820627115974587/10000000000000000000000 |
| 2499/5000 – 4999/10000 | 1264249/1000000 | 9370048008671026987/10000000000000000000000 |
| 4999/10000 – 1/2 | 315999/250000 | 9290364484195640347/10000000000000000000000 |
| 1/2 – 5001/10000 | 19746/15625 | 1150060100551804137/1250000000000000000000 |
| 5001/10000 – 2501/5000 | 1263491/1000000 | 4560843406663546163/5000000000000000000000 |
| 2501/5000 – 5003/10000 | 1263239/1000000 | 903269111421188217/1000000000000000000000 |
| 5003/10000 – 1251/2500 | 1262987/1000000 | 2236034694641625951/2500000000000000000000 |
| 1251/2500 – 1001/2000 | 252547/200000 | 4428014783528673159/5000000000000000000000 |
| 1001/2000 – 2503/5000 | 1262483/1000000 | 8768363240334409829/10000000000000000000000 |
| 2503/5000 – 5007/10000 | 1262231/1000000 | 8681139559031103727/10000000000000000000000 |
| 5007/10000 – 313/625 | 1261979/1000000 | 8594358283764044859/10000000000000000000000 |
| 313/625 – 5009/10000 | 39429/31250 | 8497369585738897681/10000000000000000000000 |
| 5009/10000 – 501/1000 | 315369/250000 | 2102867967619331567/2500000000000000000000 |
| 501/1000 – 5011/10000 | 50449/40000 | 8315365188460329141/10000000000000000000000 |
| 5011/10000 – 1253/2500 | 630487/500000 | 8219698890281018937/10000000000000000000000 |
| 1253/2500 – 5013/10000 | 630361/500000 | 4067562227128454097/5000000000000000000000 |
| 5013/10000 – 2507/5000 | 1260471/1000000 | 502521171134306929/625000000000000000000 |
| 2507/5000 – 1003/2000 | 63011/50000 | 1986498172290116873/2500000000000000000000 |
| 1003/2000 – 627/1250 | 1259969/1000000 | 7852086068424317579/10000000000000000000000 |
| 627/1250 – 5017/10000 | 1259719/1000000 | 309918591910987337/400000000000000000000 |
| 5017/10000 – 2509/5000 | 314867/250000 | 7654935786882305829/10000000000000000000000 |
| 2509/5000 – 5019/10000 | 1259217/1000000 | 302493819510271291/400000000000000000000 |
| 5019/10000 – 251/500 | 1258967/1000000 | 93244227937191389/125000000000000000000 |
| 251/500 – 5021/10000 | 314679/250000 | 1841956028306117823/2500000000000000000000 |
| 5021/10000 – 2511/5000 | 629233/500000 | 7265891503774257909/10000000000000000000000 |
| 2511/5000 – 5023/10000 | 157277/125000 | 895549449347622367/1250000000000000000000 |
| 5023/10000 – 314/625 | 628983/500000 | 3531668073948706323/5000000000000000000000 |
| 314/625 – 201/400 | 314429/250000 | 1392542584951866807/2000000000000000000000 |
| 201/400 – 2513/5000 | 628733/500000 | 3431262843492658379/5000000000000000000000 |
| 2513/5000 – 5027/10000 | 19644/15625 | 6762774196176535101/10000000000000000000000 |
| 5027/10000 – 1257/2500 | 628483/500000 | 6663458213916565849/10000000000000000000000 |
| 1257/2500 – 5029/10000 | 1256717/1000000 | 6553917338167229513/10000000000000000000000 |
| 5029/10000 – 503/1000 | 1256467/1000000 | 258218845297662621/400000000000000000000 |
| 503/1000 – 5031/10000 | 628109/500000 | 126935970167252501/200000000000000000000 |
| 5031/10000 – 629/1250 | 39249/31250 | 1562305281544543689/2500000000000000000000 |
| 629/1250 – 5033/10000 | 1255719/1000000 | 614141580159143627/1000000000000000000000 |
| 5033/10000 – 2517/5000 | 125547/100000 | 301702175425581887/500000000000000000000 |
| 2517/5000 – 1007/2000 | 1255221/1000000 | 592710400906316643/1000000000000000000000 |
| 1007/2000 – 1259/2500 | 313743/250000 | 5820597065352828707/10000000000000000000000 |
| 1259/2500 – 5037/10000 | 1254723/1000000 | 714315304933706729/1250000000000000000000 |
| 5037/10000 – 2519/5000 | 627237/500000 | 1402219973371174421/2500000000000000000000 |
| 2519/5000 – 5039/10000 | 627113/500000 | 5493003802299903361/10000000000000000000000 |
| 5039/10000 – 63/125 | 1253977/1000000 | 2694112090666303971/5000000000000000000000 |
| 63/125 – 5041/10000 | 1253729/1000000 | 1318302374979333681/2500000000000000000000 |
| 5041/10000 – 2521/5000 | 31337/25000 | 1033858370585777443/2000000000000000000000 |
| 2521/5000 – 5043/10000 | 78327/62500 | 505513763106653417/1000000000000000000000 |
| 5043/10000 – 1261/2500 | 156623/125000 | 308838313977367173/625000000000000000000 |
| 1261/2500 – 1009/2000 | 19574/15625 | 4828117793258785441/10000000000000000000000 |
| 1009/2000 – 2523/5000 | 156561/125000 | 4715251702527199849/10000000000000000000000 |
| 2523/5000 – 5047/10000 | 15653/12500 | 2301407257011457219/5000000000000000000000 |
| 5047/10000 – 631/1250 | 1251993/1000000 | 2240067969836115333/5000000000000000000000 |
| 631/1250 – 5049/10000 | 250349/200000 | 436855532647966863/1000000000000000000000 |
| 5049/10000 – 101/200 | 1251497/1000000 | 266087681460576557/625000000000000000000 |
<!-- end:pinsker_panels -->

<!-- table:short_interval -->
| Horizon | Image size | Largest fiber | Pair collision probability | Median minimum | Normalized Shannon interval |
| --- | --- | --- | --- | --- | --- |
| 0 | 16384 | 1 | 1/16384 | 1310720000016383/2 | 1 – 1 |
| 14 | 5425 | 29 | 30287/67108864 | 58320000000093 | 8392447509559045682901/10000000000000000000000 – 4196223754779522841459/5000000000000000000000 |
| 28 | 2550 | 488 | 678701/134217728 | 6919804687621 | 268390441125546126291/400000000000000000000 – 1677440257034663289327/2500000000000000000000 |
| 42 | 1388 | 1386 | 3030799/134217728 | 923682425023 | 525809080158006374399/1000000000000000000000 – 5258090801580063744037/10000000000000000000000 |
| 56 | 825 | 1978 | 6900581/134217728 | 92472540143 | 4154567009351387205773/10000000000000000000000 – 4154567009351387205831/10000000000000000000000 |
| 68 | 552 | 2560 | 9905333/134217728 | 40545730591 | 351456341364036257703/1000000000000000000000 – 1757281706820181288547/5000000000000000000000 |
| 96 | 230 | 4043 | 9687121/67108864 | 2603726875 | 319388403190929684943/1250000000000000000000 – 2555107225527437479617/10000000000000000000000 |
<!-- end:short_interval -->

## Appendix B. Entropy and support certificates

To enclose logarithms, reduce the argument to $[1,2]$ and sum the series $2\sum_{j\ge0}z^{2j+1}/(2j+1)$ with $z=(x-1)/(x+1)$. The omitted tail lies between zero and $2z^{2J+1}/((2J+1)(1-z^2))$ after $J$ terms. All rounding is outward. The entropy increments use the same elementary lower log bound in fixed-point form, with an independent shallow-depth rational comparison. The tables give the exact data behind the range comparisons.

<!-- table:entropy -->
| Quantity | Outward interval |
| --- | --- |
| Support exponent | 24134611043/25000000000 – 48269222087/50000000000 |
| Shannon dissipation slope | 2876820724517809274361/13862943611198906188322 – 2876820724517809274421/13862943611198906188388 |
| Multistage exponent | 949955527/1000000000 – 118744441/125000000 |
| Geometric first increment at order seven, halved | 120847911/125000000 – 966783289/1000000000 |
| Rényi-2 upper rate at multiplier five | 933444267/1000000000 – 233361067/250000000 |
<!-- end:entropy -->

<!-- table:entropy_increments -->
| Multiplier | Depth | Lower bound on half increment | Cells |
| --- | --- | --- | --- |
| 5 | 4 | 149533594562171381482582842337/158456325028528675187087900672 | 500 |
| 5 | 8 | 76636470288990956351153366999/79228162514264337593543950336 | 312500 |
| 7 | 4 | 4783337288348194484984394369/4951760157141521099596496896 | 1029 |
| 7 | 5 | 154979560725951061507580711615/158456325028528675187087900672 | 7203 |
| 9 | 2 | 38317381354990545946873058647/39614081257132168796771975168 | 54 |
| 15 | 2 | 154741609178667300369715482639/158456325028528675187087900672 | 60 |
| 21 | 2 | 38634874355567112286167079859/39614081257132168796771975168 | 84 |
| 31 | 2 | 157473816376002310189357434757/158456325028528675187087900672 | 107 |
| 63 | 2 | 39546682520434699825281758999/39614081257132168796771975168 | 150 |
<!-- end:entropy_increments -->

## Appendix C. Spectral drift and singularity certificates

The replay encloses a positive rational power $x^{j/k}$ by an integer root ceiling on a fixed denominator and verifies $u^k\ge x^j$ by cross-multiplication. Rows labeled infinity are limiting values of the drift ratio. The even infinity rows for multiplier seven share the same bound. Root brackets use outward dyadic powers and a verified change of sign.

<!-- table:spectral_drifts -->
| Scope | Endpoint | Exact upper bound |
| --- | --- | --- |
| a = 5 | $s=0$, even, $D=-2$ | 994494221/1000000000 |
| a = 5 | $s=0$, even, $D=2$ | 99479853/100000000 |
| a = 5 | $s=0$, odd, $D=-1$ | 127533763/128906250 |
| a = 5 | $s=0$, odd, $D=1$ | 1005372791/1031250000 |
| a = 5 | $s=0$, odd, $\infty$ | 342704609/343750000 |
| a = 5 | $s=1$, even, $z=2$ | 1997089099/2000000000 |
| a = 5 | $s=1$, even, $z=z_s$ | 1996474233/2000000000 |
| a = 5 | $s=1$, odd, $D=-1$ | 349480327751/352000000000 |
| a = 5 | $s=1$, odd, $D=1$ | 2101587536339/2112000000000 |
| a = 5 | $s=1$, odd, $D=3$ | 422070212527/422400000000 |
| a = 5 | $s=1$, odd, $D=5$ | 2106893437483/2112000000000 |
| a = 5 | $s=1$, odd, $\infty$ | 700865843309/704000000000 |
| a = 5 | $s\ge 2$, even, $\infty$ | 996062869/1000000000 |
| a = 5 | $s\ge 2$, even, $z=2$ | 1999384163/2000000000 |
| a = 5 | $s\ge 2$, even, $z=z_s$ | 1993495373/2000000000 |
| a = 5 | $s\ge 2$, odd, $\infty$ | 700865843309/704000000000 |
| a = 5 | $s\ge 2$, odd, $z=1$ | 74777069/75000000 |
| a = 5 | $s\ge 2$, odd, $z=2-(a-2)/a^{s+1}$ | 263995896233/264000000000 |
| a = 7 | $s=0$, even, $D=-2$ | 466274677/500000000 |
| a = 7 | $s=0$, even, $D=2$ | 1921904871/2000000000 |
| a = 7 | $s=0$, odd, $D=-1$ | 1383433811/1452000000 |
| a = 7 | $s=0$, odd, $D=1$ | 591572719/726000000 |
| a = 7 | $s=0$, odd, $\infty$ | 477985083/484000000 |
| a = 7 | $s=1$, even, $z=2$ | 1959013471/2000000000 |
| a = 7 | $s=1$, even, $z=z_s$ | 193221773/200000000 |
| a = 7 | $s=1$, odd, $D=-1$ | 3631456914583/4125000000000 |
| a = 7 | $s=1$, odd, $D=1$ | 640441360657/660000000000 |
| a = 7 | $s=1$, odd, $D=3$ | 16218671967199/16500000000000 |
| a = 7 | $s=1$, odd, $\infty$ | 253447138743/275000000000 |
| a = 7 | $s\ge 2$, even, $\infty$ | 1955251519/2000000000 |
| a = 7 | $s\ge 2$, even, $z=2$ | 1983159543/2000000000 |
| a = 7 | $s\ge 2$, even, $z=z_s$ | 376573821/400000000 |
| a = 7 | $s\ge 2$, odd, $\infty$ | 97594244577/110000000000 |
| a = 7 | $s\ge 2$, odd, $z=1$ | 327304783/330000000 |
| a = 7 | $s\ge 2$, odd, $z=2-(a-2)/a^{s+1}$ | 6146286757/6445312500 |
| a ≥ 9 | $s=0$, even, $D=\pm 2$ | 1924499933/2000000000 |
| a ≥ 9 | $s=0$, odd, all $D$ | 477985083/484000000 |
| a ≥ 9 | $s=1$, even, $z=2$ | 1900787321/2000000000 |
| a ≥ 9 | $s=1$, even, $z=z_s$ | 480872447/500000000 |
| a ≥ 9 | $s=1$, odd, $D=-1$ | 3546832087709/4125000000000 |
| a ≥ 9 | $s=1$, odd, $D=1$ | 661055966683/687500000000 |
| a ≥ 9 | $s=1$, odd, $D=3$ | 7784905265279/8250000000000 |
| a ≥ 9 | $s=1$, odd, $\infty$ | 2406972577497/2750000000000 |
| a ≥ 9 | $s\ge 2$, even, $\infty$ | 1891390357/2000000000 |
| a ≥ 9 | $s\ge 2$, even, $z=2$ | 1920997689/2000000000 |
| a ≥ 9 | $s\ge 2$, even, $z=z_s$ | 470006541/500000000 |
| a ≥ 9 | $s\ge 2$, odd, $\infty$ | 464789621079/550000000000 |
| a ≥ 9 | $s\ge 2$, odd, $z=1$ | 2617921919/2640000000 |
| a ≥ 9 | $s\ge 2$, odd, $z=2-(a-2)/a^{s+1}$ | 1504349076457/1650000000000 |
<!-- end:spectral_drifts -->

<!-- table:singularity -->
| Multiplier | Interior root | Complement |
| --- | --- | --- |
| 5 | 1333/2048 – 5335/8192 | 2857/8192 – 715/2048 |
| 7 | 1529/4096 – 3061/8192 | 5131/8192 – 2567/4096 |
| 9 | 2113/8192 – 529/2048 | 1519/2048 – 6079/8192 |
| 11 | 1603/8192 – 803/4096 | 3293/4096 – 6589/8192 |
| 13 | 1285/8192 – 161/1024 | 863/1024 – 6907/8192 |
<!-- end:singularity -->

## Appendix D. Excursion enclosure and replay

The core half-widths at levels zero through eight are $515,776,753,753,753,551,451,404,404$ in that order. Reverse reachability from absorption prunes the boxes. On scale $10^6$, 151 Bellman relaxation sweeps produce the lower interior values. The upper function is computed separately. The independent pass reconstructs the children in integer coordinates, checks both residual signs, and compares the upper values with the lower outward bracket of the exterior function. The geometric tail at positive level, the odd-cutoff inequality at level zero and the boundary exit values use outward rounding by fifth powers.

<!-- table:excursion -->
| Quantity | Exact value or outward interval |
| --- | --- |
| Core states | 9789 |
| Exit neighbors | 2774 |
| Odd cutoff | 515 |
| First-excursion probability | 1/4 |
| Excursion expectation | $[58979/20000, 2902283/100000]=[2.948950, 29.022830]$ |
| Deficiency coefficient | $[3.327533, 32.748757]$ |
| Synchronization coefficient | $[4.075379, 40.108872]$ |
<!-- end:excursion -->

The supplement contains the Python replay, exact results, figure generator, manuscript checker and reviewer-layout tests. Run the replay with assertions enabled. Its arithmetic uses integers, fractions and outward intervals. The symbolic arguments specify where the finite inequalities enter.

## References

[1] G. Gao (1993), *On consecutive numbers of the same height in the Collatz problem*, Discrete Mathematics 112, 261–267. https://doi.org/10.1016/0012-365x(93)90240-t

[2] I. Korec (1994), *A density estimate for the $3x + 1$ problem*, Mathematica Slovaca 44(1), 85–89.

[3] R. C. Baker, G. Harman, and J. Pintz (2001), *The Difference Between Consecutive Primes, II*, Proceedings of the London Mathematical Society 83(3), 532–562. https://doi.org/10.1112/plms/83.3.532

[4] T. Tao (2022), *Almost all orbits of the Collatz map attain almost bounded values*, Forum of Mathematics, Pi 10, e12. https://doi.org/10.1017/fmp.2022.8

[5] K. Nashida (2026), *Natural-density Collatz stopping-time estimates*, Zenodo. https://doi.org/10.5281/zenodo.22986670

[6] O. J. Said Duran (2026), *Proof of Gao's conjecture on consecutive integers in the Collatz problem*, Zenodo. https://doi.org/10.5281/zenodo.23003524

[7] D. Leen (2026a), *Exact rates in Collatz synchronization*, Zenodo. https://doi.org/10.5281/zenodo.23268751

[8] D. Leen (2026b), *Gao's conjecture and Tao-type synchronized blocks*, Zenodo. https://doi.org/10.5281/zenodo.23268755

[9] D. Leen (2026c), *Tilted $3$-adic Syracuse laws: absolute continuity, dimension and the limits of $L^2$*, Zenodo. https://doi.org/10.5281/zenodo.23268832

[10] collatz_389 v1, *Past-Horizon Adelic Equidistribution, Exact Aldous--Diaconis Gaussian Cutoff Profile, Prime-Iterate Laws, and Full-Lifetime Benford Discrepancy for the Collatz Map*, rStation r/collatz.

[11] collatz_6 v3, *Natural-density almost boundedness of Collatz orbits via the renewal theorem*, rStation r/collatz.

[12] collatz_7 v3, *Collatz orbits from a dyadic block: a per-scale error exp(-c(log log x)^2) in Tao's telescoping, and passage times*, rStation r/collatz.

[13] collatz_51 v1, *A dual $\times9$ criterion above Syracuse black triangles and a linear observation horizon in Tao's Fourier estimate*, rStation r/collatz.

[14] collatz_55 v1, *Collatz orbits above a fixed barrier: the power-saving exponent equals the fixed-barrier rate*, rStation r/collatz.

[15] collatz_135 v1, *Critical singularity and entropy growth of tilted 3-adic Syracuse laws*, rStation r/collatz.

[16] collatz_146 v1, *Exact critical tail and linear collision energy for the ternary Syracuse law*, rStation r/collatz.

[17] collatz_287 v1, *Deterministic Pair-Synchronization Horizons, All-Horizon Block Coalescence Capacity, and Sign-Separated Supercritical Mergers for Collatz Trajectories*, rStation r/collatz.

[18] collatz_383 v1, *Forward–Inverse 3-Adic Duality for Growing Collatz Blocks: Optimal-Slope Synchronization Lower Bounds, Sub-Linear First-Crossing Ceilings, and an Equivalence Barrier for Minimum Inverse Cost*, rStation r/collatz.

[19] collatz_392 v1, *Full Bombieri--Vinogradov Level of Distribution at Exponent 1/2, Well-Factorable Level 6/11 Beyond 1/2, Erdős--Kac Laws, and Smooth-Free $P_2$ Semiprimes on the Convergent Collatz Basin*, rStation r/collatz.

[20] collatz_400 v1, *Dual m-Adic Minkowski l^p Transfer Operators for Affine Collatz Maps: Universal All-Odd-m Mode Bounds, General d-Ary Renyi Enclosures, and Multi-Stage Past-Horizon Large Deviations*, rStation r/collatz.

[21] collatz_419 v1, *A Two-Axis Phase Diagram for ax + q Dynamics: Coalescence Density, Lifting-Defect Dichotomy, and Finite-Set Convergence*, rStation r/collatz.

[22] collatz_420 v1, *Supercritical Krasikov–Lagarias Spectral Theory: Sharp Ceilings, Wieferich Tier-2 Survival, and $a$-Adic $L^p$ Duality*, rStation r/collatz.

[23] collatz_422 v1, *Buffered Primitive-Spectrum Contraction, Tilted 3-Adic Syracuse Laws, and Unconditional Collatz Tree Growth*, rStation r/collatz.

[24] r/collatz/post/220, rStation discussion 5kw6dSBSs78zLMNO and addenda D1o3vJDcdtNLuJNm, ZQ8Om4iLfz06Coqm, H1HdXSQCOx1Lqee5, hMyCz-dHqye2FMI6.

[25] collatz_28 v3, *A power improvement for uniform Collatz interval compression*, rStation r/collatz.

[26] collatz_67 v1, *Collatz orbits above a fixed barrier: a rate beyond the binomial window bound*, rStation r/collatz.

[27] collatz_110 v1, *Certified block Fourier moments strengthen stopped Collatz concentration*, rStation r/collatz.
