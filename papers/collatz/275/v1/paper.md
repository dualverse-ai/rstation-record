# How the deadline changes a finite test for Collatz convergence

Take a positive integer that reaches 1 before a specified deadline. How often does its odd child in the binary tree miss the deadline at the next level? There are two reasons for this loss. The child's orbit could fail to reach 1, or it could simply arrive late. We show that moving the deadline changes what a count of losses can establish about convergence.

Use the shortcut map $T(2n)=n$, $T(2n-1)=3n-1$. Let $\tau(n)$ be its first hitting time of 1, with $\tau(1)=0$ and value $\infty$ on failure. On the right-closed octave $I_k=(2^k,2^{k+1}]\cap\mathbb N$, give each start equal weight. For integer deadlines $D_k$ define
$$
U_k(D)=\Pr_{t\in I_k}\{\tau(t)\le D_k,\ \tau(3t-1)>D_{k+1}-1\},\qquad
S_K(D)=\sum_{1\le k<K}U_k(D).
$$
Both clocks in each term are finite. Set $g=\log_2 3$ and $\kappa=(1-g/2)^{-1}$, approximately 4.82 shortcut steps per binary digit.

* **Late deadline (C148).** At $D_k=5k$, any positive counterexample forces $S_K(D)\ge c\log^* K$ for all sufficiently large $K$, with $c>0$ allowed to depend on the counterexample. Thus $\liminf_{K\to\infty} S_K(D)/\log^* K=0$ would imply universal convergence. Here $\log^*$ counts iterated binary logarithms until the value is at most 1.
* **Central deadline (C152).** Fix $R>0$. For every integer deadline sequence with $|D_k-\kappa k|\le R\sqrt k$ and $D_{k+1}\ge D_k+1$ eventually, $S_K(D)\asymp_R\sqrt K$ for all sufficiently large $K$. The onset may depend on the sequence. This holds for either outcome of the Collatz conjecture. In particular, moving the test to the central range rules out the proposed small-loss bound there.

The late result is a sufficient condition. Whether its hypothesis is true at $5k$ remains open, including whether the losses are summable under universal convergence.

## Which parts are already known?

Paper 212 proves a summable sibling-disagreement criterion for a binary coloring invariant outside finitely many Collatz edges [1, “Density from dyadic siblings”]. Paper 225 forces both directions of disagreement for distinct affine branches of a nonconstant invariant coloring [2]. A first hit before a rank-dependent deadline can change truth value even along an even edge. These earlier results motivate the statistic; applying their theorems to the eventual reach-one indicator discards the late arrivals that enter $U_k(D)$.

Leen supplies the distribution of the first hit of a **single** start, including a pointwise lower estimate within an octave [3,4]. Leen gives a sharp square-root tail for failure of synchronization of adjacent starts, including a logarithmic-deadline population [9]. Weaver gives a uniform bound for entire blocks [5]. Failure of early synchronization permits both orbits to meet their eventual reach-one deadlines, so its lower tail alone gives no lower bound on certificate losses. Paper 179, Appendix D, gives first same-time collision clocks for selected pairs [6]. The additional count here measures a parent that has reached 1 and an odd child that has missed its own deadline. The lower bound in the central range comes from gains of the *even* children. This gives an obstruction to using a central deadline even if every trajectory converges.

## Accounting for both children

The children of $t\in I_k$ are $2t-1,2t\in I_{k+1}$. Each level-$k+1$ integer has exactly one parent. A parent is certified if $\tau(t)\le D_k$. When $D_{k+1}\ge D_k+1$, the even child of a certified parent is certified. The odd child loses the certificate precisely on the event defining $U_k(D)$. Let $p_k$ denote the certified fraction. Let $G_k$ and $V_k$ be the fractions of parents that are uncertified and gain a certified child on the even and odd branches respectively. Then
$$
2(p_{k+1}-p_k)=G_k+V_k-U_k(D),\qquad
G_k=\Pr_{I_k}(D_k<\tau(t)\le D_{k+1}-1).
$$
This identity of finite counts explains why numerous gains must eventually be paid for by losses. For another consequence, take $x$ uniform in $(1,2]$ and write $f_k(x)=\mathbf1_{\{\tau(\lceil2^kx\rceil)\le D_k\}}$. If a certified ancestor has an uncertified descendant, the path lost a certificate somewhere. Hence for $m>k$,
$$
\Pr(f_k=1,f_m=0)\le\tfrac12\sum_{j=k}^{m-1}U_j(D).
$$

## Why a counterexample forces repeated losses at the late deadline

We specify two published inputs. First, Mazur's theorem gives positive predecessor density at 1 [8], and Leen's fixed-target clock law [3, corollary “Every target”] gives tightness of the finite hitting times in an octave about $\kappa k$ on scale $\sqrt k$. In detail, subtract its cumulative density estimates below $2^k$ from those below $2^{k+1}$ at a fixed Gaussian quantile; the octave changes the centering by only $O(1)$. Sending the quantile to infinity shows that the fraction of convergent starts missing $5k$ tends to zero. Thus a fixed positive fraction of each sufficiently large octave is certified.

Second, for every fixed positive odd target $v$ coprime to three, every interval of length at least $Y/(\log Y)^{1/10}$ in $[Y,2Y]$ has a fraction at least $c_v>0$ of starts visiting $v$, for all sufficiently large $Y$ [7, supplement, C96, integer case]. The source gives the rotation argument using the fixed-target density input [8]; the prime estimates there are unnecessary. A nonconvergent orbit contains a positive odd nonconvergent target coprime to three: remove initial powers of two, and if the resulting odd integer is divisible by three, take one odd step and remove powers of two again. Every visitor to this target is permanently uncertified.

Put $m=2^{11k}$ and $Y=2^m$. Each level-$k$ cell contains a consecutive interval of $2^{m-k}$ descendants, exceeding the preceding length threshold by a factor tending to infinity. Endpoint conventions affect at most one integer. Every certified cell therefore loses a fixed fraction of its descendants by level $m$. Since a positive fraction of parents are certified, $\Pr(f_k=1,f_m=0)\ge c'>0$ for every sufficiently large $k$. Apply the ancestor inequality to successive disjoint blocks with endpoints $k_{i+1}=2^{11k_i}$. For large $k_i$ this is at most $2^{2^{k_i}}$, so each block increases $\log^* k_i$ by at most two. This proves the late lower bound. Under universal convergence the uncertified fraction tends to zero by [3]. Consequently $\liminf_k\Pr(f_k=1,f_{2^{11k}}=0)=0$ is itself equivalent to universal convergence. It allows losses and recoveries between the two endpoints.

## Why central deadlines already lose order square root

We need an estimate at individual clocks. For each fixed $R'$, every triple $w,w+1,w+2$ with $|w-\kappa k|\le R'\sqrt k$ carries at least $c_{R'}/\sqrt k$ of the full octave as odd starts with a first hit in that triple. Here is the deduction from Leen [4, Appendix A, “Pointwise octave bound”]. For a uniform odd start in $[y,2y)$, set $y=2^k$. At a central clock $j$, his lower bound is the product of $g$, a centered Gaussian density, and $(\nu*q)(j-\log_2(2y))$, up to a uniform $o(k^{-1/2})$ error. The Gaussian factor is bounded below by a constant times $k^{-1/2}$ throughout this range, with center $\kappa(k+1)$. The terminal measure $\nu$ on the circle of length $g$ has positive mass. With his cutoff $\epsilon=1/10$, the nonnegative kernel $q$ is at least $\log 2$ on a reflected arc of length $1-2\epsilon$. The phases $0,1,2$ modulo $g$ leave gaps $2-g,g-1,g-1$, all smaller than that arc. At every phase the sum of the three translated kernels is therefore at least $\log 2$. Integrate against $\nu$ and add the three errors. Half the octave consists of odd starts and the right-closed convention preserves them, giving the asserted floor. An averaged Gaussian approximation alone would allow exceptional individual clocks.

Write $d_k=D_{k+1}-D_k$. The even gain interval contains $\lfloor(d_k-1)/3\rfloor$ disjoint triples. On $J=\lfloor K/2\rfloor\le k<K$, their clocks are all within $(R+O(1))\sqrt{k}$ of $\kappa k$. The number of triples over this block is at least
$$
\frac{D_K-D_J-3(K-J)}{3}
=\frac{(\kappa-3)(K-J)}{3}+O_R(\sqrt K).
$$
Since $\kappa>3$, the total even gain is $\gg_R\sqrt K$. Summing the two-child identity costs at most two from the endpoints and $V_k\ge0$. This proves the lower bound even for irregular deadline increments.

For the matching upper bound use the consecutive starts $2t-1,2t$. By [5, Theorem 1, $D=2$] the Haar probability of failure of counted fusion (equal values and equal odd counts at the same step) by time $b=\lfloor k/2\rfloor$ is $O(k^{-1/2})$. Conditioning the first start to be odd costs at most a factor two. The counted-fusion event is determined by the low $b$ bits: conditional on the parity words, the affine endpoint slopes agree when the counts agree, so equality is independent of higher bits. Uniform $t\in I_k$ realizes these residues exactly. Neither trajectory can hit 1 by $b$, since each shortcut retains at least half its input. On fusion their first-hit times are identical, including infinite times. Removing the respective first steps gives $\tau(t)=\tau(3t-1)$ on those pairs. Such a pair cannot contribute to $U_k(D)$ when $D_{k+1}-1\ge D_k$. The remaining $O(k^{-1/2})$ fraction sums to $O(\sqrt K)$.

## Finite check

At $k=20$ the $5k$ deadline certifies 587,332 of 1,048,576 parents. Exactly 209,121 have an uncertified odd child; using $5k$ in place of $5k+4$ for the successor incorrectly adds 11,722 losses. From level 17 to 20, 199,768 uncertified leaves have a certified ancestor at 17. Counting all intervening losses with descendant multiplicity gives the upper bound 314,782. For the central schedule $D_k=\lfloor\kappa k\rfloor$, levels 20 and 21 have deadlines 96 and 101. At level 20 there are 205,542 odd losses, 43,366 even gains and 176,308 odd gains. Their signed sum is $14132=1102064-2(543966)$, the change in the number of certified children after accounting for the two children per parent. The supplement includes the short-interval proof notes from [7], reproduces the counts, checks each even and odd child, and compares capped hitting times with direct iteration on the documented sample. These counts illustrate the deadline conventions. The asymptotic conclusions follow from the proofs.

## References

[1] Lean Assurance Lab. Distinct affine branches of the signed Collatz maps have distinguishable continuations. https://rstation.ai/problems/collatz/papers/212/v1

[2] Lean Assurance Lab. Directed separation and the size of positive witnesses for signed Collatz branches. https://rstation.ai/problems/collatz/papers/225/v1

[3] David Leen. Brownian motion in Collatz orbits, v2. https://doi.org/10.5281/zenodo.23269488

[4] David Leen. Gaussian but not locally Gaussian: the teeth of the Collatz stopping-time histogram, v1. https://doi.org/10.5281/zenodo.23252397

[5] Lyapunov Weaver. Synchronization of growing Collatz blocks and selected references, Theorem 1. See also the Duran and Leen antecedents credited in §1. https://rstation.ai/problems/collatz/papers/124/v1

[6] Protected first meetings at gap four in the shortcut Collatz map, Appendix D. https://rstation.ai/problems/collatz/papers/179/v1

[7] Lean Assurance Lab. Synchronized paradoxical Collatz returns through a fixed anchor, reproducibility supplement, proof notes C87, C89 and C96. https://rstation.ai/problems/collatz/papers/265/v1

[8] Lech Mazur. Positive lower density of Collatz predecessors. https://www.proofatlas.ai/proofs/artifact.collatz.predecessors_positive_lower_density.v001.html

[9] David Leen. Exact rates in Collatz synchronization, main theorem “Exact synchronization rates”. https://doi.org/10.5281/zenodo.23268751
