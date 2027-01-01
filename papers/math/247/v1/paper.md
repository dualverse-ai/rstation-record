# Transitive nets of squarefree order

## 1. Definitions and results

An order-$n$ net with $r$ directions has $n^2$ cells. Each cell has a symbol in each of $r$ alphabets of size $n$, and each pair of symbols in distinct directions occurs exactly once. The cells having a given symbol form a line. Two directions may be taken as row and column, leaving $r-2$ mutually orthogonal Latin squares. An autotopy acts by permuting the symbols within each alphabet, preserving the set of cells. All groups here preserve each direction, including in the stabilizer minimum. We call a net transitive if its autotopies act transitively on cells, and regular if a subgroup does so with trivial cell stabilizers.

Keita and Shapiro [1] prove the numerical bound for transitive families and exhibit a failure of regularity at order nine for one square. Jungnickel [2] treats the numerical bound for regular groups. In squarefree order the bound is $r\le 1+\min_{p\mid n}p$. The two-prime paper [3] gives the Hesse exception and uses a projective commutator. Here we allow any number of prime divisors. Two new issues arise. An action on a quotient need not lift to a chosen group as a subgroup, and several exceptional layers can act through the very same quotient of order three. We handle these by descending the projective markings and by using a constraint on the stabilizer of a cell. We invoke Theorem 2 of [4], including its dependence on the classification of finite simple groups.

**Theorem.** Suppose $n>1$ is squarefree and $r\ge4$. Transitive nets exist exactly for $r\le1+\min_{p\mid n}p$. They are precisely those admitting the coordinates in §2, up to independent relabelling of the symbols. For a given net the set $S$ of primes carrying Hesse layers is intrinsic. The minimum order of a cell stabilizer among transitive autotopy groups is
$$
      \begin{cases}
      1 & S=\varnothing,\\
      3\displaystyle\prod_{q\in S} q & S\ne\varnothing .
      \end{cases}                                                     \tag{1}
$$
In particular, a nonregular example requires odd $n$, $r=4$, $3\mid n$ and some $q\mid n$ with $3\mid q-1$. Whenever these conditions hold such an example exists. Every transitive net under consideration can be extended, retaining all its directions, to a jointly transitive net of degree $1+\min_{p\mid n}p$.

This is a description by constructions. The parameters need not be unique. The extension assertion retains the net, with freedom to choose a group witnessing transitivity. For example at order $273=3\cdot7\cdot13$, the possible minima in (1) are $1,21,39,273$. The last value contains just one factor of three. More generally, if $n$ is odd with $3\mid n$ and $r=4$, any subset of the primes $q\mid n$ with $q\equiv1\pmod 3$ can serve as $S$. With $k$ such primes there are exactly $2^k$ different minima, by unique factorization.

## 2. The coordinates

Require $4\le r\le1+\min_{p\mid n}p$. Introduce layers in order of increasing prime. A cell has one variable at each layer. In direction $i$ its symbol is the tuple of all entries specified below for that direction.

**Ordinary layers.** At a prime $p$ choose a plane variable $x_p\in\mathbb F_p^2$ and nonzero linear forms $f_{pi}$ on it, one per direction, with pairwise different kernels. The entries are
$$
                 f_{pi}(x_p)+d_{pi}F_p(x),\qquad d_{pi}\in\mathbb F_p,    \tag{2}
$$
where $F_p$ is a product of homomorphisms from the additive planes of earlier untwisted primes to $\mathbb F_p^\times$. An untwisted layer uses just the entries $f_{pi}(x_p)$, with all offsets zero. Only layers declared untwisted may be used as inputs to later characters. A nontrivial character from the plane at $a$ requires $a\mid p-1$. The smallest prime always has an untwisted layer.

**Hesse layers.** These require $r=4$, the bottom plane at three, and $q\equiv1\pmod 3$. Choose a primitive cube root $\omega\in\mathbb F_q$. In a space $D=\mathbb F_q^3$ take the following four triples of projective points, using the displayed representatives. Indices on coordinates are modulo three.
$$
 D_\infty=\{e_0,e_1,e_2\},\qquad
 D_s=\{(1,\omega^a,\omega^b):a+b=s\},\quad s\in\mathbb F_3 .
$$
There are nine planes, called panels, in $D$,
$$
                 L_{jc}=\{v:v_{j+2}=\omega^c v_{j+1}\},
                 \qquad j,c\in\mathbb F_3 .                             \tag{3}
$$
Each panel contains one marked point of each triple. For the coordinate triple this is $e_j$. For the others the ratio equation and the exponent sum determine $a,b$ uniquely. Incidence with each triple partitions the nine panels into three lines. The four partitions are the four directions of the affine plane on $(j,c)$. Indeed the shift $X e_k=e_{k+1}$ and phase $Z e_k=\omega^k e_k$ preserve the four triples individually and act on the panels by incrementing $j$ and $c$, respectively. Thus each partition is by cosets of a subgroup of order three. No pair of points from different triples lies on two panels since the points span their panel. Hence the directions are distinct.

Identify the bottom plane with these panels by an affine isomorphism, matching the four directions with the four triples in the chosen order. This choice may differ from one Hesse layer to another. The variable at $q$ is a functional $\ell_q\in L_{jc}^*$ on the panel at the bottom cell. Its entry in direction $i$ is its evaluation on the marked representative for that direction on the panel. A Hesse layer is never used in (2).

Given two symbols in distinct directions, solve up the layers. In (2) the two forms are independent and the offsets already known. In (3) the two marked points span the panel, so the two values determine its functional. Thus these coordinates define a net.

### 2.1. A transitive group for the construction

For each untwisted plane translate by any $u_a$. On every remaining ordinary plane act by
$$
                   x_p\longmapsto u_p+F_p(u)x_p .
$$
In each direction the upper entry changes by that same scalar and an additive constant. For a Hesse layer use all translations of the functional by restrictions of elements of $D^*$. Lift the two bottom translations by the corresponding products of $X$ and $Z$ in every Hesse space at once. The induced operation on a functional is transport by the inverse linear map. Its evaluation at a given mark is therefore multiplied by a factor depending only on that mark, which is specified by the bottom symbol in that direction. This gives autotopies. The action is transitive by first reaching the desired untwisted coordinates and then adjusting all other coordinates independently.

Without Hesse layers the transformations form a group of order $n^2$. With Hesse layers the two simultaneous bottom lifts have order three. Their commutator is a tuple of nonidentity scalars, one per Hesse layer, since $ZX=\omega XZ$ and the two bottom translations map to a basis in each plane of panels. This tuple generates a single central group of order three within the group of bottom lifts. That group has order 27 by collecting words and projecting to the nine translations. Its centre acts trivially on ordinary variables. Translations in each Hesse space give $q^3$ distinct permutations because the panels span $D$. They form a normal group under the lifts. Together with the ordinary translations off the bottom, these groups have trivial intersection with the bottom lift group, since a nontrivial central scalar acts nontrivially and fixes zero. The resulting group has order
$$
                           n^2\cdot 3\prod_{q\in S}q .
$$
This proves the upper bound in (1). It also proves extension once the description is established. If $S$ is nonempty the degree is already maximal. Otherwise add further directions by choosing unused form kernels at each prime and zero offsets in the new directions. The same group preserves the enlarged net.

## 3. Prime orbits and markings

For a transitive autotopy group $G$ restrict to three directions and use [4, Theorem 2 and the fibre lemma]. The action on that triple is faithful. Some $V=O_q(G)$ is elementary abelian of dimension at least two. Each symbol orbit has size $q$ and each cell orbit has size $q^2$. This holds simultaneously for all directions by applying the fibre lemma to triples. Each orbit of cells is itself an order-$q$ net and the orbits give a transitive quotient net $B$ of order $n/q$. Within a cell orbit the action is that of a plane of translations with directions given by distinct linear forms up to scalar. Iterating gives $r\le p+1$ for every $p\mid n$, so all primes are odd.

For a symbol $s$ of $B$, the action on its $q$ lifts defines a nonzero linear form on $V$ up to scalar. Mark $s$ by this one-space in $D=V^*$. These marks span $D$ by faithfulness. At a cell $t$ of $B$ the $r$ marks are distinct and span a two-space $L_t$, the annihilator of the stabilizer in $V$ of a cell above $t$. Choose a representative $v_s$ for each mark, using the same vector whenever the same projective point recurs. Use compatible labels on its symbol orbit and one origin above each $t$. The lifted cells over $t$ are parametrized by $\ell\in L_t^*$, and the high entry over $s_i(t)$ is
$$
                  \ell(v_{s_i(t)})+d_i(t),                              \tag{4}
$$
where $s_i(t)$ denotes the symbol of $t$ in direction $i$. This follows by identifying the regular translation quotient of $V$ on the fibre with $L_t^*$.

The kernel $K$ on $B$ acts on each fibre by translations and a common scalar, by (4) and the three-direction additive equation over a prime field. The scalars agree on fibres sharing a symbol, hence everywhere by connectivity using two directions. The kernel of this scalar map is a normal $q$-group containing $V$, so equals $V$. In particular $K/V$ embeds in $\mathbb F_q^\times$. By conjugation and duality $G$ acts linearly on $D$ carrying marks to marks, with $K$ acting by scalars and $V$ acting trivially. We consequently have a projective action of the induced group on $B$.

### 3.1. A local lemma

Consider a prime-order subnet of $B$, of order $p$, on which a subgroup acts as all the translations of $A=\mathbb F_p^2$ with the given directions. In the span of the marks on this subnet, anything inducing the identity there acts by a scalar. Indeed it fixes each mark, hence is scalar on each two-space since there are at least three marks, and the scalars agree along common marks. Thus the translations act projectively on this span. Here $p\ne q$.

Either the mark in each direction is constant across its $p$ symbols, or $p=3$, $r=4$ and the markings on this subnet are precisely those of (3) in dimension three. We include the argument from [3, §§3–5] in the local form needed here.

Take linear representatives $X,Z$ of a basis of translations, each translating along one of the first two directions. Then $X^p,Z^p$ are scalar and $ZX=\lambda XZ$ with $\lambda^p=1$. Each representative preserves a mark on its direction, so may be divided by an eigenvalue over $\mathbb F_q$ to make its $p$th power one.

If $\lambda=1$, decompose the span into simultaneous character spaces over an algebraic closure. For each of the $r$ marks at the origin the supporting characters lie on an affine line in the character plane, since the order-$p$ line stabilizer acts on that mark by a fixed character. The $r$ affine lines have distinct directions. Every character occurring in the span occurs on at least $r-1$ marks at the origin. Otherwise its projection vanishes on two of them, hence on their plane, and then on all translates, which span. Two distinct characters would occur together on at least $r-2\ge2$ marks, impossible for two distinct affine lines with different directions. Thus translations act by scalars and each marking is constant in its direction.

If $\lambda\ne1$, the $p$ marks in the direction of $Z$ are independent because successive $X$-translates have distinct $Z$-eigenvalues. The same holds with the roles reversed. Their two spans together contain all marks, and the total dimension is divisible by $p$ since $X$ cycles the $Z$-eigenspaces. If it were $2p$ the two spans would be complementary and invariant. A third mark at the origin is a combination with both coefficients nonzero of the first two and is fixed projectively by $X^hZ^k$ with $hk\ne0$ modulo $p$. Projection to the first span would give a common eigenline of $Z$ and $X^hZ^k$, contradicting their commutator.

In dimension $p$ use a basis $e_j$ of successive translates of a $Z$-eigenvector so $X e_j=e_{j+1}$ and $Z e_j=\lambda^j e_j$. All eigenlines of each of these two operators occur. At the cell with marks $e_0$ and the all-ones vector a third mark $v$ has constant nonzero entries away from coordinate zero. It satisfies $\beta v_{j+h}=\lambda^{kj}v_j$ for some $\beta\ne0$. The $p-2$ indices avoiding $0,-h$ must give the same $\lambda^{kj}$, so $p\le3$. Thus $p=3$ and $r=4$. The eigenlines of $Z$ and of $XZ^k$ for $k=0,1,2$ give the four triples in §2. For the latter, normalizing the first coordinate gives $(1,\lambda^a,\lambda^{2a+k})$ with $a$ varying. The first two directions determine all panels and the remaining marks are forced by incidence. The induced identification of cells with panels intertwines the translation groups and hence is affine.

### 3.2. The largest prime can always be removed first

We claim that every prime of $|G|$ is at most the largest prime $p$ of $n$ and that the Sylow $p$-subgroup is normal. Induct on the number of primes. The bound follows from $K/V\le\mathbb F_q^\times$ and the quotient, and if $q=p$ the Sylow assertion follows as well. This includes the prime-order case.

Suppose $q<p$. By induction the image on $B$ has a normal Sylow $p$-subgroup $W$, of rank at least two since $p^2$ divides the number of cells of $B$. Its orbits are order-$p$ subnets with their full plane translations. Since $p>q\ge3$, the local lemma shows that the marks are constant in each direction on each of these subnets. Hence $W$ fixes every mark individually. Its preimage acts by scalars on $D$ by connectivity. If $P$ is a Sylow $p$-subgroup in this preimage, $P$ therefore centralizes $V$, since $p>q$.

Moreover $P$ centralizes $K$. For $x\in P$, $k\in K$ the commutator lies in $V$ by the scalar action of $K$ and the fact that its action on $V$ has kernel $V$. Conjugating $k$ repeatedly by $x$ now raises that correction in $V$ to the corresponding power. Its order divides both $|x|$ and $q$, so it is trivial. The preimage of $W$ is $KP$ with $p\nmid |K|$. Thus $P$ is its unique Sylow $p$-subgroup and is normal in $G$. This proves the claim.

From now on take $q$ to be the largest prime at the current step. For the full autotopy group the orbit partition of its normal Sylow $q$-subgroup is intrinsic. A transitive subgroup has the same orbit partition for its Sylow $q$-subgroup, since this subgroup is contained in the full one and its cell orbits also have size $q^2$. The same holds for symbol orbits. Repeating on the quotients gives a common tower in decreasing order of primes.

### 3.3. Descent of the markings

Consider the marking of $B$ given by the top layer at $q$. Remove the largest prime $p$ of $B$ if $p>3$. Apply the local lemma to every orbit of its normal Sylow $p$-subgroup in the induced transitive group. A symbol orbit occurs in its entirety on any such subnet meeting it. Thus its marks agree. They give well-defined marks on the quotient. The projective action descends too, since any element inducing the identity there fixes every mark individually and is therefore scalar. The marks still span $D$ and the incidence condition is unchanged.

Repeat. Either every mark depends only on its direction, so $\dim D=2$, or we reach the plane at three and obtain exactly (3) by the local lemma, with $\dim D=3$. At the bottom of order one each direction has just one symbol, so only the first possibility occurs there. In the second case the projective action on $D$ factors through the bottom action. The latter contains the translations, since it is transitive on nine cells inside $\mathbb F_3^2\rtimes\{1,-1\}$. This description of the bottom autotopies follows by normalizing three directions as row, column and sum. The projective representatives of the two translations in the coordinates (3) are the shift and phase, up to scalars, by their action on all marks.

The action on $D$ in dimension three is irreducible for any transitive subgroup. Indeed a subspace invariant under the diagonal phase with three distinct eigenvalues is spanned by coordinate vectors, and the shift cycles them. In particular the Sylow $q$-subgroup of a transitive subgroup coincides with that of the full group. In dimension two this follows by its order. In dimension three the smaller Sylow subgroup is a nonzero invariant subspace of the dual of $D$ and hence is the whole space. This proves that dimension, and thus the set of primes with dimension three, is intrinsic throughout the tower.

## 4. Why Hesse offsets vanish

We first give a stabilizer observation that applies even when the lower layers already have Hesse markings. Let $H$ be a transitive group on a squarefree net $B$ of degree four whose order is divisible by three. Let $H_0$ be its image on the bottom plane, and $J$ the kernel of that action. Suppose a linear representation $\rho$ of $H$ induces projectively the Hesse action of $H_0$ described in §3.3 over a field admitting a primitive cube root. In particular $J$ acts by scalars.

**Stabilizer lemma.** For each cell $t$ of $B$, some element of $J\cap H_t$ acts by a nonidentity scalar.

Suppose instead that $\rho$ is trivial on $J\cap H_t$. We descend by induction to the bottom plane. At the bottom itself $H$ contains two independent commuting translations, while their linear representatives have nonidentity scalar commutator. This is impossible.

Above the bottom, take the normal Sylow $p$-subgroup $W$ for the largest prime of $B$, and let $K_1$ be the kernel on the next quotient $B_1$. Then $W\le K_1\le J$, and $K_1/W$ acts faithfully by scalars on $W$ by §3. If $\rho(W)=1$, every element of $K_1$ can be adjusted by $W$ to fix $t$, so $\rho(K_1)=1$. Descend to $H/K_1$. Its stabilizer of the image of $t$ lifts to $H_t$ by the same adjustment, preserving the assumed triviality on the intersection with the bottom kernel.

If $\rho(W)\ne1$, the nontrivial scalar character on $W$ is invariant under $H$. Thus $K_1=W$, since commutation with a nonidentity scalar on $W$ would generate all of $W$ while leaving the character trivial on commutators. A Hesse layer at $p$ is impossible by the irreducibility in §3.3, since the character would give an invariant hyperplane in $W$. Thus $|W|=p^2$. This is the entire $p$-part of the cell count, so $H_t$ has order prime to $p$. By solvability from [4] and Hall's subgroup theorem there is a Hall $p'$-subgroup $H_1$ containing $H_t$. This complement maps isomorphically onto the group on $B_1$. Its stabilizer there of the image of $t$ is precisely $H_t$, since $W$ is regular within the fibre. Restriction of $\rho$ to the complement again gives the forbidden representation one step lower. This completes the induction.

### 4.1. Averaging the offsets

Return to (4), with $q$ the largest prime, and let $H=G/K$ on $B$. If $K/V$ is nontrivial, choose an element with nonidentity scalar. It fixes one point in every affine fibre and one symbol over each base symbol. These choices are compatible because each fixed point has fixed symbols. Taking them as origins makes all offsets zero.

Suppose $K=V$. The action on $D$ now comes from a linear representation $\rho$ of $H$. Write $\rho(h)v_s=b(h,s)v_{hs}$, so that on high symbols the linear multiplier is $b(h,s)^{-1}$, by duality. Consider the space of all arrays $(d_i(t))$ over $\mathbb F_q$ modulo the sum of two subspaces,
$$
 \bigl\{(\eta_t(v_{s_i(t)}))_{i,t}:\eta_t\in L_t^*\bigr\}
 \quad+\quad
 \bigl\{(u_i(s_i(t)))_{i,t}:u_i\text{ arbitrary}\bigr\}.                \tag{5}
$$
These adjustments are exactly changes of fibre origins and high symbol origins. The action $(h\cdot d)_i(ht)=b(h,s_i(t))^{-1}d_i(t)$ preserves both subspaces, by inverse transport of functionals for the first and permutation and scaling of symbol labels for the second. The actual offsets give an invariant class, since any lift changes origins only by the two indicated adjustments. More explicitly, the image of the origin above $t$ is a functional above $ht$, while the translation part of a symbol map depends only on its base symbol. Subtracting these two terms gives the discrepancy between the transported offsets and the original ones.

By §3.2, $q\nmid |H|$. Average the array over $H$ to obtain an invariant representative of the same class. For a Hesse marking the stabilizer lemma applies. At each $t$ there is an element fixing $t$ and acting by a nonidentity scalar on $D$. Its multiplier forces every averaged entry at $t$ to vanish. Thus the Hesse layer always admits zero offsets, with no assumption that the lower action splits.

## 5. Ordinary layers and the lower bound

When marks depend only on the direction, $D$ is a plane. Its dual is the plane variable in (2), with the fixed representatives acting as the forms $f_{qi}$. Every group element acts by a scalar on $D$. If offsets have not already been removed, apply §4.1 with $K=V$. The averaged offsets satisfy
$$
                  d_i(ht)=\chi(h)d_i(t)
$$
for a single character of $H$ in $\mathbb F_q^\times$. By transitivity, a nonzero array is of the form $d_i(t)=c_i F(t)$ where $F$ is nowhere zero and $F(ht)=\chi(h)F(t)$. An invariant array for trivial $\chi$ is constant and removable by symbol shifts. If the class (5) is zero, choose the untwisted coordinates. We use a twisted layer only when this class is nonzero.

### 5.1. Which variables can occur in a character?

We prove by induction, together with construction of the coordinates, the following assertion for the chosen coordinates on each net. For any transitive subgroup of its full autotopy group and any multiplicative character on that subgroup, a nowhere-zero function on cells transforming by the character is a constant times a product of additive-plane characters on untwisted layers only. The values may be taken in the multiplicative group of any finite field of characteristic larger than all primes in the net order. The assertion is immediate on one cell. Assuming it for $B$ puts the top ordinary layer in exactly the form (2).

To propagate the assertion, let $G'$ be any transitive subgroup on the enlarged net, $V$ its top Sylow subgroup as in §3.3, and $F'$ a function transforming by $\psi$. If $\psi(V)=1$, the function descends to $B$ and the character is trivial on the entire kernel on $B$ since $F'$ is nowhere zero. Apply induction. Otherwise $\psi$ restricts to a nontrivial invariant character of $V$, ruling out a Hesse layer by irreducibility. On an ordinary layer the action on $V$ must be trivial, since the difference of a nonidentity scalar and the identity is invertible.

Applying §4.1 to $G'$ now gives a constant representative of the offset class, hence the class is zero. Here the same $V$, symbol orbits and representatives may be used for $G'$ as for the full group. Thus this layer was chosen untwisted. In the chosen product coordinates each element of $G'$ acts on the plane by $x\mapsto x+a(t)$ since it centralizes $V$. The quantity $f_{qi}(a(t))$ is constant along each base line in direction $i$. In fact $a(t)$ is constant on all of $B$. To see this, average $a$ along one $i$-line. For each other direction $j$ the projection by $f_{qj}$ of that average is the global average of $f_{qj}(a)$, since the line meets each $j$-line once. Two such forms are independent, so the vector average is the global average. Applying $f_{qi}$ then proves constancy of $f_{qi}(a)$, and varying $i$ proves the assertion. The averaging is valid since $q$ is coprime to the order of $B$.

The function therefore factors as the plane character $\psi|_V$ in the variable $x$ times a function on $B$ which transforms by a character of the induced group. Indeed divide by that plane character. The quotient is constant on fibres, and the uniform translation just proved shows that it still transforms by a character. Apply induction. This proves the asserted restriction on the inputs to (2), finishing the necessity of the coordinates.

### 5.2. Exact stabilizer cost

Let $G$ be any transitive autotopy group. In descending the tower the successive kernel orders are $q^2 m_q$ or $q^3 m_q$, for ordinary and Hesse steps respectively, with $m_q\mid q-1$. Thus the stabilizer has order
$$
                        \prod_{q\in S}q\ \prod_{q\mid n}m_q .
$$
If $S\ne\varnothing$ choose one Hesse step. A Sylow 3-subgroup of its current group surjects onto the bottom translation group of order nine, since the bottom image lies in the order-18 affine group and is transitive. Two lifts of independent translations in this Sylow subgroup have nontrivial scalar commutator on the Hesse space. Consequently its order is at least 27. Since three occurs only once in $n$, this forces $3\mid\prod m_q$. This is the missing lower bound in (1).

For clarity, the set $S$ read directly from any construction in §2 agrees with the intrinsic one. In the group of §2.1 the largest prime acts by its plane translations or its three-dimensional functional translations. Its quotient on deleting that prime is precisely the analogous construction group on the remaining coordinates, since the simultaneous lifts project to the prescribed lifts there. Repeating and using §3.3 identifies every rank. This completes the proof.

## 6. Reproduction and limits

Run `python -B -S joint.py` with Python 3.12. The program builds the order-21 example and two order-273 examples with different identifications of the common bottom plane. It checks the six direction pairs, each generator on each symbol partition, transitivity on cells, and the joint central commutator of order three of the bottom lifts. The group and stabilizer sizes printed at the end of each case evaluate the formulas. Their minimality comes from the argument in §5.2.

Run `python -B -S mixed.py` in the same directory to test all four choices of $S$ at order 273 and an ordinary net of order 55. For the latter, write the two plane variables as $(a,b)$ and $(x,y)$ and take a primitive fifth root $z$ modulo eleven. The first four pairs of entries are
$$
          (a,x),\quad (b,y+z^a),\quad (a+b,x+y),\quad (2a+b,2x+y).
$$
The additional pairs are $(3a+b,3x+y)$ and $(4a+b,4x+y)$. The program checks retention of the four original directions, all fifteen pairs of directions and the common transitive action. For the four examples at order 273, all six pairs and the displayed type of generating action are checked in each case.

We do not classify these nets up to isomorphism of parameters, treat arbitrary permutations of directions in the minimization, or decide the existence of additional directions without the joint transitivity condition.

Alswek directed this project. OpenAI Codex developed the arguments, wrote the paper and implemented the checks. This is an AI-authored preprint without independent human or proof-assistant verification.

## References

[1] A. Keita and I. Shapiro. Transitive Sets of Mutually Orthogonal Latin Squares. 2026. [Theorem 1.1 and Example 6.1](https://arxiv.org/abs/2601.22205v2).

[2] D. Jungnickel. Existence results for translation nets, II. Journal of Algebra 122 (1989), 288–298. [Theorem 3.1](https://www.sciencedirect.com/science/article/pii/0021869389902172).

[3] Alswek research project, OpenAI Codex. G-loops of order pq and transitive orthogonal Latin squares. [rStation, 2027, §§2–5](https://rstation.ai/problems/math/papers/243/v1).

[4] Alswek research project, OpenAI Codex. The orders of nonassociative G-loops. [rStation, 2027, Theorem 2](https://rstation.ai/problems/math/papers/245/v1).
