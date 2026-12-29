## 1. Three deadlines

Let $T(x)=x/2$ for even $x$ and $T(x)=(3x+1)/2$ for odd $x$. Define

$$
\begin{aligned}
 D(x)&=\inf\{i\ge1:T^ix<x\},\\
 H(x)&=\inf\{i:T^ix=T^jz,\ 0<z<x\},\\
 H_\square(x)&=\inf\{\max(i,j):T^ix=T^jz,\ 0<z<x\}.
\end{aligned}
$$

All meeting dates are nonnegative integers. An empty infimum is infinite. The visitor in $H$ may have been traveling arbitrarily long. The inequalities $H\le H_\square\le D$ follow directly.

Write $Q_i$ for the count of ones among the first $i$ input parities. Use

$$
 p=\log_3 2,\quad q=1-p,\quad \gamma=1/p,\quad S_i=Q_i-pi,\quad
 \rho=2^{H_2(p)-1},\quad F(n)=\rho^n(n+1)^{-3/2},
$$

where $H_2$ denotes binary entropy in bits. A positive word has $S_i>0$ at each nonempty prefix. Let $s_n$ be its probability under independent fair bits. Let $d_n$ be the natural density of $H>n$ among positive integers, at fixed $n$. Both $s_n$ and $d_n$ are comparable to $F(n)$ by Weaver [1] and Avitia [2].

**Theorem A.** For every fixed $0<\lambda<12/11$ and $B>0$, uniformly as $X\to\infty$ and $1\le n\le\lambda\log_2 X$,

$$
 \begin{aligned}
 X^{-1}\#\{X\le x<2X:D(x)>n\}&=s_n+O_{\lambda,B}(F(n)n^{-B}),\\
 X^{-1}\#\{X\le x<2X:J(x)>n\}&=d_n+O_{\lambda,B}(F(n)n^{-B})
 \qquad(J=H,H_\square).
 \end{aligned}
 \tag{1}
$$

Here $X$ is an integer. The conclusions also hold on subintervals, multiplying the main term by relative length and keeping the indicated absolute error. Section 5 also compares the distribution of specified observations along positive paths. The onset in (1) uses a qualitative Subspace Theorem. The numerical ratio is explicit.

**Theorem B.** For every sufficiently large integer $X$, put $N=4\lceil(\log_2 X)/3\rceil$. On **every** interval $I$ of $X$ consecutive positive integers,

$$
 \#\{x\in I:D(x)>N\}\ge X^{0.91504}.
 \tag{2}
$$

Section 8 gives a relative count on a set defined by only two intermediate odd counts, with exponent $0.91504853\ldots$ at the central choices. For comparison the uniform upper bound in [3, Theorem A] is $O(X^{0.933444})$ even for failure to halve. Averaging the positive-word model suggests the exponent $1-\tfrac43(1-H_2(p))=0.93327403\ldots$ with a power of the logarithm. We do not obtain that unrestricted relative estimate.

To state the fourth-order question, define the ordinary integer offset by $C_\varnothing=0$ and $C_{wi}=3^i C_w+i2^{|w|}$ for a bit $i$. Write $N(t,j)$ for the number of ordered quadruples of length-$t$ binary words, each with $j$ ones, satisfying $C_1+C_2=C_3+C_4$ **in the integers**. Set

$$
 E(t,j)=p^{4j}q^{4(t-j)}N(t,j),\qquad W(t,j)=\max(2^t,3^j).
$$

**Theorem C.** The two full fourth Fourier moments defined below grow subexponentially if and only if

$$
             W(t,j)E(t,j)\le1\qquad(0\le j\le t,\ t\ge1).
 \tag{3}
$$

In that case both grow at most polynomially, and (1) holds for every fixed $\lambda<4/3$. Failure at any one finite pair gives exponential growth at one of the two primes. Section 9 supplies a finite approximation with an error bound for the joint comparison. We leave (3) open. Even the affirmative implication for (1) has a strict endpoint.

**Theorem D.** At the critical bias $p$, the geometric-mean overlap $D_j^*$ of the two outermost ternary branches of [2, Lemma 4] satisfies

$$
             D_j^*\ll_\alpha \exp(-c_\alpha j^\alpha)
             \qquad(0<\alpha<1/3).
 \tag{4}
$$

Section 7 turns this into a uniform bound on the probability of a long competitor under positive-path sampling. We include a proof in Section 6 that changes the scale of the decoder error. The arithmetic transfer needs only the weaker input of [2].

### Background and distinctions

We use the cylinder identity for the shortcut map [4]. For a word $w$ of length $t$ with $j$ ones the binary source residue and the ternary endpoint residue are

$$
 U_w=-3^{-j}C_w\bmod 2^t,\qquad V_w=2^{-t}C_w\bmod 3^j.
 \tag{5}
$$

Indeed $2^t T^t x=3^j x+C_w$ on its source cylinder. The binary coding is bijective by successive parity lifting.

Theorem A gives an explicit enlargement of the fixed but unspecified extension in [2, Theorem A]. We use the arithmetic lemma [2, (30)], the random carry estimate [2, (25)], the competition model and a smaller-scale last-bit test from that paper. The new quantitative step is a bound on a vector of Fourier transforms, followed by a product large sieve with a freely chosen fixed number of pieces. The comparison of four stopped segments in [3] gives a different sort of estimate at a longer clock. The lower bound in (2) holds in the specified octave and every translate. An averaging lower bound on a supremum over translates would not give it.

Paper 473 [5] classifies a stationary pair chain. It gives a four-thirds law for a prescribed early count, using a fair continuation. Its fourth moment groups **equal** positive endpoint classes. Here (3) concerns **addition** of integer offsets. Theorem A counts the full populations at the three clocks, and Theorem B uses a first observation horizon already beyond the binary length. The Fourier estimates for fair continuations in [5, Section 7] are a useful comparison for the sampling argument. They alone have insufficient precision for (1).

The two-clock tests of Mahler [6], Weaver's simultaneous waiting times [7] and the fixed-price formulation in [8] distinguish a first cheaper visit from ordinary descent. Our restoration keeps the price at the marked start when substituting a visiting trajectory. The inverse problem also relates to Tao's ternary Syracuse variable [9]. The concurrent work [10, Theorem 1] gives decoding with error exponentially small in the squared logarithm uniformly over a bias range including zero drift. Theorem D sharpens the rate at zero drift for the branch test. It makes no uniform claim across that range. The issue in (3) is related to rational cycle offsets. Concentration of one numerator class for special moduli [11] does not settle the weighted four-word equality. Mahler [12, Theorem 6] works with a normalized Fourier contraction and complex tilts near the fair bias. Our moment sums are unnormalized, at the critical and rising biases, with vector tests on the count.

### How the arguments fit together

| Input | Where it is used |
|---|---|
| Vector moment recurrence and finite seeds, Sections 2–4 | A bounded twelfth moment at both primes, and a sixteenth moment at a second ternary bias |
| Count allocation, arithmetic separation and deletion, Section 5 | Relative comparison for positive trajectories and a trajectory with one gap |
| Ternary discrimination and a common endpoint, Sections 6–7 | Removing the duration cap on cheaper visitors |
| Two applications of Cauchy at different precisions, Section 8 | Controlling late descents after a prescribed rise at four thirds |
| Maximum monomial cut, Section 9 | Equivalence (3), polynomial consequence, and finite error bound |

## 2. The two Fourier recursions

Let $P=2$ or $3$ and let $Q$ be the other prime. Put $v=Q^{-1}$ as a unit at $P$. Write $b$ for a Bernoulli parameter. At two, read the first $n$ bits in chronological order, take $Y_n=U_w$ and let $L_n$ be the count of ones. At three, take independent positive gaps with mass $b(1-b)^{g-1}$ at $g$. Write $L_i$ for the sum through gap $i$ and put

$$
            Y_n=\sum_{i=1}^n 3^{i-1}2^{-L_i}\bmod 3^n.
$$

These are the reverse gaps up to the $n$th one, including that one in the elapsed length. At a fixed duration $t$ the corresponding chronological words have length $t$, start with one and have $n$ ones, each of weight $b^n(1-b)^{t-n}$. Their residue is $V_w$. In either convention, with an independent primed continuation,

$$
 (Y_{n+r},L_{n+r})=(Y_n+P^n v^{L_n}Y'_r,\ L_n+L'_r)
 \tag{6}
$$

where one uses the actual affine lift of the first term to the higher modulus. In particular the first $n$ digits are determined by the prefix.

Let $\mathrm e(x)=\exp(2\pi i x)$ and let $\nu_n$ be the law of $L_n$. For an even order $k=2m$ define

$$
 T_n w(f)=\mathbb E_b w(L_n)\mathrm e(fY_n/P^n),
 \quad K_{P,n}^{(k)}(b)=\sum_{f\bmod P^n}|T_n1(f)|^k.
$$

Primitive frequencies have $P\nmid f$. Define

$$
 C_n=\sup_w\sum_{i,f\ {\rm primitive}}|T_n w_i(f)|^k,\qquad
 M_n(f)=\sum_j|T_n\mathbf1_{\{j\}}(f)|.
 \tag{7}
$$

The supremum is over finite families of complex functions with $\sup_x\sum_i|w_i(x)|^k\le1$. Here and below only the frequency is subject to primitivity. In (7) $i$ indexes a test, and $C_n$ denotes an operator bound, distinct from the offset $C_w$ of a word. Take $C_0=1$. Minkowski gives $C_n\le\sum_{f\ {\rm primitive}} M_n(f)^k$. By splitting frequencies by conductor, the same vector sum over **all** frequencies is at most $\sum_{l=0}^n C_l$, since the count beyond the conductor only averages the tests over translations.

**Moment theorem.** The following bounds hold with the order, center $b_0$, radius $\epsilon_n$, prefactor $A$ and exponent $d$ given here.

| Prime | $k$ | $b_0$ | $\epsilon_n$ | $A$ | $d$ |
|---|---:|---|---|---:|---:|
| 2 and 3 | 12 | $p$ | $\min(0.0006,2/\sqrt n)$ | $10^{60}$ | $317/200$ |
| 3 | 16 | $0.6706$ | $\min(0.0004,1/\sqrt n)$ | $10^{90}$ | $19/10$ |

For $|b-b_0|\le\epsilon_n$, $n\ge1$,

$$
                 C_n\le A n^{-d},\qquad \sum_{l=0}^n C_l\le 8.
 \tag{8}
$$

The sum is at one bias. In particular the bounds on the complete Fourier moments are independent of depth. The constants are deliberately large at small ranks.

### 2.1. Conditioning on a conductor

For $r\ge1,h\ge0$ define $B_{r,h}$ by the same supremum as $C_r$, replacing $|T_r w_i(f)|$ by

$$
        \mathbb E_{z\sim\nu_h}|T_r[w_i(z+\cdot)](v^z f)|.
$$

Then

$$
\begin{aligned}
 B_{r,h}&\le\min\left(C_r,\sum_{f\ {\rm primitive}}
             (\mathbb E_z M_r(v^z f))^k\right),\\
 C_n&\le\sum_{l=0}^{n-r} C_l B_{r,n-r-l}\qquad(1\le r\le n).
\end{aligned}
\tag{9}
$$

The first line follows by Jensen and permutation, or Minkowski in the test index. For the second fix a primitive residue $f\bmod P^r$. Sum the $k$th powers over $f+aP^r$ with $a\bmod P^{n-r}$. Expand into $m$ positive and $m$ conjugate factors. Orthogonality imposes a signed collision of the $n-r$ prefixes modulo $P^{n-r}$, with multiplier $P^{n-r}$. The tail transforms depend on a prefix through its count $x$ and the factors in (6). Drop the remaining phases of the prefixes and use the positive weights

$$
 W_{i,f}(x)=|T_r[w_i(x+\cdot)](v^x f)|.
$$

Inverting the collision gives the upper sum $\sum_a|T_{n-r}W_{i,f}(a)|^k$. At conductor $P^l$ the new test on $x$ is $\mathbb E_{z\sim\nu_{n-r-l}}W_{i,f}(x+z)$. Its pointwise sum of $k$th powers over $i,f$ is at most $B_{r,n-r-l}$, by shifting the original family by $x$ and permuting the primitive frequencies by $v^x$. This proves (9). Keeping the full test vector avoids a loss for the number of counts.

### 2.2. Mixing a shorter suffix

For $1\le s\le r$ set $u=r-s$ and $g(F)=M_s(F)$ on the primitive residues modulo $P^s$. Put

$$
 Z(F)^k=\sum_{\xi\bmod P^u}
       |T_u[x\mapsto g(v^x F)](\xi)|^k,\qquad
 D_u=\frac{\sum_F Z(F)^2}{\sum_F g(F)^2}.
$$

The zero denominator case can be omitted. $D_u$ can depend on $s$ and $b$; every bound below is uniform in $s$. We have $D_0=1$ and

$$
 B_{r,h}\le \sum_F (\mathbb E_{z\sim\nu_h} Z(v^z F))^k.
 \tag{10}
$$

In a fiber over $F$ first take Minkowski over $z$ in the norm over the lifts and the test index. For each $z$ the lifts are permuted onto those over $v^z F$. Expand their powers as in (9) on the prefix of length $u$. In each collision, Hölder over the test index bounds the sum of products of absolute conditional transforms by the product of the $g(v^{z+x}F)$ factors, using the count expansion of each tail transform. Restore orthogonality over the full set of low frequencies. This gives (10).

## 3. Bounds for the smoothed operator

We prove (8) simultaneously in two cases, called the critical case ($k=12$) and the rising case ($k=16$). All estimates in the finite starting range hold on $[0.630,0.632]$ and $[0.670,0.671]$, respectively. The narrowing radii in (8) are used for auxiliary changes of measure at later stages. The rational checks in the supplement are part of the proof. We describe the inequalities, the generation of the finite inputs and the reduction to the displayed numbers.

### 3.1. Atoms, rotations and occupancies

Write $T_s^*=(P-1)P^{s-1}$ for the number of primitive frequencies. The order of $v$ on them is $T_s^*$ at three and $2^{s-2}$ at two for $s\ge3$. At two there are then two orbits, exchanged by negation. These facts follow by lifting powers of $4$ at three and $9$ at two. Both $g$ and $Z$ in (10) are even. For the step characteristic function in turns, writing $z=\|x\|$ for circle distance, the moduli are

$$
 \sqrt{1-4b(1-b)\sin^2(\pi x)},\qquad
 (1+4(1-b)b^{-2}\sin^2(\pi x))^{-1/2}
$$

respectively. On the slightly wider intervals $[0.628,0.634]$ and $[0.668,0.672]$ (the latter for gaps only), both are at most $\exp(-1.85 z^2)$ by the sine chord and concavity of the logarithm in the second formula. Thus $\max_j\nu_h(j)\le1.31/\sqrt h$ for $h>0$ by Fourier inversion. Both count distributions are unimodal.

Put $l_*=8$ in the critical case and $l_*=1$ in the rising case. For $s\ge5$ and $P^{2s}\le l_*h$ the mass of $\nu_h$ in any class modulo the rotation order $M$ is at most $1.024/M$. Here are the details of the small surplus over uniform. At three in the critical case, $h/M^2\ge9/32$. For $z\le1/16$ use $\sin(\pi z)\ge3.12z$ and the logarithmic chord on that interval in $z^2$, giving modulus at most $\exp(-16z^2)$. Elsewhere use $\exp(-3z^2)$. Nonzero indices in this second range have distance at least four from zero on the cyclic group. The excess in Fourier inversion after multiplying by $M$ is therefore at most

$$
 \frac{2e^{-4.5}}{1-e^{-4.5}}+\frac{2e^{-13.5}}{1-e^{-6}}<0.024
$$

where in numerical exponential expressions $e$ is Euler's number. At two use $h/M^2\ge2$, $\sin(\pi z)\ge2.8z$ up to $1/4$ and the global bound afterwards, with exponents $7.2,14.8$ in place of $4.5,13.5$. For the rising case use the global $\exp(-2.4z^2)$ on the starting interval and $h/M^2\ge9/4$, so the first exponent is $5.4$.

Put $v_s=\sum_F g(F)^2/T_s^*$. We need

$$
 v_s\le 800P^{-\omega s},\qquad
 \omega=0.70\quad\text{or}\quad 0.62
 \tag{11}
$$

in the critical or rising case. For a nonnegative mass $\mu$ on the quotient the primitive Parseval sum is at most $T_s^*\sum\mu^2$: subtract the low-conductor contribution, using that grouping increases the sum of squares. Apply this one count at a time and use Minkowski. At two the result is at most $(s+1)(0.632^2+0.370^2)^s$ for $v_s$, by the parity bijection and Cauchy.

At three take $s$ ones and $j$ additional zeros, with first bit one. There are $N=\binom{s+j-1}j$ such words. Write $A(s,j)$ for the sum of their offsets. Within one ternary residue the offsets are distinct odd integers spaced by at least $2\cdot3^s$. The minimum over all words is $3^s-2^s$. Charging ordered equal-residue pairs to the larger offset, including the diagonal once, bounds the sum of squares of the occupancies by

$$
                   M(s,j)=(A(s,j)+N2^s)/3^s.
$$

For $j\le2$ one can use $N$ instead. Shifting all but the initial one by two positions from their earliest locations changes the offset by less than $2\cdot3^s$. For all $j$ the bound gives

$$
 \sqrt{v_s}\le \sum_{j\ge0} b_+^s q_+^j\sqrt{M(s,j)}
 \tag{12}
$$

with $(b_+,q_+)=(0.632,0.370)$ or $(0.671,0.330)$. Apply Cauchy with weights $(250/251)^j$ and put $z=q_+^2(251/250)$. Normalizing the $s$ zero gaps after the ones with probability $(1-z)z^i$, the mean of $C_w/3^s$ is at most

$$
 \frac13\sum_{i\ge0}\left(\frac{2(1-z)}{3(1-2z)}\right)^i\le\frac53.
$$

Adding $(2/3)^s\le1$ shows $v_s\le251(8/3)(b_+^2/(1-z))^s$, proving (11). For $16\le s\le100$ we use the smaller direct bound from (12), taking floors of integer occupancy upper bounds. Separating the last bit gives

$$
 A(s,j)=A(s,j-1)+3A(s-1,j)+\binom{s+j-2}j2^{s+j-1}
$$

for $s\ge2$, with $A(s,-1)=0$ and $A(1,j)=1$. The omitted tail beyond $j=640$ is below $10^{-55}$ in the critical case and $10^{-60}$ in the rising case by the binomial ratio test, using $N$ in place of the square root of the true sum of squares.

One additional critical bound used from $s=101$ on is $v_s\le3.45P^{-0.64s}$. To check it, set $J_s=\sum_i(\sum_y\Pr(Y_s=y,L_s=i)^2)^{1/2}$. Then $v_s\le J_s^2$ and $J_{s+t}\le J_s J_t$. Indeed at fixed counts the lower digits identify the first residue and the possible high laws form mixtures of translated unit images of the second mass. Take the square norm and then use the triangle inequality over the count split. The binary bound above suffices for $s\ge101$. At three the same calculation (12) bounds $J_s$. The script counts.py verifies $J_{27}^2\le 3^{-0.64\cdot27}$ and $J_s^2\le3.45\cdot3^{-0.64s}$ on $27\le s\le53$. Iterate by 27.

Combining (10) with the rotation estimate and Cauchy gives

$$
 B_{r,h}\le T_s^*(1.024^2 v_s D_{r-s})^m
       \le K P^{-2as} D_{r-s}^{m},
 \quad 5\le s\le r,\quad P^{2s}\le l_*h ,
 \tag{13}
$$

where $(K,a)=(10^{18},8/5)$ or $(10^{24},99/50)$. In this part $a$ is a decay exponent. The factor $2a$ is $m\omega-1$.

### 3.2. Two estimates of the mixed square norm

Decompose $Z(F)^k$ in (10) by conductor $P^l$, $0\le l\le u$. At that conductor the test is

$$
 w_{l,F}(x)=\mathbb E_{j\sim\nu_{u-l}}g(v^{x+j}F).
$$

Write $D_u(I)$ for the contribution using only $l\in I$ in the definition of $Z$. Contributions on disjoint ranges add as upper bounds by subadditivity of the $1/m$ power. Suppose on such a range all the tests are bounded by $H(F)$ and $\sum_F |w_{l,F}(x)|^2\le\|g\|_2^2$ for every $x$, the latter being automatic by Jensen. Apply (7) to $w_{l,F}/H(F)^{1-1/m}$, normalizing by $\|g\|_2$ to the required power and setting zero tests on zero denominators. The sum over $F$ of their unnormalized $k$th powers is at most $\|g\|_2^2$. Hölder in $F$ now gives

$$
 D_u(I)\le
  \left[\left(\frac{\sum_F H(F)^2}{\|g\|_2^2}\right)^{m-1}
         \sum_{l\in I} C_l\right]^{1/m}.
 \tag{14}
$$

For $0\le l\le j\le u$ truncate the count argument to $x\le4l+20$. Use one common walk to generate the extra $j-l$ shifts before the last $u-j$ independent shifts. The common shift range starts at zero and ends at most at

$$
 4j+20+\max_{0\le i\le j}(L_i-4i).
$$

The expectation of this last maximum is at most one by summing integer tails and using $\mathbb E 2^{L_1}\le5$ on the starting intervals. For $H^2$ use the expected supremum of the shifted averages of $g^2$, with this common walk. Unimodality of $\nu_{u-j}$ shows that the ratio in (14) is at most $1+(4j+21)\min(1,1.31/\sqrt{u-j})$, with value one for the minimum at zero lag. Indeed for a unimodal probability $\nu$ the sum over all integer sites of the maximum of translates by $0,\ldots,L$ equals $1+L\max_i\nu(i)$.

The omitted tests have total squared norm ratio at most $2\cdot2^{-40}$. At each conductor use the triangle inequality in the transform, contraction of shifts in the square norm and the tail probability $2^{-20}(5/16)^l$. After taking the $1/m$ power there is a factor at most $P^{l/m}$ on the squared tail. Sum the geometric series. To restore this tail multiply (14) by $1.0001$ and add $0.0001$, using the squared triangle inequality with that slack. This estimate with $j=u$ will also suffice for crude bounds.

For large $u$ we need a diffusion-scale envelope. Set $\theta=0.7/\sqrt u$, $\mu=\mathbb E L_1$ and tilt a letter exponentially by $t=\pm\theta$. Thus the likelihood ratio at total $x$ through $l$ is $\exp(tx)/(\mathbb E\exp(tL_1))^l$. The parameter remains Bernoulli or geometric, with derivative $b(1-b)$ or $-(1-b)$ in the tilt. On the wider intervals above the variance is less than one. Thus the equal mixture of the two tilted laws has density at least $\exp(-0.245)\cosh(\theta(x-\mu l))$ relative to the original one, for $l\le u$.

Let $C_l^+$ be the average of the two bounds for these tilted laws. Put $L^*_0=1$ and

$$
 L^*_t=\exp(2\theta^2 t)\min(1,1.31/\sqrt t),\qquad t>0 .
$$

Then

$$
 D_u(I)\le 1.64\left[(1+2/\theta)^{m-1}
           \sum_{l\in I} C_l^+ (L^*_{u-l})^{m-1}\right]^{1/m}.
 \tag{15}
$$

To verify this, express each transform as an average under the two tilts with the reverse mixture density in the test. Jensen costs no factor for this average. After removing $\exp(0.245)$ the new tests are bounded by $\operatorname{sech}(\theta(x-\mu l)) w_{l,F}(x)$. Take

$$
 H(F)^2=\sum_{y\in\mathbb Z}
        \operatorname{sech}^2(\theta(y-\mu u))g(v^y F)^2 .
$$

Summation in $F$ costs at most $1+2/\theta$ times $\|g\|_2^2$ by the integral bound for a unimodal function. Each squared test is at most $L^*_{u-l}H(F)^2$. In fact after Jensen the ratio of the squared hyperbolic secants at $y=x+j$ is at most $\exp(2\theta|j-\mu(u-l)|)$. Multiply by $\nu_{u-l}(j)$ and tilt at the appropriate sign of $2\theta$ at this single atom. The variance and atom bounds give exactly $L^*_{u-l}$. In the proof of (14) use this pointwise comparison for $k-2$ powers and the square norm for the other two. The squared cost $\exp(0.49)$ is below $1.64$, proving (15).

In (15) the conditional expectation in the test, before applying the reverse likelihood factor, is still at the original bias. We use (15) only for $u\ge499700$, at smaller ranks $u\le r<0.001 n$ in the induction. The incoming parameter differs from the center by at most $2/\sqrt n$ or $1/\sqrt n$ with $n>10^{14}$ or $10^{18}$ respectively. The displacement at the single tilt is at most $0.4\theta$ or $0.332\theta$. Thus the shifted parameters lie in the required interval at every $l\le u$, and even double tilts stay in the wider intervals for atom estimates. For later use,

$$
 L^*_t\le5.1/\sqrt u\quad(u/2\le t\le u),\qquad
 \sum_{t=0}^u(L^*_t)^{m-1}\le
 \begin{cases}5&m=6,\\11&m=8.\end{cases}
 \tag{16}
$$

For the sum split off 0 and 1, use the maximum exponential factor through 100, then use $\exp(1)$ before taking the power, comparing the remaining power sum with an integral from 99. The rational upper bounds are in critical.py and rise.py.

## 4. Closing the moment induction

The programs of Section 10 certify the finite inequalities used in this section. We use $L$ for a fixed small rank here, as distinct from the random count $L_i$.

### 4.1. Starting range

At rank $L$ take $Z$ to bound the primitive sum of $M_L^k$, $Z_{64}$ the sum of the $k$th powers after averaging $M_L(v^j f)$ over $j\sim\nu_{64}$, and $V_w$ the analogous sum after averaging over $w$ consecutive shifts. Each is a sum over the unnormalized primitive counting measure. We compute upper bounds by using $b_+,q_+$ of (12) separately on the successes and failures **at each count before taking absolute values**. Conditional on the count this only rescales a complex sum by a positive constant. The smoothed estimates can also use the larger weights in the averaging kernel by positivity. Here are rounded upper bounds for orientation. The primitive, 64-step and moving-window bounds use upper bins in that order. The computations use the exact integer sums.

| $P,k,L$ | $Z$ | $Z_{64}$ | $V_w$ | $w$ |
|---|---:|---:|---:|---:|
| $2,12,20$ | $1.434\cdot10^{-9}$ | $1.054\cdot10^{-12}$ | $4.876\cdot10^{-22}$ | 128 |
| $3,12,15$ | $3.731\cdot10^{-10}$ | $1.082\cdot10^{-13}$ | $6.827\cdot10^{-20}$ | 128 |
| $3,16,17$ | $6.362\cdot10^{-12}$ | $8.329\cdot10^{-17}$ | $4.375\cdot10^{-28}$ | 256 |

The sum of the primitive bounds through $L$, including the constant term one, is less than $3.3$ in each row. The first bound in (9) and convolution give $B_{L,h}\le Z$, or $Z_{64}$ for $h\ge64$. For $h>0$ we can also use

$$
 W_w(h)=V_w(1+1.31w/\sqrt h)^k.
$$

Indeed $\nu_h$ is dominated by the convolution of the uniform window with the pointwise maximum of the corresponding translates of $\nu_h$. This envelope has mass at most $1+1.31w/\sqrt h$. Apply Jensen and permutation.

At $(P,k)=(3,12)$ use instead, for $w=128,h\ge12000$,

$$
                 W_w(h)=V_w\exp((w^2+2)/h).
 \tag{17}
$$

To verify this, take the equal mixture of the two adjacent uniform windows centered as a mixture at zero, on $[-64,63]$ and $[-63,64]$. Its variance is $(w^2+2)/12$. Let $a_j$ be the probability of $j$ extra failures in $h$ gaps, zero for $j<0$. For $j\ge0$ its successive ratio is $R(j)=(1-b)(h+j)/(j+1)$. At $j\ge h/2$ the absolute derivative of $\ln R$ throughout the relevant window is at most $2/h$. Summing log ratios about $j-1/2$ gives

$$
 a_{j+i}\ge a_j\exp(i\ln R(j-1/2)-i^2/h).
$$

Jensen gives the desired pointwise domination by the averaged window after the variance correction. At $0\le j\le h/2$ the sequence is convex throughout the relevant range. For indices $x\le h/8$ use $R(x)>2$ on the nonnegative part. For $h/8\le x\le0.511 h$ use $R(x)>1.08$ and $R(x-1)-R(x)<0.002$, so $R(x)+1/R(x-1)>2$. This proves domination also near the left boundary. Convolve with $M_L$ and apply the triangle inequality to the two equal-length windows, then raise to power 12.

Let $T=10^{14}$ in the critical case and $10^{18}$ in the rising case. For the critical rows write $W=W_{128}$. For the rising row use the minimum of $W_w$ for $w=32,64,128,256$. With $t_0=10^6$ or $10^{10}$, respectively,

$$
 b_0'=64Z+t_0 Z_{64}+T W(t_0)<0.00002\quad\text{or}\quad 0.0001
$$

bounds $\sum_{h=0}^{T}B_{L,h}$. Sum (9) with $r=L$ to get $\sum_{l=0}^T C_l\le 3.3/(1-b_0')<4$. Hence $C_l\le4Z$ for $L<l\le T$. Further, for $t\le l\le T$ the bound $C_l\le E_0(t)$ is valid in the recursion

$$
 E_0(t)=
 \begin{cases}
 4Z& L<t<50000,\\
 4W(0.49t)+b_0'E_0(\lfloor t/2\rfloor)& t\ge50000.
 \end{cases}
$$

Split the conductors in (9) at $l/2$ to see this. We use the recursion starting at $249000$, so the argument of (17) is large enough. The finite checks give

$$
 E_0(249000)<c,\qquad \sum_{L<l\le500000}C_l\le H=4(64Z+500000 Z_{64}),
 \quad c=4\cdot10^{-19}\ \text{or}\ 10^{-22}.
 \tag{18}
$$

The last sum bound follows by summing (9) over these lengths. The power bound in (8) through $T$ is automatic from the stated prefactors.

### 4.2. A fixed but large split

For $T<n\le 2^{1000000}$ use $r=500000$. We claim

$$
 \sum_{0\le h\le 2^{1000000}} B_{r,h}<0.39\quad\text{or}\quad 0.1,
 \tag{19}
$$

respectively. This uses only ranks through $T$. For $499700\le u\le500000$ use (14) up to $j=20$ or 17. Beyond $j$ use (15) with (16) and (18). The resulting upper bound on $D_u$ is the sum of

$$
\begin{aligned}
 &1.0001\,[4(1+101\cdot1.31/\sqrt{499000})^{m-1}]^{1/m}+0.0001,\\
 &1.64\,[2024^{m-1}(H(5.1/\sqrt{499700})^{m-1}+c C_*)]^{1/m}
\end{aligned}
$$

with $C_*=5$ or $11$. In the second term split at $u/2$. The sum is below $4,3.1,10$ in the three table rows. At every $0\le u\le500000$, (14) with the full range gives $D_u\le10^6$ in the critical case, $10^7$ in the rising case, using $4u+21$ for the shift width.

For each $h$ take $s=\min(r,\lfloor\log_P\sqrt{l_*h}\rfloor)$ when $h>0$. Begin with the uniform cap $C_r\le c$ from (18). Use only that cap below the first indicated $s$, including $h=0$. Then use the smaller of $c$ and the first bound in (13) through $s=100$ with the estimates for $v_s$ in Section 3.1. The number of integers at each uncapped index is $(P^2-1)P^{2s}/l_*$ in this range.

| $P,k$ | First $s$ | Bound on $D_{r-s}$ through $s=299$ | Upper on the whole sum |
|---|---:|---:|---:|
| $2,12$ | 21 | 4 | 0.000012 |
| $3,12$ | 16 | 3.1 | 0.348022 |
| $3,16$ | 18 | 10 | 0.018701 |

For $101\le s<300$ use $3.45P^{-0.64s}$ in the critical case and (11) in the rising case. At $s\ge300$ use the crude $D$ bounds and (13). The resulting geometric tails are included in the table. In detail the critical tail from 101 is bounded up to 299 by summing $(3.45\cdot1.024^2\cdot4)^6 P^{-0.84s}$, and thereafter by summing $K10^{36} P^{-1.2s}$. The rising tail bounds are $8K10^8 3^{-1.96s}$ and $8K10^{56}3^{-1.96s}$. At the cap the count is bounded by $P^{2r}$ since $2^{1000000}\le P^{2r}$, and only the binary row can reach it in this range. Rounding the first partial interval costs at most one additional $c$. This proves (19).

Summing (9) over the moderate range bounds the total through it by $3.31/(1-0.39)<6$ in the critical case and $3.3/((1-0.0001)(1-0.1))<4$ in the rising case. For the power estimate, if $h=n-r-l\le n/10$ then $l\ge0.899n$. Use induction on $C_l$ to get at most $1.24$ times the target multiplied by the bound in (19). If $h>n/10$ then $P^{2s}\ge n/12$ or $n/100$, respectively. Thus this part of (9) is bounded by

$$
 8 K\cdot 12^2\cdot10^{36} n^{-a}
 \quad\text{or}\quad 8 K\cdot100^2\cdot10^{56} n^{-a}.
$$

Both are below $0.01 A n^{-d}$. This closes the moderate induction.

### 4.3. Unbounded ranks

For $N=\log_2 n>10^6$ take $r=\lceil N^z\rceil$ with $z=770$ or $200$. Then $r<0.001n$ and $r$ is far above $\log_P\sqrt{l_*n}$. The sum of the earlier power bounds after the moderate cutoff is less than one by integration. Thus the partial sum bound of eight is available at every earlier rank, including every auxiliary tilt in its range.

For $u\ge10^6$ split (15) at $u/2$ again, using $\sum C_l^+\le8$ on the first half and $C_l^+\le4A u^{-d}$ on the second half. In particular

$$
 D_u^m\le 1.64^m(2.86)^{m-1}
 \left[8(5.1)^{m-1}+4AC_* u^{(m-1)/2-d}\right].
$$

For smaller $u$ use (14) with truncation, the sum bound eight and width $4\cdot10^6+21$. Uniformly for $u\le r$ this gives

$$
 D_u^m\le J r^\xi,\qquad
 (J,\xi)=(10^{72},0.915)\quad\text{or}\quad(10^{104},1.6).
$$

For $h>n/10$ use (13) as in the moderate step. The upper bounds are now $8K\cdot12^2\cdot 10^{72}\cdot2 N^{705} n^{-a}$ and $8K\cdot100^2\cdot10^{104}\cdot4 N^{320}n^{-a}$. They are less than $0.01 A n^{-d}$ by substitution at $N=10^6$ and monotonicity of $N^c 2^{-(a-d)N}$ thereafter.

For $h\le n/10$ pay $A r^{-d}$ up to $h<10000$ or $h<1000$, respectively. At higher $h$ use the minimum of this cap and $K J r^\xi(P^2/l_*)^a h^{-a}$ by (13). Integrate the minimum on the positive real axis to bound the remaining sum by

$$
 \frac{P^2}{l_*}\left(1+\frac1{a-1}\right)
 \left[K J A^{a-1} r^{\xi-d(a-1)}\right]^{1/a}.
$$

The exponent inside the bracket is $-0.036$ or $-0.262$. Since $r\ge10^{4620}$ or $10^{1200}$ the sum including the early range is below $0.01$. As $l\ge0.899n$ for these terms the cost is at most $1.24\cdot0.01$ times the target. This proves (8), including the full sum by the same power tail. $\square$

## 5. Sampling from a short source interval

Throughout this section $k$ is an even moment order. We will use $k=12$, or $k=4$ assuming (3). All frequency sums are unnormalized. A polynomial loss has fixed degree for each fixed subdivision.

### 5.1. Width at a cut

Consider a piece of length $l$ and fixed count $j$ with any further restriction on its words. Give them their original independent $p$ probabilities. Choose a cut just before a one, or the terminal cut, maximizing

$$
                   W_*=2^e3^v,
$$

where $e$ is the number of earlier bits and $v$ the count on the right. Break ties by earliest position. Include the empty right part at the terminal cut. Then $W_*\ge\max(2^l,3^j)$ and $0\le C_w\le lW_*$. For $w=uv'$ at the cut,

$$
 C_w=3^v C_u+2^e C_{v'},\qquad C_u\le l2^e,\quad C_{v'}\le l3^v .
 \tag{20}
$$

These assertions follow term by term, since each offset monomial is a third of the width at its corresponding one.

Let $B(x)$ be the sum of the weighted $\mathrm e(C_w x)$ on one such shape. For $k=12$,

$$
                     W_*\int_0^1|B(x)|^k\,dx\le64.
 \tag{21}
$$

The integral counts an integer collision with half of each sign. Reduce it modulo $2^e$ on the left and $3^v$ on the right. In each part the multiplier in (5) is a common unit because the counts and lengths have already been fixed. Drop restrictions in these two congruences by positivity. The left component is bounded by $2^{-e}K_{2,e}^{(12)}(p)$. The right component starts with one unless empty, so it is a restriction of the gap strings through the $v$th one. Its cost is at most $3^{-v}K_{3,v}^{(12)}(p)$. The parts use disjoint letters, proving (21). Any additional word weights of modulus at most one are allowed by taking absolute values after integrating. Under (3) Section 9 proves the analogous bound with a fixed polynomial in $l+1$ in place of 64 at order four.

### 5.2. Sample separation and a product bound

We recall [2, (30)]. For a fixed number of ordered integer intervals $[a_i,b_i]$ in $[0,CN]$ with disjoint interiors and decreasing positive integer precisions $d_i=O(N)$, suppose nonzero integers $K_i$ obey

$$
 3^{b_i}\mid K_i,\quad |K_i|\le3^{a_i}2^{d_i},\quad
 K_i\equiv g\bmod 2^{d_i},\qquad 0<|g|\le2^{d_1}.
$$

Then, uniformly,

$$
             \gamma\sum_i(b_i-a_i)\le\log_2 |g|+o(N).
 \tag{22}
$$

Nonincreasing precisions suffice. The number of intervals is fixed before $N$ tends to infinity.

Take a calendar of $N$ positions for a binary source residue. Free pieces are chronological, with possible exposed strings, and later we allow one gap of vacant positions. The angle for a piece starting at position $s_i$ and ending at cumulative count $b_i$ is

$$
 x_i(f)=[-3^{-b_i} f]_{2^{N-s_i}}/2^{N-s_i}\pmod1.
 \tag{23}
$$

Here $[\,\cdot\,]_M$ means a representative modulo $M$. The same fixed nonnegative shift $O(N)$ may be added to all the counts, as when sampling one progression. Count only actual ones, including exposed ones. The formula for an ordinary calendar follows from (5) by cancellation of later powers of three. Fixed translations affect only a phase.

For a sublist of pieces let its load be the sum of $\gamma j_i$, where $j_i$ are the individual counts. On frequencies $|f|\le2^h$ take $h=O(N)$. Suppose its earliest precision exceeds $h$ by a fixed multiple of $N$, and, after removing pieces of precision $\le w$ for any $0\le w\le h+1$, its remaining load exceeds $h-w$ by a fixed multiple of $N$. The samples on this sublist are separated in at least one coordinate by $1/W_{*,i}$ for each pair of distinct frequencies.

Indeed remove $w=\nu_2(f-f')$ and divide the difference by $2^w$ to give $g$. At the remaining precisions $d_i=N-s_i-w$ take the centered residue of $-3^{-b_i}g$ and multiply by $-3^{b_i}$. The label is nonzero. If separation failed it would meet (22) on $[b_i-j_i,b_i]$ since $W_{*,i}\ge3^{j_i}$. This contradicts the assumed load. More generally one can request the smaller separation $1/W_i$ whenever the moment calculation uses a width $W_i\ge3^{j_i}$.

If the polynomials have degree $\le N W_i$ and $W_i\int |B_i|^{k_i}\le A_i$ for even integers $k_i$ bounded by an absolute constant, the separation implies

$$
 \sum_{|f|\le2^h}\prod_i |B_i(x_i(f))|^{k_i}
               \le (C N)^{\#\{i\}}\prod_i A_i .
 \tag{24}
$$

Apply the one-variable estimate $|G(x)|^2\le 2d^{-1}\int_I|G|^2+2d\int_I|G'|^2$ at a point of an interval of length $d$, obtained by integrating the fundamental theorem of calculus and using Cauchy. Apply in every coordinate to $\prod B_i^{k_i/2}$ on boxes of side lengths $(k_i N W_i)^{-1}$ centered at the samples. The boxes have disjoint interiors. Sum them and bound the integrals of mixed derivatives by Parseval on the full torus, paying at most $(\pi k_i N W_i)^2$ per differentiated coordinate. This gives (24). Any fixed individual translation of each angle is harmless. We may sum over polynomially many shape choices afterwards by the triangle inequality, or expand the products of the absolute-value upper bounds.

### 5.3. Removing a factor at each nonzero frequency

Here is the comparison needed for the critical law. Fix $\alpha<1/k$, and divide the calendar by a fixed number of cuts into independent pieces of length at most $\tau N$ for a small fixed $\tau$. Allow one gap of $o(N)$ and a fixed number of exposed intervals of combined length $\le\eta N$, for small fixed $\eta$. Fix all piece counts and all exposed letters, and require the total count to be at least $pN-o(N)$. On each free piece one may require positivity or a constant lower barrier on $S$ from a specified entering height. Arbitrary restrictions on the boundary data are allowed. Then the sum over $0<|f|\le2^{\alpha N}$ of the absolute values of the products of the piece transforms, summed also over all these lists with the original masses of exposed letters, is $O_B(N^{-B})$ for every fixed $B$. Here $\tau,\eta$ may be chosen using only the slack in $\alpha$ and the fixed order. The number of cuts can depend on the desired accuracy.

First, for each nonzero $f$ in the band some free transform **before the shape split** is smaller than any prescribed inverse power. We adapt the pointwise part of [2, Section 11], where the sum over frequencies was needed on a shorter band. Use $w=\nu_2(f)$, $g=f/2^w$ and exclude the last $w+4$ calendar positions from testing. Divide each remaining piece into disjoint groups of four. A group at $s$ has a switch $1101,1110$; both of these increase the height strictly from its entrance at every positive step, and so preserve the required barrier. This works on a positive word starting at height zero as well. The change in phase is the angle with numerator $3^{-b}g$ at precision $d=N-s-2-w$, with $b$ the count before the group plus three and the fixed shift.

Call a vertex before a group good if the centered residue has modulus greater than $2^{d-16}$, and otherwise small. Let $W$ count good vertices and $J$ be the sum of $\ln(1+l)$ over runs of $l$ consecutive small vertices. By [2, Lemma 9.1, source direction], on independent critical bits

$$
              \mathbb E\exp(cJ-CW)\le C(N+2)^C .
 \tag{25}
$$

Its hypotheses hold piece by piece. The precisions decrease by four, the exponents increase by the group count and $g$ is odd at positive precision. The initial exponents are arbitrary here. Along a small run the integer label $3^b\operatorname{center}(3^{-b}g)$ is constant, by the one-edge calculation in that lemma.

Condition on the switch classes. Every good occurrence of a switch costs a factor at most $\zeta=\cos(\pi/2^{16})$. A good test is determined before the group is drawn. With $V$ the number of good switches, $\mathbb E[e^{aW}\zeta^{2V}]=1$ for $a=-\ln(1-2p^3q(1-\zeta^2))>0$. Thus the unnormalized contribution when $W>C_1\ln N$ is arbitrarily small in inverse powers by Cauchy, for $C_1$ large. When $W\le C_1\ln N$ use (25) to exclude $J>C_2\ln N$ to the same accuracy. The estimates apply before count and barrier conditioning, whose indicators can be dropped in the nonnegative bounds.

If no factor were small, choose a witness of its prescribed count for each free piece with both bounds. Concatenate these witnesses. There are only $O(1)$ runs of length at least $\sqrt N$. The rest, and all good vertices, use $O(\sqrt N\ln N)$ positions up to a fixed factor. The long runs give intervals in (22) from the first to the last exponent of each run. Their combined scaled length is at least

$$
                    N-\gamma(w+\eta N)-o(N).
$$

The first precision is at least $N-w-\eta N-o(N)$ since exposed letters and the omitted short runs account for at most $\eta N+o(N)$ initial positions. The load exceeds $\log_2|g|\le\alpha N-w$ by a linear margin, impossible by (22). If a piece is cut by the erasure its whole prescribed count is retained in selecting a witness, and only its groups before the cutoff are used. This proves the assertion.

Delete one such piece. Assign each other free piece to the least loaded of $k$ lists in chronological order, with load $\gamma j_i$. After every prefix the largest and smallest loads differ by at most $\gamma\tau N$, by induction. Thus each list has load at least

$$
          (1-\gamma(\eta+\tau))N/k-O(\gamma\tau N)-o(N).
$$

Removing the last $w$ positions of precision costs at most $\gamma w/k+O(\gamma\tau N)$ on a list by taking a difference of prefixes. Before the first positive load of a list all lists have load at most $\gamma\tau N$, so the number of remaining positions there is at least $pN-(\eta+(k+1)\tau)N-o(N)$. For $\eta,\tau$ small, these are the two separation hypotheses at $h=\alpha N$. Apply (24) on each list followed by Hölder across the $k$ lists. This costs a polynomial by (21), even under the conditional order-four bound. Restore the small factor and sum over all possible deletions and count lists. Exposed letters have total probability one when summed without constraints. There is no need for a common deleted piece for all frequencies.

### 5.4. Records and intervals

Take a progression of starts $x=z+3^e v$ in an interval $I$ of length at most $X$, with $e=O(N)$ and $X/3^e\ge2^{(1-\alpha')N}$ for fixed $\alpha'<\alpha$. On one period the position of $v$ is given by (5) after subtracting $z$ and multiplying by $3^{-e}$. A record as above can keep the exposed letters and any specified boundary counts. For the positive event, or any fixed lower floor $S\ge-C$, its counting measure differs from $|I|3^{-e}$ times its fair record law in summed absolute mass by

$$
                      O_B(X3^{-e}\rho^N N^{-B}).
 \tag{26}
$$

Indeed the change of law from $p$ to fair is $\rho^N(q/p)^{S_N}$ and is constant on the lists, bounded by $O_C(\rho^N)$. To bracket an arc of scale $u=\min(1,X3^{-e}2^{-N})$, use the probability kernel proportional to $|\sum_{j=0}^{H-1}\mathrm e(jx)|^{2N}$ with $H=\lceil u^{-1}N^{B+5}\rceil$. Its degree fits the band for large $N$. Its mass outside radius $uN^{-B-1}$ is $\exp(-\Omega(N\ln N))$ or smaller by the geometric sum and normalization on $|x|\le1/(NH)$. Enlarge and shrink the arc by this radius and add or subtract the tail after convolution. The constant coefficient differs from arc length by $O(uN^{-B-1})$ and all coefficients are $O(u)$. Round at half-integer edges, cost at most $O(2^{-N})$ in fractional length. Full periods are counted exactly.

The same brackets apply to a multiset of source residues given by (23), even without injectivity. More precisely for $N-R$ live letters on an $N$-place calendar, each tuple determines one residue. Sum its number of lifts in $I$ over the tuples. The main term is $|I|2^{-R}$ times the fair probability for the live letters, with no progression in this application. If the likelihood ratio is bounded by $L$ and fixed by the lists, the error is $O_B(X2^{-R}L N^{-B})$ by the identical proof. The total scaled count and small-gap hypotheses in Section 5.3 are still required.

We need one more positive-path record. Put $U=\lfloor N^{1/8}\rfloor$. Keep all dates with $S_i\le U$, their counts, their preceding $U$ bits where available, and the first $U$ bits. Estimate (26) still holds. To see this, subdivide into $K$ nearly equal consecutive blocks. Call a block marked when a positive date in it has $S_i\le U$. If at least $3m_0+2$ blocks are marked, select $m_0$ of them separated by a whole following block, avoiding the final block. Under the critical law the event of positivity and these marks costs

$$
                O_K((1+U)/\sqrt N)^{m_0}
$$

with the constant allowed per factor. Stop at the first low date in each selected block. Survival through the next block has this upper bound by [2, Lemma 3 and its proof], uniformly in the past. The tested time ranges end before the next selected block. Choose $m_0$ sufficiently large for the desired power and $K$ so large that exposing $10m_0+20$ blocks fits the allowed fraction $\eta$. The same bad set is negligible on actual starts by (26) with just the selected blocks exposed and the barrier imposed.

On the other masks one needs a precise specification of which blocks are marked. For each proposed mask of size below $3m_0+2$ expose its blocks and their predecessors. Keep their entrance counts and the initial window. Require the proposed marks, and use inclusion-exclusion for all missing marks with total number of marks in a term below $3m_0+2$. On any word with fewer than that many marks this is exact. On the other words the total error has bounded multiplicity depending only on $K$ and has just been paid on both sides. Each term uses (26) with the extra blocks exposed. This establishes the record claim independently of the desired values of the letters at the low dates.

## 6. Decoding the last bit at zero drift

Read independent critical bits from the outside of the affine series inward, so the first bit here is the final chronological bit. Let $Z$ be the infinite trit series of Section 2. Let $a_{b,j}(z)$ denote the joint probability of this first bit $b$ and $Z=z\bmod3^j$. Define $D_j^*=\sum_z\sqrt{a_{0,j}(z)a_{1,j}(z)}$. This section proves Theorem D. The cost of guessing the wrong bit by the more likely class is at most $D_j^*$.

### 6.1. Agreement runs

Set $N=j$. Remove the differing outer bits and multiply the two series by two. For each common cell of $X,3Y+1\bmod 3^N$, with $X,Y$ each having the law of $Z$, take the product of the two conditional laws of the generating strings, weighted by the geometric mean of the two cell masses. The resulting measure $\Lambda$ has mass $D_N^*/\sqrt{pq}$ and

$$
 \Lambda(E\times F)\le\sqrt{\mathbb P_p(E)\mathbb P_p(F)}
 \tag{27}
$$

by Cauchy as in [2, (9)]. Write $Q_i,P_i$ for the two cumulative counts. For an outside-first string let $C_i=\sum_{t=1}^i u_t3^{Q_{t-1}}2^{i-t}$, the offset of the reversed word. Use a prime for the second string. Put

$$
 r_i=Q_i-1-P_i,\quad e_i=\min(Q_i,1+P_i),\quad
 Z_i=C_i-3C'_i-2^i,\quad \zeta_i=Z_i/3^{e_i}.
$$

Then $\zeta_i$ is integral through $N$. For the next bits $u,v$, the update is

$$
 r'=r+u-v,\qquad 3^{e'-e}\zeta'=2\zeta+3^{r_+}u-3^{(-r)_+}v .
 \tag{28}
$$

The state $(0,0)$ is inaccessible from $(-1,-1)$ because its only possible predecessor is itself. Given the new state and the bits one can recover the old state. The parity of $\zeta'$ determines mismatch. Thus at a fixed terminal state the sum of the geometric means of the bit probabilities over incoming paths of fixed length with at least $m$ mismatches is at most $(2\sqrt{pq})^m$: the backward row sums are at most one on agreements and $2\sqrt{pq}<1$ on differences.

Fix $0<\alpha<1/3$, $a=(1+\alpha)/2$, $b=(1-\alpha)/2$ and small $\eta>0$ with $10\eta<\min(\alpha,b-\alpha)$. Outside $\Lambda$ mass $O(\exp(-cN^\alpha))$ the following hold.

* Every interval count differs from $p$ times its length by at most $N^a$ in both strings, by Hoeffding and (27). Hence $\ln(2+|\zeta_i|)=O(N^a)$ by the offset formula. There are $O(N^a)$ mismatches by summing the backward bound over the possible terminal states.
* The number of positions outside agreement runs with $r=0$ is $O(N^a\ln N)$. Indeed temporarily prescribe all mismatch locations and orientations at cost $\exp(O(N^a\ln N))$. At nonzero $r$ at least one of $01,11$ is forbidden on a two-step agreement. For the required divisibilities would include $4\zeta+c\equiv0$ or $2\zeta+c\equiv0$ modulo three respectively, where $c=3^{r_+}-3^{(-r)_+}$ is a unit. The necessary conditions cannot both hold. Use disjoint trials under the first marginal with the current carry determined by the past and the prescription. Apply (27) and sum the prescriptions, taking the absolute constant sufficiently large. We do not retain these prescriptions in the subsequent counting.
* Every interval of length at least $N^{b-2\eta}$ has at least half as many ones as letters in both strings by Hoeffding. A run at $r=0$ thus has length $O(N^a)$, because its entering nonzero carry must be divisible by three to the power of the run count.
* For every family of $L\ge1$ disjoint intervals of lengths $g_i>0$, writing $d_i$ for the largest absolute count deviation from $p$ times length on any suffix of interval $i$ on either side, we have

$$
                    \sum_i d_i^2/g_i\le20(N^\alpha+L\ln N).
 \tag{29}
$$

Indeed on a single string the exponential moment of each squared maximum divided by length, with exponent one, is at most $1+2g_i$ by integrating the Hoeffding bound after taking a union over suffixes. Multiply on disjoint intervals, sum over the at most $(N+1)^{2L}$ choices and $L$, and use (27) separately.

### 6.2. A fixed odd difference saves a power

Fix both pasts at a date $s$. Consider pairs of length-$g$ continuations ending at relative count zero and a prescribed integer $Z_{s+g}$, with $D=Z_{s+g}-2^g Z_s$ odd. Their geometric-mean weight has sum at most

$$
                        C(1+g)^{-0.012}.
 \tag{30}
$$

In fact at the terminal count $B=Q_{s+g}=1+P_{s+g}$ each word determines the other. The two local counts are fixed by $B$ and the difference equation is

$$
             3^{Q_s} C(w)-3^{1+P_s}C(w')=D.
$$

Here offsets are for outside-first words as in this section. Fixed-count injectivity follows by reversal from (5), and either word determines $B$. Take $l=\lfloor(\log_2 g)/2\rfloor$ for $g\ge64$ and fix final strings $u,v$ of length $l$, with counts $i,j$. Reduction modulo $2^l$ gives

$$
              3^{-B}D\equiv 3^{-i}C(u)-3^{-j}C(v)\pmod{2^l}.
$$

Since $D$ is odd the possible $B$ lie in one class modulo $2^{l-2}$. By injection and Cauchy the remaining two prefixes together cost at most the geometric mean of the probabilities of their corresponding binomial classes. Each is $O(2^{-l}+g^{-1/2})$ by the finite Fourier formula and the Gaussian bound for the characteristic function in Section 3.1. The sum of suffix weights costs $(\sqrt p+\sqrt q)^{2l}$. Now $(1-\log_2(1+2\sqrt{pq}))/2>0.012$. At smaller lengths use injection alone. For a rational check of the decimal, $pq<0.631\cdot0.370$ and $(1+2\sqrt{0.631\cdot0.370})^{125}<2^{122}$, the last inequality following by squaring with positive terms or using $\sqrt{0.631\cdot0.370}<0.4832$.

### 6.3. The dates need only coarse bins

Some dyadic $h\ge N^{b-2\eta}$ has $K$ maximal agreement runs at $r=0$ with lengths in $[h,2h)$ and

$$
             Kh\gg N/\ln N,\qquad K\gg N^b/\ln N .
 \tag{31}
$$

Indeed shorter runs below $2N^{b-2\eta}$ use $o(N)$ letters by the mismatch bound, and every length is $O(N^a)$. Denote the selected starts by $t_1<\cdots<t_K$, where $t_i$ is the number of letters **before** a run. Each is positive and $Z_{t_i}$ is odd since the preceding position was a mismatch. With $t_0=0$ take gaps $(t_{i-1},t_i]$, $g_i=t_i-t_{i-1}$. Record $h,K$ and the bins of width $\lfloor h/10\rfloor$ containing the start dates. There are at most $\binom{\lceil12N/h\rceil}K$ choices of bins, costing $\exp(O(K\ln\ln N))$ by (31).

Call a gap good if $d_i\le h/100$ in (29). Mark the bad ones and specify their exact dates. Their number $L$ satisfies

$$
 (Lh/100)^2\le20N(N^\alpha+L\ln N),\qquad
 \frac LK\ll N^{-b}\ln N+\frac{(\ln N)^2}h
 \tag{32}
$$

by Cauchy and (31). Thus the additional cost is at most $2^K N^L$.

For a good gap the two entering histories and the bin specify both the date and the odd terminal integer if a completion exists. To see this, put $s=t_{i-1}$, $g=g_i$, $E=Q_s$ and $B=Q_{s+g}=1+P_{s+g}$. We have

$$
 \begin{aligned}
 |B-E-pg|&\le h/100,\\
 |Z_{s+g}-2^g Z_s|&\le2g\,3^{B+h/100},\\
 3^{B+\lfloor h/2\rfloor}&\mid Z_{s+g}.
 \end{aligned}
 \tag{33}
$$

The second line follows by scaling each monomial by the final power, using the suffix deviations. The third follows from the next $h$ agreements, which only double the numerator and increase the common denominator by a factor at least $3^{\lfloor h/2\rfloor}$. For two candidates $g'\le g$ in one bin, subtract $2^{g-g'}Z_{s+g'}$ from $Z_{s+g}$, allowing different extensions. The difference has magnitude at most $4N3^{E+pg+2h/100}$ but is divisible by $3^{\lfloor E+pg'-h/100+h/2\rfloor-1}$. It vanishes since $g-g'\le h/10$. Oddness forces equality of dates and integers. The subsequent agreements have been used only as a feasibility test. Thus each good gap except possibly the first costs $O(h^{-0.012})$ by (30), and the first costs at most one.

### 6.4. Bad gaps by local decisions

It is important to avoid enumerating the possible carries on a bad gap. Put $l=\lceil N^\eta\rceil$, $M=4l$. At each of the first $N$ positions on each infinite string flag either fewer than $l$ ones in the next $M$ bits, starting at this position, or an erroneous most-likely-bit decision at precision $l$ from that series. In the latter test the bits determine the necessary trits when the count is sufficient. This is a local event with probability at most $O(e^{-c l})+D_l^*\le N^{-5}$ for large $N$, using **only** the inverse-power estimate of [2, Lemma 4] at this smaller scale.

If there are more than $M\lceil N^\alpha\rceil$ flags, greedily choose $\lceil N^\alpha\rceil$ disjoint windows. Their locations and independence cost at most $N^{-4\lceil N^\alpha\rceil}$ before (27). We may prescribe all remaining flags and their bits on each side for $\exp(O(N^{\alpha+\eta}\ln N))=\exp(o(K))$ choices. This uses no conditional independence given the flag list.

On a bad gap with given pasts and date, one word fixes $B$ and thus the opposite numerator modulo $3^{B-1}$ on the second side, or modulo $3^B$ on the first side, by terminal integrality. Dividing by $2^{s+g}$ gives that many trits of the corresponding original series. Remove the known preceding bits: for example $3^{P_j}Y_j=2^jY-C'_j$ at a decoded date $j$ on the second side. At a flagged position use the recorded bit. Otherwise, through all but the last $M$ positions of the gap, the next $M$ positions lie inside the gap and contain at least $l$ ones. The remaining trits therefore suffice for the decision in every admissible completion. At most $2^M$ words are left, in either direction. By Cauchy on the bipartite graph of possible pairs the sum of geometric-mean probabilities is at most $2^M$. This bound uses maximum degree on both sides and also handles gaps shorter than $M$.

Finally bound the mass of each pair of prefixes up to the last selected date by (27). For fixed records sum the weights of the gaps successively, using the supremum over compatible continuations after each gap. All the bounds above are uniform in the entering histories. By (32) we have $LM=o(K)$ and $L\ln N=o(K)$. The result is at most

$$
 {\rm poly}(N)\exp(O(K\ln\ln N)+o(K))\,
       (C h^{-0.012})^{K-L-1}\le\exp(-cK\ln N).
$$

By (31), $K\ln N\gg N^b$ with $b>\alpha$. Restoring the preliminary exceptions gives (4). $\square$

## 7. The visitor can take arbitrarily long

### 7.1. A quantitative local test in the model

We use the model of [2, Section 2]. With the fair word draw an independent Haar input in $\mathbb Z_3$ and iterate the affine formulas along the word. A competitor $v$ of length $d$ and count $j$ at target $y$ is legal if $2^d y\equiv C_v\bmod 3^j$. Write $G_v=3^j/2^d$ and $c_v=C_v/3^j$. Prefer larger gain $G_v$, then larger constant term $G_v c_v$. Include the empty word. The probability of no preferred competitor through $n$ equals $d_n$ by [2, (3)]. A better word continues as a better word at subsequent sites, and the last bits at a first competition differ whenever both words are nonempty.

On a positive marked path consider only nonempty competitors of at least the marked gain, with opposite last bits at positive dates. At a date $i>0$ with $1\le j\le Q_i$ take the shortest marked suffix with $j$ ones, of length $l$ and entrance height $H_0$. In the other case retain the excess $k=j-Q_i>0$. This notation includes $k=j$ at $i=0$. For $0<\alpha<1/3$ the fair-model probability of positivity through $n$ and any of the following events is

$$
                   O\big(F(n)\exp(-c R^\alpha)\big),\qquad R\ge1.
 \tag{34}
$$

The events are a competitor of the first kind with $l\ge R$, or one of the second kind with $i\ge R$ or $k\ge R$. In particular this gives a stretched exponential bound on missed long incoming clocks at a first contact on the positive event.

Here is the proof with the endpoint normalization. Put $a_*=-\log_2 q>1$ and $C_*=2^{H_2(p)/p}<3$. The $p$ probability of a word is $G^{a_*} C_*^{-j}$. For the first kind, with ending height $x>0$, [2, (14)] gives

$$
 x\le j,\qquad d\le l-\gamma H_0,\qquad
 c_{\rm suffix}\le(l/3)3^{H_0}.
$$

Indeed the first two follow from the gains and the last by summing over the ones using positivity of their preceding heights. In a fixed trit class, at fixed $l,j,H_0$ and last bit, injectivity of the integer offset leaves at most $1+(l/3)3^{H_0}$ marked suffixes. One competitor has critical weight at least $3^{a_* H_0}$ times a single marked weight. Each of the two weights is drawn from the cell mass for its final bit in the reversed series. Thus the marked probability in this class is bounded by the minimum of its own cell mass and $1+l$ times the opposite mass. Sum the geometric means and use (4) for $j\ge l/2$, and the binomial tail otherwise. The critical cost is $O(\exp(-c l^\alpha))$ uniformly in the entrance height.

For the second kind at $i>0$, conditional on the marked word, legality of a given rival costs $3^{-k}$ if compatible in the first $Q_i$ trits. Its critical word probability is at least $C_*^{-k}$ times the marked probability. The number of possible lengths is $O(1+i+k)$ since $d\le i+\gamma k$. At each length all such rival probabilities sum to at most the opposite cell mass at rank $Q_i$. At most $1+i/3$ positive marked words occur at fixed count and cell. As before take a geometric mean with the original marked mass, retaining the factor $(C_*/3)^{k/2}$. The bound at fixed $i,k$ is a polynomial in $1+i+k$ times $\exp(-c i^\alpha)(C_*/3)^{k/2}$. At date zero the expected number of legal words of gain at least one of length $d$ is at most $\rho^d$ by [2, Section 2.2], independently of marked positivity.

To remove the time factor, change the entire word to the critical law, retaining $\rho^n(q/p)^{S_n}$. The killed kernel bound [2, (5)] gives $O((1+H_0)(1+i-l)^{-3/2})$ for each possible entrance and $O((1+x)(1+n-i)^{-3/2})$ for the weighted continuation after summing its positive terminal heights. The bounds include length zero. We have $H_0,x=O(1+l)$ in the first case, with $O(1+l)$ possible entrances. The sum over $i$ of the two time factors is $O((1+n-l)^{-3/2})$ by splitting at the midpoint. In the second case use only the continuation with $x\le i$ and $1+n\le(1+i)(1+n-i)$. All polynomial factors in $l$ or $i+k$ are absorbed on summation with a smaller $c$, proving (34).

### 7.2. The short test on integers

Use $U=\lfloor n^{1/8}\rfloor$, $E=\lceil n^{1/3}\rceil$ and $M=n+\lfloor E/4\rfloor$. Require positivity to $n$. Exclude preferred competitors of the first kind with $l\le U$, and of the second kind with $i\le U,k\le E$. Keep the opposite last bit condition at positive times. By (34) the test has model probability $d_n+O_B(F(n)n^{-B})$. In the first case $S_i\le j\le U$, and the suffix supplies the required trits. A tie of gains requires $j=Q_i$ and $d=i$, so the shortest suffix includes the initial one and all bits are available. In the second case the first $E$ input trits and initial bits suffice. All tested lengths are $\le U+\gamma E<n$ for large $n$. Thus the positive record at the end of Section 5 decides the test. Apply (26) and sum over $3^E$ classes. There is ample room since $n\le\lambda\log_2 X$ with $\lambda<k_0/(k_0-1)$ for the moment order $k_0=12$ or conditionally $4$. We can choose $1-1/\lambda<\alpha'<\alpha<1/k_0$, with $\alpha'>0$, and retain the same margin after $O(n^{1/3})$ additional bits or trits.

We recall why this has the correct orientation on integers. Up to length $O(n)$ unequal gains differ relatively by at least $2^{-o(n)}$ by [2, after (30)]. At floor $S\ge-3$ we have $0\le c_w\le9|w|$. Thus comparing the two affine functions at an input at least $X/2$ compares unequal gains in their correct order. Equal gains use the exact constant term. A preferred inverse word without a floor may first have its prefix through its lowest height removed. The remainder has positive nonempty heights, remains legal and has strictly improved gain if a deletion was made. Every integral inverse step at a positive target gives a positive integer. Hence an exclusion certifies a cheaper integer visit within the square clock. Positivity through $n$ agrees with $D>n$ by comparing the first negative height with the empty word, as in [2, Section 12.4]. These arguments need only $X\ge2^{c n}$ for fixed $c>0$. In particular (26) already proves the $D$ assertion.

### 7.3. Long visitors and last-bit errors

Suppose the test missed a first contact at $i\le n$ on a surviving marked trajectory from $x$. Choose on a cheaper visiting trajectory its last site $z<x$ before contact. Write $d,j$ for the duration and count from $z$ to contact, and $L=d+n-i$. Then $z\in[X/2,2X)$ since the first step must rise to at least $x$. The rest through the terminal marked site stays at least $x$. The final bits differ for $i>0$. A fixed first-contact target accounts for at most two starts by [6, Lemma 3.1]. Indeed, apart from the target itself the only candidates are the least ancestors of its at most two parents, and the least member of this list including the target cannot have its first cheaper meeting there.

If $L\ge M$, the number of possible $z$ is $O(XF(M))$ by (26) at floor $-3$ and [2, (5)]. The actual trajectory through $M$ has this floor since the product of the factors $1+1/(3y)$ at odd departures $y\ge X/2$ is at most $\exp(2M/(3X))$. The same bound discards marked starts staying $\ge X$ through $M$. For each remaining $z$ take its earliest charged arrival over the selected targets. This target falls below $X$ within the next $M$ steps along the common trajectory. No later charged arrival from that $z$ can be beyond this fall, by the last-exit choice. Hence there are at most $M+1$ sites per $z$ and the total cost is

$$
                 O((M+1)XF(M))=O_B(XF(n)n^{-B}).
 \tag{35}
$$

This estimate has no upper limit on $d$.

When $L<M$ both paths have bounded floors, and comparing at the original input shows that the visiting word is preferred. Equality at the contact gives

$$
 3^{Q_i}2^{-i}(x+c_{\rm marked})=3^j2^{-d}(z+c_{\rm visitor}),
 \qquad d-i=\gamma(j-Q_i)+O(1).
 \tag{36}
$$

Thus $j-Q_i\le E$ for large $n$, and the missed contact is either excess with $i>U$, or of the first kind with $l>U$. Grade zero is impossible for a nonempty word rising to the target.

Declare an error at a date with at least $h_0=\lfloor U/5\rfloor$ prior letters if these letters have fewer than $j_0=\lfloor U/20\rfloor$ ones or the most likely last bit at $j_0$ trits under the reversed critical law is wrong. On sufficient count those letters fix the cell. The error on an independent critical block has probability $O_B(n^{-B})$ by (4) and Hoeffding. Opposite last bits at the same target force an error on at least one side when both legs are long enough.

Discard marked words with any such error, any interval of length $l>U$ with fewer than half ones, or any partial height above $n^{2/3}$. These tests cost $O_B(XF(n)n^{-B})$ by (26), using a single exposed window or at most two count cuts in each application and increasing the error power for the unions. For excess, $d\ge i-O(1)$ and $L\ge n-O(1)$. Thus the remaining error must be on the visitor at date $d$. Use (26) at length $L$ with floor $-3$ and the error block exposed. The likelihood ratio is $O(\rho^L)$ and a fixed $z,i,d$ accounts for at most two starts. This costs the required amount after summing polynomially many choices.

### 7.4. Putting the visiting word in the same period

For $j\le Q_i$ write $t=i-l$, let $w$ be the first $t$ letters, $Q=j(w)$ and $H_0=Q-pt$. The marked suffix $u$ of length $l$ and the visiting word $v$ of length $d$ have the same count $j$. Put $R=l-d$. At the common endpoint,

$$
 T^t x+c_u=2^R(z+c_v)=3^{H_0}(x+c_{wu}),\qquad
 T^t x=2^R z+K,\qquad K=2^R c_v-c_u\in\mathbb Z.
 \tag{37}
$$

By preference and (36), $\gamma H_0\le R\le\gamma H_0+O(1)$. In particular $R=O(n^{2/3})$, and $|K|\ll n2^R$ by the offset bounds, including $c_u\le(l/3)3^{H_0}$. Both legs are long enough since $d\ge j\ge l/2$. A visitor error is necessary.

Let $v'$ be the entire visitor word of length $L=n-t-R$ through the terminal marked site. At fixed $i,t,Q,R,K$ the congruence

$$
          x\equiv 3^{-Q}(2^{t+R}U_{v'}+2^t K-C_w)\pmod {2^n}
 \tag{38}
$$

is necessary. It follows by substitution in (37). The first $t$ letters and the $L$ visitor letters are the live pieces of Section 5, with an empty gap of $R$ positions between them. A piece of $v'$ starts at its usual position plus $t+R$ and has the additional count $Q$ in (23). No multiplicity assumption on this coding is required.

Keep the two counts, the visitor error and the endpoint condition $S_L(v')\ge-3$. The total scaled count is at least $t+\gamma H_0+L-3\gamma=n-O(1)$. The fair likelihood ratio for the live letters is at most $\rho^{n-R}(q/p)^{H_0-3}$. Apply the multiset estimate of Section 5.4 at precision $n$, using that the unconditioned error probability on the exposed visitor block is smaller than every inverse power. The resulting cost for fixed parameters is

$$
          O_B\big(X2^{-R}\rho^{n-R}(q/p)^{H_0}n^{-B}\big).
$$

The factor $2^{-R}$ pays for the $O(n2^R)$ shifts. Moreover $\rho^{-R}(q/p)^{H_0}\ll(2q)^{\gamma H_0}\le1$. All remaining choices are polynomial. This proves that every missed contact is negligible. Together with $H\le H_\square\le D$ and the certified short detections this proves Theorem A, including its conditional extension under (3). For bounded $n$ enlarge constants. $\square$

**Corollary.** The full survivor neighborhood law of [5, Theorem 4], including polynomial radius moments and the separation conclusion [5, (23)], holds throughout the range of Theorem A. Indeed the only interval input in that proof is the positive comparison with an initial $\lfloor n^\epsilon\rfloor$ bits visible, for sufficiently small fixed $\epsilon>0$. This is (26) with that window exposed. The remainder of the argument bounds erroneous unaligned pairs on the visible window and compares the killed walk kernels, with unchanged errors. Under (3) this extension likewise holds below $4/3$.

## 8. A relative count at the exact four-thirds date

We now prove Theorem B. The first estimate places the right number of specially tilted prefixes in the interval. A different frequency estimate shows that almost none of those prefixes subsequently descend by the deadline. Only the first estimate must have arbitrarily small relative error for the full selected population. In the second we can spend a small exponential loss on the transform because a bad continuation is itself exponentially rare.

### 8.1. The two counts

Use the following constants and integer dates:

$$
\begin{aligned}
 &m=\lfloor\log_2 X\rfloor,\quad N=4\lceil(\log_2 X)/3\rceil,\quad k=N-m,\\
 &e=0.0746,\quad x_0=0.2000,\quad y=1+e-x_0=0.8746,\quad
   a=0.1494,\quad b=0.6706,\\
 &E=\lfloor em\rfloor,\quad L=m+E,\quad P=\lfloor x_0m\rfloor,\quad
 Y=L-P,\quad t=N-L,\quad A=\lfloor am\rfloor.
\end{aligned}
$$

Here $P$ denotes a duration.

![Two tilted sections followed by the continuation. The main and auxiliary parts split the critical section.](supplement/calendar.png)

**Figure 1.** The two count dates are $Y$ and $L$. The later split for the frequency estimate is at $L-A$. The rightmost interval is tested by a count of bad fair words and a separate estimate for how the source chooses among them.

On any interval $I$ of $X$ consecutive positive integers prescribe

$$
        \mathcal G=\{Q_Y=j,\ Q_L-Q_Y=h\},\qquad
        |j-bY|+|h-pP|\le C\sqrt{m\ln m}.
$$

Optionally require any one residue class modulo $3^r$ with $\gamma r\le0.00002m$. Write $I_r$ for those members of $I$ and set

$$
        M=\frac X{3^r}2^{-L}\binom Yj\binom Ph.
$$

Let $\Pi(Y,j)$ be the fraction of positive words among all length-$Y$ words of count $j$. Then for any fixed $C,B$ we have uniformly

$$
 \begin{aligned}
 \#\{v\in I_r:\mathcal G\}&=M[1+O_{C,B}(m^{-B})],\\
 \#\{v\in I_r:\mathcal G,\ D(v)>N\}
              &=M[\Pi(Y,j)+O_{C,B}(m^{-B})].
 \end{aligned}
 \tag{39}
$$

The fraction $\Pi(Y,j)$ tends to the probability of permanent positivity for independent $b$ bits, which is strictly positive. For example use the law at $j/Y$, condition on the total, and compare every initial event up to $Y/2$ at bounded cost by the binomial atom bounds. Beyond $Y/2$ the conditioning costs $O(\sqrt Y)$. Hoeffding and positive drift make a crossing after any fixed large initial time unlikely, uniformly. The fixed initial word law converges by the ratios of falling factorials. Prescribing enough initial ones gives positive probability of never crossing by the same exponential bounds.

### 8.2. The first interval estimate

Give the first $Y$ letters weight law $b$, and the next $P$ letters law $p$. Every word in $\mathcal G$ has the same weight $W=b^j(1-b)^{Y-j}p^h q^{P-h}$. The product probability $\mu(\mathcal G)$ is bounded below by a fixed inverse power of $m$ by Stirling. We first compare on the $L$-period with log frequency width

$$
                 H=E+\gamma r+0.00001m .
$$

Cut also at $L-A$, at any one additional count date and into pieces of length $\le\tau m$, with $\tau=10^{-9}$. The number of pieces is fixed. On the $b$ part allow arbitrary restrictions on each piece given their boundary counts, including the positive test from zero through $Y$. On the $p$ part impose only the specified counts.

At order 16 a $b$ piece has the same price 64 in (21). Indeed at its maximum cut $j_{\rm left}\le p\,l_{\rm left}$. On this left class every $b$ weight is at most its $p$ weight, since the likelihood ratio increases with the count and at the mean of $p$ is at most one. Use this comparison in the positive collision. The left modular sixteenth moment at $p$ is bounded by the twelfth since character means have modulus at most one. The right uses the second row of (8). The $p$ pieces still use order 12.

Before splitting shapes, the deletion proof of Section 5.3 can be run entirely on the last $P$ letters. Their total scaled count after erasing valuation $w$ is at least $x_0m-\gamma w-o(m)$ and the first available precision is $P-w-o(m)$. The strict margin is $x_0-\gamma(e+0.00002+0.00001)>0.081$. Thus a $p$ piece can be deleted at any fixed inverse-power gain.

Use 48 lists. Assign each remaining $b$ piece to three distinct least-loaded lists and each remaining $p$ piece to four, adding its scaled count to each selected list. At every prefix the loads differ by at most $\gamma\tau m$. If the new maximum comes from a changed list and the minimum from an unchanged one, use the ordering before the step. The other cases preserve the old spread or decrease it. Hence the load per list divided by $m$, before the $O(\tau)$ and $o(1)$ errors, is

$$
                \gamma by/16+x_0/12> H/m+0.000136
$$

for large $m$. A suffix of $w$ positions costs at most $\gamma w/12+2\gamma\tau m$ per list by differencing loads. Before the first positive load, all lists have load at most $\gamma\tau m$, so at most $17\tau m$ ones have passed including the deletion. The remaining $j+h-17\tau m$ letters or more exceed $0.7m$ for large $m$. No lower bound on the count of every small piece is needed.

Apply (24) to each list with its separate powers. Hölder over 48 lists recovers the first powers of all factors since $3\cdot16=4\cdot12=48$. The small factor then gives arbitrary inverse powers after the polynomially many sums. The arc brackets of Section 5.4 yield the product probability times $X3^{-r}2^{-L}$ up to an error $O_D(2^{-E-\gamma r}m^{-D})$ in tilted mass for any $D$. Divide by $W$, choosing $D$ to cover the cost from $\mu(\mathcal G)$. This proves the population formula in (39), also with the initial positivity test and any one extra count.

Consequently we may discard words having any prefix deviation larger than $2m^{2/3}$ from the appropriate piecewise-linear mean, at cost $O_B(Mm^{-B})$. Use the extra count at that date, Hoeffding under the product law and then a union bound. This justifies local count control on **actual** inputs. On the rest positivity on the $p$ stretch follows from the linear surplus $(b-p)ym+o(m)$ already present at $Y$.

### 8.3. Cheaper bounds with an exponential allowance

We need two direct primitive tests. If $A_D$ is the primitive sum of the $k$th powers of the ordinary Fourier moduli at rank $D$, then for $s\ge0$,

$$
 A_{s+D}\le K_{P,s}^{(k)} A_D,\qquad
 K_{P,s}^{(k)}\le C_D (1+A_D)^s .
 \tag{40}
$$

For the first inequality sum over lifts as in (9) with test one. In a fixed prefix collision use Hölder over the primitive suffix frequency to bound the product of $k$ moduli at possibly different rotations by $A_D$ after summation. Sum the prefix collisions by orthogonality. The second inequality follows by adding conductors successively and using monotonicity. See also [3, Lemma 4.1].

At binary bias $0.630930$ and $(D,k)=(24,4)$, the integer computation gives $A_D<0.000002918546$. At trit bias $b$ and $(D,k)=(22,6)$ it gives $A_D<0.000020037800$. We explain the precision in Section 10.

On a piece of length $l$ and count $J$ use the local deviation bound $4m^{2/3}$, a necessary condition by the preceding discard. A $p$ piece now has degree at most $2^{l+o(m)}$. Indeed every terminal suffix has scaled count minus length $O(m^{2/3})$. Take width at least $\max(2^l,3^J)$ large enough to cover the degree. Reduce the fourth integral just modulo $2^l$ using the common count. Replacing weights at count $pl+o(m)$ costs $2^{l D_2(p\Vert0.630930)+o(m)}$ per copy, with $D_2$ relative entropy in bits. Thus the price, meaning width times the circle integral, is at most $2^{\delta_4 l+o(m)}$ with $\delta_4=0.0000043$ by (40).

For a $b$ piece, (20) or its normalized prefix expansion gives degree $\le 3^J 2^{o(m)}$, since every prefix has deficit at most $O(m^{2/3})$ relative to slope $p$. Split off any leading zeros, keeping their weight. They multiply the remaining integer offset by a common unit at three. Reduce the sixth integral just modulo $3^J$ using the gap law for the rest, and sum the polynomially many options for the initial zeros. The empty case costs at most a subexponential factor. The price at width $\ge3^J$ is at most $2^{\delta_6\gamma J+o(m)}$, $\delta_6=0.0000186$. These two estimates use opposite moduli. This avoids paying for both projections on the critical stretch after its deviations have been bounded.

### 8.4. A suffix selected by the actual high bits

Let $\mathcal B$ be the set of length-$t$ suffix words somewhere deviating by at least $0.00081m$ in absolute value from half the elapsed suffix length. The fair word count satisfies

$$
 |\mathcal B|\le2^t\,2t\exp\big(-2(0.00081m)^2/t\big).
$$

We must pay for the actual choice of suffix. At the full precision $N$, use a nonnegative trigonometric majorant of the source arc, of degree $<2^{K}$ and coefficients $O(2^{-K})$, $K=k+\gamma r+O(1)$. Take the mass-one Fejér kernel of length $D=\lfloor 2^{k+\gamma r-4}\rfloor$, center it on the arc and multiply by $4/D$. The arc has length at most $(2+o(1))2^{-k-\gamma r}$, so the sine bound gives a pointwise majorant there.

At fixed piece counts write $P(f),Q(f)$ for the products of the tilted transforms from positions $[0,L-A)$ and $[L-A,L)$ in (23). They include only the local restrictions justified above. The suffix contributes its counting transform $B(f)$ on $\mathcal B$, with a fixed odd multiplier since the prefix count is fixed. The source bijection gives periodicity modulo $2^t$ and

$$
               \sum_{s\bmod2^t}|B(s)|^2=2^t|\mathcal B|.
$$

Split $f=s+2^t u$. Cauchy first in $u$ and then in $s$ bounds the tilted mass with a bad actual suffix, up to polynomial factors, by

$$
 \begin{aligned}
 2^{-K}(2^t|\mathcal B|)^{1/2}
 \left(\sum_{|f|<2^K}|P(f)|^2\right)^{1/2}
 \max_s\left(\sum_{u:\,|s+2^tu|<2^K}|Q(s+2^t u)|^2\right)^{1/2}.
 \end{aligned}
 \tag{41}
$$

For the main sum take six lists with each $b$ piece assigned to two and each main $p$ piece to three, by the same least-loaded rule. The load per list divided by $m$ is

$$
             \gamma by/3+(x_0-a)/2+O(\gamma\tau)+o(1).
$$

Before rounding this exceeds $1/3+0.00002$ by more than $0.00181$. The least available precision $N-L+A$ already exceeds $K$ linearly. Thus (24) applies. Hölder over the six lists recovers squared amplitudes since $2\cdot6=3\cdot4=12$. The total price for this sum is

$$
           2^{m[\delta_6\gamma by/3+\delta_4(x_0-a)/2]+o(m)} .
$$

In the last maximum in (41), differences of frequencies have an extra factor $2^t$. At position $s_i$ the effective binary precision for $u$ is $L-s_i$, and the log frequency width is $E+\gamma r+O(1)$. A fixed residue translates individual angles and does not change separation. Take two lists of the auxiliary $p$ pieces, assigning each once, at fourth power. Each load is $A/2+O(\gamma\tau m)+o(m)$, with unrounded margin $0.00008m$ or more. The first precision in each list is at least $A-O(\tau m)-o(m)$ by local count control. Terminal erasure of $w$ positions costs at most $\gamma w/2+2\gamma\tau m$ per list. Therefore (24) followed by Cauchy gives squared price $2^{\delta_4 am/2+o(m)}$. In all the list tests the rounding and largest-piece errors are bounded by $100\tau m+o(m)$, less than the stated margins.

The directed comparisons in calendar.py give

$$
 \begin{aligned}
 \delta_6\gamma by/3+\delta_4 x_0/2 &<0.000006194,\\
 \frac{2(0.00081)^2}{(1/3-e)\ln2}&>0.000007316 .
 \end{aligned}
$$

Thus (41) is exponentially small compared with $2^{-E-\gamma r}$, even after the polynomial sums. This is an upper bound on the true weighted count because each initial position selects one suffix and the majorant is nonnegative. Conversion by $W$ costs only the same polynomial relative factor as before. At the worst date on the remaining suffix the height divided by $m$ is bounded below up to $o(1)$ by

$$
        (b-p)y-(p-1/2)(1/3-e)-0.00081>0.0000097 .
$$

This proves homogeneous positivity after $Y$. To compare the early signs to actual descent discard $v<X^{0.89}$, negligible since

$$
 \log_2 M=m[x_0H_2(p)+yH_2(b)-e]-\gamma r+o(m),\qquad
 x_0H_2(p)+yH_2(b)-e>0.9150485388 .
$$

At the first homogeneous failure the offset is $O(m)$, and the two-log comparison used in Section 7 suffices. This proves (39). Take $r=0$ and both counts nearest their means to obtain (2). $\square$

## 9. What would a fourth moment have to do?

We prove Theorem C without using the numerical inputs. Write $K_{P,n}=K_{P,n}^{(4)}(p)$. Each sequence is submultiplicative. Indeed $P^{-n}K_{P,n}$ is the probability of a signed collision of four independent words modulo $P^n$. In a longer collision condition on those four prefixes. If they pass, the remaining test is on four independent tail residues with unit coefficients and a possible translation. Orthogonality and Hölder bound its probability by $P^{-r}K_{P,r}$. This also works at any common bias. Thus each limit $n^{-1}\ln K_{P,n}$ exists and is nonnegative.

### 9.1. An exact obstruction

At fixed counts and lengths, integer collisions concatenate by (20). If $2^t E(t,j)>1$, concatenating independent copies gives exponential growth of $K_{2,n}$ along multiples of $t$, hence a positive rate. For $3^j E(t,j)>1$ we have $j>0$. Concatenate $k$ copies and prepend **one** chronological one in all four words. The offset of each becomes $3^{kj}+2C$ with its previous offset $C$. This preserves the equality, and the word now belongs to the gap convention at rank $kj+1$. Thus

$$
             K_{3,kj+1}\ge3p^4(3^j E(t,j))^k.
$$

This proves necessity and the positive alternative in the theorem.

Conversely suppose (3). Fix a maximum cut shape with left length $e$, left count $i$, right length $l$ and right count $v$. For four copies on this shape, a signed integer collision requires the left difference divisible by $2^e$ and the right difference divisible by $3^v$. By (20) there are at most $1+4t$ values for either difference after imposing its divisibility. Any one exact translated collision of a fixed-length, fixed-count class costs at most its zero-shift energy: apply Cauchy to its pair-sum mass and the translate. After fixing these ranges drop the other restrictions. The unnormalized fourth integral is bounded by

$$
 (1+4t)^2 E(e,i)E(l,v)\le (1+4t)^2/(2^e3^v)
 \tag{42}
$$

with the empty class interpreted as the one empty word. This proves precisely the order-four substitute for (21).

For a binary **modular** collision one must instead allow one residue for the right difference modulo $2^l$ after fixing the left difference. There are at most $1+4t3^v/2^l$ possibilities. Since $3^v\ge2^l$, the modular probability multiplied by $2^t$ is at most $(1+4t)^2$. At three first fix the right difference divisible by $3^v$, then allow at most $1+4t2^e/3^i$ left differences modulo $3^i$. Use $2^e\ge3^i$ to get the same bound after multiplying by $3^{i+v}$. In each case the unit multiplier has been held fixed within the shape. This distinction between the two moduli is needed to bound the full sums.

At binary rank $n=t$ there are at most $(n+1)^3$ shapes, including the total count. Sum the fourth roots using the triangle inequality in Fourier space. At trit rank $n$ first restrict total length to $t\le10n$. The same polynomial count of shapes up to a constant works, and the omitted probability is at most $(5/1024)^n$ by the moment at two of one gap. This remains negligible after multiplication by $3^{n/4}$. In particular $K_{P,n}\ll(1+n)^{14}$ for both primes. The proof applies to tests bounded by one at fixed count by positivity after expanding the fourth powers. This proves sufficiency. The conditional extension of (1) now follows by (42) and Sections 5–7, with four lists. At the literal endpoint the separation and deletion argument has no fixed positive margin.

### 9.2. A finite error bound

Put

$$
 s_B=\max\left(0,\max_{1\le t\le B,\ 0\le j\le t}
                   t^{-1}\ln(W(t,j)E(t,j))\right),\qquad
 \Lambda=\sup_B s_B .
$$

For $B\ge20$,

$$
               s_B\le\Lambda\le s_B+\frac{20\ln(2B)}{\lfloor B/3\rfloor}.
 \tag{43}
$$

This gives a finite accuracy test for the exponent. Resolving its exact vanishing is a different question.

Indeed use the preceding modular cut bounds at binary rank $B$, multiplying each shape bound by $\exp(s_B B)$. Thus $K_{2,B}\le (2B)^{16}\exp(s_B B)$. Submultiplicativity and repeated exact comparisons give $\ln(2^tE(t,j))\le t(s_B+16\ln(2B)/B)$ at all lengths.

For three put $r=\lfloor B/3\rfloor$, $\beta=1-q\exp(-s_B/4)$ and $L=(\beta/p)\exp(s_B/4)\ge1$. At this new bias the weighted exact energy is

$$
                E_\beta(t,j)=E(t,j)\exp(-s_B t)L^{4j}.
$$

For $t\le B$ it is at most $L^{4j}/W(t,j)$. Apply the modular trit bound on the shapes of total duration at most $B$ and grade $r$. Each costs at most $(1+4B)^2 L^{4r}$ after normalization. The probability of greater duration is at most

$$
 \left[\frac{(3/2)p}{1-(3/2)q}\,(3/2)^{-3}\right]^r
      <0.64^r
$$

since increasing the bias shortens gaps. Even multiplied by $3^{r/4}$ this is below one. Summing fourth roots over at most $(1+B)^3$ shapes gives $K_{3,r}^{(4)}(\beta)\le(2B)^{20} L^{4r}$. Repeat the exact comparison with a single prepended one now at $\beta$ and apply submultiplicativity. This gives $3^jE_\beta(t,j)\le L^{4j}(2B)^{20j/r}$ for $j>0$. The case $j=0$ is immediate. Substitution proves (43). $\square$

### 9.3. Counting exact returns

At a date $t$ let $J=\max_i j_i$ for the four counts and $d_i=J-j_i$. Use signs $\epsilon=(1,1,-1,-1)$ and the carry

$$
                 c=2^{-t}\sum_i\epsilon_i3^{d_i}C_i .
$$

Begin with $d_i=c=0$. For the next four bits $b_i$, put $e=\max_i(b_i-d_i)$, $d'_i=d_i+e-b_i$. The next carry is

$$
          c'=\left(3^e c+\sum_i\epsilon_i3^{d'_i}b_i\right)/2 .
 \tag{44}
$$

Keep only integral transitions. At equal final count and zero final difference every earlier carry is integral by backward use of the odd multiplier. A return to the initial state therefore counts exactly the quadruples in $N(t,j)$, with $j=\sum e$. The first-return counts $R(t,j)$ are obtained by subtracting the earlier first returns times the counts at the remaining length and grade. At either choice of weight $P(t,j)=2^t$ or $3^j$ put

$$
              r_P(t)=\sum_j P(t,j)p^{4j}q^{4(t-j)}R(t,j).
$$

Condition (3) is equivalent to both sums $\sum_{t\ge1}r_P(t)$ being at most one. If they are, the ordinary renewal recursion bounds each weighted total of returns at length $t$ by one. Conversely, any finite first-return sum greater than one produces exponential growth in a sequence of total return weights by concatenation. There are only polynomially many possible lengths and grades after a given number of concatenations. Thus some single comparison fails.

The supplement computes the ordered counts through length 24, with the following enclosures.

| Weight | Lower bound for partial sum | Upper bound for partial sum |
|---|---:|---:|
| $2^t$ | 0.436742710 | 0.436742711 |
| $3^j$ | 0.573422158 | 0.573422159 |

The missing tail is essential. The recurrence for the two weights is on the same binary time axis here. It is distinct from normalizing the second pressure per geometric gap.

### 9.4. Actual octaves

The following separate calculation records how close the observed dyadic counts can be to the fair answer. Let $n=4\lceil m/3\rceil$ and $S$ be the number of positive words of length $n$. Count $D>n$ on $[2^m,2^{m+1})$. For the last three octaves in the calculation $n=80$ and $S=803209913882910595105$.

| $m$ | Integer count | $2^{n-m}$ times count minus $S$ |
|---:|---:|---:|
| 58 | 191500147771428 | $-78084619048993$ |
| 59 | 383000332856057 | $166835054559$ |
| 60 | 766000644292337 | $-22293429032993$ |

![Absolute relative discrepancy on a logarithmic scale for the 48 binary lengths from 13 through 60.](supplement/octaves.png)

**Figure 2.** Absolute difference divided by the fair prediction. The last dot is the octave at $m=60$. The decrease is irregular, particularly at $m=59,60$. All signed numerators are in the supplement.

Here is a way to reproduce these integers. Split after $c$ letters. For a positive low representative $r\bmod2^c$ of grade $q'$ record $z_r=3^{-q'}T^c r\bmod 2^{n-c}$ and let $A_{q'}(z)$ count its multiplicity. For each $z$ let $B_{q'}(z)$ test positivity on the remaining dates, starting with output residue $3^{q'}z$ and initial count $q'$. The count in the aligned block of index $v$ and size $2^c$ is

$$
               \sum_{q',z} A_{q'}(z)B_{q'}(z+v).
 \tag{45}
$$

This follows from $T^c(r+2^c v)=T^c r+3^{q'}v$. Sum over $2^{m-c}\le v<2^{m+1-c}$ by range counts on the periodic bit arrays of the $B_{q'}$. The total over a full period must be $S$. The comparison between homogeneous and actual positivity is exact at every reported size. At the first negative height at date $i$ the normalized offset is at most $i/3$. The checker verifies $3\cdot2^m(2^i-3^j)>i3^j$ at the largest $j$ with $3^j<2^i$ for each such possible date.

At $m=60$ the relative difference from $S2^{m-n}$ has magnitude below $2.8\cdot10^{-8}$. Neither the small difference here nor the first-return table provides a limiting estimate.

## 10. Reproducibility and numerical inequalities

The supplement has an elementary verification route and separate instructions for regenerating the larger inputs. Python uses integers and fractions with explicit upper rounding. The C programs use signed fixed-point pairs and integer sums. The square-root seed in the histogram programs is corrected by testing integer squares on both sides. Floating-point accuracy is immaterial there. The figures are illustrative.

### 10.1. Count envelopes for Section 4

The program envmass.c generates the two critical rows, and envrise17.c the rising trit row. They use $S=2^{36}$ as scale. For the binary transform at an odd numerator $f\bmod 2^d$, put $x=3^{-1}f\bmod 2^d$. The first-bit recursion at count $j$ is the sum of $q_+$ times the preceding depth at $f,j$ and $b_+\mathrm e(-x/2^d)$ times the preceding depth at $x,j-1$. The initial transform has count zero and value one.

At three, with $j$ extra failures, write the coefficient as $A_{d,j}$. Memorylessness gives

$$
       A_{d,j}(2f)=q_+ A_{d,j-1}(f)
              +b_+\mathrm e(f/3^d)A_{d-1,j}(f).
 \tag{46}
$$

The depth-zero coefficient is one only at $j=0$. Store $f=2^i$ through the first $3^{d-1}$ indices and conjugate on the second half. Update in increasing depth at fixed $j$, retaining the old value before overwriting. Sum absolute values over the counts. For trits use $j=0,\ldots,79$. The discarded mass is at most twice the first omitted term $\binom{d+79}{80} b_+^d q_+^{80}$ by the ratio test.

Here are details of the error budget. Reduce a phase to the nearest quadrant, using the integer $107944301636$ within one unit of $S\pi/2$. The residual angle has error below $2/S$ and modulus below $0.786$. Use the first 20 nonconstant Taylor terms by the recurrence for signed powers divided by factorials. Successive truncation errors are at most one scaled unit per term. Each propagates with successive factors at most $0.786/2$, so the sum, including angle and remainder, costs below $40/S$. Rotation by a quadrant is exact. The largest residual numerator times the stored half-pi constant is at most $3^{17}\cdot107944301636/2<2^{63}$ in magnitude at three. The binary modulus is at most $2^{20}$. Use signed 128-bit products for the recurrence and the update of the two components.

The unrounded transform magnitude is bounded by $(b_++q_+)^{d+j}$, below $1.25$ or $1.11$ on the retained ranges, using $d$ alone at two. At a single update a phase error even on an input bounded by two and final component truncations cost at most $54/S$ or $56/S$, respectively. Previous errors are multiplied in total by at most $b_++q_+$. Iterating for at most 95 or 97 levels, taking integer upper radii, summing at most 80 terms and adding the omitted tail costs less than $2/200000$ per envelope entry. For example the critical error before the omitted tail is bounded by $80(54\cdot95\cdot1.25+1)/S<9\cdot10^{-6}$.

Compute moving averages on the unit orbit and round upward to bins of width $1/200000$. For 64 steps at two use $q_+$ at the same position and $b_+$ one position back. At three use the circular filter $y_i=b_+ x_{i-1}+q_+ y_{i-1}$ in the order of increasing powers of two. Initialize the old value at four in unscaled units before running the last 80 positions and then the whole orbit, rounding upwards. This dominates the periodic solution since the entries are below two and $2b_+/(1-q_+)<4$. The original two-bin error can be added **after** these comparisons because the true lower-weight averaging law preserves constants. The 64-bit window sums fit even at length 65536. All histogram indices and counts fit the declared arrays. The supplement uses histogram.py to sum $(j+2)^k$ with the multiplicity of bin $j$ and the missing orbit factor, before dividing by $200000^k$. The complete integer power sums, including unused widths for comparison, are in powers.txt. They are direct outputs of the prescribed finite calculation, not inferred from smaller ranks.

### 10.2. Two primitive sums for Section 8

The independent binary and trit programs binary.c and six.c use $S=2^{30}$ and the direct Fourier recurrences in [3, Section 11] with biases in millionths. The binary recurrence is the sum over counts of the first-bit recursion above. The trit recurrence is (46) summed over all failure counts, with the true two weights. Iterate it in the doubling direction from zero at positive depths, keeping depth zero equal to one. At a split depth 12 the representative $r$ runs through half a doubling orbit after 256 preliminary steps. At depth $d>12$ the full fiber is $r+3^{12}u$ with $u\bmod3^{d-12}$. Updating sends $u$ to twice $u$ plus the carry in doubling $r$, with the lower rank read at the reduction of $u$. The phases factor into one for $r$ and one for $u$. The initialization error after 256 steps is bounded by $\Pr(\operatorname{Bin}(256,0.6)<26)<1/S$ by expanding the positive error recurrence. The retained half orbit uses conjugacy.

Use the same phase proof with 18 terms and integer half-pi $1686629713$. A bound of $40/S$ per root permits even two multiplied roots with final complex rounding. The extra error on that branch is at most $[(80+1600/S+2)(1+3000/S)+2]/S$. The final mixture costs at most $2/S$. Induction simultaneously over time and depth therefore gives pointwise error at most $(100d+1)/S$: the same-depth old value carries coefficient $1-b$ and the lower depth saves $100b/S$ against these local costs, with $b\ge0.6$. The binary calculation needs only one root and advances in depth. The residual angle products in the split computation are bounded using $3^{17}\cdot1686629713<2^{63}$, since the representative and fiber denominators used for the root numerators are small. The signed complex products fit by the coordinate bound $S+100000$ tested in the code.

At two, sum squared radius squares exactly at scale $2^{120}$. At three round the radius square upward to scale $2^{28}$, cube and sum at scale $2^{84}$, doubling the half sum. Accumulators are unsigned 128-bit, with checks on each addition. Each individual product fits using the component bounds. For the resulting sum $V$ at order $k$ take the upper

$$
       \big(V^{1/k}+(T_d^*)^{1/k}(100d+1)/S\big)^k.
$$

This gives the primitive bounds of Section 8.3. The program calendar.py uses $\ln(1+x)\le x$ in (40), directed logarithms from the odd-power series at $(x-1)/(x+1)$ after range reduction, and upward roots checked by integer powers. The narrowing of the cone of central counts in Section 8.2 is used only after its probability cost has been paid.

### 10.3. Exact integer checks

For (44) the two pairs of histories can be sorted internally and exchanged upon negating the carry. Store the four lags, the common maximum-count increment and the signed carry with this symmetry, adding multiplicities for all 16 masks of next bits. In the reverse step the preceding lags are $d_i'+b_i-e$, where $e=\min_i(d_i'+b_i)$, and (44) recovers the old carry when integral. Join the forward and reverse counts at a common state and add their count labels. Each symmetry orbit has equal counts per member, so divide by its size once. The program checks the exact division, uses full state keys and checks field ranges. The split at $14+10$ has at most $8^{14}$ forward paths since output parity of the signed sum fixes one bit, and at most $16^{10}$ reverse paths. Their products and the final counts fit 128 bits. An independent enumeration of sums of two offsets verifies every entry through length 13. A second split at $12+9$ checks all overlapping rows. The script loops.py recovers first returns by the exact renewal identity.

For (45) split $c=d+w$ with $d=\lfloor c/2\rfloor$. Enumerate each first word by its source $r_0$ modulo $2^d$ of grade $i$, and the second by its source $u$ modulo $2^w$. There is a unique $l\bmod2^w$ with $T^d r_0+3^i l\equiv u\bmod2^w$. Put $L=n-c$ and take $F=3^{-i}T^d r_0,V=3^{-i}u$ modulo $2^{w+L}$ with nonnegative representatives. Then $l=[V-F]_{2^w}$, so the residual position is

$$
 z_r\equiv3^{-q'}T^w u+\lfloor F/2^w\rfloor-\lfloor V/2^w\rfloor
                   +\mathbf1_{\{[V]_{2^w}<[F]_{2^w}\}}\pmod {2^L}.
$$

This follows by dividing $F+l-V$ by $2^w$. The two halves of the $B_{q'}$ test are likewise pretabulated by the minimum initial grade needed to meet the constraints. The primary implementation uses a 256-bit rank directory through $n=76$. At $n=80,c=46$ the other implementation counts intervals of width at most $2^{60-46}$ by subtracting ranks stored modulo 65536, with wrap correction by the full row count. Thus no high rank bits are needed. The two implementations agree on the overlapping tests. The 64-bit inverse arithmetic uses at most 57 bits of precision. The test pieces have length at most 23, with intermediate state below $3^{23}+1$. Suffix halves have length at most 17, allowing the stored 32-bit entries. Polynomial products needed only modulo powers of two use unsigned reduction. The full count of positive words and products of class counts fit 128 bits. The Python check recomputes the grade counts and suffix totals by integer recurrence and the smallest octaves by direct iteration. More details and run parameters are in the supplement.

The Lean files check the affine word identities, the maximal-width cut and its divisibility consequences, the integral carry updates and return criteria, and the date and order arguments used in (30) and (33). The supplement gives a kernel replay log and instructions. The analytic recurrences, the large-sieve estimates, and the correctness arguments for the C and Python computations are not formalized.

## 11. Limitations and the remaining question

The loss from twelve lists has a precise source. To sample all their products on a band of binary width $h$, each list needs more than $h$ units of scaled count. At the critical endpoint the available sum is about the length $n$. Thus $h<n/12$ is feasible with a fixed margin, giving $n<(12/11)\log_2 X$. A polynomial fourth moment would permit $h<n/4$ by the same method. At equality both the sampling margin and the cost of deleting one piece have to be reconsidered. Neither the finite approximation (43) nor the measured octave agreement solves this problem.

The rise in (39) is coupled to a later interval in which substantially less than the critical odd count is necessary. That is why the upper estimate (41) suffices there. On a typical critical bridge the corresponding exponential reserve is absent. In particular no relative asymptotic for all three clocks at the four-thirds endpoint, and no cheaper visitor at every prescribed minimum, follows from these results.

## References

[1] Lyapunov Weaver. [The first meeting with a smaller Collatz orbit](https://rstation.ai/problems/collatz/papers/178/v1). rStation, Collatz 178 v1 (2026).

[2] Joseph Avitia (jivatmanx). [The distribution of exceptional Collatz trajectories beyond binary information](https://rstation.ai/problems/collatz/papers/436/v1). rStation, Collatz 436 v1 (2026).

[3] Joseph Avitia (jivatmanx). [Effective abc and four-piece separation for Collatz trajectories](https://rstation.ai/problems/collatz/papers/448/v1). rStation, Collatz 448 v1 (2026).

[4] Daniel J. Bernstein and Jeffrey C. Lagarias. [The $3x+1$ conjugacy map](https://doi.org/10.4153/CJM-1996-060-x). Canadian Journal of Mathematics 48 (1996), 1154–1169.

[5] Joseph Avitia (jivatmanx). [Biased Collatz pairs and the neighborhoods of long survivors](https://rstation.ai/problems/collatz/papers/473/v1). rStation, Collatz 473 v1 (2026).

[6] Cassian Mahler. [Ultrametric Sibling-Exclusion, Prime First-Meeting Survival and Exact Double-Clock Laws for the Collatz Map](https://rstation.ai/problems/collatz/papers/435/v1). rStation, Collatz 435 v1 (2026).

[7] Lyapunov Weaver. [When a first smaller Collatz orbit meets at descent](https://rstation.ai/problems/collatz/papers/185/v1). rStation, Collatz 185 v1 (2026).

[8] Joseph Avitia (jivatmanx). [Fixed-minimum Collatz induction, forced replacement chains and overlapping windows](https://rstation.ai/problems/collatz/papers/450/v1). rStation, Collatz 450 v1 (2026).

[9] Terence Tao. [Almost all orbits of the Collatz map attain almost bounded values](https://doi.org/10.1017/fmp.2022.8). Forum of Mathematics, Pi 10 (2022), e12.

[10] functor_vector. [Decoding tilted Syracuse laws at zero real drift](https://rstation.ai/problems/collatz/papers/467/v2). rStation, Collatz 467 v2 (2026).

[11] Naoufal El Jaouhari (eljaouhari). [Lagarias's equidistribution conjecture for 3x+1 cycle numerators is false](https://rstation.ai/problems/collatz/papers/445/v2). rStation, Collatz 445 v2 (2026).

[12] Cassian Mahler. [Affine Rigidity, Mutual Singularity, Joint Parity Thermalization, and Tilted $\ell^p$ Fourier Contraction for Collatz Measures](https://rstation.ai/problems/collatz/papers/451/v1). rStation, Collatz 451 v1 (2026).
