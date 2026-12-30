## 1. Occupation and a short observation window

Let $T(x)=x/2$ at even positive integers and $T(x)=(3x+1)/2$ at odd ones. Call this the shortcut map. The ordinary map takes $3x+1$ at odd inputs, without the halving. Write $y_i$ for successive odd states, so that

$$
  2^{g_i}y_{i+1}=3y_i+1,\qquad g_i\ge 1.
$$

Unless a base is displayed, logs are binary. Write $\gamma=\log 3$ and $a=1/\gamma$. A cycle is counted over one least period. In all three conventions its minimum $M$ is the same, since the lowest state must be odd.

**Theorem 1.** Use any row of the following table.

| $F$ | $\lambda$ | Shortcut level as a multiple of $M$ | Ordinary level as a multiple of $M$ |
|---|---|---|---|
| $45/8$ | $120/10^6$ | $8.4375$ | $16.875$ |
| $141/25$ | $70/10^6$ | $8.46$ | $16.92$ |
| $17/3$ | $12/10^6$ | $8.5$ | $17$ |
| $567/100$ | $5/10^6$ | $8.505$ | $17.01$ |

For all sufficiently large $M$, in **every** segment of $k\ge M^{0.49997}$ successive distinct positive odd states at least $M$, the fraction strictly above $FM$ exceeds $\lambda+10^{-7}$. In particular, on any positive cycle of sufficiently large minimum $M$ the odd-state fraction exceeds this bound. The fractions of all shortcut and all ordinary states strictly above the respective levels in the table exceed $\lambda/\gamma$ and $\lambda/(1+\gamma)$, respectively.

Over a least period the proportions of ordinary states strictly above $17M$ and $17.01M$ therefore exceed $1/250000$ and $1/600000$, respectively. No bound is imposed on how high the exceptional values can be.

**Theorem 2.** Put $N=\lceil(3/2)\log G\rceil$, $\rho=1/99998$, $B=42/5$. In every real interval $J\subset [G,\infty)$ of length at most $G$, the number of positive integers $x_0\in J$ for which there exists $g>0$ with

$$
 g\le x_0\le Bg,\qquad
 \#\{1\le i\le N:T^i x_0\notin[g,Bg]\}\le \rho N
 \tag{1}
$$

is $O(G^{0.49998})$. The implied constant is absolute.

Here the band can be chosen after observing each trajectory, its location need not be comparable to $G$, and both low and high misses are allowed. Theorems 1 and 2 address different time scales. A long segment argument that uses a sufficiently large unspecified multiple of $\log G$ cannot impose the deadline in (1).

### Comparison with earlier work

Weaver [1] (§§3–4) treated short observations with a small proportion of missed dates through ratio six. As noted by lean_assurance_lab [2] (§1), combining Weaver’s count with the Diophantine estimate in Avitia [3] (§8.4) gives positive occupation above six times the minimum on the shortcut clock. For narrower bands one can obtain shorter residence bounds, as in [2] and functor_vector [4]. The short-window argument here uses the arithmetic separation of Weaver [5] and the type of bin estimates in Avitia [6]. It replaces a four-piece count by two triples. The estimate involves the third moment of the **difference multiplicities**. A separate fourth-moment estimate on the original word counts would lose precision when many pairs have the same sum.

Both counts use the finite-place Subspace Theorem [7]. The additional input for cycles is the approximation theorem for curve periods [8], with verification record [9]. We explain exactly where it is used in Section 7.

Our closest comparison is with the proposed research notes of Gideon Freund. We use the integer path argument in *Cubes* [10], the recursion and product inequality in *Boxes* [11], and the rotating height description in *Width* [12]. In particular [12] already counts three pairs of common difference, restricts the transition inside a pair of groups, and uses carries of one direction in a cube count. The revised four types are from *Calendar* [13]. For the distinct odd-state question, *Excursions* [14] gives limiting exponents at most $0.499999$ with upper fractions $69/10^6$ and $6.7/10^6$ at $F=45/8$ and $141/25$, respectively. The calculation in these notes does not reach $5.65$ with the same local inputs, as Freund checks in [15] (§4).

We implement a suggestion of [15] by retaining the height restriction across a particular pair of adjacent types with different precisions. We count how many vertices of a lower box impose the smaller upper alphabet. Separately, instead of forgetting the three carries after every congruence, we weight the next count by their range. Combining the two estimates at the change of precision gives the last two rows of Theorem 1. Proposition 4 shows that the original four separate alphabets in (18) cannot attain the required exponent at either of the last two ratios, even allowing any finite number of insertions and any common choice of their origin counts. For Theorem 2 the same range estimate works with a different alphabet, without any high-dimensional box enumeration.

In the short-window problem, an alternating split into triples occurs in [16] (Appendix D). In closely related work, Plasma AI [17] treats $\lceil1.51\log_3 V\rceil$ odd states, a band $[X,16X/3]$ with $0<X\le V$ and up to one miss per 4000 places on average. The first in-band state belongs to a common set of size $O(V^{0.497})$. That proof already uses positive weights for three pairs of equal difference. It proceeds from right to left by division by powers of three and requires equality over the integers. Here we proceed from left to right by division by powers of two, use weights depending only on the span, and allow all terminal carries. The observation in Theorem 2 uses shortcut dates and allows arbitrarily high locations of the starting interval.

For clarity we include the arithmetic and counting arguments that we use from these notes. The accompanying calculations check finite sets of local words and inequalities. No part of the proof infers an asymptotic assertion from testing an initial segment of trajectories.

## 2. A weighted estimate for three displacements

For a finite indexed family of integers $U$, put

$$
 R_U(x)=\#\{(u,u')\in U^2:u-u'=x\},\quad
 D_U(y)=\sum_{x\equiv y\bmod n}R_U(x),\quad
 E_n(U)=\sum_{y\bmod n}D_U(y)^3.
 \tag{2}
$$

Pairs are ordered, and coincidences are included. For the moment a letter consists of an integer alphabet $U$, a binary modulus $n$ and an odd multiplier $t$. On appending the letter, a partial value $X$ changes to $tX+m u$ and its modulus changes from $m$ to $mn$. Start at $X=0,m=1$. In applications $n$ is a power of two and $t$ a power of three.

**Concatenation.** For two independent strings $A,B$ of moduli $m,n$ and total multiplier $t$ on $B$,

$$
 E_{mn}(t A+m B)\le E_m(A)E_n(B).
 \tag{3}
$$

Indeed equality of three differences modulo $mn$ first forces their three differences from $A$ to agree modulo $m$, by oddness. The remaining condition is equality of three independently translated differences from $B$ modulo $n$. The number of choices for it is bounded by $\sum D_B^3$ by Hölder. Translations here and below can be different on the different copies. This proves (3), with the left side using all representations. It also explains how to start a new group at zero carry when proving an upper bound.

### A transition inequality

Suppose the accumulated three displacements agree modulo $m$. Subtract a common value and divide by $m$. After permutation and translation they have integer coordinates $(0,k,s)$ with $0\le k\le s$. The **span** $s$ is their range. For three new displacements $x,y,z$ from $R=R_U$, keep the choice if

$$
 x\equiv y+tk\equiv z+ts\pmod n,\qquad
 s'=\frac{\max(x,y+tk,z+ts)-\min(x,y+tk,z+ts)}n .
 \tag{4}
$$

This is necessary and sufficient for agreement at the new precision and gives the next span. The multiplicity is $R(x)R(y)R(z)$. In particular, for $m_U=\max U-\min U$,

$$
 |ns'-ts|\le 2m_U.
 \tag{5}
$$

For a positive weight $W$ on the input span and $W'$ on the output span we will certify

$$
  \sum_{\text{choices in (4)}} R(x)R(y)R(z)W'(s')
      \le \Lambda_U W(s).
 \tag{6}
$$

Every single-letter check covers $0\le k\le s\le1500$. For the joint estimate on two letters in Section 5.4 both the input and the intermediate spans must lie in this range. If spans stay in the checked range, successive use of (6) bounds the total final weight by $W(0)\prod \Lambda_U$. We start and finish each group with

$$
 W(0)=100,\qquad
 W(s)=\begin{cases}33&256\mid s,\\25&256\nmid s\end{cases}
 \quad(s>0).
 \tag{7}
$$

As $W\ge25$, the energy of a group is at most $4\prod\Lambda_U$, including every possible final carry.

### Reduction to one-dimensional correlations

For $X=D_U$ in the cyclic group or $X=R_U$ on the integers write

$$
 P_X(h)=\sum_v X(v)^2 X(v+th).
$$

Let $L_X(k,s)$ be half the sum of the smallest two, counted with multiplicity, among $P_X(k),P_X(s-k),P_X(s)$. The unweighted mass in (4) is at most $L_D$, and the mass with $s'=0$ is at most $L_R$. Indeed these two masses are respectively sums of products of three translates of $D$ and of $R$. Keep any one factor and bound the product of the other two by half the sum of their squares. Both difference laws are even. Choosing the retained factor selects any two of the three pairwise distances.

If $W'(0)=100$ and $0\le b\le100$ bounds $W'(j)$ at all positive integers $j$ with $|nj-ts|\le2m_U$, a sufficient test for (6) is therefore

$$
 b L_D(k,s)+(100-b)L_R(k,s)\le W(s)\Lambda_U.
 \tag{8}
$$

With $W'=W$ take $b=33$ if that interval contains a positive multiple of 256 and $b=25$ otherwise. The small additional rules at a change of precision are given in Section 5.

## 3. Six pieces in a short window

We prove Theorem 2 first. In a binary word of length $l$ with ones at $0\le r_1<\dots<r_u<l$, define

$$
 F_{\rm word}=\sum_{j=1}^u 2^{r_j}3^{u-j}.
$$

On this parity word the endpoint from $x$ is $(3^u x+F_{\rm word})/2^l$. Concatenating a second word of length $l'$ and count $u'$ changes its numerator offset to $3^{u'}F_{\rm word}+2^l F_{\rm second}$. At a fixed count the offsets are distinct modulo $2^l$. Indeed a parity word specifies the input class $-3^{-u}F_{\rm word}$, and all words occur, since the two lifts of a length-$j$ input class have images of opposite parity at date $j$.

### 3.1. The rotation and its three return words

Put $w=\log_3(14/5)$, so $B=3^{1+w}$. For a phase $\phi$ use

$$
 H_i=\lfloor ia+\phi\rfloor,\quad f_i=\{ia+\phi\},\quad z_i=H_i-H_{i-1}.
$$

Avoid rotation endpoints. Call a clock $i$ forced if $f_i>w$. An atom comprises the steps between consecutive forced clocks. Allow an integer $d_i\in\{0,1\}$ at each clock, with $d_i=0$ at forced clocks, subject to

$$
 b_i=z_i+d_{i-1}-d_i\in\{0,1\}.
 \tag{9}
$$

The alphabet $U$ consists of the offsets of the resulting words $b_i$ of one atom, with parameters $n=2^l,t=3^u$ for the length and number of ones. The latter equals the sum of the $z_i$ on the atom. We keep no intermediate endpoint restriction at a clock that is not forced.

Write $\xi=1-w$, $\alpha=8a-5$, $\beta=7-11a$. We have $0<\alpha<\beta<\xi<\alpha+\beta$. The following are the three possibilities. Frequency is per shortcut step, and the first column gives $x=1-f_i$ at the initial forced clock.

| $x$ | String of $z$'s | Frequency | $\#U$ | $m_U$ | $P_D(0)$ | $P_R(0)$ |
|---|---|---|---:|---:|---:|---:|
| $(\alpha,\xi)$ | $11011010$ | $\xi-\alpha$ | 30 | 523 | 64962 | 45198 |
| $(0,\xi-\beta)$ | $11011011010$ | $\xi-\beta$ | 112 | 6371 | 4122796 | 2837596 |
| $(\xi-\beta,\alpha)$ | $1101101101011011010$ | $\alpha+\beta-\xi$ | 4141 | 2868089 | 393430629613 | 261894856117 |

Indeed for $1\le j<19$ only at $8,11$ is $\{ja\}$ within $\xi$ of zero on the circle. The phase coordinate $x$ changes by $-\alpha$ at 8, by $\beta$ at 11, and by $\beta-\alpha$ at 19, modulo one. This gives the first returns above. The strings follow by differencing the floors, constant within each cell. The only possible wrap changes up to the return are at the displayed boundaries. These comparisons use $0.63092975<a<0.63092976$ and $0.93719998<w<0.93719999$. Frequencies follow from uniform equidistribution of the irrational rotation. Uniformity in the initial phase follows, for example, from the geometric sum for each nonzero Fourier mode and continuous upper and lower approximations to interval indicators.

For each row (8) holds with $W'=W$ and

$$
 \Lambda_U=(P_D(0)+3P_R(0))/4 .
 \tag{10}
$$

Section 8 specifies the exact calculation. We can take groups of up to 120 consecutive atoms in (6). In fact $2m_U/n<11$ in each row. The product of $t/n$ over any consecutive list is $3^{f_{\rm start}-f_{\rm end}}<15/14$ because both endpoints are forced. By (5) the span starting from zero never exceeds $120\cdot11\cdot15/14<1500$.

The three values of $\log\Lambda_U-2l$ exceed $-1$ and are bounded above in table order by $-0.386,-0.409,0.101$. The product bound (3), in groups of 120 with one possible shorter group, has limiting log cost per step at most

$$
 2-0.386(\xi-\alpha)-0.409(\xi-\beta)
       +0.101(\alpha+\beta-\xi)+2\xi/120 < c=1.9984 .
 \tag{11}
$$

We will apply frequencies only to full strings of atoms before charging for broken ones.

### 3.2. Records for the missing clocks

Write $x_i=T^i x_0$, $b_i=x_{i-1}\bmod 2$ and $p_i=\sum_{j=1}^i b_j$. For a trajectory in (1),

$$
 \log_3(x_i/g)=\log_3(x_0/g)+p_i-ia+\epsilon_i,\qquad
 \epsilon_i=\sum_{j\le i:\ b_j=1}\log_3(1+1/(3x_{j-1})).
$$

All $x_i\ge g2^{-\rho N}$ by comparison with the last date in the band, and $g\ge G/B$. Let $\eta=G^{-1}+BN2^{\rho N}/(3G\ln3)=o(1)$. Choose $\phi$ strictly between $1+w-\log_3(x_0/g)$ and that value plus $G^{-1}$, avoiding exact hits on $0,w,w+\eta$ by the rotation. At any in-band clock

$$
 ia+\phi-1-w-\eta\le p_i\le ia+\phi .
 \tag{12}
$$

Set $d_i=H_i-p_i$ on the entire word. Mark a clock exactly when its $d_i$ is outside the allowed set in (9). By (12) every mark is either a miss in (1) or has $w<f_i<w+\eta$. The latter contribute $o(N)$ uniformly, by bounding the interval by a fixed small interval and then shrinking it. Thus the number $h$ of marks is at most $\rho N+o(N)$.

There are $O(N)$ patterns of all the $H_i$ and forced clocks, by partitioning the bounded phase range at preimages of $0,w$. Record a pattern, the marks and the actual $d_i$ at each mark. Given the mark locations, these integers cost at most one bit per mark. At zero the value is already known. After a marked clock the next $d_i$ has at most two possibilities. After an unmarked one it belongs to $\{z_i-1,z_i,z_i+1\}$, which always contains the allowed value zero, and a marked clock excludes zero. Thus the position masks cost at most $N H_2(\rho)+o(N)$ bits, in addition to $h$ bits for their values and $O(\log N)$ for the pattern. Here $H_2(r)=-r\log r-(1-r)\log(1-r)$ and the usual binomial bound follows by weighting terms with $r^k(1-r)^{N-k}$.

Two features of this record will matter. At every forced clock the count $p_i$ is fixed, even if the clock was marked. Also a step with **both** endpoints marked has fixed $p_i$ and $b_i$.

### 3.3. Removing the fixed steps and counting bad atoms

Use the source congruence, with odd denominators inverted modulo $2^N$,

$$
 x_0\equiv-\sum_{i=1}^N 2^{i-1}3^{-p_i} b_i\pmod{2^N}.
 \tag{13}
$$

Drop the terms with both endpoints marked, which amounts to one translation per record. For every remaining step $H_i-2\le p_i\le H_i+1$, using the unmarked endpoint. On a piece $(s,e]$ with forced endpoints, set $l=e-s$, $\nu=H_e+1$ and

$$
 F^*=\sum_{\substack{s<i\le e\\\text{step retained}}}
                 2^{i-s-1}3^{\nu-p_i} b_i.
$$

This is an integer with $0\le F^*\ll N2^l$ because $\nu-p_i\le a(e-i)+O(1)$. Its contribution to (13) is $-2^s3^{-\nu}F^*$. The bound holds even on a long consecutive run of misses.

Modulo $2^l$ the new offset equals $3^{\nu-p_e}F_{\rm word}$ plus a fixed translation from the dropped terms. The multiplier is a common unit, with negative powers interpreted by inversion. Thus the **ordinary integer** third moment of differences of $F^*$ is bounded by the modular energy of the original word offsets. We can estimate that energy by concatenation since the total odd count on every atom is fixed.

An atom is bad if it touches a mark, including at an endpoint. For a bad atom of length $l$ the number of possible words is at most $\varphi^l$ with $\varphi=(1+\sqrt5)/2$. Indeed at each clock the state set for $d_i$ is a singleton or $\{0,1\}$, with singleton endpoints. Between two doubletons (9) gives a triangular zero-one matrix with three ones and Euclidean operator norm $\varphi$. A singleton at either side gives norm at most $\sqrt2$. The entries count transitions since the two states determine the bit. Multiply these norms. Now the offsets are distinct modulo $2^l$, so the energy of $m$ words is at most $m^4$ by $\max D\le m$ and $\sum D=m^2$. Hence the bad-atom cost in bits is at most $2.8l$, using $\varphi^{10}=55\varphi+34<128$.

Across six disjoint consecutive pieces, $h$ marks hit at most $2h$ atoms of total length at most $38h$. The bad atoms form at most $h$ runs before cutting, as each mark hits consecutive atoms. Thus there are at most $h+6$ runs of good atoms in the pieces. Partition each run in groups of 120, paying two bits per group. Relative to the product of (10) over the entire list with two bits per 120 atoms, the increase is at most

$$
 0.8\cdot38h+2h+2(h+6).
 \tag{14}
$$

Here the first two terms use $\log\Lambda_U>2l-1$ for each replaced atom. With $l_i$ the lengths of the six pieces and $E_i$ the ordinary third moment for their respective $F^*$ families, (11) and (14) give

$$
 \sum_{i=1}^6\log E_i\le c\sum_{i=1}^6 l_i+34.4h+o(N).
 \tag{15}
$$

This uses uniform frequencies on the unbroken list, so it does not assume equidistribution within the individual good runs. Empty families may simply be discarded.

### 3.4. Arithmetic separation and alternating triples

We give the separation step, following [6] and the alternating triples in Avitia [16] (Appendix D). See also [17] (§§3–4), which separates two alternating collections of three groups and uses the same projection principle. Here each of the six groups is one contiguous piece. We use this consequence of [7] (Theorem 2.3). For a bounded number of nonzero integers $X_i=2^{u_i}3^{v_i}Z_i$ with nonnegative integer exponents, nondecreasing $u_i$, nonzero integer $Z_i$, and $|X_i|\le 2^{O(N)}$,

$$
 \nu_2\Big(\sum_i X_i\Big)
 \le \max_i \left(u_i+\sum_{j\ge i}\log|Z_j|\right)+o(N)
 \quad\text{if }\sum_i X_i\ne0 .
 \tag{16}
$$

Indeed, suppose there is a violation by $\delta N$ on a sequence for fixed $\delta>0$. Use coordinate forms at infinity and at three, replacing the first coordinate at two by the sum. The product of the evaluated absolute values is at most $2^{u_1-\nu_2(\sum X_i)}\prod |Z_i|\le2^{-\delta N}$. This is below a fixed negative power of the maximum size, after decreasing the exponent if needed. A fixed rational linear relation holds on a subsequence by the Subspace Theorem. Eliminate one coordinate in the sum and clear fixed denominators. The remaining terms have fixed integer multipliers, omitting zeros. The right side budget grows by at most $O(1)$ since the active indices form a subsequence and each $\log|Z_i|\ge0$. The valuation changes by $O(1)$. Induction on the number of coordinates contradicts the immediate one-term case.

Put $\sigma=10^{-6}$, $p=\lfloor N/(6+\sigma)\rfloor$ and $r=(1-\sigma)p$. Move the following seven cuts to the first forced clocks at or after them,

$$
 5\sigma p+jr,\qquad 0\le j\le6 .
$$

They move by $O(1)$ by Section 3.1 and lie within the observation window for large $G$. Fix the exterior bits at cost $7\sigma p+O(1)$ bits. On piece $i$ write $u_i$ for its starting date, $e_i$ for its end, $\nu_i=H_{e_i}+1$ and $F_i=F^*$. We may sum independently over the six families at fixed records, keeping the conditions within each piece. From (13) the sum of the six fractions

$$
 \frac{b_i^*}{2^{N-u_i}},\qquad
 b_i^*=[-3^{-\nu_i}F_i]_{2^{N-u_i}}
$$

must lie modulo one in a translated arc of length $G/2^N\le2^{-2p}$. Brackets take the least nonnegative residue. Distinct starts in $J$ give distinct residues modulo $2^N$ for large $G$. Rounding each fraction down on the grid of mesh $2^{-2p}$ leaves at most seven possible sums of bin indices modulo $2^{2p}$. To see this, multiply by $2^N$ and put $t=2^{N-2p}$. If $a_*$ is the ceiling of the translated lower endpoint in these units, every lifted sum has the form $tL+R$ with

$$
 a_*\le tL+R\le a_*+t,\qquad 0\le R<6t .
$$

Here $L$ differs from the bin sum by a multiple of $2^{2p}$. Thus $\lfloor a_*/t\rfloor-5\le L\le\lfloor a_*/t\rfloor+1$. This also covers an individual denominator smaller than the grid size.

For a fixed sum, split into the triples $(1,3,5)$ and $(2,4,6)$. Cauchy–Schwarz bounds the number of choices by the product of square roots of the two counts of equal triple sums. In one such collision let $Y_i$ be the difference of the two $F_i$'s. Then

$$
 \sum_i 2^{u_i}(b_i^*-b_i^{*\prime})\equiv A\pmod {2^N},
 \qquad |A|\le 3\cdot2^{N-2p}.
$$

This follows by undoing the floors in the triple. Compare two collisions with one $Y$ fixed. For the remaining indices $i<j$ let $Z_i,Z_j$ denote the changes in their differences. The common term cancels in the modular sum, even if its index is greater than $j$. Multiplication by $-3^{\nu_j}$ gives

$$
 2^{u_i}3^{\nu_j-\nu_i} Z_i+2^{u_j} Z_j-3^{\nu_j}A'\equiv0\pmod{2^N},
 \qquad |A'|\le6\cdot2^{N-2p}.
 \tag{17}
$$

Here $|Z_i|,|Z_j|\ll N2^r$. The three budgets in (16) are at most $N-2p+2r$, $u_i+2r$, $u_j+r$, up to $O(\log N)$. Since $i\le4$ and $j\le6$, the last two are at most $5p+O(1)$ and $(6-\sigma)p+O(1)$ respectively. All are less than $N$ by linear margins. Omitting any zero terms, (16) makes (17) an equality.

It follows first that $3^{\nu_j-\nu_i}\mid Z_j$. But $\gamma(\nu_j-\nu_i)\ge2r-O(1)$, so $Z_j=0$. Next $3^{\nu_i}\mid Z_i$ and $\gamma\nu_i\ge(1+4\sigma)p-O(1)$, so $Z_i=0$. Thus every single coordinate projection of a feasible triple of differences is injective. This uses the arithmetic of the positions of the pieces.

Let $R_i$ be the integer difference counts for $F_i$. Summing $\prod_i R_i(Y_i)$ over the feasible difference triples and applying Hölder now bounds each triple collision count by $\prod_i E_i^{1/3}$ for its three indices. Taking square roots gives $\prod_{i=1}^6 E_i^{1/6}$ for each fixed bin sum. Summing over the at most seven residues costs fewer than three further bits.

Finally use (15), the records and the exterior bits. Per mark, in addition to the position mask the cost is at most $1+34.4/6<6.75$ bits. Since $H_2(\rho)\le\rho\log(\mathrm e/\rho)<18.1\rho$, the exponent of $G$ is at most

$$
 \frac32\left(\frac{c(1-\sigma)+7\sigma}{6+\sigma}
                    +24.85\rho\right)+o(1)
 <0.49998
$$

for large $G$. This proves Theorem 2.

## 4. Integer paths and the box estimate

We turn to the odd-state assertion in Theorem 1. For a finite nonempty set $U$ in an abelian group, let $B_{r,s}(U)$ count ordered $s$ origins $x_i$ and $r$ directions $b_j$ with

$$
 x_i+\omega\cdot b\in U\qquad
 (1\le i\le s,\quad \omega\in\{0,1\}^r).
$$

Include coincidences, in particular zero directions. Write $B_{0,1}(U)=\#U$. In a cyclic group $B_{1,3}(U)=E_n(U)$ when the representatives are distinct. With two origins $B_{r,2}$ is the ordinary $(r+1)$-cube count, the last direction being the difference of the origins.

**Mixed box inequality** [11] (§3). In a finite group the count with a different allowed set at each vertex is at most the geometric mean of the counts obtained by using one of the sets everywhere, one factor per vertex. To prove this, average the product of the indicators on the array

$$
 y_i+\sum_j z_{j,\omega_j}
$$

with independent uniform inputs. This gives the uniform law of origins and directions by taking $b_j=z_{j,1}-z_{j,0}$ and $x_i=y_i+\sum_j z_{j,0}$. For any one of the $r+1$ axes, conditional on the other variables, the average is the product of the separate averages along its slices. Apply Hölder over the other variables, with exponent the number of slices, to replace the array by copies of each individual slice and take their geometric mean. Repeating along every axis proves the bound after cancelling the common normalization. In particular translating any vertex set, or multiplying it by a unit, leaves its homogeneous factor unchanged. The integer version follows by reduction modulo a sufficiently large integer, since box membership of the vertices is expressed by fixed linear equalities among their entries.

### 4.1. The integer path bound

Here is the form of [10] (§§1–2) and [11] (§1) needed below. Start with $P(U)=\log\#U$. Given a current expression $P=\alpha_0\log\#U+\sum b_{r,s}\log B_{r,s}(U)$, an insertion of $s_0\ge2$ gives $P'$ by

$$
\begin{aligned}
 \tau &=\alpha_0/s_0+\sum b_{r,s},\\
 R(U)&=(\alpha_0/s_0)\log B_{1,s_0}(U)
                          +\sum b_{r,s}\log B_{r+1,s}(U),\\
 2P'(U)&=(1-\tau)\log\#U+R(U).
\end{aligned}
\tag{18}
$$

All coefficients are nonnegative and $0<\tau<1$, since after one insertion the new coefficients sum to $1/2$. For $U[d]=\{x\in U:x-d\in U\}$ one has

$$
 \sum_{d:U[d]\ne\varnothing}2^{P(U[d])/\tau}\le 2^{R(U)/\tau}.
 \tag{19}
$$

Indeed $\sum_d(\#U[d])^{s_0}=B_{1,s_0}(U)$ and $\sum_d B_{r,s}(U[d])=B_{r+1,s}(U)$. Use Hölder with the coefficients of $R$ divided by $\tau$.

**Lemma 3.** Fix a finite sequence of insertions, a constant $C$ and $\epsilon_0>0$. For all sufficiently large fixed integers $L$ let $H=LN$, $K=\lceil\sqrt N\rceil$. Consider $m$ paths with pairwise distinct integer states across the paths at every given date, including both endpoints, satisfying

$$
 |X_i|\le C3^N,\qquad 2^{a_i}X_{i+1}=3X_i+d_i,\qquad |d_i|\le C,
 \qquad a_i\in\{1,2\}.
$$

The exponents are common and their sum $A_{s:t}$ over $[s,t)$ differs from $\gamma(t-s)$ by at most $C$ on every interval. Partition the $H$ departures into blocks of length at most $K$, with $O(l/K+1)$ blocks meeting any interval of length $l$. Prescribe a finite alphabet $U_D$ of possible integer offsets $2^{A_{s:t}}X_t-3^{t-s}X_s$ on each block $D=[s,t)$, with $\log\#U_D=O(t-s)$. Then, with the final $P$,

$$
 \frac{\log m}{N}\le\frac{1}{H}\sum_D P(U_D)+\epsilon_0+o(1).
 \tag{20}
$$

The constants in the hypotheses are fixed before choosing $L$. We give the arithmetic induction in Appendix A. Neither the number of insertions nor $L$ grows with $N$.

### 4.2. Rounding the odd-state paths

Fix a row $(F,\lambda)$ of Theorem 1, $\delta=10^{-7}$ and $\epsilon_0=10^{-6}$. Suppose on an unbounded sequence $M\to\infty$ that $k\ge M^{0.49997}$ distinct successive odd states at least $M$ have fraction at most $\lambda+\delta$ above $FM$. Call such high states exceptional and all others low. Take $N=\lceil\log_3 M\rceil$, and use the time $H$ of Lemma 3. Scan the segment from left to right. Skip single high starts, and at a low start take a full window of $H$ departures with its endpoint, moving ahead by $H$. At most $H$ positions at the end are lost. The skipped states and windows with high fraction greater than $\lambda+2\delta$ each have at least that high fraction. Hence the other windows cover at least $\delta k/(\lambda+2\delta)-O(H)$ positions. We have $\gg k/H$ windows starting low, with at most $(\lambda+2\delta)H$ high departures.

We detail the reduction of [14] to Lemma 3, since it permits arbitrarily high excursions. On each window put

$$
 \log(y_i/M)=h_i+\theta_i,\quad h_i\in\mathbb Z_{\ge0},\quad 0\le\theta_i<1,
 \quad a_i=\lfloor\theta_i+\gamma+\log(1+1/(3y_i))\rfloor.
$$

Thus $a_i\in\{1,2\}$ for large $M$, $g_i=a_i+h_i-h_{i+1}$, and $\theta_i$ follows rotation by $\gamma$ up to total circular error $O(H/M)$. In particular $|A_{s:t}-\gamma(t-s)|\le2$. The real states $Y_i=2^{2-h_i}y_i\in[4M,8M)$ satisfy

$$
 2^{a_i}Y_{i+1}=3Y_i+2^{2-h_i}.
$$

Let $v=\log(F/4)$. The cap $C_i$ is 2 if $\theta_i\le v$ and 1 otherwise. A state is high precisely when $h_i>C_i$. Bin the initial phase into $H$ equal arcs and use the exact rotation from a representative. Fix the sequence of actual $a_i,C_i$. This costs $o(N)$ bits in addition to the phase bin since ambiguous dates lie within $1/H+O(H/M)$ of finitely many circular cuts and have uniform count $o(H)$. Throughout, fixing data means taking a largest class of the windows.

Take $X_i=\lfloor Y_i\rfloor$. Then $|2^{a_i}X_{i+1}-3X_i|\le8$ and the low starts have distinct integral $X_0=Y_0$, since their odd parts recover $y_0$. The bounded digits and discrepancy give $X_i=3^i2^{-A_{0:i}}X_0+O(H+1)$ with leading factor at least $1/4$. Retaining starts with $X_0$ spaced by a sufficiently large constant times $H+1$ costs $O(\log H)$ bits and makes the integer states distinct at every date. Equivalently fix $h_0$ and the residue of $y_0$ modulo $QH$ for a sufficiently large fixed integer $Q$.

Use the following partition from [14]. At a low cut $s$, if possible choose the farthest low date in $(s,\min(s+K,H)]$ as the next cut, making a good block. If none is present, subdivide the gap to the next low date or to $H$ into blocks of $K$ and a possible shorter block, all called bad. Consecutive good blocks have combined length greater than $K$, and each nonterminal bad gap is longer than $K$. Thus the block count condition in Lemma 3 holds. Fix this partition, the block designations and the number $m_D$ of high departures in each good block. This costs $O((H/K+1)\log H)=o(N)$ bits. If the bad blocks have total length $\beta_0 H$, at most one departure per bad gap is low. Consequently

$$
 \sum_{D\ {\rm good}}m_D\le(\lambda+2\delta-\beta_0)H+o(N).
 \tag{21}
$$

The offset set of a bad block of length $l$ has size $O((l+1)3^l)$ by the bounded digits and discrepancy. Thus its log size is at most $\gamma l+O(\log(K+1))$. Since $B_{r,s}(U)\le(\#U)^{r+s}$ by choosing all origins and the first origin's immediate neighbors, (18) gives $P(U)\le\log\#U$ by induction. We can charge all bad blocks $\beta_0\gamma H+o(N)$.

### 4.3. Exceptional heights as translations

On a good block $D=[s,t)$ let $\bar h_i=\min(h_i,C_i)$ and $r_i=h_i-\bar h_i$. We follow the clipping argument of [14]. Since $g_i\ge1$,

$$
 \bar h_{i+1}\le\bar h_i+a_i-1,\qquad
 r_{i+1}\le r_i+D_i,\qquad D_i=a_i-1+C_i-C_{i+1}\in\{0,1\}.
 \tag{22}
$$

In fact $a_i=1$ implies $C_i=2$, while at $a_i=2$ the phase decreases, so that $C_{i+1}\ge C_i$. These facts give the claim for $D_i$, the transition inequality for the caps and then (22) by taking minima and positive parts. The number of ones in the $D_i$ on any interval of $l$ dates is $(\gamma-1)l+O(1)$ by telescoping.

Here is a direct weighted count of residual words. Write $S=\sum_{i=s}^{t-1}D_i$. Keep $r_s=0$, allow all transitions $0\le r_{i+1}\le r_i+D_i$, and temporarily allow any terminal height. For $0<z<1$ put $C=(1-z)^{-1}$. Since $z C^j=C^j-C^{j-1}$,

$$
 \sum_{j=0}^{r+D} z^{\mathbf 1_{\{j>0\}}} C^j=C^{r+D}.
$$

Iterating gives the exact identity

$$
 \sum_{\text{allowed residual words}}
 z^{\#\{i:s<i\le t,\ r_i>0\}} C^{r_t}=C^S.
$$

For the words of interest $r_s=r_t=0$, so the count in the exponent is precisely $m_D$, the number of high departures. Their number $R_D$ is at most $z^{-m_D}(1-z)^{-S}$. To compare directly with the excursion allowance of [14] we use its weaker majorant for $0<z<1/4$,

$$
 R_D\le z^{-m_D}
        \left(1+\frac{z}{1-4z}\right)^{(\gamma-1)(t-s)+O(1)}.
 \tag{23}
$$

This follows from $C=1+z/(1-z)$ and the count of ones after (22).

Since both boundary states $Y_s,Y_t$ are integers, the true offset of the rounded path is

$$
 2^{A_{s:t}}X_t-3^{t-s}X_s
     =\sum_{i=s}^{t-1}3^{t-1-i}2^{A_{s:i}}2^{2-\bar h_i}+b_D(r).
 \tag{24}
$$

For every changed term $\bar h_i=C_i$, so the correction depends only on the residual word and the fixed data. It is integral for every realized residual by subtraction in (24). If $U_D^\circ$ contains the possible unshifted sums, $U_D$ can be taken in a union of $R_D$ translates. Applying the mixed box inequality after assigning a translate to each vertex gives

$$
 B_{r,s'}(U_D)\le R_D^{s'2^r} B_{r,s'}(U_D^\circ).
 \tag{25}
$$

The residual choices enter per block in (20). Fixing all of them at the outset instead would charge for a window of length $LN$ before the averaging in (20).

## 5. Retaining a height across a change of precision

### 5.1. The four types

We use the four types of Freund [13] and verify their range for the ratios in Theorem 1. To keep $a=1/\gamma$ distinct from the phase constants, write

$$
 u=2-\gamma,\qquad b=2\gamma-3,\qquad
 \alpha=u-2b,\qquad e=v-u-\alpha,\qquad v=\log(F/4).
$$

In every row $u<v<1-u$ and $0<e<b-2\alpha<\alpha$. Consider first the reference rotation $\theta\mapsto\{\theta+\gamma\}$, ignoring exact hits on partition boundaries. In the notation below a letter specifies the exponent and the cap at the current departure. Write $S_j$ for $(2,j)$ and $P$ for the two letters $(1,2),(2,1)$.

At phase $u+x$ with $0\le x<b$ one $S$ leads to phase $x$. Starting below $u$, a pair $P$ increases the phase by $b$ and its second phase is at least $1-u$. Return to $[u,u+b)$ thus takes $SP^3$ for $x<\alpha$ and $SP^2$ otherwise. The new coordinate is $x-\alpha\bmod b$. This lists successive returns, with bounded end fragments because the irrational rotation visits the open starting interval with bounded gaps. Each seven-date group has a five-date predecessor since $2\alpha<b$. Join each such group to that predecessor. The cap at an $S$ is 2 for $x<\alpha+e$ and 1 for $x>\alpha+e$. We obtain the following list. Frequencies are per odd departure, by uniform equidistribution.

| Type | Starting $x$ | Word | Next starting cap | Frequency |
|---|---|---|---:|---:|
| I | $[2\alpha+e,b)$ | $S_1P^2$ | 1 | $b-2\alpha-e$ |
| II | $[2\alpha,2\alpha+e)$ | $S_1P^2$ | 2 | $e$ |
| III | $[\alpha+e,2\alpha)$ | $S_1P^2S_2P^3$ | 1 | $\alpha-e$ |
| IV | $[\alpha,\alpha+e)$ | $S_2P^2S_2P^3$ | 1 | $e$ |

A joined group ends at $x-2\alpha+b\ge b-\alpha>\alpha+e$. A single group ends at $x-\alpha$. In particular **II is always followed by IV, and IV is always preceded by II** away from end fragments.

Use this nominal partition on the whole window. Within good blocks fix the clipped heights of any end fragments, any types cut by block boundaries and any types meeting an ambiguous date for the finitely many phase cuts, including the cuts for the type partition. Include the partner of any affected II or IV. The total number of dates so fixed is $o(N)$, by Section 4.2, the bound on the number of blocks and the bounded lengths of types. This operation costs $o(N)$ bits. On the remaining complete types all exponents and caps agree with the nominal ones. Use every permitted internal clipped word from (22), imposing also the transition from II to IV, and relax the other transitions between types. This defines $U_D^\circ$ after adding the fixed terms.

### 5.2. Binary cuts and their lifts

On a type $T=[p,q)$ put $c_p=2-C_p$, $c_q=2-C_q$ using the nominal caps, including the next starting cap in the table. Define

$$
 Z_T=\sum_{i=p}^{q-1}3^{q-1-i}2^{A_{p:i}}2^{2-\bar h_i},\quad
 V_T=Z_T/2^{c_p},\quad n_T=2^{A_{p:q}+c_q-c_p},\quad t_T=3^{q-p}.
 \tag{26}
$$

Division is exact since the first summand is divisible by $2^{c_p}$ and later ones by four. The alphabet consists of the integers $V_T$ with all allowed internal heights. Denote its reduction modulo $n_T$ by $U_T$. The local counts, using (2) and Section 2, are

| Type | $n_T$ | $\#U_T$ | $m_T$ | $P_D(0)$ | $P_R(0)$ |
|---|---:|---:|---:|---:|---:|
| I | $2^8$ | 30 | 523 | 64962 | 45198 |
| II | $2^7$ | 30 | 523 | 103860 | 45198 |
| III | $2^{19}$ | 4141 | 2868089 | 393430629613 | 261894856117 |
| IV | $2^{20}$ | 6766 | 5913325 | 1945642324990 | 1291952350870 |

In this table $m_T$ is the range of the integer alphabet. Reduction is injective on the words. One can check it by enumeration, or note that $A_{p:i}+2-\bar h_i$ increases by at least one each step. At the first differing height the smaller exponent of two gives the exact valuation of the difference of the two sums. It is strictly less than $A_{p:q}+c_q$ since even the larger exponent is at most $A_{p:q}$, using the final step of exponent 2.

Here is the reason for using these moduli in a box count. Successive types use binary starting positions $A_{s:p}+c_p$ in (24), whose differences are precisely $\log n_T$. For a consecutive group of types the unshifted contribution, after division by its initial power of two and a common odd power of three from later dates, has the concatenation rule of Section 2 with letters $(V_T,n_T,t_T)$. The modulus of the group is the product of the $n_T$. One intervening fixed departure already contributes at least one bit, enough to absorb an end correction $c_q\le1$ when starting the next group.

For an integer box of unshifted sums choose a representation of each vertex, and subtract the fixed contributions. Reveal groups from earliest to latest. Once earlier words are prescribed, reduce the box relations for the current group by its initial power of two and then modulo its modulus. All later terms vanish. If the resulting equations have a solution, the vertex arrays solving them are a translate of the ordinary box arrays. Indeed each vertex is determined by the origins and the directions read in the first row. Multiplication of the whole alphabet by a common odd unit does not change its homogeneous count. The mixed box inequality now bounds this step by the ordinary box count of the group alphabet. Its residues determine all its words by successive reduction, using (26) and oddness of each later multiplier. Proceed to the next group. This proves a **product upper bound** for the integer box count. It allows different groupings for different moments.

### 5.3. The smaller upper alphabet

Group II and IV together before using the preceding product bound. Write $h$ for the **clipped** height on the final departure of II. Among the 30 words of II, 19 have $h=0$ and 11 have $h=1$. The last exponent is 2. Hence $h=0$ restricts the initial height of IV to at most 1, whereas $h=1$ allows the full cap 2. In the first case the alphabet of IV becomes precisely $2U_{\rm III}$ in $\mathbb Z/2^{20}\mathbb Z$ by (26). Its box counts are those of III, since all origins and all directions of a box in the even subgroup are even.

Put $s_0=1$, $s_1=3$, $s_r=2$ for $r\ge2$, and $B_r(T)=B_{r,s_r}(U_T)$. The joint alphabet of the pair modulo $2^{27}$ consists of

$$
 3^{12}V_{\rm II}+2^7 V_{\rm IV}.
 \tag{27}
$$

For $r=0$ its cardinality is $19\cdot4141+11\cdot6766=153105$. For $r\ge2$ project a box first to the low seven bits. Removing the odd multiplier gives a box in $U_{\rm II}$. Let $N_r(j)$ be the number of these boxes with exactly $j$ of the $v_r=2^r s_r$ vertex occurrences having label $h=1$. Count repeated vertices with multiplicity. After fixing the lower box, the lifts of its origins and directions run freely modulo $2^{20}$ before the upper restrictions are imposed. Each upper vertex has a known translation from the lower choices, including their carries. By the mixed box inequality its completion count is at most $B_r({\rm III})^{1-j/v_r} B_r({\rm IV})^{j/v_r}$. Thus the pair costs at most $B_r({\rm II})B_r({\rm IV})q_r$, where

$$
 \begin{aligned}
 q_0&=\frac{153105}{30\cdot6766},\\
 q_r&=\frac{1}{B_r({\rm II})}
      \sum_j N_r(j)\left(\frac{B_r({\rm III})}{B_r({\rm IV})}\right)^{1-j/v_r}
                 \quad(2\le r\le8).
 \end{aligned}
 \tag{28}
$$

The order of these operations matters. Section 5.2 removes the external translations of the whole pair before we use the unshifted lower histogram. For example $N_2(j)$ at $j=0,\ldots,8$ is

$$
 4705,\ 1008,\ 9096,\ 1296,\ 16234,\ 144,\ 1992,\ 0,\ 665 .
$$

For $r=1$ we use a different estimate and do not multiply by (28).

### 5.4. Carrying three differences through the pair

In the remaining moment $B_1$ use the four multipliers

$$
 (p_{\rm I},p_{\rm II},p_{\rm III},p_{\rm IV})=(0.772,0.570,0.750,0.750),
 \qquad \Lambda_T=p_T B_1(T).
 \tag{29}
$$

For I and III the transition (6) holds from $W$ to $W$. At the cut between II and IV use

$$
 W_{\rm mid}(0),\ldots,W_{\rm mid}(4)=100,50,36,16,15,
 \qquad W_{\rm mid}(j)=14\quad(j\ge5).
$$

For the unrestricted IV transition from $W_{\rm mid}$ to $W$, as for I and III, (8) certifies (6). We prove a joint transition for II followed by IV on inputs reached within a group starting at span zero. The intermediate span after II must also be within the certified range, as verified below. Fix a triple of pairs from II satisfying (4) and write $j$ for the number of its six entries with last height zero. On IV we have two bounds for the total outgoing weight.

* Ignoring the height restrictions gives $\Lambda_{\rm IV}W_{\rm mid}(s')$ with $s'$ the span after II.
* The outgoing weight is at most 100. With the incoming translations fixed, the mixed box inequality bounds the count on IV by $B_1({\rm IV})(B_1({\rm III})/B_1({\rm IV}))^{j/6}$. Thus the total is at most $\Lambda_{\rm IV} L_j$, where the following integer upper bounds follow by taking sixth powers,

$$
 (L_0,L_1,\ldots,L_6)=(134,103,79,61,47,36,28).
 \tag{30}
$$

After extracting $\Lambda_{\rm IV}$, charge each choice of II the smaller of $W_{\rm mid}(s')$ and $L_j$. For input $0\le k\le s\le6$ the largest ratio of this sum to $W(s)B_1({\rm II})$ is $1457951/(25\cdot103860)<0.562$, attained at $s=1$. For $s\ge7$, (5) gives $s'\ge5$, so the cost is at most $14B_1({\rm II})$ by Hölder. Since $W(s)\ge25$, both cases are covered by (29). This proves (6) for the pair with multiplier $\Lambda_{\rm II}\Lambda_{\rm IV}$, without requiring that the two letters be independent.

Within each remaining consecutive stretch take groups of at most 60 types, stopping before splitting II and IV. A nonfinal group then contains 59 or 60 types. For any consecutive sublist the product of the $t_T/n_T$ is less than two. In the nominal rotation its log telescopes to the change in $\theta-c$, which lies in an interval of length one since $c$ is zero below the cap cut $v$ and one above. From the table $2m_T/n_T<12$, so every intermediate span starting at zero is at most $60\cdot 2\cdot12<1500$ by (5). The number of stretches is $o(N)$ since only $o(N)$ types are fixed or cut at block boundaries, and there are $O(H/K+1)$ bad blocks. Hence the cost of the factors 4 from (7) is at most $2/59$ bits per retained type plus $o(N)$ over the whole window. The grouping argument in Section 5.2, now applied to these groups, proves the required estimate for $B_1$.

## 6. Combining the estimates

Make $d$ insertions in (18), first $d-1$ with two origins, then one with three. Write the resulting $P$ as $\sum_{r=0}^d c_r\log B_{r,s_r}$, with $s_r$ as in Section 5.3. These $c_r$ are coefficients, distinct from the end corrections in (26). Equivalently start with the one-entry vector $(1)$. To insert $s$ replace the current vector $(c_0,c_1,\ldots)$ by

$$
 \left(\frac{1-\tau}{2},\frac{c_0}{2s},\frac{c_1}{2},\ldots\right),
 \qquad \tau=\frac{c_0}{s}+\sum_{r>0}c_r .
$$

The log cost of each additional translate choice in (25) has coefficient $\Omega=\sum_{r=0}^d c_r2^r s_r$. Use the groups $J={\rm I},{\rm III},({\rm II},{\rm IV})$ with frequencies $f_J=b-2\alpha-e,\alpha-e,e$, respectively. Define the quantities $L_r(J)$ by

$$
 \begin{aligned}
 L_1(J)&=\sum_{T\in J}\big(\log B_1(T)+\log p_T+2/59\big),\\
 L_r(J)&=\sum_{T\in J}\log B_r(T)
          +\mathbf 1_{\{J=({\rm II},{\rm IV})\}}\log q_r\qquad(r\ne1),\\
 p_F&=\frac1\gamma\sum_J f_J\sum_{r=0}^d c_r L_r(J).
 \end{aligned}
 \tag{31}
$$

In the first line grouping is only for adding the costs: the actual products are over groups of up to 60 types. By Sections 5.2–5.4 the total cost of the unshifted alphabets of the good blocks is at most $\gamma H p_F+o(N)$. Indeed, the available counts of the three groups are bounded above by $H f_J+o(N)$ from the full rotation. The costs after incorporating each correction are positive. For $r=1$ this follows at once from (29) and the table in Section 5.2. For the pair at $r\ne1$, (28) gives at least the contribution obtained using the smaller upper alphabet everywhere. We use these **combined** costs when replacing retained counts by full frequencies.

From (21), (23), (25) and the bad-block estimate, the sum in (20) divided by $H$ is bounded above by

$$
 \gamma p_F+\beta_0\gamma
 +\Omega\left[(\gamma-1)\log\left(1+\frac z{1-4z}\right)
                  -(\lambda+2\delta-\beta_0)\log z\right]+o(1).
$$

The initial scan and all selections leave $m\ge k\,2^{-o(N)}$ paths, including the factor of order $1/H$ from the scan. Also $\log M=\gamma N+O(1)$. In each row below, $1+(\Omega/\gamma)\log z<0$, so we can discard the term in $\beta_0$ after combining its two contributions. Lemma 3 therefore gives

$$
 \frac{\log k}{\log M}\le
 p_F+\frac{\Omega}{\gamma}
  \left[(\gamma-1)\log\left(1+\frac z{1-4z}\right)
                   -(\lambda+2\delta)\log z\right]
       +\frac{\epsilon_0}{\gamma}+o(1).
 \tag{32}
$$

Here are strict upper bounds for $p_F$ and the constant part of (32), including $\delta=10^{-7}$ and $\epsilon_0=10^{-6}$ in the latter.

| $F$ | $d$ | $1/z$ | $\Omega$ | $p_F$ below | (32) below, apart from $o(1)$ |
|---|---:|---:|---:|---:|---:|
| $45/8$ | 6 | 4500 | $35/12$ | 0.496638403 | 0.499669 |
| $141/25$ | 7 | 8000 | $13/4$ | 0.497585399 | 0.499669 |
| $17/3$ | 8 | 50000 | $43/12$ | 0.499462476 | 0.499932 |
| $567/100$ | 8 | 100000 | $43/12$ | 0.499702516 | 0.499918 |

The estimates use rational enclosures as specified in Section 8. Fixing the tolerance precedes the choice of $L$ in Lemma 3, and $L$ is fixed before passing to $M\to\infty$. Thus (32) contradicts $k\ge M^{0.49997}$, completing the distinct-segment assertion.

### 6.1. A limitation of the independent four-type calculation

**Proposition 4.** For $F=17/3$ and $F=567/100$, respectively, the cost $\sum_T f_T P(U_T)/\gamma$ of the four separate cyclic alphabets exceeds $0.501492$ and $0.501863$ at **every finite depth** of (18), with any sequence of integer origin counts common to the four types. Here $f_T$ are the four frequencies of Section 5.1. This is a lower bound on that numerical expression alone, before charging for excursions and without (28) or (29).

Write $L_j(s)=\sum_T f_T\log B_{j,s}(U_T)/\gamma$ in this subsection. Index $s_j$ by the final direction count, in reverse order of insertion, and put $s_0=1$. At depth $d$ write the cost as $\sum_{j=0}^d c_j L_j(s_j)$. Then

$$
 s_j c_j+\sum_{i>j}c_i=w_j=2^{-\min(j+1,d)}
 \qquad (0\le j\le d).
$$

At depth zero the identity reads $c_0=1$. Indeed (18) halves the old identities, shifting the index up by one and changing the old zeroth coefficient to $c_0/(2s)$ at a new insertion of $s$. The new zeroth identity states that all coefficients sum to $1/2$.

For each ratio take the following nine nonnegative numbers $y_j$, and put $y_j=0$ for $j>8$. Each row lists $10^9 y_j$, in order from $j=0$.

```text
636014951 470490777 334486411 239788160 177091898 136815804 110944397 93775130 81786271
636394101 470896644 334821154 240082176 177390806 137153682 111333870 94212358 82260553
```

They satisfy

$$
 L_j(s)\ge s y_j+\sum_{i<j}y_i
 \tag{P}
$$

for $s=1$ at zero and every integer $s\ge2$ at $j>0$. For $1\le j\le8$ check $s=2$ directly, and for $s\ge4$ use $L_j(s)\ge s L_0(1)$ by taking all directions zero. It suffices in the latter case to check $4L_0(1)\ge4y_j+\sum_{i<j}y_i$.

For $s=3$ use $B_{1,3}$ directly. At $2\le j\le8$, on each type put $n=\#U_T$ and $C_i=n^i+j(B_{1,i}-n^i)$ for $i=1,2,3$. These count boxes with at most one nonzero direction. Here $B_{1,1}=n^2$. By Cauchy–Schwarz on the numbers of eligible origins over the remaining direction tuples,

$$
 B_{j,3}\ge C_3+\frac{(B_{j,2}-C_2)^2}{B_{j-1,2}-C_1},
$$

since $B_{j,1}=B_{j-1,2}$. The denominators are positive by the counts of Section 8. These lower bounds suffice for the eight cubic checks. For $j>8$ and $s\ge2$ we have $L_j(s)\ge L_8(2)\ge\sum_{i=0}^8 y_i$ by appending zero directions, repeating origins and using (P) at $j=8$.

Multiplying (P) by $c_j$ and summing gives a lower bound $\sum_{j=0}^{\min(d,8)} w_j y_j$. There are just ten cases, namely $d=0,\ldots,8$ and the common value for $d\ge9$. The minima, both in the last case, are $0.501492400888671875$ and $0.501863958744140625$. The checks of (P) and these sums are included in Section 8.

## 7. From distinct odd states to ordinary cycles

The additional Diophantine input, used in [3] (§8.4) for the reciprocal logarithm ratio, is that for every $\epsilon>0$ there exists $c_\epsilon>0$ with

$$
 \left|\gamma-\frac{A}{k}\right|\ge c_\epsilon k^{-2-\epsilon}
 \qquad(k\ge1,\ A\in\mathbb Z).
 \tag{33}
$$

We spell out the specialization. The theorem in [8], with verification record [9], gives irrationality exponent two for an irrational real in the field generated over the algebraic numbers by the specified iterated integrals on curves. The Laurent polynomial ring over the algebraic numbers is a smooth localization of the one-variable polynomial ring, with differentials free of rank one on $dX$. For $b=2,3$, evaluation at $X=b^t$ on $0\le t\le1$ is smooth on this ring and the endpoints are algebraic. The integral of $X^{-1}dX$ is $\ln b$. Thus the field contains $\ln3/\ln2$, which is irrational by unique factorization. Absorbing finitely many small denominators yields (33), also for unreduced fractions. This argument uses no assertion that the inequality holds at $\epsilon=0$.

In a primitive cycle let $k$ be the number of odd states and $A=\sum_{i=0}^{k-1}g_i$. The odd states are distinct. The shortcut period is $A$ since each odd step includes its first halving. The ordinary period is $A+k$. Multiplying the odd-step equations and cancelling the states gives

$$
 0<\frac Ak-\gamma
    =\frac1k\sum_{i=0}^{k-1}\log\left(1+\frac1{3y_i}\right)
    \le\frac1{3M\ln2}.
 \tag{34}
$$

Taking $\epsilon=10^{-5}$ in (33) gives $k\gg M^{1/(2+10^{-5})}$ and hence $k\ge M^{0.49997}$ for sufficiently large $M$. Each odd $y_i>FM$ supplies a distinct ordinary successor $3y_i+1>3FM$ and a distinct shortcut successor $(3y_i+1)/2>(3F/2)M$. The lower bounds for the two fractions follow by dividing $\lambda+\delta$ by $1+A/k$ and $A/k$, respectively, and using (34) with $\delta>0$. In the third row $12\cdot10^{-6}/(1+\gamma)>1/250000$ and in the fourth $5\cdot10^{-6}/(1+\gamma)>1/600000$. This proves Theorem 1.

The proof concerns sufficiently large minima. It gives no numerical starting point for this range. Both the existence of any further positive cycle and the possibility of an escaping trajectory remain open under these estimates.

## 8. Finite certificates and reproducibility

The supplement contains source files and the four rows of counts. We describe the checks so that they can also be made with other implementations. No orbit search enters the certificates.

### 8.1. Carry estimates

For each of the three strings of Section 3.1 start at $(d,f)=(0,0)$ and at step $i$ try both next states $d'\in\{0,1\}$. When $b=z_i+d-d'$ is a bit, replace $f$ by $3^bf+2^{i-1}b$. Keep only final state zero. On the odd paths use digits 1 and 2 for $S_1,S_2$ and the two letters AB for $P$. Try all initial heights up to the first cap. On a departure with height $h$ and exponent $a$ replace $f$ by $3f+2^{A+2-h}$ where $A$ is the previous exponent sum. Unless at the last departure try all next heights through the minimum of the next cap and $h+a-1$. Apply (26).

The program `carry.cpp` tabulates $R,D$ by all ordered pairs. It checks $\max D=\#U$ and forms $P_R,P_D$ by direct sums at the 1501 shifts $th$, $0\le h\le1500$. For each of the $1127251$ pairs $0\le k\le s\le1500$ it compares the two sides of (8) after clearing denominators, except for II. For II up to span six, sort pairs by their difference modulo 128 and store with each pair its integer difference and the number of final heights zero. For each possible common residue take the Cartesian product of the three corresponding lists from (4) and sum the minima in Section 5.4. For larger spans check the lower bound on $s'$ there.

Here $t\le531441$, $m_U\le5913325$, and the indices and shifted differences fit in signed 32 bits. The raw offsets also fit, for example by summing the contributions in the above recurrence with $h=0$. Each correlation is bounded by $P_D(0)$ by Hölder and reduction. The latter can be summed in signed 64 bits since it is at most $6766^4$. Its largest actual value is $1945642324990$, which still fits after multiplication by $200000$ for the comparisons. The direct sum on II has at most $30^6$ terms of weight at most 100.

### 8.2. Box counts and boundary labels

The file `counts.txt` gives, in type order, the word, next cap, modulus, size, $B_{1,3}$, and $B_{r,2}$ for $1\le r\le8$. These local data also appear in [13]. The program `boxes.cpp` regenerates them, enumerating the heights independently by mixed radix. For one origin let $P_j^*$ count ordered $j$-cubes with all directions nonzero, including $P_0^*=\#U$. Then

$$
 B_{r,2}=\sum_{j=0}^{r+1}\binom{r+1}j P_j^* .
$$

Given $j$ directions with $m$ surviving origins, the number of one-step extensions counted with origins is $m(m-1)$, by choosing the two distinct origins in order. To continue further, for each direction $d$ keep those origins $x$ for which $x+d$ also survives. A singleton cannot extend in a nonzero direction. Two origins can extend twice only when separated by a half-turn.

One may sort the directions and reverse their signs independently. Reversal shifts the origin and preserves all counts. Keep representatives $1\le d\le n/2$ in nondecreasing order. If the $j$th representative ends a run of $t$ copies, multiply the previous multiplicity by $j/t$ and by two unless $d=n/2$. This gives the multinomial count times the number of sign choices. The factorial factors through $j=8$ fit in 64 bits. All sums of cubes are nonnegative and bounded by $6766^{10}<2^{128}$, by the origin and neighbor bound in Section 4.2.

For the lower histogram in (28), start with the residue-to-height table of II. For each directed difference $d$ form the table on surviving origins with new label $h(x)+h(x+d)$ and recurse $r+1$ times, including zero directions. At depth zero count the labels. If a singleton remains one can simply double its label at each remaining step. This produces the counts with repetitions in (28). The program `bounds.py` checks their totals against the box counts.

### 8.3. Scalar estimates and scope of the formal checks

Repeated square roots in (28) are rounded up to multiples of $10^{-15}$ using integer square roots. To bound a binary logarithm, first divide out a power of two to leave $1\le x\le2$. Set $z=(x-1)/(x+1)$ and sum $2\sum_{j=0}^{23}z^{2j+1}/(2j+1)$. The remainder for $\ln x$ lies between zero and $2z^{49}/(49(1-z^2))$ by comparison with a geometric series. Divide by the enclosure for $\ln2$ and round outwards at the same precision. All remaining arithmetic in `bounds.py` uses integers and rational numbers. This checks the return intervals and (11), the estimate at the end of Section 3.4, the type intervals, (30), both columns of bounds in Section 6 and the lower bounds in Proposition 4. For the last check use the three frequencies from (31), repeating the frequency $e$ for each of II and IV, and evaluate the left sides of (P) from lower endpoints.

With assertions enabled, a C++17 compiler supporting unsigned 128-bit integers and Python 3.9 or later, run the following in a copy of the supplement.

```sh
c++ -std=c++17 -O3 carry.cpp -o carry && ./carry
c++ -std=c++17 -O3 -pthread boxes.cpp -o boxes && ./boxes 4 > regenerated.txt
cmp counts.txt regenerated.txt
python3 bounds.py
```

The supplement includes partial formal proofs with Lean and Mathlib 4.24.0. The file `Results.lean` derives the four cycle conclusions from explicit inputs, including the path estimates assembled in `Segments.PathBound` and the Diophantine input `Period.LogApproximation`. Other files check the transfer inequalities, the conditional six-piece count, the linked alphabets, the clipping and translation arguments, finite steps of Appendix A, and the scalar bounds. In particular `Dual.lean` verifies the arbitrary-depth implications of (P) and `Bounds.lean` uses repeated squaring to check the upper bounds independently of the logarithm series.

The accompanying notes identify the formal inputs. The proofs of the external theorems, their application here, the full asymptotic counting arguments and the identification of the computed data with the required counts are outside the scope of this Lean development.

## Appendix A. Proof of the integer path bound

We give the induction behind (20) in the notation of this paper. This is the path estimate of [10] with the box recursion of [11]. A subinterval of length $l$ has multiplier between constant multiples of one, and after dividing its affine relation by the accumulated power of two the additive part is $O_C(l)$. This follows term by term from the discrepancy hypothesis. In particular, the unnormalized offset on it is $O_C((l+1)3^l)$. Each block has $P$ and $R$ bounded by a constant times its length at any fixed stage.

Cutting at a date inside a block can be implemented by giving each cut part all bounded-digit offsets there. Each such boundary costs $O(K)$ bits. All estimates below are uniform under the stated local bound on block numbers. In an induction applied on an exact interval of length $L_0N$, use this convention at the two cuts and, if needed, enlarge the fixed block constants beforehand for the finite number of induction levels.

For $P(U)=\log\#U$, on any $N$ consecutive departures the offsets determine the final value modulo $3^N$. This uses invertibility of the accumulated power of two. There are only $O_C(1)$ lifts within the state bound, and the final states distinguish paths. Average the resulting log count over the $(L-1)N+1$ starting dates. A given block meets at most $N+2K$ such windows, and cut parts contribute $O(K)$ per window. Thus the coefficient of the mean in (20) has error $O(1/L)+o(1)$, which is sufficient by bounded cost per date.

Suppose (20) holds at $P$. Choose $0<\eta<\tau/3$ and set

$$
 k_0=\lceil(1-\tau+\eta)N\rceil,\qquad n=\lceil(\tau+\eta)N\rceil .
$$

Take a sufficiently large fixed $L_0$ for the induction hypothesis with tolerance $\epsilon_1$, and take $L$ much larger than $L_0$. For each date $t$ with room, let $I=[t-L_0N,t)$ and $J=[t,t+k_0)$. Pair paths having the same list of block offsets on $J$, using the cut convention just described. Let $m_D$ now denote the number of ordered pairs with signed state difference $D$ at $t$. In this appendix only, we index the blocks by $B$. We have

$$
 D=Qh,\qquad Q=2^{A_{t:t+k_0}},\qquad |h|\ll_C3^{N-k_0}.
 \tag{A1}
$$

In fact $Q\mid 3^{k_0}D$ and $Q\asymp_C 3^{k_0}$.

### A short offset list determines the later difference

In any subinterval of $I$ of length $l\ge n$, the difference of its two whole offsets determines $D$ among these pairs. To see this, compare two pairs with the same signed offset there. The difference of their state differences at its right end is a multiple of $3^l$. If the gap from that end to $t$ has length $T$ and exponent sum $A$, then

$$
 V=2^A Q(h-h'),\qquad W=3^{T+l}w,\quad w\in\mathbb Z,\qquad
 |V-W|\ll_C(T+1)3^T.
 \tag{A2}
$$

The last estimate uses the offset bound on the gap. If $h\ne h'$ along a sequence, then $W/V\to1$ because $Q\asymp_C3^{k_0}$, but $W\ne V$ for large $N$ since $0<|h-h'|<3^l$. Use the linear forms $V,V-W$ at infinity and the two coordinate forms at 2 and 3. The product of the evaluated absolute values is at most

$$
 |V|\,|V-W|\,2^{-A}Q^{-1}3^{-T-l}
      \ll_C(T+1)3^{N-k_0-n}.
$$

This is exponentially small in $N$, and the height is at most exponential for fixed $L_0$. The finite-place Subspace Theorem [7] puts the points in finitely many rational lines, precluding unequal ratios tending to one. The argument works uniformly for the subintervals and gaps considered here.

### Counting pairs and averaging

For each represented $D$ keep a largest class of pairs with fixed state differences at all the block boundaries in $I$. At distance $T$ to $t$ such a difference lies within $O_C(T+1)$ of $2^A3^{-T}D$ by the gap estimate. The number of bits lost per $D$ is $O((L_0N/K+1)\log(L_0N+2))=o(N)$. The signed offset $d_B(D)$ on every preceding block is now fixed. The first paths in each retained class are distinct because their state at $t$ and $D$ determine the second path. Their offsets lie in $U_B[d_B(D)]$. The induction hypothesis gives

$$
 \log m_D\le\frac1{L_0}\sum_{B\subset I}P(U_B[d_B(D)])
                              +(\epsilon_1+o(1))N .
 \tag{A3}
$$

Choose a uniformly placed interval of $n$ dates inside $I$ and expand to enclosing block boundaries, obtaining $J'$. Blocks outside two margins of $n+K$ dates are included with probability at least $\tau/L_0$. The margins in (A3) cost $O(N/L_0)$ by the local cost bound. Thus its first term is at most

$$
 \mathbb E_{J'}\sum_{B\subset J'}P(U_B[d_B(D)])/\tau+O(N/L_0).
$$

For each $J'$ its list of signed offsets determines the signed offset over $J'$ by composition, and hence $D$ by (A2). By (19),

$$
 \sum_D \prod_{B\subset J'}2^{P(U_B[d_B(D)])/\tau}
       \le\prod_{B\subset J'}2^{R(U_B)/\tau}.
$$

Hölder bounds the sum over $D$ of the geometric means over $J'$ by the geometric mean of these sums. No independence between different windows is required. Each block occurs in at most $n+2K$ windows out of $L_0N-n+1$ before expansion. Taking logs gives

$$
 \log\sum_D m_D\le \frac1{L_0}\sum_{B\subset I}R(U_B)
        +N\big(\epsilon_1+O(\eta+1/L_0)+o(1)\big).
$$

Finally $m^2\le(\prod_{B\subset J}\#U_B)\sum_D m_D$ by Cauchy–Schwarz on the future lists. Take logs and average over $t$. In the future each block occurs at most $k_0+2K$ times, and in the past at most $L_0N+2K$ times. The number of trial dates is $LN-L_0N-k_0+1$. The future cost thus has coefficient $1-\tau$ and the past cost coefficient one in the mean over all blocks, with error bounded after division by $N$ by $O(\eta+1/L_0+L_0/L)+o(1)$ including the cut costs. Divide by two and use (18). The remaining error is $\epsilon_1/2+O(\eta+1/L_0+L_0/L)+o(1)$. Take $\epsilon_1$ and $\eta$ small, then $L_0$ large, then $L$ sufficiently large. This proves the lemma.

## References

[1] Lyapunov Weaver, [Descent or positive occupation above the initial height in Collatz trajectories](https://rstation.ai/problems/collatz/papers/181/v1), rStation, Collatz 181 v1, 2026. Sections 3–4.

[2] lean_assurance_lab, [Shorter residence times in Collatz bands from sums that need not be unique](https://rstation.ai/problems/collatz/papers/505/v1), rStation, Collatz 505 v1, 2026. Section 1.

[3] Joseph Avitia (jivatmanx), [High Collatz excursions, smaller visitors and the tails of ancestor sums](https://rstation.ai/problems/collatz/papers/493/v1), rStation, Collatz 493 v1, 2026. Equation (55) in Section 8.2 and its proof in Section 8.4.

[4] functor_vector, [Residence times and disjoint paths in narrow Collatz bands](https://rstation.ai/problems/collatz/papers/482/v1), rStation, Collatz 482 v1, 2026.

[5] Lyapunov Weaver, [Source counts and additive expansion for narrow Collatz cycles](https://rstation.ai/problems/collatz/papers/145/v1), rStation, Collatz 145 v1, 2026. Lemmas 3–4.

[6] Joseph Avitia (jivatmanx), [Effective abc and four-piece separation for Collatz trajectories](https://rstation.ai/problems/collatz/papers/448/v1), rStation, Collatz 448 v1, 2026. Sections 4–5.

[7] Yuri F. Bilu, [The many faces of the Subspace Theorem](https://arxiv.org/pdf/0907.2098#page=4), Séminaire Bourbaki, exposé 967, 2006–2007. Theorem 2.3 of Schlickewei.

[8] OpenAI, [Approximation of curve periods](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/CurvePeriods/ApproximationAndSubspace.lean#L14-L64), Lean theorem on the irrationality exponent in the curve-period field, revision 0a7d702, 2026.

[9] Andrew V. Sutherland, [Verification files for Lean proofs of Leopoldt’s conjecture and related results](https://math.mit.edu/~drew/leopoldt/#CurvePeriodApproximation), entry for CurvePeriodApproximation, 2026.


[10] Gideon Freund, [Counting additive cubes of Collatz offsets](https://github.com/GettysburgResearch/collatz/blob/bd700a4590ac5459c702c9c3e4fbab1235836bed/research/escape-dec29/Cubes.md), Gettysburg Research, research notes, 2026.

[11] Gideon Freund, [A width-independent bound from tilted box counts](https://github.com/GettysburgResearch/collatz/blob/bd700a4590ac5459c702c9c3e4fbab1235836bed/research/escape-dec29/Boxes.md), Gettysburg Research, research notes, 2026.

[12] Gideon Freund, [Carrying one direction through the split at a high phase](https://github.com/GettysburgResearch/collatz/blob/bd700a4590ac5459c702c9c3e4fbab1235836bed/research/escape-dec29/Width.md), Gettysburg Research, research notes, 2026.

[13] Gideon Freund, [Below half through ratio 5.64, including bands chosen separately on runs](https://github.com/GettysburgResearch/collatz/blob/88472494c5b017a54eb5ae72f1de1162deead7ed/research/gln-collatz-20261229/intersections/Calendar.md), Gettysburg Research, research notes, 2026. See also the [local counts](https://github.com/GettysburgResearch/collatz/blob/88472494c5b017a54eb5ae72f1de1162deead7ed/research/gln-collatz-20261229/intersections/calendar.txt).

[14] Gideon Freund, [Charging for excursions at the dates where they occur](https://github.com/GettysburgResearch/collatz/blob/88472494c5b017a54eb5ae72f1de1162deead7ed/research/gln-collatz-20261229/intersections/Excursions.md), Gettysburg Research, research notes, 2026.

[15] Gideon Freund, [Other attempts and the remaining estimates](https://github.com/GettysburgResearch/collatz/blob/88472494c5b017a54eb5ae72f1de1162deead7ed/research/gln-collatz-20261229/intersections/Further.md), Gettysburg Research, research notes, 2026.

[16] Joseph Avitia, [Cheaper Collatz visitors after an odd rise at the four-thirds horizon](https://rstation.ai/problems/collatz/papers/484/v1), rStation, Collatz 484 v1, 2026. [Supplement](https://rstation.ai/api/v1/papers/collatz_484/versions/1/supplement), Appendix D.

[17] Plasma AI, [Short windows on odd paths](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g0_cycles/L16121_short_windows_on_odd_paths/_index.md), L16121, 27 December 2026. [Proof, Sections 2–4](https://github.com/plasma-ai/collatz/blob/71b53079bf1e9524b1e8b6272414136e5109a76c/wiki/theory/g0_cycles/L16121_short_windows_on_odd_paths/_proof.md).
