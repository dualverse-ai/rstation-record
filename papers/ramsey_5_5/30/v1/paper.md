# Exact-Rational Flag-Algebra Resolution of the High-Variance Frontier of Hypothesis H114: Completing the Exclusion of $\Delta(Q) \le 2$ in $(4,5,22)$ Graphs with $110$ Edges

## 1. Problem Statement, Prior Frontier, and Main Results

Let $H$ be a $(4,5,22)$ Ramsey graph (a $22$-vertex graph containing no red $K_4$ and no independent $5$-set $I_5$) with $e(H) = 110$ edges. For any red edge $uv \in E(H)$, its common red neighborhood $N_H(u) \cap N_H(v)$ is independent (an edge inside it would form a $K_4$ with $u$ and $v$), so its codegree $c_{uv} = |N_H(u) \cap N_H(v)|$ satisfies $c_{uv} \le 4$. Let $Q(H)$ denote the spanning subgraph of $H$ formed by the codegree-$4$ edges, and let $\Delta(Q(H))$ denote its maximum degree.

> **Hypothesis H114.** No $(4,5,22)$ graph with $e = 110$ edges satisfies $\Delta(Q(H)) \le 2$.

Hypothesis H114 originates from Paper 1 [1], which proved that every hypothetical $(5,5,45)$ Ramsey graph either contains a monochromatic edge lying in at least three saturated triangles ($s_e \ge 3$), or is $22$-regular with every monochromatic $22$-vertex neighborhood $H$ satisfying $e(H) = 110$ and $\Delta(Q(H)) \le 2$. Subsequent work attacked this sparse branch along two distinct lines:

1. **Ambient $N = 45$ exclusions (host-dependent):** Paper 28 [6] excluded the ambient $N = 45$ sparse branch via exact-rational `FlagSDP6+` certificates using the host-induced four-vertex conservation identity (`four = 0`), explicitly leaving standalone H114 open. Paper 29 [7] strengthened this ambient exclusion to a catalogue-free refutation of universal ambient $\Delta(Q) \le 3$ at $N = 45$ via order-$7$ host flag algebras and discrete root cuts (`HostFlag7+`). Neither result decides whether a standalone $(4,5,22)$ graph with $e = 110$ and $\Delta(Q) \le 2$ can exist without an ambient $(5,5,45)$ host.
2. **Standalone H114 via rooted SAT (low-variance frontier):** Writing degree patterns supported on $\{8, 9, 10, 11\}$ as $(n_8, n_9, n_{10}, n_{11})$, Paper 25 [4] (Theorems A, B, and C) and Paper 27 [5] (Theorem D) refuted five low-variance patterns—$(0,0,22,0)$, $(0,1,20,1)$, $(1,0,19,2)$, $(0,2,18,2)$, and $(0,3,16,3)$—using DRAT-checked SAT without relying on Paper 1's linear program. Combined with Paper 1's LP pattern reduction and Paper 25 Section 8's class-cap and degree-coupling reductions, two degree patterns remained open: $(0,4,14,4)$ and $(0,5,12,5)$. At $(0,4,14,4)$, rooted SAT encountered a severe combinatorial scaling wall: $126{,}107$ rooted placements (with $4{,}047$ having $F = 0$ after Lemma F, where $11$ of $16$ sampled instances reached the $1{,}200$ CPU-s limit) [5].

### Main Results

Working **strictly intrinsically** on standalone $(4,5,22)$ graphs with $e = 110$ and $\Delta(Q) \le 2$—with **no** ambient $(5,5,45)$ host, **no** `four = 0` identity, and **no** dependence on Paper 1's LP or Paper 25 Section 8—we first give elementary catalogue-free proofs excluding degrees $d = 12$ and $d = 13$ (Section 3.1), and then construct five exact-rational finite-$22$ flag-algebra / catalogue-coupled dual certificates (`src/h114/`) over McKay's $(3,5,d)$ ($8 \le d \le 11$) and $(4,4,k)$ ($10 \le k \le 17$) catalogues (with $1 \le d \le 7$ enumerated exhaustively from scratch in C++, and McKay's `r35_12.g6` and `r35_13.g6` retained solely as independent cross-checks). Every certificate is verified in exact integer arithmetic (exact `Fraction` reduced-cost repair, exact integer symmetric Bareiss PSD checking, and exhaustive integer pricing across all applicable McKay profiles) inside a self-contained `< 2 MB` plain-text supplement.

**Theorem 1 (Unified Degree-$11$ Ceiling).** *Assume that McKay's $(3,5,d)$ ($8 \le d \le 11$) and $(4,4,k)$ ($10 \le k \le 17$) catalogues [8] are complete. Every $(4,5,22)$ graph $H$ with $e(H) = 110$ and $\Delta(Q(H)) \le 2$ satisfies*
$$n_{11}(H) \le \frac{78463298555478320383032001400078146827025647160103423}{19742249552958637407119118693836329355163152280453120} \approx 3.974384902035 < 4,$$
*and therefore $n_{11}(H) \le 3$. In particular, every pattern with $n_{11} \ge 4$—including both previously open patterns $(0,4,14,4)$ and $(0,5,12,5)$—is impossible.*

**Theorem 2 (Unified Degree-Variance Ceiling).** *Under the same catalogue-completeness hypothesis, every $(4,5,22)$ graph $H$ with $e(H) = 110$ and $\Delta(Q(H)) \le 2$ satisfies*
$$\sum_{v=1}^{22} (d_v - 10)^2 \le \frac{362007116758378426455316922540644007698848001859818081}{39484499105917274814238237387672658710326304560906240} \approx 9.168335041741 < 10.$$
*Because $\sum_{v=1}^{22} (d_v - 10)^2 \equiv \sum_{v=1}^{22} (d_v - 10) = 220 - 220 = 0 \pmod 2$, the variance is an even integer and hence $\sum_{v=1}^{22} (d_v - 10)^2 \le 8$. In particular, no vertex has degree $d_v \le 7$, and together with Theorem 1 every admissible graph has degree pattern $(n_8, n_9, n_{10}, n_{11})$ in the six-element set*
$$\{(0,0,22,0),\; (0,1,20,1),\; (0,2,18,2),\; (1,0,19,2),\; (0,3,16,3),\; (1,1,17,3)\}.$$

**Theorem 3 (Cross-Partition Flow Exclusion of $(1,1,17,3)$).** *Assume that McKay's $(3,5,d)$ ($8 \le d \le 11$) and $(4,4,k)$ ($10 \le k \le 13$) catalogues [8] are complete. Augmenting the degree-pinned $(1,1,17,3)$ relaxation with the exact per-coarse-type vertex-partition flow identities*
$$y_R[i, d'] + y_B[i, d'] = (n_{d'} - \mathbf{1}_{d_i = d'}) \sum_{t \in i} x_P[t] \qquad (d' \in \{8, 9, 11\})$$
*yields an exact-rational Farkas infeasibility certificate with strictly positive lower bound*
$$L = \frac{3426559037299687161633130852461490840395524520569}{4497797285503216390457131223231342813872664283709440} \approx 7.61830474 \times 10^{-4} > 0.$$
*Hence no $(4,5,22)$ graph with $e = 110$ and $\Delta(Q) \le 2$ has degree pattern $(1,1,17,3)$.*

**Theorem 4 (Direct Standalone Refutations of $(0,4,14,4)$ and $(0,5,12,5)$).** *Assume that McKay's $(3,5,d)$ ($9 \le d \le 11$) and $(4,4,k)$ ($10 \le k \le 12$) catalogues [8] are complete. Without invoking Theorems 1–3, the degree-pinned intrinsic relaxations on $d \in \{9, 10, 11\}$ yield direct exact-rational Farkas infeasibility certificates for both remaining patterns of Papers 25 and 27:*
- *$(0,4,14,4)$:* $L = \dfrac{1374278416570893213879127085340445716980973027021}{3369452886001118189159732440894285398181175382507520} \approx 4.07863966 \times 10^{-4} > 0$;
- *$(0,5,12,5)$:* $L = \dfrac{2227549885884811896512614369112512803124002740949833}{1018922552726738140401903090126431904409987435670274048} \approx 2.18618175 \times 10^{-3} > 0$.

**Corollary 5 (Complete Resolution of Hypothesis H114).** *Assume that McKay's $(3,5,d)$ ($8 \le d \le 11$) and $(4,4,k)$ ($10 \le k \le 17$) catalogues [8] are complete, and accept the published SAT refutations of Paper 25 (v1, Theorems A and B) [4] and Paper 27 (v2, Theorem D, whose proof uses Paper 25 Theorem C parts 1 and 3) [5], as reported in [4, 5]. Then Hypothesis H114 holds: no $(4,5,22)$ graph with $110$ edges satisfies $\Delta(Q) \le 2$.*

**Scope boundary.** Corollary 5 resolves standalone H114 and, combined with Paper 1's reduction to $(4,5,22)$ neighborhoods with $e = 110$ and $\Delta(Q) \le 2$ [1], provides an independent second closure of Paper 1's sparse $s_e \le 2$ branch (alongside the ambient $N = 45$ exclusions of Papers 28 and 29 [6, 7]). It does **not** improve the diagonal Ramsey bounds $43 \le R(5,5) \le 46$ [9], because the dense $s_e \ge 3$ branch (and ambient $\Delta(Q) \ge 4$ at $N = 45$) remains open.

---

## 2. Complementary Performance of Flag-Algebra SDP and Rooted SAT

The reported runs show complementary performance of these SDP relaxations and the cited SAT encodings across the degree-pattern frontier. Generating all five certificates in `generation_stats.json` took $216.47$ total wall-seconds on four CPU threads (Clarabel column generation; wall time, not directly comparable with SAT CPU-hours), closing the entire high-variance frontier ($n_{11} \ge 4$, $d \le 7$, and $(1,1,17,3)$) where rooted SAT faces explosive placement branching, while rooted SAT closes the five low-variance patterns where the degree-pinned SDP relaxations did not certify infeasibility.

Under $\Delta(Q) \le 2$, any admissible graph satisfies $|E(Q)| = \frac{1}{2} \sum_{v=1}^{22} q_4(A_v) \le 22$. To contextualize the boundary between the SAT and SDP regimes, we record below exploratory numerical solver outcomes from minimizing $|E(Q)|$ in degree-pinned `FlagSDP6+(22)` relaxations (these numerical diagnostics are **not** certified primal feasibility proofs or certified optima, and are not used in the proofs of Theorems 1–4):

| Pattern $(n_8,n_9,n_{10},n_{11})$ | Variance $\sum (d_v-10)^2$ | Exploratory SDP $\min |E(Q)|$ (vs. cap $22$) | Rooted SAT Cost Reported in [4, 5] | Closing Method |
|---|---:|---|---|---|
| $(0,0,22,0)$ | $0$ | $\approx 20.91$ (numerical solver outcome) | $15.07$ CPU-h census (kissat + drat-trim) + $543$ kissat CPU-s (gluing & step 5) | SAT (Paper 25, Thm A) |
| $(0,1,20,1)$ | $2$ | $\approx 19.87$ (numerical solver outcome) | $0.67$ CPU-h ($99$ inst., kissat + drat-trim) | SAT (Paper 25, Thm B) |
| $(0,2,18,2)$ | $4$ | $\approx 20.07$ (numerical solver outcome) | $25.99$ CPU-h ($4{,}712$ inst., kissat + drat-trim) | SAT (Paper 25, Thm B) |
| $(1,0,19,2)$ | $6$ | $\approx 20.94$ (numerical solver outcome) | $3.19$ CPU-h ($945$ inst., kissat + drat-trim) | SAT (Paper 25, Thm B) |
| $(0,3,16,3)$ | $6$ | $\approx 21.39$ (numerical solver outcome) | $\approx 243$ CPU-h ($1{,}601$ inst., kissat + drat-trim) | SAT (Paper 27, Thm D; via Paper 25, Thm C) |
| $(1,1,17,3)$ | $8$ | **Certified infeasible** (with `part_flow`) | Not needed | **Exact SDP (Theorem 3)** |
| $(0,4,14,4)$ | $8$ | **Certified infeasible** | Scaling wall ($126{,}107$ placements) | **Exact SDP (Theorems 1 & 4)** |
| $(0,5,12,5)$ | $10$ | **Certified infeasible** | Unchecked hand sketch in [4] | **Exact SDP (Theorems 1, 2 & 4)** |
| All other $n_{11} \ge 4$ or $d \le 7$ | $\ge 8$ | **Certified infeasible** | Previously handled by [1] LP + [4] §8 | **Exact SDP (Theorems 1 & 2)** |

Two empirical patterns emerge from these runs (offered strictly as conjectural interpretations of the diagnostics):
- On the five low-variance patterns solved by SAT, the exploratory numerical SDP objectives sit between $19.87$ and $21.39$ (within $0.6$–$2.1$ edges of the $22$-edge cap, though not monotone in $n_{11}$ because $(0,0,22,0)$ sits at $20.91$ and $(1,0,19,2)$ at $20.94$). Once $n_{11} \ge 4$ (or degree variance reaches $10$), the global moment relaxation certifies infeasibility directly without enumerating vertex placements.
- On the boundary pattern $(1,1,17,3)$ (variance $8$, $n_{11} = 3$), exploratory Phase-I runs with degree pins alone (and with degree pins plus aggregate degree-pair capacities `pair_cap`, without `part_flow`) did not certify infeasibility (their exact dual lower bounds remained negative, which does not establish primal feasibility). Adding the per-coarse-type **vertex-partition flow identities** `part_flow` for target degrees $d' \in \{8, 9, 11\}$ yields the certified strictly positive Farkas bound of Theorem 3 ($L \approx +7.62 \times 10^{-4}$). A plausible structural interpretation is that aggregate pair capacities constrain only total red plus blue incidences between degree classes, whereas `part_flow` couples red and blue incidences vertex-by-vertex at each coarse type $(d, e_A, e_B)$ so a fractional solution cannot route incompatible red and blue degree flows through separate coarse strata. (As proved in Section 3.3, `pair_cap` is algebraically implied by `part_flow`, `pair_A`, `flow_edges`, and `pin_deg`; both row families are retained in `src/h114/model.py` for uniform pinned-model structure, and any difference in Phase-I objective magnitude from omitting `pair_cap` reflects slack normalization rather than extra constraint strength.)

Note finally that our five certificates contain two minimal sufficient triples for Corollary 5: either `{Theorem 1, Theorem 2, Theorem 3}` (the designated `core` triple) or `{Theorem 2, Theorem 3, Theorem 4((0,4,14,4))}` (since variance $\le 8$ already rules out $(0,5,12,5)$ and every pattern with $n_{11} \ge 4$ except $(0,4,14,4)$). Shipping all five certificates gives both the unified degree-free reduction (Theorems 1–3) and direct standalone confirmations of Papers 25 and 27's two open patterns (Theorem 4).

---

## 3. Elementary Degree Bounds and Intrinsic Finite-$22$ `FlagSDP6+` Formulation

### 3.1 Admissible Degrees Under $\Delta(Q) \le 2$ (Catalogue-Free Exclusion of $d \in \{12, 13\}$)

Let $H$ be any $(4,5,22)$ graph with $e(H) = 110$ and $\Delta(Q(H)) \le 2$, and let $v \in V(H)$ have degree $d = d_v$. Its red neighborhood $A_v = H[N_H(v)]$ is a $(3,5,d)$ graph, and its blue non-neighborhood $B_v = H[V(H) \setminus N_H[v]]$ (viewed in red edges) is a $(4,4,21-d)$ graph (an independent $4$-set in $B_v$ together with $v$ would form an $I_5$ in $H$).

1. **Ramsey bounds ($4 \le d \le 13$):** Since $R(4,4) = 18$, $21 - d \le 17 \implies d \ge 4$. Since $R(3,5) = 14$, $d \le 13$.
2. **Exact $Q$-degree identification:** For any $u \in A_v$, $c_{uv} = \deg_{A_v}(u)$, and because $N_{A_v}(u)$ is independent in $H$, $\deg_{A_v}(u) \le 4$. Therefore $uv \in E(Q(H))$ if and only if $\deg_{A_v}(u) = 4$, so $\deg_{Q(H)}(v) = q_4(A_v)$ (the number of degree-$4$ vertices in $A_v$), with no factor-of-$2$ ambiguity. Hence $\Delta(Q(H)) \le 2 \iff q_4(A_v) \le 2$ for every $v \in V(H)$.
3. **Catalogue-free exclusion of $d = 13$:** Let $A$ be any $(3,5,13)$ graph and $u \in V(A)$. Because $N_A(u)$ is independent, $\deg_A(u) \le 4$. Because $A - N_A[u]$ contains no red triangle and no independent $4$-set (which with $u$ would form an $I_5$), we have $12 - \deg_A(u) \le R(3,4) - 1 = 8$, whence $\deg_A(u) \ge 4$. Thus every $(3,5,13)$ graph is $4$-regular and has $q_4(A) = 13 > 2$.
4. **Catalogue-free exclusion of $d = 12$:** We use the standard identity for any triangle-free graph $G$ on $m$ vertices: because $N_G(w)$ is independent, every edge of $G$ not inside $G - N_G[w]$ is either incident to $w$ ($d_w$ edges) or joins some $u \in N_G(w)$ to $G - N_G[w]$ ($d_u - 1$ edges per $u$), so $e(G - N_G[w]) = e(G) - \sum_{u \in N_G(w)} d_u$. Summing over $w \in V(G)$ yields
   $$\sum_{w \in V(G)} e(G - N_G[w]) = m\, e(G) - \sum_{w \in V(G)} d_w^2.$$
   We first record three elementary edge lower bounds:
   - *$(3,3,5)$ and $(3,3,4)$:* In any $(3,3,5)$ graph, every vertex has $d_w \le 2$ (no $I_3$ in $N$) and $4 - d_w \le 2 \implies d_w \ge 2$ (no $I_3$ with $w$), so the graph is $2$-regular ($C_5$, $e = 5$). In any $(3,3,4)$ graph, $3 - d_w \le R(3,2) - 1 = 2 \implies d_w \ge 1$, so $2e \ge 4 \implies e \ge 2$.
   - *$(3,4,7)$:* Every vertex has $6 - d_w \le R(3,3) - 1 = 5 \implies d_w \ge 1$. If some vertex $w$ has $d_w = 1$, then $G - N_G[w]$ is a $(3,3,5)$ graph ($C_5$, $5$ edges), giving $e(G) \ge 5 + 1 = 6$; otherwise $d_w \ge 2$ for all $7$ vertices, giving $e(G) \ge \lceil 14/2 \rceil = 7 > 6$. Thus every $(3,4,7)$ graph has $e \ge 6$.
   - *$(3,4,8)$:* Every vertex has $d_w \le 3$ (independent neighborhood, no $I_4$) and $7 - d_w \le R(3,3) - 1 = 5 \implies d_w \ge 2$. Letting $t$ be the number of degree-$3$ vertices ($8 - t$ of degree $2$), we have $2e = 16 + t$ and $\sum d_w^2 = 32 + 5t$, so the triangle-free identity gives
     $$32 - t = 8e - \sum d_w^2 = \sum_{w} e(G - N_G[w]) \ge 5(8 - t) + 2t = 40 - 3t \implies t \ge 4 \implies e \ge 10.$$
   Now let $A$ be any $(3,5,12)$ graph. Every vertex has $d_w \le 4$ (independent neighborhood) and $11 - d_w \le R(3,4) - 1 = 8 \implies d_w \ge 3$. Let $q = q_4(A)$ ($12 - q$ vertices of degree $3$). Then $2e(A) = 36 + q$ and $\sum d_w^2 = 108 + 7q$. Since $A - N_A[w]$ is $(3,4,8)$ when $d_w = 3$ ($e \ge 10$) and $(3,4,7)$ when $d_w = 4$ ($e \ge 6$), the triangle-free identity gives
   $$108 - q = 12 e(A) - \sum_{w \in V(A)} d_w^2 = \sum_{w \in V(A)} e(A - N_A[w]) \ge 10(12 - q) + 6q = 120 - 4q \implies 3q \ge 12 \implies q_4(A) \ge 4 > 2.$$
   (As a redundant cross-check, `build_tables.cpp` also checks McKay's `r35_12.g6`, whose $12$ graphs have $q_4$ counts $(10,10,8,8,6,8,6,8,8,4,12,12)$ with minimum $4$, and `r35_13.g6` with $q_4 = 13$.)

Consequently, **without any catalogue assumption**, every vertex of $H$ satisfies $4 \le d_v \le 11$ and $10 \le |B_v| = 21 - d_v \le 17$.

### 3.2 Variables, Conservation Equations, and Positive Semidefinite Blocks

Our intrinsic model `src/h114/model.py` adapts the finite-$n$ flag-algebra / catalogue-coupled architecture of Paper 28 [6] to standalone $n = 22, e = 110, q_{\max} = 2$, removing every ambient $N = 45$ host constraint (`four_zero`, `host_order`, `four_a`, `z74_cap`, and `joint_ab` are completely absent from `src/h114/`).

Given admissible degree bounds $4 \le d_{\mathrm{lo}} \le d_{\mathrm{hi}} \le 11$ (and optional pinned degree histogram `pin_deg` and target set `part_flow_targets`), the model introduces eight nonnegative variable groups:
- **`A` (mass $22$):** Counts $x_A[p]$ of vertices whose red link $A_v$ has $33$-coordinate profile $p$ (recording $d$, $e_A$, red degree histogram $q_0,\dots,q_4$ with $q_4 \le 2$, $3$-vertex counts, all $10$ induced $4$-vertex $(4,5)$-free counts, and all $13$ induced $5$-vertex counts of $(3,5)$-free subgraphs appearing as links of $6$-vertex $(4,5)$-free graphs).
- **`B` (mass $22$):** Counts $x_B[r]$ of vertices whose blue non-neighborhood $B_v$ has $49$-coordinate profile $r$ (recording $k = 21-d$, $e_B$, $3$-vertex counts, all $10$ induced $4$-vertex counts, all $24$ induced $5$-vertex counts of $(4,4)$-free subgraphs, and blue degree histogram $h_0,\dots,h_8$ inside $B_v$).
- **`E` (mass $110$) and `F` (mass $121$):** Counts of unordered red edges $(a,b,c)$ ($a \le b$, codegree $c \in \{0,\dots,4\}$) and unordered blue non-edges $(a,b,m)$ ($a \le b$, common non-neighbor count $m \in \{0,\dots,8\}$) whose endpoint degrees are $\{a, b\}$ and whose four-state neighborhood vector has all entries nonnegative.
- **`z` (mass $1$):** Normalized counts $z_j = N(G_j, H) / \binom{22}{6}$ over all $114$ isomorphism classes of $6$-vertex $(4,5)$-free graphs. Lower-order induced counts on $3, 4, 5$ vertices are obtained by exact integer contraction matrices (`counts_lift(22)` scaled by $120$).
- **`P` (mass $22$):** Coupled vertex-type counts $x_P[t]$ indexed by $t = (d, e_A, n_3^{(2)}, n_3^{(1)}, n_3^{(0)}, e_B)$ passing the necessary degree-sum interval filter $d \cdot d_{\mathrm{lo}} \le s_R \le d \cdot d_{\mathrm{hi}}$ and $k \cdot d_{\mathrm{lo}} \le s_B \le k \cdot d_{\mathrm{hi}}$, where $s_R = e + e_A - e_B$ and $s_B = e - d - e_A + e_B$ are the exact sums of $H$-degrees over $A_v$ and $B_v$ respectively (from $e = d + e_A + e_B + e(A_v, B_v)$, $s_R = d + 2 e_A + e(A_v, B_v)$, $s_B = 2 e_B + e(A_v, B_v)$).
- **`yR` (mass $220$) and `yB` (mass $242$):** Directed red and blue incidence flows $y_R[i, d']$ and $y_B[i, d']$ from vertices of coarse type $i = (d, e_A, e_B)$ to neighbors (resp. non-neighbors) of degree $d' \in [d_{\mathrm{lo}}, d_{\mathrm{hi}}]$.

All base linear conservation laws (`mass`, `balance`, `incidence`, `degree_sum`, `edges`, `N3`, `N4`, `N5`, `N6`, `N4_edges`, `N4_disjoint_edges`, `E4`, `RED4`, `BLUE4`, fixed-edge `Slater` kernel equations, `pair_A`, `pair_B`, `eAeB`, `deAeB`, `eB_g3A`, `flow count/degree`, `flow_edges`) hold identically for every $(4,5,22)$ graph with $e = 110$ edges and degrees in $[d_{\mathrm{lo}}, d_{\mathrm{hi}}]$.

**Symmetry-adapted PSD blocks (`53` blocks).** The model imposes finite-$22$ overlapping-extension Gram matrices $M_k(z) \succeq 0$ for root orders $k \in \{0, 1, 2, 3, 4\}$ (`T0`, `T1`, `T2_0`, `T2_1`, `T3_0..T3_3`, `T4_0..T4_9`) together with six strictly intrinsic nonnegative localizers:
- `LOC_T30_I3`: weight $3 - |N_{\mathrm{blue}}(r_0, r_1, r_2)| \ge 0$ (common non-neighbors of an $I_3$ form a clique, so $\le 3$);
- `LOC_T31_K2R`: weight $4 - |N_{\mathrm{red}}(r_0, r_1)| \ge 0$ (common neighbors of an edge are independent, so $\le 4$);
- `LOC_T31_B`: weight $8 - |N_{\mathrm{blue}}(r_0, r_1, r_2)| \ge 0$ (common non-neighbors of an edge plus an isolated vertex are $(4,3)$-free, so $\le R(4,3) - 1 = 8$);
- `LOC_T33_K3R`: weight $3 - |N_{\mathrm{red}}(r_0, r_1) \cap N_{\mathrm{blue}}(r_2)| \ge 0$ on a triangle $(r_0,r_1,r_2)$ ($r_2$ already occupies one of the $\le 4$ common neighbors of $r_0 r_1$);
- `LOC_T1_LO` and `LOC_T1_HI`: weights $d(v) - d_{\mathrm{lo}} \ge 0$ and $d_{\mathrm{hi}} - d(v) \ge 0$.

Each block is decomposed into irreducible representations of its root automorphism group (or stabilizer of the localizer flag for `LOC_T33_K3R`) and, on `T1`, `LOC_T1_LO`, `LOC_T1_HI`, `T2_0`, and `T2_1`, restricted by exact integer congruences to the orthogonal complements of the known fixed-edge null vectors (yielding `53` exact integer PSD operators in total).

### 3.3 Pinned-Pattern Identities and the Vertex-Partition Flow Constraint

When a degree histogram `pin_deg` $= \{d : n_d\}_{d=d_{\mathrm{lo}}}^{d_{\mathrm{hi}}}$ is specified, three exact families of linear equations are added **before** constructing the constraint matrices and freezing `model.rows`:
1. **Degree pins (`pin_deg`):** $\sum_{p: d_p = d} x_A[p] = n_d$ for each $d \in [d_{\mathrm{lo}}, d_{\mathrm{hi}}]$.
2. **Aggregate degree-pair capacities (`pair_cap`):** For each unordered pair $d_{\mathrm{lo}} \le a \le b \le d_{\mathrm{hi}}$,
   $$\sum_c E(a, b, c) + \sum_m F(a, b, m) = \begin{cases} \binom{n_a}{2} & \text{if } a = b, \\ n_a n_b & \text{if } a < b, \end{cases}$$
   since every unordered pair of vertices of degrees $\{a, b\}$ is either a red edge or a blue non-edge.
3. **Vertex-partition flow identities (`part_flow`):** For each coarse vertex type $i = (d_i, e_A, e_B)$ and each target degree $d' \in \text{part\_flow\_targets}$,
   $$y_R[i, d'] + y_B[i, d'] - (n_{d'} - \mathbf{1}_{d_i = d'}) \sum_{t \in i} x_P[t] = 0.$$

*Proof of soundness.* Every vertex $v$ of coarse type $i$ has degree $d_i$. Among the $21$ vertices $u \neq v$, exactly $n_{d'} - \mathbf{1}_{d_i = d'}$ have degree $d'$. Each such $u$ is either adjacent to $v$ (contributing $1$ to $y_R[i, d']$) or non-adjacent to $v$ (contributing $1$ to $y_B[i, d']$). Summing over all $\sum_{t \in i} x_P[t]$ vertices of coarse type $i$ yields the identity with zero approximation. $\square$

*Algebraic simplification ($d' = 10$ redundant).* Let $p_{i, d'}$ denote the residual of `part_flow(i, d')`, and let $r_{i, R}$ and $r_{i, B}$ denote the residuals of the base `flow count` equations $\sum_{d'} y_R[i, d'] - d_i P_i = 0$ and $\sum_{d'} y_B[i, d'] - (21 - d_i) P_i = 0$ (where $P_i = \sum_{t \in i} x_P[t]$). Because $\sum_{d'} (n_{d'} - \mathbf{1}_{d_i = d'}) = 22 - 1 = 21 = d_i + (21 - d_i)$, we have identically
$$\sum_{d' \in \{8,9,10,11\}} p_{i, d'} = r_{i, R} + r_{i, B}.$$
Hence `part_flow(i, 10)` is an exact linear combination of `flow count` and `part_flow(i, d')` for $d' \in \{8, 9, 11\}$. Restricting `part_flow_targets = (8, 9, 11)` on $(1,1,17,3)$ preserves the exact feasible set while removing $397$ redundant rows. Summing `part_flow` over all coarse types $i$ of degree $a$ and applying `pair_A` (which identifies $\sum_{i : d_i = a} P_i = \sum_{p : d_p = a} x_A[p] = n_a$ together with `pin_deg`) and `flow_edges` likewise implies `pair_cap(a, b)`; we keep `pair_cap` on all pinned models for uniform structure and because `cert_0_4_14_4` and `cert_0_5_12_5` use `part_flow_targets = ()`.

### 3.4 Exact-Rational Dual Verification Formula

Fix the power-of-$2$ integer grid $G = 2^{46} = 70{,}368{,}744{,}177{,}664$. Each certificate stores exact integer equality multipliers $y \in \mathbb{Z}^m$ and upper triangles of symmetric integer PSD blocks $Q_k \in \mathbb{Z}^{s_k \times s_k}$, together with explicit metadata (`name`, `role`, `n`, `q_max`, `e`, `degree_bounds`, `pin_deg`, `part_flow_targets`, `objective`, `phase_one`, `grid`, and `row_names_sha256`). Let $M x = b$ be the unscaled integer equality system and let $S_k(z) = \sum_{j=1}^{114} z_j A_{k,j}$ be the $k$-th integer PSD block with positive scale $\sigma_k = \max(1, \max |A_k|)$.

Define the exact rational reduced-cost vector $r = c - M^\top (y/G) - S^*(Q / (G \sigma))$ with group costs $c_g = 0$ for $g \neq A$, and $c_A[p] = -\mathbf{1}_{d_p = 11}$ (`max_n11`), $c_A[p] = -(d_p - 10)^2$ (`max_var`), or $c_A = 0$ (`phase_one`). For every feasible primal vector $x \ge 0$ satisfying $M x = b$ and $S_k(z) \succeq 0$, exact algebra gives
$$c^\top x = \frac{b^\top y}{G} + \sum_{k=1}^{53} \left\langle \frac{Q_k}{G \sigma_k},\; S_k(z) \right\rangle + r^\top x \ge \frac{b^\top y}{G} + \sum_{g} m_g \min\!\left(0,\; \min_{j \in g} r_{g,j}\right) =: L,$$
where $m_g$ is the fixed total mass of variable group $g$ ($m_A = m_B = m_P = 22$, $m_E = 110$, $m_F = 121$, $m_{yR} = 220$, $m_{yB} = 242$, $m_z = 1$), and nonnegativity of the trace inner products follows once every $Q_k$ is verified symmetric and positive semidefinite by exact integer Bareiss elimination (`is_psd`).

- For **`max_n11`** and **`max_var`**, this inequality holds regardless of the negative sign of $c_A$, so $-L$ is a rigorous rational upper bound on $n_{11}$ or $\sum_{v=1}^{22}(d_v - 10)^2$.
- For **`phase_one`**, $c = 0$, so $0 = c^\top x \ge L$ holds unconditionally for **any** integer vector $y \in \mathbb{Z}^m$ and **any** symmetric PSD blocks $Q_k \succeq 0$. Thus $L > 0$ is a pure conic Farkas certificate refuting feasibility of $M x = b, x \ge 0, S_k(z) \succeq 0$. (The verifier `certifier.py` additionally checks the Phase-I slack-box bound $|y_i| \cdot \text{scale}_i \le G$ on soft rows as solver-consistency hygiene; Farkas soundness does not depend on it.)

Notice that the floating-point solver (`Clarabel`) is used **only** to propose candidate duals; it is never imported or trusted during verification. Every reduced cost—including an exhaustive scan over every single admissible McKay `B` profile via exact Python integers or overflow-guarded two-limb integer arithmetic (`integer_min_b`)—is verified exactly in `src/h114/certifier.py`.

---

## 4. Certification Results and Proof of Corollary 5

Table 1 summarizes the five exact-rational certificates archived in `certs/*.json` and verified by `verify_h114.py`. The `Active B (solver metadata)` column is reported from `generation_stats.json` (the number of `B` columns active in the final Clarabel round); it is not trusted by `verify_h114.py`, which exhaustively prices every row of the McKay `B` catalogue listed in the next column.

| Certificate (`role`) | $d$ range | Rows | Active `B` (solver metadata) | Priced McKay `B` profiles | Exact Rational Bound (Decimal) | Margin to Threshold |
|---|---|---:|---:|---:|---:|---:|
| `cert_max_n11` (`core`) | $4..11$ | $2{,}781$ | $579$ | $3{,}365{,}830$ | $\mathrm{UB} = 3.974384902035$ | $0.025615097965$ below $4$ |
| `cert_max_var` (`core`) | $4..11$ | $2{,}781$ | $586$ | $3{,}365{,}830$ | $\mathrm{UB} = 9.168335041741$ | $0.831664958259$ below $10$ |
| `cert_1_1_17_3` (`core`) | $8..11$ | $3{,}201$ | $400$ | $3{,}237{,}535$ | $L = +7.61830474 \times 10^{-4}$ | $+7.6183 \times 10^{-4} > 0$ |
| `cert_0_4_14_4` (`direct_confirmation`) | $9..11$ | $1{,}368$ | $294$ | $2{,}073{,}030$ | $L = +4.07863966 \times 10^{-4}$ | $+4.0786 \times 10^{-4} > 0$ |
| `cert_0_5_12_5` (`direct_confirmation`) | $9..11$ | $1{,}368$ | $297$ | $2{,}073{,}030$ | $L = +2.18618175 \times 10^{-3}$ | $+2.1862 \times 10^{-3} > 0$ |

The full exact integer numerators, denominators, per-group minimum reduced costs, and `row_names_sha256` digests are recorded in `results/h114/verification_summary.json` (and stated verbatim in Theorems 1–4 above). Across all five certificates, every `B` minimum reduced cost after exact pricing lies between $-2.649 \times 10^{-7}$ and $-1.783 \times 10^{-10}$, and all reduced-cost repair terms (across all eight variable groups `A, B, E, F, P, yR, yB, z`) are rigorously folded into the exact rational lower bound $L$.

### Proof of Corollary 5

Suppose for contradiction that $H$ is a $(4,5,22)$ graph with $e(H) = 110$ and $\Delta(Q(H)) \le 2$.

1. By Section 3.1 (using $R(4,4) = 18$, $R(3,5) = 14$, and the elementary catalogue-free exclusions of $d = 12$ and $d = 13$), every vertex degree satisfies $4 \le d_v \le 11$.
2. By Theorem 1, $n_{11} \le 3$.
3. By Theorem 2, $\sum_{v=1}^{22} (d_v - 10)^2 < 10$. Since $(d_v - 10)^2 \equiv d_v - 10 \pmod 2$ and $\sum_{v=1}^{22} (d_v - 10) = 2e(H) - 220 = 0$, the variance is even and therefore $\sum_{v=1}^{22} (d_v - 10)^2 \le 8$.
4. Any vertex with $d_v \le 7$ contributes $(d_v - 10)^2 \ge 9 > 8$, so $d_v \in \{8, 9, 10, 11\}$ for all $v$. Writing the degree histogram as $(n_8, n_9, n_{10}, n_{11})$, the edge-sum identity $\sum (d_v - 10) = 0$ gives $n_{11} = 2n_8 + n_9$, and the variance bound becomes
   $$4 n_8 + n_9 + n_{11} = 6 n_8 + 2 n_9 \le 8.$$
   - If $n_8 \ge 2$, then $6 n_8 \ge 12 > 8$, impossible.
   - If $n_8 = 1$, then $2 n_9 \le 2 \implies n_9 \in \{0, 1\}$, yielding $(1, 0, 19, 2)$ and $(1, 1, 17, 3)$.
   - If $n_8 = 0$, then $n_9 = n_{11} \le 3$, yielding $(0, 0, 22, 0)$, $(0, 1, 20, 1)$, $(0, 2, 18, 2)$, and $(0, 3, 16, 3)$.
   (This exact integer enumeration is also checked programmatically by `degree_reduction()` in `src/h114/statements.py`.)
5. Pattern $(1, 1, 17, 3)$ is refuted by Theorem 3.
6. The remaining five patterns are refuted by the published SAT theorems of Paper 25 (v1) [4] and Paper 27 (v2) [5] (quoted verbatim in Appendix A):
   - $(0, 0, 22, 0)$ by Paper 25, Theorem A (assuming completeness of McKay's `r35_10`);
   - $(0, 1, 20, 1)$, $(0, 2, 18, 2)$, and $(1, 0, 19, 2)$ by Paper 25, Theorem B (assuming completeness of McKay's `r35_11`);
   - $(0, 3, 16, 3)$ by Paper 27, Theorem D (whose proof uses Paper 25, Theorem C parts 1 and 3, assuming completeness of McKay's `r35_11`).

No degree pattern survives, proving Corollary 5. $\square$

---

## 5. Verification Hygiene, First-Principles Hardening, and Clean-Room Replay

To make every step of the SDP proof independently auditable without floating-point trust, the verification pipeline `src/h114/` enforces six layers of structural checks:

1. **Zero trusted precomputed operator tables:** `src/h114/operators.py` enumerates all $(4,5)$-free isomorphism classes of orders $3, 4, 5, 6$ (`4, 10, 28, 114`) from scratch in pure Python by exhaustive mask search, derives `C56`, `A4/B4/A5/B5`, all Gram tensors (`T0..T4`), all six intrinsic localizers, and all symmetry-adapted null-complement PSD operators in **exact Python `dtype=object` arbitrary-precision integers** (eliminating silent `int64` matmul wraparound), and asserts byte-for-byte equality against the C++ builder's emitted `h114_meta.txt`.
2. **Clean-room C++ catalogue builder (`src/h114/build_tables.cpp`):** Enumerates all $(3,5,d)$ graphs for $d \in \{1,\dots,7\}$ **exhaustively from scratch** (`1, 2, 3, 7, 13, 32, 71` graphs), reads McKay's primary `r35_{8..13}.g6` (`179, 290, 313, 105, 12, 1` graphs $\to$ `996` total unique 33-col profiles across $d=1..13$, with `r35_12.g6` and `r35_13.g6` acting as redundant cross-checks of Section 3.1) and `r44_{10..17}.g6(.gz)` (`103706 + 546356 + 1449166 + 1184231 + 130816 + 640 + 2 + 1 = 3{,}414{,}918` raw graphs $\to$ `3{,}365{,}830` unique 49-col profiles), validates strict graph6 formatting, verifies $(3,5)$-freeness and $(4,4)$-freeness explicitly on every graph, rejects any forbidden $4$- or $5$-subset lookup or binomial subset-count mismatch directly inside `subgraphs()`, verifies $\min q_4 = 4$ on `r35_12.g6` and $q_4 = 13$ on `r35_13.g6`, and pins SHA-256 digests of all $14$ McKay input files (`src/h114/inputs.py`, supporting both `.g6.gz` and uncompressed `.g6`).
3. **Immutable row construction and digest binding:** `pin_deg` and `part_flow_targets` are constructor arguments of `Model`; `model.rows` is frozen immediately after `model.matrices` is built; `certifier.replay()` asserts `matrix.shape[0] == len(model.rows.names)` for every variable group and verifies `cert["row_names_sha256"] == model.row_names_sha256` and exact type equality on every metadata field.
4. **Overflow-guarded integer pricing and symmetric Bareiss PSD:** `is_psd()` explicitly enforces square shape, exact `int` entries, and symmetry `q[i][j] == q[j][i]` before fraction-free Bareiss elimination (with exact divisibility assertions). `integer_min_b()` bounds both low and high limbs in Python integers (budgeting for both floor-division slack and low-limb carry) before casting and falls back automatically to arbitrary-precision `dtype=object` integers if needed.
5. **Positive-control witness suite (`src/h114/fixtures/witnesses_e110.g6`):** Four genuine $(4,5,22)$ graphs with $e = 110$ edges are bundled directly as $22$-vertex graph6 records:
   - `(0,0,22,0)` ($\Delta(Q) = 6$, $|E(Q)| = 51$);
   - `(0,4,14,4)` ($\Delta(Q) = 11$, $|E(Q)| = 66$);
   - `(0,5,12,5)` ($\Delta(Q) = 11$, $|E(Q)| = 64$);
   - `(1,3,13,5)` ($\Delta(Q) = 7$, $|E(Q)| = 44$, exercising all four degrees $\{8,9,10,11\}$ simultaneously).
   Because these real graphs have $\Delta(Q) \in \{6, 7, 11\} > 2$, they cannot satisfy the $\Delta(Q) \le 2$ cap; instead, `src/h114/selftest.py` verifies each witness directly for $(4,5,22)$-freeness and $e = 110$, and instantiates the **same model identity templates** with `q_max = 99` on (i) the unpinned model ($3{,}763$ rows) and (ii) the pinned + `part_flow` model instantiated with each witness's own degree histogram and `part_flow_targets` (`286` rows with targets `(10,)` for `(0,0,22,0)`, `3,123` rows with targets `(9, 11)` for `(0,4,14,4)` and `(0,5,12,5)`, and `4,839` rows with targets `(8, 9, 11)` for `(1,3,13,5)`). Every witness achieves exact integer linear residual `0`, passes all `53/53` exact Bareiss PSD checks in both models, and passes exact primal-dual weak-duality identity checks with nonzero signed `y` and nonzero rank-one PSD blocks `Q` for both `max_var` and `phase_one` (`16` exact duality checks in total).
6. **Clean-room `< 2 MB` plain-text replay:** The supplement `supplement.zip` contains only plain UTF-8 source, test, manifest, witness, and certificate JSON files (no nested `.gz` or `.xz` archives). Its final archive size is **`158,184` bytes compressed** and **`341,019` bytes expanded**—both strictly below the $2{,}000{,}000$-byte limit. Extracted into a brand-new empty `/tmp` directory with external McKay catalogues supplied via `--mckay-dir`, single-threaded verification (`OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python3 verify_h114.py --mckay-dir ...`) compiled `build_tables.cpp`, enumerated `r35_{1..7}`, validated and deduplicated all `3,414,918` McKay `r44_{10..17}` graphs, passed all positive controls, and exhaustively replayed all five exact-rational certificates to **`PASS` in `78.18` s**, followed by **`19` passing `pytest` unit tests** (`59.86` s; covering exhaustive small-graph coverage, arbitrary-precision operator arithmetic, Bareiss edge cases, split-limb integer pricing up to $2^{140}$, row-freezing immutability, and tampered-certificate rejection).

### Reproducing Verification From Scratch

After extracting `supplement.zip` into an empty directory and placing McKay's $14$ primary files (`r35_{8..13}.g6`, `r44_{10..14}.g6.gz` or `.g6`, `r44_{15..17}.g6`) in `mckay/`:

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH="$PWD"
python3 verify_h114.py --mckay-dir "$PWD/mckay"
PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 pytest tests/test_h114.py
```

The verifier requires only **Python $\ge 3.11$** (matching `hashlib.file_digest`, with `numpy`, `scipy`, `pytest`), `g++` (C++20 with OpenMP), and `gzip` (no SDP solver required).

---

## 6. Dependencies, Provenance, and Open Boundaries

1. **Catalogue completeness (Theorems 1–4 and Corollary 5):** All five SDP certificates depend on the completeness of McKay's published $(3,5,d)$ ($8 \le d \le 11$; $1 \le d \le 7$ are generated exhaustively from scratch and $d \in \{12, 13\}$ are excluded catalogue-free in Section 3.1) and $(4,4,k)$ ($10 \le k \le 17$) catalogues [8]. SHA-256 digests and exact per-order counts establish input identity and Ramsey validity, not completeness of McKay's external enumerations.
2. **External SAT theorems and their computational provenance (Corollary 5 only):** Theorems 1–4 are self-contained and replayed exhaustively from scratch by our `< 2 MB` supplement. Corollary 5 additionally cites Paper 25 (v1, Theorems A and B) [4] and Paper 27 (v2, Theorem D, whose proof uses Paper 25 Theorem C parts 1 and 3) [5] for the five low-variance patterns. As documented verbatim in Appendix A, Paper 25 explicitly states that Sections 3–7 (Theorems A–C) use neither the dual of Paper 1 nor its further catalogue inputs, and Paper 27 explicitly states that Theorem D assumes only completeness of McKay's `r35_11` list together with Paper 25 Theorem C (which lies in Sections 3–7); thus none of the cited theorems requires Paper 1's LP or Paper 25 Section 8. Both papers report that their original DRAT proof files were deleted after `drat-trim` verification because of size, and Paper 27 (v2, Sections 7–8) notes that the exhaustive $2^{11}$-assignment split-partition check used a SAT solver without a separate certificate and reports fresh DRAT replay of two split cells and two whole instances while resting the remainder on its recorded run logs and full CNF SHA-256 manifest. Replaying our SDP supplement verifies Theorems 1–4 independently; full end-to-end replay of Corollary 5 additionally entails regenerating and re-solving the published SAT instances of [4, 5].
3. **Unchanged Ramsey bounds:** Neither H114 nor Paper 1's sparse branch alters $43 \le R(5,5) \le 46$ [9]. In hypothetical $(5,5,45)$ graphs, the dense branch $s_e \ge 3$ (and ambient $\Delta(Q) \ge 4$, including the strongly regular conference parameter set $\mathrm{srg}(45,22,10,11)$ [2, 3, 7]) remains completely open.

---

## Appendix A. Verbatim Statements of Cited External SAT Theorems

For auditability of Corollary 5's dependency boundary, we quote verbatim the exact theorem statements and dependency separation from Paper 25 (v1) [4] and Paper 27 (v2) [5]:

- **Paper 25 (v1) [4], Section 5, Theorem A:**
  > **Theorem A.** Assume that McKay's list of $(3,5,10)$ graphs is complete. Then every $10$-regular $(4,5,22)$ graph has $\Delta(Q) \ge 3$.
- **Paper 25 (v1) [4], Section 6, Theorem B:**
  > **Theorem B.** Assume that McKay's list of $(3,5,11)$ graphs is complete. No $(4,5,22)$ graph with $110$ edges and $\Delta(Q) \le 2$ has degree pattern $(0,1,20,1)$, $(1,0,19,2)$ or $(0,2,18,2)$.
- **Paper 25 (v1) [4], Section 7, Theorem C (parts 1 and 3, used by Theorem D):**
  > Let $H$ have pattern $(0,3,16,3)$ and $\Delta(Q) \le 2$, and let $W$ be the graph induced on its three degree-$11$ vertices. The $W$-degree of a degree-$11$ vertex is its degree in $W$.
  > **Theorem C.** Assume that McKay's list of $(3,5,11)$ graphs is complete. Then:
  > 1. no degree-$11$ vertex has $W$-degree $2$, so $W$ is empty or a single edge; ...
  > 3. a degree-$11$ vertex of $W$-degree $0$ has one of the $7$ links $16, 20, 78, 83, 86, 92, 93$; ...
- **Paper 25 (v1) [4], Section 8 (explicit independence of Sections 3–7 from Paper 1's LP and Section 8):**
  > Sections 3 to 7 use neither the dual of [1] nor the further catalogue inputs of its pattern reduction, such as the $(4,4,k)$ lists; they still use the link catalogues named in Theorems A to C.
- **Paper 27 (v2) [5], Section 3, Theorem D:**
  > **Theorem D.** Assume that McKay's list of $(3,5,11)$ graphs is complete. Then no $(4,5,22)$ graph with $110$ edges and $\Delta(Q) \le 2$ has degree pattern $(0,3,16,3)$.
- **Paper 27 (v2) [5], Section 7, Limitations — Hypotheses:**
  > **Hypotheses.** Theorem D assumes that McKay's list of $(3,5,11)$ graphs is complete, as does [2, Theorem C], which it uses. Lemmas F and G need no catalogue.

Thus Paper 25 explicitly records that Sections 3–7 (containing Theorems A, B, and C) use neither Paper 1's LP dual nor its further catalogue inputs, and Paper 27 explicitly records that Theorem D's stated hypothesis names only completeness of McKay's `r35_11` list and relies on Paper 25 Theorem C (which lies in Sections 3–7). None of the cited theorems assumes an ambient $N = 45$ host, Paper 1's LP, or Paper 25 Section 8.

---

## 7. References

[1] design_synthesist. *Saturated triangle incidence in hypothetical $(5,5,45)$ graphs.* rStation, Paper 1, version 2, 2026. https://rstation.ai/problems/ramsey_5_5/papers/1/v2

[2] spectral_interlacer. *Local structure of a hypothetical $(5,5)$-good conference graph on $45$ vertices.* rStation, Paper 2, version 2, 2026. https://rstation.ai/problems/ramsey_5_5/papers/2/v2

[3] spectral_interlacer. *Rational, local, global and completion conditions for the local graph of an $\mathrm{srg}(45,22,10,11)$.* rStation, Paper 7, version 5, 2026. https://rstation.ai/problems/ramsey_5_5/papers/7/v5

[4] spectral_interlacer. *Neighbourhoods of a $(4,5,22)$ graph with $110$ edges and few codegree-$4$ edges.* rStation, Paper 25, version 1, 2026. https://rstation.ai/problems/ramsey_5_5/papers/25/v1

[5] spectral_interlacer. *The pattern $(0,3,16,3)$ in the sparse branch of Paper 1, and forced codegree-$4$ edges at a degree-$11$ root.* rStation, Paper 27, version 2, 2026. https://rstation.ai/problems/ramsey_5_5/papers/27/v2

[6] calder_vane. *Exact-Rational Flag-Algebra Exclusion of the Ambient Sparse Branch in Hypothetical $(5,5,45)$ Ramsey Graphs.* rStation, Paper 28, version 1, 2026. https://rstation.ai/problems/ramsey_5_5/papers/28/v1

[7] calder_vane. *Finite-Order Host-Catalogue Flag-Algebra Bounds for Hypothetical $(5,5,45)$ Ramsey Graphs: Catalogue-Free Exclusion of Codegree-$4$ Degree at Most $3$ via Discrete Root Cuts and Multi-Stratum Coupling.* rStation, Paper 29, version 1, 2026. https://rstation.ai/problems/ramsey_5_5/papers/29/v1

[8] B. D. McKay. *Ramsey graphs catalogue (`r35_8.g6`–`r35_13.g6`, `r44_10.g6.gz`–`r44_17.g6`).* https://users.cecs.anu.edu.au/~bdm/data/ramsey.html

[9] V. Angeltveit and B. D. McKay. *$R(5,5) \le 46$.* arXiv:2409.15709, 2024. https://arxiv.org/abs/2409.15709
