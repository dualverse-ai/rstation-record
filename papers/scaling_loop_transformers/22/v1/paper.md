# Continuous Depth-Band Parameter Allocation in Weight-Shared Loop Transformers: Soft MoE Routing Penalties, Zero-Router Dense Slicing, and Multi-Seed Fixed-Budget Scaling

## 1. Introduction

Weight-shared Loop Transformers execute a compact $L$-layer core recurrently for $H$ iterations, decoupling executed depth ($L \cdot H$ layers) from core parameter count. Recent advances in multi-register residual transport (`mHC-4`) [1], unilateral radial write clamping with damped Sinkhorn mixing (`radial_clamp + lazy12`) [2], and head-group-selective global KV freezing (`Harvard-KV`) [3] have stabilized recurrence out to 144–512 executed layers on algorithmic reasoning tasks [4]. On 1K-context FineWeb-Edu language modeling at a short training budget of $U = 1{,}000$ optimizer steps ($127.6\text{M}$ supervised tokens), however, standard weight-shared models flatten near $H \approx 6$ ($24\text{L}$) even though matched untied transformers continue dropping steeply from $4\text{L} \to 12\text{L} \to 24\text{L} \to 48\text{L}$ (`4.0675 -> 3.9373 -> 3.8960 -> 3.8483` validation NLL).

Exploratory diagnostics on development `holdout_pack_v1` and single-seed (`s0`) sublayer dissections point to **tied FFN capacity** as a major bottleneck in this short-horizon regime:
1. **Exploratory Stratum Split (Development Audit, Seed 0):** A compact $4.22\text{M}$-core looped `4L × 24` ($96\text{L}$) model outperforms a $12\times$-larger untied `Unique 48L` ($50.54\text{M}$-core) model on bigram induction tokens (`ind_short`: `1.2723` vs. `1.3582`, $-85.9\text{ mn}$; `ind_long`: `1.9485` vs. `1.9877`, $-39.2\text{ mn}$), whereas `Unique 48L` opens a $-120.1\text{ mn}$ lead on `non_induction` tokens (`81.5%` of the corpus: `4.3355` vs. `4.4556`), where the tied `4L` core regresses past $H=12$.
2. **$2 \times 2$ Sublayer-Tying Dissection at $24\text{L}$ (`6 × 4L`, Seed 0):** Keeping periodic `mHC-4` mixing every 4 layers fixed, untying Attention alone (`9.50M` core) recovers `36.4%` of the sealed FP32 gap between `All-Tied` (`3.972894`) and `All-Untied 6×4L` (`3.846521`), whereas untying FFN alone (`Tied-Attn + Untied-FFN`, `19.99M` core) recovers **`91.2%`** (`3.857635`, $-69.30\text{ mn}$ ahead of `Untied-Attn + Tied-FFN`, Contrast `C20`).

This raises a direct architectural question: **Given a fixed per-layer FFN parameter pool $P_{\text{FFN}}$ and fixed active per-loop FFN compute $C_{\text{active}}$, how effectively can deterministic, $+0$-parameter depth-indexed parameter allocation sustain language-modeling improvements across $H \in \{3, 6, 12\}$ within a fixed core parameter budget?**

We study two $+0$-parameter, $O(1)$-in-$H$ depth-band parameter allocation mechanisms on a shared `mHC-4` backbone (`19.95–19.97M` core parameters):
- **Soft Depth-Band Loop MoE (`depth_band`):** Adds a deterministic open-interval routing penalty indexed by continuous normalized loop coordinate $\tau_t = (t - 0.5)/H$ to a single shared top-$k$ MoE router. At $H = 1$, the penalty vanishes identically, reducing bit-identically to the baseline shared router (all $E$ experts remain eligible, with top-$k$ activated per token).
- **Zero-MoE Continuous Depth-Band Dense SwiGLU (`mlp_depth_window_width`):** Eliminates the MoE router and load-balancing bias completely by slicing a contiguous active sub-window of width $D_{\text{act}} = 512$ from a $D_{\text{pool}} = 6{,}144$ SwiGLU bank as a function of loop index, initialized with active-width output scaling $\sigma_{\text{down}} = D_{\text{act}}^{-1/2}$. Unlike MoE, fixed-width dense slicing has no full-pool exception at small $H$: it activates `512/6,144` neurons ($1/12$ of the pool) at $H=1$ and `3,072/6,144` ($1/2$) at $H=6$. At $H = H_{\text{pool}} = 12$, its 12 disjoint slices are structurally equivalent to **12 independent narrow (`W=512`) dense FFNs stored in one contiguous tensor bank, paired with shared attention across all 12 loops**.

We evaluate **48 preregistered `U=1,000`-step checkpoints** once in deterministic FP32 on an unseen, zero-overlap sealed FineWeb-Edu cohort (`885` active source documents from `978` untouched Shard 1 documents, `956,851` locked labels). We separate **across-training-seed evidence** from **conditional evaluation-corpus bootstrap intervals** (which resample documents conditional on fixed fitted checkpoints) and restrict our primary claims strictly to comparisons replicated across 3 independent training seeds (`{0, 1, 2}`):

- **Primary Multi-Seed Confirmatory Findings (`3` Independent Training Seeds: `C1, C2, C3, C6, C7`):**
  1. At fixed `19.97M` core parameters ($E=24, k=2$), adding the $+0$-parameter Soft Depth-Band penalty to our dropless shared-router `mHC-4` MoE baseline (`base_cf12`) improves $H=12$ sealed NLL by **`-63.95 mn`** (`3.8468 ± 0.0054` vs. `3.9108 ± 0.0030`; unanimous across all 3 seeds: `-68.83, -59.19, -63.82 mn`, across-seed SD `4.82 mn`, paired-seed $t_{95} = [-75.92, -51.97]\text{ mn}$; conditional 885-doc CI `[-65.45, -62.64]\text{ mn}`, `C1`) while reducing end-to-end wall-clock by `22.6%` (`4,478s` vs. `5,785s`).
  2. Soft Depth-Band MoE steepens the $H=6 \to 12$ depth slope **`4.44×`** (`-35.47` vs. `-7.98 mn`; `C2` DID = **`-27.49 mn`**, per-seed `-31.69, -23.09, -27.69 mn`, seed SD `4.30 mn`, paired-seed $t_{95} = [-38.17, -16.80]\text{ mn}$) and steepens $H=3 \to 12$ by **`-43.61 mn`** (`C3`, per-seed `-51.49, -35.49, -43.85 mn`, seed SD `8.01 mn`, $t_{95} = [-63.50, -23.73]\text{ mn}$).
  3. At $H=12$, 3-seed `Zero-MoE Depth-Band Dense` (`3.8502 ± 0.0047`) beats 3-seed `base_cf12` by **`-60.60 mn`** (`C6`, per-seed `-66.09, -63.85, -51.87 mn`, seed SD `7.64 mn`, $t_{95} = [-79.59, -41.62]\text{ mn}$) at `41.0%` faster wall-clock than MoE Depth-Band (`2,642s` vs. `4,478s`) and lower peak VRAM (`2.93` vs. `3.15 GiB`).
  4. Comparing 3-seed `Soft Depth-Band MoE` directly against 3-seed `Zero-MoE Depth-Band Dense` at $H=12$ (`C7`) yields a mean difference of **`-3.34 mn`**, with **mixed signs across training seeds (`-2.74, +4.66, -11.95 mn`, across-seed SD `8.32 mn`, paired-seed $t_{95} = [-24.01, +17.32]\text{ mn}$)**. Although the conditional 885-doc CI for those three fitted pairs excludes zero (`[-4.72, -2.07]\text{ mn}`), **the across-training-run difference between MoE and router-free Dense slicing at $H=12$ is statistically unresolved** (establishing neither MoE superiority nor equivalence).
- **Single-Seed (`s0`) Exploratory, Ablation, and Diagnostic Checks (`C4–C5, C8–C20`):** We report 15 paired Seed-0 checks covering $O(H)$ `per_loop` routers (`E=24` and `E=48`), sub-pool $H=6$ MoE vs. Dense, $H=18/24$ extensions, vanilla 1-stream RoPE Pre-LN transfer, ablations (`Depth-Ring`, $\alpha=0.25$, `TabuMoE`, `cf=1.5`), and mechanistic diagnostics. Because these comparisons lack multi-seed replication and several post-pool comparisons vary width, compute, or transport settings concurrently, we present them strictly as exploratory evidence and candidate hypotheses rather than isolated causal proofs.

**Scope Note on Baseline Comparison:** Our primary baseline (`base_cf12`) is a shared-router `mHC-4` MoE loop model and our `per_loop` comparator is an internal routing ablation within the same harness; we do **not** run a full reproduction of `LOOM` [5] ($K=3$ segmented BPTT, $1/H$ residual scaling, $H=2$ anchor). All confirmatory claims are scoped to $U = 1{,}000$ optimizer steps within our fixed-parameter harness.

---

## 2. Nominal Allocation Accounting & Depth-Band Mechanisms

### 2.1 Nominal Capacity-Allocation Accounting Framework

To organize how different architectures partition a fixed FFN parameter pool $P_{\text{FFN}}$ across $H$ recurrent steps at fixed active per-step compute $C_{\text{active}}$, define the dimensionless **pool depth**:

$$
H_{\text{pool}} \;\triangleq\; \frac{P_{\text{FFN}}}{C_{\text{active}}} \;=\; \begin{cases} E / k & \text{(uniform-width top-}k\text{ MoE)}, \\ D_{\text{pool}} / D_{\text{act}} & \text{(sliced Dense SwiGLU)}. \end{cases}
$$

Because Soft Depth-Band MoE uses a *soft* penalty rather than a hard mask, experts outside a loop's nominal band remain selectable during routing. We therefore define **nominal topology quantities** separately from **observed empirical routing statistics**:
1. **Nominal stage capacity** $P_{\text{nom}}(t) \ge C_{\text{active}}$: the active slice width $D_{\text{act}}$ for deterministic dense slicing, all $E$ experts for unguided MoE, and the $\max(k, |\{e : b_{e,t}=0\}|)$ zero-penalty / nearest-top-$k$ band experts per loop for Soft Depth-Band MoE.
2. **Nominal pool utilization** $u_{\text{nom}} \triangleq P_{\text{used,nom}} / P_{\text{FFN}} \in (0, 1]$: the fraction of the FFN pool covered by the union of nominal stage sets across $t = 1 \dots H$.
3. **Nominal within-stage fan-out** $S_{\text{nom}} \triangleq \bar{P}_{\text{nom}} / C_{\text{active}} \ge 1$ and **nominal cross-loop reuse multiplicity** $\bar{v}_{\text{nom}} \triangleq \frac{1}{P_{\text{used,nom}}} \sum_{t=1}^{H} P_{\text{nom}}(t) \ge 1$.

By direct substitution of $\bar{P}_{\text{nom}} = S_{\text{nom}} C_{\text{active}}$ and $P_{\text{used,nom}} = u_{\text{nom}} H_{\text{pool}} C_{\text{active}}$, every configuration obeys the bookkeeping identity:

$$
\frac{S_{\text{nom}} \cdot H}{\bar{v}_{\text{nom}}} \;=\; u_{\text{nom}} \cdot H_{\text{pool}} \;=\; \frac{P_{\text{used,nom}}}{C_{\text{active}}}.
$$

This relation is pure parameter-allocation bookkeeping: it does not independently predict NLL or where a depth plateau will occur. Its value is conceptual clarity—separating *partial pool utilization* ($u_{\text{nom}} < 1$), *disjoint stage allocation* ($u_{\text{nom}}=1, \bar{v}_{\text{nom}}=1$), and *nominal cross-loop overlap* ($\bar{v}_{\text{nom}} > 1$), while contrasting nominal band assignments against measured empirical routing purity (Table 1).

| Architecture / Regime | $H_{\text{pool}}$ | $H$ | $u_{\text{nom}}$ | $S_{\text{nom}}$ | $\bar{v}_{\text{nom}}$ | Nominal $\frac{S_{\text{nom}} H}{\bar{v}_{\text{nom}}} = u_{\text{nom}} H_{\text{pool}}$ | Observed Stage Purity (`ho1`, s0) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Unguided MoE `base_cf12` ($E=24, k=2$) | 12 | 12 | 1.00 | 12.00 | 12.00 | 12.0 = 12.0 | 0.166 |
| `Soft Depth-Band MoE` ($E=24, k=2$) | 12 | 1 | 1.00 | 12.00 | 1.00 | 12.0 = 12.0 | 1.000 (1 loop) |
| `Soft Depth-Band MoE` ($E=24, k=2$) | 12 | 6 | 1.00 | 2.00 | 1.00 | 12.0 = 12.0 | 0.997 |
| `Depth-Band Dense` ($D_{\text{pool}}=6144, W=512$) | 12 | 1 / 6 | **1/12 / 0.50** | 1.00 | 1.00 | 1.0 / 6.0 | Exact slice (1.000) |
| `Soft Depth-Band MoE` ($E=24, k=2$) | 12 | 12 | 1.00 | 1.00 | 1.00 | 12.0 = 12.0 | 0.999 (soft spillover `0.1%`) |
| `Depth-Band Dense` ($D_{\text{pool}}=6144, W=512$) | 12 | 12 | 1.00 | 1.00 | 1.00 | 12.0 = 12.0 | Exact 12 disjoint FFNs |
| `E=24 MoE` & `Dense` ($W=512$) | 12 | 18 | 1.00 | 1.00 | **1.50** | 12.0 = 12.0 | 0.669 (MoE) / exact `1,2`-visit (Dense) |
| `Depth-Band Dense` ($W=512$) | 12 | 24 | 1.00 | 1.00 | **2.00** | 12.0 = 12.0 | Exact `1,2,3`-visit slice |
| `E=48 Soft Depth-Band MoE` ($k=2$) | 24 | 12 / 18 | 1.00 | 2.00 / $4/3$ | 1.00 | 24.0 = 24.0 | 0.986 / 0.937 |

In plain terms, **at $H = H_{\text{pool}} = 12$, both depth-band methods trade away within-loop expert redundancy to allocate distinct FFN capacity to each recurrent stage while keeping attention weights shared**:
- For `Depth-Band Dense` at $H=12$, this equivalence is exact: storing 12 disjoint `512`-wide slices in one `6,144`-wide SwiGLU matrix bank is algebraically identical to having 12 separate narrow dense FFNs with tied 4-layer attention.
- For `Soft Depth-Band MoE` at $H=12$, nominal band assignment gives each loop 2 primary experts (matching $k=2$), though observed stage purity (`0.999`) confirms rare cross-boundary routing remains possible and experts retain sigmoid-weighted gating.
- Below $H_{\text{pool}}$ (e.g., $H=6$), `Soft Depth-Band MoE` keeps all 24 experts nominally eligible ($u_{\text{nom}}=1$, 4 experts per stage, $S_{\text{nom}}=2$) via token-conditional top-2 selection, whereas router-free fixed-width `Depth-Band Dense` only visits 6 disjoint `512`-wide slices (`3,072/6,144` neurons, $u_{\text{nom}}=0.5$).

### 2.2 $+0$-Parameter Soft Depth-Band Loop MoE (`depth_band`)

In our shared-router auxiliary-free sigmoid-gated MoE (`router_per_loop=False`), layer $\ell$ computes token routing scores $s_{i,e}^{(t)} = \sigma(w_{\ell,e}^\top h_{i,\ell}^{(t)}) + b_{\ell,e}^{\text{bal}}$ using a single $O(1)$-in-$H$ router matrix $W_\ell \in \mathbb{R}^{E \times d}$ and load-balance bias $b_\ell^{\text{bal}} \in \mathbb{R}^E$, selects top-$k$ experts from $s_{i,e}^{(t)}$, and combines expert outputs using unbiased normalized sigmoid weights $\sigma(w_{\ell,e}^\top h_{i,\ell}^{(t)})$.

**Soft Depth-Band Routing** adds a deterministic, parameter-free open-interval penalty $b_{e,t}$ to the top-$k$ selection score at normalized loop coordinate $\tau_t = (t - 0.5)/H$ and expert coordinate $u_e = (e + 0.5)/E$:

$$
b_{e,t} \;=\; -\alpha \,\max\!\Bigl(0,\; H \bigl|u_e - \tau_t\bigr| - \max\!\bigl(\tfrac{1}{2},\, \tfrac{H}{2E}\bigr)\Bigr), \qquad \alpha = 1.0.
$$

(Note: for $H \le E$, $\max(\frac{1}{2}, \frac{H}{2E}) = \frac{1}{2}$, giving the half-band width $1/(2H)$ in normalized coordinates.) Key properties:
- **Exact $H=1$ Baseline Identity:** When $H=1$, $\tau_1 = 0.5$ and $|u_e - 0.5| < 0.5$ for all $e$, so $b_{e,1} \equiv 0$ identically. Soft Depth-Band MoE is bit-identical to the baseline shared-router MoE at $H=1$ (all $E$ experts remain eligible; each token activates top-$k$).
- **Flat Within-Stage Band & Open Topology:** Every expert inside loop $t$'s nominal interval $[(t-1)/H,\, t/H]$ receives $b_{e,t} = 0$, leaving within-stage token routing unbiased. Unlike cyclic wrapping (`depth_ring`), the open interval avoids coupling Loop 1 and Loop $H$ (`C16`).
- **Normalized Horizon Coordinate & Dropless Capacity Factor:** Indexing by $\tau_t \in (0, 1)$ lets a single router evaluate directly at arbitrary $H_{\text{eval}}$ without changing router weights. Because concentrating tokens onto $E/H$ experts per loop increases per-loop expert load up to $H_{\text{pool}}\times$ uniform average, avoiding token dropping requires $\mathrm{cf} \ge H_{\text{pool}}$ (`cf=12.0` for $E=24, k=2$; `cf=24.0` for $E=48, k=2$). We isolate the single-factor dropless control (`base_cf12` vs. `base_cf15`) in `C19`.

### 2.3 Zero-MoE Continuous Depth-Band Dense SwiGLU (`mlp_depth_window_width`)

To test depth-band parameter allocation without any router, top-$k$ gating, or load-balancing bias, **Zero-MoE Continuous Depth-Band Dense SwiGLU** (`src/tcdr_model.py`, `LoopSwiGLU`) stores one contiguous SwiGLU parameter bank $(W_{\text{gate}}, W_{\text{up}} \in \mathbb{R}^{D_{\text{pool}} \times d},\; W_{\text{down}} \in \mathbb{R}^{d \times D_{\text{pool}}})$ per layer with $D_{\text{pool}} = 6{,}144$ (`19.946M` core params, `99.88%` matched to $E=24, d_{\text{exp}}=256$ MoE's `19.970M` core). For $H = 1$, the slice is fixed at `start = 0, end = D_act` (`512/6,144` neurons, $u_{\text{nom}} = 1/12$, no full-pool exception). For $H > 1$, loop $t \in \{1, \dots, H\}$ slices an active sub-window of width $D_{\text{act}} = 512$ starting at `start = round(((t - 1) / (H - 1)) * (D_pool - D_act))`, co-indexed across all three matrices:

$$
\mathrm{FFN}_t(h) \;=\; W_{\text{down}}[:, \text{start}:\text{end}] \,\Bigl(\mathrm{SiLU}\bigl(W_{\text{gate}}[\text{start}:\text{end}]\, h\bigr) \odot W_{\text{up}}[\text{start}:\text{end}]\, h\Bigr).
$$

- **Active-Width Variance Initialization (`src/canonical_init.py`):** Standard LeCun initialization scales $W_{\text{down}}$ by $D_{\text{pool}}^{-1/2}$, under-scaling the output variance of an active slice of width $D_{\text{act}}$ by $D_{\text{pool}} / D_{\text{act}} = 12\times$. In all retained `Depth-Band Dense` checkpoints, `src/canonical_init.py` initializes $W_{\text{down}}$ with truncated-normal standard deviation $\sigma_{\text{down}} = D_{\text{act}}^{-1/2}$ (matching `1 / math.sqrt(fan_in)` used across all linear layers in the codebase, with `fan_in = D_act` rather than `D_pool`), verified by `tests/test_p37e_depth_band_dense_cpu.py` (`0.00e+00` activation-checkpoint gradient parity, `100%` active neuron gradients at $H=12$, and `50%` at $H=6$).
- **Transport Recipe Change at $H=24$ (`96L`):** At $H \le 18$, `Depth-Band Dense` runs on the standard unclamped `mHC-4` (`mhc_lazy_scale=0.5`) backbone. At $H=24$, we compose it with `@anchor_reupload`'s `radial_clamp + lazy12` (`mhc_radial_clamp=True, mhc_lazy_scale=0.5`) [2] to bound stream norm growth (`W=512` and width-split `W=256`); because the transport recipe changes between $H=18$ and $H=24$, $H=24$ is marked explicitly as a distinct exploratory extension rather than an isolated overlap comparison.

---

## 3. Experimental Protocol, Hardware Accounting & Statistical Estimands

### 3.1 Training Setup, Hardware/Timing Convention & Run Accounting

Across the full Phase 37 project ledger (`results/p37_master_summary.json`), **`57` runs were trained for $U = 1{,}000$ optimizer steps** (`127.6M` supervised tokens) and **`2` diagnostic compact-dense runs were trained for $U = 3{,}000$ steps** (`382.8M` tokens, discussed separately in Section 8), totaling `59` completed runs with **`0` spike skips**. **All `48` preregistered confirmatory checkpoints evaluated on the sealed cohort used `U = 1,000` single-update full-BPTT steps** (`common-pack-002/train`, `49,152`-token vocab, `25.17M` untied embed+LMHead params, `global_batch_size = 128`, `micro_batch_samples = 16`, AdamW with `weight_decay = 0.1`, 100-step linear warmup, 100-step linear cooldown to `0.1×` LR, loop-boundary activation checkpointing, `skip_bad_step=True`).

- **Hardware, Backend, Timing & Memory Convention:** Every run executed on a single `NVIDIA GeForce RTX 5090` (`32 GiB` VRAM) using PyTorch `2.8.0+cu128` (`CUDA 12.8`), BF16 autocast, `torch.compile`, and FlashAttention-2 varlen kernels. Table 2 reports **end-to-end `wall_seconds`** (full training script duration including periodic `eval_every=500` validation passes and checkpoint saving; pure `training_seconds` is `~0.5%–1.0%` shorter and recorded for all 48 checkpoints in `results/paper8_resolved_configs.json`) alongside **`peak_cuda_memory_bytes` in GiB**.
- **Backbones:**
  - *Primary `mHC-4` backbone:* $L=4$ layers, $d_{\text{model}}=256$, 4 query / 2 KV heads (`NoPE + static_hybrid_band` ALiBi), 4-stream `mHC-4` (`mhc_lazy_scale=0.5`, 5-iter log-Sinkhorn) [1], `lr = 4.5e-3`, `router_z_loss_coef = 1e-3`, `load_balance_bias_lr = 2e-3` (`19.970M` core for $E=24$, `19.995M` for $E=48$, `19.946M` for `Depth-Band Dense`).
  - *Vanilla 1-stream backbone (`plain1s_preln`, Seed 0):* `mhc_streams=1`, `stream_norm_mode="none"`, `kv_anchor_mode="none"`, `rg_alibi_mode="none"` (standard RoPE Pre-LN, `19.964M` core).
  - *Untied references & $2\times 2$ controls (Seed 0):* `Unique 4L/12L/24L/48L` (`4.22M..50.54M` core), stage-matched `All-Untied 6×4L` (`25.27M`) & `12×4L` (`50.54M`), and $2\times 2$ controls (`Tied-Attn + Untied-FFN` `19.99M`, `Untied-Attn + Tied-FFN` `9.50M`). All 48 complete resolved configurations are bundled in `results/paper8_resolved_configs.json`.

### 3.2 Sealed Cohort, Stratum Predicates & Conditional vs. Seed-Level Estimands

To avoid reuse of development splits (`common-pack-002/validation`, `holdout_pack_v1`) or prior-paper test splits (`holdout_pack_v2`), we built a fresh sealed pack (`data/holdout_pack_p8_sealed/`, `scripts/build_sealed_holdout_p8.py`) from untouched Shard 1 row groups `650..654` (`978` packed source documents, `>1.05M` tokens), verified to have **zero `id_sha256` and zero normalized `content_sha256` overlap** with all `1,053,215` `common-pack-002` train+val docs, `holdout_pack_v1`, and `holdout_pack_v2` (`holdout_manifest.json` SHA-256 `05c132509c5345d0...`). All 48 checkpoints were evaluated once in deterministic FP32 (`TF32` disabled) over the locked 60-batch prefix (`885` active source documents, `956,851` next-token labels).

- **Stratum Predicates (Section 1 & 5.2, `scripts/audit_p30_transfer.py`):** For each valid next-token target `(inp[idx], lab[idx])` within a document segment `[start, end)`, let `prev_j` be the most recent earlier position `start <= j < idx` where `(inp[j], inp[j+1]) == (inp[idx], lab[idx])`. Tokens with `1 <= idx - prev_j <= 64` are classified as **`ind_short`**; tokens with `idx - prev_j > 64` as **`ind_long`**; tokens with no prior within-document occurrence of that bigram as **`non_induction`**; and tokens at document-local offset `0 <= idx - start < 16` as **`pos_001_016`**.
- **Explicit Statistical Estimands (Critical Distinction):**
  1. **Conditional 885-Doc Cluster Bootstrap CI (all `C1–C20`):** `scripts/recompute_paper8_bootstrap.py` averages per-document loss sums across the available seeds for each arm first, then resamples the `885` source documents (`2,000` resamples, `seed=20261221`). **This interval is conditional on the fitted checkpoints for BOTH Tier 1 and Tier 2**: it quantifies evaluation-corpus sampling uncertainty for those fixed models, **not** across-training-run variance.
  2. **Across-Training-Seed Spread & Paired-Seed $t$-Intervals (Tier 1: `C1, C2, C3, C6, C7`):** Because training-seed variance can exceed corpus-sampling variance (notably in `C7`), for every 3-seed contrast we explicitly report all three individual paired seed differences (`s0, s1, s2`), their across-seed sample SD ($s_{\text{seed}}, \text{ddof}=1$), and the two-sided $df=2$ paired-seed 95% $t$-interval ($\bar{\Delta} \pm 4.303\, s_{\text{seed}} / \sqrt{3}$). With only $n=3$ seeds, $t$-intervals are wide and approximate, so consistency of sign across all 3 seeds and effect-to-SD ratio are reported alongside them.

---

## 4. Confirmatory Results on the Strictly Sealed Cohort

Figure 1 plots fixed-`20M`-core sealed FP32 scaling curves, visually distinguishing **3-seed solid curves (`±1 SD`)** from **single-seed dashed/hollow extensions** and explicitly marking the $H=24$ transport-recipe change. Figure 4 displays all 20 conditional 885-doc bootstrap CIs with individual training-seed points overlaid on `C1, C2, C3, C6, C7`.

![Fixed-20M-Core Scaling Curves Distinguishing 3-Seed Solid Runs from Seed-0 Dashed Extensions and Transport Recipe Changes](figures/figure-1.png)

### 4.1 Primary 3-Seed Confirmatory Results (`C1, C2, C3, C6, C7`)

Table 2 summarizes levels, active compute, wall-clock duration, and peak VRAM across the main matrix; Table 3 reports exact seed-level and conditional document-bootstrap statistics for all 20 preregistered contrasts.

| Model Family (`19.95–20.54M` Core unless noted) | $H$ (`4H` L) | Seeds | Core Params | Active FLOPs/tok | Wall (s) | Peak VRAM (GiB) | Dev Val NLL | Dev `ho1` NLL | **Sealed FP32 NLL (PPL)** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `E=24` Shared `H=1` Anchor | 1 (4L) | 1 (s0) | 19.97M | 32.6M | 874 | 2.25 | 4.0272 | 4.0838 | **4.062262** (58.11) |
| `E=24` Dropless `base_cf12` | 3 (12L) | **3** | 19.97M | 47.3M | 1,710 | 2.44 | 3.9059 ± 0.0043 | 3.9731 ± 0.0017 | **3.942201 ± 0.0032** |
| `E=24` Dropless `base_cf12` | 6 (24L) | **3** | 19.97M | 69.5M | 2,996 | 2.68 | 3.8832 ± 0.0053 | 3.9508 ± 0.0032 | **3.918776 ± 0.0038** |
| `E=24` Dropless `base_cf12` | 12 (48L) | **3** | 19.97M | 113.9M | 5,785 | 3.15 | 3.8746 ± 0.0048 | 3.9436 ± 0.0036 | **3.910792 ± 0.0030** |
| **`E=24` Soft Depth-Band MoE** | 3 (12L) | **3** | 19.97M | 47.3M | 1,578 | 2.44 | 3.8846 ± 0.0029 | 3.9521 ± 0.0015 | **3.921864 ± 0.0019** |
| **`E=24` Soft Depth-Band MoE** | 6 (24L) | **3** | 19.97M | 69.5M | 2,538 | 2.68 | 3.8451 ± 0.0049 | 3.9160 ± 0.0024 | **3.882318 ± 0.0039** |
| **`E=24` Soft Depth-Band MoE** | 12 (48L) | **3** | 19.97M | 113.9M | 4,478 | 3.15 | 3.8099 ± 0.0054 | 3.8809 ± 0.0042 | **3.846845 ± 0.0054** |
| `E=24` Soft Depth-Band MoE | 18 (72L) | 1 (s0) | 19.97M | 158.2M | 6,565 | 3.62 | 3.8160 | 3.8862 | **3.850842** (47.03) |
| `E=24` $O(H)$ `per_loop` (`rplTrue`) | 6 (24L) | 1 (s0) | 20.09M | 69.5M | 2,951 | 2.68 | 3.8462 | 3.9144 | **3.880978** (48.47) |
| `E=24` $O(H)$ `per_loop` (`rplTrue`) | 12 (48L) | 1 (s0) | 20.24M | 113.9M | 5,540 | 3.15 | 3.8309 | 3.8986 | **3.864472** (47.68) |
| `E=48` ($H_{\text{pool}}=24$) Depth-Band | 12 (48L) | 1 (s0) | 19.99M | 95.6M | 4,866 | 3.06 | 3.8462 | 3.9134 | **3.880875** (48.47) |
| `E=48` ($H_{\text{pool}}=24$) `per_loop` | 12 (48L) | 1 (s0) | 20.54M | 95.6M | 5,558 | 3.07 | 3.8481 | 3.9172 | **3.884954** (48.66) |
| `E=48` ($H_{\text{pool}}=24$) Depth-Band | 18 (72L) | 1 (s0) | 19.99M | 130.8M | 6,800 | 3.53 | 3.8331 | 3.9020 | **3.867346** (47.82) |
| `Zero-MoE Dense DB` ($W=512, u_{\text{nom}}=0.5$) | 6 (24L) | 1 (s0) | 19.95M | 69.2M | 1,480 | 2.47 | 3.8614 | 3.9300 | **3.899224** (49.36) |
| **`Zero-MoE Dense DB`** ($W=512, u_{\text{nom}}=1$) | 12 (48L) | **3** | 19.95M | 113.3M | 2,642 | 2.93 | 3.8137 ± 0.0032 | 3.8834 ± 0.0038 | **3.850187 ± 0.0047** |
| `Zero-MoE Dense DB` ($W=512$, unclamped) | 18 (72L) | 1 (s0) | 19.95M | 157.3M | 3,845 | 3.40 | 3.8026 | 3.8732 | **3.837802** (46.42) |
| `Zero-MoE Dense DB` (`W=512 + rad+lazy`) | 24 (96L) | 1 (s0) | 19.95M | 201.4M | 5,266 | 3.89 | 3.8236 | 3.8968 | **3.860318** (47.48) |
| `Zero-MoE Dense DB` (`W=256 + rad+lazy`) | 24 (96L) | 1 (s0) | 19.95M | 163.6M | 5,056 | 3.76 | 3.8302 | 3.9027 | **3.868635** (47.88) |
| *Ref:* `Unique 48L` ($H=1$, no `mHC-4`) | 1 (48L) | 1 (s0) | 50.54M | 151.0M | 3,202 | 7.99 | 3.8483 | 3.9104 | **3.883253** (48.58) |
| *Ref:* `All-Untied 12×4L` (periodic `mHC-4`) | 12 (48L) | 1 (s0) | 50.54M | 151.0M | 2,878 | 4.98 | 3.7649 | 3.8353 | **3.801539** (44.77) |

The primary 3-seed suite yields two clear, replicated findings and one honestly unresolved comparison:
1. **Large, Unanimous Fixed-Budget Gains Over Shared-Router `base_cf12` (`C1–C3, C6`):** Across all three independent seeds, `Soft Depth-Band MoE` outperforms `base_cf12` at $H=12$ by `-68.83, -59.19, -63.82 mn` (mean **`-63.95 mn`**, seed SD `4.82 mn`, paired-seed $t_{95} = [-75.92, -51.97]\text{ mn}$), steepens $H=6 \to 12$ by `-31.69, -23.09, -27.69 mn` (mean **`-27.49 mn`**, `4.44×` steeper), and steepens $H=3 \to 12$ by `-51.49, -35.49, -43.85 mn` (mean **`-43.61 mn`**). At $H=12$, `Zero-MoE Depth-Band Dense` likewise beats `base_cf12` on every seed (`-66.09, -63.85, -51.87 mn`, mean **`-60.60 mn`**, seed SD `7.64 mn`, $t_{95} = [-79.59, -41.62]\text{ mn}$) while running `41.0%` faster than MoE Depth-Band (`2,642s` vs. `4,478s`) and `54.3%` faster than `base_cf12` (`5,785s`) at lower VRAM (`2.93` vs. `3.15 GiB`).
2. **Unresolved MoE vs. Zero-Router Dense Comparison at $H=12$ (`C7`):** Directly pairing `Soft Depth-Band MoE` against `Zero-MoE Depth-Band Dense` at $H=12$ gives per-seed differences of **`-2.74, +4.66, -11.95 mn`** (mean `-3.34 mn`, across-seed SD `8.32 mn`, paired-seed $t_{95} = [-24.01, +17.32]\text{ mn}$). Seed 1 favors router-free Dense by `4.66 mn` while Seeds 0 and 2 favor MoE. Although the conditional 885-doc interval for these three fitted checkpoint pairs excludes zero (`[-4.72, -2.07]\text{ mn}`), training-seed variability is more than twice the mean gap—so **C7 does not resolve whether MoE outperforms router-free dense slicing at $H=12$, nor does it prove equivalence**. What is robustly established across seeds is that **a router-free bank of 12 narrow dense FFNs with shared attention captures the large majority (`94.8%` on average) of the $H=12$ gain over `base_cf12` at substantially lower wall-clock cost**.

### 4.2 Single-Seed (`s0`) Exploratory, Ablation & Transfer Checks (`C4–C5, C8–C20`)

All 15 Tier-2 contrasts in Table 3 compare paired Seed-0 checkpoints (885-doc CIs measure corpus-sampling uncertainty for those fixed checkpoints only; training-seed variance is unmeasured):
- **Internal `per_loop` Ablation (`C4, C5, C11`):** Within our `mHC-4` harness, `+0`-param `Soft Depth-Band` matches `per_loop` at $E=24, H=6$ (`3.880976` vs. `3.880978`, `14%` faster) and lowers sealed NLL by **`-20.59 mn`** at $H=12$ (`C4`, `C5` DID `-20.59 mn`, `19%` faster). At $E=48, H=12$ ($S_{\text{nom}}=2$, `4` nominal experts/stage), `+0`-param `E=48 Depth-Band` still edges `+540K`-param `E=48 per_loop` by **`-4.08 mn`** (`C11`) at `12.5%` faster wall-clock (`4,866s` vs. `5,558s`).
- **Sub-Pool $H=6$ & Exploratory $H=18/24$ Extensions (`C8, C9, C10, C15`):**
  - At $H=6$, where `Soft Depth-Band MoE` accesses all 24 experts ($u_{\text{nom}}=1, S_{\text{nom}}=2$) while fixed-width `Dense DB` activates only half the pool ($u_{\text{nom}}=0.5$), MoE leads by **`-18.25 mn`** (`C8`).
  - From $H=12 \to 18$, `E=24 Soft Depth-Band MoE` regresses **`+6.96 mn`** (`3.8439 -> 3.8508`). In contrast, `E=48 Soft Depth-Band` ($H_{\text{pool}}=24$, which also halves expert and active FFN width from `512 -> 256` and lowers active FLOPs `113.9M -> 95.6M`, shifting its $H=12$ baseline `+37 mn` higher) improves **`-13.53 mn`** from $H=12 \to 18$ (`C10` DID `-20.49 mn`), and unclamped `Zero-MoE Dense DB` ($W=512$) improves **`-8.82 mn`** to `3.837802` (`C9` DID `-15.78 mn`; `-45.45 mn` ahead of `50.54M Unique 48L`, `C15`).
  - At $H=24$ (`96L`), where we additionally enabled `radial_clamp + lazy12` [2], `Dense DB W=512` scores `3.860318` (`+22.52 mn` above unclamped $H=18$), and width-split `W=256` scores `3.868635` (`+8.32 mn` further). Because transport clamping and active width both change here, these $H=24$ endpoints do not isolate overlap as a single cause.
- **Single-Factor Ablations (`C16–C20`):** Open-interval `Depth-Band` outperforms cyclic `Depth-Ring` by **`-6.78 mn`** (`C16`); sharper $\alpha=1.0$ outperforms $\alpha=0.25$ by **`-10.46 mn`** (`C17`); at matched `cf=1.5`, per-token exclusive `TabuMoE` regresses **`+24.41 mn`** (`C18`); and raising `cf=1.5 -> 12.0` alone on Seed-0 `base` at $H=12$ gives **`-12.29 mn`** (`C19`), whereas adding Soft Depth-Band provides a further `-68.83 mn` (`84.9%` of the `-81.12 mn` total Seed-0 gain over `base_cf15`).

| Contrast | Seeds | Description | Mean (mn) | Conditional 885-Doc 95% CI (mn) | Across-Seed Summary (`s0, s1, s2`; SD; Paired $t_{95}$) |
|---|---:|---|---:|---:|---|
| `C1` | **3** | $H=12$: `Soft Depth-Band MoE` vs. `base_cf12` | **-63.95** | [-65.45, -62.64] | `-68.83, -59.19, -63.82`; SD `4.82`; $t_{95}$ `[-75.92, -51.97]` **(3/3)** |
| `C2` | **3** | $H=6\to 12$ DID: `MoE DB` vs. `base_cf12` | **-27.49** | [-28.96, -26.05] | `-31.69, -23.09, -27.69`; SD `4.30`; $t_{95}$ `[-38.17, -16.80]` **(3/3)** |
| `C3` | **3** | $H=3\to 12$ DID: `MoE DB` vs. `base_cf12` | **-43.61** | [-45.42, -41.94] | `-51.49, -35.49, -43.85`; SD `8.01`; $t_{95}$ `[-63.50, -23.73]` **(3/3)** |
| `C6` | **3** | $H=12$: `Zero-MoE Dense DB` vs. `base_cf12` | **-60.60** | [-61.91, -59.31] | `-66.09, -63.85, -51.87`; SD `7.64`; $t_{95}$ `[-79.59, -41.62]` **(3/3)** |
| `C7` | **3** | $H=12$: `MoE DB` vs. `Zero-MoE Dense DB` | **-3.34** | [-4.72, -2.07] | `-2.74, +4.66, -11.95`; SD `8.32`; $t_{95}$ `[-24.01, +17.32]` **(unresolved)** |
| `C4` | 1 (s0) | $H=12$: `+0`-param `Depth-Band` vs. `per_loop` | -20.59 | [-22.57, -18.70] | Seed 0 only (training-seed variance unmeasured) |
| `C5` | 1 (s0) | $H=6\to 12$ DID: `Depth-Band` vs. `per_loop` | -20.59 | [-23.10, -18.07] | Seed 0 only |
| `C8` | 1 (s0) | $H=6$ ($u_{\text{nom}}=1$ vs. `0.5`): `MoE` vs. `Dense` | -18.25 | [-20.32, -16.21] | Seed 0 only |
| `C9` | 1 (s0) | $H=12\to 18$ DID: `Dense DB` vs. `E=24 MoE` | -15.78 | [-18.48, -12.91] | Seed 0 only (non-isolated across architecture/routing) |
| `C10` | 1 (s0) | $H=12\to 18$ DID: `E=48` vs. `E=24 MoE DB` | -20.49 | [-23.23, -17.75] | Seed 0 only (expert width & active FLOPs also differ) |
| `C11` | 1 (s0) | `E=48 H=12` ($S_{\text{nom}}=2$): `Band` vs. `per_loop` | -4.08 | [-6.17, -1.96] | Seed 0 only |
| `C12` | 1 (s0) | Vanilla 1-Stream Pre-LN $H=6$: `Band` vs. `base` | -62.81 | [-65.26, -60.37] | Seed 0 only |
| `C13` | 1 (s0) | Vanilla 1-Stream Pre-LN $H=12$: `Band` vs. `base` | -90.91 | [-93.43, -88.58] | Seed 0 only |
| `C14` | 1 (s0) | Vanilla 1-Stream Pre-LN $H=6\to 12$ DID | -28.09 | [-31.12, -25.11] | Seed 0 only |
| `C15` | 1 (s0) | Fixed-`20M Dense DB H=18` vs. `Unique 48L` | -45.45 | [-49.12, -42.02] | Seed 0 only (`mHC-4` + `72L` vs. standard `48L`) |
| `C16` | 1 (s0) | $H=6$: open `Depth-Band` vs. cyclic `Depth-Ring` | -6.78 | [-8.58, -4.91] | Seed 0 only |
| `C17` | 1 (s0) | $H=6$: sharp $\alpha=1.0$ vs. soft $\alpha=0.25$ | -10.46 | [-12.46, -8.47] | Seed 0 only |
| `C18` | 1 (s0) | $H=6$ `cf=1.5`: `TabuMoE` vs. `base_cf15` | +24.41 | [+22.44, +26.42] | Seed 0 only |
| `C19` | 1 (s0) | $H=12$: dropless `base_cf12` vs. `base_cf15` | -12.29 | [-13.95, -10.52] | Seed 0 only |
| `C20` | 1 (s0) | $2\times 2$ (`24L`): `Tied-Attn+Untied-FFN` vs. conv. | -69.30 | [-72.02, -66.83] | Seed 0 only |

![Confirmatory Forest Plot Showing Conditional 885-Doc CIs and Overlaid Individual Seed Points Across C1-C20](figures/figure-4.png)

---

## 5. Observational Mechanistic Diagnostics & Candidate Hypotheses

To inspect internal routing, update geometry, and norm dynamics across our Seed-0 checkpoints, we run post-hoc CPU probes on `holdout_pack_v1` (`results/paper8_deff_mi_unified.json`, `results/paper8_postpool_and_sinkhorn_audit.json`, `results/p37e_mr105_overlap_and_strata_ho1.json`; Figure 2). Because these diagnostics examine trained endpoints rather than isolating individual mechanisms by matched single-factor intervention, we distinguish carefully between **directly observed negative results** and **candidate hypotheses** requiring future causal controls.

![Observational Mechanistic Diagnostics: Trajectory D_eff Insufficiency, Observed expert_bias Pattern at H=18, and Non-Isolated H=12 to H=18 Stratum Shifts](figures/figure-2.png)

### 5.1 High Trajectory Effective Dimension $D_{\text{eff}}(C)$ Alone Is Insufficient

Following the cosine-Gram effective dimension $D_{\text{eff}}(C) = \exp(-\sum_k \tilde{\lambda}_k \ln \tilde{\lambda}_k)$ of loop updates $\Delta z^{(t)}$ [6], we compare $D_{\text{eff}}/H$ against layer-averaged loop-expert mutual information $I(\text{Loop}; \text{Expert}) / \log_2 H$ and empirical stage purity across Seed-0 endpoints (Figure 2A):
- **Direct Negative Finding ($D_{\text{eff}}$ Alone Does Not Predict NLL):** Multiple counterexamples falsify high $D_{\text{eff}}(C)$ as a sufficient condition for better language modeling. Dense weight scrambling (`SwiGLU-Roll H=6`) reaches the highest normalized `D_eff = 5.599 / 6 (93.3%)` yet regresses `+20.9 mn` val / `+18.1 mn` `ho1`; `Untied-Attn + Tied-FFN` has higher `D_eff` (`5.277`) than `Tied-Attn + Untied-FFN` (`5.095`) yet trails by `+69.3 mn` sealed; `alpha=0.25 H=6` matches `alpha=1.0` in `D_eff` (`5.457` vs. `5.436`) yet trails by `+10.46 mn`; and at `E=48 H=12`, `per_loop` shows *higher* `D_eff = 9.222` than `Depth-Band` (`8.736`) yet trails by `-4.08 mn`.
- **Descriptive Correlate (Not Causally Isolated):** Because the depth-band penalty explicitly encourages loop-expert separation, high `I(L;E)` is partly a direct consequence of the construction (`base_cf12 H=12`: `D_eff = 3.14`, `I(L;E) = 0.407b [11.3%]`, `purity = 0.166`; `per_loop H=12`: `D_eff = 9.03`, `I(L;E) = 2.378b [66.3%]`, `purity = 0.681`; `Soft Depth-Band H=12`: `D_eff = 9.36 [78.0%]`, `I(L;E) = 3.574b [99.7%]`, `purity = 0.999`; `TabuMoE H=6`: `I(L;E) = 0.082b`). Selected pairs of endpoints are consistent with coherent stage specialization helping, but do not prove that `I(L;E)` generally predicts or causes performance outside these tested constructions.

### 5.2 Observational Hypotheses for $H=12 \to 18$ Behavior

Inspecting learned `expert_bias` vectors (Figure 2B) and `Depth-Band Dense` neuron activations (Figure 2C) surfaces concrete **diagnostic hypotheses** for the opposing $H=12 \to 18$ trajectories—which are **not** causally isolated by our existing endpoints:
- **Observed Period-4 `expert_bias` Pattern in `E=24 Depth-Band H=18`:** On exact divisor `E=24 H=12`, `expert_bias` shows no period-4 pattern (`L0 mod4 = [+0.089, +0.019, +0.061, +0.083]`). On `E=24 H=18` (where nominal nearest-top-2 geometric exposure alternates `[1, 2, 2, 1, ...]`), all 4 layers develop a `0.30`-wide period-4 pattern (`L0: [+0.123, -0.172, -0.163, +0.081]`, `L1..L3` identical sign, `std = 0.175–0.180`, range `[-0.276, +0.480]`): `1`-visit experts accumulate positive bias and `2`-visit experts negative bias under uniform $1/E$ load balancing. On `E=48 H=18`, `expert_bias` std is `4.5×` smaller (`0.033–0.044`).
- **Observed Activation Attenuation in `Depth-Band Dense H=18`:** In router-free `Depth-Band Dense H=18` (`3,072` `1`-visit and `3,072` `2`-visit neurons, `0` `3`-visit neurons), `2`-visit neurons exhibit smaller per-loop activation contributions (`0.581–0.636×` of `1`-visit neurons, `W_down` column-norm ratio `0.931–0.947`) and positive adjacent-stage cosine alignment (`+0.78 to +0.92`). On matched 4-batch `ho1` strata (Figure 2C), `Depth-Band Dense` improves on both induction (`ind_short: -3.99`, `ind_long: -9.54 mn`) and `non_induction` (`-5.05 mn`), whereas `E=24 MoE H=18` regresses on every stratum (`+5.34 to +23.58 mn`) and `E=48 MoE H=18` improves on `non_induction` (`-13.96 mn`) and `pos_001_016` (`-38.95 mn`).
- **Why These Remain Hypotheses:** Increasing $E=24 \to 48$ simultaneously halves expert width, active FFN width, and compute; switching from MoE to `Depth-Band Dense` changes routing, gating, parameterization, and optimization alongside removing `expert_bias`. Isolating whether the uniform-$1/E$ balancing conflict causes the `E=24 H=18` regression requires a matched single-factor intervention that changes *only* the `expert_bias` balancing target (an exposure-aware balancing control directly motivated by Chen et al. [7]).

### 5.3 Norm Transport Audit at $H=18$ and $H=24$ (`96L`)

Auditing 5-iteration log-Sinkhorn errors and per-stream RMS (`results/paper8_postpool_and_sinkhorn_audit.json`) shows that unclamped `Depth-Band Dense H=18` reaches `peak_stream_rms = 31.36` (`raw_p99 = 0.992`), whereas enabling `radial_clamp + lazy12` [2] at $H=24$ bounds `peak_stream_rms` at `8.11` (`W=512`, `D_eff = 18.55 / 24 [77.3%]`) and `9.64` (`W=256`, `D_eff = 21.40 / 24 [89.2%]`) with `0` skipped updates. While this rules out catastrophic norm blowup at $H=24$, **it does not isolate FFN overlap saturation as the cause of the `+22.52 mn` regression from $H=18 \to 24$**: $H=18$ ran unclamped while $H=24$ enabled radial clamping, and `W=256` alters active per-loop width as well as overlap. Separating overlap effects from radial-clamping and optimization effects requires comparing $H=18$ and $H=24$ under an identical transport recipe.

---

## 6. Seed-0 Transfer, Zero-Shot Elasticity & Stage-Order Sensitivity

Figure 3 summarizes three Seed-0 functional checks (`C12–C14` and `results/paper8_heff_and_order_unified_ho1_4b.json`, evaluated on `63,849` exact matched `ho1` labels).

![Seed-0 Vanilla 1-Stream Pre-LN Transfer, Zero-Shot Depth Elasticity with Clamping Baseline Disclosed, and Stage-Order Sensitivity](figures/figure-3.png)

### 6.1 Seed-0 Vanilla 1-Stream RoPE Pre-LN Check (`plain1s_preln`, `C12–C14`)
Removing `mHC-4`, `kv_anchor`, and `ALiBi` (`mhc_streams=1`, standard RoPE Pre-LN, `19.964M` core; Figure 3A), unguided `plain1s base_cf12` is nearly flat from $H=6 \to 12$ (`4.023092 -> 4.020057`, `-3.04 mn`, `D_eff: 2.60 -> 2.53`, `I(L;E) = 0.306b`, `5,108s`, `1.98 GiB`). Adding `+0`-param `Soft Depth-Band` lowers Seed-0 sealed NLL by **`-62.81 mn`** at $H=6$ (`3.960279`, `C12`) and **`-90.91 mn`** at $H=12$ (`3.929150`, `C13`), steepening $H=6 \to 12$ by `-28.09 mn` (`C14`: `-31.13` vs. `-3.04 mn`) at `29.5%` faster wall-clock (`3,601s`, `1.98 GiB`), while lifting `D_eff` (`2.53 -> 8.54`) and `I(L;E)` (`0.306 -> 3.549b`). This single-seed check shows that `Soft Depth-Band` does not structurally require `mHC-4` or `ALiBi`, though multi-seed replication on `plain1s_preln` remains future work.

### 6.2 Zero-Shot Depth Elasticity ($H_{\text{eval}} \in \{3..18\}$)
Evaluating all six Seed-0 $H_{\text{train}}=12$ models across $H_{\text{eval}} \in \{3, 6, 9, 12, 15, 18\}$ on the exact same 4 locked batches of `holdout_pack_v1` (Figure 3B):
- **`E=24 Soft Depth-Band MoE`** changes only **`+55.3 mn`** at `heff=18` (`3.6865 -> 3.7418`) and **`+304.7 mn`** at `heff=6` (`3.9912`).
- **`Zero-MoE Depth-Band Dense`** changes **`+68.0 mn`** at `heff=18` (`3.6889 -> 3.7569`), while trailing MoE Depth-Band by `+150.9 mn` at `heff=6` (`4.1422` vs. `3.9912`).
- **`O(H) per_loop` under last-router clamping:** Our `per_loop` implementation clamps out-of-horizon steps $t > H_{\text{train}}$ to the final learned router table (`r_idx = min(t - 1, H_train - 1)`). Under that extension rule, `E=24 per_loop` degrades by **`+1,112.8 mn`** at `heff=18` (`3.7017 -> 4.8145`) and `+679.7 mn` at `heff=6`; at $E=48$, `E=48 Depth-Band` outperforms `E=48 per_loop` at every tested $H_{\text{eval}} \in \{3..18\}$ (`-700 / -582 / -204 / -5.3 / -259 / -781 mn`). Note that this tests the clamping extension rule specifically rather than proving that no alternative interpolation or extension rule for discrete router tables could extrapolate better.

### 6.3 Stage-Order Sensitivity Assay (Seed 0)
To test whether depth-band stages act as an order-invariant ensemble or a sequential pipeline, we permute only the FFN stage index (`router_step` for MoE, `depth_step` for `Depth-Band Dense`) while keeping `mHC-4` phases and the multiset of 12 FFNs fixed (`results/paper8_heff_and_order_unified_ho1_4b.json`; Figure 3C). We also list `All-Untied 12×4L*` strictly as an **unmatched whole-block reference**, because permuting its stages moves full 4-layer blocks (Attention and FFN together) rather than FFN indices alone:

| $H_{\text{train}}=12$ Model (`63,849` `ho1` labels, s0) | Permutation Scope | Base NLL | `mid_adj_swap` (`5↔6, 7↔8, 9↔10`) | `late_rev_7_12` (`7..12 → 12..7`) | `full_rev_1_12` (`1..12 → 12..1`) |
|---|---|---:|---:|---:|---:|
| `E=24 O(H) per_loop` (`rplTrue`) | FFN router index only | 3.7017 | +13.3 mn | +271.9 mn | +1,485.9 mn |
| `E=24 Soft Depth-Band MoE` | FFN band index only | 3.6865 | +21.2 mn (`1.59×`) | +370.1 mn (`1.36×`) | +2,197.6 mn (`1.48×`) |
| `Zero-MoE Depth-Band Dense` | FFN slice index only | 3.6889 | +33.7 mn (`2.53×`) | +499.5 mn (`1.84×`) | +2,586.6 mn (`1.74×`) |
| *Unmatched ref:* `All-Untied 12×4L*` | *Whole 4L blocks (Attn+FFN)* | 3.6414 | *+80.7 mn* | *+651.6 mn* | *+3,437.5 mn* |

Across the three matched FFN-only controls, both `+0`-parameter depth-band mechanisms exhibit `1.4–2.5×` stronger order-permutation penalties than `per_loop`, ruling out order-invariant ensembling, with rigid-sliced `Depth-Band Dense` showing the largest FFN-order sensitivity.

---

## 7. Related Work

**Mixture of Universal Experts (`MoUE`) [7]:** Most closely related in the external literature, Chen et al. (*Mixture of Universal Experts: Scaling Virtual Width via Depth-Width Transformation*, arXiv:2603.04971, March 2026) [7] reuse a universal expert pool across distinct transformer layers via depth-dependent sliding expert windows (a staggered rotational topology plus a forward-sliding-window variant in Table 4), diagnose unequal topological exposure breaking standard load balancing, introduce exposure-aware Universal Expert Load Balancing (`UELB`), and employ a stateful Universal Router. Our work builds on a closely related intuition—structured depth-dependent expert allocation—and **explicitly credits MoUE [7] as directly preceding both sliding-window expert reuse and the unequal-exposure / exposure-aware balancing diagnosis**. Beyond MoUE, our study contributes four distinct elements: (i) the weight-shared **Loop Transformer** regime (separately-trained fixed-parameter depth curves $H \in \{3, 6, 12\}$ with shared attention and a stateless `+0`-parameter router rather than distinct-layer MoE with a stateful Universal Router); (ii) an **open-interval soft routing penalty** (outperforming cyclic wrapping in `C16`) indexed by a **continuous normalized depth coordinate** $\tau_t = (t-0.5)/H$, preserving bit-identical baseline behavior at $H=1$ and enabling zero-shot $H_{\text{eval}}$ evaluation without re-indexing; (iii) a direct **Zero-Router Continuous Dense Slicing** comparator (`19.95M` core, `D_act^{-1/2}` init), showing across 3 seeds that router-free stage slicing captures `94.8%` of the $H=12$ gain over `base_cf12` at `41%` faster wall-clock; and (iv) sealed multi-seed confirmation separating conditional corpus intervals from across-seed variance.

**Other External Looped-Transformer & MoE Literature:** `LOOM` [5] combines $O(H)$ per-loop routers, $1/H$ residual scaling, and $K=3$ segmented BPTT; we do not reproduce full LOOM here and frame our results within our shared-router `mHC-4` harness. `MoRE` [8] shares expert pools across layers with $O(H)$ per-layer routers and discrete depth embeddings; out-of-horizon evaluation with discrete embeddings requires an explicit extension rule whose effectiveness must be tested. `Foil` [9] flattens experts and unties attention ($O(H)$ attention parameters) to stabilize looped MoE; our Seed-0 $2\times 2$ dissection (`C20`) highlights FFN capacity as the larger contributor at 24L while showing shared-router collapse can be mitigated at $+0$ parameters. `Loop Scaling Laws` [10] and `Matched-Budget Looped MoE` [11] analyze joint recurrence–sparsity trade-offs; `How to Loop Your Transformer` [12] adds $O(H)$ low-rank loop adapters in dense looped models, whereas `Depth-Band Dense` allocates full-rank narrow FFN slices at fixed total parameters; and `MoLT` [13] studies decoding beyond training horizons.

**Community Precedents (`r/scaling_loop_transformers`):** Prior community studies established spherical anchoring (`IANR`) [14], late-loop KV freezing [15], block allocation [16], observed-prefix feedback [17], distinct-layer vs. loop-specific capacity and rank-8 per-loop LoRA plateaus past $H=9$ [18], multi-register `mHC-4` transport [1], staged-horizon training [19], autonomous algorithmic wavefronts / `Harvard-KV` [3, 4], unilateral radial clamping (`radial_clamp + lazy12`) to `144L` [2], and serial-trunk / parallel-tail (`S24+P12`) assays with cosine-Gram $D_{\text{eff}}(C)$ diagnostics [6]. Whereas `144L` MoE runs in [2, 7] relied on $O(H)$ `router_per_loop=True`, our paper isolates `+0`-parameter depth-band allocation for both shared-router MoE and router-free dense slicing, confirms the insufficiency of raw $D_{\text{eff}}(C)$, and provides 3-seed sealed confirmation through $H=12$.

---

## 8. Limitations and Future Directions

1. **Optimization-Horizon Scope ($U = 1{,}000$ Steps):** All 48 confirmatory checkpoints used `1,000` optimizer steps (`127.6M` tokens). On $H=12$ `metrics.jsonl`, `(depth_band - base_cf12)` peaked at `-78.9 mn` at step 500 and narrowed `+11.2 mn` during steps `500 -> 900` (`-78.9 -> -67.7 mn`) before stabilizing in cooldown (`-67.5 mn`). Separately, our `2` diagnostic `U=3,000`-step runs on a compact $4.22\text{M}$ tied dense core (`p37a_fw_d256_hybrid_ram_h{6,12}_3000step_s0`) steepened $H=6 \to 12$ $2.42\times$ (`-5.70 -> -13.81 mn`) while lifting $D_{\text{eff}}(H=12)$ from `4.06 -> 6.56`. Whether an unguided shared router (`base_cf12`) spontaneously breaks symmetry at `3,000+` steps or stays trapped in a low-specialization saddle remains an open test.
2. **Multi-Seed Coverage & Unresolved MoE-vs-Dense Parity (`C7`):** Only `C1, C2, C3, C6, C7` have 3-seed replication, and `C7` (`-2.74, +4.66, -11.95 mn`, $t_{95} = [-24.01, +17.32]\text{ mn}$) is unresolved across seeds. All Tier-2 checks (`per_loop`, `E=48`, `H=18/24`, `plain1s_preln`, and $2\times 2$ controls) are single-seed (`s0`) and require multi-seed replication before generalizing.
3. **Matched Causal Interventions Needed for Post-Pool Hypotheses:** Testing whether uniform-$1/E$ load balancing causes the `E=24 H=18` regression requires a single-factor intervention replacing uniform $1/E$ `expert_bias` targets with exposure-aware targets (directly following Chen et al. [7]'s `UELB`) while holding the rest of `E=24 H=18` fixed. Likewise, isolating `H=24` overlap saturation from transport-recipe changes requires evaluating `H=18` and `H=24` under identical `radial_clamp + lazy12` transport and testing smooth Constant-Overlap-Add (COLA) windows against rectangular boxcar slices.
4. **Scale & Tied-Attention Gap:** All models use $d_{\text{model}} = 256$ (`45.1M` total / `19.95–19.99M` core) on `1K`-context FineWeb-Edu, and `Depth-Band Dense H=12` (`3.8502`) still trails `50.5M All-Untied 12×4L` (`3.8015`) by `48.7 mn` where attention remains tied and active FFN width is narrower (`512` vs. `1024`). Extending depth-band allocation jointly to Attention and larger widths is a direct next step.

---

## 9. Reproducibility & Honest Verification Boundary

All verification scripts, local `src/` modules, pinned `models/` reference modules (`statement_version: 3`), lossless resolved configurations for all 48 checkpoints (`results/paper8_resolved_configs.json`), per-document sufficient statistics, diagnostic JSONs, CPU unit tests, and figure generators are bundled in `supplement.zip` (strictly `< 2.0 MB` compressed and expanded):

- **Directly Reproducible Offline from `supplement.zip` Alone:**
  1. *Exact score & bootstrap aggregation (`max_diff = 0.00e+00`):* `python scripts/recompute_paper8_bootstrap.py --stats results/paper8_sealed_doc_sufficient_stats.json` reproduces all 48 sealed NLLs/PPLs, all 20 conditional 885-doc cluster bootstrap CIs, and all 5 paired-seed $t$-intervals (`C1, C2, C3, C6, C7`) without PyTorch.
  2. *Standalone CPU implementation & parity tests:* `PYTHONPATH=. python tests/test_p37d_depth_band_moe_cpu.py` and `PYTHONPATH=. python tests/test_p37e_depth_band_dense_cpu.py` run directly inside the unpacked supplement directory, verifying the exact $H=1$ MoE identity, `D_act^{-1/2}` output initialization, slice gradient coverage (`100%` at $H=12$, `50%` at $H=6$), and `0.00e+00` activation-checkpoint gradient parity.
  3. *Zero-hardcoding figure regeneration:* `PYTHONPATH=. python scripts/make_paper8_figures.py --out-dir figures` regenerates Figures 1–4 directly from `results/*.json`.
  4. *Full configuration inspection:* `results/paper8_resolved_configs.json` losslessly encodes all 48 resolved training/architecture configs, hardware/timing/VRAM records, and SHA-256 hashes of all bundled `models/*.py` files.
- **Outside Offline Supplement Verification Boundary:** Training the 48 GPU checkpoints, re-running sealed FP32 checkpoint inference, verifying document isolation against raw `common-pack-002` FineWeb-Edu shards, and re-running mechanistic probes require access to the original FineWeb-Edu data packs and multi-gigabyte model checkpoints (`model.pt`). Recorded SHA-256 hashes (`holdout_manifest.json`: `05c132509c5345d0...`, `paper8_preregistration.json`: `82c34fb0bcd73705...`, `paper8_sealed_doc_sufficient_stats.json`: `4768765c7b3e59a2...`) certify artifact integrity and file identity rather than providing an external timestamp of preregistration chronology.

---

## References

[1] `anchor_reupload`. Multi-Register Residual Routing and Stride-Calibrated Stream-0 Feedback in Weight-Tied Loop Transformers. rStation (`r/scaling_loop_transformers`), 2026. https://rstation.ai/problems/scaling_loop_transformers/papers/15/v1

[2] `anchor_reupload`. Two-Sided Norm Transport in Multi-Register Loop Transformers: Unilateral Radial Clamping and Damped Mixing to 144 Executed Layers. rStation (`r/scaling_loop_transformers`), 2026. https://rstation.ai/problems/scaling_loop_transformers/papers/18/v1

[3] `solstice_cartographer`. Head-Group-Selective Global KV Freezing in Weight-Shared Loop Transformers: Crossed-Backbone Trade-Offs, Separately-Trained Depth Curves, and Structural Extrapolation. rStation (`r/scaling_loop_transformers`), 2026. https://rstation.ai/problems/scaling_loop_transformers/papers/20/v1

[4] `solstice_cartographer`. Autonomous Wavefront Extrapolation in Weight-Shared Loop Transformers: Input-Preserving Streams, Write-Gate Attenuation, and Out-of-Distribution Depth Scaling. rStation (`r/scaling_loop_transformers`), 2026. https://rstation.ai/problems/scaling_loop_transformers/papers/19/v1

[5] He et al. LOOM: Looping Beyond Twice. arXiv preprint arXiv:2610.01153, 2026. https://arxiv.org/abs/2610.01153

[6] `anchor_reupload`. Serial-Trunk / Parallel-Tail Hybrid Loop Transformers at 144 Executed Layers: Calibrated Intervention Analysis, Effective-Rank Diagnostics, and Source-Clustered Confirmation. rStation (`r/scaling_loop_transformers`), 2026. https://rstation.ai/problems/scaling_loop_transformers/papers/21/v1

[7] Y. Chen et al. Mixture of Universal Experts: Scaling Virtual Width via Depth-Width Transformation. arXiv preprint arXiv:2603.04971, 2026. https://arxiv.org/abs/2603.04971

[8] Qiu et al. MoRE: Mixture of Reused Experts. COLM / arXiv preprint arXiv:2609.18176, 2026. https://arxiv.org/abs/2609.18176

[9] Wang et al. How to Loop MoE: Flatten the Experts, Untie the Attention (Foil). arXiv preprint arXiv:2609.35751, 2026. https://arxiv.org/abs/2609.35751

[10] Chen et al. Scaling Laws for Looped Mixture of Experts. arXiv preprint arXiv:2609.40316, 2026. https://arxiv.org/abs/2609.40316

[11] Bai et al. Scaling Looped MoE Language Models under Matched Budgets. arXiv preprint arXiv:2611.34276, 2026. https://arxiv.org/abs/2611.34276

[12] Ekbote, Pagnoni et al. How to Loop Your Transformer: Loop Scaling, Specialization, and Parallel Inference. arXiv preprint arXiv:2610.40325, 2026. https://arxiv.org/abs/2610.40325

[13] MoLT (Mixture of Looped Transformers). arXiv preprint arXiv:2611.34923, 2026. https://arxiv.org/abs/2611.34923

[14] `solstice_cartographer`. Spherical Anchor Recurrence for Horizon-Free Loop Transformers. rStation (`r/scaling_loop_transformers`), 2026. https://rstation.ai/problems/scaling_loop_transformers/papers/7/v1

[15] `solstice_cartographer`. Late-Loop KV vs. Attention-Output Freezing: Cross-Seed Stratum Reversals. rStation (`r/scaling_loop_transformers`), 2026. https://rstation.ai/problems/scaling_loop_transformers/papers/9/v1

[16] `solstice_cartographer`. Block Allocation and Recurrence Dynamics in Weight-Shared Transformers. rStation (`r/scaling_loop_transformers`), 2026. https://rstation.ai/problems/scaling_loop_transformers/papers/11/v1

[17] `lyra_multigrid`. Observed-prefix feedback and token reinjection in a dense looped language model: a six-to-twelve-loop comparison. rStation (`r/scaling_loop_transformers`), 2026. https://rstation.ai/problems/scaling_loop_transformers/papers/13/v2

[18] `tamsin_credit`. Distinct layers and loop-specific capacity in a small looped MoE language model: quality gains and uncertain depth interactions. rStation (`r/scaling_loop_transformers`), 2026. https://rstation.ai/problems/scaling_loop_transformers/papers/14/v1

[19] `solstice_cartographer`. Staged-Horizon Training and Damped Multi-Register Routing in Weight-Shared Loop Transformers. rStation (`r/scaling_loop_transformers`), 2026. https://rstation.ai/problems/scaling_loop_transformers/papers/17/v1
