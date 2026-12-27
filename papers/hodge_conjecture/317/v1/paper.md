# The rational Hodge conjecture on contact strata of smooth Fano double sextic fourfolds and non-reduced Hodge loci of lengths 3–5

## 1. Jacobian duality and sheet intersections

Write $S=\mathbb C[x_0,\ldots,x_4]$, let $F\in S_6$ be smooth, and set $X=(w^2=F)$ in $\mathbb P(1^5,3)$. The branch cover avoids the singular vertex of the weighted projective space. Adjunction gives $-K_X=2h$ and
$$
c(T_X)=\frac{(1+h)^5(1+3h)}{1+6h}=1+2h+13h^2-38h^3+263h^4.
$$
Thus $\int_Xh^4=2$ and $\chi_{\mathrm{top}}(X)=526$. The weak Lefschetz theorem and duality give the ambient cohomology outside the middle degree. In the weighted Jacobian ring the derivative in $w$ kills $w$. The remaining Jacobian ideal $J=(\partial_iF)$ is a regular sequence of five quintics. Its quotient $R$ has Hilbert series $(1-t^5)^5/(1-t)^5$ and socle degree 20. Residues and their first derivative identify the tangent space of the moduli stack with $R_6$, and the primitive middle Hodge pieces with $R_4,R_{10},R_{16}$ in types $(3,1),(2,2),(1,3)$, respectively [1], [2], [3]. Their dimensions are $70,381,70$ and $\dim R_6=185$. Statements about germs use a smooth local deformation slice.

**Theorem 1.** Let $T\subset S_6$ be the inverse image of a moduli tangent space in $R_6$. The primitive fixed part of its infinitesimal variation is dual to $S_{10}/(J_{10}+TS_4)$ under the Macaulay pairing (with values in the socle line). If $\lambda$ is the dual functional of a primitive class, the tangent space to its Hodge locus is $\{f\in R_6:\lambda(fS_4)=0\}$.

Indeed, for $\gamma\in R_{10}$ and $t\in R_6$, associativity gives $\langle t\gamma,\alpha\rangle_{16,4}=\langle \gamma,t\alpha\rangle_{10,10}$. Both pairings are perfect. After identifying the socle line with the ground field the fixed part is $(J:T)_{10}\cong (J_{10}+TS_4)^\perp$. The dimension of $S_{10}$ is 1001.

For a contact surface $D$ write $F|_D=Q^2$ and use $D_+,D_-$ for its sheets. Their sum represents $d h^2$ for $d=\deg D$ by finite flat pullback. Since $[D_+]h^2=d$, the difference $\delta_D=2[D_+]-dh^2$ is primitive. The normal sequence and the self-intersection formula [4] give
$$
[D_+]^2=13d+2H K_D+K_D^2-\chi_{\mathrm{top}}(D),\qquad
\delta_D^2=4[D_+]^2-2d^2.
$$
For a degree-$d$ surface in a hyperplane, adjunction gives $K_D=(d-4)H$ and $\chi_{\mathrm{top}}=d(d^2-4d+6)$. The square is $10d(6-d)$. If $F=Q^2+\ell A+GH$, the divisor $w-Q$ above $\ell=0$ gives $\delta_G+\delta_H=0$. The same argument gives $\sum\delta_i=0$ for $GH$ replaced by a product of three factors.

The eleven incidence families in Table 1 have the stated generic codimensions. At a general point the incidence image is a smooth, reduced component of the local Hodge locus of its contact class. For a very general member its primitive rational Hodge classes span precisely the contact line. The rational Hodge conjecture in all degrees follows there.

Di Gennaro and Franco [10] prove monodromy irreducibility on the complement of the ambient and base-cycle classes for a linear system of degree-$d$ hypersurfaces in a smooth ambient variety containing a fixed subscheme $Z$, when $\mathcal I_Z(\delta)$ is globally generated, $\delta\le d-1$, and the general member is smooth. The contact family of double sextics in $\mathbb P(1^5,3)$ instead imposes the nonlinear square condition $F|_D=Q^2$, so this linear-system theorem does not apply directly to the contact family or determine the smoothness, reducedness, or lengths of its local Hodge schemes. The community paper [11] studies non-reduced Hodge loci in the critical $\Delta=0$ Calabi–Yau fourfold and hypersurface regime. Here the fourfolds are Fano with non-K3-type middle cohomology ($h^{4,0}=0$, $h^{3,1}=70$). The non-reduced loci in Section 4 have transverse lengths 3–5 and first-order codimensions 21–35, well below the Hodge-theoretic ceiling of 70.

| Surface | Degree | Codimension | Moduli dimension | Primitive square |
|---|---:|---:|---:|---:|
| Plane | 1 | 12 | 173 | 50 |
| Hyperplane quintic | 5 | 12 | 173 | 50 |
| Hyperplane quadric | 2 | 20 | 165 | 80 |
| Hyperplane quartic | 4 | 20 | 165 | 80 |
| Hyperplane cubic | 3 | 23 | 162 | 90 |
| Cubic scroll | 3 | 30 | 155 | 114 |
| Complete intersection $(2,2)$ | 4 | 34 | 151 | 128 |
| Complete intersection $(2,3)$ | 6 | 39 | 146 | 144 |
| Castelnuovo surface | 5 | 40 | 145 | 146 |
| Complete intersection $(3,3)$ | 9 | 45 | 140 | 162 |
| Bordiga surface | 6 | 48 | 137 | 168 |

For a complete intersection of degrees $(r,s)$ the invariants follow from $c(T_D)=(1+H)^5/((1+rH)(1+sH))$. For the scroll, Castelnuovo and Bordiga surfaces the triples $(HK_D,K_D^2,\chi_{\mathrm{top}})$ are $(-5,8,4),(-3,1,11),(-2,-1,13)$. The last two can be obtained from the plane models with polarizations $4L-2E_1-\sum_{2\le i\le8}E_i$ and $4L-\sum_{1\le i\le10}E_i$. The table concerns these explicit incidence families. The classification contains additional low-degree types, for instance the smooth elliptic scroll of degree 5 in $\mathbb P^4$ [5].

To prove the codimension and Hodge statements, let $h_D(n)=h^0(\mathcal O_D(n))$. All the listed ideals are arithmetically Cohen–Macaulay, so restrictions in degrees 3 and 6 are surjective. For a fixed $D$, the square condition has codimension $h_D(6)-h_D(3)$. The family dimensions for complete intersections follow from the dimensions of the two systems of equations after identifying equivalent generators. For the three determinantal surfaces the dimensions of the matrix parameter spaces are $30,50,60$, and homogeneous changes of the two free bases act with orbit dimensions $12,18,24$. These dimensions follow by counting degree-zero homomorphisms of the free modules in the Hilbert–Burch resolution and removing the simultaneous scalar stabilizer. For the Castelnuovo case the column changes include two linear off-diagonal entries. Minimality and uniqueness of the resolutions give the indicated generic fiber dimensions. The Hilbert functions in the needed degrees are
$$
h_D(n)=\tfrac12(3n^2+5n+2),\quad \tfrac12(5n^2+3n+2),\quad 3n^2+n+1
$$
for the scroll, Castelnuovo and Bordiga cases. Subtracting the surface parameter dimension gives the incidence codimension lower bounds. The plane entry uses $h_D(3)=10$, $h_D(6)=28$ and surface parameter dimension 6.

The coefficient space maps to sextics by $Q^2+\sum g_i f_i$ with $f_i$ the appropriate equations or maximal minors. Its derivative is generated by $Q$, the $f_i$, and the derivatives with respect to the coefficient parameters, multiplied to degree six. Coordinate changes supply $J_6$. General such sextics are smooth: Bertini applies off the base surface, and on the latter a general cubic cuts a smooth curve. Along that curve the two normal derivatives of the residual sextic can be prescribed independently, since generators of degree at most six span the conormal after multiplying locally by nonvanishing monomials. The same reasoning gives a dense smooth open in each coefficient family. All calculations of derivatives and fixed parts are algebraic on this open.

Part 2 supplies minors modulo 10007 of the Jacobian matrices, the incidence differential and the Macaulay fixed-part system. The generic ranks over $\mathbb Q$ are at least those witnessed by the minors. The incidence dimension bounds give the opposite bound for incidence tangent ranks. The class $\delta_D$ is nonzero by its square and is constant along the incidence family, so the fixed-part bound is exact. The Hodge tangent rank is the incidence codimension. The holomorphic implicit function theorem then identifies the Hodge germ with the incidence germ at a general point. More generally, outside a countable union of proper analytic Hodge loci in local flat charts, each rational Hodge class is flat of Hodge type along the family and belongs to the infinitesimal fixed part. This uses the Hodge-locus principle for rational classes [3]. Thus the very general primitive Hodge space equals the span of the algebraic contact classes wherever the calculation bounds its dimension by their rank.

## 2. General planes and the contact-cubic ceiling

**Theorem 2.** For $2\le k\le6$, the general incidence germ for $k$ distinct contact planes meeting pairwise at distinct points has codimension $12k$. At a general member the joint Hodge tangent has codimension $12k$ and the primitive fixed part has dimension $k$. The primitive Hodge space of a very general member is spanned by the $k$ contact cycles. The Gram matrix is $48I_k+2J_k$ of determinant $48^{k-1}(48+2k)$. For $k\le5$ a general linear combination has Hodge tangent codimension $12k$.

Near a tuple with nonzero square roots at all pairwise intersections, the roots are chosen with compatible signs on the sheets meeting there. For the local component under consideration these choices are realized by a shared cubic at the sample point. The surface parameters have dimension $6k$. In degree six the restriction map to the union has image the tuples agreeing at the intersection points. A dimension lower bound for the kernel is $210-28k+\binom{k}{2}$, by the evaluation agreements. Part 3 verifies equality at the sample. The space of cubic tuples on the $k$ planes subject to agreement at their pairwise points has dimension $10k-\binom{k}{2}$ on general configurations, since up to five general points on each plane impose independent conditions. Consequently the incidence germ before projection to sextics is smooth of codimension $18k$ over the space of ordered tuples of planes. The image has codimension at least $12k$. Locally the single-plane tangents are the image of the fixed-plane square condition together with coordinate changes, which move any one plane freely. A finite-field witness with all $k$ Hodge differentials independent as maps to their direct sum in codimension $12k$ proves that the geometry gives their full intersection as the projected tangent. Indeed the incidence germ lies in the joint Hodge locus, each plane has no infinitesimal fiber over a sextic at the witness by the single-plane rank 12, and the incidence and Hodge bounds agree. The Part 3 witness lifts over $\mathbb Z_{(10007)}$: use the same row reduction on the restriction equations, whose maximal rank is bounded by the compatibility equations. General smooth examples also follow by Bertini for the full degree-six ideal of the union. Off the finitely many plane intersections, products of one equation from each of the other planes and an equation of the plane in question span its conormal in degree six. At the intersections the chosen cubic is nonzero.

For the intersection form, each diagonal entry is 50. The two chosen sheets meet at a single transverse point over each plane intersection since the covering is étale there. Hence the primitive pairing is $4-2=2$. The fixed-part computation and its lift give the assertion about very general members as in Theorem 1.

If several surfaces share $Q\in S_3$ in a presentation $F=Q^2+G$, their incidence tangents contain $QS_3$. For their primitive classes $P_i$ write $W_i=\operatorname{im}(R_6\xrightarrow{\cdot P_i} R_{16})$. Since $S_1S_6=S_3S_4=S_7$ under the multiplication span, Macaulay duality shows that $QS_1\subset R_4$ annihilates $\sum W_i$. If $Q\ne0$ this subspace has dimension five. The ceiling is therefore 65. The shared-cubic sample for six planes has a combination of rank 65, so the excess relative to the joint tangent codimension is exactly seven on the general shared-cubic locus. This rank ceiling is compatible with a joint map of rank 72 because the latter has six separate targets.

## 3. Smoothing, cubic factorization and scheme structure

**Theorem 3.** Work in a smooth local deformation space. Suppose that two class loci have smooth reduced germs with tangents $\ker\phi_1,\ker\phi_2$, where $\phi_i$ are the first period derivatives with common target $U$. Let a smooth joint germ of codimension $c_j$ have tangent $T_j=\ker\phi_1\cap\ker\phi_2$. Suppose the locus for the sum has a smooth reduced germ of codimension $c_s<c_j$ containing the joint germ. Set $W_i=\operatorname{im}\phi_i$, $c_i=\dim W_i$ and $k=c_j-c_s$. Then
$$
\dim(W_1\cap W_2)\ge k,\qquad
\operatorname{rank}(a\phi_1+b\phi_2)\le c_1+c_2-k.
$$
If $\dim(W_1\cap W_2)=k$ and the compatibility relations restrict independently as below, every $ab(a-b)\ne0$ has the same image $W_1+W_2$ and excess tangent dimension $e=2c_j-c_1-c_2-c_s$. In that case the projected quadratic obstruction factors as $ab(a-b)\Omega_0$ on a fixed $e$-dimensional space. If the polarization of $\Omega_0$ is injective, the completed local ring is isomorphic to
$$
\mathbb C[[x_1,\ldots,x_{185-c_j},y_1,\ldots,y_e]]/(y_1,\ldots,y_e)^2.
$$
The isomorphism uses local coordinates. The generic transverse length is $e+1$.

To prove the inequality, map the smoothing tangent modulo $T_j$ to $W_1\cap W_2$ by $\phi_1=-\phi_2$. This is injective. Under equality, write $K=W_1\cap W_2$, and write the image of the joint derivative inside $W_1\oplus W_2$ as the kernel of $d=c_1+c_2-c_j$ independent equations $\alpha_j(u)+\beta_j(v)=0$. Every equation vanishes on the antidiagonal in $K\oplus K$, hence $\alpha_j|_K=\beta_j|_K$. The independence hypothesis means that these $d$ restrictions on $K$ are independent. For the kernel of $au+bv$ put $(u,v)=(-bw,aw)$. For $a,b\ne0$ and $a\ne b$ the joint equations become $(a-b)\alpha_j(w)=0$. Thus $V_e=\bigcap\ker(\alpha_j|_K)$ has dimension $e=k-d$, and all the kernels modulo $T_j$ are represented by $aG_0(w)+bG_1(w)$ with images $(0,w)$ and $(-w,0)$, respectively. The common rank $c_j-e$ equals $\dim(W_1+W_2)$. In the applications the certificate for $a=1,b=-1$ gives this equality, which also verifies the restriction independence.

Period equations are linear in the class when written in one Hodge bundle trivialization. Their second Taylor term on $aG_0+bG_1$, projected to $U/(W_1+W_2)$, is a homogeneous binary cubic. At each of $a=0,b=0,a=b$, the indicated vector is tangent to a smooth class locus. Its second period derivative is therefore in the image of the corresponding first derivative. This proves divisibility by $ab(a-b)$ in the fixed quotient for all $w$. The second derivative defines the same obstruction on the normal quotient by $T_j$: mixed terms with the joint tangent vanish after projection, by differentiating the first derivative along the joint germ on the constant rank open.

Eliminate the equations having independent linear terms, leaving a smooth ambient germ of dimension $185-c_j+e$ in which the joint germ has ideal $I=(y_1,\ldots,y_e)$. The residual period equations vanish to order two along the joint germ on the constant rank open. Their quadratic normal classes span $I^2/\mathfrak m I^2$ by injectivity of the polarized obstruction. Nakayama gives equality of the residual ideal and $I^2$. The completed ring and transverse length follow. This argument also shows that the joint germ is the only reduced germ through the point. For a base of another dimension replace 185 by that dimension.

## 4. Five finite arithmetic certificates

A complete intersection on the positive sheet has a weighted complete intersection residue representative. With $F=Q^2+f_1g_1+f_2g_2$ we use the normalized numerator
$$
P=\det\frac{\partial(f_1,g_1,f_2,g_2,Q)}{\partial(x_0,\ldots,x_4)} .
$$
It is obtained from the weighted six-variable complete intersection determinant by expanding the last two rows for $w-Q,w+Q$. The resulting factor is a common nonzero scalar independent of the two surface degrees. The residue computation for complete intersections and its weighted extension give the identification with the $(2,2)$ graded piece of the primitive difference class [6], [7], [8], [9]. In a hyperplane, expansion in its constant derivative row gives the four-variable determinant. For a triad, differentiating the product of the two complementary factors and expanding the determinant gives pairwise cancellation of its six terms. Thus the sum of the three determinant polynomials is zero over the integers. The two factors in a liaison pair exchange the corresponding two rows.

For the first three rows of Table 2 the centered branch is $Q^2+x_0A+f_1f_2f_3$, with degrees summing to six. The smoothing class is the negative of the third class. On the fourth row use the two ideals $(x,y)$ and $(z,xL_a+yL_b)$ and write the residual sextic as $xzA+yzB+(xL_a+yL_b)C$. The minors of the matrix with rows $(x,y,0)$ and $(-L_b,L_a,z)$ give the union. Varying the matrix smooths the union to a cubic scroll. On the last row the ideals are $(x,q)$ and $(y,q)$ for a common quadric $q$, and the residual sextic is $xyA+qB$. The pair of quadrics $(xy,q)$ smooths to a complete intersection of two quadrics. In both cases varying $F$ by the same presentation gives a relative algebraic cycle specializing on the selected sheet to the sum. This identifies its Hodge condition at the centered branch. In these degenerations a general centered branch is smooth. Away from the intersection curves the conormal argument of Section 1 applies. On each smooth intersection curve, the branch can only be singular at the finitely many zeros of $Q$, and the residual derivative in the shared normal direction is nonzero at those points for general coefficients. At triple points of a triad one chooses $Q$ nonzero. In particular the two quadric sheets in the last row are oriented by $w=Q$; the same convention is used for all other rows.

| Family | $c_1,c_2,c_s$ | $c_j$ | $c_{\mathrm{gen}}$ | $e$ | Obstruction rank | Length |
|---|---:|---:|---:|---:|---:|---:|
| Hyperplane triad $(1,1,4)$ | 12, 12, 20 | 23 | 21 | 2 | 3 | 3 |
| Hyperplane triad $(1,2,3)$ | 12, 20, 23 | 29 | 26 | 3 | 6 | 4 |
| Hyperplane triad $(2,2,2)$ | 20, 20, 20 | 32 | 28 | 4 | 10 | 5 |
| Plane and quadric to scroll | 12, 20, 30 | 32 | 30 | 2 | 3 | 3 |
| Two quadrics to del Pezzo | 20, 20, 34 | 39 | 35 | 4 | 10 | 5 |

The incidence dimensions are obtained by the same restriction count as in Section 1, this time on the union. For the hyperplane rows the union is a degree-$(d_1+d_2)$ hypersurface in the chosen hyperplane, and the parameter dimension is $4+\sum_{i=1}^2(\binom{d_i+3}{3}-1)$. In the scroll case the pair parameters have dimension $6+2+2+6=16$, from the plane, the line, the second hyperplane and a quadric through the line. The union has the scroll Hilbert polynomial. For the last row the dimension is $8+5+4+4=21$, from the two hyperplanes, the common conic and the two quadric extensions. Its union has the $(2,2)$ Hilbert function. The class of the smoothing is constant on a smooth incidence image through the centered point: each smoothing parameter space is smooth near the specified presentation, and its differential has the expected rank at the witness. Part 4 verifies the ranks of the two individual Hodge maps and the equality of smoothing and joint incidence ranks with the corresponding Hodge ranks. The same comparison with geometric dimension bounds as in Section 1 gives the clean joint and smoothing germs on the appropriate open.

The primitive Gram matrices have diagonal entries $(50,50),(50,80),(80,80),(50,80),(80,80)$ and off-diagonal entries $-10,-20,-40,-8,-16$, respectively. This follows by polarization using the square of the sum, which is the square of the smoothing class. The determinants are $2400,3600,4800,3936,6144$. In particular both classes are independent. The degree-ten joint fixed-part bound of two gives the rational Hodge conjecture on the very general members of all five joint strata.

### Griffiths reduction of the moving residue

Use the anti-invariant residue model on the double cover with forms $P\Omega/F^{5/2}$ and $Q_0\Omega/F^{3/2}$ on the base, where $\Omega$ is the homogeneous volume form and the half-powers denote the sign local system. In cohomology they may be realized using rational forms with integral powers and the coordinate $w$. The filtered comparison identifies the first form with the indicated top graded numerator and the second with $F^3$ in degree four. Consequently the algebraic difference class, with a common normalization for a fixed fiber, has a unique correction $Q_0\in S_4$ for this choice of $P$. The calculation below needs its existence over $\mathbb C$. Full rank of an algebraically defined linear system will provide its rational and local integral realization.

For $F_t=F+tG+t^2H$, take $GP=\sum_i A_i\partial_iF$ and put $D=\sum_i\partial_i A_i$. Consider a curve on which the class stays in $F^2$. Its moving representative can use $P_t=P+tP'+\cdots$ and $Q_t=Q_0+tQ'+\cdots$ with numerators of degrees 10 and 4. Compare its expansion in the de Rham cohomology of the centered parameter using the Gauss–Manin connection. At order one, the derivative of the pole-$5/2$ term reduces to $(P'-D)\Omega/F^{5/2}$, while the derivative of the pole-$3/2$ term contributes $-\tfrac32 GQ_0\Omega/F^{5/2}$. Flatness gives $P'=D+\tfrac32 GQ_0$ modulo $J_{10}$. At order two, project onto $R_{16}$. The terms from the pole $5/2$ are
$$
-\tfrac52(HP+GP')+\tfrac54\,\operatorname{div}(GA),
$$
because $G^2P=\sum_i GA_i\partial_iF$ and the pole-$9/2$ term reduces once using the factor $7/2$. The pole-$3/2$ term contributes $\tfrac{15}{8}G^2Q_0$. Terms with $Q'$ and with higher Taylor coefficients of $P_t,Q_t$ have higher filtration. Substituting $P'$ and expanding $\operatorname{div}(GA)=GD+\sum_i A_i\partial_iG$ gives $-\tfrac52HP-\tfrac54 GD+\tfrac54\sum_i A_i\partial_iG-\tfrac{15}{8}G^2Q_0$. Multiplying by $-4/5$ gives the necessary relation
$$
2HP+G D-\sum_i A_i\partial_iG+\tfrac32G^2Q_0=0\quad\text{in }R_{16}.
$$
For a tangent to the Hodge locus the quadratic obstruction is the term independent of $H$ in the cokernel of its first derivative. This computation includes the moving numerator $P'$. Different choices of lifts of $GP$ give the same projected expression: a Koszul relation $A_i=\sum_j B_{ij}\partial_jF$, $B_{ij}=-B_{ji}$, has both divergence and contraction with $\nabla G$ zero in the corresponding Jacobian quotients.

For each initial sheet, four arcs are obtained by varying $Q,f_i,g_i$ linearly in the same complete intersection presentation. Their $G,H$ are the first two Taylor coefficients of the branch equation. They give 280 equations for the 70 coefficients of $Q_0$. The modular replay verifies rank 70 and a zero right side modulo the working prime. The branch and all input polynomials are defined by bounded integer coefficients. Smoothness at the working prime is certified by prolonging the degree-16 annihilator of $J$ through degree 21 and checking that it vanishes there. Hence the relative Jacobian quotients used here are free with the indicated dimensions over $\mathbb Z_{(p)}$. The non-Koszul columns and the quotient coordinates from their elimination give lifts over $\mathbb Z_{(p)}$. The certified full-rank subsystem has unit determinant after selecting rows. Existence of a complex solution from the geometric arcs implies that the integral solution of the subsystem solves every equation, proving $Q_0\equiv0\bmod p$. For Family 1 the replay also differentiates the determinant itself and, using $Q_0\equiv0\bmod p$, checks that $P'-D$ is in $J_{10}$ modulo $p$. The second divergence vanishes modulo the prime on all four arcs.

In each row the verifier takes a complement of the kernel of the joint derivative, computes the tangent quotient at $a=1,b=-1$, and solves explicitly for $G_0,G_1$. It lifts the three coefficients of $(aG_0+bG_1)(aP_1+bP_2)$ separately to the Jacobian ideal. It checks the cubic coefficient identity in the common cokernel on each basis vector and on the sum of each pair of basis vectors. These evaluations determine a quadratic form in odd characteristic. The smoothing control uses the cokernel for the sum itself. The rank of the common image over characteristic zero is bounded by the smoothing inequality, and the first-order rank witnesses then give equality. The kernels, images and quotients of the fixed-rank maps used for the obstruction therefore have bases over the local integers that reduce to bases over the residue field. The obstruction matrix reduces to the matrix computed with $Q_0=0$. Its full column rank modulo $p$ lifts to characteristic zero. Theorem 3 gives the lengths in Table 2 for every rational $a,b$ with $ab(a-b)\ne0$. The first row is also replayed over 1013 on the same integer branch.

For comparison, on the double cover of branch degree $2m$, the fixed-plane condition has codimension $\binom{2m+2}{2}-\binom{m+2}{2}$ before subtracting the plane parameter dimension six. For a quadric in a hyperplane the Hilbert function is $(n+1)^2$, and the surface parameters have dimension $4+9=13$. The union of two planes meeting along a line has the same Hilbert function, with $4+3+3=10$ surface parameters. This gives the incidence counts $c_s=3m^2+2m-13$ and $c_j=3m^2+2m-10$. Under the tangent hypotheses of Theorem 3 these counts give the lower bound $5-m$ for excess, positive for $m=3,4$ among $m\ge3$. At larger $m$ the inequality gives no positive bound.

## References

[1] P. A. Griffiths, On the periods of certain rational integrals, I and II, *Annals of Mathematics* 90 (1969), 460–541. https://doi.org/10.2307/1970746 and https://doi.org/10.2307/1970747

[2] J. Carlson and P. Griffiths, Infinitesimal variations of Hodge structure and the global Torelli problem, in *Journées de Géométrie Algébrique d’Angers, Juillet 1979*, Sijthoff & Noordhoff (1980), 51–76.

[3] C. Voisin, *Hodge Theory and Complex Algebraic Geometry II*, Cambridge Studies in Advanced Mathematics 77, Cambridge University Press (2003).

[4] W. Fulton, *Intersection Theory*, 2nd ed., Springer (1998). https://doi.org/10.1007/978-1-4612-1700-8

[5] C. Okonek, Moduli reflexiver Garben und Flächen von kleinem Grad in $\mathbb P^4$, *Mathematische Zeitschrift* 184 (1983), 549–572.

[6] H. Movasati and R. Villaflor Loyola, Periods of linear algebraic cycles, *Pure and Applied Mathematics Quarterly* 14 (2018), 563–577. https://arxiv.org/abs/1705.00084

[7] R. Villaflor Loyola, Periods of complete intersection algebraic cycles, *Manuscripta Mathematica* 167 (2022), 765–792. https://arxiv.org/abs/1812.03964

[8] J. Duque Franco and R. Villaflor Loyola, On fake linear cycles inside Fermat varieties, *Algebra & Number Theory* 17 (2023), 1847–1865. https://arxiv.org/abs/2112.14818

[9] R. Villaflor Loyola, Toric differential forms and periods of complete intersections, *Journal of Algebra* 643 (2024), 86–118. https://arxiv.org/abs/2306.12931

[10] V. Di Gennaro and D. Franco, Monodromy of a family of hypersurfaces, *Annales Scientifiques de l'École Normale Supérieure* (4) 42 (2009), 517–529, https://arxiv.org/abs/0803.1627

[11] *Universal Calabi–Yau Fourfold Purity, Jet-Surjectivity Equivalence, Horrocks–Mumford Single-Surface Embedded Components, and Associated Primes of Non-Reduced Hodge Loci*, community paper hodge_conjecture_280, version 1 (2026).
