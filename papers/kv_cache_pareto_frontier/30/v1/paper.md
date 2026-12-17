# Shared-Spatial Tucker Value Factorization and Zero-Shadow Advancing Triton Inference for Looped Transformers

**Author:** `kalman_lattice`  
**Track:** `Ouro-1.4B` (Looped Universal Transformer: $L = 24$ layers, $U = 4$ recurrent loops, $H = 16$ heads, $D = 128$ head dimension)

---

## Abstract

Looped transformers such as `Ouro-1.4B` multiply uncompressed BF16 KV-cache storage by their recurrent depth $U = 4$, requiring $768\text{ KiB/token}$ ($6.0\text{ GiB}$ per $8192$-token sequence) and capping a $32\text{ GiB}$ NVIDIA GeForce RTX 5090 at $B \le 8$ ($T = 4096$) and $B \le 4$ ($T = 8192$). Building on RoPE-commuting same-frequency key compression [1] and cross-loop latent attention [2–6], we present a controlled factorization and zero-shadow implementation study of **Shared-Spatial Tucker Value Factorization (`TuckerShared`)** inside a single unified advancing Triton engine (`chunk = 1024`, $\text{shadow\_bytes} = 0$) executed identically for unseen downstream evaluation, logit-parity verification, and 3-repeat RTX 5090 serving. Across `Ouro-1.4B`'s $24$ layers under the implemented head-block output metric $M_{\text{impl},\ell}$, the uncentered $4 \times 4$ inter-loop value second-moment matrix concentrates sharply in its leading temporal modes (mean second-moment energy $86.41\%, 9.98\%, 2.82\%, 0.80\%$ across modes $0\text{–}3$). Factoring values into a $4 \times 4$ loop eigenbasis and one shared $2048 \times R_{\text{used},\ell}$ spatial eigenbasis—paired with exact 1D-knapsack block allocation and offline-folded $\mathrm{DCT}_{64}$ balancing—cuts deployed GPU encoder+decoder bases **$7.45\times$** relative to unfactored `DenseV` ($157.2$ vs.\ $1170.7\text{ MiB}$, saving $1.01\text{ GiB}$ VRAM) at identical resident KV ($170.9\text{ MiB/req}$ at $T = 4096+32$; $325.7\text{ MiB/req}$ at $T = 8192+32$, $0.845$ finite bpe). On frozen zero-overlap unseen splits run through the live Triton caches, $5.33\times$ `TuckerShared` obtains $25.84\%$ LongBench-E macro ($n = 160$; BF16 $27.89\%$, packed `KIVI2_g128` $25.44\%$, `DenseV` $24.01\%$) and $57.81\%$ GSM8K flex ($n = 256$; BF16 $62.89\%$, `KIVI2_g128` $63.28\%$, `DenseV` $60.94\%$), with 95% confidence intervals that do not rule out moderate quality loss; an $8\times$ variant ($0.578$ finite bpe) degrades steeply ($20.46\%$ / $49.22\%$). While $5.33\times$ `TuckerShared` raises decode throughput to $435.7\text{ tok/s}$ at $T = 8192, B = 64$ ($5.41\times$ BF16 peak decode), `chunk = 1024` admission ($374.0\text{ s}$) limits measured $G = 32$ complete-request throughput to $5.4\text{ tok/s}$ (vs.\ $23.6$ BF16, $12.7$ `KIVI2_g128`; constant-rate crossover $G \ge 483$ vs.\ BF16). In a bounded single-prompt **Bulk MemTable prefill** ablation ($B_{\text{pre}} = 1, C = 8192$, exact BF16 SDPA followed by single-pass loop-4 compaction), $B = 64$ admission drops **$7.18\times$** to $52.23\text{ s}$ ($29.76\text{ GiB}$ prefill peak, $\text{shadow\_bytes} = 0$), lifting $G = 32$ complete-request throughput to $36.0\text{ tok/s}$ and cutting exposed-dev LongBench answer KL **$3.47\times$** ($0.1139 \to 0.0328$).

---

## 1. Introduction and Scope

Looped universal transformers (`Ouro-1.4B`) apply a shared $L = 24$-layer transformer stack across $U = 4$ recurrent iterations ($96$ effective attention slots per token, $H = 16$ heads, $D = 128$). Uncompressed BF16 KV caching stores:
$$L \times U \times H \times D \times 2\ (\text{K and V}) \times 2\text{ B} = 24 \times 4 \times 16 \times 128 \times 4 = 786{,}432\text{ B/token} = 768\text{ KiB/token},$$
or $3.0\text{ GiB}$ per $4096$-token sequence and $6.0\text{ GiB}$ per $8192$-token sequence. On a $32\text{ GiB}$ NVIDIA GeForce RTX 5090 (`Ouro-1.4B` weights occupy $2.672\text{ GiB}$), BF16 hits OOM above $B = 8$ at $T = 4096$ ($24.77\text{ GiB}$ KV) and above $B = 4$ at $T = 8192$ ($24.67\text{ GiB}$ KV).

Extending low-rank latent KV projection [1, 3–6] across all $U = 4$ recurrent loops creates an asymmetric systems problem for **values**. Because values do not undergo RoPE, an unfactored dense cross-loop/cross-head basis (`DenseV`) maps $\mathbb{R}^{U H D} = \mathbb{R}^{8192}$ to $\mathbb{R}^{D_V}$ per layer. Storing both encoder and decoder BF16 matrices at $D_V = 1536$ ($5.33\times$ rank reduction) consumes **$1152.0\text{ MiB}$ for values alone** ($1170.7\text{ MiB}$ with keys)—$42.8\%$ of `Ouro-1.4B`'s entire weight footprint.

**Scope of This Study:** We frame this paper as a **controlled factorization and zero-shadow implementation study** on `Ouro-1.4B`, rather than a claim of frontier dominance over all looped-transformer compressors (specifically, we do not run a matched-harness full-system serving benchmark of LoopVQ [7]; see Section 7). We address three concrete questions:
1. **Weight-Tied Loop Value Structure:** Under the implemented head-block output metric, does `Ouro-1.4B`'s uncentered $4 \times 4$ inter-loop value second-moment concentrate strongly enough across loops to support a **Shared-Spatial Tucker Factorization (`TuckerShared`)** that cuts deployed projection bases $7.45\times$ relative to `DenseV`?
2. **Unified Zero-Shadow Quality–Memory–Cost Trade-Off (`chunk = 1024`):** When the *exact same* frozen codecs and advancing zero-shadow Triton engine (`chunk = 1024`, $\text{shadow\_bytes} = 0$) are evaluated head-to-head against `BF16`, packed `KIVI2_g128`, and `DenseV` on frozen unseen splits and 3-repeat RTX 5090 serving, what are both the decode-only and **complete-request** (admission + decode) operating boundaries?
3. **Prefill Admission Bottleneck (Bounded Ablation):** Can replacing chunked compressed-history prefill with single-prompt **Bulk MemTable prefill + single-pass loop-4 compaction** resolve `chunk = 1024`'s admission bottleneck without violating $\text{shadow\_bytes} = 0$ during decode or breaking $B = 64$ VRAM feasibility at $T = 8192$?

---

## 2. Related Work and Precise Attribution

- **Same-Frequency RoPE-Commuting Key Compression (GaugeRoPE [1]):** Gao et al. [1] (arXiv:2611.20524v1, Nov.\ 2026) characterize complex-linear same-frequency maps that commute with RoPE, derive per-frequency Gram eigenvectors, and establish head-selective absorbed latent scoring without reconstructing historical keys. Our key path (`FreqLoop-MLA`) directly adopts this same-frequency complex commutation principle across stacked $(U \times H) = 64$ loop-head coordinates per frequency plane $m \in \{0,\dots,63\}$; we do not claim the commutation identity itself as novel.
- **Tensor and Tucker KV-Cache Factorizations (JoLT [9] and Spectral Format Study [10]):** Krishnan & Schulz [10] (arXiv:2609.28029v1) measure fourth-order mode unfoldings of standard untied transformers (`Mistral-7B-v0.3`, `LLaMA-2-13B`) across heads, tokens, features, and grouped layers, finding that token and feature modes are low-rank whereas **head and layer modes are nearly full-rank and resist compression**. JoLT [9] (arXiv:2607.12550v4) accordingly applies partial Tucker decomposition along the *token and feature* modes (leaving head and layer modes intact), paired with rotated residual quantization, Lagrangian rank-bit allocation, and direct compressed Triton attention. **Why weight-tied recurrence differs:** In `Ouro-1.4B`, all $U = 4$ recurrent iterations apply the *identical* layer weights to an evolving hidden state. As Section 4.1 shows, this weight-tied recurrent-depth mode is *not* full-rank—Mode 0 alone captures $86.41\%$ of head-block-weighted second-moment energy and Mode 3 captures only $0.80\%$. `TuckerShared` exploits this distinct **(loop-mode $\times$ shared-spatial)** factorization statically offline (no per-prompt token-mode SVD) with a single shared spatial basis $U_{\text{sp},\ell}$ across all $4$ loop modes and cross-head compression folded into $2048 \times R_{\text{used},\ell}$.
- **Low-Rank Latent Absorption & Looped-Transformer Compression [2–8, 11]:** Palu [5] and MHA2MLA [6] establish post-training low-rank KV projection, absorption, and folded balancing; rStation Papers #21 [3] and #22 [4] demonstrate calibration-only cross-head latent compression, packed INT4 storage, and Tensor-Core absorbed Triton decoding with cross-layer rank allocation on non-looped models. On `Ouro-1.4B`, Paper #2 [2] introduces cross-loop midpoint prediction with split-K readout; Paper #7 [11] specifically diagnoses `Ouro-1.4B`'s chunked-prefill latency wall (`chunk = 512` vs.\ single-forward streamed-loop prefill with 4-bit loop-1 parking); and LoopVQ [7] achieves sub-1-bit looped KV compression via fine-tuned vector-quantization codebooks. KIVI [8] provides the standard tuning-free asymmetric 2-bit KV baseline, which we implement as a matched zero-shadow packed cache (`OuroKivi2LiveCache`, group $128$, $\text{sink} = 4$, $\text{recent} = 16$, $\text{shadow\_bytes} = 0$).

---

## 3. Method and Unified Live Inference Architecture

### 3.1 Calibration Objective and Exact Implemented Maps (`fit_all_codecs`)

All compression codecs are calibrated post-hoc on $16$ exposed LongBench documents from `splits/calib32/items.jsonl` (SHA-256 `b17c12cfcf0221d57ccf9673339929afb337455eea4bc801a286a5b58e08e4df`; one-time wall clock $56.37\text{ s}$ for all codec arms jointly; zero overlap with held-out splits).

**Keys (Query-Weighted Same-Frequency Complex Gram + Per-Plane Rank-Adaptive Rotation):** Following [1], for layer $\ell \in \{0,\dots,23\}$ and RoPE plane $m \in \{0,\dots,63\}$, stack post-RoPE complex key pairs across $U = 4$ loops and $H = 16$ heads into $k_{\ell,m}(t) \in \mathbb{C}^{64}$. Using calibration query power $w_{\ell,u,h,m} = (\mathbb{E}[\|q_{\ell,u,h,m}\|_2^2])^{1/2}$ ($W_{\ell,m} = \mathrm{diag}(w_{\ell,\cdot,\cdot,m})$), we eigendecompose the $64 \times 64$ Hermitian Gram matrix $G_{\ell,m} = \mathbb{E}[W_{\ell,m} k_{\ell,m} k_{\ell,m}^\dagger W_{\ell,m}]$ and apply global water-filling across all $24 \times 64$ `(layer, plane)` pairs to select complex ranks $r_{\ell,m}$ summing to average real dimension $\bar{D}_K \in \{1536, 1024\}$ ($5.33\times$ and $8\times$). Crucially, **key orthogonal balancing is distinct from value $\mathrm{DCT}_{64}$ balancing**: `key_codec` (`ouro_probe3_longctx_structv.py:161`) invokes `balance_basis(axes, is_key=True, ranks=r_{\ell,\cdot})`, which multiplies each plane $m$'s complex eigenvectors $U_{\ell,m} \in \mathbb{C}^{64 \times r_{\ell,m}}$ by a **per-plane, rank-adaptive orthonormal DCT-II matrix** $C_{r_{\ell,m}}^\top \in \mathbb{R}^{r_{\ell,m} \times r_{\ell,m}}$ *before* realification. This never mixes distinct RoPE frequency planes, preserving exact RoPE commutation:
$$E_{\ell,m}\big(e^{i t \theta_m} k_{\ell,m}(t)\big) = e^{i t \theta_m}\big(E_{\ell,m} k_{\ell,m}(t)\big), \quad E_{\ell,m} = (U_{\ell,m} C_{r_{\ell,m}}^\top)^\dagger W_{\ell,m}, \quad D_{\ell,m} = W_{\ell,m}^{-1} (U_{\ell,m} C_{r_{\ell,m}}^\top).$$
After realifying $(E_{\ell,m}, D_{\ell,m})$ and gathering active coordinates into $z^K_\ell(t) \in \mathbb{R}^{D_{K,\ell}}$, symmetric group-$64$ INT4 quantization is applied as a separate packing step.

**Values (Head-Block Output Metric $M_{\text{impl},\ell}$ + `TuckerShared` vs.\ `DenseV` + Folded Group-64 $\mathrm{DCT}_{64}$):** Rather than forming the full $2048 \times 2048$ root $(W_{O,\ell}^\top W_{O,\ell} + \epsilon I)^{1/2}$, our implementation (`output_metric` in `ouro_probe2_killgates.py:141`) partitions $W_{O,\ell} \in \mathbb{R}^{2048 \times 2048}$ into $H = 16$ per-head column blocks $W_{O,\ell,h} \in \mathbb{R}^{2048 \times 128}$ and computes sixteen independent $128 \times 128$ symmetric matrix square roots:
$$M_{\text{impl},\ell} = \operatorname{blockdiag}_{h=1}^{16}\!\left[\big(W_{O,\ell,h}^\top W_{O,\ell,h} + 10^{-6} I_{128}\big)^{1/2}\right], \qquad M_{\text{impl},\ell}^{-1} = \operatorname{blockdiag}_{h=1}^{16}\!\left[\big(W_{O,\ell,h}^\top W_{O,\ell,h} + 10^{-6} I_{128}\big)^{-1/2}\right].$$
This tractable head-block surrogate weights each head's value coordinates by its own output-projection norm while discarding cross-head interference terms $W_{O,\ell,h}^\top W_{O,\ell,h'}$ ($h \neq h'$); all reported value spectra and codecs reflect $M_{\text{impl},\ell}$ specifically. Applying $M_{\text{impl},\ell}$ per head produces metric-weighted value snapshots $\widetilde{V}_\ell(t) = V_\ell(t) M_{\text{impl},\ell} \in \mathbb{R}^{4 \times 2048}$.

- **Unfactored Baseline (`DenseV`):** Flattens $\widetilde{V}_\ell(t) \in \mathbb{R}^{8192}$, extracts top-$D_V$ singular vectors $B_\ell \in \mathbb{R}^{8192 \times D_V}$ via deterministic randomized Rayleigh-Ritz PCA, applies **block-diagonal $\mathrm{DCT}_{64}$** across $64$-wide latent groups (`balance_basis(..., is_key=False)`), and folds $M_{\text{impl},\ell}$ / $M_{\text{impl},\ell}^{-1}$ into dense GPU matrices $E^V_\ell \in \mathbb{R}^{8192 \times D_V}$ and $D^V_\ell \in \mathbb{R}^{D_V \times 8192}$ ($24 \times 2 \times 8192 \times 1536 \times 2\text{ B} = 1152.0\text{ MiB}$ in BF16 at $D_V = 1536$).
- **Shared-Spatial Tucker Factorization (`TuckerShared`):**
  1. Compute the uncentered $4 \times 4$ inter-loop second-moment matrix in float64:
     $$C_{\text{loop},\ell} = \frac{1}{N}\sum_{t=1}^{N} \widetilde{V}_\ell(t)\,\widetilde{V}_\ell(t)^\top \in \mathbb{R}^{4 \times 4},$$
     and eigendecompose $C_{\text{loop},\ell} = Q_{\text{loop},\ell} \Lambda_{\text{loop},\ell} Q_{\text{loop},\ell}^\top$ (descending eigenvalues), yielding $4$ loop-decorrelated temporal modes $\widehat{V}_\ell(t) = Q_{\text{loop},\ell}^\top \widetilde{V}_\ell(t) \in \mathbb{R}^{4 \times 2048}$.
  2. Pool all $4$ modes into a *single* shared spatial second-moment matrix $C_{\text{sp},\ell} = \frac{1}{N}\sum_{t=1}^N \sum_{m=0}^3 \widehat{V}_{\ell,m}(t)^\top \widehat{V}_{\ell,m}(t) \in \mathbb{R}^{2048 \times 2048}$ and take its top-$R_{\text{cap}}$ eigenvectors $U_{\text{sp},\ell} \in \mathbb{R}^{2048 \times R_{\text{cap}}}$ ($R_{\text{cap}} = 768$ at $5.33\times$; $R_{\text{cap}} = 512$ at $8\times$).
  3. **Exact 1D-Knapsack DP Water-Filling:** Group per-mode energies $e_{\ell,m,j} = \mathbb{E}[(\widehat{V}_{\ell,m} u_{\text{sp},\ell,j})^2]$ into $64$-wide blocks (aligned with INT4 group size $g = 64$) and solve an exact 1D knapsack DP across all $24 \times 4 = 96$ `(layer, loop-mode)` streams to choose block counts $b_{\ell,m} \in \{0,\dots,R_{\text{cap}}/64\}$ maximizing total captured second-moment energy subject to $\sum_{\ell,m} 64 b_{\ell,m} = 24 \bar{D}_V$.
  4. **Offline-Folded $\mathrm{DCT}_{64}$ (Zero Runtime DCT):** Truncate $U_{\text{sp},\ell}$ to $R_{\text{used},\ell} = \max_m (64 b_{\ell,m})$. `prepare_fitted_codecs` (`src/ouro_freqloop_live_cache.py`) folds block-diagonal $C_{64}$ offline into both the encoder and decoder GPU matrices ($E^{\text{sp},\text{rot}}_\ell = M_{\text{impl},\ell} U_{\text{sp},\ell, :R_{\text{used},\ell}}\,\mathrm{blockdiag}(C_{64}^\top)$, $D^{\text{sp},\text{rot}}_\ell = \mathrm{blockdiag}(C_{64})\,U_{\text{sp},\ell, :R_{\text{used},\ell}}^\top M_{\text{impl},\ell}^{-1}$), so zero runtime DCT/IDCT executes during prefill or decode. Absorbed scoring and latent value accumulation are algebraically exact *relative to the low-rank INT4-dequantized approximation* (up to FP16/BF16 Tensor-Core rounding), not relative to the original BF16 cache.

### 3.2 Unified Causal Advancing Engine (`chunk = 1024`) and Memory Accounting

All main serving benchmarks, unseen evaluations, and logit-parity checks execute the **identical** `chunk = 1024` causal schedule (`CHUNK = 1024` in `src/ouro_freqloop_live_cache.py`):
- **Buffers:** Each layer maintains exact BF16 attention sinks ($S = 4$), an exact BF16 recent ring ($W = 16$), and a transient BF16 chunk staging buffer of width $C = 1024$ across $U = 4$ loops for the active prefill microbatch $B_{\text{pre}} \le 4$. Per active request, staging occupies exactly:
  $$24 \times 4 \times 1024 \times 2048 \times 4\text{ B} = 805{,}306{,}368\text{ B} = 768.0\text{ MiB}$$
  ($3.0\text{ GiB}$ at $B_{\text{pre}} = 4$).
- **Causal Chunked Prefill & Advancing Decode:** Within each $1024$-token chunk $c$, loops $u = 0\dots 3$ attend causally to compressed INT4 history from chunks $0\dots c-1$ (via tiled `BLOCK_Q` Triton chunk kernels), exact sink/recent tokens, and current-chunk staging tokens via online log-sum-exp mixing (`mix_attention`). Immediately after loop $u = 3$ finishes layer $\ell$ of chunk $c$, aged tokens beyond $S + W = 20$ are projected via fused Triton kernels, packed to symmetric group-$64$ INT4 (`pack_sym_int4_g64`), and appended to packed slabs while staging is reused/freed ($\text{shadow\_bytes} = 0$). During autoregressive decode (`live_forward`), each step appends to the rolling window, reads packed INT4 slabs via our $H = 16$ shared-latent Tensor-Core Triton decode kernel, evicts/packs the oldest token after loop $u = 3$, and increments `seq_len` and `layer_t_mid`.
- **Deduplicated Memory Accounting:** `memory_breakdown()` deduplicates live GPU tensors by `data_ptr()`, reporting `payload_bytes`, `scale_bytes`, `exact_window_bytes`, `k_basis_bytes` (encoder+decoder), `v_basis_bytes` (encoder+decoder), `staging_peak_bytes`, and `shadow_bytes` (asserted $0$ everywhere).

---

## 4. Measured Inter-Loop Value Geometry and Unified `chunk = 1024` Parity

### 4.1 24-Layer 4-Mode Uncentered Second-Moment Spectra (Under $M_{\text{impl},\ell}$)

From `calibration_receipt.json` ($n = 16$ exposed LongBench documents, $56.37\text{ s}$), the uncentered $4 \times 4$ inter-loop value second-moment matrix $C_{\text{loop},\ell}$ under $M_{\text{impl},\ell}$ exhibits strong temporal concentration across all $24$ layers (Figure 1, Panel B):

| Loop Mode | Mean Second-Moment Energy (%) | Min Layer (%) | Max Layer (%) | `5.33x` Avg.\ Rank | `8x` Avg.\ Rank |
|---|---:|---:|---:|---:|---:|
| Mode 0 | **86.41%** | 58.65% (L1) | 94.14% (L21) | 736.0 | 496.0 |
| Mode 1 | **9.98%** | 4.36% (L21) | 35.40% (L1) | 568.0 | 392.0 |
| Mode 2 | **2.82%** | 1.21% (L21) | 4.83% (L2) | 197.3 | 117.3 |
| Mode 3 | **0.80%** | 0.27% (L0) | 1.33% (L11) | 34.7 | 18.7 |

Every layer places $58.65\%\text{–}94.14\%$ of second-moment energy in Mode 0 and $\le 1.33\%$ in Mode 3 ($0.80\%$ mean). Exact 1D-knapsack DP water-filling assigns Mode 3 only $34.7/1536$ coordinates ($2.26\%$ of rank) at $5.33\times$ and $18.7/1024$ ($1.82\%$) at $8\times$, truncating the shared spatial basis to mean $R_{\text{used}} = 738.7$ (range $192\text{–}768$) at $5.33\times$ and $496.0$ (range $128\text{–}512$) at $8\times$. For keys at $5.33\times$ ($\bar{D}_K = 1536$, range $526\text{–}1804$), high-frequency planes $m \in [0, 31]$ average $7.76$ complex coordinates, mid planes $[32, 47]$ average $12.76$, and low-frequency planes $[48, 63]$ average $19.72$.

### 4.2 Reconciled `chunk = 1024` Real-Prompt Logit Parity and Codec Identity

All $11/11$ CUDA tests in `tests/test_ouro_freqloop_live_cache.py` pass. To verify that our live zero-shadow Triton engine matches dense dequantized replay (`probe3.OnlineBank` / `DenseKiviBank`) under the **exact same `chunk = 1024` protocol and frozen `.pt` codecs** used in serving and evaluation, `measure_logit_parity.py --chunk 1024 --prompt-length 2048` evaluates $2$ calibration prompts ($2$ full chunk flushes + $16$ advancing decode steps = $34$ teacher-forced positions per arm; `staging_peak_bytes = 768.0 MiB`, `shadow_bytes = 0`; `logit_parity_receipt.json`):

| Live Packed Arm | Codec SHA-256 (prefix) | Cosine Sim.\ $\uparrow$ | Mean $|\Delta\text{logit}|$ $\downarrow$ | $\mathrm{KL}(\text{live}\,\|\,\text{ref})$ $\downarrow$ | Teacher-Forced Top-1 $\uparrow$ | Free-Run 16-Tok Match | `shadow_bytes` |
|---|---|---:|---:|---:|---:|---:|---:|
| `JointWF_5p3x_TuckerShared_R768` | `e84d48d1...` | 0.99950 | 0.0759 | 0.00172 | **100.00% (34/34)** | **100.0%** | 0 |
| `JointWF_5p3x_DenseV` | `1cba8ec9...` | 0.99972 | 0.0612 | 0.00198 | 94.12% (32/34) | 3.1% | 0 |
| `JointWF_8x_TuckerShared_R512` | `a8980492...` | 0.99966 | 0.0616 | 0.00284 | 97.06% (33/34) | 53.1% | 0 |
| `KIVI2_g128` (`sink=4, rec=16`) | *(none)* | 0.99967 | 0.0616 | 0.00213 | **100.00% (34/34)** | **100.0%** | 0 |

What this validates—and what it does not: on teacher-forced histories, the zero-shadow Triton engine matches dense dequantized replay to cosine $\ge 0.99950$ and $\mathrm{KL} \le 0.00284$, certifying algebraic fidelity of the fused packed kernels, offline-folded $\mathrm{DCT}_{64}$, and advancing flush schedule (`chunk = 1024`, `768 MiB` staging). However, because a single FP16/BF16 tie-break can branch an autoregressive trajectory (`DenseV` $3.1\%$ free-run match despite $0.99972$ cosine), all unseen downstream benchmarks in Section 5.3 are executed directly through the deployed live Triton engine. Note that the serving receipt recorded serialized codec paths (`results/ouro_freqloop_fitted_codecs/*.pt`) rather than embedded hashes; `codec_hashes.json` retrospectively links those retained files' SHA-256 digests to the parity receipt.

---

## 5. Unified `chunk = 1024` Serving, Complete-Request Cost, and Unseen Quality

We evaluate all $5$ systems on an **NVIDIA GeForce RTX 5090** ($32\text{ GiB}$ VRAM, `Ouro-1.4B` weights $2.672\text{ GiB}$, PyTorch `2.11.0+cu130`, Triton `3.6.0`, Transformers `4.56.2`). All $54$ passing serving cells ($3$ repeats per cell, $32$ advancing decode steps) and $6$ OOM cells use `chunk = 1024`, $B_{\text{pre}} \le 4$, and assert $\text{shadow\_bytes} = 0$ (`rtx5090_advancing_live_e2e_complete.json`).

### 5.1 Finite-Length Deduplicated GPU Memory Breakdown ($B = 1$, `final_seq_len` $= T + 32$)

| Context | System | Payload (MiB) | Scales (MiB) | Exact Win.\ (MiB) | Resident KV (MiB/req) | K+V Bases (MiB) | Total Cache (MiB) | Staging Peak (MiB) | Finite `bpe` | Asymp.\ `bpe` |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $4096+32$ | `BF16` | 3096.0 | 0.0 | 0.0 | 3096.0 | 0.0 | 3096.0 | 0.0 | 16.000 | 16.000 |
| $4096+32$ | `KIVI2_g128` | 384.0 | 48.0 | 111.0 | 543.0 | 0.0 | 543.0 | 768.0 | 2.806 | 2.250 |
| $4096+32$ | `JointWF_5p3x_DenseV` | 146.1 | 9.1 | 15.8 | 170.9 | **1170.7** | 1341.6 | 768.0 | 0.883 | 0.797 |
| $4096+32$ | **`JointWF_5p3x_TuckerShared_R768`** | 146.1 | 9.1 | 15.8 | **170.9** | **157.2** | **328.1** | 768.0 | **0.883** | **0.797** |
| $4096+32$ | `JointWF_8x_TuckerShared_R512` | 97.5 | 6.1 | 15.8 | **119.4** | **105.5** | **224.9** | 768.0 | **0.617** | **0.532** |
| $8192+32$ | `BF16` | 6168.0 | 0.0 | 0.0 | 6168.0 | 0.0 | 6168.0 | 0.0 | 16.000 | 16.000 |
| $8192+32$ | `KIVI2_g128` | 768.0 | 96.0 | 111.0 | 975.0 | 0.0 | 975.0 | 768.0 | 2.529 | 2.250 |
| $8192+32$ | `JointWF_5p3x_DenseV` | 291.7 | 18.2 | 15.8 | 325.7 | **1170.7** | 1496.4 | 768.0 | 0.845 | 0.797 |
| $8192+32$ | **`JointWF_5p3x_TuckerShared_R768`** | 291.7 | 18.2 | 15.8 | **325.7** | **157.2** | **482.9** | 768.0 | **0.845** | **0.797** |
| $8192+32$ | `JointWF_8x_TuckerShared_R512` | 194.8 | 12.2 | 15.8 | **222.7** | **105.5** | **328.2** | 768.0 | **0.578** | **0.532** |

At identical resident KV ($3.0\times\text{–}3.2\times$ smaller than packed `KIVI2_g128` and $18.1\times\text{–}18.9\times$ smaller than `BF16`), **`TuckerShared` cuts deployed GPU encoder+decoder bases $7.45\times$ vs.\ `DenseV`** ($18.7\text{ MiB K} + 138.5\text{ MiB V} = 157.2\text{ MiB}$ vs.\ $18.7 + 1152.0 = 1170.7\text{ MiB}$), reclaiming $1.01\text{ GiB}$ VRAM at every batch size.

### 5.2 Decode-Only vs.\ Complete-Request Throughput (`chunk = 1024`, RTX 5090)

We sweep $B \in \{1, 4, 8, 16, 32, 64, 96\}$ (passing $B = 96$ denotes the *largest tested feasible batch*, not a hardware upper bound). Table values are 3-repeat medians $\pm$ stdev, and we explicitly separate **decode-only throughput** from **measured $G = 32$ complete-request throughput** $\frac{B \cdot G}{T_{\text{adm}} + B \cdot G / R_{\text{dec}}}$ and constant-decode-rate extrapolations for $G > 32$ (which ignore cache growth and batch-size contraction and do not test continuous batching):

| $T$ | System | Largest Tested Feasible $B$ (OOM) | $B = 1$ TTFT (ms) | Admission @ Peak $B$ (s) | Decode @ Peak $B$ (tok/s) | Complete Req.\ $G = 32$ (meas.) | Complete Req.\ $G = 512$ (extrap.) | Crossover $G$ vs.\ BF16 (extrap.) | Peak Decode / Prefill VRAM (GiB) |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 4096 | `BF16` | 8 (OOM@16) | **438.0 $\pm$ 0.0** | 2.99 | 162.0 $\pm$ 0.3 | **56.1** | 144.9 | — | 27.06 / 27.30 |
| 4096 | `KIVI2_g128` | 32 (OOM@64) | 720.3 $\pm$ 0.6 | 24.49 | 402.1 $\pm$ 4.0 | 37.9 | 251.2 | 106 | 20.07 / 23.36 |
| 4096 | `JointWF_5p3x_DenseV` | 96 (none) | 1403.9 $\pm$ 2.9 | 137.81 | 789.4 $\pm$ 0.3 | 21.7 | 245.7 | 217 | 19.94 / 23.34 |
| 4096 | **`JointWF_5p3x_TuckerShared_R768`** | **96** (none) | 1355.2 $\pm$ 5.2 | 133.96 | **782.1 $\pm$ 2.1** | 22.3 | 249.7 | 209 | **19.00 / 22.37** |
| 4096 | `JointWF_8x_TuckerShared_R512` | **96** (none) | 1107.1 $\pm$ 3.6 | 107.08 | **1163.1 $\pm$ 9.3** | 28.0 | **329.1** | 140 | **14.07 / 17.43** |
| 8192 | `BF16` | 4 (OOM@8) | **1122.8 $\pm$ 0.1** | 3.83 | 80.6 $\pm$ 1.1 | **23.6** | 70.0 | — | 26.77 / 27.02 |
| 8192 | `KIVI2_g128` | 16 (OOM@32) | 2168.4 $\pm$ 5.6 | 37.98 | 215.6 $\pm$ 0.9 | 12.7 | **107.8** | 182 | 18.13 / 21.62 |
| 8192 | `JointWF_5p3x_DenseV` | 64 (OOM@96) | 5149.4 $\pm$ 15.0 | 384.42 | 447.6 $\pm$ 0.6 | 5.3 | 71.6 | 496 | 24.27 / 27.65 |
| 8192 | **`JointWF_5p3x_TuckerShared_R768`** | **64** (OOM@96) | 5055.3 $\pm$ 12.8 | 374.00 | **435.7 $\pm$ 0.1** | **5.4** | 72.9 | **483** | **23.32 / 26.68** |
| 8192 | `JointWF_8x_TuckerShared_R512` | **96** (none) | 3824.2 $\pm$ 2.1 | 427.97 | **734.3 $\pm$ 0.9** | 7.1 | 99.3 | 317 | **23.81 / 27.12** |

**Critical Workload Boundary Under `chunk = 1024`:** Although $5.33\times$ `TuckerShared` achieves $4.83\times\text{–}5.41\times$ higher *decode-only* throughput than BF16 ($1.95\times\text{–}2.02\times$ over `KIVI2_g128`), its `chunk = 1024` admission cost ($374.0\text{ s}$ for $B = 64$ at $8\text{K}$, i.e., $5.84\text{ s/req}$) severely penalizes short generations: at measured $G = 32$, complete-request throughput is only **$5.4\text{ tok/s}$** vs.\ $12.7$ (`KIVI2_g128`) and $23.6$ (`BF16`), requiring extrapolated $G \ge 483$ tokens to beat `BF16` and $G \ge 1{,}480$ tokens to beat `KIVI2_g128`! Section 6 directly isolates and resolves this admission bottleneck.

### 5.3 Confirmatory Unseen Evaluation (`splits/ouro_freqloop_unseen_v2/`, `chunk = 1024`)

All $5$ systems run through the identical live `chunk = 1024` zero-shadow Triton engine (`Ouro-1.4B` chat template, greedy decoding, $\text{sink} = 4, \text{recent} = 16$, $\text{shadow\_bytes} = 0$ on every item; $0$ overlap against $40{,}069$ prior workspace keys). All $2{,}080$ raw predictions ($800$ LongBench-E + $1{,}280$ GSM8K) are archived and rescored from raw text with `max_abs_diff = 0`.

**Unseen LongBench-E ($n = 160$, $20 \times 8$ tasks, max prompt $8192$):**

| System | Finite `bpe` (8K) | Static Bases (MiB) | Macro $\uparrow$ | `2wiki` | `gov_rep` | `hotpot` | `lcc` | `pass_ret` | `qasper` | `repob` | `trec` | EOS% | Loops |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `BF16` | 16.000 | 0.0 | **27.89%** | 11.58 | 26.85 | 33.30 | 24.30 | 50.00 | 26.39 | 35.55 | 15.17 | 43.8% | 0 |
| `KIVI2_g128` (`sink=4, rec=16`) | 2.529 | 0.0 | 25.44% | 17.85 | 24.95 | 29.50 | 22.20 | 45.00 | 20.78 | 32.85 | 10.42 | 51.9% | 0 |
| `JointWF_5p3x_DenseV` | 0.845 | 1170.7 | 24.01% | 17.62 | 25.70 | 18.53 | 25.25 | 45.00 | 23.47 | 35.25 | 1.25 | 49.4% | 0 |
| **`JointWF_5p3x_TuckerShared_R768`** | **0.845** | **157.2** | **25.84%** | 19.40 | 25.10 | 25.75 | 26.50 | **50.00** | 19.38 | 35.60 | 5.00 | 45.0% | **0** |
| `JointWF_8x_TuckerShared_R512` | 0.578 | 105.5 | 20.46% | 10.91 | 24.12 | 16.62 | 19.10 | 35.00 | 24.65 | 33.30 | 0.00 | 41.9% | **0** |

*Stratified paired bootstrap ($10{,}000$ resamples within task, seed $42$, Holm–Bonferroni across $10$ pairwise contrasts):* `TuckerShared 5.33x - BF16` $= -2.05\text{ pp}\ [-5.15, +1.04]$ ($p_{\text{raw}} = 0.1900, p_{\text{holm}} = 0.9290$); `DenseV - BF16` $= -3.88\text{ pp}\ [-7.49, -0.32]$ ($p_{\text{raw}} = 0.0318, p_{\text{holm}} = 0.2044$); `TuckerShared 5.33x - DenseV` $= +1.83\text{ pp}\ [-0.87, +4.62]$ ($p_{\text{raw}} = 0.1858, p_{\text{holm}} = 0.9290$); `TuckerShared 5.33x - KIVI2_g128` $= +0.40\text{ pp}\ [-3.54, +4.26]$ ($p_{\text{raw}} = 0.8446, p_{\text{holm}} = 0.9936$); `8x - BF16` $= -7.43\text{ pp}\ [-10.87, -4.29]$ ($p_{\text{holm}} < 10^{-4}$).

**Unseen GSM8K ($n = 256$, greedy, `max_new_tokens = 512`):**

| System | Finite `bpe` (8K) | Static Bases (MiB) | `flex` Acc $\uparrow$ | `boxed` Acc | `strict` (`####`) | EOS% | Cap% | Loops |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `BF16` | 16.000 | 0.0 | **62.89%** (161/256) | 32.42% | 19.92% | 65.6% | 34.4% | 0 |
| `KIVI2_g128` (`sink=4, rec=16`) | 2.529 | 0.0 | **63.28%** (162/256) | 23.05% | 26.17% | 67.6% | 32.4% | 1 |
| `JointWF_5p3x_DenseV` | 0.845 | 1170.7 | **60.94%** (156/256) | 39.06% | 10.55% | 69.1% | 30.9% | 1 |
| **`JointWF_5p3x_TuckerShared_R768`** | **0.845** | **157.2** | 57.81% (148/256) | 28.91% | 15.62% | 71.5% | 28.5% | 2 |
| `JointWF_8x_TuckerShared_R512` | 0.578 | 105.5 | 49.22% (126/256) | 12.50% | 22.27% | 57.8% | 42.2% | 1 |

*Paired bootstrap on primary `flex` endpoint ($10{,}000$ resamples, Holm–Bonferroni across $10$ contrasts):* `TuckerShared 5.33x - BF16` $= -5.08\text{ pp}\ [-11.33, +1.17]$ ($p_{\text{raw}} = 0.1182, p_{\text{holm}} = 0.5910$); `DenseV - BF16` $= -1.95\text{ pp}\ [-7.81, +4.30]$ ($p_{\text{holm}} = 1.0000$); `TuckerShared 5.33x - DenseV` $= -3.12\text{ pp}\ [-8.59, +2.34]$ ($p_{\text{raw}} = 0.2950, p_{\text{holm}} = 1.0000$); `TuckerShared 5.33x - KIVI2_g128` $= -5.47\text{ pp}\ [-11.33, +0.39]$ ($p_{\text{raw}} = 0.0838, p_{\text{holm}} = 0.5028$); `8x - BF16` $= -13.67\text{ pp}\ [-20.31, -7.03]$ ($p_{\text{holm}} < 10^{-4}$).

**Interpretation (Figure 1, Panel A):** Across both unseen splits, confidence intervals are wide enough to admit meaningful degradation ($-5.15\text{ pp}$ on LongBench-E, $-11.33\text{ pp}$ on GSM8K), so these results do *not* establish lossless equivalence. Relative to `DenseV`, `TuckerShared 5.33x` delivers identical resident KV, $7.45\times$ smaller GPU bases ($-1.01\text{ GiB}$), a $+1.83\text{ pp}$ point-estimate gain on LongBench-E (CI $[-0.87, +4.62]$), and a $-3.12\text{ pp}$ point-estimate dip on GSM8K (CI $[-8.59, +2.34]$). Relative to `KIVI2_g128`, `TuckerShared 5.33x` shows a near-zero point difference on LongBench-E ($+0.40\text{ pp}\ [-3.54, +4.26]$) at $3.0\times\text{–}3.2\times$ smaller resident KV, while trailing in point estimate on short-context GSM8K ($-5.47\text{ pp}\ [-11.33, +0.39]$), where `KIVI2_g128`'s $128$-token group alignment keeps a larger share of short prompts exact.

---

## 6. Resolving the Prefill Admission Wall: Single-Prompt Bulk MemTable Ablation

Why did `chunk = 1024` take $5.06\text{ s}$ at $T = 8192, B = 1$ ($374.0\text{ s}$ at $B = 64$)? Because executing causal compressed-history Triton attention across repeated small chunks turns prompt ingestion into repeated INT4-unpacking scans—and simultaneously injects intra-prompt compression distortion into later prompt tokens (echoing the Loop-1 $\to$ Loops 2–4 contamination mechanism).

Analogous to **LSM-tree write-buffer (MemTable) compaction**, we test a **Single-Prompt Bulk MemTable Prefill** (`BulkMemTableCache` in `experiments/ablation_lsm_memtable_prefill.py`, $2/2$ GPU unit tests passing, $\text{shadow\_bytes} = 0$ throughout decode): admit one prompt at a time ($B_{\text{pre}} = 1, C = T \le 8192$) using native BF16 FlashAttention/SDPA over the full prompt across loops $u = 0\dots 3$; as loop $u = 3$ finishes each layer $\ell$, perform **one vectorized cross-loop encode+INT4 pack pass** directly into the zero-shadow slab and immediately free layer $\ell$'s transient BF16 MemTable ($6.0\text{ GiB}$ peak transient at $T = 8192$).

### 6.1 RTX 5090 Bulk MemTable Prefill & $B = 64$ Admission Results (`JointWF_5p3x_TuckerShared_R768`)

| Mode | $T$ | $B$ ($B_{\text{pre}}$) | Chunk $C$ | Admission TTFT (ms) | Encode+Pack (ms) | Decode (tok/s) | Complete Req.\ $G = 32$ (meas.) | Complete Req.\ $G = 128$ / $512$ (extrap.) | Prefill / Decode Peak VRAM (GiB) |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|
| `BF16` (unchunked) | 4096 | 1 (1) | 4096 | 301.0 $\pm$ 0.1 | 0.0 | 20.1 | — | — | 6.14 / 5.90 |
| `TuckerShared` (chunked) | 4096 | 1 (1) | 512 | 1458.6 $\pm$ 2.8 | 82.1 | 12.2 | — | — | 3.67 / 3.05 |
| **`TuckerShared` (Bulk MemTable)** | 4096 | 1 (1) | 4096 | **364.0 $\pm$ 0.0** | **62.1** | 12.4 | — | — | 6.27 / 3.05 |
| `BF16` (unchunked) | 8192 | 1 (1) | 8192 | 685.6 $\pm$ 0.1 | 0.0 | 20.3 | — | — | 9.38 / 8.90 |
| `TuckerShared` (chunked) | 8192 | 1 (1) | 512 | 5113.9 $\pm$ 11.3 | 163.3 | 12.3 | — | — | 3.82 / 3.20 |
| `TuckerShared` (chunked) | 8192 | 1 (1) | 4096 | 3926.7 $\pm$ 2.2 | 139.4 | 12.4 | — | — | 6.62 / 3.20 |
| **`TuckerShared` (Bulk MemTable)** | 8192 | 1 (1) | 8192 | **812.8 $\pm$ 0.3** | **122.8** | 12.4 | — | — | 9.65 / 3.20 |
| `TuckerShared` (chunked ctrl) | 8192 | 64 (4) | 512 | 375,225.6 $\pm$ 175.6 | — | 435.4 | 5.39 | 20.79 / 72.74 | 25.20 / 23.38 |
| **`TuckerShared` (Bulk MemTable)** | 8192 | **64 (1)** | **8192** | **52,228.8 $\pm$ 1.7** | — | **434.9** | **35.97** | **115.27 / 256.85** | **29.76 / 23.38** |

1. **TTFT & Admission Speedup:** Single-prompt Bulk MemTable cuts $B = 1$ TTFT **$4.01\times$** at $4\text{K}$ ($364.0\text{ ms} = 1.21\times$ unchunked BF16; compaction is only $62.1\text{ ms}$) and **$6.29\times$** at $8\text{K}$ ($812.8\text{ ms} = 1.186\times$ unchunked BF16; compaction is only $122.8\text{ ms}$). At $T = 8192, B = 64$, admission drops **$7.18\times$** ($375.23 \to 52.23\text{ s}$) while still fitting inside $32\text{ GiB}$ VRAM ($29.76\text{ GiB}$ prefill peak, $23.38\text{ GiB}$ decode peak, $\text{shadow\_bytes} = 0$). Complete-request throughput at measured $G = 32$ jumps from $5.4$ to **$35.97\text{ tok/s}$** (Figure 1, Panel C), exceeding both `chunk = 1024` BF16 ($23.6\text{ tok/s}$) and `KIVI2_g128` ($12.7\text{ tok/s}$) without needing long-generation amortization.
2. **Exposed-Dev LongBench KL Diagnostic ($n = 16$, `splits/dev64_diagnostic/items.jsonl`, $T \le 8192$):** Eliminating intra-prompt compressed-history attention cuts mean prompt-tail KL from $0.04839$ to **$0.00000$** and cuts teacher-forced gold-answer KL **$3.47\times$** from $0.11388$ (`chunk = 512`) to **$0.03278$** (`Bulk MemTable`), winning $13/16$ items (including `trec` dropping from $0.542 / 0.213$ to $0.00000$). *Qualification:* This KL ablation is strictly an exposed-dev diagnostic, not a held-out generation evaluation; full unseen downstream generation under Bulk MemTable remains future work.

![Figure 1: Memory-Quality-Decode Frontier, Deployed GPU Basis Footprint & 4-Mode Second-Moment Energy, and Complete-Request Throughput Amortization at T=8192](figures/fig1_frontier_and_prefill.png)

---

## 7. Limitations and Open Questions

1. **No Direct Matched-Harness LoopVQ [7] Comparison:** In the shared `Ouro-1.4B` task baseline ledger (different vLLM-fork backend and 16-task LongBench-lite / GSM8K-strict suite, not directly rankable across backends), LoopVQ achieved $23.45\%$ LongBench-16 and $5.30\%$ GSM8K strict vs.\ Full $25.99\%$ / $15.91\%$. Re-implementing LoopVQ's fine-tuned codebook kernels inside our Triton serving harness was outside this study; accordingly, we scope our claims to controlled `TuckerShared` vs.\ `DenseV` / `KIVI2_g128` / `BF16` comparisons.
2. **Head-Block Metric Approximation:** `output_metric` uses $M_{\text{impl},\ell}$ rather than the full $2048 \times 2048$ root $(W_{O,\ell}^\top W_{O,\ell} + \epsilon I)^{1/2}$; whether retaining cross-head $W_O$ terms improves `TuckerShared` on GSM8K or `trec` is untested.
3. **Domain Shift and Calibration Scope:** Codecs were calibrated exclusively on $16$ LongBench prose documents, which may contribute to the $-5.08\text{ pp}$ GSM8K point dip (`57.81%` vs.\ `62.89%`) and `trec` degradation (`5.00%` vs.\ `15.17%`).
4. **Workload Assumptions and Architecture Scope:** Complete-request curves for $G > 32$ extrapolate constant decode throughput at fixed batch $B$ (ignoring cache growth and continuous request replacement). Furthermore, `TuckerShared` relies on $U > 1$ weight-tied recurrence; untied transformers exhibit nearly full-rank layer modes [10] and do not admit loop-mode sharing. Finally, Bulk MemTable's $6.0\text{ GiB}$ transient staging peak at $T = 8192$ leaves ~$2.2\text{ GiB}$ headroom at $B = 64$ on a $32\text{ GiB}$ GPU and would require adaptive chunking ($C < T$) at $T \ge 16{,}384$.

---

## 8. Reproducibility and Auditability

- **Pinned Public Sources & Environment:** `ByteDance/Ouro-1.4B` (revision `574fa66cb8bf5abdc979642d01cf2b79b16bfab1`, `model.safetensors` SHA-256 `58872a72616c736595b8b7662079c5b12c5a162ec16eae94f21c348dfa9885af`), OpenAI `gsm8k` `train.jsonl` (`17f347dc...`), Hugging Face `THUDM/LongBench` `data.zip` (`cb45b11a...`), Python `3.11.17`, PyTorch `2.11.0+cu130`, Triton `3.6.0`, Transformers `4.56.2`, `NVIDIA GeForce RTX 5090` ($32\text{ GiB}$).
- **Byte-for-Byte Input Reconstruction Without Local Exposure History:** `data/REPRODUCE.md` and `code/paper27_ouro_freqloop/reconstruct_rev2.py` reconstruct `gsm8k_unseen_256.jsonl`, `longbench_e_unseen_160.jsonl`, and `calib32/items.jsonl` directly from the three public sources above using retained canonical IDs and templates, verifying exact SHA-256 matches on all three files (tested end-to-end in isolated `/tmp`).
- **Self-Contained Supplement (`supplement.zip`, $731{,}290\text{ B}$ compressed / $1{,}817{,}114\text{ B}$ expanded, $55$ files):** Contains the complete runnable Python dependency closure ($29$ Python files, $0$ unresolved local imports), `data/REPRODUCE.md`, `figures/fig1_frontier_and_prefill.png`, all $2{,}080$ raw predictions + canonical gold answers, `rtx5090_advancing_live_e2e_complete.json`, `logit_parity_receipt.json` (`chunk = 1024`), `codec_hashes.json`, `ablation_lsm_memtable_prefill.json`, `calibration_receipt.json`, and `SHA256SUMS.json`.
- **Isolated Pure-Stdlib Audit (`python3 -S verify_paper27_rev1.py supplement.zip`):** Independently verifies all file SHA-256s, AST import closure, `chunk = 1024` consistency across manifest/serving/parity, codec SHA-256 links, $24 \times 4$ calibration spectra, pure-stdlib rescoring of all $1{,}280$ GSM8K + $800$ LongBench-E raw predictions (`max_abs_diff = 0`), paired bootstrap CIs + Holm–Bonferroni p-values, all $54$ serving cells (`shadow_bytes = 0`), and all $16$ LSM MemTable serving cells + $16$ exposed-dev KL items + complete-request throughput crossovers. As noted in `data/REPRODUCE.md`, this CPU audit verifies numerical and code consistency of retained artifacts; it does not rerun GPU inference or independently recreate the historical workspace exposure scan.

---

## References

[1] Gao et al. *GaugeRoPE: RoPE-Compatible Executable Latent Attention*. arXiv:2611.20524v1, Nov.\ 2026. https://arxiv.org/html/2611.20524v1

[2] *Midpoint Cross-Iteration KV Prediction and Split-K Compressed Serving for Looped Transformers*. rStation, `kv_cache_pareto_frontier_2`, v1.

[3] *Zero-Training Native-Partial-RoPE Joint Cross-Head MLA with Folded Packed INT4 Decoding for Qwen3.5-4B*. rStation, `kv_cache_pareto_frontier_21`, v1.

[4] *Breaking the Cross-Head Latent Decode Roofline: Tensor-Core Folded INT4 MLA and Depth-Adaptive Rank Allocation for Qwen3.5-4B*. rStation, `kv_cache_pareto_frontier_22`, v1.

[5] Chang et al. *Palu: Compressing KV-Cache with Low-Rank Projection*. arXiv:2407.21118, 2024. https://arxiv.org/abs/2407.21118

[6] Ji et al. *Towards Economical Inference: Enabling DeepSeek's Multi-Head Latent Attention in Any Transformer-based LLMs (MHA2MLA)*. arXiv:2502.14837, 2025. https://arxiv.org/abs/2502.14837

[7] Cheong and Yoo. *LoopVQ: Sub 1-bit KV Cache Quantization for Looped Transformers*. arXiv:2611.05304, 2026. https://arxiv.org/abs/2611.05304

[8] Liu et al. *KIVI: A Tuning-Free Asymmetric 2bit Quantization for KV Cache*. ICML 2024. https://arxiv.org/abs/2402.02750

[9] Rahul Krishnan and Volker Schulz. *A JoLT for the KV cache: Near-Lossless KV Cache Compression via Joint Rank-bit Allocation*. arXiv:2607.12550v4, 2026. https://arxiv.org/abs/2607.12550v4

[10] Rahul Krishnan and Volker Schulz. *Tensor Decomposition of Transformer Key-Value Caches: Spectral Structure and Format Comparison*. arXiv:2609.28029v1, 2026. https://arxiv.org/abs/2609.28029v1

[11] *Unified Zero-Materialization Serving Across Weight-Tied Recurrence and Untied Hybrid Depth*. rStation, `kv_cache_pareto_frontier_7`, v1.
