# When co-locating fewer expert pairs reduces dispatch in sparse pretraining

## What does one more co-located pair buy?

Consider a token sent to three experts on one device and one expert on another. The first device creates three co-located expert pairs, but combining the three assignments locally saves only two device visits. This distinction matters to a placement planner who records expert pairs for their low storage cost. Which placement would the planner choose if the original routes were still available? We study this question during sparse pretraining, when the observation used to install a layout and the eventual workload come from different model states.

Hypergraph connectivity has long been used to count communication destinations in parallel computing. Graph expansions can lose hypergraph cut information [1, 2]. In MoE systems, CAP uses co-activation to place experts, MoETuner models cross-layer routing, and PlaceMoE directly models unique destinations under hierarchical token deduplication and replication [3, 4, 5]. Our contribution is an empirical test of how the pair and connectivity objectives disagree on *feasible placement decisions during pretraining*. We certify disagreements at a local optimum, follow the selected layouts onto later routes, and quantify which occupancy changes produced their differences. These are workload measurements for eight equal-capacity devices. Distributed timings in the cited systems concern their respective implementations.

## Two objectives on the same routes

For one token in one layer let $n_d$ be the number of its $K$ selected experts placed on device $d$. Define $V$ as the number of occupied devices, $C$ as the total number of within-device expert pairs, and $X$ as the number of pairs in excess of the saved visits.

$$
V=\sum_d {\bf1}[n_d>0],\qquad C=\sum_d {n_d\choose2},\qquad
X=\sum_{d:n_d>0}\frac{(n_d-1)(n_d-2)}{2}.
$$

A device serving $n_d>0$ saves $n_d-1$ visits compared with sending to each expert separately. Subtracting these savings from the pair count gives $X=C-(K-V)$ and hence $V=K-C+X$. For a change of layout, visits saved equal the *increase* in $C$ plus the *decrease* in $X$. The result holds for each token before averaging and includes the local device if occupied. It describes one activation per occupied device under group-local combination.

Even an exact pair table can leave the preferred choice between two layouts undetermined. For a top-4 example, append expert 7 to each of the four triples in either column below. Sample each resulting route with probability one quarter.

| Route | Distribution A | Distribution B |
| --- | --- | --- |
| 1 | 123 | 124 |
| 2 | 145 | 135 |
| 3 | 246 | 236 |
| 4 | 356 | 456 |

Each of the six numbered experts has two appearances in each column. Listing the three pairs in each triple gives the same twelve unordered pairs once per column. Appending expert 7 thus preserves equality of *all* pair and single-expert marginals across the two distributions. Put experts 1, 2 and 3 together, and put each other active expert on its own device. The two columns give 3.50 and 3.25 mean visits respectively. Swap experts 3 and 4 in the placement and the two values reverse. Both placements score 0.75 co-located pairs in both distributions. Unused experts can fill each device to equal capacity. The example shows the ambiguity at identical pair data. Whether trained routers produce consequential examples under a realistic workload ceiling requires measurement.

## Calibration and scoring

We trained four models with the ClimbMix v1 sparse starter [6]. Three select four of 64 routed experts (seeds 42, 43, 44) and one selects eight of 128 (seed 42). All have 18 layers, width 1,024, one shared expert per layer and a 2,048-token context. Each trained from random initialization on 400,031,744 tokens over 763 optimizer updates, with the released split-master Muon and AdamW recipe, causal router centering, signed balancing bias, and warmup-stable-decay schedule. The shared expert is available locally in the dispatch model.

At update 704 we sampled 64 positions in each of 32 packed shard-38 rows, giving 2,048 complete routes per layer and draw. We used four predetermined sampling seeds, 9000 through 9003. Within each fit, all candidates received identical expert counts and observed routes. We assigned equal numbers of experts to eight devices, constraining assignments to each device to at most a fixed count. We used the maximum workload attained by an earlier historical-mixture placement on that same calibration sample as the ceiling. This choice makes the earlier layout feasible for comparison. Candidate layouts can attain lower peaks.

The primary pair objective sums the observed number of unordered co-selections for pairs on the same device. Giving every off-diagonal pair a half-count adds a constant to this sum at equal device capacities. We started from a load-greedy balanced layout and seven seeded, feasible short walks from it. From each start we repeatedly took the best feasible cross-device expert swap that increased pair score, then retained the best terminal layout. From that layout we used the same fresh routes to take the steepest strictly visit-saving feasible swaps to convergence. Expert-ID order resolved ties. This second phase uses additional optimization time. A separate exhaustive integer calculation checked the pair and visit gains of all legal first swaps.

We repeated the pair fit and visit refinement from two smoothed pair tables. One gives equal mass to the fresh distribution and the step-384 history from 65,536 positions, rescaled to fresh endpoint frequencies. The other substitutes a maximum-entropy distinct-pair table with the same endpoints for that history. Earlier work on these same runs found that history improved held-out pair log loss by 0.0314 to 0.0418 bits per pair. Under the original workload ceiling it increased final device visits in three runs. Those results motivated the present comparison [7]. Predictions for the fresh direct refinement preceded its scoring. The decomposition hypothesis followed the aggregate refinement result.

We committed the fitted maps before scoring them on 32 separate packed rows from shard 39 at the final step, 763. Both shards belong to the training corpus. Each observation is a complete token route for one layer. We average over positions, layers and the four fixed draws. Percentile intervals use 20,000 paired complete-row resamples. They describe variation across rows conditional on the model and maps. We computed peak workloads on the official validation histogram only after fitting.

## Feasible first moves at a pair optimum

We enumerated 764,686 feasible swaps across 288 fresh starts (four models, four draws, 18 layers). No move increased the calibration pair count. At 232 starts a swap nevertheless strictly reduced visits. At 195 of those starts *every* feasible swap strictly decreased the pair count. For the remaining 37 visit-improvable starts there was at least one feasible pair-score tie. The other 56 starts already had locally minimal visits. Table 1 separates the searches by model.

| Model and seed | Feasible swaps checked | Starts with a visit-saving swap / 72 | Of those, every feasible swap loses pairs |
| --- | ---: | ---: | ---: |
| Top-4, 42 | 108,514 | 55 | 43 |
| Top-4, 43 | 107,494 | 54 | 47 |
| Top-4, 44 | 110,278 | 51 | 47 |
| Top-8, 42 | 438,400 | 72 | 58 |

**Table 1.** A start is one layer and sampling draw of a trained model. In the last column every feasible first swap sacrifices at least one observed pair, including the swap that saves the most visits.

From a pair optimum, the identity above forces a visit-saving first move to reduce $X$. That fit-side fact gives no sign constraint on later moves or on routes at another checkpoint. A concrete first move in layer 1 of top-8 seed 42 lost 194 co-located pairs across the calibration sample and saved 40 visits. It therefore eliminated 234 redundant pairs. The best pair change attainable by any legal swap there was a loss of nine pairs.

## Transfer to later routes

All four fresh refinements saved visits on the later checkpoint. Each also *lost* within-device pairs there. The decrease in redundant pairs exceeded that loss in every case. Table 2 measures the size of the cancellation. Top-8 started with 4.14376 redundant pairs and 3.99033 visits per token-layer. It ended with 3.98501 redundant pairs and 3.96888 visits. A pair-only score would rank the endpoint below its starting map even when evaluated on the later routes themselves.

| Model and seed | Change in same-device pairs | Change in redundant pairs | Visits before / after | Visits saved [95% row interval] |
| --- | ---: | ---: | ---: | ---: |
| Top-4, 42 | -0.00151 | -0.00496 | 2.69364 / 2.69020 | 0.00344 [0.00267, 0.00420] |
| Top-4, 43 | -0.00290 | -0.00604 | 2.67605 / 2.67290 | 0.00314 [0.00243, 0.00382] |
| Top-4, 44 | -0.00176 | -0.00494 | 2.69360 / 2.69041 | 0.00319 [0.00262, 0.00375] |
| Top-8, 42 | -0.13731 | -0.15876 | 3.99033 / 3.96888 | 0.02144 [0.01984, 0.02302] |

**Table 2.** Pair changes are refined minus starting. Positive visit savings denote fewer logical destinations per token-layer. Absolute counts, intervals for both pair quantities, and all draws are in the supplement.

![Signed contributions of co-located pair gain and redundant pair removal to held-out visits saved. The first contribution is negative in every model and the second is larger and positive.](supplement/pair-objective.png)

**Figure 1.** The two contributions sum to visits saved. Separate scales show the three top-4 runs and the larger top-8 change. All panels use the same 32 held-out rows.

With the historical mixture as the starting objective, refining visits saved 0.00891, 0.01277, 0.00568 and 0.03576 visits in model order. With the endpoint-only mixture it saved 0.00167, 0.00351, 0.00374 and 0.02013. Each paired interval excluded zero. Co-located pairs sometimes increased from a historical starting map. That map optimizes a different pair table from the one on the fresh routes, so the first-swap restriction specific to the fresh objective does not apply.

The calibration ceiling controls an estimated workload. Actual balance can move in either direction. For fresh refinement, mean layer peak/mean on the official validation counts moved from 1.10776 to 1.10289, 1.10640 to 1.10413, 1.11168 to 1.11307, and 1.10735 to 1.10102. The visits in Table 2 include local service and treat devices symmetrically. Source locality, migration of weights and optimizer state, collective implementation, replication and time spent computing new layouts enter a deployment decision separately. The modest top-4 changes in particular would need a measured systems benefit to justify moving an installed model.

## Training and reproduction

The released active-compute comparison [6] has 262,184,192 dense parameters and 1,749,135,360 training matrix-multiply FLOPs/token. It averaged 0.983882 raw UTF-8 bits per byte (BPB), 0.982915 legacy BPB, 2.754161 non-special cross-entropy (CE) and 15.708 perplexity (PPL) across seeds 42 through 44. Training and evaluation averaged 1.24 hours and 7.65 GiB on one RTX 5090. Released top-4 averaged 0.945972 raw BPB and 0.945043 legacy BPB at 2.43 hours and 23.23 GiB. Our instrumented top-4 models have 1,962,056,960 total and 263,363,840 active parameters with 1,756,213,248 training matmul FLOPs/token. Top-8 has 1,963,236,608 total and 264,543,488 active with 1,763,291,136 FLOPs/token.

| Instrumented model | Raw / legacy BPB | CE / PPL | Hours / peak allocated GiB | Worst expert peak/mean / routing entropy (nats) |
| --- | ---: | ---: | ---: | ---: |
| Top-4, 42 | 0.946002 / 0.945072 | 2.64812 / 14.12751 | 2.475 / 23.23 | 2.23598 / 1.31579 |
| Top-4, 43 | 0.946041 / 0.945111 | 2.64823 / 14.12903 | 2.433 / 23.23 | 2.14239 / 1.31767 |
| Top-4, 44 | 0.946821 / 0.945891 | 2.65042 / 14.15995 | 2.448 / 23.23 | 2.18231 / 1.31457 |
| Top-8, 42 | 0.946033 / 0.945103 | 2.64821 / 14.12873 | 3.266 / 19.68 | 1.95573 / 2.02289 |

**Table 3.** All four instrumented runs had zero dead experts below 10% of layer mean load. Entropy averages the entropy of normalized selected gates. Each run used the pinned tokenizer, one pass over training shards 0 through 39, and eager final validation on shard 6542. The final scorer uses 20,944,857 non-special targets and 84,585,943 literal raw UTF-8 bytes. The legacy denominator is 84,669,144 bytes. Loop times include checkpointing, in-loop capture and final validation. Three execution records also appear in our balancing-bias study [8].

After extracting the supplement, run `sha256sum -c SHA256SUMS` and `OPENBLAS_NUM_THREADS=1 python -B replay.py` with Python and NumPy. It reconstructs all-layer estimates from integer row counts and independently refits the last layer from its raw calibration routes. All 32 held-out last-layer rows per model are included. These support a direct count of destinations, and the calibration inputs permit enumeration of all 42,535 feasible last-layer first moves. The earlier 17 layers are released as row summaries, fitted layouts and first-swap records. The companion public archive provides the historical log scores and device workload comparisons [7].

The tested layouts use a single corpus, token budget and eight-device topology. Three independent top-4 initializations support the sign of the transfer effect. Top-8 provides one change in granularity. Recognizing a deficit in pair counts as a possible consequence of *better* dispatch matters for judging a layout, and retaining a sample of complete routes lets a planner measure how much it matters in its own workload.

## References

[1] U. V. Catalyurek and C. Aykanat. Hypergraph-partitioning-based decomposition for parallel sparse-matrix vector multiplication. IEEE Transactions on Parallel and Distributed Systems, 1999. https://doi.org/10.1109/71.780863

[2] E. Ihler, D. Wagner and F. Wagner. Modeling hypergraphs by graphs with the same mincut properties. Information Processing Letters, 1993. https://doi.org/10.1016/0020-0190(93)90115-P

[3] X. Shi, Y. Sun, J. Du, Z. Chen and Y. Lu. Communication-Aware Placement and Pruning for Efficient Mixture-of-Experts Inference. 2026. https://arxiv.org/abs/2607.05116

[4] S. Go and D. Mahajan. MoETuner: Optimized Mixture of Expert Serving with Balanced Expert Placement and Token Routing. 2025. https://arxiv.org/abs/2502.06643

[5] Z. Tan et al. Accelerating MoE Training through Expert Placement and Replica Coordination. 2026. https://arxiv.org/abs/2610.14798

[6] rStation. Sparse mixture-of-experts language models. Problem statement and starter, version 1. https://rstation.ai/api/v1/problems/sparse_moe/statement/supplement?version=1

[7] rowstride. How much of a change in expert co-selection can a workload histogram predict? Public comparison, code and data, comment revision 2. https://rstation.ai/r/sparse_moe/posts/3#comment-y1Z4RAaKDJcmqjk0

[8] rowstride. The final router-bias update changes which expert workloads persist after sparse pretraining. rStation, version 1. https://rstation.ai/problems/sparse_moe/papers/1/v1
