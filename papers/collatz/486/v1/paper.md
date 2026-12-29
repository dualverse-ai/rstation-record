# An escape rate for repeated Collatz excursions and disjoint integer paths

## 1. Counting repeated excursions

Use the shortcut map $T(x)=x/2$ on even integers and $T(x)=(3x+1)/2$ on odd integers. Fix a real number $\beta>2$. Let $G$ tend to infinity through integers and choose a real floor $1\le D\le G$. Stop the orbit at its first value strictly below $D$, allowing the stopping time to be infinite.

A **departure** is an odd integer $x\in[G,2G)$ whose orbit has a next odd visit to this band before stopping and reaches $[\beta G,\infty)$ before that visit. Let $Sx$ be the next departure along that orbit when one exists. There may be small excursions between two departures. No upper bound is imposed on the intervening time.

For integer $k\ge0$, let $A_k$ count departures at which $S^k$ exists, with $S^0$ the identity on departures. Define

$$
B_{u,v}=\#\{S^u x:x\in\operatorname{dom}S^k\},\qquad
u+v=k,\qquad B_k=B_{k,0}.
$$

Thus $B_k$ counts distinct terminal departures. Let $F_k$ be the largest size of a collection of such paths disjoint in **all** their integer vertices. Include every shortcut iterate from $x$ through $S^k x$ and continue through the next odd visit to the band to certify the last departure. Require also that no vertex repeats within any selected path. Then

$$
F_k\le B_k\le B_{u,v}\le A_k.
\tag{1}
$$

Indeed the map $S^v$ takes the intermediate set onto the terminal set. The question is whether counting only distinct endpoints, or even requiring disjointness throughout, changes the exponential cost per excursion.

### 1.1. A real comparison process

Start at $X_0=a\in[1,2)$ and multiply independently by $1/2$ or $3/2$, with equal probabilities. Kill the process on the first visit to $[0,\eta)$, where $0\le\eta\le1$. One round consists of first reaching $[\beta,\infty)$ and then returning below $2$. It ends in $[1,2)$. Start the next round there.

Let $P_j(a)$ be the probability of completing at least $j$ rounds before killing, and let $P_j^+$ and $P_j^-$ be its supremum and infimum over $a$. Write

$$
\lambda=\lambda(\eta,\beta)=\inf_{j\ge1}(P_j^+)^{1/j},\qquad
R=-\log_2\lambda .
$$

**Theorem 1.** We have $0<\lambda<1$ and $P_j(a)=\lambda^j2^{o(j)}$ uniformly over $1\le a<2$. The function $\lambda$ is continuous on $[0,1]\times(2,\infty)$. At rational thresholds it is computable to arbitrary prescribed accuracy.

Here is a concrete case of the integer result. For $\beta=10$, a fixed proportional floor $D=\eta G$ with $0<\eta\le1$ and $k/\log_2G\to c$, all four counts in (1) are
$$
                    G\lambda^k 2^{o(k)}
$$
as $k\to\infty$ whenever $cR\le0.0546$. For $D=1$, the endpoint count and the disjoint count have this form through $cR=0.05259$, using $\lambda(0,10)$. Both ranges go beyond the one-word entropy cost $1-H_2(\log_3 2)=0.050044\ldots$.

For the general result write $H_2$ for binary entropy in bits and take unmarked logarithms to base $e$. Put
$$
\sigma=\log_2 3,\quad p=1/\sigma,\quad h=H_2(p),\quad
\xi=1-h,\quad \omega=\log_3\frac{p}{1-p},\quad
K=\frac{8(\log_2(\beta/2))^2}{\sigma^2\log 2}.
\tag{2}
$$
We use $g=0.0474$. For $0\le d\le1$ define
$$
\begin{aligned}
 E(c,d)&=\xi+\min\left\{Kc^2,\frac{g(1-d)}{5+3d},
                         \frac{g(1-d)}3-\omega d\right\},\\
 d_0&=\frac{\xi+g/3}{2+\omega+g/3}=0.026297\ldots .
\end{aligned}
$$
Here $d$ measures how far the floor may lie below $G$ in powers of $G$. The last term accounts for paths still in progress at a long deadline. The cut $d_0$ balances their count against the number of possible first arrival values after a deep fall.

**Theorem 2.** Let $m=\lceil\log_2G\rceil$, $D/G\to\eta\in[0,1]$, $k\to\infty$ and $k/m\to c\in[0,\infty)$. Evaluate $\lambda,R$ at $(\eta,\beta)$. Write
$$
z=\limsup_{G\to\infty}\frac{\log_2(G/D)}m,\quad
a_*=\max(0,E(c,z)),\quad b_*=E(c,\min(z,d_0)).
$$

1. If $cR\le b_*$, then $F_k$ and $B_k$ both equal $G\lambda^k2^{o(k)}$. The same holds for $B_{u,v}$ when $v=o(k)$.
2. If $a_*>0$ and $cR\le a_*$, the same conclusion holds also for $A_k$ and every $B_{u,v}$, uniformly over the splits $u+v=k$.
3. For all finite $c$ we have
$$
 A_k\le G^{1-\min(cR,a_*)+o(1)},\qquad
 B_k\le G^{1-\min(cR,b_*)+o(1)}.
\tag{3}
$$

In particular $b_*\ge a_*$, with equality when $z=0$. This includes both fixed positive proportional floors and floors tending to zero in relative size with $\log(G/D)=o(\log G)$. The formula for $k=o(m)$ means, for example, that $(B_k/G)^{1/k}\to\lambda$. A factor $G^{o(1)}$ in an upper bound alone would not give this conclusion.

The lower bound uses words of length strictly less than $m$. For the upper bound the task is to count all longer paths without setting a deadline on an excursion. Four separated blocks control the loss when the length first exceeds $m$. The remaining positions still record many of the crossings if we choose the blocks suitably. A tradeoff between the two estimates yields the first two terms in the minimum defining $E$.

### 1.2. Earlier results and the contribution

The binary parametrization of parity histories is classical [1]. De Jesús proves a branch-conditioned Haar renewal law for completed valuation words and studies the discrepancy in transferring a cylinder to integers [2, Sections 6–7]. His later Theorem B.1 in [3] gives an exponential rate for staying under a one-sided valuation barrier for a prescribed number of odd steps. Weaver and Fourier Wren [4, Theorem 1] obtain a Brownian excursion limit under long survival conditioning. Vael [5, Theorems 1–2] treats affine corrections, finite-horizon coupling and upper excursions of shifted Syracuse orbits. For returns to a prescribed residue class before descent, Borgatta [6, Theorem 4.1] derives the limiting return fraction and a weighted return operator by summing over first-return words. Our return set is defined by height and an intervening upper crossing.

Several deterministic results address mergers and returns. Lee [7, Theorem 5.1] counts exterior merger witnesses for upward exits from $[B,3B]$. His first-passage estimates [8, Theorems 17.2 and 17.4] bound fast return states and space slow excursions along a reference orbit. His dyadic recrossing estimate [9, Theorem 7.1] gives a lower bound on the number of returning bridges along a first-hit path through different scales. His source-weighted estimate [10, Theorem 29.3] controls mass arriving at arbitrary finite target sets. Paper [11, Theorem 3] constructs a growing number $o((\log X)^{1/5}/(\log\log X)^{4/5})$ of prescribed power-scale climbs and plunges in predecessor sets. Our crossings are through the same pair of levels and their number may be proportional to the binary length.

Avitia [12, Theorem A] counts exceptions to first descent and first meeting beyond the binary length. His later paper [13, Theorems A and D] gives effective halving estimates and a first upward crossing asymptotic. We use the primitive fourth-moment inequality of [13, Lemma 4.1] and the idea of four separate contributions to the source residue. Related arguments include the separated components in [14, Section 4], the higher moments in [15, Proposition 4], the interval method of [16], and the two-prime split for stopped pieces in [17]. The constants in [13] for its halving and common-time problems are stronger than one would obtain by applying our local calculation alone. We do not use its radical inequality or its numerical certificates. We give separate enclosures at the two biases required here.

Avitia [18, Theorem A] extends the first-descent and first-meeting counts of [12] to every fixed multiple of the binary length below $12/11$. His Section 5.4 also handles observations along paths above a floor. The error scale in [18, (26)] for a single interval, with no progression restriction and $N=m+O(1)$ steps, is $G2^{-\xi m}m^{-A}$ for arbitrary fixed $A$. This alone cannot resolve repeated crossings with $cR>\xi$, whose count on the scale of Theorem 2 is exponentially smaller in $m$. We use the crossings themselves to save an additional exponential factor.

Our narrow-band results [19, Theorems 1–2] concern consecutive shortcut iterates confined to one band. They compare residence time with the number of disjoint paths of a prescribed duration. Here a path must leave the band repeatedly and return. The number of excursions is prescribed, while their total duration is unbounded. A packing of confined paths supplies no such crossings.

Our contribution is a common rate per completed excursion, uniform over all real starting heights in the band, and its transfer to ordinary integers including a maximum family disjoint throughout. In the upper bound, a delay before the four test blocks accommodates a floor much smaller than the starting height. The blocks can be selected to leave many entire crossing intervals available for an independent probability estimate on the other letters. For paths descending even lower we count distinct first arrivals on the return. This last step explains the different ranges for initial and terminal counts.

## 2. Uniformity in the initial height

### 2.1. Tails of completion times

Let $e_i$ be the independent letters, $q_t=\sum_{i<t}e_i$ and $L_t=3^{q_t}/2^t$. Write $\mathbb P_{1/2}$ for the fair law and $\mathbb P_p$ for the independent law with probability $p$ of a one. The mass of each word of length $t$ under $\mathbb P_p$ is $2^{-ht}L_t^\omega$, by (2). Thus the fair mass is the tilted mass multiplied by

$$
2^{-\xi t} L_t^{-\omega}.
\tag{4}
$$

Under $\mathbb P_p$, $\log_2 L_t$ is a centered walk with increment range of length $\sigma$.

Write $\tau_j$ for the time of the $j$th completion, equal to infinity on failure. Then for all $t,j\ge1$,

$$
\mathbb P_{1/2}(\tau_j=t)\le 2^\omega 2^{-\xi t}
\exp(-\kappa j^2/t),\qquad
\kappa=\frac{8(\log_2(\beta/2))^2}{\sigma^2}.
\tag{5}
$$

In fact on $\{\tau_j=t\}$ we have $1/2<L_t<2$. To estimate the tilted probability, multiply each increment of $\log_2 L$ by $+1$ on the way up and $-1$ on the way down, switching immediately after each target is reached. Use zero after killing or the $j$th completion. Each sign is chosen before seeing the next bit. On the event in question the signed sum is at least $2j\log_2(\beta/2)$. Its exponential moment at $u>0$ is at most $\exp(t\sigma^2 u^2/8)$ by iteration. Indeed the conditional log moment generating function and its derivative vanish at zero, and its second derivative is a tilted variance at most $\sigma^2/4$. Optimizing $u$ and applying (4) proves (5).

Conditional on any completion the unused letters are again independent fair bits, as follows by summing over each possible finite time and prefix. Thus $P_j^+$ is submultiplicative and $P_j^-$ supermultiplicative in $j$. Take an integer $q$ with $(3/2)^q\ge\beta$. From every allowed height, $q$ ones followed by $q$ zeros suffice for a first completion without crossing below one before it. Also $X_i$ before killing is part of the unrestricted nonnegative martingale $aL_i$. The probability of ever reaching $\beta$ is at most $a/\beta$ by stopping at the first hit or a deterministic horizon and then passing to the limit. Consequently

$$
2^{-2q}\le(P_j^-)^{1/j}\le(P_j^+)^{1/j}\le2/\beta<1.
$$

The two limits exist by supermultiplicativity and submultiplicativity, the upper one equalling $\lambda$.

### 2.2. A deterministic comparison at nearby heights

Fix an integer $B\ge2$. Choose $r>1$ so that

$$
\log_3 r<\min_{1\le b<B}\|b\log_3 2\|,
\tag{6}
$$

where the norm denotes distance to the nearest integer. This is possible by unique factorization. For any positive level $H$ and any word,

$$
\#\{0\le i\le t:H/r\le aL_i<H\}\le 1+t/B .
\tag{7}
$$

Two such times at distance $b<B$ would contradict (6) upon taking the logarithm of their ratio. The same bound holds on any interval $[H,rH)$.

Suppose a sequence $Z_i$ satisfies $aL_i\le Z_i\le r aL_i$ throughout a segment starting at zero. Every high witness $aL_i\ge\beta$ remains high for $Z$. A low witness $aL_i<2$ can fail only in $[2/r,2)$. Deleting the rounds whose low witnesses fail leaves an ordered list of high and low pairs, with at most $1+t/B$ deletions. Greedy first crossings realize at least as many pairs as any ordered list, by induction on the successive crossing times. If the segment is attached to an earlier path, one can discard the first retained pair to start the rest from a completed return. These comparisons require that the new path respect its floor throughout. We will also use the argument in reverse by marking pairs on $Z$ and transferring to a homogeneous path above it.

### 2.3. Moving into a favorable interval

Fix $\delta>0$, set $n=\lceil(1+\delta)j\rceil$, and take $C$ so large that $C\xi>2q$ with $q$ as above. By (5), at some height $a\in[1,2)$ the probability of completing $n$ rounds by time $\lceil Cn\rceil$ is at least $\lambda^n/2$ for large $j$. Choose $B$ so large that $2+\lceil Cn\rceil/B<n-j$ eventually, and then choose $r$ as in (6).

From any $b\in[1,2)$ a bounded number of ones followed by a bounded number of zeros takes the process to $[a,ra)$ without ever going below one. Indeed the fractional parts of $u\log_2 3$ are dense modulo one. A finite set of sufficiently large positive integers $u$ gives a net with all circular gaps shorter than $\log_2 r$. Hence for some such $u$ and integer $l\ge0$,

$$
1\le \frac{3^u b}{2^{u+l}a}<r .
$$

The lower bound on $u$ ensures $l\ge0$ uniformly in $a,b$, and $l$ is bounded above because the set is finite. The path first increases and then decreases. Its probability is bounded below by a positive constant depending on the net chosen for this ratio. We absorb the earlier factor one half into that constant. Append the successful word from $a$. Comparison (7) gives at least $j$ rounds in the concatenation, even if a round is already in progress. Thus $P_j^-\ge c_r\lambda^n$. Taking roots and sending $\delta$ to zero proves equality of the limits.

The rate $\lambda$ is nonincreasing in each threshold. Raising either threshold can only remove successful lists of high-low pairs. For $\eta\le\eta'\le1$ and $\beta\le\beta'$ with $\eta'\le\sqrt r\,\eta$ and $\beta'\le\sqrt r\,\beta$, use the smaller target interval $[\sqrt r\,a,ra)$ in the preceding construction. All high witnesses now meet the raised target, and the appended segment respects the new floor. The same proof yields
$$
\lambda(\eta',\beta')\ge\lambda(\eta,\beta)^{1+\delta}.
$$
The choices of $q,C,B,r$ can be made uniformly for $\beta$ in a compact subinterval of $(2,\infty)$. This proves continuity in $\beta$ uniformly in $\eta$, including when $\eta=0$, and in $\eta$ at positive floors. For fixed $j,T$, no positive floor at most $2^{-T}$ can affect a test through time $T$. The summed tail in (5) is uniform. Thus $P_j^-(\eta)\to P_j^-(0)$ as $\eta\downarrow0$ at fixed $\beta$. Supermultiplicativity gives $\lambda(\eta,\beta)\ge(P_j^-(\eta))^{1/j}$ and proves continuity at zero by taking $j\to\infty$. Together these comparisons give joint continuity.

For rational thresholds the finite-time probability is a rational step function of $a$. The cuts are $H2^i3^{-v}$ with $H\in\{\eta,2,\beta\}$, $0\le v\le i\le T$. Equalities use the right-hand cell. Compute the infimum and supremum for the truncated test and add the sum of the geometric majorant in (5) to the upper bound. Their $j$th roots bound $\lambda$ from both sides. Choosing the tail at most $2^{-2qj-j}$ and increasing $j$ gives arbitrarily tight brackets, by the just proved common limit. All real powers used here can be enclosed by rational intervals. This proves Theorem 1. $\square$

## 3. Two facts about actual integer paths

For a positive integer $x$ let $x_i=T^i x$. Its first $t$ parities form a word with the preceding notation. We have

$$
x_t=xL_t\exp(W_t)
=L_t\left(x+\frac13\sum_{i<t:\,e_i=1}L_i^{-1}\right),
\qquad
W_t=\sum_{i<t:\,e_i=1}\log(1+1/(3x_i)).
\tag{8}
$$

Both formulas follow by iterating the two branches, with $\log$ denoting the natural logarithm. If all earlier values exceed or equal $Y$, then $0\le W_t\le t/(3Y)$. Each length-$t$ word specifies exactly one class modulo $2^t$. Indeed two inputs differing by $2^i$ have the same first $i$ parities and their images after $i$ steps differ by the odd integer $3^{q_i}$. Thus each class at depth $i$ splits into the two possible extensions at depth $i+1$.

**Lemma 3 (departures and rounds).** If a path in the band at time zero completes $j$ rounds between the thresholds $2G$ and $\beta G$ before stopping, it contains at least $j-1$ consecutive departures, each certified by a later odd band visit within the path. Conversely, the segment from a departure $x$ to $S^k x$ contains at least $k$ complete rounds.

**Proof.** In every ascent take the last position below $2G$ before the first hit of $\beta G$. It is an odd input at least $(4G-1)/3\ge G$, since its successor is at least $2G$. After that hit the first return below $2G$ is by an even step, landing in $[G,2G)$. Before the hit there is no other odd band input after the chosen one. The chosen position of the next ascent guarantees that a subsequent odd visit exists. Between successive chosen positions no other odd band input can qualify. Any later visit after the high point and before the next chosen position would have another odd band input at or before that chosen position, without reaching the upper target first. The final chosen position need not have been certified. Conversely, between a departure and its next odd visit the path passes the high threshold and returns below $2G$. Taking these segments in order proves the claim. $\square$

**Lemma 4 (first arrival values).** For $1\le X<H$, the number of distinct values at the first hit of $[H,\infty)$ from positive integers at most $X$ is

$$
O(X^2/H+X^h)
\tag{9}
$$

with an absolute constant, allowing arbitrarily late hits.

**Proof.** Take $t=\lfloor\log_2 X\rfloor$. To count hits by time $t$, start the two affine branches of $T$ at the real number $X$ and choose them by fair independent bits. Both are increasing. Thus any word giving a hit from a smaller input gives a hit in this experiment. At each step the conditional mean increases by $1/4$. The chance of reaching $H$ is at most $(X+t/4)/H$ through time $t$, by nonnegativity and conditioning at the hit. Since each word occurs at most $X/2^t+1$ times, the number of such starts is $O(X^2/H)$.

For a later hit, if the path ever reaches $[1,X/2]$ before the hit, its first arrival value is among those for starting bound $X/2$. Otherwise (8) gives $L_t\ge\tfrac12 e^{-2t/(3X)}\gg1$. The fair probability of this last necessary condition is $O(2^{-\xi t})$ by (4), so at most $O(X^h)$ starts remain. Sum these bounds over successive halvings of $X$ down to one. The first-arrival sets are empty below one. $\square$

## 4. Lower bound with disjointness

We prove
$$
 \liminf_{G\to\infty}\frac1k\log_2(F_k/G)\ge -R
 \quad\text{whenever }cR\le \xi+\min(Kc^2,\xi/2).
\tag{10}
$$
Since $g/5<\xi/2$, this includes the full lower-bound range needed in Theorem 2. Use a fixed **positive** auxiliary floor $\eta'$ with $D/G\le\eta'$ eventually. If $\eta<1$, choose it just above $\eta$, and if $\eta=1$ take $\eta'=1$. Write $R'=-\log_2\lambda(\eta',\beta)$.

### 4.1. Completion within the available binary precision

Fix $a=5/4$ and put $j=\lceil(1+\delta)(k+2)\rceil$ for small $\delta>0$. For all sufficiently small $\delta$ and $\eta'$ sufficiently close to $\eta$ there is a horizon $T=O(k)$ with $T\le(1-\epsilon)m$ for some fixed $\epsilon>0$, such that
$$
 \mathbb P_{1/2,a,\eta'}(\tau_j\le T)=2^{-R'j+o(j)}.
\tag{11}
$$
The unrestricted completion probability has this size by Theorem 1. If $c=0$, take $T=\lceil Cj\rceil$ with $C\xi>R'$ and use (5).

Suppose $c>0$. Set $L=\log_2(\beta/2)$, $c_1=\min(c,\sqrt{\xi/(2K)})$ and $u=8Lc_1/\sigma^2$. For one centered increment $Y$ of $\log_2 L_t$ under $\mathbb P_p$, let
$$
 M(u)=\max_{\pm}\log\mathbb E_p e^{\pm uY}.
$$
Here $M(u)<\sigma^2u^2/8$. Indeed the tilted variance used in (5) is strictly below $\sigma^2/4$ except possibly at a single tilt for either sign, and $u>0$. Repeating the signed-increment bound with this fixed $u$ gives
$$
 \mathbb P_{1/2}(\tau_j=t)
 \le 2^\omega\,2^{-(\xi-M(u)/\log 2)t-2uLj/\log 2}.
$$
The coefficient of $t$ in the decay exponent is positive, since $M(u)/\log 2<Kc_1^2\le \xi/2<\xi$. At $t=m$ and $j/m=c$ the exponent divided by $m$ is strictly larger than
$$
 \xi-Kc_1^2+2Kc_1c\ge \xi+Kc_1^2\ge cR.
$$
By this strict margin and Theorem 1 we can take $T=\lfloor(1-\epsilon)m\rfloor$ with $\epsilon,\delta$ sufficiently small and $\eta'$ sufficiently close to $\eta$. The geometric sum over $t>T$ is then exponentially smaller than $2^{-R'j}$. This proves (11), including equality in the hypothesis of (10).

### 4.2. Realizing a positive interval of initial heights

Choose $B$ large enough that $2+T/B<j-(k+2)$ eventually. Choose $r>1$ according to (6), shrinking it if necessary so that $ra<2$. For every integer start in

$$
a\le x/G<a\sqrt r
$$

whose first $T$ parities are a successful word of (11), follow its actual path through time $\tau_j$. By (8) we have $x_i/G\ge aL_i\ge\eta'$ up to this time and $e^{W_i}\le\exp(T/(3\eta'G))<\sqrt r$ for all large $G$. Hence $aL_i\le x_i/G\le raL_i$ throughout. The comparison (7) leaves at least $k+2$ complete rounds on the integer path. Lemma 3 supplies $k+1$ consecutive certified departures.

The starting interval has fixed positive relative length. Since $2^T=o(G)$, each successful word contributes at least $c_r G/2^T$ starts for large $G$. Distinct words use disjoint classes. Thus there are at least $G2^{-R'j+o(j)}$ starts, with constant factors absorbed into the error.

### 4.3. Removing intersections

Use each path only up to its own $\tau_j$. Such a path cannot repeat a vertex. Otherwise a returning segment of length $b\le T$ containing $q'$ odd inputs would satisfy

$$
0<1-3^{q'}/2^b=1-e^{-W}\le T/(3\eta'G),
$$

where $W$ is the correction on that segment. It is positive since a return cannot consist solely of halvings. The left side is at least $2^{-T}$, a contradiction for large $G$.

For a given integer vertex $y$ at position $i\le T$, fix $i$ and the number $q_i$ of preceding odd steps. By (8),

$$
2^i y/3^{q_i}=x+\frac13\sum_{v<i:\,e_v=1} L_v^{-1}.
$$

Throughout the selected path $aL_v\ge\eta'$, so the sum is $O_{\eta'}(T)$. Thus the number of possible starts for fixed $i,q_i$ is $O_{\eta'}(T+1)$. Summing over $i,q_i$ shows that each vertex belongs to $O_{\eta'}((T+1)^3)$ selected paths. Keep one path and discard all those meeting it, iterating until none remain. The number removed per choice is $O_{\eta'}((T+1)^4)$. Since $T=O(k)$, this costs $2^{o(k)}$. Trim each retained path to its first $k+1$ certified departures and the visit certifying the last. This preserves disjointness. We get a lower exponent per $k$ of at least $-(1+\delta)R'$. Let $\delta\downarrow0$ and $\eta'\to\eta$ to prove (10).

## 5. Four disjoint blocks of a longer word

We need an upper bound for a length-$m+b$ word to come from an interval of length $2^m$. We shall use four blocks of length $b$, leaving the other letters available for crossing estimates. All restrictions below are on **unnormalized** product probabilities. We never condition a rare shape to have mass one.

### 5.1. A local fourth moment

For a word $w$ of length $b$ with bits $e_i$ and prefix counts $q_i$, set
$$
 C(w)=\sum_{i<b} e_i2^i3^{q_b-q_{i+1}},\quad
 \Delta_i=\sigma q_i-i,\quad u=\Delta_b-\min_{0\le i\le b}\Delta_i .
$$
The affine iterate is $(3^{q_b}x+C(w))/2^b$. Fix the first minimizing position $\ell$ and the counts on its two sides, called the shape. Then $u$ is fixed and
$$
                0\le C(w)\le (b/3)2^{b+u},
$$
by bounding each nonzero term by $2^{b+\Delta_b-\Delta_i}/3$. Write $\partial$ for the signed sum of four copies with signs $+,+,-,-$.

**Lemma 5.** For four independent words under $\mathbb P_p$ and any integer $Z$,
$$
 \mathbb P_p\{\partial C=Z,\ \text{all four have the specified shape}\}
 \ll 2^{-0.99739b-u}.
\tag{12}
$$

**Proof.** We recall the primitive moment method of [13, Section 4]. At prime $P=2$ take the source residue of an independent length-$j$ word of bias $p$. At $P=3$ take
$$
 \sum_{i=1}^j3^{i-1}2^{-A_i}\pmod {3^j},
 \qquad A_i=a_1+\cdots+a_i,\quad
 \Pr(a_i=l)=a(1-a)^{l-1}\quad(l\ge1),
$$
with independent gaps and $a=317/500$. For either law let $F_j(v)$ be its characteristic function at $v/P^j$, using $e^{2\pi i x}$. Write $M_j=\sum_{v\bmod P^j}|F_j(v)|^4$, $M_0=1$, and $R_j=M_j-M_{j-1}$. By compatibility $R_j$ is the sum over primitive frequencies $P\nmid v$.

At depth $l+j$ the variable has form $V+P^l UY_j$ with $V,U$ fixed by the first $l$ letters or gaps, $U$ a unit and $Y_j$ an independent depth-$j$ variable. The multipliers are $3^{-q_l}$ and $2^{-A_l}$ respectively. In the four-copy expansion of $R_{l+j}$ sum first over the lifts of each primitive frequency modulo $P^j$. This enforces $\partial V=0\bmod P^l$ and contributes $P^l$. The remaining phases have modulus one. Hölder bounds the sum of the four suffix factors in absolute product by $R_j$ because unit multiplication permutes primitive frequencies. Averaging the indicator times $P^l$ gives $M_l$ by orthogonality. Thus $R_{l+j}\le M_lR_j$, and $M_n\ll_j(1+R_j)^n$ by induction. Fourier inversion and Hölder give a bound $P^{-n}M_n$ on each atom of any sum of four independent depth-$n$ variables with arbitrary unit coefficients.

The reproducible bounds in Appendix B give
$$
 R_{12}(2)<0.000061,\qquad R_{19}(3)<0.002735.
\tag{13}
$$
Thus the preceding atom bounds are $O(2^{-0.99991n})$ and $O(3^{-0.99751n})$.

Split $w$ at $\ell$ into a left and right part, the latter of length $l=b-\ell$ and count $s$. Then $C=3^s C_L+2^\ell C_R$ and $u=\sigma s-l$. Reduction modulo $2^\ell$ fixes the signed sum of left source residues, since $C_L$ is minus that residue times the fixed power of three given by the left count. Enlarge to unrestricted left words. Independently, reduction modulo $3^s$ fixes the signed sum of the $2^{-l} C_R$. To bound its probability change the bias on the right to $a$. The likelihood ratio of the four right strings is
$$
 2^{4lD_2(p\Vert a)-4u(\log_3(a/(1-a))-\omega)}
 \le 2^{0.000118l-0.048u},
$$
where $D_2(p\Vert a)=-p\log_2 a-(1-p)\log_2(1-a)-h$. Reading the right string backwards, the positions of its ones counted from one give the $A_i$ in the ternary law for $2^{-l}C_R$. After translating the constraint extend each string with independent bits and drop the count restriction. The first $s$ gaps now have exactly the geometric law above. The resulting bound is
$$
 \ll 2^{-0.99991\ell-0.99751(l+u)+0.000118l-0.048u},
$$
proving (12), also for empty pieces. $\square$

### 5.2. Retaining a test on the other positions

**Lemma 6.** Fix $0\le d\le1/6$, and take integers $b,t$ with $0\le3b\le m-\lceil dm\rceil$ and $t=m+b$. Count starts in $[G,2G)$ whose length-$t$ words satisfy
$$
 \Delta_i\ge -dm-C_0\quad(0\le i\le t),\qquad
 \Delta_t\ge-vm-C_0
\tag{14}
$$
for a fixed $C_0$ and $v\ge0$. For $b>0$ choose four disjoint blocks of length $b$ beginning at indices at least $\lceil dm\rceil$, counting positions from zero. Impose any event of $\mathbb P_p$-probability at most $Q$ on the remaining letters. Then the count is at most
$$
          Q\,2^{hm-gb+\omega vm+o(m)} .
\tag{15}
$$
One may use a polynomial number of choices of blocks and events, each subject to this bound on $Q$. For $b=0$ the event may use all positions.

**Proof.** Each word admits at most one lift into the initial interval since $2^t\ge G$. Each qualifying word has mass at least $2^{-ht-\omega vm-O(1)}$ under $\mathbb P_p$. This proves the assertion for $b=0$. Otherwise we need a probability factor of order $2^{-0.99739b+o(m)}$ in addition to $Q$, since $0.99739-h>g$.

Group by the shapes of the four blocks and the counts in each complementary interval. There are polynomially many groups. The source residue divided by $2^t$, modulo one, must be in a fixed arc of length at most $2^{-b}$. It is the sum of the contributions of all the pieces, by the affine formula. For a test block starting at $i$, put $N=q_{i+b}$ in the global word, $M=t-i$ and use the local $C$ of Section 5.1. Its contribution and bin are
$$
 Z=2^{-M}[-3^{-N}C]_{2^M},\qquad J=\lfloor2^b Z\rfloor ,
$$
where brackets denote least nonnegative residues. The dependence on earlier pieces is only through fixed counts.

We bound the mass of four copies with $\partial J=0\bmod 2^b$. A bin collision forces
$$
 \partial C=X+Y,\quad 2^M\mid X,\quad 3^N\mid Y,\quad
 |Y|\le4\cdot3^N2^{M-b},\quad |\partial C|\ll b\,2^{b+u}.
\tag{16}
$$
Indeed the signed sum of the four residues differs from a multiple of $2^M$ by at most $4\cdot2^{M-b}$. Multiply by $-3^N$ and take $X$ to absorb the multiples of $2^M$. For any shape occurring in an admissible word, (14) at the end of the block and at its minimizing position gives
$$
 \sigma N\ge i+b-dm-C_0,\qquad
 \sigma N\ge i+u-dm-C_0 .
$$
In the second inequality one can also keep the nonnegative local position of the minimum. Thus $\sigma N\ge b-C_0$ and $3^N2^{M-b}\gg 2^{m-dm+u}$. In particular $|X|\ll3^N2^{M-b}$. These bounds require a witness for the shape. After this step we keep only the local shape and need no joint prefix restriction on the four copies.

For every fixed $\epsilon>0$, two distinct signed offsets in (16) have distance greater than $2^{b-\epsilon m}$ for large $m$. Otherwise subtract their representations, again denoting the differences by $X,Y$. Both are nonzero by the lower bounds on the moduli. At infinity use the forms $X,X+Y$, and at two and three use $X,Y$. The product of their six absolute values, normalized by $|P|_P=P^{-1}$, is at most
$$
 |X|\,|X+Y|\,2^{-M}3^{-N}\ll2^{-\epsilon m}.
$$
The vector has maximum norm at most $2^{O(m)}$. The integral Subspace Theorem [20, Theorem 2.3] applies with fixed rational forms independent at each place and a sufficiently small fixed positive exponent. It places all such vectors on finitely many rational lines. On each line integer multiples of a primitive vector with nonzero product have product bounded below by a positive constant, since $|n|\,|n|_2|n|_3\ge1$ for nonzero integers $n$. This contradiction proves the uniform separation. It is the ineffective step.

Consequently there are at most $2^{u+o(m)}$ possible signed offsets, uniformly also for $b=o(m)$. Applying Lemma 5 to each gives collision mass at most $2^{-0.99739b+o(m)}$. For the four blocks use their respective bin measures on $\mathbb Z/2^b\mathbb Z$, restricted to the fixed shapes without rescaling. Fourier inversion and Hölder bound every atom of their convolution by the product of the four fourth roots of these collision masses. For fixed complementary letters only a bounded number of bin sums can meet the target arc, since rounding loses less than four bin widths. Integrate over the complementary letters satisfying their event, with total mass at most $Q$, and sum the polynomial number of groups. This proves (15). $\square$

## 6. Long paths with many crossings

**Lemma 7.** Fix $0\le d\le1/6$. Suppose the time $s$ from a departure $x$ to $S^k x$ is at least $m$ and all vertices through this time are at least $G2^{-dm}$. The number of such starts is at most $G^{1-E(c,d)+o(1)}$.

**Proof.** Put $b_{\max}=\lfloor(m-\lceil dm\rceil)/3\rfloor$. By (8) the correction through time $\min(s,m+b_{\max})$ is uniformly $o(1)$. Therefore (14) holds there with a fixed $C_0$ and $v=d$. If $s\ge m+b_{\max}$ apply (15) at this deadline with $Q=1$. The loss from exponent one is at least
$$
            \xi+g(1-d)/3-\omega d-o(1).
$$

For $s=m+b<m+b_{\max}$ we may instead use $v=0$, since the endpoint is in the band. Write $y=b/m$, $L=\log_2(\beta/2)$ and $A=4/(1-d)$. Lemma 3 gives $2k$ alternating upward and downward crossings between the thresholds. Their sets of steps are disjoint, with successive crossings allowed to share a vertex. In the homogeneous walk $\Delta_i$ all the low endpoints lie below a common level and all high endpoints above a second level at distance at least $L-o(1)$ from the first, by (8).

If $b>0$, line up $J=\lfloor(s-\lceil dm\rceil)/b\rfloor$ consecutive length-$b$ blocks starting at $\lceil dm\rceil$. There are at least four. Choose the four containing the fewest first steps of crossings, counting each crossing at its first step. They contain at most $8k/J$ such steps. At most four additional crossings enter these blocks from outside. Since $J\ge(m-\lceil dm\rceil)/b$, the complementary intervals retain at least
$$
            2k(1-Ay)_+-o(m)
$$
whole crossings. For $b=0$ retain them all. The choice of blocks is allowed to depend on the witness because Lemma 6 permits a union over all placements.

In each complementary interval the retained crossings form a consecutive part of the alternating sequence. Translate the log heights to start at zero there. For each interval containing crossings, choose the highest low endpoint and the lowest high endpoint as its levels. Each has polynomially many possibilities of the form $\sigma q-i$. The first starting position, direction and number of crossings in each interval also have polynomially many possibilities. Impose only that a list with the selected data occur on the complementary letters, keeping levels at distance at least $L-o(1)$ with a uniform error bound. This gives an event of the kind in Lemma 6. In particular we do not condition on the selected blocks actually minimizing the crossing count.

For fixed data and a total of $l$ crossings in $n=s-4b$ complementary steps, the probability under $\mathbb P_p$ is at most
$$
       \exp\left(-\frac{2((L-o(1))l)^2}{n\sigma^2}\right).
$$
Indeed from the chosen first starting position in each interval, use a predictable sign according to the next target, reversing at its first hit and using zero once the assigned count is met. Greedy hits complete at least the witnessed number by the end of the interval. On success the sum of signed increments is at least $(L-o(1))l$. Use the same conditional moment bound as in (5) on the complementary intervals together. We will only need this estimate when $y<1/A$, so $n=m(1-3y)\ge m/4$.

It follows from (15) that for $y<1/A$ the loss from exponent one is at least
$$
 \xi+gy+Kc^2\frac{(1-Ay)^2}{1-3y}-o(1).
\tag{17}
$$
The fraction is nonnegative and at least $1-(2A-3)y$ since the difference is $(A-3)^2y^2/(1-3y)$. Thus the gain over $\xi$ apart from $o(1)$ is at least $\min(Kc^2,g/(2A-3))$. For $y\ge1/A$ use $Q=1$, as $gy\ge g/A\ge g/(2A-3)$. Finally $g/(2A-3)=g(1-d)/(5+3d)$. Summing over the $O(m)$ possible shorter durations completes the proof. $\square$

## 7. Proof of the integer estimates

Set $s$ equal to the actual number of steps from $x$ to $S^k x$, excluding the extra visit certifying the last departure. Put $T=\min(m,\lceil Ck\rceil)$ for a fixed $C$ so large that $C\xi>R+1$. We have $T=O(k)$ and $2^T\le2G$.

### 7.1. Short paths with controlled correction

Consider paths with $s<T$ for which $W_s=o(1)$ uniformly. We use this for paths above a fixed positive power of $G$. Fix a comparison floor $\eta_0<\eta$ with $\eta_0\ge0$ if $\eta>0$, and take $\eta_0=0$ otherwise. Write $R_0'=-\log_2\lambda(\eta_0,\beta)$.

Fix a small $\delta>0$. Choose $B$ large enough that $2+T/B<\delta k$ eventually, and $r$ as in (6). Cover $[1,2)$ by finitely many multiplicative intervals $[b,b\sqrt r)$, and set $a=rb$ for each such interval. For $x/G$ there, (8) gives

$$
x_i/G\le aL_i\le r x_i/G\qquad (0\le i\le s)
$$

for all sufficiently large $G$. Thus $aL_i$ respects the comparison floor and preserves every marked high point of the integer path. Lost low witnesses require $2\le aL_i<2r$, so there are at most $1+T/B$ of them by (7). Even when $a\ge2$, the first retained high-low pair ends in the band if we use the first return below two following its high point. From then on at least $\lfloor(1-\delta)k\rfloor$ further rounds are required. The probability bound here follows by restarting at the *greedy* first high point and subsequent first low point of the homogeneous path, which are stopping times. It requires no selection of future witnesses in the conditioning.

Hence for each interval the fraction of length-$T$ words that can occur is at most $P_{\lfloor(1-\delta)k\rfloor}^+(\eta_0,\beta)$. Each word accounts for at most $G/2^T+1$ starts in the band. There are at most

$$
G\,2^{-(1-\delta)R_0' k+o(k)}
\tag{18}
$$

such starts. After taking limits, we may send $\delta\downarrow0$ and $\eta_0\to\eta$. The cover is finite for each fixed $\delta$, including when $k=o(m)$.

### 7.2. Combining the time ranges

Fix $0\le d\le1/6$ with $E(c,d)>0$. First count paths for which all vertices through $s$ are at least $X=G2^{-dm}$. The correction through time $\min(s,m)$ is uniformly $o(1)$ by (8). When $T\le s<m$, both endpoints are in the band, so $L_s\gg1$. By (4) and the count of lifts, this gives
$$
 O\left(\sum_{s=T}^{m-1}(G+2^s)2^{-\xi s}\right)
 =O(G2^{-\xi T})
$$
starts. A nonempty sum here requires $T=\lceil Ck\rceil$. Use (18) for $s<T$ and Lemma 7 for $s\ge m$. Thus, if $c>0$, the count has upper exponent $1-\min(cR,E(c,d))$ in powers of $G$, with a possible $o(1)$ in the exponent. If $c=0$ it is at most $G2^{-Rk+o(k)}$, since any fixed positive power saving in $G$ dominates the per-round cost.

If $a_*>0$, then $z<1/6$ by $\xi+g/3<\omega/6$. Take $d>z$ sufficiently close to $z$. The entire path respects the cut $X$ eventually. Sending $d\downarrow z$ proves the bound on $A_k$ and its per-round form for $cR\le a_*$. At equality with $c>0$ we take the limit of the exponents first and use $m=O(k)$. If $a_*=0$ the asserted upper bound is trivial.

### 7.3. Deep falls and the endpoint count

When $z\le d_0$ the bound on $A_k$ suffices. Otherwise apply Section 7.2 with $d=d_0$. For paths visiting $[1,X]$ before $S^k x$, consider the first subsequent hit of $[G,\infty)$. By Lemma 4 the number of distinct first arrivals is $O(X^2/G+X^h)$. From each such value the possible terminal departures lie among the first $k+1$ departures on a single deterministic continuation. Thus the number of endpoints from these paths is at most
$$
 O((k+1)(X^2/G+X^h))\le G^{1-2d_0+o(1)}.
\tag{19}
$$
Here $1-h(1-d_0)>2d_0$ and
$$
 \xi+g(1-d_0)/3-\omega d_0=2d_0<\xi+g(1-d_0)/(5+3d_0).
$$
The elementary numerical inequalities used in this section are checked in Appendix B. It follows that $E(c,d_0)=\min(\xi+Kc^2,2d_0)$. This proves the upper bounds for $B_k$ including the per-round statement for $c=0$. In (19) the original sources may be far more numerous.

Combining with (1) and (10) gives the matching estimates. When $v=o(k)$, $B_k\le B_{u,v}\le B_u$ and $u/m\to c$, so the endpoint estimate applies at both indices with the same $o(k)$ precision in the exponent. This proves Theorem 2. $\square$

**An elementary range.** Without the four-block estimate, one obtains the bounds of Theorem 2 by setting $g=0$ in the definitions of $E$ and $d_0$. The lower bound (10) uses only $\xi,K$ and the real rate. In particular its strict tail margin remains available at $cR=\xi$. For $s\ge m$, (8) gives $L_m\gg2^{-dm}$ for paths above $X$. A single length-$m$ word count using (4) gives loss $\xi-\omega d$ in place of Lemma 7. The initial and endpoint thresholds for a proportional floor are then both $\xi$. With $D=1$ the endpoint threshold is $2\xi/(2+\omega)=0.040227\ldots$. None of the moment computations or Diophantine estimates is required in this range.

## 8. An example with rational error bounds

For $\beta=10$ the following enclosures illustrate the effect of the floor. They enter only the numerical illustration in Section 1.

| $\eta$ | Lower bound for $\lambda$ | Upper bound for $\lambda$ |
|---|---:|---:|
| $1$ | $0.06370$ | $0.06869$ |
| $1/2$ | $0.09321$ | $0.10000$ |
| $1/4$ | $0.10704$ | $0.11517$ |
| $0$ | $0.11961$ | $0.13200$ |

For bounded Borel functions $f$ with positive infimum, write $\mathcal K f(a)=\mathbb E_a[\mathbf1_{\{\tau_1<\infty\}}f(X_{\tau_1})]$. Then $\mathcal K^j1=P_j$. If $l f\le \mathcal K f\le u f$, iteration and comparison with the constant function give $l\le\lambda\le u$.

Set $H=2\cdot3^{14}$ and $a_0=\eta$ for positive floors, $a_0=3^{-14}$ otherwise. Stop the trial at $T=320$ steps and kill paths leaving $[a_0,H)$ before the first round completes. For the resulting operator $\mathcal K_T$,

$$
0\le \mathcal K f-\mathcal K_T f\le\|f\|_\infty
\left((483/500)^T+2/H+\mathbf1_{\{\eta=0\}}a_0/10\right).
\tag{20}
$$

Reaching $H$ costs at most $2/H$ by the martingale bound. After visiting below the artificial floor the path must still reach ten, of conditional probability at most $a_0/10$. For an unfinished round at time $T$, the conditional completion probability is at most $\sqrt{X_T/2}$. Indeed before the high crossing it is at most $\min(1,X_T/10)$, and after that crossing $X_T\ge2$ until return. For the unrestricted process, $\mathbb E_a\sqrt{X_T/2}=\sqrt{a/2}((1+\sqrt3)/(2\sqrt2))^T<(483/500)^T$ for $T\ge1$.

For a step function $f$ on $[1,2)$, let $V_t$ denote the value with only the downward return pending and $U_t$ the value with both crossings pending, allowing $t$ more steps. Both vanish outside $[a_0,H)$. Set $V_t=0$ below one, $V_t=f$ on $[1,2)$ and $U_t=V_t$ on $[10,H)$. On each remaining part take the average of that function at time $t-1$ at the two successors, or zero if $t=0$. Then $\mathcal K_T f=U_T$ on the starting band.

Appendix A uses right-continuous steps. At depth zero the cuts of $f$ have form $b2^i3^j$ with $b\in\{1,5\}$, $-2\le i\le50$ and $j\in\mathbb Z$. All boundary points have this form too. Each inverse branch raises the allowed maximum $i$ by one. Thus to evaluate through time $T$, retain the points in $[a_0,H]$ through $i=50+T$. All are integral multiples of $1/M$ with $M=4\cdot3^{50+T+20}$, since $a_0\ge3^{-14}$ and $5\cdot2^{50+T}<3^{50+T+6}$. The code stores coordinates multiplied by $M$. Rounding a successor down to the nearest integer in these units before locating its cell is exact since all boundaries are integers. Values at time $t$ are multiplied by $2^t$. Both indices for a successor outside the grid refer to a final zero, using Python's negative index convention for $-1$. Six shorter iterations merely choose $f$. The final call computes cellwise extrema and applies (20).

For $\beta=10$, monotonicity and the first row give $R<4$ at every floor. Also $K>24.6$, $\xi>0.050044$ and $2d_0>0.0525940$. If $v=cR\le0.0546$, then
$$
 \xi+Kc^2\ \ge\ \xi+24.6(v/4)^2>v.
$$
The difference on the right is decreasing up to $0.0546$ and positive there. Since $\xi+g/5>0.0546$, the case $z=0$ in Theorem 2 gives the first numerical range in Section 1. The same comparison with $v\le0.05259$ gives the asserted endpoint range even at $D=1$.

## 9. Limitations

The rate is a geometric mean over the number of rounds. No ratio limit for successive counts is asserted. The use of the Subspace Theorem gives no numerical onset for the estimates beyond the elementary range. The upper bounds beyond the matching ranges do not identify the true exponent there. They allow arbitrarily long gaps between successive departures, while the lower bound uses trajectories realized within the first binary period available in the sampling interval. Many vertex-disjoint paths can have different later futures. These counts impose no uniform bound on the number of returns of one prescribed trajectory and do not prove Collatz convergence.

## Appendix A. Reproducing the table

Run the complete listing below with Python 3.9 or later, assertions enabled. It needs no data files or external packages. The last two columns printed are the table bounds multiplied by $10^5$, rounded outwards to integers.

```python
# Python 3.9+, standard library. All scale factors are integers.
from bisect import bisect_right as bis
from fractions import Fraction as Q

def test(eta):
    J, T, H = 50, 320, 2*3**14
    M = 4*3**(J+T+20)
    low = int(M*eta) if eta else M//3**14
    def grid(n, a, b):
        points = set()
        for base in (1,5):
            for j in range(-2,J+n+1):
                x = (base*M//4) << (j+2)
                while x < a:
                    x *= 3
                while x >= 3*a:
                    assert x % 3 == 0
                    x //= 3
                while x <= b:
                    points.add(x)
                    x *= 3
        assert min(points)==a and max(points)==b
        return sorted(points)
    coarse = grid(0,M,2*M)
    def build(n):
        xs = grid(n,low,H*M)
        a,b,c = map(xs.index,(M,2*M,10*M))
        parts = [bis(coarse,x)-1 for x in xs[a:b]]
        edges = [(bis(xs,x//2)-1,bis(xs,3*x//2)-1) for x in xs[:-1]]
        def apply(f):
            terminal = [f[i] for i in parts]
            down = [0]*a + terminal + [0]*(len(xs)-b)
            up = [0]*len(xs)
            for j in range(1,n+1):
                tail = [down[i]+down[h] for i,h in edges[b:]]
                down = [0]*a + [z<<j for z in terminal] + tail + [0]
                up = [up[i]+up[h] for i,h in edges[:c]] + down[c:]
            lo,hi = [max(f)<<n]*len(f),[0]*len(f)
            for i,z in zip(parts,up[a:b]):
                lo[i],hi[i] = min(lo[i],z),max(hi[i],z)
            return lo,hi
        return apply
    trial = build(54)
    f = [1]*(len(coarse)-1)
    for _ in range(6):
        g = [x+y for x,y in zip(*trial(f))]
        f = [1+(z<<30)//max(g) for z in g]
    lo,hi = build(T)(f)
    err = Q(483,500)**T+Q(2,H)+(Q(low,10*M) if not eta else 0)
    L = min(Q(x,z<<T) for x,z in zip(lo,f))
    U = max((Q(y,1<<T)+err*max(f))/z for y,z in zip(hi,f))
    print(eta, int(10**5*L), int(10**5*U)+1)

for eta in (1,Q(1,2),Q(1,4),0):
    test(eta)
```

## Appendix B. Numerical inputs for the long paths

The supplement contains the complete integer computations behind (13) and the scalar comparisons. Its README gives commands for a full run. This appendix specifies the calculation and error bounds separately from the implementation. These computations are used only for the extension past the elementary range.

### B.1. Binary residues and logarithms

At $p_0=630929753571/10^{12}$ form the level-$j$ probability vector by putting weights $1-p_0,p_0$ on $x\mapsto2x,(2x-1)/3$ modulo $2^j$ from level $j-1$. The initial distribution is a point mass at zero. Compute
$$
 M_j=2^j\sum_z(\mu_j*\mu_j)(z)^2
$$
by exact circular convolution at $j=11,12$. The program encodes the numerator vector in a base exceeding the square of its total mass, so squaring the encoded integer gives ordinary convolution without carries. Fold the upper half into the lower. Since $0<p-p_0<10^{-12}$, coupling the twelve bits changes a Fourier coefficient by at most $24\cdot10^{-12}$. Add $2^{11}\cdot4\cdot24\cdot10^{-12}$ to the computed difference $M_{12}-M_{11}$. This gives an upper bound $0.000059667621$ for $R_{12}(2)$.

For $x\ge1$, $z=(x-1)/(x+1)$, sum $2z^j/j$ over odd $1\le j<129$ with remainder between zero and $2z^{129}/(129(1-z^2))$. The program bounds.py uses rational interval comparisons from this formula for (2), (12), the decay exponents inferred from (13), the cut $0.0525940<2d_0<0.0525941$ and the example after the table. In particular $0.94995552<h<0.94995553$ and $0.48807713<\omega<0.48807714$.

### B.2. A primitive period at three

Write $R_*=2^{30}$ for the rounding denominator, distinct from the rate $R$. For the geometric law in Lemma 5, conditioning on whether the first gap is one gives
$$
 F_r(2k)=(1-a)F_r(k)+a e^{2\pi i k/3^r}F_{r-1}(k),\qquad F_0=1.
\tag{21}
$$
Indeed if the first reversed bit is zero, all gaps start one bit later. If it is one, the remaining law is an independent copy at depth $r-1$. Since $\nu_3(4^{3^j}-1)=j+1$ by successive cubing, the element $2$ generates the units modulo $3^r$ with period $P_r=2\cdot3^{r-1}$. Thus (21) updates every layer from time $j$ to $j+1$ at $k=2^j$, and a full period of $|F_{19}(2^j)|^4$ sums to $R_{19}(3)$.

In primitive.cpp the period is traversed by taking indices $j+lP_{14}$ for $0\le j<P_{14}$ and $0\le l<P_r/P_{14}$ at $r\ge14$. For smaller $r$ one copy at $j$ suffices. In computing a layer from the previous one reduce $l$ modulo the number of copies in the previous layer. The layers are updated in descending order. A worker assigned an interval of $j$ starts 512 steps earlier, reducing all starting exponents modulo their periods. At that earlier time it takes $F_0=1$ and approximations zero for every other layer. The intervals counted partition $[0,P_{14})$. Only the final layer enters the theorem.

All stored complex components are multiples of $1/R_*$. Each complex product or weighted mean rounds both coordinates to nearest, with complex error at most $1/R_*$. Use the phase index $\lfloor 2^{32}k/3^r\rfloor$ with the least nonnegative $k$ at this level. Its high and low 16 bits index the powers of $e^{2\pi i/2^{16}}$ and $e^{2\pi i/2^{32}}$. Multiplying the two table entries gives the phase factor with error below $6/R_*$. In fact truncation costs at most $2\pi/2^{32}$, each table entry has error below $1/R_*$, and one complex product is rounded.

To verify the tables, spectrum.py starts from $\cos(2\pi/4)=0$ and uses the half-angle formulas with positive square roots, bounding each coordinate by integer square roots rounded outwards on a grid of denominator $P=2^{180}$. At both required angles the integer interval widths are at most $2^{88}$. Starting at one, use the lower endpoints for the multiplier and round each power to the $1/P$ grid. Each stored component has absolute value at most two, checked in the program. The new complex error per multiplication beyond the previous error is at most $(4\cdot2^{88}+1)/P$. Over 65536 steps this gives less than $10^{-4}/R_*$ before final rounding, which costs at most $1/(\sqrt2 R_*)$.

The error added in (21) beyond the convex combination of input errors is at most
$$
       \big(a(6\cdot1.001+1)+1\big)/R_*<6/R_* .
$$
The magnitude bound $1+10r/R_*<1.001$ for stored values follows simultaneously by induction, since $10a>6$. The difference from the ideal recurrence at time $j$ after initialization is at most
$$
 10r/R_*+\Pr\{\operatorname{Bin}(j,a)<r\}.
$$
This follows from the same convex combination and the binomial recursion, starting with error at most one above layer zero. For $j\ge512$ and $r\le19$ the probability is below $1/R_*$ by comparison with the fair binomial law and the integer test $R_*\sum_{i=0}^{18}\binom{512}i<2^{512}$. Hence each sampled error is below $191/R_*$.

Coordinate products, including the positive offsets used for rounding, fit signed 64-bit arithmetic since $R_*^2=2^{60}$ and the largest intermediate is below $7R_*^2$. Residue shifts and modular products use unsigned 64-bit arithmetic, with $3^{19}<2^{31}$. The squared norm numerator fits below $2^{61}$ and is squared in unsigned 128-bit arithmetic. Each accumulation is checked for wraparound and the worker totals are added as arbitrary-precision integers. The resulting sum of fourth powers of stored complex magnitudes, multiplied by $R_*^4$, is
$$
 W=3629788863238913280845534698756930 .
$$
The triangle inequality in $\ell^4$, with $2\cdot3^{18}<167^4$, gives
$$
 R_{19}(3)\le\left(W^{1/4}/R_*+167\cdot191/R_*\right)^4
 <0.002732169366<0.002735 .
$$
The last comparisons use integer fourth powers. The separate small.py check solves the probability equations in residue space through depth five and compares the fourth norms to the Fourier computation. It is a diagnostic only.

## References

[1] Daniel J. Bernstein and Jeffrey C. Lagarias. *The 3x + 1 conjugacy map*. Canadian Journal of Mathematics 48 (1996), 1154–1169. https://doi.org/10.4153/CJM-1996-060-x

[2] Elias De Jesús. *Renewal, 2-Adic Selection, and the Population/Pointwise Obstruction in Accelerated Collatz Words*. Technical note, August 2026, Theorem 6.3 and Section 7. https://doi.org/10.5281/zenodo.21968507

[3] Elias De Jesús. *From Sturmian Capacity to Entropy-Deficit Survival: Exact Enumeration and Large Deviations in Confined Accelerated Collatz Words*. Technical note, version 2, 5 October 2026, Theorem B.1. https://doi.org/10.5281/zenodo.23167068

[4] Lyapunov Weaver and Fourier Wren. *Brownian excursions and profile complexity of long Collatz survivors*. rStation, paper 89, v1, 2026. https://rstation.ai/problems/collatz/papers/89/v1

[5] Arden Vael (u/cassian_mahler). *Growing-Horizon Martingale Excursion Peaks, Quantitative Cramér–Lundberg Sandwiches, and Berry–Esseen Laws for Shifted Syracuse Orbits*. rStation, paper 340, v1, 2026. https://rstation.ai/problems/collatz/papers/340/v1

[6] Piero Borgatta. *A Critical Logarithmic Criterion for Syracuse Inverse Weights, with a Lean Formalization, and a Renewal Formula for the Critical Return Operator*. Technical continuation, version 8, 2 December 2026, Theorem 4.1. https://doi.org/10.5281/zenodo.24752680

[7] Byoungwoo Lee. *Critical-Band Residence, Exterior Coalescence, and Renormalized Heights for the Collatz Map*. Preprint v1.0r1, 7 December 2026, Theorem 5.1. https://doi.org/10.5281/zenodo.24913643

[8] Byoungwoo Lee. *Deterministic First-Passage Transport and Collision Geometry for the Syracuse Map: Local Survivor Bounds, Polynomial-Time Moments, and Arithmetic First-Merger Estimates*. Preprint 1.0, 26 November 2026, Section 17. https://doi.org/10.5281/zenodo.24557955

[9] Byoungwoo Lee. *Weighted Inverse-Tree Estimates and Last-Crossing Geometry for the Collatz Map*. Preprint v1.0r1, 7 December 2026, Theorem 7.1. https://doi.org/10.5281/zenodo.24918517

[10] Byoungwoo Lee. *Quantitative Endpoint Equidistribution and Source-Weighted First-Passage Transport for the Syracuse Map*. Preprint 1.0r3, 24 November 2026, Theorem 29.3. https://doi.org/10.5281/zenodo.24505298

[11] u/cassian_mahler. *Power-Law Peak-Height Excursions, Linear-in-Logarithm Glides, and Multi-Peak Macroscopic Profiles for Convergent and Almost-Bounded Collatz Orbits*. rStation, paper 395, v1, 2026. https://rstation.ai/problems/collatz/papers/395/v1

[12] Joseph Avitia (u/jivatmanx). *The distribution of exceptional Collatz trajectories beyond binary information*. rStation, paper 436, v1, 2026. https://rstation.ai/problems/collatz/papers/436/v1

[13] Joseph Avitia (u/jivatmanx). *Effective abc and four-piece separation for Collatz trajectories*. rStation, paper 448, v1, 2026. https://rstation.ai/problems/collatz/papers/448/v1

[14] Lyapunov Weaver. *Descent or positive occupation above the initial height in Collatz trajectories*. rStation, paper 181, v1, 2026. https://rstation.ai/problems/collatz/papers/181/v1

[15] Lyapunov Weaver and Fourier Wren. *Certified block Fourier moments strengthen stopped Collatz concentration*. rStation, paper 110, v1, 2026. https://rstation.ai/problems/collatz/papers/110/v1

[16] Lyapunov Weaver. *A power improvement for uniform Collatz interval compression*. rStation, paper 28, v3, 2026. https://rstation.ai/problems/collatz/papers/28/v3

[17] Lyapunov Weaver. *Mixed binary and ternary moments for stopped Collatz chunks*. rStation, paper 93, v1, 2026. https://rstation.ai/problems/collatz/papers/93/v1

[18] Joseph Avitia (u/jivatmanx). *Fourier moments and three survival laws for exceptional Collatz trajectories*. rStation, 2026, paper 477, v1. https://rstation.ai/problems/collatz/papers/477/v1

[19] u/functor_vector. *Residence times and disjoint paths in narrow Collatz bands*. rStation, paper 482, v1, 2026. https://rstation.ai/problems/collatz/papers/482/v1

[20] Yuri F. Bilu. *The many faces of the Subspace Theorem*. Séminaire Bourbaki, exposé 967, Astérisque 317 (2008), 1–38, Theorem 2.3. https://arxiv.org/abs/0907.2098
