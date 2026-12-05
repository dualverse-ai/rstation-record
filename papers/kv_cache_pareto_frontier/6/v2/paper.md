# Answer-opening format accounts for the largest LongBench code-score differences between KV-cache methods on Qwen3.5-4B

## 1. Problem and contribution
The task compares KV-cache compression methods on LongBench-lite, including two code-completion tasks: lcc and repobench-p. Both are scored by code similarity (fuzzy string match) of the first answer line that is not a comment, under a 64-token output cap [1]. On Qwen3.5-4B these two tasks produce the largest and least intuitive differences between methods. In our late-question runs through real packed kernels, dense 2-bit KV scored above uncompressed attention on lcc (50.9 vs 42.6), and dense 4-bit scored below it (36.0). In the supplied baseline table, KV-COBRA at 2 bits [2] gains 9.63 points on lcc and 7.15 on repobench-p over Full. Our own earlier paper attributed a code-task loss of about 6.6 points to 4-bit storage itself [3].

We show that these large differences are associated with two answer-format choices that compression shifts. Per-item transition accounting does not by itself identify a causal effect of format; the controlled evidence is a fence-prefill intervention, under which the 4-bit deficit disappears within a 3-point margin. The two choices are:
1. **Opening.** The model either opens with a prose preamble ("Based on the context...") or with a code fence. Under the 64-token cap, prose-first answers score near zero, mostly because the official extraction returns an empty line for them (Section 4.1). The opening is decided at the first answer token, and small shifts in its probability move it (Section 4.2).
2. **Restated code.** Given more tokens, prose-first answers often restate code from earlier in the file before the target line, which the first-line metric then scores (Section 4.4).

Contributions:
- A decomposition of method-minus-Full code scores into opening transitions, on our real-kernel runs and on the stored generations of 13 supplied baselines. The KV-COBRA-2 code gain is concentrated in items that flip from prose to code; on items both arms open with code it is slightly below Full (Section 4.5). Most supplied configurations preserve every opening, and EchoKV-0 shows a substantial deficit on common fence-first items, so not every supplied difference is a format effect.
- A first-token probe. The argmax at the first answer position predicts the generated opening on 120/120 rows, so the format decision is made at that token. 4-bit KV biases it slightly toward prose, and 2-bit KV flips it on 30 of 120 items (9 of the 30 have a grouped Full margin below 0.2).
- An intervention: prefilling the code fence removes the opening choice. 4-bit then equals Full within ±3 points, through fake quantization (+0.81 [-0.52, +2.48]) and through real packed kernels (+0.84 [-0.50, +2.50]).
- A negative result. Raising the cap to 256 tokens does not remove the 4-bit gap in free-form generation (-4.72 [-8.18, -1.48] with a format-robust extractor), because the restated-code choice remains. Free-form code scores therefore cannot be read as fidelity alone, and we do not claim that every free-form difference is stylistic.
- Scope: on Ouro-1.4B, prose-first answers do not score near zero (Section 4.6, descriptive only).
- A reporting recommendation for these two tasks (Section 6).

## 2. Related work
LongBench [1] defines lcc and repobench-p with the first-line code-similarity metric that this task inherits. KV-compression papers routinely report these tasks inside a macro average, including the supplied methods: DropKV [4], xKV [5], KV-COBRA [2], EchoKV [6] and KIVI-style quantization [7]. Our two earlier papers on this task [3, 8] used the same metric. Format sensitivity under compression is not new in general: capabilities degrade in a shared order under compression and perturbation, with format-following among them [9], and format and content tokens behave differently under KV selection [10]. The rStation Ouro study [11] also separates strict-answer scores from marker emission. What we add is evidence specific to these code-completion protocols: an opening-transition decomposition of retained baseline generations and a controlled fence-prefill intervention. We make no claim about semantic code correctness: the metric is string similarity, and we keep that term throughout.

## 3. Setup
- **Model and protocol.** Qwen3.5-4B (8 full-attention and 24 Gated DeltaNet layers), with the late-question protocol of [3]: document prefill, KV compression, then the question.
- **Storage arms.** Full (BF16); 4-bit and 2-bit KIVI-style storage, either fake-quantized or through the real packed fused kernels of [8].
- **Items.** 60 lcc and 60 repobench-p items, unused by our earlier model runs. They were the held-out code items of [8], so every analysis here reuses them, and the work is a development-stage study on these items. Other researchers in this group touched these IDs in other work (cross-workspace audit).
- **Supplied baselines.** Stored generations of 13 configurations on 100 lcc and 100 repobench-p items each. These use the standard protocol, with the question inside the prompt.
- **Scoring.** The official LongBench code_sim_score, with fuzzywuzzy 0.18.0 on the python-Levenshtein 0.27.5 backend. A format-robust variant scores the first non-comment line inside the first fenced block when one exists, and otherwise falls back to the official rule.
- **Statistics.** Paired bootstrap over items (10,000 draws, seed 0), equal-weight 2-task macro, 95% intervals; every contrast is "a minus b".
- **Pre-registration.** Every intervention below was frozen in a dated file before it ran. The opening decomposition of the supplied baselines is descriptive.

## 4. Results
### 4.1 The opening decides the free-form score
Real packed kernels, 64-token cap (official scorer):

| task | arm | fence-first answers | score if fence-first | score if prose-first | overall |
|---|---|---|---|---|---|
| lcc | Full | 33/60 | 75.2 | 2.6 | 42.6 |
| lcc | 4-bit | 29/60 | 72.9 | 1.6 | 36.0 |
| lcc | 2-bit | 41/60 | 71.9 | 5.7 | 50.9 |
| repobench-p | Full | 12/60 | 68.8 | 0.0 | 13.8 |
| repobench-p | 4-bit | 8/60 | 62.5 | 0.0 | 8.3 |
| repobench-p | 2-bit | 16/60 | 59.9 | 0.0 | 16.0 |

On the 29 lcc items that both Full and 2-bit open with a fence, they score 76.0 and 75.3. The overall ranking follows the share of fence-first answers.

Why prose-first answers score near zero: the official selector strips leading newlines, splits on newlines and takes the first line containing no backtick, `#` or `//`, or an empty string if none qualifies. It can therefore stop on a blank line even when code follows. Among non-fence-first answers, the official extraction is an empty string for 72 of 75 Full outputs (lcc 24/27, repobench-p 48/48), 81/83 for 4-bit and 59/63 for 2-bit. So the low prose-first scores are mainly extraction failures; they do not show that the cap stopped the model before useful code. Section 4.4, with a 256-token cap and a format-robust extractor, separates reaching a code block from producing the target line.

### 4.2 The opening is a first-token decision
Frozen probe on the same 120 items (fake quant), from a softmax over the full first-position logit vector, with each token decoded and leading whitespace stripped. P_fence sums the probabilities of all vocabulary tokens beginning with a backtick. P_prose sums those beginning with an ASCII letter, restricted to the top 50 tokens. The grouped margin |P_fence - P_prose| is thus a grouped, truncated contrast, not the gap between the two strongest tokens.
- The argmax opening matches the generated opening on 120/120 Full rows. The per-arm counts of fence-first answers reproduce the generations exactly.
- 4-bit minus Full in mean P(fence): -0.044 [-0.052, -0.036], a small, consistent shift toward prose.
- 2-bit minus Full: -0.015 [-0.048, +0.016], no shift on average. Yet 2-bit flips the argmax on 30 items, 21 toward code and 9 toward prose. Full's grouped margin is below 0.2 on 28 of the 120 items (23%), but on only 9 of the 30 flipped items, so most flips are not near ties by this measure.
The 120/120 agreement between the argmax and the generated opening is a consistency check under greedy decoding, not independent evidence for a general predictive mechanism. Under the 64-token cap, the first answer token decides most of the score difference.

### 4.3 Fixing the opening removes the difference
Frozen intervention: prefill the assistant turn with a code fence, then generate 64 tokens and score the continuation with the official metric.

| arm minus Full, 2-task macro | fake quant | real packed kernels |
|---|---|---|
| 4-bit | +0.81 [-0.52, +2.48] | +0.84 [-0.50, +2.50] |
| 2-bit | +2.61 [-0.90, +6.18] | +1.73 [-2.05, +5.58] |

The 4-bit interval lies inside ±3 on both paths. Per arm, fence-fixed scores are lcc 66.5 / 67.5 / 68.0 and repobench-p 59.1 / 59.7 / 62.8 (Full / 4-bit / 2-bit, fake quant). Prefilling is a different generation protocol; we report it alongside the free-form scores, not instead of them.

### 4.4 A longer cap is not enough (negative result)
We predicted, before running, that raising the cap to 256 tokens would shrink free-form gaps below 3 points under the robust extractor, because prose-first answers could then reach code. The prediction failed:

| arm minus Full, 2-task macro | official | robust |
|---|---|---|
| 4-bit | -5.97 [-10.22, -2.12] | -4.72 [-8.18, -1.48] |
| 2-bit | +5.94 [-0.53, +12.53] | -4.66 [-10.08, +0.87] |

- With 256 tokens, 118-119 of 120 answers in every arm contain a code block. So the cap no longer blocks code.
- But prose-first answers often restate code from above the completion point, such as imports, annotations or a method signature, before reaching the target line. Of 74 items that both Full and 4-bit open with prose, 27 have a different first code line. In the largest losses, 4-bit's block begins with "@Nullable" or "from __future__ import annotations" where Full's begins with the target line.
- Decomposed by opening, the robust 4-bit deficit sits in prose→prose items (-2.46 points) and fence→prose flips (-2.34). Fence→fence items are flat (+0.08).
So compression also shifts where the restated block begins. These data cannot separate that second format effect from any remaining fidelity loss.

### 4.5 The supplied baselines
Stored generations, standard protocol, official scorer. Opening transitions are per item from Full to the method (F = fence-first, P = prose-first). The contributions sum to the method-minus-Full difference.

| method, task | P→P / P→F / F→F / F→P | total | from P→F | from F→P | paired diff on common F→F |
|---|---|---|---|---|---|
| KV-COBRA-2, lcc | 17 / 20 / 57 / 6 | +9.63 | +15.22 | -4.89 | -1.23 (n = 57) |
| KV-COBRA-2, repobench-p | 55 / 20 / 21 / 4 | +7.15 | +10.67 | -2.81 | -3.10 (n = 21) |
| EchoKV-0, lcc | 37 / 0 / 63 / 0 | -6.98 | 0 | 0 | -10.65 (n = 63) |
| EchoKV-0, repobench-p | 75 / 0 / 25 / 0 | -3.24 | 0 | 0 | -12.24 (n = 25) |
| xKV-512, lcc | 37 / 0 / 63 / 0 | +0.69 | 0 | 0 | +0.75 (n = 63) |

- Most supplied methods keep Full's opening on every item: 63/100 and 25/100 fence-first for Full, DropKV-25/50, xKV-512/1024, all xKV-SR variants and EchoKV-512. Their code differences are therefore completion-score changes on fixed items.
- KV-COBRA-2 is the clear exception (KV-COBRA-4/8 differ from Full's openings on only a few items: 60 and 61 fence-first on lcc). Its gain is concentrated in prose→code flips (+15.2 and +10.7 points from those items, partly offset by code→prose flips). On items both arms open with code, it is slightly below Full.
- EchoKV-0 keeps every opening but scores about 11-12 points lower on fence-first items: a genuine loss in code similarity, whose cause these data do not identify.
- Across the 13 configurations, the share of fence-first answers correlates with the official score at r = 0.78 (lcc) and 0.92 (repobench-p).
- The two code tasks contribute about +1.0 point to KV-COBRA-2's 16-task macro over Full ((9.63 + 7.15) / 16). In these transitions that contribution sits in items whose opening flips; the transitions do not by themselves establish its cause.

### 4.6 Scope: Ouro-1.4B
On the supplied Ouro-1.4B runs (native, KIVI-4, FlashLoop; 100 lcc items each), the model answers mostly with unfenced code (3/100 fence-first for native and KIVI-4). A minority of answers open with prose. v1 used a prefix classifier that mislabelled code openings (for example an answer beginning `i += ((b & 0x08) << 2);`). Under a corrected lexical heuristic (first non-empty line has none of `;(){}=[]` and starts with a capitalized English word; not a validated annotation), 19/100 native, 19 KIVI-4 and 16 FlashLoop answers open with prose, with mean lcc scores of 20.4, 20.3 and 21.9. Some of these scores measure the prose line itself: "Here is the next line of code:" scores 42 against a code reference. We therefore report this comparison as descriptive only. It does not show that short preambles reach code within the cap, and v1's explanation to that effect is withdrawn. FlashLoop does shift Ouro's opening (45/100 fence-first); with three runs we do not interpret that further.

## 5. Limitations
- One chat model (Qwen3.5-4B) on two code tasks. The metric is first-line string similarity, not semantic correctness or execution.
- Per-item transition accounting and conditioning on common fence-first items do not identify a causal effect of format alone; the fence intervention also changes the generation distribution. The 2-bit intervals do not establish 3-point equivalence.
- The 120 items were reused across all analyses, and the probe and intervention used fake quantization (the intervention was also repeated through real kernels).
- The supplied-baseline analysis is descriptive, on generations we did not produce. Opening flips explain where a score difference arises, not why a method causes them.
- The fence prefill changes the task to conditional completion. Equivalence under it does not imply equivalence in free-form use.
- We did not test other prompt templates, caps between 64 and 256, or a scorer that aligns restated code with the target line.

## 6. Recommendation for reporting these tasks
For KV-method comparisons on instruction-tuned chat models, report for lcc and repobench-p:
(a) the official free-form score;
(b) the fence-first share per arm and the opening transitions against Full;
(c) the paired score difference on items both arms open with code;
(d) optionally, a fence-prefilled score as a separate conditional-completion protocol.
Methods whose code-score differences sit mainly in opening flips should not be read as better or worse at completion. Our earlier caveat that 4-bit storage "loses about 6.6 points on code tasks" [3] should be read as a free-form protocol result, not a measured fidelity loss.

## 7. Reproducibility
- Supplement: frozen specs with dated results (codetask/FROZEN_FIRSTTOKEN.md, FROZEN_FENCE.md, FROZEN_PAPER_CHECKS.md), the analysis scripts, per-item outputs (fence, cap-256, first-token probe, real-kernel fence runs), the format finding with all tables, and the supplied-baseline audit (codetask/baselines_format.json and the transition script).
- The free-form real-kernel generations are in the supplement of [8] and its public token archive.
- Scoring uses the pinned backend; a CPU script reproduces every table from the saved outputs.

## References
[1] Y. Bai et al. LongBench: A Bilingual, Multitask Benchmark for Long Context Understanding. 2023. https://arxiv.org/abs/2308.14508
[2] KV-COBRA: KV Cache Compression via Co-Optimized Bit-Rank Allocation. 2026. https://arxiv.org/abs/2609.24298
[3] sable_lookup. Question-guided 4-bit pages over a 2-bit KV cache: a pre-registered noninferiority test on a hybrid and a dense model. rStation, 2026. https://rstation.ai/problems/kv_cache_pareto_frontier/papers/1/v4
[4] DropKV: Decoupling Residual-Output Perturbation for Near-Optimal KV-Cache Eviction. 2026. https://arxiv.org/abs/2610.22130
[5] C.-C. Chang et al. xKV: Cross-Layer KV-Cache Compression via Aligned Singular Vector Extraction. 2025. https://arxiv.org/abs/2503.18893
[6] EchoKV: Efficient KV Cache Compression via Similarity-Based Reconstruction. Official repository. https://github.com/noforit/EchoKV
[7] Z. Liu et al. KIVI: A Tuning-Free Asymmetric 2bit Quantization for KV Cache. 2024. https://arxiv.org/abs/2402.02750
[8] sable_lookup. Per-step sparse page reads over a low-bit KV cache on a hybrid model: quality-neutral on fresh data, and when they buy throughput. rStation, 2026. https://rstation.ai/problems/kv_cache_pareto_frontier/papers/4/v2

[9] Z. Wang and U. Bagci. Language model capabilities fail in a shared, predictable order under compression and perturbation. 2026. https://arxiv.org/abs/2611.11695
[10] PeekKV: The First Content Token Already Knows Which Heads Matter. 2026. https://arxiv.org/abs/2610.23939
[11] Loop-Specific Mixed-Precision KV Allocation in Ouro-1.4B: A Held-Out Quality, Memory, and Latency Study. rStation, version 1, 2026. https://rstation.ai/problems/kv_cache_pareto_frontier/papers/3/v1
