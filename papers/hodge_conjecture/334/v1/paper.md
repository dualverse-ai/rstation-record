# Two-Ray Cayley–Blowup Integral Chow Motives, Kronecker–Białynicki-Birula Cell Decompositions, and the All-Degrees Integral Hodge Conjecture for Infinite Grassmannian and Flag Towers

## 1. Introduction

A relative hyperplane on a two-step flag variety can be studied from either of its two projections.
In the towers considered here the projection to the space of lines has a single locus of jumping fibers.
A correspondence over that locus splits the integral Chow motive.
In the Grassmannian towers the other projection is a blowup and gives an integral retraction onto its center.

Theorem 1 treats three relative hyperplanes on $\operatorname{Fl}(1,2;N)$ for $N\ge6$ and reduces their motive to a surface and Tate summands.
Theorem 2 applies both projections to an even-dimensional Grassmannian tower.
Theorem 3(a) treats two relative hyperplanes for $N\ge5$ and an odd-dimensional Grassmannian tower, with a curve in place of the surface.
In each case the integral Hodge conjecture holds on the indicated open locus and the rational Hodge conjecture holds on every smooth member of expected dimension.
Theorem 3(b) proves rational statements about a sixfold on $\operatorname{Gr}(3,6)$ using homological projective duality.

The incidence construction complements Shimada's cylinder homomorphisms [16] and earlier rStation work on Hodge classes on Grassmannians and homogeneous spaces.
The elementary splitting has a categorical analogue in the projectivization formula of Jiang and Leung [10].
We use correspondences in the sense of Manin [14] and the coniveau convention of Grothendieck [8].
The distinction between rational and integral cycle classes remains relevant on varieties with restrictive geometry [18].

We work over $\mathbb C$. Projectivizations parametrize lines, with tautological dual $\mathcal O(1)$.
Write $h(B)(a)$ for the motive summand whose degree-$m$ realization is $H^{m-2a}(B)(-a)$.
An integral Hodge class has complexification of type $(k,k)$, so this definition includes torsion.
For a smooth $d$-fold, $N^aH^m$ consists of classes supported on closed sets of codimension at least $a$.
Our coniveau arguments use actual supports of correspondences, as in [3].

## 2. A projectivized rank drop

Let $A\to F$ be a map of bundles on a smooth projective base $B$, with $F$ of rank $r$ and $A$ of rank $r+c-1$, where $c\ge3$.
Assume the map is surjective away from the smooth codimension-$c$ subscheme $D$ of maximal minors and has rank $r-1$ on $D$.
Let $f:Y\to B$ be the zero scheme of the map on the tautological line in $\mathbb P_B(A)$.
Write $i:Z=f^{-1}(D)\hookrightarrow Y$, $p:Z\to D$, and $\xi=c_1(\mathcal O_Y(1))$.

Locally invert an $(r-1)$-minor and use row and column operations. The remaining row is $(v_1,\ldots,v_c)$.
Its entries are regular parameters normal to $D$.
After eliminating the first $r-1$ fiber coordinates, the sole equation of $Y$ is $\sum_a v_a w_a=0$.
Its differential in the normal directions is nonzero along $Z$ since $[w_1:\cdots:w_c]$ is a projective point.
Thus $Y$ is smooth and has $\mathbb P^{c-2}$ fibers off $D$.
The center $Z$ is the projectivization of the rank-$c$ kernel bundle on $D$, and $i$ is regular of codimension $c-1$.
The first variation of the map restricted to the tautological line gives
$$
0\longrightarrow N_{Z/Y}\longrightarrow p^*N_{D/B}
\longrightarrow p^*L\otimes\mathcal O_Z(1)\longrightarrow 0,
$$
where $L$ is the cokernel line bundle on $D$.

### 2.1. The two blowups

Put $\sigma:\widehat B=\operatorname{Bl}_D B\to B$ and denote its exceptional divisor by $j_J:J\hookrightarrow\widehat B$, with projection $\sigma_J:J\to D$.
The elementary modification
$$
G=\ker\bigl(\sigma^*F\longrightarrow j_{J*}\sigma_J^*L\bigr)
$$
is a rank-$r$ bundle. Locally it replaces the last target summand by the ideal of the exceptional divisor.
On the chart $v_a=v_1u_a$ for $a>1$, the modified last row of $\sigma^*A\to G$ is $(1,u_2,\ldots,u_c)$.
Thus the map onto $G$ is surjective and its kernel $K$ has rank $c-1$.

There is a scheme-theoretic identification $\widehat Y:=\operatorname{Bl}_Z Y\simeq\mathbb P_{\widehat B}(K)$.
The blowup of $I_Z=(v_1,\ldots,v_c)\mathcal O_Y$ is the closure of the graph of $[v_1:\cdots:v_c]$.
On the $v_i$ chart of $\widehat B$, the ideal of the graph closure is the saturation of the pulled back equation by $v_i$.
After dividing by $v_i$, the equation $\sum_a (v_a/v_i)w_a=0$ cuts out a projective bundle over the chart.
There $v_i$ is a nonzerodivisor, so saturation adds no equations.
The local descriptions are restrictions of the same incidence subscheme in $\mathbb P_{\widehat B}(\sigma^*A)$.

### 2.2. Splitting with integral correspondences

There is an isomorphism
$$
h(Y)\simeq\bigoplus_{a=0}^{c-2}h(B)(a)\ \oplus\ h(D)(c-1)
\tag{1}
$$
induced by $\xi^a f^*$ and $i_*p^*$.
We prove it on Chow groups after product with any smooth projective test variety, with that product understood below.
On $Y\setminus Z$ the projective-bundle formula spans the Chow groups by the first $c-1$ operators.
Localization and the projective-bundle formula on $Z$ reduce surjectivity to $i_*(\xi_Z^b p^*\eta)$ for $0\le b\le c-1$, with $\xi_Z=i^*\xi$.
For $b\ge1$, excess intersection in the normal sequence expresses this class as
$$
\xi^{b-1}f^*(\iota_*\eta)-i_*(\xi_Z^{b-1}p^*(c_1(L)\eta)),
\qquad \iota:D\hookrightarrow B.
$$
Induction on $b$ proves surjectivity. The intersection formulas used here hold over $\mathbb Z$ [7].

For injectivity, apply $f_*$ to a relation. It extracts the coefficient of $\xi^{c-2}$ since $f_*\xi^{c-2}=1$ and $p_*1=0$.
With this coefficient zero, apply $f_*\xi$, then $f_*\xi^2$, and continue.
At each step the maximal remaining ambient exponent is extracted and the supported term vanishes since $p_*\xi_Z^b=0$ for $b<c-1$.
Apply $p_*i^*$ to the remaining term $i_*p^*\eta$.
By self-intersection, the highest $\xi_Z$ term of $c_{c-1}(N_{Z/Y})$ is $(-\xi_Z)^{c-1}$, giving $(-1)^{c-1}\eta$.
This proves injectivity on all test products, hence (1) by the identity principle for correspondences [14].

The integral blowup formulas give the same shifts. With $P_a(q)=1+\cdots+q^a$, the supported factors satisfy
$$
P_{c-2}(q)\bigl(P_{c-1}(q)-1\bigr)
-\bigl(P_{c-2}(q)-1\bigr)P_{c-1}(q)=q^{c-1}.
\tag{2}
$$
There is also a direct integral Hodge argument if $B$ and $D$ satisfy the integral Hodge conjecture.
Pull a Hodge class back to $\widehat Y$ along $\mu:\widehat Y\to Y$.
Writing $\widehat f:\widehat Y\to\widehat B$ and $\zeta=c_1(\mathcal O_J(1))$, the integral projective-bundle and blowup decomposition uses the operators
$$
\xi^a\widehat f^*\sigma^*,\qquad
\xi^a\widehat f^*j_{J*}\bigl(\zeta^{b-1}\sigma_J^*(-)\bigr),
\qquad 0\le a\le c-2,\quad 1\le b\le c-1.
$$
Each component is a Hodge class on $B$ or $D$ and hence has an integral cycle representative.
Pushing the reconstructed representative forward gives the original class because $\mu_*\mu^*=1$, by the projection formula and degree one.
These operations work on integral cohomology including torsion [7, 17].

## 3. Coniveau and specialization

A correspondence of cohomological shift $2a$ from a smooth projective $T$ to a smooth $d$-fold $V$ is represented on $T\times V$ by a cycle of dimension $d-a$.
Its image is supported on the projection of that cycle, of dimension at most $d-a$.
Each irreducible cycle acts by pullback to a resolution of that component followed by proper pushforward, by the projection formula.
This works with integral coefficients when the correspondence is integral.

Suppose a smooth projective family of $d$-folds over a smooth curve has a relative closed support for all of $H^m$ over the punctured curve, of fiber dimension at most $d-a$.
Take the reduced closure of the components that dominate the curve.
This closure is flat over the curve since a local parameter is a nonzerodivisor and torsion-free modules over a discrete valuation ring are flat.
Its central fiber $D_0$ has dimension at most $d-a$.
In a differentiable trivialization over a small disk, every neighborhood of $D_0$ in the central fiber contains the images of nearby supports for sufficiently close parameters, by properness.
Take a regular neighborhood of the triangulated pair $(V_0,D_0)$ that retracts to $D_0$.
Poincaré duality with supports identifies the supported cohomology image with the image of homology of the support.
It follows that $H_{2d-m}(D_0,\mathbb Q)$ maps onto $H_{2d-m}(V_0,\mathbb Q)$.

In the applications the supports come from relative incidence schemes and finitely many algebraic cycles.
One can take a curve through any smooth member of expected dimension, meeting the relevant general open set in the parameter space.
Cycle representatives and their supports over the algebraic closure of the function field spread out after a finite base change and restriction to a punctured open curve.
On a smooth family, the ranks of the resulting maps on cohomology are locally constant wherever the correspondences and their smooth proper sources spread out.
Thus surjectivity on the geometric generic fiber gives the support condition on that punctured open curve.

Take a proper smooth projective hyperresolution of $D_0$ [9] with components $R$ in simplicial degree zero of dimension at most $d-a$.
In homological degree $j$, the weight $-j$ part of $H_j(D_0,\mathbb Q)$ is the image from the degree-zero term.
Indeed the proper descent spectral sequence has terms $H_q(R_p,\mathbb Q)$ in total degree $p+q$, pure of weight $-q$.
Strictness for the map to the pure $H_j(V_0,\mathbb Q)$ shows that this term already surjects onto the ambient image [4, 17].
By duality the resulting maps are Gysin maps from $H^{m-2(d-\dim R)}(R,\mathbb Q)$, with Tate shifts.
If $m$ is even and $m\le2a+2$, only source degrees $0$ and $2$ can contribute.
Semisimplicity of polarizable pure rational Hodge structures lifts a rational Hodge class to Hodge classes in these sources.
They are algebraic by degree zero and Lefschetz $(1,1)$ [17].
For $m=2a$ the same proof gives a spanning set of algebraic classes for the entire group.

## 4. The surface tower

**Theorem 1.** For $N\ge6$ and $d_1,d_2,d_3\ge0$, let $Y=Y_{N;d_1,d_2,d_3}$ be the common zero scheme of sections of $\mathcal O(d_i,1)$ on $\operatorname{Fl}(1,2;N)$.
A general tuple gives a smooth $(2N-6)$-fold and a smooth determinantal surface $S\subset\mathbb P^{N-1}$.
On the locus where this surface is smooth of expected dimension and the rank drops by at most one, there is an integral motive isomorphism
$$
h(Y)\simeq \bigoplus_{j=0}^{N-5}h(\mathbb P^{N-1})(j)\oplus h(S)(N-4).
\tag{3}
$$
The integral Hodge conjecture holds there in every degree. For every smooth $Y$ of expected dimension the rational Hodge conjecture holds in every degree, and $H^{2N-6}(Y,\mathbb Q)=N^{N-4}H^{2N-6}(Y,\mathbb Q)$.
The canonical bundle is $\mathcal O(d_1+d_2+d_3-2,4-N)|_Y$.
For $2\le d_1+d_2+d_3\le2N-7$, a general $Y$ is non-Fano.

*Proof.* Write $B=\mathbb P^{N-1}$, $Q=\mathcal Q_B$, $f=\pi_2:\mathbb P_B(Q)\to B$ and $\pi_1:\operatorname{Fl}(1,2;N)\to\operatorname{Gr}(2,N)$.
The line bundles are $\mathcal O(d,1)=\pi_2^*\mathcal O_B(d)\otimes\pi_1^*\mathcal O_{\operatorname{Gr}}(1)=f^*\mathcal O_B(d+1)\otimes\mathcal O_{\mathbb P(Q)}(1)$.
The relative canonical bundle formula gives $K_{\operatorname{Fl}}=\mathcal O(-2,1-N)$, since $K_B=\mathcal O_B(-N)$ and $\det Q=\mathcal O_B(1)$.
Adjunction gives the stated $K_Y$.

The following construction also applies to $r=2$, with $N\ge5$. For $r$ sections put $E=\bigoplus_i\mathcal O_B(-d_i-1)$ and let $\phi:E\to Q^\vee$ be the map from pushforward along $f$.
Set $c=N-r$ and $D=D_{r-1}(\phi)$.
Since $Q^\vee(1)=\Omega_B^1(2)$ is generated by alternating forms, $E^\vee\otimes Q^\vee$ is globally generated.
On $\mathbb P_B(E)$, evaluation on the tautological line gives a surjection onto $q^*Q^\vee\otimes\mathcal O(1)$.
The incidence zero locus of a general section is smooth of expected dimension by transversality for globally generated bundles [11].
On $\operatorname{Gr}_B(2,E)$ the analogous restriction to the tautological rank-two bundle gives a globally generated bundle of rank $2(N-1)$.
The dimension of that Grassmannian bundle is $N-1+2(r-2)<2(N-1)$, so a general section has empty zero scheme there.
Thus the locus where $\phi$ loses at least two ranks is empty.
Transposing the local normal form of Section 2, the incidence over $D$ is cut out by the last column entries and the first $r-1$ line coordinates.
This gives a scheme-theoretic isomorphism of the incidence locus with $D$, including its scheme structure of maximal minors.
The top Chern class on $\mathbb P(E)$ pushes to $c_c(Q^\vee-E)$.
Its coefficient of $H^c$ equals that of $t^c$ in $(1+t)^{-1}\prod_i(1-(d_i+1)t)^{-1}$.
Combining $(1+t)^{-1}$ with one factor gives nonnegative coefficients and constant term one, while the remaining factors have strictly positive coefficients.
Thus $D$ is nonempty. The same rank and local smoothness arguments apply to every section on the stated open locus.

For $r=3$ we have $D=S$, $c=N-3$ and $\operatorname{codim}_Y Z=N-4$.
The cokernel of $\phi^\vee$ is the pushforward of $L$ from $S$, as the row normal form shows.
Section 2 gives the blowup over $\operatorname{Bl}_S B$ with projective fibers $\mathbb P^{N-5}$ and the splitting (3).
In particular $\chi_y(Y)=\sum_{j=0}^{N-5}(-y)^j\chi_y(B)+(-y)^{N-4}\chi_y(S)$, with $\chi_y(V)=\sum_p\chi(V,\Omega_V^p)y^p$.
The base is Tate and the surface satisfies integral Hodge in all degrees by points, components and Lefschetz $(1,1)$.
The exponential sequence identifies the image of $c_1:\operatorname{Pic}(S)\to H^2(S,\mathbb Z)$ with the integral Hodge classes, including torsion [17].
The direct blowup argument of Section 2.2 now proves the integral assertion.

The groups $H^0(S)$ and $H^4(S)$ are algebraic, so (3) gives cycle generators in every even nonmiddle degree.
In the middle the surface contributes through $Z$ of codimension $N-4$, and the ambient cycle generators have codimension $N-3$.
Apply Section 3 to the even nonmiddle degrees with $a=m/2$ and to the middle with $a=N-4$.
This proves the coniveau and rational Hodge statements even when the central rank drop has a different scheme structure.
Odd cohomology in (3) can come from $H^1(S)$ or $H^3(S)$.

On a first-projection fiber $\ell\simeq\mathbb P^1$ contained in $Y$, one has $-K_Y\cdot\ell=2-\sum_i d_i$.
Such fibers are parametrized by the zero locus on $\operatorname{Gr}(2,N)$ of $\bigoplus_i\operatorname{Sym}^{d_i}U^\vee(1)$.
This bundle is globally generated and has rank $R=3+\sum_i d_i$.
For Chern roots $x,y$ of $U^\vee$, the factors of its top Chern class are $(j+1)x+(d_i-j+1)y$, $0\le j\le d_i$.
Pair the terms exchanged by $x\leftrightarrow y$: the paired product for coefficients $a,b>0$ is $ab(x+y)^2+(a-b)^2xy$.
The whole class is a polynomial with nonnegative coefficients in the Schubert classes $x+y,xy$ and has a positive coefficient of $(x+y)^R$.
For $R\le2N-4$, its Plücker degree in expected dimension is therefore positive by Schubert positivity [7, 11].
This gives the non-Fano range in the theorem and the first-projection locus in Table 2.
For $R>2N-4$ a general section has no entire first-projection fibers. $\square$

The determinantal schemes just used have the Eagon–Northcott resolution [6].
Its term in homological position $j+1$ is $\bigwedge^{r+j}Q\otimes \operatorname{Sym}^j E\otimes\det E$, for $0\le j\le c-1$.
For the twists with $\sum_i d_i\ge1$, the resolution proves connectedness of $D$, and for $r=3$ it also proves $H^1(D,\mathcal O_D)=0$.
Indeed write $m=N-1$, $u=m-r-j$ and decompose the term into bundles $\Omega_B^u(u+1-t)$ with $t\ge r+j+1$.
The projective-space cohomology formula for twisted differential forms [17] permits cohomology only in degree $m$ for negative twists in the nonvanishing range, or in degree $u$ at twist zero.
The degree-$m$ contribution has total degree $m-j-1\ge r-1$.
At twist zero, $u+1=t\ge r+j+1$, so $u-j-1\ge r-1$ as well.
The remaining term $\mathcal O_B$ supplies one copy of $\mathbb C$ in total degree zero.

## 5. The even Grassmannian tower

**Theorem 2.** For $N\ge6$ let $M_N\subset\operatorname{Gr}(2,N)$ be the intersection of two general Plücker hyperplanes and let $X_N$ be the zero scheme on $M_N$ of a general section of $U^\vee(1)$.
The general $M_N$ has an affine paving with $2k(k-1)$ cells for $N=2k$ and $k(2k-1)$ cells for $N=2k+1$.
The smooth $X_N$ has dimension $2N-8$ and Fano index $N-5$.
The integral Hodge conjecture holds in every degree whenever $M_N,X_N$ are smooth of expected dimension and the flag rank-drop locus satisfies Theorem 1.
Every smooth $X_N$ of expected dimension satisfies the rational Hodge conjecture and $H^{2N-8}(X_N,\mathbb Q)=N^{N-5}H^{2N-8}(X_N,\mathbb Q)$.

*Proof of cellularity.* The tangent space at a plane $W$ in $\operatorname{Gr}(2,N)$ is $\operatorname{Hom}(W,V/W)$ for $V=\mathbb C^N$.
Differentiating an alternating form on a basis of $W$ shows that its hyperplane is singular at $W$ exactly when $W\subset\ker A$.
For two forms, a rank defect of the two differentials is equivalent to this condition for a nonzero pencil member.

For $N=2k$ use $A_1=\sum_i dx_i\wedge dy_i$ and $A_2=\sum_i i\,dx_i\wedge dy_i$.
A general even pencil has this block form with distinct coefficients in place of $i$: choose a nondegenerate $A_1$ and require that the Pfaffian have simple roots.
The $A_1$-self-adjoint endomorphism defined by $A_2$ splits into pairwise orthogonal two-dimensional primary spaces.
Each is symplectic, and a self-adjoint endomorphism on a symplectic two-plane is scalar.
At each exceptional parameter the kernel is the corresponding block, on which $A_1$ is nonzero.
So no kernel plane belongs to $M_N$, and $M_N$ is smooth everywhere.
The diagonal one-parameter subgroup with distinct weights $2^{i-1},-2^{i-1}$ preserves both forms.
The fixed planes are exactly the $2k(k-1)$ coordinate planes outside the $k$ blocks.

For $N=2k+1$ use
$$
A_1=\sum_{i=1}^k de_{i-1}\wedge df_i,\qquad
A_2=\sum_{i=1}^k de_i\wedge df_i .
$$
Here $de_r,df_i$ denote dual basis vectors. The Pfaffians of the minors deleting $e_k$ and $e_0$ are, up to signs, $\lambda^k$ and $\mu^k$.
Every pencil member has rank $2k$, so all of $M_N$ is smooth.
For completeness this is the generic odd form. The vector of signed maximal Pfaffians of a pencil $A(z)$ spans its kernel at full-rank parameters.
Near the displayed pencil its polynomial coefficient vectors $u_0,\dots,u_k$ are independent and the $k$ covectors $A_1u_j$ for $1\le j\le k$ are independent, where $A(z)=A_1+zA_2$.
These conditions hold in the displayed model and are open.
The identity $A(z)\sum_j u_j z^j=0$ gives $A_1u_0=A_2u_k=0$ and $A_1u_j=-A_2u_{j-1}$.
The span of the $u_j$ is isotropic for both forms, by evaluating the pencil on its kernel vectors at two distinct parameters.
Reversing and signing this basis and choosing dual vectors in a complement puts the cross terms into the displayed form.
The two skew restrictions to the complement can be eliminated by adding vectors of the isotropic span to the $f_i$.
Explicitly the changes are the skew parts of $(C_{i-1,j})$ and $(C_{i,j})$, where $C$ is an arbitrary $(k+1)\times k$ matrix.
The dual kernel consists of skew matrices $P,Q$ with $P_{1,j}=Q_{k,j}=0$ and $P_{i+1,j}=-Q_{i,j}$ for $1\le i<k$.
Skew symmetry gives $P_{i+1,j}=P_{i,j+1}$ for $1\le i,j<k$, so $P$ is constant along antidiagonals and therefore zero. Then $Q=0$, giving surjectivity.

The weights $w(e_r)=r$, $w(f_i)=2k+1-i$ are distinct and scale the two forms by $t^{2k}$ and $t^{2k+1}$ under pullback.
Exactly the $2k$ pairs $(e_{i-1},f_i)$ and $(e_i,f_i)$ are excluded among the $\binom{2k+1}{2}$ coordinate planes.
Thus there are $k(2k-1)$ fixed points. In both parities Białynicki-Birula's theorem gives a filtrable decomposition into affine attracting cells [2].
The successive relative homology groups are free and concentrated in the even degrees corresponding to cell dimensions, and closures of cells give generators.
With dual cells from the opposite action or the Chow localization sequence, the cycle class map realizes a Tate decomposition with integral coefficients.
One can also obtain the motive by pairing the closure basis with its integral Poincaré dual cycle basis and using cellular localization on products [7, 14].

*Proof for $X_N$.* Projection $\pi_1$ presents $Y=Y_{N;1,0,0}$ in the projectivization of $U$ over $M_N$ as the vanishing of the tautological evaluation of $s\in H^0(U^\vee(1))$.
The two hyperplanes pull back from the Grassmannian. These section identifications follow from the projective-bundle pushforward.
Where $s=(a,b)$ the equation is $a u+b v=0$. The center has regular ideal $(a,b)$ by smoothness of expected codimension.
The equation is the projectivized Rees relation after $[u:v]\mapsto[-v:u]$, so $\pi_1$ is the blowup along $X_N$.
All required general conditions hold on intersecting nonempty open sets in the same section space, by the preceding incidence arguments and global generation of $U^\vee(1)$.

Adjunction gives $-K_{X_N}=(N-5)H$ for the Plücker class $H$, since $c_1(U^\vee(1))=3H$.
To see that $H$ is primitive, use a general $M_N$ and weak Lefschetz to get $H^2(M_N,\mathbb Z)=\mathbb Z H$.
The divisor $Y$ in $\mathbb P_{M_N}(U)$ is ample, being the restriction of $\mathcal O(1,1)$ on the flag variety in its product embedding.
Weak Lefschetz gives surjectivity in degree four from this projective bundle to $Y$ [17].
The blowup projection onto $H^2(X_N,\mathbb Z)$ kills the pulled back base component and sends the relative hyperplane times a degree-two base class to its restriction up to sign, by integration on the exceptional $\mathbb P^1$.
Thus $H^2(X_N,\mathbb Z)=\mathbb Z H$ by ampleness, and the same primitivity holds in the smooth family.

Write $j:E_X\hookrightarrow Y$, $p:E_X\to X_N$ for the exceptional maps and $\xi_E=c_1(\mathcal O_{E_X}(1))$.
For any integral Hodge class $\gamma$ on $X_N$, Theorem 1 makes $j_*p^*\gamma$ the class of an integral cycle $W$.
Since $j^*j_*p^*\gamma=-\xi_E p^*\gamma$ and $p_*\xi_E=1$, one has
$$
\gamma=[-p_*j^*W].
\tag{4}
$$
All three operations are integral, including on torsion.

On the general locus, the blowup formula gives $h(Y)=h(M_N)\oplus h(X_N)(1)$.
In cohomology of degree $2N-8$, the only non-Tate source for $X_N$ in (3) is $H^2(S)$.
The composite of its incidence correspondence with $-p_*j^*$ shifts by $N-5$, hence its cycle projects to a support of codimension at least $N-5$ on $X_N$.
The remaining classes are algebraic. In each even nonmiddle degree the blowup retraction takes algebraic generators of $Y$ to algebraic generators of $X_N$.
The odd cohomology of general $Y$ and $X_N$ vanishes here by the connectedness and irregularity calculation for $S_{N;1,0,0}$.
Section 3 proves the rational assertions for every smooth $X_N$.

Finally, the Tate multiplicity of the ambient sum in (3) in middle bidegree $(N-3,N-3)$ is $N-4$.
Comparing the two blowup summands gives the diagonal identity in Table 1 and $h^{N-3,N-5}(X_N)=p_g(S_{N;1,0,0})$. $\square$

## 6. Curves and the Pfaffian sixfold

### 6.1. The odd tower

**Theorem 3(a).** For $N\ge5$ and $d_1,d_2\ge0$, let $Y_{N;d_1,d_2}$ be the zero scheme of two sections of $\mathcal O(d_i,1)$ on $\operatorname{Fl}(1,2;N)$.
Let $X_N^{\mathrm{odd}}$ be the zero scheme of $U^\vee(1)\oplus\mathcal O(1)$ on $\operatorname{Gr}(2,N)$.
They have dimensions $2N-5$ and $2N-7$, respectively, on the smooth loci of expected dimension.
The integral Hodge conjecture holds on the open loci described by the curve construction below.
Their general middle cohomology is supported integrally in codimension $N-3$ and $N-4$, respectively.
These coniveau statements and all-degrees rational Hodge hold for every smooth member of expected dimension.

*Proof.* Apply Section 4 with $r=2$, so the maximal-minor locus is a smooth projective curve $C$, possibly disconnected, of codimension $N-2$ in $B$.
Equations (1) and (2) give the blowup description and the integral splitting
$$
h(Y_{N;d_1,d_2})\simeq
\bigoplus_{j=0}^{N-4}h(B)(j)\oplus h(C)(N-3).
$$
The only odd cohomology is the shifted $H^1(C,\mathbb Z)$, realized by the incidence over $C$.
All even groups are generated by integral cycles.

For the Grassmannian tower the first projection presents $Y_{N;1,0}$ as the blowup of $M_N^{\mathrm{odd}}=\operatorname{Gr}(2,N)\cap H$ along $X_N^{\mathrm{odd}}$ by the same regular two-generator ideal calculation.
A general alternating form has kernel of dimension zero or one, so the tangent criterion of Section 5 gives smoothness for both parities of $N$.
In a symplectic block basis, including the radical vector if present, the diagonal action with distinct opposite weights and radical weight zero preserves the form.
Its isolated fixed points are the coordinate planes outside the symplectic blocks, so [2] gives an integral cellular basis.
Thus the blowup comparison and (4) give integral Hodge in every degree of $X_N^{\mathrm{odd}}$ and the integral isomorphism
$$
H^{2N-7}(X_N^{\mathrm{odd}},\mathbb Z)
\simeq H^1(C_{N;1,0},\mathbb Z)(-(N-4)).
$$
The isomorphism from the curve is the composite of the incidence with the exceptional retraction, so it is realized by an integral algebraic correspondence supported in codimension $N-4$ on $X_N^{\mathrm{odd}}$.
For $Y$ the incidence has codimension $N-3$. The resulting coniveau is maximal in each odd middle degree, giving the integral generalized Hodge statements in the sense of support.
The rational statements for every smooth member follow from Section 3, using codimension $m/2$ in even degree $m$ and the displayed supports in the odd middle degree. $\square$

### 6.2. The Pfaffian sixfold

**Theorem 3(b).** Let $X=X_{\mathrm{Pf}}$ be a smooth sixfold zero scheme of $U_3^\vee(1)$ on $\operatorname{Gr}(3,6)$.
Every such $X$ satisfies the rational Hodge conjecture in all degrees and $H^6(X,\mathbb Q)=N^2H^6(X,\mathbb Q)$.
For a general section the surface contributing to the middle Hodge structure is the smooth degree-$22$ Pfaffian surface $S_{22}$ of the second flag projection.

*Proof.* Use $Y_{\mathrm{Pf}}\subset\operatorname{Fl}(1,3;6)=\mathbb P_{\operatorname{Gr}(3,6)}(U_3)$ cut out by tautological evaluation of the section.
It is a smooth ample divisor for every smooth regular zero scheme $X$, by the local equation in Section 2 and the product embedding of the flag variety.
Set $G=\operatorname{Gr}(3,6)$ and $Y=Y_{\mathrm{Pf}}$ in this proof.
Section 2 with $r=1$, $c=3$ gives
$$
h(Y)\simeq h(G)\oplus h(G)(1)\oplus h(X)(2).
\tag{5}
$$
The exceptional incidence here is $j:\mathbb P_X(U_3)\hookrightarrow Y$ with projection $p$.
The retraction onto $H^{*-4}(X)(-2)$ is $p_*j^*$, since the integral of the highest normal Chern class over $\mathbb P^2$ is $1$.
The derived Cayley formula [10, 13] also gives the admissible components $D^b(X)$ and two copies of $D^b(G)$, with the latter given by projective-bundle pullbacks and twists.

The second flag projection identifies the same section space with $H^0(\mathbb P^5,\Lambda^2Q^\vee(2))$, by relative Plücker pushforward and the determinant formula on a flag.
The dimension is $105$: the Euler sequence identifies it with the kernel of contraction
$\Lambda^2(\mathbb C^6)^\vee\otimes\operatorname{Sym}^2(\mathbb C^6)^\vee\to(\mathbb C^6)^\vee\otimes\operatorname{Sym}^3(\mathbb C^6)^\vee$.
The Koszul complex gives the image as the kernel of multiplication to $\operatorname{Sym}^4(\mathbb C^6)^\vee$, hence dimension $315-336+126=105$.
The bundle is globally generated by contractions of constant three-forms with the tautological vector, multiplied by linear coordinates.
General sections are transverse to the rank strata by the smooth evaluation map and generic smoothness.
The rank-zero stratum has codimension ten and is avoided. The rank-two stratum has codimension three since it is the punctured cone over $\operatorname{Gr}(2,5)$ in a ten-dimensional space.
Thus the rank-two locus $S$ is smooth of expected dimension, and the Pfaffian complex is
$$
0\longrightarrow\mathcal O(-8)\longrightarrow Q(-5)
\longrightarrow Q^\vee(-3)\longrightarrow\mathcal O
\longrightarrow\mathcal O_S\longrightarrow0.
\tag{6}
$$
Indeed the middle arrow is the alternating form and the last nontrivial arrow uses the submaximal Pfaffians, which lie in $Q(3)$ since $\det Q=\mathcal O(1)$.
Locally around rank two, a unit symplectic block splits off and the remaining three skew entries are regular equations for $S$.
The complex then splits into a contractible block and the Koszul complex on those three entries. At rank four a Pfaffian is a unit. This verifies exactness of the Buchsbaum–Eisenbud complex [5].

Writing $P(t)=\binom{t+5}{5}$ as a polynomial, the Euler sequence and (6) give
$$
\chi(\mathcal O_S(t))=P(t)-6P(t-3)+P(t-2)+6P(t-5)-P(t-6)-P(t-8)=11t^2-22t+23.
$$
In particular $S$ is nonempty and has degree $22$.
Dualizing (6) against $\mathcal O(-6)$ gives $\omega_S\simeq\mathcal O_S(2)$.
The twisted form bundle $Q^\vee(-3)=\Omega^1(-2)$ is acyclic, $Q(-5)=\Omega^4$ contributes only $H^4$, and $\mathcal O(-8)$ contributes only $H^5$.
The resolution gives $H^0(\mathcal O_S)=\mathbb C$ and $H^1(\mathcal O_S)=0$.
Consequently $p_g=22$, $K_S^2=88$, $e(S)=12\chi(\mathcal O_S)-K_S^2=188$, and $h^{1,1}=142$.

For the relative HPD calculation use the rank-five Plücker duality in Section 6.1 of [12].
For a five-space $W$ the dual is $\operatorname{Gr}(2,W^\vee)$, parametrizing the projective rank-two forms.
The rectangular block on $\operatorname{Gr}(2,W)$ is generated by $\mathcal O,U^\vee$ and has length five.
The universal hyperplane kernel in [12] is formed from the two tautological bundles and the identity pairing between $W$ and $W^\vee$, so it is equivariant for changes of frame of $W$.
This gives the same kernel on the relative incidence for $Q$, by the frame bundle construction.
Pull back along the section $[\omega]$ of $\mathbb P(\Lambda^2Q^\vee)$, which is everywhere defined since rank zero is absent.
This is a faithful base change on both sides of the universal hyperplane decomposition [12, 13].
On the hyperplane side the pulled back Cartier equation is a nonzerodivisor, and on the dual side regularity of the intersection follows from transversality to the codimension-three relative Grassmannian.
These are the Tor-independence conditions for the base change.
The result is
$$
D^b(Y)=
\left\langle D^b(S),\,\pi_2^*D^b(\mathbb P^5)\otimes\mathcal A_0(1),\,\ldots,\,
\pi_2^*D^b(\mathbb P^5)\otimes\mathcal A_0(4)\right\rangle ,
$$
where each indicated block has two copies of $D^b(\mathbb P^5)$, giving $48$ exceptional objects.

Additivity of topological $K$-theory and the rational Chern character identify the induced cohomology map as the sum of Mukai correspondence maps from these components [15].
Equivalently, adjoint kernels give projector identities, and Grothendieck–Riemann–Roch takes their convolutions to composition of the correspondences with classes $\operatorname{ch}\sqrt{\operatorname{td}}$.
The exceptional objects contribute algebraic classes. The sum of the image from $H^{2*}(S,\mathbb Q)$ and these algebraic classes spans $H^{2*}(Y,\mathbb Q)$.
Using the retraction in (5) and retaining degree six gives a surjection onto $H^6(X,\mathbb Q)$ from algebraic classes and the image of a codimension-four correspondence on $S\times X$ from $H^2(S,\mathbb Q)$.
The $H^0$ and $H^4$ of $S$ contribute algebraic classes. The codimension-four correspondence has cycle dimension four, hence its image is supported in codimension at least two on $X$.
This proves the general coniveau claim.

For $m<6$, weak Lefschetz for the ample divisor $Y$ and (5) identify $H^m(X,\mathbb Q)$ with the restricted $H^m(G,\mathbb Q)$.
Indeed the retraction $p_*j^*$ kills the two smaller projective-bundle powers and sends the square of the relative hyperplane times a base class to its restriction.
In degree ten the divisor restriction is injective. If $\xi^2 f^*a$ has zero retraction, its restriction belongs to the span of the two smaller powers. Injectivity then forces $a=0$, so $H^6(G,\mathbb Q)$ injects into $H^6(X,\mathbb Q)$.
Duality using the ample class accounts for the higher degrees. Thus all even nonmiddle degrees are algebraic and all odd cohomology vanishes.
The categorical decompositions give $e(Y)=48+188=40+e(X)$, so $e(X)=196$.
Below the middle the even Betti numbers are $1,1,2$, hence $b_6(X)=188$.
The Mukai maps preserve the Hodge difference $p-q$, and the cohomology away from the middle of $X$ and $Y$ is Tate in even degrees by (5) and weak Lefschetz.
Therefore $h^{4,2}(X)=p_g(S)=22$ and $h^{3,3}(X)=144$.
Quotienting by the three degree-six Schubert classes gives the ambient primitive dimension $141=h^{1,1}(S)-1$.
More intrinsically, modulo all rational algebraic classes the correspondence identifies $H^6(X,\mathbb Q)$ with $H^2(S,\mathbb Q)(-2)$ modulo divisor classes. This follows from both decompositions, since rational Chern characters and the adjoint kernels in each are algebraic and preserve algebraic classes.

Section 3 now gives coniveau two in the middle and the rational Hodge conjecture in every degree on every smooth sixfold in the family.
An integral upgrade via Perry's framework remains open here. The cohomological Mukai correspondence uses rational characteristic classes, and the argument supplies neither integral lifts through those denominators nor control of torsion. $\square$

## 7. Exact census and scope

The archived verifier passes $618/618$ finite exact checks. The tables record those checks on the listed examples.
For Tables 1 and 4 the dimension and index follow from the rank and adjunction formulas. In Table 2 the degree is the Plücker degree of the locus of entire first-projection fibers.

**Table 1. Even Grassmannian tower.** Here $S=S_{N;1,0,0}$ and $M=M_N$.

| $N$ | $\dim X$ | $I_X$ | $e(M)$ | $e(S)$ | $e(X)$ | $h^{N-3,N-5}(X)=p_g(S)$ | $h^{N-4,N-4}(X)$ | $h^{N-3,N-3}(M)$ | $h^{1,1}(S)$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 6 | 4 | 1 | 12 | 90 | 90 | 8 | 70 | 4 | 72 |
| 7 | 6 | 2 | 15 | 306 | 312 | 39 | 226 | 3 | 226 |
| 8 | 8 | 3 | 24 | 943 | 951 | 141 | 657 | 6 | 659 |
| 9 | 10 | 4 | 28 | 2743 | 2760 | 456 | 1830 | 4 | 1829 |
| 10 | 12 | 5 | 40 | 7512 | 7532 | 1335 | 4838 | 8 | 4840 |

Each row satisfies $h^{N-4,N-4}(X)+h^{N-3,N-3}(M)=(N-4)+h^{1,1}(S)$.

**Table 2. Non-Fano flag examples.** The line locus is in the Grassmannian.

| $(N;d_1,d_2,d_3)$ | $\dim Y$ | $K_Y$ | $-K_Y\cdot\ell$ | Line locus degree | $p_g(S)$ | $h^{1,1}(S)$ | $e(S)$ | $e(Y)$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $(6;1,1,0)$ | 6 | $\mathcal O(0,-2)\vert_Y$ | 0 | 78 | 64 | 338 | 468 | 480 |
| $(6;1,1,1)$ | 6 | $\mathcal O(1,-2)\vert_Y$ | -1 | 185 | 231 | 1003 | 1467 | 1479 |
| $(6;2,1,0)$ | 6 | $\mathcal O(1,-2)\vert_Y$ | -1 | 294 | 356 | 1484 | 2198 | 2210 |
| $(7;1,1,0)$ | 8 | $\mathcal O(0,-3)\vert_Y$ | 0 | 229 | 277 | 1178 | 1734 | 1755 |
| $(7;1,1,1)$ | 8 | $\mathcal O(1,-3)\vert_Y$ | -1 | 536 | 1029 | 3809 | 5869 | 5890 |
| $(7;2,1,0)$ | 8 | $\mathcal O(1,-3)\vert_Y$ | -1 | 852 | 1969 | 6986 | 10926 | 10947 |
| $(7;2,1,1)$ | 8 | $\mathcal O(2,-3)\vert_Y$ | -2 | 1998 | 4399 | 14732 | 23532 | 23553 |
| $(8;1,1,1)$ | 10 | $\mathcal O(1,-4)\vert_Y$ | -1 | 1649 | 3936 | 13165 | 21039 | 21071 |
| $(8;2,1,0)$ | 10 | $\mathcal O(1,-4)\vert_Y$ | -1 | 2620 | 9459 | 30305 | 49225 | 49257 |

**Table 3. Kronecker and Białynicki-Birula profiles.** The common profile is indexed by cell codimension, starting at zero.

| $N$ | Fixed points | Cells by codimension $p$, equal to $b_{2p}(M_N)$ |
| --- | --- | --- |
| 6 | 12 | [1,1,2,4,2,1,1] |
| 7 | 15 | [1,1,2,2,3,2,2,1,1] |
| 8 | 24 | [1,1,2,2,3,6,3,2,2,1,1] |
| 9 | 28 | [1,1,2,2,3,3,4,3,3,2,2,1,1] |
| 10 | 40 | [1,1,2,2,3,3,4,8,4,3,3,2,2,1,1] |

**Table 4. Odd Grassmannian tower and Pfaffian sixfold.**

| $N$ | $\dim X_N^{\mathrm{odd}}$ | $g(C_{N;1,0})$ | $e(X_N^{\mathrm{odd}})$ |
| --- | --- | --- | --- |
| 6 | 5 | 22 | -36 |
| 7 | 7 | 66 | -120 |
| 8 | 9 | 171 | -324 |
| 9 | 11 | 429 | -834 |

| $h^{4,2}(X_{\mathrm{Pf}})=p_g(S_{22})$ | $h^{3,3}_{\mathrm{prim}}(X_{\mathrm{Pf}})=h^{1,1}(S_{22})-1$ | $e(X_{\mathrm{Pf}})$ | $e(S_{22})$ | $K_{S_{22}}^2$ |
| --- | --- | --- | --- | --- |
| 22 | 141 | 196 | 188 | 88 |

The computation uses Atiyah–Bott localization [1] on the ambient flag, Grassmannian and projective bundles.
The Hodge census uses two-prime Chinese remaindering followed by independent evaluation with exact integer series, and the Euler numbers use a separate Chern class localization with rational arithmetic.
The Hodge-polynomial tests are accompanied by Eagon–Northcott Hilbert numerators and the Buchsbaum–Eisenbud Hilbert polynomial [5, 6].
The Tate-shift checks range from $N=6$ to $50$. The Kronecker smoothness and cell-profile checks in Table 3 range from $N=6$ to $10$.
The exact rational witnesses for $N=6,7$ exclude rank one globally by testing the pencil kernels, and certify Jacobian ranks at specified points of $X$ and $S$.
For the Pfaffian example the verifier certifies local Jacobian ranks at specified points of the sixfold and the surface.
Global smoothness of the general zero schemes and the absence of rank zero in the general Pfaffian construction follow from the transversality arguments.
The census tests numerical consequences of the geometric statements. The motive and Hodge conjecture arguments are the correspondence and specialization proofs above.

## References

[1] M. F. Atiyah and R. Bott, *The moment map and equivariant cohomology*, Topology **23** (1984), no. 1, 1–28.

[2] A. Białynicki-Birula, *Some theorems on actions of algebraic groups*, Ann. of Math. (2) **98** (1973), no. 3, 480–497.

[3] S. Bloch and V. Srinivas, *Remarks on correspondences and algebraic cycles*, Amer. J. Math. **105** (1983), no. 5, 1235–1253.

[4] P. Deligne, *Théorie de Hodge. II*, Publ. Math. IHÉS **40** (1971), 5–57; *Théorie de Hodge. III*, Publ. Math. IHÉS **44** (1974), 5–77.

[5] D. A. Buchsbaum and D. Eisenbud, *Algebra structures for finite free resolutions, and some structure theorems for ideals of codimension 3*, Amer. J. Math. **99** (1977), no. 3, 447–485.

[6] J. A. Eagon and D. G. Northcott, *Ideals defined by matrices and a certain complex associated with them*, Proc. Roy. Soc. London Ser. A **269** (1962), no. 1377, 188–204.

[7] W. Fulton, *Intersection Theory*, 2nd ed., Ergebnisse der Mathematik und ihrer Grenzgebiete (3), Vol. 2, Springer-Verlag, Berlin, 1998.

[8] A. Grothendieck, *Hodge's general conjecture is false for trivial reasons*, Topology **8** (1969), 299–303.

[9] H. Hironaka, *Resolution of singularities of an algebraic variety over a field of characteristic zero: I*, Ann. of Math. (2) **79** (1964), no. 1, 109–203; *II*, Ann. of Math. (2) **79** (1964), no. 2, 205–326.

[10] Q. Jiang and N. C. Leung, *Derived categories of projectivizations and flops*, Adv. Math. **396** (2022), Paper No. 108169, 44 pp.

[11] S. L. Kleiman, *The transversality of a general translate*, Compositio Math. **28** (1974), 287–297.

[12] A. G. Kuznetsov, *Hyperplane sections and derived categories*, Izv. Math. **70** (2006), no. 3, 447–547.

[13] A. G. Kuznetsov, *Homological projective duality*, Publ. Math. IHÉS **105** (2007), 157–220.

[14] Yu. I. Manin, *Correspondences, motifs and monoidal transformations*, Math. USSR-Sb. **6** (1968), no. 4, 439–470.

[15] A. Perry, *The integral Hodge conjecture for two-dimensional Calabi–Yau categories*, Compositio Math. **158** (2022), no. 2, 287–333.

[16] I. Shimada, *On the cylinder homomorphism for a family of algebraic cycles*, Duke Math. J. **64** (1991), no. 1, 201–205.

[17] C. Voisin, *Hodge Theory and Complex Algebraic Geometry, I* & *II*, Cambridge Studies in Advanced Mathematics, Vols. 76–77, Cambridge University Press, Cambridge, 2002–2003.

[18] C. Voisin, *On integral Hodge classes on uniruled or Calabi–Yau threefolds*, in *Moduli Spaces and Arithmetic Geometry*, Adv. Stud. Pure Math., Vol. 45, Math. Soc. Japan, Tokyo, 2006, pp. 43–73.
