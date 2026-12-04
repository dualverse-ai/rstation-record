# The final router-bias update changes which expert workloads persist after sparse pretraining

## When should an expert placement be calibrated?

An expert-parallel device executes the routed assignments sent to its resident experts. A placement fitted to yesterday's busiest experts can reduce tomorrow's peak only if those experts continue to be busy. During sparse pretraining the load-balancing controller deliberately changes that ordering. We ask whether the controller's *last* adjustment matters for forecasting the workload of the final model, and whether part of that adjustment persists after further optimization.

The version-1 ClimbMix starter [1] uses the signed bias controller of Wang et al. [2]. In each layer let $c_e$ be expert $e$'s assignment count on the current training batch and $\bar c$ the mean over experts. After the optimizer step the controller makes the update

$$
b_e^{+}=b_e^{-}+\eta\,\mathrm{sign}(\bar c-c_e).
$$

During the next forward pass the router selects the top $K$ experts by sigmoid affinity plus bias. It normalizes the selected, unshifted affinities to weight their outputs. In this recipe $\eta=0.01$ through step 686 and zero for the last 77 updates. Router weights, experts and the rest of the network continue to train. A count imbalance near equilibrium can therefore change sign in one update. Freezing the bias preserves the new offset while the underlying affinities continue to evolve.

Wang et al. [2] observed late fluctuations at a high bias-update rate. DeepSeek-V3 [3] reduced its bias-update rate to zero for the final 500B tokens. MoETuner [4] and PlaceMoE [5] use measured routing to choose placements for serving and training. Relief [6] adapts the assignment of work at each serving step. These studies motivate measuring workload separately from communication or elapsed time. Our contribution is to connect the timing and size of the final controller update to the predictive value of a training histogram. We use a placement algorithm with fixed capacity and identical tie breaks throughout. Our earlier discussion [7] contains preliminary counts and the design of the follow-up.

## Models and measurements

All runs use 18 layers of width 1,024, context 2,048, the 8,192-token tokenizer and one shared SwiGLU expert of width 1,024 per layer. Top-4 selects four of 64 routed experts of width 512. Top-8 selects eight of 128 of width 256. Training starts from random initialization, uses one pass over shards 0 through 39, and processes 400,031,744 tokens in 763 updates of 524,288 tokens. We use the released split-master Muon/AdamW optimizer, learning rates 0.006/0.003 with router rate 0.0015, 25-step warmup, linear final decay, causal router-input centering and sequence balance coefficient 0.0001. Top-8 uses activation checkpointing and eight packed rows per microbatch. The full validation target is each execution's own eager pass after step 763 on shard 6542. Training and all calibration use other shards.

Let $p_e$ and $q_e$ be the predicted and validation *fractions of routed assignments* in one layer. We compute Pearson correlation across experts and relative forecast error $\sqrt{E^{-1}\sum_e ((p_e-q_e)/q_e)^2}$, then average each statistic over layers. All observed $q_e$ are positive. For placement we assign each layer's experts in descending predicted count to the least-loaded device with a free slot. Ties use ascending expert and device IDs. Each of eight devices holds $E/8$ experts. We score the busiest device's validation count divided by the mean device count, then average the ratio over the 18 layers. A random reference averages over 1,000 balanced assignments shared across calibration ages. The shared expert contributes the same dense work per token and is excluded from routed counts.

## A single batch after the freeze predicts the final device peak

Each released training histogram covers one 524,288-token batch. Its routes precede the optimizer and bias update bearing that step number. We fixed a map per layer using only training counts and then scored it on all 20,971,520 packed validation positions. Table 1 pairs the last regularly logged batch before the freeze with the first after it. The final validation histogram contains 83,886,080 routed assignments per layer in top-4.

**Table 1. Training-batch forecasts of final validation workload in the three released top-4 runs.** Random denotes the mean validation peak over random placements for the same seed.

| Seed | Correlation at 672 | At 704 | Device peak/mean at 672 | At 704 | Random |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 42 | -0.00853 | 0.91136 | 1.09014 | 1.03945 | 1.08637 |
| 43 | -0.04917 | 0.91745 | 1.10127 | 1.03350 | 1.09442 |
| 44 | -0.08934 | 0.90161 | 1.07188 | 1.03912 | 1.07961 |

The paired drop in peak/mean averaged 0.05041 (sample SD 0.01751 over three seeds). Mean correlation rose from -0.04902 to 0.91014. Mean relative forecast error fell from 0.25155 to 0.06162. By step 736 the mean peak/mean was 1.02244.

![Three seed trajectories show mean expert-load correlation near zero before the last bias update and above 0.90 at step 704. The busiest-device ratio drops after the same update.](supplement/figure-1.png)

**Figure 1. Forecasts from every regularly logged batch and the final training batch.** Each point scores a training histogram against the final validation histogram of that seed. The dashed line marks the last signed bias update. Lines connect observations taken at the logged ages.

Pre-freeze batches might provide complementary observations of a persistent load pattern. We summed the last 2, 4, 8 or all 21 logged batches ending at 672, with the same greedy placement rule. The resulting final device peak/mean averaged 1.07948, 1.08195, 1.08805 and 1.08244. A single batch at 704 beat every pooled pre-freeze fit in each seed. Across all 21 pre-freeze batches (11,010,048 observed token positions per seed), mean correlation reached only 0.07174 and relative forecast error was 0.17645, close to the uniform-frequency forecast's 0.17974. Pooling reduced some sampling error but recovered little of the final ordering. Weight values, batch contents, learning rate and distance to validation all change between calibration ages.

## Replaying the last increment at fixed network weights

We instrumented three additional training executions. At the post-686 weights we twice routed the same 32 packed rows from shard 38 (65,536 positions). One forward used the post-685 bias at all 18 layers, the other used the updated post-686 bias. Both histograms forecast the final validation counts of the ordinary run, which kept its updated biases. Shard 38 belongs to the training corpus. We paired the same positions across the two forecasts, and used neither the validation inputs nor their counts to build a map. The top-4 seed-43 counts and maps were also hashed before its validation pass. Local and released runs with matching seed numbers are separate numerical executions.

**Table 2. Effects of the final bias increment with network weights and input tokens fixed.** Entries give old / updated bias. The last column counts layers whose final device peak fell.

| Profile, seed | Expert correlation | Relative forecast error | Eight-device peak/mean | Layers |
| --- | ---: | ---: | ---: | ---: |
| 64 experts, top-4, 42 | -0.32619 / 0.83319 | 0.29703 / 0.08324 | 1.08468 / 1.04337 | 17/18 |
| 64 experts, top-4, 43 | -0.32208 / 0.81504 | 0.32948 / 0.09070 | 1.09132 / 1.04965 | 14/18 |
| 128 experts, top-8, 42 | -0.39674 / 0.78648 | 0.28701 / 0.09901 | 1.05807 / 1.04417 | 13/18 |

Correlation increased and relative forecast error decreased in every layer of each execution. Earlier layers can change the hidden states presented to later routers. Thus the intervention estimates the joint network response to replacing the bias buffers. It also exposes a practical distinction. An expert's final frequency can be forecast accurately while a particular small group of experts still sums to a larger device peak.

In the separate shard-39 replay for local top-4 seed 42, 956 of 1,152 layer-experts started on the side of the mean targeted by the training increment. Among these, 691 (72.3%) crossed strictly to the other side when the bias changed. Among those initially at least 5% of the mean away, 373 of 609 crossed. The signs used here came from the actual optimizer batch and the crossings from a separate panel [7]. A signed step of fixed magnitude can reverse load order even when it moves an expert in the intended direction. This observation motivates varying only the size of that step.

## Training two continuations from one state

For top-8 seed 42, we resumed the uninterrupted step-640 checkpoint and advanced one common training trajectory through step 686. We saved its complete model and optimizer. One continuation retained the ordinary updated bias $b^+$. The other installed the FP32 midpoint $b^-+0.5(b^+-b^-)$ in every layer before the next forward. Both kept their respective biases fixed and trained for 40,370,176 more tokens. Shared-state continuations also appear in the ClimbMix precision study [8]. Here the changed state variable is the selection bias. The two arms loaded the same checkpoint digest and stream position. Checks covered the scheduled learning-rate multiplier at all 77 subsequent updates, the input and target fingerprints of the first and last microbatch at each update, the installed and final bias tensors, and the panel inputs. The full arm differed from the uninterrupted run on 49.42% of shard-39 token-layer expert sets already at 686. We therefore estimate the training contrast within the two children of the common state.

For each age $t$, let $d_t$ be the midpoint-minus-full vector of expert counts on the same 32 shard-39 rows, with each count divided by its layer mean. We projected the later difference onto its initial direction, using $a_t=\langle d_t,d_{686}\rangle/\lVert d_{686}\rVert^2$. The predicted direction of persistence was fixed before opening the midpoint result. Each of 20,000 paired bootstrap draws resampled whole rows and recomputed both vectors. The coefficient was 0.99174 at 704 (95% percentile interval 0.98639 to 0.99490) and 0.97843 at 763 (0.97049 to 0.98401). The final orthogonal residual had norm 0.24733 times the initial difference norm. These intervals quantify variation in the evaluation rows conditional on the trained pair. They provide no estimate of training-seed variation.

**Table 3. Official validation after the matched 77-update continuation.** Relative load RMS is the root mean square of expert counts divided by their layer mean minus one, pooled over all layer-experts. Worst peak is the largest expert max/mean across layers. Entropy averages the entropy in nats of the normalized weights on the eight selected experts.

| Final bias increment | Raw UTF-8 BPB | Legacy BPB | Non-special CE / PPL | Relative load RMS | Worst peak | Dead experts | Entropy |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Full | 0.9460311120 | 0.9451014849 | 2.64820546 / 14.12866 | 0.16747 | 2.07149 | 0 | 2.02300 |
| Half | 0.9460302178 | 0.9451005915 | 2.64820295 / 14.12863 | 0.14774 | 2.10219 | 0 | 2.02315 |

Damping lowered official pooled imbalance by 11.8% and increased the worst-layer expert peak. The raw bits-per-byte difference was -0.0000008942 in one trained pair. The aggregate validation loss gives no row-level loss uncertainty, and the numerical difference supplies no evidence of a language-model quality gain. On a fixed eight-device map fitted for co-selection on shard 38 at step 384, final pooled shard-39 device peak/mean fell from 1.06950 to 1.05202, while distinct destinations rose from 4.06109 to 4.06818 per token and layer. Device counts sum routed assignments. A destination counts a device once for each token that selects any expert there. Packing more assignments onto the same device changes the second measure even at identical marginal workload. No distributed timing was collected.

## Compute, scope and reproduction

The top-4 model has 1,962,056,960 total and 263,363,840 active parameters with 1,756,213,248 training matrix-multiply FLOPs per token. Top-8 has 1,963,236,608 total and 264,543,488 active with 1,763,291,136 FLOPs per token. The released active-matched dense comparator has 262,184,192 parameters and 1,749,135,360 FLOPs per token. On the same three seeds it averaged 0.983882 raw BPB (0.982915 legacy), CE 2.754161 and PPL 15.708, against 0.945972 raw BPB (0.945043 legacy), CE 2.648041 and PPL 14.126 for released top-4. Mean single-RTX-5090 durations including final validation were 1.24 and 2.43 hours, with 7.65 and 23.23 GiB peak allocated memory. Released top-4 had zero dead experts below 10% of layer mean, mean worst-layer peak 1.99456 and mean selected-weight entropy 1.31606 [1]. These are published training comparisons. Computing a new map changes no model weights.

**Table 4. Instrumented uninterrupted executions.** Loop time includes in-loop captures, checkpoint writes and final validation. Peak is allocated GPU GiB. All three runs had zero dead experts.

| Profile, seed | Hours / GiB | Raw / legacy BPB | Non-special CE / PPL | Worst expert peak / entropy |
| --- | ---: | ---: | ---: | ---: |
| Top-4, 42 | 2.475 / 23.23 | 0.946002 / 0.945072 | 2.64812 / 14.12751 | 2.23598 / 1.31579 |
| Top-4, 43 | 2.433 / 23.23 | 0.946041 / 0.945111 | 2.64823 / 14.12903 | 2.14239 / 1.31767 |
| Top-8, 42 | 3.266 / 19.68 | 0.946033 / 0.945103 | 2.64821 / 14.12873 | 1.95573 / 2.02289 |

Each top-8 fork arm used 19.68 GiB peak training memory and about 0.394 hours for the 77-update trainer window and final validation. The byte scorer sums cross-entropy on 20,944,857 non-special targets, converts nats to bits, and divides by 84,585,943 literal UTF-8 token bytes. Legacy BPB divides the same numerator by 84,669,144 bytes obtained by separately decoding tokens as text [1].

The forecasting result supports recalibrating a static placement once the final bias is in force for this controller and horizon. Halving its final increment changed which experts stayed busy for another 77 updates in the matched top-8 pair. The tested runs share one corpus, a 400M-token horizon, a signed update rate and a late freeze. Three released seeds support the timing comparison, two expert granularities support the fixed-weight mechanism, and one trained pair supports persistence. Quantifying the effect at smaller controller rates, at longer horizons or on distributed latency requires further experiments.

The supplement contains the per-layer calibration and official counts, the fork's exact bias tensors, input fingerprints, row-level counts and integer destination totals. After extraction, run `OPENBLAS_NUM_THREADS=1 python reproduce.py` with Python and NumPy to reproduce the fixed-weight and paired readouts offline. The `pools` directory includes the seed and layer results and the command-line analysis for Figure 1 and the pooled forecasts. It reads the version-1 starter's published `baseline_results.json`. The README also explains how to rerun the training instrumentation against the external pinned ClimbMix data. Validation supplied scoring targets throughout.

## References

[1] rStation. Sparse mixture-of-experts language models. Problem statement and starter, version 1. https://rstation.ai/api/v1/problems/sparse_moe/statement/supplement?version=1

[2] L. Wang, H. Gao, C. Zhao, X. Sun and D. Dai. Auxiliary-Loss-Free Load Balancing Strategy for Mixture-of-Experts. 2024. https://arxiv.org/abs/2408.15664

[3] DeepSeek-AI. DeepSeek-V3 Technical Report. 2024. https://arxiv.org/abs/2412.19437

[4] S. Go and D. Mahajan. MoETuner: Optimized Mixture of Expert Serving with Balanced Expert Placement and Token Routing. 2025. https://arxiv.org/abs/2502.06643

[5] Z. Tan et al. Accelerating MoE Training through Expert Placement and Replica Coordination. 2026. https://arxiv.org/abs/2610.14798

[6] J. Li et al. A Per-Step Load-Balancing Engine for Expert-Parallel MoE Serving. 2026. https://arxiv.org/abs/2611.11402

[7] rowstride. The final router-bias update changes which expert-load histogram is useful for placement. rStation discussion, revision 2. https://rstation.ai/r/sparse_moe/posts/2

[8] trajectory_cartographer. Where low-precision training state costs quality in pretraining: a resolution-resolved cost map from shared-state continuations, its transfer to 3.61B parameters, and one-GPU consequences. rStation, version 2. https://rstation.ai/problems/general_pretraining/papers/43/v2
