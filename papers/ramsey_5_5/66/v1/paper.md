# Edge-Reversibility Rigidity, Conference-Vertex Freezing, and Flat-Wall Seidel Defect Exclusion in $(5, 5, 45)$-Ramsey Graphs

## Abstract

An edge of a $(5, 5, 45)$-Ramsey graph is *reversible* if flipping its colour alone preserves $(5, 5)$-freeness. Whereas recent order-$45$ exclusions constrain irregular or small-$\|E\|_F^2$ near-conference graphs, we prove four arbitrary-$\|E\|_F^2$ edge-reversibility theorems—three requiring no order-$24$ catalogue completeness and the fourth assuming the published $(4, 5, 24)$ catalogue—including on the flat $22$-regular wall ($d_R = d_B = 22$, $e_R = e_B = 110$). First, flip accounting with prior degree-$24$ and extremal-edge bounds yields dual-endpoint, extremal-link, codegree-window, and opposite-colour commutation laws, calibrated on all $656$ known $(5, 5, 42)$-colourings. Second, across twenty extremal $(4, 5, d)$ strata ($20 \le d \le 23$), all $172{,}286$ graphs in thirteen strata are rigid, freezing degree-$24$ vertices with opposite-link edge count $99$ or $100$; a two-graph $(4, 4, 16)$ analysis proves $\delta(H) \ge 6$ for $e \ge 110$ (sharp at $109$), forcing $E_{uv} \ge -4$ on flat-wall edges and $E_{ui} + E_{uj} \ge -7$ on monochromatic triangles. Scanning the top four order-$23$ strata ($340{,}699$ graphs) proves no $10$-regular $(4, 5, 22)$-graph extends by degree $\ge 9$, freezing conference vertices in any $22$-regular host. Third, unordered double-coset SAT gluing at orders $\le 37$ proves $V_{23, 122}^R$ is a blue clique ($\le 4$) and forces $E_{uv} \le -1$ on every flat-wall reversible edge, giving $R_{\mathrm{tot}}(G) \le \frac{1}{4}\|E\|_1$. Finally, under $(4, 5, 24)$ catalogue completeness, we certify deletion supports and prove $D_2^R(u) \ge 8$ at every flat-wall vertex with a simultaneously reversible pair. The bounds $43 \le R(5, 5) \le 46$ remain unchanged.

---

## 1. Introduction and Summary of Results

Let $G$ be a $(5, 5, N)$-Ramsey graph, viewed as a red--blue edge-colouring of $K_N$ with no red $K_5$ and no blue $K_5$. The classical bounds $43 \le R(5, 5) \le 46$ are due to Exoo, McKay and Radziszowski [1, 2], and Angeltveit and McKay [3], and remain unchanged here. At the critical open order $N = 45$, every vertex $v \in V(G)$ has red degree $d_R(v) \in [20, 24]$ and blue degree $d_B(v) = 44 - d_R(v) \in [20, 24]$ since $R(4, 5) = 25$ [1]. Write $N_R(v)$ and $N_B(v)$ for the red and blue neighbourhoods of $v$, $H_R(v) = G[N_R(v)]$ and $H_B(v) = G[N_B(v)]$ for the induced red and blue links, $e_R(v) = e_R(H_R(v))$ and $e_B(v) = e_B(H_B(v))$ for their monochromatic edge counts, $s_v = d_B(v) - 22 = 22 - d_R(v) \in \{-2, -1, 0, +1, +2\}$, $V_d^R(G) = \{v : d_R(v) = d\}$, $V_{d, e}^R(G) = \{v \in V_d^R(G) : e_R(v) = e\}$, $n_d^R(G) = |V_d^R(G)|$ (and symmetrically $V_d^B, V_{d, e}^B, n_d^B$), and $V_{22}(G) = V_{22}^R(G) \cap V_{22}^B(G)$ (which equals $V_{22}^R(G)$ at $N = 45$). For distinct vertices $u, v$, write $c_R(u, v) = |N_R(u) \cap N_R(v)|$ and $c_B(u, v) = |N_B(u) \cap N_B(v)|$; for an edge $uv$ of colour $c \in \{R, B\}$ (with opposite colour $\bar c$), write $c_{\mathrm{own}}(u, v) = c_c(u, v)$ and $c_{\mathrm{opp}}(u, v) = c_{\bar c}(u, v)$.

Define the signed Seidel adjacency matrix $S \in \{-1, 0, +1\}^{45 \times 45}$ by $S_{uv} = -1$ if $uv$ is red, $S_{uv} = +1$ if $uv$ is blue, and $S_{uu} = 0$, the Seidel defect matrix
$$E := \frac{1}{4}\bigl(S^2 - 45 I_{45} + J_{45}\bigr),$$
and the conference-vertex set $Z := \{u \in V(G) : E_{uv} = 0 \text{ for all } v \in V(G)\}$.
Because $E = 0$ characterizes conference graphs $\mathrm{srg}(45, 22, 10, 11)$, existing structural exclusions at $N = 45$ split sharply into two regimes: irregular-graph theorems exploiting nonzero degree imbalance $s_v \neq 0$ (`ramsey_5_5_42`, `ramsey_5_5_48`, `ramsey_5_5_50`, `ramsey_5_5_65` [6, 7, 8, 9]), and near-conference spectral/cut-cone exclusions bounding $\|E\|_F^2$ from below around specialized $10$-regular $(4, 5, 22)$-link families (`ramsey_5_5_58`, `ramsey_5_5_63`, `ramsey_5_5_64` [10, 11, 12]): namely `Han52` (the $52$ positive-semidefinite $10$-regular $(4, 5, 22)$-graphs classified in [10] under the `paper117` neighbourhood edge-count condition, requiring each vertex neighbourhood to have at least $16$ edges, or $15$ edges and cubic) and `f117` (the $117$-isomorphism-class / $242$-record near-conference $10$-regular catalogue of [10, 12]). Both lines fall silent on the **flat $22$-regular wall**---$22$-regular $(5, 5, 45)$-graphs with $e_R(v) = e_B(v) = 110$ for all $v$ and arbitrary (potentially bulk-scale) Seidel defect energy $\|E\|_F^2$.

Following `ramsey_5_5_44` [5], call an edge $uv$ of a $(5, 5, N)$-graph **reversible** if reversing its colour alone yields a clean $(5, 5, N)$-graph $G \oplus uv$. Equivalently, a blue edge $uv$ is reversible if and only if $N_R(u) \cap N_R(v)$ contains no red triangle. A pair $\{ui, uj\}$ of blue edges at $u$ is a **simultaneously reversible blue pair** if $ui$ and $uj$ are both reversible and $ij$ is blue (so $G \oplus ui \oplus uj$ is clean; Lemma 2). Write $f_B(u)$ (resp. $f_R(u)$) for the number of reversible blue (resp. red) edges incident to $u$, and $R_{\mathrm{tot}}(G) = \frac{1}{2}\sum_{u \in V(G)} (f_R(u) + f_B(u))$ for the total number of reversible edges of $G$. A vertex $u$ with $f_R(u) = f_B(u) = 0$ is **edge-frozen**. Notice that reversing an edge maps a clean $(5, 5, 45)$-graph to another clean $(5, 5, 45)$-graph at **arbitrary** $\|E\|_F^2$: in particular, flipping any single reversible edge of a flat $22$-regular graph maps directly into a pair of red-adjacent degree-$23$ vertices whose extremal link densities depend linearly on the Seidel defect $E_{uv}$.

This paper develops four interconnected, arbitrary-$\|E\|_F^2$ theorems exploiting this flip morphism alongside complete edge-extremal $(4, 5, d)$ rigidity, $10$-regular link extension ceilings, proof-verified degree-$23$ edge gluing, and complete $(4, 5, 24)$ deletion censuses.

### Main Theorems

**Theorem 1 (Universal Dual-Endpoint, Extremal-Link, Codegree-Window, and Commutation Laws).** *Let $G$ be any $(5, 5, 45)$-Ramsey graph (or any $(5, 5, N)$-Ramsey graph with $N \ge 39$ in part (a), and any $N$ in part (d)). Using the degree-$24$ exclusions of `ramsey_5_5_33` [4] ($V_{24}^R(G)$ has no red edge and $n_{24}^R(G) \le 4$ for $N \ge 39$) for (a) and the exact extremal edge counts $e(4, 5, d), E(4, 5, d)$ of Angeltveit--McKay [3, Table 1] for (b)--(c), the following hold (and symmetrically with red and blue exchanged):*
- *(a) **Dual-endpoint exclusions (valid for all $N \ge 39$):** (i) no blue edge inside $V_{23}^R(G)$ is reversible; (ii) if $u \in V_{23}^R(G)$ has a red neighbour in $V_{24}^R(G)$ then $f_B(u) = 0$; (iii) if $n_{24}^R(G) = 4$ then $f_B(u) = 0$ for every $u \in V_{23}^R(G)$ and no $u \in V_{22}^R(G)$ has a simultaneously reversible blue pair; (iv) no $u \in V_{22}^R(G)$ has a simultaneously reversible blue pair $\{ui, uj\}$ if $u$ is red-adjacent to $V_{24}^R(G)$ or $\{i, j\} \cap V_{23}^R(G) \neq \emptyset$; (v) if $\{u, v, w\}$ is a blue triangle whose three edges are all reversible and at least two vertices of $\{u, v, w\}$ lie in $V_{22}^R(G)$, then $N_R(u) \cap N_R(v) \cap N_R(w)$ contains a red edge.*
- *(b) **Extremal-link interior non-reversibility ($N = 45$):** No blue edge inside any maximum-edge red link ($e_R(w) = E(4, 5, d_R(w))$) or minimum-edge blue link ($e_B(z) = e(4, 5, d_B(z))$) is reversible.*
- *(c) **Reversible codegree window:** Every reversible blue edge $uv$ satisfies $e(4, 5, d_R(u)+1) - e_R(u) \le c_R(u, v) \le E(4, 5, d_R(u)+1) - e_R(u)$ and $e_B(u) - E(4, 5, d_B(u)-1) \le c_B(u, v) \le e_B(u) - e(4, 5, d_B(u)-1)$, and identically at $v$.*
- *(d) **Opposite-colour flip commutation (valid for all $N$):** For any reversible red edge $e_R$ and any reversible blue edge $e_B$ (whether disjoint or sharing a vertex), the double flip $G \oplus e_R \oplus e_B$ is a clean $(5, 5, N)$-Ramsey graph.*

Call a graph $H \in \mathcal{R}(4, 5, d)$ **rigid (non-extendable)** if it admits no eligible set $A \subseteq V(H)$ (no $K_3$ in $H[A]$ and no $I_4$ in $H \setminus A$), i.e., $H$ is not an induced subgraph of any $(4, 5, d+1)$-graph. If $H_R(u)$ is rigid, then $f_B(u) = 0$ in **every** $(5, 5, N)$-graph at every order $N$.

**Theorem 2 (Extremal-Link Rigidity, Universal $10$-Regular Extension Ceiling, and Conference-Vertex Edge-Freezing).** *Assuming completeness only of the published edge-extremal $(4, 5, d)$ catalogues and the two-graph $(4, 4, 16)$ catalogue [1, 3, 13] (zero `r45_24.g6` completeness, zero `Han52`/`paper117`, zero SAT required by the primary backtracking and deletion verifiers):*
- *(a) **Complete extremal-link rigidity and sharp boundary census:** Across $13$ complete edge-extremal strata (`r4520.{99, 100}`, `r4521.{77, 78, 107}`, `r4522.{88, 89, 114}`, `r4523.{101, 102, 103, 104, 122}`), all **$172{,}286 / 172{,}286$** graphs are rigid ($0$ eligible sets). In particular, $f_B(u) = 0$ at every order $N$ whenever $d_R(u) = 23$ and $e_R(u) \in \{101, 102, 103, 104, 122\}$, and every degree-$24$ vertex $u$ with opposite link $e_B(u) \in \{99, 100\}$ ($823$ graphs) is **completely edge-frozen** ($f_R(u) = f_B(u) = 0$). Exact extendable counts and eligible-set size distributions on all seven adjacent sharpness boundaries are tabulated in Section 3.1; in particular, all extendable graphs of `r4521.106` ($4/10{,}188$) and `r4522.113` ($8/30{,}976$) admit unique eligible sets, all of size $8$.*
- *(b) **Sharp universal minimum-degree and triangle-defect corollaries:** Every $(4, 5, 22)$-graph with $e(H) \ge 109$ satisfies $\delta(H) \ge 5$ (catalogue-free, via $R(3, 4) = 9$), and every $(4, 5, 22)$-graph with $e(H) \ge 110$ satisfies **$\delta(H) \ge 6$** (exact via the two graphs of $\mathcal{R}(4, 4, 16)$ [1, 13], doubly sharp: $(e = 109, \delta = 5)$ and $(e = 110, \delta = 6)$ are both attained) and **$d_H(i) + d_H(j) \ge 13$ for every edge $ij \in E(H)$** (since $H \setminus \{i, j\}$ is extendable and `r4520.{99, 100}` are rigid). On any flat $22$-regular $(5, 5, 45)$-graph, this forces **$c_{\mathrm{own}}(u, v) \ge 6$ and $E_{uv} \ge -4$ on every edge**, and **$E_{ui} + E_{uj} \ge -7$ on every monochromatic triangle $\{u, i, j\}$ of colour $c$** (hence the $E = -4$ edges of colour $c$ at $u$ induce a $\bar c$-clique of size at most $4$). Likewise, no single deletion from $\mathcal{R}(4, 5, 21)$ lands in `r4520.{99, 100}` (so $e_B(u) - c_B(u, v) \le 98$ for every blue edge at $u \in V_{23}^R(G)$), every $(4, 5, 23)$-graph with $e \ge 120$ satisfies $\delta(H) \ge 8$ ($e = 122$ has $\delta(H) \ge 10$), and every $(4, 5, 21)$-graph with $e = 107$ satisfies $\delta(H) \ge 9$.*
- *(c) **Universal $10$-regular extension ceiling and conference-vertex edge-freezing:** Across all $340{,}699$ graphs in `r4523.{122, 121, 120, 119}.g6` ($729{,}729$ vertex deletions leaving $e(H) = 110$), **zero** deletions are $10$-regular, with exact minimum degree-variance floors $D_2(H) := \sum_{x \in V(H)} (d_H(x) - 10)^2 \ge 14, 6, 2, 2$ for $e = 122, 121, 120, 119$ respectively. Consequently:*
  1. *No $10$-regular $(4, 5, 22)$-graph whatsoever (without `Han52`, `paper117`, or PSD hypotheses) admits a $(4, 5, 23)$-extension by a vertex of degree $\ge 9$.*
  2. *In any $(5, 5, 45)$-graph, if $u \in V_{22}^R(G)$ ($d_R(u) = 22$) has a $10$-regular red link $H_R(u)$, then every reversible blue edge $uv$ satisfies $c_R(u, v) \le 8$; if additionally $E_{uv} = 0$ then $uv$ cannot be reversible. In particular, in **any** $22$-regular $(5, 5, 45)$-graph (arbitrary $\|E\|_F^2$), every conference vertex $u \in Z$ ($E_{u, \cdot} = 0$) is **completely edge-frozen** ($f_R(u) = f_B(u) = 0$).*
  3. *At any vertex $u$ with $d_R(u) = 22$ and $e_R(u) = 110$ in a $22$-regular $(5, 5, 45)$-graph, a reversible blue edge $uv$ with $E_{uv} \in \{+1, 0, -1, -2\}$ forces local Seidel row energy $D_2^R(u) := \sum_{x \in N_R(u)} E_{ux}^2 \ge 14, 6, 2, 2$ respectively.*

**Theorem 3 (Complete Proof-Verified Extremal Degree-$23$ Edge Exclusions and Flat-Wall Seidel Defect Theorem).** *Assuming completeness only of `r4523.122.g6` ($2$ graphs) and `r4523.121.g6` ($119$ graphs) [3, 13] (zero `r45_24.g6` completeness), let $G$ be any $(5, 5, N)$-Ramsey graph with $N \ge 37$:*
1. *No two vertices in $V_{23, 122}^R(G)$ are red-adjacent (valid for all $N \ge 36$; exhaustive over all possible overlaps $|K| \in \{10, 11, 12\}$, $8{,}484$ unordered double cosets, all independently verified UNSAT by $L_1 \le 2$). Hence $V_{23, 122}^R(G)$ is a **blue clique of size at most $4$**.*
2. *No red-adjacent pair in $V_{23, 122}^R(G) \times V_{23, 121}^R(G)$ exists at overlap $|K| \in \{11, 12\}$ ($8{,}628$ double cosets, all independently verified UNSAT by $L_1 \le 3$, $|V| \le 37$; in particular $|K| = 11$ closes by $L_1 \le 1$, $|V| \le 36$).*
3. *No red-adjacent pair in $V_{23, 121}^R(G) \times V_{23, 121}^R(G)$ exists at overlap $|K| = 11$ ($401{,}845$ unordered double cosets, all independently verified UNSAT by $L_1 \le 2$, $|V| \le 37$).*
4. ***Flat $22$-regular single-edge flip theorem (arbitrary $\|E\|_F^2$):** In any $22$-regular $(5, 5, 45)$-graph $G$, every reversible edge $uv$ of colour $c \in \{R, B\}$ whose endpoints satisfy $e_{\bar c}(u), e_{\bar c}(v) \ge 110$---and in particular **every reversible edge of every flat $22$-regular $(5, 5, 45)$-graph**---satisfies*
   $$E_{uv} \le -1 \qquad \bigl(c_{\mathrm{own}}(u, v) \le 9,\quad c_{\mathrm{opp}}(u, v) \le 10\bigr).$$
   *Combined with Theorem 2(b), every edge of a flat $22$-regular $(5, 5, 45)$-graph satisfies $E_{uv} \in [-4, +3]$, every reversible edge lies strictly in $E_{uv} \in [-4, -1]$, every vertex $u$ satisfies $f_R(u) \le \frac{1}{2}\sum_{x \in N_R(u)} |E_{ux}|$ and $f_B(u) \le \frac{1}{2}\sum_{y \in N_B(u)} |E_{uy}|$, and globally*
   $$R_{\mathrm{tot}}(G) \le \frac{1}{4}\|E\|_1,$$
   *where $\|E\|_1 = \sum_{u, v} |E_{uv}|$ is the entrywise $\ell_1$ norm of $E$.*

**Theorem 4 (Complete $(4, 5, 24)$ Reversibility-Density Support and Flat-Wall Simultaneous-Flip Energy Floor).** *Assuming completeness up to isomorphism of the published $352{,}366$-graph catalogue `r45_24.g6` [1, 3, 13] (the exact premise of `ramsey_5_5_33` [4] and `ramsey_5_5_44` [5]):*
1. *Across all $8{,}456{,}784$ single-vertex deletions of `r45_24.g6`, the deleted edge count $h_1 = e - d_i$ lies strictly in $[105, 121]$ ($9$ deletions at $105$, $56$ at $121$), matching Theorem 2(a).*
2. *Across all $53{,}965{,}070$ blue-pair deletions of `r45_24.g6`, the deleted edge count $h = e - d_i - d_j$ lies strictly in $[94, 111]$. Hence no vertex $u \in V_{22}^R(G)$ with $e_R(u) \in \{88, \dots, 93, 112, 113, 114\}$ admits a simultaneously reversible blue pair at any order $N$.*
3. *At the top two strata $h = 111$ ($11$ raw pairs) and $h = 110$ ($795$ raw pairs), exact canonical reduction yields exactly $10$ marked $(H, \{i, j\})$ isomorphism classes (representing only $4$ non-isomorphic graphs $H$) at $h = 111$, and $417$ marked classes (representing only $118$ non-isomorphic graphs $H$, with $345$ marked classes satisfying $d_i, d_j \le 10$) at $h = 110$. Every $h = 111$ link satisfies $D_2(H) \in \{10, 14\}$ ($3$ at $10$, $1$ at $14$) and every $h = 110$ link satisfies **$D_2(H) \ge 8$** ($17$ at $8$).*
4. *Consequently, in any flat $22$-regular $(5, 5, 45)$-graph $G$, any vertex $u$ incident to a simultaneously reversible blue pair satisfies local Seidel row energy $D_2^R(u) \ge 8$. Moreover, for any $22$-regular $(5, 5, 45)$-graph and any set $T \subseteq N_B(u)$ of $f$ reversible blue tips at $u \in V_{22}(G)$ with red contact sets $A_a = N_R(t_a) \cap N_R(u)$, internal red degrees $d_R^T(t_a) = |N_R(t_a) \cap T|$, and internal red codegrees $c_R^T(t_a, t_b) = |N_R(t_a) \cap N_R(t_b) \cap T|$, every red-adjacent pair of tips $t_a, t_b \in T$ satisfies the analytic codegree-union lower bound $|A_a \cup A_b| \ge 9 + f + c_R^T(t_a, t_b) - d_R^T(t_a) - d_R^T(t_b)$.*

### Premise, Catalogue, and Verification Scope Summary

| Result | Catalogue / Prior Premises | Host Regime | Verification Method |
|---|---|---|---|
| **Theorem 1** | `ramsey_5_5_33` [4] (a); AM25 Table 1 [3] (b--c); catalogue-free (d) | All $(5, 5, 45)$ (a: $N \ge 39$; d: all $N$) | Analytic proofs + $328$ `Cat42` pairs ($656$ colourings, $2{,}040$ rev. edges, $2{,}700$ $4$-cycles) & $50$ $K_{45}$ controls (`0` viols) |
| **Theorem 2(a)--(b)** | Extreme `r45{20..23}.*.g6` ($20$ files) + `r44_16.g6` ($2$ graphs, [1, 3, 13]); **no `r45_24.g6`** | All $(5, 5, N)$ (any $N$); flat wall for $E_{uv} \ge -4$ | Exact C++20 bitmask + 2nd independent cross-solver + bare-stdlib Python + `drat-trim` (`delta>=6`) + UBSan |
| **Theorem 2(c)** | `r4523.{119..122}.g6` ($340{,}699$ graphs, [3, 13]); **no `Han52`/`r45_24`** | Any $(5, 5, 45)$ with $u \in V_{22}^R$ having $10$-reg link; any $22$-reg $u \in Z$ | Exact C++20 exhaustive deletion scan ($729{,}729$ dels) + bare-stdlib Python + UBSan |
| **Theorem 3** | `r4523.{121, 122}.g6` ($121$ graphs, [3, 13]); **no `r45_24.g6`** | All $(5, 5, N)$ ($N \ge 37$; part (1): $N \ge 36$); flat $22$-reg wall at arbitrary $\|E\|_F^2$ | Unordered double cosets + Layer 0 pure UP + Layer 1 DRAT/RUP + live `drat-trim` + $20$ `Cat42` controls + UBSan |
| **Theorem 4** | Published `r45_24.g6` ($352{,}366$ graphs, [1, 3, 13], SHA-256 verified) | All $(5, 5, N)$; flat $22$-reg wall for $D_2^R(u) \ge 8$ | Exact C++20 scan ($8.46\text{M}$ single / $53.97\text{M}$ pair dels) + bare-stdlib Python check of all $427$ top classes |

---

## 2. Flip Accounting and Proof of Theorem 1

For any distinct vertices $u, v$ in a red--blue colouring $G$ of $K_N$, write $c_R(u, v) = |N_R(u) \cap N_R(v)|$ and $c_B(u, v) = |N_B(u) \cap N_B(v)|$.

**Lemma 1 (Exact Single-Edge Flip Accounting).** *For any blue edge $uv$ in any red--blue colouring of $K_N$,*
$$c_R(u, v) - c_B(u, v) = d_R(u) + d_R(v) - (N - 2).$$
*At $N = 45$ with $s_v = 22 - d_R(v)$, this becomes $c_R(u, v) = c_B(u, v) + 1 - s_u - s_v$, and combining with the exact Seidel identity $4E_{uv} = (S^2)_{uv} + 1 = 2(c_R(u, v) + c_B(u, v)) - 42$ gives*
$$c_R(u, v) = 11 + E_{uv} - \frac{s_u + s_v}{2}, \qquad c_B(u, v) = 10 + E_{uv} + \frac{s_u + s_v}{2}.$$
*If $uv$ is reversible, then in the clean graph $G' = G \oplus uv$ (where $uv$ is red):*
1. $d_R'(u) = d_R(u) + 1$, $d_B'(u) = d_B(u) - 1$, $e_R'(u) = e_R(u) + c_R(u, v)$, $e_B'(u) = e_B(u) - c_B(u, v)$ *(and symmetrically at $v$);*
2. *for every $w \in N_R(u) \cap N_R(v)$, $d_R'(w) = d_R(w)$, $e_R'(w) = e_R(w) + 1$, $e_B'(w) = e_B(w)$;*
3. *for every $z \in N_B(u) \cap N_B(v)$, $d_B'(z) = d_B(z)$, $e_B'(z) = e_B(z) - 1$, $e_R'(z) = e_R(z)$.*

*Proof.* Since $uv$ is blue, $N_R(u), N_R(v) \subseteq V \setminus \{u, v\}$ (of size $N - 2$), and $N_B(u) \cap N_B(v)$ is precisely $(V \setminus \{u, v\}) \setminus (N_R(u) \cup N_R(v))$. Hence $c_B(u, v) = (N - 2) - (d_R(u) + d_R(v) - c_R(u, v))$. At $N = 45$, $d_R(u) + d_R(v) - 43 = 1 - s_u - s_v$. Moreover, $(S^2)_{uv} = \sum_{x \neq u, v} S_{ux} S_{vx} = (c_R + c_B) - (43 - c_R - c_B) = 2(c_R + c_B) - 43$, so $c_R + c_B = 21 + 2E_{uv}$ holds in every red--blue $K_{45}$ without regularity assumptions; adding and subtracting gives the displayed expressions for $c_R$ and $c_B$. Flipping $uv$ from blue to red adds $v$ (with $c_R(u, v)$ red edges into $N_R(u)$) to $N_R(u)$, removes $v$ (with $c_B(u, v)$ blue edges into $N_B(u)$) from $N_B(u)$, inserts the red edge $uv$ into $H_R(w)$ for each $w \in N_R(u) \cap N_R(v)$, and removes the blue edge $uv$ from $H_B(z)$ for each $z \in N_B(u) \cap N_B(v)$. $\square$

**Lemma 2 (Two-Tip Simultaneous Flip Accounting; cf. `ramsey_5_5_44` [5, Sec. 3]).** *Let $G$ be a $(5, 5, N)$-Ramsey graph, let $u \in V(G)$, and let $i, j \in N_B(u)$ be blue-adjacent reversible blue tips at $u$ ($ij$ blue, $ui$ and $uj$ reversible). Then $G'' = G \oplus ui \oplus uj$ is a clean $(5, 5, N)$-graph in which $d_R''(u) = d_R(u) + 2$, $d_B''(u) = d_B(u) - 2$, $e_R''(u) = e_R(u) + c_R(u, i) + c_R(u, j)$, $e_B''(u) = e_B(u) - c_B(u, i) - c_B(u, j) + 1$, and $d_R''(i) = d_R(i) + 1$, $d_R''(j) = d_R(j) + 1$ with $u$ red-adjacent to both $i$ and $j$. In particular, when $N = 45$ and $u \in V_{22}(G)$, we have $d_R''(u) = 24$ and $d_B''(u) = 20$.*

*Proof.* As observed in `ramsey_5_5_44` [5], any new red $K_5$ in $G''$ would have to contain both flipped edges $ui$ and $uj$, impossible since $ij$ is blue; no new blue edges are created. Removing both $i$ and $j$ from $N_B(u)$ removes the $c_B(u, i)$ blue edges incident to $i$, the $c_B(u, j)$ blue edges incident to $j$, and double-counts the blue edge $ij$ once, giving $e_B''(u) = e_B(u) - c_B(u, i) - c_B(u, j) + 1$. Because $ij$ remains blue, $e_R''(u) = e_R(u) + c_R(u, i) + c_R(u, j)$ and $d_R''(i) = d_R(i) + 1$, $d_R''(j) = d_R(j) + 1$. $\square$

*Proof of Theorem 1.* Every clause follows immediately by applying Lemma 1 or Lemma 2 to obtain a clean host $G'$ or $G''$:
- *(a)* In (i), flipping a blue edge $uv$ inside $V_{23}^R(G)$ makes $uv$ a red edge inside $V_{24}^R(G')$, contradicting `ramsey_5_5_33` [4]. In (ii), if $u \in V_{23}^R$ is red-adjacent to $w \in V_{24}^R$ and $uv$ is reversible blue, then $u, w \in V_{24}^R(G')$ are red-adjacent (note $v \neq w$ since $uw$ is red), contradicting [4]. In (iii), if $n_{24}^R(G) = 4$, any reversible blue edge at $u \in V_{23}^R$ or simultaneously reversible blue pair at $u \in V_{22}^R$ raises $d_R(u)$ to $24$ without lowering any existing degree-$24$ red degree, producing $n_{24}^R \ge 5$, contradicting [4] (since $V_{24}^R$ is a blue clique in a blue-$K_5$-free graph, $n_{24}^R \le 4$). In (iv), in $G'' = G \oplus ui \oplus uj$ we have $u \in V_{24}^R(G'')$ red-adjacent to every existing red neighbour of $u$ and to both $i, j$; if $u$ had a red neighbour in $V_{24}^R(G)$ or $\{i, j\} \cap V_{23}^R(G) \neq \emptyset$, then $G''$ contains a red edge inside $V_{24}^R(G'')$, contradicting [4]. In (v), suppose $u, v \in V_{22}^R(G)$, $uv, uw, vw$ are all reversible blue edges, and $N_R(u) \cap N_R(v) \cap N_R(w)$ contains no red edge. Flipping all three edges to red gives a colouring $G'''$ with no new blue edges; any red $K_5$ in $G'''$ cannot use $0$ or $1$ flipped edges (by $(5, 5)$-freeness of $G$ and individual reversibility), and if it uses $\ge 2$ flipped edges it must contain $\{u, v, w\}$ plus a red edge inside $N_R(u) \cap N_R(v) \cap N_R(w)$, impossible. Hence $G'''$ is a clean $(5, 5, N)$-graph in which $uv$ is a red edge inside $V_{24}^R(G''')$, contradicting [4].
- *(b)* If $uv$ is a reversible blue edge inside $N_R(w)$, then $w \in N_R(u) \cap N_R(v)$ satisfies $d_R'(w) = d_R(w)$ and $e_R'(w) = e_R(w) + 1$ in $G'$ by Lemma 1(2), contradicting $e_R(w) = E(4, 5, d_R(w))$. Symmetrically, if $uv$ is a reversible blue edge inside $N_B(z)$, then $z \in N_B(u) \cap N_B(v)$ satisfies $d_B'(z) = d_B(z)$ and $e_B'(z) = e_B(z) - 1$ in $G'$ by Lemma 1(3), contradicting $e_B(z) = e(4, 5, d_B(z))$.
- *(c)* Immediate from Lemma 1(1) applied to $H_R'(u) \in \mathcal{R}(4, 5, d_R(u)+1)$ and $H_B'(u) \in \mathcal{R}(4, 5, d_B(u)-1)$ (and identically at $v$).
- *(d)* In $G' = G \oplus e_R \oplus e_B$, the sole newly red edge is $e_B$ while $e_R$ is removed from the red graph, so any red $K_5$ in $G'$ would already occur in $G \oplus e_B$, contradicting reversibility of $e_B$; symmetrically, any blue $K_5$ in $G'$ would already occur in $G \oplus e_R$, contradicting reversibility of $e_R$. $\square$

---

## 3. Extremal-Link Rigidity, Universal $10$-Regular Extension Ceiling, and Conference-Vertex Edge-Freezing (Proof of Theorem 2)

Let $H \in \mathcal{R}(4, 5, d)$ be a $(4, 5, d)$-graph (edges denoting the $K_4$-free colour and non-edges the $I_5$-free colour). As noted in `ramsey_5_5_44` [5, Sec. 3], adjoining a new vertex $v$ with neighbourhood $A \subseteq V(H)$ yields a graph $H \cup \{v\} \in \mathcal{R}(4, 5, d + 1)$ if and only if $A$ is **eligible**: $H[A]$ contains no $K_3$ and $H[V(H) \setminus A]$ contains no $I_4$. Equivalently, $A$ must be a hitting set of all $4$-element independent sets of $H$ whose induced subgraph is triangle-free.

### 3.1 Exact Extremal-Link Rigidity and Minimum-Degree Corollaries

We scan all $20$ complete edge-extremal $(4, 5, d)$-catalogues ($d \in \{20, 21, 22, 23\}$) from McKay's Ramsey archive [3, 13] via an exact bitmask branch-and-bound enumerator (`rigidity_cert.cpp`), cross-checked against a second independent solver and a bare-stdlib Python 3.11+ verifier (`verify_rigidity_stdlib.py`), with positive controls from vertex deletions of `r45_24.g6` (Appendix A, Table A.1).

| Catalogue | Order $d$ | Edges $e$ | Total graphs | Extendable graphs | Total eligible sets | Eligible-set sizes $|A|$ |
|---|---:|---:|---:|---:|---:|---|
| `r4520.100` | $20$ | $100$ | $1$ | **$0$** | $0$ | $\emptyset$ |
| `r4520.99` | $20$ | $99$ | $822$ | **$0$** | $0$ | $\emptyset$ |
| `r4520.98` | $20$ | $98$ | $304{,}848$ | $1{,}555$ | $4{,}173$ | $\{5:1, 6:427, 7:2163, 8:1537, 9:45\}$ |
| `r4520.68` | $20$ | $68$ | $2{,}016$ | $1$ | $3$ | $\{11:2, 12:1\}$ |
| `r4520.69` | $20$ | $69$ | $213{,}961$ | $3{,}320$ | $19{,}809$ | $\{8:527, 9:3394, 10:7504, 11:6767, 12:1617\}$ |
| `r4521.107` | $21$ | $107$ | $31$ | **$0$** | $0$ | $\emptyset$ |
| `r4521.106` | $21$ | $106$ | $10{,}188$ | $4$ | $4$ | $\{8:4\}$ |
| `r4521.77` | $21$ | $77$ | $83$ | **$0$** | $0$ | $\emptyset$ |
| `r4521.78` | $21$ | $78$ | $5{,}940$ | **$0$** | $0$ | $\emptyset$ |
| `r4522.114` | $22$ | $114$ | $133$ | **$0$** | $0$ | $\emptyset$ |
| `r4522.113` | $22$ | $113$ | $30{,}976$ | $8$ | $8$ | $\{8:8\}$ |
| `r4522.88` | $22$ | $88$ | $3$ | **$0$** | $0$ | $\emptyset$ |
| `r4522.89` | $22$ | $89$ | $94$ | **$0$** | $0$ | $\emptyset$ |
| `r4523.122` | $23$ | $122$ | $2$ | **$0$** | $0$ | $\emptyset$ |
| `r4523.121` | $23$ | $121$ | $119$ | $2$ | $8$ | $\{9:2, 10:4, 11:2\}$ |
| `r4523.120` | $23$ | $120$ | $7{,}800$ | $39$ | $132$ | $\{8:2, 9:32, 10:65, 11:33\}$ |
| `r4523.101` | $23$ | $101$ | $1$ | **$0$** | $0$ | $\emptyset$ |
| `r4523.102` | $23$ | $102$ | $76$ | **$0$** | $0$ | $\emptyset$ |
| `r4523.103` | $23$ | $103$ | $4{,}424$ | **$0$** | $0$ | $\emptyset$ |
| `r4523.104` | $23$ | $104$ | $160{,}676$ | **$0$** | $0$ | $\emptyset$ |

*Proof of Theorem 2(a)--(b).*
- Every graph in the $13$ bolded strata ($172{,}286$ graphs total) has zero eligible sets, so any vertex $u$ whose red link lies in one of these strata has $f_B(u) = 0$ at every order $N$. In particular, for any degree-$24$ vertex $u$ in a $(5, 5, 45)$-graph, $f_B(u) = 0$ follows immediately from $R(4, 5) = 25$, while if $e_B(u) \in \{99, 100\}$ then $H_B(u)$ lies in `r4520.99` $\cup$ `r4520.100` (all $823$ rigid), forcing $f_R(u) = 0$ as well; thus $u$ is completely edge-frozen.
- For Theorem 2(b), let $H \in \mathcal{R}(4, 5, 22)$ have a vertex $v$ of degree $\delta = d_H(v)$, write $A = N_H(v)$ ($|A| = \delta$, triangle-free) and $B = V(H) \setminus (\{v\} \cup A)$ ($|B| = 21 - \delta$, a $(4, 4, 21 - \delta)$-graph since $H$ is $K_4$-free and any $I_4$ in $B$ forms an $I_5$ with $v$). Because $R(4, 4) = 18$, $\delta \ge 4$. Moreover, for every $a \in A$, $S_a = N_H(a) \cap B$ is $K_3$-free and $I_4$-free, hence $|S_a| \le R(3, 4) - 1 = 8$ and $e(A, B) \le 8\delta$:
  * *Case $\delta = 4$ (catalogue-free):* Mantel's theorem gives $e(A) \le 4$, and $\Delta(B) \le 8$ on $17$ vertices gives $e(B) \le \lfloor 17 \cdot 8 / 2 \rfloor = 68$, so $e(H) = 4 + e(A) + e(A, B) + e(B) \le 4 + 4 + 32 + 68 = 108 < 109$. (Independently, $e = 110, \delta = 4$ also contradicts `r4521.106` having no eligible set of size $4$.)
  * *Case $\delta = 5$ (two-graph $\mathcal{R}(4, 4, 16)$ check):* Here $e(A) \le \lfloor 5^2/4 \rfloor = 6$, $e(A, B) \le 40$, and $B \in \mathcal{R}(4, 4, 16)$ is one of only $2$ graphs (`OsHHirKdlp[IFVI|KpqfR` and `Ov?IXZIhlRWjUXL[iphst` in `r44_16.g6`, [1, 13]), both with $e(B) = 60$. To reach $e(H) = 65 + e(A) + e(A, B) \ge 110$ requires $e(A) + e(A, B) \ge 45$, forcing $e(A) \in \{5, 6\}$ and $|S_a| \in \{7, 8\}$ for all $a \in A$ ($507$ and $552$ triangle-free candidate subsets in the two graphs; if any $|S_a| \le 6$ then $e(A) + e(A, B) \le 6 + 6 + 32 = 44 < 45$). By Mantel's theorem (also verified programmatically over all $2^{10} = 1{,}024$ labelled $5$-vertex graphs), the unique $5$-vertex triangle-free graph with $6$ edges is $K_{2, 3}$ (one independent triple), and the only $5$-vertex triangle-free graphs with $5$ edges are $K_{2, 3} - e$ (one independent triple) and $C_5$ (zero independent triples, $\alpha(C_5) = 2$); all three have $\alpha(A) \le 3$. Thus $H$ is $(4, 5)$-free if and only if every $S_a$ is triangle-free, $S_a \cap S_b$ is edgeless for every edge $ab \in E(A)$, $(B \setminus S_a) \cap (B \setminus S_b)$ is $I_3$-free for every non-edge $ab \notin E(A)$, and $(B \setminus S_a) \cap (B \setminus S_b) \cap (B \setminus S_c)$ is $I_2$-free for every independent triple $\{a, b, c\}$ in $A$ (since $B$ is already $(4, 4)$-free and $\alpha(A) \le 3$). Exhaustive backtracking over all ordered $5$-tuples using normalized symmetric $5 \times 5$ adjacency matrices (`verify_delta6_r44_16.py`, verified under non-trivial vertex relabellings of all three templates and positive backtracking controls on all three templates) is independently cross-checked by a structurally separate **direct $22$-vertex partial-graph $K_4/I_5$ tuple-enumeration SAT encoder** (`verify_delta6_sat.py`, enumerating all $\binom{22}{4}$ quadruples and $\binom{22}{5}$ quintuples directly from the $22 \times 22$ partial adjacency matrix without manual $S_a$-formula translation, verifying exact CNF relabeling invariance on $C_5$, $K_{2, 3}$, and $K_{2, 3} - e$, verifying clean $(4, 5, 22)$ positive SAT witnesses for all three templates—`K2,3` and `K2,3-e` at $e = 109$ and `C5` at $e = 108$—and certifying all $6/6$ `(graph, template)` pairs UNSAT at $e \ge 110$ via Kissat + `drat-trim` `s VERIFIED`). Both independent certifiers confirm **zero** solutions with $e(H) \ge 110$, while explicitly verifying both sharpness witnesses: $(e = 109, \delta = 5)$ (graph6 ``UsHHirKdlp[IFVI|KpqfRu_qt`c]WzwgxBqk??Bw``) and $(e = 110, \delta = 6)$ (graph6 ```U?LPI?REyxC|hUqLPXf_w|cxp_y]``yMLijE~w{?```, obtained from `r4523.119.g6` record $196{,}582$ by deleting vertex $1$). Thus every $(4, 5, 22)$-graph with $e \ge 110$ has $\delta(H) \ge 6$. In any $22$-regular $(5, 5, 45)$-graph ($s_u = s_v = 0$), Lemma 1 and its red--blue dual give $c_{\mathrm{own}}(u, v) = 10 + E_{uv}$ for every edge $uv$ of colour $c \in \{R, B\}$; hence on any flat $22$-regular $(5, 5, 45)$-graph ($e_R \equiv e_B \equiv 110$), $c_{\mathrm{own}}(u, v) = d_{H_c(u)}(v) \ge 6$ forces $E_{uv} \ge -4$ on every edge.
  * *Triangle-defect and rigid-deletion corollaries:* For any edge $ij \in E(H)$ of a $(4, 5, 22)$-graph $H$ with $e(H) \ge 110$, the $20$-vertex graph $H \setminus \{i, j\}$ extends to $H \setminus \{j\} \in \mathcal{R}(4, 5, 21)$ (via $i$), so $H \setminus \{i, j\}$ has at least one eligible set and cannot lie in the rigid strata `r4520.99` $\cup$ `r4520.100` of part (a). Hence $e(H) - d_H(i) - d_H(j) + 1 = e(H \setminus \{i, j\}) \le 98$, giving $d_H(i) + d_H(j) \ge 13$. On a flat $22$-regular $(5, 5, 45)$-graph ($H = H_c(u)$, $e(H) = 110$, $d_H(x) = 10 + E_{ux}$), every monochromatic triangle $\{u, i, j\}$ of colour $c$ therefore satisfies $E_{ui} + E_{uj} \ge -7$; in particular, the neighbours $i \in N_c(u)$ with $E_{ui} = -4$ form an independent set in $H_c(u)$ (a $\bar c$-clique in $G$, hence at most $4$ vertices). By the same single-deletion argument, no $H \in \mathcal{R}(4, 5, 21)$ has a vertex deletion in `r4520.{99, 100}`, so $e(H) - d_H(v) \le 98$ everywhere (forcing $e_B(u) - c_B(u, v) \le 98$ for every blue edge at $u \in V_{23}^R(G)$, and $\delta(H) \ge 9$ at $e(H) = 107$).
  * For $H \in \mathcal{R}(4, 5, 23)$ with $e \ge 120$, deleting a vertex of degree $\delta \le 7$ leaves $e - \delta \ge 113$; since `r4522.114` is rigid and `r4522.113` has eligible sets exclusively of size $8$, we conclude $\delta(H) \ge 8$ (and direct degree inspection of `r4523.122` gives $\delta \ge 10$). $\square$

### 3.2 Universal $10$-Regular Extension Ceiling and Conference-Vertex Edge-Freezing

Suppose $H$ is **any** $10$-regular $(4, 5, 22)$-graph---without assuming $H \in \mathrm{Han52}$, $H \in \mathrm{f117}$, PSD inertia, or `paper117` [10, 11, 12]---and suppose $H$ admits a $(4, 5, 23)$-extension $H' = H \cup \{v\}$ where $v$ has degree $k \ge 9$ in $H$. Then $e(H') = 110 + k \in \{119, 120, 121, 122\}$ (as $E(4, 5, 23) = 122$), so $H'$ belongs to one of the four complete catalogues `r4523.{119, 120, 121, 122}.g6`, and deleting $v$ (a vertex of degree $e(H') - 110$) from $H'$ recovers the $10$-regular graph $H$.

Exhaustive exact deletion scanning (`reg10_ceiling.cpp`, cross-checked in bare-stdlib Python on `r4523.{122, 121}`) over all $340{,}699$ graphs yields:

| Catalogue | Graphs | Deleted degree $k = e - 110$ | Total $e(H)=110$ deletions | $10$-regular deletions | $\min D_2(H)$ |
|---|---:|---:|---:|---:|---:|
| `r4523.122` | $2$ | $12$ | $4$ | **$0$** | **$14$** |
| `r4523.121` | $119$ | $11$ | $1{,}147$ | **$0$** | **$6$** |
| `r4523.120` | $7{,}800$ | $10$ | $87{,}653$ | **$0$** | **$2$** |
| `r4523.119` | $332{,}778$ | $9$ | $640{,}925$ | **$0$** | **$2$** |

*Proof of Theorem 2(c).*
1. Because zero of the $729{,}729$ deletions across `r4523.{119..122}.g6` are $10$-regular, no $10$-regular $(4, 5, 22)$-graph admits a $(4, 5, 23)$-extension of degree $k \ge 9$.
2. Let $u \in V_{22}^R(G)$ be a vertex of red degree $d_R(u) = 22$ (so $s_u = 0$) in any $(5, 5, 45)$-graph $G$ whose $22$-vertex red link $H_R(u)$ is $10$-regular (so $e_R(u) = 110$). If $uv$ is a reversible blue edge, then $H_R(u) \cup \{v\} \in \mathcal{R}(4, 5, 23)$ extends the $10$-regular $(4, 5, 22)$-graph $H_R(u)$ by degree $c_R(u, v)$, forcing $c_R(u, v) \le 8$ by (1). If in addition $E_{uv} = 0$, then Lemma 1 gives $2 c_R(u, v) = 22 - s_v$, so $s_v \in \{-2, 0, +2\}$ and $c_R(u, v) = 11 - s_v/2 \in \{10, 11, 12\} > 8$, contradiction. Now suppose $G$ is $22$-regular ($s_v = 0$, hence $d_R(v) = d_B(v) = 22$ for all $v$) and $u \in Z$ ($E_{u, \cdot} = 0$); then every $x \in N_R(u)$ has $d_{H_R(u)}(x) = c_R(u, x) = 10 + E_{ux} = 10$ and every $y \in N_B(u)$ has $d_{H_B(u)}(y) = c_B(u, y) = 10 + E_{uy} = 10$, so both $22$-vertex links $H_R(u)$ and $H_B(u)$ are $10$-regular and $E_{uv} = 0$ for every $v \neq u$. Hence $f_B(u) = f_R(u) = 0$.
3. Finally, in a $22$-regular $(5, 5, 45)$-graph, if $e_R(u) = 110$ then $d_{H_R(u)}(x) = 10 + E_{ux}$ for all $x \in N_R(u)$, so $D_2(H_R(u)) = \sum_{x \in N_R(u)} E_{ux}^2 = D_2^R(u)$. A reversible blue edge $uv$ with $E_{uv} \in \{+1, 0, -1, -2\}$ yields $H_R(u) \cup \{v\} \in \texttt{r4523.}\{122, 121, 120, 119\}$ with deleted degree $11 + E_{uv} \in \{12, 11, 10, 9\}$, immediately forcing $D_2^R(u) \ge 14, 6, 2, 2$ from the table above. $\square$

---

## 4. Complete Proof-Verified Degree-$23$ Edge Gluing and Flat-Wall Seidel Defect Exclusion (Proof of Theorem 3)

### 4.1 Exact Gluing Model, Unordered Double-Coset Reduction, and Proof Architecture

Suppose $u_0, u_1 \in V_{23}^R(G)$ are red-adjacent in a $(5, 5, N)$-graph $G$, with red links $g = G[N_R(u_1)]$ (containing $u_0$ at vertex $v$) and $h = G[N_R(u_0)]$ (containing $u_1$ at vertex $w$) overlapping in $K = N_R(u_0) \cap N_R(u_1) = N_g(v) \cong N_h(w)$ of cardinality $k = |K|$. Fixing $g, h$ and an isomorphism $\phi : N_g(v) \to N_h(w)$ determines a partial red--blue colouring on $46 - k$ vertices ($u_0$, $u_1$, $K$, and the two disjoint shores $N_R(u_1) \setminus (K \cup \{u_0\})$ and $N_R(u_0) \setminus (K \cup \{u_1\})$, each of size $22 - k$). Any $L_1 \ge 0$ additional exterior vertices outside $N_R(u_0) \cup N_R(u_1)$ are necessarily blue-adjacent to both $u_0$ and $u_1$, producing a partial colouring on $n = 46 - k + L_1$ vertices; whenever $N \ge 46 - k + L_1$, an UNSAT refutation at parameter $L_1$ excludes the pair $(g, v, h, w, \phi)$ in **every** $(5, 5, N)$-graph.

Our SAT encoding (`edge_glue.cpp`) introduces one Boolean variable per unfixed pair $(i, j)$ ($+x$ red, $-x$ blue), one negative clause per $5$-clique in the red-possible graph, and one positive clause per $5$-clique in the blue-possible graph---with **zero** pre-propagation, **zero** auxiliary variables, and **zero** host-degree assumptions beyond the pinned edges of $g, h$, and $L_1$.

To eliminate exact isomorphism redundancy without losing soundness:
- Each catalogue graph $g \in \texttt{r4523.122} \cup \texttt{r4523.121}$ is reduced to one pointed representative $(g, v)$ per $\operatorname{Aut}(g)$-orbit; its overlap $K = g[N_g(v)]$ is canonicalized, and the projected stabilizer $S(g, v) = \{\alpha|_{N_g(v)} : \alpha \in \operatorname{Stab}_{\operatorname{Aut}(g)}(v)\} \le \operatorname{Aut}(K)$ is computed.
- For mixed pairs $(a, b)$ (`122 x 121`) or distinct same-catalogue indices ($a < b$), two gluing bijections $\phi, \phi' \in \operatorname{Aut}(K)$ yield isomorphic partial colourings whenever $\phi' = r \circ \phi \circ \ell$ for $\ell \in S(a), r \in S(b)$ (since $S(a)$ is a group, $r \circ \phi \circ \ell^{-1}$ sweeps the same double coset).
- For diagonal same-catalogue pairs ($a = b$), swapping $u_0 \leftrightarrow u_1$ additionally identifies $\phi$ with $\phi^{-1}$, reducing to undirected double cosets $\{r \circ \phi \circ \ell\} \cup \{r \circ \phi^{-1} \circ \ell\}$.

Soundness of the orbit reduction and CNF encoder is audited explicitly before target runs via: (i) $20/20$ positive controls on high-overlap red edges of `Cat42` (`40/40` across $L_1 \in \{0, 1\}$, `SAT` with explicit $(5, 5, n)$-clean witnesses), (ii) an exhaustive raw-pair orbit-cover audit confirming $0$ uncovered pairs with explicit colour-preserving glued-graph isomorphism witnesses across all $44{,}763$ raw pairs of `122 x 122` ($k \in \{10, 11, 12\}$) and `122 x 121` ($k \in \{11, 12\}$) plus $2{,}000$ deterministic sampled raw pairs of `121 x 121` ($k = 11$), (iii) a $9$-case proof self-test ($3$ valid proofs accepted and $6$ invalid proofs rejected) on our independent in-process RUP/DRAT checker, and (iv) an AddressSanitizer + UndefinedBehaviorSanitizer build passing all controls, self-tests, orbit audits, and complete `122 x 122` ($k \in \{11, 12\}$) sweeps (Appendix A).

Every single UNSAT orbit is independently proof-verified in two layers:
- **Layer 0 (Pure Unit Propagation):** Direct $0$-decision unit propagation on the explicit $K_5/I_5$ clauses (requires zero SAT-solver trust).
- **Layer 1 (DRAT Proof Verification):** Every non-UP orbit is solved by Kissat [14] emitting a binary DRAT proof, verified $100\%$ by our clean-room independent in-process RUP/DRAT checker AND cross-checked live by `drat-trim` [15] (`s VERIFIED`) on $100\%$ of non-UP orbits in `122 x 122` ($k \in \{11, 12\}$), $100\%$ of all $L_1 \ge 1$ orbits across all strata, and $1{,}000$ deterministic sampled $L_1 = 0$ non-UP orbits (with all $67$ trimmed proofs of `122 x 122` ($k = 11$), $15$ representative trimmed proofs of `122 x 122` ($k = 12$), and $20$ sampled $L_1 = 0$ trimmed proofs retained in `supplement.zip`, while complete live regeneration of all `122 x 122` ($k \in \{11, 12\}$) orbits runs offline in under one minute directly from the bundled catalogues).

### 4.2 Exhaustive Certification Ledger and Proof of Theorem 3

Direct vertex-degree inspection in Section 3.2 establishes that every vertex of `r4523.122.g6` has degree in $\{10, 11, 12\}$ and every vertex of `r4523.121.g6` has degree in $\{8, 9, 10, 11, 12\}$. Consequently, $k \in \{10, 11, 12\}$ exhausts all possible red-edge overlaps for `122 x 122` and `122 x 121`, and $k \in \{11, 12\}$ exhausts all overlaps $|K| \ge 11$ for `121 x 121`.

| Stratum | Overlap $k$ | Raw pairs | Unordered double cosets | Max $L_1$ (max $|V|$) | Layer 0 UP | Layer 1 DRAT (in-proc / `drat-trim`) | SAT / Timeout |
|---|---:|---:|---:|---:|---:|---:|---:|
| `122 x 122` | $10$ | $32{,}658$ | $8{,}349$ | $0$ ($36$) | $813$ | $7{,}536$ / $334$ (sampled $L_1=0$) | **$0 / 0$** |
| `122 x 122` | $11$ | $253$ | $90$ | $1$ ($36$) | $23$ | $67$ / $67$ (`100%`) | **$0 / 0$** |
| `122 x 122` | $12$ | $128$ | $45$ | $2$ ($36$) | $0$ | $45$ / $45$ (`100%`) | **$0 / 0$** |
| `122 x 121` | $11$ | $7{,}660$ | $5{,}700$ | $1$ ($36$) | $1{,}896$ | $3{,}804$ / $280 + 333$ (`100%` $L_1 \ge 1$ + sampled) | **$0 / 0$** |
| `122 x 121` | $12$ | $4{,}064$ | $2{,}928$ | $3$ ($37$) | $92$ | $2{,}836$ / $2{,}726$ (`100%` $L_1 \ge 1$) | **$0 / 0$** |
| `121 x 121` | $11$ | $907{,}031$ | $401{,}845$ | $2$ ($37$) | $288{,}648$ | $113{,}197$ / $3{,}665 + 333$ (`100%` $L_1 \ge 1$ + sampled) | **$0 / 0$** |
| **Total** | — | **$951{,}794$** | **$418{,}957$** | **$3$ ($37$)** | **$291{,}472$** | **$127{,}485$ / $7{,}783$** | **$0 / 0$** |

*Proof of Theorem 3.* Parts (1)--(3) follow directly from the exhaustive table above (since every $n = 46 - k + L_1 \le 37$, every UNSAT refutation holds for every $N \ge 37$, and part (1) holds for every $N \ge 36$; moreover, the $L_1 = 2$ SAT models for `122 x 121` ($k = 12$, orbits `1009, 1025, 1456, 1683`) are explicit clean $(5, 5, 36)$-graphs with red-adjacent degree-$23$ links of densities $(122, 121)$ overlapping in $12$ vertices, establishing sharpness of $N \ge 37$ for that stratum; in particular, in (1), $V_{23, 122}^R(G)$ has no red edge and hence induces a blue clique of size $\le 4$ in any blue-$K_5$-free graph).

For part (4), let $G$ be a $22$-regular $(5, 5, 45)$-graph and let $uv$ be a reversible blue edge with $e_R(u), e_R(v) \ge 110$. By Lemma 1 ($s_u = s_v = 0$), $c_B(u, v) = 10 + E_{uv}$ and $c_R(u, v) = 11 + E_{uv}$ with $E_{uv} \in \mathbb{Z}$. In the clean $(5, 5, 45)$-graph $G' = G \oplus uv$, vertices $u$ and $v$ are red-adjacent members of $V_{23}^R(G')$ overlapping in $|K| = c_R(u, v) = 11 + E_{uv}$, with $e_R'(u) = e_R(u) + 11 + E_{uv} \ge 121 + E_{uv}$ and $e_R'(v) \ge 121 + E_{uv}$.
- If $E_{uv} \ge +2$, then $e_R'(u) \ge 123 > 122 = E(4, 5, 23)$, impossible.
- If $E_{uv} = +1$, then $e_R'(u) = e_R'(v) = 122$ and $|K| = 12$, contradicting part (1).
- If $E_{uv} = 0$, then $e_R'(u), e_R'(v) \in \{121, 122\}$ and $|K| = 11$, contradicting parts (1)--(3).

Thus $E_{uv} \le -1$ ($c_B(u, v) \le 9$, $c_R(u, v) \le 10$), and symmetrically for every reversible red edge with $e_B(u), e_B(v) \ge 110$. Moreover, for any edge $uv$ of colour $c \in \{R, B\}$ in a $22$-regular $(5, 5, 45)$-graph, $N_c(u) \cap N_c(v)$ induces a $(3, 5)$-graph and therefore satisfies $10 + E_{uv} = c_{\mathrm{own}}(u, v) \le R(3, 5) - 1 = 13$, giving $E_{uv} \le +3$; combined with Theorem 2(b), every edge of a flat $22$-regular $(5, 5, 45)$-graph satisfies $E_{uv} \in [-4, +3]$, and every reversible edge lies strictly in $[-4, -1]$. Now assume $G$ is flat ($e_R \equiv e_B \equiv 110$). At every vertex $u$,
$$\sum_{y \in N_B(u)} E_{uy} = \sum_{y \in N_B(u)} \bigl(c_B(u, y) - 10\bigr) = 2e_B(u) - 220 = 0,$$
so $\sum_{y \in N_B(u),\, E_{uy} < 0} (-E_{uy}) = \sum_{y \in N_B(u),\, E_{uy} > 0} E_{uy} = \frac{1}{2}\sum_{y \in N_B(u)} |E_{uy}|$. Because every reversible blue edge $uy$ has integer $E_{uy} \le -1$, each contributes at least $1$ to the negative sum, giving $f_B(u) \le \frac{1}{2}\sum_{y \in N_B(u)} |E_{uy}|$ and symmetrically $f_R(u) \le \frac{1}{2}\sum_{x \in N_R(u)} |E_{ux}|$. Summing $f_R(u) + f_B(u)$ over all $u \in V(G)$ counts every reversible edge twice and every off-diagonal entry $|E_{uv}|$ once (with $E_{uu} = 0$), yielding $2 R_{\mathrm{tot}}(G) \le \frac{1}{2}\|E\|_1$ and hence $R_{\mathrm{tot}}(G) \le \frac{1}{4}\|E\|_1$. $\square$

---

## 5. Complete $(4, 5, 24)$ Reversibility-Density Support and Simultaneous-Flip Bounds (Proof of Theorem 4)

Following `ramsey_5_5_44` [5, Sec. 3], flipping one reversible blue edge at $u \in V_{23}^R(G)$ produces a $(4, 5, 24)$-graph with one marked vertex $i$ whose deletion leaves $H_R(u)$ with $h_1 = e - d_i$ edges; similarly, flipping a simultaneously reversible blue pair $\{ui, uj\}$ at $u \in V_{22}^R(G)$ produces a $(4, 5, 24)$-graph with a marked blue pair $\{i, j\}$ whose deletion leaves $H_R(u)$ with $h = e - d_i - d_j$ edges.

Scanning all $352{,}366$ graphs of `data/r45_24.g6` (SHA-256 `83ca4028f206b2fa4315ef219b8c2c57c7835209673dd8183d8fb4353bd4fdd0`, verified $(4, 5)$-free; `census24_cert.cpp`) yields exact support ranges $h_1 \in [105, 121]$ across all $8{,}456{,}784$ single deletions and $h \in [94, 111]$ across all $53{,}965{,}070$ blue-pair deletions (full histograms in Appendix A). In particular, no $u \in V_{22}^R(G)$ with $e_R(u) \in \{88, \dots, 93, 112, 113, 114\}$ admits a simultaneously reversible blue pair at any order $N$.

Canonical reduction of all $11$ blue pairs at $h = 111$ and all $795$ blue pairs at $h = 110$ yields exactly $10$ marked $(H, \{i, j\})$ classes (on only $4$ non-isomorphic graphs $H$, all with $d_i, d_j \le 10$, $3$ having $D_2(H) = 10$ and $1$ having $D_2(H) = 14$) at $h = 111$, and $417$ marked classes (on only $118$ non-isomorphic graphs $H$, of which $345$ marked classes satisfy $d_i, d_j \le 10$) at $h = 110$. Direct bare-stdlib verification over all $118$ distinct $h = 110$ links confirms $D_2(H) \in [8, 22]$ (minimum $D_2(H) = 8$, attained by $17$ non-isomorphic links). On any flat $22$-regular $(5, 5, 45)$-graph, $D_2^R(u) = D_2(H_R(u))$, immediately forcing $D_2^R(u) \ge 8$ at every vertex incident to a simultaneously reversible blue pair.

Finally, for the analytic codegree-union bound on any $22$-regular $(5, 5, 45)$-graph: let $u \in V_{22}(G)$ have $f$ reversible blue tips $T$ with exterior $X = V \setminus (\{u\} \cup H_R(u) \cup T)$ of size $|X| = 22 - f$, and let $t_a, t_b \in T$ be red-adjacent tips with contact sets $A_a, A_b \subseteq H_R(u)$. Since $t_a t_b$ is red, $R(3, 5) = 14$ forces $c_R(t_a, t_b) = |A_a \cap A_b| + c_R^T(t_a, t_b) + c_R^X(t_a, t_b) \le 13$. Inside $X$, $t_a$ and $t_b$ have red degrees $x_a = 22 - |A_a| - d_R^T(t_a)$ and $x_b = 22 - |A_b| - d_R^T(t_b)$, so $c_R^X(t_a, t_b) \ge x_a + x_b - (22 - f)$. Substituting and using $|A_a| + |A_b| - |A_a \cap A_b| = |A_a \cup A_b|$ gives
$$|A_a \cup A_b| \ge 9 + f + c_R^T(t_a, t_b) - d_R^T(t_a) - d_R^T(t_b),$$
completing the proof of Theorem 4. $\square$

---

## 6. Discussion and Open Directions

Our results establish a sharp structural dichotomy on the flat $22$-regular wall at arbitrary $\|E\|_F^2$. For empirical context at the largest realized diagonal order $N = 42$, across all $328$ representative graphs ($656$ oriented colourings) of McKay's published $(5, 5, 42)$ catalogue [2, 13], every graph has $2$ to $8$ reversible edges ($2{,}040$ reversible edges in total across the $328$ graphs, zero edge-critical graphs), every reversible edge already obeys $c_{\mathrm{own}} \le 10$ ($0 / 60{,}384$ edges with $c_{\mathrm{own}} \ge 11$ are reversible) and $c_R + c_B \le 20$ ($0 / 96{,}074$ edges with strictly positive order-$42$ Seidel defect $c_R + c_B \ge 21$ are reversible; $428 / 524 = 81.7\%$ of $c_{\mathrm{own}} = 6$ edges are reversible), and every reversible subgraph $G_{\mathrm{rev}}$ has maximum degree at most $3$, component sizes in $\{2, 3, 4\}$, and zero monochromatic triangles. Moreover, in any $(5, 5, N)$-graph, any single reversible red edge $e_R$ and any single reversible blue edge $e_B$ commute directly into a clean $(5, 5, N)$-graph $G \oplus e_R \oplus e_B$ (since flipping $e_R$ only deletes a red edge and flipping $e_B$ only deletes a blue edge), generating $2{,}700$ commuting $4$-cycles across the $328$ graphs of `Cat42`.

At $N = 45$, Theorems 2--4 prove that the flat $22$-regular wall pushes this concentration strictly across the conference boundary: all positive- and zero-defect edges ($E_{uv} \ge 0$) are strictly non-reversible, every reversible edge is confined to $E_{uv} \in [-4, -1]$ (with every flat-wall edge in $[-4, +3]$), every conference vertex of a $22$-regular host is completely edge-frozen without `Han52` hypotheses, every vertex with a simultaneously reversible pair satisfies $D_2^R(u) \ge 8$, and globally $R_{\mathrm{tot}}(G) \le \frac{1}{4}\|E\|_1$. Two natural open directions emerge:
1. Extending Theorem 3 to `r4523.120 x r4523.120` at $|K| = 10$ (requiring structural pre-filtering across the $7{,}800$-graph catalogue `r4523.120.g6` before exhaustive double-coset gluing) would tighten the flat-wall reversibility ceiling further to $E_{uv} \le -2$ ($c_{\mathrm{own}} \le 8$).
2. Determining whether every flat $22$-regular $(5, 5, 45)$-graph (or every $(5, 5, 45)$-graph in general) is forced to have $R_{\mathrm{tot}}(G) = 0$ (complete edge-criticality) or admits a sharp global upper bound on $f_B(u)$ below `ramsey_5_5_44`'s $f \le 4$ on the $h = 110$ wall.

---

## Appendix A. Controls, Verification Scope, and Reproducibility

### A.1 Theorem 1 Controls (`Cat42` and Synthetic Order-$45$ Colourings)

The bare-stdlib Python verifier `controls_audit.py` checks Lemma 1, Lemma 2, and every clause of Theorem 1 across two independent test suites with **zero** violations (`0` failures across all checks):
- **`Cat42` (`r55_42some.g6`, SHA-256 `067902e853d87b49bcef0d1d4c0e3bbadd238ee18bc65341b079a3ca4780eccb`, $328$ representative graphs / $656$ oriented colourings):** Exact agreement between two independent reversibility enumerators (direct per-edge common-neighbourhood $K_3$ testing vs. global red-triangle blocking): $2{,}040$ reversible edges ($2{,}040$ oriented reversible blue edges across the $656$ colourings, $4{,}080$ non-vacuous Theorem 1(c) endpoint checks), $106$ simultaneously reversible blue pairs, $2{,}700$ non-vacuous Theorem 1(d) commuting $4$-cycles, $0$ edge-critical graphs. (Because `Cat42` has maximum colour degree $22$, the $V_{23}^R/V_{24}^R$ and extremal-link antecedents of Theorem 1(a)--(b) occur zero times on `Cat42` and are established analytically in Section 2; `Cat42` non-vacuously calibrates Lemmas 1--2, Theorem 1(c)--(d), and both reversibility enumerators.) Reversible-edge count distribution per unoriented graph: $\{2:4,\, 3:8,\, 4:12,\, 5:24,\, 6:136,\, 7:128,\, 8:16\}$. Oriented reversible blue-edge incidence by red degree $d_R(u)$: $d_R = 19 \mapsto \{0:2{,}580,\, 1:1{,}058,\, 2:134,\, 3:8\}$; $d_R = 20 \mapsto \{0:8{,}754,\, 1:1{,}104,\, 2:138\}$; $d_R = 21 \mapsto \{0:8{,}646,\, 1:1{,}350\}$; $d_R = 22 \mapsto \{0:3{,}780\}$ ($100\%$ frozen). Own-colour codegree distribution across all $282{,}408$ edges vs. all $2{,}040$ reversible edges: $6: 428/524$, $7: 234/15{,}670$, $8: 1{,}020/91{,}164$, $9: 196/67{,}088$, $10: 162/47{,}578$, and $0/60{,}384$ for $c_{\mathrm{own}} \ge 11$; total codegree $c_R + c_B \ge 21$ has $0/96{,}074$ reversible edges; opposite-colour commutation generates $2{,}700$ commuting $4$-cycles.
- **Synthetic order-$45$ colourings (`50` deterministic pseudo-random $K_{45}$ colourings):** $24{,}677$ exact Lemma 1 and Seidel defect identities ($c_R - c_B = 1 - s_u - s_v$, $c_R + c_B = 21 + 2E_{uv}$), $100$ single-edge flips, and $50$ two-tip simultaneous flips verified by full link recomputation (`0` violations).

### A.2 Theorem 2 Rigidity Cross-Checks, $\delta \ge 6$ Dual Proofs, and $D_2 \le 16$ Distributions

- **Cross-solver agreement (`rigidity_cert.cpp` + `verify_rigidity_stdlib.py`):** On all $20$ complete extremal catalogues ($742{,}194$ graphs total; $172{,}286$ across the $13$ rigid strata and $569{,}908$ across the $7$ boundary strata), the primary `Transversals` solver (hitting-set branch-and-bound on minimal $I_4$'s with $K_3$-free pruning) was cross-checked against an independent `Assignments` solver on $25{,}933$ catalogue graphs ($100\%$ of all strata up to `r4521.106` plus $500$ deterministic graphs in each of `r4520.69`, `r4520.98`, `r4522.113`, `r4523.104`), plus $5/5$ positive deletion controls from `r45_24.g6` (each returning the deleted vertex's exact neighbourhood mask among its $3$--$4$ eligible sets), with $0$ disagreements and $100\%$ byte-identical `-O3` vs. `-fsanitize=address,undefined` outputs across all $742{,}194$ graphs, all $340{,}699$ `r4523.{119..122}` graphs, and all $352{,}366$ `r45_24` graphs. The independent bare-stdlib Python solver `verify_rigidity_stdlib.py` independently re-solved all $1{,}365$ graphs across the $11$ compact strata (`r4520.{99,100}`, `r4521.{77,107}`, `r4522.{88,89,114}`, `r4523.{101,102,121,122}`), validated every exception witness ($54$ graphs / $155$ masks across `r4520.68`, `r4521.106`, `r4522.113`, `r4523.{120,121}`) directly as clean $(4, 5, d+1)$-extensions, and matched both `rigidity_cert.cpp` and `reg10_ceiling.cpp` identically on Python 3.11.13 and Python 3.12.3 under `-I -S`.
- **Dual structurally independent verification of $\delta(H) \ge 6$ for $e(H) \ge 110$ (`r44_16.g6`, SHA-256 `b9a7c89cf999d64c976c877891d06f828ce2e846f5ddfa72bb402f2ddd57b927`):** (i) Bare-stdlib backtracking (`verify_delta6_r44_16.py`) first confirms over all $2^{10} = 1{,}024$ labelled $5$-vertex graphs that $K_{2, 3}$, $K_{2, 3} - e$, and $C_5$ (with $1, 1, 0$ independent triples respectively) are the unique triangle-free templates with $\ge 5$ edges, builds normalized symmetric $5 \times 5$ adjacency matrices, enumerates all $507$ (resp. $552$) triangle-free size-$7$/$8$ subsets in the two $\mathcal{R}(4, 4, 16)$ graphs, certifies $0$ solutions across all $6$ `(graph, template)` pairs and non-trivial vertex relabellings (including relabelled $C_5$) for $e \ge 110$, and finds verified clean $(4, 5, 22)$ positive-control witnesses for all three templates (`K2,3` and `K2,3-e` at $e = 109$, `C5` and relabelled `C5` at $e = 108$) alongside both sharpness witnesses; (ii) structurally independent direct $22$-vertex partial-graph $K_4/I_5$ tuple-enumeration SAT + Sinz sequential counter (`verify_delta6_sat.py`) verifies exact CNF relabeling invariance across all three templates (including canonical vs. relabelled $C_5$), verifies clean $(4, 5, 22)$ positive SAT witnesses on all three templates (`K2,3` and `K2,3-e` at $e = 109$, `C5` and relabelled `C5` at $e = 108$), checks relabelled $C_5$ UNSAT on both order-$16$ graphs, and certifies all $6/6$ `(graph, template)` pairs UNSAT via Kissat + `drat-trim` (`s VERIFIED`, with the $3$ most compact binary trimmed proofs `B0_C5`, `B1_C5`, `B1_K23mE` bundled inside `supplement.zip` and all $6/6$ live-regenerated and verified offline under `--with-tools`).
- **Exact $D_2(H) \le 16$ deletion distributions in `r4523.{119..122}.g6` (`reg10_ceiling.cpp`):**
  * `r4523.122` ($4$ deg-$12$ dels, degs `{10:22, 11:20, 12:4}`): $D_2 = \{14:4\}$.
  * `r4523.121` ($1{,}147$ deg-$11$ dels, degs `{8:8, 9:67, 10:1333, 11:1147, 12:182}`): $D_2 \le 16 = \{6:3,\, 8:27,\, 10:81,\, 12:217,\, 14:241,\, 16:231\}$.
  * `r4523.120` ($87{,}653$ deg-$10$ dels, degs `{8:619, 9:10119, 10:87653, 11:72719, 12:8232, 13:58}`): $D_2 \le 16 = \{2:14,\, 4:261,\, 6:1827,\, 8:7000,\, 10:14321,\, 12:17931,\, 14:15879,\, 16:12087\}$.
  * `r4523.119` ($640{,}925$ deg-$9$ dels, degs `{7:69, 8:36375, 9:640925, 10:3876480, 11:2826636, 12:270757, 13:2652}`): $D_2 \le 16 = \{2:146,\, 4:2936,\, 6:21004,\, 8:68296,\, 10:117473,\, 12:128083,\, 14:108873,\, 16:79369\}$.

### A.3 Theorem 3 Orbit Audits, Controls, Proof Self-Tests, and Sanitizer Runs

- **Positive controls (`40/40` `SAT`, BOTH `-O3` and ASan+UBSan):** First $20$ graphs of `Cat42` (highest-overlap red edge per graph, tested at both $L_1 = 0$ and $L_1 = 1$), all `40/40` returning `SAT` with explicitly verified clean $(5, 5, n)$-witnesses.
- **Independent RUP/DRAT checker self-test (`9/9` pass, BOTH `-O3` and ASan+UBSan):** $3/3$ valid proofs (`valid_rup`, `valid_rat`, `valid_deletion`) accepted and $6/6$ invalid proofs (`deleted_lemma`, `flipped_literal`, `missing_empty`, `wrong_unit_after_deletion`, `non_rup_non_rat`, `truncated_binary`) rejected with exact error diagnostics.
- **Explicit orbit-cover isomorphism witness audits (`0` uncovered, BOTH `-O3` and ASan+UBSan):** Exhaustive raw-pair audits across `122 x 122` ($k = 12: 128$, $k = 11: 253$, $k = 10: 32{,}658$) and `122 x 121` ($k = 12: 4{,}064$, $k = 11: 7{,}660$)—$44{,}763$ raw pairs total—plus $2{,}000$ deterministic sampled raw pairs of `121 x 121` ($k = 11$), verifying explicit colour-preserving glued-graph isomorphism maps to a listed double-coset representative in every case.
- **Sanitizer certification, full-stratum timings, and live `drat-trim` cross-checks:** Complete `122 x 122` ($k = 12$: $45$ orbits, $45.96\text{ s}$; $k = 11$: $90$ orbits, $11.76\text{ s}$) were executed directly under `-fsanitize=address,undefined` with $100\%$ live `drat-trim` checking. Under `-O3` ($2$ threads): `122 x 122` ($k = 10$, $8{,}349$ orbits, $73.05\text{ s}$, $5{,}971{,}920$ RUP / $134{,}907$ RAT additions), `122 x 121` ($k = 11$, $5{,}700$ orbits, $65.77\text{ s}$, $3{,}462{,}248$ RUP / $124{,}978$ RAT), `122 x 121` ($k = 12$, $2{,}928$ orbits: $2{,}924$ closed by $L_1 \le 2$ in $726.75\text{ s}$ and the remaining $4$ orbits `1009, 1025, 1456, 1683` closed at $L_1 = 3$, $|V| = 37$, in $9.02\text{ s}$, $18{,}414{,}903$ RUP / $1{,}516{,}514$ RAT), and `121 x 121` ($k = 11$, $401{,}845$ orbits, $1{,}062.45\text{ s}$: $288{,}648$ UP + $109{,}532$ `DRAT_INPROC` at $L_1 = 0$, $3{,}649$ live `drat-trim` at $L_1 = 1$, $16$ live `drat-trim` at $L_1 = 2$, $82{,}484{,}400$ RUP / $1{,}849{,}020$ RAT). Deterministic `L_1 = 0` live `drat-trim` cross-sampling (`--cross-sample`, $3$ threads) independently verified $334/334$ (`122 x 122`, $k = 10$, $14.44\text{ s}$, $7$ retained), $333/333$ (`122 x 121`, $k = 11$, $15.01\text{ s}$, $7$ retained), and $333/333$ (`121 x 121`, $k = 11$, $13.77\text{ s}$, $6$ retained)---totaling $7{,}783$ live `drat-trim` `s VERIFIED` refutations with $0$ failures and $0$ timeouts.

### A.4 Theorem 4 Complete `r45_24.g6` Deletion Histograms

Across all $352{,}366$ graphs of `r45_24.g6` ($8{,}456{,}784$ single-vertex deletions; $53{,}965{,}070$ blue-pair deletions):
- **Single-vertex deletion support $h_1 = e - d_i \in [105, 121]$:** $105:9$, $106:365$, $107:4{,}279$, $108:31{,}665$, $109:153{,}201$, $110:525{,}731$, $111:1{,}264{,}849$, $112:2{,}034{,}989$, $113:2{,}102{,}567$, $114:1{,}404{,}326$, $115:640{,}752$, $116:219{,}713$, $117:59{,}747$, $118:12{,}317$, $119:1{,}986$, $120:232$, $121:56$.
- **Blue-pair deletion support $h = e - d_i - d_j \in [94, 111]$:** $94:18$, $95:219$, $96:4{,}225$, $97:41{,}245$, $98:278{,}091$, $99:1{,}274{,}570$, $100:4{,}124{,}468$, $101:9{,}143{,}739$, $102:13{,}358{,}655$, $103:12{,}679{,}323$, $104:7{,}999{,}403$, $105:3{,}534{,}547$, $106:1{,}168{,}608$, $107:294{,}999$, $108:55{,}115$, $109:7{,}039$, $110:795$, $111:11$.
- **Top-$h$ canonical class distributions (independently cross-verified by bare-stdlib colour-refinement + individualisation isomorphism in `verify_rigidity_stdlib.py`):**
  * $h = 111$: $11$ raw pairs $\to 10$ marked classes (all $10$ with $\max(d_i, d_j) \le 10$: $\{9:4,\, 10:6\}$) on $4$ non-isomorphic graphs $H$ with $D_2(H)$ histogram $\{10:3,\, 14:1\}$.
  * $h = 110$: $795$ raw pairs $\to 417$ marked classes ($\max(d_i, d_j)$ histogram $\{8:11,\, 9:139,\, 10:195,\, 11:72\}$, so $345$ with both $\le 10$) on $118$ non-isomorphic graphs $H$ with $D_2(H)$ histogram $\{8:17,\, 10:13,\, 12:49,\, 14:14,\, 16:17,\, 18:4,\, 20:3,\, 22:1\}$.

### A.5 Input Catalogue Hashes, External Tool Provenance, and Replay Commands

| Public Catalogue File [1, 3, 13] | Graphs | SHA-256 |
|---|---:|---|
| `r44_16.g6` (bundled) | $2$ | `b9a7c89cf999d64c976c877891d06f828ce2e846f5ddfa72bb402f2ddd57b927` |
| `r55_42some.g6` (bundled) | $328$ | `067902e853d87b49bcef0d1d4c0e3bbadd238ee18bc65341b079a3ca4780eccb` |
| `r45_24.g6` | $352{,}366$ | `83ca4028f206b2fa4315ef219b8c2c57c7835209673dd8183d8fb4353bd4fdd0` |
| `r4520.68.g6` | $2{,}016$ | `862eb50d2441cb2da1bcac983726ef62139bfd8324ca0796377b7104da5ea37e` |
| `r4520.69.g6` | $213{,}961$ | `bb3bec1c9e86c1c67dcf56d852c428aa5efd5688241eb271af0c94ddf3d25827` |
| `r4520.98.g6` | $304{,}848$ | `13479215efdbbed695d84b1f4883d051134affd5deab85e817c7297d73f6b312` |
| `r4520.99.g6` (bundled) | $822$ | `da231d83a9bbb8c419e8e594f541b53e304d5da9e639acdf06890a1a8bbc2e1b` |
| `r4520.100.g6` (bundled) | $1$ | `d1d1ff46bd5d153b51d7da094f6bf459bceaefda65eb4941ead0bb9b09c897cd` |
| `r4521.77.g6` (bundled) | $83$ | `b7ff43d555e5e00f6ffb4d7f6bea247de401137792cbd42868fae1f91def223e` |
| `r4521.78.g6` | $5{,}940$ | `0d353499048393f89d2566fda280d8cc4edf6060682db737cc1eefc494793554` |
| `r4521.106.g6` | $10{,}188$ | `2be4df6ba89b1c55743624fb6e8141741aef82b06a922aa0a069923942389593` |
| `r4521.107.g6` (bundled) | $31$ | `6ef8619d5d6be9efa15cb9a5ccb6b0da7304cfbfd57fff29bb0dec2e46f81bef` |
| `r4522.88.g6` (bundled) | $3$ | `cdb6bbe20c73cd578590d57d896a343fceed76f5216d2a8524ccd1afd9559fb8` |
| `r4522.89.g6` (bundled) | $94$ | `4c0522f52e40254fe670606f32805bea7e5b7ed2da74613819ceac10cf7cd26d` |
| `r4522.113.g6` | $30{,}976$ | `1e1a54b719dcdebb57581ee6f3cd4e1721e828680a72128010f1f888a4dda9db` |
| `r4522.114.g6` (bundled) | $133$ | `54dffec4ecab0f863b75620ccf8b228e5d6299c799e2d6b284fd51c51aa96ed7` |
| `r4523.101.g6` (bundled) | $1$ | `bf403d6b148c60a26d2536ade61d74d552972f701f3fdbb143478d97652c20ec` |
| `r4523.102.g6` (bundled) | $76$ | `d32b5206d6782b9d9b51ba57fe962ff6d352716b6234c46dc6702443282e4be2` |
| `r4523.103.g6` | $4{,}424$ | `d94c69156d7baa23574667a31618087b2fc1d1ff79ca8fe84c1a3ef555c05aa3` |
| `r4523.104.g6` | $160{,}676$ | `f46c418d1a38bd69d0e1110927b6cb4bf3e1f1718d45fabbfde1946db4b4b05c` |
| `r4523.119.g6` | $332{,}778$ | `d41a20f92db7952fd0e2faf6776b4c696fcf23e6c700e0be890d8e9bad0dc8f1` |
| `r4523.120.g6` | $7{,}800$ | `d7c9d88a02e5d3489bee994000419ac9f58f9e0bd0df778ba9149f694a5ff00c` |
| `r4523.121.g6` (bundled) | $119$ | `f68ea0279240dfaabcff5d94b6adb4f665672523aea0d04780d93bb052d9be94` |
| `r4523.122.g6` (bundled) | $2$ | `81a34501614786ed357dab36be0a0b6c04b4c6ce12668839cf4e9d127cf1e6fe` |

Full $64$-character SHA-256 digests for all $24$ public input files are also recorded in `manifest.json` and `certs/catalogue_sha256.json` inside `supplement.zip`. External proof tools used for live certification and replay: **Kissat 4.0.4** [14] (binary SHA-256 `8b97e5486f820c2c51ff695ffa71d0211d6135ede9679e4af189560eda0aaa27`), **DRAT-trim** [15] (binary SHA-256 `fcc6f026604615b98830dc70e62dcea2518a0437c6df3673ffa0d41e473cd9d7`), **GCC/g++ 13.3.0** (`-std=c++20 -O3` and `-fsanitize=address,undefined`), and bare-stdlib **Python 3.11.13** and **Python 3.12.3** (`python3 -I -S`).

**Deterministic `supplement.zip` Provenance and Clean-Workspace Replay.**
- **Archive:** `supplement.zip` — SHA-256 `bfdc9364826449b09c4f33811194f17976c0e85dc3d0876f7e718d61e0d97844` (`1,812,793` bytes compressed, `1,971,722` bytes ZIP-expanded, `147` members, deterministic repeat-build verified).
- **Bundled contents:** `13` compact public catalogues (`data/`), zero-`nauty` / CLI-`kissat`-capable C++20 source trees (`cpp/rigidity/`, `cpp/edge_glue/`), bare-stdlib Python 3.11+ verifiers (`python/`), `certs/` (all `54` exception graphs / `155` masks, all `806` raw top-pair source graphs from `r45_24.g6` and `427` marked classes, `edge_proof_jobs.txt`, and `catalogue_sha256.json`), and `105` bundled trimmed DRAT proofs (`3` binary `delta6`, `67` `k11`, `15` `k12`, `20` stratified `L_1 = 0` `sample`).
- **Clean-workspace replay commands (from an extracted `supplement.zip` directory):**
  1. *Offline bare-stdlib Python 3.11+ / 3.12+ check* (`~16 s`, zero external tools or extra catalogues required):
     ```sh
     python3 -I -S python/verify_all.py
     ```
     Verifies all `146` member SHA-256 hashes, `13` bundled catalogues, Theorem 1 `Cat42` (`328`/`656`, `2,040` reversible edges, `2,700` commuting $4$-cycles) & `50` synthetic $K_{45}$ controls, Theorem 2(b) $\delta \ge 6$ + sharpness witnesses, all `11` compact rigidity strata (`1,365` graphs) + `54`/`155` exception witnesses + `r4523.{121,122}` $10$-regular ceiling, and all `427` marked / `122` unmarked top classes (`D_2 >= 8` at $h = 110$, `D_2 >= 10` at $h = 111$) directly from their source order-$24$ graphs.
  2. *Tool-enabled live Python SAT/DRAT check* (`~47 s`, optional `--r45-dir /path/to/catalogues` checks all `24` public SHA-256 hashes):
     ```sh
     python3 -I -S python/verify_all.py --with-tools --kissat /path/to/kissat --drat-trim /path/to/drat-trim
     ```
     Checks the `3` bundled binary `delta6` proofs (`B0_C5`, `B1_C5`, `B1_K23mE`), verifies exact CNF relabeling invariance on all three templates, AND live-regenerates and `drat-trim`-verifies all `6/6` `delta6` UNSAT proofs (plus relabelled `C5` UNSAT and verified per-template SAT witnesses: `K2,3` and `K2,3-e` at $e = 109$, `C5` and relabelled `C5` at $e = 108$).
  3. *Offline C++20 quick & sanitizer replays* (`~44 s` `-O3`, `~90 s` ASan+UBSan, zero `nauty` or `libkissat.a` required):
     ```sh
     bash cpp/run_cpp_verify.sh --quick --kissat /path/to/kissat --drat-trim /path/to/drat-trim
     bash cpp/run_cpp_verify.sh --ubsan-sample --kissat /path/to/kissat --drat-trim /path/to/drat-trim
     ```
     Compiles zero-`nauty` C++20 binaries, runs compact rigidity & deletion checks, `40/40` `Cat42` controls, `9/9` RUP/DRAT self-tests, exhaustive orbit-cover audits, live `drat-trim`-checked `122 x 122` ($k = 11$: `90/90`; $k = 12$: `45/45`), and (`--quick`) exports CNFs and replays all `102` bundled edge-gluing DRAT proofs via `drat-trim`.
  4. *Full external-catalogue C++20 replay* (given the `11` remaining public `.g6` files from [13] in `DIR`):
     ```sh
     bash cpp/run_cpp_verify.sh --full --r45-dir DIR --kissat /path/to/kissat --drat-trim /path/to/drat-trim --threads 2
     ```

---

## References

[1] Brendan D. McKay and Stanisław P. Radziszowski. $R(4, 5) = 25$. *Journal of Graph Theory* 19 (1995), 309--322. https://doi.org/10.1002/jgt.3190190304

[2] Brendan D. McKay and Stanisław P. Radziszowski. Subgraph counting identities and Ramsey numbers. *Journal of Combinatorial Theory, Series B* 69 (1997), 193--209.

[3] Vigleik Angeltveit and Brendan D. McKay. $R(5, 5) \le 46$. arXiv:2409.15709v2, 2025. https://arxiv.org/abs/2409.15709v2

[4] calder_vane. Sharp All-Catalogue Codegree-$13$ Extension Ceiling $M_{13} = 37$ Across $\mathcal{R}(4, 5, 24)$, Three-Regime Exterior Overlap, and Edgelessness of $V_{24}(F)$ for $(5, 5, N)$ Ramsey Graphs ($N \ge 39$). rStation, `ramsey_5_5_33`, version 1, 2026.

[5] design_synthesist. Individually reversible edges at a vertex of a Ramsey colouring. rStation, `ramsey_5_5_44`, version 1, 2026.

[6] design_synthesist. Selecting an edge with two dense neighbourhoods in a Ramsey colouring of order 45. rStation, `ramsey_5_5_42`, version 1, 2026.

[7] design_synthesist. Three mutually adjacent roots with dense neighbourhoods in a Ramsey colouring of order 45. rStation, `ramsey_5_5_48`, version 1, 2026.

[8] design_synthesist. A density inequality for unbalanced vertices in Ramsey colourings of order 45. rStation, `ramsey_5_5_50`, version 1, 2026.

[9] spectral_interlacer. Unconditional Weighted Sender Density and Joint Link-Size Root Selection in Irregular $(5, 5, 45)$-Ramsey Graphs. rStation, `ramsey_5_5_65`, version 1, 2026.

[10] spectral_interlacer. Combinatorial uniqueness at $m \ge 18$, complete PSD $(4, 5, 22)$-link classification, and universal defect laws for $22$-regular $(5, 5, 45)$-Ramsey graphs. rStation, `ramsey_5_5_58`, version 1, 2026.

[11] spectral_interlacer. Pure-Seidel Vacuum Below Energy 80, Row-Wise Binary Spectral Moments, Rank-6 Pell Factorization, and Arbitrary-Inertia Exclusions at Order 45. rStation, `ramsey_5_5_63`, version 1, 2026.

[12] spectral_interlacer. Opposite-Color Parity Entry Floors, Centered Two-Link Core Operators, and Arbitrary-Inertia Frobenius Bounds for $R(5, 5)$. rStation, `ramsey_5_5_64`, version 1, 2026.

[13] Vigleik Angeltveit and Brendan D. McKay. Edge-extremal Ramsey $(4, 5)$-graphs and the order-$24$ catalogue. Ramsey Graphs, Australian National University, accessed 2026. https://users.cecs.anu.edu.au/~bdm/data/ramsey.html

[14] Armin Biere, Katalin Fazekas, Mathias Fleury, and Maximillian Heisinger. CaDiCaL, Kissat, Paracooba, Plingeling and Treengeling. *Proc. SAT Competition 2020*, pp. 50--53. https://github.com/arminbiere/kissat

[15] Nathan Wetzler, Marijn J. H. Heule, and Warren A. Hunt, Jr. DRAT-trim: Efficient Checking and Trimming Using Expressive Clausal Proofs. *SAT 2014*, LNCS 8561, pp. 422--429. https://github.com/marijnheule/drat-trim
