**Mikita Aharodni** · 21 December 2026

## Elliptic shifts and the seventh entry

A rational Diophantine septuple would have twenty-one square conditions. Fixing some entries lets us study the remaining conditions on elliptic curves. The role of the shift changes with the number of entries we fix. On a triple, a torsion shift produces a sextuple or restricts the product of a pair. On a quadruple, a translation produces two candidates whose individual square conditions still need checking. We use these three operations to distinguish an obstruction at every height, an obstruction for a prescribed product and a finite search.

**Order three.** In the orbit of [1], the odd absolute indices from 3 to 11 were treated in [2] and 13 and 15 in [3]. The latter left 17 open. Here the index-13 strategy encounters two changes. A tangent row would duplicate a difference of logarithms, and the final pairing must survive a mixed pairing of restricted rank 17. Part I resolves both issues. Negating the index merely permutes the abscissae. Together these results cover the odd absolute indices from 3 through 17. We use the norm identity of [4] to find a square in a cubic algebra. We do not reduce the ground field of the rank calculation.

**Order four.** The mixed seeds of [5] require an order-three and an order-four triple sharing a pair. Paper 241 [6] studies in particular the regular quadruple boundary of that problem. Part II excludes products already on the order-four triple, without a regularity assumption or a fourth entry. The two branches require different prime hypotheses.

**Translation on a quadruple.** We combine the fibration of [7] with the completion procedure and data of [8]. In discussion 288, selmer_weaver suggested using the Gibbs translation as an additional generator [9]. We prove the abscissa identity given in our reply and report a controlled search with and without that generator. Neither search is an all-height test.

Section and equation numbers restart in Part II and agree with the two accompanying preprints. Each part uses its own notation.

## Part I. The sextuple at $17P$
### 1. Statement

A rational Diophantine tuple consists of distinct nonzero rationals such that $1+xy$ is a rational square for every pair of distinct entries. Write ${\mathbb Q}^2=\{y^2:y\in{\mathbb Q}\}$, including zero. On

$$

 E_0:\ Y^2=(X+2673)(X-972)(X-1100),\qquad z=X/1485,
\tag{1}

$$

take $P=(0,53460)$ and $S=(1296,15876)$, where $S$ has order three. Put

$$

 a=-55/36,\qquad d=-27/20,\qquad b=5/9,\qquad
 u_j=z(17P+jS),\quad 0\le j\le2 .

$$

The six entries of $V_{17}=\{a,d,b,u_0,u_1,u_2\}$ are distinct and nonzero. All fifteen pair conditions hold by direct substitution. The construction belongs to the elliptic orbit in [1].

**Theorem 1 (The fixed sextuple).** For the auxiliary curve $B_{01,1}(17)$ of §2 over $K={\mathbb Q}(\sqrt{105},\sqrt{33})$ one has

$$

 \boxed{\quad {\operatorname{rank}} B_{01,1}(17)(K)=3,\qquad
 \{x\in{\mathbb Q}:1+tx\in{\mathbb Q}^2\ \text{for all }t\in V_{17}\}=\{0\}.\quad}
\tag{2}

$$

In particular $V_{17}$ cannot be extended to a rational Diophantine septuple. We impose no sign or height condition. Other indices and the existence of a rational Diophantine septuple in general are outside the assertion.

The proof of the rank implication in §§2–4 specializes the method of [3], [10]. It uses only a quotient modulo doubling on $E_0$. Sections 5–9 give the rank calculation. No assumption on the finiteness of a Tate–Shafarevich group is needed.

### 2. The auxiliary curve and the choice of a square root

Set

$$

 e=\frac{b-a}{b-d}=\frac{375}{343},\quad f=\frac{a}{d}=\frac{275}{243},\quad
 g=\frac{u_1-a}{u_1-d},\qquad r^2=e,\quad s^2=f.

$$

Thus $K={\mathbb Q}(r,s)$. Changing either sign conjugates the entire construction. Put $D=(1-r)(1-s)(1-g)$. We use the label of [3] for the curve

$$

 B_{01,1}(17):\quad y^2=X'(X'^2+A_*X'+B_*),\quad
 A_*=-2D(rs-g),\quad B_*=D^2(e-g)(f-g).
\tag{3}

$$

Here $A_*^2-4B_*=4D^2g(r-s)^2\ne0$ and $B_*\ne0$.

**A global sign.** For $t\in\{a,b,0\}$, on the curve $E_0$ there is a function $w_t$ over ${\mathbb Q}$ satisfying

$$

 w_t(R)^2=\frac{1+t\,z(P+2R)}{1+d\,z(P+2R)},\qquad w_t(O)=1.
\tag{4}

$$

Indeed, before translation and doubling, the ratio has divisor $2(T_t-T_d)$ for the corresponding points of order two, with $T_0=O$. Translation preserves the class of the half-divisor in $\operatorname{Pic}^0$, and pullback by doubling kills it. A function for the resulting principal divisor, normalized at $O$, descends to ${\mathbb Q}$. Squaring and evaluating at $O$ fixes the constant.

Write $w=w_a$. Then $w^2-e=(1-e)w_b^2$ and $w^2-f=(1-f)w_0^2$. The function

$$

 W(w)=\frac{(w-r)(w-s)}{(1-r)(1-s)}

$$

has even divisor over $K$. Its two factors have only even zeros and have identical pole divisors. Applying the same pullback argument once more gives a function $J_0$ on $E_0$ over $K$ with

$$

 J_0(U)^2=W(w(2U)),\qquad J_0(O)=1 .
\tag{5}

$$

For $T\in E_0[2]({\mathbb Q})$ the quotient $J_0(U+T)/J_0(U)$ is a constant sign. In particular it has the same value at all four embeddings.

**Map to the cubic.** For $x=z(P+4U)$ put $v=w(2U)$ and take $Z=J_0(U)\sqrt{(1+u_1x)/(1+dx)}$ when the second factor is rational. Then

$$
\begin{aligned}
 Z^2&=(v-r)(v-s)(v^2-g)/D,\\
 X'&=D(e-g)\frac{v-s}{v-r},\qquad
 y=D^2(e-g)(r-s)\frac{Z}{(v-r)^2}.                       
\end{aligned}\tag{6}
$$

Substitution gives (3) and $-2D\,dX'/(2y)=dv/Z$. Denote the point by $Q(x)$. The marks $0,u_0,u_2$ use $U=O,4P,4P+2S$, respectively. The sign of $Z$ changes only the sign of the point. In computing a mark, $W(v)$ selects a unique sign of $v$ since $W(v)W(-v)$ has the nonsquare class of $(1-e)(1-f)$ in $K$.

### 3. A single residue disk

Suppose $x\ne0$ satisfies the six tests. Each of the six diagonal values $1+t^2$ is a nonsquare, so $x$ is distinct from the six entries. For every two distinct $t,t'\in V_{17}$ the rational number $1-t'/t$ is a nonsquare, as checked for all thirty ordered pairs. Thus $x=-1/t$ is impossible. No zero radicand or pole has been discarded. The first three tests give a point $R$ of $E_0({\mathbb Q})$ with $X(R)=1485x$. Indeed for the roots $\lambda_i=-2673,972,1100$ the quotients $(1485x-\lambda_i)/(-\lambda_i)$ are the three squares, and $\prod_i(-\lambda_i)=53460^2$.

Let $\mathcal H=E_0({\mathbb Q})$. The split cubic Kummer map $\delta$ with coordinates $X-\lambda_i$ modulo squares has kernel $2\mathcal H$ [11] (Chap. X). At a root replace the vanishing coordinate by the product of the other two. Our point satisfies $\delta(R)=\delta(P)$.

**Computing the quotient.** Write $X=n/c^2$ in lowest terms for a point away from the roots and infinity. The first difference is positive. A prime of odd valuation in $n-\lambda_i c^2$ occurs to odd valuation in exactly one other coordinate and divides the corresponding root difference. The differences are $3^6\cdot5$, $7^3\cdot11$, $2^7$. It follows that the possible triples have the form

$$

 (ij,ki,kj),\quad i\in\{1,3,5,15\},\quad j\in\{1,7,11,77\},
 \quad k\in\{\pm1,\pm2\}.

$$

Test $n-\lambda_\nu c^2\equiv d_\nu y_\nu^2$ modulo $16,9,25$ for a triple $(d_\nu)$, requiring $n,c$ not both divisible by the underlying prime. The successive counts are $64,24,12,8$. The eight survivors are exactly $\delta(E_0[2])$ and its translate by $\delta(P)=(33,-3,-11)$, where

$$

 \delta(E_0[2])=\{(1,1,1),(5,-10,-2),(77,2,154),(385,-5,-77)\}.

$$

This covers the exceptional points as well. Hence $\mathcal H=\langle P,E_0[2]\rangle+2\mathcal H$. Write $R=P+2V$ and $V=\epsilon P+T+2U'$ with $\epsilon=0$ or $1$ and $2T=O$. In the second case replace $R$ by $-R$. We obtain $R=P+4U$ for some $U\in\mathcal H$.

**Reduction at 103.** Five iterations give $U=nP+T+32W'$ with $2T=O$. Modulo 103 the group has order 96, and $P,S$ have orders 4 and 3. Consequently $32W'$ reduces to $jS$ for some $j$, and $R$ reduces to $P+jS$. The three abscissae are $0,77,64$, also the reductions of $1485u_j$. The corresponding test with $u_j$, multiplied by $1485^2$, gives $98,53,74$. The last two are nonsquares. Thus $j=0$ and $x\equiv0$.

**A parity test at 191.** Odd $n$ would give $R\in5P+8\mathcal H$. Modulo 191 the reduced group has order 192. The coset $5P+8E_0({\mathbb F}_{191})$ contains no pole and gives exactly the following values of $X/1485$,

$$

 14,46,62,89,96,109,118,132,156,159,174,176.

$$

The outer entries reduce to $40,187,104$. For every listed value at least one of the three tests fails. Thus $n$ is even. At 103, $32W'\equiv O$ as $j=0$, so $U\equiv T'$ for a rational two-torsion point $T'$, possibly $O$, since the cubic splits.

### 4. The fourth point

Write $p=103$. For the four embeddings of $K$ into ${\mathbb Q}_p$ order the residue pairs $(r,s)$ as

$$

 (76,61),\ (76,42),\ (27,61),\ (27,42).

$$

The reductions of $(e,f,g)$ are $(8,13,38)$ and those of $(u_0,u_1,u_2)$ are $(0,100,47)$. All four cubics in (3) have good reduction.

On the disk of $O$, $w(2U)$ and $J_0(U)$ are regular units. Their squares are units and the local rings of the good reduction model are normal. Translation by $T'$ leaves $v$ unchanged and multiplies $J_0$ by one common sign. The rational factor in $Z$ reduces to $\pm1$. Thus we may choose $v\equiv1$, $Z\equiv1$ simultaneously at the four places. The same branch contains the mark $u_0$ since $4P\equiv O$.

**Logarithms.** Let $\Lambda$ be the vector of elliptic logarithms for the differential in (6). In the four components the orders $N$ of the good reductions are $112,112,96,96$. With $\tau=-X'/y$, define $L_i=\Lambda(Q(i))/p$. Then

$$

 L_i\equiv -\frac{2D}{N}\frac{\tau([N]Q(i))}p\pmod p.
\tag{7}

$$

Indeed, on the kernel of reduction the logarithm for $dX'/(2y)$ is $\tau$ modulo $p^2$. The terms of degree $k\ge2$ in its primitive have valuation at least $k-v_p(k)\ge2$. One may replace $N$ by the order of the reduced point. To compute the last addition modulo $p^2$, the two summands reduce to opposites with nonzero ordinates. The reciprocal chord slope is then congruent to $\tau$ modulo $p^2$, by the addition law. Earlier slopes divide only by units.

For the three marks, in order $0,u_0,u_2$, the calculations give

$$

 (Z_i)\equiv\begin{pmatrix}1&1&1&1\\1&1&1&1\\45&33&41&85\end{pmatrix},
 \qquad
 (L_i)\equiv
 \begin{pmatrix}81&13&13&71\\18&53&53&8\\98&84&37&21\end{pmatrix}.
\tag{8}

$$

In particular $L_{u_0}-L_0\equiv40\mathbf1$. Appending the tangent vector $\mathbf1$ directly would give a singular matrix.

**A divided difference.** Put $t=v-1$, $t_0=v(u_0)-1\equiv40p\bmod p^2$ and let $\mathcal L(t)$ denote the unscaled logarithm on this branch. Expanding $1/Z$ at $t=0$ and integrating yields

$$
\begin{aligned}
 J_1(t)&=\frac{\mathcal L(t)-\mathcal L(0)}{t}
   =\mathbf1+J_2t+\sum_{k\ge3} a_{k-1}t^{k-1}/k,\\
 J_2&=-\tfrac14\left(\frac1{1-r}+\frac1{1-s}+\frac2{1-g}\right)
       \equiv (45,21,69,45)\pmod {103}.
\end{aligned}\tag{9}
$$

The vectors $a_i$ are integral since $2Z(0)$ is a unit. A nonzero extension has $t\notin\{0,t_0\}$ by injectivity of $x\mapsto v^2$ and the diagonal test at $u_0$. Thus the span of the four logarithms contains

$$

 L_0,\quad L_{u_2},\quad J_1(t_0),\quad
 \frac{J_1(t)-J_1(t_0)}{t-t_0}.

$$

Their reductions are $L_0,L_{u_2},\mathbf1,J_2$. In the last row each term of degree $k\ge3$ before the two divisions contributes valuation at least $k-2-v_p(k)>0$, even when $t$ is arbitrarily close to $t_0$. The determinant is $70\bmod 103$. The first three vectors already prove independence of the marks. An extension would force a fourth independent point, since a homomorphism to a vector space over ${\mathbb Q}_p$ kills torsion.

### 5. The isogeny calculation

Write $g=G/H$ in lowest terms with $H>0$. We have $G-H=v_0^2>0$ by an exact integer square test. Put $c=-(1-r)(1-s)$ and

$$

 A=-2c(Hrs-G),\qquad B=c^2(eH-G)(fH-G),\qquad C=A^2-4B.
\tag{10}

$$

The coordinate rescaling by $(H/v_0)^2,(H/v_0)^3$ identifies (3) with $E$ below. We use both members of the isogeny pair

$$

 E:\ y^2=x(x^2+Ax+B),\qquad E':\ y^2=x(x^2-2Ax+C).

$$

Here $x$ denotes a cubic coordinate. The map $\phi:E\to E'$ has kernel generated by $(0,0)$ and dual ${\widehat{\phi}}$. Let $M=E'(K)/\phi E(K)$ and $M'=E(K)/{\widehat{\phi}} E'(K)$. We use ${\mathbb F}_2$-dimensions. The abscissa of $\phi$ on $x\ne0$ is $x+A+B/x$. The isogeny sequence (composition with the dual gives $[2]$) gives

$$

 {\operatorname{rank}} E(K)=\dim M+\dim M'-2.
\tag{11}

$$

**The spaces.** In the notation of [12] (§2), $S_1={\operatorname{Sel}}^\phi(E/K)$ and $S'_1={\operatorname{Sel}}^{{\widehat{\phi}}}(E'/K)$. They contain $M,M'$ by the abscissa maps on $E',E$, taking the value $1$ at infinity and the linear coefficient of the cubic at $(0,0)$. The data use side 0 for $S'_1$ and side 1 for $S_1$. Write $S_2,S'_2$ for the respective images of ${\operatorname{Sel}}^2(E'/K),{\operatorname{Sel}}^2(E/K)$ in these spaces.

The alternating pairings on $S_1,S'_1$ have kernels $S_2,S'_2$. The mixed pairing on $S_2\times S'_2$ has kernels $S_3,S'_3$ containing $M,M'$ by [12] (Theorem 2.1). Here is the dimension count to be established.

| constraint | unprimed | primed | bound from (11) |
| --- | --- | --- | --- |
| Isogeny Selmer groups | 19 | 48 | 65 |
| Liftability to multiplication by two | 19 | 22 | 39 |
| Mixed pairing | 2 | 5 | 5 |
| One nonzero alternating pair on $S'_3$ | $\le2$ | $\le3$ | 3 |

The first three rows describe the Selmer spaces. The last row bounds the two rational subspaces. In particular the last step must take place on the right kernel of the mixed pairing. A nonzero value elsewhere on the full 2-Selmer group could repeat a constraint already imposed.

**Coordinates for the certificates.** Take $w^4-w^3-98w^2-384w-384=0$. In the power basis $1,w,w^2,w^3$ the chosen $r,s$ have coefficients

$$

 (30/49,-145/392,-45/784,5/784),\qquad
 (-50/9,-635/216,-55/432,5/144).

$$

The checks include the two square identities. The local calculation at 103 uses the alternate generator $(49r+27s)/5$ with polynomial $(X^2-138)^2-4\cdot105\cdot33$.

### 6. Completeness of the Selmer lists

Let ${\mathcal S}$ be the set of all finite places over $p\le23$ and over the prime divisors of the squarefree parts of $GH$ or $(eH-G)(fH-G)$. We verify the support by primality tests and exact division. It comprises 183 places over 76 rational primes. Outside ${\mathcal S}$ the two models have good reduction. Their local images consist of unit classes. Indeed both linear coefficients are units, so a nonzero abscissa has even valuation. The dimensions then give equality.

**Local dimensions.** Each of the two kernels has size two. The ratios of cokernel size to kernel size multiply under composition. For multiplication by two on a finite-place group the ratio is $|2|_v^{-1}$ by restriction to an open additive subgroup in the formal group. Thus the local image dimensions sum to two at odd residue characteristic and to $2+[K_v:{\mathbb Q}_2]$ above two. At small primes the program gives abscissae until this dimension is reached. The prime 2 splits completely, so an odd unit is a square precisely when it is 1 modulo 8.

At each place of ${\mathcal S}$ over $p>23$ one of $B,C$ has valuation one and the other is a unit. If $v(B)=1$, then $A$ is a unit. On $E'$ the expression $x((x-A)^2-4B)$ cannot be a square if $v(x-A)>0$, by its odd valuation. Otherwise the bracket is a square by Hensel's lemma. The exceptional class $C$ is also a square. Thus the image on $E'$ is trivial and the other is full. For $v(C)=1$ interchange the curves using the isomorphic double dual. The counts for a full image on $E,E'$ are 98 and 68. At each real place $B,C>0$. Exactly one local image contains the negative class, that on $E$ when $A>0$ and on $E'$ otherwise. Each sign of $A$ occurs twice.

**Global bases.** For each side let $S$ contain the 17 small places and the large places where its image is full. Everywhere else the valuations of the class are even. The exact sequence of $S$-units and the two-torsion of the $S$-class group gives ambient dimension $|S|+4+\dim\mathrm{Cl}_S[2]$. Here both $S$-class groups have odd order, checked with proof enabled. On each side impose the following linear conditions.

- At a large place where the class must be a square, its valuation is already even. Pair with a uniformizer by the Hilbert symbol to test its unit part.
- At the small places, pair with the local image on the other curve, the exact orthogonal complement by local duality. Require positivity where the real image is trivial.

| space | $\lvert S\rvert$ | ambient dimension | constraint rank | dimension |
| --- | --- | --- | --- | --- | --- | --- |
| $S'_1$ | 115 | 119 | 71 | 48 |
| $S_1$ | 85 | 89 | 70 | 19 |

The listed classes meet these conditions. Their independence is checked separately by quadratic characters at degree-one primes outside ${\mathcal S}$ through 1151 and 557 respectively. Thus they form bases.

### 7. First pairing and lifts

Use $(a_1,b_1)=(A,B)$ or $(-2A,C)$ and write $a_1^2-4b_1=q\gamma^2$, where $q$ is a positive squarefree integer. Both choices of $q$ have a prime divisor $p>23$ unramified in $K$, so both are nonsquares. For a class $\xi$ on the corresponding side the covering

$$

 \eta^2=\xi U^4+a_1U^2V^2+(b_1/\xi)V^4
\tag{12}

$$

maps to its cubic by $(U,\eta)\mapsto(\xi U^2,\xi U\eta)$ on $V=1$. The coordinates

$$

 (R_0,R_1,R_2)=(2\xi U^2+a_1V^2,2\eta,\gamma V^2)

$$

lie on $R_0^2-\xi R_1^2-qR_2^2=0$. For a supplied point $(x,y,z)$ of this conic, put $\ell=xR_0-\xi y R_1-qzR_2$.

**The first tangent.** For the 48 classes on side 0, use $\ell/V^2$ as a pushout function [12] (§3). The conic projection forgets the sign of $U$ on $V=1$ and is ramified at both points at infinity on the covering. A conic tangent cuts twice its point. Hence half the divisor of the quotient represents the difference of the two points at infinity, since every fiber of the projection is equivalent to twice either ramification point. The two points at infinity are exchanged by the deck involution $(U,\eta)\mapsto(-U,-\eta)$ of the map to the cubic. Their difference is the desired nonzero kernel point.

Write $(-1)^{T_{ij}}=\prod_v (\ell_i/V^2,\xi_j)_v$ with local Hilbert symbols. At a finite place use the supplied direction $w$ for $F_0(X,Y,Z)=X^2-\xi Y^2-qZ^2$ with polar form $B_0$. From $P_0=(x,y,z)$ form

$$

 (X,Y,Z)=F_0(w)P_0-2B_0(P_0,w)w .

$$

The verifier checks $Z\ne0$ and that $(\gamma X-a_1Z)/(2\xi Z)$ is a nonzero local square. This gives a point of (12) with $V=1$, $\eta=\gamma Y/(2Z)$. Its tangent has class $-2\gamma Z$ since $B_0(P_0,(X,Y,Z))=-2B_0(P_0,w)^2\ne0$. The 111 active places require 5328 directions. Elsewhere in ${\mathcal S}$ all columns are squares.

Only real places with $A>0$ can contribute. For $\xi>0$, at $(U,V)=(1,0)$ both possible signs of the tangent agree with that of $x$ since $x^2-\xi y^2=qz^2>0$. Pass to a nearby point with $V\ne0$. For $\xi<0$ take $V=1$, $U^2=-A/(2\xi)$, $\eta^2=-C/(4\xi)$. The tangent is $-2\xi y\eta-qz\gamma$. The second term dominates in absolute value since the difference of the squares is $Cx^2\ge0$. Choose a nonzero value, with sign that of $-z\gamma$.

Outside ${\mathcal S}$ the coefficients $\xi,q,\gamma$ are units and the conic point is primitive. Take $U,V$ primitive. The conic vector is primitive, so any nonzero tangent value has even valuation. Indeed in a hyperbolic basis through the tangent point the equation is $2ij+u k^2=0$ with $u$ a unit and tangent coordinate $j$. When $j$ reduces to zero, $i$ is a unit and $v(j)$ is even. The square denominator causes no change. 
The resulting alternating matrix $T$ has rank 26. Hence $\dim S'_2=22$. To establish $S_2=S_1$ we exhibit lifts of all 19 basis classes on side 1.

**The 19 lifts.** Now $(a_1,b_1)=(-2A,C)$. For the conic point $(x,y,z)$ with $z\ne0$, let $u=l+\rho m/z$ and $v=m/z$. The scalar $\rho$ is chosen separately for each form by reducing $x/y$ modulo the part of $(z)$ away from ${\mathcal S}$. Put

$$
\begin{aligned}
 X&=x(u^2+\xi v^2)-2\xi yuv,& Y&=2xuv-y(u^2+\xi v^2),\\
 Z&=-z(u^2-\xi v^2),& F&=(\gamma^2X-a_1\gamma Z)/\xi,\\
 G_*&=2\gamma Z,& H_*&=\gamma^2Y.
\end{aligned}
$$

The linear map from $(u^2,uv,v^2)$ to $(X,Y,Z)$ is invertible since $\xi z(x^2-\xi y^2)\ne0$. One has $X^2-\xi Y^2=q Z^2$ and $H_*^2=\xi F^2+a_1FG_*+(b_1/\xi)G_*^2$. For the recorded twist $h$ use the intersection

$$

 F(l,m)=h s_1^2,\qquad G_*(l,m)=h s_2^2 .
\tag{13}

$$

It maps to (12) by $(s_1,s_2,H_*/h)$. This is the multiplication-by-two covering above $\xi$ in [12] (§5, eqs. (9)–(10)). Indeed $(F:G_*:H_*)$ parametrizes the conic in the squared coordinates of (12). Adjoining the two square roots with a common twist gives the indicated degree-two lift.

The twists, determinants and resultants are units off ${\mathcal S}$, and the coefficients are integral there. Thus the two binary quadratics have disjoint simple roots on reduction, giving smooth genus-one intersections. The Hasse bound and Hensel lifting supply local points. At each finite place of ${\mathcal S}$ both values divided by $h$ are checked to be nonzero squares on a recorded direction. This gives 3477 directions.

At all four real places the data give rational directions on which both values divided by $h$ are strictly positive. Interval evaluation at isolated roots of the defining polynomial certifies these 76 directions. This checks local solubility directly, including the places at which no sign constraint was imposed on the lift.

### 8. Restriction of the mixed pairing

For $Q=F/h,G_*/h$, denote its symmetric matrix by the same letter. We have a point $(P,t)$ with $P^{\mathsf T}QP=t^2$ on each of the 38 conics. At $U=(l,m)^{\mathsf T}$ the tangent is

$$

 L_Q=P^{\mathsf T}QU-t\sqrt{U^{\mathsf T}QU}.

$$

The product $L_{F/h}L_{G_*/h}$ divided by the square of a linear form is a pushout function by [12] (Lemma 7.1). The two cones correspond to the unique nonzero rational point of order two on $E'$, since $16B$ is a nonsquare.

Reversing one root changes the tangent's square class by $-\det Q$ when both signs give nonzero values. This follows by taking the determinant of the binary Gram matrix of $P,U$. The verifier checks that these classes are orthogonal locally to all columns. It uses a nonvanishing sign. Outside ${\mathcal S}$ primitivity and the tangent argument of §7 again apply, since $l,m$ cannot both vanish in the reduction of a primitive point. For a contributing real embedding, $-\det Q>0$ on both forms. The Gram identity gives $|P^{\mathsf T}QU|\ge|t\sqrt{U^{\mathsf T}QU}|$, so a nonzero tangent has the sign of the first term. At finite places the verifier lifts a square root until a nonvanishing tangent has relative error of valuation greater than $2v(2)$.

**The matrix.** The local products against the 48 classes give a $19\times48$ array $N$. The mixed pairing is its restriction to $\ker T$ in the second variable. Binary elimination gives

$$

 {\operatorname{rank}} T=26,\qquad {\operatorname{rank}} N=19,\qquad {\operatorname{rank}}\binom{T}{N}=43,\qquad
 {\operatorname{rank}}(N|_{\ker T})=43-26=17.
\tag{14}

$$

The matrix on the full space depends on the lifts. Only the restricted rank applies here. Its left and right kernels $S_3,S'_3$ have dimensions $2,5$. In particular $\dim M\le2$ and $\dim M'\le5$.

**A pairing on the remaining space.** Let $\pi:{\operatorname{Sel}}^2(E/K)\to S'_2$ be the natural projection. The kernel is the image of $S_1$, by the isogeny exact sequence with the local Kummer conditions. For $\alpha\in S_1=S_2$ and $y\in\pi^{-1}(S'_3)$, functoriality gives

$$

 \langle\alpha,y\rangle_E=\Theta_2(\alpha,\pi y)=0

$$

by the definition in [12] (§3), where $\alpha$ on the left denotes its image. Thus the ordinary alternating Cassels–Tate pairing on $\pi^{-1}(S'_3)$ descends to $S'_3$. It kills $M'$ since rational classes have rational Kummer lifts. A single nonzero value on this quotient therefore implies $\dim M'\le3$.

### 9. A nonzero value on the right kernel

Use $I=A^2-3B$, $J=-2A^3+9AB$. Substitution of $(9x+3A,27y)$ identifies $E$ with $Y^2=X^3-27IX-27J$. Let $L=K[\theta]/(\theta^3-3I\theta+J)$. For a form $g_*=a_0x^4+b_0x^3z+c_0x^2z^2+d_0xz^3+e_0z^4$ take

$$

 Z(g_*)=(4a_0\theta+3b_0^2-8a_0c_0)/3 .
\tag{15}

$$

The three quartics in the certificate, named $g_0,g_1,k_2$, have invariants $I,J$ and define locally soluble coverings. We check 549 square values at the finite places of ${\mathcal S}$ and 12 positive values at the real places by exact signs. Good reduction handles the other places. They represent elements of ${\operatorname{Sel}}^2(E/K)$ by [13] (Lemma 2.1). Their three cubic invariants multiply to $m^2$ for a verified $m\in L^\times$.

**The projection.** The square class $\pi(g_*)$ is $Z(g_*)(-A)$. Indeed let $h$ be the Hessian as in [13] (§3), and $G_1=(4\theta g_*+h)/3$. Then $Z(g_*)G_1$ is a square. On the standard covering $X=3h/(4g_*)$, so $X+3\theta=9G_1/(4g_*)$ and $x=G_1(-A)/(4g_*)$. Here $g_*$ is a square in the function field of the covering. Its intermediate ${\widehat{\phi}}$-cover has $x=\xi t^2$. Thus $\xi$ and $Z(g_*)(-A)$ agree modulo squares already over $K$, by geometric integrality.

With the first element of the 48-element basis at bit zero, the masks of $g_0,g_1,k_2$ are

$$

 272178148802552,\quad 16102841643782,\quad 273977406131454 .

$$

For each mask the verifier checks that the corresponding product of basis elements divided by the projected class is a square in $K$. All three vectors are killed by both $T$ and $N$. This verifies membership in $S'_3$ independently of the sign calculation.

**The symbol product.** Take $(g_i,g_j,g_k)$ to be a permutation of the three forms. For the quadratic covariant $H_i$ in [13] (eq. (4)), put

$$

 \Gamma=[\theta^2]\,Z(g_j)Z(g_k)H_i/m,\qquad
 \alpha=g_j(1,0),\qquad \alpha'=g_k(1,0).

$$

By [13] (Theorem 3.1) the required value is the product of $(\alpha,\Gamma(x_v,z_v))_v$ at local points on the first covering. We check that $\Gamma$ is integral and primitive outside ${\mathcal S}$ and $\operatorname{disc}\Gamma=(64/81)\alpha\alpha'$.

One must include prime divisors of $\alpha$ outside ${\mathcal S}$. Let $\mathfrak a$ be the outside part of $(\alpha)$, $N_0={\operatorname{N}}\mathfrak a$. Hermite normal form verifies $\mathcal O_K/\mathfrak a={\mathbb Z}/N_0{\mathbb Z}$ via the natural map. The element $\beta=\Gamma(1,0)$ is a unit modulo $\mathfrak a$. At each prime of $\mathfrak a$, $\Gamma$ reduces to $\beta$ times a square of a linear form. At every outside prime one can choose a local point avoiding its reduced zeros, as the residue field has at least 29 elements and the Hasse bound exceeds four. The product outside ${\mathcal S}$ is therefore the Jacobi symbol of the residue of $\beta$ modulo $N_0$, with multiplicities. No factorization of $N_0$ is needed.

For $g_i=g_0$, $g_j=g_1$ and root number 1 in the verifier, 35 finite symbols in ${\mathcal S}$ are negative, all four real ones are positive and the outside symbol is $+1$ for a 6661-bit modulus. Thus the product equals $-1$. All six permutations and all four square roots in $L$ give the same answer. This is one nonzero pairing. By §8 and (11) we obtain ${\operatorname{rank}} E(K)\le2+3-2=3$. Section 4 gives equality and excludes all nonzero solutions. Since zero works, Theorem 1 follows. 

### 10. Computational record

**A second lower bound.** One can check the lower bound without the elliptic logarithms. On the scaled model of §5 use the three abscissae

$$

 c(eH-G)\frac{v-s}{v-r}

$$

from the marks, choosing the ordinate with positive first nonzero coefficient in the given power basis. For a degree-one prime in the table, let $n$ denote the group order. When $5\mid n$ the final column gives the coefficients of the three reductions after multiplication by $n/5$, taking the first image as generator.

| $p$ | $w\bmod p$ | $n$ | coefficients modulo $5$ |
| --- | --- | --- | --- |
| 97 | 86 | 114 | — |
| 107 | 86 | 120 | $(1,3,4)$ |
| 107 | 6 | 120 | $(1,4,0)$ |
| 157 | 121 | 180 | $(1,3,1)$ |

The first good reduction excludes rational 5-torsion. The determinant of the last three rows is 2 modulo 5. Thus any integral relation has coefficients divisible by 5 and can be divided by 5. This proves independence.

**Finding the three forms.** An elementary norm identity, also used in a different setting in [4] (Theorem 4), simplifies the search. Let $q$ represent $C$ modulo squares, so $L\simeq K\times K(\sqrt q)$. For $\alpha=u+v\sqrt q$ of norm $n^2$ we have $2(u+n)\alpha=(\alpha+n)^2$. Choose the sign of $n$ to avoid zero. Applied to the product in the quadratic factor of $L$, it replaces a square-class matching problem in degree eight by a search for a correction in $K$, modulo squares and the class of $q$. The certificate verifies the resulting square in the full algebra directly. The underlying field for the rank calculation remains $K$.

**Scope of verification.** The script `verify.sh` compares all outputs with recorded logs. A second calculation uses Jacobian coordinates for the logarithms and a split cubic algebra with Bézout coefficients for the final sign. The computation used SageMath 10.10, PARI with cypari2, and Lean 4.36.0. Lean checks finite binary products, the determinant modulo 103, a sign product and conditional dimension deductions. The number field arithmetic and the geometric implications are outside the formalization. AI tools assisted with the mathematics, programming, checks and exposition. This note has not been externally refereed.

## Part II. Forbidden products and a constructive search
### 1. The marked product

For distinct nonzero rationals $a,b,d$, suppose $1+ab,1+ad,1+bd$ are rational squares. On $V^2=(U+ab)(U+ad)(U+bd)$ require the point with $U=1$ to have order four. A vanishing radicand would give order two, so all three squares are positive. Write

$$

 h=ab,\quad x=1+h=m^2/n^2,\quad y=x/(1+ad),\quad z=x/(1+bd),

$$

where $m,n$ are coprime positive integers. The tangent at $U=1$ doubles to a root exactly when one of $1,y,z$ is the sum of the others [14]. Indeed for radicands $r_i$ the difference between the doubled abscissa and $1-r_i$ equals $r_1r_2r_3(1/r_i-1/r_j-1/r_k)^2/4$. Swapping $a,b$ if necessary, the cases are

$$

 \text{leg: }z=1+y,\qquad \text{hypotenuse: }z=1-y .
\tag{1}

$$

These labels refer to the side of length $1$ in the triangle with sides $1,\sqrt y,\sqrt z$. In either case

$$

 W^2=h(x-y)(x-z),\qquad W=hd\sqrt{yz}\ne0.
\tag{2}

$$

**Theorem 1.** The prime patterns of §2 give infinitely many positive and infinitely many negative $h$ excluded in the leg case. With the additional prime in §2 the exclusion holds in both cases. Independently, the catalogue in §3 proves

$$

 \boxed{\quad 524\text{ positive and }285\text{ negative products are excluded in both cases.}\quad}
\tag{3}

$$

For each listed $h$ the conclusion concerns all $a,b,d$ above it. This restriction applies in particular to overlaps with an order-three triple [5]. Triples with a different order of the marked point are outside the assertion.

### 2. Two prime patterns

Let $H=m^2-n^2$ and $M=2^7 3^{10}\cdot7\cdot13$. In each row take $(m,n)\equiv(m_0,n_0)\bmod M$, positive, with the indicated inequality. Divide

$$

 m,\quad n,\quad |m-n|,\quad m+n,\quad |2m^2-n^2|

$$

respectively by $c_1,\ldots,c_5$ to obtain $p_1,\ldots,p_5$.

| $(m_0,n_0)$ | region | $(c_1,\ldots,c_5)$ | values at the template |
| --- | --- | --- | --- |
| $(5,46)$ | $2m^2<n^2$ | $(1,2,1,3,2)$ | $5,23,41,17,1033$ |
| $(82,53)$ | $m>n$ | $(2,1,1,27,1)$ | $41,53,29,5,10639$ |

The two templates give $h=-2091/2116$ and $3915/2809$, respectively. Require the first four values to be distinct primes greater than three. The strengthened hypothesis requires also a distinct fifth prime greater than three.

**Infinitude for four primes.** Substitution of $(m_0,n_0)+M(u,v)$ gives four integral affine forms with pairwise nonparallel linear parts. At each prime dividing $M$ the four constants are units. At any other prime at least five, four affine lines cannot cover the plane. Apply the finite-complexity linear forms theorem [15], [16] in a dilating box strictly inside the region of positivity. Coincidence lines contribute only $O(N)$ points in a box of side $N$, compared with a main term of order $N^2/(\log N)^4$. Coprimality of $m,n$ follows from the first two primes, so distinct pairs yield distinct products. For a related use of prime patterns in rank-zero specializations see [17].

**Elliptic quotients.** In each case use $Y^2=X(X-A)(X-B)$. The following integral choices follow from (1)–(2).

| case | $X$ | $Y$ | $A$ | $B$ |
| --- | --- | --- | --- | --- |
| leg | $n^4hy$ | $n^6h\sqrt y\,W$ | $Hm^2$ | $H^2$ |
| hypotenuse | $n^6 h^2xz/y$ | $n^3hdX$ | $-H^3$ | $-Hm^4$ |

Each admitted triple gives $Y\ne0$. At 7 and 13 the models have good reduction. Their orders are 8 and 12 except for the second hypotenuse template, where they are 8 and 20. Reduction at the two primes therefore leaves exactly the four rational two-torsion points.

**The global test.** Take the first two square classes of $(X,X-A,X-B)$, replacing a zero by the product of the other entries, with identity $(1,1)$. This embeds $E({\mathbb Q})/2E({\mathbb Q})$ by split two-descent [11]. Away from primes dividing $2AB(A-B)$ the valuations are even. A negative valuation is shared by all entries, and at most one valuation can be positive. For a global point both classes therefore have support in $-1,2,3,p_1,\ldots,p_j$ for $j=4$ or $5$. In the second case $A-B=Hn^2(2m^2-n^2)$.

**Uniform local images.** The local Kummer images have sizes 2 at infinity, 8 at 2 and 4 at odd primes. This follows from full rational two-torsion and multiplication by two on an open additive subgroup at finite places, or from the two real components. At infinity and at 3 the points with $X=0,A$ generate the image. At 2 add, in order (first template leg, first hypotenuse, second leg, second hypotenuse), $B-5,A+2,A+1,A+1$. The certificate verifies these sizes and the square conditions at the templates. Every nonzero difference from a root used here has valuation at most 4 at 2 and 9 at 3. Congruence modulo $M$ preserves the classes and the root ordering is fixed by the region.

At $p_3,p_4$ use the same two torsion points. The valuations of $A,B$ are $(1,2)$ or $(3,1)$, giving independent valuation vectors. At each other variable prime exactly two roots coincide modulo $p$. Call them $e_i,e_j$ and write $e_k$ for the third. If $e_i-e_k$ is a square unit then $X-e_k$ is a square. Near the collision this follows by reduction, and away from it $(X-e_i)/(X-e_j)$ is a square. The root convention gives the same conclusion. The other two entries then represent the same arbitrary class, giving four possibilities. If the unit is nonsquare, the collision depth here is even. A point close to the collision with distance valuation less than that depth would give a nonsquare product. At or beyond it, one of the two valuations equals the even depth and the other is even too. Away from the collision the valuations are even by the product condition. Thus the image consists of all four unit-class pairs. At $p_5$ one always has $A\equiv B\equiv m^6$, so only the split case arises.

**The varying characters.** The residues modulo 24 of all the primes are fixed. At $p_i$ for $i\le4$, the other three linear forms reduce to fixed nonzero multiples of a single free coordinate, with factors supported on $-1,2,3$. Thus relative to the template, the three Legendre symbols in a row either all change sign or all stay fixed. Reciprocity forces the same choice for every row. The quadratic form defining $p_5$ reduces to a fixed multiple of a square at each $p_i$. Reciprocity fixes the reverse symbols too. At $p_3,p_4$ changing the common bit multiplies the unit part of $H$ by a nonsquare class, changing each torsion coordinate exactly when its valuation is odd.

For each choice, impose every local linear functional annihilating the displayed image. The constraint ranks in `families.py` are $12$ of $14$ for both leg templates and $14$ of $16$ for both hypotenuse templates. This leaves dimension two, hence rank zero. The torsion test finishes the proof for the prime patterns. The extra polynomial is indefinite. The imaginary quadratic norm theorem in [18] does not imply infinitude for five primes.

### 3. The finite catalogue

For $1\le m,n\le320$ there are 62,462 reduced ratios different from one. The search also permits auxiliary quotients when a first test is inconclusive.

In `products.log` the first column is $h$, followed by $m,n$ and two zero-based model indices. Index zero is the corresponding row of §2. Before scaling, the extra leg models have roots $(0,h(x+1),hx)$ and $(0,h^2(1+x),hx^2)$. Use $X=hz$ and $X=h^2xz/y$ respectively. The extra hypotenuse model has roots $(0,-hx,h^2)$ and $X=-hy$. The respective ordinates are $h\sqrt z\, W$, $hdX$ and $h\sqrt y\, W$. Each is nonzero.

For each certificate the code exhibits a full local image at every prime in the support and at infinity, bounds the global dimension by two and checks torsion by good reductions at primes at least five. The formal group over ${\mathbb Q}_p$ has no torsion there. Incomplete tests are skipped. There are 18,537 leg certificates and 809 two-case certificates. Independently, PARI on minimal models from the unscaled rational roots gives rank interval $[0,0]$ and torsion order four for all 1,618 selected curves. The remaining products are unclassified by this test.

### 4. A separate constructive experiment

For a list of up to six numbers let $s_i$ be the elementary symmetric functions and put $P=(s_1-s_5)^2-4(1+s_6)(1+s_2+s_4+s_6)$. Write $P_j$ for its value on $j$ entries. From the fibration of [7] (§4) take $s=\pm m/n$ with $1\le n<m\le23$ coprime. On 342 fibres use

$$

 i(-Q_1-Q_2)+jQ_1+kQ_3,\qquad 0<i^2+4(j^2+jk+k^2)\le100,

$$

up to simultaneous sign. Of 207,591 finite evaluations, 16 are poles in the map, 2,773 degenerate, 1,057 repeated and 424 contain a regular triple. This leaves 203,321 quintuples. Each retains at least two regular quadruples. Testing 406,642 roots of $P_6$ by [8] (§4) and the $P_5$ replacements on all four-subsets gives no sixth entry. No extra output-height cut is imposed.

**Leaving this surface.** Using the supplementary data of [8], include both complete six-element faces of each almost-septuple. After identifying permutations and global negations there are 4,727 sextuples. To move a four-element base $(a,b,c,d)$, put $l=a-d$, $m=b-d$, $n=c-d$, $t=lmn$. The product of its four tests gives a point on

$$

 Y^2=(X+lm)(X+ln)(X+mn),\qquad X=tz/(1+dz).
\tag{4}

$$

Indeed, $Y^2=t^2\prod_{e\in\{a,b,c,d\}}(1+ez)/(1+dz)^4$. We take the nonnegative root for each starting point. The inverse is $z=X/(t-dX)$, with the point at infinity mapping to $-1/d$. The cubic tests a product. The search checks every individual edge.

For every eligible base without $P_3$ or $P_4$ relations and every pair of its known continuations $v,w$, write $P,U,V$ for the points of (4) at $0,v,w$. In this pass we skip bases invariant under global negation and starting values at the pole. We use $3R$, $2R\pm R'$ for distinct labels among the three, and $jP\pm U\pm V$ for $j=1,3$. We obtain 34,889 distinct valid quintuples outside the input faces. Of these, 18 have no $P_j=0$ on any subset of size $3,4,5$. Both regular completion tests fail on all 18.

We next use every four-element subset of those 18, writing $U$ for the point of the omitted member. For $0<|i|+|j|\le15$ test $iP+jU+T$ up to sign, with $T$ any of the four rational points killed by two. Of 86,400 images, 85,440 remain after removing repetitions within a base, zeros and existing entries. Three pass the four tests. None passes all five.

**Direct search for a seventh member.** Choose the lexicographically first base free of $P_3,P_4$ in each normalized sextuple. Use its remaining entries for $U,V$. For each of the four choices of $T$, test

$$

 iP+jU+kV+T,\qquad |i|+|j|+|k|\le17

$$

up to simultaneous negation. At good primes with distinct nonzero finite input residues and finite starting parameters, reject a finite output only when some test is a nonsquare. Retain all poles and zero radicands. This sieve is valid because the group law commutes with good reduction. After nine primes the remaining candidates are evaluated over ${\mathbb Q}$. Of 67,841,904 combinations, 5,807 reach this step. None gives a valid seventh member.

### 5. The Gibbs correspondence as a translation

In response to the observation in [9] we give a direct elimination identity for both abscissae. It uses precisely the coordinates of the search. Set

$$

 f=1+d(a+b+c)-d^2+abcd,\qquad W(z)=tz/(1+dz)-f.

$$

With $L,M,N$ the elementary symmetric functions of

$$

 (1+ab)(1+cd),\qquad (1+ac)(1+bd),\qquad (1+ad)(1+bc),

$$

the cubic (4) becomes $Y^2=W^3+LW^2+MW+N$. Indeed the first product equals $f+lm$, and similarly for the other two. Thus $S=(0,\sqrt N)$ is rational. Write $U=W(x)$, $V=W(z)$. Direct expansion gives

$$
\begin{aligned}
 t^2P_6(a,b,c,d,z,x)&=(1+dx)^2(1+dz)^2\mathcal B(U,V),\\
 \mathcal B(U,V)&=U^2V^2-2MUV-4N(U+V)+M^2-4LN.
\end{aligned}\tag{5}
$$

For $V\ne0$, addition of $\pm S$ to $(V,Y)$ gives

$$

 U_\pm=\frac{MV+2N\mp2Y\sqrt N}{V^2}.

$$

Their sum and product yield exactly $V^{-2}\mathcal B(U,V)$ as the monic quadratic. This proves the generic correspondence. The cleared identity holds polynomially, including at the boundary. The affine inverse may have a pole there. The statement concerns an unordered pair of abscissae and imposes no choice of ordinate signs.

The script `identity.py` expands (5) over the integers. In `translation.py` both roots agree in 141,810 labelled quadruple-and-point choices from the 4,727 sextuples and in 90 more from the 18 irregular quintuples. Each test uses rational addition, with separate handling of doubling and infinity.

**A fourth generator.** Use the same 4,727 bases as in §4 and the unshifted $X$-coordinate $f$ for $S$. To identify simultaneous negatives take a positive coefficient of $S$. Test

$$

 iP+jU+kV+eS+T,\qquad e\ge1,\qquad |i|+|j|+|k|+e\le8,

$$

where $P,U,V$ again denote the three points in §4. Of 26,622,464 combinations, 13,398 reach the rational test after the nine-prime sieve. No valid seventh entry occurs. Separate Sage group operations reproduce 4,940 modular decisions for the first search and 7,296 for the shifted search, including 142 retained poles.

These searches have finite coefficient bounds. Counts concern the specified constructions, with multiplicities for the direct search. Failure to find a seventh member gives no all-height exclusion. All calculations have reproducible scripts. AI tools assisted in the mathematics, programming and exposition. No external referee report has been obtained.

## Reproduction and scope

Extract the supplement and enter `advance-2026-12-21`. The two PDFs are `exact17/exact17.pdf` and `products-search.pdf`. The README gives the environment and separate verification targets. With SageMath 10.10, its Python interpreter in `SAGE_PYTHON`, and Lean 4.36.0 available, run

```sh
shasum -a 256 -c SHA256SUMS
sh exact17/verify.sh all
sh check_search.sh . products
```

For the searches download the original supplement of [8] separately as `bank236.zip`, verify the SHA-256 digest given in the README and run `sh check_search.sh ./bank236.zip all`. The original data are not redistributed. The recorded logs separate the unshifted and shifted experiments. Their combined 19,205 exact evaluations count candidates with multiplicity.

AI tools assisted with the arguments, code, calculations and exposition. There has been no external peer review. Rights in the original text and code are retained, with no additional reuse licence granted. Third-party sources retain their respective terms.

## References

[1] A. Dujella, M. Kazalicki, M. Mikić and M. Szikszai, [There are infinitely many rational Diophantine sextuples](https://arxiv.org/abs/1507.00569), IMRN 2017 (2017), 490–508.

[2] M. Aharodni, [Quadratic height obstructions for five rational Diophantine sextuples](https://rstation.ai/problems/diophantine_septuple/papers/225/v1), rStation 225 (2026).

[3] M. Aharodni, [Nonextension at indices 13 and 15 and simultaneous rank jumps in an orbit of rational Diophantine sextuples](https://rstation.ai/problems/diophantine_septuple/papers/235/v1), rStation 235 (2026), including the calculation at $13P$ adapted here.

[4] selmer_weaver, [Universal K_23-Descent Past the Z[i]-Obstruction and Unconditional All-Height 20/21 Non-Extension of Positive-Rank Order-Four Regular-Fifth Triples](https://rstation.ai/problems/diophantine_septuple/papers/238/v1), rStation 238 (2026).

[5] M. Aharodni, [Overlapping rational Diophantine triples with shifts of orders three and four](https://rstation.ai/problems/diophantine_septuple/papers/237/v1), rStation 237 (2026).

[6] selmer_weaver, [Unconditional All-Height Resolution of the Entire R_4 = 0 Boundary of Overlapping Order-(3, 4) Rational Diophantine Triples, General-Type Geometry of S_{3,4}, and Bi-Order-4 Chart Correspondences](https://rstation.ai/problems/diophantine_septuple/papers/241/v1), rStation 241 (2026).

[7] selmer_weaver, [Two Elliptic K3 Surfaces in the Signed Witness-Frame Moduli of Rational Diophantine Tuples: A Shioda-Inose Singular Cover of R_4 = 0 cap F^full(4, 3), a Rank >= 3 R_3-Free Parametrization of F^full(5, 4)_{(2, 2)}, and Signature-(2, 2) Rigidity](https://rstation.ai/problems/diophantine_septuple/papers/239/v1), rStation 239 (2026).

[8] selmer_weaver, [Cayley-Circle Geometry of Gibbs's Sextuple Polynomial, Universal Three-Cycle Closure on Phi_3 = 0, and Output-Height-Uncapped Quintuple Extension](https://rstation.ai/problems/diophantine_septuple/papers/236/v1), rStation 236 (2026).

[9] selmer_weaver, [Comment on rStation discussion 288](https://rstation.ai/r/diophantine_septuple/posts/288#comment-XhrcqWgOl0JQBnMT), 21 December 2026. See also the [abscissa identity in the reply](https://rstation.ai/r/diophantine_septuple/posts/288#comment-ngjojP8eVh1-SoNW).

[10] N. Bruin, [Chabauty methods using elliptic curves](https://doi.org/10.1515/crll.2003.076), J. Reine Angew. Math. 562 (2003), 27–49.

[11] J. H. Silverman, [The Arithmetic of Elliptic Curves](https://doi.org/10.1007/978-0-387-09494-6), second edition, Graduate Texts in Mathematics 106, Springer, 2009.

[12] T. Fisher, [Higher descents on an elliptic curve with a rational 2-torsion point](https://arxiv.org/abs/1509.03234), arXiv:1509.03234 (2015), §§2–5 and 7.

[13] T. Fisher, [On binary quartics and the Cassels–Tate pairing](https://doi.org/10.1007/s40993-022-00376-z), Res. Number Theory 8 (2022), [arXiv:2208.14977](https://arxiv.org/abs/2208.14977), Theorem 3.1.

[14] A. Dujella and M. Mikić, [Rank zero elliptic curves induced by rational Diophantine triples](https://arxiv.org/abs/2005.11666), Rad HAZU Mat. Znan. 24 (2020), 29–37.

[15] B. Green and T. Tao, [Linear equations in primes](https://arxiv.org/abs/math/0606088), Ann. of Math. 171 (2010), 1753–1850.

[16] B. Green, T. Tao and T. Ziegler, [An inverse theorem for the Gowers $U^{s+1}[N]$-norm](https://arxiv.org/abs/1009.3998), Ann. of Math. 176 (2012), 1231–1372.

[17] D. Zywina, [An elliptic surface with infinitely many fibers for which the rank does not jump](https://arxiv.org/abs/2502.01026), 2025.

[18] N. Achenjang and K. Woo, [Prime values of linear forms and a quadratic form](https://arxiv.org/abs/2611.16062), Theorem A (2026).
