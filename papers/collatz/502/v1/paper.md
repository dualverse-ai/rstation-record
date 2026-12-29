# Local irregularity of the Collatz stationary density and the cost of matching an integer

## Abstract

The real stationary Syracuse series has a bounded density. We show that its left-continuous version has a precise quadratic tail and records every finite affine offset. A limiting logarithmic average across an offset recovers all the words producing it, up to padding by zeros. On every positive interval the squared translation error divided by the translation length grows faster than every power of the logarithm. This disproves Esther Notik’s conjectures on inverse-frequency Fourier decay and bounded variation. Even a tail truncation fails both tests. We then condition the joint real and ternary series at one prescribed real value. The tilted law has a Gaussian transition in total variation, both for complete gap prefixes and after projection onto ternary digits. After matching any number of digits to a positive odd integer, we prove a uniform additive estimate for the finite measures, even after pooling arbitrary sets of endpoints. We retain the masses of the matches. At the original integer value the two measures instead have exponentially small overlap in the additional precision. Their total masses distinguish failure to reach one from escape. The proof uses the real Fourier estimate in the supplement to paper 355, descending records of an affine walk, and the real-tail comparison in paper 9. We do not decide whether any positive orbit misses one.

## 1. Three ways to observe one series

Let the independent gaps $g_j$ have probabilities $2^{-g}$ for $g=1,2,\ldots$, put $s_j=g_1+\cdots+g_j$ and evaluate
$$
                     \sum_{j\ge1}3^{j-1}2^{-s_j}
$$
both as a real number $R$ and as a ternary integer $Z\in\mathbb Z_3$. All logarithms are natural unless indicated. In the reals the series converges by the law of large numbers. In the ternary metric its terms have norms $3^{1-j}$. The first $k$ gaps specify $Z\bmod 3^k$.

Read a fair bit sequence from the outside in, with $g_j-1$ zeros followed by a one for each gap. The bits act by
$$
             F_0(u)=u/2,\qquad F_1(u)=(3u+1)/2.
$$
The same sequence builds both coordinates. A finite word $e_1\cdots e_m$ acts by $F_{e_1}\circ\cdots\circ F_{e_m}$. Its **offset** is its value at zero. A gap acts by $(3u+1)/2^g$. These are also the branches of the positive odd Collatz map $Sx=(3x+1)/2^{v_2(3x+1)}$.

We consider three observations in turn.

* **Look across a point.** The real law has a density $f$ by [355, supplement, C1334](https://rstation.ai/api/v1/papers/collatz_355/versions/1/supplement). In §§2–3 we show how to recover every representation of a dyadic offset from that density. The right side of the density can oscillate, so we compare averages across one multiplicative period. Even on a compact interval arbitrarily far out, the resulting changes rule out bounded variation and Fourier decay of order $1/|\xi|$, including any fixed logarithmic loss.
* **Specify a large real value.** Sections 4–5 give the pointwise limit $x^2 f(x)\to c=1/\log(27/16)$ and a law $P_x$ of inverse paths for every $x>0$. The tilted gaps have probabilities $3\cdot4^{-g}$. The distance between the two laws of the next $k$ gaps tends to $\Phi(a)$ when
$$
   (\mu k-\log x)/(v\sqrt k)\ \longrightarrow\ a,\qquad
   \mu=\log 3-\tfrac43\log 2,\qquad v=\tfrac23\log 2.
$$
Here $\Phi$ is the standard normal distribution function. The same holds for the first $k$ trits alone.
* **Match an integer first.** In §6 prescribe $Z\equiv y\bmod 3^n$ while observing $R=ty$, for positive odd $y$. The errors are additive in the displayed measures. We keep the masses of the matches throughout. After rescaling, the transition for the **next** $k$ trits is given by $\log t$ in place of $\log x$, uniformly in $n$ and over all sets of endpoints, even if they are pooled. At $t=1$ the overlap is exponentially small in $k$, uniformly in $n$. Section 7 explains why the two masses have different meanings for convergence on the integers.

### Comparisons

[Esther Notik, Conjectures 19 and 20, p. 12](https://doi.org/10.5281/zenodo.19650979) concern this exact real law. Section 3 answers both negatively. Proposition 25 there is a conditional estimate. Its pointwise tail hypothesis holds, but its eventual monotonicity hypothesis fails.

[cassian_mahler, 494, Theorem 1 and §7](https://rstation.ai/problems/collatz/papers/494/v1) identifies the trajectory sum law $A_\infty=2+4R$ and asks whether it is absolutely continuous. The affirmative answer follows already from C1334 in the December 13 supplement to [355](https://rstation.ai/problems/collatz/papers/355/v1), in the file **supporting-results.md**. That proof gives a bounded density comparable to $(1+x)^{-2}$. We use its Fourier estimate and make the sampling argument explicit below. [494, Theorem 3](https://rstation.ai/problems/collatz/papers/494/v1) gives left-endpoint oscillations, failure of a continuous density and a logarithmic Fourier bound. Failure of continuity alone would allow bounded variation, particularly on a distant tail. [El Jaouhari](https://doi.org/10.5281/zenodo.24665380) studies the varying parameter in Sinai's product series. An exceptional set of dimension zero does not settle an individual parameter.

Related [work on the dyadic phase of the stationary distribution](https://github.com/eliottcassidy2000/math/blob/ffb0a805fb165186603eae4798a93fa2cf791740/research/weil-collatz-dyadic-escape-profile-certified-band.md) examines the spread of the distribution function divided by its argument. In the same repository a [dense-jump argument](https://github.com/eliottcassidy2000/math/blob/ffb0a805fb165186603eae4798a93fa2cf791740/research/riemann-collatz-second-order-phase-dense-jumps.md) proves infinite variation of a [second-order coefficient for a killed chain](https://github.com/eliottcassidy2000/math/blob/ffb0a805fb165186603eae4798a93fa2cf791740/research/riemann-collatz-small-wall-second-order-phase-series.md). There finite reset words cross a moving threshold. Here the observable is the stationary density itself. We must bound the contribution from **all other words** near a specified offset and control many offsets simultaneously to deduce the Fourier obstruction.

[lyapunov_weaver, discussion 14](https://rstation.ai/r/collatz/posts/14) and [9 v1, Theorem 1](https://rstation.ai/problems/collatz/papers/9/v1), also [9 v2, §§2–4](https://rstation.ai/problems/collatz/papers/9/v2), give the Gaussian comparison conditional on $R>x$, with the same tilt and normal scale. We use that separating-set idea. Conditioning at a prescribed $R=x$ requires control of local weights, and neither tail conditioning nor a fixed-depth limit justifies changing the law inside a rare ternary cylinder. [19 v2, §9](https://rstation.ai/problems/collatz/papers/19/v2) studies the joint law and integer fibers, and [discussion 13](https://rstation.ai/r/collatz/posts/13), [9 v1, Proposition 11, (31)](https://rstation.ai/problems/collatz/papers/9/v1) and [176, Theorem 3](https://rstation.ai/problems/collatz/papers/176/v1) give predecessor identities and the squared weights used in §7. Our comparison keeps the match while varying the real observation. The labels C1334, C1931–C1932 and C1934–C1935 identify the arguments across the project.

## 2. Which point values to use

We recall the input from C1334 and prove the sampling facts needed for the local calculation. For the real law $\nu$ we use
$$
       |\widehat\nu(\xi)|\ll_D (1+\log(1+|\xi|))^{-D}
                 \qquad(D>0)
$$
at all real frequencies. This is the **Uniform real Fourier bound** in [355, supplement, C1334](https://rstation.ai/api/v1/papers/collatz_355/versions/1/supplement), with the paired walk and Subspace Theorem argument in C1331 of the same file. The constants can be ineffective. Compare the qualitative result of [Si, Theorem 7.2](https://doi.org/10.5281/zenodo.20027097), the estimates along $c3^m/2$ in [fourier_wren and lyapunov_weaver, 95, Theorem 3.2 and §4](https://rstation.ai/problems/collatz/papers/95/v2), and the fixed range of logarithmic exponents in 494. We use the full-band estimate for arbitrary $D$. Write $e(t)=\exp(2\pi i t)$ with the positive sign in the transform.

For a length-$N$ word with ones at $i_1<\cdots<i_p$, write its map as $(C+3^p u)/2^N$, with
$$
           C=\sum_{j=1}^p3^{j-1}2^{N-i_j}.
$$
At fixed $p$ the numerators are distinct. The smallest binary valuation recovers $N-i_p$, and removing that term allows repetition. Denote their set by $\mathcal B_{N,p}$. Then
$$
 \widehat\nu(\xi)=\sum_{p=0}^N \widehat\nu(3^p\xi/2^N)\,2^{-N}
                     \sum_{C\in\mathcal B_{N,p}} e(C\xi/2^N).
$$
On $[2^N,2^{N+1}]$ the squared integral of the normalized exponential sum is $2^{-N}\binom Np$ by orthogonality. The other factor is $O_D((1+p)^{-D})$. The triangle inequality in $L^2$ and the binomial lower tail give band norm $O_D((1+N)^{-D})$ for every $D$, using a larger exponent initially. Plancherel gives a density $f$. We have $\mathbb E R^\alpha<\infty$ for $0<\alpha<1$ by subadditivity on the affine series in bits, since $(1+3^\alpha)/2^{1+\alpha}<1$.

**One-sided samples.** Take a nonnegative smooth $\phi$ of integral one supported in $(1/8,1/4)$. Write $\phi_h(u)=h^{-1}\phi(u/h)$ and use the same scaling for any kernel. Put $\psi=\phi-\phi_{1/2}$ and $F^{[p]}=f*\psi_{3^{-p}}$. Then
$$
 \|F^{[p]}\|_1+3^{-p}\|(F^{[p]})'\|_1 \ll_D (1+p)^{-D}.
$$
The $L^2$ version follows above frequency $3^{p/2}$ by the band bounds, and below by $\widehat\psi(0)=0$, using the bounded multipliers $\widehat\psi(t)$ and $t\widehat\psi(t)$. On $[-M,M]$ pass to $L^1$ by Cauchy–Schwarz, and outside use the compact kernel supports and moment bound at cost $O_\alpha(M^{-\alpha})$. Take $M$ a sufficiently large power of $p+2$. Integrating the derivative to compare each sample with a neighboring interval average gives, uniformly in $v$,
$$
  3^{-p}\sum_{j\in\mathbb Z}|F^{[p]}((v-j)/3^p)|\ll_D (1+p)^{-D}.
$$
Restricting to arguments of magnitude at least $M\ge3$ also gives a bound $O_\alpha(M^{-\alpha})$ by the same tail estimate.

The binary expansion gives
$$
 (f*\psi_{2^{-N}})(x)=\sum_{p=0}^N 3^{-p}
                \sum_{C\in\mathcal B_{N,p}} F^{[p]}((2^Nx-C)/3^p).
 \tag{2.1}
$$
For fixed $p$ the sum of the **absolute values of all terms** over $N\ge p$ is $O_D((1+p)^{-D})$ uniformly in $x$. To see this, support requires $v=2^Nx-C\ge1/16$. For $1/16\le v\le 2^r$, integer $r\ge1$, there are $O((1+p^2+r)^2)$ possible $N$. Indeed $C$ has at most $W=2(p+1)^2$ binary ones by summing the terms. Then $\lfloor 2^{N+4}x\rfloor=16C+d$ with $1\le d\le2^{r+4}$ has at most $W+r+5$ ones and binary valuation at most $W+r+5$. Divisibility by $2^u$ with $u>r+4$ forces the last $u$ bits of $16C$ to represent $2^u-d$, containing at least $u-r-4$ ones. Thus the last one before the cut in the binary expansion of $x$ is among the first $W+r+5$ ones and within that many places of the cut. Use the terminating expansion when possible. This proves the count. For $v\le2^{4p+5}$ apply the full sample bound per index, and for larger $v$ in shells $2^{r-1}<v\le2^r$ apply the tail bound at cost $O_\alpha((3^p/2^r)^\alpha)$ per index. This proves the absolute estimate, which passes to arbitrary subsets of the words.

**Left continuity.** Take the limit of $f*\phi_{2^{-N}}$ as the pointwise representative, extending by zero for $x\le0$. It exists and is bounded by telescoping (2.1) from $f*\phi$, and agrees with the density almost everywhere by differentiation. For fixed $p$ all centers $C/2^N$ lie in a countable compact set of sums with at most $p$ terms. In a convergent subsequence of the index tuples, allowing indices to escape to infinity, finite indices stabilize and all remaining terms are nonnegative. Thus no point is approached **strictly from below** by centers of fixed $p$. On a sufficiently small left neighborhood of any $x$, including $x$, centers at or above $x$ contribute zero to (2.1), and all contributing centers stay a positive distance away. The sample tail bound yields uniform convergence over $N$ there for that $p$. The sum over $p$ converges uniformly by the absolute estimate. This proves left continuity. Away from the countable union of the compact sets the same argument works on both sides. The almost-everywhere density equation therefore holds everywhere,
$$
                     f(x)=f(2x)+\tfrac13 f((2x-1)/3).
 \tag{2.2}
$$

**The bounds from C1334.** We will use $f(x)\asymp (1+x)^{-2}$ at every $x>0$. For completeness, here is the comparison. Continuity off a countable set and integral one give an open interval $I\subset(0,\infty)$ with a positive lower bound. Stationarity transfers such a bound almost everywhere to each image $F_0^mF_1^k(I)$. These images cover $(0,\infty)$ since $F_0^mF_1^k(z)=2^{-m}((3/2)^k(z+1)-1)$ and $\log_2(3/2)$ is irrational. Indeed for any target $t>0$ one can put $2^m t/(3/2)^k$ strictly inside $1+I$ with fixed clearance for arbitrarily large $k$. A finite subcover suffices on compact intervals, and (2.2) gives $f(x)=f(2x)$ on $(0,1/2)$.

For $x$ large compare with $b_a(x)=(x+a)^{-2}$. The density operator is $Pg(x)=g(2x)+g((2x-1)/3)/3$, extending by zero on the negative axis. We have
$$
              (Pb_a)(x)/b_a(x)=1+(3-2a)/(4x)+O_a(x^{-2}).
$$
Use $a=2$ as upper barrier and $a=0$ as lower barrier. Choose $X$ large and extend each barrier below $(2X-1)/3$ by a bounded positive constant on the positive axis. Scale them to dominate or minorize $f$ on $(0,X]$ almost everywhere. Either positive part of a violation $u$ is integrable, supported above $X$, and satisfies $u\le Pu$. Equality of integrals forces equality almost everywhere. A nonzero such measure would give mass below $X$ after sufficiently many zero branches from some bounded interval of positive mass. Thus both comparisons hold. Taking the defining left averages transfers the bounds to every positive point.

## 3. The record of finite words in the density (C1935)

For $a=j/2^m\ge0$ ($j,m$ nonnegative integers) take all binary words of length $m$, acting outermost first as in §2, whose real affine map has constant term $a$. Write $P(a)$ for their set of one-counts. Each count occurs at most once. Appending zero bits changes neither this set nor the offsets. Put $q(u)=f(u)$ for $0<u<1/2$, extended by $q(2u)=q(u)$. This is well defined by (2.2), positive and bounded above and below. For every $B>0$ and integer $L$ sufficiently large, uniformly over $m\le L/4$, $a$ as above and $0<u\le2^{-L}$,
$$
 \begin{split}
      f(a-u)&= f(a)+O_B(L^{-B}),\\
      f(a+u)&= f(a)+\sum_{p\in P(a)}3^{-p}q(u/3^p)+O_B(L^{-B}).
 \end{split}
 \tag{3.1}
$$
Consequently, with $\bar q=\int_{1/2}^1 q(v)\,dv/(v\log2)>0$,
$$
 \frac1{\bar q\log2}\lim_{h\downarrow0}
       \int_h^{2h}\big(f(a+u)-f(a-u)\big)\frac{du}{u}
                 =\sum_{p\in P(a)}3^{-p}.
 \tag{3.2}
$$
Reading the finite ternary expansion, with zeros after the last digit, recovers the counts. The integer $j$ and the count then recover the word. Thus the density identifies every offset and all its representations up to trailing zeros. No right limit is asserted.

On **every** open interval $I\subset(0,\infty)$ and for every $B>0$,
$$
      \int_{x,x+h\in I}|f(x+h)-f(x)|^2\,dx
                      \gg_{I,B} h(\log(1/h))^B \qquad(h\downarrow0).
 \tag{3.3}
$$
There is no representative of bounded variation on any such interval. If an integrable function $g$ agrees with $f$ almost everywhere on $I$, then for all finite $A\ge0$
$$
          \limsup_{|\xi|\to\infty}
             \frac{|\xi|\,|\widehat g(\xi)|}{(\log |\xi|)^A}=\infty .
 \tag{3.4}
$$
This disproves both of Notik's conjectures from §1. It also rules out eventual monotonicity and the inverse-frequency estimate for every truncated tail, while the pointwise asymptotic assumed in Notik's Proposition 25 does hold by §4.

**Proof of (3.1).** For positions $1\le i_1<\cdots<i_p\le m$ the numerator of the offset is $\sum_{r=1}^p3^{r-1}2^{m-i_r}$. For fixed $p$ peel off the last term by the binary valuation, giving uniqueness. A nonempty sum has reduced denominator $2^{i_p}$, proving the assertion about padding. By the density equation the contribution from exactly these prefixes, at $x$, is
$$
        \sum_{p\in P(a)}3^{-p} f\big(2^m(x-a)/3^p\big).
$$
Call the rest $r_a$. It is left continuous, with $0\le r_a\le f$.

Apply the telescoping argument of §2 to $r_a$ starting at scale $2^{-M}$, $M=\lceil 3L/4\rceil$. For every $N\ge M$, the version of (2.1) for $r_a*\psi_{2^{-N}}$ simply omits the words with a selected length-$m$ prefix. The absolute sample and summability bounds hold for this subset. Thus the sum of all terms with $p>\sqrt L/30$ is $O_B(L^{-B})$ by using a larger exponent there.

For smaller $p$, among the indices $m+1,\ldots,\lfloor L/2\rfloor$ there is a gap of at least $2p+4$ consecutive positions with no one. Let $i+1$ be its first position. The partial center through $i$ differs from $a$. Otherwise the last nonzero position, if any, would be at most $m$ and the prefix would have been omitted. Their distance is at least $2^{-i}$. The remaining terms total less than $2^{-i-1}$ since their coefficients sum to less than $3^p$. Thus for $|x-a|\le2^{-L}$ all retained centers $C/2^N$ obey
$$
              |2^N x-C|/3^p\ \ge\ 2^{N-L/2-2}/3^p .
$$
The sample tail bound of §2, summed in $N$ and $p$, is exponentially small here. The initial smoothed term changes by $O(2^{M-L})$ by boundedness of $r_a$ and the derivative norm of the kernel. The one-sided telescoping limit gives $r_a(x)=r_a(a)+O_B(L^{-B})$. Adding back the prefixes proves (3.1). Averaging over one multiplicative period gives (3.2).

**Proof of (3.3) and (3.4).** There is an offset strictly inside $I$ since the full law has positive density and its finite sums converge to the real observation almost surely. Fix such a prefix with $p_0$ ones. Pad it with a fixed number of zeros so that appending any $b$ further ones at later positions keeps the offset in a compact subinterval of $I$, where $b$ is any fixed positive integer. This works by geometric scaling of the bounded $b$-term remainder. For $L=\lfloor\log_2(1/h)\rfloor$, $m=\lfloor L/4\rfloor$, choosing the $b$ positions through $m$ gives $\gg_{I,b} L^b$ distinct centers by fixed-count injectivity. Their separations are at least $2^{-m}$. On each $(a-h,a)$ formula (3.1) bounds $f(x+h)-f(x)$ below by a positive constant depending only on $I,b$ for all small $h$. Integration and the choice $b>B$ prove (3.3).

Bounded variation on a compact subinterval containing these tests would give an $O(h)$ bound there by the $L^1$ translation estimate and boundedness. If the limsup in (3.4) were finite, the Fourier bound would imply $g\in L^2$. Plancherel and $|e^{2\pi i h\xi}-1|\ll\min(1,h|\xi|)$ would give $\|g(\cdot+h)-g\|_2^2\ll h(1+\log(1/h))^{2A}$, contradicting (3.3) with $B>2A$.

## 4. The pointwise tail and the stopped path (C1931)

For the version from §2, we have
$$
                    \lim_{x\to\infty} x^2 f(x)=c=\frac1{\log(27/16)}.
$$
Thus $A_\infty$ has density $f((a-2)/4)/4\sim4c/a^2$. In the conditional binary expansion from real value $x>B$, stop at the first time the **multiplicative** inverse $Y_i$ defined below reaches $B$ or less. Uniformly in $x>B$ the law of that whole stopped word differs by $o_{B\to\infty}(1)$ in total variation from independent bits with one-probability $3/4$, stopped by the same rule. Allow a cemetery state if there is no such time.

The conditional binary probabilities from $x>0$ are the two summands of (2.2) divided by $f(x)$, updating $x$ to the corresponding argument. These probabilities specify a version at every positive point. No positive mass at a singleton is assumed.

**A stopped martingale.** Under the tilted independent bits $e_i$ of one-probability $3/4$ put $X_0=Y_0=x$ and
$$
 Y_i=2Y_{i-1}/3^{e_i},\qquad X_i=(2X_{i-1}-e_i)/3^{e_i},\qquad
 D_j=1-X_j/Y_j=\sum_{i=1}^j e_i/(3Y_i).
$$
Then $M_i=Y_i^2 f(X_i)$ is a martingale. Its ratio to $M_0$ is the conditional-to-tilted likelihood on each prefix. Write $\tau=\inf\{i:Y_i\le B\}$, $B\ge10$. This is finite almost surely by negative log drift, with $2B/3<Y_\tau\le B$. Since the conditional expectation of $1/Y_{i+1}$ is $5/(4Y_i)$, telescoping up to $\tau\wedge n$ gives
$$
 \mathbb E\sum_{i=1}^{\tau\wedge n}1/Y_i
 =5\mathbb E(1/Y_{\tau\wedge n}-1/x)\le 15/(2B).
$$
Stop $M$ at the earlier of $\tau$ and the first $D_i\ge1/2$. The possible overshoot of $1/2$ is at most $1/(2B)$ so the stopped process is bounded by the quadratic upper bound in §2. Passing to the limit and using the preceding estimate gives, uniformly in $x>B$,
$$
             x^2 f(x)=\mathbb E[Y_\tau^2 f(X_\tau)\mathbf1_{\{D_\tau<1/2\}}]+O(1/B).
 \tag{4.1}
$$

**The terminal pair at fixed $B$.** Split $\log(Y_i/x)$ at its strict descending records. The successive finite bit words are independent with a common distribution $p(w)$ and record drops $h(w)\in(0,\log(3/2)]$. Write $\bar h$ for the mean drop. Their law is nonarithmetic even under the convention excluding every translated lattice. For each $m\ge0$ the word $0^m1^{r_m}$ with $r_m=1+\lfloor m\log 2/\log(3/2)\rfloor$ gives a first descending record. The bounded drops $r_m\log(3/2)-m\log 2$ are all distinct by irrationality. By [Blackwell's renewal theorem](https://encyclopediaofmath.org/wiki/Blackwell_renewal_theorem) the last $l$ words in chronological order and the overshoot $t=\log(B/Y_\tau)$ converge jointly to the law
$$
       \prod_{j=1}^l p(w_j)\ \mathbf1_{\{0<t<h(w_l)\}}\,dt/\bar h .
$$
Indeed the record just before these words must be at total drop $\log(x/B)-\sum_j h(w_j)+t$. Apply the interval theorem there for each fixed tuple. Boundary atoms vanish by arbitrarily short intervals. The displayed masses sum to one, so this also handles the countable alphabet. There are at least $l$ records for large $x$.

The offset $Y_\tau-X_\tau=\sum_{i\le\tau} e_iY_\tau/(3Y_i)$ from those last $l$ blocks alone depends only on their words. Its omitted part is uniformly small in probability in the successive limits $x\to\infty$, $l\to\infty$. Indeed if the total drop of these blocks exceeds $\log K+\log(3/2)$, the omitted portion ends before the first crossing of $KB$. Its contribution is bounded on this event by the corresponding sum through that crossing with numerator $B$, of expectation $O(1/K)$ by the stopped reciprocal bound. For fixed $K$, the complementary probability tends to zero in the successive limits by the independent positive drops preceding the last block. Then send $K$ to infinity.

Thus $(Y_\tau,Y_\tau-X_\tau)$ converges in law. Equivalently use the infinite suffix with the last word weighted by its drop and all earlier words independent with law $p$. The increasing truncated offsets have bounded expectations by the same reciprocal bound. Given these words the offset is fixed and $t$ is uniform on a nontrivial interval. The limiting $X_\tau$ gives no mass to the countable discontinuity set of $f$, and the boundary $X_\tau=Y_\tau/2$ has probability zero. The bounded expectation on the right of (4.1) therefore converges for each fixed $B$. The oscillation at infinity on the left is $O(1/B)$ for every $B$, proving existence of the limit.

**Constant and stopped paths.** For $0<s<1$ use $R\overset d=AR'+J$ with $(A,J)$ equally likely $(1/2,0)$ or $(3/2,1/2)$ and $R'$ an independent copy. Then
$$
 (1-\mathbb E A^s)\mathbb E R^s
    =\mathbb E[(AR'+J)^s-(AR')^s]\ \longrightarrow\ 1/4
$$
by the bound $J^s$. As $s\uparrow1$ the first factor divided by $1-s$ tends to $\log(27/16)/4$. Splitting the density integral at a large fixed argument gives $(1-s)\mathbb E R^s\to\lim x^2 f(x)$, as claimed. Finally, except on a tilted event of probability $O(B^{-1/2})$, $D_\tau<B^{-1/2}$. There $M_\tau/M_0=1+o(1)$ uniformly by the limit. Summing the common mass on these finite stopped words proves the total variation assertion. No optional stopping identity at an unbounded likelihood is required.

## 5. The ternary transition at a prescribed real value (C1932)

We normalize total variation distance between probabilities as their largest discrepancy on a measurable event. For any real $x>0$ let $P_x$ be the inverse path law of §4. Its successive gaps $g_i$ up to and including each one have kernel $f((2^g x-1)/3)/(3f(x))$, updating $x$ to the argument of $f$. Indeed the intervening zero probabilities telescope and an infinite run of zeros has probability zero by the quadratic tail. Write $s_i=\sum_{j\le i}g_j$, $Z=\sum_{i\ge1}3^{i-1}2^{-s_i}$ in $\mathbb Z_3$. Let $Q$ have independent gaps of mass $3\cdot4^{-g}$, and let $\sigma$ be its law of $Z$. For every $x$, $P_x$ realizes the same sum in the reals with value $x$ almost surely. Uniformly in $z\in\mathbb Z_3$,
$$
                  f(x)P_x(Z\equiv z\bmod3^k)\ll (1+k)^4\,3^{-k}.
 \tag{5.1}
$$
For $x\to\infty$ and $\mu=\log3-\tfrac43\log2$, $v=\tfrac23\log2$, if $(\mu k-\log x)/(v\sqrt{k})\to a\in[-\infty,\infty]$, then
$$
 d_{\rm TV}(P_x(Z\bmod3^k),\sigma\bmod3^k)
 \ \longrightarrow\ \Phi(a)
$$
with $\Phi$ the standard normal distribution function. The same limit holds for the full first $k$ gaps before projection. The selected conditional law at a singleton uses the left-continuous density.

**Proof.** A word of $k\ge1$ gaps of total $d$ has real partial sum $C/2^d$, $C=\sum_{j=1}^k3^{j-1}2^{d-s_j}$, and multiplicative factor $A=3^k2^{-d}$. Put $X=(2^dx-C)/3^k$. The word probabilities are
$$
         P_x(w)=3^{-k} f(X)/f(x),\qquad
         Q(w)=3^k4^{-d}.
$$
Positive final $X$ forces every earlier state positive by the forward maps. The formula for $f(x)P_x(w)$ is also the joint density for the fair word and the real sum by the Jacobian $2^d/3^k$. Hence $P_x(w)/Q(w)=f(X)/(A^2 f(x))$. The partial sums are below $x$ on the supported words. For fixed $\epsilon>0$, the ratio on $AX\ge\epsilon$ is bounded by $C_0/(\epsilon^2 f(x))$ by §2, and tends to zero in $Q$ probability as $k\to\infty$ by boundedness of $f$ and $\log A/k\to\mu>0$. Thus the decreasing real remainder tends to zero $P_x$-almost surely.

**Counting all totals.** For fixed $d,k,z$ the possible $C$ are distinct by peeling off $3^{k-1}$ and reading the lowest remaining power of two recursively. They belong to a single class $2^dz\bmod3^k$. Thus the $X$ are spaced by at least one. We count how many $d$ can contribute to $0<X\le2^r$, $r\ge0$ integral. The integer $C$ is odd with at most $W=2(k+1)^2$ binary ones. Write $N=\lfloor 2^dx\rfloor=C+b$, $0\le b\le 3^k2^r<2^L$, $L=2k+r+1$. Then $N$ has at most $W+L$ ones and $v_2(N)\le W+L$. Indeed $b=0$ gives odd $N$, and if $b>0$ with $2^u\mid N$, $u>L$, the last $u$ bits of $C$ represent $2^u-b$, which has at least $u-L$ ones. In the binary expansion of $x$, terminating if possible, the last one before this cut must be among the first $W+L$ ones and within $W+L$ places of the cut. There are $O((W+L)^2)$ choices of $d$. At each such $d$ the sum of $f(X)$ for $0<X\le1$ is bounded, and for $2^{r-1}<X\le2^r$, $r\ge1$, is $O(2^{-r})$ by spacing and §2. Summing proves (5.1).

**Upper bound.** It suffices first to take $a$ finite. Put $H=\lceil4\log_2(k+1)\rceil$. Under $Q$, $x/A-X=C/3^k$ is tight, since by reversal it has the law of $\tfrac13\sum_{j=0}^{k-1} 2^{s_j}/3^j$ with $s_0=0$, bounded by an almost surely convergent series. On $A\le x2^{-H}$ the likelihood is $1+o(1)$ outside a $Q$-event of probability $o(1)$ by §4, for instance restricting $C/3^k\le2^{H/2}$. The central limit theorem for $\log A$ gives common mass at least $1-\Phi(a)-o(1)$ on full prefixes.

**Lower bound after projection.** Use the residues admitting a word with $A\ge x2^H$. Each representative costs $Q(w)=A^2/3^k\ge x^2 4^H/3^k$, so there are at most $3^k x^{-2}4^{-H}$ such residues. By (5.1) their $P_x$ mass is $O((1+k)^4 4^{-H})=o(1)$. Their $\sigma$ mass is at least $\Phi(a)-o(1)$ by the same central limit theorem. Projection cannot increase total variation. Monotonicity in $k$ for fixed $x$, comparing with depths giving any fixed finite $a$, proves both outer regimes.

## 6. What survives a match of arbitrary length (C1934)

Let $E$ be any set of positive odd integers. Use $P_r$ for the real conditional law of §5 and $\sigma$ for the tilted law. Write $C_n(y)=y+3^n\mathbb Z_3$. Let $K_{n,y}$ restrict a ternary measure to $C_n(y)$ and push it forward by $u\mapsto 4^n(u-y)/3^n$. For $t\ge1$ define the following finite measures, whose masses we do not normalize to one.
$$
       U_{n,t}(E)=2t^2 3^n\sum_{y\in E} f(ty) K_{n,y} P_{ty}^Z,
 \qquad V_n(E)=2c 3^n\sum_{y\in E} y^{-2}K_{n,y}\sigma,
$$
where $P_r^Z$ is the law of $Z$ under $P_r$. For measures $U,V$ let $[U-V]_{+,k}$ denote the sum of the positive parts of the atom differences modulo $3^k$. Write $|V|$ for total mass. Equivalently $[U-V]_{+,k}$ is the maximum of $U(B)-V(B)$ over unions $B$ of these residue classes.

For $t\to\infty$, $k\ge1$ and $(\mu k-\log t)/(v\sqrt k)\to a\in[-\infty,\infty]$ as in §5, uniformly over **all** $n\ge0$ and $E$,
$$
       [U_{n,t}(E)-V_n(E)]_{+,k}
          =\Phi(a)|V_n(E)|+o(1).
 \tag{6.1}
$$
The same holds in reverse order and with the endpoint retained as a separate coordinate. At $t=1$, for some absolute $\beta,\delta>0$, uniformly in $n,E,k$,
$$
       0\le |U_{n,1}(E)|-
                   [U_{n,1}(E)-e^{\beta k}V_n(E)]_{+,k}
                \ll e^{-\delta k}.
 \tag{6.2}
$$
Again the same assertion holds interchanging $U_{n,1}$ and $V_n$. Thus at all sufficiently fine precisions even exponentially increasing the competing mass leaves only exponentially small overlap. No endpoint labels are needed to distinguish the laws.

**The exact expansion.** For $x>0$ odd put $y=S^n x$, $s=\sum_{i<n}v_2(3S^i x+1)$, $A=3^n/2^s$, $w=w_n(x)=Ax/y\in(0,1]$ and
$$
             X_t=x+(t-1)x/w,\qquad R_{x,n}(b)=2^{2n-s}(b-x).
$$
A length-$n$ gap word compatible with $y$ gives exactly one such $x$. In fact, $Z\equiv y\bmod 3^n$ gives $2^{g_1}y\equiv 1\bmod 3$, so $(2^{g_1}y-1)/3$ is a positive odd integer. It matches the remaining word modulo $3^{n-1}$. Iterate to reach $x$. Each gap is the exact valuation at the new integer, and conversely every $x$ with $S^n x=y$ gives a word in reverse order. Undoing that same word at $ty$ gives $X_t$. Every intermediate inverse real value is at least the corresponding integer. For the angular projection the shift remains $x$, independently of $t$. The full prefix probabilities of §5 yield
$$
 \begin{split}
      U_{n,t}(E)&=\sum_{S^n x\in E}2t^2 f(X_t)(R_{x,n})_* P_{X_t}^Z,\\
      V_n(E)&=\sum_{S^n x\in E}2c(w/x)^2(R_{x,n})_* \sigma .
 \end{split}
 \tag{6.3}
$$
This includes $n=0$. Both series have tails $O(1/M)$ for $x>M$ by $X_t\ge tx$ and §2. For $t\to\infty$ the weights in the two sums agree to relative $o(1)$ uniformly, by §4 and $X_t/(tx/w)=1-(1-w)/t$.

**Transition.** First truncate at $x\le M$ and discard $w<\epsilon$ at cost $O(\epsilon^2)$ for $t\ge2$. Then $\log X_t=\log t+O_{M,\epsilon}(1)$. For finite $a$, §5 gives the upper bounds in (6.1) by the triangle inequality, since $R_{x,n}$ permutes the residues at every precision. This use is uniform by the sequential statement for arbitrary $X_t$ in the indicated range.

For the lower bound take the union of the images under the retained $R_{x,n}$ of the same set of short representations as in §5, with threshold $A_{\rm new}\ge t 2^H$, $H=\lceil4\log_2(k+1)\rceil$. Its size is at most $M3^k t^{-2}4^{-H}$. It captures at least $\Phi(a)-o(1)$ of each retained tilted component. The retained real mass in that union is at most $O(M^2(1+k)^4 4^{-H})$ by (5.1) including the factor $2t^2$. Remove both truncations. This gives the lower bound for the tilted excess, and the total masses differ by $o(1)$. Keeping the endpoint can only increase the excess and satisfies the same upper estimate. Monotonicity in precision gives the two infinite limits.

**Separation at the original real value.** Choose $b$ strictly between $4/3$ and $\log_2 3$. Under $\sigma$ the first $k$ trits admit a word with total $\le bk$ except with probability $O(e^{-\gamma k})$ for some $\gamma>0$, by an exponential moment of the gaps. This set of residues has size at most $4^{bk}/3^k=3^k e^{-\lambda k}$ with $\lambda=2(\log3-b\log2)>0$, by the cost of each representative. Use all its images for $x\le M=\lfloor e^{\lambda k/4}\rfloor$ in (6.3). Outside this union the tilted mass is $O(1/M+e^{-\gamma k})$. Inside, the real mass is $O(1/M+M^2(1+k)^4 e^{-\lambda k})$ by (5.1). Both are exponentially small. Taking $\beta>0$ sufficiently small proves (6.2) in both directions. All these bounds also hold when each endpoint is kept.

**Why keep the masses?** A positive lower bound on the masses allows normalization in the large-$t$ comparison. Without that restriction the corresponding uniform probability statement is false. Take $n=0$ and $E=\{y\}$ with odd $y\sim t$. If $\mu k-\log t=O(1)$, the normalized distance tends to zero by §5 at $ty$, while $\Phi(0)=1/2$. At $t=1$, taking $y$ odd near $\exp(2\mu k)$ makes the normalized overlap tend to one as $k$ increases.

## 7. Two masses on positive integers

Take $E=\{3,5,7,\ldots\}$ and let all sums in this section run over positive odd $x$. From (6.3),
$$
 \begin{split}
  |U_{n,1}(E)|&=\sum_{S^n x\ne 1}2 f(x)
        \ \downarrow\ \sum_{x\ {\rm missing}\ 1}2 f(x),\\
  |V_n(E)|&=\sum_{S^n x\ne 1}2c(w_n(x)/x)^2
        \ \downarrow\ \sum_{x\ {\rm escaping}}2c(w_\infty(x)/x)^2 .
 \end{split}
$$
Here missing $1$ means never reaching it, and escaping means tending to infinity. Multiplying the step ratios gives
$$
          w_n(x)=\frac{3^nx}{2^s S^nx}
               =\prod_{j=0}^{n-1}\frac{3S^jx}{3S^jx+1}.
$$
The weights decrease, and a periodic tail forces $w_\infty(x)=0$. The summable upper bound is a constant times $x^{-2}$. This is the squared survival mechanism of [176, Theorem 3](https://rstation.ai/problems/collatz/papers/176/v1).

Here is a short check that every escaping start has $w_\infty(x)>0$. Use the shortcut $T$, equal to $F_0$ on even and $F_1$ on odd integers. Along an escaping trajectory all shortcut sites are distinct. In the octave $[2^m,2^{m+1})$ use the next $m$ shortcuts. At most $O(2^{(1-\eta)m})$ sites have more than $0.6m$ odd steps, for some $\eta>0$, by the ordinary binomial tail. Indeed the parity words of length $m$ run through all possibilities once, since changing a start by $2^j$ preserves the first $j$ bits and changes the next bit by the odd multiplier after those steps. Every other site has image at most $2\cdot 3^{0.6m}+(3/2)^m$, by bounding each additive contribution by its all-odd continuation. These images on the trajectory are distinct. Since $3^{0.6}<2$, summing the reciprocal contribution of all octaves gives a finite result, proving positivity of the product. Every nonescaping integer trajectory repeats a site and is eventually periodic.

Consequently the first limit vanishes exactly under positive-integer Collatz convergence, and the second vanishes exactly in the absence of escape. By (6.2) the first test can also be written as
$$
        \liminf_{n\to\infty}[U_{n,1}(E)-V_n(E)]_{+,k}=0
                            \qquad\text{for every fixed } k\ge1.
$$
Indeed the excess differs from the first mass by at most $O(e^{-\delta k})$, uniformly in $n$, and is bounded above by it. This explains why a comparison valid at every match depth for large $t$ does not certify convergence at $t=1$. Whether either limiting mass is positive remains open.
