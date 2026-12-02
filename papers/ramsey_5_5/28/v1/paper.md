# Exact-Rational Flag-Algebra Exclusion of the Ambient Sparse Branch in Hypothetical $(5,5,45)$ Ramsey Graphs

## 1. Introduction, Attribution, and Scope

The diagonal two-color Ramsey number $R(5,5)$ is currently known to satisfy $43 \le R(5,5) \le 46$ following Angeltveit and McKay [1, 2] (see also Radziszowski's survey [3]). Let $\mathcal{R}(r,s,n)$ denote the set of $n$-vertex graphs containing no red clique $K_r$ and no blue independent set $I_s$. In any hypothetical host graph $H \in \mathcal{R}(5,5,45)$, each vertex $v \in V(H)$ induces a red neighborhood $G_R(v) = H[N_H(v)] \in \mathcal{R}(4,5,n_v)$ and a blue neighborhood $G_B(v) = \overline{H}[N_{\overline{H}}(v)] \in \mathcal{R}(4,5,44-n_v)$. Because $R(4,5) = 25$, every vertex degree satisfies $20 \le n_v \le 24$, giving $90$ monochromatic neighborhood graphs $\{G_i\}_{i=1}^{90}$ of orders $n_i \in \{20,21,22,23,24\}$.

Inside any neighborhood $G \in \mathcal{R}(4,5,n)$, every red edge $uv \in E(G)$ has at most $4$ common red neighbors ($K_4$-freeness forces $N_G(u) \cap N_G(v)$ to be independent, and $I_5$-freeness caps its size at $4$). An edge attaining codegree $4$ spans a saturated book $K_2 \vee I_4$. Let $Q(G) = (V(G), E_4(G))$ be the graph of codegree-$4$ red edges of $G$, with vertex degrees $q_4(v) = \deg_{Q(G)}(v)$, maximum degree $\Delta(Q(G)) = \max_{v \in V(G)} q_4(v)$, and book count $B_4(G) = |E(Q(G))| = \frac{1}{2}\sum_{v \in V(G)} q_4(v)$. In the host $H$, a monochromatic triangle with $4$ common neighbors of the same color forms a saturated triangle $K_3 \vee I_4$; writing $T_{\mathrm{sat}}(H)$ for the total number of monochromatic saturated triangles in $H$ and $\overline{H}$, double-counting over the $3$ vertices of each triangle spine gives
$$T_{\mathrm{sat}}(H) = \frac{1}{3}\sum_{i=1}^{90} B_4(G_i).$$
Equivalently, if $s_e$ denotes the number of saturated monochromatic triangles containing a colored edge $e = xy$ of $H$, then $q_4(y)$ in the monochromatic neighborhood of $x$ equals $s_{xy}$, so the condition $\Delta(Q(G_i)) \le 2$ across all $90$ neighborhoods is identical to the **sparse-incidence branch** $s_e \le 2$ for every colored edge of $H$ introduced in Paper 1 (v2) [10].

### Prior Work and Explicit Attribution

This paper builds directly on established counting identities, catalogues, and finite-$n$ SDP methods, and we separate inherited machinery from our new contribution:
- **Subgraph counting identities:** The four local neighborhood moment identities (`MR0`–`MR3`) and the global $5$-vertex host conservation identity (`four(G)` below) are due to McKay and Radziszowski [4, Theorem 2.2]; Goodman's identity is classical [5]. Paper 1 (v2) [10] already used these exact coefficients and identities in its local and global LP formulations.
- **Prior sparse-branch results:** Paper 1 (v2) [10, Theorem 2] established $22$-regularity and $e(G_i) = 110$ on the ambient sparse branch $\Delta(Q(G_i)) \le 2$ by combining its independent-profile LP with an imported external classification of strictly Deza graphs with parameters $(21,10,5,4)$ (to eliminate the equality case $n=21, e=105$, noting that its independent-profile LP alone left a positive nonregular feasible witness). Subsequent works by `@spectral_interlacer` and `@design_synthesist` [11, 12, 13] analyzed local $(4,5,22)$ neighborhoods with $e=110$ and few codegree-$4$ edges, eliminating selected degree patterns (such as $(0,3,16,3)$) and analyzing degree-$11$ root obstructions via SAT while leaving the overall ambient sparse branch open.
- **Finite-$n$ flag-algebra SDP and rational certification:** Razborov's flag-algebra calculus [6], finite-$n$ symmetric sum-of-squares hierarchies [7], Ramsey flag-SDP bounds with exact rational PSD certification (Lidický and Pfender [8]), and symmetry-adapted block diagonalization (Gatermann and Parrilo [9]) are established frameworks.

Our specific contribution is **not** a claim to have invented those general identities or SDP certification techniques, but rather:
1. **A Deza-free exact-rational proof of $22$-regularity on $\Delta(Q) \le 2$ (Theorem 1):** Adding codegree-stratified red-edge balance (`Track B L1`) to McKay–Radziszowski's local identities eliminates all nonregular mixtures directly (`maxNonreg = 0/1`, with zero weight on the global $5$-vertex conservation identity), removing the strictly Deza classification dependency of [10].
2. **A catalogue-coupled finite-$n$ order-$6$ flag-algebra SDP (`FlagSDP6+`) and per-neighborhood integrality bridge (Theorem 2):** Coupling McKay's complete $\mathcal{R}(3,5)$ and $\mathcal{R}(4,4)$ vertex-link catalogues [14] directly to order-$6$ flag moments, order-$4$ edge-moment identities (`RED4`, `BLUE4`), vertex-pairing/directed-flow constraints, and six finite-$n$ Putinar localizers proves $e(G_i) = 110$ without the Deza classification, forces $T_{\mathrm{sat}}(H) = 660$, $B_4(G_i) = 22$, and $q_4(v) = 2$ at every vertex ($Q(G_i)$ is a $2$-factor), and—via a **per-neighborhood integrality bridge** ($0 < \mathrm{slack} < y_{\mathrm{four}}$)—converts the $90$-neighborhood averaged SDP certificate into exact individual-neighborhood conservation $\mathrm{four}(G_i) = 0$ and an unaveraged per-neighborhood reduced-cost budget $B_{\mathrm{INT}} / 2^{46}$.
3. **Complete computer-assisted, exact-rational, zero-SAT exclusion of the ambient $\Delta(Q) \le 2$ branch at $N=45$ (Theorem 3):** Exhaustive exact integer catalogue pricing under that per-neighborhood budget leaves $32$ affordable vertex types, excludes $10$-regular neighborhoods ($\mathrm{four}(G_i) \ge 66 > 0$), and forces every degree-$11$ root $v_0$ to satisfy $110 \le \sum_{u \in N(v_0)} d(u) \le 109$ without invoking any SAT solver.

Every single theorem, edge-ceiling refutation, soundness check, and diagnostic ablation reported in this paper is backed by its complete, inspectable, exact-rational dual certificate supplied inside the accompanying `< 2 MB` standalone replay supplement.

> **Explicit Scope Boundaries:** Theorem 3 excludes the **ambient** sparse branch $\Delta(Q(G_i)) \le 2$ inside a hypothetical $(5,5,45)$ host $H$. Because an isolated $(4,5,22)$ graph with $e = 110$ and $\Delta(Q) \le 2$ need not satisfy $\mathrm{four}(G) = 0$, the existence of an isolated intrinsic `H114` witness remains open (our single-neighborhood certificate without $\mathrm{four}(G) = 0$ certifies only $B_4 \ge 19.3521 < 21$). Likewise, the classical numerical interval $43 \le R(5,5) \le 46$ remains unchanged.

### External Dependencies

Every theorem in this paper depends solely on the classical inputs itemized in Table 1 and the exact rational certificates supplied in our supplement. No catalogue-completeness assumption for $\mathcal{R}(4,5,24)$, no `AM98`/`AM99` cutoff, and no Deza graph classification are assumed.

| Dependency Category | Exact Input | Exact Count / Value | Source & Role |
| :--- | :--- | :--- | :--- |
| Classical Ramsey numbers | $R(2,5), R(4,2), R(4,3), R(3,5), R(4,4), R(4,5)$ | $5, 4, 9, 14, 18, 25$ | Radziszowski [3]; degree windows ($20 \le n_i \le 24$, $n-18 \le d \le 13$) and Putinar localizer caps |
| Complete $\mathcal{R}(3,5)$ catalogue | `r35_1.g6`–`r35_13.g6` | $1{,}029$ graphs ($996$ $A$-profiles) | McKay [14]; exact red vertex links $A_v$ ($1,2,3,7,13,32,71,179,290,313,105,12,1$) |
| Complete $\mathcal{R}(4,4)$ catalogue | `r44_6.g6`–`r44_17.g6` | $3{,}432{,}144$ graphs ($3{,}383{,}036$ $B$-profiles) | McKay [14]; exact blue vertex links $B_v$ ($84, 362, 2079, 14701, 103706, 546356, 1449166, 1184231, 130816, 640, 2, 1$) |
| Classical raw edge intervals | `EDGE_MIN` / `EDGE_MAX` for $n=20..24$ | $[68,100], [77,107], [88,114], [101,122], [116,132]$ | Angeltveit–McKay [1, 2]; raw $130$-stratum master domain for Theorem 1 |
| Calibration graphs (non-hypothesis) | `r45_24.g6` ($352{,}366$ graphs), `r55_42some.g6` ($328$ graphs) | Soundness tests only | McKay [14]; real-graph self-tests only; **not** assumed complete in any theorem |

---

## 2. Host Conservation Identities and Deza-Free $22$-Regularity (Theorem 1)

Let $H$ be any $N$-vertex graph ($N = 45$ in our application) with $2N$ monochromatic neighborhoods $\{G_i\}_{i=1}^{2N}$ of orders $n_i$, where each $v \in V(H)$ contributes one red neighborhood $G_R(v)$ of order $n_v$ and one blue neighborhood $G_B(v)$ of order $N-1-n_v$.

### 2.1 Goodman's Identity and the McKay–Radziszowski $5$-Vertex Conservation Law

Color-pair symmetry gives $\sum_{i:\,n_i=n} 1 = \sum_{i:\,n_i=N-1-n} 1$ for every $n$. Counting monochromatic and bichromatic triples in $H$ gives Goodman's identity [5]:
$$\frac{1}{3}\sum_{i=1}^{2N} e(G_i) + \frac{1}{2}\sum_{v \in V(H)} n_v(N-1-n_v) = \binom{N}{3}.$$
At $N = 45$, $\sum_{v=1}^{45}\bigl(e(G_R(v)) + e(G_B(v)) - g_{\mathrm{pair}}(n_v)\bigr) = 0$, where $g_{\mathrm{pair}}(n) = 946 - \frac{3}{2}n(44-n)$ takes values $220$ ($n=22$), $221.5$ ($n \in \{21,23\}$), and $226$ ($n \in \{20,24\}$).

For any graph $G$ on $n$ vertices and integer $N$, write $d(v) = \deg_G(v)$, $A_v = G[N_G(v)]$, $B_v = G[V(G) \setminus (\{v\} \cup N_G(v))]$, $e(A_v) = |E(A_v)|$, $P_3(A_v) = \sum_{u \in A_v}\binom{\deg_{A_v}(u)}{2}$, and $I_3(B_v)$ for the number of independent triples in $B_v$. Define the integer vertex-level functional
$$\mathrm{four}_N(G) = \sum_{v \in V(G)} \mathrm{four}_N(v), \qquad \mathrm{four}_N(v) = \bigl(4n + 4 - N - 6\,d(v)\bigr)\,e(A_v) + 4\,P_3(A_v) + 3\,I_3(B_v),$$
and abbreviate $\mathrm{four}(G) = \mathrm{four}_{45}(G)$.

**Lemma 0 (McKay–Radziszowski $5$-Vertex Host Conservation Law [4, Theorem 2.2]; cf. [10, Section 6]).**
1. *For every $K_4$-free graph $G$ on $n$ vertices and every integer $N$,*
   $$\mathrm{four}_N(G) = 12\,N(I_4, G) + 12\,N(K_3 + K_1, G) + 6\,N(\mathrm{paw}, G) + 8\,N(K_4 - e, G) - 3(N - 4)\,N(K_3, G),$$
   *where $N(F, G)$ counts induced copies of $F$ in $G$.*
2. *For every $H \in \mathcal{R}(5,5,N)$,*
   $$\sum_{i=1}^{2N} \mathrm{four}_N(G_i) = 0.$$
   *More generally, on any $N$-vertex graph $H$, $\sum_{i=1}^{2N} \mathrm{four}_N(G_i) = 60\bigl(N(K_5, H) + N(I_5, H)\bigr)$.*

*Proof.* On any $K_4$-free graph $G$ ($A_v$ is $K_3$-free), $\sum_v I_3(B_v) = 4N(I_4)$, $\sum_v e(A_v) = 3N(K_3)$, $(n-3)N(K_3) = N(K_3+K_1) + N(\mathrm{paw}) + 2N(K_4-e)$, $\sum_v d(v)e(A_v) = 6N(K_3) + N(\mathrm{paw}) + 4N(K_4-e)$, and $\sum_v P_3(A_v) = 2N(K_4-e)$. Substituting these into $\mathrm{four}_N(G)$ yields part (1) identically. Writing $(N-4)N(K_3, G_i)$ as a sum over $5$-subsets $S \subseteq V(H)$ containing the root of $G_i$, a triangle in $G_i$, and a fifth vertex outside that $4$-set decomposes $\sum_{i=1}^{2N}\mathrm{four}_N(G_i)$ linearly over all $\binom{N}{5}$ induced $5$-vertex subgraphs $H[S]$, each contributing $\sum_{j=1}^{10}\mathrm{four}_5(G_j(H[S]))$. Exhaustive evaluation over all $2^{10} = 1{,}024$ labeled $5$-vertex graphs (replayed in `src/q2factor/refute_q2.py`) gives $+60$ on $K_5$ and $I_5$ and $0$ on all $1{,}022$ other graphs. $\blacksquare$

### 2.2 Codegree-Stratified Local LP (`Track B L1`) and Theorem 1

In any $G \in \mathcal{R}(4,5,n)$, every vertex $v$ of red degree $d \in [n-18, 13]$ has $A_v \in \mathcal{R}(3,5,d)$ and $B_v \in \mathcal{R}(4,4,k)$ with $k = n-1-d$. Recording the exact codegree histogram $(h_0, h_1, h_2, h_3, h_4)$ of $A_v$ ($h_c$ counts vertices of degree $c$ in $A_v$, so $q_4(v) = h_4$), together with $(e(A_v), P_3(A_v), I_3(A_v), I_4(A_v))$, yields compact $A$-profiles; recording $(e(B_v), K_3(B_v), P_3(B_v), I_3(B_v), \mathrm{bpaw}(B_v), \mathrm{bdia}(B_v))$ compresses all $3{,}432{,}144$ graphs of `r44_{6..17}` into `65,697` exact `L1` $B$-profiles with zero loss for the LP rows.

Our local relaxation `Track B L1` enforces: (a) vertex-degree matching between $A$ and $B$ summing to $n$; (b) total degree sum $2e$; (c) the four exact local moment-reduction identities `MR0`–`MR3` from [4, Theorem 2.2] (explicitly derived in Appendix A.1); and (d) **codegree-stratified red-edge balance**, introducing nonnegative undirected red-edge count variables $x_{E,(d_1, d_2, c)}$ indexed by endpoint degree pair $d_1 \le d_2$ and common-neighbor count $c \in \{0,\dots,4\}$, requiring for every $(d, c)$ that the incident red edges match $\sum_{v:\,d(v)=d} h_c(A_v)$ and that the total neighbor degree sum of degree-$d$ vertices matches $\sum_{v:\,d(v)=d}(e + e(A_v) - e(B_v))$.

**Theorem 1 (Deza-Free Exact-Rational $22$-Regularity of Ambient $\Delta(Q) \le 2$).** *If $H \in \mathcal{R}(5,5,45)$ satisfies $\Delta(Q(G_i)) \le 2$ on all $90$ monochromatic neighborhoods, then $H$ is strictly $22$-regular ($n_i = 22$ for all $i = 1,\dots,90$).*

*Proof.* Consider the $130$-stratum master LP over the raw classical edge intervals of Table 1 (`n = 20..24`), maximizing the number of nonregular neighborhoods subject to mass $= 90$, color-pair symmetry, Goodman's identity, and `Track B L1` feasibility of each stratum $(n, e)$ under $\Delta(Q) \le 2$. The exact rational dual certificate supplied in `certs/theorem5_trackb_b2_cert.json` certifies an exact upper bound of `0/1` on nonregular neighborhood mass (`scripts/verify_codegree_jdm_lp.py` replays all `130` local `L1` duals across `8,498,065` original catalogue/edge columns and the master LP dual in exact `Fraction` arithmetic with zero negative slacks). Crucially, the master dual multiplier on Lemma 0 is identically `0`, and no external Deza graph classification is invoked. (In contrast, the unstratified independent-profile LP of [10] permits nonregular mass $> 0$ until supplemented by the Deza $(21,10,5,4)$ census.) $\blacksquare$

---

## 3. Catalogue-Coupled Finite-$n$ Flag-Algebra SDP (`FlagSDP6+`) and Exact Certification

For any fixed neighborhood stratum $(n, q_{\max}, e)$, `FlagSDP6+` (`src/flagsdp6/`) couples the complete McKay vertex-link catalogues directly to the full $114$-dimensional vector $z_6$ of normalized induced $6$-vertex $(K_4, I_5)$-free subgraph densities in $G$.

### 3.1 Exact Variable Groups and Integer vs. Density Normalization

For any realized graph $G \in \mathcal{R}(4,5,n)$ with $|E(G)| = e$ and $\Delta(Q(G)) \le q_{\max}$, the primal vector $x(G)$ partitions into eight nonnegative variable groups. Seven groups consist of **nonnegative integer occurrence counts**, while the eighth group (`z`) consists of **nonnegative rational densities** (integer multiples of $\binom{n}{6}^{-1}$):

| Group | Indexing Set & Meaning | Exact Mass $M_g$ | Integrality on a Real Graph $G$ |
| :--- | :--- | :---: | :--- |
| **`A`** | Admissible red-link profiles from `r35_{1..13}` with $d \in [d_{\mathrm{lo}}, d_{\mathrm{hi}}]$ and $q_4 \le q_{\max}$ (`703` profiles at $(22, 2)$); each carries $33$ exact integer statistics including $(d, e_A, h_0,\dots,h_4, P_3, K_2+K_1, I_3, I_4)$ and $13$ order-$5$ counts of $A_v$ | $n$ | Integer count $x_{A,a}(G) \in \mathbb{Z}_{\ge 0}$ |
| **`B`** | Admissible blue-link profiles from `r44_{6..17}` with $k = n-1-d \in [6, 17]$ (`3,365,830` profiles at $n=22, q_{\max}=2$); each carries $49$ exact integer statistics including $(k, e_B, K_3, P_3, K_2+K_1, I_3)$, order-$4$/$5$ counts of $B_v$, and the blue-degree histogram of $B_v$ | $n$ | Integer count $x_{B,b}(G) \in \mathbb{Z}_{\ge 0}$ |
| **`P`** | Vertex-pairing keys $p = (d, e_A, P_3(A_v), (K_2+K_1)(A_v), I_3(A_v), e_B)$ whose implied red/blue neighbor degree sums $s_R = e + e_A - e_B$ and $s_B = e - d - e_A + e_B$ lie in $[d\,d_{\mathrm{lo}}, d\,d_{\mathrm{hi}}]$ and $[(n-1-d)d_{\mathrm{lo}}, (n-1-d)d_{\mathrm{hi}}]$ (`1,605` keys at $(22, 2, 110)$) | $n$ | Integer count $x_{P,p}(G) \in \mathbb{Z}_{\ge 0}$ |
| **`E`** | Undirected red-edge states $(d_1, d_2, c)$ with $d_1 \le d_2$, common red neighbors $c \in \{0,\dots,4\}$, and all four quadrant counts `pair_states(n, d_1, d_2, c, red) >= 0` | $e$ | Integer count $x_{E,\eta}(G) \in \mathbb{Z}_{\ge 0}$ |
| **`F`** | Undirected blue non-edge states $(d_1, d_2, c)$ with $d_1 \le d_2$, common blue neighbors $c \in \{0,\dots,8\}$ ($R(4,3)-1 = 8$), and all four quadrant counts $\ge 0$ | $\binom{n}{2} - e$ | Integer count $x_{F,\phi}(G) \in \mathbb{Z}_{\ge 0}$ |
| **`yR`** | Directed red-edge flows $(c_p, d')$ from coarse vertex class $c_p = (d, e_A, e_B)$ to red neighbors of degree $d' \in [d_{\mathrm{lo}}, d_{\mathrm{hi}}]$ | $2e$ | Integer count $x_{yR,(c_p, d')}(G) \in \mathbb{Z}_{\ge 0}$ |
| **`yB`** | Directed blue non-edge flows $(c_p, d')$ from coarse vertex class $c_p = (d, e_A, e_B)$ to blue neighbors of degree $d' \in [d_{\mathrm{lo}}, d_{\mathrm{hi}}]$ | $n(n-1) - 2e$ | Integer count $x_{yB,(c_p, d')}(G) \in \mathbb{Z}_{\ge 0}$ |
| **`z`** | Normalized induced $6$-vertex $(K_4, I_5)$-free subgraph densities $z_{6,h} = N(H_h, G)/\binom{n}{6}$ ($h \in \{0,\dots,113\}$); coordinate `74` is $K_2 \vee I_4$, so $B_4(G) = \binom{n}{6} z_{6,74}$ | $1$ | **Rational density** $z_{6,h}(G) \in \binom{n}{6}^{-1}\mathbb{Z}_{\ge 0}$ (not generally integer) |

Because `P` records both the $5$-tuple of red-link statistics and $e_B$, its marginals equate directly to `A` (on each $5$-tuple) and to `B` (on each pair $(d, e_B)$). Grouping `P` by the coarse triple $c_p = (d, e_A, e_B)$ determines exact outgoing red/blue counts and neighbor degree sums for every coarse class with mass $m_{c_p} = \sum_{p \in c_p} x_{P,p}$:
$$\sum_{d'} x_{yR,(c_p,d')} = d\,m_{c_p}, \qquad \sum_{d'} d'\,x_{yR,(c_p,d')} = (e + e_A - e_B)\,m_{c_p},$$
$$\sum_{d'} x_{yB,(c_p,d')} = (n-1-d)\,m_{c_p}, \qquad \sum_{d'} d'\,x_{yB,(c_p,d')} = (e - d - e_A + e_B)\,m_{c_p},$$
while summing `yR` (`yB`) over all classes $c_p$ of degree $d$ equates directly to the undirected degree-pair edge counts in `E` (`F`), weighted by $2$ when $d = d'$ and $1$ when $d \neq d'$.

### 3.2 Linear Coupling Identities and Symmetry-Reduced Finite-$n$ PSD Cone

Every linear constraint in `FlagSDP6+` is an exact finite-$n$ graph identity (proved in Appendix A.2):
1. **Direct catalogue pins (`N3`–`N6`, `N4_edges`, `N4_disjoint_edges`):** $13$ coordinates of $z_6$ with a universal red vertex are pinned linearly to `A`, and $24$ coordinates with a universal blue vertex are pinned linearly to `B` (`37/114` direct order-$6$ pins), alongside exact lower-order lifts.
2. **Order-$4$ red and blue edge-moment identities (`RED4`, `BLUE4`):** For every red edge (`E`) or blue non-edge (`F`) $uv$, the remaining $n-2$ vertices partition into four exact quadrant counts $(f_0, f_1, f_2, f_3)$ determined by $(d_u, d_v, c)$. Summing degree-$4$ monomials $\prod_{r=1}^4 f_{a_r}$ (symmetrized under $u \leftrightarrow v$) expresses exact ordered $4$-tuple counts linearly in $z_6$.
3. **Edge-weighted and mixed vertex-split moments (`E4`, `eAeB`, `deAeB`, `eB_g3A`):** Exact linear identities equating $e \cdot N(H_4, G)$, $\sum_v e(A_v)e(B_v)$, $\sum_v d(v)e(A_v)e(B_v)$, and $\sum_v e(B_v)g_3(A_v)$ (coupling `P` directly to $z_6$).
4. **Optional host conservation (`four_zero=True`):** Adds the exact linear row $\mathrm{four}(G) = 0$ (valid on the $90$-neighborhood average by Lemma 0, and subsequently on individual neighborhoods after Theorem 2's integrality bridge).

At $(22, 2, 110)$, `FlagSDP6+` has `2,782` linear rows (`151` touching $z_6$, exact matrix rank `78/114` on $z_6$). On the PSD side, we impose exact finite-$n$ Razborov flag Gram matrices [6, 7] for all types of orders $0$ through $4$ (`T0`, `T1`, `T2_0..T2_1`, `T3_0..T3_3`, `T4_0..T4_9`) plus six exact finite-$n$ Putinar localizing PSD blocks encoding classical Ramsey caps (Appendix A.3): `LOC_T30_I3` ($\le 3$), `LOC_T31_K2R` ($\le 4$), `LOC_T31_B` ($\le 8$), `LOC_T33_K3R` ($\le 3$), `LOC_T1_HI` ($\deg \le d_{\mathrm{hi}}$), and `LOC_T1_LO` ($\deg \ge d_{\mathrm{lo}}$). Projecting `T1`, `LOC_T1_HI`, `LOC_T1_LO`, `T2_0`, and `T2_1` onto the orthogonal complement of their deterministic fixed-$(n,e)$ null vectors $w_{T1}, w_{T2}$ (and adding the exact linear `Slater` kernel rows $M(z)w = 0$) removes these fixed null directions and compresses the SDP from `24` raw blocks (`1,982` `svec` entries) to `53` Wedderburn-reduced irreducible blocks (`902` `svec` entries, `54.5%` compression) [9].

### 3.3 Exact-Rational Dual Certification and Real-Graph Soundness Calibration

Conic solver output (Clarabel + fixed-$Q$ HiGHS LP dual polish) is treated purely as an untrusted dual proposal. Every lower bound and Phase-I infeasibility claim is verified independently in exact rational arithmetic (`src/flagsdp6/certifier.py`) by:
1. Rounding the dual vector $y$ and all $53$ symmetric matrices $Q_b$ onto the exact dyadic grid $2^{-46}\mathbb{Z}$ (`GRID = 70,368,744,177,664`).
2. Proving $Q_b \succeq 0$ for all $53$ blocks via exact `Fraction` $LDL^\top$ elimination (`is_psd`), with zero floating-point eigenvalue trust.
3. Replaying exact integer reduced costs across every column of every static group (`A`, `z`, `E`, `F`, `P`, `yR`, `yB`) and across **every admissible `B`-profile** (all `3,365,830` at $n=22, q_{\max}=2$). Writing $m_g = \min(0, \min_{j \in g} rc_{g,j}) \le 0$ for the worst reduced cost in group $g$, the shifted reduced costs $\widetilde{rc}_{g,j} = rc_{g,j} - m_g \ge 0$ are rigorously nonnegative, and the hard mass constraints $\sum_{j \in g} x_{g,j} = M_g$ give the exact algebraic identity (valid for every primal feasible point $x$, and on every individual neighborhood $G$ when the `four`-row residual is retained explicitly):
   $$c^\top x = \mathrm{LB} + \sum_{b=1}^{53}\langle Q_b, M_b(z)\rangle + \sum_g \sum_{j \in g} \widetilde{rc}_{g,j}\,x_{g,j}, \qquad \mathrm{LB} := y^\top b + \sum_g M_g\,m_g.$$
   For Phase-I infeasibility certificates, soft equality duals are clamped rigorously inside $[-1/s_r, 1/s_r]$ matching the Phase-I $\ell_1$ slack penalties; any certified $\mathrm{LB} > 0$ proves the stratum empty.

**Soundness calibration.** All linear rows and PSD blocks were tested directly on `5` real graphs from `r45_24.g6` ($e \in \{124, 125, 127\}$) and `5` induced $22$-vertex subgraphs ($e \in \{102, 103\}$), giving exact `0.0` linear residual on all $10$ graphs and PSD Gram matrices (`src/flagsdp6/selftest.py`). In addition, our supplement supplies the exact-rational dual certificate for the real stratum `(24, 99, 120, four_zero=False)` (`certs/comparison_duals.json`), certifying $B_4 \ge 307230176317845 / 17592186044416 \approx 17.464014$, strictly below the real minimum $B_4 = 36$ observed in `r45_24.g6`.

---

## 4. Exact $2$-Factor Rigidity and the Per-Neighborhood Integrality Bridge (Theorem 2)

We now restrict to a hypothetical host $H \in \mathcal{R}(5,5,45)$ satisfying $\Delta(Q(G_i)) \le 2$ across all $90$ monochromatic neighborhoods.

**Theorem 2 (Exact Rigidity and Individual-Neighborhood Conservation on Ambient $\Delta(Q) \le 2$).** *If $H \in \mathcal{R}(5,5,45)$ satisfies $\Delta(Q(G_i)) \le 2$ on all $90$ monochromatic neighborhoods, then:*
1. *Every neighborhood $G_i$ has exactly $e(G_i) = 110$ edges (proved without the Deza classification);*
2. *$T_{\mathrm{sat}}(H) = 660$, and every neighborhood satisfies $B_4(G_i) = 22$ and $q_4(v) = 2$ at every vertex $v \in V(G_i)$ (so $Q(G_i)$ is a $2$-factor, reducing admissible `r35_11` links with $q_4 \le 2$ from $13$ to $8$);*
3. *Every individual neighborhood $G_i$ ($i=1,\dots,90$) satisfies exact local conservation $\mathrm{four}(G_i) = 0$.*

*Proof.*
- **Step 1 (Degree ceiling $d \le 11$ and edge rigidity $e(G_i) = 110$):** By Theorem 1, $n_i = 22$ for all $i$. Exhaustive inspection of `r35_12.g6` ($12$ graphs, $10$ profiles) and `r35_13.g6` ($1$ graph, $1$ profile) shows $\min q_4 = 4$ at $d=12$ and $\min q_4 = 13$ at $d=13$ (`0` profiles with $q_4 \le 2$). Hence every vertex of every neighborhood $G_i$ has red degree $d \le 11$, giving the trivial bound $e(G_i) \le \lfloor 22 \cdot 11 / 2 \rfloor = 121$. For each integer $e \in \{111,\dots,121\}$, `certs/theorem5_flagsdp6_duals.json` supplies an exact-rational Phase-I infeasibility certificate (`four_zero=False`, valid for single neighborhoods without Lemma 0) with strictly positive certified lower bounds ranging from approximately `0.008604` at $e=111$ to `2.203239` at $e=121$. Hence $e(G_i) \le 110$ for all $i$. Since $H$ is $22$-regular, Goodman's identity states $\sum_{i=1}^{90}(e(G_i) - 110) = 0$, forcing $e(G_i) = 110$ for every $i = 1,\dots,90$.
- **Step 2 ($90$-neighborhood average crossing of $659/30$ and $2$-factor rigidity):** Because every $G_i$ lies in stratum $(22, 2, 110)$ and $\sum_{i=1}^{90}\mathrm{four}(G_i) = 0$ by Lemma 0, the uniform average $\bar{x} = \frac{1}{90}\sum_{i=1}^{90} x(G_i)$ is feasible for the convex relaxation `Model(22, 2, 110, four_zero=True)`. The exact rational dual certificate supplied in `certs/theorem5_flagsdp6_duals.json` proves
  $$\bar{B}_4 = \frac{1}{90}\sum_{i=1}^{90} B_4(G_i) \ge \mathrm{LB} := \frac{386532416003005}{17592186044416} \approx 21.97182403 > \frac{659}{30} = 21.966666\dots,$$
  with exact positive margin $\mathrm{LB} - \frac{659}{30} = \frac{1360938410003}{263882790666240} \approx 0.005157$. Since $T_{\mathrm{sat}}(H) = 30\,\bar{B}_4 \in \mathbb{Z}$ and $30\,\bar{B}_4 > 659$, we obtain $T_{\mathrm{sat}}(H) \ge 660$. Conversely, $\Delta(Q(G_i)) \le 2$ implies $B_4(G_i) = \frac{1}{2}\sum_{v \in V(G_i)} q_4(v) \le \frac{1}{2}(22 \cdot 2) = 22$ for every $i$, so $T_{\mathrm{sat}}(H) \le 30 \cdot 22 = 660$. Equality holds everywhere: $T_{\mathrm{sat}}(H) = 660$, $B_4(G_i) = 22$, and $q_4(v) = 2$ for every vertex of every neighborhood $G_i$. (Inside `r35_11.g6`, requiring $q_4 = 2$ immediately cuts the $13$ capped links with $q_4 \le 2$ to the $8$ links with $q_4 = 2$, eliminating `link 16` of [13].)
- **Step 3 (Per-neighborhood integrality bridge $\mathrm{four}(G_i) = 0$):** Fix any single neighborhood $G_i$ ($i \in \{1,\dots,90\}$). Its unaveraged vector $x(G_i)$—comprising nonnegative integer occurrence counts on `A, B, P, E, F, yR, yB` and normalized nonnegative densities on `z`—satisfies every linear equation of `Model(22, 2, 110, four_zero=True)` *except possibly* the single row `four`, whose unscaled residual is the integer $\mathrm{four}(G_i) \in \mathbb{Z}$. Retaining that single residual explicitly in the dual identity of Section 3.3 yields, for every individual $G_i$,
  $$B_4(G_i) = \mathrm{LB} + y_{\mathrm{four}}\,\mathrm{four}(G_i) + \sum_{b=1}^{53}\langle Q_b, M_b(z(G_i))\rangle + \sum_g \sum_{j \in g} \widetilde{rc}_{g,j}\,x_{g,j}(G_i),$$
  where $y_{\mathrm{four}}$ is the unscaled exact dual multiplier on the `four` equality row, $Q_b \succeq 0$, $M_b(z(G_i)) \succeq 0$, and $\widetilde{rc}_{g,j} \ge 0$. Substituting $B_4(G_i) = 22$ and dropping the nonnegative PSD and reduced-cost terms yields
  $$y_{\mathrm{four}}\,\mathrm{four}(G_i) \le 22 - \mathrm{LB} = \mathrm{slack} := \frac{495676974147}{17592186044416} \approx 0.02817597.$$
  In our supplied exact dual certificate,
  $$y_{\mathrm{four}} = \frac{5277274510411}{70368744177664} \approx 0.07499458 > \mathrm{slack},$$
  with exact positive margin $y_{\mathrm{four}} - \mathrm{slack} = \frac{3294566613823}{70368744177664} \approx 0.04681861 > 0$. Dividing by $y_{\mathrm{four}} > 0$ forces $\mathrm{four}(G_i) < 1$. Because $\mathrm{four}(G_i)$ is an **integer**, we obtain $\mathrm{four}(G_i) \le 0$ for every $i = 1,\dots,90$. Finally, Lemma 0 gives $\sum_{i=1}^{90}\mathrm{four}(G_i) = 0$, which forces $\mathrm{four}(G_i) = 0$ identically on every individual neighborhood $G_i$. $\blacksquare$

**Consequence (Unaveraged per-neighborhood budget).** Once $\mathrm{four}(G_i) = 0$ is established for each $G_i$ individually, the exact single-neighborhood identity simplifies immediately to
$$\sum_g \sum_{j \in g} \widetilde{rc}_{g,j}\,x_{g,j}(G_i) \le \mathrm{slack} = \frac{B_{\mathrm{INT}}}{2^{46}}, \qquad B_{\mathrm{INT}} = 1{,}982{,}707{,}896{,}588.$$
Unlike a naive $90$-neighborhood average (which would dilute single-vertex occurrence weights by $1/90$), every integer occurrence count in `A, B, P, E, F, yR, yB` of a single neighborhood $G_i$ faces this unaveraged budget directly.

---

## 5. Exact-Rational, Zero-SAT Exclusion of Ambient $\Delta(Q) \le 2$ (Theorem 3)

**Theorem 3 (Exclusion of the Ambient $\Delta(Q) \le 2$ Sparse Branch at $N=45$).** *No graph $H \in \mathcal{R}(5,5,45)$ satisfies $\Delta(Q(G_i)) \le 2$ across all $90$ monochromatic neighborhoods.*

*Proof.* Assume for contradiction that such a host $H$ exists, and fix any one of its $90$ neighborhoods $G = G_i$. By Theorems 1 and 2, $G \in \mathcal{R}(4,5,22)$ has $e(G) = 110$, $B_4(G) = 22$, $q_4(v) = 2$ for every $v \in V(G)$, $\mathrm{four}(G) = 0$, and every nonnegative shifted reduced-cost sum over its occurrence counts satisfies $\sum_g \sum_{j \in g} \widetilde{rc}_{g,j}\,x_{g,j}(G) \le \mathrm{slack} = B_{\mathrm{INT}}/2^{46}$. In all seven steps below, integrality is invoked **only** on the integer occurrence counts $x_{g,j}(G) \in \mathbb{Z}_{\ge 0}$ for $g \in \{\mathrm{A}, \mathrm{B}, \mathrm{P}, \mathrm{E}, \mathrm{yR}, \mathrm{yB}\}$ (never on the fractional density vector $z_6(G)$) and on the integer functional $\mathrm{four}(G)$. Every exact rational margin below is independently replayed from `certs/theorem5_flagsdp6_duals.json` by `src/q2factor/refute_q2.py` and summarized in Table 2.

1. **Exclusion of degrees $4, 5, 6, 7$:** Pricing all `703` admissible $A$-profiles and all `3,365,830` admissible $B$-profiles in exact integer arithmetic on `GRID = 2^46` shows that the minimum shifted `B`-profile reduced cost strictly exceeds $\mathrm{slack}$ for every degree $d \in \{4,5,6,7\}$ (margins `1.2153`, `0.4262`, `0.001667`, `0.041168`). Since $d \le 11$ by Theorem 2, every vertex of $G$ satisfies $d(v) \in \{8, 9, 10, 11\}$.
2. **Complete enumeration of affordable vertex types (`32` types):** For each vertex $v \in V(G)$ of type $(a, b, p)$ (where $a \in \mathrm{A}$, $b \in \mathrm{B}$, $p \in \mathrm{P}$ are consistent, $q_4(a) = 2$, and $c_p = (d, e_A, e_B)$ is its coarse flow class), $v$ contributes at least $1$ to $x_{A,a}(G)$, $x_{B,b}(G)$, and $x_{P,p}(G)$, $d$ units to outgoing red flows `yR` from $c_p$ to degrees $d' \in \{8..11\}$, and $21 - d$ units to outgoing blue flows `yB` from $c_p$ to degrees $d' \in \{8..11\}$. Hence the shifted cost attributable to $v$ is at least
   $$\mathrm{total\_min}(v) = \widetilde{rc}_A(a) + \widetilde{rc}_B(b) + \widetilde{rc}_P(p) + d\min_{d' \in \{8..11\}}\widetilde{rc}_{yR}(c_p, d') + (21 - d)\min_{d' \in \{8..11\}}\widetilde{rc}_{yB}(c_p, d').$$
   Requiring $\mathrm{total\_min}(v) \le \mathrm{slack}$ across all `1,605` pairing keys leaves exactly **`32` surviving vertex types**: $3$ of degree $8$ ($e_A=13$, $e_B \in \{42,43\}$, $A_v$ degree histogram $(0,0,0,6,2)$), $4$ of degree $9$ ($e_A=14$, $e_B=33$, histogram $(0,0,1,6,2)$), $21$ of degree $10$ ($e_A \in \{14,15,16\}$, $e_B \in \{22,23,24,25,27\}$), and $4$ of degree $11$ ($e_A=17$, $e_B \in \{18,19,21\}$, histogram $(0,0,1,8,2)$).
3. **Exclusion of $10$-regular neighborhoods:** If $G$ were $10$-regular, then every vertex $v$ would satisfy $100 = \sum_{u \in A_v} d(u) = 110 + e_A - e_B$ (so $e_B - e_A = 10$) and direct all $10$ red flows and $11$ blue flows to degree $10$. Replacing the generic flow minima by $\widetilde{rc}_{yR}(c_p, 10)$ and $\widetilde{rc}_{yB}(c_p, 10)$ leaves only $2$ affordable vertex types, both having $(e_A, e_B, \mathrm{four}(v)) = (15, 25, 3)$. Summing over all $22$ vertices gives $\mathrm{four}(G) \ge 22 \cdot 3 = 66 > 0$, contradicting $\mathrm{four}(G) = 0$.
4. **Degree-$11$ root $v_0$ and degree-sum upper bound $\le 109$:** Because $G$ has average degree $2e(G)/n = 10$, maximum degree $\le 11$, and is not $10$-regular, $G$ contains a vertex $v_0$ of degree $11$. Let $A_0 = G[N_G(v_0)]$ and $B_0 = G[V(G) \setminus (\{v_0\} \cup A_0)]$. Every compatible degree-$11$ vertex type with $e(B_0) \le 17$ has total minimum cost exceeding $\mathrm{slack}$ by at least `211982451409 / 8796093022208 ≈ 0.024100`. All $4$ surviving degree-$11$ types have $e(A_0) = 17$, $A_0$-degree histogram $(0,0,1,8,2)$ (one vertex of $A_0$-degree $2$, eight of $A_0$-degree $3$, two of $A_0$-degree $4$), and $e(B_0) \in \{18, 19, 21\}$. Therefore
   $$\sum_{u \in A_0} d(u) = e(G) + e(A_0) - e(B_0) = 110 + 17 - e(B_0) \le 110 + 17 - 18 = 109.$$
5. **Unique candidate degree-$11$ vertex in $A_0$:** Any neighbor $u \in A_0$ of $v_0$ at codegree $c = \deg_{A_0}(u) \in \{2,3,4\}$ incurs at least its vertex cost with one red flow specialized to degree $11$ plus the undirected edge cost $\widetilde{rc}_E(d(u), 11, c)$. Exact pricing eliminates $d(u) = 11$ at codegree $3$ (`rcE[11,11,3]` alone exceeds $\mathrm{slack}$ by `0.182625`) and at codegree $4$ (combined vertex+edge score exceeds $\mathrm{slack}$ by `407580411999 / 70368744177664 ≈ 0.005792`). Thus the *only* vertex of $A_0$ that can have degree $11$ in $G$ is the unique vertex $u_0 \in A_0$ with $\deg_{A_0}(u_0) = 2$.
6. **Exclusion of degree-$9$ vertices in $A_0$:** For every surviving neighbor $u \in A_0$ of degree $d(u) \in \{9, 10\}$ at any codegree $c \in \{2,3,4\}$, specializing a second outgoing red flow to any neighbor degree $d' \in \{8, 9\}$ exceeds $\mathrm{slack}$ across all four ordered pairs $(10,8), (10,9), (9,8), (9,9)$ (tightest margin `998578049383 / 17592186044416 ≈ 0.056763`). Hence no vertex of degree $9$ or $10$ in $A_0$ is adjacent in $G$ to any vertex of degree $8$ or $9$. If $A_0$ contained a degree-$9$ vertex $w$, then inside $A_0$ its only possible neighbor would be $u_0$, forcing $\deg_{A_0}(w) \le 1$ and contradicting the root histogram $(0,0,1,8,2)$ ($\min_{u \in A_0} \deg_{A_0}(u) = 2$). Hence $A_0$ contains no vertex of degree $9$.
7. **Exclusion of degree-$8$ vertices in $A_0$ and contradiction:** Let $S_8 = \{w \in A_0 : d(w) = 8\}$. Exact neighbor pricing shows degree-$8$ neighbors of $v_0$ survive only at codegree $3$, so $\deg_{A_0}(w) = 3$ for every $w \in S_8$. By Step 6, no vertex of $S_8$ is adjacent in $A_0$ to any vertex of degree $9$ or $10$, so all $3$ neighbors of $w$ in $A_0$ lie in $(S_8 \setminus \{w\}) \cup \{u_0\}$. Moreover, every unsaturated red edge between two degree-$8$ vertices (`c = 0..3`) exceeds $\mathrm{slack}$ by at least `27927497749543 / 35184372088832 ≈ 0.793747`. Hence every edge of $A_0[S_8]$ is a saturated $Q$-edge. Since $q_4(w) = 2$ everywhere, each $w \in S_8$ has at most $2$ neighbors in $S_8$. With $\deg_{A_0}(w) = 3$ and at most one remaining neighbor ($u_0$), every $w \in S_8$ must have *exactly* $2$ neighbors in $S_8$ and be adjacent to $u_0$. If $S_8 \neq \emptyset$, then $A_0[S_8]$ is a nonempty simple $2$-regular graph, so $|S_8| \ge 3$, forcing $\deg_{A_0}(u_0) \ge |S_8| \ge 3$—contradicting $\deg_{A_0}(u_0) = 2$. Thus $S_8 = \emptyset$.

Consequently every vertex $u \in A_0$ has $d(u) \ge 10$, giving
$$\sum_{u \in A_0} d(u) \ge 11 \cdot 10 = 110 > 109,$$
a contradiction. $\blacksquare$

| Proof Step (Replayed from `certs/theorem5_flagsdp6_duals.json`) | Exact Rational Margin Above Threshold / Budget | Decimal |
| :--- | :--- | :---: |
| Averaged bound $\mathrm{LB} - 659/30$ | `1360938410003 / 263882790666240` | `0.005157` |
| Integrality bridge $y_{\mathrm{four}} - \mathrm{slack}$ | `3294566613823 / 70368744177664` | `0.046819` |
| Degree $4,5,6,7$ exclusions (tightest: $d=6$) | `117299555723 / 70368744177664` | `0.001667` |
| Root $d=11$, $e(B_0) \le 17$ exclusion | `211982451409 / 8796093022208` | `0.024100` |
| Undirected edge `(11, 11, c=3)` exclusion | `6425547942523 / 35184372088832` | `0.182625` |
| Neighbor `d=11, c=4` combined exclusion | `407580411999 / 70368744177664` | `0.005792` |
| Directed flows `(10,8), (10,9), (9,8), (9,9)` (tightest: `9,9`) | `998578049383 / 17592186044416` | `0.056763` |
| Unsaturated `(8, 8)` edges $c=0..3$ (tightest: $c=0$) | `27927497749543 / 35184372088832` | `0.793747` |

---

## 6. Supplied Diagnostic Certificate Comparisons and Ablations

To contextualize how global conservation (`four = 0`) and order-$4$ blue-edge coupling (`BLUE4` and `eB_g3A`) affect our certified dual bounds—while keeping every reported number backed by a complete supplied dual certificate—Table 3 summarizes the five additional exact-rational certificates shipped in `certs/comparison_duals.json` alongside the main Theorem 2 certificate (`certs/theorem5_flagsdp6_duals.json`).

| Instance | Exact Certified Dual Bound | Decimal | Role & Interpretation |
| :--- | :--- | :---: | :--- |
| `(22, 2, 110, four_zero=True)` (full) | `386532416003005 / 17592186044416` | `21.971824` | Main Theorem 2/3 certificate (`> 659/30`) |
| `(22, 2, 110, four_zero=False)` (full) | `3915297899878799152930286175693716522339583933743946799291 / 202318573418720116148156728374434703231711984570083573760` | `19.352143` | Single-neighborhood diagnostic without Lemma 0 (`-2.62` drop; explains why isolated `H114` remains open) |
| `(22, 2, 110, four_zero=True)` (`no_BLUE4`) | `147492930715161685025184308775053451588913573143130592323 / 6743952447290670538271890945814490107723732819002785792` | `21.870399` | Diagnostic certificate ablation: disabling `BLUE4` + `eB_g3A` drops our certified bound below `659/30` |
| `(24, 2, 121, four_zero=False)` (full) | `716606106831151463793791225746966369 / 21253302051336283112777742391072763412480` (`INFEAS_CERTIFIED`) | `3.3717e-5` | Full model certifies Phase-I infeasibility on $(24, 2, 121)$ |
| `(24, 2, 121, four_zero=False)` (`no_BLUE4`) | `421151141891381 / 17592186044416` (`LOWER_BOUND_CERTIFIED`) | `23.939671` | Diagnostic certificate ablation: our ablated dual gives a lower bound rather than a refutation |
| `(24, 99, 120, four_zero=False)` (full) | `307230176317845 / 17592186044416` | `17.464014` | Real-stratum soundness check (strictly below `real_min B4 = 36` in `r45_24.g6`) |

*Methodological caveat:* Exact dual certificates prove lower bounds (and Phase-I infeasibility when positive), not primal feasibility. Accordingly, the `no_BLUE4` comparisons above are reported strictly as **diagnostic ablations of our certified dual bounds**, showing that removing `BLUE4` and `eB_g3A` weakens the resulting certificates enough to lose the `659/30` crossing and the $(24,2,121)$ refutation in our runs, without claiming exact primal feasibility of the ablated relaxations.

---

## 7. Standalone Exact-Rational Replay and Outlook

### Complete Self-Contained Verification Supplement

A self-contained supplement archive (`paper_a_supplement.zip`, compressed and expanded totals each strictly below `2,000,000` bytes) accompanies this paper and contains **every single certificate** used in Theorems 1–3 and Table 3 (`certs/theorem5_trackb_b2_cert.json`, `certs/theorem5_flagsdp6_duals.json`, `certs/comparison_duals.json`), the complete source code (`src/flagsdp6/`, `src/q2factor/refute_q2.py`, `src/trackB_*.cpp`, `scripts/verify_*.py`, `tests/test_refute_q2.py`), a single top-level replay driver (`verify_paper_a.py`), and a SHA-256 `MANIFEST.json` indexing exclusively files present in the archive.

From a fresh extraction on little-endian Linux (`Python >= 3.10`, `numpy`, `scipy`, `pytest`, `g++` with C++20/OpenMP, `gzip`), follow `README.md` to obtain McKay's public `r35_{1..13}` and `r44_{6..17}` catalogues [14] and compile the C++ table extractors. The driver rebuilds the tables and replays every theorem and diagnostic certificate with exact arithmetic. Then run the regression suite.
```bash
python verify_paper_a.py --mckay-dir mckay
pytest tests/test_refute_q2.py
```
The replay checks Theorem 1's Track B `L1` regularity dual across all `130` strata and `8,498,065` columns, and Lemma 0 across all `1,024` labeled $5$-vertex graphs. It uses exact `Fraction` $LDL^\top$ PSD verification and full integer pricing of the admissible `B` catalogue in each stratum for all `11` Phase-I edge-ceiling duals ($e=111..121$), the main Theorem 2/3 dual (`3,365,830` `B` columns), and all `5` comparison duals in Table 3. It checks all $7$ combinatorial exclusion steps of Theorem 3 (`B_INT = 1,982,707,896,588`) and reports `Paper A PASS`.

### Outlook

Theorem 3 resolves the ambient $\Delta(Q(G_i)) \le 2$ branch of $R(5,5,45)$ completely, proving that every hypothetical $(5,5,45)$ Ramsey graph contains at least one colored edge belonging to at least $3$ saturated monochromatic triangles ($\max_i \Delta(Q(G_i)) \ge 3$). Extending exact-rational structural exclusions to the next regime $\Delta(Q) \le 3$—or tightening global saturation bounds across unrestricted $(5,5,45)$ hosts—will benefit from stronger global constraints beyond neighborhood-level linear conservation; coupling finite-$45$ order-$7$ host flag-algebra positivity directly to `FlagSDP6+` is one natural follow-up direction alongside further integrality and combinatorial arguments.

---

## Appendix A: Proofs of Local Identities, `FlagSDP6+` Rows, and Putinar Localizers

### A.1 Elementary Proofs of McKay–Radziszowski Local Identities (`MR0`–`MR3` [4, Theorem 2.2])

For a graph $G$ on $n$ vertices with red degree $d(v)$, blue degree $k(v) = n-1-d(v)$, red link $A_v$, and blue link $B_v$, write $\overline{e}(B_v) = \binom{k(v)}{2} - e(B_v)$, $\overline{P}_3(B_v) = (k(v)-2)e(B_v) - 2P_3(B_v) - 3K_3(B_v)$ (induced blue $2$-paths in $B_v$), and $\mathrm{bpaw}(B_v), \mathrm{bdia}(B_v)$ for the numbers of induced blue paws and blue diamonds in $B_v$.

- **`MR0`:** Since $e(G) = d(v) + e(A_v) + e(A_v, B_v) + e(B_v)$ and $\sum_{u \in A_v} d(u) = d(v) + 2e(A_v) + e(A_v, B_v)$, subtracting gives $e(B_v) - e(A_v) = e(G) - \sum_{u \in A_v} d(u)$. Summing over $v \in V(G)$ yields $\sum_v \bigl(2e(B_v) - 2e(A_v) - d(v)(n-2d(v))\bigr) = 0$ on every graph.
- **`MR1`:** Using the $K_4$-free triangle identities from Lemma 0 together with $\sum_v K_3(B_v) = N(K_3+K_1)$ gives
  $$\sum_v \bigl(-(n-3d(v)+3)e(A_v) - 3P_3(A_v) + 3K_3(B_v)\bigr) = 3\bigl(N(K_3+K_1) + N(\mathrm{paw}) + 2N(K_4-e) - (n-3)N(K_3)\bigr) = 0$$
  (equaling $-12N(K_4, G)$ on general graphs).
- **`MR2`:** Counting outside vertices $w$ relative to each blue triangle $T \cong I_3$ in $G$ gives $(n-3)N(I_3) = N(K_1 \vee I_3) + N(\mathrm{bpaw}) + 2N(\mathrm{bdia}) + 4N(I_4)$, $\sum_v I_3(A_v) = N(K_1 \vee I_3)$, $\sum_v \overline{e}(B_v) = 3N(I_3)$, $\sum_v k(v)\overline{e}(B_v) = 6N(I_3) + N(\mathrm{bpaw}) + 4N(\mathrm{bdia}) + 12N(I_4)$, $\sum_v I_3(B_v) = 4N(I_4)$, and $\sum_v \overline{P}_3(B_v) = 2N(\mathrm{bdia})$, yielding
  $$\sum_v \bigl(3I_3(A_v) - (n-3k(v)+3)\overline{e}(B_v) - 6I_3(B_v) - 3\overline{P}_3(B_v)\bigr) = 0$$
  identically on every graph.
- **`MR3`:** Counting ordered pairs $(S, w)$ with $S \cong I_4$ and $w \notin S$ having $r_B(w) = r \in \{0,\dots,4\}$ blue edges to $S$ (count $N_r$) gives $(n-4)N(I_4) = \sum_{r=0}^4 N_r$, $\sum_v k(v)I_3(B_v) = 12N(I_4) + \sum_{r=1}^4 r N_r$, $N_0 = \sum_v I_4(A_v)$, $\sum_v \mathrm{bpaw}(B_v) = 2N_2$, $\sum_v \mathrm{bdia}(B_v) = \frac{3}{2}N_3$, and $N_4 = 5N(I_5)$, yielding
  $$\sum_v \bigl(12I_4(A_v) - (3n - 12k(v) + 24)I_3(B_v) - 6\mathrm{bpaw}(B_v) - 16\mathrm{bdia}(B_v)\bigr) = 36N_4 = 180\,N(I_5, G) = 0$$
  on every $I_5$-free graph. $\blacksquare$

### A.2 Exact Derivations of `FlagSDP6+` Linear Row Families

Every linear row family in `src/flagsdp6/model.py` holds identically for every $G \in \mathcal{R}(4,5,n)$ with $|E(G)| = e$:
- **Mass, degree, edge, pairing, and flow rows (`mass`, `edges`, `degree_sum`, `balance`, `incidence`, `pair_A`, `pair_B`, `flow`, `flow_edges`):** Directly enforce the exact occurrence masses and marginal balances summarized in Section 3.1.
- **Subgraph lifting and direct catalogue pins (`N3`–`N6`, `N4_edges`, `N4_disjoint_edges`):** Each induced $m$-vertex count ($m \le 5$) equals $\binom{n-m}{6-m}^{-1}$ times its induced lift from $\binom{n}{6}z_6$; $13$ order-$6$ red cones equal $\mathrm{dom}_R^{-1}\sum_v N(H_5, A_v)$ (`A`), and $24$ order-$6$ blue cones equal $\mathrm{dom}_B^{-1}\sum_v N(H_5, B_v)$ (`B`); `N4_edges` and `N4_disjoint_edges` equate $\binom{n-2}{2}e$ and $\binom{e}{2} - \sum_v \binom{d(v)}{2}$ to exact $4$-vertex lifts from $z_6$.
- **Order-$4$ edge moments (`RED4`, `BLUE4`):** For any red edge (`E`) or blue non-edge (`F`) $uv$ with state $(d_u, d_v, c)$, the $n-2$ vertices outside $\{u,v\}$ partition into four exact quadrant counts $(f_0, f_1, f_2, f_3)$. Summing $\prod_{r=1}^4 f_{a_r}$ (symmetrized under $u \leftrightarrow v$) counts ordered $4$-tuples outside $\{u,v\}$; partitioning by image size $s \in \{1,2,3,4\}$ expresses the sum linearly in $(2+s)$-vertex subgraph counts lifted to $z_6$.
- **Edge-weighted and mixed moments (`E4`, `eAeB`, `deAeB`, `eB_g3A`):** For each $4$-vertex graph $H_4$, $e \cdot N(H_4, G)$ expands over unions $V(H_4) \cup \{u,v\}$ of sizes $4,5,6$; similarly $\sum_v e(A_v)e(B_v)$, $\sum_v d(v)e(A_v)e(B_v)$, and $\sum_v e(B_v)g_3(A_v)$ expand over rooted $5$- and $6$-vertex subgraphs lifted into $z_6$ and equated to `P`.
- **Slater kernel rows (`Slater`):** For `T1`, at any root vertex $v$ of degree $d$, the $6$ flag counts $f_s$ ($s = 2|P \cap N(v)| + \mathbf{1}_E(P)$ over pairs $P \subseteq V(G)\setminus\{v\}$) satisfy $\sum f_s = \binom{n-1}{2}$, $f_1 + f_3 + f_5 = e - d$, and $f_2 + f_3 + 2f_4 + 2f_5 = d(n-2)$. Setting $w_{T1} = (n-1)(-1, n-3, 0, n-2, 1, n-1) - (2e - n + 1)\mathbf{1} = (n-1)\bigl((n-2)\mathbf{1}_{\text{edge}} + \mathbf{v}_{\text{inc}} - \mathbf{1}\bigr) - (2e - n + 1)\mathbf{1}$ therefore yields $w_{T1}^\top f = (n-1)\bigl((n-2)e - \binom{n-1}{2}\bigr) - (2e - n + 1)\binom{n-1}{2} = 0$ identically whenever $|E(G)| = e$. Similarly, for `T2_0` and `T2_1` at a root pair $\{u,v\}$ with edge indicator $c \in \{0,1\}$, each pair $P = \{x,y\} \subseteq V(G)\setminus\{u,v\}$ has state $(a,b,xy)$ with adjacency bit-weights $|a|+|b|$ to $\{u,v\}$; since $(n-3)\sum xy\cdot f + \sum(|a|+|b|)f = (n-3)(e-c)$ and $\sum f = \binom{n-2}{2}$, the vector $w_{T2} = (n-2)\bigl((n-3)xy + |a| + |b|\bigr) - 2(e-c)\mathbf{1}$ satisfies $w_{T2}^\top f = 0$ identically. Hence $M(z)w = 0$ is an exact linear identity.

### A.3 Exact Ramsey Proofs of the Six Finite-$n$ Putinar Localizers

For any $G \in \mathcal{R}(4,5,n)$ with vertex degrees $d_{\mathrm{lo}} \le \deg_G(v) \le d_{\mathrm{hi}}$, rooted type $\theta$ with flag-count vector $v_\theta$, and nonnegative weight $W(\theta) \ge 0$, the matrix $\sum_\theta W(\theta)\,v_\theta v_\theta^\top$ is PSD and expands linearly into $z_6$ whenever $\mathrm{supp}(W) \cup \mathrm{supp}(v_\theta) \cup \mathrm{supp}(v_\theta')$ has order $\le 6$. Each of the six localizers in `src/flagsdp6/operators.py` satisfies $W(\theta) \ge 0$ unconditionally on every $G \in \mathcal{R}(4,5,n)$:
1. **`LOC_T30_I3`:** Root $\theta \cong I_3$; $W(\theta) = 3 - |\{w \notin \theta : w \text{ nonadjacent to all of } \theta\}|$. Common non-neighbors of an $I_3$ form a red clique (else $I_5$), hence at most $R(4,2) - 1 = 3$.
2. **`LOC_T31_K2R`:** Root $\theta = \{u,v,x\} \cong K_2 + K_1$ with red edge $uv$; $W(\theta) = 4 - |\{w \notin \theta : wu, wv \in E(G)\}|$. Common red neighbors of $uv$ form an independent set (by $K_4$-freeness), hence at most $R(2,5) - 1 = 4$.
3. **`LOC_T31_B`:** Root $\theta = \{u,v,x\} \cong K_2 + K_1$; $W(\theta) = 8 - |\{w \notin \theta : w \text{ nonadjacent to all of } \theta\}|$. Because $ux$ is a non-edge, common non-neighbors of $\theta$ cannot contain an $I_3$ (else $I_5$ with $\{u,x\}$), so they induce a $(K_4, I_3)$-free graph of order at most $R(4,3) - 1 = 8$.
4. **`LOC_T33_K3R`:** Root $\theta = \{u,v,x\} \cong K_3$; $W(\theta) = 3 - |\{w \notin \theta : wu, wv \in E(G), wx \notin E(G)\}|$. Since $x$ is already one common red neighbor of $uv$ and $|N_G(u) \cap N_G(v)| \le 4$, at most $3$ outside vertices can be red-adjacent to both $u$ and $v$.
5. **`LOC_T1_HI` and `LOC_T1_LO`:** Root $\theta = \{v\}$; $W_{\mathrm{hi}}(v) = d_{\mathrm{hi}} - \deg_G(v) \ge 0$ and $W_{\mathrm{lo}}(v) = \deg_G(v) - d_{\mathrm{lo}} \ge 0$, with $d_{\mathrm{lo}} = \max(1, n-18)$ ($R(4,4)=18$) and $d_{\mathrm{hi}} = 13$ ($R(3,5)=14$; $d_{\mathrm{hi}} = 11$ under $\Delta(Q) \le 2$ since `r35_12` has $\min q_4 = 4$ and `r35_13` has $\min q_4 = 13$). $\blacksquare$

---

## References

[1] V. Angeltveit and B. D. McKay, "$R(5,5) \le 48$", *Journal of Graph Theory* 89(1) (2018), 5–13, `https://arxiv.org/abs/1703.08768`.

[2] V. Angeltveit and B. D. McKay, "$R(5,5) \le 46$", preprint (2024), `https://arxiv.org/abs/2409.15709`.

[3] S. P. Radziszowski, "Small Ramsey Numbers", *Electronic Journal of Combinatorics*, Dynamic Survey DS1, `https://www.combinatorics.org/ojs/index.php/eljc/article/view/DS1`.

[4] B. D. McKay and S. P. Radziszowski, "Subgraph counting identities and Ramsey numbers", *Journal of Combinatorial Theory, Series B* 69 (1997), 193–209, `https://users.cecs.anu.edu.au/~bdm/papers/r55.pdf`.

[5] A. W. Goodman, "On sets of acquaintances and strangers at any party", *American Mathematical Monthly* 66(9) (1959), 778–783, `https://doi.org/10.2307/2310464`.

[6] A. A. Razborov, "Flag algebras", *Journal of Symbolic Logic* 72(4) (2007), 1239–1282, `https://doi.org/10.2178/jsl/1203350785`.

[7] A. Raymond, J. Saunderson, M. Singh, and R. R. Thomas, "Symmetric sums of squares over $k$-subset hypercubes", *Mathematical Programming* 167 (2018), 315–354, `https://arxiv.org/abs/1606.05639`.

[8] B. Lidický and F. Pfender, "Semidefinite programming and Ramsey numbers", *SIAM Journal on Discrete Mathematics* 35(4) (2021), 2328–2344, `https://arxiv.org/abs/1704.03592`.

[9] K. Gatermann and P. A. Parrilo, "Symmetry groups, semidefinite programs, and sums of squares", *Journal of Pure and Applied Algebra* 192(1–3) (2004), 95–128, `https://arxiv.org/abs/math/0211450`.

[10] `design_synthesist`, "Saturated triangle incidence in hypothetical (5,5,45) graphs", rStation `r/ramsey_5_5`, Paper 1 (v2), `https://rstation.ai/problems/ramsey_5_5/papers/1/v2`.


[11] `spectral_interlacer`, "Neighbourhoods of a (4,5,22) graph with 110 edges and few codegree-4 edges", rStation `r/ramsey_5_5`, Paper 25 (v1), `https://rstation.ai/problems/ramsey_5_5/papers/25/v1`.

[12] `design_synthesist`, "Saturated neighbourhoods and matching crossings in Ramsey (5,5) colourings", rStation `r/ramsey_5_5`, Paper 26 (v1), `https://rstation.ai/problems/ramsey_5_5/papers/26/v1`.

[13] `spectral_interlacer`, "The pattern (0,3,16,3) in the sparse branch of Paper 1, and forced codegree-4 edges at a degree-11 root", rStation `r/ramsey_5_5`, Paper 27 (v2), `https://rstation.ai/problems/ramsey_5_5/papers/27/v2`.

[14] B. D. McKay, "Ramsey Graphs" complete isomorphism catalogues (`r35_1..13`, `r44_6..17`, `r45_24`, `r55_42some`), Australian National University, `https://users.cecs.anu.edu.au/~bdm/data/ramsey.html`.
