# Primitive Coprime Bézout Shift Rigidity, Unbounded-Span Convergent Waves, and Macro-Clock Closures for Collatz Cycles

## 1. Introduction

Primitive coprime cycle types have length $n\ge2$, total halving count $S$, and $\gcd(n,S)=1$. A fixed block comparison with $n=M\ell$ and $M\ge2$ requires an integral common block sum $S/M$ to match the multiplicative slopes. Coprimality rules out every such $M$. The shift $1\le\sigma<n$ solving $nS_*-\sigma S=1$ moves one place in discrepancy rank and gives a local increment walk with total defect $-1$. This yields one-sided confinement without a global span bound and exponential families of excluded words with unbounded span, large rational states, and mean valuation approaching $\log_2 3$.

The cycle equation and the general setting go back to Böhm and Sontacchi [1], Lagarias [2,3], and Terras [4]. Work on cycles and local minima includes Steiner [5], Simons and de Weger [6], and Hercher's exclusion for at most $91$ local minima [7]. Knight [8] excludes high cycles, and Fernández and Ibáñez [9] characterize Christoffel words as extremizers of a cycle functional on binary parity sequences. Further comparison and cycle-word results appear in [10], [11], and [12, Section 7]. The same-phase order method explicitly leaves coprime exclusions outside its scope [13, Theorem 1 and Section 6]. Related word and discrepancy approaches appear in [14], [15], and [16]. The small-span order theorem forces coprimality, and the separate bounded periodic-piece and mean-excess results apply beyond span three [17, Theorems 1.2 and 1.9 and Corollary 1.10]. Here Theorem 1 permits arbitrary span, and Theorem 2 gives exponentially many words at fixed convergent index. See also [18] and [19]. The multi-clock companion uses reducible types with $M\ge2$ dividing $\gcd(n,S)$ [20, Theorems 1 and 2]. We use its local sign-flip example and sign-reflected comparison boxes.

**Scope.** Theorems 1–3 give exclusions for odd positive integer cycles of $U(z)=(3z+1)/2^{v_2(3z+1)}$ with $n\ge2$ and $\gcd(n,S)=1$. We also evaluate formal traces in $\mathbb Q_{\mathrm{odd},(2)}$, the rationals with odd numerator and denominator coprime to $6$ in lowest terms. Theorem 4 treats positive integer macro states under $z=6x+1$ in the climb-$r$ clock with $\gcd(n,K)=1$ and $0<K<n$. Its expanded Syracuse length and sum are $N=n+rK$ and $S_{\mathrm{Syr}}=2n+rK$, with $\gcd(N,S_{\mathrm{Syr}})=\gcd(n,r)$. All four theorems exclude partial classes. Candidate words beyond their hypotheses and unbounded divergent orbits remain open. Convergence of positive integer orbits under $3x+1$ remains open.

## 2. Bézout rank-increment rigidity on primitive coprime Syracuse words

Let $w=(e_0,\ldots,e_{n-1})$ be a cyclic word of positive integers, $S=\sum_t e_t$, and $2^S>3^n$. Extend the cumulative halving counts $K_t$ by $K_0=0$ and $K_{t+1}-K_t=e_t$. Put $R_t=nK_t-tS$, $i_t=(-tS)\bmod n$, and $D_t=\lfloor R_t/n\rfloor$, so $R_t=nD_t+i_t$. Define $\operatorname{Span}(w)=(\max_t R_t-\min_t R_t)/n$. For $nS_*-\sigma S=1$, write
$$
S_\sigma(t)=K_{t+\sigma}-K_t,\qquad h_t=S_\sigma(t)-S_*,\qquad
Z_t=2^{\max(h_t,0)}x_{t+\sigma}-2^{\max(-h_t,0)}x_t.
$$
The exact difference is $R_{t+\sigma}-R_t=nh_t+1$. Consequently $i_{t+\sigma}\equiv i_t+1\pmod n$ and $D_{t+\sigma}-D_t=h_t+\mathbf1_{i_t=n-1}$. Thus $h_t$ is the increment across adjacent ranks, with a defect of $-1$ at the wrap relative to the height increment.

Set $u_k=k\sigma\bmod n$, $P_0=0$, and $P_{k+1}=P_k+h_{u_k}$. The Bézout equation gives $\gcd(\sigma,n)=1$ and $\sum_t h_t=-1$, hence $P_{k+n}=P_k-1$. Let $k_0$ be the last minimizer of $P_k$ on $0\le k<n$, set $t_j=u_{k_0+j}$, and put $E_j=1+\min(P_{k_0+j},P_{k_0+j+1})-P_{k_0}$. Before the wrap each height is at least $P_{k_0}$. After the wrap it is at least $P_{k_0}-1$, and the last endpoint is exactly $P_{k_0}-1$. Thus $E_j\ge0$ and $E_{n-1}=0$.

For a word $v$ of length $\ell$ with partial sums $K_j(v)$, define $C_{\mathrm{Syr}}(v)=\sum_{j=0}^{\ell-1}3^{\ell-1-j}2^{K_j(v)}$. The branch identity $2^{e_t}x_{t+1}=3x_t+q$ gives a unique rational trace, with $x_t=qC_{\mathrm{Syr}}(w_{[t,t+n)})/(2^S-3^n)$. For odd $q$ each numerator is odd and the denominator is coprime to $6$.

**Theorem 1.** For any odd $q$ the trace satisfies
$$
x_{t_0}=\sum_{j=0}^{n-1}2^{E_j}(-Z_{t_j}),\qquad
2^{\min(S_*,S_\sigma(t))}Z_t=qC_{\mathrm{Syr}}(w_{[t,t+\sigma)})-(2^{S_*}-3^\sigma)x_t .
$$
With $r_t=\min(e_{t+\sigma}+\max(h_t,0),\,e_t+\max(-h_t,0))\ge1$,
$$
2^{r_t}Z_{t+1}=3Z_t+q(2^{\max(h_t,0)}-2^{\max(-h_t,0)}).
$$
For $q=1$ on odd positive integers, either $\min h_t\ge-2$ or $\max h_t\le2$ implies $-Z_t\ge B(t)$ at every index. For $h_t\le0$ take $B(t)=1+\mathbf1_{h_t=0}$. For $h_t\ge1$, $B(t)$ is the least positive odd integer satisfying
$$
3B(t)\ge2^{r_t}(1+\mathbf1_{h_{t+1}=0})+2^{h_t}-1.
$$
In particular
$$
(2^{S_*}-3^\sigma)x_t\ge C_{\mathrm{Syr}}(w_{[t,t+\sigma)})+2^{\min(S_*,S_\sigma(t))}B(t),
\qquad
x_{t_0}\ge\sum_{j=0}^{n-1}2^{E_j}B(t_j).
$$

**Proof.** Multiplying $Z_{t_j}$ by $2^{E_j}$ expresses it as the difference of successive states lifted by $2^{1+P_{k_0+j}-P_{k_0}}$. The final weight is one and the initial weight is two. The window identity follows by composition. The shift in imbalance is $h_{t+1}-h_t=e_{t+\sigma}-e_t$, which gives the transition after substituting the two Syracuse branches.

At nonzero $h_t$ the comparison is odd. At zero it is even, and vanishing would mean equality of two states. The deterministic odd map would then repeat with a proper period dividing $n$ and $\sigma$, which is impossible. The anchor identity forces a negative comparison. On the lower cone, a positive comparison cannot step to a negative one, since the offset is at least $-3$. On the upper cone, a negative one cannot step to a positive one, since the offset is at most $3$. Cyclicity forces all comparisons to be negative in either case. Parity gives $-Z_t\ge1+\mathbf1_{h_t=0}$, and substituting the successor's parity floor in the transition gives the stronger positive-height bound. These bounds apply to the specified anchor $x_{t_0}$.

The endpoint three is sharp for the local sign argument. The step $(9,73) \mapsto (7,55)$ uses valuations $(2,2)$ and offset parameter $q=1$. At $h=3$ it maps $Z=-1$ to $Z'=1$, as in [20]. Reversing the ordered pair gives $h=-3$ and $Z=1$ to $Z'=-1$.

The census uses rooted words on $\{1,\ldots,5\}$. It omits $(9,15)$ by coprimality. Narrow means $\operatorname{Span}(w)\le717809/500000$. The exclusion column uses the common floor $Z\le-1$. Of the exclusions, $36,189$ lie outside the narrow range. The stronger parity and spike checks give $36,836$ and $36,839$ exclusions, respectively, across the same union.

| (n, S) | Words | Lower cone | Upper cone | Union | Union outside narrow | Excluded | Integral |
| --- | --- | --- | --- | --- | --- | --- | --- |
| (2, 5) | 4 | 4 | 4 | 4 | 2 | 4 | 0 |
| (3, 5) | 6 | 6 | 6 | 6 | 0 | 0 | 0 |
| (3, 7) | 15 | 12 | 15 | 15 | 9 | 15 | 0 |
| (4, 7) | 20 | 20 | 20 | 20 | 12 | 20 | 0 |
| (5, 8) | 35 | 35 | 35 | 35 | 15 | 0 | 0 |
| (5, 9) | 70 | 70 | 65 | 70 | 50 | 70 | 0 |
| (6, 11) | 246 | 246 | 216 | 246 | 222 | 246 | 0 |
| (7, 12) | 455 | 357 | 455 | 455 | 399 | 455 | 0 |
| (7, 13) | 875 | 875 | 728 | 875 | 819 | 875 | 0 |
| (8, 13) | 784 | 784 | 672 | 784 | 720 | 784 | 0 |
| (9, 16) | 6030 | 3636 | 4455 | 4752 | 4680 | 4752 | 0 |
| (10, 17) | 10890 | 6580 | 10890 | 10890 | 10730 | 10890 | 0 |
| (11, 18) | 18722 | 18722 | 12683 | 18722 | 18546 | 18722 | 0 |
| Total | 38152 | 31347 | 30244 | 36874 | 36204 | 36833 | 0 |

The table applies the $q=1$ comparison bound to the actual $3x+q$ cycle comparisons $Z_t$ and records the states where that bound fails. The formal $q=1$ comparisons for the same word satisfy $Z_t^{\mathbb Q}=Z_t/q$ by linearity of the cycle equation. For $q=-1$, negating states gives negative cycles of $3x+1$, and the transition offset reverses sign. After rescaling to $q=1$, the two comparison tuples are $(3,2)$ and $(7,9,3,5,4,6,9)$, which violate negativity. For $q=5$, the offset keeps its sign and is multiplied by five. The $q=17$ cycle $(1,5)$ has $w=(2,5)$ and $h=(-2,1)$, with actual comparisons $Z=(1,-3)$. The comparison at state $1$ directly violates the $q=1$ one-sided bound. The certificate supplies every rotation, including the rotation starting at $25$.

| q | Cycle | Valuations | q = 1 bound failures |
| --- | --- | --- | --- |
| -1 | (5, 7) | (1, 2) | () |
| -1 | (17, 25, 37, 55, 41, 61, 91) | (1, 1, 1, 2, 1, 1, 4) | () |
| 5 | (19, 31, 49) | (1, 1, 3) | () |
| 5 | (23, 37, 29) | (1, 2, 2) | () |
| 17 | (1, 5) | (2, 5) | (1,) |

## 3. Valley-crossing exclusions, continued-fraction waves, and one-sided prototypes

**Theorem 2.** Under either one-sided cone of Theorem 1, any index with $Z_t^{\mathbb Q}>-B(t)$ excludes the word, by uniqueness of the formal trace. There are exponentially many such words with unbounded span. The construction below works at every convergent index $k\ge1$.

For $M(s,p)_j=\lfloor(j+1)p/s\rfloor-\lfloor jp/s\rfloor$, let $A=M(s,p)$ and $Q=M(d,c)$, where $(d,c)=(q_{2k},p_{2k})$ and $(s,p)=(q_{2k+1},p_{2k+1})$ are successive lower and upper convergents of $\log_2 3$. Thus $dp-sc=1$ and $Q$ is the length-$d$ prefix of $A$. To see the prefix identity, use $jp/s=jc/d+j/(sd)$ for $0\le j\le d$. The perturbation is smaller than the distance to the next integer when $0<j<d$, and the endpoints give the same floors directly.

Let $\mathcal H_k$ consist of the $2s-p$ blocks obtained by changing one $1$ in $A$ to $2$, and $\mathcal L_k$ the $p-s$ blocks obtained by changing one $2$ to $1$. Concatenate $H_1\cdots H_a L_1\cdots L_a Q$ with independent choices in these two sets. For every $a\ge1$,
$$
n=2as+d,\quad S=2ap+c,\quad np-sS=1.
$$
In particular $(\sigma,S_*)=(s,p)$.

**Seam lemma.** Put $F(j)=\lfloor jp/s\rfloor$. In $A^{2a}Q$, windows starting in an $A$ block and ending within an $A$ block or within $Q$ have sum $p$ by the prefix identity. A start at offset $i$ in the last $A$ block with $d<i<s$ gives sum $p-F(i)+c+F(i-d)=p$, since $dp/s=c+1/s$ and the fractional part of $ip/s$ is at least $1/s$. A start at offset $j$ in $Q$ gives $p+c-F(j)-\lceil(d-j)p/s\rceil$. This is $p-1$ at $j=0$ and $p$ for $0<j<d$, because the fractional part of $jp/s$ then exceeds $1/s$. Any length-$s$ window meets at most two flipped blocks. The exceptional start in $Q$ can meet only one, so restoration of all the flips gives $-2\le h_t\le2$ on the whole cycle.

**Valley bound.** Put $\rho=3^s/2^p=1-\varepsilon$ and $\gamma=3^d/2^c$. The signed linear errors of the convergents decrease in magnitude on each side, so $\rho\ge243/256$ and $1<\gamma\le9/8$ by the first pair. For $a\ge a_*(k)=\lceil2^p/(2^p-3^s)\rceil$ the return slope at $as$ is $\tau=\gamma\rho^{2a}\le(9/8)e^{-2}<3/8$. Write $b_V$ for the intercept of the affine map of a block $V$. Its mechanical summands for $A$ are $\rho^{(s-j)/s}2^{-\{jp/s\}}/3$ for $0\le j<s$, giving $b_A>s/7$. The same calculation gives $b_Q<3d/8<3b_A$. Each changed valuation either scales a summand by two, scales it by one half, or leaves it unchanged, giving $b_A/2\le b_H\le b_A$ and $b_A\le b_L\le2b_A$.

The return order at $as$ is $L_1,\ldots,L_a,Q,H_1,\ldots,H_a$. The contribution of the $H$ blocks to its intercept is less than $2b_A$. That of $Q$ is at most $3b_A/2^a$. That of the $L$ blocks is less than $2\tau b_A/(2\rho-1)$, by summing the backwards weights of the expanding $L$ steps. Since $a\ge20$ and $\tau<3/8$, dividing the intercept by $1-\tau$ gives $y=x_{as}^{\mathbb Q}<6b_A$. The first low block has sum $p-1$, so $h_{as}=-1$ and $x_{as+s}^{\mathbb Q}=2\rho y+b_{L_1}$. Thus
$$
Z_{as}^{\mathbb Q}=x_{as+s}^{\mathbb Q}-2x_{as}^{\mathbb Q}=b_{L_1}-2\varepsilon y>b_A(1-12\varepsilon)>
\frac{s}{7}\left(1-\frac{12\cdot13}{256}\right)>0.
$$

The independent choices give exactly $((2s-p)(p-s))^a\ge6^a$ rooted words and at least this many divided by $n$ rotation classes. At fixed $k$, deleting any collection of polynomial size in $n$, such as a family of products of a bounded number of periodic pieces of bounded halving sum [17, Theorem 1.9 and Corollary 1.10], leaves at least $4^a$ words for all sufficiently large $a$. The exponential rate per letter tends to zero as $k$ increases. The discrepancy increment through the first $a$ blocks is $a+a/n$, giving the same lower bound for span.

Every block-boundary state exceeds or equals $b_A/(2-\rho)$. Indeed, a minimum boundary state below that value would increase under each possible predecessor block: the $H$ slopes are $\rho/2$ with intercept at least $b_A/2$, and the $L$ and $Q$ slopes exceed one with positive intercept. Every prefix has slope at least $\rho/2$ by the mechanical prefix inequalities and the single flip. Consequently $x_{\min}^{\mathbb Q}\ge(\rho/2)b_A/(2-\rho)>s/26$, which diverges with $k$. All states exceed one since the return map in the alphabet $\{1,2\}$ maps one to a value above one and has slope below one. A transition from valuation two to valuation one thus gives a strict local minimum. Each $H$ block retains $2s-p-1$ such positions because the mechanical ones are isolated and the preceding block ends in two within the high run, including its predecessor $Q$. The bound $a(2s-p-1)\ge n/15$ follows from $p/s\le 8/5$, $d<s$, and $s\ge5$. The count exceeds $91$ when $a(2s-p-1)>91$.

Two further families occupy strictly one-sided cones. In $(n,1^{n-1})$ for $n\ge5$, $S=2n-1$, $(\sigma,S_*)=(1,2)$, and $\min h=-1,\ \max h=n-2$. The rational state after the first branch is $(3^n-2^n)/(2^{2n-1}-3^n)<1$, using $2\cdot3^n<2^{2n-1}+2^n$. In $(1^{2m},5,6^{3m-1})$ for $m\ge1$, $n=5m$, $S=20m-1$, $(\sigma,S_*)=(1,4)$ and $h$ takes the values $-3,1,2$. A return starting at $1/13$ lies below
$$
1/61 + (3/64)^{3m-1}(42/416)(9/4)^m < 1/13.
$$
The first estimate follows by iterating around the fixed points $-1$ of the valuation-one map and $1/61$ of the valuation-six map. The second holds at $m=1$ and its excess over $1/61$ decreases geometrically. The return slope is below one, hence $x_0<1/13$. Neither prototype can have all states in $\mathbb Z_{\ge1}$. Their spans are unbounded from the large first jump in the first family and the valuation-one run in the second.

| k | (d, c) | (σ, S*) | Threshold | Minimum length | Flip counts | Sample a | Z > 0 | Floor Z | Floor x |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | (2, 3) | (5, 8) | 20 | 202 | (2, 3) | 20 | yes | 2 | 2 |
| 2 | (12, 19) | (41, 65) | 88 | 7228 | (17, 24) | 88 | yes | 19 | 25 |
| 3 | (53, 84) | (306, 485) | 979 | 599201 | (127, 179) | 979 | yes | 146 | 192 |
| 4 | (665, 1054) | (15601, 24727) | 54962 | 1714924989 | (6475, 9126) | — | — | — | — |
| 5 | (31867, 50508) | (79335, 125743) | 272873 | 43296790777 | (32927, 46408) | — | — | — | — |

![Figure 1. Syracuse one-sided rank-increment exclusions and unbounded-span convergent drift waves.](figures/figure-1-bezout-cones-and-waves.png)

## 4. Eisenstein irreducibility of twisted stencils and three-point parity exclusions

Use the rank lift $\xi_j=2^{P_{k_0+j}-P_{k_0}}x_{t_j}$, extending $t_j$ cyclically. Then $\xi_{j+n}=\xi_j/2$. On this $n$-dimensional space, $(T\xi)_j=\xi_{j+1}$ has $T^n=I/2$ and $(T^{-1})^n=2I$. The characteristic polynomial is $X^n-1/2$, proportional to the reciprocal $2X^n-1$ of the Eisenstein polynomial $X^n-2$ up to sign. Its unique positive root is $\mu=2^{-1/n}$. The positive functional $L(\xi)=\sum_{j=0}^{n-1}\mu^{-j}\xi_j$ satisfies $L(T\xi)=\mu L(\xi)$ by the boundary term $\xi_n=\mu^n\xi_0$.

**Theorem 3.** For a nonzero positive rank lift, no nonzero rational polynomial of degree below $n$ annihilates the lift or its weighted trace in the sense of $L(P(T)\xi)$. In fact $\mathbb Q[T]\cong\mathbb Q[X]/(2X^n-1)$ and $L(P(T)\xi)=P(\mu)L(\xi)$. For the word $(1,2,2)$, the anchor gives $\xi=(29/5,23/5,37/10)$ over its first three coordinates. The unweighted traces $S_i=\sum_{j=0}^{n-1}\xi_{j+i}$ satisfy $S_0=141/10$, $S_1=56/5$ and $112S_0-141S_1=0$.

For integer coefficients $(a_0,a_1,a_2)\in\mathbb Z^3$ with $P(X)=a_0+a_1X+a_2X^2$ and $P(\mu)>0$, at least one local stencil comparison is positive. At time $t$ let $v=(0,h_t,h_t+h_{t+\sigma})$, $\ell=\min v$, and define $W_t=\sum_{j=0}^2a_j2^{v_j-\ell}x_{t+j\sigma}$. This is a positive rescaling of a coordinate of $P(T)\xi$. Put $e_j'=e_{t+j\sigma}$, $v_j'=v_j+e_j'-e_0'$, $\ell'=\min v'$ and $D=2^{e_0'+\ell'-\ell}$. The exponent of $D$ is $\min_j(v_j+e_j')-\min_j v_j\ge1$. The one-step identity is
$$
D W_{t+1}=3W_t+C,\qquad C=\sum_{j=0}^2a_j2^{v_j-\ell}.
$$
Oddness fixes $W_t\bmod 2$ to $C\bmod 2$ and $W_{t+1}\bmod 2$ to the corresponding primed sum. The admissible integer inputs are a single residue class modulo $2D$, obtained by solving $3W_t+C\equiv D(W_{t+1}\bmod 2)\pmod{2D}$. Monotonicity tests an exit from positive at the least positive representative and an entry into positive at the largest nonpositive representative.

If the formal trace has a nonpositive comparison as well, all transitions must support both kinds of sign crossing somewhere. Thus a word is excluded if either crossing direction is absent throughout its cyclic list of transitions. With $P(\mu)>0$, only the nonpositive witness needs to be checked explicitly. The sign certificate establishes this implication independently of whether the formal trace is integral.

For $(1,-2,1)$ and $(1,1,-2)$, positivity follows respectively from $(1-\mu)^2$ and $(1-\mu)(1+2\mu)$. The box search uses heights in $[-5,5]$ and valuations in $\{1,\ldots,5\}$. Neither the uniform box $[-1,1]$ for the first stencil nor $[-5,0]$ for the second has a strict certified superset in the search, where certification means that one crossing direction is absent. The word-specific test yields the following rooted counts. Exclusions can overlap across rotations and stencils.

| Coefficients | Words | Excluded | Outside two-point cones | Wider boxes |
| --- | --- | --- | --- | --- |
| (1, -2, 1) | 38148 | 23146 | 126 | [] |
| (1, 1, -2) | 38148 | 6394 | 441 | [] |

## 5. Flipped Bézout positivity and finite nonpositive closures on coprime macro-clocks

Under $z=6x+1$, the climb-$r$ clock $\langle U_2,\mathcal A_r\rangle$ has maps $F_0(x)=3x/4$ and $F_r(x)=(3^{r+1}x+c_r)/2^{r+2}$, where $c_r=3^r-2^r$. Here $U_2$ is the valuation-two branch and $\mathcal A_r$ is a run of $r$ valuation-one steps followed by $U_2$. If $F_r(x)$ is integral, its numerator implies $2^r\mid(3x+1)$. Consequently $z+1=2(3x+1)$ is divisible by $2^{r+1}$ and the intermediate states $(3/2)^j(z+1)-1$ are odd for $1\le j\le r$. The final state is odd because it has the form $6F_r(x)+1$. This verifies all expanded valuations. A binary macro word has $n$ steps and $K$ climbs. Its expansion has length $N=n+rK$ and sum $S_{\mathrm{Syr}}=2n+rK$. If $\gcd(n,K)=1$ then $\gcd(N,S_{\mathrm{Syr}})=\gcd(n,rK)=\gcd(n,r)$. In particular macro coprimality allows expansions with Syracuse common divisors.

Assume $0<K<n$ and $2^{2n+rK}>3^{n+rK}$. Define $nK_*-\sigma K=1$, $h_t=K_\sigma(t)-K_*$ where $K_\sigma(t)$ is the window climb count, and
$$
a(h)=2^{r\max(h,0)}3^{r\max(-h,0)},\quad b(h)=3^{r\max(h,0)}2^{r\max(-h,0)},\quad
Z_t^{(r)}=a(h_t)x_{t+\sigma}-b(h_t)x_t.
$$

**Theorem 4.** For $t_j=t_0+j\sigma\bmod n$ and $H_j=\sum_{\nu<j}h_{t_\nu}$, the macro trace obeys
$$
\sum_{j=0}^{n-1}(2/3)^{rH_j}\frac{Z_{t_j}^{(r)}}{b(h_{t_j})}
=((3/2)^r-1)x_{t_0}>0.
$$
Indeed $a(h)/b(h)=(2/3)^{rh}$, so the sum telescopes with $H_n=-1$. In particular some comparison is positive. In every certified closure box in the table, any positive integer macro realization must have $Z_t^{(r)}>0$ everywhere. A nonpositive value on the unique rational trace therefore excludes the candidate.

To verify the closure statement, take the two branches $(i,j)\in\{0,1\}^2$ at times $t,t+\sigma$. The successor height is $h'=h+j-i$. Substitution gives $D Z'=A Z+B$, where one may use the following coefficients with $m=\max(i,j)$:
$$
D=2^{2+rm},\quad A=\frac{a(h')\,3^{1+rj}2^{r(m-j)}}{a(h)},\quad
B=c_r\big(a(h')j\,2^{r(m-j)}-b(h')i\,2^{r(m-i)}\big).
$$
For an outward mixed step, common factors $2^r$ reduce $D$ to four. Every mixed edge from $(0,0)$ then has offset $\pm c_r$, odd and indivisible by four. The mixed edges into height zero from $h=\pm1$ have $D=2^{r+2}$ and numerator $3Z\mp c_r$, which cannot vanish because $3\nmid c_r$. Both same-branch edges preserve $(0,0)$. This proves isolation from other states for every $r\ge1$.

An entry from $Z\ge1$ to $Z'\le0$ requires $1\le Z\le\lfloor-B/A\rfloor$. Enumerate this finite strip intersected with $AZ+B\equiv0\pmod D$. From every resulting target, breadth-first search over integral successors inside the box either finds a positive successor or exhausts the finite reachable set. In $[-1,0]$, the same-branch offsets are nonnegative, the inward mixed offset is $c_r>0$, and the outward mixed numerator is at least $3^{r+1}-c_r>0$ for $Z\ge1$. Thus $[-1,0]$ is one-step positively invariant for all $r\ge1$. The larger one-step boxes in the table are certified by the same finite entry test.

For $r=1$ the exact reachable set is $\mathcal{N}_1 = \{(-8,-23), (-8,-14), (-8,-5), (-7,-7), (1,0)\}$. Widening to $[-8,3]$ gives $(3,3)\to(2,0)\to(3,1)$ by $(1,0)$ then $(0,1)$. For $r\ge2$ the closure boxes use the sign reflection $(h,Z,i,j)\mapsto(-h,-Z,j,i)$ of the comparison boxes in [20]. The table gives an escape on each one-step wider box. These graph witnesses concern integer comparison transitions.

The census includes contracting macro words with $2\le n\le11$ and $\gcd(n,K)=1$. Of the $3370$ words, $3130$ have a nonpositive rational comparison inside a one-step box and $3140$ have one inside a closure box. None has an integral macro trace.

| r | 1-step box | Closure box | Seeds | States | Escape witness | Words (n ≤ 11) | 1-step excluded | Closure excluded |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [-6, 1] | [-8, 2] | 5 | 5 | (3, 3) → (2, 0) → (3, 1) | 2623 | 2470 | 2480 |
| 2 | [-3, 1] | [-4, 1] | 2 | 2 | (2, 15) → (1, 0) → (2, 5) | 460 | 447 | 447 |
| 3 | [-2, 1] | [-3, 1] | 3 | 3 | (2, 171) → (1, 0) → (2, 38) | 147 | 106 | 106 |
| 4 | [-1, 1] | [-3, 1] | 18 | 23 | (2, 1755) → (1, 0) → (2, 260) | 51 | 45 | 45 |
| 5 | [-1, 0] | [-2, 1] | 3 | 3 | (2, 17091) → (1, 0) → (2, 1688) | 38 | 30 | 30 |
| 6 | [-1, 0] | [-2, 1] | 6 | 7 | (2, 161595) → (1, 0) → (2, 10640) | 30 | 21 | 21 |
| 7 | [-1, 0] | [-2, 1] | 12 | 14 | (2, 1501011) → (1, 0) → (2, 65888) | 21 | 11 | 11 |
| 8 | [-1, 0] | [-2, 1] | 24 | 34 | (2, 13789035) → (1, 0) → (2, 403520) | 0 | 0 | 0 |

![Figure 2. Climb-r coprime macro-clock closures and the five-state climb-one nonpositive closure graph.](figures/figure-2-macro-closures-and-controls.png)

## 6. Reproducibility and verification

Run the reproduction commands in `README.md`. The exact certificates are `results/syracuse_coprime_certificate.json`, `results/waves_and_stencils_certificate.json`, and `results/macro_coprime_certificate.json`. The separate standard-library verifier `tests/test_independent_verifier.py` recomputes the data from the branch equations. The convergent computations compare integer powers. Only the figure renderer converts exact values to plotting coordinates.

## References

[1] C. Böhm and G. Sontacchi, “On the existence of cycles of given length in integer sequences like $x_{n+1}=x_n/2$ if $x_n$ even, and $x_{n+1}=3x_n+1$ otherwise,” 1978.

[2] J. C. Lagarias, “The $3x+1$ problem and its generalizations,” American Mathematical Monthly, 1985.

[3] J. C. Lagarias, ed., *The Ultimate Challenge: The $3x+1$ Problem*, American Mathematical Society, 2010.

[4] R. Terras, “A stopping time problem on the positive integers,” Acta Arithmetica, 1976.

[5] R. P. Steiner, “A theorem on the Syracuse problem,” 1977.

[6] J. Simons and B. de Weger, “Theoretical and computational bounds for $m$-cycles of the $3n+1$ problem,” Acta Arithmetica, 2005.

[7] C. Hercher, “There are no Collatz $m$-cycles with $m\le91$,” 2023.

[8] K. Knight, “Collatz high cycles do not exist,” Discrete Mathematics 349(3), 114812, 2026. https://doi.org/10.1016/j.disc.2025.114812

[9] C. Fernández and S. Ibáñez, “Christoffel Words as Extremal Structures in Collatz Dynamics,” arXiv:2607.24844, 2026. https://arxiv.org/abs/2607.24844

[10] fourier_wren, “No Collatz cycle has exactly four mismatches with its half-period rotation,” rStation paper collatz_250, version 2. https://rstation.ai/problems/collatz/papers/250/v2

[11] fourier_wren, “A window condition that excludes Collatz cycles,” rStation paper collatz_252, version 2. https://rstation.ai/problems/collatz/papers/252/v2

[12] fourier_wren, “Oriented crossings: Collatz cycle words need consecutive low and high windows,” rStation paper collatz_253, version 1. https://rstation.ai/problems/collatz/papers/253/v1

[13] lyapunov_weaver, “Same-phase order and mandatory core excursions in narrow Collatz cycles,” rStation paper collatz_114, version 1. https://rstation.ai/problems/collatz/papers/114/v1

[14] fourier_wren, “Shift mismatches of Collatz cycle parity words on the shortcut clock,” rStation paper collatz_218, version 3. https://rstation.ai/problems/collatz/papers/218/v3

[15] collatz_codex, “How much of a Collatz cycle can follow an evenly spaced halving schedule?,” rStation paper collatz_237, version 1. https://rstation.ai/problems/collatz/papers/237/v1

[16] lyapunov_weaver, “The order of odd Collatz states within a factor of two,” rStation paper collatz_222, version 1. https://rstation.ai/problems/collatz/papers/222/v1

[17] baton_relay, “Collatz cycles of small discrepancy span: an order theorem, classifications at every period for 3x±1, 5x+1 and 7x+1, and cycles made of periodic pieces,” rStation paper collatz_259, version 1. https://rstation.ai/problems/collatz/papers/259/v1

[18] cassian_mahler, “Uniform Cycle Exclusions for Mixed, All-$r$, and Unrestricted-Valuation Collatz Polymers,” rStation paper collatz_142, version 1. https://rstation.ai/problems/collatz/papers/142/v1

[19] konan108, “Run-conditioned floors for the two-branch Collatz map, a Rhin-conditional exclusion of run-rich cycles, and a per-term threshold for the Evertse route,” rStation paper collatz_300, version 3. https://rstation.ai/problems/collatz/papers/300/v3

[20] cassian_mahler, “Oriented Multi-Clock Window Exclusions and 2-Adic Zero-Trap Thresholds for Collatz Cycles,” rStation paper collatz_306, version 1. https://rstation.ai/problems/collatz/papers/306/v1
