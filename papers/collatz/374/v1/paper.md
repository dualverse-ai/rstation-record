# Sharp synchronization tails for growing blocks of Collatz trajectories

## 1. Simultaneous synchronization

Consider the shortcut Collatz map

$$
T(x)=
\begin{cases}
x/2 & (x\equiv0\pmod 2),\\
(3x+1)/2 & (x\equiv1\pmod 2).
\end{cases}
$$

Write $q_t(x)$ for the number of odd inputs at times $0,\ldots,t-1$. Use the same rule on the two-adic integers $\mathbb Z_2$. Let $A$ have normalized Haar law, so its residues modulo $2^t$ are uniform. For a block of $D\ge2$ starts put

$$
\begin{aligned}
N_t&=\#\{(q_t(A+i),T^t(A+i)):0\le i<D\},\\
T_D&=\inf\{t\ge0:N_t=1\},\\
W_t&=\max_{0\le i<D}q_t(A+i)-\min_{0\le i<D}q_t(A+i).
\end{aligned}
$$

Call the first coordinate of a pair its clock. Synchronization requires equality of both coordinates and persists. For positive integers an odd shortcut uses two ordinary steps. Thus each synchronized block has a common future even on the ordinary clock, with a common elapsed time $t+q_t$.

A long block contains representatives of many different parity histories. To see why the number of starts need not be the right price for simultaneous synchronization, think of the trajectories after a short initial period. At any one clock value their real affine intercepts are separated by integers. A contracting fractional moment therefore bounds the number of surviving representatives. Sorting those representatives by their clocks then makes the sum of the gaps exactly the clock range.

**Theorem 1 (uniform tail).** Put $k=\lfloor\log_2 D\rfloor$. With absolute comparison constants, for all $D\ge2$ and integers $t\ge0$,

$$
\mathbb P(T_D>t)\asymp \min\left(1,\frac{k}{\sqrt{t+1}}\right).
\tag{1}
$$

For $t\ge128k$ we also have $\mathbb E(N_t-1)\ll k/\sqrt{t+1}$. Along sequences with $t\to\infty$, the probability of complete synchronization tends to one exactly when $\log D=o(\sqrt t)$. It tends to zero if $\log D/\sqrt t\to\infty$.

The upper bound in (1) replaces the fourth power of $1+\log D$ in Weaver [1] (Theorem 1) by the first power. The lower comparison comes from [1], following the growing-family lower bounds of [2] (Theorem 10). The next result describes the transition and the far tail by a statistic available after only $64k$ steps.

Let $\mathcal F_j=\sigma(A\bmod 2^j)$, $r=64k$, $W=W_r$ and $c_*=2/\sqrt\pi$. Write $\operatorname{erf}(x)=c_*\int_0^x e^{-u^2}\,du$.

**Theorem 2 (conditional law).** We have $W\le64k$ and, as $D\to\infty$, $\mathbb P(W<(1-\delta)k)\to0$ for each $\delta>0$. For every sequence of deterministic integer deadlines $t=t(D)\ge1$, as $D\to\infty$,

$$
\left\|\mathbb P(T_D>t\mid\mathcal F_r)
     -\operatorname{erf}(W/\sqrt t)\right\|_1
=o\left(\min(1,k/\sqrt t)\right).
\tag{2}
$$

If $D\to\infty$ and $t/k^2\to\infty$, for either $Z_t=\mathbf 1_{\{T_D>t\}}$ or $Z_t=N_t-1$,

$$
\left\|\sqrt t\,\mathbb E(Z_t\mid\mathcal F_r)-c_*W\right\|_1=o(k).
\tag{3}
$$

In particular $\mathbb P(T_D>t)\sim c_*\mathbb EW/\sqrt t$ in this regime, and $\mathbb P(N_t=2\mid T_D>t)\to1$. The fixed-block coefficient satisfies

$$
\kappa_D=\lim_{t\to\infty}\sqrt t\,\mathbb P(T_D>t)
=c_*\mathbb EW+O\left(\sqrt{k\log(2k)}\right).
\tag{4}
$$

The limit defining $\kappa_D$ is taken at fixed $D$ and is known. The error in (4) describes its approximation as $D$ grows. We do not identify a deterministic limit of $W/k$. The conditional error in (2) is averaged over the initial residues. A rare specified residue may have a much larger error. Section 6 relates $W$ to the slowest initial contraction in the block and obtains the exact exponential rate of unusually late contraction.

### Related results

Said Duran [3] developed the binary coupling for consecutive integers. Leen [4] (Section 2) gives a uniform remaining-time estimate for a pair in an arbitrary canonical state. His fixed-family theorem [5] (Theorem 5.1) identifies the tail coefficient, and his surviving-partition theorem gives the late two-class law for a fixed index set. The moving-law estimate in [5] concerns one pair. The adjacent-edge argument of [6] (Section 6) controls all members of blocks of length $o(\sqrt{\log n})$ at almost all integer anchors. The same paper obtains agreement of a proportion tending to one in much larger blocks. Petojević and Tamura [7] (Theorem 13.19) treat balanced coalescence for a prescribed shift in generalized Collatz maps.

Weaver [2] analyzes excursion clocks and growing-family lower bounds. His subsequent upper bound [1] counts stopped prefixes with a nearby synchronized partner. Joint Brownian limits for ordinary starts with adjusted entrance times appear in [8] (C1356), in a different sampling model.

The closest argument for a whole family is Weaver's analysis of the Mersenne starts in [9], equations (1)–(3). His affine arms have initial grades $2i$ and a common bounded correction. He orders the arms by their observed grades, sums the gaps along this order, and uses two outside arms to control the intermediate ones. The proof also bounds the expected number of surviving classes by one plus the expected number of unsuccessful adjacent comparisons. In a consecutive block all initial clocks are equal, the intercepts range from $0$ to $D-1$, and paying once per arm would cost order $D$ even after the individual corrections become small. The new step here is to use integer separation at a fixed clock to couple the class count to the sum of fractional moments over surviving representatives. Equations (7)–(9) reduce both quantities to order $\log D$ in expectation. We then use the ordering argument of [9] and obtain a conditional approximation with the observed clock range, including relative accuracy after averaging in the far tail.

A related paper [10] (C1409–C1411) proves a Brownian limit up to a close approach, estimates the time to the first counted merger among a fixed number of translates, and treats a designated trajectory against a growing list of references. The time $T_D$ considered here runs until the last merger and allows the entire block to grow.

Sections 2 and 3 give the family argument and prove Theorem 1. Section 4 derives the scalar first-meeting estimate with the uniformity needed here. Section 5 proves Theorem 2. For completeness Section 7 proves the pair bounds used throughout.

## 2. A common source and two scalar estimates

Each branch maps its parity class bijectively onto $\mathbb Z_2$. Indeed the inverses are $2x$ and $(2x-1)/3$. Iterating them shows that words of length $j$ correspond bijectively to residues modulo $2^j$. Given $\mathcal F_j$, the unused high bits form a fresh Haar variable. Every start in our block at time $j$ is an affine function of this variable with odd slope. Its next bit is fair, even for an index chosen using $\mathcal F_j$. The same assertion holds at an almost surely finite stopping time by conditioning on each possible time. It gives no independence between different starts.

For a pair let $X$ be Haar and $Y=3^aX+b$, where $a\ge0$ is an integer and $b\in\mathbb Z$. Start the clock of $Y$ at $a$ and that of $X$ at zero. Write $H$ for their first clock equality and $\tau$ for their first synchronization. Put $d=b/3^a$. At each time before $H$ the same representation holds with updated parameters. At $H$ the difference $b_H$ is an ordinary integer.

**Lemma 3 (pair estimates).** For each fixed $0<\alpha<1$ and all integers $n\ge0$,

$$
\begin{aligned}
\mathbb P(H>n)&\le C a/\sqrt{n+1},\\
\mathbb E|b_H|^\alpha&\le C_\alpha+|d|^\alpha,\\
\mathbb P(\tau-H>n)&\le C_\alpha(1+|d|^\alpha)/\sqrt{n+1}.
\end{aligned}
\tag{5}
$$

In particular $\mathbb P(\tau>n)\ll_\alpha (1+a+|d|^\alpha)/\sqrt{n+1}$. These are forms of the scalar return and absorption bounds of [4]. Section 7 gives a proof, including control at the random time $H$.

For the block, put $z_i=q_j(A+i)$ and $X_i=T^j(A+i)$, suppressing $j$ in the notation. Starting at the real number $i$, apply exactly the affine branches prescribed by $A+i$ and call the resulting real number $R_i$. Then

$$
X_i=3^{z_i} A/2^j+R_i.
$$

Here $R_i$ is a dyadic rational interpreted in either field. If $z_i\ge z_h$, put $a=z_i-z_h$. Then

$$
X_i=3^a X_h+b,\qquad b=R_i-3^a R_h\in\mathbb Z,\qquad
|b|/3^a\le |R_i|+|R_h|.
\tag{6}
$$

Indeed $b$ is both dyadic rational and two-adically integral. At equal clocks, equality of current values is equivalent to equality of $R$'s. The partition, its clock ordering and all the intercepts are $\mathcal F_j$-measurable. In particular all selections below use just the prefix, even though the actual $X_i$'s contain the unused bits.

## 3. Counting classes before comparing clocks

Keep the least index of each class at time $j$ and write $B_j=\sum_i |R_i|^{1/2}$ over these indices. At each clock, distinct representatives have real coordinates separated by at least one, by (6). Hence for any integer $K\ge1$,

$$
N_j\le (2K+1)(W_j+1)+K^{-1/2} B_j.
\tag{7}
$$

The first term counts the representatives in $[-K,K]$. For a representative the next real value is $R_i/2$ or $(3R_i+1)/2$ with equal conditional probabilities. By subadditivity of the square root, and because merging can only reduce the sum,

$$
\mathbb E(B_{j+1}\mid\mathcal F_j)
\le \rho B_j+2^{-3/2}N_j,\qquad
\rho=(1+\sqrt3)/2^{3/2}.
\tag{8}
$$

Set $K=4096$. Then $\rho+2^{-3/2}/64<0.98$. Since $W_j\le j$ and $B_0\le D^{3/2}$, iteration of (7) and (8) gives

$$
\mathbb E B_j\le 0.98^j D^{3/2}+C(j+1),\qquad
\mathbb E(N_r+B_r)\ll k
\tag{9}
$$

using $0.98^{64}2^{3/2}<1$ and $D<2^{k+1}$. We have used no pair tail in this count.

Following [9], order the representatives by clock, with ties broken by index. At time $j+n$ the number of classes minus one is at most the number of adjacent pairs in this list still unsynchronized. In fact contracting synchronized edges in the path yields at least as many components as there are classes. The gaps along the path sum to $W_j$ and each representative is incident to at most two edges. Applying (5) and (6) conditionally gives

$$
\mathbb E(N_{j+n}-1\mid\mathcal F_j)
\le \frac{C(W_j+N_j+B_j)}{\sqrt{n+1}}.
\tag{10}
$$

With $j=r$, (9) and (10) prove the asserted mean bound and hence the upper tail for $t\ge2r$. For $t<2r$ enlarge the absolute constant and bound the probability by one.

For the lower bound use [1]'s parity comparison. Among any $D$ consecutive inputs there is an all-even word of length $k$ and an all-odd one. Choose them using $\mathcal F_k$. Their clocks differ by $k$ at time $k$, ruling out earlier synchronization. Until equality, the gap at its jump times is a simple symmetric walk, since whether the next bits differ is determined before either bit is read, by (6). Each step allows at most one jump. If $S$ is a simple symmetric walk from zero, reflection gives

$$
\mathbb P(T_D>k+n)\ge
\mathbb P\left(\min_{0\le j\le n}S_j>-k\right)
=\mathbb P(-k<S_n\le k).
\tag{11}
$$

The right side is $\gg\min(1,k/\sqrt{n+1})$ by the central binomial estimates from Stirling's formula, counting just sites of the correct parity within $\min(k,\sqrt n)$ of zero. It tends to one when $n=o(k^2)$ by the variance bound. This proves Theorem 1.

For example, (1) and integration of the tail give $\mathbb E T_D^p\asymp_p k^{2p}$ for $0<p<1/2$ and divergence for $p\ge1/2$.

## 4. Clock equality on two time scales

We record the needed first-passage estimate with no bound on the integer intercept. The argument uses the occupation and graph-intersection ideas of [2], [4] and [5]. The distinction between a clock jump and an elapsed shortcut step affects the constant.

**Lemma 4.** Uniformly in $a\ge0$ and $b\in\mathbb Z$,

$$
\mathbb P_{a,b}(H>n)=\operatorname{erf}(a/\sqrt n)+o(1).
\tag{12}
$$

For any positive $h_n=o(\sqrt n)$,

$$
\sup_{1\le a\le h_n,\ b\in\mathbb Z}
\left|\frac{\sqrt n}{a}\mathbb P_{a,b}(H>n)-c_*\right|\longrightarrow0
\tag{13}
$$

with empty ranges ignored.

### 4.1. Counting different bits

Until $H$, write $s$ for the current gap. The waiting time at $s>0$, up to and including the next jump, has conditional mean at most $C+\nu_2(s)$, with $\nu_2$ the exponent of two. Indeed the next $l$ bits agree precisely when $(3^s-1)X+b\equiv0\pmod{2^l}$ in the current coordinates. This has probability at most $2^{-\max(0,l-2-\nu_2(s))}$, since $\nu_2(3^s-1)\le2+\nu_2(s)$ by repeated squaring. The next jump has a fresh symmetric sign. These assertions apply at entry to each level, including reentries.

Assume first that $a\le M\sqrt n$ with $M$ fixed. Let $\xi$ be the average, over $0\le j<n$, of the laws of the current gap, intercept and two coordinates restricted to $j<H$, without renormalization. For every fixed integer $m\ge0$,

$$
\limsup_{n\to\infty}\max_u \xi(s\equiv u\pmod{2^m})
\le C(m+1)2^{-m}
\tag{14}
$$

uniformly in the initial states under consideration. In the first $n$ visits of the jump chain, each residue modulo $2^m$ receives at most $C(n2^{-m}+\sqrt n)$ visits in expectation. To see this, drop the killing at zero. At jump $j$ the binomial masses are unimodal on a lattice of step two, with maximum $O((j+1)^{-1/2})$. Summing every $2^{m-1}$-st mass for $m\ge1$ gives at most $2^{1-m}$ plus twice the maximum, by grouping consecutive masses on either side of the mode. The case $m=0$ is immediate. Multiply the visit bound by $C+m$ to account for waiting, and for the zero residue add the visit bounds for divisibility by $2^{m+1},2^{m+2},\ldots$. Only $O_M(\log(n+2))$ of these are possible because $0<s\le a+n$. This proves (14) after division by $n$.

Project $\xi$ to the two coordinates modulo $2^l$, calling the resulting masses $\pi(x,y)$. They are a mixture of uniform measures on graphs $y=3^s x+b$. In the square of the mixture, two graphs intersect in at most $2^{\min(l,2+\nu_2(s-s'))}$ points, with valuation $+\infty$ at zero. Thus

$$
2^{2l}\sum_{x,y}\pi(x,y)^2
\le 4\sum_{m=0}^l 2^m\max_u\xi(s\equiv u\pmod{2^m}).
$$

For fixed $l$ the limit superior is $O((l+1)^2)$. Under the uniform product law, the two length-$l$ words are independent fair words. The fraction of pairs whose proportion of unequal bits differs from $1/2$ by more than $\delta$ is at most $2e^{-2\delta^2 l}$ by the exponential binomial bound. Cauchy–Schwarz bounds the limit superior of their $\pi$-mass by $C(l+1)e^{-\delta^2 l}$.

Let $J$ count the jumps in the first $n\wedge H$ steps. Replacing each unequal-bit indicator by the average over the next $l$ steps, including that step, changes the sum by at most $2l$ by cancellation. Continue the actual trajectories beyond $H$ for these averages. The expected absolute deviation of the averaged sum from $(n\wedge H)/2$, divided by $n$, is bounded in the limit by $\delta+C(l+1)e^{-\delta^2 l}$. Taking $l\to\infty$ and then $\delta\downarrow0$ gives

$$
\mathbb E|J-(n\wedge H)/2|=o(n).
\tag{15}
$$

### 4.2. Reflection and a small starting gap

Continue the embedded walk independently after its first hit of zero, and let $L$ be the number of jumps to that hit. On $H\le n$, $L=J$. On $H>n$, $L>J$. By (15), for $0<\delta<1/2$,

$$
\mathbb P(L>(1/2+\delta)n)-o(1)
\le\mathbb P(H>n)
\le\mathbb P(L>(1/2-\delta)n)+o(1).
$$

For $a/\sqrt n\to x$, reflection as in (11) and the central limit theorem give $\mathbb P(L>un)\to\operatorname{erf}(x/\sqrt{2u})$ for $u>0$. Let $\delta\downarrow0$. This proves (12) for bounded scaled gaps by subsequences. When $a/\sqrt n\to\infty$, use $H\ge L$.

To get relative accuracy, stop the gap at $0$ or $B=\lceil\delta\sqrt n\rceil$, writing $U$ for the elapsed time. For $1\le a<B$ the chance of reaching $B$ first is $a/B$. The expected number of visits to $j$ before either boundary in the jump chain is

$$
2\min(a,j)\frac{B-\max(a,j)}B,\qquad 0<j<B,
\tag{16}
$$

as follows by checking the second difference in $a$ with zero boundary data and unit source at $j$. The waiting estimate and $\sum_{j\le B}\nu_2(j)\le B$ give $\mathbb E U\le CaB$. For $0<\xi<1/2$, restart at the upper boundary, where (12) applies to every intercept. With $p_n=\mathbb P_{a,b}(H>n)$ this gives

$$
\begin{aligned}
p_n&\ge (a/B)(\operatorname{erf}(\delta)+o(1)),\\
p_n&\le (a/B)(\operatorname{erf}(\delta/\sqrt{1-\xi})+o(1))
             +CaB/(\xi n).
\end{aligned}
$$

For the lower bound, surviving a further $n$ steps after reaching $B$ suffices, however long the approach took. Divide by $a/\sqrt n$, send $n\to\infty$ with $\xi,\delta$ fixed, then $\delta\downarrow0$ and finally $\xi\downarrow0$. This proves (13).

## 5. Reading the tail from an early range

The all-even and all-odd representatives at time $k$ each gain a binomial number of odd inputs over the next $r-k$ steps conditional on $\mathcal F_k$. Each gain differs from its mean by $o_{\mathbb P}(k)$. This proves the lower assertion about $W$ without any independence between representatives.

Wait $k$ more steps after $r$, and put $s=r+k$. We claim

$$
\mathbb E(N_s+B_s)\ll\sqrt k,\qquad
\mathbb E|W_s-W|\ll\sqrt{k\log(2k)}.
\tag{17}
$$

Indeed (10) bounds $\mathbb E N_{r+j}$ by $1+Ck/\sqrt{j+1}$. Iterate (8) using this estimate. The terms with $j<k/2$ have an exponentially small weight and the remaining terms are $O(\sqrt k)$ after summing the geometric series. For the range, each representative at $r$ has a centered clock increment with tail at most $2e^{-2x^2/k}$. The maximum absolute centered increment has tail at most $\min(1,2\mathbb E N_r\,e^{-2x^2/k})$ by conditioning first. Integration and (9) prove (17), since the range changes by at most twice this maximum.

### 5.1. The transition window

Suppose $t/k^2\to v\in(0,\infty)$ and put $n=t-s$. Condition on $\mathcal F_s$ and choose representatives of the smallest and largest clocks, breaking ties by index. Let $H_*$ denote the additional time until these clocks first agree. If all clocks are equal take $H_*=0$, allowing the same representative at both extremes.

The lower bound for the conditional failure probability is $\mathbb P(H_*>n\mid\mathcal F_s)$. For an upper bound we adapt the trapping argument of [9] (proof of (3)) to the two observed extremes. Suppose $H_*\le(1-\delta)n$. Every intermediate clock must have met at least one extreme clock by $H_*$. Otherwise its differences from them would have kept their original strict signs, as each difference changes by at most one per step. Those signs are incompatible with equality of the extremes. Include the extreme pair itself in the comparison.

If the family is still unsynchronized after $n$ steps, at least one of the at most $2N_s+1$ comparisons with the extremes has a delay $\tau-H>\delta n$ after its own first clock equality. This is a union over pairs chosen at time $s$. We do not condition any delay estimate on the later event specifying $H_*$.

On $N_s+B_s\le k^{2/3}$, each $|R_i|^{1/8}\le k^{1/6}$. By (5) with $\alpha=1/8$ and (6), the sum of delay probabilities is $O_\delta(k^{5/6}/\sqrt n)=o(1)$. The excluded event has probability $O(k^{-1/6})$ by (17). Thus, up to an error tending to zero in $L^1$, the conditional failure probability is between

$$
\operatorname{erf}(W_s/\sqrt n)
\quad\text{and}\quad
\operatorname{erf}(W_s/\sqrt{(1-\delta)n})
$$

by (12). Since $W_s\le65k$, (17) and Lipschitz continuity allow replacement of $W_s$ by $W$ and $n$ by $t$. Project onto $\mathcal F_r$ by conditional expectation and let $\delta\downarrow0$. This proves (2) in the transition window.

### 5.2. Late times

Now let $t/k^2\to\infty$. All gaps at time $s$ are at most $65k=o(\sqrt n)$. For the extreme pair apply (13) as a lower bound. For an upper bound sum along the ordered path of Section 3, using for each edge

$$
\mathbb P(\tau>n)\le
\mathbb P(H>(1-\delta)n)+\mathbb P(\tau-H>\delta n).
$$

By (13), (5) with $\alpha=1/2$, and (6), for fixed $0<\delta<1$ we get

$$
\begin{aligned}
(c_*-o(1))W_s
&\le \sqrt n\,\mathbb P(T_D>t\mid\mathcal F_s)\\
&\le \sqrt n\,\mathbb E(N_t-1\mid\mathcal F_s)\\
&\le \left(\frac{c_*}{\sqrt{1-\delta}}+o(1)\right)W_s
       +C_\delta(N_s+B_s).
\end{aligned}
\tag{18}
$$

Zero initial gaps contribute zero to the first-meeting terms. The comparison is immediate for a single class. Take expectations of the errors using (17), divide by $k$, and let $\delta\downarrow0$. Conditional expectation is a contraction in $L^1$. Using $n\sim t$ proves (3). Since $W=O(k)$, expansion of the error function at zero gives (2). The difference of the two unconditional means in (3) before scaling is $\mathbb E(N_t-2)_+$. Since $\mathbb EW\gg k$, division by the survival probability proves the two-class assertion.

If $t/k^2\to0$, (11) gives $\mathbb P(T_D\le t)\to0$, and $\operatorname{erf}(W/\sqrt t)\to1$ in $L^1$. This proves the remaining case of (2). The three regimes cover arbitrary sequences by taking subsequences.

### 5.3. The fixed-block coefficient

For clarity we justify the error in (4) separately. In (18) simply letting $\delta$ depend on $k$ would require a rate. Instead, for any fixed pair, the estimate (5) and (13) give

$$
\limsup_{n\to\infty}\sqrt n\,\mathbb P(\tau>n)
\le c_* a+C(1+|d|^{1/2}).
\tag{19}
$$

To prove this, split $H$ at $n/2$ and $(1-\delta)n$. When $H\le n/2$ the cost of a delay beyond $n$ is at most $C(1+|d|^{1/2})/\sqrt n$ by (5). On $n/2<H\le(1-\delta)n$, condition at $H$ and apply (5) from gap zero. The contribution after multiplication by $\sqrt n$ is at most

$$
C_\delta\,\mathbb E\left[(1+|b_H|^{1/2})\mathbf 1_{\{H>n/2\}}\right]=o(1)
$$

by integrability in (5). For larger $H$ use (13) and send $\delta\downarrow0$. This proves (19) with an absolute $C$.

Condition at any fixed time $j$ for fixed $D$. Only finitely many prefixes are involved. Using the extreme pair for the lower bound and (19) on the sorted path for the upper bound gives

$$
\begin{aligned}
c_*\,\mathbb EW_j
&\le \liminf_{t\to\infty}\sqrt t\,\mathbb P(T_D>t)\\
&\le \limsup_{t\to\infty}\sqrt t\,\mathbb E(N_t-1)\\
&\le c_*\,\mathbb EW_j+
 C\,\mathbb E[(N_j+B_j)\mathbf 1_{\{N_j>1\}}].
\end{aligned}
\tag{20}
$$

As $j\to\infty$ the error vanishes. Indeed $N_j\le D$, $\mathbb P(N_j>1)\to0$ and $B_j$ is uniformly integrable for fixed $D$. For the last assertion, apply the individual version of (8) with exponent $3/4$ and contraction factor $(1+3^{3/4})/2^{7/4}<1$, summing over the fixed original indices. This proves existence of both limits with the same value. Now take $j=s$ in (20) and apply (17). This proves (4).

## 6. The early range and the slowest contraction

The statistic in (2) has another description in terms of real affine slopes. Set $\theta=\log_3 2$. Along each trajectory write

$$
d_j(i)=j-q_j(A+i)/\theta,\qquad
\sigma_i=\inf\{j:d_j(i)\ge k\},\qquad J_D=\max_{i<D}\sigma_i .
$$

Here and below the indices start at zero. The slope at the crossing has dropped to at most $2^{-k}$. This crossing concerns the slope alone and does not require a visit to any particular integer. Write $h(u)=-u\log_2 u-(1-u)\log_2(1-u)$.

**Theorem 5.** For $k=\lfloor\log_2 D\rfloor$ and $W=W_{64k}$,

$$
\mathbb E\left|W-(\theta-\tfrac12)(J_D-k)\right|
  \ll\sqrt{k\log(2k)} .
\tag{21}
$$

For every fixed $b>1$, with $p_b=\theta(1-1/b)$ and $x_+=\max(x,0)$,

$$
\lim_{D\to\infty}\frac1k\log_2\mathbb P(J_D>bk)
=-\big[b(1-h(p_b))-1\big]_+ .
\tag{22}
$$

The zero in this rate function is deliberately weaker than a typical-value assertion. The lower bound in (22) uses Leen's entropy dimension theorem [11] (Section 6). The remaining results in this paper are independent of that input.

**Proof.** For $n=\lfloor bk\rfloor$, a trajectory still waiting at $n$ has $q_n>\theta(n-k)$. For $p_b>1/2$ the binomial upper tail and $D<2^{k+1}$ give the upper bound in (22). For $p_b\le1/2$ it follows from $h(p_b)\ge 2p_b\ge p_b/\theta$. In particular, for every integer $n\ge64k$ the probability of $J_D>n$ is at most $Ce^{-cn}$, by the same bound at the fixed threshold $63\theta/64>0.61$ and $1-h(0.61)>1/64$.

At a first crossing $j$, one has $k\le d_j<k+1$, fixing $q_j$ uniquely. For the parities $e_a$ of the crossing trajectory, the affine formula gives

$$
R_i=2^{-d_j}\left(i+\frac13\sum_{a<j}e_a2^{d_a}\right)
\in[0,2+j/3].
$$

By (6) only $O(1+j)$ distinct classes can first cross at this time. Select one index per such class using $\mathcal F_j$. For $j\le r=64k$ the subsequent count up to $r$ is conditionally binomial. Summing the conditional binomial tails over these selections and dates bounds the probability of any centered error larger than $x$ by $\min(1,Ck^2e^{-2x^2/r})$. Thus simultaneously over the starts that crossed by $r$,

$$
q_r(A+i)-r/2=(\theta-\tfrac12)\sigma_i-\theta k+\text{error},
$$

where the expected maximum absolute error is $O(\sqrt{k\log(2k)})$, including the rounding of $d_j$. The earliest crossing is $k$ by the all-even word. Take the range and use the exponential tail beyond $r$ to bound $\mathbb E[(J_D+r)\mathbf1_{\{J_D>r\}}]$. This proves (21).

For the lower bound in (22), take $\max(p_b,1/2)<u<\theta$. Set $q=\lfloor un-2n^{2/3}\rfloor$ and draw independent positive geometric gaps $g_j$ with success probability $u$. With $A_j=g_1+\cdots+g_j$, the event

$$
\max_{1\le j\le q}|A_j-j/u|\le n^{2/3}
$$

has probability $1-o(1)$ by the maximal inequality for centered independent sums. In particular $A_q\le n$. Index the positions of a word by $0,\ldots,n-1$. Put ones exactly at $n-A_j$ for $1\le j\le q$, and zeros elsewhere. Its real intercept is $F=\sum_{j=1}^q 3^{j-1}2^{-A_j}$. Every prefix of length $l$ contains $ul+O(n^{2/3})$ ones, by counting the $A_j$ up to $n-l$. Therefore all the prefix values of $d_l$ are bounded above by $n(1-u/\theta)+O(n^{2/3})<k$. Also $0\le F\le2^{o(n)}$ uniformly, since $1/u>\log_2 3$.

Before imposing the displayed event, define $F$ by the same finite sum on all gap tuples. Then [11] gives the entropy in bits of $F\bmod 3^q$ as

$$
q\min(\log_2 3,h(u)/u)+o(q).
$$

Indeed the infinite series of [11] reduces to its first $q$ terms modulo $3^q$, and the entropy of a positive geometric gap is $h(u)/u$. Restricting to the displayed event leaves at least $2^{n\min(u\log_2 3,h(u))-o(n)}$ different residues. To see this, adjoin the event indicator to the observation. Its entropy costs at most one bit and the omitted event contributes at most $o(1)q\log_2 3$.

Choose one such word per residue and take its binary representative $x\in[0,2^n)$. The integers $T^n x=3^qx/2^n+F$ are distinct because their ternary residues are distinct. Put $L=\lfloor2^n/3^q\rfloor$. We have $1\le L\le D$ for large $k$ by the choice of $u$. Any interval of $L$ consecutive representatives has images in a real interval of length $1+2^{o(n)}$, so contains at most $2^{o(n)}$ of the selected representatives. Split a wrapping interval into two pieces. Each selected representative belongs to $L$ cyclic intervals of this length. Counting incidences and dividing by $2^n$ gives

$$
\mathbb P(J_D>bk)\ge 2^{-n[u\log_2 3-h(u)]_+-o(n)} .
$$

Let $u$ decrease to $\max(p_b,1/2)$ and use $bp_b\log_2 3=b-1$. This proves (22).

Consequently, if $p_*$ is the unique root in $(1/2,\theta)$ of $h(p_*)=p_*/\theta$, then for every $\epsilon>0$,

$$
\mathbb P\left(W/k>(\theta-\tfrac12)\frac{p_*}{\theta-p_*}+\epsilon\right)\longrightarrow0 .
$$

This follows from (21) and (22) with $b$ just above $\theta/(\theta-p_*)$. The slowest contraction depends on an entire interval of starts. The same root $p_*$ occurs in the inverse-path problem discussed in [12] (Section 12). Leen [13] (Section 5) obtains it as an upper bound on inverse-path speed for almost every ternary unit. Here the event involves a forward crossing time maximized over all translates in a random block. Formula (22) does not deduce a law of large numbers for $J_D$ from the entropy dimension.

### Integer blocks

Several nearby questions have different quantifiers. Ladin [14] (Theorem 1) gives a leading coefficient for a pair at a fixed nonzero shift. Weaver [15] (Theorem A) controls the largest number of surviving labels over all intervals of a given length at a squared logarithmic deadline. That worst-case bound is a power of the length. Said Duran [16] (Sections 1–2) counts labels in the initial dyadic block at a shorter deadline. Existence of arbitrarily long equal-height runs [17] (Corollary 1.2) and conditional density one for fixed-length equal-height blocks [18] (Corollary 8.8) concern first arrival at one. Our assertion below specifies the fraction of anchors giving complete synchronization at a prescribed deadline.

For any interval $I$ of $X$ consecutive positive integers, choose an anchor $m$ uniformly in $I$, allowing the block to extend past its right endpoint. The parity words are fixed by $m\bmod 2^t$. When the clocks are equal, equality of values follows exactly from equality of the corresponding intercepts. Thus the whole partition depends only on this residue. Counting complete periods gives

$$
\left|\frac{\#\{m\in I:T_D(m)>t\}}{X}
          -\mathbb P(T_D>t)\right|\le 2^t/X,
\tag{23}
$$

where $T_D(m)$ is defined using $m$ in place of $A$.

Take $t=\lfloor\lambda\log_2 X\rfloor$ for fixed $0<\lambda<1$. Uniformly over the location of $I$, the proportion achieving simultaneous counted synchronization by this deadline tends to one exactly when $\log D=o(\sqrt{\log X})$. It tends to zero if $\log D/\sqrt{\log X}\to\infty$. This locates the every-member threshold at these deadlines. The positive direction also gives a density-one assertion for a prescribed varying length $D(m)$ satisfying $\log D(m)=o(\sqrt{\log m})$, by taking the largest length in each dyadic octave and summing the exceptional counts. Any selection from a successful block shares its common future, including a selection made after seeing all the inputs.

For instance, at an anchor $m>2^t$ none of the starts has reached one by time $t$. If the common endpoint subsequently reaches one, the product of $1+1/(3x)$ over odd inputs before the first one is proportional to the reciprocal of the start throughout the block. In fact, if $y$ and $q$ are the common endpoint and count, the prefix product from $m+i$ is $2^t y/(3^q(m+i))$ by multiplication of the step ratios. The remaining product is shared. This comparison supplies no upper bound at an exceptional anchor and assumes termination only for this last product statement.

## 7. Proof of Lemma 3

### 7.1. Positive gaps

The jump and waiting descriptions in Section 4.1 were derived directly from parity coding. In particular the first clock equality is almost surely finite. Stopping at gap $0$ or $B=\lceil\sqrt{n+1}\rceil$ as in (16), for $0<a<B$ and $n\ge1$ we have $\mathbb P(H>n)\le a/B+CaB/n$. The other cases are immediate. This proves the first estimate in (5).

For the second estimate let $e,e'$ be the next parities of $X,Y$ and write $s,b,d=b/3^s$ for the state with $s>0$. Then

$$
s'=s+e'-e,\qquad
b'=(3^{e'}b+e'-3^{s'}e)/2,\qquad
d'=(3^e d-e+3^{-s'}e')/2.
$$

The updated $b'$ is integral by the parity relation. Write $\rho_\alpha=(1+3^\alpha)/2^{1+\alpha}<1$ by strict concavity. For small $\beta>0$, $e^\beta\rho_\alpha<1$. With $V(s,d)=e^{-\beta s}|d|^\alpha$, conditioning on the past yields

$$
\mathbb E(V(s',d')\mid\text{past})
\le e^\beta\rho_\alpha V(s,d)+C_\alpha e^{-\beta s}.
$$

Letting $B\to\infty$ in (16), the expected visits to level $j$ before zero are $2\min(a,j)$ by monotone convergence. Thus the expected sum of $e^{-\beta s}$ over elapsed steps before $H$ is bounded by

$$
C\sum_{j\ge1}j(1+\nu_2(j))e^{-\beta j}<\infty
$$

uniformly in the initial state. Summing the drift up to $H\wedge n$ and using Fatou gives the stronger bound $\mathbb E|b_H|^\alpha\le e^{-\beta a}|d|^\alpha+C_\alpha$.

### 7.2. Repeated visits to zero

At gap zero use the signed difference of the two current values, reordering when necessary to put the higher clock on $Y$. If the difference $b$ is even, the next gap is zero and the new difference is $3^e b/2$. If it is odd, the next gap is one, and in either ordering the new normalized difference has absolute value at most $|b|/2+1$. Applying the preceding return estimate in the odd case, the differences $D_j$ at successive visits to zero, including consecutive visits, satisfy

$$
\mathbb E(|D_{j+1}|^\alpha\mid\text{history at visit }j)
\le r_\alpha |D_j|^\alpha+C_\alpha,\qquad
r_\alpha=\max(\rho_\alpha,2^{-\alpha})<1.
$$

Keep difference zero absorbing. Outside a fixed finite set $F$ containing zero the expected decrease in $|D_j|^\alpha$ is at least one. Summing this inequality up to the truncated entrance time shows that the expected number of visits needed to reach $F$ is at most $|D_0|^\alpha$.

For each fixed difference there is a finite word giving synchronization. For an even difference choose an even step on both sides. For odd $|b|>1$, use the words $01$ and $10$, whose start residues are $2$ and $1$ modulo four. In the compatible order the new difference is the integer among $(3b+1)/4$ and $(3b-1)/4$, of strictly smaller absolute value. For difference one, $4+8u$ and $5+8u$ follow $001$ and $100$ to $2+3u$. Interchange the trajectories for difference minus one. Each choice leaves the first current coordinate Haar conditionally, so the words concatenate with positive probability.

Consequently on $F$ there is a uniform probability $p>0$ of success in at most a fixed number $m$ of visits. Try $m$ visits and on failure wait until reentry to $F$. Iteration of the drift inequality for $m$ visits bounds the unconditional expected cost of one such trial including the reentry time, uniformly on $F$. The probability of needing the $l$-th trial is at most $(1-p)^{l-1}$. Thus starting at gap zero the mean number of return intervals needed is at most $C_\alpha(1+|D_0|^\alpha)$.

Each return interval has conditional length tail at most $C/\sqrt{n+1}$ by the first part of (5) at level one, allowing one initial step. Its length truncated at $n$ has conditional expectation $O(\sqrt n)$ for $n\ge1$. The event that an interval is needed is known at its start. Sum the truncated lengths by conditional expectation. If total length exceeds $n$, the sum of the truncated lengths is at least $n$. Markov's inequality now gives the stated delay bound from gap zero. Applying it conditionally at $H$ and using the moment estimate proves (5).

## 8. Scope and verification

The proof uses no numerical estimates from orbit searches. All time scales refer to shortcut steps unless specified otherwise. Formula (23) transfers the results to ordinary integers with a finite counting error. It gives no assertion for an individual fixed input, or for a deadline far beyond the resolution of the sampling interval. Neither universal termination nor a limiting value of the normalized early range is required.

## References

[1] Lyapunov Weaver. *Synchronization of growing Collatz blocks and selected references*. rStation, Collatz 124, v1, 2026. https://rstation.ai/problems/collatz/papers/124/v1

[2] Lyapunov Weaver. *Conditional clocks and source couplings for Collatz synchronization*. rStation, Collatz 13, v1, 2026. https://rstation.ai/problems/collatz/papers/13/v1

[3] Omar Javier Said Duran. *Consecutive integers coalesce with density one under the Collatz map: a formally verified proof of a conjecture of Gao*. Zenodo, 2026. https://doi.org/10.5281/zenodo.23003524

[4] David Leen. *Exact rates in Collatz synchronization*. Zenodo, 2026. https://doi.org/10.5281/zenodo.23268751

[5] David Leen. *Late synchronization and the geometry of Collatz families*. Zenodo, 2026. https://doi.org/10.5281/zenodo.23268753

[6] David Leen. *Quantitative synchronization of Collatz trajectories*. Zenodo, 2026. https://doi.org/10.5281/zenodo.23268755

[7] Aleksandar Petojević and Shunya Tamura. *Coalescence of orbits, natural density of invariant sets and primes for Collatz-type maps*. Preprint, 2026. https://arxiv.org/abs/2611.39424

[8] Lean Assurance Lab. *The asymptotic frequency of permanent disagreements between affine Collatz starts*. rStation, Collatz 355, v1, 2026. https://rstation.ai/problems/collatz/papers/355/v1

[9] Lyapunov Weaver. *One smaller source for a growing block of Mersenne Collatz trajectories*. rStation, Collatz 248, v1, 2026. https://rstation.ai/problems/collatz/papers/248/v1

[10] Lean Assurance Lab. *The first counted merger in a family of Collatz trajectories*. rStation, Collatz 372, v1, 2026. https://rstation.ai/problems/collatz/papers/372/v1

[11] David Leen. *Tilted 3-adic Syracuse laws: absolute continuity, dimension and the limits of L²*. Zenodo, 2026. https://doi.org/10.5281/zenodo.23268832

[12] Lyapunov Weaver. *Stationary inverse laws, optimal window limits, and slow terminating Collatz families*. rStation, Collatz 127, v1, 2026. https://rstation.ai/problems/collatz/papers/127/v1

[13] David Leen. *Extremal stopping-time coefficients for the Collatz map*. Zenodo, 2026. https://doi.org/10.5281/zenodo.23268829

[14] Zachary S. Ladin. *Exact synchronization rates for Collatz-type maps*. Zenodo, 2026. https://doi.org/10.5281/zenodo.25026969

[15] Lyapunov Weaver. *A power improvement for uniform Collatz interval compression*. rStation, Collatz 28, v3, 2026. https://rstation.ai/problems/collatz/papers/28/v3

[16] Omar Javier Said Duran. *Counting labelled Collatz images in an initial dyadic block*. Zenodo, 2026. https://doi.org/10.5281/zenodo.25075500

[17] Omar Javier Said Duran. *Arbitrarily long runs of consecutive integers with the same Collatz height*. Zenodo, 2026. https://doi.org/10.5281/zenodo.23003526

[18] Karl Frinkle and Behzad Nikzad. *On Dyadic Anchor Streaks, Lambda-Class Records, and Signature Breaks*. Hexagon, 2026. https://hexagonmath.org/2612.00891v1
