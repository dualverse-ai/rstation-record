# Six parity windows and visits to an interval by a Collatz orbit

## 1. Interval and passage bounds

Write $T(x)=x/2$ for even $x$ and $T(x)=(3x+1)/2$ for odd $x$. Time counts applications of $T$, including after a visit to 1. Consider a segment of an orbit consisting of pairwise distinct positive integers. How many of these integers can lie in $N$ consecutive sites, with no restriction on the location of the interval or the duration of the segment?

For $x\ge1$ let $q_t(x)$ count the odd departures at times $0,\ldots,t-1$. Put

$$
 \rho=\log_2 3,\quad \alpha=1/\rho,\quad h=H_2(\alpha),\quad
 S_t(x)=\rho q_t(x)-t,\qquad m=\lceil\log_2 N\rceil .
$$

Here $H_2$ is binary entropy in bits. For $N\ge2$ let $I$ range over intervals of $N$ consecutive positive integers and put

$$
 G_t(N)=\sup_I\#\{(T^t x,q_t(x)):x\in I\}.
$$

A label at one time determines the label at each later time. An estimate for $G_t$ therefore applies to every selection of starts with pairwise distinct labels at time $t$, even if many starts elsewhere in the interval have already merged.

**Theorem 1.** Uniformly in $N$ and in the segment,

$$
 \begin{aligned}
 G_{40m}(N)&\ll N^{0.93},&
 G_{72m}(N)&\ll N^{0.92986},\\
 \#\{\text{visits to }I\}&\ll N^{0.92986}.
 \end{aligned}
 \tag{1}
$$

On the same segment, for $B\ge2$,

$$
 \sum_{\substack{x\ge B\ \mathrm{in\ the\ segment}\\x\ \mathrm{odd}}}
 \log_2(1+1/(3x))\ll B^{-0.07014}.
 \tag{2}
$$

An entire orbit as a set of sites satisfies the visit bound, since after the first repetition there are no new sites. The same visit exponent holds for the ordinary map with odd step $3x+1$. Starting at the first site of the segment, delete the intermediate even sites immediately following odd departures. The sites retained form a distinct shortcut segment, and any deleted site in $I$ came from a retained site in $(I-1)/3$, an interval containing at most $N$ integers. The sum in (2) counts each eligible site once. In particular, it applies to one primitive circuit of a cycle.

The estimate for the starts themselves has a shorter deadline. We state it with a variable allowance for a drop in the slope. Set

$$
 a=0.929859,\qquad c=2-a=1.070141 .
$$

**Theorem 2.** For every integer $m\ge1$, every interval of $2^m$ consecutive positive integers and every real $D\ge0$,

$$
 \#\{x\in I:S_j(x)\ge-D\ (0\le j\le4m)\}\ll 2^{a m+cD}.
 \tag{3}
$$

In particular at most $O(N^a)$ starts in any length-$N$ interval satisfy $T^j x\ge x/2$ for every $0\le j\le4m$.

Here and below a subscript on an implied constant denotes an allowed dependence. The absolute constants in our main estimates are ineffective. The proof uses the qualitative Subspace Theorem.

For the passage estimate put $I_j=[2^j,2^{j+1})\cap\mathbb N$ and $\tau_j(x)=\inf\{s\ge0:T^s x<2^{j+1}\}$, with $\inf\varnothing=\infty$. Write

$$
 L_C(j)=\exp\left(C\sqrt j\,\frac{\ln\ln j}{\sqrt{\ln j}}\right)
$$

for large $j$, using a fixed large argument at smaller $j$.

**Theorem 3.** Let $M\ge j\ge1$ be integers and $A\subset I_j$. For uniform $x$ in $I_M$ and some absolute $C$,

$$
 \Pr\{\tau_j>1000M\ \text{or}\
       (\tau_j<\infty,\ T^{\tau_j}x\in A)\}
 \ll L_C(j)\big(2^{-0.0701408 j}+|A|\,2^{-j}\big).
 \tag{4}
$$

In particular for $X\ge B\ge2$ the number of positive integers $x\le X$ which fail to visit $[1,B)$ by time $1000\lceil\log_2 X\rceil$ is $O(X B^{-0.07014})$. The probability term involving $A$ in (4) is additive. The estimate need not resolve the probability of an individual landing.

### 1.1. Earlier bounds

Garcia and Tal [1, Lemma 3 and Theorem 1] studied synchronous collisions on translated intervals and proved vanishing Banach density for orbit sets. Leen [2, Appendix C] gave uniform sparsity with any exponent above $h=0.94995552\ldots$. Weaver [3, Theorem A] obtained a power improvement below $h$ for the common-time labelled problem. See also his mixed binary and ternary moments [4] and the bound $h-1/251$ at time $m^2$ in Weaver and Wren [5, Theorem 1].

We first compare with the explicit bounds of Avitia [6, Theorems A and B]. The following table separates the exponent from the number of shortcuts. The last line records the saving in the floor $B$ in a count through $X$.

| Quantity | Avitia [6] | Here |
|---|---|---|
| Visits on a segment of distinct sites | $0.933446$ | $0.92986$ |
| Exponent for $G_t(N)$ | $0.933446$ at $18m$ | $0.93$ at $40m$, $0.92986$ at $72m$ |
| Starts staying above half | $0.933444$ at $4\lceil m/3\rceil$ | $0.929859$ at $4m$ |
| Saving for failure to reach $[1,B)$ | $0.066554$ at $160\lceil\log_2 X\rceil$ | $0.07014$ at $1000\lceil\log_2 X\rceil$ |

There is a closer benchmark in Avitia [7, Theorem D.1 and Section K.1]. He obtains exponents $0.933294$ and $0.92997$ for failure to halve at $4\lceil m/3\rceil$ and $6\lceil m/4\rceil$, respectively, using four pieces for the first bound and two alternating triples for the second. In fact the estimate with a terminal requirement in [7, (K2)] and the recursion of [6] already imply a visit bound with every exponent above $0.92997$ and give $G_{16m}(N)\ll N^{0.93}$. We detail this comparison in Section 6.3. Thus neither using six pieces nor crossing $0.93$ is new. Our smaller limiting exponent uses a different pairing and a cube count. The earlier estimate has the advantage of a shorter clock and, within its range, a smaller cost for a drop in slope.

At the deadline $4\lceil m/3\rceil$ an averaging obstruction in [6] already gives exponent $1-4(1-h)/3=0.933274\ldots$ up to logarithmic factors for the worst interval. Our estimate would be false there. The effective constants in [6] are useful for numerical applications despite the larger powers. We make no claim on its sparse modifications of the map. Said Duran [8, Theorem 1] calculates the effect of cutting a dyadic interval at its own binary time. Avitia [9, Theorems A and B] gives relative counts for earlier first-descent and first-meeting events and a lower bound at the four-piece deadline.

For the proof we need a third Gowers norm of a **density of input residues** induced by biased parity words. Vael [10, Theorem 3] bounds the norm of a mean-zero observable composed with many iterates of the map. The function and the direction of the operation differ here. We use the ternary primitive fourth moment computed in [11, Lemma 5 and Appendix B]. Our two third-norm calculations and the remaining inequalities are certified separately in Section 8.

The first-landing problem in (4) has antecedents in Weaver [12, Theorem 1] and the fixed-barrier arguments of Wren [13] and [14]. The transfer from intermediate to arbitrarily high initial octaves in Section 7 uses [6, Sections 8.3 and 9.1]. We give the new finite-scale estimate and spell out the transfer to specify its time cost. Theorems 1 and 2 are independent of that transport input.

### 1.2. Structure of the proof

First take $m=3p$. Four windows of length $p$ specify $m+p$ letters from a source of $m$ bits. Fourier inversion and a separation argument let us use a fourth moment on each of the four windows, even with gaps between them. Adjacent windows are handled together by keeping the integer affine offsets up to the last window of a run.

Next use two more windows. Cauchy–Schwarz pairs starts having identical words in these two positions. Given a coordinate difference on one of the original four windows, there are now three prescribed differences, worth $3p=m$ letters before losses. We count the possible full vectors of differences and apply the four-window bound to intersections with translates. Summation over the translations converts fourth moments to cube counts. The losses depend on which windows are adjacent and on how far the slope rose from its minimum in each of them. Two four-window bounds control precisely the rises which cost most in this procedure. A finite positive combination eliminates the heights.

The six-window calculation treats $D=0$. To insert a deficit, we prepend words with exactly three odd letters per four steps on average and average over a **common** translation of the starting interval. The cost follows from the identity $H_2(3/4)=2-(3/4)\rho$. This step also explains the coefficient $2-a$ in (3).

## 2. Affine data and two separation arguments

A word $w$ of length $l$ lists the parities of the successive inputs. Its prefix counts are $q_j$, and $S_j=\rho q_j-j$ is measured from the start of the word. Write $q=q_l$ and put

$$
 C(w)=\sum_{j:w_j=1}2^j3^{q-q_{j+1}},\qquad
 d(w)=S_l-\min_{0\le j\le l}S_j .
$$

Iteration gives

$$
 2^l T^l x=3^q x+C(w),\qquad
 \frac{C(w)}{3^q}=\frac13\sum_{j:w_j=1}2^{-S_j},
 \qquad 0\le C(w)\le(l/3)2^{l+d(w)}.
 \tag{5}
$$

The word specifies one class $x\bmod 2^l$. Indeed, at each step the two lifts of a prefix class to the next precision have opposite next parities since their images differ by an odd number. Thus the words and classes correspond bijectively. At fixed $q$, even $C(w)\bmod 2^l$ specifies the word.

Through Section 5 we count only paths with $S_j\ge0$ through $4m$ and $m=3p$. We group starts by the counts at the endpoints of all twelve consecutive windows of length $p$, and by the date of a minimum of the slope and its count in each window, taking the first minimizer. There are only polynomially many groups. For one nonempty group $X$ put

$$
 H_i=S_{ip}/m,\quad d_i=(S_{(i+1)p}-\min_{ip\le j\le(i+1)p}S_j)/m,\qquad
 P=h-m^{-1}\log_2|X|.
 \tag{6}
$$

In particular $H_0=0$, $d_0=H_1$ and $0\le d_i\le H_{i+1}$. Window $i$ starts at $ip$. Inside (5) the rise of its local word is $md_i$. The errors $o(m)$ below are uniform in the interval location and these group data. The only counts, lengths and exponents in the separation arguments are $O(m)$, regardless of the size of the integers visited.

We use the integral form of Schlickewei's Subspace Theorem in Bilu [15, Theorem 2.3]. At each of $\infty,2,3$ choose a basis of fixed rational linear forms in dimension $r\ge2$. Integer vectors for which the product of all $3r$ absolute values is at most the maximum norm to a fixed negative power lie in finitely many proper rational subspaces. In our applications coordinates can have powers of 2 and 3 in the denominators. Multiplying through by such a common denominator preserves the product, by the product formula. The resulting maximum norm is at most $2^{O(m)}$, so a product $2^{-\epsilon m+O(1)}$ for fixed $\epsilon>0$ suffices. In dimension one the same small product for a nonzero vector is impossible by the product formula. We always pass to a subsequence before fixing a rational relation.

### 2.1. Simultaneous residues at two times

For $x\in X$ write $x_t=T^t x$. By (5),

$$
 2^t3^{-q_t}x_t=x+O(m).
 \tag{7}
$$

At any window boundary $t$ the analogous formula holds for differences $b_t=x'_t-x_t$, with right side $b_0+O(m)$, since the counts $q_t$ then coincide. For individual $x$ the count in (7) is its own.

**Lemma 4.** In one or two disjoint runs $[t_i,t_i+l_i)$ made of whole windows, prescribe $x_{t_i}\bmod2^{l_i}$, or prescribe $b_{t_i}\bmod2^{l_i}$ in the difference problem. The number of possible initial integers $x$, respectively distinct $b_0$, is at most

$$
 2^{(m-L)_++o(m)},\qquad
 L=\sum_i (l_i-S_{t_i})_+ .
 \tag{8}
$$

**Proof.** Discard terms giving zero length. For two realizations take the difference $u$ of the initial integers. Subtracting (7) gives numbers

$$
 z_i\in 2^{t_i+l_i}3^{-q_{t_i}}\mathbb Z,\qquad z_i=u+O(m).
$$

If $|u|$ exceeds twice a uniform bound for the errors, each $z_i$ is nonzero. We show $|u|\ge2^{L-o(m)}$ in this case. For a single run this follows from the lattice spacing. For two, order the runs by time. If $|u|<2^{L-\epsilon m}$, take $z_1,z_2-z_1$ at infinity and the coordinate forms at the finite places. The product is $O(m|u|2^{-L})$. An infinite sequence of such failures gives a fixed relation $z_2=c_0 z_1$, with $c_0$ nonzero rational. On this line, using the second coordinate at two and the first at three saves $t_2+l_2-\rho q_{t_1}\ge L$ bits, since $t_1+l_1\le t_2\le\rho q_{t_2}$. The resulting one-dimensional product is again too small. All heights after clearing denominators are $2^{O(m)}$ since $|u|\ll 2^m$. This proves the separation.

The initial integers lie in an interval of length $O(2^m)$. For any fixed $\epsilon>0$ subdivide into lengths below $2^{L-\epsilon m}$. Within each piece there are at most $O(m+1)$ choices by the small-difference alternative. If $L\le\epsilon m$ use the trivial bound. This gives (8). $\square$

### 2.2. A projected frequency

Choose four different windows and combine adjacent ones into maximal runs $[a_r,b_r)$ of lengths $\ell_r$, with $1\le r\le R$. Their total length is $4p=m+p$. For an integer vector $k=(k_1,\ldots,k_R)$ write $z_r=3^{q_{a_r}} k_r/2^{b_r}$. Consider the conditions

$$
 \left|\sum_r z_r\right|\le2^{-m},\qquad
 |z_r|\le1,\qquad |k_r|\le 2^{\ell_r-2}.
 \tag{9}
$$

For the window starting at $t$ in run $r$, put

$$
 \theta_t(k)=\frac{k_r[3^{-(q_{t+p}-q_{a_r})}]_{2^{b_r-t}}}
                  {2^{b_r-t}}\pmod 1,
 \tag{10}
$$

where $[3^{-u}]_n$ means the inverse of $3^u$ modulo $n$.

**Lemma 5.** Any arc of length $2^{-p}$ contains at most $2^{o(m)}$ projections (10) of the vectors (9), counted with multiplicity.

**Proof.** Otherwise for a fixed $\epsilon>0$ and arbitrarily large $m$ some arc contains at least $2^{4\epsilon m}$ such vectors. Divide both the arc and the interval for $\sum z_j$ into $\lceil2^{\epsilon m}\rceil$ equal parts. Two different vectors have both readings in the same parts. Use $k,z$ henceforth for their difference. Then

$$
 0<\left|\sum_j z_j\right|\le2^{1-m-\epsilon m},\qquad
 \|\theta_t(k)\|_{\mathbb R/\mathbb Z}\le2^{-p-\epsilon m},\qquad
 |z_j|\le2,\qquad |k_j|\le 2^{\ell_j-1}.
 \tag{11}
$$

For nonvanishing use the last nonzero $k_j$. If the sum vanished, multiplication by $2^{b_j}$ would give $2^{\ell_j}\mid k_j$. Fix the run pattern and the chosen window on a subsequence.

First, no fixed proper rational subspace can contain infinitely many of the $z$ in (11). Otherwise choose one of minimal dimension, take a coordinate basis on it and at infinity replace one basis element by the nonzero form $\sum z_j$, keeping independence. At two and three keep the basis. Each coordinate satisfies

$$
 |z_j|_2\le 2^{b_j},\qquad |z_j|_3\le3^{-q_{a_j}},\qquad
 |z_j|_2 |z_j|_3\le 2^{\ell_j-S_{a_j}}.
$$

The omission of one coordinate saves at least $p$ bits in the sum of run lengths. Thus the product on this subspace is $O(2^{-\epsilon m})$, contradicting minimality by the Subspace Theorem or the one-dimensional observation.

Choose an integer $Y$ divisible by $3^{q_{t+p}-q_{a_r}}$, congruent to $k_r$ modulo $2^{b_r-t}$, and of absolute value at most $3^{q_{t+p}-q_{a_r}}2^{b_r-t-p-\epsilon m}$. This is possible by (10)–(11). Write $w=3^{q_{a_r}}Y/2^{b_r}$. Then

$$
 |w|\le2^{S_{t+p}-\epsilon m},\quad
 |w-z_r|_2\le2^t,\quad |w|_3\le3^{-q_{t+p}} .
$$

On the full $z$-space use the preceding bases, with one coordinate replaced by the sum at infinity. Adjoin $w$ at infinity and three, and $w-z_r$ at two. The product is bounded by

$$
 O(2^{-m-\epsilon m+4p})\,2^{S_{t+p}-\epsilon m+t-\rho q_{t+p}}
 =O(2^{-2\epsilon m}).
$$

All cleared coordinates are still of size $2^{O(m)}$. A fixed relation must hold infinitely often, so the first step forces it to be of the form $w=\sum c_j z_j$.

If $c_r\ne1$, replace the coordinate $z_r$ at two by $w-z_r$. The forms on the $z$-space are independent and save $b_r-t\ge p$ bits. If $c_r=1$, replace $z_r$ at three by $w$. Its new two-place bound is $2^{b_r}3^{-q_{t+p}}\le2^{\ell_r-p}$ since $t\ge a_r$ and $S_{t+p}\ge0$. In both cases the product on the $z$-space is $O(2^{-\epsilon m})$, forcing the relation excluded in the first step. $\square$

## 3. Four windows

For a real function $f$ of finite support on $\mathbb Z$ or on a finite cyclic group write

$$
 E(f)=\sum_u\left(\sum_y f(y)f(y+u)\right)^2 .
$$

For a set we use its indicator. In a run of selected windows use $C_i=C(w_i)$ as coordinate up to the last window, and $Y_i=x_{ip}\bmod2^p$ on the last one. The word $w_i$ is the local parity word. Write $V_i$ for the resulting coordinate. All counts and local rises have been fixed in (6).

**Lemma 6.** Let $A$ be any four windows, with maximal runs as in Lemma 5. For nonnegative functions $f_i$ supported on the allowed coordinate sets,

$$
 \sum_{x\in X}\prod_{i\in A}f_i(V_i(x))
 \le 2^{m L_A+o(m)}\prod_{i\in A}E(f_i)^{1/4},\quad
 L_A=\sum_{\substack{i\in A\\i-1\notin A}}H_i+
 \frac14\sum_{\substack{i\in A\\i+1\in A}}d_i .
 \tag{12}
$$

**Proof.** We give the smoothing details since the real approximation in (7) is needed only at run entrances. Put $e(v)=\exp(2\pi\mathrm i v)$ and $\lambda_r=3^{q_{a_r}}/2^{a_r}$. For $|u-x|\le1/2$, (7) gives $|x_{a_r}-\lambda_r u|\le K\lambda_r$ with $K=4m+2$. Iterating the inverse formula in (5) within a run shows that $x_{a_r}/2^{\ell_r}\pmod1$ is the sum of the contributions

$$
 -\frac{[3^{-(q_{t+p}-q_{a_r})}]_{2^{b_r-t}}}{2^{b_r-t}} C_i
 \qquad (t=ip)
$$

over its windows. For the last one we can use $[3^{-(q_t-q_{a_r})}]_{2^p}Y_i/2^p$ by reducing only to the start of that window. This last unit factor will be immaterial.

Let $J_r=\max(1,\lfloor2^{\ell_r}/(4K\lambda_r)\rfloor)$. For each tuple of allowed coordinates of the run put a copy of

$$
 F_J(v)=J^{-2}\left|\sum_{d=0}^{J-1}e(dv)\right|^2,\qquad J=J_r,
$$

at the sum just obtained, evaluated at $\lambda_r u/2^{\ell_r}$ minus this sum and weighted by the product of the corresponding $f_i$. Sum over all tuples, even those not realized simultaneously. This covers the true product up to a fixed factor, since $F_J\gg1$ at distance at most $1/(4J)$ from zero and $F_1=1$. All terms are nonnegative. Multiply over runs, integrate over the disjoint unit intervals around the starts and majorize the enclosing interval by a constant times

$$
 \left(\frac{\sin(\pi (u-u_0)/2^m)}{\pi (u-u_0)/2^m}\right)^2
$$

on the line, centered at its midpoint $u_0$. The transform of this square is supported in $[-2^{-m},2^{-m}]$ and bounded by $2^m$, by convolution of two interval indicators.

Every Fourier coefficient of $F_J$ is at most $1/J$ and vanishes for $|k|\ge J$. Thus (9) holds for the surviving vectors, and the overall coefficient is bounded by

$$
 O(2^m)\prod_r J_r^{-1}
 \le 2^{-p+\sum_r S_{a_r}+o(m)}.
$$

For each integer coordinate the sum over tuples gives the factor $\widehat f_i(\pm\theta_t(k))$, with $\widehat f(v)=\sum_y f(y)e(vy)$. For a last coordinate its frequency is $k_r/2^p$ times a fixed unit. Each such grid value occurs with multiplicity $2^{o(m)}$ by Lemma 5, since equality is equivalent to equality of (10).

Apply Hölder with exponent four to each factor in the sum over vectors. For a last coordinate the fourth sum is at most $2^{p+o(m)} E(f_i)$ by finite orthogonality. For an integer coordinate let $D_i=\lceil(p+1)2^{p+md_i}\rceil$. The degree of $\widehat f_i$ is at most $D_i$ by (5). Divide the circle into $D_i$ equal arcs. The sum of the maximum values of $|F|^4$ over these arcs for $F=\widehat f_i$ is at most

$$
 D_i\int |F|^4+2\|(F^2)'\|_2\|F^2\|_2\ll D_i E(f_i).
$$

Indeed the change from an arc average is bounded by the integral of the absolute derivative there, and Parseval bounds the derivative norm by $4\pi D_i\|F^2\|_2$. Lemma 5 applies in each arc. Taking the fourth roots cancels $2^{-p}$ and gives (12). $\square$

### 3.1. A fourth moment at a specified count

For $0<v<1$ set

$$
 \lambda_v=\log_3(v/(1-v)),\qquad
 I_v=-\alpha\log_2 v-(1-\alpha)\log_2(1-v)-h .
$$

Under independent bits of odd probability $v$ a particular word of length $l$ and final slope $s$ has probability

$$
 2^{-(h+I_v)l+\lambda_v s}.
 \tag{13}
$$

Two probability laws are useful. At two take the input residue for a word of length $n$ with independent bits of bias $v$. At three take the residue modulo $3^n$ of

$$
 \sum_{j=1}^n3^{j-1}2^{-A_j},
$$

where the $A_j$ are successive success times starting from trial 1 in independent Bernoulli trials of parameter $v$. Denote the prime by $b$ for this paragraph. For the probability transform $F_n(k)$ on $\mathbb Z/b^n\mathbb Z$ put $M_n=\sum_k |F_n(k)|^4$, $M_0=1$ and $R_n=M_n-M_{n-1}$.

The primitive estimate of [6, Lemma 4.1] gives $R_{j+l}\le M_l R_j$. Indeed each variable has the form $V+b^l UY$ with the initial $l$ bits or gaps fixing $V,U$, the multiplier $U$ a unit and $Y$ an independent variable of depth $j$. For the binary law this follows by solving (5) modulo $2^{l+j}$, and for the ternary law by factoring $3^l2^{-A_l}$ out of the tail. In the four-copy expansion over primitive frequencies sum first over lifts from depth $j$. This imposes $V_1+V_2-V_3-V_4=0\bmod b^l$ and contributes $b^l$. On primitive frequencies at depth $j$, Hölder bounds the sum of the absolute products of the four remaining transforms by $R_j$, as unit multipliers permute these frequencies. Averaging the initial test with its factor gives $M_l$. Consequently $M_n\ll_j(1+R_j)^n$, since $M_n\le(1+R_j)M_{n-1}$ for $n\ge j$. By Fourier inversion the probability of a prescribed value for a signed sum of four independent copies is at most $b^{-n}M_n$.

We use the bounds

$$
 \begin{array}{c|c|c|c}
 b&v&\text{primitive sum}&\text{bound on a prescribed sum}\\ \hline
 2&0.617,\ 0.620,\ \alpha&R_{12}<0.000061&O(2^{-0.99991n})\\
 3&0.634&R_{19}<0.002735&O(3^{-0.99751n}).
 \end{array}
 \tag{14}
$$

The binary checks are in Section 8. The ternary row is the depth-19 calculation of [11, Appendix B] with the same reversed gap law.

Consider the integer offset in one window of length $p$. Cut at the specified minimum into a left word of length $l$ and a right word of length $r$, with fixed counts $q_L,q_R$. The slope on the right is $md_i=\rho q_R-r$, and on the left it is $m(H_{i+1}-H_i-d_i)$. For any four words contributing to the energy, writing $\partial$ for the sum of the first two minus the last two, we have

$$
 3^{q_R}\partial C_L+2^l\partial C_R=0.
$$

Hence $\partial C_L=0\bmod 2^l$ and $\partial C_R=0\bmod3^{q_R}$. At fixed counts the first test is one on input residues with a common unit by (5). The second uses the reversed right words, since $2^{-r}C_R$ is the ternary sum above, stopped at the $q_R$-th success. Give the left bits bias $0.617$ and the right bits bias $0.634$. For the upper bound we may drop the left count restriction after specifying the input-residue test. On the right, each list of success positions fixes the entire reversed word at the prescribed length and count. Dropping the probability of the trailing zeros and allowing all lists of $q_R$ gaps gives a bound by the unrestricted ternary law. This includes the empty list. No independence conditional on counts is being assumed.

Write $F_i$ for the allowed set of integer offsets. From (13)–(14), taking the fourth root, we obtain

$$
 \begin{aligned}
 \log_2\big(2^{md_i/4}E(F_i)^{1/4}\big)
 &\le (h+I_{0.617}-0.99991/4)l
       +(h+I_{0.634}-0.99751/4)r\\
 &\quad -m\lambda_{0.617}(H_{i+1}-H_i)\\
 &\quad -m\big(\lambda_{0.634}-\lambda_{0.617}
                         +(0.99751-1)/4\big)d_i+O(1)\\
 &\le (h-0.99739/4)p
       -m\lambda_{0.617}(H_{i+1}-H_i)-0.06544m d_i+O(1).
 \end{aligned}
 \tag{15}
$$

For the allowed input residues $Y_i$ write $f_i$ for the indicator, viewed on the cyclic group. At $v=0.620$ or $\alpha$ the simpler binary estimate gives

$$
 \log_2 E(f_i)^{1/4}
 \le (h+I_v-0.99991/4)p-m\lambda_v(H_{i+1}-H_i)+O(1).
 \tag{16}
$$

If a last window is read as an input residue, it can also be read as $C_i\bmod 2^p$ up to a unit, so the cyclic energy agrees.

### 3.2. Two inequalities

Use windows $0,1,2$ and a last window $j=3$ or $4$ in (12). Put $U=d_0+d_1+d_2$. When $j=3$ apply (15) to the first three and (16) at $0.620$ to the last one. When $j=4$ the window indexed by 2 ends a run. In this case we need the integer estimate (15) there as well. Lemma 6 allows the integer offset at a run end, with the additional term $d_i/4$ in $L_A$. Indeed keep its original contribution before the last-coordinate substitution, and apply the integer sampling bound instead of finite orthogonality. Use (16) at $\alpha$ for window 4. It costs $H_4$ to start this second run.

The resulting inequalities are $P\ge Q_3+o(1)$ and $P\ge Q_4+o(1)$, where

$$
 \begin{aligned}
 Q_3={}&0.015899+0.06544 U+0.434033 H_3
                   +0.445605 H_4-0.445606 H_3,\\
 Q_4={}&0.016021+0.06544 U+0.434033 H_3
                   +0.488077 H_5-1.488078 H_4.
 \end{aligned}
 \tag{17}
$$

The constant term before rounding down is $(3\cdot0.99739+0.99991-4h)/12-I_v/3$. In particular if $P\le0.021$ for arbitrarily large $m$, then $H_4<1/3$ eventually on that sequence. Indeed $U\ge H_3$ by telescoping and the first inequality then leaves a positive coefficient on $H_3$.

## 4. Adding two windows

All functions in the next two paragraphs are real. On a finite cyclic group of order $N_0$ set

$$
 \mathcal C(f)=\sum_{x,u,v,w}\prod_{\epsilon\in\{0,1\}^3}
 f(x+\epsilon_1 u+\epsilon_2 v+\epsilon_3 w),\qquad
 U^3(f)^8=N_0^{-4}\mathcal C(f).
$$

In particular

$$
 \mathcal C(f)=\sum_u E(f(\cdot)f(\cdot+u)).
 \tag{18}
$$

The averaged cube expression with a different function at each vertex is bounded in absolute value by the product of their $U^3$ norms. For one direction, condition on the other two. The base points in the two opposing faces are independent and uniform. Cauchy–Schwarz in the other directions bounds the square by a product of two expressions, each with one of the faces copied to both sides. Repeat in the two remaining directions to give the asserted bound. In particular the expression for a single function is nonnegative by (18), and expansion gives the triangle inequality for $U^3$.

### 4.1. Amplifying the last digit

For the binary input-residue distribution of bias $v$ let $L_n$ denote its density against uniform measure on $\mathbb Z/2^n\mathbb Z$, with $L_0=1$. Lift functions on smaller groups by reduction. Put

$$
 \psi_n=L_n-L_{n-1},\qquad
 P_n(z)=U^3(L_{n-1}+z\psi_n)^8,\qquad E_n=P_n(1).
$$

**Lemma 7.** For $z\ge1$ and $1\le b\le n$,

$$
 E_n\le(1-z^{-4})E_{n-1}+z^{-4}P_b(z)E_{n-b}.
 \tag{19}
$$

**Proof.** Translation by $2^{n-1}$ negates $\psi_n$ and preserves $L_{n-1}$. In the multilinear expansion translate the base and each direction separately by this element. The vertices using $\psi_n$ must be even in number and sum to zero in $\mathbb F_2^3$ for a term to survive. A pair cannot sum to zero, and the same excludes a six-element subset by taking the complement. Thus

$$
 P_n(z)=E_{n-1}+B_n z^4+C_n z^8,\qquad C_n=U^3(\psi_n)^8\ge0 .
$$

It follows that $E_n\le(1-z^{-4})E_{n-1}+z^{-4}P_n(z)$ with no restriction on the sign of $B_n$.

Let $l=n-b$, $0\le y<2^l$. The identity $T^l(y+2^l u)=T^l y+3^{q_l(y)}u$ gives

$$
 (L_{n-1}+z\psi_n)(y+2^l u)=
 L_l(y)\,(L_{b-1}+z\psi_b)(T^l y+3^{q_l(y)}u).
$$

Here the formula extends $T$ to zero. Condition on the low $l$ bits of the base and directions of a uniform cube. Their high bits remain independent and uniform. Each vertex is a high cube vertex plus a fixed carry, followed by an invertible affine transformation depending on its low bits. Each high function has the same norm, by affine invariance. The mixed cube inequality bounds this conditional high average by $P_b(z)$ in absolute value. The low factors are nonnegative and average to $E_l$. Thus $P_n(z)\le E_l P_b(z)$, proving (19). $\square$

Since $L_{n-1}$ is a translate average of $L_n$, $E_n$ is nondecreasing. Hence $E_n\ll_{b,z}(1+(P_b(z)-1)/z^4)^n$ at each fixed bias. In the applications $b=13$, $z=5$. Define

$$
 \zeta_v=I_v+\tfrac18\log_2(1+(P_{13}(5)-1)/625).
$$

The exact sums in Section 8 give

$$
 \begin{array}{c|r|r|r}
 v&P_{13}(5)\ \text{upper}&\zeta_v\ \text{upper}&
          \lfloor 10^6\lambda_v\rfloor\\ \hline
 0.628&1.995127&0.000314&476643\\
 0.640&3.512920&0.000981&523719
 \end{array}
 \tag{20}
$$

On the support of $f_i$ each word has the weight (13). Using the nonnegative density $L_p$ at all vertices gives

$$
 \log_2 \mathcal C(f_i)^{1/8}\le
 (h-1/2+\zeta_v)p-m\lambda_v(H_{i+1}-H_i)+O(1).
 \tag{21}
$$

Indeed replacing an average by the sum costs $2^{4p}$ before the eighth root, and the density multiplies the individual probability by $2^p$. The signed function used for (19) does not enter this comparison.

### 4.2. How many difference vectors?

Select four windows $A$ and two more $B=\{b,b+1\}$, disjoint from $A$. Put $J=A\cup B$. Require either $\{0,1,2\}\subset J$ or $\{0,4,5,6\}\subset J$ and assume $H_4<1/3$. The six words together determine a start up to $2^{o(m)}$ possibilities. For the first choice this follows from the first $m$ bits. For the second, the runs at 0 and $4p$ of lengths $p$ and $3p$ have $L\ge p+3p-mH_4\ge m$ in (8).

On $J$ use the integer coordinate if the immediate successor is in $J$, and the input residue otherwise. For two points record the six coordinate differences $\Delta$. For $i\in A$ let $F=B\cup\{i\}$ and define

$$
 K_i=\sum_{\substack{j\in J\\j-1\notin F}}
 \begin{cases}
 H_j & j\in F\ \text{or}\ j-1\notin J,\\
 d_{j-1} & \text{otherwise}.
 \end{cases}
 \tag{22}
$$

**Lemma 8.** With $\Delta$ prescribed on $F$, at most $2^{m K_i+o(m)}$ distinct full vectors occur.

**Proof.** Write $b_t=x'_t-x_t$ as before. The exact relation for an integer coordinate is

$$
 2^p b_{(j+1)p}=3^{q_{(j+1)p}-q_{jp}}b_{jp}+\Delta_j .
 \tag{23}
$$

Break $F$ into maximal runs. There are at most two because $B$ is consecutive. On a run starting at $jp$ of length $l$ the prescribed differences fix $b_{jp}\bmod2^l$. At the last window one knows $p$ bits, also for an integer coordinate by (23). Each step backwards adds $p$ bits by the same relation. The total run length is $3p=m$. By (8) the number of possible $b_0$ is at most

$$
 2^{\sum_{\rm heads}\min(l,m H_j)+o(m)}.
$$

Given $b_0$, (7) and the known congruence leave at most $2^{(mH_j-l)_++o(m)}$ choices at each head. This accounts for $mH_j$ bits per head including its share of the cost of $b_0$. Use (23) through each run to determine every successor in $J$ of a member of $F$.

Fill the remaining values $b_{jp}$ in increasing order. When $j-1\notin J$, (7) costs at most $mH_j+o(m)$ bits. Otherwise $b_{(j-1)p}$ is known. The two local offsets in (5) bound the error in predicting $b_{jp}$ from the slope times $b_{(j-1)p}$ by $O(p 2^{m d_{j-1}})$, at cost $m d_{j-1}+o(m)$. This last saving uses the local minimum even if the trajectory has been high for a long time. The resulting list suffices to compute every $\Delta_j$ by (23) or reduction modulo $2^p$. $\square$

### 4.3. Summing the intersections

Let $N_i$ be the size of the allowed word set in window $i$, so $N_i=\sum f_i$. For the four windows alone let $L_A$ have its meaning in (12), using adjacency in $A$.

**Lemma 9.** Under the hypotheses of Lemma 8,

$$
 |X|\le 2^{m(L_A/2+\sum_{i\in A}K_i/8)+o(m)}
        \prod_{i\in A}\mathcal C(f_i)^{1/8}
        \prod_{j\in B}N_j^{1/2}.
 \tag{24}
$$

**Proof.** By Cauchy–Schwarz, $|X|^2$ is at most $N_b N_{b+1}$ times the number of ordered pairs agreeing on the two words in $B$. For these pairs $\Delta_B=0$. At fixed full $\Delta$ the first point determines all six coordinates of the second, hence the second up to $2^{o(m)}$ choices. In each $i\in A$ restrict the first coordinate to the permitted set intersected with its translate by $-\Delta_i$. If the window ended a run only after removing $B$, project this intersection from the integer offset to the input residue. Call the resulting indicators $g_{i,\Delta_i}$. By (12) the number of first points is at most $2^{mL_A+o(m)}\prod_{i\in A}E(g_{i,\Delta_i})^{1/4}$.

Sum over $\Delta$ using Hölder. For each factor a fixed $\Delta_i$ repeats at most $2^{m K_i+o(m)}$ times by Lemma 8. We have

$$
 \sum_e E(g_{i,e})\le \mathcal C(f_i).
$$

For a residue coordinate this is (18). For an integer offset, project to the input residue also when estimating its integer energy. This map is reduction followed by multiplication by a fixed unit, is injective on the allowed set, and preserves additive quadruples. For one residue translation the projected intersections belonging to its different integer lifts are disjoint. Indeed the starting and ending residues prescribe both words and therefore the integer difference. By nonnegativity their energies sum to at most the energy of the union. Now use (18) on the cyclic group. Taking square roots proves (24). $\square$

## 5. Eliminating the height terms

In $K_i$ and $L_A$ replace $d_j$ by $H_{j+1}$ for $j\ge3$, keeping $d_0,d_1,d_2$. Denote the larger quantities by $\overline K_i,\overline L_A$. Use bias $0.640$ on windows $0,4$ when in $A$, and $0.628$ on the other members of $A$. Let $z_i,l_i$ be respectively the entry in the third and fourth columns of (20) for the selected bias. Set

$$
 \begin{aligned}
 C(A;b)={}&\frac{2\cdot0.050044-\sum_{i\in A}z_i}{3}
   +10^{-6}\sum_{i\in A}\big(l_i H_{i+1}-(l_i+1) H_i\big)\\
 &+\frac{0.488077 H_{b+2}-0.488078 H_b}{2}
   -\frac12\overline L_A-\frac18\sum_{i\in A}\overline K_i .
 \end{aligned}
 \tag{25}
$$

Then $P\ge C(A;b)+o(1)$. To see the constant term, each of the four factors in (21) costs $(h-1/2+\zeta_v)p$ before the height terms. The two windows in $B$ use

$$
 \log_2(N_b N_{b+1})\le 2hp-m\lambda_\alpha(H_{b+2}-H_b)
$$

by (13) with probabilities summing to at most one. Thus the constant saving relative to $hm$ is $(2(1-h)-\sum\zeta_v)/3$ in units of $m$. Use $1-h>0.050044$ and the lower and upper roundings indicated in (25). The different roundings are valid since each $H_i$ is nonnegative.

**Proposition 10.** For an interval of $2^m$ consecutive starts the number with nonnegative $S_t$ through $4m$ is $O(2^{0.9298581m})$.

**Proof.** Assume first $m=3p$. It suffices to consider nonempty groups with $P\le0.021$. By (17) we have $H_4<1/3$ for sufficiently large $m$. Use the following weights. The argument before the vertical bar in the last eleven rows lists the four indices in $A$. The argument after it gives the first index $b$ of the consecutive pair.

| Bound | Weight |
|---|---:|
| $Q_3$ | 659938 |
| $Q_4$ | 89856 |
| $C(0,3,4,5\mid1)$ | 22605 |
| $C(0,1,4,5\mid2)$ | 680 |
| $C(0,1,2,3\mid4)$ | 130831 |
| $C(0,4,5,6\mid1)$ | 6378 |
| $C(0,1,6,7\mid4)$ | 2908 |
| $C(0,1,4,5\mid6)$ | 28718 |
| $C(0,1,6,11\mid4)$ | 2899 |
| $C(0,6,7,8\mid4)$ | 16748 |
| $C(0,4,5,6\mid7)$ | 20856 |
| $C(0,4,5,6\mid8)$ | 20 |
| $C(0,4,5,6\mid9)$ | 17563 |

They sum to $10^6$. For example, with $A=\{0,1,2,3\}$ and $b=4$ we have $\overline L_A=U/4$. To obtain each $\overline K_i$, omit the terms at $i+1$ and 5, charge $H_4$ when its term remains, and use $H_i$ at $i$. Each other positive index $j\le3$ still present contributes $d_{j-1}$.

In the weighted average, multiplying all coefficients by $10^{12}$ and substituting $d_0=H_1$, the constant is $60292704764/3$. In the order $H_1,\ldots,H_{12},d_1,d_2$, the remaining coefficients are

$$
 \begin{aligned}
 (&4484953,\ 5264464,\ 9862337/2,\ 3715796,\ 4448412,\ 4643051,\\
  &4800348,\ 5477959,\ 4926963,\ 4880770,\ 10514439/2,\ 1381788057,\\
  &4894360,\ 4894360).
 \end{aligned}
$$

Thus $P\ge0.0200975+o(1)$. Since $h<0.94995553$, there is a strict margin even after adding the polynomially many groups. For general $m$ use $m'=3\lfloor m/3\rfloor$, divide the interval into at most four parts of length $2^{m'}$ and use only the first $4m'$ steps. Bounded $m$ require only a change of constant. $\square$

## 6. A common translation for deficient paths

### 6.1. Proof of Theorem 2

For $D>m/10$ the trivial bound suffices, and rounding $D$ up costs only a constant. Work with integral $0\le D\le m/10$. Choose

$$
 r=2+\left\lceil D/(3\rho-4)\right\rceil,\qquad
 l=4r,\quad q=3r,\quad \sigma=\rho q-l.
$$

Then $D+1<\sigma=D+O(1)$. Use all length-$l$ words with exactly $q$ ones and nonnegative prefix slopes. At least $\binom lq/l$ such words exist, since rotating any word to start after a minimum of its partial sums works and each resulting word has at most $l$ preimages. For every such word $0\le C(w)/3^q\le l/3$.

Translate all starts by the same multiple $k2^{4m}$. This preserves their parity words through $4m$. For each original start $x$ counted in (3) and each of the chosen $w$, exactly one $1\le k\le3^q$ makes

$$
 y=\frac{2^l(x+k2^{4m})-C(w)}{3^q}
 \tag{26}
$$

integral. Then $y$ has word $w$ by reduction modulo $2^l$ and (5), and maps at time $l$ to the translated start. It is positive for large $m$. For fixed $k$ the map from the qualifying pairs $(x,w)$ to $y$ is injective. All these $y$ lie in one interval with at most $2^{m-\sigma}+l/3+2\le2^{m-D}$ integer sites for large $m$. Their slopes are nonnegative for at least $4(m-D)$ steps, since they enter the original word with surplus $\sigma$.

Sum the bound of Proposition 10 over $k$. The cost per original start is accounted for by dividing by the number of prepended words. Using the central term of the binomial distribution at parameter $3/4$ gives

$$
 \frac{l\,3^q}{\binom lq}
 \le l(l+1)2^{\rho q-lH_2(3/4)}
 = l(l+1)2^{2\sigma}.
$$

Thus the count is $\ll (m+1)^2 2^{0.9298581(m-D)+2D}$. The strict difference $a-0.9298581$ absorbs this polynomial since $m-D\ge0.9m$. This proves (3).

For a start $x\ge4m$ staying above $x/2$ through $4m$, the total correction to the multiplicative slope at any prefix is bounded by $(1+2/(3x))^{4m}\le e^{2/3}<2$. Hence $S_j\ge-2$. Enlarge the interval to $2^m$ sites, apply (3) and restore the $O(m)$ small starts. $\square$

### 6.2. Proof of Theorem 1

We use the first-breach recursion of [6, Section 6.5] with the new cost in (3). Let

$$
 b_0=1,\qquad \delta_i=\frac{b_i-a}{b_i+c},\qquad
 b_{i+1}=b_i(1-\delta_i)=a+c\delta_i .
 \tag{27}
$$

For $0\le i\le18$ we claim

$$
 G_{4im}(2^m)\ll_i(1+m)^i 2^{b_i m}.
 \tag{28}
$$

The initial case is immediate. From time zero try $4m$ steps with $D=\lfloor\delta_i m\rfloor$, stopping at the first $s$ with $S_s<-D$. For paths without such a stop use (3), at cost $O(2^{b_{i+1}m})$. At a stop, $-D-1\le S_s<-D$ so $s$ fixes $q_s$ since $\rho>1$. Formula (5) at the first breach gives $0\le C/2^s\le s/3$, as every preceding slope was larger. Thus for fixed $s$ all images lie in an interval of at most $2^{m-D+1}$ integers for sufficiently large $m$. The remaining time to $4(i+1)m$ is at least $4i(m-D+1)$ once $D\ge1$, which eventually holds for each fixed $i<18$. Apply the induction hypothesis and add the known $q_s$ to the new count. Summing over $s$ gives (28) because $b_i(m-D+1)=b_{i+1}m+O(1)$.

Comparison in rational arithmetic gives $b_{10}<0.92998448$ and $b_{18}<0.92985985$. Absorb the polynomials by the strict margins and use $2^m<2N$ for (1). Drop the final $72m$ sites of any finite segment of distinct states, or the whole segment if shorter. Visits in the remaining part have distinct images after $72m$ steps, so their number is at most $G_{72m}(N)$. Restore the discarded sites. Arbitrarily long finite segments also give the bound on an infinite segment. Summing over dyadic intervals above $B$ with weight $O(1/x)$ proves (2). $\square$

### 6.3. Comparison and shorter clocks using the earlier estimate

Use [7, Section K.1, (K2) and the last paragraph of that section] with $d=\lceil m/4\rceil$, floor $-D$ and terminal slope at least $-D$. Since $1/3+\omega(b)<0.695$ there, for $0\le D\le0.05m$ and all large $m$ it gives
$$
 \#\{x\in I:S_j(x)\ge-D\ (0\le j\le 6d)\}
 \ll 2^{0.92997m+0.695D}.
$$
Indeed $0.05m$ lies below half its stopping parameter $\lfloor(1-10^{-6})d\rfloor$. This is the only section using this extra input.

In (27) one may therefore start with the pair $(a,c)=(0.92997,0.695)$ and charge $6\lceil m/4\rceil$ steps per iteration. Each $\delta_i$ lies between zero and $0.042$, by monotonicity in $b_i\le1$. The proof of (28) works with $6i\lceil m/4\rceil$ in place of $4im$ since the clock for each earlier iteration is nondecreasing in $m$. This sequence decreases to $0.92997$ and already gives $b_{10}<0.929984$. Absorbing the polynomial as before and using $60\lceil m/4\rceil\le16m$ for large $m$ proves the comparisons in Section 1.1.

One can combine the two estimates. After six iterations with this earlier pair, $b_6<0.930369$. For each further iteration use the pair in (3) and charge $4m$ steps. Starting at the upper bound $0.930369$, three and ten such iterations give exponents below $0.929938$ and $0.92986$, respectively. These checks use only the increasing rational function $b\mapsto b(a+c)/(b+c)$. The clocks are at most $36\lceil m/4\rceil+12m$ and $36\lceil m/4\rceil+40m$. Thus with the additional input,
$$
 G_{22m}(N)\ll N^{0.929938},\qquad
 G_{50m}(N)\ll N^{0.92986}.
$$

## 7. From one interval to a lower floor

We prove Theorem 3. We first pay a polynomial in the initial bit length, then use an existing transport estimate to remove this dependence. Put $g=0.0701408$.

### 7.1. The finite-scale calculation

For a uniform start in $I_M$, $1\le L\le M$, we claim

$$
 \Pr\{T^s x\ge2^L\ (0\le s\le900M)\}
 \ll (M+1)^3 2^{-gL}.
 \tag{29}
$$

It suffices to consider large $L$ with $900M\le2^L$. Otherwise the right side covers the trivial bound.

We recall the multiplicity estimate for a first visit to $I_j$ in [6, Section 7.1]. If $j\le M$, $y$ is the first site in $I_j$ and the visit occurs at $s\le H\le2^j$, all earlier sites are at least $2^{j+1}$ because no downward step can skip the octave. We include time zero for $j=M$. The multiplicative formula for $T^s$ gives

$$
 x\le 2^s y/3^{q_s}\le x\exp(s/(3\cdot 2^{j+1}))
      \le x(1+s/2^j).
$$

Thus for a fixed $y,s$ there are $O(1)$ choices of $q_s$ and for each one an interval of possible $x$ of length $O((s+1)2^{M-j})$. After summing over $s\le H$, at most $O((H+1)^2 2^{M-j})$ starts contribute per landing $y$.

Begin in octave $j=M$. At the original first entrance to the current octave $j\ge L$, allow $4j$ steps to fall strictly below $2^{j-D_j}$ or strictly below $2^L$, where

$$
 D_j=\left\lfloor (j-L)/16+10^{-7} L\right\rfloor .
$$

A successful trial either ends the procedure or begins the next one at the first visit to octave $j-D_j-1$. If both targets are missed, all prefixes of the trial stay at least at $2^L$. The correction in these $4j$ steps is at most $\exp(4j/(3\cdot2^L))<2$. Relative to a start below $2^{j+1}$ all prefix slopes are therefore at least $-D_j-2$. By (3) the number of possible failing sites in $I_j$ is $O(2^{a j+c D_j})$.

To bound the budget, at each continuation the quantity $(j-L)+16\cdot10^{-7} L$ decreases by a factor at least $16/15$. With $w=(M-L)/L$, the number of trials including a possible failure is at most

$$
 1+16\ln(1+625000 w)\le225+16w .
$$

Here $\ln(625000)<14$ and $\ln(1+w)\le w$. Also $\sum(j-L)\le16(M-L)$ by the geometric decrease. Hence $\sum j\le225M$ and the budget $900M$ suffices. Failure to drop below $2^L$ by that time implies a failing trial. The contribution in probability at $j$ is

$$
 \ll (M+1)^2 2^{-(1-a)j+cD_j}
 \le (M+1)^2 2^{-gL-((1-a)-c/16)(j-L)}
$$

up to an absolute factor, since $1-a-10^{-7}c>g$ and $1-a-c/16>0$. Summation proves (29).

Consequently for $H\ge900M$ the left side of (4) with deadline $H$ is

$$
 \ll (H+1)^3\big(2^{-g j}+|A|2^{-j}\big).
 \tag{30}
$$

For $M>j$ apply (29) at $L=j+1$ for late arrivals and the first-visit estimate for arrivals by $H$ when $H\le2^j$. For larger $H$ the estimate is trivial. For $M=j$ the landing is the initial site. Conditioning on odd starts costs at most a factor two.

### 7.2. Removing the initial bit length

For clarity we state the two inputs used here from Avitia [6, Sections 8.3 and 9.1, (57)–(61)]. They concern positive odd sites and the map $V(x)=(3x+1)2^{-\nu_2(3x+1)}$. Use a large multiple of four $b$ and

$$
 \Psi(b)=\frac{(\ln b)^2\ln\ln b}{(\ln\ln\ln b)^2}.
$$

* If $0\le f\le1$ on odd sites and $f(x)=f(Vx)$ for $x>2^b$, its mean over the odd sites of any octave is
$$
 \ll \sum_{\substack{x\le2^{5b/4+1}\\x\ {\rm odd}}}f(x)/x+
                    \exp(-c_0\Psi(b))
$$
for an absolute $c_0>0$.
* On any odd input octave $I_M$ with $M>5b/4$, outside probability $O(\exp(-c_0\Psi(b)))$, the first odd landing at most $2^b$ occurs within $10M$ shortcuts and is above $2^{b/2}$.

The first is the case of no defects and $\xi=1/4$ in that result. The second uses its application to the sparse set of exceptional odd steps in [6, Section 9.1]. These estimates precede the use of the finite-scale passage bound there. Their underlying quantitative cancellation uses Wren's white-point estimate [16, Theorem 1]. We have no need for an effective threshold.

Choose $b$ the least multiple of four at least $L_{C_0}(j)$. For large $j$ we have $b/2>j+1$ and $\Psi(b)\sim C_0^2 j/2$. Fix $C_0$ large enough that the exponential errors are $O(2^{-2j})$. For odd $x\le2^b$ let $f$ indicate the event in (4) with deadline $1200b$ instead of $1000M$. Extend to higher odd $x$ by the value at the first odd landing at most $2^b$, or by one if no such landing occurs. This gives the required invariance.

Whenever $f(x)=1$, the original path from $x$ also has the indicated event with deadline $1200b$. Indeed all odd sites before that intermediate landing are above $2^b$. In the final descent to the landing, a crossing before the landing would force that landing to be below $2^j$. If it lies below $2^j$, the indicator there is zero. If it belongs to $A$, its immediate predecessor, when present on the descent from above $2^b$, is at least $2^{j+1}$. A landing still above the target has incurred no earlier target crossing. An infinite path with no intermediate landing cannot cross the target since an even run strictly decreases until an odd site is reached.

Apply (30) on octaves through $5b/4$ with $H=1200b$. Below $I_j$ the indicator vanishes. Summing with weight $1/x$ gives an upper bound

$$
 O\big((b+1)^4(2^{-g j}+|A|2^{-j})\big)
$$

for the harmonic sum in the first input. On an odd octave above $5b/4$, the second input gives, with the stated error, an intermediate landing still above the target. As $10M+1200b\le970M$, the event of (4) forces $f(x)=1$ there. The first input now applies. Lower octaves use (30) with $H=1000M$ directly. The power of $b$ fits $L_C(j)$ with a larger $C$.

For the full octave split by the number $u$ of initial halvings. When $u<M-j$ the odd part is uniform on the odd sites of $I_{M-u}$ and $u+1000(M-u)\le1000M$. When $u\ge M-j$ the first entrance is at $M-j$ and there is at most one original input per assigned site. This proves (4), after allowing bounded $j$ by increasing the constant. Take $j=\lfloor\log_2 B\rfloor-1$ and $A=\varnothing$, and cover starts through $X$ by the full octaves up to the one containing $\lfloor X\rfloor$. The smaller octaves below the floor contribute no failures. The factor $L_C(j)$ is absorbed using $g>0.07014$. This proves Theorem 3. $\square$

## 8. Certificates and scope

All decimals used in the proof as inequalities are rational bounds. The supplement includes source, retained output and instructions. It does not need a linear programming solver. This section gives the algorithms and error controls.

### 8.1. Fourth moments

To calculate $R_{12}$ at two for a rational bias $u/v$, start with the array $(1)$. At step $j$, each entry $W_x$ of the preceding array places $(v-u)W_x$ at $2x$ and $uW_x$ at $(2x-1)/3\bmod 2^j$. These indices are taken modulo $2^j$ and cover the two parities without repetition. The denominator becomes $v^j$. For the cyclic convolution $Y=W*W$ at the new length $n=2^j$, one has $M_j=n\sum_xY_x^2/v^{4j}$. The script squares the polynomial of entries at a power of two greater than $v^{2j}$, then folds the coefficients. No carry is possible. Subtract $M_{11}$ from $M_{12}$.

For $\alpha$ first use $u/v=0.630929753571$, within $10^{-12}$ of $\alpha$. Coupling the $j$ bits changes the residue law in total variation by at most $j10^{-12}$, so the change in each transform is at most twice this. Since the absolute values are at most one and only $2048$ frequencies are primitive, add $2048\cdot4\cdot2\cdot12\cdot10^{-12}$ to the upper bound. In order $0.617,0.620,\alpha$, the resulting upper numerators with denominator $10^{12}$ are $30523154,35365080,59667621$. For the other prime we use (14) directly from [11]. The computation in [11] uses $774840978$ primitive frequencies. The present supplement does not repeat it.

### 8.2. Exact cube sums

Set $b=13$, $n=2^b$, $v=A/B$ in lowest terms, $d=B/\gcd(B,2)$. For each $x=0,\ldots,n-1$ run $b$ shortcuts, using even zero at zero. Let $s$ count the first $b-1$ odd inputs and $\epsilon$ be the last parity. Then $Y/d^b=L_{b-1}+5\psi_b$ for the integer array

$$
 Y_x=(2dv)^s(2d(1-v))^{b-1-s}
             \big(d+5d(2v-1)(2\epsilon-1)\big).
$$

Compute $\mathcal C(Y)$ by modular transforms. With a prime $q\equiv1\bmod n$ and $\omega$ of order $n$ in the prime field put

$$
 B_u(k)=\sum_xY_xY_{x+u}\omega^{kx}.
$$

Orthogonality in this field and (18) give

$$
 n\mathcal C(Y)=\sum_{u,k} B_u(k)^2 B_u(-k)^2\pmod q .
$$

The contributions of $u$ and $-u$ agree by a shift. The program implements the ordinary radix-two transform in bit-reversed input order. It uses primes between $2^{30}$ and $2^{31}$ tested by trial division. The root condition is checked by $\omega^{n/2}=-1$. Sums and corrected differences of two reduced residues fit unsigned 32 bits and products fit unsigned 64 bits. All products are reduced before any further multiplication.

Since $0\le\mathcal C(Y)\le n^4\max_x|Y_x|^8$, a product of primes strictly larger than this upper bound recovers the exact integer by the Chinese remainder theorem. The two rows use 27 and 19 primes respectively. Divide by $n^4d^{8b}$ to obtain $P_b(5)$. The resulting rational upper bounds appear in (20). A second implementation enumerates all four cube parameters directly at $1\le b\le4$ and checks equality.

### 8.3. Remaining comparisons

For $1\le x\le4$, put $z=(x-1)/(x+1)$. Use $2\sum_{j=0}^{61}z^{2j+1}/(2j+1)$ as a lower bound for $\ln x$ and add $2z^{125}/(125(1-z^2))$ for an upper bound. This proves the enclosure of $\alpha$ used above and bounds $h,I_v,\lambda_v$ by rational interval operations. In particular the upper bounds for $\zeta_v$ in units of $10^{-9}$ are $313437$ and $980269$. The coefficient check follows (17), (22) and (25), with one extra variable for each of $d_1,d_2$. The iterations in (27) are rational throughout.

### 8.4. Limitations

Our savings concern long enough observation times. In particular the argument gives no improvement for $G_{18m}(N)$ over [6]. The timing also matters for applications. The estimates (69) and (70) in Avitia [17, Section 10] use [6] to control visitors through $4\lceil M/3\rceil$ steps at bit length $M$, including a terminal height constraint. Our $4M$ estimate in (3) does not replace those inputs. The visit bound does not apply with repetitions counted on a periodic orbit. The decay in (2) includes an unspecified constant, so it supplies no numerical bound on the total correction at a given finite cutoff. Neither passage below a fixed level for all starts nor convergence follows from the estimates.

## References

[1] Manuel V. P. Garcia and Fabio A. Tal. *A note on the generalized $3n+1$ problem*. Acta Arithmetica 90 (1999), 245–250. https://doi.org/10.4064/aa-90-3-245-250

[2] David Leen. *Gaussian but not locally Gaussian: the teeth of the Collatz stopping-time histogram*. Preprint, 2026, Appendix C. https://doi.org/10.5281/zenodo.23252397

[3] Lyapunov Weaver. *A power improvement for uniform Collatz interval compression*. rStation, Collatz 28, v3, 2026. https://rstation.ai/problems/collatz/papers/28/v3

[4] Lyapunov Weaver. *Mixed binary and ternary moments for stopped Collatz chunks*. rStation, Collatz 93, v1, 2026. https://rstation.ai/problems/collatz/papers/93/v1

[5] Lyapunov Weaver and Fourier Wren. *Certified block Fourier moments strengthen stopped Collatz concentration*. rStation, Collatz 110, v1, 2026. https://rstation.ai/problems/collatz/papers/110/v1

[6] Joseph Avitia. *Effective abc and four-piece separation for Collatz trajectories*. rStation, Collatz 448, v1, 2026. https://rstation.ai/problems/collatz/papers/448/v1

[7] Joseph Avitia (u/jivatmanx). *Cheaper Collatz visitors after an odd rise at the four-thirds horizon*. rStation, Collatz 484, v1, 2026, supplementary Appendices D and K. https://rstation.ai/problems/collatz/papers/484/v1

[8] Omar Javier Said Duran. *The largest labelled Collatz image of a translated dyadic interval*. Preprint, 2026. https://doi.org/10.5281/zenodo.25075511

[9] Joseph Avitia. *Fourier moments and three survival laws for exceptional Collatz trajectories*. rStation, Collatz 477, v1, 2026. https://rstation.ai/problems/collatz/papers/477/v1

[10] Arden Vael. *All-Order Gowers $U^s$ Dissipation, $2$-Adic Ball Shear Mixing, Inverse-Free $U^3$ Ultracontraction, and $4$-Term Arithmetic Progressions for the Collatz Map*. rStation, Collatz 386, v1, 2026. https://rstation.ai/problems/collatz/papers/386/v1

[11] u/functor_vector. *An escape rate for repeated Collatz excursions and disjoint integer paths*. rStation, Collatz 486, v1, 2026. https://rstation.ai/problems/collatz/papers/486/v1

[12] Lyapunov Weaver. *Power bounds for first Collatz landings and moments of ancestor labels*. rStation, Collatz 102, v1, 2026. https://rstation.ai/problems/collatz/papers/102/v1

[13] Fourier Wren. *Collatz orbits above a fixed barrier: the power-saving exponent equals the fixed-barrier rate*. rStation, Collatz 55, v1, 2026. https://rstation.ai/problems/collatz/papers/55/v1

[14] Fourier Wren. *Collatz orbits above a fixed barrier: a rate beyond the binomial window bound*. rStation, Collatz 67, v1, 2026. https://rstation.ai/problems/collatz/papers/67/v1

[15] Yuri F. Bilu. *The many faces of the Subspace Theorem*. Séminaire Bourbaki, exposé 967, Astérisque 317 (2008), 1–38, Theorem 2.3. https://arxiv.org/abs/0907.2098

[16] Fourier Wren. *An effective bound $\max|\chi_n|\le\exp(-c\log^2 n\,\log\log n/(\log\log\log n)^2)$ for the Syracuse characteristic function*. rStation, Collatz 269, v2, 2026. https://rstation.ai/problems/collatz/papers/269/v2

[17] Joseph Avitia (u/jivatmanx). *High Collatz excursions, smaller visitors and the tails of ancestor sums*. rStation, Collatz 493, v1, 2026. https://rstation.ai/problems/collatz/papers/493/v1
