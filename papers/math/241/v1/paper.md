## 1. How much can a bounded family of rank tests detect?

Fix $d$ letters over $\mathbb Q$. Given a tuple $C=(C_1,\ldots,C_d)$ of matrices of a common rectangular format, one can record the rank of every linear pencil

$$
T[C]=\sum_{i=1}^d T_i\otimes C_i,
\qquad T_i\in\mathbb Q^{u\times v}.
$$

Call $u,v$ the **test dimensions**. The dimensions of the $C_i$ are independent of them. We compare three ways to assign ranks to these tests. Finite matrices give the first. Operators in a finite von Neumann algebra give the second. The third uses the algebraic rank axioms alone.

The distinction is visible already on the path algebra of the quiver with two vertices and three parallel arrows. Moreover, for any prescribed bound on the test dimensions, we can arrange that all three examples give exactly the same answers below the bound. The matching applies to infinitely many rational tests, with no restriction on their coefficients.

### 1.1. Rank conventions

Write $K_d$ for the rational algebra

$$
K_d=\left\{\begin{pmatrix}s&0\\v&t\end{pmatrix}
   :s,t\in\mathbb Q,\ v\in\mathbb Q^d\right\}
$$

with the usual triangular multiplication. Its two vertex idempotents are $e_0,e_1$ in that order. Write $\widehat v$ for a pure lower-left entry and $\widehat T$ for the matrix of such entries specified by the coefficient matrices $T_i$. For a ring $R$ we use Sylvester matrix ranks as in [1]. These are nonnegative functions on all rectangular matrices, zero at zero, additive on block direct sums, bounded on a product by either factor's rank, and bounded below on an upper triangular block matrix by the sum of its diagonal ranks. We use finite nonnegative scalings. A normalized rank takes value one at the identity of the ring. Invertible operations preserve rank, and ordinary subadditivity follows by factoring a sum through a block direct sum.

We use the following cones of functions on rational tests, with the pointwise topology.

* $\mathcal F_d$ is the closure of positive multiples of ordinary ranks of $T[C]$ for finite rational matrices $C_i$.
* $\mathcal T_d$ is the corresponding closure for rectangular matrices over any finite von Neumann algebra with a faithful normal tracial state. Rank is the trace of the range projection, using unnormalized matrix trace and the given trace on entries. We allow arbitrary positive scalings.
* $\mathcal S_d$ consists of the functions $r(T)=s(\widehat T)$ for scaled Sylvester ranks $s$ on $K_d$.

One may use sequences since the tests are countable. Finite positive mixtures are already allowed in the closures. In finite dimensions use direct sums with rationally approximated weights, and for operators use direct sums with weighted traces. Complex finite substitutions give the same $\mathcal F_d$. On a finite menu, vanishing minors and one nonvanishing minor per positive rank can be realized over $\overline{\mathbb Q}$ by the Nullstellensatz, using auxiliary inverses for nonvanishing. Restricting scalars from a common number field multiplies every rank by the same degree.

### 1.2. Results

**Theorem 1 (threshold and agreement).** For $d=1,2$ we have $\mathcal F_d=\mathcal T_d=\mathcal S_d$. For every $d\geq3$,

$$
\mathcal F_d\ \subsetneq\ \mathcal T_d\ \subsetneq\ \mathcal S_d.
\tag{1}
$$

For $d=3$ and every integer $b\geq1$, there exist a finite rational model $r_0$, a tracial model $r_1\notin\mathcal F_3$ and $r_2\in\mathcal S_3\setminus\mathcal T_3$ with

$$
r_0(T)=r_1(T)=r_2(T)\qquad (u,v\leq b).
\tag{2}
$$

Each of the three functions is invariant under every signed permutation of the letters. Each gives value one on the sum of the letters, their joint row and their joint column. On every test it satisfies

$$
r(T)\ \geq\ \tfrac13\sum_{i=1}^3\operatorname{rank} T_i.
\tag{3}
$$

All three extend, after the same factor $1/2$ on arrows, to normalized ranks on $K_3$ with both vertex ranks $1/2$. These extensions agree on **all** matrices over $K_3$ of dimensions at most $b$. The examples can depend on $b$.

A second result supplies the separation from tracial models. For a single vector $a$ we write $r(a)$ for its one-by-one test. For $q=2^k$ index coordinates by $\mathbb F_q$ and use the $q^2$ sign vectors, counted with multiplicity,

$$
u_{s,t}(x)=(-1)^{\operatorname{Tr}_{\mathbb F_q/\mathbb F_2}(sx+tx^3)},
\qquad s,t,x\in\mathbb F_q.
\tag{4}
$$

Write $M_q(r)=q^{-2}\sum_{s,t}r(u_{s,t})$.

**Theorem 2 (a scalar test for the tracial closure).** For $r\in\mathcal T_q$ and every $a\in\mathbb Q^q$,

$$
r(a)\leq 3 M_q(r).
\tag{5}
$$

For all sufficiently large powers of two $q$, there is $r\in\mathcal S_q$ with $M_q(r)>0$ and

$$
\max_{a\in\{0,1\}^q} r(a)>q^{1/8} M_q(r).
\tag{6}
$$

More generally the exponent in (6) can be any fixed number below $1-\sqrt3/2$. The violating ranks can be chosen as additive upper bounds touching a geometric tensor functional on the diagonal list (4).

Section 2 treats one and two arrows. Section 3 encodes a finite list of units in three arrows. A polynomial calculation recovers the input ranks, while separation of the occupied coordinates along a shift makes small tests independent of the input. Section 4 inserts a group algebra. Sections 5 and 6 prove Theorem 2 by a tracial scaling argument and planar tensor geometry, respectively. Section 7 transfers that gap through exactly the same encoding.

### 1.3. Relation to earlier work and dependence on recent results

Elek [2, §§1, 8] studies rank spectra of finite-dimensional algebras over finite fields and uses free groups in the wild Kronecker case. The non-amenability of a convergent family of finite modules and the failure to be a limit of finite modules are different assertions. Our first separation concerns the latter over $\mathbb Q$. The two-arrow argument uses the equality of the Hom and extension orders, known for the double arrow by work of Bongartz and in extended Dynkin type by Zwara [3, pp. 71–72]. We give the cone and scalar-restriction steps since our ranks are arbitrary Sylvester ranks.

For the first strict inclusion we use the non-hyperlinear group construction of Alekseev, Liu and Thom [4] and the non-linear-soficity theorem of Bachner [5]. Our contribution here is a transfer to signed-permutation invariant rank functions with a prescribed range of exact agreement. The group-theoretic theorems are inputs.

For the second strict inclusion the finite-dimensional scaling perspective is related to Hirai [6]. We prove just the tracial estimate we need, including the case of nonclosed operator ranges. The geometric input is the existence and calculus of Euclidean tensor functionals [7, 8] together with the extraction theorem for binary masks [9]. We state the precise uses of these recent results. The arithmetic of the signs in (4) uses the classical cubic Gold exponent [10]. We prove the needed even moment identities directly. The two strict inclusions use disjoint external existence results. The encoding, agreement and decoding arguments use neither set of results.

## 2. Arrow ranks and the two-arrow case

### 2.1. Extension across the two vertices

Here is an elementary characterization of $\mathcal S_d$. Suppose $r$ is a nonnegative finite function of the tests, zero at zero and additive on block sums. Require that rational row and column maps do not increase it and that it dominates the sum on the diagonal of any block triangular test. Call these the arrow axioms. They imply ordinary subadditivity and invariance under changes of bases. Each single column has value at most that of the column of the $d$ basis letters, and likewise for rows. Choose upper bounds $\alpha,\beta$ for columns and rows, respectively.

A matrix over $K_d$ has scalar components $M_0,M_1$ and a vector component $M_v$. Form the vector matrix $\bar M$ by restricting $M_v$ to $\ker M_0$ and projecting into $\operatorname{coker}M_1$, in each letter. Put

$$
s(M)=\alpha\operatorname{rank} M_0+
     \beta\operatorname{rank} M_1+r(\bar M).
\tag{7}
$$

This is a Sylvester rank. To check it, removing $l$ columns loses at most $\alpha l$ by subadditivity, and removing $l$ rows loses at most $\beta l$. In $NM$ the vector part is $N_v M_0+N_1 M_v$. On the old kernel only the second term remains and it induces a map on the old cokernel. The extra columns cost at most $\alpha$ times the drop in the rank at vertex zero. In $MN$, projecting the new cokernel onto the old one leaves $M_v N_0$ on the new kernel. The extra rows cost at most $\beta$ times the drop at vertex one. This proves the product inequalities.

For an upper triangular block matrix $Z$ with diagonal $M,N$, put $l_i=\operatorname{rank}Z_i-\operatorname{rank} M_i-\operatorname{rank}N_i$. Projection of $\ker Z_0$ onto the second coordinate has image of codimension $l_0$ in $\ker N_0$, with kernel $\ker M_0$. The image of $\operatorname{coker} M_1$ in $\operatorname{coker}Z_1$ loses $l_1$ dimensions, with quotient $\operatorname{coker}N_1$. Thus $\bar Z$ in adapted bases is triangular with the first diagonal projected by $l_1$ rows and the second restricted by $l_0$ columns. The scalar terms in (7) pay exactly the two possible losses. Additivity and the zero condition follow directly.

Conversely every Sylvester rank restricts to an arrow rank. In fact (7) recovers it with $\alpha=s(e_0)$ and $\beta=s(e_1)$. A single arrow column factors on the right through $e_0$ and a row on the left through $e_1$. To see the formula, reduce the scalar components independently to identity pivots and zero blocks by basis changes at the two vertices. Adding radical multiples of pivot rows or columns clears the vector entries coming from the pivot columns of $M_0$ or going to the pivot rows of $M_1$. These operations are invertible because the radical squares to zero. What remains is the direct sum of the two scalar pivot parts and $\bar M$, after separating the vertex coordinates. Formally one may replace each entry $x$ by the two-by-two array $(e_i x e_j)_{i,j=0,1}$ without rank change, by multiplying by the column of idempotents and its transpose, whose reverse product is one.

In particular $\mathcal S_d$ is closed, since the arrow axioms are closed. Tracial ranks satisfy them. Indeed kernels and closed ranges are right submodules in finite column sums of the trace Hilbert space, and their dimensions are traces of projections. Polar decomposition gives dimension of domain equal to dimension of kernel plus dimension of closed image. In a triangular array the range contains the first diagonal range in the first coordinate and projects densely onto the second diagonal range. This proves triangular superadditivity. The other axioms follow by composition and direct sums. Thus $\mathcal F_d\subseteq\mathcal T_d\subseteq\mathcal S_d$.

### 2.2. Finite approximation with at most two letters

We prove that for two letters any inequality

$$
\operatorname{rank} X[C]\geq\operatorname{rank} Y[C]
\quad\text{for every finite rational pair }C
\tag{8}
$$

implies $r(X)\geq r(Y)$ for every arrow rank. Pad the two pairs by zeros to the same format. Restricting scalars makes (8) valid over $\overline{\mathbb Q}$. Regard $X_i:P\to Q$ as the two arrows of a representation $X$, and similarly for $Y$.

For a test representation $Z_i:E\to H$, a morphism to $X$ solves $X_i L=R Z_i$. Write the stacked maps $K_1,K_2$ for a basis of the kernel of $[Z_1\ Z_2]$. The constraint on $L$ is $X_1 L K_1+X_2 L K_2=0$. The remaining freedom in $R$ has dimension $(\dim H-\operatorname{rank}[Z_1\ Z_2])\dim Q$. Vectorization identifies the constraint rank with $\operatorname{rank} X[K_1^{\mathsf T},K_2^{\mathsf T}]$. Therefore

$$
\dim\operatorname{Hom}(Z,X)\leq\dim\operatorname{Hom}(Z,Y)
\quad\text{for every }Z.
$$

By the extended Dynkin corollary of Zwara [3, p. 72], including the double-arrow quiver, $Y$ is obtained from $X$ by a finite chain of splitting extensions and changing bases. Each splitting discards an off-diagonal block in simultaneous triangular form. All the finitely many data live in a common number field. Restrict the entire chain to $\mathbb Q$. At its ends we get direct sums of the original rational pairs repeated the field degree times. The arrow axioms and cancellation of that degree give the desired inequality.

Finally, if an arrow rank missed the closed finite cone, some finite menu would separate it from that cone. A linear combination of the menu values would be nonnegative on all finite models and strictly negative on this rank. Approximate its coefficients by rationals from above. Nonnegativity of every coordinate preserves the first condition and strictness preserves the second for close enough approximations. Clear denominators and collect the two sides as block sums. This contradicts (8). One letter follows by ignoring a second letter.

The same conclusion holds for normalized ranks on the whole algebra. Approximate on arrows including the basis column and row. Compress each finite tuple to its common effective domain and joint image. Its scaled dimensions are exactly the two list ranks and converge to numbers bounded above by $\alpha,\beta$. Repetition makes the scaling factor arbitrarily small. Add zero-action dimensions at the two vertices to approximate $\alpha,\beta$, normalize the total dimension and apply (7). Any excess before adding dimensions tends to zero. The zero arrow case uses just the two simple modules.

## 3. Three letters with prescribed agreement

Let $R$ be a unital rational algebra with a normalized Sylvester rank $\sigma$. Take units $a_1=1,a_2,\ldots,a_m$ in $R$. Their input rank function is

$$
p(T)=\sigma\left(\sum_{j=1}^m T_j\otimes a_j\right).
$$

Fix a positive integer $b$. We construct an arrow rank $r$ on three letters. The construction has two properties.

* On tests of dimensions at most $b$, it depends only on $b,m$.
* For $\mathcal C=\mathcal F$ or $\mathcal C=\mathcal T$, we have $r\in\mathcal C_3$ if and only if $p\in\mathcal C_m$.

For example $b=2$ and $m=3$ give $h=25$ below. The three entries will sit at positions $6,12,18$. A kernel vector of a two-column test can be localized within two steps of any one position. The polynomial decoder will instead use $24$ shifts, thereby accessing an individual entry. This difference in scale is the reason for the two properties.

### 3.1. The matrices

Number positions from zero. Let $h=2(b+1)(m+1)+1$ and $i_j=2(b+1)j$ for $1\leq j\leq m$. Write $N$ for the $h$-square shift with $N_{k,k+1}=1$ and $C$ for the diagonal matrix with entries $a_j$ at $i_j$ and zero elsewhere. Over $R$ set

$$
X=\begin{pmatrix}I&0&0\\0&0&0\\0&0&0\end{pmatrix},
\qquad
Y=\begin{pmatrix}N&C&0\\0&I+N&0\\0&0&0\end{pmatrix},
\qquad Z=I-X-Y.
\tag{9}
$$

Take the direct sum of the 48 signed permutations of $(X,Y,Z)$, component by component, to form $L_1,L_2,L_3$. Put $D=144h$ and

$$
r(T)=D^{-1}\sigma\left(\sum_{\ell=1}^3 T_\ell\otimes L_\ell\right).
\tag{10}
$$

Here matrices of matrices are always expanded before taking $\sigma$. Substitution satisfies the arrow axioms. Signed permutations reorder the summands. The sum $W=L_1+L_2+L_3$ is upper triangular with signs on its diagonal, hence invertible. The row and column ranks are also one in the normalization (10). Each letter occurs $48h$ times up to sign on the diagonal, so triangular superadditivity proves (3). Equation (7) with vertex weights one followed by division by two gives the stated normalized extension.

If $p$ belongs to either closure, so does $r$. Indeed, before normalization every test in (10) is a rational linear test in the $a_j$, with constants supplied by $a_1$. Applying the same block formulas with constants replaced everywhere by the first approximating letter works even for rectangular approximants.

### 3.2. The small tests

We first prove a fact about linear relations on a vector space $E$ with $\dim E\leq b$. For any linear subspace $\mathcal L\subseteq E\oplus E$ consider sequences $v_0,\ldots,v_h$ satisfying $(v_k,v_{k+1})\in\mathcal L$ and $v_h=0$. Their possible evaluations on the marked positions form the direct product of the individual evaluation spaces if the positions are at least $b$ from both ends and more than $2b$ apart.

Indeed the subspaces of points that can reach zero in $l$ steps form an increasing chain from zero, stationary by $l=b$. Equality at any step persists by taking relation preimages. At a marked position $i$ in a valid path, the value at $i-b$ can therefore reach zero in $b$ steps. Subtract that shorter path from the given segment ending at $i$. The difference reaches $v_i$ from zero in $b$ steps. Also $v_i$ itself can reach zero in $b$ steps. Join the two paths and extend by zeros. This realizes the desired value in isolation. Addition proves the assertion. Reversal gives the same conclusion with a zero initial boundary.

Fix one signed permutation sector, absorbing its signs and permutation into the rational test matrices $A,B,E$ multiplying $X,Y,Z$, respectively. Write $F=B-E$. Apart from the separate block $E\otimes I_h$, the test, with positions ordered first, has form

$$
\begin{pmatrix}K&U\\0&M\end{pmatrix},
\qquad
K=I_h\otimes A+N\otimes F,\qquad
M=I_h\otimes B+N\otimes F .
\tag{11}
$$

The only nonzero position blocks of $U$ are $F\otimes a_j$ at $(i_j,i_j)$. Scalar blocks are understood to multiply $1_R$. Ordinary rational elimination of $K,M$ leaves their ordinary ranks plus the $\sigma$-rank of $U$ from $\ker M$ to $\operatorname{coker}K$. Indeed pivot columns of $K$ clear the corresponding rows of $U$, and pivot rows of $M$ clear the corresponding columns.

The right kernel of $M$ consists of paths $Bv_k+Fv_{k+1}=0$ with $v_h=0$. The left kernel of $K$ consists of rows satisfying $w_k A+w_{k-1}F=0$ with $w_{-1}=0$. On reversal the marked indices become $h-1-i_j$, which still have the required margins. Both path spaces therefore allow independent evaluations at the marks if $u,v\leq b$.

Choose rational bases for the left and right evaluation spaces at each mark and lift them to paths with zero evaluations at the other marks. Complete by bases of the respective joint kernels of evaluation. Pairing a basis of the left kernel with the cokernel gives coordinates on that cokernel. In these bases the residual matrix is a direct sum of zero blocks and matrices $H_j\otimes a_j$, where $H_j$ is the rational pairing induced by $F$ between the two evaluation spaces at $i_j$. Each summand has rank $\operatorname{rank} H_j$, since $a_j$ is a unit. This proves exact agreement with the finite model obtained by taking all $a_j=1$.

### 3.3. Normalizing an approximating tuple

We record two details needed for decoding. They avoid assuming any control of the operator norms or condition numbers of the approximants.

Suppose a sequence of scaled finite or tracial tuples tends on all rational tests to a function giving the same positive value $c$ to a fixed rational linear combination $W$, the joint row and the joint column. One can replace the tuples by square tuples with that combination equal to the identity, using normalized ranks and dividing the target by $c$.

In finite dimensions restrict first to the quotient by the common kernel and to the joint image. Their scaled dimensions converge to $c$. Reduce the chosen combination by invertible row and column maps to an identity with zero padding. Keep only the identity corner. The discarded dimensions times the original scale tend to zero. On a test of dimensions $u,v$ the rank loss is at most $u$ times the discarded range dimension plus $v$ times the discarded domain dimension. All operations can be performed over the original field.

For a tracial tuple use the joint initial and final supports in the same way. In the $n$-th combination retain the spectral projection of its absolute value on $[\epsilon_n,\infty)$ and the corresponding final projection under polar decomposition. Choose $\epsilon_n>0$ small enough that the extra scaled loss from the support of the combination is below $1/n$, by normality of the trace. The compressed combination is boundedly invertible between the two corners. Left multiply by its inverse and use the normalized trace on the initial corner. The same dimension bound applies to each test, by splitting off the omitted projections. This proves the assertion in both cases after discarding any initial zero corners.

Second, when the identity is a specified linear combination, convergence on linear tests implies convergence on every matrix of noncommutative polynomials. To eliminate a product use

$$
\operatorname{rank}\begin{pmatrix}H&U\\-V&I_l\end{pmatrix}
=l+\operatorname{rank}(H+UV)
\tag{12}
$$

in normalized units. This follows by invertible triangular operations for every Sylvester rank. Splitting individual monomials into shorter factors recursively gives a linear test plus a known integer correction, with constant terms replaced by the combination for the identity. We will apply this first to (10) with $W$ made the identity, and then to recovered input tuples.

### 3.4. Recovering the original tests

Set $B_\ell=W^{-1}L_\ell$. Their tests have the ranks (10) and $\sum B_\ell=I$. Take $f\in\mathbb Q[t]$ with $f=0\bmod t^{3h}$ and $f=1\bmod(t-1)^{3h}$ by the Chinese remainder theorem. Define

$$
\begin{aligned}
P&=f(B_1),& Q&=(I-P)f(B_2)(I-P),\\
A_0&=PB_2P,& D_0&=QB_2Q-Q,& U_0&=PB_2Q,\\
G_j&=A_0^{i_j} U_0 D_0^{h-1-i_j}.
\end{aligned}
\tag{13}
$$

We claim that for every input test $T$,

$$
D^{-1}\sigma\left(\sum_j T_j\otimes G_j\right)
=\frac{8}{D}\,p(T).
\tag{14}
$$

Work first in a sector ordered as $(xX,yY,zZ)$ with signs $x,y,z$. Its sum has first two diagonal blocks $H_x=xI+(y-z)N$ and $H_y=yI+(y-z)N$, upper block $(y-z)C$ and third diagonal block $zI$. Then $B_1$ is zero outside the first diagonal block and unipotent there. Thus $P$ is the first coordinate block projection. On the second block $B_2$ is unipotent, and it vanishes on the third. Consequently $Q$ is the second block projection. The nontrivial blocks of $A_0,D_0$ are

$$
yH_x^{-1}N=(y/x)N+O(N^2),\qquad
yH_y^{-1}(I+N)-I=(z/y)N+O(N^2).
$$

Here the remainders are polynomials divisible by $N^2$. The block of $U_0$ from the second to the first position space is

$$
H_x^{-1}\big(yC-(y-z)C\,yH_y^{-1}(I+N)\big).
$$

It is upper triangular with diagonal $(z/x)C$. The powers in $G_j$ contribute at least $h-1$ shifts. Only the leading shifts and this diagonal survive. Both exponents are even. Thus the only entry is $(z/x)a_j$ from the last position of the second block to the first of the first block.

On every other ordering $U_0=0$. The normalized signed $Z$ is strictly upper triangular on the first two blocks taken together and the identity on the isolated third block. Its $f$-value is exactly the third projection. If it occurs first or second, the other normalized letter vanishes on that block and the product defining $U_0$ is zero. If the first two letters are reversed $Y,X$, the normalized $X$ has range in block one, which $f$ of the normalized $Y$ kills. All these evaluations use nilpotence of triangular matrices with zero diagonal. They work over $R$ without any commutativity assumption. Summing the eight surviving signed sectors proves (14).

Suppose now that $r$ is in either closure. Section 3.3 and (12) give convergent ranks of the polynomials (13) in the corresponding models. They are matrices over the same finite or tracial algebras. Taking their rational linear tests and multiplying by $D/8$ shows $p$ belongs to that closure. This proves reflection as well as preservation of approximation. This argument applies without requiring approximating models to respect the symmetry or have the displayed triangular form.

## 4. A tracial rank outside the finite closure

We specify a finitely generated group to make the construction concrete. Take the pair from [4, Corollary C and the example on p. 21],

$$
\begin{aligned}
H_0&=\mathrm{EL}_3(\mathbb F_2[x_1,x_2,x_3]),\\
G_0&=\mathrm{EL}_3(\mathbb F_2[x_1^{\pm1},x_2^{\pm1},x_3^{\pm1}])
       \rtimes\mathrm{SL}_3(\mathbb Z),\\
H&=G_0*_{H_0}G_0 .
\end{aligned}
$$

The action is by monomial substitutions. The cited result gives non-hyperlinearity of $H$. By [5, Theorem 1.3] the group

$$
\Gamma=\mathrm{EL}_3(\mathbb F_{11}[H])
\tag{15}
$$

is not complex-linear sofic. Here $\mathrm{EL}_3$ is generated by the elementary transvections. These groups are finitely generated. For a finitely generated unital ring, use transvections for $1$ and the ring generators in each off-diagonal position. Addition comes from multiplication in a single position, and multiplication of entries from the commutator in positions $(i,j),(j,k)$ with distinct indices. Apply this first to the Laurent ring, use finite generation of $\mathrm{SL}_3(\mathbb Z)$ by elementary matrices, take the two copies in the double and finally use the group generators and inverses as ring generators of the group ring over the prime field.

Use the left regular unitaries of a finite symmetric generating list of $\Gamma$, prefixed by the identity, as $a_j$ in its group von Neumann algebra with the trace at the identity. Denote the normalized tracial rank on this algebra by $\sigma$. We claim $p\notin\mathcal F_m$.

Otherwise normalize at the identity letter as in Section 3.3. The limiting joint row and column ranks are one because the identity occurs. By (12) the finite normalized ranks converge on polynomial matrices. All generator approximants have nullity fraction tending to zero. Complete them to invertible matrices by a change of rank equal to the nullity, keeping the identity fixed. This preserves limits for every fixed polynomial by telescoping products and rank subadditivity.

Represent each group element by a fixed word in the list and evaluate that word on the invertible approximants. All multiplication errors have limiting normalized rank zero, since the corresponding operator polynomials vanish. For $g\ne 1$,

$$
\sigma(\lambda(g)-1)=1-\frac{1}{\operatorname{ord}(g)}\geq\tfrac12 ,
$$

with reciprocal zero for infinite order. Indeed the fixed vectors are constant on the translation orbits, with projection given by the cyclic average at finite order and zero at infinite order. The limiting images therefore give an injective homomorphism into a rank-metric ultraproduct of general linear groups, using any nonprincipal ultrafilter. If needed, amplify the finite matrices by repeated copies to force dimensions to infinity. Extension from $\mathbb Q$ to $\mathbb C$ preserves the ranks. This contradicts (15) by the definition in [5, §2].

Applying Section 3 now gives an actual tracial three-letter model outside $\mathcal F_3$. In particular the source of this failure does not depend on the tensor geometry used below.

## 5. Why the sign list controls tracial ranks

We prove (5) directly in finite von Neumann algebras. The key is to scale the matrices before taking moments. A high-rank linear combination may have very small singular values, so a raw second moment alone would not suffice.

### 5.1. A scaling estimate for one combination

Let $A_j$ be bounded rectangular matrices over a finite von Neumann algebra. Use $\operatorname{Tr}$ for the unnormalized trace on matrices and $\rho$ for the resulting rank. We claim that for each fixed scalar combination $A(a)=\sum a_j A_j$ there are common invertible left and right scalings $Z_j$ of $A_j$ such that

$$
P=\sum_j Z_j^*Z_j\leq I,\qquad Q=\sum_j Z_j Z_j^*\leq I,
\qquad J=\operatorname{Tr}P=\operatorname{Tr}Q
    \ \geq\ \rho(A(a))-o(1).
\tag{16}
$$

The error tends to zero for a fixed input as a parameter $t$ tends to infinity. For $t>e$ solve

$$
U=(I+t\sum_j A_j^* V A_j)^{-1},\qquad
V=(I+t\sum_j A_j U A_j^*)^{-1}.
$$

Start at $U=0$ and update $V$, then $U$. Each update reverses order, so the $U$ iterates increase and the $V$ iterates decrease between zero and the identity. Their strong limits solve the equations by the resolvent identity. Both limits have positive lower bounds at fixed $t$ since each inverted expression is bounded above. Take $Z_j=\sqrt t\,V^{1/2} A_j U^{1/2}$. Direct multiplication gives $P=I-U$ and $Q=I-V$.

For a projection $E$ write $|E|=\operatorname{Tr}E$. We need a bound on the two logarithmic traces. On the Hilbert space of rectangular matrices completed in the Hilbert norm $\|B\|_2^2=\operatorname{Tr}(B^*B)$, right multiplication by $U$ and left multiplication by $V$ commute and are self-adjoint. Sum their joint spectral measures at the vectors $A_j$ to get a measure $\mu$ on $(0,1]^2$. For rectangles its value is

$$
\mu(I_1\times I_2)
=\sum_j\|1_{I_2}(V) A_j 1_{I_1}(U)\|_2^2.
$$

Its total mass $c=\sum_j\|A_j\|_2^2$ is fixed. The corresponding measure for the $Z_j$ is $d\pi=tuv\,d\mu$ and has mass $J$. Its marginals are $(1-u)$ and $(1-v)$ times the trace spectral measures of $U$ and $V$. Hence

$$
\int(-\log u-\log v)\,d\pi
=J\log t-\int tuv\log(tuv)\,d\mu\leq J\log t+c/e.
$$

Adding the two missing pieces of the marginal integrals and using $-x\log x\leq1/e$ again gives

$$
\operatorname{Tr}(-\log U)+\operatorname{Tr}(-\log V)
\leq J\log t+O(1).
\tag{17}
$$

Set $L=\log t-\sqrt{\log t}$. For $s\in[0,L]$ put $E=1_{[e^{-s},1]}(U)$ and $F=1_{(0,e^{-(L-s)})}(V)$. Averaging uniformly in $s$ and applying (17) gives some $s$ with

$$
|I-E|+|F|\leq J+o(1).
$$

Indeed each spectral value contributes a fraction at most its negative logarithm divided by $L$, and $J$ is bounded by the dimension of the domain. By undoing the scaling on these projections,

$$
\|(I-F)A_j E\|_{\mathrm{op}}
\leq t^{-1/2}e^{L/2}\|Z_j\|_{\mathrm{op}}
\leq \exp(-\sqrt{\log t}/2).
$$

Erase this corner from $A(a)$. The result has rank at most $|I-E|+|F|$ and tends to $A(a)$ in operator norm. Rank is lower semicontinuous for that convergence. On the spectral subspace of $|A(a)|$ above any fixed positive threshold, a sufficiently small perturbation remains bounded below, so its closed range has at least that subspace's dimension. Now lower the threshold to zero. This proves (16).

### 5.2. Fourth moments

In (4) choose $s,t$ independently uniformly and denote the random signs by $\epsilon_i$. The second moments are $\mathbb E\epsilon_i\epsilon_j=\mathbf 1_{i=j}$. A product of four signs has zero expectation unless every index occurs an even number of times. Indeed the trace character is nontrivial, and for $x\ne y$ the pair $(x+y,x^3+y^3)$ determines the unordered pair $\{x,y\}$. Its first component $l$ is nonzero and $xy=(l^3+x^3+y^3)/l$. This proves the moment assertions by character orthogonality. We need only even moments, since the sign at coordinate zero is constant.

Write $B=\sum_i\epsilon_i Z_i$. Then $\mathbb E\operatorname{Tr}(B^*B)=J$. In the Hilbert norm above, different unordered pairs have orthogonal sign characters. Therefore

$$
\begin{aligned}
\mathbb E\operatorname{Tr}((B^*B)^2)
&=\operatorname{Tr}(P^2)+
  \sum_{i<j}\|Z_i^*Z_j+Z_j^*Z_i\|_2^2\\
&\leq \operatorname{Tr}(P^2)+2\sum_{i,j}\|Z_i^*Z_j\|_2^2\\
&=\operatorname{Tr}(P^2)+2\operatorname{Tr}(Q^2)\leq3J.
\end{aligned}
$$

Cauchy–Schwarz against the support projection of $B^*B$ and then over the sign list yields $J^2\leq3J\,\mathbb E\rho(B)$. Invertible scaling preserves each evaluated rank. Thus $J\leq3 M_q(r)$ for the original pencil rank, including when $J=0$. Apply (16) and pass to scaled ranks and pointwise limits. This proves (5).

## 6. Why the sign bound fails for Sylvester ranks

We now construct a supporting rank. The geometry measures the cost of preparing a list of vectors indexed by a label shared at two endpoints. For vectors of length $q$, the sign list has only $q^2$ rows. A much longer list can force a larger cost per row. Additive support at the short list converts the cost difference into a rank inequality.

### 6.1. Geometric inputs

We specify precisely the background results used here. Take a homogeneous flat on the Euclidean plane over the rationals. Existence follows from [7, Theorem 1.1] and the passage to homogeneous flats in [8, Proposition 3.10, §F.3 and the discussion following Proposition 8.19]. We use [8, §§2–3 and Appendix A] for the following laws, including joint convexity in the positions [8, Theorem A.11].

A finite tensor over $\mathbb Q$ has one plane position per leg. At the same position all indices may be grouped. Write $F$ for its log value when nonzero. It adds on tensor products, is unchanged by nonzero scalar factors, and cannot increase under a rational linear map at any position. Scaling all positions by $t>0$ scales $F$ by $t$. A tensor at one point has value zero in log units. A shared label of size $m$, the sum of the $m$ matching basis tensors, has value $w\log m$, where $w$ is half the perimeter of the convex hull of the positions, a segment counted twice. In a common placement of positive width $w$, $\exp(F/w)$ extended by zero at zero is subadditive under ordinary sums.

We also use [9, Definition 5.20 and Lemma 5.26] in the following special case. There is one internal index with a finite alphabet, and all other legs have fixed exterior positions. Copy the internal index to each point of an arbitrary nonempty finite list, keeping the same letter at every copy. If every such array has value at least $s$, then for every $\eta>0$ there is a positive power $\nu$ in which a zero-one functional on the internal words gives a nonzero exterior tensor of value at least $\nu(s-\eta)$. In [9] the auxiliary alphabet $W$ is a singleton here, so the width correction is zero. We use this theorem only in Section 6.4.

For later use, if a family of rational point operations depending polynomially on a scalar gives $X_0+tX_1+\cdots+t^l X_l$ from $X$, then $F(X_0)\leq F(X)$ when $X_0\ne0$. On the $n$-th power extract the constant coefficient by interpolation at $nl+1$ distinct nonzero rationals. The sum bound costs at most $w\log(nl+1)$, which disappears per copy. The same applies to Laurent operations when the resulting array is polynomial. In particular a triangular matrix of vector entries can be split on its two endpoint indices by opposite diagonal weights.

### 6.2. Partial direct sums

Fix $A=(-1,0),\,B=(1,0),\,D_*=(0,1)$. Put the two matrix indices at $A,B$ and the vector index at $D_*$. For a vector matrix $T$ put $J(T)=\exp(F(T)/2)$ and $J(0)=0$. The relevant widths are $2$ on the segment and $w=1+\sqrt2$ on the triangle. For $\theta=2/w$,

$$
\sum_j J(T_j)\leq J\left(\bigoplus_j T_j\right)
\leq\left(\sum_j J(T_j)^\theta\right)^{1/\theta},
\qquad J(T^{\oplus n})=nJ(T).
\tag{18}
$$

Only the matrix indices are blocked. The upper bound follows by ordinary summation with zero padding and the scaling equality by a shared label at $A,B$. We give the lower bound in detail.

First suppose a tag $i\in[m]$ is present at $A,B$. A linear map at a third site $z$ depending on $i$ can be implemented with log value increase at most

$$
(g(z)-2)\log m,\qquad g(z)=1+\tfrac12(|z-A|+|z-B|).
\tag{19}
$$

Interpolate the desired matrices as $G(t_i)$ at $m$ rational nodes, of degree $l<m$. With an auxiliary input polynomial of degree less than $n$ the multiplication map $Q(X)\otimes v\mapsto Q(X)G(X)v$ has a decomposition into $n+l$ terms. Each term consists of evaluation at a grid point on the input, the Lagrange polynomial at that point on the output and the matrix $G$ there acting at $z$. Thus one label of size $n+l$ shared at $A,B,z$ suffices for the tensor of this map. In the input and output registers use the bases of powers of $X-t_i$ chosen locally with the tag. Retain the first $n$ output degrees. The result is block triangular in the two auxiliary indices, with the desired controlled operation on each diagonal. Splitting leaves an independent size $n$ label on $A,B$ and the desired result. The cost is at most $g(z)\log(n+l)-2\log n$. Apply the same construction to $k$ copies, with $m^k$ word tags and $n=m^k$, and take the per-copy limit. This proves (19), including in the presence of other legs.

Represent the direct sum by a tag at $A,B$ and payloads $T_j$ in common padded registers. Ignore zero summands. Keep the tags fixed and place the three payload registers at $tA,tB,tD_*$ for $0\leq t\leq1$. Call the log value $f(t)$. At $t=1$ this is the direct sum, since the tag and the corresponding padded matrix index are equivalent to the block index. At zero $f(0)=2\log m$. Indeed (19) prepares each payload from the tag at the center at zero cost. Conversely one rational functional at the center nonvanishing on every payload recovers the tag after rescaling at an endpoint.

In $k$ copies with $m\mid k$ retain tag words with every symbol used $k/m$ times. Sort the payload slots by these words at each of the three payload positions using (19). The first two positions are on the segment. At the third the cost is bounded by $k(\sqrt{1+t^2}-1)\log m$. The result consists of the sorted product and a free tag of size $k!/((k/m)!)^m$. After division by $k$ and passage to the limit this gives

$$
f(t)\geq 2\log m+\frac{t}{m}\sum_j F(T_j)
                -(\sqrt{1+t^2}-1)\log m.
$$

Convexity gives $f(t)\leq(1-t)f(0)+tf(1)$, so $f(1)\geq2\log m+m^{-1}\sum F(T_j)$. To obtain arbitrary rational frequencies $p_j$, restrict powers of the original sum to words of that type and apply this last inequality to the entire word list, whose payloads all have the same log value. The per-copy limit gives $2H(p)+\sum p_jF(T_j)$, with $H(p)=-\sum p_j\log p_j$. Maximizing by continuity gives the first inequality of (18).

### 6.3. Additive support

For any vector matrix $U$ whose entries span the letter space there is an arrow rank $r$ with

$$
r(U)=J(U),\qquad r(T)\geq J(T)\quad\text{for all }T.
\tag{20}
$$

Allow rational left and right maps and splitting a triangular block as elementary operations. They are monotone for $J$, also inside direct sums. If a chain takes $X\oplus Z$ to $Y\oplus Z$, reuse $Z$ successively on $n$ copies of $X$. By (18),

$$
nJ(Y)\leq ((nJ(X))^\theta+J(Z)^\theta)^{1/\theta}.
$$

Consequently $J(Y)\leq J(X)$.

Seek an additive function on isomorphism classes under row and column basis changes, monotone for the elementary operations and satisfying (20). If any finite collection of these linear constraints were inconsistent, Farkas' lemma would give, modulo block addition, an identity

$$
b[U]=\sum_i c_i[T_i]+\sum_j d_j([S_j]-[V_j]),
\qquad \sum_i c_i J(T_i)>bJ(U)
$$

with nonnegative integer coefficients and elementary operations $S_j\to V_j$. Here one uses $r(U)\leq J(U)$ and includes the reverse constraint among the lower bounds. The finite linear equalities for the multipliers are rational, and the strict inequality persists under close rational approximation in the nonnegative rational polyhedral cone. Clearing denominators gives the stated coefficients.

Move the $V_j$ terms to the left. Equality in the group completion of the direct-sum monoid means equality after adding some common summand on both sides. Apply the operations on the right. The cancellation just proved and the lower bound in (18) imply $bJ(U)\geq\sum_i c_i J(T_i)$, a contradiction. Zero blocks can be added and removed by restrictions.

Each individual $T$ is a restriction of a finite sum of copies of $U$. Express every entry as a linear combination of entries of $U$, using separate copies for each term and then row and column maps. Thus a finite subcollection of constraints forces $0\leq r(T)\leq n_T J(U)$ for a fixed integer $n_T$. Compactness of the product of these intervals gives all constraints simultaneously. Section 2.1 gives (20) as a Sylvester rank on arrows.

### 6.4. Two list lengths

For a list of vectors $v_i$ write $\operatorname{diag}(v_i)$ for the matrix having them as diagonal entries. Use $U=\operatorname{diag}(u_{s,t})$ from (4). Its entries span by the second-moment identity. A shared index of size $q^2$ at $A,B,z$ allows one to prepare the prescribed vector at $z$ and transmit it to $D_*$ by a shared label of size $q$ between these two positions. With $z=(0,1/\sqrt3)$ we obtain

$$
F(U)-2\log(q^2)
\leq \big(2(g(z)-2)+|z-D_*|\big)\log q
=(\sqrt3-1)\log q .
$$

In particular every rank from (20) satisfies

$$
0<M_q(r)=J(U)/q^2\leq q^{(\sqrt3-1)/2}.
\tag{21}
$$

For the opposite estimate take any fixed integer $l\geq2$. Use a shared $2^l$-letter at $A,B,z$ and a shared bit at $z,D_*$. Regard the two registers at $z$ as one internal index. In coordinates the array has a unit entry at $(i,i,j,(i,j))$ for every $i\in[2^l]$ and $j\in[2]$, and vanishes elsewhere. For vertical coordinate $t$ of $z$ we have $g(z)\geq1+\sqrt{1+t^2}$ by convexity in the horizontal coordinate. Its log value in units of $\log 2$ is therefore at least

$$
l g(z)+|z-D_*|
\geq 2l + l(\sqrt{1+t^2}-1)+1-t
\geq 2l+\gamma_l,\qquad
\gamma_l=1+\sqrt{l^2-1}-l.
\tag{22}
$$

The last minimum occurs at $t=1/\sqrt{l^2-1}$. Any nonempty list of copies of the internal index obeys the same lower bound by applying the all-ones functional to all but one copy. Section 6.1 now applies with $s=(2l+\gamma_l)\log2$. A binary contraction on a power $\nu$ is precisely a diagonal list of $2^{l\nu}$ binary vectors of length $2^\nu$, since for each exterior pair of words there is only one matching internal word.

For every $\epsilon>0$ and every sufficiently large $k$ this gives a binary diagonal list $Y$ of length $h=q^l$ in dimension $q=2^k$ with

$$
F(Y)\geq2\log h+(\gamma_l-\epsilon)\log q.
\tag{23}
$$

Indeed first use tolerance $\epsilon\log2/2$ and repeat that fixed contraction on $\lfloor k/\nu\rfloor$ blocks. On the fewer than $\nu$ remaining copies retain all words, giving the full horizontal label times an all-ones vector. The loss in the excess there is bounded independently of $k$.

By (20), $r(Y)/h\geq q^{(\gamma_l-\epsilon)/2}$. Additivity makes this an average over binary vectors. Combining with (21) gives

$$
\frac{\max_{a\in\{0,1\}^q}r(a)}{M_q(r)}
\ \geq\ q^{(\gamma_l-\epsilon-\sqrt3+1)/2}.
\tag{24}
$$

The exponent tends to $1-\sqrt3/2$ as $l$ increases and $\epsilon$ decreases. For instance $l=40,\ \epsilon=1/1000$ give an exponent strictly greater than $1/8$. This proves Theorem 2.

The gap also gives a test with a prescribed numerator, independent of which binary vector attains the maximum. Let $B_q(r)$ be the uniform average of $r(v)$ over $\{0,\ldots,q\}^q$. For any binary $a$, average $r(a)\leq r(v+a)+r(v)$ over $v\in\{0,\ldots,q-1\}^q$. The two images are subsets of the larger grid, giving $r(a)\leq2(1+1/q)^q B_q(r)\leq2e B_q(r)$. Thus

$$
B_q(r)\leq 3 M_q(r)\quad(r\in\mathcal T_q),\qquad
B_q(r)>\frac{q^{1/8}}{2e} M_q(r)
\quad\text{for the ranks in (24) with the indicated parameters}.
\tag{25}
$$

Both sides here involve only sums of one-by-one tests specified by $q$. The existence argument gives no effective threshold for $q$.

## 7. The common three-arrow algebra

Choose $q$ sufficiently large for (6) with $q^{1/8}>3$, and take $s$ on $K_q$ from (7) for the rank constructed in Section 6. Normalize it by $s(1)>0$. Let $a_1=1$ and $a_{i+1}=1+\widehat{v_i}$ for the standard basis $v_i$ of $\mathbb Q^q$. These are units with inverses $1-\widehat{v_i}$. The input function $p$ of Section 3 cannot be in $\mathcal T_{q+1}$. Otherwise taking the linear differences $a_{i+1}-a_1$ would put the normalized version of the violating rank in $\mathcal T_q$. The approximating pencils may be arbitrary, since taking these same differences preserves tracial realizability and pointwise convergence. By Section 3 the resulting three-arrow rank is outside $\mathcal T_3$.

Pad this list of units and the list of Section 4 with identity letters to the same length $m$, which preserves failure of approximation by restriction to the original letters. Use the same positions and the same $b$ for both and for the finite tuple with all entries one. Equations (9)–(14) give (1)–(3) for $d=3$. Formula (7) proves agreement on full algebra matrices since passing to $\bar M$ only decreases test dimensions. In the finite and tracial cases the extensions are the usual representations by lower triangular blocks with arrow images $L_i$ and scalar diagonal blocks. Normalizing by the total dimension gives precisely (7) divided by two. Forgetting additional letters gives both strict inclusions for $d>3$, since setting their test matrices to zero recovers the three-letter obstruction. This finishes Theorem 1.

There is a direct geometric interpretation of the common normalization. Place the two matrix indices at $0,1$ on a line and the three-dimensional letter space at $2$. For any homogeneous flat let $J_*(T)=\exp F(T)$ at this placement, with zero at zero. By the ordinary sum law at width two and the value of a matrix at distance one,

$$
J_*(T)\leq\left(\sum_i\sqrt{\operatorname{rank}T_i}\right)^2
\leq 3\sum_i\operatorname{rank}T_i\leq 9r(T).
$$

The row of the three basis letters with its varying matrix index at $0$ is a size-three label between $0$ and $2$. There $J_*=9$ and $r=1$. Hence the three ranks, scaled by nine, all support the same geometric function at the same spanning test. This observation only uses the three fixed sites.

### 7.1. Scope

The theorem distinguishes membership in two pointwise closures within a single set of prescribed finite-size data. For any particular function outside a closure, some finite menu of tests separates it by definition of the topology. The bound $b$ is chosen before the functions. The argument gives no uniform small separating menu and supplies no numerical dimension at which the group obstruction must appear.

The two failures occur at different ranks. The model with all input units equal to one gives a finite supporting choice at the common anchor. The argument leaves open more restrictive selection questions for supports with additional tensor-product requirements. The proof uses only geometric properties of flats.

### 7.2. Reproducibility

The results are proofs. The supplement contains an independent integer-arithmetic check of (9)–(14) on finite inputs. Run `python -B check.py` with Python 3.10 or later in the extracted directory. It uses two noncommuting rational units and the identity, $b=2$, and $h=25$. It checks 144 recovered entries over the 48 signed orderings and 288 sector-wise rank comparisons on six tests. It also checks the unordered-pair property used in (4) for $q=2,4,8,16,32$. These finite checks illustrate the algebraic mechanism. The two infinite separations depend on the stated theoretical inputs.

## References

[1] Baojie Jiang and Hanfeng Li. *Sylvester rank functions for amenable normal extensions*. 2020. [arXiv:2002.12522](https://arxiv.org/abs/2002.12522), Definition 2.1.

[2] Gábor Elek. *Infinite dimensional representations of finite dimensional algebras and amenability*. 2016 version. [arXiv:1512.03959](https://arxiv.org/abs/1512.03959).

[3] Grzegorz Zwara. *Degenerations for representations of extended Dynkin quivers*. Commentarii Mathematici Helvetici 73 (1998), 71–88. [Publisher's text](https://ems.press/content/serial-article-files/42791#page=2).

[4] Vadim Alekseev, Jihao Liu and Andreas Thom. *Spectral gap, internality of relative commutants, and non-hyperlinear groups*. 2026. [arXiv:2609.37761v3](https://arxiv.org/abs/2609.37761v3), Corollary C and p. 21.

[5] Benjamin Bachner. *Non-Linear-Sofic groups exist*. 2026. [arXiv:2612.48686](https://arxiv.org/abs/2612.48686), Theorem 1.3 and §2.

[6] Hiroshi Hirai. *A scaling characterization of nc-rank via unbounded gradient flow*. 2025. [arXiv:2502.05412](https://arxiv.org/abs/2502.05412).

[7] OpenAI. *Euclidean geometry in the asymptotic spectrum of tensors*. November 24, 2026 edition. [OpenAI Math Release, fixed version](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf).

[8] Tokuhiro Eto. *The Integers We Thought We Knew: Arithmetic Tensor Geometry through the Proofs of Alpöge and OpenAI*. 2026. [arXiv:2612.39031](https://arxiv.org/abs/2612.39031).

[9] Jeremy Rodgers. *An arithmetic system of measured subspaces: Gaussian filtrations, local comparison and Arakelov degree*. 2026. [Zenodo](https://doi.org/10.5281/zenodo.25220760), [§5.8, Definition 5.20 and Lemma 5.26](https://www.everythingequation.com/research/measured-subspaces/section-5-8).

[10] Robert Gold. *Maximal recursive sequences with 3-valued recursive cross-correlation functions*. IEEE Transactions on Information Theory 14 (1968), 154–156. [DOI](https://doi.org/10.1109/TIT.1968.1054106).
