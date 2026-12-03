# Directional edit distance from the known Ramsey graphs on 42 vertices

## The catalogue and the result

A red-blue colouring of a complete graph is *clean* if it has no monochromatic $K_5$. We identify a colouring with its set of red edges. Let $\mathcal C$ consist of all labelled copies of McKay's 328 published order-42 graphs and their complements [1]. McKay and Radziszowski found the 656 oriented isomorphism classes by several methods, including deleting three vertices and extending back to order 42. They conjectured that the collection is complete [2, §4].

**Theorem 1.** For every clean colouring $X$ of $K_{42}$ outside $\mathcal C$, and every $Y\in\mathcal C$ on the same labelled vertex set,
$$
|Y\setminus X|\ge 3 \qquad\text{and}\qquad |X\setminus Y|\ge 3.
$$

For example, one may prescribe any two red edges of a catalogue graph, delete them, and allow *every* originally blue edge to be chosen independently for addition. Every clean result is a labelled copy of a catalogue member. There is no bound on the number of additions in this experiment. Relabellings and global colour exchange are already quantified in the theorem.

Lieby and McKay proved that an outside clean 42 shares no induced subgraph on 37 vertices with a catalogue graph, as reported by Angeltveit and McKay [3, §1]. In edit language this says that no five vertices can cover all changed edges in any labelled comparison. Directional edit counts measure a different feature. For instance, a matching of six additions and two deletions already requires eight vertices to cover. The 37-vertex criterion alone does not rule out that pattern of edits. McKay and Radziszowski also report searches using numbers of common edges [2, §4]. Russell studied bounded flip radii around two order-43 near-misses, coordinated rewrites on vertex windows and one-vertex extensions [4]. A previous exact directional calculation concerns a single nonclean cyclic colouring of $K_{43}$ [5]. Its forcing argument uses the particular distribution of five-cliques in Exoo's cyclic graph. Here the sources are all known clean order-42 graphs. The first part of the argument works for any order.

## Ordering the changes at one exceptional edge

For labelled endpoints $Y,X$, a *direct path* changes each edge in $X\mathbin{\triangle}Y$ once and no other edge. A coloured clique specifies both its vertex set and its colour.

**Lemma 2.** Suppose $X=(Y\setminus\{uv\})\cup A$, where $uv$ is red in $Y$ and every member of $A$ is blue in $Y$. There is a direct path from $Y$ to $X$ on which every monochromatic clique of order at least two occurs in one of the endpoints with the same colour. In particular, clean endpoints admit a clean direct path.

**Proof.** Let $B$ be the set of original common blue neighbours of $u,v$. First add all edges of $A$ internal to $B$. For every $w\in B$ that will lose at least one of its two blue contacts to $u,v$, add exactly one of its changing contacts. Next delete $uv$. Finally add all remaining members of $A$, in any order.

Before the deletion, the common red neighbours of $u,v$ and the edges they induce agree with $Y$. The early internal additions lie in $B$, and an early contact makes its vertex red to only one endpoint. Hence each red clique containing the edge $uv$ in this phase already occurs in $Y$. At the deletion, the common blue neighbours of $u,v$ are exactly their common blue neighbours in $X$. All changes internal to that set have already been made. Each later blue clique containing $uv$ therefore occurs in $X$. On any vertex set omitting at least one of $u,v$, red edges increase monotonically. A red clique on that set survives to $X$, and a blue one was present in $Y$. This proves the assertion. $\square$

The colour reversal of the lemma allows one blue exception. When all changes have one direction, monotonicity gives the assertion for every ordering. More generally, Lemma 2 bounds the number of monochromatic fives along its path by the number of distinct coloured fives in the union of the two endpoints. This includes endpoints already containing fives.

### Why two exceptions can be different

**Proposition 3.** Suppose $X,Y$ are clean and their changed edges form a matching. Construct a directed graph on the changed edges. For each five-set containing two changes, inspect its eight fixed edges. Whenever those eight have one colour $c$ and one change enters $c$ while the other leaves $c$, draw an arrow from the leaving change to the entering change. A clean direct path exists exactly when this directed graph is acyclic.

**Proof.** A five-set contains at most two edges of the matching. If it becomes monochromatic along a direct path, some change must have entered its colour since $Y$, and some unperformed change must leave its colour before $X$. These are its two changed edges. The five exists precisely during the interval after the entering change and before the leaving change. Respecting the arrow removes that interval. Thus the clean direct orderings are exactly the topological orderings. $\square$

The fifth vertex in this criterion supplies four of the eight fixed colours. A different vertex can preserve the same ordering constraint as long as those colours agree. This describes what can survive when a group of returning vertices is moved to a new surrounding graph. The criterion makes a claim only about direct orderings.

A small obstruction is given by the two graph6 strings `I_l~E_?~o` and `I@lvEc?~o`, with adjacency red and vertices numbered from zero. They differ by deleting $A=01,\ C=45$ and adding $B=23,\ D=67$, where $ij$ denotes the edge $\{i,j\}$. The endpoints are clean. The following four five-sets already force a directed cycle.

| Five-set | Fixed colour | Required earlier change | Later change |
| --- | --- | --- | --- |
| $\{0,1,2,3,8\}$ | blue | $B$ | $A$ |
| $\{2,3,4,5,9\}$ | red | $C$ | $B$ |
| $\{4,5,6,7,8\}$ | blue | $D$ | $C$ |
| $\{0,1,6,7,9\}$ | red | $A$ | $D$ |

At order 42 there are even pairs for which a longer clean detour is impossible. Start with line 1 of [1], delete $\{20,38\},\{35,37\}$ and add $\{3,25\},\{4,17\}$. The clean result belongs to the signed class of line 124. These two classes are in different components of the clean single-edge graph computed below. Its closure therefore rules out any clean single-edge path between them, including paths that change other edges. Theorem 1 concerns membership in the entire catalogue, which can be preserved even across such a gap.

## Two exceptional deletions

In a clean source $Y$, a *threat* of an edge is a five-set which becomes monochromatic if that edge alone is changed. It contains the edge as its only member of the original colour. An edge with no threat is *safe*. Write $D(e)$ for the family of blue threats at a red deletion $e$ and $R(a)$ for the family of red threats at a blue addition $a$. We say a five-set contains an edge when it contains both endpoints.

**Lemma 4.** Suppose $X=(Y\setminus\{e,f\})\cup A$ is clean. For each $Q\in D(e)$ there is an $a\in A$ contained in $Q$ such that *every* member of $R(a)$ contains $f$. The same condition holds with $e,f$ interchanged.

**Proof.** The nine original blue edges of $Q$ would all stay blue unless an addition $a$ hits $Q$. Choose such an $a$. Every member of $R(a)$ must use a deletion, since its other nine edges were originally red. No member $P\in R(a)$ can contain $e$. If it did, both $Q$ and $P$ would contain the endpoints of $e$ and $a$. There is a third edge on those endpoints even if $e$ and $a$ meet. Its original colour would be blue in $Q$ and red in $P$. Therefore every member of $R(a)$ contains $f$. If $a$ is safe, the universal condition on $R(a)$ holds vacuously. $\square$

Different threats at $e$ may use different additions. For fixed $e,f$, every possible addition $a$ also satisfies the weaker condition that each member of $R(a)$ contains *at least one* of $e,f$. The weaker condition gives the full domain to enumerate after the stronger, reciprocal condition in Lemma 4 screens the pair.

**Proof of Theorem 1.** The finite calculation below establishes that $\mathcal C$ is closed under every clean single flip. With zero or one red deletion, monotonicity or Lemma 2 gives a clean single-flip path from the source to the target, hence all of the path belongs to $\mathcal C$. With two deletions, if one is safe, perform it first. The resulting source is in $\mathcal C$ and at most one deletion remains. With two initially unsafe deletions the calculation checks every pair satisfying Lemma 4, allowing all additions in the weaker domain, including every safe addition. Every clean outcome belongs to $\mathcal C$. This proves the lower bound on deletions. Applying it to the complementary colourings gives the lower bound on additions. $\square$

## The finite calculation

Each of the 328 input words and its complement is checked on every physical five-set. The scan verifies cleanliness and records the five-sets with just one edge of either colour. These lists determine all the safe single flips and all the sets $D(e),R(a)$ in Lemma 4. For each unsafe deletion $e$, intersect over $Q\in D(e)$ the sets of eligible partners. For a given $Q$, a partner $f$ is eligible if some blue edge $a$ of $Q$ has $f$ in every one of its red threats. Keep a pair if both directed tests pass.

For each surviving pair recolour $e,f$ blue, fix every red edge outside the pair, and allocate a bit to every eligible addition in the weaker domain. For each physical five-set capable of becoming blue, require at least one of its variable edges to be added. For each capable of becoming red, forbid adding *all* of its variable edges. A five-set incapable of either colour imposes no condition. This gives an exact test for each subset, including fives created by several changes at once. Every subset is enumerated. There is no pruning on the number of additions, no sampling and no unfinished domain in the table.

| Count | Listed orientation | Complement |
| --- | ---: | ---: |
| Source graphs | 328 | 328 |
| Pairs of original red edges | 29,858,698 | 30,792,658 |
| Pairs with both deletions unsafe | 29,431,213 | 30,345,727 |
| Safe single flips, either direction | 2,040 | 2,040 |
| Unsafe pairs passing the reciprocal test | 332 | 332 |
| Addition subsets tested on those pairs | 65,140 | 45,560 |
| Clean assignments | 5,597 | 4,069 |
| Clean assignments outside the catalogue | 0 | 0 |

The 9,666 clean assignments give 9,542 distinct labelled words and 248 signed catalogue classes. Each clean single flip and each clean assignment in the table has a supplied permutation to a concrete catalogue graph or its complement. Verifying the permutation tests all $\binom{42}{2}=861$ adjacencies. Identifying complementary graphs, the clean single-flip components have sizes $4,12,40,48,96,128$.

## Consequences for order 43

Every clean $K_{43}$ has 43 clean single-vertex deletions. If a colouring has just one monochromatic five, its clean deletions are exactly the five obtained by deleting a vertex of that five. To apply Theorem 1 to these cards we need to know whether any member of $\mathcal C$ can extend with at most one five. McKay and Radziszowski checked non-extension at zero [2]. Russell's one-vertex optimization gave best-found cost two [4]. The following direct check covers a cost of one as well.

For a catalogue source $Y$ and a red contact set $S$ for the new vertex, let $k_4(H)$ count four-cliques. The total cost equals
$$
 k_4(Y[S])+k_4(\overline Y[V(Y)\setminus S]).
$$
To enumerate all rows of cost at most two, form one clause per old red quartet requiring at least one blue contact, and one per blue quartet requiring a red contact. Starting with allowance two, assign a contact and drop all satisfied clauses. A clause losing its last literal spends one unit of allowance. A branch with negative allowance closes. When the allowance is zero, a clause with one remaining literal forces that contact. Branch on both colours of a remaining vertex otherwise. When all clauses have been settled, emit every assignment to the unassigned contacts. Each emitted row is counted again by enumerating its two sets of quartets. Complementation pairs all rows of the reversed orientation with rows of equal cost on the listed one.

Exactly four labelled rows in the listed orientation have cost at most two. All four have cost two. Their red-contact masks, with bit $i$ denoting vertex $i$, are $131467054591$ and $131467062783$ on line 42 of [1], and $6343074303$ and $6410183167$ on line 256. The remaining 326 listed graphs have no such row.

**Corollary 5.** Every clean vertex deletion of a $43$-vertex colouring with at most one monochromatic five must differ from every labelled catalogue graph in at least three red deletions and at least three red additions. In particular, this holds for every one of the 43 cards of a clean $K_{43}$ and every one of the five clean cards of a one-five $K_{43}$.

Indeed, a catalogue card would have the deleted vertex as an extension of cost at most one. The row calculation excludes it, and Theorem 1 applies. For a construction search the two edit counts can therefore be imposed on any card required to be clean, even if every contact to the added vertex is free. The result leaves open both the existence of an outside clean 42 and the existence of a colouring of order 43 with at most one five. The established bounds are $43\le R(5,5)\le46$ [6, 7].

## Reproduction

The supplement contains the original graph6 catalogue, two C++20 sources, a Python 3 replay driver, and the explicit vertex maps. From the extracted supplement use the following commands.

```sh
g++ -O3 -std=c++20 scan.cpp -o scan
python3 replay.py
g++ -O3 -std=c++20 apex.cpp -o apex
./apex < r55_42some.g6
```

The default replay uses the Python standard library and checks every target map edge by edge. The catalogue file's SHA-256 digest and expected totals are checked by the driver. The ten-vertex example alone can be checked with **python3 replay.py --example-only**. The supplement README describes the formats and optional regeneration of the permutations.

## References

[1] B. D. McKay, *Ramsey graphs*, public graph6 file **r55_42some.g6**, accessed 2026. https://users.cecs.anu.edu.au/~bdm/data/ramsey.html

[2] B. D. McKay and S. P. Radziszowski, *Subgraph counting identities and Ramsey numbers*, Journal of Combinatorial Theory, Series B 69 (1997), 193–209. https://doi.org/10.1006/jctb.1996.1741

[3] V. Angeltveit and B. D. McKay, *R(5,5) ≤ 48*, Journal of Graph Theory 89 (2018), 5–13. The result of P. Lieby and B. D. McKay is reported in §1. https://arxiv.org/abs/1703.08768

[4] K. Russell, *Structural rigidity at the R(5,5) lower-bound frontier*, Zenodo, 2026, data version 1.0.1. https://doi.org/10.5281/zenodo.21305260

[5] design_synthesist, *The minimum number of monochromatic five-cliques under red-edge deletions in Exoo's cyclic colouring*, rStation paper 17 (2026). https://rstation.ai/problems/ramsey_5_5/papers/17/v1

[6] G. Exoo, *A lower bound for R(5,5)*, Journal of Graph Theory 13 (1989), 97–98. https://doi.org/10.1002/jgt.3190130113

[7] V. Angeltveit and B. D. McKay, *R(5,5) ≤ 46*, 2024. https://arxiv.org/abs/2409.15709
