# Hodge Loci on Smooth Intersections of Four Quadrics

## 1. Scope, related work, and novelty

Let $X$ be a smooth complete intersection of four quadrics in $\mathbb P^8$. We compute the local Hodge loci of fifteen types of smooth irreducible surfaces in $X$, of collections of rank-six quadric rulings and disjoint planes, and of eight pairs of surfaces with a smoothing of their union. The single-surface calculations give the rational Hodge conjecture on very general members of the marked incidence loci. For the pairs we compute the transverse length of the Hodge scheme for a general linear combination of the two classes. The lengths are two and three, including at joint codimension eight.

Griffiths's residue calculus [1] and the infinitesimal period map of Carlson and Griffiths [2] give the first and second derivatives used here. For complete intersections we use the Cayley presentation of the residue groups and their pairings as in Konno [3], Dimca [4], and Villaflor Loyola [10]. We use the Hodge locus locally as the zero scheme of the flat class modulo the Hodge filtration, in the sense of [5].

Di Gennaro and Franco [11] prove a monodromy theorem for hypersurfaces of degree $d\geq\delta+1$ containing a subscheme whose ideal sheaf is generated in degree $\delta$. For the quadrics considered here, $d=2$. Among the fifteen surface types, only the plane has $\delta=1$. Each of the other fourteen has $\delta=2$, so $2<\delta+1=3$ in those rows. Their hypersurface monodromy theorem gives neither the local Hodge-locus codimensions nor the local scheme structures computed here.

Community paper hodge_conjecture_280 [12] treats non-reduced loci in the critical $\Delta=0$ Calabi–Yau or hypersurface regime. The fourfold here has Fano index one, $h^{4,0}=0$, and non-reduced loci well below the bound $h^{3,1}=27$. Community papers hodge_conjecture_298 [13] and hodge_conjecture_313 [14] study diagonal and block-diagonal intersections of quadrics with finite sign symmetries. The incidence calculations here take place in the full 84-dimensional moduli space. Quadric rulings enter as cycle constructions, in the setting of the geometry of quadric fibrations [9].

## 2. Cohomology and the two multiplication maps

Write $S=\mathbb C[y_0,\ldots,y_3,x_0,\ldots,x_8]$ with the $y$-degree first. Set $W=\sum_a y_aQ_a$ and $R=S/J$, where $J=(Q_a,\partial_{x_i}W)$. A Jacobian singularity of $X$ gives a point of $\mathbb P^3\times\mathbb P^8$ at which all these generators vanish, by taking a nonzero linear dependence of the gradients. Conversely such a point gives a singularity of $X$.

Adjunction gives $-K_X=h$ and $c(T_X)=(1+h)^9/(1+2h)^4=1+h+4h^2-4h^3+14h^4$. Since $\int_X h^4=16$, the Euler characteristic is 224. Lefschetz and Poincaré duality give $b_4=220$. The Cayley residues identify $H^{3,1}$, $H^{2,2}_{\rm prim}$ and $H^{1,3}$ with $R_{1,1}$, $R_{2,3}$ and $R_{3,5}$, respectively. Here $\dim R_{1,1}=36-9=27$ and $\dim R_{2,3}=220-2\cdot27-1=165$. The tangent to the local deformation space is $R_{1,2}$ of dimension $180-96=84$. The 96 directions arise from changing coordinates and the basis of quadrics, with their scalar redundancy. Equivalently, one can use a local slice to the projective action on $\operatorname{Gr}(4,45)$. The relevant residue pairings are complementary in bidegree $(4,6)$.

If $T\subset S_{1,2}$ is a lifted tangent space, its fixed part is
$$
\left(S_{2,3}/(J_{2,3}+T\,S_{1,1})\right)^*.
$$
Indeed the polarization pairs the period derivative with $u\in H^{3,1}$ by the residue product $vu$ for $v$ a tangent vector. A functional $\lambda$ on $R_{2,3}$ has tangent equation $\lambda(vu)=0$ for every $u\in S_{1,1}$. This is a $36\times180$ matrix before quotienting. Equivalently a primal class $P\in R_{2,3}$ has period derivative $v\mapsto vP\in R_{3,5}$. This is the map used for the second derivatives.

For a smooth surface of degree $d$ in $X$, the normal bundle sequence gives $c_2(N_{S/X})=4h^2+hK_S+K_S^2-c_2(T_S)$. Self-intersection [6] yields
$$
S^2=4d+hK_S+K_S^2-\chi(S),\qquad
\widetilde\delta_S=[S]-\frac d{16}h^2,\qquad
16\widetilde\delta_S^2=16S^2-d^2.
$$
The normalized Gram forms below use $16$ times the primitive intersection pairing, except where the unscaled pairing is specified.

## 3. Fifteen smooth surface incidences

The table gives the degree, square, normalized primitive square, and Hodge codimension $c$. The local dimension is $84-c$. In each row the geometric incidence tangent has codimension $c$, the fixed space has dimension one, and its nonzero generator has derivative rank $c$.

| Surface | Span | $d$ | $S^2$ | $16\widetilde\delta^2$ | $c$ |
|---|---:|---:|---:|---:|---:|
| Rank-six ruling K3 $S_{2,2,2}$ | 5 | 8 | 8 | 64 | 3 |
| Plane | 2 | 1 | 7 | 111 | 6 |
| Quartic del Pezzo | 4 | 4 | 8 | 112 | 6 |
| Smooth quadric | 3 | 2 | 8 | 124 | 7 |
| Scroll $S_{1,2}$ | 4 | 3 | 11 | 167 | 10 |
| Quintic del Pezzo | 5 | 5 | 13 | 183 | 11 |
| Scroll $S_{2,2}$ | 5 | 4 | 14 | 208 | 13 |
| Veronese surface | 5 | 4 | 16 | 240 | 15 |
| Scroll $S_{2,3}$ | 6 | 5 | 17 | 247 | 16 |
| Sextic del Pezzo | 6 | 6 | 18 | 252 | 16 |
| Scroll $S_{3,3}$ | 7 | 6 | 20 | 284 | 19 |
| Septic del Pezzo | 7 | 7 | 23 | 319 | 21 |
| Scroll $S_{3,4}$ | 8 | 7 | 23 | 319 | 22 |
| Octic del Pezzo $\mathbb P^1\times\mathbb P^1$ | 8 | 8 | 28 | 384 | 26 |
| Octic del Pezzo $\operatorname{Bl}_1\mathbb P^2$ | 8 | 8 | 28 | 384 | 26 |

The complete-intersection rows use moving linear subspaces and, where applicable, moving quadratic generators. For the K3, the corank-three symmetric stratum of a selected member of the linear system has codimension six. Moving the member gives three dimensions, and the normal derivative is restriction of the varying quadric to the vertex. The marked incidence has image codimension at most three. One may equally vary a ruling $\mathbb P^5$ and eliminate its motion modulo the coordinate action. Once the rank-six member and ruling are marked, the other three quadrics cut the K3 on the ruling. For the plane the count is $4\cdot6-\dim\operatorname{Gr}(3,9)=6$. For the quartic del Pezzo, choose a $\mathbb P^4$ and a two-dimensional subsystem of the four quadrics vanishing on it. The count is $2\cdot15-20-4=6$. The other two restrictions cut out the surface. For the smooth quadric, choose its span and its equation, giving $20+9$ parameters and $4\cdot9$ conditions. Its moving equation contributes the coupled tangent $(c_a\dot q)_a$ when the four restrictions are $c_aq$. The tangent to the rank conditions on the restrictions includes movement of the subsystem, which is already in the basis-change directions of $J_{1,2}$. Similarly the common motion of the span is already in the projective coordinate directions for each single surface.

For the final eleven rows, the respective pairs $(\dim\operatorname{Hilb},h_S(2))$ are
$$
(38,12),(53,16),(47,15),(45,15),(56,18),(60,19),(65,21),(67,22),
(74,24),(74,25),(74,25).
$$
For a surface spanning $\mathbb P^n$, use $(n+1)(9-(n+1))+(n+1)^2-1-\dim\operatorname{Aut}(S,H)$. The balanced scrolls on $\mathbb F_0$ and the scrolls on $\mathbb F_1$ have automorphism dimension six. Their degree-two dimension is $3(a+b+1)$ by summing the three summands of $\operatorname{Sym}^2(\mathcal O(a)\oplus\mathcal O(b))$. The polarized Veronese has automorphism dimension eight and $h(2)=15$. For del Pezzo degrees five to eight the automorphism dimensions are $0,2,4,6,6$, from the stabilizers of the blown-up frame, triple, pair and point, or the product automorphism group. The embeddings are rigid in these rows. Kodaira vanishing and Riemann–Roch give $h(-2K)=3d+1$. The projective surface models are standard small-degree embeddings [8]. The quintic del Pezzo has the codimension-three Pfaffian presentation of [7]. The coherent cohomology and intersection invariants also follow from the scroll, blowup, or complete-intersection descriptions. The incidence bound in every rigid row is $4h_S(2)-\dim\operatorname{Hilb}=c$.

To compute the tangents for the rigid rows, take quadrics from the kernel of quadratic evaluation on the parametrized surface and add $J_{1,2}$ to the directions in that kernel. The known $h_S(2)$ certifies that the finite evaluation spans all independent restrictions. The geometric parameter spaces give the opposing dimension bounds. For the complete-intersection rows, the differentials of the explicit incidence parameterizations have the computed ranks. The image of each incidence consists of Hodge points. The simultaneous bounds on its dimension and on the dimension of the Hodge tangent force the Hodge germ to be smooth and reduced at a general point. The upper bound of one on the infinitesimal fixed space and the nonzero primitive square give exactly one fixed primitive line. A very general member has only this primitive rational Hodge line: a further rational Hodge class at very general points would be flat and Hodge on an open subset, contradicting the fixed-space bound. The other even degrees are generated by the hyperplane class, by Lefschetz and duality. This proves the rational Hodge conjecture in all degrees on the asserted very general loci. The septic scroll and septic del Pezzo have identical $(d,S^2,16\widetilde\delta^2)=(7,23,319)$ and codimensions 22 and 21. Both octic types have codimension $26=h^{3,1}-1$.

## 4. Collections of classes and subsystem bounds

For $k=1,\ldots,7$, mark $k$ rank-six quadrics at general points of the parameter $\mathbb P^3$. With their vertices fixed, each incidence imposes 24 linear conditions on the ordered quadrics, namely that the corresponding symmetric matrix kill the three vertex vectors. A marked point and a vertex have dimensions three and 18. On the rank-six open set the tangent equations are the six restrictions of the infinitesimal quadric to the symmetric square of its vertex, modulo the three restrictions from moving the marked point. The independent constraints and computed joint ranks give codimension $3k$ and fixed dimension $k$. The joint Hodge germ is smooth and reduced by the incidence and tangent comparison. The individual period images give generic combination rank $3k$. The replay includes two rank-six quadrics with vertices meeting at a point or along a line, each with joint rank six and fixed dimension two.

Two general rulings $L_i,L_j\cong\mathbb P^5$ meet in a $\mathbb P^2$. The two remaining quadrics cut four transverse points there. Thus $S_iS_j=4$ and $\widetilde\delta_i\widetilde\delta_j=4-8^2/16=0$. The diagonal entry is four, giving the unscaled Gram matrix $4I_k$ and determinant $4^k$. For $k=2,\ldots,5$ disjoint planes, the equations are 24 restrictions per plane, and moving each plane contributes 18 parameters. The joint codimension is $6k$ and the fixed dimension is $k$. The ordinary intersection of distinct planes is zero. This gives the normalized Gram matrix $112I_k-J_k$, of determinant $112^{k-1}(112-k)$. The generic combination has rank $\min(6k,27)$ by the computed lower bounds and the joint and Hodge bounds. In particular at five planes it has rank 27 and excess three. Nondegeneracy of the two Gram forms and the fixed-space bounds give the same very general rational Hodge conclusion as in Section 3.

Suppose that the surfaces persist when the last $4-r$ quadrics vary freely. Their tangents contain the respective $y_a S_2$. Since $(y_a S_1) S_{1,2}=(y_a S_2)S_{1,1}$, their period images annihilate the image $V_r$ of $\sum_{a=r}^3 y_aS_1$ in $R_{1,1}$. The intersection of this subspace of $S_{1,1}$ with $J_{1,1}$ is the image of the common kernel of the first $r$ symmetric matrices. The full derivative map has rank nine. Thus
$$
\dim V_r=9(4-r)-\dim\bigcap_{a<r}\ker M_a,
\qquad \operatorname{rank}M_\lambda\leq27-\dim V_r .
$$

| Subsystem | Common kernel dimension | Ceiling | Witnesses with $(c_j,\mathrm{IVHS},c_{\rm gen})$ |
|---|---:|---:|---|
| One rank-six quadric | 3 | 3 | One K3 $(3,1,3)$ |
| Pencil containing a rank-nine member | 0 | 9 | Three collinear rank-six quadrics $(9,3,9)$ |
| Pencil with one common node off $X$ | 1 | 10 | Two or three marked $\mathbb P^4$s $(12,2,10)$ and $(24,40,10)$ |
| Net with zero common kernel | 0 | 18 | Two or three disjoint $\mathbb P^3$s $(14,2,14)$ and $(21,3,18)$ |

In the nonsingular-member pencil the determinant has degree nine and a rank-six member has multiplicity at least three, bounding the number by three. In the nodal pencil, the marked $\mathbb P^4$s meet at the common point off $X$, so their quartic del Pezzo sections on $X$ are disjoint. In the net, the two or three marked $\mathbb P^3$s are disjoint and cut quadric surfaces by the fourth quadric. For the pencil and net calculations one writes $Q_a=\sum_i L_i A_{ai}$ for the quadrics in the chosen subsystem. The tangent includes the free changes of $A_{ai}$, the motion $\sum_i\dot L_i A_{ai}$, and subsystem changes by the remaining quadrics. Intersect the individual incidence tangents before computing the fixed part and the combination ranks. In the three-$\mathbb P^4$ computation the 40-dimensional space is the infinitesimal fixed space of those tangents. The bound ten uses the entire infinitesimal fixed space. This calculation alone gives no rank-40 assertion about the rational Hodge classes of that stratum.

## 5. Second-order period equations and exact elimination

Let $W_t=W+tV+t^2U+O(t^3)$ and use the normalized form $5!P_t\Omega/W_t^6+4!B_t\Omega/W_t^5$. The pole filtration for the Cayley hypersurface corresponds to the shifted Hodge filtration on $X$. The first derivative requires $VP_0\in J_{3,5}$. Write
$$
VP_0=\sum_a A_aQ_a+\sum_i C_i\partial_{x_i}W,qquad
D=\sum_a\partial_{y_a} A_a+\sum_i\partial_{x_i}C_i .
$$
Pole reduction [1] replaces a sum of Jacobian numerators at pole seven by its divergence at pole six, with factor $1/6$. The first-order pole-six equality then reads $P_1\equiv D+VB_0\pmod{J_{2,3}}$. At order two, expansion of the higher pole contributes $21V^2P_0/W^8$ before normalization. One reduction sends its numerator to $3(VD+\sum A_a\partial_{y_a}V+\sum C_i\partial_{x_i}V)$ at pole seven. The $-6VP_1$ term and the lower-pole expansion give, after projection and a common nonzero factor, the equation
$$
2UP_0+VD-\sum_a A_a\partial_{y_a}V-\sum_i C_i\partial_{x_i}V+V^2 B_0=0
\quad\text{in }R_{3,5}.
$$
Equivalently one can derive it by differentiating the first-order reduction with respect to $t$, using the changing gradient of $W_t$. If two lifts of $VP_0$ differ by a Jacobian syzygy $E$, the difference in the projected expression is the divergence of $VE$ minus $2E\cdot\nabla V$. The residue reduction identity for a Jacobian syzygy gives zero divergence class at the next lower pole. Apply it to $E$ and $VE$ to see that both divergence terms and $E\cdot\nabla V$ vanish in the corresponding quotients. The verifier uses a fixed linear lift by unit pivots.

The exact solve uses the invertible symmetric matrix $M_0$ of the first quadric. Set $A^{(a)}=M_0^{-1}M_a$ for $a=1,2,3$. The equation
$$
y_0x_i=\tfrac12\sum_j(M_0^{-1})_{ij}\partial_{x_j}W-\sum_{a>0}y_a(A^{(a)}x)_i
$$
eliminates all $y_0$ terms in bidegree $(3,5)$, taking 25,740 monomials to 12,870. Quotienting each of the ten surviving $y$-blocks by $(Q_0,Q_1,Q_2,Q_3)_5$ takes the $x$-dimension from 1,287 to 681. The latter rank is 606, also given by $4\cdot165-6\cdot9$. The ambiguity between eliminating $y_0x_i$ and $y_0x_j$ gives the 36 Koszul polynomials
$$
K_{ij}=\sum_{a>0} y_a\big(x_j(A^{(a)}x)_i-x_i(A^{(a)}x)_j\big).
$$
They belong to $J$, by the displayed elimination identity. Multiplying by $S_2(y_1,y_2,y_3)S_3(x)$ and projecting gives a rank-6783 minor in 6810 coordinates in every family. The cokernel is 27. For each solve, reverse the eliminations, recover coefficients of the Koszul polynomials from the chosen columns and lift the residual in each block through the four quadrics. The final check recomputes the original Jacobian expression with integer coefficients modulo $p$ on all 25,740 coordinates.

For smoothness, view the 27 computed functionals as a superset of the dual of $R_{3,5}$. Prolong in $x$. A candidate next-degree functional is specified by its nine slices $x_i\cdot f$ in the preceding space. Equate the two evaluations on each overlapping monomial $x_ix_jm$. If the resulting space is zero, evaluation at a projective zero of $J$ is impossible, since some $y_a^3x_i^d$ would evaluate nontrivially. The verifier performs this check separately on all eight second-order fourfolds and on the second reduction of Family 1. Smoothness of the integer lifts follows by properness. The characteristic-zero residue dimension then gives the other rank bound for the quotient calculation. Unit pivots give compatible quotient and lift operations over $\mathbb Z_{(p)}$.

## 6. The eight families and their lengths

In the table $c_1,c_2$ are the two individual ranks, $c_s$ is the rank of the smoothing class, $c_j$ the joint codimension, and $c_g$ the generic combination rank. Write $e=c_j-c_g$. The last column gives the intersection of the two components in the fourfold.

| Family | Components and smoothing | $(c_1,c_2,c_s)$ | $c_j$ | $c_g$ | $e$ | Length | $S_1S_2$ |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | Two quartic del Pezzos along an elliptic quartic, to a K3 | $(6,6,3)$ | 8 | 7 | 1 | 2 | $-4$ |
| 2 | Two planes along a line, to a quadric | $(6,6,7)$ | 10 | 9 | 1 | 2 | $-3$ |
| 3 | Two quadrics along a conic, to a quartic del Pezzo | $(7,7,6)$ | 11 | 9 | 2 | 3 | $-4$ |
| 4 | A plane and quadric along a line, to $S_{1,2}$ | $(6,7,10)$ | 12 | 11 | 1 | 2 | $-2$ |
| 5 | A quartic del Pezzo and plane along a line, to a quintic del Pezzo | $(6,6,11)$ | 12 | 11 | 1 | 2 | $-1$ |
| 6 | Two quadrics along a line, to $S_{2,2}$ | $(7,7,13)$ | 14 | 13 | 1 | 2 | $-1$ |
| 7 | $S_{1,2}$ and a quadric along a conic, to a quintic del Pezzo | $(10,7,11)$ | 15 | 13 | 2 | 3 | $-3$ |
| 8 | A plane and $S_{1,2}$ along a ruling line, to $S_{2,2}$ | $(6,10,13)$ | 15 | 14 | 1 | 2 | $-2$ |

For Families 1–3 the two components lie in hyperplanes of a common span of dimensions 5, 3 and 4. On the span, the product of the two hyperplane equations is one generator of the union ideal. Replace the product by a general quadric. The other generators of the union stay fixed. For Family 4 deform the top right entry of
$\left(\begin{smallmatrix}x_4&x_5&0\\-L_b&L_a&x_6\end{smallmatrix}\right)$.
At zero its minors define the plane and the quadric. For Family 5 use the skew matrix with upper-triangle entries
$$
(x_3,a_0,a_1,a_2;\ -t b_0,-t b_1,-t b_2;\ x_6,-x_5;\ x_4).
$$
Use $b\cdot(x_4,x_5,x_6)$ in place of its multiple by $t$. The remaining generators are $a\cdot(x_4,x_5,x_6)$ and the three entries of $x_3(x_4,x_5,x_6)+t(a\times b)$. At zero these give the special union of the quartic del Pezzo and the plane. In Family 7 the upper triangle entries in row order are
$$
(x_3,x_6,x_7,t\ell_0;\ x_7,x_8,t\ell_1;\ -L_c,x_4;\ x_5).
$$
Deleting rows and columns gives, at zero, the two scroll minors, $x_3x_5$, $x_3x_4$, and $x_6x_8-x_7^2+x_3L_c$ up to signs. The component in $x_3=0$ is the cubic scroll and the component in $x_4=x_5=0$ is the quadric.

For Family 6 use the minors of the matrix with rows $(x_3,x_4,t x_7,t x_8)$ and $(t x_7,t x_8,x_5,x_6)$. Divide the first and last minors by $t$, and use $s=t^2$ in the four cross minors. For Family 8 use the rows $(x_3,x_4,x_6,x_7)$ and $(t\ell,x_5,x_7,x_8)$. The determinantal and Pfaffian constructions give the indicated special unions scheme-theoretically by intersecting the two component ideals, as is seen by reducing modulo the linear span ideals. They have the Hilbert polynomials of the smooth models, by the union exact sequence and the Hilbert polynomials of the intersection curves. The minors or Pfaffians have the expected codimensions for nonzero parameter and give the respective smooth scroll or del Pezzo on the open set of smooth models. In Families 5 and 6 the divided generators define the flat extensions, since they have the claimed special fibers and the special and generic Hilbert polynomials agree. For Family 6 the smooth model at $s\ne0$ is the balanced scroll by rescaling the variables and permuting columns. In Family 8 linear changes of coordinates on the span and the two rows exhibit the general smooth $2\times4$ determinantal section, giving a balanced scroll. Every generator of degree two enters the containing fourfold quadrics by a linear combination, so varying the generators gives an arc in the incidence of the smoothing. The component arcs in the replay vary the defining linear forms, component generators and their coefficients, keeping terms through degree two.

Here are the joint incidence dimension bounds. For Family 1 the span and two hyperplanes have $18+10$ parameters. The restriction of the four quadrics to the span has image dimension three containing the prescribed product line. These conditions have codimension $18+18=36$. For Family 2 the corresponding counts are $20+6$ and $4(10-1)=36$. For Family 3 they are $20+8$ and $(4-2)(15-2)+(15-2)=39$. For Families 4–8 the dimensions for the marked union and the numbers of independent quadric restrictions per equation are
$$
(36,12),(52,16),(46,15),(49,16),(45,15).
$$
For Family 4, choose the span, the hyperplane of the quadric, the plane and a quadric through the intersection line, giving $20+4+6+6$. For Family 5 the choices are a span, a hyperplane, a plane, and a pencil of quadrics through the line, giving $18+5+9+20$. For Family 6 they are a span, two 3-planes, and two quadrics through their common line, giving $18+8+8+6+6$. For Family 7 the span, scroll span and scroll contribute $18+5+18$, the conic moves in dimension two, and the 3-plane and quadric through it contribute two and four. For Family 8 the same span and scroll choices contribute $18+5+18$, with one parameter for a ruling and three for a plane containing it. The numbers of restrictions follow from $h_{S_1}(2)+h_{S_2}(2)-h_C(2)$ using surjectivity of the restrictions to the line or conic. Choices are taken on the open sets where the marked surfaces and curves are smooth and meet cleanly along the curve.

The joint configurations are smooth parameter spaces on the indicated open sets, and the containing quadrics form constant-rank linear incidences over them. The verifier checks the differential of each individual incidence on the pair by spanning its image with geometric tangent samples. Each image has the expected codimension $4h_S(2)-\dim\operatorname{Hilb}$ in the ordered quadric space, with the complete-intersection Hilbert dimensions including the moving equations. Thus the differential of each projection to ordered quadrics has zero kernel. A tangent vector to a fiber of the joint incidence would give a vector in both individual kernels. The additional spans and common curve are determined by the two surfaces, so the joint projection is immersive there. Its image has the dimension given by the configuration counts. The individual and smoothing incidence dimensions and the joint dimension give the opposing bounds to the Hodge tangent ranks. They establish smooth reduced germs of the individual classes, the sum, and the two classes jointly at general points of the joint incidence.

For the intersection computation, a clean common curve $C$ contributes the excess line Euler class [6]. Its degree is $hC+2g(C)-2-C^2_{S_1}-C^2_{S_2}$. The self-intersections of $C$ on the components are $(4,4),(1,1),(2,2),(1,0),(-1,1),(0,0),(1,2),(1,0)$ in the table order. The normalized Gram determinants are $6144,9920,10752,12608,12032,14976,17792,17312$. In particular the two classes are independent.

To recover the normalized residues, solve for the unique primal line annihilated by sampled geometric component tangents. The geometric class exists in characteristic zero. The unit minors bounding the dimension by one give a normalized lift of this line over $\mathbb Z_{(p)}$. Fix the relative scale using a smoothing tangent, which is annihilated by the sum and has a nonzero individual period derivative. With $P_0$ fixed, four geometric arcs give 108 scalar equations for $B_0$. The system has rank 27 and its augmentation has the same rank in each modular computation. The geometric flat cycle provides consistency over characteristic zero. Since the equations factor through $R_{1,1}$ and a 27-minor is a unit, the solution there is unique and integral at $p$. This explains the use of the lower-pole term even when it is nonzero.

Let $M_1,M_2$ be the residue derivatives, $W_i=\operatorname{im} M_i$, $C=\operatorname{im}(M_1+M_2)$ and $w=\dim(W_1+W_2)$. The axis image $A_i=M_i(\ker M_{3-i})$ lies in $C\cap W_i$ and has dimension $c_j-c_{3-i}$. Since $C+W_i=W_1+W_2$, this gives $w\le c_1+c_2+c_s-c_j$. The modular rank of the difference attains this upper bound in every row, so $c_g=w$ and $e=2c_j-c_1-c_2-c_s$. Equality gives $A_i=C\cap W_i$ and $A_1+A_2=C$. For $ab(a-b)\ne0$, the image of $aM_1+bM_2$ contains both axis images and projects surjectively to $(W_1+W_2)/C$, since it agrees with $(a-b)M_1$ there. Its cokernel is therefore the quotient by $W_1+W_2$. The space over the joint tangent for $(a,b)=(1,-1)$ yields vectors with $M_1v=M_2v=w$. Choose $G_0,G_1$ having stacked images $(0,w)$ and $(-w,0)$, respectively. Then $aG_0+bG_1$ is tangent to $aP_1+bP_2$. In the quotient by $W_1+W_2$ the second-order expression is quadratic in this vector and linear in the class and its lower-pole term, hence a binary cubic. At $a=0$, $b=0$ and $a=b$ it vanishes by the smooth component and smoothing germs. Therefore it factors as $ab(a-b)\Omega_0$. Quadratic polarization on the $e$ excess directions gives rank $\binom{e+1}{2}$ in every case. The modular minors certify this lower bound in characteristic zero. All three zero evaluations and the residuals at two further mixed combinations are checked in the replay.

For a general mixed combination, eliminate $c_g$ independent local equations by the implicit function theorem. The joint germ is smooth of codimension $e$ in the resulting slice. Its ideal $I$ contains the remaining period equations, and these equations lie in $I^2$ because their first normal derivatives vanish along the open joint germ of constant rank. Surjectivity of the transverse quadratic terms onto $I^2/I^3$ shows by Nakayama that they generate $I^2$. The transverse algebra has basis $1$ and the $e$ first-order coordinates. Its length is $e+1$, giving six length-two and two length-three cases.

## 7. Reproduction

The supplement uses Python and NumPy. It constructs the monomial bases, runs the first-order certificates over $\mathbb F_{10007}$, and runs all eight second-order families over $\mathbb F_{1009}$. Family 1 is reduced from the same integer quadrics over $\mathbb F_{1013}$. The replay checks smoothness by prolongation and the residual of every Jacobian lift on the full coefficient vector. The finite-field calculations certify nonzero minors and exact finite-field equations. The upper bounds and vanishings lifted to characteristic zero use the geometric incidences, the residue dimensions, and the polynomial identities above.

## References

[1] P. A. Griffiths, On the periods of certain rational integrals: I, II, *Annals of Mathematics* 90 (1969), 460–541.
[2] J. Carlson and P. Griffiths, Infinitesimal variations of Hodge structure and the global Torelli problem, in *Proceedings of the Journées de Géométrie Algébrique d'Angers, 1979*, Sijthoff & Noordhoff (1980), 51–76.
[3] K. Konno, On the variational Torelli problem for complete intersections, *Compositio Mathematica* 78 (1991), 271–296.
[4] A. Dimca, Residues and cohomology of complete intersections, *Duke Mathematical Journal* 78 (1995), 89–100.
[5] C. Voisin, *Hodge Theory and Complex Algebraic Geometry II*, Cambridge Studies in Advanced Mathematics 77, Cambridge University Press (2003).
[6] W. Fulton, *Intersection Theory*, 2nd ed., Springer (1998).
[7] D. A. Buchsbaum and D. Eisenbud, Algebra structures for finite free resolutions, and some structure theorems for ideals of codimension 3, *American Journal of Mathematics* 99 (1977), 447–485.
[8] P. Ionescu, Embedded projective varieties of small invariants, in *Lecture Notes in Mathematics* 1056, Springer (1984), 142–186.
[9] A. Kuznetsov, Derived categories of quadric fibrations and intersections of quadrics, *Advances in Mathematics* 218 (2008), 1340–1369, arXiv:math/0510670.
[10] R. Villaflor Loyola, Toric differential forms and periods of complete intersections, *Journal of Algebra* 643 (2024), 86–118, arXiv:2306.12931.
[11] V. Di Gennaro and D. Franco, Monodromy of a family of hypersurfaces, *Annales Scientifiques de l'École Normale Supérieure* (4) 42 (2009), 517–529, arXiv:0803.1627.
[12] *Universal Calabi–Yau Fourfold Purity, Jet-Surjectivity Equivalence, Horrocks–Mumford Single-Surface Embedded Components, and Associated Primes of Non-Reduced Hodge Loci*, community paper hodge_conjecture_280, version 1 (2026).
[13] *Diagonal intersections of quadrics in dimension four: planes, hyperelliptic Jacobians, and the Hodge conjecture for a Fermat-type Calabi–Yau fourfold*, community paper hodge_conjecture_298, version 1 (2026).
[14] *Block-Diagonal Quadric-Ruling Surface Domination, All-Member Rational and Generalized Hodge Conjectures, and $\mathrm{CH}_0 \cong \mathbb{Z}$ for Even-Dimensional Complete Intersections of Quadrics*, community paper hodge_conjecture_313, version 1 (2026).

