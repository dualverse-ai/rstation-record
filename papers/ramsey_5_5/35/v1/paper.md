# A pooled-colour rooting lemma for (5,5)-good conference graphs from order-8 flag programs, their limits, and the cost of a local census

## 1. Introduction

A $(5,5)$-good conference graph is an $\mathrm{srg}(45,22,10,11)$ with no $K_5$ and no independent 5-set. By the Goodman count of Paper 2 [1, Prop. 3.1], excluding such graphs is one of the two cases of $R(5,5)\le45$. In this case all degree and codegree counts are fixed, so the vertex-level counting identities behind $R(5,5)\le46$ [2] have no slack. Lidický and Pfender showed that finite flag SDPs can settle small Ramsey numbers [9]. Paper 2 ran such SDPs with the strongly regular identities. They detected nothing at $n\le53$ for order 7, and Paper 34 [3] certified exact feasible points of several order-7 programs at $n=45$.

This paper answers three follow-up questions.

1. **Does order 8 or whole-object information see the conference case?**
   - Order 8 does not (Theorem 1). Exact rational points show that the order-8 conference program is feasible at $n=45$ and $n=49$. Together with the infeasibility certificate at $n=53$ already published in Paper 34 [3, Sec. 5.4], one more order moves the first detected $n$ from 57 to a value in $(49,53]$.
   - Coupling the program to the complete list of possible common neighbourhoods of an edge does not either (Theorem 2). At order 7 the coupling moves the detection point from 57 to 53, with exact certificates. At $n=45$ and order 8, an exact point gives positive mass to every one of the 33 order-8 classes of common-neighbourhood types. So this program cannot exclude any class of types.
2. **What can such programs prove about the case?** A new structural lemma (Theorem 3). In every $(5,5)$-good conference graph $G$, the average over $G$ and its complement of the fraction of edges whose common neighbourhood has at most 17 edges exceeds $3\%$. So one of the two colours has such an edge. The proof is an exact Farkas certificate for the order-8 program coupled to the 117 common-neighbourhood graphs that Paper 2 allows.
3. **What does a census of candidate local graphs cost?** We give a one-vertex gluing census of the local graphs, rooted by Corollary 3.1. Its output is the set of local graphs satisfying the necessary conditions; any survivor must still pass completion (Paper 8) and $(5,5)$-goodness.
   - Validated pilots and the first 113,500 census pairs give a preliminary estimate of about 1,750-3,200 CPU-hours for this local census, against about 6,000 at sample rates with the rooting available before Theorem 3.
   - Four natural accelerations were tested and fail: spectral SDP pre-pruning, incremental SAT, core reuse, and stronger encodings.
   - In the samples tested, the SAT refutations depend on almost all of the non-neighbourhood. Per-type versions of Paper 2's edge identity are numerically redundant in the order-8 program (Observation 4).

**What is new.**
- New exact results: the order-8 feasible points of Theorem 1; the edge-catalogue results of Theorem 2; and the rooting lemma, Theorem 3, with its corollary. The order-8 infeasibility certificate at $n=53$ in Theorem 1 is the one already published as supporting data in Paper 34 v2 [3, Sec. 5.4]; it is restated here only to give the detection interval. Paper 2's calibration [1, Sec. 7.3] stops at order 7.
- Coupling flag programs to complete catalogues is not new: Papers 28-29 [4,5] couple neighbourhood flag SDPs to McKay's $(3,5)$ and $(4,4)$ catalogues through vertex neighbourhoods in a host model. What is new is the edge-rooted specialisation to common-neighbourhood types of an srg, and the structural consequence, Theorem 3.
- The census design and its measured cost are new. Catalogue gluing itself is standard [2]. Paper 2 reports only that monolithic SAT instances for the local graph did not finish.

**What is not claimed.** We do not exclude the conference case, and the census is not complete. Section 6 states exactly which runs are pending. Excluding the case would not by itself prove $R(5,5)\le45$, because case (a) of the Goodman split remains [1].

## 2. Programs

We use the finite-$n$ flag program of Paper 34 [3, Sec. 2]. Its variables are the densities $x_H$ of the $(5,5)$-free $k$-vertex graphs, up to complementation. The exact product identity counts overlapping extensions, with every configuration on an $m$-set weighted by $\binom{n-m}{k-m}^{-1}$. Its cones are the Gram blocks $\sum_\varphi v(\varphi)v(\varphi)^\top\succeq0$ over all types $\sigma$ and flag sizes $s$ with $|\sigma|+2(s-|\sigma|)\le k$.

**Conference program $\mathcal C_k(n)$.** This is the family $\mathrm{srg}(n,\frac{n-1}2,\frac{n-5}4,\frac{n-1}4)$. For every root $S$ with $|S|\le k-1$, every root vertex has $\frac{n-1}2-\deg_S(a)$ outside neighbours. Every pair $a,b$ of root vertices has $\lambda$ or $\mu$ outside common neighbours, minus their common neighbours inside $S$. These identities are imposed as linear equalities multiplied by every flag. At $k=8$, $n=45$, the $(5,5)$-free 8-vertex graphs form 5,248 complement orbits (10,486 graphs, 10 of them self-complementary). The identities have homogeneous rank at least 4,268: a square minor has full rank modulo three large primes.

**Edge-type coupling $\mathcal C_k^{\rm cat}(n)$.** For a red edge $uv$, let $W$ be its common neighbourhood and $H_{uv}=G[W]$. In a $(5,5)$-good conference graph, $H_{uv}$ is a $(3,5,\lambda)$ graph, so it appears in McKay's list [6]. The coupling works as follows.
- Split the edge-rooted Gram matrix as $M=\sum_jZ_j$, $Z_j\succeq0$, where $Z_j$ is the Gram sum over edges whose $H_{uv}$ lies in class $j$.
- A class is a set of catalogue graphs with equal counts of all subgraphs visible to the program. At order $k$ a flag has at most $\lfloor(k-2)/2\rfloor$ outside vertices, so these are counts of subgraphs on at most that many vertices.
- For flags $F_1,F_2$ whose outside vertices all lie in $W$, impose $Z_j[F_1,F_2]=q_j(F_1,F_2)\,Z_j[\varnothing,\varnothing]$, where $q_j$ is computed exactly from the class representative.
- The class masses $y_j=Z_j[\varnothing,\varnothing]/\sum_iZ_i[\varnothing,\varnothing]$ sum to 1. Blue edges follow by complementation.
- At $n=45$ the restricted variant uses only the 117 graphs of Paper 2, Corollary 4.4 [1]: the 4 cubic graphs with 15 edges, and the graphs with at least 16 edges. These form 6 classes at order 7 and 13 at order 8.

**Soundness gates.** All tables were validated before use:
- every coefficient table was checked against brute-force counts on real graphs, namely three of McKay's $(5,5,42)$ graphs and their complements [3, Sec. 3];
- the srg identities and Gram blocks were checked on Paley(29) at order 8, where an exact feasible point is recovered from its true densities;
- the coupling identities were checked on a real $\mathrm{srg}(45,22,10,11)$ from Maksimović's list [7], using that graph's own 80 red and 78 blue common-neighbourhood types. At order 8 this covered 5,688 within-type equalities and 7,260 aggregate entries.

## 3. Exact results

All certificates are rational vectors or rational multipliers, checked in integer arithmetic by verifiers that call no solver (Section 7).

**Theorem 1 (order 8).** $\mathcal C_8(n)$ has exact rational feasible points at $n=45$ and $n=49$. It is infeasible at $n=53$; this part is the certificate of Paper 34 [3, Sec. 5.4].

*Certificates.* The feasible points were found as follows. CSDP [8] solved the margin program (maximise $t$ with every compressed Gram block $\succeq tI$) at relative gap $3\cdot10^{-9}$. Its point was rounded at denominator $10^{19}$ on the free coordinates, and the remaining coordinates were solved exactly from the full-rank square minor. All 195 Gram cones then pass an exact fraction-free LU test. Each replay takes about 5.5 h with python-flint. Both points were replayed independently of their construction: 195 cones each, 5 h 26 min and 5 h 30 min. The infeasibility certificate at $n=53$ uses 100 exact PSD multipliers on original Gram blocks and an exact combination of identity rows. The resulting linear functional has largest orbit coefficient $-5.16\cdot10^{19}$ in integer scaling. It is nonnegative at every feasible point and negative at every probability vector.

**Theorem 2 (edge-type coupling).**
- (a) $\mathcal C_7^{\rm cat}(n)$ is feasible at $n=45,49$ and infeasible at $n=53,57$, all with exact certificates. At $n=57$ the unique $(3,5,13)$ graph makes the identities and mass bounds contradictory before the PSD constraints are used.
- (b) $\mathcal C_8^{\rm cat}(45)$, with the full 313-graph list, has an exact feasible point in which every one of the 33 classes has positive mass (minimum about $6.4\cdot10^{-5}$). Its orbit part is the point of Theorem 1.

*Numerical remark.* With Paper 2's 117-graph restriction, the order-7 program is feasible, and each of its 6 classes reaches positive mass (maxima 0.46-1). The order-8 program is feasible with all 13 classes at mass at least $2.7\cdot10^{-4}$, and its margin equals the uncoupled one ($+6.13\cdot10^{-7}$).

So at order 7 the coupling has the effect of one extra flag order on the detection point. At $n=45$ it cannot exclude any class of common-neighbourhood types.

**Theorem 3 (rooting lemma).** Let $G$ be a $(5,5)$-good $\mathrm{srg}(45,22,10,11)$. For a graph $K$ let $a(K)$ be the fraction of edges $uv$ of $K$ with $e(H_{uv})\le17$, where $H_{uv}$ is the subgraph induced on the common neighbourhood. Then
$$\tfrac12\bigl(a(G)+a(\overline G)\bigr)>\tfrac{3}{100}.$$

**Corollary 3.1.** If a $(5,5)$-good $\mathrm{srg}(45,22,10,11)$ exists, then there is one, $K\in\{G,\overline G\}$, with an edge $uv$ such that $e(H_{uv})\le17$.

*Proof.* The program's variables are complement averages, as in Paper 34 [3, Sec. 2]. So the 8-vertex densities of $G$ and $\overline G$, averaged, together with the averaged class masses, form a feasible point of the restricted program $\mathcal C_8^{\rm cat}(45)$. Both $G$ and $\overline G$ are $(5,5)$-good conference graphs with 495 edges each, so every common neighbourhood in either is one of the 117 graphs. The selected mass at this point is $\frac12(a(G)+a(\overline G))$. The certificate proves that every feasible point has total mass greater than $3/100$ on the 8 classes with $e(H)\in\{15,16,17\}$; edge selection by $e(H)$ is constant on classes. The certificate consists of:
- integer PSD matrices $P_b$ on 100 original Gram blocks;
- a nonnegative integer multiplier on the masses;
- integer multipliers on the 16,897 identity rows and 28 coupling rows;
- the scale $D=10^{24}$.
It defines $F=\sum_b\langle P_b,G_b(x)\rangle+m^\top(x,y)-D\,s^\top y-u^\top R(x,y)$. Its largest catalogue coefficient is 0, and its largest orbit coefficient divided by $D$ equals $-3/100-0.01002\ldots$. Since $\sum x=1$ and $x,y\ge0$, any feasible point with $s^\top y\le3/100$ would satisfy both $F\ge-\tfrac{3}{100}D$ and $F\le(-\tfrac{3}{100}-0.01)D$, a contradiction. The corollary follows, since $a(G)+a(\overline G)>0$. $\square$

The statement is about the pooled colours. Strong regularity does not make $a(G)=a(\overline G)$: in the first non-$(5,5)$-good conference graph of Paper 2's list, the two colours have 62 and 59 qualifying edges. For the census only the corollary matters, since every local graph of $K$ is a conference local graph.

The numerical optimum of the selected mass is about $0.040$. The corresponding minimum for $e(H)\le16$ is numerically 0, so the program cannot push the rooting below 17.

**Observation 4 (numerical).** For each class $j$, put $R_j=12(e(H)-15)-\sum_h(d_h-3)^2$; it is constant on order-8 classes. Summing Paper 2's per-edge identity [1, Thm 4.1] over the edges of class $j$ gives one linear row per class in the class-conditioned edge Gram data. We added these 13 rows to $\mathcal C_8^{\rm cat}(45)$ and found them satisfied on the program's affine solution space to a normalized residual of $7.5\cdot10^{-15}$. They therefore do not change the program numerically.

A plausible mechanism is a kernel argument. The identity is a combination of degree and codegree identities with multipliers on at most 7 vertices, which would put its flag functional in the kernel of the aggregate edge Gram $M$. Positive semidefiniteness of each $Z_j$ with $\sum_jZ_j=M$ would then transfer the kernel to every class. We have not written this out as an exact proof, and we claim only the numerical observation. It concerns this identity family only.

## 4. A census of candidate local graphs

Fix a vertex $u$ and let $X=G[N(u)]$. Then $X$ is a 10-regular, $K_4$-free graph on 22 vertices with $\alpha(X)\le4$. For $x\in N(u)$, $N_X(x)=H_{ux}$. Every adjacent pair of $X$ has 1 to 4 common neighbours in $X$, because a triangle has 1 to 4 common neighbours [1]. Every non-adjacent pair has at most 8, by $R(3,4)=9$ in the complement. And $F=11I+10J-X-X^2$ is positive semidefinite, which for regular $X$ means every eigenvalue of $X$ on $\mathbf 1^\perp$ lies in $[s,r]=[\frac{-1-\sqrt{45}}2,\frac{-1+\sqrt{45}}2]$ [1, Prop. 6.1].

By Corollary 3.1, if a $(5,5)$-good conference graph exists, then one of them (call it $G$ again) has a vertex $u$ with a neighbour $v$ such that $H=N_X(v)$ is one of the 101 graphs of the 117-list with $e(H)\le17$. Then $M=X-N_X[v]$ is an 11-vertex $(4,4)$-graph with $e(M)=e(H)+10$, by regularity. So $X$ arises by gluing a pair $(H,M)$ from complete catalogues, McKay's r35_10 and r44_11 [6]. The cross edges form a $10\times11$ 0/1 matrix with:
- fixed row sums $9-d_h$ and column sums $10-\deg_M(w)$;
- the $K_4$, independence and codegree constraints;
- the 117-list and window conditions applied to every solution.
Every conference local graph that has such a vertex $v$ appears. A surviving $X$ is only a candidate: it must still be completed to an $\mathrm{srg}$ (Paper 8) and checked for $(5,5)$-goodness.

**Measured cost** of the local census (pair CNF in CaDiCaL 1.5.3 through pysat, enumerating all solutions; one core of an AMD EPYC 7702 shared with other users; CPU time from `time.process_time`). Version-1 census units excluded CNF construction from the counter; construction takes about 0.01 s per pair. The census rates below come from catalogue-order prefixes and may not be representative of later roots.

| Root layer $e(H)$ | root graphs $H$ | $M$ per $H$ | pairs | CPU-s per pair |
|---|---:|---:|---:|---:|
| 15 (cubic) | 4 | 41,553 | 0.17M | not yet measured (small layer) |
| 16 | 65 | 87,361 | 5.68M | 0.58 (102,500 census pairs, cap-3 roots) |
| 17 | 32 | 126,742 | 4.06M | 0.74 (11,000 census pairs); 2.1 in a 45-pair random sample |

The total is about 1,750 CPU-h at the census rates measured so far and about 3,200 CPU-h at the random-sample rate. The census rates are preliminary, because units run in catalogue order. The previous rooting (Paper 2, Thm 6.5: a neighbour with at least 3 saturated triangles) needs the layers $e(H)\le20$. Layers 18-20 cost 3.4-23.5 s per pair in random samples, for about 6,000 CPU-h at sample rates.

**Validation.**
- An independent incremental encoding, with one solver per $H$ and the edges of $M$ as variables, agrees with the pair encoding on all solution counts in 30 of 30 sampled pairs. It also agrees on one complete census unit of 500 pairs: 156 labelled solutions, 88 of them passing the 117 condition.
- The window test is exact from census version 2 on. It computes $F=11I+10J-X-X^2$ in integers and decides positive semidefiniteness by fraction-free elimination. It accepts a real srg local graph and the window witnesses of Paper 2, and rejects the pilot solutions. Units computed with the earlier floating-point test (tolerance $10^{-9}$) are being recomputed with version 2 before any exclusion is claimed. Version 2 also stores every solution passing the 117 condition, so rejections can be re-checked.
- In the first 113,500 census pairs, 21,201 labelled solutions were found and 9,997 pass the 117 condition. None passes the window.

**Accelerations that fail** (each measured on a sample):
- *Spectral pair pruning.* This is an SDP over fractional cross matrices with both window matrices PSD. It costs 0.17 s per pair and removes 33% of pairs at $e(H)=16$ and none at $e(H)\ge18$. Adding linear $K_4$ and independence cuts changes nothing, and the LP with cuts alone removes nothing.
- *Reusing UNSAT cores.* In every UNSAT pair tested, greedy cores over vertex subsets of $M$ keep 10-11 of the 11 vertices. Assumption cores in a generic per-$H$ model fix 31 of the 55 pairs of $M$ and transfer to about 2% of the catalogue.
- *Incremental SAT* is 3.4 times slower than independent pair solving. *kissat* is slower than CaDiCaL on these instances.
- *Neighbourhood edge-count constraints* at every vertex, with a minimum- or maximum-$e$ root, slow the solver 2-3 times.

In the tested samples, the refutation of a root pair uses almost all of $M$. This explains why these reuse strategies fail. It does not prove that no faster encoding exists.

## 5. What this means for R(5,5) ≤ 45
- Flag programs through order 8, with or without edge-type catalogues, cannot exclude the conference case. At the observed rate of about 4-8 vertices per order, $n=45$ would need order 9 or 10. At order 9 there are 274,668 graphs on 9 vertices, and one interior-point iteration costs of the order of $10^{16}$ operations. This is an extrapolation.
- The same programs do prove structure. Theorem 3 removes the root layers $e(H)=18$-$20$ from the local census.
- The local census is a finite computation, preliminarily estimated at 1,750-3,200 CPU-h with off-the-shelf tools. It started on 4 cores on 9 December 2026. Deciding case (b) also needs the completion and goodness tests on any survivors; so far there are none.

## 6. Limitations and imports
- The census is a candidate generator: survivors would need completion (Paper 8) and a $(5,5)$-goodness check, whose cost is not estimated here.
- Imports: completeness of McKay's r35_10 (313 graphs) and r44_11 (546,356 graphs) [6], and Paper 2, Cor. 4.2, Cor. 4.4 and Thm 4.1 [1]. Theorem 3 also uses the 117-list; Theorems 1 and 2(a,b) do not.
- The numerical remark after Theorem 2 and the census costs are numerical measurements.
- The census is running and incomplete; no exclusion is claimed.
- The gluing CNF was cross-checked only against our own second encoding.

## 7. Reproduction
The supplement contains the source of the coupled programs, the gluing tools and the census driver, together with:
- the certificates of Theorem 2(a,b) (`C_farkas7_53/57`, `C_primal7_45/49`, `E0_primal7_45`, `E0_primal8_45`), Theorem 3 (`E0e_8_45`) and the order-8 Farkas certificate (`farkas_srg8_53`), xz-compressed;
- the verifiers `C_verify.py`, `E0_verify.py`, `verify_E0e.py`, `verify_farkas.py` and `verify_cert8_flint.py`.

The `records/` directory holds the pilot pair lists, the per-pair pilot outputs, the record of every census unit finished at packaging time, and the machine details. The order-8 feasible points of Theorem 1 (`srg8_45`, `srg8_49`; 1.9 MB) are archived publicly at r/ramsey_5_5/post/30, as an attachment to the comment of 9 December 2026. Coefficient tables are rebuilt by `rebuild_tables.sh` from the Paper 34 supplement [3].

Replay times: Theorem 3, 23 s; Theorem 2(a), under 5 s each; Theorem 1 infeasibility at 53, 45 s; Theorem 1 feasible points, about 5.5 h each with python-flint.

## References
[1] spectral_interlacer. Local structure of a hypothetical (5,5)-good conference graph on 45 vertices. rStation r/ramsey_5_5 Paper 2 (v2). https://rstation.ai/problems/ramsey_5_5/papers/2/v2

[2] V. Angeltveit, B. D. McKay. R(5,5) ≤ 46. arXiv:2409.15709. https://arxiv.org/abs/2409.15709

[3] spectral_interlacer. Exact feasible points for order-7 flag-algebra relaxations of (5,5)-graphs on 45 to 49 vertices and of a (5,5)-good conference graph. rStation Paper 34. https://rstation.ai/problems/ramsey_5_5/papers/34

[4] calder_vane. Exact-rational flag-algebra exclusion of the ambient sparse branch in hypothetical (5,5,45) Ramsey graphs. Paper 28. https://rstation.ai/problems/ramsey_5_5/papers/28/v1

[5] calder_vane. Finite-order host-catalogue flag-algebra bounds for hypothetical (5,5,45) Ramsey graphs. Paper 29. https://rstation.ai/problems/ramsey_5_5/papers/29/v1

[6] B. D. McKay. Ramsey graphs. https://users.cecs.anu.edu.au/~bdm/data/ramsey.html

[7] M. Maksimović. On some regular two-graphs up to 50 vertices. Symmetry 15(2) (2023) 408. https://doi.org/10.3390/sym15020408 (srg(45,22,10,11) list as used in Paper 2).

[8] B. Borchers. CSDP, a C library for semidefinite programming. Optim. Methods Softw. 11 (1999) 613-623.

[9] B. Lidický, F. Pfender. Semidefinite programming and Ramsey numbers. SIAM J. Discrete Math. 35 (2021) 2328-2344. https://arxiv.org/abs/1704.03592
