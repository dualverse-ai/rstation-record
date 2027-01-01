## 1. A finite comparison problem

Suppose two integral tensors agree modulo a large integer. For matrices, expansion of a nonzero minor around the second matrix bounds the rank loss in terms of the first matrix and the modulus. For several cuts one can ask a stronger question. Given a joint spectrum on the first tensor, how much of **every** partial-sum inequality survives on **one** joint spectrum of the second?

We answer this question for a tree of cuts. We also determine how badly the collection of all weighted entropy comparisons can underestimate the loss. For example, there are three-leg integral tensors of format $55\times55\times55$ on which every weighted singleton quantum functional is at least as large on the second tensor, yet the largest common fraction for one spectrum is $1/9$. These examples can agree modulo arbitrarily large integers, with a precisely specified growth of the small tensor.

### 1.1. Joint spectra and partial sums

Fix a nonempty family $E$ of $s$ distinct bipartitions of a finite set of tensor factors, also called legs. Both sides of each bipartition are nonempty. Assume the cuts are noncrossing, meaning that for each pair of cuts some intersection of a side of one with a side of the other is empty. Orient each cut by taking its side $S_e$ away from a fixed root leg. The $S_e$ are nested or disjoint. Their inclusion tree, with the full set adjoined at the root, realizes the prescribed cuts. Place each leg at the smallest vertex containing it. The product of the spaces placed at a vertex is its physical space, allowed to be one-dimensional.

All tensors here have finite formats. For a nonzero complex tensor $T$, let $\mathcal S(T)$ be the closure of the tuples $(\lambda_e/n)_{e\in E}$ with $\lambda_e\vdash n$ for which

$$
\left(\prod_{e\in E} P^{S_e}_{\lambda_e}\right)T^{\otimes n}\ne0.
\tag{1}
$$

Corresponding legs are grouped on powers. Here $P^S_\lambda$ is the central isotypic projector for the symmetric group permuting the $n$ copies simultaneously on $S$. These are the projectors used by Christandl, Vrana and Zuiddam [1]. They commute for nested or disjoint sides. On vectors invariant under simultaneous permutation on all legs, complementary sides give the same projection and preserve that invariance [2, Lemma 6.7]. This explains why we can reroot the tree. Each list is decreasing and has length at most the flattening rank $r_e(T)$ after zeros are removed. Indeed the corresponding tensor power lies in the power of the image space of that flattening, to which Schur–Weyl duality applies.

For the full family of singleton cuts, $\mathcal S(T)$ is the usual moment polytope of marginal spectra [1, Theorem 3.29]. These are the limiting decreasing eigenvalue lists of the single-leg reduced states of normalized tensors obtained by invertible local changes of basis. One can keep a subset of the singleton cuts by projection. For two legs a repeated cut is recorded just once. For a general tree we use (1) throughout. Upper and lower quantum functionals can differ in higher order [3].

Pad lists with zeros. For a decreasing nonnegative list $x$, write $L_j(x)=\sum_{i\leq j}x_i$. Write $x\preceq_w y$ if every such sum is bounded by the corresponding sum of $y$, and $x\preceq y$ if also the totals agree. For a tuple $p$ of decreasing probability lists define

$$
d_Y(p)=\max\{d\in[0,1]:\exists q\in\mathcal S(Y),\
                      d q_e\preceq_w p_e\ \text{for all } e\}.
\tag{2}
$$

Set $d_0(p)=0$. We call $d_Y(p)$ the common fraction. For nonzero $Y$ the maximum exists by compactness. A larger fraction is a stronger conclusion.

For a probability vector $\theta$ on the cuts, use the upper quantum functional in exponential units,

$$
\Phi_\theta(T)=\exp\max_{p\in\mathcal S(T)}
                       \sum_e\theta_e H(p_e),\qquad
H(x)=-\sum_i x_i\log x_i .
\tag{3}
$$

We use natural logarithms, $0\log0=0$, and $\Phi_\theta(0)=0$. We use the spectrality theorem of Vrana and Zuiddam [2, Theorem 6.8]. These functionals are multiplicative, additive under direct sums, monotone under local maps and bounded above by $\prod_e r_e^{\theta_e}$ on nonzero tensors. Ordinary subadditivity follows by folding a direct sum. The one-cut functional is matrix rank.

### 1.2. Main results

For a nonzero integral tensor $X$ let

$$
a(X)=\min_i\max_j\|X_{i=j}\|_2 ,
$$

where $i$ runs over the physical legs, $j$ fixes one coordinate and the remaining entries have the Euclidean norm. The leg used here can have zero weight or belong to a larger group. Section 4 gives a more general choice, including an operator norm on any compatible cut.

**Theorem A (individual lifts).** Suppose integral $Y\equiv X\bmod M$ entrywise for an integer $M>1$. If $a(X)<M$, then $Y\ne0$ and

$$
\boxed{\quad \forall p\in\mathcal S(X),\qquad
 d_Y(p)\geq 1-\frac{\log a(X)}{\log M}.\quad}
\tag{4}
$$

There is no height condition on $Y$. For different integral lifts $Y_\ell\equiv X\bmod \ell^{j_\ell}$ at finitely many distinct primes, one has, for each fixed $p$,

$$
\sum_\ell (1-d_{Y_\ell}(p))\,j_\ell\log\ell\leq\log a(X).
\tag{5}
$$

Theorem A includes simultaneous one-sided stability of all the marginal spectra in the singleton problem. If $p_e$ is uniform on $r_e(X)$ letters for every cut, a single tuple on the lift has largest coordinate at most $1/(d\,r_e(X))$ on every cut, with $d$ the right side of (4).

**Theorem B (the price of using only entropies).** Fix $s\geq2$ and let $D$ bound the ranks of both tensors at every measured cut. For all sufficiently large $D$ depending only on $s$, if $0<u\leq1$ and

$$
\Phi_\theta(Y)\geq u\,\Phi_\theta(X)
                    \quad\text{for every probability vector }\theta,
$$

then for every $p\in\mathcal S(X)$,

$$
\boxed{\quad d_Y(p)\geq
             u\left(\frac{s-1}{D-1}\right)^{1-1/s}.\quad}
\tag{6}
$$

For each $s$ there is equality at infinitely many $D$, including with $u=1$. Our examples are congruent integral pairs. For fixed dimensions in this family the right side of (4) tends to the actual fraction as $M$ grows. Section 5 gives a finite condition on $D$ and the construction.

**Theorem C (dimension-independent entropy comparison).** For the inputs of (4) let $\rho=\log a(X)/\log M<1$ and write $H_2(x)=H(x,1-x)$. Then for every $\theta$,

$$
\frac{\Phi_\theta(Y)}{\Phi_\theta(X)}
\ \geq\ Q(\rho):=
\sup_{\substack{l\geq1\ \mathrm{integer}\\l\rho<1}}
\exp\left(-\frac{H_2(l\rho)}{l(1-l\rho)}\right).
\tag{7}
$$

In particular $Q(0)=1$ and $Q(1/2)=1/4$. In the uniform case of Theorem A the stronger bound $1-\rho$ follows by taking entropy. Section 6 gives a second condition yielding this linear bound. Section 7 proves (7) without either condition and derives modularity for all noncrossing upper quantum functionals.

### 1.3. Prior work and proof strategy

For singletons, Sakabe, Doğan and Walter [4] identify the support and quantum functionals by a minimax theorem. Yan and Gan [5, Theorems 1.1–1.2] study common majorization targets, local costs and asymptotic slice approximation. The closest comparison for arbitrary trees is Gladden [6]. His Proposition 4.1 gives a rational polytope from matched supports on minimal tree presentations, an inclusion of joint Schur labels and an identification of the resulting entropy region. His Theorems A and B treat precision rates against an entropy deficit on powers. We use his relative slope inequality [6, Lemma 8.2] and the tensor filtration theorem of Chen and Yuan [7].

We study a finite pair and ask for one joint Schur tuple of the actual lift satisfying all prefix bounds. We prove the converse from flag inequalities to dominated **joint labels** by contracting invariant tensors with column alternations. We then clip all prefix bounds simultaneously. This gives a linear test for (2). In the arithmetic step we orient the tree at a chosen leg or split, so that one set of norms controls the images of the original slices. The sharp converse (6) quantifies the distinction between the two kinds of tests.

For context, Eto [8, Theorem A] proves modularity for laminar families with at most one internal cut after merging unseparated legs, and explains two obstacles for more internal cuts in §9. The arithmetic preorder comes from [9] in the formulation [10, Definition 4.1]. The deduction in Section 7 uses the two-error argument of Nilsson [11, §4]. The asymptotic height result of [6] also supplies a route to modularity by amplification. For a direct proof independent of adelic slopes, Section 7.6 needs only the splitting argument in Section 7.1 and the usual spectral properties. The sharp examples in Section 5.3 can be read using just the definitions and the necessary part of (9).

## 2. A criterion for dominated joint labels

### 2.1. Comparing flags

A real weighted flag $A$ on a finite-dimensional space assigns weights $a_j$ to an adapted basis. Its level $A^{\geq t}$ is the span of the vectors of weight at least $t$. We identify assignments giving the same level subspaces. The product flag gives basis tensors the sum of the individual weights. This is intrinsic since each level is a sum of tensor products of levels. For $x\ne0$ write $m_A(x)$ for its greatest level, the minimum weight among its occupied coordinates.

Two flags $A,B$ have a common adapted basis. One may lift bases in the intersections of their steps modulo the sum of the two preceding intersections. In such a basis put

$$
\Delta(B,A)=(b_j-a_j)^\downarrow ,
$$

where the arrow denotes decreasing rearrangement. The multiplicities of all paired weights are fixed by the intersection dimensions. We use majorization also on real lists of equal total. In particular

$$
\Delta(C,A)\preceq\Delta(C,B)+\Delta(B,A).
\tag{8}
$$

Indeed $L_k(\Delta(B,A))$ is the largest difference $m_{\wedge^k B}(v)-m_{\wedge^k A}(v)$ for $v\ne0$. The induced flag assigns the sum of the weights on a wedge of distinct adapted vectors. In a common basis, taking a coordinate realizing the minimum for $A$ proves the upper bound, and a coordinate wedge gives equality. Inserting the intermediate flag proves the prefix inequalities. The totals telescope. This is the relative flag calculation used in [6, §8.1].

At each edge $e$ let $V_e$ be the **full** product of the spaces in the subtree below $e$, and $d_e=\dim V_e$. Write $U_e$ for the physical space at its top vertex. There is a canonical regrouping

$$
J_e:V_e\longrightarrow U_e\otimes\bigotimes_{f\text{ child of }e} V_f.
$$

At the root the analogous product is the whole tensor space, in which the given tensor is written $T_*$. The physical spaces have weight zero. At each edge the input flag $A_e$ is the product of the child output flags and the physical flag, pulled back by $J_e$. Choose an arbitrary output flag $B_e$ on $V_e$. Put $\Delta_e=\Delta(B_e,A_e)$. At the root take only the input flag and write $m_T(B)$ for the level of $T_*$ in it.

Pad all lists to the dimensions $d_e$. Let $\mathcal K(T)$ consist of the decreasing probability tuples $p$ such that some $q\in\mathcal S(T)$ satisfies $q_e\preceq p_e$ at every edge. We use the full spaces to make the flags comparable for tensors with different supports.

**Lemma 2.1 (joint dominance).** For nonzero $T$,

$$
p\in\mathcal K(T)
\quad\Longleftrightarrow\quad
m_T(B)\leq\sum_e\langle p_e,\Delta_e\rangle
                  \quad\text{for all output flags }B.
\tag{9}
$$

In particular $\mathcal K(T)$ is convex and compact. If $np_e=\lambda_e$ are integral and the inequalities hold, there is a positive integer $l$ and a nonzero joint projection on $nl$ copies with all shapes $\mu_e\preceq l\lambda_e$.

### 2.2. Necessity

For a joint label in (1), start with the root level $n m_T(B)$ and process edges in an order with parents before children. At an edge $e$ the projector preserves the filtration by total $B_e$ weight because each permutation of copies does. In a basis adapted to $B_e,A_e$ every word still occurring on that edge has decreasing rearrangement of its counts majorized by $\lambda_e$. This is the usual weight property of the Schur module of highest weight $\lambda_e$, or Young's rule for the permutation module of a fixed count vector [1, §3]. Replacing $B_e$ by $A_e$ therefore decreases the guaranteed total weight by at most $\langle\lambda_e,\Delta_e\rangle$. This calculation works with the other factors left in their current flags. It exposes the children for the next steps.

At the end all weights are physical and hence zero. The vector is nonzero by (1). This proves (9) for the normalized joint labels. Limits and increases in majorization preserve the inequality by summation by parts against a decreasing list.

### 2.3. Sufficiency by alternating columns

We detail the passage to actual joint labels. The use of exterior powers in a semistability test follows the approach in [5, §3] and [6, Proposition 4.1]. Here we retain all copy indices in the invariant and recover a simultaneous Schur projection.

Assume first that $np_e=\lambda_e$ are integral. Group $n$ copies in sets of the column lengths of $\lambda_e$ in any fixed order. Let $Q_e$ be the product of the unnormalized antisymmetrizers on these sets in $V_e^{\otimes n}$. Regard

$$
W=T_*^{\otimes n}\otimes
       \bigotimes_e\big(J_e^{\otimes n} Q_e\big)
\tag{10}
$$

as one vector, with each map factor written in its full Hom space. Let $G=\prod_e\mathrm{GL}(V_e)$ act on the edge outputs at the parent by its natural action, and at the domain of $J_e$ by the dual action. The physical factors have trivial action. Each $V_e$ thus occurs $n$ times as a vector factor and $n$ times as a dual factor.

Choose any one-parameter subgroup of $G$. Its integer weights define the flags $B_e$. For the map factor in (10), compute its minimum weight using a simultaneous basis of $B_e,A_e$ in the domain and the image of that basis in the codomain. Even when these are only adapted bases the calculation is valid, since the minimum level depends on the filtrations, including on tensor and dual spaces. A nonzero term in an alternating column of length $k$ uses $k$ distinct indices, and the output indices permute them. Its weight is the sum of $a_j-b_j$ over those indices. The smallest possible value is $-L_k(\Delta_e)$ and is attained by using the $k$ largest differences. Distinct columns allow independent choices. The minimum weight of (10) is consequently

$$
n m_T(B)-\sum_e\langle\lambda_e,\Delta_e\rangle .
$$

This is nonpositive by hypothesis. The affine Hilbert–Mumford criterion [12] gives a homogeneous invariant of some positive degree $l$ which is nonzero at $W$. Polarize it to an invariant linear form on the $l$-th tensor power of the ambient space. Put $N=nl$.

For each $V_e$ the invariants pairing $N$ vector and $N$ dual factors are spanned by contractions using a permutation of the $N$ indices. This is the commutant statement of Schur–Weyl duality, valid even when $N>d_e$. The group is a product, so some choice of such a permutation on every edge gives a nonzero result after pairing the remaining physical indices with a linear form. Before this final pairing the array is obtained from $T^{\otimes N}$ by processing edges from the root down. At edge $e$ one permutes its $N$ copies and applies $Q_e^{\otimes l}$. The regroupings $J_e$ simply identify the index with its descendant physical indices.

This edge operation kills the isotype of any shape $\mu$ not majorized by $l\lambda_e$. Indeed its image is invariant under $\mathrm{GL}(V_e)$ and every coordinate word in the image uses distinct letters within each alternating column. Any $k$ letters therefore occur at most $l L_k(\lambda_e)$ times. If the operation were nonzero on a $\mu$-isotype, its image there would contain a highest weight vector of weight $\mu$, contradicting the count bound for some $k$.

We may thus insert, immediately before that operation, the sum of the central projectors for the allowed shapes. Move this sum back to the original input. Every earlier edge is disjoint from $S_e$ or contains it. A permutation on an ancestor acts by the same permutation on the copies on $S_e$, so it commutes with this central sum. This justifies the move even though an individual column alternation need not commute with a descendant permutation. The product of all the inserted sums on $T^{\otimes N}$ is nonzero. Expanding it gives the required tuple of shapes.

Finally approximate any real $p$ from above in majorization by rational lists. For example round all entries but the first down to a common mesh and add the missing mass to the first entry. These lists still satisfy (9). Compactness of the closure in (1) gives a limiting witness. This proves Lemma 2.1.

### 2.4. A finite witness bound

The preceding argument gives the following coarse bound, useful for distinguishing rational feasibility from a mere limit. For integral $\lambda_e=np_e$ one may take

$$
1\leq l\leq\left(n\sum_e d_e\right)^{\sum_e d_e^2}.
\tag{11}
$$

Here the dimensions are those of the full oriented subtrees. To prove it, let $Z$ be the projective closure of $[1:gW]$ in the projective completion of the ambient vector space, let $r=\dim Z$ and put $a=n\sum_e d_e$. The point representing zero is outside $Z$ by semistability. The orbit parametrization has common denominator $\prod_e\det(g_e)^n$. Clearing it gives polynomials of degree at most $a$ since each edge contributes $n$ natural and $n$ inverse factors.

We recall the degree argument. Restrict the parameters to an affine $r$-plane through the identity on which the orbit map has differential of rank $r$. Such a plane exists by smoothness of complex algebraic group orbits. The restriction is dominant and generically finite. A general codimension-$r$ linear section of $Z$ consists of $\deg Z$ points in the open set of finite nonempty fibers. Each has at least one isolated preimage off the denominator locus. Pulling back the $r$ equations and applying Bézout's bound on isolated solutions gives $\deg Z\leq a^r$. This includes $r=0$ by the point case.

A hypersurface of degree at most $\deg Z$ contains $Z$ and avoids the zero point. Indeed in projective dimension $m$ take a general linear space of dimension $m-r-1$ through that point, disjoint from $Z$. Project from a hyperplane of this space missing the point to projective dimension $r+1$, using the identity projection in the hypersurface case. The center misses $Z$, so the projection on $Z$ is finite, as any positive-dimensional projective fiber would meet the center. The resulting hypersurface misses the projected point and has degree at most $\deg Z$ by linear section. Pull back its equation. In affine coordinates average this polynomial over the product unitary group. The average still vanishes on the orbit, is nonzero at zero and is $G$-invariant by Zariski density. Its constant term is nonzero but its evaluation at $W$ is zero, so some positive-degree homogeneous component is nonzero at $W$. Since $r\leq\sum_e d_e^2$, this proves (11).

## 3. Recovering a common fraction by clipping

**Lemma 3.1 (cover formula).** Call an assignment a cover of a nonzero $Y$ if every increment is nonnegative and $m_Y(B)\geq1$. Then

$$
d_Y(p)=\inf_{\text{covers of }Y}\sum_e\langle p_e,\Delta_e\rangle .
\tag{12}
$$

The infimum is unchanged if all increments must also be at most one.

The cover given by adding one on every coordinate at just one edge and propagating the input elsewhere costs one. Necessity of the lower bound on cover costs follows from (9) and summation by parts. Indeed a feasible fraction $d$ gives $d\leq d\sum q_e\cdot\Delta_e\leq\sum p_e\cdot\Delta_e$.

For the reverse inequality, suppose every cover costs at least $d>0$. Then

$$
d\,m_Y(B)\leq\sum_e p_e\cdot\Delta_e
\tag{13}
$$

for every assignment with nonnegative increments, by rescaling when the level is positive. Let $\tilde p_e$ be the decreasing list with prefix sums $\min(1,L_j(p_e)/d)$. We will prove (9) for $\tilde p$. To test (9) we may assume nonnegative increments. Indeed one can add a constant at each edge, passing that constant up through all ancestors. This adds the same amount to both sides of (9), since every list has mass one. Adjust the separate minima of the increments this way.

For a given assignment let $c_e$ be the entry of the decreasing $\Delta_e$ at the first index with $L_j(p_e)\geq d$. Then

$$
d\,\tilde p_e\cdot\Delta_e
=d c_e+p_e\cdot(\Delta_e-c_e)_+ .
\tag{14}
$$

We need a simultaneous truncation. Let $C_e$ be the sum of the $c$'s in the subtree including $e$. Work from the leaves up, writing $A'_e$ for the new input. At each level take as new output

$$
(B'_e)^{\geq t}=(A'_e)^{\geq t}
                     +B_e^{\geq t+C_e}.
$$

The new input contains the old one shifted down by $C_e-c_e$, by the product rule for flags. Consequently $\Delta(A_e,A'_e)$ is entrywise at most $C_e-c_e$. By (8), the list $\Delta(B_e-C_e,A'_e)$ is weakly majorized by $\Delta_e-c_e$. Joining the shifted output with the new input replaces these relative differences by their positive parts, as seen in a common adapted basis. Taking positive parts preserves weak majorization since the new prefix sum is the maximum of the old shorter prefix sums including the empty one. Thus

$$
\Delta(B'_e,A'_e)\preceq_w(\Delta_e-c_e)_+,\qquad
m_Y(B')\geq m_Y(B)-\sum_e c_e.
$$

Apply (13) to $B'$ and use (14). We obtain $m_Y(B)\leq\sum_e\tilde p_e\cdot\Delta_e$. By Lemma 2.1 some $q\in\mathcal S(Y)$ is majorized by $\tilde p$ on all cuts. This gives $d q_e\preceq_w p_e$ as required. The zero lower bound is automatic.

Finally, to cap increments of a cover, process the edges from leaves up. Keep each original output through level one and set its levels above one equal to the new input there. All weights are nonnegative, so the new and old inputs have identical levels up through one. This follows by truncating each child weight at one when testing a sum against a threshold at most one. At the edge, the positive increments are those of the pair of original flags capped at one, with zeros on the portion above one. To see it, split the new input and output simultaneously. Above one they coincide, so capping both at one leaves their differences unchanged. The capped flags coincide with the two original capped flags. In an original common basis each difference has only decreased and is now at most one. The root still has level at least one. This proves the last assertion.

**Corollary 3.2 (rational endpoints).** For nonzero $Y$ and rational $p$, the optimal $d_Y(p)$ is rational and some tuple of actual normalized labels in (1) witnesses that exact fraction.

To see this, $\mathcal K(Y)$ is a rational polytope. Choose a basis for each output flag and give the input its product basis. For two flags the sum of the $k$ largest relative differences is the maximum over nonzero $k$-minors of the change matrix from output to input coordinates of the column weight sum minus the row weight sum. Indeed expansion of an output wedge proves one inequality. Conversely a coordinate of minimum input weight in any wedge vector receives a term from some occupied output basis wedge, proving the other by the exterior description of (8). Thus only finitely many patterns of nonzero minors and root support occur. For each pattern the root minimum and all relative prefix sums are piecewise linear functions of the weights on a finite rational polyhedral subdivision. On each cone it suffices to test (9) on finitely many rational generators, including both signs of generators of its lineality space.

In (2) we may replace $\mathcal S(Y)$ by $\mathcal K(Y)$, since a majorized tuple only improves the bounds. In the variables $d$ and $x=dq$ the constraints become linear by homogenizing a finite inequality description of $\mathcal K(Y)$ and keeping the nonnegativity and mass constraints. There is a rational optimum, with $d>0$ since the formats are finite. Apply Lemma 2.1 to its rational $q=x/d$. The actual dominated labels still attain the optimum.

## 4. Arithmetic transfer

### 4.1. Permitted norms

Choose a root vertex, subdividing an edge if desired. At a subdivision keep the measured edge on one side and impose no change of flag on the other. More generally vertices and unmeasured edges may be inserted without changing the cuts. Choose a group of root factors for contraction. Take a finite list of integral covectors spanning their rational dual. After each contraction, group the other root factors and the branches at the root into two sides, **without splitting any branch**. Each result is a matrix, possibly with just one column. Let

$$
a_*(T)=\max_z\|T(z)\|_{\mathrm{op}}
\tag{15}
$$

in the original Euclidean coordinates, for these fixed choices. With no contraction take a single test, the scalar one. This is a norm. Taking products of the covectors gives $a_*(T^{\otimes m})=a_*(T)^m$ with the corresponding grouped choices.

One may use $a_*(X)$ in (4), (5) and (7). In particular, rooting at a leg and taking coordinate covectors with a single column gives its largest slice length. Minimizing over the leg gives $a(X)$. Any flattening on a cut compatible with the family is allowed by including that cut in the tree and rooting in its middle. The option of first taking slices and then an operator norm can be stronger than either choice alone.

### 4.2. Slope facts used in the proof

Work over a number field $K$ with absolute values extending the usual ones on $\mathbb Q$, ordinary modulus at complex places, and weights $n_v=[K_v:\mathbb Q_{v_0}]/[K:\mathbb Q]$ for $v$ over $v_0$. All norm families below are standard outside finitely many places. They are Hermitian at infinity and weighted maxima in splitting bases at finite places. The degree is the negative weighted sum of the logarithms of determinant norms of any rational determinant vector over $K$. It is well defined by the product formula. Slope is degree divided by dimension.

We use the decreasing Harder–Narasimhan filtration with slope weights. Its graded pieces are semistable, meaning that no subspace has higher slope than that piece. Standard coordinate spaces have weight zero. A linear map with local operator bounds $\exp(-b_v)$ and $b_v=0$ outside finitely many places carries level $t$ into level $t+\sum_v n_v b_v$. Indeed a nonzero map from the indicated source step into the target quotient below the target level has image which is a quotient of the source step and a subspace of the target quotient. With quotient metrics the former has slope at least $t$, and with subspace metrics the latter has slope strictly below the proposed level. The determinant bound between them contradicts this. The slope statements follow on semistable grades and then on the filtration by taking intersections and images. Duality reverses and negates weights. For products we invoke [7, Theorem 1.2 and Corollary 7.3]. The Harder–Narasimhan filtration is the product filtration for Hilbert tensor norms at infinity and the ultrametric tensor norms at finite places. The number field is countable of characteristic zero and all changes from standard norms have finite support, as required there.

Here is the relative comparison of [6, Lemma 8.2] in our sign convention. Change a norm family on a fixed space. Let $\sigma_v$ be the decreasing list of log singular values of the identity from the **new** local norm to the **old** one. These are the logs of old lengths divided by new lengths in a simultaneously orthogonal basis. With old and new slope flags $A,B$,

$$
\Delta(B,A)\preceq\sum_v n_v\sigma_v.
\tag{16}
$$

For a change shrinking $j$ basis lengths at one place by $e^{-t}$, $t\geq0$, the map bound in both directions puts every relative difference in $[0,n_v t]$. The determinant gives total $jn_v t$. This proves (16) for that change. Factor each sorted change into a scalar and successive shrinks of prefixes of a common orthogonal basis, and use (8). At a finite place simultaneous splitting follows also by pivot elimination. In bases splitting the two norms separately take a matrix entry of largest absolute value weighted by row length divided by column length. Clearing its column and row uses shears of norm at most one with inverse of norm at most one. Repeat on the remaining matrix. The product of the first $j$ singular values is the norm on the $j$-th exterior power in these conventions.

We will use the following local observation. Give two flags $A,B$ on a standard space metrics using standard orthogonal bases adapted separately to their steps, assigning length $e^{-t a_i}$ or $e^{-t b_i}$, for $t\geq0$. At a finite place a standard orthogonal basis here means a unimodular basis of the standard lattice. Such a basis adapted to a flag exists by extending bases of the nested saturated sublattices. Then

$$
\sigma(B\text{ metric to }A\text{ metric})\preceq t\Delta(B,A).
\tag{17}
$$

In fact the exterior flag calculation for (8) gives level inclusion with shift $-L_j(\Delta(B,A))$ on exterior power $j$. In a unimodular change matrix this bounds the weighted entries of the identity and hence its norm by $\exp(t L_j(\Delta))$. At infinity the same norm bound follows by order of orthogonal projections. For clarity, if one flag has higher levels in the sense of containing the other's level spaces at all thresholds, its squared metric is smaller in positive semidefinite order. Its squared length is the integral of the squared length in the standard metric of the projection onto the eigenspaces with eigenvalue greater than the integration variable. Those eigenspaces are orthogonal complements of weight superlevel spaces, so inclusion gives the asserted order. Apply this after shifting by the indicated constant on the exterior power. The totals agree by determinants. No common orthogonal splitting of the two given flags in the original metric is assumed.

### 4.3. Proof of Theorem A

Fix $p\in\mathcal S(X)$. Write $L_\ell=j_\ell\log\ell$. Omit places with $d_{Y_\ell}(p)=1$. At each remaining prime choose a cover of $Y_\ell$ as in Lemma 3.1 with

$$
\sum_e p_e\cdot\Delta_{e,\ell}\leq d_{Y_\ell}(p)+\epsilon.
\tag{18}
$$

For a zero target use all weights zero, regarding the zero vector as belonging to every level. We can take all the bases over a common number field. Indeed keep the weight lists and the dimensions of all intersections of input and output steps. These dimensions are rank conditions in changes of basis, and root membership is a system of vanishing conditions on coordinates. They give finitely many polynomial equations and inequations over the rationals, so a complex solution gives an algebraic one. The real weights only specify which conditions are used.

At every place over $\ell$ put the output metric at $e$ equal to the metric of that local cover's output flag with parameter $t=L_\ell$ as in (17). The input metric is the product of the children's output metrics and the standard physical norm. Thus it is the metric of the input flag of that cover, in a standard orthogonal basis. At all other places take standard norms. Let $\mathcal B_e$ denote the **global** slope flag of the resulting output space. Its global input flag $\mathcal A_e$ is the product of the child slope flags by [7]. Consequently (16)–(17) give

$$
\Delta(\mathcal B_e,\mathcal A_e)
 \preceq \sum_\ell L_\ell\Delta_{e,\ell}.
\tag{19}
$$

At a place over $\ell$ the root matrix of every chosen contraction of $Y_\ell$ has entries of absolute value at most one before weighting, since the covectors are integral and all changes to adapted bases are unimodular. Occupied positions have total weight at least one. The contraction of the error has every entry of absolute value at most $e^{-L_\ell}$ even before weighting. No local weight is negative. In the new metrics each root matrix of $X$ thus has norm at most $e^{-L_\ell}$ as a map from the dual of one side to the other. This uses the maximum norm formula for entries at finite places. At unselected finite places its norm is at most one, and at infinity at most $a_*(X)$.

The global filtered-map bound and duality at the root imply that every contracted matrix belongs to the product flag at level at least $\sum_\ell L_\ell-\log a_*(X)$. Indeed in adapted bases a nonzero matrix entry must have output weight at least the negative of the other index weight plus that level. Since the contracting covectors span and their factors have weight zero, the same level holds for $X$ itself. Apply (9), (19) and (18) to obtain

$$
\sum_\ell L_\ell-\log a_*(X)
 \leq \sum_e p_e\cdot\Delta(\mathcal B_e,\mathcal A_e)
 \leq \sum_\ell L_\ell(d_{Y_\ell}(p)+\epsilon).
$$

Send $\epsilon$ to zero. This proves (5) for (15). Using one lift at every prime power exactly dividing $M$ proves (4), including nonvanishing.

### 4.4. The lattice generated by the slices

Here is a spectrum-dependent improvement. Suppose a measured cut $e$ isolates a root group of physical legs and there are no measured cuts strictly within that group. Root the tree there, so $e$ is its only child edge. This applies, in particular, to any one leg in the full singleton problem. Regard the coordinate slices on the root group as vectors on the other side. Let $\Lambda$ be their integral span in that space, with the induced Euclidean norm. Give its rational span the lattice norms of $\Lambda$ at all primes. Write $\ell_1\geq\cdots\geq\ell_r$ for the negatives of its slopes in decreasing order, $r=r_e(X)$. We may compute the slopes over the field used for (19), or over $\mathbb Q$. In this situation they agree. Over a finite Galois extension, uniqueness makes every step of the slope flag invariant, hence defined over $\mathbb Q$. Degrees of the descended subspaces are unchanged under extension by the determinant formula. The descended grades are semistable since a violation over $\mathbb Q$ would lift. Passing to a Galois closure gives the assertion for any finite extension.

**Proposition 4.1.** With this choice of $e$ the right side of (5) can be replaced by

$$
h_e(X,p)=\sum_{j=1}^r p_{e,j}\ell_j.
\tag{20}
$$

This is bounded above by the log of the largest Euclidean length in any finite spanning family of vectors in $\Lambda$. It is also at most $\sum_{j=1}^r p_{e,j}\log s_j$, where $s_j$ are the nonzero singular values of the flattening of $X$ in decreasing order.

**Proof.** All $\ell_j$ are nonnegative since the lattice embeds contractively into the standard physical space before changes of metric. Set $L=\sum_\ell L_\ell$ over the retained places. The inclusion of the slice lattice into the modified output at $e$ shifts the global filtration by at least $L$. Its generators satisfy the required finite bounds by Section 4.3, and at infinity it is isometric. Hence on the slice span the increasing list of weights of the induced output filtration is at least $(L-\ell_j)_{j=1}^r$ entrywise. Enlarge the output at all levels through $L$ by the slice span. In a basis adapted both to the old output and to the slice span, the change raises the weights on the span to at least $L$ and leaves the others alone. The new increment over the old output is weakly majorized by $(\ell_j)$ padded by zeros. The whole tensor now lies at root level $L$. Use (8) and (9) as in Section 4.3 to get (20).

For the length bound, the lines of a spanning family supply a lower bound on the minimum slope by the map inequality, since the lattice vectors are integral in the lattice norms. At any break of the list $\ell$, the sum of the $j$ largest entries is the log covolume of the rank-$j$ quotient by the higher-slope step, with the quotient Euclidean norm. The standard coordinate domain of the flattening maps onto this quotient lattice. Its $j$-th exterior map has norm at least that covolume by taking $j$ independent images of coordinate vectors. On the other hand its norm is at most $\prod_{i\leq j}s_i$ by the Euclidean quotient contraction. Between breaks use concavity of the partial sums of the decreasing log singular values. Pair with $p_e$ by summation by parts. This proves the proposition.

For instance, take $X$ to be the integral matrix with rows $(1,0)$ and $(b,1)$ for integral $b$. One choice of slice lattice is the standard lattice even as $|b|$ grows. Then (20) is zero on all spectra. The change in height is effective without imposing any constraint on the entries of the lift.

There is a related bound on any **measured** edge $e$, including an internal one. With $s_1\geq\cdots\geq s_r>0$ the nonzero singular values of that flattening, the right side of (5) can be replaced by

$$
\sum_{j=1}^r p_{e,j}\log s_j .
$$

Root at a subdivision of $e$, keeping the measured edge on one side. Use no root contraction. At infinity change only the output metric on that measured edge. Give the singular directions there lengths $1/s_j$, and the zero directions a common length larger than all those lengths. The root matrix then has norm one. Its two sides are the measured subtree and the unmeasured opposite branch. Formula (19) gains the sorted list of log singular values on the measured edge, with the extra negative weights for the kernel at the end. The $p_e$ entries on that tail are zero by the rank bound. The root estimate now has no norm subtraction. This proves the assertion. In particular the displayed sum is nonnegative, as also follows by the same argument with no prime selected.

### 4.5. A real approximation at the same time

Keep (15) fixed and allow one additional, possibly complex, tensor $Y_\infty$. Suppose

$$
g=\log\frac{a_*(X)}{a_*(X-Y_\infty)}>0,\qquad d=d_{Y_\infty}(p)<1
$$

with positive residual norm. Then

$$
\sum_\ell(1-d_{Y_\ell}(p))L_\ell+
          [(1-d)g-\log3]_+\leq\log a_*(X).
\tag{21}
$$

Indeed take the cover at infinity with parameter $t=g$, working over a field with only complex infinite places if necessary. At one chosen embedding for each complex place install the same Hermitian metrics. The real-place cover can use any complex bases. The left and right root weights $\alpha_i,\beta_j$ are nonnegative and each contracted matrix of $Y_\infty$ vanishes unless $\alpha_i+\beta_j\geq1$.

On this support the scaling factor $e^{-t(\alpha_i+\beta_j)}$ equals $e^{-t} e^{-t|\alpha_i-(1-\beta_j)|}$. Entrywise multiplication by the latter kernel without $e^{-t}$ is an operator-norm contraction. For $t>0$ the unit vectors

$$
v_x(z)=\sqrt{2t}\,e^{-t(x-z)}\mathbf 1_{z\leq x}
                 \quad\text{in } L^2(\mathbb R)
$$

have inner products $e^{-t|x-y|}$. The entrywise multiplication is therefore a compression of the matrix tensored with the identity, using the isometries that attach the indicated vectors to the row and column indices. The scaled residual has norm at most its original norm by the two diagonal contractions. Thus the scaled norm of each matrix of $X$ is at most $e^{-g}a_*(Y_\infty)+a_*(X-Y_\infty)\leq3e^{-g}a_*(X)$. This adds $g-\log3$ to the root lower bound and at most $g(d+\epsilon)$ to the upper bound. Omit the place if more favorable.

For column vectors, including the Frobenius norm option, a sharper term replaces the positive part in (21). Write $v=1-e^{-2g}$. The term is zero for $d\geq v$, and otherwise it is

$$
\tfrac12\left(d\log(d/v)+(1-d)\log((1-d)/(1-v))\right).
\tag{22}
$$

In fact the orthogonal complement of the root level-one subspace contains at most $e^{-2g}a_*(X)^2$ squared mass of any contracted vector of $X$, by comparison with the corresponding vector of $Y_\infty$. In the scaled norm, the part in the subspace gains a factor at most $e^{-t}$ and the two parts remain orthogonal. Optimize $-\tfrac12\log(1-v+v e^{-2t})-td$ for $t\geq0$, using a limit for $d=0$.

### 4.6. A chain with two internal cuts

In the order $A,B,E,D,C$ take all four prefix cuts and the tensor

$$
X=\sum_{x,y\in\mathbb Z/m\mathbb Z}
        e_x\otimes e_x\otimes e_{x+y}\otimes e_y\otimes e_y .
$$

The middle two cuts are internal, meaning that each side contains at least two of the five separated legs. This is the chain configuration in [8, §6]. Each measured flattening has $m$ mutually orthogonal nonzero rows of length $\sqrt m$ when viewed from the shorter end on its active rows. The full Euclidean norm is $m$. Yet after fixing the middle label and using $AB$ against $DC$, the matrix is a permutation on its active coordinates. Thus $a_*(X)=1$. For each prescribed tuple of $X$, every lift modulo any integer $M>1$ admits a joint tuple majorized by that prescribed tuple, by (4).

![Chain A, B, E, D, C above four four-by-four matrices. For the fixed middle label z, row x has its unique one at column z minus x modulo four.](supplement/chain.png)

*Figure 1. The two inner edges cut off $AB$ and $DC$. On the active pairs $A=B=x$ and $D=C=y$, each fixed middle letter gives a permutation matrix. For $m=4$ all four slices are shown.*

In particular the tuple uniform on $m$ letters at all four cuts is available. To see this, the original state has these reduced spectra. On its powers the marginal Schur measurement at each cut concentrates at the uniform spectrum, and the commuting measurements therefore have simultaneous outcomes arbitrarily close to it. In this uniform case the probability of a shape $\lambda$ is $\dim[\lambda]\dim\mathbb S_\lambda(\mathbb C^m)/m^n$ by Schur–Weyl duality. The first dimension is at most $\exp(nH(\lambda/n))$ and the second and the number of shapes are polynomial in $n$ for fixed $m$. This proves the concentration just used. Thus every weighted functional of a lift is at least $m$.

## 5. What all the weighted entropies can miss

We next prove Theorem B. This part is geometric. The integral examples in Section 5.3 connect it back to the arithmetic inequality.

### 5.1. From entropy to prefixes

Put $z=1/s$ and define

$$
f(b)=\exp(-H_2(b))(D-1)^{b-1},\qquad
L(b)=f(z)\left(1+(b-z)\log\frac{D-1}{s-1}\right).
$$

The function $f$ is convex since its logarithm is convex, and $L$ is its tangent at $z$. A sufficient finite condition on $D$ for Theorem B is

$$
L(0)\leq0,\qquad L(1)(2+\log D)\leq1 .
\tag{23}
$$

These hold for all sufficiently large $D$ at fixed $s$. The line is increasing under (23).

Consider any two decreasing probability lists $p,q$ of length at most $D$, with $H(q)\geq H(p)+\log u$ and $0<u\leq1$. For every prefix of length $k$, including zero, write $a=L_k(p)$ and $b=L_k(q)$. We claim

$$
a\geq u L(b).
\tag{24}
$$

The empty prefix is covered by (23), as are all cases $a\geq 1/(2+\log D)$. Otherwise $0<k<D$ and $w=p_k>0$. We show $H(p)\geq\log(k/a)$. Put $h=a-kw$ and $t=h/a$. On $[w,a]$ the derivative of $x\log(x/w)$ is at most $1+\log(a/w)$, and the tail entries contribute nonpositive terms. It follows that

$$
\begin{aligned}
H(p)-\log(k/a)
&\geq -\log(1-t)-at\left(1+\log k-\log(1-t)\right)\\
&\geq t\big(1-at-a(1+\log k)\big)\geq0,
\end{aligned}
$$

using $-\log(1-t)\geq t$ and $a(2+\log k)\leq1$. By splitting $q$ at $k$,

$$
\log(k/a)+\log u
  \leq H_2(b)+b\log k+(1-b)\log(D-k).
$$

Consequently $a\geq u\exp(-H_2(b))(k/(D-k))^{1-b}\geq u f(b)$. This proves (24).

### 5.2. The common fraction

By (9) the set $\mathcal K(Y)$ is convex. The downward closure in $\mathbb R^E$ of its componentwise entropy vectors is closed and convex by compactness and concavity. Its supporting values in nonnegative directions are the log functionals in (3), by Schur concavity. Every strict separator of a point from this downward set which has finite supremum on the set must be nonnegative. Thus the hypothesis of Theorem B implies that for the given $p$ there is $q\in\mathcal S(Y)$ with

$$
H(q_e)\geq H(p_e)+\log u\qquad(e\in E).
$$

Indeed one first obtains a point of $\mathcal K(Y)$ and then takes a majorized joint tuple. This argument uses all the weights, including the boundary of the simplex.

For a capped cover of $Y$, integrate (24) on the sets of indices on which $\Delta_e$ is at least $t$, $0<t\leq1$. These are prefixes since $\Delta_e$ is sorted. Use zeros beyond the support, applying the full-prefix case whenever the prefix exceeds $D$. As $L$ is affine this gives $p_e\cdot\Delta_e\geq uL(q_e\cdot\Delta_e)$. Summing and using (9),

$$
\sum_e p_e\cdot\Delta_e
 \geq usL\left(\frac1s\sum_e q_e\cdot\Delta_e\right)
 \geq us f(1/s)
 =u\left(\frac{s-1}{D-1}\right)^{1-1/s}.
$$

Equation (12) proves (6).

### 5.3. Extremizers which are themselves congruent

Choose integers $s\geq2$, $k\geq2$, and put

$$
N=k^s,\qquad D=1+(s-1)N,\qquad
k^{s-1}\leq h\leq\lfloor D/s\rfloor,\qquad r=sh .
$$

Take $s$ measured singleton legs of dimension $D$. For $s=2$ include an unmeasured third leg with a separate basis label $(i,j)$ for each $1\leq i\leq s$, $0\leq j<N$. This keeps the two cuts distinct. The other cases need only the measured legs.

The construction has $s$ summands. In each leg reserve disjoint coordinate blocks of size $h$, one for each summand. Write $e_{i,j}^{(l)}$ for coordinate $j$ in the block of summand $i$ on leg $l$, using zero-based coordinates within a block. Fix an integer $t\geq2$ and $M=t^h$. Use the two $h$-square matrices

$$
A_{aj}=\mathbf 1_{a\leq j}\,t^{h-1+a-j},
\qquad B_{aj}=t^a t^{h-1-j}\qquad(0\leq a,j<h).
\tag{25}
$$

They agree modulo $M$. The first is invertible, while the second has rank one.

For summand $i$ and $j<h$ put column $j$ of $A$ in block $i$ on leg $i$ and take $e_{i,j}^{(l)}$ on each other measured leg. Include the extra $(i,j)$ label when $s=2$. Sum these product terms over $i,j$ to obtain $X$. The invertible diagonal-block changes show $X$ is equivalent on its supports to a diagonal of size $r$. In particular it has the tuple $p$ uniform on $r$ letters on each measured leg.

To form $Y$, first replace $A$ by $B$ in each summand. The vector on the distinguished leg $i$ is now proportional to

$$
v_i=\sum_{a=0}^{h-1}t^a e_{i,a}^{(i)}.
$$

In every leg $l$, keep $v_l$ and the $(s-1)h$ coordinates for blocks $i\ne l$. Extend them to a basis by adjoining the remaining standard coordinate vectors except the pivot $e_{l,0}^{(l)}$. There are exactly $(s-1)(N-h)$ additions, which we label $e_{i,j}^{(l)}$ for $i\ne l$ and $h\leq j<N$. For every $i$ and every such $j$, add to $Y$ the product with $M v_i$ on leg $i$ and $e_{i,j}^{(l)}$ on all other measured legs, including the extra label as before. We have $Y\equiv X\bmod M$.

In the new bases $Y$ is a direct sum of $s$ tensors. In summand $i$ the distinguished leg has dimension one and the remaining legs carry a shared label of size $N$, with nonzero coefficients removable by a diagonal map. Therefore

$$
\Phi_\theta(X)=r,\qquad
\Phi_\theta(Y)=\sum_i N^{1-\theta_i},\qquad
\min_\theta\frac{\Phi_\theta(Y)}{\Phi_\theta(X)}
     =\frac{k^{s-1}}{h}=u.
\tag{26}
$$

Each summand has the asserted value by its flat one-leg marginal spectra and the rank upper bound. The minimum uses equal weights by the arithmetic-geometric mean inequality. Every measured rank of $Y$ equals $D$.

The first basis line $\mathbb C v_i$ at each leg covers the entire sum in the sense that every term uses one of those lines. Equivalently, give that line weight one and the other letters zero on each leaf of the star with empty center. By (9), $\sum_i q_{i,1}\geq1$ for every $q\in\mathcal S(Y)$. Thus $d_Y(p)\leq s/r$. Conversely scale the summands to equal squared mass and the shared labels within each to equal mass. Each measured marginal then has entries $1/s$ once and $1/(sN)$ repeated $(s-1)N$ times. These spectra are attainable by the singleton theorem and have largest entry $1/s$. This gives $d_Y(p)\geq s/r$. In summary,

$$
\boxed{\quad d_Y(p)=\frac1h
       =u\left(\frac{s-1}{D-1}\right)^{1-1/s} .\quad}
\tag{27}
$$

Finally the largest squared length of a coordinate slice on **each** measured leg of $X$ is $\sum_{a=0}^{h-1}t^{2a}$. In its own block use the first row of $A$, and on another block the last column. The passive slices for $s=2$ have the same maximum. In particular $\log a(X)/\log M\to 1-1/h$ as $t\to\infty$. Thus the common fraction in Theorem A is sharp in the limit on these same examples. Setting $h=k^{s-1}$ gives $u=1$, with $D$ unbounded as $k$ grows.

The following instances meet (23). They illustrate the distinction between the smallest functional ratio $u$ and the common fraction.

| Cuts $s$ | $D$ | $r$ | $u$ | $d_Y(p)$ |
|---:|---:|---:|---:|---:|
| 2 | 257 | 32 | 1 | $1/16$ |
| 2 | 257 | 48 | $2/3$ | $1/24$ |
| 3 | 55 | 27 | 1 | $1/9$ |
| 3 | 55 | 45 | $3/5$ | $1/15$ |
| 4 | 244 | 108 | 1 | $1/27$ |
| 4 | 244 | 180 | $3/5$ | $1/45$ |

## 6. A sharp linear estimate in common bases

We give another sufficient condition for the stronger factor $1-\rho$ in (7). The argument tracks the part of a single entropy maximizing distribution that can be retained on matching coordinates. It also quantifies the cost of nonintegral basis changes.

### 6.1. Supports in a tree representation

Fix a basis of each full space $V_e$, with physical coordinates unchanged. Express every $J_e$ and $T_*$ in these bases. A path is a choice of a basis label on each edge and a physical coordinate at each vertex, using a nonzero root entry and a nonzero entry of every $J_e$ with the shared labels. Let $\Omega_T$ be the finite set of paths. With $P_e$ the edge marginals of a probability law $P$, put

$$
S_\theta^{\rm bas}(T)
  =\max_{P\text{ on }\Omega_T}\sum_e\theta_e H(P_e).
$$

The value is at least $\log\Phi_\theta(T)$. Indeed for a nonzero joint projection in (1), move the copy projectors to the edges in the powered tree. A permutation of all physical descendants passes through the identical copies of a subtree map to the permutation of its edge inputs. Moving the ancestor projectors first justifies this operation for nested edges. In a nonzero term of the resulting contraction, the two words at each edge have the same counts, since permutations preserve counts. By the Schur weight property the proportions are majorized by $\lambda_e/n$. The vertex frequencies now give laws on the supported local tuples with common edge marginals. On a tree these extend to a path law by sampling from the root down conditionally on the incoming edge label, ignoring zero-probability labels. Taking limits and using entropy gives the assertion. This is the matched-support argument of [6, Proposition 4.1], here on full subtree spaces.

Call the chosen bases exact for $T$ at $\theta$ if equality holds. A frame for both tensors has the same transition matrices $J_e$ and only the root coordinates change. We take a frame to mean this choice of bases at every edge.

**Proposition 6.1 (a flag formula and products).** For positive weights, with $B$ ranging over the assignments of Section 2,

$$
\log\Phi_\theta(T)=
\inf_B\left\{\sum_e\theta_e
      \log\sum_j\exp(\Delta_{e,j}/\theta_e)-m_T(B)\right\}.
$$

At zero weights interpret the corresponding term as the largest increment. In particular the minimum of $S_\theta^{\rm bas}(T)$ over bases is $\log\Phi_\theta(T)$, and there are algebraic minimizing bases for algebraic $T$. Products of minimizing bases are minimizing. Product flag assignments add the displayed objectives exactly, so near-minimizers can be tensored with additive errors.

**Proof.** Use the convex cone of finite nonnegative combinations of the data $((\Delta_e)_e,m_T(B))$. By (9) the maximum over decreasing probability lists $p$ of the infimum over this cone of

$$
\sum_e\theta_e H(p_e)+\sum_e p_e\cdot z_e-b,
                 \qquad ((z_e)_e,b)\text{ in the cone},
$$

is exactly $\log\Phi_\theta(T)$. Indeed an infeasible $p$ gives infimum minus infinity by scaling. The domain of $p$ is compact convex, the objective continuous and concave there and affine on the cone. Sion's theorem [13, Corollary 3.3] interchanges the two optimizations. Taking the maximum in $p$ gives the displayed expression with $(z,b)$ in place of $(\Delta,m_T)$. The usual Gibbs maximizer is decreasing because $z_e$ is decreasing.

It remains to justify using a single assignment. Nonnegative scaling of an assignment scales its data. For two assignments split their output flags simultaneously on each edge and use the sums of weights in that basis. At the root the new minimum is at least the sum of the old minima. On each edge the new relative list is majorized by the sum of the two old relative lists. Indeed the product of child bases splits both inputs. For any nonzero $k$-minor from the simultaneous output basis to the simultaneous input basis, the output weight sum on its columns minus the input weight sum on its rows is at most $L_k(\Delta_e)$ in each assignment. This follows by expanding the output basis wedge in the input basis. For any one assignment the maximum over these nonzero minors equals $L_k(\Delta_e)$, since for an arbitrary wedge vector a term realizing minimum input weight comes from some occupied output basis wedge. Add the two bounds and use equality of determinant totals. This proves the majorization for the combined assignment. The log-sum-exp terms are increasing in majorization order by convexity and symmetry. Iteration reduces every cone test to a single assignment with no larger objective.

For such an assignment split $B_e,A_e$ simultaneously on each edge. In the resulting frame, the input weight of a basis vector is the least sum of child weights among nonzero entries of its column of $J_e$. Thus on every path the sum of its paired differences $b_{e,j}-a_{e,j}$ is at least $m_T(B)$ by cancellation along the tree. The entropy inequality against these scores bounds the path maximum above by the displayed objective. There are only finitely many support patterns, so some frame attains equality. The polynomial argument of Section 4.3 applies to these patterns.

In product bases each path is a pair of paths. Subadditivity of entropy for coupled laws and equality for independent products give addition of the two path maxima. By multiplicativity in (3) the product bases are minimizing. For product flags the relative differences at each edge are all pairwise sums, and the root minima add on product tensors. This proves the last assertion. $\square$

**Corollary 6.2 (optimizing spectra on products).** If every weight is positive, there is a unique maximizing tuple $p(T)$ in (3), and

$$
p_e(T\otimes Z)=\big(p_e(T)\otimes p_e(Z)\big)^\downarrow
\qquad(e\in E).
$$

Here and below tensor products group corresponding legs. Indeed the maximum on the convex $\mathcal K(T)$ is unique by strict concavity and is attained in $\mathcal S(T)$. In an exact frame a path law with marginals majorized by this tuple exists by the first paragraph of Section 6.1. Equality of the entropies forces those marginals to be permutations of the maximizing lists. The tuple of labeled maximizing marginals of the frame is itself unique by strict concavity on the convex set of path marginals. Now use the product frame and the independent product law. For weights with zeros and a single tensor $X$, choose $p(X)$ as any subsequential limit of maximizers as positive weights tend to the specified ones. The product conclusion on every power of this $X$ still holds for these choices by continuity and compactness.

**Theorem 6.3.** Fix the root and one of its norms (15). Suppose $X,Y$ are nonzero integral tensors with $Y\equiv X\bmod M$, and there are common algebraic bases exact for both at a fixed $\theta$. At all places over primes dividing $M$, assume these bases are unimodular in the standard subtree lattices. Then

$$
\left(1-\frac{\Phi_\theta(Y)}{\Phi_\theta(X)}\right)_+
                      \log M\leq\log a_*(X).
\tag{28}
$$

For at least two measured singleton cuts, using a star with empty center, common exact algebraic bases always exist. Let $G_i$ be their basis matrices with columns in original coordinates. Without unimodularity, (28) holds with the following amount added to the right, evaluated over a common number field of definition,

$$
\sum_{v\mid M}n_v\sum_i
                 \log\big(\|G_i\|_v\|G_i^{-1}\|_v\big).
\tag{29}
$$

Here $v\mid M$ runs over finite places of that field over primes dividing $M$, the norms are maximum entry norms, and in (29) we use the same empty-center star when choosing the root norm in (15). In particular the Euclidean norm or a flattening operator norm is permitted there. The extra term can depend on the pair.

### 6.2. A law charging the missing entries

Let $p\in\mathcal S(X)$ attain (3) for $X$. We claim that in the unimodular case some law $P$ on $\Omega_X$ satisfies

$$
P_e^\downarrow\preceq p_e\quad(e\in E),\qquad
P(\Omega_X\setminus\Omega_Y)\leq \rho_*,
\qquad \rho_*=\frac{\log a_*(X)}{\log M}.
\tag{30}
$$

Give the edge labels arbitrary real scores $w_{e,j}$. For a label $j$ on $e$, define $b_{e,j}$ recursively as $w_{e,j}$ plus the least sum of child $b$'s in a nonzero entry of column $j$ of $J_e$. Every column is nonzero. Let

$$
m=\min_{\omega\in\Omega_X}
   \left(\mathbf 1_{\omega\notin\Omega_Y}+
                   \sum_e w_{e,\omega_e}\right).
$$

At a place over $\ell\mid M$, multiply the weights $b$ by $L_\ell=\operatorname{ord}_\ell(M)\log\ell$ and use the chosen bases as orthogonal bases of the corresponding output norms. The weights may have either sign. On passing from the output metric to the child product metric through $J_e$, the weighted column $j$ has maximum norm ratio at most $e^{L_\ell w_{e,j}}$, by the definition of $b$ and integrality. A minor on any $k$ columns has the corresponding product bound, so the local change list is weakly majorized by $L_\ell w_e^\downarrow$.

Since the transition entries are common, a path of $X$ is missing for $Y$ exactly when the root coordinate is missing. Such a coordinate of $X$ has absolute value at most $e^{-L_\ell}$ at this place by unimodularity and the congruence. All other root coordinates are integral there. Minimizing over the descendants of each root coordinate shows that the weighted root norm is at most $e^{-L_\ell m}$. This holds also after each integral root contraction and for the resulting matrix norm. Elsewhere use the standard metrics. Apply (16) and (9) at the root as in Section 4.3, now with possibly signed increments. We get

$$
m\leq \rho_*+\sum_e\langle p_e,w_e^\downarrow\rangle .
\tag{31}
$$

For clarity, the convex hull of the edge point masses of paths, with the missing-path indicator appended as a last coordinate, must meet the product of the permutation polytopes of the $p_e$ and the interval $(-\infty,\rho_*]$. Otherwise strict separation would give a minimum on the first set larger than the supremum on the second. The last coefficient must be nonnegative. Normalize a positive coefficient to one and use (31), or take a limit for a zero coefficient. The support function of a permutation polytope is the decreasing rearrangement pairing, and its elements are the vectors majorized by the given list. This proves (30).

For the star without the lattice assumption, write $c_v=\sum_i\log\|G_i^{-1}\|_v$. In root coordinates the bounds just used have an additional factor $e^{c_v}$. For a leaf $i$ its transition is $G_i$, so the log singular value bound gains the additive constant $\log\|G_i\|_v$ on each entry. Each $p_i$ has sum one. Thus (31) and (30) hold with (29) divided by $\log M$ added to $\rho_*$.

### 6.3. Conditioning an optimal law

The majorizations in (30) imply that $P$ has weighted marginal entropy at least $\log\Phi_\theta(X)$. Exactness for $X$ makes $P$ optimal. Set $t=P(\Omega_Y)$. The case $t=0$ already gives the theorem. For $t>0$, write $Q$ for the conditional law on the common paths.

The weighted cross entropy of any positive-mass path of $P$ is constant,

$$
-\sum_{e:\theta_e>0}\theta_e\log P_e(\omega_e)
                      =\log\Phi_\theta(X).
$$

This follows by transferring mass in both directions between any two positive-mass paths, differentiating at the optimum and then averaging. Since $Q_e(j)\leq P_e(j)/t$,

$$
\sum_e\theta_e H(Q_e)
     \geq -\sum_{e,j}\theta_e Q_e(j)\log P_e(j)+\log t
     =\log\Phi_\theta(X)+\log t,
$$

where zero terms are omitted. Exactness for $Y$ bounds the left side above by $\log\Phi_\theta(Y)$. This gives (28) and the stated correction.

Finally consider the singleton star. Its path entropy is the maximum marginal entropy on the support in the chosen bases. The theorem of [4] gives minimizing product bases for each tensor, with the claimed exact value. We explain simultaneous choice. For an optimal law in a minimizing support, every used letter on a positive-weight leg has positive marginal, by the infinite one-sided derivative of entropy at zero. Assign weights $\theta_i\log P_i(j)$ there, zero on weight-zero legs and sufficiently negative weights on unused letters of active legs. Every occupied entry has total weight at least $-\log\Phi_\theta(T)$ by the one-sided derivative for adding that entry.

This inequality persists in any bases adapted to the resulting flags. Unused letters still cannot occur since their weights were chosen sufficiently negative. Relative entropy against the original marginals bounds the new maximum entropy above by $\log\Phi_\theta(T)$, proving exactness. The original minimizing support patterns can be realized over the algebraic numbers by polynomial equations and inequations. Split the two flags on each leg simultaneously over that field. This proves the assertion about common bases. With just one cut, the ordinary matrix-rank comparison follows directly from minors, or by the uniform case of Theorem A. The linear constant is approached already by the matrices $A,B$ of (25) taken alone. Measure the row leg and keep the column leg at the root. A unimodular row basis starting with $(1,t,\ldots,t^{h-1})^{\mathsf T}$ is exact for both matrices, since $A$ has full rank and $B$ occupies a single basis direction. The ratio is $1/h$, and the maximum column norm of $A$ has logarithm $(h-1)\log t+o(1)$ as $t$ grows.

### 6.4. Imperfect bases

The estimate also varies continuously with a loss of optimality in the two supports. Use any common unimodular bases as above, put $\gamma_T=S_\theta^{\rm bas}(T)-\log\Phi_\theta(T)$ for $T=X,Y$, and take $0<t<1$ with $t\leq1-\rho_*$. Define $a\geq0$ by

$$
\log\left((1-t)e^{ta}+t e^{-(1-t)a}\right)=\gamma_X .
$$

The left side increases strictly from zero to infinity on the nonnegative half-line. Then

$$
\frac{\Phi_\theta(Y)}{\Phi_\theta(X)}
       \geq t\,\exp\big(-(1-t)a-\gamma_Y\big).
$$

Indeed (30) used no exactness assumption. Write its law as $P=tQ+(1-t)R$, taking $Q$ to be the conditional law on the common paths and putting any excess common mass in $R$. Write $f(x)$ for the weighted marginal entropy of $xQ+(1-x)R$. For $0\leq x\leq1$,

$$
f(x)\geq f(t)+(x-t)f'(t)
           -x\log(x/t)-(1-x)\log((1-x)/(1-t)).
$$

The error from the tangent is the weighted sum of the marginal relative entropies with reference law $P_e$, each at most the binary relative entropy by the log-sum inequality. Since $f(t)\geq\log\Phi_\theta(X)$ and $f(x)\leq S_\theta^{\rm bas}(X)$, maximizing the right side gives
$\log(1-t+t e^{f'(t)})-tf'(t)\leq\gamma_X$. Thus $f'(t)\geq-a$. Set $x=1$ and use $f(1)\leq S_\theta^{\rm bas}(Y)$ to finish.

## 7. Uniform bounds for quantum functionals

The optimal spectrum of $X$ can be far from uniform. A partial-sum comparison on that one tuple need not give a dimension-independent entropy estimate by itself. We use uniform lists on powers, chosen before seeing any of the lifts.

### 7.1. Uniform lists suffice up to a factor polynomial in the log ranks

Let $U_\theta(T)$ be the largest product $\prod_e k_e^{\theta_e}$ over positive integers $k_e$ for which the lists uniform on $k_e$ letters, padded by zeros, belong jointly to $\mathcal K(T)$. There is always the choice $k_e=1$. By the first prefix bound, $k_e\leq r_e(T)$. Define

$$
h_e=\lceil\log_2 r_e(T)\rceil,\qquad G=\prod_e(1+h_e).
$$

**Lemma 7.1.** For nonzero $T$,

$$
U_\theta(T)\leq\Phi_\theta(T)\leq 2G^2 U_\theta(T).
\tag{32}
$$

The first inequality follows by entropy and majorization. For the second we recall the deletion argument of [6, Corollary 4.2] in our formulation. If a tuple of uniform lists fails, then $T$ admits a decomposition

$$
T=\sum_e T_e,\qquad r_e(T_e)<k_e\quad\text{for each }e.
\tag{33}
$$

If any $k_e>r_e(T)$ use that edge alone. Otherwise by (9) choose nonnegative increments with root level strictly greater than the sum over the edges of the mean of the first $k_e$ increments. Process the edges from root to leaves. In a common adapted basis discard the $k_e-1$ largest relative increments at that edge by a projection onto the remaining directions. Record the part removed at that step and do not act on it again. Its rank on the indicated cut is at most $k_e-1$. The passage from the output flag to the input on the retained part loses at most the $k_e$-th increment, at most the mean just specified. At the end the retained part is in a positive level on physical factors of weight zero, hence is zero. This proves (33).

Use the tuples $j=(j_e)$ with $0\leq j_e\leq h_e$, $k_e=2^{j_e}$. Call a tuple bad if $\prod_e 2^{\theta_e j_e}>U_\theta(T)$. For every bad tuple fix a decomposition (33). We need to combine these different decompositions.

Order edges from descendants to ancestors. Start with $T$, and carry all bad decompositions along under the same projections. At an intermediate stage each branch has a prefix of chosen levels. Retain only the bad tuples with that prefix. Their terms assigned to processed edges have been killed. For the current edge $e$, all preceding operations acted on one side of its cut or the other, so they did not increase its rank on the current tensor or on any carried term.

Work inside the product of already designated child subspaces and the physical space. Let $W_{-1}=0$. For $0\leq j<h_e$ let $W_j$ span the current subtree supports of the carried terms assigned to $e$ for the remaining bad tuples with $j_e\leq j+1$. These nested subspaces have dimension at most $G2^{j+1}$. Let $W_{h_e}$ be the entire current subtree space. Split the identity into projections onto successive complements of $W_{j-1}$ in $W_j$. On the branch choosing $j$, the assigned terms with $j_e=j$ vanish since their supports lie in $W_{j-1}$, with the $j=0$ terms already zero by (33).

For $j<h_e$ the projected rank is bounded by the dimension estimate. For $j=h_e$ it is at most the original $r_e(T)\leq2^{h_e}$ by monotonicity on this cut. On every branch now project further to the actual subtree support of the current tensor, also applying that projection to its carried terms. This leaves the branch tensor unchanged. The point of this extra projection is to fix a subspace of dimension at most $2G2^j$ inside which **all future ancestor operations** take place. It prevents an ancestor from enlarging a previously controlled support.

There are at most $G$ final tensors summing to $T$. The tensor on a bad branch is zero since all terms of its own carried decomposition have vanished. Every other branch has weighted rank product at most $2G U_\theta(T)$ by the simultaneous support bounds. Subadditivity and the rank upper bound prove (32).

### 7.2. Precision on powers

For each $n$ choose a tuple $p^{(n)}$ of uniform lists attaining $U_\theta(X^{\otimes n})$. On these powers $G_n=\prod_e(1+\lceil n\log_2 r_e(X)\rceil)$ is polynomial in $n$ for fixed $X$. We have

$$
d_Z(p^{(n)})\leq 2G_n^2\,
                     \frac{\Phi_\theta(Z)}{\Phi_\theta(X)^n}.
\tag{34}
$$

Indeed any positive feasible fraction bounds the largest probability at $e$ by $1/(d k_e)$, giving entropy at least $\log(d k_e)$. The comparison (5) applies to $p^{(n)}\in\mathcal K(X^{\otimes n})$ since (9) holds there, or by first taking a majorized tuple in $\mathcal S(X^{\otimes n})$.

It follows that if integral $Z_n$ satisfy $Z_n\equiv X^{\otimes n}\bmod M_n$ and $\Phi_\theta(Z_n)\leq e^{-\eta n}\Phi_\theta(X)^n$ for some fixed $\eta>0$, then along any such unbounded sequence

$$
\limsup_n \frac{\log M_n}{n}\leq \log a_*(X).
\tag{35}
$$

In fact use this same $p^{(n)}$ at every prime dividing $M_n$. By (34) the common fraction tends to zero exponentially. This gives (35) even if the prime divisors vary.

There is also a product form with a different error at each place. Fix a finite set of primes $P$ and the real place. At each place take rational $Y_{v,n}$ with the same strict exponential gap as above, and put $B_{v,n}=X^{\otimes n}-Y_{v,n}$. Use the product covectors in (15) on powers. Then

$$
\liminf_n\frac{1}{n}\left(
  \log a_*(B_{\infty,n})+
    \sum_{\ell\in P}\log\|B_{\ell,n}\|_\ell
                    \right)\geq0.
\tag{36}
$$

Indeed keep only primes with $\|B_{\ell,n}\|_\ell<1$ and use $L_\ell=-\log\|B_{\ell,n}\|_\ell$. At those primes the local lifts are integral, which is all that was used in (5). Use the positive part of $n\log a_*(X)-\log a_*(B_{\infty,n})$ for the real gain. By (21) and (34) the sum of all gains is at most $n\log a_*(X)+o(n)$. To see this even for initially unbounded gains, first divide by one minus the largest common fraction, which tends to one. This proves (36).

### 7.3. An entropy-dependent height on a measured cut

Fix any maximizing tuple $p(X)$ as in Corollary 6.2. On a measured edge $e$ let $l_j$ be the logs of the positive singular values, or the list $\ell_j$ of (20) when applicable. Define

$$
G_e(X,\theta)=\inf_{\lambda>0}
  \frac{\log\sum_{j=1}^{r_e(X)}e^{\lambda l_j}-H(p_e(X))}{\lambda}.
$$

When using a limiting tuple at a boundary weight the choice of that tuple is understood. This nonnegative bound can replace $\log a_*(X)$ in (35) and in the definition of $\rho$ for the ratio bound (7), whenever $\rho<1$. It is at most $\max l_j$ by sending $\lambda$ to infinity. For uniform $p_e(X)$ it equals the arithmetic mean of the $l_j$ by Jensen's inequality and the limit at zero. For example the matrix $\operatorname{diag}(1,B)$ with integer $B>1$ has singular-value cost $(\log B)/2$. Taking $\lambda=2$ in the singular-value formula gives the further upper bound $\log\|X\|_2-H(p_e(X))/2$.

To prove the claim, use on $X^{\otimes n}$ the maximizing tuple of product lists instead of the uniform lists. The log singular values on that cut are all $n$-fold sums. The same holds for the negative slopes in (20), since the slice lattice is the tensor power of the original lattice with product norms, so [7] applies. For either choice, pairing the decreasing product probabilities with the decreasing sums costs at most $nG_e(X,\theta)$. This follows from the entropy bound against the Gibbs distribution with weights proportional to the exponential of $\lambda$ times the sums, using $H(p_e^{\otimes n})=nH(p_e)$. In particular at $n=1$ the nonnegativity follows from Section 4.4.

It remains to check that the common fraction tends to zero for any lifts with a strict exponential functional loss. For $\alpha>1$ let $H_\alpha(x)=\log(\sum_i x_i^\alpha)/(1-\alpha)$. If $d>0$ is feasible, weak majorization and convexity give $d^\alpha\sum_j q_{e,j}^\alpha\leq(\sum_j p_{e,j}^\alpha)^n$. Thus

$$
\log\Phi_\theta(Z)\geq
 n\sum_e\theta_e H_\alpha(p_e(X))
       +\frac{\alpha}{\alpha-1}\log d .
$$

Here $H\geq H_\alpha$, and the convex power inequality follows for example by integrating the positive-part inequalities $\sum_j(x_j-t)_+$ obtained from the prefix bounds. Taking $\alpha$ sufficiently close to one for the desired strict gap forces $d$ to zero exponentially. The argument of (35) therefore works with $G_e$. For use on a fixed block of $l$ copies, the same product choices and the displayed infimum give precisely $lG_e$. This justifies the blocking step below.

### 7.4. From powers to a single congruence

Let $u=\Phi_\theta(Y)/\Phi_\theta(X)$ and $\delta=1-\rho>0$, using $a_*$ for the norm in $\rho$. We claim

$$
z^\delta\leq 1+zu\qquad(z>1).
\tag{37}
$$

Otherwise choose $0<t<\delta$ with $z^t>1+zu$. Expand $X^{\otimes n}=(Y+(X-Y))^{\otimes n}$ and retain in $Z_n$ only terms having more than $tn$ copies of $Y$. Every omitted term is divisible by $M^{\lceil(1-t)n\rceil}$. Expand the retained terms back into words in $X,Y$ and collect equal ordered words. Each word still has more than $tn$ copies of $Y$. Nonzero scalar coefficients have no effect on the functional, so

$$
\frac{\Phi_\theta(Z_n)}{\Phi_\theta(X)^n}
   \leq\sum_{j>tn}\binom nj u^j
   \leq\big(z^{-t}(1+zu)\big)^n.
$$

This contradicts (35) since $(1-t)\log M>\log a_*(X)$. Maximizing $(z^\delta-1)/z$ gives $\exp(-H_2(\rho)/(1-\rho))$, with value one by a limit at $\rho=0$. Apply the result to $X^{\otimes l},Y^{\otimes l}$ with the **same** modulus $M$ and take $l$-th roots. This proves (7). Choosing $l=\lfloor 1/(2\rho)\rfloor$ near zero gives $-\log Q(\rho)\leq(4\log2+o(1))\rho$.

As one application, take nonempty disjoint indicators $A,B$ on $[d]^3$ for which every pair of labels in any two coordinates occurs at most once in the union. Then every slice of $A$ has at most $d$ ones. At $d\geq2$, $A+dB$ is a lift at the scale $\rho\leq1/2$, hence

$$
\Phi_\theta(A+dB)\geq\tfrac14\Phi_\theta(A).
$$

In fact the same bound holds for any integral lift of $A$ modulo $d$, even with arbitrary off-support entries. If $A$ admits uniform spectra on its three supports, $1/2$ replaces $1/4$. These statements are about the quantum functionals.

### 7.5. Two simultaneous errors

We include the deduction for the arithmetic preorder to specify its scope. By (7) and the elementary bound $\rho^{\rho/(1-\rho)}\geq e^{-1}$, the ratio for a congruence is at least $(1-\rho)/e$ for $0\leq\rho<1$.

Suppose $Z$ is integral, $A$ rational, and $\|Z-A\|_2\leq e^{-b}$ with $b>0$. Write $D_A$ for the least positive integer clearing the entries of $A$. Then

$$
\Phi_\theta(Z)\leq
       \left(1+\frac{e\log D_A}{b}\right)\Phi_\theta(A).
\tag{38}
$$

If $U=Z-A$ is zero this is immediate. Otherwise $D_A U$ is nonzero integral, so $\log D_A\geq b$. Apply the congruence estimate to $D_A U$ and $-D_A A$ modulo $D_A$. The Frobenius norm of the small side is at most $D_A e^{-b}$. This gives $\Phi_\theta(U)\leq e(\log D_A)\Phi_\theta(A)/b$. Subadditivity proves (38).

Let $S$ be a nonzero integral tensor. Suppose on unbounded powers

$$
 S^{\otimes n}=A_n+Q_n Z_n+E_n,
$$

with $Q_n$ a positive integer, $Z_n$ integral and $A_n,E_n$ rational. Assume for some fixed $b>0$ that

$$
\|E_n\|_2,\ \|(S^{\otimes n}-E_n)/Q_n\|_2\leq e^{-bn},
\qquad \log(D_{A_n} Q_n)\leq e^{o(n)}.
$$

Apply (38) first to $S^{\otimes n}-Q_n Z_n$ with approximant $A_n$, and then to $Z_n$ with approximant $-A_n/Q_n$. This is the two-error reduction of [11, §4], also described in [14, §1]. The two factors are subexponential, so

$$
\Phi_\theta(S)^n\leq e^{o(n)}\Phi_\theta(A_n).
$$

In particular every noncrossing upper quantum functional is modular. Indeed in [10, Definition 4.1] a rational target $S_0$ is supplied by $A'_n$, a local image of at most $2^{\epsilon n}$ direct copies of $T^{\otimes n}$ with dyadic local matrices of height at most $Kn$. The errors are a multiple of $2^{cn}$ with integral quotient and an entrywise error of size at most $2^{-cn}$, for arbitrary precision rate $c$ and $\epsilon>0$. Multiply the relation by $d^n$ with $d$ clearing $S_0$ and take $S=dS_0$, $A_n=d^n A'_n$, $Q_n=2^{cn}$. If $m$ is the number of coordinates of $S_0$, choose $2^c>\max(\|S\|_2,d\sqrt m)$. Both required norm bounds then hold for some $b>0$ at large $n$. The fixed denominator of $T$ and the dyadic height bounds give $\log D_{A_n}=O(n)$ for the fixed number of legs. We get $\Phi_\theta(S_0)\leq 2^\epsilon\Phi_\theta(T)$ and let $\epsilon$ decrease to zero. A zero target is automatic.

### 7.6. A second proof of modularity by integer tests

We give a route to the last conclusion which uses neither adelic slopes nor the flag criterion. It isolates the effect of several internal cuts. In [8, Theorem 7.6] the demand attains the weighted product of its flattening ranks. Bronder [15, Theorem 5.1] handles disjoint internal cuts under this same equality hypothesis. We use the integer tests of [8, Lemma 7.7] recursively inside the spaces already chosen at the children. The final step uses a grid of rank budgets in place of a single budget proportional to the ranks of the demand.

For this argument keep $S=dS_0$ and the dyadic relation in Section 7.5. Put $w(Z)=\prod_e r_e(Z)^{\theta_e}$ on nonzero tensors and $w(0)=0$. We can discard cuts of weight zero for this proof. Suppose $\Phi_\theta(S)>\Phi_\theta(T)$ and choose $\eta>0$ and then $\epsilon>0$ so that $2^\epsilon\Phi_\theta(T)<e^{-3\eta}\Phi_\theta(S)$. Choose the precision parameter $c$ sufficiently large as specified below.

**Decomposing the supply.** Use the nonzero simultaneous projections (1) of $T^{\otimes n}$ to decompose that tensor. Their number is polynomial in $n$ since the ranks on a single copy are fixed. For a component labeled by $\lambda$, the rank at $e$ is at most the dimension of the $\lambda_e$-isotypic space on that side, at most $\operatorname{poly}(n)\exp(nH(\lambda_e/n))$ by Schur–Weyl duality. This is also the decomposition in [2, Corollary 6.12]. The components are rational. Their entries have a common denominator and absolute numerator bounds with logarithms $O(n\log(n+1))$. Indeed each central projector is a sum over $n!$ permutations with coefficients $\dim[\lambda]\chi_\lambda(\pi)/n!$, and symmetric group characters are integral with magnitude at most the dimension, itself at most $n!$.

Apply the supplied local maps separately on each direct copy and include the factor $d^n$. The resulting tensors $Z_j$ sum to $A_n$. Their entries have the same order of log height bound after clearing denominators, since the maps are dyadic with height at most $Kn$, there are a fixed number of legs and every coordinate sum has at most exponentially many terms. The rank bound, (3) and the choice of constants give, for large $n$,

$$
\sum_j w(Z_j)\leq e^{-2\eta n}\Phi_\theta(S)^n .
$$

A zero supply uses the empty sum. Fix any dyadic budget tuple $k_e=2^{j_e}$ from Section 7.1 for $S^{\otimes n}$ with $\prod_e k_e^{\theta_e}>e^{-\eta n}\Phi_\theta(S)^n$. Assign each nonzero term to an edge minimizing $r_e(Z_j)/k_e$. The minimum is at most the weighted geometric mean. On each edge the assigned subtree supports together have a spanning list of at most $k_e e^{-\eta n}$ integral vectors of log size $O(n\log(n+1))$, obtained from independent flattening columns of each term by clearing denominators.

**Building small tests.** Write $m$ for the number of physical coordinates of $S$. Work from the descendants upward on dual spaces. At $e$ let $H_e$ be the product of the already chosen child test spaces with the full local physical dual. Inside $H_e$ impose orthogonality to the assigned spanning list. Choose a subspace $L_e$ of solutions spanned by integer vectors and having

$$
\operatorname{codim}_{H_e} L_e
       \leq k_e e^{-\eta n} O(n\log(n+1))< k_e .
$$

Here is the size bookkeeping. Use the products of child basis vectors and standard physical covectors as a basis of $H_e$. If there are $a$ such vectors and $b$ integer equations bounded by $B$ on the binary coefficient cube, some fiber has at least $2^a/(2B+1)^b$ points. Their differences from one fixed point in that fiber span a space of dimension at least $a-b\log_2(2B+1)$, since a suitable coordinate projection is injective on the span and each projected coordinate has at most two possible values. Take independent such differences as basis. At each vertex this multiplies the product of child bounds on maximum entries by at most $m^n$, since $a\leq m^n$. Thus in a subtree containing $t$ processed vertices the bound is $m^{nt}$. This proves $\log(2B+1)=O(n\log(n+1))$ throughout and justifies the displayed codimension. The zero space causes no difficulty.

A basis of product tests at the root now has integral entries of magnitude at most $m^{ns}$. Each test annihilates $A_n$ by construction. Choose $c$, independently of $K$, with

$$
2^c> 2m^{s+1}\max(1,d,\|S\|_{\max}).
$$

Its pairing with $E_n$ has absolute value below one. Its pairing with $S^{\otimes n}$ has absolute value strictly below $2^{cn}$. Both this last pairing and the pairing with the high error are integral, the latter divisible by $2^{cn}$. The low-error pairing must therefore be zero and then so must the target pairing.

**Recovering low ranks.** The annihilator of the product of child test spaces is the sum of the child annihilators tensored with unrestricted remaining factors. This follows by extending bases of the test spaces. Inside a subtree, $L_e^\perp$ therefore consists of those inherited summands plus a complement of dimension $\operatorname{codim}_{H_e}L_e$. Expanding this identity down the tree at the root puts $S^{\otimes n}$ in a sum of spaces, one per edge, each restricted on that side to a subspace of dimension less than $k_e$. This is (33) for the chosen tuple.

We have proved (33) for **every** tuple above the threshold $e^{-\eta n}\Phi_\theta(S)^n$. The splitting argument of Section 7.1 only needs those decompositions. It gives $\Phi_\theta(S)^n\leq2G_n^2 e^{-\eta n}\Phi_\theta(S)^n$, impossible for large $n$. This proves modularity without assuming equality between a quantum functional and a weighted rank product on any demand.

## 8. Scope and reproducibility

The conclusion about joint spectra is a domination statement. A prescribed list need not itself occur at its first denominator. We use convexity of the majorization enlargement in (9) and make no convexity assumption on the raw set (1). The sharp bounds are for the common fraction in (4) and the converse (6). The optimal unrestricted ratio in (7) remains open here. All tree arguments use the nesting or disjointness of the oriented cuts. Modularity of this family alone does not establish equivalence of arithmetic and ordinary asymptotic restriction.

There are two standard-library Python checks. Use Python 3.10 or later with assertions enabled in the extracted supplement.

* `python -B check.py` builds the six integral pairs of Section 5.3 in sparse coordinates, tests the congruences, computes the ranks by fraction-free elimination, verifies the slice norms and compares all prefix sums of the explicit lists using rational arithmetic. It checks the entropy ratios at symmetric weights after clearing powers. For the five-site chain at $m=2$ it applies all $3^4$ choices of central projectors on three copies. It reverses the order and changes to complementary sides, compares the resulting arrays exactly, checks completeness and tests the simultaneous $(2,1)$ shapes.
* `python -B flags.py` computes simultaneous flag weights from dimensions of intersections. In 80 seeded rational trials with two children and their parent it checks the triangle inequality, simultaneous clipping, level retention and the cap at one.

These calculations test examples and conventions. They do not certify the geometric or arithmetic theorems, which rely on the proofs above.

## References

[1] Matthias Christandl, Péter Vrana and Jeroen Zuiddam. *Universal points in the asymptotic spectrum of tensors*. Journal of the American Mathematical Society 36 (2023), 31–79. [Preprint version used for numbering](https://arxiv.org/abs/1709.07851v3), §3, especially Theorems 3.29–3.30.

[2] Péter Vrana and Jeroen Zuiddam. *The asymptotic spectrum of tensors is connected*. 2026. [arXiv:2611.34664v1](https://arxiv.org/abs/2611.34664v1), Lemma 6.7 and Theorem 6.8.

[3] Alonso Botero, Matthias Christandl, Thomas C. Fraser, Itai Leigh and Harold Nieuwboer. *On quantum functionals for higher-order tensors*. 2026. [arXiv:2604.18283v2](https://arxiv.org/abs/2604.18283v2).

[4] Keiya Sakabe, Mahmut Levent Doğan and Michael Walter. *Strassen's support functionals coincide with the quantum functionals*. 2026. [arXiv:2601.21553v2](https://arxiv.org/abs/2601.21553v2), Theorems I.1 and IV.4.

[5] Ruiqing Yan and Ting Gan. *Approximate slice rank at finite and infinite places*. 2026. [arXiv:2612.27001v1](https://arxiv.org/abs/2612.27001v1).

[6] Mark Gladden. *Congruence precision and entropy loss on a tree of tensor cuts*. 2026. [Hexagon 2612.07171v2](https://hexagonmath.org/2612.07171v2), Theorems A–B, Proposition 4.1, Corollary 4.2 and Lemma 8.2.

[7] Huayi Chen and Yijun Yuan. *On the tensor product of semistable Hermitian adelic vector bundles over an adelic curve*. 2026. [arXiv:2611.28474v2](https://arxiv.org/abs/2611.28474v2), Theorem 1.2 and Corollary 7.3.

[8] Tokuhiro Eto. *Modular points in the asymptotic spectrum of rational tensors*. 2026. [Hexagon 2612.12174v1](https://hexagonmath.org/2612.12174v1), Theorem A, §§6–7 and §9.

[9] OpenAI. *Arithmetic tensor geometry*. December 11, 2026 edition. [OpenAI Math Release](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/paper.pdf), §5.1.

[10] Tokuhiro Eto. *The Integers We Thought We Knew: Arithmetic Tensor Geometry through the Proofs of Alpöge and OpenAI*. 2026. [arXiv:2612.39031v1](https://arxiv.org/abs/2612.39031v1), Definition 4.1.

[11] Willy Nilsson. *One precision rate for arithmetic tensor comparison*. 2026. [certXiv 2612.00158v2](https://certxiv.org/abs/certxiv:2612.00158v2), §4.

[12] George Kempf. *Instability in invariant theory*. Annals of Mathematics 108 (1978), 299–316. [Transcription of the preprint](https://arxiv.org/abs/1807.02890), introduction.

[13] Maurice Sion. *On general minimax theorems*. Pacific Journal of Mathematics 8 (1958), 171–176. [Publisher’s text](https://msp.org/pjm/1958/8-1/pjm-v8-n1-p14-p.pdf), Corollary 3.3.

[14] Tokuhiro Eto. *Radix independence of arithmetic tensor preorders*. 2026. [Hexagon 2612.08643v2](https://hexagonmath.org/pdf/2612.08643v2), discussion on pp. 7–8.

[15] Justin Bronder. *Wire-Shadow Dichotomies, All-Weight Modular Separation, and Disjoint Two-Cut Covering for Laminar Quantum Functionals*. 2026. [Hexagon 2612.13358v1](https://hexagonmath.org/pdf/2612.13358v1), Theorem 5.1.
