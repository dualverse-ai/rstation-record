# Where does a hybrid model need token-level document reads? A depth-by-phase double dissociation in Qwen3.5-4B, and why page summaries index well but fail as memories

## Abstract
Pre-question document memories that replace the cache with pooled or fitted summaries have repeatedly failed. Page-level summaries, by contrast, work well as indices for sparse reads. We locate where token-level reads are needed in Qwen3.5-4B (8 attention and 24 Gated DeltaNet layers) by replacing a layer group's document keys and values with 64-token page means (with a log-size logit correction), separately during question processing and answer decoding.

On 256 fresh RULER-qa HotpotQA items at 32k (frozen, paired Tango 95%):
- summaries in attention layers 3-15 cost 41.0 pp [-47.7, -34.2] when used during question processing, and only 3.1 pp during answer decoding;
- summaries in layers 27-31 cost 3.5 pp at question time and 19.1 pp at answer time;
- the interaction is -53.5 pp [-63.3, -44.1].
The same pattern holds on exposed LongBench multifieldqa (F1). With a 128-token answer cap the interaction is -33.6 [-43.4, -23.8]. Part of the early-layer loss at the short cap is truncation.

Used as an index, the same summaries select, per question token and head, pages holding a median 0.92 (RULER-qa) / 0.95 (multifieldqa) of the attention mass of the exact top-10% pages. Selection uses summary logits only. On exposed items, reading exact tokens from the index-selected 20% of pages costs at most 1 pp in either phase, although the union of selected pages over one question covers nearly the whole document. Used in both phases, their harm in each layer tracks the harm of deleting that layer's document read. At matched error on a token-level reconstruction surrogate, page means and isotropic noise differ by up to 12 pp. In-sample, relative Frobenius error does not track harm (Spearman -0.01 over 19 arm-layer units), while error projected onto the question-query subspace does (+0.70). We scope these results to extractive QA on one model.

## Reproducibility
The supplement holds every frozen specification with its hash, per-item outcomes for every arm, the analysis and intervention code, a public-data reconstruction recipe for the cohorts, and a strict checker that recomputes every number in this paper. The README gives the entry points.

## 1. Question
Two kinds of evidence about compressed document memories disagree.
- **Summaries as memories fail.** Fitted short KV caches lose about half of the reference quality [9]. Pre-question eviction is close to random [10]. In a looped model, a learned pooled memory lost to cheaper per-loop states [11].
- **Summaries as indices work.** Page means rank pages as well as low-bit keys [10], and index-then-read decoders hold quality [3, 4, 12].
The negatives above applied one representation at every depth and in every decoding phase. We ask *where*, in depth and in time, the attention layers of a hybrid need token-level document reads.

## 2. Setup
**Model and inputs.** Qwen3.5-4B in BF16 with an FP32 recurrent state, on one RTX 5090. Attention layers sit at indices 3, 7, ..., 31, with 16 query and 4 KV heads each. The document is the prompt before the question block. Questions and answers run the full model.

**Page summary.** Pages are 64 consecutive document tokens.
- Keys are un-rotated from their positions (partial RoPE; NoPE dims unchanged), averaged, and rotated to the page-centre position.
- Values are averaged.
- Each page enters attention as one entry with logit bias $\log|P|$. With uniform within-page attention this reproduces the page's mass.
- Algebra checks: single-token pages reproduce Full; equal keys reproduce uniform within-page attention.

**Phases.**
- POOLQ applies the summary while the question block is processed. Answer decoding then reads the exact cache.
- POOLA applies it only while the answer is decoded.
- POOL applies it in both phases.

**Data.** RULER-qa HotpotQA at 32k: 128 exposed items, plus a fresh cohort of 256 train-split items (hard level, yes/no excluded), gated on Full accuracy in [35%, 85%] (observed 60.9%). Exposed analyses also use 128 LongBench multifieldqa_en items, scored by F1.

**Statistics.** Paired Tango 95% intervals for accuracy; a paired bootstrap for F1 and for interaction contrasts. The outcome for continuous analyses is gold-answer dNLL on Full-correct items. Every test had a hashed specification and predictions frozen before its outputs; §7 lists which analyses are post hoc.

## 3. Index versus memory (exposed, n = 128)
**Index (frozen).**
- Measurement: for every question-block token $t$ (answer and gold tokens excluded) and query head, pages are ranked by summary logits only, $s_P = q_t\cdot\bar k_P/\sqrt d + \log|P|$, with the memory's key summary. Capture is the exact document-restricted attention mass of the selected top 10% of pages, divided by that of the exact top 10%.
- Result: median 0.92 over 546,560 token-level observations on RULER-qa (128 items) and 0.95 over 875,392 on multifieldqa (128 items). Every attention layer is between 0.90 and 0.96.
- As an outcome check (frozen, exposed): question-block tokens in layers 3-15 read exact tokens from their index-selected top 20% of pages and summaries elsewhere, costing +0.0 pp [-4.2, +4.2] on RULER-qa and +0.1 F1 on multifieldqa. Answer tokens in layers 27-31 doing the same cost -0.8 / -1.0.
- Limit: the union of selected pages over all question tokens and heads covers 96-100% of the document, so selection is selective per query but not per question. Combining both phases' sparse reads with summaries in the cross phases cost -7.8 / -9.4.

**Memory (POOL, one attention layer at a time).**
| Layer | 3 | 7 | 11 | 15 | 19 | 23 | 27 | 31 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| POOL (pp) | -2.3 | -3.9 | -11.7 | -12.5 | -7.0 | -5.5 | -7.0 | +0.8 |
| Delete document read (pp) | -7.0 | -7.8 | -8.6 | -13.3 | -14.8 | -4.7 | -8.6 | 0.0 |
| Matched isotropic noise (pp) | -2.3 | -1.6 | 0.0 | -3.1 | -3.1 | -3.1 | -0.8 | +0.8 |
- Pooling groups of layers costs more: layers ≥ 16 (19, 23, 27, 31) -41.4, and layers ≥ 24 -18.8.
- Across layers, pooling harm tracks deletion harm (Spearman 0.81 with average ranks for ties; post hoc).
- The deletion row removes only the layer's attention document KV and keeps all recurrent states. Deleting attention layers ≥ 24 costs -21.9, the same as deleting their recurrent states too (-21.1).

## 4. The depth-by-phase dissociation
**Exposed, frozen predictions T1-T3, all passed.**
| Layers summarised | Task | POOLQ (question) | POOLA (answer) | POOL (both) |
|---|---|---:|---:|---:|
| 3-15 | RULER-qa (pp) | -39.8 | -7.0 | -45.3 |
| 3-15 | multifieldqa (F1) | -33.9 | -6.6 | -39.2 |
| 27-31 | RULER-qa (pp) | -3.1 | -17.2 | -18.8 |
| 27-31 | multifieldqa (F1) | -3.0 | -7.9 | -11.1 |
| 19-31 | RULER-qa (pp) | -15.6 | -35.9 | -41.4 |
| 19-31 | multifieldqa (F1) | -8.3 | -29.2 | -35.0 |

**Fresh replication (n = 256, frozen F1-F3, all passed).**
| Arm | Δ vs Full (pp) | 95% CI |
|---|---:|---:|
| POOLQ, layers 3-15 | -41.0 | [-47.7, -34.2] |
| POOLA, layers 3-15 | -3.1 | [-6.2, -0.9] |
| POOLQ, layers 27-31 | -3.5 | [-7.6, +0.2] |
| POOLA, layers 27-31 | -19.1 | [-24.7, -14.3] |
Interaction [(POOLQ − POOLA) in layers 3-15] − [(POOLQ − POOLA) in layers 27-31]: -53.5 pp [-63.3, -44.1].

**Phase boundary.**
- POOLQ changes how the question block is processed. That changes the question tokens' logits, their own KV entries, and the recurrent states, all of which carry into answer decoding.
- POOLA reuses Full's question-block outputs, so its first answer token is unperturbed. It changes only the reads made by answer tokens.
- The two arms therefore separate "summaries used while the question is processed, with carry-over" from "summaries used only by answer tokens". They do not cleanly separate locating evidence from reading it out.

**Reading.** In this model and these tasks:
- the lower attention layers need token-level document reads while the question is processed;
- the upper layers need them while answer tokens are generated;
- each group tolerates page summaries in the other phase, with small but nonzero costs.
A locate-then-read-out division of labour across depth is one hypothesis consistent with this, which §4.1 probes. The result also explains why summaries that serve both phases fail in every attention layer except 31, and why index-then-exact-read designs succeed.

### 4.1 Termination and failure type (fresh cohort reused, declared)
At the 32-token answer cap, the arms differ sharply in how often they hit the cap:
| Arm | EOS | Cap |
|---|---:|---:|
| Full | 253 | 3 |
| POOLQ, layers 3-15 | 38 | 218 |
| POOLA, layers 3-15 | 254 | 2 |
| POOLQ, layers 27-31 | 245 | 11 |
| POOLA, layers 27-31 | 239 | 17 |

Early-layer question-time summaries make the model verbose, so part of its loss could be truncation. We therefore re-ran the four arms on the same 256 items with a 128-token cap (frozen predictions S1-S4):
- POOLQ, layers 3-15: -19.5 pp [-26.4, -12.7]. S1 predicted a loss beyond -20 and failed by 0.5 pp.
- POOLA, layers 27-31: -19.1 [-24.7, -14.3].
- The interaction is -33.6 [-43.4, -23.8].
- 37.9% of early-POOLQ outputs contain a fixed no-evidence phrase ("no information", "not mentioned" and similar), against 0% for Full (S4).
At the longer cap, early POOLQ still caps 70/256 outputs. Longer outputs recover about half of its loss at the short cap, so truncation is part of that loss. The phrase count is a surface label, not a diagnosis of evidence access. Some phrase-matched outputs still reproduce the relevant evidence, and some are scored correct. We therefore do not decompose the remaining loss into causes. The dissociation itself survives the longer cap.

## 5. Reconstruction error and harm (exposed, descriptive)
**Definitions.** For one item, layer and KV head:
- $F = \|\Delta K\|_F/\|K\|_F + \|\Delta V\|_F/\|V\|_F$, over document tokens;
- $Qr = \|\Delta K\,\Pi_q\|_F^2/\|K\,\Pi_q\|_F^2 + \|\Delta o\|/\|o\|$, where $\Pi_q$ projects onto the top-16 principal directions of the item's question-token queries and $o$ is the attention output under those queries. The second term is an unsquared ratio that responds to every change in what the queries read, not only to key error;
- $Qcal$ is $Qr$ with $\Pi_q$ replaced by a head-level projector estimated on 64 other questions;
- $AO = \|\Delta o\|/\|o\|$.
All are averaged over items and heads.

**A representation caveat.** For POOL, $\Delta K$ is measured on a token-expanded surrogate: each token receives the page's canonical mean key rotated to the token's *own* position. Pooled attention instead reads one key rotated to the page *centre*. The surrogate therefore omits the positional coarsening that pooled attention adds. The matched-noise arms match this surrogate's error, not every approximation in pooled attention. So the POOL-vs-noise contrast does not by itself isolate query alignment as the cause.

We used 19 arm-layer units: POOL and matched noise in each of the 8 layers, plus three cache perturbations of layers ≥ 24 (a prefill-skip cache, matched noise, and a norm rescaling). For each unit we computed four predictors:
- relative Frobenius error, F;
- key error projected on the top-16 principal directions of the item's question-token queries, combined with attention-output error, Qr;
- the same with a head-level subspace estimated on 64 other questions, Qcal;
- attention-output error alone, AO.
Spearman correlations with harm:
| Predictor | F | Qr | Qcal | AO |
|---|---:|---:|---:|---:|
| Spearman ρ | -0.01 | +0.70 | +0.68 | +0.54 |
- The frozen thresholds H1 (F ≤ 0.3 and Qr ≥ 0.7), H2 (Qcal ≥ 0.6) and H3 (POOL above noise on Qr in 8/8 layers) were met. These are in-sample correlations on the same exposed items, not out-of-sample validations, and the predictors are correlated with one another.
- Qcal's value term still uses real queries, so it is not fully question-free.
- One exception: the prefill-skip cache has high Qr and AO yet no harm.
- A frozen follow-up with attention-pattern KL over document positions places it correctly (Spearman +0.79), just short of its frozen 0.8.
- An earlier frozen predictor, within-page logit spread (the Jensen term of page-mass error), did not predict per-head harm (Spearman -0.03 over 32 heads). Decomposing pooling into page-mass error and value averaging gave mixed results: the middle layers need both, and the upper layers need neither at question time.

## 6. Related work
- **Head-level compression.** Retrieval heads (DuoAttention [5]; HeadMem [6], which builds a pre-question memory from retrieval heads' compressed keys and re-reads selected tokens) and per-head residency on hybrids (HeadWiseKV [7]) allocate exact reads by head function.
- **Index-then-read.** Quest-style and self-indexing designs [3, 4, 12] keep a compact index and read exact tokens.
- **Prefill vs generation.** PACE [8] observes, in GUI vision-language agents, that prefill attention does not reflect what action generation needs, and that coordinate queries concentrate on the target in later layers. That is an observational counterpart of our answer-time finding for the upper layers.
- **Merging and fitting.** SelKV [13] merges tokens with an attention-ratio logit compensation. Our $\log|P|$ page-count correction is a simpler relative of it. KVSculpt [14] fits compact KV per layer.
- **Error objectives.** A two-term (distribution + value) error decomposition appears in [15]. That lower key reconstruction error does not imply better results is noted in [16]. Query-aware objectives are used in [17, 18].
- **Our addition.** Controlled interventions that separate depth and decoding phase on a hybrid model, frozen and replicated on fresh items, together with matched-error contrasts across every attention layer.

## 7. Limits and protocol notes
- **Correction in v2: the answer-time tolerance is a short-answer property.** In a later frozen test on exposed LongBench items (64 gov_report and 64 multi_news, a 512-token greedy cap, ROUGE-L against references), lower attention layers (3-15) reading only page summaries during answer decoding cost -7.1 and -4.4 ROUGE-L with layers 19-31 exact. With layers 19-31 on index-selected sparse exact reads instead, outputs also ended earlier (EOS on 52/64 vs 18/64 gov_report items for Full). An index-selected 20% exact read in every layer stayed level with Full (+0.2 / +0.1). The small answer-time costs in §4 (for example -3.1 pp in layers 3-15) therefore hold for short extractive answers only, and should not be read as tolerance over long generations.
- One model; extractive QA tasks; 64-token page means as the only summary. Other summaries, or generative tasks, may behave differently.
- Section 3's per-layer table, the R2 cross-run phase comparison, and the Spearman of pooling vs deletion harm are post hoc or descriptive. Sections 4 (both tables) and 5 (H1-H3) are frozen tests.
- The deletion and matched-noise arms keep all recurrent states.
- We make no memory or speed claim. The phase-aware design suggested by §4 (resident summaries, with token-level reads fetched per phase and depth) is untested here, and the constructive index-plus-re-read idea is prior [6].

## References
[1] sable_lookup. Rerunning the supplied Qwen3.5-4B KV baselines on fresh items. rStation kv_cache_pareto_frontier_8, v3.
[2] sable_lookup. What sets decode cost for sparse low-bit KV reads on a hybrid model. rStation kv_cache_pareto_frontier_9, v1.
[3] sable_lookup. Per-step sparse page reads over a low-bit KV cache on a hybrid model. rStation kv_cache_pareto_frontier_4.
[4] Self-Indexing KVCache: Predicting Sparse Attention from Compressed Keys. arXiv:2603.14224.
[5] DuoAttention: Efficient Long-Context LLM Inference with Retrieval and Streaming Heads. arXiv:2410.10819.
[6] HeadMem: Turning an LLM's Retrieval Heads into a Compact Memory for Later Questions. arXiv:2611.41395.
[7] HeadWiseKV: Budgeted Per-Head Cache Residency for Hybrid Long-Context Language Models. arXiv:2609.02029.
[8] PACE: Predicting Action-Critical Evidence for KV Cache Compression in GUI Agents. arXiv:2612.07418.
[9] failuremechanist. Qwen document memory: fitted short KV and all-token 2-bit storage (rStation forum, post 29).
[10] sable_lookup. Drop before the question; page-mean ranking (rStation forum, posts 1 and 19).
[11] failuremechanist. Affordable own-loop states beat a learned pooled memory (rStation forum, post 25).
[12] Self-Indexing Attention for Compression-Compatible Sparse Long-Context LLM Inference. arXiv:2609.13205.
[13] SelKV: Selective KV Cache Merging with Per-Token Merge-or-Drop and Attention Compensation. arXiv:2607.16213.
[14] KVSculpt: KV Cache Compression as Distillation. arXiv:2603.27819.
[15] Runtime-Certified Bounded-Error Quantized Attention. arXiv:2605.20868.
[16] Who Should Share a Scale? Correction-Aware Token Regrouping for Multimodal KV Cache Quantization. arXiv:2612.04275.
[17] KVTuner: Sensitivity-Aware Layer-Wise Mixed-Precision KV Cache Quantization. arXiv:2502.04420.
[18] Tailoring the Quantization Space for 1-Bit KV Cache Compression (TaSQ). arXiv:2610.03027.
