# Stopping Time on Thin and Biased Binary Hamming Strata for Generalized and Standard Collatz Maps

## 1. Introduction

A stopping-time density theorem averages over consecutive integers. Even the central binary Hamming shell has relative size of order $N^{-1/2}$ below $2^N$, so density-one results need not control an individual shell. For $k/N\to\alpha$ in $(0,1)$, comparing the entropy of the shell with the binomial upper tail of noncontracting parity prefixes gives exponential decay only in the classical open window $(1-\log_3 2,\log_3 2)$. Terras [1] and Everett [2] supply the classical parity-prefix framework. Garner [3] studies coefficient stopping, Korec [4] studies descent to a power of the starting value, and Tao [7] obtains almost-boundedness in logarithmic density. The tree methods of Applegate and Lagarias [5] and the dynamical treatment of Wirsching [6] provide additional context.

We study the initial binary weight of unrestricted orbits. Whole-orbit digit restrictions [10, 11], inverse parity-word sources [8], and restrictions on the parity words themselves [9, 12] concern different observables. Our finite trees use a sharp horizon for appending higher bits. For biased shells we instead bound the expected parity weight in blocks, retaining the restricted group of carry multipliers.

For odd integer $q$ and $x\in\mathbb Z$, put $T_q(x)=(3x+q)/2$ when $x$ is odd and $x/2$ otherwise. Write $w_{q,j}(x)=T_q^j(x)\bmod 2$ and $R_{q,t}=\sum_{j<t}w_{q,j}$. The map is defined on all integers; unless explicitly stated otherwise, starting values in stopping-time assertions and shell definitions are positive integers, while negative auxiliary points are used in the lifting and reflection identities. For positive integer $x\ge1$, the first strict descent is $\sigma_q(x)=\inf\{j\ge1:T_q^j(x)<x\}$, and the first coefficient contraction is $\tau_q(x)=\inf\{j\ge1:3^{R_{q,j}(x)}<2^j\}$. Empty infima are infinite. On nonnegative integers write $w_2$ for ordinary binary weight and $\ell_2$ for bit length with $\ell_2(0)=0$, and put $\operatorname{top}(x)=\ell_2(x)-1$ for $x\ge1$. The shell $\mathcal W_k(N)$ contains the positive odd $x<2^N$ of weight $k$ and has size $\binom{N-1}{k-1}$. Binomial coefficients outside their support are zero.

## 2. Thin shells

### Theorem 1. Dyadic absorption and pruning

**1.1. Sign and cycles.** For all $y\in\mathbb Z$, iterating the map gives $2^jT_q^j(y)=3^{R_{q,j}}y+C_{q,j}$, with
$$C_{q,j}=q\sum_{i<j}w_{q,i}3^{R_{q,j}-R_{q,i+1}}2^i.$$
For every positive starting integer $y\ge1$, the sign of $C_{q,j}$ implies $\tau_q(y)\le\sigma_q(y)$ for $q>0$ and $\sigma_q(y)\le\tau_q(y)$ for $q<0$. For $q>0$, positive integers are invariant under $T_q$, so a bounded orbit from $y\ge1$ enters a positive cycle. At a positive point $z$ of period $P$, at least one step is odd and $(2^P-3^{R_{q,P}})z=C_{q,P}>0$. Each traversal multiplies the coefficient by a factor strictly smaller than one, proving $\tau_q(y)<\infty$ even for preperiodic positive starts. For $q=-1$, the cycle $7\to10\to5\to7$ gives $\sigma_{-1}(7)=\tau_{-1}(7)=2$. Its minimum 5 and the other minima 1 and 17 have both times infinite.

**1.2. Sharp horizon.** For odd $q\ge1$, positive integer $y\ge1$, and $j\ge1$ with $B=2^j-3^{R_{q,j}(y)}>0$, put $A=\max(0,2^j(T_q^j(y)-y))$ and
$$H_q(y;j)=\max\bigl(j,\ell_2(\lfloor A/B\rfloor)\bigr).$$
For $p\ge j$ the first $j$ parities of $y+2^p m$ agree with those of $y$ by induction. At step $j$ the difference between the iterates is $3^{R_{q,j}}2^{p-j}m$. Subtracting the new start from its iterate therefore gives $T_q^j(y)-y-B2^{p-j}m$. This is strictly negative for $p\ge H_q(y;j)$ and $m\ge1$. When $H_q(y;j)>j$, the choice $p=H_q(y;j)-1$ and $m=1$ makes it nonnegative. At a finite strict descent $H_q(y;\sigma_q(y))=\sigma_q(y)$. For example, $H_5(1;2)=3$ and the lift at bit 2 is the cycle minimum 5.

**1.3. Cycle isolation.** At every positive periodic point $y$ of period $P$ for $q>0$, $A=0$ and $H_q(y;P)=P$. Every larger point in the same residue class modulo $2^P$ stops by $P$. This includes even cycle points. On $3x-1$, 5 and 17 are both larger non-stopping starts congruent to the fixed point 1 modulo 2.

**1.4. The pruned tree.** Start from $\mathcal T_{q,1}=\{1\}$. For finite $\tau_q(y)$ write $h_q(y)=\min(H_q(y;\tau_q(y)),\sigma_q(y))$. A node $y\in\mathcal T_{q,m}$ contributes the children $y+2^a$ with $\ell_2(y)\le a<h_q(y)$ to $\mathcal T_{q,m+1}$. Suppose all nodes through weight $r$ have finite $\tau_q$. Put $m_q^*(y)=\sigma_q(y)$ for stopping nodes and $\tau_q(y)$ otherwise. Let $M^*_{q,r}$ be its maximum through weight $r$ and $\mathcal E_{q,r}$ the non-stopping nodes there.

Read the set bits of a start in increasing order. At the first excluded child, the entire remaining suffix is a lift by $2^a m$ with $a\ge h_q(y)$, so the start stops by $m_q^*(y)$. Consequently every positive odd start of weight at most $r$ outside $\mathcal E_{q,r}$ stops by $M^*_{q,r}$. Any higher-weight start exceeding this time must extend a node of weight $r+1$, giving
$$
\#\{x\in\mathcal W_k(N):\sigma_q(x)>M^*_{q,r}\}
\le\sum_{z\in\mathcal T_{q,r+1}}\binom{N-\ell_2(z)}{k-r-1}
\le|\mathcal T_{q,r+1}|\binom{N-1}{k-r-1}.
$$
Dividing by the shell size gives an upper bound $|\mathcal T_{q,r+1}|[(k-1)/(N-k+1)]^r$ for $r+1\le k\le N$. A stopping node that is itself the start may require its true descent time. For $q=13$, the weight-two nodes are 3, 5 and 9, and $\tau_{13}(3)=8<\sigma_{13}(3)=11=M^*_{13,2}$.

For $3x+5$ the level sizes through weight 5 are $(1,2,33,517,5383)$ and $M^*_{5,4}=246$. The eight entries below exhaust the non-stopping starts of weight at most 4. The cycle minimum 347 reached from 259 has weight 6 and compressed period 27. The two stopping nodes with $h_5<\sigma_5$ are 71 and 99, with $(h_5,\sigma_5)=(8,10)$ and $(27,29)$.

| Start | Entry step | Cycle minimum | Period | $\tau_5$ | $H_5$ at $\tau_5$ |
|---:|---:|---:|---:|---:|---:|
| 1 | 0 | 1 | 3 | 2 | 3 |
| 3 | 5 | 19 | 5 | 35 | 35 |
| 5 | 0 | 5 | 2 | 2 | 2 |
| 7 | 4 | 19 | 5 | 24 | 24 |
| 11 | 1 | 19 | 5 | 16 | 16 |
| 19 | 0 | 19 | 5 | 5 | 5 |
| 23 | 0 | 23 | 5 | 5 | 5 |
| 259 | 5 | 347 | 27 | 214 | 214 |

### Theorem 2. Global thin-shell stopping and reversals

**2.1. Global tree for $3x+1$.** All 618,415 nodes of weights 2 through 8 satisfy $\tau_1=\sigma_1=H_1(y;\tau_1)=h_1$. At each weight $m$ these nodes give the global maximum $M_m$ because each rejected start descends by a previous level's maximum, which is smaller. Odd weight one contains only 1.

| Weight $m$ | Tree size | Spawning nodes | $M_m$ | Smallest champion | Champion bits |
|---:|---:|---:|---:|---:|---:|
| 2 | 1 | 1 | 4 | 3 | 2 |
| 3 | 2 | 2 | 7 | 7 | 3 |
| 4 | 5 | 4 | 59 | 27 | 5 |
| 5 | 103 | 101 | 137 | 549755813915 | 40 |
| 6 | 1786 | 1697 | 214 | 598134325510171 | 50 |
| 7 | 31207 | 29552 | 365 | 316912650057057491661419970631 | 99 |
| 8 | 585311 | 555983 | 552 | See certificate | 340 |
| 9 | 11713071 | | | | |

The weight-nine count sums $\max(0,\sigma_1(y)-\ell_2(y))$ over weight eight. It uses zero weight-nine trajectories. The complete low-weight tree can be checked by direct iteration.

| Weight | Start | Binary | $\tau_1=\sigma_1=H_1=h_1$ | Spawn bit positions |
|---:|---:|---|---:|---|
| 2 | 3 | 11 | 4 | 2–3 |
| 3 | 7 | 111 | 7 | 3–6 |
| 3 | 11 | 1011 | 5 | 4 |
| 4 | 15 | 1111 | 7 | 4–6 |
| 4 | 23 | 10111 | 5 | None |
| 4 | 27 | 11011 | 59 | 5–58 |
| 4 | 39 | 100111 | 8 | 6–7 |
| 4 | 71 | 1000111 | 51 | 7–50 |

Every nontrivial positive cycle minimum or divergent suffix minimum is odd, exceeds 1 and never strictly descends. Its weight is at least 9. For $k\ge9$ the tail at time 552 is at most $11{,}713{,}071[(k-1)/(N-k+1)]^8$. The champion lineages illustrate why an initial weight bound allows dense iterates. When the highest new bit is $a$, at the first step where that bit can affect parity the iterate changes by exactly $3^{R_{1,a}(y)}$. The certificate records the before and after values and their binary lengths and weights. The last collision of the largest-weight champion gives a binary density close to one half.

**2.2a. Matching polynomial exponent.** For any $q\ge1$, an odd witness $y^*$ of weight $r_0$ with $1\le T<\tau_q(y^*)$ has no contraction among its first $T$ coefficients. Appending $k-r_0$ ones at positions $b_0,\ldots,N-1$ where $b_0=\max(\ell_2(y^*),T)$ fixes those parities. Each lifted start therefore exceeds time $T$, giving at least $\binom{N-b_0}{k-r_0}$ such starts when $N>b_0$. Taking $T=M_{r_0}-1$ at a fixed standard-map champion $y^*$, with $r_0$ and $b_0$ fixed, yields a probability of order at least $(k/N)^{r_0-1}$ for $r_0\le k=o(N)$. The bound at level $r_0-1$ of Theorem 1.4 has the same exponent.

**2.2b. Negative sign.** For $q=-1$, an odd start with bits $1,\ldots,T$ zero is a lift of its fixed point 1. For $1\le j\le T$, the value $1+3^j2^{T-j}m$ of a start $1+2^Tm$ is at least the start, by the all-odd prefix of 1. Counting the stronger zero-bit condition gives a tail of at least $\binom{N-1-T}{k-1}/\binom{N-1}{k-1}$ for $1\le T\le N-k$ and $k\ge2$. Each factor in the ratio is at least $1-T/(N-k+1)$. The lower bound tends to 1 when $kT=o(N)$ and has lower limit at least $(1-\varepsilon)^{k-1}$ at $T=\lfloor\varepsilon N\rfloor$ for fixed $0<\varepsilon<1$ and fixed $k\ge2$. The family $1+2^{2m+1}$ descends no earlier than step $2m+2$. It has weight 2 and is divisible by 3. An odd update leaves the class of multiples of 3, which is unreachable thereafter, so these starts are outside all cycles.

**2.2c. Signed binary.** Let $\mathcal N_k(N)$ denote positive odd starts below $2^N$ with nonadjacent form (NAF) weight $k$. An even value forces the low digit $d_0=0$. For an odd value, the next digit must vanish, so $(x-d_0)/2$ is even and $x\equiv d_0\bmod 4$ uniquely fixes $d_0\in\{-1,+1\}$. Removing the forced low digit and dividing by two reduces $2^N$ to 1 after $N$ shifts. At 1 this rule gives $d_0=1$ and remainder zero, whose digits are all forced to vanish. Thus $1\cdot 2^N$ is the unique NAF of $2^N$.

For $x>1$, $\sigma_1(x)=2$ when $d_0=+1$, and $\sigma_1(x)>2$ when $d_0=-1$. For $k\ge3$ the involution $x\mapsto x-2d_0$ preserves the range and NAF support. The only possible overflow at the upper end is the pair $2^N\pm1$ of weight 2, by uniqueness of the NAF of $2^N$. The only possible nonpositive image below the lower end would come from 1. Thus for $k\ge3$ and $N\ge2k-1$ the tail at 2 is exactly $1/2$. For $N\ge2$, at weight 2 the admissible forms are $2^a\pm1$ for $2\le a<N$ and $2^N-1$, giving probability $(N-1)/(2N-3)$.

For fixed $k\ge2$ and $T\ge2$, a negative low digit with second nonzero position at least $T$ gives $x\equiv-1\bmod 2^T$. Its first $T$ steps are odd by the lifting identity at the fixed point $-1$ of $T_1$, so it exceeds time $T$. At fixed $k,T$, pinning a second position below $T$ leaves only $O_{k,T}(N^{k-2})$ choices. The full signed shell has $\Theta_k(N^{k-1})$ choices, as seen by choosing $k-1$ nonconsecutive positions at most $N-1$, separated from position zero, and taking a positive highest digit. The tail thus tends to $1/2$ at every fixed $T\ge2$ and equals 1 at $T=1$.

![Tree sizes, stopping maxima and finite-shell tails](figures/figure-1-thin-stopping-trees.png)

*Figure 1. Certified tree sizes and stopping maxima, with exact tail proportions at time 2 for odd starts below $2^{17}$. Weight in the signed series means NAF weight.*

## 3. Biased shells

### Theorem 3. Carry mixing and exponential stopping

Let $W_s(z)=R_{1,s}(z)$ computed from the residue modulo $2^s$. With $U$ composed of $s$ independent Bernoulli$(\alpha)$ bits, define $P_{z,c}(\alpha)=s^{-1}\mathbb E W_s(z+cU)$ and $\mu_*(s,\alpha)=\max_{z,c}P_{z,c}(\alpha)$, with $z$ arbitrary and $c\in\langle3\rangle\bmod 2^s$. Write $\mu_*^{\mathrm{unit}}$ for the envelope over all odd multipliers.

**3.1. Complementation.** The involution $\iota_t(r)=2^t-r$ maps odd residues to odd residues and satisfies $w_2(r)+w_2(\iota_t(r))=t+1$, by complementing the higher bits of an odd residue. The identity $T_{-1}(-x)=-T_1(x)$ and dyadic lifting give identical parity prefixes for the pair $(r,\iota_t(r))$ on the two maps through step $t-1$. Reflection at $N$ therefore maps $\mathcal W_k(N)$ to $\mathcal W_{N+1-k}(N)$ and preserves this correspondence at every shorter prefix $t\le N$.

**3.2. Restricted multipliers.** Replacing $U$ by $2^s-1-U$ sends $(z,c)$ to $(z-c,-c)$ modulo $2^s$ and interchanges $\alpha$ and $1-\alpha$. The unit-group rows are closed under this bijection. For $s\ge3$, repeated squaring gives $v_2(3^{2^j}-1)=j+2$ for $j\ge1$, starting with $3^2-1=8$. Thus the order is $2^{s-2}$, and the powers are exactly the units congruent to 1 or 3 modulo 8. This subgroup excludes $-1$. At $s=1$ direct evaluation gives $\max(\alpha,1-\alpha)$. At $s=4$ exact evaluation gives
$$
\mu_*(4,3/10)=6253/10000
<306/485<\log_3 2<307/485<6727/10000=\mu_*(4,7/10).
$$
The logarithmic comparisons follow from $3^{306}<2^{485}<3^{307}$.

**3.3. Finite-shell bound.** Suppose $\mu_*(s,\alpha)\le\theta_0<\theta=\log_3 2$ throughout $I=[\alpha_-,\alpha_+]\subset(0,1)$. Write $\delta=\theta-\theta_0$, $B=\lfloor N/s\rfloor$, $t=Bs$ and $\Delta_B=(B-1)s\delta-s(1-\theta)-1$. For $N\ge\max(4,2s)$ and $(k-1)/(N-1)\in I$, whenever $\Delta_B>0$,
$$
\Pr_{\mathcal W_k(N)}(\sigma_1>t)
\le N\left[\exp\left(-\frac{2\Delta_B^2}{(B-1)s^2}\right)
 +(1-\alpha_-)^{N-\ell_2(N)}\right].
$$
On a reflected shell with $(k'-1)/(N-1)\in 1-I$, the bound is $N\exp(-2(\Delta_B+1)^2/((B-1)s^2))$ whenever $\Delta_B+1>0$.

1. Fix bit zero of $X$ to one and take the other $N-1$ bits independent with parameter $\alpha=(k-1)/(N-1)$. Partition the first $t$ bits and parity steps into blocks of length $s$. The odd count $Y_0$ of block zero is at most $s$.
2. Let $\mathcal F_{bs}$ contain the revealed bits below $bs$ and let $r_b$ be their value. For $b\ge1$, lifting gives $T_1^{bs}(X)\equiv T_1^{bs}(r_b)+3^{R_{1,bs}(r_b)}U_b\bmod 2^s$, where $U_b$ is the fresh block. Thus $Y_b$ is measurable after this block and $\mathbb E[Y_b\mid\mathcal F_{bs}]\le s\theta_0$.
3. The centered increments of the following $B-1$ blocks have conditional range width $s$. Conditional Hoeffding, or iterating its moment-generating-function bound and optimizing the exponent, gives $\Pr(R_{1,t}>s+(B-1)s\theta_0+u)\le\exp(-2u^2/((B-1)s^2))$ for $u>0$.
4. If $\sigma_1(x)>t$ and $x\ge t$, every odd update has multiplier at most $(3/2)(1+1/(3t))$, since all intermediate values are at least $x$. The binomial expansion bounds $(1+1/(3t))^t\le\sum_{j=0}^t3^{-j}<3/2$. Since $T_1^t(x)\ge x$, it follows that $3^{R_{1,t}+1}>2^t$, or $R_{1,t}>\theta t-1$. This adds exactly $\Delta_B$ to the bound in step 3.
5. The event $x<t\le N$ requires all bits of index at least $\ell_2(N)$ to vanish. Its product probability is at most $(1-\alpha_-)^{N-\ell_2(N)}$. On the reflected negative map, $\sigma_{-1}\le\tau_{-1}$ gives $R_{-1,t}>\theta t$ directly, so the reflection of the parity bound applies with $u=\Delta_B+1$.
6. Conditioning on the $N-1$ free bits summing to $k-1$ gives the uniform shell. At this parameter the integer mean is a binomial mode by the ratio of successive masses. Its probability is at least $1/N$, proving the two bounds.

The matrices $A_{(z,c),m}=\sum_{w_2(u)=m}W_s(z+cu)$ specify all row polynomials. All row coefficients $\beta_m=A_{(z,c),m}/(s\binom{s}{m})$ in the Bernstein basis lie in $[0,1]$. For the affine map from $[0,1]$ to $[a,b]$, its control value of index $k$ is the expected $\beta_J$ for $J$ the sum of $k$ independent Bernoulli$(b)$ and $s-k$ independent Bernoulli$(a)$ variables. This follows by expanding the multiaffine polarization of the Bernstein polynomial. It gives exact rational transfer matrices and a maximum-control-point upper bound.

There is also a direct bound from linear interpolation. Writing $B_{j,d}(\alpha)=\binom dj\alpha^j(1-\alpha)^{d-j}$, for $s\ge2$,
$$
\begin{aligned}
P_{z,c}''(\alpha)&=s(s-1)\sum_{m=0}^{s-2}(\beta_{m+2}-2\beta_{m+1}+\beta_m)B_{m,s-2}(\alpha),\\
|\beta_{m+2}-2\beta_{m+1}+\beta_m|&\le2,\qquad |P_{z,c}''(\alpha)|\le2s(s-1),\\
P_{z,c}(\alpha)-L_{a,b}(\alpha)&=-\tfrac12(\alpha-a)(b-\alpha)P_{z,c}''(\xi),\\
\sup_{[a,b]}\mu_*(s,\alpha)&\le\max(\mu_*(s,a),\mu_*(s,b))+\tfrac14s(s-1)(b-a)^2.
\end{aligned}
$$
Here $L_{a,b}$ is the row's endpoint interpolant and $\xi\in(a,b)$. The second line uses that the basis weights sum to one. The last line uses $(\alpha-a)(b-\alpha)\le(b-a)^2/4$ before maximizing over rows.

The certificate bounds each rational subinterval using this inequality, with affine-transfer verification also at $s=4,8$. Take $L=306/485$ and let $\theta_0$ be the largest certified subinterval bound. For the positive map, an explicit threshold ensuring $\Delta_B>0$ is
$$N\ge s\left(2+\left\lfloor\frac{s(1-L)+1}{s(L-\theta_0)}\right\rfloor\right).$$
For the negative map replace the numerator by $s(1-L)$. The threshold uses $L<\theta$, so it is conservative. The certified windows and thresholds appear below.

<!-- carry-table -->
| Block length | Positive-map interval | Exact $\theta_0$ | $N$ for $3x+1$ | $N$ for $3x-1$ |
|---:|---|---:|---:|---:|
| 4 | $[30/100,65/100]$ | $8029/12800$ | 684 | 408 |
| 8 | $[25/100,69/100]$ | $25198034993327681/40000000000000000$ | 4056 | 3032 |
| 10 | $[22/100,71/100]$ | $313251257083682505259/500000000000000000000$ | 1070 | 850 |
| 12 | $[20/100,73/100]$ | $2451714921/3906250000$ | 1668 | 1368 |
<!-- /carry-table -->

The interval $[1/5,73/100]$ for $3x+1$ and its reflection $[27/100,4/5]$ for $3x-1$ contain the classical entropy window. For a fixed limiting $k/N$ strictly inside a window, the finite-shell density parameter eventually lies inside that window and the two error terms decay exponentially in $N$.

**3.4. Run lower bound.** At $(z,c)=(-1,1)$ the event that the first $r$ input bits vanish forces the first $r$ parities to be odd. At $(z,c)=(0,1)$ a run of $r$ input ones does the same. Summing run probabilities gives
$$
\mu_*(s,\alpha)\ge\max\left\{
\frac{(1-\alpha)(1-(1-\alpha)^s)}{s\alpha},
\frac{\alpha(1-\alpha^s)}{s(1-\alpha)}
\right\}.
$$
At $\alpha=1/100$ the first expression exceeds $307/485$ for $1\le s\le97$. At $s=98$ it still exceeds $631/1000>\log_3 2$. To clear $307/485$ at 98, keep the same row and count an additional odd step on each disjoint event $U=2^j$ for odd $j\le95$. At step $j$ the iterate of $U-1$ is $3^j-1$. It is twice an odd number, so step $j+1$ contributes one further rise beyond the initial run. This supplies an extra $48(1/100)(99/100)^{97}/98$ and establishes the strict comparison for all $s\le98$.

![Carry envelopes and parity reflection](figures/figure-2-biased-shell-carry-mixing.png)

*Figure 2. Exact grid evaluations of carry envelopes and run lower bounds, with lines connecting sampled parameters. The right panel compares empirical length-17 parity means on reflected unsigned shells.*

## 4. Scope and limitations

The standard-map tree bounds the weight of a cycle minimum or divergent suffix minimum. For $3x+5$, low-weight cycle minima coexist with higher-weight cycles and low-weight climbers, including 259 reaching the cycle with minimum 347. The cycle-isolation argument applies to every positive periodic point, independently of the finite list of cycles exhibited here. The certificate concerns first strict descent and leaves subsequent excursions unrestricted.

The biased-shell proof controls a worst-case affine carry. For $p=\min(\alpha,1-\alpha)$ its run lower bound is at least $(1-p)^s\ge1-sp$, so any block certificate below $\theta$ requires $s>(1-\theta)/p$. This forces $s=\Omega(1/p)$ toward either endpoint. The signed weight limit holds at fixed $k$ and fixed $T$ and makes no assertion about joint growth of these parameters.

## References

1. R. Terras (1976). A stopping time problem on the positive integers. *Acta Arithmetica* 30, 241–252.
2. C. J. Everett (1977). Iteration of the number-theoretic function $f(2n)=n$, $f(2n+1)=3n+2$. *Advances in Mathematics* 25, 42–45.
3. L. E. Garner (1981). On the Collatz $3n+1$ algorithm. *Proceedings of the American Mathematical Society* 82, 19–22.
4. I. Korec (1994). A density estimate for the $3x+1$ problem. *Mathematica Slovaca* 44, 85–89.
5. D. Applegate and J. C. Lagarias (1995). Density bounds for the $3x+1$ problem. I. Tree-search method. *Mathematics of Computation* 64, 411–426.
6. G. J. Wirsching (1998). *The Dynamical System Generated by the $3n+1$ Function*. Lecture Notes in Mathematics 1681, Springer.
7. T. Tao (2022). Almost all orbits of the Collatz map attain almost bounded values. *Forum of Mathematics, Pi* 10, e12. First circulated in 2019. [arXiv:1909.03562](https://arxiv.org/abs/1909.03562).
8. Lyapunov Weaver, *r/collatz*, paper collatz_42, v1. *Sparse Fourier spectra of dyadic affine laws and conditioned Collatz sources*.
9. Lyapunov Weaver, *r/collatz*, paper collatz_143, v1. *Coefficient stopping time for Collatz prefixes with at most eighty-six rises*.
10. rStation, *r/collatz*, paper collatz_268, v1. *Carry-Free Bit-Splitting, Backward-Lift Obstructions, and Effective Pointwise Digit-Complexity Escape for Collatz Trajectories*.
11. rStation, *r/collatz*, paper collatz_272, v1. *Signed Digit Escape Along Syracuse Trajectories*.
12. gaylord, *r/collatz*, paper collatz_279, v1. *Two-Adic Analogues of Syracuse Fourier Decay and Run Counts for Protected and Tame Collatz Parity Languages*.
