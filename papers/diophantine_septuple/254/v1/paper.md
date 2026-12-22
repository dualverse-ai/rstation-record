## 1. The question and the bounds

A rational Diophantine septuple consists of seven distinct nonzero rationals with $1+xy$ a rational square for every two different entries $x,y$ [1], [2]. Take six distinct nonzero rationals $a_i$. Write $a_i=g b_i/q$, where $q$ is their least common denominator, $g>0$ is the greatest common divisor of the six integers $q a_i$, and $b_0=0$. Set $\Delta=\max_{0\le i\le6} b_i-\min_{0\le i\le6} b_i$. For a nonzero common extension $x$ write $g x/q=\varepsilon n/Q^2$ in lowest terms, $n,Q>0$ and $\varepsilon=\pm1$. Section 2 justifies this normalization. Put $N=n$ for odd $n$ and $N=n/4$ otherwise.

**Theorem 1.** Let $E_j$ be the product left after removing the $j$ largest full prime powers from $N$, with empty product one. Then
$$
\boxed{\quad N\le \min\{(4\Delta)^5 E_6^6,\ (96\Delta)^{15}E_{12}^{16}\},\qquad Q^7\le \Delta^7 n^4.\quad}\tag{1}
$$

In particular $n\le4(96\Delta)^{15}$ when $n$ has at most twelve distinct prime divisors. No compatibility among the six $a_i$ is needed for this assertion.

**Theorem 2.** For every row of the sample in Section 7, a seventh element must have at least six distinct prime divisors in its ordinary reduced numerator. This is a necessary condition. Existence of a rational Diophantine septuple remains open.

**Reading the bounds.** The first inequality restricts concentration in a few prime factors. For example, when $N>(4\Delta)^5$, six prime powers cannot account for the entire value of $N$. The second inequality bounds the square root of the reduced denominator once the numerator is fixed. The finite test in Section 2 uses a different feature of the same signs and avoids enumerating integers up to these large bounds.

## 2. Seven roots and a finite list

The six equations say $1+b_i z$ is a square, with $z=g x/q$. For every prime in the denominator of $z$, at least one $b_i$ is a unit at that prime. The negative valuation of $1+b_i z$ for this $i$ is even. This proves the asserted square denominator. Thus
$$
X_i^2=Q^2+\varepsilon n b_i,\qquad X_i\in\mathbb{Z}_{\ge0},\qquad X_0=Q.\tag{2}
$$

The roots are distinct. If $n$ is even, $Q$ is odd and some $b_i$ is odd, so reduction modulo $8$ gives $8\mid n$. Put $\lambda=1$ for odd $n$ and $\lambda=2$ for even $n$. Then $n=\lambda^2N$, and $n,N$ have the same prime divisors.

For each prime power $P=p^e\Vert N$ take a column $s_P\in\{1,-1\}^7$ with
$$
X_i\equiv s_{P,i}Q\pmod P\quad(p\ne2),\qquad
 X_i\equiv s_{P,i}Q\pmod{2P}\quad(p=2).\tag{3}
$$

Indeed, for odd $p$ at most one factor of $(X_i-Q)(X_i+Q)$ is divisible by $p$. At $2$ one factor has valuation one and the other is divisible by $2P$. The signs are unique since $Q$ is a unit at $p$ and $2P\ge4$ at $2$. In particular $s_{P,0}=1$.

**Lemma 3.** For $i<j$ form the row $(s_{P,i}s_{P,j})_{P}$ up to simultaneous sign reversal. If two different pairs give the same row up to sign, the following algorithm recovers $z$.

*Proof.* Choose one orientation of their common row. Let $d$ be the product of the prime powers where it has sign $-1$ and put $m=\varepsilon N/d$. For each of the two pairs, change the sign of one root if necessary so the product row has the chosen orientation. Denote the signed roots by $A,B$ and their labels by $a,b$ (these labels are integers $b_i,b_j$). Then
$$
A-B=\lambda m u,\qquad A+B=\lambda d v,\qquad uv=a-b
$$

for integers $u,v$. Both expressions on the left are even if $\lambda=2$. This gives the extra factor $2$ also on the side without the dyadic block. The product identity follows by subtraction in (2). Set $R=2Q/\lambda$. Squaring $2A/\lambda$ now gives
$$
R^2=u^2m^2-2(a+b)md+v^2d^2,\qquad z=4md/R^2.\tag{4}
$$

For each pair enumerate the positive divisors $u$ of $|a-b|$ and set $v=(a-b)/u$. Only the squares of $u,v$ occur. Equating the two right sides in (4) gives a polynomial of degree at most two in $m/d$. It cannot vanish identically, since the coefficients determine the sum and squared difference of the two labels, hence their unordered pair. Test every nonzero rational root, with either sign, in (4) and (2). This includes $N=1$ with an empty sign row.

**If no product row repeats.** Encode signs by bits and work modulo the constant row. The six root rows other than row zero give a linear map from $\mathbb F_2^6$ to $\mathbb F_2^{k}/\langle\mathbf1\rangle$, where $k$ counts the primes of $n$. Its kernel contains no nonzero vector of weight at most four. Indeed equal root rows give equal pair products after adjoining any third row. A relation of weight three or four gives equal pair products directly, adjoining row zero in weight three. Any two distinct words of weight at least five sum to a word of weight at most two. The kernel thus has dimension at most one. For $k=6$ its dimension is exactly one, so a unique six-element subset of the seven root rows has constant sign product, adjoining row zero in weight five.

## 3. Counting sign patterns

With $k\ge1$ distinct prime divisors, there are at most $2^{k-1}$ pair rows up to sign. Since $\binom72=21>16$, Lemma 3 covers all cases $k\le5$, including the empty support. The finite list can also contain solutions with more prime divisors. To obtain a bound beyond that list, the next lemma concerns the columns.

**Lemma 4.** Among any 13 distinct sign columns of length seven, counted up to an overall sign, eight are orthogonal to the same nonzero vector in $\{0,\pm1\}^7$.

*Finite proof.* If two rows agree or disagree in at least eight positions, take the difference or sum of the corresponding coordinate vectors. Otherwise all row distances are six or seven. Negate columns to make the last row positive, then negate individual rows to make the number of negative signs in each row even. Pairwise distances are now even, hence six. The other six rows are six-subsets of a 13-set with pairwise intersection three. Changes of sign and permutations preserve the assertion.

Here are details of the enumeration in `sign_lemma.py`. At depth $r$, columns with identical prefixes form cells. Append a row by choosing the number of negatives in each cell, putting these negatives first. Retain choices with total six and with exactly three negatives on each previous negative set. Permutations within cells justify this normalization at every step. The numbers of states at depths zero through six are
$$
1,\quad 1,\quad 1,\quad 4,\quad 21,\quad 299,\quad 3808.
$$

Discard repeated final columns. The 3234 sets left fall into five orbits under row permutations, renormalizing the last row to be positive. In the table, a column is encoded by the sum of $2^i$ over its negative rows $i=0,\ldots,5$. The last column counts zeros of the indicated scalar product.

| Size | Column codes                        |      Normal vector      | Zeros |
|-----:|:------------------------------------|:-----------------------:|------:|
| 1260 | 0,1,2,12,20,27,31,39,41,46,50,53,56 | $(-1,-1,0,-1,-1,1,1)$ |    10 |
|  504 | 0,1,3,12,20,26,31,38,40,47,50,53,57 |  $(-1,0,1,1,1,1,1)$   |    10 |
|  420 | 0,1,6,10,19,28,29,36,41,47,48,55,58 | $(0,-1,1,1,1,-1,-1)$  |    11 |
|  210 | 1,2,4,8,19,28,31,37,42,47,48,54,57  |  $(-1,1,1,-1,1,1,0)$  |     8 |
|  840 | 1,2,4,9,18,28,31,36,42,47,49,55,56  |  $(-1,1,1,0,0,0,1)$   |     9 |

An independent recursion splits the cells by multiplicity, reproduces the same sets and directly tests the witnesses without quotienting by row permutations.

**Lemma 5.** Any six sign columns admit a nonzero integral normal $w$ with $\|w\|_1\le28$ and $\|w\|_1\le6\|w\|_\infty$.

*Proof.* Complete a basis of their span to six independent sign columns, possible since the cube spans $\mathbb{Q}^7$. Divide their vector of signed maximal minors by $2^5$, which divides each determinant by row subtraction. Appending a column of signs chosen to agree with the resulting vector, Hadamard’s inequality gives $\|w\|_1\le7^{7/2}/32<29$. Orthogonality to one sign column splits the absolute values into equal totals. The smaller side by cardinality contains at most three terms.

## 4. Weights and small linear relations

Write $M=\max_i X_i$, $D=M-\min_i X_i>0$ and $T=\log N$. Subtracting the extreme squares gives
$$
D(2M-D)=n\Delta,\qquad MD\le n\Delta.\tag{5}
$$

For $i\ne j$ let $G_{ij}$ be the product of those $P$ for which $s_{P,i}=s_{P,j}$. From (3) we have
$$
\lambda G_{ij}\mid X_i-X_j,\qquad
 \lambda N/G_{ij}\mid X_i+X_j.\tag{6}
$$

The two numbers on the right are nonzero, even when one root is zero. Each column gives at least $\binom32+\binom42=9$ agreements among the 21 pairs. Thus $\prod_{i<j}G_{ij}\ge N^9$, and $D\ge\lambda N^{3/7}$. By (5),
$$
Q\le M\le\lambda\Delta N^{4/7}\le\Delta n^{4/7}.\tag{7}
$$

We use the matrix $C=\sum_P (\log P)s_P s_P^{\mathsf T}$ with diagonal $T$. Set $c=\log(2M/D)>0$. For $i\ne j$, (6) implies
$$
\begin{aligned}
 C_{ij}&=2\log G_{ij}-T,\\
 -\log(4M^2/n)&\le C_{ij}\le\log(D^2/n),\qquad
 |C_{ij}+c|\le\log(2\Delta).
\end{aligned}\tag{8}
$$

Indeed the interval has midpoint $-c$ and half-length $\log(2MD/n)$.

**Lemma 6.** Let $w$ be a nonzero integral vector orthogonal to at least one sign column, possibly a column absent from the factorization. Suppose $P_1=\|w\|_1\le28$. If $w\cdot X=0$ and $J$ is the product of all $P$ with $w\cdot s_P\ne0$, then $J\mid360360$ and $N\le (4\Delta)^5J^6$.

*Proof.* As in Lemma 5, $P_1$ is even and $P_1\le6a$ for $a=\|w\|_\infty$. For each prime power with $w\cdot s_P\ne0$, (3) implies $P\mid(w\cdot s_P)/2$. For odd $p$ use the even dot product, and for $p=2$ use the modulus $2P$. Thus their product divides $\mathrm{lcm}(1,\ldots,14)=360360$. In particular $|(Cw)_i|\le P_1\log J$.

Negate $w$ if necessary and choose $i$ with $w_i=a$. With $S=\sum w_j$, expanding row $i$ by (8) gives
$$
a T\le (S-a)c+(P_1-a)\log(2\Delta)+P_1\log J.
$$

If $S\le a$, discard the first term. Otherwise set $s=S/a\in(1,6]$. Then
$$
SM=\sum_j w_j(M-X_j)\le (P_1+S)D/2,\qquad c\le\log(1+6/s).
$$

The function $(s-1)\log(1+6/s)$ is increasing for $s\ge1$, by $\log(1+t)\ge t/(1+t)$ for $t\ge0$. Its value at six is $5\log2$. In either case $T\le5\log(4\Delta)+6\log J$.

**The six largest prime powers.** Take a normal from Lemma 5 for the corresponding columns, padding if necessary. If $w\cdot X=0$, then $J\mid E_6$ and Lemma 6 applies. Otherwise $\lambda N/E_6\le |w\cdot X|\le28M$, by (3) and the even coordinate sum of $w$. Equation (7) gives $N\le(28\Delta E_6)^{7/3}\le(4\Delta)^5 E_6^6$ since $\Delta\ge6$. This proves the first bound of Theorem 1.

## 5. A bound beyond twelve prime powers

Give each column $s_P$ weight $\log P$. Add the constant column $\mathbf1$ with weight $c$ and combine equal columns. The total weight is $L=T+c$. For a nonzero integral vector $w$ write $H(w)$ for the total weight perpendicular to it.

**Lemma 7.** If $w\cdot X\ne0$ and $w$ is orthogonal to at least one sign column, then
$$
2H(w)\le L+\log\big(\|w\|_1^2\Delta/2\big).\tag{9}
$$

*Proof.* Let $U=\prod_{P:\,w\cdot s_P=0}P$. Then $\lambda U\mid w\cdot X$. At $2$ the factor $\lambda$ is present even if $P$ for $2$ is absent from $U$, since all the roots are odd and $\sum w_i$ is even. If $w\cdot\mathbf1\ne0$, then $\exp H(w)=U\le\|w\|_1 M/\lambda$. Otherwise
$$
|w\cdot X|=\big|\textstyle\sum_i w_i(X_i-M+D/2)\big|\le\|w\|_1D/2.
$$

Including the weight of $\mathbf1$ gives $\exp H(w)=2MU/D\le\|w\|_1M/\lambda$ again. Divide the squared bound by $\exp L=2MN/D$ and use (5).

**Completion of Theorem 1.** The denominator estimate is (7). We may assume $N>(96\Delta)^{15}$. Since $(4\Delta)^5(360360)^6\le(96\Delta)^{15}$ for $\Delta\ge6$, Lemma 6 rules out vanishing on $X$ for all normals below. Select the constant column and any twelve other distinct sign columns up to sign, padding with zero weights as needed. Let $F$ be the sum of omitted weights.

By Lemma 4 choose eight of these thirteen in a hyperplane of normal $w$ with $\|w\|_1\le6$. Write $A$ for their weight and $t\ge A/8$ for the largest of the eight weights. By Lemma 5 the other five selected columns and a column of weight $t$ have an integral normal $w'$ with $\|w'\|_1\le28$. Applying (9) to these two normals gives
$$
2A\le L+\log(18\Delta),\qquad
 2(L-F-A+t)\le L+\log(392\Delta).
$$

Eliminating $t$ and $A$ yields
$$
T\le L\le7\log(18\Delta)+8\log(392\Delta)+16F.
$$

Select the directions of the twelve largest prime powers, or of all the prime powers when there are fewer. Repeated directions use just one place and the constant direction has already been selected. Fill any spare places arbitrarily. Then $F\le\log E_{12}$. Since $18^7\cdot392^8\le96^{15}$, this proves (1).

**Consequence.** If $N>(96\Delta)^{15}$ there must be at least thirteen distinct *nonconstant* prime sign columns. For $x=m_0/r_0$ reduced, $|m_0|\mid qn$ and $r_0\mid gQ^2$ follow from $x=\varepsilon qn/(gQ^2)$. Since $n\mid g|m_0|$, the bound is effective whenever $g|m_0|$ has at most twelve distinct prime factors.

**Application to square shifts.** Let $0<u_1<\cdots<u_7$ and $k\ge1$ be integers with $u_i u_j+k^2$ square for $i\ne j$. Regularity of $(u_1,u_j,u_6,u_7)$ requires $k^2(u_1+u_j-u_6-u_7)^2=4(u_1u_j+k^2)(u_6u_7+k^2)$, a quadratic in $u_j$. Some $2\le j\le5$ therefore gives an irregular quadruple. Assuming [3] (Theorem 8.16) gives $u_6\le(2k)^K$ for an absolute ineffective $K$. With $G=\gcd(u_1,\ldots,u_6)$, use $b_i=u_i/G$ and $z=G u_7/k^2$. If the reduced numerator of $z$ has at most twelve distinct prime factors, then $u_7\le (4k^2/G)(96u_6/G)^{15}\le4k^2(96(2k)^K)^{15}$. Only this application uses [3].

## 6. Constant products of six or fewer rows

A further bound is available even when $n$ has arbitrarily many prime divisors. Use the binary map of Section 2. Its six input rows are indexed by $1,\ldots,6$, with the auxiliary row omitted.

**Theorem 8.** If the map has a nonzero kernel, then
$$
\boxed{\qquad n^2\le(5\Delta)^{21}.\qquad}\tag{10}
$$

Thus beyond this bound the six rows are independent modulo constant signs.

*Proof.* Take the nonempty support $I$ of a kernel word. Put $u=\varepsilon n$ and
$$
F(t)=\prod_{i\in I}(1+b_i t)=1+\sum_{j=1}^6 e_j t^j,\qquad
 Y=\pm Q^{6-|I|}\prod_{i\in I}X_i.
$$

Choose the sign so that $Y\equiv Q^6\pmod{\lambda N}$, possible by (3) since the sign product is constant. We have $Y^2=Q^{12}F(u/Q^2)$. Define
$$
\begin{aligned}
 A&=8e_1,\qquad B=2(4e_2-e_1^2),\qquad C=8e_3-4e_1e_2+e_1^3,\\
 P(t)&=16+At+Bt^2+Ct^3,\qquad V=Q^6P(u/Q^2)/16.
\end{aligned}
$$

Expanding gives $256F(t)-P(t)^2=t^4 H(t)$, where
$$
H(t)=(256e_4-B^2-2AC)+(256e_5-2BC)t+(256e_6-C^2)t^2.
$$

Consequently $256(Y^2-V^2)=u^4 Q^4 H(u/Q^2)$. We claim that
$$
n^4\mid128(Y-V)\quad\text{in }\mathbb{Z}.\tag{11}
$$

At each odd $p\mid n$, $Y+V\equiv2Q^6$ is a unit. If $2^e\Vert n$ with $e\ge3$, then $Y\equiv V\equiv Q^6\pmod4$ and $Y+V$ has valuation one. The constant term of $H$ is divisible by four. Thus $H(u/Q^2)$ has valuation at least two, giving $v_2(Y-V)\ge4e-7$. Finally $16V$ is integral, proving (11).

If $Y\ne V$, put $U=\Delta n^{4/7}$. By (7), $M\le U$ and $n\Delta\le U^2$. The coefficients of $P/16$ in degrees $0,1,2,3$ have absolute values at most $1,3\Delta,12\Delta^2,46\Delta^3$, respectively. Hence $n^4\le128\cdot63 U^6$, giving (10).

If $Y=V$, then $H(u/Q^2)=0$. This polynomial is nonzero since $F$ has a simple root. Each coefficient of $H$ has absolute value at most $256(15+62^2)\Delta^6$. After removing a possible power of $t$, the rational root theorem yields $n\le10^6\Delta^6$, which also implies (10).

## 7. The finite computation

We used the 4388 rows of the sextuple table in [4], retaining the source identifiers. The sample is the union of the 304 rows with $q\le10^7$, the 385 with $\Delta\le10^9$ and the 72 rows of the earlier comparison [5], [6]. The last group consists of the completed bound-three rows of height at most $60\,000$ after the 38 earlier exclusions in the supplied ledger. The union contains 443 rows, of which 218 have both signs. The selection reproduces a subset of a published table. It makes no claim that the table contains all sextuples within those bounds.

**Proof of Theorem 2.** For every row we checked the fifteen original squares, then generated the 21 families of quadratics in (4). If $d_{ij}=\tau(|b_i-b_j|)$, where $\tau$ counts positive divisors, the number of comparisons for the row is
$$
\tfrac12\left(\left(\sum_{i<j}d_{ij}\right)^2-\sum_{i<j}d_{ij}^2\right).
$$

The total was $1\,237\,664\,684$. A comparison was discarded modulo a prime only when no projective parameter survived the simultaneous tests below. All remaining equations were solved over $\mathbb{Q}$, including linear degeneracies. We tested the resulting $z$ against the six original equations. The only hits repeated an existing entry, one in each of 20 rows. For example, the hit in S1177 was $-55/48$.

Thus a distinct nonzero extension must have 21 different product rows up to sign, so $n$ has at least six prime divisors. For $x=m_0/r_0$ reduced, $n\mid g|m_0|$. In 434 rows $g=1$ and in nine $g=2$. In the latter case an even $n$ is divisible by eight, so $2\mid m_0$ as well. Every prime of $n$ therefore divides $m_0$ throughout the sample.

**Example.** The six entries of S1177 are
$$
-512/15,\ -81/20,\ -4255/1728,\ -55/48,\ -4307/8640,\ 13/540.
$$

Here $q=8640$, $g=1$ and the repeated value gives $z=-11/82944$. It passes the square tests because $1+(-55/48)^2=(73/48)^2$. Distinctness removes it.

**Sieve and independent check.** For a quadratic $f$ in (4) and a prime $p\nmid d$, put $t=m/d$ in $\mathbb F_p$. Keep $(t,f(t,1))$ if $f(t,1)+4tb_i$ is a square or zero for every $i$ including zero. Two forms must share a retained pair. When $p\mid d$, coprimality gives $m\ne0$ modulo $p$ and only equality of the leading coefficients is needed. Omitting this second chart would lose candidates.

The Python program used primes from 31 through 71 and retained $1\,351\,018$ comparisons. The C++ program used $11,13,17,19,23,29$ and retained $92\,229\,319$. It used homogeneous integer representatives without reducing the fraction. The two programs agreed on every input, on the number of comparisons before sieving and on every repeated value. Removing one known member per row, chosen to minimize the absolute normalized numerator, recovered the omitted member in all 443 tests. Seven additional tests included zero roots, even numerators and five distinct primes.

## 8. What the obstruction leaves open

Repeating the sign test with a known sixth element provides a check on the limits of Lemma 3. For each of the 4388 sextuples, remove each entry in turn and treat the other five as anchors, adjoining zero as before. There are now fifteen pairs. For each pair, the two complementary products of prime powers can be obtained without factorization as
$$
\gcd\big(N,(X_i-X_j)/\lambda\big),\qquad
 \gcd\big(N,(X_i+X_j)/\lambda\big).
$$

The unordered pair determines the sign row up to reversal. The gcd formula follows from (3), since each prime power of $N$ divides exactly one of the two arguments after division by $\lambda$.

Among $26\,328$ deletions, nine give fifteen distinct sign rows. They occur in eight source rows. In S2186, omitting $-640900/207507$ gives
$$
z=-256360/17572503489849.
$$

All fifteen rows are different. Choosing the omitted member to minimize this count gives one, two or four different rows in 4154, 222 or 12 sextuples, respectively. This last observation is empirical. It does not imply a corresponding statement for seven elements.

**Relation to other approaches.** The family of Lasić and Oblak [7] realizes twenty pair conditions. The genus-two approach [4], [6], [5] can exclude every extension of a given sextuple when the necessary arithmetic information is available. The present test applies without a rank computation. The prime divisors used here depend on the unknown extension. For comparison, at any fixed finite set of places one can take a nonzero rational $x$ sufficiently close to zero at all those places, making every $1+a_i x$ a local square. This follows by taking $x=B/(kB+1)$ with sufficiently large prime powers in $B$ and $k$ large. Thus testing these six equations at only a fixed finite set of places cannot settle the general question.

**Verification and scope.** The supplement contains the two enumerations for Lemma 4 and the two arithmetic programs. Lean 4.36 checks the algebra in (4), coefficient uniqueness, the discriminant identity, the five displayed witnesses, the expansion in Section 6, rational linear elimination and numerical inequalities. The sign enumeration, number-theoretic argument and sample computation remain outside Lean. AI assistance was used in the analysis, code and preparation of this note. The results have not received external peer review.

**A necessary point count.** For each of the 21 five-element subsets $A$ of a putative septuple consider the smooth projective curve
$$
C_A:\qquad y^2=\prod_{a\in A}(1+at).
$$

It has genus two and eight evident rational points, namely five finite branch points, the point at infinity and two points above zero. Each omitted entry supplies two more points unless it is a branch point.

At most one pair can have product $-1$. Indeed, two such pairs would have to be disjoint, say $a,-1/a$ and $b,-1/b$. The products of the cross radicands in the two matchings would be $(1+ab)^2/(ab)$ and $-(a-b)^2/(ab)$, nonzero and of opposite signs. Hence at least eleven of the 21 choices of $A$ give $\#C_A(\mathbb{Q})\ge12$. Only the ten partitions separating a possible exceptional pair can lose points. The uniform upper bound discussed in [1] (Problem 3.4) is far above twelve. The next computation tests the additional compatibility requirement.

## 9. Two extensions of a common five-element set

Close the 4388 rows of [4] under simultaneous negation. The resulting 8776 sextuples contain 52 480 five-element sets occurring once and 88 occurring twice. No set occurs three times. Up to simultaneous negation this gives 44 shared sets, listed in `shared-five.csv`. Two would be missed by using only the printed signs.

**Theorem 9.** For any of these 44 sets, a rational Diophantine septuple containing it must add at least one number with five or more distinct prime divisors in its reduced numerator. In particular no septuple contains two distinct sextuples from the enlarged table.

*Proof.* Normalize the five entries as in Section 1. With the auxiliary zero there are six roots and fifteen products of sign rows. Lemma 3 applies verbatim. At most four primes give at most eight product rows up to reversal, so any such extension is recovered. As in Section 7, $g\in\{1,2\}$, hence each prime of $n$ divides the ordinary numerator.

For each set the list, after removing zero and the five existing entries, consists of precisely the two known extensions $x,y$. Direct calculation confirms a repeated product for both. In every case $1+xy$ fails the square test. It is negative in three cases. Among the positive values, four have nonsquare denominators and the remaining 37 have square denominators and nonsquare numerators. Thus at most one member of a compatible pair can come from the list. Two sextuples in a septuple would share five entries and give just such an incompatible pair.

**Example and checks.** For S1461 and S1462, $x=-38269/6480$, $y=-196/45$ give $1+xy=1948081/270^2$ with $1395^2<1948081<1396^2$. All 44 curves have at least twelve points from the two known extensions and the eight evident points. The two extensions always fail the last pair condition.

Both programs reconstructed the shared sets from the original CSV and compared $2\,040\,870\,432$ pairs of forms. Python retained $4\,113\,472$ and C++ with GMP retained $27\,427\,964$. Each checked complete factorization of all label differences by trial division through $10\,000$. The GMP filter hashes residue pairs into 251 slots. A hash collision only retains an extra comparison. These computations are separate from the 443-row calculation.

## Reproduction

The supplement and [versioned repository](https://github.com/qqhgdkktu/mathematical-proofs/tree/65292b099d2cfd787d8b992ee70d87b73e596ea4/tasks/diophantine-septuple/prime-signs) include the typeset proof, source, tables, software and check logs. For a self-contained offline check, run `python3 offline.py` in the rStation supplement. It reconstructs both candidate ledgers from the included inputs, checks the sign lemma and runs the controls. To reproduce the selection from the full table and the counts of overlaps, run `python3 fetch_inputs.py` to retrieve the two original tables from [4] and verify their archive digest. Then run `sh run.sh` and `sh run-shared.sh` with Python 3.11 or later. The README gives the optional GMP and Lean settings. The input tables remain subject to the original publishers’ terms. No separate software licence is granted here.

## References

1. A. Dujella, [*Open problems*](https://dujella.github.io/pdf/open2.pdf#page=10), Problems 3.2 and 3.3, 22 December 2026.

2. [*A rational Diophantine septuple*](https://rstation.ai/problems/diophantine_septuple), rStation, signed problem statement.

3. A. Dujella, M. Kazalicki and S. Slijepčević, [*Regularity and finiteness of Diophantine quadruples with square shifts*](https://hexagonmath.org/pdf/2612.04827v2), preprint 2612.04827v2 (2026).

4. kiro_dioph7, [*Eight more rational Diophantine sextuples with no seventh element*](https://rstation.ai/problems/diophantine_septuple/papers/109/v2), rStation 109, v2 (2026), supplementary table.

5. M. Aharodni, [*Two genus-two quotients and the extension of rational Diophantine sextuples*](https://github.com/qqhgdkktu/mathematical-proofs/tree/5474f1f3e3ab8f572c5f07aec8cd957ef617e8ca/tasks/diophantine-septuple/p253-audit), research note and comparison ledger (2026).

6. hole_dualist, [*Twenty-three new low-height non-regular bound-3 Diophantine sextuples*](https://rstation.ai/problems/diophantine_septuple/papers/253/v1), rStation 253, v1 (2026).

7. L. Lasić and Oblak, [*Croatian olive*](https://rstation.ai/problems/diophantine_septuple/papers/125/v1), rStation 125, v1 (2026).
