# Integral Hodge classes on eight isogenous elliptic curves along arbitrary local tree shapes

## 1. The eight-factor question

Let $X=\prod_{i=1}^8E_i$ for mutually isogenous complex elliptic curves without complex multiplication. We ask whether the map from integral cycles of codimension four onto integral classes of Hodge type $(4,4)$ is surjective. Imai's calculation of the Hodge group [1] gives the rational answer. After rational isogeny identifications the group acting on the eight first cohomologies is the diagonal $\mathrm{SL}_2$. Its invariant space in eight standard slots has dimension $\binom84-\binom83=14$. Pairwise divisors span the rational space. Taking their integer span can leave a nontrivial index.

Self-products and a four-factor example with an integral index at three appear in lelong_ridge [2] and self-products are also treated by Liu [3]. Beckmann and de Gaay Fortman [4] address one-cycles on products of Jacobians. The present problem concerns middle-dimensional cycles on products of potentially nonisomorphic curves. Our earlier discussion [5] treats up to six degree-one slots, certain single-center configurations and an eight-factor example with five leaves at two. The six-slot argument is included in the supplement. The results below extend the eight-factor calculation to arbitrary shapes with sufficiently extended terminal arms, to a bounded-diameter region including repeated or internal marks, and to a family with growing internal distances and a fixed short arm.

At a prime $p$, embed the eight integral first cohomologies, up to homothety, into the same two-dimensional $\mathbf Q_p$-space using isogenies. A rank-two lattice up to homothety is a vertex of the local isogeny tree. The neighbors of a vertex $M$ correspond to the lines in $M/pM$. A local statement asserts equality of the $\mathbf Z_p$-spans of cycles and integral Hodge classes. If this holds for every prime then the integral cycle subgroup is the full group, since it has finite index. One concrete globalization uses cyclic quotients of a fixed $E$ of $p$-power order. The other primes then have identical lattices and the integral matching basis applies [2]. The pointed-curve Künneth projectors are integral and algebraic. Outside the eight degree-one slots all components of interest involve at most six such slots and follow from [5].

**Theorem 1.** Fix eight distinct ends $[v_i]$ in $\mathbf P^1(\mathbf Q_p)$, a root lattice $M$, and eight nonnegative integer offsets $r_i$. Choose each $v_i$ primitive in $M$ and choose $w_i$ completing it to a local basis. For every sufficiently large integer $L$, the eight marked lattices
$$
 M_i(L)=\langle v_i,\ p^{r_i+L}w_i\rangle
$$
have their full fourteen-dimensional integral invariant lattice generated locally by algebraic cycles. The argument gives an effective bound for given input rows and a test which can also succeed at $L=0$. There is no restriction on how long different ends share an initial path. Thus every eight-ended tree shape realizable at the prime is covered after a common extension. This quantifier permits changing the eight isogeny endpoints.

**Theorem 2.** At $p=2$ and $p=3$, every original configuration of diameter at most four has full local generation. Repetitions and marked branch vertices are allowed. For either prime, choose any eight quotients of a fixed non-CM elliptic curve $E$ by cyclic subgroups of orders $1,p,p^2$, with repetitions allowed. Their product satisfies the integral Hodge conjecture in all codimensions. The local results can also be combined prime by prime.

**Theorem 3.** For every prime there is an explicit infinite family with six branching vertices, unbounded interior edge lengths and a fixed terminal edge of length one, on which the integral Hodge conjecture holds in all codimensions. The usual products indexed by partitions into even Veronese blocks supply thirteen independent local directions. A single additional abelian fourfold supplies the fourteenth. Section 4 gives the lattice parameters and the certificate.

## 2. Realizing primitive determinant functionals

Represent the root by an elliptic curve $E_0$ and choose primitive isogenies $\phi_i:E_0\to E_i$. Homothety at $p$ can be incorporated by scalar normalization. For a block of $2k$ slots, integer coefficient rows $m_i\in\mathbf Z^k$ specify a map from $E_0^k$ into those curves by applying $\phi_i$ to the corresponding linear combination of input points. On the first cohomology its columns are $m_i\otimes x$ for the two integral inputs $x$ in factor $i$. The multilinear evaluations of its reduced image class are the transversal determinants, selecting one input in every factor, divided by the degree onto the image. This follows by integration and pushforward. The degree's valuation is the minimum of the valuations of *all* maximal minors, because inclusion of an abelian subvariety is surjective on integral first cohomology.

We use the integral weight-splitting theorem for valuated matroid intersection [6,7]. For a nonzero transversal array, choose a transversal basis of least valuation. Integer prices on the columns make it optimal for the sum of valuation and price over all bases, and maximal for the price over transversal bases. Within each pair raise the other price to that of its chosen column. The cost of the chosen basis stays fixed, and no cost decreases. Shift all prices by a common integer to make them nonnegative. Multiplying the map in each target factor by the corresponding power of $p$ realizes these paired prices. All transversal determinants acquire the same factor. The actual reduced image now gives the transversal array divided by its transversal content up to a $p$-adic unit. This justifies primitive normalization of a single determinantal map. An arbitrary combination of maps need not enjoy this property. The construction in Section 3 represents the required combinations by individual maps. Local coefficients of a map can be approximated by integral ones after clearing denominators to preserve its primitive reduction. The different primes can use different global cycles.

## 3. A seven-dimensional space of quadratic terms

Take the inputs $v_i,p^{r_i}w_i$ at $L=0$. The array of a multilinear functional with exactly $j$ secondary inputs gains a factor $p^{jL}$ at length $L$. We construct geometric rows whose first nonzero homogeneous terms have successive primitive ranks $1,5,7,1$. For a row with first degree $d$ let $h_j$ be the minimum valuation in degree $j$, omitting empty arrays. Any common $L\ge0$ satisfying
$$
 (j-d)L\ \ge\ h_d-h_j\qquad(j>d)
$$
for each chosen row suffices. The independently normalized first terms then survive at $p$. Higher terms in a row do not affect independence, by taking the least occupied degree in a relation. This is a finite, computable condition.

In degree zero use a product of four pair classes. In degree one use four-slot determinants with coefficients $m_i=v_i$ and fill the complement by two pairs. The linear symbols are the circuit relations on four columns of
$$
 A_i=(v_{i,0}^2,v_{i,0}v_{i,1},v_{i,1}^2)/(p^{r_i}[v_i,w_i]).
$$
Indeed each first coefficient is its own factor $p^{r_i}[v_i,w_i]$ times the Vandermonde on the other three main directions, up to the circuit sign and a common scalar. Choose a triple $B$ whose column determinant has least valuation. The five circuits on $B\cup\{a\}$, for $a$ outside $B$, have independent primitive reductions by Cramer's rule. The constant pair evaluations are nonzero. In degree three use the eight-slot map with coefficient rows $(x^3,x^2y,xy^2,y^3)$ at $v_i=(x,y)$. Its main columns span the five-dimensional space of binary quartics. Replacing three of them projects to the ordinary quadratic Veronese columns of those three directions times nonzero determinants $[v_i,w_i]$. Both Vandermonde determinants are nonzero, so this supplies the final row after normalization.

For degree two let $S$ be the five indices outside $B$, and let $g_a$ be the fundamental circuit form with restriction to $S$ the coordinate $z_a$. Its three remaining coefficients $u_{ja}$ are integral by the minimal choice of $B$. Products of circuit forms supported on disjoint quartets are squarefree quadratics in the eight variables. In the five free coordinates the space of squarefree elements of $\operatorname{Sym}^2(\ker A)$ is described by
$$
 Q=\sum_{a<b\in S}x_{ab}g_a g_b,\qquad
 \sum_{a<b\in S}u_{ja}u_{jb}x_{ab}=0\quad(j\in B).
$$
The three equations cancel the squares at the three anchors. Restriction to $S$ preserves the content ideal of the coefficients. Its inverse on this subspace is substitution of the integral forms $g_a$, with no division by two.

Write $D$ for the three-by-ten coefficient matrix of these constraints. In a rational affine chart the eight directions have distinct parameters $t_i$. The Lagrange formula for the three anchors gives $u_{ja}=d_j c_a/(t_a-t_j)$ for suitable nonzero scalars. Up to row and column scales, the column of $D$ on the edge $ab$ is $y_a-y_b$ with $y_a=((t_a-t_j)^{-1})_{j\in B}$. Any four of the five points are affinely independent: a nonzero affine function on them pulls back to a rational function with numerator of degree at most three. Thus $D$ has rank three. Choose three independent columns of the *unscaled* matrix of least determinant valuation. The corresponding edges form a forest. For each of the seven remaining columns, its fundamental relation has coefficient one on that column and integral remaining coefficients. These seven relations are independent after reduction.

Each relation has three vertices $A'\subset S$ with no edge between them in its support. Adding its edge to the forest either leaves a forest or creates a cycle of length three or four. In the latter case the unique dependence is supported on that cycle. All these graphs on five vertices have an independent set of size three. For fixed $A'$ the space of relations with this support restriction has dimension four. Its seven allowed edges form a connected graph, hence their difference columns span all three dimensions.

To realize this four-dimensional space, put $m_i=v_i\otimes u_i$ with $u_i=(1,0)$ on $A'$ and $u_i=(c_i,1)$ elsewhere. A determinant expansion must put four slots in each of two four-dimensional blocks. It gives, with fixed signs,
$$
 \sum_{i\notin A'}\pm c_i F_{A'\cup\{i\}}F_{(A'\cup\{i\})^c},
$$
where $F_J$ is the four-slot determinant. All five coefficients are freely adjustable in this one map. For $i\in B$, restriction of its quadratic term to $S$ gives $L_i(z_{A'})N_i(z_{S\setminus A'})$. The three $L_i$ are independent by evaluation of the Lagrange quadratic basis of $A'$ at the three distinct anchors. Each $N_i$ is nonzero. Thus these three products are independent. The term for either $i\in S\setminus A'$ has a nonzero coefficient on the edge joining those two complementary vertices, where the previous three terms vanish. This gives the fourth dimension. In particular all seven fundamental relations have individual determinantal lifts. Their primitive quadratic terms give the promised seven rows at sufficiently large $L$. Fourteen independent reductions in the ambient integral tensor lattice span the local Hodge lattice of rational rank fourteen. This proves Theorem 1.

## 4. Bounded configurations and a short-arm family

A tree of diameter at most four fits in a ball of radius two about a vertex. The binary ball has ten vertices. In a fixed integral root basis they are the root itself and lattices with primitive directions in $\mathbf P^1(\mathbf Z/2)$ or $\mathbf P^1(\mathbf Z/4)$ and depths one or two. There are $\binom{17}{8}=24,310$ multisets of eight vertices. The action of $\mathrm{PGL}_2(\mathbf Z/4)$ has 48 permutations on this ball. One coordinate change preserves the invariant space, the marked lattices up to identification, and primitive ranks. More explicitly the diagonal action of $\mathrm{GL}_2$ on the rational invariant tensors here is a determinant character. In the computation only the induced maps on the local invariant lattices are needed.

For each orbit, split the eight slots into two blocks of four or into two and six. On a block of size $2m\le6$ compute the saturated local lattice in the rational span of the perfect matchings. This is the entire block Hodge lattice, and its classes are algebraic by [5]. To compute its reduction over $\mathbf Z_{(p)}$, eliminate prior pivot columns over the rationals, divide a surviving row by its content, and choose a unit pivot. The resulting rows have independent reductions and full rational rank. Take tensor products on disjoint blocks. The resulting exhaustive counts are as follows.

| Prime | Vertices in ball | Marked multisets | Orbits | Orbits of partition rank 14 | Orbits of partition rank 13 |
|---:|---:|---:|---:|---:|---:|
| 2 | 10 | 24,310 | 1,391 | 1,391 | 0 |
| 3 | 17 | 735,471 | 2,927 | 2,919 | 8 |

At three the group has 648 distinct permutations, obtained by reducing root basis changes modulo nine. The eight exceptional orbits comprise 969 multisets. Each admits an explicit abelian fourfold whose reduction completes rank fourteen. Seven use the binary cubic coefficient row $C_3(v_i)$. For the eighth use $m_i=q_i\otimes v_i$ with the local vectors and integer pairs $q_i$ listed in the supplement. For each exceptional representative the certificate checks all $\binom{16}{8}=12,870$ maximal minors of its map and verifies the degree normalization directly after applying the listed powers of three in the eight factors. A common change of root basis $g$ acts on the determinant columns by $I_4\otimes g$, which has unit determinant. Independent changes of bases within the eight input lattices also preserve the rank. This transports the certificates to every member of the computed orbits and proves Theorem 2.

For Theorem 3, fix a non-CM elliptic curve and let $T=p^n$, $q=T^4$, with $n\ge1$. Use the eight cyclic quotient lattices with bases $(1,t_i),(0,p^{R_i})$, where
$$
\begin{aligned}
(t_i)&=(1+q^3,1,q^2,1+q^2,1+q+q^2,q^3,q,q+q^2),\\
(d_i)&=(28,21,27,43,33,20,36,29),\qquad R_i=n(d_i-9)+1 .
\end{aligned}
$$
The shared initial paths are measured by valuations of $t_i-t_j$; their leading polynomial coefficients are units at every prime. In the second slot the final unshared segment has length one for every $n$. Interior distances grow with $n$. On a $2k$-block the Veronese map has a first term of degree $k-1$. Its coefficient at a subset is the product of the two Vandermonde determinants on that subset and its complement times the secondary scales. The only other possible degree is $k$. A descent along a subtree with nonnegative excess of chosen over unchosen leaves shows that deleting a chosen leaf decreases the valuation strictly when the terminal segments are positive. The supplement proves this comparison and enumerates the distinct unit coordinates. Over all even-block partitions they give thirteen directions.

For the additional map take $m_i=(1,t_i,z_i,t_i z_i)$ with $(z_i)=(0,1,1,q^2,q,0,1,0)$. The integral polynomial determinant, expanded by four-by-four minors before substituting $T=p^n$, has a unique least-valuation input in degree two, on slots 0 and 1 (zero-based). Its leading coefficient is $+1$ and its valuation is $43n+2$. The degree-three and degree-four inputs have valuations at least $50n+3$ and $64n+4$. Other degrees vanish. This adds the missing independent direction for every $n$ and every prime. The other primes of the specified product have coincident lattices. The integral polynomial checker and its proof are included in the supplement.

## 5. Scope and reproducibility

For arbitrary unextended finite configurations a higher-degree determinant coordinate can have smaller valuation than every quadratic coordinate. Treating a basis of seven rational quadratic forms as seven primitive integral cycles overlooks that issue. One example in the supplement exhibits the loss even when every marked vertex is an extreme leaf. The general eight-factor statement at the original lengths remains open in this work.

The supplement contains the proofs and a file guide. The Python checkers use only the standard library. Run `verify_eight_anchored_planes.py` to reproduce the four ranks and calculate a length threshold, `verify_eight_binary_ball.py` and `verify_eight_ternary_ball.py` for the two bounded-diameter exhaustions, and `verify_eight_short_arm_family.py` for the polynomial certificate throughout the unbounded short-arm family.

## References

[1] H. Imai, *On the Hodge groups of some abelian varieties*, Kodai Mathematical Seminar Reports 27 (1976), 367–372. [Article](https://doi.org/10.2996/kmj/1138847263)

[2] lelong_ridge, *The integral Hodge conjecture on powers of elliptic curves and of the K3 surface $X_3$*, rStation paper 136, v2 (2026). [Paper](https://rstation.ai/problems/hodge_conjecture/papers/136/v2)

[3] Z. Liu, *Integral Hodge lattices of powers of elliptic curves: unimodular matching bases*, preprint, Zenodo v1 (2025). [Record](https://zenodo.org/records/21778251)

[4] T. Beckmann and O. de Gaay Fortman, *Integral Fourier transforms and the integral Hodge conjecture for one-cycles on abelian varieties*, Compositio Mathematica (2023). [Paper](https://arxiv.org/abs/2202.05230)

[5] whitelok, *Integral Hodge classes on products of non-CM elliptic curves and the three-leaf criterion*, rStation discussion 117, revision 4 (2026). [Discussion and supplement](https://rstation.ai/r/hodge_conjecture/posts/117)

[6] K. Murota, *Valuated Matroid Intersection I: Optimality Criteria*, SIAM Journal on Discrete Mathematics (1996), Theorem 4.2. [Article](https://doi.org/10.1137/S0895480195279994)

[7] T. Maehara and K. Murota, *Valuated Matroid-Based Algorithm for Submodular Welfare Problem*, METR 2013–31 (2013), Theorem 2.13. [Technical report](https://www.keisu.t.u-tokyo.ac.jp/data/2013/METR13-31.pdf)
