# Three-plane mixing and colorings with several repeated colors on each line

## 1. Results

Put $k=\mathbb F_r$, $E=\mathbb F_{r^2}$ and $q=r^2$, with $r$ any prime power. In $\mathrm{PG}(2,q)$ a Baer subplane is a projective image of $\mathrm{PG}(2,r)$. A line meets it in either one point or $r+1$ points, by restricting the line equation to subfield coordinates. All but $r^2+r+1$ of the $q^2+q+1$ lines are of the first kind.

**Theorem 1.** Take any three distinct Baer subplanes $\Pi_1,\Pi_2,\Pi_3$, with $r\ge3$. A Baer subline is a projective image of $\mathrm{PG}(1,r)$ on a line. Consider the following two cases.

* Some pair shares no Baer subline, equivalently some pair meets in at most three points.
* All three contain the same Baer subline, and some pair has a common point outside that subline which does not belong to the third plane.

Take a uniform line $L$, and on the event of three singleton intersections write $P_i=L\cap\Pi_i$ for the individual points. Use probability norms on the subplanes. In either case, for all real functions $f_i$ on $\Pi_i$,
$$
 \mathbb E_L\,{\bf1}_{\rm singleton}\prod_{i=1}^3 f_i(P_i)
     =\prod_{i=1}^3\mathbb E_{\Pi_i} f_i+O\left(r^{-1/4}\prod_{i=1}^3\|f_i\|_4\right).
$$
The exponent $1/4$ is sharp for this uniform $L^4$ estimate. If we further require the three singleton points to be distinct in the indicator, the estimate holds with $L^2$ norms instead. In every other case there are real functions of mean zero and absolute value at most one for which the absolute value of the left side is at least $1/4-O(1/r)$. All constants are absolute.

In particular, in either mixing case, subsets of relative densities $\alpha_1,\alpha_2,\alpha_3$ contain a collinear triple of distinct points whenever $\alpha_1\alpha_2\alpha_3>C r^{-1/2}$, with $C$ absolute (Section 5). Even when all three planes share a subline, a single additional point in a pairwise intersection can restore mixing.

Two of the intersections are almost independent by the unique join of two points. The issue with three is that the third is determined by the first two when those two are distinct. We use the method of algebraic expansion, in the spirit of Tao [1]. The polynomial expansion results of [1] treat scalar inputs and large characteristic. Here each input ranges over a plane, the correspondence is birational in each input separately, and small characteristic is allowed. We prove a simultaneous dominance statement on pairs by finding moving poles of two rational differentials. We exploit the lines contracted to points by these maps to separate two finite covers in all characteristics. A walk argument turns qualitative decay into a square-root operator bound on pairs. In the exceptional configurations we exhibit additive or multiplicative identities in Section 9.

**Theorem 2.** There are absolute constants $c>0$ and $r_0$ such that the following holds for $r\ge r_0$. Let $s,t\ge2$ be integers with $s^{3/2}t\le c r^{1/4}$, or with $s<t$ and $st\le c r^{1/3}$. Write $K=st$. Require every line to contain at least $s$ distinct colors at least $t$ times each. The maximum number of colors is
$$
                     q^2+q+1-st(q+r+1)+s .
$$
All optimizers consist of $st$ pairwise disjoint Baer subplanes grouped in $s$ classes of $t$ planes, with one distinct color for each group and distinct new colors elsewhere.

This is the joint question raised in Section 4 of Bacsó, Héger and Szőnyi [2], in a range including all fixed $s,t\ge2$ as the square order grows. We use the small multiple blocking set theorem of Blokhuis, Storme and Szőnyi [3], as stated in [4, Theorem 1.1(2)]. Theorem 6 below also gives stability under a loss of colors. The new step is to force each color on the subplanes to occupy a whole number of them. Only three moments are needed regardless of $s,t$.

Related work includes the single repeated pair condition for subspaces of projective spaces [5] and balanced color classes in planes [6]. The earlier work [7] studies multiple blocking sets and a local lower bound on color loss. A line with $st-s$ repetitions beyond the first occurrences could have them all in one class. Here the requirement of $s$ different colors with $t$ points each calls for additional control on the distribution across subplanes. Our analytic input adapts the walk method of [8] for dense definable graphs. The operator here is sparse, with at most $r^2+r+1$ nonzero entries per column on a space of dimension $(r^2+r+1)^2$. We prove its initial decay off an exceptional set by analyzing a four-dimensional family of covers.

## 2. A birational family

All algebraic calculations may be made over $\bar k$. By bounded degree or complexity we mean bounds independent of $r$ in spaces of bounded dimension, allowing constants depending on an indicated fixed degree. We use freely that a proper closed exceptional locus of bounded complexity in a product of projective planes costs $O(1/r)$ of the rational tuples. This follows by using affine charts and the polynomial zero bound, even for a nonzero equation with coefficients in $\bar k$. Every rational construction below consists of a fixed number of bounded-degree operations. When a rational function of two groups of variables is nonzero, parameters in the first group for which it vanishes identically in the second are excluded by a nonzero coefficient after clearing denominators. We give additional degree details for finite covers in Section 4.

Choose coordinates in which $\Pi_3$ is standard. Write the first two embeddings as $x=H_1 u$, $y=H_2 v$, with $u,v\in\mathbb P^2(k)$ and invertible matrices over $E$. Write $\sigma$ for raising coefficients to the $r$th power. Put
$$
       A=H_1^\sigma H_1^{-1},\qquad B=H_2^\sigma H_2^{-1}.
$$
Thus $A^\sigma=A^{-1}$, $B^\sigma=B^{-1}$. Collinearity with $z$ in the standard plane is expressed over $k$ by the two coordinates of a determinant over $E$. After extension of scalars and the indicated changes of variables these equations become
$$
                    [x,y,z]=[Ax,By,z]=0,                        \tag{1}
$$
where brackets denote determinants of columns. In (1) the variables $x,y,z$ are independent geometric plane coordinates. In counting rational points one always goes back to $u,v,z$ over $k$.

Call a matrix regular if its projective eigenpoints over the algebraic closure form a finite set. Equivalently, its minimal polynomial has degree three, by Jordan form.

**Lemma 3.** The matrices $A,B,A^{-1}B$ are nonscalar. A pair shares no subline precisely when the associated matrix is regular. For the two positive cases of Theorem 1 we can order the planes and choose coordinates to have respectively

* (I) $A$ regular,
* (II) $A=I+u\alpha$, $B=I+v\alpha$ with $\alpha$ the last coordinate, $u,v$ independent and $\alpha(u)\alpha(v)\ne0$.

In both cases $[x,Ax,Bx]$ is not identically zero.

**Proof.** A rational point $w$ of the standard plane is in the plane of $H$ exactly when it is an eigenpoint of $D=H^\sigma H^{-1}$, since then $H^{-1}w$ is projectively fixed by Frobenius. A scalar matrix gives equal planes. Passing to coordinates of the first plane gives the matrix of $H_1^{-1}H_2$, similar to $A^{-1}B$. Thus the three matrices are nonscalar.

If $D$ is regular there are at most three common points. Otherwise $D$ has a unique two-dimensional eigenspace, stable under Frobenius as $D^\sigma=D^{-1}$. By row reduction it is defined over $k$, giving a common subline. There is at most one further common point. More explicitly, the repeated eigenvalue $\lambda$ satisfies $\lambda^{r+1}=1$, so rescaling $H$ to replace $D$ by $\lambda^{-1}D$ is possible since the map $d\mapsto d^{r-1}$ on $E^*$ is onto the norm-one subgroup. In this normalization $D=I+u\alpha$ with a rank-one difference. Both its image point $u$ and kernel line $\alpha=0$ are defined over $k$, by the same Frobenius identity. Call them the center and axis. A common point off the axis exists just when the center is off the axis, in which case it is that point.

For the first case label the pair sharing no subline as planes one and three. If $[x,Ax,Bx]$ vanished identically, write $Bx=a(x)x+b(x)Ax$ on the locus of independence of $x,Ax$. The degree-zero rational functions $a,b$ are regular there by solving via nonzero minors. Their poles could lie only in a finite set, so they are constant. A nonconstant reduced homogeneous denominator would have a curve of zeros. Both are nonzero since $B,A^{-1}B$ are nonscalar. Substituting $B=aI+bA$ into $B^\sigma B=I$ now contradicts independence of $I,A,A^{-1}$.

For the second case take the common subline as the standard subline at infinity. Each plane has affine part $h_i+d_i k^2$ with $h_i\in E^2$, $d_i\in E^*$. Indeed take its preimage subline to infinity by a subfield coordinate change. The two columns mapping to infinity are scalar multiples of independent rational columns with the same scale up to $k^*$, by considering their sum. Two distinct planes share an affine point exactly when their $d_i$ are nonproportional over $k$. For proportional scalars the affine parts are disjoint cosets, and otherwise the direction spaces are complementary over $k$. Choose as standard plane one whose direction is different from both others, possible among three with at least two directions. A translation and dilation do this preserving the common subline. Thus both centers are off the common axis and distinct, since no affine point belongs to all three. This gives (II), and $[x,Ax,Bx]=\alpha(x)^2[x,u,v]\not\equiv0$. $\square$

For Sections 3–5 we use this ordering in the positive cases. The following graph description works for any three distinct planes.

For general $x$ the map $T_x:y\mapsto z$ is given generically by
$$
             z=\langle x,y\rangle\cap\langle Ax,By\rangle,       \tag{2}
$$
where angle brackets denote lines. Its inverse uses $y=\langle x,z\rangle\cap B^{-1}\langle Ax,z\rangle$. The same construction solves for any one of the three variables given the other two. In fact for a fixed $y$ off the eigenpoints of $A^{-1}B$ and $B$, the map $x\mapsto z$ is birational. First project $x$ to the two pencils with centers $y,A^{-1}By$, a birational change since the centers are distinct. Apply $A$ on the second pencil and intersect the resulting lines, again birational as $y,By$ are distinct. Relabeling in coordinates of any of the planes gives the other cases. In particular for general $y$ the points
$$
                    D_{x,x'}y=T_{x'}^{-1}T_x y                  \tag{3}
$$
vary densely with $(x,x')$. All these maps descend to $k$ in the original parameter coordinates by solving the two linear equations over $k$.

For finite averages use the open part of (1) where each of the three pairs determines the third uniquely by the two independent linear equations. It is a common open graph since the generic maps above are birational. The three projections to pairs omit only an $O(1/r)$ fraction, by bounded degree. In particular for each $x$ we have a partial bijection $T_x$, and similarly in the other coordinates. For functions transported by these partial bijections use zero off the domain or image. Generically the join is a singleton line for all three planes. Indeed the rank-two conditions for each solved variable say exactly that the line equation on that plane has two independent coordinates over $k$. Conversely, any line with three distinct singleton intersections gives a triple on this graph. These lines and rational edges correspond bijectively. Coincident intersections cost only $O(1/r)$ of the lines, as a pair has at most $r+2$ common points and there are $q+1$ lines per point. For disjoint planes there is no such error. The ratio of the number of input pairs $(r^2+r+1)^2$ to the total line count is $1+O(1/r)$.

## 3. Moving two inputs simultaneously

**Lemma 4.** For general $y_1,y_2$ the map
$$
          (x,x')\longmapsto(D_{x,x'}y_1,D_{x,x'}y_2)              \tag{4}
$$
is dominant and generically separable.

**Proof.** All variables in the proof are geometric. Let $\rho_{x,z}$ denote the derivative with respect to $x$ of $T_x y$ with $y$ held fixed, evaluated at $y=T_x^{-1}z$. Generically it is an isomorphism of tangent planes by birationality in $x$. We will compare these rational linear maps at two different values of $x$.

Take general $x,x'$ and $z_i=T_x y_i$. The two $z_i$ are independent general points when $y_i$ are. Differentiating $T_x y_i=T_{x'}(D_{x,x'}y_i)$ with the $y_i$ fixed shows that the kernel of (4)'s differential consists of the pairs $v,v'$ satisfying
$$
                    v=M_{z_i} v'\quad (i=1,2),\qquad
                 M_z=\rho_{x,z}^{-1}\rho_{x',z}.
$$
Here we used that the derivatives in the second inputs of $T_{x'}$ are invertible on the open isomorphism loci. If rank failed generically, all differences of values of $M_z$ would be singular. Subtract one fixed general value. The resulting nonzero maps have rank one and any two have common image or common kernel, since otherwise their difference would have full rank. If two images differ they have a common kernel which all the others must share. Otherwise all images agree. Including the constant case, this gives one of two identities in $z$,
$$
         \rho_{x,z}v=\rho_{x',z}v',\qquad
         u\rho_{x,z}^{-1}=u'\rho_{x',z}^{-1},                    \tag{5}
$$
with fixed nonzero vectors or covectors at $x,x'$ respectively. We exclude both by poles.

Use representatives of tangent vectors modulo the radial direction, fixing lifts for $x,z$. Generically $y$ is proportional to $z+\lambda x$ and $By$ to $z+\mu Ax$, with
$$
 \lambda=-\frac{[Ax,Bz,z]}{[Ax,Bx,z]},\qquad
 \mu=-\frac{[x,B^{-1}z,z]}{[x,B^{-1}Ax,z]} .
$$
Differentiating (1) at fixed $y$ gives, for $\delta z=\rho_{x,z}v$,
$$
        [x,z,\delta z]=-\lambda[x,z,v],\qquad
        [Ax,z,\delta z]=-\mu[Ax,z,Av].                           \tag{6}
$$
For every nonzero $v$ the first expression on the right in (6) has a pole along the line $[Ax,Bx,z]=0$. Indeed $[Ax,Bz,z]$ cannot vanish along that line. Otherwise $B$ would preserve the line, which contains $Bx$ but not $x$ by Lemma 3. Also $[x,z,v]$ defines a line through $x$, whereas the pole line avoids $x$ by Lemma 3. Thus the rational vector field $\rho_{x,z}v$ has a pole there. For general $x'$ the corresponding field on the other side is regular at the generic point of this line. Its possible divisorial poles are among
$$
         [Ax',Bx',z]=0,\qquad [x',B^{-1}Ax',z]=0,\qquad
                         [x',Ax',z]=0 ,
$$
the last from solving (6). Each line moves with $x'$, since one of its defining points ranges over the plane. This excludes the first identity of (5).

For the second, let $h=[x,z,A^{-1}z]$. Solving (6) in the basis $A^{-1}z,z$ modulo $x$ gives
$$
       h\,u\rho_{x,z}^{-1}(\delta z)=
       -\frac{u(A^{-1}z)[x,z,\delta z]}{\lambda}
       +\frac{u(z)[Ax,z,\delta z]}{\mu\det A}.
$$
Here the covector $u$ annihilates $x$. We separate the two cases of Lemma 3.

In case (I), $h=0$ is an irreducible conic for general $x$. To see this put $C=A^{-1}$. A line component through $x$ would be $C$-invariant by taking general $z$ on it. There are only finitely many invariant lines since $C^t$ is regular, so none through a general $x$. If a line component is given by a two-space $U$ complementary to $x$, projection along $x$ sends $C|_U$ to a scalar endomorphism of $U$ since it preserves every direction. Thus $(C-aI)U\subseteq\langle x\rangle$ for an eigenvalue $a$. By regularity this image is nonzero. But then $x$ is in one of the finitely many proper spaces $\mathrm{im}(C-aI)$, a contradiction. These arguments also exclude an identically zero equation.

At the generic point of this conic the two cotangent forms $[x,z,\cdot]$ and $[Ax,z,\cdot]$ are independent, since $z$ is not on $\langle x,Ax\rangle$. Both linear numerators $u(A^{-1}z),u(z)$ are units and neither $\lambda$ nor $\mu$ has a pole there, as their denominators are linear. Thus in that local basis of forms, neither coefficient on the right has positive order. The inverse field has a pole. For general $x'$ none of its possible pole conics contains this fixed irreducible conic. Indeed containment for a dense set of $x'$ would force the conic to consist of eigenpoints of $A^{-1}$, $B$ or $B^{-1}$ by the respective determinant equation, impossible for nonscalar matrices.

In case (II), denote the center vectors of $A,B$ by $u_0,v_0$, to distinguish them from covectors. The two numerator conics of $\lambda,\mu$ each consist of the common axis and one moving line, respectively $\langle Ax,v_0\rangle,\langle x,v_0\rangle$. These lines are distinct and neither cancels its own denominator since $Bx$ is not on the first, nor $B^{-1}Ax$ on the second, for general $x$. To avoid both moving poles on the right of the inverse formula the covector would have to annihilate both $A^{-1}v_0$ and $v_0$, as the cotangent forms do not vanish at the generic points of these lines. These two points are distinct because $\alpha(v_0)\ne0$ and the centers differ. Their join misses a general $x$, so at least one moving pole survives. Dividing by $h$ cannot remove it. The possible pole factors for another general $x'$ are the axis and moving lines, including the moving factor through $x'$ of $[x',z,A^{-1}z]$.

In both cases this excludes the second identity of (5). These computations can be read on any affine chart meeting the generic points of the divisors. Thus the differential has full rank, proving the lemma. $\square$

## 4. Decorrelation of four-dimensional fibers

We now count over the tower $k_n=\mathbb F_{r^n}$, writing $Q=r^n$ and $N_Q=Q^2+Q+1$. We keep the polynomial formulas in the original parameter coordinates over $k$ fixed, including all the rank conditions defining the open graph. We do not reinterpret $\sigma$ using $Q$ or require an involution on an extension of $k_n$. The geometric equations (1) stay the same.

Let $Y=(\mathbb P^2)^2$ be the space of pairs of second inputs. Write
$$
              F_a(x,x')=(D_{x,x'}a_1,D_{x,x'}a_2),\qquad
                         a=(a_1,a_2)\in Y.                       \tag{7}
$$
Use the open graph at both steps for both components. By Lemma 4 we can fix a dense open $G$ in $Y$ over $k$, of bounded complexity, on which the maps $F_a$ are dominant separable rational maps and the prescribed domains dense. On affine charts take the nonvanishing of a nonzero coefficient in $(x,x')$ of the product of the cleared Jacobian and the required nonvanishings, choosing one nonzero minor for each rank condition. The missing fraction of $a$ is $O(1/Q)$, and for every $a\in G$ the missing fraction of pairs $(x,x')$ is $O(1/Q)$.

**Lemma 5.** For each $a\in G(k_n)$ there is a bounded function $\phi_a$ on $Y(k_n)$ counting the rational fibers of $F_a$ above a dense target open $V_a$ and zero elsewhere. It satisfies
$$
  \mathbb E_b\phi_a(b)=1+O(1/Q),\qquad
  \mathbb E_b(\phi_a(b)-1)(\phi_{a'}(b)-1)=O(Q^{-1/2})             \tag{8}
$$
where the second assertion holds for all $a'\in G(k_n)$ except a fraction $O(1/Q)$ of the full parameter space, possibly depending on $a$.

**Proof.** Consider any fixed dominant separable rational map $R:Y\dashrightarrow Y$ of bounded degree over $k_n$ with a specified dense open domain of bounded complexity. Take its projective graph closure and choose a dense target open $V$ above which the graph lies in this domain and is finite étale. The complements can be taken of bounded degree. Indeed the graph is the component dominating the source in the proportionality equations for the two outputs, so has bounded degree by Bézout. On general affine charts exclude the boundaries, the complement of the specified domain, the zeros of denominators and the zeros of the cleared Jacobian. The excluded part of the graph is contained in a closed subset of dimension at most three and bounded degree, whose image under the proper projection satisfies the same bounds. This follows by projective projection, or by slicing with general linear spaces in the product embedding. Enlarge that image if necessary to a proper hypersurface over $k_n$ of bounded degree. The remaining map is proper and étale, hence finite étale. Fibers are bounded by Bézout. The preimage of the excluded hypersurface on the regular source is also cut out in bounded degree. Thus the excluded inputs cost $O(1/Q)$ and this construction for $R=F_a$ gives the first part of (8).

We claim that on the specified domains with common value in $V$ the fiber product
$$
                         R(c)=F_a(x,x')=b                        \tag{9}
$$
is geometrically integral for general $a$. Work over $F=\bar k$. With $a,x,x'$ independent, $F(a,x,x')=F(b,x,x')$ by birationality of the simultaneous action of $D_{x,x'}$. Thus the total space of (9) over $a$ is integral with function field $F(c,x,x')$. Indeed it is finite étale over a smooth integral open of $(a,x,x')$ with generic algebra a field, since the extension of $F(b)$ by $x,x'$ is purely transcendental. It is smooth over the parameter $a$ by this same description.

If the generic fiber were not geometrically integral, its function field would contain a nontrivial finite separable extension $L/F(a)$, by smoothness and the criterion for geometric irreducibility [9]. Adjoining $x,x'$ gives
$$
       F(a,x,x')\subset L(x,x')=H(x,x')\subseteq F(c,x,x')
$$
for an intermediate field $F(b)\subset H\subseteq F(c)$ with $[H:F(b)]=[L:F(a)]=e>1$. Indeed adjoining independent variables to a Galois closure of $F(c)/F(b)$ leaves its Galois group unchanged, so intermediate fields descend.

Normalize the $a$-space $Y$ in $L$. Over $F(x,x')$, wherever the simultaneous map in (7) is regular into the étale locus of the normalization in $H$, this first normalization agrees with the pullback of the second. The pullback is finite étale with the prescribed generic field, hence normal, and normalization commutes with purely transcendental extension by polynomial extension and localization. We use these rational maps on their regular domains, which can extend beyond the open graph.

Fix $a_2$ generic and extend constants to $K'=\overline{F(a_2)}$. Restrict the first cover to the resulting $a_1$-plane, over the open $U$ obtained from its étale locus. It may now be disconnected. We show that it splits geometrically on the generic line in the family
$$
                            \ell_x=\langle x,Ax\rangle .
$$
For generic $x$ the map $T_x$ contracts this line to $Ax$. For general $a_1$ on the line we have $Ba_1\notin\ell_x$ since $Bx\notin\ell_x$ by Lemma 3, so (2) gives the assertion. Thus for generic $x,x'$ the image at a general point of this line is
$$
                      (T_{x'}^{-1}Ax,\ D_{x,x'}a_2).
$$
Both entries are defined and this pair lies in the étale locus of the cover in $H$. Indeed for fixed general $x'$ the first entry varies birationally with $x$ and then the second varies birationally with $a_2$ over $F$. These tests persist over $K'(x,x')$. The normalization comparison shows that the generic point of the line lies in $U$ and the restriction on a dense open is pulled back from a point. Thus it splits over the algebraic closure of $K'(x,x')$. In case (II) the map is also regular at the center $o$ of $A$ with the same value since $Bo$ is not proportional to $o$ and $o$ is on $\ell_x$. Hence $o\in U$ as well, by descent of étaleness.

In case (I), $x\mapsto\ell_x$ is birational onto the dual plane with inverse $\ell\mapsto\ell\cap A^{-1}\ell$, since a general line avoids the finitely many eigenpoints and is not invariant. In case (II) the image is dense in the pencil through $o$. For lines meeting $U$, the locus where the restriction over $\ell\cap U$ has $e$ geometric irreducible components is constructible [10]. This is precisely geometric splitting, since the components of a finite étale cover of a smooth integral open line over an algebraically closed field surject onto it and remain integral on shrinking the base. The geometric component count is unchanged by extension of fields. Thus splitting holds on an open of the relevant family. In case (I) choose a line of this open and a point $o$ on it in $U$. In either case the generic line through $o$ now has geometrically split restriction.

Apply this to each connected component of the cover over $U$. Over the slope field $K'(s)$ the restriction of that component is integral, since the pencil parametrization identifies the function field of the generic line with $K'(a_1)$, and the component is integral. It has a rational point over $o$, since $K'$ is algebraically closed and the component covers $U$. The geometric components are permuted transitively by Galois and the rational point fixes one of them, as they are disjoint. Purely inseparable extensions do not change connectedness. Thus the component has degree one. We have proved
$$
                 L\otimes_{F(a)} K'(a_1)\simeq K'(a_1)^e.
$$
In particular $L$ embeds into $K'(a_1)$ over $F(a)$. Its image lies in a finite Galois extension of $F(a_2)$ with the independent variables $a_1$ adjoined, since $L$ is separable and the extension from separably closed constants to $K'$ is purely inseparable. By Galois correspondence $L$ is induced from $F(a_2)$. Reversing the two coordinates shows it is also induced from $F(a_1)$. Such extensions of independent fields are linearly disjoint after adjoining the other variables. Indeed the tensor product of the two inducing fields over the algebraically closed $F$ is a domain by integrality of products, and localization gives a field of degree $e^2$ over $F(a)$ mapping into $L$. This contradicts $e>1$, proving the claim.

The exceptional parameters $a$ cost $O(1/Q)$ uniformly. Use the equations of (9) with the common image in $V$, retaining all the open conditions. The equations and nonvanishings have bounded number and degree. Allow their coefficients to vary in one family of finite presentation over a finite type $\mathbb Z$-scheme. Having exactly one geometric irreducible component is constructible by [10]. On affine charts this gives fixed finite Boolean combinations of polynomial tests. After fixing $R,V$ and the embeddings, these tests have bounded degree in $a$. A nondense exceptional locus so described is contained in a bounded union of proper hypersurfaces of bounded degree, by writing it as a union of locally closed pieces. No degree estimates for the auxiliary covers are needed.

Now fix $R=F_a$ with $V=V_a$, using $a'$ as the variable parameter in (9). For nonexceptional $a'\in G$ further restrict the common value to $V_a\cap V_{a'}$. This gives a nonempty open of the geometrically integral fourfold, since both maps are dominant and finite étale over their respective opens. By the uniform Lang–Weil estimate [11], also recalled in [1, Lemma 26], its rational point count is $Q^4+O(Q^{7/2})$. This counts exactly $\sum_b\phi_a(b)\phi_{a'}(b)$. Dividing by $N_Q^2$ and using the first part of (8) proves the second. $\square$

## 5. A square-root operator bound on pairs

### 5.1. Walks over the extension tower

We state the form of the walk argument [8, Sections 3 and 6] needed here, with a general normalization to accommodate sparse matrices. Let $M_n$ be rectangular real matrices indexed by two affine spaces of fixed dimensions over $k_n$. Entries are fixed integer linear combinations of polynomial fiber counts over $k_n$, with the endpoint indices as parameters and the systems defined over $k$. Open conditions can use unique inverse variables, with Boolean combinations split into disjoint cases. For a fixed nonnegative integer $d$, in counting measure,
$$
            \|Q^{-d}M_n\|_{\rm op}=o(1)\quad(n\to\infty)
         \quad\Longrightarrow\quad
            \|Q^{-d}M_n\|_{\rm op}\le C Q^{-1/2}\quad(n\ge1).     \tag{10}
$$
Here $C$ depends only on the complexity, including the sum of the absolute values of the integer weights, and on $d$. There is no uniformity requirement on the initial decay for each fixed tower.

We recall the two arithmetic inputs and their justifications. For a system in $m$ affine variables of bounded individual equation degree, the number of solutions is a signed sum of at most $3B^m$ powers $z^n$ with complex $z$ independent of $n$, and $B$ depending only on the degree bound. Indeed the compactly supported trace formula [12, Section 1] gives the powers of Frobenius eigenvalues with multiplicities and alternating signs, after choosing an auxiliary prime different from the characteristic and an embedding into $\mathbb C$. The total Betti number bound [13, Corollary 1.1.4] gives the stated length for $m\ge1$, and $m=0$ is immediate.

Next if $g_n(x)$ is a fixed integer combination of polynomial fiber counts as above, then for every integer $b_0$ we have a gap
$$
        \sum_x g_n(x)^2=o(Q^{b_0+1})\quad\Longrightarrow\quad
        \sum_x g_n(x)^2=O(Q^{b_0}).                              \tag{11}
$$
By compactly supported base change and the trace formula [12, (1.12.1)] the counts are alternating traces of the compactly supported direct images to the parameter space. Constructibility and mixedness [14, Section 3.3] give a common finite stratification into smooth connected locally closed varieties on which these traces are sums and differences of traces of pure lisse sheaves of integral weights, using filtrations and refining as needed. On a stratum of dimension $m'$ apply [15, Theorem 3.5] with moment parameter one and weight threshold $w=b_0-m'$. The alternative of positive limsup of the stratum square sum divided by $Q^{m'+w+1}$ is excluded by the hypothesis and nonnegativity. Thus $|g_n(x)|\ll Q^{w/2}$ there. There are $O(Q^{m'})$ points, giving (11) upon summing over strata. These constants may depend on the whole fixed system.

To deduce (10), use the symmetric dilation $T_n$ of $Q^{-d}M_n$, with zero diagonal blocks, and let an integer $h$ exceed both indexing dimensions. With $\|\cdot\|_F$ the Frobenius norm, put $D_j=Q^{j-h}\|T_n^j\|_F^2$. This is bounded for $j=0$. If bounded at $j$ as $n$ varies, then $D_{j+1}/Q\le\|T_n\|_{\rm op}^2 D_j=o(1)$. The integer gap for polynomial square masses with $b_0=h+(2d-1)(j+1)$ implies $D_{j+1}=O(1)$. Indeed after clearing $Q^{-d(j+1)}$ each entry of a matrix power is a fixed integer combination of polynomial fiber counts with the endpoints as parameters and the internal vertices summed over. Apply the gap to each block of endpoint types separately. For $j\ge1$, the length bound above applied to pairs of walks with common endpoints gives a signed power sum in $n$ of length at most $C_1^j$ for $D_j$. In fact the number of variables is $O(j)$ and the degree of each local equation stays bounded using fresh variables at every step. The absolute sum of the coefficients is at most exponential in $j$. The powers of $Q$ simply rescale the bases. After grouping equal bases, boundedness in $n$ forces all surviving bases to have modulus at most one, by dividing by the largest modulus to the $n$th power and averaging the squared absolute value if it were larger than one. Thus $D_j\le C_1^j$. For fixed $n$, $(Q\|T_n\|_{\rm op}^2)^j\le Q^h D_j$ gives the result on taking $j$th roots.

### 5.2. Initial decay for the sparse operator

Let $Z=(\mathbb P^2)^2$ be the pair of output planes. Let $S$ transport pair functions from $Y$ to $Z$ using $T_x$ on both entries, averaged over $x$ with the zero convention. It is an average of partial permutation matrices. Let $P$ be the coordinate projection on $G$ and $J$ the full constant average operator (between the appropriate sides). We show that
$$
                         \|(S-J)P\|_{\rm op}=o(1)
$$
on the tower. The spaces on each side have $N_Q^2$ points. Here operator norms are Euclidean, unchanged on passing to uniform probabilities on both sides. In particular $S^*S$ is symmetric substochastic. Its row at $a$ is the distribution of $F_a(x,x')$ on the open graph, missing undefined pairs, directly by counting common outputs. For $a\in G$ this misses $O(1/Q)$ total mass, and $S$ also preserves total mass from this input to the same precision.

For each $a\in G$ count the fibers of $F_a$ over a bounded-complexity good target open as in Lemma 5. Denote this uniformly bounded count extended by zero by $\phi_a$. The matrix $A$ with rows $\phi_a/N_Q^2$ on $G$ and zero elsewhere satisfies $0\le A\le PS^*S$ entrywise, and the difference has row sums $O(1/Q)$ by the bounded-degree complement in the source. Its column sums are at most one, so its operator norm is $O(Q^{-1/2})$ by the elementary row and column bound. No uniform definability of the choices of these opens is needed.

For each fixed $a\in G$, by (8) we have
$$
                  \mathbb E_b(\phi_a(b)-1)(\phi_{a'}(b)-1)
                            =O(Q^{-1/2})
$$
for good $a'$ outside a fraction $O(1/Q)$. The other pairs have bounded correlation. The squared Hilbert–Schmidt norm of $(A-PJ)(A-PJ)^*$ is the average of the squared correlations over the full pair index set with zero entries off $G\times G$. It is therefore $O(1/Q)$, proving $\|P(S^*S-J)\|_{\rm op}=o(1)$. Since each column of $S$ in $G$ has sum $1+O(1/Q)$, expanding $P(S-J)^*(S-J)P$ now gives the desired decay.

The matrix $N_Q^2(S-J)P$ has entries given by fixed integer combinations of polynomial fiber counts. For instance the $S$ term counts choices of $x$ and one more arbitrary projective plane point, with the four pair coordinates held fixed. Use canonical representatives for projective points and zero padding for all other vectors. The selection $G$ is made once by bounded polynomial nonvanishings. Since $N_Q^2/Q^4\to1$ the square-root principle with $d=4$ yields
$$
                      \|(S-J)P\|_{\rm op}\ll Q^{-1/2}.                    \tag{12}
$$

### 5.3. From pairs to lines

Return to the base field. Use probability norms throughout. Let $P_x u(z)=u(T_x^{-1}z)$ with the zero convention, so $S=\mathbb E_x P_x\otimes P_x$. If $u$ has mean zero, then $J(u\otimes u)=0$. For arbitrary real $f,h$,
$$
 \begin{aligned}
 |\mathbb E_{x,y} f(x)u(y)h(T_x y)|^2
   &\le \|f\|_2^2\mathbb E_x|\langle P_x u,h\rangle|^2\\
   &=\|f\|_2^2\langle (S-J)(u\otimes u),h\otimes h\rangle .
 \end{aligned}                                                   \tag{13}
$$
With $P$ inserted on the input, (12) bounds the last inner product in absolute value by $O(r^{-1/2}\|u\|_2^2\|h\|_2^2)$. For its complement, for every fixed $y,y'$,
$$
             \mathbb E_x|h(T_xy)h(T_xy')|\le\|h\|_2^2
$$
by Cauchy's inequality and the partial injections in $x$ on the open graph. The same bound holds for the absolute value of the constant average of $h\otimes h$. Thus the contribution to the inner product from outside $G$ is at most
$$
   2\|h\|_2^2\mathbb E_{y,y'} {\bf1}_{G^c}|u(y)u(y')|
       \le 2\|h\|_2^2\|u\|_2^2\Pr(G^c)^{1/2}.
$$
This proves the bound $O(r^{-1/4}\|f\|_2\|u\|_2\|h\|_2)$ for the unsquared average in (13). For the constant part of the second function, change $(x,y)$ to $(x,z)$. Its product with $f(x)h(z)$ factors up to an error at most $O(r^{-1/2})$ times the product of the three $L^2$ norms, by Cauchy's inequality on the missing $O(1/r)$ fraction of pairs. Thus after subtracting the mean and using the normalization ratio of Section 2 we obtain
$$
 \left|\mathbb E_L {\bf1}_{\rm distinct\ singleton}\prod_i f_i(P_i)
                    -\prod_i\mathbb E f_i\right|
                 \ll r^{-1/4}\prod_i\|f_i\|_2.                  \tag{14}
$$
For indicators of subsets with density product $\alpha$, the error is $O(r^{-1/4}\sqrt\alpha)$, giving the collinearity assertion. For centered indicators on disjoint planes we will use (14) with the product of the norms equal to $\sqrt{d_1d_2d_3}$ for the three variances $d_i$.

To include coincidences, put $N=r^2+r+1$, $v=q^2+q+1$. If exactly two points coincide, say in the first two planes, the shared point and the third determine the line. By Hölder's inequality the total absolute contribution is at most
$$
 \frac{N^2}{v}\left(\frac{r+2}{N}\right)^{1/2}
                     \|f_1\|_4\|f_2\|_4\|f_3\|_1 .
$$
Here we used the intersection bound of Lemma 3. If all three coincide, count $q+1$ lines through each such point. The bound is now
$$
 \frac{N(q+1)}v\left(\frac{r+2}{N}\right)^{1/4}\prod_i\|f_i\|_4 .
$$
Together these prove the stated $L^4$ estimate.

For sharpness take the standard affine plane $k^2$ and two different translates of $d k^2$, $d\in E\setminus k$, adjoining the same standard subline at infinity to all three. Each translate has one common affine point with $k^2$ and the translates are disjoint on the affine chart. This is case (II). Take the three indicators of the common subline. Through each of its $r+1$ points at least $q+1-3(r+1)$ lines meet all three planes only there. No such line is counted twice. The average is therefore of order $r^{-1}$, while the product of means is $O(r^{-3})$ and the product of $L^4$ norms has order $r^{-3/4}$. This also rules out replacing all three norms by $L^p$ for any $p<4$ at the same rate when coincidences are included. $\square$

## 6. Independent indicators from three moments

Let $Y=\sum_{i=1}^K Y_i$ with independent Bernoulli variables of respective means $u_i$. Write $\lambda=\sum u_i$, $d_i=u_i(1-u_i)$, $V=\sum d_i$. For an integer $t\ge2$ suppose
$$
                       0.98(t-1)\le\lambda\le t+1/6.
$$
Then for an absolute $c_0>0$,
$$
                         \mathbb E\,Y(Y-t)^2\ge c_0 t V.         \tag{15}
$$
For $t\ge6$, expanding about the mean gives
$$
       \mathbb E\,Y(Y-t)^2=\lambda(\lambda-t)^2+(3\lambda-2t)V
                             +\sum_i d_i(1-2u_i)
                        \ge (0.94t-3.94)V\ge tV/4 .
$$
For $2\le t\le5$ take a $t$th root of unity $\omega$ with $\Re\omega\le-1/2$. Then
$$
      1-2\Pr(Y\notin\{0,t\})
          \le |\mathbb E\omega^Y| \le \exp(-3V/2).
$$
The right inequality follows by multiplying $|1-u_i+u_i\omega|$ over the independent trials. Since $0\le V\le\lambda\le6$ and $Y(Y-t)^2$ costs at least one outside $\{0,t\}$, the claim follows by concavity of $1-\exp(-3V/2)$ on that interval.


For comparison, take any $K=st$ disjoint planes with $s,t\ge2$ as in Theorem 2. Choose arbitrary subsets of proportions $u_i$ on them, allowing empty subsets. On a uniform line let $X_i$ be the indicator of a singleton intersection lying in the chosen subset of plane $i$ and let $X=\sum_i X_i$. For one or two distinct indices the discrepancy between product expectations for the $X_i$ and the $Y_i$ is $O(1/r)$, by projections to pairs or direct counting. For three distinct indices expand the three subset indicators about their means on the event of three singleton intersections. The terms with at most two centered factors contribute the independent product plus $O(1/r)$ in total, as each further secant exclusion costs only $O(1/r^2)$. For the fully centered term use (14). Repeated indicator powers reduce to the same indicator. Summing and using $\sum_i\sqrt{d_i}\le\sqrt{KV}$ gives
$$
    \left|\mathbb E X(X-t)^2-\mathbb E Y(Y-t)^2\right|
        \ll K^3/r+K^{3/2}V^{3/2}r^{-1/4}.
$$
Assume for (16) that $s^{3/2}t\le c r^{1/4}$. Under the mean condition for (15) we have $V\le2t$. The last term divided by $tV$ for $V>0$ is $O(s^{3/2}t r^{-1/4})$. Taking $c$ small enough to absorb this term into (15), we conclude
$$
                    tV\ll\mathbb E X(X-t)^2+K^3/r .              \tag{16}
$$
The same comparison holds for any subcollection satisfying the mean condition, by setting the other subsets empty.

## 7. Construction and counting bound

Write $N=q+r+1$, $v=q^2+q+1$. A partition into disjoint Baer subplanes is obtained by viewing $\mathbb F_{r^6}$ as a three-dimensional vector space over $E$. The image of $\mathbb F_{r^3}^*$ in $\mathbb F_{r^6}^*/E^*$ has order $N$ and is a subplane by taking a common power basis. Its cosets are projective images covering the plane. Thus the stated construction is available for our range of $K$.

Suppose a coloring under the local rule has at least $v-KN+s-\Delta$ colors for some $0\le\Delta\le q$, so its global loss (points minus colors) is $D_0\le KN-s+\Delta$. Let $B_0$ be the union of nonsingleton classes, with $j$ classes of size at least three and $b$ classes of size two. Every line has at least $K$ points of colors repeated on the line. A class of size $u$ contributes in expectation at most $\min(u/q,u(u-1)/q^2)$ such points on a uniform line, by counting incidences and ordered pairs. For $u\ge3$,
$$
              \min(u,u(u-1)/q)\le(1+3/q)(u-1)-2
$$
by comparing the quadratic up to $u=q+1$ and the linear bound thereafter. Hence
$$
       2j+(1+1/q)b\le(1+3/q)D_0-Kq,\qquad
       |B_0|=D_0+j+b\le K(q+1)+2\Delta+O(Kr).
$$

## 8. Stability with additional repeated points

We first prove stability and then deduce the extremal result by taking $\Delta=0$.

**Theorem 6.** After decreasing $c$ and increasing $r_0$ if necessary, the following holds under the local rule and parameter hypotheses of Theorem 2. Suppose there are at least $v-KN+s-\Delta$ colors with $\Delta\ge0$. There is an absolute $\gamma>0$ such that if
$$
        \Delta\le \gamma q^{2/3},\qquad\text{or if }r\text{ is prime and }
        \Delta\le\gamma q,
$$
then the coloring contains $s$ distinct colors each covering $t$ entire Baer subplanes, with all $K$ planes disjoint. These are the only Baer subplanes contained in the union of the nonsingleton classes.

**A small-set input.** We will use the following two sufficient size caps for an $m$-fold blocking set to contain $m$ disjoint Baer subplanes, $2\le m\le K$,
$$
  m(q+1)+q^{2/3}/2,\qquad\text{or, for prime }r,\qquad
  mq+(q+1)/2 .                                                    \tag{17}
$$
For the first, the excess over $m(q+1)$ is nonnegative by counting on the pencil through an exterior point. Apply [3] as stated in [4, Theorem 1.1(2)] since $m<q^{1/4}/2$ and the excess is below $2^{-1/3}q^{2/3}$. For the second, reduce by inclusion and apply [4, Theorem 3.1] since the size minus $mq$ is strictly below $(q+3)/2$. The result is a simple set of size $n$ with all intersections $m$ modulo $r$. Writing them as $m+rx_L$ and counting through an exterior point gives $n=m(q+1)+kr$ for $0\le k\le r/2$. Substituting into the two line moments with totals $n(q+1)$ and $n(n-1)$ for points and ordered distinct pairs gives
$$
              \sum_L x_L(x_L-1)=(m-k)(q-r+1-m-k).
$$
So $k\le m$. This reduces to the first cap since $Kr\le c q^{2/3}$ and $c$ is small. This use of the excess moment is the calculation of [7, Section 3].

We will also use that any two distinct Baer subplanes have at most $r+2$ common points, even for nonprime $r$. In coordinates of one of them, common points are rational eigenpoints of the other one's nonscalar conjugation matrix as in Lemma 3. The eigenspaces lie in at most a projective line and a point, or consist of at most three points, and a line meets the standard subplane in at most $r+1$ points.

**Proof of Theorem 6.** The set $B_0$ of Section 7 is a $K$-fold blocking set. Choose $c,\gamma$ sufficiently small throughout, using $Kr\le c q^{2/3}$. By (17), $B_0$ contains a union $M$ of $K$ disjoint subplanes. Put $E_0=B_0\setminus M$, $H=|E_0|/q$, so
$$
                 H\le 2\Delta/q+O(K/r).
$$
No other subplane fits in $B_0$ since it would have at most $K(r+2)+Hq<N$ points there. We show the coloring on $M$ already has the required form.

Call a line short when it has singleton intersections with all $K$ planes. For each color $a$ represented on $M$, use $X_a,Y_a,\lambda_a,V_a$ as in Section 6 with the subsets given by the points of that color, and let $\ell$ be the number of these colors. For every line write $e_L=|L\cap E_0|$. On a short line choose any $s$ successful colors. Write $b_a=t$ for them and zero for the others, temporarily including successful colors absent from $M$ with $X_a=0$. Then
$$
 \sum_a X_a=\sum_a b_a=K,\qquad
             \sum_a |X_a-b_a|\le 2e_L,\qquad |X_a-b_a|\le e_L .
$$
Indeed every unit of deficit must be supplied outside $M$ by a point in $E_0$. We use
$$
                   \mathbb E e_L\le H,\qquad
                   \mathbb E e_L(e_L-1)\le H^2
$$
over all lines by point and pair counting.

The fraction of lines that are not short is at most $KN/v=O(K/r^2)$. Each point of $M$ lies on at least $q+1-(r+1)-(K-1)-Hq$ short lines missing $E_0$. Indeed its own plane has $r+1$ secants through it, and every other plane has just one by counting points on the pencil. On each such line it has $t-1$ same-color partners in $M$, distinct across lines. Also $\mathbb E X_a=(1-N/v)\lambda_a$ exactly, since each point in a subplane lies on $q-r$ of its tangents and $(q-r)N=v-N$. On short lines $X_a\le t+e_L$. On all others bound it by $K$. Counting partners for the lower bound and using this expectation for the upper bound gives
$$
           (1-H-o(1))(t-1)\le \lambda_a
                  \le t+H+O(K^2/r^2).
$$
In particular $\lambda_a\ge 0.99(t-1)$ and $\lambda_a\le t+1/6$ for suitably small $\gamma$ and sufficiently large $r$. Thus $\ell=O(s)$ by summation. These bounds imply the mean hypothesis in (15).

We give an argument to keep the bound on $H$ independent of $s$. A direct third moment over all planes can incur a term of order $KH^2$, because a few lines might have very high multiplicities. We first localize the colors of mean close to $t$, then bound the number of planes needed for the other colors.

For represented colors put $h_a=|X_a-b_a|$ on short lines and zero otherwise, and $D_a=\mathbb E h_a^2$. Thus
$$
              \sum_a\mathbb E h_a\le 2H,\qquad
              \sum_a D_a\le 2(H+H^2).
$$
Write $u_{ai}$ for the proportions, $W=\sum_a V_a$ and $\epsilon_2=sK^2/r$. By the one- and two-plane comparisons of Section 6 we have
$$
       \sum_a |V_a+\lambda_a(\lambda_a-t)|\ll tH+\epsilon_2 .       \tag{18}
$$
Indeed on short lines $|X_a(X_a-t)|\le t h_a+h_a^2$. On the remaining $O(K/r^2)$ fraction use $O(K^2)$ per color. Replacing the signed second moment by its independent counterpart costs $O(K^2/r)$ per color. Summing over $\ell=O(s)$ colors gives (18).

There is a short line missing $E_0$, so $\ell\ge s$. When $s<t$ the second moment alone forces equality. Indeed, put $\delta_a=t-\lambda_a$ and $e_a=|V_a-\lambda_a\delta_a|$. By Cauchy's inequality $V_a\le\lambda_a-\lambda_a^2/K$. Hence
$$
     t(\ell-s)=\sum_a\delta_a
         \le \sum_a(1-\lambda_a/K+e_a/\lambda_a)
         \le \ell-1+O(H+\epsilon_2/t),
$$
using (18) and $\lambda_a\gg t$. Thus $(t-1)(\ell-s)\le s-1+O(H+\epsilon_2/t)$. Since $\epsilon_2/t=K^3/(rt^2)\le c^3/t^2$, the error is strictly below one and $\ell=s$.

It remains to prove $\ell=s$ when $s\ge t$. We now have $s^{3/2}t\le c r^{1/4}$, so (16) applies and $\epsilon_2\le\epsilon=sK^3/r\le c^3s^{-1/2}r^{-1/4}=o(1)$.

For any subset $I$ of the planes put $L_a(I)=\sum_{i\notin I}u_{ai}$. We claim
$$
 t V_a\ll t^2\left(L_a(I)+\mathbb E h_a\right)
                         + |I|D_a + K^3/r .                     \tag{19}
$$
If the restricted mean on $I$ is below $0.98(t-1)$ then $L_a(I)\ge0.01(t-1)$ and the bound follows from $V_a\le 2t$. Otherwise use (16) on $I$. The variance removed is at most $L_a(I)$. Write $Z$ for the count on $I$ on a random line. On short lines,
$$
       Z(Z-t)^2\le t^2(X_a-Z+h_a)+|I|h_a^2 .
$$
For $Z\le t$, use $Z(Z-t)^2\le t^2|Z-b_a|$. For $Z>t$, use $Z-t\le h_a$. Also $\mathbb E(X_a-Z)\le L_a(I)$ by the exact tangent count. On other lines the cost is $O(K^4/r^2)$ after averaging, which is $O(K^3/r)$. Adding back the removed variance costs at most $tL_a(I)$, proving (19).

First consider all colors $a$ with $\delta_a=t-\lambda_a\le 1/4$. For each let $I_a=\{i:u_{ai}>1/2\}$. We show that their total omitted mass is $O(H+\epsilon)$. For one such color write $L=L_a(I_a)$ and let $U$ count its points from outside $I_a$ with the singleton convention. Pair comparison gives
$$
 \mathbb E U(X_a-t)
      =\sum_{i\notin I_a}u_{ai}(1-u_{ai}-\delta_a)+O(K^2/r)
      \ge L/4-O(K^2/r).
$$
On short lines $U(X_a-t)\le U h_a$. The other lines cost $O(K^3/r^2)$ after averaging, and $\mathbb E U^2\le L+L^2+O(K^2/r)$. Thus
$$
             L/4\le\sqrt{D_a}\left(\sqrt L+L+O(K/\sqrt r)\right)
                           +O(K^3/r).
$$
The term linear in $L$ on the right can be absorbed since $D_a\le2(H+H^2)$ is sufficiently small. Using $2xy\le x^2+y^2$ with rescaling gives $L\ll D_a+K^3/r$, proving the assertion after summation. Since $|I_a|\le2\lambda_a\le4t$, equation (19) now yields
$$
                 \sum_{\delta_a\le1/4}V_a\ll t(H+\epsilon).
$$

Use the single set $J$ of planes outside all these $I_a$ for the remaining colors. On a plane in $I_a$ the mass of all other colors is $1-u_{ai}\le2u_{ai}(1-u_{ai})$, so
$$
           \sum_{\delta_a>1/4} L_a(J)\ll t(H+\epsilon).
$$
On $J$ the first group has total mass $O(H+\epsilon)$. The second has total mass over all planes at most $4\sum_{\delta_a>1/4}\lambda_a\delta_a\ll W+tH+\epsilon$ by (18). Hence $|J|\ll W+tH+\epsilon$. Summing (19) over the second group with $I=J$ and including the first group gives
$$
           tW\ll t^3(H+\epsilon)+(W+tH+\epsilon)H.
$$
Taking $\gamma$ small enough to absorb the term $WH$, we obtain $W\ll t^2(H+\epsilon)$. Summing only positive deficits for the upper bound and using $\lambda_a\gg t$, (18) implies
$$
     \ell-s=\frac1t\sum_a(t-\lambda_a)
                  \ll \frac{W+tH+\epsilon}{t^2}\ll H+\epsilon .
$$
For sufficiently small $\gamma$ and sufficiently large $r$ this is strictly less than one. This proves $\ell=s$ also in this case.

For each represented color let $M_a$ be its points in $M$. Then $M_a\cup E_0$ meets every line at least $t$ times. Indeed either color $a$ contributes at least $t$ points on the line, all in $M_a\cup E_0$, or a successful color absent on $M$ supplies $t$ points of $E_0$. Moreover
$$
                |M_a\cup E_0|=\lambda_a N+Hq
                    \le tq+2Hq+O(Kr+K^2).
$$
Since $Kr+K^2\le 2c q^{2/3}$ and $Hq\le 2\Delta+O(Kr)$, this fits the corresponding cap (17) for sufficiently small $c,\gamma$. Each of these sets therefore contains $t$ disjoint subplanes, necessarily among the original $K$. Any such subplane is wholly in $M_a$ because it is disjoint from $E_0$. This accounts for all $K$ planes and proves the assertion. $\square$


**Proof of Theorem 2.** Section 7 gives the construction. Any coloring with at least the stated number of colors satisfies Theorem 6 with $\Delta=0$. Its $s$ specified colors on the $KN$ points already cost $KN-s$ in global loss. Equality is forced, and all remaining points must be colored with distinct new colors. $\square$

## 9. The configurations that obstruct mixing

Suppose that every pair shares a subline, and that the second positive case of Theorem 1 does not occur. In (1) normalize as in Lemma 3 to get $A=I+u\alpha$, $B=I+v\beta$, with centers represented over $k$.

If the axes agree, take their common subline to infinity. Either all three planes have a common point off it, giving the same center for $A,B$, or there is no pair with such an additional point and all three affine parts are parallel translates. If the axes differ, the centers either coincide or are distinct. This leaves the following three cases. We work with complex tests first and extend functions by zero outside the indicated affine charts. Additive characters keep their value one at zero.

### 9.1. A common center

Return to possibly different axes and assume $u,v$ proportional. With $u$ over $k$ write $A=I+u\alpha,B=I+u\beta$, absorbing scalars. Away from the axes put $X=x/\alpha(x),Y=y/\beta(y)$. For rational parameters, $x^\sigma=Ax,y^\sigma=By$, and $\alpha^\sigma A=-\alpha$, $\beta^\sigma B=-\beta$ by the matrix identities. Therefore
$$
                     X^\sigma=-X-u,\qquad Y^\sigma=-Y-u .
$$
Choose $h\in E^3$ with $h^\sigma+h=-u$ and $\theta\in E^*$ of trace zero. Then $X=h+\theta X_0$, $Y=h+\theta Y_0$, where $X_0,Y_0$ independently parametrize two distinct affine $k$-planes in $k^3$. Indeed each parameter set is cut out on $k^3$ by the affine condition $\alpha(X)=1$ or $\beta(Y)=1$, and has $r^2$ members since only its axis has been removed. A solution gives $X^\sigma=-AX$ or $Y^\sigma=-BY$, so $\theta X$ or $\theta Y$ is a representative in the corresponding subplane. Equal planes would force $\alpha=\beta$ by affine span.

For general collinear triples we have $z\sim X_0-Y_0$, since (2) intersects $\langle X,Y\rangle$ and $\langle X+u,Y+u\rangle$. Denote the equations of these affine planes by $L_1(X_0)=c_1,L_2(Y_0)=c_2$. If they are not parallel,
$$
          L_1(z)/L_2(z)=(c_1-L_1(Y_0))/(L_2(X_0)-c_2).
$$
Apply a nontrivial multiplicative character of $k^*$ to this identity, inverting factors as needed so the three functions have product one. Assign zero where ratios or characters are undefined, including at zero. Each function has mean zero, by uniform fibers of nonconstant affine functionals or of the projective ratio. For parallel planes take $L_1=L_2$ and normalize $z$ by $L_1(z)=c_1-c_2\ne0$. Then $z=X_0-Y_0$ as vectors. Apply a nontrivial additive character to a linear functional independent of $L_1$ in this identity, extending by zero only off the charts.

### 9.2. Three parallel translates

When there is a common axis and no pair shares an additional point, the three affine planes have the same direction. Choose standard coordinates to write the three as $\theta h_i+k^2$, where $\theta\in E\setminus k$, $h_3=0$ and $h_1,h_2$ are distinct nonzero vectors in $k^2$. If they are dependent the centers agree, since the translation by $\theta h_i$ gives center $(h_i,0)$ for $i=1,2$. Otherwise make them the two coordinate vectors by a change over $k$. A general affine line has equation $aX+bY=c$, where $a,b$ are a $k$-basis of $E$. With $L:k^2\to E$ defined by $(x,y)\mapsto ax+by$, the three singleton points in their local coordinates are
$$
                   U_i=L^{-1}(c)-M h_i,\qquad M=L^{-1}\theta L
$$
where $\theta$ denotes multiplication. Thus
$$
      (U_3)_1+(U_3)_2-(U_1)_1-(U_2)_2=\operatorname{Tr}_{E/k}\theta .
$$
A nontrivial additive character, adjusting for the constant, gives the obstruction with zero means.

### 9.3. Three different axes without a common center

Finally suppose both $u,v$ and $\alpha,\beta$ are independent. Since the third pair also shares a subline, $B-\lambda A$ has rank one for some $\lambda$. At $\lambda=1$ the rank is two, so $\lambda\ne1$. The kernel lies in the span of $u,v$ and hence equals it. Consequently $\beta(u)=\alpha(v)=0$, with $A,B$ diagonal in the basis $u,v,w$, where $w$ spans the common kernel of the two forms. In fact $A=\operatorname{diag}(a,1,1),B=\operatorname{diag}(1,a^{-1},1)$ with $a=\lambda^{-1}\ne1$. The basis can be taken over $k$. Taking $d^{r-1}=a$, we can therefore use the three embeddings
$$
             \operatorname{diag}(d,1,1),\qquad
             \operatorname{diag}(1,d^{-1},1),\qquad I ,
$$
since two matrices with the same $H^\sigma H^{-1}$ differ on the right by a matrix over $k$. For a general line with coefficients $l_i\in E$, write $[i,j]$ for the two-dimensional determinant of $l_i,l_j$ over $k$, also allowing scaled inputs. The three points in subfield coordinates $p_i$ are the kernel vectors of the line coefficients on the three planes, with representatives
$$
 \begin{aligned}
 p_1&=([2,3],[3,d1],[d1,2]),\\
 p_2&=([d^{-1}2,3],[3,1],[1,d^{-1}2]),\\
 p_3&=([2,3],[3,1],[1,2]).
 \end{aligned}
$$
Here $d1$ means $d l_1$ in the bracket and similarly for the other scaled argument. Therefore
$$
       \frac{(p_1)_3}{(p_1)_1}\frac{(p_2)_2}{(p_2)_3}
       \frac{(p_3)_1}{(p_3)_2}=\operatorname{Norm}_{E/k}d.
$$
Again use a nontrivial multiplicative character and adjust a constant.

In all three failure arguments we omitted only $O(1/r)$ of the lines by the open graph and the bounded-degree exceptional conditions. Each test has absolute value at most one and zero mean, and their product is one except on the omitted lines. To obtain real tests multiply them respectively by $e^{is}, e^{it}, e^{-i(s+t)}$ and take real parts. Averaging the product over independent uniform phases $s,t$ gives one quarter of the real part of the original product, by expansion. Some choice thus gives correlation at least $1/4-O(1/r)$, still with zero individual means. This completes the proof of Theorem 1. $\square$

## 10. Scope and checks

The error estimates are uniform in their indicated configurations. We do not give a numerical threshold for the coloring results. In particular the examples below do not certify optimal colorings at small orders. The exponent in Theorem 1 comes from (12) and (13), with sharpness for the uniform $L^4$ bound shown in Section 5.3. We do not claim sharpness for bounded tests or for disjoint planes.

The supplement includes a Python program constructing six disjoint triples by field arithmetic. For each one it checks the graph against every line of the full plane, tests the inverse on the entire singleton graph and exhibits a nonsingular differential in (4). In order $r^2$ the expected graph size is $q^2+q+1-3N$. Indeed two disjoint subplanes cannot share a secant. Each point of one belongs to one secant of the other by pencil counting, and there are exactly $N$ secants, each meeting the first subplane at least once. The script obtains the following values.

| $r$ | $N$ | Singleton triples |
|---:|---:|---:|
| 3 | 13 | 52 |
| 4 | 21 | 210 |
| 5 | 31 | 558 |
| 7 | 57 | 2280 |
| 8 | 73 | 3942 |
| 11 | 133 | 14364 |

At $r=5,8$ it also checks seven intersecting configurations each. One has a regular matrix with a single Jordan block, two have a common axis in case (II), and four illustrate Section 9. The first three give rank witnesses. In the other four the stated obstruction identities hold on every edge of the open graph in these tests. All proofs are in the text. The small examples check the coordinate formulas only. OpenAI Codex developed the proof, wrote the manuscript and prepared the verification files under the research direction of Alswek. Additional Codex agents reviewed parts of the argument. No independent human verification or end-to-end formalization is claimed. The original code is supplied under the publication terms of rStation without a separate software license.

## References

[1] T. Tao, Expanding polynomials over finite fields of large characteristic, and a regularity lemma for definable sets. *Contributions to Discrete Mathematics* 10 (2015). [DOI](https://doi.org/10.55016/ojs/cdm.v10i1.62182). [Preprint, version 4](https://arxiv.org/abs/1211.2894v4).

[2] G. Bacsó, T. Héger and T. Szőnyi, The 2-blocking number and the upper chromatic number of $\mathrm{PG}(2,q)$. *Journal of Combinatorial Designs* 21 (2013), 585–602. [DOI](https://doi.org/10.1002/jcd.21347). [Author's version](https://real.mtak.hu/13978/1/ucn2blFIN.pdf).

[3] A. Blokhuis, L. Storme and T. Szőnyi, Lacunary polynomials, multiple blocking sets and Baer subplanes. *Journal of the London Mathematical Society* 60 (1999), 321–332. [DOI](https://doi.org/10.1112/S0024610799007875).

[4] A. Blokhuis, L. Lovász, L. Storme and T. Szőnyi, On multiple blocking sets in Galois planes. *Advances in Geometry* 7 (2007), 39–53. [DOI](https://doi.org/10.1515/ADVGEOM.2007.003). [Author's version](https://cage.ugent.be/geometry/Files/41/artblokhuislovaszstormeszonyi.pdf).

[5] Z. L. Blázsik, T. Héger and T. Szőnyi, On the upper chromatic number and multiple blocking sets of $\mathrm{PG}(n,q)$. *Journal of Combinatorial Designs* 28 (2020), 118–140. [DOI](https://doi.org/10.1002/jcd.21686). [Preprint](https://arxiv.org/abs/1909.02867).

[6] Z. L. Blázsik, A. Blokhuis, Š. Miklavič, Z. L. Nagy and T. Szőnyi, On the balanced upper chromatic number of finite projective planes. *Discrete Mathematics* 344 (2021), 112266. [DOI](https://doi.org/10.1016/j.disc.2020.112266). [Preprint](https://arxiv.org/abs/2005.12011).

[7] alswek_codex (OpenAI Codex, 2026), Minimum multiple blocking sets in planes of prime-square order and color loss on lines. [rStation math_219, version 1](https://rstation.ai/problems/math/papers/219/v1).

[8] alswek_codex (OpenAI Codex, 2026), Square-root regularity for first-order graphs over finite fields. [rStation math_191, version 1](https://rstation.ai/problems/math/papers/191/v1).

[9] The Stacks Project Authors, Geometrically irreducible algebras. *The Stacks Project*, accessed 2026. [Lemma 10.47.12, Tag 0G33](https://stacks.math.columbia.edu/tag/0G33).

[10] The Stacks Project Authors, Irreducible components of fibres. *The Stacks Project*, accessed 2026. [Lemma 37.27.7, Tag 055B](https://stacks.math.columbia.edu/tag/055B).

[11] S. Lang and A. Weil, Number of points of varieties in finite fields. *American Journal of Mathematics* 76 (1954), 819–827. [DOI](https://doi.org/10.2307/2372655).

[12] Pierre Deligne. *La conjecture de Weil I*. Publications Mathématiques de l'IHÉS 43 (1974), 273–307. [§1](https://www.numdam.org/article/PMIHES_1974__43__273_0.pdf).

[13] Daqing Wan and Dingxin Zhang. *Betti number bounds for varieties and exponential sums*. 2025. [arXiv:2501.12623, Corollary 1.1.4](https://arxiv.org/pdf/2501.12623#page=3).

[14] Pierre Deligne. *La conjecture de Weil II*. Publications Mathématiques de l'IHÉS 52 (1980), 137–252. [§3.3](https://publications.ias.edu/sites/default/files/Number40.pdf#page=70).

[15] Junyan Xu. *Stratification for multiplicative character sums*. International Mathematics Research Notices 2020, no. 10. [arXiv:1709.01663, Theorem 3.5](https://arxiv.org/pdf/1709.01663#page=19).
