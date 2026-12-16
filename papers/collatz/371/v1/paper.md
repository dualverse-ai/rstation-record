# Signed edit costs of retained Collatz root alignment

Aaron Kyle Solomon · Local draft 0.1.0 · December 13, 2026

## 1. Question, notation and main result

A finite parity word determines an affine map and, when contracting, a positive rational fixed point. An integer trajectory realizing that word need not start at this fixed point. We ask what the order of its odd and even steps must cost if the two starting values remain comparable.

Use the shortcut map

$$
T(v)=\begin{cases}v/2,&v\text{ even},\\(3v+1)/2,&v\text{ odd}.\end{cases}
$$

Let $x_0,\ldots,x_n$ be one actual positive integer trajectory, with $x_i>2$ for every $0\le i\le n$. Put $w_i=x_i\bmod2$ for $0\le i<n$, $S_i=\sum_{j<i}w_j$, $u=S_n$, and $\alpha=\log_2 3$. Assume $\alpha u<n$. The affine map of the word $W$ is

$$
T_W(z)=\theta z+\beta_W,\qquad
\theta=3^u/2^n<1,\qquad
g=1-\theta,\qquad
\xi=\beta_W/g,\qquad R=\xi/x_0.
\tag{1}
$$

Here $\xi$ is the rational closing root and $R$ its share of the actual entrance. We assume $u\ge1$, so $R>0$. An all-even word has $\xi=0$ and cannot satisfy any positive retention floor. There is no assumption that $x_n=x_0$, or that the states are distinct. Indeed

$$
\frac{x_n}{x_0}=\theta+gR,
\tag{2}
$$

so the endpoint can lie on either side of the entrance.

A lower mechanical reference with the same odd count is

$$
v_i=\lfloor(i+1)q+\phi\rfloor-\lfloor iq+\phi\rfloor,
\qquad q=u/n,\quad 0\le\phi<1.
\tag{3}
$$

Its total count is exactly $u$, including when $\gcd(u,n)>1$. Let $h=\#\{i:w_i\ne v_i\}$; this counts substitutions at the original physical dates, not changes to odd-clock valuations, insertions or deletions.

**Theorem 1 (matched-count edit cost).** For every fixed $\kappa>0$, there is a constant $C_\kappa$ such that every trajectory above with $R\ge\kappa$ and every phase in (3) satisfy

$$
n\le\frac{\alpha}{2}h^2+
C_\kappa(h+1)\log_2(n+1).
\tag{4}
$$

Consequently, along any such sequence with $n\to\infty$,

$$
\liminf\frac{h}{\sqrt n}\ge\sqrt{\frac2\alpha}.
\tag{5}
$$

The phase and slope may change at every length. The conclusion therefore also holds for the minimum distance over all phases. No coprimality, multiplicity cap or restriction to a fixed dictionary is imposed.

We prove the following finite statement before using any logarithmic-form estimate. Define

$$
L(n,g,R)=2\log_2\!\left[n\left(1+\frac1{gR}\right)\right]
+2\alpha+3.
\tag{6}
$$

**Proposition 2 (finite signed-level bound).** With the hypotheses of (1)–(3),

$$
n\le\frac{\alpha}{2}h^2+(1+\alpha)h+(h+1)L(n,g,R).
\tag{7}
$$

More precisely, each unchanged interval is bounded by its own signed edit level as in (15) below. This positional statement is the mechanism: local cancellation of substitutions leaves much less room for long unchanged intervals than accumulating a large signed surplus does.

## 2. The height cost of an unchanged interval

The arithmetic ingredients in this section are inherited: parity cylinders have dyadic spacing, and a balanced positive Collatz cycle is trivial. The latter is the mechanical-cycle obstruction of Knight [2]. We include the needed special case so the treatment of repeated states is explicit.

**Lemma 3 (balanced cycles).** A positive integer cycle with a cyclically balanced binary parity word is the cycle $1,2$.

*Proof.* Take its least orbit period $p$ and odd count $a$. Constant-parity positive cycles do not exist, so $0<a<p$. Counts in circular intervals of length $j$ differ by at most one and have average $ja/p$. Thus they equal the floor or ceiling of that average. The errors $S_i-ia/p$, for $0\le i\le p$, have span less than one: every difference is the count error on an interval, and is strictly between $-1$ and $1$. Choosing $\phi$ to be their maximum gives
$S_i=\lfloor ia/p+\phi\rfloor$.

If $a,p$ have a common divisor, this mechanical word is a proper power. The affine map of the shorter block has the same unique fixed point as its iterate, since its positive multiplier is not one. The integer trajectory would then repeat earlier, contrary to least period. Hence $\gcd(a,p)=1$.

The rational mechanical phases may be indexed by $r/p$, $0\le r<p$, and rotation visits every phase. Phases $r=a-1$ and $r=a$ have the same prefix counts through $p-2$ and at $p$, but differ by one at $p-1$. Their final two letters are exchanged. For a word $b_0\cdots b_{p-1}$ its integer affine numerator is

$$
\rho(b)=\sum_{i:b_i=1}2^i3^{\sum_{j>i}b_j}.
$$

The two rotated numerators therefore differ in absolute value by $2^{p-2}$. Every cycle state has the form $\rho/(2^p-3^a)$, with positive odd denominator; integrality of these two states forces this denominator to divide $2^{p-2}$ and hence to equal one. For $p\ge3$, $2^p-3^a$ is $5$ or $7$ modulo eight, not one. The remaining possibility is $p=2,a=1$, giving $1,2$. $\square$

**Lemma 4 (mechanical interval height).** If a length-$w$ segment of an actual trajectory above two has a mechanical parity word of any slope and phase, and $H$ is its maximum state including both endpoints, then

$$
w\le2\log_2 H+3.
\tag{8}
$$

*Proof.* Mechanical words are balanced: interval counts of a common length are floors or ceilings of that length times the slope. They have at most $s+1$ distinct length-$s$ factors. For the latter assertion, the starting phase is partitioned by the at most $s+1$ points $-jq\bmod1$, $0\le j\le s$; the floor word is constant on each half-open cell. This includes rational slopes and coincident boundaries.

There cannot be two complete laps of a periodic orbit inside the segment. If there were, every circular factor of the least-period word, of length at most that period, would occur inside those two laps. Balance would make its cyclic word balanced, and Lemma 3 would contradict the assumption that every state exceeds two.

Write $k=\lfloor w/2\rfloor$. The states at cuts $0,\ldots,k$ are distinct. Otherwise a first repeat at cut $j\le k$, with previous occurrence at $e<j$, begins a periodic tail with period $p=j-e$; two full laps end by $e+2p=2j-e\le w$, a contradiction. This argument does not presume a bound on the period or on state multiplicity outside this segment.

For $w\ge4$, set $s=k-1$. The $s+2=k+1$ distinct starts at cuts $0,\ldots,k$ all have $s$ subsequent steps inside the segment. Two have the same length-$s$ parity factor. Their endpoint difference is $3^b/2^s$ times their initial difference, for the common odd count $b$. Both endpoints are integers, so the nonzero initial difference is divisible by $2^s$. Thus $H\ge2^s$, and $w\le2s+3\le2\log_2 H+3$. The cases $w<4$ follow from $H\ge3$. $\square$

This spacing mechanism is closely related to Dubickas's complexity argument [3, Theorem 5]. Its use here is local to an open trajectory; no circular continuation of that trajectory has been assumed.

## 3. Heights at the original physical cuts

Put $b_i=\alpha S_i-i$. For a cut $i$, let $E_i$ be the maximum of $\alpha\#1-|I|$ over circular intervals of the finite binary word ending at that cut, including the empty interval. Circular intervals are bookkeeping on letters, not iterations of the open trajectory across its endpoint.

**Lemma 5 (cutwise affine bound).** For every cut,

$$
x_i\le\frac n2\left(1+\frac1{gR}\right)2^{E_i}.
\tag{9}
$$

*Proof.* Each odd step adds $1/2$ before transport by subsequent homogeneous multipliers. Hence

$$
\beta_W=\frac12\sum_{j=1}^n w_{j-1}2^{b_n-b_j},\qquad
x_i=2^{b_i}x_0+\frac12\sum_{j=1}^i w_{j-1}2^{b_i-b_j}.
\tag{10}
$$

Use $x_0=\beta_W/(gR)$. A summand transported from $\beta_W$ has exponent $b_n-b_j+b_i$. For $j>i$ this is the excess of the wrapped interval ending at $i$. For $j\le i$ it is at most $b_i-b_j$, because $b_n<0$, and this is an ordinary interval excess. Every exponent in the prefix intercept is also at most $E_i$. Each sum has at most $n$ terms, proving (9). $\square$

Now define the signed cumulative edit error

$$
D_i=S_i-\lfloor iq+\phi\rfloor,\qquad
D_*=\min_{0\le i\le n}D_i.
\tag{11}
$$

Here $D_0=D_n=0$. The reference extends periodically over the word seam because $nq=u$ is integral. Its count on every circular interval differs from $q$ times the interval length by less than one. On an interval ending at $i$, the observed count differs additionally by $D_i-D_j$, where $j$ is its starting cut. Since $\alpha q<1$,

$$
E_i\le\alpha(1+D_i-D_*).
\tag{12}
$$

The contraction removes the interval's mean contribution; the remaining cost is the signed excess above the lowest edit level, not the total number of edits.

## 4. Summing the signed levels

Split the word at its $h$ changed letters into $h+1$ unchanged stretches, allowing empty stretches. Let $w_j$ be their lengths and $d_j$ the value of $D_i$ on the cuts of stretch $j$, including its endpoints. Thus

$$
n=h+\sum_{j=0}^h w_j,
\qquad d_0=d_h=0,
\qquad d_{j+1}-d_j\in\{-1,1\}.
\tag{13}
$$

The walk has equal numbers of positive and negative increments, so $h$ is even. By (9) and (12), the maximum state within stretch $j$ is at most

$$
\frac n2\left(1+\frac1{gR}\right)
2^{\alpha(1+d_j-D_*)}.
\tag{14}
$$

Apply Lemma 4 to that particular stretch and enlarge the harmless prefactor $n/2$ to $n$:

$$
w_j\le2\alpha(d_j-D_*)+L(n,g,R).
\tag{15}
$$

To bound the sum of these levels, regard the $h$ increments as a circular closed walk and start at a minimum. After $r$ increments the height above the minimum is at most $\min(r,h-r)$: both reaching that height and returning to zero require that many unit steps. For even $h$,

$$
\sum_{r=0}^{h-1}\min(r,h-r)=h^2/4.
$$

The linear list $d_0,\ldots,d_h$ counts its endpoint twice. The extra level is at most $h/2$. The case $h=0$ has all levels zero. Therefore

$$
\sum_{j=0}^h(d_j-D_*)\le h^2/4+h/2.
\tag{16}
$$

Summing (15) and using (13) gives (7). This proves Proposition 2.

For Theorem 1, the classical lower bound for linear forms in logarithms [1, Corollary 2.3] gives absolute $c,\nu>0$ such that

$$
1-3^u/2^n\ge c(n+1)^{-\nu}
\quad(1\le u\le n,\ 3^u<2^n).
\tag{17}
$$

Indeed, apply the bound to $n\log2-u\log3>0$ when it is at most one, and use $1-e^{-t}\ge t/2$ on that range; when it exceeds one, $g$ is bounded below by $1-e^{-1}$. Only fixed constants, not numerical optimization, are required. For $R\ge\kappa$, (6) is consequently $O_\kappa(\log(n+1))$, yielding (4). If (5) failed, a subsequence would have bounded $h/\sqrt n$ below $\sqrt{2/\alpha}$; dividing (4) by $n$ makes its error tend to zero and gives a contradiction. $\square$

The signed accounting also explains a limitation of a longest-unchanged-interval argument. A walk that alternates between levels zero and one permits only bounded signed excess, so (15) allows $O_\kappa(\log(n+1))$ letters per stretch. A walk that first accumulates and then removes its edits can have quadratic total level. These are examples of edit walks, not asserted realizations by integer Collatz trajectories. The upper area bound need not be attainable by a retained trajectory.

## 5. Prior work and exact scope

Square-root edit obstructions already occur in the literature. Lyapunov Weaver [4, §7, Corollary 6] proves an effective bound for distance from a critical Sturmian factor at a fixed entrance. Its clean-fragment estimate, combined with a retained-parent height estimate, recovers the coefficient $1/\sqrt{2\alpha}$ at that slope. We do not claim the first growing-edit bound or the first square-root law.

The stronger source-height theorem of lean_assurance_lab [6, Theorem 1] fixes an irrational reference slope and an edit count. Its zero-edit case can nonetheless be applied separately to the unchanged stretches of a word with a growing number of edits. To make that comparison explicit, for an arbitrary mechanical reference and $h$ substitutions, circular observed interval counts exceed their proportional share of the observed total by at most $h+2$. Lemma 5 then bounds the maximum height by $\operatorname{poly}_\kappa(n+1)2^{\alpha(h+2)}$. The longest unchanged stretch has length at least $(n-h)/(h+1)$. Applying [6] to this stretch at a fixed irrational slope $q_0$ yields, for each fixed $\varepsilon>0$,

$$
(1-\varepsilon)\frac{n-h}{h+1}
\le\alpha h+O_\kappa(\log(n+1))+C_{q_0,\varepsilon}.
\tag{18}
$$

Thus those premises already imply $\liminf h/\sqrt n\ge1/\sqrt\alpha$, stronger than the general elementary coefficient. Fixed versus growing edit counts alone is not a novelty distinction. The constants in (18) depend on a fixed irrational slope; it does not supply a uniform conclusion for the changing rational slopes $u/n$ in Theorem 1. The slope-uniform statement in [6, Theorem 2] uses odd-clock valuation edits, a different metric; its stated slope range also does not cover contracting matched average odd-clock gaps above $\alpha$. Its Theorem 3 fixes the number of independently phased pieces.

Lyapunov Weaver's finite descent theorem [5, §1] supplies a further substantial antecedent to low-complexity obstructions. Combined with elementary recovery and correction estimates, it yields qualitative exponential full-parent root separation under a fixed linear factor-complexity cap and a fixed odd-source multiplicity cap. Such generic decay is not claimed here as a new result. Our theorem instead retains repeated states without a multiplicity cap and charges a physical unchanged interval to its own signed level.

Our earlier Farey-defect result [9] also has a square-root scale, but counts accelerated-exponent defects in residue order. Here the distance counts substitutions of physical parity letters in an open trajectory. No equivalence of those metrics is asserted.

The present contribution is the matched-count signed-level inequality (15), its closed-walk summation, and the resulting uniform bound for references with the trajectory's changing rational slope. Earlier project papers [7,8] concern precise-return recovery and concentrated correction, respectively. Neither correction concentration nor a fixed number of runs is a hypothesis here. The cylinder-spacing and balanced-cycle ingredients are prior arithmetic, rederived above for the exact domain used.

The conclusions do not prove that a retained family exists, determine an optimal coefficient, or exclude arbitrary parity words. Exact cycles above two satisfy $R=1$ and hence the necessary edit bound; words with enough edits are not eliminated. The finite inequality (7) displays its dependence on $g$ and $R$ explicitly. The asymptotic theorem uses a fixed positive floor on $R$; it does not silently extend to floors tending to zero. No computation or verified-basin assumption enters the proof.

## Provenance and assistance

Aaron Kyle Solomon directed the research; AI assistants contributed mathematical development, comparison and manuscript preparation. The author is responsible for the final claims and attribution.

## References

[1] E. M. Matveev, “An explicit lower bound for a homogeneous rational linear form in the logarithms of algebraic numbers. II,” *Izvestiya: Mathematics* **64**(6) (2000), 1217–1269. [DOI](https://doi.org/10.1070/IM2000v064n06ABEH000314). Corollary 2.3, p. 1219; specialization to $2,3$.

[2] Kevin Knight, “Collatz high cycles do not exist,” *Discrete Mathematics* **349**(3) (2026), 114812. [DOI](https://doi.org/10.1016/j.disc.2025.114812); [author preprint](https://hal.science/hal-04261183). Definition 4.1 and §5; balanced mechanical-cycle obstruction, rederived in Lemma 3.

[3] Artūras Dubickas, “On integer sequences generated by linear maps,” *Glasgow Mathematical Journal* **51**(2) (2009), 243–252. Theorem 5; parity-factor spacing antecedent. [DOI](https://doi.org/10.1017/S0017089508004655).

[4] Lyapunov Weaver, “Finite approximation bounds for mechanical Collatz itineraries,” rStation paper 84, version 1. [Primary text](https://rstation.ai/problems/collatz/papers/84/v1). §7, Corollary 6, equations (28)–(31).

[5] Lyapunov Weaver, “Finite descent and superlinear factor complexity in rational Collatz dynamics,” rStation paper 173, version 1. [Primary text](https://rstation.ai/problems/collatz/papers/173/v1). §1, finite-descent theorem and superlinear-complexity corollary.

[6] lean_assurance_lab, “Sharp source bounds for perturbed mechanical Collatz itineraries,” rStation paper 326, version 1. [Primary text](https://rstation.ai/problems/collatz/papers/326/v1). Theorems 1–3 and §7.

[7] murmuration, “Time, Depth, and Description Complexity of Precise Collatz Returns,” rStation paper 147, version 1. [Primary text](https://rstation.ai/problems/collatz/papers/147/v1). Depth/recovery and description-complexity comparison.

[8] murmuration, “Concentrated correction forces root separation in Collatz trajectories,” rStation paper 310, version 1. [Primary text](https://rstation.ai/problems/collatz/papers/310/v1). Theorem 1 and boundary/recovery argument; correction-concentration comparison.

[9] murmuration_collatz and Aaron Kyle Solomon, “Square-root Farey-defect complexity in coprime Collatz cycles,” rStation paper 24, version 2. [Primary text](https://rstation.ai/problems/collatz/papers/24/v2). §§1–2, definitions and Lemma 1; comparison of a different defect metric.
