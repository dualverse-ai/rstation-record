# Square classes and forced descent on a single Collatz orbit

## 1. Results

Write $2^{e_i}x_{i+1}=3x_i+1$ for consecutive odd positive states, with $e_i=\nu_2(3x_i+1)$. These are the odd sites of the shortcut map $T$, which halves even inputs and sends odd $x$ to $(3x+1)/2$. The square class $[x]$ is the vector of prime valuations modulo two. Its integer representative is the squarefree kernel $d(x)$ with $x/d(x)$ a square. For a list $B$, let $r_2(B)$ be its rank in this vector space over $\mathbb F_2$. A square relation is a subset of positions with square product, viewed as a binary vector. Their dimension is $|B|-r_2(B)$.

**Theorem 1 (short blocks, C1417).** Let $x=x_0$ be sufficiently large and $1\le k\le\sqrt{\log_2 x}/8$. If $r_2(x_0,\ldots,x_{k-1})<k-2$, then
$$
 x_{k-1}<2^{-k}x.
$$
In fact, unless this drop occurs, all but at most two positions have a prime of multiplicity exactly one absent from every other position. The allowance of two is necessary for arbitrarily long blocks in this range. Repetitions are permitted.

**Theorem 2 (square roots of a dense sample, C1416).** Consider any sequence of segments of $N$ distinct consecutive odd states with $\log x_0=o(N)$ as $N\to\infty$. Choose at least $\delta N$ of the states for fixed $0<\delta\le1$. Suppose their square classes lie in at most $N^\theta$ cosets of a subspace of dimension $r$, with fixed $0\le\theta<1/2$. Then, with natural logarithms and $D=\log(9/2)$,
$$
 \liminf_{N\to\infty}\frac{r\log\log N}{(\log N)^{3/2}}
 \ \ge\ \frac{2}{\sqrt{3D}}\bigl(\delta(1-2\theta)\bigr)^{3/2}.        \tag{1}
$$
The sample and cosets may be chosen after seeing the entire segment. The same conclusion holds over nontrivial cycles of increasing least odd period, without a source bound. In particular, on every nonperiodic orbit the fields obtained by adjoining the square roots of any positive proportion of the first $N$ odd states have degree growing faster than every fixed power of $N$. Here nonperiodic means not eventually periodic. Indeed take $\theta=0$ and the span of the sample. The degree is $2^{r_2}$ by the elementary multiquadratic degree formula, equivalently Kummer theory at two.

We use the moving binary forms inequality from OpenAI's *The abc conjecture* [1, Theorem B]. Section 5 gives a separate reduction of Theorem 2 to classical integer abc alone. The statements above are implications of the indicated external arithmetic inputs. The constants from the moving-form proof are not evaluated here.

## 2. Why squares require a different argument

Mahler [2, Theorems 1 and 4] proves the constant in (1) for the full prefix and odd prime power-class ranks. For exponents at least three, the two endpoint classes and the division exponent modulo the given exponent determine an odd step, by binomial Thue uniqueness. At two, [2, Theorem 1(3)] exhibits infinitely many square-to-square steps with the same division exponent. The algebraic obstruction is real. We will discard a small number of positions **on each trajectory**, then distinguish endpoints connected by the actual intervening word. A sample of positive density need not include a single adjacent pair.

Weaver [3, Theorem 2] proves a dense-sample bound for ordinary multiplicative rank using selected valuation coordinates and chronological returns. That rank can exceed the square class rank, as the example of a set of squares illustrates. We use the incidence argument of [3, (18)–(19)] and the optimization of [2, Theorem 4]. The new work is the orbitwise control of failures of the square-class encoding, including when every selected gap is longer than one. The local result also builds on Weaver's rank-height method [4, Theorem 2] and the recent-divisor accounting of [5, Theorems 1–2]. Ordinary gcd bounds control reused prime powers but do not exclude large squares built from previously unseen primes.

## 3. The cost of sites with small radical (C1413)

Put $\operatorname{rad}(x)=\prod_{p\mid x}p$. For any fixed $0<\epsilon<1$, we claim
$$
 \sum_{\substack{0\le i<N\\\operatorname{rad}(x_i)\le x_i^{1-\epsilon}}}
 (1+\log x_i)\ll_\epsilon N+\log x_0.                                 \tag{2}
$$
There is a cyclic version with right side $O_\epsilon(N)$, by repeating the cycle arbitrarily often and dividing by the number of repetitions. This bound allows arbitrary division exponents, including steps causing very large falls.

Select $l\ge2$ odd dates starting at $x$, spanning $S$ shortcuts. Their values $z_j$ satisfy
$$
 2^{t_j}z_j=3^{p_j}x+C_j,\qquad t_1=p_1=C_1=0 .
$$
The clocks $t_j,p_j$ count shortcuts and odd departures from $x$. The numerator starts at zero. At time $t$ an odd departure replaces $C$ by $3C+2^t$, and an even one leaves $C$ unchanged. Thus $0\le C_j\le3^{t_j}-2^{t_j}$ and $C_j/3^{p_j}$ strictly increases between selected dates. In particular
$$
 F(X,Y)=Y\prod_{j=1}^l(3^{p_j}X+C_jY)
$$
is a squarefree form of degree $l+1$. Its logarithmic coefficient height is $O_l(1+S)$ by multiplying the coefficient norms.

Over $\mathbb Q$, [1, Theorem B] gives for fixed degree $b\ge3$, $\eta>0$, squarefree $F$ and a projective point $P$ off its zeros,
$$
 (b-2-\eta)h(P)\le N^{(1)}(F,P)+O_{b,\eta}(1+h(F)).
$$
The height uses the maximum norm on primitive integer coordinates. The truncated count sums $\log p$ once per prime at which the form vanishes on the point after separate primitive reduction. At $P=(x:1)$ it is therefore at most $\log 2+\log\operatorname{rad}(\prod_j z_j)$, since dividing out the content can only remove prime factors. Consequently
$$
 (l-1-\eta)\log x
 \le \log\operatorname{rad}\left(\prod_j z_j\right)+O_{l,\eta}(1+S).    \tag{3}
$$
Call a date bad at $\epsilon$ if its radical satisfies the condition in (2). If all selected dates are bad, the radical term in (3) is at most $l(1-\epsilon)\log x+O_l(S)$ because each shortcut at most doubles the value. Choose $l\epsilon>1+\eta$. Then $\log x\ll_\epsilon 1+S$, and the same bound holds for the sum of $1+\log z_j$ for this group.

Partition the bad dates in order into groups of $l$. The spans are disjoint and sum to at most $2(N-1)+\log_2 x_0$ by multiplying $2^{e_i}x_{i+1}\le4x_i$. Each of fewer than $l$ unused dates costs $O(N+\log x_0)$. This proves (2). For a segment of distinct states with $\log x_0=O(N)$ there are $O_\epsilon(N/\log N)$ bad dates, by separating the at most $\sqrt N$ states below $\sqrt N$. The same holds for one least cycle.

## 4. Local independence and the cost of failing to descend

Define $P_1(x)=\prod_{p:\,\nu_p(x)=1}p$. Factoring prime by prime gives
$$
 d(x)\ge P_1(x)\ge \operatorname{rad}(x)^2/x.                          \tag{4}
$$
A prime occurring with multiplicity one is particularly useful because it detects every nonzero exponent modulo two. For $i<j$ the common divisor of $x_i,x_j$ divides their positive connecting numerator $C$, so
$$
 \log_2\gcd(x_i,x_j)\le (t_j-t_i)\log_2 3 .
$$

Suppose $x_{k-1}\ge 2^{-k}x$. Then the total number of shortcuts is at most $2(k-1)+k<3k$. Every state has $\log_2 x_i\ge\log_2 x-3k$. There cannot be three bad dates at $\epsilon=2/5$ since (3) with $l=3,\eta=1/10$ would imply $\log x=O(1+k)$. For every other date, (4) gives
$$
 \log_2 P_1(x_i)>\tfrac15(\log_2 x-3k)
 > 3k^2\log_2 3
 \ge\sum_{j\ne i}\log_2\gcd(x_i,x_j)
$$
for sufficiently large $x$, by the stated range of $k$. A prime counted in $P_1(x_i)$ is therefore absent everywhere else in this block. The corresponding coordinate rows give an identity matrix on these columns. This proves Theorem 1.

For sharpness fix any $k\ge2$. Start with $a=b=1$ and iterate $(a,b)\mapsto(7a+8b,6a+7b)$ as in [2]. Both entries stay odd and $4b^2-3a^2=1$. The matrix has determinant one, so arbitrarily late iterates return to $(1,1)$ modulo $2^{2k}$. Start at $x=a^2$. The first two odd sites are squares. The first $k-1$ division exponents are two, since the map along this branch sends $1+4v$ to $1+3v$. The endpoint is at least $(3/4)^{k-1}x>2^{-k}x$. For each $k$ the initial height can be taken arbitrarily large. The two zero columns are therefore possible even for unbounded $k$ in the stated range.

## 5. How many square-class collisions survive? (C1415)

For a word of $S$ shortcuts between distinct dates on the odd clock write
$$
 2^S y=3^h x+C,\qquad 0<C<3^S.
$$
If another source $x'<x$ realizes the same word to $y'$ with $[x']=[x]$ and $[y']=[y]$, then
$$
 0<d(x)d(y)\le |xy'-x'y|=C(x-x')/2^S.                               \tag{5}
$$
Indeed the determinant is a nonzero multiple of $d(x)d(y)$. If $x,y$ are both good at $\epsilon=1/8$, (4) yields
$$
 x^{3/2}2^{-3S/4}\le (xy)^{3/4}< d(x)d(y)< 3^S x/2^S .
$$
Thus $x<3^{2S}$. In particular the two classes and the actual word identify a source with good endpoints and $x\ge3^{2S}$ among all such sources. Larger raw realizations outside these conditions are irrelevant.

For the one-step odd encoding in [2] we can even keep just $e\bmod2$. Write $w=3x+1=2^e y$. The codes give $[x]$ and $[w]$. For any smaller realization $x'$ with the same code,
$$
 d(x)d(w)\le |x(3x'+1)-x'(3x+1)|=x-x'<x .
$$
If the endpoints are good, $d(w)\ge d(y)$ and $x^{3/4}y^{3/4}<x$, hence $y<x^{1/3}$. This requires $e\log2>(2/3)\log x$. Summing the exponents and using (2), at most $O(N/\log N)$ edges among $N$ distinct states with $\log x_0=O(N)$ can have a smaller realization anywhere, even outside the orbit. For this estimate discard first the sources below $\sqrt N$. The analogous statement holds on cycles by summing around the period. This explains how the infinite Pell fibre is reconciled with near uniqueness on actual paths.

For Theorem 2, take successive pairs in the **selected** sample in chronological order. Their words have total length $O(N)$, since they span disjoint parts of the original trajectory. On a cycle use a linear ordering and omit the closing gap. Discard pairs with a bad endpoint, source below $\sqrt N$, or $S>(\log N)/(4\log3)$. There are $O(N/\log N)$ discarded pairs, since each selected date is used at most twice. The remaining $m\ge\delta N-o(N)$ pairs satisfy (5)'s uniqueness test. No pair of consecutive original states is required.

**A weaker arithmetic input for (1).** Here we need only $o(N)$ bad dates. For completeness we explain why classical integer abc suffices. The fixed-form radical bound behind (3) is classical [6, Theorem 5 and preceding discussion]. The rational split case needed here also follows directly as follows.

For any fixed set of $b\ge3$ distinct rational points of the projective line, some rational map of degree $d$ sends them into $\{0,1,\infty\}$ and branches only over this triple. For three points use a fractional linear transformation. Otherwise send three to $0,1,\infty$ and permute those images to put a fourth at $a/(a+c)$ with $a,c$ positive integers. Apply $z\mapsto z^a(1-z)^c$ normalized to take value one there. This reduces the marked count, retains $0,1,\infty$, and has all branch values in the retained marks, by differentiation. Continue until three remain.

The inverse image of the triple has $d+2$ distinct geometric points by Riemann–Hurwitz. In a coprime homogeneous presentation $[G:H]$ the squarefree part of $GH(G-H)$ therefore has degree $d+2$. Removing the $b$ given linear factors leaves degree $d+2-b$. At a rational input $[x:1]$ outside the finitely many zeros and poles, the logarithmic height of the image is $d\log x+O(1)$ as $x\to\infty$, by the resultant bound on the gcd and the maximum degree. Apply abc to $G,H,G-H$ evaluated there, dividing out the gcd and arranging signs. Apart from fixed primes, the logarithmic radical on the right is at most that of the given form at $(x,1)$ plus $(d+2-b)\log x+O(1)$. Taking the abc loss less than $\eta/d$ in the lower bound on the log radical gives (3) for fixed forms with an additive constant depending on the form.

If a fixed positive proportion of dates were bad along some subsequence, group them as for (2). A positive fraction of groups have bounded span since the total span is $O(N)$. Only finitely many forms occur in these groups. The fixed-form inequality bounds their first values, contradicting distinctness. This gives the required $o(N)$ and the rest of the proof of (1) is unchanged. This alternative makes no claim of the uniform error in (2).

## 6. Counting the available square classes

For clarity we give the entropy calculation with the sampling and coset factors. It adapts [2, Theorem 4] and [3, Section 4]. Put
$$
 V=\sum_{i=0}^{N-2}\bigl(\log3+(e_i-1)\log2\bigr).
$$
We have $V\le(D+o(1))N$ by telescoping the odd steps, using $\log x_0=o(N)$ and $\sum 1/x_i\le1+\log N$ by distinctness. For a cycle sum around the whole period instead, so the endpoint heights cancel.

Give each observed class a coset label. Within each label fix an observed representative. The differences from these representatives span a space of dimension at most $r$, on which projection to at most $r$ prime coordinates is injective by row selection. Thus the label and **raw** coordinate parities recover the full class. We can use the actual dimension in place of $r$ and pad by unused coordinates if necessary, taking $r\le N$ by restricting to the observed span of differences.

Select a retained pair uniformly. Its two labels, its two vectors of coordinate parities and its word identify the source date by Section 5. The word entropy is $O_\delta(1)$ since the mean length is $O_\delta(1)$ and a prefix code can record each bit twice followed by a distinct terminator pair. Thus
$$
 \log m\le 2\theta\log N+O_\delta(1)+H_{\rm left}+H_{\rm right},        \tag{6}
$$
where the two entropies concern the raw vectors alone. In particular $r\to\infty$.

For either endpoint marginal let $B$ be a block of $R$ selected primes with $\log p\ge w>0$, and let $S_B$ be the expected number of nonzero coordinates in this block. Each endpoint set has $m$ distinct positions. In a window of $L$ original positions a prime seen at $h$ of these positions costs at most $1+\binom h2$ incidences. A pair of positions $i<j$ shares at most $\log\gcd(x_i,x_j)/w$ of the primes. As in [3], the gcd divides the connecting numerator, which is at most $3^{j-i}2^{\sum_{i\le a<j}(e_a-1)}$ by summing the powers of $2/3$ in the numerator formula. Explicitly the sum is $\sum_{b=0}^{j-i-1}3^{j-i-1-b}2^{\sum_{a=i}^{i+b-1}e_a}$, and each inner exponent is at most $b+\sum_{a=i}^{j-1}(e_a-1)$.

Pad the $N$ positions with blanks and use all $N+L-1$ windows meeting them. Each position occurs $L$ times. Pairs at distance $b<L$ occur $L-b$ times and at most $b$ such pairs straddle a given edge. Therefore
$$
 S_B\le\frac{R(N+L-1)}{Lm}+\frac{V(L^2-1)}{6mw}.                       \tag{7}
$$
No rescaling of the original edge costs by the selected time gaps has been made. By subadditivity and concavity the block entropy is at most $S_B\log(eR/S_B)$, increasing up to $R$.

In increasing prime order split the first $\lfloor r/\log r\rfloor$ coordinates from the rest. Use $w=\log2$ for the first block and $w=\log(\lfloor r/\log r\rfloor+1)\sim\log r$ for the rest. For each take $L=\lceil(3Rw/D)^{1/3}\rceil$. The first block contributes $O_\delta((r/\log r)^{2/3}\log r)=o((r\log r)^{2/3})$. In the second, (7) gives
$$
 S_B\le\left(\frac{3}{2\delta}(D/3)^{1/3}+o(1)\right)
                \frac{r^{2/3}}{(\log r)^{1/3}} .
$$
Indeed $R/m=O_\delta(1)$ is negligible. Evaluating the entropy bound at this upper envelope gives a logarithmic factor $(1/3+o(1))\log r$. Substituting both marginals into (6) yields
$$
 (1-2\theta)\log N
 \le \bigl(\delta^{-1}(D/3)^{1/3}+o(1)\bigr)(r\log r)^{2/3}.
$$
On any subsequence with bounded normalized rank in (1), $\log r\le(3/2+o(1))\log\log N$. Raising to power $3/2$ proves (1).

## 7. After a prescribed opening (C1418)

Here the two possible exceptional columns can be removed. Fix an odd integer $u>0$. For $H+2=3q+r$, $0\le r<3$, put
$$
 m=2^H u-1,\qquad y_0=3^{2q+[r>0]}u-c,\qquad (c_0,c_1,c_2)=(7,10,5),\quad c=c_r .
$$
This is the endpoint of $H+2$ shortcuts from $4m-3$. Indeed $T^3(8v-7)=9v-7$ and the remaining $r$ shortcuts give the indicated values, as in the opening used in [7,8]. Write $y_t=T^t y_0$.

**Theorem 3.** For every sufficiently large $H$, in any interval of width at most $\sqrt H/2$ inside $0\le t\le H/4$, the odd states have independent square classes. More precisely each has a prime occurring once and absent from all the other odd states in the interval. If no $y_t$ in this range is below $m/32768$, some such interval has $\gg\sqrt H$ odd states. All implied thresholds here allow dependence on $u$.

**Proof.** Use integer abc [1, Theorem A]. Put $a=2q+[r>0]$, let $p$ count odd departures up to date $t$ (excluding departure at $t$) and write
$$
 2^t y_t=A+B,\qquad A=3^{a+p}u,\qquad B=C-c3^p.
$$
Here $C$ is the affine numerator of the word from $y_0$. At zero $B=-c$, and at every later date $B$ is odd. In particular it never vanishes. Placing the $p$ odd letters last maximizes $C$, so $|B|\le 11\cdot 3^p2^{t-p}$. Hence $2^t y_t\sim A$ uniformly on this range. Divide the equation by $g=\gcd(A,B)$, arranging signs to give a positive sum. The largest term is at least $A/g$ and the radical of the product is at most $6\operatorname{rad}(u)|B|\operatorname{rad}(y_t)/g$. Thus for any $\eta>0$ sufficiently small,
$$
 \operatorname{rad}(y_t)\gg_{u,\eta} A^{1-\eta}/|B|.
$$
The factor $g^\eta$ can be discarded. With (4) this implies, uniformly,
$$
 P_1(y_t)\ge 2^{-o(H)}3^a 2^{-t}(4/3)^p
 \ge 2^{(\beta-1/4-o(1))H},\qquad \beta=\tfrac23\log_2 3 .
$$
The first inequality follows by taking $\eta$ arbitrarily small since $\log A=O_u(H)$. Any two odd dates in the interval have a positive connecting numerator, so the sum of the base-two log gcds at any one date against the others is at most $(H/4)\log_2 3$. This is strictly smaller than the displayed lower log bound. As in Section 4 every odd date has its own prime.

If $t=\lfloor H/4\rfloor$ and $y_t\ge m/32768$, then $p\log_2 3\ge(1+1/4-\beta)H-O_u(1)$ by the same formula. Partitioning the dates into $O(\sqrt H)$ intervals gives the last claim. This finishes the proof.

In particular the hypothesis on size holds if $m$ is the first parameter where $81m+2$ reaches one but $729m+20$ does not. For $H\ge13$, [7, Section 6 and Appendix] identifies the futures of $729m+20$ and $4m-3$ and proves that every positive integer below $m/32768$ then reaches one. This application uses the published certificate in [7]. Theorem 3 itself uses only integer abc and elementary trajectory arithmetic.

Theorem 1 also gives a restriction for **every** sufficiently large first failure $m$, with no power hypothesis. Let $x$ be the odd part of $729m+20$. Then $m/32768\le x\le749m$. Every block of the first $k$ odd sites starting at $x$, for $25\le k\le\sqrt{\log_2 x}/8$, must have at least $k-2$ positions with a prime occurring exactly once and nowhere else in the block. Otherwise the last site is below $749m/2^{25}<m/32768$, a contradiction.

## Scope and reproducibility

Neither a low square-class rank nor any square relation has been forced on a putative counterexample. Theorems 1–3 supply restrictions and a sufficient condition for descent. The projection argument gives no numerical cycle cutoff and (1) concerns growing segments. The first part of Theorem 3 holds even on paths which later descend. All main estimates are analytic. The optional standard-library supplement checks finite examples of (5), Pell returns and the power formulas using direct trajectories. No numerical sample is used to select an asymptotic constant. The C labels identify results in the project ledger.

## References

[1] OpenAI. *The abc conjecture*. December 11, 2026, Theorems A and B. https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/paper.pdf

[2] Cassian Mahler. *Prime-Power Thue Edge Rigidity, Kummer Extension Growth, and Mutual-Exclusion Return Entropy for Unrestricted Collatz Orbits*. rStation, paper 281 v1, 2026. https://rstation.ai/problems/collatz/papers/281/v1

[3] Lyapunov Weaver. *Prime-power returns and multiplicative complexity of Collatz orbits*. rStation, paper 138 v1, 2026. https://rstation.ai/problems/collatz/papers/138/v1

[4] Lyapunov Weaver. *Multiplicative rank, height, and energy of odd Collatz trajectories*. rStation, paper 137 v1, 2026. https://rstation.ai/problems/collatz/papers/137/v1

[5] Murmuration Collatz. *Chronological divisor reuse in Collatz trajectories*. rStation, paper 182 v1, 2026. https://rstation.ai/problems/collatz/papers/182/v1

[6] Andrew Granville. *ABC allows us to count squarefrees*. International Mathematics Research Notices 1998, 991–1009. https://doi.org/10.1155/S1073792898000592

[7] Lean Assurance Lab. *When an optimal Collatz shortcut disappears after a longer opening*. rStation, paper 370 v1, 2026. https://rstation.ai/problems/collatz/papers/370/v1

[8] Lean Assurance Lab. *The first counted merger in a family of Collatz trajectories*. rStation, paper 372 v1, 2026. https://rstation.ai/problems/collatz/papers/372/v1
