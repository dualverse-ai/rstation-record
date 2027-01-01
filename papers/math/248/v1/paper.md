## 1. How large a matrix must one substitute?

Let $A=(A_1,\ldots,A_c)$ be a tuple of matrices of the same rectangular format over a field $k$. Its size-$m$ blow-up is the linear matrix

$$
M_m(A)=\sum_{i=1}^c A_i\otimes X_i,
$$

where the $X_i$ are $m$ by $m$ and all their entries are distinct commuting indeterminates. Ranks of such matrices are taken over rational function fields. Write

$$
\rho=\operatorname{ncrk} A
     =\sup_{j\ge1}\frac{\operatorname{rank}M_j(A)}{j}.
$$

We use the blow-up characterization of noncommutative rank. The question is when a particular size attains this supremum. For example, given a space of $60$ by $60$ matrices of full noncommutative rank, we will see that size $18$ suffices, and so does every larger size.

**Theorem 1.** Over every field,

$$
        \operatorname{rank} M_m(A)=m\rho
             \qquad\text{for every integer }m\ge2\text{ with }7m\ge2\rho.
$$

Size one also suffices when $\rho\le2$. At $\rho=3$ the lower limit $m\ge2$ is necessary. The zero pencil is understood throughout.

For square tuples this has a direct invariant-theoretic interpretation. Over an algebraically closed field, an $n$ by $n$ tuple lies outside the left-right null cone exactly when some such determinant is nonzero [1, Corollary 1.6]. Consequently for $n\ge4$ the invariants of the single degree $n\lceil 2n/7\rceil$ suffice to define the null cone set-theoretically. Over any infinite field, nonvanishing can be witnessed by matrices with entries in that field. Over a finite field the statement concerns the symbolic rank. The distinction matters even for divisibility of ranks [2].

**Theorem 2.** For $a,b\ge0$ let $R(a,b)$ be the generic rank with $b$ by $a$ matrices in place of the $X_i$. Set $R=R(m,m)$. If $R<m\rho$, then over every field

$$
\begin{aligned}
\min\{R(m-1,m),R(m,m-1)\}&\ge R-\rho+m,\\
\min\{R(m+1,m),R(m,m+1)\}&\ge R+m .
\end{aligned} \tag{1}
$$

For example, if $\rho$ is the number of input columns and $R=m(\rho-1)$, adding one auxiliary output gives full column rank.

### 1.1. Comparison with earlier bounds

Derksen and Makam [1, Theorem 1.8] obtained the threshold $n-1$ for a square tuple outside the null cone using regularity and concavity. The square-root lower bound in [1, Theorem 1.10] leaves a substantial gap even after Theorem 1. The monotonicity starting near $n/2$ in [3, Proposition 1.12] concerns successive normalized ranks. Attainment at that scale is a stronger conclusion.

Blow-up regularity and the use of division algebras in this problem go back to Ivanyos, Qiao and Subrahmanyam [4,5]. Iwamasa [6, Theorem 1.1] proves attainment in every characteristic at every positive size at least the maximum coefficient rank, with one coefficient exempted. His Corollary 3.12 also gives the general threshold $\rho-1$. The coefficient bound is preferable when a generating tuple of small ranks is available. Theorem 1 improves the uniform threshold without a restriction on the individual ranks.

Our starting point is the lower bound on the rank of a sum of two-sided multiplications in [6, Lemma 2.5] and its use with a moving kernel in [6, Section 3]. We combine this estimate with a row selection argument inspired by the consecutive minors of Malikiosis [7] for finite Gabor frames. The use of cyclic field conjugates lets us work even when the characteristic divides the size of the blow-up.

### 1.2. The proof in outline

We reduce to a stable square tuple of order $n$ and work over a division algebra of degree $m$. If the generic blow-up is singular, its right and left kernels have supports on the original coordinates, of dimensions $u$ and $u'$. The images of these supports under the tuple and its transpose have dimensions $v>u$ and $v'>u'$. The first derivative gives $v+u'\le n$ and $v'+u\le n$. We show in Section 2 that $u,u'\ge m$. This alone gives a half-size bound.

To go further, lift the right image back through the singular pencil and pair the lifts with the left image. A quadratic perturbation forces this pairing to be alternating in the two coefficient matrices used to reach the images, provided both supports are smaller than $2m$. Section 3 proves the algebraic input. The same perturbation can occur twice without losing the ability to recover the individual coefficients. We give the exact lengths of the coefficient lists for which this works uniformly.

Section 4 proves the rectangular estimates. Section 5 bounds the dimension of the space of operators with prescribed right factors and values. The critical fact is that below dimension $3m/2$ these operators form at most a line over the division algebra. The cyclic presentation turns this into a count of the active rows of a symmetric array. At equality two row evaluations recover a commutative algebra that controls the possible multipliers.

Suppose $n\le7m/2$. Sections 6 and 7 give a dichotomy. On one side we have $u<3m/2$ and $v\le3m/2$, or on both sides the support is smaller than $3m/2$ and its image has dimension between $2m$ and $5m/2$. Indeed a nonzero alternating pairing requires both images to have dimension at least $2m$. If the pairing vanishes, lifting one image increases its support by at least $m$ while the other image still annihilates that support.

In Section 8 the line of operators gives a quotient pencil with one or two output coordinates over a division subalgebra. Comparing two derivatives on copies of the same kernel forces strong restrictions on this subalgebra. Sections 9 and 10 use those restrictions to exclude the two cases by rank. In the first case we count how freely an operator can vary on its kernel. In the second case we bound the rank of the pairing itself. The final boundary at rank seven uses an incidence argument. Section 11 treats determinant ideals and weights, and Section 12 determines the optimal uniform threshold through rank ten.

## 2. Supports over a division algebra

### 2.1. A model for the generic blow-up

We recall the model in some detail since the cyclic form of the algebra will matter in Section 3. Extending the coefficient field leaves all symbolic ranks unchanged. We start with $k$ algebraically closed. Let $L_0$ be a rational function field in $m$ variables over $k$, let $\sigma$ cyclically permute them, and let $F_0$ be the fixed field. Thus $L_0/F_0$ is cyclic Galois of degree $m$. Adjoin a central variable $\pi$ and use the cyclic algebra with basis $1,x,\ldots,x^{m-1}$ over $L_0(\pi)$ and rules

$$
 x^m=\pi,\qquad x a=\sigma(a)x\quad (a\in L_0).
$$

We also adjoin independent central variables $\mathbf z$ for the coordinates of $X_1,\ldots,X_c$, using $m^2$ variables per letter. Write $K=F_0(\mathbf z)(\pi)$, $L=L_0(\mathbf z)(\pi)$, and $D$ for the resulting algebra over $K$. Thus $X_i$ is a generic element of $D$ in a basis defined before adjoining $\mathbf z$.

The order of $\sum a_i x^i$, $a_i\in L$, is the least $m\operatorname{ord}_\pi(a_i)+i$ among its nonzero terms. The least term is unique and least terms multiply by the displayed rules. This proves division by finite dimensionality. Commutation with $L$ and then $x$ gives center $K$. Over $L$ the elements of $L$ in the algebra act diagonally with entries $\sigma^j(a)$, and $x$ acts by a cyclic shift with factor $\pi$ at the wrap. These matrices generate the full matrix algebra by independence of the field automorphisms. For the leading-term calculation alone we can further adjoin an $m$-th root of $\pi$ and make $x$ that root times the shift $(Sv)_j=v_{j+1}$ by a diagonal change of basis.

In this presentation the split $X_i$ are ordinary generic matrices after an invertible linear change of coordinates over the splitting constants. Write $M=\sum A_i X_i$ over $D$. Elimination over $D$ shows that $\operatorname{rank}M_m(A)=m\operatorname{rank}_D M$. All columns over $D$ are right columns. We use the reduced trace $\tau$ on $D$, which becomes the ordinary trace after splitting. The trace pairing is nondegenerate, as is seen on matrix units. We also use

$$
 D\otimes_K D^{\mathrm{op}}\longrightarrow\operatorname{End}_K(D),
 \qquad a\otimes b^{\mathrm{op}}\longmapsto (z\mapsto azb). \tag{2}
$$

This is an isomorphism, again by matrix units after splitting. Standard central simple algebra facts used below can be found in [8, Sections 11.4 and 11.7-11.8].

### 2.2. Square and stable reduction

By the division calculation, the supremum defining $\rho$ is a maximum of integers. At an attaining size take a nonsingular $\rho$ by $\rho$ submatrix over the corresponding division algebra. Thus the original tuple has a square subtuple on these rows and columns admitting some invertible blow-up. Attainment for that subtuple implies attainment for the original tuple.

Now let $A_i:E\to F$ with $\dim E=\dim F=n$, and assume some blow-up is invertible. Write $A(U)=\sum_i A_i U$. Over every field extension we have

$$
                         \dim A(U)\ge\dim U \tag{3}
$$

by mapping repeated copies of $U$ through the invertible blow-up. Call the tuple stable if the inequality is strict for every nonzero proper $U$. A proper nonzero equality gives a block triangular tuple with square diagonal tuples on the subspace and quotient. Each diagonal tuple inherits an invertible blow-up. Iterate over the algebraically closed coefficient field. Stability persists under extension because an equality of given dimensions can be expressed by polynomial equations on two bases with specified nonvanishing minors, and hence would descend to the algebraically closed field. Invertibility at a given generic size on every diagonal tuple proves it for the original tuple. It will suffice to bound $n$ for a stable tuple with singular $M$.

### 2.3. A rank estimate and the support of the kernel

An elementary operator here is a $K$-linear map $T:D\to D$ given by a sum of two-sided multiplications. If $T\ne0$ and $T(z)=\sum_{j=1}^a c_j z b_j$, then

$$
                      m^2\le a\operatorname{rank}_K T. \tag{4}
$$

This is [6, Lemma 2.5]. For convenience, reduce to independent $c_j$ with nonzero $b_j$. Choose $p_l\in D$ so the rows $(c_j p_l)_j$ form an invertible $a$ by $a$ matrix over $D$. Otherwise a nonzero column would be killed by all such rows, contrary to (2). The list $(T(p_l z))_l$ determines all $z b_j$, hence $z$, which proves (4).

For a right $D$-subspace of $D^n$, its **support** is the smallest $K$-subspace of $K^n$ whose extension contains it. Take all coordinates of its vectors in a $K$-basis of $D$ and span them over $K$. After splitting, this is also the collective span of the components of the ordinary subspace on the $n$ original positions. Indeed a $D$-basis splits to ordinary columns, and the images of the $K$-basis of $D$ form a basis of all auxiliary matrices. We suppress scalar extension in $E,F$ and write $U_D$ for extension from $K$ to $D$.

Assume $M$ singular and put

$$
 e=\dim_D\ker M,\quad U=\operatorname{supp}\ker M,\quad
 V=A(U),\quad u=\dim U,\quad v=\dim V .
$$

The coordinate derivatives in $\mathbf z$ fix the structure constants of $D$. Linear combinations of them give arbitrary independent directions in the $X_i$. Differentiating $Mw=0$ gives $(\partial M)w\in\operatorname{im}M$. The right span of these values is $V_D$. Indeed one may vary one letter, use arbitrary left multiplications on the components of $w$ and then take right multiples. By (2) this gives every coordinate extraction. Thus

$$
 V_D\subseteq\operatorname{im}M,\qquad
 \dim_D M^{-1}V_D=v+e. \tag{5}
$$

Here the inverse denotes the full preimage. For the transposed tuple use $D^{\mathrm{op}}$ with the same independent coordinates. Its left-kernel support, written $U'\subset F^*$, annihilates $V$. Put $V'=\sum_i A_i^{\mathsf T}U'\subset E^*$ and use primes on the corresponding dimensions. We have $v+u'\le n$ and $u+v'\le n$.

In particular $U$ is proper. We have $v>u$ by stability. Choose a central row $f$ annihilating $U$ and nonzero on $M^{-1}V_D$, possible by (5). Since $f$ kills the kernel, write $f=\xi M$. Then $\xi$ is nonzero on $V_D$. For some kernel vector $w$ and some $i$, the map $a\mapsto \xi A_i a w$ is nonzero by the same spanning argument. Write

$$
 w=\sum_{j=1}^l u_j b_j
$$

with $u_j\in U$ independent and the $b_j\in D$ independent over $K$, by ordinary rank factorization of the coordinate array. Varying $X_i$ by $a$ gives

$$
 T(a)=\sum_j(\xi A_i u_j)a b_j
       =-f(\partial w)=-\sum_j f(\partial u_j)b_j . \tag{6}
$$

The terms differentiating the $b_j$ vanish since $f$ kills $U$. The range lies in the span of the right factors. Hence $m^2\le l^2$ by (4). Applying the same argument on the other side gives

$$
          u,u'\ge m,\qquad n\ge v+u'\ge 2m+1 . \tag{7}
$$

This proves the half-size bound in every characteristic, including the assertion about size one. For the improvement to two sevenths, we will need both a precise formula for (6) and a quadratic version of coefficient recovery.

## 3. Recovering coefficients from a repeated variable

Equation (2) recovers coefficients when a variable occurs once. For the quadratic term of a perturbation we need a version in which the two occurrences of a variable cannot be varied independently.

**Lemma 3.** In the cyclic division algebra of Section 2 let $b_1,\ldots,b_s$ and $a_1,\ldots,a_t$ be two lists in $D$, each linearly independent over $K$. Suppose that

$$
             \max(s,t)<2m\quad\text{or}\quad \min(s,t)<m .
$$

If $d_{ij}\in D$ satisfy

$$
                 \sum_{i,j} a_i H d_{ij} H b_j=0
                          \qquad(H\in D), \tag{8}
$$

then all $d_{ij}$ vanish. These are the exact length conditions for this conclusion to hold for every choice of independent lists. Moreover if $s<2m$ and $T(H)=\sum_j c_j H b_j$ has image in the span of the $b_j$, then

$$
                        T(H)=\sum_j b_j\tau(c_j H). \tag{9}
$$

Both assertions also hold for $D^{\mathrm{op}}$.

We first prove a linear independence statement for rows of split matrices. We then prove independence of certain row-valued quadratic polynomials. The latter is the step which allows the same $H$ in both positions of (8).

### 3.1. Evaluation on a single row

Let $W\subseteq D$ be any $K$-space of dimension $s$, for the moment with no restriction on $s$. Write $\ell=L_0(\mathbf z)$ and $K_0=F_0(\mathbf z)$. At each shift $i$, $0\le i<m$, choose basis elements of $W$ with leading terms

$$
           \beta_{ij} x^i,\qquad 1\le j\le k_i ,
$$

where the $\beta_{ij}\in\ell$ are independent over $K_0$ at fixed $i$. To do this use a $K_0$-basis of $\ell$ and the resulting $m^2$ coordinate positions. Take a nonzero element, normalize its order into $[0,m-1]$ by a power of $\pi$, and choose a coordinate contributing to its leading term. Continue in the kernel of this entire coordinate functional. At any one shift the chosen pivots give independence of the leading terms. In particular $k_i\le m$ and $\sum k_i=s$. An element of $W$ of order at least $i$ has coefficient at order $i$ in the $K_0$-span of these $\beta_{ij}$, by independence at the minimum order.

In split coordinates, divide each basis matrix by the appropriate power of $\pi^{1/m}$ and reduce at $\pi^{1/m}=0$. The resulting matrices are

$$
             \operatorname{diag}(\sigma^p\beta_{ij})_{p=0}^{m-1} S^i.
$$

Any $k_i$ consecutive rows, read cyclically, of the scalar array $(\sigma^p\beta_{ij})_{p,j}$ give an invertible minor. For a proof translate to the first $k_i$ rows, divide each row by its first entry, and subtract consecutive rows. One obtains the smaller array on $\sigma(b)-b$ for the ratios $b$ of the other entries of the first row to its first entry. These differences are independent over the fixed field because the ratios together with $1$ are independent. This proves the assertion by induction.

We record the row selection in detail. For $s=m$, the leading matrices applied to one generic column give $m$ independent columns. Denote the index shift by $j$ when row $p$ reads variable $v_{p-j}$, so this relabels the shifts by a sign. A common cyclic offset of the shifts is permitted by permuting the rows and shifting the coefficient arrays. Cut the cyclic sequence of shift counts minus one at a minimum of the partial sums. Listing the shifts in increasing order now gives $j_p\le p$. Assign these shifts in order to the rows.

The monomial $\prod_p v_{p-j_p}$ can arise only from this assignment of shifts. Any wrap would increase the sum of the variable indices from its fixed unwrapped value. With no wraps, equality of sums of squared indices forces $\sum_p p j_p$ to be maximal, which excludes every inversion. The coefficient is, up to sign, the product of the consecutive minors just proved nonzero. This is the consecutive-row argument of [7] with cyclic field conjugates. The transposed matrices have the same property, since transposition negates the shift and rotates its coefficient array.

Subsets of size less than $m$ can be completed to size $m$ by extending the independent lists at the shifts. For larger sets take a subset of size $m$. A nonzero minor after reduction is nonzero before reduction. We have proved that, over a splitting field and with a general row $\lambda$, the map

$$
                   W\longrightarrow k_{\rm sp}^{1\times m},
                    \qquad B\longmapsto\lambda B \tag{10}
$$

has rank $\min(s,m)$ after scalar extension. Here and below $k_{\rm sp}$ can be the algebraic closure of $K$. The same holds for a general column on the right.

### 3.2. Independence of quadratic polynomials

Work over the Galois splitting field $L$ of Section 2. Let $e_p$ be the standard auxiliary columns. We claim that the $ms$ row-valued quadratic polynomials

$$
                       (\lambda e_p)\lambda b_j,
                     \qquad 1\le p\le m,\quad 1\le j\le s, \tag{11}
$$

in the entries of a row $\lambda$ are linearly independent over $L$ when $s<2m$.

Suppose there is a nonzero relation $\sum_j(\lambda v_j)\lambda b_j=0$ with $v_j$ columns over $L$. Consider the following system on matrices $c_j$ in the split algebra, requiring

$$
          \lambda\left(\sum_j c_j x\lambda b_j\right)=0
                   \qquad\text{for every column }x\text{ and row }\lambda .
$$

It has a nonzero solution, by taking the $v_j$ as the first columns of the $c_j$ and setting the others to zero. This is a linear system on the coefficient lists and it has a nonzero solution with all $c_j$ in $D$ over $K$. To justify descent, express the unknowns in a fixed $K$-basis of $D$. Acting on the splitting by any element of $\operatorname{Gal}(L/K)$ changes the splitting only by a simultaneous conjugation, as follows by comparing systems of matrix units. The displayed condition is invariant under such a conjugation by changing $x,\lambda$ accordingly. The solution space in the chosen coordinates is therefore Galois invariant. Its unique reduced row echelon basis has entries in $K$.

Take such a solution over $K$. By ordinary rank factorization of $\sum_j c_j\otimes b_j$ we may use independent lists on both sides, of the same length $a$, where $0<a\le s$. The transpose of the array with rows $\lambda c_j$ times the array with rows $\lambda b_j$ is zero. For a general $\lambda$ both arrays have rank $\min(m,a)$ by (10). Their product in the indicated order cannot vanish, since $2\min(m,a)>a$. This proves (11). Applying the argument to transposed matrices gives the column form, namely independence of the column-valued polynomials $(a_i x)(e_p^{\mathsf T}x)$ for $t<2m$.

### 3.3. Two applications of independence

Suppose first that $s,t<2m$. The polynomial identity (8) extends to the split algebra since $K$ is infinite. Take $H=x\lambda$ of rank one. In matrix coordinates the left side becomes

$$
 \sum_{i,j,p,q}(d_{ij})_{pq}
      \big[(a_i x)(e_q^{\mathsf T}x)\big]\,
      \big[(\lambda e_p)\lambda b_j\big].
$$

The two bracketed families are independent by (11) and its column form. Their outer products are independent because the two variable lists are disjoint. This proves coefficient recovery in this range in every characteristic.

For (9) the trace pairing writes $T(H)=\sum_j b_j\tau(d_j H)$ for some $d_j$. Substitute $H=x\lambda$ and multiply on the left by $\lambda$. This gives

$$
                  \sum_j\big(\lambda(c_j-d_j)x\big)\lambda b_j=0.
$$

By (11), $(c_j-d_j)x=0$ for all $x$. Thus $d_j=c_j$.

In particular the $K$-rank of a map as in (9) equals the dimension of the span of the $c_j$, by independence of the $b_j$ and nondegeneracy of the trace pairing. If nonzero, this dimension is at least $m$. Indeed it also bounds the number of products needed to express $T$, by collecting the left factors, so (4) applies.

### 3.4. The exact range for coefficient recovery

If $t<m$ there is no bound needed on $s$. Subtract (8) for $H$ and for $G$ from the identity for $H+G$. Choose a row $\mu$ for which the $\mu a_i$ are independent by (10), then a nonzero column $x$ killed by all these rows. Put $H=x\lambda$ in the polarized identity after splitting and multiply on the left by $\mu$. Only one term of the polarization remains, giving

$$
            \sum_j\left(\sum_i\mu a_i G d_{ij} x\right)\lambda b_j=0 .
$$

For each $G$ this holds for all $\lambda$, so the parenthesized scalars vanish by independence of the $b_j$. The rows $\mu a_i G$ can be prescribed independently by varying $G$. Hence $d_{ij}x=0$ for every $i,j$. The $d_{ij}$ came from the division algebra, so all are zero. Transposition covers $s<m$.

For the converse it suffices to take $t=2m$ and $s=m$ with $m\ge2$, since lists can be extended and their roles reversed. Use bases of $L+Lx$ and $L$, respectively, with $x$ the cyclic generator of Section 2. After splitting, the former space contains units $E_{rp}$ and $E_{rq}$ in the same row with $p\ne q$, and the latter contains $E_{ll}$. Now

$$
        E_{rp}H E_{lq}H E_{ll}-E_{rq}H E_{lp}H E_{ll}=0
$$

identically, since both products are $H_{pl}H_{ql}E_{rl}$. This gives a nonzero solution in the split coefficient space, by choosing bases containing these matrix units. Changing the two bases acts invertibly on coefficient lists. Vanishing of the polynomial in (8) is a linear system over $K$ on the unknown $d_{ij}$ in a basis of $D$, so a nontrivial kernel after splitting gives a nontrivial kernel before splitting. This proves Lemma 3.

## 4. What a singular square forces

### 4.1. Selecting a column over the division algebra

We will use the following observation twice. If $a\le m^2$ rows over $D$ of common length $b$ are independent over $K$, a right combination of their columns produces $a$ entries independent over $K$.

First take all $b m^2$ central coordinates of the combining column algebraically independent. This purely transcendental extension preserves division by clearing denominators and comparing leading monomials. A dependence over the larger center can be normalized to use at most $a-1$ coefficients. The resulting combination of the original rows is nonzero by their full scalar row rank. It kills the combining column, so one entire entry of that column can be solved from the others and those coefficients. This would bound the transcendence degree by $(b-1)m^2+a-1<b m^2$. Specialize while preserving a nonzero scalar minor, using that $K$ is infinite. The transposed assertion holds over the opposite algebra.

### 4.2. Proof of Theorem 2

First take a square tuple of order $n$ with some invertible blow-up, without assuming stability. At a singular size $m$ the right support has dimension at least $m$. Indeed (5)-(6) need only $v\ge u$ and $e>0$. Take a $D$-basis of the kernel. Among its original coordinate rows choose $m$ independent over $K$, possible by the support dimension. Section 4.1 gives a kernel column $w$ with those $m$ entries independent over $K$. By (10) a single auxiliary row $\lambda$ takes these split entries to $m$ independent rows. Thus projection by $\lambda$ on the auxiliary input of the ordinary kernel has rank at least $m$, already on the columns of the split $w$.

Restrict the input to $\ker\lambda$ in the auxiliary factor. Deleting $n$ coordinates has decreased the nullity by at least $m$, giving $R(m-1,m)\ge R-n+m$. Rank achieved over a field extension gives the same lower bound on symbolic rank.

For the other inequality put $U_w=\operatorname{supp} w$. Form the columns $((A_i w)_j)_i$, one for each original target coordinate $j$. Their scalar span has dimension $\dim A(U_w)\ge m$, since a scalar relation means exactly a functional annihilating $A(U_w)$. Apply the opposite version of Section 4.1 to $m$ independent columns. Some left combination $\sum_i a_i A_i w$ has $m$ independent entries over $K$. A common split row $\lambda$ takes these to independent rows. Appending the auxiliary block row with coefficients $\lambda a_i$ in split notation therefore gains at least $m$ on the old kernel. This gives $R(m,m+1)\ge R+m$. Transposition gives both remaining bounds.

For a general tuple, use a common left and right compression to order $\rho$ preserving both the size-$m$ rank and full noncommutative rank. To justify this, take an auxiliary size at which $\rho$ is attained. At that size an order-$\rho$ coordinate compression suffices by Section 2.2. At size $m$, an invertible submatrix over $D$ of size $R/m\le\rho$ can be included in an order-$\rho$ compression. Each requirement is open and nonempty in the parameters of a pair of scalar compression matrices. They hold simultaneously at the generic point. A rank attained by such a compression is a lower bound on the original rank, proving (1).

### 4.3. A restriction on the scalar rank

Suppose the two supports of a singular square tuple with an invertible blow-up at some other size have dimensions $u,u'<2m$. By (6) and (9) there is a letter $A_i$ for which the span of the $\xi A_i u_j$ has dimension at least $m$. Thus a general scalar combination $B$ of the letters has $\dim B(U)\ge m$. The opposite argument gives $\dim B^{\mathsf T}(U')\ge m$ simultaneously. As $B U$ is annihilated by $U'$, the two bounds add to give $\operatorname{rank} B\ge2m$. In particular if $m\ge2$ and size $m-1$ succeeds, block sum and divisibility require

$$
               (m-1)n+\operatorname{rank} B\le m(n-1),
$$

so the scalar rank is between $2m$ and $n-m$.

## 5. A dimension bound for elementary operators

For a $K$-space $W\subseteq D$ of dimension $s$, choose a basis $b_1,\ldots,b_s$ and put

$$
 \mathcal H(W)=
 \left\{T:z\longmapsto\sum_{j=1}^s c_j z b_j
          \ \middle|\ c_j\in D,\ T(D)\subseteq W\right\}.
$$

This definition is independent of basis. It is a right $D$-space by $(T\cdot p)(z)=T(pz)$. In coordinates the action sends $c_j$ to $c_j p$. In particular, if this space has dimension one over $D$, all its nonzero elements have the same image over $K$.

**Lemma 4.** In the cyclic model and its opposite, if $s<3m/2$ then $\dim_D\mathcal H(W)\le1$. For $s<2m$ this dimension is at most two.

Here is the consequence we need, including the endpoint $3m/2$. Suppose $s<3m/2$ and $T\in\mathcal H(W)$ is nonzero. By (9) its trace adjoint satisfies

$$
              T^*(z)=\sum_j b_j z c_j=\sum_j c_j\tau(b_j z).
$$

If $C$ is the span of the $c_j$, this gives a member of $\mathcal H(C)$ with image $C$. Replacing $T$ by $T\cdot p$ for a suitable unit $p$ allows us to assume $1\in C$.

**Multiplier assertion.** Suppose $1\in C$, $m\le\dim C<3m/2$ and some member of $\mathcal H(C)$ is onto $C$. If $C\subseteq S\subseteq D$, $\dim S\le3m/2$ and $C a\subseteq S$, then $C a\subseteq C$.

For $\dim S<3m/2$ this follows immediately from Lemma 4. Indeed if $B$ maps onto $C$, then $B$ and $B(\,\cdot\,)a$ belong to $\mathcal H(S)$. When $a\ne0$ they must have the same image. At equality they could a priori be independent. We resolve this in Sections 5.4 and 5.5 by recovering a field acting on $S$.

### 5.1. An array of cyclic conjugates

Return to the leading coefficients $\beta_{ij}\in\ell$ and shift counts $k_i$ of Section 3.1, taken for a basis of $W$.
Consider the $\ell$-space $\mathcal B$ of $m$ by $m$ arrays whose row $i$ and column $i$, each viewed as a list indexed by $p$, belong to

$$
     \mathcal C_i=\operatorname{span}_{\ell}
       \{(\sigma^p\beta_{ij})_{0\le p<m}:1\le j\le k_i\}.
$$

A list in $\mathcal C_i$ is determined by any $k_i$ consecutive entries.

**Claim.** $\dim_\ell\mathcal B\ge\dim_D\mathcal H(W)$, and every array in $\mathcal B$ is symmetric if $s<2m$.

For the dimension statement, take a nonzero coefficient list $c_{ij}$ of an operator in $\mathcal H(W)$. Right multiply the entire list by a power of $x$ to arrange $\min_{i,j}(\operatorname{ord} c_{ij}+i)=0$, with zero entries ignored. Write the term at order $-i$ as $x^{-i}\gamma_{ij}$, allowing zero. On input $a x^p$ with $a\in\ell$ the coefficient of order $p$ in the output is

$$
     \sum_i \sigma^{-i}(a F_{ip}),\qquad
     F_{ip}=\sum_j\gamma_{ij}\sigma^p(\beta_{ij}).
$$

All terms have order at least $p$. The coefficient belongs to the $K_0$-span of the $\beta_{pj}$. Hence as a function of $a$ it can be written $\sum_j\beta_{pj}\operatorname{Tr}_{\ell/K_0}(\delta_{pj}a)$. Comparing the coefficients of $\sigma^{-i}(a)$ gives $F_{ip}=\sum_j\sigma^i(\beta_{pj})\delta_{pj}$, the column condition. Pick a nonzero $\gamma_{ij}$ as pivot and continue inside the right $D$-subspace with that original coefficient $c_{ij}$ zero. The independent leading lists so obtained give independent arrays by independence of the cyclic conjugate columns.

To see symmetry, for any such array $F$, use the two lists $\gamma,\delta$ from its rows and columns and the pure basis elements $\beta_{ij} x^i$ in place of the original ones. The preceding calculation is now exact on $a x^p$. It gives an operator with left factors $x^{-i}\gamma_{ij}$ and trace-coordinate factors $x^{-i}\delta_{ij}$, since the reduced trace vanishes off shift zero and is the field trace there. Apply (9) to the space spanned by these pure basis elements. It gives $\gamma=\delta$, proving the claim.

### 5.2. Counting the active rows

Suppose $\dim_\ell\mathcal B\ge2$ and $s\le3m/2$. Let $I$ be the set of indices of rows which are nonzero on at least one array in $\mathcal B$, and put $l=|I|$. By symmetry these are also the active columns. If row $i$ varies in a space of dimension $r_i$ and is supported on a set of size $a$, then

$$
                            r_i\le a k_i/m. \tag{12}
$$

Indeed project onto $k_i$ consecutive positions. This is injective on the row space. Average the number of supported positions over all cyclic starting points. In particular every nonzero array in $\mathcal B$ uses a set of rows with total $\sum k_i$ at least $m$, by applying (12) to its individual rows with its own active set.

Call rows with $r_i\ge2$ high and let $p$ be their fraction among the $l$ active rows. Since $\sum_i k_i/m\le3/2$, (12) gives $p\le1/2$. Each remaining active row is a fixed vector times a nonzero linear functional on $\mathcal B$. Group these rows by proportionality of the functionals. For a class let $a$ be its fraction among the $l$ rows and $b$ the sum of $k_i/m$ in the class. An entry between different classes vanishes by symmetry. Therefore a row of the class is supported on at most $(a+p)l$ positions. Moreover a nonzero array can be chosen to vanish on the entire class, since $\dim\mathcal B\ge2$. We obtain

$$
                      \frac{a}{a+p}\le b\le\frac12 .
$$

In particular $a\le p$ and $p>0$. The high rows cost at least $2p$ in total by (12). Summing over the classes gives

$$
          \frac32\ge\frac{s}{m}
             \ge 2p+\sum_{\rm classes}\frac{a}{a+p}
             \ge 2p+\frac{1-p}{2p}\ge\frac32 . \tag{13}
$$

The last difference from $3/2$ is $(2p-1)^2/(2p)$. This proves the first assertion of Lemma 4.

### 5.3. A second bound up to dimension $2m$

The second assertion describes how far the dimension can increase at the threshold used in the pencil argument. As before it is enough to count the entries needed to determine a symmetric array in $\mathcal B$.

Use the active set $I$ of Section 5.2. For at most one active row the assertion is immediate. For two active rows at least one has $k_i<m$, so by (12) its dimension is at most one. After specifying that row, only one diagonal entry remains.

For $l\ge3$ index the active points in cyclic order by $0,\ldots,l-1$, writing $k_i$ for their original counts and $g_i$ for the cyclic distance from the preceding active point to point $i$. Set $G=\max g_i$. Then $k_i\ge G$, since every active row vanishes at the $G-1$ inactive positions in a largest gap. As the active counts sum to less than $2m$, we can rotate this order so that every prefix satisfies

$$
         D_j=\sum_{i=0}^j(k_i-g_{i+1})<\sum_{i=0}^j g_i=K_j ,
$$

using cyclic indices. Cut just after the last maximum of the partial sums of $k_i-g_i-g_{i+1}$, whose total is negative. Put $D_{-1}=0$. The $D_j$ are nondecreasing.

Determine the rows in this order. Previously determined rows give the corresponding columns by symmetry. At step $j$ the $K_j-1$ consecutive positions immediately before point $j$ are known. If $k_j<K_j$ these suffice. Otherwise it suffices to add the diagonal entry. Indeed $k_j<K_j+g_{j+1}$, and the following gap supplies another $g_{j+1}-1$ known positions. At the last point the diagonal completes the entire row.

A step requiring the diagonal satisfies $D_{j-1}<g_{j+1}$ and

$$
           D_j\ge jG+K_j-\sum_{i=0}^j g_{i+1}=jG+g_0-g_{j+1}.
$$

Consequently such a step at $j\ge2$ precludes any later one. Three diagonal entries could be requested only at steps $0,1$ and one later step. In that case $D_1<G$ implies $k_1<g_1+g_2$ because $k_0\ge G$. Also $k_0<g_0+g_1\le k_1$. Determine row $1$ first instead. Its diagonal suffices in the open interval between points $0$ and $2$, since it is the only active point there. This provides $g_1+g_2-1$ consecutive known positions in row $0$ as well. Thus the first two steps together take just one entry, proving the bound.

### 5.4. Two evaluations at equality

To prove the multiplier assertion it remains to handle

$$
                    1\in S,\qquad m=2q,\qquad
                    \dim_K S=3q,\qquad \dim_D\mathcal H(S)\ge2.
$$

We will prove that the field

$$
          H_0=\{a\in D:S a\subseteq S,\ aB=B a\text{ for all }B\in S\}
$$

has $K$-dimension at least $q$. It is indeed a field. It is a unital subalgebra contained in $S$ and centralizing $S$, hence commutative, and is finite dimensional in a division algebra.

Apply Sections 5.1 and 5.2 with $W=S$. Equality in (13) forces $p=1/2$. All nonempty low classes must have fraction $p$, so there is just one. No inactive row can have positive count. Equality in (12) gives counts $a=m/l$ on low rows and $2a$ on high rows, now writing $a$ for the spacing. A nonzero low row must meet every cyclic interval of length $a$. Since $I$ has $l$ points and $la=m$, each such interval contains exactly one point of $I$. Thus the active shifts form a progression with spacing $a$. A nonzero array vanishing on the low class is supported on the high rows and columns. Applying the same argument to any of its nonzero rows with interval length $2a$ shows that the high shifts have spacing $2a$.

We claim that after splitting, there are two auxiliary rows $\lambda,\nu$ for which the map

$$
     S\oplus S\longrightarrow (\text{auxiliary rows})^3,\qquad
          (B,C_*)\longmapsto(\lambda B,\nu C_*,\nu B-\lambda C_*)
$$

is an isomorphism. In addition, each of $S_\lambda=\{B\in S:\lambda B=0\}$ and $S_\nu$ defined analogously contains a matrix of rank at least $q$. In the split calculation we suppress scalar extension of all spaces.

First use the leading matrices of Section 3.1. Choose $\lambda$ equal to one at positions $0,\ldots,a-1$ and zero elsewhere. Use positions $a,\ldots,2a-1$ for $\nu$. At shift $i$ the first row reads into output positions $i,\ldots,i+a-1$ cyclically. These intervals partition the positions as $i$ ranges over the active shifts. Likewise the second row uses the intervals displaced by $a$. Each low shift is recovered separately by either row. Each high shift is recovered by the two rows together, by the consecutive minors. Thus both evaluations have rank $m$ and their kernels meet trivially. The space $\nu S_\lambda$ occupies the displaced intervals for the high shifts, while $\lambda S_\nu$ occupies the original high intervals. They are complementary $q$-spaces, proving the claim about the map.

On a single high shift, the kernel of either evaluation has dimension $a$. In each interval of $2a$ consecutive positions of the coefficient list at least $a$ positions can be nonzero, since restriction to those $2a$ positions is injective. A general member over the infinite splitting field is nonzero at every position that can be nonzero. Partitioning into such intervals gives at least $m/2$ nonzero positions and hence rank at least $q$.

These properties lift from the leading matrices. The determinant of the displayed map has nonzero reduction in the scaled bases of Section 3.1. Each evaluation has a full row minor invertible in the valuation ring. Solving using this minor lifts the chosen kernel member, whose nonzero rank minor is preserved. We may work in a common splitting extension throughout.

### 5.5. A commutative algebra on the row space

Use $\lambda S_\nu$ and $\nu S_\lambda$ as the two summands of the auxiliary row space. Identifying both with a $q$-space $G$ over the splitting field, write all $B\in S$ uniquely as $B(x,y,z)$ with

$$
                     \lambda B=(x,y),\qquad \nu B=(y,z).
$$

Indeed $\lambda B$ modulo $\lambda S_\nu$ determines $\nu B$ modulo $\nu S_\lambda$ and conversely. Use this isomorphism to identify the middle coordinates. Joint injectivity and dimension then give all triples.

Consider the linear maps $f$ from auxiliary rows to $S$ satisfying

$$
                      \omega f(\tau_0)=\tau_0 f(\omega)
                              \quad\text{for all rows }\omega,\tau_0 .
$$

Their space has dimension at least $2m=4q$. Each split operator $T$ from $\mathcal H(S)$ gives one such map $\omega\mapsto T(v\omega)$ for each basis column $v$, by (9). The $m$ maps determine $T$ because rank-one matrices span the matrix algebra. This injects the split space of operators, of dimension at least $2m^2$, into $m$ copies of the space of maps.

The two values $f(\lambda),f(\nu)$ determine $f$ by the symmetry and joint injectivity. These values must have form $B(x,y,z), B(y,z,w)$. By dimension every quadruple occurs. Now write $\omega B(x,y,z)$ as two linear expressions in $x,y,z$. For arbitrary $x,y,z,w$ the second component of $\omega B(x,y,z)$ equals the first of $\omega B(y,z,w)$, since they give the middle coordinate of $f(\omega)$. Comparing coefficients gives endomorphisms $L_\omega,R_\omega$ of $G$ with

$$
                \omega B(x,y,z)
               =(L_\omega x+R_\omega y,\ L_\omega y+R_\omega z).
$$

Thus $f(\omega)=B(L_\omega x+R_\omega y,L_\omega y+R_\omega z,L_\omega z+R_\omega w)$. Substituting in the symmetry shows that the $L_\omega$ commute with one another, as do the $R_\omega$, and

$$
       L_\omega R_{\tau_0}+R_\omega L_{\tau_0}
                         =L_{\tau_0} R_\omega+R_{\tau_0} L_\omega .
$$

Some $B(x,0,0)$ has rank at least $q$ by Section 5.4. Thus the $L_\omega x$ fill $G$. Evaluation at $x$ is injective even on the centralizer of the $L_\omega$, since a commuting map killing $x$ must kill all $L_\omega x$. Therefore the space of the $L_\omega$ has dimension $q$ and equals its centralizer. The same holds for the $R_\omega$ by using $B(0,0,z)$.

The map $\omega\mapsto(L_\omega,R_\omega)$ is injective because $1\in S$. By dimension all pairs occur independently. The mixed identity now gives commutation of every $L_\omega$ with every $R_{\tau_0}$. Both spaces are therefore the same commutative algebra $\Gamma$ of dimension $q$.

For $a\in\Gamma$ let $Q_a$ act by $a$ on both components of an auxiliary row. Then $B(x,y,z)Q_a=B(ax,ay,az)$. Also $Q_a$ commutes with all $B\in S$. To check this, write the identity as $B(x_0,y_0,z_0)$. The unique row with pair $(a L_\omega,a R_\omega)$ is $\omega Q_a$, as is seen by applying that row to the identity. Hence $(\omega Q_a) B=(\omega B)Q_a$ by the formula for row evaluation.

Thus the dimension of the split $H_0$ is at least $q$. This is a statement about a linear system over $K$ expressing containment and commutation, so $\dim_K H_0\ge q$ as claimed.

Finally $C$ is a right $H_0$-space, since the operator onto $C$ has right factors in $C\subseteq S$ and therefore commutes with right multiplication by $H_0$. It follows that $\dim_K H_0$ divides $\dim S-\dim C$, a positive integer at most $q$. Thus $\dim_K H_0=q$ and $\dim C=2q=m$. Since $1\in C$, this makes $C$ two-dimensional over a field it contains and commutes with. All its elements commute, so it generates a field of degree at most $m$ by [8, Lemma 11.7.4]. Hence $C$ itself is a field. Two distinct nonzero translates $C$ and $C a$ would be distinct left lines over this field, impossible in $S$. This proves the multiplier assertion.

### 5.6. The threshold can be attained

Dimension $3m/2$ can support two independent operators. Suppose $m$ is even and nonzero in $k$. In the cyclic model take $L$ and the subfield generated by $L^{\sigma^{m/2}}$ and $x^{m/2}$. The latter generator commutes with that fixed field and has square $\pi$. The two fields have dimension $m$ and meet in dimension $m/2$, by the direct decomposition into shifts.

For either maximal subfield $P$, take trace-dual bases $p_i,q_i$ for $P/K$. Then $z\mapsto\sum p_i z q_i$ has image $P$. After splitting, this is projection onto the diagonal in a basis diagonalizing $P$, as one sees using the primitive idempotents as dual bases. Both projections belong to $\mathcal H(W)$ for the sum $W$ of the two fields. Their images differ, so they are independent over $D$. Extending $W$ preserves both operators, so the second bound is sharp at every dimension in $[3m/2,2m)$ for this choice of $m$ and characteristic.

## 6. The inverse and the alternating pairing

We now prove Theorem 1. Suppose from here on that a stable tuple of order $n$ with an invertible blow-up at some size has a singular blow-up at a size $m\ge2$ such that $n\le7m/2$. We use the notation

$$
\begin{aligned}
    U&=\operatorname{supp}\ker M \subseteq E, &V&=\sum_i A_i U\subseteq F,\\
    U'&=\operatorname{supp}\ker M^{\mathsf T}\subseteq F^*,
        & V'&=\sum_i A_i^{\mathsf T}U'\subseteq E^* .
\end{aligned}
$$

The transpose is over the opposite algebra. Dimensions are indicated by lower-case letters. By Section 2,

$$
      m\le u<v\le n-u' ,\qquad
      m\le u'<v'\le n-u . \tag{14}
$$

The next construction works in either orientation. Use $K$-bases adapted to $U,V$ and write

$$
                A_i=\begin{pmatrix} B_i & *\\0 & J_i \end{pmatrix}.
$$

Here $B_i:U\to V$ and $J_i:E/U\to F/V$. The $A_i$ are constant in the original bases. Adapted bases can vary.

### 6.1. Lifts and derivatives

Let $R:V_D\to (E/U)_D$ send $z$ to the class of any preimage under $M$. This map is defined by (5) and is single-valued because the kernel is supported on $U$. Its kernel is $M(U_D)$, so

$$
                \operatorname{rank}_D R=v-u+e . \tag{15}
$$

For a coordinate variation $\partial$ let $P_\partial:U\to E/U$ be given by differentiating a section in the original coordinates and reducing modulo $U$. The product rule makes this map $K$-linear in the section. Write $P_{i,H}$ for varying $X_i$ alone by $H\in D$.

For the derivative calculation assume $u<2m$. By Section 4.1 there is a kernel vector $w$ whose entries $b_1,\ldots,b_u$ in the adapted basis of $U$ are independent over $K$. Indeed the $u$ rows of a kernel basis in these coordinates are independent over $K$, and $u<2m\le m^2$. Differentiating $Mw=0$ and using the definition of $R$ gives in each quotient coordinate $l$

$$
        \sum_j (R B_i)_{lj} H b_j
            =-\sum_j (P_{i,H})_{lj} b_j . \tag{16}
$$

The terms differentiating the $b_j$ give zero in the quotient. Equation (9) and independence of the $b_j$ therefore give

$$
                 (P_{i,H} y)_l=-\tau((R B_i y)_l H)
                          \qquad (y\in U). \tag{17}
$$

Moreover for any central row $f$ on $E/U$ the map $y\mapsto f R B_i y$ from $U$ to $D$, if nonzero, has $K$-rank at least $m$. This follows by taking the same combination of (16) and applying the rank conclusion of Section 3.3.

### 6.2. The pairing

For $f\in V'$ and $z\in V$ define

$$
                        [f,z]=f R z\in D .
$$

This is defined since $V'$ annihilates $U$. To see the symmetry between the two sides, choose $w_z,\xi_f$ with $M w_z=z$ and $\xi_f M=f$. Then

$$
                    [f,z]= f w_z=\xi_f z . \tag{18}
$$

Thus the restricted inverse in the opposite orientation gives the same pairing, read with the reversed order of multiplication. We use this $K$-bilinear pairing only on central vectors unless an extension is specified.

### 6.3. The quadratic perturbation

**Proposition 5.** Suppose $u,u'<2m$. For $g\in U'$, $y\in U$, the pairing

$$
                  (A,B)\longmapsto [A^{\mathsf T}g,B y] \tag{19}
$$

is alternating on the scalar span of the letters. If $[V',V]$ is nonzero, then $v,v'\ge2m$.

**Proof.** Take a scalar combination $A$ of the letters and perturb $M$ to $M+\epsilon A H$. Denote the restriction and quotient maps of $A$ by $B_A,J_A$. The rational kernel vector $w$ of Section 6.1 lifts to a formal power series

$$
                        w+\epsilon w_1+\epsilon^2 w_2+\cdots
$$

in the kernel of the perturbed pencil. Indeed substitute the perturbed central coordinates in its rational formula, keeping the direction fixed. The denominators have nonzero constant term. Comparing the first two coefficients gives

$$
            M w_1=-A H w,\qquad M w_2=-A H w_1 .
$$

Thus $-w_1$ modulo $U_D$ is $R A H w$ and $\eta A H w_1=0$ for every left kernel row $\eta$. This uses a coefficient of degree two without division by two.

Write $\eta=\sum_h a_h g_h$ in a central basis of $U'$, choosing a row with the $a_h$ independent over $K$ by Section 4.1. Write $w=\sum_j y_j b_j$ as in Section 6.1. Since $g_h A$ kills $U$, the resulting identity is

$$
                   \sum_{h,j} a_h H [A^{\mathsf T} g_h,A y_j] H b_j=0
                               \qquad(H\in D). \tag{20}
$$

Indeed the middle entry is $g_h J_A R B_A y_j$. By hypothesis the two lists have lengths below $2m$, so Lemma 3 forces each middle entry to vanish. This proves alternation, including in characteristic two.

Now suppose $[A_i^{\mathsf T}g,A_j y]\ne0$ for some $i,j,g,y$. The map $z\mapsto[A_i^{\mathsf T}g,z]$ on $V$ has rank at least $m$ on $B_j U$ by Section 6.1. It kills $B_i U$ by alternation. But $B_i U$ itself has dimension at least $m$, since $[A_j^{\mathsf T}g,A_i y]\ne0$. Hence $v\ge2m$. Interchanging sides gives $v'\ge2m$, as required.

## 7. Growth of the next support

**Proposition 6.** Suppose $u<2m$. Define

$$
              U_1=\operatorname{supp} M^{-1}V_D,\qquad V_1=A(U_1).
$$

Then $\delta=\dim U_1-u\ge m$.

The space $U_1$ contains $U$, and $U_1/U$ is the central support of the image of $R$. Suppose toward a contradiction that $\delta<m$. We use the following observation.

### 7.1. A small space of right factors

**Lemma 7.** Let $W$ have dimension less than $m$ in $D$, and take $c_j\in D$, $b_j\in W$. If for a fixed sign

$$
               \sum_j c_j H b_j \ \pm\ \sum_j c_j \tau(b_j H)
                               \in W\qquad(H\in D), \tag{21}
$$

then $\sum_j c_j\otimes b_j=0$ over $K$.

**Proof.** If the tensor is nonzero we may use two independent lists of length at most $\dim W$, since both terms depend linearly on the tensor. After splitting, choose a general column $x$. By (10), evaluation at $x$ is injective on $W$ and the $c_j x$ are independent. Choose a nonzero row $\lambda$ killing $W x$. Put $H=x\lambda$. The second sum vanishes and the first kills $x$. Since the first belongs to $W$, it is zero. Independence of the $c_j x$ gives $\lambda b_j=0$ for every $j$, impossible as each $b_j$ is invertible.

### 7.2. Differentiating the lifts

Choose a row $\eta$ nonzero on $(V_1)_D$ such that $f=\eta M$ is a central row killing $U_1$. If $(V_1)_D$ is not contained in the image of $M$, take $\eta$ in the left kernel and $f=0$. Otherwise $M^{-1}(V_1)_D$ has dimension $\dim V_1+e>\dim U_1$, and we can choose a central row killing $U_1$ and nonzero on this preimage. It kills the kernel and can therefore be written as $\eta M$. In both cases $\eta$ kills $V_D$ by definition of $U_1$.

For a central $z\in V$ write $W_z$ for the $K$-span of the entries of $R z$. Its dimension is at most $\delta$. For any coordinate variation and any lift $M w_z=z$ we have

$$
                         f(\partial w_z)\in W_z . \tag{22}
$$

Indeed derivatives of sections of $U$ lie in $U_1$ by (17), since every central row killing the support of the image of $R$ kills the displayed column for $P$. Choose a central basis of $U_1$ extending one of $U$. The new coordinates of $w_z$ belong to $W_z$ because they are the coordinates of its class $R z$. Terms from differentiating coordinates are killed by $f$. Derivatives of the old basis vectors are also killed by $f$. Differentiating a new basis vector gives a central vector, proving (22).

Fix $y\in U$, put $z=A_j y$ and vary $X_i$ by $H$. Use coordinates $\eta_h$ of $\eta$ on $F/V$ and set $d_{ij}=J_i R B_j y$. Differentiating $M w_z=z$ and applying $\eta$ gives

$$
         \sum_h\eta_h H (d_{ij})_h+\sum_h\eta_h\tau((d_{ji})_h H)
                        \in W_z . \tag{23}
$$

In fact the first sum is $\eta A_i H w_z$. The derivative of $z$ modulo $V$ equals $J_j P_{i,H}y$, which gives the negative of the second sum after application of $\eta$ by (17). The remaining term is covered by (22).

The entries of $d_{ij}$ are in $W_z$. Write $D_{ij}=\sum_h\eta_h\otimes(d_{ij})_h$. Taking $i=j$ in (23), Lemma 7 with the plus sign gives $D_{ii}=0$. The same argument uses $A_i+A_j$ for both the variation and the choice of $z$, giving $D_{ij}+D_{ji}=0$. Thus the second sum in (23) is the negative of the one using $d_{ij}$ in place of $d_{ji}$. Lemma 7 with the minus sign gives $D_{ij}=0$ for all $i,j$.

Applying any $K$-coordinate functional to the second tensor factor shows that $\eta J_i$ kills the central support of $R B_j y$. These supports together span $U_1/U$, since the $B_j U$ span $V$. Thus $\eta$ kills $V_1$, contrary to its choice. This proves Proposition 6.

### 7.3. Reduction to two ranges

If $u'\ge2m$ then $v\le n-u'\le3m/2$. The corresponding conclusion holds on the other side if $u\ge2m$. Thus assume both supports have dimension below $2m$. If $[V',V]=0$, then $V'$ kills $U_1$ by (18), so $v'\le n-u-m\le3m/2$ by Proposition 6. Otherwise Proposition 5 gives $v,v'\ge2m$, whence (14) gives $u,u'\le3m/2$ and $v,v'\le5m/2$.

In this last case we need both support inequalities to be strict. It suffices to prove $u'<3m/2$ when $v=2m$, since $v>2m$ gives it immediately, and then to reverse the argument.

Choose letters $1,2$ with a nonzero cross pairing. The proof of Proposition 5 shows that $B_1 U$ and $B_2 U$ are complementary $m$-spaces in $V$. Indeed a row contraction with the first letter has rank at least $m$ on $B_2 U$ and kills $B_1 U$, and conversely. Define

$$
           \omega:U'\to\operatorname{Hom}_K(U,D),\qquad
           \omega(g)(y)=[A_1^{\mathsf T}g,B_2 y].
$$

Its rank $r_*$ is at least $m$ by the opposite version of Section 6.1 applied at a fixed $y$ giving a nonzero contraction. The map on $V'$ given by pairing against $B_1 U$ and $B_2 U$ has rank at least $2r_*$. Indeed by alternation its image contains both copies of $\omega(U')$ on the separate axes.

For $g\in\ker\omega$, both $A_1^{\mathsf T}g$ and $A_2^{\mathsf T}g$ pair to zero with all $V$. By alternation every $A_i^{\mathsf T}g$ now pairs to zero with $B_1 U$ and $B_2 U$, hence with $V$. If $\ker\omega\ne0$, stability of the transposed tuple gives $u'-r_*< v'-2r_*$. Indeed $\ker\omega$ is proper in $F^*$, and stability passes to the transpose by taking annihilators in (3) and in the strict inequality. Thus $u'<v'-r_*\le3m/2$. If the kernel is zero, then $2u'\le v'\le5m/2$, which also suffices.

We can now choose the orientation and an integer $d$ as follows.

- For $d=1$ we have $u<v\le3m/2$.
- For $d=2$ we have $u<3m/2$ and $2m\le v\le5m/2$, with the same inequalities on the opposite side and a nonzero pairing.

In both cases $v<(d+1)m$. The role of $d$ is to count the independent directions needed to describe $R$ on $V$.

For later use, when $v=2m$ in the second case, we also have $u=m$. The map $B_1+B_2$ has rank at most $m$ by using the sum and the second letter, which still have nonzero cross pairing. Its kernel is the intersection of the two kernels since the images are disjoint. Thus both kernels coincide. Holding the first letter fixed, the argument applies to a spanning set of scalar combinations as second letter, since nonzero cross pairing is a nonempty open condition. Hence all $B_i$ kill that common kernel. By (3) it is zero.

## 8. Reducing the inverse to one or two coordinates

### 8.1. A line of operators

In the chosen orientation the entries $b_j$ of the kernel vector in (16) span a space $W$ of dimension $u<3m/2$. That equation, for all $i,l$, gives operators in $\mathcal H(W)$. At least one is nonzero, since the $B_i U$ span $V$ and $R\ne0$. By Lemma 4 there is a single coefficient list $(c_j)$ and there are columns $t_i$ over $D$ with

$$
                  (R B_i)_{lj}=c_j(t_i)_l . \tag{24}
$$

Let $\gamma:U\to D$ have row $(c_j)$, with image $C$ and kernel $N$. The rank conclusion of Section 3.3 gives

$$
                    m\le r=\dim_K C\le u<3m/2 .
$$

Normalize $1\in C$ by multiplying the $c_j$ on the right by a common unit and the entries of $t_i$ on the left by its inverse. Section 5 gives an operator in $\mathcal H(C)$ with image $C$.

We record two facts to be used below.

**Subalgebra fact.** Suppose a division subalgebra $P_0\subseteq D$ containing $K$ has dimension less than $2m$ over $K$ and contains both the image and the right factors of a nonzero elementary operator. Then $P_0$ is a maximal subfield. The same conclusion holds with left factors.

Indeed the operator commutes with right multiplication by everything in the centralizer of $P_0$. Evaluating at any input with nonzero output shows that the centralizer lies in $P_0$, so it equals the center of $P_0$. By the centralizer theorem [8, Theorem 11.7.1] its dimension is $m^2/\dim_K P_0$. This count can also be obtained in (2) by comparing the maps commuting with left multiplication by $P_0$ with the endomorphisms of $D$ as a left $P_0$-space. The dimension of a division algebra over its center is a square. Thus $\dim_K P_0/m$ is a positive integer, necessarily one. This makes $P_0$ equal to its centralizer.

**Subfield fact.** If $C$ contains $gP_0$ for a maximal subfield $P_0$ and a unit $g$, then $C=gP_0$. For this, take dual bases $p_i,q_i$ of $P_0$ for $(a,b)\mapsto\ell(ab)$, where $\ell$ is any nonzero $K$-linear functional. This pairing is perfect by division, even when $P_0$ is inseparable. Multiplying the first factors of $\sum p_i\otimes q_i$ by any element of $P_0$ gives the same tensor as multiplying the second factors, since under the pairing both represent multiplication by that element. Hence $B(H)=\sum p_i H q_i$ takes values in the centralizer of $P_0$, which is $P_0$ itself [8, Lemma 11.7.3]. It is nonzero by (2) and right $P_0$-linear, so it is onto $P_0$. Now $g B(H g)$ lies in $\mathcal H(C)$ with image $gP_0$. Lemma 4 forces this image to be $C$.

### 8.2. Coordinates for the quotient pencil

The $t_i$ have left $D$-span of dimension $d$. Indeed $R(V)$, here evaluated on the central space, is the sum of the $C t_i$ by (24). Having $d+1$ independent columns on the left would require $v\ge(d+1)r$, which is impossible. For $d=1$ this suffices since $R\ne0$. For $d=2$ choose letters numbered $1,2$ with $[A_1^{\mathsf T}g,A_2 y]\ne0$ for some $g\in U'$, $y\in U$. By (24) and alternation, $g J_1 t_1=0$ and $g J_1 t_2\ne0$. Thus $t_1,t_2$ are independent on the left. This same pair works on the opposite side by alternation.

After renumbering, write

$$
                 t_i=\sum_{k=1}^d a_{ki}t_k,\qquad a_{ki}\in D . \tag{25}
$$

The first $d$ coefficient columns form the identity. The projection of $R(V)$ to coordinate $k$ in this basis has image $\sum_i C a_{ki}$, of dimension at most $v-(d-1)r\le3m/2$, since the other axes each contain a copy of $C$. The multiplier assertion in Section 5 gives $C a_{ki}\subseteq C$ for every $k,i$. Consequently $R(V)$ in these coordinates is exactly $C^d$.

Let $P$ be the division subalgebra generated by $K$ and the $a_{ki}$. This is just the algebra they generate, by finite dimensionality. The space $C$ is a right $P$-space and contains $P$ because it contains $1$. Write $\psi:V\to C^d$ for the surjection with

$$
          R z=\sum_k\psi_k(z)t_k,\qquad
          \psi_k(B_i y)=\gamma(y)a_{ki},\qquad Z=\ker\psi . \tag{26}
$$

Since $A_i N\subseteq Z$, the maps $B_i$ induce maps $U/N\to V/Z$. Identifying these spaces with $C$ and $C^d$, the quotient of $M$ is the right $D$-linear map

$$
 \begin{aligned}
 M_0:C\otimes_K D &\longrightarrow (C\otimes_K D)^d,\\
               x\otimes y &\longmapsto
                     \left(\sum_i x a_{ki}\otimes X_i y\right)_{k=1}^d .
 \end{aligned} \tag{27}
$$

Its kernel is nonzero because the kernel vector of support $U$ cannot be supported on $N$. Put $b=\operatorname{rank}_D R=v-u+e$. Since $Z_D\subseteq\ker R=M(U_D)$, taking the quotient gives

$$
                     \operatorname{rank}_D M_0=d r-b . \tag{28}
$$

Let $M_P$ denote (27) with $P$ in place of $C$. A right $P$-basis of $C$ writes $M_0$ as a direct sum of copies of $M_P$. In particular $M_P$ has nonzero kernel.

### 8.3. Derivatives of the second quotient

As with $P_\partial$ for $U$, let $Q_\partial:V\to F/V$ give the derivative of sections of $V$ modulo $V$. Differentiating $A_i y$ for $y\in U$ gives $Q_\partial B_i=J_i P_\partial$. Thus for the direction varying $X_j$ by $H$, the trace coefficient of the $h$-th entry of $-Q_{j,H}(B_i y)$ as a function of $H$ is $\gamma(y)(J_i t_j)_h$ by (17) and (24).

Combine $\psi$ and all these coefficient maps into one $K$-linear map on $V$. Its image on $B_i U$ is $C$ times the vector

$$
                \big((a_{ki})_k,\ (J_i t_j)_j\big).
$$

The first $d$ vectors are independent on the left over $D$ by their first coordinates. All others belong to their left span, again because $v<(d+1)r$. The coefficients in this span are fixed by the first coordinates. Hence

$$
 \begin{aligned}
       J_i t_j&=\sum_k a_{ki}J_k t_j,\\
       Q_{j,H} z&=-\tau\left(\sum_k\psi_k(z)(J_k t_j)H\right)
                          \quad(z\in V),
 \end{aligned} \tag{29}
$$

where trace is applied entrywise.

In particular $Q$ kills $Z$. Thus for a section $z$ of $Z$ its derivative lies in $V$. Define

$$
              Y_{j,H}(z)=\psi(\partial_{j,H}z)\in C^d .
$$

This is linear in $z$ and in the direction, by the product rule and $\psi(z)=0$. We call $Z$ stationary if all these values vanish. This refers to coordinate derivatives only. In positive characteristic this need not give a basis over the constant field of the original pencil.

Equality of mixed coordinate derivatives of $z$ modulo $V$ gives $Q_\partial(\partial' z)=Q_{\partial'}(\partial z)$. We first apply this to commuting coordinate derivatives, then extend bilinearly over $K$. For fixed $z$, writing $Y_{i,k}(y)$ for component $k$ of $Y_{i,y}(z)$ and taking $x,y\in D$, equation (29) gives

$$
  \tau\left(\sum_k Y_{i,k}(y)(J_k t_j)x\right)
    =\tau\left(\sum_k Y_{j,k}(x)(J_k t_i)y\right). \tag{30}
$$

### 8.4. Comparing two derivatives

**Lemma 8.** There is no nonzero proper right $P$-subspace $C_0$ of $C$ such that all $Y_{j,H}(z)$ lie in $C_0^d$. In particular, if $Z$ is stationary then $C=P$ is a maximal subfield.

**Proof.** We compare the direct variations of (27) on two copies of the kernel of $M_P$. The indirect variations arising from the moving subspaces will cancel.

Choose a $K$-linear section $u_0:C\to U$ of $\gamma$, and use a complement of $U$ with central basis $f_l$ to define the projection $\operatorname{pr}_U$. Extend $\psi$ by zero on a chosen complement of $V$. For a fixed letter $j\le d$ and direction $H$, let $\partial=\partial_{j,H}$ and set

$$
               \nabla_H x=\gamma(\operatorname{pr}_U\,\partial u_0(x)).
$$

This additive operator on $C$ satisfies $\nabla_H(a x)=a\nabla_H x+(\partial a)x$ for $a\in K$. For $x\in C$ consider the section

$$
             z_i(x)=A_i u_0(x)-\sum_{h=1}^d A_h u_0(xa_{hi})\in Z .
$$

Differentiate it and apply $\psi_k$. The components of the derivatives in $U$ give $(\nabla_H x)a_{ki}-\nabla_H(xa_{ki})$. The complementary components are given by (17) and (24). Using cyclicity of trace, we obtain

$$
 \nabla_H(xa_{ki})-(\nabla_H x)a_{ki}
           =F_{ki,j}(H x)-Y_{j,H}(z_i(x))_k , \tag{31}
$$

with the following linear maps, independent of $H$ and $x$,

$$
 \begin{aligned}
 F_{ki,j}(Y)={}&-\sum_l\psi_k(A_i f_l)\tau((t_j)_l Y)\\
              &+\sum_{h,l}\psi_k(A_h f_l)\tau((t_j)_l Y a_{hi}).
 \end{aligned} \tag{32}
$$

Extend the derivative to $C\otimes_K D$ by

$$
             \nabla(x\otimes y)=(\nabla_H x)\otimes y+x\otimes\partial y .
$$

The two product rules over $K$ make this well defined on the tensor product. The commutator $\nabla^{\oplus d}M_0-M_0\nabla$ maps $\ker M_0$ into $\operatorname{im}M_0$. On $x\otimes y$ its $k$-th component is

$$
      \delta_{kj}x\otimes H y+
      \sum_i\left(F_{ki,j}(H x)-Y_{j,H}(z_i(x))_k\right)\otimes X_i y,
                                                               \tag{33}
$$

where $\delta_{kj}$ is the Kronecker delta. The first term comes from varying $X_j$ in (27), with $j$ among the normalized letters.

Suppose $C_0$ exists. Choose $c\in C\setminus C_0$ and $0\ne c_0\in C_0$. Project $C$ right $P$-linearly to $P$, killing $C_0$ and sending $c$ to $1$. This projection intertwines (27) with $M_P$. For $\xi=\sum_s x_s\otimes y_s\in\ker M_P$, both $c\xi$ and $c_0\xi$ belong to $\ker M_0$, with multiplication on the first factor. Apply (33) to $c\xi$ using direction $H$, and to $c_0\xi$ using direction $H c c_0^{-1}$. Subtract, then project. The $F$ terms cancel since $H c x_s=(H c c_0^{-1})c_0 x_s$. The $Y$ terms project to zero, as does the second direct term. Thus for every $j\le d$ the vector with

$$
                       \sum_s x_s\otimes H y_s
$$

in slot $j$ and zero elsewhere belongs to $\operatorname{im}M_P$.

These sums span $P\otimes_K D$. Indeed $\ker M_P$ is nonzero, stable under left multiplication by $P$ in its first factor and right multiplication by $D$ in its second. With arbitrary left multiplications $H$ in the second factor, (2) lets us apply all $K$-linear endomorphisms of $D$ there. Extracting a nonzero coefficient gives $p\otimes 1$ with $0\ne p\in P$. Left multiplication by $P$ and right multiplication by $D$ now give the assertion. Thus $M_P$ is onto, impossible since it has a kernel and $d\ge1$.

If $Z$ is stationary and $C\ne P$, one can take $C_0=P$. Hence $C=P$ and the subalgebra fact in Section 8.1 applies to the operator with image $C$. This proves Lemma 8.

## 9. One output coordinate

Here $d=1$. Write $a_i=a_{1i}$, $t=t_1$, $t_i=a_i t$ and $w_0=J_1 t$. From (29) with $j=1$ we have $J_i t=a_i w_0$. Write $T_0,T_1\subseteq D$ for the spans of the entries of $w_0,t$, respectively. Since $R z=\psi(z)t$ on $V$ and $1\in C$, the support of the image of $R$ is the support of $t$. Thus $\dim T_1=\delta\ge m$ by Proposition 6.

The space $V_1/V$ of Section 7 is the sum of the images of this support under the $J_i$. A central row kills that sum exactly when it kills all $J_i t$, equivalently when it kills $w_0$. Thus

$$
             \dim T_0=\dim V_1-v>r/2 , \tag{34}
$$

with strict inequality. If $U_1$ is proper, stability gives $\dim V_1>u+m$ and $u+m-v\ge r/2$. If $U_1=E$, then $\dim V_1-v=n-v\ge u'\ge m>r/2$. In particular $w_0\ne0$.

### 9.1. Stationarity

Assume that $Z$ is not stationary and take a section $z$ of $Z$ for which some $Y_i(y)=Y_{i,y}(z)$ is nonzero. Equation (30) with $j=1$ gives, for all $q\in T_0$,

$$
             \tau(Y_i(y) q x)=\tau(Y_1(x)a_i q y). \tag{35}
$$

Fix $0\ne q_0\in T_0$. Substitute $q_0^{-1}x,q_0^{-1}y$ for $x,y$. Denoting the precomposed maps by $Y_i$ again, (35) holds with $q$ ranging over $T_0 q_0^{-1}$, which contains $1$. At $q=1$ we see $Y_1\ne0$ by nondegeneracy, and taking $i=1$ gives self-adjointness of $Y_1$ for the trace pairing. Consequently

$$
           Y_i(y)q=Y_1(a_i q y),\qquad Y_1(q y)=Y_1(y)q.
$$

Taking $q=1$ in the first identity and comparing gives $Y_1((a_i q-q a_i)y)=0$ for all $y$. A nonzero commutator would be invertible. Thus every $a_i$ commutes with the algebra $P_0$ generated by $T_0 q_0^{-1}$ over $K$.

The image of $Y_1$ is invariant on the right by $P_0$, and contains every $Y_i(D)$. It contains a translate $gP_0$ for a nonzero $g$, of dimension greater than $r/2$ by (34). Any two such translates in $C$ meet nontrivially and hence coincide, since $P_0$ is a division algebra. It follows that all derivative values for all sections lie in the same $gP_0$. Furthermore, for $a_i\ne0$ we have $gP_0 a_i=g a_i P_0\subseteq C$, so this too equals $gP_0$. Thus $gP_0$ is a right $P$-space. By Lemma 8 it equals $C$. Since $1\in C$, this gives $C=P_0$, a maximal subfield by Section 8.1.

Stack the maps $J_i R$ vertically. In central bases their entries are

$$
                    \psi_j a_i (w_0)_h
$$

in column $j$ and row $(i,h)$, where $\psi_j$ denotes the image under $\psi$ of the $j$-th basis vector. Since $\psi_j,a_i\in C$ and $(w_0)_h\in C q_0$, these entries factor as a column times a row, by commuting the elements of $C$ before $q_0$. The stack has rank at most one. But the common kernel of the $J_i$ has dimension at most $v-u-1$. Its preimage in $E$ maps into $V$ and is proper by (3), so this follows from stability. The stack therefore has rank at least $b-(v-u-1)=e+1\ge2$. The contradiction proves stationarity.

### 9.2. Two ways to count the variations

By Lemma 8, $C=P$ is now a maximal field of degree $m$. In particular (27) is left multiplication by $\sum_i a_i\otimes X_i$ on $\mathcal D=C\otimes_K D$. We count the space of maps from the kernel of $M_0$ to its cokernel obtained by restricting arbitrary left multiplications in $\mathcal D$ and reducing modulo the image. All dimensions in this count refer to linear spaces of maps.

First, $\mathcal D$ is the full algebra of endomorphisms of $D$ as a right $C$-space, under $x\otimes y\mapsto(t_*\mapsto y t_* x)$. This follows from (2) and dimension. Hence $\mathcal D$ is an $m$ by $m$ matrix algebra over $C$. In these coordinates $M_0$ acts by the same matrix on each of $m$ columns. Its corank on a single column is $b$, since by (28) the whole kernel has $K$-dimension $b m^2$. An arbitrary matrix on the left induces every map between the column kernel and column cokernel, with this same map on each column. The resulting dimension over $K$ is therefore $m b^2$.

Second, (33) with $j=1$ has no $Y$ terms by stationarity. Precompose it with multiplication by $\alpha\otimes 1$ for $\alpha\in C$. This preserves the kernel because $\alpha\otimes1$ is central. Sum the resulting identities for any finite list of pairs $(\alpha,H)$. Then on the kernel modulo the image, left multiplication by $\sum\alpha\otimes H$ is given by the negative of the correction

$$
       x\otimes y\ \longmapsto\
               \sum_i F_{1i,1}\left(\left(\sum H\alpha\right)x\right)
                      \otimes X_i y .
$$

By (32) and cyclicity of trace this depends linearly only on the trace pairings of $\sum H\alpha$ against $C T_1$, the span of products of members of $C$ and $T_1$. Thus the dimension we are counting is at most $\dim_K C T_1$.

To compute that dimension, view $R$ on $(V/Z)_D$ using $V/Z=C$. It sends $x\otimes y$ to $(x t_l y)_l$, with $t_l$ here denoting the entries of $t$. The maps $t_*\mapsto x t_* y$ identify $C\otimes_K D^{\mathrm{op}}$ with all endomorphisms of the left $C$-space $D$, again by (2) and dimension. Consequently the image of $R$ is given by evaluating these endomorphisms on the list of entries of $t$. Their values on a $C$-basis of $C T_1$ can be chosen freely in $D$ and determine the list of values. Comparing $K$-dimensions gives

$$
               m^2\dim_C(C T_1)=m^2 b,\qquad
               m b^2\le\dim_K(C T_1)=m b . \tag{36}
$$

This contradicts $b=v-u+e\ge2$. Both dimension counts work without any separability hypothesis on $C/K$.

## 10. Two output coordinates

Here $d=2$. Use the construction on both sides. For the opposite side put primes on the notation and write $B'_i$ for the restrictions to $U'$ of the transposed letters. Use the same first two letters, as permitted by Section 8.2. We view $C'$ in $D$ with products reversed when returning from $D^{\mathrm{op}}$.

### 10.1. The two coefficient spaces

Let $\chi_{ij}=[B'_i g_0,B_j y_0]$ with $\gamma'(g_0)=\gamma(y_0)=1$. Equations (18) and (24), in the two orientations, imply

$$
 \begin{aligned}
           [B'_i g,B_j y]&=\gamma(y)\chi_{ij}\gamma'(g),\\
                   g J_i t_j&=\chi_{ij}\gamma'(g).
 \end{aligned} \tag{37}
$$

Indeed on fixing $g$, the first expression factors on the left by $\gamma(y)$, and on fixing $y$, it factors on the right by $\gamma'(g)$. The array $\chi$ is alternating by Proposition 5, with $p=\chi_{12}\ne0$ by the choice of letters. We prove that

$$
                   C=p C' p^{-1}\quad\text{is a maximal subfield}. \tag{38}
$$

First suppose $Z$ is stationary. Then $C$ is a maximal field generated by the $a_{ki}$ by Lemma 8. Expanding each entry of (37) in the normalized basis on either side and using alternation gives

$$
                a_{ki}p=p a'_{ki}\qquad(k=1,2).
$$

For instance $\chi_{1i}=a_{2i}p=-\chi_{i1}=p a'_{2i}$, and the other identity uses $\chi_{i2}$. Thus $C'$ contains the conjugate field $p^{-1}C p$ and is a space over it on the left, since it is stable under the $a'_{ki}$ in the opposite multiplication. Its dimension over $K$ is less than $3m/2$, proving (38).

Suppose instead that $Z$ is not stationary. Choose a section $z$ with a nonzero derivative value. Contract (30) against $g\in U'$ and use (37). For every $c'\in C'$ we have

$$
   \tau\left(\sum_k Y_{i,k}(y)\chi_{kj}c' x\right)
      =\tau\left(\sum_k Y_{j,k}(x)\chi_{ki}c' y\right).
$$

The derivative maps of the first two letters cannot both vanish, since then taking $j=1,2$ and $c'=1$ would give zero for every component by nondegeneracy. Thus for some $i,j$ among $1,2$ this gives nonzero maps $G,F:D\to C$ with

$$
                         \tau(G(y)p c' x)=\tau(F(x)p c' y).
$$

Substitute $p^{-1}x,p^{-1}y$ for $x,y$ as in Section 9.1. For the precomposed maps the equation becomes $\tau(G(y)q x)=\tau(F(x)q y)$ with $q\in p C' p^{-1}$. At $q=1$ the maps are adjoints, so $G(q y)=G(y)q$.

Hence $C$ contains $g_* P_0$ for some unit $g_*$, where $P_0$ is the division subalgebra generated by $p C' p^{-1}$. In particular $\dim_K P_0<3m/2$. On the opposite side $C'$ is the image and contains the right factors of a nonzero operator. In $D$ these become left factors. Conjugating the operator by $p$ gives the subalgebra fact of Section 8.1 for $P_0$. Thus $P_0$ is a maximal subfield, equal to $p C' p^{-1}$ by $\dim C'\ge m$. The subfield fact gives $C=g_* P_0$, and $1\in C$ proves (38).

### 10.2. The last rank comparison

The pairing factors through $V/Z$ and $V'/Z'$ by (18) and (26). In the coordinates $C^2$ and $(C')^2$, take $K$-bases $y_j$ of $C$ and $g_l$ of $C'$ on each copy. By (37) the two diagonal blocks vanish. The off-diagonal blocks have entries

$$
                 \pm y_j p g_l=\pm(p g_l)(p^{-1}y_j p)
$$

in row $l$, column $j$, using commutativity in $C'$. Each is an outer product over $D$. Hence the matrix of the pairing has rank at most two.

On the other hand this matrix is obtained from $R$ by restricting the row functionals from $(E/U)^*$ to $V'$. At most $n-u-v'$ dimensions of rank can be lost. Thus its rank over $D$ is at least

$$
             b-(n-u-v')=v+v'+e-n\ge m/2+1 .
$$

This is impossible for $m>2$. For $m=2$ all inequalities must be equalities, so by the last paragraph of Section 7.3 on both sides,

$$
           n=7,\qquad u=u'=2,\qquad v=v'=4,\qquad e=1 . \tag{39}
$$

### 10.3. A common plane of coefficients

Both $Z$ and $Z'$ are now zero. The maps of the letters on $U$ are given by pairs $a_{1i},a_{2i}$ in $C$ with the first two pairs standard. By (37) and alternation, $a_{ki}p=p a'_{ki}$ as in Section 10.1. In an algebraic closure $\Omega$ of $K$, take embeddings of $C,C'$ agreeing under this conjugation, and denote the embedding of $C$ by $\lambda$. Let $\Lambda$ be the plane spanned by the two rows $(\lambda(a_{ki}))_{i=1}^c$, for $k=1,2$.

For every $\theta\in\Lambda$, the split matrix $\sum_i\theta_i X_i$ kills a fixed nonzero auxiliary column and is killed by a fixed nonzero auxiliary row. Indeed on $U_D=C\otimes_K D$ the two output coordinates of the pencil act by left multiplication by $\sum_i a_{ki}\otimes X_i$. They have a common nonzero kernel. Extending the algebra from $C$ to $\Omega$ along $\lambda$ turns these elements into the two corresponding matrices, with a common nonzero kernel for left multiplication. Take a nonzero column of a common kernel matrix. The opposite calculation gives the row. One can use the transposed splitting for the opposite algebra since all splittings are conjugate.

Over the algebraic closure of the splitting constants $L_0(\pi)$ the $X_i$ have $4c$ independent entries. For a prescribed plane and prescribed auxiliary lines on both sides the two annihilation conditions impose six independent scalar equations on these entries. Change coordinates to use the first two letters and the first row and column of each. The two lines together have at most two parameters. If $t$ is the transcendence degree of the plane coordinates over the algebraically closed constants, then $4c\le t+2+4c-6$. Thus $t\ge4$.

There is also a nonzero original column $x\in E_\Omega$ for which the matrix with columns $A_i x$ has rank two and row space $\Lambda$. In $U=C$, choose an eigenvector of multiplication by a generator of the quadratic field with eigenvalue given by $\lambda$. This is a simultaneous eigenvector for the whole field, including in the inseparable case. Its images in the two copies of $C$ in $V$ give the asserted row space.

### 10.4. The dimension obstruction

Let $Y$ be the projective locus of $[x]$ over those constants, meaning its irreducible Zariski closure. The row plane is rational in $[x]$ on the rank-two locus, so $\dim Y\ge4$. Two general planes from this family meet trivially. Otherwise all planes on the rank-two locus would meet pairwise by closedness. Fix two distinct planes in the family over the constants. Any plane meeting both either contains their common line or lies in their three-dimensional sum. By irreducibility one alternative holds throughout. A fixed line is impossible since any fixed nonzero coefficient combination of the generic $X_i$ is invertible. The planes in a three-space have only two parameters.

Let $E_0$ be the span of the affine cone on $Y$, of dimension $n_0$, and $T$ its tangent space at a general nonzero point $x_0$, of dimension $t_0\ge5$. Put $J=A x_0$ and let $\mathcal B$ consist of the scalar combinations of the letters that kill $x_0$. Then $\mathcal B T\subseteq J$. Indeed put the matrix with columns $A_i x_0$ in pivot form and differentiate the three-rowed minors containing both pivots. These minors vanish on the cone.

For a general $x_1$ on the cone, $\mathcal B x_1=A x_1$. Indeed the two row planes are disjoint, so the simultaneous evaluation on $x_0,x_1$ has rank four and maps onto the product of the two image planes. Such points span $E_0$. Choose a basis of $E_0/T$ among their projections. Each contributes at most two image dimensions in addition to $J$. Thus

$$
                n_0\le\dim A(E_0)=\dim\mathcal B(E_0)
                             \le 2+2(n_0-t_0).
$$

Hence $n_0\ge 2t_0-2\ge8$, whereas $E$ has dimension seven. This final contradiction proves Theorem 1.

## 11. Weights and determinant ideals

The same threshold controls the coefficients of determinants at all larger weights. The argument is a discrete-valuation form of the reduction to a leading pencil used for degrees of Dieudonné determinants in [6, Section 4.2] and [9, Section 2]. We give it to specify how the characteristic enters and to obtain a statement over commutative rings.

For an $n$ by $n$ tuple let $I_j(A)$ be the ideal generated by all coefficients of $\det M_j(A)$ as a polynomial in the auxiliary entries. These coefficients are polynomials with integer coefficients in the entries of $A$.

**Corollary 9.** Over any commutative ring take $m\ge2$ with $7m\ge2n$. For every $j\ge1$,

$$
                    I_j(A)^m\subseteq\overline{I_m(A)^j}, \tag{40}
$$

where the bar denotes integral closure. When both sizes satisfy the stated hypotheses the two powers have equal integral closures.

**Proof.** First work over a discretely valued field and write $w_j$ for the minimum coefficient valuation, with value $+\infty$ for a zero determinant. Suppose some $w_j$ is finite. Among the pairs of invertible matrices $P,Q$ for which all $P A_i Q$ are integral, choose one maximizing

$$
                  c=-\operatorname{val}(\det P\det Q).
$$

There are feasible pairs by scalar multiplication. The objective is integral, bounded above by $w_j/j$ for every $j$, since each determinant is multiplied by $(\det P\det Q)^j$.

The reduced tuple satisfies (3) over the residue field. Otherwise use invertible integral basis changes to put a shrinking input of dimension $a$ and its image of dimension $b<a$ first. In the first $a$ columns all entries below the first $b$ rows are divisible by a uniformizer. Divide these columns by it and multiply the first $b$ rows by it. Integrality persists and $c$ increases by $a-b$. This contradicts maximality. By the characterization of full noncommutative rank [6, Theorems 2.1-2.2] the reduction therefore has full noncommutative rank. Applying Theorem 1 in the residue field gives $w_m=mc$ whenever the size condition holds there.

Apply this calculation to the universal tuple over the polynomial ring over $\mathbb Z$, with no primes inverted. At every rank-one discrete valuation ring containing that ring inside its fraction field we get $m w_j\ge j w_m$. This proves (40) by the valuative criterion [10, Theorem 6.8.3 and Proposition 6.8.4]. The inclusion persists under arbitrary specialization by the integral equations for generators of the ideal on the left. Interchanging the sizes proves the last assertion.

There is also a consequence for the polytope hierarchy in [11] and [6, Theorem 4.5]. For a rectangular tuple take determinants on all equally sized sets of original rows and columns, retaining whole auxiliary blocks. In each monomial collect the total exponents of the variables of each letter, divide by the auxiliary size, and take the convex hull over all these minors. Include the origin from the empty minor.

**Corollary 10.** At any size $m$ satisfying Theorem 1 for $\rho$, this polytope equals the convex hull over all sizes.

**Proof.** Give the letters arbitrary integer weights $d_i$ and replace $A_i$ by $z^{d_i} A_i$ over $k(z)$ with the $z$-adic valuation. The minimum weight over a nonempty determinant support at size $j$ is $w_j/j$. All original subtuples with a nonzero determinant at any size have order at most $\rho$. For each such subtuple the same choice of $m$ is admissible over the residue field $k$, so the minimum over all sizes is achieved at $m$. This proves equality in every integer direction, which suffices by separation with rational directions. The argument also works for each such subtuple separately.

## 12. Sharp small ranks and checks

### 12.1. The first two obstructions

The size-one exception at $\rho=3$ is necessary. The alternating three by three pencil

$$
                 \begin{pmatrix}
                  0 & X & Y\\
                  -X & 0 & Z\\
                  -Y & -Z & 0
                 \end{pmatrix}
$$

is singular at scalar size. At size two take $X=I$, $Y=E_{12}$ and $Z=E_{21}$. Elimination leaves the invertible commutator up to sign. This is the familiar example discussed in [3].

The Cayley-Hamilton construction of [1, Section 4] illustrates the new bounds at order eight. After setting one letter to identity, consider the equations

$$
             Y_i u+X Y_i v+X^2 Y_i w=0,\qquad
                              (Y_1,Y_2,Y_3)=(I,Y,Z).
$$

Use the identity letter $T$ to homogenize. For clarity, the eight unknowns in order are $(u,v,w,h,t_Y,s_Y,t_Z,s_Z)$. The eight entries of their image, in order, are the first two expressions below followed by the triple for $B=Y$, then that for $B=Z$,

$$
 \begin{aligned}
          &Tu+Xh,\qquad Th-Tv-Xw,\\
          &Bu+X t_B,\qquad T t_B-Bv-Xs_B,\qquad T s_B-Bw .
 \end{aligned}
$$

An invertible $T$ can be normalized by multiplying every equation on the left by $T^{-1}$ and using the new letters $T^{-1}X,T^{-1}Y,T^{-1}Z$. This preserves generic rank, since it is an invertible change with $T$ retained. At $T=I$ the five extra unknowns can be eliminated with identity pivots, giving the three equations above.

At auxiliary size two the last block column of those three equations is a scalar combination of the first two by Cayley-Hamilton. The first two have full column rank for $X=\operatorname{diag}(0,1)$ and $Y$ the swap, by the commutator test. The linearization thus has generic rank $14$. At size three take $X$ diagonal with three distinct entries over an extension, $Y$ a three-cycle and $Z=Y^2$. Grouping equations by the input coordinate gives three Vandermonde matrices. Hence size three attains full rank, and (1) already gives full column rank at shape two inputs to three outputs.

Padding either pencil by scalar identity blocks preserves its obstruction at the smaller size. Together with Theorem 1 this gives the optimal uniform threshold through rank ten. Write $m_0(\rho)$ for the least positive integer such that every pencil of noncommutative rank $\rho$ attains that rank at every $m\ge m_0(\rho)$. Over every field we have

$$
     m_0(\rho)=
      \begin{cases}
            1 & 1\le\rho\le2,\\
            2 & 3\le\rho\le7,\\
            3 & 8\le\rho\le10.
      \end{cases}
$$

The order-eight example is stable. Otherwise the reduction of Section 2.2 would give smaller diagonal blocks, each invertible at size two by this result. The general asymptotic gap between the lower and upper bounds remains open.

### 12.2. Where alternation breaks down

The order-eight example also illustrates the support condition in Proposition 5. Work in the rational Hamilton quaternions with units $\mathbf i,\mathbf j,\mathbf k$ and set $(T,X,Y,Z)=(1,\mathbf i,\mathbf j,\mathbf k)$. Write $M$ for the resulting matrix over this division algebra. It has rank seven by the same elimination, since $X^2=-1$ and $XY-YX=2\mathbf k$ is invertible. A right kernel column and a left kernel row are

$$
 \begin{aligned}
   w_*&=(1,0,1,\mathbf i,\mathbf k,\mathbf j,-\mathbf j,\mathbf k)^{\mathsf T},\\
   \eta&=(0,0,-\mathbf i,-1,-\mathbf i,1,-\mathbf i,1).
 \end{aligned}
$$

Taking the four quaternion coordinates gives support dimensions $u=4$ and $u'=2$. Direct multiplication gives $v=6$, $v'=4$ and $U'$ annihilates $V$, so the pairing (18) is defined here. Let $y$ and $g$ be the real coordinate vectors of $w_*$ and $\eta$, respectively. For the identity letter $A_T$ we have $A_T y=e_1$ and $g A_T=\xi M$ with

$$
              \xi=\tfrac12(-\mathbf k,\mathbf j,3\mathbf i,1,\mathbf i,-2,2\mathbf i,0).
$$

Thus $[A_T^{\mathsf T}g,A_T y]=-\mathbf k/2$ in the row convention of (18). The right support has reached $2m$, and alternation fails even on one letter.

### 12.3. Verification and provenance

The proofs are independent of computation. The supplement gives exact rational witnesses and checks in characteristics two, three, five and seven. With all four letters varying over two by two binary matrices, the maximum rank of the order-eight example is $14$ among $65{,}536$ choices. The quaternion test checks the displayed contraction and the vanishing of the quadratic variation before coefficient recovery. Separate tests check the quadratic polynomials in Section 3 and the cyclic arrays of Section 5 on finite families of shift spaces. In degree four the tests find $170$ cases of the equality profile with two independent arrays. All $170$ pass the test with the two specified rows and have commuting stabilizer of dimension two after normalization. These tests do not establish the general bounds.

The supplement also provides Lean proofs of individual algebraic, counting and dimension lemmas. Each declaration gives its own hypotheses. The reduction from a pencil to all of those hypotheses and the main theorem as a whole are proved in the text. The README gives commands, versions and test ranges.

**Provenance.** This paper was developed with OpenAI Codex from the human operator's research project on matrix spaces and tensor transformations. Earlier working notes contained a characteristic-zero half-size argument and neighboring rectangular estimates. This paper develops the row evaluations over cyclic extensions, coefficient recovery from repeated variables, the alternating pairing and the derivative comparison used to reach two sevenths. All definitions and proofs needed from the notes are included here.

## References

[1] Harm Derksen and Visu Makam. *Polynomial degree bounds for matrix semi-invariants*. Advances in Mathematics 310 (2017), 44-63. [Article](https://arxiv.org/abs/1512.03393).

[2] Harm Derksen and Visu Makam. *The regularity lemma is false over small fields*. Communications in Algebra 48 (2020). [Article](https://doi.org/10.1080/00927872.2019.1684507).

[3] Harm Derksen and Visu Makam. *On non-commutative rank and tensor rank*. Linear and Multilinear Algebra 66 (2018), 1069-1084. [Article](https://arxiv.org/abs/1606.06701).

[4] Gábor Ivanyos, Youming Qiao and K. V. Subrahmanyam. *Non-commutative Edmonds' problem and matrix semi-invariants*. Computational Complexity 26 (2017), 717-763. [Article](https://arxiv.org/abs/1508.00690).

[5] Gábor Ivanyos, Youming Qiao and K. V. Subrahmanyam. *Constructive non-commutative rank computation is in deterministic polynomial time*. Computational Complexity 27 (2018), 561-593. [Article](https://arxiv.org/abs/1512.03531).

[6] Yuni Iwamasa. *Blow-up size for the noncommutative rank of linear symbolic matrices with low-rank coefficients*. Preprint, version 2, 2026. [Article](https://arxiv.org/abs/2611.31963v2).

[7] Romanos-Diogenes Malikiosis. *A note on Gabor frames in finite dimensions*. Applied and Computational Harmonic Analysis 38 (2015), 318-330. [Article](https://arxiv.org/abs/1304.7709).

[8] The Stacks Project Authors. *Brauer Groups*, Chapter 11 of the Stacks Project, accessed December 2026. [Centralizer theorem](https://stacks.math.columbia.edu/tag/074S) and [splitting fields](https://stacks.math.columbia.edu/tag/074X).

[9] Hiroshi Hirai, Yuni Iwamasa, Taihei Oki and Tasuku Soma. *Algebraic combinatorial optimization on the degree of determinants of noncommutative symbolic matrices*. Mathematical Programming 213 (2025), 941-984. [Article](https://arxiv.org/abs/2310.15502).

[10] Irena Swanson and Craig Huneke. *Integral Closure of Ideals, Rings, and Modules*. London Mathematical Society Lecture Note Series 336, Cambridge University Press, 2006. [Authors' text](https://www.math.purdue.edu/~iswanso/book/SwansonHuneke.pdf).

[11] Hiroshi Hirai. *On integral polytopes related to Edmonds' problem*. Preprint, 2026. [Article](https://arxiv.org/abs/2609.19703).
