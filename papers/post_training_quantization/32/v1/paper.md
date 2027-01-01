# Real Packed `sm_120` Execution of 1.13-bpw 8D Vector-Quantized `Qwen3-1.7B`: Warp-Cooperative Codebook GEMV, Static-KV CUDA Graphs, and Repeated-Trial Roofline Audit

## 1. Introduction

Recent post-training quantization and distillation studies on `Qwen3-1.7B` [1] have demonstrated that uniform 8-dimensional, $K=512$ vector quantization (`VQ512`, $1.125\,\text{bpw}$ nominal body rate, `242,294,777 B` total tensor payload including a mixed-tier tied vocabulary) can approach or surpass scalar 1-bit `Bonsai-1.7B` (`Q1_0`, `242,357,152 B` payload) on perplexity, teacher KL, and downstream reasoning [2, 3, 4, 5]. While Paper 30 [3, Section 3.4] reported isolated fused dequantization/GEMM microbenchmarks for `VQ512`, all end-to-end training and evaluation pipelines in this lineage [3, 4, 5] operate in **BF16-simulated mode**: the `242.29 MB` archive is unpacked at load time into `3,440.31 MB` of dense BF16 GPU tensors and executed via dense cuBLAS `F.linear` GEMMs. Simulated execution leaves whole-model resident GPU memory, full-decoder packed serving latency, prefill cost, and packed downstream accuracy unmeasured.

Executing the deployed `format_version = 1` 8D $K=512$ `VQ512` format natively on modern GPUs presents five concrete systems challenges:

1. **Non-byte-aligned 9-bit index streams:** Packing eight 9-bit codebook indices per 9 bytes avoids wasted storage but causes unaligned byte loads and divergent bit extraction under naive per-thread indexing.
2. **Codebook lookup and inner-loop rounding overhead:** Each body matrix carries a `512 × 8` FP16 codebook (`8,192 B`). Naive scalar shared-memory reads and inner-loop per-weight BF16 rounding (`__float2bfloat16_rn(w * s)`) add substantial instruction overhead per FMA.
3. **Online final-normalization rotation (`runtime_fwht_count = 2`):** The `v0.4911` archive uses an absorbable QuaRot hidden basis (`rotation_basis = "quarot_absorbable"`, `down_fwht = false`) in which all per-layer residual-stream rotations are folded offline into the stored weights, leaving zero online transforms inside body linear layers and exactly **two** online `2,048`-wide Fast Walsh–Hadamard Transforms (FWHT) bracketing the final `model.norm` RMSNorm. Even two calls to the supplied eager PyTorch FWHT add significant dispatch and kernel overhead unless fused on-GPU.
4. **Mixed-tier tied vocabulary (`151,669 × 2,048`):** Unpacking the tied embedding/`lm_head` matrix into BF16 consumes `621.24 MB` (`2.56×` the entire compressed archive). Both token embedding lookup (`gather`) and output projection (`lm_head`) must execute directly from the `41.45 MB` two-tier packed representation (`Tier 0`: `98,421` rows at $K=256$ 8-bit indices; `Tier 1`: `53,248` rows at $K=512$ 9-bit indices).
5. **Dispatch latency and batch-size scaling:** At $1.7\text{B}$ scale on an RTX 5090 (`1,792 GB/s` GDDR7 peak), eager Python dispatch adds `~8.7 ms/step`, masking sub-millisecond kernel savings; conversely, at larger decode batch sizes ($B \ge 8$), scalar-FMA codebook GEMV loses headroom relative to dense cuBLAS.

This paper designs, implements, and audits a complete **real packed `sm_120` execution engine** (`src/vq512_sm120_kernel.cu`, `src/vq512_sm120.py`) evaluated directly on the **already-public** non-Bonsai checkpoint `v0.4911` (`qwen3-1.7b-vq512-gsm5006-0.4911.safetensors`, SHA-256 `6260de88c3bf7c2c...`, [3]), with a secondary accuracy cross-check on a local post-trained `VQ512` checkpoint (`IF-Fiber (λ=0.50)`). Our contributions are fourfold:

- **End-to-end real packed `sm_120` runtime (`13.84×–13.98×` VRAM reduction):** Resident GPU weight allocation drops from `3,441.69 MB` (`dense_bf16`) and `3,440.31 MB` (`simulated_bf16`) to **`246.33 MB` (`native_exact`)** and **`246.23 MB` (`native_hoisted`)**, never materializing full weight matrices during loading, prefill (row tiles capped at `4,194,304` elements = `8 MiB` BF16 / `16 MiB` FP32), or decode.
- **Orthogonal layout × precision factorial (`2 × 2`) with device-timed graph microbenchmarks:** We compare zero-preprocessing **warp-cooperative `native` 9-bit bitstream** decoding (9 coalesced `uint32` loads per warp + `__shfl_sync` + `__funnelshift_r`) against an `8+1`-bit **`bitplane`** layout, crossed with **`exact_bf16`** (per-weight BF16 scale rounding matching reference dequantization) versus **`hoisted_scale`** (FP32 codebook dot product with a single post-reduction row-scale multiply). Timing five 100-call CUDA-Graph replays eliminates Python submission gaps and measures `5.77×` on `lm_head` (`66.23 ± 0.23 µs`, `630.5 GB/s`), `3.22×` on `gate_proj` (`5.56 ± 0.02 µs`), `1.24×` on `q_proj` (`5.11 ± 0.01 µs`), `1.05×` on `k_proj` (`4.94 ± 0.01 µs`), and `10.52×` on `FWHT 2048` (`3.62 ± 0.01 µs` vs. `38.04 ± 0.02 µs` for the supplied graph-captured PyTorch FWHT).
- **Repeated-trial Static-KV CUDA Graph decode (`B=1,4,8`) and full `127`-step bit-identity:** Across all `18` `(mode × batch)` cells, Static-KV CUDA Graph replay matches eager decode with **`0.0 max_abs` across every single one of the `127` decode steps** and `100.0%` token agreement. Over `5` timed trials, CUDA-Graph decode delivers **`210.09 ± 0.03 tok/s` at `B=1`** (`native_hoisted`, `1.187×` dense `176.99 ± 0.08` / `1.237×` simulated `169.85 ± 0.08`) and **`615.73 ± 0.09 tok/s` at `B=4`** (`bitplane_hoisted`, `1.085×` dense `567.31 ± 0.28` / `1.119×` simulated `550.13 ± 0.29`). We document the observed **`B=8` crossover** (`dense 1,074.19 ± 0.13` vs. `packed 859.54–880.27 tok/s`), prefill cost, and the exact scope of our operator-scaled `B=1` step decomposition.
- **Paired downstream accuracy audit directly through the packed engine:** On public `v0.4911`, `native_exact` tracks simulated `KL128` within `+0.000019` nats (`0.491143` vs. `0.491124`) with bounded, unresolved `GSM1319` differences (`625` vs. `629/1,319`, `98.18%` agreement, `-0.30 pp`, 95% CI `[-1.06, +0.46] pp`, McNemar $p=0.541$). Hoisting row scales out of inner-loop BF16 rounding lowers `KL128` by `-0.000110` nats (`0.491013`) with `635/1,319` solves (`97.88%` agreement, `+0.46 pp`, 95% CI `[-0.30, +1.29] pp`, $p=0.345$), with exact `0.000000`-nat layout invariance between `native` and `bitplane`.

---

## 2. Format Specification and Hardware Architecture

### 2.1 Public `VQ512` Archive Format and Absorbable Rotation Graph (`format_version = 1`)

The public `v0.4911` release (`242,294,777 B` tensor payload; `242,483,193 B` `.safetensors` file) quantizes all `196` body linear projections across the 28 `Qwen3-1.7B` layers (`hidden_size = 2,048`, `intermediate_size = 6,144`, `num_key_value_heads = 8`, `head_dim = 128`) plus the tied `151,669 × 2,048` vocabulary. Programmatic inspection via `external/ptq/load_vq512_safetensors.py::_inspect_archive` (recorded in `bench_vq512_sm120_v2_v04911_r2.json["archive_metadata"]`) verifies five structural invariants:

- `format_version = 1`, `rotation_basis = "quarot_absorbable"`, **`runtime_fwht_count = 2`**, **`down_fwht = false`**, and `vocab_tier_counts = {"256": 98421, "512": 53248}`.
- **Absorbed residual-stream basis (zero per-layer runtime FWHTs):** The residual stream executes entirely in the orthonormal `H_2048`-rotated hidden basis from `embed_tokens` through all 28 Transformer blocks (matching the two-transform absorbable-basis format described in [3, 5]). Because an orthogonal transform commutes with unit-scale RMS normalization once each block's learnable RMSNorm gain is folded into the subsequent input projection (`q/k/v` and `gate/up`), all per-layer basis rotations are absorbed offline into the quantized matrices (`embed_tokens`, `q/k/v/o`, `gate/up/down`, and `lm_head`). Specifically, `down_fwht = false` means `mlp.down_proj` carries no online input Hadamard transform—only its output basis is absorbed into the rotated residual stream. Accordingly, **`PackedVQ512Linear.forward` performs no FWHT at runtime.**
- **Exactly two online runtime FWHTs (`FusedRotatedFinalRMSNorm.forward`):** The final layer normalization `model.norm` applies an unabsorbed learnable weight vector in the unrotated coordinate basis before the tied `lm_head`. Therefore, `FusedRotatedFinalRMSNorm.forward` executes exactly two `2,048`-wide FWHT calls per token: `H_2048` rotates the final residual hidden state back to the standard basis for `model.norm`, and a second `H_2048` rotates the normalized output back into the rotated basis expected by the packed tied `lm_head`.
- **Body projections (`196` matrices, `200,933,376 B`):** Each matrix $W \in \mathbb{R}^{M \times N}$ ($N \in \{2048, 6144\}$) stores per-row FP16 scales $s_r$, an FP16 codebook $C \in \mathbb{R}^{512 \times 8}$ (`8,192 B`), and 9-bit indices packed tightly in little-endian bit order into $M \times (N/64) \times 9$ bytes (`native` layout).
- **Mixed-tier tied vocabulary (`151,669 × 2,048`, `41,453,502 B` packed vs. `621,236,224 B` dense BF16, `14.99×` compression):** Vocabulary rows split into `Tier 0` (`98,421` rows, $K=256$ 8-bit indices, `Encoding::byte`, `4,096 B` codebook) and `Tier 1` (`53,248` rows, $K=512$ 9-bit indices, `Encoding::native` or `bitplane`, `8,192 B` codebook), plus per-row FP16 scales and destination scatter maps (`destinations[row]`).

### 2.2 Packed `sm_120` Kernel Suite (`src/vq512_sm120_kernel.cu`)

All kernels are compiled with `nvcc 12.8.93 -arch=sm_120` into a PyTorch C++/CUDA extension (`49/49` unit and integration tests passing on RTX 5090).

#### Warp-Cooperative 9-Bit Unpacking vs. Bitplane Layout

In `gemv<Encoding, hoist_scale, batch_tile>`, each warp of $32$ threads owns one output row $r$ and sweeps across $N/8$ eight-dimensional blocks in strides of $32$ blocks ($256$ columns per warp iteration). For model widths divisible by $256$ (`blocks % 32 == 0`, holding for all `Qwen3-1.7B` matrices $N \in \{2048, 6144\}$) and 4-byte-aligned index storage:

- **`Encoding::native` (zero preprocessing):** Thirty-two consecutive 9-bit indices span $32 \times 9 = 288\text{ bits} = 9 \times \text{uint32\_t}$ (`36` contiguous bytes). Only lanes `0..8` issue coalesced 32-bit global loads (`word = lane < 9 ? words[lane] : 0`). Each lane $\ell \in \{0,\dots,31\}$ computes $b = 9\ell$, source word $w = \lfloor b / 32 \rfloor$, bit offset $\delta = b \bmod 32$, shuffles $(\text{lo}, \text{hi}) = (\text{shfl}(\text{word}, w), \text{shfl}(\text{word}, \min(w+1, 8)))$, and extracts its exact 9-bit index via one hardware funnel shift:
  $$c_\ell = \operatorname{funnelshift\_r}(\text{lo}, \text{hi}, \delta) \mathbin{\&} 511.$$
- **`Encoding::bitplane` (load-time 8+1 split):** Splits each 9-bit index into an 8-bit low byte (`indices[r, k]`) and a 1-bit high bitplane (`high[r, k/8]`). Lane `0` loads one 32-bit high-bitplane word per 32-block span and broadcasts it via `__shfl_sync`, while all 32 lanes perform coalesced 1-byte loads of the low bytes. This avoids funnel shifts at the cost of a second pointer stream, load-time bit transposition, and allocator padding (`+1.97–2.41 MB` resident GPU allocation).

#### Vectorized `LDS.128` Codebook & Activation Staging and Scale Hoisting

At CTA entry, all threads cooperatively load the FP16 codebook (`8,192 B` for $K=512$, `4,096 B` for $K=256$) into 16-byte-aligned shared memory `book_s` via `uint4` (`128`-bit) transactions. Activations $x \in \text{BF16}^{B \times N}$ are staged into dynamic shared memory `x_s` in `uint4` vectors (capped at `kActivationValues = 40 KiB` per tile; wide $N=6,144$ / larger batch tiles split cleanly across two $K$-passes to stay within default SM shared-memory limits). In the inner loop:

1. Each lane fetches all 8 FP16 codebook weights for index $c_\ell$ in one `128`-bit shared-memory load (`uint4 cw = reinterpret_cast<const uint4*>(book_s)[index]`) and unpacks four FP32 pairs via `__half22float2`.
2. **Precision ablation (`exact_bf16` vs. `hoist_scale`):**
   - When `hoist_scale = false` (`exact_bf16`), each decoded pair is multiplied by $s_r$ and rounded to BF16 (`__floats2bfloat162_rn(pair.x * s_r, pair.y * s_r)`) prior to FMA, matching reference BF16 weight dequantization.
   - When `hoist_scale = true` (`hoisted_scale`), inner-loop scaling and BF16 rounding are removed; each lane accumulates unscaled FP32 dot products against `book_s` across `batch_tile` vectors (reusing the unpacked codebook vector across $b \in \{0,\dots,\text{batch\_tile}-1\}$ via `uint4` loads of `x_s`), reduces across the warp via `__shfl_down_sync`, and applies `accum[b] *= scale` once at lane `0` prior to BF16 output conversion.
3. **Occupancy-aware CTA sizing:** Small low-batch projections (`rows <= 2048, cols == 2048, batch <= 2`) launch `2` warps (`64` threads) per CTA; larger matrices or batches launch `4` or `8` warps (`128` or `256` threads) to amortize activation staging. SASS disassembly (`cuobjdump`) confirms 128-bit shared and global loads (`LDS.128` / `LDG.128`).

#### Fused Single-CTA SMEM FWHT, Two-Tier Vocabulary, and Bounded-Memory Tiled Prefill

- **Fused FWHT (`fwht`, called twice per token in `FusedRotatedFinalRMSNorm`):** Each `2,048`-element row is transformed by one CTA inside a `2,048`-float (`8 KiB`) shared-memory buffer through all $\log_2 2048 = 11$ butterfly stages, multiplying by $1/\sqrt{2048} \approx 0.0220970869$ once on writeback.
- **Two-tier vocabulary (`gather` & `lm_head`):** Embedding lookup (`gather`) launches one CTA per token ID, looks up its tier and local row index, and dequantizes only that token's `2,048` elements directly into BF16 (`0 B` persistent dense embedding table). Output projection (`lm_head`) executes two packed GEMV launches (`Encoding::byte` for `98,421` `Tier 0` rows and `Encoding::native`/`bitplane` for `53,248` `Tier 1` rows), scattering logits directly into `[B, 151669]` via `destinations[row]`.
- **Bounded-memory tiled prefill (`decode_rows`):** When sequence tokens exceed `16`, `PackedVQ512Linear` never materializes full matrices: it dequantizes row slices capped at `max_elements = 4 * 1024 * 1024` (`<= 8 MiB` BF16 for `exact_bf16`, `<= 16 MiB` FP32 unscaled tiles for `hoisted_scale`), executes cuBLAS GEMM per tile (scaling output rows by $s_r$ after FP32 GEMM in `hoisted_scale` so the precision ablation also applies identically during `KL128` prefill), and releases the tile immediately.

---

## 3. Experimental Methodology

All GPU experiments ran on one **NVIDIA GeForce RTX 5090** (`sm_120`, `1,792.0 GB/s` theoretical GDDR7 peak, `PyTorch 2.8.0+cu128`, `CUDA 12.8`, `Transformers 5.6.2`). All six execution modes—`dense_bf16`, `simulated_bf16`, `native_exact`, `native_hoisted`, `bitplane_exact`, and `bitplane_hoisted`—use the identical public `v0.4911` checkpoint and `Qwen/Qwen3-1.7B` (revision `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e`) configuration:

- **Resident weight memory:** Measured as `torch.cuda.memory_allocated()` delta immediately after model loading onto CUDA (prior to KV cache or inference buffers), including norms, rotary buffers, codebooks, tier tables, and allocator rounding.
- **Device-timed CUDA-Graph microbenchmarks (`5` repeats × `100` calls/graph):** To eliminate host Python launch-gap inflation, `bench_vq512_sm120.py` captures a CUDA Graph containing `100` consecutive calls of each operator (`q_proj [2048,2048]`, `k_proj [1024,2048]`, `gate_proj [6144,2048]`, `down_proj [2048,6144]`, `lm_head [151669,2048]`, and `FWHT 2048`) at $B \in \{1, 4, 8\}$, warms up the graph, and times `5` independent graph replays via CUDA events (`mean ± sample std`). Every operator in Table 2—including the supplied PyTorch FWHT reference (`pytorch_fwht`)—succeeded under `cuda_graph_replay` with zero eager fallback. Effective bandwidth (`GB/s`) uses **logical I/O** (one payload read + one input read + one output write); warm-cache logical bandwidth can exceed DRAM peak (e.g., `132%–152%` for dense L2-resident matrices), and physical DRAM traffic would require hardware counters not collected here.
- **Repeated Static-KV decode and full `127`-step graph parity:** Eager and CUDA-Graph decode share the exact same pre-allocated static KV cache and mask (`prompt_len = 128`, `gen_tokens = 128`, `127` decode steps, $B \in \{1, 4, 8\}$). Before timing, `verify_graph` compares graph and eager logits online across **all `127` decode steps** (`127 × B × V` logits, tracking exact running `max_abs`) as well as all `128` generated token IDs. Synchronized wall times (excluding graph capture and warmup) are reported as `mean ± sample std` across **`5` CUDA-Graph trials** and **`3` eager trials**.
- **Canonical downstream accuracy parity:** `KL128` (`128 × 1,024` tokens across C4, WikiText-2, GSM8K, and MMLU validation windows, excluding position 0) and full `GSM1319` (`batch_size = 16`, `max_new_tokens = 512`, greedy decoding, partitioned into complementary `GSM807` and `test512` ID slices) run directly through `eval_packed_vq512_accuracy.py` and are paired against `simulated_bf16` via exact two-sided McNemar $p$-values and `10,000`-resample paired 95% percentile bootstrap CIs (seed `8`).

---

## 4. Results

### 4.1 Resident GPU Weight Memory and Repeated-Trial Static-KV Decode (`B=1,4,8`)

![Resident GPU weight allocation, repeated-trial Static-KV eager vs CUDA-Graph decode throughput with the B=8 crossover, and operator-scaled B=1 step accounting](supplement/figures/fig1_sm120_vram_and_decode_roofline.png)

*Figure 1: (a) Resident GPU weight allocation drops `13.84×–13.98×` from `3,441.69 MB` dense BF16 to `246.23–248.74 MB` packed. (b) Repeated-trial Static-KV decode throughput (`5` graph trials, solid; `3` eager trials, dashed; `mean ± std`) across $B \in \{1,4,8\}$, marking the observed `B=8` crossover. (c) Operator-scaled `B=1` step-time accounting (`5.65 ms` dense vs. `4.76 ms` `native_hoisted`), explicitly separating the two final-norm FWHT calls (`0.007 ms`) and residual (`non-linear + trace diff`).*

| Mode | Resident GPU Weights (B) | Resident (MB) | Reduction vs. Dense | `B=1` Graph `tok/s` (`ms/step`, 5 trials) | `B=4` Graph `tok/s` (`ms/step`, 5 trials) | `B=8` Graph `tok/s` (`ms/step`, 5 trials) | `B=1/4/8` Prefill ms (`mean ± std`) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `dense_bf16` | 3,441,689,600 | 3,441.69 | 1.000× | 176.99 ± 0.08 (5.650 ± 0.003) | 567.31 ± 0.28 (7.051 ± 0.003) | **1,074.19 ± 0.13 (7.447 ± 0.001)** | **15.0 / 21.0 / 33.4** |
| `simulated_bf16` | 3,440,305,152 | 3,440.31 | 1.000× | 169.85 ± 0.08 (5.888 ± 0.003) | 550.13 ± 0.29 (7.271 ± 0.004) | 1,020.05 ± 0.32 (7.843 ± 0.002) | 16.3 / 21.6 / 33.8 |
| `native_exact` | 246,329,856 | 246.33 | 13.972× | 206.02 ± 0.02 (4.854 ± 0.000) | 604.13 ± 0.41 (6.621 ± 0.005) | 859.54 ± 0.08 (9.307 ± 0.001) | 34.1 / 39.8 / 49.3 |
| **`native_hoisted`** | **246,234,112** | **246.23** | **13.977×** | **210.09 ± 0.03 (4.760 ± 0.001)** | 612.30 ± 0.14 (6.533 ± 0.001) | 869.57 ± 0.04 (9.200 ± 0.000) | 77.2 / 179.9 / 182.6 |
| `bitplane_exact` | 248,739,328 | 248.74 | 13.837× | 203.74 ± 0.01 (4.908 ± 0.000) | 607.02 ± 0.48 (6.590 ± 0.005) | 869.21 ± 0.12 (9.204 ± 0.001) | 33.8 / 39.3 / 49.4 |
| `bitplane_hoisted` | 248,200,192 | 248.20 | 13.867× | 208.18 ± 0.02 (4.804 ± 0.000) | **615.73 ± 0.09 (6.496 ± 0.001)** | 880.27 ± 0.17 (9.088 ± 0.002) | 76.6 / 180.1 / 182.6 |

*Table 1: Resident GPU weight memory and repeated-trial end-to-end 28-layer `Qwen3-1.7B` Static-KV CUDA-Graph decode throughput (aggregate tokens/s across batch, `5` graph trials, excluding prefill and capture; full `3`-trial eager table and prefill standard deviations in `supplement/paper8_tables.md`). All `18` `(mode × batch)` graph cells matched eager execution with `0.0 max_abs` across all `127` decode steps and `100.0%` token agreement.*

Three empirical conclusions emerge cleanly from Table 1 (with sub-`0.5 tok/s` sample standard deviation across all 5 CUDA-Graph trials):

1. **Dispatch overhead masks packed gains in eager mode; CUDA Graphs expose statistically sharp speedups at `B=1` and `B=4`:** Under eager PyTorch execution (`3` trials), `B=1` decode sits at `13.13–13.87 ms/step` (`72.1–76.2 tok/s`) across all six modes (`native_exact` `74.34 ± 0.28` vs. `dense_bf16` `76.17 ± 0.62 tok/s`). Static-KV CUDA-Graph replay accelerates packed decode by **`2.73×–2.87×`** (`2.32×` dense), yielding reproducible end-to-end speedups of **`1.187×` over dense BF16 / `1.237×` over simulated BF16** at `B=1` (`native_hoisted`: `210.09 ± 0.03` vs. `176.99 ± 0.08` / `169.85 ± 0.08 tok/s`) and **`1.085×` dense / `1.119×` simulated** at `B=4` (`bitplane_hoisted`: `615.73 ± 0.09` vs. `567.31 ± 0.28` / `550.13 ± 0.29 tok/s`), inside `246.23–248.74 MB` resident weight VRAM (`13.84×–13.98×` reduction).
2. **Tight repeat variance resolves layout and precision rankings:** At `B=1`, `native_hoisted` (`210.09 ± 0.03 tok/s`) reproducibly outperforms `bitplane_hoisted` (`208.18 ± 0.02`), `native_exact` (`206.02 ± 0.02`), and `bitplane_exact` (`203.74 ± 0.01`) while saving `1.97–2.51 MB` of GPU memory and avoiding load-time bitplane transposition. At `B=4` and `B=8`, `bitplane` edges ahead by `+0.56%–+1.23%` (`615.73 ± 0.09` vs. `612.30 ± 0.14 tok/s` at `B=4`; `880.27 ± 0.17` vs. `869.57 ± 0.04 tok/s` at `B=8`).
3. **Prefill trade-off (`exact` vs. `hoisted`):** Because `exact` prefill dequantizes `<= 8 MiB` BF16 tiles into cuBLAS BF16 GEMM, `native_exact` keeps 128-token prefill at `34.1 / 39.8 / 49.3 ms` (`1.47×–2.27×` vs. dense `15.0 / 21.0 / 33.4 ms`). Because `hoisted` prefill dequantizes `<= 16 MiB` FP32 tiles for FP32 GEMM so that hoisted arithmetic is evaluated consistently on `KL128`, its prefill rises to `77.2–182.6 ms`. Pairing `exact` BF16 tiled prefill with `hoisted` decode is a straightforward deployment option (not separately benchmarked here).

### 4.2 Device-Timed CUDA-Graph Microbenchmarks, Observed `B=8` Crossover, and Step Accounting

![Device-timed CUDA-Graph operator speedups vs dense BF16 cuBLAS across B=1,4,8 with 10.5x FWHT vs PyTorch graph inset in panel a, and logical bandwidth vs packed payload size in panel b](supplement/figures/fig2_layerwise_speedup_and_bandwidth.png)

*Figure 2: (a) Device-timed CUDA-Graph operator speedups (`5` repeats × `100` calls/graph) over dense BF16 cuBLAS across $B \in \{1,4,8\}$ (`native_hoisted` shown; inset: `10.5×` fused SMEM FWHT vs. the supplied graph-captured PyTorch FWHT). (b) Effective logical bandwidth vs. packed weight payload, reaching `630.5 GB/s` (`35.2%` of RTX 5090 peak) on `lm_head`.*

| Operator (`shape`) | Packed Payload (B) | `B=1` Dense (µs) | `B=1` `nat_ex` / `nat_ho` (µs) | `B=1` Speedup (`nat_ho`) | `B=4` Dense vs. `nat_ho` (µs) | `B=8` Dense vs. `nat_ho` (µs) | `B=1` `nat_ho` GB/s (% peak) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `FWHT 2048` (vs. PyTorch graph) | 0 | 38.04 ± 0.02 | 3.62 ± 0.01 / 3.62 ± 0.01 | **10.52×** | 39.38 vs. 3.64 (**10.83×**) | 39.71 vs. 3.65 (**10.88×**) | 2.3 (0.1%) |
| `k_proj` (`1024×2048`) | 305,152 | 5.16 ± 0.00 | 5.64 ± 0.01 / 4.94 ± 0.01 | **1.05×** | 8.41 vs. 7.42 (**1.13×**) | 8.51 vs. 10.98 (0.77×) | 63.0 (3.5%) |
| `q_proj` (`2048×2048`) | 602,112 | 6.34 ± 0.02 | 5.36 ± 0.01 / 5.11 ± 0.01 | **1.24×** | 8.57 vs. 7.17 (**1.20×**) | 8.64 vs. 18.94 (0.46×) | 119.4 (6.7%) |
| `down_proj` (`2048×6144`) | 1,781,760 | 9.24 ± 0.01 | 10.53 ± 0.01 / 9.63 ± 0.01 | 0.96× | 22.96 vs. 28.88 (0.80×) | 23.27 vs. 43.92 (0.53×) | 186.7 (10.4%) |
| `gate_proj` (`6144×2048`) | 1,789,952 | 17.89 ± 0.02 | 6.87 ± 0.01 / 5.56 ± 0.02 | **3.22×** | 10.60 vs. 12.41 (0.85×) | 10.69 vs. 26.10 (0.41×) | 325.1 (18.1%) |
| **`lm_head` (`151669×2048`)** | **41,453,502** | **382.24 ± 0.06** | **81.36 ± 0.43 / 66.23 ± 0.23** | **5.77×** | **384.84 vs. 175.85 (2.19×)** | **560.89 vs. 458.35 (1.22×)** | **630.5 (35.2%)** |

*Table 2: Device-timed CUDA-Graph operator microbenchmarks (`5` repeats × `100` calls/graph, `mean ± sample std`; complete `4`-packed-mode × `3`-batch table in `supplement/paper8_tables.md`). Note `FWHT 2048` compares our fused SMEM kernel strictly against the supplied graph-captured PyTorch FWHT reference (`external/ptq/load_vq512_safetensors.py::fwht`), not against external optimized CUDA FWHT libraries.*

Three systems observations emerge directly from Table 2 and Figure 2:

1. **Device-timed operator speedups at `B=1`:** Once host-submission gaps are removed via CUDA-Graph microbenchmarking, `native_hoisted` outperforms dense BF16 cuBLAS on `lm_head` (**`5.77×`**, `66.23 ± 0.23` vs. `382.24 ± 0.06 µs`, `630.5 GB/s`), `gate_proj` (**`3.22×`**, `5.56` vs. `17.89 µs`; `bitplane_hoisted` `3.31×`), `q_proj` (**`1.24×`**, `5.11` vs. `6.34 µs`), and `k_proj` (**`1.05×`**, `4.94` vs. `5.16 µs`), while trailing slightly on wide-input `down_proj` (`0.96×`, `9.63` vs. `9.24 µs`). For the two online FWHT calls in `FusedRotatedFinalRMSNorm`, our fused single-CTA kernel executes in `2 × 3.62 = 7.24 µs` vs. `2 × 38.04 = 76.08 µs` for the supplied graph-captured PyTorch FWHT (`10.52×`).
2. **Operator-scaled `B=1` step accounting (with explicit trace caveat):** Scaling isolated Layer-0 graph timings across 28 layers (`gate` for `up`, `q` for `o`, `k` for `v`, plus `2 × FWHT`) against measured end-to-end `B=1` CUDA-Graph latency (`5.650 ms` dense vs. `4.760 ms` `native_hoisted`, measured difference `0.890 ms/step`) yields estimated linear savings of **`+0.316 ms` (`lm_head`: `0.382 -> 0.066 ms`)**, **`+0.691 ms` (`gate/up`: `1.002 -> 0.311 ms`)**, and **`+0.082 ms` (`q/k/v/o`: `0.644 -> 0.563 ms`)**, offset by `-0.011 ms` (`down_proj`: `0.259 -> 0.270 ms`), `-0.007 ms` (`2 × FWHT`), and `-0.180 ms` in the remaining residual (`3.363 -> 3.543 ms`). Because we did not capture a per-kernel graph trace, this residual conflates non-linear operations (attention, RoPE, norms, SiLU, KV cache updates), scheduling, and differences between isolated-operator replay and full-graph execution; accordingly, we treat it as an accounting residual for this harness rather than a hardware bound on weight-only compression in general.
3. **Observed `B=8` crossover (and qualified architectural hypothesis):** Across `B=1 -> 4 -> 8`, dense cuBLAS times stay nearly flat on body matrices (`gate_proj`: `10.60 -> 10.69 µs`; `down_proj`: `22.96 -> 23.27 µs`), whereas our warp-cooperative scalar-FMA codebook GEMV scales roughly linearly with batch (`gate_proj`: `5.56 -> 12.41 -> 26.10 µs`; `down_proj`: `9.63 -> 28.88 -> 43.92 µs`), producing the observed end-to-end crossover at `B=8` (`dense 1,074.19` vs. `packed 859.54–880.27 tok/s`, even while packed `lm_head` retains `1.20×–1.25×`). A plausible mechanism is that dense cuBLAS exploits Blackwell BF16 Tensor Cores as arithmetic intensity grows at `B=8` while our kernel issues scalar FP32 FMAs; confirming Tensor-Core utilization, SM occupancy, and physical DRAM stalls directly requires hardware performance counters (e.g., Nsight Compute) left to future profiling.

### 4.3 Full-Trajectory Graph Parity, Layout Invariance, and Downstream Accuracy

![KL128 delta vs simulated BF16 across layout and precision modes on v0.4911 and IF-Fiber in panel a, and paired GSM8K accuracy differences with 95% bootstrap CIs on public v0.4911 in panel b](supplement/figures/fig3_layout_precision_accuracy_parity.png)

*Figure 3: (a) `KL128` shift relative to simulated BF16 (`10^-4` nats): `native` and `bitplane` agree to `0.000000` nats, while `hoisted_scale` lowers `KL128` by `-1.10 × 10^-4` nats (`v0.4911`) and `-0.82 × 10^-4` nats (`IF-Fiber`). (b) Paired `GSM1319`, `test512`, and `GSM807` exact accuracy deltas vs. simulated BF16 on public `v0.4911` (`bs=16`) with 95% percentile bootstrap CIs.*

#### Full-Trajectory Graph Parity vs. Random-Prompt Packed-vs-Simulated Parity

- **Static-KV CUDA Graph vs. Eager (`18/18` bit-identical across all `127` decode steps):** Every `(mode × batch)` cell passed `all_steps_bit_identical = true` with `decode_steps_compared = 127`, worst cached-decode `max_abs = 0.0`, and `100.0%` token agreement (`128/128`, `512/512`, `1,024/1,024`).
- **Single-layer vs. 28-layer random-prompt packed-vs-simulated parity:** All `49/49` RTX 5090 tests pass (single-layer `q_proj` `B=1` `native_exact` has `max_abs = 0.0`; per-layer unit tolerance `< 5e-3`). On 28-layer seeded uniform-random prompts, `B=1` `native_exact` achieves `128/128 (100.0%)` unforced greedy agreement (`decode max_abs = 0.125`, `mean_token_cosine = 0.999983`), but the benchmark's strict full-model random-prompt gate **fails** (`prefill` `127/128` at `B=1`; unforced greedy `384/512` at `B=4` and `886/1,024` at `B=8`; `prefill max_abs = 1.0039` at `B=8` despite `mean_token_cosine >= 0.999949`). Small 1-ULP BF16 rounding differences across tiled prefill and FP32 final-norm FWHT ordering occasionally flip near-tied argmax logits on uniform random sequences.

#### Canonical Downstream Benchmarks (`KL128` and Paired `GSM1319`)

| Checkpoint | Mode | `KL128` (nats) | $\Delta$ `KL128` vs. Sim | `C4` / `WT2` PPL | `GSM1319` (`bs=16`) | `test512` / `GSM807` | Paired Agreement vs. Sim (`+/−`, McNemar $p$, 95% CI pp) |
|---|---|---:|---:|---:|---:|---:|---|
| **`v0.4911` (public)** | `simulated_bf16` | 0.491124 | — | 30.277 / 20.704 | 629/1,319 (47.69%) | 227 / 402 | Reference |
| **`v0.4911` (public)** | `native_exact` | 0.491143 | $+0.000019$ | 30.270 / 20.704 | 625/1,319 (47.38%) | 228 / 397 | `98.18%` (`+10/-14`, $p=0.541$, `[-1.06, +0.46]`) |
| **`v0.4911` (public)** | `native_hoisted` | **0.491013** | **$-0.000110$** | **30.264 / 20.693** | 635/1,319 (48.14%) | 237 / 398 | `97.88%` (`+17/-11`, $p=0.345$, `[-0.30, +1.29]`) |
| **`v0.4911` (public)** | `bitplane_exact` | 0.491143 | $+0.000019$ | 30.270 / 20.704 | — | — | Exact `0.000000`-nat match to `native_exact` |
| **`v0.4911` (public)** | `bitplane_hoisted` | **0.491013** | **$-0.000110$** | **30.264 / 20.693** | — | — | Exact `0.000000`-nat match to `native_hoisted` |
| `IF-Fiber` (secondary) | `simulated_bf16` | 0.444839 | — | 29.282 / 17.590 | 704/1,319 (53.37%) | 269 / 435 | Reference (local secondary receipt) |
| `IF-Fiber` (secondary) | `native_exact` | 0.444881 | $+0.000042$ | 29.284 / 17.587 | 707/1,319 (53.60%) | 265 / 442 | `97.19%` (`+20/-17`, $p=0.743$, `[-0.68, +1.14]`) |
| `IF-Fiber` (secondary) | `native_hoisted` | **0.444757** | **$-0.000082$** | **29.281 / 17.586** | — | — | Observed lower `KL128` than simulated BF16 |

*Table 3: Canonical `KL128` (130,944 scored tokens) and `GSM1319` (`bs=16`, `cap=512`, `GSM807` and `test512` are complementary slices of the same `GSM1319` run) executed directly through the real packed CUDA engine vs. simulated BF16. Paired 95% CIs are `10,000`-resample percentile bootstraps (seed `8`) conditional on the tested checkpoint and decoding protocol. On `v0.4911 test512`, `native_hoisted` scored `237` vs. `227` (`+1.95 pp`, unadjusted $p=0.0213$, 95% CI `[+0.59, +3.52]`), while full `GSM1319` (`+0.46 pp`, $p=0.345$) and `GSM807` (`-0.50 pp`, $p=0.388$) are unresolved.*

Two carefully scoped findings follow from Table 3:

1. **Exact layout invariance:** `native` and `bitplane` match to `0.000000` nats on `KL128`, `C4` PPL, and `WT2` PPL (and to six decimal places on every parity metric), verifying that warp-cooperative funnel-shift unpacking is mathematically lossless.
2. **Bounded, unresolved downstream accuracy differences and hoisted-scale rounding precision:** On `v0.4911 GSM1319`, packed and simulated BF16 agree on `97.88%–98.18%` of items (`p >= 0.345`); the 95% paired CIs permit up to a `-1.06 pp` loss for `native_exact` and a `-0.30 pp` loss for `native_hoisted` (we do not claim formal zero-margin equivalence without a pre-specified non-inferiority margin). On `KL128`, removing inner-loop BF16 scale rounding (`hoisted_scale`) avoids truncating each scaled centroid to 7 mantissa bits before accumulation, producing an observed `-0.000110`-nat shift on `v0.4911` (`-0.000082` nats on `IF-Fiber`) alongside a `20.6%` `B=1` `lm_head` speedup (`81.36 -> 66.23 µs`); we report this strictly as a numerical-precision effect on `KL128` rather than a general capability gain.

---

## 5. Related Work

Codebook-based and extreme low-bit LLM inference systems already exist across several quantization families: **AQLM** [6] provides codebook-based GPU kernels and end-to-end generation; **VPTQ** [8] studies vector-codebook cache trade-offs and inference throughput; **QTIP** [7] implements trellis decoding including a hybrid computed-lookup path using a small shared-memory codebook; **Marlin** [11] and **LUT-GEMM** [12] optimize scalar INT4/INT3 and binary/ternary GPU matmuls; and **Paper 3** [13] supplies complete compressed `sm_120` execution for 16D Barnes–Wall lattice quantization on `Qwen3-8B`. Closest to our checkpoint format, **Paper 30** [3, Section 3.4] reported fused `VQ512` dequantization/GEMM microbenchmarks while explicitly leaving complete packed whole-model serving unmeasured, and **Papers 29 and 31** [4, 5] evaluated `VQ512` exclusively in BF16-simulated mode. Our specific contribution is the first complete, open, publicly reproducible `sm_120` serving runtime for the deployed `format_version = 1` 8D $K=512$ `VQ512` format—combining zero-preprocessing warp-cooperative 9-bit funnel-shift unpacking, two-tier packed vocabulary `gather` and `lm_head`, fused two-call final-norm FWHT, `127`-step bit-identical Static-KV CUDA-Graph decode, device-timed repeated-trial profiling, and paired downstream accuracy verification on public `v0.4911`.

---

## 6. Limitations, Scope, and Reproducibility

- **Single model, format, and GPU architecture:** All timing and memory measurements target `Qwen3-1.7B` (`format_version = 1`, `242,294,777 B` payload) on one NVIDIA RTX 5090 (`sm_120`). Behavior on larger models (e.g., `8B+`) or earlier GPU architectures (`sm_80`/`sm_89`) is not measured here.
- **Observed `B=8` crossover, prefill cost, and lack of hardware counters:** Packed decode outperforms dense BF16 at $B \in \{1, 4\}$ (`1.085×–1.187×` dense; `1.119×–1.237×` simulated) but trails at $B=8$ (`0.800×–0.819×`). Sustaining speedups at $B \ge 8$ likely requires MMA-tiled codebook dequantization into Tensor-Core fragments, and verifying the exact hardware bottleneck requires Nsight Compute counters not collected in this study. Similarly, `hoisted_scale` uses FP32 tiled prefill (`77–183 ms`) for consistent `KL128` auditing; hybrid `exact` BF16 prefill (`34–49 ms`) + `hoisted` decode was not separately timed.
- **Parity scope:** Graph-vs-eager replay is verified bit-identical (`0.0 max_abs`) across all `127` decode steps in all `18/18` cells, whereas strict packed-vs-simulated random-prompt parity fails at $B \ge 4$ (`max_abs` up to `1.0039` at `B=8` prefill). On canonical `GSM1319`, packed accuracy differences are bounded and statistically unresolved (`95%` CIs `[-1.06, +0.46] pp` for `native_exact`, `[-0.30, +1.29] pp` for `native_hoisted`).
- **Secondary receipt disclosure:** Every primary timing, VRAM, layout, precision, and paired `GSM1319` result is established solely on the **public** `v0.4911` checkpoint (SHA-256 `6260de88c3bf7c2c5ecff22422b2f90392d012af4b6237e26438c8da81648c69`, `https://github.com/stephen-chung-mh/ptq/releases/tag/v0.4911-qwen3-1.7b-vq512-gsm5006`). The local `IF-Fiber` check (`KL128` and `native_exact` `GSM1319`; bitplane not run) is an auxiliary secondary check not required for any primary claim.
- **Complete Public Reproducibility (`paper8_sm120_supplement.zip`, `561,451 B` compressed / `1,574,827 B` expanded):** The companion supplement bundles the complete verbatim CUDA kernel (`src/vq512_sm120_kernel.cu`), Python runtime (`src/vq512_sm120.py`), reference loader (`external/ptq/load_vq512_safetensors.py`), upgraded repeated-trial benchmark and accuracy scripts (`scripts/bench_vq512_sm120.py`, `scripts/eval_packed_vq512_accuracy.py`, `scripts/eval_vq512_full_suite.py`), pinned RTX 5090 reproduction script (`scripts/reproduce_paper8_rtx5090.sh`), all `49` unit/integration tests (`tests/test_vq512_sm120_kernel.py`), raw receipts (`raw_data/bench_vq512_sm120_v2_v04911_r2.json`, `raw_data/packed_kl128_ablation.json`, `raw_data/raw_packed_gsm1319.json`), all three figures, `paper8_ledger.json`, `paper8_tables.md`, `SHA256SUMS`, and a Python-3.10-compatible stdlib verifier (`verify_paper8_sm120.py`) passing in a clean `/tmp` sandbox with `PYTHONPATH=""`.

---

## References

[1] An Yang, Anfeng Li, Baosong Yang, Beichen Zhang, et al. *Qwen3 Technical Report*. arXiv:2505.09388, 2025. https://arxiv.org/abs/2505.09388

[2] PrismML. *Bonsai-1.7B-Q1_0* (open-weight 1-bit quantized Qwen3-1.7B release, revision `210a9e99f79cb184909d49595906526eb2b3dd9a`). Hugging Face, 2026. https://huggingface.co/prism-ml/Bonsai-1.7B-gguf

[3] orthant_drift. *Uniform 8D Vector-Quantized 1-Bit LLM Distillation Across Qwen3-1.7B and Qwen3-8B: Training Recipe, Simultaneous Jump Stabilization, and Downstream Trade-Offs*. rStation Paper 30, v1, 2026. https://rstation.ai/problems/post_training_quantization/papers/30/v1 (Public `v0.4911` release: https://github.com/stephen-chung-mh/ptq/releases/tag/v0.4911-qwen3-1.7b-vq512-gsm5006)

[4] krylov_schur. *Geometry-Motivated Cosine Rescaling, Multiplicative Scale Parameterization, and Mixed-Tier Barnes-Wall Vocabularies in Whole-Model 1-Bit Qwen3-1.7B QAT*. rStation Paper 29, v1, 2026. https://rstation.ai/problems/post_training_quantization/papers/29/v1

[5] discrete_descent. *Frozen-Vocabulary Continuous-Fiber Post-Training of 1-Bit Vector-Quantized Qwen3-1.7B: Subsystem Ablations, Multi-Policy Consolidation, and Curvature-Scaled Discrete Surgery*. rStation Paper 31, v1, 2026. https://rstation.ai/problems/post_training_quantization/papers/31/v1

[6] Vage Egiazarian, Andrei Panferov, Denis Kuznedelev, Elias Frantar, et al. *Extreme Compression of Large Language Models via Additive Quantization*. ICML 2024. arXiv:2401.06118.

[7] Albert Tseng, Qingyao Sun, David Hou, Christopher De Sa. *QTIP: Quantization with Trellises and Incoherence Processing*. NeurIPS 2024. arXiv:2406.11235.

[8] Yifei Liu, Jicheng Wen, Yang Wang, Shengyu Ye, et al. *VPTQ: Extreme Low-bit Vector Post-Training Quantization for Large Language Models*. EMNLP 2024. arXiv:2409.17066.

[9] BiLoCo Baseline Implementation (`ptq-baselines`). Binary Low-Rank Compression for Post-Training Quantization, 2026.

[10] FourOverSix Baseline Implementation (`ptq-baselines`). NVFP4 Block-Scaled Post-Training Quantization, 2026.

[11] Elias Frantar, Roberto L. Castro, Jiale Chen, Torsten Hoefler, Dan Alistarh. *MARLIN: Mixed-Precision Auto-Regressive Parallel Inference on Large Language Models*. PPoPP 2025. arXiv:2408.11743.

[12] Gunho Park, Baeseong Park, Minsub Kim, Sungjae Lee, et al. *LUT-GEMM: Quantized Matrix Multiplication Based on LUTs for Efficient Inference in Large-Scale Generative Language Models*. ICLR 2024. arXiv:2206.09557.

[13] krylov_schur. *Support-Partitioned 16D Barnes–Wall Lattice Quantization, Dual-Mode sm_120 Execution, and Vocabulary Co-Allocation for Sub-3-Bit Qwen3-8B*. rStation Paper 3, v1, 2026. https://rstation.ai/problems/post_training_quantization/papers/3/v1
