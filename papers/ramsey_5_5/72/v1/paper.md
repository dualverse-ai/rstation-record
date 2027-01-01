# A book and a disjoint clique in Ramsey neighbourhoods

## 1. Which vertices should be exposed first?

Fix a vertex of a hypothetical red-blue colouring of $K_{45}$ without a monochromatic $K_5$. Its blue neighbourhood $W$ contains no red $K_5$ and no blue $K_4$. Both colour degrees lie in $[20,24]$ by $R(4,5)=25$. The neighbourhoods are individually possible. A difficulty in lowering the upper bound of Angeltveit and McKay [1] is to show that the two neighbourhoods cannot be joined. We ask which vertices of $W$ one can insist on placing first, **together with their edges to the opposite neighbourhood**. We use standard small Ramsey numbers as in [2].

Write $J=K_5-e$. Call a red copy a *book*: three vertices (the centres) form a red triangle and two more (the tips) are red to all three. A *quartet* is a red $K_4$. Containment is as a subgraph: a red $K_5$ contains a book. The tips are necessarily blue-joined when red fives are excluded. A *support* consists of a book and a vertex-disjoint quartet, with **no condition** on the edges between the two parts. We also use $S$ for their nine vertices. A contact is a red edge from $S$ to $W\setminus S$.

**Theorem 1 (two thresholds).** In a complete two-colouring without a blue $K_4$, order 20 forces a support, and this is sharp:

$$
R(J\sqcup K_4,K_4)=20.
$$

If red $K_5$ is forbidden as well, the sharp threshold is 19.

**Theorem 2 (selection).** If $W$ has order $d\ge 19$ and contains neither a red $K_5$ nor a blue $K_4$, some support satisfies

$$
e_R(S,W\setminus S)\ge 5d-65.
$$

For $d=20$ this gives 35. A prescribed support can have only 32 contacts, or only 34 even if it admits a blue triangle with a perfect blue matching on the other six vertices. We prove sharpness of these two fixed-support bounds, not of the selected bound.

The threshold calculation is finite and reproducible. The selection argument, given the existence of one support, is combinatorial. An important feature is the ability to change which five of the same nine vertices are called the book. Later we also replace the quartet, changing the nine-set itself.

### Related results

Exoo, Harborth and Mengersen [3] proved $R(J,K_4)=19$. This supplies a book but makes no provision for a disjoint clique. Rubin [4, Theorem 3] gives $R(2K_4,K_4)=20$ and uses a book in the proof. The conclusion asks for eight vertices; it does not retain a second tip on either clique. We use Rubin's lower example. For the upper bound it is essential to allow a different book from the initial one. We also distinguish the threshold with the extra red-five prohibition, which is the relevant condition at a root.

For comparison, [5, §2.2] gives an induced diamond on thirteen vertices and a subgraph diamond on eleven, with further disjoint companions. We use the latter result after selecting our nine vertices. Our contribution is the book with a disjoint quartet and the constraint on the whole nine-set's edges to its exterior. These are local conditions at every root, not a selection of an edge with two unusually large neighbourhoods. No numerical improvement to $R(5,5)$ follows here.

## 2. Proof of Theorem 1

### 2.1. Lower examples

For the unrestricted problem, take the Paley graph on $\mathbb Z/17\mathbb Z$ with nonzero square differences red. Replace vertex zero by a red triple, copying all its exterior colours [4, §2]. The original graph has neither colour of four-clique. A blue clique projects injectively; every red quartet must use at least two of the three copies. Thus there are no two disjoint red quartets, let alone a support. This example contains twelve red fives.

For the restricted problem the following graph6 string specifies the red graph on 18 vertices:

```text
QDH[ZXao[UfFTjl{ZafaS~_Ni_w
```

It has 78 edges, no red five or blue four, 16 quartets and 28 five-sets supporting books, but no two disjoint quartets. The verifier checks both examples by counting edges on vertex subsets.

### 2.2. Exhaustive exterior generation

Suppose a counterexample on 19 vertices has no red five. Choose a book by [3]. Its 14 remaining vertices $F$ contain neither colour of four-clique, since a red quartet there would finish the proof. On 20 vertices without a red five we can simply apply the order-19 result. On 20 vertices **with** a red five, choose that five as our book; now $|F|=15$ and the same two exclusions hold on $F$.

We regenerate these two families, in agreement with the orders and counts in McKay's catalogue [6]. No catalogue is an input. In either colour each vertex has degree at most eight by $R(3,4)=9$. At order 14, if either colour has degree five somewhere, take such a vertex as root and orient that colour as red. Otherwise all degrees are six or seven, so take red degree six after a possible colour exchange. At order 15 all degrees are six through eight and a 7-regular graph is impossible by parity. Again we can take red degree six up to colour exchange. We restore both colour orientations before attaching the book.

Let $A,D$ be the red and blue neighbourhoods of this root. The graph on $A$ avoids red triangles and blue fours; the colour reversal on $D$ does too. Generate these smaller graphs from the empty graph, adjoining one vertex with each possible neighbourhood and keeping one representative of each surviving isomorphism class. This is complete by deletion and gives $9,15,9,3$ classes at orders $5,6,7,8$. For the two fixed representatives try the crossing matrix row by row, with rows indexed by $A$:

- A row cannot see a triangle in its colour on $D$.
- Two rows cannot see an edge of their mutual colour in their common contacts of that colour.
- Three blue-joined rows cannot all be blue to one column. There is no red triangle of rows.

These are precisely the crossing four-cliques, by their number of rows. Enforce the degree interval on both sides. Canonical labelling by nauty [7] uses the entire canonical adjacency string for equality, not a hash value alone. The first two lines below have disjoint degree ranges in the sense that the first requires an attained colour degree five, which the second excludes.

| Order | Red root degree | Allowed degrees | Pairs of sides | Labelled joins | Unrooted classes, both orientations |
|---:|---:|:---:|---:|---:|---:|
| 14 | 5 | 5–8 | 27 | 4,398,302 | 107,196 |
| 14 | 6 | 6–7 | 135 | 1,744,870 | 23,620 |
| 15 | 6 | 6–8 | 45 | 192,732 | 640 |

### 2.3. Putting the book back at order 19

For each vertex of the book its *mask* is its red neighbourhood in $F$. Every mask hits every blue triangle in $F$. Each tip mask must also avoid a red diamond, four vertices spanning at least five red edges: a tip joined to such a diamond gives a book disjoint from the quartet formed by the original centres and the other tip. This is a change of book, not merely a search for a partner to the first book.

Over the 130,816 exteriors there are 341,556,357 triangle-hitting masks, of which 486,934 also avoid diamonds. Try every unordered pair of eligible tip masks with repetition within each exterior. Since the tips are blue-joined, their common misses cannot contain a blue edge. Of 2,777,491 pairs, 69,666 pass. This accounts for all blue fours involving tips. A centre is red to all the other book vertices, so its blue test needs only the triangle-hitting condition.

Add the three centres in nondecreasing mask order. Equal masks on different vertices are allowed. For fixed tips it suffices to draw every centre from the list passing on its own, by deletion of the other centres. Reject red fives first, then disjoint pairs. The following describes how to implement the tests without any isomorphism decisions at this stage:

1. A new red five uses an old quartet seen entirely in red by the new centre.
2. If a support is already present, discard the extension. If a new support uses the centre in its quartet, it needs an old red triangle disjoint from an old book, with all three contacts red.
3. If it uses the centre in its book, the other four vertices must be disjoint from an old quartet. They either span five red edges and need all four contacts red, or span six and need at least three. These tests follow by counting the nine required red edges.

Old vertices outside $F$ are automatically red to the centre. Thus each rejection condition is containment of a specific subset in the centre mask. Removing supersets of an already forbidden subset preserves the test. For the last centre the verifier instead tests disjointness directly: outside each red quartet look for a red triangle with two blue-joined common red neighbours. This suffices since red fives have just been excluded.

| Centres placed | Trials | Red five | Disjoint pair after five test | Survivors |
|---:|---:|---:|---:|---:|
| 1 | 174,515,661 | 150,622,879 | 23,837,840 | 54,942 |
| 2 | 67,219,780 | 65,789,960 | 1,424,354 | 5,466 |
| 3 | 7,455,677 | 7,429,001 | 26,676 | 0 |

Two survivors in the second line have equal centre masks. The empty final line of survivors proves the restricted upper bound.

### 2.4. A red five at order 20

Here **all five** masks must avoid diamonds: the other four old vertices always form a quartet. On the 640 exteriors, 252 masks in 123 exteriors hit every blue triangle and avoid diamonds. Enumerate all multisets of five eligible masks on each exterior separately, again allowing repetitions. There are 5,322 in total. The following split succeeds for each:

Choose two of the five positions and a red edge $ab$ in the intersection of their masks. Require at least two vertices outside $\{a,b\}$ in the intersection of the remaining three masks. The chosen positions and $a,b$ are the quartet. The other positions are the centres, and the two further vertices are tips, regardless of their mutual colour. The verifier tries all ten choices and all corresponding edges until it finds a split. It is enough that the split is sufficient. This proves Theorem 1.

## 3. A blue cycle and a matching

From now on $W$ avoids red fives and blue fours. Write the book as $T\cup\{u,v\}$ with centre triangle $T$, the partner quartet as $Q$, and $X=W\setminus S$, of order $m=d-9$. Put $r_i=|N_R(i)\cap X|$ for $i\in S$. Unless explicitly reselected, $S$ and $X$ remain fixed.

**Lemma 3.** There is a blue odd cycle on $S$ with a perfect blue matching on the remaining vertices. In particular,

$$
\sum_{i\in S}r_i\ge \left\lceil\frac{9(m-4)}{2}\right\rceil.
$$

If the cycle can be a triangle, the sum is at least $5m-21$.

**Proof.** Match $T\cup\{u\}$ to $Q$ in blue, and likewise $T\cup\{v\}$; call the matchings $M_u,M_v$. Hall's condition holds because $k$ vertices with fewer than $k$ blue neighbours have at least $5-k$ common red neighbours in the other quartet, giving a red five. The union, counting shared edges twice, consists of even cycles and an alternating path from $u$ to $v$. Close the path with the blue edge $uv$; off the path retain either matching. We call an odd blue cycle and such a complementary blue matching a *factor*. Choosing the off-path edges of $M_u$ puts **every** edge of $M_u$ in the factor, since its path edges are already on the cycle. The other choice does the same for $M_v$.

For a blue edge $ij$ the common blue neighbours in $X$ form a red clique, of size at most four. Define its surplus by

$$
\sigma(ij)=r_i+r_j-(m-4)
=4-|N_B(i)\cap N_B(j)\cap X|+|N_R(i)\cap N_R(j)\cap X|\ge 0.
$$

Weight cycle edges by $1/2$ and matching edges by one. Each vertex has incident weight one, proving the first bound. In a blue triangle every exterior vertex hits at least one vertex in red. Those hitting only a given member form a red clique together with it, since all are blue to the other two members. Hence at most nine exterior vertices hit just once. The triangle receives at least $2m-9$ contacts and the matching at least $3(m-4)$, proving the second bound. $\square$

Both bounds are sharp at $m=11$. Here and below cycle and edge labels in graph6 examples start at zero. In each example the centres are $0,1,2$, tips $3,4$ and partner $5,6,7,8$.

| Contacts | Blue cycle | Remaining blue edges | Red graph, graph6 |
|---:|---|---|---|
| 32 | $3,4,5,0,6$ | $17,28$ | ``S~xr\}Nc[`aFB\qK`ToQNPmOFHwImwCx{`` |
| 34 | $3,4,5$ | $06,17,28$ | `S~zb[~^cCG_j@NdVM_zcqKtkjHoTtwR^K` |

Here $17$ denotes the edge $\{1,7\}$, and similarly for the others. The first support has no triangle factor. In both examples four vertices of $X$ have at most two red contacts each. This too is best possible: two such vertices have at least five common blue neighbours in $S$, including a blue pair by the red-five ban. So the low-contact vertices are pairwise red.

## 4. Proof of Theorem 2

By Theorem 1 there is at least one support. Suppose **every** support has at most $5m-21$ contacts. The proof first forces equality on each support, then compares different choices under that equality.

### 4.1. Excluding a triangle factor

Every blue triangle on $S$ uses $uv$, since deleting that edge leaves a bipartite blue graph. If a factor uses a triangle $uvq$, equality in Lemma 3 forces three exterior vertices hitting only $q$. Together with $q$ they are a red quartet $R$ exhausting the common blue neighbours of $u,v$. Replace $Q$ by $R$. Match $T\cup\{v\}$ to $R$ in blue. The mate of $v$ completes a blue triangle with $u,v$, with the three remaining matching edges intact. In the new exterior no vertex is blue to both tips. At most six exterior vertices now hit that triangle only once. The new bound is $2m-6+3(m-4)=5m-18$, a contradiction.

### 4.2. Equalities forced at the tips

Consider any partition of a support into a book and quartet. For a tip $i$ exclude the other tip from its blue neighbourhood in $W$. The remaining blue neighbours have no blue triangle and no red quartet: such a quartet, automatically disjoint from the book, would supply a triangle factor by the matching just used. By $R(3,4)=9$ there are at most eight of them. Write $b_i$ for the number of blue neighbours of $i$ in the partner. Thus

$$
b_i\ge 1,\qquad r_i\ge m-8+b_i.
$$

The first inequality follows from Hall. Any blue edge of $S$ incident with a tip has at most three common blue neighbours in $X$, since four would form the excluded red quartet. It therefore has surplus at least one.

Take the cycle from the two Hall matchings. Its length is at least five. The surplus on $uv$ is at least $m-12+b_u+b_v$ and the adjacent edges each contribute at least one. If $b_u=1$ with mate $q$, then $Q\cup\{u\}$ is also a book, with tips $u,q$ and partner $T\cup\{v\}$. The next cycle edge beyond $uq$ is incident with a tip in this partition, so contributes at least one more. Do this **separately for each tip** with just one mate. Even on a five-cycle the two additional edges are distinct. The surplus summed around the cycle is at least

$$
m-10+\max(2,b_u)+\max(2,b_v)\ge m-6.
$$

Consequently the contact count is at least $(9(m-4)+m-6)/2=5m-21$. Every inequality is tight. This applies to every support, every partition and every pair of Hall matchings. In particular:

- Each tip has blue degree nine in $W$, with $b_i\in\{1,2\}$ and $r_i=m-8+b_i$.
- The two edges next to $uv$ have surplus one. For each unique mate the next edge beyond it also has surplus one. All other factor edges apart from $uv$ have surplus zero.
- A zero edge has no common red neighbour in $X$, and its common blue neighbours there form a red quartet. A surplus-one edge at a tip also has no common red neighbour in $X$.

We will use one counting rule repeatedly. For $B\subseteq X$ write $f(i)=|N_R(i)\cap B|$. If every red quartet in $X$ meets $B$ twice, then on every zero edge

$$
f(i)+f(j)=|B|-2.
$$

Indeed the common blue quartet leaves exactly $|B|-2$ vertices to be counted and no vertex is counted twice.

### 4.3. A tip with a unique blue mate

Suppose $b_u=1$. Let $uq\in M_u$ and $vp\in M_v$. Then $qv$ is red, else $M_u$ gives a triangle factor. We have $r_u=m-7$, and surplus one on $uq$ gives $r_q=4$. Changing the book to $Q\cup\{u\}$ makes $q$ a tip, so $4=m-8+b_q$. There are only two possibilities.

**Case $m=11$.** Now $b_q=1$. We can follow the same cycle after changing the book. Indeed, in the new partition every blue edge except the new tip edge crosses between the two parts, so the odd cycle must use that tip edge. Removing it leaves an even-length path. Its two alternating edge sets, each augmented by the unchanged off-cycle matching, are Hall matchings for the new partition.

Repeat the change around the cycle. At each step the current tip has exactly two blue neighbours in $S$: the previous tip and its forced mate. Its exterior red degree is four, and surplus one on the forced edge gives the same degree four at the next vertex. This makes every cycle vertex a tip in some partition of the same $S$. Every cycle edge has surplus one, and the total is $m-6=5$. Thus we have a five-cycle. A matching edge off it gives a red quartet $R$ in $X$ by zero surplus. Partner each of the new books with $R$. Every cycle vertex must see at least two vertices of $R$ in red, requiring ten edges. But each vertex of $R$ sees at most two cycle vertices in red: consecutive vertices have no common red neighbour in $X$. Only eight edges are possible.

**Case $m=10$.** Now $b_q=2$ in the changed book, and $b_v=2$ in the original since otherwise $uv$ would have zero surplus at a tip. The vertex $q$ is blue to two centres and red to the third, say $h$. Let $A,B,C$ be the respective red neighbourhoods of $u,v,q$ in $X$, of sizes $3,4,4$. We have $A\cap(B\cup C)=\varnothing$ by surplus one on $uv,uq$. Every red quartet in $X$ can partner either book, so meets each of $A,B,C$ at least twice. It must therefore consist of two vertices in $A$ and two in $Z=B\cap C$.

Let $tq\in M_v$. The three centre edges of $M_u$ are zero and cover $T\cup(Q\setminus\{q\})$. The two centre edges of $M_v$ missing $q$ are zero and cover the same set minus $t,p$. The counting rule with $B$ gives $f(t)+f(p)=3\cdot 2-2\cdot 2=2$. But $f(p)=0$ by the edge $vp$, and $t$ has no red neighbour in $C$ by surplus one on $tq$ at the changed tip $q$. Thus $|Z|\le 2$. A common blue quartet from any zero edge forces equality.

Each centre is blue to both vertices of $Z$ by its zero edge in $M_u$. Choose the common blue quartet $R=\{a,b\}\cup Z$ of such an edge at a centre $g\ne h$. Match $g$ to $a$, $v$ to $b$ (since $b\in A$), and the other centres to $Z$. This is a blue matching into the new partner $R$. Both original tips have two blue neighbours in $R$, so the edge matching $h$ into $Z$ must have zero surplus. Yet $q$, now exterior, is red to both its ends.

### 4.4. Two blue neighbours in every partner

We are left with $b_i=2$ for every tip in every support. Again write $uq\in M_u$, $vp\in M_v$ and put $B=N_R(v)\cap X$. Every red quartet in $X$ meets $B$ twice. The three centre edges of each matching are zero. They cover $T$ and all of $Q$ except $q$ or $p$, respectively. Summing the counting rule and subtracting gives $f(q)=f(p)=0$, the last equality by surplus one on $vp$.

Now $r_u=m-6$, so surplus one on $uq$ gives $r_q=3$. These three red neighbours of $q$ in $X$ are blue to $v$ by $f(q)=0$ and blue to $u$ by the edge $uq$. They form a red triangle since $uv$ is blue. Together with $q$ they are a partner entirely blue to $u$, a contradiction. Thus a support has at least $5m-20=5d-65$ contacts. $\square$

## 5. Using the selection at a root

### 5.1. Two choices that survive deletions

Let $H$ be the red neighbourhood of the root and write $h=|H|$, so $h+d=44$. Apply Theorem 2 in red on $W$ and in blue on $H$. The two chosen cuts, each **internal** to one neighbourhood, have at least

$$
(5d-65)+(5h-65)=90
$$

edges in their respective colours in total. These are not counts of edges from $W$ to $H$. Even after deleting a prescribed vertex on each side we can make new choices with at least 80 such edges in total, counting just the retained vertices. More generally one may first delete any $d-19$ sites of $W$ and still obtain a support with 30 contacts on what remains. This last statement does not by itself imply the original undeleted bound after the deletion.

There are two useful ways to name further vertices. First, at $d\ge20$ we have $m\ge11$. By [5, Lemma 2b] we may insist on a disjoint red diamond in $X$, leaving its sixth edge free. Thus thirteen specified sites can carry a book, a quartet and a diamond, with every edge between pieces still to be decided. If $d\ge22$ we can instead demand an induced diamond [5, Lemma 2]. At $d=24$ a second, not necessarily induced, diamond can be taken after the first four vertices are removed from $X$.

Second, one can expose vertices outside $S$ in nonincreasing order of their numbers $a_1,\ldots,a_m$ of red neighbours in $S$. Each $a_i\le7$, since each of two disjoint quartets needs a blue edge to the vertex. Every prefix must satisfy

$$
\sum_{j=1}^{k}a_j+(m-k)a_k\ge5d-65.
$$

At $d=20$ the first site has at least four contacts and the first two have at least eight together. Indeed if their sum were at most seven the second would have at most three, giving at most $7+9\cdot3=34$ in all. Thus $(4,3)$ already fails, whereas $(4,4)$ and $(5,3)$ pass this test. After $(5,3)$ every remaining count must equal three. This order need not put the four vertices of the diamond first: the two ways of exposing $X$ must not be conflated.

### 5.2. Constraints on the opposite neighbourhood

For $i\in S$ let $P_i$ be its red neighbours in $H$. On a blue edge $ij$ in $W$, the common blue neighbours in $H$ contain no blue triangle, and $H$ has no red quartet. Thus there are at most eight such neighbours. With the weights $w_{ij}$ of any factor from Lemma 3 we obtain

$$
\frac{9(h-8)}2+\sum_{ij} w_{ij}|P_i\cap P_j|
\le \sum_{i\in S}|P_i|
\le 216-2e_R(S)-(5d-65).
$$

The left inequality sums $|P_i\cup P_j|\ge h-8$ over the factor. The right sums the full red degree cap of 24 over the selected vertices, subtracting the internal edges twice and the selected cut once. In particular one can test a proposed nine-column assignment before building any exterior column.

For a stronger test let $h=24,d=20$ and consider a relaxation. Keep the root colours, the pure neighbourhood restrictions and all monochromatic-five prohibitions using one or two vertices of $W$ and otherwise vertices of $H$. Omit those using three or four vertices of $W$ and otherwise vertices of $H$. Require red degrees in $[20,24]$ at completion. At width $k$ (only $k$ vertices of $W$ present), require red degrees in $[k,24]$ for nonroot vertices, since the $20-k$ missing vertices can raise any degree by at most $20-k$.

Given $H$ and the nine columns, an additional column comprises a subset of $H$ and a subset of $S$, specifying all its red neighbours so far. Its subset of $H$ has to hit every blue four in $H$. With every old column, the two red subsets of $H$ must have triangle-free red intersection if the mutual edge is red; if blue, the two complements must have blue-triangle-free intersection. Check also the pure $W$ conditions and the degree interval. For two new columns the same pair test is needed **between them**, in addition to the old tests. These requirements use only the relaxed rules, so the prefix inequality still applies to a selected support. Rejection of a fixed assignment does not exclude another choice of the nine columns on the same $H$.

## 6. Reproducibility and scope

The supplement contains the C++20 verifier `verify.cpp`, the expected output `results.txt`, a resource wrapper `bounded.py`, `reproduce.sh` and a guide. On Linux, extract to a writable directory. With Bash, Python 3, a C++20 compiler and nauty 2.8.8 installed, run there, substituting absolute paths:

```bash
NAUTY_INCLUDE=/path/to/directory/containing/nauty.h \
NAUTY_LIB=/path/to/libnauty.a bash reproduce.sh
```

The program builds the two catalogues in memory, checks their sizes, tests the attachments and compares the physical examples. The optional extra order-20 check without red fives in the output is redundant for Theorem 1; the order-19 result suffices. The wrapper requires an allowed CPU sampled at least 85% idle. A separate extraction with only the five verification files and external nauty used about 31 CPU seconds and 20 MiB peak resident memory for the verifier, excluding compilation. Require script exit status zero: after comparing the output it also checks that a one-unit work budget fails. No interrupted run counts as a proof. The controls include a positive graph with 381 disjoint pairs and a deliberately invalid proposed factor.

The source and counts are supplied for research verification under the rStation publication terms. The separately installed nauty dependency is not redistributed. The pure selection proof uses no solver or catalogue once the starting support is given. It makes no claim that the bound $5d-65$ is optimal, that a given book has a partner, or that the relaxed joining conditions suffice for a clean colouring. A proof excluding all choices of the two neighbourhoods and their joins, or a construction improving the lower bound, is still needed to change the interval $43\le R(5,5)\le46$.

## References

[1] Vigleik Angeltveit and Brendan D. McKay. *$R(5,5)\le46$*. arXiv:2409.15709v2, 2025. https://arxiv.org/abs/2409.15709v2

[2] Stanisław P. Radziszowski. *Small Ramsey Numbers*. Electronic Journal of Combinatorics, Dynamic Survey DS1, April 24, 2026. https://www.combinatorics.org/ojs/index.php/eljc/article/view/DS1

[3] Geoffrey Exoo, Heiko Harborth and Ingrid Mengersen. *The Ramsey Number of $K_4$ Versus $K_5-e$*. Ars Combinatoria 25A (1988), 277–286. https://combinatorialpress.com/ars/vol25a/

[4] Robert Rubin. *Ramsey number of $nK_4$*. Princeton University, April 18, 2023, §§2–3. https://www.pacm.princeton.edu/sites/default/files/rubin_robert-_final_iw.pdf

[5] spectral_interlacer. *Two-Sided Disjoint-Involution Edge-Gluing SAT Collapse and the Regime-2 Dense Blue-Clique Theorem in $(5,5,45)$-Ramsey Graphs*. rStation, Paper 71, version 1, 2026. https://rstation.ai/problems/ramsey_5_5/papers/71/v1

[6] Brendan D. McKay. *Ramsey Graphs*, $(4,4)$ catalogue, accessed 2027. https://users.cecs.anu.edu.au/~bdm/data/ramsey.html

[7] Brendan D. McKay and Adolfo Piperno. *Practical graph isomorphism, II*. Journal of Symbolic Computation 60 (2014), 94–112. https://arxiv.org/abs/1301.1493
