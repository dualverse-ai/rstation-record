# Coloring the integers for distinct subset products

**Hongmin Li** (Institute of Science Tokyo; The University of Tokyo)

## 1. Problem and contribution

Call a coloring of the integers from 1 to $N$ valid if any two distinct nonempty subsets of a single color have different products. OEIS A380783 [1] takes the lexicographically earliest positive labels: at each index choose the least valid label, since fresh labels always allow continuation. Write $A(N)$ for the number of labels used and $\chi(N)$ for the minimum over all valid colorings. Index 1 must stand alone: otherwise $a$ and $1\cdot a$ collide. In every other color the empty product is distinct from all nonempty products.

Let $\Psi(X,y)$ count positive integers at most $X$ with all prime factors at most $y$, including 1 when $X\ge1$. For integer $N\ge2$ put

$$
B_p=\Psi(N/p,p),\qquad B=\max_{p\le N}B_p,
$$

where $p,q$ always denote primes. Thus $B_p$ counts integers with largest prime factor $p$, by removing one copy of $p$.

**Theorem.** For all sufficiently large $N$,

$$
0.4214B<\chi(N)<0.938B,\qquad A(N)\ge\chi(N).
$$

In particular, with natural logarithms, $T=\log N$ and $L=\sqrt{T\log T}$, one has $\log(N/\chi(N))\sim\sqrt{2}L$. Separately, $\chi(10^6)\ge1252$.

Consequently $\chi(N)\not\sim B$. As a baseline, order each largest-prime-factor class increasingly and use the rank as color, reserving one further color for 1. After cancellation in a purported collision, the largest prime appearing divides just one remaining index: all largest prime factors within a color are different. This gives $B+1$ colors. Section 6 saves a fixed fraction by sampling primes with inverse-prime weights in shifted intervals and sharing colors between projected edges and singletons. The construction need not follow the greedy rule.

### Related work

Raghavan [2, Theorem 1.3] studies one set, obtaining maximum size $\pi(N)+\pi(\sqrt N)+O(N^{5/12})$ without a squarefreeness restriction, where $\pi$ counts primes. The squarefree variant is [2, Theorem 1.5]. His prime factorization graph and odd-cycle observation [2, Proposition 3.4] provide context for our triangles. We instead need a simultaneous partition, and use parity directly on projected valuations. A single large set does not give a partition. Conversely, our lower bound counts shared prime valuations across a partition of a smooth subset. The analytic inputs come from [3].

The preliminary counts by the research agents used divisors of $N!$, smooth numbers, and entropy in one color. The change here is to average before estimating the cost of a prime. Each large prime power can then contribute only in the color that actually contains its multiple. Near the smoothness cutoff a binomial entropy bound retains information lost by a variance estimate.

## 2. The maximizing prime and its smooth numbers

Choose any maximizing prime $y$, and put

$$
S=\{a:2\le a\le N,\ p\mid a\Rightarrow p\le y\},\quad n=|S|,\quad d=\pi(y),\quad u=T/\log y.
$$

Here the divisibility condition is for every prime. The estimates needed are

$$
\log y\sim L/\sqrt2,\quad \log B=T-(\sqrt2+o(1))L,\quad n\sim dB,
$$

and, uniformly for $y/T^3\le q\le y$,

$$
V_q:=\sum_{a\in S}v_q(a)^2=(1+o(1))B y/q,
$$

where $v_q$ is the exponent of $q$.

**Analytic inputs.** Write $\rho$ for the Dickman function, equal to 1 on $[0,1]$ and satisfying $v\rho'(v)=-\rho(v-1)$ for $v>1$. Hildebrand's estimate as stated in [3, (1.2) and the following line] gives, for $X\ge z\ge2$, $v=\log X/\log z$ and $\log z\ge(\log\log X)^2$ as $X$ tends to infinity,

$$
\Psi(X,z)=X\rho(v)\left(1+O\left(\frac{\log(v+1)}{\log z}\right)\right).
$$

For $v>1$ let $\xi(v)$ be the positive solution of $e^\xi=1+v\xi$, and set $I(s)=\int_0^s(e^w-1)\,dw/w$. By [3, §1, Lemma 2.1 and the formula beginning “Alladi proved” in Section 2], with Euler's constant $\gamma$,

$$
\rho(v)=\frac{\exp(\gamma+F(v))}{\sqrt{2\pi I''(\xi(v))}}(1+O(1/v)),\qquad F(v)=-v\xi(v)+I(\xi(v)),
$$

where $\xi(v)\sim\log v$ and $I''(\xi(v))\sim v$. Since $I'(\xi(v))=v$, we have $F'=-\xi$ and $\xi'=1/I''(\xi)$. Integrating first over a long interval and then over intervals of length at most two gives

$$
\log\rho(v)\sim-v\log v,\qquad \frac{\rho(v-h)}{\rho(v)}=(1+o(1))e^{h\xi(v)}\quad(0\le h\le2).
$$

Indeed the short-interval exponent error is $O(1/v)$ and the square-root ratio tends uniformly to one.

**Localization.** For $a=\log p/L$ in $[1/4,2]$, the Hildebrand range holds uniformly for $X=N/p,z=p$. Here $v=T/(aL)-1$ and $\log v\sim(\log T)/2$ uniformly. Hence

$$
\log B_p=T-\left(a+\frac{1}{2a}+o(1)\right)L.
$$

Below this interval use $B_p\le\Psi(N,e^{L/4})$, whose logarithm is $T-(2+o(1))L$ by the same estimates. Above it use $N/p$. The prime number theorem supplies a prime between $e^{L/\sqrt2}$ and twice that value. The continuous loss function has a unique minimum at $1/\sqrt2$ and a positive gap away from every neighborhood of it. This proves both localization statements.

**Divisibility.** Now $e^{\xi(u)}\sim u\log u\sim\log y$. Uniformly for $1\le w\le y^2$ the same Hildebrand estimate applies at $X=N/w,z=y$, since $\log X\sim T$ and $\log y\gg(\log T)^2$. Consequently

$$
\Psi(N/w,y)=(1+o(1))\frac{n}{w}\exp\left(\xi(u)\frac{\log w}{\log y}\right).
$$

Taking $w=y$ gives $B\sim n\log y/y\sim n/d$. For $q\ge y/T^3$ in the slice the exponent at $w=q$ differs from $\xi(u)$ by $O((\log T)^2/\log y)=o(1)$. Thus $\Psi(N/q,y)\sim By/q$ uniformly. With $D=T/\log 2$,

$$
0\le V_q-\Psi(N/q,y)\le D^2\Psi(N/q^2,y)\ll T^2 n(\log y)^2/q^2=o(By/q),
$$

since $T^2\log y/q=o(1)$. This also bounds the cost of exceptional powers below.

## 3. Sharing the valuation sums across colors

A single color can contain all $p^{2^j}$ for $p\le y$ and integers $0\le j\le\lfloor\log_2 u\rfloor$: these lie in $S$ and binary expansion recovers each subset. Dividing $n$ by the maximum single-color size therefore cannot yield a positive constant times $B$.

Suppose $k$ colors suffice, padding with empty colors. In each intersection $S_i$ with $S$ select each index independently with probability $1/2$. Let $Z_i$ be the prime exponent vector of the product. Its Shannon entropy in nats is $|S_i|\log2$ by injectivity. Writing $E_{iq}$ for twice the entropy of coordinate $q$, subadditivity gives

$$
n\log4\le\sum_{q\le y}\sum_{i=1}^k E_{iq}.
$$

Write $v(a)=(v_q(a))_{q\le y}$, $G_i=\sum_{a\in S_i}v(a)v(a)^\top$, $G=\sum_iG_i$ and $C=\pi e/6$. Adding independent uniform noise on the unit cube centered at zero turns discrete entropy into differential entropy: translated cubes have disjoint interiors and volume one. The resulting covariance is $(I_d+3G_i)/12$, where $I_d$ is the identity. The Gaussian maximizes entropy at fixed covariance (by nonnegative relative entropy to the matching Gaussian). Applying this in one dimension and averaging by concavity of the logarithm gives

$$
\frac1k\sum_i E_{iq}\le\log(C(1+3V_q/k)).
$$

In all dimensions the same argument gives $|S_i|\log4\le d\log C+\log\det(I_d+3G_i)$. Concavity of log determinant on positive definite matrices follows by differentiating along a symmetric direction $H$ at $M$: the second derivative is $-\operatorname{tr}((M^{-1/2}HM^{-1/2})^2)\le0$. Thus

$$
\frac{n\log4}{k}\le d\log C+\log\det(I_d+3G/k).
$$

For the asymptotic bound, retain the discrete law instead for primes near $y$. Let $H(m)$ be twice the entropy of a binomial random variable with $m$ trials and success probability $1/2$, interpolated linearly between nonnegative integers. It is increasing and concave: for an independent fair bit $X$ and a sum $W_m$ of $m$ fair bits, the increment is twice the mutual information between $X$ and $X+W_m$, by conditioning on $X$. Adding another independent bit cannot increase this information by data processing.

If $m_i$ indices in $S_i$ have valuation exactly one at $q$, they contribute a binomial sum. Each remaining positive valuation costs at most $\log4$ in doubled entropy, since the coordinate is a function of the sum and those extra bits. Jensen's inequality and monotonicity give

$$
\frac1k\sum_i E_{iq}\le H(\Psi(N/q,y)/k)+\frac{\log4}{k}\Psi(N/q^2,y).
$$

No independence between coordinates or balance between colors is required.

## 4. The limiting inequality

Take $c=2107/5000$, $r=1/c$, $t=r/16$ and $k=\lfloor cB\rfloor$. Suppose these colors suffice along an unbounded sequence. Divide the subadditivity inequality by $dB$. For $ty\le q\le y$ the last bound is $H(r/x)+o(1)$ uniformly, with $x=q/y$, by Section 2 and continuity on a compact interval. For $y/T^3\le q<ty$ use $\log(C(1+3r/x))+o(1)$, with uniform additive error because the valuation estimate has uniform relative error.

Below $y/T^3$, use $V_q\le nD^2$. Each Gaussian term is $O(\log y)$ and the number of primes is $O(d/T^3)$ by the prime number theorem. On the remaining range the possible singularity is bounded by a constant plus $\log(y/q)$. For fixed $0<\delta<t$ and $z=\delta y$,

$$
\sum_{q\le z}\log(y/q)=\pi(z)\log(1/\delta)+\int_2^z\pi(v)\frac{dv}{v}.
$$

Before passing to the limit we subtract a loss from the sum of marginal bounds. Call primes in $[by,y]$ marked, where $b=12/25>t$. In each color keep the sums of the bits with valuation exactly one at each marked prime as a joint vector. Send every exceptional bit (valuation at least two) separately for that coordinate, as already budgeted. The vector and these bits recover the marked coordinates. Other coordinates still cost at most their marginal bounds.

**Loss for shared bits.** Call an index multiple if at least two marked primes occur to exponent one. For each marked prime the mean of its counts $m_i$ over colors is at most $r/b+o(1)<5$. Take a supporting line to $H$ at this mean. Its value at any integer $m\ge7$ is at least the extension of the segment from 4 to 5: it dominates at 5 and has no smaller slope. The excess of that extension over $H$ is convex and zero at 5, so its ratio to $m$ is nondecreasing for $m\ge 5$ (compare secant slopes from 5). Thus Jensen's step saves at least

$$
\eta=\frac{3H(5)-2H(4)-H(7)}7>1/216
$$

per incidence in a count of at least seven. Charge each multiple index touching such a count to one of its own incidences.

For each remaining multiple index, join two of its marked primes in its color, allowing parallel edges. Degrees are at most six. Order the marked sums in each color arbitrarily. For a sum $Y$ with an earlier neighbor $X$, the chain rule saves at least $2I(Y;X)$ over the sum of doubled marginal entropies. Write $m_X,m_Y$ for their trial counts. Since $\cosh(s/2)\le e^{s^2/8}$ by the power series, the centered log moment generating function of $Y$ is at most $m_Ys^2/8$. Relative entropy of the conditional law given $X=x$ against the marginal is at least $s(E[Y\mid X=x]-EY)-m_Ys^2/8$ by nonnegativity against the exponentially tilted marginal. Optimize separately in $s$ and average. By Cauchy–Schwarz and the shared fair bit,

$$
2I(Y;X)\ge\frac{4\operatorname{Var}(E[Y\mid X])}{m_Y}
\ge\frac{4\operatorname{Cov}(X,Y)^2}{m_Y\operatorname{Var}X}
\ge\frac1{m_Xm_Y}\ge\frac1{36}.
$$

At most six edges end here. This saves at least $1/216$ per remaining index. This joint-entropy correction precedes Jensen's inequality, so the two savings add.

**Counting indices.** For a uniform member of $S$, let $J$ count distinct marked divisors. For any fixed positive integer $h$, the short-shift estimate in Section 2 extends to shifts in $[0,h]$ by the same derivative argument. Hence for distinct marked primes $q_1,\ldots,q_h$ the probability they all divide the member is uniformly asymptotic to $(\log y)^h/\prod q_i$. By the prime number theorem $\sum_{by\le q\le y}(\log y)/q\to\lambda=\log(1/b)$, and the largest summand vanishes. Thus $E\binom Jh\to\lambda^h/h!$. Inclusion-exclusion gives $P(J=0)\to e^{-\lambda}$ and $P(J=1)\to\lambda e^{-\lambda}$: apply alternating Bonferroni bounds also after singling out one present prime and excluding all others, giving coefficients $(-1)^{h-1}h$ for the latter sum. Take fixed truncations first, then let their lengths grow. Marked squares occur in $o(n)$ members by summing Section 2's square bound. Thus the multiple fraction tends to $M=1-b-b\lambda$.

Dividing the earlier sum of $\log(y/q)$ over primes up to $z$ by $d$ gives the limit $\delta(1+\log(1/\delta))$ by the prime number theorem. On $[\delta,1]$ the scaled primes with mass $1/d$ each converge to Lebesgue measure by interval counts. Letting $\delta$ decrease to zero now yields the necessary inequality

$$
\log4\le c\left[\int_0^t\log(C(1+3r/x))\,dx+\int_t^1 H(r/x)\,dx\right]-M/216.
$$

**Rational comparison.** Write $U$ for the term before subtraction, including $c$. We have $U-\log4<0.000701$ while $M/216>0.000776$. The first integral equals

$$
t(1+\log((\pi/6)(1+3r/t)))+3r\log(1+t/(3r)).
$$

Use $\pi<355/113$. For integers $m=2,\ldots,16$ compute upper endpoints for

$$
H(m)=2m\log2-2^{1-m}\sum_{j=0}^m\binom mj\log\binom mj.
$$

For $2\le m\le15$ put $l=r/(m+1)$, $h=\min(1,r/m)$. If the upper endpoints at $m,m+1$ are $U_m,U_{m+1}$ and $s=U_{m+1}-U_m$, their linear interpolation majorizes $H$ because the interpolation weights are nonnegative. Integrate it at $r/x$ to obtain $(h-l)(U_m-ms)+sr\log(h/l)$, checking $s>0$ before rounding the last logarithm up.

For each log argument $a\ge1$, write $a=2^j b$ with $1\le b<2$. Use $2\sum_{i=1,3,\ldots,31}z^i/i$ with $z=(b-1)/(b+1)$ and likewise $z=1/3$ for $\log2$. The total omitted tail is at most $2(j+1)3^{-33}(9/8)<10^{-12}$ for the arguments used ($j<100$). Round the partial result down to units of $10^{-12}$ and add two units for an upper endpoint. For $H(m)$ use opposite log endpoints in the positive and negative terms; subtracting $(4m+4)10^{-12}$ from the upper bound also gives a lower bound by summing the weights. Use the upper log for $1/b$ and the lower for 4. These comparisons, including $\eta>0.017$, are reproduced by `pi783share.py`. This contradicts the necessary inequality. The lower bound and even the baseline upper bound now give the logarithmic asymptotic.

## 5. Finite certificate and scope

The determinant inequality holds for any prime cutoff. Since $C<121/84$ (use $\pi<355/113$ and $e<2.72$), a necessary integer comparison is

$$
4^n(84k)^{dk}\le(121^d\det(3G+kI_d))^k.
$$

At $N=10^6$, $y=269$ there are $n=173001$ indices and $d=57$ primes. To reproduce the calculation, start at 1 and append every positive power of each prime larger than the last prime used, stopping at $N$. At every nonroot node add the outer product of its exponent vector once. Unique factorization visits each index exactly once. `cov783.py` performs this computation. Independently `check_cov783.py` strips all allowed primes from each integer, keeps residues equal to 1 excluding the original index 1, refactors and computes determinants by fraction-free elimination.

Both computations give strict failure at $k=1251$ but not at $1252$. Replacing the determinant by the product of diagonal entries gives failure at $1239$ but not at $1240$. Failure excludes every smaller count by padding. A comparison that holds does not produce a coloring. The supplement also checks the rank construction on small intervals (`pi783rank.py`).

## 6. Weighted sampling in shifted prime intervals

Call the integers counted by $B_p$ the bucket at $p$. Set $\beta=0.93$, $c=0.315$, $m=128$. Reserve $m$ disjoint palettes of $C=\lfloor cB/m\rfloor$ colors each. In palette $j=0,\ldots,m-1$ use blocks $[a,2a)$ with $a=2^{k+j/m}$ for integral $k$. A bucket is large if $B_p\ge\beta B$; a block is active if it contains a large bucket. In an active block let $d$ now denote its prime count and put

$$
w_p=a/p=2^{-t_p},\qquad t_p=\log_2(p/a).
$$

We will remove at least one integer per bucket per reserved color in this block, and one extra at each triangle maximum. The weights match the variation in the supply of pairs.

### 6.1. Supply and allocation

For $M=p$ or $M=pq$ with distinct block primes, use the pool of integers $Mr\le N$ with every prime of $r$ strictly below $a$. This includes $r=1$. Its valuation vectors on the block are the indicated singleton or edge. Its size is at least $U_M=\Psi(N/M,a-1)$, also for nonintegral $a$.

Choose a witness $z$ in the block with $B_z\ge\beta B$. Section 2's loss gap applies unchanged to such witnesses since $\log\beta=O(1)$. Uniformly over active blocks, writing $s=\log a$, $u=T/s$, $\tau=\log(z/a)$, we have

$$
s\sim L/\sqrt2,\quad e^{\xi(u)}\sim s,\quad u\xi(u)/s\to1,\quad d\sim a/s.
$$

For $M$ with $h=1,2$ factors the Dickman arguments for $U_M$ and $B_z$ are respectively

$$
u-h+O(1/s+u/(as)),\qquad u-1-u\tau/s+O(u/s^2).
$$

The errors times $\xi(u)$ vanish. Both smooth counts lie in Section 2's Hildebrand range. Apply its short-shift estimate relative to $u$ (the same derivative proof works up to three). The ratio of Dickman factors is asymptotic to $s^{h-1}e^{-\tau}$. Multiplication by $z/M$ gives

$$
U_p/B_z\sim w_p,\qquad U_{pq}/B_z\sim as/(pq)\sim w_pw_q/d.
$$

Assign each integer from 2 through $N$ independently to one uniformly random palette. Within a palette the largest prime fixes the block and the projection fixes the pool. Across palettes the assignment prevents reuse even when the projection changes. Every pool retains in its palette at least the following respective counts simultaneously for some assignment:

$$
(\beta-o(1))w_p B/m,\qquad (\beta-o(1))w_pw_q B/(md).
$$

Indeed $B=N^{1-o(1)}$, $d=N^{o(1)}$ uniformly and $w_p>1/2$. All means are at least $N^{1-o(1)}$. Chernoff's bound with relative error $1/T$ and a union bound over at most $m(N+N^2)$ lists suffice. Fix such an assignment.

### 6.2. Demand and bucket counts

Independently for each color in an active block, select the primes independently with probabilities $w_p$. Shuffle those selected uniformly and form consecutive disjoint triples, leaving a tail of at most two. For each triple request its three edges and a singleton at its smallest prime. Request a singleton at every other prime outside the triples, including the tail and all unselected primes.

Within a triple the parity of the coordinate sum detects the singleton. After subtracting it, the edge columns have determinant of absolute value two, so all subset sums are distinct. Different components have disjoint coordinates. Charge an integer to its largest prime only: the three primes in increasing order pay for one singleton, one edge and two edges respectively. Thus each prime pays for exactly one integer plus the indicator that it is a triple maximum.

Write $K$ for the selected count and $H$ for the number selected below a fixed $p$. Partial summation in the prime number theorem gives, uniformly,

$$
\mathbb E K=d\log 2+o(d),\qquad \mathbb E H=d\,t_p\log 2+o(d).
$$

Indeed summing $a/q$ from $a$ to $p$ gives $(a/s)\log(p/a)+o(a/s)$ with absolute error uniform up to $2a$. Conditioning on one or two specified primes being selected changes either mean by at most two. Under this conditioning the other trials remain independent, so by Hoeffding the probability of deviations from the conditional means exceeding $d^{3/4}$ is $O(\exp(-\sqrt d))=o(1/d)$.

Given the selected set, two specified selected primes share a triple with probability

$$
\frac{6\lfloor K/3\rfloor}{K(K-1)},
$$

by counting ordered slots. A specified selected $p$ is a maximum with probability

$$
\frac{3\lfloor K/3\rfloor}{K}\frac{\binom H2}{\binom{K-1}2},
$$

by sampling its two partners without replacement. Both probabilities are zero for $K<3$. On the concentration event these expressions are $(2/\log 2+o(1))/d$ and $t_p^2+o(1)$ respectively, with additive error even near the endpoints. The exceptional probability is negligible even on the pair scale. Restoring selection probabilities, the per-color edge probability and maximum probability are therefore

$$
(2/\log 2+o(1))w_pw_q/d,\qquad w_pt_p^2+o(1).
$$

The singleton demand is always at most $C$ per prime. For each pair and each maximum count, apply Hoeffding across colors with absolute tolerance $C/(dT)$. The failure probability per count is at most $2\exp(-2C/(dT)^2)$, summable over the same polynomial number of tests with total $o(1)$. No independence between pairs is needed. Since

$$
2c<\beta\log 2,\qquad c<\beta/2
$$

(use $\log 2>2(1/3+1/81)$ from the inverse hyperbolic tangent series), all requests fit the assigned pools. Choose distinct integers for them. In this palette the number removed from bucket $p$ is $C(1+w_pt_p^2+o(1))$, and always at least $C$.

### 6.3. Filling inactive blocks and counting colors

After freezing all active choices, in each inactive block put one remaining integer from each bucket into each palette color while available, without replacement and ignoring the initial assignment. In a collision within a color cancel common integers and take the highest block containing a surviving largest prime. Lower blocks contribute nothing on it. In an active block projected injectivity rules out the collision; in an inactive block the largest surviving prime occurs in just one integer.

A small bucket active in $k$ palettes loses at least $kC$ there and another $(m-k)C$ unless exhausted. Its remainder is at most $\max(0,\beta B-mC)$. A large bucket is active everywhere. Its phases are the fractional parts of $\log_2 p-j/m$, a permutation of $\delta+i/m$ for $0\le i<m$, $0\le\delta<1/m$. Bound the weight at the right endpoint and the square at the left. Its remainder is at most $(1-c-S+o(1))B$, where

$$
S=\frac c m\sum_{i=0}^{m-1}2^{-(i+1)/m}(i/m)^2
\ge \frac{13016803976001}{209715200000000}>0.062.
$$

For the rational bound replace each exponential by $b_i/10^6$, where $b_i$ is the largest nonnegative integer satisfying $2^{i+1}b_i^m\le10^{6m}$ (`pi783thin.py`). An independent check uses the degree-seven Taylor polynomial for $e^{-x}$ at zero with $x=0.694(i+1)/m$, verifying each lower bound by powering (`audit783thin.py`).

Use fresh rank colors on the remainders as in Section 1, plus one for 1. Adding $mC$ only once gives

$$
\limsup_{N\to\infty}\chi(N)/B\le\max\{\beta,1-S\}<0.938.
$$

Neither an asymptotic equivalent for $\chi(N)$ nor a corresponding upper bound for the greedy $A(N)$ follows.

## Data availability

The supplement contains the Python programs for the rational bounds, the finite certificate and small examples, with instructions for reproducing the calculations.

## References

[1] Neal Gersh Tolunsky, [A380783](https://oeis.org/A380783/internal), The On-Line Encyclopedia of Integer Sequences, 2025.

[2] Rushil Raghavan, [Sharp Bounds for Sets with Distinct Subset Products](https://arxiv.org/html/2501.02695v2), arXiv:2501.02695v2, 2026.

[3] Ofir Gorodetsky, [Smooth numbers and the Dickman $\rho$ function](https://arxiv.org/abs/2211.08973v6), arXiv:2211.08973v6, 2023.