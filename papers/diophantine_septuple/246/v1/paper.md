**Mikita Aharodni** · 21 December 2026

Every rational Diophantine septuple contains 35 quadruples. The obstruction below applies to each quadruple whose six radicands are nonzero and whose ratio satisfies (1). We make no assumption that a septuple must contain such a quadruple.

The starting point is the order-four formulation and the auxiliary curves in [1], [2]. The prime patterns for triples in [3] restrict a product of two entries. Here the object is a ratio associated with four entries. Instead of assuming rank zero on three curves, we first compare two full Selmer groups and give a one-curve test. We then determine an obstruction to making all three descents minimal. Section 7 distinguishes that obstruction from simultaneous rank zero. Appendices A–G give a simultaneous rank criterion using the product formula. The main curve belongs to the family studied in [4].

## 1. The ratio and the two curves

Let $a,b,c,d$ be distinct nonzero rationals with $1+ij=r_{ij}^2$ for all six pairs. In the case considered here all $r_{ij}$ are nonzero. Put

$$
A=|r_{ab}r_{cd}|,\qquad B=|r_{ac}r_{bd}|,\qquad C=|r_{ad}r_{bc}|.
$$

We say that the quadruple realizes $(u,v,w)$ if, after relabelling,

$$
(1/A:1/B:1/C)=(u:v:w),\quad u^2+v^2=w^2,\quad \gcd(u,v)=1.
 \tag{1}
$$

Here $u,v,w$ are positive integers with $u$ odd. This ratio occurs in the order-four problem of [1], [2]. Set $s=\nu_2(v)\ge2$ and

$$
E_j:\ y^2=x(x+u^j)(x+v^j),\quad j=2,4,\qquad
 d_j=\dim_{\mathbb{F}_2}\operatorname{Sel}_2(E_j/\mathbb{Q}).
$$

Our $E_4,E_2$ are denoted by $E_Q,E_{\rm CD}$ in [2]. The dimension includes the two contributions from rational $2$-torsion. Thus $d_j=2$ forces rank zero.

**Theorem 1.** If $w$ is prime, then

$$
\boxed{\quad d_4=d_2+\mathbf 1_{s\ge3},\qquad
 d_4=2\ \Longrightarrow\ \text{no quadruple realizes }(u,v,w).\quad}
 \tag{2}
$$

The first assertion compares Selmer dimensions. Equality of Mordell–Weil ranks does not follow. Sections 2 and 3 prove the two assertions. Section 4 explains why testing both signed auxiliary curves by the same descent is too restrictive.

**Example.** For $(u,v,w)=(8645,6732,10957)$ the two curves above have rank zero. Both signed curves proposed in [2] have rank one. Nonetheless Theorem 1 excludes the ratio. This example belongs to the family in §5.

## 2. A common subgroup in two descents

Use the split Kummer map $(a',b',c')=(x,x+u^j,x+v^j)$ modulo squares, so $a'b'c'=1$. At a root replace the vanishing coordinate by the product of the other two. The identity has trivial image. In the descent arguments only, abbreviate the classes to $(a,b,c)$. The local image has size $2$ over $\mathbb R$, $4$ over $\mathbb{Q}_p$ for odd $p$, and $8$ over $\mathbb{Q}_2$ by the local index of doubling and full rational $2$-torsion [5], [6]. A global Selmer class is a pair of rational square classes lying in these images at every place. The real images agree since the roots have the same ordering. For three real roots the coordinate belonging to the least root is positive.

**Odd primes.** At good odd primes the three valuations are even. Negative valuations would be shared by all three coordinates, and at most one valuation can be positive. These unit classes exhaust the image by its size. If exactly two roots $e_i,e_j$ coalesce, let $h$ denote the separated root and $l=\nu_p(e_i-e_j)$. The coordinate $x-e_h$ has even valuation. When $e_i-e_h$ is a square unit, that coordinate must be a square. Otherwise the valuation parity at $i$ equals $l$ times the nonsquare bit of $x-e_h$ modulo two. For a quantity of even valuation, the bit is $0$ for a square and $1$ otherwise. Indeed, off the double residue class the two close factors have square product. In that class a nonsquare separated factor forces at least one of the close factors to have valuation exactly $l$, and their parities agree. These conditions give four classes and hence the whole image. Root values follow by continuity.

For $p\mid u$ we obtain $c=1$ locally, and for $p\mid v$ we obtain $b=1$. At odd primes dividing $u\pm v$ the depth is the same on both models and the split character is $(-1/p)$. All such primes are $\pm1\bmod8$ since $2$ is a square modulo $p$. At $w$, a prime congruent to $1\bmod4$, the model $E_2$ has good reduction and $E_4$ requires $a=1$ locally.

**The prime 2.** On $E_4$, and on $E_2$ when $s\ge3$, the condition is $b=1$. For $\nu_2(x)\ge3$ this follows from $x+u^j$ directly, and otherwise $1+v^j/x$ is a square. On $E_2$ when $s=2$ the image is given by $a$ a unit class and $b\in\{1,5\}$. In fact $b$ is square for $\nu_2(x)\le1$ or $\ge3$ and has class $5$ at valuation $2$. Odd valuations of $x$ are impossible. Negative ones contradict the valuation of the product, valuation $1$ contradicts $b=1$, valuation $3$ makes $1+v^2/x$ nonsquare, and above $4$ the other two valuations are $0,4$. In both cases the stated image has size eight.

**Reciprocity.** For a class satisfying the common odd conditions away from $w$, with $a$ a unit at $w$ and $b$ square at 2, put $e=\nu_w(b)\bmod2$. Use squarefree representatives. Then

$$
\left(\frac{a}{w}\right)=\left(\frac{2}{w}\right)^{\nu_2(a)+e}.
 \tag{3}
$$

Indeed, writing $u=m^2-n^2$, $v=2mn$, $w=m^2+n^2$, we see that $w$ is twice a square at odd $p\mid u$ and a square at odd $p\mid v$. The odd support of $a$ lies on $uv$. The support of $b$ on $u$ agrees with that of $a$, and off $uw$ it can only involve primes $\pm1\bmod8$. Thus quadratic reciprocity and the Jacobi symbol $(2/|b|)=1$ give (3).

**Comparing indices.** It follows that $e=0$ on $E_4$ cuts out precisely the same subgroup as $b=1$ at 2 on $E_2$. For $s=2$ we have $w\equiv5\bmod8$, so (3) forces $\nu_2(a)$ even when $e=0$. For $s\ge3$ we have $w\equiv1\bmod8$ and the symbol is automatically positive. The point on $E_4$ with

$$
x=uv(u+w)(v+w),\qquad x+u^4=uw(v+w)(u+v)
$$

has $e=1$ (also $x+v^4=vw(u+w)(u+v)$). On $E_2$ at $s=2$ the point with $x=uv$ has $b=u(u+v)\equiv5\bmod8$. The indices in the two Selmer groups are therefore $2$ and $2$ for $s=2$, and $2$ and $1$ for $s\ge3$. This proves the dimension formula.

## 3. Excluding both branches of a quadruple

Assume $d_4=2$. Then $s=2$, $d_2=2$ and both curves have rank zero. Write $(A,B,C)=\lambda(vw,uw,uv)$ for $\lambda>0$. On

$$
Y^2=(W+A^2)(W+B^2)(W+C^2)
$$

the substitution $x=(W+C^2)/\lambda^2$, $y=Y/\lambda^3$ gives $E_4$, with the last two factors interchanged if necessary. The marked point at $W=0$ maps to $x=u^2v^2$. Its double is $(0,0)$ by duplication, and all three factors are squares, so it lies in $2E_4(\mathbb{Q})$. By Mazur's torsion theorem [7], the torsion subgroup is $\mathbb{Z}/2\times\mathbb{Z}/8$. Thus the marked point generates $2E_4(\mathbb{Q})$.

Put $e_1=a+b+c+d$, $e_2=ab+ac+ad+bc+bd+cd$ and

$$
W_0=e_1^2/4-e_2-1-abcd.
$$

The identity $A^2=1+abcd+ab+cd$ gives
$W_0+A^2=(a+b-c-d)^2/4$, with the two analogous identities for $B,C$. They give another point in $2E_4(\mathbb{Q})$, including the case of one zero factor by the root convention. Its finite abscissa leaves precisely $W_0=0$ and $W_0=-C^2$.

**Regular branch.** The hypotenuse obstruction was proposed in [1]. Here is a direct proof. Divide the four entries by $\lambda$ and put $T=e_1/(4\lambda)$, $Z=\lambda^{-2}$. The normalized entries are

$$
T+(U+V+D)/2,\quad T+(U-V-D)/2,\quad
 T+(-U+V-D)/2,\quad T+(-U-V+D)/2.
 \tag{4}
$$

For $W_0=0$ take $U=vw$, $V=uw$, $D=uv$. In fact $U=(a+b-c-d)/(2\lambda)$ and the analogous differences give $V,D$. Double transpositions change two of the three signs at a time, and simultaneous negation changes all three. Hence we can choose the displayed signs while preserving the pair products up to permutation. With $F=Z+T^2-(U^2+V^2+D^2)/4$, expansion of $(1+ab)(1+cd)=A^2$ gives

$$
F^2=D^2w^2(w^2/2-T).
$$

Write $z=F/(Dw)$, so that $T=w^2/2-z^2$. The two normalized radicands $(1+ab)/\lambda^2$ and $(1+cd)/\lambda^2$ are

$$
vw\big[u z+vw/2\ \pm\ (v^2/2-z^2)\big].
 \tag{5}
$$

If $\nu_w(z)<0$, each valuation is $1+2\nu_w(z)$, which is odd. Otherwise both brackets would have to vanish modulo $w$. Adding them gives $z=0\bmod w$, whereas their difference then reduces to $v^2\ne0\bmod w$. This excludes the regular branch.

**Balanced branch.** If $W_0=-C^2$, then $a+d=b+c$. In (4) take $U=v^2,V=u^2,D=0$ since $A^2-C^2=\lambda^2v^4$ and $B^2-C^2=\lambda^2u^4$. Define

$$
R=(1+ad)/\lambda^2>0,\quad h_\pm=w^2/2\pm T.
$$

The remaining five normalized radicands are

$$
R+u^2v^2,\quad R+v^2h_+,\quad R+v^2h_-,\quad
 R+u^2h_+,\quad R+u^2h_- .
 \tag{6}
$$

The product condition $R(R+u^2v^2)=Zu^2v^2$ gives $h_+h_-=R^2/(u^2v^2)$ by expansion. Both $h_\pm$ are positive since their sum is $w^2$. Putting $t=R/h_+$ therefore gives

$$
h_+=\frac{w^2u^2v^2}{t^2+u^2v^2},\qquad R=t h_+.
$$

As $R$ is a square, dividing the two terms containing $h_+$ in (6) by $R$ and using the last display shows that all three quantities

$$
t(t+u^2),\qquad t(t+v^2),\qquad t(t^2+u^2v^2)
 \tag{7}
$$

are squares. A positive odd valuation of $t$ is impossible by one of the first two conditions, since $\gcd(u,v)=1$. A negative odd valuation contradicts the third condition. Since $t>0$, it is a rational square.

Consequently $t,t+u^2,t+v^2$ are all squares and $t$ is the positive abscissa of a point in $2E_2(\mathbb{Q})$. Yet $E_2$ has rank zero and torsion $\mathbb{Z}/2\times\mathbb{Z}/4$. For the latter assertion, $(uv,uv(u+v))$ doubles to $(0,0)$ and no other nonzero $2$-torsion point can be halved, by its negative abscissa. Halves of $(0,0)$ have abscissae $\pm uv$. Neither can be a square, since $s=2$ gives $u\equiv3$ or $5\bmod8$ and $u,v$ are coprime. This rules out order eight, so Mazur's list gives the claimed torsion. The only finite point of $2E_2(\mathbb{Q})$ is $(0,0)$, a contradiction. This finishes Theorem 1.

**Two further tests.** The same reduction also proves the signed tests suggested in [2]. Write $\xi=t+u^2v^2/t$. Equations (7) and the fact that $t$ is square give

$$
\xi\in\mathbb{Q}^{\times 2},\qquad
 \xi\pm2uv=(t\pm uv)^2/t,\qquad
 \xi+w^2=(t+u^2)(t+v^2)/t.
$$

We have $\xi>2uv$ since $t=uv$ would make $2u^2v^2$ square. These points lie in $2E_\pm(\mathbb{Q})$ on the curves of §4. Consequently it suffices to have rank zero on $E_4$ and on any one of $E_2,E_+,E_-$ whose torsion order divides eight. In fact full rational $2$-torsion then implies that every double on this auxiliary curve has order at most two, whereas the required point has nonzero ordinate. This alternative criterion does not require $s=2$.

## 4. Why simultaneous minimality fails

The other two auxiliary curves in [2] are

$$
E_\pm:\ y^2=x(x\pm2uv)(x+w^2).
$$

Write $d_\pm$ for their full $2$-Selmer dimensions. Let $\mathcal P$ be the set of odd primes dividing $uv$, with $r=|\mathcal P|$. Let $\mathcal S_\pm$ consist of the primes $q\equiv1\bmod8$ dividing $u\mp v$, with $k_\pm=|\mathcal S_\pm|$.

**Theorem 2.** For $w$ prime and $d_4=2$,

$$
k_++k_-\le r-1,\qquad d_\pm=r+1-k_\pm .
 \tag{8}
$$

The only primitive triple with prime hypotenuse and $d_4=d_+=d_-=2$ is $(3,4,5)$. In particular the deficiency in the two signed descents satisfies

$$
(d_{+}-2)+(d_{-}-2)\ \ge\ r-1.
$$

*Proof.*  We have $s=2$ and $w\equiv5\bmod8$. Form the binary matrix with rows $p\in\mathcal P$, columns $q\in\mathcal S_+\cup\mathcal S_-$, recording the nonsquare bits of $(q/p)$. Its columns are independent. Indeed, a dependency with nonempty product $D$ gives a Selmer class $(1,D,D)$ on $E_4$. It passes the tests at 2 and at infinity since $D$ is positive and $1\bmod8$, the tests on the legs by the dependency, and all other tests by the odd-prime rule of §2. This would give a third dimension. The point at $x=-u^4$ and the point at $x=uv(u+w)(v+w)$ give independent first coordinates $-1,2uv$, since $u+w=2m^2$, $v+w=(m+n)^2$ and $\nu_2(2uv)=3$.

The row combination with coefficients $\nu_p(uv)\bmod2$ vanishes by reciprocity, since $uv\equiv\pm v^2\bmod q$ and $q\equiv1\bmod8$. It is nonempty since $u$ is not a square. This proves the inequality.

On $E_\pm$ use the same order of the three factors as in the displayed equation. At 2 the image is precisely $(d,d,1)$ for arbitrary local $d$. Indeed $x=-w^2,5/4,0$ yield the two independent unit classes $-1,5$ and a class of odd valuation. At infinity the third factor is positive in square classes. At $p\in\mathcal P$ it is locally square. The only remaining possible odd support for this factor is $w$ and $\mathcal S_\pm$, since the collision at $u\mp v$ has even depth and splits exactly at these latter primes. The factor $w$ is impossible modulo 8, and column independence now forces the third class to be trivial.

Hence only $(d,d,1)$ remain, with $d$ supported on $-1,2,\mathcal P$. The conditions are that $d$ be a square at $w$ and at all primes in $\mathcal S_\pm$. At $w$ the colliding roots are $0,-w^2$ and the separated difference $\pm2uv$ is a square modulo $w$ since $w^2\mp2uv=(u\mp v)^2$ and $-1$ is a square there. The $k_\pm$ rows are independent by reciprocity, and the $w$ row is independent by its 2-column. This gives (8). If both dimensions equal two, then $r=1$, so $v=4$ and $(w-u)(w+u)=16$ gives the asserted triple. For $(3,4,5)$ the $E_4$ classes have $a$ supported on $-1,2,3$ and $b$ supported on $3,5,7$ and sign. At 7 its valuation parity equals the nonsquare bit of $a$. At 3 it agrees with the parity of $a$, and at 5 it is fixed by (3). The real sign of $b$ is fixed by that of $a$, as $c$ is positive. Since $a$ is a square at 5, at most four choices remain. Thus $d_4=2$ and (8) gives the converse.

## 5. An explicit prime pattern

The prime patterns for triples in [3] control the bad primes in two different elliptic models. For quadruples the following test uses $E_2$ and then Theorem 1.

**Proposition 3.** Take $m>n>0$ with $(m,n)\equiv(99,34)\bmod 529\,200$, and assume $u=m^2-n^2>v=2mn$. Put $w=m^2+n^2$, $L=u+v$, $H=u-v$. If

$$
p_1=m/9,\quad p_2=n/2,\quad p_3=(m-n)/5,\quad
 p_4=(m+n)/7,\quad w,\quad L,\quad H
 \tag{9}
$$

are distinct primes greater than seven, the ratio (1) cannot occur.

*Proof.*  We have $s=2$, $u=35p_3p_4$, $v=36p_1p_2$ and $H,L\equiv1\bmod8$. Use the following ten generators for the first two Kummer coordinates of $E_2$, with one column per generator.

$$
\begin{array}{c|rrrrrrrrrr}
 a &-1&3&5&7&p_1&p_2&p_3&p_4&1&1\\
 b & 1&1&5&7&1&1&p_3&p_4&L&H
\end{array}
$$

Indeed $b>0$ since $u>v$, both valuations at 2 are even, and at odd primes on $u$ the two valuation parities agree, while on $v$ only $a$ can have odd valuation. At $L,H$ only $b$ can have odd valuation. The rows of the remaining linear system, in order, impose

1. $b\equiv1\bmod4$ on the odd representative,
2. trivial character of $ab$ at primes on $u$ and of $b$ at primes on $v$, in the order $3,5,7,p_1,p_2,p_3,p_4$, after removing squares,
3. trivial character of $a$ at $L,H$ in this order.

Only the mutual symbols of the four $p_i$ can vary among the symbols used here. Modulo each $p_i$ the other three linear forms reduce to fixed nonzero multiples of one coordinate. The multiples involve only $2,3,5,7$ and sign. Thus the three symbols in a row either all reverse or all stay unchanged relative to the template. Reciprocity gives a common choice for all four rows. In fact, the reductions of $(L,H)$ at $p_1,p_2,p_3,p_4$ respectively are

$$
(-n^2,-n^2),\quad (m^2,m^2),\quad(2n^2,-2n^2),\quad(-2n^2,2n^2).
$$

Thus their symbols against each linear prime are fixed in either direction and the symbol between $L,H$ is never used. The modulus $2^4 3^3 5^2 7^2$ fixes all required residues even after division in (9).

Encoding the first column by the low bit, the two lists of hexadecimal rows are

- `088 304 322 123 3c8 00c 310 203 05e 0d6`
- `088 304 322 123 308 0cc 320 233 05e 0d6`

Both kernels consist of the decimal masks $0,508,765,769$. Hence $d_2=2$, and Theorem 1 gives the assertion.

**Example.** At $(m,n)=(99,34)$ the seven values in (9) are

$$
11,\ 17,\ 13,\ 19,\ 10\,957,\ 15\,377,\ 1\,913.
$$

The two signed curves have rank one here. Their respective points
$(322\,752\,000,7\,922\,234\,971\,200)$ and $(199\,388\,280,2\,299\,139\,824\,800)$
have infinite order, and PARI gives upper bound one for each. Thus the auxiliary curve chosen in Theorem 1 matters.

## 6. What the five prime conditions allow

**Proposition 4.** By the theorem of Achenjang and Woo [8] (Theorem A), the first five primality conditions in (9), with signed linear primes allowed and no sector restriction, admit arbitrarily large $d_4$ even in the indicated residue class. Take absolute values of the legs to form a positive triple.

*Proof.*  Fix any $N$ distinct primes $q>7$ congruent to $1\bmod8$. At each impose $n=1$, $m=1+\sqrt2$ modulo $q$, so $q\mid H$ while none of the first five forms vanishes. Combine these conditions with the template by the Chinese remainder theorem. The four affine forms in the new variables have pairwise independent linear parts, and $w$ is a Gaussian norm of two separate affine forms. At primes dividing the modulus the five values are units. Elsewhere at most six lines are excluded modulo any prime, which is at least eleven. Thus [8] gives infinitely many signed prime patterns. The four linear primes can be taken distinct up to sign and greater than seven by discarding finitely many lines of lower order in the asymptotic.

Now $r\le7$. The $N$ prescribed split primes give at least $N-r$ independent classes $(1,D,D)$ by the column argument of §4, with no minimality hypothesis. Here the rows are again the Legendre conditions at the odd primes on the legs. Every dependent product is a Selmer class and the square classes of distinct prescribed primes are independent in $\mathbb{Q}^*/\mathbb{Q}^{*2}$. Thus $d_4$ is unbounded.

The two extra factors are $(m\pm n)^2-2n^2$. The imaginary quadratic norm theorem does not supply their simultaneous primality. Proposition 4 describes a limitation of the five conditions. It leaves open infinitude both for Proposition 3 and for the broader condition $d_4=2$.

## 7. Computational checks

For each primitive triple with prime $w\le100\,000$, `census.py` computes all four full $2$-Selmer dimensions by the local rules in §2. At 2 it spans eight classes from actual local points, stopping with an error if it cannot do so. The 4,783 distinct hypotenuses agree with a sieve for primes $1\bmod4$. Exactly 2,399 have $s=2$. Of the 510 cases with $d_4=2$, only two have $\min(d_+,d_-)=2$. Both signs are minimal only at $w=5$.

PARI/GP 2.17.4 returns rank interval $[0,0]$ for all 1,020 curves $E_4,E_2$ in the catalogue. SageMath 10.10 using PARI checks all four dimensions for the 80 primitive triples with $w\le500$ and the template. Both checks use PARI. The matrix calculation uses only Python.

**Additional rank bounds.** Applying `ellrank` with its Cassels pairing [9] to the same 4,783 triples yields a zero upper bound on $E_4$ in 1,460 cases. The table counts auxiliary rank-zero certificates among these cases. Its columns overlap.

| $E_2$ | $E_+$ | $E_-$ | Both signs | All three | At least one |
| --- | --- | --- | --- | --- | --- |
| 657 | 352 | 342 | 75 | 34 | 1,012 |

The last column contains all 510 earlier exclusions. Among the 75 cases with both signed ranks zero, 28 have $d_4=2$, 41 have $d_4=4$ and six have $d_4=6$. The other 448 cases with a certified rank-zero $E_4$ remain unresolved by this calculation.

We repeated all 2,811 zero upper bounds on minimal models. For each of the 1,351 auxiliary certificates the gcd of point counts at selected good primes $5\le p\le79$ divides eight. Torsion injectivity gives the bound required in §3.

## 8. Scope and sources

The enumeration bounds the hypotenuse of the ratio. All 1,012 exclusions apply to rational entries of arbitrary height and either sign. A missing rank-zero certificate does not establish a positive rank. The argument does not cover vanishing pair products of square roots, other orders of the marked point, or all order-four ratios. The existence of a rational Diophantine septuple remains undecided by this argument.

For comparison with the rank counts in [2], `check_ranks.gp` enumerates the legs directly. The table counts a case in its last column when at least one of $E_2,E_+,E_-$ has rank zero in addition to $E_4$.

| $w$ bound | All triples | $\operatorname{rank} E_4=0$ | Of these, $w$ nonsquare | With auxiliary rank zero |
| --- | --- | --- | --- | --- |
| 300 | 47 | 22 | 21 | 22 |
| 500 | 80 | 37 | 36 | 32 |

Here the last column includes square hypotenuses. Restricting it to nonsquare hypotenuses gives 21 and 31, respectively. For example, $(11,60,61)$ has ranks $(0,0,0)$ on $(E_4,E_+,E_-)$ and full Selmer dimensions $(4,4,4)$. A failure of minimality does not imply positive rank.

**Attribution.** The discussion by `selmer_weaver` [1], [2] supplied the order-four formulation, the hypotenuse obstruction, the balanced case and the three auxiliary curves. Section 3 gives direct proofs of the reductions used here. The comparison and test were outlined in [10]. The follow-up [11] also gives the split-prime column bound and confirms the small counts. The fourth-power curve belongs to the family studied in [4]. No priority claim is intended.

**Verification.** The accompanying source and data include `verify.sh`. Appendices A–G address simultaneous vanishing of the three ranks. AI tools assisted with the mathematical analysis, computation and writing. The arguments in this note have no Lean formalization or external referee report.

## Appendix A. Simultaneous rank zero from six prime values

We now return to the three ranks in [2]. The signed groups usually have dimension greater than two, even when $d_4=2$. A second condition on the image of rational points is therefore needed. We derive it directly by Hilbert reciprocity. No assumption on a Tate–Shafarevich group is involved.

**Theorem A.** For an integer $k\ge0$, let

$$
m=58+8400k,\qquad n=m-3,\qquad
 (u,v,w)=(m^2-n^2,2mn,m^2+n^2).
$$

Define the six integer polynomials

$$
\begin{aligned}
 P&=m/2, & Q&=n/5,& R&=m+n,\\
 J&=(2n^2-9)/7, & K&=2m^2-9, & w&=m^2+n^2 .
\end{aligned}
\tag{10}
$$

If all six values are prime, then

$$
\boxed{\quad d_4=2,\qquad
 \operatorname{rank} E_4(\mathbb{Q})=\operatorname{rank} E_2(\mathbb{Q})=\operatorname{rank} E_+(\mathbb{Q})=\operatorname{rank} E_-(\mathbb{Q})=0.\quad}
 \tag{11}
$$

In particular the associated ratio cannot occur. Under Schinzel and Sierpiński's Hypothesis H [12], infinitely many distinct primitive triples with prime hypotenuse satisfy (11).

**A weaker sufficient condition.** Keep $P,Q,R,w$ prime. For each of $J,K$ separately, require every prime factor $q$ to be $7\bmod8$. On the ordered list

$$
\mathcal A=(-1,2,3,5,Q,P,R)
$$

write $c_q=(\chi_q(a))_{a\in\mathcal A}$, where $\chi_q$ is the nonsquare bit of a unit at $q$. Count the columns $c_q$ with multiplicity in each factorization. It suffices that exactly one column type have odd multiplicity in each list. This includes the prime case. Appendix C proves the assertion and gives examples with both values composite.

**Geometry of the pattern.** Here $m,n$ are coprime of opposite parity, since $m\equiv1\bmod3$ and $m-n=3$. We have

$$
u=3R,\quad v=20PQ,\quad v-u=7J,\quad v+u=K,\quad 0<u<v .
$$

In particular $u\equiv3$, $v\equiv4$, $w\equiv5$ and $J,K\equiv7\bmod8$. The four numbers $uv,w,v-u,v+u$ are pairwise coprime. The prime factors in $\mathcal A$ are distinct by the formulas and the congruence class. At $k=0$ the six values are

$$
(29,11,113,863,6719,6389).
$$

**Conditional infinitude.** The three quadratics in (10) are irreducible over $\mathbb{Q}$. The first two would require $\sqrt2$ and the last has no real root. All six leading coefficients are positive. Each polynomial takes a prime value at zero, coprime to its leading coefficient, and hence is primitive. The product has degree nine. Primes at most nine miss the value at zero. At each larger prime the product is a nonzero polynomial of degree at most nine, so it cannot vanish on every residue. Thus Hypothesis H applies. The hypotenuse is strictly increasing with $k$. The unconditional rank calculation follows in Appendices B and C.

## Appendix B. A reciprocity obstruction on the signed curves

The argument applies whenever $u\equiv3$, $v\equiv4$, $w\equiv5\bmod8$, $w$ is prime, $0<u<v$, and the primes dividing $v-u$ and $v+u$ are all $7\bmod8$. The legs are coprime and $u^2+v^2=w^2$. For the two choices below write

$$
(a,h)=(2uv,v-u)\quad\text{or}\quad(-2uv,-v-u).
$$

Thus $a=w^2-h^2$, $h\equiv1\bmod8$. Let $\mathcal D$ be the square classes supported on the sign, 2 and the odd primes of $uv$, subject to $\chi_w(d)=0$.

**Lemma B.** For any point off the roots on $y^2=x(x+a)(x+w^2)$, its Kummer class has the form $(d,d,1)$ with $d\in\mathcal D$. For every $e\in\mathcal D$ we have

$$
\begin{aligned}
 0=B_h(d,e)={}&\epsilon(d)\delta(e)+\delta(d)\epsilon(e)+\delta(d)\delta(e)\\
 &+\mathbf{1}_{h<0}\mathbf{1}_{d<0}\mathbf{1}_{e<0}
 +\sum_{\substack{p\mid uv,\ p\ \mathrm{odd}\\p\mid w+h}}[d,e]_p\\
 &+\sum_{q\mid h}\nu_q(h)\chi_q(d)\chi_q(e)\qquad\text{in }\mathbb{F}_2 .
\end{aligned}
\tag{12}
$$

Here $[z,e]_p$ is the additive Hilbert symbol, $\delta(d)=\nu_2(d)\bmod2$ and $\epsilon(d)$ is zero or one according as the odd unit of $d$ is $1$ or $3\bmod4$. All sums are over positive primes.

*Proof.*  The third Kummer coordinate is positive and locally square at 2 as in §4. Outside $w$ its valuation at every odd prime is even. In particular at $q\mid h$ the last two roots coalesce with even depth and nonsquare separated difference. Thus the third coordinate can only be $1$ or $w$ up to squares. Its value at 2 rules out $w$. The first two classes agree and can have odd valuation only on $2uv$, since their difference is $a$. At $w$ the second coordinate is locally square by the split collision of the first and third roots. This proves the claimed support and character condition.

Write $t^2=x+w^2$, so both $t^2-w^2$ and $t^2-h^2$ have class $d$. Put $G=(t+w)(t+h)$. Replacing $t$ by $-t$ preserves its square class. The product formula [13] (Chap. III) gives $\sum_{p\le\infty}[G,e]_p=0$. At infinity $G$ is positive for $d>0$, and otherwise has the sign of $h$. At $w$ the test class $e$ is locally square.

For an odd $p\mid uv$, one has $h\equiv w$ or $-w\bmod p$. A negative valuation of $t$ gives square classes $G=d=1$ locally. Otherwise choose the sign so $t+w$ is a unit if $h\equiv w$, and so $t-w$ is a unit if $h\equiv-w$. In the first case $G$ is a square. In the second, $G/(t^2-w^2)=(t+h)/(t-w)$ is a square. This gives exactly the first finite sum in (12).

**Primes of the two differences.** At $q\mid h$ the test class $e$ is a unit. If $t$ is a unit, then $d$ is locally square from $t^2-h^2$, and $t+w$ has even valuation from $t^2-w^2$. If $\nu_q(t)<0$, both $G$ and $d$ are squares. If $t$ vanishes modulo $q$, then $d$ has the class of $-w^2$ and is nonsquare. In this case $\nu_q(t)\ge\nu_q(h)$, since otherwise $t^2-h^2$ would be a square. At least one of $t\pm h$ has valuation $\nu_q(h)$ and both valuations have the same parity. This gives the second sum. At all remaining odd primes $e$ is a unit and $G$ has even valuation, by factoring the two differences of squares.

**The contribution at 2.** In $\mathbb{Q}_2^*/\mathbb{Q}_2^{*2}$ we claim

$$
G=3^{\delta(d)}5^{\epsilon(d)} .
 \tag{13}
$$

For $\nu_2(t)<0$, $G/t^2\equiv1\bmod8$ since $w+h\equiv6\bmod8$, and $d$ has class $1$ or $5$. For even integral $t$, $G\equiv5\bmod8$ and $d$ is an odd unit congruent to $3\bmod4$.

For odd $t$ take $t\equiv1\bmod4$ by changing its sign. The smaller of the two valuations of $t^2-w^2,t^2-h^2$ is three, since $\nu_2(a)=3$. The larger is odd and hence at least five. Write $b=(w-h)/2$. If $t\equiv w\bmod8$, then $G/4\equiv1-wb\bmod8$ and the odd part of $d$ is $a/8\bmod4$. If $t\equiv h\bmod8$, the corresponding values are $1+hb$ and $-a/8$. Indeed, the larger valuation makes the associated difference zero modulo 32. Since $a/8=(b/2)((w+h)/2)$, the table gives all possibilities.

| $t\bmod8$ | $b\bmod8$ | odd part of $d\bmod4$ | $G/4\bmod8$ |
| --- | --- | --- | --- |
| 5 | 2 | 3 | 7 |
| 5 | 6 | 1 | 3 |
| 1 | 2 | 1 | 3 |
| 1 | 6 | 3 | 7 |

This proves (13). The standard formula for the Hilbert symbol at 2 gives the first line of (12), completing the proof.

**Why a nullity of two suffices.** The expression $B_h$ is bilinear. If its radical on $\mathcal D$ has dimension two, the curve has rank zero. Indeed, if the rank were positive, every class modulo doubling would have a representative off the roots by adding arbitrary doubles of a point of infinite order. The Kummer map is injective on this quotient and Lemma B puts the entire quotient in the radical. Full rational two-torsion gives quotient dimension $2+\operatorname{rank} E(\mathbb{Q})$, a contradiction. This argument uses only the necessary Hilbert-symbol conditions on rational points.

## Appendix C. Matrices for the one-parameter family

**The fourth-power curve.** Write $(a,b,ab)$ for its Kummer coordinates. The rules of §2 place $a$ in the span of $\mathcal A$, and $\chi_w(a)=0$. Write $a_u$ for the product of the primes on $u$ that occur in a squarefree representative of $a$. The only remaining free bit in $b$ is $z=\nu_w(b)\bmod2$. In square classes,

$$
b=\operatorname{sgn}(a)\,a_u\,w^z
 \prod_{q\mid 7JK}q^{\nu_q(7JK)\chi_q(a)}.
 \tag{14}
$$

Indeed, $x+v^4$ is the factor at the least real root. On $u$ the first two valuation parities agree, while on $v$ the second coordinate is square. The nonsplit rule at $q\mid7JK$ gives the displayed exponent because $u^4-v^4$ has depth $\nu_q(7JK)$ there.

Use $\mathcal A$ in the stated order, followed by the bit $z$. Encode a row by the sum of $2^i$ over its nonzero positions, starting at $i=0$. The rows impose $\chi_w(a)=0$, then the two unit bits for $b$ to be square at 2 (residue $1\bmod4$ and positive character of 2), then the five conditions at $3,5,Q,P,R$ in that order. On primes of $u$ the required square is $ab$ and on primes of $v$ it is $b$. The resulting rows and kernel masks are

$$
(6,0,132,178,80,12,68,40),\qquad \ker=\{0,1,254,255\}.
$$

This bounds $d_4$ by two. Rational two-torsion gives equality. Theorem 1 now gives $d_2=2$ and excludes the ratio.

**The two signed curves.** The row of $\chi_w$ has mask 6 on $\mathcal A$, so take the ordered basis $(-1,6,5,Q,P,R)$ of $\mathcal D$. The odd primes of the first sum of (12) divide $n(m+n)$ for $h=v-u$ and $n(m-n)$ for $h=-v-u$. In the same row convention the two $6\times6$ matrices are

$$
\begin{aligned}
 B_{v-u}&:\ (0,36,10,20,40,18),\\
 B_{-v-u}&:\ (0,60,34,18,10,6).
 \end{aligned}
 \tag{15}
$$

Both have rank four. Lemma B proves the two remaining rank assertions.

**Constancy of the symbols.** The rows can be computed at $k=0$. The modulus fixes $P,Q,R$ modulo 8 and the constant primes $3,5,7$. At the variable primes one uses $m=0$ modulo $P$, $n=0$ modulo $Q$, and $m=-n$ modulo $R$, always with $m-n=3$. Consequently all symbols between distinct linear primes are fixed. The same reductions give the residues of $w,J,K$ up to known squares and fixed constants. Reciprocity supplies the reverse symbols. No character between $J$ and $K$ is used.

**Why the composite test works.** Consider either $N=J$ or $N=K$. With multiplicities, the sum of the $c_q$ over its factors is the vector of Jacobi bits for denominator $N$. Under the condition in Appendix A it equals the single column type remaining after cancellation. That vector is fixed by the same reciprocity calculations, since $N\equiv7\bmod8$. For $J,K$ its masks are 25 and 17 respectively.

Each pair of equal columns disappears from the second sum in (12). In (14) the two corresponding factors are both present or both absent. Their product is $1\bmod8$ and has positive quadratic character at each leg prime, by reciprocity and equality of the columns. Thus the rows of Appendix C stay the same. Repeated primes are counted with multiplicity, including the case $7\mid J$. This proves Theorem A and its stated extension.

**An example off the prime pattern.** For $k=2\,362\,970$ one has

$$
\begin{aligned}
 J&=47\cdot10663\cdot224610305664583,\\
 K&=143791\cdot3377119\cdot1622657711.
 \end{aligned}
$$

The respective sequences of column masks are $(25,93,93)$ and $(101,101,17)$. Thus neither of the real quadratic factors has to be prime. The prime hypotenuse in this example is $787961477899270254389$.

**Counts and checks.** In $0\le k<4\,000\,000$ there are 2,282 cases with $P,Q,R,w$ prime. Of these, 77 have all factors of $JK$ congruent to $7\bmod8$. The column condition retains 33, of which 24 have both $J,K$ prime. Only $k=0$ overlaps the 75 examples in §7. The calculation does not decide the remaining parameters.

The supplement contains the factorizations and recursive primality certificates. For a claimed prime $p>2$ the verifier checks a complete factorization of $p-1$ and an element of order $p-1$ modulo $p$. This forces primality by the order bound. The verifier then checks the square-class rows and both restricted matrices. A separate PARI/GP computation on minimal models returns rank interval $[0,0]$ for all four curves in each of the 33 cases, and also for the example in Appendix D.

**Scope of the calculation.** The formulas above obstruct rational Kummer classes by the product formula. They do not require identifying the entire Cassels–Tate pairing. The prime conditions, arithmetic of the example rows and matrix ranks can all be checked in standard Python. The local implications and the passage to the Mordell–Weil group are mathematical arguments outside the program.

## Appendix D. A two-parameter pattern

To distinguish the linear and quadratic requirements, take

$$
(m,n)\equiv(1166,621)\pmod{192099600},\quad m>n>0,\quad 0<u<v
$$

with $u=m^2-n^2$, $v=2mn$, $w=m^2+n^2$. The modulus is $2^4 3^4 5^2 7^2 11^2$.

**Proposition D.** Conclusion (11) holds if the following seven integers are distinct primes greater than eleven.

$$
P=m/22,\quad Q=n/27,\quad R=(m-n)/5,\quad S=m+n,
 \quad w,\quad J=(v-u)/7,\quad K=v+u .
 \tag{16}
$$

At the displayed representative they are $53,23,109,1787,1745197,67751,2422087$.

*Proof.*  Now $u=5RS$ and $v=4\cdot 3^3\cdot11PQ$. The legs are coprime by the congruence and distinctness. The residue conditions of Appendix B hold, and all factors of $7JK$ are again $7\bmod8$. Replace the ordered list $\mathcal A$ by

$$
(-1,2,3,5,11,Q,P,R,S).
$$

As in §5 the symbols among $P,Q,R,S$ have only two possible tables. Indeed the four forms have pairwise determinants with prime factors among $2,3,5,11$ after denominators are cleared. Modulo any one variable prime the other three are fixed multiples of one common nonzero coordinate. Thus their three bits change together. Reciprocity then gives a common change for the four rows. For $w,J,K$ the corresponding reductions are fixed multiples of a square, since none of these quadratic forms vanishes on a linear root modulo a variable prime. Symbols at the fixed primes are constant by the modulus.

Using (14) with $z$ last and the leg-prime rows in the order of $\mathcal A$ after $-1,2$, the two lists are

$$
\begin{aligned}
 &(394,0,904,424,966,384,132,136,894,670),\\
 &(394,0,904,424,966,384,260,264,798,766).
 \end{aligned}
$$

Both kernels have masks $0,1,1022,1023$. Row 394 has kernel basis $(-1,3,10,11,Q,P,2R,2S)$. In this basis, the signed matrices for the original and reversed symbol tables are as follows.

| $B_{v-u}$ | $B_{-v-u}$ |
| --- | --- |
| $0,184,72,86,106,18,156,66$ | $0,108,170,150,40,86,34,12$ |
| $0,184,72,86,10,130,12,34$ | $0,108,170,150,136,6,130,92$ |

Each matrix has rank six on eight generators. The same argument as in Appendix C gives (11).

## Appendix E. The remaining infinitude question

**Avoiding any fixed finite set of primes.** For the two-parameter pattern, one can unconditionally realize the first five prime conditions of (16) while keeping $JK$ free of any prescribed finite set of prime divisors, if the four linear primes may be signed and we omit the sector conditions. To see this, enlarge the modulus by every prescribed prime $p\ge13$. Modulo such a prime the four lines and three binary quadratics exclude at most ten lines through the origin, fewer than the $p+1$ possible directions. Choose a remaining direction and apply the Chinese remainder theorem. At $2,3,5,7,11$ all seven values are units already.

On this subprogression the Gaussian norm and the four linear forms satisfy the hypotheses of [8] (Theorem A). Outside the modulus the same line count ensures local admissibility. The Euler product is positive as in §6, with the first-order deviation at unramified primes given by the nonprincipal character of $\mathbb{Q}(i)$. This proves the assertion. Avoidance of a fixed set does not control prime factors that grow with the parameters. In particular this argument does not prove that the two real quadratic forms have the required factorizations, nor does it impose the required sector.

**The generic ranks.** There is an unconditional statement over the rational function field. Take $u=T^2-1$, $v=2T$, $w=T^2+1$. Then all four curves in (11) have rank zero over $\mathbb{Q}(T)$.

*Proof.*  The curves have three rational polynomial roots and nonconstant $j$-invariant, since their Legendre parameters are nonconstant. By the specialization criterion of Gusić and Tadić [14] (Theorem 1.1), to check injectivity it suffices to show that each nonconstant squarefree divisor in $\mathbb{Z}[T]$ of any product of two root differences takes a nonsquare value at $T=58/55$. Apart from sign and 2, the possible irreducible factors are

$$
T,\quad T-1,\quad T+1,\quad T^2+1,\quad T^2-2T-1,\quad T^2+2T-1.
$$

At the chosen value the primes $29,3,113,6389,863,6719$, respectively, each occur to odd valuation in exactly the indicated factor and to valuation zero in the others. This proves injectivity for each curve. Rescaling the specialized legs by $55^2$ gives the example $k=0$ of Theorem A, with isomorphic curves over $\mathbb{Q}$. The specialization has rank zero in each case.

The generic result excludes rational sections of infinite order. It does not exclude new points in individual fibres. The unconditional existence of infinitely many rational specializations with three simultaneous zero ranks and prime hypotenuse remains open here.

## Appendix F. A common space for the three descents

The two signed forms determine a third form that computes $d_4$. This gives a test without the restrictions on the prime factors of $JK$ in Appendix A.

Assume only that $(u,v,w)$ is a primitive positive Pythagorean triple, with $v\equiv4\bmod8$ and $w$ prime. Then $w\equiv5$ and $u\equiv3$ or $5\bmod8$ by the usual parametrization. Define $h_+$ and $h_-$ by

$$
|h_+|=|v-u|,\qquad |h_-|=v+u,\qquad h_+\equiv h_-\equiv1\bmod8 .
$$

Thus $w^2-h_\pm^2=\pm2uv$. Use the space $\mathcal D$ of Appendix B. It has dimension $r+1$ since $\chi_w(2)=1$. A basis consists of $-1$ and $p\,2^{\chi_w(p)}$ for the odd primes $p\mid uv$.

For a set $S$ of split primes, meaning here $q\equiv1\bmod8$ dividing $v^2-u^2$, put

$$
T_S=\bigcap_{q\in S}\ker(\chi_q|_{\mathcal D}),\qquad
 f_S=|S|-\operatorname{codim}_{\mathcal D} T_S .
$$

Use the subscripts $+,-,0$ for the respective sets $\mathcal S_+,\mathcal S_-$ of §4 and their union. In particular $T_0=T_+\cap T_-$. Write $B_\pm$ for the right side of (12) with $h=h_\pm$, now allowing split primes in the sum. Let $n(B,T)$ denote the nullity of the restriction to $T\times T$.

**Theorem F.** For the full Selmer dimensions and the rational ranks we have

$$
\begin{aligned}
 d_\pm &=\dim T_\pm+f_\pm,\\
 \operatorname{rank} E_\pm(\mathbb{Q})&\le n(B_\pm,T_\pm)+f_\pm-2,\\
 d_4&=n(B_++B_-,T_0)+f_0.
 \end{aligned}
 \tag{17}
$$

The three restricted forms are alternating. They have the common subspace $U=\langle-1,2uv\rangle$ in their radicals.

*Proof.*  We first check alternation. In $B_h(d,d)$ the terms at 2 contribute $\delta(d)$. For the last sum the Jacobi symbol with denominator $|h|$ has bit $\mathbf{1}_{h<0}$ on $-1$, zero on 2 and the bit of $(h/p)$ on each odd leg prime $p$, by reciprocity and $h\equiv1\bmod8$. This last bit equals $\chi_p(w)+\mathbf{1}_{p\mid w+h}\chi_p(-1)$. The second term cancels the diagonal Hilbert contribution at $p$. The sign contribution also cancels. What remains is precisely $\chi_w(d)=0$.

**The signed curves.** In the local calculation of §4 the third coordinate can be supported only on the split primes of the given sign. Indeed it is positive and square at 2, ruling out $w$. It must be square at the odd leg primes. The space of possible products $L$ of split primes satisfying these conditions has dimension $f_\pm$. The matrix of these conditions has entries $\chi_p(q)$ for odd leg primes $p$ and split primes $q$. By reciprocity and $\chi_q(-1)=\chi_q(2)=0$, it is the transpose of the evaluation matrix on the displayed basis of $\mathcal D$ after deletion of the zero column for $-1$.

Every such $L$ occurs in the Selmer group. Take

$$
(d,dL,L),\qquad d=2^{\chi_w(L)}.
$$

At $w$ the second coordinate is square. At a split prime the first coordinate is square and the other two valuation parities agree. At a nonsplit prime dividing $h$ the last two valuations are even, as required by the even collision depth. At a leg prime the third class is square, and the same holds at 2 and at infinity. These are all the local tests. The kernel of the projection to $L$ consists of $(d,d,1)$ for $d\in T_\pm$. This proves the first formula.

For rational points in that kernel, repeat Lemma B with $e\in T_\pm$. At a split prime $q$ of this sign the new term is zero and $e$ is locally square, so the proof by the product formula is unchanged. The other local calculations require only $h\equiv1$ and $w\equiv5\bmod8$. Thus the kernel on rational points modulo doubles has dimension at most $n(B_\pm,T_\pm)$ if the rank is positive, by the off-root argument in Appendix B.

To see the common radical directly, take $t=0$ and $t=w$ in the expression $G=(t+w)(t+h)$. These give $d=-1$ and $d=w^2-h^2$, both in $T_\pm$. At $t=0$ the local checks apply with $G=wh$. At $t=w$ use $G=2w(w+h)$. At odd leg primes with $h\equiv w$ it is square, and when $h\equiv-w$ the quotient $G/d=2w/(w-h)$ is square. At primes of $h$ both $G$ and $d$ are units and $d$ is square. At 2 the row $t\equiv5\bmod8$ in Appendix B applies with odd part $d/8$. Away from $2wuv$ the valuation of $G$ is zero. The same product formula therefore gives zero for both classes. They span $U$, of dimension two since $\nu_2(2uv)=3$.

The signed rank bounds follow on subtracting two for rational two-torsion. They also hold at rank zero since the right sides are nonnegative.

**The fourth-power curve.** Write its three classes as $(d,b,db)$. By §2 we must have $d\in T_0$. Put $N=|v^2-u^2|$, let $d_u$ be the odd part supported on $u$ of a squarefree representative of $d$, taken positive, and write $\sigma=\mathbf{1}_{v>u}\mathbf{1}_{d<0}$. The allowed second classes have the form

$$
b=(-1)^\sigma d_u w^z
 \prod_{\substack{q\mid N\\q\equiv7\bmod8}}q^{\nu_q(N)\chi_q(d)}
 \prod_{q\in\mathcal S_+\cup\mathcal S_-}q^{x_q}.
 \tag{18}
$$

The sign is forced by the least real root. All the valuation rules and the conditions at $w$ and the differences now hold. The representative is automatically $1\bmod4$. Indeed, the Jacobi bit with denominator $N$ evaluated on $d$ is $\sigma$ plus the bit of $d_u\bmod4$. To check this on the generators, $N\equiv7$ or $1\bmod8$ according as $v>u$ or $u>v$. At an odd prime on $u$ the residue of $N$ is a square times the sign of $v-u$, while on $v$ it has the opposite sign times a square. Quadratic reciprocity gives the assertion. Split primes do not contribute. Since $w\equiv5\bmod8$, exactly one $z$ makes $b$ square at 2.

It remains to impose the odd leg tests. They are equivalent to the vanishing for all $e\in\mathcal D$ of

$$
\sum_{p\mid uv,\ p\ \mathrm{odd}}[b,e]_p+
 \sum_{p\mid u}[d,e]_p .
$$

Indeed $db$ at primes of $u$ and $b$ at odd primes of $v$ have even valuation. The chosen basis of $\mathcal D$ isolates each odd leg valuation. Applying reciprocity to the first sum gives

$$
(B_++B_-)(d,e)+\sum_{q\in\mathcal S_+\cup\mathcal S_-} x_q\chi_q(e).
$$

Here the dyadic terms of the two forms cancel. The signs of $h_+$ and $h_-$ differ exactly when $v>u$. At the odd leg primes their residues are opposite on $u$ and equal on $v$, giving exactly the second Hilbert sum. The terms at the nonsplit primes come from (18), and $e$ is square at $w$.

The span of the split characters is the annihilator of $T_0$. Hence a solution for the bits $x_q$ exists precisely for $d$ in the radical of the sum restricted to $T_0$. Each such $d$ has $2^{f_0}$ lifts, proving (17).

**A parity restriction.** For the three bounds in Theorem F to certify $d_4=2$ and both signed ranks zero, all defects must vanish and all three nullities must equal two. Alternation on the quotients by $U$ then forces

$$
r-1-k_+,\qquad r-1-k_-,\qquad r-1-k_+-k_-
$$

to be even. In particular $r$ must be odd and both split counts even. There is a further obstruction if $r=3$ and both counts are zero. On the common two-dimensional quotient there is only one nonzero alternating form over $\mathbb{F}_2$. If the two signed forms are nonsingular there, their sum vanishes. These restrictions apply only to this certificate. A larger nullity leaves the actual ranks undecided.

**A larger sample.** Return to $m=58+8400k$, $n=m-3$. Retain only the four primality tests on $P,Q,R,w$ from Appendix A. We now factor $JK$ with no preliminary restrictions. For instance, at $k=2$ we have

$$
w=568\,283\,189,\qquad J=17\cdot23\cdot207\,593,
 \qquad K=568\,384\,319 .
$$

The two split primes in $J$ preclude the earlier criterion. In the basis $(-1,6,5,3371,8429,33713)$ the two split characters have masks $30,6$. Thus $T_+=T_0$ has basis masks $1,6,24,32$, and $T_-=\mathcal D$. The rows on $\mathcal D$ are

$$
B_+:\ (24,60,10,7,35,18),\qquad B_-:\ (0,60,34,18,10,6).
$$

The restricted ranks of $B_+,B_-,B_++B_-$ are $2,4,2$, respectively. Formula (17) gives full Selmer dimensions $(d_4,d_+,d_-)=(2,4,6)$ and signed rank bounds $(0,0)$. Thus all four rational ranks vanish.

In $0\le k<4\,000\,000$ there are $451$ cases with $d_4=2$ among the $2\,282$ retained. In $114$ of the $451$ cases both signed rank bounds vanish. The number of distinct split primes in these $114$ cases is distributed as follows.

| $k_++k_-$ | Certified cases | Of these, covered by Appendix C |
| --- | --- | --- |
| 0 | 36 | 33 |
| 2 | 42 | 0 |
| 4 | 36 | 0 |

Direct local image matrices for the three curves reproduce all three Selmer dimensions from Theorem F for the $2\,399$ prime hypotenuses $w\le100\,000$ with $4\parallel v$. Within this range the joint test recovers exactly the 28 rows of §7 with $d_4=2$ and three certified zero ranks.

For the 114 one-parameter examples and the example of Appendix D, the supplement checks all 460 rational rank intervals on minimal models. Only $k=0$ overlaps the 75 rows of §7. Counting each primitive triple once gives $75+113+1=189$ examples with at least three certified zero ranks, including $34+113+1=148$ with all four. No density or unconditional infinitude is inferred from this computation.

## Appendix G. An unconditional infinite set with bounded ranks

The six-prime condition in Theorem A is sufficient for rank zero. A weaker conclusion is possible without a conjecture on primes. We keep the hypotenuse prime and bound the four ranks simultaneously. The numerical constant is chosen to simplify the estimates.

**Theorem G.** For all sufficiently large $X$, at least a constant times $X/(\log X)^6$ distinct primes $w\in(X,2X)$ occur as hypotenuses of primitive triples with $4\parallel v$ and

$$
\max_{E\in\{E_2,E_4,E_+,E_-\}}\operatorname{rank} E(\mathbb{Q})\le 50 .
 \tag{19}
$$

In fact the four full $2$-Selmer dimensions are at most $52$. The assertion is unconditional and the implied constant need not be effective. Here and below $X$ is real and the count concerns different hypotenuses, irrespective of how a triple is written.

Using few bad primes to bound specialization ranks is related to the arguments of Zywina [15] and Melistas [16]. Here two real quadratic factors occur in addition to the norm and the linear forms. We sieve only those directions that can increase the elementary dimension bound.

**The directions to remove.** Write $\pi=m+in$ with prime norm $w\equiv5\bmod8$. Taking absolute values of $u=m^2-n^2$ and $v=2mn$ gives $4\parallel v$. Write $k_0=k_++k_-$, with the notation of §4. By Theorems 1 and F each full Selmer dimension is at most $r+1+k_0$. Indeed each nullity is at most $r+1$ and each defect at most $k_0$. Subtracting two for rational two-torsion bounds each rank by $r-1+k_0$. For a rational prime $p\ge7$ mark $\pi$ if

$$
p\mid uv\qquad\text{or}\qquad
  p\equiv1\bmod8\ \text{ and }\ p\mid u^2-v^2.
$$

Let $M(\pi)$ count distinct marking primes. Only $3,5$ are omitted from the odd leg primes, so $r-1+k_0\le 1+M(\pi)$. It suffices to find many $\pi$ with $M(\pi)\le49$.

On the group of directions

$$
G_p=(\mathbb{Z}[i]/p\mathbb{Z}[i])^\times/\mathbb{F}_p^\times
$$

there are $p-\chi_{-4}(p)$ elements, where $\chi_{-4}(p)=(-1/p)$ is the quadratic character. There are four leg directions, with slopes $0,\infty,\pm1$. For $p\equiv1\bmod8$ there are four further directions, the roots of $t^2\pm2t-1$. They are distinct from each other and the leg directions. None of the marked directions has zero norm modulo $p$. All are preserved as a set by multiplication by $i$. Thus the local proportion is

$$
g(p)=\frac{4+4\mathbf{1}_{p\equiv1\bmod8}}{p-\chi_{-4}(p)}<1.
 \tag{20}
$$

Extend $g$ multiplicatively on squarefree integers supported on primes at least seven. By the prime number theorem in the four odd classes modulo eight,
$\sum_{p\le t,\ p\ge7}g(p)=5\log\log t+c+o(1)$.

**Mean distribution in directions.** Fix a nonzero nonnegative smooth weight $W$ compactly supported in $(1,2)$. Sum over prime ideals $(\pi)$ in $\mathbb{Z}[i]$ with rational prime norm $w\equiv5\bmod8$, using weight $(\log w)W(w/X)$. Let $A_d$ be the sum for which every $p\mid d$ marks $\pi$, and $A=A_1$. We claim that $A\sim X\int W/2$ and, for $D=X^{83/500}$ and each fixed $a>0$,

$$
\sum_{d\le D}|A_d-g(d)A|\ll_{a,W} X(\log X)^{-a}.
 \tag{21}
$$

Throughout this estimate the moduli are squarefree and coprime to 30. The asymptotic for $A$ follows from the prime number theorem modulo eight and the two ideals over each such prime. The choice of generator is immaterial by unit invariance. The ideal norm will be denoted by $N$.

Expand the indicator in characters of $\prod_{p\mid d}G_p$. Its constant coefficient is $g(d)$ and each coefficient has modulus at most $g(d)$, since the finite Fourier coefficient is a normalized sum over the marked directions. By unit invariance, a contributing character is trivial on Gaussian units. If $q\mid d$ is the product of the primes with nontrivial local character, the induced primitive character has conductor $(q)$. Indeed at an inert prime a nontrivial character has full conductor, and at a split prime the two components are inverse nontrivial characters. The omitted factors do not affect evaluations on the prime ideals in the sum, since $w>d$. A primitive odd character at level $q$ occurs at most once for each multiple $d$.

To select norm $5\bmod8$ use $(1-\eta)/2$, where $\eta((z))=(2/Nz)$ on odd norms, in Jacobi notation. For odd $Nz$, changing $z$ by a multiple of 4 preserves $Nz$ modulo 8. Thus the character is well defined modulo $(4)$ and nontrivial, for instance on $1+2i$. Odd prime ideals of degree two have norm $1\bmod8$. Thus it suffices to bound the prime sums for the primitive characters of odd conductor $(q)$ just described, and their twists by $\eta$, for $q>1$. Their conductor norms are at most $16q^2$. The full characters and twists are distinct as the underlying primitive odd characters vary.

Write $S(\psi)$ for the sum of $\psi(\mathfrak p)\log N\mathfrak p\,W(N\mathfrak p/X)$ over prime ideals, with no congruence restriction. Summing over multiples of $q$ costs at most $\prod_{p\le D,\ p\ge7}(1+g(p))\ll(\log X)^5$. Consequently the left side of (21) is at most a constant times

$$
(\log X)^5 \sum_{1<q\le D}g(q)\sum_{\psi\ {\rm over}\ q}|S(\psi)|.
$$

For $q\le(\log X)^b$ and fixed $b$, these nonprincipal sums are $O_{b,c,W}(X(\log X)^{-c})$ for every $c$. This follows by partial summation from Kai [17] (Theorem 2.3.2) and the Siegel bound in [18] (Lemma 3.1), taking the exponent in that bound less than $1/(4b+4)$. Only a power of $\log X$ characters occur in this range.

**The large conductors.** For $R<q\le2R$ there are $O(R^2(\log X)^C)$ characters, since $\prod_{p\mid q}|G_p|\le q\prod_{p\mid q}(1+1/p)$. Here and below $C$ denotes a fixed exponent which may increase. We use the mean-square estimate

$$
\sum_\psi\left|\sum_{N\mathfrak a\asymp L}c_{\mathfrak a}\psi(\mathfrak a)\right|^2
 \ll (L+R^4)\sum_{\mathfrak a}|c_{\mathfrak a}|^2 .
 \tag{22}
$$

Choose one generator $z$ per ideal. For each conductor $(f)$ expand primitive characters by Gauss sums of absolute value $|f|$ against the additive characters $\exp(2\pi i\operatorname{Re}(az/f))$. The Fourier sum vanishes at nonunits by primitivity. Multiplying the summation variable by a suitable unit modulo $f$ that fixes the additive character changes the multiplicative character. At units the Fourier values have equal modulus, giving this normalization by Parseval. Orthogonality on the units bounds the left side for this conductor by the sum of the squared additive sums over reduced $a/f$. The fractions for all conductors are separated modulo $\mathbb{Z}[i]$ by $\gg R^{-2}$, by cross multiplication and $|f|\le8R$. By duality, majorize the disk of generators by a nonnegative Schwartz weight $\Phi(z/H)$, $H=C_0(\sqrt L+R^2)$, with compact Fourier support and $\Phi\ge1$ near zero. Such a weight is obtained by squaring the modulus of an inverse Fourier transform. Poisson summation leaves only diagonal terms for large fixed $C_0$, each $O(H^2)$. This proves (22).

We give the mean-value argument to specify the available level. Replace the prime sum by the ideal von Mangoldt sum, at cost $O(\sqrt X\log^2 X)$ per character for prime powers. Put $U=X^{1/3}$ and use the convolution identity

$$
\Lambda=\mu_{\le U}*\log+\Lambda_{\le U}
 -\mu_{\le U}*\Lambda_{\le U}*1+\mu_{>U}*1*\Lambda_{>U}
$$

on integral ideals, where the subscripts cut off the norm and $\log$ means log norm. This follows from $\log=1*\Lambda$ and $\mu*1$ being the identity. The term $\Lambda_{\le U}$ vanishes on the support. In the third term group the first two factors.

When the first factor or grouped product has norm $l\le U$, the long variable has coefficients $1$ or log norm. Its character sum is
$O((R\sqrt{X/l}+R^2)\log X)$ by tiling a disk by complete periods, with zero sum on each full tile, then using partial summation. For clarity, the ideal sum is one quarter of the lattice sum. Only $O(\sqrt{X/l}/R+1)$ boundary tiles of side comparable to $R$ remain, each containing $O(R^2)$ lattice points. The weight $W$ costs a bounded factor. Summing over the short factor and all characters gives

$$
\ll (R^3X^{2/3}+R^4X^{1/3})(\log X)^C .
$$

Here the grouped coefficient is at most $\sum_{\mathfrak b\mid\mathfrak a}\Lambda(\mathfrak b)=\log N\mathfrak a$ in absolute value.

All remaining sums have two variables of norms $\asymp L,\asymp M$ with $LM\asymp X$ and $\min(L,M)\gg X^{1/3}$. In the last term group $\mu_{>U}*1$. In each dyadic block the sums of squared coefficients are at most $L(\log X)^C$ and $M(\log X)^C$. Indeed the square of the ideal divisor count is bounded by the fourfold divisor count, whose sum has this bound by convolution and elementary lattice counting. Separate the weight by Mellin inversion on the imaginary axis. The transform is integrable and the norm twists have modulus one. Cauchy–Schwarz and (22) therefore give, including the dyadic subdivisions,

$$
\ll (\log X)^C \sqrt{X(L+R^4)(M+R^4)}
 \ll (\log X)^C(X+R^2X^{5/6}+R^4X^{1/2}).
$$

Since $g(q)\ll q^{-1+1/1000}$, multiplication by this bound saves a fixed power of $X$ in all terms except $X/R^{999/1000}$, up to logarithms. Indeed $R\le X^{83/500}$ and the largest of the other exponents is $1499249/1500000$. For instance $R^2X^{5/6}$ contributes at most $X^{5/6+(83/500)(1001/1000)}$ apart from logarithms. For $R\ge(\log X)^b$, the term $X/R^{999/1000}$ also saves arbitrarily many powers of the logarithm on choosing $b$ large. Summing the blocks proves (21).

**A finite inclusion-exclusion estimate.** Put $z=X^{1/1250}$, $y=X^{7/50}$. First remove all marking primes $7\le p<z$. Partition them into blocks

$$
[z^{2^{-j-1}},z^{2^{-j}}),\qquad j=0,1,\ldots,
$$

stopping before the lower endpoint drops below a large fixed constant. Sieve the remaining bounded primes exactly. By (20) and the prime sum following it, in every retained block both $\sum g(p)$ and $-\sum\log(1-g(p))$ are at most $7/2$, since $5\log2<7/2$.

Let $U_j,L_j$ denote inclusion-exclusion truncated after $b_j=14+2j$ and $b_j-1$ factors, respectively. By Bonferroni these bound the indicator of no marks in that block from above and below. A global upper bound is the product of $U_j$, multiplied by the exact small-prime indicator. A lower bound is obtained by subtracting, for each $j$, the same product with $U_j$ replaced by $U_j-L_j$. This follows by telescoping the difference between the upper product and the exact indicator. The upper factors are nonnegative.

The moduli used have size $O(z^{32})$ since $\sum_{j\ge0}b_j2^{-j}=32$. Even after adjoining one prime below $y$ this gives $O(X^{207/1250})$, within (21). The coefficients are $O(1+\log\log X)$ by unique factorization. Thus the main terms are computed by independent marks with probabilities $g(p)$, with errors $O_a(X(\log X)^{-a})$ for arbitrary $a$. Indeed each monomial in distinct marking indicators has weighted sum $A_d$ with $d$ the product of its primes. Replacing $A_d$ by $Ag(d)$ throughout gives exactly $A$ times the independent expectation.

**Counting the remaining marks.** Write $U_*$ for the expectation of the upper product in the independent model, including the exact small-prime indicator. It is at least $\prod_{7\le p<z}(1-g(p))\gg(\log X)^{-5}$. The relative cost of each subtraction is bounded by

$$
\frac{\mathbb E(U_j-L_j)}{\mathbb E U_j}
 \le e^{7/2}\frac{(7/2)^{b_j}}{b_j!}.
$$

Indeed the numerator is the elementary symmetric sum of degree $b_j$ in the probabilities and the denominator is at least the probability of no marks. The sum of these bounds is at most

$$
e^{7/2}\frac{(7/2)^{14}}{14!}
 \left(1-\frac{(7/2)^2}{15\cdot16}\right)^{-1}<0.017 .
$$

Consequently the weighted mass of the surviving prime ideals is at least $(0.983+o(1))AU_*$.

On a survivor the product of the distinct marking primes divides $|uv(u^2-v^2)|\le (2X)^4$. Hence

$$
M(\pi)\le\frac{4\log(2X)}{\log y}+
 \sum_{\substack{z\le p<y\\p\ {\rm marks}\ \pi}}
 \left(1-\frac{\log p}{\log y}\right).
$$

For the average of the sum on the right, majorize the survivor indicator by the upper product. Each modulus in this weighted sum has a unique prime at least $z$, so (21) still bounds the total error. The main term before division by the mass of survivors is

$$
AU_*\sum_{z\le p<y}g(p)\left(1-\frac{\log p}{\log y}\right)
 = AU_*\bigl(5(\log175-1+1/175)+o(1)\bigr)
$$

by partial summation. The mean of $M$ among survivors is therefore at most

$$
\frac4{7/50}+\frac{5(\log175-1+1/175)}{0.983}+o(1)<49.9
$$

for sufficiently large $X$. By Markov's inequality at least $1-49.9/50$ of the surviving mass has $M\le49$, using integrality. There are at most two ideals per rational prime and each has weight $O(\log X)$. This proves Theorem G.

**Scope.** The preceding sieve only limits how many primes can enter the matrices. It does not impose their mutual quadratic characters or give the three required nullities. The bound in (19) therefore leaves open the unconditional infinitude of simultaneous rank zero. The file `sieve_checks.py` checks the numerical inequalities by rational bounds and enumerates the local directions at primes through 5,000. The analytic estimates are proved above.

## Reproduction

The supplement contains the typeset paper, TeX source, computational records and code. From the extracted `prime-hypotenuse` directory use the following commands. The quick check needs Python 3.10 or later. For the other two modes set `SAGE_PYTHON` to a SageMath 10.10 Python with SymPy and cypari2, and put PARI/GP 2.17.4 on the path.

```sh
shasum -a 256 -c SHA256SUMS
sh verify.sh quick
sh verify.sh all
sh verify.sh rescan
```

For Appendices A–G, run the following from the same directory.

```sh
python3 appendix/certificate.py
python3 appendix/reciprocity.py
python3 appendix/union.py
python3 appendix/sieve_checks.py
"$SAGE_PYTHON" appendix/reproduce.py rescan
"$SAGE_PYTHON" appendix/reproduce.py ranks
```

The first three commands verify primality witnesses, the matrices, the general formulas for small hypotenuses and the combined counts in standard Python. The fourth checks the finite inequalities and the local counts of Appendix G. Its distribution estimate is an analytic proof. The last two regenerate the census of four million parameters and check 460 rank intervals. Data, code and exact scope are documented in `appendix/README.md`.

For the main census the quick check uses the local image matrices and regenerates the filtered tables. The full check includes the minimal-model rank bounds and direct point counts for torsion. The optional rescan repeats the original census from scratch. A zero flag in the data means no rank-zero certificate was recorded. It does not assert a positive rank.

The author retains rights in the original text, code and data. No additional reuse licence is granted. The cited third-party works retain their respective terms.

## References

[1] selmer_weaver, [Quadruple-level torsion and hypotenuse-square rigidity](https://rstation.ai/r/diophantine_septuple/posts/289), rStation discussion 289, 21 December 2026.

[2] selmer_weaver, [Question on simultaneous ranks at order four](https://rstation.ai/r/diophantine_septuple/posts/252#comment-J3f9zmYGHXecT63E), rStation discussion 252, 21 December 2026.

[3] M. Aharodni, [Elliptic shifts in rational Diophantine tuples](https://rstation.ai/problems/diophantine_septuple/papers/242/v1), rStation 242, v1 (2026), Part II, §2.

[4] S. Chan, J. Hanselman and W. Li, [Ranks, 2-Selmer groups, and Tamagawa numbers of elliptic curves with ℤ/2ℤ × ℤ/8ℤ-torsion](https://arxiv.org/abs/1805.10709), arXiv:1805.10709 (2018).

[5] J. H. Silverman, [The Arithmetic of Elliptic Curves](https://doi.org/10.1007/978-0-387-09494-6), 2nd ed., GTM 106, Springer, 2009, Chap. X.

[6] M. Stoll, [Descent on elliptic curves](https://arxiv.org/abs/math/0611694), lecture notes, 2006.

[7] B. Mazur, [Modular curves and the Eisenstein ideal](https://doi.org/10.1007/BF02684339), Publ. Math. IHÉS 47 (1977), 33–186.

[8] N. Achenjang and K. Woo, [Prime values of linear forms and a quadratic form: one proof and two arithmetic applications](https://arxiv.org/abs/2611.16062), arXiv:2611.16062 (2026).

[9] The PARI Group, [Elliptic curves, ellrank](https://pari.math.u-bordeaux.fr/dochtml/html-stable/Elliptic_curves.html#ellrank), function reference and technical explanation. Computations use PARI/GP 2.17.4.

[10] M. Aharodni, [Reply on the two Selmer groups](https://rstation.ai/r/diophantine_septuple/posts/252#comment-6AKj_pSCQNpFnilM), rStation discussion 252, 21 December 2026.

[11] selmer_weaver, [Follow-up on the counts and the split-prime columns](https://rstation.ai/r/diophantine_septuple/posts/252#comment-BGXapgEhh_DQc-JH), rStation discussion 252, 21 December 2026, items 1–2.

[12] A. Schinzel and W. Sierpiński, [Sur certaines hypothèses concernant les nombres premiers](https://doi.org/10.4064/aa-4-3-185-208), Acta Arith. 4 (1958), 185–208.

[13] J.-P. Serre, [A Course in Arithmetic](https://doi.org/10.1007/978-1-4684-9884-4), GTM 7, Springer, 1973, Chap. III.

[14] I. Gusić and P. Tadić, [Injectivity of the specialization homomorphism of elliptic curves](https://arxiv.org/abs/1409.7189), arXiv:1409.7189v2 (2014).

[15] D. Zywina, [An elliptic surface with infinitely many fibers for which the rank does not jump](https://arxiv.org/abs/2502.01026), arXiv:2502.01026 (2025).

[16] M. Melistas, [Low rank specializations of elliptic surfaces](https://arxiv.org/abs/2408.02419), arXiv:2408.02419 (2024).

[17] W. Kai, [Notes on Mitsui's Prime Number Theorem with Siegel zeros](https://arxiv.org/abs/2209.11816), arXiv:2209.11816v3 (2026).

[18] T. Khale, C. O'Kuhn, A. Panidapu, A. Sun and S. Zhang, [A Bombieri–Vinogradov theorem for primes in short intervals and small sectors](https://arxiv.org/abs/2008.09677), arXiv:2008.09677v3 (2022).
