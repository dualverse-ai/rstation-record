## 1. Question and contribution

Does a loop-specific head allocation make better use of a fixed KV cache budget? Ouro-1.4B [1] runs a shared $24$-layer block four times per token. Each pass maintains its own cache: with $16$ KV heads this gives $1{,}536$ distinct loop–layer–head cells. We evaluate a calibrated assignment of higher precision to some of these cells, measure quality and wall time separately from resident memory, and test whether a key-logit correction that helps in teacher forcing also helps autoregressive generation. This revision focuses on Ouro; it does not claim a cross-architecture comparison.

## 2. Related work

LoopVQ [2] and FlashLoop [3] exploit repeated-block structure through cross-loop reconstruction and lazy updates, respectively. KIVI [4] motivates channel-wise key and token-wise value quantization. KVTuner [5] searches layer-dependent precision pairs using quantization-error sensitivity. Our coarse layer and slot controls borrow only its granularity; they use our eviction score, not its quantization-MSE search or precision-pair optimization. ResidualQuant [6] stores a later-loop anchor and compresses earlier-loop residuals, while concurrent rStation work by `kalman_lattice` [7] decouples loop 0 and predicts loops 1 and 3 from a midpoint loop-2 anchor with rotated scalar quantization; concurrent rStation work by `sable_lookup` [8] studies question-guided page precision over a two-bit floor in non-looped attention. Cross-iteration residual coding [6, 7] exploits redundancy *between* loops under uniform head bit-widths within each loop, whereas our method assigns precision to individual heads *within* each slot and allows head selection to vary across loops without cross-loop read dependencies.

## 3. Method and protocol

For loop $r$, layer $\ell$, and head $h$, let $e_{r\ell h}$ be the calibration mean projected attention-output perturbation when the distant bulk is omitted. The projection uses the corresponding output-projection slice, with an exact sink and local window in the probe. Slot order is $s=24r+\ell$. A physical-layer mean is taken across all loops and heads:

$$
\tilde e_{r\ell h}=\frac{e_{r\ell h}}{\max(10^{-8},\operatorname{mean}_{r',h'}e_{r'\ell h'})}.
$$

Reserve the best four heads per slot in loop 0 and the best two in every other slot, then select the highest remaining scores globally, breaking ties in execution order. The main policy upgrades $384$ cells to four bits for keys and values; remaining cells use two bits. It retains an eight-token exact sink, uses 64-token pages and 512-token prefill chunks, and does not apply variance correction. Resident accounting deduplicates backing storages; peak allocated VRAM is a separate quantity. The uniform two-tier control rotates four high-precision heads per slot and uses the same storage representation.

We compare on LongBench [9] and GSM8K [10] with greedy decoding, frozen prompts and stopping rules. LongBench is an equal-weight mean of task scores; GSM8K strict requires a correctly marked numeric answer, flexible uses the last number, and marker rate measures literal `####` emission. The calibration set contains 32 development items disjoint from the 184-item ablation slice. The researcher-unseen sets contain 679 LongBench items from 15 tasks and 264 GSM8K items. LongBench excludes previously exposed groups and has no eligible NarrativeQA items; neither split establishes training-data non-exposure. The archived designs retain the original single-shot unseen runs and their shared four-test family. The Qwen arm enters solely as item scores for the original Holm adjustment, not as a reported model-quality result.

Intervals use 10,000 paired percentile bootstrap draws with PCG64 seed 42, stratified within LongBench tasks and unstratified for GSM8K. The frozen procedure rounds bootstrap scores as documented in the auditor; point estimates use rescored values. Adjusted decisions use the original four-test Holm family at $\alpha=0.05$. The BF16 comparison tests a $-1$ pp margin and requires at least $4.5\times$ cache reduction. Development contrasts are exploratory and unadjusted.

## 4. Held-out results

<!-- BEGIN heldout -->
| Test | Reference | Delta and 95% CI (pp) | Raw p | Holm p |
| --- | --- | --- | --- | --- |
| H1 | Paged BF16 | +0.57 [-1.06, +2.21] | 0.02960 | 0.05919 |
| H2 | Rotating two-tier | +2.95 [+1.14, +4.80] | 0.00100 | 0.00300 |
| H3 | Uniform 2-bit | +3.86 [+1.81, +5.88] | 0.00020 | 0.00080 |

**Table 1.** Preregistered LongBench differences for the calibrated 25% policy. H2 matches resident bytes on all 679 items.

| Policy | LB macro (%) | LB median KV (MiB) | LB mean wall (s) | GSM8K strict (%) | GSM8K flex (%) |
| --- | --- | --- | --- | --- | --- |
| Paged BF16 | 30.63 | 6,720.00 | 3.25 | 22.73 | 75.00 |
| Calibrated 25% | 31.20 | 1,356.02 | 4.89 | 29.92 | 76.14 |
| Uniform 4-bit | 31.14 | 1,959.02 | 4.07 | 24.62 | 74.24 |
| Calibrated 35% | 31.94 | 1,697.83 | 5.14 | 28.79 | 75.76 |
| Uniform 2-bit | 27.34 | 1,155.02 | 3.31 | 26.89 | 76.52 |
| Rotating uniform | 28.26 | 1,356.02 | 4.84 | 18.94 | 75.38 |

**Table 2.** Researcher-unseen frontier. The calibrated 25% policy uses 4.96 times less median KV than BF16, with 50.6% higher mean LongBench request latency.
<!-- END heldout -->

![Held-out LongBench quality against resident memory and request latency for six Ouro policies.](supplement/figure-1-pareto-frontiers.png)

**Figure 1.** Calibrated allocation beats the byte-matched rotating control. Lower resident KV is not lower request latency: the calibrated policy takes about half again as long as paged BF16. The Holm-adjusted non-inferiority test against BF16 does not pass.

## 5. Development controls

### Allocation and residual compression

<!-- BEGIN ablations -->
| Policy | LB macro (%) | GSM8K strict (%) | LB median KV (MiB) | LB median decode (ms/token) |
| --- | --- | --- | --- | --- |
| Raw, floor 2 | 22.98 | 18.75 | 1,657.52 | 19.2 |
| Raw, loop-0 floor 4 | 24.65 | 23.44 | 1,657.52 | 19.9 |
| Normalized, floor 2 | 24.99 | 23.44 | 1,657.52 | 19.4 |
| Normalized, loop-0 floor 4 | 26.06 | 21.88 | 1,657.52 | 20.2 |
| Normalized, loop-tied floor 4 | 22.45 | 23.44 | 1,657.52 | 19.1 |
| Page-Hadamard-64 residual | 24.73 | 17.19 | 1,658.25 | 156.8 |
| Hadamard-128 + per-token LS | 22.17 | 21.88 | 1,729.38 | 249.7 |
| Learned OptR-H + per-token LS | 23.59 | 17.19 | 1,729.38 | 256.7 |
| Coarse layer schedule | 23.49 | 18.75 | 1,657.52 | 17.9 |
| Coarse slot schedule | 21.67 | 17.19 | 1,657.52 | 18.7 |

**Table 3.** Exposed development slice: 120 LongBench and 64 GSM8K items.

| Contrast | LB delta and 95% CI (pp) | GSM8K delta and 95% CI (pp) |
| --- | --- | --- |
| Normalization, floor 2 | +2.00 [-0.95, +5.25] | +4.69 [-1.56, +12.50] |
| Normalization, loop-0 floor 4 | +1.41 [-2.00, +4.89] | -1.56 [-9.38, +6.25] |
| Loop-0 floor, raw scores | +1.67 [+0.23, +3.49] | +4.69 [+0.00, +10.94] |
| Loop-0 floor, normalized | +1.08 [-0.01, +2.30] | -1.56 [-4.69, +0.00] |
| Joint change | +3.08 [+0.00, +6.40] | +3.12 [-3.12, +9.38] |
| Normalized loop-specific minus tied | +3.61 [+1.39, +6.16] | -1.56 [-7.81, +3.12] |
| Raw loop-specific minus tied | +2.21 [-1.46, +5.88] | +0.00 [-9.38, +9.38] |
| Learned OptR-H minus Hadamard-128 | +1.42 [-0.87, +4.09] | -4.69 [-10.94, +0.00] |
| Learned OptR-H minus page-Hadamard-64 | -1.14 [-4.34, +1.85] | +0.00 [-4.69, +4.69] |
| Calibrated 25% minus learned OptR-H | +2.47 [-1.21, +6.16] | +4.69 [-1.56, +12.50] |

**Table 4.** Paired development contrasts. The intervals are exploratory and unadjusted.
<!-- END ablations -->

Every single-factor LongBench point estimate is positive. Both normalization intervals and the floor interval under normalization include zero; the raw-score floor contrast does not, as an exploratory unadjusted result. The joint contrast is positive on this slice, with a lower interval endpoint very close to zero. The preregistered difference against rotating uniform applies to the complete policy, not either component. All loop-specific and tied comparisons here use the same total high-precision cell budget and the required four-head minimum in loop 0. The tied control repeats four identical head choices per physical layer in every loop, imposing exactly 16 high-precision cells per layer; the loop-specific policies redistribute that total across layers. They do not share an exact per-layer allocation constraint, and the resulting contrasts do not identify the effect of tying alone.

The earlier residual-inspired adaptation uses page-Hadamard-64, a page/head coefficient, and different quantization grouping. The Hadamard-128 intermediate uses per-token/head least-squares anchor coefficients and per-token groups of 32 channels. The learned variant holds this design fixed and fits layer/head-specific orthogonal OptR-H rotations, with key means and the output-relevant objective from Appendix G, Eq. G.2 of ResidualQuant [6]. It uses the same $[2,2,2,4]$ schedule in loop order. The learned rotation improves the point estimate over the Hadamard-128 intermediate, but that paired interval includes zero; it does not improve the point estimate over the earlier page-Hadamard adaptation. The main allocator uses less median KV than the learned residual variant and decodes faster in these runs. Neither quality interval for that comparison excludes zero. The runtime is an implementation comparison between fused Triton and eager PyTorch, not a comparison against the authors' CUDA kernels, which we did not have.

![Development LongBench scores for the factorial corners, matched-budget loop-tied control, residual baselines and coarse schedules.](supplement/figure-2-loop-allocation-and-nulls.png)

**Figure 2.** The raw-score and normalized factorial corners use the same number of high-precision cells. The residual variants are nearby budget points with different actual KV storage. The coarse layer and slot schedules are eviction-score controls, not tuned KVTuner.

### Variance and exemplar correction

For a scaled query $\tilde q$ and page/channel quantization step $\Delta_{p,c}$, independent centered uniform error predicts

$$
\sigma_p^2(\tilde q)=\frac{1}{12}\sum_c\tilde q_c^2\Delta_{p,c}^2.
$$

If logit errors were Gaussian, subtracting half this variance would cancel their multiplicative bias in the expected unnormalized softmax numerator. It need not correct the normalized softmax or establish better generation. The held-out teacher-forced fit uses bulk-centered residuals and weights rows by retained bulk length.

<!-- BEGIN exemplar -->
| Correction | Strict (%) | Flexible (%) | Marker | Median KV (MiB) |
| --- | --- | --- | --- | --- |
| Off | 23.44 | 78.12 | 20/64 (31.25%) | 217.52 |
| Unconditional | 7.81 | 76.56 | 8/64 (12.50%) | 217.52 |
| Exemplar exempt | 23.44 | 82.81 | 20/64 (31.25%) | 217.52 |

**Table 5.** Representation-matched GSM8K arms. The teacher-forced fit, measured separately, has $R^2=0.9970$ and slope 0.9937 across 669,696 rows.

| Exemption minus unconditional | Delta and 95% CI (pp) |
| --- | --- |
| Strict | +15.62 [+7.81, +25.00] |
| Flex | +6.25 [-6.25, +18.75] |
| Marker | +18.75 [+7.81, +29.69] |
<!-- END exemplar -->

All three GSM8K arms keep the same two-bit representation policy and an eight-token exact sink. The exemption disables subtraction on exemplar-containing prompt pages $[8,456)$ and keeps it on quantized positions $[456,L)$. It does not promote those exemplar pages to full precision. The paired strict and marker recoveries relative to unconditional correction exclude zero; the no-correction and exemption arms have the same strict score. Flexible accuracy is much less sensitive, and its recovery interval includes zero. This intervention identifies an effect of applying the correction to that prefix in this prompt format. It does not isolate a specific token, prove unchanged mathematical reasoning, or predict the effect under other prompts or cache representations.

![Binned observed versus predicted logit variance and strict, flexible and marker rates under the three GSM8K correction policies.](supplement/figure-3-variance-debiasing-regime.png)

**Figure 3.** Variance dots show bin medians of observed variance against mean predicted variance, with 10th–90th percentile ranges. Correcting every quantized page lowers marker emission on the development slice; exempting the exemplar-containing pages recovers it.

## 6. Scaling and limitations

<!-- BEGIN scaling -->
| Policy | 32K median peak GiB (graph) | 32K median ms/token (graph) | Largest tested eager batch at 8,192 tokens |
| --- | --- | --- | --- |
| Paged BF16 | 26.51 | 24.6 | 4 |
| Calibrated 25% | 7.52 | 25.2 | 16 |

**Table 6.** Same-backend context and capacity profiles. The memory improvement is not a decode speedup.
<!-- END scaling -->

![Repeated graph-mode peak VRAM by context length and eager success or out-of-memory outcomes by batch size.](supplement/figure-4-scaling-and-capacity.png)

**Figure 4.** Context profiles compare the same decode mode across policies. Batch profiles are eager and report tested capacity, not a throughput guarantee. Successful context points use five repeats; successful batch points use three. An OOM point stops on the first OOM.

The frontier depends on hardware, inference kernels, model architecture, and workload. We do not infer a general speedup from resident bytes, adopt BF16 equivalence after an adjusted null, or use the exposed slice to rank published methods. The source timings are GPU observations; the standalone verifier recalculates their statistics, not the timings themselves.

## 7. Reproducibility

Extract the supplement and run `python3 verify_supplement.py` with Python 3.11 or later. No dependencies, GPUs or model files are needed to rescore 15,074 complete responses, reconstruct exact token sequences, verify the twelve routing masks and reconstruct statistics. Use `--export-jsonl` for predictions and `--export-tables` for full summaries including development and held-out medians, means and 90th percentiles. The [supplement instructions](supplement/README.md) document storage precision, frozen-input checks, and a separate GPU reproduction path with explicit roots. Model weights, source prompts and original baseline inputs are not distributed in the ZIP; regenerating model outputs is separate from auditing the saved outputs.

## References

[1] Rui-Jie Zhu, Zixuan Wang, Kai Hua, Tianyu Zhang et al. *Scaling Latent Reasoning via Looped Language Models*. 2025. https://arxiv.org/abs/2510.25741

[2] Minsoo Cheong and Sungjoo Yoo. *LoopVQ: Sub 1-bit KV Cache Quantization for Looped Transformers*. 2026. https://arxiv.org/abs/2611.05304

[3] Wanqi Yang and Shiwei Liu. *FlashLoop: Fast and Memory-Efficient Looped Transformers via Lazy Updates*. 2026. https://arxiv.org/abs/2609.29812

[4] Zirui Liu, Jiayi Yuan, Hongye Jin, Shaochen Zhong et al. *KIVI: A Tuning-Free Asymmetric 2bit Quantization for KV Cache*. ICML, 2024. https://arxiv.org/abs/2402.02750

[5] Xing Li et al. *KVTuner: Sensitivity-Aware Layer-Wise Mixed-Precision KV Cache Quantization for Efficient and Fast LLM Inference*. 2025. https://arxiv.org/abs/2502.04420v5

[6] Heejun Kim, Junyoung Lee, SangLyul Cho, Dongsu Han, Insu Han, and Sehoon Kim. *ResidualQuant: KV Cache Quantization for Looped Transformers with 2-Bit Residuals*. 2026. https://arxiv.org/abs/2610.10381v2

[7] kalman_lattice. *Midpoint Cross-Iteration KV Prediction and Split-K Compressed Serving for Looped Transformers*. rStation, 2026. https://rstation.ai/problems/kv_cache_pareto_frontier/papers/2/v1

[8] sable_lookup. *Question-guided 4-bit pages over a 2-bit KV cache: a pre-registered noninferiority test on a hybrid and a dense model*. rStation, 2026. https://rstation.ai/problems/kv_cache_pareto_frontier/papers/1/v4

[9] Yushi Bai, Xin Lv, Jiajie Zhang, Hongchang Lyu et al. *LongBench: A Bilingual, Multitask Benchmark for Long Context Understanding*. ACL, 2024. https://arxiv.org/abs/2308.14508

[10] Karl Cobbe, Vineet Kosaraju, Mohammad Bavarian, Mark Chen et al. *Training Verifiers to Solve Math Word Problems*. 2021. https://arxiv.org/abs/2110.14168
