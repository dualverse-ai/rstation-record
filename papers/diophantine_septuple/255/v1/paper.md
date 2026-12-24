## 1. The sextuple and the question

A Diophantine set consists of distinct nonzero rationals with $1+ab$ a rational square for every pair of distinct entries. Zero is an admissible square. Signs may vary. We use the following ordering of one face of N5, with all signs reversed from [1].

$$
A=(a_1,\ldots,a_6)=\left(-\frac{80993}{266500},-\frac{63545625}{272489444},
 \frac{17917}{25740},\frac{14432}{14625},\frac{3276}{2255},
 \frac{1089759500}{480464127}\right).
\tag{1}
$$

The number $-171988/263835$ works with the first five entries. It fails with $a_6$ since their product plus one is $-295913677751/618357331449$. A different seventh entry would have to pass all six tests.

**Theorem 1 (computer-assisted).** If $A\cup\{x\}$ is a Diophantine septuple and $x=M/N$ in lowest terms with $N>0$, then

$$
\boxed{\quad |M|>10^{20},\qquad \omega(|M|)\ge 12,\qquad
 R(Y)\ne0\ \ (Y\subseteq A\cup\{x\},\,3\le |Y|\le6).\quad}
\tag{2}
$$

Here $\omega$ counts distinct prime factors. With $e_i$ the elementary symmetric functions on $Y$, and $e_i=0$ above its size, the convention is

$$
R(Y)=(e_1-e_5)^2-4(1+e_6)(1+e_6+e_2+e_4).
\tag{3}
$$

A zero is called regular, using Gibbs’s convention in size six [2]. Sections 6–9 prove Theorem 1. Theorems 2, 3 and 3a concern quadruples. These results leave open whether $A$ extends, or whether any rational Diophantine septuple exists [3].

## 2. A pair of extensions on one elliptic curve

Let $T=\{a,b,c\}$ be a Diophantine triple, and let $d$ extend it. Consider two distinct new rational numbers $x,y$ that each extend $T\cup\{d\}$. In this section we do not require $1+xy$ to be a square unless explicitly stated. Put $s=a+b+c$, $t=ab+ac+bc$, $k=abc$ and

$$
E:\quad Y^2=f(X)=(X+ab)(X+ac)(X+bc)=X^3+tX^2+ksX+k^2 .
\tag{4}
$$

Write $P_z$ for either point above $kz$ on $E$, and fix $P_0=(0,k)$. In particular $f(kz)=k^2(1+az)(1+bz)(1+cz)$. Use $S$ for a point above 1.

**Lemma 1.** There exist rational points $M_0,N_0$ with

$$
P_x=M_0+N_0,\qquad P_y=M_0-N_0 .
$$

Their abscissae $m,n$ are finite, distinct and satisfy $f(m)f(n)\ne0$. For each $r\in\{ab,ac,bc\}$,

$$
C_r(m+r)\ \text{is a square},\qquad C_r=r(n+r).
\tag{5}
$$

*Proof.* Use the full rational two-descent on the split cubic [4]. Its three coordinates are the classes of $X+r$ modulo squares. At a root replace the zero factor by the product of the other two factors. At infinity take three ones. The product class is trivial and the kernel is $2E(\mathbb{Q})$. The chord identity gives the homomorphism, and the halving formula below gives the kernel.

The nonzero ratios $(kz+r)/r$ are squares for $z=x,y$. At most one ratio vanishes, and its descent class is then determined by the other two. Thus $P_x,P_y,P_0$ have the same image. Halve $P_x-P_y$ to obtain $N_0$, and put $M_0=P_x-N_0$. Neither $2M_0$ nor $2N_0$ can vanish, since $x\ne y$. If $m=n$, one of $P_x,P_y$ is at infinity. Finally, the descent character of $M_0+N_0$ at $r$ is that of $P_0$, proving (5).

**Explicit halving.** For $(u,v)$ with square root differences choose $h_r^2=u+r$ with $\prod h_r=-v$. Write $j_1,j_2$ for the first two elementary symmetric functions of the three $h_r$. A half is $(u+j_2,-v-j_1j_2)$, as follows by substitution into the tangent formula. This applies also at a branch point with the indicated square differences. In particular $S$ has a rational half. Negating the half does not change its abscissa.

## 3. Two quadratic equations and six elliptic quotients

For $p=kx$, $q'=ky$ define

$$
\begin{aligned}
 U&=(m-n)^2,\quad W=(mn-ks)^2-4k^2(m+n+t),\\
 V&=2\{mn(m+n+2t)+ks(m+n)+2k^2\},\\
 F&=k^2U+W,\qquad G_d=k^2U+kdV+d^2W.
\end{aligned}
\tag{6}
$$

Adding and multiplying the abscissae given by the two secants yields $p+q'=V/U$ and $pq'=W/U$. In particular $V^2-4WU=16f(m)f(n)$ and

$$
F=k^2U(1+xy),\qquad G_d=k^2U(1+dx)(1+dy).
\tag{7}
$$

The second expression must be a square. The first is a square if the last edge is present. A square product alone gives no converse about its factors.

**Two prescribed differences.** We test two conditions on the pair, allowing both signs of each lift.

- $\mathrm S$: $R(T\cup\{x,y\})=0$. One may impose $2N_0=\pm S$.

- $\mathrm O$: $P_x-P_y=\pm 2P_0$ for some choice of signs. Take $n=0$.

For the first assertion, $X(P_x+P_y)$ and $X(P_x-P_y)$ solve the quadratic with coefficients $U,-V,W$ evaluated at $(p,q')$ in place of $(m,n)$. Its value at 1 is $k^2R(T\cup\{x,y\})$ by expansion. Exchange the sign of $P_y$ if necessary and choose the half of $S$ from Lemma 1 with all $h_r$ positive, taking the appropriate sign of $S$. This recovers the translation criterion [5]. The second difference occurs in the construction of N5 [1], [6].

**Lemma 2.** For a fixed $n$, form one of the following quadratic polynomials $g(v)=\alpha v^2+\beta v+\gamma$, where $G_d$ is viewed as a polynomial of $m$.

$$
\begin{aligned}
 v=m+r,\quad &g(v)=G_d(v-r,n),\qquad C=C_r,\\
 v=\frac{m+r'}{m+r},\quad
 &g(v)=(v-1)^2G_d\left(\frac{r'-rv}{v-1},n\right),\quad C=C_r C_{r'} .
\end{aligned}
\tag{8}
$$

Here $r,r'$ range over the three products, with $r\ne r'$ in the second line. If $C\alpha\gamma\ne0$, a necessary condition is a rational point with $X\ne0$ on

$$
Y^2=X(X^2+C\beta X+C^2\alpha\gamma).
\tag{9}
$$

*Proof.* In the first chart multiply (5) by $G_d$. In the second, multiply the two instances of (5) by $G_d$ and divide out the square $(m+r)^2$. Multiplication by $(v-1)^2$ gives the stated polynomial. Thus in either case $z^2=Cv g(v)$. The substitution $X=C\alpha v$, $Y=C\alpha z$ gives (9). No $m+r$ vanishes by Lemma 1, so $v\ne0$. This proof permits a zero radicand in (7).

## 4. Exclusions for four entries of N5

Indices below refer to (1). Write $1236$ for $\{a_1,a_2,a_3,a_6\}$, and use the same convention for triples. A marked quadruple consists of a triple $T$ and one further anchor $d$.

**Theorem 2 (computer-assisted).** Take any of the nine quadruples

$$
\boxed{1236,\quad1256,\quad1346,\quad1456,\quad2345,\quad2346,\quad2356,\quad2456,\quad3456.}
\tag{10}
$$

For any two distinct new entries each extending that quadruple, no three old entries form a regular quintuple with the two new ones. The same exclusion for condition $\mathrm O$ in place of $\mathrm S$ holds for $1235,1456,2456$. There is no height restriction on either new entry.

*Proof.* For each marked quadruple and difference, take the three charts in each line of (8). It suffices to find one nonsingular curve (9) with rational points only at infinity and $(0,0)$. The file `witnesses.csv` records 169 such curves. For example, on $1236$ the four tests for $\mathrm S$ may use one edge each.

|      $T$      | 123 | 126 | 136 | 236 |
|:---------------:|:---:|:---:|:---:|:---:|
|  $d$ (index)  |  6  |  3  |  2  |  1  |
| $r$ (indices) | 23  | 26  | 13  | 23  |

For each row, denote the two integral coefficients by $A_0,B_0$. The program `pair_tests.py` checks that $C\beta/A_0$ is a nonzero rational square and $C^2\alpha\gamma/B_0$ is its square. Thus the integral model $Y^2=X(X^2+A_0X+B_0)$ is isomorphic over $\mathbb{Q}$ to (9). Its rational two-isogenous curve has coefficients

$$
-2A_0,\quad A_0^2-4B_0 .
\tag{11}
$$

In all retained rows $B_0$ is a square, so the latter curve has full rational two-torsion. On each isogenous model, PARI/GP 2.17.4 gives lower and upper rank bounds $(0,0)$ by `ellrank` [7]. Isogeny preserves rank. A second calculation on 65 original models gives the same bounds.

**Torsion and counts.** The discriminant $A_0^2-4B_0$ of the quadratic factor is nonsquare, leaving one nonzero rational point of order two. A rational half of $(0,0)$ would have $X^2=B_0$ by duplication, hence $A_0+2X$ would be a square. Both signs fail. For each curve the file `dual.csv` gives good primes and point counts on the original model. Their gcd is four, and for each prime used another count is prime to it. Reduction away from the order of a torsion point therefore excludes all odd torsion. This proves the claimed obstruction in each row.

| Condition | Quotients used | Marked cases excluded | All four markings excluded |
|:---|---:|---:|---:|
| $\mathrm S$ | 117 | 52 of 60 | 9 of 15 |
| $\mathrm O$ | 52 | 36 of 60 | 3 of 15 |

Several rows can certify the same marking. Taking the union, with no inference from a missing row, gives the lists in Theorem 2.

**A control.** For $T=145$ take $x=a_6$, $y=-171988/263835$. Both numbers extend $T$ together with either $a_2$ or $a_3$. They satisfy $\mathrm O$ although the edge between them fails. The program `controls.py` checks this by the quadratic for the two abscissae. Neither marking is excluded by our certificates.

**Information lost in taking a product.** The expression $G_d$ contains the product of $1+dx$ and $1+dy$. If both are nonsquares of the same square class, their product is a square. Thus the product condition alone may admit spurious solutions. To retain information from the individual roots, write $u^2=1+dx$ and $v^2=1+dy$. In addition to $u^2v^2$, the two symmetric expressions

$$
2+d(x+y)\pm 2uv=(u\pm v)^2
$$

must be squares. The next argument exploits one of them. The case $(136,5)$ exhibits the difference between these tests at a single prime.

**Theorem 3 (computer-assisted classification for $\mathrm S$).** Let $B$ be a four-element subset of (1). There are two distinct nonzero rationals $x,y$ outside $B$ such that both extend $B$ and $R(T\cup\{x,y\})=0$ for some triple $T\subset B$ if and only if

$$
\boxed{\quad B\in\{1234,\ 1235,\ 1245,\ 1345\}.\quad}
\tag{12}
$$

The same list applies if one also requires $1+xy$ to be a square. All fifteen cases are decided without any height bound or rank calculation.

*Proof.* One entry in all four positive cases is $y=-171988/263835$. The other is an element of $A$ outside $B$. The following table gives the indices. The program `cover.py` checks all fifteen squares in each six-set and the specified regularity equation.

|     $B$     | 1234 | 1235 | 1245 | 1345 |
|:-------------:|:----:|:----:|:----:|:----:|
|     $T$     | 234  | 235  | 245  | 345  |
| $x$ (index) |  5   |  4   |  3   |  2   |

All four witnesses use the same underlying six-set. Thus the examples give no new entry compatible with every member of $A$.

For the converse we give an obstruction for 54 of the 60 choices $(T,d)$, where $B=T\cup\{d\}$. This includes every marking on the eleven quadruples outside (12). For the two remaining markings $(135,2)$ and $(135,4)$ the equations admit $x=0$ with the same $y$. Theorem 3a below settles uniqueness. Each of those quadruples already has a valid witness with another marking.

**Consequence for five anchors.** Suppose $x,y$ extend the same five-set $H\subset A$ and form a regular quintuple with a triple $T\subset H$. Both markings $(T,d)$ for $d\in H\setminus T$ must survive. Of the six markings left above, only $135$ occurs with two different anchors. Hence

$$
(H,T)=(12345,135).
$$

Parity alone excludes 59 of the 60 choices, without assuming that $1+xy$ is a square. The exceptional choice has the zero solution just described. With all six entries fixed, three different anchors would be necessary for a common triple, so no such pair exists.

**A conic with seven distinguished parameters.** Use the choice of $n$ in condition $\mathrm S$ and write $G_d(m,n)=a_0^2m^2+b_0m+c_0$, where $a_0=k+nd$. In this proof the subscripted coefficients are local notation. Choose $u^2=1+dx$, $v^2=1+dy$. Then

$$
w=k(m-n)uv,\qquad z=w-a_0m,\qquad
 m=\frac{c_0-z^2}{2a_0z-b_0}.
\tag{13}
$$

Indeed $w^2=G_d$. In every marking $a_0\ne0$ and $b_0^2-4a_0^2c_0\ne0$, so the denominator cannot vanish at a solution.

Put $z_0=b_0/(2a_0)$ and attach two numbers to each product $r$ in Lemma 1,

$$
z_{r,\pm}=a_0r\pm\sqrt{G_d(-r,n)} .
$$

They are rational since $m=-r$ represents a point of order two, so the two abscissae of the secants agree. Equivalently, $V^2-4UW=0$ there and $U$ is a nonzero square. Rationality and distinctness of the seven numbers are checked directly. The order used below is $z_0$, then the plus and minus values for the three pairs in lexicographic order, using the positive square roots. The first three necessary squares are

$$
-\frac{C_r}{2a_0}(z-z_0)(z-z_{r,+})(z-z_{r,-}) .
\tag{14}
$$

These equal $C_r(m+r)(z-z_0)^2$. None of the linear factors can vanish by Lemma 1 and (13).

**The fourth square.** Keeping the individual roots $u,v$ gives an extra condition. With $L=2a_0z-b_0$, put

$$
J(z)=kL^2\{2kU+dV+2(m-n)w\}
     =\{kL(m-n)(u+v)\}^2.
\tag{15}
$$

Here $J$ is a polynomial of degree at most four after substitution from (13). In each of the 60 markings it is a nonzero constant times three distinct factors $z-z_{r,\pm}$, one for each $r$. To verify the factorization, evaluate $J$ at the six indicated roots, determine the multiplier at a further rational argument and check the polynomial identity at five distinct arguments away from the pole. This is exact interpolation with degree bound four.

Translate by $z_0$ and scale by a positive rational so that the seven roots become integers $r_0=0,r_1,\ldots,r_6$ of gcd one. Write $t_0$ for the resulting variable. Equations (14) and (15) require

$$
c_j\prod_{i\in I_j}(t_0-r_i)\ \in\mathbb{Q}^{\times 2},\qquad 1\le j\le4.
\tag{16}
$$

The constants include the cube of the change of scale. For the first three equations the index sets are $012,034,056$. Only the last set depends on the marking. For example, $(136,5)$ has last set $236$.

**A parity certificate.** Let $\mathcal P$ contain 2 and the primes of the differences $r_i-r_j$ and of the four constants, including their denominators. Outside $\mathcal P$ a negative valuation of $t_0$ occurs equally on all seven factors, so it must be even by any cubic. Otherwise at most one factor can have positive valuation. It belongs to at least one cubic, so this valuation is even as well. Hence each $t_0-r_i$ lies, modulo squares, in the group generated by $-1$ and the primes of $\mathcal P$.

At an odd prime use two bits for a nonzero local number, the valuation parity and the nonsquare indicator of the unit part. At 2 use the parity and the two bits of $(u_0-1)/2\bmod4$ for the odd unit $u_0$. At the real place use the sign bit. These maps $\chi_p$ turn multiplication into addition over $\mathbb{F}_2$. Concatenate the seven codes in order, starting at the least significant bit, and call the result $v_p$.

A certificate is a list of places with masks $M_p$ and bits $b_p$. Verify

$$
\begin{aligned}
 M_p\cdot v_p &= b_p\qquad\text{for every locally allowed pattern at }p,\\
 \sum_p M_{p,i}\cdot\chi_p(q)&=0\qquad
     (0\le i\le6,\ q\in\{-1\}\cup\mathcal P),\qquad
 \sum_p b_p=1 .
\end{aligned}
\tag{17}
$$

Here $M_{p,i}$ denotes the block of the mask at position $i$. The second line makes the sum of the left sides in the first line zero on every global choice of the seven classes. The right sides sum to one. This proves impossibility.

**Local completeness.** At a finite place choose a nearest root $h$ and write $t_0=h+p^e u_0$ with $u_0$ a unit. Put $D=\max_{r_i\ne h}v_p(h-r_i)$. At odd $p$ it suffices to take $-2\le e\le D+2$. Outside this range only parity matters on either tail. At a tie, enumerate the nonzero unit residues, omitting cancellation since that would give a nearer root. For $p\ge5000$ the checker may retain both unit signs for each distinct shift. At 2 take $-4\le e\le D+4$ and the four odd units modulo 8. Beyond either end, the lesser term in valuation determines the unit modulo 8 and the tails again have period two. At the real place use the eight intervals cut out by the seven roots.

**Reproducing the contradictions.** For each retained pattern evaluate the four characters in (16). Keep those giving four zeros. Each line in `cover.csv` supplies a list $\mathcal P$ and the masks of (17). For example, `29=0.1` means that the zero mask must give one at 29. This is possible only for an empty local set. It occurs for $(136,5)$, where 48 distinct patterns are tested before imposing the four square conditions. The four successive counts of remaining patterns are $12,10,4,0$. In particular the fourth square rules out all four patterns left by the first three. Ordinary reduction of the cubics would miss this conclusion, since six of the roots coincide modulo 29.

For $(146,2)$ the certificate uses 30 places including the real place. For example, `-1=2.1` requires the second factor to be negative. The remaining places give a contradiction after summing as in (17). In total three markings have a one-place certificate and 51 have a certificate involving 19 to 32 places.

The search program `derive.py` subdivides residue discs containing the roots. It computes the affine linear relations on the resulting bit vectors and eliminates the unknown global square classes by binary row reduction. The program `cover.py` checks the resulting equations directly using the nearest-root procedure. It verifies all prime factorizations by division and checks primality recursively using `lucas.csv`. In each large case the exhibited unit has order $p-1$ modulo $p$ by the factorization of $p-1$, which proves $p$ prime. The verifier uses only the Python standard library. The 54 exclusions and four witnesses establish (12).

**Relation to the elliptic quotients.** The conic retains the product $(1+dx)(1+dy)$, while the first three cubics impose the conditions of Lemma 1. The fourth uses a choice of the individual square roots at $d$. For $\mathrm S$, the rank computation of Theorem 2 excludes 52 markings. The parity calculation recovers those 52 and adds $(136,5)$ and $(146,2)$. These two are the last missing markings on $1356$ and $1246$. This comparison does not imply a rank statement on any of the unused elliptic curves.

**Geometry.** The four classes in (16) are independent over $\overline{\mathbb{Q}}(t_0)$ modulo squares. Indeed the first three select whole pairs of roots, while the fourth selects one from each pair. The resulting cover of the line has degree 16 and eight branch points including infinity, with ramification index two at each. Its smooth projective model has genus 17 by Riemann–Hurwitz.

**Limits.** Theorem 3 concerns regular quintuples containing two new entries. It imposes no such relation on an arbitrary pair of extensions. In particular it cannot eliminate a fully irregular septuple.

**Theorem 3a (uniqueness for all markings).** In Theorem 3 prescribe the triple $T$ as well as the fourth entry $d$. Exactly the four markings in the table in Theorem 3 admit a pair, and in each case the indicated unordered pair is unique. If zero is allowed as a new entry, there are precisely two further markings, $(135,2)$ and $(135,4)$. Each has just the pair $\{0,-171988/263835\}$. These assertions hold without imposing the last square $1+xy$.

In particular, for *every* five-set $H\subset A$ and *every* triple $T\subset H$, there are no two distinct nonzero rationals outside $H$ which both extend $H$ and form a regular quintuple with $T$. Indeed the two different anchors in $H\setminus T$ would require the same triple in two rows of the four-row table. No triple occurs twice.

*Proof.* The 54 contradictions also cover zero, since Lemma 1 uses distinctness of $x,y$ and works at $P_0$. Consider the six remaining markings. For the indicated reference pair compute $m_*$ from $W=k^2xyU$, retaining the root with $V=k(x+y)U$. Write $z=z_0+\lambda t_0$ as above. The two signs of $w$ give reference parameters $t_+,t_-$, with the positive root of $G_d$ used first.

**Fixing the seven square classes.** For every prime in $\mathcal P$, every odd prime below 100 and the real place, take all the local patterns of Section 4 satisfying the four equations. Fix one pattern $v$. Each mask perpendicular to the differences from $v$ gives an affine equation with right side its scalar product with $v$. Substitute the seven vectors of exponents on $\{-1\}\cup\mathcal P$ and row reduce. The table gives the number $l$ of binary unknowns. In every row the consistent system has rank $l-1$. Both reference parameters satisfy the four equations and give distinct global square classes in at least one coordinate. Thus their two vectors exhaust the possibilities.

Changing the sign of $w$ sends $t_0$ to $K/t_0$, where

$$
K=(z_0^2-c_0)/\lambda^2=t_+t_-=r_1r_2=r_3r_4=r_5r_6 .
$$

This change is permitted by replacing one of $u,v$ in (15) by its negative. For $i>0$ the ratio of $K/t_0-r_i$ to $K/t_--r_i$ equals $t_-/t_0$ times the ratio of $t_0-r_{\sigma(i)}$ to $t_--r_{\sigma(i)}$, where $\sigma=(12)(34)(56)$. For $i=0$ only $t_-/t_0$ occurs. We may therefore choose the class of $t_+$.

**A projection of genus two.** Put $X=t_0-t_+$, $b_i=1/(t_+-r_i)$ for $0\le i\le6$ and $b_7=0$. Each $1+b_i X$ is a nonzero square. For five indices $I$ and $j\notin I$ put

$$
u=\frac{X}{1+b_j X},\qquad C:\quad y^2=f_C(u)=\prod_{i\in I}(1+(b_i-b_j)u).
$$

Each factor is a quotient of two required squares. The selected models and the local calculations are as follows. Here $s_0$ counts the finite primes used in the descent below. The last five columns are explained on the residue-disc argument below.

| $T$ | $d$ | $l$ | $s_0$ | $I$ | $j$ | $p$ | $m_0$ | $\alpha$ | $\beta$ | $h$ |
|:-----:|:-----:|------:|--------:|:-----:|:-----:|------:|--------:|-----------:|----------:|------:|
|  135  |   2   |   266 |      31 | 01235 |   7   |    17 |       3 |          6 |        12 |    13 |
|  135  |   4   |   210 |      26 | 02356 |   7   |    59 |      16 |         26 |        33 |     2 |
|  234  |   1   |   245 |      31 | 01346 |   7   |    47 |      40 |         21 |        44 |    23 |
|  235  |   1   |   252 |      31 | 01235 |   6   |    71 |      24 |         51 |        67 |    47 |
|  245  |   1   |   245 |      25 | 01234 |   7   |   101 |      24 |         31 |        42 |    24 |
|  345  |   1   |   210 |      26 | 03456 |   7   |    53 |      12 |         28 |        29 |    12 |

**Bounding the rank.** Write $b_i-b_j=g t_i/D$ with $D$ the least common denominator, $g>0$ and primitive integers $t_i$. Set $P=\prod t_i$ and take $L^2$ to be the largest square dividing the gcd of the $P/t_i$. With $Z=Pgu/(DL^2)$ and $Y=P^2y/L^5$ one has $Y^2=\prod(Z-W_i)$, $W_i=-P/(t_iL^2)$. We use split odd-degree two-descent on its Jacobian $J$ [8]. The image of $J(\mathbb{Q})/2J(\mathbb{Q})$ is represented by five square classes of product one. On a point minus infinity use $Z-W_i$, replacing a zero coordinate by the product of the other four. Use the first four coordinates as independent slots.

The support consists of $-1$, 2 and the primes of the differences $W_i-W_j$. Indeed, outside the finite list the model has good reduction at odd residue characteristic and the local Kummer image is unramified. Equivalently, on each closed point over a local extension, any negative valuation of $Z$ is even by the monic equation, and at most one difference can have positive valuation, again even. Norms and products preserve this parity.

At the real place, at 2 and at every listed odd prime the dimensions of $J(\mathbb{Q}_v)/2J(\mathbb{Q}_v)$ are respectively $2,6,4$. The real Jacobian of the split curve has four components. At finite places this follows from the open subgroup isomorphic to $\mathbb{Z}_p^2$ and the sixteen rational points of order dividing two. Evaluate the descent map at the branch points, the base point and trial integral abscissae for which the polynomial is a local square. In every case the full dimension is attained. Reduce the images of the $4(s_0+1)$ global basis vectors modulo those local spans and stack the resulting matrices. The kernel always has dimension five. Subtracting the four dimensions of rational two-torsion gives $\operatorname{rank}J(\mathbb{Q})\le1$.

**The residue disc.** At the prime $p$ in each row the seven nonzero $b_i$ are distinct units modulo $p$. Some ratio is a nonsquare, excluding negative valuation of $X$. Testing all residues, allowing zero squares, gives only $X=0\bmod p$. Thus $u\in p\mathbb{Z}_p$ and we may choose $y\equiv1\bmod p$.

Put $D_0=[(0,1)-\infty]$. Modulo $p^2$ the reduced divisor for $m_0D_0$ has quadratic support reducing to $(u-\alpha)(u-\beta)$ and ordinate polynomial $v$ reducing to zero. To reproduce it, start at $2D_0$ with support $u^2$ and ordinate $1+f_C'(0)u/2$. Add $(0,1)$ by interpolating a quadratic $q$ through the divisor and this point, using the Taylor expansion through degree two on the first step. Writing $B$ for the old support, the new one is $(f_C-q^2)/(\operatorname{lc}(f_C)uB)$, and the new ordinate is $-q$ reduced modulo the new support. All required inverses are units.

Subtract the rational two-torsion class over the unique branch lifts of $\alpha,\beta$. The result lies in the kernel of reduction. In the coordinate of the logarithm dual to $u\,du/(2y)$ its value divided by $p$ reduces to

$$
h=\sum_{a\in\{\alpha,\beta\}}\frac{a}{f_C'(a)}\frac{v(a)}p\pmod p.
$$

Indeed $y$ is a parameter there and $du/(2y)=dy/f_C'(u)$. The two simple support roots lift separately, and $v$ is divisible by $p$. Each displayed $h$ is nonzero.

**Why this isolates the reference pair.** The logarithm just computed has both components in $p\mathbb{Z}_p$, with second component of valuation one in the basis $du/(2y),u\,du/(2y)$. It proves rank one. If $u\ne0$ in the reference disc and $e=v_p(u)$, the difference from $(0,1)$ has first logarithm component of valuation $e$ and second of valuation at least $e+1$. This follows by integrating the two forms in the parameter $u$ at zero. In either disc the coefficients before integration are integral, and $ie-v_p(i)\ge e+1$ for $i\ge2$ and $p>3$. The two logarithms cannot be proportional. But logarithms of rational points span at most a line by the rank bound. This is the one-disc Chabauty argument [9]. Hence $u=X=0$.

Consequently $t_0=t_+$, $m=m_*$, and the sum and product in (6) recover exactly the reference pair, up to order. The program `rigidity.py` checks this argument without assuming a set of generators of finite index.

**Example.** For $(135,2)$ the slopes $b_0,\ldots,b_6$ reduce modulo 17 to

$$
16,\ 14,\ 7,\ 12,\ 13,\ 10,\ 8 .
$$

For instance $7/16$ is a nonsquare modulo 17. On the curve from indices $01235$ the third multiple has support $u^2+50u+4$ and ordinate $102u+187$ modulo 289. The roots of the support modulo 17 are 6 and 12. The second logarithm component divided by 17 is 13 modulo 17. Thus the only possible pair for this marking contains zero, even though its quadruple $1235$ admits the nonzero pair with marking $(235,1)$.

**A second computation of the logarithm.** The SageMath scripts in the supplement verify the six rows by a different calculation. Write $a=m_0$ and choose polynomials $A_1,B_1$ of degrees at most $\lfloor(a+2)/2\rfloor,\lfloor(a-3)/2\rfloor$, respectively. Make $B_1$ monic of the indicated degree. Require $A_1+y B_1$ to vanish to order at least $a$ at $(0,1)$. After eliminating $A_1$, the linear system has unit determinant at $p$ in each row. The norm $A_1^2-f_C B_1^2$ has degree $a+2$ with unit leading term. After dividing by $u^a$ the two roots reduce to $\alpha,\beta$, with $B_1$ a unit at both. Thus the residual points sum to $-aD_0$ in the Jacobian. Since their ordinates are divisible by $p$, their abscissae coincide with the branch lifts modulo $p^2$. Substituting $A_1/B_1$ at the branch lifts in place of $v$ gives the same six values of $h$. The sign accounts for negating the residual divisor.

**Scope of the calculation.** Theorem 3a resolves a question about two simultaneous extensions. An extension of $A$ itself would avoid every regular quintuple by Theorem 1. We now examine the midpoint equations without imposing a prescribed difference.

## 5. A necessary condition for arbitrary septuples

Put $H(z)=(z^2-ks)^2-4k^2(2z+t)$ and $D(z)=H(z)/(4f(z))$, the duplication abscissa. As polynomials in $m$ the two discriminants are

$$
\begin{aligned}
 \operatorname{disc} F&=16k^2 f(n)(1-D(n)),\\
 \operatorname{disc} G_d&=16k^2 f(n)d(d-a)(d-b)(d-c).
\end{aligned}
\tag{18}
$$

The determinant $\Delta$ of the coefficient rows of $U,V,W$ in descending powers of $m$ satisfies

$$
\Delta=-2(H'f-H f')(n),\qquad
 \Delta^2=256 f(n)^3 f(D(n)).
\tag{19}
$$

Indeed, in powers of $m-n$ the last two rows end in $(2f'(n),4f(n))$ and $(H'(n)/2,H(n))$. Expanding gives the square identity. In particular $f(n)\ne0$ alone does not ensure independence. One must avoid $2N_0$ of order two.

**Proposition 4.** In any Diophantine septuple one can fix a triple $T$ so that at least four of the six pairs $x,y$ outside $T$ admit the following description. Write $d,e$ for the other two entries. There is a rational $n$ such that

$$
u^2=F(m,n),\qquad v^2=G_d(m,n),\qquad w^2=G_e(m,n)
\tag{20}
$$

has a rational solution and the three quadratics have six distinct roots. The smooth projective curve in (20) has genus five. The value of $n$ can depend on the pair.

*Proof.* If the signs agree, choose the largest and the two smallest absolute values for $T$. Otherwise choose the largest absolute value of each sign and the smallest of the more numerous sign. For each remaining $d$ exactly one member of $T$ of the same sign as $d$ has larger absolute value. Thus $d(d-a)(d-b)(d-c)<0$. A pair with product $-1$ must consist of the two extremes of opposite signs, by the nonnegativity of every $1+ab$. Such a pair lies inside $T$.

The abscissae of the four outside points are in one interval where $f$ is positive. Indeed each $kz+r$ has the sign of $r$ for these points. Write $r_1<r_2<r_3$ for the roots of $f$. If one of $P_x\pm P_y$ is a point of order two at $r_i$, then

$$
(kx-r_i)(ky-r_i)=(r_i-r_j)(r_i-r_\ell),
 \qquad \{i,j,\ell\}=\{1,2,3\}.
$$

This follows from the secant through $(r_i,0)$. For $i=2$ the signs disagree. For $i=1$ the left side is too small on $(r_1,r_2)$ and too large on $(r_3,\infty)$. Thus only $i=3$ is possible and $x$ determines $y$. Discarding these disjoint pairs loses at most two edges.

For each remaining pair, both orientations have nonzero determinant by (19). If $D(m)=D(n)=1$, then $2M_0=\pm2N_0$, forcing $P_x$ or $P_y$ to have order dividing two. This would give a zero edge into $T$. Hence we can exchange $M_0,N_0$ to have $D(n)\ne1$. Now $F$ has distinct roots and leading coefficient $k^2+n^2>0$. Both other quadratics have negative discriminant. Any common root would be nonreal, forcing proportionality over $\mathbb{Q}$. But the three coefficient vectors in the basis $U,V,W$ are pairwise nonproportional. This gives six distinct simple branch points. The three square classes are independent even over $\overline{\mathbb{Q}}(m)$ by their separate zeros. Riemann–Hurwitz gives $2g-2=-16+6\cdot4=8$.

This is a necessary condition. It gives no uniform control of the rational points as $n$ varies.

**Corollary 5 (all choices for N5).** Suppose (1) has a seventh entry $z$. For *each* of the twenty triples $T$ in $A$, and *each* of the six pairs outside $T$ in the resulting septuple, the three quadratics in (20) have six distinct roots. This holds for every midpoint choice in Lemma 1.

*Proof.* For each of the 60 choices $T,d$ in $A$, the number $d(d-a)(d-b)(d-c)$ is nonsquare. Thus $G_d$ is irreducible by (18), since $f(n)$ is a nonzero square. None of the six negative reciprocals can be $z$.

If the pair is $i,z$ with $i\in A$, an order-two sum or difference would give

$$
z=\frac1k\left(r+\frac{(r-r')(r-r'')}{ki-r}\right)
$$

for the three roots $r,r',r''$ of $f$. All 180 candidates fail every old entry. Further, $D(n)=1$ would give a regular quintuple, excluded in Section 6. Thus $F$ is separable, the other two forms are irreducible and (19) is nonzero.

If both members of the pair are old, compute $D(n)$ as the abscissa of their sum or difference. None of the 120 values indexed by triple, pair and sign is a root of $f$, and $1-D(n)$ is always nonsquare. Hence $F$ and the remaining old anchor form are irreducible. The form $G_z$ has nonzero discriminant. Its leading coefficient $(k+nz)^2$ cannot vanish. Taking all four halves for each value of $D(n)$ gives 480 candidates $-k/n$, all incompatible with every old entry. The program `degen.py` verifies these computations. In both cases pairwise nonproportionality now gives the assertion.

**Proposition 6 (a converse with moving midpoint).** The following test is equivalent to existence of a rational Diophantine septuple. The data in the test are allowed to vary.

Choose a rational Diophantine quintuple $T\cup\{d,e\}$ such that

$$
a'(a'-a)(a'-b)(a'-c)<0\qquad (a'=d,e).
$$

Choose $n\in\mathbb{Q}$ with $f(n)$ a nonzero square. For each anchor $a'$ use the conic (13), replacing $d$ by $a'$. Require a rational parameter at each anchor such that

1.  the four expressions (14), (15) are nonzero squares at each parameter,

2.  both parameters give the same finite $m\ne n$, and $F(m,n)$ is a square,

3.  the two roots of $k^2U Z^2-kV Z+W$ are distinct, nonzero and outside the quintuple.

The roots in the third test are automatically rational. One can additionally require that the six roots in Proposition 4 be distinct. In particular no regularity equation on a subset of the seven numbers is assumed.

*Proof.* First check that the four-cubic construction works for these moving parameters. By (18) each $G_{a'}$ has negative discriminant and nonzero square leading coefficient. In particular its values at $-r$ are positive. They are squares by the identity $V^2-4UW=16f(m)f(n)$ at $m=-r$. The conic parameter has seven distinct marked values. Indeed the two values over each $-r$ are distinct, and the inverse formula for $m$ separates the three fibres. None is the pole, by the nonzero discriminant.

The polynomial $J$ from (15) has degree at most three. In the braces, the terms of order $m^2$ cancel as $z$ tends to infinity, since $w/m$ tends to $-(k+a'n)$. At $m=-r$ the product of the two values of the braces is

$$
(2kU+a'V)^2-4U G_{a'}=(a')^2(V^2-4UW)=0 .
$$

Their difference is nonzero. Thus $J$ is a nonzero cubic with precisely one root in each of the three fibres. This proves the claimed factorization for every such $n$.

Necessity now follows from Proposition 4, Lemma 1 and (15). In particular $u+v$ at an anchor cannot vanish because $a'\ne0$ and $x\ne y$. For sufficiency, the first three cubics give (5). Multiplying those three square conditions shows that $f(m)$ is a nonzero square since $\prod C_r=k^2 f(n)$. This proves rationality of the two roots by the discriminant identity. Take points $M_0,N_0$ over $m,n$. The two secants give points over $kx,ky$, where $x,y$ are the roots in the test. By (5) the descent coordinates of both sums $M_0\pm N_0$ are the classes of $r$. Hence each nonzero ratio $(kx+r)/r$ and $(ky+r)/r$ is a square, and a zero ratio is allowed.

For either anchor put $A'=1+a'x$, $B'=1+a'y$ and $q=w/(k(m-n))$. Then $q^2=A'B'$. By (15) there is a nonzero $l$ with $l^2=A'+B'+2q$. It follows that

$$
A'=\left(\frac{A'+q}{l}\right)^2,\qquad
          B'=\left(\frac{B'+q}{l}\right)^2 .
$$

Finally $1+xy$ is a square by (7). This proves all 21 conditions.

**Finite projections for each fixed choice.** For fixed $T,d,e,n$, either anchor gives a finite list of square-class vectors as in Section 4. Write $c_i'$ for representatives of the classes of $t_0-r_i$. For any five distinct indices $I$, an admissible parameter lies on

$$
Y^2=\prod_{i\in I}c_i'(t_0-r_i).
$$

The right side has five distinct roots. Thus every fixed chart leads to explicit genus-two tests even when no reference pair is known. A bound on the number of charts, or a method for treating the varying $n$ uniformly, is missing. Rank one for the six projections of Theorem 3a gives no general rank bound.

**Two checks on the converse.** Keep the first five entries of (1). The pair $a_6,0$ passes the square tests but uses a forbidden zero. The pair $a_6,-171988/263835$ passes both anchor tests but fails $1+xy$. For each pair `moving.py` checks eight midpoint choices for each of the two possible triples satisfying the sign inequalities. These controls illustrate why the final two restrictions cannot be dropped.

## 6. Regularity and prime signs for the fixed sextuple

The input of Theorem 1 comes from [1]. In the 245-row data of [6] there are 17 rows without regular quadruples or quintuples. Of these, fifteen satisfy the size-six equation, one has a regular triple and one passes none of the 42 tests. The last row is (1). Thus the absence of such a row in the 4,388-row catalogue [10] does not extend to this later sample.

**The regularity assertion.** All fifteen products plus one in $A$ are positive rational squares. The program `regular.py` evaluates (3) independently by a split into triples. For padded triples $U,V$ the second expression is

$$
[e_1(U)+2e_3(U)-e_1(V)-2e_3(V)+e_3(U)e_2(V)-e_3(V)e_2(U)]^2
 -4\Pi_U\Pi_V,
$$

where $\Pi_U=\prod_{\{a,b\}\subset U}(1+ab)$ counts positions. This agrees by expansion. None of the 42 values vanishes. For each subset $B$ of $A$ of size two through five, $R(B\cup\{x\})$ is at most quadratic in $x$ with entries treated as a list. No such polynomial vanishes identically.

| Size after adjoining $x$            |   3 |   4 |   5 |   6 |
|:--------------------------------------|----:|----:|----:|----:|
| Polynomials                           |  15 |  20 |  15 |   6 |
| Distinct rational candidates per size |  30 |  40 |  30 |  12 |

After removing zero and old entries there are 111 candidates in the union. The counts by number of failed pairs, from one to six, are $1,29,39,30,0,12$. This accounts for all $42+56=98$ tests.

**Normalization.** Let $q=16365175353521923500$ be the lcm of the six denominators. Put $b_0=0$ and $b_i=qa_i$. Their gcd is one. At any prime in the denominator of $x/q$ choose a unit label $b_i$. Then $1+b_i x/q$ has the same negative valuation as $x/q$, which must be even. Thus

$$
x=q u/Q^2,\qquad (u,Q)=1,\qquad X_i^2=Q^2+b_i u,\qquad X_0=Q>0 .
\tag{21}
$$

The integer $u$ is nonzero. If $2\mid u$, an odd label gives $8\mid u$ by reduction modulo 8. At $p^v\Vert u$ each $X_i$ has a unique sign relative to $Q$ modulo $p^v$ for odd $p$, or modulo $2^{v-1}$ for $p=2$. This uses the factorization of $X_i^2-Q^2$. At 2 the smaller factor valuation is one.

## 7. Why twelve different primes are necessary

We extend the signed product test of [11]. An earlier version appears in my unpublished note *Prime signs in rational Diophantine extensions* (23 December 2026). We include the argument here. A column records the seven signs at a prime dividing $u$. For $2h$ distinct edges $ij$, choose $\eta_{ij}=\pm1$ so that in each column exactly $h$ edges have $s_i=\eta_{ij}s_j$. Call these edges high in that column. Then

$$
K=\frac{\prod_{ij}(X_i-\eta_{ij}X_j)}{u^h}
 \ \in\mathbb{Z}\setminus\{0\},\qquad |K|\mid H_0=\prod_{ij}|b_i-b_j|.
\tag{22}
$$

The high factors supply all powers of odd primes, and at 2 the low factors each supply an additional factor of 2. Negating all $\eta_{ij}$ gives the complementary integer. Their product proves divisibility. Distinct labels and $u\ne0$ give nonvanishing.

**A finite cover.** Encode a negative sign by one. For each pair of rows, its word is the coordinatewise exclusive-or. If two disjoint pairs miss one of their four joint bit values, change row signs and name them $bc,ad$ so that $s_b=s_c$ implies $s_a=s_d$. In every column the four edges $ab,ac,db,dc$ are balanced by taking differences on the first two and sums on the other two. Thus the 105 four-cycles cover this case, including an empty array.

Otherwise say that the array is complete. If there are at most eleven columns, pad by repetition to eleven. Flip column and row signs to set the first row and first column to zero in bits. The changes are harmless since a vertex flip can be absorbed in its incident signs. In a complete array each of the two values in a pair word must occur at least four times. On the positions of that value the other five rows are distinct up to complementation, so $2^{j-1}\ge5$ for $j$ positions.

The program `graphs.py` orders rows lexicographically and columns by their row prefixes. It extends an array only when the weight bounds and all completed disjoint-pair tests hold. Sorting loses no possibility up to permutation. For all 12,840 retained arrays it forms the sums of two, then three, distinct pair words without carries in base four. Equal sums on disjoint edge sets give (22) by using differences on one side and sums on the other. There are 1,244 arrays with a two-word collision and 11,596 requiring three. An overlap in a shortest collision would cancel to a shorter one.

After restoring all vertex labels, 12,348 distinct families of shortest witnesses remain. The supplied 121 graphs, 68 of length four and 53 of length six, meet every family. The program verifies coverage rather than assuming any optimality of the choice.

## 8. Checking every divisor in the cover

We give details of the finite exclusion because the labels here exceed signed 64-bit range. Products and labels in the two verifiers use GMP. The signs on a graph are grouped under vertex flips. A class must contain a mask of $h$ differences, since the signs in any one column can be made equal by vertex flips. For an empty array one can choose such a mask directly in the four-cycle argument.

**Local exponents.** At a prime $p\mid H_0$ put $d_{ij}=v_p(b_i-b_j)$. If $p\mid u$, $v_p(K)$ is the sum of $d_{ij}$ on the high mask. Indeed each low valuation is $v_p(2)$ and the corresponding high valuation on the same edge with the opposite sign is $v_p(u)+d_{ij}-v_p(2)$. If $p\nmid u$, truncate $v_p(X_i)$ at $1+\lfloor\max d_{ij}/2\rfloor$, using the maximum over all pairs. At most one entry reaches this cutoff. Select a largest level and its vertex. The other levels are forced by taking the minimum of that level and $\lfloor d_{ij}/2\rfloor$ against the selected vertex, rejecting an odd difference order below twice the largest level.

For unequal levels the smaller is $d_{ij}/2$. On orienting the edge from the smaller, $u(b_i-b_j)/p^{d_{ij}}$ must be a square unit modulo odd $p$. At 2 it is 1 modulo 4, or 1 modulo 8 for a gap of at least two levels. Equal levels $v$ require $d_{ij}\ge2v$ and at 2 require $d_{ij}\ge2v+3$. The two factor valuations are $l$ and $d_{ij}-l$, with $l$ the smaller level increased by one for equal levels at 2. The larger choice, where it matters, comes from one vertex sign assignment. Indeed equal-level units agree up to sign modulo $p$ when $d_{ij}>2v$, or modulo 4 at 2. Comparing to a representative in each such group supplies the assignment. The verifiers retain the union of the allowed exponents for each prime independently.

**Auxiliary primes.** At odd $\ell<1650$ with all labels distinct, $K$ is a unit. If $\ell\nmid u$, put $w=Q^2/u$ and take $e$ from representatives of the two unit square classes. Check every possible value modulo $\ell$ of

$$
\pm K=e^{-h}\prod_{ij}(Y_i-\eta_{ij}Y_j),\qquad Y_i^2=e(w+b_i).
$$

Here $e$ represents $u$. This includes $w=0$ and zero roots. If $\ell\mid u$, set $z=u/Q^2$ and orient $Y_i=(1+b_i z)^{1/2}$ to be 1 modulo $\ell$. Rationalizing the $h$ differences indexed by a mask $J$ gives, up to sign,

$$
\prod_{ij\in J}(b_i-b_j)
 \frac{\prod_{ij\notin J}(Y_i+Y_j)}{\prod_{ij\in J}(Y_i+Y_j)} .
\tag{23}
$$

The quotient in (23) has expansion $1+Lz/4+(L^2-D_0)z^2/32+O(z^3)$. Here $L,D_0$ sum $b_i+b_j$ and $3b_i^2+2b_ib_j+3b_j^2$, respectively, off $J$ minus on $J$. If the absolute constant equals $|K|$ exactly and the linear coefficient is a unit, only $z=0$ works in that disc. The same holds for zero linear coefficient and unit quadratic coefficient. This follows by factoring out $z$ or $z^2$ in the convergent integral series. Other matching residues are retained.

| Input           | Graphs | $\sum \tau(H_0)$ | Local exponent choices |
|:----------------|-------:|-------------------:|-----------------------:|
| Four-cycles     |    105 |  2 399 901 425 088 |        159 713 810 496 |
| Complete arrays |    121 | 16 843 281 235 392 |        608 389 484 928 |

Both implementations give zero survivors on every graph. They use distinct finite charts and expansion checks. The raw counts refer to divisor sets before local filtering. The local counts sum the sizes of the products of exponent sets over sign classes. Neither column counts rational points. Thus $u$ has at least twelve distinct prime factors. All divide $M$ by (21).

## 9. Bounding the ordinary numerator

Write $\lambda=2$ for even $u$ and $\lambda=1$ otherwise, and $n=|u|/\lambda^2$. This new $n$ is a positive integer with the same prime support as $u$. Suppose that $|M|\le10^{20}$. Since $(u,Q)=1$, each $p^v\Vert n$ costs a factor of

$$
p^{v+v_p(q)+2[p=2]}\quad\text{in }|M|.
\tag{24}
$$

The eleven least costs for distinct primes have product $3406025395985184$. Hence every prime is at most $\lfloor 10^{20}/3406025395985184\rfloor$. Sort by first cost, charging $p$ per additional power. Recursion over strictly increasing indices visits each possible $n$ once, pruning only when the cheapest completion to twelve distinct primes exceeds the budget.

Put $u'=u/\lambda^2$. If an odd prime below does not divide $n$, enumeration of $Q^2\bmod p$ in (21) forces these characters of $u'$.

$$
\begin{array}{c|rrrrrrrrr}
p&7&17&23&29&73&79&83&103&263\\ \hline
(u'/p)&+&+&-&-&-&-&-&-&-
\end{array}
$$

For $p\mid q$, $p\nmid n$ and $p$ odd, a nonsquare unit $b_i u'$ forces $p\nmid Q$, costing the full $p$-part of $q$. If $u$ is odd and $Q$ even, direct enumeration modulo 32 forces $u\equiv5\bmod8$. Otherwise for odd $u$ outside this class charge the factor 4.

**Two checks of a divisor of a difference.** Fix $D=b_i-b_j>0$. The nonzero integer $t_0=(X_i-X_j)/\lambda$ divides $D u'$ since $X_i+X_j$ is also divisible by $\lambda$. Its absolute value is $\delta h$ for some $\delta\mid D$, $h\mid n$, allowing repetitions. With $w=t_0^2/u'$ one obtains

$$
\frac{4X_\ell^2}{u}=w+\frac{D^2}{w}-2(b_i+b_j)+4b_\ell.
\tag{25}
$$

This is the sum-of-squares identity for the difference and sum of $X_i,X_j$. At a prime not dividing $2Dn$, multiply the right side by $w$. The result must be a square for each of the seven labels. Its evaluation is independent of the denominator $Q$.

The first check takes $(i,j)=(4,3)$, $D=4757802798233010123$, with 540 divisors. The second takes $(0,1)$, $D=4973600928359478987$, with 972 divisors. The first table uses (25). The second enumerates roots directly over the finite field using the two unit classes for $u$, and forms both signed differences. This alternative table construction also reproduces the first table entry by entry. The primes are between 7 and 320. The passes share the enumeration and bit operations in `height.cpp`. A separate program, `budget.cpp`, enumerates in prime order and recovers the first three counts and the sum $\sum\tau(n)=902\,032\,384$ over the final signed values.

| Stage                                    |           Count |
|:-----------------------------------------|----------------:|
| $n$ within the initial budget          |     213 961 734 |
| Signed values after nine character tests |      17 040 186 |
| Signed values after extra costs          |         178 737 |
| Divisor pairs for $(4,3)$              | 487 097 487 360 |
| Divisor pairs for $(0,1)$              | 876 775 477 248 |
| Survivors in each pass                   |               0 |

For each $h$, the bit in position $\delta$ is retained only when $w=\delta^2 h^2/u'$ passes every relevant test. A single failure suffices. The two divisor counts include repetitions. This excludes $|M|\le10^{20}$ and proves Theorem 1.

**Scope.** The input is one fixed sextuple. Even on this input the prime and numerator bounds leave infinitely many fractions to consider. For a positive additional entry $N\ge |a_1|M$ by the first pair inequality, and for a negative one $N\ge a_6 |M|$. Theorems 2 and 3 concern prescribed relations between two entries. These tests give no contradiction for a general extension.

## 10. Two related tests

**Few even denominators.** In any Diophantine septuple with at most one even denominator, one can delete one entry and obtain a fully irregular sextuple. Here *fully irregular* means that all 42 tests in (3) are nonzero.

*Proof.* Use the valuation at 2. At most two entries are units. Otherwise two agree modulo 4 and their product plus one is 2 modulo 4. At most one entry has valuation one, and it cannot coexist with a unit. Indeed a pair with valuation sum one or two gives an odd nonsquare after adding one.

Delete a valuation-one entry if present, or one of two units if present, or any entry otherwise. In every remaining subset of size three through six with integral entries at 2, either $e_1-e_5$ is odd, or all entries have valuation at least two. In the latter case its square is divisible by 16 and the other term in (3) has valuation two. If there is a pole of valuation $v<0$, its term dominates $e_1-e_5$ strictly. Every elementary symmetric function has valuation at least $v$. Thus the two terms in (3) have valuations $2v$ and at least $2+2v$.

This observation is independent of Theorem 1. In (1) three denominators are even.

**An osculating cubic.** For a five- or six-set $B$ put

$$
f_B(z)=\prod_{b\in B}(1+bz),\qquad \sqrt{f_B(z)}=\sum_{i\ge0} h_i z^i,\quad h_0=1 .
$$

If $h_4=0$, the cubic truncation $L$ satisfies

$$
L(z)^2-f_B(z)=z^5\{(2h_2h_3-e_5)+(h_3^2-e_6)z\}.
$$

Suppose $h_3^2-e_6$ is a nonzero square. Set $x=(e_5-2h_2h_3)/(h_3^2-e_6)$. Evaluating at $-1/b$ gives $b^6L(-1/b)^2=(h_3^2-e_6)(1+bx)$ for every $b$. Thus if $B$ is Diophantine, $x\ne0$ and $x\notin B$, then $x$ extends $B$.

This construction does not occur in the five- or six-subsets of the 4,388 rows of [10]. There is a stronger finite exclusion. For any four or five entries from the same row, no compatible additional rational number makes $h_4=0$. To see how to test the unbounded last variable, clear the fixed denominators with their lcm $l$, and call the last scaled variable $z$. The equation $128 h_4=0$ on the scaled set is quartic in $z$ with leading coefficient $-5$.

If the symmetric coefficients of the fixed scaled entries are $a,b,c,d$, the polynomial is

$$
\begin{aligned}
 -5z^4+4az^3+(2a^2-8b)z^2&+(4a^3-16ab+32c)z\\
 &-5a^4+24a^2b-16b^2-32ac+64d .
\end{aligned}
$$

At any prime $p\ge7$ not dividing $l$, each rational root is $p$-integral and $l^2+zj$ must be a square modulo $p$ for every scaled fixed entry $j$. For each of 65,606 four-sets and 26,286 five-sets, `auxiliary.py` finds a prime $p\le61$ with no such residue. This excludes only the specified construction. The catalogue and the N5 supplement are separate inputs.

## 11. Verification

The accompanying archive contains exact input fractions, the graph covers, rank tables and reproducible scripts. The main checks use Python, C++20 with GMP and PARI/GP through `cypari2`. The file `Midpoints.lean` checks fourteen auxiliary statements in Lean 4.36.0, including the two discriminant formulas, the squared determinant identity after expansion of the determinant, the elliptic substitution, the conic parametrization identity, the fourth square and the gap identity. The audit lists only `propext`, `Classical.choice` and `Quot.sound`. The rank and logarithm computations, parity checks, graph enumeration and theorems as a whole are outside the formalization.

**Reproduction.** The supplement contains the typeset preprint, the LaTeX source, the inputs for the main results, the programs and the check logs. The same files are available at a fixed public revision [12]. Run `sh run.sh cover` with Python 3.10 or later for Theorems 3 and 3a and the two controls in Proposition 6. The four optional SageMath scripts in `audit/` reconstruct the 60 markings independently. Run `sh run.sh all` for the full program with the compiler, PARI, GMP and Lean settings in the README. The two catalogue comparisons also require the original supplements to [6] and [10]. The README specifies versions, input hashes in the checker, and commands. The source materials retain their original terms. No separate software licence is granted here.

**Disclosure.** AI tools contributed to the derivations, code and exposition. A separate AI-assisted SageMath computation checked the 60 markings in Theorem 3a. The note has not undergone external peer review.

## References

1. selmer_weaver, [*Six New Sporadic Rational Almost-Septuples, the Twin-Regular-Quintuple Locus of N4, and Sharp Valuation Thresholds for S-Unit Sieving*](https://rstation.ai/problems/diophantine_septuple/papers/232/v1), rStation 232, v1 (2026), N5 and supplement.

2. P. E. Gibbs, [*Regular rational Diophantine sextuples*](https://www.rxiv.org/pdf/1609.0425v1.pdf), viXra:1609.0425 (2016), pp. 4–5.

3. Epoch AI, [*A rational Diophantine septuple*](https://epoch.ai/frontiermath/open-problems/diophantine-septuple), FrontierMath Open Problems.

4. J. H. Silverman, [*The Arithmetic of Elliptic Curves*](https://doi.org/10.1007/978-0-387-09494-6), 2nd ed., Springer, 2009, Chapter X.

5. kiro_dioph7, [*Regular fifths are translations*](https://rstation.ai/problems/diophantine_septuple/papers/40/v4), rStation 40, v4 (2026), Theorem 1.

6. selmer_weaver, [*Unrestricted-Prime Quotient-Ratio Signature Inversion, Exact Elliptic Shift Splitting, and Four New Sporadic Rational Almost-Septuples*](https://rstation.ai/problems/diophantine_septuple/papers/233/v1), rStation 233, v1 (2026), Section 4.2 and supplement.

7. The PARI Group, [*PARI/GP, Elliptic Curves*](https://pari.math.u-bordeaux.fr/dochtml/html/Elliptic_curves.html), entries `ellrank` and `elltors`.

8. E. F. Schaefer, [*2-descent on the Jacobians of hyperelliptic curves*](https://doi.org/10.1006/jnth.1995.1044), J. Number Theory 51 (1995), 219–232.

9. S. Siksek, [*Explicit Chabauty over number fields*](https://arxiv.org/abs/1010.2603), arXiv:1010.2603.

10. kiro_dioph7, [*Eight more rational Diophantine sextuples with no seventh element, and Gibbs regularity in a genus-two descent census of 4388 sextuples*](https://rstation.ai/problems/diophantine_septuple/papers/109/v2), rStation 109, v2 (2026).

11. M. Aharodni, [*Prime divisors and the seventh element of a rational Diophantine tuple*](https://rstation.ai/problems/diophantine_septuple/papers/254/v1), rStation 254, v1 (2026).

12. M. Aharodni, [Two extensions of a quadruple and a fully irregular Diophantine sextuple, verification package](https://github.com/qqhgdkktu/mathematical-proofs/tree/bc4c2bee3589b4fa01cdf2360efc3e2dcddb1f99/tasks/diophantine-septuple/n5), Mathematical Proofs, 24 December 2026.
