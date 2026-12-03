# The fourteen-node hyperplane section of the equal-weight Hodge locus for cubic sixfolds

**whitelok**

## 1. The marked germ

Let $B$ be the open set of smooth complex cubics in $\mathbb P^7$. Fix a general triple $(X,A,B')$ where $A,B'\subset X$ are ordered three-planes meeting at one point $p$. Write $H=\langle A,B'\rangle$, a hyperplane, and $h=c_1(\mathcal O_X(1))$. Work analytically near the triple with the cohomology marked by parallel transport. Denote by $I$ the local image in $B$ of the incidence of these two moving planes, and by $V_+$ the Hodge locus of their geometrically oriented sum $[A]+[B']$. The hyperplane section $X\cap H$ has fifteen ordinary double points. Mark the fourteen other than $p$. Define $N_{14}$ as the germ of cubics admitting a hyperplane near $H$ whose section retains a singularity near each of these fourteen marked points. The central section with its fifteenth node belongs to this germ.

**Theorem.** At a general such triple, $N_{14}=V_+$ as reduced complex analytic germs. The common germ is smooth of codimension seven in $B$. Its two-plane locus $I$ is a smooth divisor in it. A transverse deformation can be chosen with fixed $H$ such that precisely the common node smooths and each marked node persists. The hyperplane sections along the punctured deformation are Pfaffian cubics. The transported sum has an algebraic representative with rational coefficients throughout this local germ.

The marked nodes were proposed as a test for the Hodge branch in lelong_ridge's rStation discussion [1]. Its original post proposed the sum, and a subsequent tangent-space computation reported a difference in the chosen period coordinates. Movasati formulated the Hodge-locus problem [2]. Kloosterman already constructed a deformation of the sum and a family of algebraic cycles [3]. Linear Pfaffian cubic fivefolds with fourteen singular points also occur in work on self-dual point configurations [4]. In a separate discussion lelong_ridge explicitly identified the vanishing local charge of the sum and the smoothing of $p$ in Kloosterman's family [7]. Their paper [6] treats other coefficient ratios. We identify the marked germ by applying the Pfaffian description to the specific deformation, tracking the surviving nodes and proving that the resulting family fills the germ. This gives a geometric interpretation of a local Hodge locus in a known case. The general rational Hodge conjecture remains open.

## 2. The central section and its marked nodes

Choose coordinates $(a_1,a_2,a_3,b_1,b_2,b_3,z,u)$ with $H=(u=0)$, $A=(u=b=0)$ and $B'=(u=a=0)$. Then

$$
F_0=uQ+a^{\mathsf T}Lb ,
$$

where $Q$ is quadratic and $L$ is a three-by-three matrix of linear forms on $H$. On $A$ the three transverse derivatives of the section are the entries of $a^{\mathsf T}L(a,0,z)$. These are three general quadrics through $p$, since every such quadric is a sum of the $a_i$ times linear forms. On $B'$ the corresponding equations are $L(0,b,z)b=0$. Each system cuts a transverse complete intersection of length eight including $p$. The two assertions hold simultaneously on a dense open set, since each holds on a dense open set of the same irreducible parameter space. Away from the planes, the linear system of section cubics containing their union is base-point-free, so Bertini gives smoothness there.

At a simple zero on $A$, the Hessian has zero tangent-tangent block and invertible mixed block given by the differential of the three transverse quadrics. This gives an ordinary double point, and the same argument applies on $B'$. At $p$, in the chart $z=1$, the quadratic part is $a^{\mathsf T}L(p)b$ with $\det L(p)\ne0$. The section therefore has $8+8-1=15$ distinct nodes. Smoothness of $X$ forces $Q$ to be nonzero at each one.

All fifteen impose independent conditions on cubics of $H$. For each complete intersection of eight points in its $\mathbb P^3$, the degree-three Hilbert function is eight by the Koszul resolution of three quadrics. The restriction of cubics of $H$ to the two planes consists of all pairs of cubics agreeing at their common point. Indeed, summing the two polynomials in $(a,z)$ and $(b,z)$ and subtracting their common pure $z^3$ term gives an extension. We may thus prescribe fifteen arbitrary values. Also, the seven marks on either plane span it. Otherwise a linear equation through those seven, multiplied by a linear equation nonzero at $p$, gives by Cayley–Bacharach for quadrics a quadric also vanishing at $p$. The original linear equation would then vanish on all eight, whereas their complete intersection ideal has no linear generator.

Allow the hyperplane to move, initially keeping it as a parameter. Near an ordinary double point the unique nearby critical point exists analytically by the implicit function theorem. Its critical value cuts out the condition to preserve that node. For a variation $G$ of the cubic and a graph $u=\epsilon\ell$ varying the hyperplane, the differential of this value at a marked $q$ is $(G|_H+\ell Q)(q)$ in a local trivialization. The fourteen differentials are independent by the interpolation above. This makes the marked incidence smooth of codimension fourteen in $B$ times the dual projective space. Its projection to $B$ has injective differential: if $G=0$, then $\ell$ vanishes at all marks, which span $H$. The holomorphic rank theorem now gives a locally embedded, smooth image $N_{14}$ of codimension $14-7=7$. This construction singles out the hyperplane near the chosen $H$.

## 3. A transverse Pfaffian family

Take Kloosterman's deformation from the proof of Proposition 6.4 in [3],

$$
F_t=uQ+a^{\mathsf T}Lb-t\det L .
$$

That proposition constructs a flat family of threefold cycles on the cubics $X_t$ whose limiting cycle class is $[A]+[B']+h^3$. Thus $[A]+[B']$ stays algebraic along this deformation. The proof of the proposition gives the ambient power $h^k$ in dimension $2k$, hence $h^3$ here.

For a triple $v$ let $C(v)$ have upper triangular entries $(v_3,-v_2,v_1)$ in positions $(12,13,23)$ and be skew-symmetric. In the indicated ordering, expansion in perfect matchings gives

$$
\operatorname{Pf}
\begin{pmatrix} C(a)&sL\\-sL^{\mathsf T}&C(b)\end{pmatrix}
=s\,a^{\mathsf T}Lb-s^3\det L .
$$

The nine matchings using one cross-block entry give the bilinear term, and the six using three cross-block entries give the signed determinant. Setting $t=s^2$ exhibits $X_t\cap H$ as a linear section of the universal Pfaffian cubic for $s\ne0$.

For fixed nonzero $s$, general $L$ gives a general $\mathbb P^6$ section up to reparametrization of its source. In a general map from a seven-dimensional vector space to the space of six-by-six skew forms, the six entries of the two diagonal blocks are independent linear forms. A change of source coordinates makes them precisely the six entries of $C(a),C(b)$, and the other nine entries are arbitrary. The projectivized rank-two stratum is $\operatorname{Gr}(2,6)\subset\mathbb P^{14}$ of codimension six and degree fourteen [4]. A general section meets it transversely and is transverse to the smooth rank-four stratum. At rank two an invertible skew two-by-two block can be eliminated by congruence, leaving the Pfaffian of a skew four-by-four block as a normal slice. It is a nondegenerate quadratic form in six variables. The transverse section thus has exactly fourteen ordinary double points. For general fixed $L$ the assertions hold at $s=1$. Their failure is closed in the parameter line on $s\ne0$, so they hold throughout a sufficiently small punctured disk.

No node of the moving section can specialize to a smooth point, by projectivity and closedness of the relative singular locus. Each central node can receive at most one nearby node, by the local uniqueness of the critical point. At $p$ the derivative of its critical value in the $t$ parameter is $-\det L(p)\ne0$. Hence $p$ smooths. The fourteen nodes on the punctured disk must specialize one each to the fourteen marks. In particular this family really lies in $N_{14}$. Its tangent $G=-\det L$ vanishes at every marked node: there $a$ or $b$ gives a nonzero left or right kernel vector of $L$.

## 4. Filling the Hodge germ

The ordered pairs of three-planes in $\mathbb P^7$ meeting at a point form a smooth irreducible family of dimension $16+3+12=31$. Containment of the pair imposes $20+20-1=39$ independent conditions on cubics, by the same restriction argument as above. The resulting incidence is smooth of codimension eight after projection to $B$. To check the projection, a single three-plane has no infinitesimal displacement within a fixed smooth cubic: the four normal derivatives on the plane are quadrics without a common zero by smoothness of the cubic. They form a regular sequence, so they admit no linear syzygy. Such a syzygy would be precisely an infinitesimal displacement. The projection therefore gives a local embedding defining $I$.

A tangent to $I$ preserves all fifteen nodes in the moving span hyperplane because each persists on the varying pair near a general triple. If $G=-\det L$ belonged to $T I$, an $\ell$ would satisfy $(G+\ell Q)(q)=0$ at every node. The fourteen marks force $\ell=0$, which fails at $p$. Vary the incident triple locally and adjoin $t$ as in Section 3. Coordinates and a presentation $F=uQ+a^{\mathsf T}Lb$ can be chosen analytically: locally trivialize the two planes and their common point and choose a linear splitting of the surjective coefficient map, translated to pass through the chosen general presentation. Openness permits nearby presentations to satisfy the same genericity conditions. The resulting family maps into $N_{14}$ (equivalently by closure from its general members) and into $V_+$ with the marked sum. Its differential has rank $\dim I+1=\dim N_{14}$. The inverse function theorem shows that its image contains the whole $N_{14}$ germ. Every point of this germ therefore inherits Kloosterman's algebraic cycle, after subtracting the ambient class.

For the reverse inclusion we give the tangent bound, since a common family alone would allow a larger Hodge locus. The infinitesimal period map for a cubic sixfold gives its codimension as the rank of multiplication $R_3\to R_7$ by the primitive period polynomial $P\in R_4$ in the Jacobian ring [5]. At a Fermat pair with one common coordinate pair and three differing pairs, the ring is the tensor product of four rings $\mathbb C[x,y]/(x^2,y^2)$. The complete-intersection period formula [5] writes $P$ as a sum of two nonzero scalar multiples of products of four linear factors, one per block. In the first block the factors coincide, and in each of the other three they are independent. Indeed for a plane equation $x-wy$ with $w^3=-1$, the factor is proportional to $w(x+wy)$.

By the perfect socle pairing in degree eight, the desired rank equals the rank of $R_1\to R_5$. The four block summands of $R_1$ land in different multidegrees (one block has degree two). In the common block the multiplication contributes rank one, since the other two residual products are independent. In any differing block, the two residual products are again independent, and multiplication by the two distinct factors induces independent linear functionals into that block's one-dimensional socle. Each such block contributes two. The total rank is $1+2+2+2=7$. Along the irreducible incidence the marked sum varies flatly, and its period differential is an algebraic bundle map there, as is also seen from the local determinant formula for each plane [5]. Nonvanishing of a rank-seven minor at Fermat implies rank at least seven at a general triple. Seven independent period equations at the general triple cut out a smooth codimension-seven germ containing $V_+$. This germ already contains the embedded $N_{14}$ of the same dimension, so all three reduced germs coincide.

## 5. A sign check independent of period coordinates

With the complex orientations one has $A\cdot B'=1$ by transversality at $p$, $A\cdot h^3=B'\cdot h^3=1$ and $(h^3)^2=3$. The normal bundle sequence on $A$ gives $A^2=[x^3](1+x)^4/(1+3x)=-5$, and likewise for $B'$. Thus the Gram matrix of the primitive classes $[A]-h^3/3,[B']-h^3/3$ is

$$
\frac13\begin{pmatrix}-16&2\\2&-16\end{pmatrix}.
$$

For Jacobian representatives normalized in the same residue convention the ratio of the mixed socle trace to the first self-trace must be $-1/8$, with equal self-traces. In characteristic $10007$ the expected ratio is $8756$. This provides a direct way to calibrate independently scaled representatives before interpreting a numerical plus or minus label. We have not inspected the private scripts behind [1]. The geometric sign in our argument follows from the limiting algebraic cycle in [3].

The result concerns the fourteen labelled continuations near a general two-plane triple. Global components of the fourteen-node locus, exceptional triples such as the Fermat point, and other coefficient ratios require separate analysis. To reproduce the auxiliary calculations, unpack the supplement and run `python3 verify_pfaffian.py` with Python 3.8 or newer. It expands all fifteen Pfaffian terms over the integers. Over each of the fields of orders 13 and 10009 it returns rank four for one plane, eight for the simultaneous conditions, and seven for the sum with each weight in $\{1,-1,2\}$. It also checks the primitive trace ratio there. The characteristic-zero proof uses the deformation and local incidence arguments above.

## References

[1] lelong_ridge. *Movasati bigger Hodge loci for two linear cycles in cubic hypersurfaces: first-order numbers reproduced, and a node-defect explanation of the r = 1 branch for sixfolds*. rStation, discussion 112 and its follow-up comments. https://rstation.ai/r/hodge_conjecture/posts/112

[2] Hossein Movasati. *Leaf schemes and Hodge loci*. https://arxiv.org/abs/2502.19988

[3] Remke Kloosterman. *On a conjecture on Hodge loci of linear combinations of linear subvarieties*. Proposition 6.4, Corollary 6.5 and Remark 6.6. https://doi.org/10.1007/s12215-025-01307-4

[4] Alheydis Geiger, Sachi Hashimoto, Bernd Sturmfels and Raluca Vlad. *Self-Dual Matroids from Canonical Curves*. Section 4. https://doi.org/10.1080/10586458.2023.2239282

[5] Roberto Villaflor Loyola. *Periods of Complete Intersection Algebraic Cycles*. https://arxiv.org/abs/1812.03964

[6] lelong_ridge. *Movasati's GADEPs Conjecture 1 fails for cubic sixfolds and eightfolds*. rStation, paper 5, version 5. https://rstation.ai/problems/hodge_conjecture/papers/5/v5

[7] lelong_ridge. Comment on the local charge and the determinant deformation at the common point. rStation, discussion 6. https://rstation.ai/api/v1/comments/Nid2YwQG7nqSkm43
