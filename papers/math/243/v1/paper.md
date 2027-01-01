# G-loops of order pq and transitive orthogonal Latin squares

## 1. Results and context

A Latin square of order $n$ is a set of $n^2$ triples of row, column and entry in which any two coordinates determine the third, and all pairs occur. An **isotopy** relabels each of the three alphabets independently. An autotopy is an isotopy preserving the square. Call the square transitive if the autotopy group acts transitively on its cells, and topolinear if it has a subgroup acting regularly, so that precisely one group element sends any specified cell to any other.

A loop is a quasigroup with an identity. A G-loop is a loop isomorphic to every loop isotopic to it. Kunen [1] (§3) considered the existence of nongroup G-loops of order $pq$ for primes $p<q$ with $p\nmid q-1$, proving nonexistence for $p=3$ under that restriction. We obtain the following count for all pairs of distinct primes.

**Theorem 1 (classification).** Suppose $p<q$ are primes. If $p\nmid q-1$, the only G-loop of order $pq$ up to isomorphism is the cyclic group. If $p\mid q-1$, the number of isomorphism classes is
$$
                        p^2-2p+3+2\epsilon,
$$
where $\epsilon=1$ in the following two cases and $\epsilon=0$ otherwise:
$$
               (p=2,\ 4\mid q-1)\qquad\text{or}\qquad
               (p=3,\ 3\mid q-1).
$$
Precisely $2\epsilon$ classes have no regular autotopy subgroup. In each exceptional case the two classes are equivalent upon allowing permutations of the three directions.

Krotov and Potapov [2] (Theorem 1) identify G-loops with transitive reduced squares. To obtain a loop isotope of a square, choose a cell and label its row and column by the identity, using the two axes through the cell to label the remaining rows and columns by their outputs. Thus isotopy classes of transitive squares correspond to isomorphism classes of G-loops. For a direct proof, normalizing at two different cells gives isomorphic loops exactly when an autotopy carries one cell to the other. In fact, after transporting the chosen cells to the identity cells, an isotopy fixing those cells must use the same bijection on the three alphabets, by reading the identity row and column.

We will also consider $r$ named directions, where $r\ge3$. An order-$n$ net is a set of $n^2$ cells with $r$ partitions into $n$ lines of size $n$, such that two lines in distinct directions meet once. Lines are the symbols of their direction. Taking two directions as row and column gives $r-2$ mutually orthogonal Latin squares (MOLS). A common autotopy preserves each direction individually. A full net automorphism may permute the directions. A subnet of order $h$ uses $h$ lines of every direction on $h^2$ cells, retaining their pairwise intersections. A restriction instead retains all cells and deletes directions.

Krotov and Potapov [2] (§8) asked whether isotopic transitivity can hold without topolinearity. Keita [3] (Example 5.5.11) and Keita and Shapiro [4] (Example 6.1) give an order-nine example, and [3] (Example 5.5.13) includes an order-ten example. The distinction from regularity is essential even for maximum transitive families. Jungnickel [5] (Theorem 3.1) bounded the degree of a net with a regular autotopy subgroup. Keita and Shapiro [4] (Theorem 1.1 and Remark 5.11) prove the same bound under transitivity, separating the numerical question from the structure of the actions. At order $pq$ the bound is $p+1$ directions.

**Theorem 2 (exceptional families).** A transitive net of order $pq$ with at least four directions has a regular autotopy subgroup except when $p=3$, $3\mid q-1$, and the net is the four-direction Hesse construction of §5. This construction attains the bound. Its four-direction net and each three-direction restriction have the same autotopy group, of order $18(q-1)q^3$. Even among full net automorphisms allowing direction permutations, the minimum order of a transitive group is $27q^3$. The minimum stabilizer order is therefore $3q$.

**Theorem 3 (transitive extensions).** The number of unordered sets of $k\ge1$ additional directions on a fixed square of order $pq$ giving a jointly transitive net is given in §7. Every such set extends to size $p-2$ within a single transitive action. In particular every Hesse square has exactly one jointly transitive mate. At order 21 the possible counts of individual mates under this condition are $185,5,1,0$.

We prove these results by first recovering a plane over the larger prime in each of $p^2$ fibres. A scalar commutator on the dual of the vertical translation group governs whether the translations of the base lift to a subgroup of the same order. When they do, their characters lead to an explicit list of isotopy representatives. A nonidentity commutator forces the smaller prime to be at most three. Section 8 gives a separate order-ten count and compares it with [3] (Table 5.5.1). All classification arguments are independent of the computations.

## 2. Large-prime fibres and a scalar commutator

Fix a transitive net of order $pq$ and degree $r\ge3$. We use elementary Sylow theory, in particular that the orbit of a Sylow subgroup on a transitive set has size divisible by the corresponding prime part of the size of the set.

### 2.1. An intrinsic quotient

Let $G$ be the full autotopy group and $N$ a Sylow $q$-subgroup. Each of the $r$ symbol sets has size $pq$. Every orbit of $N$ there has length divisible by $q$, by comparison with the $q$-part of a symbol stabilizer in $G$. It has length less than $q^2$, so has length $q$. Since a $q$-subgroup of the symmetric group of degree $q$ is cyclic or trivial, $N$ embeds in a product of cyclic groups of order $q$. The embedding is faithful since two symbols in distinct directions specify a cell. Every cell orbit has length divisible by $q^2$, again by the stabilizer order, and at most $q^2$ by projecting onto two symbol orbits. Thus its length is exactly $q^2$.

These orbits are subnets of order $q$. Every pair of symbol orbits in different directions accounts for exactly one cell orbit, so the quotient is a net of order $p$. To see why the fibres are intrinsic, consider an arbitrary order-$q$ subnet. We show that the occupied quotient lines support equal numbers of occupied lifted lines. Choose occupied base lines in two distinct directions and take their occupied lifts through a common subnet cell. Along the occupied line of a third direction through that cell, intersect with every occupied lift of the first base line and take the line of the second direction at each intersection. This maps onto the occupied lifts of the second base line bijectively. All those intersections have the same projection, and reversing the roles gives the inverse. Multiplicities agree between any two occupied base lines of different directions and therefore throughout. Thus the number of occupied quotient lines per direction divides $q$ and is at most $p<q$, forcing one. The subnet fills one fibre. The action of $G$ therefore descends to a transitive autotopy group on the base.

On this order-$p$ net a Sylow $p$-subgroup of the image is transitive on each set of $p$ symbols and on the $p^2$ cells, by the same orbit argument. It embeds in $C_p^2$ using two directions, hence is regular of order $p^2$. Identify its action with translations by $A=\mathbb F_p^2$. Every base direction consists of cosets of a line $U_i\le A$. In particular $r\le p+1$. To determine the base autotopies, normalize any three directions as $x,y,x+y$ and subtract the image of zero. The induced permutations then satisfy $a(x)+b(y)=c(x+y)$ and fix zero. Thus they equal a common additive map, which over a prime field is scalar. Restoring the translation gives all base autotopies. Denote by $G_A$ the preimage of the base translations.

### 2.2. The vertical group

For each base symbol $s$ let $H_s\le N$ be the stabilizer of any symbol above $s$. It is a hyperplane over $\mathbb F_q$, independent of the choice by commutativity. Put $V=N^*$ and mark the one-space
$$
                          D_s=H_s^\perp\le V.
$$
Each base point $t$ defines a two-space $L_t\le V$, the annihilator of its fibre's point stabilizer in $N$. Any two marked one-spaces at $t$ are distinct and span $L_t$, by the $q^2$ orbit count. The $D_s$ span $V$ by faithfulness. Marked spaces with different labels in one direction may coincide, as may the $L_t$.

Choose an origin in each fibre. The action of $N$ there is the translation action of $N/L_t^\perp=L_t^*$. Label the $q$ symbols over a base symbol by $\mathbb F_q$ compatibly with the $N$ action, using a fixed nonzero representative of $D_s$. Specifically, for a nonzero $v_s\in D_s$ use the labelling in which $u\in N$ translates that alphabet by $v_s(u)$. The symbols over $t$ of the fibre point $\ell\in L_t^*$ then have upper entries $\ell(v_s)+d_s(t)$ for offsets $d_s(t)$.

Let $K$ be the kernel on the base. On each fibre an element of $K$ preserves three or more directions and acts by a translation followed by a scalar, by the prime-field additive argument. These scalars coincide on fibres sharing a base symbol and hence everywhere. The kernel of this common-scalar homomorphism is a $q$-group, being a subgroup of the product of the fibre translation groups. It contains $N$, so equals $N$. Hence $N$ is characteristic in $K$ and normal in $G$. The dual conjugation representation of $G$ on $V$ carries the marked lines and the two-spaces $L_t$, called panels, according to the induced base permutations. Indeed conjugation takes symbol stabilizers to the corresponding stabilizers. An element of $K$ with common slope $c$ conjugates all fibre translations by multiplication by $c$. Thus its dual action on $V$ is multiplication by $c^{-1}$ and the kernel within $K$ is $N$.

If $K/N\ne1$, choose an element of nonidentity scalar. In each fibre it has a unique fixed cell. These cells agree in their selected symbol on each common base line, since the induced affine map on that alphabet also has a unique fixed symbol. Choosing those cells and symbols as origins eliminates all offsets. We call these **homogeneous coordinates**. All common nonzero scalars on the fibre coordinates are now autotopies, so the dual representation of $K/N$ is the full scalar group.

### 2.3. The commutator

Choose lifts of two independent base translations in $G_A$, with dual actions $X,Z$ on $V$. Since $K$ acts by scalars,
$$
                ZX=\lambda XZ,\qquad X^p,\ Z^p\text{ scalar},\qquad
                \lambda^p=1 .
$$
The last equality follows by commuting with $X^p$. The property $\lambda=1$ is independent of the lifts and of the basis of $A$, as a basis change raises the commutator to a nonzero determinant power. Choose the base generators along two of the specified directions, so each matrix fixes a marked line of the corresponding base direction and has an eigenline over $\mathbb F_q$. If $K=N$, the matrices already have $p$th power one. Otherwise the full scalar group allows division by an eigenvalue in the field to achieve $X^p=Z^p=1$. The normalizations are realized by elements of $G_A$.

If $\lambda\ne1$, no regular autotopy group can exist. Such a group would have order $p^2q^2$ and its base image would be transitive of order dividing both $p^2q^2$ and $p^2(p-1)$. The image would be the base translation group and the kernel would be a $q$-subgroup of $K$, contained in $N$. The commutator on $V$ would be trivial, a contradiction.

## 3. Normal forms when the commutator vanishes

Assume $\lambda=1$. The normalized lifts generate modulo $N$ a subgroup of order $p^2$ mapping isomorphically to the base translations. Indeed their $p$th powers and their commutator are in $K$ and trivial on $V$, hence lie in $N$. In the preimage of this subgroup take a Sylow $p$-subgroup $B$. It maps isomorphically to $A$ and acts on $V$ by the commuting normalized matrices.

### 3.1. Three named directions

First assume $r=3$. Use base row, column and output labels $s,t,s+t$ in $\mathbb F_p$.

On every one of these three alphabets there are $p$ blocks of $q$ symbols. On each block use affine coordinates from the action of $N$. Each element of $B$ acts between blocks by affine maps over $\mathbb F_q$. Indeed it conjugates the induced translation group of the source block onto that of the target block, and a permutation normalizing the translations of a prime field is affine, as is seen by following its values on successive translates by one.

We may choose the origins and units on the blocks of each alphabet so that a base shift $a\in B$ acts on the high coordinate simply as multiplication by a character $\chi_i(a)$ independent of the block. To prove this, in the block over zero the stabilizer $B_i$ has a fixed origin by averaging since $q\ne p$. Its multiplier is a character on $B_i$ extending to $B$ by choosing a complement. For a block reached by $b\in B$, define its coordinate on the image of $x$ from the initial block to be $\chi_i(b)x$. This is independent of the choice of $b$ by the stabilizer property and gives the desired coordinates. Every coordinate change used here is affine on each block.

On the fibre over the base origin the three symbols satisfy an affine equation, with both input coefficients nonzero, since they are affine evaluations on three distinct one-spaces in a plane. Rescale inputs by constants so it reads $z=x+y+c$ over $\mathbb F_q$. Propagating by $B$ gives
$$
               z=\frac{\chi_3}{\chi_1}x+\frac{\chi_3}{\chi_2}y+c\chi_3,         \tag{1}
$$
the characters evaluated at $(s,t)$. When $p\nmid(q-1)$ these are all trivial, so a constant shift leaves the cyclic group of order $pq$. The noncommuting case is impossible then.

Now suppose $p\mid(q-1)$. Fix a primitive $p$th root $\zeta$ in $\mathbb F_q$ and write the first two coefficients as powers of $\zeta$ with exponents $a s+b t$ and $c_1s+d t$. Multiply $x,y,z$ by $\zeta^{(a-b)s},\zeta^{(d-c_1)t},\zeta^{-b(s+t)}$, respectively. The new input coefficients are $1$ and $\zeta^{(c_1-b)(s+t)}$. Rescale the two base coordinates together by $c_1-b$ if nonzero. The normal form becomes
$$
  (s,x)*(t,y)=
          \big(s+t,\ x+\zeta^{h(s+t)}y+C(s,t)\big),\qquad h=0,1,                \tag{2}
$$
where $C$ is zero or a scalar multiple of a single character. These formulas give isotopy representatives, and need not be reduced loops as written.

Translating the high labels separately on each block changes $C$ by a function in
$$
       \mathcal U_h=
       \{F(s)+\zeta^{h(s+t)}G(t)+H(s+t):F,G,H:\mathbb F_p\to\mathbb F_q\}.
$$
The $p^2$ characters $\zeta^{us+vt}$ form a basis by character orthogonality. The subspace $\mathcal U_h$ has basis those with $v=0$, $u=h$ or $u=v$. Scaling all high coordinates by a common unit also preserves the shape. Thus the candidates for each $h$ are exactly
$$
       C=0,\qquad\text{or}\qquad
       C=\zeta^{us+vt}\quad(v\ne0,\ u\ne h,\ u\ne v).                           \tag{3}
$$

All candidates work. Each is Latin by solving in either variable. Assign the zero frequency to $C=0$ for the following formula. Under a base shift $(a,b)$ multiply both $x,z$ by $\zeta^{ua+vb}$ and multiply $y$ by $\zeta^{ua+vb-h(a+b)}$. These maps preserve (2). Also, for $A,D\in\mathbb F_q$, the high shifts
$$
              (\Delta x,\Delta y,\Delta z)
              =(A+D\zeta^{hs},-D\zeta^{-ht},A)
$$
preserve (2). They form a group acting regularly on each fibre. Conjugation by the lifted shift $(a,b)$ multiplies $A$ by $\zeta^{ua+vb}$ and $D$ by $\zeta^{ua+vb-ha}$, so the lifted shifts normalize this group. Hence they give a regular group of autotopies of order $p^2q^2$ together with the base shifts.

### 3.2. Isotopy and automorphisms

For any square (2), its fibres are the intrinsic order-$q$ subnets, by the multiplicity argument of §2.1. Thus any isotopy between two candidates induces base labels
$$
                   s'=k s+a,\qquad t'=k t+b,\qquad k\ne0.
$$
It acts affinely on each high block. Indeed on any one fibre the three coordinates satisfy a nondegenerate affine relation, and matching two such relations reduces to the additive equation on the prime field after shifting origins and rescaling. The map on a block is independent of the other base coordinate since it is a symbol permutation.

Write $P_s,Q_t,R_{s+t}$ for the three nonzero slopes of the relabellings. Equating the coefficients of $x$ and $y$ gives
$$
        P_s=R_{s+t},\qquad
        \zeta^{h'(k(s+t)+a+b)} Q_t=R_{s+t}\zeta^{h(s+t)}.
$$
Hence $P_s,R_{s+t}$ are the same constant, $k h'=h$, and $Q_t$ is constant too. In particular $h=h'$ and $k=1$ for $h=1$. The remaining test modulo $\mathcal U_h$ equates the class of $C'(ks+a,kt+b)$ with a nonzero scalar multiple of the class of $C(s,t)$. Conversely the representation of the difference in $\mathcal U_h$ supplies precisely the three translation terms, once the common slope is chosen.

Consequently at $h=0$ the nonzero candidates are identified precisely by common rescaling of $(u,v)$. There are $p-2$ such classes, represented by $v=1$, $u\notin\{0,1\}$. At $h=1$ no two nonzero frequencies are identified. There are $(p-1)^2-(p-2)$ of them, since in the rectangle $v\ne0,u\ne1$ one must remove $p-2$ diagonal entries. Adding the two zero candidates gives exactly
$$
                   (p-2)+(p-1)^2-(p-2)+2=p^2-2p+3.
$$

For later use we compute the point stabilizer orders, which are also the orders of the automorphism groups of the corresponding loops. For $h=0,1$ respectively these are $(p-1)(q-1),q(q-1)$ when $C=0$, and $1,q$ when $C\ne0$.

Indeed, count all autotopies and divide by $p^2q^2$. There are $p^2$ base translations, with $p-1$ choices of base scaling in the cyclic case and one otherwise. For the nonzero frequencies at $h=0$, preserving the actual nonzero character modulo $\mathcal U_0$ forces $k=1$. There are $q-1$ choices of common free high slope when $C=0$, and one otherwise, since the scalar on the translated offset character forces the slope. Given those choices the adjustable translations have $q^2$ solutions for $h=0$ and $q^3$ for $h=1$. The defining linear map from three spaces of dimension $p$ has image $\mathcal U_h$, with dimension $3p-2$ when the three frequency lines concur and $3p-3$ when they form a triangle.

### 3.3. Four or more directions

Continue to assume $\lambda=1$, now with $r\ge4$. Split the representation on $V$ over an algebraic closure of $\mathbb F_q$ into simultaneous weight spaces, which is possible since the two matrices commute and their orders are prime to $q$. Identify weights, the multiplicative characters of $A$, with the points of the dual plane over $\mathbb F_p$ using a primitive $p$th root of unity.

For each direction $i$ choose a nonzero vector $v_i$ on the marked line at the base origin in this direction. Its weight support $S_i$ is contained in an affine line in the weight plane because the subgroup $U_i$ acts on $v_i$ by a character, which prescribes restriction to $U_i$. These affine lines have distinct directions, so two supports have at most one weight in common.

Every weight of $V$ occurs in at least $r-1$ of the $S_i$. Indeed the $v_i$ are in the same two-space and every pair spans it. Vanishing of a projection on two of them implies vanishing on all of them, then on every translate, which span $V$. Two distinct weights would occur together in at least $r-2\ge2$ supports, which is impossible. Thus $B$ acts by scalars and all marked lines are in the same two-space. They span $V$, so $\dim V=2$. Consequently $N\rtimes B$ acts regularly, with the high translations $N$ acting regularly on each fibre.

## 4. The noncommuting case forces $p=2$ or $p=3$

### 4.1. The dimension and a ratio test

Now $\lambda$ has order $p$, so $p\mid q-1$. A nonidentity scalar acts vertically, and §2 yields homogeneous coordinates. The lifts on $V$ satisfy $X^p=Z^p=1$ and $ZX=\lambda XZ$.

The marked lines in each of the two directions chosen in §2.3 form an orbit of $p$ independent lines. For instance a marked eigenvector of $Z$ is sent by successive powers of $X$ to eigenvectors with $p$ distinct eigenvalues. The span of each such orbit is invariant under $X,Z$. The two spans together contain every $L_t$, hence span $V$. Also $\dim V$ is divisible by $p$, because $X$ permutes the $p$ eigenspaces of $Z$ cyclically. The only possibilities are $p$ and $2p$.

If $\dim V=2p$ the two spans are complementary. At a base point a third marked vector is a combination of the first two with nonzero coefficients. It is an eigenvector of $X^hZ^k$ for some $h,k\ne0$ since its base direction differs from either of the first two. Projecting onto the first span would give a common eigenvector of $Z$ and $X^hZ^k$, impossible since they commute up to a nonidentity scalar. Thus $\dim V=p$.

Choose the basis by translating a $Z$-eigenvector of eigenvalue one by $X$. Then
$$
                     X e_j=e_{j+1},\qquad Z e_j=\lambda^j e_j.
$$
Use a base point where the first marked line is $\langle e_0\rangle$ and the second is spanned by the all-ones vector, possible since every pair occurs. A third marked vector $v$ is in their span. It is an eigenvector of $X^hZ^k$ with $hk\ne0$, so its entries are nonzero and satisfy
$$
                         \beta v_{j+h}=\lambda^{kj}v_j
$$
for an eigenvalue $\beta$. For each of the $p-2$ indices $j$ avoiding $0,-h$, the two entries are equal. This forces $p-2\le1$, as $\lambda^{kj}$ takes distinct values. The two cases that remain give the exceptions.

### 4.2. Six projective points

Take $p=2$, so $r=3$ by the base bound. The third generator $XZ$ squares to $-I$, and its eigenlines exist over $\mathbb F_q$ exactly when $q\equiv1\pmod4$. Choose $\iota^2=-1$. The three ordered pairs of projective representatives are
$$
           (e_0,e_1),\qquad ((1,1),(1,-1)),\qquad
                         ((1,\iota),(1,-\iota)).
$$
The two indices of each pair are called bits $0,1$. Now $V$ has dimension two and every $L_t=V$. The three chosen bits at the four base points form one of the two parity classes, since $X$ flips bits one and three and $Z$ flips bits two and three. Conversely take the four even triples, put a copy of $V^*$ over each, and use as symbols the indicated bit and the evaluation on its representative. Any two symbols determine the bit triple and the functional. Acting by translations of $V^*$ and the contragredient lifts of $X,Z$ gives transitivity. The four fibres are intrinsic by the order-$q$ subnet argument, so the kernel on the base again acts with one common scalar. The direct calculation below shows that the vertical translations are exactly $V^*$. Since $X,Z$ have scalar commutator $-I$, §2.3 excludes regularity.

The diagonal map with entries $1,\iota$ exchanges the last two directions and changes the parity, so the two choices are equivalent when direction permutations are allowed.

**Direct check of the vertical translations at $p=2$.** With the even triples $000,011,101,110$, write the six translation constants as $a_i,b_i,c_i$ for the coordinate, sign and imaginary pairs. Subtract a common functional to arrange $a_0=b_0=c_0=0$. The triple $011$ gives $c_1=\iota b_1$, the triple $101$ gives $c_1=-(1+\iota)a_1$, and $110$ gives $0=(1+\iota)a_1+b_1$. Hence $(1-\iota)(1+\iota)a_1=0$, so all constants vanish. Thus the translations are indeed $V^*$, and the quotient of the kernel by translations is scalar as in §2. The base autotopy group has order four. Thus the full autotopy group has order $4q^2(q-1)$.

The two parity choices exhaust the named possibilities because we can take the generators of the first and second base directions to be $Z$ and $X$ in the normalization of §4.1. Their marked pairs are then the coordinate and sign pairs respectively. The third must give the imaginary pair. The choices cannot be isotopic. An isotopy transports the intrinsic vertical translation group and thus induces a linear map of the dual spaces preserving the three marked pairs individually. A projectivity preserving the coordinate pair is diagonal or antidiagonal. Preserving the sign pair as well leaves only the four projectivities generated by $X,Z$. All preserve parity. This proves there are two isotopy classes.

## 5. The dual Hesse configuration

### 5.1. Nine panels

Now $p=3$ and $q\equiv1\pmod3$. We use the dual Hesse configuration and its Heisenberg action. See Artebani and Dolgachev [6] (§4) for the classical geometry. The argument here verifies the required incidence and group facts directly.

Let $E=\mathbb F_q^3$ with coordinate vectors $e_0,e_1,e_2$. Fix a primitive cube root $\omega$ in $\mathbb F_q$. Use the twelve marked projective points with the following representatives, grouped into four triples:
$$
 \begin{aligned}
    D_\infty&=\{e_0,e_1,e_2\},\\
    D_s&=\{(1,\omega^a,\omega^b):a+b=s\},\qquad s\in\mathbb F_3.
 \end{aligned}
$$
Indices on coordinates and exponents are taken modulo three. The nine two-dimensional subspaces
$$
                  L_{jc}=\{v\in E:v_{j+2}=\omega^c v_{j+1}\}
                  \qquad(j,c\in\mathbb F_3)
$$
are called panels here to distinguish them from lines of the constructed net.

Each panel contains one marked point of each triple. For the finite triples the prescribed ratio and the prescribed sum give independent linear equations on $a,b$ over $\mathbb F_3$. Two marked points in different triples are in a unique common panel. For a coordinate vector and a vector with no zero entries this is immediate. For two noncoordinate representatives, the three differences between their exponent lists have form $(0,A,B)$ with $A+B\ne0$. Exactly two entries coincide, specifying the unique ratio. Thus the panels form a base net of order three, where a line is the set of panels on one marked point.

The cells of our net are
$$
                         (L,\ell),\qquad \ell\in L^*.
$$
The symbol in a direction is $(v,\ell(v))$, with $v$ the chosen representative on $L$ of that triple. Two symbols in different directions determine $L$ and the values on a basis of $L$, hence determine a unique cell. This proves the net property. Any two directions can be used as row and column, giving the required pair.

### 5.2. A common transitive group

The additive group $N=E^*$ acts by adding restrictions to $\ell$. It is transitive within each of the nine fibres and faithful. A linear map $g$ permuting panels and marked points acts by
$$
                   (L,\ell)\mapsto(gL,\ell\circ g^{-1}|_{gL}).
$$
Rescaling a representative changes its evaluated label by a nonzero scalar, a permitted symbol permutation. Consider
$$
       X e_j=e_{j+1},\qquad Z e_j=\omega^j e_j,\qquad R e_j=e_{-j}.
$$
All three preserve each triple as a set because cyclic permutation, reversal and adding $(0,1,2)$ to exponent lists preserve their sum modulo three even after normalization. On the panels, $X$ increments $j$ and $Z$ increments $c$. They generate the regular translation group of the base. In fact the four base directions are the four affine directions of $\mathbb F_3^2$ in these coordinates. For example each direction is invariant under all translations, so its line through zero is a subgroup of order three.

Since $ZX=\omega XZ$, the linear group $H=\langle X,Z\rangle$ has order $27$, with elements $\omega^a X^b Z^c$. The scalar remains visible on nonzero fibre functionals. Thus $N\rtimes H$ gives the asserted transitive group of order $27q^3$ on the cells, simultaneously for every retained triple.

To see that this accounts for every case with nontrivial commutator at $p=3$, identify $V$ of §4.1 with $E$ in the displayed basis there. The marked lines of any direction are precisely the three eigenlines of the corresponding generator. They are distinct because an independent translation changes the eigenvalue by a nonidentity cube root. For the four possible directions the eigenlines give exactly the four triples just listed, as follows from the eigenline calculation in §5.4, with $\omega=\lambda$. Every pair from the first two triples occurs, so the two-spaces $L_t$ are exactly the nine panels, and each remaining marked line at $t$ is forced. Homogeneity gives the array itself.

All choices of three triples are equivalent. The diagonal map with entries $1,1,\lambda$ cycles the three finite triples. The Fourier matrix $(\lambda^{ij})_{0\le i,j<3}$ interchanges the coordinate and sum-zero triples and permutes the four triples since it normalizes the projective shift and phase group. It is invertible by Vandermonde. Any linear permutation of the triples preserves the panels, which are the spans of pairs in distinct triples. This proves the asserted equivalence.

### 5.3. The full autotopy group

Write $G^+$ for the full net automorphism group, including direction permutations, on any three or all four directions. On the constructed net or any three-direction restriction, the intrinsic fibres argument in §2.1 applies to every full automorphism, even if it permutes directions. Every such automorphism induces a permutation of the base preserving the retained directions up to permutation. The base is the affine plane of order three, possibly with one parallel class removed. In the latter case two different base points fail to be collinear precisely when they agree in the missing direction, so it too is preserved. The full base action lies in $\mathrm{AGL}_2(3)$, of order $432$. Indeed, given any permutation preserving all affine lines up to direction permutation, compose with an affine map to fix zero and both coordinate vectors. Their negatives are then fixed and the coordinate parallels determine every point. The direction-preserving base group has order $18$, since a linear map preserving three one-spaces in dimension two is scalar. It is realized by $X,Z,R$ on our array, as $R$ inverts both base translations.

Let $K$ be the kernel on the base. An element of $K$ acts on each fibre by a homothety and a translation. To see this, normalize three fibre directions as the two coordinate forms and their sum. Subtract the image of zero. The three coordinate permutations must satisfy $a(x)+b(y)=c(x+y)$ with all three fixing zero, forcing a common additive bijection, which over the prime field is scalar. The same marked point on different panels labels the same family of lifted lines, so the scalar at these panels agrees. The incidence graph is connected even with just three directions, since two base points are joined by at most two steps in any two directions. There is thus one global scalar.

After removing the scalar, a kernel element is given by translation constants at the retained marked points. These constants must restrict to a linear functional on the marked representatives of each panel. Their space has dimension exactly three. Indeed in any three base directions index the three classes as $A_i,B_j,C_{i+j}$, $i,j\in\mathbb F_3$, so the indicated three symbols occur on a panel. A constant at any two determines the third by linearity. Given the constants at $A_0,A_1,B_0$, one gets $C_0,C_1$, then $B_1$, then $C_2$, then all remaining constants. Any fourth direction is determined as well. The marked representatives in any retained triple span $E$ because each individual triple already spans it. For a finite triple this is the invertible three-point Fourier matrix up to column scalings and ordering. Thus $N$ realizes all three degrees of freedom.

Consequently
$$
                  K=N\rtimes\mathbb F_q^\times .
$$
Its unique Sylow $q$-subgroup $N$ is normal in $G^+$. The full autotopy group has order $18(q-1)q^3$. Its generators just obtained are common to all the restrictions. In particular every autotopy of any three-direction restriction preserves the omitted direction as a parallel class.

### 5.4. A lower bound on all transitive group orders

Conjugation on $N$ and dualization give an action of $G^+$ on $E$. For an element induced by a linear map in §5.2 this recovers that map. Elements of $K$ act on $E$ by scalars. The dual action on the nine panels agrees with the induced base action, because the stabilizer in $N$ of any point in the fibre above $L$ is precisely the annihilator $L^\perp$. This observation uses no assumption that all four directions are retained.

A nonidentity base translation acts on $E$ by a scalar multiple of $X^a Z^b$, with $(a,b)\ne(0,0)$. Its three eigenlines are distinct and are one of the four marked triples. For $a=0$ this is the coordinate triple. For $a\ne0$ the cube of $X^aZ^b$ is the identity, and the eigenvector equations around the coordinate cycle give one projective eigenvector for each cube root of unity. With first coordinate one the other entries are cube roots, and the three exponent sums agree modulo three, since changing the eigenvalue changes the other two exponents by opposite amounts. Distinct projective translation directions cannot share an eigenline since their commutator is a nonidentity scalar. Hence the four eigenline triples are exactly the four marked triples, and each eigenline is contained in three panels.

Let $T\le G^+$ be cell-transitive, and $B$ its image on the base. Then $B$ is transitive on nine panels and has order divisible by nine. The linear quotient $\mathrm{GL}_2(3)$ has order $48$, so $B$ contains a nonidentity base translation.

**The $q$-part.** Since $q\ge7$ the group $G^+/N$ has order prime to $q$. Therefore $U=T\cap N$ is a Sylow $q$-subgroup of $T$. Its dimension is at least two by transitivity. Suppose it is two. It must act freely on all cells, since a cell stabilizer in $T$ has index $9q^2$ and hence order prime to $q$ in this case. But its annihilator in $E$ is a line invariant under $T$. It is an eigenline for a lift of a nonidentity base translation, and lies on a panel $L$. Thus $L^\perp\subset U$, giving a nontrivial point stabilizer there. This contradiction proves $N\le T$.

**The 3-part.** A Sylow 3-subgroup $S$ of $T$ is transitive on the base. Indeed it acts there through a Sylow 3-subgroup of $B$, and one may choose such a subgroup containing a Sylow 3-subgroup of a panel stabilizer. The index is then nine and conjugacy handles every choice. If $|S|=9$ then $S$ is abelian and maps faithfully to the base, with image meeting the base translations nontrivially by the same order-$48$ calculation. Its action on $E$ commutes with the lift of such a translation. The three distinct eigenlines are therefore individually invariant under $S$, so the set of three panels containing any one of them is preserved. This contradicts transitivity on nine panels. Thus $27$ divides $|T|$.

Together these prove $27q^3\mid |T|$. The group constructed in §5.2 attains the bound. This argument also handles a potential regular group that permutes directions, which need not induce the usual translation subgroup on the base.

### 5.5. Named directions and a unique mate

For the Hesse restriction at $p=3$, the permutation group induced on the three retained directions is cyclic of order three. To see the upper bound, an automorphism induces an affine map $a\mapsto Ma+b$ on the base, by §5.3. The scalar commutator of lifts of two base translations on $V$ is preserved by conjugation on $V$. Replacing a translation basis by its image under $M$ raises the nontrivial cubic scalar to $\det M$ by the relation $ZX=\lambda XZ$. Hence $\det M=1$. Such an $M$ preserves the missing one-space, so lies, in a suitable basis, in the upper triangular determinant-one group of order six. Modulo $\{\pm I\}$ its action on the three remaining directions has order at most three. Conversely if the coordinate triple is omitted, the diagonal map with entries $1,1,\lambda$ cycles the finite triples. All omissions are equivalent by §5.2. Thus the index in $S_3$ is two here as well. This completes the proofs of Theorems 1 and 2.

Take any retained triple and any additional direction whose joint autotopy group $T$ is transitive. By §5.4 this group contains $N$. It also contains the nonidentity scalar $\omega I$ acting as in §5.2. Indeed the direction-preserving image on the base is transitive and lies in the order-$18$ group of base translations and sign. It therefore contains both base translations induced by $X,Z$. Choose lifts in $T$. They differ from $X,Z$ by elements of $K$. Taking the commutator in the order $Z,X$ gives $\omega I$ modulo $N$, since the scalar factors commute with both linear maps. As $N\le T$ the scalar itself is available.

The normal subgroup $N$ has equally sized orbits on the new $3q$ lines, by transitivity of $T$ on the lines. They have size one or $q$, and size one is impossible since an invariant line would contain a whole fibre of size $q^2>3q$. Each of the three orbits of lines covers exactly three full fibres. It meets each base line of each retained direction in just one base point, since the union of its $q$ new lines intersects the union of the $q$ old lines above that base line in $q^2$ cells. Thus these three blocks of panels are exactly the missing base direction.

Consider such a block of three panels. They contain a common omitted representative $v$. The action of the abelian group $N$ on the associated orbit of $q$ new lines has a common stabilizer of dimension two. It contains $L^\perp$ for every panel $L$ of the block, since fixing a cell fixes its new line. Two of these distinct one-spaces already span the annihilator of $v$, so that is the stabilizer. On each of the three fibres, the new line through $(L,\ell)$ is consequently determined by $\ell(v)$ up to separate labellings of the orbit. To compare labellings, observe that the scalar fixes $(L,0)$ over each panel and has exactly one fixed line in the orbit, since on the order-$q$ translation quotient it multiplies differences by $\omega^{-1}\ne1$. All zero values therefore select the same line. Applying $N$ gives agreement at every value. This proves that the new direction is exactly the original fourth direction.

## 6. Stabilizers, rigidity and a rank consequence

### 6.1. Rigidity

The automorphism group of the normalized loop has order $q-1$ in the six-point case and $2q(q-1)$ in the Hesse case, dividing the autotopy orders from §§4.2 and 5.3 by the respective numbers of cells. For the cyclic group the order is $(p-1)(q-1)$ by counting units.

Thus for $p\mid q-1$ exactly $p-2$ isomorphism classes of G-loops have trivial automorphism group. They give squares whose **entire** autotopy group is regular. One may ask when even the full group permitting permutations of row, column and entry is regular.

For a rigid G-loop in the list, $h=0$ and $C$ is a character with frequency line avoiding the three coordinate frequency lines. Relabelling the base by an invertible linear map permuting its three directions permutes the three corresponding frequency lines by duality. After a permutation of the three alphabets the high equation $x+y-z=-C$ becomes the same form up to rescaling signs, with just the induced change of frequency. Any permutation of the three base directions is realized by a linear change of the two base coordinates, unique up to a common scalar, since three distinct points determine a projectivity of a projective line. By the labelled classification, that permutation is realized if and only if the resulting frequency line is the original one. The action of the six permutations on the possible lines is therefore the usual action on $\mathbb P^1(\mathbb F_p)\setminus\{0,1,\infty\}$ generated by $t\mapsto 1-t$ and $t\mapsto 1/t$.

For $p>3$, the three transpositions each fix one admissible point, namely the three distinct values $1/2,-1,2$. The two 3-cycles have the same fixed points, the roots of $t^2-t+1=0$. These are disjoint from the preceding three and number two for $p\equiv1\pmod3$, zero otherwise, by the primitive sixth root test. Thus the number of labelled isotopy classes whose full paratopy group acts regularly is
$$
                    p-5-2\mathbf 1_{p\equiv1\pmod3}
                   \quad (p>3,\ p\mid q-1),
$$
and zero in the other cases. There are one sixth as many classes up to arbitrary direction permutations. For example $p=11,q=23$ gives six labelled classes and one unlabelled class, with full group order $253^2$.

### 6.2. The Hesse incidence rank

Write a dependence on the incidence columns over $\mathbb F_q$ as functions $A_v$ on $\mathbb F_q$ indexed by the retained marked representatives. Then
$$
                         \sum_{v\in L} A_v(\ell(v))=0
$$
for every panel $L$ and every $\ell\in L^*$, with the sum over the retained representatives. Extend $\ell$ arbitrarily to $E$. Each $A_v$ has a unique polynomial of degree at most $q-1$. Writing $a_{vh}$ for its coefficient in degree $h$, comparing homogeneous parts gives for every $h$ the identity
$$
           \sum_{v\in L} a_{vh}\,\ell(v)^h=0
$$
as a polynomial on $E^*$, since each variable has degree less than $q$. Thus the vectors $a_{vh}\ell(v)^h$ in the space of such polynomials assign a value to each retained base symbol, summing to zero at every base point. Summing along the three base points of a base line shows that the vectors are constant in each direction, since $3\ne0$ in the field. For $h>0$ distinct representatives in one direction give nonproportional powers, forcing all coefficients to vanish. At $h=0$ only the $r-1$ constant dependencies remain. Thus the point-line incidence matrix has the maximum possible rank $1+r(3q-1)$ over $\mathbb F_q$, for each $r=3,4$.

## 7. Counting jointly transitive extensions

Let $p<q$ be primes. On a **fixed** Latin square of order $pq$, count an unordered set of $k\ge1$ additional directions that together with the original three give a net having a common transitive autotopy group. Each new direction counts up to renaming its own symbols. We do not divide by automorphisms of the original square. Nor do we count unrestricted orthogonal mates.

**Theorem 3, explicit form.** There are none if $k>p-2$. For $1\le k\le p-2$ put
$$
                 D_k=\binom{p-2}{k}(q-2)_k
$$
with falling factorial on the right. The numbers are as follows, using (2) and (3).

1. For the cyclic group table or an isotope, the count is $D_k$ if $p\nmid q-1$. Otherwise it is
$$
        D_k\big(1+(p-1)((p+1-k)(q^k-1)+k(q^{k-1}-1))\big).
$$
2. For a nonzero offset in (2) with $h=0$, necessarily $p\mid q-1$, the count is
$$
        D_k\frac{(p-2-k)q^k+kq^{k-1}}{p-2}.
$$
3. Each of the two Hesse isotopy classes has one jointly transitive mate ($p=3,k=1$).
4. Every other square has count zero. This includes the nonabelian group table and all the $h=1$ representatives.

Every nonempty family counted here extends to size $p-2$ while retaining a common transitive action. For instance at order 21 the counts of single mates for the cyclic, nonzero $h=0$, and Hesse cases are respectively $185,5,1$.

### 7.1. The regular action

Apply §2 to a transitive extension. The bound is $3+k\le p+1$. A nonidentity commutator gives exactly the Hesse extension by §§4–5, with uniqueness from §5.5. Otherwise §3.3 gives the regular group $R=N\rtimes B$ with two-dimensional $N$ and scalar action.

Identify the base translations with $A=\mathbb F_p^2$ and the vertical ones with $\mathbb F_q^2$. The product in $R$ is
$$
          (a,x)(b,y)=(a+b,x+\chi(a)y)
$$
for a scalar character $\chi:A\to\mathbb F_q^\times$. The stabilizer of a line through the identity is a component of order $pq$, and its left cosets are the lines of this direction by regularity. Let $K$ be its image in the base and $U$ its intersection with $N$. These are one-spaces. Components for distinct directions have different images and different intersections by the pair property. Conversely these two distinctness tests suffice for two components to meet trivially and hence have the pair property.

Choose a form $f$ of kernel $U$. Modulo $U$ the component is a graph $f(x)=c(a)$ on $K$. Closure gives $c(a+b)=c(a)+\chi(a)c(b)$. Averaging over $b\in K$ gives $c(a)=d(1-\chi(a))$. Hence all possible lifted directions for fixed $K,U$ are given by the symbols
$$
                        (a+K,\ f(x)+d\chi(a)).                                 \tag{4}
$$
There are $q$ choices if $\chi$ is nontrivial on $K$ and one otherwise. Indeed distinct $d$ give distinct components when the restriction is nontrivial. Every choice works and unused low and high directions can always be paired further up to the base capacity.

### 7.2. Avoiding double counts

Applied to the first three directions, (4) gives (2) in §3.1 with $h=0$ after normalizing the three forms to two coordinates and their sum on both planes. In particular no $h=1$ class occurs in this case. For a nonzero offset with $h=0$ the full autotopy group is already regular by §3.2, so there is just one possible transitive group. Its character is nontrivial and its kernel differs from all three initial component lines, by the test $v\ne0,\ u\ne0,\ u\ne v$ in §3.1. Choose $k$ of the $p-2$ remaining base lines and match them injectively to the unused high lines. Among these $D_k$ assignments the fraction $k/(p-2)$ uses the kernel line. Such assignments allow $q^{k-1}$ choices in (4) and the others $q^k$, proving case 2.

For the cyclic square choose its usual additive coordinates on the product of the two prime planes, so the high forms on the three directions are the two coordinates and their sum. Its full autotopy group consists of translations and independent common scalings on the two planes. Indeed after removing translations the equation for an autotopy is the additive equation on the cyclic group. Thus every regular subgroup projects onto the translations of the base plane, since $p^2q^2$ is coprime to $p-1$. The kernel has order $q^2$ and is exactly the group of high translations by uniqueness of the Sylow $q$-subgroup here. Consequently each regular subgroup is specified by a scalar character of $A$ on the high plane. Conversely, for any character $\chi$, use the maps $(a,x)\mapsto(b+a,y+\chi(b)x)$ for all $b\in A$ and $y\in N$. They form a regular subgroup preserving the original three directions with zero offsets. When $\chi=1$ the same construction applies at all prime pairs.

For a fixed assignment of base and high lines, all these groups yield the same all-product choice. They give no other overlaps. Indeed if two distinct characters have a common nonproduct direction then the difference $d\chi-d'\chi'$ on $A$ is constant along $K$-cosets. This follows by comparing (4) on two fibres over the same coset, with the same chosen form. Both scalars are nonzero and both characters nontrivial along $K$. Averaging there gives zero difference, contradicting independence of distinct characters. The assignment itself is recovered from the line partition by projecting to the base and restricting to one fibre. There are $p-1$ nontrivial characters per possible kernel when $p\mid q-1$, and none otherwise. Of the $p+1$ kernels exactly $k$ are used in the assignment. Summing the nonproduct choices gives case 1. $\square$

## 8. A separate check at order ten

The order-ten row of Keita's dissertation [3] (Table 5.5.1, printed p. 140) lists $2,1,8$ main classes in the three transitive categories, the last being transitive without a regular autotopy subgroup. The following direct argument gives $2,1,1$ instead. It also explains the distinction between main classes and labelled isotopy classes. It does not rely on the general projective commutator classification.

### 8.1. A two by two calculation

Let $q$ be an odd prime and take a transitive square of order $2q$. The Sylow-$q$ orbit argument in §2.1 gives two blocks in each alphabet, with block labels $i,j,i+j$ in $\mathbb F_2$. For completeness, every orbit of the Sylow subgroup on an alphabet has size divisible by $q$ and at most $2q<q^2$, so has size $q$. The group embeds in a product of cyclic groups of order $q$ via these orbits. On the cells its orbits have size divisible by $q^2$ and at most $q^2$ by the pair property. The cyclic coordinates on any three blocks involved in a cell orbit therefore give an affine plane of size $q^2$ in $\mathbb F_q^3$. Its defining relation is
$$
                    z=A_{ij}x+B_{ij}y+D_{ij}
$$
with all $A,B$ nonzero. The orbit blocks are intrinsic, because an order-$q$ subnet must project to a single base point by the equal-multiplicity argument. For a direct check in the binary base, suppose both blocks in one direction occur in an order-$q$ subnet. Then all three directions would use both, and intersecting any occupied line with the other two directions would force both multiplicities in each direction to be equal, contrary to odd $q$. Every block-preserving isotopy is affine on individual blocks by the additive equation on these planes.

Scale the two output, row and column blocks independently. With multipliers $w_{i+j},u_i,v_j$ the slopes change to $w_{i+j} A_{ij}/u_i$ and $w_{i+j}B_{ij}/v_j$. Set $A_{00},A_{01},A_{10},B_{00},B_{01}$ equal to one in that order. Indeed choosing $w_0$ forces successively $u_0,w_1,u_1,v_0,v_1$. The remaining parameters are unique:
$$
             A=\begin{pmatrix}1&1\\1&a\end{pmatrix},\qquad
             B=\begin{pmatrix}1&1\\b&c\end{pmatrix}.
$$
The base translations flipping $i$ or $j$ must both be induced by autotopies. Reordering the four blocks and normalizing again sends the triple respectively to
$$
          (1/a,1/(ab),a/c),\qquad (1/a,c,b).
$$
Thus $a=\pm1$ and $b=c$ with $b^2=a$.

Changing origins adds the vectors $w_{i+j}-A_{ij}u_i-B_{ij}v_j$ to the constants, now with additive parameters. A vector orthogonal to all such changes must be proportional to $(-1,1,-1,1)$ in block order $00,01,10,11$ by testing the two output parameters and then the first row parameter. The remaining equations allow a nonzero vector exactly when $(a,b,c)=(1,-1,-1)$. Thus in that case retain one constant $0$ or $1$ at $11$ after a common scaling. In other cases all constants can be removed.

At $q=5$ this leaves exactly five labelled candidates, with slope data
$$
       (1,1,1),\qquad (1,4,4)\ \text{twice},\qquad
       (4,2,2),\qquad (4,3,3).
$$
The first two slope patterns with zero constants give the cyclic and dihedral groups. The other choice at $(1,4,4)$ gives a regular nongroup example. The last two choices are the two order-ten parities and become equivalent upon interchanging directions. Explicit identifications and tests are in the accompanying computation record. Existence, regularity and the obstruction can also be checked from the formulas in §§3 and 4. There are four transitive main classes. Even the five-candidate upper bound alone excludes eleven.

### 8.2. Reproduction and comparison

The program `blocks.py` deliberately uses only the block normalization, prior to imposing the slope invariance equations. For all $(q-1)^3$ nonzero triples and the two last offsets it tests isomorphism of the loop normalizations at the four base origins. Survivors are tested at every cell, then compared under all six direction permutations. Only after grouping the survivors does it compare to the general list. For $q=5$ there are 128 inputs and eight survivors before isomorphism, then five labelled classes and four main classes. These eight input tables are not eight main classes. We do not know how the figure in Table 5.5.1 arose.

The two examples $M,M'$ of [3] (Example 5.5.13, printed p. 135) agree with our classification. To check without copying the tables, use the output of `loops.py` with arguments 2 and 5. With labels starting at zero, the following permutations from the printed examples to our reduced tables satisfy $u(M_{ij})=T_{u(i),u(j)}$ and the corresponding identity for $M'$:

* $M$ to the skew table of frequency $(0,1)$ by $(0,2,3,9,1,4,7,6,5,8)$ in image-list notation.
* $M'$ to the even six-point table by $(0,5,1,4,6,9,8,2,3,7)$.

Both identities were checked in all 100 cells. The order-ten comparison refers to the linked version of the table. No claim about the source of the discrepancy or other rows is made.

## 9. Scope and reproducibility

The classification assumes two distinct primes and transitivity by a group preserving every direction. Permutations of directions are allowed for the stronger minimum-group assertion of Theorem 2 and for the indicated equivalence counts. Theorem 3 concerns a single common transitive autotopy group. The results do not give an upper bound on arbitrary sets of MOLS of the same order.

The accompanying Python programs use the standard library. The public preprint and corresponding programs are archived at the fixed GitHub revision [7]. The proofs require no machine search. The following tests check the constructions and the distinction between the equivalence relations.

* Run `python loops.py 3 7` for the eight reduced representatives at order 21. More generally the two arguments are the primes in increasing order. The zero-based tables use the first admissible root in increasing order.
* Run `python compare.py` to test pairwise nonisomorphism and count loop automorphisms by backtracking on products for the nine orders $6,10,14,15,21,26,35,39,55$. The respective list sizes are $3,5,3,1,8,5,1,8,18$. Through order 21 it also checks every choice of the identity cell. These tests alone do not establish completeness.
* Run `python ten.py` for a separate exhaustive check of identity-fixing permutations of the two order-ten exceptional loops, and `python blocks.py` for §8.
* Run `python hesse.py` to print a pair of order 21. Run `python check.py` to verify the pair property, the displayed generators, a transitive cell orbit, and the ranks of all four triples and the four-direction array at orders 21 and 39. The minimum group sizes in the output are evaluations of the proved formula.
* Run `python mates.py` to construct the single mates predicted by the regular cases of §7 at selected orders, canonically relabel their symbols, remove duplicates and verify orthogonality. At orders 21, 39 and 55 this gives respectively $185,803,5427$ mates in the cyclic case and $5,11,207$ for the chosen nonzero offset with $h=0$.

The research direction and project oversight are due to Alswek. This submission presents the classification from the project's own preprint [7]. OpenAI Codex developed the mathematical arguments, wrote the manuscript and implemented the computations. The checks are internal computations, without a claim of independent human or proof-assistant verification.

## References

[1] Kenneth Kunen. G-Loops and Permutation Groups. Journal of Algebra 220 (1999), 694–708. [DOI 10.1006/jabr.1999.8006](https://doi.org/10.1006/jabr.1999.8006). [Author manuscript, §3](https://web.math.wisc.edu/logic/kunen/gloops.pdf#page=10).

[2] Denis S. Krotov and Vladimir N. Potapov. Constructions of transitive latin hypercubes. European Journal of Combinatorics (2016). [DOI 10.1016/j.ejc.2015.12.001](https://doi.org/10.1016/j.ejc.2015.12.001). [Author version, Theorem 1 and §8](https://arxiv.org/abs/1303.0004v3).

[3] Amadou Keita. Computational Construction and Classification of Some Mutually Orthogonal Latin Squares. PhD dissertation, University of Windsor, 2026. [Chapter 5, including Table 5.5.1](https://cs.uwaterloo.ca/~cbright/group/amadou_thesis.pdf#page=157).

[4] Amadou Keita and Ilya Shapiro. Transitive Sets of Mutually Orthogonal Latin Squares. Preprint, 2026. [arXiv:2601.22205v2](https://arxiv.org/abs/2601.22205v2).

[5] Dieter Jungnickel. Existence results for translation nets, II. Journal of Algebra 122 (1989), 288–298. [Article and Theorem 3.1](https://www.sciencedirect.com/science/article/pii/0021869389902172).

[6] Michela Artebani and Igor Dolgachev. The Hesse pencil of plane cubic curves. Author version, 2008. [arXiv:math/0611590v3](https://arxiv.org/abs/math/0611590v3).

[7] Alswek research project. [G-loops of order pq and transitive orthogonal Latin squares](https://github.com/Alswek123/gloops-two-primes/tree/37f41555bfe734cc697ee9061bfae5794a035a78). Working preprint and programs, 1 January 2027 (China time).
