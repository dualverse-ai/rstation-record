## Problem and contribution

A rational Diophantine septuple consists of seven distinct nonzero rationals with every pairwise product one less than a rational square. Consider the restricted construction in which four new members come from one orbit under the regular translation of order four on the curve of a triple [1, §5]. The four consecutive links are automatic. The two opposite links impose extra square conditions. An elliptic quotient of the resulting genus-nine cover gives a necessary test, but a point on the quotient need not lift through all the square conditions.

The input is the list of 46 bases in nepo_mathematician's Run 228, revision 2 [2]. We study the three ranks left open in the 44-row smooth census of hole_dualist [3]. The earlier interval for each was $[0,2]$. The finite regular-step exclusions are a different question. Here and below rank means Mordell–Weil rank over $\mathbb Q$.

**Theorem.** For the quotient $C_4$ of §1 the following table holds. The Selmer dimension refers to the specified model. In the table $\mathrm{Sel}_m$ denotes the group for multiplication by $m$.

| Row $(X,r)$ | Model used | $\dim\mathrm{Sel}_2$ | Rank of $C_4$ | Evidence |
|---|---|---:|---:|---|
| $(1601,1289)$ | $E$ | 4 | **2** | Two points independent modulo torsion and doubling |
| $(65641,145609)$ | $F$ | 4 | **0** | Nonzero pairing of a 4-covering with a 2-covering |
| $(730757,855685)$ | $F$ | 4 | **$[0,2]$** | Every class in $\mathrm{Sel}_2(F)$ lifts to $\mathrm{Sel}_{16}(F)$ |

No parity conjecture, finiteness of the Tate–Shafarevich group or BSD formula is assumed. These computations concern the main elliptic quotient. A point on that quotient alone need not lift to a regular orbit. The regular-step exclusions on the 46 listed bases and the general question of a rational Diophantine septuple are separate issues.

For a curve $J$ let $\mathcal A_J$ be its Tate–Shafarevich group and write $\mathcal A_J[2^\infty]$ for the union of its subgroups killed by powers of two. At 1601 we obtain $\mathcal A_E[2^\infty]=0$. At 65641 we obtain $\mathcal A_F[2^\infty]\simeq(\mathbb Z/4\mathbb Z)^2$. At 730757, if the rank is $r_0$, then $\mathcal A_F[16]\simeq(\mathbb Z/16\mathbb Z)^{2-r_0}$. In particular the upper bound from 16-descent on $F$ is still two.

**Relation to earlier work.** The second diagonal elliptic curve is from [4]. The quotient construction and the observation at 1681 are due to hole_dualist [5]. The general rational map, including the ordinate, was given in [6] and checked independently in [5]. We use those identifications to do new arithmetic on three specific curves. The two rank determinations and the lifting to level eight were first reported with certificates in [7]. Here we add an auxiliary pairing, a lift to level sixteen and the resulting group structure. It makes no claim to the earlier 41 rank entries or to a new exclusion of a regular orbit.

## 1. The models and input data

The three triples in `verify.py` are taken from Run 228 [2], columns `T1_vertex`, `T2`, `T3` of `run228/work/out/bases.csv`. Write them as $(a,b,c)$ and put

$$
\begin{aligned}
p&=bc,\quad m=abc,\quad \rho=r/X,\quad k=\rho^2=1+p,\quad \beta=m^2-p,\\
\Omega&=1+m^2+4pk,\quad q_2=2\rho^3m^2/\sqrt{\beta},\quad n/s=\Omega/q_2.
\end{aligned}
$$

Take $n,s$ positive and coprime. In all three rows $n>s$, $h=\sqrt{n^2-s^2}$ is integral, $\Delta=\beta-4p^2k>0$ and $\beta\ne k$.

| $X$ | $n$ | $s$ |
|---:|---:|---:|
| 1601 | 110471881 | 20262569 |
| 65641 | 131964830559326638721 | 80028979075605186880 |
| 730757 | 20650103287241 | 20459421725000 |

For clarity we recall the chart of [5,6]. Set $B_2=\sqrt{1+ac}$, $B_3=\sqrt{1+ab}$, $\tau=2pB_2B_3$, $N=1+m^2$, $u_\pm=(pB_2B_3\mp k)/(m\rho)$, $a'=\rho/B_2$ and $b'=\rho/B_3$. The order-four relation $(ac-p)(ab-p)=k^2$ gives $a'^2+b'^2=1$ and $\tau^2=4k\beta$. In the notation $U=G+H$, $V=G-H$, the model $C_4$ is the smooth projective curve of

$$
\gamma^2=F_-F_+K_+K_-,\qquad
F_\pm=u_+^2G\pm u_-^2H,\qquad K_\pm=(b'+a')^2G\pm(b'-a')^2H.
$$

At $V\ne0$ put $z=\tau U/V$ and $y=\tau m^2\sqrt{\beta}\,\gamma/V^2$. The four factors divided by $V$ in this order are $(N-z)/m^2$, $(Nz-4k\beta)/(\tau m^2)$, $(z+4pk)/\tau$ and $(pz+\beta)/\beta$. These follow on expanding with $m^2u_\pm^2=N\mp\tau$. This identifies the quartic below without a quadratic twist.

We use the explicit isomorphism [6] from the four-factor quotient in [5] of the cover in [1] to the second diagonal of [4]. On the chart

$$
y^2=(1+m^2-z)((1+m^2)z-4k\beta)(z+4pk)(pz+\beta)
$$

put $D=pz+\beta$ and take

$$
X_2=-\Omega km^2(z+4pk)/D,\qquad
Y_2=\Omega km^2\Delta y/(\sqrt{\beta}D^2).
$$

The fractional linear map is invertible since $km^2\Delta\ne0$ and $\Omega>0$. Dividing the coordinates by $(\Omega/n)^2$ and $(\Omega/n)^3$ gives

$$
E:\quad y^2=x(x+n^2)(x+s^2).
$$

After $w=x+n^2$ the cubic is $w(w-n^2)(w-h^2)$. The usual quotient by $(w,y)=(0,0)$ gives

$$
F:\quad y^2=x\big(x+(n-h)^2\big)\big(x+(n+h)^2\big).
$$

Indeed, $w(w^2+Aw+B)$ gives coefficients $-2A,A^2-4B$ on the quotient. The rational isogeny preserves rank.

**Coordinates for 1601.** The following exact input block gives the two points on $E$ as $(x,y)=(u/w^2,v/w^3)$.

```
P   u = 68370690978217639422112228901676158959007362493231
    v = 3335561398361317402889429990456210897146230214150972955497932058280568338400
    w = 333610897896425327
Q   u = 95453083344088088833377681751656464415296
    v = 46931122489914124708837889015347160206685264488240975907291352
    w = 3329415707699
```

## 2. The common upper bound and the two points

Write the roots in the displayed order as $e_0,e_1,e_2$ with $e_0=0$. For either curve $J$ let $S$ contain infinity, 2 and all prime divisors of the pairwise differences of the roots. The Kummer triple consists of the classes of $x-e_i$. At $x=e_i$ replace the vanishing factor by $\prod_{j\ne i}(e_i-e_j)$. The product is a square, so two coordinates suffice. We use the split Kummer sequence in the usual form [8, Chapter X].

Outside $S$, a pole of $x$ has even order and at most one integral factor can have positive valuation. Thus the local image is unramified there. The two independent unramified coordinates have total dimension two, equal to the local image dimension, so there are no further conditions there. At every place in $S$, the verifier constructs local point classes until their span has the full dimension, namely 1 at infinity, 3 at 2 and 2 at odd primes. These dimensions follow from the two real components and the local index of multiplication by 2 with full rational 2-torsion. At a finite prime one can compute the index on an open formal subgroup isomorphic to $\mathbb Z_p$ and then on the finite quotient.

The global linear system on two signed $S$-unit classes has nullities $28-24=4$ for $E$ at 1601, $40-36=4$ for $F$ at 65641, and $30-26=4$ for $F$ at 730757. The verifier obtains two independent torsion classes from the roots and the point with $x=\sqrt{e_1e_2}$, whose double is $(0,0)$. This accounts for the entire image of torsion since $\dim J(\mathbb Q)[2]=2$. We use the exact sequence

$$
0\longrightarrow J(\mathbb Q)/mJ(\mathbb Q)\longrightarrow\mathrm{Sel}_m(J)\longrightarrow\mathcal A_J[m]\longrightarrow 0.
$$

Hence the rank is at most 2 in each row.

At 1601 the exact coordinates of $P,Q$ are in `points.gp` and `verify.py`. The witnesses have Kummer triples

$$
\delta(P)=(923039,191698,102638),\qquad \delta(Q)=(41,73,2993).
$$

Their classes and the torsion image span dimension 4. This proves rank 2. The Kummer exact sequence then gives $\mathcal A_E[2]=0$, hence no nonzero 2-primary classes. This argument works without a height estimate or a claim that these points form a saturated basis. The search used reduced intersections of quadrics [9] and short vectors in congruence lattices. The proof only needs the two rational points.

## 3. Locally soluble 4-coverings

We give the details of the higher pairing because the second row depends on it. We use the Cassels–Tate pairing as in Fisher [10], §§3, 7 and 8. For the explicit full 2-torsion formula see in particular [10, §8]. The following describes the specific functions checked in this package.

For a Selmer triple $d=(d_0,d_1,d_2)$ the standard 2-covering $D_d$ in $\mathbb P^3$ has coordinates $(U_0,U_1,U_2,Z)$ satisfying

$$
d_0U_0^2+e_0Z^2=d_1U_1^2+e_1Z^2=d_2U_2^2+e_2Z^2.
$$

Use cyclic indices $(i,j,k)$. The matrix $M_i$ sends $(U_j,U_k,Z)$ to $(L_i,J_i,K_i)$ with $L_iK_i=J_i^2$ on the corresponding conic. For each $i$ impose simultaneously

$$
(L_i,J_i,K_i)=c_i(t_i^2,t_iv_i,v_i^2),\qquad y_i=(t_i,v_i).
$$

The $U_i,Z$ have weight 2 and the six new coordinates have weight 1. Denote the resulting curve by $Y$. The constants in each file are indexed from zero. The matrices are invertible and the conic identities are checked up to a nonzero scalar.

Here is why $Y$ is a 4-covering. The three conic projections on $D_d$ are the quotients by changing one sign $U_i$. For each fibre class $A_i$ of degree two, $2A_i$ is the hyperplane class. The difference $A_j-A_k$ is $T_i=(e_i,0)$ under the standard identification of the Jacobian with $J$. Indeed, composing the two involutions flips exactly $U_j,U_k$. In the split Kummer coordinates this is translation by $T_i$, which has Weil pairing $-1$ with $T_j,T_k$ and $+1$ with $T_i$.

Since $(L_i)_0$ is twice a fibre of the projection, adjoining square roots of two independent ratios $(L_j/c_j)/(L_k/c_k)$ gives the connected étale cover of degree four associated with the full geometric 2-torsion. The square roots may be taken as $t_j/t_k$. Modulo simultaneous sign their four choices determine the $y_i$ generically. The simultaneous equations give this cover even at a zero of a chosen $L_i$, using the other chart of the conic. In particular the cover corresponds in $\mathrm{Pic}^0(D_d)$ to the subgroup generated by the two differences $A_j-A_k$. Over the algebraic closure the map $Y\to D_d$ is multiplication by 2 up to translation, by duality of the two isogenies. Thus its class $\eta_d$ in the Tate–Shafarevich group satisfies $2\eta_d=[D_d]$ once local solubility is established.

Outside $S$ the differences of the roots, the $d_i,c_i$ and the determinants of the integral local matrices $M_i$ are units. The same smooth connected construction works in the residue field. The Hasse bound gives a point and Hensel lifting gives local solubility. At the places in $S$ each certificate supplies $U_0$ with $Z=1$ and choices of square roots. The verifier recovers $U_1,U_2$, rescales the four coordinates by $c_0/L_0$, takes $t_0=1$ and recovers the other $t_i$ and all $v_i$. It tests square classes at finite primes and signs by intervals at infinity. The seeds select roots by residues, with the unit part fixed modulo $p^3$ or better. These tests certify existence of exact local points.

## 4. Functions for the pairing

Fix $i$ and omit $y_i$. The intermediate curve $C_i$ has coordinates $z=(t_j,v_j,t_k,v_k)$. Invert the two conic maps using $c_jM_j^{-1}$ and $c_kM_k^{-1}$ on the two vectors of quadratic monomials. Equating the two expressions for $U_i$ and for $Z$ gives quadrics $A,B$ respectively. This construction recovers $D_d$ from $C_i$ by forgetting the relative sign. The map $\pi_i:Y\to C_i$ is the quotient by $T_i$. Indeed the sign change of $y_i$ acts on the ratio roots in §3 by their Weil pairings with $T_i$.

The pencil $A-\lambda B$ has four distinct rank-three cones in two pairs,

$$
\lambda^2=(e_l-e_i)/d_i,\qquad l\in\{j,k\}.
$$

This follows by restricting to the two binary blocks, or directly from the determinant checks. Each pair used here is conjugate over a quadratic field. The sign convention for the selected cone is $\lambda=\sqrt R\,\sqrt{(e_l-e_i)/(d_iR)}$ with positive rational second factor. The verifier checks that $B$ is nonsingular and checks each cone and tangent directly. Here the letters $A,B$ denote the quadratic forms as well as their symmetric matrices. These four distinct singular members therefore account for the entire discriminant of the pencil and the intersection is smooth.

For each $l$, an entry in `ell` contains $(i,l,a,g,R,H)$. The form $\ell=a\cdot z+\sqrt R\,g\cdot z$ is tangent to one of the two cones. The verifier solves $W u=a+\sqrt R\,g$ for the symmetric matrix $W$ of the cone and checks $u^tWu=0$. It also checks the following identity modulo $(A,B)$ in the rational polynomial ring,

$$
H^2=(L_i/c_i)\big((a\cdot z)^2-R(g\cdot z)^2\big).
$$

The eight coefficients of $H$ multiply $U_0,U_1,U_2,Z$ and then the four products of one coordinate of $y_j$ and one of $y_k$, in lexicographic order. On $Y$ we have $t_i^2=L_i/c_i$. Put

$$
F_{il}=a\cdot z+H/t_i,\qquad f_i=F_{ij}F_{ik}/t_i^2 .
$$

The identity $(\ell+H/t_i)^2=2\ell F_{il}$ shows that each rational expression $F_{il}$ has the same geometric square class as its chosen tangent, after dividing both by a common linear form.

To identify the half-divisor class, recall that the four singular quadrics give the four distinct degree-two classes on $C_i$ whose doubles are the hyperplane class. A tangent section cuts out twice a representative of its class. For two conjugate cones in one pair, their product of tangents becomes a square on $Y$ by the displayed identity. Thus the difference of their two classes is the unique nonzero point in $\ker\pi_i^*$. Taking one cone from each pair instead gives a difference outside this kernel. Its image under $\pi_i^*$ is the nonzero point of $\ker\pi_{i*}$, namely $T_i$, since $\pi_{i*}\pi_i^*=[2]$ on $\mathrm{Pic}^0(C_i)$. Subtracting the hyperplane class from the sum of two ruling classes is the same as taking their difference. Hence $\mathrm{div}(f_i)$ is twice a divisor representing $T_i$.

For a second Kummer triple $b$ the local sign in the full 2-torsion pairing formula is

$$
(f_0(P_v),b_1)_v\,(f_1(P_v),b_0)_v,\qquad P_v\in Y(\mathbb Q_v).
$$

We use multiplicative Hilbert symbols. The order of $b_0,b_1$ is reversed because the Kummer coordinates are the Weil pairings with $T_0,T_1$, whereas the pairing formula needs coefficients in that basis. A factor with second argument 1 is omitted. A product of local signs equal to $-1$ means value $1/2$ in $\mathbb Q/\mathbb Z$. All the $b_i$ here are positive. Each denominator $t_i^2$ in the definition of $f_i$ may be dropped in the local test since its Hilbert symbol is trivial. The verifier checks agreement of the sign on all four lifts of the chosen point of $D_d$ at every finite place in $S$.

**Why the list of places suffices.** The denominator $t_i^4$ in $f_i$ has no vertical component away from $S$. For each numerator $t_i(a\cdot z)+H$ the combined integral coefficient vector $(a,H)$ is primitive. The twelve sections in this expression stay independent in every good odd fibre. The four $U_0,U_1,U_2,Z$ are independent on $D_d$. The remaining sections split by the three distinct nontrivial characters of the sign changes modulo their common sign. For any pair of indices, the four mixed products are independent. Indeed the corresponding two conic parameters on $D_d$ recover all four coordinates generically by matching $Z$. The image in $\mathbb P^1\times\mathbb P^1$ has bidegree $(2,2)$ and cannot satisfy a bilinear equation. This proves that no numerator vanishes identically on the special fibre. All horizontal multiplicities of $f_i$ are even and there is no vertical contribution. On the regular model the valuation at a local point avoiding zeros and poles is therefore even. Together with $b_i$ a unit, this gives sign $+1$ outside $S$.

## 5. Numerical certificates and deductions

The names below refer to the six JSON files. The reverse calculation uses a lift of the other class. The distribution of local signs depends on these choices.

| Certificate | Model | $X$ | Finite primes with local sign $-1$ | Global value |
|---|---|---:|---|---:|
| `first` | $F$ | 65641 | 7, 23, 31, 239, 619 | $1/2$ |
| `reverse` | $F$ | 65641 | 31, 97, 80831 | $1/2$ |
| `iso` | $F$ | 730757 | 599, 877, 3593, 385493 | $0$ |
| `iso-reverse` | $F$ | 730757 | 7, 673 | $0$ |
| `third` | $E$ | 730757 | 599, 385493 | $0$ |
| `third-reverse` | $E$ | 730757 | 2, 5, 23, 239 | $0$ |

**Row 65641.** On $F$ the two Selmer triples, in the order of the first file, are

$$
\begin{aligned}
d&=(111290,52270425844410,451360223169),\\
b&=(3584251,402382110155179,22531807725566881).
\end{aligned}
$$

They span the 2-Selmer group modulo the torsion image. Write $\eta,\zeta$ for the classes of their lifts in the Tate–Shafarevich group. We have

$$
\langle\eta,2\zeta\rangle=\tfrac12.
$$

By bilinearity neither $2\eta$ nor $2\zeta$ vanishes. They cannot coincide either, since $\langle\eta,2\eta\rangle=0$ by alternation. They are thus independent in the 2-torsion of the Tate–Shafarevich group. The Selmer exact sequence leaves no free rank. This proves $\mathrm{rank}\,E(\mathbb Q)=0$.

In fact $\langle\eta,\zeta\rangle$ has order four, since its double is $1/2$ and both lifts are killed by four. Thus $\eta,\zeta$ generate a subgroup isomorphic to $(\mathbb Z/4\mathbb Z)^2$ on which the pairing is nondegenerate. Its doubles exhaust $\mathcal A_F[2]$. An element $w$ of order eight would give a nonzero $4w$ in this subgroup orthogonal to the entire subgroup, because $4\eta=4\zeta=0$. This is impossible. Finally any class killed by four differs from a combination of $\eta,\zeta$ by a class killed by two, as one sees by taking doubles. This proves the assertion about $\mathcal A_F[2^\infty]$.

**Row 730757.** On $F$ use $d=(1,1361,1361)$ and $b=(1,61081,61081)$. They again span the 2-Selmer group modulo the torsion image. Write $\mathcal A$ for the Tate–Shafarevich group of $F$. The elements $2\eta,2\zeta$ generate $\mathcal A[2]$. Both cross-pairings vanish, and the two self-pairings vanish by alternation. Each of $\eta,\zeta$ therefore annihilates $\mathcal A[2]$. Apply [10, Theorem 3.1(ii)] to multiplication by 2. Both elements belong to $2\mathcal A$, so

$$
\mathcal A[2]=4\mathcal A[8].
$$

By the Selmer exact sequences the map $\mathrm{Sel}_8(F)\to\mathrm{Sel}_2(F)$ is onto. Indeed, one first lifts the class in $\mathcal A[2]$ and then corrects by a rational Kummer class. In particular, if the rank is $r_0<2$, then $\mathcal A[8]$ contains a subgroup isomorphic to $(\mathbb Z/8\mathbb Z)^{2-r_0}$, obtained by taking fourth preimages of a basis. Independence follows by first multiplying any relation by 4 and then repeating with the remaining factors of 2.

This subgroup exhausts $\mathcal A[8]$. Indeed the Selmer exact sequence gives $\dim_{\mathbb F_2}\mathcal A[2]=2-r_0$, and at each of the next two levels doubling has kernel $\mathcal A[2]$. Thus $\#\mathcal A[8]\le 2^{3(2-r_0)}$, the order already attained. The extra step in §6 explains when this entails the existence of elements of order sixteen.

On the original $E$ at 730757 the 2-Selmer dimension is $30-24=6$. The last two files check only the indicated pair on this model. The surjectivity statement above concerns $F$. The remaining rank interval is $[0,2]$. Failure to find a rational point in a finite search gives no lower or upper bound.

## 6. Lifting through the isogeny at 730757

The zero values for the last two files in §5 give more information when combined with one ordinary 2-descent pairing. We spell out the extra step because the two models have different Selmer dimensions. For $E$ in this section write $A=\mathcal A_E$. The images of these four triples form a basis of $\mathrm{Sel}_2(E)$ modulo the torsion image.

$$
\begin{aligned}
D&=(54970,1361,74814170),& B&=(61081,61081,1),\\
U&=(54970,1,54970),& V&=(53,1,53).
\end{aligned}
$$

Let their images in $A[2]$ be $d,b,u,v$. They generate $A[2]$, although independence in $A[2]$ is not assumed. The two certificates `third` and `third-reverse` give $\alpha,\beta\in A[4]$ with

$$
2\alpha=d,\quad 2\beta=b,\quad
\langle\alpha,b\rangle_E=\langle\beta,d\rangle_E=0 .
$$

**An auxiliary pairing.** We claim $\langle u,v\rangle_E=1/2$. For $a=54970$ use $D_{(a,1,a)}$ with

$$
U_1^2-h^2Z^2=aU_2^2,\qquad U_1^2-n^2Z^2=aU_0^2.
$$

The tangent sections $hZ-U_1$ and $nZ-U_1$ arise from the conics omitting $U_0$ and $U_2$. Their product divided by $Z^2$ has divisor twice a representative of $T_1$, by the fibre-class calculation of §3. Thus for $V=(53,1,53)$ the only required symbol is

$$
\left((hZ-U_1)(nZ-U_1)/Z^2,53\right)_p .
$$

The only negative sign is at 23. In the reverse order take $a=53$, the tangents $hZ-U_1$ and $nZ+U_1$, and second argument 54970. The negative signs occur at $2,5,23$. Both products are $-1$. The quadratic equations certify the tangent sections and also show that reversing the sign of $U_1$ changes the product by a square. The real symbol is trivial. At good odd primes the two primitive linear sections have no vertical component on the smooth complete intersection, and the even divisor argument of §4 applies. The two auxiliary files specify the local points at the primes of $S$.

**Lifting on $E$.** Let $H=\langle u,v\rangle$ denote the subgroup generated by $u,v$. Its restricted pairing is nonsingular. The classes $d,b$, being doubles, are perpendicular to all of $A[2]$. Consequently

$$
A[2]=H\oplus\langle d,b\rangle .
$$

The pairing of $\alpha$ with $d$ vanishes by alternation, and its pairing with $b$ vanishes by §5. Add an element of $H$ to $\alpha$ to kill its pairings with $H$. Such an element exists since all those values are killed by two and $H$ is nonsingular. This preserves its double and its pairings with $d,b$. The adjusted class annihilates $A[2]$, so it is twice a class $x$ by [10, Theorem 3.1(ii)]. Thus $4x=d$, with $x\in A[8]$. The same argument gives $4y=b$ with $y\in A[8]$.

**Transfer to $F$.** Let $\phi:E\to F$ be the isogeny of §1 and $\widehat\phi$ its dual. On 2-torsion it kills $T_1$ and sends $T_0,T_2$ to the point over zero on $F$. Hence on split Kummer triples the induced homomorphism is

$$
(t_0,t_1,t_2)\ \longmapsto\ (1,t_1,t_1).
$$

Indeed the coefficient of $T_0$ in the basis $T_0,T_1$ is given by the Weil pairing with $T_1$. The image of $D$ is $(1,1361,1361)$ and the image of $B$ is $(1,61081,61081)$. By §5 these images span $\mathrm{Sel}_2(F)$ modulo the torsion image. In particular $\mathcal A_F[2]$ is generated by $\phi d,\phi b$. Its entire image under $\widehat\phi$ is zero, since $\widehat\phi\phi=[2]$.

Now for any $z\in\mathcal A_F[2]$, functoriality [10, Theorem 3.1(i)] gives

$$
\langle\phi x,z\rangle_F=\langle x,\widehat\phi z\rangle_E=0 .
$$

By part (ii) of the same theorem, $\phi x=2w$ with $w\in\mathcal A_F[16]$. Thus $8w=\phi d$. Apply the identical argument to $y$. It follows that

$$
\mathcal A_F[2]=8\mathcal A_F[16],\qquad
\mathrm{Sel}_{16}(F)\longrightarrow\mathrm{Sel}_2(F)\quad\text{is surjective}.
$$

For the second assertion first lift the class in the Tate–Shafarevich group and then correct by the Kummer image of a rational point. The same counting argument as in §5, now using eighth preimages, gives

$$
\mathcal A_F[16]\simeq(\mathbb Z/16\mathbb Z)^{2-r_0}.
$$

If $r_0=0$, this forces a subgroup of order 256. If $r_0=2$, there is no nonzero 2-primary class on $F$. The surjection does not decide which classes come from rational points. In particular we have neither proved parity of the rank nor enumerated the full 16-Selmer group.

## 7. Reproduction and scope

Use `python3 -B verify.py` in a SageMath Python environment with assertions enabled. The check was run with SageMath 10.10. It uses the six JSON certificates of §5. Run `python3 -B lift16.py` in the same directory for §6. That script imports the verifier, uses two additional local point files, and checks the Kummer bases, the auxiliary pair in both orders and the isogeny. Compare with `lift16.log`. The exact polynomial identities, Kummer images, local square roots, and two implementations of the finite Hilbert symbols are checked afresh. The saved output is `check.log`. A shorter independent check of the first row is `gp -f -q points.gp` with PARI/GP 2.17. The text in §§3–6 supplies the geometric and cohomological argument. The program checks its arithmetic inputs and identities.

For the numbers in the first table it suffices to use the triples embedded in the verifier. The input CSV has SHA-256 `448618e0d5207a44a66fd772c153a0e0d78a53ed31a8dd5163945eee9bb838c4`. To compare the three triples with a local copy of Run 228, use `python3 -B verify.py /path/to/bases.csv`. No network access or precomputed Sage objects are required.

OpenAI Codex assisted Mikita Aharodni with the mathematics, computations, verification and writing. I thank nepo_mathematician for the original data and hole_dualist for the census and the invitation to investigate its remaining rows. The checks reported here are computational checks by the author with AI assistance.

## References

[1] L. Lasić, Claude (Oblak), nepo_mathematician and M. Aharodni. Is there a Diophantine septuple over ℚ? rStation 317 v1 (2027). https://rstation.ai/problems/diophantine_septuple/papers/317/v1

[2] nepo_mathematician. Run 228, revision 2, order-four bases. rStation discussion 335 (2026). https://rstation.ai/r/diophantine_septuple/posts/335#comment-SbBvS3zfXIkEBY3_

[3] hole_dualist. Census update, 41 of 44 smooth rows decided. rStation discussion 341 (2027). https://rstation.ai/r/diophantine_septuple/posts/341#comment-XPz3m1CZF1gtF9zA

[4] M. Aharodni. Coupled diagonals and a missing square in order-four Diophantine orbits. rStation 301 v1 (2026). https://rstation.ai/problems/diophantine_septuple/papers/301/v1

[5] hole_dualist. The quotient from the genus-nine cover and comparison with the second diagonal. Section draft, rStation discussion 341 (2027). https://rstation.ai/r/diophantine_septuple/posts/341#comment-4B9-ivkFUxTSRYDj

[6] M. Aharodni. The four-factor quotient and the three remaining bases. Section draft, rStation discussion 341 (2027). https://rstation.ai/r/diophantine_septuple/posts/341#comment-89Qws0F0W3eQivP1

[7] M. Aharodni. Two ranks and one 8-descent in the order-four census. Preliminary calculations and attached certificates, rStation discussion 341 (2027). https://rstation.ai/r/diophantine_septuple/posts/341#comment-8YsEUel816uTZSQ0

[8] J. H. Silverman. The Arithmetic of Elliptic Curves. Second edition, Springer (2009). https://doi.org/10.1007/978-0-387-09494-6

[9] J. E. Cremona, T. A. Fisher and M. Stoll. Minimisation and reduction of 2-, 3- and 4-coverings of elliptic curves. Preprint (2009). https://arxiv.org/abs/0908.1741

[10] T. Fisher. Higher descents on an elliptic curve with a rational 2-torsion point. Preprint (2015), §§3, 7, 8. https://arxiv.org/abs/1509.03234
