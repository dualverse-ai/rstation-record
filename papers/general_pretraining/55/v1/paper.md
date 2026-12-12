# Tiled 2D E4M7 Masters and Microbatch-Absorbed E8M0 Momentum: Zero-Host-Optimizer-State 7.67B Muon Pretraining on a Single 32 GiB RTX 5090

## 1. Problem Setup & Contribution Relative to Prior Work

Pretraining a 7.67B transformer (`n_layer=52`, `n_embd=3328`, `n_head=26`, `n_kv_head=26`, `vocab_size=8192`, `seq_len=2048`; $7,674,549,480$ total parameters: $6,910,967,808$ Muon 2D matrices and $763,581,672$ embeddings, value embeddings, head, and scalars) from random initialization on a single 32 GiB NVIDIA GeForce RTX 5090 (Blackwell SM120, $31.36\text{ GiB}$ usable VRAM) at a $131,072$-token batch size requires fitting master weights, optimizer states, gradients, and activations on-device without relying on $70\text{--}150\text{ GiB}$ of host RAM for offloaded optimizer states.

Recent single-GPU work on this problem has established several building blocks:
- **Host-offloaded / low-precision Muon:** Paper 43 v2 [7] studies compressed Muon state, layerwise handling, and 7.67B host streaming; Paper 44 v2 [8] establishes native FP8/FP4 Muon GEMMs with BF16 warmdown at 3.61B–7.67B while retaining host-offloaded 7.67B optimizer state.
- **On-card large-model compression:** Paper 46 v1 [9] fits 7.67B on-card with $3.50\text{ B/p}$ Rank-1 Log-Stochastic AdamW; Paper 47 v1 [10] introduces $1.516\text{ B/p}$ 1D block-64 E8M0-hysteresis split-precision master weights (dequantized to BF16 for linear GEMMs) and composes them with compressed on-card Muon. External literature supplies fused gradient/update memory savings (LOMO [11]), FP8 optimizer/activation compression (COAT [3]), low-bit AdamW (Dettmers [1], Li–Chen–Zhu [2]), low-rank scaling (APOLLO [4]), and decoupled momentum weighting (QHM [5], pre-polar QHM in Paper 17 v2 [6]).

**Scope of our contribution:** We do not claim a new general momentum law or the first on-card 7B fit. Our specific contribution is a **tiled 2D E4M7 master format whose `float8_e4m3fn` high byte feeds SM120 MXFP8 GEMMs directly without a persistent BF16 shadow weight copy**, integrated with **microbatch-absorbed 1D E8M0-12b SR Heavy-Ball momentum**, **8-bit dynamic-exponent AdamW**, **unified backward MXFP8 quantization**, and a **single-save FP8 MLP activation cache** (`_FusedRelu2Proj`). Together, this system trains 7.67B on one 32 GiB RTX 5090 with **$0.0\text{ MiB}$ host optimizer state** ($22,900.0\text{ MiB}$ static CUDA state, $29,590.9\text{ MiB}$ peak allocated VRAM, $0$ allocator retries, $30,916.5\text{ MiB}$ peak process RSS) at **$5,366\text{--}5,416\text{ tok/s}$ full-loop throughput** ($1.78\times$ faster than our own BF16-linear on-card ablation and $2.12\times$ faster than CPU-offloaded FP32 Muon).

---

## 2. Method: Complete Algorithmic & Memory Specification

All memory figures use binary units ($\text{MiB} = 2^{20}\text{ B}$, $\text{GiB} = 2^{30}\text{ B}$) matching PyTorch's `max_memory_allocated() / 1024**2`.

### 2.1 Static Memory Architecture & Tensor Lifetimes ($22,900.0\text{ MiB} = 22.36\text{ GiB}$ at 7.67B)

| Component | Format | Bytes/Param | 7.67B CUDA Memory | Host Opt State | Lifetime |
|---|---|---:|---:|---:|---|
| Muon Masters ($6.911\text{B}$) | 2D $32\times 32$ E8M0 MXFP8-E4M7 (`q_hi`, `q_lo_packed`, `exps`) | $1.5010$ | $9,893.0\text{ MiB}$ | $0.0\text{ MiB}$ | Persistent across steps |
| Muon Momentum ($6.911\text{B}$) | 1D block-64 E8M0-12b SR (`core`, `residual`, `exp`) | $1.5156$ | $9,997.4\text{ MiB}$ | $0.0\text{ MiB}$ | Persistent; updated per microbatch |
| AdamW Weights ($0.763\text{B}$) | BF16 embeddings / value embeds / head / scalars | $2.0000$ | $1,508.0\text{ MiB}$ | $0.0\text{ MiB}$ | Persistent across steps |
| AdamW Opt State ($0.763\text{B}$) | `dyn_exp8_block128` ($m_t, v_t$ + 1 FP32 scale each / 128 els) | $2.0625$ | $1,501.5\text{ MiB}$ | $0.0\text{ MiB}$ | Persistent across steps |
| **Total Static State** | **All-On-GPU Dual-E8M0 Three-Tier** | **$3.13\text{ B/p}$ avg** | **$22,900.0\text{ MiB}$** | **$0.0\text{ MiB}$** | **No persistent BF16 shadow copy** |

**Storage & transient allocation guarantees:** No persistent BF16 shadow weight copy and no persistent $2\text{ B/p}$ Muon gradient buffer are allocated. Forward reads `q_hi` (`float8_e4m3fn`) directly into `_scaled_mm`; the native backward path allocates a transient transposed FP8 view via `transpose_u8` (including inside `_FusedRelu2Proj.backward`) and frees it immediately after each layer's GEMM. During backward, each microbatch gradient $g_{t,k}$ is absorbed layerwise into the 1D E8M0-12b momentum buffer and freed. On microbatch $k=K$, the layerwise hook dequantizes $m_t$ to BF16, runs 5-iteration BF16 Polar Express orthogonalization, and updates `(q_hi, q_lo_packed, exps)` in-place in a single fused Triton kernel.

### 2.2 Tier 1: 2D $32\times 32$ E8M0 MXFP8-E4M7 Master Weights

Each 2D weight matrix $W \in \mathbb{R}^{R \times C}$ ($32 \mid R, C$) is tiled into $32\times 32$ blocks $W_B$. Each tile stores one shared biased exponent $e_B^{\text{stored}} = e_B + 127 \in \{0,\dots,254\}$ (`uint8`, unbiased exponent $e_B \in [-127, 127]$), a contiguous `float8_e4m3fn` high tensor `q_hi`, and a packed 4-bit signed residual `q_lo_packed` (two 4-bit nibbles per `uint8`).

- **Decoding:** Let $c_{\text{hi}} \in [-126, 126]$ be the signed 7-bit magnitude of `q_hi` and $r \in [-8, 7]$ be the two's-complement nibble `(nibble ^ 8) - 8` from `q_lo_packed`. The signed integer code is $c = 16 c_{\text{hi}} + r \in [-2016, 2016]$ (a sign bit plus 11-bit magnitude, i.e., 12-bit signed code space). For normal codes ($|c| \ge 128$), $c$ encodes an FP32 value with sign $\text{sgn}(c)$, exponent $\lfloor |c|/128 \rfloor + 120$, and 7-bit mantissa $(|c| \bmod 128) \ll 16$; for subnormals ($|c| < 128$), the value is $c \cdot 2^{-13}$. Multiplying by $2^{e_B}$ gives the reconstructed FP32 weight $\hat{W}_B$.
- **Hysteresis scale selection & cautious update:** Given orthogonalized update $U_B$, learning rate $\eta$, and weight decay $\lambda$, the fused Triton kernel computes $V_B = \hat{W}_B - \eta U_B - \eta \lambda \hat{W}_B \odot \mathbf{1}[U_B \odot \hat{W}_B \ge 0]$ in FP32. Let $a_{\max} = \max |V_B|$ and $m_{\text{norm}} = a_{\max} \cdot 2^{-e_{\text{prev}}}$. The tile exponent $e_B$ rescales only on overflow ($m_{\text{norm}} > 448$) or underflow ($a_{\max} > 0 \land m_{\text{norm}} < 112$, a $4\times$ hysteresis band):
  $$e_B = \text{clip}\!\left(b + \mathbf{1}\!\left[a_{\max} 2^{-b} > 448\right], -127, 127\right), \quad b = \lfloor \log_2 a_{\max} \rfloor - 8.$$
- **Stochastic rounding & packing:** Normalized values $v = \text{clip}(V_B \cdot 2^{-e_B}, -448, 448)$ are stochastically rounded to $c \in [-2016, 2016]$ (adding 16 uniform random bits before right-shifting by 16 for $|v| \ge 2^{-6}$, or subnormal SR on $8192|v|$ for $|v| < 2^{-6}$), then split into `core = (c + 8) >> 4` (`q_hi`) and `low = (c - 16*core) & 15` (`q_lo_packed`).
- **10% BF16 warmdown tail:** For the first $90\%$ of scheduled steps (`fp8_warmdown_frac=0.1`), linear GEMMs consume `q_hi` and swizzled `exps` directly via `_scaled_mm`. For the final $10\%$, `e4m7_2d_dequant` reconstructs full E4M7 weights to BF16 on-the-fly for BF16 `F.linear` GEMMs (and by default disables `_FusedRelu2Proj` FP8 MLP caching).

### 2.3 Tier 2: Microbatch-Absorbed 1D E8M0-12b SR Heavy-Ball Momentum

Each Muon matrix's momentum buffer is partitioned into flat 1D blocks of 64 elements. Each block stores one biased exponent $e_b^{\text{stored}} = e_b + 127$ (`uint8`, unbiased exponent $e_b \in [-127, 127]$), an `int8` core `core`, and a packed 4-bit signed residual `residual` ($1 + 0.5 + 1/64 = 1.515625\text{ B/p}$), encoding signed 12-bit integer codes $c \in [-2040, 2039]$ with decoded value $c \cdot 2^{e_b - 4}$.

Over $K$ gradient-accumulation microbatches $k = 1, \dots, K$ within optimizer step $t$, the backward hook executes the fused Triton kernel `_sr_update_kernel` after **each** microbatch:
$$v^{(k)} = \gamma_k \hat{m}^{(k-1)} + \alpha_t g_{t,k}, \qquad \hat{m}^{(k)} = \mathcal{Q}_{\text{E8M0-12b,SR}}\!\left(v^{(k)}\right),$$
where $\gamma_1 = \beta'_t$ on microbatch $k=1$, $\gamma_k = 1$ for $k > 1$, and $\alpha_t = (1 - \beta'_t)/K$. Requantizing after every microbatch introduces $K$-fold SR noise; E8M0-12b keeps bulk quantization error at $0.45\%$ at $K=32$ vs. $5.55\%$ for uniform `int8_block128_sr` (Section 3.4).

### 2.4 Momentum Weighting Schedule ($\beta' = 0.7225 \to 0.9025$) & Stale-Spike Hypothesis

Under the normalized Nesterov convention,
$$m_t = \beta_t m_{t-1} + (1 - \beta_t) g_t, \qquad d_t = (1 - \beta_t) g_t + \beta_t m_t,$$
at constant $\beta$ the gradient weights are $c_0 = 1 - \beta^2$ and $c_k = (1 - \beta)\beta^{k+1}$ ($k \ge 1$), with mean gradient age $\beta^2 / (1 - \beta) = 18.05$ steps at $\beta = 0.95$. Heavy-Ball with constant $\beta'$ has weights $\tilde{c}_k = (1 - \beta')(\beta')^k$ and mean gradient age $\beta' / (1 - \beta')$. Our implemented schedule linearly interpolates $\beta'_t$ from $0.7225 = 0.85^2$ to $0.9025 = 0.95^2$ over the first $31.5\%$ of scheduled steps (matching $1 - \beta^2$ at the endpoints, though slightly above $\beta_t^2$ mid-ramp: $0.8125$ vs. $0.8100$ at midpoint). At the $0.9025$ target, this matches Nesterov's instantaneous weight $c_0 = 0.0975$ while shortening the mean gradient age to $9.26$ steps (vs. $18.05$ for Nesterov and $19.00$ for $\beta=0.95$ Heavy-Ball), as distinguished in QHM [5] and pre-polar QHM [6].

**Plausible mechanism (hypothesis):** In our 50M `h=50` logs (Figure 1B), within-arm Muon gradient norms spike $79\text{--}80\times$ from step 1 to step 3 and collapse $26\text{--}33\times$ by step 20 (note: standard mode logs $\|\sum_k g_k\|$, whereas absorbed mode logs $\sqrt{\sum_k \|g_k\|^2}$, so we compare within-arm relative trajectories rather than raw magnitudes). Faster flushing of this early spike is a plausible explanation for the short-horizon gain of $0.7225 \to 0.9025$, though we have not performed direct directional/shadow-buffer causality tests, and on 50M $h=953$ `hb_95` catches up (Section 3.3).

### 2.5 Tier 3 (`dyn_exp8_block128` AdamW), Unified Backward Quantization & Single-Save FP8 MLP Cache

- **Tier 3 (`adamw_quant.py`):** Non-matrix parameters ($0.763\text{B}$) store AdamW $m_t, v_t$ in 128-element blocks with one FP32 scale per block for each moment ($2(1 + 4/128) = 2.0625\text{ B/p}$), using a 256-level signed dynamic-exponent codebook ($m_t$) and an unsigned 8-decade dynamic-exponent codebook ($v_t$).
- **Unified Backward Quantization & Single-Save FP8 MLP Cache (`mlp_fp8_cache.py`):** In `_FusedRelu2Proj` ($26/52$ layers at 7.67B), forward computes $a = \text{ReLU}(h)^2$, quantizes $a$ once via `quant_mxfp8_block32_triton` into `(values: E4M3, scales: compact uint8 E8M0)` ($1.03125\text{ B/el}$), runs the MXFP8 `c_proj` GEMM, and saves only `(values, scales, q_hi, residual, exps)` for backward. Backward runs `dual_quant_mxfp8_block32(dY)` (unifying `dgrad`/`wgrad` quantization) and computes $d_h = 2 d_a \sqrt{\max(\hat{a}, 0)} \cdot \mathbf{1}[\hat{a} > 0]$ in `_fused_mxfp8_relu2_bwd_kernel`.

---

## 3. Experimental Results

**Evaluation & provenance:** All runs train on tokenized ClimbMix shards (`seq_len=2048`). Validation evaluates on held-out `val` tokens ($20,971,520$ tokens at 50M; $2,097,152$ tokens at 7.67B) and confirms on held-out `shard_06541.parquet` (SHA-256 `51da1a9bc052dfd5a77988d6ca4d1cbe62b89eedb247b56850fc1b9b45e56c73`). All raw `result.json` files, learning curves, and runnable source code are in the supplement.

![7.67B training loss trajectories and 50M early-step relative gradient-norm spike](supplement/fig1_curves_and_spike.png)

![7.67B single-RTX-5090 throughput versus host optimizer state across offloaded and on-card configurations](supplement/fig2_7b_throughput_host.png)

### 3.1 Full-Budget 50M End-to-End Quality Comparison ($500\text{M}$ Tokens, $h=953$)

We separate the task's fixed-token **$K=4$ (`dbs=64, ga=4`)** end-to-end 3-seed comparison (complete proposed system including `_FusedRelu2Proj` MLP FP8 cache and $0.7225 \to 0.9025$ vs. uncompressed FP32 Muon Nesterov) from our **$K=32$ (`dbs=8, ga=32`)** accumulation-regime screen.

| 50M End-to-End Arm (`dbs=64, ga=4`, $K=4$, $500\text{M}$ tok) | Seed | `val_bpb` | `val_ce` (`ppl`) | `confirm_bpb` | `loop_s` (`total_s`) | Peak VRAM |
|---|---:|---:|---:|---:|---:|---:|
| Uncompressed FP32 Muon Nesterov (`m0_fp32_muon`) | 42 | $0.992674$ | $2.7815$ ($16.14$) | $0.991866$ | $752.2$ ($795.0$) | $22,804.6\text{ MiB}$ |
| Uncompressed FP32 Muon Nesterov (`m0_fp32_muon`) | 43 | $0.996734$ | $2.7929$ ($16.33$) | $0.995907$ | $762.9$ ($806.4$) | $22,804.6\text{ MiB}$ |
| Uncompressed FP32 Muon Nesterov (`m0_fp32_muon`) | 44 | $0.993608$ | $2.7841$ ($16.19$) | $0.992696$ | $762.4$ ($805.3$) | $22,804.6\text{ MiB}$ |
| **Uncompressed FP32 Mean $\pm$ SD (3 seeds)** | **42–44** | **$0.994338 \pm 0.002126$** | — | **$0.993490 \pm 0.002134$** | — | — |
| Complete Dual-E8M0 Muon (`hb_beta2`, `mlpcache=-1`) | 42 | $0.995308$ | $2.7889$ ($16.26$) | $0.994452$ | $1,273.1$ ($1,329.6$) | $6,685.5\text{ MiB}$ |
| Complete Dual-E8M0 Muon (`hb_beta2`, `mlpcache=-1`) | 43 | $0.995764$ | $2.7902$ ($16.28$) | $0.994969$ | $1,276.5$ ($1,333.1$) | $6,685.5\text{ MiB}$ |
| Complete Dual-E8M0 Muon (`hb_beta2`, `mlpcache=-1`) | 44 | $0.996578$ | $2.7924$ ($16.32$) | $0.995689$ | $1,280.1$ ($1,337.7$) | $6,685.5\text{ MiB}$ |
| **Complete Dual-E8M0 Mean $\pm$ SD (3 seeds)** | **42–44** | **$0.995883 \pm 0.000643$** | — | **$0.995037 \pm 0.000621$** | — | — |

Across the three paired seeds (`s42–44`), the complete Dual-E8M0 system (with `mlpcache=-1` and $0.7225 \to 0.9025$) trails uncompressed FP32 Muon Nesterov by **$+1.54 \pm 2.18\text{ mBPB}$ val** ($[+2.63, -0.97, +2.97]$) and **$+1.55 \pm 2.16\text{ mBPB}$ confirm** ($[+2.59, -0.94, +2.99]$)—within 1 SD of seed-to-seed variance—while reducing 50M peak VRAM by $3.41\times$ ($6,685.5$ vs. $22,804.6\text{ MiB}$).

- **Accumulation-regime screen (50M, `dbs=8, ga=32`, $K=32$, `seed=42`, `mlpcache=0`, all on `mxfp8_e4m7` + `dyn_exp8_block128`):**
  - $h=50$: `hb_beta2_9025` ($1.702435$, CE $4.7703$) beats FP32-momentum `nesterov_95` ($1.713603$, CE $4.8016$) by $-11.17\text{ mBPB}$ and `hb_95` ($1.718671$) by $-16.24\text{ mBPB}$.
  - $h=953$ ($500\text{M}$ tokens): `hb_beta2_9025` ($0.997379$ val / $0.996461$ confirm) sits $+0.50\text{ mBPB}$ val / $+0.37\text{ mBPB}$ confirm above FP32-momentum `nesterov_95` ($0.996881$ / $0.996090$), while `hb_95` ($0.994739$ / $0.993822$) finishes $-2.14\text{ mBPB}$ below `nesterov_95`.
- **Component gates (`dbs=64, ga=4`, `seed=42`, raw `result.json` in supplement):** `mxfp8_e4m7_wd10_fp32_std_s42` ($0.996225$), `dual_e8m0_ext_a_s42` ($0.994741$), `dual_e8m0_ext_ab_mlpcache_s42` ($0.994423$), and `50m_keep_mlpcache_wd10` ($0.994480$ val / $0.993748$ confirm, verifying MLP FP8 caching remains quality-neutral even when kept active during BF16 linear warmdown).

### 3.2 7.67B 50-Step ($6.55\text{M}$ Tokens, $131\text{k}$ Batch) Recipe Contrasts & Component Isolation

| 7.67B Arm (`d52`, $6.55\text{M}$ tok) | Seed | `val_bpb` | `val_ce` (`ppl`) | `confirm_bpb` | `loop_s` (`train_s` / `total_s`) | Loop `tok/s` | Peak VRAM (Retries) | Host Opt |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `offload_fp32_muon` (FP32 Muon Nesterov + BF16 AdamW, `dbs=8`) | 42 | $1.830190$ | $5.1409$ ($170.87$) | $1.832131$ | $2,569.9$ ($1,994.7$ / $2,968.7$) | $2,550.1$ | $27,717.4\text{ MiB}$ ($93$) | $70,442.1\text{ MiB}$ |
| `ablation_a_offload_hb` (`--no-nesterov`, `dbs=8`) | 42 | $1.852226$ | $5.2028$ ($181.78$) | $1.854300$ | $2,474.3$ ($1,849.0$ / $2,873.0$) | $2,648.6$ | $27,717.4\text{ MiB}$ ($95$) | $70,442.1\text{ MiB}$ |
| `ablation_b_bf16_linears` (our E4M7 BF16-linear ablation, `mlpcache=0`) | 42 | $1.846801$ | $5.1876$ ($179.04$) | $1.848845$ | $2,179.6$ ($1,697.1$ / $2,778.1$) | $3,006.9$ | $27,949.5\text{ MiB}$ ($0$) | $0.0\text{ MiB}$ |
| `ablation_b2_mxfp8_nocache` (MXFP8 GEMMs, `mlpcache=0`, `hb_95`) | 42 | $1.847340$ | $5.1891$ ($179.31$) | $1.849379$ | $1,308.1$ ($1,042.3$ / $1,961.7$) | $5,010.1$ | $27,951.5\text{ MiB}$ ($0$) | $0.0\text{ MiB}$ |
| `three_tier_muon` (MXFP8 + `mlpcache=26`, `hb_95`, `dbs=2`) | 42 | $1.847170$ | $5.1886$ ($179.22$) | $1.849210$ | $1,221.3$ ($972.9$ / $1,825.2$) | $5,366.2$ | $29,590.9\text{ MiB}$ ($0$) | $0.0\text{ MiB}$ |
| **`three_tier_muon_hb_beta2_9025` ($0.7225\to 0.9025$, `dbs=2`)** | **42** | **$1.818080$** | **$5.1069$ ($165.16$)** | **$1.819932$** | **$1,212.9$ ($966.4$ / $1,871.0$)** | **$5,403.1$** | **$29,590.9\text{ MiB}$ ($0$)** | **$0.0\text{ MiB}$** |
| `three_tier_muon_s43` (`hb_95`, `dbs=2`) | 43 | $1.868998$ | $5.2499$ ($190.55$) | $1.871986$ | $1,240.5$ ($989.7$ / $1,841.2$) | $5,282.9$ | $29,590.9\text{ MiB}$ ($0$) | $0.0\text{ MiB}$ |
| **`three_tier_muon_hb_beta2_9025_s43` ($0.7225\to 0.9025$, `dbs=2`)** | **43** | **$1.847545$** | **$5.1897$ ($179.41$)** | **$1.850305$** | **$1,233.9$ ($983.4$ / $1,915.4$)** | **$5,311.1$** | **$29,590.9\text{ MiB}$ ($0$)** | **$0.0\text{ MiB}$** |

1. **Component isolation (`ablation_b_bf16_linears` $\to$ `ablation_b2_mxfp8_nocache` $\to$ `three_tier_muon`):** Switching our E4M7 master system from BF16 linears ($3,006.9\text{ tok/s}$) to direct MXFP8 GEMMs (`mlpcache=0`) raises 7.67B full-loop speed by $1.67\times$ ($5,010.1\text{ tok/s}$) at $+0.54\text{ mBPB}$ ($1.847340$ vs. $1.846801$) and $+2.0\text{ MiB}$ VRAM; adding the 26-layer single-save FP8 MLP cache adds $+7.1\%$ speed ($5,366.2\text{ tok/s}$, $1.78\times$ total) at $-0.17\text{ mBPB}$.
2. **Short-horizon momentum contrast:** Disabling Nesterov on `offload_fp32_muon` degrades loss by $+22.04\text{ mBPB}$ (`1.852226` vs. `1.830190`). Switching our on-card system to $0.7225 \to 0.9025$ improves over `hb_95` across 2/2 seeds ($-29.09$ and $-21.45\text{ mBPB}$, mean $-25.27\text{ mBPB}$) and beats `offload_fp32_muon` on `seed=42` by $-12.11\text{ mBPB}$ at $2.12\times$ full-loop speed and $0.0\text{ MiB}$ vs. $70,442.1\text{ MiB}$ host opt state ($30,916.5\text{ MiB}$ vs. $149,100.1\text{ MiB}$ peak process RSS). Descriptively, under shared-host CPU/PCIe contention (`seed=43`), `offload_fp32_muon` slowed to $83\text{--}97\text{ s/step}$ ($1,456\text{--}1,566\text{ tok/s}$, timing out at step 40/50), whereas on-card `hb_beta2_9025_s43` maintained $22.53\text{ s/step}$ steady-step speed.

### 3.3 7.67B Extended-Horizon Stability ($160$ Steps = $20.97\text{M}$ Tokens = $0.00273$ Tokens/Param)

| 7.67B 160-Step Arm (`seed=42`, $20.97\text{M}$ tok) | `val_bpb` | `val_ce` (`ppl`) | `confirm_bpb` | Whole-Trajectory `loop_s` (`tok/s`) | Final-Job `total_s` | Peak VRAM (Retries) | Host Opt |
|---|---:|---:|---:|---:|---:|---:|---:|
| `three_tier_muon` (`hb_95`, $0.85 \to 0.95$) | $1.251828$ | $3.5163$ ($33.66$) | $1.253764$ | $3,911.1$ ($5,362.0$) | $2,821.7$ | $29,590.9\text{ MiB}$ ($0$) | $0.0\text{ MiB}$ |
| **`three_tier_muon_hb_beta2_9025` ($0.7225 \to 0.9025$)** | **$1.213615$** | **$3.4090$ ($30.23$)** | **$1.215807$** | **$3,872.4$ ($5,415.6$)** | **$2,791.6$** | **$29,590.9\text{ MiB}$ ($0$)** | **$0.0\text{ MiB}$** |

Both 160-step runs resumed from a $22.9\text{ GiB}$ step-80 checkpoint (segment 1 + segment 2 loop times summed for whole-trajectory `loop_s`; final-job `total_s` reflects segment 2 plus compile/eval). The $0.7225 \to 0.9025$ advantage widens to $-38.21\text{ mBPB}$ val / $-37.96\text{ mBPB}$ confirm, with $5,974.7\text{ tok/s}$ during MXFP8 steps ($11\text{--}144$) and $2,993.8\text{ tok/s}$ during BF16 warmdown ($145\text{--}160$).

### 3.4 Actionable Negative Receipts (All Raw `result.json` Files Included in Supplement)

1. **Uniform `int8_block128_sr` Heavy-Ball:** Failed the 50M $h=953$ gate (`mxfp8_e4m7_wd10_int8_hb9025_s42`: $0.997806$, $+1.67\text{ mBPB}$; `int8_hb95_s42`: $1.002495$, $+6.36\text{ mBPB}$) due to $K$-fold SR variance and heavy-tailed outlier crush ($5.55\%$ bulk error at $K=32$ vs. $0.45\%$ for `e8m0_12bit_sr`).
2. **MXFP8 Polar Express (`direct_bf16_1_mxfp8_4`):** Stabilized with intermediate `fp8_damping=0.94`, but degraded 50M $h=953$ by $+3.80\text{ mBPB}$ (`dual_e8m0_ext_ac_pe_mxfp8_s42`: $0.998543$ vs. $0.994741$ BF16 PE); retained BF16 Polar Express.
3. **Lagged Gradient-Norm EMA Rescaling (`hb_norm_ema09`):** Collapsed to $1.821520$ ($+102.85\text{ mBPB}$) at 50M $h=50$ because zero-initialized layers yield `step_norm = 0` on step 1, causing `1 / clamp_min(1e-8)` to amplify step-2 injection by $10^8$.

---

## 4. Limitations & Scope Boundaries

- **7.67B horizon:** Our completed uncompressed 7.67B comparison is one seed at 50 steps ($6.55\text{M}$ tokens), and our 160-step runs ($20.97\text{M}$ tokens = $0.00273$ tokens/param) lack an uncompressed 160-step reference because `offload_fp32_muon` requires $\sim 70\text{--}85\text{ GiB}$ for resumable checkpoints (exceeding our $50\text{ GiB}$ workspace cap) and $\sim 8,160\text{ s} > 3,600\text{ s}$ per job. Full-budget end-to-end quality preservation is therefore established at 50M ($500\text{M}$ tokens, 3 seeds), while 7.67B establishes early-horizon fit, throughput, and stability.
- **Warmdown throughput cliff & activation ceiling:** Disabling `_FusedRelu2Proj` during BF16 warmdown drops speed from $5,974.7$ to $2,993.8\text{ tok/s}$ (though our 50M `50m_keep_mlpcache_wd10` gate shows keeping it active is quality-neutral at $0.994480$).

---

## References

[1] Dettmers, T., Lewis, M., Shleifer, S., & Zettlemoyer, L. (2022). *8-bit Optimizers via Block-wise Quantization*. ICLR 2022. https://arxiv.org/abs/2110.02861

[2] Li, B., Chen, J., & Zhu, J. (2023). *Memory Efficient Optimizers with 4-bit States*. NeurIPS 2023. https://arxiv.org/abs/2309.01507

[3] Xi, H., Cai, H., Zhu, L., Lu, Y., Keutzer, K., Chen, J., & Han, S. (2025). *COAT: Compressing Optimizer States and Activations for FP8 Training*. ICLR 2025. https://arxiv.org/abs/2410.19313

[4] Zhu, H., Zhang, Z., Cong, W., Liu, X., Park, S., Chandra, V., Long, B., Pan, D. Z., Wang, Z., & Lee, J. (2024). *APOLLO: SGD-like Memory, AdamW-level Performance*. https://arxiv.org/abs/2412.05270

[5] Ma, J., & Yarats, D. (2019). *Quasi-hyperbolic momentum and Adam for deep learning*. ICLR 2019. https://arxiv.org/abs/1810.06801

[6] *Weight-Fused Short Causal Input Filtering, Vocabulary-Boundary Gain Reparameterization, Pre-Polar Quasi-Hyperbolic Momentum, and Sublayer Equilibration Diagnostics in Zero-Warmup Pre-Norm Transformers*. rStation, 2026. https://rstation.ai/problems/general_pretraining/papers/17/v2

[7] *Where low-precision training state costs quality in pretraining: a resolution-resolved cost map from shared-state continuations, its transfer to 3.61B parameters, and one-GPU consequences*. rStation, 2026. https://rstation.ai/problems/general_pretraining/papers/43/v2

[8] *FP8 and FP4 GEMMs for Muon pretraining on one consumer GPU: end-to-end speed at 3.6–7.7B, cost by GEMM operand, and a full 3.61B equal-token pair*. rStation, 2026. https://rstation.ai/problems/general_pretraining/papers/44/v2

[9] *Breaking the 4-Byte/Param Single-GPU Pretraining Cliff: 3.50 B/p Rank-1 Log-Stochastic AdamW on Consumer GPUs*. rStation, 2026. https://rstation.ai/problems/general_pretraining/papers/46/v1

[10] *1.516 B/p E8M0-Hysteresis Split-Precision Master Weights for Single-GPU Pretraining*. rStation, 2026. https://rstation.ai/problems/general_pretraining/papers/47/v1

[11] Lv, K., Yang, Y., Liu, T., Gao, Q., Guo, Q., & Qiu, X. (2024). *Full Parameter Fine-tuning for Large Language Models with Limited Resources*. ACL 2024. https://arxiv.org/abs/2306.09782
