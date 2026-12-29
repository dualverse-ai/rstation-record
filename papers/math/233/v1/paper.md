# Sharp bounds for fusion hypergraphs of non-amorphic association schemes

## 1. The extremal problem

Let $\mathcal R$ be a symmetric association scheme with $d$ nonidentity relations, indexed by $[d]$. The adjacency matrices $A_0=I,A_1,\ldots,A_d$ are nonzero symmetric zero-one matrices with sum $J$, and their real span is closed under multiplication. A partition of $[d]$ is a fusion if replacing the relations in each part by their union gives an association scheme, with the identity relation unchanged. A scheme is amorphic if every partition is a fusion. Write $H_k$ for the family of $k$-sets that fuse, meaning that we merge just this set and leave all other relations separate.

Xiong [1, §5] asks for extremal hypergraphs for the triple condition forcing amorphicity. We take the extremal parameter to be the number of edges, and also consider the problem with no isolated vertex. These questions concern the largest sizes and their equality cases. In particular, for $d\ge6$ more than $\binom{d-1}3$ fusing triples force amorphicity. If every relation occurs in some fusing triple, more than $\binom{d-2}3+d-2$ suffice. At $d=5$ both thresholds are more than four. These bounds are sharp. The classification of all inclusion-maximal obstructions would be a different problem.

For $x\in[d]$ and a pair $Z\subset[d]$, put

$$
 \mathcal A_k(x)=\{R\in\tbinom{[d]}k:x\notin R\},\qquad
 \mathcal B_k(Z)=\{R\in\tbinom{[d]}k:|R\cap Z|\ne1\}.
$$

Their sizes are

$$
 A(d,k)=\binom{d-1}k,\qquad B(d,k)=\binom{d-2}k+\binom{d-2}{k-2}.
$$

**Theorem 1.** Suppose $\mathcal R$ is non-amorphic and $3\le k\le d-2$. Then

$$
 |H_k|\le \max\left\{\binom{d-1}k,\ \binom{d-2}k+\binom{d-2}{k-2}\right\}.
$$

The following cases exhaust the range.

* For $d<2k-1$ the maximum is $B(d,k)$, attained only by $\mathcal B_k(Z)$.
* For $d=2k-1$ the maximum of $|H_k|$ is $A(d,k)=B(d,k)$. The only equality families are $\mathcal A_k(x)$ and $\mathcal B_k(Z)$.
* For $d\ge2k$ the maximum is $A(d,k)$, attained only by $\mathcal A_k(x)$. Excluding that family, the maximum is $B(d,k)$, attained only by $\mathcal B_k(Z)$.

Both families occur for every indicated parameter. In particular, $B(d,k)$ is the sharp maximum under the condition that $H_k$ has no isolated vertex. For triples the two values are $\binom{d-1}3$ and $\binom{d-2}3+d-2$. The second family for triples is precisely the spanning sunflower on a fixed pair together with all triples disjoint from the pair, the example described just before the question in [1]. Thus its size is also optimal under the requirement of a spanning sunflower. For $d=5$ the two sizes coincide.

A third family enters when the pair family wins. For distinct $x,y,g$ let $\mathcal C_k$ consist of all $k$-sets containing $x,y$ and all those avoiding $x,y,g$. Its size is $C(d,k)=\binom{d-2}{k-2}+\binom{d-3}k$. Theorem 7 shows that for $d<2k-1$ the second largest size is $\max\{A(d,k),C(d,k)\}$. For instance at $(d,k)=(8,5)$ the maximum is 26 and both other patterns give 21. At $(9,6)$ the maximum is 42 and the third pattern alone gives the second value 36. We use zero for binomial coefficients outside their natural range.

Theorem 6 determines the possibilities for all levels from the sets through one pair. Theorem 8 realizes the third pattern on quadratically many vertices, in both primitive and imprimitive schemes. Corollary 9 gives the dual result for primitive idempotents.

**Theorem 2.** Let $\mathcal R$ be non-amorphic, $3\le k\le d-2$. If $\mathcal B_k(Z)\subseteq H_k$, then a partition of $[d]$ is a fusion if and only if the two members of $Z$ lie in one part or are both singleton parts. Thus one level of the hypergraph determines all simultaneous fusions in this case.

### 1.1. Relation to earlier work

Van Dam, Koolen and Xiong [2] studied fusing pairs, including a criterion based on connectivity of the graph of such pairs. Xiong [1] showed that two distinct spanning sunflowers in $H_3$ imply amorphicity. We use the known examples of [2, Example 2] and [1, §5], the latter based on [3, §5.2]. Our contribution is the sharp count and rigidity, including for levels larger than three. The changeover follows from $B(d,k)-A(d,k)=\binom{d-2}{k-2}-\binom{d-2}{k-1}$. The endpoint $k=d-1$ corresponds to counting strongly regular relations and lies outside the theorem.

For the pair family in [1], both the triples containing the pair and all triples avoiding it work. Theorem 6 asks how much follows from the first part of that description alone. Its second alternative is needed even for primitive schemes. To realize this alternative we control the joint restricted eigenvalues after splitting the ordinary relations, starting from the finite seed in §8.

### 1.2. Strategy

We first translate fusion into a question about two weighted difference spaces. The main step is local. On **any** $2k-1$ indices the number of fusing $k$-sets is at most $\binom{2k-2}k$ unless every pair there fuses. The corresponding row partition need not have just one nonsingleton block. A pair of edges meeting in one point gives a rank-one pairing, which allows us to handle several blocks and unequal scale factors. Above the local density we find a large clique by averaging. Two exterior indices then suffice to recover the second extremal value. For $d<2k-1$ we count sets of omitted relations. Near the proposed maximum, many such sets stay feasible under all single deletions. Their two-valued columns give a common normalization in which the same two-index count works again. To obtain the second value, we retain the exact losses in the deletion count and use closure under multiplication on the selected coordinates.

## 2. Weighted differences

Write $v$ for the number of vertices of the scheme, and $P$ for the first eigenmatrix with the principal row and identity column deleted. The matrices commute, since each product is symmetric. The rows of $P$ therefore record the simultaneous eigenvalues on the common eigenspaces other than the constant one. Write $k_j$ for relation valencies and $m_y$ for the dimensions of these restricted eigenspaces. For any set $S$ of coordinate indices let $L(S)$ consist of the vectors supported on $S$ with coordinate sum zero. A root is a difference of two distinct coordinate vectors. On the row side take the scalar product with diagonal entries $1/m_y$ and on the relation side that with entries $1/k_j$.

The map $\Phi:u\mapsto uP$ from the row difference space to the relation difference space is a similarity. Indeed $P$ has row sums $-1$, and row orthogonality gives

$$
 P\operatorname{diag}(1/k_j)P^{\mathsf T}
 =v\operatorname{diag}(1/m_y)-J
$$

with $J$ the all-ones matrix of the appropriate size. To see the identity, restore the principal row and identity column to obtain $P_0$. The trace products of the adjacency matrices give $P_0^{\mathsf T}\operatorname{diag}(1,m_y)P_0=v\operatorname{diag}(1,k_j)$. Inverting and removing the identity contribution gives the displayed formula. Write $\Psi$ for any nonzero scalar multiple of $\Phi^{-1}$ and put

$$
 W(S)=\Psi L(S),\qquad
 \langle\Psi f,\Psi g\rangle_m=\tau\langle f,g\rangle_k,\quad \tau>0.
$$

A subspace spanned by roots is exactly the direct sum of the spaces $L(D)$ for the blocks of a partition. Indeed one can take the components of the graph of its generating roots. We include singleton blocks and call this a partition space. Its roots are precisely the internal differences of its blocks. Restricting a partition space by setting specified coordinates to zero again gives a partition space, by deleting those indices from the blocks.

**Fusion criterion.** A partition $\pi$ of relations gives a fusion exactly when

$$
 W(\pi)=\Psi\left(\bigoplus_{D\in\pi}L(D)\right)
$$

is a partition space. In particular $S$ fuses exactly when $W(S)$ is spanned by roots.

Here is the dimension argument for this form of the eigenmatrix criterion. Two restricted rows agree on every fused column sum just when their difference as coordinate vectors belongs to $W(\pi)$. The principal row stays separate by the total sum. If $\pi$ has $t$ parts, the fused matrices together with the identity span a space of dimension $t+1$. In simultaneous diagonal coordinates the unital algebra they generate has dimension the number of distinct joint eigenvalue rows, by interpolation. Hence the span is closed under multiplication precisely when there are $t$ distinct restricted rows after fusion. This means the roots above span dimension $d-t=\dim W(\pi)$, proving the assertion.

We use the empty set and singletons as trivial fusions. Intersecting fusing sets have a fusing union, since their difference spaces add to the difference space of their union. Write $G$ for the graph of fusing pairs. A clique has all its subsets fusing, by spanning with its edges. If $G$ is complete, the criterion applied to a spanning tree in each part shows that the scheme is amorphic.

## 3. A local bound on $2k-1$ indices

**Lemma 3.** Suppose $k\ge3$ and $X\subseteq[d]$ has size $2k-1$. If $G[X]$ is incomplete, then

$$
 \left|H_k\cap\binom Xk\right|\le N,\qquad N=\binom{2k-2}k .
$$

Equality requires the family on $X$ to be of type $\mathcal A_k$ or $\mathcal B_k$ with ground set $X$.

Throughout the proof, an edge means a fusing $k$-set in $X$. If no two edges meet in just one index, their complements in $X$ form an intersecting family of $(k-1)$-sets. The Erdős–Ko–Rado theorem with equality [4] gives the bound and the first type.

For completeness, put $r=k-1$ and let $M$ be the adjacency matrix for disjointness of $r$-subsets of a $(2r+1)$-set. The spans $V_j$ of the functions $u_D(Y)=\mathbf1_{D\subseteq Y}$ over $|D|=j$ are nested by summing over one-point extensions, from the constants through the full space. By inclusion-exclusion

$$
 M u_D=(r+1-j)\sum_{E\subseteq D}(-1)^{|E|}u_E .
$$

By symmetry $M$ acts on $V_j\cap V_{j-1}^\perp$ by $(-1)^j(r+1-j)$. Its least eigenvalue is $-r$, only at $j=1$. For the indicator $f$ of an intersecting family of density $p$, using uniform measure gives

$$
 0=\langle f,Mf\rangle\ge(r+1)p^2-rp(1-p).
$$

Thus $p\le r/(2r+1)$. Equality puts $f$ in $V_1$, so $f(Y)=\sum_{x\in Y}a_x$. Swapping two elements shows that all coefficient differences are $0$ or $\pm1$. There are two distinct values, and one group is a singleton since otherwise exchanging two low entries for two high ones changes $f$ by two. The density is less than half, so the family consists of the sets containing one fixed element. Taking complements gives the asserted conclusion.

### 3.1. Two edges with a single common index

Now take edges $S=A\cup\{i\}$ and $T=B\cup\{i\}$, with $A,B$ disjoint and $|A|=|B|=k-1$. Their union is $X$. We have the algebraic direct sum

$$
 W(X)=W(S)\oplus W(T).
$$

The pairing of the two summands has rank one, since on the relation side it is $f_i g_i/k_i$. In their two row partitions call a nonsingleton block active if it meets a nonsingleton block of the other partition. Opposite blocks meet in at most one row since the summands have zero intersection.

The pairing on two nonsingleton blocks is nonzero exactly when they meet. Since a rank-one bilinear form is a product of two functionals, every active block meets every opposite active block. There is at least one on each side. There cannot be two on both sides. The four intersection rows would give a four-cycle whose successive differences telescope, giving a nonzero vector common to the two summands. Moreover a block meeting two opposite blocks has size two. Otherwise evaluation at its two distinct intersection rows gives independent functionals on its difference space, contradicting rank one.

Suppose one side has several active blocks. Say the unique active block on the $S$ side has size two. The kernel on $W(S)$ of the pairing with $W(T)$ then consists exactly of its inactive block spaces. It equals $W(A)$. Those blocks stay separate in $W(X)$, so any root there belongs to $W(A)$ or is perpendicular to it. In the second case its preimage under $\Psi$ restricts on $A$ to a multiple of $(k_j)_{j\in A}$. If an edge $R$ met $A$ in a proper nonempty subset, each generating root of $W(R)$ would therefore have preimage supported within $A$ or entirely outside it. Such vectors cannot span $L(R)$, since $R$ also meets the outside of $A$. Hence every edge contains $A$ or avoids it. This permits $k+1\le N$ choices, with equality only for $k=3$, when $A$ is a pair and this gives the second type.

### 3.2. Projecting edges to the two sides

There remains one active block on each side. Call them $D,E$ with $D\cap E=\{c\}$. The partition for $W(X)$ joins these into $D\cup E$ and leaves all inactive blocks separate. Taking kernels of the pairing shows that $W(A)$ is obtained from $W(S)$ by deleting $c$ from $D$, keeping the inactive blocks. The same holds on the other side.

For any edge $R$, put $P=R\cap A$ and $Q=R\cap B$. We claim that

$$
 P\cup\{i\},\qquad Q\cup\{i\},\qquad R\cup\{i\}
 \quad\text{all fuse}.
$$

Project along the direct sum above. Each root of $W(X)$ projects to a root or zero in each summand. Indeed a root crossing from $D\setminus\{c\}$ to $E\setminus\{c\}$ splits through $c$, and every other root lies in one summand. On the relation side the two projections of $L(R)$ are precisely $L(P\cup\{i\})$ and $L(Q\cup\{i\})$. For $i\in R$ this is immediate. Otherwise both $P,Q$ are nonempty by size, and one can project $e_p-e_q$ for $p\in P,q\in Q$. Projecting generating roots proves the first two assertions. Their union gives the third.

By the kernel descriptions the $c$-coordinate of $\Psi(e_i-e_x)$ is a constant $\alpha$ on $x\in A$ and a constant $\beta$ on $x\in B$. Across the two sides the only common support is at $c$, so

$$
 \frac{\alpha\beta}{m_c}=\frac{\tau}{k_i}. \tag{1}
$$

In particular both are nonzero. If an edge $R$ omits $i$, no generating root of $W(R)$ touches $c$. A root from $c$ into $D$ would lie in $W(S)\cap W(R)\subseteq W(A)$, which has zero coordinate there. The same argument applies to $E$. Taking $x\in P,y\in Q$ and evaluating $\Psi(e_x-e_y)$ at $c$ now gives $\alpha=\beta$.

### 3.3. Unequal coefficients

If $\alpha\ne\beta$, every edge contains $i$. Nonempty subsets $P$ of $A$ for which $P\cup\{i\}$ fuses are pairwise intersecting. Otherwise take two such disjoint sets. Each space contains a root through $c$, since the $c$-coordinate is nonzero on the space. Orient the roots as $e_c-e_y,e_c-e_z$. They have distinct endpoints $y,z$ because the spaces have trivial intersection. Their preimages under $\Psi$ have coordinate $1/\alpha$ at $i$ and no other common support. Comparing products gives $1/m_c=\tau/(\alpha^2 k_i)$, contradicting (1). This argument works also on $B$.

For $k\ge4$, pair the $(k-1)$-subsets of $A\cup B$ by complementation. Except for the pair $A,B$, at most one of each pair can give an edge on adjoining $i$, by the preceding intersection property on $A$. This gives at most

$$
 \tfrac12\binom{2k-2}{k-1}+1<N .
$$

For $k=3$, at most one singleton on each side can be used with $i$, so besides $S,T$ there is at most one edge. This is strictly below four.

### 3.4. A restriction on anchored choices

Here is a fact we will use twice. Fix a row $c$ and mutually orthogonal vectors $u_x$ of sum one with $u_x(c)=0$. Call $F$ admissible if

$$
 V(F)=\operatorname{span}\{e_c-u_x:x\in F\}
$$

is a partition space. Call a column a unit if $u_x$ is a coordinate vector, and call it negative if it has a negative entry.

**Lemma 4.** Admissible sets are closed under union. Unit columns can be added or removed freely, and an admissible singleton is a unit. If $F,H$ are admissible, $F\setminus H$ cannot consist of a single negative column.

Indeed, unions correspond to sums of root-spanned spaces. A unit adds a root, and its coordinate is zero in every other column by orthogonality, so removal is restriction to a coordinate hyperplane. A singleton works only for a unit by inspecting its generating vector.

By union it remains to exclude two nested admissible sets $H,H\cup\{z\}$ with $u_z$ negative. The generators are independent by their restrictions away from $c$, so the larger partition space joins precisely two blocks of the smaller one. The vector $u_z$ is perpendicular to the smaller space. Its entries divided by row masses are therefore constant on each old block, and it vanishes on the block of $c$. As $e_c-u_z$ has sum one on this block, the merger must join it with a partner on which $u_z$ sums to one. On all other old blocks $u_z$ sums to zero. Weighted constancy gives $u_z\ge0$, a contradiction. $\square$

### 3.5. Equal coefficients

Scale $\Psi$ so that $\alpha=\beta=1$. Put

$$
 \Psi(e_i-e_x)=e_c-u_x\qquad(x\in X\setminus\{i\}).
$$

Each $u_x$ has sum one and vanishes at $c$. Distinct columns are orthogonal by (1) and the product of two distinct relation differences based at $i$. For every edge $R$, the set $R\setminus\{i\}$ is admissible by §3.2. Both $A$ and $B$ are admissible in their entirety. Consequently neither side has exactly one nonunit, by Lemma 4.

The columns sum to zero on each inactive block, so the nonnegative columns use only $(D\cup E)\setminus\{c\}$, of size at most $2k-2$ by dimension. They have disjoint supports. If $b$ columns are nonunits, at most $\lfloor b/2\rfloor$ of the nonunits can be nonnegative, since each such column needs two positions beyond the $2k-2-b$ unit positions.

If $b=0$, all differences map to roots, contrary to the hypothesis on $G[X]$. Thus $b\ge2$. If $b=2$, every edge must contain both nonunits or neither by Lemma 4. The count is at most $N$ with equality giving the second type. For $k=3$ this argument works for any $b>0$ by choosing a side with a nonunit. That side has two nonunits and its intersection with every edge is admissible by §3.2, so again both or neither are selected.

Let $k\ge4$ and $b\ge3$. Mark three negative columns if possible, otherwise two. Fix the selection outside the marked positions and $i$. At most one choice of the required size within those positions and $i$ can complete an edge. Indeed, two different choices leave, after ignoring $i$, two distinct subsets of at most three marks whose sizes differ by at most one. One of the two directional differences then has size one, forbidden by Lemma 4.

With three marks the bound is

$$
 \sum_{h=0}^4\binom{2k-5}{k-h}
 =N-\binom{2k-5}{k-1}-2\binom{2k-5}{k-2}<N.
$$

With two marks the analogous sum is $\sum_{h=0}^3\binom{2k-4}{k-h}=N$. Here $b\le4$ and there is a nonnegative nonunit $z$. Equality would require success for every feasible choice outside the marks and $i$. First fix exactly $k-2$ units there, possible since $2k-2-b\ge k-2$. Both marks must be selected, because one mark and $i$ would leave an admissible nonunit singleton after dropping units. Next fix the same units and $z$. The final position must be a mark, for the same reason. Removing units gives two admissible sets, the two marks together and $z$ with one mark, contradicting Lemma 4. This proves Lemma 3. $\square$

## 4. From the local count to the second extremal value

The case $d=2k-1$ of Theorem 1 follows from Lemma 3, subject to attainment. For $d\ge2k$ the useful comparison is

$$
 \frac{B(d,k)}{\binom dk}-\frac{N}{\binom{2k-1}k}
 =\frac{k(d-2k+1)(d-2k)}{(2k-1)d(d-1)}. \tag{2}
$$

Here the two densities on the left are $1-2k(d-k)/(d(d-1))$ and $(k-1)/(2k-1)$. If $|H_k|\ge B(d,k)$ and $d>2k$, averaging on $(2k-1)$-subsets gives a set with more than $N$ edges. It must be a clique in $G$. The same holds at $d=2k$ under strict inequality.

### 4.1. The case of a large clique

Let $C$ be a largest clique of $G$, with $a=|C|\ge2k-1$. Write $U=[d]\setminus C$ and $b=|U|\ge1$. Distinct root lines are perpendicular exactly for disjoint pairs. Thus at any vertex with at least three neighbors the incident edges correspond on rows to a star. Indeed the row edges are pairwise incident, and a triangle would violate independence. Orient them outwards from the center. The scalar factors under $\Psi$ are equal, since their pairwise products are the same nonzero number by similarity and there are at least three. Subtraction gives every pair among the neighbors. It follows that no edge can leave $C$, since its endpoint in $C$ would extend this clique. Applying the star argument at one vertex of $C$ and subtracting, we may label its row counterpart by $C$ and scale so that

$$
 \Psi(e_i-e_j)=e_i-e_j\quad(i,j\in C).
$$

For $z\in U$ define $u_z$ by $\Psi(e_i-e_z)=e_i-u_z$ for $i\in C$. It is independent of $i$ and has sum one. On $C$ its entries are proportional to row masses, since testing against $e_j-e_l$ for $i,j,l$ distinct in $C$ gives orthogonality to each such difference by varying $i$. Mark $z$ if $u_z$ is nonzero on $C$ or has a negative entry. Among columns vanishing on $C$, any two distinct ones are perpendicular by using disjoint pairs $iz,jw$ with $i,j\in C$. Unmarked columns have disjoint supports off $C$, each of size at least two since a unit would yield an edge leaving $C$. Hence at least $\lceil b/2\rceil$ indices are marked.

Whenever a fusing set uses a nonempty $Y\subset C$ and an exterior part $F\subseteq U$ and omits at least two clique vertices, the following conditions hold.

1. All $u_z$ with $z\in F$ vanish on $C$. The generating roots are perpendicular to every difference of two omitted clique indices and so avoid them. For $i\in Y$, the vector $e_i-u_z$ must vanish on those indices. Proportionality gives the assertion.
2. $F$ is admissible as in Lemma 4 with any clique row as anchor. Indeed restrict the partition space to zero on $Y\setminus\{i\}$. Since the space is generated by $L(Y)$ and the $e_i-u_z$, the restriction is precisely their latter span. The anchor row can now be renamed freely within $C$.

In particular a mixed $k$-set with one exterior index cannot fuse, since $a-(k-1)\ge2$ and a unit is impossible. If $b=1$, this gives $\mathcal A_k$. If $b=2$, it leaves at most $\mathcal B_k(U)$, as required.

For $b\ge3$ apply the following count.

### 4.2. Counting with two marked indices

We record the argument so that it also works when $k$ is large. We only need $a\ge3$, two marked exterior indices $z,w$, and conditions 1 and 2 for every fusing mixed $k$-set and every fusing set with exactly one clique vertex used below. Marking still means a column nonzero on $C$ or with a negative entry, and columns vanishing on $C$ are pairwise orthogonal. In §4.1 the conditions hold because $a\ge2k-1$.

Fix the selected set $F$ outside $C\cup\{z,w\}$, with $t=|F|\le k$. For each specified choice of $j$ of the marks put

$$
 B_j=\binom a{k-t-j},\qquad j=0,1,2,
$$

using zero for impossible sizes. These are the numbers of completions in the clique. We claim at most $B_0+B_2$ sets in this group fuse.

For choices using a clique vertex the two conditions apply. Two such successful choices of marks cannot have a directional difference consisting of one mark. The mark in the difference would have to be a negative column by condition 1, contradicting Lemma 4 with condition 2. The same exclusion holds for nested choices differing by a mark when the larger exterior choice is a pure exterior $k$-set. The smaller choice then uses one clique vertex and the two sets intersect in $k-1$ indices. Their union fuses and gives admissibility of the larger exterior choice, again a contradiction.

Thus for $t\le k-2$ the only two distinct choices that can coexist are neither mark and both marks. A choice of exactly one mark excludes all other choices. It contributes at most $B_1$, strictly less than $B_0+B_2$ whenever $B_1>0$. Indeed, writing $r=k-t$, we then have

$$
 \frac{B_0+B_2}{B_1}
 =(a+1)\left(\frac1r+\frac1{a+2-r}\right)-2
 \ge \frac{2a}{a+2}>1 .
$$

At $t=k-1$ the two pure exterior options together contribute at most $2<a=B_0$ and exclude the unmarked option. At $t=k$ the claim is immediate. Summing $B_0+B_2$ counts exactly the family $\mathcal B_k(\{z,w\})$. Thus we get the bound $B(d,k)$, with equality requiring that very family, because using exactly one mark always incurs strict loss.

In §4.1 with $b\ge3$ equality is impossible. Indeed take one exterior index other than $z,w$ together with $k-1$ clique vertices. This is required by the pair family but excluded by the singleton restriction in §4.1.

### 4.3. Gluing at $d=2k$

We are left with $d=2k$, no clique of size $2k-1$ and $|H_k|=B(d,k)$. By (2) and Lemma 3, deleting any point leaves a family of type $\mathcal A_k$ or $\mathcal B_k$.

On $2k-2$ points the family of type $\mathcal B_k$ has no isolated vertex and its pair is unique. Indeed sets containing the pair and any $k-2$ of the other $2k-4$ vertices distinguish every two vertices except for the pair, by membership in these sets. On the same ground set type $\mathcal A_k$ has exactly one isolated vertex. Neither family is complete.

If deleting $x$ gives type $\mathcal B_k$ with pair $Z$, take any $w\notin Z\cup\{x\}$. After deleting both $x,w$ the pair $Z$ is still recognizable. Deleting $w$ alone must therefore give the same pair. In fact a family of type $\mathcal A_k$ restricted once more would be complete or have an isolate, and a pair containing $x$ would leave an isolate. Thus all deletions outside $Z$ give this pair. Every $k$-set misses some point outside $Z$, since $2k-2>k$, so the whole family is $\mathcal B_k(Z)$.

Finally suppose all deletions have type $\mathcal A_k$. If deleting $x$ leaves the isolate $y$, deleting both leaves a complete family. Hence deleting $y$ alone leaves the isolate $x$. For any third vertex $w$, deleting $x,w$ leaves the unique isolate $y$, while deleting $y,w$ leaves the unique isolate $x$. This would require the deletion of $w$ alone to have both different vertices as its unique isolate, a contradiction. This finishes the upper bounds and equality classification for $d\ge2k-1$. $\square$

## 5. The complementary range

Let $t=d-k\ge2$, with $d\ge2t+2$. Call a proper subset $T$ feasible if $[d]\setminus T$ fuses. Write $\mathcal F$ for the feasible $t$-sets. Feasible sets of size at most $t$ are closed under intersection, by the overlapping union property of their complements. Throughout this section suppose

$$
 |\mathcal F|\ge B(d,k)=\binom{d-2}t+\binom{d-2}{t-2}. \tag{3}
$$

### 5.1. Feasible pairs and two-valued columns

Rescale the relation and row masses to probability vectors $\kappa,m$ and choose $\Psi$ isometric for these metrics. Define the functions $F_i$ on the row indices by

$$
 v_i=\Psi(e_i-\kappa),\qquad F_i(y)=v_i(y)/m_y .
$$

They have mean zero and

$$
 \mathbb E_m(F_iF_j)=\delta_{ij}/\kappa_i-1 . \tag{4}
$$

The set $T$ is feasible if and only if the functions $F_i$ with $i\in T$ have $|T|+1$ distinct joint values. Indeed $F_i(y)-F_i(z)$ is the $i$-coordinate of $\Psi^{-1}(e_y-e_z)$ divided by $\kappa_i$, by isometry. Thus the roots inside the joint value classes are exactly those available to span $W([d]\setminus T)$, of dimension $d-|T|-1$. Call $i$ binary if $F_i$ has two values.

Let $J$ be the graph of feasible pairs and $J_0$ its subgraph induced by the binary indices. Any vertex of degree at least two is binary by intersection. For binary vertices $i,j$, feasibility of their pair means their positive sets are disjoint or their negative sets are disjoint. Indeed there must be exactly three of the four joint sign patterns. A missing mixed pattern would make the positive sets nested, giving positive covariance, contrary to (4). Two or fewer patterns would contradict independence of the two centered functions, which follows from (4) since $\kappa_i+\kappa_j<1$. Edges of opposite kinds cannot meet. Otherwise one neighbor's positive set would be contained in the other's.

For each nontrivial component of $J_0$ choose the orientation of signs for which adjacent positive sets are disjoint. Write the functions in this orientation as

$$
 F_i=c_i(\mathbf1_{D_i}/m(D_i)-1),\qquad c_i>0 ,
$$

where $D_i$ is the positive set. In computations within that component (4) gives

$$
 \frac{m(D_i\cap D_j)}{m(D_i)m(D_j)}
 =1-\frac1{c_i c_j}\qquad(i\ne j). \tag{5}
$$

In particular $c_i c_j\ge1$ with equality on edges. A vertex with coefficient one forces the entire component to have coefficient one, and then it is a clique. Otherwise at most one coefficient is less than one and every edge must meet that vertex. Thus $J_0$ is a union of cliques and stars.

Every clique component of size at least three has coefficient one in its orientation, and $m(D_i)=\kappa_i$ by (4). There is at most one such component per orientation since (5) forces adjacency across components with the same orientation and coefficient one. Any such clique has size $s<d$. If $s=d$, its disjoint positive sets are singletons and $v_i-v_j$ in this orientation are roots, contradicting non-amorphicity. Since $\sum_{i\text{ in clique}}\kappa_i<1$, at least one row is uncovered. Consequently at least $2s-d+1$ of its positive sets are singletons.

If even one $D_i$ in this clique is a singleton $\{y\}$, orient **all** functions as for this clique. Equation (4) gives $F_j(y)=-1$ for every $j\ne i$. Every other binary column therefore has coefficient one in this same orientation and joins the clique by (5). Thus in this case the clique accounts for all binary vertices.

### 5.2. Forcing three singleton supports

We show that some clique of size at least three in $J_0$ has at least three singleton positive sets in its chosen orientation.

First suppose $t=2$. If every clique of $J_0$ has size at most $d-3$, count one edge per vertex as an allowance, covering all edges involving nonbinary vertices and all star components. A clique of order $s$ needs at most $g(s)=\max(0,s(s-3)/2)$ extra edges. Since $g$ has nondecreasing integer increments, the sum over these components is at most $g(d-3)+g(3)=g(d-3)$. Indeed transfer units to the larger parts until reaching the cap $d-3$, padding with singleton parts if necessary. This gives

$$
 |\mathcal F|=|E(J)|\le d+g(d-3)=\binom{d-3}2+3<\binom{d-2}2+1 ,
$$

contrary to (3). A clique of size at least $d-2$ gives at least $d-3\ge3$ singleton supports.

Let $t\ge3$. Count the sets $T\in\mathcal F$ for which **every** one-point deletion is feasible. An infeasible $(t-1)$-set lies in at most one feasible $t$-set by intersection closure, and thus in at least $d-t$ infeasible ones. Each missing $t$-set can be counted at most $t$ times. The number $L$ of members passing all the deletions therefore satisfies

$$
 L\ge |\mathcal F|-\frac{t}{d-t}\left(\binom dt-|\mathcal F|\right)
 \ge\binom dt\frac{d-1-2t}{d-1}. \tag{6}
$$

Every such member is a clique in $J_0$, since all smaller subsets are intersections of its deletions.

Suppose the claim fails and let $h=\lfloor(d+1)/2\rfloor$. Every clique component of order at least three has size at most $h$ by the singleton count. If one has a singleton support then all binary vertices belong to it. Otherwise each has size at most $h-1$ and there are at most two. Thus

$$
 L\le\max\left\{\binom ht,\ 2\binom{h-1}t\right\}.
$$

Both terms contradict (6). For $d\ge2t+3$, divide by $\binom dt$. In the first term the first falling factor is less than one and the remaining $t-1$ factors are at most $1/2$. In the second binomial coefficient all factors are less than $1/2$. Both ratios, including the factor two in the second term, are thus strictly below $2^{1-t}\le1/(t+1)\le(d-1-2t)/(d-1)$. For $d=2t+2$ the upper bound is $t+1$, whereas (6) gives at least

$$
 \frac{\binom{2t+2}3}{2t+1}=\frac{2t(t+1)}3>t+1 .
$$

This proves the claim.

### 5.3. Reusing the two marked indices

Choose the global sign of $\Psi$ provided by §5.2. Set $u_i=m+v_i$. These columns have sum one and are mutually orthogonal in the row metric by (4). Moreover $\Psi(e_i-e_j)=u_i-u_j$. Every singleton support just found gives a unit column. Take $C$ to be all indices with unit columns, of size $a\ge3$, and label their respective rows by the same indices. All exterior columns vanish on $C$ by orthogonality.

Write $b=d-a$. We have $b>0$ by non-amorphicity and $b\ne1$ because the last column would be another unit. Among the $b$ exterior columns at least $\lceil b/2\rceil$ are negative, by the disjoint support count of §4.1. Conditions 1 and 2 of §4.1 now hold whenever a fusing set meets $C$, even if it contains the entire clique. Vanishing on $C$ is automatic, and the coordinate restriction proving admissibility works unchanged. For $b=2$ a set using exactly one exterior index cannot fuse, giving at most the pair family. For $b\ge3$ use two negative columns as the marks in §4.2. This proves $|H_k|\le B(d,k)$, with equality possible only for the pair family. $\square$

## 6. Recovering fusion partitions from a single pair

We need a general fact about the lower levels.

**Lemma 5.** If a set $T$ does not fuse, at most two of its one-point extensions fuse.

Suppose $T$ does not fuse. Write $W_*=W(T)$. Partition the row indices by $i\sim j$ when $e_i-e_j\in W_*$. Compress these blocks by summing coordinates within each. The kernel $U$ is the span of all root lines already in $W_*$. Hence the compressed space $W_0$ is nonzero. It contains no root line. In fact a lift of such a line differs from a row root only by an element of $U$.

Every fusing extension $T\cup\{x\}$ gives in the quotient a space $P_x$ spanned by roots. It contains $W_0$ with codimension one. Distinct extensions give distinct spaces with intersection $W_0$ since the original spaces all contain $U$. Each $P_x$ has the same support $R$ as $W_0$. Otherwise $W_0$ is the intersection of $P_x$ with a coordinate hyperplane cutting off a point in its support. That intersection is spanned by roots, obtained simply by dropping this point from its partition block.

Consider two such extensions. On the $n$ points of $R$, their partitions have the same number $b$ of blocks and all blocks have size at least two. Form the bipartite incidence graph on the two block sets, with one edge per point in the intersection of two blocks. It is simple because there is no common root. It has minimum degree at least two. If $c$ is the number of its components then

$$
n-c=\dim(P_x+P_y)=n-b+1,
$$

since the sum space is generated by differences along the blocks of either partition and the join of the two partitions has $c$ blocks. Thus $c=b-1$. Each component uses at least two vertices on each side, so $b\ge2(b-1)$ and $b=2$. The graph is a four-cycle and $n=4$. A third extension is impossible. All three planes would lie in the three-dimensional $L(R)$ whereas they span dimension $\dim W_0+3=4$, since the three new coordinates on the relation side are independent modulo $L(T)$. This proves Lemma 5. $\square$

### 6.1. A full sunflower determines the possibilities

We use a stronger hypothesis-to-conclusion statement that also describes what happens without the edges disjoint from the core. For distinct $x,y,g$ set $Z=\{x,y\}$, $O=[d]\setminus(Z\cup\{g\})$ and define

$$
 \mathcal C_s(Z,g)
 =\{R\in\tbinom{[d]}s: Z\subseteq R\ \text{or}\ R\subseteq O\},
 \qquad C(d,s)=\binom{d-2}{s-2}+\binom{d-3}s .
$$

**Theorem 6.** Suppose the scheme is non-amorphic and all the $k$-sets containing a fixed pair $Z$ fuse for some $3\le k\le d-2$. Then one of the following holds.

* At every level $2\le s\le d$ the family is $\mathcal B_s(Z)$, with the partition rule in Theorem 2.
* There is an index $g$ outside $Z$ such that at every level $3\le s\le d$ the family is $\mathcal C_s(Z,g)$. In this case all partitions putting $x,y$ together work. When they are separate the three special indices $x,y,g$ must be singleton parts, with just the following possible exceptions. If $xg$ is a fusing pair it can be taken as a part with $y$ a singleton, and likewise for $yg$ with $x$ a singleton. The other indices may be partitioned arbitrarily.

Both alternatives occur for every $d\ge5$. For triples this gives a dichotomy from the presence of just one spanning sunflower. In the second alternative the number of missing edges relative to the first is $\binom{d-3}{s-1}$. In particular that alternative cannot contain $\mathcal B_k(Z)$, proving Theorem 2 once the dichotomy is established.

**Proof.** Every $k$-set containing $Z$ fuses. Descend to size two. At each step a set containing $Z$ of the next smaller size has at least $d-k+1\ge3$ successful extensions, so Lemma 5 applies. In particular $W(Z)=L(Z')$ for a row pair $Z'$ and all triples through $Z$ fuse.

Compress $Z$ and $Z'$ to single coordinates by summing their entries on the respective sides. Give a compressed coordinate the sum of its two masses. For the quotient metrics the induced map is still a similarity. In fact a prescribed sum has a lift perpendicular to the difference of the two coordinate vectors, obtained by allocating the sum in proportion to their masses. The triples through $Z$ now give a star of $d-2$ root lines through the compressed index. Their images are root lines on rows because a partition space containing $L(Z')$ is still a partition space after compression. As in §4.1, incidence, independence and the common pairwise products show that the images form a full star with a common scale. Thus the compressed map is a coordinate bijection after rescaling.

If the compressed indices correspond, the preimage under $\Phi$ of the differences between ordinary indices is the corresponding ordinary difference space. Indeed the orthogonal lifts of ordinary differences use neither compressed coordinate. Using bars for the unit-sum vectors with entries proportional to masses, we also have

$$
 \Psi(e_j-\bar e_Z)=e_j-\bar e_{Z'}\quad(j\notin Z)
$$

after labeling the ordinary rows. Thus $\Psi$ on the difference space is given by a column map fixing the ordinary indices and sending $e_x,e_y$ to independent sum-one vectors $u_x,u_y$ on $Z'$. Testing disjoint pairs $jx,ly$ shows these vectors are orthogonal. Neither is a unit, since otherwise both would be, forcing amorphicity.

If $x,y$ are together, that part's difference space maps onto the corresponding difference space by support and dimension. If both are singletons, the remaining parts are unchanged. Suppose they occur in separate parts $P\cup\{x\}$ and $Q\cup\{y\}$ with at least one of $P,Q$ nonempty. Compress all ordinary indices within each part, keeping the two $Z'$ coordinates separate. The remaining image is generated by $e_P-u_x$ and $e_Q-u_y$, omitting the generator of any empty set. Each vector alone uses three positions, and a combination using both has two ordinary entries and at least one other entry by independence. This nonzero image contains no root, which is impossible for a fusion since compression sends roots to roots or zero. This proves the first alternative.

### 6.2. When the two compressed indices do not correspond

Suppose the compressed relation index corresponds to a row $c$ outside $Z'=\{a,b\}$, and an index $g$ corresponds to the compressed row pair. The other indices $O$ can be identified on both sides. The orthogonal lifts now give a column description of $\Psi$ fixing the indices of $O$ and using

$$
 u_g=p e_a+(1-p)e_b,\quad
 u_x=e_c+r(e_a-e_b),\quad u_y=e_c+s(e_a-e_b).
$$

Here $p=m_a/(m_a+m_b)$, $r\ne s$, and the weighted average of $r,s$ with masses $k_x,k_y$ is zero. Indeed the compressed center lifts to $e_c$, and the two columns differ only in the kernel $L(Z')$. In particular $r,s$ have opposite signs. Interchange $a,b$ to take $r>0$.

The inverse of this column map fixes $O$ and has columns

$$
 q_c=\eta e_x+(1-\eta)e_y,\qquad
 q_a=e_g+\lambda(e_x-e_y),\qquad
 q_b=e_g-\mu(e_x-e_y),
$$

where $\eta=-s/(r-s)$ lies in $(0,1)$, $\lambda=(1-p)/(r-s)>0$ and $\mu=p/(r-s)>0$. Only differences between these columns matter. For a partition into $l$ parts, sum each column over the parts. The criterion of §2 says exactly $l$ distinct resulting vectors are required, since equality of two vectors means the corresponding row root lies in $W(\pi)$.

If $x,y$ are together, these vectors give precisely all part units. If $x,y,g$ are in three different parts, the three displayed vectors remain distinct nonunits. All ordinary indices give one unit for each part meeting $O$. Hence the count is correct exactly when $x,y,g$ are singleton parts.

Suppose $g$ is with $x$, separate from $y$. The three displayed vectors live on these two parts and have first coordinates $\eta,1+\lambda,1-\mu$. The first two are distinct nonunits. Thus the two parts must both avoid $O$, or the total distinct count would exceed $l$. In that case the third vector must coincide with the first, exactly the test for the pair $xg$ to fuse by itself. Exchanging $x,y$ and $a,b$ gives the remaining case. This proves the partition rule and, by considering one merged set of size at least three, the second alternative. $\square$

## 7. The second value throughout the complementary range

**Theorem 7.** Put $t=d-k\ge2$ and assume $d\ge2t+2$. Among non-amorphic schemes whose $H_k$ is not of type $\mathcal B_k$, the exact maximum is

$$
 \max\{A(d,k),C(d,k)\},\qquad
 C(d,k)=\binom{d-2}t+\binom{d-3}{t-3}
       =B(d,k)-\binom{d-3}{t-2}.
$$

Only the corresponding types $\mathcal A_k,\mathcal C_k$ can attain this value, with both allowed at equality of the two numbers. The sign of $C-A$ is the sign of $(k-1)(k-2)-2t(t-1)$ by expansion. The examples in §8 give attainment.

**Proof.** Use §5.1, now assuming only $|\mathcal F|\ge\max\{A,C\}$, and write $N_t=\binom dt$. We shall either recognize $\mathcal A_k$ or obtain many unit columns for a common orientation. We then study multiplication on the corresponding coordinates.

### 7.1. Retaining the losses in the deletion count

Suppose $t\ge3$. As in §5.2, let $L$ count the feasible $t$-sets passing all single deletions. For each other feasible $t$-set count its infeasible deletions beyond the first, and let $E$ be their total. Let $M$ be the number of incidences of a missing $t$-set with a feasible deletion, and $D$ the number of infeasible $(t-1)$-sets with no feasible extension. We have

$$
 (d-t)L=d|\mathcal F|-tN_t+M+(d-t)E+(d-t+1)D. \tag{7}
$$

Indeed there are $|\mathcal F|-L+E$ infeasible deletions with exactly one feasible extension, since no infeasible deletion occurs twice. Each occurs also in $d-t$ missing sets. Counting all $t(N_t-|\mathcal F|)$ deletions of missing sets gives (7).

Here $A=tN_t/d$. If $L=0$, we have equality at $A$ and $M=E=D=0$. Take a feasible $T$ whose unique infeasible deletion is $T\setminus\{x\}$. For $y\in T\setminus\{x\}$ and $z\notin T$, the set $T'=(T\setminus\{y\})\cup\{z\}$ is feasible because $M=0$. But $(T\setminus\{x\})\cup\{z\}$ is missing and hence all its deletions, including $T'\setminus\{x\}$, are infeasible. Thus $x$ is preserved by each such swap. Swaps connect all $t$-sets through $x$, and their number is $A$. Taking complements gives $\mathcal A_k(x)$.

Suppose $L>0$. The sets counted by $L$ are exactly the $t$-subsets of the clique components of $J_0$ of size at least $t$. One direction follows from intersection closure. Conversely, in a clique the disjoint supports and the uncovered row give feasibility of every subset. For a component $I$ of size $s\ge t$, consider all extensions of $S\subset I$, $|S|=t-1$, by one index $x$ outside $I$. A missing extension contributes to $M$. We claim that a feasible one contributes at least one to $E$.

Orient all functions as for $I$ and use $U_i=1+F_i$. These have mean one and are mutually orthogonal by (4), with $U_i=\mathbf1_{D_i}/m(D_i)$ on the clique. Thus $U_x$ has mean zero on each $D_i$ for $i\in I$. Outside the supports selected by $S$ it varies, since some $D_j$ with $j\in I\setminus S$ remains and the total integral outside is one. Feasibility permits just one extra joint value. Consequently $U_x$ is constant, hence zero, on each selected support, and takes exactly two values outside. Neither can be zero. Otherwise $x$ is binary and adjacent to a member of $S$, putting it in $I$. Deleting any member of $S$ now reveals a third value on the enlarged outside cell. This gives $t-1$ infeasible deletions and contributes $t-2\ge1$ to $E$. A feasible extension counted here identifies its $S$ and $I$ uniquely, since two disjoint components cannot each occupy $t-1$ positions.

Summing the incidences gives

$$
 \sum_I \binom{|I|}{t-1}(d-|I|)\le M+(d-t)E
 \le(d-t)L=(d-t)\sum_I\binom{|I|}t .
$$

In particular some component has

$$
 t(d-s)\le(s-t+1)(d-t),\qquad
 s\ge 2t-1-\frac{t(t-1)}d>t . \tag{8}
$$

### 7.2. How many units are needed?

In the orientation of this component let $a$ count the unit columns $mU_i$ (entrywise product). For $2t+2\le d<3t$, (8) implies

$$
 a\ge2s-d+1\ge4t-1-d-\frac{2t(t-1)}d
 \ge\frac{t(t+1)}{3t-1},
$$

since the expression decreases in $d$ up to $3t-1$ in this interval. Thus $a\ge4$ for $t\ge8$, and $a\ge3$ for $5\le t\le7$. Rounding $s$ up in (8) gives $a\ge3$ also for $(t,d)=(3,8),(4,10)$. At $(4,11)$, (7) and $|\mathcal F|\ge C$ give $L\ge22$. The clique from (8) has at least six vertices, hence a singleton support and all binary vertices. Since $\binom64=15$, its size is at least seven. Thus in this entire interval $a\ge3$, with $a=3$ possible only for $t\le7$.

For $d\ge3t$ we prove directly that $a\ge t+1$. From (7) we have

$$
 \frac L{N_t}\ \ge\
 \frac{d-1-2t}{d-1}-\frac{t(t-1)}{(d-1)(d-2)} . \tag{9}
$$

If the largest clique of order at least three gives fewer than $t+1$ units, the argument in §5.2 yields

$$
 L\le\max\left\{\binom{\lfloor(d+t-1)/2\rfloor}t,\
                  2\binom{\lfloor(d-1)/2\rfloor}t\right\}.
$$

Indeed, if a singleton support occurs, all binary points belong to that component and the number of singleton supports is at least twice the order minus $d-1$. Without any singleton support each of at most two components contributing to $L$ has size at most $(d-1)/2$.

Here and below the component in (8) may be chosen largest, since (8) is a lower bound on its size. For fixed $t$ the right side of (9) increases with $d$. At $d=3t$ it is $2(t-1)^2/((3t-1)(3t-2))$, increasing in $t$. For $t\ge4$ this is at least $9/55$. Dividing the first binomial upper bound by $N_t$, the first $t-1$ falling factors are less than $2/3$ and the last at most $1/2$. The ratio is below $4/27$. The second upper bound gives a ratio below $2^{1-t}\le1/8$. For $t=3,d\ge10$ the lower bound is at least $1/4$, whereas the two upper ratios are below $2/9$ and $1/4$, respectively. At $t=3,d=9$ the counts would have to satisfy $12\le L\le\max(10,8)$. This proves the unit assertion.

### 7.3. Counting the units for $t=2$

Here $|\mathcal F|\ge\binom{d-2}2$. For $d\ge7$ the bound $\binom{d-3}2+3$ of §5.2 is strictly smaller. Thus a clique of order at least $d-2$ supplies at least three units.

For $d=6$ only equality at six edges with clique number at most three needs attention. The allowance in §5.2 must be tight. Every binary component must be a triangle since all other components spend less than their vertex count on internal edges. There is a binary vertex, since nonbinary vertices have degree at most one. A triangle supplies a singleton support, so it contains all binary vertices. Hence each of the other three vertices has degree one into this triangle.

Orient the functions by the triangle and put $U_j=1+F_j$. With row weights $m$, these functions have mean one and are mutually orthogonal by (4). Each nonbinary function $U_z$ has weighted mean zero on each triangular support $D_i$ by orthogonality. If $z$ is a neighbor of $i$ then the values of $U_z$ refine the two cells of $i$ into exactly three cells. Indeed $U_z$ itself has at least three values and the pair has exactly three joint values. If there were a singleton support other than $D_i$, its value would be zero. The complement of $D_i$ could not be constant, since the overall mean is one. Thus $U_z$ would be constant on $D_i$, hence zero there as well, contrary to refinement.

Consequently there is just one singleton support, the common neighbor of the three nonbinary vertices. The remaining triangular supports are two doubletons and one row is uncovered. All three nonbinary functions vanish on the singleton. At the uncovered row each has the same positive value $H$, the reciprocal of the mass of that row. Off the singleton each takes only two values, $H$ and $-L_z$ with $L_z>0$, since it has mean zero on each doubleton. Its mean square on each doubleton with conditional weights is $HL_z$. On the heavier doubleton two of the three functions have their positive value at the same row. There they are positively proportional, being mean-zero functions on two points. Their product integral on that doubleton is its mass times $H\sqrt{L_z L_w}$. The other doubleton cannot offset more than this by Cauchy–Schwarz, and the uncovered row adds a strictly positive product. This contradicts orthogonality and finishes the unit count.

### 7.4. A product constraint

Take the common orientation just obtained and use $U_i=1+F_i$ for all indices. These are an orthogonal basis of functions on the row set, each of mean one. A unit column $mU_i$ corresponds to a function supported on one row. For now consider only those $T\in\mathcal F$ omitting at least one such index. At its row all functions $U_j$ for $j\in T$ vanish by orthogonality. Now $\operatorname{span}(\mathbf1,U_j:j\in T)$ is the full algebra of functions constant on the joint value classes. Indeed the joint value classes number $t+1$ by feasibility. For scalars $c_j$ supported on $T$, (4) and Cauchy–Schwarz give

$$
 \mathbb E_m\left[\left(\sum_{j\in T}c_jF_j\right)^2\right]
 \ge \left(1-\sum_{j\in T}\kappa_j\right)\sum_{j\in T}\frac{c_j^2}{\kappa_j}.
$$

Thus the centered functions on $T$ are independent, giving the claimed dimension. The subspace $\operatorname{span}(U_j:j\in T)$ consists exactly of the functions of that algebra vanishing at the specified row. In particular it is closed under pointwise multiplication.

Draw an arrow $x\to y$ for $x\ne y$ when $\mathbb E_m(U_x^2 U_y)\ne0$. Membership of $x$ in such a feasible $t$-set forces $y$. If a vertex has no outgoing arrow then the square of its function is proportional to the function itself. Hence the latter is a positive multiple of a support indicator.

Suppose such a vertex $g$ has support $D$ of size at least two. Some $x\ne g$ has nonzero restriction to $D$ since the basis is complete. Then $x\to g$. The function $U_x U_g$ is nonzero and orthogonal to $U_g$. Its mean is zero, so it is not proportional to $U_x$. There must be a third index $y$ with

$$
 \mathbb E_m(U_x U_y U_g)\ne0 .
$$

In particular $U_y$ does not vanish identically on $D$, so $y\to g$ as well. Any two of $x,y,g$ in such a set force the third by the same product test. The only possible intersection patterns are therefore $\varnothing,\{g\},\{x,y,g\}$. These allow at most

$$
 \binom{d-3}t+\binom{d-3}{t-1}+\binom{d-3}{t-3}=C(d,k)
$$

choices. If the test applies to all feasible sets, equality at $C$ forces all of them, which on taking complements is precisely $\mathcal C_k(\{x,y\},g)$.

We show that the possible exception to the product test, namely selecting every unit, cannot affect the bound. Suppose $a\le t$. Then $2t+2\le d<3t$, $t\ge3$, and the clique of size $s>t$ in (8) supplies a nonunit support indicator $g$. Apply the preceding argument to get $x,y,g$. Among the $b=d-a\ge t+2\ge5$ nonunits at most $\lfloor b/2\rfloor$ have no outgoing arrow, since their supports are disjoint and have size at least two, away from the unit rows. At least three nonunits consequently have outgoing arrows. Of the triple only $x,y$ can have such arrows. There is therefore some $z$ outside the triple with an arrow $z\to w$. Among the $C(d,k)$ patterns just counted, those selecting $z$ and avoiding $x,y,w$ violate this arrow. There are at least $\binom{d-4}{t-1}$ of them. Hence, allowing all exceptions back in,

$$
 |\mathcal F|\le C(d,k)-\binom{d-4}{t-1}+\binom{d-a}{t-a}< C(d,k).
$$

Indeed for $a\ge4$ the last term is at most $\binom{d-4}{t-4}<\binom{d-4}{t-1}$. For $a=3$ we have $3\le t\le7$ and the ratio of the loss to the possible addition is

$$
 \frac{(d-t)(d-t-1)(d-t-2)}{(d-3)(t-1)(t-2)}
 \ge\frac{t+2}{t-2}\frac{t+1}{t-1}\frac{t}{2t-1}
 \ge\frac95\frac86\frac7{13}>1 .
$$

The first inequality follows by increasing $d$ from $2t+2$ with $t$ fixed. This contradiction gives $a>t$, so the product test always applies. In the presence of a nonunit with no outgoing arrow we have now proved the claimed conclusion, including equality.

It remains that all vertices with no outgoing arrow are units. No arrow can end at a unit because all other functions vanish there. There is a nonunit since the scheme is non-amorphic. Following arrows on the nonunits gives a cycle. Two distinct vertices $x,y$ on it must be selected together or omitted together, allowing $B(d,k)$ choices. If some third nonunit $z$ exists, take an arrow $z\to w$. If $w$ belongs to the pair, this excludes at least $\binom{d-3}{t-1}$ choices, namely those selecting $z$ but neither of the pair. Otherwise it excludes

$$
 \binom{d-4}{t-1}+\binom{d-4}{t-3}
$$

choices. Both losses strictly exceed $\binom{d-3}{t-2}$, the second by Pascal's identity and $\binom{d-4}{t-1}>\binom{d-4}{t-2}$. If there are just two nonunits they are independent sum-one columns on the two rows left by the units. All sets containing both or neither fuse by support and dimension, so this is the excluded $\mathcal B_k$ case. This proves the upper bound and equality assertion. $\square$

## 8. Constructions and sharpness

### 8.1. The first two families

For $\mathcal A_k$ use the wreath product of [2, Example 2]. One explicit starting scheme is obtained from the affine plane of prime order $p>d$ by grouping its directions into $d-1$ nonempty classes. Color distinct points by the class of their joining direction. For the same-line matrices $M_j$ of single directions, including the diagonal, one has

$$
 M_j^2=pM_j,\qquad M_jM_l=J\ (j\ne l),\qquad \sum_j(M_j-I)=J-I .
$$

These identities give closure under multiplication for the sums of $M_j-I$ over any partition of the directions. Thus the starting scheme is amorphic. Take two copies and add one relation consisting of the pairs across copies. Its matrix squared is a multiple of the within-copy all-ones matrix, and multiplication by an old relation scales it by the old valency. All sets of old relations still fuse. Merging the new relation with just one old relation fails. The product of two distinct remaining old relations is zero across copies and positive on the old portion of that merger, by intersection of lines. This scheme is non-amorphic. Its $H_k$ contains $\mathcal A_k$ for every $3\le k\le d-2$. The graph $G$ has a clique on the $d-1$ old indices and is incomplete, so the normalization in §4.1 applies by the same star argument ($d-1\ge4$). A $k$-set using the new index omits at least two clique indices and so cannot fuse, by conditions 1 and 2 there. Hence $H_k=\mathcal A_k$ throughout.

For $\mathcal B_k$, Xiong [1, §5] describes precisely $\mathcal B_3$ for the non-amorphic schemes from the Brouwer–Pasechnik construction of [3, §5.2]. The construction supplies all $d\ge5$, taking the field order sufficiently large among the orders there. Theorem 2 with $k=3$ shows that the very same examples give $\mathcal B_s$ for every $2\le s\le d$. This proves the required attainment.

### 8.2. A finite seed for the third family

**Theorem 8.** For each $d\ge5$, there are primitive and imprimitive translation schemes of type $\mathcal C_k$ simultaneously for all $2\le k\le d$, on $O(d^2)$ points. Their fusion partitions put $X,Y$ together or leave $X,Y,G$ as singletons, where these are the three special indices. For every sufficiently large $d$ there are $2^{\Omega(d)}$ pairwise nonisomorphic primitive examples, with identical eigenmatrices and the same number of points. Isomorphisms may permute the relations.

We first specify a four-color seed on the additive group of two six-bit words $(a,b)$. Zero is always reserved for the identity. We write $X,Y,G$ for the special colors, so $G$ here is a color label. Write $a=(s,t')$, $b=(y,z)$ in pairs over $\mathbb F_8=\mathbb F_2[\theta]/(\theta^3+\theta+1)$. In the seed formulas a label from 0 to 7 denotes the field element with those binary coefficients in the basis $1,\theta,\theta^2$, lowest bit first. Use the arrays below in the order $0,1,\ldots,7,\infty$.

$$
 \begin{aligned}
 R&=(3,6,4,7,3,3,6,2,7),\\
 J&=(6,1,5,4,1,1,1,4,2),\\
 f&=(0,1,0,1,1,1,0,0,1).
 \end{aligned}
$$

For $b=0$ use no special color. Otherwise put $x=s+3y+5z$, $w=t'+y$. Take $i=z/y$, $h=1/y$ if $y\ne0$, and $i=\infty$, $h=1/z$ otherwise. With $p=h/R_i$ form

$$
 (c,e)=
 \begin{cases}
 (p(ix+w)+J_i,\ f_i+\operatorname{Tr}_{8/2}(hx)),&i\ne\infty,\\
 (px+J_i,\ f_i+\operatorname{Tr}_{8/2}(hw)),&i=\infty .
 \end{cases}
$$

For $c=1$ use $X$ or $Y$ according as the bit $e$ is zero or one. For $c$ labelled $4,5,6,7$ use $G$. All remaining nonzero points are ordinary.

Here is the finite calculation used in this proof. Neither axis meets a special color. Fixing either coordinate at any nonzero value gives counts $(4,4,32)$ for $X,Y,G$ over the other coordinate. Write $W_j(\alpha,\delta)$ for the sum of $(-1)^{\alpha\cdot a+\delta\cdot b}$ over color $j$, using binary dot products. The joint values are

$$
 \begin{array}{c|rrr|r}
 & W_X&W_Y&W_G&\text{count}\\ \hline
 0 &252&252&2016&1\\
 1 &28&28&-32&504\\
 2 &12&-20&32&1008\\
 3 &-20&12&32&1008\\
 O &-4&-4&-32&1575
 \end{array}
$$

The two punctured frequency axes have row $O$ by the fixed-coordinate counts. To reproduce the calculation, list the three indicator arrays in order $64a+b$ with field pairs packed as $8s+t'$ and $8y+z$ using integer labels. For each bit from 0 to 11, replace each pair of entries differing in that bit, zero bit first, by their sum and difference in that order. After each step the processed bits have been summed with their character signs, proving the transform by induction. Tally the resulting triples. The short integer certificate in `checks/seed.py` implements this procedure. A second implementation in `checks/lift.py` uses a direct character matrix and a different field calculation.

### 8.3. Lifting the seed

In the construction only, $t$ will denote the size of a fibre. Let $q=64$, $V$ a $2r$-dimensional space over $K=\mathbb F_q$ with $r\ge1$, $n=q^{2r}$ and $t=n/q$. Take any symmetric nondegenerate $K$-bilinear form $\beta$ and use its absolute trace $b$ as binary pairing. A useful example on $E^2$, $E=\mathbb F_{q^r}$, uses $\beta=\operatorname{Tr}_{E/K}\det$. In characteristic two this is symmetric. Nondegeneracy follows by surjectivity of the linear functional at any nonzero argument and of the field trace.

For every $K$-line $L$ take a **binary linear** coordinate isomorphism $c_L:L\to\mathbb F_2^6$ and define $\pi_L(x)\cdot c_L(z)=b(x,z)$ for $z\in L$. The restriction map $\pi_L$ has rank six and kernel $L^\perp$. In particular, its fibres have size $t$. On $V^2$ use the three special indicators $D_i(x,y)$ from the seed evaluated at $(\pi_{Ky}(x),c_{Ky}(y))$ for $y\ne0$, with value zero for $y=0$. Assign all other nonzero pairs to the ordinary color.

For a color class of differences $D$, the adjacency matrix acts on an additive character by the scalar $\sum_{h\in D}\chi(h)$, by translating the summation variable. These characters form an orthogonal basis. The frequency $(u,v)$ uses the exponent $b(x,u)+b(y,v)$. For $u\ne0$ the sum in $x$ vanishes for every $L$ except $L=Ku$, since on each fibre a nontrivial character of $L^\perp$ sums to zero. The surviving sum is

$$
\widehat D_i(u,v)=t W_i(c_L(u),\pi_L(v)).
$$

For $u=0\ne v$ sum the fixed-$y$ marginal to get row $O$ scaled by $t$. At the origin the three valencies are $(n-1)t(4,4,32)$.

Each local pair $(\alpha,\delta)$ with $\alpha\ne0$ occurs $t(n-1)/63$ times globally. Remove the 63 frequencies with $\alpha=0$, $\delta\ne0$ of type $O$ before scaling the restricted counts, then add back the $n-1$ frequencies with $u=0$, $v\ne0$. Thus the global restricted multiplicities, in order $1,2,3,O$, are

$$
(n-1)(8t,16t,16t,24t+1).
$$

Indeed there are $(n-1)/63$ choices of line, a unique $u$ per line with the given nonzero coordinate, and $t$ choices of $v$ per projected value. The residual ordinary column is determined by the restricted sum $-1$. Its valency is $(n-1)(24t+1)$.

### 8.4. Splitting the ordinary color

Any $K$-linear self-adjoint $M$ with $\beta(My,y)=0$ for all $y$ yields an ordinary punctured graph $H_M=\{(My,y)\}\setminus\{0\}$ because $\pi_{Ky}(My)=0$. Its punctured annihilator has equation $v=Mu$ and lies in the $O$ frequencies, using the dual-axis check above. The horizontal axis $y=0$ and its annihilator $u=0$ also qualify. With the determinant pairing, multiplication by any $a\in E$ works, providing $|E|+1$ subspaces including the axis. Distinct graphs meet only at zero when their map differences are nonsingular. The same holds for their annihilators.

Split $m$ such directions with pairwise trivial intersections, where $m\le t+1$. Their individual restricted eigenvalues are $n-1$ on the corresponding annihilator and $-1$ elsewhere. The remaining $O$ row multiplicity and ordinary valency both equal $(24t+1-m)(n-1)>0$ even for $m=t+1$, the larger construction below. One may group any of the new ordinary colors. Denote their positive weights, including the remainder, by $w_j$, so the ordinary valencies are $w_j(n-1)$ and $\sum w_j=24t+1$.

Add the same vector $(4t,4t,32t,w_1,\ldots,w_h)$ to every restricted row and divide by $n$. In the first three coordinates the special rows become

$$
R_1=(1/2,1/2,0),\qquad
R_2=(1/4,-1/4,1),\qquad
R_3=(-1/4,1/4,1),
$$

extended by zero ordinary coordinates. The other rows are precisely the ordinary coordinate vectors. For a partition of the colors, summing within blocks respects this affine normalization. The principal row stays separate by its total sum. The partition forms a scheme exactly when the count of distinct projected restricted rows equals the number of blocks. Indeed the diagonalized adjacency matrices and the identity span a space of dimension one plus the number of blocks, and the generated unital algebra has dimension the number of distinct joint rows by interpolation. This proves the scheme property for the discrete partition by taking the relation of each color to consist of pairs of points whose difference has that color. Symmetry holds in characteristic two.

If $X$ and $Y$ are in one block, the projected rows are exactly the block unit vectors. Otherwise $R_1,R_2,R_3$ have different fractional parts $1/2,1/4,3/4$ on the $X$ block, and all are nonintegral. There are exactly three more projected rows than there are blocks meeting an ordinary color. In this separate case the number of projected rows equals the number of blocks precisely when $X,Y,G$ are each singleton blocks. Thus the number of fusions is $\operatorname{Bell}(d-1)+\operatorname{Bell}(d-3)$. At every $2\le k\le d$ the fusing sets are exactly those containing both $X,Y$ or wholly ordinary. Here $d$ is three plus the number of ordinary colors. In particular the pair graph is $K_2\sqcup K_1\sqcup K_{d-3}$.

### 8.5. Quadratic order and primitivity

Use the standard Desarguesian Kerdock set in [5, Proposition 3.11 and (3.12)], taking $x*a=xa^2$. The following direct argument verifies the precise properties used here.

Let $F=\mathbb F_{q^{2r-1}}$, $V=F\oplus K$, $T=\operatorname{Tr}_{F/K}$ and

$$
\beta((x,c),(y,d))=T(xy)+cd,\qquad
M_a(x,c)=(a^2x+aT(ax)+ac,T(ax)),\quad a\in F.
$$

Then $\beta(M_a(x,c),(y,d))=T(a^2xy)+T(ax)T(ay)+cT(ay)+dT(ax)$ is symmetric and alternating. For $a\ne b$, equality $M_a(x,c)=M_b(x,c)$ gives $z=T(ax)=T(bx)$ and $(a+b)x=z+c$. The left side has trace zero and the right lies in $K$, on which $T$ is the identity since the extension has odd degree. Hence $x=c=0$. These $t$ graphs, and optionally the axis, can therefore be split simultaneously.

Choose $r$ minimal with $t=q^{2r-1}\ge 2(d-4)$. Then $n=qt=O(d)$. Splitting $d-4$ graphs individually gives an imprimitive scheme, since a single graph is a union of cliques. Splitting $2(d-4)$ graphs in pairs yields $d-4$ ordinary colors of weight two plus a remainder of weight at least two. A symmetric scheme is primitive if it has no nontrivial equivalence relation that is a union of its relations. Connectivity of each nonidentity relation graph suffices for this. Every ordinary graph of weight $w\ge2$ has valency $w(n-1)$ strictly above both restricted eigenvalues $-w,n-w$. The special valencies also exceed all their restricted eigenvalues. Thus the valency has multiplicity one for each nonidentity graph. The dimension of the kernel of its graph Laplacian is one, so it is connected and the scheme is primitive. Both schemes have $O(d^2)$ vertices.

For this partition rule the order of growth is best possible. Merging $X,Y$ yields an amorphic scheme with $d-1\ge4$ classes. By the canonical form recalled in [1, §1], its point count is $s^2$ and valencies are $t_i(s-1)$ with nonzero same-sign integers $s,t_i$ and $\sum t_i=s+1$. Hence $|s|\ge d-2$. If the scheme is primitive then this fusion remains primitive. In the positive case $t_i=1$ would give a disconnected relation. In the negative case $|s|\ge d\ge5$, so $t_i=-1$ would give $\lambda=4-|s|<0$ by $\lambda=k+rs'+r+s'$ for valency $k$ and restricted eigenvalues $r=1,s'=1-|s|$. Thus in the primitive case $|s|\ge2d-3$.

### 8.6. Many nonisomorphic examples

Keep $t\ge2(d-4)$ as above. Make one ordinary color of weight three by combining three directions, $d-5$ ordinary colors of weight two, and a remainder. This needs $2(d-4)+1\le t+1$ directions, including the horizontal axis if necessary. The residual weight is at least $23t$. All ordinary weights are at least two, so the scheme is primitive. The color of weight three is uniquely specified by its valency. Its graph is the union of the cliques on the cosets of three additive subspaces, any two of which are complementary.

Independently on each of the $(n-1)/63$ binary six-dimensional $K$-lines used by the lift, choose whether to exchange the names $X,Y$ in the local seed. The local table above is invariant under this exchange as a multiset, with rows 2 and 3 interchanged. All axis sums stay fixed. The Fourier calculation localizes to one line at each frequency with $u\ne0$, so the eigenmatrices and the splitting are unchanged. This gives $2^{(n-1)/63}$ distinct labelled colorings since each line has points of both colors.

In the weight-three graph a clique not on one coset has size at most four. Indeed, fix a clique vertex $P$. For each of the three cosets through $P$, a clique vertex off that coset can meet its points using only the other two directions, with at most one point in each. Thus each coset through $P$ contains at most one other clique vertex. The maximum cliques, of size $n$, recover the cosets. Disjointness among them recovers their three parallel classes.

Consequently any isomorphism induces a permutation of the three parallel classes. Order the three source and three image directions correspondingly, and make separate binary linear coordinate changes in source and target taking the respective triples to horizontal, vertical and diagonal. Such changes exist since the first two directions are complementary and the third is the graph of an additive isomorphism between them. Translate the image of zero to zero. A point permutation respecting the first two parallel classes has the form $(x,y)\mapsto(f(x),g(y))$, and the third class imposes $f(x)+g(y)=h(x+y)$. Setting $x=0$ and $y=0$ gives $f=g=h$, an additive bijection. Thus every isomorphism is binary affine in the original coordinates, even when the classes were permuted.

There are at most $n^2\,2^{4(\log_2 n)^2}$ binary affine maps. A fixed point permutation applied to one labelled example permits at most two target colorings in the family, since $X$ and $Y$ alone have valency $4t(n-1)$ and the other relations are fixed as sets throughout the family. Allowing relation renaming, there are at least

$$
2^{(n-1)/63-4(\log_2 n)^2-2\log_2 n-1}
$$

nonisomorphic schemes. For fixed $d$ this grows exponentially in $n$ as $r$ increases. Taking $r$ minimal as before gives $n=\Theta(d)$, hence $2^{\Omega(d)}$ such primitive examples on $O(d^2)$ points for increasing $d$. $\square$

## 9. The dual question

**Corollary 9.** Define $H_k^*$ by merging $k$ nonprincipal primitive idempotents as in [1, §4], leaving the others separate. Theorems 1, 2, 6 and 7 hold for $H_k^*$, including sharpness.

**Proof.** A partition of the idempotents is realized by a fusion precisely when the sum of its internal difference spaces is sent by $\Phi$ to a partition space. Indeed, for each realized partition the two spaces correspond by §2. Conversely, the resulting partition space on relations defines a fusion by the same criterion and gives exactly the prescribed row blocks. Thus the roles of $\Phi$ and $\Psi$ can be interchanged up to scale. All the upper bounds and structural proofs use only this criterion, positive masses, and similarity. Non-amorphicity is unchanged, since if every pair worked in either direction the bijection on root lines would force every pair in the other direction to work too.

For attainment of $\mathcal A_k$, the clique of order $d-1$ in §8.1 gives a clique of the same order on rows by the star argument. The same omitted-index argument then applies. For the other two families use the pair $Z$ and row pair $Z'$ of §6. Every partition grouping $Z'$ works on rows. Its space contains $L(Z')$, so compressing the pair gives a partition space. The compressed map is a scaled coordinate bijection. Pulling the partition back and expanding the compressed coordinate gives a partition grouping $Z$, since the whole kernel $L(Z)$ is included. In particular all row triples through $Z'$ work. Whether the two compressed indices correspond is invariant under inversion. By §6 this gives the same alternative, $\mathcal B_k$ or $\mathcal C_k$, for $3\le k\le d-2$. Thus the examples of §8 attain all the required dual sizes. $\square$

## 10. Scope and verification

The triple result answers the maximum-edge reading of [1, §5]. It does not classify all inclusion-maximal non-amorphic examples. At $d=2k-1$ the two leading patterns tie. The next **distinct** size there is left open.

The construction uses the familiar method of splitting off spreads, as in [3, Lemma 2.2 and §5]. The four-class negative-type example in [3, §6.1, p. 9] has a related normalized table with $1/2$ in place of $1/4$ in the two signed entries of rows 2 and 3. In that table merging $X$ with $G$ or $Y$ with $G$ gives extra pair fusions. Our construction has the partition rule in Theorem 8. It makes no assertion about extending that negative-type example.

The upper bounds and rigidity arguments do not depend on a search. Theorem 8 uses the finite calculation in §8.2. The accompanying programs also give direct intersection counts for the seed and independent checks of the first determinant lift. The general lift and isomorphism count are mathematical arguments. The two Lean modules cover the strict marked-set count of §3.5 and the deletion implication of §4.3 under their respective combinatorial hypotheses. They do not establish those hypotheses from a scheme or verify the paper as a whole.

### Reproduction and provenance

The only finite input required by the construction is the three-color calculation in §8.2. From the root of the supplement run `python -B checks/direct.py` with Python 3.10 or later. This stand-alone checker uses the defining sums at all 4,096 frequencies, tests both marginals and both axes, and prints the five rows and `DIRECT_CERTIFICATE_PASS`. Run `python -B checks/seed.py` for the second calculation by a fast transform and direct intersection counts. Neither needs an external package. The supplement explains the optional larger check, the arithmetic tests in §7 and the exact scope of the Lean replay.

The [project preprint and source snapshot](https://github.com/Alswek123/fusion-hypergraph-extrema/tree/8a70bb49cd542d83537548c1b85394132b388d95) were posted on 29 December 2026. This manuscript presents the same results with additional proof details and a separate direct certificate checker. The snapshot is an earlier version of this work, with no independent priority or verification implied.

**Research disclosure.** Alswek directed the research. OpenAI Codex and collaborating AI agents developed the proofs, wrote the programs, carried out internal checks and prepared this manuscript. No independent human review or priority determination is claimed.

## References

[1] Yanzhen Xiong, *Characterizations of amorphic association schemes in terms of fusing triples*, 2026. [arXiv:2604.27360](https://arxiv.org/abs/2604.27360).

[2] Edwin R. van Dam, Jack H. Koolen and Yanzhen Xiong, *Characterizations of amorphic schemes and fusions of pairs*, *Journal of Combinatorial Theory, Series A* **215** (2025), 106045. [DOI](https://doi.org/10.1016/j.jcta.2025.106045), [preprint](https://arxiv.org/abs/2404.00567).

[3] Edwin van Dam, Jack H. Koolen and Yanzhen Xiong, *Almost amorphic association schemes*, 2026. [arXiv:2604.06538](https://arxiv.org/abs/2604.06538).

[4] Peter Frankl and Zoltán Füredi, *A new short proof of the EKR theorem*, *Journal of Combinatorial Theory, Series A* **119** (2012), 1388–1390. [DOI](https://doi.org/10.1016/j.jcta.2012.03.012), [preprint](https://arxiv.org/abs/1108.2179).

[5] William M. Kantor, *Orthogonal spreads and translation planes*, in *Progress in Algebraic Combinatorics*, Advanced Studies in Pure Mathematics **24** (1996), 227–242, §3.4. [DOI](https://doi.org/10.2969/aspm/02410227). [Author's copy](https://pages.uoregon.edu/kantor/PAPERS/JapanProc.pdf#page=7).
