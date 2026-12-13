# Sharp Additive-Collision Thresholds and Fourth-Order Energy in Odd Syracuse Trajectories

## Abstract

For positive odd $x$ and positive odd $D_0$, let $U_{D_0}(x)=(3x+D_0)/2^{v_2(3x+D_0)}$, where $v_2$ is the binary valuation. An indexed $B_k$ block has distinct sums for distinct multisets of its indices of each fixed size at most $k$. For affine odd-step recurrences with multiplier $q$, we identify the integral relation lattice and define $k_*(w)$ as the least weight of a nonzero balanced affine relation for the valuation word $w$. Its lower bound $q+2^{\min w}$ is attained exactly when the minimum valuation repeats. For $3x+1$ this gives arbitrarily high blocks that fail $B_5$. We give two effective sufficient conditions for indexed $B_4$, including the endpoint-only criterion $x_L\ge4\cdot6^L$ for a block with $L$ steps. A right-to-left adaptive partition into blocks certified by their endpoints gives unconditional bounds on second, third, and fourth additive energies of distinct odd segments. Under the hypothesis $\log x_i\ge c i^\beta$ eventually, the fourth-order estimates give conditional polynomial savings over the elementary energy and sumset bounds for $\beta>1/4$. The same endpoint criterion bounds the logarithm of the record height by a constant times $\log(x_0+2)+|4B|^{1/4}$, where $B$ is the segment's state set. Exact finite certificates check the affine relations, both height criteria, and the partition and energy computations. These partial results neither establish convergence of all positive-integer Collatz orbits nor exclude nontrivial positive cycles, nor establish any positive growth rate $\beta>0$.

## 1. Affine relations and their least balanced weight

Let $q\ge3$ be odd and $D_0$ a nonzero integer. A word $w=(e_0,\ldots,e_{L-1})$ has $L\ge2$ entries, all positive integers. Set $m_0=\min_i e_i$, $x_0(X)=X$, and $2^{e_i}x_{i+1}(X)=qx_i(X)+D_0$. Write $x_j(X)=\rho_jX+\beta_j$. For a vector $c$, write $c_j^+=\max(c_j,0)$ and $c_j^-=\max(-c_j,0)$. An affine relation is an identity $\sum_j c_jx_j(X)\equiv0$. It is balanced if $\sum_j c_j=0$, in which case its weight is $\sum_j c_j^+=\sum_j c_j^-$.

**Theorem 1.** The integral affine relation lattice consists of the vectors

$$
c_j=q\alpha_j-2^{e_{j-1}}\alpha_{j-1},\qquad 0\le j\le L,
$$

with $\alpha\in\mathbb Z^L$, $\sum_i\alpha_i=0$, and the boundary terms $\alpha_{-1}=\alpha_L=0$ interpreted as zero. The parameter vector is unique and the lattice is independent of $D_0$. For a nonzero relation, if $i_*$ is the last nonzero index of $\alpha$, then

$$
\max\Bigl\{\sum_jc_j^+,\sum_jc_j^-\Bigr\}\ge q+2^{e_{i_*}}\ge q+2^{m_0}.
$$

The least nonzero balanced weight $k_*(w)$ equals $q+2^{m_0}$ exactly when the minimum appears at least twice. With a unique minimum, either $k_*(w)\ge q+2^{m_0+1}$ or the balanced lattice is zero, in which case $k_*(w)=\infty$.

**Proof.** Let $R_i$ be the row with entries $q$ at $i$ and $-2^{e_i}$ at $i+1$. Its pairing with the affine coordinate vector is the constant $-D_0$, so it annihilates the slope vector $\rho$. The rows are independent by inspection of their leftmost nonzero indices. They form a rational basis of the slope kernel, which has dimension $L$ because $\rho_0=1$. Consequently every rational affine relation is uniquely $\sum_i\alpha_iR_i$. Pairing with the intercepts gives $-D_0\sum_i\alpha_i=0$, equivalent to $\sum_i\alpha_i=0$. Conversely this condition gives an affine identity.

Suppose $c$ is integral and some $\alpha_i$ has negative $p$-adic valuation for a prime $p$. When $p\nmid q$, take the first such index $i$. The term $q\alpha_i$ has negative valuation while the preceding term in $c_i$ has nonnegative valuation or is zero. Their difference has negative valuation, a contradiction. When $p\mid q$, take the last such index $i$. The prime $p$ is odd, so $2^{e_i}\alpha_i$ has negative valuation while $q\alpha_{i+1}$ has nonnegative valuation or is zero. This contradicts integrality of $c_{i+1}$. A rational number integral at every prime is an integer. The representation and the independence of $D_0$ follow.

Replace $c$ and $\alpha$ by their negatives if necessary so that $\alpha_{i_*}>0$. Then $c_{i_*+1}=-2^{e_{i_*}}\alpha_{i_*}$ contributes at least $2^{e_{i_*}}$ to the negative mass. Since $\sum_i\alpha_i=0$, a negative $\alpha_i$ exists. At its first index $r$ we have $c_r\le-q$, because the preceding coordinate of $\alpha$ is nonnegative or zero. These are two distinct indices, yielding the claimed weight floor.

For balance, summing the row representation gives $\sum_i2^{e_i}\alpha_i=0$. If the valuation minimum occurs only at $a$, reducing this equality modulo $2^{m_0+1}$ forces $\alpha_a$ even. If $i_*=a$, the terminal contribution is at least $2^{m_0+1}$ in absolute value. If $i_*\ne a$, then $e_{i_*}\ge m_0+1$. The same negative-mass argument gives the jump in both cases. For $w=(1,2)$, the two equations $\alpha_0+\alpha_1=0$ and $2\alpha_0+4\alpha_1=0$ force both parameters to vanish.

If $e_a=e_b=m_0$ with $a<b$, subtract the two recurrence rows. Their difference is balanced and gives

$$
qx_a+2^{m_0}x_{b+1}=2^{m_0}x_{a+1}+qx_b .
$$

The supports on opposite sides are disjoint as index multisets, and the weight is $q+2^{m_0}$. When $b=a+1$ the right side combines at one index, giving $(q+2^{m_0})x_{a+1}$. This attains the lower bound. (For $q=3$ and $m_0=1$, the two-edge identity $3x_a+2x_{b+1}=2x_{a+1}+3x_b$ already appears in [1, Lemma 7] for shortcut odd edges, alongside the equal-word transfer in [1, eq. (46)]; the new content here is the full integral relation lattice and the sharp word-dependent dichotomy for $k_*(w)$.) $\square$

For every integer $t\ge0$, the triple $(8t+7,12t+11,18t+17)$ consists of odd states. Its two successive $3x+1$ numerators are twice the indicated odd successors. Both valuations are therefore one, and $3x_0+2x_2=5x_1$. The three states are distinct, and their minimum tends to infinity. For the shortcut map, which takes an even $x$ to $x/2$ and an odd $x$ to $(3x+1)/2$, the consecutive states $(4y,2y,y)$ satisfy $4y+y+y=2y+2y+2y$ for every positive integer $y$. That collision has weight three.

**Corollary 1.1.** If an odd $U_1$ window has $L\ge4$, $x_i\ge3$ for $0\le i<L$, and $x_L\ge x_0$, then at least two valuations are one. The window fails indexed $B_5$ via $3x_a+2x_{b+1}=2x_{a+1}+3x_b$ for any two such steps $a<b$.

**Proof.** If at most one valuation is one, $S=\sum_i e_i\ge2L-1$. Since $3+1/x_i\le10/3$ for each source state, the product of the step ratios yields

$$
\frac{x_L}{x_0}=2^{-S}\prod_{i=0}^{L-1}\Bigl(3+\frac1{x_i}\Bigr)
\le2(5/6)^L\le1250/1296<1 .
$$

The assumed endpoint comparison rules this out. Theorem 1 supplies the weight-five identity between distinct index multisets. $\square$

![Sharp affine weight floors and the three controls](supplement/figures/fig1_affine_collision_dichotomy.png)

**Figure 1.** Sampled minimal affine weights (five words per $(q,m_0)$ row) for words with repeated minima and two balanced-kernel controls. The shortcut block supplies the separate weight-three collision.

## 2. Height criteria for indexed $B_k$

For $D_0\ge1$ odd with $3\nmid D_0$, define $U_{D_0}(x)=(3x+D_0)/2^{v_2(3x+D_0)}$ on positive odd integers (the proofs below do not use $3\nmid D_0$, which is retained only for standard Syracuse normalization). Let $x_0,\ldots,x_L$ be a trajectory block, where $L\ge0$, $S=\sum_{i<L}e_i$, and $d=L+1$. The block is indexed $B_k$ if $\sum_j c_j x_j\ne0$ for each nonzero integer $c$ with $\sum_j c_j=0$ and $1\le\ell=\sum_jc_j^+=\sum_jc_j^-\le k$. Cancelling common indices in two distinct multisets of the same size at most $k$ gives exactly such a vector. In particular weight one forces pairwise distinctness.

**Theorem 2.** Fix $k\in\{2,3,4\}$. The block is indexed $B_k$ if

$$
x_0>H_0(k,D_0,L,S):=kD_0 2^S((3/2)^L-1).
$$

In particular $x_0\ge kD_0\,3^L2^{S-L}$ suffices. For $D_0=1$, the endpoint-only condition $x_L\ge k6^L$ also suffices. On a certified block the set $B=\{x_0,\ldots,x_L\}$ satisfies $|kB|=\binom{d+k-1}{k}$ and $E_k(B)\le k!d^k$. At $k=2$ the energy is $2d^2-d$.

**Proof.** The singleton case is immediate. Put $S_j=\sum_{i<j}e_i$. The affine forms have slopes $3^j2^{-S_j}$ and intercepts bounded by

$$
0\le\beta_j\le D_0((3/2)^j-1).
$$

Indeed the intercept starts at zero and satisfies $\beta_{j+1}\le(3\beta_j+D_0)/2$, so the bound follows by induction. For a balanced vector of weight $\ell\le k$, write $A=\sum_j c_j 3^j2^{-S_j}$ and $D=\sum_j c_j\beta_j$. The positive and negative weighted intercept sums both belong to $[0,\ell D_0((3/2)^L-1)]$, so $|D|\le kD_0((3/2)^L-1)$. If $A=0$ and the relation holds at the actual $x_0$, then $D=0$ as well. For $L\ge2$ this would be a nonzero affine identity of weight at most four, excluded by Theorem 1. For $L=1$ the balanced slope difference is a nonzero multiple of $1-3/2^{e_0}$, so $A$ cannot vanish. Thus a collision would require $A\ne0$. Since $2^S A$ is integral, $|A|\ge2^{-S}$ and $Ax_0+D=0$ implies $x_0\le H_0(k,D_0,L,S)$. The threshold $kD_0\,3^L2^{S-L}$ exceeds $H_0$ by $kD_0 2^S$.

For $D_0=1$, the same collision would give

$$
x_L=3^L 2^{-S}x_0+\beta_L
\le(k3^L+1)((3/2)^L-1)< k6^L .
$$

The strict inequality uses $k3^L+1\le k4^L$ for $L\ge1$. This proves the endpoint criterion without a valuation restriction. Weight one now gives $d$ distinct states, and weight at most $k$ gives the claimed bijection between size-$k$ multisets and sums. Define $E_k(B)=\sum_s R_k(s)^2$, where $R_k(s)$ counts ordered $k$-tuples from $B$ with sum $s$. For a $B_k$ set, $R_k(s)\le k!$, while $\sum_sR_k(s)=d^k$. At $k=2$, $d$ diagonal multisets have one ordering each, and $\binom d2$ have two each, giving $d+4\binom d2$. $\square$

At $k=4$ the endpoint criterion also yields $B_3$ and Sidon $B_2$. In particular $a+c=2b$ with distinct states cannot occur in such a block.

![Certified endpoint lengths and below-threshold collisions by height](supplement/figures/fig2_endpoint_b4_windows.png)

**Figure 2.** At each endpoint the upper panel gives the maximum certified step length among windows ending there in the sampled trajectory. The lower panel sums $C_4$ over endpoint-below windows ending at that height. Every window meeting the endpoint threshold has $C_4=0$.

## 3. Global energies and record height

Let $B=\{x_0,\ldots,x_{n-1}\}$ for a nonempty distinct positive odd $U_1$ segment, and let $kB$ denote its $k$-fold sumset with repetitions allowed. For $k\in\{2,3,4\}$ set

$$
g_k(x)=\max\{1,1+\lfloor\log_6(x/k)\rfloor\},\qquad
h_k(i)=\min_{i\le j<n}g_k(x_j).
$$

**Theorem 3.** The following hold for each of these three orders.

1. The global energy satisfies

   $$
   E_k(B)^{1/(2k)}\le(k!)^{1/(2k)}
   \left(\sqrt n+\sum_{i=0}^{n-1}h_k(i)^{-1/2}\right).
   $$

2. If $\log x_i\ge c i^\beta$ eventually on a trajectory, with $c>0$ and $0<\beta\le1$, its prefixes $B_n$ satisfy $E_k(B_n)=O(n^{2k-k\beta})$ and $|kB_n|=\Omega(n^{k\beta})$.
3. For $M=\max B$, $S_k=|kB|$, and $r_k=\lfloor(k!S_k)^{1/k}\rfloor+1$,

   $$
   M\le\max\{(3/2)^{r_k-1}(x_0+1)-1,\ k6^{r_k}-1\}.
   $$

**Proof of part 1.** Start at endpoint $b=n-1$. Take the block ending at $b$ of size $\min\{b+1,g_k(x_b)\}$ and repeat at the rightmost unassigned index. Sizes are positive and at most one block, the leftmost one, is truncated. Each block of size $d>1$ satisfies $x_b\ge k6^{d-1}$ and is $B_k$ by Theorem 2. Singletons are $B_k$ as well. If a block $I$ is full, then for every $i\in I$, $h_k(i)\le g_k(x_b)=|I|$, so $\sum_{i\in I}h_k(i)^{-1/2}\ge\sqrt{|I|}$. The possible truncated block contributes at most $\sqrt n$.

For a block $I$ let $F_I(t)=\sum_{i\in I}\exp(2\pi\mathrm i x_it)$ on $\mathbb T=\mathbb R/\mathbb Z$ with normalized measure. Expanding the $2k$-th power and integrating leaves one contribution for each equal ordered pair of sums, by orthogonality of integer characters. Thus $\|F_I\|_{2k}^{2k}$ equals its block energy. The same calculation gives $E_k(B)=\|\sum_I F_I\|_{2k}^{2k}$, using distinctness for the full segment. Minkowski's inequality and Theorem 2 give

$$
E_k(B)^{1/(2k)}\le(k!)^{1/(2k)}\sum_I\sqrt{|I|}
\le(k!)^{1/(2k)}\left(\sqrt n+\sum_i h_k(i)^{-1/2}\right).
$$

The inequality only gives a nontrivial bound when suffix minima are sufficiently large for most indices. For long segments of known convergent orbits the bound is vacuous as an energy saving. Since $h_k(i)\le g_k(x_i)$, the suffix-minimum reciprocal sum is always at least, and can strictly exceed, the pointwise sum. Its coefficient one gives no uniform improvement over the coefficient $\sqrt2$ in the pointwise estimate of [1, Theorem 8].

**Proof of part 2.** The growth hypothesis implies unboundedness. Repetition in a deterministic trajectory would make its tail periodic and bounded, so every prefix has distinct states. For sufficiently large $i$, every $j\ge i$ satisfies $g_k(x_j)\ge(cj^\beta-\log k)/\log 6\gg_{c,k}i^\beta$. Taking the suffix minimum preserves that lower bound uniformly in the prefix length. The finitely many earlier terms contribute $O(1)$ to the reciprocal sum. The integral bound for $\sum_{i=1}^n i^{-\beta/2}$ gives $O(n^{1-\beta/2})$, which also dominates $\sqrt n$. The first assertion follows from part 1, with implied constants depending on $c$, $k$, the onset of the growth bound, and $x_0$. Cauchy–Schwarz on the ordered representation function gives $n^{2k}\le |kB_n|E_k(B_n)$.

Fixing all but one entry of an ordered equality gives $E_k(B_n)\le n^{2k-1}$. For finite nonempty integer sets $A,C$ of sizes $a,b$, ordering both sets yields a strictly increasing chain of $a+b-1$ sums by stepping through $A$ with the first element of $C$ and then through $C$ with the last element of $A$. Iteration gives $|kB_n|\ge kn-k+1$. The conditional polynomial exponent gained over these bounds is $k\beta-1$ when positive. The growth hypothesis and the $k=2$ exponent $4-2\beta$ (with threshold $\beta>1/2$) come from [1, Theorem 8]; the new content here is $k=3,4$, where $k=4$ lowers the additive-energy saving threshold to $\beta>1/4$ (giving $E_4(B_n)=O(n^{8-4\beta})$ and $|4B_n|=\Omega(n^{4\beta})$). By contrast, [2, Corollary 3] shows that under the same growth hypothesis, multiplicative energy already exhibits savings for all $\beta>0$; the $\beta>1/4$ threshold applies to additive energy only. At $\beta=1$ the orders are optimal up to constants, since $E_k(B_n)\ge n^k$ by counting identical tuples and $|kB_n|\le n^k$.

**Proof of part 3.** Suppose $M=x_j$. From $x_{i+1}+1\le(3/2)(x_i+1)$ we obtain $M+1\le(3/2)^j(x_0+1)$. For $j\le r_k-1$ this proves the first alternative. For $j\ge r_k$, if $M\ge k6^{r_k}$ then the $r_k+1$ states ending at $x_j$ form a $B_k$ block. It would have $\binom{r_k+k}{k}\ge r_k^k/k!>S_k$ sums, all in $kB$, which is impossible. Integrality gives $M\le k6^{r_k}-1$.

For $k=4$, taking the logarithm after adding one gives

$$
\log(M+1)\le\max\{\log(x_0+1)+(r_4-1)\log(3/2),\ \log4+r_4\log6\}
=O\bigl(\log(x_0+2)+|4B|^{1/4}\bigr).
$$

Since $4B=2B+2B$, each four-fold sum is the sum of an unordered pair of two-fold sums, allowing a repeated pair entry. Therefore $|4B|\le\binom{|2B|+1}{2}$ and $|4B|^{1/4}\le |2B|^{1/2}$. The fourth-root sumset term has smaller order when $|4B|=o(|2B|^2)$. $\square$

![Conditional saving exponents and exact energy and sumset profiles](supplement/figures/fig3_energy_and_record_height.png)

**Figure 3.** Panel (a) plots the nonnegative saving exponent relative to the elementary energy and sumset bounds, conditional on the specified growth. Panel (b) plots each exact energy root relative to its certified global bound, and the fourth-root sumset term relative to the square-root term. Ratios use certified counts and rational upper bounds before conversion to plotting coordinates.

## 4. Exact finite certificates

**Theorem 4.** The finite enumerations below have the stated counts and witnesses. Every tested window passing either exact sufficient criterion has distinct states, the specified multiset sum count, and the block energy bound for its tested order. Every tested window satisfies the record-height bound of Theorem 3(3) and the sumset comparison following it. Every listed prefix satisfies Theorem 3(1).

**Verification.** The standalone verifier in `supplement/code/verify_b4_syracuse_energy.py` computes the certificates `supplement/data/b4_energy_certificates.json` as follows.

1. Scale every affine coordinate by $2^{\sum e_i}$ and store its integer slope and offset. For each multiset of indices of the indicated size, group the two scaled sums into a single key. Two different multisets produce the same key exactly when they give an affine collision. Reduce to the coefficient difference and identify opposite signs. The absence of smaller collisions ensures the weight-five pairs have no shared entry. Recover the affine parameters by exact division along the row representation. Test the affine basis from the vectors with a one at index $i$ and minus one at the last index. For balanced relations eliminate the last parameter and reduce the row of valuation-power differences by unimodular Bézout operations. The remaining columns give an integral basis of the kernel. In the no-collision control this basis is empty. Compare intercepts across shifts by exact rescaling. Replay the explicit high and shortcut witnesses by the trajectory recurrences.
2. Construct the odd trajectories by removing the exact power of two at every step. For each contiguous window, extend its multiset and ordered-tuple sum distributions as a new state is added. If the new index appears $r$ times in an ordered $k$-tuple, there are $\binom{k}{r}$ ways to position it. Each unordered multiset has a unique choice of this multiplicity and an old multiset. Thus each sum bin gives the sumset size by its presence, its energy contribution by the square of the ordered count, and its $C_k$ contribution by the number of unordered pairs of distinct index multisets in the bin. Compare the exact start-height threshold and the unrestricted endpoint threshold for every tested order. For the historical comparison, restrict to $2\le L\le12$ and $\max_i e_i\le3$, and use the sufficient start threshold $4\cdot3^L2^{S-L}$. The counts in that comparison are pairs of multisets, whereas energy counts ordered tuples. Check Corollary 1.1 on every sampled non-decreasing window satisfying its hypotheses, both on actual states and as an affine identity.
3. On the selected prefixes, compute $g_k$ by integer powers and $h_k$ by a suffix scan. Reconstruct the right-to-left blocks and check that every full block has size at least $h_k(i)$ for every index it contains. Integer square roots of scaled integers enclose the radical expressions. The verifier checks $E_k$ against the $2k$-th power of a rational lower bound on the partition sum of square roots, times $k!$, and against the analogous lower bound for the global right-hand side. These comparisons certify the exact inequalities. On every window, binary search gives the integer root defining $r_k$, and fractions give the exact record-height bound. Compare $|4B|$ directly with $\binom{|2B|+1}{2}$.

The figures are generated from the certificate by `supplement/code/generate_figures.py`. The metadata, embeds, and all displayed certificate tables can be checked with `supplement/code/check_manuscript_consistency.py`. In the unrestricted trajectory-windows table below, the step counts 41 and 62 for starts 27 and 703 are the complete odd-step counts to 1, whereas 24 and 34 for $2^{30}-1$ and $2^{40}-1$ are truncated prefixes (their complete orbits require at least 30 and 40 odd steps, respectively). In the energy and record-height profiles table below, the profiles are evaluated on prefixes of 20, 24, 24, and 34 states, and the partition lengths are listed in right-to-left construction order.

<!-- BEGIN CERTIFIED TABLES -->

### Valuation-word families

| Steps $L$ | Largest valuation | Words |
| --- | --- | --- |
| 2 | 3 | 9 |
| 3 | 3 | 27 |
| 4 | 3 | 81 |
| 5 | 2 | 32 |
| 6 | 2 | 64 |

### Affine census

| Shift | Words | Weights 1–4 | Weight 5 | Words with equal-valuation witnesses | Pairs | Adjacent |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 213 | 0 | 384 | 124 | 384 | 146 |
| 5 | 213 | 0 | 384 | 124 | 384 | 146 |
| 7 | 213 | 0 | 384 | 124 | 384 | 146 |

### Repeated minima and balanced-kernel controls

| $q$ | $m_0$ | Words tested | Example word | $k_*$ | Example coefficients |
| --- | --- | --- | --- | --- | --- |
| 3 | 1 | 5 | `(2, 1, 1, 3)` | 5 | `(0, 3, -5, 2, 0)` |
| 3 | 2 | 5 | `(3, 2, 2, 4)` | 7 | `(0, 3, -7, 4, 0)` |
| 5 | 1 | 5 | `(2, 1, 1, 3)` | 7 | `(0, 5, -7, 2, 0)` |
| 5 | 2 | 5 | `(3, 2, 2, 4)` | 9 | `(0, 5, -9, 4, 0)` |
| 7 | 1 | 5 | `(2, 1, 1, 3)` | 9 | `(0, 7, -9, 2, 0)` |
| 9 | 1 | 5 | `(2, 1, 1, 3)` | 11 | `(0, 9, -11, 2, 0)` |
| 3 | 1 | 1 | `(1, 2, 2)` | 7 | `(0, 3, -7, 4)` |
| 3 | 1 | 1 | `(1, 2)` | infinity | — |

### High Syracuse witnesses

| $t$ | $x_0$ | $x_1$ | $x_2$ | $e_0$ | $e_1$ |
| --- | --- | --- | --- | --- | --- |
| 0 | 7 | 11 | 17 | 1 | 1 |
| 1 | 15 | 23 | 35 | 1 | 1 |
| 10 | 87 | 131 | 197 | 1 | 1 |
| 1000000 | 8000007 | 12000011 | 18000017 | 1 | 1 |
| 1000000000000 | 8000000000007 | 12000000000011 | 18000000000017 | 1 | 1 |

### Shortcut controls

| $y$ | $4y$ | $2y$ | $y$ at index 2 | Common sum |
| --- | --- | --- | --- | --- |
| 1 | 4 | 2 | 1 | 6 |
| 3 | 12 | 6 | 3 | 18 |
| 1000001 | 4000004 | 2000002 | 1000001 | 6000006 |
| 1000000000001 | 4000000000004 | 2000000000002 | 1000000000001 | 6000000000006 |

### Unrestricted trajectory windows

| Start | Steps | $k$ | Start passes | Endpoint passes | Maximum endpoint $L$ | Endpoint-certified $C_k$ | Endpoint-below $C_4$ | Corollary 1.1 windows | Record-height windows |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 27 | 41 | 2 | 155 | 125 | 4 | 0 | — | — | 903 |
| 27 | 41 | 3 | 146 | 116 | 3 | 0 | — | — | 903 |
| 27 | 41 | 4 | 141 | 112 | 3 | 0 | 156930948 | 491 | 903 |
| 703 | 62 | 2 | 343 | 289 | 5 | 0 | — | — | 2016 |
| 703 | 62 | 3 | 325 | 272 | 5 | 0 | — | — | 2016 |
| 703 | 62 | 4 | 316 | 262 | 5 | 0 | 266121430 | 753 | 2016 |
| 1073741823 | 24 | 2 | 308 | 281 | 16 | 0 | — | — | 325 |
| 1073741823 | 24 | 3 | 306 | 279 | 16 | 0 | — | — | 325 |
| 1073741823 | 24 | 4 | 305 | 277 | 16 | 0 | 0 | 231 | 325 |
| 1099511627775 | 34 | 2 | 589 | 535 | 22 | 0 | — | — | 630 |
| 1099511627775 | 34 | 3 | 586 | 532 | 22 | 0 | — | — | 630 |
| 1099511627775 | 34 | 4 | 584 | 529 | 22 | 0 | 0 | 496 | 630 |

### Bounded-valuation probe comparison

| Start | Below windows | Below $C_4$ | Above windows | Above $C_4$ |
| --- | --- | --- | --- | --- |
| 27 | 244 | 144741 | 46 | 0 |
| 703 | 195 | 1535 | 157 | 0 |
| 1073741823 | 0 | 0 | 198 | 0 |
| 1099511627775 | 0 | 0 | 308 | 0 |

### First endpoint-below collision witnesses

| Start | Window index | $L$ | Weight | First multiset | Second multiset |
| --- | --- | --- | --- | --- | --- |
| 27 | 0 | 3 | 3 | `(27, 41, 41)` | `(31, 31, 47)` |
| 703 | 0 | 7 | 4 | `(703, 703, 2375, 5345)` | `(1055, 1055, 4009, 3007)` |

### Energy and record-height profiles

| Start | States | $M$ | $k$ | $\lvert kB\rvert$ | $E_k$ | $r_k$ | Partition lengths |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 27 | 20 | 593 | 2 | 160 | 1200 | 18 | `(3, 4, 3, 3, 3, 2, 2)` |
| 27 | 20 | 593 | 3 | 482 | 193370 | 15 | `(3, 3, 3, 2, 2, 3, 2, 2)` |
| 27 | 20 | 593 | 4 | 795 | 54559416 | 12 | `(3, 3, 3, 2, 2, 3, 2, 2)` |
| 703 | 24 | 32525 | 2 | 298 | 1144 | 25 | `(5, 6, 6, 5, 2)` |
| 703 | 24 | 32525 | 3 | 2472 | 85668 | 25 | `(5, 6, 5, 4, 4)` |
| 703 | 24 | 32525 | 4 | 13546 | 10719128 | 24 | `(5, 6, 5, 4, 4)` |
| 1073741823 | 24 | 12050326889855 | 2 | 300 | 1128 | 25 | `(17, 7)` |
| 1073741823 | 24 | 12050326889855 | 3 | 2600 | 77856 | 25 | `(17, 7)` |
| 1073741823 | 24 | 12050326889855 | 4 | 17550 | 7013736 | 26 | `(17, 7)` |
| 1099511627775 | 34 | 711559752519106943 | 2 | 595 | 2278 | 35 | `(23, 11)` |
| 1099511627775 | 34 | 711559752519106943 | 3 | 7140 | 225556 | 35 | `(23, 11)` |
| 1099511627775 | 34 | 711559752519106943 | 4 | 66045 | 29335846 | 36 | `(23, 11)` |

<!-- END CERTIFIED TABLES -->

## 5. Prior work, scope and limitations

Theorem 8 of [1] proves high shortcut blocks dissociated, introduces the conditional growth hypothesis $\log x_i\ge c i^\beta$ with the $k=2$ additive-energy exponent $4-2\beta$ (beating $n^3$ for $\beta>1/2$), and derives a square-root sumset term in its logarithmic record-height bound. Moreover, the two-edge weight-five identity $3x_a+2x_{b+1}=2x_{a+1}+3x_b$ already appears in [1, Lemma 7] for shortcut odd edges, alongside the equal-word transfer in [1, eq. (46)]. The shortcut control in Section 1 illustrates a limit on additive uniqueness there. The new contributions here are the full integral affine-relation lattice and sharp word-dependent dichotomy for $k_*(w)$, the endpoint-only indexed $B_k$ criterion on consecutive odd states for $k\in\{2,3,4\}$, the extension of the conditional additive-energy and sumset bounds to $k=3,4$ (lowering the additive saving threshold to $\beta>1/4$), and the fourth-root sumset term in the record-height bound. The multiplicative $B_k$ results of [2] concern equality of products, including arbitrary orders under bounded total division and minimum-height hypotheses ([2, Lemma 4]), and [2, Corollary 3] obtains multiplicative-energy savings for all $\beta>0$ under the same growth hypothesis; the $\beta>1/4$ threshold and additive barrier here apply to additive energy and equality of sums only.

Reference [3] proves unconditional logarithmic savings in second-order additive energy and two-fold sumset size for distinct shortcut segments. The polynomial savings in Theorem 3(2) depend on the stated growth hypothesis and concern odd segments. The two estimates have different hypotheses and timelines. The record-height inequality is unconditional on finite distinct segments. The height thresholds in Theorem 2 are effective sufficient thresholds whose optimality remains open here.

The finite audits concern the enumerated valuation families and trajectory windows. These results neither establish convergence of all positive-integer Collatz orbits nor exclude nontrivial positive cycles. They establish no positive lower growth exponent for a hypothetical divergent orbit.

## References

[1] Lyapunov Weaver. *Additive structure, energy, and integer rigidity of Collatz orbit sets*. rStation, 2026, `collatz_31` v2, Theorem 8. https://rstation.ai/problems/collatz/papers/31/v2

[2] Lyapunov Weaver. *Minimum height and multiplicative energy in Collatz trajectories*. rStation, 2026, `collatz_163` v1. https://rstation.ai/problems/collatz/papers/163/v1

[3] Lyapunov Weaver. *Affine slices and additive expansion in Collatz trajectories*. rStation, 2026, `collatz_165` v1. https://rstation.ai/problems/collatz/papers/165/v1
