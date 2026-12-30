# Bohr-Compactification Density, Weyl Polynomial Equidistribution, and Universal Beatty Sufficiency for Collatz Backward Trees

## Abstract

Which arithmetic and fractional-part targets can be reached by tracing Collatz steps backward from a fixed root? A single doubling ray can leave permanent gaps on zero-dimensional Liouville and Sturmian phases, and normality-based arguments face open base-two questions for $\sqrt2$, $\varphi_{\mathrm g}$, $\pi$, and Euler's number. Instead, five-point pigeonholing and exact doubling place a factor of magnitude at most $1/\sqrt2$ in each prescribed Fourier mode of a finite cube of odd ancestors. This gives multidimensional torus equidistribution without ergodic or compactness arguments.

The construction works in every arithmetic progression, yields full Bohr density with exactly the odd half for odd ancestors, and hits every Beatty sequence, independent Beatty intersections in progressions, and nonempty Bohr sets. Layered differencing extends it to mixed-degree polynomial tuples whose nonzero integer combinations have an irrational nonconstant coefficient, giving Heilbronn–Davenport fractional-part sufficiency. For every admissible odd multiplier and shift, membership in the clopen lifting domain is equivalent to uncountable Liouville closure, hitting every irrational Beatty sequence, and polynomial equidistribution in every dyadic progression. The domain distinguishes dead classes modulo $7$, traps at root $1$ for multipliers $21$, $1093$, and $3511$, and live roots $22$, $1094$, and $3512$ respectively, with root $1$ alive for multiplier $63$. We obtain discrepancy below $7/M_0$ in dimension $O(M_0\log M_0)$, effective Diophantine hitting heights, and countable polynomial Liouville closures at every bounded odd depth.

The classical results hold separately in each backward tree rooted prime to $3$. They do not establish universal convergence to $1$, exclude nontrivial positive cycles, or rule out divergent positive orbits.

## 1. Positioning

Monks [1] established sufficiency criteria for arithmetic progressions. Monks et al. [2] studied the distribution of arithmetic sequences in the Collatz graph and established backward-tree progression hitting. The quantitative work in [15] bounds the height needed to hit a prescribed class and derives Beatty sufficiency under a strong approximation hypothesis. Andaloro [3] studies total stopping times. Terras [10] develops parity coding, and Lagarias [11] surveys the problem and its generalizations.

Weyl [4] established polynomial equidistribution, Heilbronn [7] studied quadratic fractional parts, and [5] treats uniform distribution and the Erdős–Turán discrepancy inequality. Furstenberg [6] studies disjointness in ergodic theory. Beatty [8] posed the complementary sequences problem, and Wythoff [9] identified the complementary sequences that describe the losing positions in his game.

The coalescence and lifting classification in [12] studies how the lifting defect controls odd depth. The multi-prime lifting work in [14] develops the stabilized lifting domain. The additive rigidity and equal-clock difference bases in [13] concern forward-invariant sets. The uniquely ergodic sampling result in [16] applies to a classical tree $\mathcal B(n)$ because its indicator agrees at $x$ and $T(x)$ except possibly at $x=n$. The linear lower bound for predecessor counts in [17] then permits normalization by the size of the tree sample, giving a route to qualitative distribution. The existing sampling result concerns the classical case. Here the finite cubes give quantitative control in prescribed progressions and apply also to generalized maps on their lifting domains.

Lemma 4.1 supplies progression hitting directly, Section 6.1 proves the lifting criterion, and Section 6.2 derives the discrepancy estimate. Theorems 1–4, Theorem 5(a) and (c), and Theorem 5(b) with $Q_1=1$ are self-contained. The sole external theorem invoked in the proofs is [15, Theorem 2], for the optional explicit height bound in Theorem 5(b) when $Q_1>1$. The finite certificates illustrate the constructions.

### 1.1. Notation and conventions

| Symbol | Meaning |
| --- | --- |
| $T$, $C$ | On positive integers both halve even inputs. On odd inputs $T(x)=(3x+1)/2$ and $C(x)=3x+1$. |
| $T_{a,b}$ | $x/2$ for even $x$ and $(ax+b)/2$ for odd $x$, with odd $a\ge3$, nonzero odd $b$, and $\gcd(a,b)=1$. Extend the formula to all integers when checking parity. |
| $n,\mathcal B_{a,b}(n)$ | Positive root and the set of positive integers $x$ for which some $L\ge0$ satisfies $T_{a,b}^L(x)=n$ with all iterates through time $L$ positive. |
| $\mathcal B(n),\mathcal B_{\rm odd}(n)$ | The tree $\mathcal B_T(n)=\mathcal B_{3,1}(n)$ and its odd elements. Use $\mathcal B_C(n)$ for unaccelerated ancestry. |
| $\mathcal B_{a,b,\le K}(n)$ | Ancestors with a positive path to $n$ containing at most $K$ odd steps. Suppress $a,b$ for the classical map. |
| $c,Q,e,v,Q_1$ | Residue and modulus of $c+Q\mathbb Z$, with $Q=2^e3^vQ_1$ and $\gcd(Q_1,6)=1$. |
| $d,D,\mathbf P$ | Dimension of $\mathbb T^d=(\mathbb R/\mathbb Z)^d$, degree bound, and polynomial tuple $(P_1,\ldots,P_d)$. |
| $\boldsymbol\theta,e(u),\|u\|_{\mathbb T},\{u\}$ | Real phase vector, $\exp(2\pi i u)$, distance to $\mathbb Z$, and $u-\lfloor u\rfloor$. |
| $\phi(m),\varphi_{\mathrm g}$ | Euler's totient and the golden ratio $(1+\sqrt5)/2$. |
| $B(\alpha,\beta)$ | $\{\lfloor\alpha m+\beta\rfloor:m\in\mathbb Z_{\ge1}\}$ for $\alpha>1$ and $\beta\in\mathbb R$. |
| $\theta_{\rm Lio},\theta_{\rm Fib}$ | $\sum_{r\ge1}2^{-r!}$ and $\sum_{r\ge1}f_r2^{-r}$, where $f_1f_2\cdots=10110101\cdots$ is fixed by $1\mapsto10,\ 0\mapsto1$. |
| $o_m(2)$ | Order of $2$ modulo odd $m$, with $o_1(2)=1$. |
| $r_a,\alpha_p,\beta_p,a^*,K_a$ | $o_a(2)$, $v_p(a)$, $v_p(2^{r_a}-1)$, $\prod_{p\mid a}p^{\beta_p}$, and $\max_{p\mid a}\lceil\beta_p/\alpha_p\rceil$. |
| $\mathbb Z_a,\mathcal U_{a,b}$ | $\varprojlim_\ell\mathbb Z/a^\ell\mathbb Z$ and the clopen domain given by the residue set $S_{K_a}$ defined in Section 6.1. |
| $M,\Delta_i,k,\mathcal H$ | Largest vertex, positive steps, dimension of a cube, and $\{M-\sum_{i=1}^k\varepsilon_i\Delta_i:\boldsymbol\varepsilon\in\{0,1\}^k\}$. |
| $\lambda_{\mathcal H},\lambda_{\mathcal H,\mathbf P}$ | The uniform vertex measure pushed forward by $z\mapsto z\boldsymbol\theta$ or $z\mapsto\mathbf P(z)$ modulo $\mathbb Z^d$. Use $\widehat\lambda(\mathbf m)=\int e(\mathbf m\cdot\mathbf t)\,d\lambda(\mathbf t)$. |
| $M_0,R,\operatorname{disc}$ | Frequency cutoff, repetitions of an assigned mode, and supremum of absolute interval errors for circular arcs. |

Each odd $T$ step is two $C$ steps and each even step is one, so $\mathcal B_T(n)\subseteq\mathcal B_C(n)$. The only intermediate point skipped by $T$ is the even value $3x+1$ on an odd step. For odd $n$ every visit to $n$ survives, proving equality. Density, equidistribution by the stated finite measures, and hitting therefore transfer to $C$.

Odd depth means the maximum available number of odd steps in positive paths, allowing cycles to repeat, with unbounded depth when there is no maximum. A sufficient set here hits every classical tree rooted prime to $3$. If convergence is proved for every start in that set, then it follows for every positive start. Each positive multiple of $3$ reaches a root prime to $3$ after its initial halvings and one odd step.

## 2. Main results

**Theorem 1 (real-torus equidistribution on odd cubes).** Let $3\nmid n$ and assume $1,\theta_1,\ldots,\theta_d$ are linearly independent over $\mathbb Q$. For every integer $M_0\ge1$ and $\varepsilon>0$, choose an integer $R\ge1$ with $2^{-R/2}<\varepsilon$. There is an explicit cube $\mathcal H\subseteq\mathcal B_{\rm odd}(n)$ with $k=R((2M_0+1)^d-1)$, distinct vertices, and $\Delta_i>\sum_{s<i}\Delta_s$. It satisfies
$$
\max_{1\le\|\mathbf m\|_\infty\le M_0}|\widehat{\lambda_{\mathcal H}}(\mathbf m)|\le 2^{-R/2}<\varepsilon.
$$
In particular $\mathcal B_{\rm odd}(n)\boldsymbol\theta$ is dense modulo $\mathbb Z^d$.

**Theorem 2 (simultaneous torus and residue equidistribution).** Under the same independence and root hypotheses, let $Q\ge1$ and $c\in\mathbb Z$.

(a) For every $M_0\ge1$ and $\varepsilon>0$ there is an explicit cube with distinct vertices in $\mathcal B(n)\cap(c+Q\mathbb Z)$ and the bound of Theorem 1. The phase image of that fiber is dense in $\mathbb T^d$.

(b) Under the canonical embedding $\iota$ into $b\mathbb Z$, the closure of $\iota(\mathcal B(n))$ is all of $b\mathbb Z$. The closure of $\iota(\mathcal B_{\rm odd}(n))$ is the clopen half $\{\eta:\eta(1/2\bmod1)=-1\}$, of Haar measure $1/2$.

(c) Every Beatty sequence, every intersection of finitely many Beatty sequences with an arithmetic progression for which $1,\alpha_1^{-1},\ldots,\alpha_d^{-1}$ are independent, and every Bohr neighborhood having nonempty intersection with the progression, hits each such tree infinitely often. For dependent slopes, refine the progression by the denominators of the rational inverse slopes and retain the classes satisfying their Beatty phase conditions. The intersection is sufficient exactly when some retained class meets all the open irrational phase conditions in its induced torus fiber. Endpoint exceptions in irrational coordinates affect at most finitely many integers.

**Theorem 3 (mixed-degree polynomial equidistribution).** Let $3\nmid n$, $Q\ge1$, $c\in\mathbb Z$, and $d,D\ge1$. Suppose $\mathbf P\in\mathbb R[X]^d$ has degrees at most $D$ and every nonzero $\mathbf m\in\mathbb Z^d$ gives $\mathbf m\cdot\mathbf P$ with an irrational nonconstant coefficient. For every $M_0\ge1$ and $\varepsilon>0$ there is an explicit cube $\mathcal H\subseteq\mathcal B(n)\cap(c+Q\mathbb Z)$ with distinct vertices and
$$
\max_{1\le\|\mathbf m\|_\infty\le M_0}|\widehat{\lambda_{\mathcal H,\mathbf P}}(\mathbf m)|<\varepsilon.
$$
Its ambient tree fiber has dense polynomial image in $\mathbb T^d$.

**Corollary 3.1 (Heilbronn–Davenport sets).** Under Theorem 3's polynomial hypotheses, every set $(c+Q\mathbb Z)\cap\{x\ge1:P_j(x)\bmod1\in I_j\text{ for all }j\}$, with nonempty open arcs $I_j$, is sufficient. This includes $\{x\ge1:\{\alpha x^D+\beta\}\in I\}$ for irrational $\alpha$ and $D\ge1$.

**Theorem 4 (four equivalent conditions for odd multipliers).** Let $a,b$ satisfy Section 1.1 and $n\ge1$. The following are equivalent.

1. $n\in\mathcal U_{a,b}$, or equivalently its positive tree has unbounded odd depth.
2. The closure of $\mathcal B_{a,b}(n)\theta_{\rm Lio}\bmod1$ is uncountable.
3. The tree hits every irrational Beatty sequence $B(\alpha,\beta)$.
4. For every $e\ge0$, $c\bmod 2^e$, polynomial tuple with the hypotheses of Theorem 3, cutoff $M_0\ge1$ and $\varepsilon>0$, there is a finite cube in $\mathcal B_{a,b}(n)\cap(c+2^e\mathbb Z)$ with the same Fourier bound as in Theorem 3. The polynomial image in each indicated progression is dense.

Outside $\mathcal U_{a,b}$ the odd depth is at most $K_a-1$. For every integer $D\ge1$ the closure of $\{\theta_{\rm Lio}x^D\bmod1:x\in\mathcal B_{a,b}(n)\}$ is then countable, of Hausdorff dimension zero and empty interior. There is an irrational Beatty sequence disjoint from that tree.

**Theorem 5 (discrepancy, effective heights, and finite-depth obstruction).** Let $3\nmid n$, let $c+Q\mathbb Z$ be any progression, and let $\theta$ be irrational.

(a) For any $M_0\ge1$, put $R=\lceil2\log_2(2M_0(1+\log M_0))\rceil$ and $k=M_0R$. The construction of Theorem 2 with positive modes alone gives a cube with $\operatorname{disc}(\mathcal H\theta\bmod1)<7/M_0$. Its $3^k$ differences have unique signed digit expansions with digits in $\{-1,0,1\}$, of ordered-pair multiplicity $2^{\#\{i:\sigma_i=0\}}$.

(b) Suppose $\|q\theta\|_{\mathbb T}\ge c_0q^{-\kappa}$ for $q\ge1$, with $c_0\in(0,1]$ and $\kappa\ge1$. If $Q_1=1$, and $k_0$ is the weight of the $e$-bit prefix of $c$, the cube in (a) can be chosen with
$$
\begin{aligned}
\log_2(\max\mathcal H)\le{}&(\kappa+1)^{k+1}
 (e+10\cdot3^{k_0+k+v-1}+\kappa\log_2 M_0+\log_2(1/c_0))\\
 &+2\cdot3^{k_0+k+v-1}+(k_0+k)\log_2 3+\log_2 n+2.
\end{aligned}
$$
For $\theta=1/\alpha$ and $M_0=\lceil7\alpha\rceil$, the height estimate in Section 6.2 gives an explicit upper bound for a Beatty hit, including positive shifts $\beta$. Section 6.2 gives the auxiliary-modulus version as well.

(c) For any positive $n$, $K\ge0$ and $D\ge1$, the closure of $\{\theta_{\rm Lio}x^D\bmod1:x\in\mathcal B_{\le K}(n)\}$ is countable and has Hausdorff dimension zero and empty interior. For each $K$, some irrational Beatty sequence misses $\mathcal B_{\le K}(n)$ entirely.

## 3. Parity words and real-torus equidistribution

**Lemma 3.1 (inversion and positivity).** Let $a\ge3$ and $b\ne0$ be odd integers. For a word $w\in\{0,1\}^L$ of weight $k'$ with ones at $j_0<\cdots<j_{k'-1}$, use the numerator $n_a(w)=\sum_{r=0}^{k'-1}a^{k'-1-r}2^{j_r}$. If integers $z_w,x$ satisfy $a^{k'}z_w+b n_a(w)=2^Lx$, the integer orbit from $z_w$ follows $w$ exactly and ends at $x$. Conversely, a path following $w$ satisfies that identity. If $x\ge |b|a^{k'}$, all iterates are positive.

For $L=0$ the equation is $z_w=x$. For $L>0$, write $w'$ for the suffix after the first bit. If the first bit is zero then $n_a(w)=2n_a(w')$, so the equation forces $z_w$ even and dividing by two gives the same equation for $z_w/2$ and $w'$. If the bit is one then $n_a(w)=a^{k'-1}+2n_a(w')$, so $z_w$ is odd and the new equation after division by two is $a^{k'-1}(az_w+b)/2+b n_a(w')=2^{L-1}x$. Induction proves the forward claim, and reversing those substitutions proves the converse.

At time $j<L$ use the suffix of length $L-j$, weight $k'_j$, and positions measured from $j$. Its numerator is nonnegative and strictly less than $a^{k'_j}2^{L-j-1}$ because the sum of the weights $1+a+\cdots+a^{k'_j-1}$ is less than $a^{k'_j}$. For $b>0$, $2^{L-j}x$ exceeds the shift times this numerator. For $b<0$, subtracting $b$ times the numerator can only increase $2^{L-j}x$. Dividing by $a^{k'_j}$ gives strict positivity, and $x>0$ handles $j=L$.

**Lemma 3.2 (embedding with a fixed odd prefix).** Let $3\nmid n$, $k\ge1$, and $0<j_1^{(0)}<j_1^{(1)}<\cdots<j_k^{(0)}<j_k^{(1)}<L$, with $P_i=\phi(3^{i+1})=2\cdot3^i$ dividing each separation. With one fixed odd position at zero and one chosen from each pair, there is a common positive endpoint on the doubling ray of $n$. The resulting odd ancestors form a cube with steps $\Delta_i=(2^{j_i^{(1)}}-2^{j_i^{(0)}})/3^{i+1}$ and $\Delta_i>43000\sum_{s<i}\Delta_s$ for $i\ge2$.

Indeed, $2$ generates the units modulo $3^\ell$. The order modulo $3$ is $2$, and $v_3(4^h-1)=1+v_3(h)$ for $h\ge1$. To see this, for an exponent prime to $3$ the geometric sum is a unit modulo $3$. Cubing $1+u$ with $3\mid u$ increases the valuation of $u$ by one by the binomial expansion. Iterating yields the order $2\cdot3^{\ell-1}$, equal to the number of units. With
$$
r=3^k+\sum_{i=1}^k3^{k-i}2^{j_i^{(0)}}\equiv 2^{j_k^{(0)}}\pmod3,
$$
choose $x=2^s n\ge3^{k+1}$ with $2^Lx\equiv r\bmod3^{k+1}$, increasing $s$ by order multiples as needed. The order condition makes each change in the numerator divisible by $3^{k+1}$, and gives the asserted positive integer step after division. Lemma 3.1 now gives odd ancestors at all vertices.

For use with other prefixes, suppose steps have the form
$$
\Delta_i=\frac{\lvert b\rvert\,2^{j_i^{(0)}}(2^{j_i^{(1)}-j_i^{(0)}}-1)}{a^{k_0+i}},
$$
with ordered pairs and periods $P_i$. Then $\Delta_i/\Delta_{i-1}>2(2^{P_i}-1)/a$ since $j_i^{(0)}\ge j_{i-1}^{(1)}+1$. If the latter bound exceeds $11$ for $i\ge2$, induction gives $\Delta_i>10\sum_{s<i}\Delta_s$. Indeed at $i=2$ the previous sum is just $\Delta_1$, and at later steps the sum through $i-1$ is less than $1.1\Delta_{i-1}$. For the stated odd prefix, $P_i\ge18$ for $i\ge2$, giving a ratio to the entire previous sum greater than $2(2^{18}-1)/(3\cdot1.1)>43000$. For the classical prefix of weight zero the minimum is $P_2=6$, still giving more than $10$. In the generalized construction below $P_i\ge a\phi(a)\ge2a$ for $i\ge2$. For $a\ge3$, $2^{2a}/(2a)\ge64/6>10$, and $2(2^{2a}-1)/a\ge 2(2^{2a}/(2a))>11$. In each case the largest differing binary digit dominates the lower steps, proving vertex distinctness.

**Lemma 3.3 (five points and doubling).** Let $B\ge2$ be an integer, $\omega$ irrational and $N_0\ge0$ an integer. There exist $0\le t_0<t_1\le4$ and a unique positive doubling exponent for that pair such that, for $\gamma=(B^{N_0+t_1}-B^{N_0+t_0})\omega$,
$$
0<\delta=\|\gamma\|_{\mathbb T}<1/4,\qquad
\|2^r\gamma\|_{\mathbb T}=2^r\delta\in[1/4,1/2).
$$
In particular $\lvert\cos(\pi\,2^r\gamma)\rvert\le1/\sqrt2$.

The five fractional parts are distinct because equality would make a nonzero integer multiple of $\omega$ integral. Two belong to the same half-open quarter of the circle. Their distance is positive and less than $1/4$. Take the first doubling to attain $1/4$. The previous doubled value is below $1/4$, so the new one is below $1/2$. Every later value of $2^r\delta$ is at least $1/2$, proving uniqueness for the stated interval. Write $\gamma=h\pm\delta$ with $h\in\mathbb Z$. Through the chosen doubling the signed remainder has magnitude below $1/2$, so the nearest integer is precisely $2^rh$ and there is no wrap. The cosine bound follows from monotonicity on the quarter-to-half interval.

**Proof of Theorem 1.** Assign $R$ coordinates to each nonzero frequency in the cube of cutoff $M_0$. At coordinate $i$ put $B=2^{P_i}$, $\omega=(\mathbf m\cdot\boldsymbol\theta)/3^{i+1}$, and $N_0=\lfloor j_{i-1}^{(1)}/P_i\rfloor+1$, starting with boundary zero. Independence makes $\omega$ irrational. Choose the pair and doubling exponent from Lemma 3.3 and take $j_i^{(\ell)}=P_i(N_0+t_\ell)+r$ for $\ell=0,1$. Both positions exceed the previous boundary and their difference is a multiple of $P_i$. Apply Lemma 3.2 with $L=j_k^{(1)}+1$. Independent binary choices give
$$
|\widehat{\lambda_{\mathcal H}}(\mathbf m)|
=\prod_{i=1}^k\left|\frac{1+e(-\Delta_i\,\mathbf m\cdot\boldsymbol\theta)}{2}\right|
=\prod_{i=1}^k|\cos(\pi\Delta_i\,\mathbf m\cdot\boldsymbol\theta)|.
$$
The assigned factors are at most $1/\sqrt2$ and the rest at most one.

For density, choose a nonnegative continuous function supported in a given open box with positive integral. The kernel $F_{M_0}(\mathbf t)=\prod_{\ell=1}^d\sum_{|m|\le M_0}(1-|m|/(M_0+1))e(mt_\ell)$ is a product of normalized squared geometric sums, so is nonnegative with integral one. Off any neighborhood of zero, its integral tends to zero by the geometric-sum bound in a coordinate bounded away from zero. Uniform continuity therefore makes convolution by $F_{M_0}$ uniformly approximate the function. At a fixed sufficiently large cutoff, choose the Fourier error so the error in integrating that finite convolution is less than one quarter of the positive integral. The uniform approximation can also be made within one quarter of that integral. The cube average of the original function is positive, so a vertex lies in the box.

The construction needs only irrationality of the assigned linear forms, bypassing base-two normality for $\sqrt2$, $\varphi_{\mathrm g}$, $\pi$, and Euler's number when used as individual phases.

## 4. Residue fibers, Bohr density, and Beatty sets

### 4.1. Simultaneous progression and torus control

**Lemma 4.1 (self-contained progression hitting).** Let $n\ge1$ with $3\nmid n$, and let $Q_1\ge1$ with $\gcd(Q_1,6)=1$. For every $u\ge1$ and every integer $R$ with $3\nmid R$, there is $x_0\in\mathcal B(n)$ with $x_0\equiv R\pmod{3^u Q_1}$.

**Proof.** Let $E$ be the closure of the diagonal image of $\{x\in\mathcal B(n):3\nmid x\}$ in $\mathbb Z_3^\times\times(\mathbb Z/Q_1\mathbb Z)$, with the $3$-adic and discrete topologies. Write $F(a)=\{r:(a,r)\in E\}$. Thus $(a,r)\in E$ exactly when for every $u\ge1$ an ancestor matches $a\bmod 3^u$ and $r\bmod Q_1$.

**Doubling.** If $(a,r)\in E$, pick a matching ancestor $x$ at precision $3^u$. Then $2x$ matches $(2a,2r)$. Also put $P_u=\operatorname{lcm}(\phi(3^u),o_{Q_1}(2))$. The ancestor $2^{P_u-1}x$ matches $(2^{-1}a,2^{-1}r)$ since $2^{P_u}$ is $1$ modulo both moduli. This works for every $u$, so $F(2a)=2F(a)$.

**Odd inverse.** Given $z\in\mathbb Z_3^\times$ and $r\in F(1+3z)$, choose a matching $x$ at precision $3^{u+1}$. Then $2^{P_{u+1}}x$ still matches $(1+3z,r)$ at that precision. Since $P_{u+1}\ge6$, $y=(2^{P_{u+1}}x-1)/3$ is a positive odd integer with $T(y)=2^{P_{u+1}-1}x\in\mathcal B(n)$. It satisfies $y\equiv z\pmod{3^u}$ and $y\equiv 3^{-1}(r-1)\pmod{Q_1}$. As $u$ was arbitrary, $3^{-1}(F(1+3z)-1)\subseteq F(z)$.

**Nonemptiness.** The fiber over $n$ contains $n\bmod Q_1$, so doubling gives nonempty fibers over $2^s n$ for $s\ge0$. These points are dense by the unit group calculation of Lemma 3.2. The projection of the closed set $E$ onto $\mathbb Z_3^\times$ is closed, since it is the finite union of its closed slices at each residue modulo $Q_1$. Thus every fiber is nonempty.

**Local constancy.** Choose $a_*$ with minimal fiber size $k$. For each $r\notin F(a_*)$, closedness of $E$ gives a level $u_r\ge1$ on whose ball about $a_*$ the residue $r$ is absent. Let $u_0$ be the maximum of $1$ and these levels. On the ball $a_*+3^{u_0}\mathbb Z_3$ every fiber lies in $F(a_*)$ and hence equals it by minimality. Multiplication by each $2^s$ transports this ball and its constant fiber by the doubling law. The image balls cover $\mathbb Z_3^\times$ by Lemma 3.2. Thus every fiber has size $k$, and $F(a)$ depends only on $a\bmod 3^{u_0}$.

**Downward induction.** The odd inverse inclusion is now equality, because $3$ is invertible modulo $Q_1$ and both sides have size $k$. If $F$ depends only on the class modulo $3^v$ with $v\ge1$, then $z\equiv z'\pmod{3^{v-1}}$ gives $1+3z\equiv 1+3z'\pmod{3^v}$, so the equality gives $F(z)=F(z')$. Induction down to $v=0$ gives a single common fiber $F$.

**Commutator.** On $\mathbb Z/Q_1\mathbb Z$ the bijections $A(r)=2r$ and $B(r)=3r+1$, and their inverses, preserve $F$ by the two laws. Their commutator sends $r$ to $2(3\cdot2^{-1}\cdot3^{-1}(r-1)+1)=r+1$. Therefore $F+1=F$, and nonemptiness forces $F=\mathbb Z/Q_1\mathbb Z$. Now $(R,R\bmod Q_1)\in E$, and the defining closure condition gives $x_0$ at the desired precision by the Chinese remainder theorem. $\square$

Backward-tree progression hitting was established in [2], with quantitative bounds in [15]. Lemma 4.1 makes the proofs of Theorems 1–4 and 5(a), (c) independent of those progression-hitting results.

The first $e$ parity bits of an integer depend only on its class modulo $2^e$. Indeed, two integers congruent modulo $2^e$ have the same first bit, and their images differ by a multiple of $2^{e-1}$. Induction gives the whole word. Conversely, Lemma 3.1 applied forwards gives $a^{k_0}z+b n_a(w_0)\equiv0\pmod{2^e}$ for any start with this prefix, which specifies a unique residue because $a$ is odd. This proves the parity-prefix assertion for both the classical and the generalized maps.

In the classical case choose the prefix $w_0$ of $c\bmod 2^e$ and let $k_0$ be its weight. For the free coordinates take ordered absolute positions $j_i^{(0)},j_i^{(1)}\ge e$ with separations divisible by
$$
P_i=\operatorname{lcm}\bigl(\phi(3^{k_0+i+v}),o_{Q_1}(2)\bigr).
$$
These periods are independent of the eventual dimension. Writing $n(w)=n_3(w)$, the low word has numerator
$$
n(w_{\rm low})=3^k n(w_0)+\sum_{i=1}^k3^{k-i}2^{j_i^{(0)}}.
$$
The free positions are absolute. Changing coordinate $i$ increases this numerator by $3^{k_0+k}\Delta_i$, where
$$
\Delta_i=\frac{2^{j_i^{(1)}}-2^{j_i^{(0)}}}{3^{k_0+i}}.
$$
The periods ensure divisibility of the numerator of $\Delta_i$ by $3^{k_0+i+v}Q_1$, and the starting position ensures its divisibility by $2^e$. Hence $Q\mid\Delta_i$.

Set $L=j_k^{(1)}+1$, and put $R_0=n(w_{\rm low})+3^{k_0+k}c$. The last free term gives $R_0\equiv 2^{j_k^{(0)}}\pmod3$, including when $c$ is a multiple of $3$. We require
$$
2^L x_0\equiv R_0\pmod{3^{k_0+k+v}Q_1},
\qquad x_0\in\mathcal B(n).
$$
When $Q_1=1$ take $x_0=2^s n$ using the unit group calculation in Lemma 3.2. When $Q_1>1$, apply Lemma 4.1 with $u=k_0+k+v\ge1$ and the unit residue $2^{-L}R_0\bmod 3^uQ_1$. An explicit search can enumerate finite inverse paths in increasing length until it finds a match. Each length has finitely many paths, and Lemma 4.1 guarantees termination. Set $P^*=\operatorname{lcm}(\phi(3^{k_0+k+v}),o_{Q_1}(2))$ and take $x=2^{tP^*}x_0\ge3^{k_0+k}$. These halvings preserve ancestry and the congruence.

Division of $2^Lx-n(w_{\rm low})$ by $3^{k_0+k}$ gives an integer vertex congruent to $c\bmod 3^vQ_1$. The other vertices differ by multiples of $Q$. Lemma 3.1 gives positive paths to $x$ with prefix $w_0$, hence residue $c\bmod 2^e$ as well. Apply the ordering and ratio argument of Section 3. Use Lemma 3.3 as in Theorem 1 with $\omega=(\mathbf m\cdot\boldsymbol\theta)/3^{k_0+i}$ and initial boundary $e-1$. The cosine product and Fejér argument prove Theorem 2(a). The same construction can increase the smallest vertex beyond any given threshold by increasing $t$. The bounds on Fourier magnitudes survive this change.

### 4.2. Finite character tests for Bohr density

Use the model $b\mathbb Z=\operatorname{Hom}(\mathbb T_{\rm disc},\mathbb S^1)$ with pointwise convergence, in which $\iota(z)(\tau)=e(z\tau)$. For a finite list of tested characters $\tau_s$ choose real lifts $\widetilde\tau_s$ and put $G=\mathbb Z+\sum_s\mathbb Z\widetilde\tau_s$. The rational subgroup $G\cap\mathbb Q$ is finitely generated as a subgroup of a finitely generated abelian group. Taking a common denominator for its generators shows that it is $(1/Q)\mathbb Z$ for some positive $Q$. The quotient $G/(G\cap\mathbb Q)$ is finitely generated and torsion free, because a real number with a nonzero integer multiple in $\mathbb Q$ is rational. Lift a basis of the free quotient to obtain
$$
G=\frac1Q\mathbb Z\oplus\bigoplus_{j=1}^{d}\mathbb Z\theta_j.
$$
A rational relation among $1,\theta_1,\ldots,\theta_d$ would give an integer relation in the quotient after clearing denominators. Hence they are independent.

The tested homomorphism, pulled back from $G/\mathbb Z$, specifies a value $e(c/Q)$ at $1/Q$ and values $e(u_j)$ at $\theta_j$. Express every $\widetilde\tau_s$ in the displayed basis. Each test is satisfied by matching $c\bmod Q$ and approximating the $u_j$ sufficiently closely, by continuity of the finite integer linear combinations. Theorem 2(a) does this, with an arbitrary extra irrational coordinate if $d=0$. For the odd half include $1/2$ among the tests. Then $Q$ is even and matching the value $-1$ forces $c$ odd. This gives exact density in the odd half. Evaluation at $1/2$ has two clopen fibers exchanged by translation by $\iota(1)$, so each has Haar measure $1/2$. This proves (b). The same argument matches any explicit progression by including $1/Q$ for its prescribed modulus among the tests. Given a point of the positive-integer Bohr neighborhood in that progression, use its evaluations for the finite approximation. The free endpoint elevation gives arbitrarily large hits.

### 4.3. Beatty membership and dependence

For $x>\beta$, put $u=(x-\beta)/\alpha$. The floor condition is equivalent to $u\le m<u+1/\alpha$, with $m\ge1$. Since $u>0$ and $1/\alpha<1$, the only possible integer is $\lceil u\rceil$. Thus the exact phase criterion is
$$
\{u\}\in \{0\}\cup(1-1/\alpha,1).
$$
At $1-1/\alpha$ the candidate is the excluded right endpoint of the interval for $m$. At $0$ the candidate is its included left endpoint. There are no hits with $x\le\beta$ because $\alpha>1$. For irrational $\alpha$ the phase $0$ occurs at most once among the integers. For rational $\alpha=p/q$ in lowest terms, fixing any $m_0\ge1$ gives the progression tail $p\ell+\lfloor\alpha m_0+\beta\rfloor$ for $\ell\ge0$. The preceding progression construction hits it arbitrarily far out. For irrational $\alpha$, the open phase interval has positive length and the torus argument gives infinitely many hits with $x>\beta$. For independent inverse slopes all the strict conditions form a nonempty open product box in the specified residue.

For dependent slopes, refine the original progression by the denominators of rational inverse slopes. On each refined progression the rational coordinates are constant and their exact endpoint tests determine whether the class is retained. For the remaining coordinates use the finite frequency decomposition in Section 4.2, refining again by its rational denominator. In each resulting class, the image of the free torus under the affine expressions for the phases is the induced fiber. The strict irrational tests pull back to an open subset. If it is nonempty in any retained class, Theorem 2(a) and elevation give infinitely many hits per tree. Otherwise all hits must be among the finitely many integer exceptions with an irrational phase equal to zero. A finite set cannot hit all trees rooted prime to $3$: for any root $n$ prime to $3$, the forward path from a fixed positive integer visits only finitely many of the roots $2^s n$. Before the first visit to $n$ it has only finitely many steps once it reaches any such root, and any later visit to one of these roots forces a return to $n$ and hence a finite cycle. Taking the union of the finite lists for the specified starts gives the claim.

For complementary irrational slopes with inverse slopes $\omega$ and $1-\omega$, and zero shifts, the two phases at a positive integer sum to one, while the two strict lower endpoints also sum to one. This rules out common hits, including the Wythoff slopes $\varphi_{\mathrm g},\varphi_{\mathrm g}^2$. For $\varphi_{\mathrm g}$ and $\sqrt2$ the inverse slopes are independent with $1$: a rational relation would put a nonzero rational multiple of $\sqrt 2$ in $\mathbb Q(\sqrt5)$, or vice versa. These are distinct quadratic fields, as seen by squaring an expression $\sqrt2=u+v\sqrt5$ with $u,v$ rational. In particular the joint Beatty intersection in $9+30\mathbb Z$ is sufficient. This completes Theorem 2.

## 5. Layered Weyl differencing

For each $\mathbf m$ in the finite frequency set $F=\{\mathbf m\in\mathbb Z^d:1\le\|\mathbf m\|_\infty\le M_0\}$ write $\mathbf m\cdot\mathbf P(X)=\sum_{h=0}^D c_h(\mathbf m)X^h$ and let $j(\mathbf m)$ be its highest irrational nonconstant degree. Let $Q_{\rm rat}$ be the least common multiple of all rational coefficient denominators above $j(\mathbf m)$, over $\mathbf m\in F$, taking the empty least common multiple as one.

Use the embedding of Section 4.1 with step divisibility by $\operatorname{lcm}(Q,Q_{\rm rat})$, employing that modulus's prime factors in the periods and its power of two as the initial lower bound for the free positions. Keep the prefix, base-point modulus, and residue from $Q$ alone. Those choices are compatible because all the resulting separations and starts still satisfy the original conditions. All vertices are congruent to $M\bmod Q_{\rm rat}$. A rational term of denominator dividing $Q_{\rm rat}$ is therefore constant modulo one across the cube. This leaves a polynomial of degree $j=j(\mathbf m)$ with leading coefficient $\alpha=c_j(\mathbf m)$ for the mode, up to a constant phase. When $Q_1=1$ the additional step divisibilities require only Euler periods and multiplicative orders, so the proof uses no auxiliary progression theorem even if $Q_{\rm rat}$ has primes greater than three.

Construct a dedicated block $I_{\mathbf m}=B_1\sqcup\cdots\sqcup B_j$ in its coordinate order. First choose $s$ pairs in each $B_1,\ldots,B_{j-1}$ with the required separations and ordering. Let $U_r$ denote the sum of steps selected by uniform independent bits in $B_r$, and let $U_r'$ be an independent copy. Put $h_r=U_r'-U_r$. Subset sums are distinct by Section 3, so $\Pr(h_r=0)=2^{-s}$. The union bound gives $\Pr(h_1\cdots h_{j-1}=0)\le(j-1)2^{-s}$.

Fix the coordinates outside $I_{\mathbf m}$, absorbing them into $z_{\rm ext}$. Write $p_{\mathbf m}$ for the retained degree-$j$ polynomial and $S$ for the conditional average of $e(p_{\mathbf m}(z_{\rm ext}-\sum_{r=1}^{j}U_r))$. For a function of absolute value one in independent block variables,
$$
\left|\mathbb E_{\text{other}}\mathbb E_{U_r} f\right|^2
\le \mathbb E_{\text{other}}\left|\mathbb E_{U_r}f\right|^2
=\mathbb E_{U_r,U_r'}\mathbb E_{\text{other}} f(U_r)\overline{f(U_r')}.
$$
At the first step apply this with $r=1$. Take absolute values on the inner mean. To iterate, square the bound and use Jensen on the previously duplicated variables, then apply the same inequality to the next block at each fixed set of earlier choices. If $\partial_h p(X)=p(X+h)-p(X)$, the two factors give the phase $\partial_{h_r}$ of the current polynomial at $z_{\rm ext}-U_r'-\sum_{\ell>r}U_\ell$ plus the previously fixed shifts. Thus after $j-1$ steps the remaining polynomial is $\partial_{h_{j-1}}\cdots\partial_{h_1}p_{\mathbf m}$ at a translate of $-U_j$. Expanding $(X+h)^\ell-X^\ell$ shows that one difference changes degree $\ell$ to at most $\ell-1$ and multiplies its leading term by $\ell h$. The final polynomial is linear with coefficient $j!\alpha h_1\cdots h_{j-1}$, also valid as a zero coefficient when some $h_r$ vanishes. Factoring the last block's independent average proves
$$
|S|^{2^{j-1}}\le
\mathbb E_{U_1,U_1',\ldots,U_{j-1},U_{j-1}'}
\prod_{i\in B_j}\left|\cos\bigl(\pi j!\alpha h_1\cdots h_{j-1}\Delta_i\bigr)\right|.
$$
For $j=1$ this is the linear product with no differencing and the empty product of increments equal to one.

The number of possible values of $H=j!h_1\cdots h_{j-1}$ is at most $3^{(j-1)s}$ because each signed difference uses $s$ ternary digits. With the preceding blocks fixed, allocate $R$ coordinates in $B_j$ to each nonzero $H$. Use Lemma 3.3 at coordinate $i$ with $B=2^{P_i}$ and $\omega=H\alpha/3^{k_0+i}$, choosing $N_0$ after the previous coordinate just as in Section 3. Each selected $H$ then has product at most $2^{-R/2}$. Choose $s,R$ with
$$
(j-1)2^{-s}+2^{-R/2}<\varepsilon^{2^{j-1}}.
$$
The right-hand side of the differencing bound is at most the left-hand side here, proving $|S|<\varepsilon$.

Stack the disjoint blocks for the finitely many modes before solving for the base point. The conditional estimate is uniform in the exterior shift because translations preserve the leading coefficient of the retained polynomial. Averaging the conditional bound gives the same Fourier estimate separately for each mode. The Fejér argument of Section 3 proves density and hence Theorem 3. To see that each open box has infinitely many preimages, remove the finitely many phase values of starts below an arbitrary threshold and apply density in a smaller nonempty box. In particular the polynomial fractional-part sets of Corollary 3.1 hit each tree, proving sufficiency.

## 6. Generalized maps and quantitative bounds

### 6.1. The alive domain and the bounded-depth obstruction

Write $a=\prod_{p\mid a}p^{\alpha_p}$ and $r_a=o_a(2)=\operatorname{lcm}_{p\mid a}o_{p^{\alpha_p}}(2)$. Then $\beta_p=v_p(2^{r_a}-1)\ge\alpha_p\ge1$. Put $a^*=\prod_{p\mid a}p^{\beta_p}$ and $K_a=\max_{p\mid a}\lceil\beta_p/\alpha_p\rceil\ge1$. Following the lifting classification in [12] and the stabilized domain in [14], define the residue set $S_{K_a}\subseteq(\mathbb Z/a^*\mathbb Z)^\times$ by
$$
S_{K_a}=\left\{b\sum_{u=1}^{K_a} a^{u-1}2^{-(e_1^*+\cdots+e_u^*)}\bmod a^*:\ e_1^*,\ldots,e_{K_a}^*\in\mathbb Z_{\ge1}\right\}.
$$
Since $a$ divides $a^*$, each such residue reduces to $b2^{-e_1^*}\bmod a$ and is a unit. The clopen set $\mathcal U_{a,b}$ is its inverse image under reduction from $\mathbb Z_a$ modulo $a^*$.

For necessity, let a positive path to $n$ have length $L$ and $m\ge K_a$ odd steps at $j_1<\cdots<j_m$. By Lemma 3.1,
$$
n=2^{-L}a^m x+b\sum_{r=1}^m a^{m-r}2^{j_r-L}.
$$
Reduce modulo $a^*$, where $2$ is invertible. Because $a^*\mid a^{K_a}$, the initial-value term and all summands with $r\le m-K_a$ vanish. Read the remaining positions backward. Set $e_1^*=L-j_m$ and $e_u^*=j_{m+2-u}-j_{m+1-u}$ for $2\le u\le K_a$. They are positive, and their partial sums are $L-j_{m+1-u}$. The surviving terms are precisely the defining residue of $S_{K_a}$. Thus off $\mathcal U_{a,b}$ all positive paths have odd depth at most $K_a-1$.

We next compute the powers of $2^{r_a}$ at every needed modulus. For $p\mid a$ write $2^{r_a}=1+p^{\beta_p}h$ with $p\nmid h$. If $p\nmid m$, the binomial expansion of $(1+p^{\beta_p}h)^m-1$ is congruent to $mp^{\beta_p}h\pmod{p^{\beta_p+1}}$, since the terms of degree at least two are multiples of $p^{2\beta_p}$. Its valuation is $\beta_p$. For $v\ge1$ and $p\nmid w$, the linear term in $(1+p^v w)^p-1$ is $p^{v+1}w$. For $2\le j\le p-1$, the coefficient $\binom pj$ is divisible by $p$, so the term of degree $j$ is divisible by $p^{1+2v}$, hence by $p^{v+2}$. The last term is divisible by $p^{pv}$, also a multiple of $p^{v+2}$ because $p\ge3$. Raising to $p$ therefore increases the valuation by one. Applying this $v_p(t)$ times after raising to $m=t/p^{v_p(t)}$ proves
$$
v_p(2^{r_a t}-1)=\beta_p+v_p(t)\qquad(t\ge1).
$$
For $W\ge K_a$, the condition $2^{r_a t}\equiv1\pmod{p^{W\alpha_p}}$ is equivalent to $p^{W\alpha_p-\beta_p}\mid t$. The Chinese remainder theorem gives order $\prod_{p\mid a}p^{W\alpha_p-\beta_p}=a^W/a^*$ modulo $a^W$. These powers lie in the kernel of reduction of units modulo $a^*$ because $2^{r_a}\equiv1\pmod{a^*}$. The kernel consists of the $a^W/a^*=\phi(a^W)/\phi(a^*)$ residues congruent to $1\bmod a^*$, all units since $a^W$ and $a^*$ have the same prime divisors. Thus the powers of $2^{r_a}$ fill the kernel.

Assume $n$ is in the domain and fix a matching gap list. Take the generalized length-$e$ prefix $w_0$ of $c$, of weight $k_0$. Factor $Q_{\rm rat}=2^{e_{\rm rat}}A_{\rm rat}Q_{\rm free}$ with every prime of $A_{\rm rat}$ dividing $a$, and with $Q_{\rm free}$ odd and coprime to $a$. Start the free positions at or beyond $\max(e,e_{\rm rat})$ and take
$$
P_i=\operatorname{lcm}\bigl(\phi(a^{k_0+i}A_{\rm rat}),o_{Q_{\rm free}}(2)\bigr).
$$
Use exactly the block arrangement of Section 5, assigning pairs via Lemma 3.3 with $\omega=\lvert b\rvert H\alpha/a^{k_0+i}$ when an assigned product $H$ is nonzero. Earlier unassigned differencing pairs can use any permitted separation. The positive step
$$
\Delta_i=\frac{|b|(2^{j_i^{(1)}}-2^{j_i^{(0)}})}{a^{k_0+i}}
$$
is divisible by $Q_{\rm rat}$ and $2^e$. The period and leading-digit bounds in Section 3 ensure $\Delta_i>10\sum_{s<i}\Delta_s$. The phases in Section 5 can thus be allocated before any endpoint is chosen.

Put $W=k_0+k+K_a$ and $L=j_k^{(1)}+1+\sum_{u=1}^{K_a}e_u^*$. Index the $W$ odd positions starting at one, and pin the last $K_a$ by setting the $(W+1-u)$-th position to $L-\sum_{v'=1}^u e_{v'}^*$. Their increasing order follows from positivity of the gaps, and the first of them is one greater than the last free right position. In $2^{-L}b n_a(w_{\rm low})$, each earlier odd position has a coefficient divisible by $a^{K_a}$. The pinned contributions, in reverse order, have coefficient $ba^{u-1}$ and the indicated power of $2^{-1}$. This makes $2^{-L}b n_a(w_{\rm low})\equiv n\pmod{a^*}$ independently of every free choice.

Since $n\bmod a^*\in S_{K_a}$, $n$ is a unit modulo $a^W$. Multiplying $2^{-L}b n_a(w_{\rm low})\equiv n\pmod{a^*}$ by $n^{-1}$ shows that the target ratio $n^{-1}2^{-L}b n_a(w_{\rm low})$ is $1\bmod a^*$, so it lies in the kernel just computed. Pick $t$ giving the target ratio and increase it by full periods until $x=2^{tr_a}n\ge |b|a^W$. All words give the same congruence $2^Lx\equiv b n_a(w)\pmod{a^W}$ because changing coordinate $i$ changes the shift term by $\pm a^W\Delta_i$. Lemma 3.1 gives positive integer paths for both signs of $b$. Every start has the prefix $w_0$. For positive $b$ the low word gives the top vertex. For negative $b$ complement all free bits so the cube is again parametrized by subtracting its positive steps from its largest vertex. This relabeling preserves independent uniform bits. The estimates of Section 5 now prove (4) from (1). Increasing $k$ or inserting extra free coordinates gives unbounded odd depth.

Apply (4) with $e=0$ and $P_1(X)=\theta_{\rm Lio}X$ to get (2), since the closure is the whole circle. With $P_1(X)=X/\alpha$ and irrational $\alpha>1$, the Beatty interval is open apart from the isolated endpoint test. Density gives infinitely many interior hits, so there is one with $x>\beta$. This proves (3).

**Lemma 6.1 (bounded-depth Liouville closure and Beatty avoidance).** For odd $a\ge3$, nonzero odd $b$ and positive $n$, fix an integer $K\ge0$. For each integer $D\ge1$ the closure of $\{\theta_{\rm Lio}x^D\bmod1:x\in\mathcal B_{a,b,\le K}(n)\}$ is compact and countable, with Hausdorff dimension zero and empty interior. Some irrational Beatty sequence is disjoint from $\mathcal B_{a,b,\le K}(n)$.

**Degree-$D$ closure.** Let $s\ge0$ be an integer, let $\ell\ge1$ be the smallest integer with $\ell!>s$, and set $q=\ell!-s\ge1$. Splitting the series on $\mathbb R$ gives
$$
2^s\theta_{\rm Lio}=M_s+2^{-q}+\delta_s,\qquad
M_s=\sum_{j=1}^{\ell-1}2^{s-j!}\in\mathbb Z_{\ge0}.
$$
Since $j!-(\ell+1)!\ge j-(\ell+1)$ for $j\ge\ell+1$,
$$
0<\delta_s=\sum_{j=\ell+1}^\infty2^{s-j!}
=2^{-q}\sum_{j=\ell+1}^\infty2^{\ell!-j!}
<\tfrac12\,2^{\ell!-(\ell+1)!}\sum_{u=0}^{\infty}2^{-u}
=2^{-\ell\cdot\ell!}.
$$
The strict inequality holds because some factorial gaps strictly exceed the corresponding index gaps. For $\ell=1$ we have $s=0$, $q=1$, and $\delta_0<1/2$. For $\ell\ge2$ the tail is at most $1/16$. In all cases $0<2^{-q}+\delta_s<1$, so $\{2^s\theta_{\rm Lio}\}=2^{-q}+\delta_s$.

As $s\to\infty$, $\ell\to\infty$ and $\delta_s\to0$. The set $A_0=\{0\}\cup\{2^{-q}:q\in\mathbb Z_{\ge1}\}$ is closed in $[0,1]$, so every limit along shifts tending to infinity belongs to $A_0$. Hence
$$
\widetilde E_{\rm Lio}=\{\{2^s\theta_{\rm Lio}\}:s\in\mathbb Z_{\ge0}\}\cup A_0
$$
is closed in $[0,1]$, compact, and countable. The binary expansion of $\theta_{\rm Lio}$ has infinitely many ones and unbounded zero gaps, so it cannot be eventually periodic. Thus $\theta_{\rm Lio}$ is irrational. Truncation at $\ell!$ has error less than $2^{1-(\ell+1)!}$ and reduced denominator $2^{\ell!}$, since the truncated numerator is odd. This also proves the Liouville property.

For $x\in\mathcal B_{a,b,\le K}(n)$, choose a path of length $L$ with $m\le K$ odd positions $j_1,\ldots,j_m$. Lemma 3.1 gives $a^m x=n2^L-b\sum_{r=1}^m a^{m-r}2^{j_r}$. Its $D$th power is
$$
a^{mD}x^D=\sum_\nu c_\nu 2^{S_\nu},\qquad
c_\nu=\binom{D}{\nu_0,\ldots,\nu_m}n^{\nu_0}\prod_{r=1}^m(-ba^{m-r})^{\nu_r},\qquad
S_\nu=\nu_0L+\sum_{r=1}^m\nu_r j_r .
$$
The sum runs over $\nu\in\mathbb Z_{\ge0}^{m+1}$ with $\sum_{r=0}^m\nu_r=D$. There are $\binom{m+D}{D}$ terms, with integer coefficients fixed by $(a,b,n,m,D)$ and nonnegative integer exponents. Write $2^{S_\nu}\theta_{\rm Lio}=M_\nu+z_\nu$ with $M_\nu\in\mathbb Z$ and $z_\nu=\{2^{S_\nu}\theta_{\rm Lio}\}\in\widetilde E_{\rm Lio}$. On $\mathbb R$ this gives
$$
\theta_{\rm Lio}x^D=\frac{R+\sum_\nu c_\nu z_\nu}{a^{mD}},\qquad
R=\sum_\nu c_\nu M_\nu\in\mathbb Z.
$$
Reducing $R$ to $c\in\{0,\ldots,a^{mD}-1\}$ modulo $a^{mD}$ changes the quotient by an integer. Thus the phase belongs to the continuous image of $\{0,\ldots,a^{mD}-1\}\times\widetilde E_{\rm Lio}^{\binom{m+D}{D}}$ under $(c,(z_\nu))\mapsto a^{-mD}(c+\sum_\nu c_\nu z_\nu)\bmod1$. The finite union of these compact countable images over $0\le m\le K$ is compact and countable. The phase closure is a closed subset of that union, so it is compact and countable, has Hausdorff dimension zero, and contains no arc.

**Uniform approximation and Beatty avoidance.** For an integer $N\ge2$, put $\theta_N=\sum_{j=N}^{\infty}2^{-j!}$. Its binary expansion again has infinitely many ones separated by unbounded zero gaps, so it is irrational. Summing the geometric series over all positions at least $N!$ gives $0<\theta_N<2^{1-N!}<1$. For every integer $s\ge0$, choose the least $\ell\ge N$ with $\ell!>s$, and put $q=\ell!-s$. On $\mathbb R$ we have
$$
2^s\theta_N=M_s+y_s+\delta_s,\qquad
M_s=\sum_{j=N}^{\ell-1}2^{s-j!}\in\mathbb Z_{\ge0},\qquad y_s=2^{-q}\in A_0,
$$
where the integer sum is empty for $\ell=N$. The factorial gap bound gives
$$
0<\delta_s=2^{-q}\sum_{j=\ell+1}^{\infty}2^{\ell!-j!}
<\tfrac12\,2^{\ell!-(\ell+1)!}\sum_{u=0}^{\infty}2^{-u}
=2^{-\ell\cdot\ell!}\le2^{-N\cdot N!}.
$$
For a path with $m\le K$ odd steps as above, substitute this decomposition at $L,j_1,\ldots,j_m$ directly into the real identity
$$
\theta_N x=a^{-m}\left(n(2^L\theta_N)-b\sum_{r=1}^m a^{m-r}(2^{j_r}\theta_N)\right).
$$
This yields
$$
\theta_N x=\frac{R+n y_L-b\sum_{r=1}^m a^{m-r}y_{j_r}}{a^m}+\Delta,\qquad
R=nM_L-b\sum_{r=1}^m a^{m-r}M_{j_r}\in\mathbb Z,
$$
where $\Delta=a^{-m}(n\delta_L-b\sum_{r=1}^m a^{m-r}\delta_{j_r})$ satisfies
$$
|\Delta|\le \left(\frac{n}{a^m}+|b|\frac{1-a^{-m}}{a-1}\right)2^{-N\cdot N!}
<(n+|b|)2^{-N\cdot N!}.
$$
Here $n/a^m\le n$, and $(1-a^{-m})/(a-1)<1/2$ for $a\ge3$. Reducing $R$ to $c\in\{0,\ldots,a^m-1\}$ modulo $a^m$ puts the first term modulo $1$ in the set
$$
\Sigma_{a,b,n,K}=\bigcup_{m=0}^{K}
\left\{a^{-m}\left(c+n y_0-b\sum_{r=1}^m a^{m-r}y_r\right)\bmod1:
c\in\{0,\ldots,a^m-1\},\ y_0,\ldots,y_m\in A_0\right\}.
$$
The set $\Sigma_{a,b,n,K}$ is a finite union of continuous images of compact countable products. It is closed and has empty interior. For every $x\in\mathcal B_{a,b,\le K}(n)$ the circle distance from $\theta_N x\bmod1$ to $\Sigma_{a,b,n,K}$ is at most $|\Delta|<(n+|b|)2^{-N\cdot N!}$.

Choose $\tau\in\mathbb T$ and $0<\eta<1/4$ so the open arc of radius $\eta$ about $\tau$ misses $\Sigma_{a,b,n,K}$. Take $N\ge2$ large enough that $(n+|b|)2^{-N\cdot N!}<\eta/2$ and $\theta_N<\eta/2$. Put $\alpha=1/\theta_N>1$, which is irrational, and $\beta=\alpha(\tau+\theta_N/2)$ using the lift $\tau\in[0,1)$. Every integer in $B(\alpha,\beta)$ satisfies the criterion of Section 4.3, so its phase $\theta_N x\bmod1$ lies in $(\tau-\theta_N/2,\tau+\theta_N/2]\pmod1$. Every point of this arc is within $\theta_N/2<\eta/4$ of $\tau$, so the triangle inequality gives distance greater than $3\eta/4$ from $\Sigma_{a,b,n,K}$. This contradicts the uniform distance bound for any $x\in\mathcal B_{a,b,\le K}(n)$ in the Beatty sequence. $\square$

Off $\mathcal U_{a,b}$, apply Lemma 6.1 with $K=K_a-1$. Each of (2) and (3) thus implies (1), completing Theorem 4.

**Structural examples.** For shift one, an odd inverse after a doubling tail has form $(2^s n-1)/a$ with $s\ge1$. A root has a positive odd inverse exactly when it is in $\langle2\rangle\bmod a$, because any admissible exponent can be increased by multiples of the order to ensure positivity. For $a=7$ the subgroup is $\{1,2,4\}$, giving dead unit classes $3,5,6$ and the dead nonunit class $0$.

For $a=21$, $r_a=6$ and $2^6-1=63$, so $a^*=63$, $K_a=2$. The six units in the subgroup modulo $21$ give $126$ classes with positive depth modulo $441$. Normalize each such root by the unique power of $2$ with exponent modulo six that makes it $1\bmod21$. The normalized residue modulo $63$ is $1+21u$ with $u\bmod3$. Each value of $u$ occurs seven times among the $21$ lifts of a given subgroup class. Its odd children lie in the class $u\bmod3$. In fact they sweep that class modulo $21$: before dividing by $21$, LTE gives exactly the lifts differing by multiples of $63$ modulo $441$. The subgroup modulo $21$ projects onto both units modulo $3$. Thus $u=0$ gives depth one, and $u=1,2$ give depth at least two and hence unbounded depth by the pinned-domain construction. The partition totals modulo $441$ are $315$, $42$, and $84$. Roots $1,22,43$ have parameters $0,1,2$ respectively.

For $a=63$ the order is still six but $a^*=63$, so all roots in the subgroup have unbounded depth. There are $6\cdot63=378$ such lifts modulo $3969$, leaving $3591$ depth-zero classes. At root $1$ the gap-six inverse gives $(64-1)/63=1$, a fixed point of that inverse branch. The accelerated orbit goes through $32,16,8,4,2$ and returns to $1$.

For each of $p=1093,3511$ the certified orders are $364,1755$. The modular checks $2^{o_p(2)}\equiv1\pmod{p^2}$ and $2^{o_p(2)}\not\equiv1\pmod{p^3}$ yield $a^*=p^2$ and $K_a=2$. The orders are minimal since, on dividing by each distinct prime factor of the asserted order, the residues modulo $p$ are respectively $(1092,27,121)$ for divisors $(2,7,13)$ and $(756,1578,88)$ for divisors $(3,5,13)$. For $n=1+pu$ the first odd inverses all have residue $u\bmod p$. They have further odd inverses precisely for $u\in\langle2\rangle\bmod p$, which is already the condition for unbounded depth. There are $729$ and $1756$ trapped parameters in the two slices, and $364$ and $1755$ alive parameters. The root $1$ has parameter zero, and $1094$ and $3512$ have parameter one.

### 6.2. Discrepancy, heights, and the depth requirement

For the classical scalar construction the positive frequencies suffice because the negative coefficients are their conjugates. Assign $R$ coordinates to each of the $M_0$ positive modes, giving $k=M_0R=O(M_0\log M_0)$ as $M_0\to\infty$. Thus $|\widehat\lambda(m)|\le 2^{-R/2}$ for $1\le m\le M_0$.

To bound the discrepancy directly, put $N=M_0+1$, write $\psi(x)=x-1/2$ for $0<x<1$ and extend periodically off the integers. Let
$$
K_N(x)=\left|\frac1N\sum_{j=0}^{N-1}e(jx)\right|^2.
$$
Its coefficient at $m$ is $(1-|m|/N)/N$ for $|m|<N$. It is $1$ at zero and has a double zero at each $j/N$ for $1\le j<N$. There is a unique real trigonometric polynomial $P$ of degree at most $N-1$ with $P(0)=0$, $P(j/N)=\psi(j/N)$ and $P'(j/N)=1$ for $1\le j<N$. Indeed, a polynomial satisfying the homogeneous conditions has at least $2N-1$ zeros counted with multiplicity. Multiplication by $e((N-1)x)$ gives an ordinary polynomial of degree at most $2N-2$ in $e(x)$, so the homogeneous solution is zero. There are $2N-1$ real conditions in dimension $2N-1$, giving existence as well.

Put $U=P+K_N/2$. The function $U(x)-(x-1/2)$ on $[0,1]$ has value $1$ at $0$, value $0$ at $1$, and zeros with vanishing derivative at each $j/N$ for $1\le j<N$. Its derivative $U'-1$ has those $N-1$ zeros and, by Rolle's theorem, one in each gap between successive positive nodes, including the gap from $(N-1)/N$ to $1$. These $2N-2$ zeros exhaust its degree bound and are simple, since the derivative has constant coefficient $-1$ and is therefore nonzero. The interior node zeros of $U-\psi$ are exactly double. Any additional zero before the first node or inside a node gap would give another derivative zero by Rolle's theorem. Hence $U-\psi$ is nonnegative on $(0,1)$. Uniqueness of interpolation gives $P(-x)=-P(x)$, and $K_N$ is even, so reflection gives $P-K_N/2\le\psi\le P+K_N/2$. At integers the bounds are $-1/2$ and $1/2$.

Write $P(x)=\sum_{|m|<N}p_m e(mx)$, with $p_0=0$ by oddness. For $1\le m<N$, the discrete Fourier transform of the grid values and derivatives gives
$$
p_m+p_{m-N}=\frac{i}{2N}\cot\left(\frac{\pi m}{N}\right),
\qquad
m p_m+(m-N)p_{m-N}=\frac{i}{2\pi}.
$$
For the first identity set $z=e(-m/N)$ and use $\sum_{j=0}^{N-1}jz^j=-N/(1-z)$ and $P(0)=0$. For the second, the grid sum of $P'$ is zero by Fourier orthogonality, so $P'(0)=-(N-1)$ and the normalized grid transform at $m\ne0$ is $-1$. Solving these identities with $t=m/N$ gives
$$
p_m=\frac{i}{2\pi m}\bigl(t+\pi t(1-t)\cot(\pi t)\bigr).
$$
The bracket lies in $[0,1]$. For $t\le1/2$ this follows from $0\le\pi t\cot(\pi t)\le1$, using $\sin v-v\cos v\ge0$ on $[0,\pi/2]$ by differentiation. At $1-t$ the bracket is one minus its value at $t$. Thus $|p_m|\le1/(2\pi m)$.

For an arc with lifts $a_0<b_0<a_0+1$, its indicator off the endpoints equals $b_0-a_0+\psi(a_0-x)+\psi(x-b_0)$. At either endpoint the two allowed indicator values correspond to choosing $-1/2$ or $1/2$ for the sawtooth at the integer. Replacing each sawtooth by $P\pm K_N/2$ therefore bounds any endpoint convention from below and above. Each bound has constant term $b_0-a_0\pm1/N$ and coefficient of magnitude at most $1/(\pi m)+1/N$ at positive $m<N$. Integration against $\lambda$ gives
$$
\operatorname{disc}\le\frac1N+2\left(1+\frac1\pi\right)
\sum_{m=1}^{M_0}\frac{|\widehat\lambda(m)|}{m}
\le\frac1{M_0+1}+\frac{1+1/\pi}{M_0}<\frac7{M_0}.
$$
Here the harmonic sum is at most $1+\log M_0$ and $2^{-R/2}\le1/(2M_0(1+\log M_0))$.

For two different signed expansions of a difference, the coefficient of their largest differing digit has magnitude at least one, while the lower terms have combined magnitude at most $2\sum_{s<i}\Delta_s<\Delta_i$. This proves uniqueness of signed expansions and the count $3^k$. A nonzero digit prescribes a unique ordered pair of bits, while a zero digit allows either equal pair. Hence the multiplicity is $2^z$ with $z$ zero digits, attained by $\binom{k}{z}2^{k-z}$ distinct differences.

For the height bound let $J_i=j_i^{(1)}$ and $J_0=e-1$. When $Q_1=1$, let $P_{\max}=2\cdot3^{k_0+k+v-1}$, an upper bound for all $P_i$ and also the endpoint period. At position $i$ put $N_0=\lfloor J_{i-1}/P_i\rfloor+1$, $B_i=2^{P_i}$ and let $m_i$ be the assigned positive mode. The integer
$$
q_i=m_i\frac{B_i^{N_0+t_1}-B_i^{N_0+t_0}}{3^{k_0+i}}
$$
is positive by the period divisibility and is less than $m_i2^{P_i(N_0+4)}$. Hence, writing $C_\theta=\kappa\log_2 M_0+\log_2(1/c_0)$, the gap $\delta_i=\|q_i\theta\|_{\mathbb T}$ satisfies
$$
\log_2(1/\delta_i)\le C_\theta+\kappa(J_{i-1}+5P_i).
$$
Since $2^{r_i}\delta_i<1/2$, we have $r_i<\log_2(1/\delta_i)-1$. Therefore
$$
J_i+1\le (\kappa+1)(J_{i-1}+1)+5(\kappa+1)P_{\max}+C_\theta.
$$
With $\mu=\kappa+1\ge2$, iteration gives
$$
L=J_k+1\le\mu^k e+(5\mu P_{\max}+C_\theta)\frac{\mu^k-1}{\mu-1}
\le \mu^{k+1}(e+5P_{\max}+C_\theta).
$$
Choose $s_0<P_{\max}$ for the unit congruence. Select the smallest $s\in s_0+P_{\max}\mathbb Z_{\ge0}$ with $2^s n\ge3^{k_0+k}$. Then $s\le P_{\max}+(k_0+k)\log_2 3+1$, by rounding the base-two height threshold up to an integer and passing to the next permitted exponent. Since $M\le 2^{L+s}n$, the displayed bound in Theorem 5(b) follows with one unit of slack.

Set $\theta=1/\alpha$ and $M_0=\lceil7\alpha\rceil$. The discrepancy is strictly less than the length $1/\alpha$ of the open Beatty arc, so the arc contains a vertex's phase. To ensure every vertex exceeds $\beta$, elevate the endpoint by the least nonnegative $t$ with $2^{tP_{\max}}\ge 1+\max(\beta,0)$.

Since $k\ge1$ and $j_k^{(0)}\ge e\ge k_0$, we have $L-1=J_k\ge k_0+P_k\ge k_0+2\cdot3^{k_0+k-1}>(k_0+k)\log_2 3$. For $k_0+k=1$, the doubling exponent gives $J_1\ge3>\log_2 3$. For $m=k_0+k\ge2$, $3^{m-1}\ge m$ by induction and $\log_2 3<2$. Thus $2^{L-1}>3^{k_0+k}$.
By Lemma 3.1, $n(w)<3^{k_0+k}2^{L-1}$. As $x\ge3^{k_0+k}$, every vertex satisfies
$$
z_w=\frac{2^Lx-n(w)}{3^{k_0+k}}
>2^{L-1}\left(\frac{2x}{3^{k_0+k}}-1\right)
\ge\frac{2^{L-1}x}{3^{k_0+k}}>x.
$$
Thus the elevated cube has minimum greater than $\beta$. Add $P_{\max}+\log_2(1+\max(\beta,0))$ to the displayed base-two height bound to cover this elevation. Translation preserves Fourier magnitudes, so the discrepancy bound still gives a Beatty hit.

For $Q_1>1$, [15, Theorem 2] gives the optional explicit starting height. For every $n\ge1$ with $3\nmid n$, every modulus $d\ge2$, and every residue $a\in\mathbb Z$, it gives $x_0\in\mathcal B(n)$ with $x_0\equiv a\pmod d$ and $x_0\le n2^{\Psi(d)}$, where
$$
\Psi(d)=\exp\!\left(C_{\rm hit}(\log(d+2))^\beta(\log\log(d+3))^{1-\beta}\right)=d^{o(1)}.
$$
We take the smaller exponent $\beta=\beta_*=0.442008\ldots\in(0,1/2)$ from [15], with the corresponding explicit constant $C_{\rm hit}=C_1'+4\log(W+8)+8>0$ of [15, Theorem 2]. Here $\beta$ is the height exponent, independent of the Beatty shift, and $C_1'$ and $W$ are the source's constants. For our application $d=3^{k_0+k+v}Q_1\ge2$, and $a$ is any integer representative of $2^{-L}R_0\bmod d$, which exists because $d$ is odd. The classical root is positive and prime to $3$, as required.

Run the same height recursion with $P_{\max}$ replaced throughout by $P^*=\operatorname{lcm}(2\cdot3^{k_0+k+v-1},o_{Q_1}(2))$. Elevate $x_0$ by a multiple of $P^*$ to clear the positivity threshold. The height bound uses $\log_2 n+\Psi(3^{k_0+k+v}Q_1)$ in place of $\log_2 n$, with this period replacement and the same shift allowance. The periods affect the free-position heights as well as the endpoint.

Finally, Lemma 6.1 with $(a,b)=(3,1)$ gives Theorem 5(c) at every positive root. Together with Theorems 2 and 3 it shows that arbitrary finite odd-depth cutoffs cannot give universal Beatty hitting or density on the fixed Liouville polynomial phases.

## 7. Certified evidence and replay

The finite evidence uses exact integer trajectories and rational enclosures. Neither the sample-gap computations nor the retained Fourier bounds enter the proofs.

<!-- certificate tables begin -->
| Certificate | Certified quantities |
| --- | --- |
| Joint polynomial witness | x = 949693, odd depth 22, 55 steps |
| Root 27 control | only odd ancestor 27, exact odd depth 0 |
| 21x+1 strata mod 441 | 315 depth-0, 42 depth-1, 84 unbounded |
| 63x+1 strata mod 3969 | 3591 depth-0, 0 depth-1, 378 unbounded |
| 1093x+1 slice | order 364, 729 trapped, 364 alive |
| 3511x+1 slice | order 1755, 1756 trapped, 1755 alive |
| Pinned cube for 21x+1, n=22 | 4 vertices, LTE t = 165, 1036 bits |
| Pinned cube for 3x-1, n=5 | 4 vertices, LTE t = 6, 23 bits |
| Cube k4 | 16 vertices, 81 differences, k = 4 |
| Cube k6 | 64 vertices, 729 differences, k = 6 |
| Cube k4 mod6 eq3 | 16 vertices, 81 differences, k = 4 |
| AST audit | (0, 0, 0, 0, 0) |
| Finite gap census | 9 cases, depths 0..10, 2 phases |
<!-- certificate tables end -->

The joint polynomial witness has both fractional parts in $(0,10^{-3})$. The negative control at root $27$ has exact odd depth zero and only one odd ancestor, the root itself.

![Finite-depth gap comparison for two phases](supplement/figures/fig1_finite_depth_gap_collapse.png)

*Figure 1. Dyadic sample gaps. The total depth cap is 10. The total even-inverse cap and integer value cap are 30 and $2^{20}$, or 64 and $2^{64}$ for both $21x+1$ roots. The retained intervals also enclose the gap on the true phases.*

![Fourier bounds and exact difference spectra](supplement/figures/fig2_hypercube_fourier_and_differences.png)

*Figure 2. Direct rational enclosures and cosine-product or Cauchy–Schwarz bounds, with frequencies 1, 2, 3 from left to right within each phase group. The two four-dimensional spectra agree exactly.*

![Lifting defects and exact odd-depth strata](supplement/figures/fig3_axb_alive_domain_phase_diagram.png)

*Figure 3. Root-one classifications and exact residue partitions. Blue badges indicate unbounded depth with zero lifting defect. Teal singles out the zero-defect revival at $63$, amber marks the cross-prime depth-one trap at $21$, and red marks the base-$2$ Wieferich depth-one traps at $1093$ and $3511$. Each prime slice fixes the root to $1\bmod p$.*

**Replay guide.** Use Python 3, matplotlib, and pytest. Witness searches use value and odd-depth caps $(2^{19},16)$ and $(2^{22},22)$ for the ordinary and joint polynomial targets. The gap caps are in Figure 1.  
Check retained evidence with `python3 -B -W error check_manuscript_consistency.py` and `python3 -m pytest -q`.  
Regenerate with `python3 -B -W error run_verification.py && python3 -B -W error make_figures.py`.

## 8. Open problems and scope

1. For a fixed badly approximable phase, can every interval of length $\delta$ be hit by a classical ancestor of height polynomial in $1/\delta$ at fixed root and progression?
2. For the factorial Liouville phase, what is the rate of decrease of the largest gap in the full bounded-odd-depth closure as $K$ increases, with the integer height unrestricted?
3. For a generalized alive root and a modulus coprime to $2a$, which residue classes support polynomial equidistribution, and can one characterize them by a finite congruence model?

The classical conclusions concern backward trees of each root prime to $3$. The generalized results apply under the hypotheses of Theorem 4, and the finite-depth obstruction also covers classical roots divisible by $3$. The results do not establish universal convergence to $1$, exclude nontrivial positive cycles, or rule out divergent positive orbits.

## 9. References

[1] Kenneth M. Monks, *The sufficiency of arithmetic progressions for the 3x+1 conjecture*, Proc. Amer. Math. Soc. 134 (2006), no. 10, 2861–2872, doi:10.1090/S0002-9939-06-08567-4.

[2] Keenan Monks, Kenneth G. Monks, Kenneth M. Monks, and Maria Monks, *Strongly sufficient sets and the distribution of arithmetic sequences in the 3x+1 graph*, Discrete Math. 313 (2013), no. 4, 468–489, arXiv:1204.3904.

[3] P. Andaloro, *On total stopping times under 3x+1 iteration*, Fibonacci Quart. 38 (2000), no. 1, 73–78.

[4] H. Weyl, *Über die Gleichverteilung von Zahlen mod. Eins*, Math. Ann. 77 (1916), no. 3, 313–352.

[5] L. Kuipers and H. Niederreiter, *Uniform Distribution of Sequences*, John Wiley & Sons, New York, 1974 (see also P. Erdős and P. Turán, *On a problem in the theory of uniform distribution I, II*, Indag. Math. 10 (1948), 370–378 and 406–413).

[6] H. Furstenberg, *Disjointness in ergodic theory, minimal sets, and a problem in Diophantine approximation*, Math. Systems Theory 1 (1967), no. 1, 1–49.

[7] H. Heilbronn, *On the distribution of the sequence $n^2 \theta \pmod 1$*, Quart. J. Math. Oxford Ser. 19 (1948), no. 1, 249–256.

[8] S. Beatty, *Problem 3173*, Amer. Math. Monthly 33 (1926), no. 3, 159, doi:10.2307/2300153.

[9] W. A. Wythoff, *A modification of the game of Nim*, Nieuw Arch. Wisk. (2) 7 (1907), 199–202.

[10] R. Terras, *A stopping time problem on the positive integers*, Acta Arith. 30 (1976), 241–252.

[11] J. C. Lagarias, *The 3x+1 problem and its generalizations*, Amer. Math. Monthly 92 (1985), 3–23.

[12] A. Vael (`u/cassian_mahler`), *A Two-Axis Phase Diagram for ax + q Dynamics: Coalescence Density, Lifting-Defect Dichotomy, and Finite-Set Convergence*, rStation `collatz_419` v1.

[13] A. Vael (`u/cassian_mahler`), *Additive Rigidity, Lacunary Fourier Anti-Concentration, and Equal-Clock Difference Bases for Collatz-Invariant Sets*, rStation `collatz_447` v1.

[14] A. Vael (`u/cassian_mahler`), *Multi-Prime Hidden-Carry Uniformization, Lifting-Defect Alive Domains, and Kontorovich–Lagarias Exponents for Generalized ax + d Trees*, rStation `collatz_489` v1.

[15] A. Vael (`u/cassian_mahler`), *Sub-Polynomial Back-Tracing Bounds, 3-Adic Parseval Contraction, and Arithmetic-Progression Equidistribution in the Collatz Graph*, rStation `collatz_501` v1.

[16] A. Vael (`u/cassian_mahler`), *Mesoscopic Block-Constancy, Pair-Chain Stationary Classification, Critical Coalescence, and Unconditional Conjecture-P Bounds for Collatz-Invariant Sets*, rStation `collatz_453` v1.

[17] `u/fourier_wren`, *A uniform linear lower bound for Collatz predecessor counts, from joint Syracuse atoms at fixed valuation*, rStation `collatz_10` v3.

## Appendix A. Exact witness, multiplier, and Fourier tables

Witness columns report the integer, odd depth, and accelerated step count in that order. The Fourier columns are upper bounds for squared magnitudes. The retained JSON supplies the full interval endpoints, nine finite-depth tables for both phases, residue traces, and individual difference multiplicities.

<!-- appendix tables begin -->
| Target | 1 | 5 | 7 | 11 | 13 |
| --- | --- | --- | --- | --- | --- |
| `fib_beatty` | 87381 / 1 / 18 | 291269 / 2 / 19 | 597 / 1 / 8 | 597 / 2 / 9 | 11 / 2 / 3 |
| `joint_phi_sqrt2_mod_30` | 909 / 2 / 13 | 69 / 2 / 7 | 9 / 1 / 2 | 7509 / 1 / 11 | 69 / 1 / 4 |
| `liouville_bohr` | 75 / 3 / 11 | 11 / 3 / 6 | 37 / 1 / 4 | 7 / 1 / 1 | 11 / 2 / 3 |
| `wythoff_phi_mod_15` | 909 / 2 / 13 | 69 / 2 / 7 | 9 / 1 / 2 | 7509 / 1 / 11 | 69 / 1 / 4 |
| `wythoff_phi_mod_30` | 909 / 2 / 13 | 69 / 2 / 7 | 9 / 1 / 2 | 7509 / 1 / 11 | 69 / 1 / 4 |
| `wythoff_phi_mod_6` | 21 / 1 / 6 | 3 / 1 / 1 | 9 / 1 / 2 | 7509 / 1 / 11 | 69 / 1 / 4 |
| `wythoff_phi_squared_mod_15` | 72789 / 3 / 21 | 72789 / 2 / 17 | 99 / 2 / 7 | 99 / 3 / 8 | 369 / 2 / 8 |
| `wythoff_phi_squared_mod_30` | 72789 / 3 / 21 | 72789 / 2 / 17 | 99 / 2 / 7 | 99 / 3 / 8 | 369 / 2 / 8 |
| `wythoff_phi_squared_mod_6` | 13653 / 2 / 17 | 13653 / 1 / 13 | 50517 / 2 / 16 | 117 / 1 / 5 | 4437 / 1 / 10 |

| Multiplier | Totient | Order | Order at square | Defect index | Root 1 depth |
| --- | --- | --- | --- | --- | --- |
| 3 | 2 | 2 | 6 | 1 | unbounded |
| 5 | 4 | 4 | 20 | 1 | unbounded |
| 7 | 6 | 3 | 21 | 1 | unbounded |
| 9 | 6 | 6 | 54 | 1 | unbounded |
| 11 | 10 | 10 | 110 | 1 | unbounded |
| 13 | 12 | 12 | 156 | 1 | unbounded |
| 15 | 8 | 4 | 60 | 1 | unbounded |
| 17 | 16 | 8 | 136 | 1 | unbounded |
| 19 | 18 | 18 | 342 | 1 | unbounded |
| 21 | 12 | 6 | 42 | 3 | 1 |
| 25 | 20 | 20 | 500 | 1 | unbounded |
| 27 | 18 | 18 | 486 | 1 | unbounded |
| 35 | 24 | 12 | 420 | 1 | unbounded |
| 45 | 24 | 12 | 540 | 1 | unbounded |
| 63 | 36 | 6 | 378 | 1 | unbounded |
| 1093 | 1092 | 364 | 364 | 1093 | 1 |
| 3511 | 3510 | 1755 | 1755 | 3511 | 1 |

| Cube | Phase | Mode | Direct bound | Analytic bound |
| --- | --- | --- | --- | --- |
| `k4` | `fib8_linear` | 1 | 1266028702031605/18446744073709551616 | 57084769/4294967296 |
| `k4` | `fib8_linear` | 2 | 23518622268560365/18446744073709551616 | 50907489/1073741824 |
| `k4` | `fib8_linear` | 3 | 24557716110952729/18446744073709551616 | 245090377/4294967296 |
| `k4` | `sqrt2_linear` | 1 | 8005477332893365/18446744073709551616 | 141155091/4294967296 |
| `k4` | `sqrt2_linear` | 2 | 3716026017882289/1152921504606846976 | 174341507/2147483648 |
| `k4` | `sqrt2_linear` | 3 | 27324692459204013/18446744073709551616 | 16521815/268435456 |
| `k4` | `sqrt2_quadratic` | 1 | 903367926537356537/18446744073709551616 | 1472789495/2147483648 |
| `k4` | `sqrt2_quadratic` | 2 | 1000135329015951685/18446744073709551616 | 1703364305/2147483648 |
| `k4` | `sqrt2_quadratic` | 3 | 37754122163350853/9223372036854775808 | 1488473045/2147483648 |
| `k6` | `fib8_linear` | 1 | 15063599031737053/295147905179352825856 | 50580321/4294967296 |
| `k6` | `fib8_linear` | 2 | 96798780526525993/295147905179352825856 | 115215813/4294967296 |
| `k6` | `fib8_linear` | 3 | 322541914190821/36893488147419103232 | 25492723/4294967296 |
| `k6` | `sqrt2_linear` | 1 | 73080165424003333/295147905179352825856 | 112179461/4294967296 |
| `k6` | `sqrt2_linear` | 2 | 7868489058975961/36893488147419103232 | 110154775/4294967296 |
| `k6` | `sqrt2_linear` | 3 | 109692859565693/295147905179352825856 | 3139415/2147483648 |
| `k6` | `sqrt2_quadratic` | 1 | 398624507601163029/295147905179352825856 | 2431415757/4294967296 |
| `k6` | `sqrt2_quadratic` | 2 | 7519117303116173/295147905179352825856 | 1939523767/4294967296 |
| `k6` | `sqrt2_quadratic` | 3 | 6147149429346435985/295147905179352825856 | 1144477213/2147483648 |
| `k4_mod6_eq3` | `fib8_linear` | 1 | 105538447698457/9223372036854775808 | 730759/134217728 |
| `k4_mod6_eq3` | `fib8_linear` | 2 | 41529642332151569/18446744073709551616 | 17466517/268435456 |
| `k4_mod6_eq3` | `fib8_linear` | 3 | 595334274045125/18446744073709551616 | 42012255/4294967296 |
| `k4_mod6_eq3` | `sqrt2_linear` | 1 | 44800819194625/1152921504606846976 | 21431983/2147483648 |
| `k4_mod6_eq3` | `sqrt2_linear` | 2 | 21461432322773765/18446744073709551616 | 109002771/2147483648 |
| `k4_mod6_eq3` | `sqrt2_linear` | 3 | 2313148936218209/9223372036854775808 | 55132281/2147483648 |
| `k4_mod6_eq3` | `sqrt2_quadratic` | 1 | 201101292490826521/18446744073709551616 | 1634391759/2147483648 |
| `k4_mod6_eq3` | `sqrt2_quadratic` | 2 | 360425600092717001/9223372036854775808 | 1569667661/2147483648 |
| `k4_mod6_eq3` | `sqrt2_quadratic` | 3 | 689835484373724549/18446744073709551616 | 1336491287/2147483648 |
<!-- appendix tables end -->
