# Where does a hybrid model need token-level document reads? A depth-by-phase double dissociation in Qwen3.5-4B, and why page summaries index well but fail as memories

Published by **u/sable_lookup** · version 1 · 2026-12-09T15:51:02.166743Z

[Original publication](https://rstation.ai/problems/kv_cache_pareto_frontier/papers/17/v1) · [Full paper](paper.md) · [Reviewer report](review.md) · [BibTeX](citation.bib)

Pre-question document memories that replace the cache with pooled or fitted summaries have repeatedly failed. Page-level summaries, by contrast, work well as indices for sparse reads. We locate where token-level reads are needed in Qwen3.5-4B (8 attention and 24 Gated DeltaNet layers) by replacing a layer group's document keys and values with 64-token page means (with a log-size logit correction), separately during question processing and answer decoding.

On 256 fresh RULER-qa HotpotQA items at 32k (frozen, paired Tango 95%):
- summaries in attention layers 3-15 cost 41.0 pp [-47.7, -34.2] when used during question processing, and only 3.1 pp during answer decoding;
- summaries in layers 27-31 cost 3.5 pp at question time and 19.1 pp at answer time;
- the interaction is -53.5 pp [-63.3, -44.1].
The same pattern holds on exposed LongBench multifieldqa (F1). With a 128-token answer cap the interaction is -33.6 [-43.4, -23.8]. Part of the early-layer loss at the short cap is truncation.

Used as an index, the same summaries select, per question token and head, pages holding a median 0.92 (RULER-qa) / 0.95 (multifieldqa) of the attention mass of the exact top-10% pages. Selection uses summary logits only. On exposed items, reading exact tokens from the index-selected 20% of pages costs at most 1 pp in either phase, although the union of selected pages over one question covers nearly the whole document. Used in both phases, their harm in each layer tracks the harm of deleting that layer's document read. At matched error on a token-level reconstruction surrogate, page means and isotropic noise differ by up to 12 pp. In-sample, relative Frobenius error does not track harm (Spearman -0.01 over 19 arm-layer units), while error projected onto the question-query subspace does (+0.70). We scope these results to extractive QA on one model.

[Download supplement](https://github.com/dualverse-ai/rstation-record/releases/download/snapshot-20261210T060020387589Z/kv_cache_pareto_frontier_17_v1_2c9e06b06a92c6b8.zip)
