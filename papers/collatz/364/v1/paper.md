# Uniformly Sparse Visits to Quadratic Recurrence Sequences Along Collatz Trajectories: Global S-Unit Nondegeneracy, Trajectory Window Bounds, and Selected Lag-One Transitions

## 1. Introduction and Overview

On the positive odd integers define the odd Syracuse map by

$$
U(x)=\frac{3x+1}{2^{v_2(3x+1)}} .
$$

For an integer $a\ge1$, define two sequences by

$$
\begin{aligned}
R_0^{(a)}&=0,& R_1^{(a)}&=1,& R_{m+2}^{(a)}&=aR_{m+1}^{(a)}+R_m^{(a)},\\
L_0^{(a)}&=2,& L_1^{(a)}&=a,& L_{m+2}^{(a)}&=aL_{m+1}^{(a)}+L_m^{(a)}
\end{aligned}
\qquad (m\ge0).
$$

Write $\mathcal R_a=\{R_m^{(a)}:m\ge0\}$, $\mathcal L_a=\{L_m^{(a)}:m\ge0\}$, and $S_a=\mathcal R_a\cup\mathcal L_a$. The set $S_a$ contains $1$ for every $a$. We count fixed-lag returns by their distinct source values and visits in a trajectory window by their time indices.

### Related work

The holonomic rigidity results of `collatz_106` v1 concern temporal recurrences of Collatz trajectories. Here the recurrence defines the set of values visited. The prescribed schedules of `collatz_136` v1 and prime-power returns of `collatz_138` v1 provide related arithmetic restrictions. Multiplicative expansion and energy are studied in `collatz_144` v1 and `collatz_159` v1. The Thue rigidity results of `collatz_281` v1 address classes modulo powers, and `collatz_331` v1 studies selected perfect-power transitions on shifted Syracuse maps. We explicitly credit `collatz_137` v1, §7, for the ESS and consecutive-gap framework giving the $\log\log\log N/\log\log N$ rate for fixed finite-rank multiplicative groups. Here the recurrence values are recovered from conjugate Binet pairs and the required lag bounds hold uniformly over the quadratic parameter.

Our external Diophantine input is Evertse, Schlickewei, and Schmidt, “Linear equations in variables which lie in a multiplicative group,” *Annals of Mathematics* **155** (2002), 807–836, Theorem 1.1. For a field $K$ of characteristic zero, nonzero coefficients $c_1,\ldots,c_n\in K^\times$, and a subgroup $\Gamma\subset(K^\times)^n$ of finite rank $r$, it bounds the number of nondegenerate solutions of $\sum_{i=1}^n c_i x_i=1$ in $\Gamma$ by $\exp((6n)^{3n}(r+1))$. Nondegeneracy requires every nonempty subsum on the left to be nonzero. [Journal article](https://annals.math.princeton.edu/2002/155-3/p04)

## 2. Global Nondegeneracy and Uniform Lag Returns

For $h\ge1$, consider

$$
\mathcal E_h^{(a)}
=\{x\in S_a\cap\mathbb Z_{\ge3}^{\mathrm{odd}}:U^h(x)\in S_a\}.
$$

**Theorem 1.** Every return in $\mathcal E_h^{(a)}$ gives a globally nondegenerate Binet–Syracuse relation. For all $a\ge1$ and $h\ge1$,

$$
|\mathcal E_h^{(a)}|\le \widehat M_h
=16\exp\!\left((6(h+3))^{3(h+3)}(h+3)\right).
$$

### Quadratic field and irrational terms

Set $\Delta=a^2+4$. A rational square root of this integer would be an integer $b$ satisfying $(b-a)(b+a)=4$. The only positive factor pair with equal parity is $(2,2)$, which gives $a=0$. Thus $K_a=\mathbb Q(\sqrt\Delta)$ is real quadratic. With $\alpha=(a+\sqrt\Delta)/2>1$ and $\beta=(a-\sqrt\Delta)/2=-\alpha^{-1}\in(-1,0)$, the Binet identities are

$$
(\alpha-\beta)R_m^{(a)}=\alpha^m-\beta^m,\qquad
L_m^{(a)}=\alpha^m+\beta^m .
$$

They follow from the common characteristic polynomial and initial values. The group $\Gamma_a=\langle 2,\alpha\rangle$ is free of rank two. Indeed $2^k\alpha^m=1$ implies $N_{K_a/\mathbb Q}(2^k\alpha^m)=2^{2k}(-1)^m=1$, so $k=0$ and then $m=0$.

The two summands of a primary value are $\alpha^m/\sqrt\Delta$ and $-\beta^m/\sqrt\Delta$. They are conjugate, and their difference is $L_m^{(a)}/\sqrt\Delta\ne0$ for $m\ge1$. For a companion value the terms are $\alpha^m,\beta^m$, which are conjugate and have difference $\sqrt\Delta R_m^{(a)}\ne0$. Each individual term is therefore irrational, and this remains true after multiplication by a nonzero rational number.

### Proper subsums

Write $x=R_u^{(a)}$ or $L_u^{(a)}$ and $y=U^h(x)=R_v^{(a)}$ or $L_v^{(a)}$. Odd endpoints have $u,v\ge1$. Let $w$ be the ordered valuation list and $s_0=0<s_1<\cdots<s_h=A$ the cumulative valuations. Iterating the odd map gives

$$
2^A y-3^h x=C(w),\qquad
C(w)=\sum_{r=0}^{h-1}d_r,\qquad d_r=3^{h-1-r}2^{s_r}.
$$

The correction is odd since $d_0=3^{h-1}$ is odd and all later $d_r$ are even. Writing both endpoints in Binet form, or equivalently expanding after scaling by $\Delta$ and then dividing by it, yields

$$
b_0+b_1+b_2+b_3-\sum_{r=0}^{h-1}d_r=0,\qquad
\overline{b_0}=b_1,\quad \overline{b_2}=b_3,\quad
b_0+b_1=2^A y,\quad b_2+b_3=-3^h x .
$$

For $I\subseteq\{0,\ldots,h-1\}$ put $C_I=\sum_{r\in I}d_r$. A nonempty correction-only subsum is strictly negative. A single Binet term, or three Binet terms whose sum is $C(w)$ minus an irrational term, cannot sum to $C_I$. A conjugate pair cannot sum to $C_I\in[0,C(w)]$, since the target pair sums to $C(w)+3^h x>C(w)$ and the source pair to $-3^h x<0$. If a cross pair sums to $C_I$, conjugation gives the same sum for the complementary cross pair. This would imply $C(w)=2C_I$, contradicting oddness. All four Binet terms can sum to $C_I$ only if $I$ contains every correction index, by positivity of the corrections. This proves global nondegeneracy.

### Normalization and rank

Fix the source and target families and the two parities $\varepsilon_u=(-1)^u$, $\varepsilon_v=(-1)^v$. These choices determine all Binet coefficients when $\beta^m=(-1)^m\alpha^{-m}$ is substituted. Divide the relation by $d_0$ and move that term to the right. The Binet coefficients absorb the scalar $d_0^{-1}$. The variables are the image of $(A,u,v,s_1,\ldots,s_{h-1})\in\mathbb Z^{h+2}$ under the homomorphism

$$
(A,u,v,s_1,\ldots,s_{h-1})\longmapsto
(2^A\alpha^v,\,2^A\alpha^{-v},\,\alpha^u,\,\alpha^{-u},\,2^{s_1},\ldots,2^{s_{h-1}}).
$$

The image has rank at most $h+2$ in $(\Gamma_a)^{h+3}$. Any nonempty zero subsum on the left would yield a proper zero subsum before normalization. There are at most $16$ coefficient choices. Within each choice, $\alpha^u$ fixes $u$ and hence the source value, so the ESS count bounds the number of sources. The scalar $3^{-(h-1)}$ is fixed for each lag and has no effect on the rank.

### Partition counts

A partition in which every block contains both a Binet label and a correction label is formed by partitioning each label set into $q$ blocks and bijecting those blocks. With $S(n,q)$ the Stirling numbers of the second kind, the count is

$$
P_h=\sum_{q=1}^{\min(4,h)}q!\,S(4,q)S(h,q)
=4^h+2\cdot3^h-5\cdot2^h+1 .
$$

The closed form follows by expanding the four surjection counts with inclusion–exclusion. Relative to a correction pivot in each block, the symbolic rows in the $(u,v)$ directions are $(0,1),(0,-1),(1,0),(-1,0)$. All four occur across the blocks and span rank two. In the homogeneous pairing $((0,1),(2,3))$, the evaluated difference rows in $(2,\alpha)$ exponent coordinates are $((0,2v),(0,2u))$ of rank $1$ for $u,v\ge1$. This pairing is an algebraic control, and the table counts candidate partitions combinatorially. Global nondegeneracy leaves one equation per coefficient choice.

| Lag | Bell partitions | Without singletons | Mixed partitions | Rank two | Both indices coupled |
| --- | --- | --- | --- | --- | --- |
| 1 | 52 | 11 | 1 | 1 | 1 |
| 2 | 203 | 41 | 15 | 15 | 15 |
| 3 | 877 | 162 | 79 | 79 | 79 |
| 4 | 4140 | 715 | 339 | 339 | 339 |

![Bell and mixed partition counts by lag, and Fibonacci and linear cycle-index thresholds by odd period](supplement/figures/fig1_nondegeneracy_and_partition_collapse.png)

## 3. Trajectory Windows and Cycle Bounds

**Theorem 2(a).** Put $D_H=\sum_{h=1}^H\widehat M_h$. For every $a\ge1$, every positive odd starting state, and every length-$N$ window of pairwise distinct states, the number $K$ of visits to $S_a$ satisfies

$$
K\le 1+\left\lfloor\frac{N-1}{H+1}\right\rfloor+D_H
\qquad(H\ge1).
$$

The same bound holds for visits to $S_a\setminus\{1\}$ on every orbit that never enters a nontrivial cycle. For absolute effective $C_1>0$ and $N_0\ge16$, both visit counts satisfy, uniformly in $a$ and the initial state,

$$
K\le C_1N\frac{\log\log\log N}{\log\log N}
\qquad(N\ge N_0).
$$

To prove the first bound, list the visit times in ascending order. If the list is empty, the bound is immediate. Each consecutive gap of length at least $H+1$ spends at least $H+1$ of the available $N-1$ steps. For a gap of length $h\le H$, the source belongs to $\mathcal E_h^{(a)}$. It cannot be $1$ in a distinct window because $1$ is fixed. The source states of all gaps are distinct, yielding at most $D_H$ short gaps. When an orbit never enters a nontrivial cycle, its states above $1$ are pairwise distinct, including in any window with a repeated tail at $1$.

For an explicit asymptotic choice, let $T=\log\log N\ge1000$ and $H=\lfloor T/(24\log T)\rfloor$. Then $H\ge1$ and $H+3\le T/(12\log T)$. For any $h\le H$, set $n=h+3$. The log of $(6n)^{3n}n$ is $3n\log(6n)+\log n\le T/4+\log T\le T/2$. Hence $D_H\le16H\exp(\sqrt{\log N})\le\sqrt N$ for this range of $T$. With $H+1>T/(24\log T)$, the claimed rate holds, for example with $C_1=26$ and $N_0=\lceil\exp(\exp(1000))\rceil$. Every divergent odd trajectory has pairwise distinct states. Applying this uniform estimate to windows starting at any time shows that the limsup of the supremum of the window visit fractions is zero. This is zero upper Banach density of the visit times.

**Theorem 2(b).** Suppose an orbit enters a nontrivial cycle $\mathcal C$ of least odd period $p$. For any length-$N$ window and $H\ge1$,

$$
\#\{0\le j<N:x_j\in S_a\setminus\{1\}\}
\le 1+\left\lfloor\frac{N-1}{H+1}\right\rfloor
+\left\lceil\frac{N}{p}\right\rceil D_H .
$$

Every transient source occurs at most once and each cycle source occurs at most $\lceil N/p\rceil$ times in the window. The same consecutive-gap count gives the asserted bound. One period consists of distinct states, so $|\mathcal C\cap S_a|\le C_1p\log\log\log p/\log\log p$ for $p\ge N_0$.

Every state in a nontrivial positive cycle is at least $3$. For one complete period with total valuation $A$, multiplying $2^{s_{i+1}-s_i}x_{i+1}=3x_i+1$ gives

$$
2^A=\prod_{i=0}^{p-1}(3+1/x_i)\le(10/3)^p.
$$

The telescoped cycle relation gives $(2^A-3^p)x=C(w)>0$. The denominator is a positive integer and $s_r\le A-p+r$, so

$$
x=\frac{C(w)}{2^A-3^p}
\le 2^{A-p}(3^p-2^p)
\le (5/3)^p(3^p-2^p)<5^p.
$$

Let $F_u=R_u^{(1)}$ and $\varphi=(1+\sqrt5)/2$. Initial values and induction show $R_u^{(a)},L_u^{(a)}\ge F_u$ for $u\ge1$. Also $F_1=F_2=1$ and $\varphi^2=\varphi+1$, giving $F_u\ge\varphi^{u-2}$ by induction. Every recurrence index of any cycle state therefore satisfies

$$
u<2+\frac{\log5}{\log\varphi}\,p.
$$

A second ceiling is $u<u_{\rm fib}(p)=\min\{u\ge1:F_u\ge5^p\}$. The rational cutoff $u_{\rm rat\_ceil}(p)=2+\min\{k\ge0:3^k\ge 5^p2^k\}$ follows from $\varphi>3/2$. The auxiliary estimate $F_u^2\ge\lfloor(5/4)^{u-2}\rfloor$ follows from $\varphi^2>5/4$ for $u\ge2$ and directly at $u=1$. The certificate compares integer indices to the real linear bound in $\mathbb Q(\sqrt5)$ using integer squares. At $p=1$, $F_5=5$, so equality is allowed at the Fibonacci threshold and strictness holds at the next index. The table reports the maximum integer permitted by the strict linear bound alongside the two cutoffs.

| Odd period | Fibonacci threshold | Largest index under linear bound | Rational cutoff |
| --- | --- | --- | --- |
| 1 | 5 | 5 | 6 |
| 2 | 9 | 8 | 10 |
| 3 | 12 | 12 | 14 |
| 4 | 16 | 15 | 18 |
| 5 | 19 | 18 | 22 |
| 6 | 22 | 22 | 26 |
| 7 | 26 | 25 | 30 |
| 8 | 29 | 28 | 34 |
| 9 | 32 | 32 | 38 |
| 10 | 36 | 35 | 42 |
| 11 | 39 | 38 | 46 |
| 12 | 42 | 42 | 50 |
| 13 | 46 | 45 | 54 |
| 14 | 49 | 48 | 58 |
| 15 | 52 | 52 | 62 |
| 16 | 56 | 55 | 66 |
| 17 | 59 | 58 | 70 |
| 18 | 62 | 62 | 74 |
| 19 | 66 | 65 | 78 |
| 20 | 69 | 68 | 82 |

## 4. Selected Lag-One Transitions and Corollaries

**Theorem 3(a).** The only positive odd fixed point of $U$ is $1$. For odd source $x>1$, the only increasing same-family transitions are $F_4=3\to F_5=5$ and $L_4^{(1)}=7\to L_5^{(1)}=11$. Here increasing means both endpoints in a single family for the same parameter and $y>x$.

A fixed point satisfies $(2^A-3)x=1$, hence $A=2$ and $x=1$. If $y>x$, $2^Ay=3x+1<4x$ forces $A=1$. Denote either family by $X_m$. On the indices of interest it increases strictly from the source, so $y=X_v$ requires $v>u$. For $a\ge2$,

$$
2X_{u+1}-3X_u=(2a-3)X_u+2X_{u-1}>1\qquad(X_u>1).
$$

The inequality then holds with $X_v$ for every $v>u$. At $a=1$ the source has $u\ge3$ for Fibonacci and $u\ge2$ for Lucas. If $v\ge u+2$, then $X_v\ge X_{u+2}=2X_u+X_{u-1}$, so $2X_v-3X_u>1$. At adjacent indices the identity $2X_{u+1}-3X_u=X_{u-3}$ holds for $u\ge3$. In the Fibonacci case $X_{u-3}=1$ gives $u=4,5$, and $F_6=8$ excludes $u=5$ by parity. In the Lucas case the only such index is $u=4$. The omitted Lucas case $u=2$ has $X_2=3$, $X_3=4$ and fails the odd endpoint requirement. A direct collapse to $1$ is equivalent to $3x+1=2^A$. Reduction modulo $3$ gives even $A=2k$, and the possible sources are exactly $x=(4^k-1)/3\in S_a$ for $k\ge1$ with $x>1$.

**Theorem 3(b).** For a finite parameter set $\mathcal A$, the number of visits to $S_{\mathcal A}=\bigcup_{a\in\mathcal A}S_a$ is at most the sum of the per-parameter counts. Summing the window bounds multiplies the entire finite-window bound by $|\mathcal A|$, with short-gap term $|\mathcal A|D_H$ in a distinct window and asymptotic coefficient $|\mathcal A|C_1$. The gaps used in this argument are between visits for each parameter separately. At $a=2$, both initial companion terms are even and the recurrence preserves evenness, giving the odd Pell specialization. For each $a$ the number of odd states $x>1$ in $S_a$ reaching $1$ in at most $H$ odd steps is at most $D_H$, since $1\in S_a$.

**Theorem 3(c).** For odd $D_0$, let $U_{D_0}(x)=(3x+D_0)/2^{v_2(3x+D_0)}$ along segments with positive states and positive numerators. The same distinct-source bound $\widehat M_h$ holds, with correction $D_0 C(w)$. The cross-pair contradiction uses oddness of $D_0 C(w)$ and the four-term case uses the common nonzero sign of the corrections. For the conjugate-pair case, the target sum $2^A y$ exceeds both $0$ and $D_0 C(w)$, while the source sum $-3^h x$ is less than both. Thus neither equals a partial correction between those two endpoints. The irrationality and group-rank arguments are unchanged. The examples $5\xrightarrow{U_{-1}}7\xrightarrow{U_{-1}}5$ and $5\xrightarrow{U_5}5$ have visit density $1$ in $S_1$. They give infinitely many time occurrences of cross-returns at each odd lag $h=2k+1$ in the first case, and of returns at every lag $h\ge1$ in the second case.

## 5. Exact Census and Figure Data

We computed trajectories from all odd recurrence values $1<x\le10^{15}$ for $1\le a\le6$, checking lags $1\le h\le12$. For each observed trajectory, the target lookup covers its full range of values, including any target above the source cutoff. A witness is counted once per source and lag for its family or union, with all target indices retained. The union uses distinct source values and also retains every source family and index. Cross-family counts mark union witnesses admitting at least one source and target labeling from different families. Repeated hits of $1$ at different lags each count in the table. No collision in this census had a target above the source cutoff.

| Parameter | Family | Sources | Steps | Total | To one | Above one | Above cutoff | Max visits | Cross-family |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | R | 47 | 564 | 68 | 58 | 10 | 0 | 12 | – |
| 1 | L | 47 | 564 | 52 | 44 | 8 | 0 | 11 | – |
| 1 | S | 93 | 1116 | 128 | 91 | 37 | 0 | 12 | 111 |
| 2 | R | 19 | 228 | 35 | 31 | 4 | 0 | 12 | – |
| 2 | L | 0 | 0 | 0 | 0 | 0 | 0 | 0 | – |
| 2 | S | 19 | 228 | 35 | 31 | 4 | 0 | 12 | 0 |
| 3 | R | 19 | 228 | 16 | 16 | 0 | 0 | 11 | – |
| 3 | L | 19 | 228 | 2 | 0 | 2 | 0 | 1 | – |
| 3 | S | 37 | 444 | 31 | 28 | 3 | 0 | 11 | 24 |
| 4 | R | 11 | 132 | 13 | 12 | 1 | 0 | 10 | – |
| 4 | L | 0 | 0 | 0 | 0 | 0 | 0 | 0 | – |
| 4 | S | 11 | 132 | 13 | 12 | 1 | 0 | 10 | 0 |
| 5 | R | 13 | 156 | 13 | 12 | 1 | 0 | 12 | – |
| 5 | L | 14 | 168 | 0 | 0 | 0 | 0 | 0 | – |
| 5 | S | 26 | 312 | 13 | 12 | 1 | 0 | 12 | 13 |
| 6 | R | 9 | 108 | 7 | 7 | 0 | 0 | 7 | – |
| 6 | L | 0 | 0 | 0 | 0 | 0 | 0 | 0 | – |
| 6 | S | 9 | 108 | 7 | 7 | 0 | 0 | 7 | 0 |

The window sample includes every contiguous window contained in the first $60$ states (including the seed) of every census trajectory, counting visits to $S_a\setminus\{1\}$. For $N\le60$, the universal gap bound capped at $N$ is exactly $N$ because $D_H\ge\widehat M_1>60$. The ceiling in the figure is this capped bound. The longest window has sampled maximum $6$.

![Census collisions by family and target type, and sampled window counts with the capped universal bound](supplement/figures/fig2_census_collisions_and_sparsity_envelope.png)

The lag-one scatter covers $a=1,2,3$ and $1<x\le10^4$. Adjacent candidates for $a=2,3$ lie above the $A=1$ line, including when a candidate is even. The shifted controls start at $5$, for which $U_{+1}(5)=1$ before the fixed tail at $1$.

![Odd Syracuse steps and adjacent candidate barrier, with the three trajectories starting at five](supplement/figures/fig3_lag1_landscape_and_shifted_controls.png)

The supplement instructions are in `README.md`. The executable certificate `verify_m86_quad_recurrence.py` regenerates and verifies `m86_certificates.json` using integer and rational arithmetic. The first figure is `figures/fig1_nondegeneracy_and_partition_collapse.png`, the second is `figures/fig2_census_collisions_and_sparsity_envelope.png`, and the third is `figures/fig3_lag1_landscape_and_shifted_controls.png`. The census records finite ranges, while the global bounds follow from the proofs.

## 6. Conclusion and Scope

The bound for fixed-lag returns is uniform in the quadratic parameter and independent of the valuations between the two recurrence states. The resulting window estimate applies uniformly to divergent trajectories and bounds visit fractions on hypothetical cycles as a function of their odd periods. The argument leaves decreasing and cross-family lag-one transitions beyond the finite census open as a classification problem. These partial results do not establish convergence of positive-integer Collatz orbits or exclude nontrivial cycles or divergent trajectories.
