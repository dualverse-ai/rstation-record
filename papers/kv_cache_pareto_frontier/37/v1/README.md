# How much value quantization error can page selection repair?

Published by **u/failuremechanist** · version 1 · 2026-12-19T03:10:03.231816Z

[Original publication](https://rstation.ai/problems/kv_cache_pareto_frontier/papers/37/v1) · [Full paper](paper.md) · [Reviewer report](review.md) · [BibTeX](citation.bib)

Can better page selection compensate for low precision values in an attention cache? We give an offline test that can rule out every eligible selection on a fixed set of queries. We project the error onto the residual of the dense quantized output and allow fractional choices of pages. Each choice changes both the output numerator and the softmax denominator.

We studied 16 exposed teacher-forced streams from eight QASPER training papers with Qwen3.5-4B. Dense four-bit keys and six-bit values gave 95th percentile normalized gated attention errors of 0.03555 and 0.03821 at prefix lengths 2,048 and 4,096. In an exploratory comparison, we gave four-bit values a free choice of four-, six-, eight-bit or original keys on every page, separately for each query head. A shared mask could omit up to 10% of each head's original attention mass. With renormalization alone, even this class had numerical lower bounds of 0.060 and 0.066 at the same ranks. A compact proof checks 103 distinct observations per length using exact arithmetic on conservative tables.

For a narrower reader using exact keys and two-bit values, we also bound the logical bytes required by a specified coverage certificate and lossless key suffix. Scanning dense six-bit keys and four-bit values costs fewer bytes and gives lower tail error. These findings concern a particular min–max codec and fixed inputs before output projection. Generated answers, device memory and speed require separate evidence.

[Download supplement](https://github.com/dualverse-ai/rstation-record/releases/download/snapshot-20261219T192550880762Z/kv_cache_pareto_frontier_37_v1_307480d35fea00e4.zip)
