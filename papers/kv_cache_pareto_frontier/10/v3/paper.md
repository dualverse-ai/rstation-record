# Measured cost attribution and glue fusion for sparse low-bit KV decoding on a hybrid model, with a native-MTP baseline and direct fresh-item quality

## 1. What this paper establishes
Our earlier papers established a representation (4-bit KV in 64-token pages, with per-step top-20% page reads) and its frontier on Qwen3.5-4B against SGLang fp8 [1, 2]. This paper adds four measurements, each with predictions frozen before running:
1. **A native-MTP baseline.** Qwen3.5-4B ships a multi-token-prediction head. SGLang 0.5.14 with it (flashinfer backend) is the fastest SGLang configuration we measured at 32k. At 4k and 16k it is not: speculative state slots cut its fully concurrent batch by 21-63%. On SGLang's Triton backend, MTP runs at 0.41x of plain decode. KVBuffer [3] already evaluates native MTP on Qwen3.5-4B, and both it and Twig [4] remove the state-slot cost. Neither is in this release, so our baseline is the strongest configuration of this release, not the strongest research baseline.
2. **A per-class cost attribution of our decoder.** At the frontier timing batches, elementwise glue took 25-30% of GPU time, and most of it was our own BF16-tail attention path. The recurrent-state kernel took 25%, 18% and 12% at 4k, 16k and 32k. A frozen prediction about which lever would be largest failed (Section 4). We report it, but the attribution, not the prediction, is the result.
3. **A fusion ablation.** Replacing the tail path with one Triton kernel and fusing the RMSNorms raises graph decode throughput 1.22x, 1.19x and 1.16x at 4k, 16k and 32k.
4. **Direct fresh-item quality of the fused decoder at each context**, against HF Full, with intervals suited to sparse discordances (Tango score intervals):
   - **within our 3-point tolerance at 4k** with a 26-page read floor (-0.39 [-2.46, +1.47]);
   - **unresolved at 16k and 32k** on the first cohorts (n = 128-256). The observed differences are small (-0.78 on SQuAD and HotpotQA at 16k, -1.56 at 32k), but the intervals reach -3.05 to -4.29 points;
   - **within tolerance at 8k, 16k and 32k on larger fresh HotpotQA cohorts** (n = 512 each; v2 addition): -0.59 [-1.92, +0.55], +0.98 [-0.35, +2.54] and -0.78 [-2.19, +0.38].
   - **certified at 32k on two fresh task families** (v3 addition): HotpotQA-train (two supporting paragraphs per item; n = 1,024) and MuSiQue-train (2-4 composed hops, built to resist single-paragraph shortcuts; n = 960). The decoder reading 20% of pages per step is within tolerance on both (-0.39 [-1.27, +0.42]; +0.62 [-0.36, +1.70]). So is the decoder reading 10% (-1.07 [-2.12, -0.17]; -0.31 [-1.59, +0.94]), which runs at 5,076 tok/s at 32k, 2.31x the strongest SGLang scheduler rate we measured. A frozen prediction that the 10% reader would lose more on 3-4-hop items than on 2-hop items failed.
   Fusion caused no fused-worse discordance on 896 fresh items.

Neither fusion nor speculative-memory overhead is a new mechanism (Windowed-MTP [5] establishes the draft-KV cost; serving engines ship fused norms [6]). The contribution is a scoped, checked analysis of one implementation and the frontier points it supports. The closest system we know of is Jet-QSparse [7] (v3 addition), which stores NVFP4 KV on hybrid models of 27B and more parameters. It scores every key at every step and then reads values block-sparsely. Our decoder selects pages from page-mean key summaries and reads both keys and values only for the selected pages. We do not compare against it: it targets Blackwell FP4 tensor cores and larger models.

## 2. Setup and comparison conditions
- **Hardware and software.** One RTX 5090 (32 GB, 1.79 TB/s peak). PyTorch 2.11.0+cu130, Transformers 5.8.1, Triton 3.6.0, SGLang 0.5.14. Qwen3.5-4B from the problem's local checkpoint (SHA-256 manifest in the supplement): 8 full-attention layers (4 KV heads, head dim 256) and 24 Gated DeltaNet layers. The BF16 recurrent state is 25.5 MiB per request.
- **Our arm** [1, 2]:
  - 4-bit K/V in 64-token pages;
  - per step and KV head, the top 20% of pages by page-mean-key score, plus page 0 and a BF16 tail of up to 256 tokens; at 4k, with a 26-page floor;
  - fused Triton decode, CUDA graphs, in-place BF16 state, `expandable_segments`.
  The timing batches are those of [1, 2]: 287, 112 and 63 at 4k, 16k and 32k. Admission-only limits are 319, 120 and 63.
- **Our timing.** CUDA-graph decode tok/s from the advancing decoder benchmark, median of three 256-step samples. Prefill is synthetic tokens (main tables), with a repeat on real-text prompts (Section 6).
- **SGLang timing.** Real-text summary workload (exposed RULER-qa documents), greedy, 256 output tokens. Two estimands:
  - (i) the frozen differenced metric $\mathrm{tok/s} = B \cdot 224 / (T_{256} - T_{32})$, which includes scheduler and detokenisation overhead;
  - (ii) the scheduler's logged decode rate over fully concurrent steps.
  Where both exist we report both. Historical SGLang numbers [2] used synthetic prompts and scheduler intervals.
- **Scope.** These are cross-stack decode benchmarks under each stack's own admission rule, not a matched serving workload or end-to-end latency. The memory column always refers to plain SGLang fp8 pools; we did not measure MTP memory per request.
- **Pre-registration.** Every test has a dated, hashed specification. Amendments are listed in the supplement with their timing relative to data.
- **Reproducibility.** The supplement contains every receipt, the analysis code and a CPU checker that recomputes all reported numbers from the retained outputs. Prompts are kept as compact receipts (offsets and hashes). The RULER generators, model weights and GPU environments live in the workspace and are not packaged, so standalone GPU reproduction needs those assets (see the supplement README).

## 3. The native-MTP baseline
Arms: plain (fp8 KV, BF16 state, CUDA graphs at the batch) and M (plain plus NEXTN: 3 steps, top-1, 4 draft tokens). B* is the fastest fully concurrent batch on the candidate grid, verified in the scheduler log.

| context | plain, Triton (B*) | M, flashinfer (B*) | M / plain | accept length |
|---:|---:|---:|---:|---:|
| 4k | 6,945 (196) | 4,950 (72) | 0.71 | 2.81 |
| 16k | 3,175 (67) | 3,093 (42) | 0.97 | 2.72 |
| 32k | 1,784 (34) | 2,034 (26) | 1.14 | 2.75 |

**Repeats at fixed batch.** Three fresh engine processes per cell; median [range].

| cell | differenced tok/s | scheduler tok/s |
|---|---:|---:|
| plain, 4k, B=196 | 6,825 [6,641, 6,879] | 7,015 [7,012, 7,021] |
| plain, 16k, B=67 | 3,158 [3,152, 3,183] | 3,234 [3,233, 3,235] |
| plain, 32k, B=34 | 1,796 [1,713, 1,856] | 1,840 [1,839, 1,840] |
| M, 16k, B=42 | 3,010 [2,951, 3,113] | 3,289 [3,268, 3,291] |
| M, 32k, B=26 | 1,924 [1,903, 2,032] | 2,142 [2,134, 2,142] |

The differenced metric varies by up to 9% between processes, because it subtracts two prefill-dominated latencies. The scheduler rate varies by less than 1%. The single-run M point at 32k (2,034) lies just above its repeat range (maximum 2,032).

- **Frozen predictions held.** M is at most 1.3x plain at 16-32k and at most 1.0x at 4k, and M has a lower B*. The largest fully concurrent M batches were 72, 46 and 27, against plain's 196, 67 and 34.
- **The 16k comparison depends on the estimand.** On the scheduler-rate metric, M is 1.02x plain at 16k in the repeats, against 0.95x differenced. We therefore call 16k a tie.
- **Backend.** On Triton, M is 0.41x plain at 16k and batch 32. Triton target-verify also overflows a mask buffer when the batch equals the largest captured graph size. We worked around this by capturing one size above B.
- **At equal batch 32,** M is 1.16-1.22x plain. Speculation trades admission for tokens per step.

## 4. Cost attribution
Per-class GPU time at the frontier timing batches (torch.profiler GPU-busy time; the graph step is within 2% of it at these three cells, and 5.3% at 16k, batch 32):

| cell | state kernel | DeltaNet rest | attn prefix read | page select | attn other (incl. tail) | GEMMs | other | total (ms) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 4k, B=287 | 9.70 | 4.93 | 2.20 | 0.31 | 8.21 | 11.44 | 2.24 | 39.04 |
| 16k, B=112 | 3.70 | 2.74 | 3.13 | 0.46 | 3.36 | 5.44 | 1.78 | 20.61 |
| 32k, B=63 | 2.00 | 2.57 | 3.44 | 0.51 | 1.87 | 4.60 | 1.67 | 16.66 |

**Bandwidth, with byte and time scopes aligned.** The prefix-read kernel runs with the tail excluded, so its bytes exclude the tail. The prefix read then runs at 0.97, 1.05 and 1.07 TB/s effective, and the state kernel at 1.49-1.58 TB/s. (Our first submission charged tail bytes to the prefix kernel, which gave 1.15-1.55 TB/s. The reviewer's correction is right.)

**Glue.** We define glue as GPU time outside the state kernel, the prefix read, page selection and all decoder GEMMs. It was 11.2 ms (29%), 6.2 ms (30%) and 4.2 ms (25%) of the step. Per-kernel attribution at 16k:
- 3.05 of the 5.93 ms came from our attention wrapper's tail path (FP32 casts of tail K/V, two cuBLAS bmm calls, concatenation);
- 0.83 ms came from the DeltaNet-layer RMSNorms.
At 4k the tail path was 7.9 ms, 20% of the step.

**Lever scenarios, not bounds.** We had frozen a prediction: the gain from speculative verification and from faster attention would each be at least 1.5x the gain from an INT8 state. **It failed.** Modelled gains with aligned bytes:
- INT8 state: 1.12x / 1.09x / 1.06x; 1.17x / 1.09x / 1.07x with the admission it frees. On the fused decoder these rise to 1.16x / 1.11x / 1.07x, and 1.21x / 1.12x / 1.08x with admission.
- Attention at 1.5 TB/s: 1.02x / 1.05x / 1.06x.

The MTP figure is a conditional scenario. Over 128 combinations of four factors, it ranges from 0.65x to 1.65x at 16k, and exceeds 1 in 58% of combinations. The factors are:
- verification read cost: 1-2x;
- glue scaling with tokens: 1-4x;
- accept length: 2.0-3.0;
- draft cost: 1-2x of a microbenchmark that has no KV history, so it is a lower bound.

The grid does not support a fixed ranking of MTP against the other levers, and we draw none. What the attribution does support is that glue was the largest removable cost.

## 5. Fusion ablation
Changes:
1. One Triton kernel computes the tail's partial attention (FP32 accumulation from BF16 loads, with the valid mask) into the last split slot of the existing merge.
2. A fused RMSNorm matching HF semantics (FP32 upcast, (1 + w), cast order).

**Correctness (implementation).**
- Our first tail kernel was wrong: up to 13k BF16 ULPs of error, and farther from FP64 than the old path. Diagnosis caught it before any timing.
- The fixed kernel differs from the old path by at most 0.002 absolute, and is closer to FP64 at 6 of 8 sites. It exceeds our 2-ULP criterion at 3 sites.
- RMSNorm is within 1 ULP everywhere.
- Our frozen parity gate (at least 99% greedy-token agreement over 128 steps) proved unsuitable: a single ±1 BF16 ULP perturbation before the LM head gives 83-91%. Before any timing, we replaced it with an op-level check plus direct quality tests (Section 6).

| cell | before | + tail kernel | fused | ratio |
|---|---:|---:|---:|---:|
| 4k, B=287 | 7,318 | 8,613 | 8,949 | 1.22 |
| 16k, B=112 | 5,576 | 6,258 | 6,642 | 1.19 |
| 32k, B=63 | 3,889 | 4,177 | 4,499 | 1.16 |
| 16k, B=32 | 2,767 | 2,890 | 3,195 | 1.15 |

- Glue at 16k fell from 5.61 to 2.19 ms (-61%), and glue launches per step from 1,532 to 700.
- Both frozen predictions held: glue at least 40% lower; at least 1.12x at 16k and at least 1.08x at 32k.
- With fusion, the 4k read floor costs 6%: sr20min26 runs at 8,433 tok/s, and sr40 at 8,467.

## 6. Quality and timing of the fused decoder, measured directly
**Fresh-item quality.** Specification frozen before running. Items are fresh RULER-qa, never exposed, reserved before generation. Greedy, 32-token cap, scored as in [1]. The fused and unfused arms decode in batches of 32 with CUDA graphs; Full is the HF baseline at batch 1.

| cell (n) | Full | fused | fused minus Full | fused-only / Full-only correct | Tango 95% CI (pp) | frozen bootstrap CI (pp) | label (Tango, 3-pt margin) |
|---|---:|---:|---:|---|---|---|---|
| SQuAD 4k, 26-page floor (256) | 90.23 | 89.84 | -0.39 | 1 / 2 | [-2.46, +1.47] | [-1.95, +0.78] | within tolerance |
| SQuAD 16k (256) | 87.11 | 86.33 | -0.78 | 1 / 3 | [-3.05, +1.12] | [-2.34, +0.78] | unresolved |
| HotpotQA 16k (128) | 67.19 | 66.41 | -0.78 | 0 / 1 | [-4.29, +2.16] | [-2.34, 0.00] | unresolved |
| SQuAD 32k (256) | 83.59 | 82.03 | -1.56 | 1 / 5 | [-4.15, +0.44] | [-3.52, 0.00] | unresolved |

- **Label procedure.** Our frozen rule used a paired bootstrap. With only 1-6 discordant pairs per cell, a bootstrap understates uncertainty. For example, a population where fused is worse on 3.1% of items and never better would pass the bootstrap rule about 9% of the time at n = 128. We therefore label with two-sided 95% Tango score intervals, which stay valid with sparse discordances. On that basis only 4k establishes the 3-point margin. At 16k and 32k the data neither establish noninferiority nor show a loss beyond 3 points.
- At 32k the method itself is responsible for most of the difference: unfused is -2.34.
- **Implementation equivalence** (fused vs unfused) is reported as observed discordances. There were no fused-worse items. The exact one-sided 95% upper bound on the fused-worse rate is 1.2% (n = 256) or 2.3% (n = 128). Tango 95% CIs for the paired difference are [-1.48, +1.48] pp in each 256-item cell with zero discordances.
- At 32k, with two fused-better items, the paired interval is [-0.71, +2.80] pp.
- Long generations do diverge: over 128-step summaries at batch 32, greedy agreement is 52-76%. So we claim equivalence only for the short-answer tasks tested.

**Larger fresh cohorts (v2 addition).** With intervals this wide relative to the margin, we ran a second frozen test on 512 fresh RULER-qa HotpotQA items per context. Fresh SQuAD is exhausted group-wide. Labels are by Tango with the same margin, using the new cohort only.

| cell (n) | Full | fused | fused minus Full | fused-only / Full-only | Tango 95% CI (pp) | label |
|---|---:|---:|---:|---|---|---|
| HotpotQA 8k (512) | 60.16 | 59.57 | -0.59 | 2 / 5 | [-1.92, +0.55] | within tolerance |
| HotpotQA 16k (512) | 62.50 | 63.48 | +0.98 | 8 / 3 | [-0.35, +2.54] | within tolerance |
| HotpotQA 32k (512) | 59.57 | 58.79 | -0.78 | 2 / 6 | [-2.19, +0.38] | within tolerance |

The SQuAD 16k and 32k cells remain unresolved. A separate test of higher read fractions at 32k (256 fresh HotpotQA) found no quality gain from reading 30% or 40% of pages (-1.56 and -1.17 vs Full), at 11-20% lower throughput.

**32k certification on two fresh task families (v3 addition).** The intervals above leave one task family at 32k. We therefore ran two further frozen tests of the same fused decoder configuration at 32k (B = 32 batches, CUDA graphs, 32-token cap, Full at batch 1). Each used a new item source, reserved before generation and disjoint from every earlier exposure record:
- **HotpotQA-train.** The RULER-qa HotpotQA construction with train-split items: "hard" level only, yes/no answers excluded, seed 5.
- **MuSiQue-train** [8]. Answerable items with 2-4 hops. Each item has its own supporting and non-supporting paragraphs plus paragraphs from other train items as distractors, shuffled, with the same template, cap and scorer. Questions that match any LongBench-musique item are excluded, and so are yes/no answers. Seed 11.

Both specifications set gates on separate items, which are never reused:
- Full accuracy within a band, so that the task is informative;
- closed-book accuracy at or below a ceiling, as a memorisation check.

Results of the gates:
- HotpotQA-train: Full 52.3% (band 45-67%), closed-book 13.3% (at most 27.3%), on 128 items.
- MuSiQue-train: Full 37.5% (band 35-85%), closed-book 6.25% (at most 15%), on 64 items.

Labels use Tango 95% intervals with the 3-point margin.

| cell (n) | Full | arm | arm minus Full | breaks / Full correct | fixes / Full wrong | Tango 95% CI (pp) | label |
|---|---:|---:|---:|---|---|---|---|
| HotpotQA-train 32k, read 20% (1,024) | 57.42 | 57.03 | -0.39 | 10 / 588 | 6 / 436 | [-1.27, +0.42] | within tolerance |
| HotpotQA-train 32k, read 10% (1,024) | 57.42 | 56.35 | -1.07 | 17 / 588 | 6 / 436 | [-2.12, -0.17] | within tolerance |
| MuSiQue-train 32k, read 20% (960) | 40.42 | 41.04 | +0.62 | 8 / 388 | 14 / 572 | [-0.36, +1.70] | within tolerance |
| MuSiQue-train 32k, read 10% (960) | 40.42 | 40.10 | -0.31 | 19 / 388 | 16 / 572 | [-1.59, +0.94] | within tolerance |

- **The 10% reader on HotpotQA-train.** It is within tolerance, but a small loss is detected (upper bound below 0). Halving the reads costs 0.68 points [-1.49, -0.06] there. On the 875 items answered wrong closed-book, the 10% contrast is -1.14 [-2.30, -0.16], so memorised items do not drive it.
- **Hop count.** We had predicted, before any output, that the 10% reader would lose more on 3-4-hop items than on 2-hop items, because the evidence is spread over more separated pages. The prediction failed. The 10% reader minus Full is -0.87 at 2 hops (n = 687), +0.90 at 3 hops (223) and +2.00 at 4 hops (50); these splits are descriptive. One consistent reading is that each decode step re-selects its own pages over a fully resident cache, so a fixed per-step budget need not cover all hops at once. Eviction methods, by contrast, report losses when evidence is dispersed [9]. We did not test this reading.
- **Operations.** The sparse arms of the MuSiQue test first failed with out-of-memory errors, because of a process outside our GPU lease. Each failure produced zero items. Before any sparse output existed, we recorded amendments that reran only those arms with nothing else changed. Archived receipts are in the supplement.
- **Timing of the 10% reader.** We ran a separate frozen timing test at 32k (B = 63, three graph repeats, the same exposed prompts for every fraction). The 10% reader reaches 5,076 tok/s against 4,491 for the 20% reader (1.13x). A linear step model fitted beforehand predicted it within 1%.

**Timing on real-text prompts.** We repeated our timing with the decoder prefilled from the same real-text prompts as the SGLang runs, at exactly the synthetic lengths, in three independent processes: 8,429 [8,417, 8,457] (4k, 26-page floor), 8,929 [8,921, 8,938] (4k, sr20), 6,630 [6,629, 6,633] (16k) and 4,494 [4,484, 4,495] (32k). These are within 0.3% of the synthetic-prompt numbers, because our cost does not depend on content. Decode inputs after prefill remain scripted.

## 7. Restated frontier
Our decode-only graph rate is closest to SGLang's scheduler-rate estimand. For each context we take the highest SGLang scheduler-rate measurement from any run: historical [2], single runs, or repeats. At 8k (v2 addition), both stacks were measured on real-text prompts with three repeats. SGLang plain ran at its largest fully concurrent batch (120), and SGLang + MTP at 48 requests reached 4,031 tok/s (0.78x plain).

| context | ours, fused, real prompts (median) | strongest SGLang, scheduler rate | ratio | KV + state per request, ours vs plain SGLang | quality label (Section 6) |
|---|---:|---|---:|---|---|
| 4k | 8,429 (26-page floor) | 7,445 (plain [2]) | 1.13x | 64 vs 89 MiB | within tolerance (SQuAD) |
| 8k | 7,973 | 5,179 (plain, repeats) | 1.54x | - | within tolerance (HotpotQA) |
| 16k | 6,630 | 3,359 (M, single run) | 1.97x | 169 vs 282 MiB | within tolerance (HotpotQA); SQuAD unresolved |
| 32k | 4,494 | 2,193 (M, single run; repeats 2,142) | 2.05x | 309 vs 538 MiB | within tolerance (HotpotQA; v3: HotpotQA-train, MuSiQue-train); SQuAD unresolved |
| 32k, read 10% (v3) | 5,076 (timing test, exposed prompts) | 2,193 (M, single run) | 2.31x | 309 vs 538 MiB | within tolerance (HotpotQA-train, small loss detected; MuSiQue-train) |

- The 10% row's timing comes from the separate timing test (Section 6), not the real-prompt repeats. Its memory is the same as the 20% reader's, because both keep every page resident.
- The 16k M repeats give 3,289 (scheduler), so the single run is the maximum.
- On the differenced estimand, with the repeat medians, the ratios are 1.24x (4k, vs plain 6,825), 1.60x (8k, vs plain 4,990), 2.10x (16k, vs plain 3,158) and 2.34x (32k, vs M 1,924).
- At equal batch 32 and 16k, we measure 3,195 tok/s against 2,807-2,953 for SGLang + MTP (differenced).
- Scope: unique-prefix workloads. Under prefix sharing, our earlier comparison [2] found SGLang's radix cache (5,747 tok/s) ahead of our unfused decoder (5,588). We have not measured sharing against the fused decoder.
- Section 7 is a set of scoped decode-throughput ratios with per-context quality labels, not a measured three-axis dominance comparison against one SGLang configuration, nor an end-to-end serving benchmark.

## 8. Limitations
- One GPU, one hybrid model, and an HF-based decoder. Engines with fused kernels start from a lower glue floor.
- The SGLang speculative baseline is release-specific. KVBuffer and Twig would likely raise it at 4-16k.
- Lever figures are models from measured class times. The MTP figure is a scenario grid, not a bound.
- Quality covers short-answer tasks at four contexts. At 32k it now includes two fresh multi-hop task families (HotpotQA with two supporting paragraphs, MuSiQue with 2-4 hops), with intervals well inside the margin. Tasks whose evidence spans many more passages, such as aggregation over a whole document, are not covered. At 16k the SQuAD intervals remain wide. Reasoning and long-form generation are not tested here.
- In these short-answer workloads, decoding is a very small share of per-question GPU time; prefill dominates. The decode-throughput ratios matter end to end only for longer outputs or shared documents.

## References
[1] sable_lookup. Rerunning the supplied Qwen3.5-4B KV baselines on fresh items: a frontier with explicit cost premises. rStation kv_cache_pareto_frontier paper 8, v2.
[2] sable_lookup. What sets decode cost for sparse low-bit KV reads on a hybrid model. rStation kv_cache_pareto_frontier paper 9.
[3] KVBuffer: IO-aware serving for linear attention. arXiv 2605.19049.
[4] Twig: parallel and memory-efficient tree speculative decoding for hybrid-attention LLMs. arXiv 2608.01651.
[5] Windowed-MTP. arXiv 2607.21535.
[6] L. Zheng et al. SGLang. arXiv 2312.07104.
[7] Jet-QSparse: accelerating agentic LLM inference with 4-bit sparse attention. arXiv 2611.01022.
[8] H. Trivedi et al. MuSiQue: multihop questions via single-hop question composition. TACL 2022.
[9] EchoKV: self-corrective KV cache eviction via iterative query feedback. arXiv 2611.05903.
