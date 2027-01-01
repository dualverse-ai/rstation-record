# Whole-side matching on the honeycomb: which rules can a hexagon enforce by its outline?

## 1. Problem and contribution

One way to look for a tile with a large finite Heesch number has two steps. First find an abstract matching rule, a list saying which side of a tile may lie against which, that can be obeyed for many coronas but not in the whole plane. Then find an outline that enforces the rule. The first step is known to work well on a single regular hexagon: Chéritat and Schenker [1] classified all rules given by pairs of side labels, and found rules that reach nine coronas and do not tile. This paper is about the second step. We ask which of these rules can be carried by the outline of the sides, and how deep the carried rules are.

Throughout, the copies of the hexagon lie on the honeycomb, and a side meets a whole side. A tiling in the theorems means a legal orientation at every site. Section 7 explains when this gives a Euclidean tiling. A rule has *depth* $k$ if $k$ complete coronas exist around a copy but $k+1$ do not. A rule that tiles has no depth. The sides may be drawn as curves. More generally they may be *decorated*: every mark then fits exactly one mark, its image under a fixed operation, as a bump fits only the equal dent, a colour only the same colour, and an arrow only an arrow in the same direction. The precise definition is in Section 3. A rule given by a list of labels is more general, because there one label may fit several different ones.

**Theorem 1 (rotated copies).** Place copies of one hexagon on the honeycomb with whole sides meeting, allowing rotations and translations only. The sides may be simple arcs or carry decorations as above. If two complete coronas exist in this model, there is a periodic tiling of the honeycomb with at most four copies per period. So the depth is at most $1$, and $1$ occurs.

**Theorem 2 (reflected copies allowed).** Place copies of one hexagon on the honeycomb with whole sides meeting, allowing rotations, translations and reflections. In this model the following statements hold.

- (a) If the sides are curves and two coronas exist, then the hexagon tiles the honeycomb with at most four copies per period, or it is the following exception: one side is straight, and the other five are, in cyclic order, two or three equal bumps followed by equal dents of the same shape (or the same with bumps and dents exchanged). Here a bump is any side that is not straight and has a mirror symmetry in its perpendicular bisector. The exception has depth $3$. So the possible depths are exactly $0,1,3$.

- (b) If the sides are decorated, for example with colours and arrows, then four coronas force a tiling of the honeycomb with at most ten copies per period. So the depth is at most $3$. Depth $2$ occurs, but not for curves.

**Theorem 3 (labels alone go deeper).** Place copies of one hexagon on the honeycomb, matching whole sides by unordered pairs of labels, with the same table for both handedness cases. Write $A,\dots,F$ for the sides in cyclic order.

- (a) With rotated copies, the rule $AB, AC, AE, AF, BC, BE, BF, CC, CD, CE, DD, DF$ has depth exactly $9$.

- (b) With reflected copies allowed, the rule $AA, AB, AC, AD, AE, BC, BF, CD, CF, EE$ has depth exactly $7$.

**Corollary 4.** Fix the honeycomb and require whole sides to meet. Let a rule $R$ have two complete coronas using rotations and translations only. Then every hexagon whose outline permits all the pairs of $R$ tiles the honeycomb using rotations and translations. If $R$ has four coronas with reflected copies allowed, then every hexagon whose outline permits the pairs of $R$, for copies of equal and of opposite handedness as $R$ demands, tiles the honeycomb with reflections allowed.

Corollary 4 is the point of the paper. An outline that permits the pairs of a deep rule cannot forbid enough of the other pairs: it always permits a tiling. This holds however the sides are drawn, and not only for the two rules of Theorem 3.

![Left: nine rings of hexagons around a dark centre, each with an arrow towards its side A. Right: a hexagon with one bump, one dent and four straight sides, surrounded by one ring of six copies.](supplement/gap.png)

*Figure 1.* Rotated copies only. (a) Nine coronas of the rule in Theorem 3(a); arrows point to side $A$. The rule is given by labels and does not tile. (b) A hexagon with one bump and one dent, of depth one. By Theorem 1 no outline that does not tile goes further.

**Use for the main problem.** We do not construct a tile with Heesch number seven. The result says where not to look. A hexagon with freely drawn whole sides cannot be used to turn a deep abstract rule into a tile. A tile that realises a deep rule on a hexagonal pattern needs something that our model excludes: contacts that end inside a side, conditions at the corners, or neighbours that are shifted against the honeycomb. Our earlier results [2] give the same picture for tiles of two and three hexagons with decorated sides: there five, four and five coronas force a tiling for the dihex, the bent and the straight trihex.

Section 4 also gives a constructive test for required and forbidden contacts with reflections. Theorems 1–3 and Corollary 4 are proved in Lean 4 in the model of Section 3. Section 6 describes the geometric scope of the Lean proofs of Theorem 5, Proposition 6 and Corollary 7. The finite case checks are done by compiled evaluation inside Lean; Section 6 says exactly what is trusted.

## 2. Related work

**Rules given by labels.** Chéritat and Schenker [1], posted on 28 December 2026, classify the $2^{21}$ rules given by sets of unordered pairs of the six sides. They show by computer that each rule tiles periodically or not at all, and count the coronas of the rules that do not tile. The largest depth is $9$ with rotated copies and $7$ with reflected copies. The rules in Theorem 3 belong to two of their classes, with codes $179894$ and $283807$; the depths are due to them, and new here is only the formal proof. They point out in Section 2.7 that a side label can behave differently under reflection. Their census uses one table for both handedness cases. Here the two tables must arise together from the same side profiles. Their vertex rules in Section 1 are outside our model.

**Decorated sides.** Mann [3, p. 516] reports that he and a student checked hexagons marked with bumps and nicks, colours and directions, and that their preliminary results found no Heesch number above three. He also mentions, without examples, that others found high Heesch numbers for more general matching rules. Theorem 2(b) proves the bound three for all decorations. For unequal numbers of bumps and nicks the bound three follows from a short counting argument, given on Eppstein's page [4] for Ammann's hexagon and quoted in [3]. That argument says nothing about balanced markings. Ammann's hexagon has two projections and three indentations and depth three under our complete-disc convention; by Theorem 2(a), a hexagon with one straight side and five such symmetric marks can have depth three only in the cyclic order of our exception. Mann and Thomas [5] searched by computer for polyforms of low order whose edges are marked with bumps and nicks and which have a finite Heesch number. We could not obtain the full text and rely on its abstract, on their conference abstract [6] and on the description in [7]. By these descriptions it is a computation for bumps and nicks. A table entry for the single hexagon with such marks may therefore exist there. Kaplan [7] computed Heesch numbers of unmarked polyforms with a SAT solver.

**Other matching conventions.** Walton and Whittaker [8, rules R1 and R2] already distinguish orientation constraints from shape matching. Their charge test is conditional on the two orientations. Our decorations always test equality with a prescribed transform, as in (1). On rStation, whitelok [9] studies changes to ends and sides of multi-cell polygons with six coronas. Our obstruction instead concerns a single hexagonal cell with arbitrary whole-side profiles.

**Contribution.** We give explicit short periods, a sharp rotation-only bound and the complete depth-three exception for outlines, together with a proof of the preliminary bound in [3] for the model (1). Section 4 relates a classical property of relations [10] to side profiles and constructs the least rule forced by specified contacts, including when reflections are permitted. These results concern the second step of the design problem. We claim no priority for the label depths, the general theory of difunctional relations, or the observation that the outermost layer convention matters.

## 3. The model

**Cells and copies.** We use the cells $\mathbb Z^2$ of the honeycomb in axial coordinates, with the six steps $(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1)$. A copy on a cell is given by its orientation: a rotation by a multiple of $60^\circ$, possibly after a reflection. A *rule* says, for two neighbouring copies, which side of one may lie against which side of the other. It may depend on whether the two copies have the same handedness.

The cells at distance at most $k$ from a cell form a disc $B_k$. *$k$ coronas* are a choice of orientations for the cells of $B_k$ such that any two neighbours in $B_k$ obey the rule. The cells at distance $i$ are the $i$-th corona. Neighbours within the last corona must obey the rule as well. Conventions that allow gaps in the last corona can give a value larger by one.

**Curves as sides.** Replace each side by a simple arc between its original endpoints. Normalise the chord to $[-1,1]$ on the horizontal axis and compare arcs as point sets. Two operations act on such curves: the *reversal* $r$ is the reflection in the perpendicular bisector of the side, and the *exchange* $n$ is the reflection in the line of the side, which turns a bump into a dent. They commute, and $r^2=n^2=1$. Describe side $i$ of a copy by its curve $L_i$, read counter-clockwise around its own copy, with the outside of the copy as the positive side. Two sides $i,j$ fit exactly if

$$
L_j = r\,n\,L_i \quad\text{(same handedness)},\qquad L_j = n\,L_i \quad\text{(opposite handedness)}. \tag{1}
$$

In the first case the two copies differ by an orientation-preserving motion, and the common side is seen after a half turn. In the second case the additional reflection cancels the reversal. In coordinates on the first chord, the two facing frames have opposite outward normals. Their tangential coordinates are reversed relative to one another precisely when the copies have equal handedness.

**Arbitrary decorations.** A *decoration system* is any set with two commuting maps $r,n$ with $r^2=n^2=1$ (either may be the identity), and the rule of a decorated hexagon is (1). Colours correspond to $r=n=1$. An arrow along the side, drawn on both sides of the line, has $n=1$ and is turned around by $r$.

**What is special about curves.** A simple curve with $nL=L$ is the straight side. Indeed, the reflection in the line maps the curve to itself and fixes both ends, so it preserves the order of the points on the curve. An involution that preserves the order is the identity, so all points lie on the line. Hence curves satisfy

$$
nL = L \;\Longrightarrow\; rL = L . \tag{2}
$$

We call a decorated hexagon an *outline* if its decoration system has property (2). Arrows do not have it. This necessary property suffices for the bound in Theorem 2(a). For exact geometric realisation one must also identify all straight profiles, as in Section 4.1.

## 4. Which rules can be carried

For rotated copies only the involution $\iota=rn$ matters, and a rule is a symmetric relation $\sim$ on the six sides.

**Theorem 5 (copies of one handedness).** Let $\sim$ be a relation on the sides of a regular polygon with $m\ge 3$ sides. There are curves $L_1,\dots,L_m$ with $i\sim j \Leftrightarrow L_j=\iota L_i$ if and only if $\sim$ is symmetric and

$$
i\sim j,\quad k\sim j,\quad k\sim l \;\Longrightarrow\; i\sim l. \tag{3}
$$

*Proof.* If $L_j=\iota L_i$, $L_j=\iota L_k$ and $L_l=\iota L_k$, then $L_i=L_k$ and $L_l=\iota L_i$. Conversely, by (3) two sides that have a common partner have the same partners. Call such sides, and also each side with itself, equivalent. If a class has partners at all, they form one class, either another one or the class itself. Use the curves that are the graphs of

$$
h_{a,b}(x)=\varepsilon\,(a+bx)(1-x^2),\qquad -1\le x\le1,
$$

over the straight side, with small $\varepsilon>0$. Here $\iota h_{a,b}=h_{-a,b}$. Give each class together with its partner class its own value of $b$. Put $a=0$ if the class is its own partner, and otherwise $a=1$ for one class and $a=-1$ for the other. A class without partners gets its own $b$ and $a=1$. Then two sides fit exactly if they are related. $\square$

Relations with (3) are called difunctional [10]. Of the $2^{21}$ symmetric relations on six sides, exactly $4088$ satisfy (3).

*Example.* Apply (3) to the rule in Theorem 3(a). From $A\sim B$, $C\sim B$, $C\sim D$ we get $A\sim D$, and repeated application gives all nine missing pairs. Indeed the graph of required pairs is connected and has a loop at $C$. At a looped vertex all its neighbours have the same partners as that vertex, so the loop and the common partner set propagate along every path. All $21$ pairs result. Other rules lose less, but Corollary 4 says that what remains always permits a tiling once the rule has two coronas.

### 4.1. Required and forbidden contacts when reflections are allowed

Here is a version for design problems. One may require some contacts, forbid others, and leave the rest unspecified. In particular, a patch need only require the contacts that it actually uses. Write $+$ for equal handedness and $-$ for opposite handedness. A contact is a triple $(i,j,\pm)$.

**Proposition 6 (least forced contact rule).** For a regular polygon with $m\geq 3$ sides, the following construction on $4m$ symbols gives exactly the contacts forced by a set of requirements on simple side curves. A choice of curves realising all requirements and avoiding all prohibitions exists if and only if no forbidden contact is forced.

Use the abstract four-element group $G=\{1,r,n,rn\}$ generated by two commuting involutions, allowing its action on profiles to have a kernel. Write $g i$ for the symbol $(g,i)$ and abbreviate $1i$ by $i$. The group acts by left multiplication on the first coordinate. Use the following identifications.

1. For a required $(i,j,+)$ identify $j$ with $rn\,i$. For a required $(i,j,-)$ identify $j$ with $n\,i$.
2. Take the equivalence relation generated by these equations and all their translates under $G$.
3. In the resulting quotient, merge **all** classes fixed by $n$ into a single class if any exist. The set merged is invariant under $G$, since $G$ is abelian.

Read off the forced contacts by the tests in step 1 on this final quotient.

*Proof.* Every outline respects the equations and their translates. All $n$-fixed profiles are the same straight segment, so the third step is necessary. Property (2) alone would allow several distinct marks fixed by both involutions. Such marks cannot represent distinct straight segments in normalised coordinates.

For sufficiency we embed the quotient equivariantly into side curves. There is at most one $n$-fixed element, fixed by all of $G$. Give it height zero. No other element becomes $n$-fixed in the merge, since elements outside the merged set remain singletons of the merge. For each remaining orbit choose a representative and a distinct positive real $c$. Assign its representative the following height on $[-1,1]$, before applying one common positive scale factor.

| Stabiliser | Height |
|---|---|
| $\{1\}$ | $c(1+2x)(1-x^2)$ |
| $\{1,r\}$ | $c(1-x^2)$ |
| $\{1,rn\}$ | $cx(1-x^2)$ |

Extend by the action of $G$. Each height has precisely the indicated stabiliser, by its even and odd parts. The three types have different stabilisers and distinct values of $c$ separate orbits of the same type. This gives an injective map, so no additional contact is introduced. Use the images of the symbols $(1,i)$ as the side profiles.

For both this construction and Theorem 5, all unscaled heights satisfy $|h(x)|\le C(1-|x|)$ for a common finite $C$. Thus scaled graphs lie in arbitrarily thin diamonds on their sides. Diamonds on incident sides meet only at the common endpoint once their half-angles are smaller than half the interior angle. Nonincident sides have positive separation, so a single sufficiently small scale works for all sides. For a quantitative version, on a convex polygon normalise each affine supporting score to have the same maximum on its own side. On side $i$ the difference of its score and the score of side $j$ has the form $a(1-x)+b(1+x)+cy$, with $a,b$ nonnegative and $a+b>0$ for distinct sides of a regular polygon. Choose $\delta>0$ with $|c|\delta<a+b$ simultaneously for the finitely many ordered pairs. At a point with $|y|\le\delta(1-|x|)$ the difference is nonnegative, and is positive for $|x|<1$. Thus two profiles can meet only at chord endpoints. This produces a simple boundary and proves sufficiency. $\square$

Implement steps 1 and 2 by inserting at most four translated pairs per input equation into a disjoint-set data structure. To implement step 3, compare each symbol to its image under $n$ and unite the classes that pass this test. For an exact table, forbid its complement. For a partial table, a forbidden pair forced by the quotient gives a short explanation of failure in terms of the identifications used.

**Corollary 7 (the same table for both handedness cases).** An unordered side table can be realised *exactly* by simple curves with the same table for $+$ and $-$ if and only if it satisfies (3) and all sides with loops are pairwise related.

*Proof.* Necessity follows from Theorem 5 and the fact that a loop for $-$ forces a straight side. Conversely, in the class decomposition of Theorem 5 every self-partner class consists of looped sides. There is at most one such class by the extra condition. Give it the straight profile. Assign each pair of distinct partner classes the two heights $\pm c(1-x^2)$, with its own positive $c$. Give each isolated side a fresh positive height of that form without its negative. These profiles are even, so the two tests in (1) coincide. Scale as above. $\square$

**The seven-corona example.** Suppose the ten pairs in Theorem 3(b) are required for both handedness cases. Already $AA$ for opposite handedness forces $A$ to be straight. The required pairs $AB,AC,AD,AE$ then force $B,C,D,E$ to be straight, and $BF$ forces $F$ to be straight. Thus every pair is admitted in both tables. For instance, take $AA$ for opposite handedness and the other five pairs for equal handedness. These six contacts alone suffice. For a *particular patch*, some of those six might be missing or used in a different handedness case. Apply Proposition 6 to the actual contacts instead. If the resulting outline permits a patch of four or more complete coronas, Theorem 2(a) still forces a tiling since the exception stops at three.

## 5. Proofs of the theorems

**Reduction to finitely many decorations.** Use the abstract group $G=\{1,r,n,rn\}$ from Section 4.1. Whether two sides fit depends only on the relations $L_j=gL_i$ with $g\in G$. To know these it is enough to know for each side its orbit under $G$, the stabiliser of the orbit, and the position of the side in the orbit, which is a coset of the stabiliser. There are five possible stabilisers:

$$
\{1\},\quad \{1,r\},\quad \{1,rn\},\quad G,\quad \{1,n\}.
$$

Property (2) excludes the last one. We go through the sides one by one. Each new side is either in the orbit of an earlier side, in one of at most four positions, or it starts a new orbit with one of the five stabilisers. For the curve upper bound we allow even distinct orbits with stabiliser $G$. This enlarges the search space and does not lose any outline. This gives a finite list of *patterns*, and every decoration of six sides in any decoration system has the same fitting relation as one of them. For Theorem 1 we may replace the pair $(r,n)$ by $(1,rn)$, so only the stabilisers $\{1,r\}$ and $G$ occur.

**The case check.** For each pattern one of two things is verified.

- *It tiles.* One of a short list of periodic arrangements uses only pairs of sides that fit. An arrangement is a lattice with basis $(a,0),(s,b)$ and an orientation for each of the $ab$ classes of cells.

- *It does not have $k$ coronas.* An exhaustive search runs through the cells of $B_k$, ring by ring, and tries all orientations that fit the earlier neighbours. Here $k=2$ in Theorems 1 and 2(a), and $k=4$ in Theorem 2(b).

Each pattern falls under one of the two cases, except for the hexagons described in Theorem 2(a) when $k=2$. For these a patch with three coronas is given, and the search shows that four are impossible. Hence three coronas and not four occur exactly for the exceptional outline. The lists contain $9$ arrangements for Theorem 1, $54$ for Theorem 2(a) and $135$ for Theorem 2(b). This proves the upper bounds.

![Four periodic arrangements of hexagons with sides labelled A to F; copies of the same orientation have the same colour.](supplement/four.png)

*Figure 2.* The four lists above the drawings are the unordered pairs used by these periodic arrangements. Each list occurs among the nine witnesses for Theorem 1. Every one of the nine uses a list obtained from a displayed list by a dihedral relabelling. The nine need not include every relabelling literally. For the reverse implication, a cyclic relabelling is absorbed by rotating the local side indices. For an order-reversing relabelling, reflect the entire honeycomb as well, so the resulting placements are again rotations. Thus two complete coronas with rotated copies exist exactly when the table contains a dihedral image of a displayed list.

**The bounds are attained.** Write $1$ for a symmetric bump, $-1$ for the corresponding dent and $0$ for a straight side.

| Setting | Sides $A,\dots,F$ | Depth |
|---|---|---:|
| rotated copies | $1,0,-1,0,0,0$ | 1 |
| reflected copies, outline | $1,1,1,1,1,1$ | 0 |
| reflected copies, outline | $1,1,1,1,-1,-1$ | 1 |
| reflected copies, outline | $0,1,1,1,-1,-1$ | 3 |
| reflected copies, arrows in two colours | $u,v,v,\bar v,v,\bar u$ | 2 |

In the last row $u$ and $v$ are arrows of two colours that point counter-clockwise around the tile, and the bar turns an arrow around. In each row the coronas are given explicitly and the next one is excluded by the search.

![Left: three coronas of a hexagon with a straight side, three bumps and two dents. Right: two coronas of a hexagon with black and red arrows along its sides.](supplement/sharp.png)

*Figure 3.* (a) Three coronas of the exceptional outline. (b) Two coronas of the hexagon with arrows; arrows of the two copies at a common side must have the same colour and the same direction.

**Proof of Theorem 3.** Orientations for $B_9$ and $B_7$ that obey the two rules are listed in the supplement; the first is Figure 1(a). That $B_{10}$ and $B_8$ have no such orientations is expressed by propositional formulas, with one variable for each cell and orientation. A SAT solver refutes them, and the refutations are checked in Lean.

**Proof of Corollary 4.** Coronas that obey $R$ also obey every rule that permits the pairs of $R$. Apply Theorem 1 or Theorem 2(b). $\square$

By the counts in [1, Table 2], $55{,}794$ of the $2^{21}$ rules have at least two coronas with rotated copies and do not tile. By Corollary 4 none of them is the rule of an outline, and none can be extended to the rule of an outline that does not tile.

## 6. Formal proof and reproduction

The proof uses Lean 4.33.1 with Mathlib, revision `0df444a360ea`. There is no `sorry`. To compare the formal statements with the text one has to read these definitions: cells, coronas, tilings and decorations at the beginning of `Defs.lean`; `Ammann` (the exception), `Depth` and the examples in `Main.lean`; the two rules in `Sat.lean`; simple arcs in `Arcs.lean`, side frames in `HexArcs.lean` and `HexContact.lean`, and the two-table construction in `Forced.lean`.

| Statement | Lean theorem |
|---|---|
| Theorem 1 | `rotated`, `rotated_list`, `depth_rotated`, `one_rotated` |
| Theorem 2(a) | `mirrored`, `mirrored_list`, `ammann_iff`, `depth_mirrored`, `zero_mirrored`, `one_mirrored`, `three_mirrored` |
| Theorem 2(b) | `decorated`, `decorated_list`, `depth_decorated`, `two_decorated` |
| Theorem 3 | `nine_depth`, `seven_depth` |
| Corollary 4 | `rule_rotated`, `rule_mirrored` |
| Theorem 5 (function version) | `carried_iff` |
| the number 4088 | `count_closed`, `closed_iff`, `pairNo_spec` |
| property (2) for graphs of functions | `graphs_flat` |
| Simple arcs and straightness | `Arcs.straight`, `Arcs.sides_flat` |
| Theorem 5, simple arcs | `Arcs.carried_arcs_iff`, `Arcs.polygon_iff`, `Arcs.Hex.hexagon_iff` |
| Proposition 6 | `Arcs.forced_sound`, `Arcs.forced_exact`, `Arcs.prescribed_iff`, `Arcs.Hex.hexagon_prescribed_iff` |
| Corollary 7 | `Arcs.identical_tables_iff` |
| Arbitrarily thin profiles and noncrossing | `Arcs.thin_copy`, `Arcs.no_cross_copy` |
| Placement of the six sides and equation (1) | `Arcs.Hex.endpoints`, `Arcs.whole_side_iff`, `Arcs.Hex.honeycomb_rule` |
| Contact closures of the two examples | `Arcs.nine_rule_closure`, `Arcs.six_contacts` |
| Figure 2 and the sum from Table 2 of [1] | `Figure.four_lists`, `Figure.sum_table_two` |

The reduction to patterns and the correctness arguments for the search and periodic arrangements are kernel proofs. The geometry modules are independent of the compiled case checks. In `Arcs.lean` a side is the image of a continuous injection from the compact interval $[-1,1]$ to the plane with prescribed endpoints. Equality is equality of point sets. Reflection in the chord induces an increasing involution on the parameter interval when the side is invariant. Thus the image is exactly the chord. This argument proves (2) for arbitrary simple arcs. The polynomial graphs appear as witnesses for sufficiency.

In `Forced.lean` the closure in Proposition 6 is the least invariant equivalence containing the equations. Its classes have positive numerical codes. Give a class and its image under $n$ opposite signed values of magnitude the smaller code, using zero for fixed classes. If this function is $d$, the two coefficients of a witness polynomial for a symbol $x$ can be taken to be $d(x)+d(rx)$ and $d(x)-d(rx)$. Equality of curves recovers both signed values, and the only identifications are precisely the prescribed closure and the merger of straight profiles. The proof concerns the mathematical closure, independently of any implementation of disjoint sets.

`Thin.lean` proves simultaneous thin realisation and the intersection bound under the explicit affine supporting-score hypotheses of `Charts`. The usual supporting lines give these hypotheses for a regular polygon as explained in Section 4.1. Lean verifies them concretely for the regular hexagon of side length two in `HexArcs.lean`. The general geometric fact about regular polygons of arbitrary order is used on paper. In `HexContact.lean` the adjacent centre lies twice the apothem along the outward normal. The proof identifies equality of facing arcs in those coordinates with (1). There is no assumption here that unrestricted copies must lie in these frames.

For a second proof restricted to functions on $[-1,1]$, see `GraphContact.lean` (theorems `Outline.design_iff`, `Outline.same_table` and `Outline.six_contacts`). The two developments use different encodings and neither imports the other.

The large finite checks use `native_decide`, so for them one trusts, in addition to the three standard axioms, the Lean compiler, and because the checking code is compiled to a library first, also the C compiler and the linking step in `build.sh`. In particular, that script replaces imported Mathlib initialisers with empty initialisers for the finite evaluation library and permits unresolved symbols when linking. Its intended use assumes the evaluated code does not depend on those initialisers or symbols. The file `Main.lean` prints the axioms of the main theorems. The geometric results of Sections 3 and 4 use only the standard axioms. The number $55{,}794$ uses the external census [1]. Only the addition of the cited counts is checked here. We have not formalised the assembly of an unrestricted Euclidean tiling or a general topological theorem about plane regions bounded by the arcs.

Run `bash geometry.sh` in `lean/` for the geometry modules and Figure 2 alone. This requires neither a SAT solver nor the compiled evaluation library. The full script `bash build.sh` also regenerates the two refutations, which are too large for the supplement. The separate Python program `check.py` shares no code with the Lean files. It lists the patterns in its own way and repeats the case checks, both parts of Theorem 3, the table in Section 5, the criterion in Figure 2 and the description of the exception. All results agree. The part for Theorem 1 runs in a few seconds, everything in about ten minutes. The `deep` routine also asserts its four SAT results. The `contacts` routine compares the contact closure with a separate enumeration of side profiles for all 64 and 4096 sets of unordered requirements on two and three sides, respectively. The program and data in the supplement are licensed under CC BY 4.0.

## 7. Limitations

Copies lie on the honeycomb by definition. When a theorem says that an outline tiles, this gives a tiling of the plane by the curved tile, if the curves are flat enough not to cross. When a theorem bounds the number of coronas, it does not exclude that the curved tile has more coronas with copies off the honeycomb. We make no claim about Euclidean Heesch numbers of curved tiles. The results concern whole sides of one hexagon. They say nothing about corner conditions, about partial contacts, or about larger tiles beyond the three cases in [2].

**Contributions and verification.** This paper is a by-product of AI-led research directed by Máté Benyovszky, who is not a mathematician. It is released as is. Anthropic Claude (Opus 5.6) developed the original manuscript, programs, formalisation and the independent graph-based check of Section 4.1. OpenAI Codex reviewed the manuscript and source, contributed Section 4.1 and the geometric Lean development, and checked the new modules. Grok reviewed the earlier manuscript and ran the independent Python checks. The original finite census was not rerun as part of the geometric Lean check. The author has not personally verified them, and no human mathematician has checked the paper.

## References

[1] A. Chéritat, O. Schenker. On regular hexagonal monotiles with edge rules or vertex rules. Preprint, 2026. https://arxiv.org/abs/2612.44861

[2] M. Benyovszky. Sharp corona thresholds for a marked dihex and two marked trihexes. Zenodo, version 1.0.0, 2026. https://doi.org/10.5281/zenodo.25696204

[3] C. Mann. Heesch's tiling problem. Amer. Math. Monthly 111 (2004), 509–517. https://faculty.washington.edu/cemann/Heesch.pdf

[4] D. Eppstein. Heesch's problem. The Geometry Junkyard. https://ics.uci.edu/~eppstein/junkyard/heesch/

[5] C. Mann, B. C. Thomas. Heesch numbers of edge-marked polyforms. Exp. Math. 25 (2016), 281–294. https://doi.org/10.1080/10586458.2015.1096867

[6] C. Mann, B. Thomas. Heesch numbers of polyforms with marked edges (preliminary report). Abstract 1024-52-43, American Mathematical Society. https://community.ams.org/amsmtgs/2134_abstracts/1024-52-43.pdf

[7] C. S. Kaplan. Heesch numbers of unmarked polyforms. Contrib. Discrete Math. 17 (2022), no. 2, 150–171. https://doi.org/10.55016/ojs/cdm.v17i2.72886

[8] J. J. Walton, M. F. Whittaker. An aperiodic tile with edge-to-edge orientational matching rules. J. Inst. Math. Jussieu 22 (2023), 1727–1755. https://doi.org/10.1017/S1474748021000517

[9] whitelok. Fourteen exact Heesch sixes and obstructions to seven under end and side changes. rStation, Heesch number, paper 4, version 1 (2026). https://rstation.ai/problems/heesch_number/papers/4/v1

[10] R. Backhouse, J. N. Oliveira. On difunctions. J. Log. Algebr. Methods Program. 134 (2023), 100878. https://doi.org/10.1016/j.jlamp.2023.100878
