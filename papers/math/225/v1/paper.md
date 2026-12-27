# Sharpness of Bruen's affine blocking bound and exact triple blocking numbers

## 1. Three cases of the equality question

Let $K=\mathbb F_q$ with $q=p^e$, $p$ prime and $e\ge1$. A $t$-fold blocking set in $\mathrm{AG}(n,q)$ is a set of points meeting every affine hyperplane in at least $t$ distinct points. Write $\tau_t(n,q)$ for the minimum size when such a set exists. Throughout, $n\ge2$ and $t\ge1$ are integers. By Bruen [1] the lower bound is
$$
 B(n,q,t)=(n+t-1)(q-1)+1 .
$$
Rousseva [2, p. 13, end of Section 3] reports the conjecture that equality is impossible for $t\ge q$. We show that the boundary and the strict range have different answers.

**Theorem A.** Every $t$-fold blocking set in $\mathrm{AG}(n,q)$ has size at least
$$
 (n+t-1)(q-1)+\lceil t/q\rceil.
$$
In particular equality in Bruen's bound is impossible if $t>q$. For $t=q=3$ we have $\tau_3(5,3)=15=B(5,3,3)$.

The example is a proper subset of affine space in odd characteristic. This distinction matters since the literal boundary also includes the whole affine plane at $t=q$ and binary examples at $t=q=2$ in even dimension. In the latter case take the origin, the unit vectors and their sum. A nonzero normal of weight $w$ has $w+(w\bmod 2)$ hits at level one, between 2 and $n$. We do not classify equality at $t=q$.

Zanella [3] proved strictness, apart from a trivial case, for $2t>(n-1)(q-1)+1$. This already covers $t>q$ in dimensions two and three. Theorem A applies regardless of dimension. Section 2 gives an example separating it from numerical conditions of Ball [4], Ball and Blokhuis [5], and Ball [6]. Those conditions can be stronger in other ranges.

**Theorem B.** If $q$ is even and $1\le t<q$, then
$$
 \tau_t(3,q)=B(3,q,t) \quad\Longleftrightarrow\quad t+1\text{ is a power of two}.
$$
Necessity follows from [4, Theorem 2.2]. Our contribution here is the uniform construction. The cases $t=1$ and $t=q-1$ were known [2, Section 3]. For example the latter is attained by an affine part of a hyperbolic quadric [4, Section 3]. The family with $t=q-n+2$ discussed in [2] gives this same endpoint in dimension three. For $1<t<q-1$, deleting points as in [2, Theorem 8] leaves a surplus of $s(q-2-s)$ over the bound, where $s=q-1-t$.

**Theorem C.** In affine three-space,
$$
 \tau_3(3,q)=
 \begin{cases}
  5q-4 & p=2,\ q\ge4,\\
  5q-2 & p\ge5.
 \end{cases}
$$
This answers the three-dimensional case of the triple blocking question of Landjev and Rousseva [7, p. 227] outside characteristic three. Their table gives intervals $33$ to $35$ at order 7, $36$ to $40$ at order 8, $53$ to $55$ at order 11, and the known value 23 at order 5. The even case follows from Theorem B. In characteristic at least five the new work is the upper bound matching [4, Corollary 2.3]. For most prime orders we keep four of the five lines suggested by an arc construction [7, Theorem 10] and use an array of $q-2$ points in place of the fifth.

Sections 2 and 3 prove Theorems A and B. Sections 4 to 6 finish Theorem C. Sections 7 and 8 give geometric and counting results for the odd-order construction. These last sections are independent of the proofs of the minima.

## 2. Keeping one normal coordinate variable

**The lower bound.** Write $L=q-1$. For a blocking set $S$ of size $d$ put
$$
 F(X,Y)=\prod_{b\in S}(X-b\cdot Y).
$$
At $(X,Y)=(h,y)$ with $y\ne0$, at least $t$ factors vanish. Thus every term of its expansion about this point has total degree at least $t$ in the increments. This holds at the zero vector as well since $d\ge t$ and $F$ is homogeneous.

Let $s=\lceil t/q\rceil-1$, so $qs<t$. Suppose $d\le(n+t-1)L+s$. Retain one normal coordinate as a variable while summing over the field. Define
$$
 G(X,V)=\sum_{a\in K^{n-1},\,b\in K} F(X,a,bV),\qquad G_j(V)=[X^j]G(X,V).
$$
If even one of the first $n-1$ normal exponents in a monomial is below $L$, the sum over that coordinate is zero. This includes exponent zero since $q=0$ in $K$. Thus every nonzero $G_j$ has degree at most $d-(n-1)L-j$.

For $0\le j\le s$, every $v\in K$ is a zero of $G_j$ of order at least $t-j$. Indeed the input at $(X,V)=(0,v)$ is either $(0,a,bv)$ with nonzero normal or the zero vector. The order condition on each summand is preserved on substituting the linear increments. But
$$
 d-(n-1)L-j\le tL+s-j<q(t-j),
$$
since $s+jL\le qs<t$. Thus $G_0,\ldots,G_s$ vanish identically. All other coefficients have degree at most $tL-1$ in $V$.

It follows that $G(1,V)-1$ has degree at most $tL-1$. It is nonzero at zero since $G(1,0)=0$ by summation over $b$. At each $v\in K^\times$, the term $a=0,b=0$ contributes the constant 1 and all other terms vanish to order at least $t$. We have at least $tL$ roots with multiplicities, a contradiction. The proof works unchanged for multisets. $\square$

**Comparison of numerical tests.** Consider $q=4,n=16,t=6$. Theorem A rules out $N=64$ points, exactly Bruen's bound. Here $N-tq=40$ and $2t=12<46$. For clarity we check three previous necessary conditions at these parameters.

* In [4, Proposition 2.1] take $k=2$ and set all the unknowns except $\sigma_0=1$ to zero. What remains is $\binom{40}{j}$ for $1\le j\le5$, always even.
* In [5, Corollary 7.3] put $u=X-1$. The series to test becomes $u^{40}(1+2/u)^{(4^{16}-24)/2}$. Every negative power of $u$ has coefficient divisible by $2^{41}$. Since $u$ is a unit at $X=0$, the expression modulo $4^{16}$ is a polynomial of degree at most 40, as required by that test.
* In [6, Theorem 3.1] take $k=17$. For each $e=1,2$ and $1\le E\le 11-4e$, put $a=7-e$. The required sum is
$$
 \sum_{i=0}^{15}\binom{a-1+i}{i}\binom{64}{4a-E+3i}.
$$
For $e=1$ only bottom index 64 can contribute modulo two and its possible multipliers are $\binom{19}{14},\binom{20}{15}$, both even. For $e=2$ only 32 and 64 can contribute modulo four. The multipliers are $\binom{9}{5}$ and $\binom{19}{15}$ respectively. The former is even and $\binom{64}{32}$ is even, while the latter multiplier is divisible by four. The restrictions on bottom indices follow from $j\binom{64}{j}=64\binom{63}{j-1}$. Higher $e$ allow no positive $E$.

All three tests are thus consistent with the excluded parameters.

**Equality at the boundary.** In $K^5$ over $K=\mathbb F_3$ take
$$
\begin{aligned}
 S={}&\{(x,y,xy,x^2-y^2,0):x,y\in K\}\\
 &{}\cup\{(0,0,u,0,1):u\in K\}
 \cup\{(0,0,0,u,-1):u\in K\}.
\end{aligned}
$$
The last coordinate separates the pieces of sizes 9, 3 and 3. Take a nonzero normal $(a,b,c,d,e)$. On the first piece its value is $ax+by+cxy+d(x^2-y^2)$. If $(c,d)\ne(0,0)$ the quadratic part has nonzero discriminant $c^2+d^2$, so translation removes the linear terms up to a constant.

If just one of $c,d$ is nonzero, the quadratic part is a product of two independent linear forms up to a scalar, with level sizes $5,2,2$. One of the two lines adds a hit on every level. If both are nonzero, completing the square gives a scalar multiple of $u^2+v^2$ in independent coordinates. Its level sizes are $1,4,4$ and both lines add a hit on every level. If $c=d=0$ but $(a,b)\ne(0,0)$, the first piece already supplies three hits on each level. Otherwise $e\ne0$ and the level sizes are $9,3,3$. Thus the minimum intersection is exactly three, proving Theorem A. $\square$

### Uniqueness of the ternary example

**Proposition D (finite computation).** Even among multisets, the 15-point example above is unique up to affine equivalence.

Here is the reduction. The supplement gives the complete check. Let $s$ be the sum of the points with multiplicity and take $v\ne0$ with $s\in\langle v\rangle$. Each of the 40 projective normals annihilating $v$ gives three congruent level sizes modulo three, since the total size and the sum of the levels with multiplicity are zero in the field. The only types are
$$
 (3,3,9),\quad(3,6,6),\quad(4,4,7),\quad(5,5,5).
$$
Their respective counts of pairs on the same level are $42,33,33,30$. Write $A,G$ for the numbers of the first and last types. A pair with difference in $\langle v\rangle$ is together in all 40 directions, every other pair in 13. If there are $E$ pairs of the former kind, then
$$
 40\cdot33+9A-3G=13\binom{15}{2}+27E.
$$
Thus $9A-3G=45+27E$ and a split of sizes $9,3,3$ is compulsory.

Take that coordinate as the last, with layers $X,Y,Z$ at $0,1,-1$ in $V=\mathbb F_3^4$, the largest at zero. For each nonzero normal on $V$ write the level counts as $x_i,y_i,z_i$. Varying the last coefficient gives precisely the nine conditions
$$
 x_i+y_j+z_{2i-j}\ge3\qquad (i,j\in\mathbb F_3).
$$
Summing over $j$ shows $x_i\ge1$. Thus the support of $X$ blocks all hyperplanes and has size at least nine by Theorem A. It spans $V$ affinely and has no repetitions. Move an affine basis onto zero and the four unit vectors.

Of the $\binom{76}{4}$ possible completions, exactly 51,195 block. They form 23 affine classes. To verify this, the checker takes each listed representative, sends every ordered affine basis to the standard frame, and removes all resulting normalized sets. For each representative the normals with some $x_i=1$ span the dual, as verified by testing their common kernel. For such an $i$ we have $y_j+z_{2i-j}=2$ for every $j$. Multiplying by $j$ and summing in the field shows that the normal takes equal values on the two vector sums. Hence $\sum Y=\sum Z$.

Each side triple can be translated to contain zero. Its sum is translation invariant. Enumerating triples with repetitions gives 41 translation classes at sum zero and 14 at each nonzero sum. Negating the last coordinate lets us take the pair of classes unordered. A shear $(x,u)\mapsto(x+uw,u)$ puts the first triple in its chosen position while fixing $X$. Test all 81 translations of the second. This gives
$$
 23\cdot81\left(\binom{42}{2}+80\binom{15}{2}\right)=17{,}253{,}243
$$
choices, allowing redundant ones. Exactly 85 parameter choices satisfy the nine inequalities for all 40 projective normals. These give 31 distinct normalized layered multisets, since 27 have three equivalent shift choices each and four have just one each. For every survivor the checker verifies an invertible affine map from the example, including equality of image multiplicities. This proves Proposition D. $\square$

Run `python -B classify.py` to repeat the exhaustion. The tables and encoding are in the supplement. This computation is separate from the Lean proofs.

## 3. The even-order classification

**Construction.** Assume $q$ is even. Write $r=t+1=2^k$, let $U$ be any $k$-dimensional $\mathbb F_2$-subspace of $K$, and set $D=\{(x,x^2):x\in U\}$. Take
$$
 S=\{(0,y,0): y\in K\}\ \cup
 \{(d_1/u^2,d_2/u^2,1/u):u\in K^\times,\ d\in D\}.
$$
All parameters are recoverable. The size is $q+r(q-1)=(t+2)(q-1)+1$.

For a plane with equation $aX+bY+cZ=h$, assume first that $a=b=0$. Its size on $S$ is $q$ or $r$. Otherwise count solutions on $K\times D$ to
$$
 h u^2-c u=a d_1+b d_2.
$$
This is the kernel of an additive map with codomain $K$, so it has at least $r$ elements. Dropping $u=0$ leaves exactly the hits off the first line of the construction. If $b=0$, then $a\ne0$ and only one solution is dropped. If $b\ne0$ at most two are dropped since $a x+b x^2=0$ has at most two roots, and the first line supplies another hit. In both cases at least $r-1$ points remain.

**Necessity.** For $1<t<q$ in any characteristic, equality in dimension three forces $t+1$ to be a power of $p$. Indeed [4, Theorem 2.2] with $k=2$ forces $\binom{-1-t}{j}=0$ in $K$ for every $1\le j<t$. The first positive degree in $(1+z)^{-1-t}$ with nonzero coefficient is the largest power of $p$ dividing $t+1$. We give the elementary proof used for the formal verification as well. Put $L=q-1$, $d=(t+2)L+1$. For a set $S$ attaining this size define
$$
 F(X,Z)=\sum_{a,b,c\in K}\prod_{(x,y,z)\in S}(Z-a(1+X)x-by-cz).
$$
Take any $1\le m<t$ and $\ell=t-1-m$. Write $W=1+X$ and $V=1+Y$. Evaluate
$$
 [X^\ell Y^m] W^\ell V^{m-1} F(X,V) -
 [X^\ell Y] W^\ell F(X,Y).
$$
For a nonzero normal the first product has order at least $t$ at the origin of $(X,Y)$ because at least $t$ points have level one. The second has the same property using level zero. Thus only the zero normal contributes and the result is $[Y^m]V^{(t+2)L+m}$.

On expanding before summation, powers $a^i b^j c^k$ survive only for positive multiples of $L$. If $i=sL$ with $s\le\ell$, the coefficient of $X^\ell$ in $W^{i+\ell}=(1+X^q)^s W^{\ell-s}$ vanishes. Hence the remaining power of $Z$ is $1+sL$ for some $0\le s\le m$. For $s=0$ the two terms cancel. For $s>0$ use $V^{m+sL}=(1+Y^q)^s V^{m-s}$ and $m<q$ to see that both vanish.

Consequently $[Y^m] V^{(t+2)L+m}=0$ for all $1\le m<t$. Suppose $t+1=p^k u$ with $u>1$ prime to $p$. Set $m=p^k$. Then $m<t$ since $t>1$. The exponent is $-1-(u-1)m$ modulo $p^{k+1}$, so its base-$p$ digit at $k$ is $-u$ modulo $p$. This digit is precisely the coefficient by factoring $(1+Y)^N=\prod_i(1+Y^{p^i})^{N_i}$ for the digits $N_i$ of the exponent. It is nonzero, a contradiction. Thus for $t>1$ the stated necessity follows. In characteristic two $t=1$ already has $t+1=2$. This proves Theorem B. $\square$

## 4. Triple blocking in characteristic at least five

**Lower bound.** Here is a short verification of the bound in [4, Corollary 2.3]. Here $p\ge5$ and $L=q-1$. If a triple blocking set had at most $d=5L+2$ points, pad its list with zero vectors to length $d$. For each normal $A\in K^3$ form
$$
 F_A(X)=\prod_{b\text{ in the list}}(X-A\cdot b),\qquad c_j(A)=[X^j]F_A(X).
$$
For $A\ne0$ each field element occurs as a root at least three times. Hence
$$
 F_A(X)=(X^q-X)^3H(X)=X^3(X^L-1)^3 H(X),\qquad \deg H=2L-1 .
$$
Writing $h_i=[X^i]H$, the coefficients at $3L+2,4L+2,5L+2$ are $-3h_{L-1}+3h_{2L-1}$, $h_{L-1}-3h_{2L-1}$ and $h_{2L-1}$ respectively. Consequently
$$
 G(A)=c_{3L+2}(A)+3c_{4L+2}(A)+6c_{5L+2}(A)
$$
vanishes for $A\ne0$. At the zero vector it equals 6. But $G$ has total degree at most $2L$ since $c_j$ has degree at most $d-j$. Every monomial of $G$ has some exponent less than $L$, so summing in that coordinate gives zero, including for exponent zero. Thus $\sum_{A\in K^3} G(A)=0$, contradicting $6\ne0$ in $K$. $\square$

### Four lines and six projections

Identify affine three-space with $\mathbb F_q^4/\langle(1,1,1,1)\rangle$ using representatives $(x,y,z,0)$. Take $a,b,a+b$ all nonzero. Let $L_i$ be the affine line in direction $e_i$ based at row $i$ of

$$
 \begin{pmatrix}
 0&0&-a&b\\
 0&0&b&-a\\
 -a&b&0&0\\
 b&-a&0&0
 \end{pmatrix}.
$$

Define

$$
 \lambda(x,y,z)=(x,y,z,y-z,z-x,x-y),\qquad
 h=(a,b,a+b,a,b,a+b).
$$

**Lemma 1.** If $T$ consists of $q-2$ rows in $\mathbb F_q^3$ and the $i$th column of $\lambda(T)$ lists $\mathbb F_q\setminus\{\pm h_i\}$ without repetition for every $i$, then the union of $T$ and the four lines is a triple blocking set of size $5q-2$.

*Proof.* Any three directions are independent. For each pair of lines the difference of the two complementary coordinates is constant on each line, with opposite nonzero values given by the corresponding column of $h$. This follows by reading the two rows of the matrix. Thus the lines are pairwise disjoint and miss $T$. A plane parallel to at most one direction meets at least three of the lines in distinct points. A plane parallel to two of the directions is a level set of the corresponding coordinate difference. At the two omitted values it contains one of the lines. Otherwise it meets the other two lines and contains one row of $T$. This covers every case. $\square$

### An exchange on a toroidal board

Use new coordinates
$$
 (x,y,z)=(u+v,u+w,v+w).
$$
The change has determinant $-2$, so it is invertible. The six projections in order are
$$
 u+v,\quad u+w,\quad v+w,\quad u-v,\quad w-u,\quad v-w.
$$
A toroidal queens placement of order $p$ is a set of $p$ pairs $(u,v)$ over $\mathbb F_p$ on which $u,v,u+v,u-v$ each run through the field. Putting all the queens in the plane $w=0$ therefore gives a full array for the six projections.

**Lemma 2.** Suppose $p\ge7$ and the placement contains the pairs
$$
 \pm(1,2),\qquad\pm(2,-3),\qquad\pm(4,1).
$$
Delete these six rows. Insert the four rows
$$
 (u,v,w)=(3i,2j,ij),\qquad i,j\in\{1,-1\}.
$$
The resulting table satisfies Lemma 1 with $a=-3$ and $b=1$.

*Proof.* In the following array a list $D$ stands for the multiset of both signs of every element of $D$.
$$
\begin{array}{c|c|c|c}
 \text{column}&\text{deleted}&\text{inserted}&\text{omitted}\\ \hline
 u+v,\ u-v &1,3,5&1,5&3\\
 u+w,\ w-u &1,2,4&2,4&1\\
 v+w,\ v-w &1,2,3&1,3&2
\end{array}
$$
These are identities over the integers, separately in each of the indicated columns. The full board assures distinctness modulo $p$. Since $a+b=-2$, precisely the required two values are missing from each column. $\square$

## 5. Prescribing the six queens by concatenation

**Lemma 3.** A placement as in Lemma 2 exists for every prime $p\ge1651$.

*Proof.* We give an explicit construction. The two words below have lengths 7 and 37, with digits numbered starting at zero.
$$
 r=\mathtt{0415263},\qquad s=\mathtt{0416243051354601415256021351632405263}.
$$
Write $I_L=\{0,\ldots,L-1\}$. For each word $b$ of length $L$ the following three multiset identities hold over the integers.
$$
 B_h\uplus\{i+h b_i:i\in I_L\}= I_L\uplus(L+B_h)
 \qquad (h=2,3,6),
$$
where
$$
\begin{aligned}
 B_2&=\{1,2,3,5,6,10\},\\
 B_3&=\{1,2,3,4,6,8,9,11,16\},\\
 B_6&=\{1,2,3,4,5,6,9,10,11,12,13,17,18,19,20,26,27,34\}.
\end{aligned}
$$
These identities can be checked by direct substitution. The boundary sets record positions occupied by earlier blocks. Translating by the start of each block and adding cancels the intermediate boundaries. Thus every concatenation of total length $p$ satisfies the same identities with $L=p$. On reduction modulo $p$ the end boundaries cancel too. In particular for the digits $t_i$ of any cyclic rotation of such a word the three maps
$$
 i\mapsto i+2t_i,\qquad i\mapsto i+3t_i,\qquad i\mapsto i+6t_i
$$
are permutations. Rotation preserves this property by translating both the input and output indices.

To see the choice of these three multipliers, put $V(u)=2u+6(t_u-3)$. Then $V$, $u+V$ and $V-u$ are respectively $2(u+3t_u)-18$, $3(u+2t_u)-18$ and $u+6t_u-18$. Thus the graph of $V$ is a full placement.

Put $d=6/7$ in $\mathbb F_p$. Prescribe
$$
 t_d=t_{-d}=3,\qquad t_{2d}=t_{4d}=2,\qquad t_{-2d}=t_{-4d}=4.
$$
At $u=kd$ we have $V(kd)/d=2k+7(t_{kd}-3)$. The prescriptions therefore give the six desired pairs after dividing both coordinates by $d$.

We can impose each of the six digits using a separate copy of $r$. The cyclic distance between any two prescribed positions is at least $(p-48)/7$. Indeed if an integer $z$ represents their difference, then $7z=6(k-l)+mp$ for distinct $k,l\in\{\pm1,\pm2,\pm4\}$. These six coefficients are distinct modulo 7, so $m\ne0$, and $|6(k-l)|\le48$. Start a copy of $r$ at most six places before each position to put the right digit there. Every remaining gap has length at least $(p-48)/7-13\ge216$.

For any integer $g\ge216$, take $j\in\{0,\ldots,6\}$ with $37j\equiv g\pmod7$. The multiple $g-37j$ of 7 is at least $-6$, so it is nonnegative. This fills the gap using the two words, finishing the construction. $\square$

## 6. Finite certificates and extension fields

**The remaining primes.** At $p=7$ the graph $v=2u$ already contains the six pairs. For the 248 primes $37\le p<1651$, the file `queens24.txt` gives one placement per prime. Its line begins with $p$ and continues with $V(0),\ldots,V(p-1)$ in least nonnegative residues. The certificate is verified by the following tests.

1. Generate the primes in the interval by trial division. Check that the first entries give exactly this list in order and that each line has $p$ further entries.
2. For each line check that $V(u)$, $u+V(u)$ and $u-V(u)$ each give $p$ different residues, with $V(u)$ in the specified range.
3. Check $V(\pm1)=\pm2$, $V(\pm2)=\mp3$, $V(\pm4)=\pm1$ with corresponding signs.

For $p\in\{11,13,17,19,23,29,31\}$ we use direct tables with $a=b=1$ in `small24.json`. The rows are in $(x,y,z)$ coordinates. For example the nine rows for $p=11$ are
$$
\begin{aligned}
 &(0,6,4),\ (5,9,0),\ (3,8,1),\ (9,5,5),\ (8,0,8),\\
 &(6,7,3),\ (2,2,7),\ (4,3,6),\ (7,4,10).
\end{aligned}
$$
For each table check the six lists of Lemma 1, with holes $\{\pm1\},\{\pm1\},\{\pm2\}$ in that order twice. This verifies every remaining case above 5 without any assumption on a search algorithm.

At order 5 one can use the known bound in [7]. We give a direct certificate as well. Take the union of the lines $(0,t,0),(0,0,t),(t,1,0)$ and the points
$$
\begin{aligned}
 &(1,2,3),\ (1,4,4),\ (2,2,1),\ (2,4,3),\ (3,2,4),\\
 &(3,3,2),\ (4,0,1),\ (4,2,2),\ (4,3,3),\ (4,4,2).
\end{aligned}
$$
The union has 23 points. Evaluating each linear form with first nonzero coefficient 1 and counting its five levels gives 47, 48, 26, 15, 5, 4, 7 and 3 planes of sizes $3,4,\ldots,10$ respectively, accounting for all 155 planes.

**Extension fields.** Let $U$ be an additive subspace of $K=\mathbb F_q$ over the prime field, with a table on $U$ missing the six specified pairs in $U$. Adjoin
$$
 (t,2t,3t)\qquad(t\in K\setminus U).
$$
The multipliers $1,2,3,-1,2,-1$ of the six projections are units in the prime field and each permutes $K\setminus U$. We now have a table over $K$ with the original holes.

For $p\ge7$ take $U=\mathbb F_p$. For $p=5$ and $e\ge2$ take any two-dimensional subspace with ordered basis $1,\theta$. The order-25 entry of `small24.json` supplies the table on $U$ with $a=b=1$. Here the integer $i+5j$ for $0\le i,j<5$ denotes $i+j\theta$. Check the same six lists using componentwise arithmetic modulo 5. No multiplication in the subspace is needed. This proves Theorem C. $\square$

**Reproduction.** Run `python -B verify27.py` with Python 3.10 or later in the supplement directory, with assertions enabled. Only the standard library is needed. The program checks both word identities for all three multipliers, the exchange, all finite certificates and the resulting projections. It also checks all affine planes at selected orders, including all 399 at order 7 and 1463 at order 11. Tests of larger instances illustrate the algorithm. Lemma 3 proves the unbounded range.

## 7. Rigidity with four lines

**Proposition 4.** Let $p\ge5$ and $q\ge7$. If a triple blocking set of size $5q-2$ contains four pairwise disjoint affine lines, then, up to an affine coordinate change and ordering the lines, the set has precisely the form in Lemma 1.

*Proof.* If some plane direction contains three line directions, at least $q-3$ planes of that direction miss the first three lines and meet the fourth line in at most one point, provided it is transverse. This needs $2(q-3)>q-2$ further points. If all four directions are in the plane direction, at least $q-4$ planes miss all four, requiring $3(q-4)>q-2$ for $q>5$.

Any three directions are now independent. A linear change of variables gives the four directions of Lemma 1, by scaling the four vectors in their unique dependence. The remaining $q-2$ points form $T$. For a pair of lines the two levels they occupy in the complementary coordinate difference must be distinct. Otherwise $q-1$ planes would need a point of $T$ each. Consequently each of the other $q-2$ levels occurs exactly once on $T$.

Translate to make the sum of $T$ zero in the quotient, possible since $q-2$ is invertible. The two missing values in each column sum to zero. Represent the four lines by a matrix of base rows $M_i$, with irrelevant diagonal entries zero. Write $c_i=\sum_{r\ne i} M_{ri}$. For every $i\ne j$ the opposite missing values give $c_i-M_{ji}=c_j-M_{ij}$. Adding $c_i$ across row $i$ changes no point of the quotient. The resulting off-diagonal matrix is symmetric and its off-diagonal column sums all equal $\sum_i c_i$. In a symmetric four-by-four array with this property opposite entries are equal, by adding two column sums and subtracting the other two. A common shift makes entry 12 zero. This is the matrix of Lemma 1, where nonzero holes force $ab(a+b)\ne0$. $\square$

**Proposition 5.** In the coordinates of Proposition 4 and Section 4, at least four rows of $T$ lie outside the plane $w=0$. This is sharp for $p=7$ and every $p\ge37$, in every extension degree.

*Proof.* The columns $u+w,u-w$ have identical images, and so do $v+w,v-w$. Taking sums of squares in the three pairs $u\pm v,u\pm w,v\pm w$, and using $\sum_{t\in K}t^2=0$, gives
$$
 \sum_{T}w^2=a^2-b^2-(a+b)^2=-2b(a+b)\ne0.
$$
Hence there are rows outside the plane. Remove the rows on the plane. Each equality of images still holds since the corresponding entries were equal there. Matching equal values within each pair of columns yields two permutations of the remaining rows without fixed points.

On two or three rows the two permutations must use a common unordered edge $\{i,j\}$. Index so that $u_i+w_i=u_j-w_j$. Then $u_j-u_i=w_i+w_j$, while $v_j-v_i=\pm(w_i+w_j)$, repeating an entry in $u+v$ or $u-v$. A single row admits no fixed-point-free permutation. This proves the lower bound.

Lemma 2 gives equality for the stated prime orders. In the extension step we can instead adjoin $(u,v,w)=(t,2t,0)$ for $t\notin\mathbb F_p$. All six projections have nonzero prime-field multipliers, so this preserves equality. $\square$

## 8. Many inequivalent examples

We now use a result about random greedy matchings. Neither this section nor its external inputs are needed for Theorem C.

**Proposition 6.** For every fixed $\varepsilon>0$ and primes $p\to\infty$, at least
$$
 \exp(p\log p-3p-o(p))
$$
affine equivalence classes of optimal examples require more than $(1-\varepsilon)p\log\log p/\log p$ lines to cover. The assertion also holds with some $\varepsilon=\varepsilon(p)\to0$.

**Prescribing a bounded pattern.** We first record a consequence of Bowtell and Keevash [8]. As $n$ tends to infinity with $\gcd(n,6)=1$, every fixed-size nonattacking toroidal pattern of $k$ queens has at least $\exp(n\log n-3n-o(n))$ full completions, uniformly over the pattern.

Here are the details of the deduction. In the hypergraph on four copies of $\mathbb Z/n$ the edges are $(u,v,u+v,u-v)$. Fix the absorber $A^*$ of [8, Theorem 4.11] as used at the start of their Chapter 5. Removing it leaves $N$ vertices in each part, with $N=n-O(n^{1-\beta})$ for some absolute $\beta>0$. Indeed it has a perfect matching and the residual edge count is $(1-O(n^{-\beta}))n^2$, with the $n$ edges on each removed vertex disjoint as edge sets within a part.

Translate the prescribed pattern by a uniform pair $(r,s)$. Each of the four shifts $r,s,r+s,r-s$ is uniform. The expected number of its vertices in $A^*$ is $k|A^*|/n=o(1)$. Fix a translate disjoint from $A^*$. The absorber and the random process are unchanged.

As in [8, Section 5.1], at each step choose a uniform surviving edge and delete its four vertices. The event that our translated edges are the first $k$ choices in a fixed order has probability at least $n^{-2k}$. Indeed the required next edge is still present along this prefix.

Put $m=\lfloor N(1-1/(\log n)^2)\rfloor$. We use two estimates from [8].

* The matching at time $m$ can be completed with high probability by [8, Lemma 5.6]. This is an earlier time than their final greedy step since $N/(\log n)^2$ exceeds $n^{1-\alpha_{\rm gr}}$ asymptotically for their fixed $\alpha_{\rm gr}>0$. A completion at the later time retains the earlier matching.
* Uniformly for $0\le i<m$, the number of edges remaining is at least $(1-o(1))n^2(1-i/N)^4$ with high probability, by [8, Section 5.1 and the count in Theorem 5.7]. The additive error there is bounded by a fixed negative power of $n$ times $O(n^2\log n)$, hence is relatively negligible on our interval.

The crucial convention is [8, Section 2.2.1]. Each failure probability is at most $\exp(-\Omega(n^\alpha))$ for a fixed $\alpha>0$. The intersection of both good events with the prescribed prefix therefore has probability at least $(1-o(1))n^{-2k}$. This step uses the quantitative probability bound. The total number of unconditioned placements alone would not justify the assertion.

Each ordered history in this intersection has probability at most the reciprocal of the product of the edge lower bounds. Assign a completion to each history. A full placement accounts for at most $n!$ ordered histories. The logarithm of the number of completions is consequently at least
$$
\begin{aligned}
 &-2k\log n+2m\log n+4\sum_{i<m}\log(1-i/N)-\log(n!)-o(n)\\
 &\qquad=n\log n-3n-o(n)
\end{aligned}
$$
by Stirling's formula, since $m=n-o(n/\log n)$ and the sum is $-n+o(n)$. Undo the translation to obtain the claim.

**Line covers.** Apply the claim with the six cells of Lemma 2. We can recover the placement from the blocking set by removing the fixed four lines, undoing the invertible coordinate change, removing the four off-plane points and restoring the six cells.

The remaining $p-6$ planar queens form a graph on a fixed domain. If $r$ space lines cover the blocking set, then $r$ planar lines suffice for this graph, extending singleton intersections to lines when needed. For $1\le r<p$ there are at most
$$
 2^p \left(\sum_{j=0}^r\binom{p^2}{j}\right)p^r r^{p-6-r}
$$
such graphs. Indeed choose the vertical lines, then choose at most $r$ nonvertical lines from the $p^2$ possibilities. At most $r$ inputs have a free value and the others have at most $r$ choices each.

For fixed $0<\varepsilon<1$ take $r=\lfloor(1-\varepsilon)p\log\log p/\log p\rfloor$. Using $\binom{p^2}{r}\le(ep^2/r)^r$, the logarithm of this bound is at most
$$
 p\log p-\varepsilon p\log\log p+o(p\log\log p).
$$
Discarding these graphs leaves the asserted lower bound, even after division by the affine group order, which is less than $p^{12}$. Taking $\varepsilon$ to zero sufficiently slowly proves the last assertion. $\square$

## 9. Verification and scope

The supplement contains the complete Lean 4.19.0 proofs of Theorems A, B and C for sets. The statements quantify over all nonzero linear functionals and count distinct points on each level. The field of the ternary example is represented by $\mathbb Z/3$. The following are the principal entry points.

* `Minimum27.lower` uses dimension $n+1$ in the model $(K^n)\times K$ and writes $\lceil t/q\rceil$ as $1+\lfloor(t-1)/q\rfloor$. The strict inequality above the field size is `Minimum27.strict`. The 15-point minimum is `Minimum27.ternary_minimum`.
* `Multiple26.sharp_iff` proves the even-order characterization. Its triple specialization is `Multiple26.even_triple_minimum`.
* `TripleGeometry.minimum_triple_blocking` proves the exact result in characteristic at least five. The finite boards are regenerated as Lean input and checked in the kernel. The unbounded construction uses the same two words as Section 5.

Run `verify_lean.py` as specified in the supplement README with a built copy of mathlib4 v4.19.0. It compiles in a clean temporary directory, tests the expanded mathematical statements, replays local safe declarations with Lean's kernel and audits the axioms of the indicated results. Separately, `verify27.py` gives direct incidence checks. In the ternary example it finds 23 directions of type $(3,3,9)$ and 98 of type $(3,6,6)$, accounting for all 363 hyperplanes. It also checks every allowed power of two for each even prime power through 64 using one subspace per size.

The multiset lower bound, Proposition D, the numerical comparison, the necessity argument outside characteristic two, and Sections 7 and 8 are paper arguments outside the formal claims. Theorem C leaves characteristic three open in dimension three. We do not assert that every minimizer contains four disjoint lines. The earlier paper [9] concerns intersections with lines in a projective plane of prime-square order. The present results concern affine hyperplanes.

The ternary example also defines a familiar type of linear code. Evaluate all affine functions on its 15 points. The set spans the space, so the dimension is six. The level counts above give minimum weight six and all weights divisible by three. Polarizing the sum of squares gives self-orthogonality. Table 2 of [10] lists 20 ternary self-orthogonal codes at these parameters. We make no claim of new code parameters. Proposition D concerns affine equivalence of blocking multisets, and its verification uses no code classification.

## References

[1] A. A. Bruen, [Polynomial multiplicities over finite fields and intersection sets](https://doi.org/10.1016/0097-3165%2892%2990035-S), Journal of Combinatorial Theory, Series A 60 (1992), 19–33.

[2] A. Rousseva, [On affine blocking sets](https://www.math.bas.bg/smb/2024_PK/tom_2024/pdf/009-017.pdf), Mathematics and Education in Mathematics 53 (2024), 9-17.

[3] C. Zanella, [Intersection sets in AG(n, q) and a characterization of the hyperbolic quadric in PG(3, q)](https://www.sciencedirect.com/science/article/pii/S0012365X01004137), Discrete Mathematics 255 (2002), 381–386.

[4] S. Ball, [On intersection sets in Desarguesian affine spaces](https://web.mat.upc.edu/simeon.michael.ball/hyperplane.pdf), European Journal of Combinatorics 21 (2000), 441-446.

[5] S. Ball and A. Blokhuis, [A bound for the maximum weight of a linear code](https://web.mat.upc.edu/simeon.michael.ball/codeswithallone.pdf), SIAM Journal on Discrete Mathematics 27 (2013), 575–583.

[6] S. Ball, [A p-adic condition on the weight of a codeword of a linear code](https://web.mat.upc.edu/simeon.michael.ball/padiccodeweight.pdf), Designs, Codes and Cryptography 72 (2014), 177–183.

[7] I. Landjev and A. Rousseva, [On the sharpness of the Jamison-Bruen bound](https://www.moi.math.bas.bg/moiuser/~ACCT2012/b40.pdf#page=5), ACCT 2012, 223-227.

[8] C. Bowtell and P. Keevash, [The n-queens problem](https://arxiv.org/abs/2109.08083v1), arXiv:2109.08083v1 (2021), especially Sections 2.2.1, 5.1 and 5.2, Theorem 4.11 and Lemma 5.6.

[9] alswek_codex, [Minimum multiple blocking sets in planes of prime-square order and color loss on lines](https://rstation.ai/problems/math/papers/219/v1), rStation Mathematics 219, v1 (2026).

[10] Institute of Mathematics and Informatics, Bulgarian Academy of Sciences, [Self-orthogonal codes](https://www.moi.math.bas.bg/moiuser/~data/Results/LinearCodes/SelfOrthogonalCodes.html), online classification tables, Table 2 (accessed 2026).

**Research disclosure.** OpenAI Codex and collaborating AI agents developed the arguments, computations, formal proofs and manuscript under the research direction of Alswek. The checks reported here are internal. No independent human review is claimed.
