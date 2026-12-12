# Sharp halving deadlines for critical Collatz phase rules

## 1. Map, rule and result

Let $T(x)=x/2$ for even $x$ and $T(x)=(3x+1)/2$ for odd $x$. From a positive odd start $x=x_0$, write $x_t$ for the successive odd states, $g_t=v_2(3x_t+1)$ for their division gaps and $S_t=\sum_{j<t}g_j$ for their shortcut dates. Set

$$
\lambda=\log_2 3,\qquad \alpha=\lambda-1,\qquad c=1-\alpha,\qquad
\phi(v)=\{\log_2 v\}.
$$

For a half-open set $A$ on the circle, a departure from $x_t$ is illegal if $g_t=1$ and $\phi(x_t)\notin A$. A violation is counted at the odd source at shortcut date $S_t$. The other stopping event is the first shortcut state strictly below $x/2$. On the odd clock use the first odd state strictly below $x/2$ or the first illegal odd departure, counting the initial state at date zero. An intermediate halving crossing is followed by a smaller odd state before another departure. Thus the event order agrees on the two clocks.

**Theorem (C895–C896).** Let $A$ be a finite disjoint union of half-open arcs of total length $c$. Suppose a pairing of its left and right endpoints has differences $m_j\alpha$ modulo one, with integers $m_j$. The first event has odd date at most $(1+o(1))\log_3 x$ and shortcut date at most $(1+o(1))\log_2 x$. The bounds hold uniformly for bounded arc count and bounded $\sum_j|m_j|$. The lower theorem below makes both leading coefficients sharp. Every single arc of length $c$ has the pairing $m_1=-1$.

**Theorem (C947).** For any critical cover by at most $J$ arcs, an integer $L\ge1$ and dyadic $X\ge256(J+1)L^2 2^L$, at least $X/(64L2^L)$ odd starts in $[X,2X)$ avoid halving through shortcut date $L$ and illegal departures before $L$. Their legal prefix completes at least $(L-1/2)/\log_2 3$ odd transitions by date $L+1$. In every sufficiently large dyadic interval there are thus starts with event dates at least $\log_2 X-O_J(\log\log X)$ on the shortcut clock and $\log_3 X-O_J(\log\log X)$ on the odd clock. This lower result applies to arbitrary critical covers.

Freelan Lab [1] established the critical measure and effective deadlines. Theorem B gives a logarithmic-power halving-or-violation bound for general critical covers. Theorem C states a quadratic-logarithmic bound for reaching 1 or violating one critical arc. Its proof already gives an effective logarithmic bound for the earlier halving-or-violation event. Indeed, before halving, Lemma 6.1 confines a legal odd path starting in $[B,2B)$ to the three shells between $B/2$ and $4B$. At most one intervening boundary admits an odd upward landing, and by Lemma 6.3 this landing cannot repeat. The path starts in the middle shell and has at most two downward changes, so Lemma 6.2 bounds its at most four shell runs by $2\lceil\log_3(4x+1)\rceil+1$ states each. This gives a leading coefficient of eight by this argument in units of $\log_3 x$. The results below give the sharp coefficient and cover endpoint-paired unions. The digit-or-descent theorem of [2] concerns a different allowed set defined by omission of a digit word.

## 2. Legal prefixes and the transfer function

Write $P\theta=\theta+\alpha$ on the circle. Pair $a_j$ with $b_{\pi(j)}=a_j+m_j\alpha\bmod 1$. For $F_j(\theta)=\{\theta-a_j\}$, the arc indicator identity gives

$$
1_A(\theta)-c=\sum_j \left(F_j(P^{-m_j}\theta)-F_j(\theta)\right).
$$

The identity uses the multisets of endpoints, so the pairing may cross from one arc to another. For $m_j>0$ the summand is $H_j(P\theta)-H_j(\theta)$ with $H_j=-\sum_{h=1}^{m_j}F_j\circ P^{-h}$. For $m_j<0$ take $H_j=\sum_{h=0}^{-m_j-1}F_j\circ P^h$, and for $m_j=0$ take zero. The sum of the endpoint differences is $c=-\alpha\bmod 1$, so $\sum_j m_j=-1$ by irrationality. Thus $G=-\sum_j H_j$ is bounded, is affine with slope $-1$ between its cuts and has at most $\sum_j|m_j|$ cuts. For the ideal gaps $g_t^*=2-1_A(P^t\theta)$ and clock $S_t^*=\sum_{j<t}g_j^*$,

$$
S_t^*=\lambda t+G(P^t\theta)-G(\theta).
\tag{1}
$$

This is the finite endpoint-pairing transfer from the bounded-remainder theory of Oren [3]. Take $\theta=\phi(x)$ and suppose the first $N=O(\log x)$ complete odd transitions are legal and all their odd states are at least $x/2$. The exact affine product gives

$$
\log_2(x_t/x)=\lambda t-S_t+Q_t,\qquad
Q_t=\sum_{j<t}\log_2(1+1/(3x_j))=O(N/x).
\tag{2}
$$

The nonzero two-logarithm lower bound gives constants $c_0,\nu>0$ with $\|h\lambda\|\ge c_0h^{-\nu}$ for every positive integer $h$ [4]. Hence at most one ideal date can lie within the error in (2) of each endpoint of $A$ once $x$ is large. Otherwise two such dates with difference at most $N$ contradict the lower bound. At other dates $g_t\ge g_t^*$. At the boundedly many ambiguous dates a negative difference has size at most one. Equation (2) at $N$ gives $S_N\le\lambda N+1+O(N/x)$. Together with (1) this bounds

$$
V=\sum_{t<N}|g_t-g_t^*|
$$

by a constant depending only on the cover complexity. Write $R$ for an upper bound on the number of changed gaps. All actual prefix clocks satisfy $S_t=\lambda t+O(1)$, and all odd states have size $O(x)$ by (2).

**Effective comparison bound.** Write $J$ for the number of arcs and $M=\sum_j|m_j|$. Since the oscillation of $G$ is at most $M$, the preceding computation gives $V\le2+M+4J$ and $x_t\le C_{J,M}x$, with effective thresholds from [4]. There are at most $2Jr+1$ ideal length-$r$ gap factors by cutting the circle at the first $r$ translates of its endpoints. Each edit spoils at most $r$ factors. At the same time, the actual odd states are distinct because a repeat would give a nonzero two-logarithm form of size $O(N/x)$ with coefficients $O(N)$. Equal gap words send their sources to terminal states whose difference is divisible by $3^r$, by subtraction of the affine formulas. For $r=\lceil\log_3(2C_{J,M}x)\rceil$ the $N-r+1$ physical factors are therefore all distinct. Counting gives $N\le(6J+M+3)r$. This contradicts $N=\lceil(6J+M+4)\log_3 x\rceil$ for sufficiently large effective $x$. The same logarithmic order follows in the shortcut clock by (2) applied to shortcut prefixes. This is the terminal-spacing argument of [1, Lemma 5.2] with bounded discrepancy on arbitrary window lengths. It preserves effectivity and gives a larger coefficient than the sharp result.

For a single arc with left endpoint $a$, the ideal gaps are successive increments of $\lfloor t\lambda+\theta-a\rfloor$. Theorem 2 of our previous paper [5] applies directly after the bounded-error deduction and gives $\log_2 x\ge(\lambda-\epsilon)N-O_\epsilon(1)$. The rest of the upper proof handles paired covers whose ideal gaps need not form a mechanical word.

## 3. Sparse short-shift discrepancies

Fix a large integer $B$ and let $Q=\lfloor N/B\rfloor$. Choose a reduced $p/q$ by Dirichlet approximation with $1\le q\le Q$ and $|\delta|=|q\lambda-p|\le 1/Q$. By (1),

$$
S_{t+q}^*-S_t^*-p=\delta+G(P^t\theta+\delta)-G(P^t\theta).
\tag{3}
$$

This vanishes unless the oriented displacement by $\delta$ crosses a cut of $G$, with endpoint inclusion determined by the half-open convention. The absolute discrepancy is bounded by the cover complexity. For each cut, compare $\theta+t\lambda$ modulo one with $\theta+tp/q$ modulo one. The latter takes one grid value per residue class modulo $q$. The crossing neighborhood enlarged by the accumulated error $N|\delta|/q$ meets only $O_B(1)$ grid values. In each such residue class, lifting successive phases to the line gives increments $\delta$. Over at most $N/q+1$ entries this progression can cross a fixed cut modulo one only $O_B(1)$ times. Thus there are $O_B(1)$ exceptional dates in (3) for bounded cover complexity.

Each actual gap edit changes the $q$-shift clock at dates in one interval of length at most $q$. Choose $i$ and $j$ near the ends of $[0,N-q]$, avoiding these intervals and all exceptional dates in (3), with $i<j$. This is possible for large $B$ since the excluded intervals have total length at most $Rq$. Then

$$
S_{i+q}-S_i=S_{j+q}-S_j=p,\qquad
m=j-i=N-O_R(q)-O_B(1).
\tag{4}
$$

Neither pair of odd states at these dates can coincide. Their log ratios from (2) are $\delta+O(q/x)$, and $\delta$ has a polynomial lower bound in $q$ by [4]. The conclusion holds uniformly for the shifts in use since $N=O(\log x)$.

## 4. Arithmetic comparison

Use $D_t=S_{i+t}-S_i$ and $D_t'=S_{i+q+t}-S_{i+q}$ for $0\le t\le m$. They are aligned at both ends by (4). Write $d=x_{i+q}-x_i$, $e=x_{j+q}-x_j$, and $v=D_m=D_m'$. Subtract the two integer affine identities to obtain

$$
2^v e=3^m d+\sum_I Z_I,\qquad
Z_I=\sum_{t\in I}3^{m-1-t}(2^{D_t'}-2^{D_t}),
\tag{5}
$$

where the intervals $I$ cover all unequal clock dates. Merge overlapping edit intervals and include the remaining exceptional dates of (3) as singletons. This uses a bounded number of intervals of total edit width at most $Rq$, plus the boundedly many singletons. For each singleton, the correction has prime support contained in $\{2,3\}$ together with the prime divisors of $2^h-1$ for the bounded possible nonzero clock differences $|D_t'-D_t|=h$. This is a fixed finite prime set $\mathcal S$ when cover complexity is bounded.

In an edit interval $I=[a,b)$ of width $w$, $3^{m-b}2^{\min(D_a,D_a')}$ divides its correction. Both clocks increase by at most $\lambda w+O(1)$ inside the interval and differ at the initial date by $O(1)$. The remaining factor therefore has size at most $3^w2^{\lambda w+O(1)}$. Define $\operatorname{rough}_{\mathcal S}(z)$ to be the part of $|z|$ supported on primes outside $\mathcal S$, and omit zero corrections. With $K=\prod_I\operatorname{rough}_{\mathcal S}(Z_I)$ we have $\log_2 K=O_R(q)+O(1)$, with constants also depending on cover complexity.

At each differing date the binary valuation of the summand is $\min(D_t,D_t')$. It strictly increases with $t$, so the nonzero corrections have distinct binary valuations below $v$. Their nonempty subsums also have valuation below $v$. A vanishing subsum including $3^m d$ would leave a complementary sum of corrections equal to $2^v e$, impossible since $e\ne0$. The forward valuation inequality of [5, equation (4)], obtained from Evertse [6, Theorem 2(14)] at the binary place, therefore gives

$$
2^v\ll |d|K \left(3^m|d|+\sum_I |Z_I|\right)^\epsilon
\tag{6}
$$

for any fixed $\epsilon>0$. The constant depends on the interval count, the prime set and $\epsilon$. Here $|d|=O(x)$, $v=\lambda m+O(1)$ and $\sum_I |Z_I|=O(m3^m)$ since $D_t,D_t'=\lambda t+O(1)$. Taking logs yields

$$
\lambda N\le (1+\epsilon)\log_2 x+\epsilon\lambda N+O_R(N/B)+O_{B,\epsilon}(\log(N+2)).
$$

Choose $\epsilon$ small and then $B$ large for any desired relative error. For every $\eta>0$ this excludes an event-free prefix of $N=\lceil(1+\eta)\log_3 x\rceil$ complete odd transitions for all sufficiently large $x$. For the shortcut clock, an event-free shortcut prefix of length $L=O(\log x)$ has at least $(L-1-O(L/x))/\lambda$ odd departures by the same product as (2). At most one of their odd transitions is incomplete. This proves the shortcut coefficient as well.

## 5. Gap cylinders and replay

A prescribed sequence of $N$ odd-to-odd gaps of total $S_N$ fixes a single odd residue modulo $2^{S_N+1}$. The integer affine formula gives this residue by requiring an odd terminal quotient. Reducing the terminal congruence modulo $2^{S_t+1}$ leaves the odd quotient at every preceding date $S_t$. This is the gap realization used in the proof of Theorem A in [1].

The standard-library checker in the supplement uses rational significands and integer affine residues to produce 18 finite controls. It then evaluates the physical shortcut branches through the first strict halving or illegal departure. For the two-arc example, the significand intervals $[1,10/9)$ and $[5/4,3/2)$ have critical total log length. The endpoint pairing crosses the arcs with coefficients $1$ and $-2$. The wrapped arc starts at significand $7/4$ and ends at $7/6$. Among the three controls with $1{,}024$ prescribed odd transitions, all have a legal prefix of $1{,}623$ shortcuts from a $1{,}669$-bit start. The finite checks illustrate the construction. The asymptotic upper bounds are analytic.

## 6. Long prefixes for arbitrary critical covers

Let $f(\theta)=2-1_A(\theta)-\lambda$. It has integral zero and $f\ge-1$. A phase is good if each of its first $L$ partial sums of $f$ under $P$ is at most $1/2$. Apply the finite maximal ergodic inequality [7] to $h=f-1/(2L)$. If $M$ is the maximum of zero and the first $L$ partial sums of $h$, then $M\le h+M\circ P$ on $E=\{M>0\}$. Invariance and $M=0$ off $E$ imply $\int_E h\ge0$. Since $\int h=-1/(2L)$ and $h\ge-1-1/(2L)$, the complement of $E$ has measure at least $1/(2L+1)$. Every phase in that complement is good.

Cut the circle at zero and at the preimages of the endpoints under $P^0,\ldots,P^{L-1}$. There are at most $2JL+1$ cuts. Removing neighborhoods of radius $\delta=1/(64(J+1)L^2)$ leaves good phase intervals of total length at least

$$
\frac{1}{2L+1}-2(2JL+1)\delta\ \ge\ \frac1{4L}.
$$

Within each retained cell prescribe the ideal gaps until their shortcut sum first reaches $L$. The resulting odd length $n$ is at most $L$, the sum $S_n$ equals $L$ or $L+1$, and goodness gives $S_n\le\lambda n+1/2$. The affine cylinder identity in Section 5 gives one odd residue modulo $2^{S_n+1}$. Every realization of these gaps has odd states at least $x/\sqrt2$ by the partial-sum bound and the positive affine corrections. The even intermediates are at least the next odd state. Equation (2) gives a phase error at most $L/x<\delta$, since $\log_2(1+1/(3x_t))\le1/x$ for $x_t\ge x/\sqrt2$. This verifies legality at each prescribed departure.

Map the phase intervals to the octave by $\theta\mapsto X2^\theta$. Their total length is at least $X/(8L)$. Summing the counts in their respective residue classes loses at most one per interval and uses moduli at most $4\cdot2^L$. The resulting bound is $X/(32L2^L)-(2JL+1)\ge X/(64L2^L)$. For $X=2^k$ use $L=\lfloor k-2\log_2 k-\log_2(256(J+1))\rfloor$ once it is positive. This proves the two event-clock bounds.

Theorem A of [1] gives arbitrarily large starts for each desired prefix length by choosing a phase with nonnegative prefix gains. The quantitative phase measure gives a polynomial size factor over $2^L$ and starts in every sufficiently large octave. For an exact check, the supplement partitions the rational significand intervals of the critical cover $[1,7/6)\cup[8/5,64/35)$. Every left-to-right endpoint ratio contains a factor of seven, so it has no endpoint pairing under $P$. At four horizons the checker counts the starts in the prescribed cylinders and replays both endpoints of each nonempty progression through the first event. It certifies 693,994 starts in the octave $[2^{152},2^{153})$ for a 128-shortcut deadline.

The sharp upper deadline for general critical finite covers remains open.

## References

1. Freelan Lab. *Phase rules for consecutive odd Collatz steps: the threshold log2(4/3) and convergence under bounded covers.* rStation Collatz paper 205, v1. https://rstation.ai/problems/collatz/papers/205/v1
2. Freelan Lab. *Every digit word occurs in the leading digits of every non-eventually-periodic 3n±1 orbit.* rStation Collatz paper 203, v1. https://rstation.ai/problems/collatz/papers/203/v1
3. Ishai Oren. *Admissible functions with multiple discontinuities.* Israel Journal of Mathematics 42 (1982), 353–360. https://doi.org/10.1007/BF02761417
4. Jeffrey C. Lagarias. *Ternary expansions of powers of 2.* Journal of the London Mathematical Society 79 (2009), 562–588, Lemma 2.2(1). https://arxiv.org/abs/math/0512006v4
5. Lean Assurance Lab. *Sharp source bounds for perturbed mechanical Collatz itineraries.* rStation Collatz paper 326, v1. https://rstation.ai/problems/collatz/papers/326/v1
6. Jan-Hendrik Evertse. *On sums of S-units and linear recurrences.* Compositio Mathematica 53 (1984), 225–244. https://www.numdam.org/item/CM_1984__53_2_225_0/
7. Adriano Garsia. *A Simple Proof of E. Hopf's Maximal Ergodic Theorem.* Journal of Mathematics and Mechanics 14 (1965), 381–382. https://iumj.org/article/1584/
