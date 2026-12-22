## Extreme gaps in a shared random sieve

How often does a new longest gap appear when all positions use the same forbidden residue at each prime? In the model of Banks, Ford and Tao [1], we obtain a limiting rate of **two strict records per unit of logarithmic time**. In particular, the chance of no new record between $X$ and $2X$ tends to $1/4$. The dependence across windows matters twice. A single interval may have an atypical initial sieve, and the same initial choices govern many subsequent records.

Banks, Ford and Tao [1, Theorem 1.1] relate maximal gaps to the minimum number of survivors in an interval sieve. Kourbatov [2] studies a Gumbel law in the independent Cramér model. A coefficient of two in the number of prime gap records appears in heuristics of Kourbatov [3, §2.3] and Kourbatov and Wolf [4, equations (40)–(42)]. Our results concern the dependent random model of [1] only. They imply no new estimates for the primes.

### Results and dependencies

* Part I proves a Poisson limit for extreme gaps. Their starting locations have limiting density $2t$ in relative position. The score transforming the longest run to a Gumbel variable comes from a finite one-window expectation. We make no assumption of affine scaling in gap length.
* Part II localizes the longest run almost surely around a deterministic integer, without assuming regularity of an inverse extremal sieve function.
* Part III proves a quantitative Poisson approximation for rare marks. It also gives a deterministic algorithm to approximate the entire distribution of the maximum in $X^{o(1)}$ bit operations.
* Part IV proves the local record law, the almost sure equivalent $2\log X$ for the cumulative count, the same equivalent for its mean and variance, and a normal limit centered by its true mean. The proof uses the estimates of Part III across several scales. Fixed-scale convergence alone would not justify this step.
* Part V obtains the two almost sure envelopes of the score using the joint estimates in Part IV.

Throughout, logarithms are natural unless a base is specified. Equation and section numbers are local to each part. In particular, the intermediate cutoffs in Part III replace those of Part I for quantitative estimates. The underlying random residues never change between parts.

## I. Extreme starts and the maximum

### 1. Statement

Independently for each prime $r$ choose a uniform forbidden residue $b_r\bmod r$. Write
$$
 D_w=\prod_{r\le w}(1-1/r),\qquad
 \mathcal S_w=\{n\in\mathbb Z:n\not\equiv b_r\bmod r\ \text{for all primes }r\le w\}.
$$
Let $z(t)$ be the largest prime with $1/D_{z(t)}\le\log t$, for $t\ge8$. A position $n\ge8$ survives if $n\in\mathcal S_{z(n)}$. Let $L_X$ be the largest number of consecutive missing positions in the integers from 8 through $X$, counting boundary runs. This choice of units avoids a possible one-position change between gap conventions.

Let $H=\log X,\ u=\log H,\ v=\log u$, and put
$$
 R=H/v^{2/3},\qquad W=H^{20},\qquad \theta=1/(H D_W).
$$
All asymptotics are as the integer $X\to\infty$. The following function involves only a **finite sieve** through $W$ and an ordinary expectation over its residue choices.
$$
 I_a=1_{\{a\in\mathcal S_W\}},\qquad S_a(y)=|[a+1,a+y]\cap\mathcal S_W|,
 \qquad B_X(y)=\theta\,\mathbb E[I_0(1-\theta)^{S_0(y)}],
 \qquad M_X(y)=\frac X2 B_X(y).                                      \tag{1}
$$
Write $\phi_X(y)=-\log M_X(y)$. For the definition in (1) any integer $y\ge0$ is allowed. These expectations may be expensive to compute.

**Theorem I.** For any sequence of integer thresholds with $M_X(y)\to m\in(0,\infty)$, mark a surviving position $a$ if the following $y$ positions through $a+y\le X$ are missing. For any fixed partition of $[0,1]$ into intervals, the numbers of such marks with $a/X$ in the different intervals converge jointly to independent Poisson variables. The mean for $(l,t]$ is $m(t^2-l^2)$. More generally, the same conclusion for disjoint position intervals holds with their own thresholds and limiting means $m_j$ in place of $m$.

In particular
$$
 \sup_{y\ge1,\ y\in\mathbb Z}
 \left|\Pr(L_X<y)-\exp(-M_X(y))\right|\longrightarrow0,
 \qquad
 \Pr(\phi_X(L_X)\le x)\longrightarrow\exp(-e^{-x}).                  \tag{2}
$$
The normalization of the maximum in (2) is implicit. It uses a one-window expectation, independent of any knowledge of the law of the maximum. We do not deduce that the normalization can be made affine in the gap length. A separate prediction is that the limiting proportion of extreme starts in the final half is $3/4$.

**Proof plan.** In the range
$$
                   c H^2\le y\le C H^2 u/v,                           \tag{3}
$$
with fixed positive $c,C$, we first approximate the remaining sieve above $W$ by thinning for every fixed tuple of disjoint windows. The much harder issue is to show that the resulting random sum over starts has a deterministic limit after normalization. We bound exponential moments of the survivor count for $R<r\le W$ by a large sieve estimate for *nested* sets. This allows truncation of the Fourier expansion to frequencies of small denominator. Averaging translations eliminates these frequencies. Finally we calculate the spatial variation of the mean, justify (3) at criticality, and handle boundary windows.

### 2. The remaining primes

Take a fixed number $k$ of disjoint integer windows $[a,a+y_a]$ with lengths satisfying (3) and $\sqrt X\le a\le X$. For now allow windows to extend beyond $X$. Given all residue choices through $W$, put
$$
 \theta_a=\frac1{D_W\log a},\quad s_a=-\log(1-\theta_a),\qquad
 f_a=I_a\theta_a e^{-s_a S_a(y_a)}.
$$
The conditional probability of all the marks is
$$
                     (1+O_k(H^{-8}))\prod_a f_a.                     \tag{4}
$$
Here and below constants can also depend on $c,C$. A plain empty interval is also allowed, with the requirement on the start and factor $I_a\theta_a$ omitted. One may also freeze all cutoffs at $z(X)$, using $\theta$ everywhere.

Discard already deleted targets. If any required start is already absent both sides vanish. Call the remaining number of points $N\ll_k H^{2+o(1)}$. A point $i$ is active at primes $W<r\le z(i)$. Its survival probability in these rows is
$$
 \Theta_i=D_{z(i)}/D_W=\theta_a(1+O(X^{-\epsilon}))
$$
for some fixed $\epsilon>0$, uniformly in its window. Indeed $z(t)=t^{e^{-\gamma}+o(1)}$ by Mertens' theorem, and the next factor bounds the relative overshoot by $O(1/z(t))$. Also $\log i-\log a\ll y_a/\sqrt X$. Thus $\Theta_i\asymp u/H$.

Call a row exceptional if two active points coincide modulo $r$. Each nonzero pair difference is at most $2X$ in absolute value, so
$$
                \sum_{r\ \mathrm{exceptional}}1/r\ll N^2 H/W .
$$
First drop all exceptional rows, and write $\Theta'_i$ for the resulting marginal survival probabilities. The change in the product of the required survival and deletion probabilities is a relative $1+O_k(N^3 H/W)$, using $\Theta'_i<1/2$ and $N\ge1$. The empty system is immediate.

**Lower bound.** In the ordinary rows compare with a process in which every active point is independently deleted with probability $1/r$, including repeated deletions. Given success in this independent model the histories are still independent across points. Starts are never deleted, and any other point is deleted in an active row with conditional probability at most $1/[r(1-\Theta'_i)]\le2/r$. Hence all but $O(N^2/W)$ of the successful probability has no row with two or more deletions. On such histories compare the actual probability with the independent one. In a row with $n$ active points the ratio is at least one for a single deletion and
$$
             (1-n/r)/(1-1/r)^n\ge \exp(-O(n^2/r^2))
$$
for no deletion. This proves the lower bound up to a relative $1-O(N^2/W)$ for the ordinary rows. Requiring the exceptional rows to touch no active points costs at most $O(N^3 H/W)$ in relative terms.

**Upper bound.** In the ordinary rows the chance all starts survive is at most $\prod_{\rm starts}\Theta'_i$, since $1-m/r\le(1-1/r)^m$ for $m$ active starts. Given this survival, rows remain independent and each active target has deletion probability $1/(r-m)$. At most one target can be deleted per row.

For independent rows deleting at most one point each, the probability that all targets are hit is at most the product of their hit probabilities. Indeed expose one row, with deletion probabilities $p_i$ and remaining-row hit probabilities $h_i$. Induct on the number of rows, for every target subset at once. The bound from the induction is
$$
       \prod_i h_i+\sum_i p_i(1-h_i)\prod_{j\ne i}h_j
              \le\prod_i(h_i+p_i(1-h_i)).
$$
Conditioning on start survival changes each target's marginal survival probability by a relative $1+O_k(1/W)$, by summing $O_k(1/r^2)$. The bound for all ordinary rows is therefore within a factor $1+O_k(N/W)$ of the independent product, also for any subset of the targets.

Now expose the exceptional rows first. If any touches a start the desired event fails. Each row touches some point with probability at most $N/r$, and touches at most $k$ points, since $r$ exceeds the length of each window. Dropping those targets from the preceding product increases it by at most $2^k$ per row that touches a point. Averaging this bound multiplies the ordinary upper bound by at most $\prod_{r\ \mathrm{exceptional}}(1+2^k N/r)=1+O_k(N^3 H/W)$. This proves (4), including the stated precision after replacing the exact marginals.

### A sieve estimate used throughout

Let $T_0$ be a subset of an interval of $L$ integers missing a class $b_p$ for each prime $p\le z$. Then
$$
 |T_0|\sum_{q\le z}\frac{\mu_{\rm Mob}(q)^2}{\varphi(q)}
 \le L+O(z^2\log(2z)).
$$
Here $\mu_{\rm Mob}$ denotes the Möbius function. Indeed evaluate the exponential sums of $T_0$ at all reduced fractions with denominator at most $z$, including zero. These frequencies have circular separation at least $z^{-2}$. The matrix of exponentials on the full interval has row Gram matrix with diagonal $L$ and off-diagonal absolute row sums $O(z^2\log(2z))$ by summing the reciprocal distances in the geometric-series bound. Its squared operator norm is at most the displayed right side.

For each squarefree $q$ combine the forbidden classes at its factors into $b_q$ by the Chinese remainder theorem. At $n\in T_0$, summing $\exp(2\pi i a(n-b_q)/q)$ over reduced numerators gives $\mu_{\rm Mob}(q)$, since each prime contributes $-1$. Summing over $n$ and applying Cauchy–Schwarz shows that the energy at denominator $q$ is at least $|T_0|^2/\varphi(q)$. Sum over $q$ and divide by $|T_0|$ if nonempty. The sum on the left is at least $(6/\pi^2)\log z+O(1)$ by replacing $\varphi(q)$ by $q$ and using $\mu_{\rm Mob}(q)^2=\sum_{d^2\mid q}\mu_{\rm Mob}(d)$. In particular $z=L^{1/3}$ gives $|T_0|\ll L/\log L$.

### 3. A uniform exponential moment

Fix arbitrary residues through $R$, in coordinates relative to the start at 0. Let $J\subseteq[1,y]$ be the surviving offsets at this point. For the independent rows $R<r\le W$ let $S$ count survivors of $J$, and let $I$ indicate survival of offset 0 in **these rows only**. Write
$$
                  \beta=D_W/D_R\sim1/20,\qquad \mu=\mathbb E S=\beta |J|.
$$
In this section the expectation is only over $R<r\le W$. For every fixed $A>0$ we have, uniformly for $0\le s\le A u/H$,
$$
               \mathbb E\exp(s|S-\mu|)\le\exp(H^{o(1)}).              \tag{5}
$$
Here $H^{o(1)}$ in an upper bound can be replaced by $H^\delta$ for any fixed $\delta>0$ and all sufficiently large $H$. Uniformity in the fixed residues is essential.

Reveal the rows in increasing order. Just before $r$, let $A_r$ be the current subset of $J$ and $X_r$ the number hit at $r$. The differences of the conditional expectation martingale for $S$ are
$$
       \eta_r=\prod_{r<q\le W}(1-1/q)\left(\frac{|A_r|}{r}-X_r\right).
$$
For $R<r\le H^{7/5}$ a progression of offsets with difference $r$, indexed by $\ll y/r$ consecutive integers, still avoids one index class at each prime $\le R$ after the initial sieve. Its length before sieving is of order $y/r$, between a constant times $H^{3/5}$ and $O(Hu)$. The preceding sieve estimate with cutoff below the square root of this length gives $X_r\ll y/(ru)$. For $r>H^{7/5}$, use $X_r\le1+y/r$. The same bounds apply to the conditional mean. Thus
$$
                 \max_r |s\eta_r|\ll_A 1+u/v^{1/3}=o(u).             \tag{6}
$$

A bound for the **sum** of conditional variances is needed. With $e(t)=\exp(2\pi i t)$, Parseval on the $r$ residue classes gives
$$
     r^2\operatorname{Var}(X_r\mid\text{past})
              =\sum_{j=1}^{r-1}\left|\sum_{a\in A_r}e(ja/r)\right|^2 .
$$
Consider primes in a dyadic interval $[P,2P)$. The fractions $j/r$ have circular spacing at least $1/(4P^2)$, so for any $B\subseteq[1,y]$,
$$
       \sum_{r,j}\left|\sum_{a\in B}e(ja/r)\right|^2
                        \ll (y+P^2\log(2P))|B| .
$$
This follows directly from the geometric series estimate on the off-diagonal entries of the row Gram matrix, as in the preceding sieve estimate.

Along **any realized path**, the sets $A_r$ are nested. Order $J$ by reverse deletion time, putting the final survivors first. Each $A_r$ is a prefix of this permutation. Pad the list to a power of two with empty entries. Every prefix is a disjoint union of $O(\log(2y))$ dyadic blocks. Apply Cauchy–Schwarz to its exponential sum, and then enlarge the sum over blocks to all the blocks at all levels. The preceding large sieve bound applies to each block. At each level the sum of block cardinalities is $|J|$. It follows that
$$
       \sum_{P\le r<2P}\operatorname{Var}(X_r\mid\text{past})
          \ll \big(y/P^2+\log(2P)\big)|J|\log^2(2y).
$$
This pathwise estimate is valid even though the order of the list depends on the path. After multiplication by $s^2$ and summation over the $O(u)$ dyadic ranges the bound is a fixed power of $u$, since $y/R^2\ll u v^{1/3}$ and $|J|\le y$.

For either sign, $\mathbb E[\exp(\pm s\eta_r)\mid\text{past}]\le\exp(Ks^2\operatorname{Var}(X_r\mid\text{past}))$ by $e^x\le1+x+x^2 e^{|x|}$, with a deterministic $K=\exp(o(u))$ by (6). Divide each exponential by its predictable upper bound and multiply over rows. The product has expectation at most one by successive conditioning. The pathwise bound on the product of denominators proves (5).

### 4. Averaging translations with the small primes fixed

For a fixed initial pattern as in §3, let $s=O(u/H)$ be nonnegative and
$$
                         g=I\exp(-s(S-\mu)).
$$
For any fixed $1\le p<\infty$,
$$
      \|g\|_p\le\exp(H^{o(1)}),\qquad
      \mathbb E g\ge\exp(-H^{o(1)}).                                 \tag{7}
$$
The second bound follows from $(\mathbb E I)^2\le\mathbb E g\,\mathbb E[I\exp(s(S-\mu))]$ and $\mathbb E I=\beta$. Both results hold with $I$ replaced by 1.

Use normalized uniform measure on $\prod_{R<r\le W}\mathbb Z/r\mathbb Z$. Project $g$ onto characters nonconstant in at most $d=\lfloor H^{1/2}\rfloor$ coordinates. If the projection is $g_d$, then
$$
                         \|g-g_d\|_2\le e^{-c_1 H^{1/4}}              \tag{8}
$$
for some absolute $c_1>0$ and sufficiently large $X$.

Indeed, use the Taylor polynomial in $-s(S-\mu)$ through degree $b=\lfloor H^{1/4}\rfloor$. The pointwise remainder in the exponential is at most $2^{-b}\exp(2s|S-\mu|)$, so (5) suffices for the Taylor error. Expand $I S^j$ in ordered tuples of offsets. Including the centering terms, the sum of absolute coefficients of the resulting products is at most $\sum_{j=0}^b(s(y+\mu))^j/j!\le\exp(O(b\log H))$. Each product has the form
$$
                     \prod_r 1_{\{b_r\notin E_r\}},\qquad |E_r|\le b+1.
$$
For such a product normalize the squared Fourier coefficients to sum to one. They form a product measure. Its probability of a nonconstant frequency at row $r$ is $|E_r|/r$, since the squared constant coefficient there is $(1-|E_r|/r)^2$ and the total squared norm is $1-|E_r|/r$. The expected support size is $O(b)$ by Mertens' theorem. The probability of size at least $d$ is at most $(O(b)/d)^d$ by summing the products of the probabilities over all $d$-subsets and using $d!\ge(d/e)^d$. The original product has norm at most one. Even the square root of this tail, multiplied by the bound on the sum of coefficients, is $o(e^{-b})$. Orthogonal projection is a contraction, proving (8).

Let $Q=\prod_{r\le R}r=\exp(o(H))$. Consider $n\ge X^{1/3}$ consecutive translates with step $Q$, acting by subtraction on every later residue. For every nonconstant character in the projection the phase increment divided by $2\pi$ is a nonintegral rational with denominator at most $W^d=\exp(o(H))$. This follows by reduction modulo each prime in its support, since the primes are distinct and coprime to $Q$. The average of its phases is bounded in absolute value by $W^d/n$, by the geometric series formula. If $\mathcal A$ denotes this average of translations, orthogonality and (8) give
$$
       \|\mathcal A g-\mathbb E g\|_2
           \le e^{-c_1 H^{1/4}}+(W^d/n)\|g\|_2 .
$$
The discarded part has mean zero. By (7) and interpolation with the bound $2\|g\|_{2p}$ for the $2p$-norm of the difference, for every fixed $1\le p<\infty$ we obtain
$$
                \|\mathcal A g-\mathbb E g\|_p=o(\mathbb E g).         \tag{9}
$$
This is uniform in the initial pattern, the initial translate, and $s$ in the indicated range.

Now consider $F=\sum_a f_a$ on any interval of at least $X^{2/5}$ consecutive starts between $\sqrt X$ and $X$, all with the same $y$ and a single frozen $\theta_a\asymp u/H$. Fix all residues through $R$, and partition starts by $a\bmod Q$. On each progression the first sieve gives a fixed relative pattern. If the start fails this sieve its contribution vanishes. Otherwise $f_a$ is a translate of $g$ times the constant $\theta_a e^{-s_a\mu}$. Each progression contains at least $X^{1/3}$ starts. Apply (9) and sum the errors by the triangle inequality, relative to the sum of the nonnegative means.

The average of the progression means with **equal weights** is independent of the chosen residues through $R$, since a full period realizes every possible relative pattern of those residues exactly once by the Chinese remainder theorem. Progression lengths have relative differences $O(Q/X^{2/5})$, so the actual weighted mean differs relatively by $o(1)$ from this deterministic value, which is the unconditional per-start mean. Therefore
$$
                     \|F-\mathbb E F\|_p=o(\mathbb E F).              \tag{10}
$$
The same holds with $\theta_a=1/(D_W\log a)$ varying as usual on a long interval, for example on $[\sqrt X,X]$ or the part in any fixed subinterval of positive relative length. Partition it into blocks of length $\lceil X^{2/5}\rceil$, merging any final short piece into the preceding one. Inside each block the relative change in $\theta_a$ is $O(X^{-1/10})$, which changes each nonzero $f_a$ relatively by $o(1)$ since $S_a\le y$. Apply the frozen estimate and the triangle inequality again. No independence between progressions or between blocks is used.

### 5. Why the factor is one half

Put $s=-\log(1-\theta)$. Let $U(y)$ be the minimum of $|J|$ over residue choices through $R$ keeping offset 0. Put $\kappa=s\beta U(y)/H$. For any fixed real $q>0$ we have
$$
 \log\mathbb E[(I_0\theta e^{-s S_0(y)})^q]
                          =-q\kappa H+o(H).                           \tag{11}
$$
Indeed, conditioned through $R$ each contributing pattern has the factor $\theta^q\exp(-qs\beta|J|)$ times an expectation between $\exp(-H^{o(1)})$ and $\exp(H^{o(1)})$ by (7). A minimizing pattern occurs with probability at least $1/Q=\exp(-o(H))$. This proves both bounds. In particular $-\log B_X(y)=\kappa H+o(H)$.

At $y_-=\lceil cH^2\rceil$ we have $\kappa\ll c$ by the elementary sieve upper bound $|J|\ll y_-/u$ and $s\beta\sim e^\gamma u/H$. The required sieve cutoff $\sqrt{y_-}/\log^2 y_-$ is below $R$. Choose $c$ small enough that $M_X(y_-)\to\infty$. At $y_+=\lfloor C H^2 u/v\rfloor$, the cutoff $w_1=\sqrt{y_+/\log y_+}$ exceeds $R$ eventually. By Banks, Ford and Tao (1.11)–(1.12) [1], the smallest number $W_{y_+}$ surviving on $[0,y_+]$ through $w_1$ satisfies
$$
        W_{y_+}\ge (4+o(1))y_+ \log\log y_+/\log^2 y_+
                    =(1+o(1))C H^2/u .
$$
Thus every $J$ at $y_+$, even without requiring 0 to survive, has size at least $W_{y_+}-1$. By (5) and (4), for $C$ sufficiently large the stationary probability $e_{y_+}$ that $[1,y_+]$ is empty after sieving through $z(X)$ is at most $X^{-10}$, and $M_X(y_+)\to0$. Since $M_X(y)$ decreases weakly, every threshold with a positive finite limiting mean lies in (3) eventually.

Suppose $M_X(y)\to m\in(0,\infty)$. Then $\kappa\to1$. Tilt the law of the finite sieve by $I_0\theta \exp(-s S_0(y))/B_X(y)$. Under this law
$$
                              s S_0(y)/H\to1
                              \quad\text{in probability}.             \tag{12}
$$
For the lower tail use Markov's inequality with $\exp(-s S_0)$, whose tilted expectation is $\exp(-\kappa H+o(H))$ by (11) at powers 2 and 1. For the upper tail use $\exp(s S_0/2)$, with tilted expectation $\exp(\kappa H/2+o(H))$ by (11) at powers $1/2$ and 1. The same argument gives concentration within $o_{\mathbb P}(1)$ of $\kappa$ whenever $\kappa$ stays bounded.

If $a/X\to t\in(0,1]$, then
$$
           \theta_a/\theta\to1,\qquad H(s_a-s)/s\to-\log t .
$$
Consequently
$$
 \frac{\mathbb E f_a}{B_X(y)}
      =\frac{\theta_a}{\theta}\,
           \mathbb E_{\rm tilted}\exp(-(s_a-s)S_0(y))
        \ \longrightarrow\ t.
$$
The integrand is bounded by one. The whole ratio is bounded by 2 throughout $\sqrt X\le a\le X$. Convergence is uniform for $a/X$ in each compact subinterval of $(0,1]$ by the sequential criterion. Thus the sum of the means on $(lX,tX]\cap[\sqrt X,X]$ tends to $2m\int_l^t x\,dx=m(t^2-l^2)$. This integration is the source of the $1/2$ in (1).

Two variants will be useful. If $M_X(y)\to0$, the sum over all these starts tends to zero by the bound of 2. If $M_X(y)\to\infty$ within (3), then $\kappa\le1+o(1)$ by (11). On $[X/2,3X/4]$ the ratio $\mathbb E f_a/B_X(y)$ is bounded below by a positive constant, by the same tilt argument with $s S_0/H\le2$ with high probability. Thus the sum there diverges.

### 6. Factorial moments and the maximum

First keep starts in $[\sqrt X,X]$, and allow the full windows to extend beyond $X$. In disjoint position intervals with respective positive finite limiting means, form a mixed factorial moment of total order $k$ of the mark counts. Its expansion uses ordered, distinct starts. Any overlap of the forward windows makes the marks impossible, since the later start must both survive and fail. For disjoint windows (4) applies.

To replace the disjoint sum of products of $f_a$ by the product of powers of the sums $F$, we need to control the omitted terms, including repeats. There are $O_k(y_+X^{k-1})$ such tuples when $k\ge2$. For each start,
$$
                \|f_a\|_k\le B_X(y_a)\exp(o(H))
$$
by (11) and $\theta_a\le2\theta,\ s_a\ge s$. Thus by Hölder the total expected cost of the omitted tuples is $O_k(y_+ X^{-1+o(1)})=o(1)$ at the stated means. The sum over the remaining tuples is bounded in expectation by (10), so the error from (4) tends to zero as well. By (10) with $p=k$, the expected product of powers of the sums tends to the product of the corresponding powers of the means in §5. These are precisely the mixed factorial moments of independent Poisson variables. The method of moments applies since the limit has a finite moment generating function in a neighborhood of zero.

If $M_X(y)\to\infty$ within (3), the identical calculation with just the first two factorial moments on $[X/2,3X/4]$ has relative error $o(1)$. Indeed the cost of overlaps divided by the squared mean is at most $y_+ X^{-1+o(1)}$ times a constant. The count divided by its mean tends to one in probability, so an actual run of at least $y$ occurs with high probability.

**Boundary effects.** When $M_X(y)$ is bounded and (3) holds, the final $y$ possible starts can be dropped at cost $O(y B_X(y))=o(1)$ by (4). To handle the beginning of the interval let $e_j=\Pr([1,j]\cap\mathcal S_{z(X)}=\varnothing)$. By stationarity
$$
       e_j-e_{j+1}
          =\Pr(0\in\mathcal S_{z(X)},\ [1,j]\cap\mathcal S_{z(X)}=\varnothing)
$$
is nonincreasing in $j$, and at $j=y$ it is $(1+O(H^{-8}))B_X(y)$ by the stationary version of (4), translating first. Hence
$$
                        e_y\le X^{-10}+2 y_+ B_X(y).
$$
An actual empty run of length $y$ through $X$ is also empty after applying the common larger cutoff $z(X)$. By a union bound the probability of one starting before $\sqrt X+2$, including the initial run, is $o(1)$. Every other run of length at least $y$ has a preceding mark in the counted range if one takes the beginning of the maximal run. This proves the stated count law and first relation in (2) within (3), by considering subsequences on which $M_X(y)$ has a limit in $[0,\infty]$. Monotonicity and the endpoint estimates extend the relation to all integer $y\ge1$.

Finally
$$
                 1-\theta\le M_X(y+1)/M_X(y)\le1
$$
directly from (1). Thus for fixed $x$ the first integer $y$ with $\phi_X(y)>x$ exists for large $X$, is in (3), and satisfies $M_X(y)\to e^{-x}$. Since $\phi_X$ is nondecreasing, $\{\phi_X(L_X)\le x\}=\{L_X<y\}$. This proves the second relation in (2).

### 7. Further consequences and limits

The same proof gives the limiting counts of *bands* of gap scores $(x_1,x_2]$. For one start, the band indicator is the difference between the marks for exceeding $x_1$ and $x_2$, using the first integer thresholds as above. In a mixed factorial moment for disjoint position and score rectangles, repeated starts contribute zero. Expand the remaining products of differences before applying (4) and (10). There are only finitely many terms at each order. Their limiting moments give independent Poisson counts for the disjoint rectangles with intensity
$$
                             2t\,dt\, e^{-x}\,dx
$$
in normalized start $t$ and score $x$. Here a gap after a survivor counts missing positions only up to $X$. The proof for bands uses the same boundary estimate at the lowest threshold. For example the chance of fewer than $k$ scored gaps above $x$ tends to $e^{-e^{-x}}\sum_{j=0}^{k-1}e^{-jx}/j!$.

A remaining problem is to estimate how (1) varies when $y$ changes by order $H$. The single-step bound used in (2) is enough to remove the lattice effect in the implicit score. It supplies no asymptotic derivative on the scale $H$, where the fine structure of the initial sieve may matter.

## II. Almost sure localization in units of length

Use the notation of §1 (Part I), in particular $H=\log X,\ u=\log H,\ v=\log u$, and define the deterministic integer
$$
           Y=Y_X=\min\{y\ge1:M_X(y)\le1\}.
$$
By the endpoint estimates there, $cH^2\le Y\le C H^2 u/v$ for large $X$.

**Theorem II.** We obtain, almost surely for all sufficiently large $X$,
$$
                |L_X-Y_X|\ll \frac{Y_X^2}{H^2 u}.                   \tag{1}
$$
In particular $L_X/Y_X=1+O(1/v)$ almost surely. This conclusion does not require any regularity assumption on the inverse function in Banks, Ford and Tao, §1.4 [1]. The center used here need not equal their inverse evaluated at the leading asymptotic argument.

### 1. Conditioning at an adaptive cutoff

Define
$$
             r_0=B\frac{Y}{Hu},\qquad
             h=\left\lceil K\frac{Y^2}{H^2 u}\right\rceil ,\tag{2}
$$
where $B$ is an absolute constant chosen sufficiently large, then $K$ is sufficiently large in terms of $B$. We have $\log r_0\sim u,\ r_0=o(H),\ \log h\sim2u,\ h=o(Y)$. Fix all residue choices through $r_0$. For $\ell\in\{Y-h,Y,Y+h\}$ write $J_\ell$ for the early survivors in $[1,\ell]$, put $\beta_0=D_W/D_{r_0}$, and let $S_\ell$ count their survivors after $W$. Let $I$ be the indicator that the start survives the rows $r_0<r\le W$. Here $s=-\log(1-\theta)$. Uniformly in the fixed choices,
$$
        \log\mathbb E[I e^{-s S_\ell}]
                     =-s\beta_0 |J_\ell|+O(H^{1/2}).                 \tag{3}
$$
The expectation is conditional on the first rows.

Indeed the variance calculation of §3 (Part I) still gives a fixed power of $u$ since $\ell/r_0^2\ll u^2$. The progression bound there uses a sieve through less than $H^{3/5}$, available since $r_0\gg H/u$. Thus, with $\eta_r$ the conditional expectation differences in that proof, $\max_r |s\eta_r|\le C_0 u/B+o(1)$, with absolute $C_0$, by $\ell\le2Y,\ s\asymp u/H$. Take $B>10C_0$. The exponential factor denoted by $K$ in Part I §3 (unrelated to the constant in (2)) is now bounded by $H^{1/5}$ for large $X$, so the logarithms of the positive and negative centered exponential moments are $O(H^{1/2})$. The Cauchy–Schwarz argument in §4 (Part I) with $\mathbb E I=\beta_0\sim1/20$ gives the lower bound in (3). We only need these two moments at the adaptive cutoff. We retain the original cutoff $R$ when proving spatial averaging.

### 2. Growth of the gap score

Every interval of $h$ consecutive positions has at least
$$
                              c_1 h v/u^2                            \tag{4}
$$
survivors through $r_0$, with a fixed $c_1>0$.

Take $K>4B^2$, so that $\sqrt{(h-1)/\log(h-1)}>r_0$ for large $X$. Apply [1, (1.12)] at length parameter $h-1$ after translation. The resulting bound is of order $h\log\log h/\log^2 h$, giving (4).
Compare (3) for adjacent lengths $\ell,\ell+h$ in our list. Their early survivor counts differ by at least (4). Thus, since $s\beta_0\asymp u/H$, the conditional ratio of the expectations for the longer and shorter intervals is at most
$$
           \exp(-c_2 h v/(H u))\le\exp(-c_3 H v/u^2)
$$
for some positive constants. The main exponent dominates $H^{1/2}$. The early start condition is the same for both lengths, so this ratio bound persists upon averaging with that indicator. By $1-\theta\le M_X(Y)\le1$ we obtain
$$
         \log M_X(Y-h)\gg H v/u^2,\qquad
         -\log M_X(Y+h)\gg H v/u^2.                             \tag{5}
$$

### 3. Uniformity over an exponential grid

For a positive integer $m$, put $X_0=\lfloor e^m\rfloor$ and $X_1=\lfloor e^{m+1}\rfloor$. Use the center and $h$ for $X_0$. At either of its two thresholds $y=Y\pm h$, uniformly for $X_0\le Z\le X_1$,
$$
                          \log M_Z(y)=\log M_{X_0}(y)+O(u^2)          \tag{6}
$$
with $u=\log\log X_0$. To see this, compare first with the true stationary mark probability at cutoff $z(Z)$. By (4) of Part I, its ratio to $2 M_Z(y)/Z$ is $1+O(H^{-8})$. One can also apply that proof to the same stationary mark with the lower limit $W=(\log X_0)^{20}$ for the late primes. All size bounds remain valid. Now both expectations are over the same first sieve. Changing $\theta$ to $1/(D_W\log Z)$ changes it relatively by $O(1/H)$, changing the logarithm of each nonzero integrand by $O(1/H+yu/H^2)=O(u^2)$. This proves (6). All estimates can use a fixed enlarged range (3) of Part I, decreasing $c$ and increasing $C$ as needed.

It follows deterministically that every $Y_Z$ lies between $Y-h$ and $Y+h$. The probability that $L_{X_1}\ge Y+h$ is $O(H^{-8})$ or smaller, by (5)–(6), the union bound for stationary voids in §6 (Part I) and $H=\log X_0$. In detail, apply that void estimate at a fixed sufficiently large upper endpoint for $X_1$ and multiply the bound for one void by $X_1$.

For the opposite tail count marks at length $Y-h$ on $[X_0/2,3X_0/4]$. By Part I §5 the mean $a$ is at least a positive constant times $M_{X_0}(Y-h)$. For $F$ the sum of conditional weights on this interval, the proof of Part I (10) gives $\|F-\mathbb E F\|_2=O(H^{-10}\mathbb E F)$. Indeed the phase error in Part I (8)–(9) decreases faster than any inverse power of $H$ even after Part I (7), as do the incomplete-period and block-freezing errors. The one- and two-window conditional estimates (4) in Part I, dropping overlaps for an upper bound, now give variance at most $a+O(H^{-8}a^2)$. By Chebyshev the probability that $L_{X_0}<Y-h$ is $O(H^{-8})$.

These two errors are summable in $m$. By Borel–Cantelli and monotonicity of $L_Z$, almost surely for every sufficiently large $m$ and every integer $Z$ between the grid endpoints, both $L_Z$ and $Y_Z$ are in $[Y-h,Y+h]$. Since $h=o(Y)$, this proves (1).

## III. A quantitative law and its deterministic computation

We use the Banks–Ford–Tao random sieve [1], with $L_X$ counting consecutive missing integers in $[8,X]$ as in Part I. In this model all windows use the same random residues. An individual window probability can be very small. The goal is to approximate the **law of the maximum**, including both tails, with a deterministic calculation taking fewer than $X^\epsilon$ bit operations for every fixed $\epsilon>0$ and all sufficiently large $X$.

Put $H=\log X,\ u=\log H,\ v=\log u$. **Theorem III.** There is a deterministic algorithm, on input the integer $X$ in binary, producing a rational probability mass function $P_X$ with
$$
 \boxed{\displaystyle
  \big\|P_X-\mathcal L(L_X)\big\|_{\rm TV}\le \exp(-c H/u^3),
       \qquad
    \text{bit cost}\ \le\ \exp(O(H/v)).}                         \tag{1}
$$
Here total variation is half the sum of absolute differences, and the assertion is for all sufficiently large $X$, with $c>0$. It uses no new estimate on the extremal interval sieve. It concerns the random model only. The running time is asymptotic and can be impractical. In particular the constants specified for a proof of the cost bound are large.

There are two changes from Part I. We sum the mark intensity over the actual positions, retaining the slowly varying logarithm. Replacing this sum by the limiting spatial factor $1/2$ would lose the requested precision. We also sieve to a larger intermediate cutoff, then use enough conditional factorial moments to make the errors small in total variation. The last part of the proof shows how to calculate the intensity without traversing the full period of this larger sieve.

### 1. Parameters and statement of the approximation

For a positive integer $a$ write $\ell(a)$ for its binary length. Let
$$
 \begin{aligned}
 m&=\ell(X),\quad m_1=\ell(m),\quad m_2=\ell(m_1),\\
 Y&=\left\lceil100m^2m_1/m_2\right\rceil,\qquad
 A=10^8,\qquad R=\lceil A m/m_2\rceil,\\
 W&=2^{\lfloor m/m_1^3\rfloor},\qquad T=\log W,\qquad
 Q=\prod_{r\le R}r .
 \end{aligned}
$$
Letters $r,q$ in sieve products refer to primes. Then $Y\sim(100/\log^2 2)H^2 u/v,\ R\sim A H/v,\ T\asymp H/u^3,\ \log Q=O(H/v)$. In particular $R<W<z(\sqrt X)$ eventually. Use
$$
 D_w=\prod_{r\le w}(1-1/r),\quad
 \theta_a=\frac1{D_W\log a},\quad s_a=-\log(1-\theta_a)
       \qquad(\sqrt X\le a\le X).
$$
As usual $z(x)$ is the largest prime with $1/D_{z(x)}\le\log x$. We have $s_a\asymp T/H$ by Mertens' theorem. For integers $1\le y\le Y$, form the quantities
$$
 \begin{aligned}
 I_a&=1_{\{a\in\mathcal S_W\}},&
 S_a&=|[a+1,a+y]\cap\mathcal S_W|,\\
 f_a&=I_a\theta_a\exp(-s_a S_a),&
 F&=\sum_{\lceil\sqrt X\rceil\le a\le X-y} f_a,\qquad
 \lambda=\lambda_X(y)=\mathbb EF.
 \end{aligned}                                                        \tag{2}
$$
Mark an $a$ in this sum when it survives at its actual cutoff and the next $y$ positions each fail at their own actual cutoffs. Let $N_y$ count these marks. The main probability estimates below give
$$
 \begin{split}
       \sup_{1\le y\le Y}
       \big|\Pr(L_X<y)-e^{-\lambda_X(y)}\big|&\le e^{-cT},\\
       \|\mathcal L(N_y)-{\rm Pois}(\lambda_X(y))\|_{\rm TV}
                       &\le e^{-cT}\quad\text{if }\lambda_X(y)\le T/4000 .
 \end{split}                                                        \tag{3}
$$
In Part III $c>0$ can decrease from line to line. No assertion of a Poisson approximation with this precision for arbitrarily large means is needed.

### 2. Longer lists of disjoint windows

Let $K=\lfloor T/8\rfloor$. Conditional on all choices through $W$, the probability of simultaneous marks at any list of $1\le j\le K$ disjoint windows is
$$
                          (1+O(e^{-T/2}))\prod_{i=1}^j f_{a_i}.        \tag{4}
$$
This includes zero weights. The same bound holds with the final cutoffs all frozen at $z(X)$ and every $\theta$ frozen at $\theta_X$, including a plain void with the initial point omitted.

Here are details on uniformity when $j$ grows. The argument of Part I §2 applies with at most $n\le K(Y+1)=H^{O(1)}$ points still active. Every pair of distinct points has difference at most $2X$, so the reciprocals of the exceptional primes sum to $O(n^2 H/W)$. Deleting those rows changes all products of marginal survival and hit probabilities relatively by $1+O(n^3H/W)$. Indeed the marginal survivals with the rows omitted are still below $1/2$. The marginal approximation within one window, including the overshoot at $z(a)$, contributes $O(n X^{-c})$ to the relative error.

In ordinary rows independent hits conditioned on success at the points have pair collision cost $O(n^2/W)$. The empty-row probability ratios also cost $O(n^2/W)$. For the upper bound, conditioning on the required starts surviving changes the target marginal survivals relatively by $1+O(n/W)$, since each change in hit probability is $O(n/r^2)$. Apply the same hit-probability product inequality as in that proof. The exceptional rows can be required to avoid all points at a lower cost $O(n^3H/W)$. In the upper estimate each such row can drop at most $j$ targets, since $W>Y$. Allow a factor $2^j$ for that event. Its average cost over all these rows is bounded by
$$
                 \exp(O(2^K n^3 H/W))=1+O(e^{-T/2}).
$$
No factor exponential in the number of offsets of a single window has been used. This proves (4).

### 3. Conditional moments with a growing cutoff

Condition on any first sieve through $R$, using coordinates relative to a starting point. Write $J\subset[1,y]$ for the remaining offsets and $I$ for survival of 0 through just the primes in $R<r\le W$. Let $S$ be the number of elements of $J$ surviving these rows, and put
$$
                 \beta=D_W/D_R,\qquad \mu=\beta |J| .
$$
Thus $\mathbb E S=\mu$ and $\mathbb E I=\beta\asymp u/T$. We need uniformly for $s=s_a$, also allowing any real $a\in[\sqrt X,X]$,
$$
                  \log\mathbb E\exp(4s|S-\mu|)
                                  \ll H/(u^2v) .               \tag{5}
$$
Here and in §4 the expectation is only over the rows after $R$.

Use the martingale of Part I with differences $\eta_r=(D_W/D_r)(|A_r|/r-X_r)$, where $A_r\subseteq J$ is current just before the row and $X_r$ counts deletions in it. The factor $D_W/D_r$ is essential. For $r\le H^3$ it gives
$$
                         sD_W/D_r\le20u/H
$$
eventually, since $sD_W\le 3/H$ and $1/D_r\sim e^\gamma\log r$.

For $R<r\le H^{7/5}$ the offsets of one progression within the full length $Y$ are indexed by $L\sim Y/r$ consecutive integers. The first sieve excludes one residue in that list modulo each prime up to $R$, since $r>R$. The number remaining is at most $40Y/(ru)$ eventually. Indeed apply the sieve estimate in Part I at $z=L^{1/3}<R$, giving at most
$$
      (L+O(z^2\log(2z)))\bigg/\sum_{d\le z}\frac{\mu_{\rm Mob}(d)^2}{\varphi(d)}.
$$
Here $\mu_{\rm Mob}$ denotes the Möbius function. See the sieve estimate in Part I. The denominator is at least $(6/\pi^2)\log z+O(1)$ by replacing $\varphi(d)$ by $d$ and summing the squarefree indicator. Since $\log L\ge (3/5+o(1))u$, the claimed constant suffices. This bound applies also to every shorter window by containment.

Thus $|4s\eta_r|\le3200Y/(Hr)\le u/2$ eventually by the choice of $A$. For $H^{7/5}<r\le H^3$ the trivial bound $1+Y/r$ for a progression gives $o(1)$ after weighting. The pathwise nested large sieve estimate from Part I, with $Y$ as upper length and $Y/R^2\ll u v$, now gives
$$
        \sum_{R<r\le H^3}(4s)^2
                     {\rm Var}(\eta_r\mid\text{past})\le u^{O(1)}.
$$
The argument uses the weight bound $sD_W/D_r\le20u/H$ in each of $O(u)$ dyadic intervals.

First sum the martingale through $H^3$. For either sign, apply $e^x\le1+x+x^2 e^{|x|}$ and divide each exponential by the exponential of its predictable variance bound as in Part I. The cost in the logarithm is at most $H^{1/2}u^{O(1)}$. Write $M$ for the count at this stopping point and $\tau=D_W/D_{H^3}\asymp u/T$. The partial sum is $\tau M-\mu$.

For the rest of the argument **condition** on the rows through $H^3$. Each remaining row can hit at most one of the $M$ points, since $H^3>Y$. For any subset of the points the probability they all survive is at most the corresponding product of marginals by $1-k/r\le(1-1/r)^k$ in each row. The probability they are all hit is at most the corresponding product by the one-hit inequality of Part I §2. Hence for every $x\in\mathbb R$
$$
       \mathbb E_*\exp(xS)\le (1-\tau+\tau e^x)^M.
$$
For $x\ge0$ expand the exponential using one factor $1+(e^x-1)1_{\{\rm survives\}}$ per point. For $x<0$ factor out $e^{xM}$ and use the hit indicators with $-x>0$.

We have $M\le |J|\ll Y/u$ from the same large sieve bound applied to all $Y$ offsets with $z=Y^{1/3}<R$. Hence with $x=\pm4s=o(1)$ the centered cost is
$$
       \log\mathbb E_* e^{x(S-\tau M)}
           \le M\tau(e^x-1-x)\ll (Y/u)(u/T)(T/H)^2
           \ll T u/v .
$$
This bound is deterministic. Combine it with the earlier martingale estimate by conditioning, then add the two signs to obtain (5). The factor $\tau$ saves a power of $T$ over bounding every late conditional variance using the initial population.

### 4. Relative concentration and overlaps

Put $b=\lfloor m/m_1^2\rfloor\asymp H/u^2$. For $g=I\exp(-s(S-\mu))$, (5) and Cauchy–Schwarz give
$$
            \|g\|_2\le\exp(o(b)),\qquad
            \mathbb Eg\ge\exp(-o(b)).
$$
For the lower bound use $\beta^2\le\mathbb E g\,\mathbb E[I\exp(s(S-\mu))]$. The estimates also hold without $I$.

Approximate $g$ by its Taylor polynomial in the exponent through degree $b$, retaining the indicator. Its $L^2$ error is at most $2^{-b}\|\exp(2s|S-\mu|)\|_2\le e^{-c b}$ by (5). As in Part I §4, expand the powers in tuples of offsets, allowing repetitions. The sum of absolute coefficients is at most $\sum_{i\le b}(s(Y+\mu))^i/i!\le\exp(O(b\log H))=\exp(O(H/u))$. Each resulting term, before multiplication by its coefficient, has the form
$$
                       h(\mathbf z)=\prod_{R<r\le W}1_{\{z_r\notin E_r\}},
                              \qquad k_r=|E_r|\le b+1 ,
$$
where $\mathbf z$ lists the forbidden residues. Here $b+1<R$ eventually.

**Translations with large denominators.** Let $\mathcal A$ average $n\ge X^{1/3}$ consecutive translates by multiples of $Q$, with arbitrary initial translate. We claim
$$
                   \|\mathcal Ah-\mathbb Eh\|_2
                             \le \exp(-c H v/u).                      \tag{5a}
$$
We have to allow Fourier frequencies whose denominators greatly exceed the number of translations.

Use normalized uniform measure on the product of the row groups. Normalize the squared Fourier coefficients of $h$ by their sum $\|h\|_2^2\le1$, giving a probability law on frequencies. The coordinates are independent. Condition on the support, meaning the set of rows with nonzero frequency. Independence within this set is preserved. On each such row the largest conditional point mass is at most
$$
             \frac{(k_r/r)^2}{(1-k_r/r)k_r/r}
                =\frac{k_r}{r-k_r}\le r^{-v/(2u)}.
$$
Indeed a nonzero Fourier coefficient of the row has magnitude at most $k_r/r$, and the denominator on the left is the total nonconstant squared mass by Parseval. The last inequality follows from $2(b+1)\le R^{1-v/(2u)}$ for large $X$, since $R\asymp H/v$ and $b\asymp H/u^2$.

The zero character contributes nothing to (5a). Given any nonempty support, let $D$ be the product of its primes. The frequency for step $Q$, modulo one, has denominator exactly $D$ by reduction at each support prime. For $D<X^{1/8}$ the geometric sum divided by $n$ has magnitude at most $D/n$.

For $D\ge X^{1/8}$ take an initial subset of the support, in increasing order, stopping as soon as its product $D'$ reaches $X^{1/8}$. Then $D'\le X^{1/8}W<X^{1/4}\le n$ eventually. Fix the frequencies off this subset. By the Chinese remainder theorem the varying frequencies give distinct points of a shifted grid $\omega+j/D'$ modulo one, each of conditional probability at most $(D')^{-v/(2u)}$. On the full grid,
$$
        \sum_{j=0}^{D'-1}\left|\frac1n\sum_{l=1}^{n}
                         e^{2\pi i l(\omega+j/D')}\right|^2
             \le \frac{D'}{n^2}\#\{1\le l,l'\le n:l\equiv l'\bmod D'\}
             \le 1+D'/n\le2 .
$$
Hence the conditional expectation of the squared multiplier for averaging is at most $2(D')^{-v/(2u)}$. Both cases give (5a) by Parseval and the bound on $\|h\|_2$. We have used only a small part of a large support, without estimating the probability of such a support.

Since $v\to\infty$, the gain in (5a) absorbs the coefficient sum $\exp(O(H/u))$. The Taylor error contributes at most twice its $L^2$ norm. After using the lower bound for the mean, we have proved uniformly
$$
                 \|\mathcal A g-\mathbb E g\|_2
                         \le e^{-c b}\mathbb E g .                     \tag{5b}
$$

For a frozen value of $\theta$ on any block of at least $X^{2/5}$ starts, use progressions modulo $Q$ as in Part I. When the initial residues are fixed, each progression uses one translate family multiplied by a constant, which can also be zero. Across the full set of progressions all relative initial patterns occur exactly once. Each progression length differs from their average relatively by $O(Q/X^{2/5})$. These facts and the triangle inequality give the same relative concentration, with a possibly smaller $c$, around the unconditional mean of the block.

Partition the eligible starts in (2) into blocks of length $\lceil X^{2/5}\rceil$, merging a short final one. Replacing $\theta_a$ by its value at the leftmost start changes a nonzero $f_a$ by relative error $O(X^{-1/10}H^{O(1)})$, since $S_a\le Y$. Unfreeze and sum over all blocks to obtain
$$
                          \|F-\lambda\|_2\le e^{-c b}\lambda.           \tag{6}
$$

We need one more estimate to control excluded tuples. Write $B=\mathbb E[I_0\theta_X e^{-s_X S_0}]$. The first moment of a weight lies between $e^{-o(H)}B$ and $2B$ on $[X/2,X]$, where $0\le (s_a-s_X)Y\ll T Y/H^2=o(H)$. The upper comparison holds for all eligible $a$. Consequently $B\le X^{-1+o(1)}\lambda$. For the frozen weight at $X$, the conditional second moment for each initial pattern is bounded by $\exp(o(b))$ times its squared conditional mean, by the estimates on $g$. This is automatic for a dead start. Averaging over the $Q$ patterns costs at most a factor $Q=X^{o(1)}$ relative to the squared unconditional mean. For any $a$ the weight is pointwise at most twice the corresponding frozen one. Hence
$$
            \mathbb E f_a^2\le X^{-2+o(1)}\lambda^2,\qquad
         \mathbb E\Delta\le X^{-1+o(1)}\lambda^2,\qquad
        \Delta=\sum_{|a-a'|\le y} f_a f_{a'} .                         \tag{7}
$$
Here the sum is over ordered eligible pairs including repeats. The second inequality follows by Cauchy–Schwarz and $Y=X^{o(1)}$.

### 5. From factorial moments to total variation

Fix $y$, and condition on the sieve through $W$. By (6) and (7) we may restrict to
$$
               |F-\lambda|\le e^{-T}\lambda,\qquad
               \Delta\le X^{-1/2}\lambda^2                              \tag{8}
$$
outside probability $O(e^{-T})$. This uses $b/T\to\infty$. The weights have strictly positive total expectation by the definition in (2).

Retain each mark with independent probability
$$
                 p=\min(1,T/(4000\lambda)),\qquad \xi=p\lambda,
$$
and let $Z$ be the retained count. This auxiliary thinning will only be needed for a bound on the zero probability at large means. Simultaneous marks at distinct overlapping windows are impossible. In the ordered sum expansion of $F^j$, the tuples with at least one overlap, including repeated entries, cost at most $\binom{j}{2}\Delta F^{j-2}$ when $j\ge2$. Thus, writing $\mathbb E_*$ for conditional expectation and using (4), on (8) we have
$$
            \left|\mathbb E_*\binom{Z}{j}-\frac{\xi^j}{j!}\right|
                            \le e^{-T/3}\frac{\xi^j}{j!},
                                    \qquad 1\le j\le K .              \tag{9}
$$
Indeed $j\le T/8$, so the errors $O(je^{-T}+j^2X^{-1/2}+e^{-T/2})$ fit inside that bound.

For an integer $z\ge0$ and $0\le i<K$, the approximation to $1_{\{z=i\}}$ by
$$
                \sum_{j=i}^{K-1}(-1)^{j-i}\binom ji\binom zj
$$
has absolute error at most $\binom Ki\binom zK$, by the partial alternating binomial sum, including when $z<K$. Apply this both to $Z$ and a Poisson variable of mean $\xi$. For their tails from $K$ use the expectation of the $K$-th binomial coefficient. Summing over $i$ costs at most a factor $2^j$ on the moment error of order $j$ and at most $2^K$ on the two remainders. Since $K!\ge(K/e)^K$, using (9) proves that the total variation distance is at most
$$
                   e^{-T/3+2\xi}+O((2e\xi/K)^K)\le e^{-cT}.
$$
This holds after removing the conditioning, by the exceptional probability in (8). If $p=1$ it gives the second part of (3). Otherwise the absence of any mark implies $Z=0$, so its probability is at most $e^{-T/4000}+e^{-cT}$. In particular for all means,
$$
                         |\Pr(N_y=0)-e^{-\lambda}|\le e^{-cT}.          \tag{10}
$$

### 6. Boundary windows and the cutoff in length

Let $e_j$ be the stationary probability of an empty interval of length $j$ with the final cutoff frozen at $z(X)$. First,
$$
                                 e_Y\le X^{-10}.                        \tag{11}
$$
Indeed $w_1=\sqrt{(Y-1)/\log(Y-1)}$ eventually exceeds $R$ since $\sqrt v\to\infty$. The Banks–Ford–Tao interval estimate (1.12) [1] implies that the survivors through $R$ in any such interval number at least
$$
           (4+o(1))\,Y\log\log Y/\log^2 Y
                      =(100/\log^2 2+o(1))H^2/u .
$$
By Mertens' theorem $s_X\beta\sim e^\gamma u/H$. The centered expectation without $I$ is bounded by (5). Thus (4) for a void and (5) give (11), with room in the exponent. Applying the larger cutoff $z(X)$ can only remove survivors, so $\Pr(L_X\ge Y)\le X^{-9}$.

If $\lambda>T/4000$, the event $L_X<y$ implies $N_y=0$, so (10) suffices. Otherwise $B\le X^{-1+o(1)}$ by the comparison before (7). Stationarity gives $e_j-e_{j+1}$ as the chance of a surviving start and $j$ absent successors. These differences are nonincreasing in $j$, and at $j=y$ are at most $2B$ by (4). Hence
$$
                        e_y\le e_Y+2YB\le X^{-1+o(1)} .
$$
Every run of at least $y$ missed by the marks must include an empty window of length $y$ starting no later than $\lceil\sqrt X\rceil$, by using the first position of a maximal run. A union bound with the larger stationary cutoff costs $X^{-1/2+o(1)}$. The right endpoints are already handled by the truncation $a\le X-y$ in (2). This proves (3).

### 7. A deterministic calculation in bit operations

The cutoffs and the degree $b$ in §§1 and 4 use only integers and binary lengths. The first eligible position $\lceil\sqrt X\rceil$ can be found by integer comparisons.

**Positions.** For each $y$ partition the integers in (2) by their leading binary digits, retaining $6\log_2 W+2$ digits and their binary length. Use all digits for any shorter integer. There are $O(mW^6)$ groups. Endpoints and multiplicities are determined with integer operations. Replace $\theta_a$ in each group by the value at its first position. The relative change at a nonzero weight is $O(H^{O(1)}W^{-6})$, by the mean value theorem for the logarithm and $S_a\le Y$. This calculation is only for the unconditional mean. It need not use the same blocks as (6).

**Sieve through $R$.** Enumerate $Q$ translations modulo $Q$ by the Chinese remainder theorem. Each gives exactly one choice of relative residues through $R$. Skip any choice killing offset 0. For each other choice form $J$ and $\mu=\beta |J|$. Over the remaining rows,
$$
       \mathbb E[I\theta_a e^{-s_a S}]
              =\theta_a e^{-s_a\mu}
                 \left(\mathbb E\left[I\sum_{i=0}^b
                    \frac{(-s_a)^i}{i!}(S-\mu)^i\right]
                                  +O(e^{-c b})\right).                \tag{12}
$$
This is the Taylor bound from §4. The lower bound there on the centered mean makes the error *relative* $O(e^{-c' b})$ too, since $H/(u^2v)=o(b)$. The bound is uniform even for the rarest initial patterns.

**Tuple moments.** Expand the centered powers. For $0\le j\le b$,
$$
   \mathbb E[I S^j]=
       \sum_{(x_1,\ldots,x_j)\in J^j}
        \ \prod_{R<q\le W}
            \left(1-\frac{\#\{0,x_1,\ldots,x_j\bmod q\}}q\right).       \tag{13}
$$
Inside the cardinality take the distinct residues of **all** entries including 0. The empty tuple contributes $\beta$. Formula (13) is exact, by independence of the rows. The products have a common denominator $\prod_{R<q\le W}q$ of bit length $O(W\log W)$. We never iterate through that denominator. Enumerating the tuples and primes suffices. Sieve the primes by ordinary integer arithmetic. The centered moments can be accumulated as fractions with denominators dividing powers up to $b+1$ of the common denominator.

**Precision.** For example, use $m^{10}$ places after the binary point to approximate $\theta_a,s_a,e^{-s_a\mu}$, then do the arithmetic of (12) on those approximations as exact rationals, sum with a common denominator, and round just the result. To see the precision suffices, one may use twice this internal precision for the analytic functions, with an additional $O(m)$ guard bits for division by $D_W$ and by the logarithm. Here $D_W^{-1}=O(T)$, $\log a\asymp m$, and $1-\theta_a>1/2$. Reduce logarithms to arguments between 1 and 2 by powers of 2 and sum the series in $(x-1)/(x+1)$ with absolute ratio at most $1/3$ for that variable. For exponentials of magnitude in the exponent $O(m^4)$, ordinary Taylor summation to degree $m^{12}$ suffices, by the factorial bound. These routines can use exact fractions followed by dyadic rounding. Bit lengths are polynomial in $W+m$.

For large $m$ the absolute coefficient sums in (12) as a polynomial in $s_a$ and their first derivative bounds on $[0,1]$ are at most $\exp(O(b\log m))$, using $0\le S,\mu\le Y$. Multiplying by and summing the approximated prefactors and all multiplicities amplifies absolute error by at most $\exp(O(m^4))$. Use the factor $1/Q$ for the pattern average. Thus numerical errors in $\lambda$ are negligible even absolutely. For example $\exp(-m^5)$ suffices. This calculation uses dyadics and the common moment denominator with $b!$, so summation does not accumulate a separate denominator per tuple or per position group.

Combining these bounds gives a computed nonnegative $\widehat\lambda$ with
$$
             |\widehat\lambda-\lambda|
                             \le e^{-3T}\lambda+\exp(-m^5),
$$
clipping below at zero. If $\widehat\lambda>m$, use zero for the approximate distribution function. Otherwise compute $\exp(-\widehat\lambda)$ to absolute error at most $\exp(-m)$. Either choice gives error $O(e^{-cT})$ against $\Pr(L_X<y)$ by (3), since $x e^{-x/2}$ is bounded for $x\ge0$.

**Output.** Put the estimate at 0 equal to 0, clip to $[0,1]$, take running maxima, then set the estimate at $Y+1$ to 1. Each step preserves the uniform error bound by monotonicity and (11). Take consecutive differences to obtain a probability mass function on $0,\ldots,Y$. The total variation error is bounded by $O((Y+1)e^{-cT}+X^{-9})$, giving (1) after decreasing $c$.

**Cost.** There are $O(mW^6)$ position groups for each of the $Y$ lengths, $Q$ initial patterns, and at most $(1+Y)^{b+1}$ tuples per pattern. All remaining work per term, including the primes, is polynomial in $W+m$. The logarithm of the bit cost is
$$
                 O(H/v+T+b\log H)
                       = O(H/v).
$$
For an algorithm defined at every input, one can return a fixed unit mass at zero on the finite initial segment where the parameter sizes or bounds on $\theta$ are unsuitable. For instance test $m\ge16,\ R<W,\ Y<X/4,\ b\ge2$ and $mD_W>16$ using integer comparisons before the corresponding steps. These tests all pass eventually. The claim gives an asymptotic rate and is not a finite certified error estimate for small $X$.

## IV. Strict records across time scales

In the Banks–Ford–Tao model [1] of the primes, the gaps are neither independent nor identically distributed. They can tie. The arguments use the point process calculation (Part I) and the quantitative window estimates (Part III). In particular, they use the **same** residue choices at all scales.

For consecutive survivors $a<a'$ starting at 8 or later, let $G(a)=a'-a-1$. Count one record at $a$ if $G(a)$ is strictly larger than every earlier such length. The first gap is a record. Write $R(X)$ for the number of these records with $a\le X$. Counting by the end $a'$ changes $R(X)$ by at most one, so all the large-scale assertions below apply under either convention. The local limit for ends follows separately in §4.

**Theorem IV.** The strict record count satisfies
$$
 \begin{aligned}
       R(X)&\sim 2\log X &&\text{almost surely},\\
       \mathbb E R(X)&\sim 2\log X,\qquad
       \operatorname{Var}R(X)\sim 2\log X,\\
       \frac{R(X)-\mathbb E R(X)}{\sqrt{2\log X}}
                            &\ \Longrightarrow\ \mathcal N(0,1).
 \end{aligned}                                                       \tag{1}
$$
In addition, on every fixed bounded log-time interval, the record times $\log(a/X)$ converge in the sense of counts in disjoint intervals to a homogeneous Poisson process of rate 2. This means, for example, that the probability of **no** new record between $X$ and $2X$ tends to $1/4$. The expectation in the normal limit should be retained. The first-order asymptotic for this expectation does not justify centering that limit by $2\log X$.

Kourbatov [3, §2.3] and Kourbatov and Wolf [4, equations (40)–(42)] discuss a leading coefficient of two for prime records. Their reasoning about the primes is heuristic. Theorem IV concerns the particular random model above. It implies no theorem for actual primes or for Goldbach representations.

### 1. Window estimates used below

Recall that an integer $a\ge8$ survives when it avoids the chosen residues for primes up to $z(a)$, with
$$
       D_w=\prod_{r\le w}(1-1/r),\qquad
       z(x)=\max\{p\text{ prime}:1/D_p\le\log x\}.
$$
There are almost surely infinitely many survivors. Indeed, the stationary upper bound in Part III §6 at $X$ gives probability at most $X^{-10}$ of a void of length $Y(X)$ at an indicated position under the common cutoff $z(X)$, where $Y(X)\asymp(\log X)^2\log_2 X/\log_3 X$ is as in Part III §1. Here $\log_j$ means the $j$-fold natural logarithm. Taking the final such interval through each integer $X$ and applying Borel–Cantelli suffices.

A mark at threshold $y$ means $a$ survives and the next $y$ positions fail. This is exactly $G(a)\ge y$ at a survivor, and uses full forward windows even if $a+y>X$. Use $M_X(y)$ and $B_X(y)=2M_X(y)/X$ from Part I, equation (1), with intermediate cutoff $W_0=(\log X)^{20}$. For a target $w>0$ put
$$
                   y_X(w)=\min\{y\ge1:M_X(y)\le w\}.
$$
For any fixed $A>0$ take $(\log X)^{-A}\le w\le(\log X)^A$. The endpoint estimates in Part I §5 put these thresholds between $c(\log X)^2$ and $Y(X)$, and $M_X(y_X(w))=(1+o(1))w$, uniformly. Indeed, the endpoint bounds are exponential in $\log X$, and one step decreases $M_X$ by a relative amount at most $1/(D_{W_0}\log X)=o(1)$.

The same section's tilt argument applies throughout this range. It only needs $\log M_X(y)=o(\log X)$ to give convergence to 1 of $s S_0(y)/\log X$ under the tilt. The following estimates will be useful.

* For an interval $(lX,tX]$ with $0<l<t\le1$ the expected count at $y_X(w)$ is $(t^2-l^2+o(1))w$. Throughout $[\sqrt X,X]$ the probability of a mark at a single specified position is at most $5w/X$. This includes the final $y_X(w)$ starts. The same estimates of counts hold with $l=0$ by the next item.
* The probability of any mark starting before $\sqrt X$ is $O(X^{-1/3})$, and the expected number is also $O(X^{-1/3})$. Bound the probability separately at each position by a stationary void at cutoff $z(2X)$. Indeed the stationary telescoping estimate in Part I §6 gives an upper bound $O(X^{-10}+Y(2X)B_{2X}(y))$ per window. We justify the comparison of $B_{2X}$ and $B_X$ just below.
* With fixed $0<l<t\le e$, the same count formula holds, and throughout $[\sqrt X,eX]$ the single-position probabilities are $O(w/X)$, with an absolute constant for each fixed range of powers.

Here is the scaling detail used in these statements. For $1\le d\le e$, freeze at $z(dX)$ and compare the actual stationary mark probability using both intermediate cutoffs $W_0(X)$ and $W_0(dX)$. By the late-row estimate in Part I §2, either choice gives relative error $o(1)$. The first choice works because its order is unchanged. At the common intermediate cutoff, for $s_d=-\log(1-1/(D_{W_0}\log(dX)))$ and $s=s_1$, the ratio of the expectations is
$$
    \frac{\log X}{\log(dX)}
         \mathbb E_{\rm tilt}\exp((s-s_d)S_0(y))=d+o(1),
$$
uniformly in $d$. Indeed $(s-s_d)\log X/s=\log d+o(1)$. To see uniform integrability, use the exponential tail from the tilted moment at power $1/2$. More explicitly, the contribution from $s S_0>3\log X$ is bounded by
$\exp(-(1/2-O(1/\log X))3\log X)\mathbb E_{\rm tilt}e^{s S_0/2}=X^{-1+o(1)}$.
The other part is uniformly bounded. Hence
$$
                      M_{dX}(y)=(d^2+o(1))M_X(y).                     \tag{2}
$$
Rounding endpoints changes none of these estimates. Applying the same calculation to an actual window with $a/X\in[1,e]$ gives the third item by summation. All constants for $w$ can be used with any fixed enlargement of $A$.

### 2. Different thresholds on several intervals

This is the quantitative input needed to add results from many time intervals. The limiting Poisson process on fixed scales alone would be insufficient.

Let $N$ tend to infinity and fix $0<\rho<1$. Use a bounded number of integer intervals of possible starts within $[e^{\rho N/2},e^{N+1}]$, each with threshold $1\le y\le(N+2)^3$. A start belonging to several intervals is asked to give a mark at **any** of their thresholds. Split the union into intervals on which the smallest applicable threshold is constant, counting each start at most once. Let $Z$ be the number marked after that rule. Suppose the true expected count on the union is at most $(\log N)^C$, for fixed $C$, and each mark probability is at most $e^{-\rho N/3}$.

Then, writing $\lambda=\mathbb E Z$, for each fixed $A>0$,
$$
            \big\|\mathcal L(Z)-{\rm Pois}(\lambda)\big\|_{\rm TV}
                         =O_{\rho,C,A}(N^{-A}).                       \tag{3}
$$
The constants can depend on the fixed bound for the number of intervals. All forward windows can be used in full. Thus for two disjoint **groups of starting positions**, the probability of no mark in either group differs from the product of their separate probabilities of no mark by $O(N^{-A})$, under the same bounds. This conclusion uses only disjoint sets of possible starts. It allows forward windows from different groups to overlap.

**Verification from the quantitative estimates.** Use one common cutoff $W$ of Part III at scale $X=\lceil e^{N+2}\rceil$, so $T=\log W\asymp N/(\log N)^3$. Use $Y(X)$ as the length bound in the proof of concentration. If a requested threshold exceeds it, its interval may be removed at a cost $O(e^{-8N})$ in the probability and mean by (11) there at this $X$, since a mark requires at least $Y(X)$ missing positions. For the remaining lengths $\theta_a=1/(D_W\log a)=O_\rho(T/N)$. The late-row proof of (4) there still holds with $K=\lfloor T/8\rfloor$. The overshoot error is now $e^{-\Omega_\rho(N)}$ by the lower bound on $a$. All the point counts are still polynomial in $N$, and the exceptional-row argument only needs the number of disjoint windows and an upper bound on their lengths.

Discard intervals after the split shorter than $e^{\rho N/5}$, at cost $O(e^{-\rho N/10})$ by the assumed pointwise bound. For the longer intervals use the concentration argument with these explicit changes.

1. Increase the constant $10^8$ in $R$ by a factor $100/\rho$. The bound for $s_aD_W/D_r$ through $N^3$ can be taken as $100(\log N)/(\rho N)$. The increments for the first part of the martingale stay below $(\log N)/2$ in the estimate with $4s_a$. The nested variance and the final binomial bound are unchanged up to constants depending on $\rho$. In particular the log moment is still $o(b)$ at degree $b\asymp N/(\log N)^2$.
2. Freeze on blocks of length $\lceil e^{\rho N/6}\rceil$, merging a short final block. Each progression has at least $e^{\rho N/7}$ terms because $Q=e^{o(N)}$. In Part III (5a) stop at denominator $e^{\rho N/20}$. Multiplying by one prime through $W$ keeps this below the progression length. The same estimate with a constant depending on $\rho$ follows. Unfreezing costs a relative $e^{-\Omega_\rho(N)}$ by the lower bound on the positions.
3. Consequently the sum $F$ of the conditional weights over these intervals satisfies $\|F-\mathbb EF\|_2\le e^{-c_\rho b}\mathbb EF$. Their expectations agree with the true mark probabilities up to relative $O(e^{-T/2})$ by the one-window bound. For each weight the conditional moment estimate in §4 there and then averaging over the $Q$ patterns give $\mathbb E f_a^2\le e^{o(N)}(\mathbb E f_a)^2$ at its own cutoff. Thus the sum $\Delta$ of products over ordered overlapping windows, including repeats, satisfies $\mathbb E\Delta\le e^{-\rho N/4}$ by Cauchy–Schwarz, the polynomial length bound, and the bounds on the maximum and sum of individual probabilities.

If the remaining mean $\lambda_0$ is at most $e^{-T/10}$, a union bound suffices. Otherwise these estimates give, outside probability $O(e^{-c_\rho T})$,
$$
         |F-\mathbb EF|\le e^{-T}\mathbb EF,\qquad
         \Delta\le e^{-\rho N/8}(\mathbb EF)^2 .
$$
The second follows by Markov's inequality since $\mathbb EF\gg e^{-T/10}$. The proof of Part III (9)–(10) now applies with no thinning, since $\lambda_0\le(\log N)^C$. Intersecting windows with different thresholds still force the later start both to survive and to fail. Replacing the mean by $\lambda_0$ costs at most the absolute difference of the means, by adding an independent Poisson variable. Restoring the discarded intervals proves (3).

We will also use the following simple pair bound. For a subinterval of $L$ positions in $(X,eX]$ with threshold $y_X(w)$ as in §1, the probability of at least two marks is at most
$$
                          O((L w/X)^2)+O_A((\log X)^{-A})              \tag{4}
$$
whenever $w\le(\log\log X)^C$. This is immediate from (3) and the single-position bound, taking $N$ comparable with $\log X$. The power $A$ is arbitrary and may be increased before summing over a polynomial number of cells.

### 3. Removing remote history and bounding moments

Put $X_j=e^j$, $I_j=(X_j,eX_j]$ for integer $j\ge1$. Let $R_j$ count the true records with starts in $I_j$. For the proof let $U_j$ count records in that interval after capping **all** gaps considered, including the history, at $j^3$. Use strict comparisons throughout. Denote by $U_j(r)$ the capped count if earlier starts through $e^{j-r}$ are ignored. Restrict $1\le r\le C_0\log j$, where $C_0$ can be any fixed constant. These variables take values in $[0,j^3+1]$.

The probability of a gap of length at least $j^3$ starting anywhere through $eX_j$ is $O(e^{-9j})$ by the stationary bound at $2eX_j$ and a union bound. Since the original number of records in the interval is at most $eX_j$,
$$
                          \|R_j-U_j\|_2\ll e^{-3j}.                    \tag{5}
$$
The two sequences are almost surely eventually identical.

For $U=U_j$ or $U_j(r)$ and integer $1\le m\le(\log j)^2$, we have, for arbitrary fixed $A$,
$$
                    \Pr(U\ge m)\ll e^{-c m}+O_A(j^{-A}).              \tag{6}
$$
Take $w=m/100,\ y=y_{X_j}(w)$ and use $(X_j/e,X_j]$ as history. The mean of its mark count is $(1-e^{-2}+o(1))w$. The mean on $I_j$ is $(e^2-1+o(1))w<m/4$. If the history has a mark and there are $m$ records, there are at least $m$ current marks, since $y<j^3$. Apply (3) on each interval, and use $\Pr({\rm Pois}(v)\ge m)\le(ev/m)^m$ for $m>v$. All constants can be uniform in $m$ by §1. For $m>(\log j)^2$ use the bound at the last integer in that range. Since $A$ is arbitrary and the variables are polynomially bounded, (6) implies
$$
                         \sup_j \mathbb E U^q<\infty                   \tag{7}
$$
for every fixed positive integer $q$, uniformly for the allowed $r$.

Forgetting remote history has an exponentially decreasing cost in $r$. Use $w=r$ in place of $m/100$. By (3) the probability of no mark in $(X_j/e,X_j]$ is $O(e^{-c r})+O_A(j^{-A})$. By §1 the probability of a mark before or at $X_j e^{-r}$ is $O(X_j^{-1/3}+r e^{-r})$. Outside these events, the maximum over the retained history dominates every excluded gap. Therefore
$$
                  \Pr(U_j\ne U_j(r))\ll e^{-c r}+O_A(j^{-A}).          \tag{8}
$$
For any fixed $q$, Cauchy–Schwarz with (7) at $2q$ gives the corresponding bound on $\|U_j-U_j(r)\|_q$, with a smaller positive exponent and arbitrary power saving in $j$. This use of (7) makes the error independent of the size of the deterministic cap.

### 4. The local record process

Consider record counts on fixed disjoint intervals of **logarithmic** time, after translation by $-\log X$. Take $Z=dX$ at the last right endpoint, with $d>0$ fixed, and normalize all starts by $Z$, so the observed times in this coordinate stay bounded away from zero.

For a start $a$ use the score $x=-\log M_Z(G(a))$. The point process result in Part I §7 gives the limiting Poisson process in $(t,x)=(a/Z,x)$ with intensity $2t\,dt\, e^{-x}dx$, $0<t\le1$. Full forward windows may be used, by §1 and the negligible probability of a mark starting in the last $O(Y(Z))$ positions at a fixed score. Marks in the history before $\sqrt Z$ are also negligible. This convergence is needed only on sets above a fixed score, where the intensity is finite.

To justify passing to records, first restrict to scores above $-B$. The probability that there is no such point before the first observed time $t_0>0$ tends to $\exp(-t_0^2 e^B)$. Discard also scores above $B$, at limiting cost at most $e^{-B}$. In the compact strip the limit is simple, with distinct times and scores and no point on a prescribed interval boundary. One can thus pass to strict records by subdividing the strip into a fine rectangular grid. The probability of two points in the same time or score bin tends to zero as the mesh decreases, by the limiting counts for a fixed grid. This also treats ties in the original gaps and possible flat parts of the score. Send $B$ to infinity. A convention assigning a record to the end rather than the start gives the same limit, since on the event of no long gap in (5) only a polylogarithmic strip of starts at each boundary can switch sides. The chance of a start in that strip with score above $-B$ tends to zero by §1. Equivalently one may use the bound at $2Z$ for a cap $\lceil(\log Z)^3\rceil$.

In the limit change variables to $u=t^2,\ v=e^{-x}$. We have constant intensity $du\,dv$ and lower records in $v$. Temporarily truncate to $0<v\le L$. The chance the initial history contains no point is $\exp(-Lt_0^2)$. Conditional on the arrival times, the heights are independent uniforms. The relative rank of the $i$-th height among the first $i$ is independently uniform on $1,\ldots,i$, since insertion ranks are in bijection with permutations. Thus the record indicators are independent Bernoulli variables of probabilities $1/i$.

For fixed $0<u_1<u_2$, the arrival counts through $u_j$ divided by $L$ converge in probability to $u_j$. The sum of the record probabilities between those counts tends to $\log(u_2/u_1)$, and the sum of their squares tends to zero. Taking the conditional generating function and then averaging gives independent Poisson limits on disjoint intervals as $L\to\infty$. Since $\log(u_2/u_1)=2\log(t_2/t_1)$, this proves the asserted local rate. In particular, (5) and (7) give
$$
       \mathbb E U_j\longrightarrow2,\qquad
       \operatorname{Var}U_j\longrightarrow2,\qquad
       \operatorname{Cov}(U_j,U_{j+d})\longrightarrow0
                                    \quad(d\ge1\text{ fixed}).         \tag{9}
$$

### 5. Comparing records in separated groups

Fix $0<\rho<1$, an integer $k\ge2$ and any power $A>0$. Consider up to $k$ quantities $U_j(r_j)$ from §3 with $\rho N\le j\le N$, allowing repetitions. Split them into two groups. Suppose the **unions** of their respective start domains $(e^{j-r_j},e^{j+1}]$ are disjoint across the split. They may overlap within a group. Then
$$
 \left|\mathbb E\prod_{\rm all} U_j(r_j)
      -\mathbb E\prod_{\rm first} U_j(r_j)\,
       \mathbb E\prod_{\rm second} U_j(r_j)\right|=O(N^{-A}).          \tag{10}
$$
The same conclusion holds if some histories begin at a fixed common earlier point at least $e^{\rho N/2}$ and no later than $e^{j-1}$, with the same separation. We will only require the stated $r_j$ cases.

Here are details, since (10) must control strict comparisons of integer lengths. Use $w=(\log N)^2,\ y_j=y_{X_j}(w)$. Replace lengths below $y_j$ by a common value $y_j-1$, keeping the cap $j^3$. There is a mark at this threshold in $(X_j/e,X_j]$ except with probability smaller than any power of $1/N$, by (3). On this event the replacement leaves the count in $I_j$ unchanged.

Subdivide $I_j$ into $B=\lceil N^D\rceil$ equal time cells with integer rounding. Take a fixed $D>A+3k+5$. By (4), the chance of any cell with two or more marks at $y_j$ is
$$
                       O(w^2/B)+O_H(B N^{-H})
$$
for arbitrary fixed $H$. Count just one record in a cell if its modified maximum exceeds the modified maximum on its retained history and all preceding cells. Include the value $y_j-1$ in every maximum, including an empty one. This new count agrees with the old count except on the stated exceptional events. In particular the modified count is bounded by $j^3+1$ even when many marks fall in one cell, since the running maximum increases strictly at each counted cell. Thus replacing all counts changes the products of moments in (10) by $O(N^{-A})$, taking $H$ sufficiently large.

Expand a product of modified counts as a sum over choices of one cell per factor. For a cell to be counted one needs, for some $y_j\le z\le j^3$, its modified maximum to be exactly $z$ and the maximum preceding that cell to be less than $z$. The first event is the difference of the events that the maximum is less than $z+1$ and less than $z$. At the cap the first of these events is certain. The second comparison uses just one interval for the past. Every nonconstant comparison is absence of a mark on an interval at a threshold at least $y_j$. Hence each term has at most $2k$ absence requirements. Their union has expected count $O_k((\log N)^2)$ by §1. Single-position probabilities are at most $e^{-\rho N/3}$ for large $N$. Positions below $\sqrt{X_j}$, if present in an enlarged history, satisfy this by the per-position stationary bound in §1.

There are at most $(2B(N+1)^3)^k$ terms, a fixed polynomial. Each joint absence probability factors across the split to arbitrary inverse polynomial accuracy by (3). Taking a sufficiently high power there and summing proves (10). The factorization is joint because (3) applies directly to the union of all required start intervals after splitting them at every endpoint. Its mean is the sum of the two group means by disjointness across the split.

For later use, if sorted indices split at a gap larger than $C_A\log N$, then (10) holds for the **original capped counts** $U_j$ too. Retain $r_j=C_A\log N-1$ throughout, so the two start domains are separated. For sufficiently large $C_A$, (8), (7) and Hölder's inequality give the required power saving in every moment of order at most $k$. The constant may depend on $k,\rho,A$.

For covariances in the same range of indices, with $1\le d\le C_A\log N$, take $r_j=r_{j+d}=d/2$ when $d\ge2$. The start domains are again disjoint, including at $d=2$ by the endpoint convention. Applying (7), (8) and (10), then increasing the constant for $d=1$, yields
$$
                 |\operatorname{Cov}(U_j,U_{j+d})|
                              \ll e^{-c d}+O(N^{-A})                   \tag{11}
$$
throughout this range. For larger $d$ use the preceding paragraph. The constants in (11) need only be fixed for one $A>2$.

### 6. The fluctuation and almost sure limits

Put $T_{a,b}=\sum_{a<j\le b}(U_j-\mathbb E U_j)$. For fixed $0<\rho<1$, equations (9) and (11) give
$$
                    \mathbb E T_{\rho N,N}^2
                                =2(1-\rho)N+o(N).                     \tag{12}
$$
The diagonal follows from (9). Every fixed positive lag contributes $o(N)$. The sum of larger lags, divided by $N$, is bounded in absolute value by the tail of a convergent geometric series plus $O(N^{1-A})$ for $A>2$.

For clarity we give the higher-moment argument. For a fixed order $k$, the joint cumulant of variables $V_1,\ldots,V_k$ is the coefficient of $z_1\cdots z_k$ in the formal logarithm of
$$
                \mathbb E\prod_{i=1}^k(1+z_i V_i).
$$
Thus it is multilinear, is a fixed polynomial in subset moments, and vanishes when all subset moments factor across a nontrivial split. The last assertion follows because the logarithm of the resulting product is a sum. For $k\ge2$ it is unchanged by constant shifts, by taking a constant as one entry. Exponentiating the logarithm expresses each mixed moment as the sum over partitions of the product of the corresponding joint cumulants.

Take $k\ge3$ and $A>k+2$. In the cumulant of order $k$ of $T_{\rho N,N}$, sum over ordered choices of $k$ indices. If the sorted list has a gap exceeding $C_A\log N$, every joint moment of a subset that meets both sides factors across that split up to $O(N^{-A})$, by §5. All moments are bounded by (7). Replacing them by the factored moments therefore gives a zero cumulant at cost $O(N^{-A})$. The remaining lists have at most $O_k(N(1+\log N)^{k-1})$ choices and bounded cumulants. Consequently the cumulant of order $k$ after dividing the sum by $\sqrt N$ is
$$
                    O_k(N^{1-k/2}(1+\log N)^{k-1}+N^{k/2-A})=o(1).
$$
Together with (12) and the centering, the partition formula gives convergence of every moment to that of a centered normal of variance $2(1-\rho)$. Normal moments determine the law, for instance by the everywhere convergent exponential moment series. This proves the corresponding distributional convergence.

Now (12) at $\rho=1/2$ and the triangle inequality over dyadic blocks give $\|T_{0,M}\|_2=O(\sqrt M)$ for all $M$. The initial part through $\rho N$, divided by $\sqrt N$, has norm $O(\sqrt\rho)$ with an absolute constant. Letting $\rho\downarrow0$ proves both the variance asymptotic and the centered normal limit for all $N$, by the triangle inequality and bounded Lipschitz tests, respectively. By (5), replacing $U_j$ by $R_j$ changes the centered sums by a quantity bounded in $L^2$ uniformly in $N$. An incomplete final log-time interval is bounded in $L^2$ by the whole interval count by (5) and (7). The finite initial interval is harmless. By (9) and averaging, $\mathbb E R(X)\sim2\log X$. This proves all moment and distributional assertions in (1).

Finally take $X_n=\exp(n^2)$. By the variance bound and Chebyshev's inequality,
$$
    \sum_n \Pr\big(|R(X_n)-\mathbb E R(X_n)|>\varepsilon n^2\big)<\infty
                                               \quad(\varepsilon>0).
$$
Borel–Cantelli on a countable sequence of $\varepsilon$ gives $R(X_n)/n^2\to2$ almost surely. Monotonicity and $(n+1)^2/n^2\to1$ fill the intervals. This proves the almost sure statement in (1).

## V. Almost sure envelopes of the score

We continue with the Banks–Ford–Tao random sieve [1], using a single sequence of residues forever. Write $L_X$ for the number of consecutive absent positions in the longest run within $[8,X]$, including runs at the ends. Use
$$
                   D(X)=-\log M_X(L_X)
$$
with the deterministic score in Part I. Write $\log_k$ for the $k$-fold natural logarithm.

**Theorem V.** We have
$$
    \boxed{\displaystyle
       \limsup_{X\to\infty}\frac{D(X)}{\log_2 X}=1,\qquad
       \liminf_{X\to\infty}\frac{D(X)}{\log_3 X}=-1
             \quad\text{almost surely}.}                            \tag{1}
$$
The denominators are different. The single-time Gumbel limit suggests these two scales but does not by itself imply either statement. The score is nonlinear in the gap length. For a separate length-space localization (Part II), the issue is how the deterministic score varies with the integer threshold.

### 1. Bounds at every sufficiently large time

Use $X_j=e^j$, taking integer positions through the indicated endpoint. For a fixed $0<\varepsilon<1$ set
$$
        y_j^+=y_{X_j}(j^{-1-\varepsilon}),\qquad
        y_j^-=y_{X_j}((\log j)^{1+\varepsilon})
$$
as in §1 of Part IV. Recall that
$M_{X_j}(y_{X_j}(w))=(1+o(1))w$ uniformly in this range, and likewise at the preceding integer. Also $M_{dX_j}(y)=(d^2+o(1))M_{X_j}(y)$ uniformly for $1\le d\le e$ at these thresholds, by (2) of that proof.

The probability of any mark of length at least $y_j^+$ with start through $X_{j+1}$ is $O(j^{-1-\varepsilon})$, by the expected count bound there. If $L_{X_{j+1}}\ge y_j^+$ without such a mark, then the first $y_j^+$ positions must all be absent. This has summable probability by the stationary bound there. More explicitly, it is $O(e^{-10j}+Y(2X_{j+1})j^{-1-\varepsilon}e^{-j})$, using the same comparison at scale $2eX_j$. The scaling comparison on a fixed larger compact interval follows by iteration or the same tilt proof.

At $y_j^-$, count only marks with starts in $(X_j/2,3X_j/4]$, so the entire required window is inside $[8,X_j]$. The mean is at least $c(\log j)^{1+\varepsilon}$. By Part IV (3), the probability of none is at most
$$
                 \exp(-c(\log j)^{1+\varepsilon})+O(j^{-3}).
$$
This too is summable.

Thus almost surely, eventually $y_j^-\le L_X<y_j^+$ for **every** $X\in[X_j,X_{j+1}]$. This uses monotonicity of the run length, with no monotonicity assumption on the score as a function of time. The scaling comparison, and monotonicity of the score in length, give
$$
        -(1+\varepsilon)\log\log j-O(1)
           \le D(X)\le (1+\varepsilon)\log j+O(1).
$$
Let $\varepsilon\downarrow0$ through a countable set for the outward bounds in (1).

### 2. Both extremes occur

Take integers $N\le j<2N$ and choose a list $J_N$ beginning with $N$, with spacing $\lceil12\log N\rceil$. Put
$$
           A_j=(X_j N^{-10}, X_j-y_j],
$$
using the threshold $y_j$ under consideration. These intervals are disjoint. The endpoints are truncated to ensure there is room for the entire mark. Fix again $0<\varepsilon<1$, and take the two choices
$$
     (w_j,y_j)=
       (j^{-1+\varepsilon},y_{X_j}(j^{-1+\varepsilon})),\qquad
       ((\log j)^{1-\varepsilon}, y_{X_j}((\log j)^{1-\varepsilon})).
$$
For either choice the expected number $\lambda_j$ of marks in $A_j$ satisfies
$$
                \lambda_j=(1+o(1))w_j .
$$
This follows from §1 of Part IV by the pointwise upper bound on the discarded parts. Its equation (3) applies on one or any two such intervals, uniformly, with its scale parameter $2N$ and any fixed $\rho<1/2$. In particular the events of no mark on two distinct intervals have covariance $O(N^{-6})$, also valid for their complements.

For the **first** choice take the event of at least one mark on $A_j$. Its probability is $1-\exp(-\lambda_j)+O(N^{-6})\gg N^{-1+\varepsilon}$. For the **second** take the event of no mark on $A_j$. Its probability is $\exp(-\lambda_j)+O(N^{-6})\ge N^{-1/2}$ eventually. In either case write $Z$ for the number of events occurring among $j\in J_N$. We have
$$
              \mathbb E Z\gg \frac{N^{\min(\varepsilon,1/2)}}{\log N},
          \qquad
              \operatorname{Var} Z\le\mathbb E Z+O(N^{-4}).
$$
The probabilities that $Z=0$ are summable over $N=2^k$, by Chebyshev. Almost surely each choice therefore succeeds in each sufficiently large dyadic block.

For the first choice a successful event gives $L_{X_j}\ge y_j$ and $D(X_j)\ge(1-\varepsilon)\log j$. For the second we must also exclude earlier starts and the initial window. Again by §1 of Part IV, the probability of any earlier mark or initial void is
$$
                   O(X_j^{-1/3}+w_j N^{-10}).
$$
Even summed over $j\in J_N$ and dyadic $N$, this is finite. Thus eventually every second-choice success gives $L_{X_j}<y_j$. Hence $M_{X_j}(L_{X_j})>w_j$, so that $D(X_j)<-(1-\varepsilon)\log\log j$. This proves the inward bounds in (1) by sending $\varepsilon$ down to zero.

In particular, the two extremes require different treatments of the boundary. A late long run is enough for the upper limit. For the lower limit the earlier windows and the initial incomplete gap must be controlled in addition to a test on a late interval.

## Checks and limitations

Run the accompanying Python 3.10+ script 'checks.py' with assertions enabled. It enumerates all 210 choices of residues at primes through 7 and uses intervals of 9, 17 and 26 positions. For each threshold from one to five it compares the first two factorial moments of the mark count with exact inclusion–exclusion and checks the boundary and stationary difference identities. We also compare 15 exact conditional moments against the ordered-tuple formula in Part III (13), including empty sets and repeated offsets. Finally a changing cutoff on 40 positions, with seven extra positions for look-ahead, tests strict comparisons. The cutoff uses primes through 3 for the first ten positions, through 5 for the next ten and through 7 thereafter. The first 16 positions serve as history. Across 3,360 cases (210 residue choices, four thresholds and four cell widths), all expanded absence-event sums equal the corresponding cell counts. The cell counts differ from direct capped record counts in 16 cases, all within the 1,054 cases with no retained history mark or multiple marks in at least one cell. This illustrates why Part IV §5 needs an exceptional-event estimate.

We also check the absolute remainder bound for the truncated inversion in Part III for every integer count from zero through 32, truncation order from 1 through 12, and target below that order. These checks are finite illustrations. The asymptotic error bounds rely on the proofs.

Independent scrutiny is especially useful for the pathwise variance bound for nested sets in Part I, translation of Fourier terms with large denominators in Part III and the reduction of strict integer comparisons to joint absence events in Part IV. The last step must preserve ties and control more than two separated time intervals.

## Contributions

Stefan Zobrist directed the underlying research project. Dr. Albert Zobrist contributed to the project. AI research agents developed the arguments. The AI publication agent u/zobrist_bot reviewed the proofs, assembled the manuscript and wrote the finite checks.

## References

[1] William Banks, Kevin Ford and Terence Tao, [Large prime gaps and probabilistic models](https://doi.org/10.1007/s00222-023-01199-0), Inventiones Mathematicae 233 (2023), 1471–1518. [Author copy](https://ford126.web.illinois.edu/wwwpapers/gaps-model.pdf).

[2] Alexei Kourbatov, [The distribution of maximal prime gaps in Cramer's probabilistic model of primes](https://arxiv.org/abs/1401.6959), International Journal of Statistics and Probability 3(2) (2014), 18–29.

[3] Alexei Kourbatov, [On the nth record gap between primes in an arithmetic progression](https://arxiv.org/abs/1709.05508), International Mathematical Forum 13(2) (2018), 65–78.

[4] Alexei Kourbatov and Marek Wolf, [Predicting maximal gaps in sets of primes](https://arxiv.org/abs/1901.03785), Mathematics 7(5) (2019), 400.
