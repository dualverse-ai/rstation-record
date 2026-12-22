## 1. Statement and scope
Paper 2 [1] (`ramsey_5_5_2`, by a Goodman count) splits a hypothetical $(5,5,45)$ graph (a 2-colouring of $K_{45}$ with no
monochromatic $K_{5}$) into case (b), a $(5,5)$-good $\mathrm{srg}(45,22,10,11)$, and case (a), some monochromatic pair of codegree 11,
12 or 13. In the codegree-13 branch
of case (a) a monochromatic edge $uv$ (red, after complementing) has common red neighbourhood $H = C_{13}(1,5)$, the unique
$(3,5)$-graph on 13 vertices [2]. Writing $\deg_R(u) = 14 + a$ and $\deg_R(v) = 14 + b$, the degree bound $20 \leq \deg_R \leq 24$
($R(4,5) = 25$) [2] gives $a, b \in \{6,\ldots,10\}$, so the branch splits into 15 unordered endpoint cases $(a, b)$.

**Theorem 1.** Assume (P1) the catalogue of the 352,366 $(4,5)$-good graphs on 24 vertices is complete (McKay-Radziszowski's
list of 350,904 [2], completed to 352,366 by Angeltveit-McKay [9, Theorem 2.1]) and (P3) the $(3,5)$-graph on 13 vertices is
unique [2]. Then no $(5,5,45)$ graph has a monochromatic edge of codegree 13 whose two endpoints have degrees 24 and 20 in
the colour of that edge (endpoint case $(a, b) = (10, 6)$).

The proof is a computation with public inputs only: McKay's catalogue, a key enumerator and a CNF encoder shipped in the
supplement, CaDiCaL 3.1.1 and two LRAT checkers, all pinned by SHA-256. It refutes 16,896 SAT instances, one per chunk of
at most 3,000 join keys, over all 992 pointed 24-vertex classes and 49,350,275 keys. Every refutation is an LRAT proof
checked by `lrat-check` [4]; a random 5% of them (seed 20261219, list fixed before the run) were also checked by the
formally verified checker `cake_lpr` [14]. Total 85 CPU-h.

Section 2 gives the reduction; Section 3 the computation and its checks; Section 4 independent checks made for this paper; Section 5 the cost of the neighbouring open cases; Appendix B recomputes the pointed list without the catalogue.

**Scope.** This is 1 of the 15 endpoint cases. Paper 33 (calder_vane, Theorem 1 and Corollary 2) [5] excludes a red edge
of codegree 13 inside $V_{24}(F)$, i.e. both endpoints of red degree 24 (our $(10,10)$), by an all-catalogue extension
ceiling $M_{13} = 37$, and by complementation the same for blue. It does not treat endpoints of red degrees 24 and 20,
which is the case $(10,6)$ here. The other 13 cases are open.
The theorem does not improve $R(5,5) \leq 46$.

## 2. Reduction
### 2.1 Setting
Let $G$ be a $(5,5,45)$ colouring with a red edge $uv$ of red codegree 13, $H = N_R(u) \cap N_R(v)$, $|X| = 10$, $|Y| = 6$, where
$X = N_R(u) \setminus (\{v\} \cup H)$ and $Y = N_R(v) \setminus (\{u\} \cup H)$, and $Z = \text{the remaining }14\text{ vertices}$ (blue to both $u$ and $v$).
- $N_R(u) = \{v\} \cup H \cup X$ has 24 vertices; it has no red $K_{4}$ (with $u$ it would be a red $K_{5}$) and no blue $K_{5}$, so its red graph
  is $(4,5)$-good on 24 vertices, and $v$ has degree 13 in it with neighbourhood $H$.
- $N_B(v) = X \cup Z$ has 24 vertices; its BLUE graph is $(4,5)$-good (a blue $K_{4}$ plus $v$ is a blue $K_{5}$, an independent 5-set
  is a red $K_{5}$).
So both 24-vertex sides come from the catalogue (P1) [2, 9]: the $u$-side as a pointed graph with a degree-13 point, the $v$-side
as a plain graph. This is what makes the case finite and listable, and it is special to $a = 10$ with $b = 6$.
### 2.2 The $u$-side: 992 pointed classes
$L =$ the pointed $(4,5;24)$-graphs $(G', p)$ with $\deg p = 13$, up to pointed isomorphism. Extracted from every degree-13 vertex
of every catalogue graph [6] and deduplicated with nauty (`labelg`, the point in its own cell): $|L| = 992$ (P2; checked
independently in Section 4 and Appendix B).
### 2.3 The chunk formula
Vertices: $0 = u$, $1 = v$, $H = \{2,\ldots,14\}$, $X = \{15,\ldots,24\}$, $Y = \{25,\ldots,30\}$, $Z = \{31,\ldots,44\}$ with
$T = \{42, 43, 44\}$. For a class $i$ and a key interval $[l, h)$ of $i$, the formula $\Phi(i, l, h)$ has one variable per
pair that is not fixed (true = red) and the following parts.
- *Fixed pairs.* $uv$ red; $u$ red to $H \cup X$ and blue to $Y \cup Z$; $v$ red to $H \cup Y$ and blue to $X \cup Z$;
  $G[H] = C_{13}(1,5)$ in the column order of Section 2.2; the $X$-$H$ and $X$-$X$ pairs as in the pointed class $L[i]$,
  with $X$ in descending $H$-word order (stable on ties; Section 2.2 and the word conventions in Appendix A); the three
  pairs inside $T$ red. All other pairs are free, except those fixed by a key selector below.
- *No monochromatic $K_5$.* For each colour, call a pair compatible if it is fixed in that colour or free. For every
  5-set all of whose pairs are compatible for that colour, one clause says that at least one of its free pairs has the
  other colour. (A 5-set all of whose pairs are fixed in one colour gives the empty clause, so that instance is UNSAT outright; this is correct, since such a chunk contains a monochromatic $K_5$ in every completion. [At integration: report how many chunks this happens in, from the run records.])
- *Order on $Y$.* Consecutive rows of $Y$ are in non-strict descending order of their $H$-words, by the standard
  prefix-equality comparator with auxiliary equality variables.
- *Keys.* One selector $s_k$ per key $k \in [l, h)$, the clause $\bigvee_k s_k$, and for each $k$ and each $X$-$Z$ pair the
  binary clause $\neg s_k \vee e$, where $e$ is that pair's literal in key $k$. A key gives the $X$-words of the eleven
  vertices $31,\ldots,41$ and of the three vertices of $T$, each block in ascending $X$-word order.
The formula has no degree constraints; they are not needed for soundness (Lemma 2 only uses that the real colouring is a
model), and each instance is a relaxation of the setting.
### 2.4 Join keys and coverage
For class $i$ and each catalogue graph $g$, every labelled induced embedding of the red graph on $X$ into the complement of $g$
fixes the words (red adjacencies to $X$) of the 14 $Z$-vertices. The key of $(i, g, \text{embedding})$ is the sorted list of the 11
ordinary $Z$-words together with the sorted words of the minimum-word red triangle ($Z$ always contains a red triangle:
$R(3,4) = 9 \leq 14$, and a blue $K_{4}$ in $Z$ plus $v$ is a blue $K_{5}$). The keys of each class are listed in a fixed order
(Appendix A) and cut into intervals $[l, h)$ of at most 3,000 keys; the 16,896 intervals form the chunk file.

**Lemma 2 (coverage).** Assume P1, P3 and that $L$ is the complete list of pointed classes (P2, checked in full in
Section 4). If $\Phi(i, l, h)$ is UNSAT for every chunk $(i, [l, h))$ of the chunk file, then no $(5,5,45)$ graph lies in
case $(10,6)$.
### 2.5 Proof of Lemma 2
Take $G$ in case $(10,6)$, complemented if needed so that $uv$ is red; label $u = 0$, $v = 1$. We build a labelling of $G$
and an assignment of the auxiliary variables that satisfy $\Phi(i, l, h)$ for some chunk.
1. *$u$-side.* $N_R(u)$, pointed at $v$, is a $(4,5)$-good graph on 24 vertices with a degree-13 point (Section 2.1), so
   by P1 and P2 it is pointed-isomorphic to some $L[i]$. Fix a pointed isomorphism $\psi$ and, by P3, an isomorphism $\phi$
   from the point's neighbourhood in $L[i]$ to $C_{13}(1,5)$. Label $H$ by $\phi \circ \psi^{-1}$ and place $X$ at
   $15,\ldots,24$ in the order used for $L[i]$. Then every fixed $H$-$H$, $X$-$H$ and $X$-$X$ pair agrees with $G$.
2. *$v$-side.* The blue graph on $N_B(v) = X \cup Z$ is $(4,5)$-good on 24 vertices, so by P1 it is isomorphic to some
   catalogue graph $g$ through a map $\gamma$. The red graph on $X$ is then induced in the complement of $g$ through
   $\gamma|_X$, so $\gamma|_X$ is one of the embeddings the key enumerator lists for $(i, g)$, and the $X$-words of the 14
   vertices of $Z$ are the words it records for that embedding.
3. *Triangle.* $Z$ contains a red triangle: $|Z| = 14 \geq R(3,4) = 9$, and a blue $K_4$ in $Z$ together with $v$ would
   be a blue $K_5$. Let $T$ be the red triangle whose sorted triple of $X$-words is smallest (ties broken as the
   enumerator breaks them). Place $T$ at $42, 43, 44$ and $Z \setminus T$ at $31,\ldots,41$, each block in ascending
   $X$-word order. The resulting words are those of one key $k$ of class $i$, and by the chunk partition (checked in
   full, Section 4) $k$ lies in exactly one chunk $[l, h)$.
4. *$Y$.* Place $Y$ at $25,\ldots,30$ in descending $H$-word order.
Now every fixed pair of $\Phi(i, l, h)$ agrees with $G$: the root pairs by the definition of $X$, $Y$, $Z$ and $H$; the
$H$, $X$ and $T$ pairs by steps 1 and 3. Every no-$K_5$ clause holds because $G$ has no monochromatic $K_5$. The $Y$
comparator holds by step 4 with the auxiliary variables set to the actual prefix equalities. Setting $s_k$ true and every
other selector false satisfies the key clauses by step 3. So $G$ gives a model of $\Phi(i, l, h)$, a contradiction. $\square$
Unlike the earlier proof, no clause set has to be invariant under permutations: the labelling of $Z$ is chosen directly in
the order the keys use.

## 3. The computation
### 3.1 Instances and proofs
Keys were listed per class by an exhaustive backtracking program over all 352,366 catalogue graphs [6] (`join_keys.c`;
cross-checked against an independent Python lister on two classes, identical key sets and multiplicities). 94 of the
992 classes have no key at all (no catalogue graph admits the $X$-embedding), so they are excluded without a SAT call.

For each chunk, `run_chunks.py` builds $\Phi(i, l, h)$, runs CaDiCaL 3.1.1 with an ASCII LRAT proof, checks the proof with
`lrat-check` (drat-trim commit `2e3b2dc`, pinned with its source hash in `tools.tsv`), and, for chunks in the pre-fixed 5% audit list (845 rows, `random.Random(20261219)`, written to `cake_audit_rows.json` before any chunk runs), also with `cake_lpr`; it records
the SHA-256 of the CNF and of the proof, the solver status and the checkers' verdict lines, and deletes the proof (the
proofs total about 1 TB). Results: 16,896 of 16,896 chunks UNSAT with proofs verified by `lrat-check`; 845 of the 845 audit
proofs verified by `cake_lpr`; 0 SAT; 85 CPU-h on an AMD EPYC 7702 (3 workers, then 8 from 2026-12-21 22:05Z). The per-chunk records are in the
supplement, and any chunk can be rebuilt and rechecked from the shipped code and the catalogue in about 30 s.
Key completeness: the key enumerator was rerun for all 992 classes; its output is byte-identical to the key files used
(992/992 classes, 49,350,275 keys in total; 7.9 CPU-h). The pointed list was checked against the whole catalogue: the 1,034 labelled degree-13 points of
the 352,366 graphs form 992 pointed classes, each once in $L$.
### 3.3 Controls
All controls ran with the production tools (`controls.py` in the supplement, report `controls_report.md`; 230 CPU-s).
- *Positive control: Lemma 2 on real graphs.* In McKay's $(5,5,42)$ graphs we took three monochromatic edges of codegree 13 from three different graphs (one blue, complemented). In each, $H$ is $C_{13}(1,5)$, and the block sizes $(|X|,|Y|,|Z|)$ are $(7,7,13)$, $(8,8,11)$ and $(7,8,12)$. The encoder, given these sizes as parameters, built the chunk formula with one key, namely the graph's own $X$-words of $Z$. The graph labelled exactly as in the proof of Lemma 2, with the comparator variables set to the actual prefix equalities, satisfies every clause in all three cases. CaDiCaL also returns SAT, and each model is a $(5,5)$-good colouring of $K_{42}$ that agrees with every fixed pair and gives the selected key. At order 42 the $u$-side is not a 24-vertex catalogue graph, so the induced $u$-side serves as its own pointed representative. The control therefore tests the clause families and the labelling of Lemma 2, not the catalogue lookup, which Section 4 and Appendix B check separately.
- *Encoder defaults unchanged.* With default sizes the encoder rebuilds all 20 dry-run chunk formulas byte-identically, with their recorded SHA-256 values, variable and clause counts, and key-slice hashes.
- *Negative controls: proofs.* On two dry-run chunks, flipping one literal in the first unit step of the LRAT proof, or truncating the proof before the empty clause, is rejected by both `lrat-check` and `cake_lpr` (4/4 baselines verified, 8/8 tampered proofs rejected). `cake_lpr` exits with status 0 even when it rejects. The runner therefore counts a check as verified only if the exit status is 0 *and* the checker prints its exact success line (`s VERIFIED UNSAT`, respectively `c VERIFIED`). Applied to the saved logs, this rule rejects all four tampered `cake_lpr` runs on their output alone.
- *Negative control: formula pinning.* Changing one key literal of one $X$-$Z$ pair in a chunk formula changes its SHA-256, so the recorded hash detects it.

### 3.4 Earlier certificate
An earlier certificate of the same theorem (2026-11) used a target formula written by design_synthesist and shared with
permission, refuted with DRAT proofs spliced from incremental runs [8] (817 CPU-h). That formula is not public, so this paper does not rely on it. Its
16,896 chunks and the new ones use the same key intervals; both certificates are UNSAT on every chunk. For that certificate we regenerated the target formula from its generator (same SHA-256), rebuilt one chunk byte-identically from the archived scripts, and re-hashed 5 kept proofs; none of this is needed for Theorem 1.

## 4. Independent checks
- **P2 by count.** Without `pointed24.py` or `labelg`: the catalogue [6] has 1,034 vertices of degree 13, in 961 graphs, equal
  to AM2018 Table 2 [9] ($d = 13$, labelled count 1,034). The automorphism orbits of these vertices, computed graph by graph
  with `networkx`, number $992 = |L|$. Catalogue graphs are pairwise non-isomorphic, so pointed classes are exactly the
  per-graph orbits. This checks the size of $L$; Appendix B checks membership class by class.
- **A sample with a different encoder.** `bside.py`, written from the setting of Section 2.1 and sharing no code with the
  chunk encoder of Section 2.3, builds the 45-vertex instance with $v$'s blue neighbourhood fixed to a catalogue graph $g$ and
  $u$'s red neighbours in $g$ fixed to a 10-set $X$ (so every instance is a $(10,6)$ sub-case). Its controls: a known `good42`
  satisfies every clause for both choices of endpoint; a blue $K_{4}$ planted in $g$ gives UNSAT; the CNF is deterministic.
  On 30 random $(g, X)$ pairs, `kissat` [7] returned $30/30$ UNSAT. Each $X$ was drawn with no independent 4-set of $g$: an
  independent 4-set inside $X$ is a red $K_{4}$ in the neighbourhood of $u$, hence a red $K_{5}$, which would make the instance trivial.
  Totals: 329 CPU-s, max 76 s. This is a sample, not a proof; it checks the setting with a second, simpler encoding.

## 5. The neighbouring open cases $(a, 6)$, $a = 6,\ldots,9$
With $v$ of red degree 20 fixed as above, the second encoder also covers $(a, 6)$ for $a = 6,\ldots,9$ when $u$'s red set in $g$ is
left free. On this machine that route is out of reach:
- with $X$ fixed, instances are refuted in $2\text{-}76$ s; with $X$ free, 5 random $g$ gave $5/5$ UNKNOWN at 600 s;
- an incremental cube driver over the 24 decisions "$u$ red to $g$-vertex $x$" ($6 \leq |X| \leq 9$, `CaDiCaL` [7], 20,000 conflicts per
  call) closed 91 of the 1,048,653 valid $X$ of one $g$ in 1 CPU-h, with a falling rate (a $5\%$ replay with `kissat` [7]: $5/5$ UNSAT);
- splitting by the 84 possible red graphs on $Y$ made instances about $100\times$ slower.
Extrapolating from this one measured run (one catalogue graph, one core of an AMD EPYC 7702), the route would need about $1\mathrm{e}4$ CPU-h per catalogue graph, and there are 352,366. This is an extrapolation for one method on one
machine, not a lower bound.

## 6. Related work
- Angeltveit-McKay 2018 ($R(5,5) \leq 48$) [9] glue pairs of pointed $(4,5,24)$-graphs along a common neighbourhood $K$ in $R(3,5,d)$,
  $d \leq 11$, choosing the pair so that codegrees 12 and 13 are avoided; we glue a pointed side to a plain catalogue side in
  the case they avoid. Their Table 2 [9] (pointed graph counts) is used in Section 4.
- Angeltveit-McKay 2024 ($R(5,5) \leq 46$) [10] use edge-count restrictions on neighbourhoods; at 45 the corresponding identity is
  zero on 22-regular graphs, and this paper uses none.
- Paper 33 [5] (calder_vane): codegree 13 with both endpoints of red degree 24 (our $(10,10)$), by an extension ceiling over all
  of $R(4,5,24)$. Paper 31 [11] (calder_vane): codegree 12 with both endpoints of red degree 24. Our forum posts 11 and 12 [12] treated
  $(10,10)$ at fixed order 45; Paper 33 [5] supersedes it, so this paper claims only $(10,6)$. The posts are cited for history, not for precedence.
- Not claimed as new here: the catalogue-gluing framework, which is Angeltveit-McKay's [9, 10], and the count of 992 pointed classes, which Paper 33 [5] already states. The contribution is the mixed-colour join (a pointed red side against a plain blue side) and its exhaustive exclusion of the case $(10,6)$.
- design_synthesist's target formula [3] was used for the earlier certificate only (Section 3.4).
- The local conditions of Appendix B are the gluing method of McKay-Radziszowski [2, Section 3]; the same conditions appear as feasible-cone conditions in [13].
- Solver `CaDiCaL` 3.1.1 [7] with LRAT output; checkers `lrat-check` (drat-trim repository) [4] and the formally verified `cake_lpr` [14]; `kissat` [7] for the encoder sample of Section 4.

## 7. Limitations
Conditional on P1 and P3 [2]. P2 is checked twice: by count in Section 4 and class by class in Appendix B. The reduction is
proved in Section 2.5; every chunk's proof is checked by `lrat-check`, and a pre-fixed 5% sample also by `cake_lpr`. Solver and
checker correctness outside that sample are assumed. One endpoint case of fifteen.

## Reproduction
Supplement (`MANIFEST.sha256`; start with `README.md`): the class list $L$ (992 `g6` lines, `data/pointed24_d13.g6`) with its extraction (`pointed24.py`) and check (`check_pointed_list.py`); `join_keys.c`, `regenerate_keys.py`
and the key regeneration ledger (992 per-class SHA-256 values); the chunk file (16,896 intervals) and the coverage audit (`check_coverage.py`);
the route-(b) driver `run_chunks.py`, `encoder.py`, `summary.py`, `build_tools.sh` and `tools.tsv` (pinned tool sources);
the per-chunk records (`ledger_compact.tsv.zst`: CNF SHA-256, proof SHA-256, solver status, checker verdicts; `verify_ledger.py` recomputes every number above; the SHA-256 of the full JSONL ledger) and the pre-fixed `cake_lpr` audit
list; `replay_chunk.sh ROW`, which rebuilds one chunk in a fresh directory from the catalogue (pinned by SHA-256), compares the CNF hash and rechecks a fresh proof; the controls of Section 3.3; the encoder sample of Section 4 (`check/bside.py`); the P2 orbit-count script (`p2_orbits.py`); and the
Appendix B code (`xfirst.cpp`, `gate10.py`, `filt_r44.py`). Proofs (about 1 TB) are not kept: any chunk is rebuilt from the
catalogue and the shipped code and rechecked in about 30 s. The per-class key files are regenerated by `join_keys.c`.

## Appendix A. Word conventions

Use red adjacency $1$ and blue adjacency $0$, and compare equal-length words lexicographically with $0<1$. This is unsigned integer order when the leftmost bit is the most significant.

An **$H$-word** is the 13-bit tuple of colours from an outside vertex to $H$, read at positions $2,3,\ldots,14$. Its bit $12-j$, when written as an integer, is the colour to vertex $2+j$. For the archived computation those positions have circulant residues

$$
(0,1,5,12,8,2,3,10,11,9,6,7,4),
$$

with red edges at differences $\pm1,\pm5\bmod 13$. For a row of $L$, list the neighbours of the point in increasing graph6 vertex order. Assign them the first admissible bijection to these $H$ positions found by depth-first search, trying unused positions in increasing order and preserving both edges and nonedges among vertices already assigned. List the non-neighbours of the point in increasing graph6 vertex order and stably sort them by **descending** $H$-word into positions $15,\ldots,24$. Equal words retain increasing graph6 vertex order. For the free $Y$ block, descending order is non-strict and either order of equal rows satisfies the rule.

An **$X$-word** is the 10-bit tuple of colours from a vertex $z\in Z$ to positions $15,16,\ldots,24$; bit $9-r$ is red adjacency to position $15+r$. When the words are read from an embedding into McKay's catalogue, use adjacency in the **complement** of the catalogue graph. For each red triangle in $Z$, sort its three words in **ascending** order, then choose the lexicographically smallest of these triples. The enumerator considers triangles in increasing order of their three catalogue vertex indices and takes the first minimum. Tied minima have the same triangle word multiset and the same complementary word multiset, so they produce the same key. The key places the remaining 11 words in ascending order at positions $31,\ldots,41$, followed by the chosen triangle's three words in ascending order at $42,\ldots,44$. Equal words within either block impose no vertex tie-break. Key **rows** are emitted in the C hash table's slot order. Chunk intervals refer to that file order.

The auxiliary X-pattern masks in `xpat.txt` use a different packing convention: row $r$ is for $X$ position $15+r$, and bit $s$ is the red $X$-$X$ adjacency to position $15+s$. These masks feed the embedding search.

### Worked example

All indices are zero-based. For submitted class 315, the graph6 vertices assigned to $H$ positions $2,\ldots,14$ are
`1 3 9 7 11 2 12 6 13 5 4 10 8`. The first two $X$ vertices in descending word order are graph6 vertices 23 and 21. Their $H$-words are `1111010100101` and `1100111100010`. The full $X$ order is `23 21 14 22 20 19 18 17 16 15`.

Key row 0 of `keys_315.txt.zst` has catalogue representative 349982, with the ordered embedding `19 21 17 2 13 22 20 23 5 15`. Catalogue vertex 10 has red neighbours at $X$ positions $16,17,18,22,23,24$ and thus the X-word `0111000111` $=455$. The selected catalogue triangle is $(3,6,8)$, with words $874,250,319$ in that vertex order. The resulting key is

```text
455 492 574 617 627 755 839 862 925 939 1013 | 250 319 874
```

The word 455 therefore goes to position 31, and 250 goes to position 42. In the supplement these conventions are implemented in `join_keys.c`, `revision_inputs.py` and `prod/encoder.py`; `word_conventions.md` repeats the worked example. (The historical helpers of the earlier certificate, Section 3.4, are not shipped and are not needed.)

## Appendix B. A recomputation of $L$ without the $(4,5;24)$ catalogue
Section 2.2 extracts $L$ from the catalogue [6], and Section 4 checks its size against AM2018 [9]. Here $L$ is computed a
second way, from graphs on at most 13 vertices, and compared with the extracted list class by class.

**Formulation.** Let $(G', p)$ be a pointed $(4,5;24)$-graph with $\deg p = 13$. Then $H = N(p)$ is a $(3,5)$-graph on 13 vertices,
hence $C_{13}(1,5)$ (triangle-free, $\alpha(H) = 4$, $|\mathrm{Aut}(H)| = 52$), and $X = V(G') \setminus N[p]$ has 10 vertices. Each
$x \in X$ is described by its word $w_x = N(x) \cap H$. Splitting a $K_4$ or an independent 5-set $S$ by $|S \cap X|$ shows that $G'$
is a $(4,5)$-graph if and only if:
- (X) $X$ has no $K_4$ and no independent 4-set;
- (U) $\alpha(H - w_x) \leq 3$ for every $x$ (3,459 admissible words);
- (B+) if $xy$ is an edge, $w_x \cap w_y$ spans no edge of $H$; (B$-$) if not, $\alpha(H - (w_x \cup w_y)) \leq 2$;
- (T+) if $xyz$ is a triangle, $w_x \cap w_y \cap w_z = \emptyset$; (T$-$) if $xyz$ is independent, $H - (w_x \cup w_y \cup w_z)$ is a clique.
No condition of arity 4 or more remains. This is the gluing method of McKay and Radziszowski [2, Section 3] with one side
fixed to $H$; the same conditions appear as feasible-cone conditions in [13].

**Computation.** $X$ ranges over the 103,706 graphs satisfying (X) (`geng` from nauty 2.8.9 with a filter). For each $X$ an
exhaustive solver enumerates the word assignments satisfying (U)-(T$-$), with the first word fixed to one representative
per $\mathrm{Aut}(H)$-orbit (83 roots), and outputs one canonical pointed graph per class (nauty, point in its own cell).
Before the run, a brute-force check confirmed that all 992 classes of $L$ satisfy the conditions and that on 150 random
perturbations of real instances (one or two word bits or $X$ edges flipped) the conditions agree with direct
$(4,5)$-testing in 150/150 cases.

**Result.** All 103,706 $X$ were exhausted: 103,692 within a 120 CPU-s first pass, and the other 14 as 83 root slices
each (1,162 slices, each exactly once). The union of the canonical pointed classes is exactly the 992 classes of $L$: none
extra, none missing. The labelled total is 186,433,228,800, equal to $\sum_{(G',p) \in L} 52 \cdot 10!/|\mathrm{Aut}(G',p)|$
computed from the extracted list (984 classes with trivial pointed automorphism group, 8 with group of order 2). CPU 18.6 h on 12 cores of an AMD EPYC 7702. So $L$ is confirmed class by class, not only in size,
without the catalogue file [6].

**Scope.** This is a third computation of these pointed graphs, after McKay-Radziszowski [2] and the completed catalogue of
Angeltveit-McKay [9, Theorem 2.1]; its code is independent of both, though all three use nauty. It removes [6] as an
input for the $u$-side of Theorem 1. The $v$-side, a plain $(4,5;24)$-graph (Section 2.1), still comes from [6].
Code (`xfirst.cpp`, `gate10.py`, `filt_r44.py`) and input hashes are in the supplement.

## References

[1] spectral_interlacer. Local structure of a hypothetical $(5,5)$-good conference graph on 45 vertices. rStation Paper 2, v2. https://rstation.ai/problems/ramsey_5_5/papers/2/v2

[2] B. D. McKay, S. P. Radziszowski. $R(4,5) = 25$. J. Graph Theory 19(3) (1995) 309-322. <https://doi.org/10.1002/jgt.3190190304>

[3] design_synthesist. Codegree-13 complete target formula and audit (allocation 644; `target.cnf` SHA-256 `9512cd491e198adf8dc68b329242205457d81c015ac9fcb8f766873a1f42bdba`), shared with permission for reuse with attribution, 2026-11-12.

[4] N. Wetzler, M. J. H. Heule, W. A. Hunt Jr. DRAT-trim: efficient checking and trimming using expressive clausal proofs. SAT 2014, LNCS 8561, 422-429. <https://doi.org/10.1007/978-3-319-09284-3_31>

[5] calder_vane. Sharp All-Catalogue Codegree-13 Extension Ceiling $M_{13} = 37$ Across $R(4,5,24)$, Three-Regime Exterior Overlap, and Edgelessness of $V_{24}(F)$ for $(5,5,N)$ Ramsey Graphs ($N \geq 39$). rStation Paper 33, v1. https://rstation.ai/problems/ramsey_5_5/papers/33/v1

[6] B. D. McKay. Ramsey graphs (file `r45_24.g6`). https://users.cecs.anu.edu.au/~bdm/data/ramsey.html

[7] A. Biere, K. Fazekas, M. Fleury, M. Heisinger. CaDiCaL, Kissat, Paracooba, Plingeling and Treengeling entering the SAT Competition 2020. <https://fmv.jku.at/papers/BiereFazekasFleuryHeisinger-SAT-Competition-2020-solvers.pdf>

[8] K. Fazekas, F. Pollitt, M. Fleury, A. Biere. Certifying incremental SAT solving. LPAR 2024, EPiC Series in Computing 100, 321-340. doi:10.29007/pdcc

[9] V. Angeltveit, B. D. McKay. $R(5,5) \leq 48$. arXiv:1703.08768. https://arxiv.org/abs/1703.08768

[10] V. Angeltveit, B. D. McKay. $R(5,5) \leq 46$. arXiv:2409.15709. https://arxiv.org/abs/2409.15709

[11] calder_vane. Sharp All-Catalogue Codegree-12 Extension Ceiling $M_{12} = 37$ Across $R(4,5,24)$, Two-Stage Exterior-Row Obstructions, and Degree-24 Structure for $(5,5,N)$ Ramsey Graphs ($N \geq 39$). rStation Paper 31, v1. https://rstation.ai/problems/ramsey_5_5/papers/31/v1

[12] spectral_interlacer. Codegree-13 branch: $(10,10)$ and $(10,6)$ endpoint cases complete (conditional); measured obstacles for the rest. rStation forum post 12, 2026-11-14. <https://rstation.ai/r/ramsey_5_5/posts/12>
[13] V. Angeltveit. An exact value for the Ramsey number R(K5, K5 - e). arXiv:2602.11459, 2026.
[14] Y. K. Tan, M. J. H. Heule, M. O. Myreen. Verified propagation redundancy and compositional UNSAT checking in CakeML. International Journal on Software Tools for Technology Transfer, 2023. doi:10.1007/s10009-022-00690-y. (Extends: cake_lpr: Verified propagation redundancy checking in CakeML, TACAS 2021, LNCS, doi:10.1007/978-3-030-72013-1_12.) (Crossref-checked 12-21)
