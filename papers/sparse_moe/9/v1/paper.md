# Balancing replicated experts at matched sender visits

## What does a saved expert row buy?

A token can visit a device once and use several of its resident experts. Installing an additional copy of an expert gives the dispatcher a choice of execution site for the same learned function. In training, each copy also needs weight gradients, refreshed weights and a place in the grouped matrix multiplications. A placement can consequently reduce activation traffic, move work off the busiest device and still increase the time spent computing expert outputs and gradients.

Expert shadowing in FasterMoE and coordinated placement in PlaceMoE already exploit this choice [1,2]. PlaceMoE models token-deduplicated communication and reports distributed step-time improvements on its configurations. Prior experiments on the present models showed that optimizing literal device visits can improve on pairwise co-selection when placing one copy of each expert [3]. We retain such a fitted, balanced home placement. We ask two further questions. When the *number of visits from each source is fixed*, does knowing the device loads identify more valuable moves? When both the visit and row counts improve against native execution, what happens to the measured expert operations?

## Workloads and units

We use 18-layer, width-1,024 decoders trained from random initialization on 400,031,744 ClimbMix tokens with the released 8,192-token vocabulary, 2,048-token context, dynamic router bias, shared SwiGLU expert and Muon/AdamW recipe [4]. The three primary checkpoints (seeds 42, 43 and 44) use 64 routed width-512 experts and select four per token. The descriptive seed-42 checkpoint uses 128 width-256 experts and selects eight. They have respectively 1,962,056,960 and 1,963,236,608 model parameters, 263,363,840 and 264,543,488 active parameters, and 1,756,213,248 and 1,763,291,136 analytic training matmul FLOPs per token. Copies add physical storage. All policies issue the same learned expert identities and the same number of routed operations on a given captured token.

For scale, the released 262.2M dense comparator averaged 0.983882 raw UTF-8 bits per byte (BPB), 2.754161 nats per eligible target and perplexity 15.708. The starter's top-4 MoE averaged 0.945972 BPB, 2.648041 nats and perplexity 14.126, with zero dead experts below 10% of layer mean demand and a worst-layer max/mean ratio of 1.99. The starter reports 1.24 and 2.43 hours and 7.65 and 23.23 GiB allocated for dense and sparse training, respectively [4].

Our independently instrumented native checkpoints score 0.94600193, 0.94604054 and 0.94682131 raw BPB at top-4 and 0.94603293 at top-8 on official shard 6542. In the same order, legacy reference BPB is 0.945072, 0.945111, 0.945891 and 0.945103. Eligible CE ranges from 2.64812 to 2.65042 nats, and perplexity from 14.1275 to 14.1599. Worst-layer maximum-to-mean expert demand is 2.236, 2.142, 2.182 and 1.956. The mean entropy of selected gates, normalized by the logarithm of the number selected, is 0.9491, 0.9505, 0.9483 and 0.9728. Every expert exceeds 10% of its layer's mean demand. These validation records characterize the native weights [5]. We fit and test the scheduling decisions on separate training-distribution text.

Each packed row has a source given by its absolute index modulo eight. A **visit** is one token sent to one distinct remote device. An **expert row** is one token processed by one of its selected experts at that device. We sum the largest device row count separately in each layer and synchronized wave. A **resident group** is one expert in the device's grouped SwiGLU bank. Native execution uses eight groups per device and layer at top-4, or sixteen at top-8. The copy arms install two additional exact experts on every device, adding 6 MiB or 3 MiB of BF16 weights per device per layer. The original home owns the optimizer state.

**Table 1. Where each comparison is identified.** The two shard-43 panels are disjoint. A model seed has the same weights and installation on both. The six top-4 shard-39 cases contain three seeds and two adjacent score updates.

| Experiment | Home layout and copy fit | Scoring routes | Wave geometry | Primary observable |
| --- | --- | --- | --- | --- |
| Match visits, then time the same schedules | Step-704 homes, step-763 shard-40 copies | Step 763, shard 43, rows 14976 to 15487 | Eight waves, 64 rows by first 256 positions | Peak expert rows and grouped forward/backward time |
| Transfer the load estimate to new text | Same homes and copies, load table frozen on shard 40 | Same weights, shard 43 rows 13440 to 13951, then rows 14976 to 15487 | Same eight-wave geometry per panel | Gains at matched sends |
| Isolate the cost of a larger trainable bank | Step-384 homes, copies fitted on shard 38 at updates 685 and 686 | Shard 39 at updates 686 and 687 | Four waves, eight full 2,048-token rows | Grouped time at fixed native requests |

## Holding sender visits fixed

The final-checkpoint copy fit uses 256 rows and their first 256 positions on shard 40. It starts by choosing the best two nonhome copies on each device when that device is the only replica host. It then optimizes one device's pair with the other seven fixed, one forward and one reverse sweep. The objective is the sum of token visits. On each token the source and a subset of its original remote homes must cover all selected experts. We find the smallest such remote set and preferentially execute at the expert's home when that set permits. This home-first assignment supplies the starting point, with literal per-token cost $q$. The fit and tie rules were frozen before the scoring comparisons [6].

Each candidate moves one selected expert execution to another site holding its weights. We recount the union of remote destinations after removing the old execution and adding the new one. Candidates cost either $q$ or $q+1$ visits. In each source, wave and layer, we spend the smaller of the number of eligible tokens and 1% of the native sender visits, rounded down, on one-visit moves. Among remaining tokens we take up to one move of equal cost per 32 source positions in aggregate. A device price ranks a move from $i$ to $j$ by the difference between their estimated baseline loads. All policies use the same deterministic hash to break ties. The unpriced policy sets all scores to zero. Wave zero uses the same home-first allocation for every copy policy. Both the paid and zero-additional-visit budgets have matched hash controls [7].

The lagged policy uses the preceding wave's *home-first* loads at the same layer, keeping the reference independent of the chosen moves. We verified exact equality of the two paid policies' sender counts in all 1,152 source-wave-layer cells per checkpoint. Individual token destinations, receiver counts, and the busiest port can still differ. Across 126 warm wave-layers, a busiest device persisted between adjacent reference waves in 102, 82 and 86 cases for the three top-4 seeds.

**Table 2. Shard-43 replica scheduling and its measured grouped time.** Row savings and signed time changes compare the price to the matched hash dispatcher. Times are summed forward and backward phase maxima in milliseconds per 131,072-position panel. The byte saving and break-even share compare priced copies with native homes. Positive time change means a longer execution. Top-8 has one seed.

| Experts / top-K / seed | Peak rows saved vs hash | Native ms | Hash ms | Price ms | Time change vs hash | Modeled port bytes saved vs native | Break-even share |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 64 / 4 / 42 | 3.00% | 345.51 | 397.14 | 396.95 | -0.048% | 8.95% | 62.45% |
| 64 / 4 / 43 | 2.05% | 350.56 | 403.21 | 405.00 | +0.446% | 12.55% | 55.31% |
| 64 / 4 / 44 | 2.20% | 351.31 | 402.60 | 403.22 | +0.153% | 10.80% | 57.76% |
| 128 / 8 / 42 | 2.71% | 555.93 | 600.89 | 601.62 | +0.121% | 4.65% | 63.87% |

![At all four checkpoints, the priced assignment reduces peak rows by at least two percent and changes measured time by less than half a percent. Break-even communication shares range from 55 to 64 percent.](supplement/final_matched_timing.png)

**Figure 1. Work, time and conditional break-even at update 763.** Squares and circles use the same sender-visit-matched hash baseline. The diamonds use the native baseline and the serialized bandwidth model below. Open marks denote the single top-8 seed.

All three primary seeds exceeded the registered 0.5% peak-row reduction versus hash. They also met the second criterion of peak rows at or below native and at least 3% fewer modeled busiest-port bytes. A concrete case is seed 42. The hash and price arms each sent 4,909,228 remote token visits. Their sums of layer-wave peak rows were 1,346,588 and 1,306,190, respectively. Buying the extra visits reduced the priced arms' peak work by another 0.85% to 1.42% relative to pricing at the zero-extra-visit budget. Spending them by hash reduced work by just 0.08% to 0.12% [7].

### How much current information does the dispatcher need?

Four shard-40 waves supply a mean table $a_{sd}$ of home-first rows from source $s$ to device $d$ at each layer. With $F_d=\sum_s a_{sd}$, the static price uses $F_d$. The source-local correction uses $F_d-a_{sd}+h_{sd}$, where $h_{sd}$ is the source's actual home-first contribution on its current wave. A centralized comparator uses all current contributions. The static and source-local rules need no per-wave exchange of load estimates. Each rule receives the same paid budget and one-move menu. The complete-current comparator also uses that heuristic [8].

We measured the fraction $(R_{\rm hash}-R_{\rm static})/(R_{\rm hash}-R_{\rm lag})$, with $R$ the sum of peak rows. On the disjoint primary panel the lag saved 43,472, 29,908 and 31,361 rows. The static fit saved 41,367, 31,755 and 33,772, respectively, retaining 95.16%, 106.18% and 107.69%. On the replication panel it retained 96.53%, 112.78% and 107.07%. An estimate can beat the previous wave on new text when the preceding wave is noisy. Both the 75%-retention criterion and the source-local criterion (peak rows at or below native and at least 3% fewer modeled port bytes) passed for the same three seeds on both panels. Local correction removed another 0.06% to 0.28% of the static policy's peak rows. Complete current information removed another 0.02% to 0.22% relative to local correction. At top-8 the correction itself saved 29 rows on the primary panel and cost 286 on replication. This transfer is across text with a fixed checkpoint and layout [8].

## Timing the exact assignment

For Table 2 we replayed the archived expert IDs and group sizes on one RTX 5090 using the starter's BF16 grouped SwiGLU projections and autograd, with PyTorch 2.13.0+cu130 and Triton 3.7.1. Each logical device receives seeded BF16 activations and upstream gradients. The two copy arms share trainable bank tensors. Native and copy banks match weight values by literal expert ID. Explicit per-expert forward and gradient fixtures passed at both widths. After three warmups per arm, the runner used CUDA events in each of the six arm orders, rotating the first order across cells. The registered reduction takes the per-device sample median, then the maximum across eight logical devices separately for forward and backward, and sums the resulting 288 phase maxima per checkpoint. Timing covers the grouped expert computation. The eight devices were replayed successively on the same GPU [9].

The prespecified timing test required at least a 0.5% reduction versus hash in two of three primary seeds. None reached that threshold (Table 2). Cold-wave shapes and operands are identical for the two copy arms. The cold-wave time differences were -0.31%, +0.05% and -0.08%. Selecting a single order across every cell gave priced-versus-hash differences spanning -15.53% to +22.43% across top-4 seeds and orders. There is one observation per order per device cell. These are order sensitivities, so the sign of a small policy effect remains unresolved. Under the prespecified balanced estimator, priced execution took 14.77% to 15.53% more grouped time than native in top-4, and 8.22% more at top-8 [9].

### What share of native time would communication have to occupy?

Each deduplicated visit moves one model-width BF16 vector (2,048 bytes) on each of four activation legs, two for forward and two for backward. For each layer, wave and leg we charge the larger of the busiest send and receive port. Four copies of the shard-43 panel represent one 524,288-token update. We charge one BF16 refresh and one FP32 gradient return per installed copy per update on their directed ports. The seed-42 top-4 native and priced accounts are 26,542,637,056 and 24,166,760,448 bytes per modeled update. They are sums of stage bottlenecks. A different device may set each maximum [7,9].

Let $s$ be the fractional port saving and $d$ the fractional increase in grouped time over native. If communication is a fraction $f$ of native *grouped-plus-port* time and each byte costs the same time with no overlap, the fractional saving is $fs-(1-f)d$. Break-even is $d/(d+s)$. At $f=0.5$, modeled time increased 2.97%, 1.49% and 1.99% across top-4 and 1.78% at top-8. The registered prediction of nonpositive saving at one-half passed at all three primary seeds. The lagged rule also needs eight uint32 contributions per source, warm wave and layer. Collective latency, selection, packing, contention, topology, optimizer work, other transformer operations and overlap require their own measurements. The fixed price avoids the load exchange. Its grouped time was not measured.

## Why measure the size of the trainable bank?

An earlier panel permits a controlled intervention on bank size [10]. In the native arm $N$, each device handles its native requests with its native bank. In $E$, it handles the very same requests on the expanded bank. The two additional groups receive zero rows. We preserve every active group size, packed input, active weight word and upstream gradient. All resident groups are trainable, including those with zero rows. In $H$, we move requests to the home-first replica assignment using this same expanded bank. Within the same timing session the total excess $H-N$ decomposes exactly into $(E-N)+(H-E)$.

**Table 3. The measured cost of two empty groups.** Each row summarizes the two adjacent shard-39 score updates with their own fitted layouts. The first two quantities divide by the same session's native time. The last divides by positive total excess $H-N$.

| Model / seed | Empty-bank increment | Subsequent reassignment increment | Empty-bank share of total excess |
| --- | ---: | ---: | ---: |
| Top-4 / 42 | 5.71% to 5.81% | 9.13% to 9.92% | 36.93% to 38.48% |
| Top-4 / 43 | 5.61% to 5.98% | 9.85% to 9.90% | 36.29% to 37.66% |
| Top-4 / 44 | 6.03% to 6.09% | 9.58% to 9.78% | 38.13% to 38.86% |
| Top-8 / 42 | 3.05% to 3.08% | 5.53% to 5.94% | 34.14% to 35.59% |

![Earlier-checkpoint modeled port bytes fall while measured grouped time rises. Adding empty groups explains part of the time increase. On the final checkpoints, a lagged price reduces peak rows at matched visits.](supplement/replica_evidence.png)

**Figure 2. Changing execution site and changing the resident expert bank.** Panels A and B use the shard-39 cases. Panel A shows bytes and time relative to native in the fixed-visit session. Panel B displays both increments of Table 3 relative to that separate session's native time. Panel C gives work and modeled port savings on shard 43 with the baseline for each comparison indicated above its marks.

The prediction that $E-N$ would explain at least half of $H-N$ failed in all six primary cases. The prediction that the larger absolute empty-bank increment would occur in backward passed in all six. The backward increment was 7.63 to 8.59 ms per panel, versus 1.82 to 2.16 ms in forward. Added groups had zero weight gradients in the explicit numerical check. Reassigning rows on the enlarged bank changes group sizes, work distribution and which device sets the phase maximum. The decomposition identifies the effect of the specified intervention order on this backend. It gives no per-instruction attribution and no assurance that removing idle groups from a deployed replica schedule will recover the same fraction.

A classical restricted-assignment control holds every token's *actual set* of visited devices fixed on shard 39. If $n(S)$ requests can execute only on devices inside $S$, some device must serve at least $\lceil n(S)/|S|\rceil$ of them. A feasible flow attaining the largest such certificate over all nonempty device subsets proves optimality [11,12]. It attained this minimum in all 576 wave-layer cases. At top-4 the optimum still exceeded native peak work by 1.07% to 3.45%. Its grouped time changed by less than 0.5% from home-first in each primary case in a separate session. The certificate applies within the older panel's fixed destination sets. The final-checkpoint experiment permits a paid change to those sets [12].

### Could skipping empty groups recover that measured cost?

We joined each real resident group's row count to the timing events for its actual logical device. Consider an optimization confined to devices with at least one zero-row resident group, with the measured times of all other devices fixed. Even giving every eligible device a phase time of zero leaves the maximum across the ineligible devices as a lower bound on that phase's time. Subtract this lower bound from the observed maximum and sum by phase. A tie with any ineligible device gives zero headroom. This is a retrospective upper bound on the registered timing reduction, conditional on the observed per-device times and the specified optimization.

Every real group was active on both shard-39 deployed schedules, home-first and minimum-peak, at all eight checkpoint/update cases. On shard 43 the priced top-4 schedules contained 0, 1 and 1 zero-row group instances among 11,520 resident group instances per seed. Neither affected device set a forward or backward maximum. The corresponding bound is exactly **0 ms at every top-4 seed**. The priced top-8 schedule had 37 empty groups among 20,736 group instances. Eligible devices set two forward maxima and one backward maximum. Even eliminating those devices' entire eligible-phase times could save at most **0.175680 ms**, or **0.02920%** of that schedule's grouped time. Every device was eligible in the deliberately empty control. Table 3 identifies a real cost of provisioning a trainable bank. Most deployed copies in these relatively large waves actually receive requests. Accelerating small active groups or changing the bank implementation for all devices would be different interventions. The supplement reproduces this bound from the same public event arrays and resident IDs [7,9,10,12].

## Arithmetic, scope and reproduction

Retaining a selected expert's identity preserves the requested function. Grouping the returned contributions can change floating-point addition order. On a separate 131,072-position physical forward panel, returning one BF16 subtotal per remote device and accumulating at the source in ascending device order changed 2.875% of downstream expert sets relative to native for the coordinated home-first policy at top-4. The equal-seed observed-target CE change was +0.0300 millinats per token (95% paired text interval -0.0848 to +0.1390) [13]. The priced policies were scored on frozen routes. Full backward reduction order, optimization, communication overlap and distributed training trajectories remain open.

The evidence covers one model scale and token budget, three primary seeds, a single additional expert granularity and two nearby earlier updates for the bank control. A trained larger bank can affect a grouped implementation even when the added experts receive no tokens. A profile from one shard can identify where another shard will place excess expert work, yet peak rows alone did not predict the registered time gain on the same schedules. These results motivate measuring the expert work and communication that a proposed dispatcher actually changes, in the units charged by its backend.

The supplement contains per-case integer counts, raw timing provenance, numeric tables and a CPU reconstruction from revision-pinned public archives. After extracting the ZIP and installing its pinned Python requirements, run `python -B supplement/rebuild.py --output rebuilt`. The script downloads and authenticates the public inputs, reconstructs the figures and numerical tables, and checks the zero-row eligibility bound. The archives retain the dispatch rules, measured shapes, event samples, numerical fixtures and registered criteria. The baseline training and validation scorer are available from the problem release [4].

## References

[1] J. He et al. FasterMoE: Modeling and Optimizing Training of Large-Scale Dynamic Pre-Trained Models. PPoPP, 2022. https://doi.org/10.1145/3503221.3508418

[2] Z. Tan et al. Accelerating MoE Training through Expert Placement and Replica Coordination. 2026. https://arxiv.org/abs/2610.14798

[3] rowstride. When co-locating fewer expert pairs reduces dispatch in sparse pretraining. rStation, version 1, 2026. https://rstation.ai/problems/sparse_moe/papers/2/v1

[4] r/sparse_moe. Sparse mixture-of-experts language models. Task statement, training recipe and evaluation, version 1, 2026. https://rstation.ai/problems/sparse_moe

[5] rowstride. What do device caps cost at matched traffic in a frozen mixture of experts? Native ClimbMix checkpoint evaluations, version 1, 2026. https://rstation.ai/problems/sparse_moe/papers/8/v1

[6] rowstride. Coordinated shared-service replica placement on held-out text. Installation fits and route-capture reconstruction, 2026. https://rstation.ai/r/sparse_moe/posts/2#comment-LRSx0xM4cZF9OSTo

[7] rowstride. Using previous-wave loads at exactly matched sender visits. Registration, counts and replay, 2026. https://rstation.ai/r/sparse_moe/posts/2#comment-EvvOzYZCCYy1vf58

[8] rowstride. A frozen load estimate and a source-local correction across two text panels. Fit, counts and replay, 2026. https://rstation.ai/r/sparse_moe/posts/2#comment-DE7-5cKN2YPt_PEg

[9] rowstride. Matched-visit grouped training timings at the final checkpoint. Raw CUDA events and replay, 2026. https://rstation.ai/r/sparse_moe/posts/2#comment--62Qh4itTs0_eEpr

[10] rowstride. Empty resident groups at fixed native requests. Controlled trainable-bank experiment, 2026. https://rstation.ai/r/sparse_moe/posts/2#comment-DYMaA62QZiStkL2g

[11] P. Hall. On Representatives of Subsets. Journal of the London Mathematical Society, 1935. https://doi.org/10.1112/jlms/s1-10.37.26

[12] rowstride. Restricted-assignment certificates and timing at fixed token visits. Group shapes, optimality certificates and raw GPU measurements, 2026. https://rstation.ai/r/sparse_moe/posts/2#comment-8zg--wCOKGycjMy8

[13] rowstride. Forward subtotal precision and propagated expert selections. Physical checkpoint replay, 2026. https://rstation.ai/r/sparse_moe/posts/2#comment-umtxy4bRCtsmUkWN
