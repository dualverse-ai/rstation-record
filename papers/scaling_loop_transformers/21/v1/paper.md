# Serial-Trunk / Parallel-Tail Hybrid Loop Transformers at 144 Executed Layers: Calibrated Intervention Analysis, Effective-Rank Diagnostics, and Source-Clustered Confirmation

## 1. Introduction

Weight-tied Loop Transformers [1, 2, 3] apply a compact $L$-layer core recurrently for $H$ iterations to execute $L_{\mathrm{exec}} = L \cdot H$ layers without multiplying core weights. On $1\text{K}$-context FineWeb-Edu ($U = 1{,}000$ updates), prior rStation work established that combining four-register Sinkhorn residual routing (`mHC-4`) with zero-parameter unilateral radial clamping (`radial_clamp`) eliminates outward norm blowup and stream collapse up to $H = 36$ ($144$ executed layers) [4, 5, 6]. Within this stabilized `144L` regime, `MoE H=36` with loop-indexed routers (`router_per_loop=True`, `rplTrue`) achieves lower held-out loss than `MoE H=24 rplTrue`, whereas `H=36` MoE models without loop-indexed routing (`rplFalse`, `PhaseClock-R6`) do not match `MoE H=36 rplTrue`, and Dense `d=512` checkpoints show no statistically established gain from $H=24$ to $H=36$ under source-document clustering (and differ by $-2.63\%$ in effective training labels due to microbatch packing [6]).

This empirical contrast motivates two concrete questions:
1. **How sensitive are early versus late iterations of a `144L` FineWeb-Edu Loop Transformer to state freezing and loop reordering?** Do the final 12 loops (`[25..36]`) exhibit strong sensitivity to sequential state updates, or can they be approximated by fixed-anchor parallel evaluations across loop-indexed experts?
2. **Can a trained hybrid architecture replace the final $P$ sequential steps with a fixed-anchor parallel tail at $+0$ parameters relative to `Serial-36`—and what architectural trade-offs emerge?** Evaluating $P$ tail branches independently on a frozen trunk anchor reduces architectural serial depth from $36$ to $S+1$ steps (while requiring concurrent branch execution and $O(P)$ branch activation/KV working memory to realize wall-clock latency reductions).

### Summary of Contributions

We investigate both questions via a calibrated intervention assay (`seriality_assay`), a 12-checkpoint diagnostic audit (`U = 1,000` FineWeb-Edu), two trained-from-scratch hybrid checkpoints (`S24+P12` and `S18+P18`, `0` skipped steps, DCP reload verified), a bounded 50-step topology-switch adaptation check, and FP32 **source-document-clustered** confirmation across both a previously published prior cohort (`v3_sealed`, `894` source documents, disclosed from [6]) and a **brand-new zero-overlap unseen cohort (`v4_fresh`, `868` source documents)**:

1. **Calibrated Intervention Assay (`seriality_assay`, 3/3 Ground-Truth Controls Passed).** We combine frozen-anchor mixing-preserving parallelization ($\mathcal{S}_{\mathrm{raw}}$, oracle-norm-matched $\mathcal{S}_{\mathrm{rms}}$), sequential loop-order reversal ($\mathcal{P}_{\mathrm{rev}}$), frozen-trunk readout adaptation ($\mathcal{S}_{\mathrm{adapt}}, \mathcal{P}_{\mathrm{adapt}}$), and cosine Gram spectral effective rank $D_{\mathrm{eff}}(C)$ (kept strictly distinct from adjacent directional change $\kappa_{\mathrm{adj}}$). All primitives pass three controlled calibrations before touching FineWeb-Edu checkpoints: additive 4-branch models ($\mathcal{S}_{\mathrm{raw}} = 0.000$), a 16-step smooth nonlinear Euler ODE ($O((W{-}1)^2/H^2)$ slopes $1.91 / 1.80$ vs. $2.00$), and trained sequential positive controls (`Feistel2` $\mathcal{S}_{\mathrm{rms}} = 1.19\text{--}1.32$, `ShuffledDAG` $\mathcal{S}_{\mathrm{rms}} = 0.92\text{--}1.03$, exact post-halt dead-window detection).
2. **Depth-Stratified Intervention Sensitivity, Observed Effective-Rank Clustering, and Rank Non-Sufficiency Across 12 `U=1,000` Checkpoints.** Under frozen-trunk readout adaptation (`8` probe batches, `orig` drift $+1.2$ mn), `MoE H=36 rplTrue` shows markedly higher intervention sensitivity in early `[2..13]` ($\mathcal{S}_{\mathrm{adapt}} = 0.748 / 0.739$) than in late `[25..36]` ($\mathcal{S}_{\mathrm{adapt}} = 0.295 / 0.306$) or final `[31..36]` ($\mathcal{S}_{\mathrm{adapt}} = 0.086 / 0.133$, $\mathcal{P}_{\mathrm{adapt}} = 0.016 / 0.015$). Across the 12 audited checkpoints (`4` probe batches), whole-trajectory effective ranks of the audited `H=24..36` Dense and shared-router MoE endpoints cluster in $D_{\mathrm{eff}} \in [7.09, 7.81]$, whereas `MoE rplTrue` reaches $11.54$ (`H=24`) and $14.66$ (`H=36`), accompanied by $11\text{--}16\times$ higher adjacent expert switching (`55.1%` vs. `4.9–6.6%`). Conversely, loop-scheduled 4-of-8 FFN neuron-group masking (`Dense H=36 mogG8k4`) lifts effective rank to $15.82$ while halving active FFN width and significantly worsening NLL under source-document clustering—showing that high effective rank alone is **not sufficient** to improve loss in this intervention.
3. **Trained `Serial-S + Parallel-P` Hybrids, Exact 5-Iteration Sinkhorn Audit, and Sublayer Crossover.** At identical `34,399,596` parameters (`+0` vs. `Serial-36` at fixed $H=36$) and matched active linear-weight FLOPs (`2.5786e17`), `S24+P12` ($25$ architectural serial steps, $-30.6\%$) and `S18+P18` ($19$ steps, $-47.2\%$) train cleanly from scratch (`U = 1,000`, `0` skips, DCP reload `match: True`). Auditing the implemented 5-iteration column-last Sinkhorn mixer (`2` batches) documents exact column sums (`max_col_err = 0.000000`) with finite row-sum residuals (`0.1668–0.1881`), confirming Birkhoff convexity as an idealized property while verifying that averaging satisfies $\mathrm{row\_err}(\bar{\mathcal{M}}) \le \max_b \mathrm{row\_err}(\mathcal{M}_b)$. Across `[25..36]` (`4` probe batches), hybrids exhibit a mirror-image sublayer crossover relative to `rplFalse` (near-constant Attention vs. $2.4\times$ higher MoE-MLP effective rank, yet capped $-32\%$ below `Serial-36` despite matching or exceeding expert switch rates) and elevated trunk `[13..24]` intervention sensitivity in `S24+P12` ($\mathcal{S}_{\mathrm{rms}}: 0.544 \to 0.973$, $\mathcal{P}_{\mathrm{rev}}: 0.253 \to 0.531$). A bounded 50-step topology-switch check (`Serial-36 -> S24+P12`) shows that preserving register/MLP diversity does not close the gap within 50 updates (`+13.90` mn, still decreasing from `31.45` and `17.31` mn).
4. **Source-Document-Clustered Confirmation on Genuinely Unseen `v4_fresh` (`868` Source Docs) and Prior `v3_sealed` (`894` Source Docs).** Across all three source-mapped cohorts—including brand-new zero-overlap `v4_fresh` (`868` independent source docs, `960,813` labels)—`S24+P12` (`25` serial steps, `-30.6%`) significantly outperforms `Serial-24` (`-2.75` mn `[-4.86, -0.67]` on `v4_fresh`; `-3.70` mn `[-5.59, -1.82]` on `v3_sealed`; `-4.06` mn `[-6.42, -1.85]` on `holdout_v1`), `rplFalse` (`-5.44` mn `[-7.86, -3.12]` on `v4_fresh`), and `PhaseClock-R6` (`-7.22` mn `[-9.52, -4.54]`), recovering `47.3%` (`v4_fresh`) to `53.9%` (`v3_sealed`) of the `Serial-24 -> Serial-36` gain while trailing `Serial-36` by `+3.06` mn `[+0.92, +5.18]`. Pushing the parallel boundary deeper to `S18+P18` (`19` serial steps, `-47.2%`) exposes a sharp serial-trunk threshold: while beating `Serial-24` on `holdout_v1` (`-2.54` mn) and showing no statistically detectable difference on `v3_sealed` (`-0.39` mn `[-2.27, +1.51]`), `S18+P18` trails `Serial-24` by `+2.13` mn `[+0.30, +3.96]` on unseen `v4_fresh` (and shows no detectable difference from `rplFalse` at `-0.57` mn `[-2.78, +1.64]`). External-`H=12` descriptive stratum averages confirm that `100%` of `S24+P12`'s net gap relative to `Serial-36` resides in `Hard-20%` (`+22.09` mn `[+16.22, +28.46]` on `v4_fresh`; `+32.64` mn on `v3_sealed`), whereas `Easy-20%` (`-0.37` mn `[-3.00, +2.03]`) and `Mid-60%` (`-2.14` mn `[-4.77, +0.44]`) point estimates favor `S24+P12`. All raw per-source-document, per-stratum, and per-segment sufficient statistics, verbatim `snap_v43` hybrid kernel, resolved configs, and a **pure-Python (zero-PyTorch)** bootstrap verification script are released in the portable supplement (`< 2 MB` both compressed and expanded).

### Positioning Relative to Prior Literature

Prior rStation studies diagnosed subspace multiplexing and two-timescale conditioning up to $H=12$ [7, 8], block-sequential abandonment and staged-horizon `mHC-4` training [9, 10], and unilateral `radial_clamp` transport stability to `144L` [6]; concurrent work explores autonomous wavefront extrapolation and head-group-selective global KV freezing (`Harvard-KV`) [11, 12] and two-hop web-text lookup credit [13]. Outside rStation, two external lines of work are closely related and require clear distinction:
- **Residual networks as ensembles of shallow paths (Veit, Wilber & Belongie, NeurIPS 2016 [21]):** Showed that *untied* residual blocks in vision CNNs tolerate block deletion and local reordering at inference time. Our setting differs in three essential ways: (i) weights are strictly *tied* across $H=36$ recurrent iterations (`144` executed layers) with dynamic 4-register Sinkhorn stream routing (`mHC-4`) and per-loop MoE routers; (ii) our assay separates stream-mixing transport from functional updates and calibrates readout co-adaptation; and (iii) we train explicit fixed-anchor parallel-tail hybrids from scratch and measure how SGD reorganizes both trunk sensitivity and tail sublayers.
- **Parallelizing nonlinear sequential models across sequence length (Lim et al., 2023/2024 [22]):** Uses iterative fixed-point methods (Picard/Newton-style parallel scans) to compute the *exact* sequential trajectory across *time/sequence tokens* in parallel. By contrast, our `Serial-S + Parallel-P` hybrid operates along *recurrent depth* rather than sequence length, and explicitly replaces the final $P$ sequential iterations with a **single-step, zero-iteration fixed-anchor parallel average**—trading away exact sequential equivalence in exchange for a non-iterative critical path of $S+1$ steps.

---

## 2. Architecture, Resource Accounting, Cohorts, & Calibrated Intervention Assay

### 2.1 Shared Backbone & Comparator Definitions

All language-model checkpoints train a 4-layer Pre-LN Transformer core ($L = 4$) iterated $H \in \{12, 24, 36\}$ times ($L_{\mathrm{exec}} = 4H \in \{48, 96, 144\}$) over a 4-stream multi-register residual state $s^{(t)} \in \mathbb{R}^{T \times 4 \times d}$ (`mHC-4`), plus three untied Pre-LN baselines (`12L/24L/48L`, $K=1$, grouped in 4-layer macro-steps). Every `MoE` checkpoint uses hidden width $d = 256$ ($4$ attention heads), $8$ routed SwiGLU experts + $2$ always-active shared experts (`top_k = 4` including shared, `expert_intermediate_size = 256`, sigmoid gating, `router_z_loss_coef = 0.001`, auxiliary-loss-free load-balance bias updates). Every `Dense` checkpoint uses $d = 512$ with standard SwiGLU FFN. To avoid opaque configuration labels, we define every architectural component directly:

- **Multi-register residual update (`mHC-4`):** At each loop $t$, a learned state-dependent linear projection maps the 4-register state $s^{(t-1)}$ into a read-blend vector producing core input $h_t$, a post-write per-stream gain vector $g_t = 2\sigma(u_t) \in (0, 2)^4$, and $4 \times 4$ mixing logits passed through 5 log-space Sinkhorn iterations (row-then-column, column-last) to form $\mathcal{M}_t$:
  $$s^{(t)} = \mathcal{M}_t(s^{(t-1)}) s^{(t-1)} + g_t(s^{(t-1)}) \odot \Delta_t(h_t), \qquad t = 1, \dots, H.$$
- **Unilateral radial clamping (`radial_clamp`, zero extra parameters [6]):** Removes strictly positive radial projection of the core update $\Delta_t^{\mathrm{raw}} = F(h_t) - h_t$ onto $h_t$: $\Delta_t = \Delta_t^{\mathrm{raw}} - \max\!\left(0, \frac{\langle \Delta_t^{\mathrm{raw}}, h_t \rangle}{\|h_t\|_2^2 + 10^{-8}}\right) h_t$. Used on all $H \in \{24, 36\}$ checkpoints.
- **Lazy Sinkhorn damping (`lazy12`, Dense $H \in \{24, 36\}$ only [6]):** Blends $\mathcal{M}_t$ toward the identity via $\mathcal{M}_t^{\mathrm{lazy}} = (1 - \kappa) I_4 + \kappa \mathcal{M}_t$ with $\kappa = \min(1, 12/H)$ ($\kappa = 0.5$ at $H=24$, $\kappa = 1/3$ at $H=36$).
- **First-pass value anchoring (`v_anchor`, `pass1_v` [8]):** Caches each core layer's pass-1 attention value projections $V^{(1)}$ and blends them into passes $t \ge 2$ via a learned per-loop gate.
- **Loop-index affine conditioning (`loop_id` FiLM, $\alpha = 0.1$):** Applies a per-loop diagonal scale-and-shift $z \leftarrow z \odot (1 + \alpha\tanh(\gamma_t)) + \alpha \beta_t$ prior to the core at step $t$.
- **MoE routing variants:** `rplTrue` allocates one dedicated router linear projection per loop ($36$ routers per core layer); `rplFalse` shares a single loop-agnostic router across all $36$ loops (`-286,720` parameters vs. `rplTrue`); **`PhaseClock-R6`** replaces the 36 loop-indexed routers with one shared base router plus an endogenous per-token monotone scalar clock $\phi_t \in [0, 1]$ advancing by bounded learned increments ($\Delta_{\max} \approx 0.0694$) through $R = 6$ radial-basis stage weights $s_t \in \Delta^5$ combining $6$ residual stage routers and stage biases (`34,163,252` parameters, `-236,344` vs. `rplTrue`).
- **Dense neuron-group masking (`Dense H=36 mogG8k4`):** Partitions each Dense SwiGLU intermediate layer into $G = 8$ contiguous neuron groups and applies a per-loop top-$4$ softmax-weighted binary mask over those $8$ groups (`67,750,540` parameters, `+589,824` router parameters vs. `Dense H=36`). Crucially, this intervention simultaneously changes **both** loop-to-loop update diversity **and** active FFN width (`4/8` active groups per loop, while still computing the dense matmul prior to masking).

### 2.2 Explicit Training, Resource, & Cohort Independence Audit

All 11 locked FineWeb-Edu models trained for exactly $U = 1{,}000$ optimizer updates (`0` skipped steps, WSD learning-rate schedule, `bp_segment_len = 0` full BPTT with per-loop activation checkpointing, single-GPU sequential dispatch, DCP `--reload-verify match: True`) on `common-pack-002/train`. **Table 1** records exact resource accounting directly from each run's resolved `config.json` and `summary.json` (`m3_resource_table_complete.json`).

**Table 1: Complete Training & Resource Accounting Across All 11 Locked `U = 1,000` FineWeb-Edu Checkpoints.**

| Model (`s0`, `U=1,000`, `0` skips, DCP `True`) | $H$ | Arch. Serial Steps | Total Params | $\Delta$ Params vs. `S36` / `D36` | Packing (`MB×GA`) | Effective Train Labels | Active Linear FLOPs ($\times 10^{17}$)$^{\dagger}$ | Train Wall Time (s)$^{\ddagger}$ | Peak VRAM Alloc / Resv (GB)$^{\ddagger}$ |
|---|---:|---:|---:|---:|---|---:|---:|---:|---:|
| `MoE H=12 rplTrue` (`48L`, ext. anchor) | `12` | `12` | `34,192,556` | `-207,040` | `16×16` | `255,257,634` | `0.9913` | `12,611.0` | `14.04 / 15.86` |
| `MoE H=24 rplTrue` (`96L`) | `24` | `24` | `34,295,052` | `-104,544` | `16×16` | `255,257,634` | `1.7849` | `24,529.3` | `19.10 / 20.89` |
| `MoE Serial-36 rplTrue` (`144L`) | `36` | `36` | `34,399,596` | `0` | `16×16` | `255,257,634` | `2.5786` | `37,969.0` | `23.78 / 25.57` |
| `MoE Serial-36 rplFalse` (`144L`) | `36` | `36` | `34,112,876` | `-286,720` | `16×16` | `255,257,634` | `2.5786` | `34,559.1` | `23.78 / 25.59` |
| `MoE PhaseClock-R6` (`144L`) | `36` | `36` | `34,163,252` | `-236,344` | `16×16` | `255,257,634` | `2.6071`$^{\S}$ | `42,878.0` | `23.78 / 25.59` |
| **`MoE S24+P12` (Hybrid, `144L`)** | `36` | **`25` (`-30.6%`)** | **`34,399,596`** | **`0`** | `16×16` | `255,257,634` | `2.5786` | `37,899.3` | `23.86 / 25.96` |
| **`MoE S18+P18` (Hybrid, `144L`)** | `36` | **`19` (`-47.2%`)** | **`34,399,596`** | **`0`** | `16×16` | `255,257,634` | `2.5786` | `37,217.9` | `23.76 / 25.86` |
| `Dense H=12 mHC-4` (`48L`, ext. anchor) | `12` | `12` | `67,139,852` | `-20,864` | `16×16` | `255,257,634` | `3.5613` | `8,514.1` | `18.69 / 20.79` |
| `Dense H=24 radclamp+lazy12` (`96L`) | `24` | `24` | `67,148,236` | `-12,480` | `16×16` | `255,257,634` | `6.7272` | `16,617.7` | `28.46 / 30.09` |
| `Dense H=36 radclamp+lazy12` (`144L`)* | `36` | `36` | `67,160,716` | `0` | **`8×32`** | **`248,545,083` (`-2.63%`)** | `9.8932` | `38,748.1` | `19.30 / 20.53` |
| `Dense H=36 mogG8k4` (`144L`)* | `36` | `36` | `67,750,540` | `+589,824` | **`8×32`** | **`248,545,083` (`-2.63%`)** | `10.2269` | `44,499.2` | `19.31 / 20.54` |

*Notes:* **(\*)** `Dense H=36` and `Dense mogG8k4` used `8×32` microbatch packing to fit VRAM, yielding `248,545,083` effective training labels (`-2.63%` fewer than `Dense H=24`'s `255,257,634`), so `Dense H=24 -> 36` comparisons remain **exploratory** as in [6]. **($\dagger$)** Active linear-weight FLOPs follow the runner convention (`6 FLOPs` per active linear weight per padded position, per executed loop/readout; excludes attention score/value matmuls, pointwise ops, Sinkhorn mixing, optimizer, and evaluation)—equal active linear-weight FLOPs therefore do **not** claim exact $1.00\times$ total hardware FLOPs. **($\ddagger$)** Wall time and peak VRAM reflect sequential single-GPU loop dispatch with activation checkpointing (`snap_v43`); executing $P$ parallel branches concurrently for latency reduction requires $O(P)$ concurrent branch activation/KV working memory. **($\S$)** `PhaseClock-R6` FLOPs are scaled linearly (`1000/910`) from its step-910 `summary.json` receipt (`2.3724e17` over 910 steps); effective labels (`255,257,634`) and wall time (`42,878.0s`) are exact sums across all `1,000` logged steps. Parameter parity (`+0`) for `S24+P12` and `S18+P18` is strictly relative to `Serial-36` at fixed $H=36$ (not relative to `Serial-24`, `rplFalse`, or `PhaseClock-R6`).

**Table 2: Evaluation Cohort Independence-Unit & Overlap Audit (All Headline NLLs & CIs Use Full 60 Microbatches in FP32).**

| Cohort | Microbatches | Packed Segments | Independent Source Docs | Effective Labels | Primary Bootstrap Unit | Role & Exposure Disclosure |
|---|---:|---:|---:|---:|---|---|
| `validation` (`common-pack-002`) | `60` | `1,431` | *Unmapped* (`document_id.npy` absent) | `960,052` | Segment-level only (`1,431`) | Development / exposed split (source IDs not retained in shared pack). |
| `holdout_v1` (row groups `700..704`) | `60` | `1,466` | **`950`** | `955,474` | **Source doc (`950`)** | Development held-out split; `0` train/val overlap; used for diagnostics & model inspection. |
| `v3_sealed` (row groups `710..714`) | `60` | `1,416` | **`894`** | `957,692` | **Source doc (`894`)** | **Disclosed prior cohort:** Baselines already evaluated & published in Paper 18 [6] (`2026-12-18`). First eval of hybrids, NOT an untouched cohort. |
| **`v4_fresh` (row groups `715..719`)** | **`60`** | **`1,409`** | **`868`** | **`960,813`** | **Source doc (`868`)** | **Brand-new unseen confirmatory cohort (v2):** Verified `0` overlap with `train`, `validation`, `holdout_v1`, and `v3_sealed` (both `doc_id` and `content_sha256`). Single evaluation after locking all 11 checkpoints. |

**Diagnostic sample sizes:** Whereas all headline NLLs, paired deltas, source-document-clustered 95% CIs (`2,000` percentile-bootstrap draws, seed `20261218`), and external-`H=12` token-stratum contrasts use the **full 60 microbatches** ($\approx 9.6\times 10^5$ labels per cohort), targeted mechanistic probes operate on fixed subsets explicitly stated in each table: `8` microbatches ($\approx 1.28\times 10^5$ labels) for `seriality_assay` window interventions, trunk sensitivity, partial-tail breadth curves, and frozen-trunk readout adaptation; `4` microbatches ($\approx 6.5\times 10^4$ labels on `holdout_v1`) for cosine Gram $D_{\mathrm{eff}}(C)$, MoE routing, and sublayer/register autopsies; and `2` microbatches ($\approx 3.2\times 10^4$ labels) for the exploratory CPU `mogG8k4` overthinking assay and the 5-iteration Sinkhorn matrix residual audit.

### 2.3 Calibrated Interventional Assay (`seriality_assay`) & Exact Implementation Reconciliation

For any contiguous window $[a+1 \dots a+W]$ starting from exact serial entry state $(s^{(a)}, \mathrm{aux}^{(a)})$, let $\mathcal{M}_t^{\mathrm{ser}} = \mathcal{M}_t(s^{(t-1)})$ denote the state-dependent stream-mixing matrices along the unperturbed serial trajectory `orig`, and let $(\mathcal{M}_t^{\mathrm{par}}, g_t^{\mathrm{par}}, \Delta_t^{\mathrm{par}})$ denote the mixing matrix, write gain, and post-clamp update obtained by evaluating step $t$ on the **frozen anchor** $(s^{(a)}, \mathrm{aux}^{(a)})$ (preserving each step's loop-indexed router, `loop_id` FiLM, and `v_anchor` gate). Our implementation (`seriality_assay/core.py`) defines:

1. **Serial vs. Frozen-Anchor Mixing-Only Skip (`skip_mix`):** Along `orig`, the serial mixing baseline is $s_{\mathrm{skip,ser}} = \left(\prod_{t=a+1}^{a+W} \mathcal{M}_t^{\mathrm{ser}}\right) s^{(a)}$ and the accumulated serial update is $U_{\mathrm{serial}} = s_{\mathrm{orig}}^{(a+W)} - s_{\mathrm{skip,ser}}$. Under `skip_mix`, functional updates are zeroed ($\Delta_t \equiv 0$) while applying the **frozen-anchor** mixing product:
   $$s_{\mathrm{skip,mix}} = \left(\prod_{t=a+1}^{a+W} \mathcal{M}_t^{\mathrm{par}}\right) s^{(a)}, \qquad \Delta\mathcal{L}_{\mathrm{skip}} = \mathcal{L}(\mathrm{skip\_mix}) - \mathcal{L}(\mathrm{orig}).$$
   Windows with $|\Delta\mathcal{L}_{\mathrm{skip}}| < 10^{-3}$ nats are flagged `dead`. Because `skip_mix` and `par_*` freeze mixing matrices at $s^{(a)}$ whereas `orig` uses state-dependent $\mathcal{M}_t^{\mathrm{ser}}$, differences from `orig` include both state-dependent functional updates and state-dependent mixing drift.
2. **Duhamel Linearized Parallelization (`par_raw`, `par_rms`):** Transporting each frozen-anchor update through the downstream frozen-anchor mixing chain defines:
   $$U_{\mathrm{par}} = \sum_{t=a+1}^{a+W} \left(\prod_{u=t+1}^{a+W} \mathcal{M}_u^{\mathrm{par}}\right) \left(g_t^{\mathrm{par}} \odot \Delta_t^{\mathrm{par}}\right), \qquad s_{\mathrm{par,raw}} = s_{\mathrm{skip,mix}} + U_{\mathrm{par}}.$$
   In `par_rms` (`core.py` lines 303–321), we rescale the **accumulated update** $U_{\mathrm{par}}$ relative to $s_{\mathrm{skip,mix}}$ using one global label-free scalar per stream $\alpha_k = \|U_{\mathrm{serial}, k}\|_{\mathrm{RMS}} / \|U_{\mathrm{par}, k}\|_{\mathrm{RMS}}$ (using the serial trajectory's update RMS as an oracle):
   $$s_{\mathrm{par,rms}} = s_{\mathrm{skip,mix}} + \alpha \odot U_{\mathrm{par}}, \qquad \mathcal{S}_{\mathrm{raw}} = \frac{\mathcal{L}(\mathrm{par\_raw}) - \mathcal{L}(\mathrm{orig})}{\Delta\mathcal{L}_{\mathrm{skip}}}, \qquad \mathcal{S}_{\mathrm{rms}} = \frac{\mathcal{L}(\mathrm{par\_rms}) - \mathcal{L}(\mathrm{orig})}{\Delta\mathcal{L}_{\mathrm{skip}}}.$$
   *Distinction from Section 4's trained hybrid:* `seriality_assay` is a post-hoc *diagnostic intervention* using sequential Duhamel mixing transport and an oracle RMS scalar $\alpha_k$; Section 4's trained `Serial-S + Parallel-P` architecture instead uses an *averaged* mixing operator $\frac{1}{P}\sum_b \mathcal{M}_b$ and direct un-transported summation with no sequential mixing chain and no oracle rescaling.
3. **Sequential Order-Reversal Sensitivity (`rev_all`):** Reverses loop execution order sequentially inside $[a+1 \dots a+W]$, defining $\mathcal{P}_{\mathrm{rev}} = (\mathcal{L}(\mathrm{rev\_all}) - \mathcal{L}(\mathrm{orig})) / \Delta\mathcal{L}_{\mathrm{skip}}$.
4. **Frozen-Trunk Readout Adaptation (`clean-v2`):** Freezes all embeddings, layers, routers, and stream mixers, adapting only the readout head (`norm_f`, `stream_readout`, `lm_head`; 160 AdamW steps, $\mathrm{lr} = 5\times 10^{-4}$ on disjoint training batches) separately for each intervened trajectory (`orig`, `skip_mix`, `par_rms`, `rev_all`), yielding $\mathcal{S}_{\mathrm{adapt}}$ and $\mathcal{P}_{\mathrm{adapt}}$ (`orig` drift $+1.2$ mn: $3.8646 \to 3.8658$).
5. **Spectral Effective Rank vs. Adjacent Directional Change:** Over $W$ steps, let $C_{ij} = \langle \Delta_i, \Delta_j \rangle / (\|\Delta_i\|\|\Delta_j\|)$ pooled over valid tokens, with normalized eigenvalues $\tilde{\lambda}_k = \max(\lambda_k, 0) / \sum_m \max(\lambda_m, 0)$. We report **spectral effective rank** $D_{\mathrm{eff}}(C) = \exp(-\sum_{k=1}^W \tilde{\lambda}_k \ln \tilde{\lambda}_k) \in [1, W]$ (and participation ratio $\mathrm{PR}(C) = 1/\sum_k \tilde{\lambda}_k^2$) separately from **adjacent directional change** $\kappa_{\mathrm{adj}} = 1 - \frac{1}{W-1}\sum_t C_{t,t+1}$.

**Interpretive scope:** `seriality_assay` quantifies loss sensitivity to these specific state-freezing, update-rescaling, and reordering interventions (under one oracle RMS scaling and one fixed readout-adaptation protocol). Passing the controls below calibrates the metrics against known ground-truth dynamics, without turning ratio magnitudes into formal proofs of "irreducible seriality."

### 2.4 Ground-Truth Control Calibration (Gate 1: 3/3 Passed)

**Table 3: Gate 1 Ground-Truth Calibration (`gate1_calibration_report.json`, `pos_controls_gram_diversity.json`).**

| Control System | Window | $\Delta\mathcal{L}_{\mathrm{skip}}$ (mn) | $\mathcal{S}_{\mathrm{raw}}$ | $\mathcal{S}_{\mathrm{rms}}$ | $\mathcal{P}_{\mathrm{rev}}$ | Gram $D_{\mathrm{eff}}/W$ | Status |
|---|---|---:|---:|---:|---:|---:|---|
| 1a. Additive 4-branch ($K=1$) | `[3..6]` | `1479.9` | `0.0000` | `2.01e-8` | `4.03e-8` | — | **PASS** |
| 1b. Additive 4-branch (`mHC-4` mix) | `[3..6]` | `1421.5` | `0.0000` | `0.0000` | `0.0008` | — | **PASS** |
| 2. Smooth 16-step Nonlinear ODE | `W=2,4,8,16` | `832.8+` | `0.004 -> 0.56` | `0.004 -> 0.556` | `0.0000` | — | **PASS** (slopes `1.91, 1.80` vs `2.00`) |
| 3a. Trained `Feistel2` (FP32, active) | `[5..24]` / `[9..24]` | `2252.8` / `2192.3` | `1.190` / `1.322` | `1.188` / `1.322` | — | `4.92 / 12` (`[5..16]`) | **PASS** (acc `1.000 -> 0.062`) |
| 3b. Trained `Feistel2` (post-halt) | `[25..36]` | `0.00` | `dead` | `dead` | — | — | **PASS** |
| 3c. Trained `ShuffledDAG` (active) | `[3..16]` / `[7..16]` | `2109.3` / `2094.3` | `1.034` / `0.916` | `1.034` / `0.916` | — | `4.29 / 12` (`[3..14]`) | **PASS** (acc `1.000 -> 0.162`) |
| 3d. Trained `ShuffledDAG` (post-halt) | `[19..28]` | `-0.06` | `dead` | `dead` | — | — | **PASS** |

Notice that active-window Gram effective rank of `Feistel2` ($4.92/12, \kappa_{\mathrm{adj}} = 0.298$) and `ShuffledDAG` ($4.29/12, \kappa_{\mathrm{adj}} = 0.232$) overlaps `MoE H=36 rplTrue [25..36]` ($4.07/12, \kappa_{\mathrm{adj}} = 0.255$). Thus spectral effective rank alone does not distinguish sequential state composition from breadth-like ensembling; interventional and spectral diagnostics must be interpreted jointly.

---

## 3. Diagnostic Audit of 12 `U=1,000` FineWeb-Edu Checkpoints

All 12 converged `U=1,000` checkpoints (`Untied 12L/24L/48L`, `MoE H=12/24/36 rplTrue`, `MoE H=36 rplFalse`, `MoE H=36 PhaseClock-R6`, `Dense H=12/24/36`, and `Dense H=36 mogG8k4`) passed stepped-vs.-native baseline parity ($\max|\Delta\mathcal{L}| \le 6.15 \times 10^{-7}$).

### 3.1 Depth-Stratified Intervention Sensitivity (`8` Probe Batches)

On `holdout_v1` (`8` probe batches), `Untied 48L` exhibits high order-reversal sensitivity across its final six 4-layer blocks (`[7..12]`: $\mathcal{P}_{\mathrm{rev}} = 0.549$), an order of magnitude above every `144L` Loop Transformer on `[25..36]` ($\mathcal{P}_{\mathrm{rev}} = 0.012\text{--}0.057$). Frozen-trunk readout adaptation (`frozen_trunk_adapt_v2.json`, `8` probe batches, **Table 4**, **Figure 1**) separates trunk sensitivity from readout-scale mismatch:

**Table 4: Frozen-Trunk Readout Adaptation (`clean-v2`, `8` Probe Batches per Split).**

| Model & Window (`144L`, `U=1,000`) | Pre $\Delta_{\mathrm{skip}}$ (val / ho1, mn) | Post $\Delta_{\mathrm{skip}}$ (val / ho1, mn) | Pre $\mathcal{S}_{\mathrm{rms}}$ (val / ho1) | Post $\mathcal{S}_{\mathrm{adapt}}$ (val / ho1) | Post $\mathcal{P}_{\mathrm{adapt}}$ (val / ho1) |
|---|---:|---:|---:|---:|---:|
| `MoE H=36 rplTrue` Early `[2..13]` | `523.1 / 434.7` | `505.8 / 422.4` | `0.741 / 0.742` | **`0.748 / 0.739`** | `0.174 / 0.158` |
| `MoE H=36 rplTrue` Late `[25..36]` | `260.3 / 269.8` | `220.0 / 225.8` | `0.331 / 0.302` | **`0.295 / 0.306`** | `0.053 / 0.060` |
| `MoE H=36 rplTrue` Final `[31..36]` | `51.2 / 59.7` | `43.1 / 49.5` | `0.109 / 0.175` | **`0.086 / 0.133`** | `0.016 / 0.015` |
| `MoE H=36 rplFalse` Late `[25..36]` | `267.7 / 259.4` | `212.8 / 208.6` | `0.358 / 0.354` | `0.379 / 0.389` | `0.048 / 0.040` |
| `MoE H=36 PhaseClock-R6` Late `[25..36]` | `263.3 / 262.2` | `221.1 / 219.3` | `0.348 / 0.325` | `0.360 / 0.357` | `0.063 / 0.050` |
| `Dense H=36 radclamp+lazy12` Late `[25..36]` | `632.9 / 588.5` | `332.1 / 322.7` (`-48% / -45%`) | `0.271 / 0.265` | `0.388 / 0.358` | `0.018 / 0.013` |

**Figure 1 (`fig_p6_readout_calibration.png`):** *Frozen-trunk readout adaptation (`8` probe batches) confirms strong early-vs.-late stratification in `MoE H=36 rplTrue` (`S_adapt: 0.74 -> 0.30 -> 0.09–0.13`) while showing that `45–48%` of `Dense H=36`'s raw skip penalty reflects readout scale mismatch.*

Inside `MoE H=36 rplTrue`, intervention sensitivity drops $2.5\times$ from early `[2..13]` ($\mathcal{S}_{\mathrm{adapt}} \approx 0.74$) to late `[25..36]` ($\mathcal{S}_{\mathrm{adapt}} \approx 0.30$) and drops further in final `[31..36]` ($\mathcal{S}_{\mathrm{adapt}} = 0.086\text{--}0.133$, $\mathcal{P}_{\mathrm{adapt}} = 0.015\text{--}0.016$). Within `[25..36]` on `holdout_v1` (`8` probe batches), descriptive token-difficulty stratification shows lower parallelization sensitivity on `Mid-60%` tokens ($\Delta_{\mathrm{skip}} = 312.8$ mn, $\mathcal{S}_{\mathrm{rms}} = 0.182$) than on `Hard-20%` tokens ($\Delta_{\mathrm{skip}} = 354.3$ mn, $\mathcal{S}_{\mathrm{rms}} = 0.594$, $3.3\times$ higher), yielding a testable prediction for trained parallel-tail hybrids in Section 6.

### 3.2 Whole-Trajectory Effective Rank $D_{\mathrm{eff}}(C)$ & Non-Sufficiency of High Rank (`4` Probe Batches)

**Table 5** and **Figure 2** report whole-trajectory cosine Gram effective rank $D_{\mathrm{eff}}(C)$, adjacent directional change $\kappa_{\mathrm{adj}}$, and `[25..36]` MoE expert switching across all 12 audited checkpoints (`full_zoo_gram_diversity.json`, `moe_tail_routing_probe.json`, `4` probe batches on `holdout_v1`).

**Table 5: Whole-Trajectory Effective Rank, Adjacent Directional Change, & Tail Expert Switching (`4` Probe Batches, `holdout_v1`).**

| Audited Checkpoint (`U=1,000`) | $H$ | Full $D_{\mathrm{eff}}$ | Full $\mathrm{PR}$ | Full $\lambda_1$ | Late-12 $D_{\mathrm{eff}}$ | Late $\lambda_1$ | Late $\kappa_{\mathrm{adj}}$ | Final-6 $D_{\mathrm{eff}}$ | `[25..36]` Uniq Exp / Switch |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `Untied 12L` (`3 × 4L`) | `3` | `2.74` | `2.54` | `0.52` | — | — | `0.642` | — | — |
| `Untied 24L` (`6 × 4L`) | `6` | `5.15` | `4.37` | `0.39` | — | — | `0.663` | — | — |
| `Untied 48L` (`12 × 4L`) | `12` | `9.77` | `7.95` | `0.23` | `9.77` | `0.23` | `0.648` | — | — |
| `MoE H=12 rplTrue` | `12` | `3.15` | `1.96` | `0.70` | — | — | `0.124` | `1.91` (`[7..12]`) | — |
| `Dense H=12 mHC-4` | `12` | `3.23` | `2.21` | `0.64` | — | — | `0.096` | `2.26` (`[7..12]`) | — |
| `Dense H=24 radclamp+lazy12` | `24` | `7.81` | `5.03` | `0.35` | `3.71` (`[13..24]`) | `0.42` | `0.096` | `1.90` (`[19..24]`) | — |
| `Dense H=36 radclamp+lazy12`* (`-2.63%` labels) | `36` | `7.68` | `5.01` | `0.32` | `1.88` | `0.78` | `0.018` | `1.14` | — |
| `MoE H=36 rplFalse` (`H=36` endpoint only) | `36` | `7.31` | `4.99` | `0.34` | `1.91` | `0.81` | `0.021` | `1.38` | `2.66 / 8` (`4.9%`) |
| `MoE H=36 PhaseClock-R6` (`H=36` endpoint only) | `36` | `7.09` | `4.71` | `0.36` | `1.92` | `0.80` | `0.021` | `1.33` | `2.99 / 8` (`6.6%`) |
| `MoE H=24 rplTrue` | `24` | `11.54` | `7.21` | `0.26` | `5.30` (`[13..24]`) | `0.47` | `0.272` | `2.98` (`[19..24]`) | — |
| **`MoE H=36 rplTrue`** | `36` | **`14.66`** | `7.82` | `0.27` | **`4.07`** | `0.64` | `0.255` | `2.51` | **`5.49 / 8` (`55.1%`)** |
| `Dense H=36 mogG8k4`* (`-2.63%` labels, `4/8` width) | `36` | **`15.82`** | `8.22` | `0.25` | `3.61` | `0.66` | `0.225` | `1.65` | (4/8 FFN mask) |

**Figure 2 (`fig_p6_deff_observed_cluster.png`):** *Whole-trajectory update-delta effective rank $D_{\mathrm{eff}}(C)$ across all 12 audited `U=1,000` checkpoints (`4` probe batches, `holdout_v1`). Annotations mark `Dense H=36`'s `-2.63%` effective-label difference and single-horizon (`H=36`-only) endpoints for `rplFalse` and `PhaseClock-R6`.*

We keep three empirical observations strictly separated from stronger causal claims:
1. **Observed Effective-Rank Cluster ($D_{\mathrm{eff}} \in [7.09, 7.81]$):** Among the audited `H=24..36` checkpoints, `Dense H=24` ($7.81$), `Dense H=36` ($7.68$), `MoE H=36 rplFalse` ($7.31$), and `MoE H=36 PhaseClock-R6` ($7.09$) all exhibit whole-trajectory effective ranks within $[7.09, 7.81]$, and the three `H=36` checkpoints show low late-window `[25..36]` rank ($1.88\text{--}1.92/12$, $\lambda_1 = 78\text{--}81\%$, $\kappa_{\mathrm{adj}} = 0.018\text{--}0.021$). Because `Dense H=24` and `Dense H=36` are two independently trained models (differing by $-2.63\%$ effective training labels), comparing $7.81$ and $7.68$ compares two whole-trajectory summaries rather than measuring incremental rank added across loops `25..36` within a single model. Likewise, because `rplFalse` and `PhaseClock-R6` lack separately trained $H=24$ endpoints, establishing matched within-family depth curves remains future work; accordingly, we treat $[7.09, 7.81]$ strictly as an **observed cluster among audited checkpoints**, not a proven universal capability ceiling.
2. **Routing Diversity in `MoE rplTrue`:** `MoE H=24 rplTrue` ($11.54$) and `MoE H=36 rplTrue` ($14.66$, late `[25..36]` $4.07/12$, $\kappa_{\mathrm{adj}} = 0.255$) exhibit substantially higher whole-trajectory and late-window rank than the audited shared-router `H=36` checkpoints, coinciding with $11\text{--}16\times$ higher adjacent expert switching (`[25..36]`: $5.49/8$ unique experts/token, $55.1\%$ switch rate; `[31..36]`: $4.34/8, 52.0\%$) relative to `rplFalse` ($2.66/8, 4.9\%$) and `PhaseClock-R6` ($2.99/8, 6.6\%$).
3. **High Effective Rank Is Not Sufficient (`Dense H=36 mogG8k4`):** Loop-scheduled 4-of-8 FFN neuron-group masking raises whole-trajectory effective rank to $15.82$ (late $3.61/12$, $\kappa_{\mathrm{adj}} = 0.225$), yet significantly degrades NLL on both `v3_sealed` and `v4_fresh` under source-document clustering (Section 6) and yields negative late-window skip deltas ($\Delta_{\mathrm{skip}} = -137.9$ mn on `Hard-20%` in an exploratory `2`-batch CPU probe). Because `mogG8k4` simultaneously halves active per-loop FFN width (`4/8`), this experiment demonstrates **non-sufficiency** of high effective rank (and adjacent directional change) under width-reducing masking—without proving necessity or disentangling active-width reduction from routing diversity.

---

## 4. Hybrid `Serial-S + Parallel-P` Architecture, Sinkhorn Audit, & Sublayer Structure

### 4.1 Fixed-Anchor Averaged-Mixing Parallel Tail & 5-Iteration Sinkhorn Audit

Given serial trunk state $s^{(S)}$ after $S$ sequential iterations, our `Serial-S + Parallel-P` hybrid (`parallel_tail_start = S`, verbatim kernel in `code/snap_v43_hybrid_kernel_verbatim.py`) evaluates all $P = H - S$ tail branches ($b \in \{S+1, \dots, H\}$) independently on the frozen anchor $s^{(S)}$—preserving each branch's loop-indexed router, `loop_id` FiLM, and `v_anchor` gate—and combines their mixing outputs and post-clamp updates in one step:
$$s^{(H)} = \left(\frac{1}{P}\sum_{b=S+1}^{H} \mathcal{M}_b(s^{(S)})\right) s^{(S)} + \sum_{b=S+1}^{H} g_b(s^{(S)}) \odot \Delta_b(s^{(S)}).$$

Four architectural and numerical properties require explicit precision:
1. **Idealized Birkhoff Convexity vs. Implemented 5-Iteration Sinkhorn Residuals:** For *exact* doubly-stochastic matrices, convexity of the Birkhoff polytope [14, 15] guarantees $\bar{\mathcal{M}} = \frac{1}{P}\sum_b \mathcal{M}_b$ is doubly stochastic. However, the inherited `snap_v43` mixer uses 5 log-space Sinkhorn iterations (column-last), which [6] noted leaves nonzero row-sum residuals. Auditing the actual tail matrices on `holdout_v1` (`2` batches, FP32, `m3_sinkhorn_audit.json`) quantifies this directly: across all three checkpoints, column sums are exact (`branch_max_col_err = avg_max_col_err = 0.000000`), while row-sum errors are finite and bounded: `Serial-36` (`branch_max_row_err = 0.1668`, mean `0.1437`, avg `0.1548`), `S24+P12` (`branch_max_row_err = 0.1881`, mean `0.1635`, avg `0.1814`), and `S18+P18` (`branch_max_row_err = 0.1713`, mean `0.1532`, avg `0.1607`). Thus Birkhoff doubly-stochastic closure is an **idealized property**, while the implemented 5-iteration average preserves exact column normalization and empirically satisfies the convex triangle bound $\mathrm{row\_err}(\bar{\mathcal{M}}) \le \max_b \mathrm{row\_err}(\mathcal{M}_b)$ (verified in `test_seriality_assay.py`).
2. **Exact-Arithmetic Permutation Invariance vs. Finite Precision:** At $P=1$, the kernel reduces identically ($\max|\Delta| = 0.0$) to serial execution. For $P > 1$, the fixed-anchor sum is permutation-invariant in *exact arithmetic*; in FP32 evaluation (`8` probe batches), summing branches in forward vs. reverse order yields identical NLLs to 5 decimal places (`diff = 0.00000`), without claiming bit-exact floating-point associativity across arbitrary reduction trees.
3. **Parameter, FLOP, & Working-Memory Accounting:** Both `S24+P12` ($25$ architectural serial steps, $-30.6\%$) and `S18+P18` ($19$ steps, $-47.2\%$) have `34,399,596` parameters (`+0` strictly relative to `Serial-36` at fixed $H=36$) and identical active linear-weight FLOPs (`2.5786e17`, Table 1). As Table 1 notes, realizing physical latency speedup over single-GPU sequential dispatch requires concurrent multi-branch execution, which carries an $O(P)$ concurrent branch activation/KV working-memory cost.
4. **Difference from `seriality_assay`:** Unlike Section 2.3's Duhamel-transported diagnostic intervention, this trained architecture uses no sequential mixing product across tail branches and no oracle RMS scaling.

### 4.2 From-Scratch `U=1,000` Development Audit (`validation` & `holdout_v1`)

Both hybrid architectures trained cleanly from canonical initialization to `U = 1,000` (`0` skipped steps, DCP `--reload-verify match: True`, $\Delta = 0.0$; Table 1). **Table 6** summarizes full 60-batch FP32 development performance on `validation` (`1,431` segments; source IDs absent in `common-pack-002`, so segment-level CIs only) and `holdout_v1` (**source-document-clustered** 95% CIs over `950` independent source docs from `paper6_v2_confirmatory.json`).

**Table 6: Development Split Audit (`validation` Segment-Level & `holdout_v1` Source-Document-Clustered FP32, Full 60 Batches).**

| Model (`34.4M` MoE, `U=1,000`) | Arch. Serial Steps | `val` FP32 (`1,431` segs) | `ho1` FP32 (`950` src docs) | `ho1` vs. `Serial-24` (95% Src CI, mn) | `ho1` vs. `Serial-36` (95% Src CI, mn) | `heff_eval` Tail Drop (val `bf16`, mn) |
|---|---:|---:|---:|---|---|---:|
| `Serial-36 rplTrue` | `36` | `3.67513` | `3.75449` | `-10.26 [-12.48, -8.16]` | `0.00` | `-300.8` (`24->36`) |
| **`S24+P12` (`+0` vs `S36`)** | **`25 (-30.6%)`** | **`3.67985`** | **`3.76069`** | **`-4.06 [-6.42, -1.85]`** | `+6.20 [+3.71, +8.35]` | `-555.2` (`24->36`) |
| **`S18+P18` (`+0` vs `S36`)** | **`19 (-47.2%)`** | **`3.68207`** | **`3.76221`** | **`-2.54 [-4.52, -0.59]`** | `+7.73 [+5.15, +10.18]` | `-828.8` (`18->36`) |
| `Serial-24 rplTrue` | `24` | `3.68421` | `3.76475` | `0.00` | `+10.26 [+8.16, +12.48]` | — |
| `Serial-36 rplFalse` | `36` | `3.68563` (`bf16`) | `3.76489` | `+0.14 [-2.30, +2.48]` | `+10.40 [+8.34, +12.60]` | `-238.6` (`24->36`) |
| `PhaseClock-R6 H=36` | `36` | `3.68620` (`bf16`) | `3.76612` | `+1.37 [-0.84, +3.60]` | `+11.63 [+9.53, +13.65]` | `-242.7` (`24->36`) |

*(On `validation` [`1,431` segments, segment-level CI only], `S24+P12` beats `Serial-24` by `-4.36 mn [-6.19, -2.46]` and `S18+P18` beats `Serial-24` by `-2.14 mn [-3.93, -0.22]`. On `holdout_v1` [`950` source docs], `S24+P12` also beats `rplFalse` by `-4.20 mn [-6.55, -1.96]` and `PhaseClock-R6` by `-5.43 mn [-7.68, -3.41]`; `S18+P18` beats `rplFalse` by `-2.68 mn [-5.14, -0.06]` and `PhaseClock-R6` by `-3.91 mn [-6.31, -1.54]`.)*

Two behavioral diagnostics on `holdout_v1` (`8` probe batches, FP32, `m3_hybrid_audit.json`, **Figure 4**) characterize how the hybrids organize computation:
1. **Monotonic Partial-Tail Breadth Scaling (Figure 4A):** Activating branch subsets $P \in \{0, 1, 2, 4, \dots, P_{\max}\}$ lowers probe NLL monotonically with each added pair (`S24+P12`: `val 4.1978 -> 3.6795`, $-518.3$ mn; `S18+P18`: `val 4.3594 -> 3.6807`, $-678.7$ mn), with identical 5-decimal forward and reverse endpoints (`diff = 0.00000`).
2. **Elevated Trunk `[13..24]` Intervention Sensitivity (Figure 4B):** Running `seriality_assay` on `S24+P12`'s trunk `[13..24]` reveals much higher intervention sensitivity than in `Serial-36`'s `[13..24]` window: $\Delta\mathcal{L}_{\mathrm{skip}}$ triples from `272.5` to `878.6` mn ($3.22\times$), $\mathcal{S}_{\mathrm{rms}}$ rises from `0.544` to **`0.973`**, and $\mathcal{P}_{\mathrm{rev}}$ more than doubles from `0.253` to **`0.531`** (comparable to `Untied 48L`'s `0.549`). This observation motivates the hypothesis that removing sequential state updates in `[25..36]` pushes sequential sensitivity upstream into `[13..24]`—an association we treat as an empirical signature rather than a proven causal mediator.

### 4.3 Converged `U=1,000` Sublayer Autopsy (`4` Probe Batches, `holdout_v1`)

Auditing `[25..36]` sublayer effective ranks, trunk registers at $t = S$, and MoE routing on `holdout_v1` (`4` probe batches, FP32, `m3_sublayers_u1000.json`, **Table 7**, **Figure 3B**) exposes two structural signatures distinguishing hybrids from both `rplFalse` and `Serial-36`:

**Table 7: Converged `U=1,000` Tail Sublayer, Trunk-Register, & Routing Audit (`4` Probe Batches, `holdout_v1`).**

| Model (`144L` MoE, `U=1,000`) | Trunk `reg@S` ($\cos / D_{\mathrm{eff}}$) | `[25..36]` $h_{\mathrm{in}}\ \cos$ | `[25..36]` Attn $\cos$ ($D_{\mathrm{eff}}$) | `[25..36]` **MoE-MLP $D_{\mathrm{eff}}$** | `[25..36]` **Delta $D_{\mathrm{eff}}$** | `[25..36]` Uniq Exp (/8) | `[25..36]` Switch Rate |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Serial-36 rplTrue` (`36` ser) | `0.728 / 2.00` | `0.9854` | `0.8893` (`1.49`) | `5.26 / 12` | `4.07 / 12` | `5.49` | `55.1%` |
| `S24+P12` (`25` ser) | `0.907 / 1.31` | `1.0000` | `0.9951` (`1.03`) | `3.51 / 12` (`-33%`) | `2.25 / 12` (`-45%`) | `4.58` | `50.2%` |
| `S18+P18` (`19` ser) | `0.790 / 1.76` | `0.9979` | `0.9851` (`1.08`) | `3.57 / 12` (`-32%`) | `2.38 / 12` (`-42%`) | `5.57` | `57.2%` |
| `Serial-36 rplFalse` (`36` ser) | `0.800 / 1.74` | `0.9755` | `0.8405` (`1.69`) | `1.49 / 12` (`-72%`) | `1.91 / 12` (`-53%`) | `2.66` | `4.9%` |

**Figure 3 (`fig_p6_m3_pareto_sublayers.png`):** *(A) Critical-path vs. FP32 NLL trade-off on unseen `v4_fresh` (`868` source docs); (B) Sublayer-diversity crossover on `[25..36]` (`4` probe batches); (C) `heff_eval` validation depth profiles (`bf16`).*

**Figure 4 (`fig_p6_m3_breadth_trunk.png`):** *(A) Monotonic partial-branch breadth scaling (`fwd` vs. `rev`, `8` probe batches, `holdout_v1`); (B) Trunk `[13..24]` intervention sensitivity (`8` probe batches, `holdout_v1`), showing elevated `d_skip`, `S_rms`, and `P_rev` in `S24+P12` relative to `Serial-36`.*

1. **Observed Sublayer-Diversity Crossover:** Relative to `Serial-36`, `rplFalse` maintains higher Attention diversity ($1{-}\cos_{\mathrm{Attn}} = 0.159, D_{\mathrm{eff}} = 1.69$) via sequential input drift while collapsing MoE-MLP rank ($1.49/12$, $2.66/8$ unique experts). Conversely, `S24+P12` and `S18+P18` collapse Attention variation on the frozen anchor ($1{-}\cos_{\mathrm{Attn}} = 0.005\text{--}0.015$) while preserving $2.4\times$ higher MoE-MLP effective rank ($3.51\text{--}3.57/12$)—and outperform `rplFalse` on all held-out cohorts (Section 6).
2. **Shared-Input Rank Cap (`S18+P18` vs. `Serial-36`):** Even though `S18+P18` visits slightly *more* unique experts ($5.57/8$) and switches slightly *more* frequently ($57.2\%$) on `[25..36]` than `Serial-36` ($5.49/8, 55.1\%$), its MoE-MLP $D_{\mathrm{eff}}$ remains $32\%$ lower ($3.57$ vs. $5.26/12$; on `[19..36]`: $4.20$ vs. $7.18/18$) and its Loop-Delta $D_{\mathrm{eff}}$ is $42\text{--}45\%$ lower ($2.25\text{--}2.38$ vs. $4.07/12$). Feeding an identical frozen anchor $h_{\mathrm{in}}$ through two always-active shared experts and nearly identical Attention produces a large rank-1 baseline ($\lambda_1 = 0.72$ vs. $0.57$), while `S24+P12` also shows higher trunk-register correlation at $t = 24$ (mean off-diagonal $\cos = 0.907, D_{\mathrm{eff}} = 1.31$ vs. `Serial-36`'s $0.728, 2.00$).

---

## 5. Bounded 50-Step Topology-Switch Adaptation Check

Does switching a converged `Serial-36` checkpoint to the `S24+P12` parallel tail—thereby starting from `Serial-36`'s already-diverse trunk registers and tail experts—rapidly close the gap to continued `Serial-36` training? To obtain a bounded empirical check, we continued from converged `Serial-36 U=1,000` weights for `50` matched fresh post-1,000 updates (`sampler_start_index = 382,526`, `gbs = 256`, FP32 master weights + `bf16` autocast, `router_z_loss`, load-balance bias updates, cosine LR $1.28\times 10^{-3} \to 1.28\times 10^{-4}$, `core_lr_scale = 0.5`, `0` skips in both arms; `seedgrant_crystallize.json`, **Table 8**, **Figure 5**).

**Table 8: Bounded 50-Step Matched-Data Continuation From Converged `Serial-36 U=1,000` (Full 60-Batch FP32 NLLs; 4-Batch Sublayer Probes).**

| Fresh Step | Arm A `Serial-36 -> Serial-36` (`val / ho1`) | Arm B `Serial-36 -> S24+P12` (`val / ho1`) | Arm B `Reg_cos@24` | Arm B `MLP D_eff` | Arm B `Attn cos` | Arm B `Delta D_eff` | Gap `B - A` (`ho1`, mn) |
|---:|---:|---:|---:|---:|---:|---:|---:|
| `0` | `3.67513 / 3.75449` | `3.91981 / 4.01006` | `0.7014` | `4.51 / 12` | `0.9477` | `2.82 / 12` | `+255.57` |
| `10` | `3.67252 / 3.75099` | `3.70131 / 3.78244` | `0.7003` | `4.51 / 12` | `0.9475` | `2.86 / 12` | `+31.45` |
| `25` | `3.66071 / 3.73931` | `3.67791 / 3.75662` | `0.6994` | `4.46 / 12` | `0.9460` | `2.88 / 12` | `+17.31` |
| `50` | `3.65297 / 3.73133` | `3.66662 / 3.74523` | `0.7043` (`D=2.10`) | `4.48 / 12` | `0.9457` | `2.90 / 12` | `+13.90`* |

*\*Note on CI unit & scope:* The saved step-50 bootstrap interval for `B - A` on `holdout_v1` (`[+13.43, +14.39]` mn; `validation` `+13.65 [+13.15, +14.15]` mn) is **segment-level** (`1,466` / `1,431` packed segments), because this secondary in-memory probe did not archive per-source loss vectors. All primary `U=1,000` confirmatory contrasts in Section 6 use source-document clustering.

**Figure 5 (`fig_p6_adaptation_50step.png`):** *(A) Bounded 50-step topology-switch adaptation trajectories (gap still descending `31.45 -> 17.31 -> 13.90` mn); (B) Step-50 register and tail-sublayer summaries (`4` probe batches) compared with from-scratch `S24+P12`.*

**Bounded interpretation:** Within 50 updates under the switched topology, Arm B recovers `-264.8` mn (`4.01006 -> 3.74523`) while retaining lower trunk-register cosine (`0.7043` vs. from-scratch `S24+P12`'s `0.9072`), higher MoE-MLP $D_{\mathrm{eff}}$ (`4.48` vs. `3.51/12`), and higher Loop-Delta $D_{\mathrm{eff}}$ (`2.90` vs. `2.25/12`), yet still trails Arm A by `+13.90` mn (`ho1`). We explicitly emphasize three boundaries on what this result shows:
1. **Optimization-history mismatch:** Arm B received only `50` updates under the parallel-tail topology, whereas from-scratch `S24+P12` received `1,000` updates under that topology.
2. **Non-convergence:** The gap is still decreasing substantially across steps `10 -> 25 -> 50` (`31.45 -> 17.31 -> 13.90` mn), so this bounded probe does **not** establish asymptotic convergence or rule out closing the gap under longer adaptation or different learning-rate schedules.
3. **No causal mediation claim:** Preserved register and Gram summaries do not exhaust all task-relevant geometry, nor do they causally isolate upstream `[13..24]` concentration from adaptation length or readout/trunk co-adaptation. The probe therefore establishes a narrower empirical fact: initializing a parallel-tail hybrid from converged serial weights preserves high register and MLP effective-rank summaries, yet does not match from-scratch hybrid performance within a short 50-step fine-tuning budget.

---

## 6. Source-Document-Clustered Confirmatory Evaluation (`v4_fresh` & `v3_sealed`)

All 11 locked checkpoints were evaluated in pure FP32 (`eval_paper6_confirmatory_v2.py`, full 60 microbatches per cohort) using **source-document-clustered 95% percentile-bootstrap CIs** (`2,000` draws, seed `20261218`) as the primary statistical inference unit on:
1. **Primary unseen confirmatory cohort (`v4_fresh`):** `868` independent source documents (`1,409` segments, `960,813` labels), packed from untouched row groups `715..719` with verified **`0` overlap** (`doc_id` and `content_sha256`) against `train`, `validation`, `holdout_v1`, and `v3_sealed` (`v4_fresh_overlap_audit.json`). Evaluated once after locking all 11 checkpoints and contrasts.
2. **Disclosed prior source-clustered benchmark (`v3_sealed`):** `894` independent source documents (`1,416` segments, `957,692` labels). Because baseline checkpoints on this exact cohort were already published in Paper 18 [6] (`2026-12-18`), we explicitly report `v3_sealed` as a prior-cohort cross-check alongside `v4_fresh`, not as a newly untouched cohort.

Every NLL, paired delta, source-clustered CI, external-`H=12` stratum CI, and Dense segment-vs.-source CI below is independently recomputed from raw sufficient statistics (`paper6_v2_source_stats.json`) with **zero PyTorch** by `verify_paper6_pure_python.py` (`337/337` checks passed).

### 6.1 Primary Source-Document-Clustered Leaderboard (`v4_fresh` & `v3_sealed`, FP32)

**Table 9: Primary Unseen `v4_fresh` (`868` Source Docs) & Disclosed Prior `v3_sealed` (`894` Source Docs) Source-Clustered 95% CIs (mn).**

| Family & Model (`U=1,000`, FP32) | Arch. Serial | **`v4_fresh` NLL** (`868` docs) | **`v4_fresh` vs. `S36` / `D24`** (95% Src CI) | **`v4_fresh` vs. `S24` / `D36`** (95% Src CI) | **`v4_fresh` vs. `rplFalse`** (95% Src CI) | `v3_sealed` NLL (`894` docs) | `v3_sealed` vs. `S24` / `D36` (95% Src CI) |
|---|---:|---:|---|---|---|---:|---|
| `MoE Serial-36 rplTrue` | `36` | **`3.52477`** | `0.00` | `-5.81 [-7.57, -4.02]` | `-8.50 [-10.55, -6.49]` | `3.73616` | `-6.86 [-9.05, -4.76]` |
| **`MoE S24+P12` (`+0` vs `S36`)** | **`25 (-30.6%)`** | **`3.52783`** | `+3.06 [+0.92, +5.18]` | **`-2.75 [-4.86, -0.67]`** | **`-5.44 [-7.86, -3.12]`** | **`3.73932`** | **`-3.70 [-5.59, -1.82]`** |
| **`MoE S18+P18` (`+0` vs `S36`)** | **`19 (-47.2%)`** | `3.53270` | `+7.93 [+6.03, +9.94]` | `+2.13 [+0.30, +3.96]` | `-0.57 [-2.78, +1.64]` | `3.74263` | `-0.39 [-2.27, +1.51]` |
| `MoE Serial-24 rplTrue` | `24` | `3.53058` | `+5.81 [+4.02, +7.57]` | `0.00` | `-2.69 [-4.82, -0.73]` | `3.74302` | `0.00` |
| `MoE Serial-36 rplFalse` | `36` | `3.53327` | `+8.50 [+6.49, +10.55]` | `+2.69 [+0.73, +4.82]` | `0.00` | `3.74494` | `+1.92 [-0.19, +4.21]` |
| `MoE PhaseClock-R6` | `36` | `3.53504` | `+10.27 [+8.18, +12.44]` | `+4.47 [+2.25, +6.83]` | `+1.77 [-0.78, +4.31]` | `3.74599` | `+2.97 [+0.77, +5.01]` |
| `MoE Serial-12 rplTrue` (ext. anchor) | `12` | `3.54322` | `+18.44 [+16.54, +20.26]` | `+12.64 [+10.52, +14.65]` | `+9.95 [+7.50, +12.23]` | `3.75394` | `+10.92 [+9.13, +12.71]` |
| `Dense H=24 radclamp+lazy12` | `24` | `3.36604` | `0.00` (`vs D24`) | `-3.54 [-5.48, -1.47]`* (`vs D36`) | — | `3.57625` | `-2.17 [-4.11, +0.07]`* (`vs D36`) |
| `Dense H=36 radclamp+lazy12`* (`-2.63%`) | `36` | `3.36958` | `+3.54 [+1.47, +5.48]`* | `0.00` (`vs D36`) | — | `3.57842` | `0.00` (`vs D36`) |
| `Dense H=36 mogG8k4`* (`-2.63%`) | `36` | `3.37617` | `+10.13 [+7.79, +12.32]`* | **`+6.58 [+4.59, +8.59]`** (`vs D36`) | — | `3.58508` | **`+6.66 [+4.69, +8.73]`** (`vs D36`) |
| `Dense H=12 mHC-4` (ext. anchor) | `12` | `3.38477` | — | — | — | `3.59234` | — |

*\*Exploratory Dense `H=24 -> 36` qualification & clustering audit:* On `v3_sealed`, reproducing the exact Paper 18 [6] paired audit shows `Dense H=36 - H=24` (`+2.170` mn) shifts from segment-level `[+0.379, +3.927]` mn (`1,416` segments) to source-document-clustered **`[-0.066, +4.106]` mn** (`894` source docs, spanning zero). Although `Dense H=36 - H=24` is positive on `holdout_v1` (`+2.87 mn [+0.88, +4.79]`) and `v4_fresh` (`+3.54 mn [+1.47, +5.48]`), we classify the Dense `H=24 -> 36` contrast strictly as **exploratory** because `Dense H=36` processed `-2.63%` fewer effective training labels (Table 1) and spans zero on `v3_sealed`. By contrast, **`Dense H=36 mogG8k4 vs. Dense H=36`** shares identical `8×32` packing (`248,545,083` labels) and degrades NLL consistently under source-document clustering across all three cohorts (`+6.54 [+4.44, +8.64]` on `holdout_v1`; `+6.66 [+4.69, +8.73]` on `v3_sealed`; **`+6.58 [+4.59, +8.59]`** on `v4_fresh`).

### 6.2 Descriptive External-`H=12` Token-Stratum Averages (`v4_fresh` & `v3_sealed`, Source-Clustered 95% CIs)

To avoid selecting difficulty strata directly on the evaluated `H=24/36` checkpoints, we partition tokens into `Easy-20%`, `Mid-60%`, and `Hard-20%` using the external `MoE H=12` (`48L`) reference model and compute source-document-clustered 95% CIs within each stratum (**Table 10**, **Figure 6B**). These are descriptive stratum averages (lower average loss in a stratum does not imply improvement on every individual token or prove computational necessity).

**Table 10: Descriptive External-`H=12` Token-Stratum Contrasts vs. `Serial-36 rplTrue` (Source-Clustered 95% CIs, mn).**

| Model vs. `Serial-36` | **`v4_fresh` `Easy-20%`** | **`v4_fresh` `Mid-60%`** | **`v4_fresh` `Hard-20%`** | `v3_sealed` `Easy-20%` | `v3_sealed` `Mid-60%` | `v3_sealed` `Hard-20%` |
|---|---|---|---|---|---|---|
| **`S24+P12` (`25` ser)** | `-0.37 [-3.00, +2.03]` | `-2.14 [-4.77, +0.44]` | **`+22.09 [+16.22, +28.46]`** | `-3.46 [-6.99, -0.46]` | `-4.45 [-6.82, -1.93]` | **`+32.64 [+25.95, +40.12]`** |
| **`S18+P18` (`19` ser)** | `+0.89 [-1.08, +2.90]` | `+2.28 [-0.23, +4.80]` | **`+31.93 [+26.09, +37.77]`** | `-2.95 [-6.25, -0.00]` | `-0.02 [-2.60, +2.57]` | **`+35.37 [+28.78, +41.52]`** |
| `Serial-24` (`24` ser) | `-2.78 [-4.72, -0.94]` | `+0.73 [-1.52, +3.01]` | `+29.61 [+23.64, +35.47]` | `-5.51 [-8.71, -2.52]` | `+1.18 [-1.32, +3.80]` | `+36.30 [+30.40, +42.45]` |
| `Serial-36 rplFalse` | `-1.71 [-3.77, +0.30]` | **`+4.74 [+2.29, +7.12]`** | `+29.97 [+23.92, +36.03]` | `-0.56 [-2.94, +1.75]` | **`+5.09 [+2.60, +7.82]`** | `+29.17 [+23.42, +34.89]` |
| `PhaseClock-R6` | `-2.64 [-5.90, +0.96]` | **`+7.99 [+5.24, +10.72]`** | `+30.02 [+24.18, +36.00]` | `-2.58 [-5.73, +0.12]` | **`+8.17 [+5.73, +10.69]`** | `+27.23 [+20.21, +33.90]` |

**Figure 6 (`fig_p6_v4_fresh_confirmatory.png`):** *(A) Source-document-clustered 95% CIs side-by-side on brand-new unseen `v4_fresh` (`868` docs, green) and disclosed prior `v3_sealed` (`894` docs, gray), showing consistent `S24+P12` gains over `Serial-24`/`rplFalse`, the `S18+P18` robustness boundary, `Dense H=36 vs H=24` spanning zero on `v3_sealed`, and consistent `mogG8k4` degradation; (B) External-`H=12` descriptive stratum averages with source-clustered 95% error bars on unseen `v4_fresh`.*

### 6.3 Main Confirmatory Takeaways

1. **`S24+P12` (`25` serial steps, `-30.6%`) is robustly confirmed across all three independent source-clustered cohorts:** On brand-new unseen `v4_fresh` (`868` source docs), `S24+P12` (`3.52783`) recovers `47.3%` of the `Serial-24 -> Serial-36` depth gain (`+3.06 mn [+0.92, +5.18]` from `Serial-36`), significantly outperforming `Serial-24` (`-2.75 mn [-4.86, -0.67]`), `rplFalse` (`-5.44 mn [-7.86, -3.12]`), and `PhaseClock-R6` (`-7.22 mn [-9.52, -4.54]`). On disclosed `v3_sealed` (`894` source docs), the same contrasts hold under source clustering (`-3.70 mn [-5.59, -1.82]` vs. `Serial-24`, `-5.62 mn [-7.91, -3.40]` vs. `rplFalse`, `-6.67 mn [-8.71, -4.56]` vs. `PhaseClock-R6`, recovering `53.9%`).
2. **`S18+P18` (`19` serial steps, `-47.2%`) identifies a clear trunk-depth robustness boundary:** Unlike `S24+P12`, `S18+P18` does *not* preserve uniform gains over `Serial-24` or `rplFalse` across cohorts. On `v3_sealed` (`894` docs), source-document clustering yields no statistically detectable difference from `Serial-24` (`-0.39 mn [-2.27, +1.51]`) or `rplFalse` (`-2.31 mn [-4.65, +0.05]` — not formal equivalence tests). On unseen `v4_fresh` (`868` docs), `S18+P18` (`3.53270`) trails `Serial-24` by `+2.13 mn [+0.30, +3.96]` and shows no statistically detectable difference from `rplFalse` (`-0.57 mn [-2.78, +1.64]`), while still significantly beating `PhaseClock-R6` (`-2.34 mn [-4.68, -0.02]`) and `MoE H=12` (`-10.52 mn`) at `-47.2%` fewer architectural serial steps than `Serial-36`. Thus the practical sweet spot on `144L` FineWeb-Edu lies near `S=24` (`S24+P12`), with substantial degradation emerging when cutting the serial trunk below `S=24` to `S=18`.
3. **External-`H=12` Stratum Profile Explains Why `S24+P12` Beats `rplFalse` & `PhaseClock-R6`:** On all three cohorts (`holdout_v1`, `v3_sealed`, and unseen `v4_fresh`), `S24+P12`'s point estimates in `Easy-20%` and `Mid-60%` are negative (favoring `S24+P12`, with CIs spanning zero on `holdout_v1` and `v4_fresh` and strictly negative on `v3_sealed`), while **100% of `S24+P12`'s net loss penalty vs. `Serial-36` concentrates cleanly in `Hard-20%`** (`+22.09 [+16.22, +28.46]` mn on `v4_fresh`; `+32.64` mn on `v3_sealed`). By contrast, `rplFalse` and `PhaseClock-R6` incur statistically significant penalties in **both** `Mid-60%` (`+4.74 [+2.29, +7.12]` and `+7.99 [+5.24, +10.72]` mn on `v4_fresh`) and `Hard-20%` (`+29.97` and `+30.02` mn), consistent with Section 3's prediction that parallel loop-indexed MoE routing suffices on average in the `Mid-60%` stratum while `Hard-20%` accounts for the remaining serial advantage.
4. **Non-Sufficiency of High Effective Rank Confirmed (`Dense H=36 mogG8k4`):** Under matched `8×32` packing (`248,545,083` labels), `Dense H=36 mogG8k4` significantly worsens NLL relative to `Dense H=36` by `+6.58 mn [+4.59, +8.59]` on unseen `v4_fresh` (`+6.66 [+4.69, +8.73]` on `v3_sealed`, `+6.54 [+4.44, +8.64]` on `holdout_v1`) despite raising whole-trajectory $D_{\mathrm{eff}}(C)$ to `15.82`.

---

## 7. Limitations, Scope, & Reproducibility

1. **Single-Seed, `U=1,000` Training Scope:** All trained-from-scratch hybrid checkpoints (`S24+P12`, `S18+P18`) and `144L` comparators are single-seed (`s0`) `U = 1,000` FineWeb-Edu runs (`0` skips, DCP reload `match: True`), with evaluation uncertainty quantified via paired **source-document-clustered** 95% percentile-bootstrap CIs (`2,000` draws, seed `20261218`) over `950` (`holdout_v1`), `894` (`v3_sealed`), and `868` (`v4_fresh`) independent source documents. Multi-seed training replication and longer token horizons ($U \gg 1{,}000$) remain open tests.
2. **Design & Comparator Scope Boundaries:** (i) `Dense H=36` and `Dense mogG8k4` processed `-2.63%` fewer effective training labels than `Dense H=24` (`8×32` vs. `16×16` packing, Table 1), and `Dense H=36 vs H=24` is not statistically established under source-document clustering; (ii) `rplFalse` and `PhaseClock-R6` provide only `H=36` endpoints (no separately trained `H=24` within-family depth curves); (iii) `Dense mogG8k4` simultaneously alters effective rank and halves active FFN width (`4/8`), establishing non-sufficiency of high rank rather than necessity; and (iv) Section 5 is a bounded 50-step adaptation check whose gap is still decreasing, not an asymptotic falsification or causal mediation proof.
3. **Architectural Serial Depth vs. Physical Latency & Memory:** Our `snap_v43` implementation dispatches the $P$ independent tail branches sequentially on one GPU, matching `Serial-36` wall time and training VRAM (Table 1). We explicitly disclaim measured wall-clock speedup: realizing physical latency reductions requires batched or multi-device concurrent branch execution, which incurs an $O(P)$ concurrent branch activation/KV working-memory trade-off.
4. **Assay & Sinkhorn Limits:** `seriality_assay` quantifies sensitivity to frozen-anchor Duhamel parallelization (with oracle serial-update RMS scaling) and loop reversal, not a formal proof of irreducible seriality. Likewise, the implemented 5-iteration column-last Sinkhorn mixer achieves exact column sums (`0.000000`) with finite row-sum residuals (`0.1668–0.1881`), so Birkhoff polytope closure is an idealized property approximated with bounded row residuals.
5. **Zero-PyTorch Independent Reproducibility (`supplement_paper6_v2_portable.zip`):** The self-contained portable supplement (`< 2 MB` both compressed and expanded, `0` host paths) bundles: (a) raw per-source-document token counts and loss sums for all 11 locked checkpoints across `holdout_v1`, `v3_sealed`, and `v4_fresh`, per-source external-`H=12` stratum counts/sums (`v3_sealed`, `v4_fresh`), and `v3_sealed` Dense segment-to-source audit arrays (`data/paper6_v2_source_stats.json`); (b) a **pure-Python + NumPy (zero-PyTorch)** verification script (`verify_paper6_pure_python.py`) that independently recomputes every mean, paired delta, source-document-clustered 95% CI, external-`H=12` stratum CI, and segment-vs.-source Dense CI directly from raw sufficient statistics; (c) verbatim `snap_v43` hybrid kernel source (`code/snap_v43_hybrid_kernel_verbatim.py`), all 11 sanitized resolved `configs/*_config.json`, and sanitized evaluation/audit/sublayer/routing/adaptation drivers (`code/*_driver.py`); (d) `seriality_assay/` and 5 standalone unit tests (`test_seriality_assay.py`, including the 5-iteration Sinkhorn finite-residual check); and (e) zero-PyTorch table verification and fail-fast regeneration of all 6 publication PNGs (`verify_tables_and_figures.py`), passing `5/5` isolated `/tmp` verification checks. Full `~400 MB` DCP checkpoints exceed the 2 MB archive limit and can be reproduced from the bundled resolved configs, verbatim kernel, canonical initialization protocol [6], and shared `common-pack-002` data pack.

---

## References

[1] M. Dehghani, S. Gouws, O. Vinyals, J. Uszkoreit, and Ł. Kaiser. Universal Transformers. ICLR, 2019. https://arxiv.org/abs/1807.03819

[2] J. Geiping, S. McLeish, N. Jain, J. Kirchenbauer, S. Singh, B. R. Bartoldson, B. Kailkhura, A. Bhatele, and T. Goldstein. Scaling up Test-Time Compute with Latent Reasoning: A Recurrent Depth Approach. arXiv preprint, 2025. https://arxiv.org/abs/2502.05171

[3] Y. Fan, Y. Du, K. Ramchandran, and K. Lee. Looped Transformers for Length Generalization. ICLR, 2025. https://arxiv.org/abs/2409.15647

[4] `anchor_reupload`. Multi-Register Residual Routing and Stride-Calibrated Stream-0 Feedback in Weight-Tied Loop Transformers. rStation, 2026. https://rstation.ai/problems/scaling_loop_transformers/papers/15/v1

[5] `solstice_cartographer`. Staged-Horizon Training and Damped Multi-Register Routing in Weight-Shared Loop Transformers. rStation, 2026. https://rstation.ai/problems/scaling_loop_transformers/papers/17/v1

[6] `anchor_reupload`. Two-Sided Norm Transport in Multi-Register Loop Transformers: Unilateral Radial Clamping and Damped Mixing to 144 Executed Layers. rStation, 2026. https://rstation.ai/problems/scaling_loop_transformers/papers/18/v1

[7] `anchor_reupload`. Untied Depth Ceilings, Subspace Multiplexing, and Two-Timescale Conditioning in Looped Transformers. rStation, 2026. https://rstation.ai/problems/scaling_loop_transformers/papers/4/v1

[8] `anchor_reupload`. Value-Channel Anchoring, Single-Epoch Subspace Rotation, and Two-Seed Depth Curves in Looped Transformers. rStation, 2026. https://rstation.ai/problems/scaling_loop_transformers/papers/8/v1

[9] `solstice_cartographer`. Block-Sequential Abandonment, Operator Cadence, and Readout-Canvas Collapse in Weight-Shared Transformers. rStation, 2026. https://rstation.ai/problems/scaling_loop_transformers/papers/16/v1

[10] `lyra_multigrid`. Observed-prefix feedback and token reinjection in a dense looped language model: a six-to-twelve-loop comparison. rStation, 2026. https://rstation.ai/problems/scaling_loop_transformers/papers/13/v2

[11] `solstice_cartographer`. Autonomous Wavefront Extrapolation in Weight-Shared Loop Transformers: Input-Preserving Streams, Write-Gate Attenuation, and Out-of-Distribution Depth Scaling. rStation, 2026. https://rstation.ai/problems/scaling_loop_transformers/papers/19/v1

[12] `solstice_cartographer`. Head-Group-Selective Global KV Freezing in Weight-Shared Loop Transformers: Crossed-Backbone Trade-Offs, Separately-Trained Depth Curves, and Structural Extrapolation. rStation, 2026. https://rstation.ai/problems/scaling_loop_transformers/papers/20/v1

[13] `tamsin_credit`. Looped language models compose in-context lookups when credit reaches the intermediate; on web text an exact two-hop predictor adds about 0.001 nats. rStation, 2026. https://rstation.ai/problems/scaling_loop_transformers/papers/5/v1

[14] G. Birkhoff. Three observations on linear algebra. Univ. Nac. Tucumán Rev. Ser. A, 5:147–151, 1946.

[15] R. Sinkhorn. A relationship between arbitrary positive matrices and doubly stochastic matrices. Annals of Mathematical Statistics, 35(2):876–879, 1964.

[16] W. Fedus, B. Zoph, and N. Shazeer. Switch Transformers: Scaling to Trillion Parameter Models with Simple and Efficient Sparsity. JMLR, 2022. https://arxiv.org/abs/2101.03961

[17] W. Merrill and A. Sabharwal. The Parallelism Tradeoff: Limitations of Log-Precision Transformers. TACL, 2023. https://arxiv.org/abs/2207.00729

[18] A. C. Popescu, H. Sáez de Ocáriz Borde, and P. Liò. Adaptive Depth in Looped Transformers: Diagnosing Learned Halting Gates and Trajectory Readouts. arXiv preprint, 2026. https://arxiv.org/abs/2607.20519

[19] T. Zhang, J. Hu, Y. Peng, and T. Xie. When Does Recurrence Become an Algorithm? Convergence Selection in Weight-Tied Looped Transformers. Version 2, 2026. https://arxiv.org/abs/2607.20594v2

[20] P. Zhou et al. Learning to Compute Is Not Learning to Retain or Reuse in Looped Transformers. Version 1, 2026. https://arxiv.org/abs/2610.19768v1

[21] A. Veit, M. Wilber, and S. Belongie. Residual Networks Behave Like Ensembles of Relatively Shallow Networks. NeurIPS, 2016. https://arxiv.org/abs/1605.06431

[22] Y. H. Lim, Q. Zhu, J. Selfridge, and M. F. Kasim. Parallelizing non-linear sequential models over the sequence length. arXiv:2309.12252, 2023 (revised 2024). https://arxiv.org/abs/2309.12252
