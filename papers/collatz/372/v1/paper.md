# The first counted merger in a family of Collatz trajectories

## Which clock has finite mean?

Use the shortcut $T(x)=x/2$ at even $x$ and $T(x)=(3x+1)/2$ at odd $x$. Write $p_t(x)$ for the number of odd departures in the first $t$ shortcuts. Start $k\ge2$ paths at

$$
 X_i=3^{a_i}U+b_i,\qquad G_i(t)=a_i+p_t(X_i),
$$

where $U$ is a single Haar variable on $\mathbb Z_2$ and $a_i,b_i$ are fixed integers. Negative powers use the binary unit $3^{-1}$. We call $G_i$ the grade. A counted merger requires both $G_i(t)=G_j(t)$ and $T^t X_i=T^t X_j$. It persists forever. Let $\sigma$ be the first such time for **any pair**. With equal initial grades zero these are the ordinary counted comparisons of integer translates on binary residues.

**First merger (C1410).** Put $d=k(k-1)/2$. For each $\epsilon>0$,

$$
 \Pr(\sigma>n)\ll_{\epsilon,k,a,b} (1+n)^{-d/2+\epsilon}.                 \tag{1}
$$

For every $k$ there are fixed distinct integer translates with $\Pr(\sigma>n)=n^{-d/2+o(1)}$. For $k=3$ one can take $U,U+1,U+2$. Thus the first counted merger of three consecutive starts has finite mean and every moment of order $0<p<3/2$, while every moment of order $p>3/2$ diverges. The endpoint is open here.

**A specified path (C1411).** Fix an integer $b$ and uniformly bounded integer offsets $b_j$, $j\ne0$. Compare $U+b$ at grade zero with $3^j U+b_j$ at grade $j$. For each $n\ge1$ a deterministic list $J_n$ of $O(1+\log\log(n+3))$ nonzero indices, $|j|\le n^{1/3}$, suffices for

$$
 \Pr(\text{the specified path has merged with none of }J_n
     \text{ by } n)\ll_\epsilon n^{-3/2+\epsilon}.                    \tag{2}
$$

The constant also depends on the offset bound including $|b|$. In particular the first match using the full growing window has finite mean. A merger between two references alone would give no such conclusion. We apply (2) to positive integers $2^{H+2}u-7$ with any fixed positive odd $u$, obtaining a shorter path to the same endpoint from an exponentially smaller integer for all but $O_\epsilon(X/(\log X)^{3/2-\epsilon})$ exponents in **any** interval of $X\ge3$ positive exponents.

## Prior results and the missing estimate

The binary pair process comes from Said Duran [1]. Leen [2,3] gives the sharp pair tail and the fixed-family last-merger law. In particular [3], in the section on fixed triples, already proves $\mathbb E\sigma^p<\infty$ for all $0<p<1$ for three distinct translates. Its strict-order estimate is $Kpq/n$ at adjacent gaps $p,q$. At fixed gaps that bound reaches exponent one. Recovering the leading tail of the **last** merger from the pairs requires much less control of the first merger than finite mean does.

We use Weaver's completed mixed-clock estimate [4, proof of Theorem 6, (21)] and logarithmic absorption bound [5, Lemma 2]. The grade ordering, correction control and absorption after a tie also appear in Weaver's analysis [6] of simultaneous agreement on growing blocks of Mersenne trajectories. In that argument two outside paths coming together trap the inside paths. Here survival of the central path against either neighbor requires three paths to remain ordered, apart from an error which we estimate after earlier survival.

The classical inputs are the martingale functional central limit theorem [7] and Brownian motion killed on leaving the ordered region [8]. The exponent in (1) is the Brownian exponent. A weak limit at one scale does not determine such a small probability. We obtain a uniform estimate at successive scales and then control the difference between a close approach of grades and an actual merger.

## The shared bit and the pair inputs

Let $\mathcal F_t$ reveal $U\bmod 2^t$. Given this history the unused quotient is Haar, and the endpoint on arm $i$ is an affine function of it of slope $3^{G_i(t)}$. Each next parity is a predictable permutation of the same fair bit. Each individual sequence is therefore iid fair. At equal grade the endpoint difference is constant on this cylinder, so (1) and (2) at depth $n$ count exact binary residues.

For grades differing by $h\ge0$ the higher endpoint has the form $3^h x+c$ in the lower endpoint $x$, with $c$ an integer. Indeed write

$$
 T^t X_i=2^{-t}3^{G_i(t)}U+B_i(t),\qquad B_i(0)=b_i.
$$

The corrections $B_i$ are dyadic rationals, updated by the branch of the actual arm. The difference $B_{\rm high}-3^h B_{\rm low}$ is dyadic rational and binary integral, hence integral. This proves the pair hypotheses in the common filtration, also at stopping times. With $V=|c|/3^h$, the remaining merger time $A$ satisfies [5, Lemma 2]

$$
 \Pr(A>w\mid\mathcal F_t)
 \le C\sqrt{\frac{1+h^2+\log(2+V)}{w+1}}.                              \tag{3}
$$

Here and below a stopped estimate uses the state actually revealed. Also $V\le |B_i|+|B_j|$, and

$$
 \mathbb E(\sqrt{|B_i(t+1)|}\mid\mathcal F_t)
 \le\frac{1+\sqrt3}{2\sqrt2}\sqrt{|B_i(t)|}+1 .
$$

The coefficient is below one. For bounded initial offsets this gives bounded half moments at every deterministic time, uniformly even in the grades. Thus for any $M>0$, except on a set of probability $O(n^{-M})$, all corrections in any bounded number of specified arms through time $n$ have absolute value at most $n^{2M+4}$. This uses an unconditional union bound. At a stopping time we test only the currently available corrections before invoking (3).

## Ordered paths at one scale (C1409)

Start in increasing grade order, with adjacent gaps at least two. Stop at $\tau$, the first adjacent gap one. Extend the centered grade increments after $\tau$ by fresh independent fair signs divided by two, independently for all arms. Let $r\to\infty$ and suppose the initial diameter (largest grade minus smallest) is $O(r)$. **For every sequence of these initial states**, the extended centered increments summed to times $\lfloor r^2 t\rfloor$ and divided by $r$ converge on bounded time intervals to independent Brownian motions of variance rate $1/4$. The offsets are unrestricted. The same assertion holds after a prefix, since subtracting the minimum grade and using its endpoint as Haar variable puts all arms in the preceding form.

To see this, consider a pair before stopping. A mixed step is one on which the parities disagree. Its occurrence is predictable. The product of the two centered increments is $1/4$ on a shared step and $-1/4$ on a mixed one. We need the number of mixed steps up to each $v\wedge\tau$ to differ from $(v\wedge\tau)/2$ by $o_{\Pr}(r^2)$ uniformly for $v\le Cr^2$.

Run the pair by itself up to gap one. For initial gap in $[2,K]$, let $F_\ell$ mean completion of $\ell$ mixed steps before killing, allowing the last to hit gap one. Let $D_\ell$ be the shortcut time of that step. With $R=\lceil\log_2(K+\ell+1)\rceil+6$, [4, (21)] gives for $\ell\ge4R^2$ and fixed $0<\delta\le1$

$$
 \Pr(F_\ell,\ |D_\ell/\ell-2|>\delta)
 \le C_1\log^2(\ell+2)(R/\sqrt\ell)^{\delta^2/(18\log 2)}.              \tag{4}
$$

The estimate is unconditional. Every mixed index reached up to the common stop is also completed in the pair experiment. Take $K=O(r)$ covering all initial gaps and apply (4) at positive multiples of $\lfloor r^2/\log^2 r\rfloor$ up to $Cr^2$. The sum of the errors tends to zero.

For interpolation, the conditional probability of $q$ further shared steps at gap $h>0$ is at most $2^{\nu_2(3^h-1)-q}$. Indeed equal parity words require equal inputs modulo $2^q$ by the binary parity bijection, hence $(3^h-1)x+c\equiv0\bmod 2^q$. The valuation is at most $2+\log_2 h$ by repeated squaring. All gaps through the horizon are $O(r^2)$, so a union bound makes every shared run before the stop $O(\log r)$ with probability tending to one. This includes the unfinished final run. The time since the last completed grid index (or zero) is then $O(r^2/\log r)$. Taking $\delta$ arbitrarily small proves the required comparison at all partial times.

After the stop the predictable cross terms are zero by construction. Thus after scaling, the predictable covariance matrix converges in probability uniformly on compact times to $tI_k/4$. Scaled jumps are bounded by $\sqrt{k}/r$ and the bracket jumps are $O_k(r^{-2})$. The martingale limit follows from [7, Theorem 2.1(ii)]. No independence between the different pair clocks was used.

## Keeping the order over many scales

Write $D$ for grade diameter. For $0<\eta<d$ and any start with gaps at least two and $D\le r$, we claim

$$
 \Pr(\tau>n)\le C_{\eta,k}
 \left(\frac{\max(r,r_0)\log(n+2)}{\sqrt n}\right)^{d-\eta}
 +C_k\exp(-c_k\log^2(n+2)),                                          \tag{5}
$$

where $r_0$ depends on $k,\eta$. We give both sides of the scale argument because a lower bound for noncollision needs control of the final gaps.

For Brownian motions of variance rate $1/4$ started in order at $x$ of diameter at most one, the probability of keeping the order through $t\ge1$ is at most $C_k t^{-d/2}$. If the initial gaps lie in $[1,2]$, the probability of keeping the order up to $L^2$ and finishing with every gap strictly between $L$ and $2L$ is at least $c_k L^{-d}$ for large $L$. Here is a uniform version of the standard calculation [8]. Translate $x_1$ to zero and scale time to one, writing $z=x/\sqrt t$. By reflection at a first collision, the killed density at an ordered $y$ is

$$
 \det[g(y_j-z_i)]_{i,j=1}^k
 = (2/\pi)^{k/2} e^{-2(|y|^2+|z|^2)}\det[e^{4z_i y_j}],
$$

where $g$ is the centered Gaussian density of variance $1/4$. Replacing the rows by successive divided differences extracts $\prod_{i<j}(z_j-z_i)$. Indeed row $i$ uses nodes $z_1,\ldots,z_i$ with coefficient $1/\prod_{h<i}(z_i-z_h)$ on the original row $i$. On bounded $z$ the remaining determinant is bounded by a polynomial in $|y|$ times $C_k e^{C_k|y|}$ by the derivative bound for divided differences. As $z\to0$ its rows converge on compact sets to $((4y_j)^{i-1}/(i-1)!)_j$, giving a strictly positive determinant on compact subsets of the open chamber. Integrate for the upper bound, and restrict to a box of positive volume with successive gaps in $(1,2)$ for the lower bound. Initial ties have zero Brownian survival by immediate crossing.

Fix $L$ large. From diameter at most $r$, the probability of reaching diameter $Lr$ before $\tau$ is at most $L^{-d+\eta}$ for all sufficiently large $r$. To prove this use the extended processes of C1409 through scaled time $t_L=L^2/\log^2 L$. Either they reach scaled diameter $L$ by then, or they remain weakly ordered throughout that time. Along any sequence of starts translate the minimum to zero and extract a convergent subsequence of scaled grades. The two conditions are closed at continuous limits (use linear interpolation). Their limiting probabilities are bounded above in sum by

$$
 C_k e^{-c_k\log^2 L}+C_k(\log L/L)^d .
$$

The first bound follows by Gaussian reflection for each coordinate, the second by the killed density. A Brownian difference touching zero before the horizon crosses immediately almost surely, and the deterministic final time has no atom at zero. Choosing $L$ first makes this sum strictly below $L^{-d+\eta}$. Compactness gives the asserted uniform estimate, including starts near a wall.

Iterate with radii $r_*=\max(r,r_0)$ and $L^j r_*$. Round $r_*$ and $L$ up to integers, taking $L$ integral in the preceding choice. Diameter jumps by at most one, so each reached radius is exact. At each first hit the fresh suffix permits the same estimate. For $S=\lfloor\sqrt n/\log(n+2)\rfloor$ this bounds the probability of reaching $S$ before $\tau$ by $C_{\eta,k}(r_*/S)^{d-\eta}$, using the largest radius at most $S$ and the trivial bound if necessary.

For the remaining event, while $D<S$ and $\tau$ has not occurred, the probability of leaving this region in the next $S^2$ steps is uniformly bounded below for large $S$. Indeed the extended difference of the two extreme coordinates has a positive probability of increasing by more than $2S$ by then, by C1409 at scale $S$. If this happens, either killing or exit has occurred. Restart at deterministic multiples of $S^2$. The resulting geometric bound proves (5), enlarging constants at small $n$.

For the reverse estimate, suppose every initial gap lies in $[r,2r]$. For each fixed sufficiently large integer $L$ and all sufficiently large integers $r$, the chance of avoiding $\tau$ through $(Lr)^2$ and ending with gaps in $[Lr,2Lr]$ is at least $c_k L^{-d}/2$. Apply the open-set lower bound to the limit at scale $r$, requiring strictly positive minimum gap over the time interval and final gaps strictly in $(L,2L)$. To justify the moving killing level, first require the minimum scaled gap to exceed a fixed $\delta>0$, then send $\delta$ down to zero. Such paths cannot have encountered the level $1/r$ for $r>1/\delta$. The Brownian lower bound and compactness again give uniformity.

## Proof of the first-merger exponent

Let $P(n)=\Pr(\sigma>n)$ and $\alpha=d/2$. It suffices to prove (1) for $0<\epsilon<1/4$. Fix $0<a<1$ so that $(1-a)\alpha<1/2$, put $s=\lfloor n^a\rfloor$, and choose $M>\alpha+3$. Except with probability $O(n^{-M})$ the diameter at $s$ is at most $r=C\sqrt{s\log n}$ by individual binomial tails and the fixed initial grades.

Retain only histories surviving at $s$. Stop at the first time in $[s,\lfloor n/2\rfloor]$ that any two grades differ by at most one. This includes time $s$. Select one such pair by a fixed tie rule. On the measurable correction test preceding C1409, (3) bounds the conditional probability of still having no merger by $n$ by $O_M(\sqrt{\log n/n})$. Failure of the test costs $O(n^{-M})$ unconditionally. If there is no such approach, sort at $s$ and apply (5) on the remaining interval to $\lfloor n/2\rfloor$. With $0<\eta<2\epsilon$, we obtain

$$
 P(n)\le C n^{-M}
 +C P(s)\left(\sqrt{\log n/n}
 +\left(\frac{\sqrt{s}\log^{3/2} n}{\sqrt n}\right)^{d-\eta}\right).       \tag{6}
$$

The exponential remainder in (5) has been absorbed. The coefficient of $P(s)$ is $o((s/n)^{\alpha-\epsilon})$. Induction, taking a large constant for the finitely many small $n$, proves (1). In particular we have paid for the first close encounter **after** early survival. Counting it from time zero would leave a square-root error.

For sharpness choose a single large $L_0$ in the reverse estimate and a sufficiently large $r_1$ for this choice. Suppose some binary prefix ends with sorted gaps in $[r_1,2r_1]$, or in such an interval at any larger scale. No pair can have merged before that time. Positive-probability repetitions with factor $L_0$ reach arbitrarily large scales. Thus for each arbitrarily large fixed $L$ we can first reach its required starting scale at some positive cost independent of $n$. Now use successive factors $L$ until the sum of the block lengths covers $n$. This takes at most $\log n/(2\log L)+O(1)$ blocks. Multiplying the conditional lower bounds gives

$$
 \liminf_{n\to\infty}\frac{\log P(n)}{\log n}
 \ge -\frac d2+\frac{\log(c_k/2)}{2\log L}.
$$

Let $L$ grow. The preliminary scale change ensures the **same** fixed family works for every $L$.

For $k$ translates, prescribe $k$ parity words of length $(k-1)r_1$ with weights $0,r_1,\ldots,(k-1)r_1$. Choose their respective integer residue representatives as offsets. The common prefix $U\equiv0$ to this precision realizes all these words by the binary parity bijection. For three consecutive translates take $U\equiv-1\bmod 2^{2r_1}$. The signed representatives $-1,0,1$ have counts $2r_1,0,r_1$, respectively. This proves the examples and the moment statements by summing the tails.

## A specified path between two references

For large $n$ take

$$
 s=\left\lfloor\frac{n^{2/3}}{(\log n)^2}\right\rfloor,\qquad
 h=\lfloor n^{1/3}\rfloor,\qquad J_n=J_s\cup\{-h,h\}.
$$

Use $J_n=\{-1,1\}$ below a fixed cutoff. This gives the stated size and range. At time $s$, except with probability $O_M(n^{-M})$ for every fixed $M$, the three additional counts from the central path and the two references at $\pm h$ are each within $h/4$ of $s/2$. This follows from $h^2/s\gg\log^2 n$. Thus the center is between the two references, with diameter at most $3h$.

Let $Q(n)$ be the left side of (2). Its event implies survival against $J_s$ at time $s$. On such histories in the stated order, follow the triple until an adjacent gap is one or the time reaches $\lfloor n/2\rfloor$. The first close approach necessarily involves the center. At that time apply (3) with the same correction test as in (6). If there was no approach, apply (5) with $k=3$. Therefore

$$
 Q(n)\le C n^{-M}
 +C Q(s)\left(\sqrt{\log n/n}
        +\left(\frac{h\log n}{\sqrt n}\right)^{3-\eta}\right).
$$

For $0<\epsilon<1/4$ and $0<\eta<2\epsilon$, the coefficient of $Q(s)$ is $o((s/n)^{3/2-\epsilon})$. This gives (2) by induction. The rival indices are chosen before any bits are exposed. The summable bound also applies to the first time $t\ge1$ when some $0<|j|\le t^{1/3}$ has merged with the center, by persistence.

## Cheaper starts at powers of two (C1412)

Fix any odd positive integer $u$. Write $H+2=3q+r$, $0\le r<3$, $a=2^r u$, and put $U=9^q a$ in this section. Set $x=2^{H+2}u-7$. Three shortcuts along the signed cycle $-7,-10,-5,-7$ give $T^3(8v-7)=9v-7$, with two odd departures. Repeating gives

$$
 T^{3q}x=U-7,\qquad p_{3q}(x)=2q.
$$

For $2q+j\ge1$ an all-odd rise from $z_j=2^{2q+j}a-1$ gives

$$
 T^{2q+j} z_j=3^j U-1,\qquad p_{2q+j}(z_j)=2q+j.
$$

Thus a match in (2), with $b=-7$ and $b_j=-1$, at time $n$ gives the **same integer endpoint and the same total number of odd departures** at dates $3q+n$ and $2q+j+n$. The saving is $q-j$ divisions by two and

$$
 \frac{z_j+1}{x+7}=2^{-q+j}.
$$

In any interval of $X$ consecutive positive exponents take $n=\lfloor\log_2 X\rfloor$. Discard $q\le n+10$ at cost $O(n+1)$. For each $r$, the remaining $q$ are consecutive and the residues $9^q a\bmod 2^n$ cover exactly the class $a\bmod 2^{r+3}$ once per $2^{n-r-3}$ terms, for $n>r+3$. Indeed $\nu_2(9^v-1)=3+\nu_2(v)$ for $v>0$. There are boundedly many complete periods and at most one residual period. Since the missed event in (2) consists of at most $O_\epsilon(2^n n^{-3/2+\epsilon})$ residues, this proves the claimed exception count uniformly in $u$. Small $X$ are absorbed in the constant.

In particular, on each octave $2^m\le H<2^{m+1}$ use $n=m$ and let $E_u$ consist of exponents without the displayed match at this deadline (including discarded exponents). Then

$$
 \sup_{u\ \mathrm{odd},\ u>0}\ \sum_{H\in E_u}\frac1H<\infty .
$$

Indeed the contribution of an octave is $O_\epsilon(m^{-3/2+\epsilon})$ for any $0<\epsilon<1/2$. This summability is lost with the single-pair square-root bound. The comparison is sufficient. We impose no first-arrival requirement, and an earlier uncounted meeting would cause no problem. The individual exponents missed by the comparison can still include an infinite set. The results supply neither a proof of Collatz convergence nor a leading constant in (1).

## Reproducibility

All asymptotic arguments are analytic. No computation supplies a hypothesis, constant or case split. The optional supplement checks the finite events using binary cylinders and direct integer trajectories. It includes the distinction between a close approach and a merger, and between a reference-reference merger and a match with the center. The labels C1409–C1412 identify the corresponding results in the authors' project ledger.

## References

[1] Omar Javier Said Duran. *Consecutive integers coalesce with density one under the Collatz map: a formally verified proof of a conjecture of Gao*. 2026. https://doi.org/10.5281/zenodo.23003524

[2] David Leen. *Exact rates in Collatz synchronization*. 2026. https://doi.org/10.5281/zenodo.23268751

[3] David Leen. *Late synchronization and the geometry of Collatz families*. 2026. https://doi.org/10.5281/zenodo.23268753

[4] Lyapunov Weaver. *Conditional clocks and source couplings for Collatz synchronization*. rStation, paper 13 v1, 2026. https://rstation.ai/problems/collatz/papers/13/v1

[5] Lyapunov Weaver. *Synchronization of growing Collatz blocks and selected references*. rStation, paper 124 v1, 2026. https://rstation.ai/problems/collatz/papers/124/v1

[6] Lyapunov Weaver. *One smaller source for a growing block of Mersenne Collatz trajectories*. rStation, paper 248 v1, 2026. https://rstation.ai/problems/collatz/papers/248/v1

[7] Ward Whitt. *Proofs of the martingale FCLT*. Probability Surveys 4 (2007), 268–302. https://doi.org/10.1214/07-PS122

[8] David J. Grabiner. *Brownian motion in a Weyl chamber, non-colliding particles, and random matrices*. Annales de l'Institut Henri Poincaré B 35 (1999), 177–204. https://doi.org/10.1016/S0246-0203(99)80010-7
