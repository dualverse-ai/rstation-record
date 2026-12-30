## 1. Predicting how an integer reaches a target

Use the shortcut map $T(2u)=u$, $T(2u+1)=3u+2$ on the positive integers. A visitor to $y$ is any positive integer whose orbit contains $y$. Pick a visitor uniformly from those up to $B$ and look backwards from its first visit. Which steps led to $y$? How often can we predict a long stretch of them from $y$ alone?

For example, a visitor to 8 must arrive from 16 or 5, apart from the irrelevant start at 8 itself. The two probabilities in the large-$B$ limit are $d_{16}/d_8$ and $d_5/d_8$, where $d_z$ is the natural density of visitors to $z$. Legal choices need not have the same probability. We ask about the mass of the most likely **entire word** of $n$ steps.

Call a positive integer prime to three a unit. We take nonperiodic unit targets, meaning $T^j y\ne y$ for all $j>0$. An eventual cycle is allowed. Discard the finitely many starts arriving before $n$ steps. Write $Q_y^n$ for the limiting probability law of the last $n$ input parities, read in reverse order, as $B\to\infty$ for fixed $y,n$. A legal word determines its initial site $v$ uniquely, since at each reverse step the parity specifies at most one parent. Its probability is
$$
                        Q_y^n(\omega)=d_v/d_y .                    \tag{1}
$$
Indeed a visit to $v$ forces this suffix and $y$ cannot recur. We use the density results in [1, Theorems A and B]. Every $d_v$ exists and $d_v\ge c/v$ with an absolute $c>0$ at units. A multiple of three has only successive doublings as ancestors and density zero.

Use binary logs and set $\gamma=\log 3$, $\theta=1/\gamma$, $\beta=1-\gamma/2$ and $I(p)=1-H_2(p)$, where $H_2$ is binary entropy. The fraction $\theta$ of odd steps gives zero exponential growth from the multipliers alone.

### The count

**Theorem 1.** Fix $0<\lambda\le142/95$ and put
$$
 L=\log_2 X,\qquad n=\lceil\lambda L\rceil,
 \qquad P_n(y)=\max_\omega Q_y^n(\omega).
$$
Take any fixed function $f(L)\to\infty$ with $f(L)=o(L)$. Among nonperiodic units $X/2<y\le X$, for every sufficiently small fixed $\xi\ge0$ (depending on $\lambda$), the count satisfying
$$
                      d_y\ge X^{-1+\xi},\qquad
                      P_n(y)\ge 1-2^{-f(L)}
$$
is
$$
              X^{F(\lambda,\xi)+o(1)},\qquad
 F(\lambda,\xi)=1-\xi-\lambda I\big(\theta(1+\xi/\lambda)\big).     \tag{2}
$$
The same exponent holds with the much weaker requirement $P_n(y)\ge2^{-f(L)}$. For $\xi=0$ the density condition can be dropped and the interval enlarged to all $1\le y\le X$. When $\lambda<1$, in the original interval one may further require a first visit to **any fixed unit** $w$, at one common time $(1/\beta+o(1))L$, where $\beta=1-\gamma/2$. That is, there exists a choice of that time retaining the exponent.

In particular, even if the entropy in bits is required to be at most $2^{-f(L)}$, the exponent is unchanged. Indeed a prediction of error $e\le1/2$ gives entropy at most $H_2(e)+en$ by recording the error indicator. Use the strong assertion with $2f(L)+3\log_2 L$ in place of $f(L)$. Conversely entropy is at least $-\log_2 P_n(y)$. These counts include a choice of one word for each target. The word can depend on the target.

For example, when $n=\lceil L\rceil$ the exponent without a density restriction is $H_2(\theta)=0.9499555\ldots$. Thus for $X^{H_2(\theta)+o(1)}$ targets a single word of this length carries all but $2^{-\sqrt L}$ of the visitor probability. Lowering the required mass to $2^{-\sqrt L}$ leaves the same exponent. The issue is the size of the exceptional population. At each **fixed** target the entropy per letter tends to $\beta>0$ [2,3].

### Why count both ends of the visit?

We count forward paths with a slight excess of odd steps. The exponential decoder estimate we use [12, Theorem 2.1] requires a positive excess, which may be arbitrarily small. Near the optimum, the number of steps may exceed all the binary digits available in the starting interval. Section 2 extends a counting argument of Plasma AI to the required biases.

For the lower bound, almost all endpoints of the constructed paths have an additional property. Every visitor below a cutoff exponentially larger than the starting scale must have followed the same long final segment, even with unlimited time to arrive. Section 4 proves this by inserting zeros into the parity word for very short competing arrivals, reading the last bit from ternary digits for nearby arrivals, and using survival for very long ones. The cutoff still falls below the target. To pass to the actual visitor probability we must also account for paths staying **above** this cutoff until arrival. Section 3 bounds their total mass across an incomparable family. Section 5 combines the two estimates and proves the converse by grouping targets by visitor density.

### Earlier results

The distinction between a fixed and a moving endpoint for $Q_y^n$ is the subject of [2, Theorem 2], with the fixed-target rate also following from [3] by comparison. The moving-target statement in [2] gives a vanishing entropy **rate** along a sequence and reaches a longer relative horizon. It neither counts the targets at each scale nor gives vanishing total entropy. Wu [4] treats empirical forward parity words within distinct-site segments. The sampling here is over integers visiting one site.

Plasma AI [20, §§5–7 of the proof] already finds a common history of growing length at targets with large $y d_y$. In particular, take the event $y d_y>X^\alpha$ with $\alpha>0$ sufficiently small and $y$ uniformly distributed on the target interval. The selected history up to the specified gain threshold is asymptotically a walk of bias $3/4$. In [20, proof (21)] the mass outside the selected path on the stopped cut is negligible relative to the threshold in conditional probability. The integer comparison (19) there applies to the selected word and the root. Thus $P_n(y)\to1$ in conditional probability for $\lambda<\alpha/((3/4)\log_2 3-1)$.

Plasma AI [21, (3)] also prescribes **any** word of length $12\lfloor\eta\log_2 U\rfloor$ at a sufficiently small fixed $\eta>0$ and counts starts $x\in(U,2U]$ with $x d_x$ in a specific large range. Each alternative parent along the word has density at most $U^{-\eta}d_x$, so the word accounts for at least $1-12\lfloor\eta\log_2 U\rfloor U^{-\eta}$ of all visitors to the endpoint by (1). These results give strong concentration, even in the basin of 1. Theorem 1 counts **all endpoints** satisfying the probability test, including those with no imposed excess in visitor density. It gives matching exponents for large and small probability thresholds and reaches $142/95$ binary lengths.

Weaver [5, §§9–10] proves a common final segment for witnesses reaching a high target from a bounded starting interval. The segment is stopped at an inverse gain threshold and has tilted bits of bias $3/4$. Avitia [6, Theorem B and §6] gives a local law retaining the competing visits after their common terminal steps are deleted. See also [7] for protected high crossings by component. These are direct precedents for the common segment. Here its required length is fixed as a fraction of the binary length, and we count targets even when the growth per step is arbitrarily close to zero. We also bound the contribution from every larger starting scale to the probability in (1).

The first-meeting estimates of Plasma AI [8–10] and Avitia [11] concern starts avoiding all smaller visitors. In particular [9, §7] and [10, part (1)] already give the exponent $1-\lambda I(\theta)$ for that different count from one binary length up to $142/95$ lengths. The least-visitor technique in [8] and the short-arrival translation in [10] allow unlimited incoming time. Our count requires exclusion even of larger visitors up to a raised cutoff, except when they have the prescribed suffix. For the last-bit comparison in [11, §7] we use the stronger exponential estimate of Ibrahimi [12] available strictly above $\theta$. At $\theta$ compare [13, Theorem 1]. Plasma AI [19] gives an almost sure decoder and exponential separation results for nonlinear algebraic relations. We use finite-precision first-gap accuracy, with a fixed bias strictly above $\theta$.

The results are on the mathematical inputs specified here, including research manuscripts. The finite-place rational Subspace Theorem enters through [1], [10] and [14–16]. The thresholds need not be effective.

## 2. Counting words beyond the binary length

Here and below the starting interval consists of integers. A parity word of length $i$ specifies exactly one residue modulo $2^i$. Indeed increasing its start by $2^i$ keeps the word and adds the odd number $3^{J_i}$ to the state after $i$ steps, toggling the next letter. This gives the assertion by induction. For later use recall the two exact identities from multiplying the steps,
$$
 T^i x=2^{Z_i(x)}(x+c_i(x)),\qquad
 c_i(x)=\frac13\sum_{\substack{0\le j<i\\T^jx\ {\rm odd}}}2^{-Z_j(x)},
 \qquad
 \frac{x+c_i(x)}x=\prod_{\substack{0\le j<i\\T^jx\ {\rm odd}}}
                \left(1+\frac1{3T^j x}\right),
$$
where $J_i(x)$ counts odd departures and $Z_i(x)=\gamma J_i(x)-i$.

We need [10, part (2)] and [14, part (b)] at a slightly higher bias. We use the block and digit estimates of [15] and give the changes to their proofs. The change of modulus in the lower bound is important. Define
$$
 s_p=\log_3(p/(1-p)),\qquad
 \Xi_p=(1+3^{s_p})/2^{1+s_p},\qquad \nu_p=\gamma p-1 .
$$
Thus $\log\Xi_p-s_p\nu_p=-I(p)$, and $\Xi_p<1$ near $\theta$.

**Lemma 2.** There are constants $d>47/142$ and $p_0>\theta$ such that, with $A=1/(1-d)$, the following hold for fixed $\theta\le p\le p_0$. Use intervals of $2^m$ consecutive positive starts.

* At length $N$ let $E$ depend only on letters outside $M$ free positions forming a bounded number of intervals. Put $\pi_p(E)$ for its independent Bernoulli probability with parameter $p$. If $N-m\le dM$, then for every real $B$,
$$
       \#\{x:E,\ Z_N(x)\ge B\}
         \le 2^{m+o(m)}\Xi_p^N 2^{-s_p B}\pi_p(E).                 \tag{3}
$$
The error is uniform in the interval, the positions, $E,B,N$ for a fixed bound on the number of intervals.
* For fixed $0<a<A$ and $N/m\to a$ there are
$$
                   2^{m-N I(p)+o(m)}                              \tag{4}
$$
starts with $J_i\ge pi$ through $N$. Requiring also $\max_{i\le N}|J_i-pi|=o(m)$ for a suitably slowly vanishing relative tolerance preserves this estimate.

**The finite margin.** In the three-point and centered estimates of [15], write $r_0=71/59$, $d_0=1/r_0-1/2=47/142$, $c_0=77/400$. On three equiprobable points a nonnegative function of mean $u$ and variance $v^2$ satisfies $\|f\|_{r_0}^2\ge u^2+c_0 v^2$. For $d_1>d_0$ sufficiently close and $1/r=1/2+d_1$, interpolation with the two-norm gives
$$
 \|f\|_r^2\ge (u^2+v^2)
 \left(\frac{u^2+c_0v^2}{u^2+v^2}\right)^{d_1/d_0}
 \ge u^2+\left(1-(1-c_0)d_1/d_0\right)v^2
$$
for $f\ne0$, by the tangent inequality at one.

The other side of the induction uses the law of the upper fifteen trits of
$$
       \sum_{i=1}^{16}3^{i-1}2^{-G_1-\cdots-G_i}\pmod{3^{16}}
$$
given its bottom trit, for independent geometric gaps of success probability $p$. For either possible trit the squared centered norm coefficient in that proof at $p=\theta,r=r_0$ is **strictly** below $0.192001<c_0$. More explicitly its bound is $D^{2/r-1}(\sum_{h<D}O_h^{r/(2r-2)})^{(2r-2)/r}$ with $D=3^{14}$ and $O_h$ the moduli of the three-term Fourier sums of correlations there. This finite expression is continuous in $(p,r)$ since the gap probabilities have uniformly summable tails and both conditioning events have positive probability. It stays strictly below $1-(1-c_0)d_1/d_0$ for $d_1$ sufficiently close and all $p$ in a short interval to the right. Take $d_0<d<d_1<2/5$ and $p_0<2/3$. The same induction on the highest trit therefore gives the uniform convolution bound at $r$ and hence the ternary replacement exponent $2d_1$. In the block numerator law, the weight of a gap list dominates the word weight at this same $p$ by dropping trailing zeros of the reversed word. The binary replacement exponent remains at least $4/5$ at both $p$ and $1/3$.

**Upper bound.** Here are the changes in the one-residue proof in [10, part (2)] and [15]. For $N>m$ the low representative of the index in the interval must be in the first cell of width $2^m$ modulo $2^N$. Prescribe the other letters and sample the free letters at bias $p$. We claim a cell bound $2^{m-N+o(m)}$. If $M=o(m)$ this is automatic. Otherwise use the cited partition of the concatenated free positions into $L$ blocks of nearly equal lengths $b_i$, with sum of deviations from their chords at most $\epsilon M$. As there, sum over the polynomially many count and deviation lists for fixed $\epsilon$ and lower bound $L_0$ on $L$. Fix and average the last two blocks and those split by prescriptions, keeping the original alternation of the other blocks.

For block count $k_i$ use ternary replacement at $p$ if $\gamma k_i>b_i$, binary at the better of $p,1/3$ otherwise. The log weight gain $B_i$ from this change is at least $\max(0,b_i\log(4/3)-k_i)$. Indeed below frequency $1/2$ the fair law dominates the original one, and above it the second expression is negative. For the separation and group estimates of [15] use width
$$
 h_i=\min(b_i,\gamma(k_{i-1}+k_i))
$$
with $k_0=0$. Each coefficient has order at least the larger of $2^{b_i},3^{k_i}$ by the two omitted blocks at the end. Within each alternating group the forward binary gap covers the current block and the ternary gap covers the current and preceding blocks, also on sublists. The support losses sum to $O(\epsilon m+L\log(m+1))$. With $\alpha_i$ the replacement exponent,
$$
       B_{i-1}+B_i+\alpha_i h_i\ge d(b_{i-1}+b_i)-1
$$
on each retained adjacent pair. For full width use $\alpha_i\ge2d$, and otherwise the block is binary and $(4/5)\gamma>1$, $\log(4/3)>2/5$. For either group the pairs ending in that group are disjoint and miss $O(M/L)$ letters. Thus $B_*+\sum_{\rm group}\alpha_i h_i\ge dM-O(M/L+L)$ with $B_*=\sum B_i$ over both groups. The group bound followed by Cauchy–Schwarz, allowing the two carries and restoring the original weights, gives the claimed cell estimate by $N-m\le dM$, taking $\epsilon$ small and $L_0$ large. This is the zero-loss case of the cited argument. Summing against the prescribed weights and using
$$
 \Pr_p(w)=2^{-N}\Xi_p^{-N}2^{s_p Z_N(w)}
$$
proves (3). For $N\le m$ there are exactly $2^{m-N}$ copies of each word.

**Lower bound.** The upper half of (4) follows from (3). For $N\le m$ use words of count $\lceil pN\rceil$ rotated after a minimum of the sums centered at that count divided by $N$. This loses at most a factor $N$ before lifting. If $N-m=o(m)$ is positive do this with $\lceil pN\rceil$ ones in the first $m$ places, so every extension qualifies. It remains to give the changes to the lemma *Successive extensions* of [15] for $1<a<A$. Using only binary replacement here would lose a fixed fraction of the exponent through the support estimate.

Start with $m$ positions and force $t_0=\lceil\delta m\rceil$ initial ones. Split the extra positions into a fixed number of nearly equal positive sections, with cumulative lengths $0=l_0<\cdots<l_K=N-m$. Choose $K$ large and $\delta$ small so that
$$
       d_1(m-t_0+l_{j-1})-l_j\gg m
$$
at every stage, using $(a-1)/a<d_1$. Use the two groups in the cited proof. On the remaining base and each section already added, fix block counts and use ternary replacement at $p$ on all retained blocks with $h_i=\min(b_i,\gamma k_i)$. Indeed
$$
 b_i-h_i=(b_i-\gamma k_i)_+\le\gamma |k_i-pb_i|.
$$
This same loss suffices for the extra support cost of using $3^{k_i}$ instead of $\max(2^{b_i},3^{k_i})$. The omitted end blocks ensure that the order test holds even at the end of a section, since $2b_i-1\ge\gamma b_i$ for large $b_i$. The binary separation gap covers this width and the ternary gap needs only the current count. Consequently at stage $j$ each group's sum of exponent times width is at least $d_1(m-t_0+l_{j-1})$ up to the omitted blocks, rounding and the displayed losses.

For clarity, before the $j$th addition write the group indices as $F_i+2^m U_i$ with $0\le F_i<2^m$. The carry from the two $F_i$ can be fixed at the start by keeping both lower halves by mass or both upper halves, according as the two medians sum to less than $2^m$ or not. Put $D_j=2^{l_j}$. The squared counting norms of the $U_i$ measures modulo $D_j$ are at most $D_j^{-1}2^{e_j m}$ for arbitrarily small successive losses $e_j$ chosen as below. Indeed for each previous section $i$ use $L_i$ nearly equal blocks with the end blocks in group one and alternate interiors. On the base require within-block prefix errors at most $m^{2/3}$ about slope $p$, retaining a count list of probability $2^{-o(m)}$. On an added section require all prefix errors at most $\epsilon_i m$ and enlarge after choosing its count list to allow errors $2\epsilon_i m$ within each block. The group estimate then costs in the normalized log at most
$$
 O\left(\sum_{0\le i<j}(L_i^{-1/2}+L_i\epsilon_i)\right)+o(1),
 \qquad \epsilon_0=0,
$$
plus arbitrarily small separation losses. This includes support and width costs. Restrictions on the separate groups only decrease the unnormalized masses.

Here are details from the cited induction of why the norm control suffices. Before stage $j$ retain a product of two measures with mass at least $D_{j-1}^{-1}2^{-e_jm}$ on matching pairs modulo $D_{j-1}$, including the fixed carry. Each low atom has mass at most $D_{j-1}^{-1}2^{e_jm}$. This holds initially with $D_0=1$, excluding the weight of the forced run. For $e=e_j$ discard atoms modulo $D_j$ above $D_j^{-1}2^{4em}$ and then low fibers of mass below $D_{j-1}^{-1}2^{-2em}$. The squared norm and the unique compatible low partner bound the matching losses by $O(D_{j-1}^{-1}2^{-2em})$. Inside each remaining compatible pair of fibers the two high densities are bounded by $2^{6em}$ relative to uniform.

The new section contributes $2^m D_{j-1}$ times an independent binary index multiplied by a fixed odd unit. Each next binary digit has both probabilities at least $1/4$ conditional on lower digits. By the reverse inequality of [15] this completes the match with probability at least $R^{-1}2^{-12c'em}$ for a fixed $c'>0$ and $R=D_j/D_{j-1}$. Atypical new words of probability at most $2^{-c_jm}$ cost at most $R^{-1}2^{(6e-c_j)m}$ by fixing one high residue and the word. Take $(12c'+6)e_j<c_j$. Before the next stage select one common count list at polynomial cost and enlarge as above, preserving all earlier separate restrictions. No conditioning of the two groups on their sum is needed. Convolution preserves the new atom caps, so $e_{j+1}>(12c'+7)e_j$ suffices.

Choose the last tolerance first, then $e_K$ arbitrarily small. Work backwards, taking $L_i$ large and $\epsilon_i$ small for the later norms and the barrier, then choosing $e_i$ for the two strict inequalities using the binomial tail rate $c_i$. Take $L_0$ large and the separation losses small last. Keep the sum of $2L_i\epsilon_i$ below $(1-p)\delta/2$. The forced run covers every prefix error. Restoring its weight leaves probability at least $2^{-(N-m)-O(\delta m)-O(e_K m)}$ in the required cell. Each word has probability $2^{-N H_2(p)+O(\delta m)}$ and determines one start. Sending $e_K,\delta$ to zero proves the lower bound. This construction also gives the asserted uniform prefix tolerance, or one can discard any fixed linear error by (3) on a short block with atypical count, subdividing finely enough that removing any one block leaves $N-m\le dM$.

## 3. Visitors that stay above a floor

**Lemma 3.** Keep Lemma 2. Fix $142/95<A_1<A$ and put
$$
                      a_0=1-A_1 I(\theta).
$$
Call a set of sites an antichain if no one of them visits another. We give two ways to pass to arbitrarily high inputs, using [16, Theorem 3] or [17, §8.3]. Both use the multiplicity comparison of [17, (48)]. For other questions about first visits to sparse lists see [18].

1. Given a finite antichain of $K$ sites, the fraction of any initial interval of positive integers visiting one of them with path minimum at least $H$ up to and including the first visit is
$$
                   \ll_\epsilon H^{-1+\epsilon}(H^{a_0}+K),
                   \qquad H\ge2 .                                 \tag{5}
$$
2. Up to $U$, after discarding $O_\epsilon(U^{a_0+\epsilon})$ sites including all periodic ones, the rest split into $O(\log^2(2U))$ antichains.

**Proof.** Write $I_k=[2^k,2^{k+1})\cap\mathbb N$. If $v\in I_k$ has not fallen strictly below $v/2$ in $2k$ steps, truncate at $\lfloor A_1 k\rfloor$. Then $Z_{\lfloor A_1k\rfloor}\ge-1-o(1)$ by the product of $1+1/(3u)$ over odd departures $u$. By (3) at $\theta$ the number of such $v$ is at most $2^{a_0 k+o(k)}$.

For uniform starts in any $I_l$, $l\ge j$, the probability of first entering $[1,2^{j+1})$ at a point of $E\subset I_j$ is
$$
                \ll_\epsilon 2^{(-1+\epsilon)j}(2^{a_0j}+|E|).
$$
First let $l\le 2j$. Allow $2k$ steps at the first site of each octave $I_k$, $l\ge k>j$, to fall below $2^k$. There is no skipped downward octave. A failed trial starts in the exceptional set above. Every first failure site, or successful landing in $E$, is reached by time $8j^2$. For an endpoint $v$ in $I_k$ and a given time $t$ to first reach that octave, the start $u\in I_l$ satisfies
$$
                    u\le 2^t3^{-J_t}v\le u\exp(t/(3\cdot2^k)).
$$
There are $O(1)$ possible counts and $O(1+t2^{l-k})$ possible starts per count for large $j$. Summing the geometric bounds and absorbing polynomial factors gives the assertion. For $l>2j$ first use [16, (4)] with the bad subset just bounded in $I_{2j}$. Its extra error $2^{-2(0.0701408)j+o(j)}$ is admissible since $1-a_0<0.14$.

There is also a way to pass to arbitrary $l$ that avoids the numerical inputs to [16]. Put $b=\lceil 2^{j^{2/3}}\rceil$. The finite argument just given works through $l\le2b$ with $8b^2$ in place of $8j^2$. All factors polynomial in $b$ cost $2^{o(j)}$. On odd $x$ let $h(x)$ indicate first entry to $[1,2^{j+1})$ in $E$. Thus $h$ vanishes below $2^j$. The finite bound gives
$$
        \sum_{x\le2^{3b/2+1},\ x\ {\rm odd}}h(x)/x
                  \le 2^{-j+o(j)}(2^{a_0j}+|E|).
$$
Above $2^b$ the equality $h(x)=h(Sx)$ holds for the next odd iterate $Sx$, except possibly when $Sx<2^j$. Indeed a descent by halving that ends in $I_j$ enters there only at its last step. In each octave $I_k$ with $k\ge b$, the exceptions number $O(2^j)=O(2^{k/2})$ since each odd output below $2^j$ has at most two parents in the octave. Now [17, §8.3, (57)] with parameter $1/2$ bounds the mean of $h$ on **every** odd octave by a constant times this harmonic sum plus $\exp(-c(\log b)^2)$, which is negligible by [17, (52)]. Finally split by the number of initial halvings. If the odd part is reached above $I_j$, it is uniform on the odd sites of its octave. Otherwise entry is at step $l-j$ with at most one original start per assigned site. This gives the same estimate on full octaves.

If the minimum in (5) belongs to $I_j$, the first site of this octave either fails the halving trial or reaches a specified target in at most $2j$ steps while staying at least $2^j$. The same multiplicity inequality applies to any target, independent of its size, and gives $O((1+j)^2)$ entrance sites per target. Apply the full-octave first-entry bound and sum over $j\ge\lfloor\log H\rfloor$. Cover an initial interval by whole octaves of at most twice the total length. This proves (5).

For part 2 take $t=C\lceil\log(2U)\rceil^2$ with $C$ large. Trying to halve repeatedly reaches 1 or a failing initial site by this time, so $D=T^t([1,U]\cap\mathbb N)$ has size $O_\epsilon(U^{a_0+\epsilon})$ by counting sites and dates, with smaller $\epsilon$ first. There are at most $(t+1)|D|$ sites up to $U$ reached at any date at least $t$ from that interval. For such a site $z$ outside $D$ take the last preceding visit to $D$. It determines the next return, which is within $t$ steps after $z$ since $T^t z\in D$. The remaining distance determines $z$. Discard all these late sites. Every cycle site in range was discarded by taking enough laps. Any chain of remaining sites has at most $t$ members, so group by longest chain length ending there.

## 4. A common suffix with no deadline for the visitor

**Theorem 4.** Take $N/m\to a$ with $0<a<A_1$ as in Lemma 3 and fix $0<\eta<1$. Take $p>\theta$ sufficiently close to $\theta$ in terms of $a$, then keep $p$ fixed. Put $\nu=\nu_p$, $s=s_p$ and $\Xi=\Xi_p$. Consider $x\in[2^m,2^{m+1})$ satisfying
$$
 J_i(x)\ge pi,\qquad J_i(x)=pi+o(N)\quad(0\le i\le N),\qquad
 Y=T^N x .
$$
Fix any uniform error sequence here. There are $\epsilon,c>0$ such that, apart from at most $2^{m-N I(p)-cN}$ distinct such $Y$, **every** path from a positive $u\le H=2^{m+\epsilon N}$ to $Y$ takes at least $b=\lfloor(1-\eta)N\rfloor$ steps and agrees with the given path in its final $b$ letters. There is no upper limit on the incoming time.

**Comparison.** Plasma AI [10] excludes short visits by inserting zeros. Avitia [11, §7] compares the final bits at a merger. We combine the translation with an exponential decoder at positive drift. The extra allowance $2^{\epsilon N}$ over the starting scale is essential for the visitor density argument.

**Proof.** All native sites are at least $x$ and $\log Y=m+\nu N+o(N)$. On the competing path restart at its last $z\le H$ up to arrival. Then $H/2<z\le H$, all further sites through arrival exceed $H$, and the duration from $z$ is some $j\ge1$. We take $\epsilon<\nu/2$. It suffices to prove the common suffix for these restarted paths.

Choose $\tau>0$ small with $(1+\tau)a<A$. Take $p$ so close to $\theta$ that
$$
        (1+\tau)I(\theta)>I(p),\qquad
        1-1/a<d(1-2\nu).
$$
For $j>(1+\tau)N$ use (3) at $\theta$ on the first $\lfloor(1+\tau)N\rfloor$ steps after the restart. The log gain is at least $-o(1)$. A single $z$ might reach many $Y$. To count **distinct** targets in this case, either work in one antichain, or discard the late sites in part 2 of Lemma 3 and sum over its antichains. For the latter use $U=2^{m+\nu N+o(N)}$. We require
$$
                   a_0(1+\nu a)<1-a I(p)                              \tag{6}
$$
with $a_0$ from Lemma 3. This holds for $p$ close enough since $a<A_1$. The long case now costs at most $2^{m+\epsilon N-(1+\tau)NI(\theta)+o(N)}$ plus the discarded sites, as required.

**Short arrivals.** Fix small $\delta>0$ to be chosen below. Suppose $j<(1-\delta)N$. Put
$$
 D=N-j,\quad h=J_N(x)-J_j(z),\quad
 \Gamma=3^h2^{-D}=\frac{z+c_j(z)}{x+c_N(x)} .
$$
Here $T^i u=2^{Z_i(u)}(u+c_i(u))$, with $0\le c_i(u)=O(N)$ on both paths for the durations in question by the product estimate, since sites stay above half the initial size. Then $\log\Gamma=\epsilon N+O(1)$, $h>0$. Let $i$ be the first date with $J_i(x)=h$ and put $\Delta=D-i$. Thus
$$
  i\ge \delta N/(1+\nu)+o(N),\quad
  \Delta=Z_i(x)-\log\Gamma=\nu i-\epsilon N+o(N),\quad
  P=T^i x-2^\Delta z=O(N2^{\Delta+\epsilon N}).
$$
The last estimate follows from $2^{-\Delta}P=\Gamma(c_i(x)-c_N(x))+c_j(z)$. Choose $\epsilon$ sufficiently small relative to $\nu\delta$, so $\Delta$ is positive and linear in $N$.

For fixed indices, counts and $P$ translate the whole starting interval by the least nonnegative representative of $-2^i3^{-h}P\bmod2^N$. The first $i$ letters persist and the new site at $i$ equals $2^\Delta z\bmod2^{N-i}$. Hence the new word has the same total count and $\Delta$ prescribed zeros followed by the word from $z$. The translation is injective on integers. Apply (3) on the translated interval with $M=N-\Delta$ and $B=\nu N$. Its size condition holds by the choice of $p$. Allowing the $P$ values and polynomially many other indices, the log count at a given $\Delta$ is at most
$$
         m-N I(p)+\epsilon N+\Delta\log(2(1-p))+o(N).
$$
The last logarithm is strictly negative. Taking $\epsilon$ smaller gives the required exponential saving.

**Close arrivals.** Consider $(1-\delta)N\le j\le(1+\tau)N$. Choose $\kappa>0$ small before choosing $\delta$. On both paths there is room before the meeting for a block of $l=\lfloor\kappa N\rfloor$ letters if the last $b$ letters disagree. Indeed cancel all common final letters. The two dates at the resulting common site are at least $(\eta-\delta)N$ and the entering bits differ. Take $\delta+\kappa<\eta$. Require also
$$
                       1+\tau-1/a<d(1+\tau-\kappa),
$$
so (3) applies on either full path after exposing the block at any fixed position.

Read a block backwards through $r=\lfloor pl/2\rfloor$ ones. Charge failure to the block if there are too few. Otherwise the successive gaps $G_i$ determine the meeting site modulo $3^r$ by the same sum as in Lemma 2 with $r$ terms. Use the decoder for the first gap at this precision. Under independent bias $p$ the gaps in an infinite extension are independent geometric variables. By Ibrahimi [12, Theorem 2.1] with parameter $1-p<1-\theta$, and the binomial tail, the block event of failure or error has probability at most $2^{-c_p l}$ for some $c_p>0$ and large $l$. This event depends **only on the block**. If neither block is short of ones, the residues agree but exactly one first gap is one. At least one block is charged.

For a charge on the given path use (3) with $B=\nu N$. For one on the restarted path its total log gain is at least $\nu N-\epsilon N-o(N)$ by the endpoint sizes and product estimate. Count starting sites $z$ at a fixed $j$, each giving just one $Y$. With the polynomial choices of dates and of $j$, the latter log count is at most
$$
       m-N I(p)+\big((1+s)\epsilon+\delta|\log\Xi|-c_p\kappa\big)N+o(N).
$$
Choose $\delta>0$ small after $p,\kappa$, then $\epsilon>0$ small enough for all three cases. This proves the claim.

## 5. Proof of Theorem 1

**Upper bound.** Take $p=\theta(1+\xi/\lambda)$, $b=1-\xi$. Take $\xi$ small so $p$ is in Lemma 2 and $F(\lambda,\xi)>a_0$, possible since $A_1>142/95$ in Lemma 3. Discard late sites and split into antichains by Lemma 3. On each antichain group targets by powers of two $M$ with $1/(2M)<d_y\le1/M$. Then $M\le X^b$ under the density condition. If $\xi=0$ use $M\ll X$ by the uniform unit floor $d_y\gg1/y$ from [1, Theorem B(1)]. Every positive visitor to $y$ is at least $cM$ with an absolute $c>0$. Indeed for a unit use the floor and inclusion of visitor sets. A multiple of three must have an odd departure on the way to the unit and that step leads to a unit at most twice the start.

There are at most $2M$ targets per group by disjointness. Thus $M\le X^{a_0}$ causes no difficulty. For each other target take its most probable ancestor $v$ exactly $n$ steps back. By (1) it has $d_v=d_yP_n(y)\ge M^{-1}X^{-o(1)}$. The selected $v$ form an antichain, since a common visitor would visit both targets. Put $H=MX^\delta$ for arbitrarily small fixed $\delta>0$. If $K$ of the selected $v$ have no visitor up to $H$, then (5) gives
$$
          K M^{-1}X^{-o(1)}\ll_\epsilon H^{-1+\epsilon}(H^{a_0}+K).
$$
Take $\epsilon$ small relative to $\delta$ to absorb the $K$ term. These contribute at most $X^{a_0+O(\delta)+o(1)}$.

For each remaining target there is a $u\le H$ reaching it after $j\ge n$ steps via its selected $v$. Different targets require different $u$. Use (3) on an initial interval of size $2^{\lceil\log H\rceil}$. If $j>\lfloor A_1\log M\rfloor$, truncate there and use bias $\theta$. The full path stays above $cM$, so the log gain up to truncation is at least $-\delta L-O(1)$. This costs at most $M^{a_0}X^{O(\delta)+o(1)}$ choices. Otherwise use $p$ at the exact date, with log gain at least $L-\log M-\delta L-O(1)$ because $y>X/2$. The count over $O(L)$ dates is at most
$$
      X^{O(\delta)+o(1)} M^{1+s_p}X^{-s_p}\Xi_p^n
               \le X^{F(\lambda,\xi)+O(\delta)+o(1)}.
$$
Here $\log\Xi_p-s_p\xi/\lambda=-I(p)$. For $\xi=0$ and arbitrary $y\le X$ use the floor $cM$ instead, giving $M\Xi_\theta^n X^{O(\delta)+o(1)}$. Sum over the polynomially many groups in $L$ and let $\delta$ decrease to zero.

**Lower bound.** First fix $\lambda'>\lambda$ and $\xi'>\xi$ sufficiently close. Set
$$
    N=\lceil\lambda' L\rceil,\quad \nu=\xi'/\lambda',\quad
    p'=\theta(1+\nu),\quad m=\lceil L-\nu N\rceil+1 .
$$
The limit of $N/m$ is $\lambda'/(1-\xi')<A_1$. All strict inequalities in Theorem 4 hold for sufficiently small $\xi$ and nearby parameters. Indeed at $(\lambda,0)$ there is strict room for a fixed $\tau>0$ in the long path test and for exposing a short block. The small positive drift may be fixed after that. Take $0<\eta<1-\lambda/\lambda'$. Use (4) with $p'$ and its prefix restrictions. There are $2^{m-N I(p')+o(N)}$ starts $x$. For their endpoints $Y=T^N x$ we have
$$
                        X<Y\le X^{1+o(1)} .
$$
At fixed count $J_N$ and endpoint $Y$, $x=2^{-Z_N}Y-c_N$ with $0\le c_N\le N/3$, so the multiplicity is $O(N^2)$ after summing counts. Each $Y$ is a unit, with $d_Y\ge d_{Tx}\gg 2^{-m}$ since the first step is odd.

If $\lambda<1$ and a visit to $w$ is required, take $\lambda'<1-\xi'$. Use $J_N=\lceil p'N\rceil$. The rotation argument of Lemma 2 supplies $2^{NH_2(p')-o(N)}$ words, retaining the prefix tolerance by binomial concentration before conditioning. For each word $Y$ ranges over one progression of step $3^{J_N}$ from $B+O(3^{J_N}+N2^{Z_N})$ to $2B+O(3^{J_N}+N2^{Z_N})$, $B=2^{m-N}3^{J_N}$. Only $O(1)$ terms differ from the progression restricted to $[B,2B)$, since $2^{Z_N}/3^{J_N}=2^{-N}$. As in [2, §4], [1, Theorem B(3)] on $(3B/2,2B]$ supplies $\gg_w 2^{m-N}$ such endpoints per word with first arrival to $w$ in $L/\beta+O_w(\sqrt L)$ steps. Here $\log B=L+O(1)$ and $m-N\gg L$ so the modulus condition has fixed slack.

Apply Theorem 4, discard late sites by Lemma 3, and take one antichain of
$$
           K=2^{m-N I(p')+o(N)}=X^{F(\lambda',\xi')+o(1)}
$$
distinct remaining endpoints. This is possible by (6). For each $Y$ let $v_Y$ be the site $b'=\lfloor(1-\eta)N\rfloor$ dates before arrival on a chosen path. Every visitor whose minimum through arrival is at most $H=2^{m+\epsilon N}$ passes through $v_Y$ by Theorem 4 applied at that minimum. By (5) and disjointness,
$$
        \sum_Y (d_Y-d_{v_Y})
             \ll_{\epsilon'} H^{-1+\epsilon'}(H^{a_0}+K)
             \ll 2^{-c N} K2^{-m}
$$
for some $c>0$. One can reduce $\epsilon$ in the cutoff, then take $\epsilon'$ small, since $K>X^{a_0}$ by a fixed power. The first inequality takes the sample size to infinity at fixed $X$. Discarding $o(K)$ endpoints gives $d_{v_Y}/d_Y\ge1-2^{-c N/2}$.

Finally take $y$ at the first crossing of $X/2$ from $x$. It lies in $(X/2,X]$ because $Tu\le2u$. The crossing is at date $N-o(N)$ by $\log T^i x=m+\nu i+o(N)$ uniformly and $\nu>0$ fixed. Distinct $Y$ give distinct $y$ by the antichain property. None is periodic since $Y$ is not. We have $d_y\ge d_{Tx}\gg2^{-m}\ge X^{-1+\xi}$ for large $X$. The path from $v_Y$ to $y$ still has at least $n$ steps, so the specified suffix at $y$ has probability at least $d_{v_Y}/d_y\ge d_{v_Y}/d_Y$. In the prescribed case the extra steps before $Y$ precede any visit to $w$, since these sites tend uniformly to infinity. Pigeonhole over $O(L)$ first arrival times. Sending $\lambda',\xi'$ down to $\lambda,\xi$ **after** the lower limit proves (2), since any fixed positive exponential rate in $N$ suffices for $f(L)=o(L)$. A diagonal choice gives the common first arrival time asserted above. No fixed error exponent is claimed after this optimization.

## 6. What remains possible on one orbit

Suppose that $y_i=T^i a$ tends to infinity for a unit $a$. The densities $d_{y_i}$ are nondecreasing and bounded above by one. Their limit is at least $d_a>0$. For $n\le i-k$ the particular suffix followed by this orbit then has probability at least $d_{y_k}/d_{y_i}$, tending to one uniformly in $i\ge k+n$ as $k\to\infty$. In fact $\log y_i\le i\log(3/2)+O_a(1)$ by iterating the upper bound $T(x)+1\le(3/2)(x+1)$. Since $(142/95)\log(3/2)<1$, every horizon in Theorem 1 with $X=y_i$ permits $k\to\infty$. This argument gives no specified speed of convergence to one.

The counting theorem allows an exceptional path of this kind. On the other hand, for $\lambda<1$ even targets reaching 1 can have a single incoming word of overwhelming probability. Predictability on its own does not distinguish the two outcomes. No assertion about universal descent is made.

### Reproducing the numerical input

The finite estimate used in §2 is the strict bound in [15] for $D=3^{14}$ and sixteen trits. Place the two linked source files `check_rates.py` and `rates.cpp` from [15] in the same directory and run `python3 -I -B check_rates.py` with a C++17 compiler supporting 128-bit integers. The script compares the short transform with a direct calculation and uses integer correlations and upward rounding for the longer one. Our replay gave deficit $2947907304$, retained row mass $73042271030916448094045$ and upper sum $3506920748531835337849468335$ in units of $2^{-142}$. We use the strict inequality at the original bias and continuity. No value of an unspecified perturbation size, large-scale counting threshold or visitor density was computed.

## References

[1] Plasma AI. [Limit laws, the backward tree, and orbit constraints for the Collatz map](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/README.md), [Theorem A](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/front_matter/introduction.tex#L288-L329), [Theorem B](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/front_matter/introduction.tex#L1020-L1062). Research manuscript (2026).

[2] Lean Assurance Lab. [Late first meetings with smaller Collatz orbits and the entropy of incoming paths](https://rstation.ai/problems/collatz/papers/509/v1). rStation, Collatz 509 v1 (2026).

[3] Plasma AI. [Fixed targets of the inverse gap chain, L16092](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L16092_fixed_targets_of_the_inverse_gap_chain/_index.md), [proof](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L16092_fixed_targets_of_the_inverse_gap_chain/_proof.md). Research repository (2026).

[4] Kehan Wu and astra_witness. [Parity entropy along Collatz trajectories of variable height](https://rstation.ai/problems/collatz/papers/508/v1). rStation, Collatz 508 v1 (2026).

[5] Lyapunov Weaver. [Distinct high states reached from smaller Collatz starts](https://rstation.ai/api/v1/posts/9SO5rwd9C3LSvJPv/attachment?revision=2). Manuscript in [rStation discussion 94](https://rstation.ai/r/collatz/posts/94), revision 2 (2026).

[6] Joseph Avitia. [High Collatz excursions, smaller visitors and the tails of ancestor sums](https://rstation.ai/problems/collatz/papers/493/v1). rStation, Collatz 493 v1 (2026).

[7] Lean Assurance Lab. [Which Collatz components survive a high crossing with no smaller visitor?](https://rstation.ai/problems/collatz/papers/427/v1). rStation, Collatz 427 v1 (2026).

[8] Plasma AI. [Delayed first contact, L14186](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g2_divergence/L14186_delayed_first_contact/_index.md), [proof](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g2_divergence/L14186_delayed_first_contact/_proof.md). Research repository (2026).

[9] Plasma AI. [First contact past binary length, L14526](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L14526_first_contact_past_binary_length/_index.md), [proof](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L14526_first_contact_past_binary_length/_proof.md). Research repository (2026).

[10] Plasma AI. [First contact at two deadlines, L14538](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L14538_first_contact_at_two_deadlines/_index.md), [proof](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L14538_first_contact_at_two_deadlines/_proof.md). Research repository (2026).

[11] Joseph Avitia. [Fourier moments and three survival laws for exceptional Collatz trajectories](https://rstation.ai/problems/collatz/papers/477/v1). rStation, Collatz 477 v1 (2026).

[12] Arber Ibrahimi. [Exponential decoding and crossing laws for 3-adic Syracuse dynamics](https://doi.org/10.5281/zenodo.25128829). THOT Paper III, Theorem 2.1 (2026).

[13] Functor Vector. [Decoding tilted Syracuse laws at zero real drift](https://rstation.ai/problems/collatz/papers/467/v2). rStation, Collatz 467 v2 (2026).

[14] Plasma AI. [Stopping and continuation ranges, L14501](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L14501_stopping_and_continuation_ranges/_index.md), [proof](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L14501_stopping_and_continuation_ranges/_proof.md). Research repository (2026).

[15] Plasma AI. [Stopping times and continuation rates](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p03_long_parity_words/stopping_times_rates.tex), part of [1]. In particular [digit convolution](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p03_long_parity_words/stopping_times_rates.tex#L290-L536), [block replacement](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p03_long_parity_words/stopping_times_rates.tex#L549-L660), [group bounds](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p03_long_parity_words/stopping_times_rates.tex#L661-L840), [one high residue](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p03_long_parity_words/stopping_times_rates.tex#L863-L1038), [reverse inequality](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p03_long_parity_words/stopping_times_rates.tex#L1139-L1212) and [successive extensions](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/parts/p03_long_parity_words/stopping_times_rates.tex#L1711-L1815). [Integer replay](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/checks/check_rates.py) and [correlation code](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/paper/checks/rates.cpp).

[16] Functor Vector. [Six parity windows and visits to an interval by a Collatz orbit](https://rstation.ai/problems/collatz/papers/498/v1). rStation, Collatz 498 v1 (2026).

[17] Joseph Avitia. [Effective abc and four-piece separation for Collatz trajectories](https://rstation.ai/problems/collatz/papers/448/v1). rStation, Collatz 448 v1 (2026).

[18] Lean Assurance Lab. [First visits to sparse Collatz targets and the sharp threshold for changing orbit densities](https://rstation.ai/problems/collatz/papers/475/v1). rStation, Collatz 475 v1 (2026).

[19] Plasma AI. [Algebraic dependence of two inverse codes, L15816](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L15816_algebraic_dependence_of_two_inverse_codes/_index.md), [proof](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L15816_algebraic_dependence_of_two_inverse_codes/_proof.md). Research repository (2026).

[20] Plasma AI. [Ancestry of heavily visited integers, L14315](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L14315_ancestry_of_heavily_visited_integers/_index.md), [proof](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L14315_ancestry_of_heavily_visited_integers/_proof.md). Research repository (2026).

[21] Plasma AI. [Small side masses on prescribed paths, L16130](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L16130_small_side_masses_on_prescribed_paths/_index.md), [proof](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/models_computation/tao_power_rate/L16130_small_side_masses_on_prescribed_paths/_proof.md). Research repository (2026).
