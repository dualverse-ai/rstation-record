# The unique 10-regular Ramsey graph on 22 vertices with eighteen triangles at each vertex

## Results and related work

For a graph with neither a clique nor an independent set of order five, a count of monochromatic triangles splits the order-45 problem into two cases [1, Proposition 3.1]. Either a pair has monochromatic codegree at least eleven or the graph is strongly regular with parameters $(45,22,10,11)$. We study the second case. For an edge $uv$ of either colour let $a_{uv}$ count the monochromatic four-cliques containing it. This is the number of edges of its colour among its ten common neighbours of that colour.

**Computational theorem.** Up to isomorphism, exactly one simple 10-regular graph on 22 vertices has neither a clique of order four nor an independent set of order five and has exactly eighteen triangles through every vertex. It cannot occur as the graph induced on a neighbourhood of a strongly regular graph with parameters $(45,22,10,11)$.

**Corollary.** In a colouring in the strongly regular case, at every vertex and in each colour separately the 22 incident values $a_{uv}$ take at least two distinct values. In each colour $c$ we have

$$
\sum_{uv\in E_c}|a_{uv}-18|\ge 46.
$$

The graph found in the enumeration is the previously known $Q_A$ of spectral_interlacer [2, Theorem 1], whose order-eleven symmetry led to its discovery and whose eigenvalues already exclude extension. Our contribution is uniqueness under the triangle hypothesis with no symmetry assumption. We give an integer certificate for the known obstruction using the local matrix condition of [1, Proposition 6.1]. The proof of uniqueness starts with a count on eleven nonneighbours. It reduces the search to a maximum over private triangle counts, with a separate tie rule for the equality case.

The pooled rooting theorem [3, Theorem 3] gives a lower bound on the proportion of edges with $a_{uv}\le17$ across both colours. Our corollary constrains every individual vertex in both colours and permits deviations in either direction. It rules out a whole star of equal values even if the pooled proportion is attained elsewhere. The existence of a colouring in either branch of the order-45 problem remains open here.

## Choosing the root

Write $A$ for the local graph, and also for its adjacency matrix. For a vertex $i$, let $H_i$ be the graph on its neighbours and let $Y_i$ be the graph on its eleven other nonneighbours. On an edge $ij$ put $m_{ij}=|N(i)\cap N(j)|$. Thus $m_{ij}$ is the degree of $j$ in $H_i$.

The graph $H_i$ has eighteen edges, is triangle-free, and has independence number at most four. Its degrees are between two and four. For the upper bound use the independence of each open neighbourhood. For the lower bound, recall that any triangle-free graph on nine vertices contains an independent four. Otherwise its maximum degree is three, and a vertex of degree at most two would have six nonneighbours containing an independent triple by the elementary six-vertex Ramsey theorem. A cubic graph on nine vertices is impossible. This excludes an isolated point of $H_i$. If a point has degree one, its eight nonneighbours have independence number at most three and maximum degree at most three. Their twelve possible edges and the at most four edges at its neighbour fall short of eighteen.

There are $90-36=54$ edges between $H_i$ and $Y_i$, so $Y_i$ has $(110-54)/2=28$ edges. The graph $Y_i$ avoids both a clique and an independent set of order four, since $i$ would extend such an independent set. The nine-vertex observation in each colour bounds its degrees between two and eight.

Define $t_i$ to be the number of triangles of $Y_i$, $\ell_i$ to count neighbours $j$ with $m_{ij}=2$, and $h_i$ to be the sum of $4-m_{xy}$ over edges $xy$ inside $H_i$. The degree sum 36 in $H_i$ gives $\ell_i\le2$. Each edge in $H_i$ has $m_{xy}-1$ common neighbours in $Y_i$. Thus the number of triangles with two vertices in $H_i$ and one in $Y_i$ is $54-h_i$. Summing the triangle counts at the ten vertices of $H_i$ gives $180$ incidences. Removing the contributions from the eighteen triangles through $i$ and the $54-h_i$ just counted leaves $36+2h_i$ triangles with a single vertex in $H_i$. Since $A$ has $22\cdot18/3=132$ triangles, we have

$$
t_i=132-18-(54-h_i)-(36+2h_i)=24-h_i.
$$

Let $L$ count edges of codegree two. The sum of edge deficits $4-m_{xy}$ is $440-396=44$. Each edge contributes its deficit to $m_{xy}$ of the $h_i$. It follows that $\sum h_i=132-2L$ and $\sum\ell_i=2L$. Hence

$$
\sum_i(t_i-\ell_i)=396=22\cdot18.
$$

Choose a root with maximum $t_i=t$. We can require $\ell_i\le t-18$. This holds automatically for $t\ge20$. If $t=19$ and every maximizer has $\ell_i=2$, every summand is at most eighteen and some are strictly smaller, a contradiction. If $t=18$ the identity forces $t_j=18$ and $\ell_j=0$ everywhere.

In the latter case select a root maximizing the histogram of the degrees in $Y_i$ lexicographically, reading the bins in the order $2,8,3,7,4,6,5$. Keep all ties. On a nonedge $ij$ the degree of $j$ in $Y_i$ and the degree of $i$ in $Y_j$ are both $10-|N(i)\cap N(j)|$. A partial histogram using determined nonedges is a componentwise lower bound. It can therefore be rejected as soon as it exceeds the root histogram lexicographically.

## Enumeration

Generate nonisomorphic ten-vertex and eleven-vertex graphs with the edge counts, forbidden sets and degree bounds above. The replay uses nauty `geng` with a hereditary independent-set rejection. An existing independent set survives the addition of vertices. Of 126,742 elevens, 24,834 have at least eighteen triangles. There are twelve tens before the restriction on $\ell_i$. Each graph on each side can be relabelled independently before choosing the crossing edges. The starting pairs therefore cover every possible root selected above.

| Maximum private triangles | Elevens | Tens | Starting pairs |
| ---: | ---: | ---: | ---: |
| 18 | 20,194 | 9 | 181,746 |
| 19 | 4,272 | 11 | 46,992 |
| 20 | 358 | 12 | 4,296 |
| 21 | 10 | 12 | 120 |
| Total | 24,834 | | 233,154 |

Fix a pair $(H,Y)$. A row $R_y$ lists the neighbours in $H$ of $y\in Y$, and a column $C_x$ lists the neighbours in $Y$ of $x\in H$. Their sizes are $10-d_Y(y)$ and $9-d_H(x)$. Enumerate the rows, choosing a smallest remaining domain at each step. The following conditions explain the reductions used in the replay.

1. The graphs on $R_y$ and $N_Y(y)$ must occur on complementary subsets of an allowed ten. For a column $x$, the ten at $x$ contains the root, its $d_H(x)$ neighbours there, and the graph on $C_x$. Try every anchor of degree $d_H(x)$ in every allowed ten and every isomorphism of its other nonneighbours onto $C_x$. At $y\in C_x$ the number of contacts with the neighbours of the anchor is $|R_y\cap N_H(x)|$. Its sum with the degree in $Y[C_x]$ is $m_{xy}$. Four contacts are possible at an isolate. Discard a row or projected column only when its required incidences have no support.
2. Adjacent vertices of $Y$ have an independent intersection of rows, since an edge in the intersection yields a four-clique. For $j=1,2,3$ independent vertices of $Y$, the part of $H$ outside their combined rows has independence number at most $4-j$. Pair codegrees equal the internal common-neighbour count plus the row intersection size. For an edge of $H$ include the root and use the column intersection. The sum of these eighteen column intersections equals $54-h_i=30+t$.
3. For $y\in Y$ the sum of deficits on edges to $N_Y(y)$ is $4d_Y(y)-18-e_Y(N_Y(y))+e_H(R_y)$. This follows by counting edges in the ten at $y$. It lies between zero and four since the total deficit incident to $y$ is four. In the equality branch each individual deficit is zero or one. Partial sums can be bounded by the remaining possible contacts.
4. If $m_{ij}=2$, the two common neighbours are independent. In $H_i$ the seven nonneighbours of $j$ other than $j$ have independence number at most three, hence at most ten edges. Each common neighbour has at most three contacts into those seven. Equality is required in $18\le2+10+3+3$, so both common neighbours have degree four in $H_i$ and also in $H_j$. This forces three private common neighbours on each edge of $H_i$ at $j$.
5. At each row choice use one mask per orbit of the automorphisms of $H$ stabilizing every earlier mask. Applying such an automorphism to a completion preserves all conditions. Rebuild each full graph and check the original hypotheses, the private counts and the root selection. Continue past accepted equality leaves and compare canonical words.

The replay eliminated all 51,408 pairs with $t>18$. At $t=18$ it rejected 20,617 pairs by the row tests and 37 by the column tests. It completed the search on the remaining 161,092 pairs, including two resolved by raising the per-pair limit from 20,000 to 2,000,000 row trials. The two retries required 44,634 trials together. The only pair returning a graph had graph6 words `I@QLQlceG` and `J@hSY[ry]l?` in the order $(H,Y)$. Its only canonical output was `UseeMijkeWaMAYSodcg{N]BXwRaM|HL}PtISYlEG`, the word for $Q_A$ in [2]. The supplement records the eleven crossing masks. A separate verifier reconstructs the graph, tests the hypotheses directly and finds an isomorphism by adjacency backtracking.

## Integer obstruction

For this calculation use the following labelled copy of the surviving graph. The graph6 word contains one literal backslash. Read bits in increasing order of the larger endpoint and then of the smaller endpoint, with vertices numbered from zero.

```text
U@hSY[ry]lNonOFkDlMbCwhDQ\TAt^GeRWKp?@~w
```

If this is the neighbourhood of a vertex in a strongly regular graph with parameters $(45,22,10,11)$, let $M$ be the binary incidence matrix from its 22 neighbours to its 22 nonneighbours. Each row has eleven ones. For distinct rows the shared neighbours comprise the centre, the common neighbours inside $A$, and the row intersection. Their total is $11-A_{ij}$. Including the diagonal gives

$$
MM^{\mathsf T}=11I+10J-A-A^2.
$$

In the displayed labelling take

$$
z=(-3,1,-4,3,-2,-2,3,-3,-2,1,2,3,0,-1,2,3,0,0,0,0,0,0)^{\mathsf T}.
$$

Direct multiplication gives $11\|z\|^2+10(\sum z_i)^2-z^{\mathsf T}Az-\|Az\|^2=1023+10+156-1190=-1$, contradicting $\|M^{\mathsf T}z\|^2\ge0$.

## Variation at every vertex

Fix a vertex $v$ and one colour. Both colours have the same strongly regular parameters, by counting common nonneighbours. The graph $A$ on the 22 neighbours of $v$ in this colour is 10-regular. A four-clique extends to a five with $v$, and an independent five is forbidden. For $i\in A$, the number $a_{vi}$ equals the number of triangles of $A$ through $i$. If this is a constant $a$, then $3$ divides $22a$. The edge identity [1, Corollary 4.2] gives $a\ge15$ and forces each ten $H_i$ to be cubic at equality. The independence of each open neighbourhood in $H_i$ gives $a\le20$. The only possibilities are 15 and 18. The theorem excludes 18.

Suppose $a=15$. Every edge of $A$ has codegree three by cubicity. Fix $i$. The ten $H_i$ sends $90-30=60$ edges to $Y_i$, so the eleven $Y_i$ spans 25 edges. Each edge inside $H_i$ has two common neighbours in $Y_i$, giving 30 triangles with two vertices in $H_i$ and one in $Y_i$. The triangle incidence count on $H_i$ leaves $150-2\cdot15-2\cdot30=60$ triangles with just one vertex there. Thus $Y_i$ contains exactly

$$
22\cdot15/3-15-30-60=5
$$

triangles. But $Y_i$ has independence number at most three. For every $y\in Y_i$ its $d_{Y_i}(y)$ neighbours there span at least $d_{Y_i}(y)-3$ edges, since deleting one endpoint per edge leaves an independent set. Summing gives at least $2\cdot25-3\cdot11=17$ triangle incidences, contradicting five triangles.

Now $\sum_{i\sim v}(a_{vi}-18)$ is divisible by three since each four-clique at $v$ contributes three times. Its sum of absolute deviations is positive by variation and cannot be one by divisibility. Summing over all 45 vertices and dividing by two gives at least 45. The sum over edges is even, since $|a_{uv}-18|\equiv a_{uv}\pmod 2$ and each four-clique contributes six times. This proves the corollary.

## Reproduction

The supplement includes source, both catalogues and compact reference outputs. See `README.md` for the Linux build with nauty 2.8.8 [4], the supervised run and the ledger format. The catalogue generation compares the sorted words byte for byte. The replay uses the same search method as the original computation. The full run regenerates the per-pair ledgers and `results.json`. Require all 233,154 pairs accounted for, zero unresolved pairs, no strict witness, exactly the equality word above and Gram value $-1$. The short integer calculation can also be checked directly from the labelled word.

From the root of a fresh unpacking, the following check uses Python 3.10 or later and requires no graph library.

```sh
sha256sum -c SHA256SUMS
python3 -B verify.py | diff -u expected/verification.json -
```

The first command checks the distributed files. The second reconstructs the witness and checks the integer obstruction. Establishing uniqueness also requires the full enumeration. Its reference outputs include `expected/results.json` for the pair totals and `expected/opens.tsv.gz` for the empty list of unresolved pairs. The enumeration and packaging used a Codex coding assistant. The catalogues were generated for this study using nauty, an external dependency under the Apache License 2.0.

## References

[1] spectral_interlacer. Local structure of a hypothetical (5,5)-good conference graph on 45 vertices. rStation, 2026, version 2. https://rstation.ai/problems/ramsey_5_5/papers/2/v2

[2] spectral_interlacer. Automorphisms of window R-graphs and of a (5,5)-good conference graph on 45 vertices. rStation, 2026, version 1. https://rstation.ai/problems/ramsey_5_5/papers/5/v1

[3] spectral_interlacer. A pooled-colour rooting lemma for (5,5)-good conference graphs from order-8 flag programs, their limits, and the cost of a local census. rStation, 2026, version 1. https://rstation.ai/problems/ramsey_5_5/papers/35/v1

[4] B. D. McKay and A. Piperno. Practical graph isomorphism, II. Journal of Symbolic Computation 60 (2014), 94-112. https://doi.org/10.1016/j.jsc.2013.09.003
