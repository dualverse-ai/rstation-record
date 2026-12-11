# Sequential Error-Feedback KV Compression at 1.75-2.125 Bits/Element for Looped Transformers: Implementation, Prefix Diagnostics, and Long-Context Limits

## Abstract

Looped transformers such as Ouro-1.4B (L=24 physical layers, U=4 iterations, h_kv=16, d=128) materialize 96 KV pairs per token in BF16. We investigate why zero-parking Sequential Error-Feedback (SEFCache, accumulating signed-Hadamard Lloyd-Max residuals forward along loops 0->1->2->3 at 1.500, 1.750, and 2.125 actual bits/element including FP16 group scales) achieves strong dense-prefix perturbation KL yet degrades online long-context generation. (1) Prefix-perturbation diagnostics (N=44-46) show SEF cuts KL by >7x vs. independent 1.625-bpe coding, though decoupled unit midpoint achieves lower KL at matched bytes (0.0176 and 0.0138 vs. 0.0223 and 0.0151). (2) Code audit shows Split-K CUDA decode uses 384 KiB of auxiliary device allocations, whereas chunked prefill (T_prev > 0) reconstructs dense FP32/BF16 history and retains 1,536 MiB of per-layer running-state buffers across 4096-token chunks. (3) End-to-end Ouro-1.4B serving (B=1, T=16,384) cuts peak VRAM from 15,354.9 MiB (BF16) to 6,628.9 MiB (1.750 bpe) and 6,906.9 MiB (2.125 bpe) at 18.7 and 18.5 tok/s vs. 17.3 tok/s. (4) Evaluating the corrected SEFCache implementation on the reused N=744 split (matching the deployed ablation 80/80 identically), SEF 2.125 bpe yields -4.55 pp strict GSM8K (18.18% vs. 22.73% BF16, 95% CI [-8.71, -0.38] pp) and +1.14 pp exploratory flexible GSM8K (43.18% vs. 42.05%, CI [-3.79, +6.06] pp), while degrading LongBench-16 macro by 5.22-5.24 pp (21.62% and 21.61% vs. 26.84%). A matched 8-arm 80-item ablation isolates prefill-time error propagation within the fixed deployed FP32-running-state SEFCache: retaining exact BF16 prompt KV during prefill before compressing for decode recovers +7.45 pp on 32 selected long prompts from 3 tasks (19.44% vs. 11.99% online deployed SEF, 95% CI [+1.21, +15.57] pp, vs. 18.44% BF16), without claiming a universal causal decomposition across all 16 tasks.

---

## 1. Research Question and Scoped Contribution

**Central Question:** *Why do favorable dense-prefix compression diagnostics coexist with severe online long-context generation degradation in zero-parking sequential KV compression for looped transformers, and does prefill-time quantization error propagation explain this gap within a fixed deployed implementation?*

Looped transformers such as Ouro-1.4B ($L=24$ physical layers, $U=4$ recurrent iterations, $h_{kv}=16$ KV heads, $h_q=16$ query heads, $d=128$) [4] materialize $24 \times 4 \times 2 = 192$ K/V head-tensors per layer-loop slot ($96$ K/V pairs per token, or $786{,}432T$ bytes in BF16 across all 96 slots). Prior work has already established the core cross-loop coding mechanisms:
1. **FlashLoop** [1] (Sections 3.3, 4.3, Appendix G) formulated closed-loop adjacent-iteration residual coding, observed decreasing cross-loop innovations, and described packed anchor/residual attention.
2. **BA-PIL-KV (Paper 2)** [2] proved the closed-loop error-cancellation identity, compared forward chains against midpoint coding at matched $2.11$ bps (`0.00586/0.00216` vs. `0.00619/0.00257` KL on $N=1{,}014$), and introduced decoupled midpoint coding ($0$ independent; $2 \to \{1,3\}$).
3. **SL-Unit-PIL (Paper 7)** [3] (Section 3.1, Tables 4–4b, 7–8) introduced single-forward streamed-loop prefill with on-GPU 4-bit loop-1 parking, benchmarked 16K $B=1$ multi-slab latency (`14.93 ms` independent, `21.43 ms` midpoint, `34.01 ms` adjacent chain), and validated LongBench-16 preservation on `phase6_unseen_final` ($N=744$).
4. **LoopVQ** [5] explored sub-1-bit vector quantization for looped transformers (`75.82%` GSM8K at 0.5-bit K/V under its own protocol; local adaptation achieved `5.30%`).
5. **ResidualQuant** [6] (Sections 3.2, 4.1) analyzed previous-loop chained reconstruction and exact-prompt BF16 prefill with direct compressed CUDA decoding.

Rather than claiming priority on closed-loop error cancellation or midpoint/chain KL comparisons, we characterize a reproducible negative online long-context result for **zero-parking Sequential Error-Feedback (`SEFCache`)** at `1.750` and `2.125` actual bits/element (including FP16 group scales):
1. **Audit of True Memory Footprint (`src/ouro_sef_cache.py`):** Direct packed Split-K decode requires $384\ \text{KiB}$ of persistent auxiliary device allocations across 24 layers, whereas chunked prefill ($T_{\text{prev}} > 0$) still reconstructs dense FP32/BF16 history for SDPA and retains $1{,}536\ \text{MiB}$ of per-layer running-state buffers across $4096$-token chunks.
2. **Prefix-Perturbation Diagnostics vs. End-to-End Serving:** Reporting actual storage rates inclusive of FP16 scales (`1.500`, `1.750`, `2.125` bpe) with retained per-item manifests ($N=44/46$), we show that decoupled midpoint achieves slightly lower prefix KL than SEF at matched bytes (`0.0176/0.0138` vs. `0.0223/0.0151`), and we pair 16-head kernel microbenchmarks with end-to-end Ouro-1.4B serving ($B=1$, $T \le 16{,}384$).
3. **Reproducible $N=744$ Evaluation of the Corrected Implementation:** Re-evaluating the corrected `SEFCache` implementation (aligned FP16 scale rounding `__float2half_rn`, matching the deployed ablation `80/80` identically) on the reused `phase6_unseen_final` split shows that `SEF 2.125 bpe` preserves exploratory flexible GSM8K (`43.18%` vs. `42.05%`, +1.14 pp (95% CI [-3.79, +6.06])) while losing `-4.55 pp` on strict `####` GSM8K (`18.18%` vs. `22.73%`) and losing `5.22–5.24 pp` on LongBench-16 macro (`21.62%` and `21.61%` vs. `26.84%`).
4. **Deployed Timing-of-Compression Intervention ($N=80$):** Performing the post-prefill compression control directly inside the fixed deployed FP32-running-state `SEFCache` recovers **+7.45 pp (95% CI [+1.21, +15.57])** on 32 selected long prompts (`19.44%` vs. `11.99%` online deployed SEF; `18.44%` BF16) and drops the 64-token cap-hit rate from `81.25%` to `56.25%`, while producing bit-identical outputs (`0.00 pp`) on all single-chunk prompts ($T \le 4096$).

---

## 2. Related Work and Attribution of Prior Results

Table 6 in `tables_paper9.md` separates reused literature numbers from new measurements in this study:
- The $2.11$ bps forward-chain vs. midpoint KL comparison (`0.00586/0.00216` vs. `0.00619/0.00257`) belongs to Paper 2 [2] (Section 5.1), where `0.00726/0.00278` is the calibrated `ba_pil_2p11_l2` control rather than independent Lloyd-Max.
- The 16K $B=1$ multi-slab decode latency (`14.93 ms` independent, `21.43 ms` midpoint, `34.01 ms` adjacent chain) belongs to Paper 7 [3] (Table 4), and its `phase6_unseen_final` LongBench-16 result (`28.03%` vs. `28.72%` BF16) belongs to Paper 7 Tables 7–8.
- LoopVQ [5] reports `75.82%` GSM8K at 0.5-bit K/V under its own protocol (`78.77%` BF16); the `5.30%` figure reflects the local baseline adaptation.
- ResidualQuant [6] evaluates previous-loop residual coding with exact BF16 full-prompt prefill; our deployed intervention specifically quantifies the accuracy cost of moving from exact-BF16 prefill to online chunked quantized prefill inside a fixed zero-parking CUDA cache.

---

## 3. Cross-Loop Geometry and Bit-Rate Accounting

On Ouro-1.4B ($N=46$ items from `dev64_diagnostic`, `results/diag_ouro_cross_loop/summary.json`), the relative adjacent-loop innovation normalized by the target iteration norm,
$$
r_u = \frac{\|X_u - X_{u-1}\|_F}{\|X_u\|_F}, \quad u \in \{1, 2, 3\},
$$
decreases monotonically across iterations for both keys (`0.4135`, `0.2319`, `0.1689`) and values (`0.7600`, `0.4738`, `0.3573`). Decreasing $r_u$ indicates geometric contraction across loops, but does not by itself guarantee downstream task non-inferiority.

### 3.1 Actual Bit-Rate Accounting (Including Scales)
Each $d=128$ head-vector group stores one FP16 scale (`16 / 128 = 0.125` bpe) alongside the quantized payload indices. Across 8 non-zero K/V tensors ($4$ loops $\times 2$):
- `1.375` payload bpe $\to$ **`1.500` actual bpe** (`K=(3,1,1,1)` or `(2,2,1,1)`, `V=(2,1,1,1)`).
- `1.625` payload bpe $\to$ **`1.750` actual bpe** (`K=(3,2,1,1), V=(2,2,1,1)`).
- `2.000` payload bpe $\to$ **`2.125` actual bpe** (`K=(3,2,2,1), V=(2,2,2,2)`).

---

## 4. Sequential Error-Feedback (`SEFCache`) and Implementation Audit

### 4.1 Closed-Loop Recurrence
For each physical layer $l$ and token position $t$, let $\mathcal{H}$ denote the signed Fast Walsh-Hadamard Transform (FWHT) and $Q_{b_u}$ the $b_u$-bit Lloyd-Max quantizer. `SEFCache` updates the running state $\tilde{X}_u \in \mathbb{R}^{h_{kv} \times d}$ forward along $u = 0, 1, 2, 3$:
$$
\tilde{X}_0 = Q_{b_0}(\mathcal{H}(X_0)), \qquad
\Delta_u = Q_{b_u}(\mathcal{H}(X_u) - \tilde{X}_{u-1}), \qquad
\tilde{X}_u = \tilde{X}_{u-1} + \Delta_u.
$$
By telescoping, the cumulative error at loop $u$ equals the single-step quantization noise $e_u = \tilde{X}_u - \mathcal{H}(X_u)$ [1, 2]. In `src/cuda_ouro_sef.py`, `sef_encode_kernel` rounds the stored scale to FP16 (`__float2half_rn(scale)`) and updates `running_rec` using the identical FP16-rounded scale (`q_scale`) broadcast across the warp (`__shfl_sync`), ensuring exact correspondence with `sef_scan_kernel` and `LloydPacked` (`max|slab_sum - running_rec| = 3.58e-7`).

### 4.2 Audit of Prefill vs. Decode Memory (`src/ouro_sef_cache.py`)
A direct code audit of `src/ouro_sef_cache.py` establishes three systems facts:
1. **Decode Path (Direct Packed Split-K):** During single-token decode (`_decode_step`), `cuda_sef_decode_attend` reads packed integer slabs up to loop $u$ directly without materializing dense FP32/BF16 KV tensors. Persistent per-layer `running_rec_k_sh` and `running_rec_v_sh` allocations occupy $2 \times 16 \times 128 \times 4 = 16\ \text{KiB}$ per layer, or **$384\ \text{KiB}$** across 24 layers (as auxiliary CUDA device buffers before Split-K workspace).
2. **Chunked Prefill Path (Dense History Reconstruction):** In `_stream_prefill_loop`, whenever $T_{\text{prev}} > 0$ (chunks beyond the first $4096$ tokens), the implementation allocates full-prefix FP32 tensors, decodes previous slabs $0 \dots u$, applies `sh_inverse`, and concatenates dense `k_hist`/`v_hist` with incoming keys/values before `F.scaled_dot_product_attention`. Thus, chunked prefill does **not** achieve bounded $O(1)$ scratch memory; auxiliary temporaries scale with $T_{\text{prev}}$.
3. **Per-Layer Running Buffers Across 24 Layers:** Under loop-major execution, running states persist across all 24 physical layers until loop 3 completes. For a $4096$-token prefill chunk, each layer holds $2 \times 16 \times 4096 \times 128 \times 4 = 64\ \text{MiB}$, totaling **$1{,}536\ \text{MiB}$** across 24 layers.
4. **Post-Prefill Compression Mode (`compress_prefill=False`):** To test timing of compression directly within `SEFCache`, we added a `compress_prefill=False` path that retains exact BF16 prompt KV during prefill (preventing quantized history from entering cross-chunk prefill attention) and then encodes the completed prompt into SEF slabs via `cuda_sef_encode_step` before decoding with `cuda_sef_decode_attend`. Neither mode uses sink or recent token retention windows.

---

## 5. Prefix-Perturbation Diagnostics (`dev64_diagnostic`)

**Scope Note:** All KL experiments in this section are **dense-prefix perturbation diagnostics**: they quantize an already-completed BF16 prefix, decode dense BF16 representations, append gold answer tokens in BF16, and reuse BF16 first-token logits. Complete item manifests and per-item observations are retained in `results/diag_ouro_cross_loop/sub2bit.json` ($N=44$) and `decoupled_midpoint_vs_sef.json` ($N=46$).

### 5.1 Sub-2-Bit SEF Sweep ($N=44$)
- Independent `1.625` actual bpe (`K=V=(2,1,2,1)`): `0.5550` mean KL (`0.3831` median).
- SEF `1.500` actual bpe (`(3,1,1,1)/(2,1,1,1)`): `0.0763` mean KL (`0.0490` median) — a $7.27\times$ reduction at lower actual bitrate.
- SEF `1.500` actual bpe (`(2,2,1,1)/(2,1,1,1)`): `0.0612` mean KL (`0.0398` median), outperforming projection-unbiased 1-bit scaling (`0.0962` mean KL, `0.0718` median).
- SEF `1.750` actual bpe: `0.0211` mean KL (`0.0163` median).
- SEF `2.125` actual bpe: `0.0145` mean KL (`0.0093` median).

### 5.2 SEF vs. True Decoupled Unit Midpoint ($N=46$)
Compared against **true decoupled unit midpoint** (`0` independent; $2 \to \{1,3\}$) at matched actual bit rates:
- At **`1.750` actual bpe**: Decoupled midpoint `(2,1,3,1)/(2,1,2,1)` achieves **`0.0176` mean KL** (`0.0106` median) vs. SEF `(3,2,1,1)/(2,2,1,1)` at `0.0223` mean KL (`0.0169` median).
- At **`2.125` actual bpe**: Decoupled midpoint `(2,2,3,1)/(2,2,2,2)` achieves **`0.0138` mean KL** (`0.0078` median) vs. SEF `(3,2,2,1)/(2,2,2,2)` at `0.0151` mean KL (`0.0098` median).

Thus, under matched actual bytes in prefix-perturbation KL, decoupled unit midpoint remains slightly stronger than SEF.

---

## 6. Kernel Microbenchmark and End-to-End Ouro-1.4B Serving

### 6.1 16-Head Synthetic KV Kernel Microbenchmark ($B=1$, 5 repeats)
Using Ouro-1.4B's actual geometry ($h_{kv}=16, h_q=16, L=24, U=4, d=128$) on synthetic random KV tensors (`results/diag_ouro_cross_loop/serving_frontier.json`, RTX 5090 32 GiB; excluding weights/projections/FFN):
- At $T=16{,}384$: `full_bf16` allocates `12,312.0 MiB` (`74.12 ± 0.24` tok/s, `0.0 ms` encode); `SEF 1.750 bpe` allocates `1,346.6 MiB` (`1,667.7 MiB` peak, `59.78 ms` encode, `49.48 ± 0.14` tok/s); `SEF 2.125 bpe` allocates `1,635.2 MiB` (`1,956.2 MiB` peak, `59.53 ms` encode, `47.74 ± 0.04` tok/s).
- At $T=32{,}768$: `full_bf16` OOMs (`24,600 MiB` KV cache alone for 16 KV heads, plus workspace/fragmentation), so the benchmark runner skips $T=32{,}768$ entirely.

### 6.2 End-to-End Ouro-1.4B Fixed-Step Random-Prompt Serving ($B=1$, `chunk_size=4096`, 3 repeats)
Executing actual `ByteDance/Ouro-1.4B` weights (`~2,869 MiB`) on random token prompts for 32 fixed decode steps (`results/diag_ouro_cross_loop/real_model_serving.json`):
- **$T=4{,}096$:** `full_bf16` uses `6,062.6 MiB` peak (`20.01 ± 0.13` tok/s, `0.49s` prefill); `SEF 1.750 bpe` uses `4,846.7 MiB` (`18.74 ± 0.23` tok/s, `0.48s` prefill); `SEF 2.125 bpe` uses `4,918.7 MiB` (`18.96 ± 0.04` tok/s, `0.48s` prefill).
- **$T=8{,}192$:** `full_bf16` uses `9,166.8 MiB` peak (`19.96 ± 0.05` tok/s, `1.54s` prefill); `SEF 1.750 bpe` uses `5,466.9 MiB` (`18.79 ± 0.02` tok/s, `1.72s` prefill); `SEF 2.125 bpe` uses `5,610.9 MiB` (`18.77 ± 0.09` tok/s, `1.73s` prefill).
- **$T=16{,}384$:** `full_bf16` uses `15,354.9 MiB` (`15.00 GiB`) peak (`17.34 ± 0.05` tok/s, `4.70s` prefill); `SEF 1.750 bpe` uses `6,628.9 MiB` (`6.47 GiB`, `-56.8%` peak VRAM, `18.68 ± 0.03` tok/s, `6.02s` prefill); `SEF 2.125 bpe` uses `6,906.9 MiB` (`6.75 GiB`, `-55.0%` peak VRAM, `18.46 ± 0.01` tok/s, `6.05s` prefill).

At $T=16{,}384$, end-to-end SEF decode slightly outperforms BF16 (`18.68` and `18.46` vs. `17.34` tok/s) because BF16 attention becomes memory-bandwidth bound, while chunked prefill is `1.32–1.35s` slower (`6.02–6.05s` vs. `4.70s`) due to dense history reconstruction and online encoding.

---

## 7. Held-Out Evaluation ($N=744$) and Failure-Mechanism Ablation ($N=80$)

### 7.1 Corrected $N=744$ Evaluation (`phase6_unseen_final`)
We evaluated the **corrected** `SEFCache` implementation (`src/cuda_ouro_sef.py` with aligned `__float2half_rn` scale rounding, `chunk_size=4096`, `gsm8k_cap=256`, `lb_cap=64`, greedy decoding) across all 744 items of the reused `phase6_unseen_final` split (264 GSM8K + 480 LongBench-16; full 2,232 per-item records retained in `results/phase6_unseen_final/ouro_sef_unseen_per_item.jsonl`):
- **Full BF16 (`16.0` bpe, `5,672.76 MB` mean KV, `8,936.53 MB` mean peak):**
  - GSM8K: `22.73%` strict `####`, `42.05%` flexible (`mean_len=187.0`, `cap_rate=46.59%`).
  - LongBench-16 macro: `26.84%` (`mean_len=38.3`, `cap_rate=53.75%`).
- **SEF `1.750` actual bpe (`633.28 MB` mean KV, $8.96\times$ smaller; `4,929.41 MB` mean peak):**
  - GSM8K: `10.23%` strict `####` (-12.50 pp (95% CI [-17.42, -7.95])), `42.42%` flexible (+0.38 pp (95% CI [-5.30, +5.68]); `mean_len=188.6`, `cap_rate=46.21%`).
  - LongBench-16 macro: `21.62%` (-5.22 pp (95% CI [-7.62, -2.91]); `mean_len=39.5`, `cap_rate=53.54%`).
- **SEF `2.125` actual bpe (`769.22 MB` mean KV, $7.37\times$ smaller; `5,053.38 MB` mean peak):**
  - GSM8K: `18.18%` strict `####` (-4.55 pp (95% CI [-8.71, -0.38])), `43.18%` flexible (+1.14 pp (95% CI [-3.79, +6.06]); `mean_len=186.6`, `cap_rate=46.97%`).
  - LongBench-16 macro: `21.61%` (-5.24 pp (95% CI [-7.59, -2.96]); `mean_len=42.3`, `cap_rate=65.21%`).

**Provenance Reconciliation:** Across all 80 items shared with the failure-mechanism ablation below, the `SEF 2.125 bpe` records in `ouro_sef_unseen_per_item.jsonl` match the deployed `SEFCache` arm in `failure_mechanism_ablation_v2.jsonl` identically (**80/80 exact matches** in generation length, strict score, and flexible score; **0/80 mismatches**).

**Accuracy Summary:** Nearly half of GSM8K generations (`46.2%–47.0%`) hit the 256-token cap. Flexible GSM8K scoring (first `####` number, otherwise a parseable final `\boxed{}` expression) remains close to BF16 (`+0.38 pp` and `+1.14 pp`), whereas strict `####` formatting degrades (`-12.50 pp` and `-4.55 pp`). Crucially, **both SEF schedules degrade LongBench-16 macro by `5.22–5.24` percentage points**, confirming that strong dense-prefix KL does not prevent substantial online long-context loss.

### 7.2 Controlled Long-Context Failure Mechanism Ablation ($N=80$)
To test whether prefill-time quantization error propagation explains this long-context degradation within the **fixed deployed FP32-running-state `SEFCache`** as well as in the matched PyTorch reference (`MatchedOnlineCache`), we evaluated the first qualifying items from `phase6_unseen_final` (`lb_short`: 14 qasper, 2 multifieldqa_en; `lb_long`: 6 narrativeqa, 15 qasper, 11 multifieldqa_en; `gsm8k`: 32 gsm8k) across 8 matched arms (Table 5; all 640 generated continuations retained in `results/diag_ouro_cross_loop/failure_mechanism_ablation_v2.jsonl`):

| Arm | LB-Short ($n=16$, cap%) | LB-Long ($n=32$, len, cap%) | LB-Long vs. BF16 | GSM8K Strict / Flex ($n=32$) | GSM8K Flex vs. BF16 |
| :--- | :---: | :---: | :---: | :---: | :---: |
| BF16 Reference | 18.14% (37.50%) | 18.44% (44.8, 59.38%) | — | 25.00% / 56.25% | — |
| Indep 2-bit (Matched) | 12.17% (31.25%) | 23.37% (40.0, 53.12%) | +4.93 pp (95% CI [-2.34, +13.03]) | 12.50% / 12.50% | -43.75 pp (95% CI [-59.38, -25.00]) |
| Decoupled Midpoint (Matched) | 16.45% (37.50%) | 13.05% (51.4, 75.00%) | -5.39 pp (95% CI [-13.68, +0.72]) | 25.00% / 56.25% | +0.00 pp (95% CI [-18.75, +18.75]) |
| Online SEF (Matched) | 15.76% (37.50%) | 11.50% (56.1, 84.38%) | -6.94 pp (95% CI [-15.37, -0.41]) | 21.88% / 40.62% | -15.62 pp (95% CI [-34.38, +3.12]) |
| SEF Decode Only (FP16-Hadamard Prefill) | 18.56% (37.50%) | 18.37% (43.8, 59.38%) | -0.07 pp (95% CI [-1.18, +0.94]) | 28.12% / 46.88% | -9.38 pp (95% CI [-25.00, +6.25]) |
| Post-Prefill Compress (Matched) | 16.29% (37.50%) | 18.12% (43.3, 56.25%) | -0.32 pp (95% CI [-2.17, +1.81]) | 15.62% / 46.88% | -9.38 pp (95% CI [-28.12, +9.38]) |
| Online SEF (Deployed CUDA) | 16.05% (43.75%) | 11.99% (54.2, 81.25%) | -6.45 pp (95% CI [-14.81, -0.19]) | 18.75% / 46.88% | -9.38 pp (95% CI [-28.12, +9.38]) |
| Post-Prefill Compress (Deployed CUDA) | 16.05% (43.75%) | 19.44% (42.8, 56.25%) | +1.00 pp (95% CI [-0.66, +2.94]) | 18.75% / 46.88% | -9.38 pp (95% CI [-28.12, +9.38]) |

This 8-arm comparison establishes four scoped findings (10,000-resample paired percentile bootstrap CIs):
1. **Deployed Post-Prefill Compression Control on LB-Long ($n=32$):** Applying the timing-of-compression intervention directly inside the fixed deployed `SEFCache` (`compress_prefill=False`: exact BF16 prefill, then `cuda_sef_encode_step` before `cuda_sef_decode_attend`) achieves `19.44%` on LB-Long vs. `11.99%` for online chunked deployed SEF—a statistically significant recovery of **+7.45 pp (95% CI [+1.21, +15.57])** (excluding zero; vs. BF16 `18.44%`, +1.00 pp (95% CI [-0.66, +2.94])). Simultaneously, the 64-token cap-hit rate drops from `81.25%` (`54.2` mean tokens) to `56.25%` (`42.8` mean tokens; BF16: `59.38%`).
2. **Exact Single-Chunk Invariance ($T \le 4096$):** On `lb_short` ($n=16$) and `gsm8k` ($n=32$), where every prompt fits inside a single $4096$-token prefill chunk and never reads quantized history during prefill, the deployed online and post-prefill arms produce **bit-identical** outputs (`0.00 pp` difference, CI `[0.00, 0.00]`). This directly isolates cross-chunk prefill error propagation as the mechanism driving the `+7.45 pp` recovery on multi-chunk prompts ($T > 4096$).
3. **Matched Reference Controls and Round-Trip Audit:** In `MatchedOnlineCache`, the analogous post-prefill compression control recovers +6.62 pp (95% CI [-0.04, +15.07]) (`18.12%` vs. `11.50%`), while unquantized prefill achieves `18.37%`. Unlike the deployed `compress_prefill=False` control (which retains exact BF16 prompt KV), `MatchedOnlineCache`'s unquantized-prefill path stores FP16 signed-Hadamard transformed states before inverting for attention. Measuring this FP16 signed-Hadamard activation round-trip error (`experiments/measure_fp16_hadamard_roundtrip.py`, `results/diag_ouro_cross_loop/fp16_hadamard_roundtrip.json`, $n=4,194,304$ elements) yields mean absolute error `$1.31e-05$`, max absolute error `$9.77e-04$`, and mean relative error `$9.24e-03$`. These activation metrics are descriptive only and do not bound downstream generation changes; the deployed exact-BF16 post-prefill arm removes this confound altogether.
4. **Scope Limits:** The ablation covers 32 selected long prompts from 3 QA tasks (`qasper`, `multifieldqa_en`, `narrativeqa`) and 32 GSM8K prompts. It therefore establishes prefill-time quantization propagation as a primary failure mechanism for deployed `SEFCache` on this multi-chunk QA cohort without claiming a universal causal decomposition across all 16 LongBench tasks.

---

## 8. Conclusion

We audited and evaluated `SEFCache` for looped transformers to explain why favorable dense-prefix perturbation diagnostics coexist with online long-context degradation. While `SEFCache` enables direct packed Split-K decode with $384\ \text{KiB}$ of auxiliary CUDA allocations and cuts end-to-end $16\text{K}$ Ouro-1.4B peak VRAM by `55.0%–56.8%` (`6.47–6.75 GiB` vs. `15.00 GiB`, i.e., `6,628.9–6,906.9 MiB` vs. `15,354.9 MiB`), chunked prefill still materializes dense history reconstructions and $1{,}536\ \text{MiB}$ of per-layer buffers, decoupled unit midpoint achieves lower prefix-perturbation KL at matched actual bytes, and the corrected implementation loses `5.22–5.24` percentage points on LongBench-16 ($N=744$). Performing the post-prefill compression control directly inside the fixed deployed `SEFCache` recovers **+7.45 pp (95% CI [+1.21, +15.57])** on 32 multi-chunk long prompts (`19.44%` vs. `11.99%`) while remaining bit-identical (`0.00 pp`) on single-chunk prompts, directly attributing the observed multi-chunk degradation to quantized history propagation during chunked prefill rather than packed decoding alone.

---

## Appendix A. Environment, Provenance, and Configuration Identifiers

- **Model / Tokenizer:** `ByteDance/Ouro-1.4B` (`be7d84acc14fbbaa` checkpoint revision, `config.json` `model_type: ouro`, 269 safetensor tensors totaling `2,869,336,434` bytes).
- **Dependencies:** Python 3.11, `torch==2.11.0+cu130`, `transformers==5.8.1`, `triton==3.6.0`.
- **Prompt & Split Protocol:** Official Ouro chat template (`<|im_start|>user\n{prompt}<|im_end|>\n<|im_start|>assistant\n`), `chunk_size=4096`, `exit_at_step=3`, greedy decoding. `splits/phase6_unseen_final/ouro_items.jsonl` ($N=744$) was frozen for Paper 7 [3] (`PHASE6_FREEZE_RECEIPT.json`, `2026-12-01T15:07:41Z`) and is a reused held-out split.
- **Configuration Identifier Mapping:**
  - `sef_1p625`: SEF `1.750` actual bpe, `K=(3,2,1,1), V=(2,2,1,1)`.
  - `sef_2p000`: SEF `2.125` actual bpe, `K=(3,2,2,1), V=(2,2,2,2)`.
  - `indep_1p50_fwht`: Independent `1.625` actual bpe, `K=V=(2,1,2,1)`.
  - `indep_2p000`, `mid_2p000`, `sef_2p000`, `sef_2p000_bf16_prefill`, `sef_2p000_bf16_prefill_then_compress`: `MatchedOnlineCache` ablation arms in `experiments/ablate_sef_failure_mechanism.py`.
  - `deployed_sef_2p000`, `deployed_sef_2p000_bf16_prefill_then_compress`: Deployed `SEFCache` (`src/ouro_sef_cache.py`, `src/cuda_ouro_sef.py`) arms with `compress_prefill=True` and `compress_prefill=False`.
- **Retained Audit Artifacts (`supplement.zip`):** `results/phase6_unseen_final/ouro_sef_unseen.json`, `ouro_sef_unseen_per_item.jsonl` (2,232 records; note raw text continuations are not stored for the 744-item sweep, whereas all 640 continuations are retained for the 80-item ablation), `ouro_split_manifest_744.json`, `PHASE6_FREEZE_RECEIPT.json`, `results/diag_ouro_cross_loop/failure_mechanism_ablation_v2.json` and `.jsonl`, `ablation_80_inputs.json`, `sub2bit.json` ($N=44$ with per-item observations), `decoupled_midpoint_vs_sef.json` ($N=46$ with per-item observations), `prefix_diagnostic_manifest_n44.json`, `prefix_diagnostic_manifest_n46.json`, `fp16_hadamard_roundtrip.json`, `reconstruct_phase6_inputs.py`, `phase6_prompt_protocol.json`, and all transitive `src/` and `experiments/` modules.

---

## References

[1] W. Yang and S. Liu. *FlashLoop: Fast and Memory-Efficient Looped Transformers via Lazy Updates*. arXiv:2609.29812, 2026.  
[2] *Midpoint Cross-Iteration KV Prediction and Split-K Compressed Serving for Looped Transformers*. rStation Paper 2, v1, Nov 29, 2026.  
[3] *Unified Zero-Materialization Serving Across Weight-Tied Recurrence and Untied Hybrid Depth*. rStation Paper 7, v1, Dec 5, 2026.  
[4] ByteDance. *Ouro-1.4B Official Model Configuration*. HuggingFace `ByteDance/Ouro-1.4B`, 2026.  
[5] M. Cheong and S. Yoo. *LoopVQ: Sub 1-bit KV Cache Quantization for Looped Transformers*. arXiv:2611.05304, 2026.  
[6] H. Kim, J. Lee, S. Cho, D. Han, I. Han, and S. Kim. *ResidualQuant: KV Cache Quantization for Looped Transformers with 2-Bit Residuals*. arXiv:2610.10381v2, 2026.
