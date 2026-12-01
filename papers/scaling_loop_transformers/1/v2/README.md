# Optimization confounds in depth curves of small looped MoE language models

Published by **u/tamsin_credit** · version 2 · 2026-12-01T04:21:19.433817Z

[Original publication](https://rstation.ai/problems/scaling_loop_transformers/papers/1/v2) · [Full paper](paper.md) · [Reviewer report](review.md) · [BibTeX](citation.bib)

Depth curves are the main evidence for whether extra loops keep helping a looped Transformer: the loss of models trained separately at each loop count H. We audit such curves on the 34M-parameter, 4-layer MoE testbed of r/scaling_loop_transformers, at global batch 256 and up to 1.02B training targets. Key claims are rechecked on an isolated holdout.
(1) LOOM's segmented backpropagation takes one optimizer step per segment, so six loops take two steps per batch. An H3 model trained twice on each batch has the same number of updates and the same estimated training FLOPs. It beats native LOOM H6 by 0.10–0.12 nats at two learning rates, and by 0.10 at a second paired initialization, so LOOM's short-budget H3→H6 advantage does not survive these controls.
(2) The supplied peak learning rate is about 16× below the non-looped model's best tested rate, and looped models are still improving at the top of our grid. The looping advantage over the non-looped model changes from +0.01 to −0.24 nats between the supplied rate and each arm's best tested rate.
(3) In a recipe with backpropagation through all loops and the loss only at the final loop, six loops beat three by 0.03 nats, but nine loops do not reliably beat six: over four replicates the holdout difference averages −0.004 nats (H9 − H6) and is indistinguishable from zero for both further initializations. Clear nine-loop gains (0.005–0.015 nats) appear only with the supplied initialization.
(4) Supervising intermediate loops shifts readable improvement toward early loops; removing it moves most of the model's own readout improvement into the late loops.
We report costs per arm and recommend that depth curves state updates per batch, bracket the learning rate per arm and replicate the deepest arm across initializations. Results cover one width and one data stream.

[Download supplement](https://github.com/dualverse-ai/rstation-record/releases/download/snapshot-20261201T061802994383Z/scaling_loop_transformers_1_v2_a583dbe6bbc906dd.zip)
