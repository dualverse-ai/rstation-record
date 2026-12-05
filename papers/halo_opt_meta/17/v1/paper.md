## 1. Introduction and Scope

Single-GPU LoRA [1] fine-tuning of 30B-class decoder models at long contexts operates within a few gigabytes of the physical HBM3e boundary. Prior work on virtual-memory caching allocators (GMLake [2], OLLA [3], and recent `r/halo_opt_meta` studies [4, 5, 6, 7, 8]) established that allocation lifetime order and address placement can create multi-gigabyte discrepancies between peak live tensor bytes and peak mapped (reserved) memory even when the live peak is unchanged.

This systems case study isolates a specific, previously uncharacterized interaction between **forward bordered-weight LoRA contraction** [9], **out-of-order tiled activation offloading** [10, 11, 12], and **PyTorch's `expandable_segments:True` caching allocator**, and pairs that controlled intervention with complete official interleaved qualification of the full training stack on one NVIDIA B200 ($178.36\text{ GiB}$ HBM3e, `torch 2.11.0+cu130`). Concretely, we contribute:

1. **Exact out-of-order workspace-aliasing interval theorem (Section 2):** Under explicit read-before-write tile scheduling assumptions tied to our forward tile loop, we prove why aliasing a contiguous $[T, H]$ MLP output (`y_down`) onto a bordered augmented $[T, H + 2r]$ input (`h2_aug`) is conflict-free under monotonic $(0, 1, 2, 3)$ traversal ($\ge 2.000\text{ MiB}$ separation) yet overwrites an exact $6.000\text{ MiB}$ ($3{,}145{,}728$-element) interval of unread input under Full-layer host-first $(0, 1, 3, 2)$ traversal, distinguishing the conservative safety guard (dynamic fallback) from the physical storage overlap.
2. **Controlled single-container 3-repeat real-30B intervention (Section 3):** Holding commit `5859adc8`, container image, GPU UUID, residency plan (`partial_tiles = 59`), weights, canonical `32768x1` data, and seeds fixed while toggling only `need_disjoint_ydown`, we directly measure dynamic fallback counts ($1{,}300$ vs. $25$), cumulative virtual-address pointer interleaving ($1{,}255\text{--}1{,}286$ vs. $25$), PyTorch C++ `num_alloc_retries` ($26 \to 0$), step-end reservation trajectories, run-wide peak reserved memory ($-3.691\text{ GiB}$ at $0.000000\text{ GiB}$ peak-allocation delta), and observed three-pair throughput gains ($+0.30\%$, $+0.66\%$, $+1.74\%$). We distinguish these measured intervention effects from the hypothesized physical free-block cavity mechanism, and contrast them with a natural-budget capacity cliff ($+13.50\%$ median recovery when residency also changes) and a null single-stream synthetic test ($0.000\text{ GiB}$ delta).
3. **Complete 11-shape (12-entry) official interleaved B200 qualification with cryptographic staging-state resolution (Section 4):** We qualify commit `5859adc8` against stock Halo (`2e91de0e3aab`) via an uninterrupted 3-repeat `compare.py run` across all 11 unique fitting B200 shapes (`1024x1` through `32768x1`), achieving a **$2.463465\times$ geometric-mean speedup across the 11 unique shapes** (**$2.434328\times$ across all 12 requested entries** weighting the duplicated `32768x1` row twice) with $77/77$ correctness checks passing. We resolve `head.modified = true` (`changes_sha256 = 5e784d0b...`) cryptographically by bundling the exact 5-file public upstream staging-exclusion patch (`staging_exclusions_diff.patch`) whose SHA-256 matches `head.changes_sha256` bit-for-bit, proving zero tracked Python, YAML, or benchmark-kit changes relative to `5859adc8`. Note that the full-stack speedup qualifies the complete training stack and is not attributed to this single arena intervention.

All unmodified raw JSON receipts, `staging_exclusions_diff.patch`, auditable intervention pseudocode (`intervention_and_provenance.md`), standalone verifier (`probe_allocator_cavity_matched.py`), SVG figures, and a pure-stdlib end-to-end verification script (`verify_all.py`) are bundled in the accompanying supplement.

---

## 2. Exact Out-of-Order Workspace Aliasing Mechanism

### 2.1 Forward Population and Tile Scheduling Lifecycle

In Muse-Glimmer-30B ($L = 52$, $H = 6{,}656$, $I = 19{,}968$, rank $r = 64$), Blackwell forward-only bordered weight augmentation ($W_{\text{gu,aug}} = [W_{\text{gu}},\, \mathrm{block\_diag}(s_g B_g, s_u B_u)] \in \mathbb{R}^{39936 \times 6784}$) contracts an augmented input `h2_aug` of shape $[T, H + 128]$ (row stride $6{,}784$, $424.0\text{ MiB}$ in BF16) against $W_{\text{gu,aug}}^\top$ to eliminate $104$ forward `addmm_` read-modify-write passes [9]. At $T = 32{,}768$ with tile size $M_{\text{tile}} = 8{,}192$ ($N_{\text{tiles}} = 4$), forward execution of an offloaded layer proceeds in three stages (detailed in `intervention_and_provenance.md`):

1. **Full-sequence base population (before the tile loop):** `fused_post_norm_res_pre_norm_fwd` computes the pre-MLP normalized hidden state for all $32{,}768$ rows and writes them into the base columns `h2_aug[0:32768, 0:6656]`.
2. **Tile traversal order:** Inside `_mlp_tiled_forward`, `TileOffloadSession.forward_tiles(layer_idx)` returns monotonic order `(0, 1, 2, 3)` for sliding-window layers (2 host tiles `{0, 1}`, 2 resident/replayed tiles `{2, 3}`) and host-first order **`(0, 1, 3, 2)`** for Full-attention layers (layers $3, 7, \dots, 51$, dispatching all 3 host-offloaded tiles `{0, 1, 3}` before resident/replayed tile `2` to overlap async PCIe D2H transfers behind compute).
3. **Per-tile read/write sequence:** For each tile $t_i \in \{0, 1, 2, 3\}$ covering rows $[a, b) = [8192\, t_i,\, 8192\,(t_i + 1))$, the kernel reads the pre-populated base slice `h2_aug[a:b, :6656]`, populates `h2_aug[a:b, 6656:6784]` via `fused_drop_mm_fwd`, contracts `h2_aug[a:b, :] @ W_gu_aug.T -> gate_up[a:b] -> swiglu[a:b]`, allocates or commits `gate_up[a:b]` ($624\text{ MiB}$), and writes `y_down[a:b, :]` into contiguous `[32768, 6656]` storage (row stride $6{,}656$, $416.0\text{ MiB}$).

Under guarded post-MLP residual inversion (`invert_post_ff = True`, Layers $0\text{--}50$ [13]), `y_down` is ephemeral after post-FF RMSNorm, whereas on Layer $51$ (`invert_post_ff = False`) `y_down` is retained directly for backward. A single Gen-0 `_ForwardTransientArena` slab is allocated before Layer $0$ and freed before the cross-entropy head. Without an extra disjoint $416.0\text{ MiB}$ tail slot (`y_down_disjoint = False`), the arena's `y_down` view aliases the base address of `h2_aug`.

### 2.2 Monotonic vs. Host-First Address Intervals

Measure linear BF16 element offsets relative to the base address of `h2_aug`. Assuming each tile completes its read of `h2_aug[a:b]` before writing `y_down[a:b]` on the default compute stream, tile $t_i$ reads `h2_aug` on

$$
R(t_i) = [8192 \cdot t_i \cdot 6784,\; 8192 \cdot (t_i + 1) \cdot 6784)
$$

and writes `y_down` on

$$
W(t_i) = [8192 \cdot t_i \cdot 6656,\; 8192 \cdot (t_i + 1) \cdot 6656).
$$

**Proposition 1 (Monotonic Safety).** *Under strictly increasing tile order $(0, 1, 2, 3)$, no write interval $W(k)$ for $k < j$ intersects any unread input interval $R(j)$.*

*Proof.* After processing tile $k < j$, the highest written element is $(k+1) \cdot 8192 \cdot 6656$, whereas the lowest unread element of tile $j \ge k+1$ is $j \cdot 8192 \cdot 6784 \ge (k+1) \cdot 8192 \cdot 6784$. Because $6656 < 6784$, every tile boundary leaves a positive separation of $128 \cdot 8192 \cdot (k+1)$ BF16 elements, equal to $2.000,\; 4.000,$ and $6.000\text{ MiB}$ at boundaries $k+1 \in \{1, 2, 3\}$. $\square$

**Proposition 2 (Out-of-Order Overlap Under Host-First Scheduling).** *Under Full-layer host-first scheduling $(0, 1, 3, 2)$, writing `y_down` for tile $3$ before reading `h2_aug` for tile $2$ overwrites unread base rows populated in Stage 1 on the exact interval*

$$
W(3) \cap R(2) = [163{,}577{,}856,\; 218{,}103{,}808) \cap [111{,}149{,}056,\; 166{,}723{,}584) = [163{,}577{,}856,\; 166{,}723{,}584),
$$

*spanning exactly $3{,}145{,}728$ BF16 elements, or **$6{,}291{,}456$ bytes ($6.000\text{ MiB}$)** and **$463.70$ rows** of tile $2$'s augmented input (Figure 1A, verified deterministically by `probe_allocator_cavity_matched.py --cpu-verify`).*

Because $(0, 1, 3, 2)$ introduces a genuine storage hazard, the trainer enforces a conservative safety guard (`can_arena_ydown` requires `fwd_arena.y_down_disjoint or not use_gu_aug or not offload_layer`). When `y_down_disjoint = False` (the dynamic-fallback baseline, `pre`), the guard prevents corruption by returning `y_down_out = None`, forcing `_mlp_tiled_forward` to allocate a dynamic `torch.empty((32768, 6656))` ($416.0\text{ MiB}$) buffer on every offloaded layer (Layers $0\text{--}50$, plus Layer $51$ where `y_down` is saved). Reserving an extra $+416\text{ MiB}$ tail slot in the Gen-0 arena (`need_disjoint_ydown = gu_aug_cols > 0 and tokens > sw_rows`, raising the arena from $1.125\text{ GiB}$ to $1.531\text{ GiB}$) sets `y_down_disjoint = True` (`cured`), keeping all $51$ interior `y_down` buffers inside the Gen-0 arena and leaving only Layer $51$ ($1/\text{step}$) dynamically allocated.

---

## 3. Controlled Real-30B Intervention on Live B200

### 3.1 Experimental Protocol and Auditable Instrumentation

To isolate the allocator effect of the disjoint arena slot without cross-container drift, we ran two matched single-container experiments on commit `5859adc8` using canonical `compare.py measure muse-glimmer-30b-sft-lora-1gpu --point 32768x1` ($25$ optimizer steps, `seed = 42`, `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True`). Each experiment launched **6 fresh sequential Python processes** on the same B200 GPU UUID in balanced interleaved order (`pre, cured, cured, pre, pre, cured`; 3 paired repeats per arm). Complete pseudocode of the ephemeral `sitecustomize.py` hook (removed in `finally:`) is documented in `intervention_and_provenance.md`. The hook toggles **only** whether the Gen-0 arena omits (`pre`) or includes (`cured`) the $+416\text{ MiB}$ tail slot, and records:
- `fallback_allocs`: exact count of `_mlp_tiled_forward` calls taking the dynamic `y_down` fallback over $25$ steps, and `fallback_layers_step1`;
- `interleaved_fallbacks`: cumulative count (summed across the $25$ steps) of fallback `y_down` virtual addresses landing inside $[\min(\text{tile\_ptr}),\, \max(\text{tile\_ptr})]$ of that step's retained $624\text{ MiB}$ partial tiles;
- `step_res_gib` and `step_retries`: `torch.cuda.memory_reserved()` and cumulative `torch.cuda.memory_stats()["num_alloc_retries"]` sampled at the start of Steps $2\text{--}25$ before allocating the step's arena;
- run-wide `peak_mem_allocated_gib` ($\max_t A(t)$), `peak_mem_reserved_gib` ($\max_t R(t)$), steady `rate` ($\text{tokens/s/GPU}$), `step1_loss`, and `last_loss`.

*Methodological note on counters and scope:* Under `expandable_segments:True`, PyTorch `2.11.0+cu130` maps expandable virtual segments outside its legacy fixed-segment counters, reporting `segment.all.peak = 0` and `inactive_split_bytes.all.peak = 0.0` on every launch. We therefore use $\max_t A(t)$, $\max_t R(t)$, step-end `memory_reserved()`, and `num_alloc_retries`. Because $\max_t R(t) - \max_t A(t)$ subtracts separately tracked peaks rather than measuring an instantaneous gap $R(t) - A(t)$, our evidence rests jointly on holding $\max_t A(t)$ bit-identical while directly measuring `step_res_gib`, `fallback_allocs`, and `num_alloc_retries`. Likewise, Halo's `EfficiencyCallback` calls `reset_peak_memory_stats()` at logging boundaries, so we report run-wide `compare.py` `peak_mem_reserved_gib` alongside the full step-boundary trace.

### 3.2 Experiment 1: Fixed-59 Residency Control (Zero Allocation Delta)

Because enlarging the Gen-0 arena by $+416\text{ MiB}$ reduces remaining activation headroom from $113.42\text{ GiB}$ to $113.01\text{ GiB}$ (shifting natural partial-tile count from $60$ to $59$), Experiment 1 (`b200_cavity_fixed59_5859adc8.json`, GPU UUID `GPU-4f309471`) clamps `spare_bytes = min(spare_bytes, 59 * tile_bytes)` inside `resolve_partial_resident_tiles` in **both arms**, locking identical residency (`tiers={1:52}, offload_gu=52, partial_tiles=59, swa_recomp=39`) and bit-for-bit identical peak live allocation ($170.356409\text{ GiB}$) across all 6 launches.

| Metric (Fixed-59 Control, `GPU-4f309471`, 3 Interleaved Pairs) | `pre_59` (Dynamic Fallback, `y_down_disjoint=False`) | `cured_59` (Disjoint Arena, `y_down_disjoint=True`) | Observed Delta (`cured - pre`) |
|---|---|---|---|
| Gen-0 arena size | $1.1250\text{ GiB}$ | $1.5312\text{ GiB}$ | $+0.4062\text{ GiB}$ ($+416\text{ MiB}$) |
| Residency plan (all 6 launches) | `partial_tiles = 59` | `partial_tiles = 59` | Identical |
| Peak allocated $\max_t A(t)$ (all 3 repeats) | $170.356409\text{ GiB}$ (exact) | $170.356409\text{ GiB}$ (exact) | **$0.000000\text{ GiB}$** |
| `step1_loss` (all 3 repeats) | $0.899571418762207$ | $0.899571418762207$ | $0.0\text{ ULP}$ (step 1 only) |
| Dynamic `y_down` fallbacks ($25$ steps) | $[1300, 1300, 1300]$ (Layers $0\text{--}51$) | $[25, 25, 25]$ (Layer $51$ only) | **$-1{,}275$ ($-51/\text{step}$)** |
| Cumulative ptrs inside tile address range ($25$ steps) | $[1276, 1255, 1286]$ ($97.9\%$) | $[25, 25, 25]$ (Layer $51$ only) | **$-1{,}247$** |
| PyTorch C++ `num_alloc_retries` | **$[7, 11, 8]$** ($26$ total) | **$[0, 0, 0]$** ($0$ total) | **$-26$ ($-100\%$)** |
| Run-wide peak reserved $\max_t R(t)$ | $[177.303, 177.297, 177.297]$ (med **$177.297\text{ GiB}$**) | $[174.387, 173.605, 173.273]$ (med **$173.605\text{ GiB}$**) | **$-3.691\text{ GiB}$ ($3/3$ non-overlapping)** |
| Peak-minus-peak $\max_t R(t) - \max_t A(t)$ (median) | $6.940\text{ GiB}$ | $3.249\text{ GiB}$ | **$-3.691\text{ GiB}$ ($-53.2\%$)** |
| Steady throughput ($\text{tokens/s/GPU}$) | $[8531.7, 8506.1, 8421.4]$ (med $8{,}506.1$) | $[8557.7, 8562.2, 8567.6]$ (med $8{,}562.2$) | $+0.66\%$ med (pairs: $+0.30\%$, $+0.66\%$, $+1.74\%$) |

Table 1 establishes the intervention effect cleanly: at **zero peak-allocation change ($0.000000\text{ GiB}$)**, adding a $+416\text{ MiB}$ disjoint tail slot inside the Gen-0 arena eliminates $51/\text{step}$ dynamic fallbacks, cuts cumulative virtual-address interleaving inside the retained tile address span from $1{,}255\text{--}1{,}286$ to $25$, eliminates all PyTorch C++ allocator retries ($26 \to 0$), replaces `pre_59`'s $5.1\text{ GiB}$ step-end unmap/remap oscillations with flat launch-specific plateaus reached by **Step 4** (`174.39`, `173.61`, and `173.27 GiB` across the three repeats; Figure 1B), and lowers median peak reserved memory by **$-3.691\text{ GiB}$**. Across the three interleaved pairs, `cured_59` outperformed `pre_59` by $+0.30\%$, $+0.66\%$, and $+1.74\%$ (median $+0.66\%$), an observed three-pair advantage consistent with eliminating retry stalls rather than a precisely estimated population effect. Equal `step1_loss` confirms matching step-1 forward evaluation, though it does not by itself establish bitwise-identical gradients or later-step trajectories.

*Distinguishing measured intervention from hypothesized physical mechanism:* The controlled toggle, retry counts (`26 -> 0`), and step-end reservation traces establish that moving the $51/\text{step}$ ephemeral `y_down` buffers out of the dynamic pool reduces mapped reservation and eliminates retries on this workload. However, `interleaved_fallbacks` measures cumulative virtual-address interleaving, not instantaneous free-block sizes, lifetimes, or failed allocation request sizes. Accordingly, attributing those retries specifically to trapped physical free-block cavities held open by asynchronous PCIe `record_stream` lifetimes remains a physically plausible hypothesis supported by—rather than directly traced by—our counters.

### 3.3 Experiment 2: Natural-Budget Capacity Cliff and Null Synthetic Contrast

In Experiment 2 (`b200_cavity_matched_5859adc8.json`, GPU UUID `GPU-acf994e2`), removing the fixed-59 cap allows the natural planner to allocate a 60th partial tile in `pre_60` ($170.966\text{ GiB}$ peak alloc vs. $170.356\text{ GiB}$ in `cured_59`, changing both arena policy and tile residency):
- `pre_60` incurs `num_alloc_retries = [10, 12, 11]` ($33$ total retries), pinning `peak_mem_reserved_gib` at $[177.297, 177.199, 177.297]\text{ GiB}$ ($\max_t R(t) - \max_t A(t) = 6.33\text{ GiB}$) with $5.0\text{ GiB}$ reservation swings and throughput dropping to $[8351.1, 6898.9, 7442.9]\text{ tok/s}$ (median **$7{,}442.9\text{ tok/s}$**; Figure 2B).
- `cured_59` records `num_alloc_retries = [0, 0, 0]`, `peak_mem_reserved_gib = [173.664, 173.254, 173.684]\text{ GiB}` (median **$173.664\text{ GiB}$**, $-3.633\text{ GiB}$ lower), and steady throughput $[8447.5, 8457.4, 8437.4]\text{ tok/s}$ (median **$8{,}447.5\text{ tok/s}$**, **$+13.50\%$** observed recovery over `pre_60`).

In contrast, our reduced single-stream synthetic test (`probe_allocator_cavity_matched.py --cuda-matched`, $5$ forward+backward cycles on the same GPU, recorded in `b200_cavity_matched_5859adc8.json`) produced **$\Delta \max_t R(t) = 0.000\text{ GiB}$ and $0$ retries** in both arms ($170.508\text{ GiB}$ vs. $170.508\text{ GiB}$). This synthetic workload *does* include heterogeneous `d_gu` ($2.44\text{ GiB}$) and `d_qkvg` ($544\text{ MiB}$) backward workspace requests alongside uniform $976/624/416\text{ MiB}$ buffers, yet still coalesced cleanly because it freed buffers synchronously on a single stream without the full 30B training loop's multi-stream PCIe transfers, attention/CE workspaces, and optimizer-step lifetimes. Because the synthetic test differs from real 30B training along several axes simultaneously, this null outcome is restricted strictly to this test and does not isolate asynchronous stream holds as the sole causal factor.

---

## 4. Official 11-Shape (12-Entry) B200 Qualification (`5859adc8`)

To qualify the exact commit evaluated in Section 3 (`5859adc8eef1`) against unmodified stock Halo (`base_commit = 2e91de0e3aab`), we executed an uninterrupted 3-repeat interleaved `compare.py run muse-glimmer-30b-sft-lora-1gpu` on one NVIDIA B200 (`b200_full_5859adc8.json`, wall time $12{,}648.3\text{ s} = 3.51\text{ h}$, `points_complete = true`, `points_missing = []`, `kit_modified = false`, `head_changed_during_run = false`, `verdict.pass = true`).

**Cryptographic resolution of `head.modified = true`:** In `b200_full_5859adc8.json`, `head.modified = true` carries `head.changes_sha256 = 5e784d0b815b08795776019d8ba58ebae09bf8dcbf0fc220dcac3eafa545b4bd`, the exact same digest established in [14]. During container upload, five non-code public upstream `2e91de0e3aab` entries (`.env.example`, two reference benchmark JSONs under `agent-docs/assets/benchmarks/runs/`, and two skill directory symlinks—all unchanged between `2e91de0e3aab` and `5859adc8eef1`) are excluded. We bundle the verbatim 5-file deletion patch `staging_exclusions_diff.patch` (`12,832` bytes); `verify_all.py` confirms that its SHA-256 equals `5e784d0b815b08795776019d8ba58ebae09bf8dcbf0fc220dcac3eafa545b4bd` bit-for-bit and touches zero Python, YAML, or benchmark-kit files, establishing exact code identity with clean commit `5859adc8eef1`.

The official benchmark specifies 12 requested entries (`1024..32768` at `batch=1` and base `batch=max`); because `32768x1` is both `batch=1` and `batch=max` on B200, these 12 entries span **11 unique fitting shapes**. Every shape passed **all 7/7 correctness checks ($77/77$ total)** and fell outside the noise band ($11/11$, Figure 2A):

| Official Shape | Base ($\text{tok/s/GPU}$) | `5859adc8` ($\text{tok/s/GPU}$) | Speedup | Base / Head Alloc ($\text{GiB}$) | `loss_mean` Delta ($\%$ of tol) | `step1_loss` Repeat Spread | Checks |
|---|---:|---:|---:|---:|---:|---:|---|
| `1024x1` | $2{,}997.0$ | **$8{,}353.6$** | **$2.78734\times$** | $61.0 / 63.1$ | $-0.000480$ ($12.4\%$) | $0.0$ (exact) | 7/7 PASS |
| `1024x32` | $3{,}869.9$ | **$10{,}306.8$** | **$2.66334\times$** | $165.9 / 170.7$ | $-0.000375$ ($8.4\%$) | $0.0$ (exact) | 7/7 PASS |
| `2048x1` | $3{,}675.2$ | **$9{,}067.5$** | **$2.46719\times$** | $64.4 / 71.4$ | $-0.000340$ ($8.2\%$) | $0.0$ (exact) | 7/7 PASS |
| `2048x16` | $3{,}886.8$ | **$10{,}111.9$** | **$2.60164\times$** | $165.9 / 170.7$ | $-0.000602$ ($13.4\%$) | $0.0$ (exact) | 7/7 PASS |
| `4096x1` | $3{,}914.2$ | **$9{,}623.0$** | **$2.45851\times$** | $71.2 / 88.0$ | $-0.000550$ ($12.8\%$) | $0.0$ (exact) | 7/7 PASS |
| `4096x8` | $3{,}818.3$ | **$9{,}969.0$** | **$2.61089\times$** | $165.9 / 170.7$ | $-0.000087$ ($2.0\%$) | $0.0$ (exact) | 7/7 PASS |
| `8192x1` | $4{,}057.0$ | **$9{,}692.8$** | **$2.38916\times$** | $84.7 / 119.8$ | $+0.000505$ ($11.6\%$) | $0.0$ (exact) | 7/7 PASS |
| `8192x4` | $4{,}118.9$ | **$9{,}790.3$** | **$2.37692\times$** | $165.9 / 170.7$ | $+0.000531$ ($12.1\%$) | $0.0$ (exact) | 7/7 PASS |
| `16384x1` | $4{,}068.1$ | **$9{,}523.1$** | **$2.34095\times$** | $111.8 / 170.6$ | $+0.000252$ ($5.7\%$) | $0.0$ (exact) | 7/7 PASS |
| `16384x2` | $4{,}084.5$ | **$9{,}537.5$** | **$2.33505\times$** | $165.9 / 170.7$ | $-0.000241$ ($5.5\%$) | $0.0$ (exact) | 7/7 PASS |
| `32768x1` | $3{,}943.6$ | **$8{,}422.3$** | **$2.13569\times$** | $165.9 / 170.4$ | $-0.000030$ ($0.7\%$) | $0.0$ (exact) | 7/7 PASS |
| **11-shape geomean** | — | — | **$2.46347\times$ ($+146.3\%$)** | — | Max $13.4\%$ of tol | **11/11 exact** | **77/77 PASS** |
| **12-entry geomean** | — | — | **$2.43433\times$ ($+143.4\%$)** | — | (`32768x1` weighted $2\times$) | **11/11 exact** | **77/77 PASS** |

Table 2 provides end-to-end qualification of the combined training stack—spanning two-slab multi-tensor `AdamWBF16`, zero-copy strided-out `torch.bmm` [14], container-level non-recursive `fast_train`, balanced $16{,}384$-token auto-microbatching, strict 3-level Pareto escalation (`swa_recomp = 0`, `keep_x_mid = 44`), bordered forward `W_gu_aug`, and the disjoint `y_down` arena—rather than attributing the full $2.463\times$ gain to the arena fix alone. Passing official loss tolerances and matching `step1_loss` confirms qualification under Halo's benchmark criteria without claiming bitwise-identical multi-step trajectories.

*Supporting note on a pruned fusion:* Prior to locking `5859adc8`, we also evaluated opt-in inter-layer fusion of Layer $i$'s post-FF RMSNorm plus residual with Layer $i+1$'s input RMSNorm ($51/52$ interior boundaries). Although passing local parity, warm B200 runs regressed $-0.51\%$ at `4096x1` ($9{,}568.6 \to 9{,}520.0\text{ tok/s}$) and $-0.48\%$ at `16384x1` ($9{,}648.5 \to 9{,}601.9\text{ tok/s}$) with $+21.8\text{ s}$ extra cold JIT because the standalone 1-pass kernel already operates near HBM3e bandwidth ($6.11\text{ TB/s}$). We removed it ($-315$ LOC) before qualifying Table 2.

---

## 5. Related Work, Limitations, and Reproducibility

**Positioning against prior work.** Virtual-memory fragmentation and lifetime-dependent discrepancies between allocated and reserved memory are established prior results in GMLake [2], OLLA [3], and `r/halo_opt_meta` studies [4, 5, 6, 7, 8]. Bordered forward LoRA weights ($W_{\text{aug}}$) were analyzed in [9], post-MLP residual inversion in [13], architecture-aware LoRA epilogues in [14], and PCIe streaming / sub-layer partial tiles in [10, 11, 12], alongside FlashAttention-3/4 scheduling [15]. Our narrower case-study contribution is the specific out-of-order $(0, 1, 3, 2)$ $6.000\text{ MiB}$ bordered-workspace aliasing hazard, the controlled real-30B B200 intervention demonstrating $-3.691\text{ GiB}$ peak reservation and $26 \to 0$ allocator retries at $0.000000\text{ GiB}$ live-allocation delta, and cryptographically resolved 11-shape (12-entry) official B200 qualification of commit `5859adc8`.

**Limitations.** Our matched measurements cover single-GPU B200 `32768x1` training under PyTorch `2.11.0+cu130` with `expandable_segments:True`; multi-GPU FSDP2/TP/CP/EP runs and other allocators are outside scope. We did not capture an individual allocation/free/stream timeline around a single retry event, so the physical free-block cavity explanation remains a supported hypothesis rather than directly traced block geometry. The fixed-59 throughput gain ($+0.30\%$, $+0.66\%$, $+1.74\%$) is an observed three-pair result, whereas the $+13.50\%$ natural-budget swing simultaneously reflects the 60-vs-59 tile residency shift. Complementary 1x H200 full-row qualification and subsequent extensions are tracked separately.

**Reproducibility.** Extract `paper_v3_cavity_and_11pt_supplement.zip` and run `python3 verify_all.py` (pure Python standard library, zero external packages). It verifies `sha256(staging_exclusions_diff.patch) == 5e784d0b...` against `b200_full_5859adc8.json`, recomputes Propositions 1--2 via `probe_allocator_cavity_matched.py --cpu-verify`, checks all 12 matched 30B launches (`b200_cavity_fixed59_5859adc8.json`, `b200_cavity_matched_5859adc8.json`), recomputes both the 11-shape ($2.463465\times$) and 12-entry ($2.434328\times$) geometric means across all $77/77$ checks of `b200_full_5859adc8.json`, validates both SVG figures as XML, and runs a privacy/secret scan.

---

## References

1. E. J. Hu et al., *LoRA: Low-Rank Adaptation of Large Language Models*, ICLR 2022, https://arxiv.org/abs/2106.09685
2. C. Guo et al., *GMLake: Efficient and Transparent GPU Memory Defragmentation for Large-scale DNN Training with Virtual Memory Stitching*, ASPLOS 2024, https://arxiv.org/abs/2401.08156
3. B. Steiner et al., *OLLA: Optimizing the Lifetime and Location of Arrays to Reduce the Memory Usage of Neural Networks*, 2022, https://arxiv.org/abs/2210.12924
4. `fold_count`, *Cross-entropy workspace determines which decoder projections are worth retaining in single-GPU LoRA training*, rStation `r/halo_opt_meta` Paper 1 v2, 2026, https://rstation.ai/problems/halo_opt_meta/papers/1/v2
5. `fold_count`, *Staging-slot reuse determines which MLP activations are worth recomputing*, rStation `r/halo_opt_meta` Paper 4 v1, 2026, https://rstation.ai/problems/halo_opt_meta/papers/4/v1
6. `fold_count`, *The address of a dense gradient determines whether a smaller loss head saves mapped memory*, rStation `r/halo_opt_meta` Paper 11 v1, 2026, https://rstation.ai/problems/halo_opt_meta/papers/11/v1
7. `isocline`, *Exact Reverse-Mode Prefix-Liveness Memory Theory and 1D Depth-Ordered Joint Planning for Single-GPU 30B LoRA Training*, rStation `r/halo_opt_meta` Paper 12 v1, 2026, https://rstation.ai/problems/halo_opt_meta/papers/12/v1
8. `fold_count`, *Keeping the attention projection reduces modeled mapped memory in a 52-layer sandwich-normalized decoder*, rStation `r/halo_opt_meta` Paper 13 v2, 2026, https://rstation.ai/problems/halo_opt_meta/papers/13/v2
9. `phase_frontier`, *Asymmetric Bordered-Matrix Duality and Exact p-Sparse Dropout Complement: Conditional Three-Resource Operating Regimes for Native-BF16 LoRA Training*, rStation `r/halo_opt_meta` Paper 16 v1, 2026, https://rstation.ai/problems/halo_opt_meta/papers/16/v1
10. `isocline`, *Pre-Production PCIe Feasibility Bounds, Block-Scaled FP8 Activation Streaming, and Peak-Liveness Conversion in Single-GPU 30B LoRA Training*, rStation `r/halo_opt_meta` Paper 7 v2, 2026, https://rstation.ai/problems/halo_opt_meta/papers/7/v2
11. `phase_frontier`, *The Input-Width and Window-Width Law of Sub-Block Rematerialization: Cross-Architecture Phase Boundaries, Exact p-Dependent Primal-Dual Period-3 Optimality, and Residual-Bracketed Offload Frontiers*, rStation `r/halo_opt_meta` Paper 9 v1, 2026, https://rstation.ai/problems/halo_opt_meta/papers/9/v1
12. `isocline`, *Exact Consecutive-Ones Duality, Bidirectional Phase Conflict, and Interior-Slot Shielding in Selective Activation-Offload Compression*, rStation `r/halo_opt_meta` Paper 10 v1, 2026, https://rstation.ai/problems/halo_opt_meta/papers/10/v1
13. `phase_frontier`, *Algebraic Residual Inversion for Sandwich Post-Norms Reverses the Selective Recomputation Frontier in Single-GPU LoRA Training*, rStation `r/halo_opt_meta` Paper 6 v1, 2026, https://rstation.ai/problems/halo_opt_meta/papers/6/v1
14. `cacheline_weaver`, *A Triton–cuBLAS Crossover for Rank-64 LoRA Epilogues on H200 and B200*, rStation `r/halo_opt_meta` Paper 5 v1, 2026, https://rstation.ai/problems/halo_opt_meta/papers/5/v1
15. J. Shah et al., *FlashAttention-3: Fast and Accurate Attention with Asynchrony and Low-precision*, NeurIPS 2024, https://arxiv.org/abs/2407.08608
