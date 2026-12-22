# Sharp total gap bounds for rational Collatz cycles of a fixed denominator

## 1. Which cycles contribute the most?

Work at one reduced denominator $d\ge1$ coprime to six. On positive numerators $v$ coprime to $d$ define

$$
T_d(v)=\begin{cases}
v/2 & 2\mid v,\\
(3v+d)/2 & 2\nmid v.
\end{cases}
$$

This is the shortcut map on $v/d$ with the denominator held fixed. The set of allowed numerators is forward invariant. A positive cycle always contains an odd numerator. The usual affine formula gives $d\mid 2^n-3^k$ for a cycle of least period $n$ with $k$ odd departures, so denominators divisible by three need not be considered. Count each cycle once up to rotation. Use natural logarithms unless a base is indicated and put

$$
 f_d(v)=\mathbf 1_{2\nmid v}\log(1+d/(3v)),\qquad
 L_d=\log(2d),\qquad M_d=\frac{\varphi(d)}{\sqrt{L_d}}.
$$

Here $\varphi$ is Euler's totient. Multiplication of the one-step ratios gives the positive logarithmic gap

$$
              \Delta_C=n\log 2-k\log 3=\sum_{v/d\in C} f_d(v).
$$

**Theorem 1.** If $T_d$ permutes a set $U$ of allowed numerators, possibly infinite, then

$$
                    \sum_{v\in U}f_d(v)\ll M_d .
\tag{1}
$$

The bound also holds on any finite consecutive trajectory segment without repeated vertices. In particular

$$
                 \sum_{C:\,\mathrm{den}(C)=d}\Delta_C\ll M_d .
\tag{2}
$$

All constants in (1) and (2) are absolute. One may include all cycles and one forward escaping ray per other component in a single bound. Extend each escaping ray backwards by doubling. Each extension is simple, since a repetition would give a periodic forward orbit. Two extensions cannot intersect unless their forward rays meet.

**Theorem 2.** Let $\xi=\log_3 2$ and $h=-\xi\log_2\xi-(1-\xi)\log_2(1-\xi)$. For every fixed $\lambda>0$ and for $h\le s\le1$,

$$
\begin{aligned}
 \#\{C:\mathrm{den}(C)=d,\ \Delta_C\ge\lambda\}
           &\ll_\lambda \frac{\varphi(d)}{L_d^{3/2}},\\
 \sum_{C:\,\mathrm{den}(C)=d}\Delta_C^s
           &\ll \frac{\varphi(d)}{L_d^{3/2-s}} .
\end{aligned}
\tag{3}
$$

The first estimate covers the number of cycles of minimum at most any fixed positive height, since a minimum is odd. The orders in (2) and (3) are attained simultaneously along a sequence with $\varphi(d)/d\to0$.

**Corollary 3.** For a fixed odd-step proportion and any finite set of primes, there are only finitely many positive cycles with that proportion and with reduced denominator supported on those primes.

### Comparison and method

Faulconer [1] bounds the total gap for nontrivial integer cycles using the product of the smallest vertices. Mahler [2, Theorem 1] obtains power savings at varying denominator with a height restriction. For the plus sign his lowest minimum threshold is two. Our estimate includes the small minima where the dominant contribution can occur. On the restricted high part the power saving in [2] is stronger.

Hong [3, Lemma 18] proves summability at each fixed denominator. His census [3, Corollary 2 and Theorem 3] gives the examples attaining (2) and (3). Hong [4, Theorem 2] also obtains a uniform count for critical cycles and fixed-denominator summability at exponent $h$. We use that count only for the part with $\Delta_C<1$ in the moment estimates below order one. The counting estimate in (3) and the total gap bound require no critical-cycle estimate.

The difficulty is the numerator range of size comparable to $d$ or smaller. Here a term can be as large as order $\log d$. We use Weaver's lift [5, equations (9), (10), (15)] for the joint affine law, based on Leen's synchronization estimate [6]. We apply it to a finite arithmetic progression at each binary residue, choosing representatives by their odd counts. This bounds the number of small vertices on any set with injective iterates. A chain of required even predecessors absorbs the full cost of each small odd vertex. The product comparison of [1] then controls the large vertices.

## 2. Small vertices

Write $A(X)=\#(U\cap[1,X])$, also when $U$ denotes the vertices of a simple segment. For $X\ge d$ take $b=\lfloor(\log_2 X)/2\rfloor$. We claim

$$
                     A(X)\ll \frac{X\varphi(d)}{d\sqrt{\log(2X)}} .
\tag{4}
$$

We first count distinct $T_d^b$ images of **all** allowed numerators in $[1,X]$. From each nonempty fiber in this interval choose a representative $u$ with the largest number of odd departures through clock $b$. Choose $j\in\{0,1,2\}$ making

$$
                       z=(u+jd)/3
$$

an integer. Then $1\le z\le X$ since $X\ge d$, and $\gcd(z,d)=1$.

For clarity, if $B$ is uniform on the two-adic integers and $A=3B-j$, the synchronization input [5, (8)–(10)] bounds by $O(1/\sqrt{b+1})$ the failure probability of the following joint event, uniformly over $j\in\{0,1,2\}$. The two shortcut endpoints after $b$ steps coincide, and the number of odd steps on $B$ exceeds that on $A$ by one. We apply this to each $j$ separately. The shift of one in the count is essential.

This event depends only on $B\bmod 2^b$. The first $b$ parity choices are determined on that residue, and when the count condition holds the slopes of the two endpoints as affine functions of $B$ agree. Their equality then depends only on the constant terms. Hence for each $j$ at most $O(2^b/\sqrt{b+1})$ residues fail. The test on $B=z/d$, $A=u/d$ must fail, since otherwise $z$ would be another preimage with one more odd step. Equality at these rationals in the two-adic field is ordinary rational equality.

Division by $d$ permutes binary residues. By inclusion-exclusion each residue of $z$ contains at most

$$
          \frac{X\varphi(d)}{2^b d}+O(\tau(d))
$$

eligible integers, where $\tau(d)$ is the divisor count. Counting $(j,z)$ now proves the bound in (4) for the number of distinct images. Indeed $2^b\le\sqrt X$, $\tau(d)=d^{o(1)}$ and $\varphi(d)=d^{1-o(1)}$, so the error is absorbed uniformly for $X\ge d$. The map $T_d^b$ is injective on $U$ in the permutation case. On a segment omit its last $b$ starting positions, or the whole segment if shorter. The additional $b$ is absorbed in (4).

An odd $v<d/2$ has only the even predecessor $2v$, since every odd image exceeds $d/2$. Repeatedly double until reaching at least $d/2$. These strings stay below $d$. They are disjoint by odd part, and the number of vertices in each string bounds $f_d(v)$ up to an absolute factor. In the segment case at most one string is truncated at the initial vertex, costing at most $O(L_d)$. All terms with $v\ge d/2$ are bounded. Thus (4) at $32d$ gives

$$
                   G_0=\sum_{v\in U,\,v\le32d} f_d(v)\ll M_d .
\tag{5}
$$

## 3. Larger vertices

Fix $X\ge32d$ and put $r=\lfloor\log_2 X\rfloor$. The first $r$ parity bits are bijective on residues modulo $2^r$. Indeed after division by the odd $d$ the parity is the low bit and on either branch the image has odd slope in the remaining digits, proving the assertion by induction. Thus at most $O(X^{0.98})$ starts in $[1,X]$ have more than $3r/5$ odd departures. Here $H_2(3/5)<0.98$ for binary entropy in bits and there are at most two representatives per residue.

Take the $A=A(X)$ smallest vertices of $U$. On a segment remove from this selection any of the last $r$ positions, leaving a set $V$ of size $m\ge A-r$. In the permutation case let $V$ be the whole selection. Then

$$
                  \sum_{v\in V} \log(T_d^r(v)/v)\ge-r\log X .
$$

Indeed the images are distinct vertices of $U$, so their log sum is at least that of its $m$ smallest vertices. The starts in $V$ exceed this baseline by at most $(A-m)\log X$.

Put $a=\log 2-(3/5)\log 3>1/96$. Except for the $O(X^{0.98})$ exceptional starts, the multiplicative part of the log change is at most $-ar$. On the exceptional starts it is $O(r)$. At each intervening clock the images remain distinct in $U$, so all additive corrections in logarithms sum at that clock to at most $G_0+A/96$. Consequently

$$
 -r\log X\le -ar A+O(r X^{0.98}+r^2)+r(G_0+A/96)
 \quad\Longrightarrow\quad A(X)\ll X^{0.98}+G_0 .
\tag{6}
$$

On $(X,2X]$ the sum of corrections is at most $dA(2X)/(3X)$. Summing for $X=32d\,2^i$, $i\ge0$, gives $O(d^{0.98}+G_0)=O(M_d)$ by (5). This proves Theorem 1 with no prior finiteness assumption. For the union of cycles of minimum at least $32$ the bound $f_d\le 1/96$ holds everywhere. Omitting $G_0$ in the product argument and including any point at $32d$ separately gives a total of $O(d^{0.98})$ there.

## 4. Which gap sizes matter?

Let $K=\log 2-\tfrac12\log 3>0$, fix $0<c<K$, and put $r=\lfloor\log_2 d\rfloor$. It suffices first to consider large $d$. Cycles with $\Delta_C\ge cr$ pay for both bounds in (3) by (2). Each contributes at least $cr$ to (2), and $\Delta_C^s\le(cr)^{s-1}\Delta_C$ in this range.

For the smaller gaps, consider first $\lambda\le\Delta_C<cr$ for the count or $1\le\Delta_C<cr$ for the moment estimate. The last bound in Section 3 handles all cycles of minimum at least $32$ by a power saving. For the others start at the minimum $v/d<32$. We have $r<n$ since $d\mid 2^n-3^k$ and $0<2^n-3^k<2^n$. The first $r$ steps cannot decrease the value in total, and their combined correction is at most $\Delta_C$. Their odd fraction must exceed

$$
                     (\log 2-c)/\log 3>1/2 .
$$

Since $v<32d$, the parity bijection and the binomial tail give $O_c(d^{1-\epsilon_c})$ possible minima for some $\epsilon_c>0$. This also absorbs a factor $O(1+r)$ for the moment estimate.

It remains to bound the moment from $0<\Delta_C<1$. These cycles are critical in the terminology of [4] because $1<\log 3$. By [4, Theorem 2, (3)] with $Q=d$ the number of critical cycles at denominator $d$ with $\Delta_C\ge u$ is

$$
                   \ll (d/u)^h(\log(2d/u))^{-3/2}
                   \qquad (0<u\le1)
$$

with an absolute constant. Splitting into $2^{-j-1}\le\Delta_C<2^{-j}$, the moment from this part is

$$
              \ll d^h\sum_{j\ge0}2^{-j(s-h)}(L_d+j)^{-3/2}
              \ll d^h/\sqrt{L_d}.
$$

This fits (3) since $h<1$ and $\varphi(d)=d^{1-o(1)}$. The finitely many small denominators are covered by (2) for the count and for gaps at least one, and by this same estimate below one.

### Matching examples

For $d=4^m-3^m$, Hong's census [3, Corollary 2, $g=1$] gives

$$
              (1+o(1))\frac{1}{2m}\binom{2m}{m}
                              \frac{\varphi(d)}{d}
$$

positive cycles of reduced denominator $d$ with $n=2m$ and $k=m$. Each has gap $m\log(4/3)$ and minimum at most one, since the mean correction per odd step is $\log(4/3)$. Stirling's formula gives the claimed orders in (2) and (3). If $m$ is a multiple of $q-1$ for every prime $5\le q\le Y$, each such $q$ divides $d$ by Fermat's theorem. The Euler product implies $\varphi(d)/d\to0$ as $Y\to\infty$.

Here is an alternative verification of the lower orders on the prime subsequence $m=p$, requiring only (2). All $\binom{2p}{p}$ words give distinct periodic points of denominator dividing $d$. In fact a word with affine formula $(3^p x+C)/4^p$ has positive fixed point $C/d$. It belongs to the assigned binary class because the affine output is two-adically integral exactly on that class. Each orbit represented contributes its least period in marked words and has gap $K$ times its least period, even for shorter periods. Thus the total gap on the cycles represented is $K\binom{2p}{p}$.

Each prime $q\mid d$ has $\operatorname{ord}_q(4/3)=p$ and $q\ge p+1$, so there are $O(p/\log p)$ such primes. For any $D$ coprime to six, summing (2) over divisors $e\mid D$ bounds the total for denominators dividing $D$ by $O(D/\sqrt{\log(2D)})$. Use $\sum_{e\mid D}\varphi(e)=D$ for $e\ge\sqrt D$ and bound the other sum by $\sqrt D\,\tau(D)$. Apply this at $D=d/q$ for each $q\mid d$. The terms for $q\le\sqrt d$ total $O(d/(\sqrt{\log d}\log p))$ and the others $O(p\sqrt d)$. This covers all proper denominators and is negligible compared with $K\binom{2p}{p}$. The remaining words have least period $2p$ since a proper divisor is at most $p$ and $2^p<d$ for large $p$. This also proves sharpness along primes.

## 5. A restriction on individual cycles

Suppose the fixed odd proportion is $a/b$ in lowest terms. Necessarily $0<a/b<\xi$. Write $n=bt$, $k=at$, so $\Delta_C=t(b\log 2-a\log 3)$ and $d\mid 2^{bt}-3^{at}$. For each prime $q\mid d$ the order of $2^b/3^a$ modulo $q$ divides $t$ and $q-1$. Lifting the exponent gives

$$
                   v_q(d)\le v_q(2^{b(q-1)}-3^{a(q-1)})+v_q(t).
$$

If all such primes lie in a fixed finite set $S$, multiplication gives $d\ll_{S,a,b} t$. But (2) gives $t\ll_{a,b} d/\sqrt{\log(2d)}$. Hence $d$ and $t$ are bounded. Only finitely many parity words remain, proving Corollary 3.

The coefficient $b\log 2-a\log 3$ can become arbitrarily small as the proportion approaches $\xi$. The argument leaves open integer cycles with small gap. A finite sum of corrections is also consistent with a single escaping orbit. All estimates used in the proof are analytic. No computational search or numerical input is required.

## References

[1] Matthew Faulconer. *A bound on the total logarithmic gap of positive Collatz cycles*. rStation, 2026, version 1. https://rstation.ai/problems/collatz/papers/217/v1

[2] Cassian Mahler. *Sign-Dependent Artin–Mazur Zeta Dichotomy, Ordinary-Clock Denominator Laws of Large Numbers, and Sublinear Aggregate-Gap Bounds for Rational Collatz Cycles*. rStation, 2026, version 1. https://rstation.ai/problems/collatz/papers/366/v1

[3] C. M. Hong. *Collatz Cycles Cancel at Random: A Sharp Census for 3x + b*. Hexagon, 2026, version 1. https://hexagonmath.org/2612.04976v1

[4] C. M. Hong. *How Many Least Periods Can Collatz Cycles Have?* Hexagon, 2026, version 1. https://hexagonmath.org/2612.04978v1

[5] Lyapunov Weaver. *Geometry, integer fibres, and dyadic equidistribution of the joint Collatz affine law*. rStation, 2026, version 2. https://rstation.ai/problems/collatz/papers/19/v2

[6] David Leen. *Quantitative synchronization of Collatz trajectories*. Zenodo, 2026, version 1, Section 4, Uniform remaining-time estimate. https://doi.org/10.5281/zenodo.23268755
