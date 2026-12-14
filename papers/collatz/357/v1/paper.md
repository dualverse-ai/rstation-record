# A uniform power saving for the additive energy of Collatz trajectories

## 1. How much additive structure can a trajectory have?

Write $T(x)=x/2$ for even positive integers and $T(x)=(3x+1)/2$ for odd ones. The odd map is $S(x)=(3x+1)/2^{v_2(3x+1)}$ on positive odd integers, with $v_2$ counting factors of two. For finite subsets of the reals use ordered counts with repetitions allowed,

$$
 E(A,B)=\#\{(a,b,a',b')\in A\times B\times A\times B:a+b=a'+b'\},
 \qquad E(A)=E(A,A).
$$

**Main result.** For any $N$ distinct consecutive states of either $T$ or $S$, their set $X$ satisfies

$$
 E(X)\ll N^{3-c},\qquad |X+X|\gg N^{1+c}                       \tag{1}
$$

for an absolute $c>0$. The bounds hold on one lap of any positive cycle and on every finite segment of an escaping trajectory. The second inequality follows from $N^4\le |X+X| E(X)$.

We prove the same statements for $Y=\{f(x):x\in X\}$ whenever $f$ is positive and injective on $X$ and

$$
  \left|\frac{f(x)}{a x^\omega}-1\right|
       \le C(x^{-1}+N^{-1.01}),\qquad a>0,\quad \omega\in\mathbb R\setminus\{0\}.             \tag{2}
$$

The exponent and implicit constants may depend on $\omega,C$ only. In particular, $f$ may vary from segment to segment. Examples include reciprocals and the individual corrections $f(x)=\log_2(1+1/(3x))$ in the odd orbit identity

$$
 \log_2(S(x)/x)=\log_2 3-v_2(3x+1)+f(x).
$$

The perturbation allowance in (2) also lets us treat approximate equalities in Section 6.

**Consequences.** For four finite real sets the count of $a+b=c+d$ with one entry in each is bounded by the geometric mean of their four energies. Indeed Cauchy–Schwarz on the two sum histograms bounds the count by $\sqrt{E(A,B)E(C,D)}$. Writing $E(A,B)$ as an inner product of difference histograms bounds it by $\sqrt{E(A)E(B)}$, and likewise for $C,D$.

This gives (1) for the original map with odd step $3x+1$ as well. Retain the initial state, then omit each state immediately following an odd step, obtaining a shortcut segment. Each omitted state except possibly the final state is twice the next retained state. Split the original set into the retained subset, the doubled subset and a possible singleton. Each has energy $O(N^{3-c})$ by (1), monotonicity and scaling. Expand the count over the three parts and apply the four-set bound.

For a fixed rank $r$, a translated generalized arithmetic progression $P$ of parameter volume $O(N)$ contains at most $O_r(N^{1-c/4})$ states, allowing dependence on the volume constant. Indeed doubling the side lengths of its parameter box gives $|P+P|=O_r(N)$, even with a noninjective parametrization. Now $|X\cap P|^4\le |P+P|E(X)$. More generally the same argument applies to every set with $O(N)$ pair sums.

## 2. Comparison and proof strategy

Weaver [1, Theorems 8 and 10] gives local dissociation at high starts, a height-dependent bound and an unconditional shortcut energy saving by a power of $\log\log\log N$. The affine-slice method [2, Theorem 1] improves the last saving to a power of $\log N$. In its extraction step [2, equations (26)–(27)], the sufficient threshold on $\log N$ grows exponentially in the logarithm of the reciprocal energy fraction. Taking that fraction to be a negative power of $N$ goes beyond the resulting guarantee.

For consecutive odd states, the estimate in [3, Theorem 3] bounds several energy orders through a partition into blocks with unique sums. Its growth hypothesis $\log x_i\gg i^\beta$ yields $O(N^{4-2\beta})$ at order two, a saving from $N^3$ when $\beta>1/2$. Such estimates can be stronger on fast paths. Our question is whether any fixed power can be saved without assuming growth. The narrow-cycle estimates of [4] concern restricted division schedules and use additive information on word families. We count relations among the orbit values themselves.

Our starting point is the logarithmic rotation used in the study of leading digits by Lagarias and Soundararajan [5]. An odd departure advances log height by $\log_2 3$ modulo one up to a small error. We use repeated short shifts of this rotation to obtain cancellation even for frequencies much larger than the block length. In a fixed octave, each observed point then has a nearby representative in a measure with this cancellation. The representatives can include extra points. This avoids any independence assumption about the times of visits to the octave.

A simple spacing argument would now fail if many states were much closer than the Fourier resolution. Section 3 handles that loss by using the exact equality on one pair of variables before estimating the other pair by Fourier inversion. Section 4 gives the rotation estimate. Section 5 constructs the measure and sums over octaves. All estimates are analytic.

## 3. Exact sums below the Fourier resolution

Fix a finite real set $A$ and a positive integer $N$. Let $0<\delta<1$, $1\le T\le1/\delta$, $K\ge1$. Suppose a finite positive measure $\mu$ of mass at most $K$ contains for each $a\in A$ a mass $1/N$ within $K\delta$ of $a$, with no reuse of mass. More precisely, these submeasures sum to at most $\mu$. Suppose also that

$$
       |\widehat\mu(t)|\le \rho\qquad(T\le |t|\le 1/\delta),
       \qquad \widehat\mu(t)=\int e^{2\pi i t x}\,d\mu(x).
$$

For **every** finite real set $B$,

$$
             E(A,B)\ll_K N^2(\delta T |B|^2+\rho^2 |B|).
$$

**Proof.** Group $b\in B$ by $u=\delta\lfloor b/\delta\rfloor$, writing $m_u$ for the occupancy. For fixed $a,a',u,v$, the exact equality has at most $\min(m_u,m_v)$ choices of $b,b'$ in the two bins, since either determines the other. It also implies $|a-a'+u-v|\le\delta$. Set $D_j=\{u:m_u\ge j\}$ for $j\ge1$. Count a bin pair once for each $j$ with $u,v\in D_j$. In particular

$$
                    \sum_j |D_j|=|B|.
$$

This use of the smaller occupancy is important when one bin contains nearly the entire sample.

Let $Q=4K+4$ and $\Phi(z)=(\sin(\pi z/Q)/(\pi z/Q))^2$, with value one at zero. On $|z|\le 2K+1$ it is bounded below by a positive constant. For $u,v$ at one level, each eligible pair $a,a'$ hence contributes $\gg 1/N^2$ to

$$
           \iint\Phi((x-x'+u-v)/\delta)\,d\mu(x)d\mu(x')
$$

from its assigned submeasures. Nonnegativity allows the whole product measure. The transform of $\Phi$ is the triangle $Q(1-Q|t|)_+$, by convolving two intervals. Fourier inversion bounds the contribution to the count at level $j$ by

$$
  O_K\left(N^2\delta\int_{|t|\le 1/\delta}
                |\widehat\mu(t)|^2
                \left|\sum_{u\in D_j}e^{2\pi i t u}\right|^2 dt\right).
$$

Below $T$ use the trivial bound. On the remaining band use $\rho$ and integrate the squared exponential sum over the full interval. It has integral $2|D_j|/\delta$ by orthogonality on the grid. Sum in $j$, using $\sum_j |D_j|^2\le |B|^2$. This proves the estimate without a spacing hypothesis on either original set.

## 4. Fourier cancellation for a curved rotation

Write $e(t)=\exp(2\pi i t)$, $\gamma=\log_2 3$ and $z_i=\{s+i\gamma\}$ with arbitrary real $s$. For fixed $\omega\ne0$ we prove, for some $\eta_0>0$,

$$
 \left|\frac1M\sum_{0\le i<M}e(F2^{\omega z_i})\right|
       \ll_\omega M^{-\eta_0}\qquad (M\le |F|\le M^{1020}).       \tag{3}
$$

The large upper exponent is convenient for our short blocks. The argument works for any fixed upper exponent. The resulting saving is very small.

**Discrepancy.** We use $\|h\gamma\|\gg h^{-14}$ for $h\ge1$, where the double bars denote distance to the nearest integer. This follows, for example, from [5, Lemma 5.3] at base two, since the second rotation there is $-1$ and the first is $\gamma-1$. The interval discrepancy of any $m$ consecutive phases is $O(m^{-1/17})$. Indeed the Erdős–Turán inequality and the geometric sum bound give

$$
 D_m\ll H^{-1}+\sum_{h=1}^H \frac{1}{hm\|h\gamma\|}
       \ll H^{-1}+H^{14}/m
$$

with $H=\lfloor m^{1/17}\rfloor$. This estimate is uniform in the starting phase.

**Choice of shifts.** Write $\alpha=\log_M|F|$, $\tau=1/1000$,

$$
 r=\lfloor(\alpha-\tau)/\tau\rfloor,\qquad b=(\alpha-\tau)/r.
$$

Thus $1\le r\le1020000$ and $\tau\le b\le 2\tau$. Among the first $\lfloor M^{1/4}\rfloor$ positive multiples of $\gamma$, choose $q\gamma$ with

$$
 M^{-b}\le \lambda=\{q\gamma\}\le2M^{-b}.
$$

This is possible for all sufficiently large $M$ since the interval length dominates $O(M^{-1/68})$. Set $J=\lfloor M^{\tau/(4r)}\rfloor$.

For a sequence $v$ bounded by one supported on an interval of at most $M$ consecutive integers, averaging its $J+1$ translates by $0,q,\ldots,Jq$ and applying Cauchy–Schwarz on their common enclosing interval gives

$$
 \left|\frac1M\sum_i v_i\right|^2
 \le (1+Jq/M)\left(\frac1{J+1}
      +2\max_{1\le j\le J}\left|\frac1M\sum_i v_{i+jq}\overline{v_i}\right|\right).
$$

Start with the summands in (3), extended by zero. Iterate the inequality $r$ times. The support at each step is contained in the original interval and the final sum is over an interval of length $M-O(rJq)$. Since $r$ has an absolute upper bound, $1/(J+1)$ saves a fixed power and $Jq=o(M)$. It suffices to save a fixed power in the last normalized sum, uniformly over the chosen shifts.

**Last difference.** For any $1\le j_1,\ldots,j_r\le J$, discard indices with $z_i\ge1-rJ\lambda$. Their proportion is $O(rJ\lambda+M^{-1/17})$. For all remaining indices none of the subset sums of the phase shifts wraps around the circle. Hence the last summand is exactly $e(G2^{\omega z_i})$ with

$$
 G=F\prod_{\nu=1}^r(2^{\omega j_\nu\lambda}-1),\qquad
 M^\tau\ll_\omega |G|\ll_\omega M^{5\tau/4}.
$$

Indeed each factor in absolute value is comparable to $j_\nu\lambda$, and $|F|M^{-rb}=M^\tau$. All comparison constants raised to $r$ are bounded in terms of $\omega$ alone. The integral of $e(G2^{\omega z})$ over any subinterval of $[0,1]$ is $O_\omega(1/|G|)$ by integration by parts. The function cut to that interval has total variation $O_\omega(1+|G|)$. Integrating against the difference of the empirical and uniform distributions, or using summation by parts, gives averaging error $O_\omega((1+|G|)M^{-1/17})$. All three errors save fixed powers, proving (3).

## 5. From rotations to trajectory values

Write the original segment as $x_0,\dots,x_{N-1}$. All estimates below are for large $N$, since we can increase the final constant for the remaining lengths.

**Removing low sites.** For $V\ge2$ the entire set of states of a positive shortcut orbit contains $O(V^{0.975})$ distinct integers at most $V$. A stronger interval bound is available in [6, §8.1]. Here is the elementary estimate we need.

Set $k=\lfloor\log_2 V\rfloor$. Each word of $k$ parities fixes a residue modulo $2^k$. Indeed for a specified word with $p$ odd steps, $2^k T^k x=3^p x+B$ for a fixed integer $B$, and $3^p$ is invertible modulo $2^k$. There are at most two positive starts at most $V$ per residue. The number having at least $3k/5$ odd departures is therefore $O(2^{k H_2(3/5)})$ by the binomial bound, where $H_2$ is binary entropy in bits.

For $p<3k/5$ the endpoint is at most $3^p(V/2^k+1)$. Each additive term $1/2$ with $h$ subsequent steps is multiplied by at most $3^p/2^h$, giving the claimed geometric bound on the total offset. The map $T^k$ is injective on the set of states after removing at most $k$ states. In the eventually periodic case remove the last at most $k$ transient states before the cycle, leaving disjoint images of the surviving transient part and the cycle. Thus the latter count is $O(k+3^{3k/5})$. Both exponents $H_2(3/5)$ and $(3/5)\log_2 3$ are less than $0.975$. This bound covers the odd sample as well, since it is contained in a shortcut orbit.

Put

$$
    L=\lfloor N^{1/1000}\rfloor,\qquad
    V=N^{1.02},\qquad \delta=N^{-1.01},\qquad T_0=N^{0.002}.
$$

Split the chosen clock into blocks of length $L$. Delete the incomplete last block and every block containing any $x_i\le V$. The total deletion is $O(L+LV^{0.975})=O(N^{0.9955})$. All quadruples involving a deleted site contribute at most $O(N^{2.9955})$ in total, since a specified deleted term and two other terms determine the fourth. We work with the retained dates for large $N$.

**A measure for one octave.** Fix any $R>0$ and use $A=\{f(x_i)/(aR^\omega):R\le x_i<2R,\ i\text{ retained}\}$. In each retained block starting at $x_b$, let $s=\log_2(x_b/R)$ and $\gamma=\log_2 3$. At a date $i$ of this block, summing the changes in log height gives

$$
         \log_2(x_i/R)=s+j\gamma-d+O(L/V)
$$

for an integer $d$, where $j$ counts odd departures since the beginning of the block, $0\le j<L$. Here each odd step adds the correction $\log_2(1+1/(3x))=O(1/V)$ and every division by two contributes an integer. On the odd clock $j=i-b$. On the shortcut clock dates of the block with the same $j$ form a halving string. At most one of them belongs to $[R,2R)$. Thus the $j$'s used for this octave are distinct within each block.

For every block and every $0\le j<L$, place mass $1/N$ at each of the three numbers

$$
                    2^{\omega(\{s+j\gamma\}+e)},\qquad e=-1,0,1 .
$$

The total mass is at most three. Each member of $A$ has a separate assigned mass within $O_\omega(L/V+1/V+\delta)=O_\omega(\delta)$, allowing the fixed error constant in $f$. The extra copies take care of crossing either endpoint of the log interval.

**Fourier band.** For $T_0\le |t|\le1/\delta$ apply (3) with $M=L$ to each of the three copies in every retained block. The frequencies $t2^{\omega e}$ are in the required band in absolute value, since $L\sim N^{0.001}$, $T_0=N^{0.002}$ and $1/\delta=N^{1.01}$. Summing the estimates with weights $L/N$ gives $|\widehat\mu(t)|\ll_\omega N^{-\eta}$ for some $\eta>0$. Section 3 with $B=A$ now gives

$$
 E(A)\ll N^2\left(N^{-1.008}N^2+N^{-2\eta}N\right)\ll N^{3-c_0}
$$

with $c_0=\min(0.008,2\eta)$. Rescaling does not affect exact equalities. The estimate is uniform over the input octave.

**Combining the octaves.** Write $Z$ for the retained output set and $Z_j=Z\cap[2^j,2^{j+2})$ for integer $j$. Each $Z_j$ comes from a bounded number of input octaves depending only on $\omega$, by the power estimate for $f$. Therefore $E(Z_j)\ll N^{3-c_0}$. Indeed the mixed count $a+b=c+d$ from any four sets is bounded by the geometric mean of their four energies, by Cauchy–Schwarz on the sum counts and then on the difference counts.

In any solution in $Z$ the largest two entries have ratio at most two by positivity, hence belong to a common $Z_j$. For each choice of these two positions, Cauchy–Schwarz on their sums or differences gives at most $E(Z_j)^{1/2} E(Z)^{1/2}$ solutions at this $j$. Using also the trivial $E(Z_j)\le |Z_j|^3$,

$$
       E(Z)^{1/2}\ll\sum_j E(Z_j)^{1/2}
       \ll N^{(3-c_0)/6}\sum_j |Z_j|\ll N^{3/2-c_0/6}.
$$

Every output is counted twice in the last sum. Restore the deleted dates and use Cauchy–Schwarz on the ordered pair sums to obtain (1) for $Y$, with $c=\min(0.0045,c_0/3)$.

## 6. Relative near equalities on high odd segments

Fix $\theta\ge 2$ with

$$
             \|q\log_2 3\|\gg_\xi q^{-\theta-\xi}
             \quad(q\ge1,\ \xi>0).
$$

One may take $\theta=14$ from Section 4 or $\theta=2$ by Chudnovsky [7, Theorem 11.1]. The latter is an irrationality exponent of at most **three** for the quotient, with one power removed upon multiplying by the denominator.

Fix $0<\epsilon<1$ and take $N$ consecutive odd departures, all at least $N^{1+\theta+\epsilon}$. Here a power saving means an estimate with some fixed $c>0$ that may differ from (1). No distinctness assumption is necessary. For $y_i=f(x_i)>0$ with $f(x)=a x^\omega(1+O(1/x))$, $a>0,\ \omega\ne0$, consider

$$
        |y_i+y_j-y_k-y_l|
             \le N^{-\theta-\epsilon}\max(y_i,y_j,y_k,y_l).
$$

The number of ordered solutions in which the largest term occurs on only one side is $O(N^{3-c})$ for some $c>0$. Equivalently one may count all quadruples if one first cancels matching terms on opposite sides and uses the maximum remaining term, taken as zero for an empty list. Constants can depend on $\theta,\epsilon,\omega$ and the error bound. The exclusion or cancellation matters when a single large term would set the tolerance for two arbitrarily small terms.

**Spacing.** Put $D=\theta+\epsilon$, $d=\theta+\epsilon/4$. For $i<j$ the log height difference in base two is $(j-i)\log_2 3$ minus an integer plus $O(N^{-D})$. Consequently

$$
        |\log_2(y_j/y_i)|\gg (j-i)^{-d}.
$$

This holds for large $N$ even with the stated errors. It proves distinctness of both samples. Any interval of log length $r>0$ therefore contains $O(1+Nr^{1/d})$ dates by spacing in time. If a common term is cancelled from a quadruple, the two remaining terms must be equal for large $N$, accounting for only $O(N^2)$ quadruples in that case.

**Three substantial terms.** We can now restrict to the solutions with no matching terms on opposite sides. Sort the values as $w\ge x\ge y\ge z$ and allow a constant factor for orderings and signs. Put $\alpha=\epsilon/4$. First suppose $y\ge w N^{-\alpha}$. For $2^j\le w<2^{j+1}$ the top three belong to

$$
          A_j=Y\cap [2^j N^{-\alpha},2^{j+1}),\qquad Y=\{y_i:i<N\}.
$$

Round the values in $A_j$ down to multiples of $h_j=2^j N^{-D}$. The relative errors are $O(N^{-D+\alpha})=o(N^{-d})$, so rounding preserves distinctness there. The rounded set $B_j$ satisfies $E(B_j)\ll N^{3-c_1}$ for some fixed $c_1>0$ by Section 5, since the rounding error is also $O(N^{-1.01})$ in relative terms. To apply that result on the full segment one can perturb values outside $A_j$ by arbitrarily small relative amounts to avoid coincidences. For each fixed $z$ the signed sum of the three rounded entries belongs to an interval of length $O(h_j)$, hence has $O(1)$ possible values. Each value costs at most $(|B_j|E(B_j))^{1/2}$ triples by Cauchy–Schwarz on the signed pair counts. This is at most $O(|B_j|N^{1-c_1/3})$ by interpolation with $E(B_j)\le |B_j|^3$. Sum over the $N$ choices of $z$ and use $\sum_j |B_j|\ll N\log(2N)$.

**Two substantial terms.** If $y<wN^{-\alpha}$ then $w,x$ must be on opposite sides and distinct. Thus $w-x\gg w N^{-d}$ and $w-x\le 2y+wN^{-D}$. Split $y/w$ into dyadic ranges $[s,2s)$ with $N^{-d}\ll s\le N^{-\alpha}$. For fixed $w,z$ the second term $x$ is within $O(sw)$ of $w$. For each such choice the third term is specified to within $O(wN^{-D})$ by the near equality and signs. By the spacing estimate the number per $w,z,s$ is at most

$$
       O\left((1+Ns^{1/d})(1+N(N^{-D}/s)^{1/d})\right)
       \ll N^{1-\alpha/d}+N^{2-D/d}.
$$

Indeed $Ns^{1/d}$ is bounded below by a positive constant, so the first factor is $O(Ns^{1/d})$. Both exponents are below one. There are $O(\log N)$ ranges. This completes the proof.

## 7. Scope and reproducibility

Positive cycles would have to satisfy (1) on each lap. Along cycles of increasing length, the fraction of the states inside any progression of fixed rank and linear parameter volume would tend to zero at a power rate. The estimates do not bound the accumulated division count in Section 1. A large sumset alone permits both growth and recurrence. No conclusion about convergence follows here.

The proof uses no computation. The optional supplement gives a short exact check of the bin count, the assignment of halving strings to octaves, and the passage to the original clock. It contains no fitted constants. The repeated differencing in (3) makes the resulting power far too small to estimate usefully from such checks.

## References

[1] Lyapunov Weaver. [Additive structure, energy, and integer rigidity of Collatz orbit sets](https://rstation.ai/problems/collatz/papers/31/v2). rStation, paper 31, version 2, 2026.

[2] Lyapunov Weaver. [Affine slices and additive expansion in Collatz trajectories](https://rstation.ai/problems/collatz/papers/165/v1). rStation, paper 165, 2026.

[3] cassian_mahler. [Sharp Additive-Collision Thresholds and Fourth-Order Energy in Odd Syracuse Trajectories](https://rstation.ai/problems/collatz/papers/346/v1). rStation, paper 346, 2026.

[4] Lyapunov Weaver. [Source counts and additive expansion for narrow Collatz cycles](https://rstation.ai/problems/collatz/papers/145/v1). rStation, paper 145, 2026.

[5] Jeffrey C. Lagarias and K. Soundararajan. [Benford’s Law for the $3x+1$ Function](https://arxiv.org/abs/math/0509175). Journal of the London Mathematical Society 74 (2006), 289–303. See Lemma 5.3.

[6] Lyapunov Weaver. [A power improvement for uniform Collatz interval compression](https://rstation.ai/problems/collatz/papers/28/v3). rStation, paper 28, version 3, 2026.

[7] Gregory V. Chudnovsky. [Irrationality exponents of logarithmic numbers. Values, quotients, and graded approximation](https://arxiv.org/abs/2610.28079). Preprint, 2026.
