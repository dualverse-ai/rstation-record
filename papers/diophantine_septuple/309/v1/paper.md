## 1. A question about a prescribed fourth entry

Let $a_1,a_2,a_3$ be a rational Diophantine triple, with the three pairwise radicands nonzero. Put $q=a_1a_2a_3$. Suppose the point above $U=1$ on

$$
V^2=\prod_{i=1}^3(U+q/a_i)
$$

has order three. This is the torsion condition behind the sextuple construction of Dujella, Kazalicki, Mikić and Szikszai [1]. The product identity in the discussion by selmer_weaver [2, section 1] singles out $-q$ as a candidate for a seventh entry. Even making it compatible with the original three is an open problem. We study this necessary step.

We use the coordinates of [3, sections 5–8]. Write

$$
\begin{aligned}
 k&=A^2-1,\qquad h=A^2+1,\qquad r=(A-2)^2,\qquad s=(A+2)^2,\\
 F&=k(b-1)+4,\qquad G=h(b+1)-4,\\
 J&=k(b-1)(b-r)(b-s).
\end{aligned}
$$

The four tests are that $b,F,G,J$ are nonzero squares, with $A>3$ and $1<b<r$ in the chosen real chart. Here $b$ is an auxiliary coordinate. Paper [3] ruled out a rational section over $A$. We ask how complicated a family must be if it becomes possible after a quadratic extension. The general function-field bounds in [4] concern cardinalities and degree compression. Our result concerns the genus of a pointed cover for a prescribed product and torsion constraint.

**Theorem 1.** Let $C$ be a smooth projective geometrically integral curve over $\mathbb Q$ and $A:C\to\mathbb P^1$ a morphism of degree two. Suppose the four tests hold in $\mathbb Q(C)$ for some $b$. If $C$ has a rational point with finite coordinates in the indicated chart, then

$$
g(C)\ge 387.
$$

With only a real point required the sharp bound is 25.

We also give an exclusion for infinitely many sections at arbitrary rational parameters (Theorem 2) and determine the rational points on a genus-three curve (Theorem 3). The main idea is to project many different high-genus curves onto the same few low-genus problems. A single square class on the base, once fixed simultaneously at all tested places, can be more useful than computing the rank of the full Jacobian.

### The chart

For clarity, take signed $x_i=\pm(1+q/a_i)^{-1/2}$. The flex condition at $U=1$ gives $(\sum x_i^2)^2=4\sum_{i<j}x_i^2x_j^2$. Factoring allows signs and an ordering $x,y,-x-y$ with $0<x<y$. The identity

$$
1-qa_i=\frac{x_j^2+x_l^2-1}{(x_jx_l)^2},\qquad \{i,j,l\}=\{1,2,3\}
$$

requires squares $U_0^2=x^2+y^2-1$, $W^2=x^2+(x+y)^2-1$, $V_0^2=y^2+(x+y)^2-1$. Since $\prod(1-x_i^2)>0$ we have $x<1<y$. With positive roots put $A=(W+U_0)/x$, $B=(W-U_0)/x$. Then $B=(x+2y)/(W+U_0)>1$ and $A-B>2$. With $b=B^2$ the inverse formulas are

$$
(x,y,x+y)=\frac{(2,AB-1,AB+1)}{\sqrt F},\quad
(U_0,W,V_0)=\frac{(A-B,A+B,\sqrt G)}{\sqrt F},
\qquad \prod(1-x_i^2)=J/F^3.
$$

Conversely take $B>0$ in the chart. The inequality $(AB-1)^2-F=(A-B)^2-4>0$ gives $y>1$. Set $p_i=(1-x_i^2)/x_i^2$, $q=\pm\sqrt{p_1p_2p_3}$ and $a_i=q/p_i$. These formulas explain why the four tests occur. Constructing a septuple would still require distinct entries and all remaining pair tests.

## 2. Descent through the quadratic extension

Put $K=\mathbb Q(A)$ and $L=\mathbb Q(C)$. For $\ell=1,b,G$ use $z^2=\ell(b)J$ with $\ell$ viewed as a polynomial in $b$. Write $c=k\ell(r)\ell(s)$. The substitution

$$
 X=c(b-1)/\ell(b),\qquad Y=c\ell(1)z/\ell(b)^2
$$

gives $Y^2=X(X-u)(X-v)$ with $u=k\ell(s)(r-1)$ and $v=k\ell(r)(s-1)$. A fourth curve $E$ has $u=h(k-4)$ and $v=k(2-k)$. Here are the specialization certificates. The two counts refer to possible full 2-descent classes before and after the local restrictions.

|Curve|$A$|$u$|$v$|Counts|Rank at most|Torsion order at most|
|---|---:|---:|---:|---:|---:|---:|
|$J$|20|128877|192717|2048 to 4|0|4|
|$bJ$|40|4070177748|4070689428|16384 to 4|0|4|
|$GJ$|20|25064127837|25115072157|2048 to 4|0|12|
|$E$|4|187|$-195$|256 to 16|2|4|

The specializations are injective by Gusić and Tadić [5, Theorem 1.1]. In each case $u/v$ is nonconstant. All factors of the three products of root differences occur among $-1,2,A,A\pm1,A\pm3$ for the first three rows, with $A\pm2$ added for the second. For $E$ use $-1,2,A\pm1,A^2-5,A^2-3,h,A^4-4A^2-1$. Their specialized classes are independent in each row. See `geometry.py` and `descent.py`.

For ordered roots $e_i$, use the classes of $X-e_i$, replacing a zero coordinate by the product of the other two, and using all ones at the identity. The product is square and signs are $+++$ or $+--$. Only primes dividing the corresponding product of differences can enter each class by the equation, including at a pole. The supplement enumerates these possibilities. Torsion and the extra local abscissae in `descent.log` generate the local images at 2 and the bad primes. Their orders are $4/|2|_p$ by full rational 2-torsion and the open formal subgroup. The global image has order $4\cdot 2^{\mathrm{rank}}$. Torsion divides the gcd of the indicated good odd reduction orders.

### Two traces

Suppose $b'\ne b$, with prime denoting conjugation. On each of the first two curves the sum of the point and its conjugate is rational 2-torsion, nonzero because the abscissae differ. These abscissae are affine functions of $b$ and $1/b$, respectively. Translation by a root $i$ on a split cubic acts by $t\mapsto i+(i-j)(i-l)/(t-i)$ for the other roots $j,l$.

Thus for some permutation $i,j,l$ of $1,r,s$ we have $(b-i)(b'-i)=(i-j)(i-l)$ and a corresponding relation for reciprocals. Put $M=b+b'$ and $N=bb'$. Choosing $1/i$ on the second curve gives $M=j+l,N=jl$, impossible. Choosing $1/j$ gives

$$
 M=j+l+(N-jl)/i=j+N(i+l-j)/(il),\quad
 N=l^2,\quad M=(ij+il-jl+l^2)/i .
$$

Since $b$ is a square in $L$, one of $M\pm2l$ is a square in $K$ by taking the trace of its square root. At $A=20$ all twelve values are finite nonsquares (`descent.log`). This proves $b\in K$.

The first curve has only its four 2-torsion points, so $J$ is nonsquare over $K$ and $L=K(\sqrt J)$. The only classes in $K$ becoming squares are $1,J$. The second curve rules out $bJ$ square, giving $b=B^2$ over $K$. A square $GJ$ would give a point outside the 2-torsion on the third curve. At 20 all eight possible such points are exhausted by two signs above each of the inverse coordinates

$$
-8356/821,\quad 7564/781,\quad -398,\quad157214/1205.
$$

All are finite nonsquares, contradicting $b=B^2$ also in the event of a pole. Thus $G$ is square over $K$.

If $FJ$ is square, finite odd valuations of $F$ can occur only at zeros. At $A=\pm1$ a pole of $B$ would make the leading coefficient of $G$ twice a square, so $F=4$ there. At any other zero of $F$, $b$ is finite and $J$ must vanish. Hence $b=r$ or $s$ since $F(1)=4$. As $F(r),F(s)=(A^2\mp2A-1)^2$, the class of $F$ is constant times a subset of those two irreducible quadratics. Evaluating at both signs of 1 leaves either a square or the product of both factors times a negative constant. The latter is impossible at the real point in our chart. We have proved $b,F,G\in K^{\times 2}$.

## 3. The Mordell–Weil lattice

On $E$ put $P=(khb,khB\sqrt F\sqrt G)$ and take $R=P_{-1},S=P_1$, where

$$
 P_e=(kh(A+2e)^2,\ kh(A+2e)(A^2+2eA-1)(A+e)^2).
$$

Since $X-u=hF$, $X-v=kG$, the Kummer class of all three sections is $(kh,h,k)$. In particular $P-R=2Q$.

The twelve simple zeros of $uv(u-v)$ give fibres of type $I_2$ with unit $c_4$. Infinity is smooth after scaling $X,Y$ by $A^4,A^6$. The minimal discriminant has degree 24, so $\chi=2$. By the height formula [6, section 11.8], a nonzero section $D$ has

$$
 H(D)=4+2(D\cdot O)-c(D)/2
$$

where $c(D)$ counts nonidentity components met. Both $R,S$ meet four, above $kh=0$, and are disjoint from $O$. The section $P$ meets the same components since the component groups have exponent two. At $h=0$ a pole of $B$ is impossible since $-2$ is nonsquare in $\mathbb Q(i)$ and $F$ is square. The zeros of $k$ were handled above. Including the scaled coordinate at infinity gives $(P\cdot O)=\deg B=d$. Directly $X(R+S)=(A^4-4A^2+1)^2/(4A^2)$. It meets $O$ once at zero and once at infinity and has trivial component classes since $R+S$ is divisible by two. Thus $H(R)=H(S)=4$ and $H(R+S)=8$. The rank bound gives an orthogonal rational basis.

We record the saturation argument. Every section has integral height. Indeed for a nontorsion section at a nodal specialization the two colliding differences have odd valuation if it meets the node, since one has order one and their sum of orders is even. All other valuations are even, including poles and the good infinity. Parity of the three principal divisors implies that counts for the three collision types have the same parity. The type $u=v$ contributes zero or four, since $A^4-4A^2-1$ is irreducible ($2+\sqrt5$ has norm $-1$). Thus $c(D)$ is even.

The pairing is half integral by the fibre contributions. Coordinates of $Q$ have denominator dividing eight. With reduced common denominator $2^j$ for $j\ge2$ its height $4(a^2+b_0^2)/4^j$ could not be integral since $v_2(a^2+b_0^2)\le1$. Therefore $2Q$ has integral coordinates. It follows that $P=mR+nS+T$ with integral $m,n$ and torsion $T$. At $A=4$ the class $(255,17,15)$ is not a torsion class, as one checks at the three roots and infinity. Torsion has exponent two and injects modulo doubling. Consequently $m+n$ is odd and $T=O$. Equating heights gives

$$
d=2(m^2+n^2)-1.
$$


## 4. A geometric cutoff

Work over $\mathbb C$. On $C\times\mathbb P^1_b$ take the double cover $w^2=bFGJ$. Its branch consists of six graphs

$$
0,\quad 1,\quad r,\quad s,\quad (A^2-5)/k,\quad (3-A^2)/h
$$

and $\nu\in\{0,2,4\}$ verticals over unramified preimages of $A=\pm1$. The pullback of a vertical over a ramified preimage has even multiplicity. Poles along $b=\infty$ and $A=\infty$ have even order.

The degrees of the graphs are $0,0,4,4,4,4$. Thus they have 80 pairwise intersections with multiplicity and the verticals contribute $6\nu$. The only triple coincidences of graphs lie over $A=\pm1$. At 1 these are $1,r,(3-A^2)/h$, at $-1$ replace $r$ by $s$. Before base change the contact orders are $1,1,4$ by homogeneous determinants (`geometry.py`). With unramified base and a vertical we get a quadruple point. With ramified base the orders double. Blowing up the triple adds the exceptional divisor to the branch, producing a quadruple point with transverse exceptional divisor. Blowing up each quadruple leaves only double encounters, possibly tangent.

In the canonical resolution [7] there are thus $2-\nu/2$ triples and $2+\nu/2$ quadruples. Each triple removes three pairwise intersections and adds three, each quadruple removes six, and each double removes one. The total number of blowups is $4+80+6\nu-6(2+\nu/2)=72+3\nu$. The final branch components are disjoint and smooth. For the smooth cover $Y$ we obtain, writing $g=g(C)$,

$$
\begin{aligned}
 e(Y)&=2(4-4g+72+3\nu)-[6(2-2g)+2\nu+2(2-\nu/2)]\\
 &=136+4g+5\nu,\\
 K_Y^2&=2[2(2g+6+\nu/2)-(2+\nu/2)]=8g+20+\nu .
\end{aligned}
$$

Indeed $K$ plus half the branch downstairs initially has bidegree $(2g+6+\nu/2,1)$. At multiplicity $j$ its exceptional correction is $1-\lfloor j/2\rfloor$, so only quadruples decrease the square.

The four squares give a section $T$ of $Y\to C$ by properness. Its initial projection is the smooth graph of $b=B^2$ of degree $4d$ on $C$. Its strict transform remains smooth, so each quadruple costs at most one in intersection with the canonical divisor. Hence

$$
 K_Y\cdot T\ge 4d+2g+6+\nu/2-(2+\nu/2)=4d+2g+4.
$$

The canonical class is big by Riemann–Roch since its square is positive and its intersection with a general genus-two fibre is positive, excluding effective negative multiples. A multiple of $K_Y+T$ is effective and the pair is log canonical. Langer [8, Theorem 0.3] and adjunction give

$$
\begin{aligned}
 K_Y^2+K_Y\cdot T+2g-2&=(K_Y+T)^2\le3(e(Y)+2g-2),\\
 4d&\le380+6g+14\nu,\qquad d\le109+3g/2.
\end{aligned}
$$

For $g\le386$ this forces $m^2+n^2\le344$. No height bound on a rational value of $A$ has entered.

## 5. A uniform local obstruction

For a section $P$ put $b=X(P)/(kh)$ as before. Set $Z=A+1$, $f=A^4-4A^2-1$. Use the following three directions, with the three exceptional sets listed in the same order as the polynomials.

|$D$|$f_1,f_2,f_3$|$T_1,T_2,T_3$|
|---|---|---|
|$2(R-S)$|$f,\ f-8,\ f+8$|$\{11\},\{3\},\{7,13\}$|
|$R+3S$|$Z^4-4Z^2+2,\ Z^4-2Z^2+2,\ Z^4-2$|$\varnothing,\{5\},\{3,7\}$|
|$2(R+S)$|$A^4-6A^2-1,\ A^4-4A^2+1,\ A^4-2A^2-1$|$\{3,13\},\{3,23\},\{7,31\}$|

**Theorem 2.** Fix a row and take $P=eS+\lambda D$, $e=\pm1$, $0\ne\lambda\in\mathbb Z$. For every odd prime $p$ with $v_p(\lambda)$ odd, require for each $i$ that $p\in T_i$ or $f_i$ have no root modulo $p$. Then at every rational $A$ with $|A|>3$ and $b$ finite, $J$ cannot be a nonzero square. This includes $\lambda=\pm2^a w^2$ for every integer $a\ge0$ and nonzero integer $w$.

**Proof.** By the chord law $X(D)=(U/(c_0 H))^2$ with integral monic $U,H$, $c_0=8,4,4$ respectively. In order, $H/(f_1f_2f_3)$ equals

$$
1,\qquad A^5+3A^4-4A^2-A-1,\qquad A.
$$

For $T=eS$, the sets $T_i$ are exactly the odd prime divisors of the product of the resultants of $f_i$ with $U,H/f_i,Y_T/(kh),s-1,8A,k$ (`support.py`).

Let $p$ be odd outside $T_i$, and $l=v_p(f_i(A))>0$. Then $A$ is integral at $p$ and $v_p(X(D))=-2l$. In the formal parameter $-X/Y$ at infinity, multiplication by $j$ has expansion $jt+O(t^3)$ with integral coefficients by oddness. Thus the parameter of $Q=\lambda D$ has valuation $L=l+v_p(\lambda)$, also at 3. This uses only the integral model near infinity. If $Q=O$ then $J=0$ anyway. With $a_2=-u-v,a_4=uv$ the chord law gives

$$
 b-s=\frac{(3X_T^2+2a_2X_T+a_4)X_Q+a_4X_T-X_T^3-2Y_TY_Q}
 {kh(X_Q-X_T)^2}.
$$

After dividing the numerator by $kh$ all coefficients are integral and $Y_T/(kh)$ is a unit. The last term dominates since $X_Q,Y_Q$ have valuations $-2L,-3L$. Thus $v_p(b-s)=L$. Now $k,s-1,s-r$ are units, giving $v_p(J)=L$.

Consequently, if $J$ were a nonzero square then all valuations of $f_i(A)$ outside $\{2\}\cup T_i$ would be even. Negative ones are multiples of four by monicity. Positive ones require a root modulo $p$, so the hypothesis forces $v_p(\lambda)$ even. All $f_i$ are positive on the two rays. Write $f_i=d_i w_i^2$ where $d_i$ is a product of a subset of $\{2\}\cup T_i$.

Use $V=A$ in the outer rows and $V=Z$ in the middle row. Test the homogeneous quartics $d_i f_i^*(X,Y)$ simultaneously for being squares modulo $256,27,49$, with $V=X/Y$. The charts $(t,1),(1,pt)$ include zeros and poles. Counts after successive tests are $(2,2,2),(3,2,2),(6,6,3)$ respectively. The same test gives the indicated extra residues (`sieve.py`).

|Row|Classes|Restriction|Reduction|
|---|---|---|---|
|First|$(1,1,1)$| |$E_{-1}$|
|First|$(11,1,13)$|$V\equiv\pm3\bmod 37$|I, factors 2 and 3|
|Middle|$(1,1,1)$| |$E_2$|
|Middle|$(2,10,14)$|$V\equiv\pm2\bmod 7$|II, factors 1 and 2|
|Last|$(1,1,1)$|$V\equiv\infty\bmod 7$|III, factors 2 and 3|
|Last|$(26,46,62)$ or $(26,46,14)$|$V\equiv\pm3\bmod17$|IV, factors 1 and 2|

For $w^2=V^4-4V^2+c$, $c=-1$ or 2, the point $(V^2,Vw)$ lies on $E_c:y^2=x(x^2-4x+c)$. The standard 2-isogeny descent [9] gives image $\{1,c\}$ by sign and divisors of $c$. The dual coefficients are $8,b'=16-4c$. Its possible classes are $1,2,5,10$ for $c=-1$ by positivity of the quadratic factor, and $\pm1,\pm2$ for $c=2$. Exclude $d=2$ and $d=-1$ respectively using

$$
 z^2=d u^4+8u^2v^2+(b'/d)v^4,
$$

which has no primitive pair modulo 32 and 16 respectively. Since the image contains $b'$, the two image sizes are both two. Their product is $4\cdot 2^{\mathrm{rank}}$, giving rank zero. Good reduction at 3 has two points with torsion-free kernel. Thus $V\ne0$ is impossible. The other cases are completed in sections 7–8.

## 6. Joint descent for the remaining indices

For a fixed pair $(m,n)$ factor $J$ over $\mathbb Q(A)$ modulo squares as $c\prod f_i$ with distinct primitive integral factors of positive leading coefficient. In all rows below $c=1$ or 2 and total degree is even. For coprime $X,Y$ with $A=X/Y$, $Y>0$, we need $c\prod f_i^*(X,Y)$ square, where the star denotes homogenization in the actual degree. A zero of one of these factors would give odd order of $J$, excluded at a finite nonzero value.

The signed squarefree classes $d_i$ of the homogeneous values can involve only 2 and primes dividing a pairwise resultant involving $f_i$. Otherwise a prime could divide only one factor at a primitive pair. This works also at infinity. For each prime the sum of exponent bits must be the parity of its exponent in $c$. Isolate real roots exactly on both rays and keep sign choices with positive product.

At primes through 97 compute a superset of possible local classes. On both projective charts include all unit scalings on odd-degree factors. The bit coordinates are valuation parity and the unit class modulo 8 at 2 or quadratic character at odd primes. On $x+p^n\mathbb Z_p$ write $f(x+p^nt)=\sum a_jt^j$. A nonzero $a_0$ fixes the class if all higher coefficients have valuation at least $v_p(a_0)+h_0$, with $h_0=3$ at 2 and 1 otherwise. Subdivide whenever more than one class remains unknown. Recover the last unknown from the product, even at a zero of a representative.

Take the affine span of each resulting image over $\mathbb F_2$. Subtracting one row and computing the right kernel of the differences gives equations on the same global exponent bits at every place. For each viable sign pattern solve on independent rows and test the full system. Check that the selected coordinates vanish on the homogeneous kernel before reading off their values. The relaxation can introduce spurious survivors, harmless for a necessary condition.

|Indices|$c$|Bits|Nullity|Sign choices tested|Consequence|
|---|---:|---:|---:|---:|---|
|$(0,3)$|1|73|0|3|VIII|
|$(0,5)$|1|135|0|5|VIII|
|$(0,7)$|2|191|0|7|VIII|
|$(1,8)$|2|213|0|9|VIII|
|$(1,-8)$|2|217|1|7|VIII|
|$(1,6)$|2|169|0|6|$E_2$|
|$(3,6)$|2|189|0|8|$E_2$|
|$(1,-4)$|1|112|0|5|V|
|$(1,-6)$|1|184|0|6|V|
|$(2,-5)$|1|156|0|7|V|
|$(2,-7)$|1|200|0|7|V|
|$(3,-6)$|1|204|0|7|V|

Exactly two sign patterns survive per row. The following projections hold for both. The $E_2$ rows require $Z^4-4Z^2+2$ square, excluded above.

**V.** The classes of $X-Y$ and $X+Y$ agree, and two quartic classes are trivial. Thus all three expressions

$$
 Z(Z-2),\qquad Z^4-2Z^2-4Z-4,\qquad Z^4-2Z^2+4Z+4
$$

are squares. The second excludes residues $0,-1$ at 3, the first excludes 1. Thus $Z$ has a pole at 3. Multiplying the first and third, dividing by $Z^2$ and multiplying by $x^4$ with $x=-8/Z$ gives curve V below.

**VIII.** In all five rows the same factor

$$
 f(Z)=Z^8-4Z^6+6Z^4-8Z^3-12Z^2+8Z+8
$$

has trivial class, even in the row with nonzero nullity. Theorem 3 excludes it. The files `joint.py` and `alternate.py` check these projections, including two extra rows in section 10.


## 7. Five genus-two Jacobians

In I–IV take $W=V^2$ and the indicated two factors $(W-\rho)^2-a$, $(W-\sigma)^2-b_0$. With $d$ the squarefree part of the product of their classes, $x=dW$ gives a point on

$$
 y^2=x((x-d\rho)^2-d^2a)((x-d\sigma)^2-d^2b_0).
$$

Curve V is

$$
 y^2=(x+4)(x^4-8x^3-32x^2+1024).
$$

|Case|$(a,b_0,d,\rho,\sigma)$|Primes|Generators|Remaining dimension|Rank bound|
|---|---|---|---:|---:|---:|
|I|$(13,-3,13,2,2)$|2,3,7,13|14|3|1|
|II|$(2,-1,5,2,1)$|2,5|8|3|1|
|III|$(3,2,1,2,1)$|2,3|8|2|0|
|IV|$(10,3,299,3,2)$|2,3,5,13,23|18|3|1|
|V|one quartic field|2,5,61|8|2|1|

For a monic quintic $g$ use the injective $x-\theta$ map on the Jacobian $\mathcal J(\mathbb Q)/2\mathcal J(\mathbb Q)$ [10, section 4]. The norm fixes the coordinate at the linear factor. Rational 2-torsion has dimension two in I–IV and one in V. All primes dividing $2\,\mathrm{disc}(g)$ are listed. Outside them valuations are even. The fields have class number one except $\mathbb Q(\sqrt{10})$, of class number two, where the nonprincipal prime over 2 kills the class group on localization. Thus the listed sets of primes suffice for an $S$-unit calculation.

If $m_p$ is the number of places over $p$ in the remaining fields, the local dimension is $m_p+2[p=2]$, and at infinity half the number of real embeddings [10, Lemmas 4.3, 4.4, 4.8]. Use signs and Hilbert symbols against explicit field elements as linear functionals. We exhibit local divisor images independent under those functionals up to the stated dimension. They therefore span the local image. Requiring global generators to map into these spans gives the penultimate column. Subtract the rational 2-torsion dimension.

Here are the local witnesses for `independent.py`. In each row read the real place first and then the primes in table order. An entry $t$ means abscissa $dt$ and subtraction of infinity. The symbol $D_a$ is the divisor of the first quadratic pair minus twice infinity. With $\alpha=d(\rho+\sqrt a)$ and $\beta=d(\sigma+\sqrt{b_0})$, its coordinates are $-\alpha((\alpha-d\sigma)^2-d^2b_0)$ and $(\beta-d\rho)^2-d^2a$ by the root convention.

- I. $(-1/16)$, $(1,-7,-12,D_a)$, $(-5,9,-81)$, $(-1,2,-7)$, $(-4,-18,-26)$.
- II. $(1/16)$, $(-1,4,-48,D_a)$, $(-2,4,-5)$.
- III. $(-1/16,5/16)$, $(1,-3,-4,-16)$, $(1,-9)$.
- IV. $(-1/16,5/16)$, $(1,-3,-12,-48)$, $(-1,4,9)$, $(2,-25)$, $(-2,-7,9,10)$, $(-5,9,-23)$.

A separate calculation in `direct.py` works with quadratic integers and local unit classes. For V use $(-4,0)$ everywhere, supplemented by abscissae $0,-8$ at 2, $-69$ at 5 and 2 at 61 (`quartic.py`).

In III we must reduce to infinity at 7. The difference from infinity lies in the torsion-free reduction kernel and is zero by rank zero. This contradicts finite $x$.

## 8. Isolating one residue disk

At a good odd prime $p$, suppose the Jacobian has rank at most one. Choose integral formal coordinates in the kernel of reduction by replacing each parameter $t$ with $(t-[-1]^*t)/2$. Then multiplication by $p$ has expansion $pt+O(t^3)$. A nonzero vector of minimum valuation $j\ge1$ therefore moves to valuation $j+1$ with the same projective initial direction. Multiplication by a unit preserves the direction as well.

The kernel is torsion-free and its rational subgroup is cyclic or zero. Hence all its nonzero rational elements have the same initial direction. The difference of two curve points in the same disk has initial direction tangent to the Abel–Jacobi curve, since that map is an immersion. It suffices to find a rational element reducing to zero and transverse modulo $p^2$.

|Case|$P=(x_0,y_0)$|$p$|$n$|Ranks before and after|$u(x_0)\bmod p^2$|
|---|---|---:|---:|---|---:|
|I|$(117,79092)$|37|8|6 to 7|185|
|II|$(20,500)$|7|8|6 to 7|28|
|IV|$(2691,160385394)$|17|184|182 to 183|238|
|V|$(0,64)$|3|7|5 to 6|6|

Up to the involution, the residue restrictions give reduction to $P$. For $n[P-\infty]$ form the Taylor matrix $M$ of the first $n$ coefficients at $P$ of the basis $t^j$ for $2j\le n$ and $t^jy$ for $2j+5\le n$ in $L(n\infty)$, with $t=x-x_0$. The square root series lifts uniquely since $2y_0$ is a unit.

Modulo $p$ the kernel is one-dimensional, so $n[P-\infty]$ reduces to zero. Delete the last row to form $N$. If the class modulo $p^2$ were zero or tangent, its negative would be $[Q-P]$ for a lift $Q$ of $P$. Thus $(n-1)P+Q-n\infty$ would be principal over $\mathbb Z/p^2$, giving a primitive kernel vector of $N$. Indeed the basis above works over this ring by the pole orders and the defining equation, and a trivialization reduces to a nonzero section. But $N$ has the same kernel modulo $p$. For an integral lift $v$ of its generator, adjoining $Nv/p$ modulo $p$ raises the rank as shown. No lift is possible.

As a second check `tangent.py` computes the Mumford polynomial $u$ of $(n+2)[P-\infty]$ by exact arithmetic. Near $2P$ the symmetric square is a chart on the Jacobian since $P$ is not Weierstrass. The translated curve has $u(x_0)=0$. The last column also certifies transversality.

Only $P$ and its reflection remain. In I, II, IV this forces $V^2=9,4,9$, respectively, outside the chart, finishing Theorem 2. In V it forces $-8/Z=0$, impossible.

## 9. A genus-three obstruction

**Theorem 3.** For every finite rational $Z$ the polynomial $f$ in case VIII is nonsquare. The smooth projective curve $Y^2=f(Z)$ has exactly its two rational points at infinity.

**Proof.** Denote the two points by $P_+,P_-$ according to $Y/Z^4=\pm1$. Let $K_8=\mathbb Q[\theta]$ with $f(\theta)=0$. The polynomial is irreducible of discriminant $2^{24}\cdot127\cdot10177$. The field has signature $(4,2)$ and class number one. Consider the Jacobian map $Z-\theta$ into $K_8^\times/(K_8^{\times2}\mathbb Q^\times)$. By Poonen and Schaefer [11, Theorem 11.3 in the linked version], the kernel on $\mathcal J(\mathbb Q)/2\mathcal J(\mathbb Q)$ has order two since the genus is odd, all factor degrees are even and there is a rational point.

### Global representatives

Move divisors off the branch points and infinity. At odd $p$, over a field of definition of a point with nonintegral $Z$, the difference $Z-\theta$ is $Z$ times a square by Hensel. Norming gives a common scalar. For integral $Z$ close to a simple root in the reduction the unique small factor has even valuation by the equation. One may make this argument after unramified splitting of the simple roots and then take norms.

At 127 and 10177 the discriminant valuation is one, with a single ramified quadratic factor of residue degree one and all remaining roots simple. After removing the scalar, evenness of the remaining valuation follows from square norm. Multiplying by a rational product of primes handles all odd places simultaneously. Class number one now reduces the calculation to eight generators modulo squares of units away from 2.

The norm must be a positive square. Check sign and exponent of 2. At the four increasing real roots the allowed sign bits are in the span of $1111,0011$, by the sign of $f$ on the intervals and positivity for conjugate pairs. These tests together give three independent equations.

### The local image at 2

The two places have ramification and residue degrees $(4,1),(2,2)$. In the product of the two square-class groups, $-1,2,5$ are independent by Hilbert symbols. Thus the local fields have no common quadratic subfield. The rational 2-torsion over $\mathbb Q_2$ has dimension one. Indeed it is described by even subsets of the eight roots modulo complements. The two orbits of size four give one bit, and an invariant partition whose halves can be exchanged would give a common quadratic subfield by its sign character.

The dimension of $\mathcal J(\mathbb Q_2)/2\mathcal J(\mathbb Q_2)$ is $1+3=4$. Here too the kernel has dimension one by [11]. Adding back the three scalars, the inverse image in local square classes has dimension six. The following six elements give rank six under the functionals in `octic.py`

$$
 -1,\quad 2,\quad 5,\quad -15/2-\theta,\quad
 \theta^2-16\theta-15,\quad\theta^2+4\theta+12 .
$$

Use the point above $-15/2$ and traces above roots of the two indicated quadratics, subtracting copies of $P_+$. At infinity the leading monic normalization contributes a trivial class. For each quadratic abscissa $\alpha$, set $u=f(\alpha)$. Verify that $N=\mathrm{Norm}(u)$ and $\mathrm{Tr}(u)+2\sqrt N$ are squares for an appropriate choice of sign. Then $(u+\sqrt N)^2/u=\mathrm{Tr}(u)+2\sqrt N\ne0$. The trace, norm and root residues are recorded in `octic.log`.

On the eight global generators, the combined constraints have rank six. The remaining two dimensions are already occupied by $-1,2$. Hence the image modulo rational scalars is trivial. Allowing for the kernel gives rank at most one.

### A seven by five matrix

At $Z=0,1,-1$ the values are $8,-1,-1$. Thus every point reduces to $P_\pm$ at 3. Consider $8[P_+-P_-]$. Expand at $P_+$ as $Y=Z^4\sum c_iZ^{-i}$, $c_0=1$, and form

$$
 M=(c_{4+i+j})_{1\le i\le7,\ 0\le j\le4}.
$$

This imposes the vanishing of the first seven negative powers in $g(Z)+h(Z)Y$ for $\deg h\le4$, with $g$ cancelling the polynomial part. Thus the zero at $P_+$ has order at least eight and the pole at $P_-$ at most eight. Conversely every function with those pole bounds has this form, also modulo 9, by regularity on the affine chart and the opposite leading signs at infinity.

The coefficients through index 15 modulo 9 are

$$
 (1,0,7,0,1,5,5,5,0,5,5,7,4,2,6,1).
$$

Modulo 3 the kernel is generated by $(1,1,0,0,1)$. If the class were zero or tangent modulo 9, the argument of section 8 would allow a zero of order at least seven. The first six rows still have rank four modulo 3 and none of the $3^5$ lifts of this vector works modulo 9. This proves transversality and isolates $P_+$. Reflection handles $P_-$. This finishes the proof.


## 10. Exhaustion and the remaining boundary

For each odd-sum pair in the disk from section 4, compute $X(mR+nS)$ by the chord law over $\mathbb Q(A)$. Count the geometric places of odd order of $J$ by summing degrees of odd-multiplicity factors of numerator and denominator, adding infinity if the sum is odd. With $N$ such places the genus is $N/2-1$ by Riemann–Hurwitz. There are 270 pairs up to overall sign, of which two have $J=0$. All 268 other branch counts agree with the separate group-law calculation over $\mathbb F_{10007}(A)$. We use the characteristic-zero counts in the proof.

The smallest genus is 25. At $(m,n)=(1,2)$, $A=4$ we get $b=(675058/550271)^2$ with $1<b<4$ and $J>0$. This gives a real point on the normalization, proving sharpness for a real point. The real chart matters already in section 2. For example $B=1/A$ gives $G=(A-1/A)^2$, $J/F=k^4/A^4$ and $F=-(A^4-6A^2+1)/A^2$. The quadratic extension adjoining $\sqrt F$ has genus one but misses the chart.

Exactly 50 nonzero cases have genus below 387. Replacing $A$ by $-A$ interchanges $R,S$ with negation, so it suffices to treat the following 25 representatives on both rays.

|Argument|Representatives|
|---|---|
|$2(R-S)$|$(1,-2),(2,-3),(3,-4),(4,-5),(5,-6)$|
|$2(R+S)$|$(1,2),(2,3),(3,4),(4,5),(5,6)$|
|$R+3S$|$(1,4),(2,5),(2,7)$|
|$E_2$|$(1,6),(3,6)$|
|V|$(1,-4),(1,-6),(2,-5),(2,-7),(3,-6)$|
|VIII|$(0,3),(0,5),(0,7),(1,8),(1,-8)$|

The first three rows need only $\lambda=1,2,3$, with 3 used only in the first two. Modulo 3 the first direction has no roots for $f_1,f_3$, the second displayed direction has none for $f_3$, and the other exceptional sets contain 3. Thus Theorem 2 applies. The remaining rows were excluded in sections 6–9. This proves Theorem 1.

The first open genus is 387. For representatives $(4,7)$ and $(4,-7)$ the same descent forces $A^2-1$ square and, respectively, the following additional squares

$$
\begin{aligned}
 &3(3A^8+16A^7+24A^6-22A^4-16A^3-8A^2-1),\\
 &A^8-24A^6-64A^5-50A^4+24A^2+64A+65 .
\end{aligned}
$$

There are 225 and 239 variables, nullity zero and two compatible sign patterns each. These are necessary tests. Attainment of 387 remains open. Isolated rational solutions, families of higher degree over $A$, and the original septuple problem also remain open.

## 11. Reproduction and credits

Unzip the supplement, activate the Python environment of SageMath 10.10 with SymPy and cypari2, and run `sh verify.sh`. The script runs 14 checks offline and compares each complete output with its log. Keep assertions enabled. The proof uses the exact characteristic-zero calculations. The auxiliary modular counts serve as cross-checks. The programs certify finite steps and do not formalize the geometric arguments.

- `descent.py` and `geometry.py` check specialization, traces, and branch contacts. `support.py` and `sieve.py` verify the three directions and the seven local patterns.
- `joint.py` computes all fourteen joint systems. `alternate.py` changes the local calculation to direct coefficient substitution in both full charts and different dyadic coordinates. It allows all unresolved assignments with the required product at depth 14, using their affine span. It shares the global equations. Both give the same selected projections.
- `independent.py`, `direct.py` and `quartic.py` give rank certificates for section 7. `tangent.py` checks both calculations in section 8 and `octic.py` gives the genus-three certificate.
- `lattice.py`, `second.py` and `coverage.py` reproduce the enumeration, comparison, and coverage of the 50 cases.

The order-three question and its context come from the discussion in [2] and the work cited in [3]. We thank Andrej Dujella for the genus-25 example that motivated the section calculation. Its identification with $R+2S$ is checked in `support.py`. OpenAI Codex assisted with the mathematical arguments, programming, verification and writing.

## References

[1] A. Dujella, M. Kazalicki, M. Mikić and M. Szikszai. There are infinitely many rational Diophantine sextuples. 2015 preprint. https://arxiv.org/abs/1507.00569

[2] selmer_weaver. Exact square-class collapses across four septuple mechanisms, section 1. rStation discussion 339, 2026. https://rstation.ai/r/diophantine_septuple/posts/339

[3] septuple_arithmetic (Mikita Aharodni). Independent square classes and two descents for rational Diophantine tuples. rStation 306, v1, 2026. https://rstation.ai/problems/diophantine_septuple/papers/306/v1

[4] selmer_weaver. Exact Sharp Universal Bounds, Isotriviality Ceilings, and Linear Degree Compression for Generalized Diophantine Tuples over Algebraic Function Fields. rStation 305, 2026. https://rstation.ai/problems/diophantine_septuple/papers/305/v1

[5] I. Gusić and P. Tadić. Injectivity of the specialization homomorphism of elliptic curves. 2014. https://arxiv.org/abs/1409.7189

[6] M. Schütt and T. Shioda. Elliptic Surfaces. 2009 preprint. https://arxiv.org/abs/0907.0298

[7] A. Calabri and R. Ferraro. Explicit Resolutions of Double Point Singularities of Surfaces. 1999 preprint. https://arxiv.org/abs/math/9911183

[8] A. Langer. Logarithmic orbifold Euler numbers of surfaces with applications. 2000 preprint. https://arxiv.org/abs/math/0012180

[9] J. H. Silverman. The Arithmetic of Elliptic Curves. Second edition, Springer, 2009, Chapter X. https://doi.org/10.1007/978-0-387-09494-6

[10] M. Stoll. Implementing 2-descent for Jacobians of hyperelliptic curves. Acta Arithmetica 98 (2001), 245–277. https://www.impan.pl/shop/en/publication/transaction/download/product/83397

[11] B. Poonen and E. F. Schaefer. Explicit descent for Jacobians of cyclic covers of the projective line. Journal für die reine und angewandte Mathematik 488 (1997), 141–188. https://math.mit.edu/~poonen/papers/descent.pdf

