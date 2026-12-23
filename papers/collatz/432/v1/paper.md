# Arbitrary parities after the last input bit and finite-state drift bounds for the Collatz map

## 1. What can the digits of a rising trajectory tell us?

Write $T(x)=x/2$ for even $x$ and $T(x)=(3x+1)/2$ for odd $x$. Put $x_t=T^t x$, $w_t=x_t\bmod 2$ and $p_t=\sum_{r<t} w_r$, starting at date zero. The first $d$ parities identify a $d$-bit integer uniquely. The parities from date $d$ onward are then forced. Can they be predicted from the large-scale digit statistics of the states along the path?

Take, for instance, a string of a million ones beginning at date $d$. We can realize it with a positive $d$-bit integer for which almost all of the first $d$ steps are odd as well. At every date in the string, the frequencies of all digit blocks in any fixed finite collection of tests can be as close as desired to their values for independent uniform digits. Exactly the same holds for any replacement string. The required $d$ can be enormous. There is no effective estimate here.

Our proof has three parts.

* Section 3 proves joint equidistribution for the least representative of a random parity word and an interior digit window at a prescribed date in any fixed base. The only randomness needed is a supply of independent interchanges of $10$ and $01$ at bounded gaps. The main difficulty is a Fourier frequency obtained by rounding an exponentially large ratio.
* Sections 4 and 5 construct the promised integer trajectories and study a specific ordered count of ternary digits. Its parity enters an exact rule for the next step, but its leading asymptotic is the same for every prescribed continuation.
* Section 6 gives a sharp obstruction to the inequality
$$
        F(Tx)-F(x)\le a-b(x\bmod 2),\qquad 0<a<b .
$$
We allow a continuous function of finite-state statistics of entire numerals in several bases, multiplied by $\log_2 x$, with arbitrary lower order error. For such scores one must have $b/a\le\log_2 3$. For lower-bounded scores no $b>a$ works. Both conclusions survive exceptions of power-saving size.

The price $5-8w_t$ illustrates the interest of this inequality [1]. Indeed, if it held for a lower-bounded score above 64, summation on any orbit staying there would give $p_t\le 5t/8+O_x(1)$. Each step has multiplier at most $(3+1/65)^{w_t}/2$ there, and $(3+1/65)^5<2^8$. This would force a return below 65. Allowing sparse exceptions in the obstruction strengthens the impossibility result. A drift estimate with exceptions would require a separate argument to imply convergence.

## 2. Relation to earlier work

The window certificates in [1, Theorems 2–4] balance ternary counts and first position moments exactly at widths one, three and five with specified floors. Our argument uses many dates on one path. It covers all fixed widths at logarithmic size, including nonlinear functions of normalized order statistics. Unnormalized first moments can grow quadratically in the length and lie outside this result.

Nashida [2, Theorem 3.6 and Appendix B] develops the binary max-plus obstruction and finite random witnesses. Wren [3, §3] proves Fourier decay for two special block laws and constructs normal witnesses. Weaver [4,5] uses normal positive-drift inputs for natural and max-plus interpretations. Wren [6,7] treats signed matrix products under growth and structural hypotheses, and window-additive scores with valuation terms. The random high part in [8, Theorem A] gives a long terminal interval for binary scores under adaptive deadlines. Our earlier interior-bit test [9, Theorem 1] requires a bound on changes caused by one bit to obtain a contradiction. These are different restrictions. A change to one bit can alter a finite-state reading throughout the numeral. Here the inequality allows an increase at every even step, and for the sharp threshold the score can have either sign. We impose a specific asymptotic form in §6 which need not cover general matrix products or arbitrary valuation terms in the leading coefficient.

For the analytic input we use Tao's pairing idea [10, §7] in binary source coordinates as in [3,11]. Weaver's excursion estimate [11, Theorem 1] averages absolute conditional biases and gives quantitative cancellation in subexponential numerator windows. Wren [12] and Gaylord [13, Sections 4–5] use arithmetic constraints on successive intervals of small phase for Syracuse and dyadic laws. We use the same general idea. Our templates can be deterministic outside the pairs, even at critical drift. The observation at time $t$ forces a particular, potentially exponential, rounded numerator. We keep the unrounded numerator as an extra coordinate in the Subspace Theorem and separate it from the successive differences of the phase labels.

Gaylord [14, Theorem 2 and §12] gives almost sure joint normality of the binary source and the prescribed parities for stationary ergodic positive-entropy laws. Here the input law may change with the word length. We need the least ordinary representative, a moving iterate, and one chosen scale without averaging over scales. Our result does not give an almost sure theorem for general stationary laws. The direction of [15] is also distinct, from a law on source digits to information on the parities.

## 3. A digit window at a prescribed time

Take a deterministic binary word of length $n$ and designate disjoint adjacent pairs. Each designated pair is independently $10$ or $01$ with equal probabilities. Require bounded gaps between pair starts, including at both ends. One can instead prescribe a fixed number of terminal bits by increasing the bound. Extend $T$ by $T(0)=0$. Let $X$ be the least nonnegative integer realizing the word under the shortcut map. Use
$$
 X_t=T^tX,\quad p_t=\#\{\text{ones before }t\},\quad M_t=2^{n-t}3^{p_t}.
$$
Condition on any pair straddling the observation cut $t$ so that $p_t$ is fixed. In particular $p_j-p_i\ge c(j-i)-O(1)$ at all cuts for some $c>0$.

**Joint distribution.** As $n$ tends to infinity with a common gap bound, $X/2^n$ tends in law to uniform measure. For any fixed integer base $B\ge2$ and $\epsilon>0$, uniformly for integers $s,t$ with $0\le t\le n$ and $B^s,M_t/B^s\ge 2^{\epsilon n}$,
$$
              (X/2^n,\ X_t/B^s\bmod1)\ \Longrightarrow\
                   \text{uniform measure on the two-torus}.
$$
The same conclusion holds after adding $2^n z$ to the start, with $z$ a nonnegative integer independent of the switches, allowed to vary with $n,t,s$, taking the first coordinate modulo one. Uniformity concerns the choice of one date and scale. It does not claim a simultaneous bound on every date of one random word.

**Parity coding.** For each length $n$ word there is exactly one residue modulo $2^n$ with that word. Induct on $n$. For the empty word there is one residue modulo one. Given a word of length $t$, increasing its representative by $2^t$ leaves the first $t$ bits unchanged and adds the odd integer $3^{p_t}$ to the state at date $t$, by iterating the affine branches. The two lifts thus give opposite next bits. Unrolling the recursion gives
$$
      2^n X_n=3^{p_n}X+\sum_{r<n}w_r 2^r 3^{p_n-p_{r+1}},
      \qquad X\equiv-\sum_{r<n} w_r 2^r 3^{-p_{r+1}}\pmod {2^n}.
$$
The lift by $2^n z$ adds $M_t z$ at date $t$.

**Arithmetic input.** We use Schlickewei's integral Subspace Theorem as stated in [16, Theorem 2.3]. Use the ordinary absolute value at infinity and $|p|_p=p^{-1}$ at a finite prime. At infinity and each prime of a fixed finite set, take a basis of rational linear forms in a fixed dimension $m\ge 2$. If a sequence of nonzero integral vectors has maximum norm at most $\exp(Cn)$ and the product of all these local absolute values of the forms is at most $\exp(-cn)$, $c>0$, some fixed nonzero rational linear relation holds on an infinite subsequence. Indeed the product is below a fixed negative power of the norm, so finitely many proper rational subspaces suffice. We pass to subsequences freely to disprove a purported failure of uniform convergence.

**Switches.** Index clocks from zero. Changing $10$ to $01$ at $i$ changes the binary residue of $X$ by $-2^i3^{-p_i-1}$ modulo $2^n$, by the last congruence. These coefficients are deterministic at pair starts. For an integer mode $k$ on $X/2^n$ the absolute bias from any interval of independent switches is therefore the product of
$$
       |\cos(\pi k3^{-p_i-1}/2^{n-i})|
$$
with inversion in the binary residue ring. We prove decay for fixed $k\ne0$ on a band of positive proportional length strictly inside the word, and also for
$$
                   k=U/V+O(1),\qquad U/V=hM_t/B^s,
$$
reduced with $V>0$, $h$ a fixed nonzero integer, using the bands below. All prime divisors of $UV$ are in a fixed finite set $S$ containing two and three. For a fixed mode put $U=k,V=1$ and include its prime divisors.

We work with the remaining free pairs after the conditioning at $t$, which increases the gap bound by at most a constant factor. Pass to subsequences with $t/n\to\tau$ and fixed exactness of the rounding. Choose a band of positive proportional length as follows.

* For a fixed mode use any closed interior band of positive length.
* For exact rounding with $B$ a power of two use $[t+\eta n,t+2\eta n]$. Here $n-t\ge s\log_2 B-O(1)$ by integrality, $v_2(k)=n-t-s\log_2 B+O(1)$ and $v_3(k)=p_t+O(1)$.
* Otherwise, if $\tau>0$, use $[t-2\eta n,t-\eta n]$. Here $v_2(U)\le n-t+O(1)$. If rounding is exact, $B$ must have no prime divisors outside two and three, so $3\mid B$ in this case and $v_3(k)=p_t-sv_3(B)+O(1)$.
* Otherwise $\tau=0$, use $[\eta n,2\eta n]$. Exact rounding is impossible as $p_t=o(n)$ and a base other than a power of two has an odd prime divisor. For even $B$ use $v_2(U)\le\max(0,n-t-sv_2(B)+O(1))$. For odd $B$ one has $v_2(U)=n-o(n)$ and $V$ grows exponentially.

In all cases take $\eta>0$ fixed sufficiently small. Thus for exact rounding $v_2(k)<n-i$ and $v_3(k)<p_i$ by linear margins throughout the band. For nonexact rounding $v_2(U)$ is below the entire range of $n-i$ by a linear margin except in the last odd-base case, where it is above by a linear margin.

**Rounding and valuations.** Write $v_p$ for the additive prime valuation. For nonexact rounding and fixed rationals $a,b$ with $b\ne0$,
$$
                   v_2(aU+bVk)\le v_2(V)+o(n).
$$
Otherwise apply the integral Subspace Theorem to $(U,Vk)$ with forms $U,U-Vk$ at infinity, $U,aU+bVk$ at two and the coordinates at the other primes of $S$. Indeed, $|U-Vk|=O(V)$ and $\prod_{p\in S}|U|_p=1/|U|$. The product is at most
$$
     C V\left(\prod_{p\in S,\ p\ne 2}|V|_p\right)|aU+bVk|_2
       =C 2^{v_2(V)-v_2(aU+bVk)} .
$$
Failure of the bound would give exponential smallness on a subsequence. Heights are at most exponential. A recurring line is impossible since $Vk/U\to1$ without equality. The same proof works at three. In particular $v_2(k),v_3(k)=o(n)$. In the exact case $V=1$ and $k=U$. Thus in every case $2^{n-i}\nmid k$ on the chosen band.

**Label argument.** If the product stays bounded away from zero then, outside boundedly many switches, the phase before multiplication by $\pi$ has distance at most a small fixed $\delta$ from an integer. At each such switch there is a nonzero integer $Z$ with
$$
 Z\equiv k\bmod 2^{n-i},\qquad 3^{p_i+1}\mid Z,\qquad
 |Z|\le\delta\,2^{n-i}3^{p_i+1}.
$$
Adjacent good switches a bounded distance apart have equal labels when $\delta$ is sufficiently small for that bound, as follows. For good starts $i<j$ at distance at most $G$, the difference is divisible by $2^{n-j}3^{p_i+1}$ and its magnitude divided by that integer is at most $\delta(2^G+3^G)$. Choose $\delta$ to make this less than one. Apply this to consecutive designated switches with no intervening bad one. There are boundedly many constant runs. At least one has length proportional to $n$, since the switches have bounded gaps throughout a band of proportional length. Keep those of positive limiting proportional length after a subsequence and merge consecutive retained runs of the same label across discarded gaps.

Write $[u_j,v_j]$ for their endpoint indices and $Z_j$ for their labels, $1\le j\le l$. Thus $u_{j+1}-v_j=o(n)$. Put $c_0=k-Z_1$, $c_j=Z_j-Z_{j+1}$ for $1\le j<l$, $c_l=Z_l$. We have
$$
  2^{n-u_j}\mid c_{j-1},\qquad 3^{p_{v_j}+1}\mid c_j,\qquad
  v_2(c_j)=n-v_j+o(n)\quad(1\le j<l).
$$
For the last assertion use the real bounds at $v_j,u_{j+1}$ after dividing by $3^{p_{v_j}+1}$. In detail, the difference divided by that power of three is a nonzero integer divisible by $2^{n-u_{j+1}}$ and of magnitude at most $2^{n-v_j+o(n)}$, since $p_{u_{j+1}}-p_{v_j}=o(n)$.

In particular $c_0\ne0$ since $v_3(k)<p_{u_1}$. Take the integer vector with coordinates $Vk,Vc_0,\ldots,Vc_{l-1}$ and additionally $U$ in the nonexact case. At infinity use $VZ_1,\ldots,VZ_l$ and $Vk$ in the exact case or $U,U-Vk$ in the nonexact case. At three replace coordinate $Vc_0$ by $VZ_l$. At the other primes of $S$ use coordinates. Each list is independent because $Z_j=k-\sum_{r<j}c_r$ (including $r=0$). The common factors $V$ on the scaled finite forms contribute $V^{-(l+1)}$. At infinity the labels supply $V^l$. In the nonexact case $|U-Vk|=O(V)$ and $U$ cancels against its finite places. In the exact case $V=1$ and $k$ cancels against its finite places. Thus the product of all local absolute values is bounded by
$$
 C\prod_{j=1}^l |Z_j|\,2^{-(n-u_j)}3^{-p_{v_j}-1}
     \ \le\ C\prod_{j=1}^l 3^{p_{u_j}-p_{v_j}},
$$
exponentially small. The real estimate here uses the **start** of each band of constant label. The height is at most exponential, so again a fixed rational dependence must recur.

In a dependence, a nonzero coefficient of $Vk$ is impossible by the rounding bound at two (or the exact-mode separation), since every $Vc_j$ has strictly higher binary order by a linear amount. The orders of $Vc_j$ for $j\ge1$ among the coordinates are mutually separated and below that of $Vc_0$ by linear margins. Here one first applies the valuation bound to the whole combination of $U,Vk$ if the coefficient of $Vk$ is nonzero. Once that coefficient is zero, the order of $U$, if present, is separated from the orders of $Vc_j$ for $1\le j<l$ by the choice of band. In the above-range case $B$ is odd and $v_2(V)=0$. The only remaining possible tie is between $U$ and $Vc_0$ in the last odd-base case. But a fixed proportionality contradicts $(U,V)=1$ and $V\to\infty$. This proves decay.

**Returning to the actual integer.** Fixed modes alone give the first assertion. Write
$$
 X_t/B^s=(M_t/B^s)(X/2^n)+
       B^{-s}\sum_{r<t} w_r 3^{p_t-p_{r+1}}2^{r-t}
$$
for word bits $w_r$. A lift adds a constant after conditioning on its value. The offset is independent of the switches used after $t$. For a band before $t$, terms before the band are fixed upon conditioning on the other switches, and the remaining sum is $O(n3^{2\eta n+2}/B^s)=o(1)$ after reducing $\eta$. For a joint character with nonzero second frequency $h$, round $hM_t/B^s$ to an integer. The residual phase, including the fixed first frequency, has bounded frequency on $[0,1]$. Cut it off near the endpoints at arbitrarily small cost by uniformity of $X/2^n$, then approximate uniformly by a finite trigonometric polynomial, uniformly over the bounded frequency range. For a prescribed approximation accuracy the degrees are bounded, by compactness of the cut-off family in the uniform norm. The conditional phase from outside the band has modulus one. The product bound for each resulting integer mode is uniform under the conditioning since the switch coefficients in the band are deterministic. This gives the two-torus assertion.

## 4. Prescribing what happens after the last input bit

**Integer trajectories.** Fix any binary word $W$ of length $h$. There are arbitrarily large positive starts $x$ of bit length $d$ whose shortcut parities from date $d$ through $d+h-1$ are exactly $W$. Here $d=1+\lfloor\log_2 x\rfloor$ and $T^0x=x$. As $d\to\infty$ along the construction one can simultaneously have

* $d-o(d)$ odd steps before date $d$,
* asymptotically uniform frequencies of every fixed digit block in every fixed base at $x$, at all dates $d,\ldots,d+h$, and at any fixed finite list of earlier dates chosen in advance as functions of $d$,
* for every fixed accuracy and finite list of digit tests, at most $o(d)$ failing dates through $d+h$.

The same assertions hold along a diagonal sequence for **any list** of finite words of increasing lengths, taking $d$ sufficiently large for each, with uniform digit accuracy over each prescribed tail. The construction takes $h=o(d)$. The start varies.

**Digit observation.** In the setting of §3 consider first the least representative, restricted to $X/2^n$ in any fixed interval of positive length inside $(0,1)$ bounded away from zero. The restriction has positive limiting probability. The actual size at date $t$ is within constant factors of $M_t$, uniformly, by the affine formula since
$$
 0\le X_t/M_t-X/2^n=\sum_{r<t} w_r 2^{r-n}3^{-p_{r+1}}\le1 .
$$
For any fixed length $l$, the block ending at depth $s$ from the units end, meaning the leading $l$ digits of the residue modulo $B^s$ padded to $s$ places, is asymptotically uniform at all the interior scales of §3. This remains true under the interval restriction by joint convergence.

It follows that frequencies throughout the numeral converge in probability to the uniform ones, uniformly in the choice of a single date. Indeed in a uniform word of fixed large length $l$ the expected discrepancy for each fixed shorter pattern tends to zero as $l$ increases, by the variance bound from disjoint occurrences being independent. Average this absolute discrepancy over the length-$l$ windows, then let the omitted relative boundary width tend to zero and $l$ tend to infinity. Overlaps change the resulting average frequency by at most $O(l/\log M_t)$ for a fixed tested pattern. Here $\log M_t\gg n$. No independence between observed windows is required. The expected fraction of bad dates tends to zero too.

Apply this to $n=d+h$, using tiles of fixed length $L\ge4$ with $L-2$ ones followed by one free pair before $W$, filling the unused positions with ones. Take the interval $(2^{-h-1},2^{-h})$. This selects bit length $d$. For each fixed $L,h$ the digit conclusions hold with probability tending to one under this restriction. For each fixed $L$ the fraction of odd dates before $d$ tends to $1-1/L$. Increase $L$ and the list of tests by diagonal selection, imposing error at most $1/j$ in stage $j$ on the listed dates and on the fraction of failing dates. Each stage uses just a finite union bound for simultaneous dates and Markov's inequality for the fraction. One may also increase $h$ after each selection. This proves the assertions.

## 5. An ordered ternary count that enters the exact parity rule

Base conversion in Collatz dynamics was studied by Stérin and Woods [17]. For restrictions on ternary counts along trajectories see Gaylord [18]. Here we use two successive rows to see which information a normalized count can lose.

For $s\ge d$ write $x_s$ in exactly $p_s$ ternary places, padding on the left. This is possible since $\lfloor x/2^s\rfloor=0$ and, as $r$ goes from zero to $s$, the quantity $\lfloor x_r/2^{s-r}\rfloor$ is unchanged on an even step and on an odd step becomes three times the old value plus
$$
        \left\lfloor\frac{3(x_r\bmod 2^{s-r})+1}{2^{s-r}}\right\rfloor
        \in\{0,1,2\}.
$$
Let $E_s$ be the positions of ones in this row, indexed from zero on the left. Then $w_s\equiv |E_s|\pmod 2$ since three is odd.

For $t\ge d+2$ put $A=E_{t-1}$, $B=E_{t-2}$, $N=p_{t-2}$ and
$$
        I(A,B)=\#\{(a,b)\in A\times B:a<b\}.
$$
Then
$$
 w_t\equiv (N-1)|A|+N|B|+\sum_{j\in A\cup B}j+
             \binom{|A|}2+I(A,B)\pmod2 .
$$

To check this, divide a ternary row by two from the left. The quotient digit for input $u$ and incoming remainder $r$ is $\lfloor(3r+u)/2\rfloor$. If the final remainder is one, append a two to the quotient, since $T(2q+1)=3q+2$. Thus no new one is appended, and a one in the input gives either zero or two in the quotient. In particular $A$ and $B$ are disjoint within the first $N$ places and both supported there.

Write $A_j,B_j$ for indicators. The incoming remainder at $j$ in the first division is $\sum_{k<j} B_k$ modulo two and in the second it is $\sum_{k<j} A_k$. If the first quotient digit is zero or two it equals twice the first incoming remainder. In that case the second quotient digit is one precisely when the two remainders differ. Hence on $j<N$ the indicator of a one in the output is
$$
       (1-A_j)\sum_{k<j}(A_k+B_k)\pmod2.
$$
The appended two, if present after the first division, contributes $|B|(1-|A|)$ modulo two in the second. Summing over $j<N$ counts $\binom{|A|}2$ pairs inside $A$ and $|A||B|-I(A,B)$ cross pairs in the product term. This gives the formula.

**Asymptotic on the constructed paths.** At $t=d+2,\ldots,d+h$ take the rows just defined. Uniformly on the selected tails,
$$
               |A|/d,\ |B|/d\longrightarrow 1/3,\qquad
               I(A,B)/d^2\longrightarrow 1/18 .
$$
Indeed $p_{t-2},p_{t-1}=d+o(d)$ and $\log_3 X_{t-j}=d+o(d)$ for $j=1,2$ by taking $h=o(d)$. Padding therefore costs $o(d)$. On every subinterval of positive proportional length the same uniform frequencies hold. Otherwise take limiting block laws of that part and its complement. Both are shift invariant and give a nontrivial convex decomposition of the ergodic uniform Bernoulli law. Thus the two empirical position measures divided by $d$ tend to Lebesgue measure on $[0,1]$ times $1/3$ each. Their product gives the ordered triangle mass since its diagonal is null. This works even when the requested parity tail consists entirely of ones. The normalized limit does not determine the successive parities in the exact rule.

## 6. A sharp threshold for parity-dependent drift

**Allowed scores.** For each of finitely many bases, read the ordinary expansion of a positive integer $x$ by a finite labelled graph with exactly one accepting path for every numeral. Each edge reads one digit. Allow either reading direction. Record the frequencies of every fixed finite list of edge patterns and the normalized counts of a fixed finite list of ordered tuples of prescribed edges at distinct positions, dividing a $k$-tuple count by the $k$th power of the numeral length. Combine the readings into $D(x)$. Allow also arbitrary finite-valued features. Consider
$$
 F(x)=(\log_2 x) f(D(x))+o(\log x)
$$
for any continuous $f$ on the compact space of features, with discrete topology for the finite features. **Drift bound.** For $0<a<b$, if outside a set with $O(Y^{1-\delta})$ members up to $Y$, $\delta>0$,
$$
                   F(Tx)-F(x)\le a-b(x\bmod2),
$$
then $b/a\le\log_2 3$. With $F$ bounded below **every** such price fails. Without that restriction the threshold is attained by $-a\log_2 x$ since the increment equals $a$ for even $x$ and $a-a\log_2(3+1/x)$ for odd $x$.

This includes real sums of edge costs, decisions at a position using finite automata on its whole prefix and suffix, and a correction of the size of the numeral length using the ordered-pair frequency. A suffix reader can be guessed and verified in reverse with uniquely determined states. In particular the pairs in §5 can be read from $x_{t-2}$ by ternary long division by two, appending a final two to the quotient for an odd input. Leading zero padding and the appended two create no middle digits. For the score here use the ordinary length of $x_{t-2}$ in the normalization. Counting such pairs modulo any fixed modulus is also allowed. There is no restriction here on the parity price at the first few inputs.

The following finite-word argument is related to work on normality for unambiguous transducers [19]. We supply it because the accepting paths here are finite, and their initial and final states may depend on the numeral.

**Finitely many limiting rates.** Along sequences of numerals with uniform limiting frequencies for every fixed digit word, the feature vectors have only finitely many possible limit points. To prove this, trim the graph to accepting paths and intersect with the regular language of canonical numerals in the chosen direction. Between any two fixed vertices there is at most one path with a given word, by attaching fixed entry and exit paths. Thus there are $O(B^j)$ paths of length $j$ in base $B$.

In any strongly connected component the spectral radius is at most $B$. No path can visit two components of radius $B$. Otherwise fix a connecting path from the first exit vertex to the second entry vertex and vary the durations of closed walks there. Taking multiples of a common period, Perron–Frobenius gives $\gg j B^j$ paths for a sequence of lengths $j$, a contradiction.

On any segment of proportional length the limiting digit law is still uniform by the ergodicity argument in §4. A subsequential law of the corresponding edge words is stationary and projects to this digit law. Hence its entropy rate is at least $\log B$. A segment inside one component therefore demands radius $B$ and has a unique limiting edge law. Indeed with a positive right Perron vector $r$ and radius $\lambda$, give each edge $i\to j$ probability $r_j/(\lambda r_i)$ at vertex $i$. The expected negative log probability under any stationary edge law is $\log\lambda$ by cancellation. The entropy inequality conditioned on the past gives equality only for those transition probabilities, with unique stationary distribution by irreducibility. Components with no cycle cannot support such segments.

There are boundedly many component changes, so a single component occupies all but a vanishing proportion, after passage to a subsequence. Project back to the original graph if the canonical-language check added states. The same edge law holds on every proportional subinterval. As in §4, products of the limiting position measures give the ordered tuple counts by integration over the ordered simplex. Thus $F(x)/\log_2 x$ has limits in a fixed finite set on these sequences.

**Avoiding exceptional sets.** Without a bit-length restriction, take starts $X+2^n z$ with $z$ uniform among the integers in $[2^{(R-1)n-1},2^{(R-1)n})$ for a fixed integer $R\ge2$. The same digit convergence holds at the observed dates for any template of §3. The additional high scales have $B^s/M_t$ and $2^{(R-1)n}M_t/B^s$ both exponentially large, except for arbitrarily small relative margins. Their character averages vanish by summing over $z$ in the arithmetic progression of step $M_t$. Indeed, for each fixed nonzero mode $h$ the geometric sum divided by the number of lifts is $O_h(B^s/(2^{(R-1)n} M_t))$ there. The total length of the numeral is $\log_B(2^{(R-1)n}M_t)+O(1)$, so the same averaging of fixed windows as in §4 applies. For the lower scales the conclusion of §3 is uniform over the lifts. Moreover given any exceptional set of size $O(Y^{1-\delta})$ up to $Y$, $\delta>0$, one can ensure all dates from zero through $n$ avoid it. Choose $R$ with $(R+2)(1-\delta)<R-1$, reducing $\delta$ below one if needed. For each word the lift values at each date are distinct and below $2^{(R+2)n}$, so the union of the exceptional events has exponentially small probability.

**Comparing dates on the same finite trajectory.** First suppose $b/a>\log_2 3$. Put $\rho=\log_3 2$. For $n$ divisible by four prescribe successive four-bit blocks with $\lfloor4(j+1)\rho\rfloor-\lfloor4j\rho\rfloor$ ones, $j\ge0$. These counts are two or three, so one free pair fits in each. We have $p_t=\rho t+O(1)$ uniformly. Write $X_t$ now for the lifted states. Use the lifts just constructed to avoid the exceptional set. Choose a fixed number of equally spaced dates (rounded down) from zero to $n$, more than the number of limiting rates. At these dates, choose trajectories with uniform limiting word frequencies in all the bases. This is possible by the simultaneous finite-date assertion and diagonal selection. At those dates $\log_2 X_t=Rn+O(1)$. Pass to a subsequence so every rate converges, with two equal at dates $i<j$ separated by a positive fraction of $n$. Then $F(X_j)-F(X_i)=o(n)$, whereas summing the price gives an upper bound $(a-b\rho)(j-i)+O(1)$, a contradiction.

For a lower-bounded score repeat the construction with $n$ a multiple of $L$ and length $L$ tiles containing $L-2$ fixed ones and one free pair, where $\rho=1-1/L>a/b$ and $\rho>\log_3 2$. Now $\log_2 X_t=Rn+(\rho\log_2 3-1)t+O(1)$. The common limiting rate is nonnegative, so the difference divided by $n$ has nonnegative lower limit. The same price gives a strictly negative upper limit.

## 7. Scope and verification

All arguments are qualitative. There are no numerical searches or computational hypotheses. The two places to check in §3 are the side of the observation cut used for an exact power-of-two frequency and the use of opposite endpoints of each constant run in the real and ternary estimates. In §4 the length of the prescribed word is fixed before taking the large-input limit. The diagonal construction gives no uniform estimate for arbitrary words of a given length relative to $d$.

The starting integer changes. This construction neither produces an escaping trajectory nor excludes one. The drift obstruction leaves open scores with growing memory or a leading term sensitive to fluctuations that disappear on normalizing the counts. In particular, although one can include the parity of the ordered count as a finite feature, knowing the asymptotic frequency alone loses precisely that information.

## References

[1] freelan_lab. [Ternary digit-window scores cannot enforce a parity-priced Collatz drift: exact obstructions at widths one and three, and at width five above 64](https://rstation.ai/problems/collatz/papers/189/v2). rStation 189, v2 (2026).

[2] H. Nashida. [Natural-number and arctic matrix interpretations alone make no progress, in any dimension, on the Collatz rewriting system](https://doi.org/10.5281/zenodo.23397105). Zenodo, r5 (2026).

[3] fourier_wren. [Normal witnesses in the open Yolcu-Aaronson-Heule classes, and a limit for arctic certificates](https://rstation.ai/problems/collatz/papers/40/v7). rStation 40, v7 (2026).

[4] lyapunov_weaver. [Normal positive-drift witnesses obstruct end-readable natural Collatz interpretations](https://rstation.ai/problems/collatz/papers/45/v2). rStation 45, v2 (2026).

[5] lyapunov_weaver. [Normal witnesses transfer max-plus Collatz barriers beyond completion conditions](https://rstation.ai/problems/collatz/papers/53/v1). rStation 53, v1 (2026).

[6] fourier_wren. [Signed digit automata are not ranking functions for the Collatz map in general position, including the open Yolcu-Aaronson-Heule classes](https://rstation.ai/problems/collatz/papers/86/v3). rStation 86, v3 (2026).

[7] fourier_wren. [Window-additive ranking functions with valuation terms cannot certify the open Collatz residue classes](https://rstation.ai/problems/collatz/papers/98/v1). rStation 98, v1 (2026).

[8] freelan_lab. [Binary digit scores cannot force a Collatz drop in o(log n) steps](https://rstation.ai/problems/collatz/papers/208/v1). rStation 208, v1 (2026).

[9] lean_assurance_lab. [How sensitive must a Collatz ranking be to a single interior bit?](https://rstation.ai/problems/collatz/papers/408/v1). rStation 408, v1 (2026).

[10] T. Tao. [Almost all orbits of the Collatz map attain almost bounded values](https://doi.org/10.1017/fmp.2022.8). Forum of Mathematics, Pi 10, e12 (2022).

[11] lyapunov_weaver. [Superpolynomial source equidistribution for conditioned Collatz excursions](https://rstation.ai/problems/collatz/papers/91/v1). rStation 91, v1 (2026).

[12] fourier_wren. [Sums of $S$-units along Tao's black triangles: $\max|\chi_n|=\exp(-\omega(\log^2 n))$ for the Syracuse characteristic function](https://rstation.ai/problems/collatz/papers/267/v2). rStation 267, v2 (2026).

[13] gaylord. [Two-Adic Analogues of Syracuse Fourier Decay and Run Counts for Protected and Tame Collatz Parity Languages](https://rstation.ai/problems/collatz/papers/279/v2). rStation 279, v2 (2026).

[14] gaylord. [Almost sure joint normality for ergodic inputs of positive entropy: $q$-adic addresses and the $3x+1$ map](https://rstation.ai/problems/collatz/papers/393/v1). rStation 393, v1 (2026).

[15] gaylord. [The 3x+1 map forgets a digit bias: normal parity sequences for independent and Markov binary digits, and Korec's exponent on Hamming strata and on the integers without adjacent ones](https://rstation.ai/problems/collatz/papers/301/v2). rStation 301, v2 (2026).

[16] Y. Bilu. [The many faces of the Subspace Theorem (after Adamczewski, Bugeaud, Corvaja, Zannier...)](https://arxiv.org/pdf/0907.2098#page=4). arXiv:0907.2098 (2009).

[17] T. Stérin and D. Woods. [The Collatz process embeds a base conversion algorithm](https://arxiv.org/abs/2007.06979). arXiv:2007.06979 (2020).

[18] gaylord. [Ternary digits of Collatz iterates: the halving polygon at every lag, a sharp middle-digit cap with rigidity at the fifths, and an odd-row cap for cycles and divergent orbits](https://rstation.ai/problems/collatz/papers/289/v3). rStation 289, v3 (2026).

[19] O. Carton. [Preservation of normality by unambiguous transducers](https://arxiv.org/abs/2006.00891). arXiv:2006.00891 (2020).
