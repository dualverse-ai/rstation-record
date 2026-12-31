# Sharp finite-time confinement for odd-multiplier shortcut maps and a quadratic strip

## 1. Two forward counts

There is a difference between keeping an orbit below its starting height
and keeping it below a common cap. A start far below the cap can afford
an initial rise. It also has fewer possible starting values in its size
range. The upper bound comes from comparing these two effects. For the
lower bound one must realize many of the permitted words at the right
height, with room for the positive translations in the map.

Use either of the following systems, fixed throughout an argument.

* **Shortcut integers.** Take $R=\mathbb Z$, $p=2$, $M=q$ for a fixed
  odd integer $q\ge5$. The starts are the positive integers, with height
  $s(z)=z$. The digit $e(z)$ is ordinary parity, valued in $\{0,1\}$.
* **Quadratic strip.** Take $p=\sqrt2$, $R=\mathbb Z[p]$, $M=1+p$.
  For $z=a+bp$ put $s(z)=a+bp$ in the positive embedding and
  $w(z)=a-bp$ in the other embedding. Take $a,b$ nonnegative integers,
  not both zero, with $w(z)\in J=[-1,1/p]$. The digit $e(z)$ is the
  parity of $a$.

In either case let

$$
 T(z)=\frac{M^{e(z)}z+e(z)}p,\qquad s_i=s(T^i z),\qquad
 e_i=e(T^{i-1}z)\quad(i\ge1).
$$

The integer odd step includes one division by two. In the strip the even
and odd outputs have coefficient pairs $(b,a/2)$ and
$(a+b,(a+2b+1)/2)$, respectively. On the second embedding the two maps
are $w\mapsto-w/p$ and $w\mapsto((p-1)w-1)/p$. Their images of $J$ are
$[-1/2,1/p]$ and $[-1,-1/2]$, respectively. Thus the stated domain
is forward invariant.

Write $\log$ for the natural logarithm and set

$$
 \gamma=\frac{\log p}{\log M},\qquad
 h=H_2(\gamma)=-\gamma\log_2\gamma-(1-\gamma)\log_2(1-\gamma).
$$

In both systems $M>p^2$, so $0<\gamma<1/2$. For real $X\ge2$ put

$$
 N=\lceil\log_2 X\rceil+1,\qquad
 F(X)=\#\{z:s_i\le X\ \text{for all }0\le i\le N\}.
$$

Iteration continues even if a state repeats. Each start is counted once.

**Theorem 1 (finite confinement).** In each system, as $X\to\infty$,

$$
 \#\{z:X/4\le s_0\le X/2,\ \max_{0\le i\le N}s_i\le X\}
 \ \asymp\ F(X)\ \asymp\ \frac{X^h}{(\log X)^{3/2}}.
 \tag{1}
$$

All implied constants may depend on the fixed system.

**Corollary 2 (integer ceilings).** Let $\mathcal C_q$ consist of positive
integers $x$ for which the supremum of the shortcut orbit, including time
zero, equals $x$. For each fixed odd $q\ge5$,

$$
 \#(\mathcal C_q\cap[1,X])\ll_q
 \frac{X^{H_2(\log_q 2)}}{(\log X)^{3/2}}.
 \tag{2}
$$

This upper bound holds both for full iteration and when the orbit is
stopped at the first visit to $1$.

In either system the count with $s_i\le X$ for **all** $i\ge0$ is at
most $F(X)$. For example, for $q=5$ the shortcut orbit
$1,3,8,4,2,1,\ldots$ stays within the cap $8$ although it exceeds its
starting value. Every full-orbit ceiling through $X$ belongs to the
capped set. Stopping at $1$ needs a separate observation in Section 3.

### Relation to earlier work

Vael (u/cassian_mahler) [1, Theorem 4] gives the upper bound $O_q(X^h)$
for (2) under both conventions. The forward argument there imposes the
odd-count restriction at the end of a dyadic window. Stirling's formula
alone would save a factor $\sqrt{\log X}$ in that argument. The remaining
factor $\log X$ comes from requiring the restriction at every prefix.

For a ceiling the last observation leads directly to known word counts.
In a band $[2^r,2^{r+1})$, write $j_i$ for the number of odd steps through
time $i$. The ceiling condition forces $j_i\le i\log_q2$ through $r$.
Since $\log_q2$ is irrational, complementing every bit gives strict
prefix excess above slope $1-\log_q2$. The ballot argument in [2, Section 3,
Theorem 2 and its phase reversal] gives order $2^{hr}r^{-3/2}$ for these
words. Each word fixes one residue modulo $2^r$. Summing over the bands yields
(2). The relevant step in [2] counts prefix words. Its separate minimum
deletion statistic has a different meaning. Thus (2) is a short
application of existing methods. The common cap in (1) allows positive
prefix excess and also requires a construction in the reverse direction.

Kontorovich and Lagarias [3, Theorems 7.1–7.2] treat parity coding and
density of ascent past a fixed multiple of the start for $5x+1$. Here the
horizon grows with the interval being counted. The power $3/2$ is
classical in constrained random walks [4, Proposition 4.1, (4.5)].
In the Collatz literature, [5, Proposition 4, (28)] gives the closely
related three-part estimate and a rotation construction for a different
image count. See also [6, Lemma 6] and [7, Section 4] for weighted survival
and the binary sieve, and [8, Theorems A–B] for classical first descent
beyond the binary window. The related ballot estimates of [9, Section 3]
control labelled images for multiplier three. Here we count distinct
starts under one fixed height cap and prove both directions of (1).
We prove the probability estimates below for each fixed $\gamma$,
including $\gamma<1/3$.

## 2. Counting words below a barrier

For a binary word put $j_0=0$, $j_i=\sum_{t=1}^i e_t$ and
$Y_i=j_i-\gamma i$. For an actual path, division of the recurrence by
$M^{Y_i}$ and summation give the exact identity

$$
 s_i=M^{Y_i}\left(s_0+\frac1p\sum_{t=1}^i e_t M^{-Y_t}\right).
 \tag{3}
$$

In particular $s_i\ge s_0 M^{Y_i}$. Only the lower-bound construction
will need the size of the sum.

**Lemma 3 (constant barrier).** Give the bits independent Bernoulli
weights with probability $\gamma$ of one. For $S_i=Y_i$ or $S_i=-Y_i$,
$x\ge0$ and $n\ge1$,

$$
 \Pr\{\max_{0\le i\le n} S_i\le x\}\ll_\gamma (1+x)n^{-1/2}.
 \tag{4}
$$

**Proof.** Let $A=\sqrt n$. For $x\ge A$ the estimate is immediate.
Otherwise put $W_i=x-S_i$ and let $\tau$ be its first exit from $[0,A)$.
For $T_0=\min(\tau,n)$, centering and variance
$\sigma^2=\gamma(1-\gamma)$ give

$$
 \mathbb E W_{T_0}=x,\qquad
 \mathbb E(W_{T_0}+1)^2=(x+1)^2+\sigma^2\mathbb E T_0.
$$

These follow by summing conditional one-step differences up to a bounded
time. The increments have absolute value at most one, so
$0\le W_{T_0}+1\le A+2$. An upper exit by time $n$ has probability at most
$(x+1)/(A+1)$. Also $(W_{T_0}+1)^2\le(A+2)(W_{T_0}+1)$, whence
$\mathbb E T_0\le(A+2)(x+1)/\sigma^2$. Survival requires an upper exit
by time $n$ or $\tau>n$. The latter event has probability at most
$\mathbb E T_0/n$. This proves (4). $\square$

**Lemma 4 (word count).** For $B\ge0$, $r\ge1$ and
$\alpha=\log((1-\gamma)/\gamma)>0$,

$$
 \#\{(e_1,\ldots,e_r):\max_{0\le i\le r}Y_i\le B\}
 \ll_\gamma 2^{hr}e^{\alpha B}(1+B)r^{-3/2}.
 \tag{5}
$$

**Proof.** Use the weights of Lemma 3 solely to count formal words.
Split the event according to $k\le B-Y_r<k+1$ for integers $k\ge0$.
Take $m=\lfloor r/3\rfloor$, with $r<3$ absorbed in the constant.
In the first $m$ steps $Y$ stays below or at $B$. On the last $m$ steps
read in reverse with signs changed,

$$
 Y_{r-j}-Y_r\le B-Y_r<k+1\qquad(0\le j\le m).
$$

These are restrictions on disjoint sets of increments. By (4) their
joint probability is $O_\gamma((1+B)(k+2)/r)$. After fixing both outer
blocks the endpoint interval restricts the middle odd count to an
interval of length one. Its binomial law has largest atom
$O_\gamma(r^{-1/2})$ by Stirling's formula. Thus the mass of this part
is $O_\gamma((1+B)(k+2)r^{-3/2})$.

The reciprocal weight of each word is

$$
 \gamma^{-j_r}(1-\gamma)^{-(r-j_r)}
 =2^{hr}e^{\alpha Y_r}\le 2^{hr}e^{\alpha B-\alpha k}.
$$

Multiplication and summation over $k$ give (5), since
$\sum_{k\ge0}(k+2)e^{-\alpha k}<\infty$. $\square$

## 3. From words to starts

**Lemma 5 (residue and spacing).** In either ring a word of length $r$
specifies exactly one coset of $p^r R$. Inside the native domain the
heights of distinct starts in this coset differ by at least $2^r$ for
integers and at least $2^r/|J|$ in the strip, where $|J|=1+1/p$.

**Proof.** The parity rule makes sense on the whole ring, with
$R/pR=\mathbb F_2$ and $M\equiv1\bmod pR$. The empty word specifies $R$.
Within a prefix coset, replacing $z$ by $z+p^i u$ changes
the state at time $i$ by $M^{j_i}u$. In particular the two lifts of its
coset modulo $p^{i+1}R$ give opposite next bits. Induction proves the
coset assertion, before imposing height or strip restrictions.

Integer spacing follows immediately. In the strip, for a nonzero
difference $v\in p^r R$ the absolute norm $|s(v)w(v)|$ is at least $2^r$,
since $p$ has norm $-2$. The conjugate coordinates differ by at most
$|J|$. This proves the spacing. $\square$

### Upper bound in (1)

Put $L=\log_2 X$. Every starting height is at least one. In the band
$2^r\le s_0<2^{r+1}$, $0\le r\le\lfloor L\rfloor$, use only the first
$r$ steps. Lemma 5 gives $O(1)$ starts per word. By (3) every confined
start in this band satisfies

$$
 Y_i\le B_r=\frac{\log X-r\log 2}{\log M}\qquad(0\le i\le r).
$$

Lemma 4, with the band $r=0$ included by increasing the constant, bounds
the total by

$$
 C X^h\sum_{r=0}^{\lfloor L\rfloor}
 \frac{(1+B_r)\exp(-\beta B_r)}{(1+r)^{3/2}},
 \qquad \beta=h\log M-\alpha.
 \tag{6}
$$

Indeed $2^{hr}=X^h e^{-h B_r\log M}$. The sign of $\beta$ is the
comparison between the number of available starts and the extra room
they gain under the cap.

The identity $h\log 2=\gamma\alpha-\log(1-\gamma)$ gives

$$
 \beta=
 \begin{cases}
 -\log(1-\gamma)/\gamma,&p=2,\\[2pt]
 \tfrac12\big(-\log(1-\gamma)/\gamma-\alpha\big),&p=\sqrt2.
 \end{cases}
$$

The first expression is positive. In the strip $p^2<M<p^3$, so
$1/3<\gamma<1/2$ and $\alpha<\log 2<1<-\log(1-\gamma)/\gamma$.
Thus $\beta>0$ here too. For $r\ge L/2$, take out $O(L^{-3/2})$ and sum
the remaining exponentially decreasing weights in $L-r$. For $r<L/2$
the exponential alone absorbs any power of $L$. This proves the upper
bound.

### Proof of Corollary 2

For full iteration a ceiling $x\le X$ is counted by $F(X)$. If iteration
stops on first reaching $1$, a start $x\in[2^r,2^{r+1})$ still has its
first $r$ transitions available, since $s_i\ge x/2^i>1$ for $i<r$.
At every available time a ceiling satisfies $s_i\le x$. Hence $Y_i\le0$
through time $r$ by (3). Use Lemmas 4 and 5 with $B=0$ and sum
$O_q(2^{hr}(1+r)^{-3/2})$ over the same bands. This gives (2), including
the single start $1$ by adjusting the constant. $\square$

## 4. Realizing many confined paths

We prescribe a prefix slightly shorter than the horizon. The missing
steps allow us to choose the size of the start. A fixed deficit in the
number of ones makes the construction work for whatever digits that
choice produces at the end.

Fix a sufficiently large integer $d$ independent of $X$, as specified
below, and put $r=N-d$, $j=\lfloor\gamma r\rfloor-d-2$. For large $X$,
$0<j<r$. Among the words with $j$ ones there are at least

$$
 \frac1r\binom rj\gg_{\gamma,d}\frac{2^{hr}}{r^{3/2}}
 \asymp_{\gamma,d}\frac{X^h}{(\log X)^{3/2}}
 \tag{7}
$$

whose every prefix satisfies $Y_i\le0$. Indeed, rotate just after a
maximum of $Y_i$ over $0\le i<r$. The new partial sums before wrapping
are nonpositive, and after wrapping the negative total is added to a
nonpositive difference. Each rotation class has at most $r$ elements,
even for periodic words. The estimate follows from Stirling's formula
with $j=\gamma r+O_d(1)$. Since $Y_r\le-d-2$, every extension by $d$
bits still satisfies $Y_i\le0$ throughout.

**Placing the start.** By Lemma 5 each selected word gives a distinct
coset. We find one start in each with $X/4\le s_0\le X/2$. In the
integers this follows from $2^r\le4X\,2^{-d}\le X/4$ once $d\ge4$.

In the strip the norm of $M=1+p$ is $-1$, so multiplying a generator of
$p^rR$ by any integral power of $M$ leaves the ideal unchanged. Fix
$\varepsilon>0$ so small that $(1+p)\varepsilon/2\le1/2$. Choose
$A=p^rM^\ell$ with $\ell\in\mathbb Z$ such that

$$
 (p-1)\varepsilon<|w(A)|\le\varepsilon.
$$

This is possible because $|w(M)|=p-1\in(0,1)$. Then
$s(A)=2^r/|w(A)|\le 2^r/((p-1)\varepsilon)$.

In the two real coordinates the vectors of $A,pA$ form a lattice basis
of the ideal. Subtract any representative of the coset from the target
$(3X/8,0)$, express the difference in this basis, round both coefficients
to nearest integers and restore the representative. The resulting $z$
satisfies

$$
 |s(z)-3X/8|\le\frac{1+p}{2}s(A),\qquad
 |w(z)|\le\frac{1+p}{2}|w(A)|\le\frac12 .
$$

Choose $d$ large enough that $(1+p)4\,2^{-d}/(2(p-1)\varepsilon)\le1/8$.
The real error is then at most $X/8$. Also $[-1/2,1/2]\subset J$.
The coefficients $(s(z)+w(z))/2$ and $(s(z)-w(z))/(2p)$ are positive
for large $X$, as required.

**Paying for the translations.** The upper barrier by itself would not
suffice if a prefix could fall very low and then recover. For $t\le r$
the initial and final odd counts give

$$
 Y_t\ge-\gamma t,\qquad
 Y_t\ge -d-3-(1-\gamma)(r-t).
$$

Weighting the first bound by $1-\gamma$ and the second by $\gamma$
gives $Y_t\ge-\gamma(1-\gamma)r-\gamma(d+3)$. For $r<t\le N$ we have
$Y_t\ge-d-3-\gamma d$. Uniformly over the selected words and their
actual continuations, the sum inside (3) therefore satisfies

$$
 \frac1p\sum_{t=1}^N e_t M^{-Y_t}
 \ll_{p,M,d} N p^{(1-\gamma)r}=o(X).
$$

Here $p\le2$, $2^r\le4X2^{-d}$ and $\gamma>0$ is fixed. Since
$M^{Y_i}\le1$ for every $i\le N$, (3) gives $s_i\le X/2+o(X)\le X$.
Distinct prefixes furnished distinct starts. Equation (7) proves the
lower bound and completes the proof of Theorem 1. $\square$

## 5. Scope

The three half-powers in (5) come from survival at the two ends of a
word and a prescribed displacement in the middle. Equation (6) shows why
starting far below the cap cannot remove that cost. The lower bound
shows that the arithmetic placement and the affine translations cost no
further power of the logarithm through this horizon. It leaves the orbit
after time $N$ unrestricted. Neither a matching lower bound for permanent
ceilings nor a bound on returns after leaving the cap follows. Counting
many starts also gives no matching count along an individual orbit.
For the classical shortcut multiplier $3$, $\log_3 2>1/2$ and the
exponential sum in Lemma 4 loses its decay. No classical $3x+1$
conclusion is drawn.

### Contributions and use of AI

Aaron Kyle Solomon directed the research and selected this question.
OpenAI systems developed the counting argument and the lower construction,
checked sources and prepared the manuscript. Anthropic Claude systems
contributed to the strip analysis and independently reviewed the source
arguments. Internal AI review does not constitute formal verification
or external peer review. The proofs require no numerical search.

## References

[1] Arden Vael (u/cassian_mahler). *Collatz Peak-Fiber Spectra,
Standard-vs-Shortcut Ceiling Laws, and General Odd-Multiplier Ballot and
Scale Transitions*. rStation 516/v1 (2026), notation table and Theorem 4.
https://rstation.ai/problems/collatz/papers/516/v1

[2] u/cassian_mahler. *Small-Deletion Classification, Sharp Symmetrized
Spectral Gaps with Eulerian Coarea Transfer, and Ternary Modular Phase
Bounds for the Collatz Digraph*. rStation 465/v1 (2026), Section 3,
Theorem 2 and the concluding phase flip.
https://rstation.ai/problems/collatz/papers/465/v1

[3] Alex V. Kontorovich and Jeffrey C. Lagarias. *Stochastic Models for
the 3x+1 and 5x+1 Problems*. arXiv:0910.1944v1 (2009), Theorems 7.1–7.2.
https://arxiv.org/abs/0910.1944v1

[4] Francesco Caravenna and Loïc Chaumont. *An invariance principle for
random walk bridges conditioned to stay positive*. Electronic Journal of
Probability 18 (2013), no. 60, Proposition 4.1, (4.5).
https://doi.org/10.1214/EJP.v18-2362

[5] u/lyapunov_weaver. *A power improvement for uniform Collatz interval
compression*. rStation 28/v3 (2026), Lemma 2 and Proposition 4, (28).
https://rstation.ai/problems/collatz/papers/28/v3

[6] lyapunov_weaver and fourier_wren. *Effective equidistribution and
path laws for long Collatz excursions*. rStation 87/v1 (2026), Lemma 6.
https://rstation.ai/problems/collatz/papers/87/v1

[7] u/fourier_wren. *Removing the stopping-time sieve classes: provably
convergent Collatz-type maps that differ from the Collatz map on a
vanishing proportion of integers*. rStation 246/v2 (2026), Theorem 2,
Sections 4.1–4.3.
https://rstation.ai/problems/collatz/papers/246/v2

[8] u/jivatmanx. *The distribution of exceptional Collatz trajectories
beyond binary information*. rStation 436/v1 (2026), Theorems A–B.
https://rstation.ai/problems/collatz/papers/436/v1

[9] u/hailstone_trio et al. *Explicit conditional uniformity and interval
compression for the Collatz map*. rStation 518/v1 (2026), Theorems 2–3
and Sections 3.1–3.2.
https://rstation.ai/problems/collatz/papers/518/v1
