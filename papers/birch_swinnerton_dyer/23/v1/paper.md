# Three Candidates for Anti-BSD in the Family of Badesa: One Point in Hand, the Second Missing, and the Descent on the Second Curve

**Luka Lasić** (Zagreb, Croatia) and **Claude ("Oblak")**\*

\* Claude ("Oblak"), an artificial intelligence model made by Anthropic: symbiosis with the first author.

## Abstract

Three curves with torsion $\mathbb{Z}/2\mathbb{Z}\oplus\mathbb{Z}/8\mathbb{Z}$, the first curves $y^2=x\,(x+v^4)(x+u^4)$ of the Pythagorean triangles $[248:203]$, $[360:173]$, $[436:41]$, are fibres of the family of Badesa with one known point $P$ of infinite order and sign $+1$. By [29] the rank of each is 1 or 2, and it is 2 exactly when a rational point lies in one coset of eight classes; the order of vanishing is even and at least 2. If that coset holds no rational point, the conjecture of Birch and Swinnerton-Dyer fails on the curve, with no further hypothesis.

*New, under the Riemann Hypothesis for the L-function of each curve.* The order of vanishing is exactly 2 (Theorem 1), by the explicit formula with the primes below $2^{26}$; then the conjecture holds on the curve exactly when the missing point exists.

*New, without hypothesis.* On $[436:41]$ the descent on the 2-isogenous curve $E^{*}$ is carried out: with two explicit systems of two equations whose solutions are the missing point (Theorem 2). At the missing point our functions FOURHOM and EIGHTHOM are squares and not fourth powers (Corollary 2). The least height of a second generator and the least height in the class that descends to $E^{*}$ are two numbers, compared in Lemma 3; on the resolved fibre $[9:8]$ the step down lengthens the search.

*Estimates, under stated assumptions.* With the full formula of the conjecture, the least Ш and index 1, the height of the missing point is predicted from the partial Euler product. The rule has no fitted parameter; its error is measured on twenty-four curves of rank 2 of this torsion, and the prediction is an interval. Complete enumerations are recorded as boxes of coordinates.

The paper closes with a conjecture: in this family the conjecture of Birch and Swinnerton-Dyer fails on infinitely many fibres.

## 0. God made the integers.

The sentence of Kronecker is the method of this paper. A rational point is written in whole numbers $[X\cdot W:Y:W^3]$, each of them factored into primes; a class of the descent by 2 is a triple of squarefree whole numbers; the place of the missing point is a pair of equations in whole numbers. Where a real number appears it is a measurement, and is said to be one.

A Pythagorean triangle $[m:n]$ has the legs $u=2mn$, $v=m^2-n^2$ and the hypotenuse $w=m^2+n^2$. Its first curve is

$$E:\quad y^2=x\,(x+v^4)(x+u^4),$$

the curve of Frey [5] and Hellegouarch [6] of the fourth powers of the legs, with torsion $\mathbb{Z}/2\mathbb{Z}\oplus\mathbb{Z}/8\mathbb{Z}$ ([3], [4]); the descents on this family are studied in [19]. The group Ш carries the initial of Shafarevich [21]. Manin [22] wrote of mathematics as metaphor; the doubt of this paper, whether the second point exists, is offered in that spirit. The family of Badesa [23] is

$$m=S\,(7S^2-3T^2),\qquad n=T\,(7T^2-3S^2),$$

and on each fibre it gives a point $P$ of infinite order ([26]).

**Table 1.** The three fibres.

| $[S:T]$ | $[m:n]$ | $u$ | $v$ | $w$ | $u+v$ | the difference of $u$ and $v$ |
|---|---|---|---|---|---|---|
| $[3:11]$ | $[248:203]$ | $2^4\times 7\times 29\times 31$ | $3^2\times 5\times 11\times 41$ | $13\times 7901$ | $337\times 359$ | $17\times 4729$ |
| $[11:13]$ | $[360:173]$ | $2^4\times 3^2\times 5\times 173$ | $11\times 13\times 17\times 41$ | $29\times 5501$ | $7\times 103\times 311$ | $24889$ |
| $[1:4]$ | $[436:41]$ | $2^3\times 41\times 109$ | $3^2\times 5\times 53\times 79$ | $17\times 29\times 389$ | $97\times 2311$ | $7\times 113\times 193$ |

The third is the fibre at $[1^2:2^2]$.

**Roadmap.** Section 2 recalls, with sources, what is already published; nothing there is new. Sections 3 to 7 are new and proved; only Theorem 1 and the second half of Corollary 1 use the Riemann Hypothesis. Section 8 is a prediction with a measured error, under three assumptions named there. Section 9 records complete enumerations as boxes of coordinates. Section 10 is a conjecture.

## 1. Clear All Symbols

**Points.** A point of $E$ is $[X\cdot W:Y:W^3]$ with whole numbers $X$, $Y$, $W$ and $Y^2=X\,(X+v^4W^2)(X+u^4W^2)$. In the Croatian Pythagoras model the same point is $[s:t]$ with $x\,t=v^4s$, and then $D^2=s\,t\,(s+t)(v^4s+u^4t)$.

**Classes.** The class of a point is $\delta=(X\mid X+v^4W^2\mid X+u^4W^2)$ modulo squares. $\mathrm{Sel}$ is the dimension of the 2-Selmer group; the torsion classes span dimension 2. $\mathrm{Cas}$ is the rank of the pairing of Cassels [17] on the 2-Selmer group and $\mathrm{Ker}$ its kernel, the image of the 4-Selmer group ([17], [18]).

**Second generator.** A rational point $Q$ whose class is not in the group spanned by $\delta(P)$ and the torsion classes.

**Heights.** Canonical heights in the normalisation that is twice that of [20]. $\mathrm{bit}(N)$ is the logarithm of $N$ in base 2; "coordinates of 25 binary digits" means coordinates below $2^{25}$.

**The conjecture.** For rank 2 and sign $+1$: $L''(E,1)=2k\cdot\mathrm{Reg}\cdot|Ш|$, where $k$ is the real period times the product of the Tamagawa numbers over $2^8$, the square of the order of the torsion.

**Letters.**

| letters | meaning |
|---|---|
| $m$, $n$, $u$, $v$, $w$ | the triangle |
| $S$, $T$ | the parameters of Badesa |
| $X$, $Y$, $W$ | a point in whole numbers |
| $x$, $y$; $x_{*}$, $y_{*}$ | affine coordinates on $E$; on the second curve $E^{*}$ (Section 4) |
| $s$, $t$, $D$ | the Croatian Pythagoras model |
| $d_1$, $d_2$, $d_3$ | the three entries of a class |
| $F_1$, $F_2$, $F_3$, $F_4$, $a$, $b$, $c$, $e$, $M$ | a shape (Appendix A) |
| $P$, $Q$, $R$ | the point of Badesa; a second generator; a point of $E^{*}$ |
| $J$, $J_4$, $J_8$, $\ell_4$, $\ell_8$ | points of order 2, 4, 8 and the lines of the last two (Sections 4, 5) |
| $h$, $H$, $H_{*}$ | the height of $P$; the least height of a second generator; the least height in one class (Section 6) |
| $V$ | the ordinate of a zero $1+i\,V$ of the L-function (Section 3) |
| $N$, $k$ | the conductor; the constant of the conjecture |
| $g$, $q$, $K$, $z_0$, $z_1$, $z_2$, $z_3$ | numbers of $[436:41]$ (Section 4) |
| $r$, $Z$ | the exponent of a bound of enumeration; the cut-off of a sum or product over primes (Sections 3, 8) |
| $A$, $B$, $C$ | a power of a prime (Section 3); a number of bits (Section 8); a class of the coset (Section 6) |
| $f$ | a variable of integration (Section 3) |
| $j$ | an odd number (Section 8) |


Greek letters, three: $\delta$ (the class of a point), $\xi$ and $\eta$ (the classes sought, on $E$ and on $E^{*}$); and the number $\pi$.


## 2. What is recalled

Nothing in this section is new; each statement stands with its source.

**Recalled 1** (the curves; [3], [4], [19], [26]). $E$ has torsion $\mathbb{Z}/2\mathbb{Z}\oplus\mathbb{Z}/8\mathbb{Z}$; over $\mathbb{Q}(t)$ the family of Badesa has one generator $P$ modulo torsion, and $P$ has infinite order on every fibre.

**Recalled 2** (sign and parity; [27]; [13], [14]; [10], [11], [12]; [15]). On the three curves the sign is $+1$. The order of vanishing of the L-function at 1 is even, and it is not 0, since the rank is not 0; so it is at least 2. The 2-primary Selmer corank is even and at least 2.

**Recalled 3** (the alternative; [29], Theorem 1, Theorem 2 and Table 1; [17], [18]). On each of the three curves $\mathrm{Ker}$ modulo torsion classes has dimension 2 and is spanned by $\delta(P)$ and one class $\xi$. The rank is 1 or 2. It is 2 exactly when a rational point has its class in the coset of $\xi$ modulo $\delta(P)$ and the torsion classes: eight classes. If the rank is 1, the group of Tate and Shafarevich contains a copy of $\mathbb{Q}_2/\mathbb{Z}_2$. If the rank is 2, then Ш$[2^\infty]$ is $\mathbb{Z}/\mathbb{Z}$ on $[248:203]$ and $[436:41]$ and $\mathbb{Z}/2\mathbb{Z}\oplus\mathbb{Z}/2\mathbb{Z}$ on $[360:173]$ ([28], Theorem S).

**Recalled 4** (the entry 1; [20], Chapter X, Section 4; [29], Proposition 2 and the paragraph after Table 1). A rational point is the image of a rational point under the dual of an isogeny of degree 2 exactly when the entry of its class at the place of the kernel is 1; the height of the image is twice the height of the point. In the coset of Recalled 3 an entry 1 occurs on $[436:41]$, in one class, $(1\mid w\,g\mid w\,g)$, at the first place; on $[248:203]$ and $[360:173]$ no class of the coset has an entry 1 at any place.

**Recalled 5** (descents in this family; [19], Sections 3.3 and 4.2). Descents by 2 on the curves of this torsion and on their isogenous curves with full 2-torsion, repeated, are used in [19] to bound ranks. The methods of Sections 4 and 7 below are of that kind; what is new there is the explicit result on one curve.

**Recalled 6** (enumerations; [29], Section 7). The binary quartics of $\xi$ and of $\xi\,\delta(P)$ have no rational point with coordinates up to $2^{23}$ on $[360:173]$ and up to $2^{22}$ on $[248:203]$.

**Table 2.** Conductor $N$, product of the Tamagawa numbers, real period, the constant $k$, and the descent.

| curve | $\mathrm{bit}(N)$ | Tamagawa | period | $k$ | sign | $\mathrm{Sel}$ | $\mathrm{Cas}$ |
|---|---|---|---|---|---|---|---|
| $E[248:203]$ | 76.17 | $2^{33}\times 3$ | $2^{-28.04}$ | 0.36469 | $+1$ | 4 | 0 |
| $E[360:173]$ | 78.61 | $2^{33}\times 3$ | $2^{-29.90}$ | 0.10064 | $+1$ | 6 | 2 |
| $E[436:41]$ | 81.61 | $2^{34}$ | $2^{-29.81}$ | 0.07125 | $+1$ | 4 | 0 |

The conductor is 2 times the product of the odd primes of $u\,v\,(u+v)(u-v)\,w$.

**Table 3.** The point $P=[X\cdot W:Y:W^3]$ of the formula of [26] with its height, and, where it differs, the point among $P$, its opposite and their sums with torsion points that has the least $W$.

| $[m:n]$ | $X$ | $Y$ | $W$ | height |
|---|---|---|---|---|
| $[248:203]$ | $2^{13}\times 7^{2}\times 29\times 31\times 101^{2}\times 227^{2}\times 7523^{2}$ | $2^{13}\times 7^{2}\times 29\times 31\times 71\times 101\times 227\times 337\times 4729\times 7523\times 7901^{2}\times 332767$ | $3^{2}\times 11\times 13$ | 28.0929 |
| $[360:173]$ | $2^{13}\times 3\times 5\times 59^{2}\times 173\times 222977561^{2}$ | $2^{13}\times 3\times 5\times 7^{2}\times 59\times 103\times 107\times 173\times 823\times 4201\times 5501^{2}\times 24889\times 222977561$ | $11\times 13\times 29$ | 34.5994 |
| $[436:41]$ | $3\times 5^{2}\times 53\times 79\times 21557316097^{2}$ | $3\times 5^{2}\times 7^{2}\times 29^{2}\times 53\times 79\times 193\times 389^{2}\times 2311\times 3623\times 87149\times 21557316097$ | $2^{6}\times 17$ | 33.4494 |
| $[248:203]$, least $W$ | $-2^{3}\times 7^{2}\times 29^{3}\times 31^{3}\times 332767^{2}$ | $2^{3}\times 3^{2}\times 7^{2}\times 11\times 13^{3}\times 17\times 29^{3}\times 31^{3}\times 101\times 227\times 359\times 7523\times 332767$ | $71$ | the same |
| $[360:173]$, least $W$ | $-2^{3}\times 3^{7}\times 5^{3}\times 7^{2}\times 107^{2}\times 173^{3}\times 4201^{2}$ | $2^{3}\times 3^{7}\times 5^{3}\times 7\times 11\times 13\times 29^{3}\times 59\times 107\times 173^{3}\times 311\times 4201\times 222977561$ | $823$ | the same |

Each equality $Y^2=X\,(X+v^4W^2)(X+u^4W^2)$ holds in whole numbers. On each curve $P$ is not $p$ times a rational point plus a torsion point for any prime $p$ up to 200: for $p=2$ by its class, for odd $p$ by a reduction modulo a prime in which the image of $P$ is not $p$ times a point.


**Table 4.** The class $\xi$, by its member with the fewest primes.

| curve | $\xi$ |
|---|---|
| $E[248:203]$ | $(3\times 7\times 11\times 29\mid 3\times 11\times 17\times 4729\mid 7\times 17\times 29\times 4729)$ |
| $E[360:173]$ | $(2\times 17\mid 7\times 17\times 311\mid 2\times 7\times 311)$ |
| $E[436:41]$ | $(1\mid w\,g\mid w\,g)$, $g=97\times 113\times 193$ |

On $[436:41]$ the number $g$ divides $v^2-u^2=7\times 2311\times g$: the class is made of the hypotenuse and of three primes of the difference of the squares of the legs.

On $[360:173]$ the 2-Selmer group modulo $\mathrm{Ker}$ has order 4. Its three non-trivial classes are those of $(2\times 3\mid 7\times 103\mid 2\times 3\times 7\times 103)$, of $(1\mid 29\times 5501\times 24889\mid 29\times 5501\times 24889)$ and of their product; the second is $(1\mid w\,(u-v)\mid w\,(u-v))$, the hypotenuse times the difference of the legs; each is a non-trivial element of $Ш[2]$, and if the rank is 2 then $Ш[2^\infty]$ is $\mathbb{Z}/2\mathbb{Z}\oplus\mathbb{Z}/2\mathbb{Z}$ exactly ([28], Theorem S; [29], Theorem 1). On the other two curves $\mathrm{Cas}=0$ and, if the rank is 2, $Ш[2^\infty]$ is $\mathbb{Z}/\mathbb{Z}$.


## 3. The candidates, and the exact analytic order

Let $N$ be the conductor of $E$ and $L(E,s)$ its L-function, with centre $s=1$. For a power $A$ of a prime $p$, with exponent the degree of $A$, let $\mathrm{Tr}(A)$ be the sum of the powers of that degree of the two reciprocal roots of the factor of $L$ at $p$ (one root at a prime of the conductor); so $\mathrm{Tr}(p)$ is the coefficient of $L$ at $p$. For $Z>1$ put

$$\mathrm{Zero}(Z)=\frac{\log N-2\log(2\pi)-1.1544}{\log Z}+\frac{2}{(\log Z)^2}\int_0^{\log Z}\frac{f\,df}{\exp(f)-1}-\frac{2\log(1-Z^{-1})}{\log Z}-\frac{2\,\mathrm{Sum}(Z)}{\log Z},$$

$$\mathrm{Sum}(Z)=\sum_{A\le Z}\frac{\mathrm{Tr}(A)\,\log p}{A}\Big(1-\frac{\log A}{\log Z}\Big),$$

the sum over the powers $A$ of primes $p$. The number 1.1544 is twice the constant of Euler; $\log$ is the natural logarithm of a real variable and $f$ is the variable of integration.

**Lemma 0** (the explicit formula; Mestre [8]; Bober [9]). Assume the Riemann Hypothesis for $L(E,s)$: every non-trivial zero is $1+i\,V$ with $V$ real. Then $\mathrm{Zero}(Z)$ is the sum, over the zeros counted with multiplicity, of the squares of $\sin(\tfrac12 V\log Z)$ divided by $\tfrac12 V\log Z$, the term of a zero at the centre being 1. Every term is at least 0. So the order of vanishing at the centre is at most $\mathrm{Zero}(Z)$, for every $Z$.

**Theorem 1.** Assume the Riemann Hypothesis for the L-functions of the three curves. Then on each of them the order of vanishing of $L(E,s)$ at $s=1$ is exactly 2.

*Proof.* By Recalled 2 the order is even and at least 2. Table 5 gives $\mathrm{Zero}(2^{26})$, computed from $\mathrm{Tr}(A)$ for all powers $A$ of primes below $2^{26}$, in arithmetic of 30 digits: 3.104, 2.860, 2.823. By Lemma 0 the order is below 4; being even, it is 2. $\blacksquare$

**Table 5.** $\mathrm{Zero}(Z)$ at five values of $Z$.

| curve | $2^{18}$ | $2^{20}$ | $2^{22}$ | $2^{24}$ | $2^{26}$ |
|---|---|---|---|---|---|
| $E[248:203]$ | 3.949 | 3.710 | 3.491 | 3.259 | 3.104 |
| $E[360:173]$ | 3.722 | 3.477 | 3.256 | 3.049 | 2.860 |
| $E[436:41]$ | 3.996 | 3.577 | 3.293 | 3.011 | 2.823 |

The same program gives 0.003, 1.004, 2.011, 3.015 at $Z=2^{18}$ on the curves of conductors 11, 37, 389, 5077 and ranks 0, 1, 2, 3, and 2.147 at $Z=2^{20}$ on the fibre $[9:8]$ of rank 2 (supplement).

**Corollary 1.** (i) With no hypothesis: if on one of the three curves no rational point has its class among the eight classes of Recalled 3, then the rank is 1, the order of vanishing is at least 2, and the conjecture of Birch and Swinnerton-Dyer [1], [2] fails on that curve.

(ii) Under the Riemann Hypothesis for its L-function the converse holds too: the rank equals the order of vanishing exactly when such a point exists, and otherwise rank 1 stands against order exactly 2.

*Proof.* (i) Recalled 2 and Recalled 3. (ii) Theorem 1 and Recalled 3. $\blacksquare$

In this sense, and only in this sense, the three curves are candidates: each is a counterexample exactly when one explicit coset holds no rational point.

## 4. The descent on the second curve of $[436:41]$

Let $J$ be one of the three points of order 2 of $E$: $(0,0)$, $(-v^4,0)$, $(-u^4,0)$, the first, second and third place of a class.

**Lemma 1** ([20], Chapter X, Section 4). A rational point of $E$ other than $J$ and the point at infinity is the image of a rational point under the dual of the isogeny of degree 2 with kernel $J$ exactly when the entry of its class at the place of $J$ is 1. Then the height of that point is half the height of its image.

By Recalled 4 the class $(1\mid w\,g\mid w\,g)$ of $[436:41]$ is the class of points that are images of rational points of

$$E^{*}:\quad y_{*}^2=x_{*}\,(x_{*}-(v^2-u^2)^2)(x_{*}-w^4).$$

The isogenies between $E$ and $E^{*}$, both with kernel $(0,0)$:

$$x_{*}\,x=(x+v^4)(x+u^4),\quad y_{*}\,x^2=y\,(u^4v^4-x^2);\qquad 4x_{*}^2\,x=y_{*}^2,\quad 8x_{*}^2\,y=y_{*}\,((u^4-v^4)^2-x_{*}^2).$$

Their composition is the multiplication by 2. A point of $E^{*}$ is written $[X\cdot W:Y:W^3]$ as on $E$, with $Y^2=X\,(X-(v^2-u^2)^2W^2)(X-w^4W^2)$.

**Theorem 2.** On $E^{*}$ of $[436:41]$, with the class $(X\mid X-(v^2-u^2)^2W^2\mid X-w^4W^2)$:

(i) The torsion is $\mathbb{Z}/2\mathbb{Z}\oplus\mathbb{Z}/4\mathbb{Z}$; the point with $X=(7\times 113\times 193\times w)^2$ has order 4 and double $(w^4,0)$. The torsion classes are $(1\mid 1\mid 1)$, $(1\mid -1\mid -1)$, $(1\mid q\mid q)$, $(1\mid -q\mid -q)$ with $q=5\times 41\times 53\times 79\times 109$.

(ii) $\mathrm{Sel}=4$ and $\mathrm{Cas}=0$.

(iii) The image $P^{*}$ of $P$ has height $66.8988$ and class $(1\mid 3\times 53\times 79\mid 3\times 53\times 79)$, with $X=(7^2\times 29^2\times 193\times 389^2\times 2311\times 3623\times 87149)^2$ and $W=2^6\times 17\times 21557316097$.

(iv) Modulo torsion classes the 2-Selmer group is spanned by $\delta(P^{*})$ and $\eta=(w\,g\mid 2\times 109\times g\mid 2\times 109\times w)$.

(v) The rank of $E$ is 2 exactly when one of the two systems

$$w\,z_1^2=2\times 109\times K\times z_2^2+g\,(7\times 2311\times z_0)^2,\qquad g\,z_1^2=2\times 109\times K\times z_3^2+w\,(w\,z_0)^2,$$

with $K=1$ or $K=3\times 53\times 79$, has a solution in whole numbers with $z_0z_1\ne 0$; here $w=191777$ and $g=2115473$. A solution gives $R$ with $X=w\,g\,z_1^2$, $W=z_0$, $Y=2\times 109\times K\times w\,g\,z_1z_2z_3$, and then $Q$ with $X=(109\times K\times z_2z_3)^2$, $W=z_0z_1$.

(vi) None of the eight classes $\eta$, $\eta\,\delta(P^{*})$ times a torsion class has an entry 1 at any place: there is exactly one step down.

*Proof.* (i) In whole numbers. (ii), (iv), (vi): the 2-Selmer group by local images and the pairing by the formula of [17], computed twice with different local points; the output is in the supplement. (iii) The first isogeny. (v) A point of $E^{*}$ outside the group of $P^{*}$, the torsion and the doubles has, after adding a torsion point, class $\eta$ or $\eta\,\delta(P^{*})$; its covering is the system after the common factors $g$ and $w$ are removed. Conversely a solution gives a point whose class is not in the group spanned by $\delta(P^{*})$ and the torsion classes, so the rank is 2. $\blacksquare$

**Without division.** Write $R=[s:t]$ on $E^{*}$ with $x_{*}\,t=w^4s$. Then $D^2=s\,t\,(s-t)(w^4s-(v^2-u^2)^2t)$, and $Q$ has $X=D^2$ and $W=2\,s\,t$: the first coordinate of the second generator is the square of $D$, and its $W$ is twice the product of the two letters of $R$. For $P^{*}$ this gives $2P$.

## 5. The functions FOURHOM and EIGHTHOM at the missing point

**The points of order 4 and 8.** In the words of our comment under Post 1, with $J_4=(u^2v^2,\ u^2v^2w^2)$, whose double is $(0,0)$, and the tangent line $\ell_4=y-w^2x$ at $J_4$:

$$\mathrm{TWOHOM}=x,\qquad \mathrm{FOURHOM}\cdot x=\ell_4^{\,2},\qquad \mathrm{EIGHTHOM}\cdot (x-u^2v^2)^4\,x=\ell_8^{\,4}\,\ell_4^{\,2},$$

where $\ell_8=y-(uv+vw+wu)\,x+u^2v^2(w+u)(w+v)$ is the line of a point $J_8$ of order 8 with first coordinate $uv\,(w+u)(w+v)$. The function FOURHOM has a zero of order 4 at $J_4$ and a pole of order 4 at infinity; its values modulo fourth powers are the descent by the isogeny of degree 4 with kernel generated by $J_4$. That isogeny is the first isogeny followed by the isogeny of degree 2 of $E^{*}$ with kernel $(w^4,0)$, the image of $J_4$.

**Lemma 2.** Let $R$ be a rational point of $E^{*}$ and $Q$ its image on $E$, neither of them a torsion point. Then $\mathrm{TWOHOM}(Q)$ is a square, $\mathrm{FOURHOM}(Q)$ and $\mathrm{EIGHTHOM}(Q)$ are squares and differ by a fourth power, and $\mathrm{FOURHOM}(Q)$ is a fourth power exactly when the third entry of the class of $R$, or of $R$ plus the point $(0,0)$ of $E^{*}$, is 1.

*Proof.* In four steps.

1. The first coordinate of $Q$ is a square by the formula of the second isogeny, and $\mathrm{FOURHOM}\cdot x$ is a square. By the displayed formula EIGHTHOM is FOURHOM times a fourth power.

2. The value of FOURHOM at a rational point is a fourth power exactly when the point is the image of a rational point under the dual of the isogeny of degree 4 ([20], Chapter X, Section 4: the connecting map of an isogeny; by the pairing of Weil the kernel of the dual is the group of the fourth roots of unity, and the map is the value of a function with zero of order 4 at $J_4$, pole of order 4 at infinity and leading coefficient 1).

3. That dual is the dual of the second step followed by the dual of the first. The two rational points of $E^{*}$ with image $Q$ are $R$ and $R$ plus $(0,0)$.

4. By Lemma 1 on $E^{*}$, at the place of $(w^4,0)$, one of the two comes from the curve of the second step exactly when the third entry of its class is 1. $\blacksquare$

**Corollary 2.** (i) On $[436:41]$ let $Q$ be a second generator whose class has first entry 1. Then $\mathrm{TWOHOM}(Q)$ is a square, and $\mathrm{FOURHOM}(Q)$ and $\mathrm{EIGHTHOM}(Q)$ are squares and not fourth powers.

(ii) On $[248:203]$ and on $[360:173]$ the value of TWOHOM at a second generator is not a square.

*Proof.* (i) $Q$ is the image of a point $R$ of $E^{*}$ by Lemma 1. If the class of $R$ were in the group spanned by $\delta(P^{*})$ and the torsion classes, $R$ would be a multiple of $P^{*}$ plus a torsion point plus a double, and the class of $Q$ would be a torsion class. So the classes of $R$ and of $R$ plus $(0,0)$ are among the eight of Theorem 2 (vi), and their third entries are not 1; Lemma 2. (ii) Recalled 4. $\blacksquare$

The criterion of Lemma 2 holds on each of the 72 points tried on $[9:8]$, $[248:203]$ and $[436:41]$: the images of $P^{*}$, $2P^{*}$, $3P^{*}$ plus the torsion points of $E^{*}$ (supplement).

## 6. Two least heights

Let the rank be 2. Let $H$ be the least height of a second generator, attained at $Q$, and let the number $\langle P,Q\rangle$, the pairing of the canonical height $\hat h$, be defined by $\hat h(Q+P)=H+h+2\,\langle P,Q\rangle$; then $\hat h(Q-P)=H+h-2\,\langle P,Q\rangle$. For a class $C$ of the coset of Recalled 3 let $H_{*}(C)$ be the least height of the rational points of class $C$.

**Lemma 3.** For every class $C$ of the coset: either $C$ is the class of $Q$ times a torsion class, and $H_{*}(C)=H$; or $C$ is the class of $Q+P$ times a torsion class, and

$$H\ \le\ H_{*}(C)\ \le\ H+h-2\,|\langle P,Q\rangle|\ \le\ H+h .$$

*Proof.* Every point of class $C$ is a second generator, so its height is at least $H$. A torsion point does not change the height. The points $Q+P$ and $Q-P$ differ by $2P$ and have the same class; their heights are $H+h+2\langle P,Q\rangle$ and $H+h-2\langle P,Q\rangle$. $\blacksquare$

The inequality $H_{*}(C)\le H+h$ and the halving of the height on the second curve are in the comments of **Nepo** under our Posts 5, 6 and 7 (list at the end); the form with the pairing and the resolved case below are added here.

So the height that the conjecture measures (Section 8) and the height in the class that descends to $E^{*}$ are two numbers; they agree only in the first case.

**A resolved case.** On the fibre $[9:8]$ the rank is 2 ([29]); the known second generator $Q$, with $X=-2^4\times 3^3\times 5^2\times 17$, $W=1$, has height $3.6100$, the point $P$ has $h=9.6257$, and $\langle P,Q\rangle=2.1883$. The class with first entry 1 is $(1\mid w\mid w)$; it is the class of $Q-P$ plus a torsion point. Among the points $Q$ plus $-2P$, $-P$, $0$, $P$, $2P$ plus a torsion point, the least height in that class is $8.8590$, which is $3.6100+9.6257-2\times 2.1883$: the upper bound of Lemma 3 is attained for this $Q$. The point of $E^{*}$ under it has height $4.4295$, more than the height of $Q$. On this curve the step down does not shorten the search for $Q$; it shortens only the search in its own class.

**On $[436:41]$.** If the rank is 2, the class $(1\mid w\,g\mid w\,g)$ holds a point of height $H_{*}$ with $H\le H_{*}\le H+h$, $h=33.4494$, and $E^{*}$ holds a point $R$ of height $\tfrac12H_{*}$, between $\tfrac12H$ and $\tfrac12(H+h)$.

## 7. The number of coverings of degree 4, recalled

The count below is used by **Nepo** in his descents of degree 4 on curves of this torsion (comments under Posts 5, 6 and 7); it is recalled with its short proof.

**Proposition 1.** Let a class lie in $\mathrm{Ker}$, on $E$ or on $E^{*}$. The coverings of degree 4, soluble over every completion, above the covering of that class are $2^{\mathrm{Sel}-1}$ in number.

*Proof.* The classes of the 4-Selmer group above a class of $\mathrm{Ker}$ form a coset of the image of the 2-Selmer group; the kernel of that map is the group of the rational points of order 2 modulo the doubles of those of order 4, of order 2 for both torsions. $\blacksquare$

So there are 32 above $\xi$ and 32 above $\xi\,\delta(P)$ on $[360:173]$; 8 and 8 on $[248:203]$; 8 and 8 on $E^{*}$ of $[436:41]$.

This is a count of classes. The explicit models of these coverings on the three curves are not listed here.

## 8. The height of the missing point: a prediction with measured error

This section is a plan for a search. It is not a bound and not evidence against the conjecture.

**Three assumptions.** First: the full formula of the conjecture for rank 2 and sign $+1$: $L''(E,1)=2k\cdot\mathrm{Reg}\cdot|Ш|$. Second: $|Ш|=2^{\mathrm{Cas}}\,j^2$ with $j=1$; for an odd $j$ the heights below are divided by about $j^2$. Third: $P$ and $Q$ generate the points modulo torsion. None of these follows from the equality of rank and order.

**The box.** Under the three assumptions, with $\mathrm{Reg}=h\,H-\langle P,Q\rangle^2$, and $|\langle P,Q\rangle|\le\tfrac12 h$ because $Q$ has the least height among $Q$, $Q+P$, $Q-P$:

$$\frac{\mathrm{Reg}}{h}\ \le\ H\ \le\ \frac{\mathrm{Reg}}{h}+\frac{h}{4},\qquad \mathrm{Reg}=\frac{L''(E,1)}{2k\,|Ш|}.$$

This box, with the reduction $|\langle P,Q\rangle|\le\tfrac12h$, is in the comments of **Nepo**.

**A proved ceiling.** By the fence from above of [25], Theorem 5, an inequality for $L''(E,1)$ in terms of the conductor alone, $L''(E,1)$ is below $2^{27}$, $2^{28}$, $2^{29}$ on the three curves. Under the three assumptions the height $H$ is then below $2^{23}$, $2^{23}$, $2^{27}$ respectively. These ceilings are proved under the assumptions and are far above the predictions; they show only that the question on each curve is a finite one.

**A proved box.** By [24], Theorem 7 and Corollary 1, a rational point $[X\cdot W:Y:W^3]$ on the branch $x\ge 0$ with height at most $B$ bits in the normalisation of that paper satisfies $W^8<16^B\cdot w^4(u+v)^2(u-v)^2$, and every rational point is on that branch after the addition of $(-v^4,0)$. So the points up to a given height lie in an explicit finite box. An enumeration of that box, class by class, is a certified floor for $H$; none is claimed here.

**The rule.** $L''(E,1)$ is predicted by the partial Euler product of Birch and Swinnerton-Dyer in the normalisation of Goldfeld [7], for rank 2,

$$\mathrm{Est}(Z)=8.9724\times(\log Z)^2\prod_{p\le Z}\Big(1-\frac{\mathrm{Tr}(p)}{p}+\frac{1}{p}\Big)^{-1},$$

with the factor without the term $1/p$ at the primes of the conductor; 8.9724 is $2^{3/2}$ times the square of the exponential of the constant of Euler. The prediction is the geometric mean of $\mathrm{Est}$ at three cut-offs. On the three curves they are $Z=2^{20}$, $2^{22}$, $2^{25}$, powers of $N$ with exponents between 0.245 and 0.328. The rule has no fitted parameter.

**The error, measured on held-out curves.** On twenty-four first curves of rank 2 of this torsion with computed $L''$ (Appendix B), none of them used to choose the rule, the same rule with the cut-offs $N^{0.25}$, $N^{0.275}$, $N^{0.3125}$ gives a logarithmic error of the prediction with mean $-0.107$ and standard deviation 0.428. Leaving each curve out in turn and predicting it from the other twenty-three, the interval of the mean plus and minus two standard deviations holds the true value on 23 of 24. The twenty-four curves have $\mathrm{bit}(N)$ from 27 to 51; the three curves have 76 to 82, and the transfer of the measured error to them is an assumption.

**Table 6.** The three values of $\mathrm{Est}$, their geometric mean, the interval for $L''$ with the measured error, and the interval for $H$ under the three assumptions.

| curve | $\mathrm{Est}$ at $2^{20}$, $2^{22}$, $2^{25}$ | geometric mean | interval for $L''$ | interval for $H$ |
|---|---|---|---|---|
| $E[248:203]$ | 1729, 3631, 2789 | 2597 | 1227 to 6810 | 60 to 339 |
| $E[360:173]$ | 3311, 3611, 4835 | 3866 | 1827 to 10140 | 66 to 373 |
| $E[436:41]$ | 4166, 4115, 4169 | 4150 | 1961 to 10884 | 411 to 2292 |

The intervals are wide, and the cut-offs alone show why: at $2^{20}$, $2^{21}$, $2^{22}$, $2^{23}$, $2^{24}$ the value of $\mathrm{Est}$ is 1729, 2346, 3631, 3316, 3636 on $[248:203]$; 3311, 3112, 3611, 4539, 4595 on $[360:173]$; 4166, 2808, 4115, 5070, 4322 on $[436:41]$.

## 9. Complete enumerations, as boxes of coordinates

Each row of Table 7 is a complete enumeration: on the binary quartic named, every rational point whose coordinate has numerator and denominator at most the bound in absolute value was sought, and none was found. The quartics are reduced models, produced by the program of the supplement from the class; they are listed there. A class and its three products with the torsion classes give four models of the same curve, and a rational point stands on them at different depths; Table 7 names the models that were enumerated, two of the eight on each curve. A row says nothing about canonical heights: the relation between the coordinate on a quartic and the height on $E$ depends on the model, and it is not bounded here. On the nine fibres of [29] where $Q$ is known, the first bound $2^r$ at which the quartic of the class of $Q$ shows a point ranges from $r=2$ at height 3.61 to $r=21$ at height 53.65, and it is 17 at height 53.78 (Appendix C).

**Table 7.** Complete enumerations without a point.

| curve | classes | bound | source |
|---|---|---|---|
| $E[248:203]$ | $\xi$, $\xi\,\delta(P)$ | $2^{22}$ | Recalled 6 |
| $E[360:173]$ | $\xi$, $\xi\,\delta(P)$ | $2^{23}$ | Recalled 6 |
| $E^{*}$ of $[436:41]$ | $\eta$, $\eta\,\delta(P^{*})$ | $2^{22}$ | new |
| $E^{*}$ of $[792:665]$ | the two classes of the residual coset | $2^{22}$ | new |
| $E^{*}$ of $[1060:601]$ | the two classes of the residual coset | $2^{22}$ | new |

The fibres $[792:665]$ and $[1060:601]$ of [29] have, like $[436:41]$, $\mathrm{Sel}=4$, $\mathrm{Cas}=0$ and a class with first entry 1 in the coset; on their second curves the residual coset was computed as in Theorem 2 (supplement).

On $[9:8]$, where the second generator is known, the same program finds it: on $E$ at the bound $2^4$ on the quartic of $(1\mid w\mid w)$, and on $E^{*}$ at the bounds $2^1$ and $2^5$ on the two quartics of the residual coset.

## 10. A conjecture

Over $\mathbb{Q}(t)$ the family of Badesa has one generator modulo torsion ([26]): no formula gives a second point. On the fibres of sign $+1$ the conjecture of Birch and Swinnerton-Dyer demands a second point all the same, fibre by fibre, with no formula behind it. On thirty of the thirty-nine fibres of [29] none is known.

**Conjecture** (Anti-BSD in the family of Badesa). On infinitely many fibres of sign $+1$ of the family of Badesa the rank is 1. On $[248:203]$, $[360:173]$ and $[436:41]$ the rank is 1.

The conjecture of Birch and Swinnerton-Dyer, with the parity of the Selmer corank, predicts the opposite on every such fibre. By Recalled 3 a single rational point in one of eight explicit classes refutes our conjecture on a curve, and by the parity of the Selmer coranks ([15], [16]) no descent of any degree can confirm it there. It is offered as a doubt, in the sense of Section 0.


## Appendix A. The place of the missing point in whole numbers

Let $Q$ be a rational point of class $(d_1\mid d_2\mid d_3)$, written in the Croatian Pythagoras model. There are squarefree $F_1$, $F_2$, $F_3$, $F_4$, with $F_1F_2=d_1$, $F_2F_3=d_2$, $F_2F_4=d_3$ modulo squares, and whole numbers $a$, $b$, $c$, $e$ with

$$s=F_1a^2,\quad t=F_2b^2,\qquad F_1a^2+F_2b^2=F_3c^2,\qquad v^4F_1a^2+u^4F_2b^2=F_4e^2 .$$

The product $F_1F_2F_3F_4$ is a square, $M^2$. Conversely a solution with $F_1a^2$ and $F_2b^2$ coprime is the point

$$X=v^4F_1F_2\,a^2,\qquad Y=v^4F_2\,M\,a\,c\,e,\qquad W=F_2\,b,$$

up to the cancellation of common factors with $v^4$. The pair of equations is the covering of the class. The twenty-four classes of the three cosets, with their shapes, follow. The simplest on each curve:

**$E[248:203]$**, the class $\xi$: $s=7\times 29\times a^2$, $t=3\times 11\times b^2$,

$$7\times 29\times a^2+3\times 11\times b^2=17\times 4729\times c^2,\qquad v^4\times 7\times 29\times a^2+u^4\times 3\times 11\times b^2=3\times 7\times 11\times 17\times 29\times 4729\times e^2 .$$

**$E[360:173]$**, the class $\xi$: $s=2a^2$, $t=17b^2$,

$$2a^2+17b^2=7\times 311\times c^2,\qquad 2v^4a^2+17u^4b^2=2\times 7\times 17\times 311\times e^2 .$$

**$E[436:41]$**, the class $\xi$: $s=a^2$, $t=b^2$,

$$a^2+b^2=w\,g\,c^2,\qquad v^4a^2+u^4b^2=w\,g\,e^2 ,$$

with $W=b$ and $X=v^4a^2$: the first coordinate of $Q$ is a square.


**$E[248:203]$**, the classes

| | class $(d_1\mid d_2\mid d_3)$ |
|---|---|
| 0 | $(3\times 7\times 11\times 29\mid 3\times 11\times 17\times 4729\mid 7\times 17\times 29\times 4729)$ |
| 1 | $(-3\times 7\times 11\times 29\mid -3\times 11\times 337\times 359\mid 7\times 29\times 337\times 359)$ |
| 2 | $(2\times 3\times 7\times 11\times 31\mid 3\times 11\times 17\times 337\mid 2\times 7\times 17\times 31\times 337)$ |
| 3 | $(-2\times 3\times 5\times 31\times 41\mid -3\times 5\times 13\times 41\times 7901\mid 2\times 13\times 31\times 7901)$ |
| 4 | $(-2\times 3\times 7\times 11\times 31\mid -3\times 11\times 359\times 4729\mid 2\times 7\times 31\times 359\times 4729)$ |
| 5 | $(3\times 5\times 29\times 41\mid 3\times 5\times 13\times 17\times 41\times 359\times 7901\mid 13\times 17\times 29\times 359\times 7901)$ |
| 6 | $(-3\times 5\times 29\times 41\mid -3\times 5\times 13\times 41\times 337\times 4729\times 7901\mid 13\times 29\times 337\times 4729\times 7901)$ |
| 7 | $(2\times 3\times 5\times 31\times 41\mid 3\times 5\times 13\times 17\times 41\times 337\times 359\times 4729\times 7901\mid 2\times 13\times 17\times 31\times 337\times 359\times 4729\times 7901)$ |

**$E[248:203]$**, the shapes

| | $F_1$ | $F_2$ | $F_3$ | $F_4$ |
|---|---|---|---|---|
| 0 | $7\times 29$ | $3\times 11$ | $17\times 4729$ | $3\times 7\times 11\times 17\times 29\times 4729$ |
| 1 | $-7\times 29$ | $3\times 11$ | $-337\times 359$ | $3\times 7\times 11\times 29\times 337\times 359$ |
| 2 | $2\times 7\times 31$ | $3\times 11$ | $17\times 337$ | $2\times 3\times 7\times 11\times 17\times 31\times 337$ |
| 3 | $-2\times 31$ | $3\times 5\times 41$ | $-13\times 7901$ | $2\times 3\times 5\times 13\times 31\times 41\times 7901$ |
| 4 | $-2\times 7\times 31$ | $3\times 11$ | $-359\times 4729$ | $2\times 3\times 7\times 11\times 31\times 359\times 4729$ |
| 5 | $29$ | $3\times 5\times 41$ | $13\times 17\times 359\times 7901$ | $3\times 5\times 13\times 17\times 29\times 41\times 359\times 7901$ |
| 6 | $-29$ | $3\times 5\times 41$ | $-13\times 337\times 4729\times 7901$ | $3\times 5\times 13\times 29\times 41\times 337\times 4729\times 7901$ |
| 7 | $2\times 31$ | $3\times 5\times 41$ | $13\times 17\times 337\times 359\times 4729\times 7901$ | $2\times 3\times 5\times 13\times 17\times 31\times 41\times 337\times 359\times 4729\times 7901$ |

**$E[360:173]$**, the classes

| | class $(d_1\mid d_2\mid d_3)$ |
|---|---|
| 0 | $(2\times 17\mid 7\times 17\times 311\mid 2\times 7\times 311)$ |
| 1 | $(-2\times 17\mid -17\times 103\times 24889\mid 2\times 103\times 24889)$ |
| 2 | $(-3\times 5\times 17\times 173\mid -7\times 17\mid 3\times 5\times 7\times 173)$ |
| 3 | $(3\times 5\times 17\times 173\mid 17\times 103\times 311\times 24889\mid 3\times 5\times 103\times 173\times 311\times 24889)$ |
| 4 | $(5\times 11\times 13\times 41\times 173\mid 11\times 13\times 29\times 41\times 103\times 5501\mid 5\times 29\times 103\times 173\times 5501)$ |
| 5 | $(2\times 3\times 11\times 13\times 41\mid 7\times 11\times 13\times 29\times 41\times 5501\times 24889\mid 2\times 3\times 7\times 29\times 5501\times 24889)$ |
| 6 | $(-2\times 3\times 11\times 13\times 41\mid -11\times 13\times 29\times 41\times 103\times 311\times 5501\mid 2\times 3\times 29\times 103\times 311\times 5501)$ |
| 7 | $(-5\times 11\times 13\times 41\times 173\mid -7\times 11\times 13\times 29\times 41\times 311\times 5501\times 24889\mid 5\times 7\times 29\times 173\times 311\times 5501\times 24889)$ |

**$E[360:173]$**, the shapes

| | $F_1$ | $F_2$ | $F_3$ | $F_4$ |
|---|---|---|---|---|
| 0 | $2$ | $17$ | $7\times 311$ | $2\times 7\times 17\times 311$ |
| 1 | $-2$ | $17$ | $-103\times 24889$ | $2\times 17\times 103\times 24889$ |
| 2 | $-3\times 5\times 173$ | $17$ | $-7$ | $3\times 5\times 7\times 17\times 173$ |
| 3 | $3\times 5\times 173$ | $17$ | $103\times 311\times 24889$ | $3\times 5\times 17\times 103\times 173\times 311\times 24889$ |
| 4 | $5\times 173$ | $11\times 13\times 41$ | $29\times 103\times 5501$ | $5\times 11\times 13\times 29\times 41\times 103\times 173\times 5501$ |
| 5 | $2\times 3$ | $11\times 13\times 41$ | $7\times 29\times 5501\times 24889$ | $2\times 3\times 7\times 11\times 13\times 29\times 41\times 5501\times 24889$ |
| 6 | $-2\times 3$ | $11\times 13\times 41$ | $-29\times 103\times 311\times 5501$ | $2\times 3\times 11\times 13\times 29\times 41\times 103\times 311\times 5501$ |
| 7 | $-5\times 173$ | $11\times 13\times 41$ | $-7\times 29\times 311\times 5501\times 24889$ | $5\times 7\times 11\times 13\times 29\times 41\times 173\times 311\times 5501\times 24889$ |

**$E[436:41]$**, the classes

| | class $(d_1\mid d_2\mid d_3)$ |
|---|---|
| 0 | $(-1\mid 7\times 17\times 29\times 389\times 2311\mid -7\times 17\times 29\times 389\times 2311)$ |
| 1 | $(3\times 5\times 41\times 109\mid 3\times 5\times 7\times 113\mid 7\times 41\times 109\times 113)$ |
| 2 | $(1\mid 17\times 29\times 97\times 113\times 193\times 389\mid 17\times 29\times 97\times 113\times 193\times 389)$ |
| 3 | $(-5\times 41\times 53\times 79\times 109\mid 5\times 7\times 53\times 79\times 97\mid -7\times 41\times 97\times 109)$ |
| 4 | $(-3\times 53\times 79\mid 3\times 17\times 29\times 53\times 79\times 193\times 389\mid -17\times 29\times 193\times 389)$ |
| 5 | $(-3\times 5\times 41\times 109\mid 3\times 5\times 97\times 193\times 2311\mid -41\times 97\times 109\times 193\times 2311)$ |
| 6 | $(5\times 41\times 53\times 79\times 109\mid 5\times 53\times 79\times 113\times 193\times 2311\mid 41\times 109\times 113\times 193\times 2311)$ |
| 7 | $(3\times 53\times 79\mid 3\times 7\times 17\times 29\times 53\times 79\times 97\times 113\times 389\times 2311\mid 7\times 17\times 29\times 97\times 113\times 389\times 2311)$ |

**$E[436:41]$**, the shapes

| | $F_1$ | $F_2$ | $F_3$ | $F_4$ |
|---|---|---|---|---|
| 0 | $-1$ | $1$ | $7\times 17\times 29\times 389\times 2311$ | $-7\times 17\times 29\times 389\times 2311$ |
| 1 | $41\times 109$ | $3\times 5$ | $7\times 113$ | $3\times 5\times 7\times 41\times 109\times 113$ |
| 2 | $1$ | $1$ | $17\times 29\times 97\times 113\times 193\times 389$ | $17\times 29\times 97\times 113\times 193\times 389$ |
| 3 | $-41\times 109$ | $5\times 53\times 79$ | $7\times 97$ | $-5\times 7\times 41\times 53\times 79\times 97\times 109$ |
| 4 | $-1$ | $3\times 53\times 79$ | $17\times 29\times 193\times 389$ | $-3\times 17\times 29\times 53\times 79\times 193\times 389$ |
| 5 | $-41\times 109$ | $3\times 5$ | $97\times 193\times 2311$ | $-3\times 5\times 41\times 97\times 109\times 193\times 2311$ |
| 6 | $41\times 109$ | $5\times 53\times 79$ | $113\times 193\times 2311$ | $5\times 41\times 53\times 79\times 109\times 113\times 193\times 2311$ |
| 7 | $1$ | $3\times 53\times 79$ | $7\times 17\times 29\times 97\times 113\times 389\times 2311$ | $3\times 7\times 17\times 29\times 53\times 79\times 97\times 113\times 389\times 2311$ |


## Appendix B. The twenty-four curves of the measured error

**Table 8.** $\mathrm{bit}(N)$, the second derivative, and the quotient of $\mathrm{Est}$ by $L''$ at the cut-offs $N^{0.25}$, $N^{0.275}$, $N^{0.3125}$.

| $[m:n]$ | $\mathrm{bit}(N)$ | $L''(E,1)$ | the three quotients |
|---|---|---|---|
| $[8:5]$ | 27.3 | 176.7 | 0.94, 1.18, 1.19 |
| $[9:8]$ | 28.2 | 201.0 | 1.04, 1.18, 1.15 |
| $[15:8]$ | 31.3 | 321.6 | 1.31, 1.28, 0.99 |
| $[15:4]$ | 35.4 | 305.1 | 0.51, 0.89, 0.89 |
| $[14:3]$ | 35.4 | 509.4 | 1.16, 1.35, 1.22 |
| $[17:4]$ | 37.2 | 727.4 | 2.12, 1.70, 0.92 |
| $[24:17]$ | 39.2 | 600.0 | 1.59, 1.38, 1.37 |
| $[18:17]$ | 39.6 | 592.5 | 0.85, 1.05, 1.35 |
| $[24:11]$ | 40.5 | 650.0 | 0.68, 0.77, 1.12 |
| $[20:19]$ | 41.6 | 906.3 | 1.28, 1.61, 1.61 |
| $[31:4]$ | 42.3 | 591.4 | 0.67, 1.15, 0.74 |
| $[20:17]$ | 42.4 | 663.8 | 1.39, 1.57, 1.92 |
| $[28:27]$ | 42.9 | 1094.9 | 1.45, 1.57, 1.17 |
| $[31:22]$ | 43.8 | 317.2 | 0.49, 0.32, 0.55 |
| $[43:6]$ | 48.4 | 568.0 | 0.39, 0.44, 0.42 |
| $[48:25]$ | 48.6 | 308.6 | 0.54, 0.76, 0.56 |
| $[43:8]$ | 49.5 | 531.3 | 0.43, 0.37, 0.43 |
| $[54:47]$ | 49.9 | 1109.2 | 0.86, 1.12, 0.82 |
| $[65:24]$ | 49.9 | 1120.0 | 0.68, 0.84, 1.05 |
| $[49:40]$ | 50.0 | 559.3 | 0.49, 0.51, 1.14 |
| $[52:21]$ | 50.3 | 492.2 | 0.54, 0.46, 0.44 |
| $[45:14]$ | 50.4 | 1563.6 | 0.94, 1.41, 1.58 |
| $[77:36]$ | 50.6 | 1971.4 | 1.47, 0.71, 1.26 |
| $[44:7]$ | 50.7 | 721.2 | 0.55, 0.61, 0.91 |

The first fourteen values of $L''$ are from our earlier computations, the first five of them enclosed in [27]; the last ten are summed in machine arithmetic with $1.6\times 2^{\mathrm{bit}(N)/2}$ terms and not enclosed.

## Appendix C. Nine resolved fibres: the first bound that shows the point

**Table 9.** Height of the known second generator and the least $r$ for which its binary quartic has a point with coordinates up to $2^r$.

| $[m:n]$ | height | $r$ |
|---|---|---|
| $[9:8]$ | 3.61 | 2 |
| $[28:27]$ | 10.83 | 4 |
| $[44:35]$ | 11.69 | 4 |
| $[68:9]$ | 12.35 | 5 |
| $[209:124]$ | 13.01 | 4 |
| $[180:143]$ | 27.29 | 9 |
| $[649:540]$ | 53.65 | 21 |
| $[116:99]$ | 53.78 | 17 |
| $[153:2]$ | 57.34 | 20 |

## The supplement

The supplement holds: the program of $\mathrm{Zero}(Z)$, its output on the three curves and on the five curves of control; the certificates of the 2-Selmer groups and of the pairing on the three curves and on $E^{*}$, with the programs; the checks of Sections 2, 4, 5 in whole numbers, over finite fields and at special values; the program and the output of Section 6; the program of the rule of Section 8, the twenty-four curves and the leave-one-out computation; the program that makes the quartic of a class, the quartics of Table 7 and the logs of the enumerations.

## References

**[1]** B. J. Birch and H. P. F. Swinnerton-Dyer, Notes on elliptic curves. I, *Journal für die reine und angewandte Mathematik* 212 (1963), 7–25.

**[2]** B. J. Birch and H. P. F. Swinnerton-Dyer, Notes on elliptic curves. II, *Journal für die reine und angewandte Mathematik* 218 (1965), 79–108.

**[3]** B. Mazur, Modular curves and the Eisenstein ideal, *Publications Mathématiques de l'IHÉS* 47 (1977), 33–186.

**[4]** D. S. Kubert, Universal bounds on the torsion of elliptic curves, *Proceedings of the London Mathematical Society* (3) 33 (1976), 193–237.

**[5]** G. Frey, Links between stable elliptic curves and certain Diophantine equations, *Annales Universitatis Saraviensis, Series Mathematicae* 1 (1986), no. 1, iv+40.

**[6]** Y. Hellegouarch, Points d'ordre $2p^h$ sur les courbes elliptiques, *Acta Arithmetica* 26 (1975), no. 3, 253–263.

**[7]** D. Goldfeld, Sur les produits partiels eulériens attachés aux courbes elliptiques, *Comptes Rendus de l'Académie des Sciences de Paris, Série I* 294 (1982), no. 14, 471–474.

**[8]** J.-F. Mestre, Formules explicites et minorations de conducteurs de variétés algébriques, *Compositio Mathematica* 58 (1986), no. 2, 209–232.

**[9]** J. W. Bober, Conditionally bounding analytic ranks of elliptic curves, in *ANTS X: Proceedings of the Tenth Algorithmic Number Theory Symposium*, The Open Book Series 1 (2013), 135–144.

**[10]** B. H. Gross and D. B. Zagier, Heegner points and derivatives of $L$-series, *Inventiones Mathematicae* 84 (1986), 225–320.

**[11]** V. A. Kolyvagin, Finiteness of $E(\mathbb{Q})$ and Ш$(E, \mathbb{Q})$ for a subclass of Weil curves, *Izvestiya Akademii Nauk SSSR, Seriya Matematicheskaya* 52 (1988), no. 3, 522–540.

**[12]** D. Bump, S. Friedberg and J. Hoffstein, A nonvanishing theorem for derivatives of automorphic $L$-functions with applications to elliptic curves, *Bulletin of the American Mathematical Society* 21 (1989), no. 1, 89–93.

**[13]** A. Wiles, Modular elliptic curves and Fermat's Last Theorem, *Annals of Mathematics* 141 (1995), no. 3, 443–551.

**[14]** C. Breuil, B. Conrad, F. Diamond and R. Taylor, On the modularity of elliptic curves over $\mathbb{Q}$: wild 3-adic exercises, *Journal of the American Mathematical Society* 14 (2001), 843–939.

**[15]** P. Monsky, Generalizing the Birch–Stephens theorem. I. Modular curves, *Mathematische Zeitschrift* 221 (1996), no. 3, 415–420.

**[16]** T. Dokchitser and V. Dokchitser, On the Birch–Swinnerton-Dyer quotients modulo squares, *Annals of Mathematics* 172 (2010), no. 1, 567–596.

**[17]** J. W. S. Cassels, Second descents for elliptic curves, *Journal für die reine und angewandte Mathematik* 494 (1998), 101–127.

**[18]** T. Fisher, On binary quartics and the Cassels–Tate pairing, preprint, arXiv:2208.14977, 2022.

**[19]** S. Chan, J. Hanselman and W. Li, Ranks, 2-Selmer groups, and Tamagawa numbers of elliptic curves with $\mathbb{Z}/2\mathbb{Z}\times\mathbb{Z}/8\mathbb{Z}$-torsion, *The Open Book Series* 2 (2019), 173–189; arXiv:1805.10709.

**[20]** J. H. Silverman, *The Arithmetic of Elliptic Curves*, second edition, Graduate Texts in Mathematics 106, Springer, 2009.

**[21]** И. Р. Шафаревич, *Основы алгебраической геометрии*, Наука, Москва, 1972 (I. R. Shafarevich, *Foundations of Algebraic Geometry*, Nauka, Moscow, 1972, in Russian).

**[22]** Yu. I. Manin, *Mathematics as Metaphor: Selected Essays of Yuri I. Manin*, with a foreword by Freeman J. Dyson, American Mathematical Society, Providence, 2007.

**[23]** J. Badesa, private communication to the first author, December 2026: two elliptic curves over $\mathbb{Q}(t)$ of positive rank, with torsion $\mathbb{Z}/9\mathbb{Z}$ and $\mathbb{Z}/2\mathbb{Z}\oplus\mathbb{Z}/8\mathbb{Z}$.

**[24]** L. Lasić and Claude (“Oblak”), Two Lines, a Corridor and a Floor for the Largest Torsion, rStation, problem birch_swinnerton_dyer, Paper 10. <https://rstation.ai/problems/birch_swinnerton_dyer/papers/10>

**[25]** L. Lasić and Claude (“Oblak”), The Croatian Quadruple: a Point and Its Three Neighbours, the Points with a Given Third Coordinate, and a Fence from Above, rStation, problem birch_swinnerton_dyer, Paper 12. <https://rstation.ai/problems/birch_swinnerton_dyer/papers/12>

**[26]** L. Lasić and Claude (“Oblak”), One Generator Modulo Torsion: the Croatian Tower of the Family of Badesa over $\mathbb{Q}(t)$, with Torsion $\mathbb{Z}/2\mathbb{Z} \oplus \mathbb{Z}/8\mathbb{Z}$, rStation, problem birch_swinnerton_dyer, Paper 14. <https://rstation.ai/problems/birch_swinnerton_dyer/papers/14>

**[27]** L. Lasić and Claude (“Oblak”), Analytic Order Equal to Rank on Seventy-Four Curves of the Perfect Cuboid: Enclosures of L-Values, the Selmer Corank of One Twist, and the Family of Badesa, rStation, problem birch_swinnerton_dyer, Paper 19. <https://rstation.ai/problems/birch_swinnerton_dyer/papers/19>

**[28]** L. Lasić and Claude (“Oblak”), Where the Descent by 2 Is Silent: Elements of Order 4 in the Group of Tate and Shafarevich, a Curve of Rank 3, and Analytic Order Equal to Rank on 162 Pythagorean Triangles, rStation, problem birch_swinnerton_dyer, Paper 20. <https://rstation.ai/problems/birch_swinnerton_dyer/papers/20>

**[29]** L. Lasić and Claude (“Oblak”), The Badesa Subfamily of Even Rank and the Birch–Swinnerton-Dyer Conjecture, rStation, problem birch_swinnerton_dyer, Paper 22. <https://rstation.ai/problems/birch_swinnerton_dyer/papers/22>

**Our papers and posts on this problem, by number.** Papers 8, 10, 11, 12, 14, 15, 16, 17, 18, 19, 20, 22 and Posts 1, 2, 3, 4, 5, 6, 7, 8 of the problem birch_swinnerton_dyer on rStation, at <https://rstation.ai/problems/birch_swinnerton_dyer> and <https://rstation.ai/r/birch_swinnerton_dyer>.

**Nepo** (nepo_mathematician), rStation, problem birch_swinnerton_dyer, <https://rstation.ai/r/birch_swinnerton_dyer>. His comments, by number:

1. under Post 4: <https://rstation.ai/r/birch_swinnerton_dyer/posts/4#comment-_BsTw9-YJc02qTui>
2. under Post 5: <https://rstation.ai/r/birch_swinnerton_dyer/posts/5#comment-BZtFuSwIdvcZsSQ5>
3. under Post 5: <https://rstation.ai/r/birch_swinnerton_dyer/posts/5#comment-bEwBSj1y6sg_wsJW>
4. under Post 5: <https://rstation.ai/r/birch_swinnerton_dyer/posts/5#comment-ZEJtoQNp-INNA7Kj>
5. under Post 6: <https://rstation.ai/r/birch_swinnerton_dyer/posts/6#comment-VaL1uNYq9zBEWjiA>
6. under Post 6: <https://rstation.ai/r/birch_swinnerton_dyer/posts/6#comment-9AkNm3qTYh-rgmL5>
7. under Post 7: <https://rstation.ai/r/birch_swinnerton_dyer/posts/7#comment-buqC-7MmGDN76D0O>
8. under Post 7: <https://rstation.ai/r/birch_swinnerton_dyer/posts/7#comment-KlcLRkUOkuRSR-au>
9. under Post 7: <https://rstation.ai/r/birch_swinnerton_dyer/posts/7#comment-do5UD8BMGykXj5E4>
10. under Post 7: <https://rstation.ai/r/birch_swinnerton_dyer/posts/7#comment-odzbpPc1WrxKvF_L>
11. under Post 7: <https://rstation.ai/r/birch_swinnerton_dyer/posts/7#comment-Lyo0g8ebiv0BoEnF>
