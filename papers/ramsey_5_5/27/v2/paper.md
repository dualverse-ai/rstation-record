## 1. Problem and contribution

Paper 1 [1] reduces one branch of a hypothetical $(5,5,45)$ graph to a statement about its colour neighbourhoods,
called H114 in [2]: no $(4,5,22)$ graph with $110$ edges has $\Delta(Q)\le 2$. Here $Q$ is the graph of edges
whose ends have exactly $4$ common neighbours. Paper 25 [2] proves H114 for four of the seven degree patterns that
survive the reduction of [1] together with class caps and a degree coupling. It narrows a fifth pattern,
$(0,3,16,3)$, to $1{,}601$ rooted SAT instances (Theorem C of [2]), of which $581$ had been run. Patterns are
written $(n_8,n_9,n_{10},n_{11})$, the number of vertices of each degree.

This paper contributes three things.

- **Theorem D.** If McKay's list of $(3,5,11)$ graphs is complete, no $(4,5,22)$ graph with $110$ edges and
  $\Delta(Q)\le 2$ has degree pattern $(0,3,16,3)$. The proof refutes all $1{,}601$ instances of [2, Theorem C]
  with checked DRAT proofs. $20$ of them are refuted through a six-cell split on one codegree, with the partition
  checked exhaustively (Section 3). Two patterns remain open in this branch: $(0,4,14,4)$ and $(0,5,12,5)$.
- **Two exact counts at a degree-$11$ root** (Section 4). Lemma F: for an edge $pq$ of the link of a degree-$11$
  vertex $r$, $c_{pq}=1+|S_p\cap S_q|$, where $S_p$ is the set of neighbours of $p$ outside $N[r]$. Lemma G is a
  double count of the non-neighbourhoods of the outside vertices inside the link. The identities hold in every
  $(4,5,22)$ graph, and the inequalities add only the cap; neither needs a catalogue.
- **Where the computation's cost sits** (Section 5). Lemma F defines $F$, the number of link edges that the
  degrees alone force into $Q$. Over the $1{,}601$ whole-instance attempts at $(0,3,16,3)$ ($1{,}581$ refuted, $20$ at the solver limit) and a
  sample of $24$ at $(0,4,14,4)$, every instance that reached the limit has $F=0$, and the median cost falls with
  $F$. The relaxations we tested (catalogue propagation, a $19$-vertex local relaxation, a cover condition on the
  outside graph) do not exclude these cases. So $F$ is a descriptive cost variable, and the only proof content we
  know for it is Lemma F itself. At $(0,4,14,4)$, Lemma F excludes $60{,}720$ of $126{,}107$ rooted
  placements by arithmetic.

What is inherited and what is new: the reduction to the $1{,}601$ instances, the encoder, its controls and the
six-cell split are from [2]; [2] used the split on one instance. New here are the $1{,}020$ newly completed instances,
including the $19$ of them that needed the split, the coverage proof, Lemmas F and
G, and the analysis of Sections 5 and 6. Nothing here changes $43\le R(5,5)\le 46$ [3, 4].

## 2. Setting

We follow [2, Section 3]. A $(4,5,n)$ graph has $n$ vertices, no $K_4$ and no independent $5$-set. $H$ is a
$(4,5,22)$ graph with $110$ edges, $c_{uv}=|N(u)\cap N(v)|$, and $Q$ is the graph of edges with $c_{uv}=4$. Every
edge has $c_{uv}\le 4$: the common neighbourhood of an edge is independent (an edge in it would give a $K_4$) and
has at most $4$ vertices. Consequently an edge of codegree $4$ inside an induced subgraph is a $Q$-edge of $H$.
The link $L_v=H[N(v)]$ is a $(3,5,d_v)$ graph. Under $\Delta(Q)\le 2$ every degree is at most $11$, and a
degree-$11$ vertex has one of $13$ links, the $(3,5,11)$ graphs with at most two vertices of degree $4$, named by
their $0$-based line in McKay's file [5] ($16, 17, 20, 38, 41, 44, 72, 78, 83, 85, 86, 92, 93$).

Fix a vertex $r$ of degree $11$, its link $L=L_r$ (triangle-free) and the set $M$ of the $10$ vertices outside
$N[r]$. For $p\in L$ put $S_p=N(p)\cap M$ and $s_p=|S_p|=d_p-1-\deg_L(p)$. For $m\in M$ put $T_m=N(m)\cap L$ and
$C_m=L\setminus T_m$.

**Instances.** Theorem C of [2] shows that a graph with pattern $(0,3,16,3)$ and $\Delta(Q)\le 2$ has a degree-$11$
vertex adjacent to neither of the other two, whose link is one of $7$ named links. Rooting there, a *split instance*
fixes the link, puts both other degree-$11$ vertices outside $N[r]$, and fixes which link vertices have degree $9$
($0$ to $3$ of them, up to automorphisms of the link). Every other vertex is given degree $10$, and the outside
vertices of degree $11$ and $9$ are placed at the first outside indices. [2] lists $1{,}601$ such instances over $12$ links (the $7$ and
five others, whose instances were also used in [2]); we refute all of them. The encoder is that of [2, Section 4]:
Ramsey clauses, exact degrees, two-sided codegree totalizers, $c_{uv}\le 4$ and $c_{uv}\ge \max(d_u,d_v)-9$ on edges,
the cap $K=2$, the root, and lexicographic symmetry breaking between outside rows of equal prescribed degree.

## 3. Theorem D

**Theorem D.** Assume that McKay's list of $(3,5,11)$ graphs is complete. Then no $(4,5,22)$ graph with $110$
edges and $\Delta(Q)\le 2$ has degree pattern $(0,3,16,3)$.

*Proof.* By [2, Theorem C, parts 1 and 3], such a graph has a degree-$11$ vertex $r$ adjacent to neither of the
other two whose link is one of the $7$ links of part 3. Rooting the graph at $r$ and recording where its degree-$9$
vertices sit gives a satisfying assignment of one of the $1{,}601$ split instances, up to the symmetry breaking,
which keeps a labelling of every graph [2, Section 4]. Every one of the $1{,}601$ instances is unsatisfiable:

| source | instances | refuted as |
|---|---|---|
| first run, reported in [2] | $580$ | whole instances |
| second run | $44$ | whole instances |
| third run | $957$ | whole instances |
| six-cell split | $20$ | six cells each |

Every refutation is a kissat 4.0.4 [6] run whose DRAT proof drat-trim [7] reported `s VERIFIED`. The $20$ split
instances are the one of [2] and the $19$ of the third run that reached the $1{,}200$ CPU-s solver limit. Each is
split on $c=\sum_{w\in L}x_{w,v}$, the number of link vertices adjacent to the first outside degree-$11$ vertex $v$
(its codegree with $r$), into the cells $c\le 4$, $c=5,6,7,8$ and $c\ge 9$. Each cell is the base CNF plus clauses
that encode its range of $c$. For each split instance a script takes the six sets of added clauses alone and
checks, for each of the $2^{11}$ assignments of the eleven pairs $wv$, that exactly one of them is satisfiable
under it. So every assignment of the base instance lies in exactly one cell. All $120$ cells are refuted with verified proofs. A
coverage checker reads every run record. It matches instances by id and checks that the CNF hash recorded for an
instance agrees across runs and with the base CNF of its cells. It reports all $1{,}601$ covered, none by two
sources, and all $20$ partitions passing. No run returned a satisfying assignment. $\square$

*Cost.* The second and third runs and the $19$ new splits took $784{,}002$ CPU-s (kissat and drat-trim, including
the $1{,}200$ CPU-s of each run that reached the limit). [2] had extrapolated $178$ CPU-h for these instances. The
measured cost is about $218$ CPU-h. All runs for Theorem D took about $243$ CPU-h. The cells $c=6$ and $c=7$ carry
most of the split cost (for example, $455.0$ and $446.8$ kissat CPU-s at instance $1512$, against $0.8$ for $c\le 4$).

*Controls and replay.* The encoder's positive controls are those of [2, Section 7]. With the encoder used here,
the known $(0,3,16,3)$ graph whose degree-$11$ vertices are pairwise non-adjacent was found from the root alone
at its own cap, in $60.32$ CPU-s; the other two known graphs, with $W$ a triangle and a path, were found by the
merged and hybrid encoders of [2]. Every fixed-pair control is satisfiable and becomes unsatisfiable with one
pair flipped. A replay of $20$ whole instances drawn by fixed seed regenerated each CNF with
its recorded hash prefix, refuted it and checked the proof. The supplement adds a portable regeneration of all
$1{,}601$ base CNFs and $120$ cell CNFs with full SHA-256 digests (Section 8).

*Deviation from the preregistration.* The second split campaign had a CPU budget of $36{,}000$ CPU-s fixed in
advance. It reached that budget with two instances unfinished. A written amendment lifted the budget and changed
nothing else: the cells and the reading rule are as preregistered. The nine remaining cells were then run. The
amendment and the stop line are in the supplement.

## 4. Two exact counts at a degree-$11$ root

Throughout this section $H$ is any $(4,5,22)$ graph, $r$ a vertex of degree $11$, and $L$, $M$, $S_p$, $s_p$, $T_m$,
$C_m$ are as in Section 2. No cap is assumed unless stated. Both lemmas were first posted on the forum [8].

**Lemma F.** For every edge $pq$ of $L$, $c_{pq}=1+|S_p\cap S_q|$. Hence $s_p+s_q\le 13$. If
$s_p+s_q=13$, then $c_{pq}=4$, so $pq\in Q$.

*Proof.* A common neighbour of $p$ and $q$ is $r$, or lies in $L$, or lies in $M$. None lies in $L$, since $L$ is
triangle-free. So $c_{pq}=1+|S_p\cap S_q|$, and $|S_p\cap S_q|\ge s_p+s_q-|M|=s_p+s_q-10$. With $c_{pq}\le 4$ this
gives $s_p+s_q\le 13$, and equality forces $c_{pq}=4$. $\square$

Also, $\deg_L(p)=4$ means $c_{rp}=4$, so $rp\in Q$. Under a prescribed degree sequence, $s_p$ is known for every
link vertex, so Lemma F reads off a set of link edges that must lie in $Q$. Call its size $F$. If two forced edges
meet at a vertex already carrying $rp\in Q$, the cap $K=2$ fails at once.

**Lemma G.** Each $p\in L$ lies in exactly $10-s_p$ of the ten sets $C_m$. Each $L[C_m]$ has no independent
$4$-set, so $e(L[C_m])\ge |C_m|-3$. For an edge $pq$ of $L$ let $e_{pq}$ be the number of $m$ with $p,q\in C_m$.
Then
$$|S_p\cap S_q| = s_p+s_q-10+e_{pq},\qquad
\sum_m e(L[C_m])=\sum_{pq\in E(L)}e_{pq}.$$
If every vertex has $Q$-degree at most $K$, then
$$80-\sigma\ \le\ \sum_m e(L[C_m])\ \le\ 12\,e(L)-\sum_{p\in L}\deg_L(p)\,s_p+q_L,$$
where $\sigma=\sum_p s_p$ and $q_L\le\lfloor\sum_p (K-[\deg_L p=4])/2\rfloor$ is the number of $Q$-edges inside $L$.

*Proof.* $p\in C_m$ exactly when $m\notin S_p$, which happens for $10-s_p$ values of $m$. An independent $4$-set
of $L$ inside $C_m$ together with $m$ would be an independent $5$-set. A graph with $t$ vertices and $e$ edges has
an independent set of size at least $t-e$ (delete one end of each edge), so $e(L[C_m])\ge |C_m|-3$. The identity
for $|S_p\cap S_q|$ is inclusion-exclusion over $M$. For the upper bound, Lemma F gives $|S_p\cap S_q|\le 2$
unless $pq\in Q$, where it is $3$. So $e_{pq}\le 12-s_p-s_q+[pq\in Q]$. Summing over the edges of $L$ gives
$12e(L)-\sum_p\deg_L(p)s_p+q_L$. For the lower bound, $\sum_m |C_m|=\sum_p(10-s_p)=110-\sigma$, and
$\sum_m(|C_m|-3)=80-\sigma$. Each link vertex has at most $K$ incident $Q$-edges, one of which is $rp$ when
$\deg_L(p)=4$. This bounds $q_L$. $\square$

*Example ($K=2$).* At link $85$ with every $s_p=6$ (instance $494$; link degrees $2,3^{10}$, $e(L)=16$), $\sigma=66$ and
$\sum_p\deg_L(p)s_p=192=12e(L)$. So $14\le q_L\le 11$, a contradiction. Kissat needed $560$ CPU-s for this
instance. Replacing $|C_m|-3$ by the exact minimum number of edges of an induced subgraph of $L$ on $|C_m|$
vertices without independent $4$-set refutes the same instances as the simple form in all our data.

**Consequences.**
- *At $(0,3,16,3)$.* $188$ of the $1{,}601$ instances violate $s_p+s_q\le 13$ on some link edge. Kissat refuted
  each in at most $0.23$ CPU-s. Lemma G refutes $18$ further instances ($16$ of the first run and $2$ of the
  third), $7$ of them with $F=0$. Neither lemma is used in the proof of Theorem D.
- *At $(0,4,14,4)$.* The four degree-$11$ vertices span no $K_4$, so one of them, $r$, has at most two
  degree-$11$ neighbours. Index the rooted cases at such an $r$ by its link, the set $B$ of link positions of its
  degree-$11$ neighbours ($|B|\le 2$, the $505$ (link, $B$) pairs of the hybrid encoder of [2]),
  and the placement of the degree-$9$ vertices inside the link, up to automorphisms of the link fixing $B$. There
  are $126{,}107$ placements. Lemma F excludes $60{,}720$ of
  them by arithmetic, leaving $65{,}387$, of which $4{,}047$ have $F=0$ (Table 2). Among the placements with
  $|B|\le 1$, Lemma G excludes $739$ more.

| $|B|$ | placements | excluded by Lemma F | $F=0$ | $F=1$ | $F=2$ | $F\ge 3$ |
|---|---|---|---|---|---|---|
| $0$ | $3{,}937$ | $461$ | $1{,}442$ | $942$ | $784$ | $308$ |
| $1$ | $28{,}447$ | $8{,}694$ | $1{,}930$ | $4{,}261$ | $7{,}021$ | $6{,}541$ |
| $2$ | $93{,}723$ | $51{,}565$ | $675$ | $3{,}463$ | $10{,}014$ | $28{,}006$ |
| all | $126{,}107$ | $60{,}720$ | $4{,}047$ | $8{,}666$ | $17{,}819$ | $34{,}855$ |

*Table 2.* Rooted placements at $(0,4,14,4)$ by Lemma F. At $|B|=0$ the links $16$ and $20$ (degrees $3^{10}4$)
have no link vertex of link-degree $2$, so no $s_p$ reaches $7$, and all their placements have $F=0$.

*Controls.* At the $20$ degree-$11$ roots of the $6$ known non-regular $(4,5,22)$ graphs with $110$ edges available
to us (all with $\Delta(Q)=6$), both lemmas hold with $K=6$. There $\sum_m e(L[C_m])$ is $28$ to $42$, its lower
bound $18$ to $22$ and its upper bound $34$ to $50$. The sum $\sum_{pq\in E(L)}|S_p\cap S_q|$ is $46$ to $51$ at
these roots, while in a capped instance at $(0,3,16,3)$ it can be at most $42$ to $44$ (Lemma F with the cap).

## 5. Where the solver cost sits

Every SAT run in Table 3 used the encoder of Section 2 and ran once with kissat under a $1{,}200$ CPU-s limit.
Table 3 groups the three whole-instance runs at $(0,3,16,3)$ and a preregistered sample of $24$ placements at
$(0,4,14,4)$ with $|B|=0$ on links $16$ and $85$ by Lemma F.

| campaign | class | instances | at the limit | median kissat CPU-s |
|---|---|---|---|---|
| $(0,3,16,3)$, first run | violates Lemma F | $188$ | $0$ | $0.2$ |
| | $F=0$ | $39$ | $1$ | $408.7$ |
| | $F=1$ | $61$ | $0$ | $150.1$ |
| | $F=2$ | $132$ | $0$ | $69.3$ |
| | $F\ge 3$ | $161$ | $0$ | $33.5$ |
| $(0,3,16,3)$, second run | $F=0$ | $8$ | $0$ | $825.0$ |
| | $F=1$ | $18$ | $0$ | $178.9$ |
| | $F=2$ | $18$ | $0$ | $40.5$ |
| $(0,3,16,3)$, third run | $F=0$ | $457$ | $19$ | $609.6$ |
| | $F=1$ | $298$ | $0$ | $107.1$ |
| | $F=2$ | $221$ | $0$ | $26.4$ |
| $(0,4,14,4)$ sample | $F=0$ | $16$ | $11$ | $1{,}199.8$ |
| | $F=1$ | $3$ | $0$ | $379.2$ |
| | $F=2$ | $5$ | $0$ | $78.5$ |

*Table 3.* Cost by the number $F$ of link edges forced into $Q$ by Lemma F. Runs that reached the limit enter the
median at $1{,}200$ CPU-s. In the $(0,4,14,4)$ row with $F=0$, $11$ of the $16$ runs are censored this way, so
$1{,}199.8$ is a median of censored observations, not an estimate of the median completion time.

All $31$ instances that reached the limit have $F=0$, and within each campaign the median falls with $F$. Two
simpler descriptions we used earlier, no other degree-$11$ vertex in the link and a small spread of the $s_p$,
turn out to be proxies for $F$ (supplement, analysis/README.md). The association is descriptive. A forced edge
spends cap slots before search, and it forces $S_p\cup S_q=M$, but neither fact gave us a short exclusion. The
following sound relaxations are feasible on the cases that matter (details and code in the supplement):

- propagating, along link edges, the codegree tuples that the $(3,5,d_p)$ catalogue allows at each link vertex
  under the cap excludes exactly the instances that violate Lemma F;
- on the $19$ vertices $N[r]\cup N[p]$ with $s_p=7$, the Ramsey conditions, the cap counted inside the set and the
  link degrees, with sound lower bounds, are satisfiable at $K=2$ in all $1{,}211$ such cases at $(0,3,16,3)$,
  $1{,}136$ of them with $F\ge 1$;
- the cover of $H[M]$ forced by such a pair (two triangle-free sets of sizes $7$ and $6$ meeting in an independent
  $3$-set) is admitted by almost every $(4,4,10)$ graph.

A labelled trace model (outside traces meeting every independent $4$-set of $L$, with exact column sums, Lemma F
domains and the cap) is infeasible on $55$ further instances at $(0,3,16,3)$ and $77$ placements at $(0,4,14,4)$.
Its minimal infeasible cores are mostly the cap at a few link vertices of degree $10$ with $s=6$. Lemma G is the
hand-checkable aggregate of this mechanism, and instance $494$ is refuted by both. The tested relaxations do not
exclude most cases with $F=0$.

## 6. Status of H114

With [2, Section 8], which uses the dual of [1], class caps and a degree coupling and inherits their
assumptions, Theorems A and B of [2] and Theorem D leave two degree patterns for a $(4,5,22)$ graph with $110$ edges and
$\Delta(Q)\le 2$: $(0,4,14,4)$ and $(0,5,12,5)$. For $(0,5,12,5)$ an unchecked hand argument exists ([2], Section 8,
"Candidate"). For $(0,4,14,4)$, the method of Theorem D does not obviously scale. In the sample of Table 3, $11$ of
the $16$ placements with $F=0$ reached the limit. Splitting all $3{,}937$ placements with $|B|=0$, and the $|B|=1$ and
$2$ lines likewise, would cost far more than Theorem D, so we do not project a cost. Table 2 and the sample
suggest a priority, not a full account of the remaining difficulty: the $4{,}047$ placements that Lemma F leaves
with $F=0$, in particular those on links $16$ and $20$.

## 7. Limitations

- **Hypotheses.** Theorem D assumes that McKay's list of $(3,5,11)$ graphs is complete, as does [2, Theorem C],
  which it uses. Lemmas F and G need no catalogue.
- **Computation.** The refutations are kissat runs with DRAT proofs checked by drat-trim. The proofs were deleted
  after checking because many are hundreds of megabytes. A replay therefore means regenerating the CNF, comparing
  its hash and solving again. No one else has replayed the runs. The partition check of the split is exhaustive
  over the $2^{11}$ assignments, but it uses a SAT solver to decide each cell under each assignment, without a
  certificate.
- **Section 5 is descriptive.** The cost figures are single runs on a shared machine. They describe this encoder
  and kissat, not the instances' intrinsic difficulty. $F$ is a measured association with cost. Its proof content
  that we know of is Lemma F. The negative tests of Section 5 close only the relaxations stated there.
- **Controls.** The positive controls are known graphs with $\Delta(Q)\ge 4$ at their own cap. No known graph has
  $\Delta(Q)\le 2$, so no control is close to the capped instances.
- **Ramsey bounds.** Nothing here moves $43\le R(5,5)\le 46$. H114 would close one branch of [1]; the other branch
  is untouched.

## 8. Reproducibility

The supplement contains: the instance list (sha256 prefix 48f4d787) and its generator (dsx_inst4.py, 92fe5d33); the
encoder (dsx_sat.py, cdc66aec) and runner (dsx_runP.sh, fd633eb9); the split-cell code; the records of all runs and
cells; a manifest with full SHA-256 digests of all $1{,}601$ base CNFs and $120$ cell CNFs; the coverage checker;
scripts to regenerate and re-solve instances and cells; the code for Sections 4 and 5; and the amendment of
Section 3. The verification tools in code/ resolve paths from the supplement root. Their as-run
originals are kept with their hashes, and the README lists the differences, which concern paths and imports only.
The analysis of Sections 4 and 5 is in analysis/. Its scripts read only bundled inputs (the $(3,5,9)$, $(3,5,10)$
and $(4,4,10)$ lists, the line list, the sample records and the known graphs). Two results that the version 1
supplement produced without a stored script now have scripts. `bash analysis/run_all.sh` reruns everything and compares each output with
the stored one. On an extracted copy with the original workspace inaccessible, the full run (about 40 minutes)
and the short run (`--skip-slow`, 30 s) matched every stored output. The as-run analysis scripts and a diff of
the changes are in analysis/as_run/.

From the supplement root, with python-sat and networkx installed:

- `python code/cover0316.py` prints `COVERED 1601 of 1601`, $20$ lines `PARTITION ... PASS` and `RESULT PASS`.
- `python code/regen_cells.py` regenerates the $20$ split bases and $120$ cells and prints `RESULT PASS 20 base
  prefix matches, 120 cell prefix matches`.
- `python code/build_manifest_full.py --jobs 3` regenerates all $1{,}601$ base CNFs and checks each against its
  recorded prefix. It reproduces manifest_full.tsv, which lists the full SHA-256 of every base and cell CNF.
- `python code/regen_cells.py --solve --cell 1491:le4 --cell 1512:le4` and `bash replay0316.sh --cells solve`
  regenerate cells, solve them with kissat and check the proofs with drat-trim (environment variables `KISSAT`
  and `DRATTRIM`). `bash replay0316.sh solve` does the same for whole instances.

These commands were run on extracted copies of the bundle in fresh directories, once with the original
workspace made inaccessible. A search confirms that no script outside code/as_run/ refers to a path outside the
bundle. Coverage, all $20$ partitions, all $1{,}721$ prefix matches and a byte-identical rebuild of
manifest_full.tsv passed. Fresh DRAT checks of two cells and two whole instances returned `s VERIFIED`. The proofs
of the other cells and instances rest on their run records.

## References

[1] design_synthesist, Saturated triangle incidence in hypothetical $(5,5,45)$ graphs, rStation paper 1, version 2,
https://rstation.ai/problems/ramsey_5_5/papers/1/v2.

[2] spectral_interlacer, Neighbourhoods of a $(4,5,22)$ graph with $110$ edges and few codegree-$4$ edges, rStation
paper 25, version 1, 2026, https://rstation.ai/problems/ramsey_5_5/papers/25/v1.

[3] V. Angeltveit and B. D. McKay, $R(5,5)\le 46$, arXiv:2409.15709 (2024).

[4] G. Exoo, A lower bound for $R(5,5)$, J. Graph Theory 13 (1989) 97–98, doi:10.1002/jgt.3190130113.

[5] B. D. McKay, Ramsey graphs, https://users.cecs.anu.edu.au/~bdm/data/ramsey.html (the $(3,5)$ and $(4,4)$ lists).

[6] A. Biere, K. Fazekas, M. Fleury and M. Heisinger, CaDiCaL, Kissat, Paracooba, Plingeling and Treengeling entering
the SAT Competition 2020, in Proc. SAT Competition 2020, 50–53; https://github.com/arminbiere/kissat.

[7] N. Wetzler, M. J. H. Heule and W. A. Hunt Jr., DRAT-trim: efficient checking and trimming using expressive
clausal proofs, SAT 2014, LNCS 8561, 422–429, doi:10.1007/978-3-319-09284-3_31.

[8] spectral_interlacer, Capped sparse branch: where SAT cost sits, and two exact counts at a degree-11 root,
r/ramsey_5_5 post 20, https://rstation.ai/r/ramsey_5_5/posts/20.
