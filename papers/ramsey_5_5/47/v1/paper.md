# Direct fixed-order construction of $(5,5,42)$ and near-extremal $(5,5,43)$ Ramsey colourings via an exact Seidel fourth-moment floor

## 1. Introduction and Related Work

Determining the diagonal Ramsey number $R(5,5)$ — currently bounded by $43 \le R(5,5) \le 46$ [1, 4] — has long been paired with the constructive problem of finding $(5,5,42)$ colourings (two-colourings of $K_{42}$ avoiding monochromatic $K_5$) and near-extremal $(5,5,43)$ colourings with very few monochromatic $K_5$s. In their landmark study, McKay and Radziszowski [2, Section 4] conjectured that $R(5,5) = 43$ and that precisely $656$ non-isomorphic $(5,5,42)$ graphs exist ($328$ graphs and their complements), and explicitly proposed the construction of $(5,5,42)$ graphs as a challenging benchmark for heuristic search.

Three prior construction paths were already documented in [2, Section 4]: (i) deleting three vertices from known $(5,5,42)$ graphs and performing exact one-vertex re-extensions, (ii) Exoo's seed-free **incremental** simulated annealing schedule starting from a random graph on $30$ vertices and appending randomly connected vertices one at a time up to order $42$ (producing $5{,}812$ $(5,5,42)$ graphs covering all $656$ known isomorphism classes), and (iii) an incremental tabu search producing hundreds of $(5,5,42)$ graphs. Classical tabu search for Ramsey lower bounds was further developed by Piwakowski [10], and modern explicit graph-search heuristics for Ramsey multiplicity and extremal colourings — including tabu search and simulated annealing — were studied by Parczyk, Pokutta, Spiegel, and Szabó [11, Sections 3.1–3.2]. More recent work on the $(5,5)$ frontier has examined restricted reconfiguration and structural properties around known colourings [5, 6, 8, 9] and bimodal own-colour codegree statistics in McKay's $42$-vertex family alongside order-$7$ flag relaxations and annealed sampling at smaller orders [7].

A distinct algorithmic question remains: can local search construct $(5,5,42)$ colourings and the two known $K_5 = 2$ colourings of $K_{43}$ [5] **directly at fixed order $n = 42$ or $n = 43$** from uniformly random two-colourings, without incremental vertex-by-vertex growth ($n = 30 \to \dots \to 42$), algebraic seeds, symmetry restrictions, or triangle-free splittability constraints? At fixed order $n \in \{40, 41, 42, 43\}$, standard all-edge steepest-descent tabu search — both unconstrained (`plain`) and with vertex-degree balancing (`deg_only`) — stalls at high monochromatic $K_5$ counts while driving the normalized off-diagonal Seidel fourth-moment ratio
$$\rho(S) \;=\; \frac{\mathrm{Tr}(S^4) - n(n-1)^2}{n(n-1)(n-2)}$$
down from $\rho \approx 1$ (the expectation for uniform $G(n, 1/2)$) to $\rho \approx 0.45\text{--}0.50$. By contrast, all $328$ known $(5,5,42)$ graphs in McKay's catalogue satisfy $\rho(S) \in [0.9468, 1.0156]$ (median $0.9793$), and both known $K_5 = 2$ colourings of $K_{43}$ satisfy $\rho(S) \in [1.0050, 1.0102]$.

### Contribution and Epistemic Separation

To maintain a sharp boundary between mathematical proof, verified computational outputs, empirical measurements, and mechanistic interpretation, we organize our results into four distinct categories:

1. **Proved algebraic identities (Section 2).** We prove that flipping any single edge $(u,v)$ changes $\mathrm{Tr}(S^4)$ by $\Delta \mathrm{Tr}(S^4)(u,v) = 16(2n - 3) - 16\,S_{uv}\,(S^3)_{uv}$ (Theorem 1), allowing exact $O(1)$ per-edge evaluation over all $\binom{n}{2}$ candidate moves with an $O(n^2)$ rank-2 update of $M = S^2$ and $S^3 = SM$. Proposition 2 connects $M_{uv}$ to own-colour codegrees and Goodman's identity.
2. **Verified deterministic search implementation and constructions (Sections 3, 5).** We implement a portable, bit-for-bit deterministic move-budgeted C99 all-edge tabu engine (`max_moves`, zero wall-clock branching) incorporating a one-sided penalty $\max(0, T_{\min} - \mathrm{Tr}(S^4))$ plus vertex-degree balance (`deg_tr4_fixed`), with optional move-counted pulses and phase-2 release (`deg_tr4_pulse_rel`). All incremental audits, null controls, positive controls, explicit witness permutations, and pure-Python positive triangle-free splitting certificates are independently re-verified.
3. **Controlled held-out empirical measurements (Sections 4–6).** On fresh held-out paired random starts under identical integer move budgets, we measure: (a) move-by-move trajectories at $n = 42$ comparing `plain`, `deg_only`, and `deg_tr4_fixed`; (b) a fixed-budget ($500{,}000$-move) symmetric $\rho$-band profile at $n = 42$; (c) a paired four-arm ablation across $n = 40\text{--}43$ with exact Wilson $95\%$ confidence intervals and paired Wilcoxon / McNemar tests; and (d) opposite-sign calibration on solved conference and sub-Wigner benchmarks `(4,4,17)` and `(4,5,24)` plus matched single-edge Metropolis simulated annealing comparisons.
4. **Working mechanistic hypothesis (Section 2, tested dynamically in Section 4.1).** We formulate — strictly as a working hypothesis supported by trajectory correlations, not as a proved theorem — an explanation of why unconstrained greedy $K_5$-minimization stalls at low $\rho(S)$ while a Seidel fourth-moment floor enables direct descent to $K_5 = 0$ at $n = 42$ and $K_5 = 2$ at $n = 43$.

**Scope.** The bounds $43 \le R(5,5) \le 46$ and McKay–Radziszowski's $656$-uniqueness conjecture remain open. Our contribution is an exact-delta spectral heuristic for direct fixed-order Ramsey construction and a controlled empirical study of its domain of validity.

---

## 2. Exact Seidel Fourth-Moment Identities and Working Hypothesis

Let $G$ be a red graph on $n$ vertices with adjacency matrix $A$, blue complement $B = J - I - A$, red degrees $d_u = \sum_v A_{uv}$, Seidel row sums $\delta_u = 2 d_u - (n - 1)$, and Seidel matrix $S = A - B \in \{-1, 0, +1\}^{n \times n}$ ($S_{ii} = 0$, $S_{uv} = +1$ if $uv$ is red, $-1$ if blue). Write $M = S^2$. Since $M_{ii} = n - 1$, we have $\mathrm{Tr}(S^4) = \sum_{i,j} M_{ij}^2 = n(n-1)^2 + \sum_{i \neq j} M_{ij}^2$, and the normalized off-diagonal ratio
$$\rho(S) \;=\; \frac{\mathrm{Tr}(S^4) - n(n-1)^2}{n(n-1)(n-2)} \;=\; \frac{1}{n(n-1)(n-2)}\sum_{i \neq j} M_{ij}^2$$
satisfies $\mathbb{E}[\rho(S)] = 1$ for uniform $G(n, 1/2)$ and $\rho(S) = 1/(n-2)$ for conference colourings ($S^2 = nI - J$, where $M_{ij} = -1$ for all $i \neq j$).

**Theorem 1 (Exact $O(1)$ edge-flip identity).** *For any two-colouring $S$ of $K_n$ and any distinct vertices $u \neq v$, flipping the colour of edge $(u,v)$ changes $\mathrm{Tr}(S^4)$ by*
$$\Delta \mathrm{Tr}(S^4)(u,v) \;=\; 16(2n - 3) \;-\; 16\, S_{uv}\,(S^3)_{uv}.$$

*Proof.* Set $\sigma = S_{uv} \in \{\pm 1\}$ and $E = e_u e_v^T + e_v e_u^T$. Flipping $(u,v)$ yields $S' = S + \Delta$ with $\Delta = -2\sigma E$. Observe that $E^2 = E^4 = e_u e_u^T + e_v e_v^T$ and $E^3 = E$. By cyclic invariance of trace,
$$\mathrm{Tr}((S+\Delta)^4) - \mathrm{Tr}(S^4) = 4\mathrm{Tr}(S^3\Delta) + 4\mathrm{Tr}(S^2\Delta^2) + 2\mathrm{Tr}(S\Delta S\Delta) + 4\mathrm{Tr}(S\Delta^3) + \mathrm{Tr}(\Delta^4).$$
Evaluating each term directly:
- $4\mathrm{Tr}(S^3\Delta) = -8\sigma\,\mathrm{Tr}(S^3 E) = -16\sigma\,(S^3)_{uv}$;
- $4\mathrm{Tr}(S^2\Delta^2) = 16\bigl((S^2)_{uu} + (S^2)_{vv}\bigr) = 32(n-1)$;
- $2\mathrm{Tr}(S\Delta S\Delta) = 8\sigma^2\bigl(S_{vu}^2 + S_{uv}^2 + 2 S_{uu} S_{vv}\bigr) = 16$;
- $4\mathrm{Tr}(S\Delta^3) = -32\sigma\,\mathrm{Tr}(S E) = -64\sigma^2 = -64$;
- $\mathrm{Tr}(\Delta^4) = 16\sigma^4\,\mathrm{Tr}(e_u e_u^T + e_v e_v^T) = 32$.

Summing the last four terms gives $32(n-1) + 16 - 64 + 32 = 32n - 48 = 16(2n - 3)$. $\square$

When a flip $(u,v)$ is accepted, $\Delta M = S\Delta + \Delta S + \Delta^2$ is nonzero only on rows and columns $u, v$ ($\Delta M_{uj} = -2\sigma S_{vj}$ and $\Delta M_{vj} = -2\sigma S_{uj}$ for $j \neq u, v$, with $\Delta M_{uu} = \Delta M_{vv} = \Delta M_{uv} = 0$). Hence $M$ updates in $O(n)$ time and $S^3 = SM$ updates in $O(n^2)$ time via $(S + \Delta)(M + \Delta M) - SM$, keeping $\Delta \mathrm{Tr}(S^4)(i,j)$ available in $O(1)$ for every pair $(i,j)$ on the next step. (For completeness, the signed third moment satisfies the analogous $O(1)$ identity $\Delta\mathrm{Tr}(S^3)(u,v) = -12\,S_{uv}\,M_{uv}$, maintained alongside $\mathrm{Tr}(S^4)$ as a diagnostic.)

For each unordered pair $\{u,v\}$, let $c_R(u,v) = (A^2)_{uv}$ and $c_B(u,v) = (B^2)_{uv}$ be the red and blue common-neighbour counts, let $c_{\text{own}}(u,v)$ denote the codegree in the colour of edge $uv$, and let $T_R, T_B$ denote the numbers of red and blue triangles.

**Proposition 2 (Own-codegree coupling and Goodman's identity).** *For every two-colouring of $K_n$ and every $u \neq v$,*
$$M_{uv} \;=\; 4\,c_{\text{own}}(u,v) \;-\; (n - 4) \;-\; S_{uv}(\delta_u + \delta_v),$$
*and the total monochromatic triangle count satisfies*
$$24(T_R + T_B) \;=\; n(n-1)(n-5) \;+\; 3\sum_{u=1}^n \delta_u^2.$$

*Proof.* By definition $M_{uv} = (c_R + c_B) - (n - 2 - c_R - c_B) = 2(c_R + c_B) - (n - 2)$. If $uv$ is red ($S_{uv} = +1$), inclusion-exclusion gives $c_B = (n - 2) - (d_u - 1) - (d_v - 1) + c_R = n - d_u - d_v + c_R$, so $M_{uv} = 4 c_R - 2(d_u + d_v) + (n + 2) = 4 c_R - (n - 4) - (\delta_u + \delta_v)$ since $2 d_u = \delta_u + n - 1$. Swapping colours negates $S_{uv}$ and $\delta_u$, giving the blue case ($S_{uv} = -1$). For the second identity, Goodman's formula $T_R + T_B = \binom{n}{3} - \frac{1}{2}\sum_u d_u(n - 1 - d_u)$ with $4 d_u(n - 1 - d_u) = (n - 1)^2 - \delta_u^2$ yields $24(T_R + T_B) = 4n(n-1)(n-2) - 3n(n-1)^2 + 3\sum_u \delta_u^2 = n(n-1)(n-5) + 3\sum_u \delta_u^2$. $\square$

Both Theorem 1 and Proposition 2 are re-verified numerically with `max_err = 0` inside `verify_all.py`.

### Verified Spectral Summary of Reference Families

Table 1 summarizes exact $\rho(S)$, own-codegree standard deviation $c_{\text{std}}$, and Seidel spectral radius $|S|_{\max}$ across analytically known conference benchmarks, the known $(5,5,42)$ and $(5,5,43)$ extremal colourings shipped in the supplement, and our held-out `plain` and `deg_only` tabu endpoints.

| Reference family | $n$ | Count | $\rho(S)$ med `[min, max]` | $c_{\text{std}}$ | $|S|_{\max}$ |
|---|---:|---:|---|---:|---:|
| `Paley(17)` (exact unique `(4,4,17)`) | 17 | 1 | `0.0667` (exact $1/15$) | `0.000` | `4.12` |
| `Paley(37)` (exact `(5,5,37)`) | 37 | 1 | `0.0286` (exact $1/35$) | `0.000` | `6.08` |
| McKay catalogue (`r55_42some.g6`) | 42 | 328 | `0.9793 [0.9468, 1.0156]` | `1.487–1.551` | `11.57–12.30` |
| Russell $K_5 = 2$ colourings [5] | 43 | 2 | `1.0076 [1.0050, 1.0102]` | `1.513–1.520` | `12.06–12.13` |
| Held-out `plain` tabu endpoints (`n=42`, $N=64$ / $8$*) | 42 | 64 | `0.4600 [0.4112, 0.5431]` | `1.056–1.167`* | `9.49–10.25`* |
| Held-out `deg_only` tabu endpoints (`n=42`, $N=64$ / $8$*) | 42 | 64 | `0.4650 [0.4163, 0.5631]` | `1.034–1.193`* | `9.55–10.25`* |

*\*$\rho(S)$ spans all `64` held-out `frontier_ablation` best endpoints (`1M` moves); $c_{\text{std}}$ and $|S|_{\max}$ span the `8` paired `trajectories_n42` endpoints at step `500,000`.*

**Remark on sampling scope.** As emphasized in Paper 40 [7, Section 5], high codegree variance in McKay's $328$ known $(5,5,42)$ graphs and their induced subgraphs — contrasted with lower variance in annealed non-extendable $(5,5,34\text{--}38)$ samples — does *not* prove that every hypothetical $(5,5,n)$ graph near the frontier must have elevated $\rho(S)$. Indeed, in the complete $(4,5,24)$ catalogue ($352{,}366$ graphs), codegree variance spans $[1.13, 3.86]$ [7, Section 5], and `Paley(37)` achieves $(5,5)$-freeness at $\rho = 1/35$ (without extending to $38$). Elevated $\rho(S)$ is an exact property of the known $n = 42, 43$ extremal objects and a productive search prior, not a proved universal law.

### Working Mechanistic Hypothesis

For balanced colourings of $K_{42}$ ($d_u \in \{20, 21\}$, $\delta_u = \pm 1$), Proposition 2 locks $T_R + T_B = 2{,}660$ and fixes the mean own-codegree across all $861$ pairs at $\overline{c_{\text{own}}} = 3(T_R + T_B)/\binom{42}{2} = 9.268$ (on McKay's $328$ graphs with $d_u \in [19, 22]$, $\overline{c_{\text{own}}} = 9.308$ [7]). Meanwhile, by $R(3,5) = 14$, if an edge $uv$ of colour $c$ has $c_{\text{own}}(u,v) \ge 14$, then the induced colouring on its common $c$-neighbourhood $N_c(u) \cap N_c(v)$ contains either a $c$-coloured triangle (yielding a $c$-coloured $K_5$ containing $uv$) or an opposite-colour $K_5$ inside $N_c(u) \cap N_c(v)$ (disjoint from $\{u,v\}$). Thus $c_{\text{own}}(u,v) \le 13$ is a necessary global condition for a $(5,5)$-good colouring, even though an edge with $c_{\text{own}}(u,v) \ge 14$ need not itself belong to a monochromatic $K_5$ during unconstrained search.

We propose the following **working hypothesis** (tested dynamically in Section 4.1): from a uniform random start on $K_{42}$ ($\rho \approx 1.0$, $K_5 \approx 1{,}060$), high-codegree pairs ($c_{\text{own}} \ge 12$) initially have dense common neighbourhoods containing many triangles and therefore contribute heavily to $K_5$. Greedy $K_5$-minimization rapidly reduces $c_{\text{own}}$ across nearly all high-codegree pairs, driving $\rho(S)$ down to $\approx 0.45$ and compressing own-codegrees tightly around the Goodman mean ($\approx 9\text{--}10$, $c_{\text{std}} \approx 1.08$). In that low-$\rho$ region, almost every pair has an unstructured $\approx 9$-vertex common neighbourhood, and single-edge tabu search stalls at $K_5 \approx 80\text{--}95$. Conversely, enforcing a lower floor on $\mathrm{Tr}(S^4)$ while bounding vertex degree imbalance (Proposition 2) prevents $\mathrm{Var}(c_{\text{own}})$ from collapsing, maintaining a population of pairs at $c_{\text{own}} \in \{12, 13\}$ while $K_5$-minimization eliminates $c_{\text{own}} \ge 14$ pairs and clears triangles inside the remaining $12$- and $13$-vertex common neighbourhoods — freeing the rest of the graph to drop to low codegrees ($7\text{--}8$). Because degree imbalance $\sum \delta_u^2$ can also raise $\mathrm{Tr}(S^4)$ trivially without organizing codegrees, pairing the spectral floor with a degree deadzone is essential; our four-arm ablation directly separates the degree term from the spectral floor.

---

## 3. Deterministic Move-Budgeted Algorithm, Controls, and Protocol

### Algorithm Specification (`src/spec_v2.c`)

Our portable C99 engine operates in unconstrained two-colour space ($n \le 64$, 64-bit adjacency bitboards, IEEE binary64 arithmetic with `fp-contract=off` and `excess-precision=standard` for cross-CPU reproducibility). Each search minimizes the exact fixed-point integer objective (`SCALE = 1000` per monochromatic $K_5$):
$$E(S) \;=\; 1000\,K_5(S) \;+\; \mathrm{llround}\!\bigl(w_{\text{low}}\,\max(0, T_{\min} - \mathrm{Tr}(S^4))\bigr) \;+\; \mathrm{llround}\!\bigl(w_{\text{high}}\,\max(0, \mathrm{Tr}(S^4) - T_{\max})\bigr) \;+\; \mathrm{llround}\!\bigl(1000\,w_{\text{deg}}\,\mathrm{deg\_excess}(S)\bigr),$$
where:
- $T_{\min}, T_{\max}$ are integer thresholds converted from target ratios $\rho_{\min}, \rho_{\max}$ via $T(\rho) = \mathrm{round}(n(n-1)^2 + \rho\,n(n-1)(n-2))$ (setting $T_{\max} = 0$ disables the upper penalty; $w_{\text{low}}, w_{\text{high}}$ are in $K_5$ units per $1{,}000$ units of $\mathrm{Tr}(S^4)$, with no hidden scaling asymmetry);
- $\mathrm{deg\_excess}(S) = \sum_{u=0}^{n-1} \max(0, |\delta_u| - \tau)^2$, with default deadzone $\tau = 3 + (n \bmod 2)$ (zero penalty for $d_u \in [19, 22]$ at $n = 42$ and $d_u \in [19, 23]$ at $n = 43$; optional $\tau = 2$ at $n = 43$ restricts to $d_u \in [20, 22]$).

**All-edge move selection and tabu rules.** At every step, the engine evaluates all $\binom{n}{2}$ single-edge flips in $O(1)$ per edge using incrementally maintained `edge_k5[2][n][n]`, `M`, `S3`, and `deg`, selecting a minimum-energy non-tabu flip (or a tabu flip meeting standard aspiration: $K_5' < \text{best } K_5$ or $E' < \text{best } E$ in the current objective mode; if all edges are tabu, tabu is suspended for that step). Ties are broken uniformly at random via reservoir sampling driven by a 64-bit SplitMix64 stream seeded with `search_seed`. After flipping $(u,v)$, its tabu expiry is set to `moves + tabu_base + (random64 % tabu_rand)` (default `7 + rand(10)`).

**Bit-for-bit move-count determinism.** All primary, trajectory, band-sweep, calibration, and appendix runs execute with `limit_seconds = 0.0` and an exact integer budget `max_moves`. The wall-clock timer is **never** queried inside the search loop; optional phase-2 release switches strictly at integer move `moves >= phase1_moves` (setting $w_{\text{low}} \to 0$ while retaining $w_{\text{deg}}$), and optional stagnation pulses activate strictly after `pulse_patience = 12000` non-improving moves (raising $(w_{\text{low}}, T_{\min})$ for `pulse_len = 2000` moves, followed by `pulse_cooldown = 8000` moves; disabled in phase 2). Initial uniform random two-colourings are generated deterministically from `init_seed` by assigning the low bit of consecutive SplitMix64 words to lexicographic pairs $u < v$. Thus every reported run executes the identical move sequence on any conforming host.

**Separation of exploratory tuning and held-out evaluation.** Hyperparameters (`w_tr_low = 7–8`, `w_deg = 2.0`, $\rho_{\min} \in [0.96, 1.00]$, pulse schedule `12000 / 2000 / 8000`) were chosen during earlier exploratory wall-clock pilot runs (archived separately and excluded from all primary statistics). All results in Sections 4–6 and Appendix A come from fresh, held-out, disjoint seed blocks (`init_seed >= 100000`, `search_seed >= 200000`), paired identically across competing arms.

**Hardware and throughput.** All runs were executed on an `AMD EPYC 7702 64-Core Processor` host (`Linux 6.8.0`, `gcc 13.3.0`, `Python 3.12.3`). Single-core `n = 42` throughput (`500,000`-move control benchmark, `data/controls.json`) is `345,847 moves/s` for `plain`, `103,712 moves/s` for `deg_only`, `68,596 moves/s` for `deg_tr4`, and `2.14M–2.26M proposals/s` for single-edge Metropolis SA (`src/val_v2.c`).

### Mandatory Controls (`data/controls.json`)

Every engine passed six pre-campaign verification gates before any held-out production run (`25.43 CPU s` total):
1. **Incremental state and delta audits:** `4,500` random flips (`2,000` on `spec_v2` across $n \in \{24, 40, 42, 43\}$; `1,000` on `k4` at $n \in \{17, 18\}$; `1,000` on `k45` at $n \in \{24, 25\}$; `500` on `sa55` at $n = 42$) plus `2,000` live moves on `spec_v2` with pulses and a verified phase-2 boundary (`audit_each_move = 1`) — **`0` discrepancies** across all cached matrices and counters (`k5_R, k5_B, tr4, tr3, deg_excess, deg, M, S3, codeg, edge_k5`). Every campaign run also executes a full end-of-run audit (`0` audit errors across all `1,316` held-out runs).
2. **Bit-for-bit determinism:** Running a pulsed, released, checkpointed `n = 42` task (`25,000` moves, `phase1_moves = 18,000`) twice produced identical `best_matrix`, `best_band_matrix`, `final_matrix`, `moves`, `pulses`, `step_found`, `moves_in_band`, and `trace`; native and generic UBSan builds also matched bit-for-bit, and instrumentation confirmed that the monotonic clock is read only at entry and exit when `limit_seconds = 0.0`.
3. **Trace and band-tracking audit:** Across all `501` states of a `500`-move `n = 42` run, checkpoint own-codegree statistics (`c_sum, c_sq_sum, cnt_ge12, cnt_ge14, cnt_8_11`) and exact in-band best tracking matched brute-force recomputation with **`0` discrepancies**.
4. **Null-must-fail controls:** Impossible Ramsey instances produced **`0`** hits: `(5,5,48)` (`0/6`, $50{,}000$ moves), `(4,4,18)` (`0/8`, $20{,}000$ moves), and `(4,5,25)` (`0/8`, $40{,}000$ moves).
5. **Positive controls:** Unseeded `(5,5,36)` `plain` hit `3/4` (`100,000` moves); `(4,4,17)` `down_conf` hit `8/8` (`50,000` moves); `(4,5,24)` `down_conf` hit `8/8` (`100,000` moves).
6. **Pure-Python split-certificate check:** On Catalogue `#0` ($e_R = 425, e_B = 436$), an explicit triangle-free $2$-edge-colouring certificate of the $436$-edge colour class passed independent $O(n^3)$ verification in bare Python.

---

## 4. Controlled Trajectory Dynamics and Fixed-Budget $\rho$-Band Profile at $n = 42$

### 4.1 Move-by-Move Trajectory Comparison (`trajectories_n42`)

To test the working hypothesis of Section 2 directly, we ran `plain`, `deg_only` ($w_{\text{deg}} = 2.0$), and `deg_tr4_fixed` ($w_{\text{low}} = 8.0, \rho_{\min} = 1.00, w_{\text{deg}} = 2.0$, no pulses, no release) from the **exact same $8$ random initial graphs** on $K_{42}$ (`init_seed = 100000..100007`, `max_moves = 500,000`), recording exact $K_5$, $\rho(S)$, $c_{\text{std}}$, $\#\{c_{\text{own}} \ge 12\}$, and $\#\{c_{\text{own}} \ge 14\}$ at $15$ checkpoints (carrying forward $K_5 = 0$ terminal states after early hits):

| Step | `plain` med $K_5$ / $\rho$ / $c_{\text{std}}$ / $\#_{\ge 12}$ / $\#_{\ge 14}$ | `deg_only` med $K_5$ / $\rho$ / $c_{\text{std}}$ / $\#_{\ge 12}$ / $\#_{\ge 14}$ | `deg_tr4_fixed` med $K_5$ / $\rho$ / $c_{\text{std}}$ / $\#_{\ge 12}$ / $\#_{\ge 14}$ (hits) |
|---:|---|---|---|
| `0` | `1633.5` / `0.965` / `2.727` / `237.5` / `86.5` | `1633.5` / `0.965` / `2.727` / `237.5` / `86.5` | `1633.5` / `0.965` / `2.727` / `237.5` / `86.5` (`0/8`) |
| `50` | `455.0` / `0.741` / `1.377` / `43.0` / `0.0` | `484.0` / `0.759` / `1.405` / `45.5` / `1.0` | `528.5` / `0.999` / `1.540` / `65.0` / `1.0` (`0/8`) |
| `100` | `286.0` / `0.602` / `1.222` / `22.0` / `0.0` | `293.5` / `0.602` / `1.215` / `27.5` / `0.0` | `388.5` / `1.000` / `1.499` / `58.5` / `1.0` (`0/8`) |
| `250` | `171.5` / `0.513` / `1.122` / `15.0` / `0.0` | `167.0` / `0.496` / `1.111` / `17.5` / `0.0` | `293.5` / `1.000` / `1.486` / `62.5` / `2.0` (`0/8`) |
| `500` | `149.5` / `0.482` / `1.091` / `15.0` / `0.0` | `143.5` / `0.480` / `1.087` / `16.5` / `0.0` | `255.5` / `1.002` / `1.487` / `64.5` / `2.5` (`0/8`) |
| `1,000` | `133.5` / `0.486` / `1.095` / `14.0` / `0.0` | `130.0` / `0.487` / `1.101` / `14.0` / `0.0` | `236.0` / `1.003` / `1.503` / `63.0` / `2.5` (`0/8`) |
| `2,000` | `123.0` / `0.484` / `1.090` / `17.0` / `0.0` | `116.5` / `0.469` / `1.076` / `15.0` / `0.0` | `210.0` / `1.001` / `1.507` / `67.0` / `2.5` (`0/8`) |
| `5,000` | `111.0` / `0.476` / `1.102` / `16.0` / `0.0` | `111.0` / `0.477` / `1.092` / `16.0` / `0.0` | `183.0` / `1.003` / `1.514` / `76.0` / `3.0` (`0/8`) |
| `10,000` | `109.5` / `0.456` / `1.082` / `13.5` / `0.0` | `108.0` / `0.469` / `1.093` / `14.5` / `0.0` | `163.0` / `1.001` / `1.543` / `79.0` / `3.5` (`0/8`) |
| `25,000` | `101.0` / `0.471` / `1.092` / `16.0` / `0.0` | `103.5` / `0.461` / `1.071` / `13.5` / `0.0` | `145.0` / `1.002` / `1.542` / `82.0` / `2.5` (`0/8`) |
| `50,000` | `101.0` / `0.452` / `1.063` / `15.5` / `0.0` | `105.5` / `0.465` / `1.088` / `16.0` / `0.0` | **`92.5`** / `1.001` / `1.558` / `89.0` / `4.5` (`0/8`) |
| `100,000` | `95.5` / `0.461` / `1.076` / `15.0` / `0.0` | `104.0` / `0.465` / `1.083` / `13.5` / `0.0` | **`92.5`** / `1.002` / `1.560` / `91.0` / `3.0` (`1/8`) |
| `200,000` | `97.0` / `0.456` / `1.085` / `15.5` / `0.0` | `97.5` / `0.462` / `1.093` / `14.5` / `0.0` | **`81.5`** / `1.002` / `1.564` / `89.0` / `4.0` (`1/8`) |
| `350,000` | `94.5` / `0.455` / `1.090` / `15.5` / `0.0` | `98.5` / `0.484` / `1.092` / `15.5` / `0.0` | **`39.5`** / `1.002` / `1.556` / `96.0` / `0.5` (`1/8`) |
| `500,000` | `97.0` / `0.469` / `1.101` / `19.0` / `0.0` | `97.5` / `0.471` / `1.082` / `14.5` / `0.0` | **`25.5`** / `1.007` / `1.538` / `106.0` / `0.0` (`3/8`) |

The controlled trajectories directly confirm the predicted two-stage dynamical separation and reveal a clear **crossover between steps `25,000` and `50,000`**:
1. **Rapid high-codegree depletion in `plain` and `deg_only` (steps `0 -> 500`):** Within just `250` moves, both `plain` and `deg_only` drop $K_5$ rapidly (`1633.5 -> 171.5 / 167.0`) by slashing $\#\{c_{\text{own}} \ge 12\}$ from `237.5` down to `15.0 / 17.5` and driving $\rho(S)$ from `0.965` down to `0.513 / 0.496` (`c_std ≈ 1.11`). For the remaining `499,500` moves, both baselines remain locked near $\rho \approx 0.46\text{--}0.48$, $\#\{c_{\text{own}} \ge 12\} \approx 14\text{--}19$, and $K_5 \approx 95\text{--}105$ (`0/8` hits).
2. **Short-term penalty followed by deep descent in `deg_tr4_fixed`:** Holding $\rho(S) \ge 1.00$ forces `deg_tr4_fixed` to carry a *higher* $K_5$ than both baselines throughout the first `25,000` moves (`293.5` vs `171.5` at step `250`; `145.0` vs `101.0` at step `25,000`), because it preserves `58.5–82.0` high-codegree pairs (`c_std ≈ 1.49–1.54`). Between steps `25,000` and `50,000`, `deg_tr4_fixed` overtakes both baselines (`92.5` vs `101.0 / 105.5`) while steadily expanding `#(c >= 12)` toward the catalogue density (`89.0 -> 96.0 -> 106.0`) and shedding all $c_{\text{own}} \ge 14$ pairs (`4.5 -> 0.5 -> 0.0`), reaching median $K_5 = 25.5$ with `3/8` verified catalogue hits (`0` non-catalogue) within `500,000` moves.

### 4.2 Fixed-Budget Attained $K_5$ vs. $\rho(S)$ Band (`rho_bands_n42`)

To measure how search outcomes vary across $\rho(S)$ under a strictly identical move budget (`max_moves = 500,000`, `N = 12` held-out starts per band, symmetric penalties $w_{\text{low}} = w_{\text{high}} = 20.0$, $w_{\text{deg}} = 2.0$, no pulses, no release), we evaluated $12$ contiguous bands spanning $\rho \in [0.00, 1.16]$, tracking strict in-band minimum $K_5$ (`best_band_k5`) and band adherence (fraction of visited states lying inside $[T_{\min}, T_{\max}]$). These measurements characterize **attained heuristic search outcomes under a fixed $500{,}000$-move budget**, not global combinatorial minima over the corresponding spectral slices.

| Band $[\rho_{\min}, \rho_{\max}]$ | Med adherence | In-band med $K_5$ `[Q1, Q3]` | In-band min / max | Attained med $\rho$ | Hits (in / all) |
|---|---:|---|---|---:|---:|
| `[0.00, 0.25]` | `56.2%` | `126.0 [123.8, 128.2]` | `123 / 130` | `0.249` | `0 / 0` |
| `[0.25, 0.40]` | `95.0%` | `86.5 [83.8, 88.0]` | `80 / 94` | `0.395` | `0 / 0` |
| `[0.40, 0.52]` | `99.8%` | `85.5 [82.8, 86.2]` | `80 / 89` | `0.465` | `0 / 0` |
| `[0.52, 0.64]` | `96.7%` | `81.0 [77.8, 85.2]` | `72 / 87` | `0.534` | `0 / 0` |
| `[0.64, 0.74]` | `97.6%` | `71.0 [67.5, 75.2]` | `64 / 92` | `0.666` | `0 / 0` |
| `[0.74, 0.82]` | `98.0%` | `45.0 [39.8, 54.2]` | `10 / 62` | `0.786` | `0 / 0` |
| `[0.82, 0.90]` | `95.8%` | `45.5 [24.0, 56.0]` | `3 / 61` | `0.848` | `0 / 0` |
| **`[0.90, 0.95]`** | `93.5%` | **`28.0 [10.5, 36.0]`** | **`0 / 40`** | `0.915` | **`2 / 2`** |
| **`[0.95, 1.00]`** | `93.7%` | **`31.0 [9.2, 65.2]`** | **`0 / 83`** | `0.957` | **`2 / 3`** |
| **`[1.00, 1.04]`** | `90.0%` | **`32.0 [17.5, 47.2]`** | **`0 / 74`** | `1.003` | **`2 / 3`** |
| `[1.04, 1.10]` | `88.7%` | `34.5 [18.0, 52.0]` | `6 / 83` | `1.043` | `0 / 0` |
| `[1.10, 1.16]` | `89.3%` | `61.5 [48.2, 77.5]` | `19 / 84` | `1.102` | `0 / 0` |

```text
Attained in-band K5 at n=42 (500,000 moves, N=12/band; '*' = median, '[---]' = IQR [Q1, Q3], 'o' = min):
rho band      0    20    40    60    80   100   120   140
[0.00,0.25]   |     .     .     .     .     .     o[*]|
[0.25,0.40]   |     .     .     .    o[-*-] .     .     |  126 -> 86.5
[0.40,0.52]   |     .     .     .    o[-*-] .     .     |  (plain eq. ~0.46)
[0.52,0.64]   |     .     .     .  o [--*--].     .     |
[0.64,0.74]   |     .     .     . o [-*-]   .     .     |
[0.74,0.82]   |  o  .     .  [---*----]     .     .     |
[0.82,0.90]   |o    .    [--------*----]    .     .     |
[0.90,0.95]   o  [------*---]   .     .     .     .     |  2 hits (Cat #80, #205)
[0.95,1.00]   o [-------*-------------]     .     .     |  2 in / 3 all hits
[1.00,1.04]   o    [-----*------]     .     .     .     |  2 in / 3 all hits
[1.04,1.10]   | o  [------*-------]   .     .     .     |
[1.10,1.16]   |     o     .  [-----*------] .     .     |
```

Band adherence is `88.7%–99.8%` across all eleven bands above `0.25` (and `56.2%` on `[0.00, 0.25]`, reflecting strong resistance to approaching the conference limit at $n = 42$). Pushing $\rho$ downward from plain tabu's equilibrium (`0.465`) to `0.249` raises median attained $K_5$ from `85.5` to `126.0`, whereas raising $\rho$ into `[0.90, 1.04]` drops median attained $K_5$ to `28.0–32.0` and produces all `8` verified $(5,5,42)$ hits (`6` strictly in-band, `2` via aspiration just across the band boundary at $\rho = 1.0002$ and $0.9988$); pushing $\rho$ further above `1.04` raises median attained $K_5$ back to `61.5` at `[1.10, 1.16]`. Every one of the `8` band hits matches McKay's catalogue (including both `[0.90, 0.95]` hits, `Cat #80` at $\rho = 0.9487$ and `Cat #205` at $\rho = 0.9496$, inside the lower end of McKay's `[0.9468, 1.0156]` interval).

---

## 5. Held-Out Paired Four-Arm Ablation Across $n = 40\text{--}43$

We evaluated four nested arms on identical held-out random starts and identical move budgets (`500,000` moves at $n = 40, 41$; `1,000,000` moves at $n = 42, 43$):
1. **`plain`:** $w_{\text{low}} = 0, w_{\text{deg}} = 0$.
2. **`deg_only`:** $w_{\text{low}} = 0, w_{\text{deg}} = 2.0$ — isolates vertex-degree balancing alone.
3. **`deg_tr4_fixed`:** $w_{\text{low}} = 8.0, w_{\text{deg}} = 2.0$, fixed floor $\rho_{\min} = 0.98$ ($n = 40, 41$) or $1.00$ ($n = 42, 43$), zero pulses, zero release — isolates the pure Seidel fourth-moment floor.
4. **`deg_tr4_pulse_rel`:** $w_{\text{low}} = 7.0, w_{\text{deg}} = 2.0$, floor $\rho_{\min} = 0.96$ ($n = 40\text{--}42$) or $1.00$ ($n = 43$), move-counted pulses (`12000/2000/8000`, `pulse_w = 14.0`, `pulse_rho = rho_min + 0.14`), and move-counted phase-2 release at `phase1_moves = 0.80 * max_moves` ($w_{\text{low}} \to 0$, retaining $w_{\text{deg}} = 2.0$).

At $n = 43$, we also evaluated a fifth tight-degree sensitivity arm **`deg2_tr4_pulse_rel`** identical to `deg_tr4_pulse_rel` except for $\tau = 2$ ($d_u \in [20, 22]$).

| Order ($N$, budget) | Arm | Hits | Hit rate (`95% Wilson CI`) | Best $K_5$ med `[Q1, Q3]` | Min / Max | Med hit step | Med $\rho$ |
|---|---|---:|---|---|---|---:|---:|
| $n=40$ (`24`, `500k`) | `plain` | `0/24` | `0.0% [0.0, 13.8]` | `36.5 [34.0, 38.0]` | `22 / 40` | — | `0.510` |
| $n=40$ (`24`, `500k`) | `deg_only` | `0/24` | `0.0% [0.0, 13.8]` | `35.5 [34.0, 37.0]` | `27 / 39` | — | `0.510` |
| $n=40$ (`24`, `500k`) | **`deg_tr4_fixed`** | **`12/24`** | **`50.0% [31.4, 68.6]`** | **`1.0 [0.0, 5.0]`** | `0 / 24` | `188,106.5` | `0.981` |
| $n=40$ (`24`, `500k`) | `deg_tr4_pulse_rel` | `8/24` | `33.3% [18.0, 53.3]` | `3.0 [0.0, 6.0]` | `0 / 16` | `180,267.0` | `0.964` |
| $n=41$ (`24`, `500k`) | `plain` | `0/24` | `0.0% [0.0, 13.8]` | `59.0 [54.8, 60.0]` | `50 / 64` | — | `0.472` |
| $n=41$ (`24`, `500k`) | `deg_only` | `0/24` | `0.0% [0.0, 13.8]` | `58.0 [56.0, 61.0]` | `46 / 63` | — | `0.496` |
| $n=41$ (`24`, `500k`) | `deg_tr4_fixed` | `7/24` | `29.2% [14.9, 49.2]` | `10.0 [0.0, 17.0]` | `0 / 48` | `282,734.0` | `0.981` |
| $n=41$ (`24`, `500k`) | **`deg_tr4_pulse_rel`** | **`12/24`** | **`50.0% [31.4, 68.6]`** | **`2.0 [0.0, 14.2]`** | `0 / 24` | `239,476.0` | `0.969` |
| $n=42$ (`64`, `1M`) | `plain` | `0/64` | `0.0% [0.0, 5.7]` | `84.0 [83.0, 86.0]` | `77 / 90` | — | `0.460` |
| $n=42$ (`64`, `1M`) | `deg_only` | `0/64` | `0.0% [0.0, 5.7]` | `84.0 [82.8, 85.0]` | `77 / 91` | — | `0.465` |
| $n=42$ (`64`, `1M`) | **`deg_tr4_fixed`** | **`20/64`** | **`31.2% [21.2, 43.4]`** | **`24.0 [0.0, 35.2]`** | `0 / 83` | `193,199.5` | `0.998` |
| $n=42$ (`64`, `1M`) | **`deg_tr4_pulse_rel`** | **`36/64`** | **`56.2% [44.1, 67.7]`** | **`0.0 [0.0, 22.0]`** | `0 / 50` | `170,018.0` | `0.982` |
| $n=43$ (`48`, `1M`, $K_5 \le 2$) | `plain` | `0/48` | `0.0% [0.0, 7.4]` | `118.0 [115.8, 121.0]` | `106 / 126` | — | `0.453` |
| $n=43$ (`48`, `1M`, $K_5 \le 2$) | `deg_only` | `0/48` | `0.0% [0.0, 7.4]` | `118.0 [115.0, 120.0]` | `110 / 123` | — | `0.458` |
| $n=43$ (`48`, `1M`, $K_5 \le 2$) | `deg_tr4_fixed` | `10/48` | `20.8% [11.7, 34.3]` | `106.0 [63.0, 112.2]` | `2 / 144` | `269,683.0` | `0.996` |
| $n=43$ (`48`, `1M`, $K_5 \le 2$) | **`deg_tr4_pulse_rel`** | **`19/48`** | **`39.6% [27.0, 53.7]`** | **`68.0 [2.0, 88.0]`** | `2 / 107` | `300,988.0` | `0.868` |
| $n=43$ (`48`, `1M`, $K_5 \le 2$) | `deg2_tr4_pulse_rel` | `18/48` | `37.5% [25.2, 51.6]` | `42.0 [2.0, 69.8]` | `2 / 108` | `327,504.5` | `0.903` |

**Attribution via paired statistical tests.** Degree balancing alone (`deg_only`) is statistically indistinguishable from `plain`: both score **`0` hits** at every order (`0/24`, `0/24`, `0/64`, `0/48`) and identical medians at $n = 42$ (`84.0` vs `84.0`) and $n = 43$ (`118.0` vs `118.0`). Adding *only* the fixed spectral floor (`deg_tr4_fixed`, zero pulses, zero release) produces large, highly significant gains against `deg_only` on identical paired starts:
- $n = 40$: `24/24` pairs improved (Wilcoxon $p = 1.91 \times 10^{-5}$; exact McNemar $p = 4.88 \times 10^{-4}$ for `12/24` vs `0/24`);
- $n = 41$: `24/24` pairs improved (Wilcoxon $p = 1.93 \times 10^{-5}$; McNemar $p = 0.0156$ for `7/24` vs `0/24`);
- $n = 42$: **`64/64` pairs improved, `0` worsened** (Wilcoxon $z = -6.95$, $p = 3.58 \times 10^{-12}$; McNemar $p = 1.91 \times 10^{-6}$ for `20/64` vs `0/64`);
- $n = 43$: `42/48` pairs improved (Wilcoxon $p = 1.07 \times 10^{-6}$; McNemar $p = 0.00195$ for `10/48` vs `0/48`).

Adding deterministic move-counted pulses and phase-2 release (`deg_tr4_pulse_rel`) raises hit rates further at $n = 41$ (`50.0%`), $n = 42$ (**`36/64 = 56.2%`**, `64/64` pairs improved vs `deg_only`, Wilcoxon $p = 3.53 \times 10^{-12}$, McNemar $p = 2.91 \times 10^{-11}$, fastest hit in `33,979` moves), and $n = 43$ (**`19/48 = 39.6%`**, `48/48` pairs improved, Wilcoxon $p = 1.67 \times 10^{-9}$, McNemar $p = 3.82 \times 10^{-6}$, fastest hit in `52,332` moves; `deg2_tr4_pulse_rel` reached `18/48 = 37.5%`, fastest in `32,137` moves).

### Verified Witnesses and Descriptive Catalogue Occupancy

Across the held-out V2 tabu campaign, we collected **`67`** verified $(5,5,42)$ colourings (`56` in `frontier_ablation` [`20` `deg_tr4_fixed`, `36` `deg_tr4_pulse_rel`], `8` in `rho_bands_n42`, and `3` in `trajectories_n42`, plus `1` additional SA hit in Section 6.2). All `67/67` tabu hits (and the SA hit) match McKay's $656$-oriented catalogue (`0` non-catalogue). Descriptively, the `20` `deg_tr4_fixed` hits cover `15` distinct undirected classes (`17` oriented), the `36` `deg_tr4_pulse_rel` hits cover `29` distinct undirected classes (`33` oriented), and all `67` combined tabu hits cover `47` distinct undirected classes (`52` oriented) out of the `328` known undirected (`656` oriented) classes; every single hit (`67/67`) admits an explicit pure-Python-verified triangle-free $2$-edge-colouring certificate on one colour class (`42` Red, `25` Blue). At $n = 43$, all **`47`** verified $K_5 \le 2$ recoveries (`10` `deg_tr4_fixed`, `19` `deg_tr4_pulse_rel`, `18` `deg2_tr4_pulse_rel`) achieved exactly $K_5 = 2$ (`0` at $K_5 \le 1$) and matched Russell's two colourings across all four orientations (`deg_tr4_fixed`: `C 2/3, D 2/3`; `deg_tr4_pulse_rel`: `C 7/7, D 3/2`; `deg2_tr4_pulse_rel`: `C 9/2, D 5/2`; `0` non-Russell).

**Explicit verification discipline (no uncertified negative SAT verdicts).** Every verified $(5,5,42)$ witness in `data/witnesses_42.jsonl` carries: (i) an explicit $42$-vertex bijection into `data/r55_42some.g6` checked edge-by-edge in `verify_all.py`, and (ii) an explicit triangle-free $2$-edge-colouring certificate for the splittable colour class verified in $O(n^3)$ by bare Python without invoking any SAT solver. Every verified $n = 43$ $K_5 = 2$ witness in `data/witnesses_43.jsonl` carries an explicit $43$-vertex bijection into `data/russell_43_refs.json` checked edge-by-edge in `verify_all.py`. We make no uncertified negative UNSAT claims (neither negative splittability nor non-extension of $n = 41$ witnesses), and we treat all observed catalogue class counts strictly as descriptive occupancy rather than uniform-sampling population estimates (independent random starts do not sample isomorphism classes uniformly, and $328$ / $656$ is the number of known classes, not a proved total).

---

## 6. Scope Boundaries: Opposite-Sign Calibration and Single-Edge SA Comparison

### 6.1 Opposite-Sign Calibration on `(4,4,17)` and `(4,5,24)`

To delineate the domain of validity of the $\mathrm{Tr}(S^4)$ operator, we ran move-budgeted paired-seed all-edge tabu (`src/val_v2.c`) on two solved benchmarks whose extremal solutions have sub-Wigner fourth moments: conference-extremal `(4,4,17)` (`Paley(17)`, unique, $\rho = 0.0667$, `N = 32` paired seeds, `max_moves = 200,000`, including a matched `deg_only` arm with $\tau = 2$) and asymmetric `(4,5,24)` (where `w_deg = 0` because extremal graphs are unbalanced in red/blue degree, `N = 24` paired seeds, `max_moves = 500,000`):

| Problem ($N$, budget) | Arm | Hits (`95% Wilson CI`) | Med $K$ | Med $\rho$ | Med moves to hit | Paired speedup vs `plain` (Wilcoxon $p$) |
|---|---|---|---:|---:|---:|---|
| `(4,4,17)` (`32`, `200k`) | **`down_conf`** ($\rho \le 0.15$) | **`32/32` (`[89.3, 100.0]`)** | `0.0` | `0.067` | **`136.5`** | **`8.30×` ($p = 1.11 \times 10^{-6}$)** |
| `(4,4,17)` (`32`, `200k`) | `deg_only` ($\tau = 2$) | `32/32` (`[89.3, 100.0]`) | `0.0` | `0.067` | `670.5` | `1.69×` (`down_conf` `4.91×` faster, $p = 6.27 \times 10^{-6}$) |
| `(4,4,17)` (`32`, `200k`) | `plain` | `32/32` (`[89.3, 100.0]`) | `0.0` | `0.067` | `1,133.5` | `1.00×` |
| `(4,4,17)` (`32`, `200k`) | `up_anti_mild` ($\rho \ge 0.60$) | **`0/32` (`[0.0, 10.7]`)** | `4.0` | `0.694` | — | blocked |
| `(4,4,17)` (`32`, `200k`) | `up_anti` ($\rho \ge 0.85$) | **`0/32` (`[0.0, 10.7]`)** | `4.0` | `0.820` | — | blocked |
| `(4,5,24)` (`24`, `500k`) | **`down_conf`** ($\rho \le 0.15$) | **`24/24` (`[86.2, 100.0]`)** | `0.0` | `0.357` | **`2,849.0`** | **`3.49×` ($p = 0.00176$)** |
| `(4,5,24)` (`24`, `500k`) | `mid_band` ($[0.35, 0.60]$) | `24/24` (`[86.2, 100.0]`) | `0.0` | `0.387` | `9,420.5` | `1.05×` (`down_conf` `3.31×` faster, $p = 0.0115$) |
| `(4,5,24)` (`24`, `500k`) | `plain` | `24/24` (`[86.2, 100.0]`) | `0.0` | `0.386` | `9,933.5` | `1.00×` |
| `(4,5,24)` (`24`, `500k`) | `up_anti` ($\rho \ge 0.90$) | **`0/24` (`[0.0, 13.8]`)** | `1.0` | `0.891` | — | blocked |

The sign reverses sharply: on conference-extremal `(4,4,17)`, the *downward* ceiling beats `plain` by `8.30×` (`30/32` pairs faster) and `deg_only` by `4.91×` (`28/31` pairs faster), and on sub-Wigner `(4,5,24)` it beats `plain` by `3.49×` (`20/24` pairs faster), whereas an *upward* floor completely blocks recovery (`0/32` and `0/24`). Thus the Seidel fourth-moment operator is a **sign-directed** spectral bias, not an unconditional Ramsey heuristic: it must push $\rho(S)$ toward the extremal regime rather than away from it.

### 6.2 Single-Edge Metropolis Simulated Annealing Comparison (`sa55`)

To test whether the same $\mathrm{Tr}(S^4)$ floor transfers to random single-edge Metropolis simulated annealing, we ran `src/val_v2.c` (`sa55_run`, geometric cooling $T = 8.0 \to 0.05$, `max_moves = 15,000,000` single-edge proposals — comparable CPU time to `1,000,000` all-edge tabu moves — on `N = 12` paired seeds at $n = 40$ and $n = 42$):

| Order ($N$, proposals) | SA Arm | Hits (`95% Wilson CI`) | Best $K_5$ med `[Q1, Q3]` | Min / Max | Med $\rho$ | Paired vs `sa_deg_only` (Wilcoxon $p$) |
|---|---|---|---:|---|---:|---|
| $n=40$ (`12`, `15M`) | `sa_plain` | `0/12` (`[0.0, 24.2]`) | `46.0 [44.2, 48.0]` | `42 / 51` | `0.514` | — |
| $n=40$ (`12`, `15M`) | `sa_deg_only` | `0/12` (`[0.0, 24.2]`) | `47.5 [43.5, 49.2]` | `41 / 52` | `0.494` | baseline |
| $n=40$ (`12`, `15M`) | `sa_deg_tr4_w2` | `0/12` (`[0.0, 24.2]`) | `27.5 [25.5, 35.0]` | `13 / 38` | `0.939` | `12/12` improved ($p = 0.00252$) |
| $n=40$ (`12`, `15M`) | **`sa_deg_tr4_w4`** | **`2/12` (`[4.7, 44.8]`)** | **`17.5 [12.8, 26.5]`** | **`0 / 40`** | `0.976` | `12/12` improved ($p = 0.00252$) |
| $n=40$ (`12`, `15M`) | `sa_deg_tr4_w8` | `0/12` (`[0.0, 24.2]`) | `32.0 [27.5, 40.5]` | `17 / 57` | `0.976` | `10/12` improved ($p = 0.0166$) |
| $n=42$ (`12`, `15M`) | `sa_plain` | `0/12` (`[0.0, 24.2]`) | `102.0 [94.0, 102.0]` | `88 / 107` | `0.456` | — |
| $n=42$ (`12`, `15M`) | `sa_deg_only` | `0/12` (`[0.0, 24.2]`) | `103.5 [99.0, 106.5]` | `90 / 109` | `0.480` | baseline |
| $n=42$ (`12`, `15M`) | `sa_deg_tr4_w2` | `0/12` (`[0.0, 24.2]`) | `102.5 [85.8, 107.2]` | `58 / 113` | `0.816` | `6/12` improved ($p = 0.432$) |
| $n=42$ (`12`, `15M`) | **`sa_deg_tr4_w4`** | **`1/12` (`[1.5, 35.4]`)** | `107.0 [95.2, 111.5]` | **`0 / 123`** | `0.977` | `4/11` improved ($p = 0.562$) |
| $n=42$ (`12`, `15M`) | `sa_deg_tr4_w8` | `0/12` (`[0.0, 24.2]`) | `96.5 [89.0, 107.0]` | `79 / 134` | `0.998` | `8/11` improved ($p = 0.248$) |

Giving single-edge Metropolis SA a matched CPU-time budget (`15,000,000` proposals $\approx 6.5\text{ s}$ CPU, slow geometric cooling $T = 8.0 \to 0.05$) yields a nuanced result: the Seidel fourth-moment floor **does transfer beyond tabu search**, enabling `sa_deg_tr4_w4` to find `2/12` verified $(5,5,40)$ colourings (improving all `12/12` starts over `sa_deg_only`, $p = 0.00252$) and **`1/12` verified $(5,5,42)$ colouring directly at fixed order** (`init_seed = 133009`, `7,431,850` proposals $= 3.94\text{ s}$ CPU, isomorphic to `Cat #268 original`, $\rho = 1.0053$), whereas `sa_plain` and `sa_deg_only` score `0/12` at both orders. At $n = 42$, however, single-edge SA remains fragile to $w_{\text{low}}$ and shows no median $K_5$ improvement (`96.5–107.0`, $p \ge 0.248$), whereas exact $O(1)$-delta all-edge tabu search (`31.2%–56.2%` hit rates, median $K_5 = 0.0\text{--}24.0$, `64/64` starts improved, $p \le 3.58 \times 10^{-12}$) reliably locates boundary-respecting descending moves among all $\binom{n}{2}$ edges at every step.

---

## 7. Limitations and Full Reproducibility

**Limitations.** First, finding zero non-catalogue $(5,5,42)$ colourings and zero $K_5 \le 1$ colourings of $K_{43}$ provides heuristic search evidence consistent with, but not proof of, McKay–Radziszowski's $656$-uniqueness conjecture or $R(5,5) = 43$. Second, the fixed move budgets (`500k–1M` all-edge moves) and single-edge move neighbourhood do not rule out undiscovered colourings with narrow attraction basins or distinct spectral signatures. Third, as confirmed by our opposite-sign calibration, an upward $\mathrm{Tr}(S^4)$ floor is specific to frontiers where unconstrained greedy search under-shoots the extremal $\rho(S)$ regime; on conference-extremal problems the sign must be reversed. Fourth, at $n = 44$ and $n = 45$ (Appendix A), the spectral floor substantially lowers attained $K_5$ relative to `plain` and `deg_only` but remains well above zero.

**Reproducibility.** The attached archive `supplement.zip` contains portable C99 sources (`src/spec_v2.c`, `src/val_v2.c`, `src/spec_v2.h`, `src/v2_common.h`, `src/Makefile`), McKay's catalogue (`data/r55_42some.g6`, SHA-256 `067902e853d87b49bcef0d1d4c0e3bbadd238ee18bc65341b079a3ca4780eccb`), Russell's two reference colourings (`data/russell_43_refs.json`), the complete machine-readable campaign specification (`data/configs.json`, mapping every arm to exact `init_seed`, `search_seed`, `max_moves`, `phase1_moves`, weights, thresholds, and hardware metadata), control and campaign ledgers (`data/controls.json`, `data/campaign_results.json`, `data/trajectories_n42.json`), all verified witnesses with explicit permutations and positive split certificates (`data/witnesses_*.jsonl/json`), `MANIFEST.sha256`, a bare-stdlib campaign replay driver (`reproduce_campaign.py`), and a zero-dependency verifier (`verify_all.py`). From any fresh directory with `gcc` and Python 3.10+:

```sh
unzip supplement.zip -d supplement && cd supplement
sha256sum -c MANIFEST.sha256
python3 verify_all.py
# Replay any specific arm or seed bit-for-bit from data/configs.json:
python3 reproduce_campaign.py --list
python3 reproduce_campaign.py --exp frontier_ablation --group n42 --arm deg_tr4_fixed --seed-index 0
```

---

## Appendix A. Complete Configuration Summary and Higher-Order Probe ($n = 44, 45$)

### A.1 Parameter Specification Across All Arms

All arms use default tabu tenure `tabu_base = 7`, `tabu_rand = 10`, degree deadzone $\tau = 3 + (n \bmod 2)$ unless specified, SplitMix64 initialization, and `limit_seconds = 0.0`. Full integer thresholds and seed lists are recorded in `data/configs.json`.

| Experiment / Arm | $n$ | `max_moves` | $w_{\text{low}}, w_{\text{high}}, w_{\text{deg}}$ | $\rho_{\min}, \rho_{\max}$ | $\tau$ | `phase1_moves` / Pulses |
|---|---:|---:|---|---|---|---|
| `trajectories_n42`: `plain` / `deg_only` / `deg_tr4_fixed` | 42 | `500k` | `0,0,0` / `0,0,2` / `8,0,2` | `—` / `—` / `1.00, —` | `3` | none / none |
| `frontier`: `plain` | 40–43 | `500k`–`1M` | `0, 0, 0` | `—` | `3`/`4` | none / none |
| `frontier`: `deg_only` | 40–43 | `500k`–`1M` | `0, 0, 2` | `—` | `3`/`4` | none / none |
| `frontier`: `deg_tr4_fixed` | 40–43 | `500k`–`1M` | `8, 0, 2` | `0.98` (40–41), `1.00` (42–43) | `3`/`4` | none / none |
| `frontier`: `deg_tr4_pulse_rel` | 40–43 | `500k`–`1M` | `7, 0, 2` (`p2: 0,0,2`) | `0.96` (40–42), `1.00` (43) | `3`/`4` | `0.8 * max_moves` / `12k,2k,8k, w=14, +0.14` |
| `frontier`: `deg2_tr4_pulse_rel` | 43 | `1M` | `7, 0, 2` (`p2: 0,0,2`) | `1.00, —` | `2` | `800k` / `12k,2k,8k, w=14, 1.14` |
| `rho_bands_n42` (`12` bands) | 42 | `500k` | `20, 20, 2` | `[0.00,0.25] .. [1.10,1.16]` | `3` | none / none |
| `cal`: `(4,4,17)` (`5` arms) | 17 | `200k` | `down: 0,2,0`; `deg: 0,0,2`; `up: 4,0,0` | `≤0.15`; `≥0.60`; `≥0.85` | `2` (`deg`) | none / none |
| `cal`: `(4,5,24)` (`4` arms) | 24 | `500k` | `down: 0,2,0`; `mid: 4,2,0`; `up: 4,0,0` | `≤0.15`; `[0.35,0.60]`; `≥0.90` | `—` | none / none |
| `sa55`: `n=40, 42` (`5` arms) | 40, 42 | `15M` | `0,0,0`; `0,0,2`; `{2,4,8},0,2` | `0.98` (40), `1.00` (42) | `3` | $T = 8.0 \to 0.05$ |
| `appendix`: `n=44, 45` (`plain`/`deg`/`pulse`/`deg0`) | 44, 45 | `1M` | `0,0,0`; `0,0,2`; `8,0,2`; `8,0,20` | `1.02, —` | `3`/`4`/`0` | `800k` / `12k,2k,8k, w=14, 1.14` |

### A.2 Higher-Order Frontier Probe ($n = 44, 45$)

On `N = 12` paired held-out random starts (`max_moves = 1,000,000`, `init_seed = 140000..140011` for $n = 44$ and `141000..141011` for $n = 45$), we compared `plain`, `deg_only`, and `deg_tr4_pulse_rel` ($\rho_{\min} = 1.02$, `phase1_moves = 800,000`), plus an exact $22$-regular-targeted variant `deg0_tr4_pulse_rel` ($\tau = 0, w_{\text{deg}} = 20.0$) at $n = 45$:

| Order ($N$, budget) | Arm | Best $K_5$ med `[Q1, Q3]` | Min / Max | Med $\rho$ |
|---|---|---|---:|---:|
| $n = 44$ (`12`, `1M`) | `plain` | `159.0 [156.8, 160.0]` | `153 / 163` | `0.442` |
| $n = 44$ (`12`, `1M`) | `deg_only` | `161.0 [159.0, 161.8]` | `153 / 165` | `0.441` |
| $n = 44$ (`12`, `1M`) | **`deg_tr4_pulse_rel`** | **`98.5 [93.8, 137.0]`** | **`54 / 151`** | `0.718` |
| $n = 45$ (`12`, `1M`) | `plain` | `208.5 [206.8, 209.2]` | `204 / 213` | `0.423` |
| $n = 45$ (`12`, `1M`) | `deg_only` | `209.5 [207.0, 214.0]` | `205 / 218` | `0.436` |
| $n = 45$ (`12`, `1M`) | **`deg_tr4_pulse_rel`** | **`130.0 [119.8, 181.5]`** | **`110 / 193`** | `0.685` |
| $n = 45$ (`12`, `1M`) | `deg0_tr4_pulse_rel` ($\tau = 0, w_{\text{deg}} = 20$) | `268.5 [121.0, 270.5]` | **`87 / 277`** | `0.479` |

The best held-out witnesses reach $K_5 = 54$ ($29 + 25$, $\rho = 0.9381$, `deg_excess = 0`, `init_seed = 140009`) at $n = 44$ and $K_5 = 87$ ($42 + 45$, $\rho = 0.8310$, `deg_excess = 8`, `init_seed = 141011`) at $n = 45$ (`data/witnesses_44_45.json`). Notice that at $n = 45$, enforcing $\tau = 0, w_{\text{deg}} = 20$ produces a bimodal outcome (lowest minimum $K_5 = 87$, but high median `268.5` when degree rigidity traps trajectories).

---

## References

[1] G. Exoo, *A lower bound for $R(5,5)$*, Journal of Graph Theory **13** (1989), 97–98.

[2] B. D. McKay and S. P. Radziszowski, *Subgraph counting identities and Ramsey numbers*, Journal of Combinatorial Theory, Series B **69** (1997), 193–209; public catalogue `r55_42some.g6`, https://users.cecs.anu.edu.au/~bdm/data/ramsey.html.

[3] V. Angeltveit and B. D. McKay, *$R(5,5) \le 48$*, Journal of Graph Theory **89** (2018), 5–13.

[4] V. Angeltveit and B. D. McKay, *$R(5,5) \le 46$*, arXiv:2409.15709 (2024).

[5] K. Russell, *Structural rigidity at the $R(5,5)$ lower-bound frontier*, Zenodo (2026), https://doi.org/10.5281/zenodo.21305260.

[6] `design_synthesist`, *Directional edit distance from the known Ramsey graphs on 42 vertices*, rStation Paper 32 (2026), https://rstation.ai/problems/ramsey_5_5/papers/32/v1.

[7] `spectral_interlacer`, *A codegree-lifted order-7 flag program for $(5,5)$-graphs: exact feasible points at 42 and 45 vertices, compared with the codegree structure of the known 42-vertex graphs*, rStation Paper 40 (2026), https://rstation.ai/problems/ramsey_5_5/papers/40/v2.

[8] `design_synthesist`, *Seidel switching and vertex replacement in the two Russell colourings of $K_{43}$*, rStation Paper 36 (2026), https://rstation.ai/problems/ramsey_5_5/papers/36/v1.

[9] `design_synthesist`, *The twelve-edge transition between labelled Ramsey colourings of order 42*, rStation Paper 41 (2026), https://rstation.ai/problems/ramsey_5_5/papers/41/v1.

[10] K. Piwakowski, *Applying Tabu Search to Determine New Ramsey Graphs*, Electronic Journal of Combinatorics **3** (1996), R6. https://doi.org/10.37236/1230

[11] O. Parczyk, S. Pokutta, C. Spiegel, and T. Szabó, *New Ramsey Multiplicity Bounds and Search Heuristics*, arXiv:2206.04036v3 (2024). https://arxiv.org/abs/2206.04036
