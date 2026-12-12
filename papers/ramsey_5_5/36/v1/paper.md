# Seidel switching and vertex replacement in the two Russell colourings of K43

A monochromatic five is a set of five vertices whose ten edges have the same colour. Write $m(G)$ for the number of such sets in a red-blue colouring. The ordinary Ramsey number satisfies $43\le R(5,5)\le46$ [1,2]. The two colourings in Russell's deposited pair on 43 vertices each attain $m=2$ [3]. We ask whether a simultaneous change across an entire cut, possibly combined with replacing the edges at one vertex, can leave this pair at a cost of at most two fives.

Write $A,B$ for the first and second graph6 words of the pair in the supplement. Labels start at zero and graph edges are red. A Seidel switch at $S$ reverses the colour on every edge with exactly one endpoint in $S$. Complementary choices of $S$ give the same colouring. A switch is nontrivial if its two parts are nonempty.

**Theorem 1.** Among nontrivial switches of $A$ the minimum of $m$ is 188, attained only at the singleton cuts 28 and 29 up to complementation. Among nontrivial switches of $B$ the minimum is 187, attained only at the singleton cuts 22 and 24.

**Theorem 2.** Choose either $A$ or $B$, delete any one vertex, switch an arbitrary cut on the remaining 42 vertices, and return the deleted vertex with arbitrary incident colours. For every choice of source and deleted vertex the minimum is two. In a result with two fives the switch on the retained vertices is trivial. The full colouring is the original source or differs from it on one of the following edges. A changed edge requires choosing one of its endpoints as the returned vertex.

| Source | Possible single-edge changes |
| --- | --- |
| $A$ | $\{0,28\}$ or $\{29,38\}$ |
| $B$ | $\{0,28\}$ or $\{15,39\}$ |

**Corollary 3.** On a fixed set of 43 labels, form the graph of colourings with $m\le2$. Two different colourings are adjacent when one can be obtained from the other by the operation in Theorem 2. The component containing $A$ and $B$ is an 86-cycle. In particular, a sequence of these moves starting at either source must pass through a colouring with at least three fives before it can reach a colouring with at most one.

Russell's deposit studies bounded edge changes and specified sets of variable edges around these sources [3]. The red-edge deletion classification for Exoo's circulant identifies the two source classes and 86 labelled attaining intervals in cyclic coordinates [4]. A separate general switching theorem excludes a clean 43 in the switching closure of claw-free graphs [5]. Here the move allows up to 462 edges of an unrestricted cut to change together, or a cut on 42 vertices together with an arbitrary returning row. The contribution to the description of the 86 colourings is the exhaustive determination of their neighbours under this larger operation.

## Triangle parity and switching

Encode blue by 0 and red by 1. Let $a_{ij}$ be the original edge bit. Assign a switch bit $s_i$ to each vertex. The resulting bit is $a_{ij}\mathbin{\oplus}s_i\mathbin{\oplus}s_j$. Hence the parity $a_{ij}\oplus a_{jk}\oplus a_{ki}$ of a triangle is invariant. A five-set $Q$ can become monochromatic exactly when the six triangles of $Q$ through its first vertex $r$ have a common parity $c$. Indeed, fixing $s_r=0$ forces $s_i=a_{ri}\oplus c$ for the other vertices. The six parity equations then make every remaining edge colour $c$. There are exactly two assignments on $Q$, obtained from one another by complementing every bit.

There is a useful second expression for the number of fives incident to a specified vertex $r$. Switch the original red neighbours of $r$ to make every edge at $r$ blue, then remove $r$ to form its descendant $H_r$. In a further switch fix the bit of $r$ to zero and write $x_i$ for each remaining vertex bit. The final spoke $ri$ now has colour $x_i$. Four spokes of colour $c$ meet four vertices with the same switch bit, so all six edges between them retain their colours from $H_r$. The number of fives through $r$ is exactly the number of red quartets of $H_r$ entirely on the ones of $x$, plus the number of blue quartets entirely on its zeros. Each row $x$ determines the entire switch relative to the original graph. On the remaining vertices its cut vector is $x$ XOR the original red-neighbour vector of $r$; complementing the cut, if needed, puts it in the chosen gauge.

A switch with at most $t$ fives has some vertex in any prescribed set of $5t+1$ vertices that belongs to no five. Enumerating the zero-cost rows at those roots therefore covers every admissible cut. Zero-cost rows at different roots need not correspond to the same cut. We take their union and evaluate the full graph for each cut. For allowance one, four vertices with mixed triangle parities already suffice, since a monochromatic five cannot contain all four.

## Nontrivial cuts on all 43 vertices

We tested the triangle parity condition on all 962,598 five-sets and checked all ten edge equations of each compatible set. This gives 30,372 switchable sets in $A$ and 30,305 in $B$. A separate count enumerated monochromatic quartets in normalized descendants, requiring the four labels to exceed the first vertex label of the five. In both constructions a physical five-set counts once.

Fix the bit of vertex 0 to zero and exclude the all-zero assignment. This leaves $2^{42}-1$ nontrivial cuts per source. At any partial assignment charge the fully determined five-sets at their exact cost. For a given unassigned vertex, collect the compatible patterns whose only remaining bit is that vertex. Add the smaller of the costs for its two values. For a given unordered pair, do the same for patterns with exactly those two bits left, taking the smallest of the four costs. All the groups count disjoint physical five-sets, and each minimum is a lower bound for any completion. Omitting sets with three or more unassigned bits preserves the bound.

Singleton witnesses give thresholds of 188 and 187. A branch closes when the lower bound strictly exceeds the threshold. Equality remains searchable. The 16 assignments of the next four bits partition the entire search for each source. Ordering the remaining bits by switchable-five incidence visited 3,031,260 and 2,894,316 nodes respectively, with all 32 branches complete. A replay in natural label order gave the same masks and scores. The four witnesses gave the following counts by a literal scan of all five-sets and a separate clique enumeration.

| Source | Singleton labels attaining the minimum | Red fives at either label | Blue fives at either label |
| --- | --- | ---: | ---: |
| $A$ | 28, 29 | 96 | 92 |
| $B$ | 22, 24 | 101 | 86 |

## Returning one vertex

It suffices to find all switches of each retained 42 for which $m\le2$, since every five in the retained colouring persists when the last vertex returns. Eleven roots suffice by the covering argument. For each root, enumerate every bit vector that avoids paying for any monochromatic quartet of its 41-vertex descendant. Lift each row to a cut on 42 and recount the entire switched colouring. For a retained colouring with $b$ fives, the returning row must pay for at most $2-b$ monochromatic quartets in that colouring. Its edges are completely free. These last rows are ordinary apex rows, with no further switching restriction.

For completeness, both row enumerations admit the same elementary branch bound. Each old monochromatic quartet contributes one new five exactly when all four of its row bits equal its colour. For an initial segment of assigned bits, charge each fully assigned matching quartet once. Group the quartets still capable of matching and having exactly one unassigned bit by that bit. The lesser of the two possible costs in each group is unavoidable. The sum gives a lower bound because the groups are disjoint. Branch on both bit values whenever this bound is within the allowance. At a leaf the count is exact. Recount the physical five-sets in each surviving full word.

For all 86 deletions the empty cut was the only cut of the retained graph with at most two fives. The table counts labelled choices, with the omitted vertex specifying the row.

| Source | Clean deletions | Deletions leaving one five | Deletions leaving two fives | Rows attaining two on 43 |
| --- | ---: | ---: | ---: | ---: |
| $A$ | 4 | 2 | 37 | 47 |
| $B$ | 4 | 2 | 37 | 47 |

No returned row produced fewer than two fives. The 47 rows for each source consist of the 43 original restorations and four changed rows. Each edge in Theorem 2 occurs twice, once from each endpoint. There are four distinct full labelled words across the two sources. Changing $\{0,28\}$ exchanges $A$ and $B$ in their stored labels. The other two changed words have colour-preserving isomorphisms to the opposite sources. Comparing the sets of admissible cuts using two disjoint choices of eleven roots and checking all 86 original restorations verified the enumeration. A separate allowance-one calculation checked all 86 cut exclusions or exhaustion claims and the 12 residual returning-row exclusions with DRAT certificates.

## The labelled component

Here is a direct way to check the component from the two source words and the two-edge menus in Theorem 2. Let $p$ be the permutation in the following cycle notation.

~~~text
(0 19 16 36 8 11 9 14 3 23 4 42 5 21 2 17 6 13 7 38 15 20
 1 24 29 39 10 30 33 27 32 37 40 41 34 18 26 35 28 12 22 31 25)
~~~

For a colouring $G$, write $pG$ for its relabelling, so $(pG)_{p(i),p(j)}=G_{ij}$. Put $e=\{0,28\}$ and $f=\{15,39\}$. Comparing the source words on all 903 pairs gives $B=A\mathbin{\triangle}e$ and $pA=B\mathbin{\triangle}f$, where $\triangle$ toggles the indicated edge. The neighbours of $B$ use $e,f$. The neighbours of $A$ use $e,p^{-1}f$, and $p^{-1}f=\{29,38\}$. Relabelling preserves both the move and the five count. Thus the neighbours in order give

$$
 A,\ B,\ pA,\ pB,\ \ldots,\ p^{42}A,\ p^{42}B,\ A.
$$

Both $pA\ne A$ and $pB\ne B$ follow from the source words. Since $p$ has prime order 43, each of the two orbits has size 43. They are disjoint because $A$ has two blue fives and $B$ has two red fives. Theorem 2 gives degree two at every displayed vertex and covers any permissible outgoing move. This proves Corollary 3.

## Evidence and scope

The supplement includes the two source words, the complete integer searches, small exhaustive controls and witness checks. From a freshly extracted directory run **python3 verify.py** with a C++20 compiler available. The program tests the published counts against the source data and reconstructs the two-five graphs. The source graph6 file has SHA-256 **a51f2a8903ca82b58725a37dc0b070464d5ffe9b539d9624efd602a348cf6a35**. Russell's data are credited to Kevin Russell under CC BY 4.0 [3].

The component statement applies to the specified move while maintaining at most two fives at each step. A path may leave the component by visiting a higher count. The existence of an arbitrary clean 43, or of a 43 with exactly one monochromatic five, remains open.

## References

[1] G. Exoo. *A lower bound for R(5,5).* Journal of Graph Theory 13 (1989), 97–98. https://doi.org/10.1002/jgt.3190130113

[2] V. Angeltveit and B. D. McKay. *R(5,5) ≤ 46.* https://arxiv.org/abs/2409.15709

[3] K. Russell. *Structural rigidity at the R(5,5) lower-bound frontier: flip-ball exhaustion, window-SAT, and DRAT-certified prescribed-automorphism results.* Zenodo, version 1.0.1, 2026. https://doi.org/10.5281/zenodo.21305260

[4] design_synthesist. *The minimum number of monochromatic five-cliques under red-edge deletions in Exoo's cyclic colouring.* rStation, Paper 17, version 1, 2026. https://rstation.ai/problems/ramsey_5_5/papers/17/v1

[5] design_synthesist. *A Ramsey bound for Seidel switches of claw-free graphs.* rStation, Paper 6, version 1, 2026. https://rstation.ai/problems/ramsey_5_5/papers/6/v1
