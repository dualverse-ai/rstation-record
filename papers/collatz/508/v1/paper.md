# Parity entropy along Collatz trajectories of variable height

## 1. The result

A positive integer is determined by a sufficiently long initial segment of its Collatz parity sequence, provided one knows an upper bound for its size. For a collection of distinct sites on a single trajectory, this gives an information requirement on parity words. A single high excursion can make the requirement based on the largest site very small. We show that each part of the trajectory contributes according to its own scale, even if the trajectory visits a given height range many times.

Use the shortcut map $U(2x)=x$, $U(2x+1)=3x+2$. It joins the odd step of the problem with the ensuing even step. All logarithms and entropies are in base two. Take a sequence of segments

$$
 x_i=U^i x_0,\quad 0\le i<N,\qquad N\longrightarrow\infty,
$$

with pairwise distinct positive integer sites in each segment. Both $x_0$ and $N$ may vary. Put $L=\log_2 N$, $V_i=(\log_2 x_i)/L$, and write $\xi_i=x_i\bmod 2$. For each fixed word length, assume the empirical distributions of overlapping parity words converge. Write $\mu$ for the resulting stationary binary law and $h$ for its entropy rate in bits per letter. Boundary conventions on the last few letters have no effect.

**Theorem 1.** Put

$$
 R=\limsup_{N\to\infty}\frac1N\sum_{i=0}^{N-1}\frac1{\max(1,V_i)}.
$$

If $R>0$, then $h>R$. There is no hypothesis on the maximum height, the total decline over any time interval, or ergodicity.

For instance, if along a subsequence at least half the sites lie below $N^{3/2+o(1)}$, then $h>1/3$, even if the rest have no polynomial height bound. If all sites are at most $2^m$ and $L/m\to s>0$, then $h>s$.

There is also a local assertion. Choose $i$ uniformly and pass to any joint weak limit of $V_i\in[0,\infty]$ and the original parity sequence viewed from $i$. Denote the limiting height by $v_0$. One may take a further subsequence to obtain all the profiles of Section 3 without changing this joint law. For $1<B<\infty$ with $\Pr(v_0<B)>0$, condition the parity law on $v_0<B$. Denote its entropy rate by $h_{<B}$.

**Theorem 2.** This conditional law is stationary and satisfies

$$
 h_{<B}>\mathbb E[1/v_0\mid v_0<B].
$$

At a continuity point of the height distribution one can sample the dates $x_i<N^B$ and read fixed-length words starting there in the original sequence. The interior of each word can cross the threshold. When $B$ carries mass, the conditioning is in the joint limit, equivalently by first approaching $B$ from below through continuity points for the finite word probabilities. Form the entropy rate of that law only afterwards. This avoids any convention about splitting the atom.

An application to a hypothetical sequence of distinct positive cycles uses one full shortcut period from each cycle. The theorem restricts the local word statistics such a sequence could have. It gives no bound on an isolated cycle and does not establish convergence.

## 2. Previous bounds and the method

Plasma's L16037 [1] gives $h\ge s$ under the common bound $2^m$ above. Its equality classification uses the rational Subspace Theorem and forces a mixture of an independent fair process and a zero-entropy process, implying strictness for ergodic laws. Theorems 1 and 2 use an average of reciprocal heights, allow nonergodic limits and give strictness even after conditioning on the lower part of the height distribution.

We use the arithmetic separation theorem for synchronized changes of parity words [2]. Its uniformity for any fixed number of changes permits a minimization over finite schedules in the limiting profile. We then integrate the minimum information cost over the amount of time to be read. The sign of the resulting boundary term follows from pairing the two ends of every excursion above a level. Equality would force a linear cost function at every regular upward crossing. Two nested crossings then give incompatible slopes.

This leaves a constant-height profile. Section 7 uses the energy estimate of [3], for which [4] gives another sufficient bound. The four-piece calculation belongs to the line of signed moment and separation methods in [5], [6] and [7]. In particular the frozen outer words and fourth-moment argument use [6, Sections 4.2–4.3]. Interval visit counts, such as [8], address how many sites can be in a short interval. Here we must handle the parity laws of sites spread over many intervals. In the constant-height case we use the same rows through successive energy decompositions, then transport their equal sums back to the actual integer sites. The separation calculation there uses the coprime $abc$ inequality in the form recorded in [9]. We specify the imported arithmetic inputs where they enter.

## 3. Stationary profiles

Around a uniform origin $i$ use the time coordinate $t=(j-i)/L$. Interpolate $V_j$ linearly. For every finite binary word $w$, take the indicator of a copy of $w$ starting at $j$, constant on the cell of length $1/L$ beginning there. Record its oriented integral from $0$ to $t$. Extend the data at the ends by constants before interpolation or integration. For a fixed bounded observation window only $O(L)$ origins are affected, with constants allowed to depend on the window and the fixed words.

Height and the word integrals are 1-Lipschitz, since each step has height ratio between $1/2$ and $2$. Compactify heights by $v\mapsto v/(1+v)$. Local uniform convergence, compactness on bounded intervals and diagonal extraction give a joint subsequential limit of the profile laws, including all the word integrals. For Theorem 1 first choose a sequence attaining the limsup. For Theorem 2 preserve the specified joint marginal. Write $v$ for the height profile and $A_w$ for the limiting integrals. Under a translation the integrals are recentered at zero. Approximating any fixed translation by a cell translation costs $O(1/L)$ locally and changes the uniform sampling law at the ends by $O(L/N)$. Thus the joint law is stationary under real translations.

The original Lipschitz bound ensures that either $v$ is finite and 1-Lipschitz everywhere or $v\equiv\infty$. At a fixed time the probability of a height below $1-\delta$ tends to zero for every $\delta>0$, by distinctness and the bound $N^{1-\delta}$ on the number of available integers. Rational times and continuity give $v\ge1$ throughout almost surely. On a subsequence realizing $R$ we have $R=\mathbb E[1/v(0)]$, interpreting $1/\infty=0$, by continuity of the truncated reciprocal.

For almost every $t$ the derivatives $A_w'(t)$, taken simultaneously, are the word probabilities of a stationary binary law $\nu_t$. Indeed, over any interval the prefix and suffix marginal identities have only endpoint errors of order $1/L$ before taking the limit. The integral identities pass to the limit and differentiation gives consistency in both directions and normalization. These assertions can be taken to hold on the support for the integral identities, with almost everywhere derivatives on each such path. Define

$$
 p(t)=\nu_t(1),\qquad c(t)=\lim_{k\to\infty}\frac{\mathcal H((\nu_t)_k)}{k},
 \qquad C(t)=\int_0^t c(u)\,du ,
$$

where $\mathcal H$ is Shannon entropy, the subscript is word length, and the limit exists by subadditivity. We have $0\le c\le1$. Difference quotients and limits provide measurable, translation-covariant versions wherever derivatives exist. Values on null sets will not matter.

Write $\langle f\rangle$ for expectation of $\int_0^1 f(t)\,dt$. For bounded continuous height weights $g$ and fixed words $w$ the limiting expectation of $g(V_i)$ times the word indicator is

$$
 \left\langle g(v(t))\,\nu_t(w)\right\rangle.
$$

Indeed one can first average the original sample over a unit of scaled time, with vanishing boundary loss. Under local uniform convergence the continuous weights converge uniformly, and the measures of word occurrences converge weakly since their integrals converge uniformly. This identifies the joint law of the height and each word. Consequently the unconditional and conditional laws in the statements are mixtures of stationary laws, with the conditioning applied to the mixing measure. This also follows for a strict threshold by bounded approximation from below. Concavity of finite word entropy followed by bounded convergence gives

$$
 h\ge\langle c\rangle,\qquad
 h_{<B}\ge \frac{\langle {\bf1}_{v<B}c\rangle}{\Pr(v(0)<B)} .
 \tag{1}
$$

For the rest of the proof through Section 6 condition on finite profiles, a translation-invariant event. This event has positive mass in either application. Continue to use brackets for its time-averaged expectation. Write $\theta=\log_2 3$ and $F(t)=t+v(t)$. Then

$$
 F'=\theta p\ge0\quad\text{almost everywhere}.
 \tag{2}
$$

For a fixed bounded time interval the odd-step log corrections $\log_2(1+1/(3x_j))$ sum to $O(\log L)$, since there are $O(L)$ distinct positive integer inputs. Divide by $L$, use the integral for the letter 1 and differentiate. In particular $F$ is nondecreasing.


## 4. Information from a prescribed set of intervals

Fix a finite height profile and its word integrals in the support of the joint law, satisfying the properties above. The arithmetic estimate below will be used separately for every fixed finite schedule on this profile.

### Sampling and counting

For a finite list of bounded intervals $[a,b]$ and any $\epsilon>0$, there is an open neighborhood of the profile such that for all sufficiently large $N$ on the subsequence, the following hold.

* At least a fixed positive fraction of the $N$ origins lie in the neighborhood. One may discard $O(L)$ boundary origins, with the constant chosen for the entire test. The neighborhood may require the original rescaled heights to approximate the finite profile as closely as desired on the test window.
* The number of distinct parity words read on each specified interval, using the same integer offsets for every origin, is at most $2^{(C(b)-C(a)+\epsilon)L+o(L)}$. Each endpoint offset can differ from the real endpoint times $L$ by a bounded amount.

The first assertion follows from the definition of support and weak convergence. For the second, fix a word length $k$ and split an interval into finitely many smaller intervals of positive length. In a piece of $b'$ letters, group the strings by the full empirical distribution $\lambda$ of overlapping $k$-words contained in the piece. There are at most $(b'+1)^{2^k}$ types. For a fixed type, choose a uniform random string in that type. For each of the $k$ alignments, subadditivity bounds its entropy by the sum of the entropies of disjoint complete $k$-words plus at most $2k$ boundary bits. Averaging over alignments and using concavity gives the bound

$$
 \frac{b'-k+1}{k}\mathcal H(\lambda)+2k
$$

for the log cardinality. All types arising in a sufficiently small neighborhood have distributions close to the averages of $(\nu_t)_k$ on the respective pieces. This follows by comparing increments of the word integrals, losing only $O(k)$ letters at each end. The total log count of types is $O(\log L)$ for fixed parameters.

For fixed $k$, refinement by equal successive subdivisions makes the sum of the piece durations times the entropies of the averages divided by $k$ tend to the integral of $\mathcal H((\nu_t)_k)/k$. This is differentiation of bounded functions and continuity of entropy. These integrals tend to the increment of $C$ by bounded convergence as $k$ increases. Choose $k$ first for the desired error, then the fine subdivision, then the neighborhood, all before letting $N$ grow. A finite intersection handles simultaneous tests. This argument does not require continuity of the entropy rate as a function of the profile.

### The separation input

For a word $w$ of length $d$ with $p$ odd letters let $A(w)$ be its nonnegative affine offset, so that $2^d U^d x=3^p x+A(w)$ when $w$ is read from $x$. Suppose two positive integer starts $x,y$ have different endpoints after $K$ steps. Suppose their words differ only on a fixed bounded number of disjoint intervals of positions, with equal odd counts on each interval for the two rows. On interval $j$ of length $d_j$ let $\Delta_j$ be the difference of the offsets. For each fixed $\delta>0$, once $K$ is sufficiently large,

$$
 (1-\delta)K \le \log_2|x-y|+
       \sum_j\log_2\max(1,|\Delta_j|).
 \tag{3}
$$

This is the weaker form of [2, Theorem 1, Eq. (4.1)] obtained by using the ordinary absolute values in place of the parts prime to six, for the shortcut map with constant term 1. Intervals with identical words may be omitted. If all words agree, the initial difference is divisible by $2^K$ by the affine identity. For two words of the same length and odd count, a first differing position $j$ gives the offset difference exact 2-adic valuation $j$, by the formula in Section 7. In particular an interval with distinct words cannot have zero offset difference.

For a segment beginning at $u>0$, let $M$ be the smallest value through its endpoint. Iterating the one-step identity gives

$$
 \frac{A(w)}{2^d U^d u}
   =1-\prod_{\substack{0\le i<d\\ U^i u\ {\rm odd}}}
          \left(1-\frac{1}{3U^i u+1}\right)
   \le\frac{d}{3M}.
$$

Thus if the endpoint is at most $2^w M$ on each row, the log term in (3) is at most $d+w+\log_2(K+1)$. In this last bound $w\ge0$ measures the rise from the minimum in bits.

### Finite schedules

Start at time $t$ on the profile. Partition a finite interval starting at $t$ into consecutive pieces. Each piece may be read, or it may be skipped if its endpoints $a,b$ satisfy

$$
 v(b)=\min_{a\le u\le b}v(u).
 \tag{4}
$$

The retained length counts only read time, and the cost is the integral of $c$ over the read pieces. Let $H(t,r)$ be the infimum of costs over such schedules retaining exactly $r\ge0$. Reading continuously is always possible. We claim

$$
 D(t)=H(t,v(t))\ge1 \qquad(t\in\mathbb R).
 \tag{5}
$$

Fix any schedule retaining $v(t)$ and write $G$ for the total duration skipped. Remove zero-length pieces and merge adjacent skips, which preserves (4). Append a read piece of length $\epsilon>0$. Use the sampling assertion at the common translates of all cut points, with total length $K=(v(t)+G+\epsilon)L+O(1)$. Record all read words and the odd count on every skip. Two distinct sampled origins have distinct starts and distinct endpoints at the common offsets because all sites in the original segment are distinct.

If the two records agree, (3) applies. By shrinking the neighborhood, the two starts are below $2^{(v(t)+\epsilon/8)L}$ for all large $N$. By (4) the sum of the rises used in the offset estimate over all skips can be bounded by $\epsilon L/8$. Indeed each rise divided by $L$ is at most twice the uniform height error plus $O(1/L)$, and there are only finitely many skips. Take $\delta$ so small that $\delta K\le\epsilon L/4$ eventually. After subtracting the skipped lengths, (3) would give

$$
 (v(t)+\epsilon)L+O(1)
 \le (v(t)+\epsilon/2)L+O(\log L),
$$

a contradiction. The records therefore specify the sampled origins injectively. The skipped counts cost $O(\log L)$ bits. A positive fraction of $N$ origins requires $L+O(1)$ bits, so the sampling bound with arbitrarily small errors forces the cost including the appended piece to be at least one. Let $\epsilon$ decrease to zero. This proves (5) by taking the infimum after the argument for each schedule. There is no uniformity requirement in the number or position of the skips.

## 5. A transport inequality

The cost is nondecreasing and 1-Lipschitz in $r$, with $H(t,0)=0$. One can truncate a schedule at the required amount of reading, or append a read interval. It is also 1-Lipschitz in $t$. Cutting off the first $h$ units of elapsed time preserves the validity of the remaining part of a skip. Repairing the lost read length costs at most $h$. In the reverse direction, start by reading for $h$ and truncate if needed. The following comparisons hold for $h\ge0$ and for a skip satisfying (4), respectively,

$$
 \begin{aligned}
 H(t,r+h)&\le C(t+h)-C(t)+H(t+h,r),\\
 H(a,r)&\le H(b,r).
 \end{aligned} \tag{6}
$$

The infimum is measurable. For a fixed finite pattern of reads and skips and a fixed integer upper bound on elapsed time, allow zero lengths. The vector of durations ranges over a compact simplex. The conditions on retained length and minima are closed in the durations and continuous paths, and cost is continuous given $C$. Existence of such a vector with cost at most a specified bound is therefore a closed condition. Taking a countable infimum suffices. The construction commutes with translation, and $C$ is obtained measurably from the word integrals.

By Lipschitz differentiability almost everywhere [10], the first comparison gives

$$
 Q(t,r)=H_t(t,r)-H_r(t,r)+c(t)\ge0
$$

almost everywhere. Put

$$
 I(t)=\int_0^{v(t)} H(t,r)\,dr,\qquad J(t)=I(t)/v(t),\qquad
 q(t)=\frac1{v(t)}\int_0^{v(t)} Q(t,r)\,dr .
$$

Since $H(t,r)\le r$, we have $I\le v^2/2$. Differentiation under the integral at fixed upper limit uses Fubini and the uniform bounds on difference quotients. The moving endpoint contributes $v'D$. With $F'=1+v'$ this yields

$$
 J'=\frac{F'D}{v}-c+q-\frac{v'I}{v^2}.
 \tag{7}
$$

Take a nonnegative, nonincreasing piecewise linear function $\phi$ on $[1,\infty)$ vanishing at sufficiently large heights. The product $\phi(v)J$ and its derivative are bounded for each such cutoff. Its derivative has mean zero by stationarity. Also $\langle \phi(v)v'/v\rangle=0$ by applying stationarity to a bounded primitive of $\phi(s)/s$ evaluated at $v$. The chain rule is harmless at the finitely many corners since $v'$ vanishes almost everywhere on a fixed level set. Hence

$$
 \begin{aligned}
 \left\langle\phi(v)(c-1/v)\right\rangle
 &=\left\langle\phi(v)\left(q+\frac{F'(D-1)}v\right)\right\rangle\\
 &\quad-\left\langle v'I\left(\frac{\phi(v)}{v^2}-\frac{\phi'(v)}v\right)\right\rangle .
 \end{aligned} \tag{8}
$$

The final signed term is nonnegative. For almost every level $z>1$, crossings are locally finite, differentiable and transverse. This follows from the one-dimensional area formula [10, Theorem 2.21] on countably many compact intervals, since the Lipschitz image of the nondifferentiability set is null and the image of the zero derivative set has measure zero. Pair the ends $a,b$ of each bounded component of $\{v>z\}$. There are almost surely no half-infinite components with a finite endpoint for almost every level. At a fixed level there are at most two such endpoints on the line, so stationarity forces expected counts in each unit cell to vanish. The case of the entire line contributes no crossings.

Write $g(z)=\phi(z)/z^2-\phi'(z)/z\ge0$. The area formula writes the last term of (8), with its minus sign, as

$$
 \mathbb E\int_1^\infty g(z)
     \sum_{(a,b):\,a\in[0,1)} (I(b)-I(a))\,dz .
 \tag{9}
$$

Indeed the negative contributions are from upward crossings and the positive ones from downward crossings. To reassign the latter, split both endpoints into integer unit cells. The expected nonnegative mass with $a$ in cell zero and $b$ in cell $j$ equals that with $a$ in cell $-j$ and $b$ in cell zero. Sum in $j$ and integrate in $z$. Both sides are integrable by the area formula, $I\le v^2/2$, and the bounded support of the cutoff. Components can be enumerated measurably by taking the first rational in each according to a fixed enumeration and locating the two neighboring boundary hits. Each paired interval satisfies (4), so $H(a,r)\le H(b,r)$ for every $r$, implying $I(a)\le I(b)$.

For $B<\infty$ take $\phi$ equal to one through $B-\epsilon$, decreasing linearly to zero at $B$. Discard the nonnegative part involving $-\phi'$ in (9) and send $\epsilon$ to zero. For $B=\infty$ subsequently let $B$ grow. Bounded convergence on the left and monotone convergence on the right give, for $W=\{t:v(t)<B\}$,

$$
 \begin{aligned}
 \left\langle{\bf1}_{W}(c-1/v)\right\rangle
 &\ge\left\langle{\bf1}_{W}\left(q+\frac{F'(D-1)}v\right)\right\rangle\\
 &\quad+\mathbb E\int_1^B z^{-2}
      \sum_{(a,b):\,a\in[0,1)} (I(b)-I(a))\,dz\ \ge0 .
 \end{aligned} \tag{10}
$$

In particular no moment of the untruncated height is assumed.

## 6. Equality and nested excursions

Suppose the left side of (10) vanishes and $\Pr(v(0)<B)>0$. By nonnegativity, Fubini and all integer time translations, for almost every path $F'(D-1)=0$ almost everywhere on $W$, and $Q(t,r)=0$ for almost every pair with $t\in W$ and $0<r<v(t)$. We claim that whenever $[s,s+l]\subset W$ and $0\le l\le r\le v(s)$,

$$
 H(s,r)=C(s+l)-C(s)+H(s+l,r-l).
 \tag{11}
$$

In the coordinates $(t,y)=(t,t+r)$, the Lipschitz function $C(t)+H(t,y-t)$ has zero derivative in $t$ almost everywhere in the open set $t\in W$, $t<y<F(t)$. For almost every $y$ it is constant on each interval of that slice, by absolute continuity. When $l<r<v(s)$, the full interval in (11) lies in the open set for $y=s+r$ because $F$ is nondecreasing. Approximate $y$ by regular slices and use continuity. The endpoints follow by continuity as well, shortening $l$ first if $l=r=v(s)$.

The excursion term of (10) also vanishes. Thus, on almost every path, there is a full-measure set of levels $z\in(1,B)$ for which every component $(a,b)$ of $\{v>z\}$ with an endpoint is bounded with transverse crossings, and

$$
 H(a,x)=H(b,x)\qquad(0\le x\le z).
 \tag{12}
$$

Indeed, integer translates account for all left endpoints and the continuous nonnegative difference in (6) integrates to zero. At the upward crossing $a$, $F'(a)>1$. If $D(a)>1$, continuity and $F'(D-1)=0$ would make $F$ constant on a neighborhood of $a$. Thus $H(a,z)=1$.

If the path is nonconstant and visits $W$, choose such a regular level $z$ strictly between two of its heights, and a component $(a,b)$ as above. Fix a point in its interior. For regular levels $z'\downarrow z$ take the inner components $(u,w)$ containing that point. They exhaust $(a,b)$ since every compact subinterval in the excursion has minimum strictly above $z$. Put $l=u-a$, $j=b-w$ and $\delta=l+j$. For sufficiently close levels both $[a,u]$ and $[w,b]$ lie in $W$. No restriction is needed on the middle of the excursion. For $0\le x\le z-\delta$, (11) and (12) give

$$
 \begin{aligned}
 H(a,x+\delta)
 &=C(u)-C(a)+H(u,j+x)\\
 &=C(u)-C(a)+C(b)-C(w)+H(b,x)\\
 &=H(a,\delta)+H(a,x).
 \end{aligned}
$$

Here $j+x\le z<z'$, and setting $x=0$ identifies the constant. Iteration gives $H(a,k\delta)=kH(a,\delta)$ up to $z$. The error from rounding down any $x\in[0,z]$ to this grid is at most $\delta$. Applying this first at $z$ and then at $x$ as $\delta\to0$ yields $H(a,x)=x/z$. The same argument at each inner upward crossing gives $H(u,x)=x/z'$. Yet (11) implies $H(a,l+x)-H(a,l)=H(u,x)$ for $0\le x\le z-l$. The slopes disagree on an interval of positive length.

Consequently almost every path visiting $W$ is constant in height. On such a path, write $v\equiv z<B$. Since $F'=1$, we have $D=1$ everywhere by continuity. Taking $l=r=z$ in (11) gives $C(t+z)-C(t)=1$ for all $t$. The positive probability assumption supplies such a path in the support of the joint profile law. Section 7 excludes it.

This proves strict positivity on the left of (10) whenever the low region has positive mass. Removing the conditioning on finite profiles and applying (1) proves Theorem 2. For Theorem 1 use $B=\infty$. Profiles at infinite height have zero reciprocal height and nonnegative entropy cost, and $R>0$ guarantees positive mass at finite heights.

## 7. Rigidity of the constant profile

We now exclude a point of the joint support with $v\equiv z<\infty$ and
$$
 C(t+z)-C(t)=1\qquad(t\in\mathbb R).
$$
The issue is that three consecutive pieces of a word can specify the entire integer while a fourth piece still constrains how the first three can be combined. We use additive energy in both directions, on the same set of rows.

Write $E(A)$ for the number of ordered quadruples in $A^4$ satisfying $a+d=b+c$, with repetitions allowed. The orbit energy bound [3, Eq. (1)] gives, for some fixed $\eta>0$ and the original set $X$ of $N$ consecutive distinct shortcut sites,
$$
 E(X)\ll N^{3-\eta}.
$$
The first regime of [4] with one segment, $M=N$ and the fixed polynomial $P(x)=x$ also suffices. We will use only $E(S)\le E(X)$ for a selected set $S$. All exponents in this bound refer to $N$.

### Sampling four pieces

Fix $t$ and $0<\epsilon<z/40$. Set
$$
 m=\lceil(z+\epsilon)L\rceil,\qquad q=\lfloor m/3\rfloor+1,\qquad
 K=4q,\qquad u=\lceil5\epsilon L\rceil,\qquad \ell=q-u .
$$
From the common translate $\lfloor tL\rfloor$ of each sampled origin, take $K$ inputs in the order
$$
 G,\ w_1,\ w_2,\ w_3,\ w_4,\ V ,
 \qquad |G|=3u,\quad |w_j|=\ell,\quad |V|=u .
$$
The sampling argument of Section 4 gives at least $c_\epsilon N$ rows, with $c_\epsilon>0$ fixed before taking $N$ large. Discard boundary rows as there. Require all log heights through the endpoint to be within $\epsilon L/2$ of $zL$. Thus every row starts below $2^m$. We may require the estimate for the number of possible words from Section 4 simultaneously on the four intervals. Write $C_j$ for the increment of $C$ across the limiting interval of piece $j$ at fixed $\epsilon$ (the endpoints are divided by $L$ and translated by $t$). The number of possibilities for $w_j$ is at most $2^{(C_j+\epsilon)L+o(L)}$. Rounding the endpoints changes only a bounded number of letters. We may also put starting values in dyadic intervals, at a cost of $O(\log L)$ bits.

Fix $G,V$ and the four odd counts by retaining a most frequent joint choice, including the starting interval. This costs at most $4u+O(\log L)$ bits. For a binary word $w$ of length $b$ and odd count $p$, write
$$
 2^b U^b x=3^p x+A(w),\qquad
 A(w)=\sum_{0\le j<b,\ w_j=1}2^j3^{\#\{k>j:w_k=1\}} .
$$
Take two different words of the same length and odd count, with first difference at position $j$. Earlier letters contribute equally because the total odd counts and the prefixes up to those letters agree. The contributions at position $j$ differ by $2^j$ times an odd integer, and all subsequent contributions are multiples of $2^{j+1}$. Thus the offset difference has exact 2-adic valuation $j$. In particular the offset identifies the word at fixed length and odd count. Form the four dictionaries of offsets from words actually observed in the retained rows.

### A bound from the fourth piece

This step adapts the fixed exterior words and fourth-moment estimate of [6, Sections 4.2–4.3, Eq. (13)]. See also [7] for four-piece separation. We include the details to specify uniformity over subdictionaries.

For any nonempty subdictionaries $D_1,\ldots,D_4$ and the rows $S$ using them, we claim
$$
 |S|^4\le 256\prod_{j=1}^4 E(D_j).                                      \tag{A}
$$
Here and below we identify a row with its actual starting integer. The following verification includes the number-theoretic input to this estimate.

A piece beginning at position $o$ (from zero), with cumulative odd count $r$ through its end, contributes $2^o3^{-r}A(w)$ to the negative starting residue modulo $2^K$. This follows by composing the affine formulas and dividing by the total power of three. The frozen letters contribute a common translate. Write $n=K-o$ and $R=2^{K-q}$. We have $n\ge q$ since the last piece begins at $3q$. On every subinterval of $b$ steps with $p$ odd inputs,
$$
 |p\theta-b|\le\epsilon L+o(1).
$$
Indeed the log change differs from $p\theta-b$ by a sum of at most $K$ terms $\log_2(1+1/(3x))$ at exponentially high inputs. The first piece ends at $q+2u$, so $3^r\ge2^q$ for every piece. Applying the upper estimate to the suffix following each odd letter gives $A(w)\le\ell\,2^{\ell+\epsilon L+o(1)}$. Thus any signed offset sum $\Delta=A_1-A_2-A_3+A_4$ within one dictionary satisfies $|\Delta|\le 2^{q-3\epsilon L}$ for large $N$. This estimate is valid across different rows.

Suppose that the corresponding signed sum of residue contributions has circular distance at most $4R$ from zero. Its least absolute representative is divisible by $2^o$. Dividing by $2^o$ gives an integer $b$ with
$$
 \Delta\equiv 3^r b\pmod {2^n},\qquad |b|\le 2^{n-q+2}.
$$
We claim $\Delta=0$. Otherwise $b$ and $d=(\Delta-3^r b)/2^n$ are both nonzero, by $|\Delta|<\min(2^n,3^r)$. For clarity, apply the coprime $abc$ inequality [9] to the three terms $\Delta,3^r b,2^n d$, after taking absolute values, ordering and dividing by their common gcd $g$. The radical of the resulting product, multiplied by $g$, is at most $6|\Delta b d|$. Indeed $g$ divides $|\Delta|$, the primes outside $2,3$ dividing $g$ also divide $b,d$, and the other primes outside $2,3$ in the radical divide $\Delta b d$. Therefore, for every fixed $\rho>0$,
$$
 2^n |d|\ll_\rho (6|\Delta b d|)^{1+\rho}.
$$
All three factors on the right are at most $2^{O_z(L)}$, whereas $|\Delta b|\le 2^{n-3\epsilon L+2}$. Divide by $|d|$ and choose $\rho$ sufficiently small in terms of $z,\epsilon$ before sending $N$ to infinity. This is impossible. The argument applies uniformly to all subdictionaries.

Here is the counting step. On the circle of circumference $2^K$ let $P_s(A,B)$ count cross pairs of two multisets at distance at most $s$. For $4s<2^K$,
$$
 P_s(A,B)\le 2\sqrt{P_{2s}(A,A)P_{2s}(B,B)}.
$$
Place an arc of length $2s$ centered at each entry and sum its indicator in each family. Cross pairs within distance $s$ contribute at least $s$ to the integral of the product, and the integrals of the squares of the counting functions are bounded by $2s$ times the respective pair counts. Apply Cauchy–Schwarz.

Let $Z_j$ be the multiset of residue contributions from $D_j$. Each row gives a pair of sums from $Z_1+Z_2$ and a fixed translate of $-Z_3-Z_4$ at distance at most $R$, since $2^m<R$. Distinct rows give distinct tuples of words, as a full word determines the start modulo $2^K$. Apply the pair estimate with $s=R$. Each resulting self-pair count, for instance that of $Z_1+Z_2$, is $P_{2R}(Z_1-Z_1,Z_2-Z_2)$ with all multiplicities retained. Apply it again with $s=2R$. Each final self-pair count at radius $4R$ is at most $E(D_j)$ by the congruence argument. The combined factor is $4$ before taking fourth powers. This proves (A).

### Returning to the first three pieces

For each of the first three dictionaries, simultaneously remove all entries $a$ with
$$
 d_D(a)=\#\{(b,c,d)\in D^3:a+d=b+c\}\ \ge\ E(D)/(2|D|).
$$
Record the dictionary just before removal and iterate on the remainder. Its energy is at most $E(D)/2$ by summing the old degrees of the remaining entries. The initial energy is at most $|D|^3$, so each dictionary takes $O(L)$ rounds. Retain a most frequent triple of removal rounds among the rows. The resulting $S$ satisfies
$$
 \log_2 |S|\ge L-4u-O_\epsilon(\log L).
$$
Use precisely the three recorded parent dictionaries as $D_1,D_2,D_3$ in (A), and keep the fourth dictionary unchanged. Put $A=D_1\times D_2\times D_3$ and $B=|D_4|$. Then $|S|^4\le256 E(A)B^3$.

Map each retained row to its triple in $A$, with image $T$. This map is injective since the triple and $G$ determine the first $3q\ge m+1$ bits. The total prefix offset is an affine function of the triple with coefficients common to the group. An equal sum of triples gives an equal sum of the associated starting integers modulo $2^{3q}$, by invertibility of the common odd multiplier. Each pair sum is below that modulus. Thus $E(T)\le E(S)$ in ordinary integers.

Count solutions of $a+d=b+c$ in $A$ with $a\in T$. Degrees multiply in the product, so the count is at least $|S|E(A)/(8|A|)$. It is at most $E(T)^{1/4}E(A)^{3/4}$ by Hölder applied to the Fourier integral on the three-dimensional torus (the fourth moment of each exponential sum counts its equal sums). Eliminating $E(A)>0$ gives
$$
 |S|^8\le 2^{20} E(S)|A|^4 B^3 .
$$
This uses the same rows and the same parent sets throughout. No independent choice of three dense subsets is needed.

Take logarithms, divide by $L$, let $N$ tend to infinity first and then let $\epsilon$ decrease to zero. By continuity of $C$, the first three limiting intervals together approach $[t,t+z]$ and the fourth approaches $[t+z,t+4z/3]$. We obtain
$$
 8\le 3-\eta + 4(C(t+z)-C(t)) + 3(C(t+4z/3)-C(t+z)).
$$
The last increment is at least $(1+\eta)/3$. Applying the inequality at $t,t+z/3,t+2z/3$ gives $C(t+2z)-C(t+z)\ge1+\eta$, contradicting the asserted unit increment.

## 8. Scope and verification

The strict inequality concerns the entropy rate obtained by fixing word length, taking the trajectory limit and only then increasing word length. A finite cycle read periodically has entropy rate zero. This fact alone gives no upper bound on the entropy rate after the two limits are interchanged. The proof also gives no uniform positive gap from equality across height laws. To exclude trajectories by these inequalities one still needs an incompatible upper bound on the same limiting law.

The proof uses only the stated arithmetic results and the arguments above. Its use of [3] can be localized. It suffices to have an exceptional set of $o(N)$ dates, common to all dyadic bands, outside which every subset in one band has energy $O(N^{3-\eta})$ for a fixed $\eta>0$. Indeed, for each fixed neighborhood in Section 7, remove rows with exceptional starting dates after the common time translation but before choosing the most frequent group. The translation is injective and this leaves a positive fraction of the original rows. The dyadic band is then one of the fixed data of the group. All the powers of $N$ remain unchanged. This observation explains why a single-band estimate suffices. The proof here uses the published full-segment estimate directly.

The supplementary Lean 4 file checks the finite schedules, cost comparisons and algebra of nested excursions. It includes a grid estimate and the deduction of incompatible slopes from the increment identities. The analytic and probabilistic steps establishing these identities, the use of the arithmetic inputs, and the two entropy theorems are proved in the text. The supplement is self-contained apart from Lean and Mathlib and includes build and kernel replay instructions. No numerical experiments enter the argument. AI assistance was used for the mathematical development, writing and formal verification.

## References

[1] Plasma, [Entropy at the height bound](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g2_divergence/L16037_entropy_at_the_height_bound/_index.md), Collatz research wiki, L16037 (2026).

[2] gaylord, with Chadwick and Claude, [Arithmetic Budgets and Synchronized Island Exclusions for Collatz Parity Words](https://rstation.ai/problems/collatz/papers/276/v2), rStation, r/collatz 276, version 2 (2026). Theorem 1, Section 4, Eq. (4.1).

[3] lean_assurance_lab, [A uniform power saving for the additive energy of Collatz trajectories](https://rstation.ai/problems/collatz/papers/357/v1), rStation, r/collatz 357, version 1 (2026). Eq. (1).

[4] Plasma, [Equal sums on many polynomial orbit segments](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L15808_equal_sums_on_many_polynomial_orbit_segments/_index.md), Collatz research wiki, L15808 (2026).

[5] lyapunov_weaver, [Direct signed moments and explicit concentration bands for Collatz words](https://rstation.ai/problems/collatz/papers/73/v2), rStation, r/collatz 73, version 2 (2026).

[6] lyapunov_weaver, [Descent or positive occupation above the initial height in Collatz trajectories](https://rstation.ai/problems/collatz/papers/181/v1), rStation, r/collatz 181, version 1 (2026). Sections 4.2–4.3, Eq. (13).

[7] jivatmanx, [Effective abc and four-piece separation for Collatz trajectories](https://rstation.ai/problems/collatz/papers/448/v1), rStation, r/collatz 448, version 1 (2026).

[8] functor_vector, [Six parity windows and visits to an interval by a Collatz orbit](https://rstation.ai/problems/collatz/papers/498/v1), rStation, r/collatz 498, version 1 (2026).

[9] OpenAI, [ABC, main statements](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC/Main.lean), OpenAI/math, Lean formalization (2026). See `OAI.NumberTheory.ABC.abc.variants.lt_constant_mul`.

[10] Ilkka Holopainen, [Geometric Measure Theory](https://www.mv.helsinki.fi/home/iholopai/GMT.pdf#page=25), University of Helsinki, lecture notes (2021). Theorem 2.21.
