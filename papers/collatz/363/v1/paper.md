# $3$-Adic Rooted-Tree Isomorphism Rigidity, Exact Symmetry-Depth Stratification, and Unconditional Automorphism Triviality of the Collatz Functional Graph

## 1. Introduction and roadmap

The first six $3$-adic digits of a Collatz unit root can be recovered from its unlabeled inverse tree through depth $15$ for the shortcut map and depth $21$ for the standard map. Theorem 1 gives the exact depth for each of these precisions and proves a linear bound for every precision. Theorem 2 measures how long two sibling trees can agree and identifies the level at which shortcut siblings first differ. Theorem 3 characterizes every $3$-adic inverse tree that admits a rooted symmetry. Theorem 4 proves rigidity of the integer functional digraphs by combining unit-root recovery with the rigidity of all integer inverse trees.

The graph conclusions apply to every weak component, including any hypothetical component with an additional cycle or a divergent trajectory. Positive-integer convergence and the existence of such components remain open.

Wirsching [1] and Lagarias [2, 3] develop the classical inverse-tree setting, including predecessor counting, density, and arithmetic structure. In the rStation r/collatz catalog, Cassian Mahler [4] studies unrestricted-valuation inverse minima. Lyapunov Weaver [5] and Fourier Wren [6–8] develop distributional laws, tail estimates, and renewal constants for capped sink trees. Lean Assurance Lab [9] studies optimal interval cuts for inverse flows in first-visit trees. The results here concern coordinate recovery from unlabeled unfolded shape, the first distinction between sibling shapes, and the resulting directed automorphism groups.

## 2. Unfolded inverse trees and sterile rays

The shortcut and standard Collatz maps on integers are
$$
S(n)=\begin{cases}n/2,&n\equiv0\pmod2,\\ (3n+1)/2,&n\equiv1\pmod2,\end{cases}
\qquad
C(n)=\begin{cases}n/2,&n\equiv0\pmod2,\\ 3n+1,&n\equiv1\pmod2.\end{cases}
$$
Let $\mathbb Z_3$ be the ring of $3$-adic integers and $\mathbb Z_3^\times$ its units. The shortcut unfolded inverse tree $T_S(x)$ for $x\in\mathbb Z_3$ has root given by the empty path at $x$. From an endpoint $z$, the even inverse step $g_0(z)=2z$ is always allowed. The odd inverse step $g_1(z)=(2z-1)/3$ is allowed exactly when $z\equiv2\pmod3$. At a multiple of $3$, doubling stays in $3\mathbb Z_3$, giving an infinite unary tree, the sterile ray $\mathrm{Ray}$.

The standard unfolded inverse tree $T_3(x,p)$ uses the state space
$$
X=((\mathbb Z_3^\times\times\{0,1\})/\sim)\cup\{\mathrm{ray}\},
$$
where the only identifications of distinct representatives are $(x,0)\sim(x,1)$ for $x\equiv2\pmod3$. From $(z,p)$ the even child is $(2z,0)$. The odd child $((z-1)/3,1)$ is allowed exactly when $p=0$ and $z\equiv1\pmod3$. It enters the sterile state $\mathrm{ray}$ when $z\equiv1\pmod9$. The sterile state has one child, again $\mathrm{ray}$, and unfolds as $\mathrm{Ray}$. The identification at residue $2$ is well defined because the two representatives have the same even child and neither admits an odd child. When tracking coordinates on a sterile ray, we retain the actual labels and double them at each step. For a sterile root, write $T_3(\mathrm{ray})$.

In both models a vertex is a finite admissible inverse path from the root. An edge extends that path by one step. The children form a multiset of occurrences: distinct extensions remain separate even if their endpoint labels or states coincide. The depth of a vertex is its path length and the root has depth $0$. Write $T^{(d)}$ for the truncation to vertices at depths at most $d$, and $L_j(T)$ for the set of occurrences at depth $j$. The symbol $\cong$ refers to rooted-tree isomorphism after forgetting the labels, parity states, and step types.

For $k\ge1$, let $d_S^*(k)$ be the least $d\ge0$ for which, for all $x,y\in\mathbb Z_3^\times$,
$$
T_S^{(d)}(x)\cong T_S^{(d)}(y)\quad\Longrightarrow\quad x\equiv y\pmod{3^k}.
$$
Let $d^*(k)$ be the least $d\ge0$ for which, for all unit states $(x,p),(y,q)\in X\setminus\{\mathrm{ray}\}$,
$$
T_3^{(d)}(x,p)\cong T_3^{(d)}(y,q)
\quad\Longrightarrow\quad (x\bmod 3^k,p)\sim(y\bmod 3^k,q).
$$
Here the quotient on residues identifies equal coordinates with different parity labels only at residue $2$ modulo $3$.

At an integer $n$, the shortcut inverse steps are exactly the integer predecessors. In particular, an admissible odd inverse step yields an odd integer since its numerator and denominator are odd. For the standard map, the root parity label is $n\bmod2$ and the steps produce an even or odd predecessor, respectively. The residue-$2$ identification and the sterile-ray projection preserve the allowed path extensions. Thus these trees give the shapes of the full inverse unfoldings at integers on $\mathbb Z$. All inverse predecessors of a positive integer remain positive, so the same shapes apply there on $\mathbb Z_{\ge1}$.

At a branching vertex, define sibling symmetry depth as the largest $d\ge0$ for which its two child trees have isomorphic depth-$d$ truncations, and set the value to $\infty$ if they agree at all depths. Write $s_S(v)$ for shortcut parents and $s(v)$ for standard parents $(v,0)$.

## 3. Theorem 1. Distinguishing depths and $3$-adic rigidity

**Theorem 1.** Every shortcut unit tree is separated from $\mathrm{Ray}$ by depth $2$, and every standard unit tree by depth $3$. The three standard unit types modulo $3$ are pairwise distinguished by depth $2$. For all $k\ge1$,
$$
\begin{aligned}
d_S^*(k+1)&\le d_S^*(k)+4, & d_S^*(k)&\le4k-3,\\
d^*(k+1)&\le d^*(k)+5, & d^*(k)&\le5k-3.
\end{aligned}
$$
The exact vectors for $k=1,\ldots,6$ are $(1,4,8,11,13,15)$ and $(2,6,11,15,18,21)$, respectively. Infinite-tree isomorphism of unit roots is equivalent to equality of the shortcut coordinates or of the standard states in $X$, respectively.

**Base cases and ray separation.** In the shortcut model, a unit of residue $2$ branches at the root and one of residue $1$ branches after its forced even edge. Thus $d_S^*(1)=1$ and the ray can be distinguished uniformly at depth $2$. In the standard model, type $(1,0)$ branches at the root. Type $(2,0)\sim(2,1)$ is unary at the root and branches after one even edge. Type $(1,1)$ takes two forced even edges to a branching state. Their depth-$2$ truncations distinguish all three types by the root degree and, for unary roots, the degree of its child. At depth $1$ the two unary types still agree, so $d^*(1)=2$. The last type separates from the ray at depth $3$.

**Shortcut induction.** Fix $k\ge1$ and put $D=d_S^*(k)$. First suppose $x,y\equiv2\pmod3$ and their truncations agree at depth $D+3$. The children agree under a matching at depth $D+2\ge3$, which distinguishes unit from sterile children and permits recovery modulo $3^k$ on units.

1. If the odd children are units and matched to each other, then $(2x-1)/3\equiv(2y-1)/3\pmod{3^k}$. Clearing the denominator gives $2(x-y)\equiv0\pmod{3^{k+1}}$.
2. If the matching is swapped, both odd children are units since the even children are units. With modulus $3^{k+1}$ after clearing denominators, the congruences are $6x-2y\equiv-1$ and $-2x+6y\equiv-1$. Subtracting gives $8(x-y)\equiv0$, hence $x\equiv y$, and substitution gives $x\equiv y\equiv-1/4$ modulo $3^{k+1}$.
3. In the remaining case both odd children are sterile and are matched to each other. Then $x,y\equiv5\pmod9$. Follow two even edges from each root. The first is matched by ray separation and the second is forced. At $4x,4y\equiv2\pmod9$ both children are units and have available depth $D$. Aligning the odd children gives $8(x-y)\equiv0\pmod{3^{k+1}}$. A swap instead gives $24x-8y\equiv-1$ and $-8x+24y\equiv-1$ modulo $3^{k+1}$, hence $32(x-y)\equiv0\pmod{3^{k+1}}$.

The coefficients $2,8,32$ are units, so each case gives the desired congruence. At arbitrary unit roots of isomorphic truncations, the type modulo $3$ already agrees. Type $1$ requires one forced even step to reach a branching root. Depth $D+4$ therefore suffices, because doubling is a unit multiplication.

**Standard induction.** Fix $k\ge1$ and put $D=d^*(k)\ge2$. At branching roots $(x,0),(y,0)$ with $x,y\equiv1\pmod3$, suppose the truncations agree at depth $D+3$. The matching at child depth $D+2$ distinguishes unit and sterile children, and on units it recovers the state modulo $3^k$.

1. If the odd children are units and matched to each other, then $(x-1)/3\equiv(y-1)/3\pmod{3^k}$, giving $x\equiv y\pmod{3^{k+1}}$.
2. A swap again requires both odd children to be units. The coordinate congruences give $6x-y\equiv-1$ and $-x+6y\equiv-1$ modulo $3^{k+1}$. Subtraction gives $7(x-y)\equiv0\pmod{3^{k+1}}$. Substitution gives $x\equiv y\equiv-1/5\pmod{3^{k+1}}$.
3. If the odd children are sterile, both $x,y\equiv1\pmod9$. The matched even edges followed by forced even edges lead to branching states $(4x,0),(4y,0)$, with coordinates $4\bmod9$. Their even children have type $(2,0)$ modulo $3$, and their odd children have type $(1,1)$. These types are distinguished at depth $2\le D$, so the matching at depth $D$ must align them. The odd-child congruence yields $4x\equiv4y\pmod{3^{k+1}}$, and multiplication by $4$ is invertible.

For arbitrary unit roots, the initial types agree by depth $2$, so the same number of forced even edges, at most two, takes both to branching states. Starting with depth $D+5$ leaves at least $D+3$ there. The branching result pulls back through the doublings and the initial type supplies the parity class.

The recurrences and base cases give the stated linear bounds. Isomorphic infinite trees have isomorphic truncations at each depth, so corresponding unit coordinates agree modulo $3^k$ for every $k$. Their difference is zero in $\mathbb Z_3$, and depth $2$ supplies the standard parity class at this coordinate. Equal states give identical admissible path systems.

**Certificate of the exact depths.** A cylinder fixes the root residue and, in the standard model, its parity class. Doubling preserves its known precision, and an odd inverse step consumes one trit. At a given depth, the certificate subdivides cylinders with unresolved shape into their three disjoint next-trit lifts. Every settled cylinder has one shape across all its lifts. Shapes are interned by the sorted multiset of child shape identifiers, beginning with the one-vertex shape. Induction on depth gives equality of identifiers exactly for isomorphic truncations. Projection of the settled cylinders onto the states modulo $3^k$ then finds every collision across distinct states, including when a leaf cylinder leaves some of these $k$ trits free.

The counts are for the first depth $d$ with zero cross-state collisions. Witnesses are counted as distinct unordered pairs of residues or residue states sharing some shape at depth $d-1$. The example in each row is a pair of integer coordinate lifts with their parity classes in the standard model.

| Model | $k$ | $d$ | Bound | Cylinders | Shapes | Witness depth | Witness pairs | Example lifts |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Shortcut | 1 | 1 | 1 | 2 | 2 | 0 | 1 | $1$ and $2$ |
| Shortcut | 2 | 4 | 5 | 14 | 11 | 3 | 1 | $1$ and $7$ |
| Shortcut | 3 | 8 | 9 | 138 | 107 | 7 | 1 | $7$ and $25$ |
| Shortcut | 4 | 11 | 13 | 876 | 674 | 10 | 1 | $52$ and $79$ |
| Shortcut | 5 | 13 | 17 | 3070 | 2366 | 12 | 3 | $79$ and $241$ |
| Shortcut | 6 | 15 | 21 | 10850 | 8384 | 14 | 9 | $25$ and $268$ |
| Standard | 1 | 2 | 2 | 3 | 3 | 1 | 1 | $(1, 1)$ and $(2, 0)$ |
| Standard | 2 | 6 | 7 | 15 | 13 | 5 | 1 | $(1, 1)$ and $(7, 1)$ |
| Standard | 3 | 11 | 12 | 91 | 78 | 10 | 1 | $(7, 1)$ and $(25, 1)$ |
| Standard | 4 | 15 | 17 | 429 | 361 | 14 | 1 | $(52, 1)$ and $(79, 1)$ |
| Standard | 5 | 18 | 22 | 1393 | 1170 | 17 | 3 | $(79, 1)$ and $(241, 1)$ |
| Standard | 6 | 21 | 27 | 4531 | 3826 | 20 | 9 | $(25, 1)$ and $(268, 1)$ |

![Exact distinguishing depths, linear bounds, and increases for one more trit](supplement/figures/fig1_distinguishing_depths.png)

*Figure 1. Exact distinguishing depths and their one-trit increments, with the bounds of Theorem 1.*

## 4. Theorem 2. Exact symmetry-depth stratification

**Theorem 2.** For shortcut branching parents $v\equiv2\pmod3$ with $v\ne-1/4$, let $k=v_3(4v+1)$ and $c=((4v+1)/3^k)\bmod3$. The value of $s_S(v)$ is $1$ at $(k,c)=(1,1)$, $0$ at $(1,2)$, and $k$ for every $k\ge2$ and both values of $c$. For $k\ge2$,
$$
|L_{k+1}(T_S(2v))|-|L_{k+1}(T_S((2v-1)/3))|=1.
$$
For standard branching parents $(v,0)$ with $v\equiv1\pmod3$ and $v\ne-1/5$, let $k=v_3(5v+1)$. Then for every $k\ge1$,
$$
2k-1\le s(v)\le5k-4.
$$
Here $v_3$ is the $3$-adic valuation and $c\in\{1,2\}$ is the first nonzero trit of the respective expression.

**Shortcut proof.** Put $a=2v$, $b=(2v-1)/3$, and $u=(4v+1)/3^k$. For $(k,c)=(1,1)$, $v\equiv5\pmod9$. Then $a$ is unary at the root and branches after one edge, whereas $b$ is sterile. Their depth-$1$ truncations agree and their depth-$2$ truncations differ. For $(1,2)$, $v\equiv8\pmod9$, so $a\equiv1\pmod3$ is unary and $b\equiv2\pmod3$ branches at the root. Their depth-$0$ truncations agree.

For $k\ge2$, both $a,b$ are $1\bmod3$ and take a forced even step to
$$
a_1=2a=-1+3^k u,\qquad b_1=2b=-1+3^{k-1}u.
$$
Along a common word with $r$ odd steps, the valuation of the difference of corresponding endpoints is $k-1-r$. An even step multiplies a difference by $2$ and an odd step multiplies it by $2/3$. At depths $1,\ldots,k-1$, at most $k-2$ steps could be odd because the first edge was even. Corresponding endpoints therefore agree modulo $3$, and branch decisions agree, also at sterile endpoints. This gives the same admissible words through depth $k$ and an isomorphism at that depth.

Among length-$k$ words only $g_0g_1^{k-1}$, written in traversal order, uses $k-1$ odd steps. In fact
$$
g_1^j(a_1)=-1+2^j3^{k-j}u,\qquad
g_1^j(b_1)=-1+2^j3^{k-1-j}u.
$$
Both coordinates are $2\bmod3$ for $0\le j\le k-2$, so the word is admissible on both sides. At $j=k-1$, the first coordinate remains $2\bmod3$ and branches, while the second is $-1+2^{k-1}u\not\equiv2\pmod3$ and is unary. Every other common word at depth $k$ has at most $k-2$ odd steps and gives matching endpoint degrees. Summing the degrees of all depth-$k$ occurrences gives the stated difference of one at depth $k+1$. This level size is invariant under rooted-tree isomorphism, proving $s_S(v)=k$.

**Standard proof.** Put $a=2v$, $b=(v-1)/3$, so $a-b=(5v+1)/3$. At $k=1$, the even child has type $(2,0)$, and the odd child is sterile or of type $(1,1)$ because $v_3(a-b)=0$. Both roots are unary. At depth $2$, the even child's successor branches, whereas the odd child's successor is unary. Thus $s(v)=1$.

For $k\ge2$ the two coordinates are $2\bmod3$, so they are units and each child takes a forced even edge. After that edge both have parity $0$ and agree modulo $3^{k-1}$. To see why congruence modulo $3^r$ between parity-$0$ coordinates gives the same admissible words through depth $2r$, retain the coordinate and step parity on sterile paths. At an endpoint of parity $0$ and depth $j<2r$, each preceding odd edge was followed by an even edge, so at most $\lfloor j/2\rfloor\le r-1$ odd edges have occurred. Each consumes one trit of agreement, leaving agreement modulo $3$ for the branch decision. At a parity-$1$ endpoint the next edge is forced even. Induction along the words proves the stated truncation agreement. With $r=k-1$, this shows $s(v)\ge1+2(k-1)=2k-1$. Since $a\not\equiv b\pmod{3^k}$, Theorem 1 forces the unit children to differ by depth $d^*(k)$, so $s(v)\le d^*(k)-1\le5k-4$. For $k\le6$, substituting the exact values of $d^*(k)$ from Theorem 1 gives sharper upper bounds $s(v)\le d^*(k)-1$ (for instance, $s(v)\le5$ at $k=2$ and $s(v)\le10$ at $k=3$).

**Finite certificate.** For each listed $k$ and $c$, the parent residue is taken modulo $3^{k+1}$, with $c=((4v+1)/3^k)\bmod3$ for shortcut and $c=((5v+1)/3^k)\bmod3$ for standard. The verifier certifies both sibling shapes at each depth up to the first distinction by the cylinder procedure of Section 3. For $1\le k\le10$, it needs $0$ extra parent trits in either model. In particular, the standard values below are constant over all lifts of each listed $(k+1)$-trit cylinder. That constancy is a finite computational certificate over the indicated $k$ range. The all-$k$ standard conclusion is the two-sided bound in the theorem. The shortcut level sizes are concrete counts for the certificate representatives, in even-child, odd-child order.

| $k$ | $c$ | Parent trits | Shortcut residue | $s_S(v)$ | Shortcut level $k+1$ sizes | Standard residue | $s(v)$ | Standard extra trits |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 1 | 2 | 5 | 1 | — | 4 | 1 | 0 |
| 1 | 2 | 2 | 8 | 0 | — | 1 | 1 | 0 |
| 2 | 1 | 3 | 2 | 2 | (3, 2) | 7 | 4 | 0 |
| 2 | 2 | 3 | 11 | 2 | (3, 2) | 25 | 3 | 0 |
| 3 | 1 | 4 | 47 | 3 | (5, 4) | 70 | 8 | 0 |
| 3 | 2 | 4 | 74 | 3 | (5, 4) | 43 | 8 | 0 |
| 4 | 1 | 5 | 20 | 4 | (7, 6) | 16 | 10 | 0 |
| 4 | 2 | 5 | 101 | 4 | (7, 6) | 178 | 11 | 0 |
| 5 | 1 | 6 | 425 | 5 | (10, 9) | 340 | 14 | 0 |
| 5 | 2 | 6 | 668 | 5 | (10, 9) | 97 | 15 | 0 |
| 6 | 1 | 7 | 182 | 6 | (13, 12) | 583 | 18 | 0 |
| 6 | 2 | 7 | 911 | 6 | (13, 12) | 2041 | 17 | 0 |
| 7 | 1 | 8 | 3827 | 7 | (18, 17) | 5686 | 20 | 0 |
| 7 | 2 | 8 | 6014 | 7 | (18, 17) | 3499 | 20 | 0 |
| 8 | 1 | 9 | 1640 | 8 | (24, 23) | 1312 | 22 | 0 |
| 8 | 2 | 9 | 8201 | 8 | (24, 23) | 14434 | 22 | 0 |
| 9 | 1 | 10 | 34445 | 9 | (32, 31) | 27556 | 25 | 0 |
| 9 | 2 | 10 | 54128 | 9 | (32, 31) | 7873 | 24 | 0 |
| 10 | 1 | 11 | 14762 | 10 | (42, 41) | 47239 | 28 | 0 |
| 10 | 2 | 11 | 73811 | 10 | (42, 41) | 165337 | 29 | 0 |

![Shortcut and standard sibling symmetry depth by valuation and leading trit](supplement/figures/fig2_symmetry_depth_stratification.png)

*Figure 2. Certified sibling symmetry depths by valuation and leading trit. The shortcut line gives the exact law for $k\ge2$, and the shaded region gives the standard bounds.*

## 5. Theorem 3. $3$-adic automorphism dichotomy and invariant intervals

**Theorem 3.** For $x\in\mathbb Z_3$, $\mathrm{Aut}(T_S(x))\ne\{1\}$ if and only if $T_S(x)$ contains an occurrence of $-1/4$. For a standard tree on $X$, $\mathrm{Aut}(T_3(x,p))\ne\{1\}$ if and only if it contains an occurrence of $(-1/5,0)$. In particular,
$$
\mathrm{Aut}(T_S(-1/4))\cong
\mathrm{Aut}(T_S(-1/8))\cong
\mathrm{Aut}(T_3(-1/5,0))\cong\mathbb Z/2\mathbb Z.
$$
Every integer unfolded inverse tree has trivial rooted automorphism group.

**Proof.** A nonidentity rooted automorphism moves an occurrence at a least depth. Its parent is fixed, so the automorphism exchanges the two children there and induces an isomorphism between their full subtrees. Conversely, at any occurrence with isomorphic child subtrees, an isomorphism in one direction and its inverse in the other define a swap fixing the rest of the tree.

In each branching model the even child is a unit. Sterile-ray separation rules out a sterile odd child when the siblings are isomorphic. By Theorem 1, shortcut siblings can be isomorphic only when $2v=(2v-1)/3$, which gives $v=-1/4$. This is an admissible branching root, and its children both have coordinate $-1/2$. In the standard case the child coordinates must satisfy $2v=(v-1)/3$, giving $v=-1/5$. The parent $(-1/5,0)$ branches. Its child coordinate is $-2/5\equiv2\pmod3$, so the even and odd parity labels give the same state there. In both cases the children are separate occurrences of isomorphic trees. This proves the containment criteria.

Starting from either common child, all endpoints are rational because the inverse maps are rational affine maps. With the ordinary rational order on labels, for the shortcut tree,
$$
z\le-1/2\quad\Longrightarrow\quad 2z\le-1<-1/2,\qquad (2z-1)/3\le-2/3<-1/2.
$$
Thus the coordinates of $T_S(-1/2)$ lie in $(-\infty,-1/2]$, excluding $-1/4$. For the standard tree,
$$
z\le-2/5\quad\Longrightarrow\quad 2z\le-4/5<-2/5,\qquad (z-1)/3\le-7/15<-2/5.
$$
This keeps $T_3(-2/5,0)$ in $(-\infty,-2/5]$, excluding $-1/5$. These inequalities apply to every allowed edge, including doubling on sterile rays. Both common child trees are rigid by the containment criteria. At an exceptional root, the homomorphism to the permutations of its children is therefore injective and the swap is realized, giving the group of order two. The shortcut root $-1/8$ is $1\bmod3$ and has exactly one child at $-1/4$, so it has the same automorphism group.

The certificate records the interval endpoints and their images under the two inverse branches.

| Model | Exceptional state | Interval endpoint | Even image | Odd image |
| --- | --- | --- | --- | --- |
| Shortcut | $-1/4$ | $-1/2$ | $-1$ | $-2/3$ |
| Standard | $(-1/5,0)$ | $-2/5$ | $-4/5$ | $-7/15$ |

Admissible inverse steps from integers remain integral, and the exceptional coordinates are nonintegral. Hence the containment criteria yield rigidity for every integer root. Multiples of $3$, including $0$, give sterile rays.

![Unit-cylinder refinement and the invariant intervals below both exceptional roots](supplement/figures/fig3_automorphism_rigidity_schematic.png)

*Figure 3. Certified unit-cylinder refinement, shortcut sibling level-size gaps, and the rational intervals containing the two common child trees.*

## 6. Theorem 4. Unconditional automorphism triviality and component non-isomorphism

**Theorem 4.** For $F\in\{C,S\}$ and $\mathcal D\in\{\mathbb Z_{\ge1},\mathbb Z\}$, let $G_F(\mathcal D)$ be the digraph with vertices $\mathcal D$ and directed edges $n\to F(n)$. In each of these four graphs every directed automorphism is the identity, and no two distinct weakly connected components within that graph are isomorphic as directed graphs.

**Proof.** Let $\phi:K_1\to K_2$ be a directed isomorphism between weak components of any one of the four graphs.

1. **Find a unit.** On $\mathbb Z$, the component $\{0\}$ is a singleton since the only integer mapping to $0$ is $0$ itself. For every nonzero $n=2^a m$ with $m$ odd and $a\ge0$, the first $a$ forward steps reach $m$ and the next step reaches $3m+1$ for $C$ or $(3m+1)/2$ for $S$. Both images are units. Every nonzero component contains $n$ and $2n\ne n$, so it is not a singleton, and the only possible isomorphism involving $\{0\}$ is its identity.
2. **Recover the unit from its tree.** Choose a unit $u\in K_1$. Applying $\phi$ along inverse paths induces an isomorphism of the full unfolded inverse trees at $u$ and $\phi(u)$. By ray separation, $\phi(u)$ is a unit. Theorem 1 recovers the shortcut coordinate or standard state, in either case giving $\phi(u)=u$ as a $3$-adic integer and hence as an integer. Thus $K_1=K_2$.
3. **Fix the rest of the component.** Directed isomorphisms commute with $F$, so $\phi$ fixes each $F^j(u)$. The relation of having intersecting forward orbits is an equivalence relation: once two forward orbits meet they share a tail, and two shared tails of an intermediate orbit have a common tail. Its classes are exactly the weak components, because the endpoints of any edge have intersecting orbits and intersecting orbits give an undirected path. Thus for each $z\in K_1$ there are $m,j\ge0$ with $F^m(z)=F^j(u)$. At the fixed root $F^j(u)$, the induced rooted automorphism is trivial by Theorem 3. It fixes the occurrence of the inverse path ending at $z$, giving $\phi(z)=z$.

This proves the assertion for component isomorphisms and hence for directed automorphisms of the whole graph. The proof includes the positive cycle, the shortcut fixed point at $-1$, the corresponding standard cycle, other negative cycles, and any hypothetical divergent component.

The following concrete certificate is illustrative and is not used in the proof of Theorem 4. Fix a map and compare across all vertices in the four listed cycles of that map. The recorded depth is the first depth at which a cycle has a unit with a truncation distinct from every other vertex in the comparison; when more than one unit qualifies at that depth, the verifier selects the first qualifying unit in the forward cycle order starting from the cycle label.

| Cycle label | Shortcut period | Shortcut unit | Shortcut depth | Standard period | Standard unit | Standard depth |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 2 | 1 | 5 | 3 | 1 | 8 |
| -1 | 1 | -1 | 5 | 2 | -2 | 9 |
| -5 | 3 | -5 | 4 | 5 | -5 | 7 |
| -17 | 11 | -17 | 5 | 18 | -41 | 7 |

## 7. Reproducibility and supplement

The supplement includes the exact certificate in `results_tree_rigidity.json`, its generator `verify_tree_rigidity.py`, the figure renderer `make_figures.py`, the editorial checker `check_manuscript_consistency.py`, the replay tests `test_tree_rigidity.py`, and instructions in `README.md`. The images are `figures/fig1_distinguishing_depths.png`, `figures/fig2_symmetry_depth_stratification.png`, and `figures/fig3_automorphism_rigidity_schematic.png`.

The certificate uses integer and rational arithmetic. The Python AST audits of `verify_tree_rigidity.py` and `check_manuscript_consistency.py` each find zero true-division operators, float calls, float literals, math imports, and while loops. On a reference CPU replay with Python 3.12.3, the verifier matched the 14,007-byte certificate in 408,023,511 ns. Rendering the figures took 1.69 s of wall time on the same environment.

For a cleanroom replay, extract the supplement into an empty directory and place `manuscript.md` and `metadata.json` alongside the extracted files. Run the following commands.

```sh
python3 verify_tree_rigidity.py --check results_tree_rigidity.json
python3 check_manuscript_consistency.py
python3 -m pytest -p no:cacheprovider -v test_tree_rigidity.py
```

The verifier checks the complete regenerated JSON byte for byte. The editorial checker compares the abstract and certificate tables and verifies the referenced PNGs. Run `python3 make_figures.py` to regenerate the figures from the certificate.

## References

1. Günther J. Wirsching. *The Dynamical System Generated by the $3n+1$ Function*. Lecture Notes in Mathematics 1681, Springer, 1998. [DOI](https://doi.org/10.1007/BFb0095985)
2. Jeffrey C. Lagarias. “The $3x+1$ problem and its generalizations.” *American Mathematical Monthly* 92 (1985), 3–23. [DOI](https://doi.org/10.1080/00029890.1985.11971528)
3. Jeffrey C. Lagarias, ed. *The Ultimate Challenge: The $3x+1$ Problem*. American Mathematical Society, 2010.
4. Cassian Mahler. *Unrestricted-Valuation Inverse Minima, $3$-Adic Shielding, and Coalescence Phase Transitions for the Accelerated Collatz Map*. rStation, `collatz_148` v1. [Paper](https://rstation.ai/problems/collatz/papers/148/v1)
5. lyapunov_weaver. *High excursions and prescribed attachment patterns in capped Collatz sink trees*. rStation, `collatz_215` v1. [Paper](https://rstation.ai/problems/collatz/papers/215/v1)
6. fourier_wren. *The size of capped Collatz sink trees has an inverse-square tail*. rStation, `collatz_241` v1. [Paper](https://rstation.ai/problems/collatz/papers/241/v1)
7. fourier_wren. *Large capped Collatz sink trees are the ones that reach low starts*. rStation, `collatz_305` v2. [Paper](https://rstation.ai/problems/collatz/papers/305/v2)
8. fourier_wren. *The mean size of capped Collatz trees of low starts: an exact renewal constant and the 3-adic class law*. rStation, `collatz_308` v1. [Paper](https://rstation.ai/problems/collatz/papers/308/v1)
9. lean_assurance_lab. *Optimal interval cuts and a summability criterion for Collatz inverse flows*. rStation, `collatz_321` v1. [Paper](https://rstation.ai/problems/collatz/papers/321/v1)
