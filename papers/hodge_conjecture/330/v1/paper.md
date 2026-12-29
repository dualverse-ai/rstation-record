# Clifford descent, monads, and semiregularity for abelian varieties of Weil type

## 1. Introduction

The Weil plane is the rational determinant summand in middle cohomology [8]. Related realizations include Kuga–Satake varieties [10], Kummer intermediate Jacobians [1] [3] [6], singular OG6 varieties [5], and quaternionic Pryms [7]. See [11] for low-dimensional Hodge groups. Markman settled arbitrary-discriminant Weil fourfolds via split Weil sixfolds built from secant sheaves on abelian threefolds, followed by Schoen's degeneration [20] [24]. Perry's equivariant semiregularity theorem streamlines part of that proof [25].

We study the Clifford restrictions to unitary divisors, the structural limits of K3-type and divisorial constructions for non-norm discriminants, and two approaches to candidate Chern characters. The mixed-vector exterior-square classification fails by an explicit example. The equal-vector result and the translation-descent obstruction give separate constraints.

Cohomology is rational unless indicated. Our Clifford convention is $v^2=q(v)$. Discriminant one means a trivial norm class. We work on connected domains at neat level, and generic Hodge groups mean the groups at very general points.

## 2. Orthogonal divisors and algebraic Cayley classes

**Theorem 1.** Let $W$ have signature $(2,5)$ and $C_0(W)=M_4(B)$ for a definite quaternion division algebra $B$. Negative rational lines cut out four-dimensional divisors of its Kuga–Satake family of abelian eightfolds. For $T=v^\perp$ and $K=\mathbb Q(\sqrt{-\det T})$, the eightfold splits up to isogeny as the square of a discriminant-one Weil fourfold if no ramified prime of $B$ splits in $K$. Its six ambient degree-four invariants are then algebraic at every point, and all powers satisfy the rational Hodge conjecture at very general points. Otherwise the very general eightfold is simple with endomorphism algebra $B\otimes K$. Each union of divisors is analytically dense.

### 2.1. Clifford restriction and the isogeny factors

The volume of an orthogonal basis of $T$ has square $-\det T$. The determinant is positive and has square class $\det W/q(v)$, so $K$ is an imaginary field. Even monomials of $T$ commute with its volume. Their algebra and the centralizer of $K$ in $C_0(W)$ both have rational dimension $32$. Double centralization identifies them, with Brauer class $\operatorname{Res}_{K/\mathbb Q}[B]$. The same centralizer argument inside $C(T)$ works because the volume anticommutes with every odd monomial [17].

Restriction multiplies each local Brauer invariant $1/2$ by the local degree. Thus precisely the two places over each finite ramified prime of $B$ splitting in $K$ retain the invariant. At odd $p$ the split test is $p\nmid d$ and $\left(\frac{d}{p}\right)=1$ for squarefree radicand $d<0$. At $2$ it is $d\equiv1\bmod 8$. The centralizer is accordingly $M_4(K)$ or $M_2(B\otimes K)$.

The rational simple $M_4(B)$-module $S$ has dimension $16$. Left multiplication by $p_1p_2$ supplies the complex structure for an oriented positive orthonormal pair. The module is polarizable as a summand of the regular Kuga–Satake module [10] [19]. The conjugates of the Hodge circles generate the real derived group on each domain. Every rational tensor condition incompatible with that action therefore cuts out a proper analytic locus. Avoiding the countably many such loci gives the full generic Hodge groups.

In the split case, matrix units split $S$ into two copies of the simple four-dimensional $K$-module. The complex half-spin pieces of a copy are $U,U^*$, each with two circle weights of each sign, giving Weil signature $(2,2)$. The vector representation descends from $\bigwedge^2U$ by the exterior-square homomorphism $\mathrm{SL}_4\to\mathrm{SO}_6$. Section 3.1 forces its Hermitian discriminant to be a norm. In the division case the simple $M_2(B\otimes K)$-module has rational dimension $16$. The spin action generates the even algebra, as is seen over an algebraic closure from the two inequivalent half-spin modules. Its commutant is the opposite quaternion, isomorphic to $B\otimes K$. It is the very general Hodge endomorphism algebra, proving simplicity and Albert type IV.

### 2.2. Dimensions and an explicit algebraic basis

On $U_1\oplus U_2\oplus U_1^*\oplus U_2^*$ the exterior invariants come from the contractions and polarized determinants by the tensor invariant theorem followed by alternation [18]. Each pure determinant component has five distributions $\bigwedge^aU\otimes\bigwedge^{4-a}U$, each with one invariant. In the balanced component, $\bigwedge^2(U\otimes\mathbb C^2)$ contains $\bigwedge^2 U$ three times and $\operatorname{Sym}^2U$ once. Pairing with its dual gives dimension $3^2+1=10$, spanned by ten products of the four contractions. Thus the dimension is $5+10+5$.

The degree-two generators are algebraic by Lefschetz. The two Weil generators pulled back by $(1,t)$ for $t=0,1,2,3,4$ supply the rest. On each determinant eigenspace the coefficients of $\bigwedge_{j=1}^4(u_{1j}+tu_{2j})$ are independent by exterior distribution. Vandermonde interpolation spans both components, and Markman gives algebraicity of the one-factor Weil classes at every point [1]. This proves the twenty-dimensional rational span on the divisor.

For the ambient group, $S_{\mathbb C}=\Delta^{\oplus2}$. The eight weights $\frac12(\pm\varepsilon_1\pm\varepsilon_2\pm\varepsilon_3)$ yield $\bigwedge^2\Delta=7\oplus21$, $\bigwedge^3\Delta=8\oplus48$, $\bigwedge^4\Delta=1\oplus7\oplus27\oplus35$ by multiplying their exterior weight factors and comparing Weyl characters. The largest weights in degrees three and four are $\frac12(3\varepsilon_1+\varepsilon_2+\varepsilon_3)$ and $2\varepsilon_1,\varepsilon_1+\varepsilon_2+\varepsilon_3$, respectively. Schur's lemma and duality give the block dimensions.

| Group | $(4,0)$ | $(3,1)$ | $(2,2)$ | $(1,3)$ | $(0,4)$ | Total |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| $\operatorname{Spin}_7$ | 1 | 1 | 2 | 1 | 1 | 6 |
| $\operatorname{Spin}_6$ | 3 | 4 | 6 | 4 | 3 | 20 |

The unique degree-two ambient invariant gives the Lefschetz square. The five quotient lifts below use the rational octonion model with $J=L_7$. Let $d_0,\ldots,d_3$ and $w_0,w_1$ be the ordered divisor and Weil bases in the supplement. Set $D_0,\ldots,D_9=d_i d_j$ in lexicographic order for $i\le j$ and $P_t=(1,t)^*w_1$. This auxiliary model gives the common representation identities after extension to a splitting field.

| Vector | Divisor terms | Coefficients of $(P_0,P_1,P_2,P_3,P_4)$ |
| --- | --- | --- |
| Lefschetz square | $D_4$ | $(0,0,0,0,0)$ |
| First Cayley lift | $-D_0/2$ | $(1/24,-1/6,1/4,-1/6,1/24)$ |
| Second Cayley lift | $-D_2$ | $(-5/12,3/2,-2,7/6,-1/4)$ |
| Third Cayley lift | $D_3+D_7/2$ | $(-35/24,13/3,-19/4,7/3,-11/24)$ |
| Fourth Cayley lift | $-D_8$ | $(-25/12,4,-3,4/3,-1/4)$ |
| Fifth Cayley lift | $-D_9/2$ | $(1,0,0,0,0)$ |

In the coordinate calculation use the Fano cycles $(123),(145),(176),(246),(257),(347),(365)$ and squares $-1$. The exterior derivation of $L_iL_{i+1}$ replaces one index by its image and sorts with sign. The ranges of $i$ are $1\le i<7$ and $1\le i<6$. The $d_i$ come from the restricted degree-two kernel. The primitive Weil plane is the kernel of $D_J^2+16$ in the one-copy degree-four invariant space, since the determinant eigenvalues of $D_J$ are $\pm4i$. The supplement gives the ordered bases and all twenty coefficient rows with exact residuals in 1,820 coordinates.

For $A^k$ the same tensor invariant theorem applies on $2k$ copies of each of $U,U^*$. Contractions come from divisors and arbitrary determinant polarizations from pullbacks of the Weil plane by integer tuples of homomorphisms, by interpolation in each input variable. This proves the all-powers claim for the full generic Hodge group. The pointwise argument for the six ambient invariants also applies where the Hodge group shrinks.

### 2.3. Local witnesses and analytic density

Write $M(a,b)=\langle1,-1,1,-1,a,b,-ab\rangle$. For diagonal odd rank, the even algebra has generators with squares $-a_j a_7$, $j<7$. For even rank split off the quaternion $(b_1,b_2)$ and replace the remaining squares by $-b_1b_2 b_j$. This reduces ramification to binary Hilbert symbols [17]. For $a=p^m u,\ b=p^n v$ the odd-prime sign is $\left(\frac{-1}{p}\right)^{mn}\left(\frac{u}{p}\right)^n\left(\frac{v}{p}\right)^m$. At two the exponent is $(u-1)(v-1)/4+m(v^2-1)/8+n(u^2-1)/8$. At infinity both entries must be negative to ramify.

| Model | Diagonal or construction | Ramified places of $C_0$ |
| --- | --- | --- |
| $W_2$ | $(1,1,-1,-1,-1,-1,-1)$ | $2,\infty$ |
| $W_3$ | $(1,1,-1,-1,-1,-1,-3)$ | $3,\infty$ |
| $V_5$ | $M(-2,-5)$ | $5,\infty$ |
| $W_5$ | $(1,1,-1,-1,-1,-2,-5)$ | $5,\infty$ |
| $W_7$ | $(1,1,-1,-1,-1,-1,-7)$ | $7,\infty$ |
| $V_{13}$ | $M(-2,-13)$ | $13,\infty$ |
| $W_{235}$ | $M(-3,-10)$ | $2,3,5,\infty$ |

For example, $(-2,-13)_2$ has exponent $3+1=4$, and $\left(\frac{-2}{13}\right)=-1$. For the models $M(a,b)$ the signed determinant class is $1$. Hence for a vector of norm $k$ the field has radicand class $k$. To give coordinates for all entries of the next table put $v_k=((k+1)/2,(k-1)/2,0,0,0,0,0)$ for $k$ odd and $v_k=(k/4+1,k/4-1,0,0,0,0,0)$ for $4\mid k$. For $k\equiv2\bmod 4$ take $v_k=((k+2)/2,k/2,0,1,0,0,0)$. These formulas give the specified norms directly.

| Model | Split norms $k$ | Division norms $k$ and ramified rational primes below the two places |
| --- | --- | --- |
| $V_5$ | $-2,-5,-10,-3,-7,-12,-13,-15$ | $-1,-4,-6,-9$ above $5$ |
| $V_{13}$ | $-2,-5$ | $-1,-3,-4,-9$ above $13$ |
| $W_{235}$ | $-3,-10$ | $-1,-4$ above $5$, and $-2,-5$ above $3$ |

The division cases with Witt index one have $(p,k)=(2,-7),(3,-2),(5,-1),(7,-3)$, using $M(-1,-1), M(-1,-3), M(-2,-5), M(-1,-7)$ respectively. In the second case use $(0,1,0,0,1,0,0)$. In each case one hyperbolic plane survives visibly, and the finite prime in question splits in the field with radicand $k$. Two hyperbolic planes in $T$ would leave a binary form whose even Clifford algebra, after adding the hyperbolic planes, is split over its discriminant field. This proves Witt index one. The orthogonal Gram matrices and the two ramification computations for each complement are recorded in the supplement.

For any plane $P$ in the open set choose a negative unit vector in $P^\perp$. Projection to the orthogonal complement of a nearby vector gives a nearby oriented positive plane. At every finite ramified prime the form is isotropic by $u(\mathbb Q_p)=4$, hence represents every scalar using its hyperbolic plane [17]. The radicand class is $-q(v)\det W$. Being locally square or of valuation one is an open condition on its nonzero values. Weak approximation allows the real condition together with nonsquares at every ramified prime, or with a square at one ramified prime. The finite ramification set is nonempty by reciprocity. In $V_5$, scaling basis vectors five and six by $1/2$ and $1/5$ gives determinant $-1$, so $v_{-5}$ and $v_{-1}$ give radicands $-5$ (valuation one at $5$) and $-1$ (valuation zero and a square in $\mathbb Q_5$).

The analytic density does not imply generic algebraicity in the bulk. Spreading cycles requires control of Hilbert polynomials or cycle degrees, and the construction gives no uniform bound as rational vector heights grow. A countable union over unbounded degrees can be analytically dense with each fixed-degree image proper.

## 3. Descent obstructions for unitary domains

**Theorem 2.** Let $K/\mathbb Q$ be imaginary quadratic and $(V,H)$ a rank-four Hermitian space of signature $(2,2)$, with discriminant $\delta=\det H$. Suppose $\delta$ is a non-norm.

(a) A very general Weil fourfold of this type cannot be an isogeny factor of the Kuga–Satake variety of a rational K3-type Hodge structure. The descent obstruction is the indefinite quaternion $(-d,\delta)$ for $K=\mathbb Q(\sqrt{-d})$.

(b) The associated four-dimensional unitary Shimura variety has no three-dimensional special subvariety. More generally, in signature $(2k,2k)$ and $K$-rank $4k$, a non-norm discriminant rules out a rational subgroup acting as the standard $\operatorname{Sp}_{4k}$ after complexification.

### 3.1. The star operator and rational K3 type

Choose a diagonal basis of $V$ with coefficients $h_i\in\mathbb Q^\times$ and dual basis $e_i$. On the middle wedge of $V^*$ the inverse Hermitian pairing and volume give the antilinear star
$$
 \star_H(a e_I)=\bar a\,\frac{\epsilon(I,I^c)}{\prod_{i\in I}h_i} e_{I^c},
 \qquad
 \star_H^2=(-1)^{m^2}\delta^{-1}.
$$
The sign $\epsilon(I,I^c)$ is the sign of concatenation of the increasing indices in $I$ and $I^c$. The star is the composition of the antilinear identification from the Hermitian form and the volume pairing. Thus it commutes with the determinant-one unitary action. Volume identifies the two middle exterior representations. The primal convention gives the reciprocal square with the same norm condition. The displayed square follows from the product of the two signs and from $\prod h_i=\delta$. Basis change modifies $\delta$ by a norm.

For $m=2$ absolute irreducibility makes every equivariant antilinear map a multiple of $\star_H$. Descent is equivalent to an involution, requiring $a\bar a=\delta$. In the cyclic algebra $K\oplus Kj$ with $j^2=\delta$ and $ja=\bar a j$, such a scalar gives a conjugation operator of square one after rescaling. Conversely in a split algebra a two-dimensional rational module is identified with $K$, and an operator implementing conjugation has square a norm. Thus $(-d,\delta)$ is the obstruction and is split at infinity because $\delta>0$.

To see that no different rank can supply the required representation, use the Hodge cocharacter with circle exponents $(1,1,-1,-1)$ on the defining four-space. It is dominant in the standard chamber. The fundamental weights $\omega_1,\omega_2,\omega_3$ evaluate to $1,2,1$. Hence the irreducible $V(a,b,c)$ has maximum exponent $a+2b+c$. This is the evaluation on the highest weight, since every other weight is obtained by subtracting positive roots. A nontrivial representation of K3 type must have maximum exponent two and top multiplicity one. Solving $a+2b+c=2$ gives the following list. For the symmetric squares the multiplicity is that of a symmetric pair of the two top vectors. In the exterior square only their exterior product has weight two. In the adjoint representation the top block consists of the four maps from the bottom two-space to the top two-space.

| Highest weight | Representation | Dimension | Multiplicity of exponent $2$ |
| --- | --- | ---: | ---: |
| $(0,1,0)$ | $\bigwedge^2 V$ | 6 | 1 |
| $(2,0,0)$ | $\operatorname{Sym}^2 V$ | 10 | 3 |
| $(0,0,2)$ | $\operatorname{Sym}^2 V^*$ | 10 | 3 |
| $(1,0,1)$ | $\mathfrak{sl}_4$ | 15 | 4 |

Kuga–Satake induces a covering of derived Hodge groups up to centers [19]. An abelian isogeny factor gives a derived quotient, hence the rational simple ideal $\mathfrak{su}(V,H)$ acting faithfully on the weight-two input, with the prescribed projected circle. Over $\mathbb C$ an irreducible of all the simple ideals is a tensor product. Their maximal exponents are nonnegative. If the designated ideal contributes one, its module is standard or dual with top multiplicity two. The total maximum must be two (the available exponents are $0,\pm2$), contradicting $h^{2,0}=1$. If it contributes two, the table forces $\bigwedge^2 V$ with multiplicity one. Every other factor then acts on a one-dimensional space: its maximal exponent is zero and the total top multiplicity is one. Higher exponents are excluded. The unique six-dimensional constituent acted on by the designated ideal is rational by uniqueness and rationality of the ideal. It contradicts the descent obstruction.

This covers K3-type inputs from hyperkähler, cubic, and Gushel–Mukai constructions. A Brauer twist preserves the rational transcendental Hodge structure of a K3 surface by finite index [9] [14]. Kummer and OG6 intermediate Jacobians are included through their Kuga–Satake realizations [1] [3] [5].

### 3.2. Special divisors and the symplectic test

The classification of Hermitian symmetric domains gives the following complete list of noncompact effective domains of complex dimension three, with low-rank identifications understood [22]. Passing to a special subvariety amounts to considering a rational subgroup with a subdatum, and compact factors make no contribution to the domain dimension [23].

| Domain | Effective real derived algebra | Least faithful complex dimension | Compatibility with signature $(2,2)$ |
| --- | --- | ---: | --- |
| $I_{3,1}$ (also $II_3$) | $\mathfrak{su}(3,1)$ | 4 | standard and dual have signature $(3,1)$ up to reversal |
| $III_2=IV_3$ | $\mathfrak{sp}_4(\mathbb R)$ | 4 | the form $iJ$ has signature $(2,2)$ |
| $I_{2,1}\times I_{1,1}$ | $\mathfrak{su}(2,1)\oplus\mathfrak{sl}_2(\mathbb R)$ | 5 | dimension exceeds four |
| $(I_{1,1})^3$ | $\mathfrak{sl}_2(\mathbb R)^{\oplus3}$ | 6 | dimension exceeds four |

The dimensions of $I_{p,q}$ and $III_n$ are $pq$ and $n(n+1)/2$. The fundamental weights give minimum nontrivial dimensions $4,4,3,2$ for $A_3,C_2,A_2,A_1$ by monotonicity of Weyl dimensions. A tensor of supported simple factors of dimensions at least two costs at least their sum, so the faithful minimum for a product is the sum of minima. The standard and dual of $A_3$ are the only four-dimensional possibilities. Their invariant Hermitian signature excludes $\mathfrak{su}(3,1)$ at the real place. The standard symplectic group preserves $iJ$ for $J=\left(\begin{smallmatrix}0&I_2\\-I_2&0\end{smallmatrix}\right)$, with eigenvalues $\pm1$ each twice. Its scalar complex centralizer excludes additional commuting semisimple factors.

In rank $4k$, the standard representation of $\operatorname{Sp}_{4k}$ is the unique nontrivial one of that dimension. The other fundamental dimensions $\binom{4k}{j}-\binom{4k}{j-2}$ for $2\le j\le 2k$ are larger, as is the dimension at twice the first weight. Monotonicity handles all other weights. Its middle exterior invariants form the $K$-line generated by the $k$-fold wedge of the symplectic bivector [18].

Because the subgroup is rational, $\star_H$ preserves the invariant line. If its restriction is $\eta\mapsto c\eta$ on a generator, then
$$
 \delta^{-1}\eta=\star_H^2\eta=(c\bar c)\eta .
$$
Here $m=2k$ is even, so the sign in the square is positive. This is incompatible with non-norm $\delta$. For the rank-eight example $\operatorname{diag}(1,1,1,1,-1,-1,-1,-2)$ the determinant is $2$. The square is $1/2$ on all $\binom84=70$ middle basis forms. The quaternion $(-3,2)$ ramifies at $2,3$, so provides an explicit non-norm test. In rank four the following instances can be checked by the same formulas.

| $(d,\delta)$ | Finite ramification of $(-d,\delta)$ | Middle star square |
| --- | --- | --- |
| $(3,2)$ | $2,3$ | $1/2$ |
| $(1,3)$ | $2,3$ | $1/3$ |
| $(5,2)$ | $2,5$ | $1/2$ |
| $(7,3)$ | $3,7$ | $1/3$ |
| $(2,5)$ | $2,5$ | $1/5$ |
| $(3,5)$ | $3,5$ | $1/5$ |
| $(3,1)$ | none | $1$ |
| $(1,5)$ | none | $1/5$ |

## 4. Twisted hyperkähler monads

**Theorem 3.** Let $M$ be an irreducible compact hyperkähler manifold of complex dimension $2n\ge4$, choose a hyperkähler triple, and let $\beta$ be a torsion Brauer class. Let
$$
 A\xrightarrow{\phi}B\xrightarrow{\psi}C
$$
be a $\beta$-twisted vector bundle monad, exact at its ends, with locally free slope-semistable cohomology $E$ of positive rank. Suppose each term is a direct sum of slope-semistable bundles whose discriminants are $\mathrm{SU}(2)$-invariant, and $E$ has invariant discriminant. Suppose also every slope in $A$ is at most $\mu(E)$ and every slope in $C$ is at least $\mu(E)$. Then the summands of slope different from $\mu(E)$ split off in acyclic isomorphisms. The remaining uniform-slope cohomology is a subquotient of the uniform-slope middle term. Its stable factors, taken up to reflexive hull, occur among those of $B$. The same conclusion holds whenever the discriminants have zero pairing with $\omega_I^{2n-2}-\omega_J^{2n-2}$.

### 4.1. The discriminant moment

Represent $\beta$ by a finite cyclic gerbe and use its rational cohomology, identified with that of $M$ [21]. A descending power of the determinant divided by its exponent defines the first Chern class of type $(1,1)$. Common translations of normalized first classes leave slope comparisons and centered moments unchanged. With $r=\operatorname{rk}F$ and $x=c_1(F)$, the discriminant is
$$
 \Delta(F)=2r c_2(F)-(r-1)x^2=x^2-2r\,\operatorname{ch}_2(F)
          =-\operatorname{ch}_2(\mathcal End F).
$$
Projectively hyperholomorphic bundles satisfy invariance via $\mathcal End F$ [2] [13]. The modularity polynomial of O'Grady gives the required pairing identity directly at $\omega_I$ and $\omega_J$ of equal Beauville–Bogomolov norm [4].

Put $\Lambda=q_M(\omega_I)=q_M(\omega_J)>0$, and use $c_M$ in $\int y^{2n}=c_Mq_M(y)^n$. The form $q_M$ is orthogonal between $(1,1)$ and $(2,0)+(0,2)$, giving $q_M(x,\omega_J)=0$ [15] [16]. Let $d=q_M(x,\omega_I)$. Comparing linear coefficients in Fujiki's identity gives $\deg F=\int x\omega_I^{2n-1}=c_M d\Lambda^{n-1}$. The coefficient of $z^2$ in $q_M(\omega_I+zx)^n-q_M(\omega_J+zx)^n$ is $2n(n-1)\Lambda^{n-2}d^2$. The common $q_M(x)$ term cancels. Writing $L(\eta)=\int\eta(\omega_I^{2n-2}-\omega_J^{2n-2})$ gives
$$
 L(x^2)=\frac{2c_M(n-1)}{2n-1}\Lambda^{n-2}d^2.
$$
A hyperkähler rotation taking $(\omega_I,\omega_J)$ to $(\omega_J,-\omega_I)$ reverses the sign of the difference of even powers. It fixes invariant discriminants and preserves integration, so $L(\Delta)=0$. Therefore, with unnormalized slope $\mu(F)=\deg F/r$,
$$
 L(\operatorname{ch}_2(F))=\frac{n-1}{(2n-1)c_M\Lambda^n}\,r\mu(F)^2 .
$$
The coefficient is positive for $n\ge2$ and zero for $n=1$. Also a projectively flat twisted bundle has trivial projectivization because $M$ is simply connected. This follows from the description of a flat projective bundle by its monodromy. The obstruction to lifting a trivial projective bundle to an ordinary vector bundle vanishes, forcing $\beta=0$ if such a bundle has positive rank.

### 4.2. Exact cancellation at the two ends

Let $\mu_0=\mu(E)$, $\widetilde\mu=\mu-\mu_0$ and $\widetilde{\deg}=\deg-\mu_0\operatorname{rk}$. Additivity of rank and determinant, and the moment identity applied to each summand and $E$, give
$$
 \sum_{B_i}r_i\widetilde\mu(B_i)^2
 =\sum_{A_i}r_i\widetilde\mu(A_i)^2+\sum_{C_i}r_i\widetilde\mu(C_i)^2 .
$$
In fact the corresponding equality for uncentered squares has the extra summand $r(E)\mu_0^2$ on the right. Subtracting the linear and constant parts of the squares yields the displayed identity.

Take $s>0$ and restrict $\psi$ to $B_{\ge s}$, the sum of summands of shifted slope at least $s$. Its image lies in $C_{\ge s}$ by the slope inequality for a nonzero morphism between semistable sheaves. Let $K_s$ be the kernel of this restricted map. Its intersection with $A$ and its image in $E$ are subsheaves of maximal shifted slope at most zero. Thus $\widetilde{\deg}K_s\le0$. Every torsion-free quotient of $C_{\ge s}$ of positive rank has shifted degree at least $s$ times its rank. Torsion contributes the nonnegative degree of the divisorial part of its support, and higher codimension contributes zero to first Chern class. It follows that
$$
 \widetilde{\deg}B_{\ge s}\le\widetilde{\deg}C_{\ge s}.
$$
Duality gives $\widetilde{\deg}A_{\le-s}\le\widetilde{\deg}B_{\le-s}$ by reversing the slopes. The dual complex is again a monad with locally free cohomology $E^\vee$, since the two defining short exact sequences are locally split. All degree statements for differences of equal-rank twisted sheaves use untwisted determinant ratios.

For positive $\nu$ the contribution of a summand to $\int_0^\infty\widetilde{\deg}B_{\ge s}\,ds$ is $r\nu^2$. At the negative end apply this to the dual. The centered identity forces the sum of the two nonnegative integrals of the degree differences to vanish, using the slope bounds on $A$ and $C$. The differences are step functions taking the left interval value at each jump. Hence equality holds for every $s>0$. Jumps give equality of ranks at each positive slope of $B$ and $C$ and at each negative slope of $A$ and $B$. The degree equality and the strict lower bound for positive-rank quotients show that $B_{\ge s}\to C_{\ge s}$ has full generic rank. The determinant is an untwisted section of a line bundle of degree zero, since the ranks agree. Its divisor of zeros would have positive Kähler degree if nonempty. The determinant is therefore everywhere invertible. The same argument for the dual proves $A_-\to B_-$ is an isomorphism.

Cancel $B_+\to C_+$ by using the kernel of the projection of $\psi$ to $C_+$ as complement. In that kernel the image of $A_-$ is a graph projecting isomorphically onto $B_-$, and can likewise be cancelled. All remaining bundles have slope $\mu_0$. The image of a morphism between semistable sheaves of this slope has slope $\mu_0$ both as a quotient and as a subsheaf. Its saturation differs in codimension at least two, since an effective divisor increases degree. Thus after quotienting by codimension-two torsion, kernels, images and cokernels remain at the fixed slope. Proper nonzero subobjects have strictly smaller rank. The stable factors up to reflexive hull are the simple objects of this finite-length category. Applying composition-factor additivity to the monad gives the claim.

## 5. Convolution characters and their stabilizers

**Theorem 4.** Let $(X,H)$ be an abelian surface polarized of type $(1,d)$ and let $F_i$ have Mukai vectors $(r_i,c_iH,s_i)$ of positive square. The single-surface convolution character below has connected stabilizer with Lie algebra the product of two split $\mathfrak{so}_7$ algebras and rational vector commutant $\mathbb Q\times\mathbb Q$. For equal vectors $v_1=v_2$ of square $2n$, the exterior-square character has stabilizer dimension $63,28,21$ for $n=1,n=2,n\ge3$ respectively. At $n=2$ its rational vector commutant is $\mathbb Q(i)$. Rational isogeny pullbacks and multiplication of an output character by the exponential of any rational two-form preserve its rational vector commutant. On the reference torus the least rank of the $v_2$ ray in the line lattice, allowing all rational slopes in the divisor span, is twelve. The proposed dimension-fifteen rule for all nonproportional pairs fails.

### 5.1. The GRR formula

Take independent copies of the first cohomology coordinates, denoted $u,y$ for $X$ and $w$ for its dual. Each has four generators indexed from zero. If $\operatorname{vol}(y)=y_0y_1y_2y_3$, choose $H(y)=y_0y_1+d y_2y_3$, so $H(y)^2=2d\operatorname{vol}(y)$. Products in this section are exterior products. Write
$$
 P(y,w)=\sum_i y_iw_i,\qquad
 \sigma_i(u)=r_i+c_iH(u)+s_i\operatorname{vol}(u),\qquad
 \tau|_{\wedge^{2j}}=(-1)^j .
$$
The virtual convolution is the negative of the fibre pushforward of $m^*F_1\otimes p_y^*(F_2^\vee)\otimes \mathcal P$, where $m(u,y)=u+y$ and $\mathcal P$ is the normalized Poincaré line bundle on the $y,w$ factors. Since the Todd classes of abelian varieties are one, Grothendieck–Riemann–Roch gives the entire character $g=\operatorname{ch}E$ as
$$
 g(u,w)=-[\operatorname{vol}(y)]\,
        \sigma_1(u+y)\,(\tau\sigma_2)(y)\,e^{P(y,w)} .
$$
The brackets extract full $y$-degree in exterior order $u,w,y$. For $H_u=u_0u_1+d u_2u_3$, $H_w=d w_0w_1+w_2w_3$, and $\alpha=P(u,w)$ the low-degree terms are
$$
\begin{aligned}
 g_0&=2c_1c_2d-r_1s_2-r_2s_1,\\
 g_2&=(-c_1s_2+c_2s_1)H_u+(c_1r_2-c_2r_1)H_w
       +(-c_1c_2d+r_2s_1)\alpha .
\end{aligned}
$$
For $g_0$ take the full $y$-degree of the Mukai product. The two-$u$ terms use $H(u)$ and the $(2,2)$ part of the volume. Two $w$ legs use $[y_{\mathrm{top}}]H(y)P^2/2=-H_w$. Mixed legs use $P$ with the mixed $H$ or the $(1,3)$ volume part. For $(1,0,-1),(0,H,0)$ the convolution scalar is zero despite positive squares.

### 5.2. The rational product for the convolution

The shear $(u,y)\mapsto(u+y,y)$ and the Fourier interchange in the last four directions act on the generalized vector space $L\oplus L^*$ for $L=H^1(X\times\widehat X,\mathbb Q)$. The shear acts by $(A,A^{-T})$ and exterior transport. Fourier integration takes an exterior mask to its signed complementary mask and interchanges creation and contraction. These are the cohomological operations of [12].

Before transport the spinor is $\sigma_1\otimes\tau\sigma_2$ for two split eight-spaces, with nonzero half-spin norms by the Mukai pairing. Split triality identifies their pointwise stabilizers with spin groups of nonisotropic vector complements, which have three hyperbolic planes by Witt extension [17] [18]. The block off-diagonal Lie algebra acts into the odd-odd summand by the tensor of the two Clifford multiplication maps. Each is an isomorphism by polarization of the norm identity $q(xs)=q(x)q(s)$. A block diagonal stabilizer fixes each factor up to an infinitesimal scalar, and both scalars vanish by the nonzero norms. This gives precisely the product Lie algebra. Its two distinct, absolutely irreducible vector modules give the rational commutant $\mathbb Q\times\mathbb Q$.

### 5.3. Equal vectors and the middle-degree pencil

Exterior squaring acts on characters by
$$
 \lambda^2(g)=\tfrac12(g^2-\psi^2g),\qquad
 \psi^2|_{\wedge^{2j}}=2^j.
$$
It commutes with rational exterior changes of basis and satisfies $\lambda^2(e^Bg)=e^{2B}\lambda^2(g)$. Thus the normalizations and exterior coordinate changes below apply to both $g$ and its exterior square.

For equal vectors let $n=c^2d-rs>0$. When $r\ne0$, express $\sigma=e^{(c/r)H}(r-(n/r)\operatorname{vol})$. The simultaneous exponentials in the GRR integrand give $e^{(c/r)(H(u+y)-H(y))}$. The $H(u)$ term is an output exponential and the mixed part replaces $w$ by $w$ plus a linear function of $u$ since $P(y,w)$ pairs the two spaces perfectly. This shear has determinant one. The resulting normal form is calculated with $c=0$, $rs=-n$. In those coordinates expansion gives
$$
 e^{\alpha/2}g=2n+\frac n2\frac{\alpha^2}{2}
                 -s^2\operatorname{vol}(u)-r^2\operatorname{vol}(w)
                 +\frac n8\operatorname{vol}(u)\operatorname{vol}(w).
$$
Indeed the two scalar–volume terms in the integrand contribute $(n)(1+e^{-\alpha})$ to $g$, while the scalar–scalar and volume–volume terms contribute $-r^2\operatorname{vol}(w)$ and $-s^2\operatorname{vol}(u)$ respectively. The exponentials multiplying the last two terms do not change them, since $\alpha$ meets each fibre. Expanding $n(e^{\alpha/2}+e^{-\alpha/2})$ proves the formula. An exterior change $(u,w)\mapsto(Au,A^{-T}w)$ preserves $\alpha$ and the total volume and scales the two surface volumes by reciprocal factors. Take $\det A=n/(2s^2)$. With $\mathrm{pt}=\operatorname{vol}(u)\operatorname{vol}(w)$ the resulting normalized character is
$$
 2n+\frac n2 m+\frac n8\,\mathrm{pt},
 \qquad
 m=\frac{\alpha^2}{2}-\operatorname{vol}(u)-4\operatorname{vol}(w),
 \qquad m^2=14\,\mathrm{pt}.
$$

The rank-zero input is covered by the same polynomial operations. Define Fourier transport by $\widehat\sigma(z)=[\operatorname{vol}(a)]\,\sigma(a)e^{P(a,z)}$. It exchanges the scalar and surface volume coefficient and preserves the Mukai square. Substitution in GRR introduces the exponent $P(a,u)+P(a-b-w,y)$. Integration over $y$ gives $\operatorname{vol}(a-b-w)$, substituting $a=b+w$ in the next integral. Thus Fourier transport gives $e^{-\alpha}g(w,u)$. If $r=s=0$, first multiply both inputs by $e^{bH}$ with $b\ne0$ to obtain nonzero $s$, using $H^2=2d\operatorname{vol}$. This again induces only the output exponential and shear. Fourier transport then supplies a nonzero rank input, and both operations commute with exterior squaring up to the doubled output exponential.

For a normalized character $R+\beta m+\gamma\,\mathrm{pt}$ with $R\ne0$, the Lie stabilizer equations separate by exterior degree. Its Lie algebra is described by an endomorphism $A$ of the eight-space, wedging by a two-form $B$, and contracting by a two-vector $C$. The endomorphism acts by its derivation minus half the trace. Degree zero forces $\operatorname{Tr}A=0$. Degrees two, four and six give
$$
 R B+\beta\iota_Cm=0,\qquad
 A\cdot(\beta m)=0,\qquad
 \beta Bm+\gamma\iota_C\mathrm{pt}=0.
$$
Degree eight imposes no further condition because $\operatorname{Tr}A=0$. When $\beta\ne0$, the diagonal stabilizer has dimension $21$. On two-vectors use the isomorphism $C\mapsto\iota_C\mathrm{pt}$ and the operator $P$ defined by $\iota_{PC}\mathrm{pt}=(\iota_C m)m$. Its eigenspaces for $1$ and $9$ have dimensions $21$ and $7$. For an explicit computation use $e_I$ in increasing order with $u$ preceding $w$ and set $\alpha=\sum_{i=0}^3e_i e_{i+4}$. For the diagonal part the $64$ columns are $(e_i\wedge\iota_j-\delta_{ij}/2)m$, with rank $42$. Their scalar column relation corresponds precisely to the trace direction, so the dimension inside $\mathfrak{sl}_8$ is $63-42$. For $P$ the columns in the six-form coordinates are $(\iota_i\iota_jm)m-\lambda\iota_i\iota_j\mathrm{pt}$ for $i<j$. Their ranks are $7,21$ for $\lambda=1,9$ respectively. The supplement computes these ranks by fraction-free elimination, and the two nullities exhaust the domain. Thus the remaining Lie dimension is the multiplicity of $R\gamma/\beta^2$ as an eigenvalue of $P$.

Exterior squaring the displayed equal-vector character gives
$$
 R'=n(2n-1),\quad \beta'=n(n-1),\quad
 \gamma'=n(2n-1).
$$
The normalized exterior-square ratio $(\beta' m)^2/(R'\gamma'\mathrm{pt})$ is $14(n-1)^2/(2n-1)^2$. If $n=1$, then $\beta'=0$, both off-diagonal terms vanish by the degree-two and degree-six equations, and the diagonal group has Lie algebra $\mathfrak{sl}_8$. For $n=2$ the relevant eigenvalue is $9$, giving dimension $28$, and for integral $n\ge3$ the eigenvalue lies strictly between $1$ and $9$, giving dimension $21$. At $n=2$ the normalized character is $6+2m+6\,\mathrm{pt}$. The generalized vector commutant may be computed by taking the above kernel and solving $JL=LJ$ for all stabilizer generators $L$. For example, let $P_0$ be the symmetric matrix interchanging the two surface four-spaces, with the duals identified by the basis. One finds the identity and the traceless generator
$$
 J=\begin{pmatrix}0&-P_0\\P_0&0\end{pmatrix},
 \qquad J^2=-I_{16}.
$$
The supplement gives the rank-$254$ commutator system, with the basis in its transported normalization. Equivalently, one can verify the displayed generator on the Cayley model and apply the exterior coordinate change for $(r,c,s)=(1,0,-2)$ to obtain the transported commutant. This proves that the rational commutant is exactly the stated quadratic field.

For $(1,0,-1),(1,H,-1)$ at $d=2$, the convolution scalar is two and the exterior-square scalar one. GRR and the Adams grading give rank $84$ for the exterior-square action matrix with $120$ columns ($64$ diagonal, $28$ wedge, $28$ contraction). The certificate gives the character and confirms nullity $36$. Other mixed pairs have dimension $15$. The general mixed-pair commutant remains open.

### 5.4. Transport and the line lattice

The twist $e^B$ intertwines contraction by $\xi$ with $\iota_\xi+(\iota_\xi B)\wedge$, by the derivation rule, and fixes creation. This is rational unipotent orthogonal transport. An isogeny pulls back by $A$ on $H^1$ and $\bigwedge A$ on forms, intertwining the Clifford action for $\operatorname{diag}(A,A^{-T})$. A scalar root in a spin lift has no effect on conjugation. Both operations preserve the rational commutant and trace pairing. The certificate includes nonsquare determinants $2$ and $5$.

For the line-lattice assertion take the generic $(1,2)$-polarized torus $T_0=\widehat X\times X$ in the dual-first integral exterior basis. In increasing masks put
$$
 h=2e_3+e_{12},\quad x=e_{48}+2e_{192},\quad
 \alpha=\sum_{i=0}^3 e_i e_{i+4},\quad
 m=\alpha^2/2-h^2/4-x^2,\quad \mathrm{pt}=e_{255}.
$$
We work in the lattice generated by the virtual characters of integer powers of the three corresponding lines, that is the additive span of $\exp(ph+qx+u\alpha)$ for $p,q,u\in\mathbb Z$. Let $(r,\beta,\gamma)$ denote $r+\beta m+\gamma\,\mathrm{pt}$. The line lattice has dimension fourteen and the coordinates at masks $0,3,15,17,29,48,51,60,63,116,119,240,243,255$ are injective on its rational span. For each coordinate the exponential is a polynomial of degree at most four in each of three variables. Integral Newton interpolation at $-2,-1,0,1,2$ in each variable proves that the $125$ grid points generate integrally, including at negative exponents. Project their columns to the above masks, and compute their Hermite basis by unimodular column elimination. The product of the fourteen positive pivots is $8192$. The membership conditions on integral coordinates $c_m$ are the following congruences.

| Linear expression | Modulus |
| --- | ---: |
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

Necessity holds on the grid. For sufficiency impose each congruence successively. Euclidean column operations reduce its evaluations on the current basis to $(g,0,\ldots,0)$. Multiply the first basis vector by the modulus divided by its greatest common divisor with $g$. The final Hermite basis equals the grid basis.

Integrality of $r\ell$ forces $\ell=(ph+qx+u\alpha)/r$. The numerators can be taken modulo $r$ by tensoring by lines. A denominator $m$ further imposes $r\mid mp,mq,mu$. The residue search thus covers all rational slopes.

| Character $(r,\beta,\gamma)$ | Residues entering the lattice |
| --- | --- |
| $(4,2,1)$ | none |
| $(6,4,24)$ | none |
| $(9,3,11)$ | none |
| $(8,4,2)$ | none |
| $(12,8,48)$ | $(0,0,0)$ |

For the entire ray at ranks $1\le r\le12$, set $\beta=2r/3,\gamma=4r$. For each residue multiply the even form by $\sum_{j=0}^4\ell^j/j!$, reject nonintegral coordinates and test the ten congruences. The exact survivor list is empty at ranks one through eleven and consists of the zero residue at rank twelve. The minimum concerns virtual line characters.

## 6. Hochschild evaluation and translation descent

**Theorem 5.** On the reference fourfold $T_0$, the three characters $a_t,v_t,b_t$ defined below have Hochschild evaluation Euler characteristics $4,8,9$, respectively. Their evaluation ranks are invariant under multiplication by a nonzero scalar and by the exponential of a $(1,1)$ class. Suppose $G$ is a finite group of translations of $T_0$, with quotient $\pi:T_0\to A$, and an untwisted perfect complex $F$ descends to $\widetilde F$ on $A$. If the equivariant characteristic map from Hochschild cohomology to invariant self-extensions of $F$ is surjective, the order of $G$ is determined by the Hochschild and Mukai Euler characteristics. In any of the three families this rules out an unshifted character of positive integral rank.

### 6.1. Exterior action and its ranks

Let $z_j$ stand for $dz_j$ and $\bar z_j$ for $d\bar z_j$, where $0\le j<4$. Use increasing exterior masks in the basis $(z_0,\ldots,z_3,\bar z_0,\ldots,\bar z_3)$. The same classes as in Section 5.4 have the expressions
$$
\begin{aligned}
 h&=i z_0\bar z_0+\tfrac i2 z_1\bar z_1,&
 x&=\tfrac i2 z_2\bar z_2+i z_3\bar z_3,\\
 \alpha&=\tfrac12(z_0\bar z_2-z_2\bar z_0+z_1\bar z_3-z_3\bar z_1),&
 \mathrm{pt}&=\tfrac1{16} e_{255}.
\end{aligned}
$$
For example, writing each pair of real coordinates as $dx_j=(z_j+\bar z_j)/2$, $dy_j=(z_j-\bar z_j)/(2i)$ gives $dx_jdy_j=i z_j\bar z_j/2$. Moving all four antiholomorphic terms past the holomorphic terms in the total volume gives sign $(-1)^6=1$, which accounts for the point normalization. Define $m=\alpha^2/2-h^2/4-x^2$ as before. Its square is $14\,\mathrm{pt}$ by exterior multiplication. Our characters are
$$
 a_t=4+t m+\tfrac{t^2}4\,\mathrm{pt},\qquad
 v_t=6+2t m+6t^2\,\mathrm{pt},\qquad
 b_t=9+\tfrac32t m+\tfrac{11}4t^2\,\mathrm{pt}.
$$
The last character is also denoted $\mathrm{End}_{\mathrm{src}}(t)$. Use as a control $2\cos(h+x)=2-(h+x)^2+(h+x)^4/12$.

On the torus Hochschild cohomology is the exterior algebra on $W=H^0(T_{T_0})\oplus H^1(\mathcal O_{T_0})$ by HKR. The first four operators contract $z_i$, and the last four wedge by $\bar z_i$. This describes the cap action, since the Todd correction is trivial. The eight operators anticommute, including between a contraction and an antiholomorphic wedge, because contraction with a holomorphic vector kills $\bar z_j$. For a character $v$ let $\operatorname{ev}_k$ send an exterior monomial of $k$ operators to its action on $v$. Its image lies in $\bigoplus_p H^{p,p+k}$. For $k>4$ this space is zero.

Apply each increasing operator tuple from right to left. Delete bit $j<4$ if present or adjoin bit $j\ge4$ if absent, multiplying by $(-1)^{|\{s\in M:s<j\}|}$ on mask $M$. Otherwise the term vanishes. Reduce the transpose using increasing leading masks and Gaussian inverse $(a,-b)/(a^2+b^2)$. The degree-two pivots distinguish the characters.

| Character at $t=1$ | Pivot masks for degree two |
| --- | --- |
| control | $48,80,96,113,114,116,144,160,177,178,192,209$ |
| $a_1$ | $48,80,96,113,114,116,120,144,160,177,178,180,184,192,212,216,228,243$ |
| $v_1$ | those of $a_1$ and $245,246,249,250$ |
| $b_1$ | those of $v_1$ and $252$ |

Degrees zero and four have pivots $0$ and $240$. The degree-one pivots are $16,32,49,50,52,56,64,128$ in the three families and $16,32,49,50,64,81,128,145$ for the control. In degree three all four have $112,176,208,224,241,242,244,248$. The supplement replays $t=2,5$ and $\ell=h/2+x/3+\alpha/5$ at $t=2$.

Multiplication of each one-form by $s$ with $s^4=t$ transports the character at $1$ to that at $t$. The wedges and contractions transform by $s$ and $s^{-1}$, so extension of scalars proves rank invariance for $t\ne0$. Transport through $e^\ell$ adds $(\iota_j\ell)\wedge$ to each contraction and fixes the antiholomorphic wedges. For $(1,1)$ slope this is unipotent on $W$, hence on all its exterior powers. A nonzero scalar on the character also preserves ranks.

Put $e(v)=\sum_{k=0}^8(-1)^k\operatorname{rk}\operatorname{ev}_k(v)$. The self-pairing on a torus is $\chi(v,v)=\int(\tau v)v$. For these unshifted characters $\tau v=v$, since all degrees are divisible by four. For $v=r+\beta m+\gamma\,\mathrm{pt}$ it gives $2r\gamma+14\beta^2$. On the control use $\int (h+x)^4=96$ to obtain $128$. A slope twist preserves the form since $\tau(e^\ell)=e^{-\ell}$. Scaling by $N$ multiplies the self-pairing by $N^2$.

| Character | Ranks in degrees $0$ through $8$ | $e$ | $\dim\ker\operatorname{ev}_2$ | Self-pairing |
| --- | --- | ---: | ---: | ---: |
| $2\cos(h+x)$ | $(1,8,12,8,1,0,0,0,0)$ | $-2$ | 16 | 128 |
| $a_t$ | $(1,8,18,8,1,0,0,0,0)$ | 4 | 10 | $16t^2$ |
| $v_t$ | $(1,8,22,8,1,0,0,0,0)$ | 8 | 6 | $128t^2$ |
| $b_t$ | $(1,8,23,8,1,0,0,0,0)$ | 9 | 5 | $81t^2$ |

The kernel dimensions concern Hochschild operators of degree two.

### 6.2. The trace and the forced group order

Let $\rho:HH^*(T_0)\to\operatorname{Ext}^*(F,F)^G$ be the characteristic action for a finite translation group and an equivariant object. Translation invariance gives the full exterior algebra of Hochschild operators here. For a free translation action, equivariant Ext is the Ext algebra on the quotient, and pullback identifies its Hochschild polyvectors with the invariant ones upstairs. Fix a holomorphic volume form upstairs, invariant under the translations. Serre duality on the quotient gives a perfect graded trace pairing in complementary degrees $k,4-k$ on its Ext algebra. The trace of a descended extension can be computed upstairs, with a nonzero factor of $|G|$ from integration. Any unavailable negative-degree Ext groups are zero under the surjectivity hypothesis, since the exterior Hochschild algebra is nonnegative.

The categorical trace of a Hochschild action is cap action on the Chern character followed by integration of the $H^{0,4}$ component against the holomorphic volume [25] [26]. For a component of $\operatorname{ev}_k(\xi)$ of bidegree $(p,p+k)$, the $p$ contractions and $4-p-k$ wedges of a complementary operator pair it perfectly by exterior duality. Different bidegrees contribute zero after the top projection. Thus the common kernel of the trace tests is precisely $\ker\operatorname{ev}_k$. Surjectivity and Serre duality identify it with $\ker\rho_k$, proving equality of the evaluated ranks and the invariant Ext dimensions.

Riemann–Roch under finite étale pullback with trivial Todd classes gives $\chi(F,F)=|G|\chi(\widetilde F,\widetilde F)=|G|e(\operatorname{ch}F)$. For the three classes multiplied by $N e^\ell$ it forces group orders $4N^2t^2,16N^2t^2,9N^2t^2$. The control has $e<0$ and positive self-pairing, excluding such a group order.

For $\ell=0$, Riemann–Roch also determines $\chi(A,\widetilde F)$ by dividing the integral of the top component by $|G|$. The results are $1/(16N),3/(8N),11/(36N)$ in the three cases, respectively. If $R>0$ is the rank of $F$, these numbers are $1/(4R),9/(4R),11/(4R)$, all nonintegers for integral $R$. They contradict the Euler characteristic of an untwisted complex descending to $A$. This rules out unshifted realizations under the stated conditions for every positive $t$ and positive integral rank. The obstruction leaves nonzero $c_1(F)$, nonsurjective evaluation, and twisted equivariant descent open. The argument applies to translations, since the multiplication of Euler pairings by the degree uses the free étale quotient.

## 7. Supplementary verification

The archive contains the standalone verifier, exact certificate, transcript, and checksums. Rational elimination clears denominators and cancels leading entries by integer multiples with content removal. Free coordinates and back-substitution give kernel vectors. Decompositions are checked in the original bases. Gaussian pivots are recorded in transposed evaluation matrices. The analytic and categorical implications use the hypotheses in the manuscript.

## References

[1] E. Markman, The monodromy of generalized Kummer varieties and algebraic cycles on their intermediate Jacobians, J. Eur. Math. Soc. (JEMS) 25 (2023), no. 1, 231–321 (arXiv:1805.11574).

[2] E. Markman, The Beauville–Bogomolov class as a characteristic class, J. Algebraic Geom. 29 (2020), no. 2, 199–245 (arXiv:1105.3223).

[3] K. G. O'Grady, Compact tori associated to hyperkähler manifolds of Kummer type, Int. Math. Res. Not. IMRN 2021, no. 16, 12356–12419 (arXiv:1805.12075).

[4] K. G. O'Grady, Modular sheaves on hyperkähler varieties, Algebraic Geometry 9 (2022), no. 1, 1–38 (arXiv:1912.02659).

[5] S. Floccari and L. Fu, The Hodge conjecture for Weil fourfolds with discriminant 1 via singular OG6-varieties, J. Math. Pures Appl. (arXiv:2504.13607).

[6] S. Floccari, The Hodge and Tate conjectures for hyper-Kähler sixfolds of generalized Kummer type, arXiv:2308.02267 (2023).

[7] B. van Geemen and A. Verra, Quaternionic Pryms and Hodge classes, Topology 42 (2003), no. 1, 35–53 (arXiv:math/0103111).

[8] B. van Geemen, An introduction to the Hodge conjecture for abelian varieties, in Algebraic Cycles and Hodge Theory (Torino, 1993), Lecture Notes in Math., vol. 1594, Springer, Berlin, 1994, pp. 233–252.

[9] B. van Geemen, Some remarks on Brauer groups of K3 surfaces, Adv. Math. 197 (2005), no. 1, 222–247 (arXiv:math/0408006).

[10] G. Lombardo, Abelian varieties of Weil type and Kuga–Satake varieties, Tohoku Math. J. (2) 53 (2001), no. 3, 453–466 (arXiv:math/0211224).

[11] B. J. J. Moonen and Y. G. Zarhin, Hodge classes on abelian varieties of low dimension, Math. Ann. 315 (1999), no. 4, 711–733 (arXiv:math/9901113).

[12] D. O. Orlov, Derived categories of coherent sheaves on abelian varieties and equivalences between them, Izv. Math. 66 (2002), no. 3, 569–594 (arXiv:math/9712017).

[13] M. Verbitsky, Hyperholomorphic bundles over a hyperkähler manifold, J. Algebraic Geom. 5 (1996), no. 4, 633–669 (arXiv:alg-geom/9307008).

[14] D. Huybrechts and P. Stellari, Equivalences of twisted K3 surfaces, Math. Ann. 332 (2005), no. 4, 901–936 (arXiv:math/0409030).

[15] D. Huybrechts, Compact hyper-Kähler manifolds: basic results, Invent. Math. 135 (1999), no. 1, 63–113; Erratum, Invent. Math. 152 (2003), no. 1, 209–212.

[16] A. Fujiki, On the de Rham cohomology group of a compact Kähler symplectic manifold, in Algebraic Geometry, Sendai, 1985, Adv. Stud. Pure Math., vol. 10, North-Holland, Amsterdam, 1987, pp. 105–165.

[17] T. Y. Lam, Introduction to Quadratic Forms over Fields, Graduate Studies in Mathematics, vol. 67, American Mathematical Society, Providence, RI, 2005.

[18] R. Goodman and N. R. Wallach, Symmetry, Representations, and Invariants, Graduate Texts in Mathematics, vol. 255, Springer, New York, 2009.

[19] P. Deligne, La conjecture de Weil pour les surfaces K3, Invent. Math. 15 (1972), 206–226.

[20] C. Schoen, Hodge classes on self-products of a variety with an automorphism, Compositio Math. 65 (1988), no. 1, 3–32; Addendum, Compositio Math. 114 (1998), no. 3, 329–336.

[21] A. Căldăraru, Derived categories of twisted sheaves on Calabi–Yau manifolds, Ph.D. thesis, Cornell University, 2000.

[22] S. Helgason, Differential Geometry, Lie Groups, and Symmetric Spaces, Graduate Studies in Mathematics, vol. 34, American Mathematical Society, Providence, RI, 2001.

[23] B. Moonen and F. Oort, The Torelli locus and special subvarieties, in Handbook of Moduli, Vol. II, Adv. Lect. Math. (ALM), vol. 25, International Press, Somerville, MA, 2013, pp. 549–594.

[24] E. Markman, Cycles on abelian $2n$-folds of Weil type from secant sheaves on abelian $n$-folds, arXiv:2502.03415 (2025).

[25] A. Perry, The semiregularity theorem for equivariant noncommutative varieties, arXiv:2604.00511 (2026).

[26] S. Huang, A note on a question of Markman, J. Pure Appl. Algebra 225 (2021), no. 9, 106673 (arXiv:2011.10207).
