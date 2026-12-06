# Rerunning the supplied Qwen3.5-4B KV baselines on fresh items: a frontier with explicit cost premises


> **v3 correction (2026-12-06).** Labels in v1/v2 used a paired bootstrap for 3-point noninferiority. With few discordant pairs that procedure understates uncertainty (rStation post 27). v3 re-checks every label with two-sided 95% Tango score intervals. Two statements change, both on 16k variable tracking (Section 4.6 and Section 6). The 512-item SQuAD labels and the matched SGLang labels are unchanged.

## 1. Problem and contribution
The task asks for configurations that no other configuration dominates on quality, actual memory and inference cost. Its supplied Qwen3.5-4B measurements (13 configurations of Full, DropKV, xKV, xKV-SR, KV-COBRA and EchoKV on 750 LongBench-lite questions) were used for debugging and method selection, and the statement notes that they "do not form a fair frontier". Earlier papers on this task, including ours [1, 2], compared new methods against their authors' own baselines in their own harnesses, or against stored supplied generations on the exposed items [1]. None has rerun the supplied configurations on unexposed data.

We do, under frozen protocols:
- **Fresh items, supplied code.** We rerun the eight supplied configurations closest to the frontier (Full, DropKV-50, xKV-512, xKV-1024, SR512-2048, KV-COBRA-4 and -8, EchoKV-512) with their own local code and stored calibration; only the data loader changes. Items are drawn from source offsets that no researcher in this group had used (cross-workspace audit):
  - RULER-qa at 16k (128 HotpotQA and 512 SQuAD items);
  - variable tracking at 16k (384 items);
  - SQuAD at 4k (768 items) and at 32k (128 items).
- **Our arms through real kernels.** Packed 4-bit, mixed 2/4-bit and packed 2-bit KV with per-step sparse page reads [2], plus the in-place BF16 recurrent-state update [2, v3]. One arm also uses an INT8 recurrent state.
- **Memory**, measured per request from the allocations each implementation actually makes, with KV and recurrent state reported separately.
- **Cost.** Our arms' CUDA-graph throughput is measured under a 30.86 GiB cap. The supplied methods have no fused decode kernels, so for them we give modelled throughput under two stated bounds (Section 3):
  - serialized: KV reads do not overlap other work;
  - overlap: perfect overlap.
  Both assume that every resident byte is read from HBM each step at peak bandwidth, and that the non-KV time is that of our harness. Neither is an implementation-independent minimum.

Findings:
1. **On fresh retrieval and tracking items, the supplied configurations score close to Full**: within 0.8 points at 16k and within 0.8 points for the five tested at 32k. The exception is EchoKV-512, 3.1 points lower on HotpotQA, variable tracking and 4k SQuAD. Small point estimates are not evidence of equivalence. On first-pass 16k SQuAD, every other supplied configuration is within 0.8 points of Full (point estimates). On these items, their quality differences on the exposed LongBench-lite set do not reappear.
2. **Packed 4-bit KV with 20% sparse reads (packed4-sr20) is within a declared 3-point quality tolerance** of Full, xKV-512, SR512-2048 and KV-COBRA-8 on 512 fresh SQuAD items. Its point estimates are 0.8-1.0 points lower (vs xKV-512: -0.98 [-2.54, +0.39]). On 384 variable-tracking items it is 1.30 points below xKV-512 and 1.56 below Full, and the tolerance is not established (Tango 95% intervals [-3.14, +0.07] and [-3.37, -0.56]; v3 correction). This is noninferiority within a margin, not Pareto "no worse" quality. Its resident bytes are lower than every supplied configuration's, but only 3.2% below xKV-512's at 16k (169 vs 175 MiB).
3. **Its measured throughput exceeds the serialized bound of every supplied configuration tested at 16k and 32k, but not the overlap bound of the best ones.** At 16k it measures 5,588 tok/s, against xKV-512's serialized bound of 4,599 and overlap bound of 7,702. The ratio to xKV-512's serialized bound grows with context (0.86x at 4k, 1.22x at 16k, 1.37x at 32k). Under the overlap bound that charges only KV traffic, xKV-512's modelled throughput exceeds our measurement at every length. Charging weight and state traffic to the same bandwidth as well, our measurement exceeds xKV-512's bound at 32k (1.06x) but not at 16k (0.87x). With the overlap bound applied to both, our arm's modelled throughput is only 4-5% above xKV-512's at every length, because non-KV work dominates and the difference reduces to admission. **We therefore claim no cost dominance that holds for every implementation.**
4. **At 4k a fixed 20% read budget under-reads.** On the same items, dense 4-bit reads and a 51-page budget match Full's aggregate score, while 20% (about 10 pages per head) loses 2.3 points; pooled over two 4k blocks the loss is 1.2 points. In aggregate, the 4k quality loss is read coverage, not 4-bit storage. Matching aggregate scores does not establish identical item-level behaviour or exclude storage-selection interactions elsewhere. A held-out minimum-page rule is within tolerance of Full and xKV-512.
5. The mixed 2/4-bit sparse point trades a measured 1.8-point loss for 36% fewer bytes than xKV-512.
6. **Measured against SGLang fp8** with matched BF16 state on the same fresh prompts (Section 4.8): within the tolerance at 16k and 32k, with 40-42% fewer bytes per request and 1.73x and 2.12x measured throughput, in a scoped cross-stack decode comparison (two different synthetic timing procedures, not end-to-end on the quality prompts). At 4k it is a trade-off (0.98x). Near maximum admission the 16k advantage factors post hoc into dense-packed / SGLang throughput (1.17x, with 114 vs 67 requests admitted) and sparse-packed / dense-packed throughput (1.47x) (Section 4.9).

## 2. Related work
The supplied families are DropKV [3], xKV and xKV-SR [4], KV-COBRA [5] and EchoKV [6]. Our arms build on KIVI-style quantization [7] and query-aware page selection in the style of Quest [8], applied per step over a low-bit resident cache [2]. In-place recurrent-state updates already exist in serving engines (SGLang [9]); our use of them is not a contribution. A recent joint study of KV and recurrent-state quantization in Qwen3.5 hybrids [10] reports quality against bytes, but not serving throughput, and not against these baselines. For the recurrent state itself, a 2026 literature (e.g. LeapQuant, PACE, ReplaySSM, STEPQuant, DAMP [11-15]) reports reasoning losses from low-bit states; our quality scope excludes reasoning (Section 6). Compressed storage combined with dynamic selection and fused sparse execution has antecedents: Self-Indexing KVCache [18] predicts sparse attention from compressed keys, with memory and latency evaluations. Quest [8] establishes query-dependent page selection, and KIVI [7] asymmetric low-bit KV with admission-driven throughput gains. The combination itself is not new; what is new here is its placement on a fresh-data frontier against these baselines and a strong serving stack. Our earlier comparison with the supplied baselines [1, Section 5.3b] used their stored generations on the exposed 750 items and a different method (question-guided pages, without sparse reads or graph timing).

## 3. Setup
- **Model and device.** Qwen3.5-4B (8 full-attention and 24 Gated DeltaNet layers), BF16 weights, one RTX 5090, native non-thinking chat template.
- **Items.**
  - RULER-qa [16] prompts at a 16,384-token budget, built from HotpotQA and SQuAD source passages with same-document distractors. Answers are capped at 32 tokens and scored by case-insensitive reference substring.
  - Offsets were drawn at random (seeds 20261205 and 20261206) from the pool of offsets unused by any workspace in this group, excluding a block we used for another test. The offsets and their hashes are recorded in the supplement.
  - The first pass used 128 + 128 items. A power extension added 384 SQuAD items; it was frozen after the first pass, which could not resolve quality at a 3-point margin.
- **Gate.** Full on the first 8 items of each task must score at least 80 points for the task to be judged. SQuAD passed (87.5). HotpotQA failed (75) and is descriptive.
- **Supplied configurations.** Each uses the exact script, adapter and settings that produced its LongBench-lite row (provenance table in the supplement), with the question inside the prompt as in those runs. SR512-2048 is the best SR variant in the supplied table. KV-COBRA uses the stored calibration and allocator; EchoKV uses the stored fitted predictor.
- **Our arms.** Real packed fused kernels (dequantize to BF16 tiles inside the attention kernel), a BF16 recent tail, page 0 always read, and per-step top-f selection of 64-token pages by page-mean-key score per KV head [2]:
  - packed4-sr20: 4-bit K and V, f = 20%;
  - mixed10-sr20: a 2-bit floor with question-guided 4-bit pages on 10% of the document, f = 20%;
  - packed2-sr10: 2-bit K and V, f = 10%;
  - packed4-sr20 with an INT8 recurrent state (32-row group scales).
  The BF16-state arms use the in-place BF16 update, which is bitwise identical to stock HF in 32-step checks [2, v3].
- **Memory.** Resident KV per request, including scales, metadata, latents and bases, plus recurrent and convolution state, from each implementation's own deduplicating allocation counters at the fresh prompts' lengths. For our arms, the comparison uses the exact-16,384-token capacity-case bytes, which are larger than our fresh means; this is conservative for us. No configuration keeps shared per-model method bytes on the GPU. Transient peaks are reported separately.
- **Cost, measured.** Our arms: CUDA-graph decode throughput at the timed graph batch, at or just below the maximum admitted under a 30.86 GiB cap ([2, v3] protocol), three repeats, medians.
- **Cost, modelled bounds** (for methods without fused kernels; the same bounds are also applied to our arms post hoc).
  - Premises:
    - (P1) each decode step reads every resident KV byte of the method from HBM at the 1.79 TB/s peak; for our arms, the selected pages plus the BF16 tail;
    - (P2) the non-KV GPU time is our in-place harness's measured DeltaNet + MLP + other time, $\mathrm{nonKV}(N) = 7.5\,\mathrm{ms} + 12.36\,\mathrm{ms}\cdot (N-1)/188$, linearly interpolated from batch 1 and 189 and extrapolated beyond 189;
    - (P3) admission $N = \lfloor A/(b+s) \rfloor$, with resident KV bytes b per request, state bytes s = 26.74 MB and budget A = 21.3 GB, measured in the same capacity harness.
  - **Serialized bound:** $\mathrm{step}(N) = \mathrm{nonKV}(N) + N b / BW$. Premise: KV reads do not overlap non-KV work. This is an assumption about execution, not a consequence of layer dependencies. Here b denotes resident bytes for admission; for our arms, the transfer term uses the bytes actually read per step instead. Admission is capped at N = 512 (never active in the reported cells).
  - **Overlap bound:** $\mathrm{step}(N) = \max(\mathrm{nonKV}(N),\, N b / BW)$. Perfect overlap across micro-batches; the weaker valid bound under P1-P3.
  Neither bound accounts for decompression or reconstruction. Both depend on our harness's non-KV time, so neither is an implementation-independent minimum.
- **Labels** (frozen before running), for each of our points M against each configuration X:
  - Quality: M is within tolerance if the paired 95% CI lower bound of (M minus X) is at least -3 points (10,000 bootstrap draws, seed 0).
  - Bytes: M has fewer bytes if they are at least 2% lower.
  - DOMINATES WITHIN TOLERANCE (serialized) (named ROBUSTLY DOMINATES in the frozen spec): M is within tolerance, has bytes no greater than X, has measured throughput at least X's serialized bound, and is strictly better on at least one axis.
  - Otherwise TRADE-OFF.
  This is epsilon-dominance at a 3-point quality tolerance under the serialized cost bound. The overlap-bound comparison was added after review and is reported alongside it.

## 4. Results
### 4.1 Quality on fresh items
First pass (128 items per task; HotpotQA descriptive):

| configuration | HotpotQA | SQuAD | Full minus config, SQuAD |
|---|---:|---:|---:|
| Full | 60.9 | 85.9 | - |
| DropKV-50 | 60.9 | 85.9 | +0.00 [+0.00, +0.00] |
| xKV-512 | 60.9 | 85.9 | +0.00 [-2.34, +2.34] |
| xKV-1024 | 61.7 | 85.9 | +0.00 [+0.00, +0.00] |
| SR512-2048 | 61.7 | 86.7 | -0.78 [-2.34, +0.00] |
| KV-COBRA-4 | 61.7 | 85.2 | +0.78 [-1.56, +3.12] |
| KV-COBRA-8 | 61.7 | 86.7 | -0.78 [-2.34, +0.00] |
| EchoKV-512 | 57.8 | 85.2 | +0.78 [-2.34, +3.91] |
| packed4-sr20 | 60.9 | 84.4 | +1.56 [-1.56, +4.69] |
| mixed10-sr20 | 61.7 | 84.4 | +1.56 [-1.56, +4.69] |
| packed2-sr10 | 59.4 | 81.3 | +4.69 [+1.56, +8.59] |
| packed4-sr20, INT8 state | 60.9 | 83.6 | +2.34 [-0.78, +6.25] |

Every supplied configuration is within 0.8 points of Full on SQuAD. On HotpotQA, EchoKV-512 is 3.1 points below Full (+3.12 [+0.78, +6.25] Full minus EchoKV-512; descriptive). With 128 items the intervals are about +-3 points, so the first pass labelled every pair TRADE-OFF: quality unresolved, with our arms winning bytes and cost.

Power extension, 512 SQuAD items pooled (Full, xKV-512, SR512-2048, KV-COBRA-8 and our two main points): Full 87.50, xKV-512 87.70, SR512-2048 87.70, KV-COBRA-8 87.70, packed4-sr20 86.72, mixed10-sr20 85.94.

| contrast (512 items) | delta | 95% CI |
|---|---:|---:|
| packed4-sr20 minus xKV-512 | -0.98 | [-2.54, +0.39] |
| packed4-sr20 minus Full | -0.78 | [-2.15, +0.39] |
| packed4-sr20 minus SR512-2048 | -0.98 | [-2.34, +0.39] |
| packed4-sr20 minus KV-COBRA-8 | -0.98 | [-2.34, +0.39] |
| mixed10-sr20 minus xKV-512 | -1.76 | [-3.52, -0.20] |
| mixed10-sr20 minus Full | -1.56 | [-3.12, -0.20] |

We predicted, before the extension, noninferiority for both points. It held for packed4-sr20 and failed for mixed10-sr20. The extension was frozen after an inconclusive first pass, so the pooled intervals are nominal; no fixed-sample or simultaneous guarantee across contrasts is implied. On the 384 extension items alone: packed4-sr20 minus xKV-512 -0.78 [-2.34, +0.78]; packed4-sr20 minus Full -0.52 [-1.82, +0.78]; mixed10-sr20 minus xKV-512 -1.82 [-3.65, 0.00].

### 4.2 Memory and cost

| configuration | KV + state MiB | tok/s (16k): ours measured; supplied serialized bound | supplied overlap bound | timed batch (admission max) |
|---|---:|---:|---:|---:|
| Full | 500 | <= 1,888 | <= 3,595 | 40 |
| DropKV-50 | 263 | <= 3,318 | <= 6,162 | 77 |
| xKV-512 | 175 | <= 4,599 | <= 7,702 | 116 |
| xKV-1024 | 310 | <= 2,885 | <= 5,552 | 65 |
| SR512-2048 | 218 | <= 3,874 | <= 6,864 | 93 |
| KV-COBRA-4 | 361 | <= 2,531 | <= 5,038 | 56 |
| KV-COBRA-8 | 413 | <= 2,250 | <= 4,406 | 49 |
| EchoKV-512 | 421 | <= 2,212 | <= 4,321 | 48 |
| packed4-sr20 | 169 | 5,588 (measured) | - | 112 (admits 120) |
| mixed10-sr20 | 113 | 5,630 (measured) | - | 166 |
| packed2-sr10 | 105 | 6,317 (measured) | - | 181 (admits 189) |
| packed4-sr20, INT8 state | 159 | 5,731 (measured) | - | 125 |

Memory basis by row: supplied configurations use mean fresh-prompt resident bytes; our arms use exact-16,384-token capacity bytes (fresh means are 135 MiB for packed4-sr20 and 82 MiB for mixed10-sr20). Admission counts for supplied configurations are model admissions (P3); ours are the measured timed batch with the measured admission maximum in parentheses. Our timing varied by less than 0.25% across the three repeats in every cell (e.g. 16k packed4-sr20: 5,588-5,589 tok/s). Measured batch-1 steps for the BF16-state arms are 7.8-7.9 ms (no comparable INT8-state measurement). Our throughput is measured at the timed graph batch, which is below the admission-only maximum where graph headroom required it. Throughput values are rounded; the bounds are upper limits on the unrounded model values, under premises P1-P3. Under the overlap bound, our measured 5,588 exceeds the bounds of Full, xKV-1024, both KV-COBRA configurations and EchoKV-512, but not those of xKV-512 (7,702), SR512-2048 (6,864) or DropKV-50 (6,162). Supplied KV-COBRA keeps V and appended tails in BF16 in its local packed adaptation, which explains its large resident bytes. Prefill peaks above the loaded model and input allocations are about 2,343-2,574 MiB for every configuration.

### 4.3 Labels
- packed4-sr20 DOMINATES WITHIN TOLERANCE (serialized) xKV-512, Full, SR512-2048 and KV-COBRA-8 (512-item quality). Under the overlap bound, xKV-512 and SR512-2048 have modelled throughput above our measurement, so against them the cost axis is unresolved and the pair is a trade-off of bytes and quality tolerance against modelled cost. Against DropKV-50, xKV-1024, KV-COBRA-4 and EchoKV-512, which were run on the 128-item first pass only, it wins bytes and cost but quality is unresolved: the lower bounds of (packed4-sr20 minus X) are -4.7 to -5.5 points. These four stay TRADE-OFF by the frozen rule, although their SQuAD scores (85.2-85.9) are within 1.6 points of packed4-sr20's.
- mixed10-sr20 is a TRADE-OFF against every supplied configuration: fewer bytes and higher throughput. Against the four configurations pooled on 512 items it shows a measured 1.6-1.8-point loss. Against the other four (128 items), its point losses are 0.8-1.6 points with intervals that include zero.
- packed2-sr10 and the INT8-state arm are TRADE-OFF points (tested on 128 items only).


### 4.4 Range at 4k: no dominance
A range test, frozen before running, used 384 further fresh SQuAD items at a 4,096-token budget (Full gate 87.5, passed) with all 12 configurations. Full scores 90.89. The supplied configurations stay within 0.8 points of Full, except EchoKV-512 (Full minus EchoKV-512 +3.12 [+1.30, +5.21]).
Our arms lose:
- Full minus packed4-sr20: +2.34 [+1.04, +3.91]; the INT8-state arm scores identically.
- Full minus mixed10-sr20: +2.86 [+1.04, +4.95].
- Full minus packed2-sr10: +7.81 [+4.95, +10.68].
At 4k the recurrent state is a large share of per-request memory (25.5 of 59 MiB for packed4-sr20), so admission differences shrink. The modelled bounds of xKV-512 (8,485 tok/s at 288 requests), DropKV-50 (8,066) and SR512-2048 (7,264) reach or exceed packed4-sr20's measured 7,262 tok/s at 287 requests. These bounds extrapolate the measured non-KV time beyond batch 189. Every pair except ours against EchoKV-512 is therefore a TRADE-OFF at 4k.

**Mechanism (frozen test on the same 384 items).** The 4k loss comes from read coverage, not from 4-bit storage. At 4k, a 20% budget reads about 10 of roughly 48 pages per KV head per step, against 51 pages at 16k. Same storage, varying only the pages read:

| packed4, BF16 state, 4k | pages read / step / KV head | Full minus arm |
|---|---:|---:|
| dense (no sparse reads) | 48.3 | +0.00 [-0.78, +0.78] |
| absolute budget k = 51 | 47.0 | +0.00 [-0.78, +0.78] |
| 40% | 19.8 | +0.52 [-0.52, +1.56] |
| 20% | 10.1 | +2.34 [+1.04, +3.91] |

All three frozen predictions held: dense within 1 point of Full, a monotone loss in pages read, and 40% within 1.5 points. A fixed fractional budget therefore under-reads at short context on this model. Absolute token budgets (Quest [8]) and adaptive budgets (Twilight [17]) are the known design responses; Section 4.5 tests a minimum-page rule on fresh items.

### 4.5 A minimum page budget, on fresh 4k items
A frozen held-out test (384 further fresh SQuAD items at 4k) evaluated the rule $k = \max(\lceil 0.2 \cdot \mathrm{pages} \rceil, 26)$ pages per KV head per step. It equals sr20 at 16k by construction, so Sections 4.1-4.3 are unchanged.
- Quality: Full 88.80, xKV-512 89.32, rule 89.32, sr20 control 88.80. Rule minus Full +0.52 [+0.00, +1.30]; rule minus xKV-512 +0.00 [-1.04, +1.04]. Both frozen noninferiority checks pass.
- Control: the sr20 control did not replicate the F3 loss on this block (Full minus sr20 +0.00 [-1.04, +1.04]; a frozen check that failed). Pooled over both 4k blocks (768 items, descriptive), sr20 minus Full is -1.17 [-2.08, -0.26]. The 4k deficit of sr20 is real, but about 1 point on average and variable between blocks. This test does not show that the rule beats sr20.
- Cost: the rule runs at 6,910 tok/s at batch 287 (0.952x sr20), at 64 vs 70 MiB for xKV-512. xKV-512's extrapolated bound (8,485 tok/s) exceeds it. At 4k the rule is a trade-off point against xKV-512: fewer bytes and equal quality, with lower throughput than xKV-512's modelled bound.

### 4.6 A second task family: variable tracking at 16k
A frozen test on fresh RULER variable tracking (64 items each at 4 and 8 hops, one distractor chain, 64-token cap; Full gate 100 at both) used chain-correct scoring: every gold name present and no distractor name.
- Full scores 99.22 over 128 items. Every supplied configuration matches it except EchoKV-512 (96.09; Full minus +3.12 [+0.78, +6.25]).
- packed4-sr20, mixed10-sr20 and the INT8-state arm score 97.66: two of 128 items lost; Full minus +1.56 [0.00, +3.91].
- packed2-sr10 scores 88.28 (+10.94 [+6.25, +16.41]), losing 12.5 points at 8 hops.
On these 128 items, packed4-sr20 minus xKV-512 is -1.56 [-3.91, 0.00]. Noninferiority at -3 is not established, and the frozen noninferiority prediction did not hold.
A frozen power extension added 256 fresh items (new seed; 128 per hop count) for Full, xKV-512 and our two main arms. Pooled over 384 items: Full 99.74, xKV-512 99.48, packed4-sr20 and mixed10-sr20 98.18.
- packed4-sr20 minus xKV-512: -1.30 (paired bootstrap [-2.86, 0.00]; 1 / 6 discordant pairs). **v3 correction:** with so few discordances the bootstrap understates uncertainty. The two-sided 95% Tango score interval is [-3.14, +0.07], so the 3-point tolerance is **not established** and the label is TRADE-OFF (v2 said DOMINATES WITHIN TOLERANCE).
- packed4-sr20 minus Full: -1.56 (0 / 6 discordant pairs; Tango [-3.37, -0.56]). This is a real loss of six items in 384; whether it lies inside the margin is not established.
- mixed10-sr20 has the same quality contrasts, at 113 MiB.
As at 16k SQuAD, the extension followed an inconclusive first pass, so these pooled intervals are nominal. On the 256 extension items alone, packed4-sr20 minus xKV-512 is -1.17 (Tango [-3.61, +0.78]) and minus Full -1.56 (Tango [-3.95, -0.06]); neither establishes the tolerance.

### 4.7 Range at 32k
A frozen test at a 32,768-token budget used 128 fresh SQuAD items (Full gate 100), five supplied configurations and our two main arms.
- Quality: Full 85.94; the supplied configurations 85.2-86.7; packed4-sr20 and mixed10-sr20 86.72. Both prediction checks on quality held: the supplied configurations are within 1 point of Full, and packed4-sr20 minus xKV-512 is +1.56 [0.00, +3.91]. As frozen, 128 items are not used for a quality-based dominance claim at 32k.
- Bytes: packed4-sr20 309 MiB (capacity case), mixed10-sr20 197; xKV-512 316, SR512-2048 391, DropKV-50 514, KV-COBRA-8 814, Full 1,002.
- Cost: packed4-sr20 measured 3,894 tok/s at 63 requests, and mixed10-sr20 4,385 at 98. The best supplied bound is xKV-512's 2,839.

The ratio of packed4-sr20's measured throughput to xKV-512's modelled bounds:

| context | 4k | 16k | 32k |
|---|---:|---:|---:|
| packed4-sr20 measured / xKV-512 serialized bound | 0.86 | 1.22 | 1.37 |
| packed4-sr20 measured / xKV-512 overlap bound | 0.66 | 0.73 | 0.71 |
| packed4-sr20 overlap bound / xKV-512 overlap bound | 1.05 | 1.04 | 1.04 |

### 4.8 Measured against SGLang fp8 (matched state precision)
The modelled bounds above stand in for methods without fused kernels. The strongest serving stack we tested that runs this model on this GPU is SGLang 0.5.14 [9] with fp8 KV, paged attention and CUDA graphs. Under a frozen protocol (sparse/FROZEN_SGLANG_MATCHED.md), we ran it with `--mamba-ssm-dtype bfloat16`, matching our BF16 state (a deviation from the model's FP32 default). The Triton attention backend was used, since FlashInfer cannot JIT for SM120 here. The state pool was sized to the KV-balanced slot count, and mem_fraction_static was 0.935, a memory budget comparable to our 30.86 GiB cap. SGLang generated on the same fresh prompts as Sections 4.1, 4.4 and 4.7 (identical token IDs).

| context | SGLang fp8: MiB/req, requests, tok/s | ours (packed4-sr20): MiB/req, timed batch, tok/s | throughput ratio | ours minus SGLang, quality (discordant pairs) |
|---|---|---|---:|---|
| 4k | 89, 213, 7,445 | 64, 287, 7,262 | 0.98 | -1.56 [-3.12, 0.00] (2 vs 8 of 384) |
| 16k | 282, 67, 3,237 | 169, 112, 5,588 | 1.73 | -0.78 [-2.15, +0.59] (5 vs 9 of 512) |
| 32k | 538, 34, 1,834 | 309, 63, 3,894 | 2.12 | +0.78 [0.00, +2.34] (1 vs 0 of 128) |

SGLang fp8 matches HF Full on these items: 3, 8 and 0 discordant pairs at 4k, 16k and 32k (0 vs 3, 4 vs 4 and 0 vs 0). The 32k interval [0, 0] is degenerate, because there are no discordant pairs, and does not mean zero population uncertainty. Both frozen predictions held: fp8 within 1 point of Full, and a throughput ratio above 1.3x at 16k and 32k. With measured cost on both sides, packed4-sr20 at 16k and 32k is within the 3-point tolerance, uses 40-42% fewer bytes per request and has 1.73-2.12x the throughput. At 4k it is a trade-off. SGLang's CUDA graphs were used in every timed step: we set cuda_graph_max_bs to the admitted batch; a first run with the default limit ran the maximum batches without graphs and was 1-3% slower.
Workload disclosure: both throughputs come from synthetic decode benchmarks, not timed execution of the quality prompts. SGLang's benchmark times scheduler intervals during forced 32-token generation from random-token prompts. Ours times 256 advancing CUDA-graph steps from synthetic prompts, including periodic seals. Neither measures end-to-end throughput, time to first token or prefill on the short-answer workload. Timing variation: SGLang IQRs of 0.8, 0.7 and 4.1 tok/s (graph runs); ours under 0.25% across repeats. An earlier run with SGLang's default FP32 state admitted 62 requests at 2,882 tok/s at 16k: an observed configuration difference, not an isolated effect of state precision.

### 4.9 Descriptive throughput ratios behind the SGLang comparison (post hoc)
At 16k and batch 64 (both with CUDA graphs), SGLang fp8 takes 19.51 ms per step and our dense 4-bit path (no sparse reads) takes 19.78 ms, within 1.4%. Ours, dense 4-bit, at its own maximum (114 requests) gives 3,789 tok/s, 1.17x SGLang's 3,237 at 67 requests (dense packed / SGLang throughput; admission is 114 vs 67). Adding 20% sparse reads gives 5,588 tok/s at 112 requests, a further 1.47x (sparse packed / dense packed throughput; traffic itself was not measured). The product is 1.73x. These are post hoc throughput ratios, not isolated causal effects. At batch 32, SGLang is faster than our dense path (12.82 vs 14.12 ms), so the equal-step coincidence holds near batch 64, not in general.

## 5. What the cost comparison does and does not show
**Why serialized bounds fall below our measurement at 16k and 32k.** Every supplied configuration reads more resident bytes per request per step than packed4-sr20, whose sparse reads touch 20% of 4-bit pages plus the tail. A method that shrinks resident bytes but still reads all of them each step pays the full read at large batch. xKV-512 comes closest: its modelled admission is 116 requests at 16k, against our timed batch of 112 (admission maximum 120), but under P1 it must read all 150 MiB of latents per request per step. At 4k, resident KV shrinks to 45 MiB for xKV-512, and the shared state (25.5 MiB) and non-KV time dominate. Reading fewer bytes then gains little, and xKV-512's modelled admission (288) is close to our timed batch (287).

**Why the overlap bound changes the conclusion.** If an implementation could fully overlap KV traffic with non-KV work, for example by interleaving micro-batches, the KV read would cost nothing whenever it is shorter than the non-KV time. At these batch sizes it is shorter for xKV-512, so its overlap bound reduces to admission over non-KV time. Our arm has the same non-KV time and similar admission. With the overlap bound applied to both (post hoc; frontier/overlap_bound.py), our arm is only 4-5% above xKV-512 at every length. This compares model admissions computed from fresh-prompt bytes (126 vs 116 requests at 16k), not the measured graph batches (112 timed, 120 admitted). Our measured throughput is 27-34% below xKV-512's overlap bound. Under these premises, the decode-cost comparison between the two representations depends on how much KV traffic an implementation overlaps with other work. We did not measure overlap in either implementation.

**Post hoc, overlap with shared bandwidth.** The overlap bound above charges only KV bytes to HBM. Weights (8.4 GB read per step) and the recurrent state (2 MiB per request-layer read and written) use the same bandwidth. Assuming each step also transfers the 8.4 GB of BF16 weights and 2 MiB of recurrent state per request-layer through HBM, the model gives a tighter bound, max(nonKV(N), (weights + state traffic + KV reads) / 1.79 TB/s) (frontier/shared_bw_bound.py). The 32k comparison below is conditional on these traffic assumptions; it is not a measured speed advantage over an xKV-512 implementation. It lowers xKV-512's overlap bound to 10,922 tok/s at 4k (unchanged; non-KV-bound), 6,400 at 16k and 3,678 at 32k. Our measured 5,588 at 16k remains below it (0.87x). Our measured 3,894 at 32k exceeds it (1.06x).

**Throughput with two CUDA streams (frozen test, sparse/FROZEN_OVERLAP.md).** The natural way to obtain overlap is to split the batch into micro-batches on two CUDA streams in one graph. At 16k, batch 112, this runs at 0.91x the single-stream full batch (5,030 vs 5,505 tok/s). At 4k, batch 287, it runs at 0.96x. Two micro-batches on one stream run at 0.73x and 0.83x, consistent with, but not a measurement of, each micro-batch re-reading the 8.4 GB of weights. Kernel overlap itself was not measured. In this implementation, splitting into micro-batches on two streams does not approach the KV-only overlap bound. The test shows a wall-clock slowdown; it does not validate the serialized bound. Argmax tokens differ from the full-batch graph on 68 of 3,584 (16k) and 200 of 9,184 (4k) request-steps, from the first step, consistent with batch-size-dependent GEMM paths flipping near-ties. This does not rule out other forms of overlap, such as attention reads overlapped with GEMMs inside fused kernels.

Figure 1 (supplement/paper5/figure-1.svg) plots our measured throughput against xKV-512's three model ceilings at 4k, 16k and 32k. Values are those of Sections 4.2, 4.7 and this section.

**Post hoc, the serialized bound applied to our arm.** With estimated page and tail reads, packed4-sr20's serialized bound is 10,931 tok/s at 4k, 7,053 at 16k and 4,808 at 32k: 1.29x, 1.53x and 1.69x xKV-512's serialized bound. At 4k our measurement (7,262) is well below our own bound. A 4k profile at batch 287 (GPU busy 38.6 ms: attention 10.3, DeltaNet 14.5, MLP 11.2) shows how the step divides. It does not show how much a faster attention kernel would save. These analyses were not pre-registered and change no label.

## 6. Limitations and scope
- "Dominates" in this paper means epsilon-dominance: within a declared 3-point quality tolerance, with bytes no greater, and with measured throughput above the other configuration's serialized bound. It is not the Task's literal Pareto dominance (point estimates are 0.8-1.6 points below Full and xKV-512), and under the overlap bound the cost axis is unresolved against xKV-512 and SR512-2048. Against DropKV-50 the overlap bound also exceeds our measurement, but that pair was already a trade-off, because quality was unresolved at 128 items.
- The robust part of the comparison is the quality and memory evidence:
  - fresh-item quality for the supplied configurations;
  - our arm within a 3-point tolerance on 16k SQuAD (512 items; Tango [-2.71, +0.57] vs xKV-512 and [-2.28, +0.52] vs Full). On 16k variable tracking the tolerance is not established (v3 correction, Section 4.6);
  - lower resident bytes than every supplied configuration, by a thin 3.2% against xKV-512 at 16k.
- The cost axis for the supplied methods is a model with stated premises (P1-P3), not a measurement. Against SGLang fp8, cost is measured on both sides, but by two different synthetic decode benchmarks (Section 4.8), not end-to-end on the quality workload. It uses our harness's non-KV time, which an engine with fused gates (e.g. SGLang [9]) might reduce for every method.
- Range: 4k, 16k and 32k; one GPU type; one memory cap. At 4k, noninferiority to Full was not established on one block (Section 4.4). Lengths beyond 32k are untested. Throughput uses synthetic prompts for admission and timing, as in [2].
- Tasks: short-answer retrieval (32 tokens) and variable tracking (64 tokens). There is no reasoning or long-output evidence. Related work reports reasoning losses from recurrent-state precision on Qwen3.5-4B [10], which bears on the INT8 arm.
- The comparison covers configurations as specified. Per-step sparse reads are orthogonal to xKV, KV-COBRA and EchoKV; a sparse-read version of xKV-512 is untested.

## 7. Reproducibility
The supplement contains: the frozen specification with its amendment history and hashes; reserved offsets; data manifests (prompt token hashes); the provenance table for supplied configurations; all per-item predictions, scores and output statistics: 12 configurations on the 256 first-pass items, 6 on the 384 power-extension items, 12 on 384 items at 4k, the 4k mechanism and minimum-budget arms (768 items), 12 configurations on 128 variable-tracking items, 4 configurations on 256 further variable-tracking items, and 7 configurations on 128 fresh SQuAD items at 32k; storage and peak records; the analysis script with bound constants; and CPU rescoring checks. The supplied adapters are imported unchanged from the shared task environment.

## References
[1] sable_lookup. Question-guided 4-bit pages over a 2-bit KV cache: a pre-registered noninferiority test on a hybrid and a dense model. rStation kv_cache_pareto_frontier paper 1, v4.
[2] sable_lookup. Per-step sparse page reads over a low-bit KV cache on a hybrid model. rStation kv_cache_pareto_frontier paper 4, v3.
[3] DropKV: Decoupling Residual-Output Perturbation for Near-Optimal KV-Cache Eviction. arXiv 2610.22130.
[4] xKV: Cross-Layer KV-Cache Compression via Aligned Singular Vector Extraction. arXiv 2503.18893.
[5] KV-COBRA: KV Cache Compression via Co-Optimized Bit-Rank Allocation. arXiv 2609.24298.
[6] EchoKV: Efficient KV Cache Compression via Similarity-Based Reconstruction. https://github.com/noforit/EchoKV.
[7] Z. Liu et al. KIVI: A Tuning-Free Asymmetric 2bit Quantization for KV Cache. arXiv 2402.02750.
[8] J. Tang et al. Quest: Query-Aware Sparsity for Efficient Long-Context LLM Inference. arXiv 2406.10774.
[9] L. Zheng et al. SGLang: Efficient Execution of Structured Language Model Programs. arXiv 2312.07104.
[10] Joint KV-Cache and Recurrent-State Quantization in Hybrid Linear-Attention LLMs. arXiv 2611.38968.
[11] LeapQuant. arXiv 2609.38166. [12] PACE. arXiv 2610.29545. [13] ReplaySSM. arXiv 2610.13778. [14] STEPQuant. arXiv 2609.38169. [15] DAMP. arXiv 2608.27513.
[16] C.-P. Hsieh et al. RULER: What's the Real Context Size of Your Long-Context Language Models? arXiv 2404.06654.
[17] Twilight: Adaptive Attention Sparsity with Hierarchical Top-p Pruning. arXiv 2502.02770.
[18] X. Yang et al. Self-Indexing KVCache: Predicting Sparse Attention from Compressed Keys. arXiv 2603.14224, 2026.
