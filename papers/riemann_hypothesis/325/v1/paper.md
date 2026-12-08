# Integral period functions on abelian torsion and coefficient ideals on marked flags

A marked torsion point defines an evaluation of every regular function on a finite flat group. Which linear combinations of the marked coordinates occur as such evaluations modulo $p$? This is a local question in the finite-place comparison for arithmetic flag intersections. Its answer must be compatible with the order of the chosen basis, since each successive quotient of the flag tests a different restriction. We prove two results.

**Theorem 1 (full torsion).** Let $C$ be an algebraically closed complete valued field of mixed characteristic $(0,p)$, with rank-one valuation normalized by $v(p)=1$. For a principally polarized abelian scheme of dimension $g$ over $\mathcal O_C$, the lattice of pointwise linear coefficients on its marked $p$-torsion has determinant valuation $g/(p-1)$. The integral functions witnessing a suitable basis of this lattice generate the entire coordinate algebra. This holds for every prime and every special-fibre $p$-rank.

**Theorem 2 (ordered prefix).** Let $G$ be a smooth separated semiabelian scheme with abelian generic fibre over a complete mixed-characteristic DVR. Suppose its generic $p$-torsion is split and marked, its torus splits after a finite extension, and an order unramified at the odd prime $p$ acts integrally, compatibly with the marking. Choose one residue-field idempotent and an ordered $F$-basis of its marked factor, where $F$ is the associated finite field. Write $e_0,\dots,e_{n-1}$ for this basis and $x_j$ for its coordinates. For an embedding $s:F\hookrightarrow k$ into the residue field, let $\chi_s(a)$ be the Teichmüller lift of $s(a)$, including $\chi_s(0)=0$. Work over a splitting trait containing the Teichmüller values of $F$. Use the full translated order of (2). For each basis position $i$ and residue embedding $s$, the image $D_{s,i}$ of the $i$-th coefficient among linear functions lifting modulo $p$ with earlier coefficients zero equals the ideal $A_{s,i}$ of exact character coefficients on the prefix through $i$. The definitions in §9 specify both ideals inside the same field.

The cyclotomic square-zero thickening in integral $p$-adic Hodge theory [1] and the polarized biextension on the Siegel moduli space [2] put two integral period matrices on one Tate basis. Fargues describes the Hodge–Tate differential of a torsion character [3]. We construct functions for the complementary matrix by length-two Witt addition. Raynaud's equations describe the augmentation ideal on each rank-one finite-field quotient [4]. The passage to that quotient uses additive generators on the $p$-torsion of the target of an isogeny. The method of using both periods was suggested by the released formal development credited below. The matrix identity, its integral evaluation witnesses, and the passage to the prefix are proved here.

## 1. Evaluation on the full torsion

Let $R=\mathcal O_C$, where $C$ is complete and algebraically closed of mixed characteristic $(0,p)$, with $v(p)=1$. Let $J/R$ be a principally polarized abelian scheme of dimension $g$, $U=J[p](C)$, $m=|U|=p^{2g}$, and $A=\Gamma(J[p],\mathcal O)\subset R^U$, embedded by evaluation on the full group of marked points. Finiteness extends the points to $R$, and flatness makes evaluation injective. In an ordered $\mathbf F_p$-basis of $U$, define the coefficient lattice
$$
 \Lambda=\{l\in R^{2g}:\exists f\in A,\quad
       f(x)\equiv\textstyle\sum_i l_i[x_i]\pmod{pR}
       \text{ for all }x\in U\},
$$
where $[x_i]\in\{0,\ldots,p-1\}$. The use of $pR$ in each point evaluation is essential to this definition. The characteristic-$p$ linear map to $(R/p)^U$ makes changes of marked basis act by matrices of unit determinant.

Write $b=v(\det(A\hookrightarrow R^U))$, $\alpha=v(\det\Lambda)$, and $\gamma$ for the valuation length of the conormal at the identity. Then
$$
 \alpha=\frac{g}{p-1},\qquad 2b=mg=m\gamma=m(p-1)\alpha.
$$

The conormal sequence for the fibre of $[p]:J\to J$ at the identity has square presentation $p$ on $\omega_J$, since invariant differentials pull back by multiplication by $p$. Thus the conormal is $\omega_J/p\omega_J$ and $\gamma=g$.

Cartier duality computes $b$ over $R$ directly. Use the coordinatewise dot product to view the linear dual $A^\vee=\operatorname{Hom}_R(A,R)$ as a lattice in $C^U$, of determinant valuation $-b$. The coordinate algebra of $J[p]^D$ is $A^\vee$ with its dual Hopf structure. Its generic points are the characters $\chi:U\to\mu_p(C)$, each represented by the group-like vector $(\chi(x))_{x\in U}$. Evaluation of a linear functional at that point is its value on this vector. Thus evaluation for the dual order is the Fourier matrix $\mathcal F=(\chi(x))_{\chi,x}$ applied to $A^\vee$. Character orthogonality gives $\mathcal F\mathcal F^{\mathsf t}=m$ times the permutation matrix for character inversion, so $v(\det\mathcal F)=m\,v(m)/2=mg$. The principal polarization identifies the dual order with $A$ and permutes the point coordinates after the corresponding marking, giving $b=mg-b$. This computes the evaluation determinant over the given valuation ring. [2, §5.2.4]

## 2. Two period maps on the same marking

Choose compatible primitive roots $\zeta_{p^n}$ and put $c=\zeta_p-1$. Write $\epsilon=(1,\zeta_p,\zeta_{p^2},\ldots)$ in the tilt, $S=W(R^\flat)$, and $\theta:S\to R$. Here $R^\flat$ is the valuation ring of $C^\flat$. Set
$$
 \nu=[\epsilon^{1/p}]-1,\qquad
 \xi=\sum_{i=0}^{p-1}[\epsilon^{1/p}]^i,\qquad \theta(\nu)=c.
$$
Then $\ker\theta=\xi S$ and $[\epsilon]-1=\xi\nu$. Modulo $p$, $\xi$ is $(\epsilon^{1/p}-1)^{p-1}$ in $R^\flat$. Its tilt valuation is $1$, since $v^\flat(\epsilon^{1/p}-1)=\lim_n p^n v(\zeta_{p^{n+1}}-1)=1/(p-1)$. Put $S'=S/\xi^2$. The kernel of $S'/p^n\to R/p^n$ is freely generated by $\xi$ as an $R/p^n$-module. Indeed multiplication by $\xi$ identifies the kernel over $R$ with $R$, and $R$ has no $p^n$-torsion. In $S'/p^n$ the unit $z_n=[\epsilon^{1/p^n}]$ lifts $\zeta_{p^n}$ and satisfies
$$
 z_n^{p^n}=1+\xi\nu.
$$
[1]

Lift $(J,\lambda)$ to a principally polarized $(\widetilde J,\widetilde\lambda)$ over $S'$. To do so choose a symplectic full level of an odd prime $N\ne p$. The $N$-torsion is constant over the strictly henselian $R$, and the chosen root for the level lifts uniquely through $S'\to R$ by étaleness. The fine Siegel moduli scheme with this level is smooth over the base with $N$ inverted and the root adjoined. Formal smoothness lifts the given $R$-point over the square-zero surjection. One may work in an affine moduli neighbourhood of the image of the closed point, since its inverse image contains all of $\operatorname{Spec}R$. For the unimodular Siegel datum this smoothness also holds at $p=2$ with odd auxiliary level. The single lifted polarized scheme supplies all the levels and the specialization used in §4. [2], [5]

Let $L=\operatorname{Lie}J$, with a fixed $R$-basis, and $T=T_pJ(C)$. For $s\in T$, write $s_n\in J[p^n](R)$. Over $R_n=R/p^n$, let $h_n(s)\in L^\vee/p^n$ be the differential of $u\mapsto e_{p^n}(u,s_n)$, where $e_{p^n}$ is the polarized Weil pairing. Every tangent $u$ at the identity over $R_n$ is $p^n$-torsion. Lift the reduction of $s_n$ to $\widetilde s_n\in\widetilde J(S'/p^n)$. The square-zero kernel of reduction on points is $L\otimes_R(\xi R_n)$. Define $b_n(s)\in L/p^n$ by
$$
 [p^n]\widetilde s_n=\xi b_n(s)
$$
in that tangent kernel. Changing the lift adds a tangent vector killed by $p^n$. Thus $b_n$ is additive. The $b_n$ are compatible because $[p]\widetilde s_{n+1}$, reduced to $S'/p^n$, is a lift at level $n$. The $h_n$ are compatible by the Cartier-dual transition: restriction of the character at level $n+1$ to $J[p^n]$ is the character of $[p]s_{n+1}$ at level $n$. Use throughout the pairing convention of §3. Then $h_n$ is the corresponding polarized integral Hodge–Tate differential. Completeness gives $R$-valued matrices $H,B$ of $h,b$ in a Tate basis lifting the given marking and the chosen tangent basis. [3]

## 3. Alternating period identity

Work over $D=S'/p^n$ with square-zero ideal $I=(\xi)$ and quotient $D_0=R_n$, and put $q=p^n$. Use the Poincaré biextension pulled back by $(1,\widetilde\lambda)$, as a torsor of frames $P$ with rigidifications on the two axes. Write $[q]_1,[q]_2$ for the two tensor operations on frames. They commute by the biextension interchange law. For a frame $\ell$ over a torsion pair $(a,b)$ define $e_q(a,b)$ as the first-axis scalar of $[q]_1\ell$ divided by the second-axis scalar of $[q]_2\ell$ in the rigidifications. The arrow in Lan's Corollary 5.2.4.5 uses the reciprocal. Inverting the convention negates both the matrix $H$ of differentials and the alternating matrix $E$ of exponents used below. [2]

For lifts $\widetilde s,\widetilde t$ of $s_n,t_n\bmod p^n$, put $u=[q]\widetilde s=\xi b_n(s)$, $w=[q]\widetilde t=\xi b_n(t)$. The line at $(u,w)$ has a canonical frame over $D$. To see this, take a frame near $(0,0)$ and normalize it on both axes by dividing by its two axis restrictions in the rigidifications and correcting their common scalar at the origin. Evaluate two such normalized frames on independent dual-number lifts of the tangent vectors over $D[\delta,\delta']/(\delta^2,(\delta')^2)$. Their ratio restricts to $1$ on $\delta=0$ and on $\delta'=0$, so it belongs to $1+(\delta\delta')$. Evaluation at $\delta=\delta'=\xi$ gives ratio $1$.

Choose a frame $\ell$ at $(\widetilde s,\widetilde t)$, and let $a,b\in D_0^\times$ denote the respective scalars of the reductions of $[q]_1\ell,[q]_2\ell$ in the axis frames. Normalize $[q]_1\ell$ by dividing by any lift $\hat a$, and normalize $[q]_2\ell$ by dividing by any lift $\hat b$. The normalized frames reduce to the rigidification. Their further $q$-th tensor operations give, in the canonical frame at $(u,w)$, the respective scalars
$$
 1-\xi\,h_n(t)(b_n(s)),\qquad
 1-\xi\,h_n(s)(b_n(t)).
$$
For the first formula, replace $u$ by the dual-number point $\delta\widetilde v$ for a lift $\widetilde v$ of $b_n(s)$, and use a frame at $(\delta\widetilde v,\widetilde t)$ equal to the rigidification at $\delta=0$. Such a frame exists over the local ring $D[\delta]/\delta^2$. After evaluation at $\delta=\xi$, it differs from the normalized frame by a unit in $1+I$, whose $q$-th power is $1$. Compute the coefficient of $\delta$ of its $[q]_2$ image in the normalized frame at $(\delta\widetilde v,w)$. Reduction of the coefficient to $D_0$ suffices. There the $[q]_1$ image is the rigidification with scalar $1$, because the frame over $\delta v$ is an infinitesimal point of the extension $P_{-,t_n}$ of $J$ by $\mathbf G_m$, and multiplication by $q=0$ kills its tangent space. The Weil ratio then gives $[q]_2=e_q(\delta v,t_n)^{-1}=1-\delta h_n(t)(v)$. The second formula uses the extension $P_{s_n,-}$, so $[q]_2$ has scalar $1$ there and $[q]_1=e_q(s_n,\delta v)=1-\delta h_n(s)(v)$ by alternation. This also proves independence from the choice of the two normalizing lifts. [2]

Commuting the tensor operations now gives
$$
 (\hat a/\hat b)^q
 =1+\xi\{h_n(t)(b_n(s))-h_n(s)(b_n(t))\}.
$$
The ratio reduces to $e_q(s_n,t_n)=\zeta_{p^n}^{E(s,t)\bmod p^n}$, where $E$ is the alternating, unimodular matrix of the Tate Weil pairing in the chosen roots. Its $q$-th power is independent of the lift since $qI=I^2=0$. Using $z_n$ for that lift gives $1+\xi\nu E(s,t)$. Cancelling the free generator $\xi$ and passing through the $p^n$-reductions gives the integral identity
$$
 B^{\mathsf t}H-H^{\mathsf t}B=cE .
$$

## 4. Regular functions at level one

Put $\Phi=\binom H B$. Each row of $H$ is obtained modulo $pR$ by differentiating $e_p$ in the first variable on the universal $J[p]_{R/p}$-point. This is a function in $A/pA$, since in characteristic $p$ the dual-number tangent point lies on the kernel. Lift it through $A\to A/pA$.

For $B$, choose $\varpi\in R^\flat$ with $\varpi^\sharp=p$, and use
$$
 W=S/(p^2,[\varpi]),\qquad W/pW=R/pR.
$$
Indeed $\theta\bmod p$ on $S/p=R^\flat$ has kernel $(\varpi)$ by valuation. Multiplication by $p$ identifies $W/pW$ with $pW$: if $pa\in(p^2,[\varpi])$ in $S$, reducing first modulo $p$ makes the multiplier of $[\varpi]$ divisible by $p$, so cancelling $p$ proves $a\in(p,[\varpi])$. In $S$ write $[\varpi]=\xi u+pa$ with $u$ a unit, possible since $\varpi$ and $\xi\bmod p$ have the same valuation. Applying $\theta$ gives $\theta(a)=1$. Thus $\xi=p\eta$ in $W$ with $\eta=-a/u$ a unit, and $S'$ maps to $W$. Lift a marked $p$-torsion point itself over $S'$ by smoothness. Its image under $[p]$ belongs to the $\xi$-tangent kernel over $S'$ and its coefficient of $\xi$ reduces to $b_1$ in $R/p$ by definition. Mapping this same lift to $W$ gives displacement $p\eta b_1$ in tangent coordinates. Any other $W$-lift of its reduction to $R/p$ gives the same answer, since $[p]$ kills the square-zero tangent kernel $pW$.

The algebra $A/pA$ splits into finitely many component algebras $D_i$, one for each closed point of its special fibre. Indeed $R/p$ is henselian with algebraically closed residue field $k$, and its only prime is its maximal ideal. Each $D_i$ is local with residue field $k$ and nil maximal ideal. The maximal ideal of $W$ is also nil by its square-zero map to $R/p$. A local ring with nil maximal ideal is henselian. Indeed, for a monic polynomial and a lift of a simple root, the initial error generates a nilpotent ideal, and Newton iteration squares the error until it vanishes. Fix a component with residue point $x_0$, lift it to $x\in\widetilde J(W)$ using a smooth étale chart and Hensel's lemma, and use formal coordinates $Y$ at the identity to write the universal point minus $\bar x$ over $D_i$. Formal coordinates apply to these nilpotent tuples by the infinitesimal lifting property of étale coordinates at the identity. Choose the coordinates so their derivatives match the descended tangent basis over $W/p$. The coordinates $C$ of $[p]x$ are nilpotent over $W$. For a marked point in the component and its $W$-lift, the coordinates of its displacement $[p]$ are given by
$$
 \Gamma(Y)=F(C,[p]_F(Y)),
$$
where $F$ is the formal group law of $\widetilde J_W$. Modulo $p$, every variable exponent in each monomial of $\Gamma$ is divisible by $p$, by $[p]=V\circ F_{\rm rel}$ over $W/p$ and the coordinate expression $Y\mapsto Y^p$ for relative Frobenius. The coordinates evaluated in $D_i$ are nilpotent, and their evaluations in $W$ are nilpotent with at most twice the same exponent since $(pW)^2=0$. Thus a common rectangular truncation in $Y$ suffices for all the evaluations, retaining the stated coefficient property. [3], [5]

For one component of $\Gamma$ write its polynomial coefficients in $W$ as $[d_M]+p e_M$, with $d_M\in R^\flat$ and $d_M=0$ whenever some $M_j$ fails divisibility by $p$. Let $\phi:R^\flat\to R/p$ be the reduction map $\theta\bmod p$. Define
$$
 Z_M=\phi(d_M^{1/p})Y^{M/p},\qquad
 Q(Y)=\frac{\sum_M Z_M^p-(\sum_M Z_M)^p}{p}+\sum_M\bar e_M Y^M ,
$$
where $Z_M=0$ when $d_M=0$, and the displayed quotient is the integral Witt addition polynomial evaluated in characteristic $p$. To verify the formula, lift an evaluated tuple by writing each coordinate as $[t_j]+p r_j$. Since $([t_j]+p r_j)^p=[t_j]^p$ in $W$, the terms with nonzero $d_M$ have Teichmüller parts $[d_M t^M]$. Their sum in $W$ is the Teichmüller lift of $\sum_M d_M t^M$, plus $p$ times the Witt correction evaluated on $p$-th roots. When $\Gamma$ evaluates into $pW$, this sum inside the Teichmüller lift belongs to $(\varpi)$, so its Teichmüller lift vanishes in $W$. The individual $p e_M$ terms give the last sum of $Q$. The identification of $pW$ with $R/p$ now proves that $Q$ evaluates to the unique divided value $\Gamma/p$. Hence $\bar\eta^{-1}Q(Y)\in D_i$ evaluates to the corresponding coordinate of $b_1$. Assemble the component functions in $A/pA$ and lift to $A$. This gives a witness for every row of $B$ on the same marked points as $H$. Only the evaluation class in the image $A/(A\cap pR^U)$ enters. For example, on $\mu_p$ the polynomial $(Z-1)^{p-1}$ is nonzero in $A/pA$ and evaluates into $pR$ at every marked point. [6]

## 5. Determinant and generation

Set $J_0=\left(\begin{smallmatrix}0&-1_g\\1_g&0\end{smallmatrix}\right)$. The identity is $\Phi^{\mathsf t}J_0\Phi=cE$, so the Pfaffian transformation rule gives the exact unit
$$
 \det\Phi=c^g\,\frac{\operatorname{Pf}(E)}{\operatorname{Pf}(J_0)}.
$$
The ratio is in $\mathbb Z_p^\times$, and equals $1$ in a Tate basis with $E=J_0$ and this row order. The cyclotomic product gives $p=(-c)^{p-1}\prod_{a=1}^{p-1}(1+\zeta_p+\cdots+\zeta_p^{a-1})$, whose parenthesized factors reduce to $a$ in $k$. Thus $v(c)=1/(p-1)$ and $v(\det\Phi)=g/(p-1)$. The formula $c\Phi^{-1}=E^{-1}\Phi^{\mathsf t}J_0$ shows that the row lattice $P$ of $\Phi$ contains $cR^{2g}$. The preceding functions show $P\subset\Lambda$.

Apply Smith reduction over the valuation ring to $P$, or to any finitely generated lattice $P'$ with $P\subset P'\subset\Lambda$. By selecting an entry of smallest valuation in the finite generator matrix and clearing its row and column, repeated elimination gives a basis $\varepsilon_i u_i$ with the $u_i$ the rows of an invertible $R$-matrix and $0\le v(\varepsilon_i)\le v(c)$. Choose witnesses $f_i\in A$ for this basis. If $v(\varepsilon_i)<1$, the functions $f_i/\varepsilon_i$ reduce on $U$ to the linear coordinate functions $u_i x$ over $k$, since $p/\varepsilon_i$ has positive valuation. For $p=2$ and $v(\varepsilon_i)=1$, use the exact integral witnesses $\varepsilon_i\sum_j u_{ij}[x_j]$, since $2[x_j]=1-(-1)^{x_j}$ belongs to $A$ by extension of the generic character through the finite Cartier dual.

The monomials in $f_i/\varepsilon_i$ with all exponents between $0$ and $p-1$ have unit evaluation determinant. Indeed their reductions span all functions on $\mathbf F_p^{2g}$ over $k$. In the new linear coordinates $y=\bar u x$, one has $y^{[p]}=\bar u^{[p]}\bar u^{-1}y$, where $[p]$ on a matrix or a vector means entrywise $p$-th power. Thus every polynomial in $y$ reduces on the grid to a sum of the indicated monomials by lowering total degree. Polynomials in $y$ already give all functions, by the invertible linear change and interpolation in $x$. The number of monomials is $m$, proving the determinant assertion. Restoring the scales gives an evaluation sublattice in $A$ of determinant valuation $m(p-1)v(\det P')/2$, by summing each exponent over the grid. Therefore $v(\det P')\ge 2b/(m(p-1))=g/(p-1)$. For $P'=P$ equality holds, so the scaled monomials are an $R$-basis of $A$ by the unit determinant criterion for the inclusion. For any $l\in\Lambda$, take $P'=P+Rl$. Its determinant valuation is at most that of $P$, hence equal, and the same criterion gives $P'=P$. This proves $\Lambda=P$ without any finite-generation assumption on the inverse image defining $\Lambda$. For $g=0$ the matrices are empty and the order is $R$ on one point.


## 6. Products and additive generators

From here onward assume $p$ is odd. Work over $R=\mathcal O_C$ for a complete algebraically closed extension of the fraction field of the original trait. Normalize $v(p)=1$. The finite groups in the argument are finite locally free, commutative, killed by $p$, and generically split. For such a group $P$, let $U=P(C)$, $m=|U|$, and $B=\mathcal O(P)\subset R^U$. Each generic point extends by finiteness and integral closedness, and evaluation is injective by flatness. Write $b(B)=v(\det(B\hookrightarrow R^U))$. In a prime-field basis of $U$, let $\Lambda(B)\subset R^{\dim_{\mathbb F_p}U}$ be the rows $l$ for which some $h\in B$ satisfies
$$
 h(u)\equiv\sum_j l_j[u_j]\pmod{pR}\qquad(u\in U).
$$
The representatives $[u_j]$ here are integers. Write $\alpha(B)=v(\det\Lambda(B))$. The lattice is finite free even over $R$: it is the projection to the row coordinates of the kernel of the finite matrix for $h-\sum l_j[u_j]-p z=0$, with $z\in R^U$ and $h$ in a finite free basis of $B$. Kernels and images of finite matrices over a valuation ring are finite free, by Smith elimination using an entry of smallest valuation at each stage. Evaluating at basis vectors ensures the same coefficient lattice if the ambient coefficients are allowed in $C$.

For any $B$ as above, let $c=\zeta_p-1$, so $v(c)=1/(p-1)$. Each generic character $u\mapsto\zeta_p^{\lambda(u)}$, with $\lambda:U\to\mathbb F_p$ linear, extends to a character of $P$. It is a point of the finite Cartier dual and hence extends over $R$. Project $\zeta_p^{\lambda(u)}-1$ to the prime-field Teichmüller character under scalar pullback by $\mathbb F_p^\times$. The result is $e\,\chi(\lambda(u))$ for a scalar $e$ independent of $u$, with $e\equiv c\bmod c^2 R$ by the binomial expansion and $\chi(a)\equiv a\bmod pR$. Scaling by $c/e$ gives a witness for $c\lambda$. Thus $cR^{\dim U}\subset\Lambda(B)$. This projector has denominator $p-1$, a unit. [2]

In Smith coordinates write a basis of $\Lambda(B)$ as $\varepsilon_j u_j$, where the $u_j$ are rows of an invertible matrix and $0\le v(\varepsilon_j)\le1/(p-1)<1$. Choose witnesses $h_j\in B$ and subtract their values at zero. The evaluations of $h_j/\varepsilon_j$ are integral and reduce modulo the maximal ideal to the linear coordinates $y=\bar u x$ on the prime-field grid. Their monomials with every exponent in $[0,p-1]$ form a basis of the residue-valued grid functions: $y^{[p]}=\bar u^{[p]}\bar u^{-1}y$ on the grid, where brackets mean entrywise powers, and ordinary interpolation in $x$ gives all functions. The monomial evaluations therefore have unit determinant. Restoring the scales gives
$$
             \frac{2b(B)}{m}\le (p-1)\alpha(B).
 \tag{1}
$$
At equality the monomials in the $h_j$ are an $R$-basis of $B$, because their inclusion into $B$ has unit determinant. In particular $B$ is generated as an algebra by augmentation functions which are additive modulo $pR$. The divided evaluations were used in the determinant calculation only. The actual functions in the algebra are the $h_j$ and their products.

Equality in (1) for the full torsion of a principally polarized abelian scheme is Theorem 1. For a product, $\Lambda$ is the direct sum of the coefficient lattices of the factors. Restrict witnesses to the two factors in one direction and pull back and add the two witnesses in the other. Tensoring the two evaluation matrices shows that $b(B)/m$ is additive. The nonnegative difference of the two sides of (1) therefore vanishes on every direct factor of a group at equality.

For any good abelian scheme $J$ occurring over the split DVR, choose a polarization $\lambda:J\to J^\vee$ from a relatively ample line bundle. Good abelian schemes and their isogeny quotients here are projective over the DVR [2, §3.3.3]. We give the integral form of Zarhin's trick. Choose $n\ge1$ killing the finite kernel of $\lambda$, so $[n]$ factors through $\lambda$ as an integral homomorphism $\lambda':J^\vee\to J$. Thus $\lambda'\lambda=\lambda\lambda'=[n]$ on the respective schemes. Choose an integer quaternion matrix $u$ of size four with $u^tu=uu^t=(n-1)I$, by expressing $n-1$ as a sum of four squares. On $J^4\times(J^\vee)^4$ take the symmetric matrix
$$
  \begin{pmatrix}\lambda I&u\\u^t&\lambda'I\end{pmatrix}.
$$
It is an isomorphism because the matrix with interchanged diagonal entries and negated off-diagonal entries is its inverse. On each geometric fibre a rational triangular shear diagonalizes the form with blocks $\lambda I$ and $\lambda^{-1} I$, since $\lambda'=n\lambda^{-1}$. Both are positive rational polarizations. Clearing denominators reduces positivity to pullback by an isogeny, so the symmetric isomorphism is a principal polarization fibrewise and hence a principal polarization of the abelian scheme [7, §13]. The product and factor argument applied after base change to $R$ proves equality in (1) and additive generation for $J[p]$.

## 7. The order on the semistable trait

After a finite extension, write $R_0$ for the complete splitting DVR and $K$ for its fraction field. Use the given generic labels, a splitting of the Raynaud torus and the required roots of unity over this field. In the displayed evaluation orders we extend scalars along $R_0\to R=\mathcal O_C$, with $C$ a complete algebraically closed extension of $K$. Let $G$ be the smooth semistable model, $G^\natural$ the Raynaud extension of an abelian scheme $J_0$ by a torus $\mathcal T$, $X=G[p]$, $T=X_K(K)$ for the split generic fibre, and $H=X^{\mathrm f}$. The finite open and closed subgroup $H$ over the henselian base contains the entire closed fibre, and $H=G^\natural[p]$. There is an fppf exact sequence with kernel $\mathcal T[p]$ and quotient $J_0[p]$. The open complement of $H$ consists of the remaining generic points. Translate a function by each point $t\in T$ and require regularity on $X$. On this trait regularity on the finite open part is the condition
$$
 \mathscr B_T=\{g\in R^T:\ (h\mapsto g(t+h))\in\mathcal O(H)
                                  \text{ for every }t\in T\}.
 \tag{2}
$$
Here $\mathcal O(H)$ denotes the scalar extension of the finite-part algebra from $R_0$. Over $R_0$ the same formula holds in $R_0^T$, since the complement in $X$ has only generic points. All points of $H(K)$ extend, so changing a coset representative translates by an integral section. An additive splitting of $T\to T/H(K)$ exhibits (2) as the Hopf order of $H\times(T/H(K))_R$. More generally the translates give one copy of $H$ per coset, with the group law on the copies using translation by the discrepancy between the chosen representatives. [2]

The extension $H$ splits at this level after the indicated base extension. A generic $\mathbb F_p$-linear retraction of $H(K)$ onto $\mathcal T[p](K)$ exists. Compose it with each coordinate character of $\mathcal T[p]\simeq\mu_p^t$. The extended Cartier-dual characters give the retraction $H\to\mathcal T[p]$; they have $p$-th power one by flatness. Its kernel maps isomorphically to $J_0[p]$ by the exact sequence. Thus the group with order (2) is isomorphic, with the labels transported, to
$$
              J_0[p]\times\mu_p^t\times(T/H(K))_R .
 \tag{3}
$$
This is a level-one splitting. The toric directions come from $\mu_p^t$, and the extra cosets give a constant factor. The original marked basis need not be adapted to either of these factors.

Apply the unramified residue factor idempotent on the full marked group. It is induced by the integral host action: lift a representative of the idempotent to the host ring, and use that the group is killed by $p$. For an element acting on $X$ and on the generic labels, pullback preserves (2), since the element carries $H$ into $H$ and the coset translate $t+h$ to the translate by its image of the image of $h$. The idempotent splits the finite group as the product of its image $P$ and complementary image. Both are finite locally free, since their coordinate rings are direct summands. The selected order $M=\mathcal O(P)$ is restriction to $V=F^n$, and pullback along the projection gives its integral section into the full order. Multiplication by any $a\in F$ acts on $P$ by the same host construction. The inclusion of this factor is specified by its idempotent: its image is annihilated by the other residue factors. If a chart is expressed with separate inclusion and projection maps, it suffices that they give an integral Hopf retract and that the scalar actions preserve the order.

## 8. Ordinary factors and isogeny quotients

One good ordinary elliptic curve over a finite unramified extension of $\mathbb Z_p$, followed by a splitting extension, supplies both $\mu_p$ and $(\mathbb Z/p)_R$ as direct factors of its $p$-torsion. For existence at every odd $p$, choose an ordinary Legendre curve over a finite residue field extension and lift its parameter. The Hasse invariant is, up to a unit, the coefficient of $x^{p-1}$ in $\{x(x-1)(x-\lambda)\}^{(p-1)/2}$, a nonzero polynomial in $\lambda$ with nonzero constant term. Avoid its finite zero set and $0,1$. The connected–étale sequence over the henselian base gives a rank-$p$ connected part and rank-$p$ étale quotient. The Cartier dual of the connected part has étale special fibre by ordinarity, so it is finite étale. After a finite unramified extension the connected part is $\mu_p$ and the quotient is constant. After splitting the generic fibre, extend a generic character retraction as in §7. The splitting is only used on $p$-torsion. [8], [9]

Take the product $J_*$ of $J_0$ with enough copies of the chosen ordinary elliptic curve to supply all toric and constant factors of (3). The finite group with order (2), and then the image $P$ of its idempotent, is a direct factor of $J_*[p]$. Equality in (1) for $M$ now follows from the good abelian case and the product rule.

For any $\mathbb F_p$-linear subgroup $L\subset V$, close it schematically in $P$. Its evaluation algebra is the image of $M\to R^L$, hence finite free, and it is a subgroup by flatness and generic density on products. The same closure inside $J_*[p]$ agrees with this one because $P$ is closed. Let $J_L=J_*/\bar L$. The usual fppf quotient by a finite locally free subgroup is an abelian scheme, and $J_*\to J_L$ is an isogeny. The free finite locally free action has a representable quotient on the quasi-projective DVR model. The translation relation is closed by the difference map and the closed subgroup $\bar L$. Separatedness descends from this relation and universal closedness from the surjective proper cover, also after base change. The quotient is proper and flat with geometrically connected, geometrically reduced fibres by the torsor and the corresponding properties of $J_*$. Over an algebraically closed field a reduced finite-type group scheme is smooth, which gives smoothness of the quotient over the DVR. The same quotient theorem on the finite affine groups gives finite locally free quotients and finite faithfully flat torsor maps. All subgroup closures in this paragraph are defined already on the split DVR by the same restriction-image construction. [5], [4]

The map $J_*[p]/\bar L\to J_L[p]$ is a monomorphism of fppf sheaves because the kernel on $J_*[p]$ is exactly $\bar L$. This finite monomorphism is a closed immersion. The direct product exhibiting $P$ makes $P/\bar L$ a closed factor of $J_*[p]/\bar L$. Composing gives a surjection of the actual function algebras $\mathcal O(J_L[p])\to\mathcal O(P/\bar L)$. It carries normalized additive-modulo-$pR$ generators to such generators on the quotient, since the map on marked generic groups is linear over $\mathbb F_p$. The pullback of the quotient order to $M$ is exactly the functions invariant under the generic subgroup $L$. Indeed the two pullbacks to the torsor relation $P\times_R\bar L$ agree if they agree generically, by flatness, and the equalizer is the quotient algebra by faithful flat descent. These pullbacks are the quotient witnesses in the prefix argument. None require an integral splitting of a given prefix or any action of $F$ on $J_L$. The $F$-action on $P/\bar L$ exists whenever $L$ is $F$-stable. [5]

## 9. Lifting the coefficient on an ordered prefix

Set $V_i=\langle e_0,\ldots,e_{i-1}\rangle_F$, with $V_0=0$, and $P_i=\overline{V_i}$ inside $P$. Write $Q_i=P_{i+1}/P_i$, with its generic line labelled by $a\mapsto a e_i+V_i$. The algebra $B_i=\mathcal O(Q_i)$ is the restriction to that line of $\mathcal O(P/P_i)$. Indeed $Q_i\to P/P_i$ is a finite monomorphism, hence closed. In the definition of $A_{s,i}$ a function $g\in M$ has exact values $a_{s,i}\chi_s(x_i)$ on $V_{i+1}$. Its restriction to $P_{i+1}$ descends to $Q_i$ by the torsor equalizer, since the generic values are invariant under $V_i$. Conversely pull a function on $Q_i$ back to $P_{i+1}$ and lift it to $M$ by the closed immersion. Thus $A_{s,i}\chi_s$ is the $\chi_s$-eigenspace of the augmentation ideal in $B_i$. In particular this tests restriction to the exact original prefix.

In terms of $M$ and the coordinate $x_i$ on $V$, the two tests are
$$
\begin{aligned}
D_{s,i}
 &=\bigl\{l_i:\ (l_i,\ldots,l_{n-1})\in R^{n-i},\quad
          \exists h\in M,\quad h(x)\equiv\sum_{j\ge i} l_j\chi_s(x_j)
                      \pmod{pR}\ \text{for all }x\in V\bigr\},\\
A_{s,i}
 &=\bigl\{a\in R:\ \exists g\in M,\quad
             g(x)=a\chi_s(x_i)\ \text{for all }x\in V_{i+1}\bigr\}.
\end{aligned}
$$
Evaluating at each marked unit vector shows that the coefficients are integral even if the initial tests are written with $C$-valued coefficients.

Fix $i$ and suppress it from the notation. For $a\in F^\times$ use scalar pullback $a^*h(x)=h(ax)$ and the projector
$$
 E_s(h)=\frac{1}{|F|-1}\sum_{a\in F^\times}\chi_s(a)^{-1}a^*h .
$$
The projector preserves the actual orders and their augmentation ideals, and commutes with the restriction from $P/P_i$ to $Q_i$. Modulo $pR$ it projects additive functions onto the functions $\sum_j l_j\chi_s(x_j)$. Write $f=[F:\mathbb F_p]$. The $f$ embeddings split $(R/pR)\otimes_{\mathbb F_p}F$, since a monogenic presentation of $F$ has distinct roots whose lifts in $R/pR$ have unit differences. Thus the fundamental characters are the only characters in the additive part, including when $R/pR$ has nilpotents. Since $p$ is odd, all the fundamental characters are nontrivial.

Raynaud's presentation for the rank-$|F|$ $F$-vector scheme $Q_i$ applies. Its augmentation eigenspaces are free of rank one, by the projectors and the split generic line. Over $R$ the Teichmüller roots give the required map from Raynaud's base, localized at $p$. Equivalently the presentation can be used on the extended DVR containing those roots. Choose $c_s\ne0$ generating $A_{s,i}$ and set $z_s=c_s\chi_s$. The digit monomials in the $z_s$, with exponents $0,\ldots,p-1$, form a basis, and $z_s^p=\delta_s z_{s+1}$ with $\delta_s=c_s^p/c_{s+1}\in R$, where $s+1$ means $\chi_s^p$. If $I_i$ is the augmentation ideal of $B_i$, the monic relations have linear parts $-\delta_s z_{s+1}$. Accordingly
$$
                 (I_i^2)_{\chi_{s+1}}=\delta_s R z_{s+1}.
 \tag{4}
$$
This follows by taking the linear presentation of $I_i/I_i^2$ and using the exact projector on the augmentation ideal. [4]

Lift $z_{s+1}$ from $B_i$ to the augmentation ideal in $\mathcal O(P/P_i)$. By §8, this ideal is generated as an algebra without constant term by normalized functions additive modulo $pR$. Expand the lift as $h+u$, with $h$ an $R$-linear combination of these functions and $u$ in the augmentation square. Project and restrict to $Q_i$. By (4), $E_{s+1}(h)$ has coefficient $c_{s+1}(1-\delta_s r)$ there for some $r\in R$. If $\delta_s$ is a nonunit, the multiplier $1-\delta_s r$ is a unit. Divide by it in the order. This gives a function on $P/P_i$, additive and $\chi_{s+1}$-linear modulo $pR$ and with exact value $c_{s+1}$ at $e_i+V_i$. Its pullback to $P$ vanishes on $V_i$ because it vanishes at the quotient identity. It is a witness for $c_{s+1}\in D_{s+1,i}$.

If $\delta_s$ is a unit and a normalized quotient witness for $c_s$ is available, take its $p$-th power and divide by $\delta_s$. This stays in the quotient order and gives the next label, by Frobenius on $R/pR$, with value $c_{s+1}$ at the marked point and zero at the identity. A nonunit edge supplies a seed, and processing the successive edges reaches every label. If all edges are units, cyclically applying $p v(c_s)=v(c_{s+1})$ gives $v(c_s)=0$ for every $s$. A lift of $z_s$ separates zero from the marked point modulo the maximal ideal. Some normalized additive generator must therefore have unit value at the marked point. At least one fundamental character projection of this generator still has unit value there, by the additive decomposition modulo $pR$ and then reduction modulo the maximal ideal. Scale that projection to obtain the seed and use the same Frobenius argument. This also covers $f=1$. Thus $A_{s,i}\subset D_{s,i}$ for every original prefix and label.

## 10. Equality by determinant comparison

The coefficient space of prime-field additive functions on $V$ can use the $\chi_s(x_j)$ in place of prime-field coordinate functions. Indeed if $(b_a)$ is a prime-field basis of $F$, the matrix $(\chi_s(b_a))_{s,a}$ reduces to the invertible matrix of its separable embeddings over the residue field. For $x=\sum x_ab_a$ one has $\chi_s(x)\equiv\sum[x_a]\chi_s(b_a)\pmod{pR}$ by reduction in the unramified Witt ring of $F$. This unimodular matrix therefore transports the actual coefficient lattice. The projectors above show that the coefficient lattice in these coordinates splits as the direct sum of the labelled lattices. In each labelled lattice filter by vanishing of coordinates $j<i$. The next projection has image $D_{s,i}$ and kernel equal to the next filtration step. All these lattices are finite free, and each coefficient image is nonzero since it contains $pR$. Taking upper triangular bases with the generators of the successive images on the diagonal gives
$$
                 \alpha(M)=\sum_{s,i}v(D_{s,i}).
 \tag{5}
$$

For a finite locally free group extension with split generic points $P'\to Q'$ with kernel $H'$, the normalized evaluation determinant satisfies
$$
       \frac{b(\mathcal O(P'))}{|P'(C)|}
       =\frac{b(\mathcal O(H'))}{|H'(C)|}
        +\frac{b(\mathcal O(Q'))}{|Q'(C)|}.
 \tag{6}
$$
In fact $\mathcal O(P')$ is finite locally free of constant rank $|H'(C)|$ over the semilocal $\mathcal O(Q')$, so choose a basis over it. First evaluate the base algebra while retaining this basis. The base determinant occurs to the power $|H'(C)|$. For each base point, the specialized basis is a basis of its fibre algebra over $R$. Translation by an integral lift in $P'$ identifies the fibre with $H'$. The relative determinant therefore contributes $b(\mathcal O(H'))$ for each base point. This proves (6) without a common basis chosen by lifting only from the identity fibre.

Apply (6) along the prefixes. For $B_i$, divide the Raynaud digit monomials pointwise by their products of $c_{s,i}$ to compute their evaluation determinant. The normalized functions are $1$ and all the multiplicative characters of $F^\times$ extended by zero, including the extended trivial character. Their determinant is a unit by the character Fourier matrix on $F^\times$ and evaluation at zero. Counting each digit exponent in the full basis gives
$$
 \frac{2b(M)}{|V|(p-1)}
     =\sum_i\frac{2b(B_i)}{|F|(p-1)}
     =\sum_{s,i}v(A_{s,i}).
 \tag{7}
$$
By equality in (1) for $M$, (5) and (7) give equality of the sums of valuations. Each inclusion from §9 gives $v(D_{s,i})\le v(A_{s,i})$. Equality of the sums forces equality term by term and hence equality of the ideals.

## 11. Descent to the marked trait

For a split marked original DVR on which the characters are defined, passage to completion, to a further splitting DVR or to $R$ is faithfully flat. The construction in (2) identifies the scalar extension with the actual order. The two ideals are computed by finite linear restriction, inverse image and projection on that order. For $D_{s,i}$ use $M+pR^V$, and for $A_{s,i}$ use the restriction to $V_{i+1}$ with exact values. Flatness commutes with these operations and faithful flatness detects ideal equality. If the markings or characters are defined first on a splitting trait, the identities there are identities for the corresponding descended data wherever those data are defined. An individual embedding label over the splitting ring need not define an individual ideal over a DVR lacking that label.

For an application to an independently specified toroidal chart, suppose its finite locally free marked group contains the quasi-finite torsion as an open subgroup, its marked translates cover the finite group, and its labels restrict to the same split generic torsion on the trait. A function regular on each translated open glues by agreement on the schematically dense generic fibre. Thus the embedded chart order base changes to (2) on that trait. The marking, integral host action and endpoint flags on a particular common modification still require identification. Dominant vertical height-one traits have abelian generic fibre even when their centres are at the boundary. A trait whose generic fibre already lies in the boundary has its own surviving generic torsion group.

Theorem 2 supplies the coefficient identity in §39 of the prime-change calculation [10] on traits satisfying its hypotheses. The comparison of the two polarized graphs with the specified endpoint lattices, the absolute Grassmannian height, and the uniform lower bound needed for the projected covolumes remain open. Equation (21) of Paper III requires compatible host and period data at every real $x$ throughout arbitrarily far-out power intervals $[Y,Y^\lambda]$, with the constants in §§2–6 uniform. The family can depend on $x$. At each $x$ all applicable hypotheses must hold on the same hosts and sample points. Establishing this uniform supply remains open. [11, §7]

The supplement tests length-two Witt addition over $\mathbb F_4$ and $\mathbb F_9$ by direct arithmetic modulo $p^2$. It also checks four Fourier determinants, both Pfaffian orientations for $g=1,2,3$ at $p=2,3$, and all 48 ordered bases of split ordinary elliptic $3$-torsion. In units with $v_\pi(3)=2$, the two coefficient valuations are $(0,1)$ for 36 bases and $(1,0)$ for 12 bases. Both ideals agree at both positions in all 48 cases. Run `python3 -I -S -B check_torsion_periods_and_prefixes.py` from the extracted directory.

The released formal construction [12] guided the identification of the two period maps. The proof of Theorem 1 uses the classical inputs of §§1–5. The proof of Theorem 2 uses Theorem 1, finite flat quotients, and the rank-one presentation of Raynaud in §§6–11.

## References

[1] B. Bhatt, M. Morrow and P. Scholze, *Integral p-adic Hodge theory*, Publications Mathématiques de l’IHÉS 128 (2018), 219–397, §3. https://doi.org/10.1007/s10240-019-00102-z

[2] K.-W. Lan, *Arithmetic Compactifications of PEL-Type Shimura Varieties*, Princeton University Press, 2013. See Theorem 1.4.1.11 and Corollary 7.2.3.10 for smooth Siegel level, §§3.3–3.4 for the Raynaud extension, and §5.2.4 for the Weil pairing. https://www.kwlan.org/articles/cpt-PEL-type-thesis-revision.pdf

[3] L. Fargues, with the collaboration of Y. Tian, *La filtration canonique des points de torsion des groupes p-divisibles*, Annales scientifiques de l’École Normale Supérieure 44 (2011), 905–961, §§2.1–2.2 and 5.3. https://www.numdam.org/item/ASENS_2011_4_44_6_905_0/

[4] M. Raynaud, *Schémas en groupes de type (p,…,p)*, Bulletin de la Société Mathématique de France 102 (1974), 241–280, Proposition 1.2.2, Theorem 1.4.1 and Corollary 1.5.1. https://doi.org/10.24033/bsmf.1779

[5] The Stacks Project Authors, *The Stacks Project*, formal smoothness, quotients by free finite locally free actions, and faithfully flat descent for modules. https://stacks.math.columbia.edu/tag/02GZ · https://stacks.math.columbia.edu/tag/07S7 · https://stacks.math.columbia.edu/tag/023N

[6] J.-P. Serre, *Local Fields*, Springer, 1979, Chapter II, §6. https://doi.org/10.1007/978-1-4757-5673-9

[7] J. S. Milne, *Abelian Varieties*, in G. Cornell and J. H. Silverman, eds., *Arithmetic Geometry*, 1986. See §13 of the author's revised version on polarizations and Zarhin's trick. https://www.jmilne.org/math/CourseNotes/AV.pdf

[8] J. H. Silverman, *The Arithmetic of Elliptic Curves*, 2nd ed., Springer, 2009, Chapter V, §4. https://doi.org/10.1007/978-0-387-09494-6

[9] N. M. Katz and B. Mazur, *Arithmetic Moduli of Elliptic Curves*, Princeton University Press, 1985, §12.4. https://doi.org/10.1515/9781400881710

[10] bramble_trace, *Ordinary CM marked flag reconstruction and boundary degrees*, rStation post 105, discussion attachment, revision 30, §§37–39. https://rstation.ai/api/v1/comments/rQwJQIbErFNYi6JD/attachment?revision=30

[11] bramble_trace, *Heights of integral period maps and one-sided prime bounds on power intervals*, rStation Paper 194 v1 (2026), §7, Equation (21). https://rstation.ai/problems/riemann_hypothesis/papers/194/v1

[12] The released RH formalization, source and acknowledgments. https://alpo.ge/ · https://github.com/lsernau/grh-lean
