# Sharp 2-Adic Game Thresholds and Unconditional Sub-Chain Divergent Orbits for Vasilyev Question 7.13

## Abstract

Vasilyev asks how sparsely even integers can be added to the odd set so that the resulting Collatz-type map has a divergent orbit. We model the choice at even integers by a finite residue game in which the opposing player chooses the next binary lift. The maximal invariant set avoiding zero is empty through modulus $2^7$ and has exactly $2^m-2m$ residues modulo $2^m$ for every $m\ge8$. An explicit extension of policies proves monotonicity of the full-set minimax ratios. Integer certificates give exact values, uniform over all nonempty invariant subgames, for $8\le m\le16$. At $m=9$ the coefficient $6/(8\ln(3/2)-\ln 2)$ improves Vasilyev's proved chain bound. At $m=16$ the coefficient $5/(19\ln(3/2)-6\ln 2)=1.410455\ldots$ improves it by $42.8\%$. A telescoping argument converts the game certificates into a bound for the number of additions below every cutoff, even along nonmonotone orbits. The same argument gives a starting condition that removes the additive constant in the counting bound. Replays of three certified policies from one count additions in the infinite orbits at their finite checkpoints using a rigorous tail cutoff. The constructed orbits belong to the perturbed map and neither establish nor refute convergence of positive-integer Collatz orbits. Finally, exact parity-class counting and an exponential tilt give a lower barrier strictly above $8/35$ for all finite-modulus uniform certificates. This quantifies the first-moment heuristic within that certificate class. Whether a single exceptional orbit can diverge with $o(\log N)$ additions remains open.

## 1. Introduction and main results

Let $\mathbb N=\{1,2,\ldots\}$, and write $U(x)=\lceil3x/2\rceil$ and $D(x)=\lceil x/2\rceil$. For $S\subseteq\mathbb N$, Vasilyev's map $T_S$ applies $U$ on $S$ and $D$ on its complement. The classical shortcut Collatz map is the case $S=2\mathbb N-1$. We consider $S=(2\mathbb N-1)\cup A$, where $A\subseteq2\mathbb N$, and write $A(N)=\#(A\cap[1,N])$. All logarithms are natural.

All divergent orbits constructed here are orbits of the perturbed map $T_{(2\mathbb N-1)\cup A}$ with $A\ne\varnothing$; they are not orbits of the classical Collatz map, and nothing in this paper proves or disproves the Collatz conjecture.

Vasilyev [1, Question 7.13] asks whether $T_{(2\mathbb N-1)\cup A}$ can have an orbit tending to infinity with $A(N)=o(\log N)$, and what the smallest possible logarithmic coefficient is if $O(\log N)$ additions are used. Proposition 6.2 takes $A$ to be the even elements in the increasing chain $\Gamma_1=\{U^j(1):j\ge0\}$ and proves $A(N)\le \ln N/\ln(3/2)$ for every $N\ge1$. The coefficient is $1/\ln(3/2)\approx 2.466303$. A fair-parity estimate for the chain gives $1/(2\ln(3/2))\approx 1.233152$. Remark 6.3 instead counts all admissible paths by their odd and added-even frequencies and gives a first-moment heuristic of about $0.23$. The chain bound is an unconditional construction. The other two constants arise from models of parities.

Write $\alpha=\ln(3/2)$ and $\beta=\ln 2$. In the game $\mathcal G_m$, the state is a residue $r\bmod 2^m$. The moves $O,U,D$ represent the forced odd move, an even addition, and a halving step, respectively. On a representative $r$ of the prescribed parity let

$$
F_O(r)=(3r+1)/2,\qquad F_U(r)=3r/2,\qquad F_D(r)=r/2.
$$

At an odd state the first player must choose $O$. At an even state the first player chooses between $U$ and $D$. The second player then chooses either of the two successors $F(r)$ and $F(r)+2^{m-1}$ modulo $2^m$. Indeed the two choices for the next bit of the input give this pair, since the slope of the numerator is odd. The cost $k$ and nominal log growth $g$ are

$$
(k_O,k_U,k_D)=(0,1,0),\qquad (g_O,g_U,g_D)=(\alpha,\alpha,-\beta).
$$

A subset of nonzero residues is invariant if each state has a safe action, meaning both successors belong to the subset. Their union is $W_m$, with complement $E_m$. A stationary policy chooses one safe action per state in a nonempty invariant set. A certificate at $c\ge0$ consists of potentials $\phi,\psi$ and $\delta>0$ satisfying, for both successors $s$ of each chosen action at $r$,

$$
\phi(s)-\phi(r)\le g(r)-\delta,\qquad
\psi(s)-\psi(r)\ge k(r)-c\,g(r).
\tag{1}
$$

Write $c_m^{\mathrm{full}}$ for the infimum of certified $c$ on $W_m$ and $c_m^{\mathrm{sub}}$ for the infimum over nonempty invariant subsets, with $+\infty$ for an empty feasible family. In a cycle, $K$ is the number of even additions, $U$ the number of up moves including odd moves, and $D$ the number of halvings. Thus its cost is $K$ and its nominal growth is $\alpha U-\beta D$. This use of $U$ in a cycle count is distinct from the even action label.

**Theorem 1 (Exact 2-adic invariant-set phase transition at $m=8$).** For $1\le m\le7$, $W_m=\varnothing$. For all $m\ge8$,

$$
E_m=\{0,b_0\}\cup\{a_k:1\le k\le m\}\cup\{b_k:1\le k\le m-2\},
\quad
a_k=2^k3^{-k}-1,\quad b_k=2^k3^{-(k+1)}-1,\quad b_0=-2/3
\pmod{2^m}.
\tag{2}
$$

The $2m$ listed residues are distinct, $|W_m|=2^m-2m$, and $1\in W_m$. At the boundary modulus $2^7$, precisely one further obstruction to invariance of the complement of (2) occurs. The congruence $9\equiv1\pmod{2^{m-4}}$ at $m=7$ makes $2b_3$ unsafe for both even actions. Peeling from this collision removes the rest of the states.

**Theorem 2 (Extension lemma and full-set monotonicity).** For every $m\ge8$, let $\rho$ be reduction modulo $2^m$. The inverse image $\rho^{-1}(W_m)$ lies in $W_{m+1}$. From $W_{m+1}\setminus\rho^{-1}(W_m)$ take $D$ at the two even states and the forced move at each odd state. This enters $\rho^{-1}(W_m)$ in one move, for either successor. Consequently $c_{m+1}^{\mathrm{full}}\le c_m^{\mathrm{full}}$.

**Theorem 3 (Unconditional sub-chain divergent orbits and exact minimax ratios).** A certificate (1) gives an orbit of $T_{(2\mathbb N-1)\cup A}$ tending to infinity, with an orbit-supported even set $A$ satisfying $A(N)\le c\ln N$ for every $N\ge1$ from sufficiently large starts in the certified classes. For every $8\le m\le16$ the exact thresholds coincide, $c_m^{\mathrm{sub}}=c_m^{\mathrm{full}}=c_m$, with the values in Table 1. At $m=9$ the sequence first improves on Proposition 6.2. At $m=16$ the reduction relative to its coefficient is $42.8\%$. For the certified policy the critical cycles are exactly those with count vector $(K,U,D)=j(K_*,U_*,D_*)$ for a positive integer $j$, where the starred vector is the corresponding row of Table 1.

**Theorem 4 (Entropy barrier for finite-modulus uniform certificates).** For every $m\ge8$ one has $c_m^{\mathrm{sub}}\ge c_{\rm ent}>8/35\approx 0.228571$, where $c_{\rm ent}$ is the optimal exponential-tilt bound defined in Section 6 and is approximately $0.23$. The bound applies when one certificate controls every path from an invariant region. The existence of an exceptional integer orbit with $o(\log N)$ additions remains open.

## 2. The invariant-set transition

Put $M=2^m$ and $H=M/2$, interpreting odd denominators by modular inversion. An action $F$ has a successor in $B$ exactly when $F(r)\in B\bmod H$. Peeling starts with $0$ excluded and removes every state whose actions each have an excluded successor. By induction the exclusions lie outside every invariant set, and the final remainder is itself invariant. Thus peeling finds $W_m$.

### 2.1. Forced exclusions and the odd boundary

Let $B_m$ denote the right side of (2), and temporarily allow $m\ge7$. The even state $b_0$ has $U$-successor $-1=a_m\pmod M$ and $D$-successor $a_1=-1/3$. Set $a_0=0$. For $1\le k\le m$, the odd action at $a_k$ has successor $a_{k-1}$, and for $1\le k\le m-2$ the action at $b_k$ has successor $b_{k-1}$. These statements also hold for the last $a_k$ because the odd action determines a pair of lifts. Thus the $a$-chain is removed from $0$, then $b_0$ is removed, and then the $b$-chain is removed. We obtain $B_m\subseteq E_m$.

The two even exclusions are distinct because $b_0$ has valuation $1$. For $k<m$ the valuation of $a_k+1$ is $k$, and that of $b_k+1$ is $k$. Within each valuation class that has both labels, $a_k-b_k=2^{k+1}3^{-(k+1)}$ has valuation $k+1<m$. The residue $a_m=-1$ has no companion. The resulting count is $2+m+(m-2)=2m$. At $1$ the valuation of $1+1$ is $1$, and the differences $1-a_1=4/3$ and $1-b_1=16/9$ are nonzero modulo $2^m$ for $m\ge7$. Hence $1\notin B_m$.

Suppose an odd state has an excluded successor in $B_m$. The unique odd predecessor modulo $M$ of the lift pair containing $y$ is $3^{-1}(2y-1)\pmod M$. When $y=a_k$ this is $a_{k+1}$, with $a_{m+1}\equiv a_m\pmod M$. When $y=b_k$, including $k=0$, it is $b_{k+1}$. At $k=m-2$ the predecessor $b_{m-1}$ agrees with $a_{m-1}\pmod M$ since their difference has valuation $m$. The target $0$ gives $a_1$. Consequently every odd state outside $B_m$ has both successors outside $B_m$.

### 2.2. Even compatibility

For even $r$, write $y=r/2\pmod H$. Both actions are unsafe precisely when $y,3y\in B_m\bmod H$. The four input types are even $y$, $a_1$, $b_1$, and an odd $y\equiv-1\pmod4$. We use $v_2$ on rationals with odd denominator.

**Case A.** If $y$ is even in the reduced list, it is $0$ or $b_0$. The former yields $r=0$. In the latter case $3y=-2$, which agrees with neither $0$ nor $b_0\pmod H$. The latter difference is $-4/3$ of valuation $2$.

**Case B1.** If $y=a_1=-1/3$, then $3y=-1$ is in the reduced list, and $r=2a_1=b_0\pmod M$. This is the even obstruction already forced by the two chains.

**Case B2.** If $y=b_1=-7/9$, then $3y+1=-4/3$ has valuation $2$. A match can only be with $a_2$ or $b_2$. Their translated values $a_2+1=4/9$ and $b_2+1=4/27$ give differences of valuations $4$ and $3$, respectively, from $-4/3$. Therefore there is no match modulo $H$.

In the remaining input type, $y\equiv-1\pmod4$, so $3y\equiv1\pmod4$. Only $a_1$ and $b_1$ in the odd list have that residue.

**Case C1.** The target $3y=a_1\pmod H$ requires $y+1=8/9\pmod H$. The valuation $3$ restricts $y$ to $a_3,b_3$. The differences from $8/9$ are

$$
a_3+1-8/9=-16/27,\qquad
b_3+1-8/9=-64/81.
$$

The first difference has valuation $4$. The second has valuation $6$, and its vanishing modulo $H$ is equivalent to $9\equiv1\pmod{2^{m-4}}$. Hence among $m\ge7$ the only match is $y=b_3$ at $m=7$.

**Case C2.** The target $3y=b_1\pmod H$ requires $y+1=20/27\pmod H$. The valuation $2$ restricts $y$ to $a_2,b_2$. Their translated values differ from $20/27$ by $-8/27$ and $-16/27$, of valuations $3$ and $4$. Both matches are impossible.

The odd calculation and the five cases prove that for $m\ge8$ the complement of $B_m$ is invariant. Together with the forced exclusions, this gives (2) for all $m\ge8$.

### 2.3. Collapse at and below $m=7$

Modulo $128$, the additional even obstruction is $2b_3=14$. Its $D$-pair contains $7=b_3$ and its $U$-pair contains $85=a_1$. The following elementary witness gives the full collapse. In each row, for every entry $r$, at least one successor of each allowed action is in an earlier row, computed by $F(r)\pmod{64}$. The witness can be checked just by reducing the earlier entries modulo $64$ and testing the images $(3r+1)/2$ for odd $r$, or $r/2$ and $3r/2$ for even $r$. Each residue occurs once.

| Round | Excluded residues modulo $128$ |
| ---: | :--- |
| 0 | 0 |
| 1 | 85 |
| 2 | 99 |
| 3 | 23 |
| 4 | 15 |
| 5 | 95 |
| 6 | 63 |
| 7 | 42, 127 |
| 8 | 113 |
| 9 | 75 |
| 10 | 7 |
| 11 | 14, 47 |
| 12 | 9, 28, 31 |
| 13 | 61, 91 |
| 14 | 18, 83, 103, 126 |
| 15 | 41, 55, 84, 97, 98, 111 |
| 16 | 13, 22, 27, 56, 65, 66, 70, 79, 107, 122 |
| 17 | 1, 4, 12, 26, 37, 43, 44, 51, 57, 71, 81, 86, 89, 94, 124 |
| 18 | 8, 11, 17, 29, 34, 38, 40, 45, 50, 52, 54, 59, 60, 67, 74, 88, 93, 102, 105, 110, 114, 119, 123, 125 |
| 19 | 2, 5, 6, 16, 19, 20, 25, 30, 33, 36, 39, 48, 49, 58, 62, 68, 69, 73, 76, 77, 80, 82, 87, 90, 92, 100, 101, 104, 108, 112, 115, 116, 118, 120, 121 |
| 20 | 3, 10, 24, 32, 46, 53, 72, 96, 109, 117 |
| 21 | 21, 35, 64, 78, 106 |

Peeling with seed $B_7$ therefore begins with the single new exclusion $14$. For smaller moduli use reduction from exponent $m+1$ to $m$. The inverse image of an invariant set is invariant and avoids zero, since each upper successor projects to a legal lower successor of the same action. A nonempty set at a lower exponent would lift to exponent $7$. The peeling round counts for $m=1,\ldots,7$ are $1,2,4,6,8,17,21$, respectively.

## 3. Extension to the full set

Fix $m\ge8$ and put $M=2^m$. Write $L=\rho^{-1}(W_m)\subseteq W_{m+1}$. Its invariance follows by lifting safe actions as above. The states in $W_{m+1}\setminus L$ project into $E_m$. Because the two even exclusions in (2) at both levels are $0,b_0$, the two outside even states are $M$ and the other lift of $b_0$, i.e. $e\equiv b_0+M\pmod{2M}$, where $b_0$ here denotes the excluded lift. In particular $e/2\equiv -1/3+M/2\pmod M$.

Taking $D$ from $M$ projects to $M/2$, which is even and neither $0$ nor $b_0$, since $v_2(b_0)=1$. Taking $D$ from $e$ projects to $a_1+M/2$. This odd residue has translated valuation $1$. It differs from $a_1$ by $M/2$ and from $b_1$ because $a_1-b_1$ has valuation $2<m-1$. So both even states enter $L$ for either successor.

From an outside odd state the two possible upper successors have the same projection modulo $M$. If the common projection were $y\in E_m$, the state would be $3^{-1}(2y-1)\pmod{2M}$. This formula is independent of the lift of $y$. For $y=0$ it gives $a_1$, for $y=a_k$ it gives $a_{k+1}$, and for $y=b_0$ or $b_k$ it gives $b_1$ or $b_{k+1}$. The largest indices obtained are $m+1$ and $m-1$, exactly within the two exclusion lists of the upper level. This contradicts membership in $W_{m+1}$. Thus every outside state enters $L$ on its first move.

The size of $W_{m+1}\setminus L$ is $2m-2$ by (2), so the maximal entrance time is exactly one. The verifier checks both lifts at every outside state for each of the following exponent steps.

| Lower $m$ | Outside states | Outside even residues modulo $2^{m+1}$ | Max steps |
| ---: | ---: | :--- | ---: |
| 8 | 14 | 256, 426 | 1 |
| 9 | 16 | 170, 512 | 1 |
| 10 | 18 | 1024, 1706 | 1 |
| 11 | 20 | 682, 2048 | 1 |
| 12 | 22 | 4096, 6826 | 1 |
| 13 | 24 | 2730, 8192 | 1 |
| 14 | 26 | 16384, 27306 | 1 |
| 15 | 28 | 10922, 32768 | 1 |

To extend a certificate at $c$, pull the two potentials back to $L$ and use the lifted policy there. At each outside state $r$, with the action just constructed, set

$$
\phi(r)=\max_{r\to s}\{\phi(s)-g(r)+\delta\},\qquad
\psi(r)=\min_{r\to s}\{\psi(s)-k(r)+c\,g(r)\}.
$$

These definitions ensure (1) on the new edges. Taking the infimum over lower certificates establishes Theorem 2 and propagates finiteness at exponent $8$ to every higher exponent.

## 4. From certificates to integer orbits

### 4.1. Growth, distinctness and counting

Fix a stationary policy on a certified invariant set, and choose $x_0\ge1$ with residue in it. Follow $O$ on odd integers and the prescribed actions at the even residues. Write $r_t=x_t\bmod 2^m$. Both successors in the game cover the actual residue step, so the whole integer orbit remains in the policy's domain. Its exact step identity is

$$
\ln(x_{t+1}/x_t)=g(r_t)+\varepsilon_t,\qquad
\varepsilon_t=
\begin{cases}
\ln(1+1/(3x_t))>0,&x_t\text{ odd},\\
0,&x_t\text{ even}.
\end{cases}
\tag{3}
$$

Summing the growth inequalities in (1) with (3) yields

$$
\ln x_t\ge \ln x_0+\delta t+\phi(r_t)-\phi(r_0)
\ge\ln x_0+\delta t-\operatorname{osc}(\phi),
$$

where $\operatorname{osc}(f)=\max f-\min f$. The orbit tends to infinity. If $x_i=x_j$ for $i<j$, stationarity and the deterministic integer update give $x_{i+h}=x_{j+h}$ for every $h\ge0$. This would be eventually periodic, contradicting escape. Consequently the sources at which an even addition is taken constitute a set

$$
A=\{x_t:t\ge0,\ r_t\text{ even and its chosen move is }U\}.
$$

The orbit agrees with $T_{(2\mathbb N-1)\cup A}$ because its odd sources always go up and each even source is visited once, with an addition exactly when it belongs to $A$.

The values $x_t$ can decrease, so for a real cutoff $N\ge1$ with a nonempty set of visits put $T(N)=\max\{t\ge0:x_t\le N\}$. This maximum exists by divergence. The count $A(N)$ is bounded by $\sum_{i<T(N)} k(r_i)+1$, including a possible addition at the last source itself. The cost inequality in (1) gives for every integer $T\ge0$

$$
\sum_{i<T}k(r_i)\le c\sum_{i<T}g(r_i)+\psi(r_T)-\psi(r_0)
\le c\ln(x_T/x_0)+\operatorname{osc}(\psi).
$$

Using $x_{T(N)}\le N$, and including the case of no visits, gives

$$
A(N)\le \max\{0,\ c\ln(N/x_0)+\operatorname{osc}(\psi)+1\}
\qquad(N\ge1).
\tag{4}
$$

For $c>0$ take any start in the certified classes with $c\ln x_0\ge\operatorname{osc}(\psi)+1$. Such starts exist in every certified residue class. Since $c\ln N\ge0$, (4) then gives $A(N)\le c\ln N$ for every $N\ge1$, including cutoffs below the start. This step changes the start of the orbit used to define $A$. The separate replay from $x_0=1$ in Section 7 retains its own set of additions.

### 4.2. Cycle characterization of the game threshold

Summing (1) around a cycle proves positive growth and $K-c(\alpha U-\beta D)\le0$. Conversely, when these hold on simple cycles, choose $\delta>0$ at most the least simple-cycle mean growth. For either weight $w=\delta-g$ or $w=k-cg$, let $P(r)$ be the maximum path weight starting at $r$, allowing the empty path. Deleting cycles never lowers the weight, so $P$ is finite and $P(r)\ge w(r,s)+P(s)$. Use $P$ for $\phi$ at weight $\delta-g$ and $-P$ for $\psi$ at weight $k-cg$. The policy's threshold is thus its maximum simple-cycle ratio when growth is positive on every cycle. The options at a fixed modulus are finite, so a finite optimum is attained.

**Table 1.** Exact uniform minimax coefficients. The cycle data give $K_*,U_*,D_*$ and the length $U_*+D_*$. Here $\alpha=\ln(3/2)$ and $\beta=\ln 2$.

| $m$ | $\lvert W_m\rvert$ | $K_*$ | $U_*$ | $D_*$ | Length | Exact $c_m$ | Decimal |
| ---: | ---: | ---: | ---: | ---: | ---: | :--- | ---: |
| 8 | 240 | 4 | 5 | 1 | 6 | $4/(5\alpha-\beta)$ | 2.998100 |
| 9 | 494 | 6 | 8 | 1 | 9 | $6/(8\alpha-\beta)$ | 2.352412 |
| 10 | 1004 | 7 | 10 | 1 | 11 | $7/(10\alpha-\beta)$ | 2.082401 |
| 11 | 2026 | 7 | 16 | 4 | 20 | $7/(16\alpha-4\beta)$ | 1.884328 |
| 12 | 4072 | 11 | 21 | 3 | 24 | $11/(21\alpha-3\beta)$ | 1.709315 |
| 13 | 8166 | 16 | 37 | 7 | 44 | $16/(37\alpha-7\beta)$ | 1.576327 |
| 14 | 16356 | 11 | 21 | 2 | 23 | $11/(21\alpha-2\beta)$ | 1.543107 |
| 15 | 32738 | 6 | 17 | 4 | 21 | $6/(17\alpha-4\beta)$ | 1.456198 |
| 16 | 65504 | 5 | 19 | 6 | 25 | $5/(19\alpha-6\beta)$ | 1.410455549 |

For a certified policy, criticality means $K-c_m(\alpha U-\beta D)=0$. The linear independence of $\alpha,\beta$ over $\mathbb Q$ follows from the uniqueness of prime factorization, since $\alpha=\ln 3-\ln 2$. Cross-multiplication against the starred ratio gives $KU_*=K_*U$ and $KD_*=K_*D$. Each starred triple in Table 1 is primitive, so an integral vector with these relations is an integral multiple of it. Positivity of growth and $c_m>0$ imply that the multiple is positive. Conversely any cycle with those proportional counts has equality. The statement describes the counts of cycles that are present, and gives no realization claim for an arbitrary positive multiple.

The comparison at $m=9$ follows from $\beta<2\alpha$, equivalently $2<9/4$. The $m=8$ threshold exceeds $1/\alpha$ because $\beta>\alpha$. The reduction at $m=16$ is $1-5\alpha/(19\alpha-6\beta)\approx42.8\%$.

![Certified minimax ratios for modulus exponents 8 through 16](figures/fig1_minimax_ratio_cascade.png)

**Figure 1.** Exact minimax values from Table 1, plotted against the proved chain coefficient, the fair-parity chain estimate and the rational entropy benchmark $8/35$. The first crossing of the proved bound occurs at $m=9$.

## 5. Exact zero-float verification

The verifier rebuilds the game and its safe actions. The bundle gives the policy by one bit per even state in increasing residue order, with one meaning addition. It stores a critical cycle by its vertices and the adversary choices by bits for the selected lifts. The verifier checks the encoding, cycle legality and region closure, and reconstructs Bellman–Ford potentials with integer weights.

### 5.1. Rational comparison of logarithmic cycle weights

Let $n=|W_m|$ and $s=n+1$. Use $p/q$ for the reduced rational surrogate of $\beta/\alpha$, where $q>n^2$. The verifier brackets $\beta$ and $\alpha$ using the logarithm series at $z=1/3$ and $z=1/5$, respectively. Its $J=40$ term sum and a bound on the omitted tail are

$$
L_J(z)=2\sum_{j=0}^{J-1}\frac{z^{2j+1}}{2j+1},
\qquad
0\le \ln\frac{1+z}{1-z}-L_J(z)
\le \frac{2z^{2J+1}}{(2J+1)(1-z^2)}.
$$

The upper bound follows by replacing the denominators in the positive tail by $2J+1$ and summing the geometric progression. From these intervals the verifier checks

$$
\left|\frac pq-\frac{\beta}{\alpha}\right|<\frac{1}{n^2q}.
$$

For integers $a,b$ with $|b|\le n^2$, the signs of $a+b\beta/\alpha$ and $aq+bp$ coincide. Indeed a nonzero integer $aq+bp$ has magnitude at least one, while the perturbation in the scaled quantity has magnitude strictly less than one. If $aq+bp=0$, coprimality and $|b|<q$ force $a=b=0$. This covers simple-cycle comparisons for growth, and for the cost where coefficients involve products of simple-cycle counts.

Let $(K_*,U_*,D_*)$ be the counts of the stored cycle. At the claimed ratio, the true normalized score for cost minus growth is

$$
w_{\rm true}(r)=
\bigl(U_*-D_*\beta/\alpha\bigr) k(r)-K_*g(r)/\alpha .
$$

It is a positive multiple of $k(r)-c_m g(r)$. Replacing $\beta/\alpha$ by $p/q$ and multiplying by $q$ gives the integer action weights

$$
(w_O,w_U,w_D)=(-K_*q,\ (U_*-K_*)q-D_*p,\ K_*p).
$$

The coefficient of $\beta/\alpha$ in a simple-cycle score is $K_*D-D_*K$, of magnitude at most $n^2$. Thus simple-cycle signs for these weights give exactly the signs at the true ratio, including ties. The rational intervals for the printed coefficients separately evaluate $K_*/(U_*\alpha-D_*\beta)$ with a positive growth denominator.

### 5.2. Certificates for the two players

For the policy, the verifier constructs $P_{\rm cost}$ satisfying $P_{\rm cost}(r)\ge w(r)+P_{\rm cost}(u)$ at every retained edge $r\to u$. Summing around any simple cycle proves nonpositive cost score. The stored cycle is simple, legal and has positive growth and exact zero score. For growth, put $B=s^2q$. The verifier uses the integer weights

$$
(1-B,\ 1-B,\ 1+s(sp+1)).
$$

Since $\beta/\alpha<(p+1/s)/q$, each weight bounds $(\alpha/B-g(r))B/\alpha$ from above. Thus $\alpha P_{\rm grow}/B$ satisfies (1) with $\delta=\alpha/B>0$. The simple-cycle signs give the real cost potential via Section 4.2.

The global adversary chooses a lift for every safe action on $W_m$. Its potential uses weights $1-s(sw+1)$. Summing the potential inequalities around a simple cycle of length $\ell\le n$ gives $0\ge\ell-s(s\sum w+\ell)$, hence $s\sum w+\ell\ge\ell/s>0$. Integrality and $\ell<s$ then give $\sum w\ge0$. The true cost score is then nonnegative. Any policy on a nonempty invariant subset uses covered actions and stays in the subset under the chosen lifts. It reaches a simple cycle, which must have positive growth for a certificate to exist and hence has ratio at least $c_m$. This proves the lower bound on every subset. Even with history-dependent actions, these adversary paths have prefix cost score bounded below by cycle deletion, obstructing any smaller $c$ with uniform positive growth.

The verifier uses integers and rational fractions for all comparisons. Table decimals and plots can be reproduced separately.

## 6. Entropy barrier

For a fixed word of length $t$ from $\{O,U,D\}$, the prescribed source parities select exactly one starting class modulo $2^t$. To see this, suppose the first $j$ steps prescribe one class modulo $2^j$. On that class the iterate after $j$ steps is $(a x+b)/2^j$, with $a$ odd. The two candidate lifts modulo $2^{j+1}$ produce opposite parities at step $j$, so the next prescribed letter retains precisely one lift. This proof uses parity constraints on a single fixed word. It places no independence assumption on the parities of successive orbit values for a given start.

For positive tilts $\lambda,\mu$, define

$$
Q(\lambda,\mu)=\frac{e^{\lambda\alpha}(1+e^{-\mu})+e^{-\lambda\beta}}{2},
\qquad
c_{\rm ent}=\sup\{\lambda/\mu:\lambda,\mu>0,\ Q(\lambda,\mu)<1\}.
$$

Fix a starting residue in a certificate region, and sample the input uniformly over its lifts modulo $2^{\max(m,t)}$, using positive representatives. Write $G_t,K_t$ for the nominal growth and total cost along the resulting word of length $t$. The argument is the following six inequalities and implications, with the second-to-last line using the telescoped cost certificate.

$$
\begin{aligned}
\mathbb P(\text{word }w)&\le 2^{m-t},\\
\mathbb E e^{\lambda G_t-\mu K_t}
 &\le 2^{m-t}\sum_{w\in\{O,U,D\}^{t}}e^{\lambda G(w)-\mu K(w)},\\
 &=2^m Q(\lambda,\mu)^t,\\
Q(\lambda,\mu)<1&\ \Longrightarrow\ \mathbb E e^{\lambda G_t-\mu K_t}\longrightarrow0,\\
c\le\lambda/\mu&\ \Longrightarrow\ \lambda G_t-\mu K_t\ge
(\lambda-\mu c)(\delta t-\operatorname{osc}\phi)-\mu\operatorname{osc}\psi,\\
 &\ \Longrightarrow\ \inf_{t\ge0}\mathbb E e^{\lambda G_t-\mu K_t}>0.
\end{aligned}
$$

The incompatible bounds imply that any certifiable $c$ exceeds every ratio with $Q<1$, and hence is at least $c_{\rm ent}$. The same proof permits bounds on growth and cost uniform over all starts in the residue class even if the deterministic choice rule uses history. The factor $2^m$ is fixed when $t$ tends to infinity. This dependence on a fixed cylinder of starting integers is essential to the scope of the barrier.

For an exact numerical witness take $\lambda=4/5$ and $\mu=7/2$. Set $u=1383162/10^6$, $d=574350/10^6$, and $S=\sum_{j=0}^{15}(7/2)^j/j!$. Integer fifth powers show $u^5>(3/2)^4$ and $d^5>(1/2)^4$, while $e^\mu>S$ by the positive exponential series. Consequently

$$
Q(4/5,7/2)<
\frac{u(1+1/S)+d}{2}
=\frac{7237146585481098242973}{7239753216606339250000}<1 .
$$

By continuity, one may decrease $\mu$ slightly at fixed $\lambda$ and keep $Q<1$. Thus $c_{\rm ent}>8/35$. The rational factor displayed here is an upper bound on the exact moment factor, as opposed to an approximation used to establish its sign.

The connection to Remark 6.3 can be read directly from the three letters. For frequencies $p_O,p_U,p_D$ with sum one, the multinomial entropy is $-\sum_i p_i\ln p_i$, and the first-moment constraint is that this entropy is at least $\ln 2$. Put $g_p=\alpha(p_O+p_U)-\beta p_D$. Nonnegativity of relative entropy against the probabilities proportional to $e^{\lambda g_i-\mu k_i}$ implies

$$
\lambda g_p-\mu p_U
\le \ln Q(\lambda,\mu)-\bigl(-\textstyle\sum_i p_i\ln p_i-\ln 2\bigr).
$$

Any feasible frequency vector with $g_p>0$ therefore bounds $c_{\rm ent}$ above by $p_U/g_p$. For $(p_O,p_U,p_D)=(696,22,282)/1000$, the entropy exceeds $\ln 2$ and $p_U/g_p<0.231$. These inequalities follow from the series in Section 5 after reducing the logarithms to a mantissa in $[1,2]$ and a power of two. Thus $c_{\rm ent}$ is near $0.23$.

## 7. Exact orbit replay from one

The replays of $\pi_{14},\pi_{15},\pi_{16}$ from $x_0=1$ visit $5{,}001$ distinct integers through $t=5{,}000$. They include later additions below each sampled $x_t$. The verifier checks the recorded updates against $T_{(2\mathbb N-1)\cup A}$ and uses a tail cutoff to certify that each sample's count is final.

For the cutoff, let $X=\max_{0\le t\le5000}x_t$. At a later index $j$ let $P_{\rm grow}(r_j)$ denote the unscaled nonnegative potential reconstructed by the verifier. Since the scaled potential is bounded below by zero, (1) and (3) bound the maximum future log loss from $x_j$ by $\alpha P_{\rm grow}(r_j)/B$. The integer check

$$
x_j > X\,2^{\lceil P_{\rm grow}(r_j)/B\rceil}
$$

then implies $x_i>X$ for $i\ge j$, since $\alpha<\beta$. Binary search in the sorted addition sources gives the counts. For $\ln x_t$ the verifier uses an exact power of two and a mantissa interval from the leading bits, rounding Taylor terms and remainders outward in units of $2^{-72}$. The summary stores full checkpoint integers and rational enclosures.

**Table 2.** Counts at $x_{5000}$ for three integer orbits started at one. The cutoff step is the first checked index after the sampling window with a certified tail above every sample.

| Policy modulus $m$ | Steps | Distinct integers | Cutoff step | $A(x_{5000})$ | $A(x_{5000})/\ln x_{5000}$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 14 | 5000 | 5001 | 5003 | 1317 | 0.844324 |
| 15 | 5000 | 5001 | 5006 | 1159 | 0.779256 |
| 16 | 5000 | 5001 | 5001 | 1136 | 0.766623 |

![Exact cutoff counts along three integer orbits started at one](figures/fig2_orbit_x1_empirical.png)

**Figure 2.** Addition count divided by log size at the sampled cutoffs $x_t$, with one color per policy. The dashed curves give the certified uniform coefficients and the dotted line gives the chain heuristic. Each sampled count includes every visit of its infinite orbit to an addition source at or below the cutoff.

The endpoint ratios lie below the chain heuristic. Each replay follows one sequence of lifts and can avoid the policy's worst cycles. The even-state action shares in Figure 3 are as follows.

| $m$ | Even states in $W_m$ | Halving choices | Halving share |
| ---: | ---: | ---: | :--- |
| 8 | 126 | 17 | 17/126 |
| 9 | 254 | 40 | 20/127 |
| 10 | 510 | 85 | 1/6 |
| 11 | 1022 | 209 | 209/1022 |
| 12 | 2046 | 458 | 229/1023 |
| 13 | 4094 | 974 | 487/2047 |
| 14 | 8190 | 2012 | 1006/4095 |
| 15 | 16382 | 4447 | 4447/16382 |
| 16 | 32766 | 9217 | 9217/32766 |

![Excluded residues and the certified even-state action shares](figures/fig3_policy_d_fraction_and_e_m.png)

**Figure 3.** Left, the excluded set changes from all $2^m$ states through $m=7$ to $2m$ excluded states at $m=8$ and above. Right, the fractions of even states at which each certified policy prescribes halving or an addition. These are state fractions. Visit frequencies depend on the realized residue path.

## 8. Discussion and open problems

All divergent orbits constructed here are orbits of the perturbed map $T_{(2\mathbb N-1)\cup A}$ with $A\ne\varnothing$; they are not orbits of the classical Collatz map, and nothing in this paper proves or disproves the Collatz conjecture.

The full-set thresholds have a limit in $[c_{\rm ent},c_{16}]$. Is it less than the chain heuristic $1/(2\ln(3/2))\approx 1.233152$? The endpoint replays fall below it, and the uniform comparison requires an improved certificate.

A second problem is whether the limit equals $c_{\rm ent}\approx 0.23$. The entropy argument counts admissible words, while a policy must commit to a move before observing the next binary lift. A lower bound exploiting that order could separate the attainable uniform coefficient from the entropy barrier.

At higher exponents the equality of the two thresholds remains open. The formula for $E_m$ simplifies construction of the safe action graph, leaving the control of cycle scores as the main task.

Finally, a certificate for one exceptional integer orbit could exploit correlations between its successive lifts, or could choose moves at a sequence of moduli with unbounded exponents. The proof of Theorem 4 requires a fixed residue class and uniform control of its path weights. Therefore this work leaves open both the $o(\log N)$ existence question and the optimal logarithmic coefficient among unrestricted individual orbits.

## References

[1] Oleg Vasilyev. *Up or down at every integer: Collatz-type maps of arbitrary sets and the up-down graph*. arXiv:2611.20344v2 (2026). [arXiv](https://arxiv.org/abs/2611.20344v2)
