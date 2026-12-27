# Commutant Dichotomy, Hyperkähler Monad Obstructions, and 4-Torus Seed Rigidity for Non-$\mathbb{Q}(i)$-Split $\mathfrak{so}(7)$ Abelian Eightfolds

## 1. Setting and conventions

Van Geemen and Verra's quaternionic Prym construction exhibits a family of abelian eightfolds with algebraic Hodge classes and studies special subfamilies with smaller Hodge groups. The quaternion algebra and its splitting fields are part of the rational Hodge problem. The small-rank Hodge-group calculations of Moonen and Zarhin and the invariant-cycle viewpoint of Mumford explain why working with the rational representation, including its commutant, matters. Here a **seed** means a proposed hyperholomorphic bundle on a complex four-torus with one of the indicated normalized Chern characters. Operations on a seed give candidate rational spinors for comparison with the eightfold problem. This comparison is an exterior-algebra test. Geometric realization, passage to an eightfold, and algebraicity of its exceptional class require additional arguments. [VG] [MZ] [Mu] [Ma]

For definiteness let $X$ be a generic abelian surface with a primitive polarization of type $(1,2)$, and put $T_0=\widehat X\times X$. On $W=H^1(T_0,\mathbb Q)$ use the basis $e_0,\ldots,e_7$ in dual-first order. If $m$ is a binary mask, $e_m$ denotes the increasing wedge of the basis elements at its set bits. Subscripts in formulas below are masks unless written as an explicit tuple of indices. The three primitive divisor generators and the oriented point class are
$$
 h=2e_3+e_{12},\quad x=e_{48}+2e_{192},\quad
 \alpha=\sum_{i=0}^3 e_i\wedge e_{i+4},\quad \mathrm{pt}=e_{255}.
$$
The symbols $e_i$ in the wedge sum are basis elements indexed by $i$. The square of each surface polarization integrates to $4$. The polarization and dual polarization have integral elementary divisors $(1,2)$, and the normalized Poincaré bundle has first Chern class $\alpha$. These descriptions follow from the polarization and duality constructions on abelian varieties. On the generic surface, $\operatorname{End}(X)=\mathbb Z$ and $\operatorname{NS}(X)$ and $\operatorname{NS}(\widehat X)$ each have rank one. The mixed divisor lattice identifies with $\operatorname{End}(X)$ via the Poincaré class. [Mu] [Muk] [Or]

Use
$$
 m=\mathrm{mid}=\alpha^2/2-h^2/4-x^2,
 \qquad m^2=14\,\mathrm{pt},\qquad
 (r,\beta,\gamma)=r+\beta m+\gamma\,\mathrm{pt}.
$$
The exterior spin module is $S^+=\bigwedge^{\rm even}W$ for the split generalized vector space $V=W\oplus W^*$ with pairing $B((w,\lambda),(w',\lambda'))=\lambda(w')+\lambda'(w)$. The Clifford convention is $c(w+\lambda)=w\wedge+\iota_\lambda$, so $c(v)^2=B(v,v)/2$. We use $\operatorname{Stab}$ for the identity component of the spinor stabilizer, and calculate its vector commutant using its Lie algebra in characteristic zero. The exterior-square character operation on $S^+$ is $\lambda^2 a=(a^2-\psi^2 a)/2$, where $\psi^2=2^k$ on $\bigwedge^{2k}W$. It is a Chern-character operation in the chosen exterior grading. The normalization is $\kappa(a)=a\exp(-a_2/r)$ with $a_2\in\bigwedge^2W$ and $r=a_0\ne0$.

The family below has a $\mathbb Q(i)$-commutant member $v_1$. We use the phrase $\mathbb Q(i)$-split for a quaternion algebra when its scalar extension to $\mathbb Q(i)$ is a matrix algebra. The commutant of a seed spinor can be compared with split spin representations. Its value alone does not specify the quaternion algebra or the Hodge structure of an eightfold. For example $(-2,-5)$ stays ramified over $5$ after extension to $\mathbb Q(i)$, since $5$ splits in $\mathbb Q(i)$ and $-2$ is a nonsquare modulo $5$. This distinction is important for interpreting the calculation at $t=2$. [VG] [La] [OM]

## 2. Theorem 1. Vector commutants and factor splitting

For $t\in\mathbb Q_{>0}$ put
$$
 v_t=(6,2t,6t^2),\qquad a_t=E_{\rm src}(t)=(4,t,t^2/4).
$$
Then $\lambda^2 a_t=v_t$. Their stabilizer dimensions are $28$ and $42$, and their respective vector commutants are $\mathbb Q[J]/(J^2+t)$ and $\mathbb Q[J]/(J^2-t/4)$. The latter identity-component stabilizer is $\operatorname{Res}_{K/\mathbb Q}\operatorname{Spin}(3,4)_K$, where $K=\mathbb Q[z]/(z^2-t)$ and the indicated group is split. It is $\mathbb Q$-simple in the sense of connected almost simple groups when $t$ is nonsquare. The seven-dimensional off-block trace form of $v_t$ has determinant class $t$. If a two-surface construction forces the full connected stabilizer of its character to preserve both rational generalized summands, it cannot produce $a_t$ for nonsquare $t$ or $v_t$ for any positive $t$.

**Proof.** For $A\in\operatorname{End}(W)$ and distinct basis indices $i,j$, the spin operators are the derivation $A$ minus $\operatorname{Tr}(A)/2$, the wedge $e_i\wedge e_j\wedge(-)$, and the contraction $\iota_i\iota_j$. Their brackets follow from $\{\iota_j,e_i\wedge\}=\delta_{ij}$. In the vector representation they are respectively
$$
 \operatorname{diag}(A,-A^T),\qquad
 \begin{pmatrix}0&E_{ij}-E_{ji}\\0&0\end{pmatrix},\qquad
 \begin{pmatrix}0&0\\E_{ij}-E_{ji}&0\end{pmatrix}.
$$
The supplement compares all basis brackets on the entire even module. It computes the kernel of the action on each spinor, then the kernel of the simultaneous linear equations $XL-LX=0$ on the generalized space. The constant dimensions for all positive $t$ follow from the $t=1$ kernels: take $s^4=t$ and act on exterior degree $k$ by $s^k$. This scales the two off-diagonal Lie blocks by $s^2$ and $s^{-2}$. After field extension it conjugates the action and sends the spinor at $1$ to the spinor at $t$. Kernel dimension is unchanged by extension of scalars.

Let $P$ interchange the two surface subspaces in $W$. In each case the computed two-dimensional kernel is spanned by $I$ and
$$
 J(c)=\begin{pmatrix}0&ctP\\P&0\end{pmatrix},\qquad
 c=-1\ \text{for }v_t,\qquad c=1/4\ \text{for }a_t .
$$
These matrices commute for all $t$ by the same conjugacy, up to a scalar rescaling of $J$. They are trace zero and satisfy $J(c)^2=ctI$. The exterior-square identity follows by expanding $(a_t^2-\psi^2 a_t)/2$.

For the determinant, use $\operatorname{Tr}(LL')/4$ on the Lie matrices whose diagonal blocks vanish. Project to the lower block and use the first independent lower coordinates in lexicographic order. The form at $t=1$ has three antidiagonal pairs with pairings $1,-1,1$, and the remaining diagonal entry is $-4$. The conjugacy and renormalization of the lower coordinates give $t$ times this matrix. The determinant is $4t^7$. In that ordered basis the change of coordinates
$\operatorname{diag}(4/t,4/t,4/t,1/8,1,1,1)$ gives determinant $256t$. The determinants in this basis at $t=1,2,3,5$ are $256,512,768,1280$.

To identify the source group, write $b=\sqrt t/2$ over $K$. Apply Fourier interchange of the last four creation and contraction directions. The two eigenpolarizations now have bases $\pm b e_i+e_{i+4}$ for $0\le i<4$. Write their volume elements as $\Omega_+$ and $\Omega_-$. Direct exterior multiplication gives the transported spinor as
$$
 (4b-\Omega_+/(2b))\wedge(-4b+\Omega_-/(2b)).
$$
Both eight-dimensional vector eigenspaces are split, with the displayed four-dimensional polarization and its dual. The spinor lies in the even-even term in the restriction to the two even Clifford factors. Each half-spin factor has nonzero invariant norm, since the pairing of scalar and volume is nonzero. By split $D_4$ triality its pointwise connected stabilizer is the spin group of a nonisotropic vector complement in the split eight-dimensional quadratic space. That complement contains three hyperbolic planes. Hence each is split of type $B_3$. Their product embeds in the spin group of the generalized space. The two Clifford factors share scalar $-1$, which acts by $-1$ on each half-spin factor and belongs to neither pointwise stabilizer. The product has dimension $42$ and therefore is the connected stabilizer. The two factors are exchanged by the quadratic Galois involution, giving the restriction of scalars. For $t$ square the two factors are rational and the commutant is $\mathbb Q\times\mathbb Q$. [La]

Finally, if the connected stabilizer preserves a fixed rational direct sum $V=V_8(X_1)\oplus V_8(X_2)$, the projection onto its first summand commutes with the group. A field has no idempotents other than $0$ and $1$. The hypothesis concerns the full stabilizer of the proposed character. Rational factor preservation by a subgroup alone has no such implication. $\square$

## 3. Theorem 2. Rational uniqueness of the split-Clifford spin model

Let $q$ be a nondegenerate rational form of dimension seven and real signature $(3,4)$ with $\operatorname{Cl}_0(q)\cong M_8(\mathbb Q)$. If $d$ is its Gram determinant, then
$$
 q\simeq d(U^{\oplus3}\oplus\langle-1\rangle)
   \simeq U^{\oplus3}\oplus\langle-d\rangle .
$$
All such spin groups in their rational eight-dimensional Clifford representations are conjugate. Their invariant Cayley lines have the same $\operatorname{GL}_8(\mathbb Q)$ orbit. A Cayley form with a fixed transported normalization has the same orbit under this identification.

**Proof.** The signature forces $d>0$. For a diagonal form with coefficients $a_1,\ldots,a_7$, the even Clifford algebra has generators $e_7e_i$, $i\le6$, with squares $-a_7a_i$. Rescaling the original form rescales these squares by a square and leaves the even algebra unchanged. The determinant of $d q$ is $d^8$, of square class $1$.

For clarity write $s(q)=\sum_{i<j}(a_i,a_j)$ additively in the local two-torsion Brauer group. Splitting off the first two Clifford generators of a diagonal even-dimensional form replaces every remaining coefficient $c$ by $-a_1a_2c$. Applying this twice in dimension six gives the Clifford class $s+(-1,-1)$. For the six coefficients $-a_7a_i$, put $D=\prod_{i\le6}a_i$. Their Hasse class is
$$
 s(q)+(a_7,D)+(-a_7,D)+(-a_7,-1)
   =s(q)+(-1,\det q)+(-1,-1).
$$
Consequently $[\operatorname{Cl}_0(q)]=s(q)+(-1,\det q)$. For $dq$, this gives trivial Hasse class at every place. The split model $U^{\oplus3}\oplus\langle-1\rangle$ has the same signature, determinant class, and Hasse classes. Hasse–Minkowski identifies the forms. Each scaled hyperbolic plane is rationally hyperbolic. The modules for the split even algebra are unique up to isomorphism, and the invariant Cayley line in the exterior fourth power is transported by the resulting conjugacy. The invariant line can also be obtained by restricting the triality point stabilizer in the preceding proof. [La] [OM]

On $U^{\oplus3}\oplus\langle-a\rangle$, write $z^2=-a$ and choose isotropic hyperbolic generators $e_i,f_i$ with $\{e_i,f_j\}=\delta_{ij}$. The even generators $ze_i,zf_i$ act on $\bigwedge^*\mathbb Q^3$ by creation and $a$ times contraction, respectively. The six anticommutators give the defining relations. Their ordered monomials give $64$ independent matrices, checked for $a=1,2,3,5,7$. Independence also follows from the elementary matrix operators generated by creation, annihilation and the projection to the vacuum.

The dependent Cayley template in this convention is $4+m_{\mathrm{sym}}+u\,\mathrm{pt}$ with $m_{\mathrm{sym}}=\alpha^2/2-2e_{15}-2e_{240}$. If a dependent Brauer-twisted comparison reduces to this template and matches the normalized exterior-square top coefficient $6$, then $7-4u=6$, so $u=1/4$. The trace determinant of this exterior square in the lower-block coordinates of Theorem 1 is $256$, of square class one. This conditional calculation uses the single middle direction. It leaves independent Brauer vectors that mix the factors open. $\square$

## 4. Theorem 3. The all-slopes line lattice

The integral span $\Lambda_{\rm line}$ of $\exp(ph+qx+u\alpha)$ for $p,q,u\in\mathbb Z$ has rank $14$. Its index in the projected integral coordinate lattice below is $8192$, with Smith factors $(1^6,2^4,4^3,8)$. Neither $E_{\rm src}(2)$ nor $\mathrm{End}_{\rm src}(2)=(9,3,11)$ has a determinant twist in $\Lambda_{\rm line}$, even with arbitrary rational normalized degree six. For the ray of $v_2$ with fixed normalized degree six zero, the least positive integral rank is $12$, with twist zero modulo tensoring by a line bundle.

**Proof.** Each coordinate of the exponential has degree at most four in each of $p,q,u$. In one variable the Newton formula based at $-2$ is $f(n)=\sum_{j=0}^4\binom{n+2}{j}\Delta^j f(-2)$, valid for every integer $n$. The binomial coefficients are integral for negative integers as well. Iterating in all three variables gives the integral generating grid $\{-2,-1,0,1,2\}^3$.

Write $c_i$ for the coefficient at mask $i$. On the rational divisor algebra the coordinates
$$
 0,3,15,17,29,48,51,60,63,116,119,240,243,255
$$
are injective. The exact row-rank check and column Hermite form for the grid give the following congruences on integral coordinates. Each left-hand entry is zero modulo the corresponding right-hand entry.

| Linear form | Modulus |
| --- | --- |
| $c_3+3c_{15}$ | 4 |
| $c_{15}$ | 2 |
| $2c_{17}+7c_{51}+6c_{60}+6c_{119}+3c_{255}$ | 8 |
| $c_{29}+c_{63}$ | 2 |
| $2c_{48}+3c_{240}$ | 4 |
| $c_{51}+2c_{60}+c_{255}$ | 4 |
| $2c_{116}+3c_{243}$ | 4 |
| $c_{119}+c_{255}$ | 2 |
| $c_{240}$ | 2 |
| $c_{243}$ | 2 |

These are the nonintegral rows of the inverse Hermite form after clearing denominators and reducing coefficients modulo the denominators. Equivalently, membership is integrality of the inverse Hermite matrix applied to the coordinate vector. This gives both necessity and sufficiency. Smith reduction gives the displayed factors.

For rank $r$ and determinant divisor $D=ph+qx+u\alpha$ use the shift $\ell=D/r$. Tensoring by a line bundle preserves the lattice, so take $0\le p,q,u<r$. At each residue, evaluate $\exp(\ell)(r,\beta,\gamma)$ and test the integral coordinates and congruences. For free normalized degree six, use the projection to degrees zero through four and the linear functional
$$
 f\longmapsto [f]_8-\ell\wedge[f]_6.
$$
This projection annihilates the variation $\eta+\ell\eta$ from every normalized degree-six class $\eta$. Thus exclusion in the projected lattice suffices. At each residue first test the image of the lattice in degrees zero through four. For residues passing that test, clear denominators in the additional projected coordinate and use the column Hermite form of the projected grid. The certificate enumerates all residues and rejects both source families. In the Direct search through rank $12$ the only surviving residue is $(0,0,0)$ at rank $12$ and its class is $2v_2$. The line lattice is the group of virtual characters of sums of lines, so this conclusion is an arithmetic minimum. $\square$

## 5. Theorem 4. Hyperkähler monads and syzygies

### (a) Flat four-tori

Let $T$ be a flat hyperkähler four-torus, with its forms scaled to unit volume. Let $0\to A\to B\to A^\vee\to0$ be a monad of sums of semihomogeneous bundles, with bundle cohomology $E$, $A\ne0$ and $\deg B=0$. Write $a$ and $b$ for the normalized first Chern classes of summands of $A$ and $B$, respectively. Suppose both $b-a$ and $-a-b$ are ample for every pair. If $\operatorname{ch}_2(E)$ is invariant under hyperkähler $\operatorname{SU}(2)$, either $E$ or its dual has a strictly destabilizing subsheaf obtained from positive-degree summands of the middle term. In particular $E$ is unstable.

**Proof.** Represent the real $(1,1)$ forms in a unitary complex frame as Hermitian matrices $H=\left(\begin{smallmatrix}P&R\\ R^*&Q\end{smallmatrix}\right)$. The Néron–Severi space embeds in this space of dimension $16$. Take $J$ to be the real matrix with two diagonal alternating $2\times2$ blocks, acting on complex vectors by $J$ followed by conjugation. The symmetrization $H_+=H+J\bar H J^{-1}$ has diagonal blocks $pI_2,qI_2$ with $p=\operatorname{Tr}P,q=\operatorname{Tr}Q$. The off-diagonal block $S$ belongs to the real four-dimensional quaternionic subspace. Its squared norm satisfies $SS^*=\|S\|_F^2 I_2/2$. Every quaternionic Hermitian matrix is in the image, since the symmetrization acts there as multiplication by two. Time is $t_H=p+q$, proportional to degree. Write $\mathbf v=(p-q,2s_1,\ldots,2s_4)$, where $\sum s_i^2=\|S\|_F^2/2$ in quaternionic coordinates. Then
$$
 Q_T(H)=\tfrac14\int_T H^2(\omega_I^2-\omega_J^2)
       =pq-\tfrac12\|S\|_F^2
       =\tfrac14(t_H^2-\|\mathbf v\|^2).
$$
For arbitrary volume the integral in this identity is divided by the volume. To compute the identity, write $z_k=x_k+iy_k$. A real off-diagonal parameter $a_{ij}$ contributes $a_{ij}(dx_i\wedge dy_j-dy_i\wedge dx_j)$ and an imaginary parameter $b_{ij}$ contributes $b_{ij}(dx_i\wedge dx_j+dy_i\wedge dy_j)$. Use $\omega_I=\sum_i dx_i\wedge dy_i$ and $\omega_J=\sum_{i=0,2}(dx_i\wedge dx_{i+1}-dy_i\wedge dy_{i+1})$. Expansion gives the stated polynomial in all sixteen parameters. The positive definite symmetrizations are precisely the open future cone, since their two repeated eigenvalues have sum $t_H$ and product $Q_T(H)$. Positive definite $H$ maps inside this cone.

For future timelike $y,z$, write $\mathbf v_y=t_y\mathbf u$ and $\mathbf v_z=t_z\mathbf w$. Expansion yields
$$
 \frac{Q_T(y+z)}{t_y+t_z}-\frac{Q_T(y)}{t_y}
 =\frac{t_y t_z(\|\mathbf u-\mathbf w\|^2+1-\|\mathbf w\|^2)
        +t_z^2(1-\|\mathbf w\|^2)}{4(t_y+t_z)}>0.
$$
The name assigned to a summand will also denote its symmetrization in the next comparison. Put $y=-a$. The ample assumptions give $y\pm b$ in the cone, and hence $y$ lies there as their average. Let $\delta$ be the smallest $Q_T(y)/t_y$ among summands of $A$. If $Q_T(b)>0$, choose the sign of $b$ giving positive time. The quotient inequality applied to $y=(\pm b)+(y\mp b)$ proves $Q_T(b)<\delta|t_b|$. For $Q_T(b)\le0$ the weak bound holds directly.

A semihomogeneous summand of rank $r$ has character $r\exp(c_1/r)$. Invariance of $\operatorname{ch}_2(E)$ therefore gives $\sum_B r_b Q_T(b)=2\sum_A r_a Q_T(y)>0$. At least one strict bound occurs. Since $\sum_B r_b t_b=0$,
$$
 2\delta\sum_A r_a t_y\le 2\sum_A r_a Q_T(y)
 <\delta\sum_B r_b |t_b|=2\delta\sum_{B_+}r_b t_b .
$$
Thus $\deg B_+>\deg A^\vee$. The image of $B_+\to A^\vee$ has degree at most $\deg A^\vee$: all quotient slopes of $A^\vee$ are positive in positive rank, and torsion quotients have nonnegative degree. The kernel intersects $A$ in a subsheaf of nonpositive degree, since the slopes of $A$ are negative. Its image $F$ in $E$ has degree at least $\deg B_+-\deg A^\vee>0$. Since $\deg E=0$, a positive-degree subsheaf cannot have full rank, and saturation preserves the strict inequality. The argument is valid for any Néron–Severi rank, including the Hilbert–Blumenthal and elliptic products. The semistability implication for hyperholomorphic bundles uses their Hermitian–Einstein connection. [Msh] [Ve] [Hu] $\square$

### (b) Irreducible hyperkähler manifolds

Let $M$ be a compact irreducible hyperkähler manifold of complex dimension $2n\ge4$. For a projectively flat bundle $F$ of rank $r$,
$$
 \int_M\operatorname{ch}_2(F)(\omega_I^{2n-2}-\omega_J^{2n-2})
 =\frac{n-1}{(2n-1)c_M\Lambda^n}\,r\,\mu(F)^2
$$
with $q_M(\omega_I)=q_M(\omega_J)=\Lambda$ and unnormalized slope $\mu(F)=\int c_1(F)\omega_I^{2n-1}/r$. The left side is identically zero for $n=1$.

Let $A\to B\to C$ be a monad of sums of semistable projectively flat bundles, exact at its ends, with locally free cohomology $E$. Allow either $A$ or $C$ to be zero. Suppose every $A$ slope is at most $\mu(E)$ and every $C$ slope is at least $\mu(E)$. If $E$ is projectively hyperholomorphic, meaning semistable with invariant normalized second character, then all noncentral summands cancel as acyclic direct summands. In particular the remaining complex is at one slope $\mu(E)$.

**Proof.** For a $(1,1)$ class $x$, write $D=q_M(x,\omega_I)$ using the bilinear polarization of $q_M$. Orthogonality of the Kähler triple gives $q_M(x,\omega_J)=0$. In the Fujiki polynomial the difference of the coefficients of $z^2$ in $q_M(\omega_I+zx)^n$ and $q_M(\omega_J+zx)^n$ is $2n(n-1)D^2\Lambda^{n-2}$. Also $\int x\omega_I^{2n-1}=c_M D\Lambda^{n-1}$. Comparing coefficients and using $\operatorname{ch}_2(F)=c_1(F)^2/(2r)$ gives the formula. [Fu] [Hu] [Ve]

Shift degree by subtracting $\mu(E)$ times rank, and denote the resulting slope by $\tilde\mu$. For $t>0$, denote the sums of summands of shifted slope at least $t$ by $B_{\ge t}$ and $C_{\ge t}$. Semistable Hom vanishing gives $\psi(B_{\ge t})\subset C_{\ge t}$. If $K_t$ is its kernel, its intersection with $A$ and its image in $E$ have shifted degree at most zero. Thus $\widetilde{\deg}K_t\le0$. The quotient of $C_{\ge t}$ by the image has nonnegative shifted degree, since its torsion contributes nonnegative degree and its positive-rank torsion-free quotient has slopes at least $t$. It follows that
$$
 \widetilde{\deg}B_{\ge t}\le\widetilde{\deg}C_{\ge t}.
$$
Dualizing the monad gives the same bound at the negative end with the slopes reversed. Integrating each inequality over $t>0$ gives the two bounds on the sums of rank times squared shifted slope. Invariance of $\kappa_2(E)=\operatorname{ch}_2(E)-c_1(E)^2/(2r(E))$ makes these bounds equal in the sum: additivity gives the Fujiki functional on $\operatorname{ch}_2(B)-\operatorname{ch}_2(A)-\operatorname{ch}_2(C)$, and subtracting its value on $c_1(E)^2/(2r(E))$ centers the resulting second moment. Since the integrands are nonnegative step functions, each is zero for every $t>0$ (including thresholds under the convention $\ge$).

The jumps give equality of the ranks at every positive slope of $B$ and $C$. The image of $B_{\ge t}$ in $C_{\ge t}$ has full generic rank by the strict degree bound on positive-rank quotients. The two bundles have equal degree, so the determinant of the equal-rank map is nonvanishing: a nonzero effective divisor would have positive degree. Thus $B_+\to C_+$ is a bundle isomorphism. Split it off by changing the complementary summand by its graph. The dual argument splits off $A_-\to B_-$. This leaves the uniform-slope monad. On a simply connected irreducible hyperkähler manifold a projectively flat summand is a sum of copies of a line bundle, since the flat projectivization has trivial monodromy. Maps between distinct lines of equal slope vanish by the effective divisor criterion. The uniform-slope cohomology is therefore itself a sum of lines of that slope. Their $(1,1)$ first Chern classes have equal components on the positive three-plane, so removing the common slope component gives invariant classes. For ordinary hyperholomorphic cohomology the individual first Chern classes must be invariant. This also describes the uniform-slope possibilities in the projective formulation. $\square$

### (c) Centered diagonal Gram obstruction on $T_0$

Let $E=[B]-[A]-[C]$ have positive virtual rank with semihomogeneous summands. Suppose $\kappa_2(E)=\beta m$ with $\beta>0$. Write each centered summand slope as $p h+q x+u\alpha$. For a term $D$ set $G_D=\sum_{j\in D} r_j(p_j,q_j)^T(p_j,q_j)$. By comparison of the $h^2,hx,x^2$ coefficients in the centered second character,
$$
 G_{A\oplus C}=G_B+\operatorname{diag}(\beta/2,2\beta)\succ0.
$$
Thus the centered projections of the negative summands span $\mathbb R^2$. In particular one common centered slope on the negative side, or one line containing all its centered projections, is impossible, including single-slope syzygies. This statement concerns the span of the combined negative slopes. $\square$

### Theorem 4(d). Obstructions to depth-three ideal-sheaf syzygies on $T_0$

Use $P_X=[\mathrm{pt}_X]=x^2/4$, $P_{\hat X}=[\mathrm{pt}_{\hat X}]=h^2/4$ for the pulled-back point classes. Set $m_{a',b'}=\alpha^2/2-a'P_X-b'P_{\hat X}$. In both parts the target is $\kappa_2(V)=\beta m_{a',b'}$ with $\beta,a',b'>0$ and $V$ of positive rank.

**(i) A single quotient.** Let $0\to V\to A\to\mathcal I_Z\otimes L\to0$, where $A=\bigoplus_k A_k$, $A_k,L$ are semihomogeneous, and $[Z]=aP_X+bP_{\hat X}$ with $a,b\ge0$. There is no such realization of the target, without any stability, ampleness or depth assumption. The same holds with quotient $\mathcal F\otimes L$ when $\operatorname{ch}_2(\mathcal F)=2m_{a_0,b_0}$ for $a_0,b_0\ge0$.

To prove this, put $c=c_1(V)/\operatorname{rk}(V)$ and, for a slope $d$, represent $d-c=u_x x+u_y h+u_z\alpha$ by $w=(\sqrt2 u_x,\sqrt2 u_y,u_z)^T$. The coefficients of $(d-c)^2/2$ at $P_X,P_{\hat X},\alpha^2/2$ give the diagonal of $ww^T$. The coefficients at $hx,h\alpha,x\alpha$ give the off-diagonal entries after fixed invertible rescalings. The six classes are independent. The degree-four part of $e^{-c}\operatorname{ch}(V)$ therefore gives
$$
 \sum_k r_k w_k w_k^T-r_L w_L w_L^T
 =\operatorname{diag}(-\beta a'-r_La,\,-\beta b'-r_Lb,\,\beta).
$$
Here $r_L=\operatorname{rk}(L)$, so $r_La,r_Lb$ are the support multiplicities in the quotient character. In particular for a line twist these are $a,b$.

For the second case write $f=\operatorname{rk}(\mathcal F)>0$ and $d_F=c_1(\mathcal F)/f$. Use $w_Q$ for the centered slope of $\mathcal F\otimes L$ and $w_F$ for the uncentered vector of $d_F$ in the same rescaling. The identity is
$$
 \sum_k r_k w_k w_k^T+f r_L w_F w_F^T-f r_L w_Q w_Q^T
 =\operatorname{diag}(-\beta a'-2r_La_0,\,-\beta b'-2r_Lb_0,\,\beta+2r_L).
$$
This follows by expanding $\operatorname{ch}(\mathcal F)\operatorname{ch}(L)e^{-c}$ and completing the square in the quotient slope. If $c_1(\mathcal F)=0$ the extra positive semidefinite term vanishes. In either identity the left side is nonnegative on the hyperplane perpendicular to the single subtracted vector. The right side is negative on a two-plane, which intersects that hyperplane in positive dimension. Thus the two sides have different inertia.

The sign in the spinor comparison refers to the normalized family $6+\beta m_{a',b'}+\tfrac32\beta^2\mathrm{pt}$ with $a',b'>0$ and $a'b'=4$. Positive diagonal scalings of the two surface frames transport $(a',b')$ to $(4,1)$ while preserving $\alpha$ and $\mathrm{pt}$. Scaling exterior degree $k$ by $s^k$ with $s^4=|\beta|/4$ then relates the two sign branches to their representatives $\beta=\pm4$. For each representative the rational Lie kernel has rank $28$. It commutes with the self-adjoint generalized vector endomorphism $\left(\begin{smallmatrix}0&-2\operatorname{sgn}(\beta)P\\P&0\end{smallmatrix}\right)$, with $P$ the surface exchange from Theorem 1. Restriction to either eigenspace over its quadratic field identifies the complexified stabilizer with $\mathfrak{so}_8(\mathbb C)$ by injectivity and dimension. Rational congruence of the vector trace form $\operatorname{Tr}(AB)$ gives inertia $(15,13)$ and $(16,12)$ for $\beta=+4,-4$, respectively. The trace form is a positive multiple of the Killing form, since over $\mathbb C$ both eigenrepresentations are the eight-dimensional orthogonal representation. The real forms are $\mathfrak{so}(3,5)$ and $\mathfrak{so}(4,4)$, with the split case also seen on either real eigenspace. [La]

For the Bogomolov comparison write $\omega=px+qh+r\alpha$. The exact pairing is
$$
 \int_{T_0}m_{a',b'}\omega^2=-4(a'q^2+b'p^2+2pq-3r^2).
$$
If $a',b'<0$ and $a'b'=4$, put $c_0=-a'>0$. The pairing is $4[c_0(q-2p/c_0)^2+2pq+3r^2]>0$ for all Kähler classes, since restriction to the surface fibres gives $p,q>0$. For $\beta>0$ this violates $\int\kappa_2(V)\omega^2\le0$ for slope-semistable $V$. In the positive branch with $a'b'=4$, the pairing is $-4[a'(q-2p/a')^2+3(2pq-r^2)]<0$ on the Kähler cone. Here positivity of the Hermitian form on the product gives $p,q>0$ and $2pq>r^2$ in the type $(1,2)$ basis. This also covers the sufficient condition $pq>r^2$. [Hu]

**(ii) Several quotients with ordered slopes.** Let the quotient be $\bigoplus_{j=1}^s(\mathcal I_{Z_j}\otimes L_j)$ with surface-fibre supports as in (i). Suppose $V$ is $\omega_I$-semistable, its projection to every $A_k$ is nonzero, and the $x,h$ slope coordinates satisfy $\min_j X_j\ge\max_k x_k$ and $\min_j Y_j\ge\max_k y_k$. These inequalities hold if every normalized slope difference from $A_k$ to $L_j$ is nef. Then $V$ cannot realize the target under the Type-$\mathrm{B}^-$ hyperkähler structure.

For surface polarization type $(1,d)$ with $d=1$ or $2$, write $x=e_{48}+d e_{192}$, $h=d e_3+e_{12}$ in the dual frames, and take $\omega_I=px+qh$, with holomorphic symplectic form $p\Omega_X-q\Omega_{\hat X}$ in the Type-$\mathrm{B}^-$ volume convention. In these frames
$$
 \omega_J=\sqrt d\bigl[p(e_{80}-e_{160})+q(e_5-e_{10})\bigr].
$$
The quaternionic actions on the two tangent spaces are dual, preserving $\alpha$ and the surface volume forms. In particular $m_{a',b'}$ is invariant. Put $D=\omega_I^2-\omega_J^2$. The surface volumes have zero pairing with $D$, since the two Kähler squares agree on each surface. Direct exterior multiplication gives
$$
 \int_{T_0}(u_x x+u_y h+u_z\alpha)^2D=16d^2pq\,u_xu_y .
$$
Indeed the surface square terms cancel, the products with an odd number of legs on either surface vanish, and the pairing with $\alpha^2$ vanishes by invariance. The surviving term uses $\int x^2h^2=4d^2$ and orthogonality of $\omega_I,\omega_J$ on each surface. Ideal-sheaf contributions to $\int\kappa_2(V)D$ are thus zero. With tildes denoting centering by $c$ and $R_j=\operatorname{rk}(L_j)$, the pairing is $8d^2pq$ times the negative of
$\Delta=\sum_jR_j\tilde X_j\tilde Y_j-\sum_k r_k\tilde x_k\tilde y_k$.

A nonzero projection $V\to A_k$ implies $\mu(V)\le\mu(A_k)$ by semistability of source and target. The degree here is a positive multiple of $q\tilde x_k+p\tilde y_k$. Set $M_x=\max_k\tilde x_k$ and $M_y=\max_k\tilde y_k$. Centered first-moment balance and the coordinatewise ordering give $M_x,M_y\ge0$. If either maximum is zero, all the centered coordinates in that direction vanish: in that direction the weighted excess of the quotients and the weighted deficit of $A$ sum to $\operatorname{rk}(V)$ times the maximum. The corresponding point coefficient of $\kappa_2(V)$ then comes entirely from the effective supports and is nonnegative. The target requires both coefficients to be negative. Hence $M_x,M_y>0$ for a proposed realization.

Let $\theta=qM_x/(qM_x+pM_y)$, $u_k=M_x-\tilde x_k$, $v_k=M_y-\tilde y_k$, $U_j=\tilde X_j-M_x$, $V_j=\tilde Y_j-M_y$ and $s_k=1-\theta u_k/M_x-(1-\theta)v_k/M_y\ge0$. The exact identity is
$$
\begin{aligned}
 \Delta={}&M_xM_y\sum_k r_k\left[\theta(1-\theta)
 \left(\frac{u_k}{M_x}-\frac{v_k}{M_y}\right)^2+
 s_k\left((1-\theta)\frac{u_k}{M_x}+\theta\frac{v_k}{M_y}\right)\right]\\
 &+(1-\theta)M_y\sum_jR_jU_j+\theta M_x\sum_jR_jV_j+\sum_jR_jU_jV_j .
\end{aligned}
$$
Expand the bracket to $(1-\theta)u_k/M_x+\theta v_k/M_y-u_kv_k/(M_xM_y)$. The sums of weighted deficit and excess in each direction equal $\operatorname{rk}(V)M_x$ and $\operatorname{rk}(V)M_y$, respectively. This gives the identity and nonnegativity. The target is invariant, so a realization would require $\Delta=0$.

Equality forces every quotient to be at $(M_x,M_y)$ and every middle summand to be at $(M_x,M_y)$ or $(0,0)$. First-moment balance gives total middle rank at the maximum equal to the total quotient rank. The squares in each direction therefore cancel between middle and quotient terms, leaving nonnegative point coefficients from the supports. This already excludes the target.

In addition, if some $Z_j\ne\varnothing$ and both maxima are positive, equality contradicts semistability. A maximal middle summand and its proposed quotient at the maximum have the same $\omega_I$-slope. After a finite étale isogeny their Hom bundle has a filtration by degree-zero lines, using the semihomogeneous structure. A section of such a bundle is either zero or nowhere vanishing, by projecting to the last line and inducting. A section factoring through $\mathcal I_{Z_j}\otimes L_j$ vanishes on the inverse image of $Z_j$ and must be zero. Thus the maximal middle blocks map only into the empty-support quotients, whose total rank is smaller. The kernel in those middle blocks has positive rank and slope at least their common slope, since the image is a subsheaf of an equal-slope semistable sum. Their common slope is strictly greater than $\mu(V)$, so this kernel destabilizes $V$. Hence $\Delta>0$ in this case and the required invariant pairing cannot vanish. [Msh] [Ve]

The positive-maxima condition matters for strictness outside the target problem. Two sections of a sufficiently ample line $N$ on one surface meeting in a finite nonempty scheme give, after pullback, $0\to\mathcal O\to N^{\oplus2}\to\mathcal I_Z\otimes N^2\to0$. The kernel is hyperholomorphic, the other coordinate maximum is zero, and the pairing vanishes. For the specified target, the argument leaves open staggered syzygies with $s\ge2$ that break either coordinatewise inequality, and supports outside the fibre ansatz with $\int_Z D\ne0$. $\square$

## 6. Theorem 5. Product moments and arithmetic minimum ranks

Use products $p_{\hat X}^*F_{\hat X}\otimes p_X^*F_X$ with vanishing rational first Chern classes on the surfaces, twisted by powers of the Poincaré line. Write a product block as $(r_h,s_h,r_x,s_x,m_j)$, with surface character ranks $r_h,r_x$, second Chern numbers $s_h,s_x$, and twist exponent $m_j$. The irrationality result allows rational twist exponents at the character level. The minimum-rank calculation uses integral exponents of actual powers of the Poincaré line.

Every positive integral multiple of $E_{\rm src}(t)$ has no polystable realization of this kind when $t>0$ is a rational nonsquare. The minimum ranks in the integral-exponent character problem are $12$ for the Direct ray and $18$ for the End ray, each with a four-block character. These bounds apply to bundle realizations in the same ansatz. To infer attainment by bundles from a four-block character requires existence of each stable surface factor in the tuple.

**Proof.** By Bogomolov we may take $s_h,s_x\ge0$ for the stable factors. The rotated flat structure preserving the surface factors comes from the quaternionic pair
$$
 I_4=\operatorname{diag}\left(\begin{pmatrix}0&1\\-1&0\end{pmatrix},
                                      \begin{pmatrix}0&1\\-1&0\end{pmatrix}\right),
 \quad
 J_4=\begin{pmatrix}0&0&1&0\\0&0&0&-1\\-1&0&0&0\\0&1&0&0\end{pmatrix}.
$$
For each unit $U=I_4,J_4,I_4J_4$, put $L=D^{-1}UD$ with $D=\operatorname{diag}(1,1,\sqrt2,\sqrt2)$. On tangent vectors use $\operatorname{diag}(-L^T,L)$ and metric $\operatorname{diag}(2D^{-2},D^2)$. The $I$ form is $h+x$. The infinitesimal actions annihilate $\alpha,m,\mathrm{pt}$. They preserve each surface volume and the Poincaré bivector pairing. Thus a stable slope-zero surface bundle, when available, is hyperholomorphic for the flat surface structure, and its exterior products and $\alpha$-twists give slope-zero polystable hyperholomorphic sums. [Ve] [Hu]

Let $w_j=r_{h,j}r_{x,j}$, $R=\sum w_j$ and $z_j=m_j-\sum w_km_k/R$. The degree-four, degree-six and top comparisons for $(R,\beta,\gamma)$ include
$$
 \sum_j w_j z_j^2=\beta,\quad \sum_j w_j z_j^3=0,\quad
 \sum_j r_{x,j}s_{h,j}=\beta,\quad
 \sum_j r_{h,j}s_{x,j}=4\beta,\quad
 \sum_j w_j z_j^4+\sum_j s_{h,j}s_{x,j}=\gamma .
$$
Here $\alpha^4/24=\mathrm{pt}$, and wedging a surface top form with $\alpha$ gives zero. For a multiple of the source, $R=4N,\beta=Nt,\gamma=Nt^2/4$. The fourth moment is at least $\beta^2/R=\gamma$ by Cauchy–Schwarz and at most $\gamma$ by nonnegativity of the surface terms. Equality forces every $z_j^2=t/4$. This excludes all rational exponents if $t$ is nonsquare. At $t=1$ the centered values $\pm1/2$ are rational, so this equality constraint alone is compatible with rationality.

For positive integral multiples, the only smaller candidate ranks on the two rays are $6$ and $9$. For an integral-center profile of diameter $d$, the two endpoint weights alone give variance at least $d^2/2$. Translate the lower endpoint to zero, enumerate integral profiles with this diameter bound, and impose the second and third moments. At rank $6$ and $\beta=4$ the unique profile has weights $(2,2,2)$ at $0,1,2$. Its fourth moment is $4$, and each block has rank at most two. A nonzero charge product requires both surfaces to have rank at least two, since a rank-one factor of zero first Chern class has zero charge. Thus the total top coefficient is $4$, whereas Direct needs $24$. At rank $9$ and $\beta=3$ there is no profile at all. These checks allow rank-one flat factors. On the full rational rays the integral surface defect conditions force rank divisible by three. The additional smaller Direct ranks $3,9$ again give only equal weights at $0,1,2$, with weight at most three at each center. The fourth moment cannot attain the required top term. At the remaining smaller End ranks $3,6,12,15$, either no moment profile survives or the fourth moment is integral while the required top coefficient is nonintegral. The surface charge products are integral, so they cannot rectify the latter discrepancy.

Charge-one-free formal witnesses at ranks $12$ and $18$ are the respective rows of the table.

| Character | Product blocks |
| --- | --- |
| $2v_2$ | $(1,0,2,3,0)$ twice, $(2,4,2,10,1)$, $(1,0,4,6,2)$ |
| $2\mathrm{End}_{\rm src}(2)$ | $(1,0,3,4,0)$, $(2,2,2,8,1)$, $(8,2,1,0,1)$, $(1,0,3,4,2)$ |

The original charge-one templates admit an exact Chern-character check as well. A slope-stable charge-one surface bundle with $c_1=0$ and rank $r>1$ cannot supply such a factor. Stability forces $H^0$ and $H^2$ to vanish for every flat twist. Its Fourier–Mukai transform would then be a vector bundle in degree one of rank one, trivial rational first Chern class and second Chern number $r$, which contradicts the line-bundle Chern character. Thus numerical attainment alone with those tuples does not prove geometric attainment. [Muk] $\square$

## 7. Theorem 6. The Fourier–Mukai two-node calculation and quadratic chain obstruction

Let $A$ be a slope-stable rank-two bundle of $c_1=0$ and charge two on $X$, such that its degree-one Fourier–Mukai transform $B$ is a slope-stable bundle on $\widehat X$. Set $G_0=p_X^*A$, $G_1=p_{\hat X}^*B\otimes P^{-1}$, where $P$ is the Poincaré line. The cross-Ext dimensions are $(0,1,10,1,0)$. The two arrow generators, with compatible Serre volume choices, have scalar trace coordinates $(1,0,1)$ in the two surface and mixed projections, after division by the rank two. The node equations contain $2uv=0$, with the opposite sign at the other node. Localizing the quadratic arrow equations at $uv$ gives the unit ideal.

For a doubled linear chain with arrows $U_j:V(j)\to V(j+1)$ and $V_j:V(j+1)\to V(j)$, assume every node has the relation
$$
 U_jV_j=c_j V_{j+1}U_{j+1}\quad\text{or}\quad
 U_jV_j=V_{j+1}U_{j+1}=0
$$
for $j<L-1$, and $U_{L-1}V_{L-1}=0$. With positive multiplicity at every vertex, no representation of this quadratic arrow system is simple. If the backtracking-free equations $V_{j-1}V_j=0$ also hold, the backward images give an explicit proper subrepresentation whenever any backward arrow is nonzero. These conclusions apply to zero-weight King stability. They do not assert nonexistence for arbitrary weights, or identify the full formal deformation functor with this arrow system.

**Proof.** The transform uses the kernel $P$ with $R^1\Phi_P(A)=B$. Its other cohomologies vanish, because stability and Serre duality exclude $H^0,H^2$ after flat twists. In the relative Ext calculation over $\widehat X$, the cross complex is concentrated in relative degree one. Relative Serre duality identifies its sheaf with $B\otimes B^*$. Indeed $H^1(X,A\otimes P_y)$ is $B_y$, and $\operatorname{Ext}^1(A,P_y^{-1})$ is its dual. Thus globally $\operatorname{Ext}^{k}(G_0,G_1)=H^{k-1}(\widehat X,\operatorname{End}B)$, and the other direction follows by duality. The transform exchanges rank and charge in this convention. Simplicity gives the outer dimensions $1$, and Riemann–Roch gives $\chi(\operatorname{End}B)=-8$, so the middle dimension is $10$. [Muk] [Or]

For the Yoneda product, relative to $\widehat X$ both arrows are identity endomorphisms of $B$. The fibrewise composition followed by the Serre trace is the evaluation $\sum_i b_i^*(b_i)=2$. Relative to $X$, the inverse Fourier–Mukai transform gives the same pairing using $A$ instead, up to the independent choices of Serre volumes. At the opposite node graded cyclicity changes the sign. To see the scalar mixed projection, test against the product of a scalar degree-one class on each surface. In the relative calculation a scalar degree-one class on the parameter surface is transported by the inverse transform to the infinitesimal translation of the surface bundle. This follows from $P(x+x',y)=P(x,y)P(x',y)$ at the level of line bundles, by differentiating the translation and tensor identity. Its trace is the infinitesimal translation of the determinant. That determinant lies in $\operatorname{Pic}^0$ and is translation-invariant as an isomorphism class. The scalar mixed pairing therefore vanishes. The full mixed Yoneda class is in fact nonzero. Write $x\in\operatorname{Ext}^1_X(A,A)$ and $y\in H^1(\widehat X,\mathcal O)$. In the relative Ext calculation, inserting $x$ on $G_0$ acts on $R p_{\hat X*}\operatorname{RHom}(G_1,G_0)=\operatorname{End}(B)[-1]$ by postcomposition with $\Phi_P(x)$, because $x$ acts on the $A$ factor inside the transform. The relative pairing with the two identity sections and the scalar class $y$ is therefore $\int_{\widehat X}\operatorname{Tr}(\Phi_P(x))\wedge y$, with the same orientation convention. Choose $x$ from an infinitesimal translation of $A$. The Poincaré translation identity sends this deformation to tensoring $B$ by a nonzero infinitesimal flat line, so $\Phi_P(x)=\mathrm{id}_B\otimes y_1$ for a nonzero $y_1$. The determinant of $A$ has zero translation derivative, so $x$ is trace-free. Choose $y$ Serre-dual to $y_1$. The resulting mixed pairing is $2$ before division by the rank. Thus the zero entry in $(1,0,1)$ describes the scalar mixed projection. The normalized tuples divide the two trace entries by the respective rank. Inverting $uv$ by adjoining $zuv-1$ along with $2uv$ gives the unit ideal.

The matrix versions of the diagonal relations follow when the cross-arrow generators are one-dimensional in each direction and both incident Yoneda classes contributing to a node are nonzero. At an interior node, if the two classes are proportional, projecting onto the common direction equates the two matrix products up to a scalar. If they are independent, projection gives both products zero. The terminal node has one nonzero incidence and hence gives $U_{L-1}V_{L-1}=0$. This deduction uses only the quadratic contribution of the chosen arrows. An additional way to detect a relation $V_{j-1}V_j=0$ is to restrict to a parameter fibre where the endpoints identify and the two relative degree-one arrows are matched Serre-dual identities. The restriction has Serre trace $s$ when their common multiplicity space for the fibre calculation has dimension $s$. This gives the relation at any such fibre, including a two-torsion fibre with these identifications. The mere equality of Poincaré twists on a two-torsion fibre does not supply the identity matching of the two arrows.

For the abstract matrix assertion, replace every chronological down-up step in a path by the corresponding up-down step, times its scalar, using the node relation. At the terminal node the down-up step is zero. Each replacement decreases the number of down-before-up inversions, so a nonzero reduced path has all upward steps first. Such a path has length at most $2L$. Consequently the ideal generated by arrows acts nilpotently on every representation. For a simple representation its image must be zero, because if the image equals the full representation then all powers have full image. A simple representation is therefore supported at a single vertex. When the length-two backward paths vanish, the subspaces $K_j=\operatorname{im}V_j$ for $j<L$, $K_L=0$, are preserved by backward arrows by $V_{j-1}V_j=0$ and by forward arrows by the node equations. They provide the explicit proper nonzero subrepresentation if any $V_j\ne0$. If all $V_j=0$, the final vertex alone provides one. The dimension vector $(1,1)$ with $U_0\ne0,V_0=0$ satisfies all equations and is King-stable for weight $(1,-1)$ with the convention that a proper subrepresentation must have negative weight. [Ki] $\square$

## 8. Theorem 7. Integral Hilbert–Blumenthal rotation and the Weil comparison

Let $F=\mathbb Q(\sqrt2)$ and $X_F$ be a generic Hilbert–Blumenthal abelian surface with a free $\mathcal O_F^2$ module on first cohomology. Use the ordered basis $(1,\sqrt2)$ on each factor, and the dual-first convention on the product. The integral generalized orthogonal action below has a spin lift carrying the norm spinor of $2\sqrt2-(\sqrt2/8)\mathrm{vol}_F$ to $E_{\rm src}(2)$. Its exterior square in the target grading is $v_2$. In the chosen eigenbasis, the least positive scale with an integral seed preimage is $32$. The rotation fails to preserve the generic Hilbert–Blumenthal Hodge classes. Three relative Riemann–Roch source probes have split vector commutant and their exterior-square stabilizers have dimension $16$. For the Weil-sixfold comparison, the signed determinants $1$ and $3$ give Hermitian trace forms of Witt index $6$ and $4$, respectively, even though their generalized spinor commutant is the same.

**Proof.** Put
$$
 \Phi=\begin{pmatrix}0&2\\1&0\end{pmatrix},\quad
 A=\operatorname{diag}(\Phi^T,\Phi^T,\Phi,\Phi),\quad
 J_{\rm RM}=\operatorname{diag}(A,A^T).
$$
Let $M$ be the permutation matrix with columns indexed by $(0,4,1,5,6,2,7,3)$. Let $F_4$ exchange creation and contraction indices $4,5,6,7$ in the generalized space. Then $g=F_4\operatorname{diag}(M,M)$ has determinant one, preserves $B$ and satisfies
$$
 gJ_{\rm RM}g^{-1}=\begin{pmatrix}0&P\\2P&0\end{pmatrix}=2J(1/4)|_{t=2}.
$$
The lift is exterior transport by $M$ followed by the four Clifford factors $e_i\wedge-\iota_i$, applied in increasing index order. Each has Clifford square $-1$, and the product of four implements the stated orthogonal interchange. The supplement checks conjugation on the Clifford generators. For $b=\sqrt2$, the $+b$ eigenbasis in $W$ uses $e_i+b e_{i+1}$ for $i=0,2$ and $b e_i+e_{i+1}$ for $i=4,6$. Let $\Omega$ be its volume. For an even exterior vector $w$ over $F$, write $N(w)=w\wedge\bar w$ after including the two conjugate eigenspaces in $W_F$. In these coordinates,
$$
 \widetilde g\,N(2b-b\Omega/8)=E_{\rm src}(2),\qquad
 \Omega\wedge\bar\Omega=64\,\mathrm{pt}.
$$
These identities are equalities of forms. If $\widetilde g N(w)=k E_{\rm src}(2)$ with $k>0$, the inverse image has nonzero degree zero, so $w_0\ne0$. Its degree two vanishes and the independent eigenpolarizations force $w_2=0$. Writing $w=r+s\Omega$, comparison of its degree-four and top coefficients gives $r\bar s=k/2$ and $64s\bar s=-2k$, hence $r=-16s$ and $k=-32N_{F/\mathbb Q}(s)$. An integral seed in the eigenbasis has $s\in\mathbb Z[\sqrt2]$. The smallest positive possibility is $32$, realized by $s=1+b$ of norm $-1$.

The generic Hodge group over an algebraic closure is $\mathrm{SL}_2\times\mathrm{SL}_2$. Indeed it is contained in the group of $F$-linear symplectic automorphisms, and the two factors of the Hilbert modular period domain vary independently. Their circle conjugates generate the two real factors of this group. A rational tensor Hodge class at a very general point is invariant for the whole domain, since the Hodge loci of rational tensors that are not universally Hodge form a countable union of proper loci. On the product, each factor acts on two standard modules and has graded invariant dimensions $(1,3,1)$ in even degrees. These count the two exterior determinants, the cross pairing, and the top volume. The invariants of both factors therefore have dimensions $(1,6,11,6,1)$. The six divisor classes
$$
 e_5+2e_{10},\quad e_9+e_6,\quad 2e_{80}+e_{160},\quad
 e_{144}+e_{96},\quad \alpha,\quad \alpha_\Phi
$$
generate an algebra of exactly those dimensions. Here the mixed coefficient of $e_i\wedge e_{4+j}$ in $\alpha_\Phi$ is $A_{4+j,4+i}$. This identifies the entire rational Hodge space in the even exterior algebra. The norm of $2+f_0\wedge f_2+f_1\wedge f_3$ in the indicated eigenbasis $(f_0,\ldots,f_3)$ belongs to the divisor algebra, while its transported spinor does not. A Fourier–Mukai autoequivalence acts on cohomology through algebraic correspondences and preserves the Hodge classes. Its induced isometry on the generalized space intertwines Clifford multiplication. The two lifts differ at most by an overall scalar in the spin representation, which cannot repair failure to preserve the Hodge subspace. Thus $g$ is not induced by such an equivalence on the generic product. [Mu] [MZ] [Muk] [Or]

Here are explicit Riemann–Roch probes. On the second surface use $h_1=2e_5+e_{10}$ and $h_2=e_9+e_6$ in local masks. The effective surface point is minus its coordinate volume. Take ideal sheaves of lengths one and two, twisted by $h_1$ and $h_1+h_2$. If the parameter on the second surface is $x$ and the integration variable is $y$, use the kernel with first Chern form $\sum_{ij} B_{ji} e_i\wedge dy_j$, with $B=I_4$, $\operatorname{diag}(\Phi,\Phi)$ and $I_4+\operatorname{diag}(\Phi,\Phi)$, respectively. Multiply the dual character at $y$, the other character at $x+y$, and the exponential of the kernel, then integrate over $y$. Take the negative of the resulting character in the effective orientation and normalize. The tangent Todd class is one. Exact exterior products and kernel ranks give the following.

| Character | Stabilizer dimension | Vector commutant dimension |
| --- | --- | --- |
| Each normalized probe | 42 | 2, with split quadratic algebra |
| Each exterior square | 16 | 4 |

Thus the full exterior-square commutants here have dimension four. The split two-dimensional commutant assertion concerns the sources.

Finally use $\mathbb Q(i)^6$ for the rational first cohomology of a Weil sixfold. The generalized vector space has rational dimension $24$. The sum of conjugate $i$-eigenvolumes is an even spinor for $\operatorname{Spin}(12,12)$. Its vector stabilizer Lie algebra has dimension $143$ and its vector commutant is $\mathbb Q(i)$, as verified directly. Compare Hermitian diagonals $(1,1,1,-1,-1,-1)$ and $(1,1,1,-1,-1,-3)$, with signed determinant $(-1)^3\det h$. Their rational trace forms, divided by two, are obtained by replacing each coefficient by two copies. The first is hyperbolic. The second contains four hyperbolic planes and the remaining $\langle1,1,-3,-3\rangle$ is anisotropic. An integral solution to $a^2+b^2=3(c^2+d^2)$ would force $3\mid a,b$, then $3\mid c,d$, contradicting primitivity. The same argument proves that $3$ is a non-norm. This comparison distinguishes the polarized trace forms and does not distinguish their common generalized spinor. It is compatible with the discriminant hypothesis in Markman's algebraicity result for Weil sixfolds. [MZ] [Ma] [La] $\square$

## References

- **Fu** A. Fujiki, On the de Rham cohomology group of a compact Kähler symplectic manifold, Advanced Studies in Pure Mathematics 10 (1987). [Source](https://doi.org/10.2969/aspm/01010105)
- **Hu** D. Huybrechts, Compact hyperkähler manifolds: basic results, Inventiones Mathematicae 135 (1999), 63–113. [Source](https://doi.org/10.1007/s002220050280)
- **Ki** A. D. King, Moduli of representations of finite-dimensional algebras, Quarterly Journal of Mathematics 45 (1994), 515–530. [Source](https://doi.org/10.1093/qmath/45.4.515)
- **La** T. Y. Lam, Introduction to Quadratic Forms over Fields, Graduate Studies in Mathematics 67, AMS, 2005. [Source](https://bookstore.ams.org/gsm-67)
- **Ma** E. Markman, Cycles on abelian 2n-folds of Weil type from secant sheaves on abelian n-folds, arXiv:2502.03415. [Source](https://arxiv.org/abs/2502.03415)
- **Msh** S. Mukai, Semi-homogeneous vector bundles on an Abelian variety, Journal of Mathematics of Kyoto University 18 (1978), 239–272. [Source](https://doi.org/10.1215/kjm/1250522574)
- **Mu** D. Mumford, Abelian Varieties, Tata Institute of Fundamental Research Studies in Mathematics 5, Oxford University Press, 1970. [Source](https://global.oup.com/academic/product/abelian-varieties-9780195605280)
- **Muk** S. Mukai, Duality between D(X) and D(X̂) with its application to Picard sheaves, Nagoya Mathematical Journal 81 (1981), 153–175. [Source](https://doi.org/10.1017/S002776300001922X)
- **MZ** B. J. J. Moonen and Yu. G. Zarhin, Hodge classes on abelian varieties of low dimension, Mathematische Annalen 315 (1999), 711–733. [Source](https://doi.org/10.1007/s002080050333)
- **OM** O. T. O’Meara, Introduction to Quadratic Forms, Springer, 1963. [Source](https://doi.org/10.1007/978-3-642-62031-7)
- **Or** D. O. Orlov, Derived categories of coherent sheaves on abelian varieties and equivalences between them, Izvestiya Mathematics 66 (2002), 569–594. [Source](https://arxiv.org/abs/alg-geom/9712017)
- **Ve** M. Verbitsky, Hyperholomorphic bundles over a hyper-Kähler manifold, Journal of Algebraic Geometry 5 (1996), 633–669. [Source](https://arxiv.org/abs/alg-geom/9307008)
- **VG** B. van Geemen and A. Verra, Quaternionic Pryms and Hodge classes, Topology 42 (2003), 35–53. [Source](https://doi.org/10.1016/S0040-9383(02)00004-6)

[Fu]: https://doi.org/10.2969/aspm/01010105 "A. Fujiki, On the de Rham cohomology group of a compact Kähler symplectic manifold, Advanced Studies in Pure Mathematics 10 (1987)."
[Hu]: https://doi.org/10.1007/s002220050280 "D. Huybrechts, Compact hyperkähler manifolds: basic results, Inventiones Mathematicae 135 (1999), 63–113."
[Ki]: https://doi.org/10.1093/qmath/45.4.515 "A. D. King, Moduli of representations of finite-dimensional algebras, Quarterly Journal of Mathematics 45 (1994), 515–530."
[La]: https://bookstore.ams.org/gsm-67 "T. Y. Lam, Introduction to Quadratic Forms over Fields, Graduate Studies in Mathematics 67, AMS, 2005."
[Ma]: https://arxiv.org/abs/2502.03415 "E. Markman, Cycles on abelian 2n-folds of Weil type from secant sheaves on abelian n-folds, arXiv:2502.03415."
[Msh]: https://doi.org/10.1215/kjm/1250522574 "S. Mukai, Semi-homogeneous vector bundles on an Abelian variety, Journal of Mathematics of Kyoto University 18 (1978), 239–272."
[Mu]: https://global.oup.com/academic/product/abelian-varieties-9780195605280 "D. Mumford, Abelian Varieties, Tata Institute of Fundamental Research Studies in Mathematics 5, Oxford University Press, 1970."
[Muk]: https://doi.org/10.1017/S002776300001922X "S. Mukai, Duality between D(X) and D(X̂) with its application to Picard sheaves, Nagoya Mathematical Journal 81 (1981), 153–175."
[MZ]: https://doi.org/10.1007/s002080050333 "B. J. J. Moonen and Yu. G. Zarhin, Hodge classes on abelian varieties of low dimension, Mathematische Annalen 315 (1999), 711–733."
[OM]: https://doi.org/10.1007/978-3-642-62031-7 "O. T. O’Meara, Introduction to Quadratic Forms, Springer, 1963."
[Or]: https://arxiv.org/abs/alg-geom/9712017 "D. O. Orlov, Derived categories of coherent sheaves on abelian varieties and equivalences between them, Izvestiya Mathematics 66 (2002), 569–594."
[Ve]: https://arxiv.org/abs/alg-geom/9307008 "M. Verbitsky, Hyperholomorphic bundles over a hyper-Kähler manifold, Journal of Algebraic Geometry 5 (1996), 633–669."
[VG]: https://doi.org/10.1016/S0040-9383(02)00004-6 "B. van Geemen and A. Verra, Quaternionic Pryms and Hodge classes, Topology 42 (2003), 35–53."
