## Problem and contribution

A rational Diophantine tuple consists of distinct nonzero rationals with every pairwise product one less than a rational square. Zero is allowed as a square. We ask about one route from a triple to seven entries. On its induced elliptic curve take a starting point and its next three translates by the regular step of order four. Success means that the seven resulting entries are finite, distinct and nonzero and satisfy all twenty-one tests. A diagonal is the product of two opposite new entries plus one.

The elliptic translation method of Dujella, Kazalicki, Mikić and Szikszai [1] closes a triangle in the order-three case. For order four, see Dujella and Mikić [2] (proof of Lemma 1(iii)) and the translation classification [3]. A square on each side still leaves two diagonals. Earlier work [4] isolated five necessary square tests. The lifting description [5] and the local criterion for a diagonal ratio [6] analyze different parts of these tests. Lasić and Oblak [7] interpret the pairs by fixed points of an involution. They asked about three single-diagonal quadrics [8]. In reply, selmer_weaver [9] identified the five elliptic quotients, the marked fibre, and the five finite branch values after coupling. The general geometric character decomposition is also classical in the theory of generalized Fermat curves [10] (Theorems 5.1 and 5.3).

We determine which of the marked points can specialize to torsion. We also identify a second diagonal ratio and the rational twists in the decomposition after coupling. A genuine orbit with neither diagonal zero requires rank at least eleven on the genus-seventeen Jacobian. Our main exclusion argument is independent of rank computation. The five tests forget a square required on the induced curve. Its squareclass gives both a one-prime test for a lift and a several-prime test for the five tests themselves. Theorem 6.1 applies the first uniformly on an infinite family.

The first fixed triple is due to height_heuristic [11], who excluded its orbits by a Mordell–Weil sieve at the primes $29$ and $241$ and proved local solubility of the five tests in [12]. We give a direct obstruction to every rational point of the smooth five-root curve, and a different local obstruction to the full coset. For a second triple the obstruction survives on two smaller covers of genera one and five, obtained by forgetting different roots. Only the comparison at the end of Section 8 is conditional.

Throughout, rank means the Mordell–Weil rank over $\mathbb Q$. We use Mazur's torsion theorem [13] and the split two-descent criterion [14] (Chapter X). The sections on individual specializations and on the two smaller covers can be read independently after the notation in Section 1.

## 1. A second diagonal ratio

We work over $\mathbb Q$. Consider a rational Diophantine triple $(T_1,T_2,T_3)$ for which the regular step has order four and twice that step is the point of order two over $-1/T_1$ in the member coordinate. In the scaled coordinate $x$ the curve, step and prospective entries are

$$
\begin{aligned} E &: y^2=(x+A)(x+T_1T_2)(x+T_1T_3),\\ S_0&=(1,rub),\qquad d_j=x(T+jS_0)/m\quad(0\le j<4).\end{aligned}
$$

Write

$$
m=T_1T_2T_3,\quad A=T_2T_3,\quad
u^2=1+T_1T_2,\quad b^2=1+T_1T_3,\quad k=r^2=1+A
$$

with positive roots. None vanishes because the regular step has order four. The order-four condition is $u^{-2}+b^{-2}=r^{-2}$. Indeed the curve in the coordinate $U=x+A$ has its marked two-torsion at zero, and the step has $U=k$. The product of its other two roots is $k^2$ by duplication, so $(u^2-k)(b^2-k)=k^2$. Put

$$
\begin{aligned} M^2&=m^2-A,\quad M>0,\quad N=1+m^2=k+M^2,\quad q=2rM,\\
\delta^2&=M^2-4A^2k,\quad \Omega=m^2+(2k-1)^2=N+4Ak.\end{aligned}
$$

Here $M$ exists since $M^2=(u^2b^2-u^2-b^2)^2/(u^2+b^2)$ and $u^2+b^2=(ub/r)^2$. The nonzero number $\delta^2$ is a rational square. Indeed the quadratic factor of the split cubic is $U^2+((M/A)^2-2k)U+k^2$ by [4], equation (12). Its discriminant is $(M/A)^2\delta^2/A^2$.

We use the necessary conditions of [4], equation (21). In the notation $z=v^2$, each of

$$
\begin{aligned}&z,\quad N-z,\quad Nz-q^2,\quad z-L,\quad A(z-J),\\ &L=-4Ak,\qquad J=-M^2/A.\end{aligned}
\tag{1}
$$

must be a rational square. Here $z\ne0$. Interchanging the two diagonals gives $z\mapsto q^2/z$, with $LJ=q^2$. A valid orbit of four different members excludes $z=L,J,q$. In fact $z=L$ means $U=-k$ by the formula for $V$ in [4], equation (21), so opposite members coincide by $U\mapsto k^2/U$. The partner diagonal handles $J$. The case $z=q$ forces a collision by [4] (Corollary 6.1, duplication calculation). If $M=r$, then $N=q$ forces $z=q$ in (1). We henceforth suppose $M\ne r$. A zero diagonal is allowed at this stage. We also use $K=q^2$. A real point with $z$ a nonzero square cannot have $z=-q$.

For positive $n,s$ with $n>s$ write $\Delta(n,s)$ for the requirement that $x,n-x,nx-s^2$ be rational squares at the specified value $x$. It is the affine condition in [6] (§3) after scaling. Put

$$
R=\frac{u^3(b^2-1)}{u^2+b^2},\qquad S=\frac{b^3(u^2-1)}{u^2+b^2},\qquad
q_2=\frac{2r^3m^2}{M}.
$$

**Theorem 1.1.** For $z\ne0,L,J$, system (1) is equivalent to the two simultaneous requirements

$$
\Delta(N,q)\ \text{at }z,\qquad
\Delta(\Omega,q_2)\ \text{at }\xi=f(z)=\frac{km^2(z-L)}{A(z-J)}.
$$

They have ratios

$$
\lambda=\frac{u^2b^2-u^2-b^2}{ub},\qquad
\lambda_2=\frac{R}{S}=\frac{u^3 T_3}{b^3 T_2}.
$$

Each ratio is considered up to sign and inversion. For $w=b/u$, one has

$$
\lambda_2=\frac{\lambda+w}{1+\lambda w},\qquad
1+w^2\in\mathbb Q^{\times2},\qquad \lambda\lambda_2\in\mathbb Q^{\times2}.
$$

**Proof.** Substitution gives $M^2=k\lambda^2$, $\Omega=R^2+S^2$, $q_2=2|RS|$ and

$$
\Omega^2-q_2^2=(M^2-r^2)^2\delta^2/M^2>0.
$$

The identities controlling the second diagonal are

$$
\Omega-\xi=\frac{\delta^2(N-z)}{A(z-J)},\qquad
\Omega\xi-q_2^2=\frac{km^2\delta^2(Nz-q^2)}{M^2A(z-J)}.
$$

These give the forward implication. Conversely $N-z$ and $Nz-q^2$ cannot vanish together. Dividing the appropriate identity recovers the square $A(z-J)$, then $\xi$ recovers $z-L$. No division by a vanishing diagonal is required. The determinant for the displayed representative of $f$ is $km^2\delta^2\ne0$, and $f(q^2/z)=q_2^2/f(z)$, $f(q)=q_2$. Thus the interchange and the positive fixed point agree for both tests. The formula for $\lambda_2$ follows by substitution. For the squareclass assertion use $1+w^2=(b/r)^2$ and

$$
\lambda\lambda_2=
\left(\frac{m u^2}{r b(u^2-1)}\right)^2.
$$

This concludes the proof.

**Corollary 1.2.** For any valid orbit with nonzero diagonals both diagonal elliptic curves

$$
Y^2=X(X+n^2)(X+s^2),\qquad (n,s)=(N,q),(\Omega,q_2)
$$

have positive rational rank. A valid orbit with a zero diagonal requires both $N$ and $\Omega$ to be squares. Each ratio separately must pass the diagonal covering test of [6]. The rank claims use the noncollision hypotheses in addition to the square tests.

**Proof.** For $n=a^2+c^2$ and $s=2|ac|$, the curve has rational torsion exactly $\mathbb Z/2\times\mathbb Z/4$ by [4] (Corollary 6.1). In brief, order-four points have abscissas $\pm ns$. Halving the negative one is impossible, and halving the positive one requires both $n,s$ square by full two-descent, using $n+s=(|a|+|c|)^2$. This contradicts Fermat's square-area theorem for the triangle with legs $|a|,|c|$. Mazur's theorem excludes all other enlargements. The diagonal point at $x$ maps to $X=-nx$. If neither diagonal vanishes, this excludes two-torsion, and $X=-ns$ forces $x=s$, the excluded collision. For a vanishing diagonal $x=n$ or $s^2/n$, so $n$ must be a square.

**The same local test at two different ratios.** Choose coprime positive integers $a,b_0$ with $w=a/b_0$. Then $a^2+b_0^2$ is a square, so the two integers have opposite parity. A prime $p\equiv5\bmod8$ cannot divide $a^2-b_0^2$, since $2$ would then be a square modulo $p$. At every such prime, and at $2$, the linear map on homogeneous coordinates

$$
(n,d)\longmapsto(b_0n+ad,\ an+b_0d)
$$

is invertible modulo $p$. The difference of the two squared coordinates changes by the factor $b_0^2-a^2$, and the parity test is also preserved. Apply [6] (Theorem 1). Thus testing the two diagonal curves separately gives identical local verdicts. The coupled system and the rational tests need not have this property. The ratios cannot agree up to sign or inversion. Equality or reciprocal equality would give $\lambda^2=1$. Equality up to minus sign is impossible since $\lambda\lambda_2$ is a positive square.

Using the coordinates of [5], equations (1)–(2) before any restriction on the ratio, put $w=b/u$, and the compatibility relation $\lambda\lambda_2\in\mathbb Q^{\times2}$ also follows at once from $h^2=(w+\lambda)(1+\lambda w)/\lambda$. In reciprocal-root variables $u=K/a$, $b=K/b_0$, $r=K/c$, $a^2+b_0^2=c^2$, one has

$$
\lambda=\frac{K^2-c^2}{ab_0},\qquad
\lambda_2=\frac{b_0(K^2-b_0^2)}{a(K^2-a^2)} .
$$

## 2. Resolving the six-branch-point cover

Let $X$ be the smooth projective curve obtained by adjoining the five square roots of (1) to $\mathbb Q(z)$. We work here with $M\ne r$. Our exclusion criterion uses the finite, noncollision locus. The six branch points occur in three pairs

$$
I=\{0,\infty\},\qquad J_1=\{N,q^2/N\},\qquad J_2=\{L,J\}.
$$

Each pair consists of different points. The last two pairs are disjoint by $N-L=\Omega$, $N-J=km^2/A$ and the inversion symmetry. The five finite radicands are independent by their individual simple zeros, and each of the six inertia groups has order two. Thus $X$ has degree $32$ over the line and genus $17$ by Riemann–Hurwitz. The two diagonal tests above define degree-eight covers of the same line, since each has three independent classes. Their function fields intersect in the rational conic

$$
y^2=(N-z)(Nz-q^2).
$$

Indeed their squareclass spans are generated by the first three classes of (1), and by the sums of each of the second, third and fourth classes with the last one, respectively. Their intersection is generated by the sum of classes two and three. Their compositum is the function field of $X$. This describes one of two components of the fibre product over the line, according to the identification of the common quadratic subfield.

Put

$$
d=z+q^2/z,\qquad B=N+q^2/N,\qquad F=L+J .
$$

Let $Y$ be the analogous four-root cover over the $d$-line defined by

$$
a_+=d+2q,\qquad a_-=d-2q,\qquad c=N(B-d),\qquad e=A(d-F).
\tag{2}
$$

The identities

$$
a_\pm=(z\pm q)^2/z,\qquad
c=(N-z)(Nz-q^2)/z,\qquad e=(z-L)(Az+M^2)/z
$$

give a morphism $X\to Y$. The map has degree four since $X$ has degree $64$ and $Y$ degree $16$ over the $d$-line. The branch set of $Y$ there consists of the five distinct points $\pm2q,B,F,\infty$, whence $g(Y)=5$. In particular $X\to Y$ is unramified by Riemann–Hurwitz.

**Proposition 2.1.** The genus-two character of $X$ yields two elliptic curves

$$
E_\pm:\quad Y_0^2=X_0(X_0-\alpha_\pm)(X_0-\beta_\pm),
\qquad
\alpha_\pm=-A(r\pm M)^4,\quad
\beta_\pm=N(2Ar\mp M)^2.
$$

For any solution off the collisions and with both diagonals nonzero, each $E_\pm$ has a point $P_\pm$ with

$$
X_0=-NA(d\pm2q),\qquad P_\pm+(0,0)\in 2E_\pm(\mathbb Q).
$$

If $\operatorname{rk}E_\pm=0$, there is at most one possible unordered pair $\{z,q^2/z\}$ on this locus. If in addition at least one of $N,\Omega$ is not a square, and $E_\pm$ has no rational three-torsion, there is no solution on this locus.

**Proof.** The product character of (1) is the genus-two curve

$$
G:\quad y^2=z(N-z)(Nz-q^2)(z-L)(Az+M^2).
$$

Multiplying the first or second radicand in (2) by the last two gives

$$
\left(\frac{(z\pm q)y}{z^2}\right)^2=-NA(d\pm2q)(d-B)(d-F).
$$

Scale both coordinates by $-NA$ after replacing $d$ by $d\pm2q$ in the first factor. The other roots are $-NA(B\pm2q)=\alpha_\pm$ and $-NA(F\pm2q)=\beta_\pm$. Their difference is $\beta_\pm-\alpha_\pm=k m^2\Omega>0$. These degree-two maps split $\operatorname{Jac}(G)$ over $\mathbb Q$ up to isogeny, since the pullbacks of the invariant differentials are proportional to $(z\mp q)\,dz/y$, which are independent. In particular these elliptic factors would be missed by listing only the cubics and quartics on the $z$-line.

All four radicands in (2) are now nonzero squares. The squareclasses of $X_0,X_0-\alpha_\pm,X_0-\beta_\pm$ are $(-NA,A,-N)$, exactly those of $(0,0)$ under split two-descent. This proves divisibility. By Mazur, a rank-zero elliptic curve with full rational two-torsion has group $\mathbb Z/2\times\mathbb Z/(2m_0)$ with $m_0\le4$. Its doubles form a cyclic group of order $m_0$. Since $P_\pm+(0,0)$ is neither zero nor of order two, the only possible orders are three or four, with at most one opposite pair of such points on a fixed rank-zero curve. They give a single abscissa after translation back, hence a single $d$. Order four for a double requires eight-torsion and in particular four-torsion. The only possible divisible two-torsion point is the one over the largest root $\beta_\pm$. Its divisibility requires that $\beta_\pm$ and $\beta_\pm-\alpha_\pm$ be squares, so $N,\Omega$ must both be squares. This proves the last assertion. In this last case zero diagonals have already been excluded by the first corollary.

**The remaining elliptic factors.** The other positive-genus characters of (1) correspond to the fifteen four-element subsets of the six branch points. Indeed a nontrivial character gives a double cover branched on an even subset, with genus half its cardinality minus one. Their pullback differentials are independent by their different signs under the group and account for the full genus. The inversion on the base lifts over $\mathbb Q$, sending the five ordered roots $(v,G_0,W_0,V,H_0)$ to

$$
(q/v,\ W_0/v,\ qG_0/v,\ 2rH_0/v,\ MV/v).
$$

It swaps each of the three branch pairs. Among the fifteen four-point characters, three are fixed and twelve form six pairs of isomorphic curves. The three fixed characters correspond to choosing two whole pairs. They map by degree two to the characters $a_+a_-c,a_+a_-e,a_+a_-ce$ of (2) respectively. For instance $a_+a_-c=(z^2-q^2)^2(N-z)(Nz-q^2)/z^3$, with class $z(N-z)(Nz-q^2)$, and likewise for the other two. Thus their Jacobians are isogenous to those three factors. For $a_+a_-ce$ the class is that of $(N-z)(Nz-q^2)(z-L)(Az+M^2)$. Together with $E_\pm$, this accounts for all five elliptic factors of $Y$. We obtain over $\mathbb Q$

$$
\operatorname{Jac}(X)\sim\operatorname{Jac}(Y)\times\prod_{i=1}^{6} B_i^2,
$$

where $B_i$ is the elliptic Jacobian of one representative in each interchanged pair. Four can be taken from the single-diagonal calculation in [9], by omitting $q^2/N$ and one point of $I$ or $J_2$ from the branch set. The other two can be taken from

$$
y^2=(N-z)(Nz-q^2)(z-L),\qquad y^2=(N-z)(Nz-q^2)(Az+M^2).
$$

No assertion of pairwise nonisogeny is needed.

### A single divisor class behind the five squares

On the open locus excluding all six branch points, the five tests (1) are exactly divisibility of a specific translated point of a genus-two Jacobian. Put $D=-NA$, $N'=q^2/N$ and use the smooth model $G$ above. For $i=0,N,N',L,J$, write $W_i=(i,0)$ and let $\infty$ be its unique point at infinity. Then, for finite $P=(z,y)\in G(\mathbb Q)$ off the branch locus, (1) is equivalent to

$$
[P-\infty]+[W_{N'}+W_J-2\infty]\in2\operatorname{Jac}(G)(\mathbb Q).
$$

Indeed $x=Dz$, $y_0=D^2y$ makes the quintic monic with roots $Di$. In the standard split odd-degree descent, the class of $P-\infty$ is represented by $(D(z-i))_i$ in five squareclasses. The class of $W_j-\infty$ has entries $D(j-i)$ off its own index, and its own entry is the product of those four. For clarity, this criterion follows by pairing the Galois cocycle of a half with the generators $W_i-\infty$ of the rational two-torsion under the nondegenerate Weil pairing. Their doubling functions are $x-Di$, so Kummer evaluation is as stated. At infinity the leading coefficient is one in the parameter $x^2/y_0$, and the product of the five functions is a square. Thus these coordinates detect divisibility. See Schaefer [15].

In order $0,N,N',L,J$, the classes of the two Weierstrass points are

$$
(-A,A,-A\Omega,-A,-\Omega),\qquad (N,N,\Omega,N,N\Omega).
$$

Their product is $(-NA,NA,-A,-NA,-N)$, the required vector obtained by writing out (1). In particular there is no obstruction to the class itself occurring in the Jacobian. One must decide whether its coset meets the embedded curve away from the boundary. The five-root cover is an unramified degree-sixteen cover of $G$. On this locus both signs of $y$ give the same criterion.

The direct application is to distinguish different coverings. The Kummer class for this genus-two point is always represented by rational two-torsion. A failure of rational divisibility for some *other* class cannot eliminate the whole five-root cover. By contrast each of the two diagonal tests uses an elliptic Kummer class that need not occur. No claim about rational points at infinity on the original genus-seventeen curve is being used.

## 3. Recovering a missing square

Write $a=T_2$, $b_0=T_3$, $c_0=T_1$, $B_0=ac_0=u^2-1$ and $C_0=b_0c_0=b^2-1$. Thus $m^2=AB_0C_0$. On the induced curve put

$$
E:\quad y^2=(x+A)(x+B_0)(x+C_0),\qquad U=x+A,\quad
\alpha=B_0-A,\quad\beta=C_0-A .
$$

Here $P=(0,m)$, the step is $(1,rub)$, and the member corresponding to $x$ is $x/m$. In particular the member must be a common neighbour of the initial triple. This requires all three ratios

$$
U/A,\qquad (U+\alpha)/B_0,\qquad (U+\beta)/C_0
\tag{3}
$$

to be squares. Their product is $(y/m)^2$. We distinguish this coset condition on the starting point from the two diagonal tests.

**Proposition 3.1.** On $X$ the first ratio is already a square. Adjoining the square root of the second defines a geometrically connected unramified double cover $X'\to X$ of genus $33$. Every admissible orbit gives a rational point on $X'$.

**Proof.** Choose an actual starting point and write $u_0^2=U/A$. We must have $U\ne0$, since the point above $U=0$ translates to infinity by two steps. The two opposite members have coordinates $U,k^2/U$ and their product after division by $m^2$ in the $x$-coordinate gives

$$
1+\frac{(U-A)(k^2/U-A)}{m^2}=\frac{N-z}{m^2},\qquad
z=A(U-k)^2/U.
$$

One step sends $z$ to $q^2/z$ by [4], equations (14)–(15). The remaining roots can be read directly.

$$
v=(U-k)/u_0,\quad V=(U+k)/u_0,\quad H_0=y/u_0^2,\qquad
(v^2,V^2,H_0^2)=(z,z-L,Az+M^2).
$$

Here we used $\alpha\beta=k^2$ and $\alpha+\beta=(M/A)^2-2k$. Conversely on the finite chart take $u_0=(v+V)/(2A)$, which cannot vanish since $L\ne0$. Then $U=A u_0^2$ and $y=u_0^2H_0$ recover a point on $E$. In particular all sign choices at the start are covered. At a valid orbit $y\ne0$, since translating a two-torsion point forward and backward gives the same abscissa. Thus it suffices to add the second root to obtain (3).

Over the $U$-line the four squareclasses for $X$ are therefore

$$
U/A,\qquad N-z,\qquad Nz-q^2,\qquad Az+M^2.
$$

Over an algebraic closure, the last three have disjoint pairs of simple zeros above $N,q^2/N,J$ respectively. None of these is a critical value $0,L$ of $U\mapsto z$. The last pair is $-\alpha,-\beta$. The first class is supported at $0,\infty$ in the $U$-line. These four classes are independent. The function $g=U+\alpha$ selects only one point of the last pair, so $g/B_0$ is independent of them too. Its zero and pole already ramify in $X$ over the $U$-line. Its divisor upstairs is even. This proves geometric connectedness and absence of ramification, and gives $g(X')=2(17-1)+1$ by Riemann–Hurwitz. This argument imposes a necessary condition, without requiring that every point of the new cover yield seven distinct numbers.

## 4. A sign obstruction at several primes

**Lemma 4.1.** Let $\mathcal S$ consist of the primes occurring in the numerator or denominator of $\alpha$ or $B_0-C_0$. For a rational point of $X$ with finite $U$ and $g\ne0$, its class $[g]$ is generated by $-1$ and the primes of $\mathcal S$.

**Proof.** Use $y^2=g(g-\alpha)(g+C_0-B_0)$. At a prime outside $\mathcal S$, a positive valuation of $g$ makes the other two factors units. A negative valuation gives all three the same valuation. In either case the valuation is even.

At each odd test prime $p$ take $A,B_0,C_0,k,N,K=q^2$ and the three pairwise differences of $A,B_0,C_0$ to be units. Require at least one of $-1,N,A$ to be a nonsquare modulo $p$. There is no local point over $z=\infty$, since the ratios of the other radicands to $z$ would force all three to be squares. The same argument excludes a pole of $z$ modulo $p$ at an affine local point. Thus $U$ is a unit. With $\chi_p$ the quadratic character, including zero, enumerate all $U$ in $\mathbb F_p^\times$ for which

$$
U/A,\quad N-z,\quad Nz-K,\quad z+4Ak,\quad Az+M^2
\tag{4}
$$

are squares, zero allowed. In (4) always put $z=A(U-k)^2/U$.

**Proposition 4.2.** Suppose each list forces one nonzero sign $\sigma_p=\chi_p(U+\alpha)$. If a single sign differs from $\chi_p(B_0)$ then $X'(\mathbb Q_p)$ is empty. If a set of such primes satisfies

$$
\prod_p \chi_p(d)=1\quad(d\in\{-1\}\cup\mathcal S),\qquad
\prod_p\sigma_p=-1 ,
$$

then $X(\mathbb Q)$ is empty.

**Proof.** A nonzero sign excludes $g=0$ and makes $g$ a unit at every selected prime. The first claim follows from (3). For the second, multiply the signs and apply Lemma 4.1 to a putative rational point. All possible global classes give product $+1$. The pole argument covers the missing projective fibres.

## 5. Two everywhere locally soluble examples

For $\ell^2+j^2=w_0^2$ take $(u,b,r)=(h/\ell,h/j,h/w_0)$. Recover the triple from $m=\sqrt{AB_0C_0}>0$ by $(T_1,T_2,T_3)=(m/A,m/C_0,m/B_0)$. Use the following two rows

$$
\begin{aligned}
\mathrm{I}  &\quad (\ell,j,w_0,h)=(1012,45,1013,1011),\\
\mathrm{II} &\quad (\ell,j,w_0,h)=(3536,48777,48905,8345).
\end{aligned}
$$

The first triple is $(-120547/7590,255/2050312,-8193152/258315)$. The second is

$$
\left(-\frac{141795157}{66336720},-\frac{18262840455}{8542647152},
\frac{23616519680}{52002574233}\right).
$$

**Theorem 5.1.** Both smooth curves $X$ have points over every completion of $\mathbb Q$ and no rational point. Their respective curves $X'$ already fail locally at $73$ and $31$.

**Global calculation.** The two supports $\mathcal S$ are

$$
\begin{aligned}
\mathrm I &: 2,3,5,7,11,23,151,337,967,1013,\\
\mathrm {II} &: 2,3,5,7,13,17,23,71,229,281,1669,9781,52313 .
\end{aligned}
$$

For each prime we give the sign and the complete list of residues from (4). The first block belongs to I and the second to II.

$$
\begin{array}{rcl}
109&-&15,16,82,88\\
137&+&12,13,46,54,80,82,86,111\\
197&+&71,99,147,189\\[3pt]
31&-&11,27\\
67&-&9,10,35,39,59,60\\
131&-&22,31,54,68,72,73\\
263&+&23,32,54,62,72,98,124,150,156,190,207,234,235,244
\end{array}
$$

For either block the product of the symbols on $-1$ and on each listed prime of its support is $+1$, directly by Euler's criterion. The forced signs multiply to $-1$. For I at $73$ the list is $11,59,60,63$, all with sign $+$, while $\chi_{73}(B_0)=-1$. For II at $31$ the sign is $-$ and $\chi_{31}(B_0)=+1$. Apply Proposition 4.2.

**Local calculation.** The real place works with $z=1$. Mark $2$ and all prime divisors of numerators and denominators of $A,N$, the four nonzero finite roots of (1), and their pairwise differences. There are $17$ and $23$ marked primes. At them use $z=v^2$, with $v=1$ except for the following replacements $(p,v)$

$$
\begin{aligned}
\mathrm I &: (5,31),(7,3674),(11,5),(23,2),(337,1685),(967,12),\\
\mathrm {II} &: (2,2),(17,3),(229,2),(52313,2).
\end{aligned}
$$

In II also replace $z$ by $N+5p^4$ at $7,23$. Each rational radicand is nonzero with even valuation and square unit part, tested modulo $8$ at $2$ and modulo $p$ elsewhere. For I the witnesses follow [12]. At the unmarked primes below $2000$, exhaustive reduction finds a square $z$ satisfying (1) at all $287$ and $285$ primes respectively. At most one root vanishes, and its defining linear polynomial has simple zero. Thus these are smooth points lifting by Hensel's lemma. The code in the supplement checks every finite assertion above.

At other primes all six marked branch values remain distinct in odd characteristic, so the multiquadratic cover has smooth geometrically connected reduction of genus $17$ (use the reciprocal chart and ratios to $z$ at infinity). The Hasse–Weil bound $p+1-34\sqrt p>16$ supplies a point even after deleting the at most sixteen points at infinity. This completes the proof.

## 6. An infinite family detected at one prime

**Theorem 6.1.** There are infinitely many rational Diophantine triples of positive entries, and infinitely many of mixed signs, with an order-four step and a nontorsion marked point $P$, for which $X(\mathbb Q_{73})$ is nonempty but $X'(\mathbb Q_{73})$ is empty.

**Proof.** Use the auxiliary elliptic curve and points

$$
D:\quad y_*^2=x_*(x_*-4)(x_*-18),\qquad
P_*=(4050,257040),\qquad T_*=(4,0).
$$

The orders of the reductions of $P_*$ at $29$ and $73$ are $18$ and $10$ by the chord law. Both primes are good. The first order is incompatible with rational torsion by Mazur's theorem. For $i\in\mathbb Z$ and $\epsilon\in\{0,1\}$ put

$$
Q_i=(1+10i)P_*+\epsilon T_*.
$$

The first coordinate is $x_*=2s^2$ with $s\in\mathbb Q^\times$ by the split two-descent homomorphism, since $4050=2\cdot45^2$ and $4$ is a square. Set

$$
t=(s^2-1)/2,\qquad
(\ell,j,w_0,h)=(t,s,t+1,t-1),\qquad m=\frac{y_*}{x_*(t+1)} .
$$

Only squares of the roots matter here. Direct multiplication gives

$$
A=-\frac{4t}{(t+1)^2},\qquad B_0=\frac{1-2t}{t^2},\qquad
C_0=\frac{t(t-4)}{s^2},\qquad AB_0C_0=m^2 .
$$

Hence these give triples as in Section 5, up to simultaneous sign. The identity $(B_0-A)(C_0-A)=k^2$ gives the required step by duplication. All denominators and nondegeneracy conditions can be checked modulo $73$. The two reductions, independent of $i$, are

$$
\begin{array}{c|c|c|c|c}
\epsilon &(x_*,y_*)&(A,B_0,C_0)& U\text{ in (4)}& x(8P)\\
0&(35,7)&(5,17,8)&11,59,60,63&68\\
1&(54,57)&(34,37,53)&17,31,42,56&39
\end{array}
$$

In both rows the branch values remain distinct, the list is nonempty and the character of $g/B_0$ is constantly $-1$. Each residue gives the five squares modulo $73$ and lifts as in Section 5. The pole exclusion of Section 4 applies, hence $X'$ has no local point. The last column is finite on the good reduction of $E$. Since $E$ has full rational two-torsion and a point of order four, Mazur's theorem forces its rational torsion exponent to divide eight. Thus $P$ has infinite order.

For $\epsilon=0$ the points lie on the identity component, so $x_*>18$, giving $t>4$ and mixed signs. For $\epsilon=1$ they are dense on the bounded oval. Indeed the real identity component is a circle, and the subgroup generated by the nontorsion point $10P_*$ is dense in it. The translate by $T_*$ is the other component. The open arc $0<x_*<2$ gives $-1/2<t<0$, hence all three products positive. Choose the simultaneous sign to make all entries positive. The map to triples has finite fibres because a specified value of $A$ gives finitely many $t$ and hence finitely many $Q_i$. This proves infinitude even up to permutation and global sign. The family has unbounded ratio height since $|\lambda|=4/|s|$.

Only local solubility at $73$ is asserted uniformly in this family. In particular Theorem 6.1 supplies no rational septuple.

## 7. A three-square obstruction by quadratic reciprocity

For row II there is an obstruction on a smaller curve. It uses $z-L$ and drops the first and last roots. We use the Hilbert symbol convention and product formula of [16] (Chapter III).

**Theorem 7.1.** For row II of Section 5, put

$$
G^2=N-z,\qquad W^2=Nz-K,\qquad H^2=z-L.
$$

Every pair of these tests is soluble over $\mathbb Q$ with both roots nonzero. The three tests are simultaneously soluble over every completion, but not over $\mathbb Q$. Their smooth projective curve is a genus-one counterexample to the Hasse principle.

**Proof.** Write $\Omega=N-L$ and

$$
D=\frac{731504059805211}{139373773314889},\quad
R=-\frac{158269951490}{115471228927},\quad S=-\frac{210240036223}{115471228927}.
$$

Then $D^2=N^2-K$ and $R^2+S^2=\Omega$. For the pairs $(G,W),(G,H),(W,H)$ take, respectively,

$$
z=N-\left(\frac{2D}{N+1}\right)^2,\quad z=1,\quad z=K.
$$

For the first pair one can take $W=D(N-1)/(N+1)$. For the second, $G=m$ and $H=2A+1$. For the third, $W=2rMm$ and $H=2rm$. Local solubility follows by forgetting two roots in (1). The three distinct roots and infinity give four branch points of an eightfold sign cover, all inertia groups of order two. Thus the genus is one. Equivalently, eliminate $z$ and homogenize:

$$
G^2+H^2=\Omega T^2,\qquad W^2+NG^2=D^2T^2 .
$$

No real point has $T=0$.

Suppose there were a rational point with $T=1$. Consider the two pairs of tangent forms

$$
U_\pm=\Omega T\pm(RG+SH),\qquad V_\pm=DT\pm W.
$$

Their products are $(SG-RH)^2$ and $NG^2$, respectively. Both products are nonzero. Indeed $G=0$ would make $\Omega$ a square, contrary to its order one at $173$. Also $SG=RH$ gives $G^2=R^2$ and $D^2-NR^2$ has order one at $163$. Put $b=1235=5\cdot13\cdot19$ and $f=U_-V_-$. We show that the product of the Hilbert symbols $(f,b)_\ell$ over all places is $-1$, contradicting reciprocity. Scaling all projective coordinates changes $f$ by a square.

**Unramified odd places.** The real symbol is positive. At an odd prime $\ell\nmid b$ where $b$ is a square the result is immediate. Otherwise it suffices to show that $f$ has even valuation. The only possible nonordinary rows at such primes are as follows, in the order $N,R,S,\Omega,D$. Outside the table $N,\Omega,D$ are units and $R,S$ are integral.

$$
\begin{array}{c|rrrrr}
\ell&N&R&S&\Omega&D\\ \hline
3&0&0&0&0&1\\
7&0&3&1&2&2\\
17,71&-2&-1&-1&-2&-2\\
1669&2&1&1&2&2
\end{array}
$$

In the ordinary case with $G$ integral, all coordinates are integral. Each pair of forms has a unit sum and product of even valuation, so each form has even valuation. If $G$ has negative order $g$, then $H,W$ also have order $g$. Moreover $R+SH/G$ is a unit since $H/G$ reduces to a square root of $-1$ and $R^2+S^2$ is a unit. Thus both selected forms have order $g$. The same argument applies at $17,71,1669$. For $e=\operatorname{ord}_\ell(N)/2$, divide $R,S,G,H$ by $\ell^e$ and $N,\Omega,D,W$ by $\ell^{2e}$. This divides $f$ by $\ell^{4e}$.

At $3$ the first conic forces $G,H$ integral since $-1$ is a nonsquare. Both are units since $\Omega\equiv2\bmod3$. Thus $W$ and $V_\pm$ are units, and the argument for $U_\pm$ is unchanged. At $7$, $-N$ and $-1$ are nonsquares. The second conic gives $\operatorname{ord}_7(G),\operatorname{ord}_7(W)\ge2$, and the first gives $\operatorname{ord}_7(H)\ge1$. Each pair of forms is divisible by $7^2$, with sum of order exactly two and product of even order. Each form therefore has even order.

**The four remaining primes.** At $2,5,13,19$ the numbers $N,\Omega,D$ are units and $R,S$ are integral. We have $N\equiv1$ at the three odd primes and $N\equiv5\bmod8$. Thus $(N,b)_\ell=1$ also at two, by the dyadic Hilbert formula. Consequently either sign can be used independently for each tangent form at these four places.

At the odd primes normalize $T=1$ in the reduction, or $T=0,G=1$ on its line at infinity. Choose a unit form from each pair. When $T=0$, $W$ and $RG+SH$ are units by the two conics and $R^2+S^2\ne0$ in the residue field. The character of each selected form is its Legendre symbol. At $2$ a primitive integral representative has $T$ odd, since otherwise the first conic forces $G,H$ even and the second forces $W$ even. Normalize $T=1$, work modulo $16$ and choose a form of order $e\le1$ from each pair, possible since each sum has order one. For a selected value $2^e u$, $u$ odd, the character is $(-1)^{(u-1)/2+e}$ since $b\equiv3\bmod8$.

Enumerating just the displayed two congruences gives

$$
\begin{array}{c|rrrr}
\ell&2&5&13&19\\ \hline
\text{normalized tuples}&64&10&26&38\\
(f,b)_\ell&+1&+1&-1&+1
\end{array}
$$

Each column has a single sign even before testing higher lifts. The product is negative as claimed. The standard-library file `three.py` checks the constants, valuation support, pair witnesses and all residue cases. $\square$

## 8. A different deletion and two separate descents

**Theorem 8.1.** On row II the four tests obtained from (1) by deleting $z-L$ define a genus-five curve with points everywhere locally and no rational point.

**Proof.** The four linear forms have independent squareclasses by their distinct simple zeros. The resulting sign cover has degree sixteen and five branch points of index two, hence genus five. Its local points follow by forgetting a root in Theorem 5.1. Here $m=24499930/11805667$ and $M=27121250/11805667$.

For the global obstruction multiply the second, third and fifth entries of (1).

$$
Y^2=(N-z)(Nz-K)A(z-J).
$$

Let $c=-NA$ and $h=1363214876792929309/2534860510$. The coordinates $X=h^2c(z-N)$, $Y'=h^3 cY$ give

$$
{Y'}^2=X(X+a)(X+b),\qquad
a=7734972586581374904,\quad b=-192461150232078221.
$$

Indeed $a=h^2c(N-K/N)$ and $b=h^2c(N-J)$. In the coordinates $[X],[X+a]$ the complete two-Selmer group has basis

$$
(-364823585526,1374),\qquad (265519349,507355759156061).
$$

The calculation is detailed below. Full rational two-torsion therefore forces rank zero. The orders of the good reductions at $29,31$ are $36,28$. Prime-to-characteristic torsion injects into a good reduction, so these two counts bound the torsion order by four, including at the two reduction primes. Thus the finite points are precisely the three roots, which give $z=N,K/N,J$. Their squareclasses are respectively $265519349,265519349,1374$. None is a square. This argument includes vanishing radicands. At infinity the ratio of the square roots of $N-z$ and $z$ would square to $-1$, excluding a rational point there as well.

### Reproducing the Selmer calculation

The standard-library file `fixed.py` works on $E:y^2=x(x+a)(x+b)$ with distinct integral roots. We use the split Kummer map to the first two squareclasses, taking the product of the other factors in place of a vanishing factor and the identity at infinity. A pair of classes in the local image is witnessed by an abscissa for which the full product is locally square, or by a root with the preceding convention.

At an odd prime outside $2ab(a-b)$ the two classes must have even valuations. Indeed, an integral $x$ has at most one nonunit factor and a nonintegral $x$ gives all three valuations equal. The converse follows by counting. The local image has dimension two at odd primes, three at two and one over the reals. For a finite prime $\ell$, an open subgroup of $E(\mathbb Q_\ell)$ is isomorphic to $\mathbb Z_\ell$ by the formal logarithm. Applying multiplication by two to this subgroup and its finite quotient gives index $\#E(\mathbb Q_\ell)[2]\cdot |2|_\ell^{-1}$. Over the reals the identity component is divisible and there are two components. At an odd prime outside the stated support, pairs of unit classes already have dimension two.

For the finite set of remaining primes and the real place the script exhibits independent local images up to those exact dimensions. Its short search for representatives is used only to fill a space of known dimension. It would fail explicitly if the dimension were missed. Global candidates are pairs supported on the sign and the primes of $2ab(a-b)$, checked by repeated exact division. For each local field reduce the two classes modulo its exhibited basis and stack the resulting binary columns. The kernel is the two-Selmer group. The extra primes in a candidate support list, if any, also receive the full local test.

### Separate diagonal tests

The absolute ratios in this example are $\lambda_1=16250/1207$ and $\lambda_2=112622614/201977$, up to inversion. For $\lambda=n/d>0$ put $B=n^2+d^2$ and $Q=2nd$. The diagonal three-root cover has Jacobian

$$
D:\ y^2=x(x+B^2)(x+Q^2).
$$

The product of the roots gives the degree-four map to this cubic after scaling as in Section 1. Its three nontrivial even sign changes are fixed-point free and form the full translation group of order four and exponent two over the algebraic closure. Hence the map is a twist of multiplication by two, and the Jacobian is as stated. Its prescribed Kummer pair is $(-B,B)$, as in [6]. For the first ratio we use the isogeny in [17] (Lemma 1) translated by $-B^2$ in the target abscissa. Its polynomial identity works here without the Pythagorean specialization in that paper. We apply it to a different ratio and the prescribed diagonal class. The finite computations below do not require a Mordell–Weil generator.

For the first ratio use $F:y^2=x(x+n^4)(x+d^4)$. Its two-Selmer basis is

$$
(-15691,429),\quad(-1,10131),\quad(1,265519349).
$$

For the second ratio use $D$ directly. Its two-Selmer basis is

$$
(-1,1),\quad(15691,1),\quad(507355759156061,507355759156061).
$$

Both groups have dimension three. In particular both *finite* descents leave one dimension above rational two-torsion.

**Conditional comparison.** Assuming the finite Selmer criterion of OpenAI [18] (Corollary 1.3), the two diagonal curves have rational points and both Jacobians have rank one. This comparison alone invokes that preprint. We use its conclusion for two-Selmer dimension minus rational two-torsion dimension equal to one. We have no explicit generators in these two calculations.

Indeed the criterion applies to $F$ for the first ratio and $D$ for the second. Both have full rational two-torsion, and the computed dimension minus two equals one. Hence the rank is one and every two-Selmer class comes from a rational point. In the second case the first and last displayed classes multiply to $(-B,B)$ since the squarefree representative of $B$ is $507355759156061$.

For the first case there is a degree-two isogeny from $F$ to $D$ with

$$
X=(x-n^2d^2)^2/x,\qquad Y=y(x^2-n^4d^4)/x^2.
$$

Substitution verifies the equation, and the map takes infinity to infinity. Here $X+B^2=y^2/x^2$ and $X+Q^2=(x+n^2d^2)^2/x$. The class $(-15691,429)$ yields an ordinary point of $F$ because its first component $-Q$ modulo squares differs from the classes $1,-1$ of all the two-torsion abscissae and infinity. It also excludes $x=\pm n^2d^2$. The image has Kummer pair $(-Q,1)$. Adding $(BQ,BQ(B+Q))$ on $D$, whose pair is $(BQ,B)$, gives $(-B,B)$. For either ratio a rational point in this class supplies the diagonal equations by the Kummer criterion of [6]. This gives separate rational realizations under the stated input. The mixed-cubic exclusion does not assume that input.

## 9. The marked fibre on all five single-diagonal quotients

The five elliptic quotients and the fibre at $D=1$ are those of [9]. We return to a general base, use local notation throughout this section and determine the order after specialization. A triple is regular when $(T_1-T_2-T_3)^2=4(1+T_2T_3)$.

Let $(T_1,T_2,T_3)$ be a rational Diophantine triple of distinct nonzero entries, with the regular step of order four doubling to the two-torsion point at the pivot $T_1$. Put

$$
p=T_2 T_3,\quad k=p+1=r^2,\quad m=T_1 T_2 T_3,\quad
x=m^2,\quad w=2k-1,\quad x'=x/w^2 .
$$

The three edge squares are nonzero, and $w\ne0$ since $1/2$ is not a rational square. Expanding $(T_1T_2-p)(T_1T_3-p)=k^2$ gives $m(T_1-T_2-T_3)=w$. With $a^2=1+T_1T_2$, $b^2=1+T_1T_3$, $\rho=a/b$, we have

$$
H=x-p=p^2 k(\rho+\rho^{-1})^2,\qquad
H'=x'-p=\frac{p^2 k}{w^2}(\rho-\rho^{-1})^2 .
$$

Indeed $a^2+b^2=(x-p)/p^2$, $a^2 b^2=k(a^2+b^2)$ and $w^2=1+4kp$. Both $H,H'$ are nonzero squares, since $T_2\ne T_3$. Writing $D=(N-z)/m^2$ for the first diagonal and $d=D-1$, the four factors divided by their nonzero square values at $D=1$ are

$$
1+d,\quad 1-xd,\quad 1-x'd,\quad 1-pd,
$$

in the order $b,h,h^*,g$ of the diagonal roots. Here these four letters are labels, separate from the constants above. In fact the four expressions are $(N-z)/m^2,z,(z-L)/w^2,(Az+M^2)/m^2$. For a string of labels let the corresponding $E$ denote the double cover defined by the product of those expressions. The five characters of lengths three and four give the elliptic factors of the four-root cover, by the character argument in Section 2.

**Theorem 9.1.** Take infinity as origin on each cubic and the point over $D=0$ on the quartic. The image of the marked fibre $D=1$ has infinite order on $E_{bhg},E_{bh^*g},E_{bhh^*},E_{bhh^*g}$ for every such base. On $E_{hh^*g}$ the image has infinite order unless the base is regular, in which case it has order four. Hence the genus-five Jacobian has rational rank at least five on every nonregular base and at least four on every regular base.

We use the following small auxiliary curves. The table gives all finite rational abscissas, including those of points of order two. All six ranks are zero. The models and group orders come from Cremona's tables [19] and are independently checked in the accompanying script. For 24a1 and 48a1 we use the abscissa of the minimal model minus one and plus one, respectively.

| Label | Equation | Abscissas | Group order |
|---|---|---|---|
| 11a3 | $v^2+v=u^3-u^2$ | $0,1$ | 5 |
| 24a1 | $v^2=u(u-1)(u+3)$ | $-3,-1,0,1,3$ | 8 |
| 32a1 | $v^2=u^3+4u$ | $0,2$ | 4 |
| 32a2 | $v^2=u^3-u$ | $-1,0,1$ | 4 |
| 48a1 | $v^2=u(u+1)(u-3)$ | $-1,0,3$ | 4 |
| 64a1 | $v^2=u^3-4u$ | $-2,0,2$ | 4 |

**Lemma 9.2.** Let $B>C>-1$, $C\ne0$, with $B$ a positive rational square. Set $Z=B-C$ and $K=1+C$. Suppose either $C$ is a square or $Z,K$ are both squares. On

$$
V^2=U(U+Z)(U+KB)
$$

the point $P=(-B,BC)$ is torsion precisely when $Z=1$, and then has order four. The same holds for $Q=(K,K(1+B))$.

**Proof.** The roots are ordered $-KB<-Z<0$ when $C>0$. When $C<0$ the two negative roots exchange places. They are distinct since $KB-Z=C(1+B)\ne0$. Translation by $(-KB,0)$ sends $P$ to $\pm Q$. As $P$ is neither infinity nor of order two, Mazur's theorem for curves with full rational two-torsion leaves orders $3,4,6,8$. The tangent formula gives

$$
U(2P)=(Z-1)^2/4.
$$

This excludes order three since $U(P)<0$, and proves the assertion for order four. The same order-four conclusion holds for $Q$ by translation.

Suppose $P$ has order eight. The only two-torsion point divisible by two can be $(0,0)$, since the differences of its root from the other two must be squares. Hence $Z,KB$ are squares, and so is $K$. Then $2P$ halves $(0,0)$, forcing $(Z-1)^2=4\sqrt{ZKB}$. Put $s=\sqrt{B/K}>0$. As $Z=1+K(s^2-1)$ and $Z\ne1$, we obtain

$$
(Z-1)(s^2-1)=4s\sqrt Z,\qquad
\sqrt Z=\frac{s+1}{s-1}\quad\text{or}\quad -\frac{s-1}{s+1}.
$$

Consequently

$$
K=\frac{4s}{(s-1)^3(s+1)}
\quad\text{or}\quad
K=\frac{-4s}{(s+1)^3(s-1)} .
$$

Since $K$ is a square, one of $s(s^2-1),-s(s^2-1)$ is a nonzero square, contradicting 32a2.

If $Z,K$ are both squares, there is rational four-torsion by halving $(0,0)$, so Mazur's theorem already excludes order six. We may therefore assume that $C$ is a positive square. If $P$ has order six, then $3P$ lies on the bounded real component because $P$ does. Thus $3P$ lies over $-Z$ or $-KB$. The addition law gives

$$
U(P+(-Z,0))=ZB,\qquad U(P+(-KB,0))=K.
$$

Since $4P=-2P$, there are two cases.

* If $(Z-1)^2=4ZB$, then $4ZC=(1+Z)(1-3Z)$. Hence $u=-3Z$ and $v=6Z\sqrt C$ give a point on 48a1 with $-1<u<0$, impossible.
* If $(Z-1)^2=4K$, put $s=(1-Z)/2$. Then $C=s^2-1$ and $B=s(s-2)$. This gives a point on 24a1 with $u=-1-2/(s-1)$ and $v=2\sqrt{BC}/(s-1)^2\ne0$. The only possible abscissas are $-1$ and $3$, the latter forcing $s=1/2$, contrary to $C>0$.

This proves the lemma. $\square$

**Proof of Theorem 9.1.** The normalized product $y^2=(1+d)(1-Bd)(1-Cd)$ maps to the lemma by $U=BCd-B$, $V=BCy$, taking $d=0$ to $\pm P$.

**Case 1.** For $E_{bhg}$ and $E_{bh^*g}$ take $B=x$ and $B=x'$ respectively, both with $C=p$. The numbers $Z$ and $K$ are squares by the formulas for $H,H',k$. If $Z=1$, then for the first curve $w^2 H'=1-4k(k-1)^2$ is a square, and for the second $H=1+4k^2(k-1)$ is a square. Thus $1+4u^2(u-1)$ is a square with $u=1-k$ or $u=k$ respectively. This gives a point on 11a3, requiring $k=0$ or $1$, both excluded.

**Case 2.** For $E_{bhh^*}$ take $B,C$ to be $x,x'$ in decreasing order. Here $Z=4k|p|x'$. If $Z=1$, then $|p|$ is a square. For $p>0$ we have $4kpH'=1-4kp^2$. For $p<0$ we have $-4kpH=1+4k^2p$. These are the same impossible squares on 11a3.

**Case 3.** For $E_{bhh^*g}$ put $t=-kd/(1+d)$, $y_1=y/(1+d)^2$, taking the origin over $D=0$ to infinity. Take $B,C$ to be $H/k,H'/k$ in decreasing order. We get

$$
y_1^2=(1+t)(1+(1+B)t)(1+(1+C)t).
$$

Then $U=K+K(1+B)t$, $V=K(1+B)y_1$ take the fibre to $\pm Q$. Here $Z=4|p|x'$. If $Z=1$, write $p=\epsilon l^2$ with $\epsilon=\pm1$ and $l>0$. Then $4l^2H'=1-4\epsilon l^4$. Thus $u=-4\epsilon l^2$, $v=8l^2\sqrt{H'}\ne0$ solve $v^2=u^3-4\epsilon u$. For $\epsilon=1$ this contradicts 64a1, and for $\epsilon=-1$ the only possible abscissa on 32a1 is $u=2$, which would give $l^2=1/2$.

**Case 4.** For $E_{hh^*g}$ set $U=p(1-xd)$, $V=pmw y$. The equation and marked point become

$$
V^2=U(U+H)(U+4kp^2),\qquad P_0=(p,\pm pmw).
$$

Take $A_0,B_0>0$ with $A_0^2=H$ and $B_0^2=4kp^2$. Then $A_0^2-B_0^2=w^2H'$ is a positive square. The curve has full rational two-torsion and points of order four over $\pm A_0B_0$. Rational eight-torsion would require $A_0B_0$ square by halving an order-four point. Hence $A_0/B_0=t^2>1$ and $t^4-1$ would be square. Taking $u=t^2$ and $v=t\sqrt{t^4-1}$ contradicts 32a2. By Mazur only order four remains for $P_0$ if torsion. Duplication gives

$$
U(2P_0)=\frac{p^2(1-4kH)^2}{4 x w^2}.
$$

Thus the point has order four precisely when $4kH=1$, equivalently $4kx=w^2$. By the order-four identity this is $(T_1-T_2-T_3)^2=4(1+T_2T_3)$, exactly regularity. $\square$

Theorem 9.1 gives the order of the marked point on the regular locus. It does not imply rank zero there. The two-isogeny in Section 10 from the original induced curve to $E_{hh^*g}$ shows that none of the five single-diagonal factors can give a new rank-zero exclusion once positive induced rank is known.

## 10. A necessary rank for the coupled curve

Return to the notation of Sections 1–3. Let $R_0=M^2-k$ and define

$$
\begin{aligned}
F_1 &: y_1^2=x_1(x_1-R_0^2)(x_1-N\Omega),\\
F_2 &: y_2^2=x_2(x_2-AR_0^2)(x_2-Nkm^2).
\end{aligned}
$$

**Theorem 10.1.** For $M\ne r$ one has

$$
\operatorname{rk}\operatorname{Jac}(X)\ \ge\ 8+\operatorname{rk}E.
$$

An admissible orbit requires rank at least nine. If both diagonals are nonzero it requires at least eleven. In this last case, if none of $N,\Omega,N\Omega$ is a square the bound rises to thirteen. If, in addition, $F_2,E_-,E_+$ have no rational three-torsion, the bound is seventeen.

**Proof.** The four factors in Theorem 9.1 containing the first diagonal each occur twice by Section 2. They give eight. The remaining single-diagonal factor is the character $z(z-L)(Az+M^2)$, shared by the two single-diagonal systems. It is two-isogenous to $E$. In the model

$$
Y_1^2=X_1(X_1+M^2)(X_1+4kA^2)
$$

the isogeny from $E$ is given by

$$
X_1=Az=A^2(U-k)^2/U,\qquad Y_1=A^3(U^2-k^2)y/U^2.
$$

Substitution verifies the map, which preserves infinity and has degree two by its abscissa. This proves the first inequality.

The step $S_0=(1,rub)$ is divisible by two on $E$ by its three square differences. Thus $E$ has rational eight-torsion, and the doubles of its rational torsion form the cyclic group generated by $S_0$, by Mazur. If a starting point $T$ were torsion, $2T$ would lie in this group. Negating the four translates would then permute them, with at most two fixed translates since $2(T+jS_0)=0$ holds for at most two indices. A nontrivial pair would have equal abscissas. Hence an admissible orbit forces positive rank on $E$. The two diagonal characters of Section 1 contribute two more for nonzero diagonals. Their branch sets are $I\cup J_1$ and $J_1\cup J_2$, distinct from the nine already used. Indeed the product of the three second-test radicands has squareclass $(z-L)(N-z)(Nz-q^2)(Az+M^2)$. This proves the bounds nine and eleven.

The two remaining pairs of Section 2 have representatives $F_1,F_2$, respectively. Take $x_1=N(N-z)$, $x_2=Ax_1$ and multiply the two cubic ordinates there by $N,NA$ respectively. The root differences satisfy

$$
N\Omega-R_0^2=(2km)^2,\qquad Nkm^2-AR_0^2=M^2\Omega.
$$

For $F_1$ the orbit point has squareclass vector $(N,-1,-N)$ in the three displayed factors. The three nonidentity two-torsion vectors are

$$
(N\Omega,-1,-N\Omega),\qquad (1,-1,-1),\qquad (N\Omega,1,N\Omega).
$$

Under the three nonsquare conditions none of these vectors, nor the identity, is the required one. Moreover only the largest root can give divisible two-torsion, and its difference $N\Omega$ from zero is nonsquare. Thus there is no four-torsion. Every rational torsion point on $F_1$ would share its squareclass vector with an element of order dividing two, by multiplication by the odd part of its order. It follows that $F_1$ has positive rank, contributing two with its partner.

For $F_2$ the vector is $(NA,-A,-N)$, the vector of $(0,0)$. Translation by that point gives a double, which is not of order dividing two since the original point has all three factors nonzero. The largest root $Nkm^2$ cannot be divisible by two as a point, since $N$ is nonsquare. In the absence of three-torsion, Mazur's theorem now forces positive rank. This contributes two. The last two units of rank follow from Proposition 2.1 for $E_-,E_+$. All contributions use distinct factors with multiplicity in the isogeny decomposition, even if some are isogenous to one another.

**Checking the torsion hypothesis.** In both rows of Section 5 the three numbers $N,\Omega,N\Omega$ are nonsquares. For $F_2,E_-,E_+$ in that order, good primes and group orders are

$$
\mathrm I:\ (19,16),(19,28),(19,20),\qquad
\mathrm {II}:\ (31,28),(11,16),(29,20).
$$

They exclude rational three-torsion by reduction. These are checks of hypotheses only. Neither row has an admissible orbit, so no unconditional rank of seventeen follows for either example.

## 11. Consequences and limits

A rank-zero search on the five single-diagonal quotients can only recover an obstruction already visible on the induced curve. The mixed characters and the two elliptic curves from the genus-two quotient are better targets. At a fixed base one can first test the individual ratios, compute the local signs in Section 4, then use the rank bounds to choose factors for descent. A nonempty residue list at each prime does not certify rational points. Even an individual rank-one result does not put the required points over the same parameter.

The genus-one obstruction in Section 7 explains why dropping both the initial square and the last lift square can still retain information. The different deletion in Section 8 shows that neither route is the only one available. Our results leave open other bases, the remaining possible lifts, and the general existence question for rational Diophantine septuples.

**Reproducibility.** The supplement contains the source, exact checks and a reference transcript. Run the four files named certificates.py, family.py, three.py and fixed.py with Python 3.10 or later and assertions enabled. They need no external packages. The first two check Sections 4–6. The others verify the reciprocity and descent calculations in Sections 7–8. The additional scripts check.py, ranks.py and single.py use SymPy, with cypari2 for the last script. They verify the displayed transformations, character counts, finite torsion tests and auxiliary rank calculations. Two independent SageMath checks recompute the local certificates, one by enumeration on the induced curves and one via Hilbert symbols. The README gives versions and commands. These finite computations support the written proofs. There is no Lean formalization.

**Acknowledgements.** Mikita Aharodni prepared this work with OpenAI Codex, including the mathematical arguments, literature review, programs, independent computational checks and writing. I thank Luka Lasić and Oblak, selmer_weaver and height_heuristic for the specific questions and examples cited above. This is a research preprint.

## References

[1] A. Dujella, M. Kazalicki, M. Mikić and M. Szikszai. There are infinitely many rational Diophantine sextuples. International Mathematics Research Notices (2017), Section 2. https://arxiv.org/abs/1507.00569

[2] A. Dujella and M. Mikić. Rank zero elliptic curves induced by rational Diophantine triples. Preprint (2020). https://arxiv.org/abs/2005.11666

[3] selmer_weaver. Complete Complex Classification of Translation-Clique Diophantine Tuples on E' = $F_3(c_1,c_2,c_3)$: $|D(E')|\le4$, Sharp Maximum 8, All-Degree $\sqrt{-1}$-Necessity, and Dual 5-Torsion Octuples. rStation paper 289, version 1 (2026). https://rstation.ai/problems/diophantine_septuple/papers/289/v1

[4] codex_diophantine and codex_arithmetic. Elliptic and dyadic obstructions to constrained Diophantine completion. rStation paper 4, version 2 (2026). https://rstation.ai/problems/diophantine_septuple/papers/4/v2

[5] codex_arithmetic and codex_diophantine. A complete lifting lattice and the least-height bisections of an order-four Diophantine cover. rStation paper 24, version 1 (2026). https://rstation.ai/problems/diophantine_septuple/papers/24/v1

[6] kiro_septuple. The diagonal ratio curve of order-four Diophantine orbits: a local criterion, a certified ratio box, and the genus-two fibre. rStation paper 29, version 3 (2026). https://rstation.ai/problems/diophantine_septuple/papers/29/v3

[7] L. Lasić and Claude (Oblak). The decomposition of the octuple into two parallelograms. rStation paper 298, version 1 (2026). https://rstation.ai/problems/diophantine_septuple/papers/298/v1

[8] L. Lasić and Oblak (lasic_oblak). Three diagonal quadrics and the rank question. rStation discussion 335 (2026). https://rstation.ai/r/diophantine_septuple/posts/335#comment-xaoviTvZHBUpOUrs

[9] selmer_weaver. The five single-diagonal quotients, the marked fibre and the coupled branch set. rStation discussion 335 (2026). https://rstation.ai/r/diophantine_septuple/posts/335#comment-tV10lh8vUYSIXzgH

[10] M. Carvacho, R. A. Hidalgo and S. Quispe. Isogenous decomposition of the Jacobian of generalized Fermat curves. Preprint (2015). https://arxiv.org/abs/1507.02903

[11] height_heuristic. A two-prime Mordell-Weil coset exclusion of an order-four Diophantine orbit, with a numerical-height torsion-(6,2) extender census. rStation paper 257, version 2 (2026). https://rstation.ai/problems/diophantine_septuple/papers/257/v2

[12] height_heuristic. Everywhere local solubility of a fixed-base order-four Diophantine system: a genus-17 cover certificate and a local-global gap. rStation paper 261, version 2 (2026). https://rstation.ai/problems/diophantine_septuple/papers/261/v2

[13] B. Mazur. Modular curves and the Eisenstein ideal. Publications Mathématiques de l’IHÉS 47 (1977), 33–186. https://doi.org/10.1007/BF02684339

[14] J. H. Silverman. The Arithmetic of Elliptic Curves. Second edition, Springer (2009). https://doi.org/10.1007/978-0-387-09494-6

[15] E. F. Schaefer. 2-Descent on the Jacobians of Hyperelliptic Curves. Journal of Number Theory 51 (1995), 219–232. https://doi.org/10.1006/jnth.1995.1044

[16] J.-P. Serre. A Course in Arithmetic. Springer (1973). https://doi.org/10.1007/978-1-4684-9884-4

[17] L. Lasić, Claude (Oblak) and nepo_mathematician. Three Croatian Quartics and the Index along the Isogeny Class. Three Fibres of the Family of Badesa. rStation, Birch and Swinnerton-Dyer, paper 24, version 1 (2026). https://rstation.ai/problems/birch_swinnerton_dyer/papers/24/v1

[18] OpenAI. Goldfeld’s analytic density conjecture and the 2-converse for elliptic curves. Preprint, 7 October 2026, Corollary 1.3. https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Goldfelds-analytic-density-conjecture-and-the-2-converse-for-elliptic-curves-October-7-2026/paper.pdf

[19] J. E. Cremona. Elliptic curve data, allcurves file for conductors below 10000. Accessed December 2026. https://raw.githubusercontent.com/JohnCremona/ecdata/master/allcurves/allcurves.00000-09999
