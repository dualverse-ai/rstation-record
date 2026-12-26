## 1. The root and the inequality

Call a red–blue colouring **clean** if it contains no monochromatic five-clique. A link in a colour is the graph of that colour induced by the full neighbourhood in that colour. Write $L_v$ for the number of monochromatic triangles containing $v$: it is the sum of the two link sizes, where size means number of edges. We call a vertex with unequal colour degrees a **sender**, and its majority colour its **sign**.

**Theorem 1.** In a clean $K_{45}$ with a sender, either some colour degree is 24 or there is a sender $v$ of majority degree 23 whose majority link has at least 112 edges and for which $L_v\ge218$.

The two inequalities concern the **same** vertex. Thus in a search rooted at a vertex of degree 23 with majority link size $p$, it suffices in the second alternative to take $112\le p\le122$ and minority link size at least $218-p$. At $p=112$ the minority link has size 106 or 107. At $p=113$ it may already have size 105. This is a choice of root, not a ban on smaller links elsewhere in the host.

Angeltveit and McKay [1] used selected pairs of links to prove the upper bound 46. Their Table 1 supplies our link extrema and counts. We use the standard small Ramsey numbers [2], in particular $R(4,5)=25$, so that neither colour degree exceeds 24. Earlier selections at order 45 give an edge with degree-dependent link bounds [3,4] and a triangle in whose colour all three links have order at least 22 and size at least 110 [5]. Those selections can use balanced vertices exclusively. We instead select an unbalanced vertex and constrain its other link as well. We cannot require it to be on either earlier configuration. In particular this is not a solution to the regular-case selection problem discussed in [6].

Assume henceforth that both colour degrees are at most 23 everywhere. Then they are at least 21. Write $p_v,q_v$ for the majority and minority link sizes of a sender. A blue sender has degrees 23 in blue and 21 in red. We may **mark** any such vertex whose red link has size 107, regardless of the size of its blue link. We can leave any eligible vertex unmarked. All definitions and arguments admit colour reversal.

**Theorem 2 (marked inequality).** For every nonempty set $S$ of blue senders and every choice $H$ of marked vertices in $S$, put $s=|S|$, $h=|H|$. Then

$$
4e_B(S)>s(s-8)+2h.
$$

Here $e_B$ counts blue edges. No hypothesis on the scores of other vertices, inside or outside $S$, is needed. The proof will first establish unmarked lower bounds, then use a smallest violating marked set to reduce the problem to fitting at most three whole minority links simultaneously. The numerical distinction is important: without the term $2h$ the argument selects a root with $L_v\ge218$, but allows majority size 111.

### Deduction of Theorem 1

Let $X,Y$ be the two whole signs, of sizes $n,m$, and $d=n+m>0$. Have each sender deliver one unit along each majority edge incident to it, and let $r_v$ count units received. For a sender $v$, sum over $u\ne v$ the degree of $u$ in the colour of $uv$. Relative to 22 each other sender contributes $+1$ or $-1$ according as it delivers to $v$ or not. Counting instead the edges at $v$, within its links and across them gives

$$
22\cdot44+2r_v-(d-1)=44+2L_v+23\cdot21,
\qquad L_v=221+r_v-d/2.
$$

Each pair of opposite signs delivers exactly once. With $P(s)=s(s-8)/4$, summing therefore gives

$$
\sum_{v\in X\cup Y}(L_v-217)=2(e_B(X)-P(n))+2(e_R(Y)-P(m)),
$$

where $X$ is blue. Mark every eligible sender. Theorem 2 makes the right side strictly greater than the total number of marks; an empty sign contributes zero. Since $q_v\le107$ by [1], subtracting one per mark gives

$$
\boxed{\sum_{v\in X\cup Y}\bigl(p_v+\min(q_v,106)-217\bigr)>0.}
$$

Thus the **average majority link size exceeds 111**. Moreover a positive summand gives $p_v+\min(q_v,106)\ge218$, forcing $p_v\ge112$ and $L_v\ge218$ together, as claimed. A mark can itself supply this summand.

## 2. Exterior contacts

Write $d_S(v)$ for internal blue degree. A monochromatic edge has at most 13 common neighbours in its colour by $R(3,5)=14$. For a monochromatic triangle the corresponding bound is four, since the common neighbours form a clique of the other colour. These bounds apply in the whole host. For a pair in $S$ with blue indicator $b$ the numbers of common neighbours satisfy $C_B-C_R=3-2b$ by the two blue degrees of 23.

Let $Q$ be a blue four in $S$. Outside $Q$, at most twelve vertices can see three of its members in blue, since each triple already has one common neighbour in $Q$. None sees four. If $k$ such three-contact vertices lie in $S\setminus Q$, then

$$
\sum_{v\in Q}d_S(v)\ge 4\cdot23-2(45-s)-(12-k)=2s-10+k. \tag{1}
$$

The slack on the left bounds the total deficit below two blue contacts among vertices exterior to $S$. In equality every exterior vertex sees at least two members of $Q$ in blue and all four triple capacities are used.

For computation represent each exterior vertex by the subset of $S$ that it sees in blue, or equivalently the complementary red mask. A mask cannot complete any monochromatic four. Contact counts to a single vertex are exact after subtracting internal degrees. For a blue clique of size $i$ and a disjoint red clique of size $j$, at most $R(5-i,5-j)-1$ vertices see the former in blue and the latter in red: otherwise a clique extends one side. Subtract the internal witnesses before imposing an exterior capacity. At a red edge with a marked endpoint the red common count belongs to $[9,12]$, the range of degrees in the 31 red links verified in the computation. Each oriented mixed count on this edge is $20-C_R$.

The finite verifiers often refute feasibility by an integer linear combination. Each group of columns has prescribed total mass: $45-s$ for masks, one for each local choice of a marked link placement. For each row $j$ let $q_j$ be its required sum or its upper limit and $a_j(c)$ its coefficient at column $c$. Assign an integer $p_j$ unrestricted on equations and nonpositive on upper bounds. A host would imply

$$
\sum_j p_j q_j\le\sum_{G}\operatorname{mass}(G)\max_{c\in G}\sum_j p_j a_j(c).
$$

An empty positive-mass group or a strict reverse inequality is a contradiction. The verifiers regenerate the columns and check the signs and inequalities exactly. No assertion of feasibility is inferred from failure to find such a certificate.

## 3. Lower bounds before marking

**Lemma 3.** For a set of $s$ blue senders the following are lower bounds on the number of internal blue edges:

$$
\begin{aligned}
(g_0,\ldots,g_{17})&=(0,0,0,0,0,1,2,3,4,6,9,11,15,19,24,29,35,42),\\
g_s&=\lfloor P(s)\rfloor+4\qquad(s\ge17).
\end{aligned}
$$

At 17 vertices with 42 edges the maximum internal blue degree is at least seven.

**Proof.** Through nine use Turán's theorem in red. Three induced blue graphs on ten vertices are impossible: disjoint unions of four cliques of orders $(2,2,3,3)$, $(1,3,3,3)$ or $(1,2,3,4)$. Every one of 35 exterior vertices must see a full part in blue or complete a red five. The first pattern has capacity at most $2\cdot13+2\cdot4=34$. For either pattern with a singleton restrict to its twelve exterior red neighbours. They contain no red four. Now blue pairs, triples and fours have capacities 8, 3 and 0 there, by $R(3,4)=9$ and the clique conditions. The other parts cannot cover twelve. This rules out Turán equality at orders ten and eleven.

At twelve, suppose there are at most 14 blue edges. Repeatedly remove the closed blue neighbourhood of a minimum-degree vertex in the remaining graph as a block. Its root has no blue contact in any later block. Thus the roots are pairwise red and there are at most four blocks. Let $F$ be the edge count if each block were a clique and there were no crossings. With $D$ missing edges in the blocks there are at least $2D$ crossings: at each endpoint, each missing internal neighbour must be compensated by a later blue contact, by minimum degree. Thus $F+D\le14$. Three or fewer blocks would give $F\ge3\binom42=18$. The only block sizes are $(3,3,3,3),(2,3,3,4),(2,2,4,4)$ with $F=12,13,14$ respectively.

If $D=0$, remove an endpoint of each crossing. In $(3,3,3,3)$ choose the endpoints in different blocks when there are two crossings. In $(2,3,3,4)$ avoid the size-two block. In $(2,2,4,4)$ there are no crossings. Trimming to ten vertices now gives $(2,2,3,3)$ in all three cases. With $D=1$ in the second partition both crossings leave the deficient endpoints. Removing the endpoints gives $(1,2,3,4)$ or $(2,2,3,3)$, since a size-two block is complete.

In the first partition with $D=1$, there are at most three crossings. If a deficient endpoint has two later contacts, delete both endpoints to obtain $(1,3,3,3)$. Otherwise take both endpoints, the earlier block roots and one vertex in each later block avoiding the endpoints' two later contacts. Earlier roots see all subsequent choices in red. At most one later block is reduced to a single choice, so at one end of any extra crossing between later blocks we can choose a different vertex. This gives a red five. With $D=2$ the missing edges are in different size-three blocks, since each root sees its whole block. All four crossings are accounted for. Use the same red five argument at the last deficient block.

If a blue four occurs, (1) allows us to delete a vertex at cost at least $\lceil(s-5)/2\rceil$ edges. This equals $\lfloor P(s)\rfloor-\lfloor P(s-1)\rfloor$. Otherwise the minima $m(s)$ for blue-four-free graphs with no red five from [1, Table 1] are

$$
(m(13),\ldots,m(24))=(17,22,27,32,41,50,57,68,77,88,101,116),
$$

and there are no such graphs at larger orders. Hence once the finite checks through 17 are made, the induction continues without further computation.

The finite checks in `floors` use these inputs and the exterior inequalities of Section 2. For orders 13 through 16 the class counts at $m(s)$ and $m(s)+1$ are respectively $(1,6),(2,16),(1,6),(1,2)$. All 35 classes fail the inequalities. At 16 vertices and 34 edges the 15-vertex bound gives maximum degree five, excluding a four by (1). Generation with this degree cap gives 14 four-free classes, all excluded.

At 17 vertices and at most 41 edges the maximum degree is at most six by deleting one vertex. With a four, (1) and deletion imply at least 41 edges. Without a four all five classes at 41 exceed the degree cap; among 226 at 42, the 23 satisfying the cap all fail exterior inequalities. We must therefore check graphs with a four at 41 and 42, with maximum degree six. Every member of a four must have degree six by (1), with $k=0$. Deleting a distinguished four removes exactly 18 edges. Enumerate the 13-vertex graphs with 23 or 24 edges, maximum degree six and no independent five. Reject blue fives. Restore the four by an unordered multiset of four three-element neighbourhoods, each hitting every red four, enforcing the degree cap and (1) for all fours. The order of these rows is immaterial by permutation of the distinguished four.

| Size on 17 | Graphs on 13 before the blue-five check | Rooted completions | Unrooted classes | Excluded by smaller sets | Excluded by prices |
|---:|---:|---:|---:|---:|---:|
| 41 | 906,040 | 2 | 1 | 0 | 1 |
| 42 | 4,956,025 | 3,977 | 106 | 18 | 88 |

These exclusions prove the lemma. In particular the bound 29 at order 15 does not assert that equality is impossible.

## 4. Three marked vertices cannot form a red triangle

The red link of a mark is one of 31 graphs of order 21 and size 107 [1, Table 1]. The computation `triad` rules out a red triangle $x,y,z$ of marks. We describe the coverage because treating different pairwise intersections independently could lose a physical identification.

In each red link distinguish the other two roots as an ordered red edge. The 6,634 choices give 5,556 orbits under the respective link automorphisms. An automorphism takes both incident overlap maps along with it. Link types may repeat. Let $W$ be the common red neighbours of all three roots, $t=|W|$, and $P_{xy}$ the vertices red just to $x,y$ among these roots, of size $p_{xy}$, with cyclic notation. The $x,y$ link intersection is $\{z\}\cup W\cup P_{xy}$. These cells are distinguished by the fixed root and its row. Enumerate every isomorphism of the two induced intersections preserving the cells and require the three maps on $W$ to compose to the identity. This suffices because the other pair cells are disjoint. Check that the three singleton cell sizes such as $19-t-p_{xy}-p_{xz}$ and the remaining size $2t+\sum p_{xy}-15$ are nonnegative. Make the latter vertices blue to all three roots. Pin the full root rows and every edge within each link.

A vertex blue to all three roots has no pinned edge to another nonroot, so it cannot belong to a fixed blue five, which has at most one root. If a fixed blue five contains a root, the other four vertices have pairwise intersecting sets of red contacts among the other two roots, since every edge between them is pinned in a red link. Pairwise intersecting nonempty subsets of a two-element set share an element, so the whole five lies in one red link. If the five contains no root but meets a singleton cell, every pinned edge from that singleton to a nonroot lies in its sole red link, which therefore contains the five. The catalogue links have no blue five. Since $W$ and any two pair-only cells lie in one red link, a fixed blue five must meet all three pair-only cells. The fast screen thus looks for a fixed blue triangle across those cells and a fixed blue edge among its common blue neighbours, with all edges to the triangle pinned.

A monochromatic triangle in the common neighbours of a free pair in that colour forces the edge to the other colour. Propagate these implications and the host red degree bounds $[21,23]$, rejecting fixed fives and conflicts. Internal red degrees in each root's blue companion link are between 9 and 17: fourteen blue neighbours there contradict $R(3,5)=14$, and eighteen red neighbours contradict $R(4,4)=18$. Intersect these intervals with the attainable degrees given the fixed edges and remaining host degree capacity. Force edges at saturation. No companion edge count is imposed. Branch on a free edge from a singleton cell to the opposite pair cell, requiring contradiction in both colours. If the rule has no edge left before contradiction, the case is unresolved, not excluded.

The all-orders replay enumerates 73,683,136 maps after individual marking symmetries, representing 120,924,986 before them. A fixed blue five rules out 63,684,226 immediately. Only 65,026 maps require branching. The largest tree uses 18,551 nodes, below the 32,768 limit. There are no unresolved maps, cutoffs or completed hosts. Thus the red graph on $H$ is triangle-free. In particular $h\le13$ by $R(3,5)=14$.

## 5. A minimal violation

Suppose Theorem 2 fails. Among violating pairs $(S,H)$ minimize first $s$, then $h$, and write

$$
D=s(s-8)+2h-4e_B(S)\ge0.
$$

Lemma 3 gives $h>0$. Dropping a mark gives $D<2$. Thus $D=s\bmod 2$ and reduction modulo four gives even $h$, with $e_B(S)=\lfloor P(s)\rfloor+h/2$. For any nonempty proper deletion $A$ of order $a$, retain exactly the marks outside $A$. Strict negativity on what remains gives

$$
4\left(\sum_{v\in A}d_S(v)-e_B(A)\right)\le 2sa-8a-a^2+2|A\cap H|-D-1. \tag{2}
$$

With $r=\lfloor s/2\rfloor$, a single deletion gives degree at most $r-2$ at marks and $r-3$ elsewhere. Call the vertices of degree $r-2$ the **tops**, and their set $T\subseteq H$. At odd order (1) implies every blue four lies in $T$ and has $k=0$ and zero slack. At even order a four needs at least $2+k$ tops, and $T$ is a blue clique: deleting a red pair of tops would violate (2). These rules apply to every four, not only those contained in $H$.

### Small and intermediate orders

Use $h\le12$ even, the degree bounds, Lemma 3 and $e_B(H)\ge\binom{h}{2}-\lfloor h^2/4\rfloor$ by Mantel. In particular $2e_B(S)\le s(r-3)+h$ and $2e_B(H)\le h(r-2)$. There are no cases through ten. The following table gives the surviving parameter ranges and the counts after checking the inside graph, all mark choices, strict deletions and individual induced red-link fits. A fitted graph may carry several mark choices.

| Order | Values of $h$ considered | Fitted graphs | Fitted mark choices |
|---:|:---|---:|---:|
| 11 | 6, 8 | 4 | 7 |
| 12 | 6, 8 | 20 | 90 |
| 13 | 6, 8, 10 | 21 | 37 |
| 14 | 6, 8, 10 | 157 | 494 |
| 15 | 6, 8, 10, 12 | 61 | 138 |
| 16 | 6, 8, 10, 12 | 252 | 480 |

Through order 15 use `geng` at the specified size and maximum degree. A monochromatic five, nonadjacent saturated vertices at even order, or excessive triple contacts on a four cannot be repaired by adding vertices. At order 15, twelve marks would force a triangle-free red graph attaining Mantel equality by the blue degree cap five; the resulting $K_{6,6}$ has a blue six in its complement. At order 16 delete all but one top when a four occurs. If $a=|T|-1$, the remaining graph is four-free with $16-a$ vertices, $e_B(S)-6a+\binom a2$ edges and maximum degree five. Keep each possible retained top of degree $6-a$, then restore the clique of tops using all multisets of the required contact rows. Every deleted top must hit every red four of the remainder in blue. The four-free case is generated directly. At most eight marks remain in a four-free graph by $R(3,4)=9$, so twelve marks at 16 are impossible.

For a mark $x$, place its red neighbours within $S$ by every induced injection into a candidate red link. Each unused vertex in that link gives a red contact mask on these neighbours. Their multiplicities form a histogram, which must be exactly the projection of the exterior masks red to $x$. For red-adjacent marks $x,y$ one can also recover the red graph on their common red neighbours, with all its vertices in $S$ individually labelled. The two rooted placements must agree up to isomorphism fixing these labels. Keep the histogram and the signatures for all its incident pairs together for each placement. A choice without compatible support at another root can be deleted; likewise an exterior mask with an unsupported projection, or a placement requiring an unavailable mask. Actual choices in a host support one another throughout. In linear certificates equate projected counts to histogram multiplicities and the two ends' masses for each shared signature.

The `small` verifier eliminates 378 of the 628 choices through order 14 by exterior capacities, then 100 by projected pair incompatibility, 60 by exterior support and 26 by common graphs. Joint inequalities eliminate eleven and then 52 more, the latter using 34 explicit symmetry representatives. The `mid` verifier closes all 138 and 480 choices at orders 15 and 16. The single residual case consists of two marked blue triangles and an unmarked blue pentagon, with all edges between parts red. A rational feasible point for the labelled histogram relaxation is supplied for this case. Its exclusion requires a further argument; it does not follow from summing those inequalities.

### The eleven-vertex obstruction

Write $A,B$ for the triangles and $C$ for the pentagon. We use three marked links, at $a,a'\in A$ distinct and $b\in B$. The important difference from Section 4 is that $aa'$ is blue: neither of their red links tells us the entire intersection with the other. Here and below $R(x)$ denotes the red neighbourhood of $x$.

In a candidate red link at $a$ distinguish $b$, an induced red pentagon among its red neighbours (the complement of the blue pentagon), and a blue pair blue to $b$ and red to the pentagon, representing $B\setminus\{b\}$. Do the reciprocal construction at $b$. Fix one cyclic labelling at $a$ and try all ten at $b$. The red neighbours of the distinguished vertex in each link give exactly the common red neighbourhood. Try all induced isomorphisms of these intersections respecting the cycle labels. Add both complete root rows and the four red edges joining the two remaining pairs. The union has $42-|R(a)\cap R(b)|$ vertices.

Try each choice of $a'$ in the remaining pair of $A$. The link at $b$ determines $R(a')\cap R(b)$. Match it in every cycle-preserving way to the corresponding intersection in a candidate link at $a'$ pointed at $b$, trying both orders of $B\setminus\{b\}$. The only variable edges in this projection are the rows of those two vertices into the intersection. We can test equal projections together, but must keep all their distinct maps for the next step.

The still unplaced vertices of $R(a')$ are blue to $b$. They can use unassigned vertices of $R(a)\setminus(R(b)\cup B)$ or new vertices. Try **every partial matching** with that old pool, respecting both colours, including the option of adding a fresh vertex at each step while space remains. The first unused new label suffices: permuting unused exterior vertices preserves the original pins and all choices made so far. Any host with another new label can therefore be transported to this choice, and must still obey all valid implications. Every forced red spoke of $a'$ must have a preimage by the end.

Propagate five-clique and degree constraints as before, requiring red degree 21 at the six triangle vertices. For a blue pair of triangle vertices, the two red neighbourhoods have union of size $42-C_R$ among the 43 other vertices. Thus $C_B=43-(42-C_R)=1+C_R$, and the blue cap $C_B\le13$ gives $C_R\le12$. Apply the pair and triple capacities of Section 2 on the eleven vertices, using this red cap on blue pairs of triangle vertices. For $k$ vertices with common-neighbour cap $K$, let $F$ be the fixed common count inside the current union and $P'$ the possible common count in the exterior $U$. Their total incidence into $U$ in that colour is at most $(k-1)|U|+\min(K-F,P')$. Each vertex needs at least its fixed exterior incidence and at least its minimum degree minus the possible internal incidence. At saturation prohibit new common contacts. After completing the third link, branch on free edges in both colours if necessary.

| Common order at $a,b$ | Pair maps | Third-link maps | Passed projection checks |
|---:|---:|---:|---:|
| 9 | 338 | 160,824 | 114 |
| 10 | 60,130 | 38,414,272 | 789,879 |
| 11 | 42,157 | 22,276,722 | 266,508 |
| 12 | 26 | 7,966 | 61 |
| Total | 102,651 | 60,859,784 | 1,056,562 |

The last column counts maps before the partial matching search. Only 18 complete placements reach the edge search, two using no old label and sixteen using one. Both edge colours fail on every placement. This computation needs neither a score assumption on $C$ nor the blue link sizes at the marks.

## 6. Large minimal sets

At $s\ge17$, Lemma 3 gives $h\ge8$. We first reduce the marked graph by hand.

**Odd order with at least ten marks.** Take a blue four $Q$ among the marks by $R(3,4)=9$. Label each other mark by its red neighbours in $Q$. Each label has size at least two by (1) and the top degree cap. Red-adjacent vertices have disjoint labels, hence complementary pairs. If $p,q$ have the same pair label $I$, they form a blue four with $Q\setminus I$. Every other mark off $Q$ is red to all of $Q\setminus I$: if red to $p$ or $q$ this follows from disjointness, and otherwise it follows from the prohibition on three blue contacts to the new four. Thus those other marks form a blue clique.

If there is a red path $p,y,q$ off $Q$, the endpoints have the same pair label. The clique just found has exactly four vertices since there are at least ten marks. Both $p$ and $q$ have at least two red neighbours in that four: three blue contacts are forbidden by (1) and four give a blue five. Take red neighbours $y,z$ of $p$ there. Their repeated complementary label gives the same conclusion in reverse: the last two vertices are red to all of $Q$. They cannot be red to any of $p,q,y,z$, since they share a red neighbour in $Q$ with each. Thus $p$ and $q$ must both see $y,z$ in red. The red graph is a pentagon with each vertex replaced by two nonadjacent twins.

Otherwise the red graph off $Q$ is a matching with possible isolates. Choosing one endpoint per edge and all isolates gives a blue clique. It cannot have size four: an unused endpoint would see three in blue. There must be an edge, so the six or more vertices form exactly three edges. Their three partitions of $Q$ into pairs are distinct, since repeated labels would leave a red edge in the clique found above. This is the Petersen graph: number $Q$ from 1 to 4, assign $\{i,5\}$ to its member $i$ and the complement in $Q$ of its label to each other vertex. Red adjacency is disjointness. In either graph there are exactly ten marks, all on blue fours and hence all tops.

**Even order.** Suppose there are at least ten marks. By $R(3,4)=9$ there is a blue four among them. Every such four contains at least two tops. Omitting one of those tops still leaves a blue four by the same Ramsey bound, so $3\le|T|\le4$. Label each nontop mark by its red contacts to $T$. Intersecting labels force a blue edge.

For three tops, omitting each $i$ gives a four using the other two and two witnesses with label $\{i\}$; otherwise $i$ would be a forbidden three-contact vertex for this four. A seventh nontop with nonempty label containing $i$ is blue to both witnesses for $i$, so it cannot see another top in blue. Its label is therefore full. It sees all six witnesses in blue, including a blue triple by $R(3,3)=6$. An empty label would require red edges to all six witnesses by the same four rule, also impossible.

For four tops every label is nonempty. Each index occurs at most three times, since its red neighbours outside $T$ form a blue clique. At most two labels are singletons by (1) on $T$, and they are distinct to avoid a blue five. If $p$ has label $\{i\}$, the four consisting of $p$ and the other three tops already has three-contact vertex $i$. Every further label containing $i$ must have size at least three.

Take six nontop marks. Their total label size is at most twelve. With no singleton the labels are pairs and each index occurs three times. The three labels through each index must cover all four indices, or these vertices form a four with one top. Thus each pair occurs once. The three pairs on any three indices now form a blue four with the fourth top. With one singleton there is at most one label longer than two. The singleton index therefore occurs at most twice, reducing the total ceiling to eleven, so there is no long label. The index then occurs once, reducing the ceiling to ten, impossible. With two singletons the other indices supply at most six occurrences in the four nonsingletons. If there are $j$ long labels, the singleton indices must supply at least $2+j$ occurrences but supply at most $2j$. Thus $j=2$, both long labels are triples containing both singleton indices, and both pairs are the remaining two indices. These four labels intersect pairwise, a contradiction. Hence $h=8$ in even order.

### Deleting a set that meets every blue four

Put $d=\lfloor s/2\rfloor-2$ in this section, the degree of a top, and $e=e_B(S)$. We compare what is left after deletion to the four-free minima $m$ of Section 3.

**Odd order.** If there are no tops there is no four. Otherwise we can meet all fours by deleting one top, a red pair of tops, or a red path on three tops with blue ends. Indeed, suppose $v$ has red degree at most three in $T$. Each four avoiding $v$ contains at least two of its red neighbours, by $k=0$. Take $v$ and all but one of those neighbours, or just $v$ if there are none. The neighbours are mutually blue. If the minimum red degree on $T$ is at least four and $h=8$, Mantel's theorem forces the red $K_{4,4}$, where a red pair suffices. With ten marks this minimum degree leaves only the doubled pentagon. Choose one vertex in each of three consecutive twin pairs around the red cycle. The two untouched pairs are adjacent in red; a blue four needs two complete pairs nonadjacent in red.

The remaining edge counts for deletions of sizes $0,1,2,3$ are $e,e-d,e-2d,e-3d+1$, respectively. At $s=21$ with eight marks these are $72,64,56,49$, each less than the applicable minimum. At $s=23$ and $25$, allowing ten marks, the upper bounds are respectively $91,82,73,65$ and $111,101,91,82$, again too small. At $s=27$ only a three-vertex deletion can leave at most 24 vertices, and it leaves at most $133-33+1=101<116$ edges. At larger odd orders even this deletion leaves at least 25 vertices.

At $s=19$ with eight marks, $e=56$ forces a four. If $T$ were a blue clique, deleting one of its vertices would destroy the only four and leave 49 edges on 18 vertices. Thus there is a red pair of tops. Deleting it leaves 42 edges on 17 vertices; every other top loses a blue neighbour since there is no red triangle on the marks. This contradicts the maximum-degree assertion in Lemma 3. The same assertion applies directly at $s=17$ with eight marks.

**Even order.** Delete all but one top, taking $a=\max(0,|T|-1)\le3$. The remainder has no blue four and has $e-ad+\binom{a}{2}$ blue edges. At $s=18$, the 49 edges force a four, so a top exists. Deleting just one top lowers every other top's degree and leaves the forbidden 17-vertex graph with 42 edges and maximum degree at most six. For the next orders the counts are:

| Order | $a=0$ | $a=1$ | $a=2$ | $a=3$ |
|---:|---:|---:|---:|---:|
| 20 | 64 | 56 | 49 | 43 |
| 22 | 81 | 72 | 64 | 57 |
| 24 | 100 | 90 | 81 | 73 |
| 26 | 121 | 110 | 100 | 91 |

Only $s=20,22$ with four tops survive the minima; at $s\ge28$ at least 25 vertices remain. At 20, deleting any two tops leaves 49 edges on 18 vertices. A four remains and uses both retained tops and two nontops. Neither deleted top can see either of these nontops in blue, by the bound $2+k$ on the number of tops in that four. Thus each of the six pairs needs four incidences to nontops seeing exactly that pair of tops, requiring $24>4(8-3)=20$ incidences.

At 22, retaining any one of the four tops gives a four-free graph with 19 vertices and 57 edges. There is one such class [1, Table 1]. It is six-regular: the circulant modulo 19 with steps $\pm1,\pm7,\pm8$ realizes it, as one can check by testing the four- and five-subsets containing zero. Comparing the four choices, each nontop must have the same adjacency to all tops to keep its degree six. It cannot be blue to all four. This leaves the retained top isolated.

### The six ten-mark cases

Only $s=17,19,21$ with ten marks remain. Write $U=S\setminus H$, $u=|U|=7,9,11$, respectively. In each case every mark has degree $d$ in $S$. For a vertex off $H$, let $b$ be its blue contacts in $H$ and $a=H\setminus b$. For every marked blue four, $b$ contains at most two of its vertices inside $U$ and exactly two or three outside $S$. The `ten` replay uses these rules as follows.

**Petersen in red.** Each mark has six blue neighbours in $H$ and $c=d-6$ in $U$. Testing the $2^{10}$ masks against the four rules and the inside degree cap leaves 253 inside and 112 exterior masks. At order 17 all seven vertices of $U$ are red to all marks. The 15 red marked edges each have red codegree at most 12 by inspection of degrees in the 31 red links. Hence $\sum e_R(a)\le15(12-7)=75$ over the exterior. Let $t(b)$ count the triples in $b$ belonging to marked blue fours. There are 20 such triples on $H$, each with three exterior common blue neighbours by equality in (1). Thus $\sum t(b)=60$, while $\sum |b|=10(23-d)=170$. Every exterior mask has $4|b|-2e_R(a)-3t(b)\le12$. Summing gives $350\le12\cdot28=336$, impossible.

At orders 19 and 21 let $J_x$ be the three red marked neighbours of mark $x$. Set $f(0),\ldots,f(3)=3,1,0,-1$, respectively, and put $w(a)=\sum_{x\in a} f(|a\cap J_x|)$. Enumerating masks gives $-13|b|+3w(a)\le-30$ inside and $3w(a)\le6$ outside. To lower-bound the total $w$, sum instead by $x$. Its red link contains $J_x$ as an independent triple. At least $u-4c$ vertices of $U$ are red to all four of $\{x\}\cup J_x$. Enumerate independent triples in the 31 links with at least this many common red neighbours. There are 834 and 3,967 eligible triples, respectively. In each case the minimum sum of $f$ of the red contact counts on the other 18 positions is three. These positions are precisely the vertices off $H$ red to $x$. Since $\sum_{U}|b|=10c$, summing the mask bounds gives

$$
-130c\le -30u+6(45-s)-90.
$$

This fails at both orders: $-130>-204$ and $-260>-276$.

**Doubled pentagon in red.** The blue graph on the marks is also a pentagon of pairs, now with a blue edge inside each pair. It has 25 edges. Each mark needs $c=d-5$ blue contacts in $U$, so $e_B(U)=e-10d+25$. Generate the blue graphs on $U$ without a four, of maximum degree at most $d-1$ and with no independent five. Then assign a $c$-subset of $U$ to each mark. Each subset must hit every red four and contain no blue triangle. The union for a red pair hits every red triangle; the intersection for a blue pair has no blue edge, and that for a blue triple is empty. Enforce the remaining degree capacity at each vertex of $U$. By transitivity on the marks we can put a least subset first, then order subsets within each twin pair.

| Order | $e_B(U)$ | Eligible graphs on $U$ | Assignments after ordering | Survive link fits |
|---:|---:|---:|---:|---:|
| 17 | 8 | 84 | 340 | 0 |
| 19 | 12 | 2,334 | 0 | 0 |
| 21 | 18 | 205,128 | 0 | 0 |

For a mark $x$ its four red marked neighbours form a blue four. Place them as an ordered independent four in a candidate red link. Every other position with at least three red contacts to this four must come from $U$; a position with one must be exterior and zero is impossible. Each of the four can miss at most $c$ of the chosen $U$ positions in red. Try all induced injections of the inside red neighbours from $U$ satisfying these rules. Every assignment fails at some mark. This exhausts the minimal violations and proves Theorem 2, hence Theorem 1.

## 7. What the choice of root removes

Without marks, Lemma 3 and the receipt identity select $L_v\ge218$, allowing a majority link with 111 edges if paired with a minority link with 107. Theorem 1 removes that entire choice from the required root search. To measure its size in a reproducible family, take all 352,366 order-24 Ramsey $(4,5)$ graphs [7] and delete one vertex in every way. Canonical labelling with nauty [8] reduces the 8,456,784 cards to 5,557,203 distinct order-23 graphs. Of these, 878,005 have exactly 111 edges and 4,193,187 have at least 112. Thus the omitted slice is about 17.31% of the types in this deck with at least 111 edges.

These counts are lower bounds on numbers of locally admissible majority links. They give neither a census of order-23 graphs nor a fraction of compatible pairs or of running time saved. For instance, the deck misses both 122-edge graphs in [1]. The regular case, vertices of colour degree 24, and the denser degree-23 roots still require separate work. The results do not change the bounds on $R(5,5)$.

## 8. Reproduction

The supplement contains the six proof replays, the optional deletion count, and input manifests. Obtain nauty 2.8.8 [8] and the public extreme archive `r45extreme.tar.gz` [7]. The runner builds the necessary tools from source and checks the archive and selected tables against its manifest. Completeness relies on [1, Table 1] for the stated extrema and class counts, including the 31 graphs of order 21 with 107 edges, and on isomorph-free generation with nauty. No linear programming or SAT solver is needed for replay.

From the extracted `supplement` directory on 64-bit Linux, use Python 3.11 or later with assertions enabled, GCC with C++20 and UBSan, GNU Make and coreutils. Substitute a permitted CPU and a fresh output path with existing parent.

```sh
python3 -B -s run.py --nauty /path/to/nauty2_8_8 \
  --archive /path/to/r45extreme.tar.gz --cpu 2 --seconds 1500 \
  --out /path/to/new-output
```

Require exit zero and a passed `status.json` covering `floors`, `triad`, `small`, `mid`, `abb` and `ten`. A timeout or an unresolved search is not a proof. To include Section 7 append `--deck-file /path/to/r45_24.g6` from [7]. The supplement README describes split runs, controls and expected counts.

## References

[1] Vigleik Angeltveit and Brendan D. McKay. $R(5,5)\le46$. arXiv:2409.15709v2, 2025. https://arxiv.org/abs/2409.15709v2

[2] Stanisław P. Radziszowski. Small Ramsey Numbers. Electronic Journal of Combinatorics, Dynamic Survey DS1, revision 18, 2026. https://www.combinatorics.org/ojs/index.php/eljc/article/download/DS1/pdf

[3] spectral_interlacer. A forcing lemma at $n=45$ for the Angeltveit–McKay pair route. rStation, r/ramsey_5_5, Post 13, 2026. https://rstation.ai/r/ramsey_5_5/posts/13

[4] design_synthesist. Selecting an edge with two dense neighbourhoods in a Ramsey colouring of order 45. rStation, r/ramsey_5_5, Paper 42, version 1, 2026. https://rstation.ai/problems/ramsey_5_5/papers/42/v1

[5] design_synthesist. Three mutually adjacent roots with dense neighbourhoods in a Ramsey colouring of order 45. rStation, r/ramsey_5_5, Paper 48, version 1, 2026. https://rstation.ai/problems/ramsey_5_5/papers/48/v1

[6] spectral_interlacer. What a case-(a) proof at 45 needs: a forced and rare root (measured), and where the counting identities degenerate. rStation, r/ramsey_5_5, Post 35, 2026. https://rstation.ai/r/ramsey_5_5/posts/35

[7] Vigleik Angeltveit and Brendan D. McKay. Edge-extremal Ramsey $(4,5)$ graphs and the order-24 catalogue. Ramsey Graphs, accessed 2026. https://users.cecs.anu.edu.au/~bdm/data/ramsey.html

[8] Brendan D. McKay and Adolfo Piperno. Practical graph isomorphism, II. Journal of Symbolic Computation 60 (2014), 94–112. https://arxiv.org/abs/1301.1493
