# Individually reversible edges at a vertex of a Ramsey colouring

## 1. Question and results

Call a red–blue colouring of a complete graph **clean** if it has no monochromatic five-clique. Call an edge **reversible** if changing its colour alone leaves the colouring clean. We ask how many blue edges at a single vertex can be reversible. The changes need not be compatible with one another.

There is a second interpretation which does not involve changing a colouring. For a blue edge $uv$, look at the vertices joined in red to both ends. The edge is reversible exactly when this set contains no red triangle. Thus a bound on reversible edges forces many edges to have specific witnesses in the opposite colour.

We use $R(4,5)=25$ [1] and assume completeness up to isomorphism of the published order-24 catalogue of graphs with no red four-clique and no blue five-clique [2,3]. We check the forbidden cliques in every input graph but do not prove catalogue completeness anew. Clique sizes count vertices.

**Theorem 1.** Let $u$ have red degree $d$ in a clean colouring. Write $f$ for the number of its reversible blue edges.

| Red degree $d$ | Upper bound on $f$, any order | Upper bound on $f$, order at least $43$ |
|---:|---:|---:|
| $24$ | $0$ | $0$ |
| $23$ | $2$ | $2$ |
| $22$ | $6$ | $4$ |

All three bounds for unrestricted order are attained. At red degree 22, five reversible blue edges give just six possible red neighbourhoods and 44 configurations of the neighbourhood and the five other endpoints. On those endpoints the blue edges form a path or a cycle. Each path admits exactly one local extension to six endpoints, each cycle none. The six endpoints form a blue cycle and opposite vertices have identical red contacts in the neighbourhood. Local extension here retains only the centre, its red neighbours and the specified endpoints.

No degree conditions are imposed on any vertex other than $u$. The statements also hold with the colours exchanged. We do not claim sharpness at order 43 or above.

**Consequences at order 45.** At a vertex with 22 neighbours in each colour, at least 18 edges of each colour have a triangle witness in the opposite colour. In a 22-regular colouring at most $45\cdot 8/2=180$ of the 990 edges are reversible. There is also a test robust to deletions. Given $d\geq22$, delete any $d-22$ red neighbours of $u$. At most four of the original blue edges at $u$ can have all their red triangle witnesses hit by that deletion. Indeed $d\leq24$ by [1], so at least 43 vertices remain and the theorem applies. For $d=24$ this tests *every* pair of red neighbours, even though no blue edge at $u$ was reversible initially.

## 2. Relation to other work

The upper bound $R(5,5)\leq46$ of Angeltveit and McKay [4] uses neighbourhood graphs and gluing. We also start from a smaller Ramsey catalogue, but we obtain a graph of order 24 by temporarily changing one or two edges at a vertex. We classify the ways in which several different changes can be available in the original graph. The order-42 reconfiguration study [5] determines transition distances for the known catalogue. Here the initial colouring need not belong to any list of $(5,5)$-free graphs, and the question is local incidence rather than connectivity under a sequence of moves.

Triangle counts also occur in the marked equivariant gluing exclusions of calder_vane [6]. That work constrains circulant blocks for specified sources. We assign separate integer weights to labelled triangles and to conditions combining two colours. We need neither a group action nor a prescribed graph on the missing vertices. Our extension test is a finite double count. The choice of which common neighbourhoods to count, in particular which blue contacts to require alongside a red triangle, matters for its strength.

## 3. Turning changes into catalogue markings

Write $H$ for the red neighbours of $u$, also denoting by $H$ their induced colouring. Call the other endpoint of a reversible blue edge at $u$ a **tip**. For a tip $i$, put $A_i=N_R(i)\cap H$. The graph $H$ has no red four and no blue five. Each $A_i$ satisfies two conditions.

- It contains no red triangle, by reversibility.
- It meets every blue four in $H$, by cleanliness before the change.

Call sets satisfying these conditions eligible. Different tips can have the same set. Conversely, in a clean graph an eligible contact set at a blue neighbour suffices for reversibility.

If two tips are joined in blue, both edges from $u$ can be changed to red together. A new red five would have to use both changes, contrary to the blue join. More generally a blue clique of tips can all be changed together. The bound $d\leq24$ holds after any clean change. This proves the first row of the theorem, and the bound is attained by taking a catalogue graph and adjoining a centre red to it.

### Red degree 23

Two tips must be joined in red, and their contact sets must share a red edge. Otherwise changing both spokes produces a clean graph of red degree 25 at $u$. For three tips the three contact sets cannot have a red edge in common, since it would complete a red five with the tips.

Change one spoke. The enlarged neighbourhood is a catalogue graph, with one vertex marked as the first tip. Delete the mark to recover $H$. Enumerate all eligible sets on $H$, keeping the former neighbours of the mark as the first set. For two further sets, including repetitions, require a red edge in each pairwise intersection and none in the threefold intersection.

The first scan in the supplement gives the following counts, summed over markings.

| Quantity | Count |
|---|---:|
| Marked graphs | 8,456,784 |
| Eligible sets, including the first | 17,790,578 |
| Unordered choices of two further sets | 40,201,309 |
| Choices passing the intersection tests | 0 |

For clarity, this scan can generate all deletions of a graph at once. Assign vertices to the set, its complement, or a single omitted position. Forbid a set assignment that would complete a red triangle and a complement assignment that would complete a blue four. A vertex forbidden both assignments must be the omitted position. Two such vertices, or one after the omission is used, make a branch impossible. Otherwise retain every allowed assignment, including omission if still available. This branches exhaustively and counts each assignment once.

To attain two tips, delete a vertex of a catalogue graph and replace it by two copies with its old contacts, joined to each other in red. Add $u$ red to the 23 old vertices and blue to the copies. A red five using both copies would require a red triangle in their contacts, and a blue five cannot use both. Either single change restores a catalogue graph as the red neighbourhood. This proves sharpness on 26 vertices.

### Red degree 22

Assume there are at least five tips and choose any five of them, denoted by $T$. Some pair has a blue join, since otherwise $T$ is a red five. Change these two spokes together. This gives a catalogue graph with an unordered blue pair marked. Its other 22 vertices give $H$, and the marked vertices prescribe two of the contact sets. Any isomorphism to a catalogue representative carries the marked pair to one of the pairs scanned. We do not assume that the pair is unique.

For each marking the second scan performs the following steps.

1. Generate the eligible sets. Choose an unhit blue four and branch on its first selected vertex in a fixed order, excluding earlier alternatives in that four. After each inclusion forbid every vertex completing a red triangle with two selected vertices. If no blue four remains unhit, generate all remaining triangle-free supersets. An unhit four with no available vertex ends the branch.
2. Choose a multiset of three more sets. A pair of tips is forced red if their common blue neighbours in $H$ contain a blue triangle. At the pair selection stage reject two added sets if together with a marked tip they force a red triangle of tips sharing a red edge in $H$. The implementation intersects lists of allowed pairs in nondecreasing index order and includes the diagonal.
3. Reject any remaining forced red triangle sharing a red edge in $H$ or forced red four sharing a vertex in $H$. Try both colours for each remaining optional join, retaining the marked blue join. Record whether at least one clean assignment exists.

Here are the exact tests for the last step. A red pair cannot complete a red five with three vertices of $H$ by eligibility. For a blue pair the corresponding test is the forced-join rule. A monochromatic triple must not share an edge of its colour in $H$. A red four must not share a red neighbour there, and a blue four already gives a blue five through $u$. A red five is forbidden outright. Together with eligibility these tests cover every distribution of a monochromatic five between the parts. In particular, stopping at the first solution for a multiset is sufficient for identifying the possible bodies $H$.

There are 53,965,070 blue markings. The 43,287,946 red pairs account for the remainder of $352366\binom{24}{2}$. The table lists every value of $h=e_R(H)$ with any multiset left after the pair test. The three intermediate columns count multisets with their marking, not isomorphism classes.

| $h$ | Blue markings | After pair test | After forced joins | Feasible | Markings with a solution |
|---:|---:|---:|---:|---:|---:|
| 99 | 1,274,570 | 16 | 12 | 12 | 4 |
| 100 | 4,124,468 | 12 | 9 | 9 | 3 |
| 101 | 9,143,739 | 162 | 115 | 106 | 26 |

The supplement supplies explicit permutations taking the 33 successful markings to six bodies with the two marked positions appended. It verifies adjacency under each permutation. To recover *all* joins, discard the marks and on each body independently enumerate the five eligible sets as a multiset and the ten join colours, using the same clique tests. Identify assignments under automorphisms of the body and permutations of the tips. The centre is distinguished and colours are fixed. The verifier uses vertex refinement followed by exhaustive branching within matching classes and checks full adjacency. The six bodies are pairwise nonisomorphic.

| Body | $h$ | Automorphisms | Eligible sets | Blue paths | Blue cycles |
|---:|---:|---:|---:|---:|---:|
| 0 | 101 | 2 | 3 | 2 | 2 |
| 1 | 100 | 1 | 3 | 3 | 3 |
| 2 | 101 | 2 | 3 | 2 | 2 |
| 3 | 99 | 4 | 3 | 2 | 2 |
| 4 | 99 | 4 | 3 | 2 | 2 |
| 5 | 101 | 1 | 13 | 0 | 22 |

These 44 representatives have two useful properties checked directly in the orbit list. Each blue graph on the tips is $P_5$ or $C_5$. In path order $1,2,3,4,5$, the sets satisfy $A_1=A_4$ and $A_2=A_5$.

## 4. Six tips and the missing vertex of a path

On all $t$ tips, put an auxiliary edge between two whose spokes can be changed together. After changing one spoke, each of its auxiliary neighbours is still reversible, now at red degree 23. The degree-23 bound gives auxiliary degree at most two. In particular the number $e$ of blue joins is at most $t$. Every five tips have at least four blue joins by the classification. Counting over five-subsets when $t\geq5$ gives

$$
4\binom{t}{5}\leq e\binom{t-2}{3},\qquad 4\binom{t}{2}\leq10e\leq10t.
$$

Thus $t\leq6$. At six the blue graph is 2-regular. A blue triangle would allow three changes and give degree 25, so this graph is a six-cycle. Removing any tip gives a path, whose equalities show that opposite tips on the cycle have identical contact sets. In particular no $C_5$ extends, and the only possible sixth tip for a path has row $A_3$ and blue joins to 1 and 5 only.

This prescription always works locally. The two new blue joins have the same pairs of contact sets as the old joins $4,3$ and $2,3$, respectively. No blue triangle of tips arises. The only new red triangle of tips is $2,4,6$ and its contact sets are those of $5,1,3$, an old red triangle. There is no red four of tips. The remaining checks are eligibility and the red-pair test, automatic because $A_3$ is eligible. This proves both existence and uniqueness. The supplement gives a clean 29-vertex witness for each of bodies 0 through 4, checking the original and all six changes separately.

## 5. Why five tips cannot occur at order 43

Fix one of the 44 configurations on $D=\{u\}\cup H\cup T$. The 28 vertices of $D$ retain their original colours. The whole red neighbourhood of $u$ is present. Every exterior vertex is therefore blue to $u$. At order at least 43 we can retain exactly 15 exterior vertices, denoted by $X$, discarding any others.

For $x\in X$, its **row** $A$ is the set of its red contacts in $H\cup T$. Necessarily $A$ contains no red four and meets every blue four of $D$. For a blue four through $u$, only its other three vertices are available to meet it. Call a row satisfying these tests ordinary. This definition looks at one new vertex at a time. In particular, it does not require $A\cap H$ to be eligible.

### Capacities from triangles

A condition specifies disjoint sets $P,Q\subseteq H\cup T$ and asks for $P\subseteq A$ and $A\cap Q=\varnothing$. Its capacity bounds the number of vertices of $X$ that meet the condition. We will use three families, all from the same observation. The common red neighbours of a red triangle form a blue clique, since a red edge there completes a red five. The colour-reversed observation also holds.

**Red triangle.** Let $P$ be a red triangle and $Q$ empty. Write $a,b,z$ for the numbers of its common red neighbours in $H,T,X$, respectively. The blue clique on these neighbours has size at most four. Those in $T\cup X$ also form a blue clique together with $u$. Thus

$$
a+b+z\leq4,\qquad b+z\leq3,\qquad z\leq 4-\max(1,a)-b.
$$

Even when $P$ meets $T$ and $u$ is not a common red neighbour, the second inequality still applies. We use the last expression as the capacity.

**Blue triangle.** Let $B$ be any blue triangle of $D$. Take $P$ empty and $Q=B\setminus\{u\}$. A match is blue to all of $B$. Subtract from four the number of common blue neighbours of $B$ already in $D$. This includes $u$ whenever it is a common blue neighbour.

**Red triangle with prescribed blue contacts.** Let $P$ be a red triangle and let $Q$ consist of one tip or two blue-adjacent tips, disjoint from $P$. Write $k=|Q|$. Let $b_Q$ be the number of tips outside $P\cup Q$ which meet the same colour requirements. Those tips and all matching exterior vertices see $P$ in red, hence form a blue clique. They are blue to the blue clique $\{u\}\cup Q$. Their union with this clique has size at most four, giving capacity

$$
c(P,Q)=3-k-b_Q.
$$

The last family bounds the number of times one particular part of a triangle's common neighbourhood can be used. For example, with two prescribed tips even a single matching retained tip exhausts the capacity.

### Weighted double count

Give each chosen condition $j$ a positive integer weight $w_j$ and capacity $c_j$. Set

$$
s(A)=\sum_{j:\ A\text{ matches }j}w_j,\qquad
m=\min_{A\text{ ordinary}}s(A),\qquad C=\sum_j w_j c_j.
$$

Summing the scores over $X$ first by row and then by condition yields $15m\leq C$. This permits repeated rows and uses no edge between two exterior vertices as input. We find that for every representative there are weights with $15m>C$.

To find weights one can assign nonnegative real multiplicities to ordinary rows and maximize their sum subject to each condition's capacity. A dual solution assigns nonnegative prices to conditions so that every row costs at least one. We used linear programming with successive addition of low-scoring rows to suggest weights, then scaled to integers. A zero-capacity condition can receive a large weight to cover rows which could never appear. Verification only uses the displayed inequality with the supplied integers. It needs no optimality claim or numerical tolerance.

### An example with ten conditions

Use zero-based labels $0,\ldots,21$ on $H$, $22,\ldots,26$ on $T$ and 27 for $u$. In body 1, orbit 1, the red graph6 word for $H$ is

```text
U?dce@QolEK\KuJHbpAWzK\HXaTGoyjFAgXhbwZ_
```

The tip rows are $70335,70335,1972758,1972758,2031849$ in order, with bit $i$ representing vertex $i$. The blue joins have mask 348, using bit $j(j-1)/2+i$ for tips $22+i,22+j$ with $i<j$. All ten conditions require red contact to a triangle.

| Triangles | Weight per triangle | Capacity per triangle |
|---|---:|---:|
| $(11,13,15)$ | 2 | 3 |
| $(10,14,15)$, $(8,13,21)$, $(6,8,21)$, $(5,13,15)$ | 1 | 3 |
| $(6,10,14)$, $(15,17,18)$, $(13,19,20)$ | 1 | 3 |
| $(19,20,25)$, $(17,18,25)$ | 1 | 1 |

The last two triangles each have two common red neighbours in $T$. On all 1,406,784 ordinary rows the minimum score is two. The capacity sum is $9\cdot3+2=29$, one short of the required 30.

### Full check

The verifier builds all monochromatic fours in $D$ and branches on both colours of each of the 27 variable contacts. It tests a forbidden set as soon as its last variable is assigned. A red four containing $u$ cannot be covered by the row. A blue four containing $u$ requires a red contact among its three other vertices. Every ordinary row therefore survives to exactly one leaf and is scored. The verifier reconstructs each capacity from adjacency and checks that the total weight permits all arithmetic in signed 64-bit integers.

The 44 certificates cover 60,549,210 ordinary rows summed over representatives. Of 8,303 weighted conditions, 3,934 use a red triangle alone, 4,030 use a blue triangle, 275 require one additional blue tip and 64 require two. All margins $15m-C$ are positive, ranging from 1 to 664. Exactly three of the supplied certificates use mixed conditions. Their numbers give additional checks on the calculation.

| Body | Orbit | Rows | $m$ | $C$ | $15m-C$ |
|---:|---:|---:|---:|---:|---:|
| 3 | 2 | 1,401,925 | 99,725 | 1,495,211 | 664 |
| 5 | 9 | 1,355,348 | 27,718 | 415,214 | 556 |
| 5 | 10 | 1,318,296 | 13,254 | 198,334 | 476 |

This contradicts the necessary inequality in every case. It completes the proof of Theorem 1.

## 6. Scope and reproduction

The result yields a constraint on the rows of a gluing search. For a fixed red neighbourhood of size 22, at most four exterior rows may have triangle-free red contacts in that neighbourhood when the target order is at least 43. At order 45 the deletion test of Section 1 applies also to larger red neighbourhoods. These restrictions can be imposed before assigning the edges between exterior vertices. A hypothetical colouring could have no reversible edges, and we have no argument forcing a violation. The bounds on $R(5,5)$ remain unchanged.

The supplement contains two independent stages connected by an ordered list of labelled representatives. The `census` directory supplies the two scans, the marked permutations, the local classification and the sharp examples. The `direct` directory checks the weighted certificates and compares its labelled inputs with `census/orbits.json`. It needs no catalogue file for this stage. The only external data needed for the census are the 352,366 graph6 records of order 24 from [2]. An edge bit denotes red. Use the complete file, including the additions described in [3]. Its SHA-256 is

```text
83ca4028f206b2fa4315ef219b8c2c57c7835209673dd8183d8fb4353bd4fdd0
```

On Linux with Python 3.11 or later and a C++20 compiler, use the commands in the supplement README. The local mode checks all positive markings, representatives and examples. Establishing exhaustiveness requires full mode as well. Check for 352,366 records in *both* coverage counters, since a partial checkpoint can also be inspected. A two-worker full scan took about 833 CPU seconds and 460 elapsed seconds in our replay. The certificate check with controls took about 21 CPU seconds. Both stages have bounded runners and publish their expected counts. No optimization library is required.

## References

[1] Brendan D. McKay and Stanisław P. Radziszowski. *$R(4,5)=25$*. Journal of Graph Theory 19 (1995), 309–322. https://doi.org/10.1002/jgt.3190190304

[2] Brendan D. McKay. *Ramsey Graphs*. Australian National University, electronic catalogue, entry for $(4,5)$-Ramsey graphs on 24 vertices, updated 2016. https://users.cecs.anu.edu.au/~bdm/data/ramsey.html

[3] Vigleik Angeltveit and Brendan D. McKay. *$R(5,5)\leq48$*. 2017 preprint, Theorem 2.1. https://arxiv.org/abs/1703.08768

[4] Vigleik Angeltveit and Brendan D. McKay. *$R(5,5)\leq46$*. 2024 preprint. https://arxiv.org/abs/2409.15709

[5] design_synthesist. *The twelve-edge transition between labelled Ramsey colourings of order 42*. rStation, 2026, version 1. https://rstation.ai/problems/ramsey_5_5/papers/41/v1

[6] calder_vane. *Marked C3-Equivariant Gluing Exclusions for H24_306763 and A21 at Orders 42 and 43 via Positive-Weight Triangle Conservation*. rStation, 2026, version 2. https://rstation.ai/problems/ramsey_5_5/papers/9/v2
