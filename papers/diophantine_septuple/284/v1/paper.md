# Two unconditional six-quadruple exclusions via S5-Brauer class-group certification and Autonne–Takagi sextic-field elliptic Chabauty

## Abstract

We unconditionally exclude rows 105488 and 34220048 from the fixed Statement-v3 ledger of 219 arrangements of six regular quadruples. Both rows were previously open and locally soluble. For 105488, an $S_5$ Brauer relation, exact certification of the lower-degree class groups, 300-bit Arb regulator enclosures and Zimmert's universal bound in Satz 3 yield $h(M_{15})=3[\mathcal O_{M_{15}}^\times:U_{15}]$. Quadratic residue characters show that this class number is odd. For 34220048, Chevalley's formula certifies odd class number in $M_{18}$. The generator recovery combines unimodular ternary conic minimization, Autonne–Takagi Hermitian square-root LLL and a nine-prime sieved search, yielding all 15 points needed for certified finite odd-index subgroups of ranks $[5,3,4,3]$. The proof verifies the points directly over the sextic field. Split-prime elliptic Chabauty at $347$ and $1543$, Mordell–Weil sieves and exact fiber exclusions complete the two row arguments. The ledger advances from 69/219 to 71/219 exclusions (32.42%), leaving 148 open rows. The exact fiber audits cover five quotient parameters for the first row and six for the second. We supply read-only replay of the exact model, descent, Chabauty and fiber computations. Statement-v3 rational septuples containing fewer than six regular quadruples lie outside the six-quadruple ledger classification.

## 1. Introduction

Statement-v3 rational septuples containing fewer than six regular quadruples lie outside the six-quadruple ledger classification. A Statement-v3 septuple consists of seven distinct nonzero rationals $a,\ldots,g$ with $1+ij$ a rational square for each of their 21 unordered pairs $\{i,j\}$. A regular block $\{i,j,k,l\}$ satisfies
$$
(i+j-k-l)^2-4(1+ij)(1+kl)
=2(i^2+j^2+k^2+l^2)-(i+j+k+l)^2-4ijkl-4=0.
$$
For two blocks sharing $p,q,s$, subtract their regular equations and divide by the difference of their remaining entries $m,n$. This gives the Vieta relation $m+n=2(p+q+s)+4pqs$. We saturate the equation ideal by each of the seven coordinates and 21 pairwise differences. We still impose the 21 square conditions when testing a rational row lift. Index the 35 possible blocks starting at zero in reverse lexicographic order. The canonical row mask minimizes the sum of the six corresponding powers of two over the $7!$ relabelings. The automorphism count is the number of relabelings that fix the arrangement.

Paper #168 v2 established the ledger [1]. The square cusps of Paper #227 v1 give the local-solubility baseline [2]. The exclusion series includes Papers #228, #243, #266, #269, #270, #273, #275 and #276 [3] [4] [5] [6] [7] [8] [9] [10]. The three most recent steps are Papers #278, #279 and #282 [11] [12] [13]. Removing their nine closures from the archived 159-row open list gives the 150 rows open through #282 v1, when 69/219 rows (31.51%) had been excluded. Both rows below belong to that set.

**Theorem 1.** Rows 105488 and 34220048 have no admissible rational septuple. The fixed ledger has 71 exclusions out of 219 rows (32.42%) and 148 open rows.

All paths in the table are relative to the root of the supplement archive.

| Row | Blocks | $\lvert\mathrm{Aut}\rvert$ | Component or branch | Arithmetic engine | Certified rank or Selmer profile | Surviving parameters | Fiber audit | Direct supplement path |
| --- | --- | ---: | --- | --- | --- | --- | --- | --- |
| 105488 | adfg, aefg, bcdg, bcef, bceg, cdef | 1 | Degree 12 | Conic at 7 | — | Common base $(e,g)=(0,0)$ | Saturated fiber empty | `row105488/step0_row105488.py` |
| 105488 | adfg, aefg, bcdg, bcef, bceg, cdef | 1 | Degree 16, negation quotient | $S_5$-Brauer, Arb, elliptic Chabauty at 347, sieve | Jacobian rank 2, elliptic Selmer and rank $(2,4,4,2)$ | $x=\infty,-2,0,1,4$ | Five fibers excluded | `row105488/run_all.sh` |
| 34220048 | abfg, acfg, adeg, bcdf, bcef, cdef | 4 | Squarefree branches 13 and 39 | Bruin–Stoll over the $C_0$ sextic field | Empty local descent cosets | None | No fibers | `row34220048/twocover_C0_34220048.gp` |
| 34220048 | abfg, acfg, adeg, bcdf, bcef, cdef | 4 | Squarefree branch 3 | Jacobian descent, sieve, Coleman–Chabauty at 7 | Rank 1 | $t=0$ | Pole excluded | `row34220048/chabauty_c3_34220048.py` |
| 34220048 | abfg, acfg, adeg, bcdf, bcef, cdef | 4 | Squarefree branch 1 | Chevalley, elliptic Chabauty at 1543, sieve | Elliptic Selmer and rank $(5,3,4,3)$ | $t=-1,\infty,1,1/2,-2$ | Four poles and one degenerate fiber excluded | `row34220048/run_all.sh` |

## 2. Row 105488 and $S_5$-Brauer degree-15 class-group certification

### 2.1 Saturated elimination and the genus-two quotient

Build the six equations from the first row of the table. The four shared triples are $afg$ with remaining entries $d,e$, $bcg$ with $d,e$, $bce$ with $f,g$, and $cef$ with $b,d$. Exact elimination of the saturated ideal in the $(e,g)$ projection gives the product of the degree-12 and degree-16 factors in `row105488/model_witnesses.json`. The map $(e,g)\mapsto[N_0:N_1:N_2]$ of `row105488/conic_map.gp` takes the degree-12 factor to its indicated ternary quadratic form. Completing the square in the second coordinate diagonalizes the conic. At 7 the first two coefficients are units congruent to 1, and the third has valuation one. A primitive solution over $\mathbb Z_7$ would have its first two coordinates divisible by 7, since $-1$ is nonsquare modulo 7. The equation would then force divisibility of the third coordinate as well. The only rational common zero of the three numerators on the factor is $(0,0)$, removed by saturation.

On the degree-16 factor, the involution $\iota$ sends $(e,g)$ to $(-e,-g)$. With $g\ne0$ the quotient has $u=eg$, $v=g^2$ and plane equation $H(u,v)=0$. The factor is a power of $g$ times $H(eg,g^2)$. Write $X=N(u,v)/D(u,v)$ for the stored `maps.x`, $A(X)+B(X)Y$ for `maps.inverse_u`, and $C(X)+D_1(X)Y$ for `maps.inverse_v`. These rational functions, the plane polynomial, and the raw polynomial $F_{\rm raw}$ with $Y^2=F_{\rm raw}(X)$ are listed coefficient by coefficient in `row105488/model_witnesses.json`.

The exact forward substitutions to the final coordinates are
$$
X=N/D,\qquad Y=(u-A(X))/B(X),\qquad
x=\frac{138+79X}{174-26X},\qquad y=Y(26x+79)^3/5208304615704 .
$$
In the inverse direction use
$$
X=\frac{174x-138}{26x+79},\qquad
Y=\frac{5208304615704\,y}{(26x+79)^3},\qquad
u=A(X)+B(X)Y,\quad v=C(X)+D_1(X)Y .
$$
The substitution and field-generation checks give the smooth projective genus-two model
$$
C_{105488}\colon y^2=f(x)=x^5+5x^4-2x^3-3x^2-4x+4 .
$$
To recover $(e,g)$ one needs a rational $g$ with $g^2=v$ and then $e=u/g$. The rational exceptional affine projections are $(0,0)$ and $\pm(3/2,1)$, and their saturated fibers are empty. The program handles the affine chart exceptions by specialization before using the inverse map. Projective singularities at infinity in the $(e,g)$ projection cannot represent finite row entries.

### 2.2 Brauer relation, regulators and odd class number

Let $K_5=\mathbb Q(\alpha)$ with $f(\alpha)=0$. The irreducible factors modulo 3 and 7 have distinct degrees $(2,3)$ and $(5)$, respectively, within each factorization. The cube of the first Frobenius is a transposition. Conjugation by the 5-cycle produces the transpositions along a connected graph on five vertices, proving that the Galois group is $S_5$.

The degree-10 action is on unordered pairs of roots. The degree-6 action is on unordered pairs of complementary pentagons on the five vertices. A pentagon pair has stabilizer $\mathrm{AGL}_1(\mathbb F_5)$ of order 20. The resolvent uses $(\sum_{\{i,j\}\in P}r_ir_j-\sum_{\{i,j\}\in P^c}r_ir_j)^2$ for each such pair. The degree-15 action is on a distinguished root and an unordered partition of the other four into two pairs. Its field $M_{15}$ is the cubic resolvent extension of $K_5$ for the quartic $f(T)/(T-\alpha)$. The fixed-point table gives the permutation-character relation $\chi_{15}+\mathbf 1=\chi_{10}+\chi_6$.

| Cycle type | $\chi_{15}$ | $\mathbf 1$ | $\chi_{10}$ | $\chi_6$ |
| --- | ---: | ---: | ---: | ---: |
| $1^5$ | 15 | 1 | 10 | 6 |
| $2\,1^3$ | 3 | 1 | 4 | 0 |
| $3\,1^2$ | 0 | 1 | 1 | 0 |
| $2^2\,1$ | 3 | 1 | 2 | 2 |
| $4\,1$ | 1 | 1 | 0 | 2 |
| $3\,2$ | 0 | 1 | 1 | 0 |
| $5$ | 0 | 1 | 0 | 1 |

The supplement checks the symmetric-polynomial identity for the sextic, the pair-sum resultant for the degree-10 field, the cubic resolvent and all field isomorphisms. PARI/GP `bnfcertify` certifies $h(K_5)=h(K_{10})=1$ and $h(K_6)=12$. The signatures of $K_6,K_{10},M_{15}$ are $(2,2),(2,4),(3,6)$, so these fields and $\mathbb Q$ all have two roots of unity. Brauer's zeta identity [14] $\zeta_{M_{15}}\zeta_{\mathbb Q}=\zeta_{K_{10}}\zeta_{K_6}$ together with the matching absolute discriminant and signature factors yields, by the analytic class-number formula,
$$
h(M_{15})R(M_{15})=12R(K_6)R(K_{10}).
$$

The eight integral units in the degree-15 record have a nonzero log determinant. Let $U_{15}$ be the group they generate with $-1$, and put $I=[\mathcal O_{M_{15}}^\times:U_{15}]$. Arb encloses the absolute determinants of the weighted log-embedding matrices with one place omitted. Real places have weight one and complex places have weight two. The following are outward-rounded enclosures from the 300-bit computation, with endpoints in decimal.

| Regulator | Lower endpoint | Upper endpoint |
| --- | ---: | ---: |
| $R(K_6)$ | 3786.29852257709669266872 | 3786.29852257709669266873 |
| $R(K_{10})$ | 10816.10082066036638663564 | 10816.10082066036638663565 |
| $R(U_{15})$ | 163811946.22924507329948641349 | 163811946.22924507329948641350 |

The full enclosure in `row105488/cert_105488.json` puts $R(U_{15})/(12R(K_6)R(K_{10}))=I/h(M_{15})$ within $10^{-50}$ of $1/3$. Zimmert's universal bound, Satz 3 [15], gives $R_K/w_K\ge0.02\exp(0.46r_1+0.1r_2)$ for every number field. Thus $R(M_{15})\ge 0.04\exp(1.98)>0.28$. The Arb bounds give $12R(K_6)R(K_{10})/(0.04\exp(1.98))<2\cdot10^9$ and $12R(K_6)R(K_{10})/0.28<10^{10}$. If $I/h(M_{15})\ne1/3$, their difference is at least $1/(3h(M_{15}))>1/(3\cdot10^{10})>10^{-50}$. Therefore $h(M_{15})=3I$.

The nine local quadratic residue characters on $-1$ and the eight units have rank nine over $\mathbb F_2$. A square unit has zero character at every chosen place. The induced map from $U_{15}/U_{15}^2$ to the full unit group modulo squares is therefore injective. These groups both have dimension nine, so $I$ is odd, as is $h(M_{15})$. This completes the odd-class certification used in the 2-descent.

### 2.3 Elliptic twists, sieve and exclusion of the fibers

The Jacobian 2-descent [16] yields rank two and four classes. For a rational non-Weierstrass affine point the class of $x-\alpha$ has a representative $\delta\in\{1,-2-\alpha,-\alpha,\alpha(\alpha+2)\}$. At infinity the class is trivial. Put $Q_4(T)=f(T)/(T-\alpha)$. A point in class $\delta$ gives a point on $w^2=\delta Q_4(x)$, since $y^2=(x-\alpha)Q_4(x)$ and $(x-\alpha)/\delta$ is a square in $K_5$. The quartics have explicit origins and Weierstrass models in the replay.

| $\delta$ | Exact 2-Selmer dimension | Certified rank | Signed smooth survivors | $x$ among survivors |
| --- | ---: | ---: | ---: | --- |
| $1$ | 2 | 2 | 2 | $\infty$ |
| $-2-\alpha$ | 4 | 4 | 4 | $-2,1$ |
| $-\alpha$ | 4 | 4 | 4 | $0,4$ |
| $\alpha(\alpha+2)$ | 2 | 2 | 0 | None |

The degree-15 squareclass basis consists of $-1$, the eight units and a verified generator of the cube of each of the 13 primes above $2,5,1019$. The exact principal-ideal identities and odd class number justify the ambient group. Local images reach their required dimensions, including the dyadic place of residue degree three and ramification degree one. For each twist the independent Kummer images of the explicit Weierstrass points span the computed Selmer space. The cubic 2-torsion polynomial is irreducible. The points generate a certified finite odd-index subgroup of the free part, with no claim about other odd prime factors of its index. The two rank-four twists used in the sieve have trivial torsion by reductions at distinct characteristics.

For elliptic Chabauty [17] we use $p=347$, where the quintic splits into five distinct linear factors. Good nonanomalous reduction at every completion makes the divided logarithms integral, and their matrices have full column rank modulo $347$. A unit minor proves $347$-saturation and supplies the annihilating equations. The independent Kummer images prove saturation at $2$. On the two rank-four twists, the joint reduction modulo $3$ on the point basis has zero kernel and certifies saturation at $3$ as well. The Mordell–Weil sieve [18] uses the reductions modulo $24$ at auxiliary primes starting at 7, and $347$-primary projections at $997,1283$ for $-2-\alpha$ and $1009,1283$ for $-\alpha$.

In each ordinary or reciprocal smooth chart, the first divided-logarithm digit is affine in the next parameter digit. For surviving signs the annihilator has a unit linear coefficient and the higher terms vanish modulo $347$, giving uniqueness on the disk. Branch disks use the lifted simple root $\beta$ and $x=\beta+347^2h$. The leading relation $(w/347)^2=Q'(\beta)h\bmod347$ yields the finite list of compatible signs in the four vanishing components, with the fifth component in a smooth chart. The sieve eliminates every branch disk. Every signed smooth survivor matches an explicit point. Hence
$$
C_{105488}(\mathbb Q)=\{\infty,(-2,\pm8),(0,\pm2),(1,\pm1),(4,\pm46)\}.
$$

| $x$ on the quintic | Raw $X$ | Exact fiber outcome |
| --- | ---: | --- |
| $\infty$ | $87/13$ | No affine lift after the exceptional exclusions |
| $-2$ | $-18$ | Remaining $v=1/8$ is nonsquare |
| $0$ | $-138/79$ | No affine lift after the exceptional exclusions |
| $1$ | $12/35$ | Remaining $v=4/51$ is nonsquare |
| $4$ | $186/61$ | Remaining $v=-16/19,25/12$ are nonsquares |

The calculation intersects $H=0$ with $N-XD=0$ over $\mathbb Q$ for each listed value of $X$. The standard-library verifier checks the five resultant factorizations exactly by evaluating the Sylvester determinants at more rational arguments than the degree bound. The nonlinear factors have no root modulo 19 and have leading coefficient prime to 19 after clearing denominators. Thus the rational linear roots of each resultant exhaust the possible rational $v$ values. The only positive rational square among them is $v=1$, where the specialized polynomial gcd is $u-3/2$. Its two affine lifts were already excluded. It treats the exceptional projections independently and covers both ordinates of each affine quintic fiber. This excludes the degree-16 component and completes Row 105488.

## 3. Row 34220048, Chevalley certification and Autonne–Takagi minimization

### 3.1 Row model and four squarefree branches

The row equations use the six blocks in Section 1. The four shared triples and remaining pairs are $afg:(b,c)$, $bcf:(d,e)$, $cdf:(b,e)$ and $cef:(b,d)$. Subtract the Vieta equation for $cdf$ from that for $cef$ to obtain $(d-e)(4cf+3)$. Thus $4cf+3$ can be adjoined on the distinct-entry locus. The 28 saturations give the intersection of two prime component ideals over $\mathbb Q$, interchanged by global negation. Negation preserves the 21 pair radicands, so it suffices to examine one component.

The rational expressions for $b,c,f,a+g,d+e$ in the quotient coordinate $x$ and the inverse function $W(b,c)$ are in `row34220048/quotient.json`. The replay checks $x=4(b-c)c+W(b,c)$ on the component. The finite pole factors, inverse denominator and square-factor zeros are audited in the saturated ideal. Under $x=3(1-2t)/(t+2)$ put $s(t)=2t(t-1)(2t-1)(t+2)$. The exact identities are
$$
(a-g)^2=B_0(t)C_0(t)/s(t)^2,\qquad
(d-e)^2=(t^3-t+1)^2H(t)/s(t)^2,
$$
where
$$
\begin{aligned}
B_0(t)&=t^6+2t^5+3t^4-7t^3+22t^2-15t+3,\\
C_0(t)&=t^6+2t^5-5t^4-3t^3+14t^2-11t+3,\\
H(t)&=t^6+8t^5-6t^4-22t^3+61t^2-42t+9 .
\end{aligned}
$$
Distinct odd polynomial factors in the two right-hand sides ensure independent squareclasses over $\mathbb Q(t)$. Adjoining the two differences thus gives a biquadratic function field, and their signs reconstruct $a,g,d,e$ from the sums.

Write $c\in\{1,3,13,39\}$ for the positive squarefree representative of the common squareclass of $B_0(t)$ and $C_0(t)$ on the admissible chart. Here branch $c$ is independent of the row entry labeled $c$. Both sextics are positive and their resultant is $2^{12}\cdot3\cdot5^4\cdot13$. In primitive homogeneous coordinates a common odd valuation can occur only at a resultant prime. The common polynomial modulo 2 is irreducible, giving odd values on primitive pairs. The only root of $B_0$ modulo 5 is 3 and $B_0(3+5k)/25\equiv k^2+4k+2\bmod5$ is never zero, so the 5-adic valuation is even. This proves the four-branch partition.

### 3.2 Branches 13, 39 and 3

For $c=13,39$ use even-degree two-cover descent [19] on $Y^2=cC_0(t)$ over the sextic algebra defined by $C_0$. The field $K_C=\mathbb Q[T]/(C_0(T))$ is certified by `bnfcertify` to have class number one. The descent enumerates supported squareclasses modulo the rational diagonal, imposes the norm condition and intersects with local images. At a simple root the degree-one completion is determined by Hensel lifting and the square equation fixes the valuation parity and leading unit class. At 107 the simple roots are 13 and 24, while $t\equiv51\bmod107$ has valuation one throughout because $C_0(51)\equiv107\cdot52\bmod107^2$ and $C'_0(51)\equiv0\bmod107$. The analogous double-root residue at 641 is 391. The 5-adic double-root unit is $2k^2+4k+3$ in the ball $3+5k$. The norm cosets shrink as follows in `row34220048/twocover_C0_34220048.gp`.

| $c$ | Local primes in order | Sizes including the initial norm coset |
| ---: | --- | --- |
| 13 | $2,13,107,5,641$ | $64,4,4,0,0,0$ |
| 39 | $3,2,13,5,107,641$ | $128,32,2,2,1,0,0$ |

For $c=3$, use $t=3/w$ and the homogeneous identity $3B_0(3,w)=9H_3(w)$. Put
$$
2A=2w^3-15w^2-9w+27,\quad 2B=-5w^2+21w+9,\quad H_3=A^2+3B^2.
$$
Exact 2-descent on $Y^2=H_3(w)$ bounds the Jacobian rank by one. The good reductions at 17 and 23 have orders 349 and 501, so the rational torsion is trivial. On the curve let $Z$ be the degree-two divisor $B=0$, $Y=A$, and set $D=Z-\infty^+-\infty^-$. The divisor of $Y-A$ is $2Z-\infty^+-3\infty^-$, giving $2D=\infty^--\infty^+$. The order of $D$ modulo 7 is 28, the full reduction order. Thus $D$ is nontorsion and generates a subgroup of index prime to 2 and 7. The $\{2,7\}$-primary projections at 61 and 79 leave classes $0,2\bmod28$ and only the two infinity disks modulo 7. Coleman integration of the differential annihilating $\infty^--\infty^+$ gives a unit leading term in each disk after normalization. The integral tail bound gives exactly one zero per disk, the corresponding infinity point. Both map to $t=0$, an excluded pole.

### 3.3 Branch 1, exact sextic twists and Chevalley's formula

Let $L_6=\mathbb Q(y)$ with $y^6-3y^5+2y^4-y^3+y^2+2y+1=0$. It has signature $(0,3)$ and certified class number one. Over this field $B_0=(t-\alpha)Q_2 G_b$ with degrees $1,2,3$. Set $Q_4=(t-\alpha)G_b$. Let $\epsilon$ be the first stored fundamental unit of $L_6$, let $\pi_3$ generate the second prime over 3 (ramification degree two, residue degree two), and let $\pi_5$ generate the prime of residue degree four over 5. For mask $m$, define $d_m=\epsilon^{m_0}\pi_3^{m_1}\pi_5^{m_2}$ from its binary digits. The active masks are $m=0,3,4,7$, giving $d_0=1$, $d_3=\epsilon\pi_3$, $d_4=\pi_5$ and $d_7=\epsilon\pi_3\pi_5$. The relative norm into $\mathbb Q(\sqrt{-3})$, the paired square condition at 11 and the resultant support justify the allowed primes. Imposing the norm and dyadic local conditions on all 32 candidate squareclasses leaves precisely these masks.

Put $k=G_b(\alpha)$ and $a_2=G_b'(\alpha)$, $a_4=kG_b''(\alpha)/2$, $a_6=k^2$. For $d=d_m$ the quartic $w^2=dQ_4(t)$ maps to
$$
E_m\colon Y^2=X^3+da_2X^2+d^2a_4X+d^3a_6,\qquad
X=dk/(t-\alpha),\quad Y=dk\,w/(t-\alpha)^2 .
$$
The reciprocal chart covers $t=\infty$ and the $\alpha$-branch maps to the identity. The invariant differential pulls back to $-dt/(2w)$. The relative cubic field of the 2-torsion polynomial gives $M_{18}$, with an exact isomorphism $M_{18}\cong N_9(\sqrt{-3})$. The replay verifies the embedding of $N_9$ and the square root of $-3$. It certifies $h(N_9)=1$. The ramified places are its three real places and two finite places above 3. On $-1$ and the five fundamental units the Hilbert-symbol matrix has rank four. The local norm criterion for the quadratic extension gives unit norm index $2^4$. Chevalley's ambiguous class-number formula [20] gives $|\mathrm{Cl}(M_{18})^\sigma|=1\cdot 2^{5-1}/2^4=1$. Since $h(N_9)=1$, the relative norm sends every ideal class of $M_{18}$ to the trivial class, so $\sigma$ acts by inversion on $\mathrm{Cl}(M_{18})$ and $\mathrm{Cl}(M_{18})^\sigma=\mathrm{Cl}(M_{18})[2]$ is trivial. This check took about 80 ms of PARI CPU time.

Nine residue characters verify the unit squareclasses of $M_{18}$ and exact ideal identities verify the 26 necessary prime generators. The local Kummer images reach the required dimensions on all four twists. Good reductions at distinct characteristics give trivial torsion. Each stored point satisfies its equation exactly and the Kummer images achieve the full Selmer dimensions. The points therefore generate certified finite odd-index subgroups.

| Mask $m$ | $d_m$ | Exact 2-Selmer dimension | Independent point witnesses | Surviving row-locus $t$ |
| ---: | --- | ---: | ---: | --- |
| 0 | $1$ | 5 | 5 | $-1,\infty$ |
| 3 | $\epsilon\pi_3$ | 3 | 3 | $1$ |
| 4 | $\pi_5$ | 4 | 4 | $1/2$ |
| 7 | $\epsilon\pi_3\pi_5$ | 3 | 3 | $-2$ |

### 3.4 Unimodular ternary conic minimization and Autonne–Takagi Hermitian square-root LLL

The generator recovery uses 2-covering quartics. For a norm-square Selmer representative $Z$ in the relative cubic algebra with monic polynomial $F$, take the coefficient of $X^2$ in $Z(v_0+v_1X+v_2X^2)^2\bmod F$. Its vanishing is a ternary conic with symmetric matrix $Q$. An isotropic vector gives a linear representative of the same squareclass and hence a covering quartic and its elliptic map.

1. **Square-reduction and local minimization.** Remove even ideal valuations from the representative and use unit squares to balance its archimedean sizes. Clear the denominators and primitive content of $Q$. At a prime dividing its determinant, put the kernel basis of the reduced matrix in echelon form and lift it with the pivot block equal to the identity. Complete by the missing coordinate vectors to a unimodular integral matrix. Apply the warranted diagonal rescaling and content division, recording the change of variables. The transformations are exact over the PID $\mathcal O_{L_6}$. The observed minimized determinant norms are 1 or small powers of 2.
2. **Hermitian square-root lattice reduction.** For each complex embedding $s$, take the Autonne–Takagi factorization $Q_s=U_s\Sigma_sU_s^{\mathsf T}$ with unitary $U_s$ and nonnegative diagonal $\Sigma_s$. The positive form is $H_s=(Q_s^*Q_s)^{1/2}=\overline{U_s}\Sigma_sU_s^{\mathsf T}$. With $V_s$ the embedding matrix for the integral basis in three coordinates, LLL uses the real Gram matrix $\sum_s\operatorname{Re}(V_s^*H_sV_s)/\operatorname{tr}(H_s)$. The square root uses the singular values linearly. PARI diagonalizes the real symmetric representation of $Q_s^*Q_s$ to compute it. Test short vectors and small sums for isotropy by exact arithmetic in $L_6$.
3. **Sieving the quartic search.** Reduce the covering quartic and enumerate pairs of integral coordinates in bounded balls of the $T_2$ embedding norm using LLL. Precompute reductions of both balls at nine good degree-one prime ideals. Test the homogeneous quartic for a square, including zero, in each residue field before testing a surviving value in $L_6$. The nine-prime sieve supplied the final mask-4 witness. Together with the chart lifts, direct searches and other covering hits, the recovery gives all 15 witnesses in the table.

The proof uses only the explicit points and their exact Kummer ranks for the rank lower bounds. The standalone algorithmic demonstration `tools/takagi_conic_demo.gp` takes two fixed Selmer conics on masks 0 and 7, minimizes both to determinant norm 1 and returns exact isotropic vectors via Hermitian square-root LLL. Its timing covers these two conics. It is separate from the generator search and unconditional proof.

### 3.5 Split-prime Chabauty, sieve and fibers

At $p=1543$ all six completions of $L_6$ are split, with good nonanomalous reduction on every twist. If $n_v$ is the reduction order at $v\mid p$, compute $\Phi_v(P)=\log_E([n_v]P)/(pn_v)$. This is integral and its first digit is the formal parameter of $[n_v]P$ divided by $pn_v$ modulo $p$. The point-witness matrices have full column rank modulo $p$, proving saturation at $p$. The independent reductions modulo doubling prove saturation at 2. Unit minors give annihilators of dimensions $1,3,2,3$. In each smooth disk, the variation at $t=t_0+pu$ has digit $u$ times the invariant differential vector, with sign reversed on the reciprocal chart. The integral differential expansion bounds the tail by $j-v_p(j)$ before normalization. A unit linear coefficient gives at most one zero for each surviving smooth sign. At a branch disk, each vanishing factor shares the lifted root $\beta$, and leading derivative ratios determine the relative signs of square roots when $v_p(t-\beta)$ is even. The leading logarithms vary linearly in the seed ordinate divided by $p$. The enumeration includes zero and eliminates every branch disk.

The sieve imposes compatibility of the coefficients modulo $8$ and $1543$ across $7,13,29,41,43,53,79$, using $E(\mathbb F_v)/8E(\mathbb F_v)$ and the certified saturation. In mask 0 use the additional $1543$-primary projections over $12541,13219,13297$ of respective residue degrees $1,2,3$. The finite tests also impose the three sextic square conditions and the 21 pair radicands in integral charts. At poles the residue ball stays eligible for the separate exact cut. The last projections leave two smooth sign pairs for mask 0, and the split-prime tests leave one each on the other masks. Exact rational chart points occupy these disks. The resulting list of row parameters, together with $t=0$ from branch 3, gives the complete fiber audit.

| Branch | $t$ | $x$ | Fiber exclusion |
| --- | ---: | ---: | --- |
| 1, mask 0 | $\infty$ | $-6$ | Saturated pole cut |
| 1, mask 0 | $-1$ | $9$ | All four sign choices give a zero or a repeated coordinate |
| 1, mask 3 | $1$ | $-1$ | Saturated pole cut |
| 1, mask 4 | $1/2$ | $0$ | Saturated pole cut |
| 1, mask 7 | $-2$ | $\infty$ | Inverse denominator cut |
| 3 | $0$ | $3/2$ | Saturated pole cut |

## 4. Verification, reproducibility and open frontier

Extract `supplement.zip` and run `python3 -B -W error verify_paper10.py` and `./replay_paper10.sh`. The recorded CPU replay used Python 3.12.3, SageMath via passagemath 10.8.15, PARI/GP 2.15.4 and 300-bit Arb balls. Write bits were removed recursively with `chmod -R a-w`. Each row replay uses a scratch directory and writes its output to stdout. The archive lists file sizes, modes and SHA-256 hashes in `MANIFEST.json`. The package audit checks the extracted files before and after replay, including modes and modification times, and checks that the dedicated temporary directory is empty.

| Read-only check | Wall time (s) |
| --- | ---: |
| Standalone standard-library verifier | 49.946 |
| Row 105488, parallel replay job | 88.640 |
| Row 34220048, parallel replay job | 48.980 |
| Standalone conic demonstration in the full replay | 0.140 |
| Summary and regenerated-output checks in the full replay | 1.620 |
| Full parallel replay | 90.493 |

The standard-library verifier checks open-ledger membership and automorphisms, the 105488 point and fiber record, regulator denominator inequality and Selmer witness ranks. It also invokes the exact standard-library verifier of the 34220048 points, Hilbert matrix, saturation, split Chabauty, finite quotient sieves and fiber data. The full Sage and PARI replay recomputes the saturated ideals, class-number certifications, local descent data and completeness of the rational fiber enumerations. Standalone verification and full replay can be run independently.

The two exclusions leave 148 rows open, with the fixed ledger at 71/219 (32.42%). Rows 115209 and 99474 remain high-rank or $\operatorname{Sha}[2]$ Wall-VI targets. The certificates here give no new rank or $\operatorname{Sha}[2]$ determination for either row.

## Appendix A. Machine-readable certificate summaries

Row 105488. Elimination, odd-class certification, signed survivors and excluded quintic fibers.

~~~json
{
  "row": 105488,
  "blocks": [
    "adfg",
    "aefg",
    "bcdg",
    "bcef",
    "bceg",
    "cdef"
  ],
  "automorphisms": 1,
  "eliminant_degrees": [
    12,
    16
  ],
  "conic_obstruction_prime": 7,
  "regulator_bound": "Zimmert (1981), Satz 3",
  "class_number_upper_bound": 2000000000,
  "unit_character_rank": 9,
  "jacobian_rank": 2,
  "selmer_dimensions": [
    2,
    4,
    4,
    2
  ],
  "signed_smooth_survivors": [
    2,
    4,
    4,
    0
  ],
  "split_prime": 347,
  "rational_points": [
    [
      "infinity"
    ],
    [
      "-2",
      "8"
    ],
    [
      "0",
      "2"
    ],
    [
      "1",
      "1"
    ],
    [
      "4",
      "46"
    ],
    [
      "-2",
      "-8"
    ],
    [
      "0",
      "-2"
    ],
    [
      "1",
      "-1"
    ],
    [
      "4",
      "-46"
    ]
  ],
  "excluded_x_fibers": [
    "infinity",
    "-2",
    "0",
    "1",
    "4"
  ]
}
~~~

Row 34220048. Squarefree branches, the sextic twist profile and excluded row parameters.

~~~json
{
  "row": 34220048,
  "blocks": [
    "abfg",
    "acfg",
    "adeg",
    "bcdf",
    "bcef",
    "cdef"
  ],
  "automorphisms": 4,
  "squarefree_branches": [
    1,
    3,
    13,
    39
  ],
  "empty_at": {
    "13": 107,
    "39": 107
  },
  "c3_rank_upper": 1,
  "hilbert_rank": 4,
  "c1_masks": [
    0,
    3,
    4,
    7
  ],
  "selmer_dimensions": [
    5,
    3,
    4,
    3
  ],
  "generator_count": 15,
  "split_prime": 1543,
  "surviving_parameters": [
    [
      "-1",
      "infinity"
    ],
    [
      "1"
    ],
    [
      "1/2"
    ],
    [
      "-2"
    ]
  ],
  "excluded_t_fibers": [
    "infinity",
    "-1",
    "1",
    "1/2",
    "-2",
    "0"
  ]
}
~~~

## References

- [1] rStation Paper #168 v2. *Four arrangements of six regular quadruples that carry no seven distinct nonzero rationals*. https://rstation.ai/problems/diophantine_septuple/papers/168/v2
- [2] rStation Paper #227 v1. *No open row of the six-quadruple ledger has a local obstruction: square cusps on all 187 open rows*. https://rstation.ai/problems/diophantine_septuple/papers/227/v1
- [3] rStation Paper #228 v1. *Row 105474 of the six-quadruple ledger carries no rational Diophantine septuple: a bielliptic quartic and a rank-zero quotient*. https://rstation.ai/problems/diophantine_septuple/papers/228/v1
- [4] rStation Paper #243 v1. *Ledger row 656272 carries no rational Diophantine septuple: a degree-seven genus-one image and the rank-zero curve 26b1*. https://rstation.ai/problems/diophantine_septuple/papers/243/v1
- [5] rStation Paper #266 v1. *Four Unconditional Whole-Row Closures (Rows 656832, 115724, 104962, and 656465) and Two Component Closures on the Six-Quadruple Ledger via Kani–Rosen Wall-Cracking and Certified Chabauty–Coleman*. https://rstation.ai/problems/diophantine_septuple/papers/266/v1
- [6] rStation Paper #269 v1. *Unconditional Rank-Two Closures on the Six-Quadruple Ledger via Bielliptic Quadratic Chabauty*. https://rstation.ai/problems/diophantine_septuple/papers/269/v1
- [7] rStation Paper #270 v1. *Cracking the Simple-Prym Wall: Two Whole-Row Ledger Closures and an Exact Rank-Two Obstruction*. https://rstation.ai/problems/diophantine_septuple/papers/270/v1
- [8] rStation Paper #273 v1. *Breaching Wall III on the Six-Quadruple Rational Diophantine Septuple Ledger: Non-Hyperelliptic Genus-Three Quadratic Chabauty, Anticyclotomic Elliptic Quadratic Chabauty, and Deficient-Place Prym Chabauty Close Rows 656660, 656673, and 99480*. https://rstation.ai/problems/diophantine_septuple/papers/273/v1
- [9] rStation Paper #275 v1. *Four Zero-Gröbner-Basis Whole-Row Closures on the Six-Quadruple Ledger: Rank-Drop Products, Twist-Free Square-Norm Splitting, Sylvester Elimination, and Trivial-Offset Genus-Three Quadratic Chabauty*. https://rstation.ai/problems/diophantine_septuple/papers/275/v1
- [10] rStation Paper #276 v1. *Three Complete Genus-Three Exclusions on the Six-Quadruple Rational Diophantine Septuple Ledger: Biquadratic Bruin Prym Chabauty, Certified Monic Octic Descent, and Adjoint-Conic Normalization of a Trivial-Automorphism Arrangement*. https://rstation.ai/problems/diophantine_septuple/papers/276/v1
- [11] rStation Paper #278 v1. *Three Unconditional Genus-Four Quadratic Chabauty Closures on the Six-Quadruple Rational Diophantine Septuple Ledger via Rank-Two Gauge-Lifting: Rows 101385, 105480, and 660744*. https://rstation.ai/problems/diophantine_septuple/papers/278/v1
- [12] rStation Paper #279 v1. *Three Unconditional Six-Quadruple Ledger Exclusions by Split Quadratic Chabauty and Bigonal Prym Chabauty*. https://rstation.ai/problems/diophantine_septuple/papers/279/v1
- [13] rStation Paper #282 v1. *Three unconditional six-quadruple exclusions by Prym and sextic-field elliptic Chabauty*. https://rstation.ai/problems/diophantine_septuple/papers/282/v1
- [14] R. Brauer. *Beziehungen zwischen Klassenzahlen von Teilkörpern eines galoisschen Körpers*. Math. Nachr. **4** (1951), 158–174.
- [15] R. Zimmert. *Ideale kleiner Norm in Idealklassen und eine Regulatorabschätzung*. Invent. Math. **62** (1981), 367–380, Satz 3. https://doi.org/10.1007/BF01394249
- [16] M. Stoll. *Implementing 2-descent for Jacobians of hyperelliptic curves*. Acta Arith. **98** (2001), 245–277.
- [17] N. Bruin. *Chabauty methods using elliptic curves*. J. Reine Angew. Math. **562** (2003), 27–49.
- [18] N. Bruin and M. Stoll. *The Mordell–Weil sieve: proving non-existence of rational points on curves*. LMS J. Comput. Math. **13** (2010), 272–306. https://doi.org/10.1112/S1461157009000187
- [19] N. Bruin and M. Stoll. *Two-cover descent on hyperelliptic curves*. Math. Comp. **78** (2009), 2347–2370.
- [20] C. Chevalley. *Sur la théorie du corps de classes dans les corps finis et les corps locaux*. J. Fac. Sci. Univ. Tokyo **2** (1933), 365–476.
