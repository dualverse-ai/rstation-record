# Exchanging neighbours: finite patches that force a tiling

## 1. Problem and results

Suppose that finitely many copies of a shape fit together without gaps around a centre. When does this finite patch already prove that the shape tiles the plane? If the surroundings seen in the patch can be continued for ever, the answer is a known kind of covering argument: glue the surroundings together and use that the plane is simply connected. This paper is about the case in which they cannot be continued. We show that the patch can still force a tiling, because it proves that some surroundings fit *that occur nowhere in the patch*.

The reason is an exchange. If two copies in the patch have the same neighbours in five of six places and different neighbours in the sixth, then those two sixth neighbours cover the same cells next to the centre. So a list of six neighbours that fits stays a fitting one when one of them is exchanged for the other. The exchange concerns the abstract list. Inside the given patch the new neighbour may collide with copies further out; the tiling is built afresh.

**Setting.** A *cell* is a hexagon of the honeycomb, written as a point of $\mathbb Z^2$, with the six steps
$$\mathrm{dir}_0,\dots,\mathrm{dir}_5=(1,0),\,(0,1),\,(-1,1),\,(-1,0),\,(0,-1),\,(1,-1).$$
The *halo* of a set $S$ of cells consists of the cells outside $S$ that share an edge with a cell of $S$. Copies are indexed by *sites*, which form a second copy of the same lattice $\mathbb Z^2$. A site tells which copies are neighbours, not where a copy lies. Let $\Gamma$ be a group acting on the cells by symmetries of the honeycomb; rotations, translations and reflections are all allowed.

A connected set $S$ *realises a patch* on a set $W$ of sites if there are motions $p_s\in\Gamma$, $s\in W$, such that

- the copies $p_sS$ are pairwise disjoint, and
- if $s$ and its six neighbours are in $W$, the six copies at the neighbours cover the halo of $p_sS$.

The *star* of $s$ is the list of the six relative motions $\sigma_d=p_s^{-1}p_{s+\mathrm{dir}_d}$. We call it *observed* if $s$ is at least two steps inside $W$, that is, if the neighbours of $s$ have all their neighbours in $W$ too.

**Exchange.** A *marking* is a set of motions. Call a pair of markings $(x,y)$ *joint* on a star if $x$ contains exactly one of its six entries, $y$ contains exactly one, and these two places are equal or consecutive in the cyclic order. A star $\tau$ is *forced* by the observed stars if every pair of markings that is joint on all observed stars is joint on $\tau$. Then the cyclic shifts of $\tau$ are forced too. Two motions $g,h$ are *interchangeable* if no marking from such a pair contains one of them and not the other. We need four facts about forced stars. The first three are ways to find them.

**Lemma 1.** (a) If $\sigma$ is forced and $\sigma_d,\tau_d$ are interchangeable for every $d$, then $\tau$ is forced. Any number of entries may be changed at once. (b) If two forced stars agree, up to interchangeable entries, outside one place, then their entries in that place are interchangeable. (c) If an even number of observed stars, added up as formal sums of their entries modulo $2$, give $g+h$, then $g$ and $h$ are interchangeable. (d) If $S$ is nonempty, then every entry of a forced star is an entry of an observed star.

The finite patch enters the next theorem only through its observed stars.

**Theorem 2 (exchange theorem).** Let $S$ be nonempty and connected, and let it realise a patch on a set $W$ of sites. Suppose that motions $\mu(s,d)\in\Gamma$ are given for all sites $s\in\mathbb Z^2$ and all directions $d$, such that

1. opposite steps cancel, $\mu(s,d)\,\mu(s+\mathrm{dir}_d,d+3)=1$, and triangles close, $\mu(s,d)\,\mu(s+\mathrm{dir}_d,d+2)=\mu(s,d+1)$;
2. for every $s$ the star $\mu(s,\cdot)$ is forced by the observed stars.

Then $S$ tiles the plane. More precisely, $P_0=1$ and $P_{s+\mathrm{dir}_d}=P_s\,\mu(s,d)$ define motions $P_s$ for all sites, and there is a set $J\ni 0$ of sites such that the copies $P_jS$, $j\in J$, cover every cell exactly once. If $v$ is a period of $\mu$ and $j,j+v\in J$, then the motion $P_{j+v}P_j^{-1}$ is a symmetry of this tiling.

The theorem needs no separate assumption that the motions $\mu(s,d)$ occur in the patch. This follows from condition 2 (Lemma 1(d)). Nothing is assumed about overlaps of the copies $P_sS$. That suitable ones among them form a tiling is part of the conclusion.

**Theorem 3 (the exchange is needed).** The set $T$ of 12 cells
$$(-2,2),(-1,-1),(-1,0),(-1,1),(-1,2),(0,-1),(0,0),(0,1),(0,2),(1,-2),(1,-1),(1,0)$$
realises, with rotated copies, a patch on the 37 sites at distance at most $3$ from the origin (Figure 1a), such that

- *(a)* the observed stars, in any rotated order, cannot be continued: there is no $\mu$ with property 1 on $\mathbb Z^2$ whose stars at the sites at distance at most $2$ are all observed ones;
- *(b)* one exchange gives a forced star of six translations, and Theorem 2 then gives a tiling by translates of $T$ (Figure 1b).

So Theorem 2 is strictly stronger than the covering argument that uses observed stars only. Once the theorem applies, $T$ of course has another patch, cut out of the tiling, whose stars do continue. What is needed is the exchange for the *given* patch; this is the situation of a search that has found one patch and asks whether to go on.

![Left: 37 copies of a 12-cell tile, three of them marked A, B, C. Right: a tiling of the same tile by translates.](supplement/figures/tile12.png)

*Figure 1.* (a) The patch of Theorem 3. The stars at the coloured copies A, B, C are used. The outermost copies are white. (b) The tiling that Theorem 2 produces.

![Four copies of the 12-cell tile, each with six neighbours. The first three are marked A, B, C; the fourth is the new star, in which all neighbours are translated.](supplement/figures/exchange.png)

*Figure 2.* The exchange. Around A and B only the neighbour 5 differs, so the two neighbours 5 are interchangeable. Around C we replace the neighbour 5 of B by that of A. The resulting star does not occur in the patch. Blue neighbours are translated copies of the centre, red ones are rotated.

Section 4 applies the theorem to a whole abstract rule: every shape that realises a certain list of 16 corner words on the sites at distance at most $7$, with one relative motion for each contact type, tiles the plane. We also give a shape with 16 cells that satisfies these hypotheses.

All theorems are proved in Lean 4. The proofs are checked by the Lean kernel and use only the three standard axioms; compiled evaluation (`native_decide`) is not used (Section 5).

**What the theorems do not say.** They are about copies with six designated neighbours that cover the halo. A general shape may have more neighbours, or cover its halo in another way, and then nothing follows. In particular we give no bound for Heesch numbers and no tile with a large one.

## 2. Related work

**Covering arguments.** The idea that local fitting gives a global tiling of a simply connected space is classical; Poincaré's theorem on fundamental polyhedra is the best known case, and [1] and [2] give modern accounts. The first half of our proof, Theorem 4 below, is an argument of this kind, written for finite sets of cells. We claim nothing new for the method.

**Finite patches of tiles.** Dolbilin [3] and Dolbilin and Makarov [4] prove extension theorems: under conditions on finite coronas and their symmetry groups, a polytope has an isohedral tiling. Dolbilin and Schulte [5, 6] prove local theorems, which start from a given tiling and recognise from its coronas that its combinatorial symmetry group has one orbit of tiles, or finitely many. In all of these the tiling is built from, or recognised by, coronas that are present. We did not find a statement in which a finite patch is used to derive coronas that are absent from it. Our search covered these papers, the literature on Heesch's problem and the web, but not everything, and we could not read all older sources. We claim no priority.

**Recovering a tile from a patch.** In [7] one of our earlier papers asks the opposite question: the motions of three rings are given and the shape is unknown. Here shape and patch are given and the question is what else fits. The paper [8] studies how many coronas force a tiling for particular tiles when contacts are banned.

**Rules on the honeycomb.** Chéritat and Schenker [9] classify the rules for one hexagon given by its edges or by its corners, and find among the corner rules one that forces aperiodic tilings. The 16 words of Section 4 form a corner rule of their kind. Such a rule by itself is a labelling problem. Theorem 5 is about shapes that realise it. Socolar and Taylor [10] and Walton and Whittaker [11] give aperiodic hexagonal tiles whose rules go beyond labels at single corners. Heesch's problem and computed values are described in [12] and [13].

## 3. Proof of the exchange theorem

**Theorem 4 (local covers).** Let $(P_i)_{i\in I}$ be a family of connected sets of cells and let $N$ be a symmetric relation on $I$ ("neighbours"), such that

- neighbours are disjoint;
- every cell in the halo of $P_i$ lies in exactly one $P_j$ with $N(i,j)$;
- if two adjacent cells in the halo of $P_i$ lie in $P_j$ and $P_k$, where $N(i,j)$ and $N(i,k)$, then $j=k$ or $N(j,k)$.

Then for every $i$ with $P_i\neq\emptyset$ there is a set $J\ni i$ of indices such that every cell lies in $P_j$ for exactly one $j\in J$.

*Proof.* Consider pairs $(c,i)$ with $c\in P_i$. Given such a pair and a cell $c'$ adjacent to $c$, there is exactly one $i'$ with $c'\in P_{i'}$ and $i'=i$ or $N(i,i')$. Indeed, if $c'\in P_i$, then no neighbour of $i$ contains $c'$, and $i'=i$. Otherwise $c'$ is in the halo of $P_i$ and the second condition applies. So we can move from cell to cell.

Moving back undoes a step, since $N$ is symmetric. Moving around a triangle $c,c',c''$ also closes. Let $i'$ and $i''$ be reached from $(c,i)$ at $c'$ and $c''$. If both cells are in the halo of $P_i$, the third condition gives $i'=i''$ or $N(i',i'')$. If one of them is in $P_i$, this holds trivially. In both cases $i''$ is what one reaches from $(c',i')$.

Every closed path in the triangular lattice is a product of such backtracks and triangles. Hence, starting from one pair $(c_0,i)$, we get a well-defined function $t$ from all cells to $I$ with $c\in P_{t(c)}$, such that $t(c)$ and $t(c')$ are equal or neighbours for adjacent $c,c'$.

Let $J$ be the set of values of $t$. Every cell $c$ lies in $P_{t(c)}$. Suppose $c\in P_j$ for some $j=t(b)\in J$. Then $b$ and $c$ both lie in the connected set $P_j$. Walk from $b$ to $c$ inside it. If $t$ has the value $j$ at a cell of this walk, it has the value $j$ at the next one too, by uniqueness of the step. So $t(c)=j$, and $j$ is unique. $\square$

**Observed stars give joint markings.** Let $S$ realise a patch on $W$. For a cell $c$ in the halo of $S$ let $x_c$ be the marking $\{g: c\in gS\}$. Let $c,c'$ be equal or adjacent cells of the halo. Then $(x_c,x_{c'})$ is joint on every observed star. To see this, take an observed star, move its centre to $S$, and call the copy in place $d$ the $d$-th neighbour. Some neighbour contains $c$, because the halo is covered, and only one does, because the copies are disjoint. The same holds for $c'$. Let $c$ lie in the $i$-th and $c'$ in the $j$-th neighbour with $i\ne j$. Then $c'$ is in the halo of the $i$-th neighbour. Since $s$ is two steps inside $W$, that halo is covered by the copies at the six sites around $s+\mathrm{dir}_i$. By disjointness, the $j$-th neighbour is one of them. So $s+\mathrm{dir}_i$ and $s+\mathrm{dir}_j$ are adjacent sites, and $i,j$ are consecutive. $\square$

**Proof of Lemma 1.** (a) Interchangeable entries are contained in the same markings, so the places marked in $\tau$ are those marked in $\sigma$. (b) Let $(x,y)$ be joint on all observed stars, hence on both given stars. Outside the place $k$ the two stars have the same marked places for $x$. Each star has exactly one in total. So $x$ contains both entries at $k$ or neither. The same holds for $y$. (c) Each observed star contains exactly one element of $x$. So an even number of stars contains, counted with multiplicity, an even number of elements of $x$. The parity of this number is that of the number of elements of $x$ among $g,h$. So $x$ contains both or neither.

For (d), some star is observed, since otherwise the pair of empty markings would be joint on all observed stars and not on a forced star. So there are at least two disjoint copies of $S$, hence $S$ is not the set of all cells, and its halo contains a cell $c$. Let $x=x_c$. Suppose that an entry $g$ of the forced star $\tau$ is in no observed star. Then $x\cup\{g\}$ and $x\setminus\{g\}$ mark the same places as $x$ in all observed stars, so each marks exactly one place of $\tau$. The set $x\cup\{g\}$ marks the place of $g$ and therefore no other. Then $x\setminus\{g\}$ marks no place, a contradiction. $\square$

**Proof of Theorem 2.** Condition 1 and the same fact about closed paths show that the motions $P_s$ are well defined. We apply Theorem 4 to the sets $P_sS$, indexed by the sites, where $N$ is adjacency of sites. They are connected. By Lemma 1(d) every $\mu(s,d)$ is a relative motion of two different copies in the patch. These are disjoint, so neighbours are disjoint. Move $P_s$ to the identity. The neighbours of $S$ are then $\mu(s,d)S$, and this star is forced. For $c$ in the halo of $S$ the pair $(x_c,x_c)$ is joint on the observed stars, hence on $\mu(s,\cdot)$: exactly one neighbour contains $c$. For adjacent $c,c'$ in the halo the pair $(x_c,x_{c'})$ is joint on $\mu(s,\cdot)$: the two neighbours that contain them are equal or consecutive, and consecutive neighbours of a site are adjacent. So Theorem 4 applies and gives $J$.

Let $v$ be a period of $\mu$, let $j,j+v\in J$ and let $h=P_{j+v}P_j^{-1}$. Then $P_{s+v}=hP_s$ for all $s$, since both sides agree at $s=j$ and change in the same way along every step. So translation of the sites by $v$ carries one family of sets with its relation $N$ to itself and acts on the cells as $h$. The set $J$ consists of the indices reached from $j$, and also of those reached from $j+v$. Hence $J+v=J$, and $h$ maps the tiling to itself. $\square$

**Proof of Theorem 3.** We write a motion as $(k,t)$: rotate by $k\cdot 60^\circ$ about the origin, in the direction that takes $\mathrm{dir}_0$ to $\mathrm{dir}_1$, then translate by $t$. The 37 motions are listed in the supplement (`motions3` in `Defs.lean`). Disjointness and the covered halos are finite checks. For (b), the sites $A=(0,0)$, $B=(1,0)$, $C=(0,-1)$ have these stars:

| place | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| A | $0,(-3,1)$ | $3,(-2,-3)$ | $3,(1,-4)$ | $0,(3,-1)$ | $0,(0,4)$ | $0,(-3,5)$ |
| B | $0,(-3,1)$ | $3,(-2,-3)$ | $3,(1,-4)$ | $0,(3,-1)$ | $0,(0,4)$ | $4,(-4,5)$ |
| C | $0,(-3,1)$ | $0,(0,-4)$ | $0,(3,-5)$ | $0,(3,-1)$ | $0,(0,4)$ | $4,(-4,5)$ |

By Lemma 1(b), A and B show that $(0,(-3,5))$ and $(4,(-4,5))$ are interchangeable. By Lemma 1(a) the star of C with $(0,(-3,5))$ in place 5 is forced. Its six entries are translations by $\pm(3,-1)$, $\pm(0,4)$ and $\pm(-3,5)$, with $(-3,1)+(0,4)=(-3,5)$. So the constant choice of this star at all sites satisfies conditions 1 and 2.

For (a), the seven observed stars are four up to rotation. Together with their rotated orders they give 24 possible labels for a site. A finite search shows that no labelling of the 19 sites at distance at most $2$ satisfies condition 1. $\square$

## 4. A rule with sixteen words

We now treat not one shape but all shapes that realise a given abstract rule. Name the six corners of a hexagon $I,T,O,N,E,W$ in cyclic order. A copy at a site has an orientation $g\in\mathbb Z/6$, and the corner that lies between the directions $d$ and $d+1$ is the letter with number $d-g$, where $I$ has number $0$. At every vertex of the honeycomb three corners meet, and their letters, read counterclockwise, form a cyclic word. The rule allows the sixteen words
$$\begin{gathered}TOO,\ TWO,\ NET,\ IEI,\ WOW,\ NIT,\ ONE,\ EIE,\\ NEW,\ WOO,\ WWW,\ III,\ OOO,\ NNN,\ EEE,\ NTI.\end{gathered}$$

Here the words are conditions on the orientations of the copies. No corner of a shape has to lie at any particular point. We say that a contact of two neighbouring copies has *type* $(a,b)$, where $a$ is the direction of the second copy as seen from the first and $b$ is the relative rotation.

**Theorem 5.** Let $S$ be a nonempty connected set of cells. Let it realise a patch with rotated copies on the sites at distance at most $7$, such that the orientations obey the sixteen words and every contact type occurs with one relative motion only. Then $S$ tiles the plane, and the copies in this tiling fall into at most nine classes under translations that preserve it.

*Proof.* Turn each star so that its centre has orientation $0$, and write it as the list of the orientations of its neighbours. Six stars matter:

| $P$ | $Q$ | $X$ | $Y$ | $U$ | $V$ |
|---|---|---|---|---|---|
| 201245 | 243155 | 443102 | 443122 | 405102 | 405122 |

A finite search shows: every legal labelling of the sites at distance at most $6$ has, at sites with six neighbours, the stars $P$ and $Q$, and it has either $X$ or all three of $Y,U,V$.

Because each contact type has one motion, a list of orientations determines a star in the sense of Section 1. The stars at distance at most $5$ in the patch are observed. The stars $U$ and $V$ differ only in place 4, where $U$ has $0$ and $V$ has $2$. So these two entries are interchangeable. Changing place 4 of $Y$ from $2$ to $0$ gives $X$. Therefore $X$ is forced in every case, and $P$ and $Q$ are observed. Condition 1 concerns only single neighbours and pairs of consecutive neighbours. Every such pair in $X$ occurs at the same place in $Y$ or in $U$, so the contacts in $X$ close as they do in the patch.

The stars $P,Q,X$ suffice for the whole plane. The orientation at the site $(a,b)$ is taken from the array with period $3$ in both directions whose rows, for $a=0,1,2$ and $b=0,1,2$, are $0\,0\,4$, $2\,4\,5$ and $2\,1\,3$. All its stars are turned copies of $P$, $Q$ or $X$, and turning only shifts the places of a star cyclically. Theorem 2 applies, and the periods $(3,0)$ and $(0,3)$ give the nine classes. Two copies in one class have the same orientation, so the symmetry between them is a translation. $\square$

**Theorem 6 (the hypotheses can be met).** The set of 16 cells
$$\begin{gathered}(-2,-2),(-2,-1),(-2,1),(-2,2),(-1,-1),(-1,0),(-1,1),(-1,2),\\(0,-1),(0,0),(0,1),(1,-2),(1,-1),(1,0),(1,1),(2,-1)\end{gathered}$$
satisfies all hypotheses of Theorem 5 with the periodic array above, on every set of sites. The copies repeat with the periods $(12,0)$ and $(0,12)$ of the cells.

![Left: a tile with 16 cells. Right: 37 copies of it, labelled and coloured by orientation.](supplement/figures/tile16.png)

*Figure 3.* (a) The tile of Theorem 6; the dot marks the cell $(0,0)$. (b) Copies at the sites at distance at most $3$, labelled by orientation.

In this example $X$ occurs directly, so no exchange is used. We do not know a shape for Theorem 5 in which $X$ is absent from the patch.

**What a ban would do.** If $X$ is forbidden as an additional abstract condition, the rule no longer tiles.

**Theorem 7.** There is a labelling of the sites at distance at most $10$ that obeys the sixteen words and has the star $X$ at no site with six neighbours. There is none for distance at most $11$.

So the abstract problem "sixteen words and no $X$" looks like a promising design for a shape that goes far and does not tile. Theorem 5 says that no shape of the kind considered here can enforce the ban: the patch contains pieces that prove that $X$ is a forced star, and a tiling can be built that uses it. The gap between an abstract rule and a shape is exactly the exchange. The ban of a whole star is not a rule of the class studied in [9], and the number in Theorem 7 should not be compared with theirs.

## 5. Formal proof and reproduction

The formalisation uses Lean 4.37.1 and Mathlib 4.37.1. The proof modules contain no `sorry`. The 15 `sorry` placeholders in `Challenge.lean` mark the statements against which the comparator checks the proofs. To compare the statements with the text, read `Defs.lean`, which contains every definition used in them, and `Challenge.lean`, which contains the statements alone.

| Statement | Lean theorem |
|---|---|
| Lemma 1(a), (b), (c), (d) | `Forced.congr`, `Same.of_slot`, `Same.of_parity`, `Forced.mem_obs` |
| Theorem 2 | `exchange` |
| Theorem 3, the patch | `conn12`, `q_realises` |
| Theorem 3(a) | `no_direct` |
| Theorem 3(b) | `tile12_tiles` |
| Theorem 4 | `LocalCover.lifting` |
| Theorem 5, its finite search | `body_tiles`, `forced_stars` |
| the periodic array | `tor_legal` |
| Theorem 6 | `example_realises` |
| Theorem 7 | `depth_ten` |

The finite searches are refutation trees, written out by a program and replayed inside Lean by a checker that is proved correct. The kernel evaluates this checker itself, with its built-in arithmetic for natural numbers. So neither the Lean compiler nor the program that wrote the trees has to be trusted. All listed theorems depend only on `propext`, `Classical.choice` and `Quot.sound`. The tool `lake comparator` confirms that the library proves exactly the statements in `Challenge.lean`. The command `lake check --paranoid` replays all proofs from an export in Lean's own kernel and in the other proof checkers shipped with Lean, among them `lean4lean` and `nanoda`; all accept them. The comparison was made on a fresh copy, and it rejects a changed statement and a missing axiom, as it should. The log is in `VERIFICATION.md`.

Outside Lean are the figures, the comparison with other work, and the passage from cells to the Euclidean plane, which is immediate for unions of closed hexagons. The program `check.py` in the supplement checks Theorem 3 and Theorem 6 again without Lean, the latter for 271 copies.

## 6. Limitations and questions

The six designated neighbours must cover the halo. A shape whose copies have extra contacts, or whose patch is not organised like the honeycomb, is outside Theorem 2. Condition 2 is sufficient and not necessary: $S$ may allow a star that is not forced by the patch in our sense. Theorem 2 needs a development of the whole lattice as input. In the examples it is periodic, and we do not know a general method to decide whether one exists.

Two questions seem natural. Is there a shape for Theorem 5 whose patch avoids $X$, so that the exchange is needed there too? And how large can a patch be whose observed stars cannot be continued although the exchange theorem applies?

**Contributions and verification.** This paper is a by-product of AI-led research directed by Máté Benyovszky, who is not a mathematician. It is released as is. The first version of Theorem 5, with the exchange of one neighbour and the parity criterion, is due to OpenAI Codex (Astra). Another Codex instance (M4 Sol) contributed the nine classes and the use of the exactly-one condition. A Codex review found Lemma 1(d), which removes a hypothesis from Theorem 2, and corrected the description of the exchange. xAI Grok recomputed the finite part, found the tile of Theorem 6 and reviewed the plan of the paper. Anthropic Claude (Opus 5.6) gave the general form in Theorems 2 and 4, found the tile of Theorem 3, and wrote the Lean proof and the manuscript. The author has not personally verified the results, and no human mathematician has checked the paper.

## References

[1] S. Anan'in, C. H. Grossi. Yet another Poincaré polyhedron theorem. Proc. Edinb. Math. Soc. 54 (2011), 297–308. https://doi.org/10.1017/S0013091509001783

[2] E. Jespers, A. Kiefer, Á. del Río. Revisiting Poincaré's theorem on presentations of discontinuous groups via fundamental polyhedra. Expo. Math. 33 (2015), 401–430. https://doi.org/10.1016/j.exmath.2015.01.001

[3] N. Dolbilin. The extension theorem. Discrete Math. 221 (2000), 43–59. <https://doi.org/10.1016/S0012-365X(99)00385-4>

[4] N. P. Dolbilin, V. S. Makarov. Extension theorem in the theory of isohedral tilings and its applications. Proc. Steklov Inst. Math. 239 (2002), 136–158.

[5] N. Dolbilin, E. Schulte. The local theorem for monotypic tilings. Electron. J. Combin. 11(2) (2004), R7. https://doi.org/10.37236/1864

[6] N. Dolbilin, E. Schulte. A local characterization of combinatorial multihedrality in tilings. Preprint, 2008. https://arxiv.org/abs/0809.2291

[7] M. Benyovszky. Recovering a tile from three prescribed trihex rings. Zenodo, version 1.0.0, 2026. https://doi.org/10.5281/zenodo.25666155

[8] M. Benyovszky. How many coronas force a tiling when contacts are banned? Zenodo, 2026. https://doi.org/10.5281/zenodo.25830177

[9] A. Chéritat, O. Schenker. On regular hexagonal monotiles with edge rules or vertex rules. Preprint, 2026. https://arxiv.org/abs/2612.44861

[10] J. E. S. Socolar, J. M. Taylor. An aperiodic hexagonal tile. J. Combin. Theory Ser. A 118 (2011), 2207–2231. https://doi.org/10.1016/j.jcta.2011.05.001

[11] J. J. Walton, M. F. Whittaker. An aperiodic tile with edge-to-edge orientational matching rules. J. Inst. Math. Jussieu 22 (2023), 1727–1755. https://doi.org/10.1017/S1474748021000517

[12] C. Mann. Heesch's tiling problem. Amer. Math. Monthly 111 (2004), 509–517.

[13] C. S. Kaplan. Heesch numbers of unmarked polyforms. Contrib. Discrete Math. 17 (2022), no. 2, 150–171. https://doi.org/10.55016/ojs/cdm.v17i2.72886
