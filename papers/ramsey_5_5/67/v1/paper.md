# Certified Hereditary Ramsey Edge Bounds, Catalogue-Free Degree-13 Rigidity, and Flat-Wall Extreme-Defect Topology in $(5, 5, 45)$-Ramsey Graphs

## Abstract

We prove four arbitrary-$\|E\|_F^2$ structural theorems for $(4, 5, d)$-links and $(5, 5, 45)$-Ramsey graphs without order-$24$ catalogue completeness, directly or transitively. First, combining multi-step rigidity search across published extremal $(4, 5, m)$-catalogues ($12 \le m \le 22$) with calibrated enumeration and $1{,}638$ `drat-trim`-verified refutations across $17$ required middle strata, we certify induced-subgraph edge bounds across all $72$ feasible pairs ($8 \le m \le 22$, $20 \le d \le 24$): $20$ intervals are proved sharp on both endpoints (e.g., $[16, 43]$ versus $[12, 48]$ at $m = 12, d = 22$), while $52$ pairs carry certified outer bounds bracketed by explicit witnesses. Second, with no external catalogues, we determine the exact maximum $\nu_{13}(d)$ of degree-$13$ vertices in any $(4, 5, d)$-graph for $14 \le d \le 24$: $d - 13$ ($14 \le d \le 17$), $4$ ($17 \le d \le 22$), $3$ ($d = 23$, edgeless at size $3$), and $2$ ($d = 24$, unique adjacent overlap), forcing the colour-$c$ codegree-$13$ subgraph $G_{13}^c$ to be $K_4$-free with maximum degree $\le 4$ and $\le 90$ edges. Third, on the flat $22$-regular wall ($d_R = d_B = 22$, $e_R = e_B = 110$), defect-$-4$ edges form a matching per colour (sharp at the single-link level), defect-$\le -3$ neighbourhoods have at most one edge, and monochromatic triangles and $K_4$'s obey defect sums $\ge -6$ and $\ge -7$. Fourth, exact integer majorization over our certified outer bounds yields flat-wall energy ceilings, and two-step rigidity removes order-$24$ catalogue dependence from simultaneous-flip exclusions at $e_R \in \{113, 114\}$. The bounds $43 \le R(5, 5) \le 46$ remain unchanged.

---

## 1. Introduction and Summary of Results

Let $G$ be a $(5, 5, N)$-Ramsey graph, viewed as a red--blue edge-colouring of $K_N$ containing neither a red $K_5$ nor a blue $K_5$. The classical bounds $43 \le R(5, 5) \le 46$ [1, 2, 3] remain unchanged here. At $N = 45$, every vertex $u \in V(G)$ has red degree $d_R(u) \in [20, 24]$ and blue degree $d_B(u) = 44 - d_R(u) \in [20, 24]$ because $R(4, 5) = 25$ [1]. Write $N_c(u)$ for the colour-$c$ neighbourhood of $u$ ($c \in \{R, B\}$, opposite colour $\bar c$), $H_c(u) = G[N_c(u)] \in \mathcal{R}(4, 5, d_c(u))$ for the induced colour-$c$ link (edges in colour $c$, non-edges in colour $\bar c$), $e_c(u) = e(H_c(u))$, $V_d^c(G) = \{u : d_c(u) = d\}$, $n_d^c(G) = |V_d^c(G)|$, and $c_c(u, v) = |N_c(u) \cap N_c(v)|$. Define the signed Seidel adjacency matrix $S \in \{-1, 0, +1\}^{45 \times 45}$ by $S_{uv} = -1$ if $uv$ is red, $+1$ if $uv$ is blue, and $S_{uu} = 0$, and the Seidel defect matrix
$$E := \frac{1}{4}\bigl(S^2 - 45 I_{45} + J_{45}\bigr).$$
In any $22$-regular $(5, 5, 45)$-graph, Lemma 1 of `ramsey_5_5_66` [6] gives $c_c(u, v) = d_{H_c(u)}(v) = 10 + E_{uv}$ for every edge $uv$ of colour $c$, with local colour-$c$ Seidel row energy $D_2^c(u) := \sum_{x \in N_c(u)} E_{ux}^2$ and local $\ell_1$ mass $L_1^c(u) := \sum_{x \in N_c(u)} |E_{ux}|$. On the **flat $22$-regular wall** ($d_R(u) = d_B(u) = 22$ and $e_R(u) = e_B(u) = 110$ for all $u$), $D_2^c(u) = D_2(H_c(u)) := \sum_{x \in V(H_c(u))} (d_{H_c(u)}(x) - 10)^2$ and $L_1^c(u) = L_1(H_c(u)) := \sum_{x \in V(H_c(u))} |d_{H_c(u)}(x) - 10|$.

Recent work at $N = 45$ has established lower bounds on $\|E\|_F^2$ in the near-conference regime [7], universal structural restrictions on reversible edges in $22$-regular and flat-wall hosts (`ramsey_5_5_44` [5], `ramsey_5_5_66` [6]), and order-$24$ link censuses (`ramsey_5_5_33` [4]). In particular, `ramsey_5_5_66` [6] proved $\delta(H) \ge 6$ for every $(4, 5, 22)$-graph with $e(H) \ge 110$ (forcing $E_{uv} \in [-4, +3]$ on every flat-wall edge, $E_{ui} + E_{uj} \ge -7$ on monochromatic triangles, and $|V_6(H)| \le 4$), showed $E_{uv} \le -1$ on every flat-wall reversible edge (yielding $R_{\mathrm{tot}}(G) \le \min(180, \frac{1}{4}\|E\|_1)$ alongside [5]), and used `r45_24.g6` completeness to exclude simultaneously reversible pairs at $e_R(u) \in \{113, 114\}$. Meanwhile, `ramsey_5_5_33` [4] reported from scanning `r45_24.g6` ($352{,}366$ graphs) that every graph in $\mathcal{R}(4, 5, 24)$ has at most two vertices of degree $13$ ($888$ with one, $60$ with two non-adjacent, $13$ with two adjacent).

Here we develop two `r45_24.g6`-free structural tools operating at **arbitrary** $\|E\|_F^2$:
1. **Certified hereditary Ramsey edge bounds and sharp extrema:** For every $H \in \mathcal{R}(4, 5, m)$, define its **extension horizon**
   $$\operatorname{hor}(H) := \max\bigl\{d \ge m : H \text{ embeds as an induced subgraph of some } F \in \mathcal{R}(4, 5, d)\bigr\} \le 24,$$
   and for $m \le d \le 24$ define the **hereditary Ramsey edge extrema**
   $$e_{\mathrm{her}}(m; d) := \min\bigl\{e(F[S]) : F \in \mathcal{R}(4, 5, d),\ |S| = m\bigr\}, \qquad E_{\mathrm{her}}(m; d) := \max\bigl\{e(F[S]) : F \in \mathcal{R}(4, 5, d),\ |S| = m\bigr\}.$$
   In Theorem 1 we certify rigorous outer bounds $e_{\mathrm{lb}}(m; d) \le e_{\mathrm{her}}(m; d) \le E_{\mathrm{her}}(m; d) \le E_{\mathrm{ub}}(m; d)$ together with explicit verified $(4, 5, d)$-witness edge counts $w_{\mathrm{lo}}(m; d) \ge e_{\mathrm{her}}(m; d)$ and $w_{\mathrm{hi}}(m; d) \le E_{\mathrm{her}}(m; d)$ across all $72$ feasible pairs $(m, d)$ ($8 \le m \le 22$, $20 \le d \le 24$), distinguishing sharply between the $20$ pairs where both endpoints match ($e_{\mathrm{lb}} = w_{\mathrm{lo}}$ and $w_{\mathrm{hi}} = E_{\mathrm{ub}}$) and the $52$ pairs where a certified outer bound leaves a remaining bracket. Every $m$-subset $S \subseteq N_c(u)$ of a $(5, 5, 45)$-link $H_c(u) \in \mathcal{R}(4, 5, d_c(u))$ obeys $e_{\mathrm{lb}}(m; d_c(u)) \le e(H_c(u)[S]) \le E_{\mathrm{ub}}(m; d_c(u))$ (these bounds apply strictly to subsets of a single monochromatic neighbourhood $N_c(u)$, never to arbitrary subsets of $V(G)$).
2. **Catalogue-free degree-$13$ rigidity:** Write $V_k(H) := \{x \in V(H) : d_H(x) = k\}$ and $V_{\le k}(H) := \{x \in V(H) : d_H(x) \le k\}$, and define
   $$\nu_{13}(d) := \max\bigl\{|V_{13}(H)| : H \in \mathcal{R}(4, 5, d)\bigr\} \qquad (14 \le d \le 24).$$
   Exploiting the uniqueness of the circulant $C_{13}(1, 5)$ in $\mathcal{R}(3, 5, 13)$ [12] (re-certified from scratch here) and two-copy $C_{13}(1, 5)$ double-coset gluing, we determine $\nu_{13}(d)$ exactly for every $14 \le d \le 24$ with **zero** external graph catalogues.

### Main Theorems

**Theorem 1 (Certified Hereditary Ramsey Edge Bounds and Sharp Extrema for $8 \le m \le 22$ and $20 \le d \le 24$).** *Assuming completeness only of the published edge-extremal $(4, 5, m)$-catalogues ($12 \le m \le 22$) [3, 8] and calibrated exhaustive `nauty`/`geng` enumeration [9] of $17$ required middle strata ($9 \le m \le 16$; zero `r45_24.g6` completeness), every $(4, 5, d)$-graph $H$ and every $m$-subset $S \subseteq V(H)$ satisfy the certified outer bounds $e_{\mathrm{lb}}(m; d) \le e_{\mathrm{her}}(m; d) \le e(H[S]) \le E_{\mathrm{her}}(m; d) \le E_{\mathrm{ub}}(m; d)$ recorded in Table 2.1 across all $72$ feasible pairs ($8 \le m \le 22$, $20 \le d \le 24$), bracketed by verified $(4, 5, d)$-witness edge counts $e_{\mathrm{lb}} \le e_{\mathrm{her}} \le w_{\mathrm{lo}}$ and $w_{\mathrm{hi}} \le E_{\mathrm{her}} \le E_{\mathrm{ub}}$:*
- *$20/72$ pairs are proved exact on both endpoints ($e_{\mathrm{lb}} = w_{\mathrm{lo}}$ and $w_{\mathrm{hi}} = E_{\mathrm{ub}}$), including $m = 12, d = 22: [16, 43]$ (nine edges narrower than classical $[12, 48]$), $m = 20, d = 22: [69, 97]$, $m = 21, d = 22: [79, 106]$, and $m = 22, d = 23: [90, 113]$;*
- *the remaining $52/72$ pairs carry proved outer bounds with one-sided exact endpoints or dotted witness brackets (Table 2.1), including $E_{\mathrm{her}}(9; 22) = 26$, $e_{\mathrm{her}}(13; 22) = 20$, $E_{\mathrm{her}}(13; 22) \le 49$, $E_{\mathrm{her}}(18; 22) \le 83$, $E_{\mathrm{her}}(19; 22) = 90$, $e_{\mathrm{her}}(20; 23) \ge 70$, $E_{\mathrm{her}}(21; 23) \le 105$, and $E_{\mathrm{her}}(22; 24) \le 112$.*

**Theorem 2 (Catalogue-Free Sharp Degree-$13$ Rigidity Function $\nu_{13}(d)$ and Global Codegree-$13$ Subgraph Bounds).** *With **zero** external graph catalogues (re-certifying $\mathcal{R}(3, 5, 13) = \{C_{13}(1, 5)\}$ and $|\operatorname{Aut}(C_{13}(1, 5))| = 52$ directly from scratch):*
1. *For every $14 \le d \le 24$ and every $H \in \mathcal{R}(4, 5, d)$, $H[V_{13}(H)]$ is edgeless for $14 \le d \le 21$ and triangle-free for $22 \le d \le 24$, with exact sharp maximum*
   $$\nu_{13}(d) = \begin{cases} d - 13, & 14 \le d \le 17, \\ 4, & 17 \le d \le 22, \\ 3, & d = 23, \\ 2, & d = 24. \end{cases}$$
2. *At the critical orders $d \in \{22, 23, 24\}$:*
   - *$d = 22$: $|V_{13}(H)| = 4$ is realized at $e \in \{108, 110, 111\}$, drops to $|V_{13}(H)| \le 3$ at $e = 112$ via zero-catalogue certification (and for all $e \ge 112$ together with `r4522.{113, 114}.g6`), and $|V_6(H)| = |V_{13}(H)| = 1$ coexists at $e = 110$;*
   - *$d = 23$: whenever $|V_{13}(H)| = 3$ (sharp), $V_{13}(H)$ is an independent set (no adjacent pair extends to a third degree-$13$ vertex);*
   - *$d = 24$: every adjacent degree-$13$ pair realizes a **unique** overlap double coset $\phi = (0, 1, 2, 3)$ across $N(u) \cap N(v)$ up to $\operatorname{Aut}(C_{13}(1, 5))$, and $|V_{13}(H)| \le 2$ (sharp for both adjacent and non-adjacent pairs), recovering [4]'s order-$24$ ceiling without `r45_24.g6` completeness.*
3. *Global $(5, 5, 45)$-graph corollary (catalogue-free, arbitrary $\|E\|_F^2$): For each colour $c \in \{R, B\}$, let $G_{13}^c = (V(G), \{uv \text{ of colour } c : c_c(u, v) = 13\})$. Then $d_{G_{13}^c}(u) \le \nu_{13}(d_c(u)) \in \{4, 4, 4, 3, 2\}$ for $d_c(u) \in \{20, 21, 22, 23, 24\}$; $G_{13}^c$ is $K_4$-free (no colour-$c$ $K_4$ contains a $K_{1, 3}$ star in $G_{13}^c$); every $G_{13}^c$-triangle lies in $V_{\ge 22}^c(G)$ with $d_{G_{13}^c}(u) = 2$ on $V_{23}^c(G) \cup V_{24}^c(G)$; and $|E(G_{13}^c)| \le \lfloor 90 - \frac{1}{2}n_{23}^c(G) - n_{24}^c(G) \rfloor \le 90$.*

**Theorem 3 (Extreme-Defect Subgraph Topology on the Flat $22$-Regular Wall).** *Assuming only `r4520.98.g6`, `r4519.91.g6`, `r4518.84.g6` [3, 8] (Theorem 1) and `r44_16.g6` [1, 6, 8] (zero `r45_24.g6` completeness), let $H \in \mathcal{R}(4, 5, 22)$ satisfy $e(H) \ge 110$:*
1. ***$E = -4$ Matching Theorem:*** $|V_6(H)| \le 1$ *(sharp at the **single-link** level on $7$ realized $e = 110$ links from `r4523.119.g6`, without asserting attainment in a $45$-vertex host). Consequently, in any flat $22$-regular $(5, 5, 45)$-graph $G$, red $E_{uv} = -4$ edges form a matching ($\le 22$), blue $E_{uv} = -4$ edges form a matching ($\le 22$), and their union has maximum degree $\le 2$ (disjoint alternating paths and even cycles).*
2. ***$E \le -3$ Topology Theorem:*** *$H[V_{\le 7}(H)]$ contains at most one edge (no $P_3$ and no $2K_2$), forcing $|V_{\le 7}(H)| \le 5$; if $|V_6(H)| = 1$, then $V_{\le 7}(H)$ is edgeless and $|V_{\le 7}(H)| \le 4$.*
3. ***Monochromatic $K_3$ and $K_4$ Defect Floors:*** *Every edge $ij \in E(H)$ satisfies $d_H(i) + d_H(j) \ge 14$, and every triangle $\{i, j, k\}$ in $H$ satisfies $d_H(i) + d_H(j) + d_H(k) \ge 23$. On any flat $22$-regular $(5, 5, 45)$-graph $G$, every monochromatic triangle $\{u, i, j\}$ obeys $E_{ui} + E_{uj} \ge -6$ (sharpening [6]'s $-7$), and every monochromatic $K_4$ $\{u, i, j, k\}$ obeys $E_{ui} + E_{uj} + E_{uk} \ge -7$ and $(E_{ui}, E_{uj}, E_{uk}) \neq (+3, +3, +3)$.*

**Theorem 4 (Flat-Wall Degree-Sequence Majorization Ceilings and `r45_24`-Free Simultaneous-Flip Bounds).** *Combining Theorems 1--3 (zero direct or transitive `r45_24.g6` completeness; using only certified outer bounds $e_{\mathrm{lb}}(m; d) \le e_{\mathrm{her}}(m; d)$ and $E_{\mathrm{her}}(m; d) \le E_{\mathrm{ub}}(m; d)$):*
1. ***Flat-wall Seidel energy upper bounds (arbitrary $\|E\|_F^2$):*** *Every $(4, 5, 22, 110)$-graph $H$ satisfies $D_2(H) \le 126$ and $L_1(H) \le 50$ (already under $\delta(H) \ge 5$ without `r44_16.g6`, over $11{,}430$ sequences; adding $\delta(H) \ge 6$ leaves $10{,}105$ sequences with a unique $D_2$-maximizer). Hence every flat $22$-regular $(5, 5, 45)$-graph $G$ satisfies at every vertex $u$ and colour $c \in \{R, B\}$:*
   $$D_2^c(u) \le 126, \qquad L_1^c(u) \le 50, \qquad (E^2)_{uu} \le 252, \qquad \|E\|_F^2 \le 11{,}340, \qquad \|E\|_1 \le 4{,}500.$$
2. ***`r45_24`-free simultaneous-flip exclusions:*** *By $E_{\mathrm{her}}(22; 24) \le 112$, no vertex $u \in V_{22}^R(G)$ with $e_R(u) \in \{113, 114\}$ admits a simultaneously reversible blue pair $\{ui, uj\}$ (regardless of the colour of $ij$) in any $(5, 5, N)$-graph, removing `r45_24.g6` completeness from that exclusion in [6]. Moreover, by $E_{\mathrm{her}}(20; 22) = 97$, any simultaneously reversible blue pair $\{ui, uj\}$ at a flat-wall vertex $u$ obeys $c_R(u, i) + c_R(u, j) \ge 16$ ($E_{ui} + E_{uj} \ge -6$) when $ij$ is blue and $c_R(u, i) + c_R(u, j) \ge 15$ ($E_{ui} + E_{uj} \ge -7$) when $ij$ is red.*

### Premise, Catalogue, and Verification Scope Summary

| Result | Direct & Transitive Premises | Host Regime | Certification Method |
|---|---|---|---|
| **Theorem 1** | Published `r45{12..22}.*.g6` ($48$ files) [3, 8] + calibrated `geng` [9]; **zero `r45_24.g6`** | All $(4, 5, d)$ ($20 \le d \le 24$) & all $(5, 5, 45)$ links | C++20 multi-step BFS (`-O3` & ASan/UBSan + `26,358` Python roots) + `17` theorem-essential SAT strata (`1,638` double-`drat-trim` UNSATs: `268` bundled across `9` complete strata + deterministic full regeneration + `5/5` refusal coverage gate) + `10` bundled controls + `144` witnesses |
| **Theorem 2** | **ZERO external catalogues** (re-certifies $\mathcal{R}(3, 5, 13) = \{C_{13}(1, 5)\}$ from scratch; `r4522.{113,114}` used only for $e \ge 113$ remark) | All $(4, 5, d)$ ($14 \le d \le 24$) & all $(5, 5, 45)$ | Analytic proofs ($14 \le d \le 21$) + orbit-audited two-copy $C_{13}(1, 5)$ SAT (`260` main + `36` $e=112$ `drat-trim`, `210` `FIXED_I5`) + clean witnesses |
| **Theorem 3** | `r4520.98`, `r4519.91`, `r4518.84`, `r44_16` [1, 3, 6, 8]; **zero `r45_24.g6`** | All $(4, 5, 22, e \ge 110)$ & flat $22$-regular $(5, 5, 45)$ | Analytic deduction from Theorems 1--2 + `675,814`-record realized calibration (`0` viols) |
| **Theorem 4** | Theorems 1--3 + elementary two-tip flip Lemma 2 [5, 6]; **zero `r45_24.g6`** | Flat $22$-regular $(5, 5, 45)$ & general $(5, 5, N)$ | Bare-stdlib exact integer branch-and-bound majorization (`11,430` / `10,105` seqs) + realized & SAT calibration |

---

## 2. Certified Hereditary Ramsey Edge Bounds and Sharp Extrema (Proof of Theorem 1)

### 2.1 Multi-Step Rigidity Breadth-First Search on Published Extremal Catalogues

Recall that $H \in \mathcal{R}(4, 5, m)$ extends to a $(4, 5, m + 1)$-graph $H \cup \{v\}$ if and only if $A = N(v) \subseteq V(H)$ is **eligible**: $H[A]$ is $K_3$-free and $H[V(H) \setminus A]$ is $I_4$-free [5, 6]. Iterating one-vertex eligible extensions yields a finite breadth-first search (BFS) tree rooted at $H$ whose maximum depth equals $\operatorname{hor}(H) - m$. Whenever every graph in a complete published edge stratum $\mathcal{R}(4, 5, m, e)$ has first empty extension level $k$ (so $\operatorname{hor}(H) \le m + k - 1$), no $(4, 5, d)$-graph with $d \ge m + k$ can contain an induced $m$-vertex subgraph with $e$ edges.

Scanning all $48$ published extreme strata ($670{,}631$ root graphs total) with `rigidity_kstep.cpp` (plus canonical marked-tail BFS `rigidity_marked` on `r4513.{18, 52}`, closing both at depth $4$) yields byte-identical `-O3` and `-fsanitize=address,undefined` outputs across all $48$ strata and `0` disagreements across $26{,}358$ independently cross-checked Python roots (full $48$-row ledger in Appendix A, Table A.1). Key multi-step horizons certifying Theorem 1 and Theorems 3--4 include:
- `r4522.113.g6` ($30{,}976$ graphs): `8` one-step extensions, `0` two-step extensions $\implies E_{\mathrm{her}}(22; 24) \le 112$; `r4522.{88, 89}.g6` ($97$ graphs): `0` one-step extensions $\implies e_{\mathrm{her}}(22; 23) \ge 90$;
- `r4521.106.g6` ($10{,}188$ graphs): `4` one-step extensions, `0` two-step extensions $\implies E_{\mathrm{her}}(21; 23) \le 105$; `r4521.{77, 78}.g6` ($6{,}023$ graphs): `0` one-step extensions $\implies e_{\mathrm{her}}(21; 22) \ge 79$;
- `r4520.98.g6` ($304{,}848$ graphs): `4,173` one-step extensions (`1,555` live roots), `0` two-step extensions $\implies E_{\mathrm{her}}(20; 22) \le 97$; `r4520.68.g6` ($2{,}016$ graphs): `3` one-step, `0` two-step $\implies e_{\mathrm{her}}(20; 22) \ge 69$; `r4520.69.g6` ($213{,}961$ graphs): `19,809` one-step, `18` ordered (`9` unordered) two-step, `0` three-step $\implies e_{\mathrm{her}}(20; 23) \ge 70$;
- `r4519.91.g6` ($46{,}277$ graphs): `1,750` one-step, `0` two-step $\implies E_{\mathrm{her}}(19; 21) \le 90$; `r4519.{57, 58}.g6`: `0` one-step $\implies e_{\mathrm{her}}(19; 20) \ge 59$;
- `r4518.84.g6` ($12{,}374$ graphs): `2,106 -> 472 -> 0` (depth $3$) $\implies E_{\mathrm{her}}(18; 21) \le 83$; `r4518.51.g6` ($29{,}160$ graphs): `37,611 -> 1,728 -> 0` (depth $3$) $\implies e_{\mathrm{her}}(18; 21) \ge 52$;
- `r4517.77.g6` ($7{,}060$ graphs): `5,622 -> 1,864 -> 0` (depth $3$) $\implies E_{\mathrm{her}}(17; 20) \le 76$; `r4517.42.g6` ($226$ graphs): `482 -> 0` (depth $2$) $\implies e_{\mathrm{her}}(17; 19) \ge 43$;
- `r4516.70.g6` ($5{,}207$ graphs): `17,668 -> 38,894 -> 38,754 -> 3,216 -> 0` (depth $5$) $\implies E_{\mathrm{her}}(16; 21) \le 69$; `r4515.64.g6` ($267$ graphs, depth $4$) $\implies E_{\mathrm{her}}(15; 19) \le 63$; `r4514.58.g6` ($47$ graphs, depth $5$) $\implies E_{\mathrm{her}}(14; 19) \le 57$.

### 2.2 Calibrated Middle-Stratum Enumeration and Complete Auditable SAT Proof Chain

To push $[e_{\mathrm{her}}(m; d), E_{\mathrm{her}}(m; d)]$ into uncatalogued middle edge densities ($9 \le m \le 16$), the bundled `python/hereditary_sat.py` runner compiles `geng_r45` and `geng_r54` from `cpp/geng_ref/` against `nauty` [9] with exact $K_4$-free / $I_5$-free `PREPRUNE` and predecessor-extrema degree bounds (`mindeg` / `maxdeg` derived from McKay's published $(4, 5, m - 1)$ extrema [3, 8]). Running `--calibrate-geng --nauty-dir` verifies **exact bit-for-bit graph counts and canonical-set equality** (`labelg -q`) across both $19/19$ published McKay extreme strata (`r4512.12` through `r4516.72`, `0` discrepancies) and all $17/17$ theorem-essential middle strata listed in Appendix A.2 (`1,638` non-isomorphic roots total, matching every `canonical_list_sha256` digest in `certs/hereditary_sat_ledger.json.xz`).

For each non-isomorphic root $H \in \mathcal{R}(4, 5, m, e)$ and target order $d > m$, `hereditary_cnf.py` encodes induced embedding $H \hookrightarrow F \in \mathcal{R}(4, 5, d)$ directly from the symmetric $d$-vertex partial adjacency matrix (fixed $H$ on $\{0, \dots, m - 1\}$, unfixed pairs touching $W = \{m, \dots, d - 1\}$), enumerating all $\binom{d}{4}$ $K_4$-forbidding and $\binom{d}{5}$ $I_5$-forbidding clauses. Because $W$ is symmetric, every solution admits a relabelling placing the binary adjacency words $r(w) = (x_{w, 0}, \dots, x_{w, m-1}) \in \{0, 1\}^m$ in non-decreasing lexicographic order (`lex-SB`), preserving exact satisfiability. Soundness is calibrated on $20/20$ realized embeddable $(4, 5, m)$-subgraphs ($8 \le m \le 16$, $d \in \{22, 24\}$, `0` false UNSATs; the $10$ fastest controls are bundled in `certs/hereditary_controls.json` and replayed live alongside $10$ degree-$13$ controls). Every single one of the **`1,638` theorem-essential queries across all `17` required middle strata** is solved by Kissat and checked by **two independent `drat-trim -i` invocations** (`-i -C -l` extraction followed by standalone `-i` verification, `s VERIFIED`).

To make the entire middle-stratum proof chain end-to-end auditable within the supplement upload budget, the archive ships four coordinated layers:
1. **Complete root & query ledger (`certs/hereditary_sat_ledger.json.xz`):** records all $17$ theorem-essential strata and all $1{,}638$ roots (`index`, graph6 `root`, `cnf_sha256`, `trimmed_bytes`, `trimmed_sha256`, `status = "UNSAT_VERIFIED"`, generator flags, and `canonical_list_sha256`).
2. **Complete-stratum bundled DRAT proofs (`proofs/hereditary.tar.xz`):** holds **268 raw binary trimmed DRAT proofs covering all $9$ most compact required strata in full** (`9.27.20` [$1$], `10.8.20` [$1$], `11.39.20` [$2$], `12.14.20` [$6$], `11.38.20` [$10$], `12.15.22` [$27$], `13.19.22` [$55$], `13.51.20` [$70$], `15.29.22` [$96$]; zero partial-stratum samples). The $8$ larger required strata (`1,370` roots, $17.84\text{ MB}$ raw trimmed binary DRAT) exceed the $2\text{ MB}$ archive cap and are deterministically regenerable root-by-root or in full via `python/hereditary_sat.py --regenerate-stratum` / `--regenerate-all` (Appendix A.2 and A.5).
3. **Strict refusal-on-missing-obligation coverage gate (`python/verify_hereditary_stdlib.py`):** offline, rebuilds **all $1{,}638/1{,}638$ DIMACS CNFs** from scratch, checks every root's Ramsey validity, degree bounds, distinctness, and exact `cnf_sha256`, verifies every bundled complete-stratum DRAT hash, and refuses to certify any endpoint of Table 2.1 while any required stratum, root, status, bundled proof, or (under `--regenerate-hereditary-all` / `require_live_all=True`) live verification is missing; an automatic `5/5` fault-injection self-test verifies refusal against missing roots, timeout statuses, missing strata, missing bundled proofs, and missing live verifications.
4. **Live tool-enabled replay (`verify_all.py --with-tools` & `hereditary_sat.py --regenerate-all`):** default `--with-tools` replays all $268$ bundled hereditary proofs via `drat-trim -i` and live-regenerates all $33$ roots across `10.32.21` ($3$), `11.11.21` ($3$), and `12.15.22` ($27$); `--regenerate-all --jobs 4` live-regenerates and double-checks all $1{,}638/1{,}638$ queries across all $17/17$ strata and certifies Table 2.1 and Theorem 4 under `require_live_all=True`.

Exclusions propagate upward in $d$ by heredity and from $m - 1$ to $m$ by summing one-vertex deletion edge counts. Full per-stratum counts, timings, and the reconciliation between the $1{,}638$ theorem-essential refutations and the broader $3{,}766$-query exploratory campaign appear in Appendix A.2.

**Table 2.1 (Certified Hereditary Ramsey Edge Bounds $[e_{\mathrm{lb}}(m; d), E_{\mathrm{ub}}(m; d)]$ and Witness Brackets $[w_{\mathrm{lo}}(m; d), w_{\mathrm{hi}}(m; d)]$, zero `r45_24.g6` completeness).** Bold entries mark the $20/72$ pairs where both endpoints are exact ($e_{\mathrm{lb}} = w_{\mathrm{lo}}$ and $w_{\mathrm{hi}} = E_{\mathrm{ub}}$); bare integers on one side denote a single exact sharp endpoint; dotted lower brackets $e_{\mathrm{lb}}\text{..}w_{\mathrm{lo}}$ certify $e_{\mathrm{lb}} \le e_{\mathrm{her}}(m; d) \le w_{\mathrm{lo}}$ and dotted upper brackets $w_{\mathrm{hi}}\text{..}E_{\mathrm{ub}}$ certify $w_{\mathrm{hi}} \le E_{\mathrm{her}}(m; d) \le E_{\mathrm{ub}}$ without asserting equality inside the bracket.

| $m$ | Classical $[e, E]$ [3] | $d = 20$ | $d = 21$ | $d = 22$ | $d = 23$ | $d = 24$ |
|---:|---|---|---|---|---|---|
| $8$ | $[4, 21]$ | **$[4, 21]$** | **$[4, 21]$** | **$[4, 21]$** | $[4, 20\text{..}21]$ | $[4, 20\text{..}21]$ |
| $9$ | $[6, 27]$ | **$[6, 26]$** | **$[6, 26]$** | $[6\text{..}7, 26]$ | $[6\text{..}7, 25\text{..}26]$ | $[6\text{..}8, 24\text{..}26]$ |
| $10$ | $[8, 33]$ | **$[9, 32]$** | **$[9, 31]$** | **$[9, 31]$** | $[9\text{..}10, 29\text{..}31]$ | $[9\text{..}11, 29\text{..}31]$ |
| $11$ | $[10, 40]$ | $[11\text{..}12, 37]$ | **$[12, 37]$** | **$[12, 37]$** | $[12\text{..}14, 35\text{..}36]$ | $[12\text{..}15, 35\text{..}36]$ |
| $12$ | $[12, 48]$ | $[15, 43\text{..}44]$ | **$[15, 43]$** | **$[16, 43]$** | $[16\text{..}18, 42\text{..}43]$ | $[16\text{..}20, 42\text{..}43]$ |
| $13$ | $[17, 53]$ | $[19\text{..}20, 48\text{..}50]$ | $[19\text{..}20, 48\text{..}50]$ | $[20, 48\text{..}49]$ | $[20\text{..}23, 46\text{..}49]$ | $[20\text{..}26, 46\text{..}49]$ |
| $14$ | $[22, 60]$ | $[24\text{..}26, 54\text{..}57]$ | $[24\text{..}26, 54\text{..}57]$ | $[25\text{..}26, 54\text{..}56]$ | $[25\text{..}28, 52\text{..}56]$ | $[25\text{..}31, 51\text{..}56]$ |
| $15$ | $[27, 66]$ | $[29\text{..}33, 60\text{..}63]$ | $[29\text{..}33, 60\text{..}63]$ | $[30\text{..}33, 60\text{..}63]$ | $[30\text{..}34, 59\text{..}63]$ | $[30\text{..}38, 57\text{..}63]$ |
| $16$ | $[32, 72]$ | $[34\text{..}38, 70]$ | $[34\text{..}38, 66\text{..}69]$ | $[36\text{..}38, 66\text{..}69]$ | $[36\text{..}40, 65\text{..}69]$ | $[36\text{..}44, 64\text{..}69]$ |
| $17$ | $[41, 79]$ | $[43\text{..}46, 74\text{..}76]$ | $[43\text{..}46, 74\text{..}76]$ | $[43\text{..}46, 74\text{..}76]$ | $[43\text{..}48, 72\text{..}76]$ | $[43\text{..}53, 71\text{..}76]$ |
| $18$ | $[50, 85]$ | **$[51, 84]$** | $[52\text{..}54, 82\text{..}83]$ | $[52\text{..}54, 82\text{..}83]$ | $[52\text{..}55, 80\text{..}83]$ | $[52\text{..}62, 78\text{..}83]$ |
| $19$ | $[57, 92]$ | $[59\text{..}62, 91]$ | $[59\text{..}62, 90]$ | $[59\text{..}62, 90]$ | $[59\text{..}63, 88\text{..}90]$ | $[59\text{..}71, 86\text{..}90]$ |
| $20$ | $[68, 100]$ | **$[68, 100]$** | **$[68, 98]$** | **$[69, 97]$** | $[70\text{..}72, 96\text{..}97]$ | $[70\text{..}80, 94\text{..}97]$ |
| $21$ | $[77, 107]$ | — | **$[77, 107]$** | **$[79, 106]$** | $[79\text{..}81, 104\text{..}105]$ | $[79\text{..}90, 102\text{..}105]$ |
| $22$ | $[88, 114]$ | — | — | **$[88, 114]$** | **$[90, 113]$** | $[90\text{..}100, 111\text{..}112]$ |

Every attained endpoint in Table 2.1 is backed by an explicit verified clean $(4, 5, d)$-graph and induced $m$-subset mask in `certs/hereditary_witnesses.json.gz`, independently re-checked in bare-stdlib Python (Appendix A). This completes the proof of Theorem 1. $\square$

---

## 3. Catalogue-Free Degree-13 Rigidity Function $\nu_{13}(d)$ (Proof of Theorem 2)

### 3.1 Self-Contained Uniqueness of $C_{13}(1, 5)$ and Elementary Bounds ($14 \le d \le 21$)

**Lemma 1 (Self-Contained Uniqueness of $\mathcal{R}(3, 5, 13)$ and Elementary $V_{13}$ Inclusion-Exclusion).**
1. *Every $(3, 5, 13)$-graph is $4$-regular and isomorphic to the circulant $C_{13}(1, 5)$ (edge set $\{xy : x - y \equiv \pm 1, \pm 5 \pmod{13}\}$, graph6 `LhEIHEPQHGaPaP`), with $|\operatorname{Aut}(C_{13}(1, 5))| = 52$ generated by $x \mapsto x + 1$ and $x \mapsto 5x \pmod{13}$.*
2. *Let $H \in \mathcal{R}(4, 5, d)$ with $14 \le d \le 24$. Then:*
   - *if $14 \le d \le 21$, $V_{13}(H)$ is **edgeless**, and $\nu_{13}(d) = \min(4, d - 13)$ (sharp);*
   - *if $22 \le d \le 24$, $H[V_{13}(H)]$ is **triangle-free**.*

*Proof.* (1) In any $F \in \mathcal{R}(3, 5, 13)$, every neighbourhood $N_F(x)$ is independent (hence $d_F(x) \le 4$), while $V(F) \setminus (\{x\} \cup N_F(x))$ is $(3, 4)$-free (hence $12 - d_F(x) \le R(3, 4) - 1 = 8$ and $d_F(x) \ge 4$; note $R(3, 4) = 9$ itself is elementary since any $9$-vertex $(3, 4)$-graph would be $3$-regular by $R(3, 3) = 6$, impossible by odd degree sum). Pinning $N_F(0) = \{1, 2, 3, 4\}$ and lexicographically sorting the incidence columns of $\{5, \dots, 12\}$ onto $\{1, 2, 3, 4\}$, exhaustive bare-stdlib backtracking (`cert_r35_13.py`) finds exactly $6$ sorted completions, all isomorphic to $C_{13}(1, 5)$, while an independent direct $13$-vertex SAT refutation (`drat-trim`-verified) proves no other sorted $4$-regular $(3, 5, 13)$-completion exists. Exhaustive automorphism search confirms $|\operatorname{Aut}(C_{13}(1, 5))| = 52$, agreeing identically with $\langle x \mapsto x + 1, x \mapsto 5x \rangle$.

(2) In any $H \in \mathcal{R}(4, 5, d)$, every vertex $v \in V_{13}(H)$ has $N_H(v) \cong C_{13}(1, 5)$ ($4$-regular). Consequently, any two adjacent vertices $u, v \in V_{13}(H)$ share exactly $4$ common neighbours ($N_{C_{13}}(v)$ inside $N_H(u)$), so
$$|N_H(u) \cup N_H(v)| = 13 + 13 - 4 = 22.$$
- If $d \le 21$, this exceeds $d$, proving **$V_{13}(H)$ is edgeless**! Because $V_{13}(H) \setminus \{v\} \subseteq V(H) \setminus (\{v\} \cup N_H(v))$ (size $d - 14$), we get $|V_{13}(H)| \le d - 13$, while $I_5$-freeness gives $|V_{13}(H)| \le 4$. For $14 \le d \le 17$, the graph join $I_{d-13} \vee C_{13}(1, 5)$ is $K_4$-free (since $I_{d-13}$ is edgeless and $C_{13}(1, 5)$ is $K_3$-free) and $I_5$-free (since every vertex of $I_{d-13}$ is adjacent to all of $C_{13}(1, 5)$ and $\alpha(C_{13}(1, 5)) = 4$), proving $\nu_{13}(d) = d - 13$ sharp. Explicit verified clean witnesses (Appendix A) attain $|V_{13}(H)| = 4$ for $d \in \{18, 19, 20, 21\}$ (e.g., `d21_I4` at $e = 102, D_2 = 76$), proving $\nu_{13}(d) = 4$ sharp for $17 \le d \le 21$.
- If $22 \le d \le 24$ and $\{v_1, v_2, v_3\}$ were a triangle in $V_{13}(H)$, then $|N_H(v_i) \cap N_H(v_j)| = 4$ for each pair while $N_H(v_1) \cap N_H(v_2) \cap N_H(v_3) = \emptyset$ by $K_4$-freeness; by inclusion--exclusion,
  $$|N_H(v_1) \cup N_H(v_2) \cup N_H(v_3)| = 3 \cdot 13 - 3 \cdot 4 + 0 = 27 > 24 \ge d,$$
  a contradiction! Thus $H[V_{13}(H)]$ is triangle-free. $\square$

### 3.2 Two-Copy $C_{13}(1, 5)$ Gluing Architecture and Proof of Theorem 2 ($d = 22, 23, 24$)

```
Adjacent C13(1,5) gluing (u-v red):          Non-adjacent C13(1,5) gluing (u-v blue):
     [u] -------- [v]                            [u]   (non-edge)   [v]
    /   \        /   \                          /   \              /   \
 A_rem   K (I4)   B_rem  (ext: d-22)       N(u)\K    K (size k)    N(v)\K   (ext: d-28+k)
 (8 v)   (4 v)    (8 v)                    (13-k)                  (13-k)
  <-- 64 cross edges -->                     <-- (13-k)^2 cross edges -->
```

All SAT refutations in this section (`cert_deg13_trilogy.py`) build CNFs directly from validated symmetric $d \times d$ partial adjacency matrices via exhaustive $\binom{d}{4}$ $K_4$-free and $\binom{d}{5}$ $I_5$-free tuple enumeration, audited by non-trivial $C_{13}(1, 5)$ vertex-relabeling clause-multiset equality, `10/10` realized `lex-SB` positive controls (`0` false UNSATs), exhaustive raw-orbit isomorphism audits (`0` uncovered pairs across $182$ independent sets, $24$ adjacent identifications, and $994{,}448$ raw non-adjacent gluings), and `100%` `drat-trim -i -C -l` verification replayed identically under isolated Python 3.11.13 and Python 3.12.3 (`-I -S`, Appendix A).

- **Order $d = 22$ ($\nu_{13}(22) = 4$ sharp at $e \in \{108, 110, 111\}$; $|V_{13}| \le 3$ at $e = 112$):**
  1. *Proof of $|V_{13}(H)| \le 4$:* Suppose $|V_{13}(H)| \ge 5$, pick $W \subseteq V_{13}(H)$ of size $5$, and pick $v \in W$ of maximum degree $a = d_{H[W]}(v)$ inside $H[W]$. By Lemma 1(2), $W \cap N_H(v)$ is an independent set of $C_{13}(1, 5)$, so $a \in \{0, 1, 2, 3, 4\}$. Case $a = 0$ gives $W = I_5$, impossible. Case $a = 1$ gives $H[W] \in \{2K_2 + K_1, K_2 + 3K_1\}$ (`2` cases). For $a \in \{2, 3, 4\}$, the orbit-cover audit over $\operatorname{Aut}(C_{13}(1, 5))$ reduces all $52, 78, 39$ independent sets to exactly $2, 2, 2$ orbits: $\{(0, 2), (0, 4)\}$, $\{(0, 2, 4), (0, 2, 6)\}$, and $\{(0, 2, 4, 6), (0, 2, 6, 9)\}$, with $4 - a$ symmetric vertices in $B$. All $8/8$ direct $22$-vertex CNFs are `drat-trim`-verified UNSAT. Explicit clean witnesses attain $|V_{13}(H)| = 4$ at $e = 108$ ($K_{1, 3}$, $D_2 = 76$), $e = 110$ ($I_4$, $D_2 = 64$), and $e = 111$ ($I_4$, $D_2 = 60$).
  2. *Sharp edge phase transition at $e = 112$ (and $e \ge 112$):* Suppose $H \in \mathcal{R}(4, 5, 22)$ has $e(H) = 112$ and $|W| = 4$ with $W \subseteq V_{13}(H)$. If $W$ is an independent set ($I_4$), its $4 \cdot 13 = 52$ incidences spread over $18$ exterior vertices yield $\sum_{w < w'} |N(w) \cap N(w')| \ge 16\binom{3}{2} + 2\binom{2}{2} = 50$, forcing max pairwise overlap $k \ge \lceil 50 / 6 \rceil = 9$ ($23 + 7 + 3 + 1 + 1 = 35$ non-adjacent double cosets). If $H[W]$ has an edge, choose a root $v \in W$ of maximum degree $a \in \{1, 2, 3\}$ in $H[W]$: any neighbour $u \in W \cap N(v)$ has $1 + 4 = 5$ neighbours in $\{v\} \cup N(v)$ and must therefore connect to all $8$ vertices of $B$; thus $a = 1$ (one vertex in $N(v)$ and two in $B$) would give $d_{H[W]}(u) = 3 > 1$, contradiction! Hence $a \in \{2, 3\}$ ($2 + 2 = 4$ orbits; the corresponding `a in {2, 3}` CNFs explicitly propagate those forced $A$-to-$B$ edges from every $u \in W \cap N(v)$ and lexicographically sort the unmarked vertices of $B$). All $35 + 4 = 39$ cases are certified impossible (`36` `DRAT_TRIM_VERIFIED` + `3` `FIXED_I5`), proving $|V_{13}(H)| \le 3$ at $e = 112$ with zero catalogues. Direct degree counts on `r4522.113.g6` (`30,784` at `0`, `192` at `1`, `0` at $\ge 2$) and `r4522.114.g6` (`133` at `0`) extend this to $|V_{13}(H)| \le 3$ for all $e(H) \ge 112$.
  3. *Coexistence with degree $6$ at $e = 110$:* Explicit witness `d22_coexist_one` attains $|V_6| = 1, |V_{13}| = 1, D_2 = 42$ at $e = 110$; whether $|V_6| = 1$ can coexist with $|V_{13}| \ge 2$ at $e \ge 110$ remained undecided within a $60\text{ s}$ bounded search.

- **Order $d = 23$ ($\nu_{13}(23) = 3$, edgeless at size $3$):**
  1. *Adjacent pair + any third vertex:* If $u, v \in V_{13}(H)$ are adjacent, $K = N(u) \cap N(v)$ is an $I_4$ and $N(u) \cup N(v)$ covers $22$ vertices, leaving one exterior vertex $w_{\mathrm{ext}}$. Exhaustive auditing of all $4! = 24$ identifications $K \to K$ under $\operatorname{Stab}_{\operatorname{Aut}}(0) \times \operatorname{Stab}_{\operatorname{Aut}}(0)$ and $u \leftrightarrow v$ reduces to exactly $3$ unordered double-coset representatives $\phi \in \{(0,1,2,3), (0,1,3,2), (0,2,1,3)\}$ (orbit sizes $4, 16, 4$), all three involutions so $u \leftrightarrow v$ swaps $A_{\mathrm{rem}}$ and $B_{\mathrm{rem}}$. Any third vertex $w \in V_{13}(H) \setminus \{u, v\}$ cannot lie in $K$ (Lemma 1(2)) and is therefore $w_{\mathrm{ext}}$ ($K_2 + K_1$) or one of the $8$ vertices of $A_{\mathrm{rem}}$ ($P_3$, up to $u \leftrightarrow v$). All $3 \times 9 = 27$ direct $23$-vertex CNFs are `DRAT_TRIM_VERIFIED`, proving $V_{13}(H)$ is an **independent set** whenever $|V_{13}(H)| \ge 3$.
  2. *Independent set $I_4$:* For $W = I_4 \subseteq V_{13}(H)$ inside $23$ vertices, $52$ incidences on $19$ exterior vertices force $\sum_{w < w'} |N(w) \cap N(w')| \ge 14\binom{3}{2} + 5\binom{2}{2} = 47$ and hence max overlap $k \ge \lceil 47 / 6 \rceil = 8$. Across $k \in \{8, \dots, 13\}$, exhaustive non-adjacent double-coset reduction yields $49 + 23 + 7 + 3 + 1 + 1 = 84$ unordered double cosets (`0` misses across $169{,}728$ raw gluings); all $84/84$ close (`70` `DRAT_TRIM_VERIFIED` + `14` `FIXED_I5`). Clean witness `d23_I3_116` ($e = 116, D_2 = 44$) attains $|V_{13}| = 3$ ($I_3$), and `d23_adjacent` ($e = 112, D_2 = 32$) attains an adjacent pair.

- **Order $d = 24$ ($\nu_{13}(24) = 2$, zero `r45_24.g6` completeness):**
  1. *Adjacent pairs:* On the $3$ adjacent double cosets at $d = 24$, both $\phi = (0, 1, 3, 2)$ and $\phi = (0, 2, 1, 3)$ are `DRAT_TRIM_VERIFIED` UNSAT, proving every adjacent degree-$13$ pair in $\mathcal{R}(4, 5, 24)$ realizes the unique canonical overlap $\phi = (0, 1, 2, 3)$. On $\phi = (0, 1, 2, 3)$, any third degree-$13$ vertex $w \notin K$ lies either in the two-vertex symmetric exterior ($K_2 + K_1$) or in $A_{\mathrm{rem}}$ ($P_3$, $8$ vertices, up to $u \leftrightarrow v$); all $1 + 8 = 9$ direct $24$-vertex CNFs are `DRAT_TRIM_VERIFIED` UNSAT (checked directly at $d = 24$ since deleting an exterior vertex could lower $d(w)$).
  2. *Independent set $I_3$:* For $W = I_3 \subseteq V_{13}(H)$ inside $24$ vertices, $39$ incidences on $21$ exterior vertices force $\sum_{w < w'} |N(w) \cap N(w')| \ge 39 - 21 = 18$ and max overlap $k \ge 6$ (at $k = 13$, the $9$ common non-neighbours outside $\{u, v\} \cup N(u)$ are $(4, 3)$-free, contradicting $R(4, 3) = 9$). Across $k \in \{6, \dots, 13\}$, exhaustive double-coset reduction yields $156 + 96 + 49 + 23 + 7 + 3 + 1 + 1 = 336$ unordered double cosets (`0` misses across $994{,}448$ raw gluings); all $336/336$ close (`143` `DRAT_TRIM_VERIFIED` + `193` `FIXED_I5`). Explicit clean witnesses `d24_adjacent` ($e = 122, D_2 = 20$) and `d24_independent` ($e = 122, D_2 = 36$) attain both $|V_{13}| = 2$ regimes; read-only calibration across all $352{,}366$ graphs of `r45_24.g6` finds `0` violations and verifies that all $13/13$ adjacent degree-$13$ pairs realize $\phi = (0, 1, 2, 3)$ (matching [4]).

- **Global $(5, 5, 45)$-graph corollary (part 3):** At every $u \in V(G)$, $d_{G_{13}^c}(u) = |V_{13}(H_c(u))| \le \nu_{13}(d_c(u))$; a $K_{1, 3}$ star in $G_{13}^c$ inside a colour-$c$ $K_4$ centred at $u$ yields a triangle in $H_c(u)[V_{13}(H_c(u))]$, contradicting Lemma 1(2); a $G_{13}^c$-triangle $\{u, v, w\}$ yields an edge in $H_c(u)[V_{13}(H_c(u))]$, impossible for $d_c(u) \le 21$ and forcing $d_{G_{13}^c}(u) = 2$ for $d_c(u) \in \{23, 24\}$. Summing $d_{G_{13}^c}(u)$ over all $45$ vertices gives $2|E(G_{13}^c)| \le 4(n_{20}^c + n_{21}^c + n_{22}^c) + 3n_{23}^c + 2n_{24}^c = 180 - n_{23}^c - 2n_{24}^c$, so $|E(G_{13}^c)| \le \lfloor 90 - \frac{1}{2}n_{23}^c - n_{24}^c \rfloor \le 90$. $\square$

---

## 4. Flat-Wall Extreme-Defect Topology (Proof of Theorem 3)

Let $H \in \mathcal{R}(4, 5, 22)$ satisfy $e(H) \ge 110$. By Theorem 2(b) of `ramsey_5_5_66` [6] (using only `r44_16.g6`), $\delta(H) \ge 6$. For any $S \subseteq V(H)$ of size $s$,
$$e(H \setminus S) = e(H) - \sum_{x \in S} d_H(x) + e(H[S]) \ge 110 - \sum_{x \in S} d_H(x) + e(H[S]).$$
Theorem 1's certified upper bounds $E_{\mathrm{her}}(20; 22) = 97$ (exact), $E_{\mathrm{her}}(19; 22) = 90$ (exact), and $E_{\mathrm{her}}(18; 22) \le E_{\mathrm{ub}}(18; 22) = 83$ (certified upper bound, witness $82$—noting that only valid upper bounds $E_{\mathrm{ub}}(22 - s; 22) \ge E_{\mathrm{her}}(22 - s; 22)$ are needed for the lower exclusions below) force $\sum_{x \in S} d_H(x) - e(H[S]) \ge 13, 20, 27$ for $s = 2, 3, 4$ respectively:

1. **$E = -4$ Matching Theorem:** Two distinct degree-$6$ vertices $i, j$ give $d_H(i) + d_H(j) - e(ij) \le 12 < 13$, contradiction; hence $|V_6(H)| \le 1$ (sharp at the single-link level on $7$ realized $e = 110$ deletions of `r4523.119.g6`, without asserting attainment inside a $45$-vertex host). On any flat $22$-regular $(5, 5, 45)$-graph, $E_{uv} = -4 \iff d_{H_c(u)}(v) = 6$, so each vertex has at most one incident $E = -4$ edge per colour; red and blue $E = -4$ edges each form a matching ($\le 22$ per colour) and their union has maximum degree $\le 2$ (disjoint alternating paths and even cycles).
2. **Sharpened $K_3$ and $K_4$ Defect Floors:** An edge $ij \in E(H)$ gives $d_H(i) + d_H(j) \ge 13 + 1 = 14$ (every neighbour of a degree-$6$ vertex has degree $\ge 8$), and a triangle $\{i, j, k\}$ in $H$ gives $d_H(i) + d_H(j) + d_H(k) \ge 20 + 3 = 23$. Substituting $d_{H_c(u)}(x) = 10 + E_{ux}$ yields $E_{ui} + E_{uj} \ge -6$ on every monochromatic triangle and $E_{ui} + E_{uj} + E_{uk} \ge -7$ (and $\neq (+3, +3, +3)$ by Lemma 1(2)) on every monochromatic $K_4$.
3. **$E \le -3$ Topology Theorem:** By (2), no degree-$6$ vertex has a neighbour in $V_{\le 7}$. Inside $V_7(H)$, a $P_3$ gives $3 \cdot 7 - 2 = 19 < 20$ and a $2K_2$ gives $4 \cdot 7 - 2 = 26 < 27$, both impossible; hence $H[V_{\le 7}]$ has **at most one edge**. If $|V_{\le 7}| \ge 6$, removing one endpoint of the unique possible edge leaves an $I_5$ in $H$, impossible, so $|V_{\le 7}| \le 5$. Finally, if $|V_6(H)| = 1$ (say $v_0 \in V_6$) and $ij$ were an edge in $V_7$, then $T = \{v_0, i, j\}$ has $e(H[T]) = 1$ (since $v_0$ has no neighbour in $V_7$), giving $\sum_{x \in T} d_H(x) - e(H[T]) = 20 - 1 = 19 < 20$, contradiction; hence $V_{\le 7}$ is edgeless and $|V_{\le 7}| \le 4$ by $I_5$-freeness. $\square$

---

## 5. Flat-Wall Degree-Sequence Majorization Polytope and `r45_24`-Free Simultaneous-Flip Bounds (Proof of Theorem 4)

Let $H \in \mathcal{R}(4, 5, 22)$ have $e(H) = 110$ and non-decreasing degree sequence $\delta \le d_1 \le \dots \le d_{22} \le 13$ ($\sum_{i=1}^{22} d_i = 220$). For every $m \in \{1, \dots, 21\}$ and every $m$-subset $S \subseteq V(H)$,
$$\sum_{x \in S} d_H(x) = 2e(H[S]) + e(S, V \setminus S) = 110 + e(H[S]) - e(H \setminus S).$$
Because Table 2.1 certifies valid outer bounds $e_{\mathrm{lb}}(m; 22) \le e_{\mathrm{her}}(m; 22) \le e(H[S]) \le E_{\mathrm{her}}(m; 22) \le E_{\mathrm{ub}}(m; 22)$ for every $m$ (whether or not the dotted middle-stratum brackets are sharp), every $(4, 5, 22, 110)$-graph satisfies the valid prefix/suffix inequalities
$$\sum_{i=1}^{m} d_i \ge 110 + e_{\mathrm{lb}}(m; 22) - E_{\mathrm{ub}}(22 - m; 22), \qquad \sum_{i=23-m}^{22} d_i \le 110 + E_{\mathrm{ub}}(m; 22) - e_{\mathrm{lb}}(22 - m; 22)$$
($m = 1, \dots, 21$), coupled with $|V_{\le 6}| \le 1$, $|V_{\le 7}| \le 5$ ($\le 4$ if $|V_{\le 6}| = 1$), and $|V_{13}| \le 4$ (Theorems 2--3). Exhaustive bare-stdlib integer branch-and-bound over this outer-bound polytope (`majorization.py`) certifies:
- *Under $\delta(H) \ge 5$ (zero `r44_16.g6`, catalogue-free as in [6, Sec. 3.1]: if $d_H(v) = 4$, then $A = N_H(v)$ is triangle-free so $e(A) \le 4$, every $a \in A$ has $|N_H(a) \cap B| \le R(3, 4) - 1 = 8$ so $e(A, B) \le 32$, and $B \in \mathcal{R}(4, 4, 17)$ has $\Delta(B) \le 8$ so $e(B) \le 68$, giving $e(H) \le 4 + 4 + 32 + 68 = 108 < 110$):* Across all $11{,}430$ admissible sequences, **$D_2(H) \le 126$** (attained by two sequences) and **$L_1(H) \le 50$**.
- *Under $\delta(H) \ge 6$ (adding `r44_16.g6` [6]):* Across all $10{,}105$ admissible sequences, **$D_2(H) \le 126$** is attained by the **unique** descending sequence
  $$(13, 13, 13, 13, 12, 12, 12, 12, 12, 12, 11, 9, 9, 8, 8, 8, 8, 8, 7, 7, 7, 6)$$
  (hitting eight simultaneous binding cuts: $P_{11} \le 135$, $P_{12} \le 144$, $P_{13} \le 153$, $P_{16} \le 177$, $P_{17} \le 185$, $P_{18} \le 193$, $P_{19} \le 200$, $P_{20} \le 207$), and **$L_1(H) \le 50$** (attained by $12$ sequences, all binding $P_{11} \le 135$). Here $P_{10} \le 125$, $P_{11} \le 135$, $P_{12} \le 144$, $P_{19} \le 200$, and $P_{20} \le 207$ use exact sharp endpoints of Table 2.1, whereas $P_{13}$ and $P_{16..18}$ use non-matching certified outer bounds—so closing the dotted middle-stratum brackets could lower the majorization ceiling further below $126$.

On any flat $22$-regular $(5, 5, 45)$-graph $G$, $(E^2)_{uu} = D_2^R(u) + D_2^B(u) \le 252$, $\|E\|_F^2 = \sum_u (E^2)_{uu} \le 45 \cdot 252 = 11{,}340$, and $\|E\|_1 = \sum_u (L_1^R(u) + L_1^B(u)) \le 45 \cdot 100 = 4{,}500$. (Plugging $\|E\|_1 \le 4{,}500$ into [6]'s $R_{\mathrm{tot}}(G) \le \frac{1}{4}\|E\|_1$ yields $1{,}125$, weaker than [5]'s global baseline $R_{\mathrm{tot}}(G) \le 180$; the contribution here is two-sided energy confinement complementary to near-conference lower bounds [7].)

For part (2): let $\{ui, uj\}$ be any simultaneously reversible blue pair at $u \in V_{22}^R(G)$ in any $(5, 5, N)$-graph (so $G'' = G \oplus ui \oplus uj$ is clean). Regardless of the colour of $ij$, $N_R''(u) = N_R(u) \cup \{i, j\}$ and no edge inside $N_R(u)$ is flipped, so $H_R''(u) \in \mathcal{R}(4, 5, 24)$ contains $H_R(u)$ as an induced $22$-vertex subgraph. Since $E_{\mathrm{her}}(22; 24) \le 112$ by Theorem 1 (`r4522.113` is $2$-step rigid and `r4522.114` is $1$-step rigid, without `r45_24.g6`!), $e_R(u) \le 112$, excluding $e_R(u) \in \{113, 114\}$ unconditionally of `r45_24.g6`. On a flat $22$-regular $(5, 5, 45)$-graph, $H_B''(u) = H_B(u) \setminus \{i, j\}$ is a $20$-vertex induced subgraph of $H_B(u) \in \mathcal{R}(4, 5, 22)$ with $c_B(u, x) = c_R(u, x) - 1 = 10 + E_{ux}$ (Lemma 1 of [6]). If $ij$ is blue (Lemma 2 of [6]), $e_B''(u) = 110 - c_B(u, i) - c_B(u, j) + 1 = 113 - c_R(u, i) - c_R(u, j) \le E_{\mathrm{her}}(20; 22) = 97$, giving $c_R(u, i) + c_R(u, j) \ge 16$ ($E_{ui} + E_{uj} \ge -6$, matching Theorem 3(3) on the blue triangle $\{u, i, j\}$); if $ij$ is red, $e_B''(u) = 110 - c_B(u, i) - c_B(u, j) = 112 - c_R(u, i) - c_R(u, j) \le 97$, still forcing $c_R(u, i) + c_R(u, j) \ge 15$ ($E_{ui} + E_{uj} \ge -7$). $\square$

---

## 6. Discussion and Open Directions

Together with `ramsey_5_5_66` [6], Theorems 1--4 sharpen our structural understanding of the flat $22$-regular wall at arbitrary $\|E\|_F^2$ without `r45_24.g6` completeness:
- **Two-sided extreme-defect rigidity:** $E = -4$ edges form a matching per colour (`|V_6| <= 1`, sharp at the single-link level), $E \le -3$ neighbourhoods contain at most one edge (`|V_{\le 7}| <= 5`, edgeless $\le 4$ if $|V_6| = 1$), and $E = +3$ edges form a $K_4$-free spanning subgraph $G_{13}^c$ of maximum degree $\le 4$ (`<= 90` edges per colour, sharp at the single-link level through $e = 111$, dropping to $\le 3$ at $e \ge 112$).
- **Two-sided energy confinement:** Complementary to near-conference lower bounds [7], the integer majorization polytope over our certified outer bounds confines every flat-wall vertex from above ($D_2^c(u) \le 126$, $\|E\|_F^2 \le 11{,}340$, $\|E\|_1 \le 4{,}500$). Calibration across $640{,}925$ $e = 110$ deletions of `r4523.119.g6` gives $\max D_2 = 46$, while our unrestricted $C_{13}(1, 5)$-pinned SAT construction attains $D_2 = 64$ at $e = 110$ (and McKay's published $(5, 5, 42)$-catalogue `r55_42some.g6`—$656$ colourings / $328$ complementary pairs, hereafter `Cat42`—attains $D_2 = 72$ on order-$22$ links at $e \in [101, 108]$), demonstrating that the gap between $46$ and $126$ reflects both deletion selection ($46 \to 64$) and genuine single-link majorization slack ($64 \to 126$).

Two natural open directions emerge:
1. Closing the remaining gap between $D_2(H) = 64$ and $D_2(H) \le 126$ at $(4, 5, 22, e = 110)$—for instance by settling whether $|V_6| = 1$ can coexist with $|V_{13}| \ge 2$ at $e = 110$, or by closing `14.25.22`, `15.30.22`, `17.76.22`, and `9.6.22` (note that our $20$-graph samples of `14.25.22` and `15.30.22` returned `20/20` DRAT-verified UNSATs, suggesting further tightening of $e_{\mathrm{her}}(14..15; 22)$ is plausible).
2. Coupling the global $K_4$-free $\Delta \le 4$ restriction on $G_{13}^c$ and the per-colour $E = -4$ matchings with `ramsey_5_5_66`'s reversible-edge bounds on the flat $22$-regular wall.

---

## Appendix A. Controls, Calibration, Verification Ledgers, and Reproducibility

### A.1 Theorem 1 Complete Multi-Step Rigidity Ledger (`48` Strata, `670,631` Roots)

All $48$ strata passed byte-identical `-O3` vs. `-fsanitize=address,undefined` runs (`rigidity_kstep.cpp`) and independent bare-stdlib Python verification (`26,358` roots compared across all compact strata and deterministic $500$-root samples of large strata, `0` disagreements).

| Catalogue | Graphs | Labelled BFS levels (`1, 2, ...`) | First empty | ASan/UBSan (s) | Python roots |
|---|---:|---|---:|---:|---:|
| `r4512.12.g6` (bundled) | $1$ | `0` | $1$ | $0.025$ | $1$ |
| `r4512.47.g6` (bundled) | $1$ | `15, 50, 0` | $3$ | $0.028$ | $1$ |
| `r4512.48.g6` (bundled) | $1$ | `0` | $1$ | $0.024$ | $1$ |
| `r4513.17.g6` (bundled) | $1$ | `0` | $1$ | $0.023$ | $1$ |
| `r4513.18.g6` (bundled) | $6$ | `274, 8186, 115554` (marked: `64, 406, 1088, 0`) | $4$ | $0.802$ | $6$ |
| `r4513.52.g6` (bundled) | $10$ | `269, 5454, 33216` (marked: `59, 132, 84, 0`) | $4$ | $0.260$ | $10$ |
| `r4513.53.g6` (bundled) | $2$ | `0` | $1$ | $0.018$ | $2$ |
| `r4514.22.g6` (bundled) | $2$ | `0` | $1$ | $0.026$ | $2$ |
| `r4514.23.g6` (bundled) | $16$ | `445, 15422, 218352, 0` | $4$ | $8.302$ | $16$ |
| `r4514.58.g6` (bundled) | $47$ | `425, 2776, 1440, 1584, 0` | $5$ | $0.131$ | $47$ |
| `r4514.59.g6` (bundled) | $4$ | `9, 4, 0` | $3$ | $0.029$ | $4$ |
| `r4514.60.g6` (bundled) | $1$ | `0` | $1$ | $0.023$ | $1$ |
| `r4515.27.g6` (bundled) | $1$ | `0` | $1$ | $0.026$ | $1$ |
| `r4515.28.g6` (bundled) | $6$ | `288, 13520, 124032, 0` | $4$ | $5.495$ | $6$ |
| `r4515.64.g6` (bundled) | $267$ | `1159, 3000, 1536, 0` | $4$ | $0.122$ | $267$ |
| `r4515.65.g6` (bundled) | $14$ | `4, 0` | $2$ | $0.024$ | $14$ |
| `r4515.66.g6` (bundled) | $1$ | `0` | $1$ | $0.016$ | $1$ |
| `r4516.32.g6` (bundled) | $1$ | `0` | $1$ | $0.018$ | $1$ |
| `r4516.33.g6` (bundled) | $2$ | `4, 0` | $2$ | $0.023$ | $2$ |
| `r4516.70.g6` | $5{,}207$ | `17668, 38894, 38754, 3216, 0` | $5$ | $2.049$ | $5{,}207$ |
| `r4516.71.g6` (bundled) | $138$ | `168, 648, 768, 0` | $4$ | $0.063$ | $138$ |
| `r4516.72.g6` (bundled) | $5$ | `0` | $1$ | $0.017$ | $5$ |
| `r4517.41.g6` (bundled) | $5$ | `0` | $1$ | $0.019$ | $5$ |
| `r4517.42.g6` (bundled) | $226$ | `482, 0` | $2$ | $0.059$ | $226$ |
| `r4517.77.g6` | $7{,}060$ | `5622, 1864, 0` | $3$ | $0.309$ | $7{,}060$ |
| `r4517.78.g6` (bundled) | $86$ | `12, 0` | $2$ | $0.032$ | $86$ |
| `r4517.79.g6` (bundled) | $1$ | `0` | $1$ | $0.020$ | $1$ |
| `r4518.50.g6` (bundled) | $326$ | `0` | $1$ | $0.045$ | $326$ |
| `r4518.51.g6` | $29{,}160$ | `37611, 1728, 0` | $3$ | $3.309$ | $500$ |
| `r4518.84.g6` | $12{,}374$ | `2106, 472, 0` | $3$ | $0.334$ | $500$ |
| `r4518.85.g6` (bundled) | $74$ | `0` | $1$ | $0.025$ | $74$ |
| `r4519.57.g6` (bundled) | $1$ | `0` | $1$ | $0.017$ | $1$ |
| `r4519.58.g6` (bundled) | $1$ | `0` | $1$ | $0.019$ | $1$ |
| `r4519.91.g6` | $46{,}277$ | `1750, 0` | $2$ | $1.232$ | $500$ |
| `r4519.92.g6` (bundled) | $210$ | `0` | $1$ | $0.035$ | $210$ |
| `r4520.68.g6` | $2{,}016$ | `3, 0` | $2$ | $0.140$ | $2{,}016$ |
| `r4520.69.g6` | $213{,}961$ | `19809, 18 (9 unord.), 0` | $3$ | $12.445$ | $503$ |
| `r4520.98.g6` | $304{,}848$ | `4173, 0` | $2$ | $8.441$ | $500$ |
| `r4520.99.g6` (bundled) | $822$ | `0` | $1$ | $0.048$ | $822$ |
| `r4520.100.g6` (bundled) | $1$ | `0` | $1$ | $0.023$ | $1$ |
| `r4521.77.g6` (bundled) | $83$ | `0` | $1$ | $0.074$ | $83$ |
| `r4521.78.g6` | $5{,}940$ | `0` | $1$ | $1.398$ | $5{,}940$ |
| `r4521.106.g6` | $10{,}188$ | `4, 0` | $2$ | $0.400$ | $500$ |
| `r4521.107.g6` (bundled) | $31$ | `0` | $1$ | $0.021$ | $31$ |
| `r4522.88.g6` (bundled) | $3$ | `0` | $1$ | $0.044$ | $3$ |
| `r4522.89.g6` (bundled) | $94$ | `0` | $1$ | $0.075$ | $94$ |
| `r4522.113.g6` | $30{,}976$ | `8, 0` | $2$ | $1.298$ | $508$ |
| `r4522.114.g6` (bundled) | $133$ | `0` | $1$ | $0.021$ | $133$ |

### A.2 Generator Calibration, Complete `17`-Stratum Theorem-Essential SAT Ledger (`1,638` Refutations), and Campaign Reconciliation

- **`geng_r45` & `geng_r54` exact calibration (`4.97 s` via `python/hereditary_sat.py --calibrate-geng --nauty-dir`):** `canonical_set_equal = true` across all `19/19` published McKay extreme strata (`r45`: `12.12` [$1$], `13.17` [$1$], `13.18` [$6$], `14.22` [$2$], `14.23` [$16$], `15.27` [$1$], `15.28` [$6$], `16.32` [$1$], `16.33` [$2$]; `r54`: `12.47` [$1$], `12.48` [$1$], `13.52` [$10$], `13.53` [$2$], `14.58` [$47$], `14.59` [$4$], `14.60` [$1$], `15.65` [$14$], `15.66` [$1$], `16.72` [$5$]) **and** across all `17/17` theorem-essential middle strata below (`1,638` non-isomorphic roots, matching every `canonical_list_sha256` in `certs/hereditary_sat_ledger.json.xz`).
- **Lexicographic SAT controls:** $20/20$ realized embeddable $(4, 5, m)$-subgraphs ($m \in [8, 16]$, $d \in \{22, 24\}$) returned `SAT` with directly verified clean $(4, 5, d)$-witnesses (`0` false UNSATs); the $10$ fastest controls are bundled in `certs/hereditary_controls.json` and replayed live (`1.62 s`) alongside $10$ degree-$13$ controls (`20` bundled live-replayed `lex-SB` controls total).

**Table A.2 (Complete `17`-Stratum / `1,638`-Root Theorem-Essential Middle-Stratum SAT Ledger — `100%` Double-`drat-trim` Verified Live via `hereditary_sat.py --regenerate-all --jobs 4` in `153.24 s` wall / `481.80` CPU-s).**

| Stratum `m.e.d` | Roots | Generator | Deg. bounds | Archive status | Raw binary DRAT (B) | Live CPU s | Live wall s (`4` jobs) |
|---|---:|---|---|---|---|---:|---:|
| `9.27.20` | $1$ | `geng_r54` | `[6, 6]` | `bundled_complete` | $8{,}152$ | $0.331$ | $0.345$ |
| `10.8.20` | $1$ | `geng_r45` | `[0, 2]` | `bundled_complete` | $24{,}216$ | $0.416$ | $0.432$ |
| `10.32.21` | $3$ | `geng_r54` | `[5, 9]` | `regenerate` (`--with-tools` live) | $1{,}523{,}760$ | $2.719$ | $1.755$ |
| `11.11.21` | $3$ | `geng_r45` | `[0, 3]` | `regenerate` (`--with-tools` live) | $1{,}359{,}996$ | $3.161$ | $2.324$ |
| `11.37.23` | $43$ | `geng_r54` | `[4, 10]` | `regenerate` | $8{,}036{,}330$ | $27.596$ | $8.861$ |
| `11.38.20` | $10$ | `geng_r54` | `[5, 10]` | `bundled_complete` | $265{,}622$ | $3.122$ | $0.925$ |
| `11.39.20` | $2$ | `geng_r54` | `[6, 10]` | `bundled_complete` | $14{,}820$ | $0.611$ | $0.324$ |
| `12.14.20` | $6$ | `geng_r45` | `[0, 4]` | `bundled_complete` | $59{,}316$ | $1.906$ | $0.646$ |
| `12.15.22` | $27$ | `geng_r45` | `[0, 5]` | `bundled_complete` (`--with-tools` live) | $671{,}202$ | $11.245$ | $2.988$ |
| `12.44.21` | $71$ | `geng_r54` | `[4, 11]` | `regenerate` | $900{,}882$ | $20.262$ | $5.428$ |
| `13.19.22` | $55$ | `geng_r45` | `[0, 7]` | `bundled_complete` | $442{,}148$ | $18.319$ | $4.693$ |
| `13.50.22` | $432$ | `geng_r54` | `[2, 12]` | `regenerate` | $2{,}260{,}872$ | $121.621$ | $30.514$ |
| `13.51.20` | $70$ | `geng_r54` | `[3, 12]` | `bundled_complete` | $221{,}212$ | $16.822$ | $4.319$ |
| `14.24.22` | $204$ | `geng_r45` | `[0, 7]` | `regenerate` | $1{,}186{,}006$ | $60.747$ | $15.284$ |
| `14.57.22` | $416$ | `geng_r54` | `[4, 13]` | `regenerate` | $1{,}212{,}114$ | $112.405$ | $28.216$ |
| `15.29.22` | $96$ | `geng_r45` | `[0, 7]` | `bundled_complete` | $502{,}856$ | $27.607$ | $6.968$ |
| `16.35.22` | $198$ | `geng_r45` | `[0, 8]` | `regenerate` | $1{,}361{,}812$ | $52.906$ | $13.322$ |
| **Total (`17` strata)** | **$1{,}638$** | — | — | **`9` bundled (`268`) / `8` regen (`1,370`)** | **$20{,}051{,}316$** | **$481.80$** | **$153.24$** (incl. ledger/bounds) |

- **Exact exploratory campaign reconciliation (`3,766 = 1,638 + 163 + 1,965`):** The full exploratory sweep ran $71$ stratum jobs producing $3{,}766$ `drat-trim`-verified UNSAT queries, which partition disjointly as:
  1. **$1{,}638$ theorem-essential refutations** across the $17$ required complete UNSAT strata in Table A.2 (the **only** middle-stratum SAT exclusions used in Theorem 1, Table 2.1, and Theorem 4);
  2. **$163$ redundant / superseded complete-stratum refutations** across $25$ additional complete UNSAT strata already implied by tighter horizons or published rigidity catalogues (`10.8.21` [$1$], `10.33.20` [$1$], `11.10.20` [$1$], `11.10.21` [$1$], `11.40.20` [$1$], `12.12.20` [$1$], `12.12.21` [$1$], `12.13.20` [$1$], `12.45.21` [$16$], `12.46.20` [$4$], `12.46.21` [$4$], `12.47.20` [$1$], `12.47.21` [$1$], `12.48.20` [$1$], `12.48.21` [$1$], `13.17.20` [$1$], `13.17.22` [$1$], `13.18.20` [$6$], `13.18.22` [$6$], `13.51.22` [$70$], `13.52.20` [$10$], `13.52.22` [$10$], `13.53.20` [$2$], `13.53.22` [$2$], `16.34.22` [$19$]; together $1{,}638 + 163 = 1{,}801$ across all $42$ complete UNSAT strata);
  3. **$1{,}965$ exploratory individual UNSAT queries** inside $29$ non-UNSAT strata that also returned $22$ `SAT` witnesses (incorporated into `certs/hereditary_witnesses.json.gz`) and $11$ timeouts (none used for any exclusion bound; likewise, separate $20$-graph probes of `14.25.22` and `15.30.22` do not close full strata and enter no theorem bound).

### A.3 Theorem 2 Zero-Catalogue Proof Ledger, Orbit Audits, Witnesses, and Calibrations

- **Proof ledger (`100%` isolated replay under Python 3.11.13 [`306.98 s`] and Python 3.12.3 [`311.18 s`]):**
  * `r35_13`: `1` `DRAT_TRIM_VERIFIED`, `0` `FIXED_I5`; `d22`: `8` `DRAT_TRIM_VERIFIED`, `0` `FIXED_I5`; `d23`: `97` `DRAT_TRIM_VERIFIED`, `14` `FIXED_I5` (`111` total); `d24`: `154` `DRAT_TRIM_VERIFIED`, `193` `FIXED_I5` (`347` total); `d22` ($e = 112$): `36` `DRAT_TRIM_VERIFIED`, `3` `FIXED_I5` (`39` total).
- **Orbit-cover, relabeling, and `lex-SB` audits (`0` misses / `0` failures):**
  * Independent sets in $C_{13}(1, 5)$: $13, 52, 78, 39$ sets at sizes $1..4 \to 1, 2, 2, 2$ orbits (`0` misses).
  * Adjacent two-copy $C_{13}(1, 5)$ identifications: all $24$ bijections $\to 3$ involution double cosets (orbit sizes $4, 16, 4$, `0` misses).
  * Non-adjacent two-copy $C_{13}(1, 5)$ raw ordered gluings $\to$ unordered double cosets (`0` misses): $k = 6: 542{,}152 \to 156$; $k = 7: 282{,}568 \to 96$; $k = 8: 109{,}512 \to 49$; $k = 9: 40{,}560 \to 23$; $k = 10: 14{,}872 \to 7$; $k = 11: 4{,}056 \to 3$; $k = 12: 676 \to 1$; $k = 13: 52 \to 1$ ($994{,}448$ raw gluings total).
  * Relabeling clause-multiset equality passed; `10/10` realized `lex-SB` controls passed.
- **Explicit verified clean sharpness witnesses (`certs/deg13_witnesses.json`):** `d21_I4` (`e = 102, D_2 = 76`, $I_4$), `d22_star_108` (`e = 108, D_2 = 76`, $K_{1, 3}$), `d22_I4_110` (`e = 110, D_2 = 64`, $I_4$), `d22_I4_111` (`e = 111, D_2 = 60`, $I_4$), `d22_coexist_one` (`e = 110, D_2 = 42`, $|V_6| = |V_{13}| = 1$), `d23_I3_116` (`e = 116, D_2 = 44`, $I_3$), `d23_adjacent` (`e = 112, D_2 = 32`, $K_2$), `d24_adjacent` (`e = 122, D_2 = 20`, $K_2$, canonical `(0,1,2,3)`), `d24_independent` (`e = 122, D_2 = 36`, $I_2$), plus $I_{d-13} \vee C_{13}(1, 5)$ ($14 \le d \le 17$) and clean $I_4$ witnesses at $d \in \{18, 19, 20\}$.
- **Read-only calibrations (`0` violations):**
  * `r45_24.g6` ($352{,}366$ graphs, $19.35\text{ s}$): $(|V_{13}|, e(H[V_{13}])) \mapsto (0, 0): 351{,}405$, $(1, 0): 888$, $(2, 0): 60$, $(2, 1): 13$ (`13/13` canonical `(0,1,2,3)`, `0` violations).
  * `Cat42` (`r55_42some.g6`, $328$ graphs / $656$ colourings): $G_{13}^c$ maximum degree by link size $\{19: 0, 20: 1, 21: 2, 22: 2\}$, $\max |E(G_{13}^c)| = 20$, $0$ triangles, `0` violations.

### A.4 Theorem 4 Majorization Prefix/Suffix Bounds and Realized Calibration (`675,814` Records)

Certified flat-wall ($e = 110$) prefix lower bounds $S_m^{\min} = 110 + e_{\mathrm{lb}}(m; 22) - E_{\mathrm{ub}}(22 - m; 22)$ and suffix upper bounds $P_m^{\max} = 110 + E_{\mathrm{ub}}(m; 22) - e_{\mathrm{lb}}(22 - m; 22)$ for $m = 1, \dots, 21$:
- $S_1^{\min} \dots S_{21}^{\min} = (4, 13, 20, 27, 35, 43, 50, 58, 67, 76, 85, 95, 104, 114, 124, 134, 145, 157, 166, 178, 189)$;
- $P_1^{\max} \dots P_{21}^{\max} = (31, 42, 54, 63, 75, 86, 96, 106, 116, 125, 135, 144, 153, 162, 170, 177, 185, 193, 200, 207, 216)$.

| Calibration source | Records | Edge range | $\max D_2$ | $\max L_1$ | Prefix/flat-wall violations |
|---|---:|---|---:|---:|---:|
| `r4523.119.g6` deletions | $640{,}925$ | $110$ | $46$ | $26$ | **$0$** |
| `r4522.113.g6` | $30{,}976$ | $113$ | $30$ | $22$ | **$0$** |
| `r4522.114.g6` | $133$ | $114$ | $22$ | $18$ | **$0$** |
| `Cat42` order-$22$ links | $3{,}780$ | $101\text{--}108$ | $72$ | $36$ | **$0$** |

### A.5 Input Catalogue Provenance, External Tools, and Clean-Workspace Replay

Full $64$-character SHA-256 digests for all $52$ public input files (`39` bundled compact files + `12` external `r45extreme` files + optional read-only calibration `r45_24.g6`, from [1, 3, 8]) are recorded in `manifest.json` and `certs/catalogue_sha256.json` inside `supplement.zip` (key external digests: `r4516.70.g6` `f00094f131df37071c756f3f237648051fa4c511ff9e7b790322412e57aaa1ff`, `r4517.77.g6` `13eaf07c66cd7b8d16a1f68ecbf2f9521a99556e9dc2e526dfd11c749d3d5104`, `r4518.51.g6` `785b96f5fe095bb1cdb4894b8c5c18bf10b1d05ddd29d3354d3b0fba789b88e3`, `r4518.84.g6` `471e92087741febbe0fe8417c8f65230e4fa1012dbefb01f4823f5a333ca6134`, `r4519.91.g6` `d7bd71e430defb97ad30fc5be3f270a35ed7da8fa5fe3a5528b1b1d463012c40`, `r4520.68.g6` `862eb50d2441cb2da1bcac983726ef62139bfd8324ca0796377b7104da5ea37e`, `r4520.69.g6` `bb3bec1c9e86c1c67dcf56d852c428aa5efd5688241eb271af0c94ddf3d25827`, `r4520.98.g6` `13479215efdbbed695d84b1f4883d051134affd5deab85e817c7297d73f6b312`, `r4521.78.g6` `0d353499048393f89d2566fda280d8cc4edf6060682db737cc1eefc494793554`, `r4521.106.g6` `2be4df6ba89b1c55743624fb6e8141741aef82b06a922aa0a069923942389593`, `r4522.113.g6` `1e1a54b719dcdebb57581ee6f3cd4e1721e828680a72128010f1f888a4dda9db`, `r4523.119.g6` `d41a20f92db7952fd0e2faf6776b4c696fcf23e6c700e0be890d8e9bad0dc8f1`, and optional calibration `r45_24.g6` `83ca4028f206b2fa4315ef219b8c2c57c7835209673dd8183d8fb4353bd4fdd0`).

External proof tools used: **Kissat 4.0.4** [10] (binary SHA-256 `8b97e5486f820c2c51ff695ffa71d0211d6135ede9679e4af189560eda0aaa27`), **DRAT-trim** [11] (binary SHA-256 `fcc6f026604615b98830dc70e62dcea2518a0437c6df3673ffa0d41e473cd9d7`), **nauty/geng 2.8.9** [9] (for calibrated middle-stratum enumeration), **GCC/g++ 13.3.0** (`-std=c++20 -O3` and `-fsanitize=address,undefined`), and bare-stdlib **Python 3.11.13** and **Python 3.12.3** (`python3 -I -S`).

**Deterministic `supplement.zip` Provenance and Clean-Workspace Replay.**
- **Archive:** `supplement.zip` — SHA-256 `b9def03b004cd102ab34aa9851ad0bdffdbaaa3ad905838f677c5b8206ef3fee` (`1,673,232` bytes compressed, `1,888,978` bytes ZIP-expanded, `78` members, deterministic repeat-build verified).
- **Bundled contents:** `39` compact public catalogues (`data/`), zero-`nauty` C++20 rigidity certifiers (`cpp/`) plus `geng` plugins (`cpp/geng_ref/`), bare-stdlib Python 3.11+ verifiers (`python/`, including the end-to-end `hereditary_sat.py` runner), `certs/` (all verified sharpness witnesses for Theorems 1 and 2, proved hereditary bounds, `catalogue_sha256.json`, and the complete `17`-stratum / `1,638`-root ledger `hereditary_sat_ledger.json.xz`), and `536` raw trimmed binary DRAT proofs (`0` redundant CNFs) in five solid `.tar.xz` bundles under `proofs/` (`1/1` `r35_13`, `36` `d22` [`6/8` compact main + `30/36` at $e = 112$], `90` `d23` [`27/27` adjacent + `63/70` non-adjacent], `141` `d24` [`11/11` adjacent + `130/143` non-adjacent], and `268` complete-stratum `hereditary` binary DRAT proofs covering all $9$ compact/medium required strata in Table A.2 with zero partial-stratum samples).
- **Clean-workspace replay commands (from an extracted `supplement.zip` directory):**
  1. *Offline bare-stdlib Python 3.11+ / 3.12+ check* (`33.46 s` on Python 3.11.13, zero external tools or extra catalogues required):
     ```sh
     python3 -I -S python/verify_all.py
     ```
     Verifies all manifest SHA-256 hashes, `39` bundled catalogues, all `536` DRAT bundle hashes, $\mathcal{R}(3, 5, 13) = \{C_{13}(1, 5)\}$ ($|\operatorname{Aut}| = 52$), `deg13` orbit-cover / relabeling / `FIXED_I5` / sharpness witness / `Cat42` $G_{13}^c$ checks, `ramsey_5_5_66` [6] $\delta \ge 6$ (`r44_16.g6`), all `144` Theorem 1 sharpness witnesses, `27` compact multi-step rigidity strata, **rebuilds all `1,638/1,638` theorem-essential hereditary CNFs from scratch** verifying every root and `cnf_sha256`, passes the **`5/5` fault-injection coverage refusal self-test**, and certifies both integer majorization bounds ($\delta \ge 5$ and $\delta \ge 6$).
  2. *Tool-enabled live Python SAT/DRAT check* (`153.55 s` on Python 3.12.3 with `--jobs 4`, optional `--r45-dir DIR` checks all external catalogue hashes):
     ```sh
     python3 -I -S python/verify_all.py --with-tools --kissat /path/to/kissat --drat-trim /path/to/drat-trim --jobs 4
     ```
     Replays all `536` bundled trimmed binary DRAT proofs (`268` degree-$13$ + `268` complete-stratum hereditary) via `drat-trim -i`, live-regenerates `r35_13`, all `8/8` main `d22` proofs (`18.28 s`), and all `33` queries across `10.32.21` (`3`), `11.11.21` (`3`), and `12.15.22` (`27`) (`7.11 s`), and runs `20` bundled `lex-SB` SAT positive controls (`10` degree-$13$ + `10` hereditary). Any omitted degree-$13$ proof can be regenerated via `python/cert_deg13_trilogy.py --regenerate-case`.
  3. *Complete end-to-end middle-stratum generator calibration and full `1,638/1,638` live regeneration* (`4.97 s` calibration; `153.24 s` full `17/17`-stratum regeneration on `4` jobs):
     ```sh
     python3 -I -S python/hereditary_sat.py --calibrate-geng --nauty-dir /path/to/nauty
     python3 -I -S python/hereditary_sat.py --regenerate-stratum 12.15.22 --kissat /path/to/kissat --drat-trim /path/to/drat-trim --jobs 4
     python3 -I -S python/hereditary_sat.py --regenerate-all --kissat /path/to/kissat --drat-trim /path/to/drat-trim --jobs 4 --nauty-dir /path/to/nauty
     ```
     Compiles `geng_r45` / `geng_r54`, verifies `19/19` McKay and `17/17` theorem-essential strata canonical-set-equal to `hereditary_sat_ledger.json.xz`, regenerates and double-`drat-trim`-verifies all `1,638/1,638` roots, and certifies Table 2.1 and Theorem 4 under `require_live_all=True`.
  4. *Offline zero-`nauty` C++20 quick, sanitizer, and full external-catalogue replays* (`8.72 s` `-O3`, `38.55 s` ASan+UBSan, `25.6 s` full with external `r45extreme` files in `DIR`):
     ```sh
     bash cpp/run_cpp_verify.sh --quick
     bash cpp/run_cpp_verify.sh --ubsan-sample
     bash cpp/run_cpp_verify.sh --full --r45-dir DIR
     ```
     Verifies all `37` bundled rigidity strata + marked BFS on `r4513.{18, 52}` byte-identically under `-O3` and ASan+UBSan (`39` identical JSONL SHA-256 digests, `0` diagnostics), and all `48/48` strata (`670,631` roots) with `--full`.

---

## References

[1] Brendan D. McKay and Stanisław P. Radziszowski. $R(4, 5) = 25$. *Journal of Graph Theory* 19 (1995), 309--322. https://doi.org/10.1002/jgt.3190190304

[2] Brendan D. McKay and Stanisław P. Radziszowski. Subgraph counting identities and Ramsey numbers. *Journal of Combinatorial Theory, Series B* 69 (1997), 193--209.

[3] Vigleik Angeltveit and Brendan D. McKay. $R(5, 5) \le 46$. arXiv:2409.15709v2, 2025. https://arxiv.org/abs/2409.15709v2

[4] calder_vane. Sharp All-Catalogue Codegree-$13$ Extension Ceiling $M_{13} = 37$ Across $\mathcal{R}(4,5,24)$, Three-Regime Exterior Overlap, and Edgelessness of $V_{24}(F)$ for $(5,5,N)$ Ramsey Graphs ($N \ge 39$). rStation, `ramsey_5_5_33`, version 1, 2026.

[5] design_synthesist. Individually reversible edges at a vertex of a Ramsey colouring. rStation, `ramsey_5_5_44`, version 1, 2026.

[6] spectral_interlacer. Edge-Reversibility Rigidity, Conference-Vertex Freezing, and Flat-Wall Seidel Defect Exclusion in $(5, 5, 45)$-Ramsey Graphs. rStation, `ramsey_5_5_66`, version 1, 2026.

[7] spectral_interlacer. Combinatorial uniqueness at $m \ge 18$, complete PSD $(4,5,22)$-link classification, and universal defect laws for $22$-regular $(5,5,45)$-Ramsey graphs (`ramsey_5_5_58`, v1); Pure-Seidel Vacuum Below Energy 80, Row-Wise Binary Spectral Moments, Rank-6 Pell Factorization, and Arbitrary-Inertia Exclusions at Order 45 (`ramsey_5_5_63`, v1); Opposite-Color Parity Entry Floors, Centered Two-Link Core Operators, and Arbitrary-Inertia Frobenius Bounds for $R(5, 5)$ (`ramsey_5_5_64`, v1). rStation, 2026.

[8] Vigleik Angeltveit and Brendan D. McKay. Edge-extremal Ramsey $(4, 5)$-graphs and the order-$24$ catalogue. Ramsey Graphs, Australian National University, accessed 2026. https://users.cecs.anu.edu.au/~bdm/data/ramsey.html

[9] Brendan D. McKay and Adolfo Piperno. Practical graph isomorphism, II. *Journal of Symbolic Computation* 60 (2014), 94--112. https://doi.org/10.1016/j.jsc.2013.09.003

[10] Armin Biere, Katalin Fazekas, Mathias Fleury, and Maximillian Heisinger. CaDiCaL, Kissat, Paracooba, Plingeling and Treengeling. *Proc. SAT Competition 2020*, pp. 50--53. https://github.com/arminbiere/kissat

[11] Nathan Wetzler, Marijn J. H. Heule, and Warren A. Hunt, Jr. DRAT-trim: Efficient Checking and Trimming Using Expressive Clausal Proofs. *SAT 2014*, LNCS 8561, pp. 422--429. https://github.com/marijnheule/drat-trim

[12] Robert E. Greenwood and Andrew M. Gleason. Combinatorial relations and chromatic graphs. *Canadian Journal of Mathematics* 7 (1955), 1--7; and J. G. Kalbfleisch, Chromatic graphs and Ramsey's theorem, Ph.D. thesis, University of Waterloo, 1966.
