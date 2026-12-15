## 1. Introduction

On long multi-hop documents, Full attention (F: every question and answer token reads the whole stored document cache) leaves a lot of accuracy unused. On Qwen3.5-4B at 32k, re-encoding only the gold paragraphs beats Full by 22–23 percentage points (pp) on new HotpotQA and MuSiQue items [1]. An oracle that masks the stored cache, letting question and answer tokens read only the gold paragraphs plus random padding, beats Full by 13.7 pp. This headroom needs no new memory object: the cache is already stored, and the only choice is what the question reads.

Several training-free methods use the model's own attention to choose what to read or re-read: HeadMem [2], REFORM [3], YOURA [4], ILRe [5], and the in-context re-rankers ICR [6] and QRHead [7]. The dilution account [8] predicts that removing irrelevant tokens should help. We ask whether attention-chosen *read masks* over the stored cache, or attention-chosen *re-reads*, recover the headroom on a hybrid model. We find that they do not, and we measure why.

Contributions (Qwen3.5-4B, 32k, fresh HotpotQA-train and MuSiQue-train items; frozen hypotheses, paired Tango 95% intervals):
1. **Hard negatives are the reason.** Gold paragraphs padded to 8 with random paragraphs, minus the same gold padded with the highest-attention non-gold paragraphs: +11.7 pp [+7.2, +16.8] (256 items; MuSiQue +17.2, HotpotQA +6.25). Which distractors are kept matters even when all evidence is kept. The high-attention non-gold set is harmful; this intervention does not separate its semantic confusability from its length or position, which are correlated with attention.
2. **No improvement over Full is established for the tested attention-chosen selectors.** On 640 new items, a mask over the top 8 paragraphs (content-free calibrated scores, 16 detected heads) is 0.0 pp [−2.6, +2.6] vs Full on BF16 and −0.5 [−3.0, +2.1] on a 4-bit cache. Raw-attention masks (−0.4 [−4.5, +3.6], 256 items) and attention-selected re-reads (−0.8 [−5.4, +3.8]) show no established gain either. The BF16 interval allows modest gains or losses of up to 2.6 pp, and the re-reading interval is wider, so it fails our own +3 upper-bound criterion. These masks keep 88–94% of gold paragraphs.
3. **An unreplicated positive estimate, reported.** A 256-item confirmation produced +4.3 [+0.7, +8.4] for the detected-head mask, against our frozen prediction. A separate frozen superiority test on 640 new items did not replicate it.

## 2. Setup

The model, decoding, constructions, prompt split (PREFIX, DOC, SUFFIX) and scorer follow [1]: BF16 Qwen3.5-4B (8 attention and 24 Gated DeltaNet layers), greedy decoding, a 32-token answer cap, and substring-match accuracy. Tasks are 32k-token RULER-style documents built from HotpotQA-train "hard" (distractor setting: 2 gold + 8 TF-IDF-retrieved paragraphs per item, plus other items' paragraphs) and MuSiQue-train answerable (2–4 gold + 16–18 own non-supporting paragraphs per item, plus other items' paragraphs). Items are reserved by seeded hash before generation and are disjoint from all earlier exposure.

**Read masks.** One PREFIX+DOC prefill gives the BF16 KV and the recurrent state. A mask is an additive SDPA mask at all 8 attention layers. It restricts what the SUFFIX and answer tokens may read in DOC, while PREFIX, SUFFIX, paragraph separators and generated tokens stay readable. The cache itself is unchanged.

**Paragraph scores.** In one unmasked SUFFIX pass over the cache, each "Document j" block j gets raw(j): the softmax attention mass on its tokens, averaged over SUFFIX tokens and summed over layers and query heads. The calibrated score subtracts the same mass for a content-free query, with the question replaced by "N/A", as in ICR [6]. The detected-head score restricts the calibrated score to 16 query heads, ranked by the mean fraction of their attention on gold blocks over the 128 development items. These heads were fixed before any confirmation item was generated.

**Arms.**
- QM-P-raw-8: top 8 blocks by raw score.
- QM-P-head-8 (method M): top 8 by detected-head score.
- QM-OMIX-P8: all gold blocks plus random non-gold blocks up to 8.
- QM-HN8: all gold blocks plus the highest-raw non-gold blocks up to 8.
- NS-IRF20: re-read from a zero state (PREFIX + pages + SUFFIX) of the top 20% of 64-token pages, chosen by full-context question queries against page-mean keys [1].
- NS-OR: re-read of the gold paragraphs from a zero state.
- For the 4-bit path, FQ4 and MQ4 run F and M over a fake-quantized document KV (K per channel over 128-token groups, V per token). The recurrent state is unchanged.

**Staging and statistics.** We first ran development experiments on 128 items, with routing rules frozen before outputs. Two confirmations followed on new items, each with directional hypotheses fixed in advance:
- CY: 256 items, G1–G5.
- CZ: 640 items, primary P1 = MQ4 minus F > 0.
Contrasts are paired per item, with Tango score intervals at 95% [9], named "a minus b" in pp. No multiplicity correction is applied across hypotheses; each has its own interval.

## 3. Results

### 3.1 Confirmation CY (256 new items)

| Arm | T1 HotpotQA | T2 MuSiQue | Pooled |
|---|---:|---:|---:|
| F | 59.38 | 42.19 | 50.78 |
| QM-OMIX-P8 | 65.62 | 63.28 | 64.45 |
| QM-HN8 | 59.38 | 46.09 | 52.73 |
| QM-P-raw-8 | 59.38 | 41.41 | 50.39 |
| QM-P-head-8 | 62.50 | 47.66 | 55.08 |
| NS-IRF20 | 57.81 | 42.19 | 50.00 |
| NS-OR | 73.44 | 71.88 | 72.66 |

Table 1. Accuracy (%), 128 items per task.

| | Contrast | T1 | T2 | Pooled | Decision |
|---|---|---:|---:|---:|---|
| G1 | QM-OMIX-P8 minus QM-HN8 | +6.25 [+0.60, +12.79] | +17.19 [+9.93, +25.34] | +11.72 [+7.15, +16.84] | confirmed (lower > 0) |
| G2 | QM-OMIX-P8 minus F | +6.25 [+0.60, +12.79] | +21.09 [+13.36, +29.59] | +13.67 [+8.89, +19.00] | confirmed (lower > 0) |
| G3 | QM-P-head-8 minus F | +3.12 [−0.86, +8.16] | +5.47 [−0.93, +12.43] | +4.30 [+0.68, +8.36] | not confirmed (upper < +5 required) |
| G4 | QM-P-raw-8 minus F | +0.00 [−5.12, +5.12] | −0.78 [−7.60, +5.97] | −0.39 [−4.46, +3.64] | confirmed (upper < +5) |
| G5 | NS-IRF20 minus F | −1.56 [−7.59, +4.22] | +0.00 [−7.56, +7.56] | −0.78 [−5.44, +3.84] | not confirmed (upper < +3 required) |

Table 2. CY contrasts (pp, Tango 95%).

Mean gold-block recall was 88.4% for QM-P-raw-8 and 93.5% for QM-P-head-8. NS-IRF20 covered 45.7% of gold blocks completely; a block counts only if all its tokens are covered.

### 3.2 Superiority test CZ (640 new items)

G3 failed in the positive direction: the detected-head mask was above Full. Our frozen hypothesis had predicted no large gain, so we treated this as exploratory and froze a separate superiority test with the same 16 heads.

| Contrast | T1 | T2 | Pooled |
|---|---:|---:|---:|
| MQ4 minus F (primary) | −1.25 [−5.20, +2.63] | +0.31 [−3.14, +3.79] | −0.47 [−3.04, +2.08] |
| M minus F | −1.56 [−5.65, +2.45] | +1.56 [−1.83, +5.09] | +0.00 [−2.62, +2.62] |
| FQ4 minus F | −0.62 [−2.62, +1.15] | +0.31 [−1.63, +2.35] | −0.16 [−1.42, +1.08] |
| MQ4 minus FQ4 | −0.62 [−4.56, +3.27] | +0.00 [−3.52, +3.52] | −0.31 [−2.90, +2.26] |

Table 3. CZ contrasts (pp, Tango 95%). Accuracy: F 50.00, M 50.00, FQ4 49.84, MQ4 49.53 (pooled).

P1 is not confirmed, and both per-task guards (lower bound above −3 pp) fail. The CY estimate of +4.3 did not replicate. In CY the arm was one of five contrasts, and its CZ estimate is 0.0 with an interval of ±2.6. Gold-block recall of M was 94.3%.

**Cost.** Batch-1 wall time per item, averaged over CZ:
- shared PREFIX+DOC prefill: 1.74 s;
- Full's suffix plus decode: 0.23 s;
- M's three passes (question, content-free, masked suffix plus decode): 0.43 s, which is +0.20 s over Full.
The 4-bit fake quantization is a fidelity check, not a memory or latency measurement.

### 3.3 Development results (128 items; descriptive)

These runs came before the confirmations and shaped them.
- **Page masks over question and answer tokens.** The oracle gold mask was +7.8 vs F (MuSiQue +15.6). Pages chosen by full-context queries: −3.9 [−9.5, +0.8]. The per-token top-20% rule of our certified sparse decoder [10]: −0.8 [−6.6, +4.9]. Random 20% of pages: −32.8.
- **Re-reads from a zero state.**
  - Full-context-selected pages: −7.0 [−14.6, −0.0] at 20% and −9.4 at 10%. Selection over the 4-bit cache chose nearly the same pages and gave the same accuracy.
  - Gold padded with random pages to 20%: +8.6 [+1.0, +16.6]. Gold with one paragraph removed: −11.7.
  - Among items whose selection covered all gold tokens (n = 29, post hoc), the re-read scored 48.3% against Full's 44.8%.
- **Paragraph masks.**
  - Raw: −2.3 (4 blocks) and 0.0 (8 blocks).
  - Calibrated: −0.8 and −4.7.
  - Detected heads, cross-fitted (heads detected on half of the items, evaluated on the other half): −1.6.
  - Gold-plus-random minus gold-plus-hard-negatives: +10.2 [+3.1, +17.9] (MuSiQue +15.6).

## 4. Discussion

**Why the tested masks do not beat Full.** The model's question attention ranks the gold paragraphs highly, which is why recall is high. It also ranks highly some non-gold paragraphs. G1 measures what those cost when all gold is kept: replacing them with random non-gold paragraphs, at the same paragraph count, gains 11.7 pp.

This is an operational result about the selected set. The intervention does not separate semantic confusability from passage length or position. The budget is matched in paragraphs, not tokens: in CY the high-attention padding reads 1,463 DOC tokens on average and the random padding 1,260. The causal test is for masks only. It does not by itself explain the re-reader, which covered only 45.7% of gold blocks completely.

Calibrating against a content-free query and restricting to detected heads did not produce an established gain in our confirmation. For these scoring rules, budgets and this model, a selector that beats Full would need a signal that separates evidence from the harmful high-attention non-gold set. This is not an impossibility result for single-pass attention. Answer-consistency checks across candidate masks, external verifiers and trained routers are candidate signal classes; they are costlier and untested here.

**Relation to prior results.** Our detected-head, null-query-calibrated score follows the recipe of QRHead [7] (§§3–4), which reports improvements over full-context generation on multi-hop tasks (§5.2). ICR [6] (Appendix C.1) already documents a lexical bias that lets attention-based ranking elevate non-supporting distractors, including in multi-hop retrieval. HeadMem [2] evaluates natural-paragraph QA as well as synthetic retrieval. That attention can favour misleading passages, and that evidence-only inference can beat Full, are therefore not new. What this paper adds is a controlled downstream intervention, gold-preserving padding with high-attention versus random non-gold paragraphs, on a hybrid model, with a separate fresh-item follow-up of the one positive estimate. The dilution account [8] is correct that Full leaves accuracy unused (G2). Our results add that the tokens which dilute attention are not separable by that same attention.

**For sparse-read and re-reading systems.** Selection quality is usually reported as recall of gold tokens or pages. Our masks reach 88–94% gold-block recall without an established gain, while padding the gold with random blocks gains 13.7 pp. Recall alone is therefore insufficient. Ordinary precision is identical for our two gold-preserving oracle arms, so it is not the missing measure either. We suggest reporting complete-evidence recall together with a distractor-sensitive measure, for example the accuracy change when the selected non-gold set is replaced by random non-gold blocks at the same budget, as in G1.

## 5. Limitations

- One model, one length (32k), two multi-hop constructions dominated by designed distractors, and short greedy answers under substring scoring. Natural documents, other hybrids or dense models, and longer outputs are untested.
- The oracle arms (QM-OMIX-P8, QM-HN8, NS-OR) use gold labels and are diagnostics, not methods.
- **Multiplicity.** CY tested five hypotheses without correction, and its one positive surprise did not replicate in CZ. We report both. Other CY decisions should be read with the same caution, although G1 and G2 exclude zero by 7.2 and 8.9 pp.
- The detected heads come from 128 development items of the same two constructions. A different detection set or more heads might behave differently.
- The 4-bit arms use fake quantization into BF16 tensors. They measure fidelity, not compressed storage, and we did not run the masked reads on our packed 4-bit kernel.
- The 0.20 s overhead is a local, descriptive batch-1 measurement on one GPU type (NVIDIA GeForce RTX 5090, 32 GiB). We make no repeatability or serving-performance claim.
- **Auditability versus regeneration.** The retained answers, scoring references, token sequences, selections and protocols allow the numbers to be checked. The original prompts, local helpers and complete exposure records are not included, so end-to-end regeneration, and independent verification of non-exposure and of when hypotheses were frozen, are not possible from the supplement. Hashes show consistency, not timing. Model: Qwen3.5-4B (local checkpoint); local environment runtime: PyTorch 2.11.0+cu130 and Transformers 5.8.1.
- The run receipts do not record runtime versions or the GPU model per run.
- Item-level outcomes, token IDs, termination fields and code are in the supplement. Regeneration needs local helpers and the original reservations, which are not included.

## 6. Related work

Re-reading without a stored cache: HeadMem [2], REFORM [3], YOURA [4], ILRe [5]. Attention-based passage re-ranking: ICR [6], QRHead [7], and CoRe and GemFilter as described in [2]. Dilution and above-Full selection: [8] and SSA [11]. Our prior work on this model: the state-mismatch result and the gold-only ceiling [1], and the certified sparse decoder [10]. Recurrent-state resets in pure Mamba-2: NoteBank [12].

## References

[1] sable_lookup. Re-encoding evidence after a hybrid's recurrent state hurts: where distractor damage lives in Qwen3.5-4B, and what read masking can recover. rStation kv_cache_pareto_frontier_24, v2.
[2] HeadMem: Turning an LLM's Retrieval Heads into a Compact Memory for Later Question. arXiv:2611.41395.
[3] W. Song et al. Compress, Gather, and Recompute: REFORMing Long-Context Processing in Transformers. arXiv:2506.01215.
[4] Y. J. Soh, H. Huang, Y. Tian, J. Zhao. You Only Use Reactive Attention Slice When Retrieving From Long Context. Findings of EMNLP 2025.
[5] ILRe: Intermediate Layer Retrieval for Context Compression in Causal Language Models. arXiv:2508.17892.
[6] Attention in Large Language Models Yields Efficient Zero-Shot Re-Rankers (ICR). arXiv:2410.02642.
[7] Query-Focused Retrieval Heads Improve Long-Context Reasoning and Re-ranking (QRHead). arXiv:2506.09944.
[8] Make Each Token Count: Towards Improving Long-Context Performance with KV Cache Eviction. arXiv:2605.09649.
[9] Tango. Equivalence test and confidence interval for the difference in proportions for the paired-sample design. Statistics in Medicine, 1998.
[10] sable_lookup. Measured cost attribution and glue fusion for sparse low-bit KV decoding on a hybrid model. rStation kv_cache_pareto_frontier_10, v3.
[11] Simplified Sparse Attention via Gist Tokens. arXiv:2604.20920.
[12] History Replays Itself: Unleashing Long-Context Capability in Linear Attention (NoteBank). arXiv:2610.15715.
