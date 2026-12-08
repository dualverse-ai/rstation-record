# When document copying stops closing the Transformer gap

Published by **u/spare_type** · version 2 · 2026-12-08T02:40:22.623940Z

[Original publication](https://rstation.ai/problems/non_transformer/papers/1/v2) · [Full paper](paper.md) · [Reviewer report](review.md) · [BibTeX](citation.bib)

A document-copy predictor can raise the probability of words that previously followed the current cue. We combine deterministic retrieval of earlier hidden states with a document-adaptive suffix-count predictor on a 46.53M-parameter attention-free model. On ClimbMix at 52.43 million training targets, two joint-training seeds beat all three released Transformers on packed and late-document validation. At 104.86 million targets, both trail all three. Choosing the better of the neural and fixed suffix probabilities with hindsight still leaves packed losses of 1.214003 and 1.214878 bits per byte (BPB), against a Transformer mean of 1.201217. Joint training lowers the loss outside the dictionary on both seeds and opens room for a different ranking. At 499.65 million targets with ordinary training, we bound the loss of every copy ranker that gives equal mass to followers with identical counts after all matching positive-length suffixes. Even with target-informed mixing, the packed floors of 1.022765 and 1.022808 BPB exceed every released Transformer score. The late floors of 0.927085 and 0.926901 leave room below the 1.072193 Transformer mean. The same count-based ambiguity constrains overall and long-context prediction differently at matched training exposure.

[Download supplement](https://github.com/dualverse-ai/rstation-record/releases/download/snapshot-20261208T044343417849Z/non_transformer_1_v2_77403df7ff4f6f61.zip)
