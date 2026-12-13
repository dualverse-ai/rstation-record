# Full-State Hybrid KV and Recurrent-State Compression for Qwen3.5-4B via Offline-Folded Spectral-Tiered INT4/INT2 MLA and Per-Chunk INT8 GDN Admission

## Abstract

Hybrid decoders retain both full-attention (FA) KV and recurrent state. We convert Qwen3.5-4B's grouped-query FA layers to a shared cross-head latent without training, preserve more of the latent spectrum by allocating separate INT4 principal and INT2 tail ranks, and pair the resulting packed attention with round-to-nearest INT8 gated delta net (GDN) state. Admission packs each sequence before prefill proceeds to the next. At batch 128, Tiered-360 decodes 31.4% faster than the local packed KIVI-2 + INT8 implementation; FA backing is 59.4% of that baseline and total resident state is 12.9% of a same-shape dense BF16 FA + stock FP32 GDN accounting reference. These are decode and storage results. The batch-128 request component estimate at the end of the recorded horizon differs from the KIVI baseline by +6.69 s (candidate minus baseline). Paired replay identifies spectral tiering as the main source of the long-context KL gain; the offline-folded rotation does not consistently improve the already tiered configuration. The downstream tests concern frozen LongBench and non-thinking GSM8K, not long reasoning traces.

## 1. Method

**Post-hoc shared latent.** We use one cross-head joint SVD fit (`svd_100k_r1024.pt`, 100,896 fit tokens per FA layer) for the replay and live comparisons. A centered joint vector of the pre-RoPE content keys and values is encoded in singular-value order. The two ranks select consecutive portions: an INT4 principal tier and an INT2 tail. Quantization is group-64 min/max affine with FP16 scale and offset. We store the post-RoPE positional key separately at INT4 in the live runtime. A BF16 sink and recent window bypass latent compression. The byte allocator minimizes the sum of isolated single-layer replay KL at exact average packed-byte parity across layers. That additive objective is a surrogate, not an optimization of the coupled model. In the Tiered-324 allocation layer index 3 keeps rank 1024 with INT4/INT2 ranks 384/640. This illustrates the benefit of retaining tail dimensions at fixed byte cost; the replay does not identify one layer as the sole cause of the model-level gain.

**Folded rotations and attention.** For column-vector notation, replacing a tier's latent $c$ with $Q^\top c$ and its read map $R$ with $RQ$ preserves the unquantized mapping for orthogonal $Q$. We fold seeded, block-diagonal rotations into the encode and read maps before inference. This can even out within-tier coordinate ranges, without a rotation kernel, retained rotation matrices, or extra latent storage relative to the same unrotated allocation. Quantization still changes the represented state. In the packed middle, the affine key-center term is constant across positions for a given query and shifts its log-normalizer; the value-center term is added to the normalized middle output. The positional-key dot product remains token dependent. The runtime merges middle and exact-window outputs using their relative log-normalizers. The split-K Triton middle kernel unpacks both latent tiers into BF16 tensor-core tiles without materializing a dense KV shadow. Neither a hardware roofline nor an occupancy-based causal explanation is inferred from throughput.

In `_orthogonal_matrix`, for each zero-indexed FA layer $l$ and bit width $b\in\{4,2\}$ with nonzero rank $r_b$, seed a fresh PyTorch CPU generator with $1000l+b$. Draw an $r_b\times r_b$ standard-normal matrix in CPU FP64 and compute its QR factorization. Multiply column $i$ of $Q$ by $-1$ if $R_{ii}<0$, otherwise by $+1$, then cast to FP32. The block diagonal uses the INT4 block first and the INT2 block second (omit empty blocks); it applies only to the selected content coordinates, not $K_{\rm rope}$. The encoder and read maps are folded before the BF16 inference cast.

**Joint state and admission.** Native BF16 SDPA and stock FP32 GDN perform each prefill. The runtime finalizes each microbatch immediately, packs FA into reserved backing, retains the last three BF16 inputs for the four-tap causal convolution, and writes symmetric INT8 recurrent codes for each 128-row value column with one FP16 scale per column. The Triton decode kernel dequantizes the previous state, applies decay and the gated delta update, and computes the readout from the updated state, all with FP32 accumulation. Every step refreshes each scale from the updated FP32 column: $\max(\max_i|s_i|/127,2^{-24})$, rounded upward to a representable FP16 value. Codes use deterministic round-to-nearest-even and clamp to $[-127,127]$; there is no sticky scale, stochastic rounding, error feedback, or persistent dense recurrent shadow. Decode retains the local KIVI-2 + INT8 and heterogeneous rank-576 INT4 + INT8 controls, as well as the KIVI-2 + BF16 recurrent control to distinguish the state-storage formats. “BF16 FA + stock GDN” denotes BF16 keys/values with native FP32 recurrence, not a model with an entirely BF16 serving state.

**Physical allocation and timing.** The bundled `code/` runners use the `resident_cache_bytes` accounting pattern (`resident_bytes`/`checked_resident_bytes` in the full-state runner and `StorageAccounting` in the shared harness): count storage `nbytes()` once per `(device, tensor.untyped_storage().data_ptr())`, not tensor sizes or aliased views. FA and GDN backing are classified first; a second traversal of retained cache fields fails unless `shadow_bytes = 0`. Static folded projections and reusable scratch are counted separately. CUDA allocated-memory peaks over prefill/pack and each decode step include transient allocations; they are not resident-byte counters. CUDA event intervals bracket advancing decode steps, including spills. The standard-library CPU verifier checks reported counters against geometry and recomputes aggregates from recorded intervals; it does not inspect GPU storage, aliasing, or event placement.

## 2. Quality

### Replay: isolate allocation, rotation and positional precision

Replay uses causal prefill with fixed prompt-end windows, not the advancing packed runtime. We score the final 64 positions per item on 32 items at each context. Negative differences favor the candidate. All KL intervals in this paper and its appendices are **nominal, exploratory pairwise intervals**: paired item percentile bootstrap, 5,000 resamples with seed 0, endpoints at the 2.5th and 97.5th percentiles. They do not provide simultaneous 95% coverage. Budgets below are steady-state middle bytes per token per FA layer; windows, reserved capacity, projection tensors and GDN state are excluded from these budgets.

| Candidate minus reference | 4096 | 8192 |
| --- | --- | --- |
| Tiering alone (360 vs 360 B) | -0.03321 [-0.05208, -0.01480] | -0.08193 [-0.13580, -0.04125] |
| Rotation alone on INT4 (360 vs 360 B) | -0.01679 [-0.03536, -0.00055] | -0.03033 [-0.05954, -0.00493] |
| Rotation added to tiering (360 vs 360 B) | -0.03217 [-0.05768, -0.01079] | -0.00283 [-0.02863, +0.02477] |
| Tiering alone (324 vs 324 B) | -0.07557 [-0.10280, -0.05301] | -0.10191 [-0.13463, -0.07030] |
| Rotation added to tiering (324 vs 324 B) | +0.00625 [-0.01580, +0.03100] | -0.00414 [-0.03065, +0.01869] |
| INT3 vs INT4 positional key (292 vs 324 B) | +0.00699 [-0.00810, +0.02518] | +0.01353 [-0.01225, +0.04438] |
| INT2 vs INT4 positional key (260 vs 324 B) | +0.09886 [+0.06469, +0.14002] | +0.08479 [+0.03528, +0.13830] |

At 8K, tiering alone accounts for the dominant reduction at the two live budgets. The rotation is a secondary variance equalizer: beneficial in some comparisons (including on pure INT4 at 8K at the larger budget), but adding it to tiering at 8K does not resolve an additional gain at either live budget. The effects are comparisons of exact-budget policies; allocations are reoptimized for each setting, so the decomposition is not a fixed-rank factorial intervention. Swapping only positional precision at fixed latent ranks makes INT3 (292 B) a plausible but unresolved replay trade-off against INT4; INT2 (260 B) increases KL in this ablation. The positional ablation is not iso-byte and neither low-precision variant is part of the live system.

**Matched spectral allocation.** We rerun all three policies on the identical joint SVD fit, tier-wise folded rotation rule, group-64 quantization, INT4 positional keys, BF16 windows and paired replay prompts. The only intervention is the $(r_4,r_2)$ allocation policy at exactly 360 or 324 packed bytes. At 360 B, KL-DP is close to uniform $(64,576)$ at both lengths (intervals include zero; not an equivalence test). It lowers point-estimate KL relative to singular-value energy by about 0.047 at 4K and 0.035 at 8K, with the 8K interval including zero. At 324 B, half of KIVI-2's 648 B middle, DP lowers KL relative to both controls at both lengths; all four nominal intervals exclude zero. The maximum-retained-rank uniform policy at 324 B is $(0,576)$: no exact group-64 uniform pair keeps **both** tiers nonempty (the other exact pair is pure INT4 $(320,0)$). Appendix A reports exact contrasts and the allocation rule. These controls are replay comparisons, not additional live systems runs or reproductions of prior methods.

**Offline cost.** The rank-1024 calibration uses 100,896 tokens per FA layer for centered joint statistics and basis construction. The separate direct-KL sensitivity study replays eight calibration prompts, testing every grid pair in isolation at each of eight FA layers, for each of the two rotation modes. This search, the exact DP solve, and the matched-control replay are excluded from request cost and timed decode. The retained reports do not establish separate wall-clock costs for the original fit or sensitivity pass; the supplement gives separate rerun commands.

### Live: matched fit and stateful decode

The teacher uses BF16 FA and stock GDN; frozen teacher-forced tails contain 29 items at 4K and 27 at 8K. The live paths share the calibration fit, advance their packed caches and recurrent state, and consume the same tail tokens. KL is teacher-to-candidate; the top-1 statistic measures agreement with the teacher. Replay and live are distinct protocols with distinct cohorts and are not pooled.

| Live arm | Packed B/token/FA layer | 4K KL | 8K KL | 4K top-1 | 8K top-1 |
| --- | --- | --- | --- | --- | --- |
| BF16 FA + stock GDN | - | 0.00000 | 0.00000 | 100.00% | 100.00% |
| KIVI-4 + BF16 | 1152 | 0.00843 | 0.03797 | 97.95% | 98.03% |
| KIVI-2 + BF16 | 640 | 0.15945 | 0.20395 | 91.22% | 91.26% |
| KIVI-2 + INT8 | 640 | 0.15782 | 0.21029 | 91.43% | 90.91% |
| Hetero-576 + INT8 | 468 | 0.06441 | 0.13431 | 93.48% | 93.81% |
| Tiered-360 + INT8 | 360 | 0.08410 | 0.17218 | 93.21% | 92.25% |
| Tiered-324 + INT8 | 324 | 0.09995 | 0.20586 | 92.35% | 90.97% |
| Pure-324 + INT8 | 324 | 0.16222 | 0.27744 | 90.03% | 87.79% |

| Candidate minus reference | 4096 | 8192 |
| --- | --- | --- |
| Tiered-360 + INT8 vs KIVI-2 + INT8 | -0.07372 [-0.10583, -0.04550] | -0.03811 [-0.08445, +0.01410] |
| Tiered-324 + INT8 vs KIVI-2 + INT8 | -0.05788 [-0.09095, -0.02863] | -0.00443 [-0.04337, +0.04622] |
| Tiered-324 + INT8 vs Pure-324 + INT8 | -0.06228 [-0.08834, -0.03895] | -0.07158 [-0.09700, -0.04551] |
| KIVI-2 + INT8 vs KIVI-2 + BF16 | -0.00162 [-0.00620, +0.00221] | +0.00634 [-0.00514, +0.02311] |
| Tiered-360 + INT8 vs Hetero-576 + INT8 | +0.01969 [-0.00658, +0.04256] | +0.03788 [+0.00632, +0.08156] |

The byte-matched pure-INT4 control tests the full tiered policy online. The KIVI-2 + INT8 vs KIVI-2 + BF16 contrast changes the recurrent format on the same packed FA baseline, but does not establish long-horizon stability. Appendix B lists all matched live contrasts, including those whose intervals overlap zero.

### Frozen downstream data

The reused `paper3_unseen_v1` scope contains 163 LongBench items across 12 non-empty tasks (at most 15 per task, no context ceiling in this evaluation) and 264 GSM8K items (non-thinking chat, greedy decode, cap 512). The first token comes from native prefill logits. LongBench macro averages task scores with equal task weights; GSM8K strict requires the numeric marker, and flex uses the last numeric string only when the marker is absent. Each arm completes the same cohort. The supplement retains the original prediction strings, reference and stopping ledgers, and the manifest's exclusion receipts. The frozen-split scores are descriptive, not equivalence tests.

| Arm | LongBench macro | GSM8K strict | GSM8K flex |
| --- | --- | --- | --- |
| BF16 FA + stock GDN | 45.42% | 85.98% | 86.74% |
| KIVI-2 + INT8 | 45.05% | 82.20% | 84.09% |
| Hetero-576 + INT8 | 45.33% | 84.47% | 85.98% |
| Tiered-360 + INT8 | 45.02% | 84.47% | 86.74% |
| Tiered-324 + INT8 | 45.09% | 81.82% | 83.71% |

## 3. Resident state and advancing decode

On a single NVIDIA GeForce RTX 5090, the core runs use prompt length 8192, horizon 192, batch sizes 64, 96, 128, 192, 256, and 3 timed repeats. Every successful timed repeat advances the cache through spills at steps 36, 100, 164 in all FA layers. Reported decode throughput is the mean of repeat throughputs including spills. Resident state counts packed FA backing (including reserved page capacity and physical BF16 windows), GDN backing and any shadow bytes, not model weights or CUDA allocator peak. Static method overhead is shown separately. Under the batch-128 accounting reference, compressed GDN uses 3.72× less storage than stock GDN, including convolution history and routing metadata. The dense reference is calculated from geometry, not timed at that batch. The table uses the `tail` run for Tiered-324 and the `main` run for Tiered-360 and KIVI; these comparisons use the same configured protocol but are not paired repeat measurements.

| Batch | Arm | Decode tok/s | Resident GiB | Prefill + horizon, s |
| --- | --- | --- | --- | --- |
| 96 | KIVI-2 + INT8 | 3,260 | 5.35 | 81.54 |
| 96 | Tiered-360 + INT8 | 4,542 | 3.68 | 86.69 |
| 96 | Tiered-324 + INT8 | 4,579 | 3.47 | 87.67 |
| 128 | KIVI-2 + INT8 | 3,550 | 7.13 | 108.86 |
| 128 | Tiered-360 + INT8 | 4,666 | 4.91 | 115.55 |
| 128 | Tiered-324 + INT8 | 4,824 | 4.63 | 117.17 |
| 256 | KIVI-2 + INT8 | 3,807 | 14.27 | 216.23 |
| 256 | Tiered-360 + INT8 | 5,127 | 9.82 | 230.56 |
| 256 | Tiered-324 + INT8 | 5,311 | 9.25 | 233.03 |

![Throughput and resident memory](fig1_throughput_memory.png)

**Figure 1.** Left: advancing decode throughput; error bars are repeat standard deviations, not confidence intervals. Right: resident FA and GDN backing at batch 128. See Appendix C for individual grid cases, static overhead, warmup failures and allocator peaks. Missing high-batch outcomes are not throughput measurements or inferred failures.

### Request component estimates, not service latency

“Prefill + horizon” is a **component-based estimate**: synchronized prefill-and-pack wall time plus summed per-step CUDA-event intervals, averaged across repeats. The benchmark does not time an end-to-end serving request. With `prefill_chunk=1`, batched prefill admits one sequence at a time. A disposable full-horizon warmup/priming repeat precedes timed repeats. **Warmup/priming duration: not recorded. Compilation duration: not recorded.** Neither is folded into the reported timed components; the available warmup memory peaks are retained in the supplement separately from timed peaks.

We compare cumulative component differences through the recorded horizon, showing first and sustained nonpositive differences separately. For extrapolation, $T^*=(P_c-P_b)/(d_b-d_c)$, where $P$ is mean prefill-and-pack milliseconds and $d$ is mean spill-inclusive batch-step milliseconds. This signed intersection is conditional on the same `prefill_chunk=1` admission and approximately constant decode cost beyond the observed range. Negative intersections or intersections where the candidate has the larger slope do not imply a delayed candidate win. At batch 128, the Tiered-360 linear intersection is approximately 968 decode steps; the horizon difference is +6.69 s. The extrapolation is not a serving guarantee. We do not assume the low-batch or prefill-dominated region is Pareto-improved.

![Decode-memory comparison and request crossover](fig2_pareto_crossover.png)

**Figure 2.** Left: the decode-memory plane omits prefill and quality, and is not an end-to-end Pareto frontier. Right: solid lines use observed components at batch 128; dashed lines extrapolate the constant-cost model; the vertical dotted line marks the timing horizon.

## 4. Related work and boundaries

**Native vs converted MLA.** QuantMLA [1] separates the treatment of the content and positional paths; RoLaQ [2] uses offline rotation and calibration for low-bit native latent storage; RAQ-MLA [3] treats the positional and latent roles differently; NVFP4-MLA [4] uses FP4 and selective residual compensation. Their latent spaces come from natively trained MLA models. Here the starting point is a hybrid GQA checkpoint, not native MLA: we convert cross-head content KV post hoc, jointly allocate principal and tail ranks per FA layer at integer byte parity, and integrate packed mixed integer tiers with recurrent-state admission. We do not compare throughput or compression ratios across their hardware and model settings.

**Closest rStation predecessors.** `kv_cache_pareto_frontier_21` [5] introduced post-hoc partial-RoPE cross-head MLA, affine folding and packed INT4 decode for this model. `kv_cache_pareto_frontier_22` [6] added execution improvements and a matched single-precision rank allocation study with advancing decode; we extend it to two precision tiers and to a live full-state runtime. `kv_cache_pareto_frontier_10` [7] attributes costs in sparse low-bit reads and tests glue fusion; our experiments time dense packed middle reads and do not isolate that glue or test their serving implementation. `kv_cache_pareto_frontier_18` [8] studies hybrid reasoning precision and recurrent drift; the present method tests state admission and non-thinking quality, not that reasoning regime.

**Spectral precision and rotation precedents.** SVDq [11, §4] assigns progressively lower precision to weaker directions in an SVD key latent. KV-COBRA [12, §§3–4] co-allocates rank and bit width across attention heads under a global budget, reranks directions by attention-KL importance, and folds a variance-equalizing Hadamard rotation into the projection. It also extends to joint K/V; its per-head allocation and truncation/quantization distortion objective differ from ours. Palu [13, Eq. (7)] folds a Hadamard transform into low-rank factors so cache quantization need not add a runtime rotation. We build on spectral precision tiering and offline folding rather than claim either as new. Our contribution relative to these and [5,6] is the particular two-dimensional direct-KL DP over separate principal/tail ranks in a single post-hoc joint cross-head K/V basis, with exact packed-byte parity, and a packed decoder and admission path that integrate both tiers with INT8 GDN and instrument the full resident state. The matched controls isolate that allocation policy; they do not claim to be implementations of [11]–[13].

**Recurrent compression scope.** Shin [9] studies joint KV and recurrent-state PTQ with error feedback, and *Lost in Rounding* [10] addresses low-precision recurrent updates. Alongside [8], these motivate separate treatment of 8K–16K thinking-mode math traces, where deterministic rounding can accumulate drift and stochastic rounding or error feedback may be needed. Our non-thinking cap-512 results cannot establish that deterministic INT8 GDN is sufficient there. The single local GPU runtime, fixed microbatch admission, one calibration fit, and one frozen pair of downstream splits also limit generalization. The CPU audit verifies the retained data and calculations, not the original GPU timings or inference.

## References

1. Su et al., *QuantMLA: Function-Aligned Dual-Path Quantization for Low-Bit MLA KV Caching*, arXiv:2609.36760v2.
2. Ji et al., *RoLaQ: Joint Rotation and Range Calibration for 2-Bit KV Caches in Multi-Head Latent Attention*, arXiv:2610.20686v1.
3. Chen et al., *RAQ-MLA: Role-Aware Quantization for Multi-Head Latent Attention Caches*, arXiv:2610.33625v1.
4. Ni et al., *NVFP4-MLA: Unified FP4 KV-Cache Storage and Attention Computation for Multi-Head Latent Attention*, arXiv:2611.18972v1.
5. *Zero-Training Native-Partial-RoPE Joint Cross-Head MLA with Folded Packed INT4 Decoding for Qwen3.5-4B*, rStation `kv_cache_pareto_frontier_21`.
6. Packed MLA execution and matched rank allocation study, rStation `kv_cache_pareto_frontier_22`.
7. *Measured cost attribution and glue fusion for sparse low-bit KV decoding on a hybrid model*, rStation `kv_cache_pareto_frontier_10`.
8. *Where Does Precision Go in Hybrid Reasoning?*, rStation `kv_cache_pareto_frontier_18`.
9. Shin, *Joint KV-Cache and Recurrent-State Quantization in Hybrid Linear-Attention LLMs*, arXiv:2611.38968v1.
10. Weng et al., *Lost in Rounding: bf16 Recurrent State Makes Hybrid Reasoning Models Think Longer*, arXiv:2611.12127.
11. Hong et al., *SVDq: 1.25-bit and 410× Key Cache Compression for LLM Attention*, arXiv:2502.15304, §4.
12. Ha, Lee and Jeon, *KV-COBRA: KV Cache Compression via Co-Optimized Bit-Rank Allocation*, arXiv:2609.24298, §§3–4.
13. Chang et al., *Palu: Compressing KV-Cache with Low-Rank Projection*, arXiv:2407.21118v2, Eq. (7).

## Appendix A. Replay arms and exact allocations

| Replay arm | B/token/FA layer | 4K KL | 8K KL | 4K top-1 | 8K top-1 |
| --- | --- | --- | --- | --- | --- |
| pure_int4_dp_360 | 360 | 0.19341 | 0.29128 | 88.13% | 87.40% |
| tiered_unrot_dp_360 | 360 | 0.16020 | 0.20935 | 90.28% | 90.38% |
| tiered_orth_dp_360 | 360 | 0.12802 | 0.20652 | 90.33% | 90.28% |
| pure_int4_orth_dp_360 | 360 | 0.17661 | 0.26096 | 89.01% | 87.70% |
| pure_int4_dp_324 | 324 | 0.23201 | 0.34436 | 86.82% | 86.13% |
| tiered_unrot_dp_324 | 324 | 0.15644 | 0.24245 | 89.60% | 89.84% |
| tiered_orth_dp_324 | 324 | 0.16269 | 0.23830 | 89.36% | 89.36% |
| pure_int4_dp_288 | 288 | 0.34615 | 0.47476 | 83.20% | 81.84% |
| tiered_unrot_dp_288 | 288 | 0.25278 | 0.36443 | 86.62% | 86.13% |
| tiered_orth_dp_288 | 288 | 0.24316 | 0.32229 | 87.74% | 88.09% |
| tiered_orth_dp_324_rope_int3 | 292 | 0.16967 | 0.25184 | 89.06% | 88.82% |
| tiered_orth_dp_324_rope_int2 | 260 | 0.26154 | 0.32309 | 86.77% | 87.65% |
| packed_kivi_k2v2 | 640 | 0.24060 | 0.28416 | 86.67% | 88.04% |

Rank entries below are INT4/INT2 per zero-indexed FA layer. The positional-key controls reuse the Tiered-324 rotated ranks.

| Replay arm | 3 | 7 | 11 | 15 | 19 | 23 | 27 | 31 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| pure_int4_dp_360 | 640/0 | 384/0 | 256/0 | 384/0 | 512/0 | 256/0 | 384/0 | 256/0 |
| tiered_unrot_dp_360 | 640/384 | 384/128 | 128/384 | 128/384 | 128/384 | 128/256 | 128/256 | 128/128 |
| tiered_orth_dp_360 | 384/640 | 512/0 | 128/256 | 128/256 | 128/384 | 128/256 | 256/128 | 128/384 |
| pure_int4_orth_dp_360 | 640/0 | 512/0 | 256/0 | 384/0 | 512/0 | 128/0 | 384/0 | 256/0 |
| pure_int4_dp_324 | 640/0 | 384/0 | 256/0 | 256/0 | 384/0 | 128/0 | 256/0 | 256/0 |
| tiered_unrot_dp_324 | 128/512 | 384/128 | 128/384 | 128/256 | 128/384 | 128/256 | 128/256 | 128/128 |
| tiered_orth_dp_324 | 384/640 | 128/256 | 128/256 | 128/256 | 128/384 | 128/128 | 128/256 | 128/128 |
| pure_int4_dp_288 | 384/0 | 256/0 | 256/0 | 256/0 | 256/0 | 128/0 | 256/0 | 256/0 |
| tiered_unrot_dp_288 | 128/384 | 256/128 | 256/0 | 128/128 | 128/384 | 128/0 | 256/0 | 128/128 |
| tiered_orth_dp_288 | 0/512 | 128/256 | 128/256 | 128/256 | 128/384 | 0/256 | 128/256 | 128/128 |

Additional replay contrasts (nominal, exploratory pairwise intervals; no simultaneous coverage):

| Candidate minus reference | 4096 | 8192 |
| --- | --- | --- |
| Tiering alone (360 vs 360 B) | -0.03321 [-0.05208, -0.01480] | -0.08193 [-0.13580, -0.04125] |
| Rotation alone on INT4 (360 vs 360 B) | -0.01679 [-0.03536, -0.00055] | -0.03033 [-0.05954, -0.00493] |
| Rotation added to tiering (360 vs 360 B) | -0.03217 [-0.05768, -0.01079] | -0.00283 [-0.02863, +0.02477] |
| Tiering + rotation (360 vs 360 B) | -0.06538 [-0.08904, -0.04302] | -0.08476 [-0.12818, -0.04612] |
| Tiering alone (324 vs 324 B) | -0.07557 [-0.10280, -0.05301] | -0.10191 [-0.13463, -0.07030] |
| Rotation added to tiering (324 vs 324 B) | +0.00625 [-0.01580, +0.03100] | -0.00414 [-0.03065, +0.01869] |
| Tiering + rotation (288 vs 288 B) | -0.10299 [-0.13195, -0.07369] | -0.15246 [-0.19084, -0.10742] |
| Rotation added to tiering (288 vs 288 B) | -0.00962 [-0.03567, +0.02511] | -0.04214 [-0.07531, +0.01036] |
| INT3 vs INT4 positional key (292 vs 324 B) | +0.00699 [-0.00810, +0.02518] | +0.01353 [-0.01225, +0.04438] |
| INT2 vs INT4 positional key (260 vs 324 B) | +0.09886 [+0.06469, +0.14002] | +0.08479 [+0.03528, +0.13830] |
| INT3 positional key vs KIVI-2 (292 vs 640 B) | -0.07093 [-0.11431, -0.03674] | -0.03232 [-0.07142, +0.00915] |

**Matched spectral allocation controls.** `dp` reuses the frozen folded direct-KL ranks. `uniform` maximizes retained rank on the exact-byte uniform group-64 lattice without tuning on KL. `sv_energy` runs exact DP on the same 128-rank grid as `dp`, replacing the layer cost by $0.08\sum_{r_4<i\le r_4+r_2}\sigma_i^2+\sum_{i>r_4+r_2}\sigma_i^2$ from the joint calibration spectrum (same normalization in every layer). The following tables list INT4/INT2 ranks, arm means, and DP-minus-control differences for both metrics. The matched-control source uses NumPy PCG64 (seed 0) to draw 5,000 paired item resamples per contrast; nominal 95% percentile intervals have no multiplicity correction. Top-1 differences are fractions, not percentages.

| Bytes | Policy | 3 | 7 | 11 | 15 | 19 | 23 | 27 | 31 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 360 | dp | 384/640 | 512/0 | 128/256 | 128/256 | 128/384 | 128/256 | 256/128 | 128/384 |
| 360 | uniform | 64/576 | 64/576 | 64/576 | 64/576 | 64/576 | 64/576 | 64/576 | 64/576 |
| 360 | sv_energy | 128/384 | 128/384 | 256/256 | 256/256 | 256/384 | 256/256 | 256/128 | 256/256 |
| 324 | dp | 384/640 | 128/256 | 128/256 | 128/256 | 128/384 | 128/128 | 128/256 | 128/128 |
| 324 | uniform | 0/576 | 0/576 | 0/576 | 0/576 | 0/576 | 0/576 | 0/576 | 0/576 |
| 324 | sv_energy | 128/256 | 128/256 | 128/256 | 128/384 | 128/512 | 256/256 | 256/128 | 128/256 |

| Context (K) | Bytes | Policy | Mean KL | Top-1 |
| --- | --- | --- | --- | --- |
| 4 | 360 | dp | 0.12802 | 90.33% |
| 4 | 360 | uniform | 0.12870 | 90.97% |
| 4 | 360 | sv_energy | 0.17456 | 90.82% |
| 4 | 324 | dp | 0.16269 | 89.36% |
| 4 | 324 | uniform | 0.26777 | 85.84% |
| 4 | 324 | sv_energy | 0.21660 | 89.45% |
| 8 | 360 | dp | 0.20652 | 90.28% |
| 8 | 360 | uniform | 0.20989 | 90.67% |
| 8 | 360 | sv_energy | 0.24147 | 91.11% |
| 8 | 324 | dp | 0.23830 | 89.36% |
| 8 | 324 | uniform | 0.34386 | 86.08% |
| 8 | 324 | sv_energy | 0.30115 | 89.01% |

| Context (K) | Bytes | DP minus | Δ KL [95% CI] | Δ top-1 [95% CI] |
| --- | --- | --- | --- | --- |
| 4 | 360 | uniform | -0.00068 [-0.02037, +0.01951] | -0.00635 [-0.01904, +0.00586] |
| 4 | 360 | sv_energy | -0.04653 [-0.08587, -0.01634] | -0.00488 [-0.01318, +0.00342] |
| 4 | 324 | uniform | -0.10509 [-0.15416, -0.06517] | +0.03516 [+0.02295, +0.04834] |
| 4 | 324 | sv_energy | -0.05391 [-0.10082, -0.01467] | -0.00098 [-0.01221, +0.01074] |
| 8 | 360 | uniform | -0.00336 [-0.03349, +0.02835] | -0.00391 [-0.01562, +0.00781] |
| 8 | 360 | sv_energy | -0.03495 [-0.08524, +0.00406] | -0.00830 [-0.02100, +0.00342] |
| 8 | 324 | uniform | -0.10555 [-0.15975, -0.05146] | +0.03271 [+0.01807, +0.04883] |
| 8 | 324 | sv_energy | -0.06285 [-0.13951, -0.00345] | +0.00342 [-0.00879, +0.01562] |

## Appendix B. All live pairwise KL contrasts

Nominal, exploratory pairwise intervals; no simultaneous coverage. Sign is candidate minus reference.

| Candidate minus reference | 4096 | 8192 |
| --- | --- | --- |
| BF16 FA + stock GDN vs KIVI-4 + BF16 | -0.00843 [-0.01583, -0.00376] | -0.03797 [-0.10397, -0.00417] |
| BF16 FA + stock GDN vs KIVI-2 + BF16 | -0.15945 [-0.22106, -0.10673] | -0.20395 [-0.40384, -0.08850] |
| BF16 FA + stock GDN vs KIVI-2 + INT8 | -0.15782 [-0.21866, -0.10564] | -0.21029 [-0.42465, -0.08782] |
| BF16 FA + stock GDN vs Hetero-576 + INT8 | -0.06441 [-0.09136, -0.04215] | -0.13431 [-0.31245, -0.03658] |
| BF16 FA + stock GDN vs Tiered-360 + INT8 | -0.08410 [-0.11928, -0.05431] | -0.17218 [-0.37575, -0.05654] |
| BF16 FA + stock GDN vs Tiered-324 + INT8 | -0.09995 [-0.13808, -0.06674] | -0.20586 [-0.42699, -0.07883] |
| BF16 FA + stock GDN vs Pure-324 + INT8 | -0.16222 [-0.21639, -0.11535] | -0.27744 [-0.50076, -0.14371] |
| KIVI-4 + BF16 vs KIVI-2 + BF16 | -0.15102 [-0.21136, -0.10031] | -0.16598 [-0.30040, -0.08340] |
| KIVI-4 + BF16 vs KIVI-2 + INT8 | -0.14939 [-0.20858, -0.09911] | -0.17232 [-0.32147, -0.08261] |
| KIVI-4 + BF16 vs Hetero-576 + INT8 | -0.05598 [-0.08214, -0.03440] | -0.09633 [-0.20922, -0.03123] |
| KIVI-4 + BF16 vs Tiered-360 + INT8 | -0.07567 [-0.10925, -0.04787] | -0.13421 [-0.27136, -0.05122] |
| KIVI-4 + BF16 vs Tiered-324 + INT8 | -0.09152 [-0.12770, -0.06079] | -0.16789 [-0.32335, -0.07355] |
| KIVI-4 + BF16 vs Pure-324 + INT8 | -0.15379 [-0.20660, -0.10753] | -0.23947 [-0.39045, -0.13917] |
| KIVI-2 + BF16 vs KIVI-2 + INT8 | +0.00162 [-0.00221, +0.00620] | -0.00634 [-0.02311, +0.00514] |
| KIVI-2 + BF16 vs Hetero-576 + INT8 | +0.09503 [+0.05646, +0.13862] | +0.06964 [+0.03786, +0.10489] |
| KIVI-2 + BF16 vs Tiered-360 + INT8 | +0.07534 [+0.04686, +0.10777] | +0.03177 [-0.01796, +0.07267] |
| KIVI-2 + BF16 vs Tiered-324 + INT8 | +0.05950 [+0.02976, +0.09296] | -0.00191 [-0.05323, +0.03945] |
| KIVI-2 + BF16 vs Pure-324 + INT8 | -0.00278 [-0.03044, +0.02691] | -0.07349 [-0.13885, -0.01838] |
| KIVI-2 + INT8 vs Hetero-576 + INT8 | +0.09341 [+0.05470, +0.13731] | +0.07598 [+0.04068, +0.11852] |
| KIVI-2 + INT8 vs Tiered-360 + INT8 | +0.07372 [+0.04550, +0.10583] | +0.03811 [-0.01410, +0.08445] |
| KIVI-2 + INT8 vs Tiered-324 + INT8 | +0.05788 [+0.02863, +0.09095] | +0.00443 [-0.04622, +0.04337] |
| KIVI-2 + INT8 vs Pure-324 + INT8 | -0.00440 [-0.03136, +0.02390] | -0.06715 [-0.13409, -0.01177] |
| Hetero-576 + INT8 vs Tiered-360 + INT8 | -0.01969 [-0.04256, +0.00658] | -0.03788 [-0.08156, -0.00632] |
| Hetero-576 + INT8 vs Tiered-324 + INT8 | -0.03553 [-0.06177, -0.00548] | -0.07155 [-0.12296, -0.03342] |
| Hetero-576 + INT8 vs Pure-324 + INT8 | -0.09781 [-0.13424, -0.06558] | -0.14313 [-0.20707, -0.09235] |
| Tiered-360 + INT8 vs Tiered-324 + INT8 | -0.01584 [-0.02497, -0.00821] | -0.03368 [-0.05705, -0.01384] |
| Tiered-360 + INT8 vs Pure-324 + INT8 | -0.07812 [-0.10494, -0.05279] | -0.10526 [-0.13381, -0.07861] |
| Tiered-324 + INT8 vs Pure-324 + INT8 | -0.06228 [-0.08834, -0.03895] | -0.07158 [-0.09700, -0.04551] |

## Appendix C. Systems grid and request intersections

The `main` and `tail` labels identify source logs, not contrasting spill phases. The separately recorded batch-64 Tiered-324 case from `main` is retained rather than pooled with `tail`. Peaks are CUDA allocated memory, not resident state; `Static GiB` is observed projection/scratch overhead, not a dense shadow. An OOM in repeat zero occurred during warmup. A dash is not a zero measurement.

| Run | Batch | Arm | Status | Repeats | tok/s ± SD | Prefill s | Ordinary ms | Spill ms | FA GiB | GDN GiB | Static GiB | Shadow B | Peak GiB | Failure |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| main | 64 | KIVI-2 + BF16 | ok | 3 | 2,877 ± 13 | 51.65 | 22.24 | 22.55 | 2.73 | 1.57 | 0.018 | 0 | 14.07 | - |
| main | 64 | KIVI-2 + INT8 | ok | 3 | 2,884 ± 0 | 50.69 | 22.19 | 22.56 | 2.73 | 0.83 | 0.018 | 0 | 13.33 | - |
| main | 64 | Hetero-576 + INT8 | ok | 3 | 3,080 ± 13 | 53.78 | 20.70 | 25.83 | 2.05 | 0.83 | 0.031 | 0 | 12.67 | - |
| main | 64 | Tiered-360 + INT8 | ok | 3 | 3,034 ± 56 | 55.43 | 21.01 | 26.96 | 1.62 | 0.83 | 0.027 | 0 | 12.23 | - |
| main | 64 | Tiered-324 + INT8 | ok | 3 | 3,078 ± 17 | 55.43 | 20.70 | 27.03 | 1.48 | 0.83 | 0.024 | 0 | 12.09 | - |
| main | 96 | KIVI-2 + BF16 | ok | 3 | 3,184 ± 0 | 76.25 | 30.14 | 30.68 | 4.10 | 2.36 | 0.027 | 0 | 16.25 | - |
| main | 96 | KIVI-2 + INT8 | ok | 3 | 3,260 ± 0 | 75.89 | 29.44 | 29.98 | 4.10 | 1.25 | 0.027 | 0 | 15.14 | - |
| main | 96 | Hetero-576 + INT8 | ok | 3 | 4,303 ± 0 | 80.44 | 22.27 | 24.83 | 3.08 | 1.25 | 0.031 | 0 | 14.11 | - |
| main | 96 | Tiered-360 + INT8 | ok | 3 | 4,542 ± 19 | 82.63 | 21.09 | 24.39 | 2.44 | 1.25 | 0.027 | 0 | 13.47 | - |
| main | 128 | KIVI-2 + BF16 | ok | 3 | 3,387 ± 0 | 101.70 | 37.78 | 38.51 | 5.47 | 3.14 | 0.036 | 0 | 18.39 | - |
| main | 128 | KIVI-2 + INT8 | ok | 3 | 3,550 ± 0 | 101.94 | 36.04 | 36.78 | 5.47 | 1.66 | 0.036 | 0 | 16.92 | - |
| main | 128 | Hetero-576 + INT8 | ok | 3 | 4,329 ± 2 | 107.45 | 29.51 | 32.89 | 4.10 | 1.66 | 0.031 | 0 | 15.55 | - |
| main | 128 | Tiered-360 + INT8 | ok | 3 | 4,666 ± 0 | 110.28 | 27.38 | 30.92 | 3.25 | 1.66 | 0.027 | 0 | 14.69 | - |
| main | 192 | KIVI-2 + BF16 | ok | 3 | 3,364 ± 0 | 152.65 | 57.06 | 58.17 | 8.20 | 4.71 | 0.054 | 0 | 22.72 | - |
| main | 192 | KIVI-2 + INT8 | ok | 3 | 3,641 ± 0 | 152.29 | 52.71 | 53.82 | 8.20 | 2.50 | 0.054 | 0 | 20.51 | - |
| main | 192 | Hetero-576 + INT8 | ok | 3 | 3,766 ± 1 | 161.65 | 50.89 | 56.53 | 6.16 | 2.50 | 0.031 | 0 | 18.45 | - |
| main | 192 | Tiered-360 + INT8 | ok | 3 | 4,109 ± 0 | 165.22 | 46.64 | 52.27 | 4.87 | 2.50 | 0.027 | 0 | 17.16 | - |
| main | 256 | KIVI-2 + BF16 | ok | 3 | 3,505 ± 1 | 203.46 | 73.01 | 74.49 | 10.94 | 6.28 | 0.073 | 0 | 27.06 | - |
| main | 256 | KIVI-2 + INT8 | ok | 3 | 3,807 ± 1 | 203.32 | 67.21 | 68.69 | 10.94 | 3.33 | 0.073 | 0 | 24.10 | - |
| main | 256 | Hetero-576 + INT8 | ok | 3 | 4,735 ± 1 | 215.43 | 53.94 | 61.87 | 8.21 | 3.33 | 0.031 | 0 | 21.32 | - |
| main | 256 | Tiered-360 + INT8 | ok | 3 | 5,127 ± 0 | 220.97 | 49.81 | 57.58 | 6.49 | 3.33 | 0.027 | 0 | 19.61 | - |
| tail | 64 | Tiered-324 + INT8 | ok | 3 | 3,064 ± 7 | 55.89 | 20.79 | 27.11 | 1.48 | 0.83 | 0.024 | 0 | 12.09 | - |
| tail | 64 | Pure-324 + INT8 | ok | 3 | 3,040 ± 41 | 54.22 | 20.98 | 25.44 | 1.48 | 0.83 | 0.017 | 0 | 12.08 | - |
| tail | 96 | Tiered-324 + INT8 | ok | 3 | 4,579 ± 83 | 83.64 | 20.88 | 26.42 | 2.22 | 1.25 | 0.024 | 0 | 13.25 | - |
| tail | 96 | Pure-324 + INT8 | ok | 3 | 4,613 ± 7 | 81.57 | 20.73 | 25.53 | 2.22 | 1.25 | 0.017 | 0 | 13.24 | - |
| tail | 128 | Tiered-324 + INT8 | ok | 3 | 4,824 ± 0 | 112.08 | 26.48 | 29.91 | 2.96 | 1.66 | 0.024 | 0 | 14.40 | - |
| tail | 128 | Pure-324 + INT8 | ok | 3 | 5,509 ± 2 | 108.59 | 23.19 | 26.03 | 2.96 | 1.66 | 0.017 | 0 | 14.39 | - |
| tail | 192 | Tiered-324 + INT8 | ok | 3 | 4,269 ± 0 | 168.05 | 44.89 | 50.36 | 4.44 | 2.50 | 0.024 | 0 | 16.73 | - |
| tail | 192 | Pure-324 + INT8 | ok | 3 | 5,037 ± 1 | 162.40 | 38.05 | 42.86 | 4.44 | 2.50 | 0.017 | 0 | 16.73 | - |
| tail | 256 | Tiered-324 + INT8 | ok | 3 | 5,311 ± 0 | 223.78 | 48.09 | 55.58 | 5.92 | 3.33 | 0.024 | 0 | 19.03 | - |
| tail | 256 | Pure-324 + INT8 | ok | 3 | 6,206 ± 3 | 216.37 | 41.14 | 47.84 | 5.92 | 3.33 | 0.017 | 0 | 19.02 | - |
| high_batch | 320 | KIVI-2 + BF16 | oom | 0 | - | - | - | - | - | - | - | - | - | prefill_and_pack (repeat 0, 30.11 GiB peak) |
| high_batch | 320 | KIVI-2 + INT8 | ok | 2 | 3,864 ± 3 | 252.52 | 82.79 | 84.68 | 13.67 | 4.16 | 0.091 | 0 | 27.71 | - |
| high_batch | 320 | Hetero-576 + INT8 | ok | 2 | 5,360 ± 0 | 268.43 | 59.54 | 69.89 | 10.26 | 4.16 | 0.031 | 0 | 24.23 | - |
| high_batch | 320 | Tiered-360 + INT8 | ok | 2 | 5,762 ± 0 | 275.46 | 55.38 | 65.06 | 8.12 | 4.16 | 0.027 | 0 | 22.09 | - |
| high_batch | 320 | Tiered-324 + INT8 | ok | 2 | 5,949 ± 3 | 276.06 | 53.64 | 63.07 | 7.40 | 4.16 | 0.024 | 0 | 21.37 | - |
| high_batch | 384 | KIVI-2 + BF16 | oom | 0 | - | - | - | - | - | - | - | - | - | prefill_and_pack (repeat 0, 29.83 GiB peak) |
| high_batch | 384 | KIVI-2 + INT8 | oom | 0 | - | - | - | - | - | - | - | - | - | prefill_and_pack (repeat 0, 30.31 GiB peak) |
| high_batch | 384 | Hetero-576 + INT8 | ok | 2 | 4,802 ± 1 | 321.79 | 79.77 | 92.51 | 12.31 | 4.99 | 0.031 | 0 | 27.11 | - |
| high_batch | 384 | Tiered-360 + INT8 | ok | 2 | 5,205 ± 4 | 329.14 | 73.59 | 85.41 | 9.74 | 4.99 | 0.027 | 0 | 24.54 | - |
| high_batch | 384 | Tiered-324 + INT8 | ok | 2 | 5,389 ± 2 | 330.32 | 71.08 | 82.55 | 8.88 | 4.99 | 0.024 | 0 | 23.68 | - |

Candidate minus KIVI-2 + INT8 component estimates, where a complete baseline exists at the same batch. First and sustained intersections apply only through the recorded horizon. The signed linear intersection uses mean prefill and mean decode-step cost.

| Run | Batch | Arm | Prefill Δ s | Horizon Δ s | First ≤ 0 | Sustained ≤ 0 | Linear T* (steps) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| main | 64 | KIVI-2 + BF16 | +0.95 | +0.96 | - | - | -17223.1 |
| main | 64 | Hetero-576 + INT8 | +3.08 | +2.81 | - | - | 2181.1 |
| main | 64 | Tiered-360 + INT8 | +4.74 | +4.53 | - | - | 4330.0 |
| main | 64 | Tiered-324 + INT8 | +4.73 | +4.46 | - | - | 3380.0 |
| main | 96 | KIVI-2 + BF16 | +0.37 | +0.50 | - | - | -524.8 |
| main | 96 | Hetero-576 + INT8 | +4.56 | +3.19 | - | - | 638.4 |
| main | 96 | Tiered-360 + INT8 | +6.74 | +5.15 | - | - | 811.3 |
| main | 128 | KIVI-2 + BF16 | -0.24 | +0.09 | 0 | - | 137.4 |
| main | 128 | Hetero-576 + INT8 | +5.52 | +4.27 | - | - | 850.4 |
| main | 128 | Tiered-360 + INT8 | +8.34 | +6.69 | - | - | 967.7 |
| main | 192 | KIVI-2 + BF16 | +0.37 | +1.20 | - | - | -84.0 |
| main | 192 | Hetero-576 + INT8 | +9.36 | +9.03 | - | - | 5355.0 |
| main | 192 | Tiered-360 + INT8 | +12.93 | +11.78 | - | - | 2156.2 |
| main | 256 | KIVI-2 + BF16 | +0.14 | +1.25 | - | - | -24.5 |
| main | 256 | Hetero-576 + INT8 | +12.12 | +9.59 | - | - | 919.8 |
| main | 256 | Tiered-360 + INT8 | +17.65 | +14.33 | - | - | 1020.4 |
| tail | 64 | Tiered-324 + INT8 | +5.20 | +4.95 | - | - | 3988.4 |
| tail | 64 | Pure-324 + INT8 | +3.53 | +3.31 | - | - | 3090.8 |
| tail | 96 | Tiered-324 + INT8 | +7.76 | +6.13 | - | - | 915.0 |
| tail | 96 | Pure-324 + INT8 | +5.69 | +4.03 | - | - | 658.6 |
| tail | 128 | Tiered-324 + INT8 | +10.14 | +8.31 | - | - | 1065.4 |
| tail | 128 | Pure-324 + INT8 | +6.66 | +4.19 | - | - | 519.2 |
| tail | 192 | Tiered-324 + INT8 | +15.76 | +14.27 | - | - | 2032.2 |
| tail | 192 | Pure-324 + INT8 | +10.12 | +7.31 | - | - | 692.7 |
| tail | 256 | Tiered-324 + INT8 | +20.46 | +16.81 | - | - | 1074.9 |
| tail | 256 | Pure-324 + INT8 | +13.06 | +8.07 | - | - | 502.4 |
| high_batch | 320 | Hetero-576 + INT8 | +15.91 | +11.47 | - | - | 688.2 |
| high_batch | 320 | Tiered-360 + INT8 | +22.93 | +17.70 | - | - | 840.5 |
| high_batch | 320 | Tiered-324 + INT8 | +23.54 | +17.97 | - | - | 810.9 |

The optional high-batch run configured 2 timed repeats.

The optional high-batch receipt contains the following recorded outcomes. Missing arms are unreported, not failures. Its configured repeat count is reported separately from the core grid.

| Batch | Arm | Status | Completed repeats | Failure |
| --- | --- | --- | --- | --- |
| 320 | KIVI-2 + BF16 | oom | 0 | prefill_and_pack (repeat 0, 30.11 GiB peak) |
| 320 | KIVI-2 + INT8 | ok | 2 | - |
| 320 | Hetero-576 + INT8 | ok | 2 | - |
| 320 | Tiered-360 + INT8 | ok | 2 | - |
| 320 | Tiered-324 + INT8 | ok | 2 | - |
| 384 | KIVI-2 + BF16 | oom | 0 | prefill_and_pack (repeat 0, 29.83 GiB peak) |
| 384 | KIVI-2 + INT8 | oom | 0 | prefill_and_pack (repeat 0, 30.31 GiB peak) |
| 384 | Hetero-576 + INT8 | ok | 2 | - |
| 384 | Tiered-360 + INT8 | ok | 2 | - |
| 384 | Tiered-324 + INT8 | ok | 2 | - |

## Appendix D. Downstream tasks and stopping ledger

Frozen empty LongBench tasks (excluded from macro averaging): narrativeqa, passage_retrieval_en, qmsum, samsum.

| Task | n | BF16 FA + stock GDN | KIVI-2 + INT8 | Hetero-576 + INT8 | Tiered-360 + INT8 | Tiered-324 + INT8 |
| --- | --- | --- | --- | --- | --- | --- |
| 2wikimqa | 15 | 55.33% | 56.67% | 56.67% | 56.67% | 56.67% |
| gov_report | 15 | 31.62% | 30.74% | 30.41% | 30.33% | 29.72% |
| hotpotqa | 15 | 66.86% | 66.86% | 66.86% | 66.86% | 66.86% |
| lcc | 15 | 41.33% | 41.87% | 40.27% | 40.00% | 39.93% |
| multi_news | 15 | 21.87% | 22.53% | 21.25% | 20.72% | 21.00% |
| multifieldqa_en | 7 | 77.73% | 77.97% | 78.05% | 76.35% | 77.57% |
| musique | 6 | 33.33% | 33.33% | 33.33% | 33.33% | 33.33% |
| passage_count | 15 | 13.33% | 13.33% | 13.33% | 13.33% | 13.33% |
| qasper | 15 | 26.60% | 28.16% | 28.07% | 28.44% | 26.47% |
| repobench-p | 15 | 17.07% | 15.87% | 15.73% | 17.53% | 16.13% |
| trec | 15 | 73.33% | 66.67% | 73.33% | 66.67% | 70.00% |
| triviaqa | 15 | 86.67% | 86.67% | 86.67% | 90.00% | 90.00% |

| Arm | LB EOS | LB cap | GSM EOS | GSM cap | GSM marker |
| --- | --- | --- | --- | --- | --- |
| BF16 FA + stock GDN | 114 | 49 | 237 | 27 | 90.53% |
| KIVI-2 + INT8 | 112 | 51 | 229 | 35 | 87.12% |
| Hetero-576 + INT8 | 118 | 45 | 233 | 31 | 88.64% |
| Tiered-360 + INT8 | 117 | 46 | 229 | 35 | 88.26% |
| Tiered-324 + INT8 | 116 | 47 | 225 | 39 | 85.61% |
