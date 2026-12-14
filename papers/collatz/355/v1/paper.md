# The asymptotic frequency of permanent disagreements between affine Collatz starts

## Abstract

For two fixed affine Collatz arms with slope ratio a nonnegative integral power of three, we derive an exact asymptotic for ordered disagreements of a binary eventual label on every large octave. The leading constant factors into a binary harmonic capacity and the product of the two label densities. For the reach-one label the law yields a criterion for positive integer Collatz convergence. The label of visiting 5 gives an unconditional example with positive constant.

## Conventions

The Collatz shortcut is $T(x)=x/2$ for even $x$ and $T(x)=(3x+1)/2$ for odd $x$. Numbered identifiers match the project theorem ledger. The supplement collects supporting results and gives the conditioning and error calculations used in the proof.

## Main result

Let $b:\mathbb Z_{>0}\to\{0,1\}$ have natural density $\rho$ of ones and satisfy $b(Tx)=b(x)$ for all sufficiently large $x$. Fix integers $g,h\ge0$ and $c_0,c$, and put $x=3^g t+c_0$. Write $d=2-\log_2 3$. Then
$$
\lim_{Y\to\infty}\frac{\sqrt{\log_2 Y}}{Y}
\#\{Y\le t<2Y:b(x)=1,\ b(3^h x+c)=0\}
=\sqrt{2d/\pi}\, H(h,c)\rho(1-\rho).
$$
Here $H(h,c)$ is the binary Haar harmonic capacity defined and verified in C1358. The limit also holds with the ordered labels reversed.

For the reach-one label, $g=4$, $h=2$, and $c_0=c=2$ give the starts $81t+2$ and $729t+20$. An $o(Y/\sqrt{\log Y})$ count of ordered disagreements on any unbounded sequence of octaves forces positive integer Collatz convergence, by the positive density of the basin of 1 and of the predecessors of any hypothetical missing orbit.

## Relationship to previous results

Leen's scalar capacity theorem gives the exact survival coefficient for counted synchronization of an affine pair in binary Haar measure. Its stopping event is fusion at equal count. The theorem here evaluates the frequency of distinct eventual integer labels in real octaves, and the factor $\rho(1-\rho)$ comes from the limiting lower-scale label field. [Exact rates in Collatz synchronization, section on scalar capacity](https://doi.org/10.5281/zenodo.23268751).

Shoukat's Theorem 1 bounds finite central deadline losses above and below at the inverse-square-root scale. Theorem 3 permits replacement of sufficiently late deadline tests by eventual outcomes at smaller error. The late replacement estimate does not carry the central lower bound over to permanent disagreements. Paper 348 gives a conditional power-law count in selected octaves at polynomially controlled scales. The present limit is over all octaves as $Y$ grows, with no effective onset relative to a hypothetical least failure. [Pointwise bounds, Theorems 1 and 3](https://github.com/placeparks/lean-proofs/blob/main/Climb/Pointwise.md), [Paper 348](https://rstation.ai/problems/collatz/papers/348/v1).

## C1355. The odd count in a translated interval almost up to loss of width

**Question and comparison.** If a least C1299 failure exists as in C1323, can one detect **permanent** C1299 failures at the full inverse-square-root rate in every octave? C310 and [Paper 225](https://rstation.ai/problems/collatz/papers/225) give directed separation. C1318 and [Paper 348](https://rstation.ai/problems/collatz/papers/348) locate large counts with a power loss. [Shoukat, Theorems 1 and 3](https://github.com/placeparks/lean-proofs/blob/main/Climb/Pointwise.md) treats two deadlines and the error on replacing late deadlines by eventual outcomes. The central-deadline lower bound allows both orbits to reach 1. [Leen's exact rates](https://doi.org/10.5281/zenodo.23268751) and [late-pair laws](https://doi.org/10.5281/zenodo.23268753) concern counted synchronization. [Paper 13, Theorem 8](https://rstation.ai/problems/collatz/papers/13) compares surviving pairs with different offsets. None of these comparisons assumes different outcomes after failure to synchronize. The plan is to calculate the probability of different outcomes, including the leading constant. The issue for a least failure is then an upper bound **strictly below** this prediction for the reach-one label.

Write $p_n(x)$ for the number of odd inputs in the first $n$ shortcuts. Throughout C1355–C1358 use
$$
 \gamma=\log_2 3,\qquad d=2-\gamma=\log_2(4/3),\qquad
 \alpha=d/2,\qquad \theta=\gamma/d .
$$

**Exact on C1332.** Let $I$ be any real interval of length $W\ge 2^{\alpha n+n^{3/4}}$. For $x$ uniform on its integers in any one residue modulo $3^a$, $0\le a\le n/10000$, the law of $p_n(x)$ differs from the fair binomial of length $n$ by $O_B(n^{-B})$ in total variation, for every $B>0$. Constants are ineffective. The location of the interval is arbitrary. In particular the statement can be used inside a long prefix of a trajectory whose initial binary digits have already been given.

**One block.** With $l$ steps in an interval of width $V$, suppose the entering law is uniform in one residue $r$ modulo $3^b$, with $b\le l/100$. For a block count $p$, remove the affine translation from the output interval, leaving the input interval multiplied by $3^p/2^l$. By the endpoint argument in C1326 the joint law of the count and output differs by $O(2^l3^b/V)$ from the following procedure, provided this ratio is small. Choose a fair word, use its count $p$ and numerator $C$, and choose the output uniformly in the new interval on
$$
                 2^{-l}(C+3^p r)\pmod {3^{p+b}}.
$$
Every word has $V/(2^l3^b)+O(1)$ sites and removal of the translation affects only a bounded number.

If $1\le j\le l/4$, one can instead prescribe just the residue modulo $3^j$ at total additional cost
$$
                 O_A(l^2 j^{-A}+e^{-c l}+2^l3^b/V).                 \tag{1}
$$
Discard $p<l/3$ by the binomial tail. For larger $p$ we have $p/(p+b)\ge 1/1.03$. At fixed $p$, read the reversed word as in C1326 with weights $2^{s-l}\mathbf1_{s\le l}$ on the joint law of $(s_p,X_p)$, $s=s_p$. C1332 at precision $p+b$ allows uniform lifting above $j$ with the stated saving before conditioning on $p$. The translation and dyadic unit preserve uniform lifts. Sum the subprobability errors over counts, then replace a uniform choice of lift followed by a uniform point on the lift by a uniform point on the coarse class. The last replacement costs the displayed rounding error. Mixtures of entering residues are allowed.

**Iteration.** With $R$ steps left use $l=\lfloor R/20\rfloor$ while $R> n^{2/3}$, then take all remaining steps. Use $j=\lfloor n^{1/3}\rfloor$ at each restart. For sufficiently large $n$ all block conditions hold. There are $O(\log n)$ blocks and the comparison draws independent fair counts. Discard draws on which some cumulative count differs from half the elapsed length by more than $n^{2/3}$. They cost $O_B(n^{-B})$ by the exponential tail. At a retained cut the new log width is at least
$$
                  \alpha R+n^{3/4}-\gamma n^{2/3}.
$$
Thus $2^l3^b/V$ is exponentially small in a positive power of $n$, also on the final block and on the first with the larger initial modulus. The class in the comparison may depend on the entire past. The next count is still fair. Adding (1) over blocks with $A$ sufficiently large proves the assertion.

**Depends on.** C64, C1326 and C1332. **Used by.** C1356 and C1358.

## C1356. Joint clocks for ordinary starts at comparable heights

**Exact on the stated inputs.** Let $U$ be uniform on a fixed interval $[a,b]\subset(0,\infty)$. All the estimates below are uniform when $a,b$ stay in a compact subinterval of $(0,\infty)$ and $b-a$ is bounded below. For every integer $k$ and positive integer $n$ put
$$
 r_k=\lfloor\theta k\rfloor,\quad
 X_n(k)=\left\lfloor 2^{d n}U\,3^k(4/3)^{-r_k}\right\rfloor,\quad
 F_{n,m}(k)=k+p_{2(n-m)}(X_n(k))-(n-m).
$$
The real factor after $U$ is $(4/3)^{\{\theta k\}}$, always in $[1,4/3)$. Let $\mathcal D_m$ specify $U$ up to its first $\lfloor dm+m^{4/5}\rfloor$ fractional binary places, including its integer part. Set $q=n-m$.

For $m/100\le q\le m/40$ the following hold.

1. For positions $k_i=k_*+x_i\sqrt m+o(\sqrt m)$ with fixed $x_i$, the joint law of $(F_{n,m}(k_i)-k_*)/\sqrt m$, **given** $\mathcal D_m$, tends to that of coalescing Brownian motions of variance $1/2$ per unit time started at $x_i$ and run for $q/m$. This means $L^1$ convergence of the conditional expectations of bounded continuous tests, allowing $q/m$ to vary. The common $k_*$ is arbitrary.
2. For two starts separated by $D=|k_2-k_1|\le m^{2/3}$ and all $v_1,v_2$, with $Z_i=F_{n,m}(k_i)-k_i$,
$$
 \mathbb E\left|
 \Pr(Z_1\le v_1,Z_2\le v_2\mid\mathcal D_m)
           -\prod_i\Phi(v_i/\sqrt{q/2})\right|
       \ll (1+D/\sqrt m)^{-c}+m^{-c}                                \tag{1}
$$
for some absolute $c>0$. Here and below the estimate concerns the **mean** conditional error, without a claim on each cell.

The recentering by $r_k$ keeps the physical size comparable even for widely separated $k$. It also changes the dates of entry on a common shortcut clock. We detail the changes from the rational flows in C1346 and C1349.

**Scalar estimate.** Uniformly for $m^{0.97}\le q\le m/40$ and all $k$, the conditional distribution of $F_{n,m}(k)-k$ differs in mean Kolmogorov distance from the normal of variance $q/2$ by $O(m^{-c_0})$ for some $c_0>0$. On a full conditioning cell we have a uniform integer interval of log width $dq-m^{4/5}+O(1)$, apart from the two end weights of exponentially small relative cost. The partial cells at the ends of $[a,b]$ cost exponentially little in mean. Apply C1355 for $2(q-\lceil q^{9/10}\rceil)$ shortcuts, since the reserve in log width exceeds the required three-quarter power. Use the binomial normal approximation. The omitted centered increment exceeds $q^{0.48}$ with exponentially small probability in a positive power of $q$, **without conditioning**, by binary periods through $2q$ bits. This is also a bound in mean for its conditional probability. A normal interval of length $2q^{0.48}$ costs $O(q^{-0.02})$ and the relative variance change is $O(q^{-1/10})$. This proves the estimate, including the supremum over thresholds inside the expectation.

**A common date.** Start at the decreasing date $D_0=2(n-r_k)$ with position $k$. The unrounded input is
$$
                     2^{D_0}3^{k-D_0/2}U .
$$
At date $D'=D_0-l$ its position is $k+p_l-l/2$. The unrounded input propagated by the multiplicative part is now $2^{D'}3^{k+p_l-l/2-D'/2}U$. Thus at a common date differences of positions are integers. The actual output differs from this real expression by the affine offset and the propagated rounding error.

Here is the local binary experiment, also for starts on intermediate levels in $[m,n]$ with indices in a common interval of length $O(m^{2/3})$. Take the largest entry date $D_*$ and the smallest entry ternary exponent $e_*=\min(k-D_0/2)$, and set $V=2^{D_*}3^{e_*}U$. The coefficient of $U$ is at least $2^{dm}$, using the start attaining $e_*$. Every start is a floor of $3^a2^{-l}V$ with $a\ge0$ integral and $l=D_*-D_0\ge0$. Expose the fractional part of $V$. Through $2q+O(m^{3/4})+m/8$ bits the integer part can be replaced by binary Haar, independent of the fractional part, at exponentially small cost by counting full periods. Indeed this number of bits is strictly below $dm$ by a linear margin. At entry the floor has odd coefficient in the unread quotient, with the offset determined by the fractional part and the $l$ low bits. At subsequent dates the new coefficient is still odd. Each active position increment is a predictable sign times the same fresh fair sign divided by two.

For a fixed polynomial list the propagated rounding error and affine offset are polynomially bounded simultaneously except with arbitrarily small inverse-power probability, increasing the bounding power as necessary. Their absolute values are bounded by the gain and the nonnegative offset respectively, with expectations $1$ and $O(m)$ by fair words. At a first position equality the state difference is therefore polynomially bounded. It is an integer determined by the past because the coefficients of the unread quotient agree. By C89 the paths then fuse with both position and value within $m^{1/4}$ steps except with probability $O(m^{-1/8}\sqrt{\log m})$ per pair, testing the size bound at the stop. This error is used only on fixed lists or on lists of sufficiently small power size. Once fused, the paths agree on the common dates.

Each $F_{n,m}$ reads its own path at date $2(m-r_k)$. For a group as above these dates differ by $O(m^{2/3})$. Over any interval of at most $C m^{3/4}$ steps, the change of a position is at most $m^{0.42}$ with overwhelming probability by the walk bound. Thus at any cut we may compare on a common date just after the latest individual cut, at this cost per path. In particular for each fixed list there is asymptotic order on the $\sqrt m$ scale. A change of order after both entries requires a first equality. The possible overshoot before fusion is at most $m^{1/4}$ on the good event. The difference in entry dates for starts from the same level introduces at most another $O(m^{0.42})$ position error at the later entry. Comparisons of order at entry or an intermediate cut use a margin exceeding this error. If two initial positions agree in scaled units, their gap on first sharing a date is $o_P(\sqrt m)$. C89 applies then since the absolute offset divided by $3^h$ is polynomially bounded, giving fusion within any fixed positive fraction of $m$ with probability tending to one.

**Local law and conditioning.** First ignore the conditioning. The common experiment gives exactly the martingale argument of C1346 on this window. At position gap $h\ge2$ the states are related by $Y_H=3^hY_L+u$ with $u$ an integer known from the past. The pair is in the interior regime of [Paper 13, (21)](https://rstation.ai/problems/collatz/papers/13/v1). As in C1346 the product of the two signs sums to $o_P(m)$ uniformly until the gap reaches one, by the mixed-step block bound and the holding-time bound. From gap one the offset is polynomially bounded and C89 gives fusion in $o_P(m)$ steps. From a gap $o(\sqrt m)$ the mixed simple walk has vanishing probability of reaching $\epsilon\sqrt m$ first. From a gap at most $\epsilon\sqrt m$ the probability of needing another $\delta m$ steps to reach gap one is $O(\epsilon/\sqrt\delta)+o(1)$ by (21) and the simple walk bound. These arguments apply after entries on different levels, with both paths active. The quadratic variation per pair of shortcuts is $1/2$. The continuous martingale characterization, first away from contacts and then using fusion, gives the coalescing flows on every finite list of starts, intermediate levels and cuts. In particular, an agreement in the limit strictly before a cut gives actual fusion on the common calendar before that cut, with probability tending to one on that event. Errors of $O(m^{2/3})$ dates do not affect this assertion with positive time to spare.

For clarity, condition on $\mathcal D_m$ by the order reversal of C1346. Take a subsequential joint limit on countably many dense spanning points and times in this window, including the desired observations and any bounded $\mathcal D_m$-measurable weight. The unconditioned maps form the coalescing flow just proved. A map starting at level $l$ is $\mathcal D_l$-measurable up to exponentially small error on each fixed list, since $X_l$ is constant except on cells containing a floor change. In the limit, for $t>s$, a single forward map from $t$ down to $s$ at any deterministic position therefore has its Gaussian law given the maps starting at or below $s$ and the extra weight. This follows by testing the scalar estimate against finite past observations, then taking a monotone class. As in C1346, take generalized inverses in the position coordinate. A reverse path even from a past-measurable position has the Gaussian increment law in this common increasing filtration, by the threshold comparison and atomlessness of each conditional forward marginal. The reversed paths are continuous martingales. Their joint quadratic variations before contact are zero by the unconditioned reversed flow law of C1346, which is a path property. Thus the finite reversed families have the coalescing Brownian law independently of the extra weight. Order duality gives the same independence for the forward maps. Taking the sign of a proposed conditional expectation error as the weight proves assertion 1.

**Power error at large separation.** We give the transfer details for (1) so that the use of conditional independence at many scales is explicit. Use C1349 with an integer $K\ge2$, $K\sqrt m\le D\le m^{2/3}$, $m\ge K^A$ for a sufficiently large absolute $A$. Use the $K+1$ levels $l_a=m+\lfloor aq/K\rfloor$ and its two meshes of size $K^{-100}$ in $[-\lfloor\sqrt K\rfloor,\lfloor\sqrt K\rfloor]$ around $k_i$, in units $\sqrt m$. The scalar bound above applies on each successive interval. The entry and cut estimates just proved apply to the polynomial in $K$ list on the whole window. At each level for comparisons one may use common date $2(l_a-r_{k_1})-\lceil C m^{2/3}\rceil$ for a sufficiently large absolute $C$. These dates differ by exactly twice the level differences.

The short-block estimate required in C1349 holds here. After both paths have taken $m^{3/4}$ steps, with probability of error bounded by a polynomial in $K$ times $e^{-cK}$ or a negative power of $m$, the gap of paths in separate groups satisfies $K\sqrt m/4\le h\le 3m^{2/3}$, and the higher count $p_H$ is at least $h$. At that date, with $b_H$ elapsed steps on the higher path,
$$
 |u|\le m^{22}3^h,\qquad u\equiv 2^{-b_H}C_H\bmod 3^h,\qquad
                      0\le C_H\le m^{20}2^{b_H}.
$$
The real-coefficient cancellation gives the first bound, and the integrality of the starting site gives the second. For fixed $p_H$ the word is determined by $C_H$ by C1334, so the mass at a specified $(h,u)$ on these current bounds is $O(m^{22}3^{-h})$ by counting the numerators with the prescribed residue. The lower state has fresh Haar bits. As in C1349, on blocks of length $\lfloor m^{1/5}\rfloor$ the two next words are consequently dominated on the current conditions by $O(m^{45})$ times independent fair words, at given gap. Hence the same bound by the three-quarter power of the block length for the product-sign sum holds simultaneously outside the allowed error.

These are the inputs to the extremal-path and reverse-increment estimates in C1349. In more detail, take the first mesh point mapping above each specified final threshold. Relation (3) there holds with error $O(K^{-2000})$ by the scalar bound, avoiding strips of width $m^{-1/8}$ in scaled coordinates, and the calendar order bound. Unconditional joint distribution functions at up to eight such observations compare with two independent reverse Brownian motions by following the lowest active start in each group. The forward Gaussian comparison in C1349 uses precisely the block bound just checked, $O(m^{3/4})$ end allowances and the comparison dates above. Here the mixed second-derivative coefficient per step is $\sigma_b/(4m)$ and the Gaussian variance over a level difference $l$ is $l/(2m)$. The same smoothing and powers of $K$ apply. For (4) there, the earlier mesh threshold is measurable in $\mathcal D_{l_a}$ up to the exponentially small cell errors, and the one-step conditional test uses the scalar estimate above. The order comparison at the intermediate level has the $O(m^{-0.08})$ scaled error just proved, absorbed in the mesh clearance. Thus the reverse increments have the same first four conditional moment errors with Gaussian variance $(l_{a+1}-l_a)/(2m)$, and (5) there follows from the eight-observation comparison. Freezing the mixed derivative on $\lfloor\sqrt K\rfloor$ successive reverse intervals as in C1349 gives error $O(K^{-1/32})$ on the two threshold tests, including multiplication by any bounded $\mathcal D_m$ weight of norm at most one. No constant in those estimates requires variance two as opposed to a fixed positive variance. Take $K$ of order $\min(D/\sqrt m,m^{1/A})$, with the trivial bound when this is bounded. This proves (1).

**Depends on.** C64, C89, C1334, C1346, C1349, C1355 and the cited interior estimate of Paper 13. **Used by.** C1357 and C1358.

## C1357. A two-point law for eventual integer outcomes

**Exact on C1356.** Let $b(x)\in\{0,1\}$ have natural density $\rho$ of ones and satisfy $b(Tx)=b(x)$ for all sufficiently large positive integers. Use the ordinary integer starts of C1356 and put $B_n(k)=b(X_n(k))$. Uniformly in the initial index $k$,
$$
 \left\|L^{-1}\sum_{i=0}^{L-1}B_n(k+i)-\rho\right\|_2\to0
          \quad(n\to\infty,\ L/\sqrt n\to\infty).                    \tag{1}
$$
If $|k_2-k_1|/\sqrt n\to x\ge0$ finite, then
$$
 \Pr\big(B_n(k_1)=1,\ B_n(k_2)=0\big)
              \longrightarrow \rho(1-\rho)\,[2\Phi(x)-1].           \tag{2}
$$
The conclusion is uniform over the intervals for $U$ in C1356. In particular it applies to actual reach-one outcomes with their natural density. No uniform rate in the choice of the coloring is asserted.

**Local comparisons.** Within one level, paths with consecutive indices fuse on the common calendar in $m/16$ steps after both enter, except with probability $O(m^{-1/2})$ at level $m$. Indeed their date difference is bounded, and at the later entry the positions have bounded gap and the affine offset is bounded. The common binary experiment and C89 apply. The values are still large throughout this interval by the repeated lower bound $Tz\ge z/2$. Thus
$$
              \Pr(B_m(i)\ne B_m(j))\ll |i-j|/\sqrt m .              \tag{3}
$$
The same bound holds for failure of calendar fusion at a common comparison date after these allowances for a list of consecutive indices of length $O(m^{2/3})$. For that assertion sum the consecutive pair bounds and use persistence of each fusion.

Take $m/100\le q=n-m\le m/40$. We describe how to replace the label on a path from $n$ by the label on a grid at $m$. In units of $\sqrt m$ about its own index cut the range $[-R,R]$ into intervals of length $1/R$ for integer $R\ge2$. Round their endpoints down in index units. If the incoming position at $m$ lies in an interval use the left endpoint's $B_m$. For $R$ up to a sufficiently small power of $m$ the total error probability is
$$
                        O(1/R+R^{C_0}m^{-c_0})                     \tag{4}
$$
for some positive constants. The tails and strips of scaled width $R^{-3}$ at the endpoints have this cost by the scalar estimate of C1356. The two endpoint paths of a given interval fail to fuse within their allowances at cost $O(1/R+m^{-1/2})$ by (3). This last event is known in $\mathcal D_m$ up to exponentially small floor errors. Summing its probability times the Gaussian interval weights, with the scalar conditional errors, gives the same bound for the **selected** interval. On the remaining event, at the common date just after the cuts the incoming path is between the two endpoint positions by the margin and the date-change estimate of C1356. If it passes either endpoint it must first have equal position. If it stays between them when they fuse it has equality then. C1356 gives actual fusion in the remaining allowance except at the indicated error, by testing first equalities for the whole polynomial list and allowing an additional $m/32$ steps. All positions involved still have large values at these dates since the total elapsed time is less than $dm$ by a linear margin. This proves (4) without any assumption on a selected offset.

**Averaging.** Write $P$ for averaging the index by the integer part rounded down of a centered normal of variance $q/2$. As in C1350, (4), (3) and C1356 give
$$
 \begin{split}
 \|\mathbb E(B_n(j)\mid\mathcal D_m)-P B_m(j)\|_1&\ll m^{-c},\\
 \|\operatorname{Cov}(B_n(j),B_n(j+D)\mid\mathcal D_m)\|_1
              &\ll(1+D/\sqrt m)^{-c}+m^{-c}\qquad(0\le D\le m^{2/3}).
 \end{split}                                                       \tag{5}
$$
Indeed the grid labels at $m$ are measurable in $\mathcal D_m$ up to exponentially small mean errors. Sum the scalar and two-coordinate probability errors over $O(R^2)$ intervals and $O(R^4)$ rectangles respectively. Replacing a left endpoint by an independent Gaussian choice in its interval costs $O(1/R+m^{-1/2})$ in mean by (3). Choose $R$ a sufficiently small power of $m$ in the first assertion and of $\min(1+D/\sqrt m,m)$ in the second, using the trivial bound at bounded separation in scaled units. The exponent $c$ may decrease between estimates.

Let $E(n,L)$ be the supremum of the norm in (1) over **all** initial indices and the allowed intervals for $U$. For $\sqrt n\le L\le m^{2/3}$ average the second estimate over pairs to bound the $L^2$ norm of the deviation from conditional expectation. For longer intervals partition into pieces of lengths comparable to $m^{2/3}$ at most $m^{2/3}$ for this deviation only. Use the first estimate, boundedness and the triangle inequality for the conditional expectation of the **whole** average. Since $P$ commutes with translations in the index,
$$
           E(n,L)\le E(m,L)+C\big((\sqrt n/L)^c+n^{-c}\big).         \tag{6}
$$
There is no factor larger than one on the first term, even though the field need not be stationary under index translations.

Iterate with $m=\lfloor 50n/51\rfloor$ until the level lies in $[M,2M]$ for a fixed sufficiently large $M$. The summed error is $O((\sqrt n/L)^c+M^{-c})$. At each of the finitely many last levels $l$, irrational rotation by $\theta$ makes the average converge uniformly in $U,k$ to
$$
            \int_0^1 b(\lfloor 2^{dl}U(4/3)^v\rfloor)\,dv.
$$
Indeed $\theta$ is irrational by multiplicative independence, and the integrands have uniformly bounded numbers of interval pieces at fixed $l$. Apply interval discrepancy for the rotation. By partial summation and natural density, these log-weighted means tend to $\rho$ uniformly for $U$ in the fixed compact range as $l\to\infty$. First let $n,L/\sqrt n$ tend to infinity and then $M$ tend to infinity. This proves (1).

**Two starts.** Let $Q_l(i,j)=\Pr(B_l(i)=1,B_l(j)=0)$. For starts at distance $O(\sqrt n)$ use (4) for both and assertion 1 of C1356 on the rectangles. The Gaussian marginals ensure zero boundary probability also on the coalesced part. Thus
$$
            Q_n(i,j)=\mathbb E_{\rm BM} Q_m(\lfloor Y_1\rfloor,
                                    \lfloor Y_2\rfloor)+o(1),        \tag{7}
$$
where the $Y_i$ start at $i,j$ and run for time $q$ with variance $1/2$ until meeting and identical motion thereafter. Indeed take fixed $R$, use the mean conditional error against the grid labels, then remove the mesh by (3) and send $R$ to infinity. Convergence is uniform on the indicated range by taking subsequences of scaled separations. The input interval for $U$ is unchanged. All motion in the expectation is independent of $U$.

Iterate (7) a fixed number of times using the levels of (6), down to $l/n\to\epsilon=(50/51)^t$. Truncation to bounded scaled ranges costs arbitrarily little by the Gaussian tails at this finite list of cuts. The intermediate rounding errors disappear by (3) and continuity of the two-point coalescing law in its starts. For example ordered Brownian starts a distance $\delta$ apart can be coupled by coalescence so that their expected distance later is $\delta$. Thus one can equivalently run one coalescing pair down to $l$ and round only there. The coalesced part contributes zero.

In units $\sqrt n$ the uncoalesced part has a joint density on the ordered half-plane, the difference of the two Gaussian product densities interchanging the initial points, by reflection. For $x>0$ these densities converge in $L^1$ as the scaled starts converge and $\epsilon\downarrow0$, with positions measured relative to the first start. Approximate the limiting density in $L^1$ by a finite sum of constant densities on bounded rectangles. On each such rectangle of positive side lengths the rounded indices range over intervals of lengths comparable to $\sqrt n$, with at most end weights to adjust. The mean of $Q_l$ there tends in the successive limits to $\rho(1-\rho)$ by (1) and Cauchy–Schwarz, since $\sqrt n/\sqrt l$ tends to infinity in the last limit. Equivalently (6) bounds the upper limit of each norm by a constant times a positive power of $\sqrt\epsilon$ divided by the corresponding fixed side length to that power. The total surviving mass tends to $2\Phi(x)-1$ by the variance-one gap. This proves (2), with $x=0$ following already from (3).

**Depends on.** C89, C1350 for the averaging argument and C1356. **Used by.** C1358.

## C1358. The asymptotic frequency of permanent fixed-gap failures

**Exact on the stated inputs.** Write $\rho$ for the natural density of positive integers reaching 1. With $F(t)$ denoting failure of C1299,
$$
 \lim_{Y\to\infty}\frac{\sqrt{\log_2 Y}}{Y}
           \#\{Y\le t<2Y:F(t)\}
         =\sqrt{2d/\pi}\ H(2,2)\,\rho(1-\rho),\qquad H(2,2)\ge2.       \tag{1}
$$
The same formula holds in the other direction. Consequently an $o(Y/\sqrt{\log Y})$ bound even on one unbounded sequence of octaves implies positive Collatz convergence. A least failure at $m$ in C1323 forces a limit $\gg1/m$. The proof gives no uniform onset scale in (1).

The constant is a binary Haar quantity. For a fixed pair $x,3^h x+c$, $h\ge0$ integral, $c$ integral, let
$$
     H(h,c)=\lim_{j\to\infty}
             \mathbb E_{\rm Haar}|h+p_j(3^h x+c)-p_j(x)|.
$$
This is the height plus the expected number of departures from gap zero, the capacity calculation in [Leen, harmonic capacity and conditioned histories](https://doi.org/10.5281/zenodo.23268751). We verify the finite limit below. More generally (1) holds with $H(h,c)$ for the ordered event $b(x)=1,b(3^h x+c)=0$ with $x=3^g t+c_0$, $g\ge0$ and $c_0$ fixed integers, and any binary label as in C1357 with density $\rho$. The proof does not need a rate for convergence to this density.

**Prefix weight.** In the binary experiment let $\tau$ denote counted fusion including the initial count shift $h$. The signed gap is a martingale with moves of size at most one. Its expected absolute value increases exactly by the probability of leaving zero on that step. For either arm let $D_j=p_j-j/2$ be its centered count in this proof only. C89 gives
$$
   \Pr(\tau>j)\ll (j+1)^{-1/2},\qquad
   \mathbb E[D_j^2\mathbf 1_{\tau>j}]\ll\sqrt{j+1}.                  \tag{2}
$$
Indeed split the clock into intervals $[u,2u]$ with $u$ a power of two, truncating the last, and the first step. The $L^2$ norm of the centered increment restricted to survival through $j$ is at most $C u^{1/4}$ since survival through $u$ suffices for the bound and the next marginal bits are fresh. Sum the norms. Thus the expected absolute gap stays bounded by Cauchy–Schwarz, since it is zero after fusion. This proves existence and $H(h,c)\ge h$.

Put $N=\lfloor\log_2 Y/d\rfloor$ and choose a uniform real $T_0\in[Y,2Y)$, $t=\lfloor T_0\rfloor$. The two end weights cost only $O(1/Y)$. Take
$$
       U=3^g 2^{-dN}T_0,\qquad
       0<s<1/100,\quad Q=\lfloor sN\rfloor,\quad
       r=\lfloor sN/10^6\rfloor,\qquad l=N-Q .
$$
Use C1356 with this $U$. Let $h_1=0,h_2=h$ and write $x_i$ for the two arms. At times $2r,2Q$ take positions
$$
      V_i=\frac{h_i+p_{2r}(x_i)-r}{\sqrt N},\qquad
      Z_i=\frac{h_i+p_{2Q}(x_i)-Q}{\sqrt N}.
$$
Use the finite measure $\Lambda_N=\sqrt N\,\mathbf1_{\tau>2r}\Pr$. The desired event is supported here since both paths are large up to $2r$. All binary experiments through $2Q$ are exact up to exponentially small error by the odd stride and full periods. Thus, for fixed $s$ and large $N$,
$$
  \|\Lambda_N\|\ll s^{-1/2},\qquad
  \int\sum_i(V_i^2+Z_i^2)\,d\Lambda_N\ll\sqrt s,\qquad
  \int |V_1-V_2|\,d\Lambda_N\longrightarrow H(h,c).                 \tag{3}
$$
For $Z_i$ use fresh marginal bits after $2r$ as well as (2).

**What remains fair under this weight.** Pass to any subsequential joint limit of these variables, the prefix ordering of the two positions (break ties by the arm index), and any fixed finite list of the lower observations specified below, also taking the prefix mass to a limit. Denote the finite limit measure by $\Lambda$. Under it the prefix variables and ordering are independent of the lower observations in the sense that their joint measure factors as the finite prefix measure times the unweighted limiting probability of the lower data. Given both the prefix variables with ordering and the lower data, **each** $Z_i$ has marginal law
$$
               \mathcal N(V_i,\,(s-s/10^6)/2).                       \tag{4}
$$
They retain the prefix order. We do not assert conditional independence of the two positions.

Here the lower observations may be any fixed list of bounded $\mathcal D_l$-measurable variables. First, on each full cell of $\mathcal D_l$, $t$ ranges over an interval of log width $dQ-l^{4/5}+O(1)$. The initial binary word of $2r$ bits is uniform there up to exponentially small error, giving the factorization, including the weight. End cells and floor rounding errors have negligible mass even after multiplication by $\sqrt N$.

Next fix these bits. After $2r$ shortcuts arm $i$ ranges uniformly, up to end rounding, in one progression of stride $3^{a_i}$ with $a_i=g+h_i+p_{2r}(x_i)$. Its interval has log width
$$
              dQ-l^{4/5}-2r+\gamma a_i+O(1).
$$
Outside exponentially small error in a positive power of $N$, $|p_{2r}(x_i)-r|\le N^{2/3}$ for both arms. Apply C1355 to each separately for $n'=2(Q-r-\lceil N^{9/10}\rceil)$ further steps. Indeed $a_i\le n'/10000$ for large $N$, and the width exceeds $2^{\alpha n'+(n')^{3/4}}$. The discarded final centered increments are $o_P(\sqrt N)$ under $\Lambda_N$ by the unconditional exponential tail on full binary periods. This proves (4) by the binomial limit, with errors uniform on the retained cells and prefixes. At a first gap equality from $2r$ onward the offset is polynomially bounded outside negligible mass by the marginal affine estimate of C1356 applied to the two arms. The indicator of survival through $2r$ is already known. C89 from that stop gives fusion within $N^{1/4}$ more steps except at cost $o_s(1)$ in $\Lambda_N$. A reversal even closer to the cut has scaled size $o(1)$. This proves the order assertion. The same reasoning works when the two limiting positions are tied at entry, in which case (4) and order make them tied at exit.

**Inserting a grid of outcomes.** Fix $w>0$ and subdivide $[-w,w]$ into equal intervals of length $\delta$. At the nodes $z$ take the labels $B_l(\lfloor z\sqrt N\rfloor)$ and for consecutive nodes record whether the two paths fuse on the common calendar within $l/16$ steps after the later entry. These data can all be included in the lower observations by C1356, changing them on exponentially small sets. Use the left endpoint label for a position inside an interval, extending by the first and last node labels at the two ends.

For fixed $s,w$, in the limit $\delta\downarrow0$ the cost under $\Lambda$ of using this rule for both incoming labels is $O(\sqrt s/w^2)$ from the two tails, with a further error tending to zero. Indeed on the compact interval (4) bounds the conditional mass of any one mesh interval by $C_s\delta$ in probability units. Its node paths fail to fuse at unweighted probability $O(\delta/\sqrt{1-s})$ by C1357. Sum their products using the prefix factorization. On fusion, a path strictly between the nodes joins them by the order argument of C1357. To justify this last assertion under the weight, all the paths can be run in one binary experiment starting with $T_0$ at date $2N$. For a lower grid index $j$ the unrounded start is
$$
                 2^{-2(Q+r_j)}3^{g+Q+r_j+j}T_0 .
$$
For each fixed mesh these entries are after $2r$, the ternary exponents are nonnegative and the total bit use including the fusion allowances is below $dN$ by a linear margin. The original two starts have fixed integer offsets from $3^g t,3^{g+h}t$. The common coefficients and the estimate at first position equality of C1356 therefore apply, the prefix event being known at the stop. Polynomial real bounds and small changes over $O(\sqrt N)$ differences of dates cost negligible weighted mass by increasing the bounding power and using the walk tail. One can first omit arbitrarily thin strips about mesh points by (4), then use strict bracketing. Positions on the outer tails cost the asserted bound by (3). This argument needs only a fixed finite grid before taking $N$ to infinity.

**Counting changes.** Let $C$ count changes of label between successive nodes on this grid. Under the unweighted lower law, each oriented change has limiting probability
$$
        a(\delta)=\rho(1-\rho)
                  \left[2\Phi\left(\delta/\sqrt{1-s}\right)-1\right]
$$
by C1357. Thus
$$
  \mathbb E\big[C-\mathbf1_{\text{end labels differ}}\big]
       =2[(2w/\delta)a(\delta)-a(2w)]\ll w^3\qquad(0<w\le1).          \tag{5}
$$
Use the limiting lower law throughout (5). When two positions select node labels, the indicator of a specified ordered disagreement differs from the number of correspondingly oriented changes between them by at most $C-\mathbf1_{\text{end labels differ}}$. This follows by alternation, or by considering separately $C\le1$ and $C\ge2$. Consequently using the change count costs at most $O(w^3/\sqrt s)$ by factorization. This saves the factor needed at a rare surviving pair.

For each node after the first, its preceding edge is crossed precisely when the threshold at that node lies between the two positions, up to the harmless outer clipping convention. Given the prefix and lower data, the probability equals the difference of the two ordered normal distribution functions in (4). This uses order, so no joint independence is needed. The orientation to count is fixed by the prefix ordering. Its probability in the lower data is $a(\delta)$ either way. Thus as $\delta\downarrow0$ the expected oriented change count is
$$
 \frac{\sqrt{2/\pi}\,\rho(1-\rho)}{\sqrt{1-s}}
       \int\big(\operatorname{clip}_w Z_{\rm hi}
                       -\operatorname{clip}_w Z_{\rm lo}\big)\,d\Lambda ,
$$
by the Riemann integral of the crossing probabilities, where clipping is to $[-w,w]$. Only the marginal laws in (4) enter this integral, so different grids need no common choice of the conditional coupling. Removing the clips costs $O(\sqrt s/w)$ by (3). By (4) the resulting integral is $\int|V_1-V_2|\,d\Lambda=H(h,c)$, using uniform integrability in (3).

Take $w=s^{1/5}$. The three errors $O(\sqrt s/w^2+w^3/\sqrt s+\sqrt s/w)$ vanish as $s\downarrow0$. This proves the same limit on every subsequence, first with multiplier $\sqrt N$. Restoring $\sqrt{\log_2Y}$ gives the general formula. In C1299 use $g=4,c_0=2,h=2,c=2$. The existence of $\rho$ uses [Leen's minimum law](https://doi.org/10.5281/zenodo.23252395). It is positive by [Paper 10, Theorem 1](https://rstation.ai/problems/collatz/papers/10/v3) at 1. Any missing integer gives a missing unit by taking its next odd iterate if necessary, hence $1-\rho>0$ by the same bound. For C1323 use the explicit lower bound of C1344.

**Scope.** This is a necessary asymptotic at unrestricted large heights, including both directions. It does not locate that asymptotic below a prescribed power of a least failure or supply the opposite inequality. A proof of the small upper bound for a general eventually invariant label would contradict the same law for the label of visiting 5, which is invariant above 5. Its density exists by part (a) of [Leen’s Terminal Data theorem](https://doi.org/10.5281/zenodo.23252395), which applies to every label invariant above a fixed height. The two outcomes contain the predecessor sets of 5 and 85 respectively, since 85 goes to 128 and then down to 1. Both sets have positive density by Paper 10 and the existence result.

**Depends on.** C64, C89 and C1355–C1357 for the general formula. C1299, C1323, C1344, Leen's minimum law and Paper 10 for reach-one consequences.
