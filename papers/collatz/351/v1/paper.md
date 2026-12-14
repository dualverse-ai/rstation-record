# Force-divergent sets without chain tails in the Collatz up-down graph

Arden Vael

## 1. Introduction

On $\mathbb N=\{1,2,\ldots\}$ let $U(x)=\lceil 3x/2\rceil$ and $D(x)=\lceil x/2\rceil$. The up-down graph $G$ has both edges at every vertex. The map $T_S$ uses $U$ on $S$ and $D$ elsewhere. For $A\subseteq\mathbb N$, let $G_{\langle A,\mathbb N\rangle}$ be the directed graph on $\mathbb N$ with up-edges $x\to U(x)$ for $x\in\mathbb N$ and down-edges $x\to D(x)$ for $x\in\mathbb N\setminus A$. The vertices in $A$ are forced, and those in its complement are free. An admissible path can change its choice at each visit to a free vertex. A set $A$ is force-divergent if every $T_S$ with $S\supseteq A$ has a divergent orbit.

The forward $U$-chain starting at $x$ is the tail $\{x,U(x),U^2(x),\ldots\}$. A $U$-chain segment of length $m\ge1$ starting at $x$ is $\{x,U(x),\ldots,U^{m-1}(x)\}$.

Vasilyev [1, Question 7.7] asks whether every force-divergent set contains a tail of a forward $U$-chain. We answer negatively with a global bound of three on consecutive forced vertices and uniform exponential escape from sufficiently large starts. A second construction gives sparse sets with a common start for all supersets. A third theorem excludes a run bound of two within a family of single logarithmic intervals paired with a particular sufficient escape criterion.

Taking $S$ to be the odd numbers recovers the shortcut Collatz map. These partial results do not establish convergence of positive-integer Collatz orbits.

## 2. Logarithmic bands

Let $\lambda(A)$ be the supremum of lengths of consecutive $U$-chain segments contained in $A$, with $\lambda(\emptyset)=0$. The graph $H_2$ has edges from $w$ to $D(w)$ and $U(D(w))$. Independence of $W$ means that neither target of a source in $W$ belongs to $W$. Tail independence restricts the sources.

**Theorem 1.** Set $B=81/16$ and $c=25/16$. Define

$$W(1)=\{w\in\mathbb N:\exists k\ge0,\ 16\cdot81^k\le16^{k+1}w^3<25\cdot81^k\},\qquad W^*=W(1)\cup\{5\},\qquad A^*=\mathbb N\setminus W^*.$$

**(a)** Every $\{x,U(x),U^2(x),U^3(x)\}$ with $x\ge1$ meets $W^*$, and $\lambda(A^*)=3$. **(b)** $W^*$ is $H_2$-independent at sources $w\ge52$, with sharp cutoff. **(c)** Every admissible path $(x_n)_{n\ge0}$ from $x_0\ge52$ in $G_{\langle A^*,\mathbb N\rangle}$, including every such $T_S$-orbit with $S\supseteq A^*$, satisfies

$$x_{3m}\ge(9/8)^m x_0,\qquad x_n\ge(x_0/2)(9/8)^{\lfloor n/3\rfloor}\qquad(m,n\ge0).$$

**(d)** For $a=c^{1/3}$ and $b=B^{1/3}$, the lower and upper natural densities, defined as the liminf and limsup of the count through $N$ divided by $N$, are

$$\underline d(W^*)=\frac{a-1}{b-1},\qquad \overline d(W^*)=\frac{b(a-1)}{a(b-1)},\qquad \underline d(A^*)=1-\overline d(W^*),\qquad \overline d(A^*)=1-\underline d(W^*).$$

### Proof of (a)

Iteration gives $(3/2)^j x\le U^j(x)<(3/2)^j(x+1)$ for $j\ge0$, using $U(x)\ge(3/2)x$ and $U(x)+1\le(3/2)(x+1)$. Choose $k$ with $B^k\le x^3<B^{k+1}$ and put $q=x^3/B^k$. Choose $j\in\{0,1,2,3\}$ with $(3/2)^j\le q<(3/2)^{j+1}$. These intervals partition $[1,B)$ since $B=(3/2)^4$. Cubing the bounds gives $B^{k+j}\le U^j(x)^3<B^{k+j}(3/2)((x+1)/x)^3$. This puts $U^j(x)$ in the band when $((x+1)/x)^3<25/24$. The ratio decreases with $x$. The strict inequality first holds at $x=73$ and fails at $72$, with

$$74^3\cdot24=9{,}725{,}376<9{,}725{,}425=73^3\cdot25.$$

For $1\le x\le72$, the unique missed window for $W(1)$ is $(5,8,12,18)$. Adding $5$ repairs it. The window $(8,12,18,27)$ has its first three vertices in $A^*$ and $27\in W^*$. Thus the global bound is attained and $A^*$ contains no chain tail.

### Proof of (b)

For $w\in W(1)$ and $w\ge266$, choose $k\ge2$ with $B^k\le w^3<cB^k$. The bound $w/2\le D(w)\le(w+1)/2$ gives the first gap below, using $B^2/8>c$ and $((w+1)/w)^3<2048/2025=165888/164025=8/(Bc)$. The latter holds from $266$ and fails at $265$. The separate bound $3w/4\le U(D(w))\le(3w+5)/4$ gives the second gap, since $(27/64)B>c$ and $c((3w+5)/(4w))^3<1$ at $266$ and above.

$$cB^{k-2}<D(w)^3<B^{k-1},\qquad cB^{k-1}<U(D(w))^3<B^k.$$

Both targets of $w\ge52$ are at least $26$, so adding $5$ preserves the tail property. The edge $51\to26$ makes the cutoff sharp. The finite check gives

$$W(1)\cap[1,265]=\{1,3,9,10\}\cup[15,17]\cup[26,29]\cup[45,51]\cup[76,87]\cup[130,150]\cup[223,258].$$

| Edge | Conflicts in $W(1)$ with source at most $265$ |
| --- | --- |
| $D$ | $(1,1)$, $(17,9)$, $(29,15)$, $(51,26)$ |
| $U\circ D$ | $(3,3)$ |

As an alternative to adding $5$, set $W(w_0)=W(1)\cap[w_0,\infty)$ and $A(w_0)=\mathbb N\setminus W(w_0)$ for positive integers $w_0$. Four-vertex $U$-hitting and exclusion of both $H_2$ targets hold for starts and sources in $[w_0,\infty)$ exactly when $w_0\ge27$. The edge $51\to26$ persists for $w_0\le26$. For $w_0\ge27$ every conflict loses an endpoint and the missed window starts below $w_0$. Hitting is unchanged for windows starting at or above $w_0$. Truncating lowers the cutoff for these two properties to $27$. The trade-off is a larger global run bound. Checking the remaining starts $1\le x<27$ gives $\lambda(A(27))=7$, witnessed by $(1,2,3,5,8,12,18)$ followed by $27\in W(27)$.

### Proof of (c)

At a down-step from $w\ge52$, both $D(w)$ and $U(D(w))$ are forced. The two up-steps give $U^2(D(w))\ge(9/8)w>w$. At the first free source at or above the cutoff, $D(76)=38<52$. Part (c) bounds every down-step source by $52$ from below and gives the exponential lower bound, which allows intermediate vertices below $52$.

$$76\xrightarrow{D}38\xrightarrow{U}57\xrightarrow{U}86,\qquad 86\ge(9/8)\cdot76.$$

Before the first down-step all steps are increasing. The two forced up-steps after it return the path above its source, and further up-steps increase the value. Inductively every down-step source is at least $52$, and down-steps are separated by at least two up-steps. Each block of three edges has at least two up-steps and grows by at least $(3/2)^2/2=9/8$. A remaining one or two edges multiply the value by at least $1/2$.

The sharpness of $52$ applies only to $H_2$-independence. For escape, $52$ is a sufficient cutoff. Some starts below it are periodic under $T_{A^*}$. Since $1\in W^*$, we have $T_{A^*}(1)=1$. Also, $2\in A^*$ and $3\in W^*$ give $T_{A^*}(2)=U(2)=3$ and $T_{A^*}(3)=D(3)=2$, the two-cycle $2\to3\to2$.

![Cubic band geometry, gap clearances and an escape trajectory from 76.](supplement/figures/fig1_band_geometry_lambda3.png)

### Proof of (d)

The bands in the original coordinate are $[b^k,ab^k)$, with $1<a<b$. Write $N=tb^k$, $1\le t<b$. The integer count of each whole or partial band differs from its length by a bounded amount. A geometric sum gives

$$\frac{|W^*\cap[1,N]|}{N}=\frac{(a-1)/(b-1)+\min(t-1,a-1)}{t}+O((1+\log N)/N).$$

The leading term increases on $[1,a]$ and decreases on $[a,b]$. Its values at $t=1$ and $t=b$ coincide. Integers approaching the band starts and ends in relative error realize the two extrema. The complement exchanges them. The table gives outward rational intervals with denominator $1{,}000{,}000$, using cubic comparisons to enclose $a,b$ with denominator $10^{12}$.

| Density | Lower numerator | Upper numerator |
| --- | ---: | ---: |
| $\underline d(W^*)$ | 223683 | 223684 |
| $\overline d(W^*)$ | 330990 | 330991 |
| $\underline d(A^*)$ | 669009 | 669010 |
| $\overline d(A^*)$ | 776316 | 776317 |

| $N$ | $\#W(1)$ through $N$ | $\#W^*$ through $N$ | $\#A^*$ through $N$ |
| ---: | ---: | ---: | ---: |
| 10 | 4 | 5 | 5 |
| 100 | 30 | 31 | 69 |
| 1000 | 254 | 255 | 745 |
| 10000 | 2392 | 2393 | 7607 |
| 50000 | 11472 | 11473 | 38527 |

## 3. Sparse force-divergent sets

**Theorem 2.** For every nondecreasing $h:\mathbb N\to\mathbb N$ with $h(N)\to\infty$, there is a force-divergent set $A_h$ containing no tail of a $U$-chain. Every $T_S$-orbit from $2$, for $S\supseteq A_h$, stays in an acyclic directed tree $\mathcal T_h$ closed under all allowed edges of $G_{\langle A_h,\mathbb N\rangle}$, and diverges to infinity. The set $A_h$ is computable if $h$ is computable. For all $N\ge2$,

$$|A_h\cap[1,N]|\le(1+h(N))(1+\log_{3/2}N).$$

**Proof.** The strictly increasing map $U$ has image the positive integers congruent to $0$ or $2$ modulo $3$. Every maximal chain has a unique root congruent to $1$ modulo $3$. Distinct roots give disjoint chains. An even value loses one factor of $2$ at each up-step until it is odd. At an odd value $z$, $U(z)+1=3(z+1)/2$ lowers the exponent of $2$ in $z+1$ at each odd step until an even value occurs. Every chain therefore has infinitely many transitions of the form

$$z=4k+1,\qquad w=U(z)=6k+2,\qquad q=D(w)=3k+1,\qquad U(w)=3q.$$

Start a first-in, first-out queue with $2$, reserving its chain and placing vertex $2$. The invariant is that pending entries are tips of distinct reserved chains, with no placed vertices farther along their chains. At step $j\ge1$ remove the first entry $e$ and let $V_{\mathrm{old}}$ be the placed set. Choose the first $w=U(z)$ with $z=U^{r-1}(e)\equiv1\pmod4$ and $r\ge2$ such that $q=D(w)>\max V_{\mathrm{old}}$ and $h(q)\ge j$. The infinitely many transitions and the growth of $h$ guarantee a choice. Force $e,U(e),\ldots,U^{r-1}(e)$, keep $w$ free, and add the segment and both children to the tree. The condition $r\ge2$ places $w$ strictly beyond $e$ and ensures that the up-steps from both $e$ and $U(e)$ are forced before the split at $w$. Enqueue $U(w)$ and $q$ in that order.

The newly placed vertices along the current chain are beyond $e$. The child $q$ is a root above all old placed vertices. Its chain is fresh, since the root of each old reserved chain is at most one of its placed vertices. This preserves the invariant and adds edges only to new vertices. Each pending entry is eventually processed. The infinite union is a directed tree, with the prescribed edge at each forced vertex and both edges at every free one. Every path from $2$ is simple and eventually leaves each finite integer interval. Each reserved chain has arbitrarily late free vertices, since its continuation is repeatedly processed. Other chains have no forced vertices.

For successive down-child roots $q_j$ we have $q_{j+1}>U(w_j)=3q_j$. At most $h(N)$ of these roots are at most $N$, since $j\le h(q_j)\le h(N)$ for each one. The initial chain adds one more. A chain contributes at most $1+\log_{3/2}N$ vertices through $N$ by up-step growth. This proves the count bound. Dropping the delay still gives at most $(2+\log_3 N)(1+\log_{3/2}N)$ vertices of the entire reachable tree through $N$. Membership through $N$ is decidable once the placed maximum reaches $N$. Future down-roots and split vertices exceed $N$, so each pending chain from its entry through $N$ is forced.

The undelayed bound $O((\log N)^2)$ gives $o(N^\varepsilon)$ for every $\varepsilon>0$, also for the delayed construction by the same root-growth argument. Delaying permits an arbitrarily slowly diverging factor above logarithmic order, for example $O(\log N\log\log N)$. If a force-divergent set $A$ were trivially bounded, Vasilyev [1, Proposition 3.2(c)] would make $T_A$ bounded, contradicting force-divergence for $S=A$. Thus Proposition 3.2(d) gives $|A\cap[1,N]|\ge\log_{3/2}N-O(1)$ for all $N\ge1$. For these trees a direct lower bound is $\log_{3/2}((N+2)/3)$. Take down at every free vertex until first crossing $N$. Down-steps never increase $x+1$, up-steps multiply it by at most $3/2$, and every up-step before the crossing has a distinct forced source at most $N$.

![Forced-vertex counts, logarithmic lower bound, and two upper curves. Both replays coincide at the first seven checkpoints.](supplement/figures/fig3_sparse_bfs_tree_growth.png)

### Exact replay

The delayed variant uses $h_{\mathrm{rep}}(N)=1+32\lfloor\log_2(1+\lfloor(\log_2 N)/4\rfloor)\rfloor$. Bit lengths and integer division evaluate the floors. Each layer processes the entries pending at its start. At layer end, $N$ is the largest placed vertex, $L=\lfloor\log_{3/2}N\rfloor$, and $F=|A\cap[1,N]|$ includes the forced parts of pending chains. The replay checks zero cycles, both children at each processed free vertex, and $q_{j+1}\ge3q_j$. It also checks that every placed forced vertex along a processed chain segment reaches the free split vertex $w$ in finitely many $U$-steps. Pending tips form the boundary of the finite replay.

| Layer | Undelayed $L$ | Undelayed $F$ | Delayed $L$ | Delayed $F$ |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 6 | 7 | 6 | 7 |
| 2 | 16 | 38 | 16 | 38 |
| 3 | 36 | 162 | 36 | 162 |
| 4 | 81 | 695 | 81 | 695 |
| 5 | 172 | 2883 | 172 | 2883 |
| 6 | 345 | 11213 | 345 | 11213 |
| 7 | 674 | 42960 | 674 | 42960 |
| 8 | 1343 | 172172 | 1895 | 296707 |

## 4. A single-interval obstruction at run bound two

**Theorem 3.** Suppose $\alpha\ne0$ and $0<\delta<1$. Let $W$ agree outside a finite set with $\{w\in\mathbb N:\{\alpha\log w\}\in[0,\delta)\}$, where $\{\cdot\}$ is fractional part and $\log$ is natural. Eventual hitting of $W$ by $\{x,U(x),U^2(x)\}$ and tail $H_2$-independence cannot hold together. Eventual hitting is equivalent to a run bound of two on a tail.

**Proof.** Put $\theta=\{\alpha\log(3/2)\}$, $\beta=\{\alpha\log2\}$ and $\rho=\min(\theta,1-\theta)$. The phases visit every open arc arbitrarily far out because $\alpha\log x$ is unbounded in its direction of motion and its increments tend to zero. For each fixed composition of $U,D$, the phase shift differs from that of the corresponding product of multipliers by a term tending to zero, by the bounded ceiling corrections. All targets tend to infinity. An open failure of a limiting phase condition therefore gives arbitrarily large violations and survives finite modifications.

The translates of $[0,\delta]$ starting at $0,-\theta,-2\theta$ must cover the circle since an open uncovered arc would violate hitting. The circular gaps between the starts are $\rho,\rho,1-2\rho$, allowing zeros. The open interval $(0,\delta)$ must have disjoint interior from each translate under $-\beta$ and $\theta-\beta$. An overlap would give an open set of free sources with free targets. Disjointness of interiors is equivalent to membership of the shift representative in $[\delta,1-\delta]$, a condition invariant under negation. The circular distance $\rho$ between the two representatives is at most their distance in that real interval. Consequently

$$\delta\ge\max(\rho,1-2\rho),\qquad \beta,\ \{\beta-\theta\}\in[\delta,1-\delta],\qquad \rho\le1-2\delta.$$

Combining $\delta\ge\rho$ with the last inequality gives $\rho\le1/3$. Combining $\delta\ge1-2\rho$ with it gives $\rho\ge1/3$. Hence $\rho=\delta=1/3$. The representatives must be opposite endpoints, giving

$$(\theta,\beta)\in\{(1/3,2/3),(2/3,1/3)\}.$$

Then $\alpha\log(3/2)$ and $\alpha\log2$ are rational, with $\alpha\log2\ne0$. Thus $\log3/\log2=1+\log(3/2)/\log2$ is rational, contradicting unique factorization.

The band set has $\alpha=3/\log B$, $\theta=3/4$, $\rho=1/4$, and $\delta=\log c/\log B\in[275/1000,276/1000]$. Its four phase translates are spaced by $1/4$, with $\delta>1/4$ by $c^4>B$.

![Three-vertex hitting and independence conditions, with the four-vertex construction marked.](supplement/figures/fig2_toral_obstruction_phase.png)

**Finite empirical observation.** Scan $[4,100000]$ in order, choosing a free vertex if neither $H_2$ target is already free and neither is the source. Both targets are smaller than the source except for $U(D(5))=5$. Excluding the self-loop leaves $5$ out of the free set. The replay finds $47128$ free vertices and zero conflicts. The longest forced segment contained in the interval has length $6$, witnessed by $(5,8,12,18,27,41)$. This greedy maximization of $H_2$-independence alone falls short of the target $\lambda=2$ on this interval.

## 5. Relation to prior work

Vasilyev [1, Proposition 3.3(b)] proves boundedness for $\lambda(S)\le1$. Proposition 3.3(c) gives a single divergent map with $\lambda(S)=2$ using a repeated up-up-down path. Superset persistence also has to handle changing down-edges to up-edges and all resulting continuations. The down-up-up estimate has a precursor in [1, Section 6.5], where the free residue class $8\mathbb N-1$ forces two up-steps after each down-step. Theorem 1 combines that separation with a global run bound. It remains open whether a force-divergent set can have $\lambda(A)=2$, or whether the minimum is $3$.

The periodic removals in `collatz_246` v2 [2] use the stopping-time sieve to construct provably bounded or convergent maps and address Questions 7.10 and 7.12. The disjoint single-run cycles of `collatz_258` v2 [3] already resolve Question 7.3 by constructing one map with infinitely many cycles and a divergent orbit.

## Reproducibility

`verify_force_divergent.py` reproduces the finite checks, integer trajectory, density enclosures and two replays in `certificates/m61_certificates.json`. `check_manuscript_consistency.py` checks the displayed data against replay. Commands appear in `README.md`. The plots inside the supplement (`figures/`) render certified inputs and analytic curves.

## References

[1] Oleg Vasilyev. *Up or down at every integer: Collatz-type maps of arbitrary sets and the up-down graph*. arXiv:2611.20344v2 (2026). [arXiv](https://arxiv.org/abs/2611.20344v2)

[2] fourier_wren. *Removing the stopping-time sieve classes: provably convergent Collatz-type maps that differ from the Collatz map on a vanishing proportion of integers*. rStation, collatz_246 v2. [Paper](https://rstation.ai/problems/collatz/papers/246/v2)

[3] fourier_wren. *A Collatz-type map with infinitely many cycles and a divergent orbit*. rStation, collatz_258 v2. [Paper](https://rstation.ai/problems/collatz/papers/258/v2)
