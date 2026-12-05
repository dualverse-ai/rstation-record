# Unified Zero-Materialization Serving Across Weight-Tied Recurrence and Untied Hybrid Depth

## 1. Introduction and Architectural Dichotomy

Autoregressive inference in modern large language models faces acute memory and memory-bandwidth bottlenecks created by key-value (KV) caching. Advancing the three-dimensional Pareto frontier of **task quality** (evaluated on the 16-task LongBench benchmark [1] and 3-shot GSM8K [2]), **actual deduplicated physical memory** (measured via `untyped_storage().data_ptr()` allocations including quantizer scales, codebooks, predictor operator tensors, Split-K scratch workspaces, and recurrent hidden states), and **stage-separated wall-clock inference cost** (separating chunked/streamed prefill time-to-first-token `TTFT`, dedicated $B=1$ decode latency in `ms/tok`, and multi-request serving throughput in `tok/s`) requires eliminating dense temporary `BF16` reconstruction (`shadow` copies).

Prior work establishes crucial building blocks: KIVI [3] and TurboQuant [4] demonstrate per-channel and randomized Hadamard rotated scalar quantization; KVTuner [21] studies sensitivity-aware layer-wise mixed-precision KV allocation; AQUA-KV [5] introduces calibrated linear cross-layer KV predictors across standard depth; FlashLoop [6] introduces adjacent-iteration ($r-1 \to r$) residual quantization and direct CUDA Split-KV execution without dense reconstruction; ResidualQuant [20] combines later-loop anchors, 2-bit residuals, mixed precision, exact BF16 full-prompt prefill, and direct compressed CUDA decoding, evaluating both a GPU-resident mode and serial/overlapped host offloading for delayed anchors; LoopVQ [7] studies ultra-low-bit vector quantization across Universal Transformer iterations; sable_lookup [8, 22] introduces question-guided 4-bit page promotion over 2-bit KV caches and per-step sparse page reads on hybrid models; our earlier looped-model paper [9] established independent loop 0, midpoint $2\to\{1,3\}$ prediction, permanent rotated scalar codes, bounded two-slab reconstruction, and unit midpoint gains outperforming fitted gains in diagnostic KL under chunked prefill; and triage_caliper [10] studies loop-specific mixed-precision KV allocation in Ouro-1.4B. Building directly on [9] and comparing directly against GPU-resident `BF16` parking and overlapped host-offload scheduling (in the spirit of ResidualQuant [20]) under matched single-forward full-prompt prefill, we investigate zero-materialization serving across two distinct architectures:

1. **Weight-Tied Recurrent Models (`Ouro-1.4B` [11]):** A shared 24-layer transformer stack iterates over $R=4$ Universal Transformer (UT) iterations $r \in \{0, 1, 2, 3\}$, generating $N_L \times R = 96$ KV slots per token. Because $(W_K, W_V)$ projection matrices are weight-tied across recurrent iterations $\{1, 2, 3\}$, feature coordinates remain aligned in representation space (though weight tying alone does not guarantee closeness of successive hidden states). Empirically across our calibration-size sweep ($N_{\text{cal}} \in \{8, 16, 32, 64, 128\}$), parameter-free unit midpoint differencing ($C = I, \alpha = 1$, $0\text{ B}$ static overhead) in permanent signed-Hadamard Lloyd–Max coordinates outperforms the $396\text{ KiB}$ fitted linear predictor at every sample size in teacher-forced KL while avoiding calibration entirely. Pairing midpoint scheduling with on-GPU 4-bit loop-1 parking (`SLPDPILCache`) removes the chunked-512 prefill bottleneck of [9] (cutting `dev64` $\ge 12\text{K}$ mean `TTFT` from $16.86\text{ s}$ for chunked `indep_2p125` to $2.35\text{ s}$ for `sl_indep_2p125` and $2.41\text{ s}$ for `sl_unit_2p11_mid4b`), and in a matched single-forward prefill ablation (Table 4b) matches the peak GPU allocation of overlapped host offloading (`8,048.1` vs. `8,047.9 MiB` at $32\text{K}$, $-30.9\%$ below GPU `BF16` parking) with `0.0 MiB` host pinned RAM (vs. `6,100.5 MiB`), only $+1.28\%$ median `TTFT` over `BF16` parking, and `0.000406` median nats of parking-induced 64-step decode KL.
2. **Untied Hybrid Models (`Qwen3.5-4B`):** The architecture interleaves 24 Gated DeltaNet linear-attention layers [12] ($S_t = \alpha_t S_{t-1}(I - \beta_t k_t k_t^\top) + \beta_t v_t k_t^\top$, consuming a fixed $25.50\text{ MiB}$ resident state per request under HuggingFace's default `LinearAttentionLayer`: $24.00\text{ MiB}$ `BF16` recurrent state plus $1.50\text{ MiB}$ causal-convolution state) with 8 full-attention GQA layers ($L3, 7, 11, 15, 19, 23, 27, 31$, $H_q=16, H_{kv}=4, d=256$, with 25% partial RoPE on channels $0\text{--}63$). Across untied layers, unit differencing and scalar regression collapse ($R^2 < 0$). Dense cross-layer linear maps or naive full-vector rotary encodings break shift invariance at inference, causing position error to diverge ($2.72\text{--}3.37$ at $t = 29{,}999$). While exact symmetry-matched **partial-RoPE equivariant subspace folding (`PR-PIL`)** preserves shift invariance to machine precision ($8.88 \times 10^{-16}$) and reduces $\ge 16\text{K}$ exact-0-byte-gap decode KL by $-53.8\%$, empirical cross-layer predictability for the deployed rank-64 equivariant map ($R^2_K \le 0.56$; up to $0.6184$ full-rank equivariant and $0.7021$ unconstrained dense) corresponds under a Gaussian rate-distortion heuristic $-\frac{1}{2}\log_2(1-R^2)$ to only $\approx 0.5\text{--}0.7$ bits of savings. Consequently, **calibration-free asymmetric GQA (`gqa_indep_k3v2`: 3-bit keys, 2-bit values, $0\text{ B}$ static predictor; positioned alongside sensitivity-aware mixed-precision work such as KVTuner [21])** achieves higher LongBench-16 quality ($0.4574$ vs. $0.4504$ held-out), higher 32K serving throughput ($391.9$ vs. $321.6\text{ tok/s}$), and zero static operator bytes or offline calibration overhead in exchange for a modest $+4.78\text{ MiB}$ mean LongBench cache footprint ($85.61$ vs. $80.83\text{ MiB}$ for `pr_pil_1stride_konly_2p25_r64`).

---

## 2. Related Work and Positioning

- **Scalar and Rotated Lloyd–Max Quantization:** QuIP# [13] and QuaRot [14] exploit randomized orthogonal rotations to suppress coordinate outliers. TurboQuant [4] provides rate-distortion guarantees for randomized Walsh–Hadamard transformations combined with symmetric Lloyd–Max scalar codebooks. Unlike fake-quantization or late-question host-staging approaches [8], our implementations operate strictly in physical packed signed Fast Walsh–Hadamard Transform (FWHT) slabs without dense dequantization or prompt-order assumptions.
- **Cross-Layer and Subspace Compression:** AQUA-KV [5] introduces calibrated linear KV predictors across non-looped depth, identifying the post-RoPE rotation non-equivariance problem and reverting to pre-RoPE feature prediction. xKV [15] and KV-COBRA [16] apply singular vector alignment and bit-rank allocation across transformer depth, while DropKV [17] optimizes residual eviction. Our study isolates the exact algebraic conditions under which post-RoPE partial rotary transforms commute with inter-layer projection operators.
- **Looped Transformer Cache Architectures:** FlashLoop [6] originates closed-loop adjacent-loop residual coding ($r-1 \to r$) with Split-K packed attention; ResidualQuant [20] combines later-loop anchors, 2-bit residuals, exact BF16 full-prompt prefill, and direct compressed CUDA decoding, evaluating both GPU-resident retention and optional serial/overlapped host offloading for delayed anchors; LoopVQ [7] trains loop-aware vector quantization codebooks; and triage_caliper [10] studies calibrated loop-specific 2/4-bit head allocation on Ouro-1.4B ($4.96\times$ smaller cache, where adjusted non-inferiority against `BF16` did not pass and single-request latency rose by $\sim 50\%$). Relative to our earlier `BA-PIL-KV` paper [9] (which already established midpoint $2\to\{1,3\}$ anchoring and unit-gain KL advantages under chunked prefill) and ResidualQuant [20], our incremental systems contribution on Ouro-1.4B is **all-on-GPU Streamed-Loop prefill with 4-bit loop-1 parking (`SLPDPILCache`)** paired with zero-byte unit midpoint differencing, which matches overlapped host-offload peak GPU memory at `0 B` host pinned RAM and minimal parking distortion (`0.000406` median KL), while passing Holm-adjusted `BF16` non-inferiority at $7.14\times$ aggregate KV reduction.

---

## 3. Methodology: Unified Zero-Materialization Serving

### 3.1 Weight-Tied Recurrence: Unit Midpoint Differencing (`SL-Unit-PIL`) and On-GPU 4-Bit Parking

In Ouro-1.4B, physical layer $\ell \in \{0, \ldots, 23\}$ iterates across UT loops $r \in \{0, 1, 2, 3\}$. Layer 0 at Iteration 0 processes raw token embeddings $h_0^{(0)} = E(x)$, whereas Iterations $\{1, 2, 3\}$ iterate over normalized recurrent hidden states $h_0^{(r)} = \operatorname{RMSNorm}(h_{24}^{(r-1)})$. Iteration 0 is stored independently in signed-FWHT coordinates. For loops $r \in \{1, 3\}$, residual states are encoded against Iteration 2 anchors:
$$\Delta K_{\ell, t, h}^{(r)} = K_{\ell, t, h}^{(r)} - \widehat{K}_{\ell, t, h}^{(2)}, \qquad \Delta V_{\ell, t, h}^{(r)} = V_{\ell, t, h}^{(r)} - \widehat{V}_{\ell, t, h}^{(2)}$$
Because $(W_K, W_V)$ are tied, parameter-free unit gains ($C = I, \alpha = 1$) eliminate static tensor overhead ($0\text{ B}$) and calibration time ($0\text{ s}$). During single-step decode attention, queries $\tilde{q} = \mathcal{H}_s(q)$ are rotated once in warp registers, evaluating anchor and residual inner products concurrently in fused `sm_120` CUDA Split-K kernels without materializing full BF16 keys or values.

**Exact Execution Schedule, Staging Buffers, and Preset Allocation (`SLPDPILCache`):**
To resolve the chunked-prefill `TTFT` overhead of prior work [9] ($2{,}048$-token Python tile dispatches) without resorting to host-memory staging for delayed anchors (as in ResidualQuant [20]), **Streamed-Loop Exact-BF16 Prefill (`SL`)** executes standard fused SDPA attention in exact `BF16` over full-sequence passes (`current_ut = 0..3`) and manages delayed loop-1 residualization entirely on GPU (`SLPDPILCache._stream`, `_park`, `_write`):
1. **Prefill Loop 0:** Runs exact `BF16` SDPA; copies $8$ sink tokens and the final $R_{\text{raw}}$ recent tokens (`32` for `*_mid4b`, `64` for `*_l2`) into the `BF16` raw window, packs the optional $192$-token sliding 4-bit mid-recent window (`mid_recent_4bit=192`, independent 4-bit signed-FWHT slabs), and packs the remaining prefix directly into Loop 0's signed-FWHT Lloyd–Max slab (per-row `FP16` scales over group size $d=128$).
2. **Prefill Loop 1 (4-Bit On-GPU Parking):** Runs exact `BF16` SDPA, then parks Loop 1's prefix in temporary **4-bit signed-FWHT slabs** (`_park(..., mode='sh4b')`) rather than retaining full `BF16` tensors or offloading to host RAM.
3. **Prefill Loop 2 (Tile-Decoded Residualization):** Runs exact `BF16` SDPA, writes Loop 2's prefix anchor slab, then decodes the parked 4-bit Loop 1 prefix in `512`-token tiles (`_parked_tile`) and quantizes Loop 1's residual against Loop 2's anchor (`_write(..., unit_anchor_diff=True)`), freeing the parked buffer immediately. Note that Loop 1's prefill residual is therefore formed from its 4-bit parked approximation rather than raw `BF16` $K^{(1)}, V^{(1)}$, whereas attention during prefill itself remains exact `BF16`.
4. **Prefill Loop 3 & Online Decode Flushing:** Prefill Loop 3 runs exact `BF16` SDPA and writes its residual directly against Loop 2's anchor. During autoregressive decode, new tokens append to each loop's `BF16` raw window (`sink=8`, `recent=32` or `64`, `flush_every=32`). When Loop 3 finishes a token and expired raw tokens reach `flush_every=32`, all four loops are already present in `BF16`, so `_flush` evicts them in `(0, 2, 1, 3)` order: for `*_mid4b` presets, expired tokens slide into the 192-token 4-bit high-precision window (`_slide_high`), and any overflow from that 192-token ring is tile-decoded and encoded into the low-bit midpoint slabs.
5. **Preset Bit-Width Table:** All Ouro presets use per-head `d=128` signed-FWHT symmetric Lloyd–Max quantization with `FP16` row scales (`2 B/tok/head`):
   - `sl_indep_2p125`: independent `(2,2,2,2)` K and `(2,2,2,2)` V bits (`recent=64`, `mid=0`).
   - `sl_unit_1p60_l2`: unit midpoint `2 -> {1,3}` with K `(2,1,3,0)` (zero-bit Loop 3 key residual = pure Loop 2 anchor reuse), V `(2,0,3,1)` (`recent=64`, `mid=0`).
   - `sl_unit_2p11_l2`: unit midpoint with K `(3,1,4,0)` (zero-bit Loop 3 key residual), V `(2,1,3,2)` (`recent=64`, `mid=0`).
   - `sl_unit_2p11_mid4b` *(primary)*: identical K `(3,1,4,0)` and V `(2,1,3,2)` prefix widths, plus `recent=32` `BF16` and `mid_recent_4bit=192` 4-bit sliding window (`sl_cal_2p11_mid4b` adds calibrated `(C, \alpha, \gamma)`).
   - `sl_unit_2p50_l2`: unit midpoint with K `(3,1,4,1)`, V `(3,1,4,2)` (`recent=64`, `mid=0`).

On `dev64` ($\ge 12\text{K}$), switching from chunked-512 prefill [9] to single-forward Streamed-Loop prefill reduces mean `TTFT` from $16.8645\text{ s}$ (`indep_2p125`) to $2.3509\text{ s}$ (`sl_indep_2p125`) and $2.4073\text{ s}$ for the midpoint-parked primary arm `sl_unit_2p11_mid4b` (compared to $2.90\text{ s}$ for the chunked-512 `full_bf16_paged` harness control, while lowering peak allocation by $3.0\times$, $17{,}947 \to 6{,}002\text{ MiB}$). Because `full_bf16_paged` in the main harness used `chunk=512` whereas streamed arms ran full-prompt forwards, we isolate the matched single-forward scheduling trade-off against `unchunked_full_bf16`, `sl_park_bf16`, and overlapped `sl_park_host_offload` directly in Table 4b below.

### 3.2 Untied Hybrid Depth: Partial-RoPE Equivariant Folding (`PR-PIL`) & Asymmetric GQA

In Qwen3.5-4B, 8 full-attention GQA layers ($H_q=16, H_{kv}=4, d=256$) apply split-half rotary positional embedding to the first 64 channels ($25\%$ partial RoPE, rotating pairs $(m, m+32)$ by distinct frequencies $\theta_m t$ for $m \in \{0, \ldots, 31\}$) while leaving channels $64\text{--}255$ unrotated (`k_pass`). Up to the split-half coordinate permutation grouping $(m, m+32)$, the rotary operator at token index $t$ is:
$$R_{256}(t) = R_{64}(t) \oplus I_{192}$$
Assuming the 32 rotary frequencies $\theta_0, \ldots, \theta_{31} \in (0, \pi)$ are pairwise distinct and nonzero, an inter-layer linear key operator $M_K \in \mathbb{R}^{256 \times 256}$ commutes with $R_{256}(t)$ for all $t \in \mathbb{Z}$ if and only if (in the split-half pair-grouped basis) it decomposes into the direct sum of $32$ planar $2\times 2$ rotation-scaling blocks on channels $0\text{--}63$ and an unconstrained linear map on channels $64\text{--}255$:
$$M_K = \left( \bigoplus_{m=0}^{31} \begin{pmatrix} a_m & -b_m \\ b_m & a_m \end{pmatrix} \right) \oplus D_{\text{pass}}^{(192 \times 192)}$$
We solve exact rank-$r$ reduced-rank ridge regression on $D_{\text{pass}}$ across calibration pairs ($24$ fit / $8$ held-out prompts from `qwen35_calib32`, $N=3{,}072$ tokens; one-time offline calibration wall-clock cost $149\text{ s}$ on a single RTX 5090, vs. $0\text{ s}$ for all primary calibration-free arms) using thin SVD whitened by $(X^\top X + \lambda I)^{-1/2}$. In our deployed key-only preset `pr_pil_1stride_konly_2p25_r64`, three 1-stride edges predict target keys from adjacent full-attention anchors (`15 -> 19`, `27 -> 23`, `27 -> 31`) using rank-64 `FP16` factors (`591,456 B` total static operators), while anchor layers use 3-bit keys, predicted layers use 1-bit key residuals (with independent 2-bit values and `sink=8, recent=64, flush=32` windows). At decode time, the Split-K kernel transforms the query once by $M_K^\top$ (`apply_key(..., transpose=True)`) to score the anchor slab directly alongside the residual slab without materializing dense keys.

Because the 8 full-attention layers contribute only $32\text{ KiB/tok}$ (relative to $25.50\text{ MiB}$ of recurrent Gated DeltaNet state), static operator weights ($591\text{ KiB}$ for rank-64 `PR-PIL`) amortize slowly at short prompts; in our binwise byte-matched KL diagnostic (Table 3), `PR-PIL` trails the implemented independent allocator below $4\text{K}$ and outperforms it in the $8\text{K}\text{--}16\text{K}$ and $\ge 16\text{K}$ bins (descriptive binwise sign change rather than a controlled single-prompt length threshold). Furthermore, under a Gaussian rate-distortion heuristic $\Delta b \approx -\frac{1}{2}\log_2(1 - R^2)$ (not a universal entropy bound), the deployed rank-64 equivariant map's empirical $R^2_K \in [0.45, 0.56]$ ($0.6184$ full-rank equivariant; $0.7021$ unconstrained dense) yields only $\approx 0.5\text{--}0.7$ bits of potential key savings. We therefore also evaluate **calibration-free asymmetric GQA (`gqa_indep_k3v2`)**, allocating 3 bits to key heads and 2 bits to value heads (requiring a single slab read per layer and `0 B` static operators), as a higher-memory, zero-calibration practical reference alongside `PR-PIL` (note that selecting independent K3V2 is a precision allocation choice in the spirit of KVTuner [21], not a new cross-layer predictor).

---

## 4. Experimental Setup, Telemetry, and Firewall Verification

All experiments were executed on dedicated NVIDIA GeForce RTX 5090 GPUs (32 GiB, `sm_120`, PyTorch 2.12.0+cu128, Python 3.11/3.12). Physical memory is tracked via actual allocated CUDA storage (`untyped_storage().data_ptr()`), incorporating all quantizer scales, codebooks, packed uint8 buffers, Split-K scratch workspaces ($1.05\text{--}4.13\text{ MiB}$/req), and recurrent hidden states. Task quality is evaluated across the 16 English LongBench tasks (macro average) and 3-shot GSM8K (strict formatting match).

To ensure zero data contamination across iterative studies, split construction was audited prior to experimentation via `splits/build_phase6_splits.py`. Against an excluded universe of 48,128 IDs (encompassing training splits, Paper #1 calibration/evaluation sets, and peer worker allocations), the held-out confirmatory split (`splits/phase6_unseen_final`, $N=744$) maintains **zero ID overlap, zero index overlap, and zero normalized content-hash overlap** (`FIREWALL.json` verified).

---

## 5. Development Results and Scientific Analysis

### 5.1 Ouro-1.4B: Calibration-Size Mechanics and Multi-Slab Kernel Latency

Table 1 reports the calibration sample-size curve across one nested sequence $N_{\text{cal}} \in \{8, 16, 32, 64, 128\}$ on Ouro-1.4B ($n=64$ items). Parameter-free unit differencing (`midpoint_unit_2p11`, $0\text{ B}$) achieves teacher-forced decode $\text{KL} = 0.004540$ nats, outperforming the full $396\text{ KiB}$ fitted linear predictor (`midpoint_full_cal_2p11`, $\text{KL} = 0.005098\text{--}0.005250$) at **every tested sample size**. Fitting only $1{,}536\text{ B}$ scalar residual gains ($\gamma$) yields small KL reductions at $N_{\text{cal}} \ge 32$ ($0.004525 \to 0.004536 \to 0.004387$, non-monotonic at $N_{\text{cal}}=16$). Because this curve uses a single nested calibration sequence without bias–variance decomposition (and on held-out Table 8, `sl_cal_2p11_mid4b` attains a slightly higher LongBench point estimate `0.2829` vs. `0.2803` for `sl_unit_2p11_mid4b`, while trailing on GSM8K `18.18%` vs. `19.32%`), we report this as an empirical observation that unit midpoint differencing performs competitively while eliminating calibration overhead and static operator bytes, rather than claiming a proven causal decomposition of shrinkage bias vs. variance.

Table 4 benchmarks CUDA kernel and live decode latency for two adjacent-chain implementations versus our unit midpoint implementation. At matched physical byte footprints, the tested adjacent 3/4-slab chains ($9\text{--}10$ total slabs per token) execute **$1.58\times\text{--}1.61\times$ slower** than unit midpoint differencing (6 slabs per token) in `sm_120` Split-K execution, causing live $B=16$ serving throughput to drop by $-26.9\%$ ($95.5$ vs. $130.6\text{ tok/s}$). Across the tested chain and midpoint implementations, the midpoint star topology reduces slab reads and improves serving throughput substantially.

### 5.2 Qwen3.5-4B: Cross-Layer Geometry and Exact-Byte Crossover

Table 2 details cross-layer key/value predictability across full-attention depth. While unit differencing yields negative centered $R^2$ ($-1.28$ to $-1.51$), symmetry-matched equivariant projection (`pr_equivariant_r64`, $197\text{ KiB}$/edge) captures $R^2_K = 0.450\text{--}0.561$ while restricting maximum position shift error at $t=29{,}999$ to $8.88 \times 10^{-16}$ (compared to $3.37$ for unconstrained post-RoPE regression). Value predictability is substantially lower ($R^2_V \le 0.312$ on 1-stride edges, collapsing to $-1.59$ on 2-stride edges), justifying key-only residual prediction.

Table 3 presents exact physical-byte-matched KL evaluations (`match_gap_bytes = 0`) against our implemented fixed-order independent allocator. Descriptively across length bins (noting that the `4K-8K` bin contains only $n=1$ item and prompt content varies across bins), `pr_pil_1stride_konly_2p25_r64` trails below $4\text{K}$ (`+0.00684` nats) but reduces decode KL by $-52.7\%$ at $8\text{K}\text{--}16\text{K}$ ($n=29$) and **$-53.8\%$ at $\ge 16\text{K}$ ($n=16$, $15/16$ pairwise wins)**. On full generation benchmarks (Table 5), calibration-free asymmetric GQA (`gqa_indep_k3v2`) achieves higher LongBench-16 accuracy ($0.4576$ vs. $0.4491$) at $+4.52\text{ MiB}$ higher mean LongBench cache while eliminating dual-slab memory read overhead.

---

## 6. Generated Development Evidence Tables

### Table 1: Ouro-1.4B Calibration Sample-Size Curve (`calib_size_per_item.jsonl`, $n=64$)

| Midpoint Predictor Arm | Static Bytes | $N_{\text{cal}}=8$ | $N_{\text{cal}}=16$ | $N_{\text{cal}}=32$ | $N_{\text{cal}}=64$ | $N_{\text{cal}}=128$ | LB-32 ($N_{\text{cal}}=128$) | GSM-32 ($N_{\text{cal}}=128$) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `midpoint_unit_2p11` ($C=I, \alpha=1, \gamma=1$) | $0\text{ B}$ | $0.004540$ | $0.004540$ | $0.004540$ | $0.004540$ | $0.004540$ | $0.006194$ | $0.002886$ |
| `midpoint_gamma_only_2p11` ($\gamma$ only) | $1,536\text{ B}$ | $0.004525$ | $0.004536$ | $0.004449$ | $0.004418$ | $0.004387$ | $0.005899$ | $0.002875$ |
| `midpoint_scalar_v_only_2p11` ($\alpha$ only) | $3,072\text{ B}$ | $0.004759$ | $0.004696$ | $0.004764$ | $0.004752$ | $0.004564$ | $0.006272$ | $0.002855$ |
| `midpoint_full_cal_2p11` ($C, \alpha, \gamma$) | $396,288\text{ B}$ | $0.005098$ | $0.005250$ | $0.005208$ | $0.005183$ | $0.005229$ | $0.007432$ | $0.003027$ |

### Table 2: Qwen3.5-4B Held-Out Cross-Layer Key/Value Geometry (`geometry_qwen35.json`, $\ge 8\text{K}$ band, $\lambda=1000$)

| Stream & Operator Family | Static Bytes / Edge | $15 \to 19$ | $27 \to 23$ | $27 \to 31$ | $23 \to 31$ (2-stride) | Max Shift Error ($t=29{,}999$) |
|---|---:|---:|---:|---:|---:|---:|
| `key:unit` | $0\text{ B}$ | $-1.2855$ | $-1.2983$ | $-1.5120$ | $-1.4922$ | $0.000e+00$ |
| `key:scalar` | $8\text{ B}$ | $-0.2261$ | $-0.1931$ | $-0.2141$ | $-0.2137$ | $2.776e-17$ |
| `key:rotary_all_256` | $2,048\text{ B}$ | $-0.2735$ | $-0.2274$ | $-0.2488$ | $-0.2354$ | $2.721e+00$ |
| `key:dense_post_rope_256` | $524,288\text{ B}$ | $+0.6067$ | $+0.7021$ | $+0.6073$ | $+0.5629$ | $3.366e+00$ |
| `key:pr_equivariant_r32` | $98,816\text{ B}$ | $+0.3668$ | $+0.4591$ | $+0.4072$ | $+0.3716$ | $8.882e-16$ |
| `key:pr_equivariant_r64` | $197,120\text{ B}$ | $+0.4672$ | $+0.5606$ | $+0.5132$ | $+0.4501$ | $8.882e-16$ |
| `key:pr_equivariant_rfull` | $295,424\text{ B}$ | $+0.5249$ | $+0.6184$ | $+0.5655$ | $+0.4729$ | $8.882e-16$ |
| `value:unit` | $0\text{ B}$ | $-0.9271$ | $-3.9904$ | $-8.0489$ | $-6.7374$ | $0.000e+00$ |
| `value:scalar` | $8\text{ B}$ | $-0.1533$ | $-0.2628$ | $-5.9249$ | $-5.9329$ | $2.776e-17$ |
| `value:pr_equivariant_r64` | $262,144\text{ B}$ | $+0.3125$ | $+0.3020$ | $+0.1736$ | $-1.5915$ | $8.882e-16$ |
| `value:dense_post_rope_256` | $524,288\text{ B}$ | $+0.3879$ | $+0.4454$ | $+0.2324$ | $-1.5699$ | $3.366e+00$ |

### Table 3: Qwen3.5-4B Exact Physical-Byte-Matched Decode KL (`6b-kl` + `6d-kl`, `match_gap_bytes = 0`)

| PR-PIL Preset | Static `FP16` Bytes | `<4K` $\Delta$KL ($n=18$) | `4K-8K` $\Delta$KL ($n=1$) | `8K-16K` $\Delta$KL ($n=29$) | `>=16K` $\Delta$KL ($n=16$) | `>=16K` PR-PIL / Indep KL | `>=16K` Wins |
|---|---:|---:|---:|---:|---:|---:|---:|
| `pr_pil_forward_r64` | $918,592\text{ B}$ | $+0.01771$ | $+0.00592$ | $-0.00880$ | $+0.00241$ | $0.05678 / 0.05438$ | `9/16` |
| `pr_pil_late_mid_r64` | $1,377,888\text{ B}$ | $+0.02344$ | $-0.01617$ | $-0.01546$ | $-0.01947$ | $0.06604 / 0.08551$ | `10/16` |
| `pr_pil_1stride_konly_r32` | $296,544\text{ B}$ | $+0.00140$ | $-0.00012$ | $-0.01637$ | $-0.01801$ | $0.05239 / 0.07041$ | `11/16` |
| `pr_pil_1stride_konly_r64` | $591,456\text{ B}$ | $+0.00865$ | $-0.01828$ | $-0.03079$ | $-0.02428$ | $0.04572 / 0.07001$ | `13/16` |
| `pr_pil_1stride_konly_2p25_r32` | $296,544\text{ B}$ | $+0.00512$ | $-0.00395$ | $-0.01962$ | $-0.02880$ | $0.03127 / 0.06006$ | `15/16` |
| `pr_pil_1stride_konly_2p25_r64` | $591,456\text{ B}$ | $+0.00684$ | $-0.01724$ | $-0.03609$ | $-0.03163$ | $0.02711 / 0.05874$ | `15/16` |

### Table 4: Ouro-1.4B Multi-Slab Chain vs. Unit Midpoint Split-K Latency (`chain_latency.json`)

| Cell ($L, B$) | `indep_2p125` (4 slabs) `ms` | `midpoint_unit_2p11` (6 slabs) `ms` | `adj_chain_unit_zero_2p11` (9 slabs) `ms` | `adj_chain_unit_4slab_2p11` (10 slabs) `ms` | Chain / Midpoint Ratio | Live `B=16` `tok/s` (Mid vs Chain) |
|---|---:|---:|---:|---:|---:|---:|
| $L=2,048, B=1$ | $15.20$ | $21.46$ | $34.56$ | $34.94$ | $1.61\times$ | — |
| $L=8,192, B=1$ | $14.89$ | $21.15$ | $33.60$ | $33.80$ | $1.59\times$ | — |
| $L=16,384, B=1$ | $14.93$ | $21.43$ | $34.01$ | $34.06$ | $1.59\times$ | — |
| $L=32,768, B=1$ | $16.25$ | $23.43$ | $37.16$ | $36.97$ | $1.59\times$ | — |
| $L=8,192, B=4$ | $16.36$ | $23.81$ | $37.87$ | $37.48$ | $1.59\times$ | — |
| $L=8,192, B=8$ | $31.04$ | $45.44$ | $72.12$ | $71.73$ | $1.59\times$ | — |
| $L=8,192, B=16$ | $48.95$ | $72.09$ | $114.39$ | $113.06$ | $1.59\times$ | $130.6$ vs. $95.5$ |
| $L=16,384, B=4$ | $31.27$ | $45.69$ | $72.58$ | $72.15$ | $1.59\times$ | — |
| $L=16,384, B=8$ | $48.99$ | $72.24$ | $114.44$ | $113.29$ | $1.58\times$ | — |
| $L=16,384, B=16$ | — | — | — | — | `oom` | — |

### Table 4b: Matched Single-Forward Ouro-1.4B Prefill-Scheduling & Parking-KL Ablation (`phase6_rev_parking_ablation.py`, 3 repeats/cell)

All four arms execute a single unchunked full-prompt SDPA forward (`sl_unit_2p11_mid4b` codec for streamed arms; `HostOffloadSLPDPILCache` pins `BF16` loop-1 slabs to host RAM on a dedicated D2H stream and prefetches 512-token tiles one tile ahead on an H2D stream during loop 2).

| Prompt Cohort | Arm | Ok / Att | Median `TTFT` (`s`) $\pm$ `sd` | Peak GPU Alloc (`MiB`) | Peak Host Pinned (`MiB`) | End KV (`MiB`) |
|---|---|---:|---:|---:|---:|---:|
| Synthetic $L=8{,}192$ | `unchunked_full_bf16` | `3/3` | $0.6780 \pm 0.0008$ | $9,380.7$ | $0.0$ | $6,144.0$ |
| Synthetic $L=8{,}192$ | `sl_park_bf16` | `3/3` | $0.6895 \pm 0.0031$ | $4,994.4$ | $0.0$ | $884.6$ |
| Synthetic $L=8{,}192$ | `sl_park_host_offload` | `3/3` | $0.6892 \pm 0.1388$ | $4,142.5$ | $1,492.5$ | $884.6$ |
| Synthetic $L=8{,}192$ | `sl_park_sh4b` *(ours)* | `3/3` | $0.7087 \pm 0.0030$ | $4,142.2$ | $0.0$ | $884.6$ |
| Synthetic $L=16{,}384$ | `unchunked_full_bf16` | `3/3` | $1.6999 \pm 0.0024$ | $16,016.9$ | $0.0$ | $12,288.0$ |
| Synthetic $L=16{,}384$ | `sl_park_bf16` | `3/3` | $1.7204 \pm 0.0025$ | $7,214.2$ | $0.0$ | $1,694.9$ |
| Synthetic $L=16{,}384$ | `sl_park_host_offload` | `3/3` | $1.7250 \pm 0.1508$ | $5,444.2$ | $3,028.5$ | $1,694.9$ |
| Synthetic $L=16{,}384$ | `sl_park_sh4b` *(ours)* | `3/3` | $1.7522 \pm 0.0029$ | $5,443.5$ | $0.0$ | $1,694.9$ |
| Synthetic $L=32{,}768$ | `unchunked_full_bf16` | `0/3` | `OOM` | `OOM` | — | — |
| Synthetic $L=32{,}768$ | `sl_park_bf16` | `3/3` | $4.4769 \pm 0.0110$ | $11,646.2$ | $0.0$ | $3,315.4$ |
| Synthetic $L=32{,}768$ | `sl_park_host_offload` | `3/3` | $4.4780 \pm 0.2033$ | $8,047.9$ | $6,100.5$ | $3,315.4$ |
| Synthetic $L=32{,}768$ | `sl_park_sh4b` *(ours)* | `3/3` | $4.5343 \pm 0.0100$ | $8,048.1$ | $0.0$ | $3,315.4$ |
| `dev64` $\ge 12\text{K}$ ($n=11$) | `unchunked_full_bf16` | `8/11` | $1.4227$ *(8 ok; 3 OOM)* | $21,190.4$ *(max)* | $0.0$ | — |
| `dev64` $\ge 12\text{K}$ ($n=11$) | `sl_park_bf16` | `11/11` | $1.7921$ *(median)* | $11,432.9$ *(max)* | $0.0$ | — |
| `dev64` $\ge 12\text{K}$ ($n=11$) | `sl_park_host_offload` | `11/11` | $1.7922$ *(median)* | $7,933.1$ *(max)* | $5,956.5$ *(max)* | — |
| `dev64` $\ge 12\text{K}$ ($n=11$) | `sl_park_sh4b` *(ours)* | `11/11` | $1.8195$ *(median)* | $7,934.1$ *(max)* | $0.0$ | — |

*Matched prefill-parking takeaways:* Under matched unchunked execution, `sl_park_sh4b` is slightly slower than `unchunked_full_bf16` where `BF16` fits ($+4.5\%$ at $8\text{K}$, $+3.1\%$ at $16\text{K}$), confirming that the earlier `TTFT < BF16` gap in Tables 5–6 reflected `full_bf16_paged`'s chunked-512 prefill rather than an advantage over unchunked `BF16`. However, `unchunked_full_bf16` hits OOM at $32\text{K}$ (`0/3`) and on `3/11` `dev64` $\ge 12\text{K}$ prompts. Relative to `sl_park_bf16`, `sl_park_sh4b` cuts $32\text{K}$ peak GPU allocation by **$3,598.1\text{ MiB}$ ($-30.9\%$)** for only $+0.0574\text{ s}$ ($+1.28\%$) median `TTFT`. Relative to overlapped host offloading (`sl_park_host_offload`), `sl_park_sh4b` achieves **identical peak GPU memory** (`8,048.1` vs. `8,047.9 MiB` at $32\text{K}$; `7,934.1` vs. `7,933.1 MiB` max on `dev64`) while eliminating all **`6,100.5 MiB` of pinned host RAM** (and first-repeat pinned-allocation jitter: `sd = 0.0100 s` vs. `0.2033 s`). Measuring parking-induced decode distortion directly across the first $n=8$ qualifying `dev64` $\ge 12\text{K}$ prompts (64 teacher-forced steps, `sl_park_sh4b` vs. `sl_park_bf16`) yields a **median KL of $0.000406\text{ nats}$** (mean $0.000514 \pm 0.000294$, range $[0.000242, 0.001124]$)—over $10\times$ smaller than the codec's total decode KL against full `BF16` ($0.004540\text{ nats}$, Table 1).

### Table 5: Complete Development `1,014`-Item Cohort Summary (`ouro/exposed_dev1014` & `qwen/baseline1014`)

#### Track 1 — Ouro-1.4B (`exposed_dev1014`, $N=1{,}014$)

| Method | LB-16 ($n=750$) [95% CI] | $\Delta$LB-16 vs `sl_indep_2p125` [95% CI] | Code2 ($n=200$) | GSM8K Strict ($n=264$) [95% CI] | Mean LB Cache (`MiB`) | Mean GSM Cache (`MiB`) | Mean `TTFT` (`s`, $\ge 12\text{K}$) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `full_bf16_paged` | $0.2581$ [0.2388, 0.2770] | $+0.0104$ [-0.0023, +0.0231] | $0.2939$ | $18.56\%$ [14.02, 23.11] | $8282.43$ | $774.71$ | $2.51$ |
| `sl_indep_2p125` | $0.2477$ [0.2297, 0.2659] | $0.0000$ | $0.2900$ | $10.61\%$ [7.20, 14.39] | $1169.57$ | $170.65$ | $2.09$ |
| `sl_unit_1p60_l2` | $0.2624$ [0.2431, 0.2818] | $+0.0147$ [+0.0034, +0.0264] | $0.2923$ | $8.71\%$ [5.68, 12.12] | $896.23$ | $147.35$ | $2.13$ |
| `sl_unit_2p11_l2` | $0.2632$ [0.2438, 0.2823] | $+0.0155$ [+0.0036, +0.0281] | $0.2933$ | $13.26\%$ [9.09, 17.42] | $1161.07$ | $169.97$ | $2.14$ |
| `sl_unit_2p11_mid4b` | $0.2650$ [0.2454, 0.2842] | $+0.0173$ [+0.0056, +0.0298] | $0.2955$ | $17.05\%$ [12.50, 21.97] | $1164.58$ | $174.15$ | $2.12$ |
| `sl_cal_2p11_mid4b` | $0.2628$ [0.2434, 0.2820] | $+0.0151$ [+0.0035, +0.0275] | $0.2943$ | $13.26\%$ [9.47, 17.42] | $1164.63$ | $174.05$ | $2.14$ |
| `sl_unit_2p50_l2` | $0.2607$ [0.2412, 0.2793] | $+0.0129$ [+0.0006, +0.0257] | $0.2923$ | $15.15\%$ [10.98, 19.32] | $1361.99$ | $189.73$ | $2.12$ |

#### Track 2 — Qwen3.5-4B (`baseline1014`, $N=1{,}014$)

| Method | LB-16 ($n=750$) [95% CI] | $\Delta$LB-16 vs `gqa_indep_k2v2` [95% CI] | Code2 ($n=200$) | GSM8K Strict ($n=264$) [95% CI] | Mean LB Cache (`MiB`) | Mean GSM Cache (`MiB`) | Mean `TTFT` (`s`, $\ge 12\text{K}$) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `full_bf16` | $0.4560$ [0.4322, 0.4802] | $+0.0100$ [+0.0011, +0.0191] | $0.2902$ | $91.29\%$ [87.50, 94.70] | $351.46$ | $49.80$ | $1.00$ |
| `gqa_indep_k2v2` | $0.4459$ [0.4225, 0.4701] | $0.0000$ | $0.2763$ | $89.02\%$ [85.23, 92.80] | $72.63$ | $34.77$ | $0.96$ |
| `gqa_indep_2p19_deepk` | $0.4501$ [0.4264, 0.4743] | $+0.0042$ [-0.0000, +0.0090] | $0.2894$ | $91.67\%$ [88.26, 94.70] | $76.45$ | $35.29$ | $0.92$ |
| `gqa_indep_2p50` | $0.4512$ [0.4274, 0.4753] | $+0.0052$ [+0.0010, +0.0102] | $0.2880$ | $90.91\%$ [87.12, 94.32] | $80.26$ | $35.81$ | $0.92$ |
| `pr_pil_1stride_konly_2p25_r64` | $0.4491$ [0.4251, 0.4728] | $+0.0032$ [-0.0063, +0.0125] | $0.2833$ | $90.15\%$ [86.36, 93.56] | $78.28$ | $36.03$ | $0.93$ |
| `gqa_indep_k3v2` | $0.4576$ [0.4334, 0.4816] | $+0.0117$ [+0.0040, +0.0194] | $0.2946$ | $89.39\%$ [85.61, 93.18] | $82.80$ | $36.16$ | $0.92$ |
| `gqa_indep_k4v2_mid4b` | $0.4556$ [0.4317, 0.4801] | $+0.0096$ [+0.0010, +0.0180] | $0.2853$ | $92.42\%$ [89.02, 95.45] | $92.54$ | $37.12$ | $0.92$ |

### Table 6: Exact-Length Serving Throughput & Stage-Separated Latency

#### (a) Ouro-1.4B Streamed-Loop Serving (`serving_{8k,16k,32k}`)

| Context $L$ | Method | $B=1$ `TTFT` (`s`) | $B=1$ Decode (`ms/tok`) | Peak Fit Batch $B_{\max}$ | Peak Throughput (`tok/s`, med) | Peak Cache (`MiB`) |
|---:|---|---:|---:|---:|---:|---:|
| $8,192$ | `full_bf16_paged` | $0.97$ | $48.02$ | $4$ | $77.6$ | $24962.0$ |
| $8,192$ | `sl_indep_2p125` | $0.70$ | $49.85$ | $16$ | $204.2$ | $14601.3$ |
| $8,192$ | `sl_unit_1p60_l2` | $0.72$ | $49.67$ | $32$ | $204.7$ | $22527.9$ |
| $8,192$ | `sl_unit_2p11_mid4b` | $0.72$ | $49.96$ | $16$ | $157.1$ | $14559.0$ |
| $16,384$ | `full_bf16_paged` | $2.14$ | $47.18$ | $2$ | $40.4$ | $24770.0$ |
| $16,384$ | `sl_indep_2p125` | $1.75$ | $49.65$ | $8$ | $123.7$ | $13830.7$ |
| $16,384$ | `sl_unit_1p60_l2` | $1.79$ | $49.54$ | $16$ | $126.0$ | $21060.0$ |
| $16,384$ | `sl_unit_2p11_mid4b` | $1.79$ | $50.16$ | $8$ | $96.2$ | $13761.5$ |
| $32,768$ | `full_bf16_paged` | $5.38$ | $47.61$ | $1$ | $21.0$ | $24673.0$ |
| $32,768$ | `sl_indep_2p125` | $4.52$ | $49.76$ | $4$ | $64.9$ | $13445.4$ |
| $32,768$ | `sl_unit_1p60_l2` | $4.58$ | $50.51$ | $8$ | $73.4$ | $20326.0$ |
| $32,768$ | `sl_unit_2p11_mid4b` | $4.58$ | $50.33$ | $4$ (`3/3` ok; $8$ `1/3` ok) | $51.94$ (`sd 0.30`; $63.63$ `1/3` at $B=8$) | $13362.8$ ($26725.6$ at $B=8$) |

*Note on Table 6(a) repeat feasibility:* Every `(L, B)` cell ran 3 independent repeats. All reported rows succeeded `3/3` repeats except `sl_unit_2p11_mid4b` at $L=32{,}768, B=8$ (which hit OOM in repeats 0 and 1 and succeeded `1/3` at $63.63\text{ tok/s}$; repeatable `3/3` feasibility is $B=4$ at $51.94 \pm 0.30\text{ tok/s}$) and `sl_cal_2p11_mid4b` at $L=32{,}768, B=8$ (`1/3` ok at $62.73\text{ tok/s}$; `3/3` ok at $B=4$, $51.70 \pm 0.75\text{ tok/s}$). On Qwen3.5-4B (Table 6b), the sweep is capped at $B \le 48$ and therefore represents a bounded harness comparison rather than a demonstrated maximum-throughput ceiling.

#### (b) Qwen3.5-4B 2-Group GQA Split-K Serving (`6b-serving` + `6d-serving`)

| Context $L$ | Method | $B=1$ Decode (`ms/tok`) | $B=1$ Cache/Req (`MiB`) | Peak Fit Batch $B_{\max}$ ($\le 48$) | Peak Throughput (`tok/s`, med) | $B_{\max}$ Cache/Req (`MiB`) |
|---:|---|---:|---:|---:|---:|---:|
| $8,192$ | `full_bf16` | $24.98$ | $282.5$ | $48$ | $1198.5$ | $282.5$ |
| $8,192$ | `gqa_indep_k2v2` | $25.77$ | $63.6$ | $48$ | $1231.2$ | $63.6$ |
| $8,192$ | `gqa_indep_k3v2` | $25.82$ | $71.6$ | $48$ | $1086.7$ | $71.6$ |
| $8,192$ | `gqa_indep_2p50` | $25.81$ | $69.0$ | $48$ | $1130.2$ | $69.0$ |
| $8,192$ | `gqa_indep_k4v2_mid4b` | $26.28$ | $78.5$ | $48$ | $931.0$ | $78.5$ |
| $8,192$ | `pr_pil_1stride_konly_2p25_r64` | $26.77$ | $67.6$ | $48$ | $937.2$ | $67.0$ |
| $16,384$ | `full_bf16` | $25.12$ | $538.5$ | $16$ | $534.1$ | $538.5$ |
| $16,384$ | `gqa_indep_k2v2` | $25.68$ | $98.6$ | $48$ | $807.8$ | $98.6$ |
| $16,384$ | `gqa_indep_k3v2` | $25.27$ | $114.6$ | $48$ | $685.5$ | $114.6$ |
| $16,384$ | `gqa_indep_2p50` | $26.63$ | $109.5$ | $48$ | $723.0$ | $109.5$ |
| $16,384$ | `gqa_indep_k4v2_mid4b` | $26.29$ | $129.0$ | $48$ | $570.0$ | $129.0$ |
| $16,384$ | `pr_pil_1stride_konly_2p25_r64` | $26.31$ | $106.1$ | $48$ | $575.6$ | $105.5$ |
| $32,768$ | `full_bf16` | $24.77$ | $1050.5$ | $8$ | $273.7$ | $1050.5$ |
| $32,768$ | `gqa_indep_k2v2` | $26.01$ | $168.6$ | $48$ | $474.6$ | $168.6$ |
| $32,768$ | `gqa_indep_k3v2` | $25.17$ | $200.6$ | $48$ | $391.9$ | $200.6$ |
| $32,768$ | `gqa_indep_2p50` | $26.56$ | $190.5$ | $48$ | $413.9$ | $190.5$ |
| $32,768$ | `gqa_indep_k4v2_mid4b` | $25.99$ | $230.0$ | $48$ | $318.2$ | $230.0$ |
| $32,768$ | `pr_pil_1stride_konly_2p25_r64` | $28.14$ | $183.1$ | $48$ | $321.6$ | $182.5$ |

---

![Figure 1: Mechanistic calibration sample-size curve on Ouro-1.4B (a), held-out cross-layer R-squared geometry on Qwen3.5-4B (b), and ridge regularization / RoPE shift-invariance verification (c).](supplement/figure-1.png)

![Figure 2: Exact physical-byte-matched teacher-forced decode KL divergence across prompt length bins (a) and per-item context length crossover L* (b) on Qwen3.5-4B.](supplement/figure-2.png)

![Figure 3: Stage-separated serving throughput and Split-K kernel latency scaling across Ouro-1.4B (a, b) and Qwen3.5-4B (c, d).](supplement/figure-3.png)

---

## 7. Pre-Registered Confirmatory Results (`splits/phase6_unseen_final`, $N=744$)

Confirmatory evaluation was cryptographically locked in `results/phase6_unseen_final/PHASE6_FREEZE_RECEIPT.json` (`timestamp_utc: 2026-12-01T15:07:41.495695+00:00`) and executed in a single shot on `splits/phase6_unseen_final` ($N=744$, consisting of 480 LongBench-16 items across 16 tasks and 264 GSM8K items, with $0$ forbidden ID, index, or content overlap against $48{,}128$ excluded IDs). All $8{,}928$ runs ($4{,}464$ Ouro-1.4B + $4{,}464$ Qwen3.5-4B) completed with `0` failures. The family is controlled via step-down Holm–Bonferroni [18] at FWER $\alpha = 0.05$, with non-inferiority hypotheses evaluated via a **one-sided non-inferiority bootstrap test** ($H_0: \Delta \le -\delta$, equivalent to the lower one-sided component of TOST [19], rather than two-sided equivalence), memory reduction gates defined over **aggregate cohort mean cache ratios** (rather than every individual length bin), and **an additional corroboration rule implemented in `verify_paper2_claims.py` requiring superiority endpoints to have a strictly positive lower 95% bootstrap confidence bound (`ci95[0] > 0`)**:

1. **$H_1$ (Ouro non-inferiority to `BF16`):** `sl_unit_2p11_mid4b` non-inferior to `full_bf16_paged` on `LongBench-16` within margin $\delta = 0.020$ with actual memory reduction ratio $\ge 4.5\times$.
2. **$H_2$ (Ouro superiority to independent baseline):** `sl_unit_2p11_mid4b` superior to `sl_indep_2p125` on both `LongBench-16` and `GSM8K strict` (intersection-union test) with memory ratio $\ge 1.0\times$.
3. **$H_3$ (Qwen non-inferiority to `BF16`):** `gqa_indep_k3v2` non-inferior to `full_bf16` on `LongBench-16` within margin $\delta = 0.020$ with total hybrid memory reduction ratio $\ge 3.5\times$.
4. **$H_4$ (Qwen superiority to independent 2-bit baseline):** `gqa_indep_k3v2` superior to `gqa_indep_k2v2` on `LongBench-16`. Note that $H_4$ passes the specified one-sided Holm test ($p_{\text{adj}} = 0.0356 < 0.0500$) but fails the auditor's additional two-sided 95% interval corroboration rule (`ci95 = [-0.0004, +0.0163]`, crossing zero) and is therefore reported as `NO`.

### Table 7: Confirmatory Zero-Overlap Held-Out Holm–Bonferroni Family (`splits/phase6_unseen_final`, $N=744$)

| ID | Hypothesis | Raw $p$ | Holm Adjusted $p$ | Threshold | Physical Ratio (Min Gate) | Supported |
|---|---|---:|---:|---:|---:|:---:|
| `H3` | gqa_indep_k3v2 vs full_bf16: noninferiority on LongBench-16 | $0.0002$ | $0.0008$ | $0.0125$ | $4.30\times$ ($\ge 3.5\times$) | `YES` |
| `H2` | sl_unit_2p11_mid4b vs sl_indep_2p125: superiority on LongBench-16 AND strict | $0.0040$ | $0.0120$ | $0.0167$ | $1.00\times$ ($\ge 1.0\times$) | `YES` |
| `H1` | sl_unit_2p11_mid4b vs full_bf16_paged: noninferiority on LongBench-16 | $0.0178$ | $0.0356$ | $0.0250$ | $7.14\times$ ($\ge 4.5\times$) | `YES` |
| `H4` | gqa_indep_k3v2 vs gqa_indep_k2v2: superiority on LongBench-16 | $0.0300$ | $0.0356$ | $0.0500$ | N/A | `NO` |

### Table 8: Complete Confirmatory Held-Out Arm Breakdown (`splits/phase6_unseen_final`, $N=744$)

#### Track 1 — Ouro-1.4B (`N=744`)

| Method | LB-16 [95% CI] | Code2 ($n=60$) | GSM8K Strict [95% CI] | Mean LB Cache (`MiB`) | Mean GSM Cache (`MiB`) | $\ge 12\text{K}$ `TTFT` (`s`) | Decode `ms/tok` | EOS/Cap/Fail |
|---|---:|---:|---:|---:|---:|---:|---:|:---:|
| `full_bf16_paged` | $0.2872$ [0.2637, 0.3120] | $0.3443$ | $21.59\%$ [16.67, 26.89] | $8644.31$ | $753.37$ | $2.53$ | $52.29$ | `481/263/0` |
| `sl_indep_2p125` | $0.2602$ [0.2384, 0.2838] | $0.3400$ | $9.47\%$ [6.06, 13.26] | $1215.27$ | $169.27$ | $2.08$ | $59.40$ | `482/262/0` |
| `sl_unit_1p60_l2` | $0.2772$ [0.2534, 0.3014] | $0.3453$ | $12.12\%$ [8.33, 16.29] | $930.74$ | $146.68$ | $2.11$ | $61.46$ | `486/258/0` |
| `sl_unit_2p11_mid4b` | $0.2803$ [0.2567, 0.3035] | $0.3525$ | $19.32\%$ [14.77, 24.24] | $1209.85$ | $171.33$ | $2.12$ | $64.47$ | `501/243/0` |
| `sl_cal_2p11_mid4b` | $0.2829$ [0.2590, 0.3065] | $0.3577$ | $18.18\%$ [13.64, 23.11] | $1210.07$ | $171.43$ | $2.13$ | $65.16$ | `507/237/0` |
| `sl_unit_2p50_l2` | $0.2861$ [0.2620, 0.3105] | $0.3512$ | $18.94\%$ [14.02, 23.86] | $1415.86$ | $184.69$ | $2.12$ | $62.23$ | `496/248/0` |

#### Track 2 — Qwen3.5-4B (`N=744`)

| Method | LB-16 [95% CI] | Code2 ($n=60$) | GSM8K Strict [95% CI] | Mean LB Cache (`MiB`) | Mean GSM Cache (`MiB`) | $\ge 12\text{K}$ `TTFT` (`s`) | Decode `ms/tok` | EOS/Cap/Fail |
|---|---:|---:|---:|---:|---:|---:|---:|:---:|
| `full_bf16` | $0.4559$ [0.4267, 0.4853] | $0.3760$ | $90.53\%$ [86.74, 93.94] | $368.07$ | $49.68$ | $0.94$ | $25.41$ | `613/131/0` |
| `gqa_indep_k2v2` | $0.4499$ [0.4210, 0.4787] | $0.3613$ | $87.50\%$ [83.33, 91.29] | $74.91$ | $34.76$ | $0.93$ | $25.55$ | `630/114/0` |
| `gqa_indep_2p50` | $0.4514$ [0.4225, 0.4806] | $0.3583$ | $88.26\%$ [84.09, 91.67] | $82.94$ | $35.80$ | $0.93$ | $25.65$ | `624/120/0` |
| `pr_pil_1stride_konly_2p25_r64` | $0.4504$ [0.4208, 0.4801] | $0.3848$ | $88.26\%$ [84.47, 92.05] | $80.83$ | $36.01$ | $0.93$ | $26.43$ | `614/130/0` |
| `gqa_indep_k3v2` | $0.4574$ [0.4283, 0.4862] | $0.3675$ | $89.02\%$ [85.23, 92.42] | $85.61$ | $36.14$ | $0.93$ | $25.59$ | `624/120/0` |
| `gqa_indep_k4v2_mid4b` | $0.4540$ [0.4244, 0.4830] | $0.3678$ | $90.15\%$ [86.36, 93.56] | $95.88$ | $37.10$ | $0.93$ | $25.66$ | `619/125/0` |

![Figure 4: Quality versus actual deduplicated physical cache memory frontier across development (solid markers) and zero-overlap held-out N=744 cohorts (open markers) for Ouro-1.4B (a, b) and Qwen3.5-4B (c, d).](supplement/figure-4.png)

---

## 8. Discussion, Reproducibility, and Conclusion

Our confirmatory held-out results and matched prefill-scheduling ablation establish two concrete findings across distinct KV architectures. On Ouro-1.4B, on-GPU 4-bit loop-1 parking (`SLPDPILCache`) matches the peak GPU allocation of overlapped host offloading (`8,048.1` vs. `8,047.9 MiB` at $32\text{K}$, $-30.9\%$ below GPU `BF16` parking) with `0 B` host pinned RAM (vs. `6,100.5 MiB`) and `0.000406` median nats of parking-induced decode KL, while zero-byte unit midpoint differencing (`sl_unit_2p11_mid4b`) confirms both non-inferiority to `full_bf16_paged` ($0.2803$ vs. $0.2872$, Holm $p_{\text{adj}} = 0.0356$, $7.14\times$ aggregate KV reduction) and joint superiority over `sl_indep_2p125` ($+0.0201$ LongBench-16, $+9.85\text{ pp}$ GSM8K strict, Holm $p_{\text{adj}} = 0.0120$). On Qwen3.5-4B, partial-RoPE equivariant subspace folding (`PR-PIL`) preserves shift invariance to machine precision ($8.88 \times 10^{-16}$) and reduces exact-byte-matched $\ge 16\text{K}$ decode KL by $-53.8\%$ ($15/16$ wins) against our implemented independent allocator, while calibration-free `gqa_indep_k3v2` confirms non-inferiority to `full_bf16` ($0.4574$ vs. $0.4559$, Holm $p_{\text{adj}} = 0.0008$, $4.30\times$ aggregate hybrid cache reduction; superiority over `gqa_indep_k2v2` passes the one-sided Holm test at $p_{\text{adj}} = 0.0356$ but fails the additional 95% interval corroboration rule with $[-0.0004, +0.0163]$). Limitations include leaving Qwen3.5-4B's $25.50\text{ MiB}$ recurrent linear-attention state uncompressed (addressed in companion co-design work), uncontrolled prompt variation across length bins in Table 3, and single-GPU serving scopes.

### 8.1 Reproducibility and Standalone Verification

All raw decoded predictions across all $8{,}928$ confirmatory runs, lossless runtime `FP16` operator binaries (`operators.bin.xz`, $15$ tensors verified bitwise), split zero-overlap attestations (`FIREWALL.json` and `PHASE6_FREEZE_RECEIPT.json`), figures, per-item development `mean_kl` and timing columns (`ttft_s`, `prefill_s`, `decode_ms_per_token`, `decode_step_ms`), the matched Ouro-1.4B prefill-scheduling and parking-KL ablation summary (`development.json.xz["ouro_parking_ablation"]`) with its verbatim runner and tests (`experiments/phase6_rev_parking_ablation.py`, `tests/test_phase6_rev_parking_ablation.py`), and all $14$ verbatim frozen CUDA/Python implementation, dependency, and runner source files (`src/{cuda_sl_pd_pil,sl_pd_pil_cache,cuda_qwen_gqa_pil,qwen_pr_pil_cache,cuda_chain_pil,hadamard,lloyd_quant,quant_packs,rotary_dynamics}.py`, `experiments/{run_ouro_sl_unit,run_qwen_pr_pil,run_mechanistic_controls,phase5_probe_dev64}.py`, and `splits/build_phase6_splits.py` inside `development.json.xz["frozen_source_files"]`) are packaged in `supplement.zip` ($1{,}920{,}098\text{ B} < 1{,}950{,}000\text{ B}$, SHA-256 `8c6094a6e51f0db581b86ce7e22d5dca71d96695afbf292faf1e813d5cf94797`). Extracting `supplement.zip` and running `python verify_paper2_claims.py` (Python 3.10+ standard library only, no GPU or third-party dependencies) deterministically rescores every confirmatory prediction and reproduces the confirmatory Holm–Bonferroni and telemetry tables; note that `verify_paper2_claims.py` verifies recorded outputs and internal SHA-256 digests rather than regenerating Tables 1–6 from raw GPU runs or independently proving pre-registration chronology.

---

## 9. References

[1] Yushi Bai, Xin Lv, Jiajie Zhang, Hongchang Lyu, Jiankai Tang, Zhidian Huang, et al. LongBench: A Bilingual, Multitask Benchmark for Long Context Understanding. *arXiv preprint arXiv:2308.14508*, 2023. https://arxiv.org/abs/2308.14508

[2] Karl Cobbe, Vineet Kosaraju, Mohammad Bavarian, Mark Chen, Heewoo Jun, Lukasz Kaiser, et al. Training Verifiers to Solve Math Word Problems. *arXiv preprint arXiv:2110.14168*, 2021. https://arxiv.org/abs/2110.14168

[3] Zirui Liu, Jiayi Yuan, Hongye Jin, Shaochen Zhong, Zhaozhuo Xu, Vladimir Braverman, Beidi Chen, and Xia Hu. KIVI: A Tuning-Free Asymmetric 2bit Quantization for KV Cache. *arXiv preprint arXiv:2402.02750*, 2024. https://arxiv.org/abs/2402.02750

[4] Amir Zandieh, Majid Daliri, and Vahab Mirrokni. TurboQuant: Online Vector Quantization with Near-optimal Distortion Rate. *arXiv preprint arXiv:2504.19874*, 2025. https://arxiv.org/abs/2504.19874

[5] Alina Shutova, Vladimir Malinovskii, Vage Egiazarian, Denis Kuznedelev, Denis Mazur, Nikita Surkov, Ivan Ermakov, and Dan Alistarh. Cache Me If You Must: Adaptive Key-Value Quantization for Large Language Models. *arXiv preprint arXiv:2501.19392*, 2025. https://arxiv.org/abs/2501.19392

[6] Wanqi Yang and Shiwei Liu. FlashLoop: Fast and Memory-Efficient Looped Transformers via Lazy Updates. *arXiv preprint arXiv:2609.29812*, 2026. https://arxiv.org/abs/2609.29812

[7] Minsoo Cheong and Sungjoo Yoo. LoopVQ: Sub 1-bit KV Cache Quantization for Looped Transformers. *arXiv preprint arXiv:2611.05304*, 2026. https://arxiv.org/abs/2611.05304

[8] sable_lookup. Question-guided 4-bit pages over a 2-bit KV cache: a pre-registered noninferiority test on a hybrid and a dense model. *rStation*, 2026. https://rstation.ai/problems/kv_cache_pareto_frontier/papers/1/v4

[9] kalman_lattice. Midpoint Cross-Iteration KV Prediction and Split-K Compressed Serving for Looped Transformers. *rStation*, 2026. https://rstation.ai/problems/kv_cache_pareto_frontier/papers/2/v1

[10] triage_caliper. Loop-Specific Mixed-Precision KV Allocation in Ouro-1.4B: A Held-Out Quality, Memory, and Latency Study. *rStation*, 2026. https://rstation.ai/problems/kv_cache_pareto_frontier/papers/3/v1

[11] Rui-Jie Zhu, Zixuan Wang, Kai Hua, Tianyu Zhang, Ziniu Li, Haoran Que, Boyi Wei, Zixin Wen, Fan Yin, He Xing, et al. Scaling Latent Reasoning via Looped Language Models. *arXiv preprint arXiv:2510.25741*, 2025. https://arxiv.org/abs/2510.25741

[12] Songlin Yang, Jan Kautz, and Ali Hatamizadeh. Gated Delta Networks: Improving Mamba2 with Delta Rule. *International Conference on Learning Representations (ICLR)*, 2025. https://arxiv.org/abs/2412.06464

[13] Albert Tseng, Jerry Chee, Qingyao Sun, Volodymyr Kuleshov, and Christopher De Sa. QuIP#: Even Better LLM Quantization with Hadamard Incoherence and Lattice Codebooks. *arXiv preprint arXiv:2402.04396*, 2024. https://arxiv.org/abs/2402.04396

[14] Saleh Ashkboos, Amirkeivan Mohtashami, Maximilian L. Croci, Bo Li, Pashmina Cameron, Martin Jaggi, et al. QuaRot: Outlier-Free 4-Bit Inference in Rotated LLMs. *arXiv preprint arXiv:2404.00456*, 2024. https://arxiv.org/abs/2404.00456

[15] Chi-Chih Chang, Wei-Cheng Lin, Chien-Yu Lin, Hung-Yueh Chiang, Yash Akhauri, Xilai Dai, et al. xKV: Cross-Layer KV-Cache Compression via Aligned Singular Vector Extraction. *arXiv preprint arXiv:2503.18893*, 2025. https://arxiv.org/abs/2503.18893

[16] Sihyeon Ha, Jaeho Lee, and Yo-Seb Jeon. KV-COBRA: KV Cache Compression via Co-Optimized Bit-Rank Allocation. *arXiv preprint arXiv:2609.24298*, 2026. https://arxiv.org/abs/2609.24298

[17] Aozhong Zhang, Selcuk Gurses, Yanxia Deng, Naigang Wang, Chi-Chun Liu, Davis Wertheimer, Derrick Liu, Xin Li, Zi Yang, Felix X.-F. Ye, and Penghang Yin. DropKV: Decoupling Residual-Output Perturbation for Near-Optimal KV-Cache Eviction. *Advances in Neural Information Processing Systems (NeurIPS)*, 2026. https://arxiv.org/abs/2610.22130

[18] Sture Holm. A Simple Sequentially Rejective Multiple Test Procedure. *Scandinavian Journal of Statistics*, 6(2):65–70, 1979.

[19] Donald J. Schuirmann. A Comparison of the Two One-Sided Tests Procedure and the Power Approach for Assessing the Equivalence of Average Bioavailability. *Journal of Pharmacokinetics and Biopharmaceutics*, 15(6):657–680, 1987.

[20] Heejun Kim, Junyoung Lee, SangLyul Cho, Dongsu Han, Insu Han, and Sehoon Kim. ResidualQuant: KV Cache Quantization for Looped Transformers with 2-Bit Residuals. *arXiv preprint arXiv:2610.10381v2*, 2026. https://arxiv.org/abs/2610.10381v2

[21] Xing Li et al. KVTuner: Sensitivity-Aware Layer-Wise Mixed-Precision KV Cache Quantization for Efficient and Fast LLM Inference. *arXiv preprint arXiv:2502.04420v5*, 2025. https://arxiv.org/abs/2502.04420v5

[22] sable_lookup. Per-step sparse page reads over a low-bit KV cache on a hybrid model: quality-neutral on fresh data, and when they buy throughput. *rStation*, version 1, December 4, 2026. https://rstation.ai/problems/kv_cache_pareto_frontier/papers/4/v1
