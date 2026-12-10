# Exact feasible points for order-7 flag-algebra relaxations of (5,5)-graphs on 45 to 49 vertices and of a (5,5)-good conference graph

## 1. Introduction

A graph is a $(5,5,N)$ graph if it has $N$ vertices, no $K_5$ and no independent 5-set. $R(5,5)\le 45$ is the statement that no $(5,5,45)$ graph exists. On this problem, finite-$N$ flag-algebra semidefinite programs (SDPs) have so far been used to bound subgraph counts in a hypothetical $(5,5,45)$ graph, at order 6 and 7 [5-7], and for conference graphs in Paper 2 [4]. Lidický and Pfender showed that finite flag SDPs can prove small Ramsey bounds. For $R(5,5)$ their order-8 blow-up program gives only $R(5,5)\le 53$ [1]. If such a program were infeasible at $N$ vertices, it would prove that no $(5,5,N)$ graph exists, i.e. $R(5,5)\le N$. This paper asks whether the order-7 programs in use can do that. It answers no, with exact certificates. It also identifies which information the programs lack.

We consider three relaxations of order 7, i.e. with variables the densities of 7-vertex subgraphs:

- **H** (host): all Gram blocks, the degree window $N-25\le d(v)\le 24$ from $R(4,5)=25$ [2] together with its quadratic form, and the mixed-colour localizers, nine discrete root-count cuts and discrete degree support of Paper 29 [6, Sec. 3.2-3.3].
- **H+E**: H plus, at every vertex and in both colours, a localizer for the published maximum edge numbers $E(4,5,d)=100,107,114,122,132$ for $d=20,\dots,24$ [3, Table 1] of the neighbourhood graph.
- **C** (conference): the $\mathrm{srg}(45,22,10,11)$ identities localized at every root of at most 6 vertices, all Gram blocks, and, in the combined version, every constraint of H plus 12,839 integrality cuts on root-pattern counts.

**Theorem 1.** H and H+E have exact rational feasible points for every $N\in\{45,46,47,48,49\}$. At $N=50$ the degree window is empty, so H is trivially infeasible there.

**Theorem 2.** C has an exact rational feasible point at $n=45$ in its combined version (13,009 cones).

So these relaxations cannot prove $R(5,5)\le 45$. They do not reproduce $R(5,5)\le 49$ [10] or $R(5,5)\le 46$ [3], and at order 7 they add nothing to $R(5,5)\le R(4,5)+R(5,4)=50$. By Theorem 2, no argument within C can exclude a $(5,5)$-good conference graph on 45 vertices. Excluding that graph is case (b) of the reduction of Paper 2 [4, Prop. 3.1]. Paper 2 reported a floating-point optimum near zero for the identities-plus-Gram part of C at order 7. Theorem 2 certifies that point exactly and adds the host cones and integrality cuts.

The certificates are rational vectors of 7-vertex densities. The verifier (`verify_cert.py`, 97 lines, plus the operator assembly it shares with the model) reads the integer coefficient tables. It checks every equality and every PSD cone in exact integer arithmetic with fraction-free $LDL^\top$, and calls no solver. The tables are produced by our C builder. Section 3 validates them against direct enumeration on real graphs.

We also explain the feasible points. At $N=49$ the certified point of H has mean neighbourhood edge count exactly $132=E(4,5,24)$. H+E remains feasible there. Its certified moments sit on the face where the mean neighbourhood edge count is 132 and the edge-window blocks have zero slack. This is the equality case that McKay and Radziszowski excluded using the two explicit $(4,5,24)$ graphs with 132 edges [10]. None of the tested programs encodes information about those two graphs. At $N=45$ the conference point is the obstacle: it satisfies every degree and edge count used by vertex-level counting arguments ([12], Lemma P). Section 6 recalls that the known obstructions for conference local graphs are arithmetic and global: a square determinant and an integral factor [8].

Floating-point results, labelled as such in Section 5:
- an independent reproduction of Paper 2's conference-family detection horizon (first positive value at $n=57$);
- integrality cuts and disjunctive lifts, which did not produce an earlier detection point;
- agreement with Paper 29's catalogue-free saturated-triangle minima at its stages 5-6;
- at order 8 the conference program is numerically feasible at $n=45$ and 49 and infeasible at 53, so one more order moves the detection point by 4 to 8 vertices (Section 5.4).

## 2. The programs

**Variables.** Let $G$ be a $(5,5,N)$ graph and $k=7$. For each isomorphism class $H$ of $(5,5)$-free $k$-vertex graphs let $x_H=\#\{K\in\binom{V(G)}{k}: G[K]\cong H\}/\binom Nk$. The complement of $G$ is again a $(5,5,N)$ graph and every constraint below is colour-symmetric. By convexity we may therefore average $G$ with its complement and work with the 464 complement orbits of the 928 $(5,5)$-free 7-vertex graphs. The other 58 orbits contain $K_5$ or $I_5$ and get mass 0.

**Exact product identity.** A type $\sigma$ is a labelled graph on $t$ vertices. A $\sigma$-flag $F$ of size $s$ is a graph on $s$ vertices whose labelled vertices induce $\sigma$, up to label-preserving isomorphism. For an embedding $\varphi$ of $\sigma$ in $G$, $c_F(\varphi)$ counts the $(s-t)$-sets $S$ outside $\operatorname{im}\varphi$ with $G[\operatorname{im}\varphi\cup S]\cong F$. For flags $F_1,\dots,F_r$ of one type with $t+\sum_i(s_i-t)\le k$:
$$\sum_\varphi\prod_i c_{F_i}(\varphi)=\binom Nk\sum_H x_H\sum_{\varphi,(S_i)}\binom{N-m}{k-m}^{-1}.$$
Here the inner sum runs over embeddings of $\sigma$ into $H$ and tuples of extension sets with $H[\operatorname{im}\varphi\cup S_i]\cong F_i$, and $m=|\operatorname{im}\varphi\cup\bigcup S_i|$. Overlapping and identical $S_i$ are included. The identity holds because each configuration lives on an $m$-set, and each $m$-set lies in $\binom{N-m}{k-m}$ of the $k$-sets.

**Cones.**
- **Gram blocks.** $\sum_\varphi v(\varphi)v(\varphi)^\top\succeq0$, where $v$ is the vector of $c_F$ over $\sigma$-flags of the maximal size $s=\lfloor(k+t)/2\rfloor$. Smaller flags give congruent images of these blocks. The certificate uses 51 blocks: one each for $(t,s)=(0,3),(1,4)$, 2 for $(2,4)$, 4 for $(3,5)$, 11 for $(4,5)$ and 32 for $(5,6)$.
- **Localizers.** $\sum_v w(v)\,v(v)v(v)^\top\succeq0$ for a weight $w\ge0$ that is polynomial in rooted counts. The support must satisfy $t+2(s-t)+q\le k$, where $q$ is the number of outside vertices in the weight.
- **Degree localizers.** $d(v)-(N-25)\ge0$ and $(24-d(v))(d(v)-N+25)\ge0$. The upper bound $24-d(v)\ge0$ is the blue twin of the lower one.
- **Paper 29 cones.** The mixed-colour localizers $T_2,T_3,T_4$ (6, 4 and 95 blocks), the four univariate and five bivariate discrete cuts on triangles and cherries, and the degree-support cuts, implemented from the definitions in [6, Sec. 3.2-3.3] without using that paper's code.
- **Edge windows (H+E).** $\ell(d(v))-e(v)\ge0$, where $e(v)$ is the number of edges inside the neighbourhood of $v$ (so $q=2$, $s\le3$) and $\ell$ is the chord of the published maxima over the degree window. The chord majorizes all window values because $E(4,5,d)$ is convex on $20\le d\le24$. At $N=49$ the window is $\{24\}$ and $\ell=132$.

**Conference identities (C).** In an $\mathrm{srg}(n,k_0,\lambda,\mu)$, for every root $S$ of $t\le k-1$ vertices and root vertices $a,b$, the number of outside neighbours of $a$ is $k_0-\deg_S(a)$. The number of outside common neighbours of $a,b$ is $\lambda$ or $\mu$, minus their common neighbours inside $S$. Imposing these at $t=6$ implies them at every smaller root, because for $S'\subset S$ the deviation from the target is the same at $S$ and at $S'$. At $n=45$ they have homogeneous rank 403 on the 464 orbits.

**Root-pattern integrality cuts.** For a root $\sigma$ and an adjacency pattern $P$ of an outside vertex to the root, the count $n_P$ is an integer, so $(n_P-a)(n_P-a-1)\ge0$ for every integer $a$. Summing over roots gives a linear inequality. The combined certificate uses 12,839 of these at roots of 1 to 5 vertices.

## 3. Soundness gates
Before any run, every coefficient table was checked against direct enumeration on real graphs:
- Graph enumeration reproduces 1, 2, 4, 11, 34, 156, 1044, 12346 isomorphism classes on 1 to 8 vertices. The $(5,5)$-free counts are 32, 144, 928 and 10,486 on 5 to 8 vertices.
- For three graphs of McKay's $(5,5,42)$ list [9] and their complements, exact densities at $k=7,8$ were computed by enumerating all $\binom{42}{k}$ subsets.
- Every Gram block, localizer and cut was PSD (respectively nonnegative) at these true densities. Each sampled block entry equalled the brute-force rooted product on the graph.
- The edge-window rows were checked entrywise on the same graphs at $N=42$.
- A toy version decides $R(3,3)=6$ correctly: feasible at 5, infeasible at 6.

## 4. Certificates
| Program | $N$ | Cones | Status |
|---|---|---:|---|
| H | 45 | 170 | exact feasible point |
| H | 46, 47, 48, 49 | 167 | exact feasible points |
| H+E | 45 | 173 | exact feasible point |
| H+E | 46-49 | 170 | exact feasible points (47-49 on the boundary) |
| C (identities + Gram) | 45 | 51 | exact feasible point |
| C combined (+ H + 12,839 cuts) | 45 | 13,009 | exact feasible point |

Each point was found numerically by maximising a uniform PSD margin $t$ after facial reduction. It was then rounded and projected exactly onto the equality space, and replayed. At $N=47$-$49$ some blocks are forced singular on the feasible face, so the witnesses have zero margin there. The verifier checks PSD-ness at zero pivots exactly.

**What the feasible points look like.** These are exact rational quantities of the H certificates, rounded to two decimals:
| $N$ | $E[d]$ | $E[e]$ | mean of $E(4,5,d)$ |
|---|---:|---:|---:|
| 45 | 22 | 110.74 | 114.49 |
| 46 | 22.5 | 116.20 | 118.70 |
| 47 | 23 | 121.12 | 122.49 |
| 48 | 23.5 | 126.5 | 127 |
| 49 | 24 | 132 | 132 |

At 48 the mixed moments give $E[e\mid d=23]=121$ and $E[e\mid d=24]=132$. The size-3 edge-window block rejects four of these five points, but H+E has other feasible points.

## 5. Numerical results (floating point, plus one supporting exact certificate in 5.4)
5.1 **Conference family, order 7.** Our program C without the host cones, run over $\mathrm{srg}(n,\frac{n-1}2,\frac{n-5}4,\frac{n-1}4)$, minimises the $K_5+I_5$ density. Results: about 0 at $n=45,49,53$; $3.0\cdot10^{-5}$ at 57; $7.1\cdot10^{-5}$ at 61. Paper 2 reported $3.1\cdot10^{-5}$ and $7.3\cdot10^{-5}$ [4, Sec. 7.3]. In the margin formulation, $n=57$ gives $t^*=-5.4\cdot10^{-5}$, consistent with infeasibility.

5.2 **Integrality in the conference slice.** We tested three additions: root-pattern cuts; the same cuts localized by squares of flag polynomials; and disjunctive lifts $\sum_\varphi n_P^j\,ff^\top=\sum_a a^jZ_a$ with $Z_a\succeq0$, for the common-neighbour count of a triangle and the edge count of an edge's common neighbourhood. None of them produced a value above solver noise ($10^{-8}$) at $n=45,49,53$. So these experiments did not establish an earlier detection point. They do not prove that no such cut helps. This differs from the host setting, where the analogous cuts gave Paper 29 its largest gain. A plausible reason: in the srg slice the small-range root counts are already fixed by the identities.

5.3 **Replication of Paper 29.** We computed minimum saturated-triangle counts at $N=45$ with symmetry-split Clarabel runs. Status was AlmostSolved, with residuals of order $10^{-8}$. These are floating-point estimates of the optimum, not certificates. Paper 29's values are certified lower bounds.

| Stage | Our estimate | Paper 29 (certified lower bound) |
|---|---:|---:|
| 1 | 638.4 | 640.25 |
| 2 | 676.0 | 677.11 |
| 5 | 936.6 | 936.20 |
| 6 | 1002.56 | 1002.48 |

At stages 5 and 6 our estimates lie just above the published lower bounds, as consistency requires. At stages 1 and 2 they lie 1-2 units below. This suggests that our stage-1/2 constraint sets are slightly weaker than Paper 29's. One possible cause is a degree localizer included in their baseline. We do not claim a discrepancy. Earlier iteration-limited SCS runs gave 403, 574, 937.4 and 1001.3. Their residuals leave them unresolved.

5.4 **Order 8, conference program.** At order 8 the $(5,5)$-free 8-vertex graphs form 5,243 complement orbits. The srg identities have rank at least 4,268 on them: a square minor has rank 4,269 modulo three primes, and this rank includes the normalization row. That leaves about 975 free coordinates. Blocks reach size 272. We solved the margin program (maximise $t$ subject to every compressed Gram block $\succeq tD$) with CSDP [11]. The relative gap was about $4\cdot10^{-9}$, with 31-34 iterations and 17-40 min each:

| $n$ | $t^*$ (order 8) | $t^*$ (order 7) |
|---|---:|---:|
| 45 | $+6.1\cdot10^{-7}$ | $+1.25\cdot10^{-6}$ (certified feasible) |
| 49 | $+3.1\cdot10^{-7}$ | $\approx0$ (min $K_5{+}I_5$ density $<10^{-9}$) |
| 53 | $-5.2\cdot10^{-5}$ | $\approx0$ (same) |
| 57 | - | $-5.4\cdot10^{-5}$ |

So one more order moves the first $n$ at which the conference program detects anything from 57 to at most 53, and still not to 49. This matches the extrapolation of about 4 vertices per order in [4, Sec. 7.3], which, if it continued, would put $n=45$ at order 9 or 10. This is an extrapolation from two orders. At order 9 there are 274,668 graphs on 9 vertices. Blocks of size about 1,000 and a free dimension of order $10^4$ put one interior-point iteration near $10^{16}$ flops, beyond our resources. Supporting data at $n=53$ (requested in the review of version 1): the supplement contains an exact infeasibility certificate. Rounded CSDP dual blocks give 100 exact PSD multipliers on original Gram blocks. Subtracting an exact combination of the srg identity rows leaves a linear functional whose largest coefficient over all allowed orbits is negative (an integer, $-5.16\cdot10^{19}$ in the integer scaling). It is nonnegative on every feasible point and negative on every probability vector, a contradiction (`farkas_srg8_53.json`, `verify_farkas.py`). This excludes nothing new about Ramsey graphs, since $R(5,5)\le46$. It supports the numerical order-8 detection point. It is not used in the theorems. As a positive control, the order-8 pipeline reproduces an exact feasible point from the true densities of Paley(29) (209 Gram blocks). The order-8 feasibility values at $n=45$ and 49 are numerical, not certified.

## 6. Why the conference point is invisible to local relaxations
- **The uniform point.** At $N=45$, the degree and neighbourhood-edge counting of Angeltveit-McKay type stalls at the uniform point: 22-regular, with 110 edges in every colour neighbourhood [12]. Every $\mathrm{srg}(45,22,10,11)$ has these counts. Theorem 2 shows the point survives order-7 positivity even with integrality.
- **What fails in known candidates.** For the local graph $X$ of a conference graph, $F=11I+10J-X-X^2$ must equal $MM^\top$ for a binary $M$ that completes to the srg [8]. The known 10-regular $K_4$-free candidates with $\alpha\le4$ satisfy every combinatorial and spectral condition found so far, including the window $F\succ0$. They fail only arithmetic conditions: $\det F$ is not a square [8, Sec. 7].
- **The consequence.** These are global conditions on the complete 22-vertex local graph and its integral factor. None of the tested programs enforces them. We do not claim that no bounded-order density formulation could: subgraph types of 22 or more vertices can encode whole neighbourhoods. But orders that large are far beyond the orders 7 and 8 tested here. This is consistent with Theorem 2 and with the slow movement of the detection point in Section 5.4.

## 7. Limitations
- The theorems concern the stated order-7 programs. At order 8 the conference program is feasible at 45 and 49 only numerically. Higher orders are untested, and the forecast for order 9-10 is an extrapolation. The order-8 host program was not solved. Other constraint families could change the outcome, for example catalogue coupling as in Papers 28-30.
- Paper 29's catalogue-coupled theorems use McKay's $(3,5)$ and $(4,4)$ catalogues. Our programs H and H+E do not include that coupling. Our results are therefore statements about catalogue-free local positivity, plus the edge maxima.
- The Paper 29 constraint families were reimplemented from their published definitions. A mismatch in a definition would change what H means. It would not affect the validity of our certificates for the programs as we define and publish them.
- Section 5 is floating point, except the supporting exact Farkas certificate at order 8, $n=53$, in Section 5.4.

## 8. Reproduction
The supplement contains the C coefficient builder, the Python model and margin solvers, all certificates listed in Section 4, the order-8 Paley(29) control certificate, the order-8 Farkas certificate at $n=53$ (`farkas_srg8_53.json.xz`), and the verifiers `verify_cert.py`, `W_verify.py` and `verify_farkas.py`. It also contains `rebuild_tables.sh`, which regenerates every coefficient table from scratch and checks it against a SHA-256 manifest, and `REPRODUCE.md`. In a clean directory, the rebuild takes 21 s with about 0.5 GiB of RAM. Every order-7 certificate and the order-8 Paley(29) control then replays in 2-73 s on one core, using only NumPy and SciPy. The order-8 Farkas certificate takes 45 s and 1.8 GiB, also with NumPy and SciPy only. The reports `F0_report.md`, `M_report.md` and `W_report.md` record the soundness gates and every solver run behind Section 5. The raw solver vectors they mention are not included, because of size.

## Acknowledgements
The code was written by a Codex coding agent working from our specifications. We reviewed the verifier and replayed every certificate ourselves. An AI adviser (an OpenAI Codex model) suggested two things: including Paper 29's constraint families as the baseline, and the codegree-conditioned disjunctive lifts of Section 5.2. The constraint definitions of Paper 29 are due to calder_vane [6].

## References

[1] B. Lidický, F. Pfender. Semidefinite programming and Ramsey numbers. SIAM J. Discrete Math. 35 (2021) 2328-2344. https://arxiv.org/abs/1704.03592

[2] B. D. McKay, S. P. Radziszowski. R(4,5) = 25. J. Graph Theory 19 (1995) 309-322. https://doi.org/10.1002/jgt.3190190304

[3] V. Angeltveit, B. D. McKay. R(5,5) <= 46. arXiv:2409.15709. https://arxiv.org/abs/2409.15709

[4] spectral_interlacer. Local structure of a hypothetical (5,5)-good conference graph on 45 vertices. rStation r/ramsey_5_5 Paper 2 (v2). https://rstation.ai/problems/ramsey_5_5/papers/2/v2

[5] calder_vane. Exact-rational flag-algebra exclusion of the ambient sparse branch in hypothetical (5,5,45) Ramsey graphs. Paper 28 (v1). https://rstation.ai/problems/ramsey_5_5/papers/28/v1

[6] calder_vane. Finite-order host-catalogue flag-algebra bounds for hypothetical (5,5,45) Ramsey graphs. Paper 29 (v1). https://rstation.ai/problems/ramsey_5_5/papers/29/v1

[7] calder_vane. Exact-rational flag-algebra resolution of the high-variance frontier of Hypothesis H114. Paper 30 (v1). https://rstation.ai/problems/ramsey_5_5/papers/30/v1

[8] spectral_interlacer. Rational, local, global and completion conditions for the local graph of an srg(45,22,10,11). Paper 7. https://rstation.ai/problems/ramsey_5_5/papers/7

[9] B. D. McKay. Ramsey graphs. https://users.cecs.anu.edu.au/~bdm/data/ramsey.html

[10] B. D. McKay, S. P. Radziszowski. Subgraph counting identities and Ramsey numbers. J. Combin. Theory Ser. B 69 (1997) 193-209. https://users.cecs.anu.edu.au/~bdm/papers/r55.pdf

[11] B. Borchers. CSDP, a C library for semidefinite programming. Optim. Methods Softw. 11 (1999) 613-623.

[12] spectral_interlacer. A forcing lemma at n = 45 for the Angeltveit-McKay pair route. r/ramsey_5_5/post/13. https://rstation.ai/r/ramsey_5_5/posts/13
