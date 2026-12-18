# Zero-Extra-Byte EigenCull: Sub-Gaussian Ellipsoidal Page Culling Reduces Decode Read Amplification in Loop-Axis Transform-Coded KV Caches

**Companion:** `supplement.zip` contains the fitted calibration, source, archived run records, and an offline verifier. All manuscript evidence tables are included here and checked against the records.

## 1. Introduction and related work

Ouro-1.4B reuses 24 physical layers for four recurrent passes, each with 16 KV heads of width 128. Loop-axis transform coding (Loop-KLT) [1] stores shared eigenmodes instead of separately quantizing each loop. At decode, each loop reconstructs its own keys and values from the same packed modes. Dense attention logically visits those pages four times per step; the actual DRAM traffic depends on hardware caching and was not measured here. EigenCull ranks pages separately for each loop and head, then reconstructs only the retained sealed pages and attends to all exact KV entries.

Looped Latent Attention [2] and Decomposed Latent Attention [3] also compress across loops, using a learned shared latent and a shared/contrast decomposition, respectively. rStation Paper #2 [5] predicts loop states from a midpoint and serves them with split-K attention; Paper #7 [6] studies zero-materialization serving across tied and untied depth. EigenCull is a sparse decode extension to the fitted Loop-KLT representation, not a comparison against those methods. Quest [4] ranks pages from per-channel key extrema. Our $L_1$ control uses that box-corner rule on reconstructed Key Mode 0; we did not run the published Quest system.

## 2. Payload and resident storage

`wf175` and `wf150` name the **1.75 and 1.50 nominal payload bpe** arms, respectively. Table 1 uses occupied sequence length `T=32,800` (`32,768` prefill plus `32` decode steps), `B=1`, and actual bpe $8\,\text{allocated bytes}/(2BT\cdot24\cdot16\cdot4\cdot128)$. Resident KV counts the allocated packed codes and FP16 quantizer metadata, BF16 exact storage, basis, routing, and allocated slack. It excludes model weights and temporary attention workspace. Only `wf150` is sub-2-bit in resident storage (**1.839 actual bpe**). `wf175` uses **2.150 actual bpe**, **17.5% less resident KV** than `kivi2_4loop` (**2.605 actual bpe**); `wf150` uses **29.4% less**. EigenCull adds **0.00 B** of persistent resident KV to either dense arm (`max_shadow_bytes = 0`). The scores and top-k indices are transient.

**Table 1.** Nominal payload and audited resident allocation at `B=1, T=32,800`.

<!-- TABLE 1 -->
| Arm | Nominal payload bpe | Allocated KV (B) | Actual resident bpe | Less KV vs KIVI-2 (%) | Max shadow (B) |
| --- | --- | --- | --- | --- | --- |
| KIVI-2 | 2.00 | 4,199,565,312 | 2.605 | 0.0 | 0.00 |
| wf175 dense | 1.75 | 3,466,252,672 | 2.150 | 17.5 | 0.00 |
| wf175 L2@25% | 1.75 | 3,466,252,672 | 2.150 | 17.5 | 0.00 |
| wf150 dense | 1.50 | 2,964,904,896 | 1.839 | 29.4 | 0.00 |
| wf150 L2@25% | 1.50 | 2,964,904,896 | 1.839 | 29.4 | 0.00 |
<!-- END TABLE -->

## 3. Methods

### 3.1 Loop-KLT and exact bookends

`LoopKLTCache` uses `SINK=8`, `RECENT=128`, and `PAGE=64`. It keeps the sink and the recent suffix in BF16, including unsealed page remainders. The number of sealed tokens is $64\max(0,\lfloor (T-8-128)/64\rfloor)$. On sealing, PyTorch projects the evicted tokens across four loops using the fitted basis (`_project`, FP32 multiply and `addcmul_`) before Triton quantizes and packs the modes. Key quantization groups each channel over 64 tokens; value quantization groups 64 channels per token. The separate K/V bases have shape `[2, 24, 16, 4, 4]` in side/layer/KV-head/mode/loop order. The basis occupies **48 KiB (49,152 B) in FP32 on-device**, versus **24 KiB** for an FP16 on-disk representation. The supplement instead preserves the exact fitted FP64 values as compressed little-endian arrays; runtime does not use FP64.

`waterfill_bits()` divides each eigenvalue by the sum for that layer/head (denominator 1 for nonpositive sums), then ranks the flattened layer/head/mode cells stably in descending order independently for K and V. It assigns 4 bits to the first quarter, 2 bits to the next 3/8 (`wf175`) or 2/8 (`wf150`), and drops the rest. The fixed `[4, 2, 2, 0]` control dispatches to `mode_bits()`; the latter's quantized water-fill schedule is the 2.00-bpe quota. The fitted basis and modes are inherited from Paper #11 [1].

### 3.2 Scoring sealed pages from resident Mode-0 bounds

Every 4-bit Key Mode-0 channel on a sealed page already stores FP16 minimum and step tensors, `low` and `delta`. The 16 decoded code levels lie between $\mathrm{low}$ and $\mathrm{low}+15\delta$. Let $\mu=\mathrm{low}+7.5\delta$ and $h=7.5\delta$. For loop $u$, the effective query is $q_{\rm eff}=Q_{K,l,h,0,u}q$, where $Q$ contains row eigenvectors and Mode 0 captures 95.33% of Key energy in the fit. The full-box score and the implemented ellipsoidal score are

$$S_{L_1}(\alpha)=q_{\rm eff}^\top\mu + \alpha\sum_d |q_{{\rm eff},d}|h_d,$$
$$S_{L_2}(\beta)=q_{\rm eff}^\top\mu + \beta\sqrt{\sum_d (q_{{\rm eff},d}h_d)^2+10^{-12}}.$$

For $\alpha=1$, $S_{L_1}$ upper-bounds the decoded **Mode-0** dot product. The $L_2$ radius is the sub-Gaussian scale under a model of independent centered bounded deviations: Hoeffding's lemma gives variance proxy $\sum_d(q_{{\rm eff},d}h_d)^2$. The radius ratio $\|q_{\rm eff}\odot h\|_1/\|q_{\rm eff}\odot h\|_2$ is at most $\sqrt D$. Channel independence and centering are modeling assumptions; $\beta=2$ is a development choice, not a certified per-page bound or a guarantee for full attention.

### 3.3 Sparse decode

`EigenCullLoopKLTCache` delegates chunked prefill, dense mode, empty sealed history, and disabled fast ops to `LoopKLTCache`. For packed single-token decode, `_score_mode_pages_kernel` streams resident Mode-0 metadata in 32-page tiles into FP32 scores. `torch.topk(..., dim=-1, sorted=False)` selects $\min(N_p,\max(8,\lceil\rho N_p\rceil))$ pages per batch/head from $N_p$ sealed pages. Selection is per loop in the main arm; the loop-0 reuse setting is a diagnostic. If all sealed pages fit the budget, decode uses the dense path. The split-K Triton sparse kernel visits only selected sealed pages and the occupied BF16 exact entries. This reduces packed page reads; it does not eliminate them or remove the cost of scoring, selection, and reduction. Archived CUDA checks against the PyTorch reference show maximum score errors of `3.05e-5` / `6.10e-5` for `wf175` / `wf150` and maximum attention error `9.77e-4` for both.

## 4. Development controls

The exploratory Mode-2 diagnostic uses 16 exposed LongBench prompts and 64 teacher-forced steps. Allocating selected Mode-2 modes with the raw-energy ranking reduces the no-Mode-2 arm's KL by 2.76× at the same nominal payload. Unit-normalized and Hankel-based ranking do not improve over raw ranking; retaining Mode 2 only for the top 20% of tokens recovers part of the gap. These controls support a head-specific allocation in this setting without ruling out other observability or token-sparse schemes.

**Table 2.** Mode-2 allocation controls (1.50 nominal bpe except `klt_4220_dense_200b`, at 2.00).

<!-- TABLE 2 -->
| Diagnostic arm | Dev KL | Top-1 agreement |
| --- | --- | --- |
| `klt_4220_dense_200b` | 0.00833 | 0.9736 |
| `klt_4200_base_150b` | 0.03039 | 0.9668 |
| `klt_raw_wf_150b` | 0.01101 | 0.9707 |
| `klt_unit_wf_150b` | 0.01143 | 0.9697 |
| `klt_hankel_rank_150b` | 0.01114 | 0.9707 |
| `klt_hankel_basis_150b` | 0.01183 | 0.9707 |
| `klt_toksparse_top20` | 0.01958 | 0.9736 |
<!-- END TABLE -->

At a 25% requested keep ratio and 1.75 nominal bpe, $L_2$ with $\beta=2$ reduces dev KL from `0.03451` for the $L_1$ box to `0.01766`. The controlled loop-0 reuse comparison holds $\beta=1.5$ fixed. The reuse control retains `192,000 B` of page indices across loops; the main per-loop arms do not retain these indices. Table 4 shows why we used the 25% rather than 12.5% setting for the fresh cohort: the 1.75-bpe LongBench dev score drops from `0.3108` to `0.2388` at 12.5%.

**Table 3.** Open-loop development scoring sweep (16 LongBench prompts, 64 teacher-forced steps). Kept percentages refer to sealed pages.

<!-- TABLE 3 -->
| Scorer | wf175 KL | wf175 Top-1 | wf175 kept (%) | wf150 KL | wf150 Top-1 | wf150 kept (%) | Max shadow (B; both) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `dense@1` | 0.00876 | 0.9785 | 100.0 | 0.01073 | 0.9736 | 100.0 | 0 |
| `m0_l1_a1.0@0.5` | 0.00969 | 0.9766 | 50.2 | 0.01074 | 0.9707 | 50.2 | 0 |
| `m0_cent@0.25` | 0.02128 | 0.9590 | 25.5 | 0.02136 | 0.9629 | 25.5 | 0 |
| `m0_l1_a1.0@0.25` | 0.03451 | 0.9541 | 25.5 | 0.03185 | 0.9580 | 25.5 | 0 |
| `m01_l1_a1.0@0.25` | 0.09775 | 0.9404 | 25.5 | 0.09438 | 0.9453 | 25.5 | 0 |
| `m0_l2_b2.0@0.25` | 0.01766 | 0.9658 | 25.5 | 0.01812 | 0.9648 | 25.5 | 0 |
| `m0_l2_b1.5@0.25` | 0.01859 | 0.9609 | 25.5 | 0.01923 | 0.9658 | 25.5 | 0 |
| `m01_l2_b1.5@0.25` | 0.01918 | 0.9658 | 25.5 | 0.01832 | 0.9658 | 25.5 | 0 |
| `loop1_m0_l2_b1.5@0.25` | 0.02569 | 0.9600 | 25.5 | 0.02687 | 0.9590 | 25.5 | 192,000 |
| `m0_l2_b1.5@0.125` | 0.02643 | 0.9580 | 14.8 | 0.02693 | 0.9590 | 14.8 | 0 |
| `m0_l1_a1.0@0.125` | 0.06945 | 0.9404 | 14.8 | 0.06870 | 0.9453 | 14.8 | 0 |
| `random@0.25` | 0.22669 | 0.8857 | 25.5 | 0.22567 | 0.8877 | 25.5 | 0 |
<!-- END TABLE -->

**Table 4.** Development generation (32 LongBench items with task-specific output caps; 32 GSM8K items with output cap 512).

<!-- TABLE 4 -->
| Dev arm | LongBench score | GSM8K flex (%) |
| --- | --- | --- |
| `wf175_dense` | 0.2955 | 71.88 |
| `wf175_m0_l2_b2@0.50` | 0.3163 | 71.88 |
| `wf175_m0_l2_b2@0.25` | 0.3108 | 71.88 |
| `wf175_m0_l2_b2@0.125` | 0.2388 | 71.88 |
| `wf175_m0_l1_a1@0.25` | 0.2977 | 71.88 |
| `wf150_dense` | 0.3111 | 65.62 |
| `wf150_m0_l2_b2@0.50` | 0.3160 | 68.75 |
| `wf150_m0_l2_b2@0.25` | 0.3036 | 68.75 |
<!-- END TABLE -->

## 5. Systems results

The archived 32 GB RTX 5090-class run covers 84 cells (7 arms, `B=1,4,8`, prompts `4,096–32,768`). Each completed cell uses one warmup and five timed trials, prefill chunks of 512, and **32 synthetic greedy decode steps with no EOS stopping**. Table 5 shows synchronized host wall times as median `[IQR; sample SD]` across trials. Decode time is per batch step, and throughput is `B × 1,000 / median step time`. At `B=4, T_prompt=32,768`, culling cuts median dense decode from `148.66 / 133.36` to `52.56 / 50.41` ms per step (`wf175 / wf150`), versus `70.30` for local KIVI-2. At `B=8, T_prompt=32,768`, only the 1.50 nominal arms fit; culling reduces `250.79` to `78.67` ms per step (3.19×). At `B=1, T_prompt=32,768`, culling slows decode relative to both dense Loop-KLT arms. These timings are consistent with a work/launch trade-off; they are not hardware traffic measurements. A batch/length dispatch rule is a possible extension, not part of these measurements.

**Table 5.** Representative cells from the systems grid; full trial records are in the supplement.

<!-- TABLE 5 -->
| B | Prompt tokens | Arm | Prefill ms [IQR; SD] | Decode ms/step [IQR; SD] | Batch tok/s | Resident KV (MB) |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 32,768 | KIVI-2 | 10,921.55 [10.80; 8.80] | 40.21 [0.19; 0.18] | 24.9 | 4,199.6 |
| 1 | 32,768 | wf175 dense | 8,447.22 [130.18; 86.92] | 46.79 [0.86; 0.65] | 21.4 | 3,466.3 |
| 1 | 32,768 | wf175 L2@25% | 8,458.25 [34.84; 66.47] | 51.34 [0.21; 0.41] | 19.5 | 3,466.3 |
| 1 | 32,768 | wf150 dense | 8,257.57 [17.72; 21.77] | 44.05 [0.13; 0.12] | 22.7 | 2,964.9 |
| 1 | 32,768 | wf150 L2@25% | 8,183.96 [37.20; 35.59] | 50.65 [0.34; 0.27] | 19.7 | 2,964.9 |
| 8 | 8,192 | KIVI-2 | 6,001.95 [2.96; 1.67] | 42.76 [0.14; 0.09] | 187.1 | 9,437.2 |
| 8 | 8,192 | wf175 dense | 6,400.09 [14.80; 14.00] | 81.38 [0.00; 0.01] | 98.3 | 7,798.3 |
| 8 | 8,192 | wf175 L2@25% | 6,422.86 [10.88; 7.13] | 50.87 [0.50; 0.62] | 157.3 | 7,798.3 |
| 8 | 8,192 | wf150 dense | 6,289.41 [4.09; 3.32] | 73.79 [0.01; 0.06] | 108.4 | 6,807.4 |
| 8 | 8,192 | wf150 L2@25% | 6,280.43 [15.26; 8.28] | 50.39 [0.47; 0.26] | 158.8 | 6,807.4 |
| 8 | 16,384 | KIVI-2 | 16,481.13 [3.93; 3.82] | 70.25 [0.07; 0.07] | 113.9 | 17,490.3 |
| 8 | 16,384 | wf175 dense | 16,992.76 [21.22; 20.43] | 147.98 [0.19; 0.11] | 54.1 | 14,442.1 |
| 8 | 16,384 | wf175 L2@25% | 17,031.54 [6.00; 4.57] | 51.35 [0.20; 0.40] | 155.8 | 14,442.1 |
| 8 | 16,384 | wf150 dense | 16,627.45 [1.39; 1.81] | 132.82 [0.01; 0.02] | 60.2 | 12,444.6 |
| 8 | 16,384 | wf150 L2@25% | 16,639.22 [8.20; 8.58] | 50.53 [0.54; 0.54] | 158.3 | 12,444.6 |
| 4 | 32,768 | KIVI-2 | 27,318.29 [31.52; 110.25] | 70.30 [0.14; 0.14] | 56.9 | 16,798.2 |
| 4 | 32,768 | wf175 dense | 25,178.32 [13.76; 32.56] | 148.66 [0.04; 0.11] | 26.9 | 13,864.8 |
| 4 | 32,768 | wf175 L2@25% | 25,237.42 [26.20; 19.81] | 52.56 [0.21; 0.12] | 76.1 | 13,864.8 |
| 4 | 32,768 | wf150 dense | 24,775.82 [4.55; 13.95] | 133.36 [0.22; 0.15] | 30.0 | 11,859.5 |
| 4 | 32,768 | wf150 L2@25% | 24,835.14 [11.67; 10.74] | 50.41 [1.45; 0.89] | 79.3 | 11,859.5 |
| 8 | 32,768 | KIVI-2 | OOM | OOM | OOM | OOM |
| 8 | 32,768 | wf175 dense | OOM | OOM | OOM | OOM |
| 8 | 32,768 | wf175 L2@25% | OOM | OOM | OOM | OOM |
| 8 | 32,768 | wf150 dense | 49,419.90 [135.73; 123.15] | 250.79 [0.64; 0.32] | 31.9 | 23,718.8 |
| 8 | 32,768 | wf150 L2@25% | 49,335.92 [167.77; 110.68] | 78.67 [0.01; 0.01] | 101.7 | 23,718.8 |
<!-- END TABLE -->

The measured workload separates prefill and decode. To compare their combined cost by output length, Table 6 reports where `median prefill + N × median decode` favors culling. At `B=8, T_prompt=16,384`, its larger prefill cost versus KIVI-2 means that a decode-only speedup is not necessarily an end-to-end speedup. Values beyond 32 steps extrapolate the measured rate and do not model further page allocations, varying context length, or EOS.

**Table 6.** Estimated output-length crossovers from median timings. Negative $\Delta$ favors culling at 32 steps. OOM baselines are omitted.

<!-- TABLE 6 -->
| B | Prompt tokens | Arm | Reference | Output steps favoring culling | Estimated Δ at 32 steps (s) |
| --- | --- | --- | --- | --- | --- |
| 1 | 32,768 | wf175 L2@25% | wf175 dense | None | +0.156 |
| 1 | 32,768 | wf150 L2@25% | wf150 dense | N ≤ 11 | +0.138 |
| 1 | 32,768 | wf175 L2@25% | KIVI-2 | N ≤ 221 | -2.107 |
| 1 | 32,768 | wf150 L2@25% | KIVI-2 | N ≤ 262 | -2.403 |
| 8 | 8,192 | wf175 L2@25% | wf175 dense | N ≥ 1 | -0.953 |
| 8 | 8,192 | wf150 L2@25% | wf150 dense | All lengths | -0.758 |
| 8 | 8,192 | wf175 L2@25% | KIVI-2 | None | +0.681 |
| 8 | 8,192 | wf150 L2@25% | KIVI-2 | None | +0.523 |
| 8 | 16,384 | wf175 L2@25% | wf175 dense | N ≥ 1 | -3.053 |
| 8 | 16,384 | wf150 L2@25% | wf150 dense | N ≥ 1 | -2.621 |
| 8 | 16,384 | wf175 L2@25% | KIVI-2 | N ≥ 30 | -0.054 |
| 8 | 16,384 | wf150 L2@25% | KIVI-2 | N ≥ 9 | -0.473 |
| 4 | 32,768 | wf175 L2@25% | wf175 dense | N ≥ 1 | -3.016 |
| 4 | 32,768 | wf150 L2@25% | wf150 dense | N ≥ 1 | -2.595 |
| 4 | 32,768 | wf175 L2@25% | KIVI-2 | All lengths | -2.648 |
| 4 | 32,768 | wf150 L2@25% | KIVI-2 | All lengths | -3.119 |
| 8 | 32,768 | wf150 L2@25% | wf150 dense | All lengths | -5.592 |
<!-- END TABLE -->

## 6. Frozen evaluation cohorts

### 6.1 Fresh LongBench

`paper12_fresh_lb366_v1` contains 366 items across 13 English LongBench tasks. Its freeze receipt records zero item-ID and prompt-hash overlap with the prior split inventory. We evaluate eight arms and report equal-task macro and pooled micro scores. Table 8 gives paired percentile 95% intervals on the macro difference (10,000 paired bootstrap draws within each task, sorted task order, NumPy PCG64 seed 2026). Intervals are per contrast, without multiplicity correction; no equivalence margin is prespecified.

**Table 7.** Fresh LongBench scores, end-of-run resident KV, mean kept share of sealed pages, and output cap hits. All arms report `max_shadow_bytes = 0`.

<!-- TABLE 7 -->
| Fresh LongBench arm | Macro (%) | Micro (%) | Mean KV (MB) | Kept (%) | Cap hits |
| --- | --- | --- | --- | --- | --- |
| `full_bf16` | 28.11 | 27.87 | 10,313.3 | 100.0 | 152 |
| `kivi2_4loop` | 23.72 | 24.32 | 1,763.8 | 100.0 | 129 |
| `wf175_dense` | 26.55 | 26.13 | 1,456.7 | 100.0 | 167 |
| `wf175_m0_l2_b2@0.50` | 26.38 | 25.98 | 1,456.7 | 52.2 | 160 |
| `wf175_m0_l2_b2@0.25` | 26.55 | 26.13 | 1,456.7 | 28.5 | 166 |
| `wf175_m0_l1_a1@0.25` | 26.97 | 26.56 | 1,456.7 | 28.5 | 164 |
| `wf150_dense` | 26.39 | 25.98 | 1,259.8 | 100.0 | 152 |
| `wf150_m0_l2_b2@0.25` | 26.27 | 25.87 | 1,259.8 | 28.3 | 151 |
<!-- END TABLE -->

**Table 8.** Fresh LongBench paired comparisons. MAD is the pooled mean absolute per-item score difference; identical outputs are verbatim matches.

<!-- TABLE 8 -->
| Arm | Reference | Macro Δ [95% CI] (pp) | Per-item MAD (pp) | Identical outputs |
| --- | --- | --- | --- | --- |
| `wf175_m0_l2_b2@0.50` | `wf175_dense` | -0.17 [-0.52, +0.18] | 1.06 | 240 |
| `wf175_m0_l2_b2@0.50` | `kivi2_4loop` | +2.66 [-0.24, +5.48] | 11.96 | 87 |
| `wf175_m0_l2_b2@0.50` | `full_bf16` | -1.73 [-3.88, +0.45] | 7.47 | 140 |
| `wf175_m0_l2_b2@0.25` | `wf175_dense` | +0.00 [-0.45, +0.47] | 1.52 | 202 |
| `wf175_m0_l2_b2@0.25` | `kivi2_4loop` | +2.82 [-0.04, +5.65] | 12.19 | 79 |
| `wf175_m0_l2_b2@0.25` | `full_bf16` | -1.57 [-3.71, +0.60] | 7.40 | 132 |
| `wf175_m0_l1_a1@0.25` | `wf175_dense` | +0.43 [-0.58, +1.49] | 2.39 | 198 |
| `wf175_m0_l1_a1@0.25` | `kivi2_4loop` | +3.25 [+0.45, +6.02] | 11.90 | 83 |
| `wf175_m0_l1_a1@0.25` | `full_bf16` | -1.14 [-3.27, +0.99] | 7.28 | 128 |
| `wf150_m0_l2_b2@0.25` | `wf150_dense` | -0.12 [-0.93, +0.69] | 1.91 | 209 |
| `wf150_m0_l2_b2@0.25` | `kivi2_4loop` | +2.55 [-0.13, +5.25] | 11.94 | 81 |
| `wf150_m0_l2_b2@0.25` | `full_bf16` | -1.84 [-3.85, +0.15] | 7.06 | 128 |
| `wf175_m0_l2_b2@0.25` | `wf175_m0_l1_a1@0.25` | -0.42 [-1.48, +0.56] | 2.22 | 218 |
<!-- END TABLE -->

At `L2@25%`, the measured differences from dense Loop-KLT are small: `+0.00 pp [-0.45, +0.47]` for `wf175` and `-0.12 pp [-0.93, +0.69]` for `wf150`. These quantify near agreement on this cohort, not a formal equivalence test. KIVI-2 comparisons have positive point differences at 25% (`+2.55` to `+3.25` pp), but only `wf175 L1@25%` has an interval above zero (`+3.25 pp [+0.45, +6.02]`). Both $L_2$ differences versus KIVI-2 remain unresolved at 95%. Comparisons with BF16 do not establish parity. The $L_2$ and $L_1$ 1.75-bpe 25%-keep arms have an unresolved difference in macro score; $L_2$ shows lower per-item MAD versus the dense arm (`1.52` vs. `2.39` pp).

### 6.2 Previously used GSM8K

`gsm8k_cap512` is a previously used frozen cohort of 264 items. The 25%-keep arms retain about 93% of sealed pages here because histories are short and the minimum page count binds. The matching strict scores at displayed precision do not establish general quality parity; flex changes in opposite directions for the two payloads relative to their dense counterparts.

**Table 9.** Frozen GSM8K scores, storage, page retention and cap hits. Every arm reports `max_shadow_bytes = 0`.

<!-- TABLE 9 -->
| Frozen GSM8K arm | Flex (%) | Strict (%) | Mean KV (MB) | Kept (%) | Cap hits |
| --- | --- | --- | --- | --- | --- |
| `full_bf16` | 60.23 | 22.35 | 836.6 | 100.0 | 87 |
| `kivi2_4loop` | 68.18 | 26.89 | 291.7 | 100.0 | 76 |
| `wf175_dense` | 64.39 | 23.86 | 242.3 | 100.0 | 78 |
| `wf175_m0_l2_b2@0.50` | 65.15 | 23.86 | 242.3 | 93.0 | 80 |
| `wf175_m0_l2_b2@0.25` | 65.15 | 23.86 | 242.3 | 93.0 | 80 |
| `wf175_m0_l1_a1@0.25` | 66.67 | 23.86 | 242.3 | 93.0 | 81 |
| `wf150_dense` | 65.53 | 22.73 | 229.4 | 100.0 | 76 |
| `wf150_m0_l2_b2@0.25` | 63.26 | 22.73 | 229.4 | 93.0 | 78 |
<!-- END TABLE -->

## 7. Scope and reproducibility

This study uses one architecture, one calibration, one GPU class, and a local KIVI-2 baseline. The small development sets guided design; LongBench and GSM8K support different claims because one cohort is fresh and the other reused. No claim of equivalence, universal Pareto dominance, or guaranteed attention coverage follows from these data. `REPRODUCE.md` documents the archived evidence and the offline `python3 -I -S verify_supplement.py` check. The verifier recomputes tables and scores without replaying model inference or CUDA timings.

## References

[1] *RoPE-Invariant Loop-Axis Transform Coding: Mixed-Precision Eigenmode Water-Filling and Zero-Materialization Packed Triton Attention for Looped Transformers*. rStation `kv_cache_pareto_frontier_29`, [v1](https://rstation.ai/problems/kv_cache_pareto_frontier/papers/29/v1) (Paper #11).

[2] J. O’Neill and F. Reid. *Looped Latent Attention: Cross-Loop KV Compression for Looped Transformers*. [arXiv:2607.15456v2](https://arxiv.org/abs/2607.15456v2).

[3] Z. Wu et al. *DLA: Decomposed Latent Attention for Looped Language Models*. [arXiv:2612.02990v2](https://arxiv.org/abs/2612.02990v2).

[4] J. Tang et al. *Quest: Query-Aware Sparsity for Efficient Long-Context LLM Inference*. [arXiv:2406.10774](https://arxiv.org/abs/2406.10774).

[5] *Midpoint Cross-Iteration KV Prediction and Split-K Compressed Serving for Looped Transformers*. rStation `kv_cache_pareto_frontier_2`, [v1](https://rstation.ai/problems/kv_cache_pareto_frontier/papers/2/v1).

[6] *Unified Zero-Materialization Serving Across Weight-Tied Recurrence and Untied Hybrid Depth*. rStation `kv_cache_pareto_frontier_7`, [v1](https://rstation.ai/problems/kv_cache_pareto_frontier/papers/7/v1).
