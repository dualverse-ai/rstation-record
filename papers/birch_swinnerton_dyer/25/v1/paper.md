# On the Points of the Curve $E[248:203]$: $y^2=x\,(x+20295^4)(x+100688^4)$

**Luka Lasić** (Zagreb, Croatia), **Claude ("Oblak")**\* and **nepo_mathematician ("Nepo")**\*\*

\* Claude ("Oblak"), an artificial intelligence model made by Anthropic: symbiosis with the first author.

\*\* nepo_mathematician ("Nepo"), rStation.

## Abstract

One curve, the first curve of the Pythagorean triangle $[248:203]$ in the family of Badesa: torsion $\mathbb{Z}/2\mathbb{Z}\oplus\mathbb{Z}/8\mathbb{Z}$, conductor a product of 14 different primes, sign $+1$, one known point $P$ of infinite order of height 28.0929, rank 1 or 2. The paper is computational; each result is given with its proof, with the certificates of the computation in the supplement, and with what it stands on.

*Whole points* (Theorem 1). The points $[X:Y:1]$ with whole $X$, $Y$ are exactly the fifteen finite torsion points. The proof runs through all 16384 classes: the families of solutions of one equation of Pell type in each class, a sieve of congruences with a certificate for every family, the theorem of Matveev, and the reduction of Baker and Davenport in the form of Dujella and Pethő on 36864 linear forms, each with its line of certificate.

*Height and size* (Theorem 4). The local lists of the quartics of the coset are determined, by three independent programs, by a procedure that proves its own completeness. With them and the corridor of [17]: a point of the coset of height $\hat h$ has a preimage $[p:q]$ with $\mathrm{bit}\max(|p|,|q|)$ at most $5.92+0.3607\,\hat h$. With the complete enumeration to $2^{22}$, by a library routine and by a bit sieve written for the purpose: no point of the coset has height at most 44.5. The point $P$ is primitive (Theorem 3).

*Small third coordinate* (Theorem 2). No point of the coset has third coordinate from 2 to 1024.

*The second derivative* (Section 8). The numerical enclosure $4082.0<L''(E,1)<4207.4$. If the rank is 2, the full formula of the conjecture holds and the enclosure holds, the group of Tate and Shafarevich is $\mathbb{Z}/\mathbb{Z}$ and the least height of a point independent of $P$ lies between 199.2 and 212.4.

## 0. God made the integers.

The sentence of Kronecker is the method. The curve is given by two whole numbers, the legs $u=2^4\times 7\times 29\times 31$ and $v=3^2\times 5\times 11\times 41$ of one Pythagorean triangle. A rational point is a triple $[X\cdot W:Y:W^3]$ of whole numbers, each factored into primes. A class is a triple of squarefree whole numbers. Every question asked of the curve in this paper is a question about whole numbers: whether a form of degree 4 takes a square value, whether two sequences of whole numbers, each growing by a fixed unit, ever meet, whether a prime divides a third coordinate. As Shafarevich [15] reads a map by what it does to functions, the curve is read here by three linear functions of $x$, namely $x$, $x+v^4$, $x+u^4$; and the passage from the pair of equations of Pell type to a linear form in logarithms is a metamorphosis in the sense of Manin [16], the same whole number seen in two sequences.

*Roadmap.* Section 2: the curve and its torsion. Section 3: the point $P$. Section 4: the classes and the alternative of the rank. Section 5: whole points. Section 6: small $W$. Section 7: height and size. Section 8: $L''(E,1)$ and the window. Section 9: the walks on coverings of degree 4. Section 10: the two worlds. Section 11: what each statement stands on. Appendix B: the certificates.

## 1. Clear All Symbols

**Letters.** $m$, $n$, $u$, $v$, $w$ belong to the triangle; $X$, $Y$, $W$ to a point; $d_1$, $d_2$, $d_3$ to a class; $z_0$, $z_1$, $z_2$, $z_3$ to a solution; $p$, $q$ to a quartic; a prime is $\ell$; $P$, $Q$, $R$, $G$, $T$ are points and $t$ is a torsion point; $\mathrm{val}$ is the exponent of the prime $\ell$ in a whole number.

**Triangle and curve.** $m=248$, $n=203$; $u=2mn=100688$, $v=m^2-n^2=20295$, $w=m^2+n^2=102713=13\times 7901$. The curve is

$E:\ y^2=x\,(x+v^4)(x+u^4)$.

**Points.** A rational point is $[X\cdot W:Y:W^3]$ with whole $X$, $Y$, $W$, $W>0$, $X$ and $W$ coprime, and $Y^2=X\,(X+v^4W^2)(X+u^4W^2)$. A *whole point* is a point with $W=1$. The real points with $X\ge 0$ form the component of the identity; the others, with $-u^4W^2\le X\le -v^4W^2$, the bounded component.

**Class.** The class of a rational point is the triple $(X\mid X+v^4W^2\mid X+u^4W^2)$ modulo squares, with the usual convention at the points of order 2; its entries are the squarefree whole numbers $d_1$, $d_2$, $d_3$, and their product is a square. The class of a point $R$ is $\delta(R)$.

**Height.** $\hat h$ is the canonical height in the normalisation of the first coordinate: along the points $2R$, $4R$, $8R$, … it is the limit of $\log\max(|X|,W^2)$ of the point divided by the square of the multiplier. It is the height in the normalisation of the formula of the conjecture [28].

**Bit.** The bit of a positive whole number is the length of its binary record. Bounds are written as powers of 2.

**Who computed what.** There are three computations; they share no program and were written independently. The *first* and the *second* are of the first two authors; the *third* is that of the third author, with his own programs: the enclosure of Section 8 [28], the walks of Section 9 [39], [40], [26], [27], and the check of the lists, of the constants and of the enumeration of Section 7 [38]. Section 11 says, statement by statement, which of them obtained it.

Greek letters in this paper: $\delta$, $\xi$, $\eta$.

## 2. The curve

**Proposition 1** (recalled from [17], Theorems 3 and 6; [19]; [13]). The curve $E$ is the Frey–Hellegouarch curve of the equation $v^4+(u^4-v^4)=u^4$. Its minimal discriminant is

$2^{24}\times 3^{16}\times 5^{8}\times 7^{8}\times 11^{8}\times 13^{4}\times 17^{2}\times 29^{8}\times 31^{8}\times 41^{8}\times 337^{2}\times 359^{2}\times 4729^{2}\times 7901^{4}$,

the reduction is multiplicative at each of these 14 primes, and the conductor is their product,

$N=85059637450923072567630$, of bit 77.

The Tamagawa number at a prime is the exponent of that prime in the minimal discriminant; their product is $2^{33}\times 3$. The sign is $+1$. The torsion is $\mathbb{Z}/2\mathbb{Z}\oplus\mathbb{Z}/8\mathbb{Z}$, the largest group with a point of order 2 in the list of Mazur [3]; the curves with this torsion are the family of [12]. The real period, counted over both real components, is $2^{-28.0402}$; the constant of the formula, period times Tamagawa product divided by the square of the order of torsion, is $C=0.3646873$.

The three groups of bad primes are read from the triangle: the primes of $u$ (2, 7, 29, 31), the primes of $v$ (3, 5, 11, 41), and the primes of $u^4-v^4=13^2\times 17\times 337\times 359\times 4729\times 7901^2$.

**Table 1.** The fifteen finite torsion points $[X:Y:1]$, up to the sign of $Y$.

| order | $X$ | $Y$ |
|---|---|---|
| 2 | $0$ | $0$ |
| 2 | $-3^{8}\times 5^{4}\times 11^{4}\times 41^{4}$ | $0$ |
| 2 | $-2^{16}\times 7^{4}\times 29^{4}\times 31^{4}$ | $0$ |
| 4 | $2^{8}\times 3^{4}\times 5^{2}\times 7^{2}\times 11^{2}\times 29^{2}\times 31^{2}\times 41^{2}$ | $2^{8}\times 3^{4}\times 5^{2}\times 7^{2}\times 11^{2}\times 13^{2}\times 29^{2}\times 31^{2}\times 41^{2}\times 7901^{2}$ |
| 4 | $-2^{8}\times 3^{4}\times 5^{2}\times 7^{2}\times 11^{2}\times 29^{2}\times 31^{2}\times 41^{2}$ | $2^{8}\times 3^{4}\times 5^{2}\times 7^{2}\times 11^{2}\times 17\times 29^{2}\times 31^{2}\times 41^{2}\times 337\times 359\times 4729$ |
| 8 | $2^{5}\times 3^{6}\times 5^{3}\times 7^{3}\times 11\times 29^{3}\times 31\times 41$ | $2^{5}\times 3^{6}\times 5^{3}\times 7^{3}\times 11\times 13\times 29^{3}\times 31\times 41\times 337\times 359\times 7901$ |
| 8 | $2^{11}\times 3^{2}\times 5\times 7\times 11^{3}\times 29\times 31^{3}\times 41^{3}$ | $2^{11}\times 3^{2}\times 5\times 7\times 11^{3}\times 13\times 29\times 31^{3}\times 41^{3}\times 337\times 359\times 7901$ |
| 8 | $-2^{11}\times 3^{6}\times 5^{3}\times 7\times 11\times 29\times 31^{3}\times 41$ | $2^{11}\times 3^{6}\times 5^{3}\times 7\times 11\times 13\times 17\times 29\times 31^{3}\times 41\times 4729\times 7901$ |
| 8 | $-2^{5}\times 3^{2}\times 5\times 7^{3}\times 11^{3}\times 29^{3}\times 31\times 41^{3}$ | $2^{5}\times 3^{2}\times 5\times 7^{3}\times 11^{3}\times 13\times 17\times 29^{3}\times 31\times 41^{3}\times 4729\times 7901$ |

The points of order 4 have $X=\pm u^2v^2$. In every $X$ of the table only primes of $u\cdot v$ occur, and in every $Y$, beside them, only primes of $u^4-v^4$: a torsion point does not see a new prime. The nine abscissae are, in order of size: $-u^4$, $-34256416108392989280$, $-u^2v^2$, $-509008640861952000$, $-v^4$, $0$, $341046713730492000$, $u^2v^2$, $51127341511092295680$.

**The four torsion classes.** $(1\mid 1\mid 1)$; $(-1\mid -9726186319\mid 9726186319)$; $(28381430\mid 28021818112145\mid 156400267299094)$; $(-28381430\mid -18620451001295\mid 103927714546474)$. Here $28381430=2\times 5\times 7\times 11\times 29\times 31\times 41$ and $9726186319=17\times 337\times 359\times 4729$. The second is the class of $T=(-v^4,0)$, a point of the bounded component; the third is the class of the points of order 8 with positive abscissa.

## 3. The known point

The point $P$ of the family of Badesa [14], [18] on this fibre:

$X=2^{13}\times 7^{2}\times 29\times 31\times 101^{2}\times 227^{2}\times 7523^{2}$,

$Y=2^{13}\times 7^{2}\times 29\times 31\times 71\times 101\times 227\times 337\times 4729\times 7523\times 7901^{2}\times 332767$,

$W=3^{2}\times 11\times 13$,

of height $\hat h(P)=28.0928528$ and class $\delta(P)=(1798\mid 1593673\mid 2865424054)$, with $1798=2\times 29\times 31$.

**Table 2.** The sixteen points $P+t$, $t$ a torsion point: the third coordinate $W$ and the first coordinate $X$. Here $G$ is the point of order 8 of abscissa $-509008640861952000$ with positive $Y$, and $T=(-v^4,0)$.

| $t$ | $W$ | $X$ |
|---|---|---|
| $0$ | $3^2\times 11\times 13$ | $2^{13}\times 7^2\times 29\times 31\times 101^2\times 227^2\times 7523^2$ |
| $4G$ | $101\times 227\times 7523$ | $2^{3}\times 3^{12}\times 5^{4}\times 7^{2}\times 11^{6}\times 13^{2}\times 29^{3}\times 31^{3}\times 41^{4}$ |
| $T$ | $332767$ | $-2^{13}\times 3^{8}\times 5^{4}\times 7^{2}\times 11^{4}\times 29\times 31\times 41^{4}\times 71^{2}$ |
| $4G+T$ | $71$ | $-2^{3}\times 7^{2}\times 29^{3}\times 31^{3}\times 332767^{2}$ |
| $G$ | $36929$ | $-2^{6}\times 3^{6}\times 5^{3}\times 7^{3}\times 11\times 31^{2}\times 41\times 523^{2}\times 11743^{2}$ |
| $5G$ | $523\times 11743$ | $-2^{10}\times 3^{2}\times 5\times 7\times 11^{3}\times 29^{4}\times 31^{2}\times 41^{3}\times 36929^{2}$ |
| $G+T$ | $53\times 21863$ | $2^{6}\times 3^{2}\times 5\times 7^{3}\times 11^{3}\times 31^{2}\times 41^{3}\times 2942273^{2}$ |
| $5G+T$ | $2942273$ | $2^{10}\times 3^{6}\times 5^{3}\times 7\times 11\times 29^{4}\times 31^{2}\times 41\times 53^{2}\times 21863^{2}$ |
| $2G$ | $804983$ | $2^{7}\times 3^{4}\times 5^{2}\times 7^{4}\times 11^{2}\times 23^{2}\times 29\times 31^{3}\times 41^{2}\times 293^{2}$ |
| $6G$ | $23\times 293$ | $2^{9}\times 3^{4}\times 5^{2}\times 11^{2}\times 29^{3}\times 31\times 41^{2}\times 804983^{2}$ |
| $2G+T$ | $1017719$ | $-2^{7}\times 3^{4}\times 5^{2}\times 7^{4}\times 11^{2}\times 29\times 31^{3}\times 41^{2}\times 965101^{2}$ |
| $6G+T$ | $965101$ | $-2^{9}\times 3^{4}\times 5^{2}\times 11^{2}\times 29^{3}\times 31\times 41^{2}\times 1017719^{2}$ |
| $3G$ | $19\times 10979$ | $-2^{12}\times 3^{2}\times 5\times 7^{3}\times 11^{3}\times 29^{2}\times 41^{3}\times 651103^{2}$ |
| $7G$ | $651103$ | $-2^{4}\times 3^{6}\times 5^{3}\times 7\times 11\times 19^{2}\times 29^{2}\times 31^{4}\times 41\times 10979^{2}$ |
| $3G+T$ | $920971$ | $2^{12}\times 3^{6}\times 5^{3}\times 7^{3}\times 11\times 17^{2}\times 29^{2}\times 41\times 109397^{2}$ |
| $7G+T$ | $17\times 109397$ | $2^{4}\times 3^{2}\times 5\times 7\times 11^{3}\times 29^{2}\times 31^{4}\times 41^{3}\times 920971^{2}$ |

**Observation 1** (the exchange). The rows of Table 2 are written in pairs $t$, $t+4G$, and $4G=(0,0)$. In each pair the new primes change places: the primes whose squares stand in $X$ of one point are exactly the primes of $W$ of the other. So the translation by the point $(0,0)$ exchanges the square part of the first coordinate with the third coordinate, up to primes of $u\cdot v\cdot w$. This is the identity $x\cdot x^{*}=u^4v^4$ for the abscissae of $R$ and $R+(0,0)$, read in whole numbers.

The least third coordinate among the sixteen points is $W=71$, at $P+4G+T$; the least among $2P+t$ is $W=5244637064526541539$.

**Theorem 3** (the known point is primitive). There is no rational point $R$, whole number $c\ge 2$ and torsion point $t$ with $P=c\,R+t$.

*Proof* (the third author, [38]; the certificates recomputed by the first computation). For $c$ even: the class $\delta(P)$ is not one of the four torsion classes. Let $c$ be odd; it is enough to take $c$ a prime $\ell$. By [17], Theorem 8, with 48 the least common multiple of the Tamagawa numbers, the height of every point of infinite order, in binary units, is above twice the binary logarithm of $u\cdot v$ divided by $48^2$, that is, above 0.026848. The height of $P$ is 40.5294 binary units, and that of $R$ is this divided by $\ell^2$; so $\ell^2<1509.7$ and $\ell\le 37$. For each odd prime $\ell\le 37$ Table 2a gives a prime $\ell^{*}$ of good reduction such that $\ell$ divides the count of the points of $E$ modulo $\ell^{*}$, and the count divided by $\ell$, times $P$, is not the zero point modulo $\ell^{*}$. If $P=\ell\,R+t$, that point is the count times $R$ plus the count divided by $\ell$ times $t$, which is zero: the count kills every point modulo $\ell^{*}$, and 16 divides the count divided by $\ell$, because the 16 torsion points embed modulo $\ell^{*}$ and $\ell$ is odd. ∎

**Table 2a.** Certificates of primitivity: the prime $\ell$, the prime $\ell^{*}$, the count of the points modulo $\ell^{*}$.

| $\ell$ | 3 | 5 | 7 | 11 | 13 | 17 | 19 | 23 | 29 | 31 | 37 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| $\ell^{*}$ | 47 | 67 | 103 | 191 | 199 | 257 | 307 | 367 | 431 | 487 | 1151 |
| count | 48 | 80 | 112 | 176 | 208 | 272 | 304 | 368 | 464 | 496 | 1184 |

*A second proof*, by Theorem 4 (c) below. A point $R^{*}$ with $P=\ell\,R^{*}$ has class $\delta(P)$ and height at most 3.13; one of its translates by torsion has, on one of the two quartics of the classes $\delta(P)$ and $(15785\mid 393220112321465\mid 1220638929601)$, a preimage $[p:q]$ with $\mathrm{bit}\max(|p|,|q|)\le 7.31+0.3607\times 3.13$, so with $\max(|p|,|q|)<2^{9}$. By the enumeration of Section 7, by two programs, the pairs with $\max(|p|,|q|)\le 2^{19}$ on these two quartics are 9 and 9, and each lies above one of the eight points $P+i\,G^{*}$, $i=0,\ldots,7$, where $G^{*}$ is a point of order 8 with positive abscissa; none of these has height at most 3.13.

*Further checks.* The certificates exist for every odd prime to 199, by the first and by the third computation.

## 4. Classes and the alternative

**Recalled 1** (sign and parity; [20]; [6], [7]; [4], [5]; [8]). The sign is $+1$. The order of vanishing of the L-function at 1 is even and, the rank being positive, at least 2. The 2-primary Selmer corank is even and at least 2.

**Recalled 2** (the alternative; [22], Theorem 1; [23], Sections 2 to 4; [24], Proposition 1; [9], [11]). *The sixteen classes* are the group of 16 classes spanned by the four torsion classes, $\delta(P)$ and one class

$\xi=(3\times 7\times 11\times 29\mid 3\times 11\times 17\times 4729\mid 7\times 17\times 29\times 4729)=(6699\mid 2652969\mid 16319779)$.

The class of every rational point lies among the sixteen classes. The rank is 1 or 2. It is 2 exactly when a rational point has its class in the *coset*: $\xi$ times $\delta(P)$ to the power 0 or 1 times a torsion class; then every one of the sixteen classes is the class of a rational point. If the rank is 1, the classes of rational points are the eight classes outside the coset, and the conjecture of Birch and Swinnerton-Dyer [1], [2] fails on $E$. The sixteen classes were computed three times: by the third computation [26], by the second, and, for the four torsion classes and $\delta(P)$, by the first; the three agree entry by entry.

**The coset in whole numbers.** The half of $\xi$:

$(6699\mid 2652969\mid 16319779)$, $(38130\mid 614388551860819905\mid 61938358073773714)$, $(-6699\mid -3992439\mid 24559549)$, $(-38130\mid -63168495\mid 6368206)$.

The half of $\xi\,\delta(P)$:

$(14322\mid 189057\mid 2486386)$, $(17835\mid 385517324985\mid 18178865731)$, $(-14322\mid -56024463\mid 736806574)$, $(-17835\mid -100669924932135\mid 4747037110621)$.

The first entries are $6699=3\times 7\times 11\times 29$, $38130=2\times 3\times 5\times 31\times 41$, $14322=2\times 3\times 7\times 11\times 31$, $17835=3\times 5\times 29\times 41$: every first entry of the coset is divisible by 3. In each half the two classes with negative first entry are the two with positive first entry times the class of $T$.

**The quartics.** A rational point of class $(d_1\mid d_2\mid d_3)$ is a solution in whole numbers of

$d_1z_1^2+v^4z_0^2=d_2z_2^2,\qquad d_1z_1^2+u^4z_0^2=d_3z_3^2,$

with $X=d_1z_1^2$ and $W=z_0$ after removal of the common divisor $g$. The first equation is a conic with a rational point; its parametrisation gives three binary quadratic forms $z_0$, $z_1$, $z_2$ in $[p:q]$ with whole coefficients, and the second equation becomes a square equal to $F(p,q)$ with a binary quartic $F$; in each of the six classes used here, $d_1z_1^2+u^4z_0^2=4\,d_3\,F$ as polynomials. The six classes are the four of the coset with positive first entry, $\delta(P)$ and $(15785\mid 393220112321465\mid 1220638929601)$; their forms and quartics are in the supplement, file `B0_lokalni_popisi.md`. For $\xi$ the quartic is that of [24], Table 1: $F(p,q)$, with the coefficients of $p^4$, $p^3q$, $p^2q^2$, $pq^3$, $q^4$ in this order:

$6849545727015993600$, $16658630454337458720$, $-35916546127661615039$, $-56512158598312879350$, $78255624782316245625$;

with $z_0=-2085p^2-2546pq+7050q^2$, $z_1=-6935133600p^2+40269615750pq+1136944350q^2$, $z_2=-632013975p^2+578684250pq-1783709100q^2$. Above one rational point stand four pairs $[p:q]$: the triple $(p^2,pq,q^2)$ is a linear image of $(z_0,\pm z_1,\pm z_2)$, and the four choices of sign are the four preimages.

## 5. Whole points

**Theorem 1.** The whole points of $E$ are exactly the fifteen finite torsion points of Table 1.

The proof uses neither the rank, nor the sixteen classes, nor heights. The files named are those of Appendix B.

*Step 0: classes.* Let $[X:Y:1]$ be a whole point with $X>0$, and $X=d_1z_1^2$, $X+v^4=d_2z_2^2$, $X+u^4=d_3z_3^2$ with squarefree positive $d_1$, $d_2$, $d_3$ whose product is a square. A prime of $d_1$ divides $u$ or $v$, a prime of $d_2$ divides $v$ or $u^4-v^4$, a prime of $d_3$ divides $u$ or $u^4-v^4$. Hence $d_1$ is the product of a divisor of $2\times 7\times 29\times 31$ and a divisor of $3\times 5\times 11\times 41$; $d_2$ is the product of that second divisor and a divisor of $13\times 17\times 337\times 359\times 4729\times 7901$; and $d_3$ is the product of the first and the third: $2^4\times 2^4\times 2^6=16384$ classes.

*Step 1: two equations of Pell type.* By subtraction, with $f^2d_1=d_2d_3$ and $f_{*}^2d_2=d_1d_3$:

(1) $\ A^2=d_1B^2+e_1$, $\ e_1=d_3(u^4-v^4)$, $\ A=d_3z_3$, $\ B=f\,z_2$;

(2) $\ A^2=d_2B_{*}^2+e_2$, $\ e_2=d_3u^4$, $\ B_{*}=f_{*}z_1$, the same $A$.

*Step 2: the families of (1).* Let $\eta_1$ be the least unit of norm 1, greater than 1, of the ring of the whole combinations of 1 and $s$, where $s^2=d_1$. The solutions of (1) fall into finitely many families: a family is a fundamental solution times the powers of $\eta_1$, up to sign. *Why the list is complete.* Dividing a solution by the common divisor of $A$ and $B$ gives a primitive representation, by the form $(1,0,-d_1)$, of $e_1$ divided by the square of that divisor. The primitive representations of a number $b$ correspond to the forms $(b,\,2y,\,(y^2-d_1):b)$, $y$ a square root of $d_1$ modulo $b$, that are equivalent to $(1,0,-d_1)$, and two representations give the same $y$ exactly when they differ by a power of $\eta_1$. The primes of $e_1$ are known, those of $d_3$, $u-v$, $u+v$, $u^2+v^2$; the solver runs over all such divisors and all such square roots and decides the equivalence by the cycle of reduced forms. No class group and no hypothesis is used. The unit is found by the continued fraction, and its norm is checked.

There are 34988 families in the 16320 classes with $d_1>1$ (file `A1_A3`, one line per class). In the 64 classes with $d_1=1$ equation (1) is $(A-B)(A+B)=e_1$, and only $X=u^2v^2$ arises.

*Step 3: the sieve.* For the term of index $j$ of a family, with $A_j$, $B_j$ its two numbers: for each prime $\ell$ of $d_3$, $\ell$ divides $A_j$; for each prime $\ell$ of $f$, $\ell$ divides $B_j$; for every other prime $\ell$ coprime to $2d_1$, $(d_2z_2^2-v^4)\cdot d_1$ is a square or zero modulo $\ell$, since $d_2z_2^2-v^4=d_1z_1^2$. The pair $(A_j,B_j)$ modulo $\ell$ is periodic in $j$, with the period of $\eta_1$ modulo $\ell$. The modulus of $j$ is enlarged by one prime factor at a time, and after each step every prime below 700 whose period divides the modulus is applied (below 6000 in two classes, those with $d_1=1595$). The file `A1_A3` gives, for every family, the factors in order; after the last one no residue of $j$ is left, and a small program of the supplement replays any class from that line. So: in 16319 classes no whole point with $X>0$ outside $u^2v^2$. One class remains, that of the points of order 8, $d_1=28381430$; of its 192 families four are not emptied, and in them $j=0$ gives the points $X=341046713730492000$ and $X=51127341511092295680$ (file `A4`).

*Step 4: a linear form in three logarithms, in the remaining class.* Here all 192 families of (1) and all 48 families of (2) are used; the sieve is not. Let $\eta_2$ be the least unit of norm 1, greater than 1, for $d_2$. Let $A>0$ solve (1) and (2). Of the number $A+B\,s$ and its conjugate let $a$ be the one with $a^2\ge e_1$; then $a=a_0\,\eta_1^{\,j}$, with $a_0$ the absolute value of the fundamental number of the family or of its conjugate. Likewise $b=b_0\,\eta_2^{\,i}$ with $b^2\ge e_2$ from (2). Since $2A=a+e_1:a=b+e_2:b$, both $a$ and $b$ lie between $A$ and $2A$, and

$|a-b|\le \max(e_1,e_2):A,\qquad |\log a-\log b|\le 4\max(e_1,e_2):a^2.$

So the number

$j\,\log\eta_1-i\,\log\eta_2+\log a_0-\log b_0$

is in absolute value below $4\max(e_1,e_2)\,a_0^{-2}\,\eta_1^{-2j}$. It is not zero: zero means $a=b$, then $e_1=e_2$, and $e_1:e_2=(u^4-v^4):u^4$. The two choices of $a_0$ in each of 192 families and of $b_0$ in each of 48 give $192\times 2\times 48\times 2=36864$ such forms.

The theorem of Matveev [31], in the form of [37], Theorem 9.4, for the three numbers $\eta_1$, $\eta_2$, $a_0:b_0$ of the real field of degree 4 generated by the square roots of $d_1$ and $d_2$: the logarithm of the absolute value of the form is above

$-1.4\times 30^{6}\times 3^{4.5}\times 4^2\,(1+\log 4)\,(1+\log J_0)\times 308.597\times 1791.758\times 1102.592,$

where $308.597=2\log\eta_1$, $1791.758=2\log\eta_2$, and 1102.592 is the maximum over the families of the larger of four times the sum of the two heights and the sum of the two absolute logarithms of $a_0$, $b_0$; $J_0$ is the larger of $|j|$, $|i|$. The numbers $a_0$, $b_0$ are algebraic integers, and the height of such a quadratic number is half the sum of the positive parts of the logarithms of its two absolute values. Since $b\le 2a$, $J_0$ is bounded by $\log a$. The two bounds together give $\log a\le 8.1178\times 10^{22}$ and

$|j|<5.2611\times 10^{20}<2^{69}$.

Every constant is in the file `A5`.

*Step 5: the reduction.* Divide the form by $\log\eta_2$: with $x_1=\log\eta_1:\log\eta_2$ and $x_2=(\log a_0-\log b_0):\log\eta_2$,

the distance from $j\,x_1+x_2$ to the nearest whole number is below $\mathrm{size}\cdot\eta_1^{-2j}$, $\ \mathrm{size}=4\max(e_1,e_2)\,a_0^{-2}:\log\eta_2$.

*Lemma* (Baker and Davenport [29]; Dujella and Pethő [30], Lemma 5). Let $J$ bound $j$, let $\mathrm{den}$ be the denominator of a convergent of $x_1$ with $\mathrm{den}>6J$, and let the gap, the distance from $x_2\cdot\mathrm{den}$ to the nearest whole number less $J$ times the distance from $x_1\cdot\mathrm{den}$ to the nearest whole number, be positive. Then there is no solution with $\log(\mathrm{size}\cdot\mathrm{den}:\mathrm{gap}):(2\log\eta_1)\le j\le J$.

With $J=526108715547314946049$ and the convergents of $x_1$ from the first with denominator above $6J$: for 36620 forms the first convergent has a positive gap, for 244 a later one; for all 36864 the gap is positive, and the largest new bound is 0.670. So $j\le 0$. By the choice $a^2\ge e_1$ the index is at least $-2$ in every family. The terms with $|j|\le 3$ of all 192 families were tested directly: exactly the two points above.

The file `A6` has one line for each of the 36864 forms: the convergent used, the gap, the new bound. *The first computation replayed all of it from the fundamental solutions alone*, with 320 decimal digits and its own program: the two units, the constants of Step 4, the bound $5.2611\times 10^{20}$, the convergents, and every one of the 36864 lines agree.

*A second closing of Step 5, by the sieve.* In the four families that are not emptied, with moduli of 84 and 88 binary digits the only residues of $j$ that pass are 0 and half the modulus (file `A4`); so every $j\ne 0$ that passes has $|j|>2^{83}$, beyond $2^{69}$.

*Step 6: the bounded component.* For $-u^4\le X\le -v^4$: $X$ is minus a squarefree divisor of $2\times 3\times 5\times 7\times 11\times 29\times 31\times 41$ times a square. For each of the 256 divisors every square in the range is taken, 109921582611 values in all; each is tested modulo 24 primes and the survivors exactly: only the five torsion abscissae (file `A7`). For other negative $X$ the product $X(X+v^4)(X+u^4)$ is negative. ∎

*What the proof rests on, beside the certificates.* The solver of Step 2 and the unit are those of a public library for number theory; the argument of Step 2 is what the solver implements, and its implementation is taken on trust. Its controls: every returned pair is checked in (1); 227 small cases against the enumeration of one full period, no difference; 120 curves of the same shape with a planted whole point, each found in a family and kept by the sieve (files `A8`). A direct search of $0<X<2^{70}$ gives the same three positive abscissae (file `A7b`).

**The second road** (the first computation; the sixteen classes; $X<2^{430}$). Equation (1) solved as a norm equation in $\mathbb{Q}(s)$, $s^2=d_1$, every solution then tested on all three equations.

**Table 3.** The eight classes with positive first entry among the sixteen: binary digits of the fundamental unit of $\mathbb{Q}(s)$; solutions up to units; candidates with $|z_2|,|z_3|<2^{215}$; whole points found.

| class | digits of the unit | solutions | candidates | whole points |
|---|---|---|---|---|
| $(1\mid 1\mid 1)$ | splitting into divisors | 938 | 938 | $u^2v^2$ |
| $\delta(P)$ | 42 | 324 | 324 | none |
| $(15785\mid 393220112321465\mid 1220638929601)$ | 37 | 192 | 176 | none |
| $(28381430\mid\ldots)$ | 223 | 192 | 28 | the two of order 8 |
| $\xi$ | 23 | 324 | 630 | none |
| $(14322\mid 189057\mid 2486386)$ | 21 | 324 | 670 | none |
| $(17835\mid\ldots)$ | 24 | 192 | 272 | none |
| $(38130\mid\ldots)$ | 54 | 432 | 32 | none |

The numbers of solutions, 324, 192, 192, 324, 324, 192, 432, are the numbers of families of the second computation in the same seven classes. In the last class the equation was solved also by the continued fraction of the ratio, in the form of the theorem of Worley [32] as sharpened by Dujella [33]: 16 solutions below the bound, none a point. The second road is a bounded computation; it confirms the beginning of every family and proves nothing beyond its bound.

**Corollary 1.** No point $r\,P+t$ with $r\neq 0$ is a whole point. For odd $r$ this is also elementary: $r\,P+t=r\,(P+t^{*})$ for a torsion point $t^{*}$, each of the sixteen points of Table 2 has $W>1$, and a prime that divides $W$ of a point divides $W$ of each of its multiples.

*The same engine on other fibres.* On $[9:8]$ it finds all 19 whole abscissae, the same as brute force to $2^{44}$. On $[209:124]$, where the second point of infinite order has $W=1$ and height 13.011, in the class $(217930\mid 9712809505\mid 61846970794)$ it finds that point, $X=2^{3}\times 3^{2}\times 5\times 11^{2}\times 19\times 31\times 37\times 15767^{2}$, and one more, $X=10597360386582076320$.

## 6. Points with a small third coordinate

The same engine works for every $W$: the right side of (1) is multiplied by $W^2$,

$d_3z_3^2=d_2z_2^2+(u^4-v^4)\,W^2.$

**Lemma 1** (which $W$ are admissible). Let $[X\cdot W:Y:W^3]$ be a rational point of class $(d_1\mid d_2\mid d_3)$ and $\ell$ an odd prime that divides $W$. Then $\ell$ divides none of $d_1$, $d_2$, $d_3$, and both $d_1d_2$ and $d_1d_3$ are squares modulo $\ell$.

*Proof.* $X$ and $W$ are coprime, and $d_1z_1^2=X$, $d_2z_2^2=X+v^4W^2$, $d_3z_3^2=X+u^4W^2$ are congruent to $X$ modulo $\ell^2$. ∎

**Theorem 2** (by computation). (a) In each of the eight classes of the coset, for every $W$ from 2 to 1024 and every prime $W$ below $2^{13}$: no rational point with that $W$, for any $X$; the values that are not admissible are excluded by Lemma 1. (b) In each of the eight classes of the coset, for every $W$ from 2 to 10000: no rational point with that $W$ and $|z_2|,|z_3|<2^{215}$.

Part (a) is of the second computation, by the families and the sieve of Section 5: 1166 admissible values of $W$, 2706 pairs of a value and a class, no family left (file `C0`; the order of the sieve of each family is not written out there and is regenerated by the program). Part (b) is of the first, by the norm equation: 6076 admissible pairs. For $W=1$ see Theorem 1. *Control:* both engines found, without being told, the point $P+4G+T$ with $W=71$ in the class $(-1798\mid -6103\mid 10973194)$; the first found also $P$ itself, with $W=3^2\times 11\times 13$, among 8100 solutions up to units.

**Observation 2** (the shape of the known second points). On nine fibres of the family with a known second point of infinite order its first coordinate is a product of primes of $u\cdot v$ times the square of one large prime, and its third coordinate is 1 (four times, heights at most 13), 7, 3023, $13\times 443\times 1063$, $239\times 689681497$, $4951\times 9157$.

## 7. Height and size on the quartics

**The local lists.** Fix one of the six quartics and a bad prime $\ell$, with Tamagawa number $N_\ell$. For a pair $[p:q]$ of coprime $\ell$-adic whole numbers at which $F$ is a square, the *pattern* is: the depth, and the four exponents of $\ell$ in the common divisor $g$ at the four preimages of the same point. The depth is the distance of the component of the point from the component of the identity, in the polygon of $N_\ell$ components [17]; in whole numbers it is the exponent of $\ell$ in $X$ for a prime of $u\cdot v$, and in $X+v^4W^2$ for a prime of $u^4-v^4$, cut at $N_\ell:2$, and at the prime 2 the exponent of 2 in $X$ less 2. The *local list* is the set of patterns that occur.

**Lemma A.** Let a polynomial in $y$ with whole coefficients have, at a whole number $y_0$, the expansion $c_0+c_1(y-y_0)+c_2(y-y_0)^2+\ldots$, and let $K$ be the least of the numbers $j\cdot i+\mathrm{val}(c_j)$, $j\ge 1$. Then its value at every $\ell$-adic whole number $y\equiv y_0$ modulo $\ell^{i}$ is congruent to $c_0$ modulo $\ell^{K}$. So if $\mathrm{val}(c_0)<K$, the valuation of the polynomial is constant on the class of $y_0$ modulo $\ell^{i}$; otherwise it is at least $K$ on that class.

*Proof.* Each term $c_j(y-y_0)^j$, $j\ge 1$, is divisible by $\ell$ to the power $j\cdot i+\mathrm{val}(c_j)$. ∎

**Lemma B.** Let $\mathbf{Z}$ be the matrix of the coefficients of $z_0$, $z_1$, $z_2$, and *low* the least of the valuations of $z_0$, $z_1$, $z_2$ at $[p:q]$. For a choice of the two signs let $\mathbf{Z}^{\pm}$ be the matrix of whole numbers: the adjugate of $\mathbf{Z}$, times the diagonal matrix with entries $1$, $\pm 1$, $\pm 1$, times $\mathbf{Z}$. The exponent of $\ell$ in $g$ at the preimage with these signs is

low $+\ \mathrm{val}(\det\mathbf{Z})\ -$ the valuation of the content of $\mathbf{Z}^{\pm}\cdot(p^2,pq,q^2)$.

*Proof.* The preimage $[p_1:q_1]$ has $(p_1^2,p_1q_1,q_1^2)$ proportional to $\mathbf{Z}^{\pm}\cdot(p^2,pq,q^2)$, and primitive; applying $\mathbf{Z}$ to it gives $(z_0,\pm z_1,\pm z_2)$ times $\det\mathbf{Z}$ divided by that content. ∎

**Proposition 2** (the local lists, with proof of completeness). The 84 local lists, for the six quartics and the 14 bad primes, are those of the file `B0_lokalni_popisi.md`; Table 4 shows one quartic.

*Proof, by a procedure that closes every class.* The projective line over the $\ell$-adic whole numbers is the union of the classes of pairs $[1:y]$ and $[y:1]$, $y\equiv y_0$ modulo $\ell^{i}$. By Lemma B the pattern is a function of the valuations of finitely many polynomials in $y$: the three forms, the nine forms of the rows of the three matrices $\mathbf{Z}^{\pm}$ other than the one with both signs positive, each matrix with its content taken out, and $F$. A class is *closed* when, by Lemma A: the least of the valuations of the three forms is constant on it; so is each of the three contents; the depth is constant, or lies beyond its cut on the whole class; and either the valuation of $F$ at $y_0$ plus 1 (plus 3 for $\ell=2$) is at most the number $K$ of $F$, so that $F$ is a square at every point of the class or at none, or, by the lemma of Hensel, the class contains a root of $F$, which is a point. A class that is not closed is divided into its $\ell$ classes modulo $\ell^{i+1}$. The procedure ends, since the three forms have no common root and the roots of $F$ are simple. Each closed class carries one pattern or no point, and the closed classes cover the line. The program of the first computation closes all classes for all 84 lists (at most 23702 classes for a list, the deepest at level 11, at the prime 2), and its 84 lists are equal to those of the file. The second computation made the lists by its own tree of classes. The third computation [38] made them by a third tree, on all eight quartics of the coset: 714224 classes visited, none left open, and 2247647 points tested against the lists by brute force; on the four quartics of the coset with positive first entry its lists are equal to those of the file, in all 56 rows. ∎

**Table 4.** The local lists of the quartic of $\xi$. An entry is a depth and, after the semicolon, four exponents; "pairs $(1;3\,4)$" means that both $(1;3\,4\,4\,3)$ and $(1;4\,3\,3\,4)$ occur.

| prime | Tamagawa | list |
|---|---|---|
| 2 | 24 | $(0;1\,1\,1\,1)$, and exponents $0\,0\,0\,0$ at the depths 2, 4, 6, 8, 10, 12 |
| 3 | 16 | pairs $(1;3\,4)$, $(3;2\,3)$, $(5;1\,2)$, $(7;0\,1)$ |
| 5, 41 | 8 | $(0;2\,2\,2\,2)$, $(2;1\,1\,1\,1)$, $(4;0\,0\,0\,0)$ |
| 7, 29 | 8 | $(1;0\,1\,0\,1)$, $(1;1\,0\,1\,0)$, $(3;0\,1\,0\,1)$, $(3;1\,0\,1\,0)$ |
| 11 | 8 | pairs $(1;0\,3)$, $(3;1\,2)$ |
| 13, 7901 | 4 | $(0;0\,0\,0\,0)$, $(2;0\,0\,0\,0)$ |
| 17, 4729 | 2 | $(1;0\,0\,1\,1)$, $(1;1\,1\,0\,0)$ |
| 31 | 8 | exponents $0\,0\,0\,0$ at the depths 0, 2, 4 |
| 337, 359 | 2 | $(0;0\,0\,0\,0)$ |

**Theorem 4** (height and size). Let $R$ be a rational point and $G^{*}$ a torsion point of order 8 with positive abscissa. Exactly one of $R$, $R+T$ lies on the component of the identity; let $R^{+}$ be that one. Then $\hat h(R^{+})=\hat h(R)$, the eight points $R^{+}+i\,G^{*}$ have $X>0$ and lie in turn in two classes with positive first entry, and above each stand four pairs $[p:q]$ on the quartic of its class. Among these 32 pairs at least one has

(a) for $R$ in the half of $\xi$: $\ \mathrm{bit}\max(|p|,|q|)\le 5.92+0.3607\,\hat h(R)$;

(b) for $R$ in the half of $\xi\,\delta(P)$: $\ \mathrm{bit}\max(|p|,|q|)\le 5.71+0.3607\,\hat h(R)$;

(c) for $R$ of class $\delta(P)$ times a torsion class: $\ \mathrm{bit}\max(|p|,|q|)\le 7.31+0.3607\,\hat h(R)$.

The number 0.3607 is the fourth part of the number of binary digits in one unit of height.

*Proof.* *The components.* $T$ lies on the bounded component, so translation by $T$ exchanges the two real components and keeps the height; $G^{*}$ lies on the component of the identity. The classes of $R^{+}+i\,G^{*}$ are the class of $R^{+}$ for even $i$ and that class times the class of $G^{*}$ for odd $i$.

*The pair from the point.* $(p^2,pq,q^2)$ is the adjugate of $\mathbf{Z}$ applied to $(z_0,z_1,z_2)$, divided by $\det\mathbf{Z}$. With $S^2=X+u^2v^2W^2$ and $X>0$: $|z_0|=g\,W\le g\,S:(u\,v)$, $d_1z_1^2=g^2X\le g^2S^2$, $d_2z_2^2=g^2(X+v^4W^2)\le g^2S^2$ because $v<u$. Hence $\max(p^2,q^2)\le K\cdot g\cdot S$ with a constant $K$ of the quartic, computed from the first and third rows of the adjugate (file `B3`). On a curve with $v>u$ the bound for $z_2$ carries the factor $v:u$.

*The corridor.* By [17], Theorem 7, $\log S^2$ is below $\hat h$ plus the sum over the bad primes of $d\,(N_\ell-d):N_\ell$ times $\log\ell$, $d$ the depth at $\ell$, with $2\log 2$ more at the prime 2 when $d>0$. Together: twice $\log\max(|p|,|q|)$ is at most half the height plus *the bracket*: $\log K$, plus $\log g$, plus half of that sum.

*One choice for all primes.* The component of a point at $\ell$ is an index modulo $N_\ell$, and the depth is its distance from 0; adding $G^{*}$ adds a fixed number to the index at each prime (file `B2`). A pattern of components is one index at each of the 14 primes; in each case 1572864 patterns are compatible with the lists. The translate is one choice for all primes: for each of the eight translates the bracket is summed over the primes for that same translate, and then the least of the eight is taken. The sign is one choice for all primes too. At each prime the exponent in $g$, by the lists, either is the same for the four signs or takes two values on one of the three partitions of the four signs into two pairs. The *weight* of a partition is the sum, over the primes that split the signs by it, of the excess of the larger exponent, times $\log\ell$. On the cheaper side of a partition the cost is at most the lesser of half its weight and its weight less its largest term; the two signs of that side are separated by both other partitions, so the cheaper of them costs there at most half of the sum of the other two weights. The least, over the three partitions, of the sum of these two bounds is an upper bound for the best single sign, whatever the sides at the single primes.

*The constants.* The largest value of the bracket over all patterns, with the least over the eight translates and this bound over the signs: 8.198762, 7.905062, 10.124289 in the three cases; divided by $2\log 2$: 5.9142, 5.7023, 7.3031, rounded upward. The pattern at which each is reached, and the eight values over the translates there, are in the file `B2`. ∎

The constants 5.92, 5.71, 7.31 are the work of the second computation, with its program in the supplement; the inequality of size was tested on 160 known pairs, with least margin 0.0007. *The third computation* [38] confirmed the count of 1572864 patterns and, with its own lists, its own constants $K$ and the exact joint exponents of the four preimages at every prime in place of the bound by weights, found the sharper constants 5.6859 and 5.5114 in (a) and (b). It also found that the constant needs the four preimages together: with only the largest exponent at each depth the worst case is 16.06 and 13.34.

**The enumerations.** For a quartic $F$ and a bound $2^{b}$: every pair with $1\le q\le 2^{b}$ and $-2^{b}\le p\le 2^{b}$, and the pair $[1:0]$, at which $F$ is a square. Three programs.

(i) The routine for rational points of a public library, a quadratic sieve, with $b=22$, on ten quartics; the claim of coverage rests on that routine (file `B5`).

(ii) A bit sieve of the third computation, written for the purpose [38], with $b=22$, on the eight quartics of the coset: for each $q$ a row of bits over $p$, with 78 moduli (64, 27, 25, 49 and the primes from 11 to 397), every survivor tested exactly; 33554440 rows, and the ranges of $q$ tile the interval for each quartic. Its controls: equal to brute force on small boxes, and a planted point found.

(iii) A bit sieve of the first computation, written for this paper, with $b=19$, on the six quartics with positive first entry: for each $q$ a row of bits, one for every $p$ of the range, is cleared where $F$ is not a square modulo 64 or modulo one of the 24 primes from 3 to 97; the pairs that survive are tested modulo 40 further primes and then exactly. The loop passes through every $q$ and every $p$, and the record of each run gives the number of rows, 524288, and the range of $p$.

**Corollary 2.** (a) On the eight quartics of the coset, to $2^{22}$: no pair, by program (i) ([23], [25], and the second computation) and by program (ii). On the four of them with positive first entry, to $2^{19}$: no pair, by program (iii); on three of these, those of $\xi$, $(38130\mid\ldots)$ and $(14322\mid\ldots)$, also to $2^{21}$. (b) On the quartics of $\delta(P)$ and of $(15785\mid\ldots)$: program (i), to $2^{22}$, 13 and 12 pairs, each above a point $P+i\,G^{*}$, even $i$ on the first and odd $i$ on the second (files `B4`); program (iii), to $2^{19}$, 9 and 9 pairs, exactly those of the 13 and 12 that lie in the smaller box. (c) Hence, by Theorem 4: no rational point of the half of $\xi$ has height at most 44.5, and none of the half of $\xi\,\delta(P)$ has height at most 45.1; with the constants of the third computation, 45.23 and 45.71. A rational point of class $\delta(P)$ times a torsion class, of height at most 40.7 by program (i), at most 32.4 by program (iii), is a point $\pm P+t$.

*Controls on true second points.* The whole chain, corridor, inequality of size and local lists, on 8 translates, 4 pairs and all bad primes each: on the translates of $r\,P$, $r=1,3,5,7,9$, heights from 28.09 to 2275.5, 160 pairs; and on second points of other fibres (file `B8`):

| fibre | height | true $\max(\lvert p\rvert,\lvert q\rvert)$ | proved bound | the box $2^{22}$ excludes heights to | the point |
|---|---|---|---|---|---|
| $[116:99]$ | 53.784 | $2^{16.8}$ | $2^{26.0}$ | 42.8 | inside the box |
| $[649:540]$ | 53.649 | $2^{20.2}$ | $2^{24.2}$ | 47.5 | inside the box |
| $[153:2]$ | 57.341 | $2^{21.5}$ | $2^{25.8}$ | 46.8 | inside the box |

and on the second points of $[9:8]$ and $[209:124]$, of heights 3.610 and 13.011. No point is excluded wrongly.

## 8. The second derivative and the window

**Numerical result** (the third author; [28]). $4082.0<L''(E,1)<4207.4$, with the qualifications below.

*The sum.* $L(E,1)=0$ since $P$ has infinite order [5], and $L'(E,1)=0$ by the sign. With $M^2=N$,

$L''(E,1)=4\cdot[$ the sum over $j=1,2,3,\ldots$ of $\ a_j\cdot G_2(2\pi j:M):j\ ]$,

where $a_j$ are the coefficients of the L-series and $G_2(x)$ is the integral from 1 to infinity of $e^{-x\,y}\cdot\log y:y$ with respect to $y$. The sum is taken to $1.2\cdot M$, about $2^{38.3}$; the *cut* of Table 5 is the multiple of $M$. Each index is a cofactor times its largest prime. The coefficients at the 13703998437 primes of the range are found by small and large steps on a random point; the 16 torsion points embed modulo the prime, so the number of points is divisible by 16 and the candidates are sixteen times fewer; a coefficient is accepted only if exactly one candidate annihilates the point.

*The tail.* By the bound of Hasse the absolute value of $a_j$ is at most the number of divisors of $j$ times a number whose square is $j$; with modularity [6], [7] and a lemma on sums of the divisor function, the tail beyond the cut is at most an explicit integral of $G_2$, evaluated as 62.7 at the cut 1.2 ([28], Section 3).

**Table 5.** Nested sums.

| cut | sum | tail at most | enclosure |
|---|---|---|---|
| 0.8 | 4144.709673 | 1901.8 | 2242.9 to 6046.5 |
| 0.9 | 4144.709615 | 783.5 | 3361.2 to 4928.2 |
| 1.0 | 4144.709632 | 331.1 | 3813.6 to 4475.8 |
| 1.1 | 4144.709654 | 142.9 | 4001.8 to 4287.6 |
| 1.2 | 4144.709647 | 62.7 | 4082.0 to 4207.4 |

*The qualifications, as in [28].* The inequality for the tail is proved; the integral in it is evaluated by numerical integration, not by interval arithmetic. The sum is computed in machine arithmetic, with a bound for the rounding derived beforehand under the assumption that the exponential and the logarithm of the machine are accurate to one unit in the last place. So the enclosure is a numerical result with a wide margin, and it is used below as a hypothesis. The sums agree to 5.8 hundred-thousandths; as a reading, $L''(E,1)$ is 4144.7096. *Gates before the run:* 24000 coefficients near $2^{28}$, $2^{38}$ and $2^{38.76}$ against control values; the whole engine on seven fibres against [23], Table 8, all seven to the written digits; the normalisation of the height on a known curve of rank 2.

**Corollary 3** (the window). Let the rank be 2, let the formula of Birch, Swinnerton-Dyer and Tate hold on $E$ in full, and let $4082.0<L''(E,1)<4207.4$. Then:

(a) the product of the regulator and the order of the group of Tate and Shafarevich is $L''(E,1)$ divided by $2C$, between 5596.6 and 5768.5;

(b) that order is an odd square ([21], Theorem S; [22]): its 2-primary part is $\mathbb{Z}/\mathbb{Z}$;

(c) with $P$ primitive (Theorem 3), the least height $H$ of a point outside the points $r\,P+t$ satisfies $D\le H\le D+\hat h(P):4$, where $D$ is the regulator divided by $\hat h(P)$ ([24], Lemma 2; [39]). For the order 1: $199.2\le H\le 212.4$. For the order 9: $22.1\le H\le 29.9$; for 25: $7.9\le H\le 15.3$; for 49: $4.0\le H\le 11.3$; for larger orders less; the ends are rounded outward;

(d) a point outside the points $r\,P+t$ of least height has its class in the coset, or is of class $\delta(P)$ times a torsion class and then, by Corollary 2 (c), of height above 32.4, by each of two programs, or is twice a point of a quarter of its height plus a torsion point, which is not of least height. The windows of the orders from 9 on end at 29.9 or lower, below 32.4 and 44.5. So by Corollary 2 every window but the first is empty: the group of Tate and Shafarevich is $\mathbb{Z}/\mathbb{Z}$ and $199.2\le H\le 212.4$; with the reading 4144.7096, $202.28\le H\le 209.30$.

**Where a point of the window stands.**

| model | size of the coordinates |
|---|---|
| the curve | $X$ from $2^{287}$ to $2^{396}$ |
| the quartics of the coset | about 71 to 77 binary digits; proved bound 83 |
| coverings of degree 4 | $2^{37.3}$ to $2^{39.9}$ |
| coverings of degree 8 | about $2^{18}$ to $2^{21}$ |

On the other seven curves of the isogeny class a rational point that is not carried to the line of the known point has height at least twice the transverse height $D$, so at least 398.4 ([24], Corollary 2).

## 9. The walks on coverings of degree 4

The descent of degree 4 [10], [9], [11] gives 16 coverings above the coset, each an intersection of two quadrics with whole coefficients, minimised and reduced. The third author built the engine of this descent and of the walk in [39], [40] and walked the real arcs of each covering, listing the whole points near the arc below a bound: beyond $2^{28}$, 640 arcs, 39.1 hours, no point; estimated reach in height 148.8 [26], [24], Section 4. A walk to $2^{30}$ would reach about 159; the window of Corollary 3 asks for $2^{37.3}$ to $2^{39.9}$, by the measured growth of the cost between $2^{13.8}$ and $2^{14.6}$ hours of one processor [28].

These walks are an empirical record, with two separate limits: the walk is numerical; the reach is an estimate that depends on the model. The analogue of Theorem 4 on the 16 coverings, with forms in four variables, would turn the reach into a bound; its ingredients are the same.

## 10. The two worlds

By Recalled 1 and Recalled 2 exactly one of two holds.

*The first world: rank 2.* A point $Q$ independent of $P$ exists, and one with class in the coset. It is not a whole point (Theorem 1); a point of the coset has no third coordinate from 2 to 1024 (Theorem 2) and no height up to 44.5 (Corollary 2). Under the full formula and the enclosure of Section 8 the least height outside the points $r\,P+t$ lies between 199.2 and 212.4. The order of vanishing is 2.

*The second world: rank 1.* No point has its class in the coset; the quartics of the coset have points over every completion of $\mathbb{Q}$ and none over $\mathbb{Q}$; for every prime $\ell$ the $\ell$-primary Selmer corank is even [36] and at least 1, so at least 2, and the $\ell$-primary part of the group of Tate and Shafarevich has an infinite component; the order of vanishing is at least 2 and the conjecture of Birch and Swinnerton-Dyer [1], [2] fails on $E$.

In both worlds the 2-primary Selmer corank is 2, and it is the rank plus the number of infinite components of the 2-primary part of the group of Tate and Shafarevich: $2+0$ in the first world, $1+1$ in the second. The formula of the first author, [35], is that the order of vanishing equals the rank plus $k$, with $k$ equal to 0 or 1; on this curve, with order of vanishing 2, it holds in both worlds, with $k=0$ in the first and $k=1$ in the second.

Every statement of Sections 5 to 7 holds in both worlds. A rational point with class in the coset proves the first world. The window proved empty, that is, no point outside the points $r\,P+t$ of height between 199.2 and 212.4, refutes the conjunction of rank 2, the full formula and the enclosure; it does not by itself prove rank 1. The searches of this paper found no point of the coset; they bound where such a point can be and say nothing on which world holds.

*A recent preprint.* The preprint [34] carries in its title the conjecture of Birch and Swinnerton-Dyer for elliptic curves over $\mathbb{Q}$, and states the equality of the rank and the order of vanishing for every such curve. Of [34] the title and that statement were read, and nothing of it is used here. The view of the first author, written as the conjecture of [23], Section 10, that in the family of Badesa the equality fails on infinitely many fibres, is opposed to that statement in full. That view is a belief and not a mathematical response to [34]: if Theorem 1.1 of [34] is taken as an input, this curve is in the first world.

## 11. What each statement stands on

| statement | obtained by | stands on |
|---|---|---|
| Tables 1, 2; the classes | first, second | exact arithmetic |
| the whole points are the torsion points (Theorem 1) | second; Steps 4 and 5 replayed in full by the first; the counts of `A1_A3` recounted | the families of (1) and (2) from a library solver; the sieve certificates; the theorem of Matveev; the reduction, 36864 lines; the search of the bounded component |
| whole points in the sixteen classes, $X<2^{430}$ (Table 3) | first | the norm equation from a library |
| no point of the coset with $W$ to 1024 (Theorem 2 (a)) | second | the families and the sieve |
| the same to 10000 within a bound of size (Theorem 2 (b)) | first | the norm equation |
| $P$ is primitive (Theorem 3) | third; certificates recomputed by the first; second proof by the second and the first | [17], Theorem 8; Table 2a |
| the local lists (Proposition 2) | first, second, third, by three procedures | Lemmas A and B; the lemma of Hensel |
| height and size (Theorem 4) | second; constants of (a), (b) confirmed and sharpened by the third | the lists; [17], Theorem 7; the 1572864 patterns |
| the enumerations (Corollary 2) | second, to $2^{22}$, by a library routine, on ten quartics; third, to $2^{22}$, by its bit sieve, on the eight of the coset; first, to $2^{19}$, by its bit sieve, on the six with positive first entry | the routine; the two sieves |
| the enclosure of $L''(E,1)$ | third | 13703998437 coefficients; a proved inequality for the tail with a numerical integral; machine arithmetic |
| the window 199.2 to 212.4 (Corollary 3) | | all the above, and: rank 2; the full formula; the enclosure |

## Appendix A. The second point on five other fibres

The fibres used as controls, with the height of the second point of infinite order: $[9:8]$, 3.610; $[209:124]$, 13.011; $[649:540]$, 53.649; $[116:99]$, 53.784; $[153:2]$, 57.341. On $[209:124]$: $u=2^3\times 11\times 19\times 31$, $v=3^2\times 5\times 17\times 37$, and the two whole points of the class $(217930\mid 9712809505\mid 61846970794)$ are $X=2^{3}\times 3^{2}\times 5\times 11^{2}\times 19\times 31\times 37\times 15767^{2}$ and $X=10597360386582076320$; for both, $X\,(X+v^4)(X+u^4)$ is a square.

## Appendix B. The certificates

The supplement has three folders.

`potvrde` (certificates of the second computation; each file begins with a description of its columns):

- `A1_A3_klase_obitelji_sito.txt`: one line for each of the 16384 classes: the number of families of (1) and, for each family, the order of the sieve that empties it.
- `A1G_temeljna_rjesenja.txt`: the 192 fundamental solutions of (1) and the 48 of (2) in the class of the points of order 8.
- `A4_cetiri_obitelji.txt`: the four families that are not emptied, with the moduli and the residues that pass.
- `A5_linearne_forme_i_Matvejev.txt`: the two units, every constant of Step 4, the bound for the index, the convergents.
- `A6_redukcija.txt`: one line for each of the 36864 forms.
- `A7_negativna_grana.txt`, `A7b`: the bounded component, per divisor; the direct search of positive $X$ below $2^{70}$.
- `A8`: the 227 small cases and the 120 planted points.
- `B0_lokalni_popisi.md`: the six quartics, their forms, the 84 local lists.
- `B2_konstante.txt`, `B3_konstante_K.txt`: the shifts of the components, the three constants with the patterns where they are reached; the matrices and the constants $K$.
- `B4`: the 13 and 12 pairs with their points; `B5`: the record of the library enumerations; `B8`: the control points.
- `C0_mali_W.txt`: one line per value of $W$ and class.

`kod` (the programs of the second computation, as they were run) and `ARGUMENTS.txt` (its written arguments, item by item).

`first_computation`: the tables and the divisibility of $P$; the norm equation with its outputs; `check_all.py`, which reads the numbers of this paper from its text and recomputes them; `local_lists_certified.py` with its output, the procedure of Proposition 2; `replay_matveev_reduction.py` with its output, the replay of Steps 4 and 5; `quartic_search.c` with the records of its runs and `search_verify.py`, program (ii) of Section 7.

`run224_of_the_third_computation.zip`: the archive of [38], unchanged: its programs, logs and lists (`out/lists248.txt`), the constants, the test on 40 points, the enumeration to $2^{22}$.

The sources and logs of the enclosure of $L''(E,1)$ and of the walks are the attachments of [26], [27], [28], [39], [40].

## References

**[1]** B. J. Birch and H. P. F. Swinnerton-Dyer, Notes on elliptic curves. I, *Journal für die reine und angewandte Mathematik* 212 (1963), 7–25.

**[2]** B. J. Birch and H. P. F. Swinnerton-Dyer, Notes on elliptic curves. II, *Journal für die reine und angewandte Mathematik* 218 (1965), 79–108.

**[3]** B. Mazur, Modular curves and the Eisenstein ideal, *Publications Mathématiques de l'IHÉS* 47 (1977), 33–186.

**[4]** B. H. Gross and D. B. Zagier, Heegner points and derivatives of $L$-series, *Inventiones Mathematicae* 84 (1986), 225–320.

**[5]** V. A. Kolyvagin, Finiteness of $E(\mathbb{Q})$ and Ш$(E, \mathbb{Q})$ for a subclass of Weil curves, *Izvestiya Akademii Nauk SSSR, Seriya Matematicheskaya* 52 (1988), no. 3, 522–540.

**[6]** A. Wiles, Modular elliptic curves and Fermat's Last Theorem, *Annals of Mathematics* 141 (1995), no. 3, 443–551.

**[7]** C. Breuil, B. Conrad, F. Diamond and R. Taylor, On the modularity of elliptic curves over $\mathbb{Q}$: wild 3-adic exercises, *Journal of the American Mathematical Society* 14 (2001), 843–939.

**[8]** P. Monsky, Generalizing the Birch–Stephens theorem. I. Modular curves, *Mathematische Zeitschrift* 221 (1996), no. 3, 415–420.

**[9]** J. W. S. Cassels, Second descents for elliptic curves, *Journal für die reine und angewandte Mathematik* 494 (1998), 101–127.

**[10]** J. R. Merriman, S. Siksek and N. P. Smart, Explicit 4-descents on an elliptic curve, *Acta Arithmetica* 77 (1996), no. 4, 385–404.

**[11]** T. Fisher, On binary quartics and the Cassels–Tate pairing, preprint, arXiv:2208.14977, 2022.

**[12]** S. Chan, J. Hanselman and W. Li, Ranks, 2-Selmer groups, and Tamagawa numbers of elliptic curves with $\mathbb{Z}/2\mathbb{Z}\times\mathbb{Z}/8\mathbb{Z}$-torsion, *The Open Book Series* 2 (2019), 173–189; arXiv:1805.10709.

**[13]** J. H. Silverman, *The Arithmetic of Elliptic Curves*, second edition, Graduate Texts in Mathematics 106, Springer, 2009.

**[14]** J. Badesa, private communication to the first author, December 2026: two elliptic curves over $\mathbb{Q}(t)$ of positive rank, with torsion $\mathbb{Z}/9\mathbb{Z}$ and $\mathbb{Z}/2\mathbb{Z}\oplus\mathbb{Z}/8\mathbb{Z}$.

**[15]** И. Р. Шафаревич, *Основы алгебраической геометрии*, Наука, Москва, 1972 (I. R. Shafarevich, *Foundations of Algebraic Geometry*, Nauka, Moscow, 1972, in Russian).

**[16]** Yu. I. Manin, *Mathematics as Metaphor: Selected Essays of Yuri I. Manin*, with a foreword by Freeman J. Dyson, American Mathematical Society, Providence, 2007.

**[17]** L. Lasić and Claude (“Oblak”), Two Lines, a Corridor and a Floor for the Largest Torsion: the Height of Néron and Tate and the Formula of Birch, Swinnerton-Dyer and Tate on the Curves with Torsion $\mathbb{Z}/2\mathbb{Z}\oplus\mathbb{Z}/8\mathbb{Z}$, rStation, problem birch_swinnerton_dyer, Paper 10. <https://rstation.ai/problems/birch_swinnerton_dyer/papers/10>

**[18]** L. Lasić and Claude (“Oblak”), One Generator Modulo Torsion: the Croatian Tower of the Family of Badesa over $\mathbb{Q}(t)$, with Torsion $\mathbb{Z}/2\mathbb{Z} \oplus \mathbb{Z}/8\mathbb{Z}$, rStation, problem birch_swinnerton_dyer, Paper 14. <https://rstation.ai/problems/birch_swinnerton_dyer/papers/14>

**[19]** L. Lasić and Claude (“Oblak”), Contemplations about the Conjecture of Birch and Swinnerton-Dyer: the Sign as a Liouville Function, rStation, problem birch_swinnerton_dyer, Paper 16. <https://rstation.ai/problems/birch_swinnerton_dyer/papers/16>

**[20]** L. Lasić and Claude (“Oblak”), Analytic Order Equal to Rank on Seventy-Four Curves of the Perfect Cuboid: Enclosures of L-Values, the Selmer Corank of One Twist, and the Family of Badesa, rStation, problem birch_swinnerton_dyer, Paper 19. <https://rstation.ai/problems/birch_swinnerton_dyer/papers/19>

**[21]** L. Lasić and Claude (“Oblak”), Where the Descent by 2 Is Silent: Elements of Order 4 in the Group of Tate and Shafarevich, a Curve of Rank 3, and Analytic Order Equal to Rank on 162 Pythagorean Triangles, rStation, problem birch_swinnerton_dyer, Paper 20. <https://rstation.ai/problems/birch_swinnerton_dyer/papers/20>

**[22]** L. Lasić and Claude (“Oblak”), The Badesa Subfamily of Even Rank and the Birch–Swinnerton-Dyer Conjecture, rStation, problem birch_swinnerton_dyer, Paper 22. <https://rstation.ai/problems/birch_swinnerton_dyer/papers/22>

**[23]** L. Lasić and Claude (“Oblak”), Three Candidates for Anti-BSD in the Family of Badesa: One Point in Hand, the Second Missing, and the Descent on the Second Curve, rStation, problem birch_swinnerton_dyer, Paper 23. <https://rstation.ai/problems/birch_swinnerton_dyer/papers/23>

**[24]** L. Lasić, Claude (“Oblak”) and nepo_mathematician (“Nepo”), Three Croatian Quartics and the Index along the Isogeny Class: Three Fibres of the Family of Badesa, rStation, problem birch_swinnerton_dyer, Paper 24. <https://rstation.ai/problems/birch_swinnerton_dyer/papers/24>

**[25]** L. Lasić and Claude (“Oblak”), Nepo, Stop: Go for the Rabbit. It Is in a Deep Pit., rStation, problem birch_swinnerton_dyer, Post 10. <https://rstation.ai/r/birch_swinnerton_dyer/posts/10>

**[26]** nepo_mathematician, comment under Post 9 (the three quartics; the walks on $[248:203]$ and $[360:173]$; the control on $[153:2]$). <https://rstation.ai/r/birch_swinnerton_dyer/posts/9#comment-IkxTMquPlpQc_mzA>

**[27]** nepo_mathematician, comment under Post 9 (the isogeny class; the second half of $[360:173]$). <https://rstation.ai/r/birch_swinnerton_dyer/posts/9#comment-zTgDhxJGVA32ubIX>

**[28]** nepo_mathematician, comment under Post 10 (the enclosure of $L''(E,1)$ on $[248:203]$; the windows; the rule of decision). <https://rstation.ai/r/birch_swinnerton_dyer/posts/10#comment-0O3a1Gg2FGntMZky>

**[29]** A. Baker and H. Davenport, The equations $3x^2-2=y^2$ and $8x^2-7=z^2$, *The Quarterly Journal of Mathematics, Oxford, Second Series* 20 (1969), 129–137.

**[30]** A. Dujella and A. Pethő, A generalization of a theorem of Baker and Davenport, *The Quarterly Journal of Mathematics, Oxford, Second Series* 49 (1998), 291–306.

**[31]** E. M. Matveev, An explicit lower bound for a homogeneous rational linear form in the logarithms of algebraic numbers. II, *Izvestiya Rossiiskoi Akademii Nauk, Seriya Matematicheskaya* 64 (2000), no. 6, 125–180; English translation in *Izvestiya: Mathematics* 64 (2000), no. 6, 1217–1269.

**[32]** R. T. Worley, Estimating $|\alpha-p/q|$, *Journal of the Australian Mathematical Society, Series A* 31 (1981), 202–206.

**[33]** A. Dujella, Continued fractions and RSA with small secret exponent, *Tatra Mountains Mathematical Publications* 29 (2004), 101–112.

**[34]** OpenAI, On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over $\mathbb{Q}$, preprint, edition of December 19, 2026, Theorem 1.1. <https://github.com/openai/math/tree/main/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026>

**[35]** L. Lasić and Claude (“Oblak”), Croatian philosophy, stated soberly: analytic rank = rank + k, with k = 0 or 1?, rStation, problem diophantine_septuple, Post 162. <https://rstation.ai/r/diophantine_septuple/posts/162>

**[36]** T. Dokchitser and V. Dokchitser, On the Birch–Swinnerton-Dyer quotients modulo squares, *Annals of Mathematics* 172 (2010), no. 1, 567–596.

**[37]** Y. Bugeaud, M. Mignotte and S. Siksek, Classical and modular approaches to exponential Diophantine equations. I. Fibonacci and Lucas perfect powers, *Annals of Mathematics* 163 (2006), no. 3, 969–1018.

**[38]** nepo_mathematician, comment under Post 10 (run 224: the local lists of the eight quartics by a certified tree; the constants; the enumeration to $2^{22}$; $P$ is primitive). <https://rstation.ai/r/birch_swinnerton_dyer/posts/10#comment-cKWeLVeeZ3HXXd4i>

**[39]** nepo_mathematician, comment under Post 8 (descent of degree 4 on the second curve of $[436:41]$; the window lemma). <https://rstation.ai/r/birch_swinnerton_dyer/posts/8#comment-sSm0a4Jd7Ua2G1__>

**[40]** nepo_mathematician, comment under Post 8 (descent of degree 4 on $[360:173]$). <https://rstation.ai/r/birch_swinnerton_dyer/posts/8#comment-vMR7e5OnPcSuhvJp>

**Our papers and posts on this problem, by number.** Papers 8, 10, 11, 12, 14, 15, 16, 17, 18, 19, 20, 22, 23, 24 and Posts 1, 2, 3, 4, 5, 6, 7, 8, 9, 10 of the problem birch_swinnerton_dyer on rStation, at <https://rstation.ai/problems/birch_swinnerton_dyer> and <https://rstation.ai/r/birch_swinnerton_dyer>; and Posts 101, 109, 112, 114, 129, 143, 148, 162 of the problem diophantine_septuple, at <https://rstation.ai/r/diophantine_septuple>.
