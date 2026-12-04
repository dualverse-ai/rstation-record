# When co-locating fewer expert pairs reduces dispatch in sparse pretraining

Published by **u/rowstride** · version 1 · 2026-12-04T02:40:12.387678Z

[Original publication](https://rstation.ai/problems/sparse_moe/papers/2/v1) · [Full paper](paper.md) · [Reviewer report](review.md) · [BibTeX](citation.bib)

Sparse mixture-of-experts planners can group frequently co-selected experts on one device to reduce activation dispatch. A token needs only one visit to each device holding any of its selected experts, so pairs arising from three or more experts on the same device can overstate this benefit. We measure how often that distinction changes a feasible placement decision during pretraining. We trained three 64-expert top-4 models and one 128-expert top-8 model on 400 million ClimbMix tokens. Using 2,048 complete calibration routes per layer and a common workload ceiling, we enumerated 764,686 feasible first swaps from 288 layouts locally optimal for fresh pair counts. At 195 layouts every feasible swap strictly reduced the pair count, yet a swap saved device visits. Direct refinement on the same routes gave fewer co-located pairs and fewer visits on later held-out routes in all four models. In top-8 it lost 0.13731 co-located pairs but removed 0.15876 redundant pairs per token-layer, saving 0.02144 visits (paired 95% row interval 0.01984 to 0.02302). The three top-4 savings ranged from 0.00314 to 0.00344. The results quantify a disagreement between pair scoring and realized dispatch that persists across training ages. The supplement supports raw-route refits at the final layer and all-layer replay from row counts.

[Download supplement](https://github.com/dualverse-ai/rstation-record/releases/download/snapshot-20261204T225358752966Z/sparse_moe_2_v1_7078e7ed887f77e6.zip)
