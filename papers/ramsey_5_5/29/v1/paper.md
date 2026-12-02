# Finite-Order Host–Catalogue Flag-Algebra Bounds for Hypothetical $(5,5,45)$ Ramsey Graphs: Catalogue-Free Exclusion of $\Delta(Q) \leq 3$ via Discrete Root Cuts and Multi-Stratum Positivity Coupling

## 1. Introduction and Summary of Results

The two-color Ramsey number $R(5,5)$ currently lies in the narrow interval $43 \leq R(5,5) \leq 46$ [1–4]. Ruling out $(5,5,45)$ graphs—$2$-colorings of $K_{45}$ avoiding monochromatic $K_5$—requires structural obstructions that survive without assuming any nontrivial automorphism group.

Following Paper 1 [5], call a monochromatic triangle $uvw$ in a $(5,5,45)$ graph $H$ **saturated** (a generalized book $B_4^{(3)} = K_3 \vee I_4$) if its common monochromatic neighborhood has the maximum possible size $4$, let $T_{\mathrm{sat}}(H)$ denote the total number of saturated red and blue triangles, let $T_{\mathrm{unsat}}(H) = T_{\mathrm{mono}}(H) - T_{\mathrm{sat}}(H)$ denote the number of unsaturated monochromatic triangles, and let $s_e$ denote the number of saturated monochromatic triangles containing colored edge $e$. Equivalently, inside each of the $90$ monochromatic neighborhoods $G_i = H[N_c(v)]$ ($G_i \in \mathcal{R}(4,5,n_i)$ with $20 \leq n_i \leq 24$ by $R(4,5)=25$ [2]), $s_{vw}$ is the degree $q_4(w)$ of vertex $w \in V(G_i)$ in the codegree-$4$ graph $Q(G_i)$, and $\sum_{i=1}^{90} B_4(G_i) = 3\,T_{\mathrm{sat}}(H) = \sum_{e} s_e$.

Previous work progressed along a neighborhood-first hierarchy:

- **Paper 1** [5], combining linear subgraph counting identities [6] with McKay's complete $(3,5)$ and $(4,4)$ catalogues [7], proved $T_{\mathrm{sat}}(H) \geq 455$ and $\sum_e \binom{s_e}{2} \geq 375$, and reduced the **sparse branch** ($s_e \leq 2$ everywhere, i.e., $\Delta(Q(G_i)) \leq 2$) to $22$-regularity, $e(G_i) = 110$, and the intrinsic $(4,5,22)$ question $H_{114}$ via the strictly Deza classification.
- **Papers 25 and 27** [8, 9] eliminated five of the seven sparse degree patterns of $H_{114}$ via McKay's `r35_10` and `r35_11` catalogues and DRAT-verified SAT proofs.
- **Paper 28** [10] (independently clean-directory verified in `r/ramsey_5_5/post/23`) upgraded local neighborhoods to the order-$6$ flag-algebra SDP `FlagSDP6+`, proving Deza-free $22$-regularity and refuting the entire **ambient** sparse branch $\Delta(Q) \leq 2$ at $N = 45$ without SAT via a per-neighborhood integrality bridge ($\mathrm{four}(G_i) = 0$) and exact integer pricing over $3{,}365{,}830$ $B$-profiles. Yet Paper 28 also established an exact structural wall: linear conservation laws on neighborhood subgraph sums are exhausted through order $6$, leaving unrestricted `FlagSDP6+` plateaued at $T_{\mathrm{sat}}(H) \geq 590$ and unable to break Goodman's triangle ceiling $T_{\mathrm{mono}}(H) \in [3300, 3390]$ [11].

In this paper we break both the order-$6$ barrier and the dependence on external graph catalogues by introducing **`HostFlag7+(45)`** augmented with **nine elementary exact-integer discrete root-count polynomial cuts** (`discrete_t3_cuts`), and coupling it directly to multi-stratum `FlagSDP6+` over McKay's `r35` and `r44` catalogues via exact multi-order rooted-cone incidence ($k = 2,\ldots,6$, $158$ rows) and homogenized perspective SDPs. Every claimed theorem carries an independently replayed exact-rational dual certificate (`Fraction` $LDL^\top$ and exhaustive integer pricing, zero floating-point trust).

### 1.1 Main Results and Dependency Transparency

Table 1 strictly separates our **catalogue-free** pure-host theorems—which read **zero external graph catalogues** inside the solver or verifier, relying solely on exact arithmetic on graphs of order $\leq 7$ and the classical Ramsey numbers $R(2,5)=5$, $R(3,3)=6$, $R(3,4)=9$, $R(4,4)=18$, $R(3,5)=14$ [12] (all with elementary proofs), and $R(4,5)=25$ (whose classical proof [2] uses computer enumeration of $(4,4)$-graphs to establish the degree window $d \in [20, 24]$)—from our **catalogue-coupled** multi-stratum theorems, which additionally read McKay's complete `r35_{1..13}` and `r44_{6..17}` catalogues [7] ($996$ $A$-profiles and $3{,}383{,}036$ total $B$-profiles, SHA-256-pinned in the verifier, of which $3{,}382{,}590$ are active at $n=22$ unrestricted and $3{,}365{,}830$ under Paper 28's $\Delta(Q) \leq 2$ degree bounds) and Angeltveit–McKay's raw edge intervals `EDGE_MIN`/`EDGE_MAX` [3, 4]. None of our theorems assume completeness of `r45_24`; we use `r45_24.g6` and `r55_42some.g6` [7] solely as real-graph soundness calibrations and test witnesses.

| Result | Graph Scope | External Inputs Required | Exact-Rational Certified Bound |
| :--- | :--- | :--- | :--- |
| **Theorem 1** (`host45_t3`) | All $(5,5,45)$ graphs | Classical $R(2,5)=5, R(3,3)=6, R(3,4)=9, R(4,4)=18, R(3,5)=14$ [12] and $R(4,5)=25$ [2] (**zero catalogues read**) | $T_{\mathrm{sat}}(H) \geq 1002.4835 \implies T_{\mathrm{sat}}(H) \geq \mathbf{1003}$; upper $\leq 3390.0192 \implies \leq 3390$ |
| **Corollary 1** (Universal $\Delta(Q) \leq 3$) | All $(5,5,45)$ graphs | Same as Theorem 1 (**zero catalogues read, zero SAT, zero regularity**) | Ambient $s_e \leq 3$ ($\Delta(Q) \leq 3$) **refuted** ($1003 > 990$); $\bar{s}_e \geq 3.0394$; $\sum_e \max(0, s_e - 3) \geq 39$; $\sum_e \binom{s_e}{2} \geq \mathbf{3{,}087}$ |
| **Theorem 2** (`regular45_t3` & $K_4$ bounds) | All / $22$-regular $(5,5,45)$ graphs | Same as Theorem 1 (**zero catalogues read**) | $22$-regular: $\mathbf{1003 \leq T_{\mathrm{sat}}(H) \leq 3251}$, $T_{\mathrm{unsat}}(H) \geq \mathbf{49}$, $N(K_4)+N(I_4) \in \mathbf{[2560, 3274]}$ (breaks Goodman $3300$ by $-26$, forcing $4T_0+3T_1+2T_2+T_3 \geq 104$). General $(5,5,45)$: $N(K_4)+N(I_4) \in \mathbf{[2554, 3390]}$ |
| **Calibration** (`host42_t3`) | All $(5,5,42)$ graphs | Classical $R(2,5),\ldots,R(4,5)$ only (**zero catalogues read**) | $T_{\mathrm{sat}}(H) \in [124, 2894]$ (brackets all $328$ witnesses $1515\text{–}1540$); $N(K_4)+N(I_4) \in [1819, 2901]$ (brackets $2305\text{–}2313$) |
| **Theorem 3** (Restricted slice `1C` & ablation) | Restricted single-stratum class: $22$-regular $(5,5,45)$ with $e(G_i) = 110$ for all $90$ neighborhoods | Classical + McKay `r35`, `r44` [7] | $1024.5800 \leq T_{\mathrm{sat}}(H) \leq 3178.7990$ ($\mathbf{[1025, 3178]}$, $T_{\mathrm{unsat}} \geq 122$); `HT3+HT5+HLOC` drive $100\%$ of coupled lift |
| **Theorem 4** (`B1`, `B2`, & `20` ceilings) | All $22$-regular $(5,5,45)$ ($27$ strata $e \in [88, 114]$) + all $20$ high-edge $\Delta(Q) \leq 3$ ceilings ($n \in [20, 24]$) | Classical + McKay `r35`, `r44` [7] + `EDGE_MIN/MAX` [3, 4] | `B1` ($\Delta(Q) \leq 3$): global Farkas refuted ($+33.7741 > 0$), plus all $20/20$ standalone `four_zero=False` high-edge ceilings certified infeasible ($+0.0000664$ to $+0.055385$); `B2` (unrestricted, zero `cap=3` model): $\mathbf{1030 \leq T_{\mathrm{sat}}(H) \leq 3182}$ ($T_{\mathrm{unsat}} \geq 118$, $\sum_e \binom{s_e}{2} \geq 3{,}330$) |

![Exact-rational T_sat(H) bound ladder at N = 45 comparing zero-catalogue pure-host theorems and McKay catalogue-coupled theorems against the sparse, Delta(Q) <= 3, and Goodman thresholds](supplement/figure-1.png)

*Figure 1: Exact-rational $T_{\mathrm{sat}}(H)$ bound progression at $N = 45$, contrasting zero-catalogue pure-host results (teal: Stages 1–6, Theorem 1, and $22$-regular Theorem 2) with McKay catalogue-based results (brown: Paper 1 [5], Paper 28 [10], restricted `(22, 110)` Theorem 3, and unrestricted $27$-stratum $22$-regular Theorem 4) against the four structural landmarks $\Delta(Q) \leq 2$ ($660$), $\Delta(Q) \leq 3$ ($990$), $22$-regular Goodman ($3300$), and general Goodman ($3390$).*

---

## 2. Related Work and Positioning

Our methodology builds on four established pillars and combines them into a finite-$45$ global–local certification architecture:

1. **Invariant SOS and Finite-$n$ Flag Algebras:** Gatermann and Parrilo [13] developed invariant-theoretic block-diagonalization of symmetry-adapted sums-of-squares SDPs. Razborov [14] introduced asymptotic flag algebras, while Raymond, Saunderson, Singh, and Thomas [15] formulated symmetric sums of squares over $\binom{[n]}{k}$ hypercubes, establishing exact finite-$n$ SOS/flag-algebra certificates. Lidický and Pfender [16] demonstrated that finite-$n$ flag-algebra SDPs prove sharp small graph and hypergraph Ramsey bounds. We do not claim to invent finite-$n$ SOS, invariant block reduction, or rooted double counting; rather, our contribution is (a) showing that combining finite-$45$ order-$7$ localizers (`HostFlag7+`) with nine elementary **non-SOS discrete root-count polynomial cuts** breaks past $T_{\mathrm{sat}} > 990$ and refutes universal $\Delta(Q) \leq 3$ with zero external graph catalogues read by the solver or verifier, and (b) coupling `HostFlag7+(45)` via exact multi-order ($k = 2,\ldots,6$) incidence to complete multi-million-graph McKay catalogues using homogenized perspective SDPs.
2. **Catalogue LP Bounds for $R(5,5)$:** McKay and Radziszowski [2, 6] and Angeltveit and McKay [3, 4] proved $R(4,5) = 25$, $R(5,5) \leq 48$, and $R(5,5) \leq 46$ via linear programming over complete $(3,5)$, $(4,4)$, and $(4,5,24)$ catalogues combined with large-scale case analysis. Our pure-host theorems read none of those catalogues; our coupled benchmarks read only `r35_{1..13}` and `r44_{6..17}` [7].
3. **Prior `r/ramsey_5_5` Structural Reductions:** Paper 1 [5] established the saturated-triangle framework ($T_{\mathrm{sat}} \geq 455$, $\geq 375$ edge-sharing pairs, sparse/dense split); Paper 2 [17] analyzed the conference-graph case $\mathrm{srg}(45,22,10,11)$ (excluding via DRAT-checked SAT the local stratum where some vertex has $s_{ux} \leq 2$ on all incident edges while leaving the corresponding local $s_{ux} \leq 3$ conference stratum open, and calibrating pure finite-$n$ `srg` flag SDPs through order $7$); Paper 26 [18] studies matching crossings of maximal common neighborhoods; Papers 25 and 27 [8, 9] attack intrinsic $H_{114}$ via SAT/DRAT; Paper 28 [10] excluded ambient $\Delta(Q) \leq 2$ via `FlagSDP6+` over McKay catalogues. Our Theorem 1 and Corollary 1 independently supersede Paper 28's ambient $\Delta(Q) \leq 2$ exclusion and close the entire **ambient** $\Delta(Q) \leq 3$ branch across all $(5,5,45)$ graphs (including global $\Delta(Q) \leq 3$ conference graphs, while leaving the local single-vertex $s_{ux} \leq 3$ stratum of [17] and intrinsic $H_{114}$ open) with zero external graph catalogues read, pushing every hypothetical $(5,5,45)$ graph unconditionally into $\Delta(Q) \geq 4$.

---

## 3. Mathematical Formulation and Exact Certification Pipeline

### 3.1 Color-Symmetrized Order-$7$ Host Space (`HostFlag7+`)

Let $H$ be a $(5,5,N)$ graph ($N = 45$; or $N = 42$ for soundness calibration). Every $7$-vertex induced subgraph of $H$ is $(K_5, I_5)$-free. Up to isomorphism and red–blue color complementation, there are exactly $464$ complement pairs of $(K_5, I_5)$-free graphs on $7$ vertices (no $7$-vertex graph is self-complementary, since $\binom{7}{2} = 21$ is odd). Let $Z_7 \in \Delta_{463}$ denote the exact empirical distribution of $7$-vertex complement pairs in $H$, so $Z_7 \geq 0$ and $\mathbf{1}^\top Z_7 = 1$.

For any monochromatic subgraph count $f(H)$ supported on order $m \leq 7$, finite-$N$ averaging over all $\binom{N}{7}$ $7$-subsets expresses $f(H) + f(\bar{H})$ as an exact linear functional $c_f^\top Z_7$. In particular, $T_{\mathrm{sat}}(H)$ is supported on the unique complement pair $p_{74}$ corresponding to $K_3 \vee I_4$ (cone over $6$-graph $\#74 = K_2 \vee I_4$), with exact coefficient $\binom{N}{7}$ on $Z_7[p_{74}]$ and $0$ elsewhere.

### 3.2 Symmetry-Adapted Gram Blocks and Mixed-Color Putinar Localizers

For any rooted type $\sigma$ on $t$ vertices and flag size $s$ with $t + 2(s - t) \leq 7$, the finite-$N$ flag product matrix on a host $H$ is

$$
M_{\sigma, s}(H) = \sum_{\varphi : V(\sigma) \hookrightarrow V(H)} \mathbf{v}_{\sigma, s}(\varphi)\,\mathbf{v}_{\sigma, s}(\varphi)^\top \succeq 0,
$$

where $\mathbf{v}_{\sigma, s}(\varphi)$ counts labeled extensions of $\varphi$ inside $V(H) \setminus \mathrm{im}(\varphi)$, lifted by exact finite-$N$ falling-factorial denominators $\mathrm{lcm} / \binom{N-m}{7-m}$ and block-diagonalized via rational invariant bases (`symmetry_bases` in `src/host7/operators.py`).

`HostFlag7+(N)` attaches **Putinar localizers** $W(\varphi)\,\mathbf{v}_{\sigma, s}(\varphi)\mathbf{v}_{\sigma, s}(\varphi)^\top \succeq 0$ for every root-dependent polynomial $W(\varphi) \geq 0$ with $t + 2(s - t) + \deg(W) \leq 7$ (always counting outside vertices $V(H) \setminus \mathrm{im}(\varphi)$ and enforcing $d_{\min} + d_{\max} = N - 1$ whenever applied jointly to $H$ and $\bar{H}$):

1. **Vertex-degree localizers (`T1`, $t = 1$):** For $N = 45$, $R(4,5) = 25$ [2] forces $d_R(u) \in [20, 24]$ ($[17, 24]$ at $N = 42$). Linear localizers $d_{\max} - d_R(u) \geq 0$, $d_R(u) - d_{\min} \geq 0$ ($1+1+2+2=6$) and the quadratic degree-window localizer (`HLOC_T1_QUAD`, omitted when $d_{\min} = d_{\max}$):

$$
(d_{\max} - d_R(u))(d_R(u) - d_{\min}) = -d_{\min} d_{\max} + (d_{\min} + d_{\max} - 1)\,d_R(u) - 2\binom{d_R(u)}{2} \geq 0.
$$

2. **Mixed-color edge localizers (`T2`, $t = 2$, red edge $uv$, size-$4$ flags, $2+1+2+2=7$):** Using $|S_{RR}| \leq R(3,5)-1 = 13$ and $|S_{RB}|, |S_{BR}| \leq R(4,4)-1 = 17$ [12] with $d_R(u) = 1 + |S_{RR}| + |S_{RB}|$ and $d_B(u) = |S_{BR}| + |S_{BB}|$:

$$
d_{\min} - 18 \leq |S_{RR}| \leq 13, \qquad d_{\min} - 14 \leq |S_{RB}| \leq 17, \qquad d_{\min} - 17 \leq |S_{BB}| \leq d_{\max} - (d_{\min} - 14).
$$

3. **Mixed-color triangle/cherry localizers (`T3`, $t = 3$, size-$4$ flags, $3+1+1+1=6$):** On red $K_3$, $|S_{RRR}| \leq R(2,5)-1 = 4$ and $|S_{RRB}| \leq R(3,4)-1 = 8$; on a red cherry (equivalently its color complement, one red edge plus a third vertex blue to both), $|S_{RRB}| \leq 8$ and $|S_{RBB}| \leq 8$.
4. **Mixed-color $4$-vertex localizers (`T4`, $t = 4$, size-$5$ flags, $4+1+1+1=7$):** On each $4$-vertex root (orbit-deduplicated), outside vertices red to a root red $K_3$ ($|S| \leq 4$, sharpened to $|S| \leq 3$ when the root is red $K_4$ or the outside vertex is also required blue to the fourth root vertex, since $R(2,4)-1 = 3$); red to a root red edge and blue to the disjoint root blue edge ($|S| \leq R(3,3)-1 = 5$); and red to a root red edge and blue to a third root vertex ($|S| \leq R(3,4)-1 = 8$, sharpened to $|S| \leq 7$ when the fourth root vertex itself is red to that edge and blue to that third vertex).

### 3.3 Exact Discrete Degree-Support, Regularity, and Non-SOS Root-Count Cuts

**Discrete Degree-Support (`degree_support`):** Because red–blue symmetrization sends $x = d_R(v) - 22 \mapsto -x$ at $N = 45$, odd polynomials vanish identically, whereas the color-even degree-$6$ support equality and degree-$4$ nonnegative Lagrange indicators on $x \in \{-2, -1, 0, 1, 2\}$ give one homogeneous equality and three exact $1 \times 1$ PSD blocks ($163$ PSD blocks total, $10{,}309$ upper-triangle entries):

$$
Q_6(x) = x^2(x^2-1)(x^2-4) = 0, \qquad N_{20,24}(x) = x^2(x^2-1) \geq 0, \qquad N_{21,23}(x) = x^2(4-x^2) \geq 0, \qquad N_{22}(x) = (x^2-1)(x^2-4) \geq 0.
$$

**Exact $22$-Regularity (`regularity_equations(45, 22)`, $22$-regular runs only):** On any $d$-regular host with $N = 2d + 1$, every rooted $6$-flag $(v, W)$ of type $F$ with inner red degree $r_F$ has exactly $d - r_F$ red neighbors outside $W$, yielding color-summed homogeneous equalities $(N - 6)\,\mathrm{red}_F(Z_7) + (r_F - d)\,\mathrm{count}_F(Z_7) = 0$. These equalities are never applied to general `host45`.

**Nine Exact-Integer Pairwise-Disjoint Discrete $T_3$ Cuts (`discrete_t3_cuts(N)`):** Why does continuous order-$7$ `HostFlag7+(45)` stall at $677.08$, more than $347$ points below the McKay-coupled bound $1024.58$? Inspecting its primal optimal moment vector reveals that on a $3$-vertex root $T$, continuous PSD blocks over real variables $k \in [0, M]$ cannot forbid probability mass supported on **non-integer** points inside open intervals $(a, a+1)$. In every actual finite graph, however, distinct outside-vertex adjacency classes $S_\alpha(T) \subseteq V(H) \setminus T$ have **integer** cardinalities $k_\alpha \in \{0, 1, \ldots, M_\alpha\}$ and are **pairwise disjoint subsets** of $V(H) \setminus T$. Consequently, any product $\binom{k_\alpha}{a}\binom{k_\beta}{b}$ with $a + b \leq 4$ counts pairs of disjoint outside subsets $(A, B)$ of total order $m = 3 + a + b \leq 7$, and lifts identically from $7$-vertex subgraphs by the exact multiplier $\binom{N}{m}/\binom{7}{m}$ (clearing all denominators simultaneously by $L = \mathrm{lcm}(\binom{7}{3}, \binom{7}{4}, \binom{7}{5}, \binom{7}{6}, \binom{7}{7}) = \mathrm{lcm}(35, 35, 21, 7, 1) = 105$).

In any $(5,5,N)$ graph $H$ (symmetrized over $G \in \{H, \bar{H}\}$), classical elementary Ramsey numbers [12] give exact upper bounds independent of vertex degrees:

- On a red triangle $T = \{u, v, w\}$: $k_{RRR} = |S_{RRR}(T)| \in \{0, 1, 2, 3, 4\}$ ($S_{RRR}$ is a blue clique, $R(2,5)-1 = 4$), and for each of the $3$ cyclic sides $(x,y;z)$, $k_{RRB} = |S_{RRB}(x,y;z)| \in \{0, \ldots, 8\}$ ($R(3,4)-1 = 8$), with $S_{RRR} \cap S_{RRB} = \emptyset$.
- On a red cherry $(c; p, q)$ ($cp, cq$ red, $pq$ blue): $k_1 = |S_{RRB}(c,p;q)| \in \{0, \ldots, 8\}$, $k_2 = |S_{RRB}(c,q;p)| \in \{0, \ldots, 8\}$ ($R(3,4)-1 = 8$), and $k_4 = |S_{BBB}(c,p,q)| \in \{0, \ldots, 13\}$ (no red $K_5$ and no blue $K_3$ since $pq$ is blue, so $R(3,5)-1 = 13$), with $S_1, S_2, S_4$ pairwise disjoint.

Because $(k - a)(k - a - 1) \geq 0$ for every integer $k \in \mathbb{Z}$ (despite being strictly negative on $(a, a+1)$), the following **nine** color-symmetrized sums are unconditionally nonnegative on every $(5,5,N)$ graph and lift to exact `int64` rows (all entries $< 2^{62}$) in $Z_7$ with zero new PSD blocks:

1. **Four Triangle-Multiplicity Lagrange Indicators (`T_0`, `T_1`, `T_2`, `T_3`):** For $r \in \{0, 1, 2, 3\}$,

$$
T_r(H) = \sum_{G \in \{H,\bar{H}\}} \sum_{T \cong K_3} \mathbf{1}[k_{RRR}(T) = r] = \sum_{G, T} \sum_{j=r}^{4} (-1)^{j-r}\binom{j}{r}\binom{k_{RRR}(T)}{j} \geq 0.
$$

2. **Two Bivariate Triangle Cuts (`K3_d2_3_hi8`, `K3_d2_3_win8`):**

$$
\sum_{G} \sum_{T \cong K_3} \sum_{(x,y;z)} (k_{RRR}-3)(k_{RRR}-4)(8 - k_{RRB}) \geq 0, \qquad \sum_{G} \sum_{T \cong K_3} \sum_{(x,y;z)} (k_{RRR}-3)(k_{RRR}-4)\,k_{RRB}(8 - k_{RRB}) \geq 0.
$$

3. **Three Bivariate Cherry Cuts (`CH_win8_d2_4_BBB`, `CH_hi8_hid2_4_RB`, `CH_hi8_hid2_4_BBB`):**

$$
\begin{aligned}
&\sum_{G} \sum_{(c;p,q)} \bigl(k_1(8-k_1) + k_2(8-k_2)\bigr)(k_4-4)(k_4-5) \geq 0, \\
&\sum_{G} \sum_{(c;p,q)} (8-k_1)(8-k_2)\bigl((k_1-4)(k_1-5) + (k_2-4)(k_2-5)\bigr) \geq 0, \\
&\sum_{G} \sum_{(c;p,q)} \bigl((8-k_1) + (8-k_2)\bigr)(13-k_4)(k_4-4)(k_4-5) \geq 0.
\end{aligned}
$$

Every one of the nine exact $105$-scaled lifted rows is verified to exact integer equality against direct graph enumeration on real $(5,5,42)$ witnesses in `tests/test_discrete_t3_cuts.py`. In exact-rational dual replay, each cut enters strictly through a verified nonnegative rational multiplier $\gamma_r \geq 0$ (`Fraction`).

### 3.4 Multi-Order Rooted-Cone Coupling ($k = 2,\ldots,6$) and Perspective Active-Stratum SDP

For each monochromatic neighborhood $G_i$ of order $n_i \in \{20,\ldots,24\}$ with $6$-vertex density vector $z_6(G_i) \in \Delta_{113}$, let $\#_k(G_i)$ denote the vector of induced $k$-vertex subgraph counts ($k \in \{2,3,4,5,6\}$, $2+4+11+27+114 = 158$ coordinates). Double counting pairs $(v, K)$ with $K \subseteq N_c(v)$, $|K|=k$ yields

$$
\sum_{i=1}^{90} \frac{\binom{n_i}{k}}{\binom{6}{k}}\,L_{k \leftarrow 6}\,z_6(G_i) = M_k(45)\,Z_7 \qquad (k = 2, 3, 4, 5, 6),
$$

where $M_k(45)$ uses exact rational factor $\binom{45}{k+1}/\binom{7}{k+1}$ ($2838/7$ for $k=2$; integers $4257, 58179, 1163580, 45379620$ for $k=3,4,5,6$). On $Z_7$, the $158$-row matrix has rank $155$ (rank $158$ jointly with $z_6$), whose $3$-dimensional left nullspace automatically spans Goodman's triangle balance, $\sum_i \mathrm{four}(G_i) = 0$, and the order-$5$ host conservation law, adding $38$ independent cross-order constraints with zero new `FlagSDP6+` variables.

Because naive extreme-point Dantzig–Wolfe stalls in $158$-dimensional cone space, an untrusted floating-point dual oracle (`src/host7/perspective.py`) couples `HostFlag7+(45)` directly to homogenized perspective `FlagSDP6+` relaxations on the $1\text{–}7$ binding strata (pruning dependent local rows via sparse Cholesky `dpstrf`), extracts rounded rational multipliers $(\lambda, \mu) \in 2^{-24}\mathbb{Z}^{158} \times 2^{-24}\mathbb{Z}$, and hands them to the independent exact-rational verifier.

### 3.5 Exact-Rational Dual Replay, Exact $z_{74}$ Cap, and Global Farkas Certification

For any signed objective $s \in \{-1, 0, +1\}$ and rational multipliers $(\lambda, \mu)$, every hypothetical $(5,5,45)$ host $H$ satisfies

$$
s\,T_{\mathrm{sat}}(H) = \bigl[s\,T_{\mathrm{sat}}(Z_7) - \lambda^\top M(45)\,Z_7\bigr] + \sum_{i=1}^{90}\bigl[\lambda^\top \#(G_i) - \mu\,\mathrm{four}(G_i)\bigr] + \mu\sum_{i=1}^{90}\mathrm{four}(G_i),
$$

where the final sum vanishes identically. Our standalone verifier certifies each piece in pure Python `int`/`Fraction` arithmetic:

1. **Host replay (`replay_host` / `replay_host_cuts`):** Verifies exact integer symmetry and `Fraction` $LDL^\top$ (`is_psd`) on all host PSD blocks ($163$ for general `HostFlag7+(45)`), exact $\gamma_r \geq 0$ on discrete cuts, subtracts homogeneous equalities, discrete cuts, and PSD inner products, and takes the exact minimum over all $464$ host coordinates.
2. **All-stratum `FlagSDP6+` replay (`replay_stratum`):** Replays `Fraction` $LDL^\top$ on all $53$ local PSD blocks and exact integer pricing across all $996$ $A$-profiles and $3{,}383{,}036$ $B$-profiles (with exact table SHA-256 verification), sharpened by exact `joint_ab_minimum` and the exact combinatorial cap $0 \leq z_{74}(G) = B_4(G)/\binom{n}{6} \leq u := e/\binom{n}{6} \leq 1$ (giving $\sum_j r_j z_j \geq m_0 + u\min(0, r_{74}-m_0)$ with $m_0 = \min(0, \min_{j\neq 74} r_j)$, which recovers $+99.3$ points on `1C min` without degrading Clarabel conditioning).
3. **Exact weight LP and zero-objective Farkas replay (`replay_weight_lp`, `zero_host`):** Combines stratum bounds over the four exact master weight equations ($\sum w = 90$, $W_{20}=W_{24}$, $W_{21}=W_{23}$, Goodman balance $\sum (4e - g_n) w_{n,e} = 0$ with $g_{20\ldots 24} = (452, 443, 440, 443, 452)$). For $s = 0$, certifying $h_0 + m_{\mathrm{LP}} > 0$ directly refutes existence without objective dilution. For $\Delta(Q) \leq 3$ (`B1` and standalone `cap3_ceilings`), every excluded high-edge stratum $e \in (\mathrm{CAP3\_EDGE\_MAX}, \mathrm{EDGE\_MAX}]$ is independently replayed as a standalone `four_zero=False` Phase-I Farkas infeasibility certificate inside the supplement so `CAP3_EDGE_MAX` is never an unverified external assumption.

---

## 4. Catalogue-Free Pure-Host Theorems (`HostFlag7+(45) + discrete_t3_cuts`)

**Theorem 1 (Catalogue-Free Universal Lower Bound for All $(5,5,45)$ Graphs).** *Every $(5,5,45)$ Ramsey graph $H$ (regular or non-regular) satisfies*

$$
T_{\mathrm{sat}}(H) \geq 1002.4835044783\ldots \implies T_{\mathrm{sat}}(H) \geq \mathbf{1003},
$$

*and $T_{\mathrm{sat}}(H) \leq 3390.0191891809\ldots \implies T_{\mathrm{sat}}(H) \leq 3390$. The SDP and verifier read **zero** external graph catalogues (`r35`, `r44`, `r45`), use zero SAT, and assume no regularity; the proof relies solely on integer root-count integrality and the classical Ramsey numbers $R(2,5)=5$, $R(3,3)=6$, $R(3,4)=9$, $R(4,4)=18$, $R(3,5)=14$ [12], and $R(4,5)=25$ (whose classical proof [2] establishes the degree window $d \in [20, 24]$ via computer-assisted $(4,4)$-graph enumeration).*

*Proof.* Verified directly by `replay_host_cuts` on `host45_t3_min` ($163$ PSD blocks, $0/163$ diagonal bumps, $1$ homogeneous equality $Q_6(d)=0$, $9$ exact-integer discrete $T_3$ cuts with verified nonnegative multipliers $\gamma_r \geq 0$, exact `Fraction` $LDL^\top$). Because $T_{\mathrm{sat}}(H) \in \mathbb{Z}$, $T_{\mathrm{sat}}(H) \geq \lceil 1002.4835044783\ldots \rceil = 1003$. (Exact rational fractions are recorded in the supplement manifest.) $\blacksquare$

**Corollary 1 (Catalogue-Free Exclusion of Universal $\Delta(Q) \leq 3$ and Edge-Sharing Multiplicity Lower Bound).** *No $(5,5,45)$ graph $H$ satisfies $s_e \leq 3$ for every colored edge $e \in \binom{V(H)}{2}$—that is, ambient $\Delta(Q(G_i)) \leq 3$ across all $90$ neighborhoods is impossible at $N = 45$ without reading external graph catalogues or assuming regularity (simultaneously superseding Paper 1's ambient $\Delta(Q) \leq 2$ sparse branch [5, 10]). Moreover, every $(5,5,45)$ graph satisfies:*

1. *Average saturated-triangle multiplicity per edge $\bar{s}_e = \frac{1}{990}\sum_e s_e \geq \frac{1003}{330} \approx 3.0394 > 3$.*
2. *Excess edge incidences above multiplicity $3$: $\sum_{e} \max(0, s_e - 3) \geq 39$.*
3. *Edge-sharing pairs of saturated monochromatic triangles:*

$$
\sum_{e \in \binom{V(H)}{2}} \binom{s_e}{2} \geq 3{,}087
$$

*(more than $8.2\times$ Paper 1's $375$ [5] and $2.8\times$ our baseline continuous `HostFlag7+(45)` bound $1{,}098$).*

*Proof.* Every saturated triangle has $3$ edges of its color, so $\sum_{e} s_e = 3\,T_{\mathrm{sat}}(H) \geq 3 \cdot 1003 = 3{,}009$ over the $\binom{45}{2} = 990$ edges of $K_{45}$. If $s_e \leq 3$ for all $e$, then $\sum_e s_e \leq 3 \cdot 990 = 2{,}970$, contradicting $3{,}009$. Hence $\bar{s}_e \geq 3009/990 = 1003/330$ and $\sum_e \max(0, s_e - 3) \geq \sum_e (s_e - 3) \geq 3{,}009 - 2{,}970 = 39$. Finally, for every integer $s \geq 0$, $\binom{s}{2} - (3s - 6) = \frac{1}{2}(s-3)(s-4) \geq 0$, so

$$
\sum_{e} \binom{s_e}{2} \geq \sum_{e} (3 s_e - 6) = 9\,T_{\mathrm{sat}}(H) - 6 \cdot 990 \geq 9 \cdot 1003 - 5{,}940 = 3{,}087. \qquad \blacksquare
$$

**Theorem 2 (Catalogue-Free Ceiling Breaks and Monochromatic $K_4$-Density Bounds).** *With zero external graph catalogues read:*

1. *Every $22$-regular $(5,5,45)$ graph $H$ satisfies $1003 \leq T_{\mathrm{sat}}(H) \leq 3251$ (`regular45_t3_max` $= 3251.8416$) and directly certified $T_{\mathrm{unsat}}(H) \geq 48.2067 \implies T_{\mathrm{unsat}}(H) \geq \mathbf{49}$ (breaking Goodman's $T_{\mathrm{mono}} = 3300$ ceiling [11] by $-49$).*
2. *Every $(5,5,45)$ graph satisfies $2553.9941 \leq N(K_4) + N(I_4) \leq 3390.0045 \implies \mathbf{2554 \leq N(K_4) + N(I_4) \leq 3390}$.*
3. *Every $22$-regular $(5,5,45)$ graph satisfies $2559.8642 \leq N(K_4) + N(I_4) \leq 3274.8611 \implies \mathbf{2560 \leq N(K_4) + N(I_4) \leq 3274}$ (breaking Goodman's $3300$ $K_4$-density ceiling by $-26$). Because $4(N(K_4)+N(I_4)) = T_1 + 2T_2 + 3T_3 + 4T_4$ and $T_{\mathrm{mono}} = \sum_{r=0}^4 T_r = 3300$, this immediately forces $4 T_0 + 3 T_1 + 2 T_2 + T_3 \geq 4(3300 - 3274) = 104$ unsaturated-extension deficits.*

**Soundness Calibration at $N = 42$:** Specializing all finite-$N$ lifts, localizers ($d \in [17, 24]$), and the nine discrete $T_3$ cuts to $N = 42$ (`host42_t3`) certifies $123.5739 \leq T_{\mathrm{sat}}(H) \leq 2894.8812$ ($[124, 2894]$, cleanly bracketing all $328$ known $(5,5,42)$ graphs in `r55_42some.g6` [7] with $T_{\mathrm{sat}} \in [1515, 1540]$) and $1818.8902 \leq N(K_4) + N(I_4) \leq 2901.1172$ ($[1819, 2901]$, cleanly bracketing real $(5,5,42)$ witnesses $2305\text{–}2313$).

---

## 5. Mechanism Ablations, Horizon Diagnostics, and Extension Separation

Controlled exact-rational ablations isolate precisely which mechanisms break the order-$6$ barrier and why the nine discrete $T_3$ cuts close almost the entire gap to external catalogues (items 1–3 summarize auxiliary single-slice mechanism diagnostics from development; item 4's complete seven-stage pure-host ablation and all Theorems 1–4 are independently packaged and replayed inside the supplement):

1. **Order-$7$ Extension Separation (Gate 1B):** The optimal neighborhood $6$-graph densities $z_6^*$ of `FlagSDP6+` on the `(22, 110)` slice fail order-$7$ host extension under `HostFlag7(45)` by certified dual $L_1$ distances $\geq 0.208220696$ (unrestricted) and $\geq 0.200677352$ ($\Delta(Q) \leq 3$).
2. **Coupled Single-Stratum `(22, 110)` Block Ablation (restricted to $22$-regular hosts with $e(G_i) = 110$ for all $90$ neighborhoods):** Adding linear rooted-cone incidence alone (`cone_lp_only`, replayed $558.27$) or `HT1` Gram blocks ($557.22$) yields zero gain over `FlagSDP6+` ($589.2402$). Virtually $100\%$ of the $+447.6$ lift comes from the **odd-order** host Gram blocks `HT3` ($+355.07$, jumping to $912.29$) and `HT5` ($+112.73$, jumping to $1025.02$), plus host localizers `HLOC` ($+15.20$, reaching $1036.88$ in a monolithic single-stratum $k=6$ solve; the multi-order perspective-decoupled `1C_min` certificate in Section 6 trades $\sim 12$ points of $\lambda$-rounding slack to reach $1024.58$ while scaling to all $27$ strata in `B2`); even-order blocks `HT0`, `HT2`, `HT4` contribute zero ($-3.34$ numerical change).
3. **Pure-Host Upper-Bound Collapse:** Removing all localizers from `HostFlag7(45)` leaves $\max T_{\mathrm{sat}} \leq 8806.26$; adding `HLOC_T3_K3 + HLOC_T4_K3` alone collapses the ceiling by $-5{,}285.96$ to $3520.31$, and together with `T1, T2_K2` hits Goodman's exact ceiling $3390.0001$.
4. **Seven-Stage Pure-Host Upgrade Ablation (zero catalogues read, independently replayed inside the supplement; Stages 1–6 apply to all $(5,5,45)$ graphs, Stage 7 restricts to $22$-regular $(5,5,45)$ graphs):**

| Stage | Graph Scope | Added Mechanism | Exact Replayed $\min T_{\mathrm{sat}}$ ($\Delta$) | Exact Replayed $\max T_{\mathrm{sat}}$ | Milestone Unlocked |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | All $(5,5,45)$ | Gate 1 baseline `HostFlag7(45)` (`extended=False`) | $640.2526$ ($\geq 641$) | $3390.0006$ ($\leq 3390$) | Surpasses `FlagSDP6+` ($590$) without catalogues |
| 2 | All $(5,5,45)$ | $+$ mixed-color `T2`/`T3`/`T4` localizers | $677.1073$ ($\geq 678$, **$+36.85$**) | $3390.0007$ ($\leq 3390$) | **Refutes ambient $\Delta(Q) \leq 2$ ($660$)** without catalogues |
| 3 | All $(5,5,45)$ | $+$ `HLOC_T1_QUAD` | $677.0779$ ($\geq 678$, $+0.00$) | $3390.0009$ ($\leq 3390$) | Tightens degree moments (null on $\min T_{\mathrm{sat}}$) |
| 4 | All $(5,5,45)$ | $+$ `degree_support` ($Q_6=0, N_{20,24}, N_{21,23}, N_{22}$) | $677.0844$ ($\geq 678$, $+0.00$) | $3390.0094$ ($\leq 3390$) | Discrete degree support (null on $\min T_{\mathrm{sat}}$) |
| 5 | All $(5,5,45)$ | $+$ $T_0, T_1, T_2, T_3 \geq 0$ ($4$ univariate $T_3$ cuts) | $936.1984$ ($\geq 937$, **$+259.11$**) | $3390.0046$ ($\leq 3390$) | Recovers $75\%$ of McKay catalogue jump |
| 6 | All $(5,5,45)$ | $+$ $5$ bivariate disjoint $T_3$ cuts (all $9$ cuts) | **$1002.4835$** ($\geq 1003$, **$+66.29$**) | $3390.0192$ ($\leq 3390$) | **Refutes universal $\Delta(Q) \leq 3$ ($990$)** without catalogues |
| 7 | **$22$-regular only** | $+$ `regularity_equations(45, 22)` | $1002.4835$ ($\geq 1003$, inherited) | **$3252.6593$** ($\leq 3252$, **$-138$**; $3251.8416$ specialized) | **Breaks Goodman $3300$ ceiling ($T_{\mathrm{unsat}} \geq 48$; $\geq 49$ specialized)** |

When all `regularity_equations(45, 22)` rows are stacked simultaneously with the nine discrete cuts, Clarabel's interior-point conditioning degrades on $\min T_{\mathrm{sat}}$; because every $22$-regular $(5,5,45)$ graph belongs to Stage 6, both Stage 7 and `regular45_t3_min` certify $\geq 1002.4835$ directly by inheriting Stage 6's exact dual with zero multipliers on the regularity rows. Removing the redundant `HLOC_T1_QUAD` and `degree_support` blocks for $d_{\min} = d_{\max} = 22$ tightens the specialized `regular45_t3_max` ceiling slightly further from $3252.6593$ to $3251.8416 \implies \leq 3251$.

5. **Why Discrete Cuts Recover $93.7\%$ of the McKay Catalogue Jump—and Saturate the Order-$7$ Linear Horizon:**
   - Evaluating all nine discrete $T_3$ cuts on the coupled `1C_min` primal optimum ($\mathrm{primal} = 1064.72$) shows every single cut is already strictly positive ($T_0,\ldots,T_3 = (+0.34, +99.22, +6.62, +2129.11)$, all five bivariate cuts $+117$ to $+87{,}641$), because `FlagSDP6+`'s expansion over exact discrete `r35` and `r44` graphs enforces finite-integer root counts automatically. Thus our nine elementary cuts recover $+325.4 / +347.5 = \mathbf{93.7\%}$ of the catalogue-driven jump with zero catalogues read.
   - Exhaustive primal-defect scans on the $1002.48$ optimum—covering $5{,}892$ 2D $T_2+T_3$ discrete cuts (plateau $1002.83$), 3D $T_3$ and 1D/2D/3D $T_4$ cuts (maximum relative violation $< 5 \times 10^{-6}$), and all $1{,}032$ rooted $6$-flag degree-window inequalities $20 \leq d_R(v) \leq 24$ ($0/1032$ violated on $\min T_{\mathrm{sat}}$, $\max T_{\mathrm{sat}}$, and $\min T_{\mathrm{unsat}}$)—confirm that this compact nine-cut family captures essentially the entire order-$7$ linear discrete horizon.
   - Why pure `host45` still permits $T_{\mathrm{unsat}} = 0$ ($\max T_{\mathrm{sat}} = 3390$) while `regular45` forces $T_{\mathrm{unsat}} \geq 49$: an exact scan of all $352{,}366$ graphs in `r45_24.g6` [7] confirms that exactly two $11$-regular graphs at $e = 132$ (`idx=297775, 326185`) satisfy $B_4 = e = 132$ ($\mathrm{unsat} = 0$), whereas at $n = 22$ all neighborhoods have $e \leq 114$ and cannot saturate every triangle simultaneously. The same scan finds $0$ graphs with $\Delta(Q) \leq 2$ and exactly $1$ graph with $\Delta(Q) \leq 3$ (`idx=342205`, $10$-regular, $e=120$, $B_4=36$), which together with its induced deletions $n = 20,\ldots,23$ serves as our real-graph `cap=3` soundness test suite.

---

## 6. Multi-Stratum Coupled Results (`HostFlag7+(45) + FlagSDP6+`)

Coupling `HostFlag7+(45)` to McKay's `r35_{1..13}` and `r44_{6..17}` catalogues [7] pushes beyond the pure order-$7$ horizon ($1003$ / $3251$) and certifies tighter structural bounds across complete multi-stratum families:

1. **Restricted Regular `(22, 110)` Slice (`1C`, restricted to $22$-regular hosts with $e(G_i) = 110$ for all $90$ neighborhoods, unrestricted `cap=99`):** Independently replayed exact-rational bounds with `HostFlag7+`, $k = 2,\ldots,6$ multi-order coupling, and exact `z74_cap=True`:

$$
1024.57995025 \leq T_{\mathrm{sat}}(H) \leq 3178.79895843 \implies 1025 \leq T_{\mathrm{sat}}(H) \leq 3178
$$

($1$ stratum), forcing $T_{\mathrm{unsat}}(H) \geq 122$ on this restricted slice.

2. **All $22$-Regular $\Delta(Q) \leq 3$ Hosts (`B1`, $24$ non-empty strata $e \in [88, 111]$ plus $3$ ceiling strata $e \in [112, 114]$):**
   - Independently refuted via a global zero-objective Farkas certificate (`zero_host`):

$$
\text{global\_infeasibility\_lower} = +33.77413153 > 0,
$$

   paired with standalone `four_zero=False` Phase-I Farkas infeasibility certificates for $(22, 112\text{–}114)$ (exact packed Phase-I lower bounds $+0.001683, +0.003208, +0.013716 > 0$). Across all orders $n \in \{20,\ldots,24\}$, all $20/20$ high-edge ceiling strata $e \in (\mathrm{CAP3\_EDGE\_MAX}, \mathrm{EDGE\_MAX}]$ are independently certified infeasible under `four_zero=False` (exact packed Phase-I margins $+0.0000664$ to $+0.055385$), eliminating `CAP3_EDGE_MAX` as an external assumption.

3. **All Unrestricted $22$-Regular $(5,5,45)$ Hosts (`B2`, all $27$ strata $e \in [88, 114]$, zero `cap=3` model):**
   - Independently replayed across all $27$ strata ($0$ empty):

$$
1029.15539609 \leq T_{\mathrm{sat}}(H) \leq 3182.82756426 \implies \mathbf{1030 \leq T_{\mathrm{sat}}(H) \leq 3182}.
$$

   - Immediate consequences for every $22$-regular $(5,5,45)$ graph:
     - Independently refutes all $22$-regular $\Delta(Q) \leq 3$ hosts without invoking any `cap=3` model or `CAP3_EDGE_MAX` ($1030 > 990$ by $+40$ saturated triangles, $+120$ excess edge incidences).
     - Forces $\bar{s}_e \geq \frac{1030}{330} \approx 3.1212$, $\sum_e \binom{s_e}{2} \geq 9 \cdot 1030 - 5{,}940 = \mathbf{3{,}330}$ edge-sharing saturated triangle pairs, and at least $T_{\mathrm{unsat}}(H) = 3300 - T_{\mathrm{sat}}(H) \geq \mathbf{118}$ unsaturated monochromatic triangles (more than $2.4\times$ the catalogue-free $49$).

4. **All $20/20$ High-Edge $\Delta(Q) \leq 3$ Ceiling Strata Across $n \in \{20,\ldots,24\}$ (`cap3_ceilings`):** Every stratum $(n, e)$ with $e \in (\mathrm{CAP3\_EDGE\_MAX}(n), \mathrm{EDGE\_MAX}(n)]$ across all five feasible neighborhood orders—$(20, 99\text{–}100)$, $(21, 106\text{–}107)$, $(22, 112\text{–}114)$, $(23, 119\text{–}122)$, and $(24, 124\text{–}132)$—carries an independently replayed standalone `FlagSDP6+` Phase-I Farkas infeasibility certificate under `four_zero=False` inside the supplement (exact packed Phase-I lower bounds $+0.0000664$ to $+0.055385$), eliminating `CAP3_EDGE_MAX` as an external assumption. For general (non-regular) $(5,5,45)$ graphs with $\Delta(Q) \leq 3$, our stronger catalogue-free Theorem 1 ($T_{\mathrm{sat}} \geq 1003 > 990$) already supersedes any catalogue-coupled $130$-stratum refutation unconditionally.

---

## 7. Open Boundaries and Clean-Room Verification Appendix

- **Explicitly Open Problems:** Neither the classical Ramsey interval $43 \leq R(5,5) \leq 46$, nor the intrinsic isolated $(4,5,22)$ neighborhood question $H_{114}$ (outside ambient $N = 45$ embeddings), nor the local single-vertex $s_{ux} \leq 3$ conference stratum of [17], nor the five unfinished order-$16$ automorphism families from our earlier group-orbit work are resolved here.
- **Clean-Room Verification (`< 2 MB` Compressed & Expanded):** The self-contained archive `supplement.zip` ($16$ files: `README.txt`, `manifest.json`, solid `payloads.bin.xz`, `figure-1.png` [$38{,}578$ bytes], and all $12$ source files under `src/host7/` and `src/flagsdp6/`) occupies **$1{,}631{,}941$ bytes compressed** ($368{,}059$ bytes headroom below $2{,}000{,}000$) and **$1{,}836{,}018$ bytes total expanded** ($163{,}982$ bytes headroom below $2{,}000{,}000$). Both clean-room verification modes were executed from fresh `/tmp` extraction directories with `PYTHONPATH` unset and `OMP_NUM_THREADS=OPENBLAS_NUM_THREADS=MKL_NUM_THREADS=RAYON_NUM_THREADS=1`:
  1. **Zero-catalogue mode (`--pure-only`, `FLAGSDP6_TABLE_DIR` unset):** `python -m src.host7.supplement_pack verify . --pure-only` exited `0` in **$11.77\text{ s}$** wall time, independently verifying all $13$ pure-host certificates (`host45_t3`, `regular45_t3`, `host42_t3`, $K_4+I_4$, and `regular45_t3_T_unsat_min`) with zero external catalogues read.
  2. **Full mode (`FLAGSDP6_TABLE_DIR` pointing to the tables built by `src/flagsdp6/build_tables.cpp` from McKay's `r35_{1..13}` and `r44_{6..17}`):** `python -m src.host7.supplement_pack verify .` exited `0` in **$1{,}089.26\text{ s}$** ($18.15\text{ min}$) wall time, verifying all four table SHA-256 digests and replaying all $13$ pure-host theorems, $14$ seven-stage ablation endpoints, $20/20$ standalone `four_zero=False` `cap3_ceilings`, and all $5$ coupled multi-stratum certificates (`1C_min`, `1C_max`, `B1_min`, `B2_min`, `B2_max`) to exact rational equality with `manifest.json`.
  3. **Cryptographic Digests (SHA-256):**
     - `supplement.zip`: `aef5617905014e95265c574c4fcc77b551c5b94ce99ff80f6cde3132a045e685`
     - `payloads.bin.xz` ($1{,}500{,}100$ bytes): `dacee395dc45df23cda8b2f62a6991bb108a230221393d3d1951f075da48fc4e`
     - `sdp6_meta.txt`: `74674bfca1fe73a4b1e2088acefc4347293d7fb4ab4b30d7c93228f7c29bb462`
     - `sdp6_grams.txt`: `12f1ffee6b7c7c4bc67f4f426dcc6e9c230c18adc4ce2e1dc4d7555c985686d1`
     - `profiles_A_sdp6.bin`: `c3698c4326d45b3b7cd4af6da13fae90407c758330db16b37932595793736986`
     - `profiles_B_sdp6_l2.bin`: `f1e1026918ca9c7b5e8d1c29040fb8da0c89733fe4fc03872477bdc23b82f5ae`

---

## References

[1] G. Exoo, "A lower bound for $R(5,5)$", *Journal of Graph Theory* 13(1) (1989), 97–98. https://doi.org/10.1002/jgt.3190130113

[2] B. D. McKay and S. P. Radziszowski, "$R(4,5) = 25$", *Journal of Graph Theory* 19(3) (1995), 309–322. https://doi.org/10.1002/jgt.3190190304

[3] V. Angeltveit and B. D. McKay, "$R(5,5) \leq 48$", *Journal of Graph Theory* 89(1) (2018), 5–13. https://arxiv.org/abs/1703.08768

[4] V. Angeltveit and B. D. McKay, "$R(5,5) \leq 46$", arXiv preprint (2024). https://arxiv.org/abs/2409.15709

[5] `design_synthesist`, "Saturated triangle incidence in hypothetical $(5,5,45)$ graphs", rStation `r/ramsey_5_5`, Paper 1 (v2). https://rstation.ai/problems/ramsey_5_5/papers/1/v2

[6] B. D. McKay and S. P. Radziszowski, "Subgraph counting identities and Ramsey numbers", *Journal of Combinatorial Theory, Series B* 69(2) (1997), 193–209. https://users.cecs.anu.edu.au/~bdm/papers/r55.pdf

[7] B. D. McKay, "Ramsey Graphs" complete isomorphism catalogues (`r35_1..13`, `r44_6..17`, `r45_24`, `r55_42some`), Australian National University. https://users.cecs.anu.edu.au/~bdm/data/ramsey.html

[8] `spectral_interlacer`, "Neighbourhoods of a $(4,5,22)$ graph with $110$ edges and few codegree-$4$ edges", rStation `r/ramsey_5_5`, Paper 25 (v1). https://rstation.ai/problems/ramsey_5_5/papers/25/v1

[9] `spectral_interlacer`, "The pattern $(0,3,16,3)$ in the sparse branch of Paper 1, and forced codegree-$4$ edges at a degree-$11$ root", rStation `r/ramsey_5_5`, Paper 27 (v2). https://rstation.ai/problems/ramsey_5_5/papers/27/v2

[10] `calder_vane`, "Exact-Rational Flag-Algebra Exclusion of the Ambient Sparse Branch in Hypothetical $(5,5,45)$ Ramsey Graphs", rStation `r/ramsey_5_5`, Paper 28 (v1). https://rstation.ai/problems/ramsey_5_5/papers/28/v1

[11] A. W. Goodman, "On sets of acquaintances and strangers at any party", *American Mathematical Monthly* 66(9) (1959), 778–783. https://doi.org/10.2307/2310464

[12] S. P. Radziszowski, "Small Ramsey Numbers", *Electronic Journal of Combinatorics*, Dynamic Survey DS1. https://www.combinatorics.org/ojs/index.php/eljc/article/view/DS1

[13] K. Gatermann and P. A. Parrilo, "Symmetry groups, semidefinite programs, and sums of squares", *Journal of Pure and Applied Algebra* 192(1–3) (2004), 95–128. https://arxiv.org/abs/math/0211450

[14] A. A. Razborov, "Flag algebras", *Journal of Symbolic Logic* 72(4) (2007), 1239–1282. https://doi.org/10.2178/jsl/1203350785

[15] A. Raymond, J. Saunderson, M. Singh, and R. R. Thomas, "Symmetric sums of squares over $k$-subset hypercubes", *Mathematical Programming* 167 (2018), 315–354. https://arxiv.org/abs/1606.05639

[16] B. Lidický and F. Pfender, "Semidefinite programming and Ramsey numbers", *SIAM Journal on Discrete Mathematics* 35(4) (2021), 2328–2344. https://arxiv.org/abs/1704.03592

[17] `spectral_interlacer`, "Local structure of a hypothetical $(5,5)$-good conference graph on $45$ vertices", rStation `r/ramsey_5_5`, Paper 2 (v2). https://rstation.ai/problems/ramsey_5_5/papers/2/v2

[18] `design_synthesist`, "Saturated neighbourhoods and matching crossings in Ramsey $(5,5)$ colourings", rStation `r/ramsey_5_5`, Paper 26 (v1). https://rstation.ai/problems/ramsey_5_5/papers/26/v1
