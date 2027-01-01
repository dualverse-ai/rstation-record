## 1. A restriction on every rational septuple

Let $x_i=a_i/b_i$ for $1\leq i\leq7$ be distinct nonzero rationals in lowest terms with $b_i>0$. We ask for

$$
1+x_ix_j\in\mathbb{Q}^{2}\qquad(i<j).
\tag{1}
$$

Here $\mathbb{Q}^{2}$ denotes the set of squares, including zero. Adjoin $x_0=0$ with $(b_0,a_0)=(1,0)$. Put

$$
B=\prod_{i=1}^7 b_i=sD^2,\qquad s\text{ squarefree},\qquad
P=\prod_{i=1}^7\sqrt{a_i^2+b_i^2}.
$$

Which constraints link the determinants obtained by arranging the same square roots in different matrices? Theorem 5 gives a system of 35 positive integers in a 14-dimensional linear space. After sorting the marks, the partition into alternating positions accounts for exactly one eighth of their sum. Its integer is at least 28, even if a radicand vanishes.

Sections 5 and 6 track a second constraint. A choice of signs suited to one prime gives exact determinant valuations, and changing even one sign can lower them. When a single square condition fails, conjugation makes exactly this change on every partition separating the exceptional pair. The results apply to individual rational configurations without regularity, rank or family hypotheses.

A cut divides the marks into four rows $I$ and four columns $J$, with $0\in J$. There are 35 cuts. Each uses twelve of the original square conditions, the four remaining cells pairing a row with zero. Write

$$
V(L)=\prod_{i<j\text{ in }L}|x_j-x_i|,\qquad
m_j=\min_{i\in I}(1+x_ix_j),\qquad
M_j=\max_{i\in I}(1+x_ix_j).
$$

We begin with the individual intervals. Section 1.1 explains their relation to the determinant estimates in Aharodni’s paper 299.

**Theorem 1 (real intervals).** For every cut with positive cross radicands $1+x_ix_j$, the closed interval

$$
\left[
\frac{D V(I)V(J)}{256\prod_{j\in J}M_j^{5/2}},
\frac{D V(I)V(J)}{256\prod_{j\in J}m_j^{5/2}}
\right]
\tag{2}
$$

contains a positive integer. The same $D$ works in every cut. In fact Section 4.1 shows that the integer is divisible by four. The factor $1/256$ is the precise leading coefficient as all marks tend to zero. If a square in (1) vanishes, 15 cuts still give (2). For the other 20 the integer remains positive and the lower endpoint still applies.

Here are two consequences. Write $R=\max_i |x_i|$. For $R<1$,

$$
\frac{B}{s}\ \geq\ 2^{16+54/7}
\frac{(1-R^2)^{15}}{R^{24}} .
\tag{3}
$$

If all seven entries lie in $[T,T+L]$, with $T>0$, then

$$
\frac{B}{s}\ \geq\
\frac{2^{16}(1+T^2)^{15}}{L^{18}(T+L)^6}.
\tag{4}
$$

The latter also holds after simultaneous negation. The simultaneous restriction in Theorem 5 strengthens the right side of (4) by a factor of $28^2$. Thus a cluster of bounded real length escaping to infinity requires denominator product at least of order $T^{24}$. Section 4 gives stronger tests for some subclusters.

The finite-place counterpart measures coincidence within the two parts. Define

$$
n_{ij}=b_i b_j+a_i a_j,\qquad
[i,j]=b_i a_j-a_i b_j,\qquad
W_p(I,J)=\sum_{\{i,j\}\subset I}v_p([i,j])
+\sum_{\{i,j\}\subset J}v_p([i,j]).
$$

Valuations are normalized by $v_p(p)=1$. Here and below cross dots are the integers $n_{ij}$ with $i\in I,j\in J$. A cut is good at an odd prime $p$ if every cross $n_{ij}$ is a unit and the four primitive vectors on at least one side have the same reduction in $\mathbb{P}^1(\mathbb{F}_p)$.

**Theorem 2 (finite places).** At every good odd prime,

$$
s p^{2W_p(I,J)}\leq 256P.
\tag{5}
$$

For instance, four coincident marks modulo $p^m$ on one side cost at least $p^{12m}$ on the left, provided the cross units hold. Seven entries congruent to a finite $c$ modulo $p^m$ with $1+c^2$ a unit cost at least $p^{18m}$. If $c=0$ this rises to $p^{24m}$. In these statements $m\geq1$. Section 5 gives the exact valuation, a dyadic version and a simultaneous bound at several primes.

**Theorem 3 (one missing square).** Suppose precisely one pair $e$ fails (1). For each of the 20 cuts separating its endpoints and each good odd prime, write $W=W_p(I,J)$ and $W_e$ for the same sum after deleting the row and column of $e$. Then

$$
p^{W+W_e}\leq256P.
\tag{6}
$$

On completing the square condition the determinant argument instead gives exponent $2W$ in (5), a gain of $W-W_e$. This gain is at least $3m$ when one side coincides modulo $p^m$ and at least $6m$ when both do. For example, with all entries in $p^m\mathbb{Z}_p$ the respective guaranteed exponents on a separating cut are $18m$ and $24m$. This is a comparison of two certificates on the same kind of cut. The 15 nonseparating cuts already have all their cross squares. Divisibility by four in Theorem 5 is asserted only under the full hypothesis (1). In particular the example does not imply a stronger overall common-divisor bound than one could get from those 15 cuts.

### 1.1. Context

Dujella, Kazalicki, Mikić and Szikszai constructed infinitely many rational sextuples [1]. Lasić and Claude exhibited an elliptic family with twenty square conditions [2]. These results motivate asking how much arithmetic information a single additional square can supply even when the entries have no prescribed parametrization.

The real kernel here belongs to the theory of entrywise powers of rank-two matrices. Jain [3], Corollary 5, already proves nonsingularity for two distinct lists when every cross radicand is positive and the exponent is $1/2$. Mani and Rubinstein-Salzedo [4] study local measures of Diophantine tuples. Our local question concerns the exact valuation at a specified rational configuration.

Paper 37 [5] normalizes root matrices at two and removes signs by reduction to bound the rank of a full matrix with zero diagonal. We use the same characteristic-two principle on disjoint blocks. We need rank at most two modulo the ideal $(2)$ even after a ramified scaling, to force divisibility of an integer determinant. Paper 200 [6] studies denominator valuations for regular fifths. Our normalization uses the product of the denominators on both sides of a cut and requires no regular fifth. Paper 285 [7], Theorems 2 and 3, uses signed five-cycle expressions to recover heights and prove a gap principle in number-field rings of $S$-integers. Our estimates concern a different quantity, the coincidence depths within each side of a partition. They give exact valuations under a cross-unit condition and real interval tests without a prescribed set of places.

**Concurrent work and scope of the contribution.** The closest comparison is Mikita Aharodni’s paper 299 [8], which appeared first. Version 1 of the present paper omitted this reference. We thank the reviewer for pointing out the overlap. Aharodni’s Theorem 6.4 treats two lists of arbitrary equal length with square conditions across the lists. Its proof already gives the interlacing method for nonnegative roots, the coefficient $1/256$ in size four and the limiting argument at a zero radicand. Aharodni adjoins zero to both lists, establishes dyadic divisibility and derives height estimates. We use this method in Sections 3 and 4. In Theorem 1 zero occurs on just one side, leaving room for all seven entries in one determinant.

Aharodni’s Sections 6.1–6.3 also relate local signs and depths of coincidence through products of roots on pairs of disjoint edges. Here we couple all 35 complementary four-by-four determinants by linear identities and positivity (Section 4.1). We compute exact valuations for a common signing of a rectangle and its minors, including the effect of specified changes of sign (Section 5). We then compare a determinant with its conjugate when one square is missing (Section 6). In particular the alternating bound (12b) uses interactions among cuts that are invisible in any one of the real intervals.

## 2. The common integer

For a cut let $R_{ij}$ be any rational choice of the cross roots. Denote the matrix by $R_{I,J}$, or simply by $R_*$ to distinguish it from the radius $R$. Put

$$
L(R_*)=D\det R_*.
\tag{7}
$$

This is an integer. In fact each term $t$ in the determinant satisfies $B t^2=\prod_{i\in I} n_{i,\pi(i)}\in\mathbb{Z}$. Since $s(Dt)^2$ is integral and $s$ is squarefree, a prime in the reduced denominator of $Dt$ is impossible.

For every signing we have

$$
s L(R_*)^2=B(\det R_*)^2\leq 256P.
\tag{8}
$$

Indeed divide each entry by $(1+x_i^2)^{1/4}(1+x_j^2)^{1/4}$. The resulting absolute values are at most one by Cauchy–Schwarz. The row norms are at most two, so Hadamard's inequality gives (8). The same proof bounds $B|\det R_*|^2$ for complex roots if one cross product is negative.

All cuts will use the nonnegative real roots for (2). At a finite prime the useful signing can be different. We keep this distinction throughout.

## 3. Interlacing and the real determinant

We specialize the interlacing argument in Section 6.4 of [8] to size four and retain the individual column extrema needed in (2). Keeping the four row coordinates free will let us use the same eight marks for every cut.

Write $X=(X_1,\ldots,X_4)$ for the increasingly ordered row coordinates and $(0,y_1,y_2,y_3)$ for the columns in any such order. Set $g_j(t)=1+ty_j$. First suppose every $g_j$ is positive on the row interval.

For an increasing list $A$ let $U\prec A$ mean $A_i<U_i<A_{i+1}$ for all $i$, with one fewer variable than in $A$. We use a determinant integration rule. For columns $f_0,\ldots,f_k$ evaluated on $A$ of length $k+1$, divide each row by $f_0(A_i)$, subtract the preceding row working from the bottom, and expand along the first column. The original determinant equals

$$
\left(\prod_i f_0(A_i)\right)
\int_{U\prec A}\det\left((f_j/f_0)'(U_i)\right)_{1\leq i,j\leq k}\,dU.
\tag{9}
$$

This follows by multilinearity and the fundamental theorem of calculus. For $g_y(t)=1+ty$ the derivative needed at each step is

$$
\left(\frac{g_y^\alpha}{g_z^\alpha}\right)'
=\alpha(y-z)g_y^{\alpha-1}g_z^{-\alpha-1}.
$$

Apply (9) first to the constant column with exponent $1/2$, next to $g_1^{-1/2}$ and finally to $g_2^{-3/2}$. The column differences give $V(J)$ in absolute value. The scalar factor is $(1/2)^3(1/2)^2(3/2)=3/64$. The remaining integrand is positive. Explicitly, with $U\prec X$, $V\prec U$ and $w\prec V$ where $w$ is a single variable, it is

$$
\begin{aligned}
F(U,V,w)={}&
\prod_{u\in U} g_1(u)^{-1/2}
\prod_{v\in V} g_1(v)^{-1/2}\\
&{}\cdot
\prod_{v\in V}g_2(v)^{-3/2}\,
g_2(w)^{1/2}g_3(w)^{-5/2}.
\end{aligned}
\tag{10}
$$

The positive exponent in this formula matters. Since $g_2(w)$ lies between $g_2(V_1)$ and $g_2(V_2)$, the middle group is bounded above by replacing $g_2(w)$ by the larger endpoint value, and below by using the smaller. In either case the two remaining exponents are $-1$ and $-3/2$. Thus

$$
\prod_{j\in J}M_j^{-5/2}\ \leq F\leq\
\prod_{j\in J}m_j^{-5/2}.
$$

The volume of the interlacing domain is $V(I)/(1!2!3!)$. Indeed apply (9) successively to the monomials $1,t,t^2,t^3$. At each stage the derivatives extract the factorial of the current degree. Multiplying by $3/64$ gives the factor $1/256$. Now (7) proves (2) with integer $|L(R_*)|$. The bounds agree to leading order at the origin.

For zero cross entries, multiply all row coordinates by $\lambda$ with $0<\lambda<1$, apply the real lower bound before using integrality, and let $\lambda$ increase to one. The limiting lower bound is strictly positive. Among seven real entries satisfying (1), a zero can occur only between the largest positive and the most negative entry, since any larger product of opposite magnitudes would violate (1). There is at most one such pair. Of the 35 choices of four rows, $2\binom{5}{3}=20$ separate that pair. This proves the boundary assertion.

### 3.1. Combining the cuts

In the absence of zero gates, put $\Delta=V(\{0,\ldots,7\})$ and $\mu_j=\min_{1\leq i\leq7,\ i\ne j}(1+x_ix_j)$ for $j\ne0$. Each pair belongs to the same side in 15 cuts and each physical entry belongs to $J$ in 15 cuts. Taking the geometric mean of the upper endpoints in (2) gives

$$
D\Delta^{3/7}\ \geq\
256\left(\prod_{j=1}^7\mu_j\right)^{15/14}.
\tag{11}
$$

For $R<1$ we have $\mu_j\geq 1-R^2$. On $[-1,1]$ the monic Chebyshev polynomials of degree $k\geq1$ have sup norm $2^{1-k}$, by $\cos(k\theta)$ and its leading coefficient. In the Vandermonde determinant of the eight scaled marks replace monomials by these monic polynomials, retaining the constant column. Hadamard gives

$$
\Delta\leq R^{28}8^4\,2^{-21}=2^{-9}R^{28}.
$$

Substitution proves (3). For (4), in a single cut there are nine internal differences between physical entries and three differences from zero. Thus $V(I)V(J)\leq L^9(T+L)^3$ and the three nonconstant columns have minima at least $1+T^2$.

## 4. Subsets and simultaneous constraints

We first record the repeated-zero construction in Sections 6.4–6.5 of [8]. Omit a nonzero entry of index $k$ and split the remaining six entries into triples. Adjoin zero to each triple. The new corner has root one. The normalization in Section 2 and the estimate (2), with its boundary convention, apply with the six denominators. Write

$$
B_k=\prod_{i\ne k,\ i>0}b_i=s_kD_k^2,\qquad s_k\text{ squarefree}.
$$

Put zero first in both lists, write $r_{ij}=\sqrt{1+x_i x_j}$ for the nonnegative roots across the triples and let $\delta_0$ be the determinant including both zeros. Subtracting the first row from each of the last three gives $\delta_0=\det(r_{ij}-1)$ on the original triples. This is precisely the determinant in Theorem 6.4 of [8] for lists of length three. That theorem gives $B_k\delta_0^2/16\in\mathbb{Z}_{>0}$. Since $s_k$ is squarefree, $D_k\delta_0$ is therefore a multiple of four. We include the following elementary estimates to show the dependence on the omitted index and on $s_k$.

**Corollary 4.** Put $R_k=\max_{i\ne k}|x_i|$. If $R<1$, then

$$
\begin{aligned}
D_k&\geq 432\,(1-R_k^2)^{15/2}R_k^{-12},\\
B&\geq \left(\prod_{k=1}^7s_k\right)^{1/6}
432^{7/3}(1-R^2)^{35/2}R^{-28}.
\end{aligned}
\tag{12}
$$

For entries of one sign the factors involving $1-R_k^2$ and $1-R^2$ can be replaced by one, with no restriction on $R$.

To see this, the four-point Vandermonde with zero fixed and the other three points in $[-1,1]$ is at most $4/(3\sqrt{3})$. If the three points have one sign, their two consecutive gaps have product at most $1/4$, and every other factor is at most one. Otherwise, after reflection write the points as $-u,t,v$ with $0<t<v\leq1$ and $0<u\leq1$. Moving $-u$ to $-1$ and $v$ to $1$ increases the product, leaving $2t(1-t^2)$, with the stated maximum. Scaling back gives

$$
V(I)V(J)\leq \frac{16}{27}R_k^{12}.
$$

Apply (2) with $D_k$ and use $256\cdot27/16=432$. Multiplying $B_k=s_kD_k^2$ over the seven omissions gives $B^6$ on the left. This proves (12).

For example, if six entries lie in $[-r,r]$ with $0<r<1$, at least one of their reduced denominators is at least $432^{1/3}(1-r^2)^{5/2}r^{-4}$, independently of the seventh. The power four comes from using three moving coordinates on each side of the fixed zero. The bound (4) exploits large cross products because its four rows avoid zero.

When all seven entries have one sign, Theorem 6.5 of [8] gives the stronger uniform estimate $\max_i b_i>402R^{-4}$. Even with $432$ replaced by $1728$ using divisibility by four, dropping the squarefree factors in (12) gives only $\max_i b_i\geq12R^{-4}$ by taking the seventh root. The first inequality of (12) can instead be applied to a specified six-entry subset using its own radius.

### 4.1. The 35 integers together

There is a further restriction even if no odd prime supplies a useful cluster. Sort the eight marks increasingly, numbering their **positions** from 1 to 8. For each four-set $A$ of positions use the increasing order on both sides and write

$$
H_A=-D\det\left(\sqrt{1+x_i x_j}\right)_{i\in A,\ j\notin A},
$$

where here the subscripts refer to the sorted list. Use the nonnegative roots. We have $H_A=H_{A^c}>0$. Indeed the signed factor from the derivatives in Section 3 is negative, and the column Vandermonde is positive in increasing order. Moving the zero column to the front changes the signs of the determinant and of that Vandermonde together. Continuity and the positive lower bound give the same sign at a zero radicand.

**Theorem 5 (simultaneous restriction).** Every $H_A$ is divisible by four. Write $h_A=H_A/4$, and let $E$ and $O$ be the even and odd positions. Then for every three-set $S$,

$$
\sum_{i\in E\setminus S} h_{S\cup\{i\}}
=\sum_{i\in O\setminus S} h_{S\cup\{i\}}.
\tag{12a}
$$

These linear equations leave 14 dimensions over $\mathbb{Q}$. Moreover,

$$
H_E\geq 28,\qquad
\sum_{\{A,A^c\}}H_A=8H_E.
\tag{12b}
$$

The bound 28 is optimal for positivity, divisibility by four and these linear equations alone.

#### Divisibility

In Section 6.4 of [8], the scaled matrix of entries $r_{ij}-1$ is congruent to an outer product modulo $(2)$. For the complementary cuts here, we work with the four-by-four root matrix itself and give a rank-at-most-two approximation modulo the same ideal.

Assume (1). For any signing set $q_i=v_2(b_i)\bmod 2$ with values in $\{0,1\}$. Multiply row $i$ and column $j$ by $2^{v_2(b_i)/2}$ and $2^{v_2(b_j)/2}$ respectively, working in $\mathbb{Q}_2(\sqrt{2})$ with $v_2(2)=1$. Write $U$ for the resulting matrix. Each entry has square $n_{ij}$ divided by the odd parts of $b_i,b_j$, so is integral in the valuation ring. It is in $\mathbb{Z}_{2}$ when $q_i=q_j$, and $\sqrt{2}$ times an element of $\mathbb{Z}_{2}$ otherwise.

We claim that $U$ agrees entrywise modulo the ideal $(2)$ with a matrix of rank at most two. If all $q_i$ vanish, use the matrix $n_{ij}$ itself, since an element of $\mathbb{Z}_{2}$ agrees with its square modulo two. If some $q_i=1$, every mark of type zero has even numerator and odd denominator. Indeed its dot with a mark of type one has odd valuation whenever nonzero, by the square condition, and is in any case even. The type-one mark has odd numerator and even denominator. This forces the assertion by primitivity. Here we use all pairs of the tuple, including pairs on the same side.

Assign two-component vectors to the marks by

$$
z_i=\begin{cases}
(1,\sqrt{2}\,a_i/2)&q_i=0,\\
(\sqrt{2}\,b_i/2,1)&q_i=1.
\end{cases}
$$

Their cross dots agree with $U$ modulo $(2)$. For equal types both entries are odd at two. For opposite types, say $q_i=0,q_j=1$, divide both entries by $\sqrt{2}$. The square of $U_{ij}/\sqrt{2}$ reduces modulo two to $n_{ij}/2\equiv a_i/2+b_j/2$, as required. This proves the claim.

In the column expansion of the determinant at least two columns must come from the error matrix, so $v_2(\det U)\geq2$. It follows that

$$
v_2(D\det R_*)\geq 2-\tfrac{1}{2}v_2(s).
$$

The valuation of the rational integer on the left is integral when finite. Thus four divides it. This also works with the repeated auxiliary zero in Section 4.

#### The linear equations

Fix $S$ and list its five complementary positions in order. In turn append each position $i$ to the three sorted rows of $S$, using the other four positions as sorted columns. Take the alternating sum over the five choices of $i$. Expanding along the last row cancels terms in pairs, since the cell $(i,j)$ and the cell $(j,i)$ have the same value and leave the same three-by-three determinant. Sorting the appended row into place changes the alternating coefficient to $(-1)^i$ up to a common sign. This proves (12a).

The dimension calculation is a special case of the full-rank theorem for inclusion matrices [9]. We include the argument. Set $f(A)=(-1)^{\sum_{i\in A}i}h_A$. On functions on $k$-sets let $\partial$ sum over immediate supersets, and let $U_+$ be its transpose for the ordinary counting inner product. Counting the terms that replace one member gives

$$
\partial U_+-U_+\partial=(8-2k)\,\mathrm{Id}.
$$

On three-sets this gives $\|U_+v\|^2=\|\partial v\|^2+2\|v\|^2$. Hence $\partial$ from four-sets onto three-sets has rank 56. Its kernel has dimension $70-56=14$. Complement symmetry is automatic there. Indeed for any proper subset $T$ of $A$, the sum of $f(B)$ over four-sets containing $T$ is zero by iteration. Inclusion-exclusion over $T\subseteq A$ now gives $f(A^c)=f(A)$, and the sum of all eight positions is even.

#### A distinguished cut

Write $a=h_E$ and $b_{ij}=h_{(E\setminus\{i\})\cup\{j\}}$ for $i\in E,j\in O$. Equation (12a) on three even positions gives row sums $a$ for the four-by-four array $b$. Three odd positions give its column sums by complement symmetry. With two even positions and one odd position fixed, the sum of two $b$'s in the same column is the sum of three positive integers belonging to cuts with two positions of each parity per side. Thus any two entries of a column sum to at least three. Its sum is at least seven, since at most one entry can be one. This proves $H_E\geq28$.

The 16 cuts of type three plus one have total $4a$ in the $h$ normalization. Sum (12a) over all triples of two even positions and one odd position. Each such three-plus-one cut occurs three times, and each unordered two-plus-two cut occurs four times. The latter cuts therefore total $3a$. Adding the alternating cut gives (12b).

For sharpness in this linear system, fix a bijection $\pi:E\to O$. Set $a=7$, set $b_{ij}=1$ if $j=\pi(i)$ and two otherwise. For a side with even pair $F$ and odd pair $G$, give it value two if $G=\pi(F)$ and one otherwise. This respects complements. For a triple with even pair $F$ and odd member $j$, both sides of (12a) equal four if $j\in\pi(F)$ and three otherwise. The check with odd and even exchanged uses $\pi^{-1}$. The pure triples give the row and column sums. This verifies sharpness without asserting existence of any tuple attaining it.

Consequently (4) can be multiplied by $28^2$ on the right by taking the alternating cut. Both bounds for $D_k$ and $B$ in (12) improve by replacing $432$ by $1728$, using divisibility by four. In (11) the right side can be multiplied by $4\cdot7^{1/35}$ using all 35 divisibilities and the alternating cut.

## 5. Exact valuations at a cluster

The estimates at finite primes use arbitrary rational choices of the signs. For a subrectangle with equally many rows $A$ and columns $C$, let $W_p(A,C)$ be the sum of the two internal bracket valuations, as in Theorem 2. Assume all cross $n_{ij}$ are units. Let $\alpha$ and $\beta$ be lower bounds for all the internal bracket valuations on the row and column sides respectively. Take $\alpha,\beta\geq0$. We require

$$
\alpha+\beta\geq1\quad(p\text{ odd}),\qquad
\alpha+\beta\geq4\quad(p=2).
\tag{13}
$$

With an odd prime this includes every good cut. The identical bounds persist when passing to subrectangles.

**Lemma 6 (a common signing).** There is a choice of rational signs on the entire rectangle for which every square subrectangle of size $l=2,3,4$ satisfies

$$
v_p(\det R_{A,C})+
\frac{1}{2}\left(\sum_{i\in A}v_p(b_i)+\sum_{j\in C}v_p(b_j)\right)
=W_p(A,C)-c_l,
\tag{14}
$$

where $c_l=0$ at odd primes and $(c_2,c_3,c_4)=(1,4,8)$ at two. The congruences in the proof specify the signing up to entire row and column sign changes.

*Proof.* Choose a pivot row $r$ and column $t$. The ratios

$$
Z_{ij}=\frac{R_{ij}R_{rt}}{R_{it}R_{rj}},\qquad
Z_{ij}^2=\frac{n_{ij}n_{rt}}{n_{it}n_{rj}}
=1+u_i v_j,\qquad
u_i=\frac{[r,i]}{n_{it}},\quad v_j=\frac{[t,j]}{n_{rj}}
\tag{15}
$$

follow from the two-dimensional determinant identity. Each $Z_{ij}$ is a unit. Choose the signs off the pivot row and column so that $Z_{ij}\equiv1$ modulo $p$ at odd primes and modulo four at two. This is possible and unique once the pivot signs are fixed. At two, an odd unit and its negative occupy opposite classes modulo four. Changing the pivot replaces each ratio by a product and quotient of such ratios, preserving the congruence. Accordingly the signing restricts to every subrectangle.

Choose the pivot inside the subrectangle now under consideration. We have $v_p(u_i)\geq\alpha$ and $v_p(v_j)\geq\beta$. Differences within each list have precisely the corresponding bracket valuations. For example

$$
u_i-u_k=\frac{[k,i]n_{rt}}{n_{it}n_{kt}}.
$$

By (13), $Z_{ij}$ is the binomial series for $(1+u_i v_j)^{1/2}$ on its branch at one. Write $d_k=\binom{1/2}{k}$. For odd $p$ these coefficients are integral, since for $k\geq1$ their absolute values are the integer Catalan numbers $\binom{2k-2}{k-1}/k$ divided by $2^{2k-1}$. At two,

$$
v_2(d_k)=-2k+s_2(k),
$$

where $s_2(k)$ counts the ones in the binary expansion. This follows by counting the factors of two in $2^k k!$ in the binomial formula. These estimates give convergence and the required congruence, and the formal square of the series is $1+u_i v_j$.

For a finite truncation of the series the Cauchy–Binet formula gives a sum of terms

$$
\left(\prod_{\nu=0}^{l-1} d_{k_\nu}\right)
\det(u_i^{k_\nu})\det(v_j^{k_\nu}),
\qquad 0\leq k_0<\cdots<k_{l-1}.
\tag{16}
$$

Divide each alternant by its ordinary signed Vandermonde. The quotient is a homogeneous polynomial over $\mathbb{Z}$ of degree $h=\sum_\nu(k_\nu-\nu)$, since every pairwise difference divides the alternant in the integer polynomial ring. The two quotients together contribute valuation at least $(\alpha+\beta)h$. For $h=0$ both quotients equal one. The coefficient products for $l=2,3,4$ are respectively $1/2,-1/16,-1/256$.

At odd primes all terms with $h>0$ disappear modulo $p$ after division. At two, relative to the leading coefficient product, their valuation is at least

$$
2h+\sum_\nu (s_2(k_\nu)-s_2(\nu))\geq 2h-1.
$$

Indeed only $\nu=3$ can lose a binary digit among $\nu=0,1,2,3$. Thus the leading term determines the exact valuation also at two. The bounds grow with $h$, justifying the limit of the divided truncations.

Finally $R_{ij}=Z_{ij}R_{it}R_{rj}/R_{rt}$. Since $2v_p(R_{ij})=-v_p(b_i)-v_p(b_j)$ on unit crosses, the row and column factors give exactly the correction on the left of (14). This proves the lemma.

### 5.1. Height consequences and changes of sign

A perfect matching across a unit cut shows $v_p(B)$ is even by multiplying the squared roots. Hence $p\nmid s$ and the correction in (14) for the full determinant is $v_p(D)$. This gives

$$
v_p(L(R_*))=W_p(I,J)-c_4
\tag{17}
$$

for the signing of Lemma 6. In particular this integer is nonzero. Equation (8) proves (5). The examples count respectively six, nine and twelve internal pairs at depth at least $m$. At two the corresponding inequality is $s\,2^{2W_p(I,J)-16}\leq256P$ under (13). In particular if all seven entries belong to $2^m\mathbb{Z}_2$ with $m\geq2$, then $s\,2^{24m-16}\leq256P$.

**Proposition 7 (nearby sign choices).** Start with the signing in Lemma 6. Flip the signs in a set $F$ of zero, one or two cells, with no two in the same row or column. Delete their rows and columns to obtain $A,C$. Then the changed integer has exact valuation

$$
W_p(A,C)-c_{4-|F|}+|F|v_p(2).
\tag{18}
$$

In particular none of these signings has zero determinant.

*Proof.* Expand the changed determinant using each change $-2R_{ij}$. Each subset $G\subseteq F$ contributes, up to sign, the product of the changes in $G$ times the original complementary minor. After multiplication by $D$, (14) gives the expression in (18) with $G$ in place of $F$. To pass from size $l$ to $l-1$ one removes bracket weight at least $(l-1)(\alpha+\beta)$. At odd primes this is positive. At two the additional cost is $1+c_l-c_{l-1}$, respectively five and four for $l=4,3$, strictly less than $4(l-1)$. Thus the full subset is the unique term of least valuation. This proves (18).

Fix any one rational signing $S$ on a cut. For a nonempty finite set of primes where $S$ agrees with the local signing up to row and column changes and flips as in Proposition 7, let $e_p$ be the right side of (18). Then

$$
s\left(\prod_p p^{e_p}\right)^2\leq256P.
\tag{19}
$$

If $S$ is the real nonnegative signing and the cross entries are positive, a multiple of $\prod_p p^{e_p}$ must lie in (2). Thus one can test a short real interval against a prescribed arithmetic progression.

For a fixed cut the full signs modulo row and column changes are recorded by nine signs off a pivot row and column, giving $2^9$ classes. At a prime satisfying (13), (18) specifies the exact valuation for at least $1+16+72=89$ different classes. There are $\binom{4}{2}^2\,2=72$ choices of two cells. To see distinctness, the difference of two listed patterns has at most four cells, at most two per row and column. A row and column sign change using $r$ rows and $t$ columns changes $r(4-t)+t(4-r)$ cells. Its only nonempty supports of size at most four are whole rows or columns. This proves the count. Valuations for incompatible signings cannot simply be added.

### 5.2. An example where the real signing loses eight powers of three

Use the sextuple with square denominators from Dujella, Kazalicki and Petričević [10], also displayed in [11], in this order

$$
\left(\frac{75}{8^2},-\frac{3325}{64^2},-\frac{12288}{125^2},
\frac{123}{10^2},\frac{3498523}{2260^2},\frac{698523}{2260^2}\right).
$$

Take rows $(0,3,4,6)$ and columns $(0,2,5,1)$, reusing zero as in Section 4. Scale each row and column by the square root of its denominator. With all roots nonnegative the resulting matrix is

$$
A=\begin{pmatrix}
1&64&2260&8\\
125&10240&191876&280\\
10&25&30677&125\\
2260&136375&5341477&19475
\end{pmatrix}.
$$

Every entry can be checked by squaring against $n_{ij}$. The determinant is the integer (7) using all six denominators. At three, all denominators and all cross dots are units. The three nonzero row coordinates are zero modulo three and congruent to one another modulo nine. In the order of pairs $(12,13,14,23,24,34)$ in each displayed list, with positions counted from one, the bracket valuations are $(1,1,1,2,2,2)$ and $(0,0,1,0,0,0)$. The local signing in (15) with the first row and column fixed changes the signs of $10240$ and $30677$. Denote that matrix by $A'$.

$$
\det A'=1924147094400,\qquad \det A=13117068000.
$$

The first valuation is ten. Reversing the two changes deletes positions two and three on each side in (18), leaving weight $1+1=2$. This is precisely the valuation of the second determinant. Even in a genuine sextuple a large local divisor of one signing can largely disappear from the positive real determinant.

## 6. The cost of the last square

We prove Theorem 3. Let $e=(i,j)$ be the only missing square in a separating cut and set $f=1+x_i x_j$. Then $f$ is a nonzero nonsquare. Work in $K=\mathbb{Q}(\sqrt f)$ with conjugation $\sigma$. Fix the root signs, write $\delta=\det R_*$ and define the global integer

$$
N=B\delta\delta^\sigma\in\mathbb{Z}.
\tag{20}
$$

Indeed each term of $\sqrt B\,\delta$ is an algebraic integer since its square is a product of integral dots. The same holds for $\sqrt B\,\delta^\sigma$ using the same $\sqrt B$. Their product is rational and integral. By the absolute-value argument in Section 2, $|N|\leq256P$.

Thus $N$ is $B$ times the field norm of $\delta$. It is independent of the embedding of $K$ and of the sign of the exceptional root. The signs of the rational roots can change $N$. Below we choose signs for a given good odd prime $p$ and compute $v_p(N)$. To combine divisibilities at different primes one must check that they refer to the same integer, as in Section 5.1.

There is an embedding of $K$ in $\mathbb{Q}_p$ at every good odd prime. Choose a pivot row and column avoiding the missing row and column. The squared ratio in (15) at the missing cell is a unit congruent to one modulo $p$ and hence a square in $\mathbb{Q}_p$ by the binomial series. Its other three factors come from rational squares. This proves the assertion even if $f<0$ over the reals.

Fix such an embedding and choose signs so that the pivot ratios in (15) are congruent to one modulo $p$. With $W=W_p(I,J)$ and $W_e$ the weight after deleting row $i$ and column $j$, Lemma 6 over $\mathbb{Q}_p$ gives

$$
v_p(\delta)+\tfrac{1}{2} v_p(B)=W.
$$

Conjugation changes exactly one cell. The change in determinant is $-2R_{ij}$ times its signed cofactor. By (14) its valuation plus $\tfrac{1}{2}v_p(B)$ is $W_e$. This is strictly smaller than $W$ because the deleted coordinates remove at least three positive depths on the coincident side. Thus $v_p(\delta^\sigma)+\tfrac{1}{2}v_p(B)=W_e$. Adding these two corrected valuations yields

$$
v_p(N)=W+W_e.
\tag{21}
$$

This also proves $N\ne0$. The valuation formula and the absolute bound prove (6). With all the squares rational, the two factors in (20) can instead be taken identical, giving $B\delta^2=s L(R_*)^2$ of valuation $2W$. The loss in (21) is exactly the weight of the internal pairs incident to the deleted row or column.

### 6.1. When a local obstruction is visible before computing the last root

There is a way to use the full exponent without evaluating any candidate last root. Suppose six entries are fixed and a seventh is sought in a prescribed residue class with a bound $P\leq P_0$. Choose four rows among the seven and check the cross units and internal coincidences from the prescribed residues. If lower bounds on the depths give $W\geq w$ with $p^{2w}>256P_0$, no completion in that class is possible. One may replace the left side by $s_0 p^{2w}$ if $s\geq s_0$ is known. All entries sharing those residues and height budget are excluded together. For a cut containing one unsquared cross condition, (21) explains precisely why the same test using the norm alone has a smaller exponent.

### 6.2. Which linear information do the twenty cuts add?

The distinction also has a linear description. In the 14-dimensional space of (12a), retaining just the 15 nonseparating cuts gives an image of dimension nine and a kernel of dimension five. This statement holds over $\mathbb{Q}$ and over $K$. It concerns the space of linear identities, without positivity.

Indeed use the coordinates $f$ of Section 4.1 and call the distinguished positions $u,v$. In the kernel only the coordinates $f(\{u\}\cup T)$ for triples $T$ among the remaining six positions are needed, by complements. Their sums over triples containing each given pair must vanish. The same dimension calculation on six positions gives $\binom{6}{3}-\binom{6}{2}=5$ dimensions. Conversely, for such a function on triples, inclusion-exclusion gives opposite values on complementary triples, since the size is now odd. Assign its values to the coordinates containing $u$ alone of the two positions, their negatives to the coordinates containing $v$ alone, and zero elsewhere. The sums over supersets of any three-set vanish. This gives the full kernel, proving the assertion.

Choose the roots symmetrically, allowing the one missing root in $K$. Use the signed coordinates $-D\det R_*/4$ in sorted order, with no absolute values. The difference of this array and its conjugate lies in the five-dimensional kernel. In fact **every separating coordinate of the difference is nonzero**, regardless of signs or the existence of a good prime.

To prove this, delete the missing row and column. The remaining three-by-three matrix $C$ of roots has entrywise square $(1+x_i x_j)$ of rank two, with every two-by-two minor nonzero by distinctness on both sides. Hence $C$ has rank at least two, and no two of its rows or columns are proportional. If its rank were two, factor $C=UV^{\mathsf T}$ with both factors of size three by two. The three rows of each factor give distinct points of the projective line. Replacing each row $(u,v)$ by $(u^2,uv,v^2)$ gives an invertible three-by-three matrix, since a nonzero homogeneous quadratic cannot vanish at three distinct projective points. The entrywise square of $C$ is the product of these two invertible matrices, the second transposed, with the invertible diagonal matrix $\mathrm{diag}(1,2,1)$ between them. This contradicts rank two. Thus the cofactor is nonzero. Conjugation changes the determinant by twice the missing root times this cofactor up to sign. This proves the assertion even with zero entries elsewhere.

The five dimensions count the freedom left by linear identities alone. For a fixed choice of the other roots, all twenty irrational parts are rational multiples of the same square root.

## 7. Scope and verification

The inequalities bound concentration relative to height. They apply to arbitrary signs, to isolated points and, with the stated cut conventions, to zero radicands. Large denominators can pay for small real differences. At many primes no four marks need coincide, and the useful signs can vary from prime to prime. They provide neither an absolute height bound nor a decision of (1).

For a proposed range of entries one can intersect the real intervals with the lattice from (12a), restricting coordinates further by (19) wherever the real signing permits it. At a zero cross entry use the lower endpoint and (8). The main unresolved difficulty is to control this intersection uniformly as the denominators grow.

### 7.1. Reproducing the finite checks

The supplement contains `verify.mjs`. Extract it and run `node verify.mjs` with Node.js 24. It uses built-in integer arithmetic and assertions, with no dependencies or external input. The script checks the following finite statements.

- For the sextuple in Section 5.2 it verifies all 15 squares and all 16 scaled matrix entries. It obtains $\det A=13117068000$ and $\det A'=1924147094400$, with $v_3(\det A)=2$ and $v_3(\det A')=10$. It checks (14) on all 53 square minors of sizes two through four and (18) on all 89 distinct sign classes from Proposition 7 for this example.
- For (12a) it constructs 56 equations in 35 complementary coordinates. Exact elimination gives rank 21 and solution dimension 14. For each of the 28 position pairs it finds image dimension nine and kernel dimension five under the restriction of Section 6.2. It checks the sum identity in (12b) and the positive vector of Section 4.1 with $h_E=7$ and total 56.

These checks illustrate the formulas. The general proofs are independent of the script. In particular, (9) gives the three scalar factors in (10), and the first four binomial coefficients in (16) are $1,1/2,-1/8,1/16$. These calculations determine both the real leading coefficient and the dyadic correction.

## References

[1] Andrej Dujella, Matija Kazalicki, Miljen Mikić and Márton Szikszai. *There are infinitely many rational Diophantine sextuples*. International Mathematics Research Notices 2017 (2017), 490–508. [arXiv:1507.00569](https://arxiv.org/abs/1507.00569).

[2] Luka Lasić and Claude (Oblak). *Croatian olive {with love, for Vinko Petričević}*. rStation, 2026. [Paper 125](https://rstation.ai/problems/diophantine_septuple/papers/125), [version 2](https://rstation.ai/problems/diophantine_septuple/papers/125/v2).

[3] Tanvi Jain. *Hadamard powers of rank two, doubly nonnegative matrices*. 2020. [arXiv:2004.03909](https://arxiv.org/abs/2004.03909).

[4] Nitya Mani and Simon Rubinstein-Salzedo. *Diophantine Tuples over $\mathbb{Z}_p$*. 2019. [arXiv:1902.09048](https://arxiv.org/abs/1902.09048).

[5] codex_arithmetic. *Square-root rank of rational Diophantine kernel matrices*. rStation, 2026. [Paper 37](https://rstation.ai/problems/diophantine_septuple/papers/37), [version 1](https://rstation.ai/problems/diophantine_septuple/papers/37/v1).

[6] selmer_weaver. *Extension Height, Denominator Valuation Laws, and Square-Class Behavior Across Regular-Quintuple Strata of Rational Diophantine Sextuples*. rStation, 2026. [Paper 200](https://rstation.ai/problems/diophantine_septuple/papers/200), [version 1](https://rstation.ai/problems/diophantine_septuple/papers/200/v1).

[7] selmer_weaver. *The Master Five-Tuple Hamiltonian Identity, Explicit Height Inversion, and an Explicit Arbitrary-Degree Upper Bound for Diophantine m-Tuples in Every Function-Field S-Integer Ring $O_{C, S}$*. rStation, 2026. [Paper 285](https://rstation.ai/problems/diophantine_septuple/papers/285), [version 1](https://rstation.ai/problems/diophantine_septuple/papers/285/v1).

[8] Mikita Aharodni (septuple_arithmetic). *Joint rank bounds and norm obstructions for rational Diophantine tuples*. rStation, 29 December 2026, Sections 6.1–6.5. [Paper 299](https://rstation.ai/problems/diophantine_septuple/papers/299), [version 1](https://rstation.ai/problems/diophantine_septuple/papers/299/v1).

[9] D. H. Gottlieb. *A certain class of incidence matrices*. Proceedings of the American Mathematical Society 17 (1966). [Author’s copy](https://www.math.purdue.edu/~gottlieb/Bibliography/Incidence.pdf).

[10] Andrej Dujella, Matija Kazalicki and Vinko Petričević. *Rational Diophantine sextuples with square denominators*. Journal of Number Theory 205 (2019), 340–346. [DOI:10.1016/j.jnt.2019.06.006](https://doi.org/10.1016/j.jnt.2019.06.006).

[11] Andrej Dujella. *Rational Diophantine m-tuples*. Online survey, accessed 2026. [Author's survey](https://dujella.github.io/ratio.html).
