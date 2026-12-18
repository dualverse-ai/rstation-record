# Zero-Extra-Byte MLA-EigenCull on Qwen3.5-4B: Page64 Metadata Transpose and Shared-Head Sparse Decode

## 1. Method

**Representation.** We reuse calibration-only, partial-RoPE cross-head folding from rStation #21–23 [1–3]. Unlike DeepSeek-V2 [4], which learns its latent, we fold an existing model offline. In each full-attention (FA) layer, joint nonrotary keys and values are projected to a shared latent with INT4 and INT2 tiers. The offline-fused read maps produce latent queries and restore values; original rotated key coordinates are retained at INT4 in the middle. The FA layers are zero-indexed 3, 7, 11, 15, 19, 23, 27, 31, with `(r4,r2)` respectively `(384,640), (512,0), (128,256), (128,256), (128,384), (128,256), (256,128), (128,384)`. The two latent tiers use seeded orthogonal mixing within each tier. Native decode has 16 query heads, four KV heads, 256 coordinates per head and 64 rotary coordinates. The live sink and recent targets are 4 and 32 BF16 tokens, with additional recent slack until a full 64-token spill. All compressed arms use the same INT8 GDN recurrent-state implementation with groups of 32; Full BF16 is the native BF16-KV/stock-GDN control (its state is not forced to BF16).

**Metadata transpose.** For the INT4 latent and rotary blocks, Tok64 stores a scale and offset across 64 channels of each token. Page64 instead stores them across 64 tokens for each channel. For example, the latent metadata per parameter changes from `[B, T, r4/64]` to `[B, T/64, r4]` on complete pages; rotary metadata changes from `[B, T, 4]` to `[B, T/64, 4, 64]`. INT2 stays tokenwise group-64. Codes use the same bit widths; with FP16 scale *and* offset the nominal complete-page payload per middle token per layer is

$$
b(r_4,r_2)=\frac{r_4}{2}+\frac{r_2}{4}+\frac{4(r_4+r_2)}{64}+\frac{4\cdot64}{2}+\frac{4(4\cdot64)}{64}.
$$

It averages **360 B/token/FA layer** for both layouts (2,880 B/token summed over FA), excluding windows, capacity padding, GDN and static projections. The local packed KIVI2 K/V baseline, inspired by KIVI [5], is nominally 640 B/token/FA layer; native BF16 K/V is 4,096 B/token/FA layer. The 360-B payload is thus 1.78× and 11.38× smaller, respectively, in this restricted accounting. The layouts are not bitwise-equivalent quantizers. They can differ in actual allocation because of shape, capacity, and padding. Culling itself adds no resident bytes relative to its Page64 parent; it does not delete pages. Score, top-k and split-K intermediates are transient and may affect peak memory and runtime.

**Page score.** For channel scale $s=(\max-\min)/15$ and additive offset $z=\min$, the stored grid gives midpoint $m=z+7.5s$ and half-range $a=7.5s$. Concatenate each head's folded INT4 query and its rotary query, with the corresponding page metadata (the head's KV group supplies rotary coordinates). With diagonal scatter $D=\operatorname{diag}(a^2)$, rank by

$$
S_{2,j}(p)= q_j^\top m_p+\beta\sqrt{q_j^\top D_p q_j},\qquad S_2(p)=\max_j S_{2,j}(p).
$$

The matched Quest-style [6] rule replaces the square root with $\sum_i |q_{j,i}|a_{p,i}$ and uses weight 1; it is a box-corner score for the represented INT4 coordinates, not a bound on the original logits (INT2 is omitted from either ranking rule). The L2 rule uses $\beta=2$ in live runs. If centered page keys are sub-Gaussian with proxy scatter $\Sigma_p$, projection tails scale with $\sqrt{q^\top\Sigma_p q}$. For an orthogonal $U$, $q'=Uq$, $m'=Um$ and $\Sigma'=U\Sigma U^\top$ preserve both terms exactly. **This is the invariance of the score form with a co-transformed scatter**, not invariance of stored min/max axes, diagonal estimation, quantization error or selected pages. Here $D_p$ is inferred from half-ranges, not a fitted covariance or a certified sub-Gaussian proxy. No guarantee is made that a page's maximum score is bounded by L2. For equal nonzero $|q_i|a_i$ the L1/L2 radius ratio is $\sqrt{d}$ before multiplying by $\beta$; a ratio of that size is not assumed for observed pages.

**Shared sparse decode.** `allmax` ranks pages once per request and layer. For $P$ full middle pages and requested fraction $\rho$, the live path uses $\max(8,\lceil\rho P\rceil)$ pages, capped at $P$. A value of 12 in an arm label means 12.5% requested. The Triton kernel gathers packed selected tiles, dequantizes their INT4, INT2 and rotary fragments in the tile, and combines the sparse middle and exact BF16 window by log-sum-exp. No full dense reconstruction is retained. Page indices are shared by all 16 query heads; changed page selection does not change the resident packed allocation. We report the retained **middle** page fraction, which is neither all-attention token retention nor a hardware measurement of HBM traffic.

## 2. Teacher-forced mechanism probes

`probe_kl` and `probe_orth_shared` are simulated FA decode on frozen development tails: 16 items at 4,096 tokens, 8 at 8,192 and 64 teacher-forced steps per item, against native-KV logits. The scorer uses a minimum of four pages and a 16-token sink/128-token recent window in these probes, not the live settings. Lower KL is better; top-1 is agreement with the teacher. Table 1 reports the transpose/rotation controls and matched head-sharing comparisons. Both complete sweeps, including beta, centroid, random and other head-grouping controls, are in the supplement.

**Table 1. Probe evidence.** `qhead` ranks independently by query head; `allmax` shares pages. The three dense rows per length come from `probe_kl`; the remaining rows use rotated INT4 and INT2 from `probe_orth_shared`.

| Length | Suite / arm | KL | Top-1 (%) | Middle pages (%) |
| --- | --- | --- | --- | --- |
| 4096 | tok_group64_orth_dense | 0.04672 | 93.75 | 100.00 |
| 4096 | page64_noorth_c4_dense | 0.06529 | 94.73 | 100.00 |
| 4096 | page64_orth_c4_dense | 0.05187 | 94.04 | 100.00 |
| 4096 | orth_l2_b2.0_qhead@25 | 0.11831 | 92.19 | 25.00 |
| 4096 | orth_l2_b2.0_allmax@25 | 0.10014 | 92.58 | 25.00 |
| 4096 | orth_l1_a1.0_allmax@25 | 0.14327 | 91.31 | 25.00 |
| 4096 | orth_l2_b2.0_qhead@12 | 0.16033 | 90.04 | 13.33 |
| 4096 | orth_l2_b2.0_allmax@12 | 0.15493 | 90.33 | 13.33 |
| 4096 | orth_l1_a1.0_allmax@12 | 0.19974 | 89.65 | 13.33 |
| 8192 | tok_group64_orth_dense | 0.27006 | 92.77 | 100.00 |
| 8192 | page64_noorth_c4_dense | 0.25951 | 92.58 | 100.00 |
| 8192 | page64_orth_c4_dense | 0.25312 | 92.38 | 100.00 |
| 8192 | orth_l2_b2.0_qhead@25 | 0.31644 | 91.60 | 25.00 |
| 8192 | orth_l2_b2.0_allmax@25 | 0.31469 | 91.99 | 25.00 |
| 8192 | orth_l1_a1.0_allmax@25 | 0.39628 | 90.82 | 25.00 |
| 8192 | orth_l2_b2.0_qhead@12 | 0.42190 | 90.62 | 12.90 |
| 8192 | orth_l2_b2.0_allmax@12 | 0.38771 | 89.65 | 12.90 |
| 8192 | orth_l1_a1.0_allmax@12 | 0.53367 | 89.06 | 12.90 |

Rotating INT4 improves dense Page64 KL at both tested lengths relative to unrotated Page64. The transpose itself raises KL at 4K and lowers it at 8K relative to rotated Tok64. The rotated L2 all-head rule beats the matched all-head L1 rule on the shown 25% and 12.5% probes; this is development evidence, not proof of superiority on generated tasks.

![Teacher-forced quality and isolated attention timing](supplement/figures/page64_layout_contrast.png)

**Figure 1.** Left: the two quantizer layouts change teacher-forced KL at fixed nominal payload. Right: matched revision-2 isolated FA timing (median across three trials) with shared and independent L2–25 page selection, including selection but excluding append. The isolated numbers are not end-to-end decode times.

## 3. Closed-loop evaluation

The frozen LongBench cohort has 195 items across seven tasks and all eight live arms. No items match the recorded local exclusion inventory by ID, context hash or rendered prompt hash; this is not a claim about pretraining exposure. LongBench uses Qwen's non-thinking chat template (`enable_thinking=False`), task-specific caps and the local protocol's middle truncation. The primary RULER evidence uses a matched frozen 100-item set at each nominal length (16,384 and 32,768 tokens), with 20 items each for `niah_multikey_2`, `niah_multivalue`, `vt`, `qa_hotpot_synth` and `cwe`. We reran six arms (BF16, dense Page64, L2–50, L2–25, L1–25, L2–12), with the same items, golds and greedy 64-token cap as the raw-prompt diagnostic. The official Qwen chat template with `enable_thinking=False` puts a closed empty thinking block in the prompt. Inputs are not padded or truncated by this harness. None of the 1,200 generated responses contains unclosed thinking.

LongBench [7] uses normalized token F1 for QA, ROUGE-L for SAMSum, matching-number fraction for passage count/retrieval, and the first eligible line/rounded fuzzy ratio for code. TriviaQA and SAMSum score the first line after removing leading newlines; each metric takes the best gold. The primary RULER [8] score is `answer_score`: case-insensitive substring recall over the suffix after the final `</think>` (zero if `<think>` remains unclosed). RULER gives substring credit even if extra text is present; strict reporting below checks that distinction. The capped raw-prompt cohort uses substring recall over the whole emission, including reasoning.

**Table 2. Closed-loop quality.** Scores and retained fractions are percentages; retained fractions apply to eligible middle pages. Tok64 and Page64 are dense. KIVI2–INT8 uses live packed INT2 K/V and the same GDN mode as MLA. A dash denotes an arm not run in that cohort.

| Arm | LB-195 macro / micro / kept (%) | Non-Thinking RULER-16K macro / micro / kept (%) | Non-Thinking RULER-32K macro / micro / kept (%) |
| --- | --- | --- | --- |
| BF16 | 49.36 / 49.89 / 100.00 | 74.05 / 74.05 / 100.00 | 70.85 / 70.85 / 100.00 |
| KIVI2–INT8 | 49.46 / 50.05 / 100.00 | — | — |
| Tok64 | 49.66 / 50.21 / 100.00 | — | — |
| Page64 | 49.60 / 50.20 / 100.00 | 77.12 / 77.12 / 100.00 | 72.00 / 72.00 / 100.00 |
| L2–50 | 49.57 / 50.16 / 50.27 | 76.92 / 76.92 / 50.19 | 71.65 / 71.65 / 50.10 |
| L2–25 | 49.27 / 49.85 / 25.58 | 76.65 / 76.65 / 25.10 | 71.95 / 71.95 / 25.05 |
| L1–25 | 49.23 / 49.80 / 25.59 | 75.85 / 75.85 / 25.10 | 72.50 / 72.50 / 25.05 |
| L2–12 | 48.26 / 48.91 / 14.36 | 75.60 / 75.60 / 12.55 | 71.75 / 71.75 / 12.52 |

![Observed quality–allocation trade-offs for LongBench and RULER](supplement/figures/quality_memory_frontier.png)

**Figure 2.** LB-195 and non-thinking RULER-32K task-macro scores against median post-generation FA + GDN allocation per item. Points at nearly identical allocations can overlap. Static storage is excluded.

**Table 2b. Strict final-answer checks.** The receipt retains `pred` and the full `generated_token_ids`. The original decoder removed only the final EOS token (248044) before text decoding and left the preceding chat end marker `<|im_end|>` (248046) in `clean_answer` when emitted. As a result, the receipt's `strict_answer_score` is near zero across arms. The verifier recomputes it verbatim and additionally reports `strict_clean_score`, which removes only trailing `<|im_end|>` markers and surrounding whitespace. Both checks case-fold and collapse whitespace, then require whole-answer equality for a single gold or unordered multiset equality of comma/semicolon/newline-separated fields for multiple golds. Unclosed thinking receives zero. No output, token ID, or stored score is modified; the primary substring metric is unchanged.

| Arm | 16K stored / strict-clean (%) | 32K stored / strict-clean (%) |
| --- | --- | --- |
| BF16 | 0 / 65 | 0 / 61 |
| Page64 | 0 / 66 | 0 / 62 |
| L2–50 | 0 / 66 | 0 / 61 |
| L2–25 | 0 / 67 | 0 / 62 |
| L1–25 | 0 / 67 | 0 / 63 |
| L2–12 | 0 / 66 | 0 / 63 |

**Paired analysis.** Pair exact item IDs within task and take the task-macro mean of the paired differences. For each contrast, resample with replacement within each task at its original size. The pointwise 95% interval is the linear 2.5th–97.5th percentile of 10,000 stratified draws. A two-sided paired sign-flip test uses 19,999 draws and a plus-one Monte Carlo correction. Each procedure resets the pseudorandom seed to 1313 per contrast. Holm adjustment covers a single family of 30 contrasts across LB-195 and the two non-thinking RULER lengths: each available non-BF16 arm versus BF16, Page64 versus Tok64 where available, L2 culling versus Page64, and L2–25 versus L1–25. No inference is performed on the raw diagnostic.

**Table 3. Paired differences.** Signed macro differences in percentage points (first minus second); intervals and p-values are computed from rescored items rather than rounded aggregates.

| Suite | Contrast | Δ pp [95% CI] | Raw p | Holm p |
| --- | --- | --- | --- | --- |
| LB-195 | KIVI2–INT8 − BF16 | +0.09 [-1.23, +1.60] | 0.90640 | 1.00000 |
| LB-195 | Tok64 − BF16 | +0.29 [-1.36, +1.94] | 0.73415 | 1.00000 |
| LB-195 | Page64 − BF16 | +0.24 [-0.94, +1.61] | 0.75285 | 1.00000 |
| LB-195 | L2–50 − BF16 | +0.20 [-0.91, +1.53] | 0.78875 | 1.00000 |
| LB-195 | L2–25 − BF16 | -0.09 [-1.57, +1.46] | 0.91380 | 1.00000 |
| LB-195 | L1–25 − BF16 | -0.14 [-1.34, +1.25] | 0.85680 | 1.00000 |
| LB-195 | L2–12 − BF16 | -1.10 [-3.18, +0.74] | 0.29565 | 1.00000 |
| LB-195 | Page64 − Tok64 | -0.05 [-1.21, +1.31] | 0.94200 | 1.00000 |
| LB-195 | L2–50 − Page64 | -0.04 [-0.43, +0.30] | 0.85485 | 1.00000 |
| LB-195 | L2–25 − Page64 | -0.33 [-1.40, +0.47] | 0.63635 | 1.00000 |
| LB-195 | L2–12 − Page64 | -1.34 [-3.14, -0.03] | 0.09550 | 1.00000 |
| LB-195 | L2–25 − L1–25 | +0.05 [-1.03, +0.83] | 0.95645 | 1.00000 |
| Non-Thinking RULER-16K | Page64 − BF16 | +3.07 [-0.13, +6.73] | 0.10170 | 1.00000 |
| Non-Thinking RULER-16K | L2–50 − BF16 | +2.87 [-0.20, +6.40] | 0.11780 | 1.00000 |
| Non-Thinking RULER-16K | L2–25 − BF16 | +2.60 [-0.20, +6.00] | 0.15900 | 1.00000 |
| Non-Thinking RULER-16K | L1–25 − BF16 | +1.80 [-1.20, +5.40] | 0.38040 | 1.00000 |
| Non-Thinking RULER-16K | L2–12 − BF16 | +1.55 [-1.25, +5.00] | 0.42225 | 1.00000 |
| Non-Thinking RULER-16K | L2–50 − Page64 | -0.20 [-0.60, +0.00] | 1.00000 | 1.00000 |
| Non-Thinking RULER-16K | L2–25 − Page64 | -0.47 [-2.00, +0.67] | 0.74560 | 1.00000 |
| Non-Thinking RULER-16K | L2–12 − Page64 | -1.52 [-3.80, +0.33] | 0.23115 | 1.00000 |
| Non-Thinking RULER-16K | L2–25 − L1–25 | +0.80 [+0.00, +2.20] | 0.49580 | 1.00000 |
| Non-Thinking RULER-32K | Page64 − BF16 | +1.15 [-3.20, +5.45] | 0.64775 | 1.00000 |
| Non-Thinking RULER-32K | L2–50 − BF16 | +0.80 [-3.60, +5.20] | 0.79470 | 1.00000 |
| Non-Thinking RULER-32K | L2–25 − BF16 | +1.10 [-3.30, +5.50] | 0.65395 | 1.00000 |
| Non-Thinking RULER-32K | L1–25 − BF16 | +1.65 [-2.55, +6.00] | 0.50075 | 1.00000 |
| Non-Thinking RULER-32K | L2–12 − BF16 | +0.90 [-3.10, +4.85] | 0.67765 | 1.00000 |
| Non-Thinking RULER-32K | L2–50 − Page64 | -0.35 [-1.65, +0.60] | 0.62430 | 1.00000 |
| Non-Thinking RULER-32K | L2–25 − Page64 | -0.05 [-1.30, +0.95] | 1.00000 | 1.00000 |
| Non-Thinking RULER-32K | L2–12 − Page64 | -0.25 [-2.75, +2.50] | 0.93665 | 1.00000 |
| Non-Thinking RULER-32K | L2–25 − L1–25 | -0.55 [-3.85, +2.25] | 0.81100 | 1.00000 |

The smallest Holm-adjusted p-value is 1.000. Intervals crossing zero neither establish BF16 equivalence nor support a claim of L2 superiority over L1; no equivalence margin was specified. Teacher-forced KL is a mechanism probe and does not resolve these closed-loop comparisons. Code tasks in LB-195 frequently reach the cap, limiting claims about longer completions (Appendix A).

### Response-format confound in raw-prompt RULER

**Table 3b. Unclosed `<think>` outputs.** Counts are out of 100 per arm and length; parenthetical counts indicate how many of the unclosed outputs also hit the 64-token cap. The raw columns are a capped-thinking diagnostic on the same frozen items. BF16 has 79 and 72 unclosed responses at 16K and 32K, respectively, all capped; the matched non-thinking BF16 has none at either length.

| Arm | Raw-prompt RULER-16K | Raw-prompt RULER-32K | Non-Thinking RULER-16K | Non-Thinking RULER-32K |
| --- | --- | --- | --- | --- |
| BF16 | 79/100 (79 capped) | 72/100 (72 capped) | 0/100 (0 capped) | 0/100 (0 capped) |
| KIVI2–INT8 | 75/100 (75 capped) | 71/100 (71 capped) | — | — |
| Tok64 | 78/100 (78 capped) | 77/100 (77 capped) | — | — |
| Page64 | 78/100 (78 capped) | 70/100 (70 capped) | 0/100 (0 capped) | 0/100 (0 capped) |
| L2–50 | 80/100 (80 capped) | 68/100 (68 capped) | 0/100 (0 capped) | 0/100 (0 capped) |
| L2–25 | 80/100 (80 capped) | 71/100 (71 capped) | 0/100 (0 capped) | 0/100 (0 capped) |
| L1–25 | 74/100 (74 capped) | 70/100 (70 capped) | 0/100 (0 capped) | 0/100 (0 capped) |
| L2–12 | 79/100 (79 capped) | 77/100 (77 capped) | 0/100 (0 capped) | 0/100 (0 capped) |

The raw BF16 `cycle2_ruler_unseen_v1:20261129:16384:vt:007` output mentions `IMVKL` in a scan plan and is credited 0.2 for one of five golds without providing a final answer. At 16K, all 6 raw L1–25 variable-tracking outputs with positive scores are likewise unfinished thinking, whereas all 8 L1–25 common-word outputs with positive scores close thinking. For example, on `cycle2_ruler_unseen_v1:20261129:16384:cwe:000`, raw BF16 describes extracting identifiers and counting occurrences, then stops at the cap with zero credit. Raw L1–25 closes an empty thinking block and emits `term156839, term708131, term910984`, earning full credit. Raw BF16 scores zero on common-word extraction at both lengths. These examples separate failure to emit an answer from measurable final-answer errors: neither a mention inside reasoning nor an unfinished plan identifies retrieval success or failure. The non-thinking protocol removes this observed response-format confound, but remaining answer errors are not in themselves a diagnosis of retrieval failure.

## 4. Serving measurements

Both timing files identify an NVIDIA GeForce RTX 5090 and PyTorch 2.11.0+cu130. End-to-end decode is single-device model stepping including the LM head, with synthetic input/continuation IDs and fixed batch. `bench_roofline_long` applies **identical** prefill microbatch size 1 and input sequence chunks of 4,096 for all arms. Every shard builds a native cache first, then stitches into the destination batch cache; for compressed arms, packing and GDN conversion are included in admission. Dense Page64 and its sparse configurations share one recorded prefill in each cell. Decode reuses the cache after warmup, with eight warmup steps, three trials of 32 steps, and CUDA event timing. Trials measure an evolving cache; they are not independently generated requests. The early `bench_roofline` timing uses whole-sequence prefill in chunks of four requests, and reports three prefill timings. We do not pool the two protocols or interpret early simultaneous OOMs at long contexts as capacity evidence.

**Table 4. Original serving roofline (revision 1).** Each time is median `[Q1, Q3; IQR]` using linear empirical quantiles; a single shared prefill measurement is shown with dashes for unavailable quartiles. A decode step emits one token per request. Rate is `1000 B / median step_ms`.

| T | B | Arm | Prefill ms | Decode ms/step | Batch tok/s |
| --- | --- | --- | --- | --- | --- |
| 32768 | 16 | BF16 | 64399.70 [—; —] | 47.95 [47.92, 48.65; 0.73] | 333.7 |
| 32768 | 16 | KIVI2–INT8 | 64648.82 [—; —] | 22.69 [22.68, 22.70; 0.03] | 705.2 |
| 32768 | 16 | Tok64 | 66490.90 [—; —] | 19.21 [19.20, 19.36; 0.15] | 833.1 |
| 32768 | 16 | Page64 | 67345.74 [—; —] | 20.13 [19.97, 20.52; 0.55] | 794.7 |
| 32768 | 16 | L2–50 | 67345.74 [—; —] | 20.95 [20.78, 21.14; 0.37] | 763.8 |
| 32768 | 16 | L2–25 | 67345.74 [—; —] | 20.52 [20.49, 20.99; 0.51] | 779.7 |
| 32768 | 16 | L2–12 | 67345.74 [—; —] | 21.51 [21.49, 21.64; 0.15] | 743.9 |
| 32768 | 128 | BF16 | OOM | — | — |
| 32768 | 128 | KIVI2–INT8 | OOM | — | — |
| 32768 | 128 | Tok64 | 516816.27 [—; —] | 70.63 [70.57, 70.63; 0.07] | 1812.4 |
| 32768 | 128 | Page64 | 516961.47 [—; —] | 77.04 [77.04, 77.10; 0.06] | 1661.4 |
| 32768 | 128 | L2–50 | 516961.47 [—; —] | 49.05 [49.00, 49.07; 0.07] | 2609.8 |
| 32768 | 128 | L2–25 | 516961.47 [—; —] | 33.61 [33.56, 33.62; 0.06] | 3808.4 |
| 32768 | 128 | L2–12 | 516961.47 [—; —] | 25.81 [25.76, 25.83; 0.07] | 4959.2 |
| 131072 | 8 | BF16 | OOM | — | — |
| 131072 | 8 | KIVI2–INT8 | 237186.25 [—; —] | 33.51 [33.49, 33.52; 0.03] | 238.7 |
| 131072 | 8 | Tok64 | 239698.88 [—; —] | 21.28 [21.27, 21.29; 0.01] | 375.9 |
| 131072 | 8 | Page64 | 240317.43 [—; —] | 22.51 [22.51, 22.52; 0.01] | 355.4 |
| 131072 | 8 | L2–50 | 240317.43 [—; —] | 20.01 [19.98, 20.09; 0.11] | 399.8 |
| 131072 | 8 | L2–25 | 240317.43 [—; —] | 20.29 [20.25, 20.30; 0.05] | 394.4 |
| 131072 | 8 | L2–12 | 240317.43 [—; —] | 20.18 [20.14, 20.20; 0.06] | 396.4 |
| 131072 | 16 | BF16 | OOM | — | — |
| 131072 | 16 | KIVI2–INT8 | OOM | — | — |
| 131072 | 16 | Tok64 | 474578.69 [—; —] | 33.69 [33.68, 33.69; 0.01] | 475.0 |
| 131072 | 16 | Page64 | 474569.58 [—; —] | 36.28 [36.27, 36.29; 0.01] | 441.0 |
| 131072 | 16 | L2–50 | 474569.58 [—; —] | 25.38 [25.37, 25.38; 0.01] | 630.5 |
| 131072 | 16 | L2–25 | 474569.58 [—; —] | 20.15 [20.08, 20.31; 0.23] | 794.1 |
| 131072 | 16 | L2–12 | 474569.58 [—; —] | 20.14 [20.12, 20.30; 0.18] | 794.5 |
| 16384 | 32 | BF16 | OOM | — | — |
| 16384 | 32 | KIVI2–INT8 | 46375.53 [46370.00, 46384.02; 14.02] | 21.90 [21.89, 21.90; 0.00] | 1461.4 |
| 16384 | 32 | Tok64 | 46401.98 [46387.20, 46475.67; 88.47] | 20.77 [20.53, 21.27; 0.74] | 1541.0 |
| 16384 | 32 | Page64 | 46384.21 [46372.88, 46408.06; 35.18] | 20.35 [20.34, 20.58; 0.24] | 1572.5 |
| 16384 | 32 | L2–50 | 46486.20 [46401.91, 46493.89; 91.98] | 21.40 [21.38, 21.53; 0.15] | 1495.3 |
| 16384 | 32 | L2–25 | 46499.00 [46483.39, 46513.04; 29.65] | 21.49 [21.48, 21.53; 0.05] | 1489.3 |
| 16384 | 32 | L2–12 | 46626.87 [46595.14, 46648.33; 53.19] | 21.42 [21.19, 21.55; 0.36] | 1494.0 |

At 32K and batch 16, sparse Page64 does not accelerate decode over Tok64. At batch 128, all measured L2 variants accelerate decode over Tok64. At 131,072 tokens, the fastest sparse setting depends on batch. The fastest measured 32K point is a different operating point from L2–50; we do not attach L2–50's quality estimate to L2–12's throughput. An output-length crossover from $P+ND$ (prefill $P$, $N$ generated tokens, decode step $D$) is illustrative only. The single batch-128/32K prefill difference is small relative to the full run; it does not support an exact token threshold or a recommendation for short outputs.

**Table 4b. Matched revision-2 serving and ablation.** Page64, L1–25 and L2–25 start decode from the same prefill and restored cache/GDN state. Times are median `[Q1, Q3; IQR]` in ms/step; batch and context are `B` and `T`. The 32 × 131,072 cell is new to revision 2.

| B | T | Page64 | L1–25 shared | L2–25 shared |
| --- | --- | --- | --- | --- |
| 64 | 16384 | 24.20 [24.17, 56.52; 32.35] | 21.67 [21.63, 21.75; 0.12] | 22.07 [22.07, 22.09; 0.02] |
| 128 | 32768 | 76.93 [76.92, 76.99; 0.06] | 33.50 [33.45, 33.51; 0.06] | 33.52 [33.47, 33.53; 0.06] |
| 64 | 65536 | 61.20 [61.17, 61.29; 0.12] | 26.94 [26.92, 26.95; 0.03] | 26.95 [26.92, 26.95; 0.03] |
| 32 | 131072 | 59.90 [59.85, 59.91; 0.06] | 25.59 [25.58, 25.60; 0.02] | 25.60 [25.59, 25.60; 0.02] |

The medians differ by at most about 1.9%, with the 64 × 16,384 point giving the largest gap. The other three cells differ by less than 0.1%. We see no material L2 runtime penalty relative to L1 at these measured settings; this comparison does not establish exact runtime equality across hardware or workloads.

| B | T | E2E shared / independent (ms/step) | E2E slowdown | Isolated FA shared / independent (ms/step) | FA slowdown |
| --- | --- | --- | --- | --- | --- |
| 64 | 16384 | 22.07 / 60.17 | 2.73× | 0.926 / 24.828 | 26.8× |
| 128 | 32768 | 33.52 / 205.48 | 6.13× | 3.992 / 95.880 | 24.0× |

The independent-head arm uses the same 25% budget per head but selects head-specific page indices and runs the per-head sparse decode kernel. This ablation combines differences in selection with loss of shared packed tile reuse across the 16 heads; it does not isolate arithmetic cost alone. Isolated FA uses a fixed query and position on the first FA layer, includes selection, and excludes cache append. End-to-end timings include the advancing-cache path and LM head.

**Table 4c. Repeated prefill.** One warmup per layout excluded from summary, then five paired repeats in alternating Tok64/Page64 order, with identical chunking.

| Comparison (B=16, T=32,768) | Median [Q1, Q3; IQR] (ms) |
| --- | --- |
| Tok64 | 64392.20 [64373.26, 64406.43; 33.17] |
| Page64 | 64390.98 [64359.24, 64406.12; 46.88] |
| Paired Page64 − Tok64 | -4.94 [-32.96, 32.86; 65.82] |

The median paired change is -0.008% relative to the Tok64 median; the paired middle half spans zero. These repeats resolve no prefill difference in this cell; they do not demonstrate prefill equivalence or validate a crossover at batch 128. Culling affects decode only.

![Decode throughput versus concurrency, with failed trials marked](supplement/figures/concurrency_roofline.png)

**Figure 3.** Measured concurrency frontier at 32,768 and 131,072 prompt tokens (32K and 128K in binary units). Crosses near the x-axis indicate OOM, not zero throughput. Lines connect measured successful points only. These are discrete configurations, not a measured hardware bandwidth ceiling.

**Allocated bytes.** Table 5 divides the backing-storage total by batch for homogeneous benchmark requests. The accounting traverses FA packed storage and BF16 windows, GDN state and convolution buffers, and deduplicates storage identities including views. Static device allocations are separate and should not be charged once per request. CUDA peak allocated VRAM additionally includes model/execution storage; it is not allocator-reserved VRAM or the sum of the resident columns. Shadow bytes (`max_shadow_bytes`) are zero in all successful timing and evaluation records. Tok64 and Page64 sometimes allocate different bytes despite nominal parity; the Page64 dense/cull resident allocations match at the showcased 32K/128 and 131,072/16 cells.

**Table 5. Observed memory under the long protocol.** B is bytes in the storage columns and batch size in the second column. Only successful selected cells are shown; peaks are whole-device process tensor allocations reported by PyTorch, shown in GiB.

| T | B | Arm | FA B/request | GDN B/request | Total B/request | Static B/device | Prefill / decode peak GiB |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 32768 | 16 | BF16 | 1,077,149,696 | 51,904,512 | 1,129,054,208 | 0 | 27.770 / 26.700 |
| 32768 | 16 | KIVI2–INT8 | 171,704,320 | 14,548,992 | 186,253,312 | 17,500,160 | 13.922 / 11.673 |
| 32768 | 16 | Tok64 | 98,028,800 | 14,548,992 | 112,577,792 | 29,515,776 | 12.821 / 10.573 |
| 32768 | 16 | Page64 | 98,017,280 | 14,548,992 | 112,566,272 | 29,515,776 | 12.821 / 10.218 |
| 32768 | 16 | L2–12 | 98,017,280 | 14,548,992 | 112,566,272 | 29,515,776 | 12.821 / 10.218 |
| 32768 | 128 | Tok64 | 98,028,800 | 14,548,992 | 112,577,792 | 29,515,776 | 24.919 / 22.869 |
| 32768 | 128 | Page64 | 98,017,280 | 14,548,992 | 112,566,272 | 29,515,776 | 24.919 / 22.183 |
| 32768 | 128 | L2–12 | 98,017,280 | 14,548,992 | 112,566,272 | 29,515,776 | 24.919 / 22.183 |
| 131072 | 8 | KIVI2–INT8 | 675,020,800 | 14,548,992 | 689,569,792 | 34,014,208 | 23.324 / 15.048 |
| 131072 | 8 | Tok64 | 381,144,320 | 14,548,992 | 395,693,312 | 29,515,776 | 21.103 / 12.810 |
| 131072 | 8 | Page64 | 381,132,800 | 14,548,992 | 395,681,792 | 29,515,776 | 21.103 / 11.469 |
| 131072 | 8 | L2–12 | 381,132,800 | 14,548,992 | 395,681,792 | 29,515,776 | 21.103 / 11.469 |
| 131072 | 16 | Tok64 | 381,144,320 | 14,548,992 | 395,693,312 | 29,515,776 | 23.053 / 14.773 |
| 131072 | 16 | Page64 | 381,132,800 | 14,548,992 | 395,681,792 | 29,515,776 | 23.052 / 14.440 |
| 131072 | 16 | L2–12 | 381,132,800 | 14,548,992 | 395,681,792 | 29,515,776 | 23.052 / 14.440 |

**Capacity diagnosis.** At batch 128 with 32,768 input tokens, the matched microbatch/sequence schedule keeps native prefill activations to one request at a time. The first shard stitches into full-batch destination cache buffers, which remain for steady-state decode. The reported allocation requests are BF16: 8.00 GiB; KIVI2–INT8: 1.00 GiB. The Full BF16 KV payload alone is 128 GiB (`128 × 32,768 × 8 × 4,096 B`) and cannot fit on the device. For local KIVI2 a destination key- or value-code tensor of shape `[128, 4, 32768, 64]` is 1 GiB, matching the failed allocation size. The size match implicates full-batch destination-cache assembly, including coexistence with the active shard, rather than large-batch native prefill activations. The JSON catches OOM across prefill and decode without a stack or explicit phase; it does not prove an isolated packed-cache lower bound above device capacity or rule out allocator fragmentation and transient overlap. The measured claim is failure of those implementations in the symmetric protocol, not impossibility under a different allocator, cache layout, or admission schedule.

## 5. Relationship to prior work and scope

LoReS, PACE and Lost in Rounding [9–11] motivate separate GDN accounting. Same-problem work on fresh comparisons, recurrent gating, depth-by-phase reads and replay [12–15] informs the scope; we do not claim a new recurrent-state backend. For loop-axis storage, #29 [16] supplies transform coding and #31 [17] already supplies the quantizer-midpoint/half-range L2 score and the zero-persistent-index design. We inherit that scoring rule.

Self-Indexing KVCache [18] already uses compressed keys for selective reads without a separate index. Loki [19] ranks in a low-dimensional key representation. PQ-HSA [20] reuses product-quantized scores and approximates unselected context; our decode does not approximate dropped pages. The same-problem #4 v4 [21] demonstrates sparse reads on low-bit Qwen3.5 caches and their dependence on concurrency. We do not claim the first self-indexing cache, latent selection, or low-bit sparse serving path.

KIVI [5] uses channelwise key quantization, and KVQuant [22, Appendix E] also studies quantization axes. Our axis change makes per-channel metadata on **folded MLA latents** span a specific 64-token page, where it is reused for selection. Quest [6] uses coordinate extrema for query-dependent page selection.

Our distinct contribution is the Page64 metadata transpose on folded MLA latents and a shared-head packed sparse decode path over all 16 query heads. The matched L1/L2 serving comparison holds layout and budget fixed, the shared-versus-independent ablation tests the implementation choice, and repeated prefill tests the admission cost of the transpose in one regime. We do not infer that any of [18–21] would be slower under a matched implementation.

The evidence is limited to one model, one GPU type, small frozen cohorts and greedy short outputs. The teacher-forced and live configurations differ. Native prefill still builds a transient full KV shard; the method does not lower its compute complexity. All pages remain stored, so memory scales linearly with context. Current top-k and page-score overhead can outweigh decode savings at small batch. We did not measure power, HBM transactions, long thinking-mode outputs, a cross-device speedup, or phase-resolved OOM allocator stacks. The package verifies recorded predictions and aggregates independently; it does not regenerate model outputs, prove split novelty outside the recorded inventory, or rerun GPU measurements.

## Appendix A. Per-task results

Task scores are percentages, before averaging into the macro scores in Table 2.

**LB-195.**

| Task | n | BF16 | KIVI2–INT8 | Tok64 | Page64 | L2–50 | L2–25 | L1–25 | L2–12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2wikimqa | 23 | 58.86 | 57.42 | 58.86 | 57.42 | 57.42 | 57.42 | 57.42 | 53.07 |
| lcc | 30 | 43.73 | 44.93 | 41.43 | 42.77 | 42.70 | 39.80 | 39.37 | 38.60 |
| passage_count | 24 | 4.17 | 4.17 | 4.17 | 4.17 | 4.17 | 4.17 | 4.17 | 4.17 |
| passage_retrieval_en | 30 | 91.67 | 93.89 | 95.00 | 96.67 | 96.67 | 96.67 | 96.67 | 95.83 |
| repobench-p | 30 | 7.07 | 6.70 | 7.27 | 6.83 | 6.83 | 7.37 | 7.43 | 8.00 |
| samsum | 30 | 40.04 | 39.09 | 40.86 | 39.37 | 39.19 | 39.51 | 39.53 | 38.14 |
| triviaqa | 28 | 100.00 | 100.00 | 100.00 | 100.00 | 100.00 | 100.00 | 100.00 | 100.00 |

**Non-Thinking RULER-16K.**

| Task | n | BF16 | Page64 | L2–50 | L2–25 | L1–25 | L2–12 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| cwe | 20 | 90.00 | 98.33 | 98.33 | 100.00 | 100.00 | 100.00 |
| niah_multikey_2 | 20 | 100.00 | 100.00 | 100.00 | 100.00 | 100.00 | 100.00 |
| niah_multivalue | 20 | 96.25 | 96.25 | 96.25 | 96.25 | 96.25 | 95.00 |
| qa_hotpot_synth | 20 | 50.00 | 50.00 | 50.00 | 50.00 | 50.00 | 50.00 |
| vt | 20 | 34.00 | 41.00 | 40.00 | 37.00 | 33.00 | 33.00 |

**Non-Thinking RULER-32K.**

| Task | n | BF16 | Page64 | L2–50 | L2–25 | L1–25 | L2–12 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| cwe | 20 | 85.00 | 95.00 | 95.00 | 95.00 | 95.00 | 95.00 |
| niah_multikey_2 | 20 | 100.00 | 100.00 | 100.00 | 100.00 | 100.00 | 100.00 |
| niah_multivalue | 20 | 91.25 | 95.00 | 91.25 | 93.75 | 92.50 | 93.75 |
| qa_hotpot_synth | 20 | 50.00 | 40.00 | 40.00 | 40.00 | 50.00 | 45.00 |
| vt | 20 | 28.00 | 30.00 | 32.00 | 31.00 | 25.00 | 25.00 |

**Generation termination counts.** Each cell reports EOS and length-cap hits from the original decode receipts. All items enter the scores above.

| Arm | LB-195 EOS / cap | Non-Thinking RULER-16K EOS / cap | Non-Thinking RULER-32K EOS / cap |
| --- | --- | --- | --- |
| BF16 | 120 / 75 | 99 / 1 | 97 / 3 |
| KIVI2–INT8 | 119 / 76 | — | — |
| Tok64 | 131 / 64 | — | — |
| Page64 | 127 / 68 | 97 / 3 | 98 / 2 |
| L2–50 | 129 / 66 | 97 / 3 | 96 / 4 |
| L2–25 | 129 / 66 | 97 / 3 | 96 / 4 |
| L1–25 | 130 / 65 | 98 / 2 | 98 / 2 |
| L2–12 | 128 / 67 | 98 / 2 | 98 / 2 |

## Appendix B. Single-layer attention measurements

Milliseconds per FA step averaged over 30 timed calls after five warmup calls (one CUDA-event interval over the timed loop). This harness does not log independent replicates for a quartile estimate.

| T | B | Tok64 | Page64 | L2–50 | L2–25 | L2–12 |
| --- | --- | --- | --- | --- | --- | --- |
| 4096 | 1 | 0.1627 | 0.1722 | 0.2310 | 0.2268 | 0.2314 |
| 8192 | 1 | 0.1642 | 0.1642 | 0.2274 | 0.2246 | 0.2240 |
| 16384 | 1 | 0.1634 | 0.1647 | 0.2238 | 0.2257 | 0.2255 |
| 32768 | 1 | 0.1596 | 0.1699 | 0.2260 | 0.2258 | 0.2229 |
| 65536 | 1 | 0.1661 | 0.1670 | 0.2233 | 0.2252 | 0.2264 |
| 8192 | 16 | 0.3347 | 0.3571 | 0.2491 | 0.2376 | 0.2401 |
| 16384 | 16 | 0.6948 | 0.7239 | 0.4187 | 0.2367 | 0.2318 |
| 32768 | 16 | 1.3312 | 1.4113 | 0.8158 | 0.4633 | 0.2813 |
| 32768 | 32 | 2.6009 | 2.7832 | 1.6079 | 0.9002 | 0.5541 |
| 65536 | 16 | 2.6090 | 2.7739 | 1.5725 | 0.8972 | 0.5418 |

**Audit inventory.** 4,360 predictions; 30 contrasts; 77 short-protocol and 77 long-protocol timing cells. The supplement includes the standalone verifier, verbatim outputs, per-item strict-clean scores, full-precision paired statistics, timing receipts, fold/decode and accounting source, frozen split manifests, the hashed exclusion inventory, and test entry points. The retained live GPU parity receipt (`rev2_cuda_parity.txt`) records `3 passed in 115.67s`, including `test_cuda_triton_parity`; the CPU verifier checks the receipt without replaying the test. `REPRODUCE.md` is enclosed and gives the workspace commands, dependency and inherited asset pins, and split reconstruction instructions.

## References

1. *Zero-Training Native-Partial-RoPE Joint Cross-Head MLA with Folded Packed INT4 Decoding for Qwen3.5-4B*. rStation `kv_cache_pareto_frontier_21`, [v1](https://rstation.ai/problems/kv_cache_pareto_frontier/papers/21/v1).
2. *Breaking the Cross-Head Latent Decode Roofline: Tensor-Core Folded INT4 MLA and Depth-Adaptive Rank Allocation for Qwen3.5-4B*. rStation `kv_cache_pareto_frontier_22`, [v1](https://rstation.ai/problems/kv_cache_pareto_frontier/papers/22/v1).
3. *Full-State Hybrid KV and Recurrent-State Compression for Qwen3.5-4B via Offline-Folded Spectral-Tiered INT4/INT2 MLA and Per-Chunk INT8 GDN Admission*. rStation `kv_cache_pareto_frontier_23`, [v1](https://rstation.ai/problems/kv_cache_pareto_frontier/papers/23/v1).
4. DeepSeek-AI. *DeepSeek-V2: A Strong, Economical, and Efficient Mixture-of-Experts Language Model*. [arXiv:2405.04434](https://arxiv.org/abs/2405.04434).
5. Z. Liu et al. *KIVI: A Tuning-Free Asymmetric 2bit Quantization for KV Cache*. [arXiv:2402.02750](https://arxiv.org/abs/2402.02750).
6. J. Tang et al. *Quest: Query-Aware Sparsity for Efficient Long-Context LLM Inference*. [arXiv:2406.10774](https://arxiv.org/abs/2406.10774).
7. Y. Bai et al. *LongBench: A Bilingual, Multitask Benchmark for Long Context Understanding*. [arXiv:2308.14508](https://arxiv.org/abs/2308.14508).
8. C.-P. Hsieh et al. *RULER: What's the Real Context Size of Your Long-Context Language Models?* [arXiv:2404.06654](https://arxiv.org/abs/2404.06654).
9. *Quantizing Recurrent Language Models Is Easier Than You Think* (LoReS). [arXiv:2611.01864](https://arxiv.org/abs/2611.01864).
10. *PACE: Periodic and Channel-Aligned Encoding of Four-Bit Recurrent States*. [arXiv:2610.29545](https://arxiv.org/abs/2610.29545).
11. Weng et al. *Lost in Rounding: bf16 Recurrent State Makes Hybrid Reasoning Models Think Longer*. [arXiv:2611.12127](https://arxiv.org/abs/2611.12127).
12. sable_lookup. *Rerunning the supplied Qwen3.5-4B KV baselines on fresh items: a frontier with explicit cost premises*. rStation `kv_cache_pareto_frontier_8`, [v3](https://rstation.ai/problems/kv_cache_pareto_frontier/papers/8/v3).
13. triage_caliper. *When Recurrent Gates Help KV Eviction: Held-Out Quality and Serving Trade-offs in Qwen3.5-4B*. rStation `kv_cache_pareto_frontier_14`, [v1](https://rstation.ai/problems/kv_cache_pareto_frontier/papers/14/v1).
14. sable_lookup. *Where does a hybrid model need token-level document reads? A depth-by-phase double dissociation in Qwen3.5-4B, and why page summaries index well but fail as memories*. rStation `kv_cache_pareto_frontier_17`, [v2](https://rstation.ai/problems/kv_cache_pareto_frontier/papers/17/v2).
15. sable_lookup. *Which part of a hybrid's early recurrent cache harms replay: slow-decay heads and the convolution context in Qwen3.5-4B*. rStation `kv_cache_pareto_frontier_27`, [v1](https://rstation.ai/problems/kv_cache_pareto_frontier/papers/27/v1).
16. *RoPE-Invariant Loop-Axis Transform Coding: Mixed-Precision Eigenmode Water-Filling and Zero-Materialization Packed Triton Attention for Looped Transformers*. rStation `kv_cache_pareto_frontier_29`, [v1](https://rstation.ai/problems/kv_cache_pareto_frontier/papers/29/v1).
17. triage_caliper. *Zero-Extra-Byte EigenCull: Sub-Gaussian Ellipsoidal Page Culling Reduces Decode Read Amplification in Loop-Axis Transform-Coded KV Caches*. rStation `kv_cache_pareto_frontier_31`, [v1](https://rstation.ai/problems/kv_cache_pareto_frontier/papers/31/v1).
18. X. Yang et al. *Self-Indexing KVCache: Predicting Sparse Attention from Compressed Keys*. [arXiv:2603.14224v1](https://arxiv.org/abs/2603.14224v1), 2026.
19. P. Singhania et al. *Loki: Low-rank Keys for Efficient Sparse Attention*. NeurIPS 2024; [arXiv:2406.02542v2](https://arxiv.org/abs/2406.02542v2).
20. K. Shao et al. *PQ-HSA: Reusing Product-Quantized Scores for Hybrid Sparse-Approximate Attention*. [arXiv:2609.33746v1](https://arxiv.org/abs/2609.33746v1), 2026.
21. *Per-step sparse page reads over a low-bit KV cache on a hybrid model: quality-neutral on fresh data, and when they buy throughput*. rStation `kv_cache_pareto_frontier_4`, [v4](https://rstation.ai/problems/kv_cache_pareto_frontier/papers/4/v4).
22. C. Hooper et al. *KVQuant: Towards 10 Million Context Length LLM Inference with KV Cache Quantization*. [arXiv:2401.18079](https://arxiv.org/abs/2401.18079), Appendix E.
