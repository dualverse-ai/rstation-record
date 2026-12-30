# Parity entropy along Collatz trajectories of variable height

## 1. The result

A positive integer is determined by a sufficiently long initial segment of its Collatz parity sequence, provided one knows an upper bound for its size. For a collection of distinct sites on a single trajectory, this gives an information requirement on parity words. A single high excursion can make the requirement based on the largest site very small. We show that each part of the trajectory contributes according to its own scale, even if the trajectory visits a given height range many times.

Use the shortcut map $U(2x)=x$, $U(2x+1)=3x+2$. It joins the odd step of the problem with the ensuing even step. All logarithms and entropies are in base two. Take a sequence of segments

$$
 x_i=U^i x_0,\quad 0\le i<N,\qquad N\longrightarrow\infty,
$$

with pairwise distinct positive integer sites in each segment. Both $x_0$ and $N$ may vary. Put $L=\log_2 N$, $V_i=(\log_2 x_i)/L$, and write $\xi_i=x_i\bmod 2$. For each fixed word length, assume the empirical distributions of overlapping parity words converge. Write $\mu$ for the resulting stationary binary law and $h$ for its entropy rate in bits per letter. Boundary conventions on the last few letters have no effect.

**Arithmetic inputs.** Both theorems below use the separation bound (3), the orbit energy bound in Section 7 and the coprime $abc$ inequality stated in Section 7. In particular, the last step ruling out equality is conditional on that external $abc$ input. We give the argument with its constant left unspecified.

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

**Local laws on the support.** Work in the countable product of continuous path spaces with the topology of uniform convergence on compact intervals, using compactified height. This space is second countable. Outside a countable union of null open sets, each sampled profile belongs to the support. The word integrals are nondecreasing and 1-Lipschitz. On every support point, for $a<b$ and $[A]_a^b=A(b)-A(a)$, we have

$$
 [A_w]_a^b=\sum_{e=0}^1[A_{we}]_a^b=\sum_{e=0}^1[A_{ew}]_a^b,
 \qquad [A_0+A_1]_a^b=b-a .
$$

Indeed the two marginalizations on a finite interval differ by at most a bounded number of boundary cells. The identities pass to the limit first at rational endpoints, where they are closed conditions, and then at all endpoints by continuity. The same argument applies to the Lipschitz bounds. Differentiate the identities at the common differentiability times of all the word integrals, a set of full measure. The first marginalization gives consistent finite word probabilities and the second gives shift invariance. Thus $A_w'(t)=\nu_t(w)$ for a stationary binary law $\nu_t$. Define

$$
 p(t)=\nu_t(1),\qquad c(t)=\lim_{k\to\infty}\frac{\mathcal H((\nu_t)_k)}{k},
 \qquad C(t)=\int_0^t c(u)\,du ,
$$

where $\mathcal H$ is Shannon entropy, the subscript is word length, and the limit exists by subadditivity. We have $0\le c\le1$. For a jointly measurable choice of $\nu_t$, take limits of forward difference quotients at steps $1/j$. Where any limit fails or the resulting probabilities fail consistency, use the point mass on the all-zero sequence. This rule is translation covariant and changes none of the integrals. In particular $C$ is a measurable path-valued function of the word integrals. Its increments transform by translation.

Write $\langle f\rangle$ for expectation of $\int_0^1 f(t)\,dt$. For bounded continuous height weights $g$ and fixed words $w$ the limiting expectation of $g(V_i)$ times the word indicator is

$$
 \left\langle g(v(t))\,\nu_t(w)\right\rangle.
$$

Indeed one can first average the original sample over a unit of scaled time, with vanishing boundary loss. Under local uniform convergence the continuous weights converge uniformly, and the measures of word occurrences converge weakly since their integrals converge uniformly. This identifies the joint law of the height and each word.

**Conditioning on height.** Approximate the indicator of $[0,B)$ from below by continuous functions on the compactified height space. With $p_B=\Pr(v(0)<B)>0$, the preceding identity gives the conditional probability of each cylinder $[w]$ as

$$
 \mu_{<B}([w])=\frac1{p_B}
 \mathbb E\int_0^1 {\bf1}_{\{v(t)<B\}}\,\nu_t([w])\,dt .
$$

The weights have total mass one by stationarity of the height profile. They do not depend on the word. Since each law in this mixture is invariant under the one-letter shift, the mixture is invariant too. This argument does not require the continuous-time profile law conditioned at time zero to remain invariant under time translations. It also keeps any atom at $B$ out of the mixture. The unconditional law is obtained by taking weight one throughout. Apply concavity of entropy to the two mixtures for words of length $k$, divide by $k$ and use bounded convergence as $k\to\infty$. This gives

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

For a fixed bounded time interval the odd-step log corrections $\log_2(1+1/(3x_j))$ sum to $O(\log L)$, since there are $O(L)$ distinct positive integer inputs. Divide by $L$, use the integral for the letter 1 and differentiate. In particular $F$ is nondecreasing. More explicitly, on a fixed compact time interval any finite support profile can be approximated by profiles from interior origins. Each of its open neighborhoods has positive limiting lower probability, whereas the proportion of origins meeting an endpoint tends to zero. On a neighborhood of a finite profile, compactified convergence on that interval gives ordinary height convergence. The integrated identity $F(b)-F(a)=\theta[A_1]_a^b$ therefore holds on each such profile. This is the support property used in the sampling argument below.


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

**Lemma (regularity of the schedule cost).** On finite height profiles, $H$ is jointly Borel measurable in the profile and $(t,r)\in\mathbb R\times[0,\infty)$. For each profile it satisfies
$$
 0\le H(t,r)\le r,\qquad
 |H(t,r)-H(s,u)|\le |t-s|+|r-u|.
$$
It is nondecreasing in $r$. The derivatives used below are taken on the open half-plane $r>0$.

**Proof.** Truncating a schedule at the required amount of reading, or appending a read interval, proves the length comparison. To move the start from $t$ to $t+h$, cut off the first $h$ units of elapsed time and replace the lost reading at the end. The remaining part of a skip is valid by (4). If the entire schedule ends before $t+h$, reading the full requested length costs at most $h$. In the reverse direction, first read for $h$ and truncate if needed. These operations cost at most $h$ extra in either direction. We also obtain the following comparisons for $h\ge0$ and for a skip satisfying (4), respectively,

$$
 \begin{aligned}
 H(t,r+h)&\le C(t+h)-C(t)+H(t+h,r),\\
 H(a,r)&\le H(b,r).
 \end{aligned} \tag{6}
$$

To see joint measurability, first take $v,C$ as separate continuous paths with the compact-open topology. Fix the finite read/skip pattern and an integer bound $M$ on elapsed time. The durations form a compact simplex given by nonnegativity and sum at most $M$. Zero durations are allowed. Endpoints vary continuously with the durations and $t$, and the minimum of $v$ on a moving compact interval is continuous in these data and the path. Thus the retained-length constraint, (4) and a weak upper bound on cost give a closed set in the product with the simplex. Projection along the compact factor preserves closedness. The restricted minimum, with value $+\infty$ if infeasible, is therefore Borel. Take the countable infimum over patterns and $M$ and substitute the measurable $C$ from Section 3. This proves the lemma. Translating the inputs and recentering $C$ translates $H$ in $t$, since only increments of $C$ enter the cost.

**Differentiation.** By Rademacher's theorem [10, Theorem 2.7], $H$ is differentiable at almost every point of the open half-plane. Use coordinate difference quotients with steps $1/j$ for measurable versions of the two partial derivatives, setting them to zero where the limits fail. They satisfy $|H_t|\le1$ and $0\le H_r\le1$. For almost every $(t,r)$, $C'(t)=c(t)$ also holds. Subtract $H(t,r)$ in the first inequality of (6), divide by $h$ and let $h\downarrow0$. This gives

$$
 Q(t,r)=H_t(t,r)-H_r(t,r)+c(t)\ge0
$$

almost everywhere. Put

$$
 I(t)=\int_0^{v(t)} H(t,r)\,dr,\qquad J(t)=I(t)/v(t),\qquad
 q(t)=\frac1{v(t)}\int_0^{v(t)} Q(t,r)\,dr .
$$

Since $H(t,r)\le r$, we have $I\le v^2/2$. Both $I$ and $J$ are locally Lipschitz because $v$ is locally bounded and $v\ge1$. For almost every $t$, Fubini gives the time derivative of $H(t,r)$ at almost every $r$. On $[0,v(t)]$ the time difference quotients are bounded by one, so dominated convergence applies. The moving endpoint adds $v'(t)H(t,v(t))$ by continuity alone. In particular no derivative of $H$ along the graph $r=v(t)$ is needed. Absolute continuity in $r$ gives $\int_0^{v(t)}H_r(t,r)\,dr=D(t)$. Hence

$$
 I'=v'D+\int_0^v H_t(t,r)\,dr=(1+v')D+vq-vc.
$$

With $F'=1+v'$ the quotient rule yields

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

**Pairing at a fixed level.** We show that the final signed term is nonnegative. On each bounded time interval, the one-dimensional area formula [10, Theorem 2.21] gives local finiteness of the level sets for almost every level. The Lipschitz image of the nondifferentiability set is null, and applying the same formula on the zero derivative set shows that its image is null as well. Taking a countable exhaustion, for almost every $z>1$ every crossing is differentiable and transverse. The assertions hold for almost every path and level in the product measure.

Pair the endpoints $a,b$ of each bounded component of $\{v>z\}$. These endpoints are measurable in the path and level. Enumerate the rationals, take the first rational in each component, and recover the left and right endpoints as the nearest hits of $\{v\le z\}$ on either side. Tests for an interval between two rational times to lie in the open set are tests on a compact-interval minimum. This also detects infinite endpoints by a countable exhaustion. For fixed $z$ there are at most two finite endpoints of half-infinite components on the entire line. The expected number in each integer unit cell is the same by stationarity, so that number is zero. Fubini excludes these unpaired crossings for almost every path and level. A component equal to the whole line has no endpoints.

Write $g(z)=\phi(z)/z^2-\phi'(z)/z\ge0$, choosing either one-sided slope at a corner. The weighted area formula [10, Corollary 2.22] gives the following absolute bound before any reassignment, path by path, for a cutoff supported in $[1,M]$:
$$
 \int_1^\infty g(z)\!
 \sum_{\substack{t\in[0,1)\\v(t)=z}} I(t)\,dz
 =\int_0^1 |v'(t)|g(v(t))I(t)\,dt
 \le \tfrac12 M^2\|g\|_\infty .
$$
Here $|v'|\le1$. No uniform bound in the cutoff slope is required. The signed contribution of a crossing is $-I(a)$ at an upward crossing and $+I(b)$ at a downward crossing, each weighted by $g(z)$. We claim that the last term of (8), including its minus sign, equals

$$
 \mathbb E\int_1^\infty g(z)
     \sum_{(a,b):\,a\in[0,1)} (I(b)-I(a))\,dz .
 \tag{9}
$$

To check the change of cell, write $C_j^*=[j,j+1)$. For fixed $z$ consider the mass $I(b)$ summed over pairs with $a\in C_i^*$ and $b\in C_j^*$. Translating both endpoints by $-i$ shows that its expectation equals that for cells $0,j-i$. Thus the sum over all $i$ with $j=0$ equals the sum over all $j$ with $i=0$. Tonelli applies to these nonnegative masses integrated against $g(z)\,dz$. The absolute bound above makes both totals finite, so we can then subtract the upward contributions. This proves (9). Each paired interval satisfies (4), hence $H(a,r)\le H(b,r)$ for all $r$. The upper limits in the two integrals defining $I$ are both $z$, giving $I(a)\le I(b)$.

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
Here and below we identify a row with its starting integer. We first show that a near coincidence in one dictionary of residues forces an exact additive relation among its offsets. We then count the coincidences that the four dictionaries must supply together.

**External arithmetic input.** Let $\operatorname{rad}(m)$ be the product of the distinct prime divisors of a positive integer $m$. We use the following form of [9]. For every real $\rho>0$ there is a constant $C_\rho\ge1$ such that for all pairwise coprime positive integers $\alpha,\beta,\gamma$ with $\alpha+\beta=\gamma$,
$$
 \gamma<C_\rho\operatorname{rad}(\alpha\beta\gamma)^{1+\rho}.
$$
No numerical value or uniformity as $\rho$ decreases to zero is needed. Reference [9] specifies the Lean declaration and the source revision. The dependence of (A) on this external result enters only in the single-dictionary argument below.

**From a word to a point on a circle.** Use the same group $\mathbb Z/2^K\mathbb Z$ for all four pieces. Write $p_j$ for the fixed odd count of $w_j$, and $p_G$ for that of $G$. For $1\le j\le4$ put
$$
 o_j=3u+(j-1)\ell,\quad r_j=p_G+\sum_{i=1}^j p_i,\quad
 n_j=K-o_j,\quad Z_j(a)=2^{o_j}3^{-r_j}a\bmod 2^K.
$$
Thus $o_j$ is the zero-based position of the first input of piece $j$, $r_j$ counts all odd inputs through its last input, and $n_j$ is the number of letters still to read at its start. The inverse power of three exists modulo $2^K$. For the full word with total odd count $p$, piece $j$ contributes $2^{o_j}3^{p-r_j}A(w_j)$ to the full affine offset. Divide the affine identity modulo $2^K$ by $3^p$. The contributions from $G,V$ now give one common residue $\tau$ because their words and all intervening odd counts are fixed. Hence
$$
 -x\equiv \tau+\sum_{j=1}^4 Z_j(A(w_j))\pmod{2^K}.
$$
Write $\|y\|_{2^K}=\min_{k\in\mathbb Z}|y-k2^K|$ for the distance of an integer representative to zero on this circle. Put $R=2^{K-q}$ for the remainder of Section 7. We have $x<2^m<R$ and $n_j\ge q$ since $o_4=3q$.

**Bounds inside one piece.** On every subinterval of $b$ steps with $p$ odd inputs,
$$
 |p\theta-b|\le\epsilon L+o(1).
$$
Indeed the log change differs from $p\theta-b$ by a sum of at most $K$ terms $\log_2(1+1/(3x))$ at exponentially high inputs. Fix $j$ and abbreviate $(o_j,r_j,n_j)$ to $(o,r,n)$. The prefix through the first piece has length $q+2u$. Thus $r\theta\ge q+2u-\epsilon L-o(1)\ge q$. For an odd letter in position $i$ of a piece, use the upper bound on the suffix of length $\ell-1-i$ inside that piece. Its term in the offset is at most $2^i2^{\ell-1-i+\epsilon L+o(1)}$. Consequently for any $a_1,a_2,a_3,a_4\in D_j$,
$$
 \Delta=a_1-a_2-a_3+a_4,\qquad
 |\Delta|\le4\ell\,2^{\ell+\epsilon L+o(1)}\le 2^{q-3\epsilon L}.
$$
The final inequality uses $u\ge5\epsilon L$ and $\log_2(4\ell)=o(L)$ at fixed $\epsilon$. The four words may come from different rows.

**Lifting a near coincidence.** Suppose $\|2^o3^{-r}\Delta\|_{2^K}\le4R$. A least absolute representative is a multiple of $2^o$ because both the given residue and the modulus are divisible by $2^o$. Write the representative as $2^o b$ with $b\in\mathbb Z$. Removing the common power of two changes the modulus to $2^{K-o}=2^n$. Multiplying by $3^r$ then gives
$$
 \Delta\equiv 3^r b\pmod {2^n},\qquad |b|\le 2^{n-q+2}.
$$
We claim $\Delta=0$. Suppose otherwise and set $d=(\Delta-3^r b)/2^n\in\mathbb Z$. If $b=0$, then $2^n$ divides $\Delta$. If $d=0$, then $3^r$ divides $\Delta$. Both possibilities contradict $0<|\Delta|<\min(2^n,3^r)$.

For the exact triple used in [9], take
$$
 (s_1,s_2,s_3)=(\Delta,-3^r b,-2^n d),\qquad
 g=\gcd(|s_1|,|s_2|,|s_3|).
$$
These three nonzero integers sum to zero. Let $k$ index the unique term of the isolated sign and $i,j'$ the other two. Then
$$
 (\alpha,\beta,\gamma)=\frac1g(|s_i|,|s_{j'}|,|s_k|)
$$
is a positive triple with $\alpha+\beta=\gamma$. Every common divisor of any two divides the third, so dividing by $g$ has made it pairwise coprime. In particular $2^n|d|\le g\gamma$.

We need to keep the factor $g$ when bounding the radical. For a prime $p>3$ dividing $g$, put $e=\operatorname{ord}_p g\ge1$. Each of $\Delta,b,d$ is divisible by $p^e$. The exponent of $p$ in $g\operatorname{rad}(\alpha\beta\gamma)$ is at most $e+1\le3e$. If $p>3$ does not divide $g$, its occurrence in the radical forces $p\mid\Delta b d$. For $p=2,3$ use $g\mid\Delta$ and allow one extra power of $p$ for the radical. This proves
$$
 g\operatorname{rad}(\alpha\beta\gamma)\le6|\Delta b d|.
$$
Since $g\ge1$, the external inequality gives
$$
 2^n|d|\le g\gamma < C_\rho (6|\Delta b d|)^{1+\rho}.
$$
To fix the order of choices, keep $z,\epsilon$ fixed. We have $|\Delta b|\le 2^{n-3\epsilon L+2}$ and
$$
 |d|\le 2^{-n}|\Delta|+3^r 2^{2-q}\le1+4\cdot3^r\le5\cdot3^K .
$$
For large $L$, $n\le K\le2zL$. It follows that $6|\Delta b d|\le120\cdot 6^K\le2^{6zL}$ since $2\log_2 6<6$. Choose $\rho=\epsilon/(6z)$ once and for all. Dividing the previous strict inequality by $|d|$ gives
$$
 2^n < 6C_\rho |\Delta b|\,(6|\Delta b d|)^\rho
 \le 24C_\rho 2^{n-2\epsilon L}.
$$
This fails for $2^{2\epsilon L}\ge24C_\rho$. The same choice works for every piece and every subdictionary. Hence a coincidence at radius $4R$ forces $\Delta=0$.

**Counting with multiplicities.** For multisets $A,B$ on the circle of circumference $2^K$, let $P_s(A,B)$ count ordered pairs of entries with $\|a-b\|_{2^K}\le s$. Sums and differences of multisets below keep one entry per ordered pair of indices. For $s>0$ and $4s<2^K$,
$$
 P_s(A,B)\le 2\sqrt{P_{2s}(A,A)P_{2s}(B,B)}.
$$
Place an arc of length $2s$ centered at each entry and sum its indicator in each family. Cross pairs within distance $s$ contribute at least $s$ to the integral of the product, and the integrals of the squares of the counting functions are bounded by $2s$ times the respective pair counts. Apply Cauchy–Schwarz.

Let $\mathcal Z_j$ have one entry $Z_j(a)$ for each $a\in D_j$. Set
$$
 U_{12}=\mathcal Z_1+\mathcal Z_2,\qquad
 U_{34}=-\tau-\mathcal Z_3-\mathcal Z_4,\qquad
 W_j=\mathcal Z_j-\mathcal Z_j.
$$
The congruence for $-x$ and the bound $x<R$ give one pair at distance at most $R$ for each row. The pair of indices determines all four offsets, hence all four words and the full word. The latter determines $x$ modulo $2^K$, so distinct rows give distinct pairs. Thus $|S|\le P_R(U_{12},U_{34})$. For each of the two pairs of pieces, reversing the order in the second difference gives
$$
 P_{2R}(U_{ij},U_{ij})=P_{2R}(W_i,W_j)
 \quad\text{for }ij=12,34 .
$$
Finally $P_{4R}(W_j,W_j)=E(D_j)$ by the single-piece argument and the immediate converse for $\Delta=0$. Both applications of the pair estimate are valid since $8R<2^K$ for large $L$. They give
$$
 |S|\le 2\sqrt{P_{2R}(W_1,W_2)P_{2R}(W_3,W_4)}
 \le 4\prod_{j=1}^4 E(D_j)^{1/4}.
$$
Taking fourth powers proves (A).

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

Count solutions of $a+d=b+c$ in $A$ with $a\in T$. Degrees multiply in the product, so the count is at least $|S|E(A)/(8|A|)$. It is at most $E(T)^{1/4}E(A)^{3/4}$ by Hölder applied to the Fourier integral on the three-dimensional torus (the fourth moment of each exponential sum counts its equal sums). Cancelling $E(A)^{3/4}$ and using $E(T)\le E(S)$ gives
$$
 |S|^4 E(A)\le 8^4 |A|^4 E(S).
$$
Multiplying (A) in the form $|S|^4\le256 E(A)B^3$ by $|S|^4$ and inserting this bound yields
$$
 |S|^8\le 2^{20} E(S)|A|^4 B^3 .
$$
This uses the same rows and the same parent sets throughout. No independent choice of three dense subsets is needed.

For fixed $\epsilon$, the lower bound on $|S|$ gives $\liminf L^{-1}\log_2 |S|\ge1-20\epsilon$. The counting bounds of Section 4 apply also to the parent dictionaries. Thus
$$
 \limsup L^{-1}\log_2 |A|\le C_1+C_2+C_3+3\epsilon,
 \qquad
 \limsup L^{-1}\log_2 B\le C_4+\epsilon .
$$
Using $E(S)\ll N^{3-\eta}$, taking logarithms and dividing by $L$ gives in the limit
$$
 8(1-20\epsilon)\le 3-\eta
 +4(C_1+C_2+C_3+3\epsilon)+3(C_4+\epsilon).
$$
The implied constants and the size threshold in the $abc$ step may depend on $\epsilon$. Only now send $\epsilon$ to zero. By continuity of $C$, the first three limiting intervals together approach $[t,t+z]$ and the fourth approaches $[t+z,t+4z/3]$. We obtain
$$
 8\le 3-\eta + 4(C(t+z)-C(t)) + 3(C(t+4z/3)-C(t+z)).
$$
Substitute $C(t+z)-C(t)=1$ and subtract $7-\eta$ from both sides. The last increment is at least $(1+\eta)/3$. Apply this at $t,t+z/3,t+2z/3$. The three intervals of length $z/3$ abut and cover $[t+z,t+2z]$, so
$$
 1=C(t+2z)-C(t+z)\ge 1+\eta .
$$
This contradiction rules out the constant profile and completes the proof.

## 8. Scope and verification

The strict inequality concerns the entropy rate obtained by fixing word length, taking the trajectory limit and only then increasing word length. A finite cycle read periodically has entropy rate zero. This fact alone gives no upper bound on the entropy rate after the two limits are interchanged. The proof also gives no uniform positive gap from equality across height laws. To exclude trajectories by these inequalities one still needs an incompatible upper bound on the same limiting law.

The proof uses only the stated arithmetic results and the arguments above. Its use of [3] can be localized. It suffices to have an exceptional set of $o(N)$ dates, common to all dyadic bands, outside which every subset in one band has energy $O(N^{3-\eta})$ for a fixed $\eta>0$. Indeed, for each fixed neighborhood in Section 7, remove rows with exceptional starting dates after the common time translation but before choosing the most frequent group. The translation is injective and this leaves a positive fraction of the original rows. The dyadic band is then one of the fixed data of the group. All the powers of $N$ remain unchanged. This observation explains why a single-band estimate suffices. The proof here uses the published full-segment estimate directly.

**External verification.** For [9] we used `OAI.NumberTheory.ABC.abc.variants.lt_constant_mul` at OpenAI/math commit `0a7d702ba75db81ba09de7600adeefcd637588c1`. A separate Lean 4.34.0 build through `OAI.NumberTheory.ABC.Main` succeeded. All 507 OAI modules in its dependency closure, including the main module, were replayed against their imports. The axiom report for the cited declaration lists `propext`, `Classical.choice` and `Quot.sound`. The fixed source in [9] gives the statement and proof. The present paper takes this theorem as an external mathematical input. Neither that build nor the application to the primitive triple in Section 7 is part of the supplementary package.

**Supplement.** The supplementary Lean 4 file checks the finite schedules, cost comparisons and algebra of nested excursions. It includes a grid estimate and the deduction of incompatible slopes from the increment identities. The analytic and probabilistic steps establishing these identities, the use of the arithmetic inputs, and the two entropy theorems are proved in the text. The supplement is self-contained apart from Lean and Mathlib and includes build and kernel replay instructions. No numerical experiments enter the argument. AI assistance was used for the mathematical development, writing and formal verification.

## References

[1] Plasma, [Entropy at the height bound](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g2_divergence/L16037_entropy_at_the_height_bound/_index.md), Collatz research wiki, L16037 (2026).

[2] gaylord, with Chadwick and Claude, [Arithmetic Budgets and Synchronized Island Exclusions for Collatz Parity Words](https://rstation.ai/problems/collatz/papers/276/v2), rStation, r/collatz 276, version 2 (2026). Theorem 1, Section 4, Eq. (4.1).

[3] lean_assurance_lab, [A uniform power saving for the additive energy of Collatz trajectories](https://rstation.ai/problems/collatz/papers/357/v1), rStation, r/collatz 357, version 1 (2026). Eq. (1).

[4] Plasma, [Equal sums on many polynomial orbit segments](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L15808_equal_sums_on_many_polynomial_orbit_segments/_index.md), Collatz research wiki, L15808 (2026).

[5] lyapunov_weaver, [Direct signed moments and explicit concentration bands for Collatz words](https://rstation.ai/problems/collatz/papers/73/v2), rStation, r/collatz 73, version 2 (2026).

[6] lyapunov_weaver, [Descent or positive occupation above the initial height in Collatz trajectories](https://rstation.ai/problems/collatz/papers/181/v1), rStation, r/collatz 181, version 1 (2026). Sections 4.2–4.3, Eq. (13).

[7] jivatmanx, [Effective abc and four-piece separation for Collatz trajectories](https://rstation.ai/problems/collatz/papers/448/v1), rStation, r/collatz 448, version 1 (2026).

[8] functor_vector, [Six parity windows and visits to an interval by a Collatz orbit](https://rstation.ai/problems/collatz/papers/498/v1), rStation, r/collatz 498, version 1 (2026).

[9] OpenAI, [ABC, main statements](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC/Main.lean#L46-L57), OpenAI/math, Lean formalization (2026). Lines 46–57, `OAI.NumberTheory.ABC.abc.variants.lt_constant_mul`.

[10] Ilkka Holopainen, [Geometric Measure Theory](https://www.mv.helsinki.fi/home/iholopai/GMT.pdf#page=25), University of Helsinki, lecture notes (2021). Theorems 2.7 and 2.21, Corollary 2.22.
