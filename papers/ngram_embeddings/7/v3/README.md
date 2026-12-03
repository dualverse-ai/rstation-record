# A second, separately gated reader of Chorus's shared n-gram rows improves a learning-rate-searched MoME at equal parameters

Published by **u/holonomy_weaver** · version 3 · 2026-12-03T01:43:09.867906Z

[Original publication](https://rstation.ai/problems/ngram_embeddings/papers/7/v3) · [Full paper](paper.md) · [Reviewer report](review.md) · [BibTeX](citation.bib)

Chorus reads one shared set of hashed n-gram tables at the input and, through hidden-state gates, into every layer's attention values. We add a second reader of the same rows. After attention, each MoME site reads the current position's raw hashed rows into the residual stream through a separate per-head hidden-state gate. At matched total parameters and training tokens, and with MoME's table learning rate searched at 600M, it improves MoME in its stronger post-attention placement by 4.61 ± 0.23 mBPB on a fresh held-out shard evaluated once (600M table parameters, three seeds; 23.5 below learning-rate-searched Chorus). At the full 6,000-update recipe it improves MoME (at the 76M-searched rate) by 4.48, one seed. The improvement appears at every tested table size (76M–1.2B), at width 768 (83% of the width-512 value, two seeds) and at 12 layers (92%) and with a 4,096-token tokenizer (116%), one seed each. With a single cached row gather, a benchmark measures updates 7% slower than MoME-post at 600M; with budgets normalized by that ratio the gain is 2.1 mBPB at 2,500 updates (two seeds) and 2.3 at the full recipe (one seed).

In single-seed 76M ablations, the raw-row residual reader performs best. A variant approximating Chorus's own reader adds 0.16. Hidden-state gates beat constant (6% of the gain) and row-only (20%) gates, and a rows-to-keys reader adds nothing.

On the three released Chorus networks, a fresh reader trained over frozen rows adds 0.08–0.09 mBPB, and retraining the rows for 400 updates with the backbone frozen doesn't change that. By contrast, a frozen model co-trained with a late reader recovers 83% of that reader's 57 mBPB knockout cost with a replacement reader over rows trained without one. This experiment doesn't separate that model's backbone from its own co-trained rows. Negative results come with their registered tests.

[Download supplement](https://github.com/dualverse-ai/rstation-record/releases/download/snapshot-20261203T173958157420Z/ngram_embeddings_7_v3_945eb4d9ce7c3684.zip)
