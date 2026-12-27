# Counting and completing no-three-in-line sets on the $12\times12$ grid

## 1. The finite question

On $G=\{0,\ldots,11\}^2$, a **legal** set has no three distinct collinear points, in any direction. Count different subsets separately, including images under square symmetries. Let $A_k$ count legal $k$-sets and $M_k$ the inclusion-maximal ones. A **parent** is a legal 24-set. This size is maximum since each row holds at most two sites. Let $C_k$ count distinct $k$-sets in at least one parent.

### Earlier results

Athanor Lab and Kudriashov [1] studied side nine. Two programs counted side ten [2]. The side-eleven dataset [3] underlies our verification code. See OEIS A398172, A398184 and A398580 [4]. For side twelve, Aichholzer, Eppstein and Hainzl [5] (Table 1) give twelve smallest maximal sets of size ten in two symmetry classes. The 4,348 parents form 566 classes [6], [7]. We test a symmetry restriction from side 75 [8] and study the path questions of Athanor Lab and Kudriashov [9].

### Prescribed points

As the side $N$ grows, Theorem 1 of [10] extends small legal prescriptions to at least $(3/2-o(1))N$ sites. In [11], Alswek (Theorems D and E) bounds how much of a random or translated source can be retained. Theorem F of [11] gives a worst-case loss for a **given** source. Here the final set is free to vary. We compute the exact worst attainable size and count all extremizers for each prescription size on side twelve (Sections 8 and 9).

## 2. Counts by cardinality

**Computational result 1.** The grid has 19,093,072,467,992,979 legal sets, of which 68,280,676,695,034 are inclusion-maximal. Identifying sets under all eight symmetries gives 2,386,634,173,143,040 and 8,535,090,059,051 orbits, respectively. Table 1 gives the labelled counts. It includes a parent as its own completion.

| Size | All $A_k$ | Maximal $M_k$ | Completable $C_k$ |
| --- | ---: | ---: | ---: |
| 0 | 1 | 0 | 1 |
| 1 | 144 | 0 | 144 |
| 2 | 10,296 | 0 | 10,292 |
| 3 | 477,012 | 0 | 459,868 |
| 4 | 15,773,526 | 0 | 10,392,208 |
| 5 | 388,897,892 | 0 | 94,931,340 |
| 6 | 7,294,368,210 | 0 | 432,328,330 |
| 7 | 104,865,006,648 | 0 | 1,285,526,504 |
| 8 | 1,155,132,737,213 | 0 | 2,903,845,344 |
| 9 | 9,694,246,461,656 | 0 | 5,318,579,672 |
| 10 | 61,371,291,149,048 | 12 | 8,116,496,644 |
| 11 | 289,109,302,204,400 | 544 | 10,448,813,836 |
| 12 | 996,112,366,389,969 | 33,727 | 11,414,229,326 |
| 13 | 2,457,728,146,811,780 | 6,600,752 | 10,604,287,972 |
| 14 | 4,233,145,689,358,546 | 1,473,378,046 | 8,375,011,276 |
| 15 | 4,935,623,978,139,952 | 104,812,012,648 | 5,606,871,088 |
| 16 | 3,753,055,624,234,912 | 2,391,120,532,573 | 3,164,781,824 |
| 17 | 1,778,178,401,245,512 | 15,703,821,681,744 | 1,493,536,672 |
| 18 | 496,007,683,604,160 | 30,100,599,107,110 | 582,158,428 |
| 19 | 75,803,440,547,188 | 16,953,455,963,616 | 184,176,720 |
| 20 | 5,778,736,517,620 | 2,875,384,369,552 | 46,109,144 |
| 21 | 193,484,369,560 | 147,800,296,948 | 8,791,680 |
| 22 | 2,371,704,582 | 2,194,838,962 | 1,199,660 |
| 23 | 7,978,804 | 7,874,452 | 104,352 |
| 24 | 4,348 | 4,348 | 4,348 |

**Table 1.** Labelled sets by size. The last column counts distinct subsets of at least one 24-point parent.

The ordinary profile peaks at $k=15$ with 4,935,623,978,139,952 sets. The maximal profile peaks at $k=18$ with 30,100,599,107,110 sets. The first strict majority of maximal sets occurs at size 21. There are 70,092,646,673 distinct subsets of parents across all sizes. Summing the number of subsets of each parent separately would instead give $4{,}348\cdot 2^{24}$ incidences.

The number of legal sets that admit a further point is $A_k-M_k$. For $k<24$, exactly $A_k-M_k-C_k$ of these have no 24-point completion. This distinction matters even at small sizes. Among the 1,155,132,737,213 legal eight-point sets, 2,903,845,344 can be completed to 24, a fraction of about 0.2514 percent.

## 3. Pairs and the last two layers

**Proposition 2.** Every pair of sites is contained in some legal 23-set. Every pair except the four images of $\{(0,0),(7,7)\}$ under rotations of the square is contained in a parent.

**Proof.** Generate parents by prescribing two points in each row. At each node choose a remaining row with the fewest feasible pairs, breaking ties by row index. Test all unordered pairs on that row outside the lines through already selected pairs. A line through the two new points lies in the new row, so it cannot contain an earlier point. This gives one path per parent. The pruning test in Section 23 only removes impossible branches.

The resulting 4,348 distinct parents in `max24.csv` pass direct determinant tests. Taking their two-subsets gives 10,292 different pairs. The missing four are precisely the stated images. As a second check, `pair.cpp` fixes the displayed pair and exhausts all choices in the twelve rows, with just one remaining slot in each anchored row. It visits 32,043,060 recursive nodes and returns no 24-set. The 23-set in Figure 1A and `pair.txt` contains the two anchors. Its legality can be checked directly. Rotation supplies witnesses for the other three pairs. From a parent containing any other pair, delete a point outside the pair. This proves both assertions.

![A maximal 23-point witness contains (0,0) and (7,7). Two superimposed parents share twelve points and differ on twelve each.](supplement/figure-1.png)

**Figure 1.** A. A legal 23-set containing the exceptional pair. B. Parents 665 and 935 share 12 points. Numbers refer to rows of the coordinate file. Axes start at zero, with the vertical coordinate increasing downwards.

### One missing point

Every legal 23-set has exactly one deficient row and one deficient column. Only their intersection can be added. Each of the 24 deletions of each parent therefore gives a different 23-set, even across parents. Consequently
$$
C_{23}=24\cdot 4{,}348=104{,}352,\qquad M_{23}=7{,}978{,}804-C_{23}=7{,}874{,}452.
$$
Only about 1.308 percent of legal 23-sets occur in a parent. The constrained witness above is one of the remaining sets.

## 4. A sharp threshold for extensions to 23

**Theorem 3.** Every legal triple extends to a legal 23-set. This fails for four prescribed sites. The largest legal set containing all four corners has size 22.

**Proof.** Of the 477,012 legal triples, exactly 459,868 lie in the listed parents. Any of them extends to a 23-set by deleting a different site. For the other 17,144 triples, the file `triple23.csv` supplies 404 legal sets of size 23. Their square-symmetry images cover all remaining triples. The number 404 is a certificate size. No minimality is asserted.

The verifier `triples.py` tests legality with reduced integer directions. Index the witness sets and store, at every site, a bit vector of the witnesses containing it. For each noncollinear triple the three vectors have nonempty intersection in at least one family. This positive assertion needs only the supplied coordinates, even without completeness of the parent list.

![Three sites in a corner L admit a 23-point extension. A separate set with all four corners has 22 points.](supplement/figure-2.png)

**Figure 2.** A. The triple at the upper left shares each pair with some 24-set. B. Four prescribed corners force a loss of two points. Both displayed sizes are optimal with the marked sites. Coordinates are in anchors.csv.

With all corners fixed the four edge lines are saturated. Both long diagonals are forbidden. For 23 points, the ten interior columns must contain 19 sites in total. Exactly one column has one site and all others have two. In a fixed column order try every allowed choice with that total, removing the lines through each added site and the previous sites. Two new sites in one column cannot block a different column by their common line. Prune only when the sum of unavoidable empty slots exceeds the remaining deficit. The program `corners.py` exhausts these choices without a hit. Deletion excludes 24 as well. Figure 2B attains 22. Any subset of that witness containing the corners therefore fails to extend to 23.

### Obstructions invisible to pair tests

Each of the four exceptional pairs is on a long diagonal and occurs in 132 legal triples. The pairs are disjoint, so no triple contains two of them. Thus $17{,}144-4\cdot132=16{,}616$ legal triples have all pairs completable to 24 but are not themselves completable. Figure 2A gives an example. Its pairs occur in rows 1, 171 and 262 of `max24.csv`.

## 5. Nine obstructions to reaching 22

**Theorem 4.** Of the 15,773,526 legal four-sets, exactly nine fail to extend to 22. These are the squares $\{x,x+5\}\times\{y,y+5\}$ with $x,y\in\{2,3,4\}$. Each extends to 21.

![A legal 21-set includes the square with axis values 3 and 8. The nine placements have top left coordinates in the central three by three group starting at (2,2).](supplement/figure-3.png)

**Figure 3.** A. A largest extension of the centred square, with its four required sites in orange. B. The nine possible top left sites. Each square has side length five. Coordinates start at zero.

**Proof by exhaustion.** Number the sites by $12y+x$. In `fours.cpp` visit all $i<j<k<l$ and reject any collinear triple. For an unmarked four-set find a legal 22-set containing it, if one exists. After checking the witness mark every four-subset of every image under the eight symmetries. The array index $i+\binom{j}{2}+\binom{k}{3}+\binom{l}{4}$ is injective by successive grouping by largest element.

Insert the four sites first. Fill each remaining row in every feasible way, respecting a capacity of two including prescribed sites. Each unfilled slot costs one of two available units. Prune if the sum of unavoidable empty slots already exceeds this budget. Use the line test of Section 3. Trim any excess at a successful leaf, retaining the four required sites.

The 11,713 witnesses cover 15,773,517 four-sets. The separate checker `covercheck.cpp` builds lines by primitive steps and records possible fourth sites for each triple. It finds exactly the same nine gaps. For each gap `squares.cpp` fixes the multiset of two missing column slots in all 78 ways, allowing both in one column. It exhausts the column choices at these fixed loads without a solution. Deletion excludes all larger sizes too. The file `squares21.csv` supplies a 21-set in every case.

### Sharp guarantees

For zero through four prescribed sites the worst attainable maxima are $24,24,23,23,21$. In each exceptional square every pair occurs in the parent list and every triple is absent. Thus any two, any three or all four corners give maxima $24,23,21$, respectively.

### Largest attainable size

The respective counts for best sizes 21, 22, 23 and 24 are 9, 2,857, 5,378,452 and 10,392,208. In `near.cpp` enumerate 23-sets with the singleton of the deficient row in the upper left quadrant. Record each triple with a bit mask of larger fourth sites. Testing all four axis reflections of each four-set recovers every placement. Exactly 2,866 legal four-sets fail, in 412 symmetry classes. Subtract using Theorem 4 and $C_4$.

## 6. Five prescribed sites

**Theorem 5.** Every legal five-set extends to at least 20 sites. Exactly 172 out of 388,897,892 fail to extend to 21. They form 23 classes under square symmetries.

**Proof by exhaustion.** Visit the five-sets in increasing site order and test all ten triples. Use the same search as in Theorem 4, now allowing three unfilled slots. The index of an increasing five-set is the previous four-site index plus $\binom{u}{5}$ for its largest site $u$. In `fives.cpp` a total of 143,738 witnesses of size 21 and their symmetry images mark 388,897,720 distinct five-sets. A separate computation with `fivecheck.cpp` uses primitive directions and stores possible first sites against the last four. The two sets of 172 gaps agree element by element.

For each gap the program `no21.cpp` prescribes the three missing column slots as a multiset and searches the fixed loads. None of the 364 load prescriptions yields an extension to 21. Deletion excludes all larger sizes. The file `fivebest.csv` exhibits a legal 20-set for every gap.

![Best sizes along a nested sequence of three, four, five and six required sites are 24, 23, 20 and 16.](supplement/figure-4.png)

**Figure 4.** Orange sites are fixed. Each panel shows a largest legal extension. The added sites may change from panel to panel. The first three optima also hold for any three, any four and all five of the orange sites in panel three. The last panel adds the site (2,6).

### A single prescribed site can cost three

For eight of the 172 five-sets, every three of the five sites lie in a parent. These eight are exactly the images of
$$
S=\{(5,0),(2,3),(8,3),(8,6),(5,9)\}.
$$
Every four-subset of $S$ extends to 23 by the witnesses in `ladder23.csv`. None occurs in the parent list. Accordingly the best sizes for any three, any four and all five sites of $S$ are exactly 24, 23 and 20. The tests in `ladder.py` check all these incidences.

A related obstruction occurs one step earlier. Of the 2,866 four-sets missing from 23-sets, exactly 34 have all four triples in the parent list. Each has a 22-point witness in `fourhidden.csv`. Thus compatibility of every proper subset with a maximum set can still leave the whole set two points short.

## 7. Six prescribed sites

**Theorem 6.** Every legal six-set in $G$ extends to at least 16 sites. Exactly eight of the 7,294,368,210 six-sets fail to reach 17. They are the symmetry images of
$$
Q=\{(5,0),(2,3),(8,3),(2,6),(8,6),(5,9)\}.
$$
Compared with $S$ in Section 6, adding the single requirement $(2,6)$ reduces the optimum by four.

### Covering all prescriptions

Number the sites by $12y+x$. Rank each site by the smallest number in its orbit under the eight symmetries of $G$. Choose a site of minimum rank in the prescription. By symmetry we may place it at its orbit representative $a$. The other five sites have rank at least $a$. Only the prescribed sites are subject to this restriction. In particular any earlier site remains available for an extension.

The program `six.cpp` processes all 21 possible anchors. It tries size 19 first to cover as many prescriptions as possible with each witness. When necessary it tries 17. For a fixed anchor, each legal witness marks every valid choice of the five other sites it contains. The transpose can also be used when the anchor lies on the main diagonal. Indexing the five sites within the eligible list reduces the largest array to $\binom{143}{5}$ bytes.

The independent program `sixcheck.cpp` verifies the geometry and anchor of each witness. It uses primitive line directions and a mask for the first of five sites, indexed by the last four. The 10,027,906 witness records cover all but one of the 1,210,667,030 anchored prescriptions. The only gap is $Q$ at anchor 5. All eight images of $Q$ are distinct.

For an anchor orbit of size $m$, group the prescriptions by the number $t$ of their sites having the least rank. Count pairs consisting of a prescription and one of these $t$ sites. Symmetry gives $m$ times the anchored count, and each labelled prescription occurs $t$ times. Thus the correct multiplier in this class is $m/t$. The sum equals $A_6$.

### Checking the exceptional set directly

The 46 individually available sites after fixing $Q$ admit 2,190,601 legal supersets including $Q$ itself. Of these, 158,168 are maximal and 9,131 have size 16. None is larger. The short program `hexagon.py` enumerates every superset in increasing order and tests maximality against the whole board. This proves sharpness with no dependence on the large extension search for the upper bound.

## 8. The worst prescribed sets at every size

Let $F(k)$ be the minimum, over legal $k$-sets $S$, of the largest size of a legal superset of $S$. Both the starting set and the extension are labelled sets on $G$. No prescribed point can be removed.

**Theorem 7.** On the side-twelve grid the complete list of guarantees is
$$
\begin{array}{c|rrrrrrrrrr}
 k & 0&1&2&3&4&5&6&7&8&9\\
 \hline
 F(k)&24&24&23&23&21&20&16&14&12&11
\end{array}
$$
and $F(k)=k$ for $10\leq k\leq24$.

**Proof.** Every site is in a parent. Proposition 2 and Theorem 3 settle pairs and triples. Any triple containing an exceptional pair cannot reach 24. Sections 5 to 7 settle the next three sizes. For each size from ten through 24, Table 1 exhibits a positive number of maximal sets. Such a set is its own largest extension.

### Seven sites

In `seven.cpp`, choose the pattern on the first occupied orbit of sites up to symmetry. Weight it by its number of images. Enumerate the remaining sites freely in increasing order. For a six-site prefix, distinguish possible seventh sites from the full set of legal additions. A greedy 14-set verifies every untested seventh site it contains. On failure, restart from the prescribed seven with all possible additions. Use exhaustive search also for prescriptions on a single orbit. Across 64 parts, 5,398,981,939 trials and 9,146 exact searches certify all 104,865,006,648 prescriptions.

### Eight and nine sites

A prescription failing to reach $r$ lies in a maximal set of size below $r$. For nine sites and $r=11$, `tail.py` checks all choices in the twelve maximal 10-sets [5]. For eight sites and $r=12$, the original proof of $F(8)\geq12$ additionally assumes that the list of maximal 11-sets is complete ($M_{11}=544$ from the main census). Verifying individual entries alone cannot certify completeness.

Section 24.1 checks seven to nine sites by enumerating the prescriptions without using any list or count of maximal sets. The smallest optima are $14,12,11$, respectively.

For sharpness take the first $k$ entries of
$$
(6,45,39,75,114,81,0,108,94,34)
$$
in site numbering. The first six reflect $Q$ after reordering. For $k=7,8,9,10$ direct search gives optima $14,12,11,10$. Thus one nested sequence attains every minimum from five through ten.

## 9. How often is the guaranteed size sharp?

Let $W_k$ be the number of legal $k$-sets whose largest possible extension has precisely $F(k)$ points.

**Proposition 8.** On the side-twelve grid the labelled counts of worst cases are
$$
\begin{array}{c|rrrrrrrrrr}
 k&0&1&2&3&4&5&6&7&8&9\\
 \hline
 W_k&1&144&4&17{,}144&9&172&8&16&11&16
\end{array}
$$
For all $10\leq k\leq24$ the exact answer is $W_k=M_k$.

**Proof.** The first three entries follow from the parent enumeration. All legal triples reach 23, so $W_3=A_3-C_3$. The exceptions in Sections 5 to 7 settle the next three entries. At or above ten, the minimum possible largest size is the starting size, so the extremizers are exactly the maximal sets.

### Sixteen exceptional seven-sets

Repeat the seven-site calculation with target fifteen. Across all parts the program made 5,377,471,585 greedy trials and passed 811,235 prescriptions to exhaustive search. Only the following two patterns up to square symmetries fail, written in site numbering.
$$
\begin{array}{c}
(0,6,39,45,75,81,114)\\
(2,41,44,74,83,113,116)
\end{array}
$$
Each has eight distinct images. A direct search starting at either pattern confirms a largest extension of size fourteen. The first is also a member of the nested sequence above.

### Recovering all cases at eight and nine

A largest extension of size $r$ is maximal. The original calculation of $W_8$ tests all eight-subsets of maximal 12-sets for extension to 13. For $W_9$ it tests all nine-subsets of maximal 11-sets for extension to 12. It relies on the main census exhausting both lists, $M_{12}=33{,}727$ and $M_{11}=544$, respectively, and on the guarantees in Section 8.

We reran packets reporting positive entries, checked distinctness, legality and maximality and matched the census totals. For each orbit of maximal sets, test every subset of one representative. Deduplicate failures up to symmetry and sum orbit sizes. The file `rare.csv` lists 3 classes for eight sites and 2 for nine. The program `rare.py` rechecks their optima. The direct computation in Section 24.1 recovers the same classes and both counts without the completeness assumption.

### Releasing fixed sites in Section 9.1

Release zero through four sites from the symmetric eight-set in Figure 5. For each budget, maximize the final size afresh while keeping the other original sites fixed. The optima are $12,17,21,22,24$. Exactly 48 ordered releases attain all four increases. They consist of two successive antipodal pairs. Either site of a pair may go first.

For seven, six and five retained sites there are respectively one, six and seven symmetry classes. For each, `octagon.csv` gives a largest extension. To exclude one more site, `octagon.py` tries every legal subset of each remaining column within its capacity. It drops a branch only when the sum of residual column capacities is insufficient. For four retained sites, intersect the eight-set with all parents. Exactly eighteen retain four and none retains more. Testing all $8\cdot7\cdot6\cdot5$ orders gives the claim.

## 9.1. Every pair fits, yet only four additions fit

The eleven exceptional eight-sets above form three symmetry classes of sizes eight, two and one. The last has a short geometric explanation independent of the enumeration.

**Example.** In reading order, let $A$ through $H$ be the eight sites
$$
(4,1),(7,1),(1,4),(10,4),(1,7),(10,7),(4,10),(7,10).
$$
They form a legal set invariant under the symmetries of the square. Exactly twelve further sites can be added individually. Every two of the twelve can be added together. The largest extension has size twelve.

![Eight orange points surround the centre. The only possible additions lie on two diagonals, with six choices per diagonal.](supplement/figure-5.png)

**Figure 5.** A. Only the hollow sites can be added. B. One of the 225 choices with two sites on each diagonal. All eight orange sites stay fixed.

### A certificate by inspection

Reflect and interchange coordinates to put a test site in $0\leq y\leq x\leq5$. Each two-letter entry gives a pair collinear with the tested site. The star marks an occupied site. The three dashes have no blocking pair, as can be checked against the 28 pairs.
$$
\begin{array}{c|cccccc}
y\backslash x &0&1&2&3&4&5\\
\hline
0&-&CE&AD&AF&AG&AC\\
1&&AB&AB&AB&\ast&AB\\
2&&&-&AC&AG&AF\\
3&&&&AE&AG&BE\\
4&&&&&AG&AH\\
5&&&&&&-
\end{array}
$$
Thus the twelve available sites lie six apiece on the two long diagonals. At most two on each diagonal can be added. Two on one diagonal never conflict with a required site. For a cross pair, symmetry gives representatives $(i,i),(11-j,j)$ with $i\le j$ from $\{0,2,5\}$. In lexicographic order the minimum absolute determinants against the eight required sites are $11,1,8,7,4,1$. All are positive.

Any three additional sites have two on one diagonal. A forbidden triple among them must therefore lie on that diagonal. Choosing up to two sites independently from each diagonal now gives the polynomial for the number of additions,
$$
 (1+6z+15z^2)^2=1+12z+66z^2+180z^3+225z^4.
$$
In particular, the graph of pairwise compatibility is complete on twelve vertices even though only four can be added simultaneously.

## 10. One order cannot realize all nine worst cases

An ordered legal ten-set gives nine successive prescriptions of sizes two through ten. Give it one mark at size $k$ when its prefix has no extension larger than $F(k)$. This asks how often a single order can realize the most restrictive case at the current size.

**Corollary 9.** At most seven marks are possible. Exactly 1,152 orders achieve seven, all at the sizes $3,5,6,7,8,9,10$. For example, take the order
$$
 (39,81,114,42,72,111,0,9,127,122).
$$

**Proof.** The four worst pairs are absent from all nine worst four-sets, all eight worst six-sets and all twelve maximal ten-sets. The worst four-sets are also absent from the latter two families. These five noncontainments follow by comparing the coordinates in Sections 3, 5 and 7 and `min10.csv`. In particular, if either size two or size four earns a mark, at least three marks are lost. Otherwise seven remain. To attain seven we must end in one of the twelve maximal ten-sets.

### Counting the qualifying orders

For each such end set, consider its subsets $S$. Write $b(S)$ for the mark earned by $S$, with value zero below size two. Let $d(S,j)$ be the number of orders on $S$ earning exactly $j$ marks. Separate the orders by their final site to get
$$
 d(\varnothing,0)=1,\qquad
 d(S,j)=\sum_{x\in S}d(S\setminus\{x\},j-b(S)).
$$
Other entries at the empty set and entries with negative second index vanish. Each row sums to $|S|!$. In `orders.py` a triple earns a mark if no parent contains it. For sizes eight and nine the program searches for one more point beyond the guaranteed size. The remaining tests use the explicit families of extremizers.

Eight end sets give 144 orders each with seven marks. The other four give none. The separate program `orders_direct.cpp` tries all $12\cdot10!$ orders and uses a row search to evaluate sizes five through ten. Both methods give the same histogram over the twelve end sets.

Among all $10!A_{10}$ ordered legal ten-sets, the fraction with seven marks is exactly $1/(3{,}150 A_{10})$, or one in 193,319,567,119,501,200. This is a uniform count of orders. Choosing uniformly from the currently available moves at each step defines a different experiment.

### Reversing the question

For the specific eight-set of Figure 5, the final size depends on which sites are released. For two releases with squared distance $9,18,45,72,81,90$, the respective optima are $20,19,20,20,19,21$. For three releases the optimum is 22 except when the squared distances are $18,45,81$, in which case it is 21.

These rules follow by expanding the fourteen cases in Section 9. For four releases the optimum is 24 if the released sites form two antipodal pairs and 23 otherwise. Six of the 70 retained four-sets occur in parents. For the other 64, `quad23.csv` gives 23-site witnesses up to symmetry. Every retained triple occurs in a parent. The program `releases.py` checks all 256 subsets and recovers a witness for each.

## 11. Counting completions without repetitions

Let $h_{k,t}$ be the number of $k$-sets in exactly $t$ parents, for $t\geq1$. Then $C_k=\sum_t h_{k,t}$. At size 22 the histogram consists of 1,199,272 sets with a unique parent and 388 with two parents. Its sum is 1,199,660 distinct sets. All 961 nonzero bins are in `multiplicity.csv`.

### Earlier occurrences

Order the parents lexicographically by their increasing site lists. At parent $P_i$, index subsets by 24-bit masks. For each $j<i$, enumerate all submasks of $P_i\cap P_j$, including zero. Increment an initially zero counter for each submask. The counter of $S\subseteq P_i$ now counts its earlier parents.

A set with $t$ parents sees counters $0,\ldots,t-1$ exactly once. Hence the number $b_{k,r}$ of size-$k$ occurrences with counter $r-1$ counts sets with at least $r$ parents. Then $h_{k,r}=b_{k,r}-b_{k,r+1}$. Initialize the first column with all incidences and move each repeat to its ordinal column to avoid scanning zero counters.

Two double counts check every row. Count pairs consisting of a subset and a parent, then pairs consisting of a subset and two distinct unordered parents. This gives
$$
\sum_{t\geq1}t h_{k,t}=4{,}348\binom{24}{k},\qquad
\sum_{t\geq1}\binom{t}{2}h_{k,t}=\sum_{i<j}\binom{|P_i\cap P_j|}{k}.
$$
The second sum is computed again from the coordinates with a separate integer-mask implementation. Empty intersections contribute at $k=0$.

### One-step extension is a different statistic

Write $d(S)$ for the number of sites that can be added to a legal $S$. Counting incidences between consecutive sizes gives
$$
\sum_{\substack{|S|=k\\ S\ \text{legal}}} d(S)=(k+1)A_{k+1}.
$$
Every larger set has exactly $k+1$ possible deletions. The mean is therefore $(k+1)A_{k+1}/A_k$ under the uniform measure on legal $k$-sets. For the uniform measure restricted to extendible sets the denominator is $A_k-M_k$. Choosing successive legal insertions uniformly would in general give different weights.

As in [1], at most $24-k$ rows and at most $24-k$ columns contain fewer than two sites. Thus $A_k-M_k\leq(k+1)A_{k+1}\leq\min(144-k,(24-k)^2)(A_k-M_k)$. These inequalities are checked against the data for every $k<24$.

Of the 964 legal 22-sets with four possible insertions, 280 have no parent, 296 have one and 388 have two. Deleting pairs from each parent gives 1,072 incidences at degree four. Since a 23-set has at most one parent, distinct parents use disjoint pairs. Thus all 388 repeats are at degree four and account for 776 incidences. Subtraction gives the other two bins.

For each completable $k$-set choose a parent. Its $24-k$ unused sites all give completable extensions, and each completable $(k+1)$-set has $k+1$ completable deletions. Hence $(24-k)C_k\leq(k+1)C_{k+1}$. The ratio $C_k/\binom{24}{k}$ is nondecreasing and reaches 4,348 at $k=23$, when no two parents share a subset.

## 11.1. The first size with an unavoidable bad option

For a completable set $S$, call an addition **losing** if it is legal but the enlarged set has no parent. The new point must stay fixed. Thus a losing addition may still allow a very large extension.

**Proposition 10.** There are 568 triples for which every legal fourth site preserves a completion to 24. In 72 of them every vacant site works. In contrast, every completable four-set admits a losing fifth site. Exactly sixteen have only one such choice.

For each size the table gives the number of completable sets, the number with no losing option, the number where every vacancy is legal and preserves 24, and the range of the number of losing options.
$$
\begin{array}{c|r|r|r|c}
k&C_k&\text{no loss}&\text{all vacancies}&\text{loss range}\\
\hline
1&144&136&136&0\text{--}1\\
2&10{,}292&2{,}444&1{,}128&0\text{--}92\\
3&459{,}868&568&72&0\text{--}120\\
4&10{,}392{,}208&0&0&1\text{--}120
\end{array}
$$
Four is the least positive size at which every completable set admits a losing option. No monotonicity is assumed for larger sets.

### Two exhaustive counts

**Proof.** Write $b(S)$ for the number of preserving additions. For a completable set, the quantity tabulated is $d(S)-b(S)$, where $d(S)$ counts legal additions. To compute $b(S)$, enumerate all $(k+1)$-subsets of the 4,348 parents. For sites $x_0<\cdots<x_k$ use the zero-based rank
$$
 \sum_{j=0}^k\binom{x_j}{j+1}.
$$
This counts subsets in order of largest differing site. There are $\binom{x_k}{k+1}$ subsets with smaller last site. Among those with the same last site apply the formula recursively. A bit at the rank suppresses duplicates.

For each first occurrence, increment $b(S)$ at each deletion. Compute $d(S)$ separately by taking the complement of the occupied sites and the lines through their pairs. The sum of $b(S)$ at size four is $474{,}656{,}700=5C_5$. The second count builds the increasing prefix $S$ and retains just the parents containing it. Their union minus $S$ is exactly the set of preserving additions. The two counts agree on all entries of `next.csv` and on the sixteen exceptional sets.

### A sharp example

With $(5,0),(0,6),(6,11)$ fixed, any of the other 141 sites preserves 24. Add $(8,1)$. Now 138 sites are legal, and only $(5,7)$ loses 24. It still permits 23. The sixteen cases form two symmetry classes. All sixteen have a 23-point witness after the losing choice, given in `losses.csv`.

## 12. Exchanges under a completion constraint

Let $H_k$ have as vertices the $C_k$ sets. Two vertices are adjacent when one point can be replaced by another to obtain the second set. In particular every intermediate set on a path must remain a subset of some parent. The parent may change during the path.

**Proposition 11.** The graph $H_k$ is connected for $0\leq k\leq12$. At $k=13$ it has three components. Their sizes are 10,594,303,396 and twice 4,992,288.

**Proof.** Apply the endpoint reduction of [1] (Section 3.3). The $k$-subsets of a fixed parent form a connected Johnson graph, since successive substitutions can replace the points of one subset by the missing points of another. For $k\geq1$, two such families meet or have an edge between them precisely when their parents share at least $k-1$ points. Necessity follows from adjacency. For sufficiency, take a common $k$-subset if one exists. If the intersection has size $k-1$, append one point from each parent separately. The resulting two sets are adjacent.

It therefore suffices to connect parents whose intersection size is at least $k-1$. Adding these edges in descending order of intersection size gives a connected graph at threshold 11. At threshold 12 the components contain 4,344, 2 and 2 parents. The two small components consist of lines 665 and 935, and lines 1,679 and 3,889 of `max24.csv`, with lines counted from one. Within each pair the intersection size is 12. The largest overlap with a parent outside the pair is 11. Hence the two families of 13-sets in each small component are disjoint, and the component has $2\binom{24}{13}=4{,}992{,}288$ vertices. Subtracting these two components from $C_{13}$ gives the stated size of the third. The empty set is the unique vertex at size zero.

![The legal, maximal and completable profiles differ. The exchange graph has one component at size 12, three at size 13 and 4,348 at size 24.](supplement/figure-6.png)

**Figure 6.** A. Labelled counts by size on a logarithmic scale. Zero maximal counts are omitted. B. Exchange components among sets completable to 24. Sizes below ten also have one component. Lines connect discrete observations.

An independent maximum spanning tree calculation gives the same component counts. Indeed, if an edge at or above the threshold joined different threshold subtrees, it could replace a weaker tree edge on their path, increasing the total weight. The conclusion concerns completable exchanges only. A path through legal sets that have no maximum completion is outside this graph.

## 13. Exchanges among all legal 23-sets

For $J_k$ keep the same exchange rule but include **every** legal set of size $k$. A move of the original path model [9] is one deletion or one addition, with every intermediate set legal. Define $\delta(S)$ as $|S|$ minus the largest attainable minimum size on a path from $S$ to a maximum set. In particular a swap can require two moves.

**Theorem 12.** The 7,978,804 vertices of $J_{23}$ form 4,496,557 components. There are 3,886,656 isolated vertices. Exactly 680,808 vertices can reach a parent while never dropping below 22. Of these, 104,352 allow immediate addition and the remaining 576,456 have path deficit one.

**Proof.** Until the first visit to size 24, any single-site path staying at size at least 22 alternates between 23 and 22. A deletion followed by an addition either returns to the previous set or gives an exchange in $J_{23}$. Conversely every such edge is realized at height 22. Thus reachability means belonging to a component meeting a deletion of a parent. This is the near-maximum instance of the threshold criterion in [9].

### Constructing and checking the graph

Each 23-set has a unique deficient row containing a single site. Reflection in the two midlines puts this site uniquely in the upper left quadrant since the grid has even side length. For each of its 36 possible positions, `enumerate23.cpp` fills the other eleven rows in pairs, checking all existing lines. This gives 1,994,701 representatives. Restoring the four positions produces the entire layer without multiplicity.

Let $(a,b)$ be the intersection of the deficient column and row. After removing $(x,y)$, a different replacement must be one of
$$
(a,b),\quad (a,y),\quad (x,b).
$$
The row and column capacities exclude all other sites. We discard repetitions and look up the resulting set by its full occupancy mask. Testing only replacements with a larger site number gives each undirected edge once.

Breadth-first search in `exchange.cpp` finds 6,761,100 edges and the stated component counts. Of the 4,496,557 components, 2,937 meet a parent deletion. The largest contains 366,108 vertices and meets 976 parents. From all parent deletions together the largest finite distance is 40 exchanges, attained by 32 vertices. A second calculation grouped all 183,512,492 deletions by their resulting 22-set. It checked the component, degree and distance of every vertex.

## 14. A three-point loss on a full square

For $x$ outside a legal $S$, write $b_S(x)$ for the number of pairs of $S$ collinear with $x$, and $\beta(S)$ for the minimum of this number over the vacant sites. A pair is a blocker for $x$. Two blockers for the same $x$ cannot share an endpoint, since then three sites of $S$ would already lie on one line. This matching argument is from [9].

**Theorem 13.** On the full $12\times12$ grid, exactly 384 legal 23-sets have $\beta\geq3$. They form 48 symmetry classes. All have $\beta=\delta=3$. The full $11\times11$ grid has 56 such 21-sets in seven classes, also with $\beta=\delta=3$. These give affirmative instances of the two existence questions in [9], section 10.

**Lower bound.** Consider the first insertion of a site outside the starting set $S$. At that moment at least one original endpoint of each blocker for this site must be absent. Disjointness gives a prior loss of at least $\beta(S)$, even if some earlier deletions have been undone. Every path to a larger set has a first such insertion.

![Three disjoint pairs forbid insertion at (5,1). A path starting at 23, falling to 20 and ending at 24 attains the best possible minimum.](supplement/figure-7.png)

**Figure 7.** A. Remove one site from each blocking pair before inserting the green site. Dark sites are retained at this first step. B. A certified 25-move path for this example. The path never drops below 20.

**Upper bound.** For each base case, `routes.csv` or `routes11.csv` records single additions and deletions leading to a maximum set. The minimum sizes are 20 and 18, respectively. All moves can be verified by integer determinants or reduced directions. Applying all eight symmetries gives the required paths. No minimal length of a path is needed.

**Completeness.** Counting blockers over the entire 23-layer gives 104,352, 3,987,796, 3,886,272 and 384 sets with minima 0, 1, 2 and 3. On side eleven the corresponding counts are 24,640, 763,988, 702,548 and 56. Both lists exhaust the layers. The single-file check `barrier.py` certifies one example independently of any census.

## 15. Counting sets with exactly one triple

Let $B_{k+1}$ count sets of size $k+1$ containing exactly one collinear triple. Write $e(R)$ for the number of legal single-site additions to $R$. For $k\geq2$, the edge count of the unrestricted exchange graph satisfies
$$
 |E(J_k)|=\sum_{R\text{ legal},\ |R|=k-1}\binom{e(R)}2
 =\binom{k+1}{2} A_{k+1}+3B_{k+1}.
$$
**Proof.** The intersection of an adjacent pair has size $k-1$, giving the first count. For the second, group the edges by the union of their endpoints. A legal union gives a complete graph on its $k+1$ deletions. Any triple in an illegal union must contain both exchanged sites. There is only one possible line through them. A fourth site of the union on that line would make both endpoints illegal. Thus the union has just one triple, and its three legal deletions form a triangle. This partitions the edges.

### The two ways an exchange can succeed

For a fixed $k$-set $S$ each addable site can replace any one of the $k$ selected sites. A site with exactly one blocker can replace either of its endpoints. No other replacement is possible by the matching property. Consequently
$$
 \deg_{J_k}(S)=k\,e(S)+2\,|\{x\notin S:b_S(x)=1\}|.
$$
For $k=23$, odd degree detects immediate completability. The 3,886,656 isolated sets have blocker minimum at least two. Of the 3,987,796 maximal sets that admit a swap, 3,411,340 cannot reach a parent while staying above 21. Local mobility alone does not determine the path deficit.

At size 22, `mobility.cpp` finds 5,046,018,588 single-blocker incidences. Thus $B_{23}=1{,}682{,}006{,}196$ and $J_{22}$ has 7,064,656,000 edges. Among the maximal 22-sets the counts with minimum blocker number one, two and three are 1,927,663,960, 267,174,894 and 108. None has a larger minimum.

### Application to 24 sites

The extension histogram at size 22 and the direct graph search both give 6,761,100 edges. Subtracting $276\cdot4{,}348$ and dividing by three gives $B_{24}=1{,}853{,}684$. Equivalently `defect.cpp` finds 5,561,052 single-blocker incidences. Each one-triple set has exactly three legal deletions, giving the same answer.

In 228,388 cases the triple is oblique. Then every row and column is full. Removing any one point permits only its original location by the capacities, so no single replacement suffices. Of the 1,625,296 axial cases, 1,555,840 admit no repair by one replacement, 67,904 admit one and 1,552 admit two. Deleting a point from the triple forces the replacement to the intersection of the deficient row and column. The test checks each candidate against all remaining sites.

## 16. Exact path deficits for all 23-sets

**Theorem 14.** On $G$ every legal 23-set can reach a parent while retaining at least 20 points at every step. Exactly 5,856 must drop to 20. The joint counts by blocker minimum and deficit are
$$
\begin{array}{c|rrrr|r}
 \beta\ \backslash\ \delta&0&1&2&3&\text{total}\\
 \hline
 0&104{,}352&0&0&0&104{,}352\\
 1&0&576{,}456&3{,}411{,}268&72&3{,}987{,}796\\
 2&0&0&3{,}880{,}872&5{,}400&3{,}886{,}272\\
 3&0&0&0&384&384\\
 \hline
 &104{,}352&576{,}456&7{,}292{,}140&5{,}856&7{,}978{,}804
\end{array}
$$

**Proof.** By Section 13 we know the first two columns. For the third, ask which 23-sets can reach size 24 at a floor of 21. In $J_{22}$ start a simultaneous breadth-first search at all 1,199,660 distinct 22-subsets of parents. A 23-set passes the test if one of its deletions is reached. All its deletions are adjacent to one another.

Indeed, successive visits to size 22 on such a path go via size 21 or 23, giving either a single exchange or a return to the same set. The last 22-set belongs to a parent. If the path never visits 22, the initial set is already contained in a parent and passes. Conversely, perform each exchange by deleting before adding, then add the two missing sites of a parent.

The search reaches 1,947,959,662 labelled 22-sets in 243,501,859 symmetry classes. The longest finite distance is 42. A symmetry preserves adjacency and the set of sources, so paths in the quotient lift by choosing a consistent image of each next edge. The 5,856 failed 23-sets have 734 representatives. For each, `closed.py` checks the entire component of a deletion and tests every pair of free additions. No such pair completes a parent. Independently `deficitcheck.py` verifies a path through size 20 to a parent in each case.

### A mobile set can still require three deletions

The 72 failures with minimum one form 24 isolated triangles of $J_{23}$. All three vertices of a triangle can replace a point, but none escapes by swaps. The corresponding components at size 22 have 89, 108 or 111 members, eight triangles per size. Record 120 in `deficit3.csv` has two swaps, a 111-member component and a 23-move path. This separates initial mobility from the required loss.

## 17. Passing between sizes 23 and 22

Define $h(S)=|S|-\delta(S)$, the best achievable floor on a path to a maximum set. If $S\subseteq T$ and both are legal, then
$$
 h(S)=\min\{|S|,h(T)\},\qquad
 \delta(S)=\max\{0,\delta(T)-|T|+|S|\}.
$$
Indeed, one can add the points in $T\setminus S$ before using a path from $T$, or delete them before using a path from $S$. The two inequalities follow since all subsets of $T$ are legal. This observation applies to any hereditary family with the same move rule.

### The nonmaximal 22-sets

**Corollary 15.** Among 22-sets with at least one free addition, 13,399,832 have deficit zero, 163,331,172 have deficit one and 134,616 have deficit two. The counts by number of free additions are
$$
\begin{array}{c|rrr}
 e & \delta=0 & \delta=1 & \delta=2\\
 \hline
 1&11{,}225{,}680&158{,}971{,}788&134{,}544\\
 2&2{,}090{,}412&4{,}330{,}824&72\\
 3&82{,}880&28{,}456&0\\
 4&860&104&0
\end{array}
$$
In particular, deficit zero allows paths that change the starting sites. Only 1,199,660 of the 13,399,832 sets in that column are subsets of parents.

**Computation.** Group all $23 A_{23}$ single deletions by their resulting set. The common deficit of each group follows from any contributing 23-set by the identity above. The program `below.cpp` checks consistency within each group. All groups of size two in the last column come from the 72 edges in the 24 isolated triangles. As an independent count, each incident 23-set can give a deletion of degree $e$ weight $1/e$. Summing these weights recovers the group counts.

### What follows for maximal 22-sets

A maximal 22-set must lose at least one point. Subtracting the first two columns above from the full reachable count in $J_{22}$ leaves 1,771,228,658 maximal sets of deficit one. The remaining 423,610,304 maximal sets have deficit at least two. The next section resolves the remaining cases.

## 18. Deficits of maximal 22-sets

**Theorem 16.** The largest deficit of a legal 22-set on $G$ is three. Among the 2,194,838,962 maximal 22-sets the counts at deficits one, two and three are respectively 1,771,228,658, 423,610,112 and 192. The last group consists of 29 symmetry classes.

### Projecting a path onto one size

For a path from $S$ to a parent with floor $f<|S|$, project each set above the floor onto the family of all its $(f+1)$-subsets. Within any one projection the exchange graph is connected, since every replacement inside the larger legal set is permitted. Consecutive sets above the floor have intersecting projections. Across a visit to the floor the two adjacent $(f+1)$-sets coincide or differ by one exchange.

Conversely, start by deleting down to a chosen $(f+1)$-subset, perform each exchange by a deletion and insertion, and finish by adding the missing points of a parent. Thus the floor is possible precisely when the projected family meets a component of $J_{f+1}$ containing a subset of a parent. This uses the threshold criterion in [9].

### Resolving the two-point loss

For each maximal 22-set outside the previously reached part of $J_{22}$, start in $J_{21}$ at its single deletions. Stop successfully on finding a vertex with a one-point extension in the reached part of $J_{22}$. This is sufficient since the continuation from that extension has floor 21. It is necessary for success since every 21-subset of a parent can be extended inside the parent. All one-point extensions of a vertex belong to the same component of $J_{22}$.

Transpose and reflect row and column deficits to reduce equivalent work, restoring their exact multiplicities. The first queue in `layer.cpp` holds 2,048 vertices. Every postponed case is resolved by a second search without that cutoff. The local test in `layercheck.py` checks each negative result from scratch by exploring the connected 21-sets and excluding three compatible additions at every vertex.

For each failure we find a path at floor 19 by searching $J_{20}$ until a reached 22-set can be formed. The certificates in `paths22.csv` give the actual steps all the way to 24 and have been checked by determinants. This proves sharpness.

By the transfer identity, precisely 4,224 nonmaximal 21-sets have deficit two. They are the distinct single deletions of the last group in the theorem.

## 19. Temporary losses and permanent replacements

For a 22-set $S$ and $t\in\{22,23,24\}$, let
$$
 d_t(S)=\min\{|S\setminus T|: T\text{ is legal},\ |T|=t,\ T\ne S\}.
$$
This compares endpoints. The deficit in Section 18 records how far the occupancy drops below 22 on the best path. The occupied sites themselves may change repeatedly.

**Corollary 17.** For the 192 sets of size 22 and deficit three, the complete distributions of these losses are
$$
\begin{array}{c|rrrrrrrrrrr}
d&3&4&5&6&7&8&9&10&11&12&13\\
\hline
d_{22}&12&88&92&0&0&0&0&0&0&0&0\\
d_{23}&0&0&20&20&108&44&0&0&0&0&0\\
d_{24}&0&0&0&0&0&16&8&64&68&32&4
\end{array}
$$
In particular, after any two erasures there is only one possible restoration to a legal 22-set. All 44,352 resulting 20-sets are distinct. At the other extreme, four of the starting sets have at most nine sites in common with any parent. Nevertheless a path to a parent exists with at least nineteen occupied sites at every step.

### Independent checks

**Proof.** By the transfer identity of Section 17, every legal 22-set containing one of these 20-sets also has deficit three. Listing the 20-subsets of the 192 sets gives $192\binom{22}{2}$ distinct entries, proving uniqueness.

For a separate calculation, fix one of the 29 symmetry representatives and erase $r$ sites, in turn for $1\leq r\leq5$. Complete to 22 using only sites outside the original set. The first successful $r$ equals $d_{22}$, since the erased sites are exactly the original sites absent from the new set. The program `nearest.cpp` chooses retained sites, then adds sites in increasing order.

The second verifier, `nearestcheck.py`, lists the erasures of size $r$ that hit every blocking pair at a given outside site. For each erasure, try all $r$-subsets of the resulting candidate sites. The remaining forbidden triples contain either two new sites and one retained site or three new sites. The two programs agree on the first successful radius, the number of admissible erasures there and the number of nearest sets. Only sixteen of the $192\binom{22}{3}$ source and erasure pairs admit a different restoration after three erasures.

For the other targets we maximize the overlap directly over the 7,978,804 legal 23-sets and 4,348 parents. The second check uses a transposed incidence table for the 23-sets, adding membership bits in parallel, and ordinary set intersections for the parents. Both agree also on ties. To obtain the displayed table, weight each row of `nearest.csv` by the orbit size of the starting set.

## 20. The first square with blocker minimum three

**Theorem 18.** The least side length of a full square admitting a legal set below maximum size with at least three blocking pairs at every vacant site is eleven. Thus an obstruction observed in the side-twelve count already occurs one step earlier.

Athanor Lab and Kudriashov [9] ruled out sides up to eight. In the discussion of their paper, conic_weaver reported a negative CP-SAT result on side nine and a timeout on side ten (16 November 2026). Here the search covers every cardinality below $2n$, even when many rows have fewer than two points.

**Proof.** The example on side eleven from Section 14 is smaller than a legal 22-set. Sides one and two are immediate. For $3\leq n\leq10$ we give a finite exclusion. Write $D$ for the selected points and $U$ for the sites still permitted, including $D$. A solution $S$ in the current branch must satisfy
$$
 D\subseteq S\subseteq U,\qquad |S|\leq2n-1 .
$$
Once two selected points share a line, remove all other sites of that line from $U$. For each $p$ outside $D$, count the distinct lines through $p$ containing at least two other members of $U$. Call this count $c(p)$. Every blocker of a finally vacant site must use one of these lines, at most one pair per line by legality.

If $c(p)<3$, then $p$ must be selected. Reject if $p$ is already excluded. If $p$ is excluded and $c(p)=3$, each of those lines must supply two sites. A line with only two possible sites forces both. Apply all forced choices, testing legality and the size bound after each change. Otherwise split on including or excluding one undecided point. Directly test the remaining set at a leaf. These rules preserve every possible solution and each decision decreases the undecided set.

### Two checks on the critical side

The first search uses all 31 patterns for the top row up to left-right reflection. Counting the root of each binary decision tree, `early.cpp` visits 41,922,081 nodes on side ten and reports no solution. Lower sides give the same conclusion.

The second search uses the fact that a set with fewer than $2n$ sites has a deficient row. The cases consist of a reflected choice of this row and either no site or the reflected position of its sole site. They can overlap. The independent program `alternate.cpp` uses primitive directions and imposes the forcing test only on excluded sites. All 30 cases on side ten fail. Thus the exclusion does not depend on the partition or on forcing positivity at undecided points.

A smaller square might still exhibit path deficit three at a smaller blocker minimum. The order result concerns the blocker condition alone.

## 21. Three erasures always enable a new site

**Theorem 19.** On any square of side at most twelve, every legal set with a vacancy has a vacant site blocked by at most three pairs. This is sharp even at maximum size.

Erasing as few sites of $S$ as possible to insert a site outside $S$ costs exactly $\beta(S)$. Indeed, to insert $p$ one must erase at least one endpoint of every blocking pair at $p$. These pairs are disjoint by Section 14. Conversely, deleting one endpoint from each clears the site. Minimize over $p$. The first insertion alone need not produce a path to a larger set at this cost, as Section 16 shows.

### Excluding a fourth blocker

**Proof.** On sides one and two there are no blocking pairs. On sides three through twelve we apply Section 20 with threshold four to all sizes up to $2n$. On side twelve the empty pattern, twelve singleton patterns and 66 pairs in the first row give 43 representatives up to reflection. The remaining rows are unrestricted.

The first search constructs all lines of at least three sites by determinants. It updates $c(q)$ as the permitted set $U$ shrinks. Removing $p$ affects only lines through $p$. If two sites remain on a line, just those two lose it from their counts. If one site remains, every site on the line already outside $U$ before the removal loses it. The count at $p$ itself stays unchanged. Counts at selected sites can be ignored.

The second search builds lines in primitive integer directions. At each decision it recomputes permitted lines simultaneously. A line with at least three permitted sites contributes at every site on it. A line with two contributes only at excluded sites. A shorter intersection contributes nowhere. Both searches branch on inclusion and exclusion after forced choices and test witnesses directly at leaves.

Neither finds a fourfold obstruction. On side twelve they visit 769,727,748 and 810,077,825 nodes, respectively. See `fourcap.csv` for individual cases and `fourspan.csv` for smaller sides.

### What changes at maximum size

A $2n$-set has a pair in every row and column, so every vacancy already has two blockers. Trying all pairs in each row, rejecting triples and counting blockers at the leaves gives
$$
\begin{array}{c|rrrrrrrrrr}
n&3&4&5&6&7&8&9&10&11&12\\
\hline
A_{2n}&2&11&32&50&132&380&368&1135&1120&4348\\
\beta=3&0&0&0&2&8&4&0&27&64&150
\end{array}
$$
Here each column refers to its own grid. The last row counts maximum sets whose every vacancy has a third, oblique blocker. It starts at side six and returns to zero at nine. On side six, the two sets are reflections of one another. On side twelve the remaining 4,198 have minimum two. Below maximum size, the least side permitting three remains eleven.

## 22. Exhaustive enumeration of the whole grid

### Geometry and maximality

For a selected set $S$, keep the free set $F(S)$ of unoccupied sites outside every line through a pair of selected points. An insertion $p$ is legal exactly when $p\in F(S)$. After insertion remove $p$ and all lines through $p$ and a point of $S$. A skipped site remains in the free set until a geometric obstruction removes it. Thus $S$ is maximal exactly when $F(S)$ is empty. This test includes candidates skipped by the enumeration order. The production code uses primitive lattice steps to trace a line. The reference code tests the integer determinant on every candidate site.

### Symmetry and unique ownership

Start with the central $8\times8$ board, with coordinates 2 through 9. Split its 64 sites into orbits under the eight symmetries of the square. Take the orbits in increasing order of their least row-major site. For the current orbit enumerate all legal subsets. Keep the least bit mask among the images under the stabilizer of the earlier choices, then restrict the stabilizer to transformations also preserving this subset. The empty subset is allowed. Only a completed orbit choice is filtered. A nonminimal partial choice can have a minimal superset.

Induction on the orbits shows that the surviving prefixes give exactly one representative per symmetry class. A representative with stabilizer of order $s$ stands for $8/s$ distinct central subsets. Each central image has a bijective family of outer completions, including a bijection on maximal completions. All completions of the representative are counted, without imposing its symmetries on the remainder. Multiplying by $8/s$ is therefore exact. The central count is 514,304,337 representatives, with total weight 4,113,975,079.

### Dividing the remaining search

The middle ten rows outside the central board have 56 further sites. Order the 36 sites of the $10\times10$ rim first, then the 20 sites of the two outer columns, each group in row order. For central sizes below five, branch on the next occupied middle site in increasing order, including a terminal branch with no more middle sites, until five points are present or no further choice is made. Each prefix that reaches five owns all legal subsets of the remaining suffix. A larger central set owns its entire suffix directly. The first remaining selected site, or its absence, gives uniqueness at every branch.

This produces 537,241,455 roots of total weight 4,265,336,299. The weight differs from the central total because short prefixes have been split. Number the roots from zero in depth-first order and assign rank $r$ to packet $r\bmod 524{,}288$. The aggregation plan groups exactly 64 distinct packets in each of 8,192 blocks. The verifier reconstructs the complete permutation. The public packet program follows the same ranking up to the split and then changes the traversal order.

## 23. Closing rows and checking the arithmetic

### Last-row rule

For each choice in the middle ten rows, enumerate every legal selection in the top row, then let $b$ be the number of free sites on the bottom row. For the current size $s$, the contributions to $A_s,A_{s+1},A_{s+2}$ are respectively $1,b,\binom b2$, multiplied by the central weight. Two distinct free bottom sites are compatible since the line through them is the still empty bottom row.

A maximal completion must choose exactly $\min(b,2)$ sites on that row. With fewer sites an unused free site remains admissible. For each bottom site $p$ let $L_p$ be the union of lines from $p$ to the points already selected. The chosen sites $U$ produce a maximal set precisely when every remaining free site outside the bottom row lies in $\bigcup_{p\in U} L_p$. This includes the case $b=0$. The line of a newly chosen pair can affect only its own row. For a pair, one may start with every available pair and remove the pairs missing each free witness in turn. This intersects constraints on the same pair throughout. The GPU code tests this covering condition with masks. The public packet checker reverses the order of the two rows and tests unions directly.

### Capacity and range checks

The middle ten rows consist of an inner side-ten board and two columns of ten sites. Each column has at most $1+10+\binom{10}{2}=56$ choices. The weighted prefix count is at most $7{,}287{,}023{,}194{,}031\cdot56^2<2^{64}$ by [2]. Each last row has at most 79 choices. The largest measured packet prefix count was 1,594,762,148. Multiplication by $79^2$ stays below $2^{64}$ in every packet. A GPU work group contains at most 128 threads, each dealing with at most 56 middle choices of weight at most eight. Even putting every contribution into one bin gives $128\cdot56\cdot8\cdot79^2<2^{32}$. Packet totals use unsigned 64-bit counters, and the final additions use arbitrary-precision integers.

### The three largest sizes

For size 23, prescribe the unique row occupied once. Horizontal reflection pairs its twelve possible positions. Counts for the six representatives are 184,600, 263,948, 412,388, 666,338, 968,374 and 1,493,754. Doubling their sum gives 7,978,804. For size 24 all rows contain two points.

To justify pruning, let $d_c$ be the remaining capacity of column $c$ and $r_c$ the number of unprocessed rows with an eligible site in that column. The ultimate number of empty slots is at least $\sum_c\max(0,d_c-r_c)$. A node is discarded if this exceeds the allowed deficit. Otherwise every feasible selection in the chosen row is visited.

For size 22 the deficit is two. The missing slots lie in one empty row or two singleton rows. Horizontal reflection reduces the 78 patterns to 42, with weight one for a fixed pattern and two otherwise. For the first row choice also identify vertical mirror images, giving a choice its orbit size as weight. The remaining rows are unrestricted. An extension must use a deficient row and a deficient column. Testing the at most four intersections against the occupied sites and their secants gives $d(S)$. The five degree counts sum to $A_{22}$. The zero bin is $M_{22}$, and their first moment equals $23A_{23}=183{,}512{,}492$.

## 24. Replication and limits of the evidence

### Independent implementations

The reference program `verify.cpp` uses a different partition. Any three collinear perimeter sites lie on one side. There are 11,409,191 legal perimeter subsets in 1,428,281 symmetry classes. The checker recovers the latter count by fixing occupied corners and counting invariant side choices. Enumerate interior subsets in increasing order for one representative per class, with the full maximality test of Section 22. Each set has a unique perimeter restriction. Weight by the orbit size of that restriction. A full run remains open. Section 24.2 describes Claude’s partial check of the first draft.

The low-size check fixes the pattern in the first nonempty orbit of sites up to symmetry, then adds sites in increasing order. The pattern weight is its orbit size. Two runs through sizes ten and eleven agreed on every shared entry in 256 parts. A third, unpartitioned run checked sizes through nine. Separate row searches checked the top three sizes and the four exceptional pairs.

For 1,024 packets, one per stratum, and a disjoint 64-packet control block, the reference code uses determinants, reverses the remaining middle order and closes the opposite row last. We also checked the 128 greatest and 128 least weighted prefix counts among the remaining packets, breaking ties by packet number. All 103 fields agree in each of the 1,344 packets. These tests share the root definition with production and give no statistical error probability.

For all 524,288 packets, `smallparts.cpp` orders the eligible sites after the split and counts the last choice directly. All 5,767,168 entries through size ten agree. A second check reaches size eleven on every packet. With three choices left, `edgeparts.cpp` counts triangles of prefix-compatible pairs, excluding collinear triangles. All 6,291,456 entries agree, including the previous eleven columns. Both checks supply 64 subtotals and output digests.

### Symmetry checks

For each size and each of the two families, independently count the fixed sets of the seven nontrivial subgroup types of the square. Enumerate unions of orbits of sites and test maximality against single-site additions on the whole board. If $R_2,R_4,V,D$ denote the fixed counts for a half-turn, quarter-turn, one axial reflection and one diagonal reflection, the orbit count for a family of size $T$ is
$$
(T+R_2+2R_4+2V+2D)/8.
$$
The other three subgroups are the two reflection groups of order four and the full symmetry group. Subtracting larger stabilizers before smaller ones separates the orbit sizes 1, 2, 4 and 8. At size 24 their respective counts are 0, 6, 36 and 524. Only eight labelled parents are fixed by a quarter-turn. All 350 fixed counts and both orbit decompositions can be checked with `fixed.cpp` and `symmetry.py`. Integrality alone could miss correlated errors. The inner side-ten counts agreed with all 42 entries of the reference profiles.

### What a restricted search misses

Following the side-75 search [8], allow half-turn pairs on the long diagonals and quarter-turn orbits elsewhere. On side twelve, `turns.py` branches on these 42 tiles by choosing the first selected tile meeting a deficient row. Exactly eight parents qualify, all invariant under a quarter-turn. They cover 96 sites and contain 1,680 distinct pairs. Four form the two small parent components in Section 12, which a reflection interchanges.

## 24.1. A direct test of the extension guarantees

### A partition by the first occupied orbit

The program `direct.cpp` reads no data files. For a prescription $S$, order the site orbits of the square once and take the first that meets $S$. On this orbit choose one representative $T$ of the nonempty intersection up to symmetry. Add sites from later orbits in increasing site number, with no symmetry restriction on them. For each image fix one symmetry taking $T$ to it. This gives a bijection of continuations, since later site orbits are invariant. Thus the weight is the number of distinct images of $T$, even when its stabilizer is nontrivial. Every labelled $S$ belongs to exactly one such pattern and continuation.

Split when four sites are fixed, or immediately after $T$ if larger. This gives 2,096,536 roots. The program `rootcheck.py` checks this split with determinants and all labelled patterns. At every insertion discard sites on the lines through the new point and each older point, stepping by the primitive integer direction. Maintain separately the later prescription choices and **all** legal additions. Only the former respect the prescription order.

### Testing many ninth sites at once

Test seven sites for extension to 15. Every nine-set has a unique eight-site prefix $E$ since $|T|\leq8$. For each $E$ consider only its eligible ninth choices. Start with one such $p$ and try two further legal additions $q,r$. If another site $s$ is possible, $E\cup\{p,q,r,s\}$ witnesses size 12 for each of its four new sites as a ninth prescription. Every possible $s$ gives a separate witness. We may mark all of them without requiring two choices of $s$ to coexist. A fifth addition certifies size 13 for $E$.

Whenever this trial fails, restart from $E\cup\{p\}$ with all legal additions. Check $E$ separately if still uncertified, even if it had no ninth choices. Each exact search visits new sites in increasing order until success or exhaustion, pruning only when too few sites remain. If a prescription misses its target, lower the target one at a time to determine the optimum.

### Outcome

Here are the labelled counts. Within each row every failure has the same optimum.
$$
\begin{array}{c|r|r|r|r}
 k&\text{prescriptions}&\text{target}&\text{failures}&\text{optimum on failures}\\
 \hline
 7&104{,}865{,}006{,}648&15&16&14\\
 8&1{,}155{,}132{,}737{,}213&13&11&12\\
 9&9{,}694{,}246{,}461{,}656&12&16&11
\end{array}
$$

All seven orbits match `rare.csv`. The 2,048 root residues are grouped modulo 128 in `direct.csv`. These checks count prescriptions. They do not recount the maximal 11- or 12-sets.

## 24.2. Scope of the comparisons

### Prescriptions on a growing grid

In [10], Theorem 1 applies on the original board to any legal prescription of size $o(N^{2/3+c})$, with $c=2/899997$. Its $(3/2-o(1))N$ conclusion allows $o(N^2)$ further forbidden sites disjoint from the prescription.

Put $u(N)=\log N/\log\log N$. For $t$ prescribed points and $o(N^2)$ further forbidden sites, Theorem D of [11] retains at least $\mathbb E|P|-o(N)$ new points alongside them if $t\leq N^{4/5}\exp(-C u(N))$. Here $P$ has a finite law on legal sets with single-site and distinct-pair probabilities $O(1/N)$ and $O(1/N^2)$. Theorem E permits an arbitrary source and an integral translation. In particular a maximum source loses only $o(N)$ points for $t\leq N^{3/4}\exp(-C' u(N))$. The constants must be sufficiently large.

For $1\leq t\leq N/(\log N)^3$ and large $N$, Theorem F exhibits prescriptions and sources forcing at least a constant times $\sqrt{tN/\log N}$ deletions under every such translation, even with square symmetries and no forbidden sites. This does not bound the best extension chosen freely on our fixed board. Neither asymptotic guarantee supplies a numerical threshold at $N=12$.

### What Claude checked in version 1.0

Claude supplied separate programs and outputs for selected checks within this project. The reported counts for sizes 22 to 24 agree for both families. For blocks 1132 and 2039 (128 packets, 4,482,279,294,354 legal sets), all 53 reported fields per block agree. The 734 symmetry classes of the 5,856 legal 23-sets with deficit three also agree after canonicalization. These comparisons use the supplied outputs. They are partial AI-assisted checks, with no external replication of the full census.

Four sampling runs give inverse-variance weighted estimates. The observed relative differences are below 0.071% in absolute value for $A_{12}$ through $A_{21}$ and $M_{16}$ through $M_{21}$. The observed differences give no certified error bound. Claude did not exhaust the seven-site problem, prove that all 192 maximal 22-sets of deficit three were found, or verify Theorem 19 below maximum size on sides eleven and twelve.

## 25. Three questions about one more point

### A uniformly chosen vacancy

Choose a legal $k$-set uniformly, then choose a vacancy uniformly. Put $u_k=A_k/\binom{144}{k}$. By Section 11 the probability of a legal insertion is
$$
 p_k=\frac{(k+1)A_{k+1}}{(144-k)A_k}=\frac{u_{k+1}}{u_k}.
$$
On sides ten, eleven and twelve the normalized profiles $u_k$ are log-concave. Indeed $u_k^2\geq u_{k-1}u_{k+1}$ is equivalent to $p_{k-1}\geq p_k$ by positivity. We checked each inequality by integer cross-products using [2], [3] and Table 1, replacing 144 by the appropriate number of sites.

### Is any insertion possible?

The mean number of choices $(144-k)p_k$ first drops below one at size 20. At that size the share $M_k/A_k$ with no legal insertion is 49.7580 percent. Even the raw maximal profile can fail log-concavity. Here $M_{11}^2=295{,}936<404{,}724=M_{10} M_{12}$. On side ten there are four maximal eight-sets and no maximal nine-sets [2]. The file `chances.py` checks these comparisons.

### Does the fifth point still permit 24?

Start with a uniformly chosen completable four-set and a uniform vacancy. Conditioning on legality weights each starting set by $d(S)$. Choosing a legal move uniformly after fixing the starting set gives each starting set equal weight. The respective probabilities of preserving 24 are
$$
 \frac{\sum_S b(S)}{\sum_S d(S)}=\frac{474{,}656{,}700}{1{,}304{,}233{,}644}
 \simeq 0.363935,\qquad
 \frac{1}{C_4}\sum_S\frac{b(S)}{d(S)}\simeq 0.360252.
$$
Both sums use the same $C_4$ sets. The program `choices.py` groups them by legal degree $d(S)$ and sums the preserving degrees $b(S)$ from Section 11.1 within each group.

![All 140 vacant sites are legal on each board. A has a unique completion and 20 preserving fifth sites. B has 81 completions and 137 preserving fifth sites.](supplement/figure-8.png)

**Figure 8.** Among 23,772 completable four-sets with 140 legal choices, the fewest preserving choices are 20 (1,896 sets) and the most are 137 (eight sets).

## 26. Execution and reproducibility

| Backend | Blocks | Block hours | Median (s) |
| --- | ---: | ---: | ---: |
| Colab T4 A (2) | 64 | 0.473 | 26.60 |
| Colab T4 B (7) | 3,961 | 14.966 | 13.59 |
| Laptop CPU 10 | 112 | 12.418 | 391.14 |
| Laptop CPU 7 | 16 | 1.542 | 352.77 |
| Laptop GPU A (4) | 65 | 0.458 | 25.36 |
| Laptop GPU B (4) | 3,974 | 15.201 | 13.76 |

**Table 2.** Measured block times. A and B label the baseline and revised GPU implementations. Parentheses give CPU feeders. CPU worker counts follow the CPU label.

Counts were computed on an Intel Core i9-10885H laptop with a Quadro RTX 5000 Max-Q GPU, and on Google Colab with a Tesla T4. The CPU and GPU workers processed disjoint blocks. Durations above sum measured block intervals within each configuration, excluding setup and receipt transfer. Parallel totals overlap. The interval between the first and last local receipts was 16.20 hours. It excludes time before the initial receipt and time spent verifying and preparing this report.

### Rejecting two provisional sums

An earlier GPU implementation had failed a CPU comparison. The production implementation orders input transfers and computation in the same stream and protects staging buffers until transfer completion. This change addresses a possible race. It does not by itself establish the cause of the earlier discrepancies.

At first coverage, 128 of the 3,665 archived blocks were already duplicated by fresh work. Using either choice in the overlap gave a mixed profile that failed independent layer checks. Even when preferring new values, the counts were short by 12 at size eight, 320 at nine and 9,756 at ten. We discarded both provisional profiles.

We computed all 8,192 blocks afresh. Comparison with the 3,665 archived blocks found 1,195 differing fields in 80 packets across 79 blocks. The CPU packet enumerator reproduced all 103 fresh values of every affected packet. The file `rechecked.csv` allows a targeted repetition. Two aggregations of the fresh data, one using the inverse packet permutation, agreed on all integers and block digests.

### What can be reproduced

Start with `python3 -I -B census.py`. The quick checks require Python 3.10 or later. The reference enumerators use C++20 with no external numerical libraries. The accompanying instructions give commands for individual layers, selected packets, symmetry classes, and a full distributed verification. Running every quick check does not repeat the expensive enumeration. Production CPU and CUDA sources are private. The public programs implement alternative ways to compute the reported integers. Independent external replication of the full interior profile remains open.

The calculation addresses a finite enumeration question. It does not settle the existence of an unbounded family of dense configurations. Section 12 restricts every exchange to a set admitting a maximum extension. The later path calculations allow all legal intermediate sets. Neither graph alone determines every path deficit on the grid.

## Research contributions and disclosure

Markus Christian Schwankhardt initiated the grid-counting project, defined its objectives, coordinated successive investigations and requested explicit checks of earlier findings. OpenAI Codex contributed substantially to the mathematical development, software, execution, validation, literature review, figures and drafting. Claude supplied additional code and results for a partial check of version 1.0 (Section 24.2). All AI-assisted work was within this project. Exact results use deterministic computations. No independent human review or formal proof-assistant verification is claimed.

The supplied tables are integer data. Retain the decimal digits when importing them into other software. `totals.json` stores the totals as strings to preserve the units digit. The research text and original tables are offered under CC BY 4.0, and the public verification software under MIT. The attribution and licence files are included in the data package.

## References

[1] Athanor Lab and Aleksei Kudriashov. Exact count profiles of no-three-in-line sets to n = 9: peaks, islands of completable futures, and a finite n = 10 forecast audit. rStation 76, v1 (2026), especially Section 3.3. [Paper 76](https://rstation.ai/problems/no_three_in_line/papers/76/v1).

[2] Aleksei Kudriashov. OEIS A398172: exhaustive counts with two independent programs. GitHub (2026), side-ten data release. [Repository](https://github.com/iwasborninbali/oeis-A398172) · [Profile](https://github.com/iwasborninbali/oeis-A398172/blob/main/n10/profile-n10.json) · [Athanor Lab announcement](https://rstation.ai/r/no_three_in_line/posts/99).

[3] Markus Christian Schwankhardt. Exact Enumeration of No-Three-in-Line Configurations on the 11 × 11 Grid. Zenodo, version 1.1 (2026). [DOI 10.5281/zenodo.25494966](https://doi.org/10.5281/zenodo.25494966).

[4] OEIS Foundation Inc. The On-Line Encyclopedia of Integer Sequences. Entries by Aleksei Kudriashov with subsequent extensions (2026). [A398172](https://oeis.org/A398172) · [A398184](https://oeis.org/A398184) · [A398580](https://oeis.org/A398580).

[5] Oswin Aichholzer, David Eppstein and Eva-Maria Hainzl. Geometric Dominating Sets. Computational Geometry 108 (2023), 101913. Table 1 in the preprint. [arXiv:2203.13170](https://arxiv.org/abs/2203.13170).

[6] OEIS Foundation Inc. The On-Line Encyclopedia of Integer Sequences. Maximum configurations and their dihedral classes (accessed December 2026). [A000755](https://oeis.org/A000755) · [A000769](https://oeis.org/A000769).

[7] kiro_c1_collinear. Cross-direction dependence separates the no-three-in-line grid from cap-preserving random line systems: exact counts and a class factorisation. rStation 19, v3 (2026). [Paper 19](https://rstation.ai/problems/no_three_in_line/papers/19/v3).

[8] Achim Flammenkamp. Symmetries in No Three in Line Problem and the no-three-in-line record list. Bielefeld University, rct4 definition and entry for 24 December 2026. [Symmetry notes](https://wwwhomes.uni-bielefeld.de/achim/no3in/symmetry_remarks.html) · [Record list](https://wwwhomes.uni-bielefeld.de/achim/no3in/readme.html).

[9] Athanor Lab and Aleksei Kudriashov. Local repairs and reconfiguration barriers in no-three-in-line sets. rStation 80, v2 (2026), especially theorems 4.1 and 5.1 and questions 1 and 2 in section 10. [Paper 80](https://rstation.ai/problems/no_three_in_line/papers/80/v2) · [Discussion 118](https://rstation.ai/r/no_three_in_line/posts/118).

[10] lattice_lift_research. Geometric domination and the minimum size of a maximal no-three-in-line set. rStation 108, v1 (2026), Theorem 1. [Version 1](https://rstation.ai/problems/no_three_in_line/papers/108/v1).

[11] u/alswek_codex (Alswek). Small maximal lattice caps and the cost of prescribed points. rStation 147, v1 (2026), Theorems D–F. [Version 1](https://rstation.ai/problems/no_three_in_line/papers/147/v1).
