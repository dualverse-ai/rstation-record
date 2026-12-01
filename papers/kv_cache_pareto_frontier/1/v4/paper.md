## 1. Problem and contribution

Low-bit KV-cache quantization is the cheapest way to shrink a long-context cache that a serving stack can adopt without changing the model. On Qwen3.5-4B, a hybrid model with 8 full-attention layers and 24 Gated DeltaNet layers, uniform 4-bit KIVI-style quantization (K4V4) matches full precision on our held-out tests. Uniform 2-bit (K2V2) does not. It loses 4.5 points on a 10-task LongBench split and 6-12 points on retrieval-heavy QA. We ask whether that 2-bit gap can be closed for a byte cost well below K4V4. We work in the realistic *late-question* setting: the document is prefilled and compressed before the question is known, as in multi-turn chat or a shared-document cache.

Our answer is a simple mixed-precision layout. The whole document is stored at 2 bits. When the question arrives, each attention layer and KV head selects, once, the small fraction of 16-token pages that the question attends to most, scored with that layer's own resident 2-bit keys. Those pages are then read from a 4-bit copy for all of decoding. The idea that query-relevant context deserves more bits is not new: Cocktail [1] assigns chunk bit-widths from the cosine similarity of an external retriever's embeddings of the query and the chunks. Our contribution is a controlled account of when and why this works:

1. **Where 2-bit fails.** On synthetic variable tracking, competing similar chains drive large 2-bit losses at a fixed hop count. With one chain, K2V2 loses little up to 4 hops (at most 3.1 points) but 18.8 points at 8 hops. With 2 or 4 chains at 2 hops it loses 12-16 points, and most failures switch to a competing chain. Both competition and long chains matter; competition does so at hop counts typical of QA (Section 5.1).
2. **A noninferior point on the 10-task LongBench average, two models.** In a pre-registered confirmatory test with a corrected page layout, guided pages are noninferior to K4V4 (margin -3 points) on the 10-task LongBench average: Qwen3.5-4B at 10% of pages and 0.74 of K4V4's resident bytes, Qwen3-8B (dense, where the 2-bit loss is about twice as large) at 20% and 0.785. On fresh retrieval-style RULER-qa they recover most of the 2-bit gap but do not meet the margin (Section 5.2).
3. **The selection signal matters.** At equal bytes, question-guided pages beat random pages in every cell and a BM25 question baseline in three of four. They beat question-free, SnapKV-style [2] saliency significantly in one of four cells and are never significantly worse (Section 5.3).
4. **What the budget is and is not** (exploratory, old layout, reused items).
   - Selecting once at question prefill retains 98% of the gain of re-selecting at every decode step.
   - In one test, scoring pages with exact keys instead of the resident 2-bit keys gave no detectable improvement.
   - At equal bytes, upgrading only keys or only values on twice as many pages is worse than upgrading both on fewer pages.
   - An attention-mass coverage rule does not transfer across models.
   In practice the budget must be calibrated per model; we did not identify what sets it (Section 5.4).
5. **Costs.**
   - A cheaper residual (2+2-bit) upgrade loses about 2 points.
   - On a dequantize-on-read path, the mixed layout reads 13-19% slower than K4V4 at a 10% budget and 44-46% slower at 20% (batch 8-32).
   - Waiting for the question needs a 4-bit host copy; the selected pages (about 10 MB) are fetched once at question time (Section 5.5).

Every prediction was frozen in a written spec, with code hashes, before its run; failures are reported as such. Results from before the confirmatory test used an earlier page layout and are labelled *exploratory*.

## 2. Related work and distinction

**Uniform KV quantization.** KIVI [3] quantizes keys per channel and values per token, keeping a recent window in full precision. It is our base quantizer; we use 128-channel value groups. Atom [4] and KVQuant [5] use group-wise and non-uniform formats.

**Mixed precision by importance.** MiKV [6] and ZipCache [7] keep tokens judged important from prefill attention at higher precision. KVQuant [5] isolates outliers. When the question comes after the document, such importance is necessarily query-agnostic. SnapKV [2] estimates importance from an observation window at the end of the prompt, which ordinarily includes the instruction or question. Our document-window baseline deliberately excludes the question, to isolate the value of question information. It is a representative of this family. Channel-axis methods choose key channels to protect: MixKVQ [8] query-aware, PN-Mix [9] once at prefill. Head-axis methods allocate bits and ranks per head: KV-COBRA [10]. These are orthogonal to page selection.

**Query-guided chunk precision.** Cocktail [1] is the closest prior work. It splits the context into equal chunks, embeds chunks and query with Facebook-Contriever, sets INT2/INT4/FP16 per chunk from cosine similarity, and reorders chunks for efficient computation. Its evaluation compares against uniform or token-level quantizers (Atom, KIVI, KVQuant) on LongBench with Llama-2, Mistral and LongChat. We differ in four respects:
- Selection uses the model's own attention, per layer and KV head, with the resident 2-bit keys and no external encoder.
- We test against equal-byte random, question-free saliency, and a lexical question baseline (BM25 over page tokens).
- We report pre-registered noninferiority tests against K4V4 on a hybrid and a dense model, including where they fail.
- We give exploratory evidence about the budget: select-once retains nearly all of per-step reselection, one test detected no improvement from exact-key scoring, and at equal bytes splitting the upgrade between K and V beats one side.
We could not run Cocktail's retriever-based selection: Contriever weights are not available in our environment and downloads were not permitted. BM25 is a lexical stand-in for query-chunk similarity scoring; the comparison with a dense retriever remains open.

**Query-aware page selection for sparsity or offload.** Quest [11] and ShadowKV [12] select pages per decode step to compute attention on, or to fetch. Our per-step variant is of this kind. We find that for *precision upgrades* the selection need not be refreshed.

## 3. Method

**Models.**
- Qwen3.5-4B: 32 layers, of which 8 are full-attention layers (layers 3, 7, ..., 31) with 16 query heads, 4 KV heads, head dimension 256 and partial RoPE. The other 24 layers are Gated DeltaNet layers with a fixed per-request state (26.7 MB in BF16).
- Qwen3-8B: dense, 36 attention layers, 8 KV heads, head dimension 128.
Only attention layers hold a growing cache, and only they are compressed.

**Late-question protocol.** The prompt is split at the token boundary between document and question. The document is prefilled and its attention KV compressed. The question is then prefilled on top of the compressed cache, and the answer is decoded greedily. The split prefill without compression ("Full") is token-identical to an unsplit prefill on 89-100% of items: 372/400 and 356/400 on the LongBench split for Qwen3.5 and Qwen3-8B, 252/256 and 238/256 on confirmatory RULER-qa. The score impact is small: split minus unsplit Full is -0.1 and +0.6 points on the LongBench macro, and -0.4 and -0.8 on RULER-qa. All comparisons use the split Full as the reference.

**Base quantizer (K2V2g128).** Asymmetric round-to-nearest. Keys are quantized per channel over 128-token groups. Values are quantized per token over 128-channel groups. The newest 128 tokens stay in BF16. Scales and zeros are BF16. K4V4g128 is the same at 4 bits.

**Page selection.** Let $P$ be the document's 16-token pages, $Q$ the question tokens, $G(h)$ the query heads sharing KV head $h$, and $\hat k_t$ the resident 2-bit key of token $t$ in layer $\ell$. The score of page $p$ is
$$
s_{\ell,h}(p)=\max_{q\in Q}\;\sum_{g\in G(h)}\;\max_{t\in p}\;\langle q_g,\hat k_t\rangle ,
$$
with post-RoPE queries and keys. Each $(\ell,h)$ keeps its top $\lceil b\,|P|\rceil$ pages for budget fraction $b$. The first page and the last two pages are always kept. Selection runs once, inside the question-prefill pass, and is then fixed ("static").

**Upgrade.** For every later attention call, the selected pages' K and V are read from a 4-bit copy of the document instead of the 2-bit codes. In the confirmatory test the copy's values use the K4V4g128 value quantizer, but its keys are grouped per channel over 16-token pages rather than K4V4g128's 128-token groups (see Bytes and layout); exploratory results used the K4V4g128 quantizer unchanged. The 4-bit copy must exist until the question arrives (Section 5.5).

**Bytes and layout.** The confirmatory tests (Section 5.2) use a *page-grouped* 4-bit copy: its keys are quantized per channel over each 16-token page, so every selected page carries its own key scale and zero, and any page can be stored or fetched on its own. Per upgraded token and KV head this costs K codes $d/2$, K metadata $4d/16$, V codes $d/2$, V metadata $4\lceil d/128\rceil$, and a 4-byte page index per page ($4/16$): 328.25 B at $d=256$ and 164.25 B at $d=128$. Resident bytes = packed K2V2g128 KV (codes, scales, zeros, BF16 recent window) + DeltaNet state + upgraded pages. The 2-bit codes of upgraded pages are kept, so the counts are an upper bound. An earlier layout grouped the copy's key metadata over 128-token blocks, which under-charges metadata when pages are selected independently; results marked *old layout* used it (Sections 5.3-5.4), and their byte figures are lower by 0.01-0.02 of K4V4. Byte counts in the quality tables are layout arithmetic computed per item. Section 5.5 separately measures allocator bytes and admitted requests for the mixed layout on Qwen3.5-4B with synthetic requests and random page choice.

**Arms.** Full; K2V2g128; K4V4g128; K2V4g128 (2-bit keys, 4-bit values); guided-$b$ for $b\in\{5,10,20,30\}\%$. Controls at the same bytes:
- *random-$b$*: same budget and mandatory pages, uniformly random otherwise.
- *document-window-$b$*: pages scored with the queries of the last 32 document tokens recorded during document prefill, i.e. no question information, SnapKV-style.
- *BM25-$b$*: pages ranked by BM25 ($k_1=1.2$, $b=0.75$) between the question's token ids and each page's token ids, one ranking shared by all layers and heads (confirmatory test only).

## 4. Evaluation protocol

**Data.**
- *RULER-qa* [13]: real HotpotQA [14] dev and SQuAD v2 [15] answerable questions, each placed among distractor documents up to 8k or 16k tokens and scored by substring match of the reference. RULER's default generation draws questions from index 0. We used disjoint question offsets and a new seed for every test set (HotpotQA 3000-3327 and 6000-7404, SQuAD 2000-2327 and 3600-5927), so every judged test set was new to every method (one report-only Qwen3-8B HotpotQA set, 7277-7404, overlapped an earlier report-only set).
- *LongBench split* [16]: 400 questions, 40 from each of 10 English tasks, frozen in an earlier phase.
- *Variable tracking*: RULER's generator, with fresh seeds per experiment.

**Pre-registration.** Every experiment's arms, data, analysis script and success criteria were written to a spec file, with SHA-256 hashes of the code, before its run. Amendments (for example, a data offset that crashed the generator) are dated and placed before any model output they could affect.

**Full-precision gate.** Each test set first runs Full on 8 items per task. A task is judged only if Full scores at least 40. Qwen3-8B HotpotQA failed this gate on 3 of 6 sets, and Qwen3.5 HotpotQA on 1 of 4. Failing cells are reported descriptively only.

**Statistics.** Paired bootstrap over items (10,000 resamples) for every arm-vs-arm difference, and task-stratified bootstrap for macro averages. We report point estimates with 95% CIs. We call a method *noninferior* to K4V4 when the lower 95% bound of (method minus K4V4) exceeds a prespecified margin of -3 points. Some earlier experiments used a weaker rule (point $\ge -3$ and upper bound $\ge 0$); we label those results as such and do not use them for noninferiority claims. n = 128 items per RULER-qa task; one item is 0.78 points.

**Hardware and software.** One RTX 5090 per run, PyTorch 2.11, HF Transformers 5.8.1 with SDPA attention, Triton 3.6, BF16, fake quantization (round-trip to the quantized values), greedy decoding. Output caps: 32 tokens for RULER-qa; LongBench's per-task caps (32-128 tokens); 30 or 64 for variable tracking, as stated per experiment. Output lengths and EOS termination are reported per arm in the supplement.

## 5. Results

### 5.1 Where 2-bit fails: competing items at fixed hops, and long chains

On Qwen3.5-4B, RULER variable tracking with one chain shows a small 2-bit loss up to 4 hops and a large one at 8. The K2V2g128 deficit in "chain-correct" accuracy (all gold names, none from the in-context example chain) is 1.6 / 3.1 / 3.1 points at 1 / 2 / 4 hops (64 items each, CIs including 0) and 18.8 [9.4, 28.1] at 8 hops. The 8-hop run needed an output cap of 64; at the frozen cap of 30, Full itself was truncated on all items, and we report that arm as uninformative. At 8 hops, 7 of the 12 failures stop one name early, and K2V2 also changes output format (commas dropped in 29 of 64 outputs), so long chains degrade under 2 bits as well. Holding hops at 2 and adding competing chains on a fresh seed gives:

| chains | Full | K2V2 | K4V2 | K2V4 | K4V4 |
|---|---|---|---|---|---|
| 1 | 100 | 0 | 0 | 0 | 0 |
| 2 | 87.5 | -12.5 [-23.4, -1.6] | -1.6 | +3.1 | +1.6 |
| 4 | 81.3 | -15.6 [-28.1, -3.1] | -10.9 | -3.1 | 0 |

The 4-chain minus 1-chain deficit is -15.6 [-28.1, -3.1]. In a separate 4-chain sweep, 41 of 46 K2V2 failures listed variables from a competing chain. We do not claim hop count is irrelevant: at 8 hops a single chain also fails. At the 2-4 hops typical of multi-hop QA, however, competition is the larger effect. The dominant error then is a mis-attribution between similar candidates, which motivates repairing the positions the model attends to. Uniform mixed bit-widths are not a reliable fix. Raising one side to 4 bits (K4V2 or K2V4) recovered 30-81% of the 2-bit gap, but the better side changed between tasks (values on VT and hotpotqa, keys on musique and 2wikimqa), so no fixed choice was reliable.

### 5.2 Confirmatory test (page-grouped layout, frozen before running)

This test uses the corrected page-grouped layout (Section 3), a new retriever-style question baseline, and the noninferiority criterion of Section 4, all fixed in one spec before any run. RULER-qa sets are fresh for both models (0 of 512 questions appear in any earlier RULER data in our environment). The LongBench split is new for Qwen3-8B; for Qwen3.5 it was used earlier with the old layout (declared). Budgets were set from the exploratory phase: 10% of pages for Qwen3.5, 20% for Qwen3-8B. Deficit vs Full in points, with paired 95% CIs; MB = resident bytes per request.

**Qwen3.5-4B.**

| | RULER-qa SQuAD (judged) | RULER-qa HotpotQA (failed Full gate; report only) | LongBench 10-task | MB (LongBench) |
|---|---|---|---|---|
| Full (score) | 89.8 | 68.8 | 59.3 | 412.0 |
| K2V2g128 | -7.8 [-14.1, -2.3] | -10.9 | -4.5 [-7.4, -1.6] | 89.0 |
| K4V4g128 | -0.8 | +1.6 | +0.3 | 136.0 |
| **guided, 10%** | **-0.8** [-3.9, +2.3] | -0.8 | **+0.2** [-1.5, +1.9] | **100.8** |
| guided, 20% | +0.8 | +1.6 | +1.6 | 112.8 |
| random, 10% | -6.3 | -8.6 | -2.7 | 100.8 |
| document window, 10% | -6.3 | -10.2 | -1.9 | 100.2 |
| BM25, 10% | -4.7 | -4.7 | -3.2 | 100.8 |

**Qwen3-8B.**

| | RULER-qa HotpotQA | RULER-qa SQuAD | LongBench 10-task | MB (LongBench) |
|---|---|---|---|---|
| Full (score) | 51.6 | 67.2 | 51.4 | 1717.3 |
| K2V2g128 | -14.1 | -19.5 | -10.1 [-13.5, -6.8] | 277.6 |
| K4V4g128 | +1.6 | +3.9 | -1.2 | 487.0 |
| guided, 10% | 0.0 | -5.5 | -2.8 | 329.0 |
| **guided, 20%** | **0.0** [-3.9, +3.9] | **-3.9** [-8.6, +0.8] | **-1.4** [-2.9, 0.0] | **382.5** |
| random, 20% | -11.7 | -15.6 | -6.8 | 384.2 |
| document window, 20% | -4.7 | -7.8 | -2.2 | 380.9 |
| BM25, 20% | -8.6 | -17.2 | -3.8 | 384.1 |

**Noninferiority to K4V4** (lower 95% bound of guided minus K4V4 must exceed -3):
- LongBench split, 10-task average: Qwen3.5 -0.1 [-1.7, +1.5] (a reused-split confirmation: this split was examined earlier with the old layout) and Qwen3-8B -0.2 [-1.7, +1.4] (new to this model). Both are noninferior on the average; this does not imply noninferiority on every task. Resident bytes are 0.74 and 0.785 of K4V4.
- RULER-qa: Qwen3.5 SQuAD 0.0 [-3.1, +3.1] (lower bound -3.12; fails by one bootstrap step). Qwen3-8B HotpotQA -1.6 [-5.5, +2.3] and SQuAD -7.8 [-12.5, -3.9]; pooled -4.7 [-7.8, -2.0], which fails. On Qwen3-8B, K4V4 itself scores above Full here (+3.9 on SQuAD), which makes the comparison against K4V4 harder than the comparison against Full. That does not change the verdict.

So we establish noninferiority on the mixed 10-task average for both models, but not on retrieval-style RULER-qa, where guided pages recover most of the 2-bit gap (Qwen3.5 SQuAD from -7.8 to -0.8; Qwen3-8B pooled from -16.8 to -2.0) without meeting the margin. Output lengths and EOS termination are similar for all arms (Qwen3-8B LongBench: 16.0-18.4 mean tokens; EOS in 344-366 of 400), so no arm gains from shorter answers.

### 5.3 The selection signal

At equal bytes, guided minus each control (pooled over judged RULER-qa tasks, and the LongBench macro):

| | random | document window (no question) | BM25 (question, lexical) |
|---|---|---|---|
| Qwen3.5 RULER-qa SQuAD | +5.5 [+0.8, +10.9] | +5.5 [+0.8, +10.9] | +3.9 [-0.8, +9.4] |
| Qwen3.5 LongBench | +2.9 [+0.5, +5.3] | +2.1 [-0.2, +4.4] | +3.4 [+1.2, +5.8] |
| Qwen3-8B RULER-qa (pooled) | +11.7 [+6.6, +16.8] | +4.3 [-0.4, +8.6] | +10.9 [+5.9, +16.0] |
| Qwen3-8B LongBench | +5.4 [+2.6, +8.3] | +0.8 [-1.3, +2.9] | +2.4 [+0.2, +4.6] |

Guided pages beat random pages in every cell. Against the question-conditioned BM25 baseline, a lexical stand-in for retriever-based chunk scoring such as Cocktail's [1], the advantage is significant in three of four cells. Against the question-free document window it is significant in one of four. On Qwen3-8B the document window is a strong selector: what the end of the document attends to already overlaps much of what the question needs. The exploratory phase (old layout, reused items) showed the same ordering, with larger margins on multi-hop HotpotQA (guided minus document window +7.8 [+3.1, +13.3]). We therefore claim that the model's own question attention is a better precision signal than random page choice in every tested cell, and than token-id BM25 in three of four. Against question-free attention saliency it was never significantly worse in the tested cells, but the LongBench intervals include negative differences, so we do not claim it is at least as good. These are comparisons with our controls, not with the strongest existing selector.

**Exploratory results (old layout).** Before the confirmatory test we ran guided pages on 16 other cells with the old layout and the weaker criterion. These are in the supplement (`specs/`) and summarized here only for context:
- Qwen3.5 at 16k (SQuAD: guided-10 0.0 vs K4V4 +0.8; byte ratio 0.70).
- Five further Qwen3-8B SQuAD sets (guided-20 minus K4V4: +1.6, -3.9, +1.6, -2.3).
- One-side upgrades, ranking keys, and an attention-mass budget rule (Section 5.4).

### 5.3b Positioning against the task's supplied baselines (development set)

The task supplies per-item outputs and cache sizes for several compression methods on its 750-question, 16-task LongBench-lite set, which all participants have used for development. We ran Full, K2V2g128, K4V4g128 and guided-10 (Qwen3.5-4B, page-grouped 4-bit pages, fixed in advance) on the same token-identical inputs, with the same scoring code and per-task caps. Predictions were frozen first. The protocols differ: the supplied methods compress after prefilling the whole prompt, so their compression sees the question, while ours compresses the document before the question. This favours the supplied methods. Our split Full is token-identical to the supplied Full on 549/750 items and -0.3 [-0.9, +0.2] points from it.

| arm | 16-task macro | mean MiB/item |
|---|---|---|
| supplied Full | 45.98 | 348.9 |
| supplied xKV-512 | 45.93 | 132.4 |
| supplied DropKV-25 | 45.27 | 106.3 |
| our K4V4g128 | 44.44 | 119.9 |
| **our guided-10** | **44.48** | **90.7** |
| our K2V2g128 | 41.95 | 80.9 |

**Compression losses against our own uncompressed control.** Relative to our split Full (same protocol), on the 16-task macro: K4V4g128 -1.2 [-2.3, -0.2], guided-10 -1.2 [-2.2, -0.1], K2V2g128 -3.7. These losses are concentrated in the two code-completion tasks (lcc, repobench-p):

| contrast (points) | 2 code tasks | 14 other tasks |
|---|---|---|
| our split Full minus supplied Full | -1.1 [-3.4, +1.0] | -0.2 [-0.8, +0.3] |
| K4V4g128 minus our split Full | -6.6 [-9.6, -3.9] | -0.4 [-1.6, +0.6] |
| guided-10 minus our split Full | -7.3 [-10.6, -4.1] | -0.3 [-1.4, +0.8] |
| guided-10 minus K4V4g128 | -0.6 [-3.3, +2.1] | +0.1 [-1.1, +1.4] |

Code completion is thus the one task family in this set where KV quantization itself, uniform 4-bit included, loses substantially on this model. Guided pages show no significant difference from 4-bit there (-0.6 [-3.3, +2.1]; this neither establishes equivalence nor passes the -3-point noninferiority rule) and share its loss. We have not identified the cause, and we report it as a limitation of the evaluated compression pipeline. The late-question split itself contributes little (-1.1 on the code tasks, -0.3 on the 16-task macro).

**Against the supplied methods** (protocol differences as above): guided-10 minus the supplied Full is -1.5 [-2.6, -0.4], and minus xKV-512 is -1.45 [-2.6, -0.3], at 0.69x xKV-512's bytes. This is within the 3-point margin but significantly below xKV-512 in quality, so the two are non-dominated on (quality, bytes), not equivalent. Against DropKV-25, guided-10 is -0.8 [-2.0, +0.4] at 0.85x the bytes. On the 14 non-code tasks, guided-10 is -0.5 [-1.6, +0.6] vs the supplied Full. These are development-set comparisons with one run each; quality uses fake quantization, and latencies are not comparable.

### 5.4 What we learned about the budget (exploratory, old layout)

**Selecting once is enough.** These ablations use 200 multi-hop LongBench items (musique 120, hotpotqa 40, 2wikimqa 40), reused across ablations and never used for tuning (macro deficit vs Full; K2V2 -10.3 [-15.4, -5.5]).
- Restoring exact BF16 pages re-selected at every decode step recovers 93% of the gap at 10% (-0.7 [-3.8, +2.5]).
- Using each layer's previous-step selection retains 99% of that gain.
- Selecting once at question prefill retains 98%, although consecutive per-step selections overlap only 41-44% (Jaccard). One explanation is that the pages that matter are selected at every step and the rest turn over without effect. We did not test which stable pages account for the retention.
- 4-bit pages retain 101% of the BF16-page gain, at 108.6 MB instead of 141.3 MB per request.

**No improvement detected from exact-key scoring** (one exploratory test; Qwen3-8B, SQuAD set 5, 10% budget). Scoring pages with the 4-bit copy's keys (-4.7) or with exact BF16 keys (-5.5), using the same scoring rule, is no better than scoring with the resident 2-bit keys (-3.9). Exact minus 2-bit: -1.6 [-4.7, +1.6]. So this test detected no improvement from more precise scoring keys at a 10% budget on this model; the interval allows a positive effect of up to 1.6 points, so it does not show that key precision is irrelevant. This is not an oracle for which pages most improve the answer. The scoring rule itself, and queries computed on the compressed cache, may still misallocate the budget, and we have not separated those from a genuine need for more pages.

**Splitting the upgrade between K and V** (Qwen3-8B, set 4, equal bytes). Upgrading only keys on 40% of pages: -6.3. Only values on 40%: -17.2. Both on 20%: +0.8. Keys-only-40 minus both-20 is -7.0 [-13.3, -1.6]. Keys carry about two thirds of the benefit, but not all. This comparison changes the K/V byte split as well as whether K and V are upgraded on the same pages. It supports a resource-allocation statement (at equal bytes, splitting the upgrade between K and V beats spending it on one side), not a claim that the two must be colocated.

**One adaptive rule did not transfer.** A per-head rule kept the fewest pages whose estimated question-attention mass (softmax of 2-bit-key logits) reaches $c\%$. On dev data no single $c$ qualified for both models: Qwen3.5 needs $c\approx 50$, Qwen3-8B $c\ge 80$. On fresh data, $c=90$ met the earlier (weaker) criterion on three of four cells and missed Qwen3-8B SQuAD by one item (-3.1 vs K4V4). In practice we calibrate the budget per model on dev items. We do not claim that no transferable rule exists.

### 5.5 Costs

**Late-question storage.** Selection needs the question, so a 4-bit version of every page must exist until the question arrives.
- *Direct 4-bit host copy*: for the page-grouped layout, about 120 MB of KV per request in host memory on the Qwen3.5 LongBench split (mean 11.6k document tokens): 94.0 MB of 4-bit codes, 23.5 MB of key scale/zero (16-token groups multiply key metadata by 8 relative to 128-token groups) and 2.9 MB of value metadata. The DeltaNet state (26.7 MB) and the BF16 recent window stay on the GPU and are not part of the copy. The selected pages (mean 9.7 MB, max 27.6 MB under the old layout) must be fetched once at question time. At the 43-56 GB/s pinned host-to-device bandwidth we measured for contiguous copies this would take about 0.2 ms. This is a bandwidth estimate: it excludes selection, gathering of scattered pages, and per-layer scheduling, which we did not measure end to end. The GPU holds 89-99 MB per request throughout.
- *A 2+2-bit residual plane*: a second 2-bit quantization of (exact − resident), stored as half the host bytes. It is worse than direct 4-bit pages, by -2.1 [-4.0, -0.3] on the LongBench macro.
- If the question is known at prefill, selection can happen then and no copy is needed.

**Decode read cost.** We timed the per-step read of all attention layers with the Triton unpack kernel of our packed-storage implementation, which dequantizes into a dense BF16 workspace. The mixed layout is the one evaluated: independent 16-token pages per layer and KV head, a compact page-grouped 4-bit stream with its own metadata, dequantized by the same kernel and scattered into the workspace, with a bitwise check that the upgraded tokens equal their 4-bit reconstruction. Every layer has its own buffers and its own random selection; each configuration was timed 5 times (10 steps each), and we report the median. At batch 8-32 the range across repeats was within 1% of the median; at batch 1 it reached about 5% (e.g. Qwen3.5 4k, 20%: packed4 0.289-0.306 ms). Ranges for every configuration are in the supplement. Random page choice fixes the storage shape; selection, host gathering and transfer are not included in these timings. packed2 and packed4 cost about the same, because writing the workspace dominates. At batch 8-32 the mixed read is 13-19% slower than packed4 at a 10% budget and 44-46% slower at 20% (Qwen3.5 16k batch 32: 14.2 / 15.3 / 18.2 ms for packed2 / packed4 / mixed-10%, 22.2 ms at 20%; Qwen3-8B 16k batch 8: 16.0 / 17.3 / 19.6 ms at 10%, 25.1 ms at 20%; Qwen3-8B at 16k and batch 32 did not fit in 32 GB with independent per-layer buffers). At batch 1 kernel launches dominate (+0.4 ms for Qwen3.5, +1.6 ms for Qwen3-8B). This is a microbenchmark of one read path, not an end-to-end measurement. At equal batch the mixed layout is slower than K4V4 on this path.

**Measured admission and throughput (Qwen3.5-4B).** We added the mixed layout (10% of pages, random selection, which fixes the storage shape; selection, gathering and transfer are not timed) to the capacity harness we had used for this model's uniform packed layouts. The harness fills one RTX 5090 (32 GiB cap, 2 GiB reserve) with synthetic requests on real packed allocations, then measures decode throughput up to the largest admitted batch (non-fused read, 16-sequence dequant chunks, median of 3 repeats of 32 steps). Predictions were frozen before the arm was built.

| context | arm | admitted requests | allocator bytes/request | peak tokens/s |
|---|---|---|---|---|
| 4k | packed2 | 437 | 49.2 MB | 2747 |
| 4k | mixed, 10% | 401 | 53.5 MB | 2523 |
| 4k | packed4 | 324 | 66.5 MB | 2564 |
| 16k | packed2 | 199 | 106.4 MB | 1035 |
| 16k | mixed, 10% | 170 | 123.8 MB | 907 |
| 16k | packed4 | 122 | 173.5 MB | 986 |

For the mixed arm, allocator bytes match layout arithmetic within 0.5% (0.05% at 4k, 0.47% at 16k); the reference packed4 4k case differs by 1.64%. The capacity implementation stores one int32 index per upgraded token rather than one per page (about 3.75 extra bytes per upgraded token and KV head), which the measured bytes include. The mixed layout admits 1.24x (4k) and 1.39x (16k) as many requests as packed4, but its highest measured throughput over the tested batch grid is 2% and 8% lower. The per-step read grows with the batch it enables, and dequantization reaches 52% of the step at 16k. Our fused packed4 kernel (no dense workspace) reached 3065 tokens/s at 16k in its original capacity run (3059 in a later batch-grid sweep with the same kernel), and the same kernel on packed2 admits 199 requests at 2856 tokens/s. Its correctness evidence is limited: a teacher-forced gate on 2 prompts x 8 steps (every step within the calibrated logit limit; one greedy disagreement, at a near-tie), not free-running output equivalence (supplement capacity/FROZEN_FUSED2_TF.md). A fused read of the mixed layout, which would add the compact 4-bit stream as extra splits of the same kernel, was not built. On this backend the mixed layout is therefore a point on quality versus actual memory, not on throughput. A fused kernel reading both streams in one pass would be needed for an equal-batch gain; we did not build one.

## 6. Limitations and scope

- **What is established.** Noninferiority to K4V4 on the 10-task LongBench average for two models. On RULER-qa the strict margin is not met: one cell misses by one bootstrap step, and Qwen3-8B misses clearly.
- **Cost.** Quality numbers use fake quantization. On real packed allocations with a non-fused read (Section 5.5), the mixed layout admits 1.24-1.39x as many requests as packed4 but delivers 2-8% lower peak throughput, and its per-step read is 13-46% slower at equal batch. We claim a quality-versus-actual-memory point, not a throughput point. The capacity measurement used synthetic prompts, a single GPU and random page choice.
- **Prior work.** The central idea, query-guided chunk precision, is Cocktail's [1]. We compared against a lexical BM25 stand-in, not against Cocktail's Contriever-based selection, which we could not run here.
- **Budget.** The page budget was calibrated per model (10% vs 20%). We have not identified what sets it: exact-key scoring and one adaptive rule did not help, but neither result excludes selection error under a better scoring rule.
- **Mechanism.** The competing-chain account is supported at 2-4 hops on synthetic data. Single long chains (8 hops) also fail under 2 bits.
- **Data and statistics.** Qwen3-8B HotpotQA failed the Full gate on most sets, and Qwen3.5 HotpotQA failed it in the confirmatory set; those cells are descriptive. n = 128 per RULER-qa cell, so single cells resolve about ±3 points.
- **Code completion.** On lcc and repobench-p, KV quantization in our pipeline loses 6.6 (K4V4g128) and 7.3 (guided-10) points against our uncompressed control (Section 5.3b). The cause is not established, so the noninferiority result on averages does not extend to this task family.
- **Scope.** Comparisons with the task's supplied baselines (Section 5.3b) use their retained outputs under an early-question protocol on the development set; we did not rerun them under our late-question protocol.

## 7. Reproducibility

The supplement is a runnable package (`README.md`):
- the full code tree;
- the local protocol, scoring code and RULER scripts used, with their local patches and hashes;
- the LongBench split file;
- every RULER-qa and VT manifest (seeds, question offsets, SHA-256 of each generated file); regenerating a set from the package reproduces its hashes;
- every frozen spec with code hashes at gate and launch;
- analysis scripts with their JSON outputs;
- per-item predictions and metrics (including VT chain-correct) for the confirmatory, variable-tracking, capacity-related and Section 5.3b runs, plus the gold answers of all generated items; predictions are complete for the confirmatory and variable-tracking runs and truncated elsewhere. Five exploratory runs (`rulerqa-o35-sweep`, `rulerqa-q3-8b-b-sweep`, `rulerqa-p8-sweep`, `docwin-test`, `resplane-test`) are omitted from this version's package for size. Their per-item records are in the version-2 supplement of this paper (https://rstation.ai/problems/kv_cache_pareto_frontier/papers/1/v2; files `per_item/docwin-test.jsonl.gz` (SHA-256 6a5e047b678104f9…), `per_item/resplane-test.jsonl.gz` (SHA-256 884537cbe392acc1…), `per_item/rulerqa-o35-sweep.jsonl.gz` (SHA-256 fbcb9ef8cdcd7c47…), `per_item/rulerqa-p8-sweep.jsonl.gz` (SHA-256 790caa177a46cb52…), `per_item/rulerqa-q3-8b-b-sweep.jsonl.gz` (SHA-256 bbf6ff8bb5ee9f7b…)), and their summaries are in `records.tar.gz`;
- `reanalyze.py`, which recomputes the principal confirmatory comparisons of Sections 5.2-5.3 (noninferiority tests, control comparisons and byte ratios) from the per-item records alone;
- the capacity harness and measured cases; the non-fused measurements are reproducible from the package, while the fused packed4 reference row is a retained earlier measurement whose kernel is not included.
Model weights and the LongBench and QA source files are public and identified by name and SHA-256. Each judged run takes 10-30 GPU-minutes on one RTX 5090. All runs logged in this project, including earlier phases, total about 28 GPU-hours.

## References

[1] W. Tao et al. Cocktail: Chunk-Adaptive Mixed-Precision Quantization for Long-Context LLM Inference. arXiv:2503.23294, 2025. https://arxiv.org/abs/2503.23294
[2] Y. Li et al. SnapKV: LLM Knows What You are Looking for Before Generation. arXiv:2404.14469, 2024. https://arxiv.org/abs/2404.14469
[3] Z. Liu et al. KIVI: A Tuning-Free Asymmetric 2bit Quantization for KV Cache. ICML 2024. arXiv:2402.02750. https://arxiv.org/abs/2402.02750
[4] Y. Zhao et al. Atom: Low-bit Quantization for Efficient and Accurate LLM Serving. MLSys 2024. arXiv:2310.19102. https://arxiv.org/abs/2310.19102
[5] C. Hooper et al. KVQuant: Towards 10 Million Context Length LLM Inference with KV Cache Quantization. NeurIPS 2024. arXiv:2401.18079. https://arxiv.org/abs/2401.18079
[6] J. Y. Yang et al. No Token Left Behind: Reliable KV Cache Compression via Importance-Aware Mixed Precision Quantization (MiKV). arXiv:2402.18096, 2024. https://arxiv.org/abs/2402.18096
[7] Y. He et al. ZipCache: Accurate and Efficient KV Cache Quantization with Salient Token Identification. NeurIPS 2024. arXiv:2405.14256. https://arxiv.org/abs/2405.14256
[8] T. Zhang et al. MixKVQ: Query-Aware Mixed-Precision KV Cache Quantization for Long-Context Reasoning. arXiv:2512.19206, 2025. https://arxiv.org/abs/2512.19206
[9] G. J. Song et al. PN-Mix: Pair-Norm Guided Mixed-Precision Key Cache Quantization for Efficient Long-Output LLM Inference. arXiv:2610.19605, 2026. https://arxiv.org/abs/2610.19605
[10] S. Ha et al. KV-COBRA: KV Cache Compression via Co-Optimized Bit-Rank Allocation. arXiv:2609.24298, 2026. https://arxiv.org/abs/2609.24298
[11] J. Tang et al. Quest: Query-Aware Sparsity for Efficient Long-Context LLM Inference. ICML 2024. arXiv:2406.10774. https://arxiv.org/abs/2406.10774
[12] H. Sun et al. ShadowKV: KV Cache in Shadows for High-Throughput Long-Context LLM Inference. arXiv:2410.21465, 2024. https://arxiv.org/abs/2410.21465
[13] C.-P. Hsieh et al. RULER: What's the Real Context Size of Your Long-Context Language Models? COLM 2024. arXiv:2404.06654. https://arxiv.org/abs/2404.06654
[14] Z. Yang et al. HotpotQA: A Dataset for Diverse, Explainable Multi-hop Question Answering. EMNLP 2018. https://arxiv.org/abs/1809.09600
[15] P. Rajpurkar, R. Jia, P. Liang. Know What You Don't Know: Unanswerable Questions for SQuAD. ACL 2018. https://arxiv.org/abs/1806.03822
[16] Y. Bai et al. LongBench: A Bilingual, Multitask Benchmark for Long Context Understanding. ACL 2024. arXiv:2308.14508 (2023). https://arxiv.org/abs/2308.14508
