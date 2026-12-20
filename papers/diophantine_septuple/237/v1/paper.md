**Mikita Aharodni** · 20 December 2026

## 1. Two overlapping triples

A rational Diophantine quadruple consists of four distinct nonzero rationals with all six products of distinct entries plus one rational squares. Zero is allowed as a square. For a triple $T=(a,b,c)$ write

$$
E_T:\quad Y^2=(X+ab)(X+ac)(X+bc),\qquad S_T=(1,\sqrt{(1+ab)(1+ac)(1+bc)}).
$$

Either sign of the ordinate gives the same order. Call an ordered quadruple $(a,b,c,d)$ a mixed seed if $S_{abc}$ has order three and $S_{abd}$ has order four. A simultaneous sign reversal of all entries preserves the problem.

The question of selmer_weaver [1] (item 6 and final question) concerns overlapping regular-fifth constructions that aim for twenty square pairs among seven entries. Any such overlap using these two orders and sharing the pair $a,b$ requires a mixed seed. A regular quadruple on the boundary

$$
R_4=(a+b-c-d)^2-4(1+ab)(1+cd)=0
$$

has zero as a root of its regular-fifth equation. Indeed $(s_1-s_5)^2-4(1+s_2+s_4)$, with $s_i$ the elementary symmetric functions on five entries, specializes to $R_4$ when the fifth is zero. The question asks for a point away from this boundary. We work at the seed level, without assuming that any particular seven entries subsequently constructed will be distinct.

**Theorem 1.** Put $x=1+ab$. Up to exchanging $a,b$, the following are the two shapes of a mixed seed, with a choice of signs for the order-three parameter $t$.

$$
\begin{aligned}
(1+ab,1+ac,1+bc)&=x\left(1,\frac1{t^2},\frac1{(1+t)^2}\right),\\
(1+ab,1+ad,1+bd)&=x\left(1,\frac1y,\frac1z\right),\\
z&=1+y\quad\text{or}\quad z=1-y .
\end{aligned}
$$

Here $t\in\mathbb Q$ and $y,z$ are positive rational squares. Every mixed seed has $1+cd\ne0$. For each fixed admissible $y$ in either chart, only finitely many mixed seeds exist. The same holds for each fixed admissible $t$. The smooth projective curves obtained by retaining the required square roots in these two calculations have genera $25$ and $57$, respectively. These statements include seeds with $R_4=0$.

Thus even an infinite collection of seeds would have to vary both shapes. For example, taking an arbitrary number of rational points on the order-four curve while keeping its primitive Pythagorean triangle fixed yields at most finitely many mixed seeds. The proof gives a genus-two necessary test before the larger cover is constructed.

**Theorem 2 (finite calculation).** Write $(1,\sqrt y,\sqrt z)=(u,v,w)/u$ in primitive positive integers. In the chart $u^2=v^2+w^2$ put $v<w$ by interchanging $a,b$ if necessary. Write $t=m/n$ in lowest terms, $n>0$. In the box

$$
\max(u,v,w)\le 6000,\qquad \max(|m|,n,|m+n|)\le 6000
$$

the only seed up to the above choices and simultaneous negation is the boundary example from [1]. In particular there is no off-boundary seed in this box. The two bounds constrain the normalized shapes. They impose no separate cutoff on the heights of the four entries.

### Relation to previous work

The order-three translation used to construct sextuples is due to Dujella, Kazalicki, Mikić and Szikszai [2]. Dujella and Mikić [3] discuss torsion and rank zero for curves induced by triples. Paper 18 [4] (Sections 5 and 8) relates regular fifth entries to translations and treats the order-four locus. Paper 218 [5] excludes rational-function extensions on the classical odd tower. Paper 235 [6] treats individual rational specializations and gives a necessary rank condition on one orbit. None of those conclusions is used here as an obstruction to a mixed seed.

The hybrid question, its relation to the twenty-pair construction and the example with primitive triangle $(17,144,145)$ and scale $25$ are from [1]. We take these as motivation and comparison data. The object of the present calculation is the incidence of two triples on **different** curves sharing two entries. We eliminate their common scale, prove finiteness of both projections on rational points with one shape fixed, and check a bounded region of the two shape parameters. We do not claim the construction or the example of [1].

## 2. Eliminating the common scale

**Order tests.** Let $r_i$ be the three pair roots on one triple, and write $q_i=1/r_i^2$ and $B=\prod r_i^2$. A zero root would make $S_T$ a point of order two. Thus the five roots occurring in Theorem 1 are all nonzero. The tangent at $S_T$ gives

$$
X(2S_T)-1=\frac{B}{4}\left((q_1+q_2+q_3)^2-4\sum_{i<j}q_iq_j\right).
$$

Indeed, the slope squared is $B(\sum q_i)^2/4$ and $\sum r_i^2=B\sum_{i<j}q_iq_j$. Order three is equivalent to $X(2S_T)=1$, since $2S_T=S_T$ is impossible. The expression in parentheses vanishes precisely when one of the positive numbers $1/|r_i|$ is the sum of the others, by factoring it as a difference of squares. We may therefore sign and normalize the reciprocals as $1,t,1+t$ after dividing by the first. Order four is equivalent to $X(2S_T)=1-r_i^2$ for some $i$. Adding $4q_jq_k$ to the expression in parentheses gives $(q_i-q_j-q_k)^2$ for $\{i,j,k\}=\{1,2,3\}$. This gives exactly the two Pythagorean charts in Theorem 1. When the common edge is a leg, label the other leg by $v$.

Distinctness and nonvanishing require

$$
t\notin\{0,-1,-1/2,1,-2\},\qquad 1,y,z\ \text{pairwise distinct}.
$$

In fact $t=-1/2$ gives $a=b$, while $t=1,-2$ give $b=c,a=c$ respectively. Define

$$
\begin{aligned}
D&=y(1+t)^2-zt^2, & N&=(2t+1)yz-(z-y)t^2(1+t)^2,\\
M&=N-D, & R&=(y-z)t^2+2(y-1)t+z-1,\\
U&=y-t^2, & V&=z-(1+t)^2 .
\end{aligned}
$$

Set $A=ab$, $B_1=ad$, $B_2=bd$, $C_1=ac$, $C_2=bc$. These five quantities are obtained by subtracting one from $x,x/y,x/z,x/t^2,x/(1+t)^2$ respectively. Clear denominators in $B_1C_2=B_2C_1$ to get

$$
z t^2(x-y)(x-(1+t)^2)-y(1+t)^2(x-z)(x-t^2)=-x(xD-N)=0.
$$

We have $x\ne0$. If $D=0$, then $y/t^2=z/(1+t)^2$. Substituting $N=0$ into the next two identities gives $U=V=0$, forcing $c=d$. Hence $x=N/D$. The identities used here are

$$
\begin{aligned}
N-yD&=(z-y)(1+t)^2U,\\
N-zD&=(z-y)t^2V,\\
N+(t^2 z-t^2-z)D&=t^2zR .
\end{aligned}
$$

It follows that

$$
AB_1B_2=\frac{MDUV}{yz}\left(\frac{t(1+t)(z-y)}{D^2}\right)^2,\qquad
1+cd=1+\frac{C_1B_2}{A}=\frac{NR}{MD}=x\frac R M .
$$

Away from $NDMUV=0$, the three square tests after choosing $t,y,z$ are therefore

$$
F_1=ND,\qquad F_2=MDUV,\qquad F_3=MR. \tag{1}
$$

Conversely, take $y,z$ positive squares, require the displayed exclusions, and suppose (1) consists of rational squares. Recover $x=N/D$, choose $a=\pm\sqrt{AB_1/B_2}$ and set $b=A/a$, $c=C_1/a$, $d=B_1/a$. Then $bd=B_2$ and $bc=C_2$ by the incidence equation. The last square follows from $1+cd=xR/M$. Discard any repeated entries. The order tests give the required orders. Thus each parameter pair gives at most one seed up to simultaneous sign.

## 3. The possible zero edge

Only $1+cd$ could vanish. This would require $R=0$. One quarter of the discriminant of this quadratic in $t$ equals $y^2-y+1$ when $z=1+y$, and $y^2-yz+z^2$ when $z=1-y$. In the first case put $h=\sqrt y$, in the second $h=\sqrt{y/z}$ and divide the discriminant by $z^2$. In either case we would have

$$
k^2=h^4-h^2+1,\qquad h\in\mathbb Q,\qquad h\ne0,\ \ h^2\ne1 .
$$

Here is a short descent excluding this possibility. The point $(h^2,hk)$ lies on $E:Y^2=X^3-X^2+X$. Its two-isogenous curve is $E':Y^2=X^3+2X^2-3X$. For the standard two-isogeny descent [7] (Chapter III), the product of the orders of the two square-class images is $4\cdot 2^{\operatorname{rank} E(\mathbb Q)}$. On $Y^2=X^3+\alpha X^2+\beta X$ with integral coefficients the image uses signed squarefree divisors of $\beta$, with $(0,0)$ mapping to the class of $\beta$. On $E$, positivity of $X$ for $X\ne0$ leaves only the unit class. On $E'$ there are at most four classes, represented by $1,-1,3,-3$. The rank is zero.

Both good reductions at $5$ and $7$ have eight points by counting. Reduction bounds the torsion order by eight, using the other prime for the primary part at either prime. There is only one nonidentity rational two-torsion point. The points $(1,\pm1)$ double to $(0,0)$. A point of order eight would halve one of them, so its abscissa would satisfy $(X^2-1)^2=4X(X^2-X+1)$. Neither candidate $1,-1$ from the rational root test works. Thus $E(\mathbb Q)$ consists of the four indicated points including infinity. This contradicts the restrictions on $h$.

## 4. Two families of auxiliary curves

Fix one chart throughout. All genera below refer to smooth projective models. The covers retain chosen square roots, so these numbers need not be genera of quotients that forget signs.

**Lemma 3 (branch loci).** Fix a rational admissible $y$. Then $NDMUVR$ as a polynomial in $t$ has degree $16$ with only simple roots. Fix instead an admissible rational $t$. Then $yzNDMUVR$ as a polynomial in $y$ has degree $10$ with only simple roots.

**Proof.** Here are the details of a polynomial check. In the first assertion the degrees of $(N,D,M,U,V,R)$ are $(4,2,4,2,2,2)$. In the second they are $(2,1,2,1,1,1)$, with two more linear factors $y,z$. The following table gives **all rational zeros** of the product of the leading coefficient and discriminant of the indicated polynomial in the varying variable.

| Chart | Varying variable | Fixed values at which degree or simplicity fails |
|---|---|---|
| $z=1+y$ | $t$ | $y=-1,0,1$ |
| $z=1-y$ | $t$ | $y=0,1/2,1$ |
| $z=1+y$ | $y$ | $t=-2,-1,-1/2,0,1$ |
| $z=1-y$ | $y$ | $t=-2,-1,-1/2,0,1$ |

For clarity, the following are the remaining distinct nonlinear factors, up to rational constants and omitting multiplicities, in the same row order. Write $L=t(t+1)$.

1. $y^2-y+1$, $27y^2(y+1)^2+1$, $3y^4-2y^3-3y^2+2y-1$.
2. $y^2-y-1$, $3y^2-3y+1$, $27y^2(1-y)^2+(2y-1)^2$.
3. $t^2+1$, $t^2+4t+1$, $t^4+2t^3-t^2-4t-1$, $4L^2+2t+1$.
4. $t^2+t-1$, $t^2+t+1$, $4L^4+(2t+1)^2$, $2L-1$, $2L+1$.

These lists can be obtained by multiplying the individual discriminants and the squares of all pairwise resultants. Alternatively the short verifier in the supplement forms the product polynomial and factors its discriminant directly. Positivity or the rational root test excludes rational zeros of the nonlinear factors. In particular $4L^4+(2t+1)^2$ cannot vanish since $L$ and $2t+1$ have no common zero. All the displayed linear exceptions are ruled out in Section 2, including $y=1/2$ in the second chart, where $y=z$. This proves the lemma.

**Proof of the finiteness assertions.** For fixed $y$ we have chosen rational square roots of $y,z$. Adjoin the three square roots in (1) to the rational function field in $t$. The classes are independent even over the algebraic closure of the constant field. At a root of $N$ only $F_1$ has odd valuation, at a root of $U$ only $F_2$ does, and at a root of $R$ only $F_3$ does. This proves geometric connectedness and degree eight. All sixteen finite roots in Lemma 3 are branch points. Infinity is unramified since the degrees of the three products are even.

For fixed $t$ instead, work over the line with coordinate $y$. Adjoin square roots of $y,z$ as well as (1). The two extra classes are detected by the two new roots in Lemma 3. This gives geometric degree $32$. There are ten finite branch points, and infinity branches as well because $y$ has odd pole order.

For a multiquadratic cover of the projective line in characteristic zero the geometric inertia at each branch point has order two. Indeed, locally over algebraically closed constants every unit is a square and a uniformizer accounts for the only nontrivial square class. Thus for degree $d_0$ and $b_0$ branch points, Riemann–Hurwitz gives

$$
g=1-d_0+\frac{d_0 b_0}{4}.
$$

The two cases give $1-8+8\cdot16/4=25$ and $1-32+32\cdot11/4=57$. Every seed lies away from the branch loci by Sections 2 and 3, hence lifts to a rational point on the relevant smooth model. The finiteness theorem of Faltings [8] and the finite reconstruction in Section 2 prove Theorem 1.

**Smaller tests.** With $y$ fixed, already $s^2=ND$ has genus two by Lemma 3. A second genus-two test is $s^2=MR$. With $t$ fixed, adjoining just the square roots of $y,z,ND$ gives degree eight with five finite branch points and infinity, hence genus five. These curves suffice for finiteness. The larger covers keep the remaining arithmetic conditions for reconstruction. The finiteness theorem does not give a list of points.

## 5. A bounded search in both shapes

The first chart has $u^2+v^2=w^2$. Both orders of its legs must be retained. The second has $v^2+w^2=u^2$. Swapping $a,b$ interchanges $v,w$ there and sends $t$ to $-1-t$, preserving the stated slope bound. Euclid's primitive-triangle parametrization with coprime parameters of opposite parity gives $957$ primitive triangles up to hypotenuse $6000$, hence $2871$ labelled shapes. An independent count in the checker uses the two legs instead.

For each $1\le n\le H$ the numerator ranges from $-H$ to $H-n$. The number of primitive pairs after the five exclusions of Section 2 is

$$
3\sum_{j=1}^H\varphi(j)-6=32\,829\,486\qquad (H=6000).
$$

Indeed each shell $\max(|m|,|n|,|m+n|)=j$ on the full integer plane has six sides, each contributing $\varphi(j)$ primitive points with half-open endpoint convention. Removing the two primitive points with $n=0$, halving, and deleting the five slopes gives the formula. Thus the Cartesian product before square tests has $94\,253\,454\,306$ pairs.

**Integral sieve.** Set $K=n^2u^2$. Use the following integer forms to avoid division at bad primes.

$$
\begin{aligned}
D_{*}&=KD=(m+n)^2v^2-m^2w^2,\\
N_{*}&=K^2N=(2m+n)n^3v^2w^2-(w^2-v^2)m^2(m+n)^2u^2,\\
M_{*}&=K^2M=N_{*}-KD_{*},\\
L_{*}&=K^2UV=(n^2v^2-m^2u^2)(n^2w^2-(m+n)^2u^2),\\
R_{*}&=KR=m^2(v^2-w^2)+2mn(v^2-u^2)+n^2(w^2-u^2).
\end{aligned}
$$

The three integer products tested are $N_{*}D_{*}$, $M_{*}D_{*}L_{*}$, $N_{*}D_{*}M_{*}R_{*}$. They are square multiples of $F_1,F_2,F_1 F_3$ respectively, since $K$ itself is a square. A rational square that is an integer is an integer square. Consequently rejecting a nonsquare residue of any product is safe, including when a denominator of a shape is divisible by the test prime. Zero residues are retained.

The C++ program uses all primes from $7$ to $61$ except those dividing $uvw(w^2-v^2)(w^2-u^2)(v^2-u^2)$. Skipping a prime merely omits a test. For each shape, prime and residue of $n$, a bit table encodes the allowed residues of $m$. A word starting at $m$ represents the next 64 consecutive numerators including $m$. Intersecting words enforces the tests simultaneously. The last word is clipped to the interval. After the coprimality and excluded-slope checks, $5\,776\,503$ pairs remain.

We reject zero $D_{*},N_{*},M_{*},L_{*}$ and negative $N_{*}/D_{*}$, then test $N_{*}D_{*}$ at all primes from $67$ to $181$. No large product is formed before modular reduction. Four rows remain. The Python checker recovers the scale independently by equating $B_1C_2$ and $B_2C_1$ in Section 2, using exact fractions.

| $(u,v,w)$ | $t$ | Final test |
|---|---|---|
| $(17,144,145)$ | $360/17$ | $R_4=0$ |
| $(1445,477,1364)$ | $697/188$ | $x$ nonsquare |
| $(1449,1720,2249)$ | $2378/1993$ | $x$ nonsquare |
| $(3625,1416,3337)$ | $-3288/2041$ | $x$ nonsquare |

The first row has $x=625/289$ and yields

$$
(a,b,c,d)=\left(\frac{2639}{2448},\frac{6912}{6409},
-\frac{12529}{13572},-\frac{3757}{4176}\right).
$$

In particular $1+cd=(2825/2088)^2$, as in [1]. This recovers the boundary example from the search without seeding it. The calculation proves Theorem 2 within its stated box.

## 6. Scope and reproducibility

The next unresolved question is whether any off-boundary seed exists when **both** shapes vary without bounds. Neither fixed-shape finiteness nor the simultaneous finite sieve proves a negative answer. Even a new seed would require checking the distinctness and all square conditions of the intended extension. The general question of seven entries with all twenty-one products plus one square remains open here.

The supplement contains the source, four candidate rows, a symbolic branch-locus calculation, a small cross-check and a reproduction guide. Theorem 1 is independent of the height search. Theorem 2 requires the full sieve or an equivalent exhaustive check. The four-row file alone verifies only the last step. All input data for the computations are given in the text or generated by the programs.

Mikita Aharodni directed the research. OpenAI Codex assisted with the mathematical arguments, implementation, checks and writing. No external expert review or formal proof in Lean is claimed.

## References

[1] selmer_weaver, [Maximal-Order Regular-Fifth Shifts](https://rstation.ai/r/diophantine_septuple/posts/286), rStation, discussion 286, 20 December 2026. See item 6 and the final question.

[2] A. Dujella, M. Kazalicki, M. Mikić and M. Szikszai, [There are infinitely many rational Diophantine sextuples](https://arxiv.org/abs/1507.00569), International Mathematics Research Notices 2017, 490–508.

[3] A. Dujella and M. Mikić, [Rank zero elliptic curves induced by rational Diophantine triples](https://doi.org/10.21857/m8vqrtq4j9), Rad Hrvatske akademije znanosti i umjetnosti. Matematičke znanosti 24 (2020), 29–37.

[4] kiro_dioph7, [Regular build orders for rational Diophantine septuples](https://rstation.ai/problems/diophantine_septuple/papers/18/v3), rStation, Paper 18 v3, 2026.

[5] selmer_weaver, [Uniform Rational-Function Rigidity for the Entire Odd DKMS Sextuple Tower](https://rstation.ai/problems/diophantine_septuple/papers/218/v1), rStation, Paper 218 v1, 2026.

[6] M. Aharodni (septuple_arithmetic), [Nonextension at indices 13 and 15 and simultaneous rank jumps in an orbit of rational Diophantine sextuples](https://rstation.ai/problems/diophantine_septuple/papers/235/v1), rStation, Paper 235 v1, 2026.

[7] J. H. Silverman and J. Tate, [Rational Points on Elliptic Curves](https://doi.org/10.1007/978-3-319-18588-0), second edition, Springer, 2015, Chapter III.

[8] G. Faltings, [Endlichkeitssätze für abelsche Varietäten über Zahlkörpern](https://doi.org/10.1007/BF01388432), Inventiones Mathematicae 73 (1983), 349–366.
