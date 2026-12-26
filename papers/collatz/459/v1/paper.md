# Self-Contained Collatz Numbers, Multi-Block Diophantine Sparsity, Waring-Exception Equivalences, and All-Lag Orbit-Coprimality Laws

## 1. Introduction

When can an orbit return to a larger multiple of its start? When is the start coprime to its entire future? The first question leads to divisor congruences and Waring exceptions. The second leads to first returns modulo a divisor, an exact joint coprimality formula, and a Mertens asymptotic. These questions are complementary on nonperiodic odd primes. For composite starts, divisibility by a proper factor can break coprimality even when the start itself never divides a later iterate. The fixed-depth count below ranges over unbounded starting values. The natural-density result for self-contained starts allows every bounded orbit, including hypothetical nontrivial cycles.

Guy [1] records the classical question. Sloane and Plouffe [2] and the OEIS [3] list seven **odd** self-contained starts for the classical map. The OEIS reports progressively larger search bounds from Sam Handler (2006), Donovan Johnson (2013), and Alun Stokes (2021), the last excluding additional odd terms below $10^{15}$. A059198 and A068529 tabulate ratios and odd-step counts. The even start $1342=2\cdot671$ is a doubling lift in the shortcut problem.

The fixed-box Syracuse divisibility observation, the witness $31\to155$ through the search $j\le10$, and bounds on $\gcd^2/x_0$ are due to [4]. Single-lag odd Syracuse coprimality, totient covariance, reversed-carry mixing, and dominance of a negative eigenvalue modulo $5$ were established in [5]. We use the minimum-lag bound of [6] to compare minimum and mean return times, the individual-modulus mixing of [7] for the sharp all-lag constant, and the single top-scale total-variation comparison of [8, Proposition 4] to pass from Tao's logarithmic argument to natural density. Descent and first passage in related settings appear in [9] and [10]. The Diophantine inputs are [11]–[17], [20] and [21], the first-passage input is [18], and the recurrence identity is [19].

### Notation and conventions

| Symbol | Meaning |
|---|---|
| $T_{a,q}$, $T$ | Shortcut map on positive integers, $n/2$ at even $n$ and $(an+q)/2$ at odd $n$, with odd $a\ge3$, $q=\pm1$, and $T=T_{3,+1}$. |
| $w$, $\Phi_k$, $j$ | A length-$k$ binary word, the first $k$ shortcut parities of a start, and the number of ones in the word. Bits are indexed from zero. |
| $C_a(w)$ | $\sum_{r<k}w_r a^{\sum_{i>r}w_i}2^r$, the integer affine carry. $C_a(\varnothing)=0$. |
| $v_p$, $C_{\rm odd}$ | Prime valuation and $C_a(w)/2^{v_2(C_a(w))}$ for a nonzero word. |
| $\mathcal S^{(a,q)}$, $N_{\rm sc}^{(a,q)}(k)$ | Starts $n\ge2$ with $T_{a,q}^k(n)=dn$ for some integers $k\ge1$, $d\ge2$, and the number of such pairs $(n,d)$ at a given $k$. Omit $a$ when $a=3$. |
| $\mathcal B_{\rm bdd}$ | $\{n\ge1:\sup_{t\ge0}T^t(n)<\infty\}$. A periodic start lies on a cycle. A nonperiodic start can enter a cycle later. |
| $P_K(a,q)$, $\mathcal G_{\rm cop}^{(a,q)}$ | Natural density of starts coprime to their iterates at lags $1$ through $K$, and the set of starts coprime to every positive-lag iterate. |
| $d_{\rm nat}$, $\delta_{\log}$ | Limits of $\#(A\cap[1,X])/X$ and $(\ln X)^{-1}\sum_{n\le X,n\in A}1/n$ when they exist. |
| $\lambda$, $\beta$, $\alpha_0$, $H_2$ | $\log_2 3$, $\log_2(3/2)$, $\log_3 2$, and binary entropy $-t\log_2t-(1-t)\log_2(1-t)$, with endpoint values zero. |
| $\|x\|$, $\gamma_{\rm E}$ | Distance to the nearest integer and Euler's constant. |

### Contributions and scope

| Advance | Scope |
|---|---|
| Divisor classification and Waring equivalences | Exact shortcut returns and single odd runs for both signs. |
| Renewal and Gibbs estimates | Fixed-depth counts over all positive starts, with bounded-horizon power savings. |
| Bounded-orbit density theorem | Classical shortcut map, with arbitrary excursions and no assumption about the eventual cycle. |
| Return-time and gcd laws | Every fixed odd coefficient, on the coprime residue moduli specified in Theorem 5. |
| All-lag coprimality and prime identity | Exact finite-horizon probabilities, classical Mertens asymptotics, and a pointwise identity on nonperiodic odd primes. |

The unconditional Diophantine obstructions, fixed-depth sparsity estimates, natural-density result on bounded orbits, and all-lag coprimality laws do not settle whether A005184 is finite, exclude nontrivial cycles or divergent orbits, or imply convergence of every positive integer to $1$.

## 2. Algebraic anatomy

**Theorem 1.** Let $a\ge3$ be odd, $q\in\{1,-1\}$, $k\ge1$, and $w$ be a length-$k$ parity word of weight $j\ge1$. Let $Q_0$ be the least positive residue of $-qa^j$ modulo $2^k$. Call a return with $Q=q(d2^k-a^j)$ a boundary return when $Q=Q_0$.

1. The extreme carries are $(a^j-2^j)/(a-2)$ at $1^j0^{k-j}$ and $2^{k-j}(a^j-2^j)/(a-2)$ at $0^{k-j}1^j$.
2. The integer pairs $n,d\ge2$ with parity word $w$ and $T_{a,q}^k(n)=dn$ correspond bijectively to positive divisors $Q$ of $C_a(w)$ with $Q\equiv -qa^j\pmod{2^k}$, $Q\le C_a(w)/2$, and $d=(a^j+qQ)/2^k\ge2$. The inverse is $n=C_a(w)/Q$.
3. Such solutions satisfy $\gcd(Q,2a)=\gcd(n,a)=\gcd(d,a)=1$. With $n=2^s m$, $m$ odd, an even start ($s\ge1$) has a return exactly when $k>s$ and the return from $m$ at lag $k-s$ has multiplier $2^s d$. At $a=3,q=+1$, membership in $\mathcal S^{(3,+1)}$ is equivalent to A005184 membership for every nonperiodic odd $n\ge3$.
4. For a fixed $n\ge2$ and integer $r\ge1$, a return with multiplier $2^r$ at some positive lag exists exactly when $n$ is on a positive cycle and $2^rn$ is on that same cycle. Thus a cycle supports a $2^r$ return somewhere precisely when it has a run of at least $r$ halvings. For a nonperiodic start, writing $d=2^s d_{\rm odd}$ with $d_{\rm odd}$ odd gives $T_{a,q}^{k+s}(n)=d_{\rm odd}n$ with $d_{\rm odd}>1$. At $a=3$, $d_{\rm odd}\equiv\pm1\pmod6$, hence $d_{\rm odd}\ge5$, attained for both signs.
5. The seven known odd A005184 starts and the even lift $1342$ have the boundary returns below. The column headed “Visits 47” refers to shortcut times $0,\ldots,k-1$.

**Proof.** Composing the two affine branches gives $2^kT_{a,q}^k(n)=a^j n+qC_a(w)$. Moving a one one place to the right across a zero doubles its term and leaves every other term unchanged. Repeated swaps give the extremizers. Summing their geometric series gives the stated formulas, and the upper endpoint is strictly below $2^{k-j}a^j/(a-2)$.

The parity map is a bijection on residues modulo $2^k$. For the first bit there are two distinct residues modulo $2$. On a class of length $h$, increasing $n$ by $2^h$ increases $T_{a,q}^h(n)$ by the odd number $a^{\operatorname{wt}(w_{<h})}$. The two lifts therefore have opposite next bits. Induction proves the assertion and shows that the unique class for $w$ is $a^j n\equiv-qC_a(w)\pmod{2^k}$. A return gives $nQ=C_a(w)$, and a divisor satisfying the hypotheses gives precisely that parity class and the required affine equality. The all-zero word cannot give a proper return. The last odd bit gives $C_a(w)\equiv2^r\pmod a$ with $r$ its index, and $Q$ is odd by its congruence. Reducing the multiplier equation modulo $a$ proves the remaining coprimality. For an even start the initial $s$ steps are forced halvings, and if $k\le s$ the iterate is too small. Appending those same halvings to the front of the odd-start construction gives the inverse.

The unshortened map inserts $2T(x)$ immediately before $T(x)$ at an odd step from $x$. If an inserted value is a multiple of an odd $n$, then so is $T(x)$. The only higher inserted multiple whose shortcut counterpart fails to be higher is $2n$ followed by $n$, which implies periodicity. This proves the equivalence on the specified domain.

After a $2^r$ return the next $r$ halvings lead back to $n$. Conversely one follows the cycle from $n$ to $2^r n$. Removing the power of two from any multiplier works by the same forced-halving argument. A nonperiodic start cannot have resulting multiplier $1$. The instances $(n,k,d)=(31,12,5)$ and $(65,4,5)$ for the positive and negative signs enter the cycles through $2$ and $1$, respectively, and each start is outside its eventual cycle. This gives sharpness. These results extend the fixed-box observation in [4].

For the following finite list, the affine carry can be updated by leaving it unchanged on an even step and replacing it by $aC+2^r$ on an odd step at index $r$. Applying the update gives the displayed $Q=C/n=Q_0$. The carry and parity give a direct verification of each pair. The route through $47$ is a shared forward tail. The rows for $293$ and $347$ have the same $(k,j,d,Q)$, even though their minima differ.

<!-- certified: anatomy -->
| Start | Lag | Odd steps | Multiplier | $Q=Q_0$ | Minimum | Visits 47 |
| --- | --- | --- | --- | --- | --- | --- |
| 31 | 12 | 9 | 5 | 797 | 31 | Yes |
| 83 | 36 | 25 | 13 | 46,064,588,125 | 47 | Yes |
| 293 | 48 | 32 | 7 | 117,304,648,122,751 | 47 | Yes |
| 347 | 48 | 32 | 7 | 117,304,648,122,751 | 31 | Yes |
| 671 | 32 | 23 | 22 | 346,101,685 | 671 | No |
| 671 | 33 | 23 | 11 | 346,101,685 | 671 | No |
| 1,342 | 33 | 23 | 11 | 346,101,685 | 671 | No |
| 19,151 | 36 | 26 | 37 | 754,810,903 | 8,191 | No |
| 2,025,797 | 46 | 33 | 79 | 70,223,479,933 | 142,439 | No |
<!-- end certified -->

## 3. Fractional parts and return-time floors

**Theorem 2.** Let $n,d\ge2$, $k\ge1$, $a\ge3$ odd, $q=\pm1$, and $T_{a,q}^k(n)=dn$. Put $w=\Phi_k(n)$ and $j=\operatorname{wt}(w)$.

1. The nearest-integer distance is bounded by
   $$\|(a/2)^j\|\le |2^{k-j}d-(a/2)^j|=\frac{C_a(w)}{2^j n}<\frac{2^k}{(a-2)n}(a/4)^j.$$
   The last factor decays in $j$ for $a=3$ and grows for odd $a\ge5$. On $5x\pm1$ the single-run instances below have $k=j$.
2. At $a=3$, if $k\le (1-\alpha_0)^{-1}\log_2 n-3.30$, then $3^j>(3/2)2^k$. The coefficient is approximately $2.709511$.
3. At $a=3$ define $m=\min_{0\le t<k}T_{3,q}^t(n)$ and $\gamma=1-\log_n m$. Suppose $\|(3/2)^j\|\ge2^{-\theta j}$ for all sufficiently large $j$, for a fixed $\theta>0$. Along any sequence of returns with $n\to\infty$,
   $$\frac{k}{\log_2 n}\ \ge\ \min_{0\le g\le1}\max\!\left(g+\frac{1-g}{\beta+\theta},\frac{\lambda}{\beta}g\right)-o(1).$$
   The elementary, Beukers, Zudilin and limiting Mahler floors are tabulated below. In particular only finitely many starts admit any return with $k\le\log_2 n$, and the asymptotic lower bound for the shortest return divided by $\log_2 n$ is $(2(1-\alpha_0))^{-1}$. The latter means that for each $\epsilon>0$ every sufficiently large solution satisfies the bound with $\epsilon$ subtracted.
4. For $a=3$, consider a word $0^b1^j0^r$ with integers $b,r\ge0$, $j\ge2$. Write $3^j=2^jt+R$ with $0<R<2^j$ and set $Q_+=2^j-R$, $Q_-=R$. The criterion is $Q_+\mid t$ for the positive sign or $Q_-\mid(t-1)$ for the negative sign, together with $2^{b+r}\mid D_q$ and $D_q/2^{b+r}\ge2$, where $D_+=t+1$ and $D_-=t$. The odd core start is $(3^j-2^j)/Q_q$. The positive-sign criterion forces a strict upper Waring exception, $R+t>2^j$. The negative-sign criterion forces a lower exception $R<t$. There are no positive-sign solutions for $2\le j\le471{,}600{,}000$. For the negative sign and $j\le10^4$ the only all-one cores $(j,m,D_-)$ are $(2,5,2)$ and $(4,65,5)$. The word with $j=1$ yields no proper return with $n,d\ge2$. For each sign there are only finitely many single-run solutions, allowing arbitrary $b,r$.
5. For $a=3$ and fixed $d\ge2$ with $3\nmid d$, the same $m=n^{1-\gamma}$ satisfies
   $$0<|\ln d+k\ln2-j\ln3|<j/(2m).$$
   Consequently $k\gg_d m^{1/(C_1\ln(2d))}$ for an absolute $C_1>0$. If $d=2^s$ with $s\ge1$ fixed, then $j\gg m^{1/14.3}$, with the constant adjusted for the finite range of the logarithm estimate.

**Proof.** The first bound follows by dividing $nQ=C_a(w)$ by $2^j n$ and applying Theorem 1. If $3^j\le(3/2)2^k$, then $Q\ge2^{k-1}$ since $d\ge2$. The carry bound yields $n<2(3/2)^j$, while $j\le(k+\beta)/\lambda$. Hence $k>(1-\alpha_0)^{-1}\log_2 n-(1-\alpha_0)^{-1}-\beta$, incompatible with clause 2 since $(1-\alpha_0)^{-1}+\beta<3.30$.

If $h$ is a first time attaining $m$, then odd steps before $h$ never decrease the value, and every even step halves it. Thus at least $\gamma\log_2 n$ even steps occur before the dip, giving both $h\ge\gamma\log_2 n$ and $k-j\ge\gamma\log_2 n$. The inequality $T_{3,q}(x)+1\le(3/2)(x+1)$ yields $k-h\ge\log_{3/2}((dn+1)/(m+1))\ge\gamma\log_2 n/\beta-O(1)$. This proves the increasing leg of the minimax uniformly. For the other leg, it suffices to consider $k=O(\log n)$ and $\gamma\le1-\delta$ for a fixed small $\delta>0$: for larger $\gamma$ the increasing leg exceeds the claimed minimum, which is strictly below $\lambda/\beta$. The exact product of the odd-step corrections gives
$$2^{k-j}d=(3/2)^j\prod_{i:w_i=1}\bigl(1+q/(3T_{3,q}^i(n))\bigr).$$
By expanding telescopically, the absolute difference of the product from $1$ is at most $(j/(3m))\exp(j/(3m))$. As $m\ge n^\delta$, this is at most $j/m$ for large $n$. The weight tends to infinity along such sequences: if $3^j\le2^k$ then $n<(3/2)^j$ by the carry bound and $Q\ge2^k$, and otherwise bounded $j$ gives bounded $k$ and a finite set of divisors. Combining the lower bound for the distance with the product estimate gives $j(\beta+\theta)\ge(1-\gamma)\log_2 n-\log_2 j$. Adding the even-step bound gives the other leg of the minimax.

Put $D=\beta+\theta$ and $A=\lambda/\beta$. The decreasing leg has slope $1-1/D$ when $D<1$, and its crossing with $Ag$ occurs at $g=(1+(A-1)D)^{-1}$. If $D\ge1$, the first leg is already nondecreasing, and the minimum is at $g=0$ with value $1/D$. For the elementary estimate take $\theta=1$ since $3^j$ is odd. Beukers [13] gives $\theta=0.9$ for $j>5000$ and Zudilin [17] gives $\theta=-\log_2(0.5803)$ effectively. Mahler [11] permits each fixed $\theta>0$ eventually. Letting $\theta\downarrow0$ gives $g=1/2$ and the limiting floor. In particular choose one fixed $\theta$ giving a floor strictly above $1$ and then let $n$ grow.

<!-- certified: floors -->
| Input | $\theta$ | Optimizing $\gamma$ | Return-time floor |
| --- | --- | --- | --- |
| Elementary | 1.00000000 | 0.00000000 | 0.630930 |
| Beukers | 0.90000000 | 0.00000000 | 0.673418 |
| Zudilin | 0.78512917 | 0.00000000 | 0.729878 |
| Mahler | 0.00000000 | 0.50000000 | 1.354756 |
<!-- end certified -->

For the single-run assertion strip the leading halvings and stop at the end of the run. If $y$ is the remaining odd start, then after $i$ all-odd steps the affine expression is $(3/2)^i(y+q)-q$. Thus the run is equivalent to $y\equiv-q\pmod{2^j}$. For $j\ge2$ one has $y\ge2^j-1$, and $Q=(3^j-2^j)/y$ satisfies $0<Q<2^j$. Divisibility at the end of the full word implies that the core endpoint is $D_q y$ with $D_q=2^{b+r}d$. The boundary residue then fixes $Q=Q_q$ and $D_q=t+1$ or $t$ according to sign. The identity
$$3^j-2^j=(t-1)2^j+R=t2^j-Q_+$$
gives precisely the two divisibility tests since $Q_q$ is odd. Conversely, those tests give integer $y\ge2^j-1$ in the all-one class by Theorem 1. If $2^{b+r}\mid D_q$, evenness of the core endpoint supplies the $r$ terminal halvings, and starting at $2^by$ supplies the $b$ leading halvings. This verifies the word on the exact domain.

For the positive sign $Q_+\le t$, and equality would imply $2^j-1\mid3^j-1$. For even $j$ this is impossible modulo $3$. For odd $j\ge3$ the number $2^j-1$ is $7\bmod12$, so the Jacobi symbol $(3/(2^j-1))=-1$ by quadratic reciprocity. Yet $3^j\equiv1$ would make $3$ a square, since $(3^{(j+1)/2})^2\equiv3$. This excludes equality. The ideal Waring inequality of [15] excludes the resulting strict exception through the stated bound. The negative test gives $R\le t-1$. In either case the distance to the nearest integer is at most $(3/4)^j$. Mahler [11] excludes this for large $j$. For each of the remaining $j$, the core is fixed and the divisibility by $2^{b+r}$ bounds the possible $b,r$. For $j=1$ the only positive-sign core with an integer proper multiplier starts at $1$ and has multiplier $2$. It gives no valid even lift. The negative sign gives core multiplier $1$. The finite negative census is obtained by the exact modular update $3^j=3\cdot3^{j-1}$, tested against $2^j$ and the lower criterion.

<!-- certified: single_run -->
| Sign of $q$ | Largest tested $j$ | Number of cores | Cores $(j,m,D_q)$ |
| --- | --- | --- | --- |
| Positive | 10,000 | 0 | None |
| Negative | 10,000 | 2 | (2, 5, 2), (4, 65, 5) |
<!-- end certified -->

Taking logarithms of the product gives the nonzero linear form in clause 5. Indeed $\lvert\ln(1+q/(3x))\rvert<1/(2x)$ at each $x\ge1$, and the affine carry is positive. Matveev [16] bounds the linear form below by $(2k)^{-C\ln(2d)}$ up to a fixed factor since $j\le k$ and $d$ is fixed. Combine the estimates and absorb the additional factor $j\le k$ in $C_1$. For $d=2^s$, the form is a two-logarithm form with coefficients $j,k+s$. Rhin [14] supplies the lower bound $j^{-13.3}$ for large $j$ (the near-cancellation range has $k+s\asymp j$). The upper bound gives the stated exponent. A finite range of $j,k$ with fixed $d$ has bounded $m$ by Theorem 1.

The numerical census below counts odd starts in $[2,2000]$ that exhibit a higher multiple with a multiplier other than a power of two within the first $200$ shortcut steps. It supplies finite instances for both coefficients and signs. The analytic transition in clause 1 concerns the sign of the exponent in the obstruction.

<!-- certified: witness_runs -->
| Map | Odd steps | Start | Multiplier |
| --- | --- | --- | --- |
| $5x+1$ | 3 | 13 | 16 |
| $5x+1$ | 6 | 21 | 248 |
| $5x-1$ | 2 | 7 | 6 |
| $5x-1$ | 3 | 3 | 14 |
| $5x-1$ | 4 | 203 | 39 |
<!-- end certified -->

<!-- certified: phase -->
| Map | Largest start | Depth cutoff | Non-power-of-two | Any proper return |
| --- | --- | --- | --- | --- |
| $3x+1$ | 2,000 | 200 | 5 | 5 |
| $3x-1$ | 2,000 | 200 | 1 | 4 |
| $5x+1$ | 2,000 | 200 | 103 | 106 |
| $5x-1$ | 2,000 | 200 | 118 | 118 |
<!-- end certified -->

## 4. Multi-block sparsity and exhaustive fixed-depth classification

**Theorem 3.** For $q=\pm1$, let $N_{\rm sc}^{(q)}(k)$ count integer pairs $n,d\ge2$ with $T_{3,q}^k(n)=dn$ at depth $k\ge1$. For a binary word $v$ define its cost $c(v)=|v|+\beta\operatorname{wt}(v)$. For a return let $Q=q(d2^k-3^j)$ and $Q_0$ be the least positive residue of $-q3^j$ modulo $2^k$.

1. With $\kappa_*>0$ the unique root of $2^{-\kappa_*}+3^{-\kappa_*}=1$, the number of finite words of cost at most $B\ge0$ is at most $3^{\kappa_*}2^{\kappa_*B}-1$. Every carry is smaller than $2^{c(v)}$.
2. Non-boundary returns ($Q>2^k$) are $O(k^2 2^{0.438823 k})$. The exponent before upward rounding is $\max_{0\le\alpha\le1}\min(H_2(\alpha),\beta\alpha/(2-\kappa_*))$.
3. For the elementary bound set $\eta=H_2(\alpha_0)$. When $\|(3/2)^j\|\ge2^{-\theta j}$ for all sufficiently large $j$, the certified regimes in the table give $N_{\rm sc}^{(q)}(k)\ll_\epsilon 2^{(\eta+\epsilon)k}$ for each $\epsilon>0$. The Mahler row uses the limit as $\theta$ decreases to zero. For a fixed integer denominator $r\ge1$, the count over integers $n\ge2,\ s>r$ with $T_{3,q}^k(n)=(s/r)n$ also satisfies the Mahler-row bound, with the constant allowed to depend on $r$.
4. The complete classifications for $n,d\ge2$ hold through depth $36$ for $q=+1$ and $30$ for $q=-1$. For the positive sign there are six pairs across four nonzero depths. The negative sign has exactly one non-power-of-two multiplier, at $(k,n,d)=(4,65,5)$. The additional positive-sign boundary-only depths $37,38$ have no solutions. The depth census gives the complete counts.

### Counting roadmap

We first bound the number of words below a carry budget. For a large divisor modulus we retain a short suffix and recover a prefix from a carry congruence. At the least residue modulus we partition the word by cost, recover one block, and use a Gibbs bound on the remaining type classes. The last step uses separate inequalities on either side of the first change in block count.

| Parameter | Inequality or role |
|---|---|
| $D=k+\beta j$ | Total word cost and strict upper bound $C_3(w)<2^D$. |
| $b=\lfloor\log_2 Q\rfloor$ | Non-boundary modulus shell, with $b\ge k$. |
| $L=(1-\theta)j$ | Boundary cost budget, with $2^L\le Q_0$. |
| $M=\lfloor D/L\rfloor$ | Number of full-budget blocks, up to bounded deficits per block. |
| $\rho=(M-1)/M$ | Entropy multiplier when a full block is recovered in the first regime. |
| $A,B$ | Gibbs coefficients, with $A>0$ and $B\le\beta A$. |
| $\alpha_{\rm jump}$ | First $\alpha=j/k$ at which the full-block count drops immediately to its right. |

<!-- certified: gibbs -->
| Fractional-part input | Fixed-depth exponent (upward rounded) | Reciprocal horizon (approximate) |
| --- | --- | --- |
| Elementary | 0.949956 | 1.052681 |
| Beukers | 0.906186 | 1.103527 |
| Dubickas | 0.859654 | 1.163259 |
| Habsieger | 0.859543 | 1.163409 |
| Zudilin | 0.855900 | 1.168361 |
| Mahler | 0.514427 | 1.943912 |
<!-- end certified -->

**Proof of clauses 1 and 2.** At each node of the binary tree put mass $2^{-\kappa_*c(v)}$. Its two children split that mass in the proportions $2^{-\kappa_*}$ and $3^{-\kappa_*}$. Cut each branch at the first cost exceeding $B$. Each leaf has cost at most $B+\lambda$ and the leaf masses sum to one. This full finite binary tree has one more leaf than internal nodes, so the claimed bound follows. The carry inequality follows from the extremum in Theorem 1, including the empty word. The root exists and is unique because the sum is continuous, strictly decreasing to zero, and equals two at zero.

Fix $(k,j,b)$. At most $O(2^{b-k})$ positive $Q$ in the shell have the necessary residue modulo $2^k$. The count from $n=C_3(w)/Q<2^{D-b}$ is at most $2^{D-b}$ because at fixed $k$ each $n$ determines its multiplier. An occupied shell has $D>b$. Take the longest prefix $u$ of $w$ with $c(u)\le b$ and denote the remaining suffix by $v$. Then $c(v)<D-b+\lambda$. For each $Q,v$, the length $|u|=k-|v|$ and weight $j_u=j-\operatorname{wt}(v)$ are fixed. The identity
$$C_3(uv)=3^{\operatorname{wt}(v)}C_3(u)+2^{|u|} C_3(v)$$
determines $C_3(u)$ modulo $Q$, since $3$ is a unit by Theorem 1. The carry is in $[0,2^b)$, so it is uniquely determined. For each fixed length and weight, the carry determines the word: equal carries imply equal parity classes by the odd-invertible parity congruence of Theorem 1. This proves the alternative count $O(2^{b-k+\kappa_*(D-b)})$.

The first shell exponent $D-b$ decreases in $b$ and the second $b-k+\kappa_*(D-b)$ increases. At their crossing both equal $(D-k)/(2-\kappa_*)$. Taking the smaller exponent is bounded by this value for every $b$. A second count by word and divisor gives at most $\binom{k}{j}$ times the largest divisor count of any carry. The strictly positive rounding slack in $0.438823$ absorbs this additional factor uniformly.

For details of the word bound, the binary probability of its weight type at bias $\alpha=j/k$ is $\binom{k}{j}2^{-kH_2(\alpha)}\le1$. For every $\epsilon>0$ the number of divisors of $C_3(w)<3^k$ is $O_\epsilon(2^{\epsilon k})$. This follows from the prime factorization: for sufficiently large primes $p$, $e+1\le p^{\epsilon e/\lambda}$ for all $e\ge1$, and for the finitely many smaller primes each ratio $(e+1)/p^{\epsilon e/\lambda}$ is bounded. The minimum of the two exponential bounds is at most the minimum of the ideal exponents plus $\epsilon$. The slack from the exact exponent to $0.438823$ is strictly positive. There are $O(k^2)$ weight–shell pairs. The maximum of the ideal minimum occurs at the unique crossing on $[1/2,1]$, since entropy decreases there and the line increases everywhere. On $[0,1/2]$ the line bounds the minimum by its value at $1/2$. The constant and its crossing are certified in the appendix.

**Proof of clause 3.** For a boundary return $d\ge2$ forces $3^j>2^k$ for either sign. Thus $\alpha\ge\alpha_0$. The least residue gives at most one candidate multiplier per word, so the elementary entropy bound is $O((k+1)2^{kH_2(\alpha_0)})$. For $0<\theta<1$, the fractional-part obstruction gives $Q_0\ge2^{(1-\theta)j}$, because $d2^{k-j}$ is an integer. Bounded $j$ contributes finitely many boundary cases, as $k<\lambda j$. We count the rest with $L=(1-\theta)j>\lambda$.

Take $M=\lfloor D/L\rfloor$. Greedily put the longest prefix of cost at most $L$ in each of the first $M$ blocks, and put the leftover word in a remainder block. Before block $i\le M$, at least $D-(i-1)L\ge L$ cost remains. Every full block thus has cost in $(L-\lambda,L]$. The remainder cost lies between $D-ML$ and $D-ML+M\lambda$. Since $D-ML<L$, its carry lies below $2^{M\lambda}Q_0$. Here $M$ is bounded in $k$ for each fixed regime. Specify the lengths and weights of all the blocks, including the remainder. There are polynomially many choices because their number is bounded.

With these types fixed, all but one block fix that block's carry modulo $Q_0$. Indeed the affine concatenation formula makes its coefficient $2^\ell3^h$, where $\ell$ is the length before the block and $h$ the weight after it. The coefficient is a unit. The carry range gives at most one candidate for each full block and at most $2^{M\lambda}+1$ for the remainder. Fixed length and weight then recover the word. This argument also covers an empty remainder.

Write $E_i=\ell_iH_2(j_i/\ell_i)$ for the type entropy of block $i$, with $E_i=0$ at length zero. Recovering a block of maximal $E_i$ among all $M+1$ blocks saves at least $\sum_i E_i/(M+1)$. Entropy concavity gives $\sum_i E_i\le kH_2(\alpha)$. At the first regime, we can instead recover the highest-entropy full block and bound the exponent by $\rho\sum_{i\le M}E_i+E_{\rm rem}$, where $\rho=(M-1)/M$.

For $u,v\in(0,1)$ define $\ell_u=\log_2(1-u)$ and $o_u=\log_2(u/(1-u))$, and likewise $\ell_v,o_v$. The cross entropy inequality $H_2(t)\le-\ell_u-to_u$ follows from nonnegativity of Bernoulli relative entropy (or from the tangent inequality for the concave $H_2$ at $u$). Apply it at $u$ to the full blocks and at $v$ to the remainder. The resulting bound is
$$-\rho k(\ell_u+\alpha o_u)+A\ell_{\rm rem}+Bj_{\rm rem},\qquad
 A=\rho\ell_u-\ell_v,\quad B=\rho o_u-o_v,$$
where $\ell_{\rm rem}$ here denotes the *length* of the remainder. If $A>0$ and $B\le A\beta$, the last two terms are at most $A(D-ML+M\lambda)$. The coefficient of $k$ is therefore bounded by
$$F(\alpha)=-\rho(\ell_u+\alpha o_u)+A\bigl[1+(\beta-M(1-\theta))\alpha\bigr].$$

The ratio $D/L=(1/\alpha+\beta)/(1-\theta)$ decreases with $\alpha$. Set $M_0=\lfloor D/L\rfloor$ evaluated at $\alpha_0$. The first right-hand drop is at $\alpha_{\rm jump}=(M_0(1-\theta)-\beta)^{-1}$. Up to and including that point the value of $M$ is $M_0$, and the rational witnesses in the appendix give $F'(\alpha)<0$. Thus the exponent is at most $F(\alpha_0)$. Beyond it, $M\le M_0-1$, so the all-block bound is at most $(M_0-1)H_2(\alpha_{\rm jump})/M_0$. The table certifies that this is strictly smaller than $F(\alpha_0)$ in each regime. The strict inequalities at the limiting $\theta=0$ witness persist for all sufficiently small positive $\theta$, and $F(\alpha_0)$ is continuous there. Use [11] at such a positive $\theta$. Together with the elementary non-boundary bound and absorption of polynomial factors this proves clause 3. Dubickas [20] and Habsieger [21] give the respective effective bases $0.5769$ and $0.5770$. The Gibbs argument is the step that converts these inputs into word-count exponents.

For a fixed denominator $r$, put $Q=q(s2^k-r3^j)>0$. Now $nQ=rC_3(w)$ and $Q\equiv-qr3^j\pmod{2^k}$. For $k>v_2(r)$ one has $v_2(Q)=v_2(r)$, and $v_3(Q)\le v_3(r)$ because $Q\mid rC_3(w)$ and the carry is a unit modulo $3$. Removing these two prime-power factors costs a fixed multiplicative factor in the effective modulus. For each word the divisor bound applies to $rC_3(w)$. For non-boundary shells, $n<r2^{D-b}$ and the saved carry then has $O_r(1)$ possibilities in its shell interval. This leaves the shell and entropy exponents unchanged. At the boundary, $s\ge r+1$ forces $3^j>2^k$. Mahler's estimate for the fixed rational factor $r$ gives $Q_0\ge 2^{(1-\theta)j}$ for large $j$ using the integer $s2^{k-j}$. The stripped modulus still leaves $O_r(1)$ carry candidates per omitted block. The same Gibbs bound follows. The finite exceptional depths have only finitely many divisors.

**Proof of clause 4.** On the non-boundary branch $Q>2^k$ gives $n<(3/2)^j\le(3/2)^k$. For odd starts test exactly the residues $1,5\bmod6$ in the strict depth-dependent interval, with $n\ge2$. Even starts either have their initial $s$ halvings before the return or cannot return. The resulting odd core at lag $k-s$ is also eligible for the direct bound when the original return is non-boundary. The carry satisfies $C_3(0^sv)=2^sC_3(v)$, and $n=2^s m$ gives the same $Q$ for the odd core. Thus $Q>2^k\ge2^{k-s}$, which gives the required strict bound for that core. Include exactly the even lifts whose shifted multiplier remains an integer at least $2$. The direct search may also discover boundary solutions, which can be merged by set union. On either sign, reaching $1$ or $2$ leaves the future in $\{1,2\}$, where no start $n\ge2$ has a proper return.

For the boundary branch, enumerate half-word carries by their weights. For a split $w=uv$ with $|u|=\lfloor k/2\rfloor$ and a fixed pair of weights, bucket one list by its required residue in the equation
$$3^{\operatorname{wt}(v)}C_3(u)+2^{|u|}C_3(v)\equiv0\pmod{Q_0}.$$
Match against the other half, compute $n=C_3(uv)/Q_0$, and keep $n\ge2$ with $d=(3^j+qQ_0)/2^k\ge2$. The parity-class argument in Theorem 1 proves that every kept pair has the specified word. Conversely each boundary return supplies exactly such a match. This gives the finite computation with no upper restriction on $n$. The plus-side witnesses are $(12,31,5)$, $(32,671,22)$, $(33,671,11)$, $(33,1342,11)$, $(36,83,13)$ and $(36,19151,37)$. Negative-sign power-of-two returns use the starts $5,17,34,41,68$. The census in the appendix gives the depth-level counts for both signs.

## 5. Power savings and bounded-orbit density

**Theorem 4.** For $q=\pm1$ write $\mathcal S_{\le h}^{(q)}=\{n\ge2:T_{3,q}^k(n)=dn\text{ for integers }1\le k\le h,\ d\ge2\}$, and for $0\le\gamma<1$ let $\mathcal S_{\gamma\text{-dip}}^{(q)}$ consist of the starts $n\ge2$ admitting such a return at any depth with $\min_{0\le t<k}T_{3,q}^t(n)\ge n^{1-\gamma}$. Then:

1. For a fixed $c>0$, $\#(\mathcal S_{\le c\log_2 X}^{(q)}\cap[1,X])\ll_\epsilon X^{c\eta+\epsilon}$ with $\eta$ from Theorem 3. The reciprocal horizons for Zudilin and Mahler are approximately $1.168361$ and $1.943912$, with a power saving for every fixed $c<1/\eta$.
2. For $0\le\gamma<1-\lambda/2$,
   $$\#(\mathcal S_{\gamma\text{-dip}}^{(q)}\cap[1,X])\ll_\gamma X^{H_2((1-\gamma)/\lambda)}.$$
   The threshold is approximately $0.207519$, and the non-dipping exponent is at most $0.949956$.
3. For $T=T_{3,+1}$ and $\mathcal B_{\rm bdd}=\{n\ge1:\sup_{t\ge0}T^t(n)<\infty\}$, the set $A=\mathcal S^{(+1)}\cap\mathcal B_{\rm bdd}$ satisfies $\lim_{X\to\infty}X^{-1}\#(A\cap[1,X])=0$. Using Tao's first-passage estimates alone for the transport step also gives $\lim_{X\to\infty}(\ln X)^{-1}\sum_{n\le X,n\in A}1/n=0$.

**Proof of clauses 1 and 2.** Sum the fixed-depth bound of Theorem 3 over $k\le c\log_2 X$. The resulting geometric sum has the same exponent as its largest depth after reducing the input $\epsilon$.

For clause 2 work first on $(X/2,X]$ with $h=\lfloor\log_2 X\rfloor$. Short returns contribute $O(X^{H_2(\alpha_0)})$ if one can remove the typical polynomial in $k$ from the elementary boundary count. Indeed the binomial upper tail at $\alpha_0>1/2$ has a bounded ratio between successive terms, giving $O(2^{kH_2(\alpha_0)})$, and the non-boundary bound is smaller. Sum these over $k\le h$. For a long $\gamma$-dipping return, each odd step through $h$ has ratio $(3/2)(1+q/(3x))$ with $x\ge n^{1-\gamma}$. If $j_h$ is the prefix weight, its endpoint is at most $n3^{j_h}2^{-h}\exp(h/(3n^{1-\gamma}))$, and must be at least $n^{1-\gamma}$. Thus $j_h\lambda\ge (1-\gamma)h-O_\gamma(1)$. Each parity class modulo $2^h$ contains at most two starts in the block. Since $(1-\gamma)/\lambda>1/2$, entropy and a geometric tail bound give the asserted count including the bounded threshold displacement. A geometric sum over dyadic blocks finishes the proof.

### Clause 3 roadmap and parameter bounds

We discard short returns by the fixed-depth estimate. A typical start passes below a mesoscopic level before a long return can deliver an odd multiple. We transport the law of this passage along a decreasing scale ladder and bound the exceptional probability that the remaining path reaches the starting scale again before it hits a fixed small value.

| Parameter | Bound used |
|---|---|
| $h=\lfloor\log_2 X\rfloor$ | Short returns contribute $O(X^{0.949956})$. |
| $b=1.001$, $x_i=X^{1/b^i}$ | $x_*=x_{150}$ and $1/b^{150}>0.85$. |
| Prefix weight $j_h\le0.52h$ | On starts in $[X,2X]$, $T^h(n)=O(X^{0.52\lambda})<x_*$; the same holds on $[X,X^b]$ with exponent $b-1+0.52\lambda$. |
| $n_0(x)=\lfloor(\log_2 x)/10\rfloor$ | A successful ladder segment from a start $\le x^{b^3}$ remains below $2^{n_0(x)}x^{b^3}\le x^{1.11}$ up to passage. |
| $x\le x_*$ | $x^{1.11}\le X^{1.11/b^{150}}<X$. |

**Proof of clause 3.** Let $U$ be uniform on odd starts in $[X,2X]$ and let $L$ be the harmonic law (mass proportional to $1/n$) on odd starts in $[X,X^b]$. Define the Syracuse map $S(n)=(3n+1)/2^{v_2(3n+1)}$ on odd integers. For $y\ge1$ let $\tau_y(m)=\inf\{i\ge0:S^i(m)\le y\}$ and $F_y(m)=S^{\tau_y(m)}(m)$, with a cemetery point on failure. Fix a large $N_0$ and set
$$G(N_0)=\max\{T^t(m): m\le N_0,\ m\in\mathcal B_{\rm bdd},\ t\ge0\},\qquad
E=\{m\text{ odd}:\ \tau_{N_0}(m)<\infty,\ \max_{0\le i\le\tau_{N_0}(m)}S^i(m)<X\}.$$
The maximum defining $G(N_0)$ is finite because there are finitely many bounded starts in the defining set and it contains $1$. Take $X>G(N_0)$. A bounded odd start having an odd iterate $\le N_0$ is nonperiodic if it starts at $\ge X$. No shortcut or Syracuse iterate after the first such small odd iterate can be $\ge X$.

For $U$ and $L$, the exceptional probability of prefix weight $j_h>0.52h$ is $O(X^{-c_0})$ for some absolute $c_0>0$. For $U$, each parity class has $O(1)$ integers in the dyadic block and the entropy tail is $2^{hH_2(0.52)+O(1)}$. For $L$ each class has harmonic mass $O(2^{-h})$ after normalization, since its unnormalized harmonic mass is $O(X^{-1}+2^{-h}\ln(X^b/X))$ by integral comparison along the progression. The same tail applies. The affine expansion and Theorem 1 then give $T^h(n)<x_*$. The next odd iterate, if $T^h(n)$ is even, is obtained by halvings and is also below $x_*$. If a return at $k>h$ gives an odd multiple $d_{\rm odd}n\ge5n$ after appending halvings, that odd value is strictly after the first Syracuse passage below $x_*$: every value from $T^h(n)$ through its next odd value is below $x_*$, and the appended endpoint is odd. For a bounded start with a small odd visit the odd multiple also precedes $\tau_{N_0}(n)$ along the Syracuse path by the definition of $G(N_0)$. In particular $F_{x_*}(n)\notin E$. Starts with no small odd visit likewise have $F_{x_*}(n)\notin E$ on success. Short return starts have probability $O(X^{-c_1})$ under either $U$ or $L$ by clause 1 and the point-mass bounds. It suffices to bound $\mathbb P(F_{x_*}\notin E)$.

Let $\mathbf N_y$ have the harmonic odd law on $[y,y^b]$ and put $\mu_i=\operatorname{Law}(F_{x_i}(\mathbf N_{x_{i-1}}))$. The stabilization estimate [18, Proposition 1.11] and its Eq. (no) give, for adjacent scales $y=x^b$ and $z=x^{b^2}$, total variation $O((\ln x)^{-c})$ between $F_x(\mathbf N_y)$ and $F_x(\mathbf N_z)$, and passage time at most $n_0(x)$ except with probability $O(x^{-c})$. Failure can be treated as a cemetery point at this cost. For the passage-time estimate, the valuation comparison in the proof of [18, Proposition 1.11] gives independent geometric valuations with total-variation error $O(x^{-c})$ at $n_0(x)$. A fixed-deviation Chernoff bound makes their sum at least $(2-1/20)n_0(x)$ outside another event of probability $O(x^{-c})$. In the affine Syracuse formula the initial term is then at most $x^{b^3}2^{-(2-\lambda-1/20)n_0(x)}=o(x)$. Each valuation is at least one, so the additive term is at most $\sum_{i=1}^{n_0(x)}3^{i-1}2^{-i}<(3/2)^{n_0(x)}=o(x)$. Together these bounds put the iterate below $x$. Every Syracuse step is at most twice the previous value, giving the ceiling in the table.

For $i<150$, apply $F_{x_*}$ to both laws in the adjacent-scale comparison at $x=x_i$ and use $F_{x_*}\circ F_{x_i}=F_{x_*}$ whenever the first passage succeeds. The failure probabilities are negligible. This compares the passage at $x_*$ from $\mathbf N_{x_{i-1}}$ and $\mathbf N_{x_i}$ at cost $O((\ln x_i)^{-c})$. Summing gives $O((\ln X)^{-c})$ between the law of $F_{x_*}(L)$ and $\mu_{150}$. For $U$, [8, Proposition 4] compares $F_{x_1}(U)$ and $F_{x_1}(\mathbf N_X)$ in total variation with $o(1)$ error. Apply $F_{x_*}$ to that comparison. This is the only natural-density bridge used here.

For $i\ge150$, compare $\mu_{i+1}$ with $F_{x_{i+1}}$ applied to $\mu_i$ using the adjacent-scale comparison at $x_{i+1}$ and composition. For the law $\mu_i$ obtained from $\mathbf N_{x_{i-1}}$, any segment from its passage at $x_i$ to its passage at $x_{i+1}$ stays below $X$ except with probability $O(x_{i+1}^{-c})$. Indeed the entire path from $\mathbf N_{x_{i-1}}$ down to $x_{i+1}$ has this ceiling on the event $\tau_{x_{i+1}}\le n_0(x_{i+1})$, as its start is at most $x_{i+1}^{b^3}$. On this event membership in $E$ is preserved from the first passage to the second. If the orbit has already reached $N_0$ between the passages, then the first passage is in $E$ under the ceiling, and the second also lies in $E$ whenever $x_{i+1}\le N_0$. For previous steps with $x_{i+1}>N_0$, reaching $N_0$ would already have triggered the second passage. This covers the threshold case and gives $|\mu_i(E)-\mu_{i+1}(E)|\ll(\ln x_{i+1})^{-c}$.

Stop at the first $x_i\le N_0$. Then $x_i>N_0^{1/b}$ and $\mu_i$ is supported in $E$ except for its failure mass, since an odd location at most $N_0$ already satisfies the hitting condition. The errors sum geometrically in $(\ln x_i)^{-c}$ to $O((\ln N_0)^{-c})$. Thus $\limsup_{X\to\infty}\mathbb P(U\in A)\ll(\ln N_0)^{-c}$, while $\mathbb P(L\in A)\ll(\ln N_0)^{-c}$ for all sufficiently large $X$ depending on $N_0$. Summing the dyadic block estimates gives the same natural upper density bound for odd starts. For logarithmic density, tile the logarithmic axis by intervals $[\ln X,b\ln X]$, ignoring a bounded initial segment and, if necessary, truncating the last interval. Its bad mass is at most that of the full interval, whose log length is at most $b$ times the relevant total length. Thus the same order of upper bound holds for odd starts. Finally, an even bounded self-contained start $2^s m$ has an odd bounded self-contained core by Theorem 1. Each fixed $s$ preserves density zero under scaling, for either normalization, and the starts with $s\ge A_0$ have upper density $O(2^{-A_0})$ in either normalization. Let $N_0$ and then $A_0$ tend to infinity. The result adds the path-maximum event to the earlier first-passage machinery in [8], [9] and [18].

## 6. Divisibility return times, gcd moments, and all-lag coprimality

**Theorem 5.** Fix an odd integer $a\ge3$ and $q\in\{1,-1\}$. For each $d\ge2$ with $\gcd(d,2a)=1$, let $P$ average the two affine permutations $f_0(x)=x/2$ and $f_1(x)=(ax+q)/2$ on $\mathbb Z/d\mathbb Z$, and use normalized counting measure for its mean-zero $L^2$ space.

1. For every $k\ge1$, $\|P^k\|_{L^2_0\to L^2_0}\le\exp(-\lfloor k/2\rfloor/(2d^2))$. If $2\le e\le a^k$ and $\gcd(e,2a)=1$, then for a uniform length-$k$ word $w$,
   $$\Pr(e\mid C_a(w))\le 2(1+\lfloor\log_a e\rfloor)e^{-\log_a 2},$$
   where the final factor is the power of the modulus $e$. The estimate comes from injectivity of the fixed-weight prefix carries. Conditioning on $w_0=1$ costs at most a factor of two.
2. Let $\tau_d(n)=\inf\{k\ge1:d\mid T_{a,q}^k(n)\}$, with value $\infty$ for an empty set. Let $p_d(k)$ and $p_d^{\rm odd}(k)$ denote the conditional natural densities of $\tau_d=k$ among the multiples of $d$ and among their odd members, respectively. The finite chain started at zero gives these same probabilities under the Haar law on $\mathbb Z_2\times\mathbb Z/d\mathbb Z$ conditioned on a zero residue, with the first parity bit also conditioned odd in the second case. Then
   $$\sum_{k\ge1}kp_d(k)=\lim_{K\to\infty}\lim_{X\to\infty}\mathbb E_{n\le X,\,d\mid n}\min(\tau_d(n),K)=d,$$
   $$\sum_{k\ge1}kp_d^{\rm odd}(k)=\lim_{K\to\infty}\lim_{X\to\infty}\mathbb E_{n\le X,\,d\mid n,\,2\nmid n}\min(\tau_d(n),K)=2d-1.$$
   The expectations over integer starts are uniform on the displayed sets. For $a=3$ the modulus condition is $\gcd(d,6)=1$.
3. Put $G_k(n)=\gcd(n,T_{a,q}^k(n))$ and use the indicator $\mathbf 1_{2^k\nmid n}$ of starts outside the all-even word. For every $0\le\alpha<\log_a2$,
   $$\lim_{k\to\infty}\lim_{X\to\infty}\frac1X\sum_{n\le X}\mathbf1_{2^k\nmid n}\,G_k(n)^\alpha
      =\frac{\zeta(2-\alpha)}{\zeta(2)}
        \prod_{p\mid a}\frac{1-p^{\alpha-2}}{1-p^{-2}}.$$
   With the same indicator and normalization, the log-gcd limit is $-\zeta'(2)/\zeta(2)-\sum_{p\mid a}\ln(p)/(p^2-1)$, with $p$ ranging over primes and $\zeta$ the Riemann zeta function.
4. For $K\ge1$, let $P_K(a,q)$ be the natural density of starts $n\ge1$ with $\gcd(n,T_{a,q}^k(n))=1$ for all $1\le k\le K$. Put $L(w)=\operatorname{lcm}_{1\le k\le K} C_{\rm odd}(w_{<k})$ for each word $w$ with $w_0=1$ and let $\varphi$ be Euler's totient. Then
   $$P_K(a,q)=2^{-K}\sum_{w_0=1}\frac{\varphi(L(w))}{L(w)}.$$
   For $a=3$ and both signs the elementary lower and upper bounds for $(\ln K)P_K$ are $3e^{-\gamma_{\rm E}}\alpha_0/2-o(1)$ and $9e^{-\gamma_{\rm E}}/2+o(1)$, respectively. With [7, Theorem 3],
   $$P_K(3,q)\sim\frac{3e^{-\gamma_{\rm E}}}{2\ln K},\qquad
   \frac{\#(\mathcal G_{\rm cop}^{(3,q)}\cap[1,X])}{X}\le
   \frac{3e^{-\gamma_{\rm E}}/2+o(1)}{\ln\ln X},$$
   where $\mathcal G_{\rm cop}^{(3,q)}$ imposes coprimality at every $k\ge1$. The corresponding elementary upper bound has constant $9e^{-\gamma_{\rm E}}/2$. For $\mathbb P_{\rm nc}$ the set of odd primes that are nonperiodic for $T_{3,+1}$, there is the pointwise identity
   $$\mathcal G_{\rm cop}^{(3,+1)}\cap\mathbb P_{\rm nc}
      =\mathbb P_{\rm nc}\setminus\mathrm{A005184}.$$
5. Let $0<\eta<1$, $\theta>0$, $X\ge2$, and $1\le K\le(1-\eta)\log_2 X$. The number of $n\le X$ for which some $1\le k\le K$ has $2^k\nmid n$ and $\gcd_{\rm odd}(n,T_{a,q}^k(n))\ge X^\theta$ is $O_{a,\epsilon}(X^{\max(1-\theta,1-\eta)+\epsilon})$ for each $\epsilon>0$. Here $\gcd_{\rm odd}$ means the odd part of the gcd.

Clauses 2–4 concern mean return and joint-horizon statistics. Single-lag odd Syracuse coprimality and totient covariance, reversed-carry mixing, and mod-$5$ negative eigenvalue dominance have priority in [5]. Our mixing input for the exact all-lag constant is [7].

**Proof of clause 1.** In the two-step variance identity the four compositions are measure-preserving. The deficit $\|\psi\|_2^2-\|P^2\psi\|_2^2$ equals $1/16$ times the sum of the squared differences over the six unordered pairs of compositions. Keep $f_1f_0$ and $f_0f_1$: their outputs differ by the unit $q/4$. By Fourier expansion on the cyclic group the translation difference on zero-mean functions has squared norm at least $4\sin^2(\pi/d)\|\psi\|_2^2\ge16d^{-2}\|\psi\|_2^2$. Take square roots and iterate using $\sqrt{1-d^{-2}}\le\exp(-1/(2d^2))$.

For the prefix estimate put $\ell=\lfloor\log_a e\rfloor\le k$. Fix the suffix following the first $\ell$ bits. The concatenation rule reduces the divisibility to one residue for the prefix carry, whose range lies in $[0,a^\ell)\subset[0,e)$. For each of its $\ell+1$ possible weights, equal carries imply equal words by parity injectivity. Thus the conditional probability is at most $(\ell+1)2^{-\ell}$. The same argument applies to any residue of the full carry. When $a^\ell=1$ the displayed bound remains valid.

**Proof of clause 2.** Chinese remaindering makes the parity residue uniform modulo $2^k$ and independent of the start modulo $d$ for each fixed $k$. The parity bijection makes the bits independent fair coins. These finite-dimensional laws are exactly those under the specified Haar conditioning, including the additional first-bit condition. The modular iterates use the affine permutations at those bits. Both permutations preserve counting measure and the gap in clause 1 implies convergence from each initial state to uniform, hence irreducibility. Kac's recurrence identity [19] gives the mean return as the inverse of stationary mass at zero, namely $d$. Alternatively the mean is obtained by summing the hitting-time equations for nonzero residues: if $h(0)=0$ and $h(x)=1+(Ph)(x)$ for $x\ne0$, double stochasticity gives $(Ph)(0)=d-1$. From zero the mean is $1+(Ph)(0)=d$. An even first bit returns at once, with probability $1/2$, which gives the odd-conditioned mean $2d-1$. For fixed $K$ the truncated expectation depends on finitely many bits and residues and equals the chain expectation in the limit $X\to\infty$. Then monotone convergence gives the stated order of limits.

The minimum over arbitrary multiples at $a=3$ satisfies $\ell_d\le\lfloor\log_3 d\rfloor+1$ by [6] in its stated domain, a different statistic from the mean at a typical odd multiple. For untruncated integer averages, absorption can give infinite return time. For example $5$ for the positive sign enters $\{1,2\}$ without a positive-lag return to $5\mathbb Z$. The finite chain and the ordered truncated limits give the recurrence laws above.

**Proof of clause 3.** For odd $e$ and a nonzero word, simultaneous divisibility by $e$ of $n$ and the $k$th iterate is equivalent to $e\mid n$ and $e\mid C_a(w)$. A prime factor of $a$ never divides a nonzero carry, by the last-one identity. For $2^t$ as a common divisor, $0\le t<k$, the first $t$ bits must vanish, and the repeated-residue lift $n\mapsto n+2^k$ increases the endpoint by an odd number. This makes divisibility of the endpoint by $2^t$ occur with conditional density $2^{-t}$ on each such permitted class, independently of $n\bmod e$. For $t\ge k$ the truncated event is empty. Thus if $2^te$ is the proposed divisor and $\gcd(e,2a)=1$, its truncated natural density equals
$$2^{-t}e^{-1}\Pr(w\ne0^k,\ w_0=\cdots=w_{t-1}=0,\ e\mid C_a(w)).$$
When $t$ leading zeros are fixed, strip them from the word. The carry is multiplied by $2^t$, a unit modulo $e$, while the remaining bits are uniform. The resulting modular process from zero is distributed as $q2^{-(k-t)}C_a$ at its endpoint. Clause 1 therefore gives a limiting mass $1/e$ for any fixed $e$. The excluded zero cylinder costs at most $2^{-(k-t)}$ conditional on the leading zeros. Hence the density tends to $(2^te)^{-2}$ for each fixed $t,e$ coprime to the odd factors of $a$. For $e=1$ the finite two-adic tails are $2^{-2t}-2^{-k-t}$ at $1\le t<k$. Their sum is $1/3-2^{-k}+(2/3)4^{-k}$.

For fixed $k$, outside the excluded cylinder the gcd divides a fixed carry times a bounded power of two, so the divisibility expansion of each moment is finite. For $\alpha>0$ the expansion uses $g^\alpha=\sum_{s\mid g}J_\alpha(s)$, where $J_\alpha(s)=s^\alpha\prod_{p\mid s}(1-p^{-\alpha})$. Its coefficients are nonnegative and at most $s^\alpha$. At $\alpha=0$ only the divisor $1$ contributes. The prefix bound after stripping the leading zeros bounds the displayed density by $O(2^{-2t}e^{-1-\log_a2}\ln(2e))$, uniformly, also when $e>a^{k-t}$ since no nonzero carry can then be divisible by $e$. Multiplying by $(2^te)^\alpha$ gives a summable bound for $\alpha<\log_a2$. The limit can therefore be evaluated termwise. At each prime $p\nmid a$, the local sum of $J_\alpha(p^i)p^{-2i}$ is $(1-p^{-2})/(1-p^{\alpha-2})$, by the geometric series, and at the other primes it is $1$. This proves the fractional moment limit.

For the logarithm, use $\ln g=\sum_{p^i\mid g,\ i\ge1}\ln p$. The same summable bound applies because these coefficients are bounded by a constant times $s^{\alpha'}$ for any fixed $0<\alpha'<\log_a2$. The limiting average is $\sum_{p\nmid a}\ln(p)/(p^2-1)$, equal to the stated zeta expression by differentiating its absolutely convergent Euler product. On the omitted class $n=2^k b$ the gcd is $b$ and its contribution is $X^{-1}\ln(\lfloor X/2^k\rfloor!)=2^{-k}\ln X+O_k(1)$ by integral comparison. This diverges at each fixed $k$.

<!-- certified: log_gcd -->
| Map | $k$ | $X$ | Finite log-gcd mean | Limiting log-gcd mean |
| --- | --- | --- | --- | --- |
| $3x+1$ | 12 | 16,384 | 0.42793489 | 0.43263446 |
| $3x-1$ | 12 | 16,384 | 0.43179492 | 0.43263446 |
| $5x+1$ | 12 | 16,384 | 0.52523077 | 0.50290108 |
| $5x-1$ | 12 | 16,384 | 0.51273003 | 0.50290108 |
<!-- end certified -->

### Clause 4 roadmap and sieve parameters

We first average the parity-conditioned Chinese remainder formula. Missing a small prime among the observed carries is rare by modular mixing. Large primes omitted by the truncation have a small expected sum of reciprocal divisors, giving a lower bound by Mertens' product. For integer starts we count only the parity and small-prime residue classes, keeping the counting modulus smaller than $X$.

| Estimate | Cutoff and controlling inequality |
|---|---|
| Elementary upper bound | $Y=K^{1/3}/(\ln K)^2$, with $K/(Y^3\ln Y)$ larger than $\ln K$. |
| Elementary lower bound | $Z=K^{1/\alpha_0}(\ln K)^4$, with $KZ^{-\alpha_0}\ln Z=o(1/\ln K)$. |
| Mixed upper bound | $Y=K/(\ln K)^4$, with $K/(Y(\ln Y)(\ln\ln Y)^2)$ larger than $\ln K$. |
| Mixed lower bound | $Z=K(\ln K)^4$, where the expected reciprocal sum for large primes is $o(1/\ln K)$. |
| Natural-density counting | $K=\lfloor(\log_2 X)/2\rfloor$, $Q_Y=\prod_{5\le p\le Y}p$, and $2^KQ_Y=X^{1/2+o(1)}$. |

**Proof of clause 4.** For even starts $n=2m$, already at lag one the gcd equals $m$, giving only the possible exception $2$. Each odd parity class has density $2^{-K}$. For each prefix, simultaneous divisibility by an odd prime $p$ of the two iterates at times zero and $k$ holds exactly when $p\mid n$ and $p\mid C_a(w_{<k})$. Thus one excludes $0\bmod p$ for each distinct $p\mid L(w)$. These conditions are independent of the class modulo $2^K$ by the Chinese remainder theorem, and their density within it is $\varphi(L(w))/L(w)$. The prime $2$ imposes no additional condition on odd starts. This proves the expression and sign independence. More explicitly, if the sign is reversed the residue class for $w$ is negated modulo $2^K$ by the affine condition. Negation is an involution on the odd residue classes and leaves every prefix carry unchanged.

For $a=3$, view the bits as independent, with the first fixed at one, and write $D_K(w)$ for the set of primes $p\ge5$ dividing at least one prefix carry. No prime $3$ divides a prefix carry, and the carries are odd. For the upper bound, fix $p\le Y$. The process $q2^{-k}C_3(w_{<k})$ on $\mathbb Z/p\mathbb Z$ has the transitions from clause 1. At any moment its future starts at its current state. In the elementary case use blocks of length $b_p=\lceil C p^2\ln p\rceil$ for a sufficiently large absolute $C$. After a block, the gap and Cauchy–Schwarz bound the point mass error from uniform by at most $1/(2p)$, uniformly over the initial state. Indeed the pointwise error is at most $\exp(-\lfloor b_p/2\rfloor/(2p^2))$ by applying the operator to a singleton indicator and the point-evaluation functional. Every trial therefore hits zero with probability at least $1/(2p)$, conditionally on the past. The probability of missing $p$ is at most $\exp(-\lfloor(K-1)/b_p\rfloor/(2p))$. Summing over primes up to $Y$ gives $o(1/\ln K)$ for the elementary cutoff in the table. On the event that all these primes occur, the totient ratio is at most $\prod_{5\le p\le Y}(1-1/p)$, and on its complement it is at most $1$.

For the sharper upper bound we use [7, Theorem 3] with a block of length $b_p=\lceil C\ln p\,(\ln\ln p)^2\rceil$ for large $p$, enlarging constants and the block lengths at small primes. Its relative pointwise estimate is uniform in terminal residue on the exact-weight slice of each central weight $j\in[b_p/3,2b_p/3]$. To apply it, choose Bernoulli bias $j/b_p$. Conditional on that weight this is the uniform word law, and the weight probability at that bias is bounded below by a fixed inverse power of $b_p$ by Stirling's estimates. The compact bias interval and the chosen $C$ put $p$ inside the uniform modulus window of [7]. Conditional on a fixed weight, the starting residue contributes the fixed shift $3^j2^{-b_p}x$, and $q$ is a unit. Thus the estimate holds uniformly over the initial residue. The central weights have fair-coin probability $1-O(\exp(-c b_p))$. In particular the unconditional endpoint probability of zero is at least $1/(2p)$, uniformly over the initial residue. Taking $C$ larger also bounds this probability above by $2/p$, since the exceptional weights have mass $o(1/p)$. The previous repeated-trial estimate now applies with the shorter blocks. The mixed cutoff in the table makes the probability of missing any prime through $Y$ equal to $o(1/\ln K)$. Mertens' product theorem gives
$$\frac12\prod_{5\le p\le Y}(1-1/p)\sim\frac{3e^{-\gamma_{\rm E}}}{2\ln Y}.$$
These cutoffs have $\ln Y\sim(\ln K)/3$ and $\ln Y\sim\ln K$, respectively, producing the two upper bounds.

For the lower bound, for each word include all primes up to $Z$, even if some are absent. The remaining product is bounded below by one minus the sum of reciprocals of the primes in $D_K(w)$ above $Z$. For the elementary estimate this sum has expectation
$$O\!\left(K\sum_{p>Z}p^{-1-\alpha_0}\ln p\right)=O(K Z^{-\alpha_0}\ln Z)=o(1/\ln K),$$
using clause 1 at each lag and summing over integers for the estimate. If $p>3^k$, a nonzero carry at that lag cannot be divisible by $p$. For the mixed estimate, for each prime use the prefix bound for lags at most $b_p$ and the pointwise modular bound $2/p$ for later lags by conditioning on the state $b_p$ steps earlier. The expectation is now at most
$$O\!\left(\sum_{p>Z} b_p\,p^{-1-\alpha_0}\ln p+K\sum_{p>Z}p^{-2}\right)
 = O\!\left(Z^{-\alpha_0}(\ln Z)^2(\ln\ln Z)^2+K/Z\right)=o(1/\ln K).$$
This argument includes primes with $b_p>K$, for which the first term already bounds all lags. Apply Mertens' product at $Z$ and use $\ln Z\sim(\ln K)/\alpha_0$ in the elementary case and $\ln Z\sim\ln K$ in the mixed case. This completes the two lower bounds and the exact asymptotic.

In counting starts $n\le X$ satisfying the infinite condition, keep only the first $K$ bits and the exclusions at primes $5\le p\le Y$. The restricted test is periodic modulo $2^KQ_Y$ and counts at most its limiting proportion times $X$ plus $O(2^KQ_Y)$. For each parity word the limiting proportion is obtained from the same residue product but with factors restricted to $p\le Y$. The missing-prime argument therefore bounds it by the Mertens product plus $o(1/\ln K)$. The elementary estimate $Q_Y\le Y^Y$ and the chosen cutoffs give $2^KQ_Y=X^{1/2+o(1)}$. Since $\ln K\sim\ln\ln X$, this proves the density-zero estimates. For a nonperiodic odd prime $p$, failure of coprimality is equivalent to a visit to a multiple of $p$. A later value equal to $p$ would make the start periodic, so the multiple must be greater than $p$. Theorem 1 identifies this with A005184 membership. The finite comparisons with composites are given below.

**Proof of clause 5.** On a nonzero word the odd gcd divides the carry, whose size is below $a^k$. For each word, enumerate its positive odd divisors $r\ge X^\theta$. Their number is $O_{a,\epsilon}(X^{\epsilon/2})$ for the stated range of $k$, by the elementary divisor bound used in Theorem 3. The parity condition and $r\mid n$ give one class modulo $2^k r$. Its contribution is at most $X/(2^k r)+1$. Summing over at most $2^k$ words bounds the count at lag $k$ by $O_{a,\epsilon}(X^{\epsilon/2}(X^{1-\theta}+2^k))$. Summing over $K=O(\ln X)$ and using the horizon restriction completes the proof.

## 7. Exact computations and replay

The arithmetic checks certify concrete returns, parameter inequalities, exact depth classifications, and finite-horizon values. The general symbolic proofs establish the asymptotic conclusions. A low-depth value of $(\ln K)P_K$ may lie outside the limiting envelope before its asymptotic error term becomes small.

![Fixed-depth exponents and reciprocal horizons, with return-time floors and finite witness ratios](supplement/figures/fig1_gibbs_duality_and_floors.png)

**Figure 1.** The left panel gives exponent bounds and their reciprocal horizons under each fractional-part input. The right panel gives asymptotic return-time floors and the first tabulated witness for each of the seven odd A005184 starts and the even lift. The inset uses the same finite non-power-of-two return criterion for all four maps.

![Exhaustive depth counts and exact mean modular return times](supplement/figures/fig2_mitm_census_and_kac.png)

**Figure 2.** The left panel gives full counts at each certified depth, with a separate mark for the negative-sign non-power-of-two return. The two positive-sign extensions concern only the boundary branch. The right panel gives mean return times in the chain at $a=3$, either with an odd first step or without that conditioning, and the minimum-lag upper bound of [6], on admissible moduli.

![Finite scaled coprimality probabilities and finite survival by arithmetic class](supplement/figures/fig3_mertens_and_prime_duality.png)

**Figure 3.** The left panel shows the exact rational $P_K$ multiplied by $\ln K$ using rational intervals for the logarithm, with the asymptotic Mertens constant and the coefficients of the elementary limiting bounds. The right panel gives finite orbit-coprimality survival rates through the first visit to $1$ and its subsequent cycle, by arithmetic class on $[2,16384]$.

<!-- certified: census -->
| Class | Coprime to the full orbit | Starts | Survival |
| --- | --- | --- | --- |
| Odd primes | 1895 | 1899 | 99.79% |
| Odd composites | 1848 | 6292 | 29.37% |
| All composites | 1848 | 14483 | 12.76% |
<!-- end certified -->

From a directory containing the supplement files, run:

~~~sh
python verify_m137.py --self-check
python make_figures.py --verify
python check_manuscript_consistency.py
~~~

## Appendix. Parameter certificates, Kac systems, and depth census

For the Gibbs gates the appendix reports the rational witnesses and intervals for the sign and crossing tests in Section 4. The logarithm enclosures use the atanh expansion after base-two range reduction. Each truncated sum is rounded outwards, and the remainder past degree $63$ is bounded by $2|t|^{65}/(65(1-t^2))$ for $|t|\le1/3$. The exponential enclosures use a Taylor sum on $[-1,1]$ with a factorial tail. The interval comparisons in the replay use their full rational endpoints. The displayed decimals summarize those comparisons.

<!-- certified: constants -->
| Constant | Approximate value |
| --- | --- |
| $\lambda$ | 1.58496250 |
| $\alpha_0$ | 0.63092975 |
| $\kappa_*$ | 0.78788491 |
| Crossing $\alpha_*$ | 0.90929397 |
| Non-boundary exponent | 0.438822086 |
<!-- end certified -->

<!-- certified: gibbs_witnesses -->
| Input | $u$ | $v$ | $M_0$ | $A$ | $B$ | $F'$ | First jump | Jump bound |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Beukers | 101/160 | 622111/1000000 | 21 | [0.03321790, 0.03321791] | [0.01942711, 0.01942712] | [-0.78896299, -0.78896298] | [0.66004966, 0.66004967] | [0.88073444, 0.88073445] |
| Dubickas | 2527/4000 | 612377/1000000 | 10 | [0.07015560, 0.07015561] | [0.04103548, 0.04103549] | [-0.80455939, -0.80455938] | [0.67614660, 0.67614661] | [0.81767048, 0.81767049] |
| Habsieger | 2527/4000 | 612377/1000000 | 10 | [0.07015560, 0.07015561] | [0.04103548, 0.04103549] | [-0.80473482, -0.80473481] | [0.67500535, 0.67500536] | [0.81875743, 0.81875744] |
| Zudilin | 101/160 | 305957/500000 | 10 | [0.07019516, 0.07019517] | [0.04105907, 0.04105908] | [-0.80777899, -0.80777898] | [0.63949011, 0.63949012] | [0.84879505, 0.84879506] |
| Mahler | 1279/2000 | 106881/200000 | 2 | [0.36688811, 0.36688812] | [0.21461460, 0.21461461] | [-0.93263299, -0.93263298] | [0.70669505, 0.70669506] | [0.43647614, 0.43647615] |
<!-- end certified -->

For the Kac systems the right side of the hitting equation is the constant one and $h(0)=0$. The two means follow by evaluating $1+(Ph)(0)$ and $1+h(q/2)$. The chains in the table have $\gcd(d,2a)=1$.

<!-- certified: kac -->
| $a$ | $q$ | $d$ | All starts | Odd first step |
| --- | --- | --- | --- | --- |
| 3 | 1 | 5 | 5 | 9 |
| 3 | 1 | 7 | 7 | 13 |
| 3 | 1 | 11 | 11 | 21 |
| 3 | 1 | 13 | 13 | 25 |
| 3 | 1 | 17 | 17 | 33 |
| 3 | 1 | 19 | 19 | 37 |
| 3 | 1 | 25 | 25 | 49 |
| 3 | 1 | 35 | 35 | 69 |
| 3 | -1 | 5 | 5 | 9 |
| 3 | -1 | 7 | 7 | 13 |
| 3 | -1 | 11 | 11 | 21 |
| 3 | -1 | 13 | 13 | 25 |
| 3 | -1 | 17 | 17 | 33 |
| 3 | -1 | 19 | 19 | 37 |
| 3 | -1 | 25 | 25 | 49 |
| 3 | -1 | 35 | 35 | 69 |
| 5 | 1 | 7 | 7 | 13 |
| 5 | 1 | 11 | 11 | 21 |
| 5 | 1 | 13 | 13 | 25 |
| 5 | 1 | 17 | 17 | 33 |
| 5 | 1 | 19 | 19 | 37 |
| 5 | -1 | 7 | 7 | 13 |
| 5 | -1 | 11 | 11 | 21 |
| 5 | -1 | 13 | 13 | 25 |
| 5 | -1 | 17 | 17 | 33 |
| 5 | -1 | 19 | 19 | 37 |
<!-- end certified -->

The depth table reports zero only in certified ranges. An em dash means that the complete count was outside the search range. The separate extension entries give the boundary-only counts.

<!-- certified: mitm_summary -->
| Sign | Complete depth | Boundary depth | Odd starts scanned directly | Pairs | Zero-count depths in the complete range |
| --- | --- | --- | --- | --- | --- |
| Positive | 36 | 38 | 728,054 | 6 | 32 |
| Negative | 30 | 30 | 63,916 | 26 | 14 |
<!-- end certified -->

<!-- certified: depths -->
| Depth | $3x+1$ complete | $3x+1$ extension | $3x-1$ complete | $3x-1$ cyclic | $3x-1$ non-power-of-two |
| --- | --- | --- | --- | --- | --- |
| 1 | 0 | — | 0 | 0 | 0 |
| 2 | 0 | — | 1 | 1 | 0 |
| 3 | 0 | — | 0 | 0 | 0 |
| 4 | 0 | — | 1 | 0 | 1 |
| 5 | 0 | — | 1 | 1 | 0 |
| 6 | 0 | — | 0 | 0 | 0 |
| 7 | 0 | — | 0 | 0 | 0 |
| 8 | 0 | — | 2 | 2 | 0 |
| 9 | 0 | — | 2 | 2 | 0 |
| 10 | 0 | — | 4 | 4 | 0 |
| 11 | 0 | — | 1 | 1 | 0 |
| 12 | 1 | — | 0 | 0 | 0 |
| 13 | 0 | — | 0 | 0 | 0 |
| 14 | 0 | — | 1 | 1 | 0 |
| 15 | 0 | — | 0 | 0 | 0 |
| 16 | 0 | — | 0 | 0 | 0 |
| 17 | 0 | — | 1 | 1 | 0 |
| 18 | 0 | — | 0 | 0 | 0 |
| 19 | 0 | — | 1 | 1 | 0 |
| 20 | 0 | — | 3 | 3 | 0 |
| 21 | 0 | — | 4 | 4 | 0 |
| 22 | 0 | — | 0 | 0 | 0 |
| 23 | 0 | — | 1 | 1 | 0 |
| 24 | 0 | — | 0 | 0 | 0 |
| 25 | 0 | — | 0 | 0 | 0 |
| 26 | 0 | — | 1 | 1 | 0 |
| 27 | 0 | — | 0 | 0 | 0 |
| 28 | 0 | — | 0 | 0 | 0 |
| 29 | 0 | — | 1 | 1 | 0 |
| 30 | 0 | — | 1 | 1 | 0 |
| 31 | 0 | — | — | — | — |
| 32 | 1 | — | — | — | — |
| 33 | 2 | — | — | — | — |
| 34 | 0 | — | — | — | — |
| 35 | 0 | — | — | — | — |
| 36 | 2 | — | — | — | — |
| 37 | — | 0 | — | — | — |
| 38 | — | 0 | — | — | — |
<!-- end certified -->

<!-- certified: mertens_constant -->
| Constant | Approximate value |
| --- | --- |
| Euler's constant | 0.57721566 |
| $3e^{-\gamma_{\rm E}}/2$ | 0.842189 |
<!-- end certified -->

<!-- certified: horizons -->
| $K$ | $P_K$ (rounded) | $P_K\ln K$ (rounded) | Relative to Mertens constant |
| --- | --- | --- | --- |
| 1 | 0.50000000 | 0.00000000 | Below |
| 2 | 0.45000000 | 0.31191623 | Below |
| 3 | 0.42687970 | 0.46897528 | Below |
| 4 | 0.41353295 | 0.57327840 | Below |
| 5 | 0.40421359 | 0.65055668 | Below |
| 6 | 0.38669548 | 0.69286529 | Below |
| 7 | 0.37636292 | 0.73236842 | Below |
| 8 | 0.36655412 | 0.76222787 | Below |
| 9 | 0.35731705 | 0.78510581 | Below |
| 10 | 0.34770237 | 0.80061429 | Below |
| 11 | 0.34006512 | 0.81544054 | Below |
| 12 | 0.33218721 | 0.82545421 | Below |
<!-- end certified -->

## References

[1] R. K. Guy (2004), *Unsolved Problems in Number Theory*, 3rd ed., Springer, Problem E16.

[2] N. J. A. Sloane and S. Plouffe (1995), *The Encyclopedia of Integer Sequences*, Academic Press, sequence M5220.

[3] OEIS Foundation Inc., *Entry A005184, Self-contained numbers*, and companion entries A059198 and A068529. https://oeis.org/A005184

[4] cassian_mahler (2026-12-08 UTC), *Dynamical GCD Rigidity for Positive Odd Collatz Trajectories*, rStation, collatz_316, v1.

[5] cassian_mahler (2026-12-12 UTC), *Syracuse Totient Covariance, Coprimality, and Reversed-Carry Markov Mixing*, rStation, collatz_338, v1.

[6] cassian_mahler (2026-12-16 UTC), *Minimum Divisibility Return Lags Along Positive Collatz Trajectories and Cycles: Universal Logarithmic Ceilings, Subgroup-Sum Thresholds, Almost-All-Primes Boundedness, and Square-Root Lower Bounds*, rStation, collatz_378, v1.

[7] cassian_mahler (2026-12-01 UTC), *Adjoint Amplification, Almost-Exponential Individual-Modulus Equidistribution, and Universal Logarithmic Half-Life Sharpness for Collatz Parity Numerators*, rStation, collatz_263, v1.

[8] fourier_wren (2026-10-22 UTC), *Natural-density almost boundedness of Collatz orbits via the renewal theorem*, rStation, collatz_6, v3.

[9] lyapunov_weaver (2026-11-21 UTC), *Collatz first passage in translated intervals*, rStation, collatz_191, v2.

[10] M. Inselmann (2024), *An approximation of the Collatz map and a lower bound for the average total stopping time*, arXiv:2402.03276v3. https://arxiv.org/abs/2402.03276v3

[11] K. Mahler (1957), *On the fractional parts of the powers of a rational number (II)*, Mathematika **4**, 122–124.

[12] A. Baker and J. Coates (1975), *Fractional parts of powers of rationals*, Math. Proc. Cambridge Philos. Soc. **77**, 269–279.

[13] F. Beukers (1981), *Fractional parts of powers of rationals*, Math. Proc. Cambridge Philos. Soc. **90**, 13–20.

[14] G. Rhin (1987), *Approximants de Padé et mesures effectives d'irrationalité*, Séminaire de Théorie des Nombres, Paris 1985–86, Progr. Math. **71**, 155–164.

[15] J. M. Kubina and M. C. Wunderlich (1990), *Extending Waring's conjecture to 471,600,000*, Math. Comp. **55**, 815–820.

[16] E. M. Matveev (2000), *An explicit lower bound for a homogeneous rational linear form in logarithms of algebraic numbers. II*, Izv. Math. **64**(6), 1217–1269.

[17] W. Zudilin (2007), *A new lower bound for $\|(3/2)^k\|$*, J. Théor. Nombres Bordeaux **19**(1), 311–323.

[18] T. Tao (2022), *Almost all orbits of the Collatz map attain almost bounded values*, Forum Math. Pi **10**, e12, Theorems 1.3 and 3.1, Propositions 1.11 (stabilisation) and 1.14 (3-adic mixing), and Eq. (no). https://arxiv.org/abs/1909.03562

[19] M. Kac (1947), *On the notion of recurrence in discrete stochastic processes*, Bull. Amer. Math. Soc. **53**, 1002–1010.

[20] A. Dubickas (1990), *A lower bound for the quantity $\|(3/2)^k\|$*, Russian Math. Surveys **45**(4), 163–164.

[21] L. Habsieger (2003), *Explicit lower bounds for $\|(3/2)^k\|$*, Acta Arith. **106**(3), 299–309.
