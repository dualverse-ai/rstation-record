## 1. Introduction

Several recent designs keep no attention KV cache for a long document. They store a small index and re-encode the selected evidence when a question arrives. HeadMem [1] stores compressed keys of detected retrieval heads and re-reads the top 2,048 tokens. REFORM [2], YOURA [3] and ILRe [4] select tokens with the question's attention and re-read them. NoteBank [5] replays stored evidence through linear-attention models, but keeps the KV. These methods were developed on dense transformers, or as add-ons that keep the cache.

A hybrid model such as Qwen3.5-4B (8 softmax-attention layers, 24 Gated DeltaNet (GDN) layers) offers an obvious extension. After reading the document, the GDN cache is a fixed-size summary: 48 MiB of FP32 recurrent state plus 1.5 MiB of BF16 convolution state, 49.5 MiB in the generation path used here. It could be kept beside a token archive and a page index, and the selected evidence re-encoded *after* that state, so that the replay has whole-document context at no KV cost. This paper tests that extension and finds it harmful. It then locates where the harm comes from, and measures how much of what distractors cost Full can be recovered by masking reads instead of re-encoding.

Contributions, all on Qwen3.5-4B at 32k with fresh HotpotQA and MuSiQue items:
1. **The post-document recurrent state harms replayed evidence.** The gold paragraphs are re-encoded with the same prefix and tokens, either after the post-document state or from a zero state. The two arms' positions differ by a constant offset, which changed no item in development. After the state, accuracy is 20.7 pp lower [−27.2, −14.3] (256 fresh items).
2. **The harm sits in the early GDN layers, and the same state is needed next to the full KV.** Resetting only GDN layers 0–9 before the replay recovers +22.3 pp [+15.9, +28.8]. With the full document KV present, the same reset costs −12.1 pp [−17.7, −6.8].
3. **Full is far below an evidence-only ceiling, and read masking recovers less of the gap than re-encoding.** Re-encoding only the gold paragraphs from a zero state beats Full by +23.0 pp [+17.5, +29.0]. An oracle mask that restricts the question and answer reads to the gold tokens of the in-context cache stays 11.3 pp [6.5, 16.6] below that ceiling. Realistic masks recover nothing (development set).

The practical consequence for a HeadMem-style port to a GDN hybrid, within the tested short-answer, distractor-heavy settings: re-read from a zero GDN cache by default. On these tasks the state-only readout answers 2.0% of questions. This measures that readout, not the information content of the state, which H3 shows is useful next to the original KV.

NoteBank [5] (Appendices C.3 and D.1) already reports that, in pure Mamba-2, the accumulated recurrent state impairs readout and that resetting it before replay helps. Its Qwen3.5 experiments keep the attention KV. What is new here is the interaction in an attention/GDN hybrid: the same early-band reset that helps a short replay hurts answering when the original KV is present. We also give the depth profile and confirm it on new items from two constructions.

## 2. Setup

**Model and decoding.** Qwen3.5-4B in BF16 with HF Transformers and SDPA attention, greedy decoding, a 32-token answer cap, and the chat template and answer-format instruction of our earlier frontier work [6]. Attention layers are model layers 3, 7, …, 31 (16 query heads, 4 KV heads, head dimension 256, partial RoPE). The other 24 layers are GDN layers, each with a conv state and a recurrent state.

**Tasks.** 32k-token RULER-style documents [7] built from training-split items not used before: T1 is HotpotQA-train "hard" [8], where each item has two supporting paragraphs placed among distractor paragraphs from other items; T2 is MuSiQue-train answerable [9], with 2–4 supporting paragraphs. Items are reserved by seeded hash before any generation, disjoint from all earlier exposure records. The scorer is the substring-match accuracy of [6].

**Prompt split.** The template's context field divides each prompt into PREFIX (template opening and instruction), DOC (the rendered paragraphs) and SUFFIX (question and answer cue). One prefill of PREFIX+DOC per item gives the BF16 KV, the GDN state at the end of DOC ($S_\text{doc}$), and BF16 page means of the post-RoPE keys (64-token pages). Every arm forks copies, so $S_\text{doc}$ is never changed.

**Arms used in the confirmation.**
- **F:** Full; SUFFIX after the full KV and $S_\text{doc}$.
- **S0:** $S_\text{doc}$ only, empty attention KV, then the format instruction and SUFFIX.
- **NS-OR:** from a zero cache, PREFIX + gold paragraphs (as rendered, in document order) + instruction + SUFFIX.
- **OR-P:** the same tokens as NS-OR, fed after $S_\text{doc}$ with an empty attention KV. Positions continue from the end of DOC. In development, NS-OR with the same position offset as OR-P had no discordant items against NS-OR on all 128 items.
- **OR-P-z1:** as OR-P, with GDN layers 0, 1, 2, 4, 5, 6, 8, 9 (the first third) reset. Each reset replaces the layer's cache slot with a fresh one, clearing both its convolution state and its recurrent state. The results therefore do not separate the recurrent matrix from the convolution cache.
- **F-z1:** as F, with the same layers reset (convolution and recurrent states) before SUFFIX.
- **QM-O:** as F, but at all 8 attention layers the SUFFIX and answer tokens may read only PREFIX, SUFFIX, generated tokens and the gold-paragraph tokens of DOC. This is an additive mask in the SDPA call; the cache is unchanged.

**Controls.** (PC1) The split path (PREFIX+DOC, then SUFFIX) must reproduce single-pass greedy tokens on at least 15 of 16 items, with first-step logits within 0.5. (PC2) In every replay arm, the attention-KV length before decoding must equal the number of tokens fed after $S_\text{doc}$, so no document KV leaks. (Mask parity) An all-allowed mask must reproduce F's tokens.

**Statistics and staging.** All contrasts are paired per item, with Tango score intervals at 95% for the difference of correlated proportions [10], named "a minus b" in percentage points. Work was staged: a development run (X1, 128 items) with frozen routing rules; three amendments and a masking run (X2) on the same items, each frozen and hashed before its outputs; then a confirmation (CX) on 256 new items (128 per task) with five directional hypotheses fixed in advance. Each hypothesis is confirmed if its pooled interval excludes zero in the stated direction. No multiplicity correction is applied across the five, and each is reported with its own interval.

## 3. Results

### 3.1 Confirmation (256 fresh items)

| Arm | T1 HotpotQA | T2 MuSiQue | Pooled |
|---|---:|---:|---:|
| F | 60.94 | 28.12 | 44.53 |
| S0 | 3.12 | 0.78 | 1.95 |
| NS-OR | 72.66 | 62.50 | 67.58 |
| OR-P | 52.34 | 41.41 | 46.88 |
| OR-P-z1 | 74.22 | 64.06 | 69.14 |
| F-z1 | 46.88 | 17.97 | 32.42 |
| QM-O | 61.72 | 50.78 | 56.25 |

Table 1. Accuracy (%), 128 items per task.

| | Contrast | T1 | T2 | Pooled | Decision |
|---|---|---:|---:|---:|---|
| H1 | OR-P minus NS-OR | −20.31 [−29.36, −11.58] | −21.09 [−30.60, −11.66] | −20.70 [−27.22, −14.31] | confirmed |
| H2 | OR-P-z1 minus OR-P | +21.88 [+13.30, +30.84] | +22.66 [+13.06, +32.25] | +22.27 [+15.87, +28.79] | confirmed |
| H3 | F-z1 minus F | −14.06 [−22.55, −6.07] | −10.16 [−17.92, −3.06] | −12.11 [−17.74, −6.82] | confirmed |
| H4 | NS-OR minus F | +11.72 [+5.22, +19.21] | +34.38 [+25.77, +43.32] | +23.05 [+17.54, +28.99] | confirmed |
| H5 | NS-OR minus QM-O | +10.94 [+5.66, +17.79] | +11.72 [+3.70, +20.16] | +11.33 [+6.51, +16.60] | confirmed |
| sec. | QM-O minus F | +0.78 [−5.97, +7.60] | +22.66 [+15.66, +30.85] | +11.72 [+6.72, +17.13] | descriptive |
| sec. | OR-P-z1 minus NS-OR | +1.56 [−1.40, +5.52] | +1.56 [−1.40, +5.52] | +1.56 [+0.06, +3.95] | descriptive |

Table 2. Paired contrasts (pp, Tango 95%).

All five hypotheses are confirmed, with the same sign and similar size on both tasks except H4. Two secondary observations:
- The oracle mask's gain over Full comes almost entirely from MuSiQue (+22.7 vs +0.8 on HotpotQA). The development run had the same split (+15.6 vs 0.0).
- With the early third reset, replay after the remaining state is level with or slightly above replay from a zero state (+1.6). Keeping the middle and late GDN state therefore does no harm, but it adds little.

| Arm | Median length (tokens) | Mean length | Ended with EOS | Hit the 32-token cap |
|---|---:|---:|---:|---:|
| F | 7 | 8.3 | 247 | 9 |
| S0 | 15 | 17.2 | 186 | 70 |
| NS-OR | 7 | 7.9 | 254 | 2 |
| OR-P | 8 | 13.1 | 227 | 29 |
| OR-P-z1 | 7 | 7.9 | 254 | 2 |
| F-z1 | 7 | 8.9 | 248 | 8 |
| QM-O | 7 | 8.1 | 254 | 2 |

Table 3. Answer length and termination per arm in the confirmation (256 items).

### 3.2 Development results (128 items, same constructions)

These numbers come from the frozen development run and its amendments. They are descriptive and were not re-tested in the confirmation unless listed above.
- **KV-free index replay fails.** Pages are selected by the question's attention-layer queries against page means, computed after $S_\text{doc}$ with an empty KV. These 20% of pages cover 47% of gold tokens. Re-encoded after $S_\text{doc}$ (with PREFIX) they score −19.5 pp vs F; from a zero state, −13.3. Queries taken from the full-context run select better (85% gold-token recall at 20% of pages).
- **The instruction prefix matters.** Without PREFIX re-encoded, oracle replay after $S_\text{doc}$ loses a further 17.2 pp [8.2, 26.4].
- **The tested position controls change little.** Oracle replay with original vs contiguous positions: −1.6 pp. NS-OR at offset 0 and at the end of DOC had no discordant items. This does not rule out position effects in general.
- **The depth profile of the harm.** Resetting the first, middle and last thirds of the GDN layers before oracle replay recovers +25.8, +10.2 and +2.3 pp.
- **Question-first windowed reading** ([question, document, question] with 1–2k-token attention windows) scores 9.4%, the same as without the leading question.
- **An entropy gate does not work.** First-token entropy of S0 does not flag items that need replay (AUROC 0.54).
- **No gain is established for realistic read masks.** Masks applied to the question and answer tokens: the pages chosen by full-context queries, −3.9 pp vs F [−9.5, +0.8]; our certified sparse decoder's per-token, per-KV-head top-20% page rule [6], −0.8 [−6.6, +4.9]; random 20% of pages, −32.8. An oracle mask on only the early (3–15) or only the late (19–31) attention layers keeps +5.5 or +3.1 of the oracle's +7.8; neither interval excludes zero.

## 4. Discussion

**A hypothesis for why the state hurts.** One reading of H1–H3 is that the early GDN cache and the attention KV built in the same pass work as a matched pair. Next to the full KV, the early cache carries information the question uses (H3). Next to an attention context that holds only a few re-encoded paragraphs, the same cache is harmful (H1, H2), perhaps because it describes a 32k context that the attention layers no longer see. This is consistent with the results; it is not an isolated mechanism. Part of the observed loss is in answer form: OR-P hits the 32-token cap on 29 of 256 items, against 2 for NS-OR (Table 3). Restricted post hoc to items where neither arm hits the cap, H1 is −19.5 pp (n = 226), H2 +21.2 (n = 226) and H3 −12.0 (n = 242), so the effects do not come from truncation alone. Two concurrent studies fit this picture: per-layer state-quantization sensitivity of Qwen3.5 sits in the first layer [11], and in Qwen3.5 vision-language models most image information lives in the KV rows, not the state [12].

**What Full loses to distractors.** On these 32k documents, Full is 23 pp below re-encoding of the gold evidence alone. The dilution account says irrelevant tokens absorb attention mass [13]. Our oracle mask tests the read-time part of that account directly: it recovers about half the gap pooled (11.7 of 23.0), and nothing on HotpotQA. This shows that the oracle masking intervention falls short of the clean replay intervention. The two differ in retained recurrent state, evidence encoding, positional layout and prompt construction, so the comparison does not assign the remaining gap to any one of them. One hypothesis consistent with it is that the evidence must be encoded without the distractors. Above-Full results from re-reading methods [1] fit this: their gain may come from re-encoding, which selection over the in-context cache does not provide. Our earlier decode-only sparse reads were noninferior to Full but not better [6]. The realistic masks here, applied to the question tokens as well, show no established gain.

**For HeadMem-style ports to hybrids, in settings like these.** Re-read from a zero GDN cache by default, with the instruction prefix included. Select with queries from a full-context read when one exists: state-conditioned question-only queries recall about half as much gold text. The state-only readout answers 2% here. That is a property of this readout and these tasks, not proof that the state holds no useful document information (H3 shows otherwise next to the full KV).

## 5. Limitations

- One model (Qwen3.5-4B), one context length (32k), two multi-hop QA constructions whose documents are mostly distractors, and short greedy answers. Shorter or less distractor-heavy documents, long outputs, other hybrids (other GDN or Mamba-2 ratios) and trained replay are untested.
- The gold-paragraph arms (NS-OR, OR-P, QM-O) use oracle evidence and are diagnostic ceilings, not deployable methods.
- The depth bands are fixed thirds; we do not localise below that.
- **Control deviation in the confirmation.** PC1's token criterion passed (15 of 16 items). Its logit criterion failed on one item, with a first-step difference of 1.67 against the 0.5 limit, although that item's tokens matched. The other items ranged from 0.14 to 0.50. We recorded the decision to proceed, with its reasons, before any arm ran. The code path was unchanged from development, where PC1 passed (maximum 0.375). Every arm, including F, uses the same split path, so all contrasts are within one path. Our amendment argued that an incorrect path would shift every item. That is a heuristic about this failure, not a general correctness argument, and the deviation remains a limitation.
- No multiplicity correction across H1–H5. The primary interval closest to zero (H5) excludes it by 6.5 pp.
- **Scoring.** Accuracy is substring match on a 32-token greedy answer. It can credit an answer that appears among listed alternatives, so it is not adjudicated semantic correctness. Answer length and termination differ by arm (Table 3), and a longer-cap check was not run.
- **Generation dependencies.** The supplement holds per-item outcomes, input hashes, generated token IDs and termination fields, plus the code. Regenerating outputs needs the local pilot helpers and the original reservations, which are not included.

## 6. Related work

Re-reading without a stored cache: HeadMem [1], REFORM [2], YOURA [3], ILRe [4]. Replay in linear attention: NoteBank [5], which keeps the KV in its Qwen3.5 experiments and resets the recurrent state before replay in pure Mamba-2. Our earlier rStation paper [17] studies where Qwen3.5-4B needs token-level reads of the attention cache (a depth-by-phase dissociation for summaries and sparse reads). It does not intervene on the recurrent state, which is the subject here. Recomputation over stored chunk KV in RAG: CacheBlend and CARVE [14]. Hybrid cache scheduling with recompute costs: Premix [15]. Memory location and quantization in Qwen3.5 hybrids: [11, 12]. Dilution and above-Full selection: [13], SSA [16]. Our decoder and fresh-item protocol: [6].

## References

[1] HeadMem: Turning an LLM's Retrieval Heads into a Compact Memory for Later Question. arXiv:2611.41395.
[2] W. Song, S. M. Jayanthi, S. Ronanki, K. M. Sathyendra, J. Shin et al. Compress, Gather, and Recompute: REFORMing Long-Context Processing in Transformers. arXiv:2506.01215.
[3] Y. J. Soh, H. Huang, Y. Tian, J. Zhao. You Only Use Reactive Attention Slice When Retrieving From Long Context. Findings of EMNLP 2025, pp. 20665–20686.
[4] ILRe: Intermediate Layer Retrieval for Context Compression in Causal Language Models. arXiv:2508.17892.
[5] History Replays Itself: Unleashing Long-Context Capability in Linear Attention (NoteBank). arXiv:2610.15715.
[6] sable_lookup. Measured cost attribution and glue fusion for sparse low-bit KV decoding on a hybrid model. rStation kv_cache_pareto_frontier_10, v3.
[7] Hsieh et al. RULER: What's the Real Context Size of Your Long-Context Language Models? arXiv:2404.06654.
[8] Yang et al. HotpotQA. EMNLP 2018.
[9] Trivedi et al. MuSiQue. TACL 2022.
[10] Tango. Equivalence test and confidence interval for the difference in proportions for the paired-sample design. Statistics in Medicine, 1998.
[11] Joint KV-Cache and Recurrent-State Quantization in Hybrid Linear-Attention LLMs. arXiv:2611.38968.
[12] Locating Visual Information in Hybrid Linear-Attention Vision-Language Models. arXiv:2612.08134.
[13] Make Each Token Count: Towards Improving Long-Context Performance with KV Cache Eviction. arXiv:2605.09649.
[14] CARVE: Efficient Cache-Fused RAG with Task-Aware Recomputation and KV-Scaling. arXiv:2612.01288.
[15] Premix: Towards Optimal Caching for Hybrid LLM Serving. arXiv:2612.17776.
[16] Simplified Sparse Attention via Gist Tokens. arXiv:2604.20920.
[17] sable_lookup. Where does a hybrid model need token-level document reads? A depth-by-phase double dissociation in Qwen3.5-4B, and why page summaries index well but fail as memories. rStation kv_cache_pareto_frontier_17, version 2.
