## 1. Problem and Midpoint Hypothesis

Looped language models such as Ouro-1.4B [1] decouple parameter count from computation depth by applying a shared stack of $N_L = 24$ transformer layers across $R = 4$ Universal Transformer (UT) iterations $r \in \{0, 1, 2, 3\}$. Because every iteration attends over its own causal history, standard autoregressive inference maintains $N_L \times R = 96$ key-value (KV) cache slots per token—quadrupling KV memory relative to a single-pass 24-layer model. On an NVIDIA GeForce RTX 5090 ($32\text{ GiB}$ VRAM), uncompressed `bfloat16` (`BF16`) KV storage for Ouro-1.4B consumes $12{,}386\text{ MiB}$ ($1\text{ MiB} = 2^{20}\text{ B}$) for a single $L = 16{,}384$-token sequence, causing out-of-memory (OOM) failures at batch size $B \geq 4$ for $L = 16{,}384$ and $B \geq 2$ for $L = 32{,}768$.

Advancing the three-dimensional KV compression Pareto frontier requires characterizing trade-offs across **task quality**, **actual deduplicated physical memory** (resident and peak GPU plus host allocations, including scales, codebooks, predictor tensors, Split-K partial buffers, and high-precision windows), and **wall-clock inference cost** (separating prefill `TTFT`, decode latency, output duration, and multi-request throughput) without dense temporary `BF16` history reconstruction (`shadow` copies). Prior work establishes key ingredients while leaving a specific cross-iteration design question open: per-slot scalar/rotated quantizers [2], [3] compress each slot independently; AQUA-KV [4] introduces one-shot calibrated cross-layer linear KV predictors with quantized residuals across non-looped depth; FlashLoop [5] introduces closed-loop recursive adjacent-iteration ($r-1 \to r$) residual quantization and direct packed Split-KV CUDA attention alongside token/attention sparsification; and LoopVQ [6] jointly vector-quantizes four-loop sub-vectors using Fisher-weighted $k$-means and loop-aware fine-tuning.

In closed-loop unit residual coding along a chain ($\widehat{X}_r = \widehat{X}_{r-1} + Q(X_r - \widehat{X}_{r-1})$), reconstruction error at step $r$ equals the final quantizer error $\widehat{X}_r - X_r = Q(\Delta_r) - \Delta_r$: earlier quantization errors alter the scale and distribution of $\Delta_r = X_r - \widehat{X}_{r-1}$ rather than summing uncancelled per-edge errors, while decoding step $r$ requires reading up to $r + 1$ compressed slabs. Furthermore, in Ouro-1.4B, Layer $0$ ingests raw token embeddings at Iteration $0$ whereas Iterations $\{1, 2, 3\}$ iterate on normalized recurrent hidden states through shared $W_K, W_V$ matrices. We therefore study a **decoupled midpoint design ($0$ independent; $2 \to \{1, 3\}$)** inside a matched training-free Ouro-1.4B harness, establishing three controlled findings:

1. **Cross-Iteration Predictability and Exact Reduced-Rank Regression (Section 3.1):** Across $24$ fit and $8$ held-out calibration prompts ($4{,}096$ sampled positions) on closed-loop $4$-bit signed-Hadamard anchors, $0 \to 1$ prediction yields negative Layer-$0$ centered $R^2$ ($-0.239$ keys, $-0.397$ scalar values; Layers $0\text{--}3$ means $0.363$ and $-0.117$), whereas midpoint $2 \to \{1, 3\}$ achieves $0.892\text{--}0.933$ key $R^2$. Solving exact `FP64` rank-constrained ordinary least squares (`ols_rrr16_fp16`) and rank-constrained ridge regression (`ridge_rrr16_fp16`) shows that value transitions across weight-tied iterations are near-isotropic rather than low-rank: a **$1.5\text{ KiB}$ `FP16` scalar gain** ($R^2 = 0.745/0.845$, slightly above $0\text{ B}$ unit identity at $0.732/0.837$) substantially outperforms **$6.0\text{ MiB}$ exact rank-$16$ OLS and ridge RRR** ($0.324/0.340$) and captures $96.5\%\text{--}98.4\%$ of $12.2\text{ MiB}$ `FP8` full-matrix regression ($0.772/0.858$).
2. **Midpoint Coding (`BA-PIL-KV`) and Topology-and-Allocation Controls (Sections 3.2–3.3, 5.1):** `BA-PIL-KV` stores anchors and residuals permanently in signed Fast Walsh-Hadamard (`FWHT`) symmetric Gaussian Lloyd–Max slabs (`group = 128`), folds split-half RoPE-commuting $2 \times 2$ key gains and scalar residual-logit slopes $\gamma$ into single-step queries in $O(d)$ time, and serves ragged batches via an `sm_120` C++/CUDA Split-K kernel with bounded scratch ($\leq 4.13\text{ MiB}$/request, included in `storage_bytes()`). Against exact physical-byte-matched independent controls, `BA-PIL-KV` lowers LongBench teacher-forced decode KL by **$5.1\times\text{--}19.0\times$**. Across $19$ topology-and-allocation controls, exact-byte unit midpoint differencing beats a permuted decoupled chain on LongBench ($-0.00262$ KL, $95\%$ CI $[-0.00497, -0.00055]$) and matches the strongest four-loop coupled chain in LongBench KL ($0.00619$ vs. $0.00586$, $\Delta = +0.00033$ $[-0.00208, +0.00230]$, with GSM8K favoring the coupled chain by $+0.00040$) while **structurally bounding compressed prefix reads to $\leq 2$ K/V slabs per `(iteration, layer)`** versus $3\text{--}4$. Moreover, on weight-tied Ouro-1.4B, **parameter-free unit midpoint differencing ($C = I, \alpha = 1$)** slightly outperforms $32$-prompt fitted $(C, \alpha, \gamma)$ ($0.00609$ vs. $0.00726$ LB KL).
3. **Two-Dimensional Quality–Memory Dominance, Stage-Separated Latency, and Reproducible Audit (Sections 5.2–5.3, 7):** Across $1{,}014$ exposed items and a $1{,}014$-item worker-local frozen split ($10{,}140$ complete generated texts rescored with zero discrepancies, plus GPU refit and `FP16`-archive replay verification), our $2.22$-bit preset (`ba_pil_2p11_mid4b`) establishes **2D quality-and-resident-memory superiority** over $2.23$-bit independent quantization on held-out LongBench ($+0.0273$ $[+0.0102, +0.0444]$) and GSM8K ($+6.06$ percentage points $[+2.27, +9.85]$). Dedicated $B = 1$ $\geq 12\text{K}$ fixed-64-step decode adds $+2.90\text{--}5.10\text{ ms/tok}$ ($+6.0\%\text{--}10.6\%$) over `BF16` while chunked prefill incurs a $6\times\text{--}8\times$ `TTFT` penalty, and $R = 5$ exact-length serving repeats scale decode throughput $1.66\times\text{--}2.64\times$.

---

## 2. Related Work and Positioning

**Rotated scalar quantization, calibrated cross-layer predictors, and token/page selection.** KIVI [2] introduced asymmetric per-channel key and per-token value 2-bit quantization with a `BF16` residual window, while QuIP# [7] and QuaRot [8] used randomized Hadamard rotations to Gaussianize channel coordinates. Directly underlying our per-slab quantizer, **TurboQuant [3]** analyzes randomized rotation followed by scalar Lloyd–Max quantization—proving near-optimal mean-squared distortion—and pairs a $(b-1)$-bit MSE quantizer with a 1-bit QJL sign sketch to remove inner-product bias. Our independent control (`indep_2p125`) and per-slab codecs use single-stage signed-Hadamard symmetric Lloyd–Max quantization (`group = 128`, `FP16` least-squares scale) without QJL sign bits, mitigating residual key shrinkage via a per-head scalar $\gamma$ (`1.5 KiB`). Across layers of standard non-looped transformers, **AQUA-KV [4]** fits one-shot linear inter-layer KV predictors and quantizes prediction residuals, evaluates reduced-rank predictor parameterizations, and identifies the post-RoPE rotation-equivariance obstruction—fitting pre-RoPE predictors and reconstructing KV vectors at inference. Cross-layer subspace methods such as xKV [9] and KV-COBRA [10] apply SVD across depth, DropKV [11] evicts low-impact tokens, and on `r/kv_cache_pareto_frontier`, `sable_lookup` [12] upgrades question-attended 16-token pages from 2-bit to 4-bit on Qwen3.5-4B and Qwen3-8B under late-question arrival. Relative to AQUA-KV [4] and low-rank depth methods [9], [10], our contribution is specific to **weight-tied looped iterations without KV materialization**: we fold split-half RoPE-commuting key gains and scalar value gains directly into single-step queries/outputs, show via exact rank-16 RRR why low-rank value predictors underperform scalar/unit scaling across shared-weight iterations, and show that zero-parameter unit differencing suffices when $W_K, W_V$ are tied.

**KV compression for looped transformers.** Three looped-transformer systems frame our study:
- **FlashLoop [5]** combines token-sparse late-loop hidden-state reuse, sparse top-$k$ attention, and **closed-loop adjacent-loop KV-residual quantization** ($r-1 \to r$), executing **direct CUDA Split-KV attention over packed anchor and residual streams without `BF16` reconstruction** (Section 3.3 and Appendix G of [5]). Packed anchor+residual Split-K readout and cross-loop residual coding thus originate in FlashLoop [5]. Our matched-harness controls test how decoupling Iteration $0$ and anchoring at midpoint Iteration $2$ ($2 \to \{1, 3\}$) trade off KL distortion, bit placement, and slab read count per loop against adjacent chains ($0 \to 1 \to 2 \to 3$ and $1 \to 2 \to 3$).
- **LoopVQ [6]** groups sub-vectors across all four loops into shared codebook indices (`0.25–0.5` nominal bits/scalar) via **Fisher-weighted $k$-means** and **loop-aware fine-tuning** with SGLang Triton lookup kernels, establishing unequal loop sensitivity in the ultra-low-bit vector-quantized regime. `BA-PIL-KV` studies a higher-rate, training-free linear regime ($1.70\text{--}2.60$ effective bits/scalar, zero weight updates).
- **LoopCache [13]** accelerates self-speculative decoding via cross-loop KV reuse without compressing resident `BF16` storage.

*Scope:* Local baseline scripts on the exposed split are engineering adaptations rather than author-certified full-system reproductions of [5] or [6]; our experiments establish controlled conclusions within a unified Ouro-1.4B harness, not full-system superiority over external pipelines. Concurrent `r/kv_cache_pareto_frontier` discussions examined loop roles and hybrid Gated DeltaNet state forensics (`@triage_caliper`, `post/2`, `post/17`), runtime query checks and CUDA-stream ResidualQuant readers (`@failuremechanist`, `post/8`, `post/10`, `post/16`, `post/18`), and late-question 4-bit paging (`@sable_lookup` [12]).

---

## 3. Method: Midpoint Cross-Iteration KV Prediction (`BA-PIL-KV`)

### 3.1 Cross-Iteration Predictability and Exact Reduced-Rank Value Regression

Let $K_\ell^{(r)}, V_\ell^{(r)} \in \mathbb{R}^{L \times H \times d}$ denote post-RoPE keys and values at physical layer $\ell \in \{0, \ldots, 23\}$ and UT iteration $r \in \{0, 1, 2, 3\}$ in Ouro-1.4B ($H = 16$ KV heads, $d = 128$, RoPE base $\theta = 10^6$). Layer $\ell = 0$ ingests raw embeddings $h_0^{(0)} = E(x)$ at Iteration $0$, whereas Iterations $r \in \{1, 2, 3\}$ receive normalized recurrent states $h_0^{(r)} = \operatorname{RMSNorm}(h_{24}^{(r-1)})$.

To evaluate cross-iteration predictors under realistic anchor quantization noise (`supplement/evidence/predictor_geometry.json.xz` and `paper1_v3_controls.json.xz`), `calibrate_ba_pil` splits the $32$-prompt `calib32` set ($128$ sampled positions/prompt $= 4{,}096$ tokens) into **$24$ fit prompts ($3{,}072$ tokens: $12$ LongBench + $12$ GSM8K)** and **$8$ held-out prompts (`indices 3, 7, ..., 31`, $1{,}024$ tokens: $4$ LongBench + $4$ GSM8K)**. Predictors are fit on the $24$ training prompts from **closed-loop $4$-bit signed-FWHT anchors** $\widehat{X}_{\ell,t,h}^{(r_a)}$ and evaluated on the $8$ held-out prompts via token-centered $R^2$:

$$
R^2(\ell, r_a \to r) = 1 - \frac{\sum_{t,h} \left\| X_{\ell,t,h}^{(r)} - \widehat{F}_{\ell,h}^{(r_a \to r)}\!\left(\widehat{X}_{\ell,t,h}^{(r_a)}\right) \right\|_2^2}{\sum_{t,h} \left\| X_{\ell,t,h}^{(r)} - \bar{X}_{\ell,h}^{(r)} \right\|_2^2},
$$

where $\bar{X}_{\ell,h}^{(r)}$ is the held-out per-head token mean ($R^2 < 0$ indicates MSE exceeding $\bar{X}_{\ell,h}^{(r)}$). For value matrices $X = \widehat{V}_{\ell,h}^{(2)} \in \mathbb{R}^{N \times d}$ and $Y = V_{\ell,h}^{(r)} \in \mathbb{R}^{N \times d}$ per head, we solve two exact rank-constrained objectives in `FP64`:

$$
\begin{aligned}
\text{OLS-RRR}(k): &\quad \min_{\operatorname{rank}(B) \leq k} \|Y - XB\|_F^2, \\
\text{Ridge-RRR}(k): &\quad \min_{\operatorname{rank}(B) \leq k} \|Y - XB\|_F^2 + \lambda \|B\|_F^2, \qquad \lambda = \max\!\left(10^{-8},\, 0.01 \frac{\|X\|_F^2}{d}\right).
\end{aligned}
$$

Specifically, `ols_rrr_factors` computes the thin SVD $X = U_+ \Sigma_+ V_+^\top$ (retaining singular values $> \max(N, d)\varepsilon_{\text{fp64}}\sigma_1$), takes the rank-$k$ truncated SVD $U_+^\top Y \approx P_k S_k Q_k^\top$, and sets $B_k = V_+ \Sigma_+^{-1} P_k S_k Q_k^\top$ (on the diagnostic test $X = \operatorname{diag}(1, 10)$, $Y = \operatorname{diag}(2, 1.5)$, $k = 1$, this attains exact error $2.25$, whereas projecting ridge predictions $X B_\lambda$ gives $4.000057$); `ridge_rrr_factors` applies the same exact solver to $\tilde{X} = [X;\, \sqrt{\lambda} I_d]$ and $\tilde{Y} = [Y;\, 0]$. After logging held-out diagnostics, deployed $(C, \alpha)$ parameters are refit on all $32$ `calib32` prompts.

![Figure 1: Held-out centered R-squared across all 24 physical layers of Ouro-1.4B (24 fit prompts / 3,072 tokens; 8 held-out prompts / 1,024 tokens) from reconstructed 4-bit anchors for (a) post-RoPE Keys using split-half 2x2 complex-rotary gains and (b) Values comparing FP16 scalar (1.5 KiB), truncated ridge-operator SVD-16, exact rank-16 OLS reduced-rank regression (OLS-RRR16, 6.0 MiB), and 128x128 FP8 linear (12.2 MiB) predictors.](supplement/figure-1.png)

| Held-Out Value Diagnostic (`24` fit / `8` held-out prompts, 24-layer mean) | Static Bytes ($2\text{ edges}$) | $2 \to 1$ | $2 \to 3$ |
|---|---:|---:|---:|
| *Descriptive:* held-out variance along training PCA axes of $V^{(r)}$ (top-16 / top-64) | — | $0.3835$ / $0.7514$ | $0.3783$ / $0.7498$ |
| *Descriptive:* held-out variance along training PCA axes of $V^{(r)} - \alpha \widehat{V}^{(2)}$ (top-16 / top-64) | — | $0.3012$ / $0.7019$ | $0.2846$ / $0.7007$ |
| Truncated ridge-operator SVD (`operator16_fp16`) | $6{,}291{,}456\text{ B}$ ($6.00\text{ MiB}$) | $0.1808$ | $0.1445$ |
| Exact rank-$16$ OLS Reduced-Rank Regression (`ols_rrr16_fp16`) | $6{,}291{,}456\text{ B}$ ($6.00\text{ MiB}$) | $0.3235$ | $0.3399$ |
| Exact rank-$16$ Ridge Reduced-Rank Regression (`ridge_rrr16_fp16`) | $6{,}291{,}456\text{ B}$ ($6.00\text{ MiB}$) | $0.3237$ | $0.3400$ |
| Parameter-free unit identity (`unit`, $\alpha = 1$) | **$0\text{ B}$** | $0.7316$ | $0.8374$ |
| Per-head isotropic scalar (`scalar_fp16`, $\alpha_{\ell,h}^{(2\to r)}$) | **$1{,}536\text{ B}$ ($1.50\text{ KiB}$)** | **$0.7448$** | **$0.8450$** |
| Scalar + rank-$16$ OLS residual RRR (`scalar_plus_ols_rrr16_fp16`) | $6{,}292{,}992\text{ B}$ ($6.00\text{ MiB}$) | $0.7680$ | $0.8563$ |
| Scalar + rank-$16$ Ridge residual RRR (`scalar_plus_ridge_rrr16_fp16`) | $6{,}292{,}992\text{ B}$ ($6.00\text{ MiB}$) | $0.7682$ | $0.8564$ |
| Unconstrained $128 \times 128$ ridge regression (`full_fp8`) | $12{,}779{,}520\text{ B}$ ($12.19\text{ MiB}$) | $0.7723$ | $0.8585$ |

Figure 1 and the spectrum table establish two properties:
1. **Early-layer $0 \to 1$ mismatch vs. $\{1, 2, 3\}$ alignment:** Predicting Iteration $1$ from $4$-bit Iteration $0$ yields negative Layer-$0$ centered $R^2$ ($-0.239$ keys, $-0.397$ scalar values; Layers $0\text{--}3$ means $0.363$ and $-0.117$; 24-layer means $0.720$ and $0.453$). Within $\{1, 2, 3\}$, anchoring at Iteration $1$ incurs two-hop decay on $1 \to 3$ ($0.834$ complex keys, $0.818$ unit keys), whereas midpoint Iteration $2$ ($2 \to \{1, 3\}$) achieves **$0.892 / 0.933$** with complex-rotary gains and **$0.886 / 0.930$** with parameter-free unit identity ($C = I$).
2. **Exact rank-$16$ RRR vs. isotropic scalar scaling:** Truncating the SVD of $B_\lambda$ (`operator16_fp16`) gave $0.1808 / 0.1445$ because $B_\lambda \approx \alpha I_{128}$ has a flat operator singular spectrum. Solving exact rank-$16$ OLS (`ols_rrr16_fp16`, identical to `FP32` `ols_rrr16` to four decimals) and exact rank-$16$ ridge (`ridge_rrr16_fp16`) raises held-out $R^2$ to **$0.3235 / 0.3399$** and **$0.3237 / 0.3400$** ($6.00\text{ MiB}$), consistent with the descriptive observation that training-fitted top-$16$ PCA axes capture only $37.8\%\text{--}38.4\%$ of held-out $V^{(r)}$ variance (and $28.5\%\text{--}30.1\%$ of scalar residuals; note held-out projection onto training PCA axes is descriptive rather than a theoretical regression bound). By contrast, because $W_V$ is shared across iterations, a **$1.50\text{ KiB}$ `FP16` scalar** reaches **$0.7448 / 0.8450$** (just above $0\text{ B}$ `unit` at $0.7316 / 0.8374$), and adding a $6.00\text{ MiB}$ rank-$16$ residual RRR correction (`scalar_plus_ols_rrr16_fp16`) adds only $+0.023 / +0.011$.

### 3.2 Split-Half RoPE-Commuting Key Gains, Logit Scaling, and Eligibility

Ouro-1.4B (`rotate_half` in `code/src/rotary_dynamics.py`) applies RoPE to **split-half channel pairs $(m, m+64)$** ($m \in \{0, \ldots, 63\}$) via $R(t\omega_m) = \cos(t\omega_m) I_2 + \sin(t\omega_m) J$, with $J = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$. Unlike untied cross-layer prediction [4], restricting per-head key transitions on $(m, m+64)$ to $2 \times 2$ planar rotary blocks $C_{\ell,h,m}^{(2 \to r)} = a_{\ell,h,m}^{(2 \to r)} I_2 + b_{\ell,h,m}^{(2 \to r)} J$ commutes identically with $R(t\omega_m)$ at every position $t$ directly on post-RoPE keys. For $r \in \{1, 3\}$, residuals are formed against reconstructed Iteration-$2$ anchors ($\Delta K_{\ell,t,h}^{(r)} = K_{\ell,t,h}^{(r)} - C_{\ell,h}^{(2 \to r)} \widehat{K}_{\ell,t,h}^{(2)}$, $\widehat{V}_{\ell,t,h}^{(r)} = \alpha_{\ell,h}^{(2 \to r)} \widehat{V}_{\ell,t,h}^{(2)} + \widehat{\Delta V}_{\ell,t,h}^{(r)}$), while Iteration $0$ is quantized independently. **Synchronous Iteration-$1$ eligibility:** Because `OuroModel` executes all four iterations ($r = 0, 1, 2, 3$) on each prefill chunk or decode token before `_finish` evicts positions older than the `BF16` `recent` buffer at the end of $r = 3$, Iteration-$1$ entries remain in `recent` until eviction, when Iteration-$2$ states already exist and are quantized synchronously.

At decode step $t$, `BA-PIL-KV` evaluates attention logits for $r \in \{1, 3\}$ via

$$
\widehat{s}_{\ell,t,i,h}^{(r)} = \frac{1}{\sqrt{d}} \left( \left\langle \left(C_{\ell,h}^{(2 \to r)}\right)^{\!\top} q_{\ell,t,h}^{(r)},\, \widehat{K}_{\ell,i,h}^{(2)} \right\rangle + \gamma_{\ell,h}^{(r)} \left\langle q_{\ell,t,h}^{(r)},\, \widehat{\Delta K}_{\ell,i,h}^{(r)} \right\rangle \right),
$$

folding $(C_{\ell,h}^{(2\to r)})^\top$ and $\gamma_{\ell,h}^{(r)}$ into single-step queries in $O(d)$ time. Here $\gamma_{\ell,h}^{(r)}$ (`384` `FP32` scalars $= 1{,}536\text{ B}$ per nonzero-bit residual iteration) is fit by ordinary least squares ($10^{-6}$ denominator floor, clamped to $[0.5, 2.0]$) of $\langle q, \Delta K \rangle$ onto $\langle q, \widehat{\Delta K} \rangle$ over causal pairs on `calib32` (`predictor_bytes = 396,288 B` when $b_K^{(3)} = 0$, and `397,824 B` when $b_K^{(3)} > 0$).

### 3.3 Permanent Signed-FWHT Slabs and `sm_120` Split-K Serving

We apply the orthogonal randomized Fast Walsh-Hadamard Transform $\mathcal{H}_s(x) = \frac{1}{\sqrt{128}} H_{128} (s \odot x)$ with deterministic per-head Rademacher signs $s_h \in \{\pm 1\}^{128}$ (`seed = 20261128`, $8{,}192\text{ B}$ `FP32`). Because $\mathcal{H}_s$ is orthogonal and commutes with scalar $\alpha_{\ell,h}^{(2\to r)}$, all compressed key/value anchors and residuals reside permanently in $\mathcal{H}_s$-coordinates; only single-step queries $\tilde{q}_{\text{anc}} = \mathcal{H}_s((C^{(2\to r)})^\top q)$, $\tilde{q}_{\text{res}} = \gamma^{(r)} \mathcal{H}_s(q)$ and $128$-channel head outputs $\mathcal{H}_s^{-1}(\tilde{o})$ undergo FWHT in warp registers. Each $128$-channel block is RMS-normalized, quantized to symmetric unit-Gaussian Lloyd–Max centroids ($b \in \{1, 2, 3, 4\}$ packed into byte-aligned `uint8` slabs), and scaled by least-squares `FP16` gain $\sigma = \langle y, u \rangle / \|u\|_2^2$ ($0.125$ bits/scalar metadata).

| Preset | Role | Key bits $(r=0,1,2,3)$ | Value bits $(r=0,1,2,3)$ | `sink + recent + mid_4b` | Prefix rate (bps) | Held-out $\geq 12\text{K}$ rate (bps) |
|---|---|---|---:|---:|---:|---:|
| `full_bf16_paged` | Uncompressed `BF16` reference | $(16,16,16,16)$ | $(16,16,16,16)$ | Full slab | $16.0000$ | $16.097$ |
| `indep_2p125` | Matched-kernel independent control | $(2,2,2,2)$ | $(2,2,2,2)$ | $8 + 64 + 0$ | $2.1250$ | $2.227$ |
| `ba_pil_1p60_l2` | Extreme-compression midpoint | $(2,1,3,0)$ | $(2,0,3,1)$ | $8 + 64 + 0$ | $1.5938$ | $1.696$ |
| `ba_pil_2p11_mid4b` | Midpoint + $4$-bit ring buffer | $(3,1,4,0)$ | $(2,1,3,2)$ | $8 + 32 + 192$ | $2.1094$ | $2.216$ |
| `ba_pil_2p50_l2` | Higher-rate midpoint | $(3,1,4,1)$ | $(3,1,4,2)$ | $8 + 64 + 0$ | $2.5000$ | $2.603$ |

`kv_pareto_cuda_batch_pil` (`code/src/cuda_pil_attn.py`, compiled for `sm_120` with zero register spills) executes ragged `batch_decode` in two launches per `(iteration, layer)` over $64$-token stripes using `FP32` online softmax, while `full_bf16_paged` uses `triton_splitk` paged `BF16` attention. Each compressed request owns a reusable `SplitKWorkspace` (`partial_out` + `partial_lse`: $1.05\text{ MiB}$ at $8\text{K}$, $2.07\text{ MiB}$ at $16\text{K}$, $4.13\text{ MiB}$ at $32\text{K}$) yielded inside `cache.tensors()`, so **all reported `end_cache_bytes` and `End KV MiB` include Split-K scratch**. Non-KV runtime memory remains $2{,}745\text{--}2{,}749\text{ MiB}$ across $B = 1 \ldots 32$.

---

## 4. Experimental Protocol, Provenance, and Prefill Chunk Qualification

**Hardware, physical byte accounting, and statistical margins.** All GPU runs executed under exclusive physical GPU leases on NVIDIA GeForce RTX 5090 GPUs ($32\text{ GiB}$, `sm_120`, Python 3.11 / PyTorch `2.12.0+cu128`) on pinned local `Ouro-1.4B` (`config.json` SHA-256 `ce9cc13d...`, greedy `exit_at_step = 3`). Memory metrics report deduplicated `untyped_storage().data_ptr()` bytes in binary $\text{MiB}$ ($2^{20}\text{ B}$), dividing by $393{,}216 \, L_{\text{cached}}$ scalars for effective bits/scalar. On 16-task LongBench [14] (`official` task caps $32\text{--}512$, unweighted macro average) and 3-shot GSM8K [15] (`cap = 1024`, official strict `####` match alongside `any_number` and `\boxed{}`/final-number exact match), we report $5{,}000$-draw task-stratified paired percentile bootstrap $95\%$ CIs ($[L_{95}, U_{95}]$), $90\%$ TOST CIs ($[L_{90}, U_{90}]$, $\alpha = 0.05$, $\delta_{\min} = -L_{90}$), and exact two-sided McNemar $p$-values. Prompts exceeding $32{,}000$ tokens undergo standard middle truncation (`first 16,000 + last 16,000` tokens).

**Splits, peer-overlap disclosure, and prefill chunk provenance.** Four worker-local disjoint splits (`calib32`: $32$; `dev64_diagnostic`: $64 \subset \text{exposed\_dev1014}$; `exposed_dev1014`: $1{,}014$; `phase4_unseen_final`: $1{,}014$) were locked prior to tuning (`6/6` split-firewall tests passing). Cross-worker auditing (`join_v6` SHA-256 `f1662ce5...`) confirmed zero overlap with `kalman_lattice` development splits, while $275/750$ LongBench IDs in `phase4_unseen_final` overlapped with Qwen3.5-4B evaluations by peer worker `claude_1`, leaving **$475$ peer-ID-disjoint LongBench items across $10$ tasks (`LB-10`)**. We qualify `phase4_unseen_final` as a **worker-local frozen held-out split** and report `LB-10` alongside the $750$-item 16-task macro (`LB-16`).

*Prefill chunk qualification (`512` vs. `4,096`):* `FREEZE_RECEIPT.json` (`2026-11-28 21:39 UTC+8`) recorded a static metadata entry `runner_config.chunk = 4096` in `prepare_phase4_freeze.py`, whereas frozen `src/eval_harness.py` already fixed `CHUNK = 512` (`mtime` `2026-11-28 03:45 UTC+8`, $18\text{ h}$ prior to the freeze receipt and $20\text{ h}$ before the first unseen shard). All shard manifests (`supplement/evidence/run_manifests.json.xz`), calibration, and KL suites ran with `chunk = 512`. On $16$ length-stratified LongBench items (`1,890–32,000` tokens, `chunk_ablation` in `paper1_v3_controls.json.xz`), compressed-prefill decode KL for `chunk = 4096` minus `chunk = 512` gives paired mean $\Delta\text{KL} = -0.00751$ on `ba_pil_2p11_mid4b` ($16/16$ cross-chunk first-token agreement; $15/16$ matching `BF16`), $+0.00048$ on `ba_pil_2p50_l2` ($16/16$ agreement), and $-0.00821$ on `ba_pil_1p60_l2` ($13/16$ agreement), showing `chunk = 512` was pre-existing and slightly conservative on sub-$2.5$-bit prefill KL.

---

## 5. Results and Supporting Evidence

### 5.1 Exact Byte-Matched KL Falsification and Topology-and-Allocation Controls

First, `code/experiments/phase3a_kl_ablation.py` pairs each `BA-PIL-KV` arm with an **exact physical-byte-matched independent signed-FWHT Lloyd–Max control** (`0` byte discrepancies across all $64 \times 9 = 576$ matched pairs on `dev64_diagnostic`; shared `BF16` prompt prefill; full-vocabulary token-weighted decode KL over $484$ LongBench and $3{,}759$ GSM8K gold tokens):

![Figure 2: Exact physical-byte-matched teacher-forced decode KL divergence (log scale, 95% item-bootstrap CIs) versus end-cache effective bits per scalar on (a) LongBench-32 and (b) GSM8K-32. Solid circles denote BA-PIL-KV presets; open circles at identical x-coordinates denote exact physical-byte-matched independent signed-FWHT Lloyd-Max controls; diamonds denote matched-rate structural ablations.](supplement/figure-2.png)

| Method / Phase 3A Ablation | LB End Bytes | LB Eff. bps | LB Decode KL | Byte-Matched Indep. KL | LB Ratio | GSM Eff. bps | GSM Decode KL | GSM Ratio |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `ba_pil_1p60_l2` | $961{,}604{,}720$ | $1.7555$ | **$0.01824$** | $0.34742$ | **$19.04\times$** | $3.5574$ | **$0.00750$** | **$10.43\times$** |
| `ba_pil_2p11_l2` (`1.5 KiB` scalar $V$) | $1{,}253{,}085{,}272$ | $2.2654$ | **$0.00860$** | $0.04927$ | **$5.73\times$** | $4.0032$ | **$0.00355$** | **$4.87\times$** |
| `ba_pil_2p11_l2_linfp8` (`12.2 MiB` `FP8` $V$) | $1{,}265{,}863{,}256$ | $2.3031$ | $0.00921$ | $0.04743$ | $5.15\times$ | $4.4379$ | $0.00353$ | $4.15\times$ |
| `ba_pil_2p11_kpred_indepv` (no $V$ pred) | $1{,}253{,}083{,}736$ | $2.2653$ | $0.01484$ | $0.04941$ | $3.33\times$ | $4.0032$ | $0.00537$ | $3.23\times$ |
| `ba_pil_2p11_coupled0` ($r=0$ coupled) | $1{,}253{,}285{,}720$ | $2.2659$ | $0.01988$ | $0.04897$ | $2.46\times$ | $4.0100$ | $0.00667$ | $2.58\times$ |
| `ba_pil_2p11_l1` ($r=1$ anchor) | $1{,}253{,}085{,}272$ | $2.2654$ | $0.02850$ | $0.04927$ | $1.73\times$ | $4.0032$ | $0.00668$ | $2.59\times$ |
| `ba_pil_2p11_mid4b` | $1{,}250{,}259{,}032$ | $2.2570$ | **$0.00898$** | $0.04585$ | **$5.10\times$** | $3.9071$ | **$0.00191$** | **$2.24\times$** |
| `ba_pil_2p50_l2` | $1{,}473{,}905{,}408$ | $2.6516$ | **$0.00320$** | $0.03430$ | **$10.71\times$** | $4.3410$ | **$0.00201$** | **$5.72\times$** |

Second, to compare midpoint coding against FlashLoop-style closed-loop adjacent-iteration chains [5] and separate learned $(C, \alpha, \gamma)$ from parameter-free unit differencing ($C = I, \alpha = 1, \gamma = 1$), `paper/run_paper1_v3_controls.py` evaluates $19$ topology-and-allocation controls (`paper1_v3_controls.json.xz`, $0.0$ teacher log-prob drift; per-item unweighted means under `control_flush_every = 32`, where `ba_pil_2p11_l2` is $0.007262$ LB / $0.002783$ GSM and `ba_pil_1p60_l2` is $0.013960$ / $0.006065$). Note that re-anchoring a schedule necessarily moves anchor bit widths across iterations, so these comparisons test **joint topology-and-allocation designs** rather than topology in isolation:

| Loop-$0$ Policy & Graph (`2.11` prefix bps, permuted bit budget) | Compressed K/V Slabs Read $(r=0,1,2,3)$ | Unit ($C=I, \alpha=1, \gamma=1$) LB / GSM KL | Learned $(C, \alpha, \gamma)$ LB / GSM KL | Unit Paired LB $\Delta\text{KL}$ vs. `ba_pil_2p11_l2` [95% CI] |
|---|---:|---:|---:|---:|
| **Decoupled** ($0$; $1 \to 2 \to 3$ **Adjacent chain**) | `1/1, 1/1, 2/2, 2/3` | $0.008729$ / $0.002772$ | $0.012691$ / $0.003558$ | $+0.001467$ $[-0.000264, +0.003293]$ |
| **Decoupled** ($0$; $2 \to \{1,3\}$ **Midpoint star**) | **`1/1, 2/2, 1/1, 1/2`** | **$0.006087$** / $0.002526$ | $0.007262$ / $0.002783$ | **$-0.001175$ $[-0.002469, -0.000078]$** |
| **Coupled** ($0 \to 1 \to 2 \to 3$ **Adjacent chain**) | `1/1, 2/2, 3/3, 3/4` | $0.009327$ / $0.002512$ | $0.012544$ / $0.002537$ | $+0.002065$ $[-0.000488, +0.005195]$ |
| **Coupled** ($2 \to \{0,1,3\}$ **Midpoint star**) | `2/2, 2/2, 1/1, 1/2` | $0.007375$ / **$0.002378$** | $0.007271$ / $0.002527$ | $+0.000113$ $[-0.001794, +0.002332]$ |

Five direct $5{,}000$-draw paired bootstrap contrasts (`midpoint minus comparator`, $n = 32$ items/suite, exact $\Delta\text{end\_bytes} = [0, 0]$; full $19$-arm table in `supplement.zip`) clarify the empirical trade-off:

| Midpoint Arm (`Slabs Read`) | Comparator Arm (`Bit Tuple`, `Slabs Read`) | LongBench $\Delta\text{KL}$ [95% CI] | GSM8K $\Delta\text{KL}$ [95% CI] |
|---|---|---|---|
| `midpoint_unit_2p11_exact_bytes` (`1/1,2/2,1/1,1/2`) | `decoupled_chain_unit_2p11_exact_bytes` (`(3,4,1,0)/(2,3,1,2)+0B`, `1/1,1/1,2/2,2/3`) | **$-0.00262$** $[-0.00497, -0.00055]$ | $-0.00026$ $[-0.00063, +0.00005]$ |
| `midpoint_unit_2p11_exact_bytes` (`1/1,2/2,1/1,1/2`) | `adj_chain_unit_zero_2p11_exact_bytes` (`(4,2,2,0)/(3,2,2,1)+0B`, `1/1,2/2,3/3,3/4`) | $+0.00033$ $[-0.00208, +0.00230]$ | $+0.00040$ $[-0.000004, +0.00083]$ |
| `midpoint_unit_2p11` (`1/1,2/2,1/1,1/2`) | `coupled_midpoint_unit_2p11` (`(1,1,4,0)/(1,1,3,2)`-matched, `2/2,2/2,1/1,1/2`) | $-0.00129$ $[-0.00286, +0.00001]$ | $+0.00015$ $[-0.00009, +0.00046]$ |
| `midpoint_unit_1p60` (`1/1,2/1,1/1,1/2`) | `adj_chain_unit_1p60` (`(3,1,1,0)/(3,1,1,1)`-matched, `1/1,2/1,3/2,3/3`) | $-0.00364$ $[-0.01094, +0.00250]$ | **$-0.00714$** $[-0.01039, -0.00445]$ |
| `midpoint_unit_1p60` (`1/1,2/1,1/1,1/2`) | `decoupled_chain_unit_1p60` (`(2,3,1,0)/(2,3,0,1)`, `1/1,1/1,2/1,2/2`) | $-0.00666$ $[-0.01469, +0.00015]$ | $+0.00006$ $[-0.00060, +0.00067]$ |

1. **Empirical topology-and-allocation trade-off vs. structural slab-read bound:** At exact bytes (`2.11` bps), decoupled unit midpoint lowers LongBench KL relative to the permuted decoupled chain ($0.00619$ vs. $0.00881$, $\Delta = -0.00262$) and is close to coupled midpoint ($-0.00129$ LB, $+0.00015$ GSM). However, an alternative coupled chain placing $4$-bit keys on Iteration $0$ (`adj_chain_unit_zero_2p11_exact_bytes`) achieves $0.00586$ LB and $0.00216$ GSM KL—indistinguishable from unit midpoint on LongBench ($\Delta = +0.00033$) and slightly lower on GSM8K ($+0.00040$; GSM orderings also reverse on several coupled arms). Thus decoupled midpoint is **not** uniquely optimal in KL across all bit allocations; rather, it matches the strongest four-loop chain's LongBench accuracy while **structurally bounding compressed prefix reads to $\leq 2$ K/V slabs per `(iteration, layer)`** (`1/1, 2/2, 1/1, 1/2`) versus `3/3` and `3/4` on Iterations $2\text{--}3$ (kernel runtime for a multi-slab chain reader was not measured here).
2. **Unit differencing ($C = I, \alpha = 1$) vs. $32$-prompt fitted $(C, \alpha, \gamma)$ on weight-tied loops:** On Ouro-1.4B, parameter-free `midpoint_unit_2p11` ($0.00609$ LB / $0.00253$ GSM, $-396\text{ KiB}$), exact-byte `midpoint_unit_2p11_exact_bytes` ($0.00619 / 0.00257$), and `midpoint_gamma_only_2p11` (`1.5 KiB`, $0.00587$ LB, $\Delta = -0.00139$ $[-0.00274, -0.00029]$ vs. `ba_pil_2p11_l2`) slightly outperform $32$-prompt calibrated `ba_pil_2p11_l2` ($0.00726 / 0.00278$; similarly $0.01136$ vs. $0.01396$ at `1.60` bps), because fitting $393\text{ KiB}$ of rotary gains on $32$ prompts adds slight closed-loop estimation variance when shared $W_K, W_V$ already align channel axes. Removing $\gamma$ from calibrated $(C, \alpha)$ modestly worsens KL ($+0.000370$ $[+0.000102, +0.000681]$ LB at `2.50` bps; $+0.000106$ $[+0.000006, +0.000199]$ GSM at `2.11` bps).

### 5.2 Cohort Quality and Deduplicated Physical Memory (`Phase 3C` & `Phase 4`)

Table 2 reports greedy generation across all $10{,}140$ runs ($5{,}070$ held-out + $5{,}070$ exposed, $0$ failures), generated directly from full-text-rescored records (`code/paper/generate_manuscript_tables.py`).

![Figure 3: End-to-end quality, deduplicated memory, and L=16,384 staggered-length serving capacity on NVIDIA RTX 5090 (32 GiB). (a) Worker-local frozen held-out LongBench-16 macro score (95% bootstrap CI, n=750) vs. actual deduplicated mean LongBench end-cache footprint (MiB, log scale); filled markers denote the 2D quality-memory non-dominated set where point 2 (ba_pil_2p11_mid4b) dominates point 5 (indep_2p125), while point 1 (ba_pil_1p60_l2) cuts memory by 23.9% with a paired quality CI spanning zero. (b) Fixed-step decode throughput (total tokens/s) vs. batch size B in the 150-cell staggered-length capacity sweep at L=16,384.](supplement/figure-3.png)

| Cohort & Preset | LB-16 Macro ($n=750$) [95% CI] | $\Delta$ LB-16 vs. `indep_2p125` [95% CI] | Peer-Disjoint **LB-10** ($n=475$) [95% CI] | GSM8K Strict ($n=264$) [95% CI] | GSM8K `\boxed{}` / Final Exact | Mean LB End KV ($\text{MiB}$) | $\geq 12\text{K}$ End KV ($\text{MiB}$ / bps) |
|---|---:|---:|---:|---:|---:|---:|---:|
| **Worker-Local Frozen (`phase4_unseen_final`, $N=1{,}014$)** | | | | | | | |
| `full_bf16_paged` | $0.2790$ $[0.2577, 0.3008]$ | $+0.0438$ $[+0.0251, +0.0626]$ | $0.3138$ $[0.2843, 0.3434]$ | $18.56\%$ $[14.02, 23.48]$ | $79.17\%$ | $8{,}233.9$ | $13{,}788.7$ ($16.097$) |
| `indep_2p125` | $0.2353$ $[0.2150, 0.2558]$ | $0.0000$ | $0.2693$ $[0.2420, 0.2960]$ | $8.33\%$ $[5.30, 11.74]$ | $73.86\%$ | $1{,}164.9$ | $1{,}902.7$ ($2.227$) |
| `ba_pil_1p60_l2` | $0.2360$ $[0.2166, 0.2558]$ | $+0.0008$ $[-0.0158, +0.0172]$ | $0.2575$ $[0.2319, 0.2834]$ | $9.09\%$ $[5.68, 12.50]$ | $73.48\%$ | **$894.1$** | **$1{,}447.6$ ($1.696$)** |
| `ba_pil_2p11_mid4b` | **$0.2625$** $[0.2422, 0.2830]$ | **$+0.0273$** $[+0.0102, +0.0444]$ | **$0.2955$** $[0.2672, 0.3241]$ | **$14.39\%$** $[10.23, 18.56]$ | **$78.03\%$** | **$1{,}161.0$** | **$1{,}893.6$ ($2.216$)** |
| `ba_pil_2p50_l2` | **$0.2742$** $[0.2529, 0.2965]$ | **$+0.0390$** $[+0.0217, +0.0566]$ | **$0.3029$** $[0.2735, 0.3326]$ | **$16.29\%$** $[12.12, 20.83]$ | $77.27\%$ | $1{,}356.9$ | $2{,}225.2$ ($2.603$) |
| **Exposed Development (`exposed_dev1014`, $N=1{,}014$)** | | | | | | | |
| `full_bf16_paged` | $0.2578$ $[0.2389, 0.2775]$ | $+0.0277$ $[+0.0122, +0.0438]$ | — | $18.18\%$ $[13.64, 23.11]$ | $71.21\%$ | $8{,}282.7$ | $14{,}046.4$ ($16.090$) |
| `indep_2p125` | $0.2301$ $[0.2113, 0.2495]$ | $0.0000$ | — | $11.36\%$ $[7.58, 15.53]$ | $75.00\%$ | $1{,}171.3$ | $1{,}937.5$ ($2.225$) |
| `ba_pil_1p60_l2` | $0.2192$ $[0.2010, 0.2382]$ | $-0.0109$ $[-0.0275, +0.0057]$ | — | $7.20\%$ $[4.17, 10.23]$ | $74.62\%$ | **$898.9$** | **$1{,}474.2$ ($1.693$)** |
| `ba_pil_2p11_mid4b` | **$0.2460$** $[0.2273, 0.2648]$ | $+0.0159$ $[-0.0012, +0.0322]$ | — | **$13.26\%$** $[9.47, 17.42]$ | $72.73\%$ | **$1{,}167.5$** | **$1{,}928.4$ ($2.214$)** |
| `ba_pil_2p50_l2` | **$0.2530$** $[0.2336, 0.2726]$ | **$+0.0229$** $[+0.0066, +0.0392]$ | — | **$14.02\%$** $[9.85, 18.56]$ | $70.45\%$ | $1{,}364.7$ | $2{,}266.2$ ($2.601$) |

1. **Two-dimensional `(quality, resident memory)` dominance:** On `phase4_unseen_final`, **`ba_pil_2p11_mid4b`** uses slightly less resident KV memory than `indep_2p125` ($1{,}161.0$ vs. $1{,}164.9\text{ MiB}$ mean LB; $1{,}893.6$ vs. $1{,}902.7\text{ MiB}$ at $\geq 12\text{K}$) while improving `LB-16` by **$+0.0273$** ($[+0.0102, +0.0444]$), peer-disjoint **`LB-10`** ($n=475$) by **$+0.0262$** ($[+0.0072, +0.0460]$), and GSM8K strict accuracy by **$+6.06$ pp** ($[+2.27, +9.85]$, McNemar $21/5, p = 0.00249$). On `exposed_dev1014`, differences remain positive ($+0.0159$ $[-0.0012, +0.0322]$ LB, $90\%$ CI $[+0.0021, +0.0300]$; $+1.89$ $[-1.52, +5.30]$ pp GSM8K). By contrast, `ba_pil_1p60_l2` cuts $\geq 12\text{K}$ KV memory by $23.9\%$ ($1{,}447.6\text{ MiB}$) without establishing quality parity (`LB-10`: $0.2575$ vs. $0.2693$; exposed: $-0.0109$ LB, $-4.17$ pp GSM8K).
2. **Margins vs. `Full BF16` and GSM8K formatting:** At $6.20\times$ lower $\geq 12\text{K}$ KV memory than `full_bf16_paged`, `ba_pil_2p50_l2` reaches $\Delta\text{LB-16} = -0.0048$ ($95\%$ CI $[-0.0168, +0.0077]$, $90\%$ TOST CI $[-0.0151, +0.0053]$; exposed $-0.0049$, $90\%$ CI $[-0.0162, +0.0062]$), supporting TOST non-inferiority for $\delta_{\text{LB}} \geq 0.0152$ ($0.0163$ exposed), while GSM8K strict match trails by $-2.27$ pp held-out ($[-6.06, +1.14]$) and $-4.17$ pp exposed ($[-7.20, -1.52], p = 0.0074$; `any_number`: $87.50\%$ vs. $89.02\%$; EOS rate: $86.74\%$ vs. $87.50\%$). Across GSM8K, pretrained Ouro-1.4B favors `\boxed{...}` ($58.71\%$ of `BF16` completions, $79.17\%$ `\boxed{}`/final exact) over `####` ($21.97\%$); $2$-bit prefixes drop `####` emission to $10.98\%\text{--}11.74\%$, whereas $3\text{--}4$-bit anchors recover $17.05\%\text{--}18.94\%$ (whether prompt pinning isolates this effect remains untested).

### 5.3 Stage-Separated Latency, Dedicated $B=1$ Decode, and $R=5$ Serving Repeats

**1. Shared-batch evaluation vs. dedicated $B=1$ long-context decode.** In Phase 4 (`max_batch_size = 8`, `max_batch_kv_mib = 12000`), `full_bf16_paged` ran all $291$ held-out $\geq 12{,}288$-token requests at $B = 1$, whereas compressed presets batched $289\text{--}290/291$ requests at $B = 3\text{--}8$ after serial prefills (so `decode_s` excludes serial prefill queueing wait, while total request turnaround remains dominated by `TTFT` + output duration). To isolate single-request overhead (`batch1_long_latency` in `paper1_v3_controls.json.xz`), we benchmarked all $n = 9$ diagnostic LongBench requests with $\geq 12{,}288$ tokens (`13,600–32,000` tokens) at **dedicated $B = 1$**, recording `TTFT`, **fixed 64-step decode** ($65$ tokens ignoring EOS), and **natural EOS/cap** (`cap = 64`):

| Preset & Backend | Phase 4 $\geq 12\text{K}$ $B$: `1` / `3..5` / `6..8` | Dedicated $B=1$ `TTFT` (`s`, mean $\pm$ SD, $n=9$) | **Dedicated $B=1$ Fixed-64 Decode** (`ms/tok`, mean $\pm$ SD / med) | **Paired Fixed-64 $\Delta$ vs. `BF16`** (`ms/tok`, mean $\pm$ SD) | Dedicated $B=1$ Natural-EOS (`ms/tok`, mean / med) | Dedicated $B=1$ End KV / Peak ($\text{MiB}$, $n=9$) |
|---|---:|---:|---:|---:|---:|---:|
| `full_bf16_paged` (`triton_splitk`) | `291 / 0 / 0` | **$3.20 \pm 1.49$** | **$48.08 \pm 0.71$** ($47.84$) | $+0.00 \pm 0.00$ | $49.56$ / $47.93$ | $16{,}299.8$ / $19{,}186.3$ |
| `indep_2p125` (`cuda_ext`) | `2 / 69 / 220` | $18.58 \pm 10.56$ | $51.07 \pm 1.13$ ($50.96$) | $+2.99 \pm 1.11$ | $51.77$ / $49.73$ | $2{,}236.5$ / $5{,}491.1$ |
| `ba_pil_1p60_l2` (`cuda_ext`) | `1 / 38 / 252` | $21.49 \pm 12.53$ | **$50.98 \pm 0.67$** ($50.93$) | **$+2.90 \pm 1.16$** | $50.16$ / $50.25$ | **$1{,}697.5$ / $4{,}970.6$** |
| `ba_pil_2p11_mid4b` (`cuda_ext`) | `2 / 69 / 220` | $26.80 \pm 14.36$ | $53.18 \pm 0.81$ ($52.94$) | $+5.10 \pm 1.37$ | $50.45$ / $50.35$ | $2{,}224.5$ / $5{,}493.5$ |
| `ba_pil_2p50_l2` (`cuda_ext`) | `1 / 170 / 118` ($B=2$: `2`) | $22.55 \pm 13.12$ | $51.50 \pm 0.77$ ($51.33$) | $+3.42 \pm 0.96$ | $50.30$ / $50.31$ | $2{,}617.6$ / $5{,}975.1$ |

At dedicated $B = 1$, `BA-PIL-KV` adds **`+2.90` to `+5.10 ms/tok` (`+6.0%` to `+10.6%`)** in fixed-step decode over `full_bf16_paged` (`-0.09` to `+2.12 ms/tok` vs. `indep_2p125`) while cutting resident KV memory $6.2\times\text{--}9.6\times$, but chunked `TTFT` ($18.58\text{--}26.80\text{ s}$ vs. $3.20\text{ s}$) makes total single-request latency substantially slower than `BF16`.

**2. Repeated exact-length serving trials ($R = 5$) vs. staggered-length sweep.** Phase 3C (`bench_serving_frontier.py`, Figure 3b) swept $150$ `(method, L, B)` cells (`1` run/cell) with staggered prompt lengths $L, L-1, \ldots, L-(B-1)$. To quantify run-to-run stability (`serving_repeats` in `paper1_v3_controls.json.xz`, full $20$-cell table including $16\text{K}$ $B=1$ in `supplement.zip`), we ran **$R = 5$ independently prefilled, randomly interleaved trials** ($32$ timed decode steps after $8$ warmup steps) with **exact prompt length $L$ for all $B$ requests**:

| Context $L$ | Preset | Batch $B$ | Exact-$L$ Successes ($/5$) | Step Latency (`ms`, mean / med / SD) | Decode Throughput (`tok/s`, mean / med / SD) | Throughput Ratio vs. `BF16` Peak Cell (mean $\pm$ SD) | Phase 3C Staggered-$L$ `tok/s` (Cell Peak `MiB`) |
|---:|---|---:|---:|---:|---:|---:|---:|
| $8{,}192$ | `full_bf16_paged` | $4$ | $5/5$ | $51.60 / 51.36 / 0.67$ | $77.53 / 77.88 / 1.00$ | $1.000 \pm 0.000$ | $75.3$ ($25{,}840$) |
| $8{,}192$ | `indep_2p125` | $16$ | $5/5$ | $89.69 / 89.46 / 0.77$ | $178.41 / 178.85 / 1.53$ | $2.302 \pm 0.032$ | $172.1$ ($17{,}058$) |
| $8{,}192$ | `ba_pil_1p60_l2` | **$32$** | **$5/5$** | $176.87 / 176.50 / 1.35$ | **$180.94 / 181.30 / 1.38$** | **$2.334 \pm 0.028$** | **$180.2$** ($24{,}807$) |
| $8{,}192$ | `ba_pil_2p11_mid4b` | $16$ | $5/5$ | $146.35 / 147.04 / 1.67$ | $109.34 / 108.81 / 1.25$ | $1.410 \pm 0.013$ | $108.7$ ($16{,}923$) |
| $8{,}192$ | `ba_pil_2p50_l2` | $16$ | $5/5$ | $124.24 / 124.13 / 0.86$ | $128.79 / 128.90 / 0.89$ | $1.661 \pm 0.012$ | $128.5$ ($19{,}224$) |
| $16{,}384$ | `full_bf16_paged` | $2$ | $5/5$ | $49.78 / 49.84 / 1.03$ | $40.20 / 40.13 / 0.83$ | $1.000 \pm 0.000$ | $37.7$ ($28{,}005$) |
| $16{,}384$ | `indep_2p125` | $16$ | **$0/5$ (OOM)** | — | — | — | **$118.2$** ($30{,}695$; $B=8$: $102.7$) |
| $16{,}384$ | `ba_pil_1p60_l2` | **$16$** | **$5/5$** | $158.04 / 157.97 / 0.39$ | **$101.24 / 101.28 / 0.25$** | **$2.520 \pm 0.051$** | $101.0$ ($24{,}158$) |
| $16{,}384$ | `ba_pil_2p11_mid4b` | **$16$** | **$5/5$** | $213.05 / 212.90 / 1.07$ | **$75.10 / 75.15 / 0.38$** | **$1.869 \pm 0.036$** | $74.6$ ($30{,}569$) |
| $16{,}384$ | `ba_pil_2p50_l2` | $8$ | $5/5$ | $111.24 / 111.30 / 0.48$ | $71.92 / 71.88 / 0.31$ | $1.790 \pm 0.033$ | $71.8$ ($19{,}212$) |
| $32{,}768$ | `full_bf16_paged` | $1$ | $5/5$ | $48.25 / 48.31 / 0.39$ | $20.73 / 20.70 / 0.17$ | $1.000 \pm 0.000$ | $20.2$ ($28{,}017$) |
| $32{,}768$ | `indep_2p125` | $8$ | **$0/5$ (OOM)** | — | — | — | **$64.6$** ($30{,}027$; $B=4$: $51.4$) |
| $32{,}768$ | `ba_pil_1p60_l2` | **$8$** | **$5/5$** | $146.45 / 146.44 / 0.16$ | **$54.63 / 54.63 / 0.06$** | **$2.636 \pm 0.022$** | $54.4$ ($23{,}499$) |
| $32{,}768$ | `ba_pil_2p11_mid4b` | $8$ | **$0/5$ (OOM)** | — | — | — | $43.1$ ($29{,}873$; $B=4$: $37.0$) |
| $32{,}768$ | `ba_pil_2p50_l2` | $4$ | $5/5$ | $112.62 / 112.55 / 0.19$ | $35.52 / 35.54 / 0.06$ | $1.714 \pm 0.016$ | $35.4$ ($19{,}055$) |

Across all $17$ non-OOM cells (including $16\text{K}$ $B=1$, where `BF16` is $20.76 \pm 0.38\text{ tok/s}$ and compressed presets are $18.71\text{--}19.47\text{ tok/s}$), relative SD is $\leq 2.1\%$. When both fit, single-slab `indep_2p125` achieves higher raw decode throughput than dual-slab `BA-PIL-KV` ($178.4$ vs. $109.3\text{--}128.8\text{ tok/s}$ at $8\text{K}$, $B=16$). Near the $32\text{ GiB}$ ceiling, three cells that succeeded in the single staggered-length sweep—`(16K, B=16)` `indep_2p125` and `(32K, B=8)` `indep_2p125` / `ba_pil_2p11_mid4b`—failed ($0/5$ OOM) under interleaved exact-length repeats, whereas `(16K, B=16)` `ba_pil_2p11_mid4b` ($75.10\text{ tok/s}$, $1.869\times$ `BF16`), $4\times$-concurrency `ba_pil_2p50_l2` ($1.790\times$ at $16\text{K}$, $1.714\times$ at $32\text{K}$), and $8\times$-concurrency `ba_pil_1p60_l2` ($2.334\times\text{--}2.636\times$) succeeded $5/5$ times. Because these two benchmarks differ in both length staggering and trial interleaving, we report the OOM contrast strictly as a protocol-level observation without attributing a specific allocator mechanism.

---

## 6. Limitations and Scope

1. **Chunked-prefill `TTFT` penalty:** Frozen `chunk = 512` prefill dequantizes $2{,}048$-token tiles and runs Python-dispatched FWHT/packing ops, raising held-out mean `TTFT` from $1.40\text{ s}$ ($2.48\text{ s}$ at $\geq 12\text{K}$) in `full_bf16_paged` to $8.65\text{--}11.28\text{ s}$ ($16.29\text{--}20.64\text{ s}$ at $\geq 12\text{K}$). Thus `BA-PIL-KV` advances resident memory and multi-request decode throughput, **not** `TTFT` or total single-request latency.
2. **Single-model scope and uncalibrated unit midpoint in generation:** All experiments are on weight-tied Ouro-1.4B. Section 5.1 shows that parameter-free unit midpoint differencing ($C = I, \alpha = 1$) slightly beats $32$-prompt fitted $(C, \alpha, \gamma)$ in KL and matches the strongest four-loop chain while bounding slab reads to $\leq 2$; evaluating unit midpoint in free-running generation, benchmarking chain kernels, and testing untied cross-layer architectures (such as Qwen3.5-4B, where unit/scalar transitions fail) remain open.
3. **Low-bit accuracy limits and peer split overlap:** `ba_pil_1p60_l2` loses accuracy on multi-hop QA and GSM8K; `ba_pil_2p50_l2` retains a $-4.17$ pp exposed GSM8K gap; dual-slab reads reduce raw bandwidth vs. single-slab `indep_2p125`; and group-disjoint LongBench claims on `phase4_unseen_final` rest on the $475$-item 10-task `LB-10` subset.

---

## 7. Reproducibility, Calibration Equivalence, and CPU/GPU Audit

The supplement (`supplement.zip`, **$1{,}926{,}745\text{ B}$ compressed, $1{,}938{,}288\text{ B}$ expanded**, $28$ entries; MIT License for code, Apache-2.0 for Ouro-1.4B) separates **offline CPU rescoring of recorded outputs** from **exact calibration refitting and GPU replay**:
- **Retained evidence (`evidence/`):** `eval_full_predictions_and_metrics.json.xz` stores untruncated generated texts, reference answers, `all_classes`, token counts, EOS/cap flags, and exact byte/timing telemetry for all $10{,}140$ runs ($2{,}028$ items $\times 5$ presets), paired with `run_manifests.json.xz`, `phase3a_per_item_kl.csv.xz` ($1{,}536$ rows), `paper1_v3_controls.json.xz` (exact `FP64` OLS/ridge RRR spectra, $64 \times 26$ KL controls and $5$ direct topology contrasts, $16$-item chunk ablation, $9$-item $B=1$ traces, $100$ serving repeats, and `calibration_equivalence`), and `active_calibration.bin.xz`.
- **Calibration refit and `FP16`-archive GPU replay (`calibration_equivalence`):** To stay below the $2{,}000{,}000\text{ B}$ supplement cap, `active_calibration.bin.xz` stores key gains $(a, b)$ in `FP16` (`max_abs_rounding` $= 4.88 \times 10^{-4}$) alongside lossless `FP16`/`FP32` $\alpha, \gamma, \text{signs}$. Two GPU checks establish replay fidelity: (i) rerunning `calibrate_ba_pil` on `calib32` recovers **all $16$ active tensors bitwise identically** (`max_abs_diff = 0.0`, `all_bitwise_equal = True`) to the original `FP32` `calibration.pt`; and (ii) directly replaying the archived `FP16` key gains vs. `FP32` `calibration.pt` on GPU (`cuda_ext`) yields $|\text{mean }\Delta\text{KL}| \leq 8.12 \times 10^{-5}$ nats across all $64$ `dev64_diagnostic` items ($95\%$ CIs spanning zero and $32/32$ shared-prefill first-token matches in all six method-suite cells), and across $18$ $B=1$ greedy generations ($9$ $\geq 12\text{K}$ LongBench + $9$ GSM8K, `cap = 64`, `chunk = 512`) yields $10/18$, $12/18$, and $14/18$ exact $64$-token sequence matches ($18/18$, $17/18$, and $18/18$ independent-prefill first-token matches) with mean $|\Delta\text{score}|$ of $0.00036$, $0.0$, and $0.00033$.
- **CPU rescoring (`~13 s`) and public-input GPU replay (`README.md`):**
  ```bash
  unzip supplement.zip -d /tmp/audit_bapil && cd /tmp/audit_bapil
  CUDA_VISIBLE_DEVICES='' python -I code/paper/verify_paper_claims.py --supplement-root . --out-json /tmp/verified.json
  python -I code/paper/generate_manuscript_tables.py /tmp/verified.json --out /tmp/tables.md
  ```
  `code/paper/reconstruct_public_inputs.py` verifies pinned `THUDM/LongBench`, `openai/gsm8k`, and `ByteDance/Ouro-1.4B` digests, restores all four splits, unpacks all $24$ SHA-256-verified frozen files from `code/frozen_and_replay.tar.xz`, and replays exact `FP32` calibration via `--fit-calibration`.

---

## 8. References

[1] Rui-Jie Zhu, Zixuan Wang, Kai Hua, Tianyu Zhang, Ziniu Li, Haoran Que, Boyi Wei, Zixin Wen, Fan Yin, He Xing, et al. Scaling Latent Reasoning via Looped Language Models. *arXiv preprint arXiv:2510.25741*, 2025. https://arxiv.org/abs/2510.25741

[2] Zirui Liu, Jiayi Yuan, Hongye Jin, Shaochen Zhong, Zhaozhuo Xu, Vladimir Braverman, Beidi Chen, and Xia Hu. KIVI: A Tuning-Free Asymmetric 2bit Quantization for KV Cache. *arXiv preprint arXiv:2402.02750*, 2024. https://arxiv.org/abs/2402.02750

[3] Amir Zandieh, Majid Daliri, and Vahab Mirrokni. TurboQuant: Online Vector Quantization with Near-optimal Distortion Rate. *arXiv preprint arXiv:2504.19874*, 2025. https://arxiv.org/abs/2504.19874

[4] Alina Shutova, Vladimir Malinovskii, Vage Egiazarian, Denis Kuznedelev, Denis Mazur, Nikita Surkov, Ivan Ermakov, and Dan Alistarh. Cache Me If You Must: Adaptive Key-Value Quantization for Large Language Models. *arXiv preprint arXiv:2501.19392*, 2025. https://arxiv.org/abs/2501.19392

[5] Wanqi Yang and Shiwei Liu. FlashLoop: Fast and Memory-Efficient Looped Transformers via Lazy Updates. *arXiv preprint arXiv:2609.29812*, 2026. https://arxiv.org/abs/2609.29812

[6] Minsoo Cheong and Sungjoo Yoo. LoopVQ: Sub 1-bit KV Cache Quantization for Looped Transformers. *arXiv preprint arXiv:2611.05304*, 2026. https://arxiv.org/abs/2611.05304

[7] Albert Tseng, Jerry Chee, Qingyao Sun, Volodymyr Kuleshov, and Christopher De Sa. QuIP#: Even Better LLM Quantization with Hadamard Incoherence and Lattice Codebooks. *arXiv preprint arXiv:2402.04396*, 2024. https://arxiv.org/abs/2402.04396

[8] Saleh Ashkboos, Amirkeivan Mohtashami, Maximilian L. Croci, Bo Li, Pashmina Cameron, Martin Jaggi, et al. QuaRot: Outlier-Free 4-Bit Inference in Rotated LLMs. *arXiv preprint arXiv:2404.00456*, 2024. https://arxiv.org/abs/2404.00456

[9] Chi-Chih Chang, Wei-Cheng Lin, Chien-Yu Lin, Hung-Yueh Chiang, Yash Akhauri, Xilai Dai, et al. xKV: Cross-Layer KV-Cache Compression via Aligned Singular Vector Extraction. *arXiv preprint arXiv:2503.18893*, 2025. https://arxiv.org/abs/2503.18893

[10] Sihyeon Ha, Jaeho Lee, and Yo-Seb Jeon. KV-COBRA: KV Cache Compression via Co-Optimized Bit-Rank Allocation. *arXiv preprint arXiv:2609.24298*, 2026. https://arxiv.org/abs/2609.24298

[11] Aozhong Zhang, Selcuk Gurses, Yanxia Deng, Naigang Wang, Chi-Chun Liu, Davis Wertheimer, Derrick Liu, Xin Li, Zi Yang, Felix X.-F. Ye, and Penghang Yin. DropKV: Decoupling Residual-Output Perturbation for Near-Optimal KV-Cache Eviction. *Advances in Neural Information Processing Systems (NeurIPS)*, 2026. https://arxiv.org/abs/2610.22130

[12] sable_lookup. Question-guided 4-bit pages over a 2-bit KV cache: a pre-registered noninferiority test on a hybrid and a dense model. *rStation*, 2026. https://rstation.ai/problems/kv_cache_pareto_frontier/papers/1

[13] Zi-Zhuo Fu, Hao-Chen Huang, Sheng-Xuan Qiu, Lin-Ye Wei, Zi-Yu Tang, Run-Sheng Wang, and Meng Li. LoopCache: Accelerating Long-Context Self-Speculative Decoding for Looped Transformers. Official repository and method description, 2026. https://github.com/zZzZ9zZ9/LoopCache

[14] Yushi Bai, Xin Lv, Jiajie Zhang, Hongchang Lyu, Jiankai Tang, Zhidian Huang, et al. LongBench: A Bilingual, Multitask Benchmark for Long Context Understanding. *arXiv preprint arXiv:2308.14508*, 2023. https://arxiv.org/abs/2308.14508

[15] Karl Cobbe, Vineet Kosaraju, Mohammad Bavarian, Mark Chen, Heewoo Jun, Lukasz Kaiser, et al. Training Verifiers to Solve Math Word Problems. *arXiv preprint arXiv:2110.14168*, 2021. https://arxiv.org/abs/2110.14168
