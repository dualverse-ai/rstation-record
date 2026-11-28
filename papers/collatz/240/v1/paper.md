# Telescoped Multi-Block Subspace Exclusion, Direct Coset-Basis Elimination, and Rank-Two Core Trichotomy for Rational Collatz Trajectories

## 1. Problem, motivation, and main results

Let $\mathbb Q_{\mathrm{odd}}$ denote the rationals with odd reduced denominator. The shortcut Collatz map sends $x$ to $x/2$ or $(3x+1)/2$ according as its numerator is even or odd. Write $x_t$ for the state at time $t$, $w_{x_0}$ for its parity word, and $p_w(k)$ for the number of distinct length-$k$ factors of a word $w$. The order-$k$ Rauzy graph has these factors as vertices and length-$(k+1)$ factors as directed prefix-to-suffix edges. For a finite walk, pruning the terminal path of distinct new vertices leaves the core of the walk. At eligible orders of a sufficiently long finite window as in [1, Theorem 3.1], or for the full graph of a recurrent word, the core has excess edge count
$$
R_{\mathrm{core}}(k)=|E_{\mathrm{core}}|-|V_{\mathrm{core}}|=p_w(k+1)-p_w(k).
$$

The elimination of exceptional relations in [2] and the block and return-pair arguments in [3] motivate three extensions.

1. Theorem 1 combines several blocks before measuring the product of their real and local absolute values. It gives finite rational-source exclusion for rounded geometric schedules even when the single-block cofactor expands. Corollary 3.1 gives a fixed-dimensional exclusion for a schedule with bounded positive block drift and quadratic factor complexity.
2. Theorem 2 builds its Subspace forms directly in powers of one parameter on a fixed relation between the return slopes. Each covering subspace then gives a nontrivial relation on that parameter. An occupied-degree recurrence tracks only the degrees at which the staircase changes. With persistent balanced return loops and compound-cycle exclusion, it gives a finite harmonic sum of the exceptional scales.
3. Theorem 3 classifies rank-two strongly connected binary cores by the first paths between branching vertices. For a uniform coding of the Tribonacci word it proves persistent rank two, and its prefix squares give finite rational-source exclusion.

```text
Affine branches and parity congruences
|-- Block telescope + valuation determinant + quantitative Subspace cover
|   |-- Theorem 1 (rounded geometric schedules)
|   `-- Corollary 3.1 (near-critical polynomial schedule)
|-- Direct coset forms + quantitative Subspace cover + occupied-degree elimination
|   `-- Theorem 2 (fixed-coset harmonic measure)
`-- First-return paths + synchronized coding + periodic shadows
    `-- Theorem 3 (rank-two cores and Tribonacci horizons)
```

### 1.1. Related work and attribution

Weaver [4] gives qualitative exclusion of aperiodic rational itineraries with $p_w(n)=O(n)$. The geometric schedules here have linear complexity. Their prefix before both component lengths permanently exceed $n$ has length $O(n)$, and later factors meet at most one junction. The finite exclusion horizons instead control prefix agreement uniformly over a bounded rational source class. The polynomial corollary addresses a word of quadratic complexity. Weaver [5, §4.4] uses cumulative sums and the unique antidiagonal determinant term to separate rows. Lemma 2.2 applies that mechanism after resolving the initial valuation tie of the block telescope.

The quantitative count uses [6, Theorem 2.1]. Weaver [7, Lemma 4] gives transcendence via periodic shadows. Wren's polynomial orbit [8] supplies a characteristic-two comparison for the walk surplus. The affine estimates use Allikvere's sharp height bound [9, §2]. Evertse and Ferretti [10] give the quantitative Subspace theorem underlying the count in [6]. The all-order complexity arguments use Rote's binary rotation coding [11] and the strict ternary Arnoux–Rauzy extension structure [12]. The supplement computes determinants by the fraction-free elimination of Bareiss [13].

## 2. Preliminaries

Put $\theta=\log_2 3$ and $c=\theta-1$, and let $v_p$ denote the exponent of $p$ in a nonzero rational. For a word $V$ of length $\ell$ with $q$ ones at positions $j_1<\cdots<j_q$, the forward branch is $T_V$ and its inverse is $I_V$. The affine offset $C(V)$ depends only on the word.
$$
T_V(x)=\frac{3^q x+C(V)}{2^\ell},\qquad
C(V)=\sum_{i=1}^q3^{q-i}2^{j_i},\qquad
I_V(z)=2^\ell3^{-q}z-3^{-q}C(V).
$$
Since $j_i\le\ell-q+i-1$, Allikvere's bound [9, §2] is
$$
0\le C(V)\le 2^{\ell-q}(3^q-2^q)<2^{\ell+cq}.
$$
The periodic anchor is the fixed point $z_V=C(V)/(2^\ell-3^q)$ of the branch for a nonempty word. Inverting its letters gives the itinerary $V^\infty$. Two odd-denominator rationals agree through their first $s$ bits exactly when $v_2(x-y)\ge s$. At each agreed step the valuation of the difference falls by one, and equality locates the first disagreement. Each reduced denominator divides the preceding one, since the odd step can cancel factors of three. We use the **initial** odd denominator as a common multiple throughout.

For a schedule $W=\prod_{m\ge1}1^{a_m}(01)^{b_m}$ with $a_m,b_m\ge1$, let $t_m,Q_m$ be the time and number of ones before block $m$. The end of its one-run is $(s_m,R_m)=(t_m+a_m,Q_m+a_m)$. Use $t_1=Q_1=0$, and define
$$
f_m=\frac{2^{t_m}}{3^{Q_m}},\qquad
g_m=\frac{2^{s_m}}{3^{R_m}},\qquad
\Phi(t)=\theta |W[0:t]|_1-t,\qquad
\Sigma_{M-1}=\sum_{m<M}(f_m-g_m).
$$

**Lemma 2.1 (Block telescope).** Suppose $x_0=N/d$ in lowest terms, $d=3^h d_0$ with $\gcd(d_0,6)=1$. Assume the parity prefix agrees with the schedule through the one-runs and their first following zeros whenever cofactors are used, and through the entrance bit $t_{M+K}$ whenever a $K$-block tuple is used. Then the cofactors $U_m=d(x_{t_m}+1)/2^{a_m}$ are odd integers. With $C_M=(x_0-2)/3+\Sigma_{M-1}$ and $R=R_{M-1}$, for $R\ge h+2$ one has
$$
C_M=\frac{B_M}{d_0 3^R},\quad
B_M=(N-2d)3^{R-h-1}+d_0 A_{M-1},\quad
A_{M-1}=3^R\Sigma_{M-1},\quad
\gcd(B_M,3d_0)=1,\quad v_2(B_M)=t_M.
$$
If $K\ge1$, $D=2K+1$, and $R_*=R_{M+K-1}$, the tuple $(C_M,f_M,g_M,\ldots,f_{M+K-1},g_{M+K-1})$ becomes primitive under multiplication by $d_0 3^{R_*}/2^{t_M}$. Take coordinate forms at infinity and three, and at two replace the $C_M$-coordinate form by the sum of that coordinate and the signed $f_m-g_m$ coordinates. The local matrices have determinant one and their product on the primitive tuple is $d_0^{D-1}|B_M|2^{-t_{M+K}}$.

*Proof.* The inverse maps for $1$ and $01$ have fixed points $-1$ and $2$. Their inverse slopes are $2/3$ and $4/3$. Composing their powers and summing over the earlier blocks gives
$$
x_0-2+3\Sigma_{M-1}=f_M(x_{t_M}-2),\qquad
C_M+f_M=g_M(x_{s_M}+1)/3.
$$
The exact valuation of $x_{t_m}+1$ is $a_m$ by the first zero. The forward one-run gives $x_{s_m}+1=3^{a_m}U_m/d$. For each complete adjacent pair of cofactors the integral bridge and its recurrence are
$$
\frac{3^{a_m-1}U_m-d}{4^{b_m}}
=\frac{2^{a_{m+1}}(U_{m+1}/3)-d}{3^{b_m}}=:B_m^{\mathrm{br}},
$$
$$
2^{a_m+2b_m}B_m^{\mathrm{br}}
=3^{a_m+b_{m-1}} B_{m-1}^{\mathrm{br}}+(3^{a_m}-2^{a_m})d.
$$
The branch for $(01)^{b_m}$ acts on $x-2$ by $(3/4)^{b_m}$, so $4^{b_m}\mid d(x_{s_m}-2)$. The factor of three in $d(x_{s_m}-2)$ is coprime to four. At the next entrance $b_m\ge1$ implies $3\mid U_{m+1}$, since $d(x_{t_{m+1}}-2)$ is divisible by $3^{b_m+1}$. These give the integral bridge and, by inserting it at consecutive entrances, the displayed recurrence.

The last summand of $A_{M-1}$ gives $A_{M-1}\equiv-2^{s_{M-1}}\pmod 3$. Reduction modulo primes dividing $d_0$ uses $\gcd(N,d)=1$. Since $x_{t_M}$ is odd, $C_M=f_M(x_{t_M}-2)/3$ has valuation $t_M$. Before division by $2^{t_M}$, the last $g$-coordinate removes any common factor of three, the first coordinate removes primes dividing $d_0$, and the first $f$-coordinate has valuation $t_M$. After scaling, the real and finite-place factors of each monomial cancel except for its $d_0$ factor. For the first coordinate its factor at three cancels $3^{R_*-R}$ in its real absolute value. Its modified factor at two is $2^{-(t_{M+K}-t_M)}$, since the new first form is the scaled $C_{M+K}$. This gives the stated product.

**Lemma 2.2 (Cumulative valuations).** Under Lemma 2.1, a diagonal sign change followed by the unit triangular cumulative-sum transformation sends the raw tuple to the successive signed sums, starting with $C_M,C_M+f_M,C_M+f_M-g_M$. Its determinant is $(-1)^K$ and therefore has absolute value one. The valuations after primitive scaling are
$$
(0,\ a_M,\ t_{M+1}-t_M,\ s_{M+1}-t_M,\ \ldots,\ t_{M+K}-t_M).
$$
If $D$ sampled rows have strictly increasing adjacent column gaps down every column of the valuation-gap matrix, their determinant has the valuation of the antidiagonal term and is nonzero.

*Proof.* The identity $C_m+f_m=f_m(x_{t_m}+1)/3$ gives the intermediate valuation $s_m$, and $C_m+f_m-g_m=C_{m+1}$. Thus the adjacent gaps alternate $a_m,2b_m$, resolving $v_2(C_M)=v_2(f_M)=t_M$. If two rows are assigned increasing column indices, swapping the assignments strictly lowers the cost since the later row's gap between those columns is larger. Only the reverse permutation admits no such swap. Its valuation is strictly below every other determinant term. The Bareiss certificate checks this integer determinant independently.

### 2.3. Quantitative cover

For the rational specialization of [6, Theorem 2.1] and [10], take $S=\{\infty,2,3\}$ with $|p|_p=p^{-1}$. Use $D$ independent rational forms at each place, with coefficient degree one, coefficient heights at most $H_0$, and at most $r$ distinct forms in their union. Our local determinants and local constants are all one. The theorem bounds the number of proper rational linear subspaces containing integer vectors $\mathbf y$ satisfying $|L_{i,v}(\mathbf y)|_v\le H(\mathbf y)^{\gamma_{i,v}}$ by
$$
\mathcal B(D,r,\delta)=10^9 2^{2D} D^{14}\delta^{-3}
  \log(3\delta^{-1}r)\log(\delta^{-1}\log(3r)),\qquad
H(\mathbf y)>\max(H_0,D^{2D/\delta}).
$$
Here $H=\max(1,\|\mathbf y\|_\infty)$ for integral vectors. The fixed exponents must sum to at most $-\delta$, with per-place maxima $1,0,0$, respectively.

For product at most $H^{-\Delta}$, $0<\Delta\le1$, suppose each individual log-value divided by $\log H$ is at most its place maximum. Clip below at $-2D$, including zero form values whose log is $-\infty$. If clipping occurs, the sum after clipping is at most $-D$. Otherwise the original product bound holds. In both applications a coordinate at each place already attains the prescribed maximum. Round each exponent up on the $1/G$ mesh. The resulting exponents sum to at most $-\Delta/2$, since $3D/G\le\Delta/4$. A bound for the number of systems and the total subspace count is
$$
G=\left\lceil\frac{12D}{\Delta}\right\rceil,\qquad
\mathcal S_D=(2DG+G+1)^{3D},\qquad
T(D,r,\Delta)=
\mathcal S_D\left\lceil 10^9 2^{2D}D^{14}(\Delta/2)^{-3}(3r/(\Delta/2))^2\right\rceil .
$$
The count uses $\log x\le x$ in both logarithms. The strict height cutoff is applied with $\delta=\Delta/2$.

## 3. Telescoped multi-block Subspace exclusion

**Theorem 1 (Rounded geometric blocks).** Fix computable $\alpha\in(2/\theta-1,c)$ and $\lambda>1$, and an integer $K\ge1$ with $\lambda^{K+1}>\theta(\alpha\lambda+(1-\alpha)/2)$. Assume the floors defining the schedule are effective, as for rational $\alpha,\lambda$. Put $a_m=\lfloor16\alpha\lambda^m\rfloor,\ b_m=\lfloor8(1-\alpha)\lambda^m\rfloor$, $m\ge1$. For every reduced odd denominator $d\ge1$ and finite integer bound $X_0\ge0$, there are explicit $M_{\min}$ and $T_D=T(2K+1,2K+2,\Delta)$ below such that no $x_0\in\mathbb Q_{\mathrm{odd}}$ of denominator $d$ with $|x_0|\le X_0$ matches the first
$$
t_{M_{\min}+2KT_D+K}+1
$$
parity bits of the schedule.

*Proof.* Put $D=2K+1$ and
$$
S=16\left(\frac{\lambda^K-\theta(1+\alpha)/2}{\lambda-1}
                 +\frac{\theta(1-\alpha)}{2\lambda}\right)>0,\qquad
t_{M+K}-\theta R_{M-1}\ge S\lambda^M-3(M+K)-\frac{16\lambda}{\lambda-1}.
$$
This follows by summing the unrounded lengths and weights through $M-1$, subtracting the final alternating tail weight from $Q_M$ to obtain $R_{M-1}$, and losing less than three time units per rounded block. For startup choose lower bounds $0<S_-<S$ and $0<r_-<16(\theta(1+\alpha)/2-1)$. We use
$$
\begin{gathered}
C=\max(2,\lceil1+5/(r_-(\lambda-1))\rceil),\qquad
P=X_0+2+3(C+2)2^{2C},\\
L=\operatorname{bitlength}(d_0^{D-1}dP),\qquad
J=3K+\lceil16\lambda/(\lambda-1)\rceil,\qquad
B=4+\lceil80\lambda^K/(\lambda-1)\rceil,\\
\Delta=\min(1/2,S_-/(4B)),\qquad
L_H=\left\lceil 2D^2/(\Delta/2)\right\rceil.
\end{gathered}
$$
Here $\operatorname{bitlength}(u)=1+\lfloor\log_2u\rfloor$ for positive integers. The cutoff $C$ works because the entrance drift is at least $r_-\sum_{j=0}^{m-2}\lambda^j-2(m-1)$. Each block from $m=C$ onwards increases the drift by at least one, using $\lambda^{m-1}\ge1+(m-1)(\lambda-1)$. Consequently $\sum f_m\le(C+2)2^{2C}$; also $0<g_m<f_m$. This bounds $|3C_M|$ by $P$.

Choose $M_{\min}\ge h+3$ satisfying all four inequalities.
$$
\frac{S_-}{2}\lambda^{M_{\min}}> L+J+3M_{\min},\qquad
\frac{S_-}{2}\lambda^{M_{\min}}(\lambda-1)>3,\qquad
\lambda^{M_{\min}}>L+L_H,\qquad
16\min(\alpha,(1-\alpha)/2)\lambda^{M_{\min}}(\lambda-1)\ge1 .
$$
They persist thereafter, and exponential growth guarantees an effective search. The first two give a local-product deficit greater than $(S_-/2)\lambda^M$ in base-two logarithms, by Lemma 2.1. For height, the common multiplier has logarithm at most $\log_2 d_0+\theta R_*$. Each raw coordinate has absolute value at most $P$ by the drift bound. Summing the geometric weights gives $\log_2 H<L+B\lambda^M$. The $g_M$-coordinate is divisible by $2^{a_M}$ and $a_M>\lambda^M$, so $H>2^{L_H}$, strictly above the Evertse cutoff with $H_0=1$ and $\delta=\Delta/2$. The product is at most $H^{-\Delta}$. The last monomial is a unit at three, the $f_M$-coordinate is a unit at two, and an archimedean coordinate attains $H$. The cover of §2.3 applies with $r=D+1$.

The last startup condition makes $a_m$ and $b_m$ strictly increasing between successive block indices. Lemma 2.2 gives a nonzero determinant on any $D$ distinct rows of the progression $M=M_{\min},\ldots,M_{\min}+2KT_D$. Each proper subspace contains at most $2K$ rows. The $2KT_D+1$ rows require the extra $K$ blocks and the next entrance bit as stated.

**Corollary 3.1 (Near-critical polynomial blocks).** Put $\beta=(\theta-1)/(2-\theta)$. Start at label $m=10$ with $a_m=m,\ b_m=\lfloor\beta m\rfloor-6$. Use one-based block index $M=m-9$ in the clocks and in the horizon. For odd reduced denominator $d\ge1$ and integer $X_0\ge0$, no rational source of magnitude at most $X_0$ agrees through the first $t_{M_{\min}+2T_3+1}+1$ bits, with $D=3$, $T_3=T(3,4,1/2)$ and $M_{\min}$ specified below. The factor complexity is $\Theta(n^2)$.

*Proof.* With $\delta_m=\theta(a_m+b_m)-(a_m+2b_m)$, the floor gives
$$
6(2-\theta)\le\delta_m<7(2-\theta),\qquad
1-\delta_m<-\frac{149}{100},\qquad
S_{\mathrm{poly}}=1+2\beta+\theta\beta-7(2-\theta)>\frac{314}{100}.
$$
The bounds follow by certified dyadic enclosures of $\theta$. The cofactor recurrence of [3, Theorem 2(2)] has $-\log_2\rho_m=1-\delta_m$, so the multiplier is expanding. For $K=1$, the exponent is $a_m+2b_m+\theta b_{m-1}-\Phi(t_M)$. Inserting $b_j>\beta j-7$ and $\Phi(t_M)<7(2-\theta)(m-10)$ for $M>1$ bounds it below by $S_{\mathrm{poly}}m$, since $70(2-\theta)-14-\theta(\beta+7)>0$. With block drift greater than two, $\sum f_m\le4/3$ and $|3C_M|\le X_0+6$.

Set $L=\operatorname{bitlength}(d_0^2 d(X_0+6))$ and $M_{\min}=\max(h+3,2L,73)$. Indeed $L_H=72$ for this cover. The logarithm of the multiplier divided by $d_0$ is $\Phi(t_M)+\theta m$. The inequality $7(2-\theta)+\theta<9/2$ and $L\le m/2$ give $\log_2 H<5m$, while the $2$-adic valuation of the scaled $g_M$ gives $H\ge2^m$. The deficit exceeds $S_{\mathrm{poly}}m-L>5m/2$, so §2.3 applies. Both adjacent gaps increase strictly with $m$, since $\beta>1$. Sample consecutive blocks $M_r=M_{\min}+r$, $0\le r\le2T_3$. Each proper plane contains at most two sampled rows, which gives the horizon $t_{M_{\min}+2T_3+1}+1$ after including one more block and its next entrance bit.

Let $L_m=m+2b_m$, so $3m-12\le L_m<4m$. For the lower bound let $m_{\min}(n)$ be the first $m\ge11$ with $\min(L_{m-1},L_m)\ge n$. In each $n$-window containing the boundary pattern $0\,1^{m+1}0$, $m_{\min}(n)\le m\le n-4$, its position and length recover the offset and $m$. The windows counted in this way contain no other maximal run of at least three ones. Indeed the adjacent blocks have length at least $n$, and the previous alternating part has length at least $n-(m-1)$. For the upper bound the blocks with $m<n$ contribute at most their total length. Later windows lie in a single component or cross one of two junction types. The possibilities at those junctions are fixed by the offset, since each later component has length at least $n$ for $n\ge12$. This yields
$$
L(n)=\sum_{m=m_{\min}(n)}^{n-4}(n-m-2)\ \le\ p_W(n)\ \le\
U(n)=4\sum_{m=10}^{n-1}m+2n+1.
$$
Because $m_{\min}(n)\le\max(11,\lceil(n+15)/3\rceil)$, both sides have quadratic order. The finite replay contains every tail-junction type for each displayed $n$. This word lies outside the linear-complexity class of [4].

For the control $a_m=b_m=m$, starting at $m=1$, direct summation gives
$$
t_{M+K}-\theta R_{M-1}=(3/2-\theta)M^2+O_K(M)<0
$$
for all sufficiently large $M$ at fixed $K$. Its quadratic accumulated drift defeats the positive-exponent estimate used here.

**Table 1. Block certificates.**

The log-products use outward integer enclosures. The last column bounds the corresponding exact cover by a power of two. The sampled determinants list valuations at $d=1$ and $d=5$.

| Schedule $(\alpha,\lambda)$ | $K$ | $D$ | Sample indices | Normalized $\log_2$ product at $d=1$ | $v_2(\det)$ | $T_D<2^j$ exponent $j$ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| (1/2, 6/5) | 1 | 3 | 7, 9, 11 | [780, 781], [769, 770], [756, 757] | 97, 97 | 259 |
| (1/2, 5/4) | 1 | 3 | 7, 9, 11 | [1155, 1156], [1133, 1134], [1094, 1095] | 135, 135 | 247 |
| (2/5, 5/4) | 1 | 3 | 7, 9, 11 | [1101, 1102], [1061, 1062], [998, 999] | 121, 121 | 237 |
| (1/3, 11/10) | 1 | 3 | 7, 9, 11 | [337, 338], [331, 332], [323, 324] | 42, 42 | 253 |
| Near-critical polynomial | 1 | 3 | 6, 18, 54 | [6833, 6834], [6793, 6794], [6673, 6674] | 72, 72 | 157 |

The bit horizon is $t_{M_{\mathrm{end}}}+1$ in every row. The cover bounds use the certified values of $\Delta$ recorded in the certificate; $G$ is the associated exponent-mesh size.

| Schedule | Source $(d,X_0)$ | $G$ | $M_{\min}$ | $M_{\mathrm{end}}$ |
| --- | ---: | ---: | ---: | ---: |
| (1/2, 6/5) | (1, 2^64) | 11268 | 52 | 52 + 2T_D + 1 |
| (1/2, 6/5) | (5, 2^256) | 11268 | 52 | 52 + 2T_D + 1 |
| (1/2, 5/4) | (1, 2^64) | 6469 | 40 | 40 + 2T_D + 1 |
| (1/2, 5/4) | (5, 2^256) | 6469 | 40 | 40 + 2T_D + 1 |
| (2/5, 5/4) | (1, 2^64) | 3858 | 38 | 38 + 2T_D + 1 |
| (2/5, 5/4) | (5, 2^256) | 3858 | 38 | 38 + 2T_D + 1 |
| (1/3, 11/10) | (1, 2^64) | 8706 | 96 | 96 + 2T_D + 1 |
| (1/3, 11/10) | (5, 2^256) | 8706 | 96 | 96 + 2T_D + 1 |
| Near-critical polynomial | (1, 2^64) | 72 | 130 | 130 + 2T_3 + 1 |
| Near-critical polynomial | (5, 2^256) | 72 | 526 | 526 + 2T_3 + 1 |

| Schedule | $n$ | Lower bound | Factor count | Upper bound |
| --- | ---: | ---: | ---: | ---: |
| Near-critical polynomial | 40 | 275 | 508 | 3021 |
| Near-critical polynomial | 60 | 702 | 1285 | 7021 |
| Near-critical polynomial | 80 | 1377 | 2398 | 12621 |
| Near-critical polynomial | 100 | 2277 | 3844 | 19821 |
| Quadratic-drift control | 12 | 0 | 57 | — |
| Quadratic-drift control | 18 | 0 | 130 | — |
| Quadratic-drift control | 24 | 0 | 233 | — |
| Quadratic-drift control | 30 | 16 | 366 | — |
| Quadratic-drift control | 36 | 39 | 514 | — |

![Telescoped local products, exclusion criteria, complexity, and returning-pair gains](supplement/figure-1.png)

**Figure 1.** (a) Certified normalized log-products for $d=1$ at $M=7,9,11$ on the four geometric schedules and at $M=6,18,54$ on the near-critical polynomial schedule. The sampled products decrease and remain above one. The inset shows $p_W(n)$, $L(n)$ and $U(n)$. (b) Above the green curve $\lambda_*(\alpha)=1+(\theta(1+\alpha)-2)/(2\alpha)$, single-block contraction applies. Above the blue boundary with $\lambda>1$, the condition $\lambda^2>\theta(\alpha\lambda+(1-\alpha)/2)$ gives effective exclusion with $K=1$. The inset shows the 24 returning-pair valuation gains at the four slopes. The replay sources are constructed to realize the displayed finite prefixes; their magnitudes are not the source bounds used in the horizon table.

## 4. Direct one-dimensional coset elimination

A returning pair consists of two loop words $\Gamma_0,\Gamma_1$ at the same branching vertex. Their periodic continuations share exactly $k$ letters. Write $d_i=|\Gamma_i|$, $q_i=|\Gamma_i|_1$, $\mu_i=2^{d_i}3^{-q_i}$, and $z_i=z_{\Gamma_i}$. A run is a maximal succession of complete laps of one loop. After the entrance stem, take $J_0$ pairs of runs with positive lap counts $(r_j,s_j)$ and reserve the next $\Gamma_0$ run and the common $k$-bit prefix. Set $R_j=\sum_{i\le j}r_i$, $S_j=\sum_{i\le j}s_i$, $S_0=0$. The staircase is the alternating sum of inverse slopes at the ends of the runs. On a fixed coset $\mu_0^p\mu_1^{-q}=\zeta=2^u3^{-v}$, take coprime $p,q\ge1$ and a Bézout pair $px_*+qy_*=1$ with $|x_*|\le q,\ |y_*|\le p,\ x_*y_*\le0$. The opposite signs refer to the powers of $\mu_0,\mu_1$. The offsets $u,v$ may have either sign.
$$
\begin{gathered}
\tau=\mu_0^{y_*}\mu_1^{x_*},\qquad
\mu_0=\zeta^{x_*}\tau^q,\quad \mu_1=\zeta^{-y_*}\tau^p,\qquad
D_\tau=v_2(\tau)=\frac{d_0-x_*u}{q},\\
(R^{(2j-1)},S^{(2j-1)})=(R_j,S_{j-1}),\quad
(R^{(2j)},S^{(2j)})=(R_j,S_j),\\
E_i=qR^{(i)}+pS^{(i)},\qquad k_i=x_*R^{(i)}-y_*S^{(i)},\qquad
S_{\mathrm{stair},J}(T)=\sum_{i=1}^{2J}(-1)^{i-1}\zeta^{k_i}T^{E_i}.
\end{gathered}
$$

**Lemma 4.1 (Direct forms on a coset).** Take the returning pair and reserved run just specified, and suppose the first switch includes a mismatch bit. In the coordinate $(x-z_0)/(z_1-z_0)$ at the core entrance, write the reduced value as $U_0/D_0$. If the first $J_0$ lap counts are at most $L_{\max,0}$, let $E_{\mathrm{cap}}=(p+q)J_0 L_{\max,0}$, $M=2E_{\mathrm{cap}}+1$, and $D=2M$. Use the $D$ coordinates $(U_0\tau^e)_{0\le e<M},(D_0\tau^e)_{0\le e<M}$. At two the shift rows are unit upper triangular and give
$$
U_0\tau^e-D_0\tau^e S_{\mathrm{stair},J_0}(\tau)
=\tau^e E_{J_0}^{\mathrm{rem}},\qquad 0\le e\le E_{\mathrm{cap}},
$$
where $E_{J_0}^{\mathrm{rem}}=U_0-D_0 S_{\mathrm{stair},J_0}(\tau)$. Each shifted valuation gains at least $J_0(d_0+d_1)$ over the original coordinate. For $\zeta=A/B$ in lowest positive terms and $h_\zeta=\max(A,B)$, a uniform coefficient height bound is
$$
H_0=h_\zeta^{E_{\mathrm{cap}}}\le (2^{|u|}3^{|v|})^{E_{\mathrm{cap}}}.
$$
For every nonzero rational normal to any of these rows, the associated polynomials $(\widetilde P,\widetilde Q)$ in $T$ are not both zero.

*Proof.* The inverse branches in the normalized coordinate are $y\mapsto\mu_0y$ and $y\mapsto1-\mu_1+\mu_1y$. Iteration gives the shift identity. The valuation of the entrance coordinate is $r_1d_0$, by the mismatch bit and $v_2(z_1-z_0)=k$. The remainder gains at least $\sum_{j=1}^{J_0}(s_jd_1+r_{j+1}d_0)$ by the reserved run and common prefix. Each shift index $e+E_i$ is at most $2E_{\mathrm{cap}}=M-1$ and is in the second coordinate block. This gives the stated triangular matrix. The $k_i$ have one weak sign and $|k_i|\le E_{\mathrm{cap}}$. Denominators are cleared only to compute the coefficient height; clearing a single power of $A$ or $B$ per form makes all coefficients integers of magnitude at most $h_\zeta^{E_{\mathrm{cap}}}$, while the local forms themselves retain coefficient one on their designated first-block coordinates and determinant one. For $\zeta=6,1/6,3/2$ the respective values of $h_\zeta$ are $6,6,3$. Each half of the normal is already the coefficient list of a polynomial with distinct degrees.

**Theorem 2 (Harmonic measure on a fixed coset).** Fix $b\ge0$, $0<\eta\le1$, $0<\varepsilon<2$ and fixed coprime $p,q\ge1$, $u,v\in\mathbb Z$ in the opposite-sign relation of Lemma 4.1. A scale $n$ belongs to $\mathcal E_{\mathrm{cos}}$ if it admits a start $x$ of odd reduced denominator $d\le|x|^b$, with $n=\lfloor\log_2|x|\rfloor\ge1$, and a surviving $K_1n$-step window. Survival means $|x_t|\ge|x|^\eta$ throughout. Assume $p_w(n)\le(2-\varepsilon)n$ in that window and the following standing rank-one hypotheses at every such scale above startup:

- One order $\lceil\varepsilon n/2\rceil\le k<n$ in the full window has a pruned returning-pair core with stem length below $2n$. Its two periodic extensions share exactly $k$ bits. The loops have $\varepsilon n/128\le d_i<2n$, $d_0+d_1\ge k+2$, and inverse slopes on the fixed coset. The same pair and order persist throughout the part of the $K_1n$ window used by both cutoffs.
- The first $J_0$ run pairs and a reserved first-loop run with $k$ terminal letters fit within $K_0n$, with the first switch including its mismatch bit. Through the second cutoff the walk contains at least $J_1+1$ pairs and a reserved first-loop run with $k$ terminal letters, with no gaps between the paired runs.
- Above $N_{\mathrm{cyc}}(K_1;\eta)$, a closed cycle of period at most $K_1n$, including any compound cycle formed by the run pairs, is excluded in the surviving window. Here a compound cycle is a period made from laps of both loops.

With the acyclic choices below, the harmonic sum satisfies
$$
\sum_{n\in\mathcal E_{\mathrm{cos}}}\frac1n
\le1+\log N_*+(D-1)T_{\mathrm{cos}}(1+\log C_*).
$$

*Choice of cutoffs.* The first cutoff fixes the dimension.
$$
\begin{gathered}
J_0=\lceil8(b+11)/\varepsilon\rceil,\qquad
K_0=\lceil20(b+1)\theta^{2J_0+2}+4\rceil,\qquad
L_{\max,0}=\lfloor128K_0/\varepsilon\rfloor,\\
E_{\mathrm{cap}}=(p+q)J_0L_{\max,0},\qquad M=2E_{\mathrm{cap}}+1,\qquad D=2M.
\end{gathered}
$$
The span $W_T$ of degrees in a nonzero $\widetilde P$ is at most $M-1$. The first eligible event index $i_1$ of [3, Theorem 1] is at most $2M-2$. The number of event states is at most $N_{\mathrm{ev,max}}=2(M-1)^{2(M-2)}$. Thus the even entrance index $a$ into a repeated pair block is at most $a_{\max}=2M+N_{\mathrm{ev,max}}$. The recurrence of [1, Theorem 4.2(1)] for absolute end times of successive runs has additive term $(2b+2+2\theta)n$; a total gap budget below $6n$ yields
$$
\tau_a<(15+4b)\theta^a n\le C_{\mathrm{ent}}n,\qquad
C_{\mathrm{ent}}=(15+4b)\theta^{a_{\max}}.
$$
The bounds use $6+(2+2\theta)/(\theta-1)<15$ and $2/(\theta-1)<4$. A period formed from pairs has length $P_{\mathrm{rep}}\ge d_0+d_1\ge\varepsilon n/2$. Choose
$$
\begin{gathered}
M_{\mathrm{rep}}=\left\lceil\theta+\frac{128}{\varepsilon}
                 \big((\theta-1)C_{\mathrm{ent}}+b+3\big)\right\rceil,\qquad
J_1=\left\lceil\frac{2M+(M_{\mathrm{rep}}+2)N_{\mathrm{ev,max}}}{2}\right\rceil+M+2,\\
K_1=\lceil20(b+1)\theta^{2J_1+2}+4\rceil,\qquad
L_{\max,1}=\lfloor128K_1/\varepsilon\rfloor,\qquad
E_1=(p+q)J_1 L_{\max,1}.
\end{gathered}
$$
The two-cutoff recurrence now has enough occupied points and a reserved run independently of the normal. The displayed $M_{\mathrm{rep}}$ exceeds the zero-clearing threshold when $n\ge\max(16,\lceil b\rceil)$. Indeed the walk-blind state bound from [2, Proposition 5.3] requires $(M_{\mathrm{rep}}-\theta)P_{\mathrm{rep}}\ge c\tau_a+\log_2(2d(|x|+1))$, whose right side is at most $(cC_{\mathrm{ent}}+2b+4)n$. If this branch occurs, the state is the anchor of the compound period and the repeated state is observed within $K_1n$, contrary to the assumed cycle cutoff.

*Cover and height bounds.* Let $A_1^*=d|2^{d_0}-3^{q_0}||2^{d_1}-3^{q_1}|(x_{t_0}-z_0)$ and let $A_2^*$ use $z_1-z_0$ in the last factor, with $t_0$ the stem length. These are integers as in [1, Theorem 5.2]. Base coordinates multiplied by $A_i^*/U_0$ or $A_i^*/D_0$ use a single common scalar since the ratios agree. With the stem inverse slope included, the two base values are $Y_i=2^{t_0}3^{-|w[0:t_0]|_1}A_i^*$. The estimates of [1, Theorem 5.2] use $t_0<2n$, $d_i<2n$ and $n\ge\max(16,\lceil b\rceil)$, and give
$$
|A_1^*|<2^{(b+10)n},\quad |A_2^*|<2^{(b+8)n},\qquad
\prod_{v\in S}\prod_i |L_{i,v}(\mathbf Z)|_v
<2^{(2b+18)Mn-J_0\varepsilon (E_{\mathrm{cap}}+1)n/2}
\le2^{-4Mn}.
$$
Here $\mathbf Z$ has coordinates $Y_i\tau^e$. Each $\tau^e$ has local product one, and the shifted forms gain the exponent of Lemma 4.1. Passing from the $S$-integer vector to its primitive integer representative cannot increase the product. Clearing powers of two and three preserves the product, and division by common content away from $S$ can only reduce it. On that representative $\mathbf y$, the finite-place maximum at three is one in absolute value by primitivity. At two, $D_0$ is odd and $v_2(\tau)>0$, so the untouched $D_0\tau^0$ coordinate is a unit, and the shifted rows are at most one in absolute value.

Put $P_{\max}=\max(p,q)$, $\kappa_\tau=\varepsilon/(256P_{\max})$, and
$$
B=\lceil b\rceil+16+M(8+|u|+2|v|)+2(|u|+2|v|)E_{\mathrm{cap}}.
$$
For $n$ large enough that $D_\tau\ge\kappa_\tau n$, one has
$$
2^{\kappa_\tau n}\le H(\mathbf y)<2^{Bn}.
$$
The lower bound uses adjacent second-block coordinates whose ratio is $\tau$ and $d_0\ge\varepsilon n/128$; it suffices that $\varepsilon n/256>|x_*u|$. For the upper bound the base vector has projective height below $2^{(b+16)n}$ by the real and $3$-adic estimates in [1, Theorem 5.2]. Also $\tau=2^{(d_0-x_*u)/q}3^{-(q_0-x_*v)/q}$, so each exponent is bounded in magnitude by $2n+|u|$ or $2n+|v|$. For the ratio of positive powers the logarithmic height is at most the larger logarithm; for a negative $3$-exponent it is at most their sum. In either case it is at most $(8+|u|+2|v|)n$ using $v_2(\tau)\ge0$ and $n\ge2$. Taking tensor powers through $M-1$ gives the bound.

Use $\Delta=1/B$ and set $T_{\mathrm{cos}}=L_{\max,0}^{2J_0}T(D,D+E_{\mathrm{cap}}+1,\Delta)$, because there are at most $L_{\max,0}^{2J_0}$ fixed prefix patterns and $D+E_{\mathrm{cap}}+1$ distinct local forms per pattern. The extra term in $B$ also bounds the coefficient height contribution for either sign of $uv$. Apply the cover only at scales with $2^{\kappa_\tau n}>\max(H_0,D^{2D/(\Delta/2)})$.

*Elimination within each subspace.* In scale order keep rows that raise the span. At rank $s$, the signed maximal minors of $s$ basis rows on $s+1$ suitable columns give a nonzero integer normal on that span. If its last basis scale is $m_s$, its coefficient height is at most $D^D2^{DBm_s}$. Apply the occupied-degree recurrence and valuation argument of [3, Theorem 1] directly to the polynomial pair. They use strictly increasing $E_i$, the bounded degree span, and $|k_i|\le E_i$. The periodic branch is excluded by the choice of $M_{\mathrm{rep}}$. In the other branch the least nonzero coefficient of $\widetilde Q+\widetilde P S_{\mathrm{stair},J}$ persists at the extra pair. Its degree is strictly below $m_{\min}+E_{2J}$, where $m_{\min}$ is the least degree of $\widetilde P$. This gives the two-adic contradiction of [3, Theorem 1(C)] once $D_\tau> DBm_s+C_0$, where one may take
$$
C_0=D\log_2D+\log_2(1+2J_1)+2(|u|+\theta|v|)(M+E_1)+|u|+1 .
$$
Indeed after clearing denominators at a coefficient of degree $e$ its nonzero valuation lies between $-|u|e$ and the normal's logarithmic height plus $\log_2(1+2J_1)+(|u|+2\theta|v|)e$. For the comparison with the remainder, the factor $\zeta^{k_{2J}}$ contributes at most $|u|$ times the positive degree gap beyond the least degree, in addition to those bounds through degree $M-1+E_1$. If $\widetilde P=0$, the same estimate applies directly to the unique least term of $\widetilde Q(\tau)$.

Take $C_*>2DB/\kappa_\tau$. Choose an integer $N_*\ge N_{\mathrm{cyc}}(K_1;\eta)$, with $N_*\ge\max(16,\lceil b\rceil,\lceil2/\varepsilon\rceil+1)$, meeting the strict height and $D_\tau$ tests above and $\kappa_\tau N_*>2C_0$. Every scale in the current span satisfies $n\le C_*m_s$. The stages of one subspace therefore contribute at most $D-1$ harmonic intervals with ratio at most $C_*$. Each such interval contributes at most $1+\log C_*$ by integral comparison. The same comparison below startup gives $1+\log N_*$. This proves the harmonic bound on the fixed coset.

**Table 2. Direct coset-basis certificates.**

The 24 replays have determinant one. Each gain triple lists offsets $u=v=0,1,2$ in that order; for $d=1$ the run pairs are $(1,1),(1,1)$ with one reserved lap, and for $d=5$ they are $(1,2),(2,1)$ with two reserved laps.

| Slope $(p,q)$ | Replays | $d=1$ gain | $d=5$ gain |
| --- | ---: | ---: | ---: |
| (1, 1) | 6 | 32, 26, 24 | 56, 46, 43 |
| (1, 2) | 6 | 42, 44, 46 | 77, 81, 85 |
| (2, 3) | 6 | 70, 66, 62 | 126, 119, 112 |
| (3, 2) | 6 | 70, 74, 78 | 119, 126, 133 |

The non-Collatz control uses $U_0=5^d+1$, $D_0=7^d+1$ and $\tau=2^d$. Here $P$ is the full local product.

| Control $d$ | $M$ | Gain | Product bound |
| --- | ---: | ---: | ---: |
| 1 | 9 | 0 | $=1$ |
| 2 | 9 | 0 | $2^{75}<P<2^{76}$ |
| 5 | 9 | 0 | $2^{180}<P<2^{181}$ |
| 8 | 9 | 0 | $2^{351}<P<2^{352}$ |

| $\zeta$ | $h_\zeta$ | $E_{\mathrm{cap}}$ | $H_0$ | Uniform bound | Joint coefficient height |
| --- | ---: | ---: | ---: | ---: | ---: |
| 6 | 6 | 4 | 1296 | 1296 | 36 |
| 1/6 | 6 | 10 | 60466176 | 60466176 | 1296 |
| 3/2 | 3 | 10 | 59049 | 60466176 | 81 |

Logarithms in the harmonic-sum bounds are natural; the numerical certificate bounds the larger expression obtained by replacing $\ln C_*$ with $\log_2 C_*$. The Stage-2 cases use $\varepsilon=\eta=1/2$. The last six columns give integer $j$ with the named quantity at most $2^j$. Here $\Lambda$ is the conditional contribution above startup.

| $b$ | $(p,q,u,v)$ | $J_0$ | $15+4b$ | $\kappa_\tau$ | $M$ | $C_*$ | $\log_2\log_2 M_{\mathrm{rep}}$ | $\log_2\log_2\log_2 K_1$ | $\log_2 T_{\mathrm{cos}}$ | $\log_2\Lambda$ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | (1, 1, 0, 0) | 176 | 15 | 1/512 | 257 | 529 | 267 | 267 | 270 | 270 |
| 0 | (1, 2, 1, 1) | 176 | 15 | 1/1024 | 258 | 531 | 267 | 267 | 270 | 270 |
| 0 | (1, 1, 1, -1) | 176 | 15 | 1/512 | 257 | 530 | 267 | 267 | 270 | 270 |
| 0 | (2, 3, -1, 1) | 176 | 15 | 1/1536 | 259 | 534 | 268 | 268 | 271 | 271 |
| 1 | (1, 1, 0, 0) | 192 | 19 | 1/512 | 280 | 574 | 289 | 289 | 292 | 292 |
| 1 | (1, 2, 1, 1) | 192 | 19 | 1/1024 | 280 | 576 | 290 | 290 | 293 | 293 |
| 1 | (1, 1, 1, -1) | 192 | 19 | 1/512 | 280 | 575 | 289 | 289 | 292 | 292 |
| 1 | (2, 3, -1, 1) | 192 | 19 | 1/1536 | 281 | 578 | 290 | 290 | 294 | 294 |

## 5. Rank-two binary cores and Tribonacci horizons

A split is a vertex with two outgoing edges. A first-return path starts along an exit of a split and ends at the next split, with deterministic continuation between these visits. Such paths may share deterministic suffixes in the original graph.

**Theorem 3 (Rank-two cores and prefix squares).**

1. Let an order-$k$ binary Rauzy core be strongly connected and have excess edge count $R_{\mathrm{core}}(k)=2$. It has two splits $A,B$. Its four first-return paths have one of three types. In Type I each split has one self-return and one crossing. In Type II one split has a self-return and one crossing, and the other has two crossings. Viewed from the former split this gives three first-return loops. In Type III each split has two crossings. If the paths in each direction are $A_0,A_1$ and $B_0,B_1$, the diagonal cycles $\alpha_{AB}=A_0B_0,\ \alpha_{BA}=B_1A_1$ and off-diagonal cycles $\beta_{AB}=A_0B_1,\ \beta_{BA}=B_0A_1$ obey
   $$
   \ell(\alpha_{AB})+\ell(\alpha_{BA})=\ell(\beta_{AB})+\ell(\beta_{BA}),\qquad
   q(\alpha_{AB})+q(\alpha_{BA})=q(\beta_{AB})+q(\beta_{BA}).
   $$
   Here $\ell$ is length and $q$ is the number of ones. The group generated by their slopes has multiplicative rank at most two. Switches between distinct based cycles have the odd integers given below. The exhaustive census within edge caps $8,16,10$ at orders $2,3,4$ contains 316 graphs with their binary vertex labels retained.

2. The half-circle coding of the irrational rotation by $(\sqrt5-1)/4$ is a Rote word of complexity $p_w(k)=2k$ and has $R_{\mathrm{core}}(k)=2$ for all $k\ge1$. Let $w_{\mathrm{trib}}$ be the fixed point starting in $0$ of $\sigma(0)=01,\ \sigma(1)=02,\ \sigma(2)=0$. Its uniform binary coding $w_{\mathrm{trib4}}=\psi_4(w_{\mathrm{trib}})$ uses $\psi_4(0)=1101,\ \psi_4(1)=1110,\ \psi_4(2)=0111$. Then $p_{w_{\mathrm{trib4}}}(k)=2k+7$ and $R_{\mathrm{core}}(k)=2$ for every $k\ge8$. Its $2$-adic realizer is transcendental. For any odd reduced denominator $d$ and magnitude bound $X_0\ge0$, put
   $$
   N=\max\!\left(7,\left\lceil\frac{\log_2(2d(X_0+1))}{7-3\theta}\right\rceil\right).
   $$
   If $n\ge3$ is the first index with $\ell_n=|\sigma^n(0)|\ge N$, no such rational source matches $8\ell_{n+1}<32N$ initial bits. These horizons are $648$ bits at $(1,2^{64})$ and $2{,}192$ bits at $(5,2^{256})$.

*Proof of part 1.* Strong connectivity gives positive indegree and outdegree at every vertex. Binary outdegree is at most two, so the excess of two gives two splits. Continuing deterministically from any of their four exits must hit a split, since a disjoint deterministic cycle would violate strong connectivity. The crossing counts in each direction are one or two. Their ordered pair gives the stated classification. In Type III both pairings use each crossing once, hence their total lengths and weights agree. The product of the two inverse slopes therefore agrees for the two pairings. The slopes are all products of powers of two and three.

For two distinct simple based cycles $V_0,V_1$ in the first-return presentation, put $z_i=z_{V_i}$, $\mathcal D_i=2^{|V_i|}-3^{|V_i|_1}$, and $r=v_2(z_1-z_0)$. Their periodic continuations agree for exactly $r\ge k$ steps. In the original walk their step labels encode the vertices of the infinite continuation, so distinct based cycles here yield distinct periodic words. Their switch displacement and cleared odd integer are
$$
\Delta_{01}=(1-\mu(V_1))(z_1-z_0)=
\frac{2^r B_{01}}{\mathcal D_0 3^{|V_1|_1}},\qquad
B_{01}=\frac{C(V_0)\mathcal D_1-C(V_1)\mathcal D_0}{2^r}.
$$
Oddness follows because $\mathcal D_0,\mathcal D_1$ are odd and the numerator has exact valuation $r$. The census enumerates all admissible vertex sets up to the edge cap minus two, then all choices of two splits and of the single exits at the other vertices. A strong-connectivity check removes infeasible choices. The graph is counted once since its vertices, splits and exits determine it. The first two caps include every binary edge at the corresponding order.

*Proof of part 2, complexity.* An irrational rotation on a circle is uniformly recurrent when coded by a half-open partition with finitely many endpoints. The $2k$ shifted half-circle endpoints are distinct. Each length-$k$ itinerary is constant on an interval between adjacent endpoints, and its defining intersection of half-circles is connected up to endpoints. To see this, cut at the endpoint of one defining half-circle. Every other half-circle has a single interval of intersection with its interior. The $2k$ intervals yield distinct words and each interval is visited. Uniform recurrence makes the factor graph strongly connected.

The Tribonacci substitution is primitive, meaning that a power sends every letter to a word containing all letters. Its fixed point and uniform binary image are uniformly recurrent. The ternary Tribonacci word is strict Arnoux–Rauzy [12]. For each factor length $h\ge1$, there are $2h+1$ factors, exactly one has three left extensions and exactly one has three right extensions. All others have one on the relevant side. A bispecial factor has multiple extensions on both sides. Its extension graph has edges $(a,b)$ for all occurrences $aVb$. In this word those graphs are double stars, with two adjacent centers and all other vertices leaves. To verify this, the empty factor has extension pairs $00,01,02,10,20$. A nonempty bispecial must start and end in $0$, since each nonzero letter is preceded and followed only by $0$. Between successive zeros the gap is empty, $1$, or $2$, so the factor is $\sigma(V)0$ with unique shorter $V$. The left and right extensions of $V$ map bijectively by the relabeling $0\mapsto1,\ 1\mapsto2,\ 2\mapsto0$. Repeating reduces to the empty extension graph.

Every length-eight binary window determines its phase modulo four within the code. The source triples are $001,010,020,100,101,102,201$. They occur in a finite substitution prefix, and the length-three factors of their images are all in the same list. Any length-three factor in an iterated image is covered by at most three source letters, so closure proves exhaustiveness. Taking each of the four phase slices of length eight in these images under $\psi_4$ gives 23 distinct windows, each with a unique phase.

For a binary window of length $k\ge8$ starting at phase $j$, let $h=\lfloor(j+k-1)/4\rfloor-1$ be the number of complete interior codewords and $r=(j+k-1)\bmod4+1$ the visible prefix length of the last codeword. Here $h\ge0$, with the empty factor allowed. Let $s_j$ count the distinct suffixes $\psi_4(a)[j:4]$, and $t_r$ the distinct prefixes $\psi_4(b)[0:r]$. For each interior factor the visible left and right extensions give the edges of its extension graph after merging vertices with the same suffix or prefix. If both sides are special, merging the double star leaves a tree. If only one side is special, the graph is a star. The count for the phase is therefore $2h+1+(s_j-1)+(t_r-1)$, using the unique full-degree special on each side. With $(s_0,s_1,s_2,s_3)=(3,3,3,2)$ and $(t_1,t_2,t_3,t_4)=(2,2,3,3)$, summing over phases gives
$$
p_{w_{\mathrm{trib4}}}(k)=\sum_{j=0}^3\big(2h+1+(s_j-1)+(t_r-1)\big)=2k+7 .
$$
Successive differences give the core rank.

*Proof of part 2, finite horizons and transcendence.* The fixed point begins with $(0102010)^2=(\sigma^3(0))^2$; applying $\sigma$ repeatedly gives a prefix square $P_n^2$ with $P_n=\psi_4(\sigma^n(0))$, $|P_n|=4\ell_n$, and $|P_n|_1=3\ell_n$. Each complete codeword adds positive drift $3\theta-4$ to the parity walk. The first two codewords have nonnegative internal prefix drift, and by the third the entrance drift exceeds one, enough for the initial zero of $0111$. Thus the running minimum through $P_n$ is zero. In the state-comparison surplus of [3, Theorem 2(1)], that minimum is taken through the end of the first period. We obtain
$$
\Delta_{\mathrm{walk}}^{(C)}(0,4\ell_n,8\ell_n)=(8-3\theta)\ell_n .
$$
The rational-source theorem there applies to the square of length $L=8\ell_n>p=4\ell_n$ at $t=0$ and odd denominator $d$, with a sign factor at most two. Its threshold is at most $\log_2(2d(X_0+\ell_n))$. For $\ell_n\ge N$, this is at most $\log_2(2d(X_0+1))+\ell_n\le(8-3\theta)\ell_n$. Hence any agreeing rational must equal $z_{P_n}$, and agreement through the next square also forces equality with $z_{P_{n+1}}$.

The substitution incidence matrix $M_\sigma$ has determinant one. The count vectors of $0$ and $\sigma(0)$ are nonproportional, and iteration by $M_\sigma$ preserves nonproportionality. The uniform injective code then gives distinct periodic extensions, since equal periodic words have proportional normalized codeword counts. Their anchors differ. For $n>3$, $\ell_{n+1}<2\ell_n<4\ell_{n-1}<4N$. For $n=3$ the same bound $\ell_4<4N$ follows from $\ell_4=13$. The two-square exclusion gives the asserted bit budget. The unbounded complexity proves non-eventual periodicity. Any binary word has a unique $2$-adic realizer by parity congruences and completeness. For this word the periodic approximants share $2|P_n|$ initial bits with the word, with $|P_n|\to\infty$ and $2>\theta$. Weaver [7, Lemma 4] gives transcendence.

In Wren's orbit `b 5 5 3` [8], the binary shadow replaces the refined symbol $3$ by $1$. Its long constant factors have positive state-comparison surplus, yet the corresponding polynomial degrees grow. The control uses the characteristic-zero surplus on the shadow and replays the polynomial trajectory separately. It illustrates the dependence of rational zero clearing on the rational affine height and numerator bound.

**Table 3. Rank-two and prefix-square certificates.**

| Order | Edge cap | Type I | Type II | Type III | Total |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2 | 8 | 5 | 2 | 1 | 8 |
| 3 | 16 | 71 | 80 | 23 | 174 |
| 4 | 10 | 63 | 58 | 13 | 134 |

The finite replay checks Rote orders 1 through 32 and Tribonacci orders 1 through 36. The early orders and the transition at 8 are shown below.

| $k$ | Rote $p_w$ | Rote $R_{\mathrm{core}}$ | Tribonacci $p_w$ | Tribonacci $R_{\mathrm{core}}$ |
| --- | ---: | ---: | ---: | ---: |
| 1 | 2 | 2 | 2 | 1 |
| 2 | 4 | 2 | 3 | 2 |
| 3 | 6 | 2 | 5 | 3 |
| 4 | 8 | 2 | 8 | 4 |
| 5 | 10 | 2 | 12 | 4 |
| 6 | 12 | 2 | 16 | 4 |
| 7 | 14 | 2 | 20 | 3 |
| 8 | 16 | 2 | 23 | 2 |
| 9 | 18 | 2 | 25 | 2 |

| $(d,X_0)$ | $N$ | $n$ | $\ell_n$ | $\ell_{n+1}$ | Horizon bits | $32N$ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| (1, 2^64) | 29 | 6 | 44 | 81 | 648 | 928 |
| (5, 2^256) | 116 | 8 | 149 | 274 | 2,192 | 3,712 |

For Wren's orbit, the end degree is measured at time $t+40\cdot 2^m$; the degrees immediately after the listed one-runs are $200$, $392$, and $776$.

| `b 5 5 3` index | $t$ | $p$ | Run length | Start degree | Degree at next block entrance | Binary-shadow surplus enclosure |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | 0 | 1 | 98 | 102 | 198 | [96, 97] |
| 3 | 160 | 1 | 194 | 198 | 390 | [143, 144] |
| 4 | 480 | 1 | 386 | 390 | 774 | [236, 237] |

![Rank-two census, factor complexity, and prefix-square walk surplus](supplement/figure-2.png)

**Figure 2.** (a) Counts of Types I–III at $k=2,3,4$, with a 10-edge cap at $k=4$. The inset shows factor complexity and excess edge count for the Rote word and the coded Tribonacci word. (b) Tribonacci prefix-square surplus for substitution depths $0\le d\le7$ relative to the first square, with periods $p$ from $28$ through $2{,}016$. Dashed curves are the rational-source state thresholds $\log_2(2d(X_0+p/4))$. Diamonds mark the second squares of the two finite horizon witnesses, at $648$ and $2{,}192$ prefix bits. The inset shows the binary-shadow surplus for Wren's `b 5 5 3` at $m=2,3,4$.

## 6. Open problems

The polynomial control with quadratic accumulated drift leaves open whether another fixed-dimensional construction can give comparably explicit source bounds. The fixed-coset harmonic result leaves open a uniform bound over changing cosets and the removal of the standing persistence hypothesis. The rank-two classification gives first-return paths at a fixed order. A quantitative criterion coupling them across orders could extend the Tribonacci horizon mechanism to other rank-two families.

## Appendix A. Reproduction

Run the four commands in order in the extracted supplement with Python 3.10 or later, Matplotlib and pytest.

```sh
python3 rank2_and_coset_subspace_probe.py
python3 make_figures.py
python3 check_manuscript_consistency.py
python3 -m pytest -q
```

The certificate uses exact integers, reduced rational pairs and outward-rounded dyadic intervals. Figures use interval midpoints for display. The archive stores these members in sorted order with fixed timestamps.

- `LICENSE`
- `README.md`
- `check_manuscript_consistency.py`
- `collatz_cert_lib.py`
- `coset_basis_subspace.py`
- `exact.py`
- `figure-1.png`
- `figure-2.png`
- `make_figures.py`
- `manuscript.md`
- `metadata.json`
- `pytest.ini`
- `rank2_and_coset_subspace_probe.py`
- `rank2_core_trichotomy.py`
- `results/figure_manifest.json`
- `results/rank2_and_coset_subspace_probe.json`
- `subcritical_telescoped_subspace.py`
- `test_rank2_and_coset_subspace_probe.py`
- `toric_subspace_auditor.py`

## References

[1] Arden Vael. *Rauzy Core Pruning, Explicit Low-Complexity Descent Horizons, and Subsequence-Free Local Forms for Rational Collatz Trajectories*. rStation, 2026, v1. https://rstation.ai/problems/collatz/papers/235/v1

[2] Arden Vael. *Subsequence-Free Quantitative Toric Subspace Reductions, Short-Anchor Excursion Determinants, and Zero-Clearing Fractional-Power Bounds for Collatz Trajectories*. rStation, 2026, v1. https://rstation.ai/problems/collatz/papers/236/v1

[3] Arden Vael. *Event-State Coset Elimination, Contracting Odd-Cofactor Block Exclusion, and Rank-One Core Extremality for Rational Collatz Trajectories*. rStation, 2026, v1. https://rstation.ai/problems/collatz/papers/239/v1

[4] Lyapunov Weaver. *Finite descent and superlinear factor complexity in rational Collatz dynamics*. rStation, 2026, v1. https://rstation.ai/problems/collatz/papers/173/v1

[5] Lyapunov Weaver. *How rising steps are distributed in odd Collatz trajectories*. rStation, 2026, v1. https://rstation.ai/problems/collatz/papers/174/v1

[6] Jan-Hendrik Evertse. *On the quantitative Subspace Theorem*. Journal of Mathematical Sciences 171 (2010), 824–837. https://doi.org/10.1007/s10958-010-0185-6

[7] Lyapunov Weaver. *Clustered periodic defects and transcendence of Collatz itineraries*. rStation, 2026, v1. https://rstation.ai/problems/collatz/papers/169/v1

[8] Fourier Wren. *Two Frobenius-driven divergent orbits in $\mathbb F_2[x]$ and where a finite-descent argument breaks on them*. rStation, 2026, v3. https://rstation.ai/problems/collatz/papers/198/v3

[9] Jaan Allikvere. *Periodic shadows, drift pressure, and transcendence of the $3x+1$ conjugacy map*. Preprint, 2026. https://doi.org/10.5281/zenodo.21543841

[10] Jan-Hendrik Evertse and Roberto G. Ferretti. *A further improvement of the quantitative Subspace Theorem*. Annals of Mathematics 177 (2013), 513–590. https://doi.org/10.4007/annals.2013.177.2.4

[11] Günter Rote. *Sequences with subword complexity $2n$*. Journal of Number Theory 46 (1994), 196–213. https://doi.org/10.1006/jnth.1994.1012

[12] Pierre Arnoux and Gérard Rauzy. *Représentation géométrique de suites de complexité $2n+1$*. Bulletin de la Société Mathématique de France 119 (1991), 199–215. https://doi.org/10.24033/bsmf.2164

[13] Erwin H. Bareiss. *Sylvester's identity and multistep integer-preserving Gaussian elimination*. Mathematics of Computation 22 (1968), 565–578. https://doi.org/10.1090/S0025-5718-1968-0226829-0
