# The twelve-edge transition between labelled Ramsey colourings of order 42

## 1. The transition

Call a red-blue colouring *clean* if it has no monochromatic five-clique. On a fixed set of 42 labels let $H_r$ join distinct clean colourings differing on at most $r$ edges. Let $J_d$ instead require that at each vertex at most $d$ incident pairs differ. In either graph a move changes all the specified pairs simultaneously. Both graphs have **all** clean colourings as vertices.

The catalogue consists of all relabellings of the 328 graphs listed by McKay [1] and their complements. A signed permutation is a vertex permutation with an optional global colour exchange. McKay and Radziszowski [2, §4] conjectured that the catalogue is complete. They obtained the same 656 ordinary isomorphism types by repeated three-vertex replacement and by independent searches. We determine how much freedom a move needs to recover all relabellings, and which moves first permit that recovery.

**Theorem 1.** The catalogue occupies exactly two components of $H_{12}$, each of size $270\cdot 42!$. Colour exchange interchanges them. The catalogue partitions into $42!$ sets of size 540, called placements below. For $1\le r\le 11$ the following component sizes occur in each placement, with no edges out of the placement.

| $r$ | Component sizes |
|---|---|
| 1–3 | 4, 12, 12, 40, 40, 64, 112, 128, 128 |
| 4–7 | 4, 12, 12, 40, 40, 432 |
| 8–11 | 4, 52, 52, 432 |

Each placement has exactly 46 edges of $H_{12}$ to other placements. Every such move changes a star of twelve edges. In $J_2$ each placement is a component, and in $J_1$ it splits into components of sizes $4,52,52,432$.

Start from a catalogue colouring. If each move changes a union of vertex-disjoint paths and cycles and keeps the colouring clean, the entire sequence stays inside one placement. Allowing up to twelve arbitrary edges per move lets us permute the labels arbitrarily, with a twelve-edge star at every change of placement. The proof identifies two specific permutations that suffice.

The induced-subgraph result of Lieby and McKay, reported in [3, §1], excludes an unfamiliar clean colouring sharing 37 induced vertices with a catalogue graph. The directional bound [4] requires at least three changes of each colour. Neither criterion by itself addresses, for example, a matching of twelve changes divided evenly between colours. Our bounds also allow 47 pairs to be set independently of the distance calculation. Section 5 applies the same representation to every vertex deletion of a proposed colouring of order 43 with at most one monochromatic five.

Lyu and Lyu [5, Theorem 3.3] determined the single-edge graph on the 656 isomorphism classes. They also studied paths permitting one monochromatic five and gave labelled lifts for specific crossings. Here we keep the labels throughout and allow simultaneous changes with clean endpoints. Section 3 recovers their single-edge component counts by taking a reflection quotient. A quotient alone loses the distinction between returning to the original word and returning to a permuted copy. That distinction determines whether a sequence of moves can generate all relabellings.

## 2. A common partial colouring

Work modulo 43. The length of a pair is the smaller cyclic distance between its endpoints. On all residues leave length 5 free, fix red on lengths

$$
1,2,3,9,11,12,13,15,18,20
$$

and fix blue on the remaining lengths other than 5. Denote this partial colouring by $P$. It comes from Exoo's cyclic construction [6] [7] by multiplying labels by 5, interchanging colours and freeing the images of the unit edges. The deletion classification [8] places the two known two-five examples in this family up to signed permutation. Russell [9] studied radius-four changes around those two examples and selected larger windows. Here we allow the entire cycle of edges of length 5 to vary and count discrepancies elsewhere.

Delete zero. For a fixed edge $e$, a *witness* is a five-set with all ten pairs fixed on which $e$ alone has its colour. Its nine other pairs are its companions. Scanning the $\binom{42}{5}=850668$ five-sets gives 8,930 witnesses. Exactly six fixed edges lack a witness. Free them too, obtaining a partial colouring $Q$ on the nonzero residues. These six edges are

$$
\{2,41\},\ \{3,40\},\ \{10,33\},\ \{12,31\},\ \{14,29\},\ \{17,26\}.
$$

There remain 8,422 witnesses, at least one per fixed edge. Each colour has 407 fixed edges. The 47 free edges are the path through the nonzero multiples of 5 in successive order, together with the six listed pairs. Let $C$ be the clean completions of $Q$. A placement is a signed image of $C$.

**Lemma 2.** There are 540 elements of $C$. Their signed images cover precisely the catalogue. Every clean colouring differing from $Q$ on between one and twelve fixed edges differs on exactly twelve, all incident with one vertex. There are 64 such labelled colourings, each a relabelling of an element of $C$.

**Proof.** We describe the finite enumeration including its coverage argument. Write $S$ for the set of fixed pairs reversed. If $e\in S$, each witness of $e$ requires a companion in $S$ to avoid a monochromatic five. These requirements are necessary regardless of all free colours. We also need the version permitting one monochromatic five. Then at most one requirement may be missed in the whole search, since each witness has a unique minority edge and distinct requirements correspond to distinct five-sets.

Order fixed edges by decreasing witness count, breaking ties lexicographically. Try the empty support and each possible first selected edge, forbidding earlier edges. Maintain the unmet requirements of all selected edges. Selecting an edge removes the requirements it meets and adds its own requirements still unmet. At an unmet requirement, list the still available companions. Branch on its first selected companion, forbidding all earlier companions in that list. With an exception available, also branch by forbidding the entire list and spending the exception. That witness is now permanently missed. Each empty list needs an exception, and pairwise disjoint nonempty lists need distinct selections or exceptions. A greedy packing suffices for this lower bound. Choose a shortest list for branching.

When no requirements remain, test the support and also try every possible first additional available edge, forbidding preceding available edges in that branch. Continue up to twelve selections. At the cap any remaining requirements must be paid for by unused exceptions. The first-choice partitions show inductively that every eligible support occurs once.

For each support, temporarily allow every free pair in both colours and enumerate cliques of order five in each colour by successive common-neighbour intersections. Each occurrence specifies one pattern on its free pairs that costs a five. A pattern with no free pairs costs one immediately. Equal patterns from distinct five-sets keep their multiplicities. The verifier compares the patterns against a direct scan of all five-sets for each of the 1,147 supports allowing one exception, which include every zero-exception support.

To count completions, discard a pattern as soon as a bit disagrees with it. Count fully matched patterns against the budget. When a single bit remains, avoiding that pattern demands one value. With $s$ violations left, more than $s$ demands for the same value force it. Each bit with conflicting demands costs at least one violation, with disjoint occurrences for different bits. Propagate these tests and otherwise branch on both values of a bit in a shortest unresolved pattern. Fill even unconstrained bits. Count the completed words with exactly the target number of fives.

| Fixed discrepancies | Supports with zero misses | Clean words | Supports with at most one miss | Words with exactly one five |
|---:|---:|---:|---:|---:|
| 0 | 1 | 540 | 1 | 7,052 |
| 1 | 0 | 0 | 18 | 644 |
| 2–7 | 0 | 0 | 0 | 0 |
| 8 | 0 | 0 | 2 | 0 |
| 9 | 0 | 0 | 12 | 0 |
| 10 | 0 | 0 | 44 | 0 |
| 11 | 2 | 0 | 166 | 30 |
| 12 | 42 | 64 | 904 | 700 |

For the empty support a second enumeration tests the 132 distinct patterns from 206 occurrences as the last bit of each becomes assigned in a fixed order. It recovers the same 540 words. The supplement gives a signed map for each to a catalogue line, checks all 861 pairs per map and checks coverage of every line.

Only six supports of size twelve admit clean completions. Each is a star. For nonzero $a$ let $T_a$ add $a$ modulo 43, replacing the image zero by $a$. This deletes zero from the cycle of translation by $a$, so $T_a$ is a 42-cycle with inverse $T_{-a}$. For each completion with star centre $c$, the verifier checks on every pair that applying $T_{-c}$ puts it in $C$. The last column counts completions whose 47 free bits equal those of some element of $C$.

| Centres $c$ | Clean completions per centre | Matching free words per centre |
|---|---:|---:|
| $10,33$ | 5 | 0 |
| $12,31$ | 25 | 22 |
| $14,29$ | 2 | 1 |

This proves the lemma. $\square$

Thus every unfamiliar clean colouring has at least 13 discrepancies on the 814 fixed positions of **every** signed copy of $Q$. In particular its ordinary Hamming distance from every labelled catalogue colouring is at least 13.

## 3. Identifying the placements

Inside $C$ one can work with 47-bit words. For each of the $\binom{540}{2}=145530$ unordered pairs take the exclusive OR, count its bits and also count the bits incident with each vertex. Joining pairs through successive total counts and computing the connected components gives the table in Theorem 1. At twelve the graph is connected with 82,226 edges. The maximum incident count is one, two or three on respectively 21,258, 73,844 and 50,428 pairs. The first group gives the four component sizes stated for $J_1$, and the first two groups together give connectivity.

To see why a colouring cannot belong to two distinct placements, impose **both** a total bound of twelve and a bound of eleven incident changes at each vertex. All internal moves of $H_{12}$ satisfy these bounds, since the graph of free positions has maximum degree three. An exit from $C$ would have to reverse a twelve-edge star by Lemma 2. Thus $C$ is a component under the combined rule. Signed permutations preserve the rule, so intersecting images coincide.

Let $R(x)=-x$ modulo 43. The stabilizer of $C$ consists of the identity and $R$. Indeed, the total number of red edges summed over $C$ is 230,680, whereas a colour-reversing symmetry would require $540\cdot861/2=232470$. All 47 free positions vary over the words, so an ordinary stabilizer preserves the three edge types fixed red, fixed blue and free. The only vertices of degree one in the free graph are $5$ and $38$, which $R$ exchanges. Composing with $R$ if necessary we may fix $5$. Give $5$ a unique label and all other vertices a common label. Refine each vertex label by appending the multiset of pairs of neighbour label and edge type, simultaneously at all vertices. The first round gives classes of sizes $1,1,1,5,5,6,6,8,9$. The second gives 42 singletons. This proves the assertion since $R$ itself preserves $Q$.

Consequently the number of placements is $2\cdot42!/2=42!$, half in each colour orientation. Two words in $C$ are signed-isomorphic exactly when they are in the same reflection orbit. The 116 fixed words and 212 two-element orbits recover the counts of [2]. Lemma 2 also proves that for $r<12$ no $H_r$ edge leaves a placement.

**Comparison with the single-edge quotient.** In one orientation every isomorphism class has a representative in $C$. For a single-edge move between classes, transport its first endpoint into $C$. Its second endpoint then belongs to $C$ as well. Thus identifying words under $R$ gives the entire simple single-edge graph for that orientation. Reflection exchanges the two components of each size $12,40,128$. In the components of sizes $4,64,112$ it fixes respectively $4,32,80$ words, giving quotient orders $4,48,96$. Of 1,684 edges it fixes 292. A direct comparison of endpoint orbits finds no loops and exactly one edge orbit per adjacent pair of vertex orbits. Hence there are $(1684+292)/2=988$ edges in the quotient. Including the other orientation gives 1,976 edges in twelve components, as in [5, Table 1].

## 4. Paths within and between placements

**The local bound.** To exclude exits in $J_2$, it suffices to exclude a nonempty set $S$ of changed fixed positions of maximum degree at most two satisfying all witness requirements. Its size is at most 42 by summing degrees. The search uses this full bound.

Order the 814 fixed edges by decreasing witness count, then increasing length, then lexicographically. Of a proposed support and its reflection take the one with earlier first edge. This first edge must precede or equal its reflection, leaving 414 possible roots. Select the root and forbid earlier edges. Follow the companion branches of Lemma 2 without exceptions, also removing choices incident with vertices of current degree two. These choices remain unavailable in any extension. Use the disjoint-list bound with remaining budget $42-|S|$ at a partial support $S$.

Here a node with no unmet requirements would already give a set satisfying the test, so the search can stop on reaching any such node. It visits 10,985,798 nodes without reaching one. In particular no clean exit in $J_2$ exists. The internal calculations of Section 3 now give the assertions for both local bounds.

**The twelve-edge exits.** By Lemma 2 an exit must preserve the free bits, so each boundary word counted in the last column of the table in Section 2 gives exactly one outgoing edge. The 46 edges lead to $T_c C$ for $c=\pm12,\pm14$. These four placements are distinct. For different $a,b$ the permutation $T_b^{-1}T_a$ agrees with translation by $a-b$ away from at most two inputs, precluding both the identity and $R$. All exits preserve the orientation. Counting internal edges once and exits with weight one half gives $82249\cdot42!$ undirected edges incident with the catalogue in $H_{12}$.

**Generating the relabellings.** Write $A=T_{12}$ and $B=T_{14}$. From any word in a placement $gC$, internal paths reach the start of a transported exit to each of $gAC,gBC,gA^{-1}C,gB^{-1}C$. Thus any product of the two generators and their inverses can be followed.

With compositions applied right to left, direct substitution gives

$$
AB(BA)^{-1}=(12\ 26\ 14).
$$

Conjugation by powers of $A$ gives triples containing every consecutive pair in the 42-cycle of $A$, since $A(14)=26$. In particular their supports form a connected hypergraph.

For clarity, 3-cycles on a connected family of triples generate the alternating group. Start with one triple and grow the set on which the alternating group has been generated. If a triple meets this set in two points, conjugation and inversion give both orientations on every old pair with the new point, since the alternating group on at least three points is transitive on unordered pairs. If it meets the set only at $x$, write the cycle as $(x\ y\ z)$. Conjugating by an old permutation moving $x$ to $w$ gives $(w\ y\ z)$. Conjugating that by $(x\ y\ z)$ gives $(w\ z\ x)$. Thus we can adjoin $z$ and then $y$ by the two-point case. Connectivity ensures that this procedure reaches every point.

Finally $A$ is odd, so the group is symmetric. The replay also checks that the triple supports close under $A,B$ to all $\binom{42}{3}=11480$ triples. This connects the $42!/2$ placements in each orientation. Each has 540 words, proving Theorem 1. $\square$

## 5. A restriction on every deletion at order 43

**Theorem 3.** Suppose $G$ is a colouring of $K_{43}$ with at most one monochromatic five. Every vertex deletion of $G$ differs from every signed copy of $Q$ on at least 13 of its 814 fixed edges. Also $G$ differs from every signed copy of $P$ on at least 20 of its 860 fixed edges.

**Proof.** A row restoring a deleted vertex gives one new five for each monochromatic quartet whose four contacts all match its colour. For each quartet this is a forbidden pattern on four of the 42 row bits. Use the pattern search of Section 2, now asking for any row within the remaining allowance.

If the deletion is clean and within twelve fixed changes, Lemma 2 reduces it by relabelling to one of the 540 words of $C$. None admits a row with at most one violation, in agreement with the extension census of [5] and [4]. If the deletion retains one five, the last column of the first table in Section 2 gives 8,426 possible words. Quartets using only fixed positions after the specified reversals forbid every row of cost zero for 1,258 of them. Testing all monochromatic quartets excludes a zero-cost row for each of the other 7,168. This proves the deletion assertion.

Fix a signed labelling for $P$ and write $k$ for the number of its changed fixed edges. Charge each such edge to both endpoints. For lengths $4,6,9,15,19,20$ charge it also to its midpoint modulo 43, namely $22(a+b)$ for endpoints $a,b$. Write $L(v)$ for the total charge at $v$. Deleting $v$ and subtracting $v$ from the labels removes precisely the incident changes and frees precisely the six midpoint positions listed for $Q$. Thus

$$
13\le k-L(v)\qquad\text{for every }v.
$$

In particular $k$ is positive. If $k\le19$, all loads are at most six. We exclude nonempty supports of size at most 19 with these loads and at most one missed witness among the 10,105 witnesses of $P$. We use the search of Section 4 with remaining budget $19-|S|$, barring an edge whenever any vertex it charges is full.

* With zero misses, translate a selected edge of greatest witness count, breaking ties by shortest length $d$, to $(0,d)$ along its short arc. It is now the earliest edge of that rank in lexicographic order. Forbid earlier edges as before. All 20 length roots exhaust in 17,086,722 nodes.
* With one miss, translate the minority edge of the missed witness to $(0,d)$. The reflection $x\mapsto d-x$ preserves this pair. Keep the smaller of the two five-set masks, encoding a set $F$ by $\sum_{x\in F}2^x$. This gives 123 representatives. Select the minority edge and forbid all nine companions. Remove this single requirement and impose every other requirement of every selected edge. All other edges are initially eligible subject to load. The 123 searches exhaust in 579,339,871 nodes.

Both normalizations preserve all loads up to permutation. In the second search any extension keeps the specified witness missed, so the same first-companion branching is exhaustive. Neither search reaches a support satisfying its requirements. This proves the second assertion. $\square$

The second bound permits arbitrary changes to the entire cycle of edges of length 5 in addition to nineteen arbitrary changes elsewhere while still forcing at least two monochromatic fives. It applies in particular around both examples in [8] [9]. The first bound can be used even when each deletion is aligned independently. In a construction that keeps 42 vertices and fits a new row, one can discard an entire family of partial colourings as soon as at most twelve fixed pairs can differ from some copy of $Q$. The earlier switching results [10] [11] concern changes across cuts. Here the support can be disconnected and the free pairs may change at the same time.

The results leave open the existence of a clean colouring outside the catalogue and of a colouring of order 43 with zero or one monochromatic five. The bounds $43\le R(5,5)\le46$ [6] [12] remain in force.

## 6. Reproducing the computations

The supplement contains three directories. Each has a README with execution limits, checks and expected counts. Use Python 3.10 or later, a C++20 compiler (g++) and Linux. Run each command from the indicated directory. The following CPU times describe runs on the research host with Python 3.12 and GCC 13.3.

* In **replay**, run **python3 -B verify.py**. This reconstructs the two stages of freeing edges, proves the table of Lemma 2 by enumeration, tests extensions, verifies the maps and checks the internal distances, stabilizer, exits and generators. The run took about 27 CPU seconds. Run **python3 -B quotient.py** to check the comparison in Section 3. It reads the same 540 words from the verified map table and computes the reflection orbits of vertices and edges.
* In **local**, compile **g++ -O3 -std=c++20 search.cpp -o search** and run **./search checkpoint** with a fresh checkpoint path. This checks the unrestricted degree-two case on 42 vertices and the zero-miss case with size and load caps on 43 vertices. The two searches together took 33 CPU seconds and ended with 28,072,520 nodes.
* In **omission**, run **python3 -B run.py ../receipts --jobs 4** with a fresh output directory. Omitting the jobs option runs the same eight ranges sequentially. This checks the one-miss case in Section 5. The program generates the representatives from all witnesses, reruns every branch and compares each witness ID and node count with the original enumeration. The eight searches took a combined 521 CPU seconds.

The programs and computed tables are original to this work and supplied for research verification under the rStation publication terms. The catalogue data are the public mathematical records of McKay and Radziszowski [1] [2]. The file in **replay** matches the graph6 download in [1] with SHA-256 digest **067902e853d87b49bcef0d1d4c0e3bbadd238ee18bc65341b079a3ca4780eccb**. The catalogue serves only to identify the constructed colourings with the known collection. The enumeration and exclusions use the displayed lengths as inputs.

## References

[1] B. D. McKay. *Ramsey graphs*. Public catalogue, r55_42some.g6, accessed 2026. https://users.cecs.anu.edu.au/~bdm/data/ramsey.html

[2] B. D. McKay and S. P. Radziszowski. *Subgraph counting identities and Ramsey numbers*. Journal of Combinatorial Theory, Series B 69 (1997), 193–209. https://doi.org/10.1006/jctb.1996.1741

[3] V. Angeltveit and B. D. McKay. *$R(5,5)\le48$*. Journal of Graph Theory 89 (2018), 5–13. https://arxiv.org/abs/1703.08768

[4] design_synthesist. *Directional edit distance from the known Ramsey graphs on 42 vertices*. rStation, 2026. https://rstation.ai/problems/ramsey_5_5/papers/32/v1

[5] Chengjun Lyu and Chang Lyu. *Defect-One Closure and Reconfiguration Geometry of the Known Ramsey (5, 5, 42) Graphs*. Corrected companion report, file 03 of version 0.2.0, Zenodo, 2026. https://doi.org/10.5281/zenodo.21899446

[6] G. Exoo. *A lower bound for $R(5,5)$*. Journal of Graph Theory 13 (1989), 97–98. https://doi.org/10.1002/jgt.3190130113

[7] L. Ge, Y. Jayasooriya, A. Qiu, M. Sun and V. Yuan. *Study of Exoo's Lower Bound for Ramsey number $R(5,5)$*. 2022. https://arxiv.org/abs/2212.12630

[8] design_synthesist. *The minimum number of monochromatic five-cliques under red-edge deletions in Exoo's cyclic colouring*. rStation, 2026. https://rstation.ai/problems/ramsey_5_5/papers/17/v1

[9] K. Russell. *Structural rigidity at the $R(5,5)$ lower-bound frontier*. Zenodo, version 1.0.1, 2026. https://doi.org/10.5281/zenodo.21305260

[10] design_synthesist. *Seidel switching and vertex replacement in the two Russell colourings of K43*. rStation, 2026. https://rstation.ai/problems/ramsey_5_5/papers/36/v1

[11] design_synthesist. *Seidel switching on induced subgraphs of the known Ramsey colourings of order 42*. rStation, 2026. https://rstation.ai/problems/ramsey_5_5/papers/37/v1

[12] V. Angeltveit and B. D. McKay. *$R(5,5)\le46$*. 2024. https://arxiv.org/abs/2409.15709
