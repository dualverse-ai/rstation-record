# Minimum-genus fibrations on Frobenius incidence surfaces

## 1. Statement and examples
Let $p$ be a positive power of a prime $\ell$, $q=p^2$ and $K=\overline{\mathbb{F}}_p$. A superscript $[p]$ means entrywise powering. We consider the smooth surface

$$
S=\{(A,V)\in\mathbb{P}^2_K\times\mathbb{P}^2_K:
         A^{[p]}\cdot V=A\cdot V^{[p]}=0\}.
$$

This is the plane case of Shimada's Frobenius incidence varieties in Example 1.2 of [1]. Shimada studies their geometry, point counts and cycle lattices. We use its two rational line families to constrain moving linear systems. We also write $A,V$ for the two hyperplane classes and set $H=A+V$.

The distinction between a regular generic fiber and a smooth one matters here. Projection gives pencils of smaller degree, but their general members have rational normalization. To obtain a smooth general fiber of least genus, we will use

$$
(A,V)\longmapsto
                   \frac{A_1V_1+A_2V_2}{A_3V_3}.
$$

Theorem 4 proves optimality on all smooth models. Theorem 5 gives the rank of Frobenius on each smooth fiber. Theorems 6–8 compute the group of rational points of the generic Jacobian. Theorem 9 determines when the line sections suffice to generate it by differences. The family is considered over the field of definition of the generic fiber, without passing to a perfect closure.

Our approach starts with the two components of the differential of a rational function. Their zero divisors impose an incidence condition in the finite plane of order $q$. At the critical degree this condition forces a matching. One matched pair leads to a Hermitian curve. Several pairs give a subline and recover the morphism displayed above. The same finite plane also controls divisibility of vertical divisors, with an additional differential test in the characteristic.

A rational pencil is a nonconstant $f\in K(S)$ up to fractional linear transformation over $K$. We use the pole divisor $B$ of $f$ and put $\deg_H f=HB$. Equivalently this is the degree of the moving member after common curves have been removed. Base points are allowed. We call the pencil *mixed* if $f$ belongs to neither $K(A)$ nor $K(V)$. In this paper a rational point or line of a coordinate plane means one defined over $\mathbb{F}_q$. No such field of definition is assumed for $f$.

**Theorem 1.** Let $p\ge3$ be a prime power.

1. Below $2q-2$, the only pencils are ratios of two independent linear forms in one coordinate plane. Their degree is $q+p$ for a rational center and $q+p+1$ otherwise.

2. At degree $2q-2$ all pencils are mixed and $AB=VB=q-1$. Up to simultaneous coordinate changes

$$
A\mapsto M A,\qquad V\mapsto (M^{[p]})^{-\mathsf T}V,
                  \qquad M\in\operatorname{GL}_3(\mathbb{F}_q),
$$

there are exactly two pencils, represented by

$$
f_{\rm H}=\frac{\det(A,V,w_1)}{\det(A,V,w_2)}, \tag{1}
$$

$$
f_{\rm P}=\frac{A_1 V_1+A_2 V_2}{A_3V_3}. \tag{2}
$$

In (1), $u$ is any rational point of $u^{[p]}\cdot u=0$ and $w_1,w_2$ are a basis of $(u^{[p]})^\perp$. The moving member of (1) has square $(p-1)(p-2)$. The pencil (2) defines a morphism to $\mathbb{P}^1$.

The two types for $p\ge3$ are distinguished by how many lines in either rational fiber family have moving degree $p-1$. These numbers are $1$ and $p+1$. We recover the equations from this discrete information. The degree is always computed for $H$.

## 2. Divisor identities and the gap
For now take $p\ge3$. The two conormal directions are independent. Thus $S$ is smooth. Over a nonrational geometric parameter $a$ the point on the other plane is unique, since its two defining linear forms after taking a $p$th root are independent. Over a rational $a$ the support of the fiber is a line $D_a$. This proves integrality, as no surface component can project to a proper subset of the plane. Use $C_c$ for the lines of the other projection. These two families form the incidence plane of order $q$, with point indices $a$, line indices $c$, and

$$
a\sim c \quad\Longleftrightarrow\quad
                    a^{[p]}\cdot c=0.
$$

The intersections are transverse and the lines within each family are disjoint. Complete intersection and adjunction give

$$
A^2=V^2=p,\quad AV=q+1,\quad K_S=(p-2)H,\quad D_a^2=C_c^2=-p .
$$

Both projections are purely inseparable of degree $p$.

**Lemma 2.** For a rational $c$ and any divisor $L$ on $S$,

$$
A\sim pC_c+\sum_{a\sim c}D_a,\qquad
       \sum_a D_a\sim(q+1)A-pV, \tag{3}
$$

$$
pL\sim (AL)A-\sum_a(LD_a)D_a . \tag{4}
$$

The exchanged formulas hold as well.

*Proof.* The projection to the first plane factors through its blowup at all rational points. The ideal of $a$ pulls back to the ideal of $D_a$, since at every point of this line the projected tangent image is a line, given by $V^{[p]}\cdot dA=0$. This varying direction gives a bijective $p$-power map to the exceptional curve. The morphism to the blowup is therefore proper and quasi-finite, hence finite, and flat by smoothness. The pullback of each exceptional curve is the reduced line $D_a$. Pushing forward and pulling back a prime divisor multiplies it by $p$, as there is only one prime above the image. Intersection on the blowup now gives (4). Taking $L=C_c$ gives the first identity of (3). Taking $L=V$ gives the second.
 □

Represent $f=s/t$ by sections of $\mathcal{O}(B)$ with no common curve. Write

$$
d=AB,\qquad e=VB,\qquad m_a=BD_a,\qquad n_c=BC_c.
$$

They are nonnegative integers since a pencil without common curves has nef class. We refer to $m_a,n_c$ as the weights. For later use,

$$
d=p n_c+\sum_{a\sim c}m_a,\qquad
 e=p m_a+\sum_{c\sim a}n_c, \tag{5}
$$

$$
\sum_a m_a=(q+1)d-pe,\quad
 \sum_a m_a^2=d^2-pB^2. \tag{6}
$$

These follow by intersecting Lemma 2 with $B$.

Suppose $f$ is mixed, $HB\le2q-2$, and by symmetry $d\le e$. Thus $d\le q-1$. We justify nonvanishing of the derivative varying $V$ with $A$ fixed, including when $p$ is not prime.

Use an auxiliary plane with coordinates $U=(x:y:1)$ and the map

$$
U\longmapsto (U^{[p]},U\times U^{[q]})\in S .
$$

The map extends on the blowup of the rational points, as the local base equations are $x^q-x,y^q-y$ and their analogues in the other charts. Each exceptional curve maps isomorphically onto the corresponding $D_a$ by the cross product direction. The morphism is finite by the first coordinate and these exceptional maps, of degree $p$ by squaring the pullback of $A$. In particular the pullback of $f$ is a reduced plane quotient $g$ of degree $d$, with common plane multiplicities $m_a$ at the corresponding rational points. Indeed finite pullback preserves absence of common curves, and the strict transforms of general members have these intersections with the exceptional curves and degree $d$ by projection.

We first show $2d\ge q$. On a generic affine point put

$$
(x,y)\longmapsto(x,y)+T(x^q-x,y^q-y)
                                      \pmod {T^p}.
$$

This fixes the first coordinate of the map to $S$ and multiplies the cross product by $1-T$. Thus it fixes $g$ modulo $T^p$. If $2d<q$, differentiation gives

$$
(x^q-x)g_x+(y^q-y)g_y=0.
$$

After clearing denominators the two high exponent blocks and the low terms are disjoint, so both derivatives vanish. Thus $g$ is an $\ell$th power. Writing $g=g_1^\ell$, the difference of the two evaluations of $g_1$ has $\ell$th power zero modulo $T^p$, so is zero modulo $T^{p/\ell}$. The new degree is $d/\ell$. Iterating shows $g$ is a $p$th power, which means $f\in K(A)$ by dominance. This contradiction proves the bound.

The cotangent bundle splits by the two separate conormal equations. Its summands for variation of $V$ and of $A$ have classes $-2V+pA$ and $-2A+pV$. Project $s\,dt-t\,ds$ to the first. Its local expressions glue with twist $2B$. If it vanishes identically, the ordinary differential of $g$ is zero since the auxiliary map already kills the $A$ differential. Then $g$ is an $\ell$th power and every $m_a$ is divisible by $\ell$. By (6),

$$
d^2\ge\sum m_a^2\ge 2\sum m_a
                \ge 2\big((q+1+p)d-p(2q-2)\big).
$$

The right side minus $d^2$ is increasing for $q/2\le d\le q-1$ and is already positive at $q/2$, where it is $3q^2/4+q-3pq+4p$. This proves nonvanishing. Let $Z\sim2B-2V+pA$ be its zero divisor. Every $D_a$ with $m_a=0$ is contained in $Z$, since the restrictions of the two sections are constant in a common frame and the direction of differentiation is tangent to that line.

Suppose $d\le q-2$. For each $n_c>0$ the number of zero-weight neighbors is at least

$$
q+1-d+p n_c\ \ge\ 3+p n_c\ >\ p+2n_c=ZC_c .
$$

Thus all these $C_c$ must be components of $Z$. But $AZ=2d-q-2<q$. This contradicts (5)–(6), since $AZ\ge0$ gives $d>0$, each $n_c\le d/p$, and

$$
\#\{c:n_c>0\}\ \ge\ p((q+1)e-pd)/d
                                 \ \ge\ p(q+1-p)>q .
$$

It follows that a mixed pencil with $HB\le2q-2$ must have $d=e=q-1$. At equality the same argument in the other direction gives the second zero divisor $Z^*\sim2B-2A+pV$, containing each zero-weight $C_c$.

For $f\in K(A)$ use relatively prime plane forms of degree $r\ge1$. The only common curves upstairs are over rational base points, of common multiplicities $\mu_a$ equal to the lesser vanishing orders in the plane, by the varying tangent direction along $D_a$. Thus

$$
B\sim rA-\sum_a\mu_aD_a,\quad d=pr,\quad
        \sum\mu_a\le\sum\mu_a^2\le r^2
$$

by plane Bézout. If $HB\le2q-2$ then $r<2p$ and $HB\ge r(q+p+1-r)$. For $2\le r<2p$ this is at least $2(q+p-1)$, impossible. For $r=1$ the degree follows from the unique center. These calculations also hold for the other plane, proving the gap and the numerical equality assertion.

## 3. The exceptional incidences at equality
Assume henceforth that $d=e=q-1$. Then the weights are at most $p-1$. Their sums on the two sides both equal $M=(q+1-p)(q-1)$, and the sums of squares agree by (6).

Call a positive index exceptional if its curve occurs in either $Z$ or $Z^*$. Let $X,Y$ be the exceptional point and line indices. We will keep track of components of both divisors, since even a positive degree line can contain a base point of the pencil.

**Lemma 3.** The exceptional incidence graph is a matching of pairs of weight $p-1$. Every other weight is zero or one. The number $k$ of pairs is $1$ or $p+1$.

*Proof.* For a positive $n_c$ the number of zero neighbors is

$$
2+p n_c+\sum_{a\sim c,\ m_a>0}(m_a-1). \tag{7}
$$

If $n_c\ge2$ or some neighbor has weight at least two, this exceeds $ZC_c=p+2n_c$, so $C_c\subset Z$. The transpose holds for $D_a\subset Z^*$.

Every positive neighbor of an exceptional index is exceptional. To see this, take $c\in Y$ and $a\sim c$ with $m_a=1$. If $C_c\subset Z$, then the derivative section vanishes somewhere on $D_a$ and has degree zero there, so $D_a\subset Z$. If $C_c\subset Z^*$ instead, $D_a$ already meets at least $p+2$ zero-weight components in $Z^*$ by the transpose of (7). The additional component $C_c$ forces containment since $Z^*D_a=p+2$. This proves closure in both directions by symmetry.

We have $|X|,|Y|\le2q$. Indeed

$$
AZ=VZ^*=q-4,\qquad VZ=AZ^*=p^3+2q-p-2 .
$$

In the latter degrees the zero-weight lines already use at least $q^2+q+1-M=p^3+q-p+2$. More precisely, if $E_m=\sum_{m_a>0}(m_a-1)$, then

$$
|X|\le 2(q-4)-E_m \tag{8}
$$

and likewise for $Y$.

Write $h=\max(|X|,|Y|)$. For any $x$ members on the larger side, count their neighbors using uniqueness of joins and closure. We obtain

$$
x(q+1)-\binom{x}{2}\ \le\ p^3+q-p+2+\min\{(p-1)h,2(q-4)\}
                        \quad(0\le x\le h). \tag{9}
$$

Indeed the number of zero indices on the other side is the baseline $p^3+q-p+2$ plus the excess on that side. Adding the exceptional count costs at most the displayed minimum by (8). Taking $x=p+4$ if possible would violate the second bound by $(p^2-3p+8)/2$. Hence $h\le p+3$. For $p\ge5$, $x=h=p+3$ violates the first bound by $(p^2-5p+2)/2$. For $p=4$, $x=h=7$ would require a sum of at least $20$ among at most seven opposite exceptional weights, each at most three. At least six of these weights would have to be three. Their contribution $36$ alone exceeds the bound $(q-1)(p-2)=30$ for the sum of $w(w-1)$ on either side by (6). For $p=3$, $x=h=6$ forces equality in the second bound. No three of these six indices can have a common neighbor, so all exceptional indices opposite have graph degree at most two. Hence all those opposite weights are two, since weight one would require neighbor sum five. By parity the original six weights are also two, contrary to (8). We have $h\le p+2$.

Write $\delta_v=p-1-w_v$ for the deficit of an exceptional vertex of weight $w_v$. By closure and (5), its neighbors in the graph have total weight $p(\delta_v+1)-1$. Degree one thus forces an isolated pair of weight $p-1$. In any other component every vertex has degree at least $\delta_v+2$, by the same weight sum. Hence

$$
\sum_{u\sim v}\delta_u=(p-1)\deg v-p(\delta_v+1)+1\ge w_v ,
$$

where neighbors are now taken in the graph. Counting on the side of $v$ within distance two gives at least

$$
1+\sum_{u\sim v}(\deg u-1)\ge 1+w_v+\delta_v+2=p+2
$$

distinct vertices. Equality must hold throughout. Every pair on each side has its common neighbor in the component, and degrees are exactly $\delta_v+2\le p$.

If this configuration contains a quadrangle, take it as the standard frame. Closure under joins and intersections gives an affine grid $F\times F$, where $F$ is the set of finite coordinates on the first axis. Indeed projection parallel to the axes and transfer by the diagonal identify the two coordinate sets and give every pair. The slopes at infinity are $F$ together with the vertical direction by intersection at abscissa one. Projecting $(x,y)$ along the diagonal to the first axis gives $x-y\in F$, so $\ell$ divides $|F|$. The total $|F|^2+|F|+1$ cannot equal $p+2$ modulo $\ell$. Otherwise choose a triangle, possible by the degree bound. All remaining points are on its sides, and they must be on just one side. Extra points on two sides would form a quadrangle with the two nonshared vertices. The resulting line of size $p+1$ contradicts the degree bound. This proves the matching assertion.

Finally,

$$
pB^2=(p-1)(p-2)(p+1-k) \tag{10}
$$

by subtracting $M$ from the sum of squares. Thus $k\le p+1$. For odd $p$ we have $k\equiv1\bmod p$. For even $p\ge4$, adjunction makes $B^2$ even since $K_S=(p-2)H$. Now $(p-1)(p-2)$ is twice an odd integer, so $2p$ dividing the right side again forces $k\equiv1\bmod p$. This proves the lemma.
 □

We call the matched indices high. In particular no curve of weight one occurs in either derivative. Write

$$
Z_0=Z-\sum_{m_a=0}D_a .
$$

This effective divisor has $AZ_0=q-4$ and $VZ_0=q-4-(p-2)k$. These two degrees separate the two cases below.

## 4. One pair and a Hermitian curve
Suppose $k=1$, with high point $o$ and high line $l$. Put

$$
U=\{o\}\cup\{a:m_a=0,\ a\not\sim l\}.
$$

Of the $p^3+q$ zero points, $q$ lie on $l$, so $|U|=p^3+1$. The line $l$ meets $U$ only in $o$. A different line through $o$ has weight zero and has $p$ zero points, all off $l$. A line not through $o$ has $2+p n_c$ zero points of which one is on $l$. Thus $U$ is a unital, meaning each line meets it in $1$ or $p+1$ points. Counting through a point of $U$ gives exactly one tangent there. The set $U^*$ of tangents consists of $l$ and the zero lines not through $o$. Every external point lies on $p+1$ tangents by the same count.

### An effective multiple
Consider the class $R=H-B-D_o-C_l$. Direct intersection gives

$$
AR=VR=p+1,\quad RD_a=\mathbf{1}_U(a),\quad RC_c=\mathbf{1}_{U^*}(c). \tag{11}
$$

By (4) and (3),

$$
\sum_{m_a=0}D_a
   =\sum_{a\in U}D_a+\sum_{a\sim l}D_a-2D_o
       \sim(p+2)A-pR-pC_l-2D_o .
$$

It follows that $Z_0\sim(p-2)(R+C_l)$. Since $Z_0 C_l=-(p-1)(p-2)$, its multiplicity along $C_l$ is at least $p-2$. Therefore

$$
L=Z_0-(p-2)C_l\sim(p-2)R
$$

is effective.

No $C_c$ with $c\ne l$ occurs in $L$. Indeed every such index has a neighbor of weight one by (5), as at most a single weight $p-1$ contributes. The derivative defining $Z$ is nowhere zero on that neighbor by Lemma 3 and degree zero. No $D_a$ occurs in $L$ either, since every $a$ has a neighbor $c$ outside $U^*$ and there $LC_c=0$ with $C_c$ absent. Finally $LD_a=0$ on any point of $l$ other than $o$, excluding $C_l$ as well.

### The support is a smooth plane curve in both coordinates
Take an integral component $E$ of $L$. Its intersections with $D_a,C_c$ are supported on $U,U^*$ by (11). Write $d'=AE$, $e'=VE$. For $a\in U$ paired with its tangent $c$, set $m'=ED_a$, $n'=EC_c$. The incidence equations give

$$
d'=m'+p n',\qquad e'=p m'+n' .
$$

Thus $m'$ and $n'$ are each constant on these pairs. On a secant the first equation of (5) gives $d'=(p+1)m'$, so $m'=n'=r$ with $r>0$. Formula (4) gives $E^2=-(p-2)(p+1)r^2$. Two distinct components of this form would have negative intersection by the same formula. There is only one.

At least one of the two projections of the normalization of $E$ has nonzero differential, since their coordinates together generate its function field. If the differential of the $V$ projection is nonzero, $V\times dV$ gives the map $A^{[p]}$ after removing common zeros, by differentiating the incidence equation. Thus $pd'\le 2e'+2g-2$, with $g$ the geometric genus. The other case gives the same bound since $d'=e'=(p+1)r$. By adjunction,

$$
(p-2)(p+1)r\ \le\ 2g-2\ \le\ 2p_a(E)-2
                         =(p-2)(p+1)(2r-r^2).
$$

Consequently $r=1$ and $E$ is smooth. We have $pE\sim pR$ by (4). There is no $\ell$-torsion in $\operatorname{Pic}(S)$. Indeed, if $\operatorname{div}(g)=\ell D$, then $dg/g$ is regular in codimension one, hence regular on $S$. Both cotangent summands have negative intersection with one of the nef plane classes. Thus $dg/g=0$, so $g$ is an $\ell$th power and $D$ is principal. This proves $E\sim R$.

Both projections have degree one onto their images. Indeed they are generically injective, and their total degrees $p+1$ are prime to the characteristic. Both images are smooth since the genus already equals the arithmetic genus of a plane curve of degree $p+1$. To see that the embeddings agree up to projectivity, set $m=p+1$. A general line section in one embedding consists of $m$ distinct points and moves in dimension at least two. By Riemann–Roch it imposes at most $m-2$ conditions on canonical forms, given in the other plane by forms of degree $m-3$. If the $m$ points in that plane were not collinear, choose a noncollinear subset of $m-1$. It imposes independent conditions. For each target point take a line through two of the others avoiding it, then use $m-4$ lines to cover the rest avoiding the target. This contradiction proves collinearity. The two line bundles therefore agree, and both embeddings use the complete three-dimensional space of sections. Thus $V=M A$ on $E$ for an invertible matrix $M$.

### The resulting pencil
The two degree-$(p+1)$ equations $(A^{[p]})^{\mathsf T}MA$ and $A^{\mathsf T}M^{[p]}A^{[p]}$ of the first image are proportional. The monomials $A_i^p A_j$ are independent, so $M^{[p]}=\lambda M^{\mathsf T}$. Rescale over $K$ to obtain $\lambda=1$, which also gives $M^{[q]}=M$. Thus $M$ is Hermitian. Diagonalization and surjectivity of the norm reduce it to the identity by a rational simultaneous coordinate change. Now $E$ is the diagonal Hermitian curve, and $l$ is indexed by $o$ since it is the tangent there. Rational isotropic points are equivalent under unitary transformations by completion to hyperbolic pairs.

As $B\sim H-E-D_o-C_o$, the pencil embeds into the space of bilinear forms vanishing on these three curves. Indeed all sections of $H$ lift uniquely to bilinear forms, by the Koszul resolution of the complete intersection and the cohomology of plane line bundles. Vanishing on $E$ forces the diagonal quadratic to vanish identically. The forms are therefore alternating, of the form $\det(A,V,w)$. Vanishing on both remaining lines amounts to $w\in(o^{[p]})^\perp$, giving exactly (1).

Conversely take any rational isotropic point $u$ (existence follows from surjectivity of the norm). The three common curves just described remove $2(p+1)+2$ from the $H$-degree, leaving at most $2q-2$. To see that the pencil is mixed take a coordinate vector $a$ with $u^{[p]}\cdot a\ne0$. On $D_a$ the restrictions are independent linear forms, since $a$ is nonisotropic and the classes of $w_1,w_2$ modulo $a$ are independent. Thus the derivative varying $V$ is nonzero. Use $C_a$ for the other derivative. The mixed lower bound proves equality, so there are no additional common components. Formula (10), or direct intersection, gives square $(p-1)(p-2)$.

## 5. Several pairs and a subline
Suppose $k=p+1$. Now $B^2=0$ by (10). The pencil defines a morphism, since two members without common curves have positive local intersection at every common point.

### A line and a center
Here $VZ_0=p-2$. Every integral curve of $V$-degree less than $p$ is among the rational lines $D_a,C_c$. Indeed, on the normalization take a general point $x$ and local representatives at a variable point $y$. The section

$$
A(x)^{[p]}\cdot V(y)=(A(x)^{[p]}-A(y)^{[p]})\cdot V(y)
$$

vanishes to order at least $p$ at $x$, so it must vanish identically. If the $V$ image is nonconstant, it is a line and $A(x)^{[p]}$ gives its coefficients at every general $x$. Thus $A$ is constant. Any constant projection gives one of the stated lines.

All $p+1$ high $C_c$ occur in $Z_0$ by (7). Any additional $C_c$ has weight zero and cannot have a neighbor of weight one, since the defining derivative of $Z$ is nowhere zero on that neighbor. Hence its neighboring weights must sum to $q-1$ from the $p+1$ high points alone. It contains them all. There is at most one such extra line.

Let $u_c$ be the multiplicity of a $C_c$ in $Z_0$. For any such $c$ take a zero-weight neighbor $a$ incident with no other index of a $C$ component. There are at least $q-p$ zero neighbors, while at most $p+1$ are excluded by intersections with other lines. Since $Z_0D_a=p-2$ and the $D$ components contribute multiples of $p$, we have $u_c\equiv p-2\bmod p$. But

$$
\sum_c u_c=q-4=(p+2)(p-2).
$$

There are $p+1$ or $p+2$ terms, so reduction modulo $p$ forces the latter, each of multiplicity $p-2$. Thus the high points are collinear on the extra line $c_*$. At any zero-weight point the number of these lines through it is $1\bmod p/\gcd(2,p)$, again by intersecting with $D_a$ modulo $p$. Any two high lines meet in a zero-weight point off $c_*$, since they intersect $c_*$ in distinct high points and no other positive point lies on either. At least $1+p/\gcd(2,p)$ high lines pass through such a meeting. Three nonconcurrent high lines would therefore give at least $3p/\gcd(2,p)>p+1$ distinct lines by counting at the three corners. All high lines must pass through a common point $a_*$.

Take $c_*$ as the line at infinity and $a_*$ as origin. The $p+1$ high points at infinity give a set $I$ of directions. All affine points on the high lines have weight zero, as do the other $q-p$ points at infinity. These exhaust the $p^3+2q-2p$ zero points by (6). Every affine line parallel to a high line but different from it has weight zero since it meets the corresponding high point. The lines through the origin of the remaining directions and the line at infinity also have weight zero. They exhaust the same count.

### Determining the directions
On a zero-weight curve the morphism is constant. Fix distinct $i,l\in I$ and use vector representatives. Projection from the affine line in direction $i$ through the origin onto the corresponding line in direction $l$, by parallels of direction $j\in I\setminus\{i,l\}$, takes the point $x i$ to $x[i,j]l/[l,j]$, with $x\in\mathbb{F}_q^\times$ and brackets denoting determinants. The morphism values at the two point indices agree, since their two $D$ lines and the joining $C$ line have weight zero.

Returning by parallels of direction $h\in I\setminus\{i,l\}$ gives the multiplier

$$
\frac{[i,j][l,h]}{[l,j][i,h]} .
$$

The subgroup generated by these multipliers acts freely on the nonzero scalars $x$. Each orbit lies in a fiber of the morphism on the high $C$ line corresponding to direction $i$, where the flags for distinct $x$ are distinct. The order of the subgroup is therefore at most $p-1$. Fixing $h$ and varying $j$ gives $p-1$ distinct elements, including $1$. Thus the subgroup is $\mathbb{F}_p^\times$, and this projectivity sends $I$ onto $\mathbb{P}^1(\mathbb{F}_p)$. Normalize accordingly by a linear transformation of the affine coordinates.

### Existence and uniqueness
Write $b=(0:0:1)$ and let $J$ consist of the directions $(i_1:i_2:0)$ with $(i_1:i_2)\in\mathbb{P}^1(\mathbb{F}_p)$. The high indices on both sides are $J$, with the matching given by ordinary perpendicularity in the first two coordinates. For (2) the common divisor is exactly

$$
F=D_b+C_b+\sum_{i\in J}(D_i+C_i).
$$

Indeed by (3) the denominator has divisor

$$
p(C_b+D_b)+\sum_{a_3=0}D_a+\sum_{c_3=0}C_c .
$$

On a $D_a$ with $a_3=0$ the numerator vanishes identically precisely for $a\in J$, since $V$ varies in $(a^{[p]})^\perp$. The transpose gives the same criterion on $C_c$. At a general point of $D_b$ take $V=(v_1:v_2:0)$. The tangent variation $\delta A=(v_2^p,-v_1^p,0)$, $\delta V=0$ gives nonzero derivative of the numerator, and the same argument applies to $C_b$.

The moving class $B_0=H-F$ has $AB_0=VB_0=q-1$. Its intersections with the $D_a$ are

$$
1+p\mathbf{1}_{J\cup\{b\}}(a)-\#\{c\in J\cup\{b\}: a\sim c\}.
$$

These are precisely the normalized point weights, and dually the line weights agree. Hence $B_0^2=HB_0-FB_0=2(q-1)-2(p+1)(p-1)=0$, giving a morphism. For any pencil with the normalized weights, $BB_0=0$ by the same calculation. The product of the two morphisms to $\mathbb{P}^1\times\mathbb{P}^1$ therefore has one-dimensional image. On a line of weight one both restrictions are isomorphisms, so the image is exactly the graph of a projectivity. This proves uniqueness and completes Theorem 1.

## 6. The boundary case of order four
For $p=2$, $S$ is the K3 model described by Dolgachev and Kondō in §4.4 of [2]. Elkies and Schütt [3] classify elliptic and quasi-elliptic fibrations on this K3 surface by a lattice method. We restrict attention to degree at most six for $H$, classifying under the coordinate group of Theorem 1.

In this case $q=4$. The minimum is $6$. It is attained by the two coordinate families with rational centers and a single mixed type, represented by (2). To prove this, the divisor formulas of Lemma 2 still hold. The plane calculation with $r\le3$ gives the coordinate assertion. If a mixed pencil has $HB\le6$, take $d\le e$. Both derivative components are nonzero because each plane subfield has prime index two and is the kernel of the corresponding nonzero derivation. Since $AZ=2d-6\ge0$, we have $d=e=3$.

By (5) and (6), both sides have nine weights one, all the others zero, and $B^2=0$. The positive points form a set of nine meeting every line in one or three points. The weights on the other side are determined by this set. Any two pencils with these same weights coincide up to projectivity, since (4) gives intersection zero and the product argument of the preceding section applies.

For completeness, the nine-point set is projectively unique. Choose a trisecant as the line at infinity with directions horizontal, vertical and slope one. Each of these directions has three affine parallels with two points and one empty parallel. Translate so the empty horizontal and vertical lines are the axes. In the grid $(\mathbb{F}_4^\times)^2$ the six points now omit the graph of a permutation. A three-cycle is impossible since then the affine diagonal contains three points. A transposition, after simultaneous scaling to fix $1$, interchanges $\omega,\omega^2$ for a generator $\omega$ of $\mathbb{F}_4^\times$. Then the line of slope $\omega$ through the origin contains exactly two points, again impossible. Thus the permutation is the identity. The common divisor calculation for (2) works unchanged at $p=2$, furnishing the required mixed pencil (its $d=e=3$ rule out either coordinate subfield). The determinant example also works by the derivative test and coincides with this type up to equivalence.

## 7. Counting the mixed pencils
We count up to target reparametrization, keeping the coordinate planes fixed. For $p\ge3$ the two counts for (1) and (2), respectively, are

$$
p^3(p^6-1)(p^2+1),\qquad
                   (q^2+q+1)q^2\,p(p^2+1).
$$

In the first case the data are a nonsingular Hermitian form up to scalar and a rational isotropic point. Both are recovered from the weights. Indeed the point is the unique high point, and the unital determines the plane curve by Bézout since $p^3+1>(p+1)^2$. Its coefficients determine the projective Hermitian matrix.

For the count, a nonsingular Hermitian form in $i$ variables has
$u_i=p^{i-1}(p^i-(-1)^i)$ vectors of norm one. Diagonalize and count the last coordinate to get $u_1=p+1$ and $u_i=(p+1)p^{2i-2}-p u_{i-1}$. Thus the number of isotropic points in three variables is $(p^6-1-(p-1)u_3)/(p^2-1)=p^3+1$. Counting ordered orthonormal bases gives $u_3u_2u_1$ isometries. The number of forms up to scalar is $|\operatorname{GL}_3(\mathbb{F}_q)|/((p-1)u_3u_2u_1)$ by transitivity. This gives the first count.

In the second case we choose the line at infinity, an origin off it, and a subline over $\mathbb{F}_p$ on it. These are recovered from the high points and lines. Each subline is the image of $\mathbb{P}^1(\mathbb{F}_p)$ by a projectivity over $\mathbb{F}_q$. The stabilizer is $\operatorname{PGL}_2(\mathbb{F}_p)$ by determination on three points, so the number of sublines is
$q(q^2-1)/(p(p^2-1))=p(p^2+1)$. This gives the second count.

## 8. The least genus with smooth general fiber

We now pass from maps of given degree to fibrations on arbitrary smooth projective models of $S$. In the remaining sections $p\ge3$. All models, base curves and changes of coordinates are over $K$ unless another field is specified.

**Theorem 4.** For a fibration over a smooth projective curve with smooth connected general fiber, the least possible genus on any smooth projective model of $S$ is

$$
g=1+(p-2)(q-1).
$$

The base is rational. Under the equivalences of Theorem 1, the only minimizing rational map on $S$ is (2). On $S$ itself this map is a morphism, with exactly $p+3$ singular fibers.

The base is dominated by a rational plane by the parametrization of Section 2. Restrict to a line on which the map is nonconstant and apply Lüroth's theorem. Resolving the pencil on $S$ by point blowups of multiplicities $r_i>0$, including infinitely near base points, gives for the genus $g'$ of the general fiber

$$
2g'-2=(p-2)HB+\sum_i r_i .
$$

Indeed the final fiber has square zero, and at each blowup the intersection with the canonical divisor increases by the multiplicity. This calculation is unchanged by the choice of smooth model. The generic fiber on a smooth resolution is a regular proper curve over the base function field, hence unique in its birational class. It is thus smooth when the fibration on the given model has smooth general fiber.

A pencil of degree below $2q-2$ cannot occur here. For a general member of a linear projection pencil the induced map to the corresponding plane line is purely inseparable, by the plane projection off its exceptional lines. Its normalization is rational, since a finite purely inseparable extension of $K(x)$ lies inside $K(x^{1/\ell^a})$ for some $a$. This contradicts the positive genus required by the displayed formula. Thus $g'\ge g$, and equality requires a morphism on $S$ with $HB=2q-2$. By Theorem 1 only (2) is possible. It remains to prove smoothness of the general fiber.

### The singular fibers
Use $b,J,F$ of Section 5 and write $Y_t$ for the fiber of $f_{\rm P}$ at $t$. A weight-one line gives a section, so in Stein factorization the finite map to $\mathbb{P}^1$ has degree one and all fibers are connected. Here is the full list of singular fibers.

At infinity, subtracting $F$ from the denominator divisor gives

$$
Y_\infty=(p-1)(D_b+C_b)+
        \sum_{i\in\mathbb{P}^1(\mathbb{F}_q)\setminus J}(D_i+C_i),
$$

where the directions are at infinity in the two planes. The reduced dual graph consists of $q-p$ paths of length three between the two multiple components, by perpendicularity after conjugation.

At each $t^{p+1}=1$, choose $x\in\mathbb{F}_q^\times$ with $-x^{1-p}=t$. Then

$$
Y_t=\sum_{i\in\mathbb{F}_p^2\setminus\{0\}}
                      (D_{(xi:1)}+C_{(xi:1)}).
$$

Indeed the incidence equations on these lines give this value and the $H$-degrees exhaust $2(q-1)$. The opposite vertices $i,j$ are joined when $i\cdot j=-x^{-p-1}$. There are $p(q-1)$ ordinary nodes.

At zero the fiber is the reduced sum of $p-1$ curves $E_\theta$ given by

$$
A=(x:y:z),\quad V=(-y:x:\theta z),\qquad
        x^p y-xy^p=\theta z^{p+1},\qquad \theta^{p-1}=-1.
$$

The equations give both incidences. Each plane curve is smooth by its gradient and the sum again exhausts the degree. They meet exactly at the $p+1$ matched high flags. In coordinates $A=(1:s:z)$, $V=(r:1:w)$ the incidence equations have invertible Jacobian in $r,s$, so $z,w$ are local parameters. The branches $w=\theta z$ have distinct tangent lines. The same computation interchanging the first two coordinates covers the last flag. Thus the singularities are ordinary $(p-1)$-fold points.

There are no other singular values. For the unreduced numerator $N$ and denominator $D$ of (2), take the tangent direction varying $V$. In local frames $V\times\delta V$ is a unit times $A^{[p]}$. Thus $N\delta D-D\delta N$ is a unit times $A_3(A_2 A_1^p-A_1 A_2^p)$. Its divisor equals $Z+2F$ by the product rule. Factoring the plane equation into the line at infinity and the $p+1$ high lines and using (3) gives

$$
Z=\sum_{m_a=0}D_a+(p-2)\left(D_b+C_b+\sum_{i\in J}C_i\right).
$$

The other derivative interchanges the two families. Away from infinity and the split fibers, a common zero must be a matched high flag, hence lies over zero. This proves Theorem 4.

### Symmetries
For clarity, the full group of birational selfmaps of $S$ is

$$
\operatorname{PGL}_3(\mathbb{F}_q)\rtimes\langle\tau\rangle,\qquad
       \tau(A,V)=(V,A),\qquad \tau M\tau=(M^{[p]})^{-\mathsf T}.
$$

Indeed the canonical bundle is very ample and birational selfmaps act on canonical sections by pullback, so are regular by the canonical embedding. They preserve $H$-degrees. The curves of degree one are precisely the two line families since one projection must be constant. The connected bipartite incidence graph recovers the families up to exchange. After a possible swap the class $A$ is preserved by (3). Its complete system is the plane projection by the Koszul resolution. The induced projectivity permutes the rational points, hence is rational by considering a projective frame. Removing its simultaneous lift leaves the identity by pure inseparability over $K(A)$.

Consequently the generic fiber of (2) over $K(t)$ has automorphism group $\operatorname{GL}_2(\mathbb{F}_p)\rtimes\langle\tau\rangle$, with inverse-transpose action. Indeed these automorphisms correspond to birational selfmaps fixing the function. A family-preserving pencil stabilizer fixes $b$ and the subline $J$ by the high weights, hence has the form $\operatorname{diag}(\lambda N,1)$ with $\lambda\in\mathbb{F}_q^\times$ and $N\in\operatorname{GL}_2(\mathbb{F}_p)$. This scales $f_{\rm P}$ by $\lambda^{1-p}$, and the swap fixes it. We make no assertion about the full geometric automorphism group after extending the base function field.

## 9. Frobenius ranks for every smooth fiber
Consider $t\in K^\times$ with $t^{p+1}\ne1$. Write $p=\ell^h$, $n=p-1$, $\lambda=t^{-p-1}$. Let $N_\ell(\lambda)$ count nonzero coefficients in the $\ell$ by $\ell$ array of

$$
(1+U+V+\lambda UV)^{\ell-1}.
$$

**Theorem 5.** The stable rank of Frobenius on $H^1(Y_t,\mathcal{O}_{Y_t})$ is

$$
g-p\big(p^2-N_\ell(\lambda)^h\big).
$$

The geometric general fiber is ordinary. In characteristic two all smooth fibers are ordinary. For $p$ an odd prime, every smooth fiber with $t\in\mathbb{F}_q$ is nonordinary.

By stable rank we mean the dimension of the eventual image of the iterates of Frobenius. For a smooth curve ordinarity means that this equals the genus.

### An additive covering
On a dense open set write $A=(ux:x:1)$, $V=(y:-v y:1)$. The omitted coordinate divisors are unions of rational lines, so cannot contain this smooth connected fiber of positive genus. The equations give

$$
u-v=\frac{t}{xy},\qquad
 u^p-u=-\frac{1+t x^n}{x^p y},\qquad
 v^p-v=\frac{1+t y^n}{x y^p}.
$$

Subtracting gives $x^n+y^n+t x^ny^n+t^p=0$. Take $\alpha^n=t$ and put $X=\alpha x$, $Y=\alpha t/y$. This gives a curve $C$ in the product of two projective lines,

$$
F=1+X^n+Y^n+\lambda X^nY^n=0.
$$

The zeros and poles of $-(1+X^n)/(1+\lambda X^n)$ are simple and disjoint. The equation for $Y^n$ is irreducible by Eisenstein at a zero. There are no vertical components. The curve is smooth by the same simplicity and the $Y$ derivative elsewhere, in local charts including infinity.

The functions $x,y$ cannot both be constant by the equations for $u,v$. They give a map $\pi:Y_t\to C$ of degree at most $p$ since adjoining $u$ suffices. Let $D$ be the reduced divisor of the points with $x=0$ or $y=0$, in total $2n$ points. At $y=0$, the function $y$ is a uniformizer and $x^n=-t^p$, giving a simple pole in the equation for $u$. At $x=0$ use $v$ instead. Away from $D$ the right sides are regular, including at infinity. At any place over a simple pole, with the chosen generator $a=u$ or $v$ and ramification index $e$, we have $p\operatorname{ord}(a)=-e$. Thus the cover has degree $p$ and is totally ramified there, with $\operatorname{ord}(a)=-1$. Away from $D$ the monic equation has unit derivative, giving the finite étale normalization.

### A filtration
Filter $\pi_*\mathcal{O}_{Y_t}$ by generic polynomial degree $i$ in $u$ from $0$ to $p-1$. Translation to $v$ preserves the degree and leading coefficient. The first term is $\mathcal{O}_C$ and every successive quotient is $\mathcal{O}_C(-D)$ via the leading coefficient. Indeed away from $D$ powers of $u$ form an integral basis. Above a pole the terms $b_j a^j$ have orders $p\operatorname{ord}_C(b_j)-j$ distinct modulo $p$. So $b_0$ must be regular and the other coefficients must vanish at the point, and these conditions suffice.

Taking $p$th powers preserves the filtration by $a^p=a+R$ with $R\in K(C)$ and induces $p$th powers on coefficients in each quotient. Since $H^0(\mathcal{O}_C(-D))=0$, we have short exact sequences on $H^1$. Further,

$$
0\longrightarrow K^{2n}/K\longrightarrow H^1(C,\mathcal{O}_C(-D))
          \longrightarrow H^1(C,\mathcal{O}_C)\longrightarrow0
$$

is compatible with Frobenius, which is bijective on the first term. Stable rank is additive in such sequences. Indeed the stable image maps onto the stable image in the quotient, and its intersection with the subspace has injective, hence bijective, semilinear operator over the perfect field. This intersection is therefore exactly the stable image in the subspace. By finiteness of $\pi$, the dimension minus stable rank for $Y_t$ is $p$ times that for $C$.

### Computing the rank
On $P=\mathbb{P}^1\times\mathbb{P}^1$, the restriction sequence identifies $H^1(C,\mathcal{O}_C)$ with $H^2(P,\mathcal{O}_P(-n,-n))$. The $p$th power operation lifts to $s\mapsto F^{p-1}s^p$ in the latter group by commutation with multiplication by $F$. In the two-chart cover in each variable use the basis $X^{-i}Y^{-j}$ for $1\le i,j\le n-1$. Only exponents in $[-n+1,-1]$ in both variables survive. Since $-pi+na=-i+n(a-i)$, only $a=i$ survives, and similarly for $j$. Thus the operation is diagonal semilinear with entries

$$
c_{ij}=[U^iV^j](1+U+V+\lambda UV)^{p-1}.
$$

Its stable rank counts the nonzero entries. Extending to indices from zero to $p-1$ adds no zero entries, since the boundary coefficients are nonzero binomial coefficients times powers of $\lambda$. Factoring the power into $h$ factors with exponents $(\ell-1)\ell^r$, each pair of indices selects its unique base-$\ell$ digits. Thus there are $N_\ell(\lambda)^h$ nonzero entries in the extended array. This proves the formula.

At $\lambda=1$ the coefficient polynomials specialize to $(-1)^{i+j}$, so none vanish identically, proving generic ordinarity. In characteristic two the digit array consists of $1,1,1,\lambda$. In odd characteristic for $1\le j\le\ell-2$,

$$
c_{1j}=(-1)^j(j\lambda-j-1).
$$

The roots exhaust $\mathbb{F}_\ell\setminus\{0,1\}$. If $p=\ell$ and $t\in\mathbb{F}_q^\times$ is smooth then $\lambda$ lies in this set by the norm formula, finishing the proof.

## 10. Rational points on the generic Jacobian
Let $\mathcal J$ be the Jacobian of the generic fiber of (2) over $K(t)$. Recall that $p$ denotes a prime power, including in the following statement.

**Theorem 6.** The group $\mathcal J(K(t))$ is finitely generated of rank

$$
(p-2)^2(p+1)^2 .
$$

Differences of weight-one lines generate a subgroup containing $p\mathcal J(K(t))$. There is an element of order $p$.

*Proof.* The Picard group of $S$ is free of rank $q^2+q+2$. Indeed $A$ and all $D_a$ are independent by their diagonal intersections, and (4) shows that multiplication by $p$ lands in their span and is injective by Section 4.

Restriction to the generic fiber is surjective on divisor classes by taking closures on the smooth surface. Its kernel consists of the vertical classes, by subtracting divisors of rational functions. The only relations among fiber components are differences of whole fibers. Indeed a function with vertical divisor restricts to a function without poles or zeros on the proper integral generic fiber and hence belongs to $K(t)^\times$, using the section. The same section identifies the degree-zero classes with $\mathcal J(K(t))$ by rigidification at a rational point, and splits off a copy of $\mathbb Z$ by degree.

Thus we subtract two from the Picard rank and then the component counts minus one for each reducible fiber. This gives

$$
q^2+q-\big(2(q-p+1)-1\big)-(p-2)-(p+1)\big(2(q-1)-1\big)
                     =(p-2)^2(p+1)^2 .
$$

The class $A$ restricts to a combination of sections by (3) at a weight-one line, since its neighbors have weights zero or one. A zero line parallel to a given high line but different from it contains the corresponding high point and no other high point. Thus the same identity expresses each high $D$ on the generic fiber by sections as well. Now apply (4) to a lift of a degree-zero class. A degree-zero combination of sections is a sum of differences.

Finally set $T=A-\sum_{i\in J}C_i+C_b$. This has fiber degree zero, and

$$
pT\sim\sum_{i\in J}\sum_{a\sim i}D_a-\sum_{a\sim b}D_a
$$

by (3). The high points cancel and this is vertical. In any split fiber the displayed representative has coefficient one on the $D$ components and zero on the $C$ components. If $mT$ is vertical up to linear equivalence, compare $m$ times this representative with $p$ times a vertical representative of $mT$. The coefficient difference within that reduced fiber is unchanged by whole-fiber relations. It follows that $p\mid m$.
 □

## 11. Torsion away from the characteristic
We give a direct computation using incidence on a two-dimensional vector space. In this section let

$$
n=p-1,\quad d=p+1,\quad L=nd=q-1,\quad
   \mathcal T=(\mathbb Q/\mathbb Z)_{\ell'},\quad
   B_r=\binom r2,\quad T_r=\binom r3 .
$$

Here the subscript means elements of order prime to the characteristic $\ell$.

**Theorem 7.** For $p\ge3$, the prime-to-$\ell$ torsion of the generic Jacobian over $K(t)$ has order

$$
\frac{n^4 L^{2p-2}}{\gcd(3,n)\,\epsilon},
       \qquad \epsilon=\begin{cases}2&4\mid n,\\1&4\nmid n.\end{cases}
$$

Its group structure is given by the system (15) below.

### The incidence presentation
Let $\mathcal V$ be the group of vertical classes in $\operatorname{Pic}(S)$. Both groups are free of finite rank. By diagonalizing the inclusion over the integers, the torsion in question is isomorphic to the kernel after tensoring this inclusion with $\mathcal T$. We can test zero in the ambient group using just $A$-degree and intersections with the $D_a$, by (4) and invertibility of $p$ on $\mathcal T$.

Use coefficients in $\mathcal T$ on all components of the reducible fibers, modulo differences of whole fibers. The coefficients on vertical $D_a$ are uniquely eliminated by intersection with those $D_a$, whose self-intersection is $-p$. We are left with the $A$-degree equation and the equations at all positive point indices. The remaining variables are coefficients on vertical $C_c$ and on the curves $E_\theta$ over zero.

Identify $\mathbb{F}_p^2$ with $\mathbb{F}_q$ by a fixed basis and choose a generator $\zeta$ of $\mathbb{F}_q^\times$. Use representatives $e_j=\zeta^j$, $0\le j<d$, for the directions of $\mathbb{F}_p^2$. Write $\log$ for exponents to base $\zeta$ in $\mathbb{F}_q^\times$, and $\log_p$ for exponents to base $\zeta^d$ in $\mathbb{F}_p^\times$. These are just labels on finite cyclic groups.

An affine point $a=(x:y:1)$ of weight one gives a linear isomorphism

$$
M:\mathbb{F}_p^2\longrightarrow\mathbb{F}_q,\qquad (u,v)\longmapsto xu+yv .
$$

Conversely all such isomorphisms occur. The following lists all the contributions to the equation at this point.

1. The parallel lines of rational equation $e_j\cdot(x,y)=w$ with $w\in\mathbb{F}_q^\times$ correspond to vertical $C$ lines. Denote their coefficients by $g_j(w)$. In fact the line index is $(-w^{-p}e_j:1)$. For fixed multiplicative coset $w\mathbb{F}_p^\times$, all $j$ and all $w$ in the coset give exactly the $C$ components of one split fiber.

2. The unique line from the origin to the point gives a vertical $C$ line of coefficient $h([M])$, with $[M]$ the orbit under scaling the output by $\mathbb{F}_q^\times$. These are the $q-p$ non-subline directions.

3. Exactly one $E_\theta$ meets $D_a$, with multiplicity one. Indeed the point projection embeds the curve, and $\theta=x^p y-xy^p$ is a fixed nonzero multiple of $\det M$, by alternation over $\mathbb{F}_p$. Write its coefficient as $k(\log_p\det M)$.

Each $E_\theta$ also meets each high $D$ once. Write $u$ for the coefficient of $C_b$ at infinity. The equations for affine points of weight one, high points, and $A$-degree respectively are

$$
\sum_j g_j(M e_j)+h([M])+k(\log_p\det M)=0, \tag{12}
$$

$$
u+\sum_w g_j(w)+\sum_z k(z)=0\qquad(0\le j<d), \tag{13}
$$

$$
u+\sum_{[M]}h([M])+\sum_{j,w}g_j(w)+d\sum_z k(z)=0. \tag{14}
$$

In the second row we index each high point by the parallel class through it. In the last row $AE_\theta=d$. The variable $z$ runs modulo $n$. Adding differences with the fiber at infinity gives a unique normalization

$$
k(0)=0,\qquad g_0(\zeta^r)=0\quad(0\le r<d).
$$

Indeed these are one coefficient from each of the other reducible fibers, each of multiplicity one.

### A finite averaging argument
We need an elementary observation. Suppose functions $b_j$ on $\mathbb{F}_q^\times$ satisfy

$$
\sum_j b_j(M e_j)=R(\log_p\det M)
$$

for all isomorphisms $M$, with values in $\mathcal T$. For any fixed $j$, fix $M e_j=v$ and the determinant. Average over the $p$ choices of $M$. For $i\ne j$ the images $M e_i$ run through the solutions $w$ of
$\det(v,w)=(\det M)\det(e_j,e_i)$, once each. Scaling $v$ and the determinant by the same $a\in\mathbb{F}_p^\times$ leaves those averages unchanged. Consequently

$$
b_j(av)-b_j(v)=R(z+\log_p a)-R(z).
$$

The right side is independent of $z$, so $R(z)=R(0)+\lambda z$ with $n\lambda=0$.

Write $v=e_r(\zeta^d)^s$, $0\le r<d$. Subtract $\lambda s$ from every $b_j(v)$. The resulting functions depend only on the direction and their sum is constant. Indeed if $M e_j=e_{r_j}(\zeta^d)^{s_j}$ then
$\sum s_j=\log_p\det M\bmod n$. The product of the scale factors is a character, independent of changing the representatives since the directions are permuted. On a diagonal matrix with entries $a,1$ it equals $a$ by using representatives $(x,1)$ and $(1,0)$. Transvections have trivial image by their order, proving the identity by elimination.

For a matrix of direction values with constant sum along all projectivities, any two rows differ by a constant. Choose a third source direction as infinity and any target infinity, and take affine coordinates. Sum over the $p-1$ affine bijections sending a fixed finite source $i$ to a fixed finite target $r$. For each other finite source all targets except $r$ occur once. Thus $p$ times the entry $(i,r)$ minus the sum over finite rows of column $r$ is independent of $r$. Subtract the formula for another source and use invertibility of $p$. The target infinity can be chosen to miss any two targets. In particular $b_j-b_0$ is constant.

### Solving the system
In (12) replace $M$ by $\zeta M$ and subtract. The observation applies to $b_j(v)=g_j(\zeta v)-g_j(v)$ with $R(z)=k(z)-k(z+1)$, since scaling by $\zeta$ has determinant $\zeta^d$. Hence, writing $G(r)=g_0(\zeta^r)$,

$$
k(z)=\beta z+c B_z,\qquad
 g_j(\zeta^r)=G(r)+\lambda_j r+\gamma_j,\qquad
 G(r+d)-G(r)=a-cr .
$$

Here $\lambda_0=\gamma_0=0$. The last identity follows since the difference of its left side at consecutive $r$ is $-c$, by the scaling formula for $b_0$. We have $G(0)=\cdots=G(d-1)=0$. The necessary and sufficient periodicity conditions are $nc=n\beta+B_n c=na=L\lambda_j=0$, using $n\mid d B_n$.

For (12) to determine $h$, the sum of its other terms must be invariant under $\zeta$. Write $\log(M e_j)=r_j+d s_j$ as above. The sum of increments of $G$ equals

$$
\sum_{r=0}^{d-1}(G(r+1)-G(r))-c\sum_j s_j=a-c\log_p\det M.
$$

Thus the condition is $a+\beta+\sum_j\lambda_j=0$. Equation (13) determines $u$ from $j=0$ and requires $L\gamma_j+B_L\lambda_j=0$ for the other rows.

Finally (14) reduces by (13) to $\sum h=p u$. Take all representatives in (12) with $M e_0=1$. Each determinant occurs $p$ times, and for each $j\ne0$ the value of $M e_j$ runs once through $\mathbb{F}_q\setminus\mathbb{F}_p$. Using (13) again and $g_0(1)=0$, we find that the remaining condition is
$\sum_{j\ne0}\sum_{w\in\mathbb{F}_p^\times}g_j(w)=0$.
Since $G(di)=ia-dc B_i$, the complete answer is the following subgroup of $\mathcal T^{2p+3}$, with sums over $1\le j\le p$.

$$
\begin{aligned}
 &na=nc=n\beta+B_n c=0,\qquad a+\beta+\sum_j\lambda_j=0,\\
 &L\lambda_j=L\gamma_j+B_L\lambda_j=0,\\
 &p(B_n a-d T_n c)+d B_n\sum_j\lambda_j+n\sum_j\gamma_j=0 .
\end{aligned} \tag{15}
$$

Every step was reversible. In particular the row constants $\gamma_j$ are retained.

### Order
The first $p-1$ pairs $(\lambda_j,\gamma_j)$ contribute $L^{2p-2}$ choices independently. For the aggregate pair $(\lambda,\gamma)$ of their sums over all $p$ indices we have

$$
\lambda=-a-\beta,\qquad
 n\gamma=B_n a+d B_n\beta+p d T_n c,\qquad
 L\gamma=B_L(a+\beta).
$$

We have $L\beta=0$ since $n\mid dB_n$. The last two equations are compatible if and only if

$$
-(Lp/2)\beta+p d^2 T_n c=0.
$$

Indeed $dB_n-B_L=-Lnp/2$ kills $a$, and $d^2 B_n-B_L=-Lp/2$. For odd $n$ the first term vanishes. For even $n$ it equals $p(d/2)B_n c$, which vanishes unless $4\mid n$, when it requires the $2$-part of $c$ to have order dividing $n/2$. The other term only tests the $3$-part, since $T_n=n(n-1)(n-2)/6$. It imposes one factor of three precisely when $3\mid n$, since then $3\nmid pd$. There are therefore $n/(\gcd(3,n)\epsilon)$ choices of $c$, and $n$ choices each of $a,\beta,\gamma$. This proves the order formula.

For an explicit decomposition, write $Z_s=\mathbb Z/s\mathbb Z$, $\delta_s=\gcd(2,s)$ and $H_s=Z_{s/\delta_s}\oplus Z_{s\delta_s}$. Put $m=n/(\gcd(3,n)\epsilon)$ and $\rho=\delta_n/\epsilon$. Then the prime-to-$\ell$ torsion is

$$
H_L^{\,p-1}\oplus H_n\oplus Z_{m/\rho}\oplus Z_{\rho n}.
$$

Indeed each free choice of a pair contributes $H_L$ by the Smith form of the matrix with rows $(L,0)$ and $(B_L,L)$. Compatibility for the aggregate is $mc=0$, which gives $T_n c=0$ and $d B_n\beta=0$. For the latter, if $n$ is odd then $n\beta=0$, and otherwise use $d B_n\beta=-(d/2)(n-1)B_n c$ and the $2$-part condition above. The remaining relations separate into

$$
na=0,\quad n\gamma=B_n a,\qquad mc=0,\quad n\beta=-B_n c .
$$

The first pair gives $H_n$ and the second has first Smith factor $\gcd(m,B_n)=m/\rho$ and product $mn$, proving the decomposition.

## 12. Torsion in the characteristic
**Theorem 8.** The $\ell$-primary part of $\mathcal J(K(t))$ is cyclic of order $p$, generated by the restriction of $T$ of Theorem 6.

The proof uses an obstruction to divisibility in the Picard group. Intersections alone will be supplemented by closedness of a logarithmic differential.

### Reducing to the split fibers
Since $\operatorname{Pic}(S)$ has no torsion, the $\ell$-torsion we seek identifies with

$$
\ker\big(\mathcal V/\ell\mathcal V\longrightarrow
                    \operatorname{Pic}(S)/\ell\operatorname{Pic}(S)\big).
$$

Compute with coefficients in $\mathbb{F}_\ell$ on the reducible fibers, modulo whole-fiber differences. Intersect a representative in this kernel with $E_\theta$. The intersections with the other components at zero are $p+1$, and its square is $-(p-2)(p+1)$ since the total fiber has intersection zero. Thus the coefficients at zero all agree, and we may move their common multiple of the fiber to a split fiber.

At infinity intersect with each noncentral line. Its own square vanishes modulo $\ell$, and it meets the opposite center and exactly one opposite noncentral line. Thus on either side all noncentral coefficients are the negative of that center's coefficient. The two parameters are spanned by the whole fiber and the infinity part of the representative of $pT$ from Theorem 6. Indeed the latter has central coefficients $p+1,0$ and the former $p-1,p-1$. Subtracting a whole-fiber difference and a multiple of the representative of $pT$ leaves just the split fibers.

Let $W$ be the space of arrays $u(a),w(c)$ on these affine $D,C$ components whose class is divisible by $\ell$, and let $R$ be the space of split fiber differences. Both index sets consist of the vectors $\lambda i$ with $i\in\mathbb{F}_p^2\setminus\{0\}$ and $\lambda\in\mathbb{F}_q^\times$, using last coordinate one. We prove $W=R$.

### Extracting a one-sided relation
Extend scalars to $K$. The transformations

$$
a\mapsto\alpha M a,\qquad
      c\mapsto\alpha^{-p}M^{-\mathsf T}c,
      \qquad \alpha\in\mathbb{F}_q^\times,\quad M\in\operatorname{GL}_2(\mathbb{F}_p)
$$

preserve both spaces by substitution on coefficients. Split into scalar characters since $\ell\nmid q-1$. In character $0\le r<q-1$ the coefficients satisfy

$$
u(\lambda i)=\lambda^r u_i,\qquad
            w(\lambda i)=\lambda^{-pr}w_i .
$$

Use fixed representatives for the directions. For $r=0$ intersect with the high lines. Each meets all the affine zero lines of the other family on just one direction, giving $(q-1)u_i=(q-1)w_i=0$ for every $i$.

For $r\ne0$ the space $R$ contributes nothing unless $p-1\mid r$, when it contributes exactly the line $u_i=w_i=1$ with the displayed scalar factors. Indeed the split fibers are indexed by $\lambda$ modulo $\mathbb{F}_p^\times$, and the nontrivial character on this quotient sums to zero, with $-pr\equiv r\bmod(q-1)$. This line splits off equivariantly for the matrix group by imposing $\sum_i w_i=0$ in the complement, as $p+1$ is a unit and here the directions are simply permuted.

If $W/R$ is nonzero, take a nonzero character piece in this complement or in $W$ when no complement is needed. The lower unitriangular subgroup has a nonzero fixed vector there because its generators are commuting unipotent operators. Thus $u_i=u$ on representatives $(1,i)$ and $w_i=w$ on representatives $(i,1)$ for $i\in\mathbb{F}_p$, leaving one exceptional value on either side. Intersecting with $C_{(0:1:1)}$ gives

$$
(-1)^r u_\infty+\sum_{i\in\mathbb{F}_p^\times}(-1/i)^r u=0
$$

where $u_\infty$ is at $(0,1)$. Consequently $u_\infty=u$ if $p-1\mid r$ and $u_\infty=0$ otherwise. The transpose using $D_{(1:0:1)}$ gives the same conclusion for $w$.

In the divisible case the complement condition now forces $w=0$. Otherwise the diagonal matrices with entries $s,t$ act on the two parts by distinct characters $s^r$ and $t^r$, so the parts separately belong to $W$. Swapping the planes and also the first two coordinates if necessary, and rescaling, we obtain a pure array with

$$
u(\lambda,\lambda i)=\lambda^r \quad(i\in\mathbb{F}_p),\qquad
      w=0,\qquad 1\le r\le q-2. \tag{16}
$$

Its remaining direction will not enter the calculation. All coefficientwise $\ell$-power conjugates also belong to the extended space since $W$ is defined over $\mathbb{F}_\ell$.

### A local test for divisibility
For an array over $\mathbb{F}_\ell$ in $W$, lift its coefficients to integers and write the resulting divisor as $\operatorname{div}(g)+\ell D$. Then $\omega=dg/g$ is closed, has the array as residues and is regular elsewhere. This follows by writing $g$ as a unit times a power of a parameter at each prime divisor. The form is unambiguous since the difference of any choices is regular on the smooth surface and $H^0(S,\Omega^1_S)=0$ by Section 4. Extend the construction $K$-linearly. The forms are still closed and vanishing of a residue removes the corresponding pole.

For (16), pull back along the auxiliary map $U\mapsto(U^{[p]},U\times U^{[q]})$ of Section 2 on the blown-up plane. The inverse divisor of each $D_a$ is $p$ times the corresponding exceptional curve by the first coordinate. Thus every residue vanishes and the pullback is regular. It is zero, since a form on the plane off finitely many points extends to the plane. The pullback kills the $A$ differential and is nonzero generically on the $V$ summand by differentiating the cross product. Hence $\omega$ has only an $A$ component.

Now use the exchanged map $W'\mapsto(W'\times W'^{[q]},W'^{[p]})$. Each $D_a$ pulls back to the strict transform of $a\cdot W'=0$ with multiplicity one. Indeed the restriction to this line already has degree $p$ by the second coordinate. On $W'_2=1$ the pullback therefore equals

$$
\sum_{a=(a_1:a_2:1)}u(a_1,a_2)
                           \,d\log(a_1 W'_1+a_2+W'_3).
$$

This follows by factoring the rational functions on the affine plane before extending scalars. Factors with exponent divisible by $\ell$ give zero.

Put $W'=(\xi\eta,1,1+\eta)$. Near the generic point of $C_{(0:1:1)}$ take coordinates $x=A_2/A_1$ and $y=V_3/V_2-1$. Indeed for $A=(1,x,z)$ and $V=(v,1,1+y)$ the Jacobian in $v,z$ is invertible there. The substitution gives

$$
x=\xi+O(\eta^{q-1}),\qquad y=\eta^p.
$$

The form is regular there and equals $G\,dx$ with $\partial_yG=0$ by closedness. Hence the coefficient of $\eta^p\,d\xi$ is zero. In the expansion over $K(x)$ along $y=0$, only the linear term in $y$ could contribute, since $q-1>p$.

In the plane expression the remaining direction $a_1=0$ gives no $d\xi$. A term with $1+\lambda i=0$ gives a $d\xi$ coefficient independent of $\eta$. For the other terms the coefficient of $\eta^p\,d\xi$ is, up to common sign,
$\lambda^{r+1}(1+\lambda\xi)^{p-1}(1+\lambda i)^{-p}$.
Comparing powers of $\xi$, since all $\binom{p-1}{j-1}$ are units, gives

$$
\sum_{\lambda\in\mathbb{F}_q^\times,\ i\in\mathbb{F}_p}
             \lambda^{r+j}(1+\lambda i)^{q-1-p}=0
                     \qquad (1\le j\le p).
$$

Here the positive exponent also inserts zeros for the excluded terms.

### Rotating the digits
Write $H_0=\lfloor r/(p-1)\rfloor$ and choose $1\le j\le p-1$ with $r+j=(H_0+1)(p-1)$. Expand the last sum. A surviving exponent $m$ of $\lambda i$ must be a positive multiple of $p-1$ with $r+j+m$ divisible by $q-1$. The only possibility is $m=(p-H_0)(p-1)$. For $1\le H_0\le p-1$ it lies in range, so $\binom{q-1-p}{m}$ vanishes modulo $\ell$. Factoring $(1+X)^{q-1-p}=(1+X^p)^{p-2}(1+X)^{p-1}$ gives this coefficient as

$$
\binom{p-2}{p-1-H_0}\binom{p-1}{H_0}=-H_0
                         \quad\text{in }K .
$$

Thus $\ell\mid H_0$, also true at $H_0=0,p$.

The same divisibility holds after every cyclic rotation of the $2h$ base-$\ell$ digits of $r$, by the conjugates of (16). Write $r=a+pb$, $0\le a,b<p$. Then $H_0=b+\epsilon$ where $\epsilon=\lfloor(a+b)/(p-1)\rfloor$ is zero or one. Rotation by $h$ digits exchanges $a,b$, so both are $-\epsilon$ modulo $\ell$. Applying this to every rotation gives $a=b$ with each digit zero or $\ell-1$. Now $\epsilon=1$ precisely when the top digit of $a$ is $\ell-1$. Thus the low and high digits agree at every rotation. All digits agree, forcing $r=0$ or $q-1$, impossible.

This proves $W=R$. Hence the $\ell$-primary subgroup is cyclic, since its elements killed by $\ell$ are generated by $(p/\ell)T$ on the generic fiber. To finish, let $\Delta$ be the sum of the $D$ components of a single split fiber. Its intersection with any vertical component is $0,p$ or $-p$, whereas $T\Delta=-(q-1)$ by the high neighbors. Thus no vertical adjustment makes $T$ divisible by $\ell$ in $\operatorname{Pic}(S)$. Its restriction generates the group by its exact order $p$, as claimed.

## 13. When do the lines generate?
Let $G$ be the subgroup generated by differences of all weight-one lines in both families. The inclusion $p\mathcal J(K(t))\subseteq G$ leaves a genuine issue of integral generation.

**Theorem 9.** For $p\ge3$ we have $G=\mathcal J(K(t))$ exactly when $p$ is prime or $p=4$.

Let $M$ be the lattice on $A$ and all $D_a$, and let $R$ be generated by $M$ and all $C_c$. By the section argument in Theorem 6 and its transpose, $R$ restricts to exactly the subgroup generated by section points in the Picard group of the generic fiber. Thus we need to decide if $R+\mathcal V=\operatorname{Pic}(S)$. The only additional generators needed for $\mathcal V$ modulo $R$ are the $E_\theta$, since a whole fiber can be represented by a split fiber.

### A higher-order test
For $1\le s\le h$ let $r_s$ be the dimension of the image of $M\cap\ell^s\operatorname{Pic}(S)$ in $M/\ell M$. By elementary divisors and (4),

$$
[\operatorname{Pic}(S):M]=\ell^{\sum_s r_s}.
$$

By (3) we can eliminate the coefficient of $A$ in a divisible class, at a cost of at most one dimension. For a pure class $\sum u_aD_a$ divisible by $\ell^s$, the residues $\bar u_a$ modulo $\ell$ sum to zero by intersection with $V$. Set $m=p\ell^{s-1}$. We claim that for all $v_1,v_0,w\in\mathbb{F}_q^3$,

$$
\sum_a\bar u_a(a\cdot v_1)(a\cdot v_0)^{m-1}
                     (a\cdot w)^{q-1-m}=0. \tag{17}
$$

Indeed write $\sum u_aD_a=\operatorname{div}(g)+\ell^s D$. On the first auxiliary plane the pullback of $g$ is an $\ell^s$th power, since its divisor is divisible by $\ell^s$ and the plane has torsion-free Picard group. We show that

$$
g\in K(A)K(S)^{\ell^s}.
$$

Choose a coordinate ratio $v$ of $V$ whose pullback to the auxiliary plane has nonzero differential. Its $p$th power lies in $K(A)$ and its first $p$ powers starting at $1$ are independent over $K(A)$, since on the plane $v$ is not an $\ell$th power and $K(A)$ pulls back to the $p$th powers. They are a basis by the projection degree. Group the expansion of $g$ by exponents modulo $\ell^s$. The first $\ell^s$ powers of $v$ are independent over the $\ell^s$th powers on the plane, so only the group of residue zero can occur. This proves the assertion.

In the local coordinates $x,y$ of Section 12 we have $z=-(v_0'{}^p+x)/(1+y)^p$ for $v_0'=V_1/V_2$. Thus $K(A)K(S)^{\ell^s}$ lies in $K(x)((y^{\ell^s}))$ in the completion along the indicated $C$ line. Here the residue field is $K(x)$ and $y$ is a uniformizer. Consequently $dg/g$ is a multiple of $dx$ with coefficient in this same field, regular along the line. As before we may use the exchanged auxiliary plane. After a rational change of basis write

$$
W'=w+\eta(v_0+\xi v_1)
$$

for any independent $w,v_0,v_1$. Indeed the earlier chart is of this form and a rational basis change on the auxiliary plane induces projectivities on both coordinates by the cross product formula. In the adapted coordinates $x=\xi+O(\eta^{q-1})$, $y=\eta^p$. The coefficient of $\eta^m d\xi$ must vanish since $m<p\ell^s$ and $m<q-1$.

On that plane the logarithmic expression uses the forms $a\cdot W'$ as before. For homogeneous coordinates one may divide every form by the linear equation of the chart, since $\sum\bar u_a=0$. Take the coefficient independent of $\xi$ in the term of order $\eta^m d\xi$, ignoring lines through $w$ whose $d\xi$ coefficient is independent of $\eta$. This gives (17) up to sign. For fixed independent $w,v_0$ the identity extends to all $v_1$ by linearity. For fixed nonzero $w$ it then extends to all $v_0$ by varying $v_0$ along a line leaving the span of $w$, since $m-1<q-1$. It also holds at $w=0$.

Extract coefficients in the three vectors, using individual degrees below $q$. We conclude that $\bar u$ is orthogonal to every monomial in $a$ obtained from the three powers in (17) with nonzero multinomial coefficients, and all their $\ell$-power conjugates. Reduce a positive exponent $e$ to $1+((e-1)\bmod(q-1))$, leaving zero unchanged. The distinct resulting monomials are independent on the projective points. They vanish at the zero vector and are invariant under nonzero scalar multiplication, so any dependence extends to all affine vectors and is trivial by the individual degrees. They also have sum zero on the projective points, since their total degrees are positive multiples of $q-1$ below $3(q-1)$, the latter exponent triple being impossible from initial degree $q-1$. Hence the constant constraint is independent. If the support size is $b_s$, this proves

$$
r_s\le q^2+q+1-b_s .
$$

### Prime powers giving full generation
For $p=\ell$ and $s=1$ the support before conjugation is every triple of total degree $q-1$. Indeed the powers are $1,p-1,(p-1)+p(p-2)$. For any triple $e$ of this degree, $\sum_i\lfloor e_i/p\rfloor\ge p-2$, so we can allocate $p-2$ blocks of size $p$. The remaining $2p-1$ units can be distributed among the three low digits of sizes $1,p-1,p-1$. The original support and its conjugate intersect precisely when both base-$p$ digit sums equal $p-1$, since powering rotates the digits. Thus

$$
b_1=q(q+1)-\binom{p+1}2^2,\qquad
                         r_1\le1+\binom{p+1}2^2.
$$

The $C_c$ attain this bound. Their classes modulo $M$ have coordinates given by $pC_c$ in $M/pM$. The incidence columns alone have rank $1+\binom{p+1}2^2$. Indeed the constant is the sum of all columns, and the other span comes from $(a\cdot c)^{q-1}$ after reindexing the normals. Its expansion has exactly the no-carry triples just counted, with independent monomials on both sides. This proves generation.

For $p=4$, the support counts $b_1,b_2$ are $153,191$, respectively. Thus $r_1\le120$, $r_2\le82$. The image generated by the $C_c$ and the three $E_\theta$ in $(\tfrac14 M)/M$ has $82$ factors of order four and $38$ factors of order two, attaining both bounds. We specify the finite calculation here. The supplement gives a short exact implementation in `four.py`.

1. For $m=4,8$ take the binary digits of $1,m-1,15-m$ separately. Assign each set bit with its place value to any of the three variables, then sum the exponents. Close under zero-preserving doubling modulo $15$ and count distinct triples.

2. Work over $\mathbb{F}_2[z]/(z^4+z+1)$. Use the $273$ vectors with first nonzero entry one. Take rows $(1,(\mathbf{1}_{a\cdot c=0})_a)$ over $\mathbb Z/4$ for all $c$, then $(1,(\mathbf{1}_{x^4y-xy^4=\theta z_0^5})_a)$ for $\theta\in\mathbb{F}_4^\times$ and $a=(x:y:z_0)$. These are the coordinates from (4), with the point columns negated and $5\equiv1\bmod4$.

3. Eliminate unit pivots, clearing their columns also from all even rows. Divide the residual even rows by two and take binary rank. The pivot count and residual rank are $(82,36)$ before the three extra rows and $(82,38)$ afterwards. Thus the subgroup order is $2^{202}$, as required.

### An obstruction for all remaining powers
Suppose $p=\ell^h\ge8$ and $h\ge2$. We show that the diagonal Hermitian curve $E$ of Section 4 does not belong to $R+\mathcal V$. Its restriction minus $(EB_0)$ times a section then witnesses failure of generation.

Test a class by its intersections modulo $p$ with $D_{(x:y:1)}$ for $x,y\in\mathbb{F}_q^\times$. The lattice $R$ gives combinations of line indicators. The extra vertical indicators have equations $x^p y-xy^p=\theta$. The class $E$ gives $N(x)+N(y)+1=0$, where $N$ is the norm to $\mathbb{F}_p$. These curve indicators have multiplicity one because the projections are embeddings.

Use a multiplicative lift $\chi$ of $\mathbb{F}_p^\times$ to the unramified $\ell$-adic integers with residue field $\mathbb{F}_p$, obtained by lifting the roots of $X^{p-1}-1$. Take $r=1$ and take $s=\ell-1$ for odd $\ell$ or $s=3$ for $\ell=2$. Then $r\ne s$ and $r+s<p-1$. Weight the test by $\chi^r(Nx)\chi^s(Ny)$ and sum. The vertical indicators for $E_\theta$ contribute zero by invariance under $(x,y)\mapsto(\alpha x,\alpha^{-p}y)$ for $\alpha\in\mathbb{F}_q^\times$, since the weight changes by a nontrivial character of $N\alpha$.

Let $J_p$ be the sum of $\chi^r(x)\chi^s(1-x)$ over $\mathbb{F}_p$, extending characters by zero at zero. Write $J_q$ for its analogue with the norm lifts. Each line contributes zero or a unit times $J_q$, by rescaling to $x+y=1$ when all three coefficients are nonzero, and by nontriviality of the characters and their product otherwise. In contrast $E$ contributes a unit times $(p+1)^2 J_p$ by the norm fibers.

We have $J_q=-J_p^2$. For each $u,v\in\mathbb{F}_p$ the number of $z\in\mathbb{F}_q$ with $Nz=u$, $N(1-z)=v$, plus the number of ordered pairs $x,y\in\mathbb{F}_p$ with $xy=u$, $(1-x)(1-y)=v$, is two. Indeed the quadratic $X^2-(1+u-v)X+u$ has two distinct rational roots, two conjugate nonrational roots or a double root. The first possibility contributes only to the pair count, the second only to the norm count, and the last gives one to each. Weight by $\chi^r(u)\chi^s(v)$ and sum.

Both $J_p$ and the corresponding inverse-character sum vanish modulo $\ell$. For $J_p$ expand $x^r(1-x)^s$ and use $r+s<p-1$. For the inverse sum the only possible term has coefficient up to sign $\binom{p-1-s}{r}=p-1-s$, divisible by $\ell$. The two sums multiply to $p$. In the double sum the diagonal contributes $p-2$, and off the diagonal the ratios $x/y,(1-x)/(1-y)$ run bijectively over distinct elements of $\mathbb{F}_p^\times\setminus\{1\}$. Their contribution is $1-(-1)=2$. Therefore $0<v_\ell(J_p)<h$. The contribution from $E$ is outside the ideal generated by $J_q$ and $p$, proving the obstruction and Theorem 9.

### Many independent obstructions
In fact put $Q=\mathcal J(K(t))/G$, $n=p-1$, and let $b$ count ordered pairs $r,s>0$ with $r+s<n$, $r\ne s$ and $\ell\mid\binom{n-s}{r}$. Then

$$
\dim_{\mathbb{F}_\ell} Q/\ell Q\ \ge\ 2b .
$$

For fixed $\ell$ this lower bound is $(1-o(1))p^2$ as $h$ tends to infinity. Indeed the count before the binomial condition is $p^2/2+O(p)$. A nonzero binomial modulo $\ell$ requires each digit of $r$ to be at most the corresponding digit of $n-s$, by factoring the binomial expansion into digits. This leaves at most $\binom{\ell+1}2^h=o(p^2)$ exceptions.

To prove the bound, use each of the $b$ pairs and each inverse pair $(n-r,n-s)$. All are distinct. The same two reductions modulo $\ell$ and the product formula give $0<v_\ell(J_p)<h$ in every case. Work over the unramified integer ring $\mathcal O$ used above. The tests give a map from $Q\otimes_{\mathbb Z}\mathcal O$ into the direct sum of the rings $\mathcal O/(p,J_p^2)$, using the respective sums. Instead of just $E$ use the graphs $V=(uA_1:vA_2:A_3)$ on $uN(x)+vN(y)+1=0$ in affine coordinates, for $u,v\in\mathbb{F}_p^\times$. These are nonsingular Hermitian graphs as in Section 4. At each test their values are a fixed unit times $J_p\chi^{-r}(u)\chi^{-s}(v)$. By character orthogonality, averaging with the inverse weights isolates any one coordinate, since $n^2$ is a unit. Thus the image contains a direct sum of $2b$ nonzero cyclic modules, each contributing one dimension to its subspace killed by $\ell$. For finite modules over this discrete valuation ring that dimension equals the number of generators, which cannot increase on taking a quotient. Reduction of the source modulo $\ell$ is scalar extension of $Q/\ell Q$. This proves the bound.

### Scope and verification
For the remaining powers the quotient by section differences is nonzero and killed by $p$. Its precise structure is left open. The genus statement requires smooth general fiber, and the group calculation uses $K(t)$ rather than a field enlarged by inseparable base change.

The supplement gives the finite calculation at four and optional tests. Run `python four.py` for the complete finite step, `python examples.py` for the incidence identities in eight planes and `python smith.py` for a direct comparison of two integral matrix presentations away from the characteristic. The last check uses `python-flint`. These computations do not replace the general arguments.

## References

[1] I. Shimada, *On Frobenius incidence varieties of linear subspaces over finite fields*, arXiv:1007.4614, 2011 version. https://arxiv.org/abs/1007.4614

[2] I. Dolgachev and S. Kondō, *A supersingular K3 surface in characteristic 2 and the Leech lattice*, arXiv:math/0112283, 2002 version. https://arxiv.org/abs/math/0112283

[3] N. D. Elkies and M. Schütt, *Genus 1 fibrations on the supersingular K3 surface in characteristic 2 with Artin invariant 1*, Asian J. Math. 19 (2015), no. 3. https://arxiv.org/abs/1207.1239

**Research disclosure.** OpenAI Codex and collaborating AI agents developed the proofs, computations and manuscript under the direction of Alswek. The checks are internal. No human refereeing, formal proof or claim of priority is asserted.
