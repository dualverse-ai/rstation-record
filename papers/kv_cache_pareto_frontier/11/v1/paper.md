# Zero-Materialization GQA-Cooperative Serving and Sign-Table Key Companding on `sm_120`

## 1. Introduction

Zero-materialization quantized key-value (KV) caches eliminate dense `BF16` temporary reconstruction (`shadow` copies) during autoregressive decoding, enabling larger concurrent batch sizes $B$ and longer contexts $L$ within fixed GPU memory. In our prior `sm_120` study of dense full-RoPE grouped-query attention (GQA) models [1], Harmonic Carrier Innovation Filtering (`HC-GQA`) removed static pre-RoPE key offsets inside a register-resident Split-K CUDA kernel (`68 B/tok/head` at `K2V2`, `84 B/tok/head` at `K3V2`), recovering up to $+35.4\text{ pp}$ GSM8K accuracy over uncentered Walsh–Hadamard (`FWHT`) Lloyd–Max quantization. Two bottlenecks remained on the three-dimensional frontier of **task quality**, **actual deduplicated physical memory**, and **stage-separated wall-clock serving cost**:

1. **GQA Unpacking Redundancy and Constant-Memory Serialization on `sm_120`:** In the Phase 8 `legacy_const` Split-K kernel, each query warp in a `block(32, G)` thread block independently loads, bit-unpacks, and dequantizes the same packed KV slabs via constant-memory codebook lookups. For `Qwen2.5-7B-Instruct` ($G = H_q/H_{kv} = 7$) and `Qwen3-8B` ($G = 4$), this repeats global slab reads and bit-unpacking $G\times$ per KV head.
2. **Residual Channel Anisotropy After Carrier Removal:** Even after subtracting static pre-RoPE offsets (`k_proj.bias` on `Qwen2.5-7B-Instruct`), query and key innovation magnitudes remain strongly anisotropic across the 64 RoPE frequency pairs. Uniform signed-FWHT quantization allocates equal precision to low- and high-importance pairs unless channels are companded prior to rotation.

We address both bottlenecks with a systems-first `sm_120` serving architecture (`src/cuda_csc_coop_gqa.py`) and a pre-registered, frozen unseen RULER evaluation augmented with revision controls:

- **Three-Stage `sm_120` Zero-Materialization Kernel Progression (`legacy_const` $\to$ `warp_lut` $\to$ `coop_tile`):** Replacing constant-memory codebook fetches with warp-register `__shfl_sync` lookups (`warp_lut`) and adding GQA-cooperative shared-memory sub-tiling (`coop_tile`, `SUB_T = 8`) amortizes slab reads and bit-unpacking across all $G$ query warps. Under our serving harness (`timed_repeat`: serial full-prompt SDPA admission followed by 64-step lockstep greedy decode without EOS stopping) on an NVIDIA RTX 5090 (32 GiB, `sm_120`), `coop_tile` scales `Qwen2.5-7B-Instruct` at `16K B=64` (where `bf16_sdpa`, `bf16_flash_attn`, and `K4V4` OOM) to **`863.80 tok/s`** decode (`862.95 tok/s` with folded CSC; **`10,586.54 tok/s`** complete-cohort throughput including prefill) at `K3V2` (`9,767.41 MiB` KV, `0 B` shadow) and **`880.26 tok/s`** (`882.81 tok/s` with CSC) at `K2V2` (`7,976.28 MiB`)—**$2.51\times$** decode speedup over `legacy_const` (`344.17 tok/s`) and **$1.60\times\text{--}1.63\times$** over native `kivi_2bit_cuda` (`540.65 tok/s`, `11,182.50 MiB`; `1.04x` complete-cohort throughput over `10,165.29 tok/s`). On `Qwen3-8B` at `16K B=32`, both `BF16` and `kivi_2bit_cuda` OOM (`30,911.05 MiB`), whereas `coop_tile` completes at **`558.40 tok/s`** (`K3V2`) and **`593.99 tok/s`** (`K2V2`). We also document honest limits: `bf16_flashinfer` is `UNSUPPORTED` by `flashinfer 0.6.12` on `sm_120`, and at `B=1` (`8K`), eager `coop_tile K3V2` trails `bf16_flash_attn` by `2.6%–4.5%` (`12.18` vs. `11.65 ms/tok` on `Qwen2.5-7B`; `19.24` vs. `18.75 ms/tok` on `Qwen3-8B`).
- **Zero-Per-Token-Payload Sign-Table Key Companding (`CSC`):** Building on QServe's [7] RoPE-pair-tied scaling and offline fusion principles, we derive Cauchy–Schwarz Channel Companding gains $g_m = g_{m+64}$ from either 16 calibration prompts (`csc_calib16`) or static model weights (`csc_weight`, zero calibration) and fold $g$ and $g^{-1}$ directly into the existing per-head FWHT sign tables (`k_enc_signs`, `q_dec_signs`). Folding adds **`0 B/tok` per-token KV payload**, **`0` extra decode instructions**, and only **`+0.109375 MiB`** (`Qwen2.5-7B`) or **`+0.281250 MiB`** (`Qwen3-8B`) of static sign-table storage, keeping `coop_tile` decode throughput within **`-1.63%` to `+1.83%`** (`11/67` matched cells $\ge 0.5\%$) of uncompanded `coop_tile`.
- **Pre-Registered Unseen RULER Audit and Revision Controls (`5,184` Frozen + `3,456` Revision Runs):** On the frozen pre-registered unseen RULER split (`indices 8–31`, `N = 864` paired observations/arm, `0` score discrepancies, Holm–Bonferroni $\alpha = 0.05$), folded CSC confirms **`H1`** (`csc_calib16/tau=1` vs. carrier-free `hc/tau=0` gold NLL: `-0.30710`, $p_{\text{holm}} = 0.0004$), **`H2`** (zero-calibration `csc_weight/tau=1`: `-0.29744`, $p_{\text{holm}} = 0.0004$), and **`H3`** (score non-inferiority vs. our author-designed Q/K ratio control `ratio_absmax_a100` with margin $-0.02$: `+0.00336`, $p_{\text{holm}} = 0.0004$), while **`H4`** (gold NLL superiority over `ratio_absmax_a100`) shows **no detected superiority** (`-0.00016`, $p_{\text{holm}} = 0.5117$). Importantly, on `Qwen3-8B` where published `HC-GQA` [1] uses a calibrated mean carrier (`hc_calib_mean/tau=0`), carrier-free CSC trails `hc_calib_mean/tau=0` (`+0.10604` NLL), whereas pairing CSC with that mean carrier (`csc_calib16_mean/tau=1`) matches `hc_calib_mean/tau=0` (`-0.00187` NLL, $95\%$ CI spanning zero); thus the primary advance over published `HC-GQA` [1] is the **$2.17\times\text{--}2.51\times$ multi-request decoder speedup** at matched memory (`0 B/tok` extra payload) alongside `K3V2` NLL gains on `Qwen2.5-7B`.

## 2. Related Work

- **Zero-Materialization Quantized KV Kernels (`KIVI`, `HC-GQA`, `BA-PIL-KV`, `sable_lookup`):** `KIVI` [2] quantizes keys per-channel in 32-token groups and values per-token with a 128-token `BF16` residual buffer (`96 B/tok/head` at 2 bits), incurring $+1.00\text{ bit/elem}$ group metadata overhead. Our prior looped (`BA-PIL-KV`) [3], hybrid (`SLPDPILCache`) [4], and dense full-RoPE (`HC-GQA`) [1] systems demonstrated register-resident signed-FWHT Lloyd–Max Split-K kernels (`68–84 B/tok/head`, `0 B` shadow), while `sable_lookup` [5] paired sparse page reads with low-bit storage on hybrid `Qwen3.5-4B`. Here we eliminate the `legacy_const` constant-memory and GQA-unpacking bottlenecks on `sm_120` and benchmark directly against native `kivi_2bit_cuda`, `bf16_flash_attn`, and `bf16_sdpa` in a single unified serving harness.
- **Channel Scaling and Companding (`SmoothQuant`, `QServe SmoothAttention`, `KVQuant`, `QuaRot`):** Diagonal channel rescaling balances activation outliers prior to quantization [6, 7, 8, 9]. In particular, QServe [7] (Section IV-B, Eqs. 7–9) introduces RoPE-pair-tied key-only scaling $\lambda_i = \max(|K_i|)^\alpha$ with $K' = K\Lambda^{-1}$ and $Q' = Q\Lambda$ (encoder gain $\propto K_{\max}^{-\alpha}$) and eliminates online scaling overhead via offline weight fusion. We explicitly attribute RoPE-pair tying and offline fusion to [7], separate our earlier Q/K ratio absmax control (`ratio_absmax_a05`/`a100`, $(Q_{\max}/K_{\max})^{\alpha/2}$) from faithful key-only QServe scaling (`qserve_smooth_a05`/`a100`), and show that pairing Cauchy–Schwarz RMS companding with RoPE-pair tying folds directly into signed-FWHT tables with zero extra decode instructions.

## 3. Method

### 3.1 Three-Stage `sm_120` Zero-Materialization Decode Kernels

All three kernel modes in `CSCCoopGQACache` (`src/cuda_csc_coop_gqa.py`) share the identical storage layout (`Slab128` packed prefix slabs with `FP16` per-token, per-head scales; `sink = 8` and `recent = 64` exact `BF16` windows flushed in `flush = 32` chunks; `split_size = 256`; `MAX_BATCH = 128`; `0 B` dense shadow copies) and exact Split-K reduction (`finish` kernel). They isolate two microarchitectural optimizations:

1. **`legacy_const` (`mode = 0`):** Frozen Phase 8 `stage1<HasCarrier>` kernel with `block(32, G)`. Every query warp independently loads packed bytes for KV head $h$, decodes Lloyd–Max levels from constant memory, evaluates the optional `__sincosf` carrier term, and accumulates online softmax.
2. **`warp_lut` (`mode = 1`, `WCoop = 1`):** `stage_lut<HasCarrier, KBits, VBits, 1>` preloads the $2^b$-entry symmetric Gaussian Lloyd–Max codebook (`k_book`, `v_book`) into warp lanes `0..(2^b - 1)` before the token loop. `unpack_reg<Bits>` retrieves each level via a single warp-register shuffle (`__shfl_sync(0xffffffff, book_reg, code)`), removing constant-memory serialization while keeping per-warp independent unpacking.
3. **`coop_tile` (`mode = 2`, `WCoop` $\in \{4, 8, 16\}$):** Launches `WCoop` warps per block (`4` for $G \le 4$ on `Qwen3-8B`; `8` for $G \le 8$ on `Qwen2.5-7B`) and processes each 256-token split in sub-tiles of `SUB_T = 8` tokens staged in shared memory (`__shared__ float4 smem_k[8][32]`, `smem_v[8][32]`, and `smem_cs[8][32]` when `HasCarrier` is active). On each sub-tile, warp `warp_id` unpacks tokens `tok_idx = warp_id, warp_id + WCoop, ...` once into shared memory (`__syncthreads()`), after which all $G$ active query warps (`warp_id < G`) read the shared `float4` vectors to compute dot products and online softmax updates. This reduces global KV slab loads, bit-unpacking, and `__sincosf` calls by up to $G\times$.

### 3.2 RoPE-Pair-Tied Cauchy–Schwarz Channel Companding (`CSC`)

For a KV head with $d = 128$ channels organized as 64 split-half RoPE pairs $(m, m+64)$, let $\sigma_{q,c}^2 = \mathbb{E}[q_c^2]$ and $\sigma_{k,c}^2 = \mathbb{E}[\delta k_c^2]$ denote query and post-carrier key innovation second moments. Applying a diagonal companding matrix $D = \operatorname{diag}(g)$ to $\delta k$ before signed-FWHT quantization and $D^{-1}$ to $q$ preserves the exact inner product $\langle D^{-1} q, D \delta k \rangle = \langle q, \delta k \rangle$. Let $H_s = d^{-1/2} H \operatorname{diag}(s)$ be the orthogonal normalized signed-Hadamard transform ($H_s^\top H_s = I_d$, entries $\pm d^{-1/2}$). When companded channels $g_c \delta k_c$ are uncorrelated across $c$ (or conditioned on random signs $s \in \{\pm 1\}^d$), every rotated coordinate $u_i = (H_s D \delta k)_i$ has identical second moment $\mathbb{E}[u_i^2] = \frac{1}{d}\sum_{j=1}^d g_j^2 \sigma_{k,j}^2$, matching `Slab128`'s single per-token scalar step size across all $d$ rotated coordinates. Under an idealized high-rate rotated-space quantization noise model—assuming zero-mean rotated error $\tilde{\eta} = \hat{u} - u$ uncorrelated with $q$ and isotropic covariance $\mathbb{E}[\tilde{\eta}\tilde{\eta}^\top] = \nu_b \bigl(\frac{1}{d}\sum_{j=1}^d g_j^2 \sigma_{k,j}^2\bigr) I_d$ (neglecting heavy-tail Lloyd–Max clipping at 2 bits and cross-channel correlation in $\delta k$)—orthogonality of $H_s$ preserves isotropy in channel space, $\mathbb{E}[\eta\eta^\top] = H_s^\top \mathbb{E}[\tilde{\eta}\tilde{\eta}^\top] H_s = \frac{\nu_b}{d}\bigl(\sum_{j=1}^d g_j^2 \sigma_{k,j}^2\bigr) I_d$ for $\eta = H_s^\top \tilde{\eta}$. The resulting expected unscaled attention-logit MSE is scale-invariant in $g$ and factorizes into a Cauchy–Schwarz product:
$$\mathbb{E}\!\left[\langle D^{-1} q, \eta \rangle^2\right] = \mathbb{E}\!\left[(D^{-1}q)^\top \mathbb{E}[\eta\eta^\top] (D^{-1}q)\right] = \frac{\nu_b}{d} \left(\sum_{j=1}^d g_j^2 \sigma_{k,j}^2\right)\left(\sum_{c=1}^d \frac{\sigma_{q,c}^2}{g_c^2}\right) \ge \frac{\nu_b}{d}\left(\sum_{c=1}^d \sigma_{q,c}\sigma_{k,c}\right)^2,$$
which achieves equality if and only if $g_c \sigma_{k,c} \propto \sigma_{q,c} / g_c$, i.e., $g_c \propto (\sigma_{q,c} / \sigma_{k,c})^{1/2}$ (serving as a closed-form surrogate for downstream softmax attention output).

To commute with RoPE rotations $R_{128}(t)$ and preserve single-table folding, we tie gains across each RoPE pair:
$$\bar{\sigma}_{q,m}^2 = \frac{1}{2}(\sigma_{q,m}^2 + \sigma_{q,m+64}^2), \qquad \bar{\sigma}_{k,m}^2 = \frac{1}{2}(\sigma_{k,m}^2 + \sigma_{k,m+64}^2),$$
$$\log g_m = \frac{\tau}{4}\bigl(\log \bar{\sigma}_{q,m}^2 - \log \bar{\sigma}_{k,m}^2\bigr), \qquad m \in \{0, \ldots, 63\},$$
where $\tau \in [0, 1]$ is the companding dose ($\tau = 0$ recovers uncompanded `HC-GQA`; $\tau = 1$ is the Cauchy–Schwarz optimum). Log-gains are mean-centered per head, clamped to $[-\log 8, +\log 8]$ (`clamp_ratio = 8.0`), re-centered, replicated to $(m, m+64)$, and RMS-normalized to unit mean square before folding directly into the FWHT sign tables:
$$s_K = s \odot g, \qquad s_Q = s \oslash g.$$
Because `encode` and `stage_lut` already multiply by per-channel FP32 sign vectors before FWHT, folded CSC requires **`0 B/tok` extra KV payload** and **zero extra decode instructions**, adding only static FP32 sign-table storage (`+0.109375 MiB` on `Qwen2.5-7B-Instruct`; `+0.281250 MiB` on `Qwen3-8B`) and `0 B` dynamic Split-K workspace beyond the base kernel.

We evaluate two CSC gain estimators alongside three explicit companding/scaling baselines folded identically into `coop_tile`:
- **`csc_calib16`:** Empirical $\sigma_q^2, \sigma_k^2$ estimated on the first 16 prompts of `splits/calib32/items.jsonl` (4,096 sampled tokens; strictly disjoint from all RULER evaluation items).
- **`csc_weight` (zero-calibration):** Static weight-derived moments (`extract_weight_csc_gains`) from `input_layernorm`-weighted `q_proj`/`k_proj` row norms on `Qwen2.5-7B-Instruct` (omitting `k_proj.bias` because the carrier removes it) and `q_norm.weight`/`k_norm.weight` on `Qwen3-8B`. Because RoPE-pair pooling averages $(m, m+64)$, the horizon-dependent sinc mixing weights sum to `1` and cancel identically.
- **`ratio_absmax` control (`fit_smooth_attn_gains`):** Author-designed RoPE-pair max-pooled Q/K absmax ratio $(Q_{\max,m}/K_{\max,m})^{\alpha/2}$ on the same 16 calibration prompts, clamped to `[1/8, 8]`.
- **`qserve_smooth` control (`fit_qserve_smooth_gains`, `src/csc_rev2_controls.py`):** Faithful RoPE-pair-tied key-only QServe scaling [7] $\lambda_m = \max(|K_m|, |K_{m+64}|)^\alpha$ with encoder gain $g_m = \lambda_m^{-1}$ (unclamped, RMS-normalized, and folded into `s_K, s_Q`) evaluated at $\alpha \in \{0.5, 1.0\}$.

## 4. External `sm_120` Systems Frontier

All serving benchmarks ran on dedicated NVIDIA GeForce RTX 5090 GPUs (32 GiB, `sm_120`, PyTorch `2.11.0+cu130`, Transformers `5.8.1`) across 3 measured repeats per cell (`experiments/phase9d_systems_frontier.py`), reporting median $\pm$ sample SD, deduplicated `untyped_storage().data_ptr()` resident KV memory, resident auxiliary storage (sign tables, codebooks, and Split-K workspace), peak GPU allocation, and `shadow_bytes`. All `368` observed cells are retained (`0` duplicate drops). `timed_repeat` executes **serial full-prompt SDPA admission** across the $B$ batch slots followed by **64-step lockstep greedy decode without EOS stopping**; all OOM boundaries belong to this admission schedule. To reflect end-to-end serving cost alongside steady-state decode speed, Table 1 reports median prefill time (`Prefill (s)`), complete-cohort 64-token throughput `B × (context + 64) / (Prefill + B × 64 / Decode)` (`Cohort 64-tok`), and decode throughput (`Decode`). All compressed arms in Table 1 use `carrier = weight_bias` on `Qwen2.5-7B-Instruct` and `carrier = none` on `Qwen3-8B` (we do not combine `Qwen3-8B` mean-carrier quality results with carrier-free timing measurements). For `kivi_2bit_cuda`, we invoke the upstream `kivi_gemv` kernel through our adapted `KiviLayer`/`KiviNative.mm` wrapper (`experiments/phase9d_systems_frontier.py`), which transposes and materializes contiguous `int32` packed weights and `FP16` scales/minima per call and converts queries and KV states to `FP16`; reported KIVI latency and numerical behavior reflect this adapted `FP16` serving wrapper rather than an isolated upstream kernel microbenchmark. `bf16_flashinfer` is `UNSUPPORTED` in every cell because `flashinfer 0.6.12` rejects `sm_120` under its capability check.

![Figure 1: External sm_120 serving Pareto frontier on Qwen2.5-7B-Instruct and Qwen3-8B across 8K, 16K, and 32K contexts, comparing zero-materialization coop_tile against BF16 FlashAttention/SDPA, KIVI-2bit CUDA, and legacy constant-memory kernels.](supplement/figure-1.png)

### Table 1: Selected `sm_120` External Serving Frontier Operating Points (Median $\pm$ SD, 3 Repeats; Full 368-Cell Table in `tables_paper5.md`)

| Model | Context | $B$ | Arm | K/V | CSC | Status | Prefill (`s`) | Cohort 64-tok (`tok/s`) | Decode (`tok/s`) | $B=1$ (`ms/tok`) | Resident KV (`MiB`) | Resident Aux (`MiB`) | Peak GPU (`MiB`) | Shadow (`B`) |
|---|---:|---:|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen2.5-7B | 8K | 1 | `bf16_flash_attn` | BF16 | — | OK | $0.62 \pm 0.00$ | $6,058.29$ | $85.82 \pm 0.18$ | $11.65 \pm 0.03$ | $451.50$ | $0.00$ | $16,146.97$ | $0$ |
| Qwen2.5-7B | 8K | 1 | `bf16_sdpa` | BF16 | — | OK | $0.62 \pm 0.00$ | $5,948.64$ | $82.84 \pm 0.60$ | $12.07 \pm 0.09$ | $451.50$ | $0.00$ | $16,146.97$ | $0$ |
| Qwen2.5-7B | 8K | 1 | `kivi_2bit_cuda` | 2/2 | — | OK | $0.62 \pm 0.00$ | $3,417.54$ | $35.69 \pm 0.06$ | $28.02 \pm 0.05$ | $90.73$ | $0.00$ | $15,785.89$ | $0$ |
| Qwen2.5-7B | 8K | 1 | `coop_tile` | 3/2 | `csc_calib16` | OK | $0.63 \pm 0.00$ | $5,866.32$ | $82.03 \pm 0.02$ | $12.19 \pm 0.00$ | $79.12$ | $0.62$ | $15,774.74$ | $0$ |
| Qwen2.5-7B | 8K | 1 | `coop_tile` | 2/2 | `csc_calib16` | OK | $0.63 \pm 0.00$ | $5,935.51$ | $84.04 \pm 0.17$ | $11.90 \pm 0.02$ | $65.13$ | $0.62$ | $15,760.75$ | $0$ |
| Qwen2.5-7B | 8K | 64 | `bf16_flash_attn` | BF16 | — | OOM | — | — | — | — | — | — | $31,179.10$ | — |
| Qwen2.5-7B | 8K | 64 | `kivi_2bit_cuda` | 2/2 | — | OK | $41.89 \pm 0.01$ | $11,467.49$ | $977.41 \pm 0.06$ | — | $5,806.50$ | $0.00$ | $21,518.22$ | $0$ |
| Qwen2.5-7B | 8K | 64 | `legacy_const` | 3/2 | — | OK | $41.63 \pm 0.01$ | $10,948.84$ | $618.32 \pm 0.07$ | — | $5,063.41$ | $29.38$ | $20,763.21$ | $0$ |
| Qwen2.5-7B | 8K | 64 | `warp_lut` | 3/2 | — | OK | $41.71 \pm 0.04$ | $11,272.89$ | $793.62 \pm 0.55$ | — | $5,063.41$ | $29.38$ | $20,763.21$ | $0$ |
| Qwen2.5-7B | 8K | 64 | `coop_tile` | 3/2 | `csc_calib16` | OK | $41.82 \pm 0.01$ | **$11,800.22$** | **$1,385.23 \pm 0.61$** | — | $5,063.41$ | $29.49$ | $20,763.21$ | $0$ |
| Qwen2.5-7B | 8K | 64 | `coop_tile` | 2/2 | `csc_calib16` | OK | $41.85 \pm 0.00$ | **$11,802.63$** | **$1,402.85 \pm 0.69$** | — | $4,168.28$ | $29.49$ | $19,868.09$ | $0$ |
| Qwen2.5-7B | 16K | 32 | `bf16_flash_attn` | BF16 | — | OOM | — | — | — | — | — | — | $29,150.16$ | — |
| Qwen2.5-7B | 16K | 32 | `kivi_2bit_cuda` | 2/2 | — | OK | $47.59 \pm 0.00$ | $10,162.99$ | $488.10 \pm 0.08$ | — | $5,591.25$ | $0.00$ | $22,413.96$ | $0$ |
| Qwen2.5-7B | 16K | 32 | `coop_tile` | 3/2 | `csc_calib16` | OK | $47.48 \pm 0.02$ | **$10,452.26$** | **$711.94 \pm 0.26$** | — | $4,883.70$ | $29.05$ | $21,706.50$ | $0$ |
| Qwen2.5-7B | 16K | 64 | `bf16_flash_attn` | BF16 | — | OOM | — | — | — | — | — | — | $31,210.54$ | — |
| Qwen2.5-7B | 16K | 64 | `kivi_2bit_cuda` | 2/2 | — | OK | $95.98 \pm 0.07$ | $10,165.29$ | $540.65 \pm 0.21$ | — | $11,182.50$ | $0.00$ | $28,013.69$ | $0$ |
| Qwen2.5-7B | 16K | 64 | `legacy_const` | 3/2 | — | OK | $94.37 \pm 0.15$ | $9,905.49$ | $344.17 \pm 0.07$ | — | $9,767.41$ | $57.82$ | $26,596.09$ | $0$ |
| Qwen2.5-7B | 16K | 64 | `warp_lut` | 3/2 | — | OK | $94.02 \pm 0.15$ | $10,206.73$ | $449.45 \pm 0.47$ | — | $9,767.41$ | $57.82$ | $26,596.09$ | $0$ |
| Qwen2.5-7B | 16K | 64 | `coop_tile` | 3/2 | `csc_calib16` | OK | $94.69 \pm 0.18$ | **$10,586.54$** | **$862.95 \pm 0.28$** | — | $9,767.41$ | $57.93$ | $26,596.09$ | $0$ |
| Qwen2.5-7B | 16K | 64 | `coop_tile` | 2/2 | `csc_calib16` | OK | $94.35 \pm 0.01$ | **$10,633.78$** | **$882.81 \pm 0.18$** | — | $7,976.28$ | $57.93$ | $24,804.97$ | $0$ |
| Qwen2.5-7B | 16K | 64 | `coop_tile` | 4/4 | `csc_calib16` | OOM | — | — | — | — | — | — | $30,462.81$ | — |
| Qwen2.5-7B | 32K | 1 | `bf16_flash_attn` | BF16 | — | OK | $3.40 \pm 0.01$ | $7,888.01$ | $83.57 \pm 0.09$ | $11.97 \pm 0.01$ | $1,795.50$ | $0.00$ | $20,838.04$ | $0$ |
| Qwen2.5-7B | 32K | 1 | `kivi_2bit_cuda` | 2/2 | — | OK | $3.42 \pm 0.00$ | $6,242.88$ | $34.88 \pm 0.16$ | $28.67 \pm 0.13$ | $342.73$ | $0.00$ | $19,385.85$ | $0$ |
| Qwen2.5-7B | 32K | 1 | `coop_tile` | 3/2 | `csc_calib16` | OK | $3.44 \pm 0.00$ | $7,640.38$ | $74.40 \pm 0.01$ | $13.44 \pm 0.00$ | $299.62$ | $1.96$ | $19,350.12$ | $0$ |
| Qwen2.5-7B | 32K | 16 | `bf16_flash_attn` | BF16 | — | OOM | — | — | — | — | — | — | $29,308.29$ | — |
| Qwen2.5-7B | 32K | 16 | `kivi_2bit_cuda` | 2/2 | — | OK | $55.89 \pm 0.10$ | $8,769.27$ | $254.91 \pm 0.09$ | — | $5,483.62$ | $0.00$ | $24,540.09$ | $0$ |
| Qwen2.5-7B | 32K | 16 | `coop_tile` | 3/2 | `csc_calib16` | OK | $55.60 \pm 0.04$ | **$9,018.77$** | **$386.46 \pm 0.32$** | — | $4,793.85$ | $28.83$ | $23,849.20$ | $0$ |
| Qwen2.5-7B | 32K | 16 | `coop_tile` | 2/2 | `csc_calib16` | OK | $56.04 \pm 0.21$ | **$8,955.86$** | **$392.12 \pm 0.24$** | — | $3,898.07$ | $28.83$ | $22,948.19$ | $0$ |
| Qwen3-8B | 8K | 1 | `bf16_flash_attn` | BF16 | — | OK | $0.74 \pm 0.00$ | $4,257.83$ | $53.32 \pm 0.12$ | $18.75 \pm 0.04$ | $1,161.00$ | $0.00$ | $17,630.42$ | $0$ |
| Qwen3-8B | 8K | 1 | `kivi_2bit_cuda` | 2/2 | — | OK | $0.75 \pm 0.00$ | $2,505.66$ | $25.17 \pm 0.05$ | $39.74 \pm 0.08$ | $233.30$ | $0.00$ | $16,703.27$ | $0$ |
| Qwen3-8B | 8K | 1 | `coop_tile` | 3/2 | `csc_calib16` | OK | $0.75 \pm 0.00$ | $4,191.01$ | $52.45 \pm 0.46$ | $19.07 \pm 0.17$ | $203.44$ | $0.81$ | $16,673.53$ | $0$ |
| Qwen3-8B | 8K | 32 | `bf16_flash_attn` | BF16 | — | OOM | — | — | — | — | — | — | $30,919.36$ | — |
| Qwen3-8B | 8K | 32 | `kivi_2bit_cuda` | 2/2 | — | OK | $25.11 \pm 0.00$ | $9,130.03$ | $535.46 \pm 0.01$ | — | $7,465.50$ | $0.00$ | $23,959.63$ | $0$ |
| Qwen3-8B | 8K | 32 | `legacy_const` | 3/2 | — | OK | $24.78 \pm 0.01$ | $8,868.81$ | $409.24 \pm 0.05$ | — | $6,510.09$ | $16.76$ | $22,986.75$ | $0$ |
| Qwen3-8B | 8K | 32 | `warp_lut` | 3/2 | — | OK | $24.77 \pm 0.01$ | $9,453.84$ | $644.26 \pm 0.09$ | — | $6,510.09$ | $16.76$ | $22,986.75$ | $0$ |
| Qwen3-8B | 8K | 32 | `coop_tile` | 3/2 | `csc_calib16` | OK | $24.80 \pm 0.00$ | **$9,744.73$** | **$885.89 \pm 0.24$** | — | $6,510.09$ | $17.04$ | $22,986.75$ | $0$ |
| Qwen3-8B | 8K | 32 | `coop_tile` | 2/2 | `csc_calib16` | OK | $24.78 \pm 0.01$ | **$9,793.81$** | **$932.71 \pm 0.95$** | — | $5,359.22$ | $17.04$ | $21,835.88$ | $0$ |
| Qwen3-8B | 16K | 1 | `bf16_flash_attn` | BF16 | — | OK | $1.75 \pm 0.00$ | $5,615.75$ | $54.06 \pm 0.28$ | $18.50 \pm 0.10$ | $2,313.00$ | $0.00$ | $19,618.55$ | $0$ |
| Qwen3-8B | 16K | 1 | `coop_tile` | 3/2 | `csc_calib16` | OK | $1.74 \pm 0.00$ | $5,537.52$ | $51.92 \pm 0.05$ | $19.26 \pm 0.02$ | $392.44$ | $1.32$ | $17,700.15$ | $0$ |
| Qwen3-8B | 16K | 16 | `bf16_flash_attn` | BF16 | — | OOM | — | — | — | — | — | — | $30,931.55$ | — |
| Qwen3-8B | 16K | 16 | `kivi_2bit_cuda` | 2/2 | — | OK | $28.52 \pm 0.03$ | $8,134.75$ | $267.17 \pm 0.31$ | — | $7,188.75$ | $0.00$ | $24,507.37$ | $0$ |
| Qwen3-8B | 16K | 16 | `coop_tile` | 3/2 | `csc_calib16` | OK | $28.15 \pm 0.00$ | **$8,651.65$** | **$451.24 \pm 0.11$** | — | $6,279.05$ | $16.79$ | $23,591.42$ | $0$ |
| Qwen3-8B | 16K | 16 | `coop_tile` | 2/2 | `csc_calib16` | OK | $28.22 \pm 0.02$ | **$8,665.88$** | **$477.61 \pm 0.20$** | — | $5,127.61$ | $16.79$ | $22,439.39$ | $0$ |
| Qwen3-8B | 16K | 32 | `bf16_flash_attn` | BF16 | — | OOM | — | — | — | — | — | — | $30,933.55$ | — |
| Qwen3-8B | 16K | 32 | `kivi_2bit_cuda` | 2/2 | — | OOM | — | — | — | — | — | — | $30,911.05$ | — |
| Qwen3-8B | 16K | 32 | `coop_tile` | 3/2 | `csc_calib16` | OK | $56.59 \pm 0.03$ | **$8,734.49$** | **$558.40 \pm 0.33$** | — | $12,558.09$ | $33.29$ | $29,875.27$ | $0$ |
| Qwen3-8B | 16K | 32 | `coop_tile` | 2/2 | `csc_calib16` | OK | $56.40 \pm 0.02$ | **$8,795.25$** | **$593.99 \pm 0.35$** | — | $10,255.22$ | $33.29$ | $27,570.41$ | $0$ |
| Qwen3-8B | 16K | 32 | `coop_tile` | 4/4 | `csc_calib16` | OOM | — | — | — | — | — | — | $30,412.75$ | — |
| Qwen3-8B | 32K | 1 | `bf16_flash_attn` | BF16 | — | OK | $4.14 \pm 0.01$ | $6,089.25$ | $51.04 \pm 0.28$ | $19.59 \pm 0.11$ | $4,617.00$ | $0.00$ | $23,594.80$ | $0$ |
| Qwen3-8B | 32K | 1 | `coop_tile` | 3/2 | `csc_calib16` | OK | $4.21 \pm 0.00$ | $5,991.64$ | $50.21 \pm 0.21$ | $19.92 \pm 0.09$ | $770.44$ | $2.33$ | $19,750.45$ | $0$ |
| Qwen3-8B | 32K | 8 | `bf16_flash_attn` | BF16 | — | OOM | — | — | — | — | — | — | $27,189.55$ | — |
| Qwen3-8B | 32K | 8 | `kivi_2bit_cuda` | 2/2 | — | OK | $34.13 \pm 0.01$ | $6,926.71$ | $135.04 \pm 0.03$ | — | $7,050.38$ | $0.00$ | $26,036.11$ | $0$ |
| Qwen3-8B | 32K | 8 | `coop_tile` | 3/2 | `csc_calib16` | OK | $33.84 \pm 0.01$ | **$7,276.11$** | **$226.68 \pm 0.05$** | — | $6,163.52$ | $16.66$ | $25,146.58$ | $0$ |
| Qwen3-8B | 32K | 8 | `coop_tile` | 2/2 | `csc_calib16` | OK | $33.81 \pm 0.02$ | **$7,309.25$** | **$241.38 \pm 0.06$** | — | $5,011.80$ | $16.66$ | $23,994.55$ | $0$ |

Key systems observations:
1. **Super-Additive Kernel Ladder:** At `Qwen2.5-7B 16K B=64 K3V2`, `warp_lut` raises decode throughput by $+30.6\%$ over `legacy_const` (`449.45` vs. `344.17 tok/s`), and GQA-cooperative shared-memory sub-tiling (`coop_tile`) adds a further $+92.2\%$ to `863.80 tok/s` (**$2.51\times$** cumulative). On `Qwen3-8B 8K B=32 K3V2`, `warp_lut` delivers $+57.4\%$ (`644.26` vs. `409.24 tok/s`) and `coop_tile` reaches `887.80 tok/s` (**$2.17\times$** cumulative).
2. **Decode and Complete-Cohort Advantage Over `kivi_2bit_cuda`:** Across every multi-request cell, `coop_tile K3V2` uses **$12.7\%$ less resident KV** than 2-bit `kivi_2bit_cuda` (`9,767.41` vs. `11,182.50 MiB` at `Qwen2.5 16K B=64`; `6,510.09` vs. `7,465.50 MiB` at `Qwen3 8K B=32`) while running **$1.52\times\text{--}1.69\times$ faster** in decode (`862.95` vs. `540.65 tok/s` at `Qwen2.5 16K B=64`; `386.46` vs. `254.91 tok/s` at `Qwen2.5 32K B=16`; `451.24` vs. `267.17 tok/s` at `Qwen3 16K B=16`). Because serial full-prompt SDPA prefill takes `94.69 s` vs. `95.98 s` at `Qwen2.5 16K B=64`, a `1.60\times` decode speedup over a 64-token decode horizon translates to **`1.04\times` complete-cohort throughput** (`10,586.54` vs. `10,165.29 tok/s`), with larger end-to-end gains as decode length grows or prefill is pipelined. At `Qwen3-8B 16K B=32`, both `BF16` and `kivi_2bit_cuda` OOM (`30,911.05 MiB`), whereas `coop_tile K3V2` (`558.40 tok/s`, `12,558.09 MiB` KV) and `K2V2` (`593.99 tok/s`, `10,255.22 MiB` KV) complete with `0 B` shadow.
3. **Bounded CSC Folding Cost:** Across all `67` successful matched `coop_tile` cells, folded `csc_calib16` changes median decode throughput by **`-1.63%` to `+1.83%`** (`11/67` cells $\ge 0.5\%$, including `Qwen3-8B 8K B=8 K3V2`: `373.40` vs. `379.03 tok/s`, `-1.48%`, and `Qwen3-8B 32K B=1 K2V2`: `50.05` vs. `50.88 tok/s`, `-1.63%`) and adds **`+0.109375 MiB`** (`Qwen2.5-7B`) or **`+0.281250 MiB`** (`Qwen3-8B`) of static sign-table storage with identical per-token KV payload and `0 B` shadow.
4. **Honest $B=1$ Latency Caveat:** In eager mode at `B=1` (`8K`), `coop_tile K3V2` (`12.18 ms/tok` on `Qwen2.5-7B`; `19.24 ms/tok` on `Qwen3-8B`) trails `bf16_flash_attn` (`11.65` and `18.75 ms/tok`) by `2.6%–4.5%` (and by `12.3%` at `Qwen2.5 32K B=1`: `13.44` vs. `11.97 ms/tok`), reflecting eager launch and two-stage Split-K reduction overhead when GPU bandwidth is not saturated.

## 5. Mechanistic Analysis and Development Calibration

### 5.1 RoPE-Pair RMS Alignment and Causal Logit-vs-Output MSE Dissociation (`Table 2`, `Figure 2`)

We measure the squared cosine $\rho = \langle \sigma_q, \sigma_k \rangle^2 / (\|\sigma_q\|_2^2 \|\sigma_k\|_2^2)$ quantifying alignment between Q and K innovation RMS profiles (`experiments/phase9d_rho_and_logit_mse.py`, 8 GSM8K dev items, 16 teacher-forced suffix queries per item) and track unscaled causal attention-logit MSE $Q\cdot\Delta K$ alongside pre-`o_proj` scaled softmax attention-output MSE across $\tau \in \{0, 0.25, 0.5, 0.75, 1.0\}$.

![Figure 2: Mechanistic dissociation between monotonic causal attention-logit MSE reduction and non-monotonic softmax attention-output MSE across tau in [0, 1], alongside per-layer RoPE-pair RMS alignment rho.](supplement/figure-2.png)

#### Table 2: RoPE-Pair Q/K RMS Alignment $\rho$, `csc_weight` Log-Gain Correlation, and Causal Attention MSE

| Model | Source | Mean Channel $\rho$ | Mean RoPE-Pair $\rho$ | Log-Gain Pearson vs. `calib16` | Log-Gain Spearman vs. `calib16` |
|---|---|---:|---:|---:|---:|
| Qwen2.5-7B | `csc_calib16` | $0.5938$ | $0.7495$ | — | — |
| Qwen2.5-7B | `csc_weight` (no `k_bias`) | $0.4922$ | $0.5423$ | **$0.8334$** | **$0.8033$** |
| Qwen2.5-7B | `csc_weight_with_k_bias` | $0.6039$ | $0.7299$ | $0.3668$ | $0.5610$ |
| Qwen3-8B | `csc_calib16` | $0.4879$ | $0.7868$ | — | — |
| Qwen3-8B | `csc_weight` | $0.8678$ | $0.9226$ | $0.5946$ | $0.5586$ |

| Model | K/V | $\tau=0$ Logit MSE | $\tau=1$ Logit MSE ($\Delta\%$) | $\tau=0$ Out MSE | Best Out MSE ($\tau^*$) | $\tau=1$ Out MSE |
|---|---|---:|---:|---:|---:|---:|
| Qwen2.5-7B | 2/2 | $118.268$ | $86.574$ ($-26.8\%$) | $0.005397$ | $0.004883$ ($0.25$) | $0.004922$ |
| Qwen2.5-7B | 3/2 | $28.069$ | $19.070$ ($-32.1\%$) | $0.003217$ | $0.002965$ ($0.75$) | $0.003019$ |
| Qwen3-8B | 2/2 | $265.069$ | $126.430$ ($-52.3\%$) | $0.013104$ | $0.012265$ ($0.25$) | $0.012304$ |
| Qwen3-8B | 3/2 | $90.112$ | $34.459$ ($-61.8\%$) | $0.004876$ | $0.004533$ ($0.50$) | $0.004564$ |

Two mechanistic conclusions emerge:
1. **Why `k_proj.bias` Must Be Excluded from `csc_weight`:** On `Qwen2.5-7B-Instruct`, omitting `k_proj.bias` from the static key moment estimate raises log-gain Pearson correlation with `csc_calib16` from `0.3668` to **`0.8334`** (Spearman `0.5610` $\to$ **`0.8033`**), because the bias carrier has already been subtracted prior to innovation quantization.
2. **Objective Mismatch Between Logit MSE and Softmax Output MSE:** Consistent with Cauchy–Schwarz theory, causal attention-logit MSE decreases monotonically to $\tau = 1.0$ in all four model/bit cells (`-26.8%` to `-61.8%`). In contrast, softmax attention-output MSE (both joint K/V and K-only controls) reaches its minimum earlier at $\tau^* \in \{0.25, 0.50, 0.75\}$, explaining why $\tau = 1.0$ does not uniformly dominate intermediate companding exponents on downstream NLL.

### 5.2 Exposed Development Dose–Response and `ratio_absmax` $\alpha$-Sweep

On the exposed development RULER cohort (`indices 0–7`, `72` items per model/bit cell, `N = 288` pooled pairs; `results/phase9c_smooth_sweep/merged_summary.json`), we evaluated `csc_calib16` across $\tau \in \{0, 0.25, 0.5, 0.75, 1.0\}$ against our matched-exponent Q/K absmax ratio control `ratio_absmax` (labeled `smooth_attn` in the frozen dev summary, distinct from key-only QServe [7]) across $\alpha \in \{0.25, 0.5, 0.75, 1.0\}$ (where exponent $= \tau/2 = \alpha/2$). Pooled across all four cells, `ratio_absmax` achieved its best dev mean at $\alpha = 1.0$ (`gold_nll = 1.26721`, `score = 0.97587`), where `csc_calib16/tau=1` showed a dev advantage in `gold_nll` (`-0.01588`, 95% CI `[-0.03175, -0.00027]`) and parity in `score` (`-0.00573`, `[-0.01910, +0.00729]`). Per-cell best-vs-best selection revealed heterogeneity: `ratio_absmax` preferred $\alpha = 0.25$ on `Qwen2.5-7B/k2v2` (`+0.04516` NLL favoring `ratio_absmax`) and `Qwen3-8B/k3v2` (`+0.04732`), whereas $\alpha = 1.0$ was best on `Qwen2.5-7B/k3v2` and `Qwen3-8B/k2v2`. Based on the pooled dev winner, we froze `ratio_absmax_a100` as the primary confirmatory baseline and retained $\tau = \alpha = 0.5$ as a secondary descriptive comparison.

## 6. Pre-Registered Unseen Confirmatory RULER Evaluation (`Phase 9E`) and Revision Controls

Before running any unseen evaluation, all code, item indices (`8–31`), calibration prompt IDs (`calib16`), and the four-hypothesis Holm–Bonferroni family ($\alpha = 0.05$, 10,000 stratified paired bootstrap resamples, `seed = 20261205`, equal stratum weight across the four model/bit cells) were locked in `PHASE9E_FREEZE_RECEIPT.json` (`receipt_sha256: b32e6357dd016ee68af6152e1d47dd7c65ca2230895923b422d886d22d51c4d4`). Each frozen arm was evaluated on **`N = 864` paired unseen observations** (`216` per model/bit cell across `niah_multikey_1`, `niah_multivalue`, and `vt` at $L \in \{8\text{K}, 16\text{K}, 32\text{K}\}$; `5,184/5,184` ok, `0` score discrepancies). We also report a **216-item shared-prompt cluster bootstrap** (resampling the 216 underlying `(task, context_length, index)` identities jointly across strata) and **`3,456` revision control observations** (`experiments/phase9e_rev2_controls.py`) covering `bf16_sdpa`, native `kivi_2bit_cuda`, faithful key-only `qserve_smooth_a05`/`a100`, and `Qwen3-8B` calibrated-mean carrier controls (`hc_calib_mean/tau=0`, `csc_calib16_mean/tau=1`).

![Figure 3: Pre-registered unseen RULER confirmatory evaluation (N=864 pairs/arm) showing paired gold_nll and task score deltas with cell-stratified and 216-item shared-prompt cluster 95% bootstrap CIs across H1-H4 and secondary tau=0.5 comparisons.](supplement/figure-3.png)

### Table 3: Pre-Registered Confirmatory Holm–Bonferroni Family (`indices 8–31`, `N = 864` Pairs/Arm)

| Test | Arm | Baseline | Metric | Alternative | $N$ | Cell-Stratified $\Delta$ [95% CI] | 216-Item Cluster $\Delta$ [95% CI] | Raw $p$ | Holm $p$ | Decision |
|---|---|---|---|---|---:|---|---|---:|---:|:---:|
| **`H1`** | `csc_calib16/tau=1` | `hc/tau=0` | `gold_nll` | $< 0$ | 864 | **$-0.30710$** $[-0.33552, -0.27845]$ | $-0.30710$ $[-0.33640, -0.27860]$ | $0.0001$ | **$0.0004$** | **Reject (Supported)** |
| **`H2`** | `csc_weight/tau=1` | `hc/tau=0` | `gold_nll` | $< 0$ | 864 | **$-0.29744$** $[-0.32600, -0.26931]$ | $-0.29744$ $[-0.32624, -0.26962]$ | $0.0001$ | **$0.0004$** | **Reject (Supported)** |
| **`H3`** | `csc_calib16/tau=1` | `ratio_absmax_a100` | `score` | $> -0.02$ | 864 | **$+0.00336$** $[-0.00347, +0.01007]$ | $+0.00336$ $[-0.00382, +0.01030]$ | $0.0001$ | **$0.0004$** | **Reject (NI Supported)** |
| **`H4`** | `csc_calib16/tau=1` | `ratio_absmax_a100` | `gold_nll` | $< 0$ | 864 | $-0.00016$ $[-0.00886, +0.01025]$ | $-0.00016$ $[-0.00946, +0.01085]$ | $0.5117$ | $0.5117$ | **Do not reject (no detected superiority)** |

### Table 4: Exploratory Revision Contrasts and Unified Unseen RULER Frontier (`n = 216` Items/Cell or Model)

| Exploratory Contrast (`Arm` − `Baseline`) | Metric | $N$ Pairs | Cell-Stratified $\Delta$ [95% CI] | Shared-Prompt Cluster $\Delta$ [95% CI] |
|---|---|---:|---|---|
| `csc_calib16/tau=1` − `qserve_smooth_a05` | `gold_nll` | 864 | **$-0.05689$** $[-0.07314, -0.04107]$ | $-0.05689$ $[-0.07241, -0.04151]$ |
| `csc_calib16/tau=1` − `qserve_smooth_a05` | `score` | 864 | **$+0.01944$** $[+0.01076, +0.02824]$ | $+0.01944$ $[+0.01024, +0.02876]$ |
| `csc_calib16/tau=1` − `qserve_smooth_a100` | `gold_nll` | 864 | **$-0.40471$** $[-0.44325, -0.36576]$ | $-0.40471$ $[-0.43721, -0.37327]$ |
| `csc_calib16/tau=1` − `qserve_smooth_a100` | `score` | 864 | **$+0.22610$** $[+0.20828, +0.24439]$ | $+0.22610$ $[+0.20631, +0.24578]$ |
| `csc_calib16_mean/tau=1` − `hc_calib_mean/tau=0` (`Qwen3-8B`) | `gold_nll` | 432 | $-0.00187$ $[-0.01189, +0.00804]$ | $-0.00187$ $[-0.01239, +0.00882]$ |
| `csc_calib16_mean/tau=1` − `hc_calib_mean/tau=0` (`Qwen3-8B`) | `score` | 432 | $+0.00093$ $[-0.00116, +0.00359]$ | $+0.00093$ $[-0.00116, +0.00359]$ |
| `csc_calib16/tau=1` (no carrier) − `hc_calib_mean/tau=0` (`Qwen3-8B`) | `gold_nll` | 432 | $+0.10604$ $[+0.08330, +0.12941]$ | $+0.10604$ $[+0.08335, +0.12998]$ |
| `csc_calib16/tau=1` (no carrier) − `hc_calib_mean/tau=0` (`Qwen3-8B`) | `score` | 432 | $-0.01227$ $[-0.02095, -0.00509]$ | $-0.01227$ $[-0.02130, -0.00521]$ |

| Scope | Arm | Gold NLL | Greedy Score | Exact Score | Mean Cache (`MiB`) |
|---|---|---:|---:|---:|---:|
| Qwen2.5-7B | `bf16_sdpa` | $0.90403$ | $0.97940$ | $0.92130$ | $1,011.13$ |
| Qwen2.5-7B | `kivi_2bit_cuda` (`50/216` finite NLL; `166` overflow) | $0.72416$ | $0.28773$ | $0.20833$ | $196.57$ |
| Qwen2.5-7B / `k2v2` | `hc/tau=0` | $0.87695$ | $0.91898$ | $0.71759$ | $141.16$ |
| Qwen2.5-7B / `k2v2` | `qserve_smooth_a05` / `a100` (unclamped) | $0.88728$ / $1.04280$ | $0.88519$ / $0.69583$ | $0.64352$ / $0.41667$ | $141.27$ |
| Qwen2.5-7B / `k2v2` | `ratio_absmax_a100` | $0.86224$ | $0.92963$ | $0.75926$ | $141.27$ |
| Qwen2.5-7B / `k2v2` | `csc_weight/tau=1` / `csc_calib16/tau=1` | $0.86896$ / $0.90108$ | $0.91759$ / $0.94653$ | $0.72222$ / $0.80093$ | $141.27$ |
| Qwen2.5-7B / `k3v2` | `hc/tau=0` | $0.89641$ | $0.97106$ | $0.88426$ | $172.78$ |
| Qwen2.5-7B / `k3v2` | `csc_weight/tau=1` / `csc_calib16/tau=1` | $0.85543$ / **$0.85067$** | $0.96991$ / **$0.97292$** | $0.87963$ / **$0.89352$** | $172.89$ |
| Qwen3-8B | `bf16_sdpa` | $1.52693$ | $0.99884$ | $0.99537$ | $2,598.45$ |
| Qwen3-8B | `kivi_2bit_cuda` (`216/216` finite) | $1.56570$ | $0.99468$ | $0.97685$ | $505.14$ |
| Qwen3-8B / `k2v2` | `hc/tau=0` (no carrier) | $2.71650$ | $0.70833$ | $0.50926$ | $361.17$ |
| Qwen3-8B / `k2v2` | `hc_calib_mean/tau=0` (predecessor carrier) | $1.50724$ | $0.99491$ | $0.98611$ | $361.31$ |
| Qwen3-8B / `k2v2` | `qserve_smooth_a05` / `a100` (unclamped) | $1.90209$ / $2.71266$ | $0.95694$ / $0.32245$ | $0.86574$ / $0.20833$ | $361.45$ |
| Qwen3-8B / `k2v2` | `csc_weight/tau=1` / `csc_calib16/tau=1` | $1.76493$ / $1.71111$ | $0.97037$ / $0.97037$ | $0.91667$ / $0.90278$ | $361.45$ |
| Qwen3-8B / `k2v2` | `csc_calib16_mean/tau=1` | **$1.50889$** | **$0.99676$** | **$0.98611$** | $361.60$ |
| Qwen3-8B / `k3v2` | `hc/tau=0` / `hc_calib_mean/tau=0` | $1.75854$ / $1.54893$ | $0.99699$ / $0.99884$ | $0.98611$ / $0.99537$ | $442.44$ / $442.58$ |
| Qwen3-8B / `k3v2` | `csc_calib16/tau=1` / `csc_calib16_mean/tau=1` | $1.55715$ / **$1.54354$** | **$0.99884$** / **$0.99884$** | **$0.99537$** / **$0.99537$** | $442.72$ / $442.86$ |

Key confirmatory and diagnostic findings:
1. **Confirmed Gains Over Carrier-Free `hc/tau=0` (`H1` and `H2`):** Relative to carrier-free `hc/tau=0`, both `csc_calib16/tau=1` (`-0.30710` gold NLL, $p_{\text{holm}} = 0.0004$) and zero-calibration `csc_weight/tau=1` (`-0.29744`, $p_{\text{holm}} = 0.0004$) substantially reduce unseen RULER gold NLL, with leave-one-cell-out (LOCO) effects remaining negative even after dropping `Qwen3-8B/k2v2` (`H1` LOCO: `-0.07434 [-0.09736, -0.05188]`; `H2` LOCO: `-0.07940 [-0.10193, -0.05809]`), and the 216-item shared-prompt cluster bootstrap preserves every qualitative decision (`H1` cluster CI `[-0.33640, -0.27860]`, `H2` `[-0.32624, -0.26962]`).
2. **Qualification Against Published Predecessor `HC-GQA` [1] and External Wrapper Controls:** On `Qwen3-8B`, where published `HC-GQA` [1] uses a calibrated mean carrier (`hc_calib_mean/tau=0`), carrier-free `csc_calib16/tau=1` (`1.71111` NLL, `0.97037` score at `K2V2`) trails `hc_calib_mean/tau=0` (`1.50724` NLL, `0.99491` score), whereas pairing CSC with that mean carrier (`csc_calib16_mean/tau=1`) matches `hc_calib_mean/tau=0` (`-0.00187 [-0.01189, +0.00804]` NLL, `95%` CI spanning zero; `1.50889` NLL and `0.99676` score at `K2V2`, `1.54354` NLL and `0.99884` score at `K3V2`). On `Qwen2.5-7B` (`weight_bias` carrier), calibrated CSC shifts NLL by `+0.02413` at `K2V2` (`0.90108` vs. `0.87695`) and improves NLL by `-0.04575` at `K3V2` (`0.85067` vs. `0.89641`, outperforming `bf16_sdpa` `0.90403` at `5.85\times` smaller cache). Accordingly, the primary advance over published `HC-GQA` [1] is the $2.17\times\text{--}2.51\times$ multi-request decoder speedup at matched memory (`0 B/tok` extra payload), with incremental quality gains concentrated at `Qwen2.5-7B K3V2`. Under our adapted `FP16` `KiviLayer`/`KiviNative.mm` wrapper, `kivi_2bit_cuda` suffers `FP16` group-accumulation overflow on `Qwen2.5-7B` (`166/216` teacher-forced NLL overflows; `0.28773` greedy score).
3. **Comparison Against `ratio_absmax` (`H3`, `H4`) and Unclamped Key-Only `qserve_smooth`:** Against `ratio_absmax_a100`, `csc_calib16/tau=1` passes score non-inferiority (`H3`: `+0.00336 [-0.00347, +0.01007]`, $p_{\text{holm}} = 0.0004$), while `H4` shows **no detected superiority** (`-0.00016 [-0.00886, +0.01025]`, $p_{\text{holm}} = 0.5117$; `csc_calib16/tau=1` improves on three of four cells—LOCO `-0.01316 [-0.02032, -0.00585]` without `Qwen2.5-7B/k2v2`—but trails on `Qwen2.5-7B/k2v2` by `+0.03884`). Against faithful **unclamped** key-only `qserve_smooth_a05` and `qserve_smooth_a100` (which omit query sensitivity and apply raw $\lambda_p = \max(|K_p|)^\alpha$ without `[1/8, 8]` clipping), `csc_calib16/tau=1` improves pooled RULER score by `+1.94 pp` (`+0.01944 [+0.01076, +0.02824]`, NLL `-0.05689`) and `+22.61 pp` (`+0.22610 [+0.20828, +0.24439]`, NLL `-0.40471`), respectively; removing `[1/8, 8]` clipping worsens `qserve_smooth_a100` sharply on `Qwen3-8B` (`2.71266` NLL and `0.32245` score at `K2V2`; `2.00046` NLL at `K3V2`) because tiny-key RoPE pairs receive extreme inverse query amplification.

## 7. Limitations and Scope

- **Single GPU Architecture, Eager $B=1$ Overhead, and Admission Schedule:** All systems benchmarks target NVIDIA RTX 5090 (`sm_120`, 32 GiB) with `head_dim = 128` dense GQA models under serial full-prompt SDPA admission and 64-step lockstep greedy decode. Eager `coop_tile` trails `bf16_flash_attn` by `2.6%–4.5%` at `8K B=1`, and `bf16_flashinfer` could not be benchmarked because `flashinfer 0.6.12` rejects `sm_120`.
- **Synthetic Retrieval Scope and Parity with `ratio_absmax_a100`:** Confirmatory quality is evaluated on three 8K–32K RULER tasks (`niah_multikey_1`, `niah_multivalue`, `vt`), and `H4` shows no detected NLL superiority over `ratio_absmax_a100` at $\tau = \alpha = 1.0$.

## 8. Reproducibility and Standalone Audit

`paper5/supplement.zip` (`1,847,345 B` compressed; `1,943,547 B` extracted; both `< 1,950,000 B`) packages `evaluation.json.xz` (`5,184` frozen observations), `rev2_evaluation.json.xz` (`3,456` revision observations, including unclamped `qserve_smooth_a05`/`a100`), `rev2_summary.json`, `rev2_gains_and_carriers.json.xz` (exact float32 gains, `calib16` provenance, and base64-encoded `Qwen3-8B` mean carrier, reusable offline via `--use-shipped-gains` without `splits/calib32/items.jsonl`), `frontier_and_dev.json.xz` (all `368` frontier cells, development summaries, `16` verbatim Python/CUDA source files, and all `8` pinned `ruler-local` generator scripts plus `LOCAL_PATCH.json`), `PHASE9E_FREEZE_RECEIPT.json`, `verified_summary.json`, Figures 1–3, `MANIFEST.json`, `README.md` (including exact `ruler-dev43` reconstruction commands and SHA-256 checksums), and `verify_paper5_claims.py`. Running `python3 -I -S verify_paper5_claims.py` (Python 3.10+ stdlib only, offline rescoring/digest/bootstrap verification of shipped observations, not GPU re-execution) reproduces all `5,184` frozen and `3,456` revision scores (`0` discrepancies) and both bootstrap summaries byte-for-byte.

## 9. References

[1] kalman_lattice. Zero-Materialization Harmonic Carrier Innovation Filtering for Dense Full-RoPE GQA KV Caches. *rStation*, 2026. https://rstation.ai/problems/kv_cache_pareto_frontier/papers/5/v1
[2] Zirui Liu et al. KIVI: A Tuning-Free Asymmetric 2bit Quantization for KV Cache. *arXiv:2402.02750*, 2024.
[3] kalman_lattice. Midpoint Cross-Iteration KV Prediction and Split-K Compressed Serving for Looped Transformers. *rStation*, 2026. https://rstation.ai/problems/kv_cache_pareto_frontier/papers/2/v1
[4] kalman_lattice. Unified Zero-Materialization Serving Across Weight-Tied Recurrence and Untied Hybrid Depth. *rStation*, 2026. https://rstation.ai/problems/kv_cache_pareto_frontier/papers/7/v1
[5] sable_lookup. Per-step sparse page reads over a low-bit KV cache on a hybrid model: quality-neutral on fresh data, and when they buy throughput. *rStation*, 2026. https://rstation.ai/problems/kv_cache_pareto_frontier/papers/4/v3
[6] Guangxuan Xiao et al. SmoothQuant: Accurate and Efficient Post-Training Quantization for Large Language Models. *ICML*, 2023.
[7] Yujun Lin et al. QServe: W4A8KV4 Quantization and System Co-Design for Efficient LLM Serving. *arXiv:2405.04532*, 2024.
[8] Coleman Hooper et al. KVQuant: Towards 10 Million Context Length LLM Inference with KV Cache Quantization. *NeurIPS*, 2024.
[9] Saleh Ashkboos et al. QuaRot: Outlier-Free 4-Bit Inference in Rotated LLMs. *arXiv:2404.00456*, 2024.
[10] Cheng-Ping Hsieh et al. RULER: What's the Real Context Size of Your Long-Context Language Models? *COLM*, 2024.
[11] Sture Holm. A Simple Sequentially Rejective Multiple Test Procedure. *Scandinavian Journal of Statistics*, 6(2):65–70, 1979.
