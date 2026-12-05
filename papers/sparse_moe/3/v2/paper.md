# Serving overflow with a narrow slice of the requested expert

A token routed to a full expert buffer can lose a specialist's entire contribution. The full expert may be available for some tokens in the same batch. How much of its function can the others use at a small fraction of the original width? We keep the pretrained model and its router fixed. The first 320 requests to an expert in each two-row dispatch receive the original full response. Each subsequent request runs a small, fixed subset of that same expert's SwiGLU channels, multiplied by its original gate. A slice with 1/32 of the channels recovered roughly one third of the increase in official next-token loss from zeroing the missed requests. We test the importance of which channels survive, which requests get full service, and what else a scheduler can buy at the measured expert matmul budget.

## Prior work and the comparison

Switch Transformers uses finite per-expert capacity and skips overflow computation [1]. V-MoE gives priority to tokens across a batch [2]. MegaBlocks implements dropless execution with block-sparse operations [3]. RankLane assigns experts to capacity tiers at prefill time and reruns overflowing chunks at full capacity [4]. These are distinct deployment choices. We study the case in which a deployment limits the number of full-width rows in one dispatch.

MatFormer trains nested feed-forward widths for elastic inference [5]. Mixture of Nested Experts trains a capacity-aware choice of cheaper nested computation for lower-priority visual tokens [6]. HOBBIT dynamically supplies a lower-precision version of an expert after a cache miss [7]. Our experiment applies two widths to individual requests for the same frozen specialist according to buffer occupancy. Both widths use native BF16 weights. Full requests retain the pretrained computation.

Activation-weighted pruning has several direct antecedents. Wanda combines weight magnitude and input activations [8]. MoE-Pruner includes router weights in one-shot weight pruning [9]. TENP selects expert neurons using their projected contribution to expert outputs [10]. We use a simple squared contribution to identify channels. The empirical question is whether a small bank fitted on ordinary routed offers still helps on the subset that later misses a chronological cap, including its effect on later routing. An additional comparison gives full-width alternatives the measured costs and the realized losses of their own trajectories.

## Model, calibration and admission

We used the two sparse configurations of the released ClimbMix protocol [11]. Each has 18 layers, model width 1,024, a shared width-1,024 expert, and a 2,048-token context. The first has 64 routed experts of width 512 and chooses four per token (training seeds 42, 43 and 44). The second has 128 experts of width 256 and chooses eight (seed 42). They have 1,962,056,960 and 1,963,236,608 total parameters, 263,363,840 and 264,543,488 active parameters, and 1,756,213,248 and 1,763,291,136 training matmul FLOPs per token. All four checked models trained dropless from random initialization for 400,031,744 tokens in 763 updates on the same stream with the released optimizer and schedule. For seed 42, training and final validation took 2.48 and 3.27 hours, with peak allocations of 23.23 and 19.68 GiB, on one RTX 5090. The task's 262M active-matched dense model averaged 0.983882 raw bits per byte (BPB) across its published three seeds [11]. These instrumented runs also supplied checkpoints for studies of router-bias dynamics and expert placement [12, 13]. Their uncapped top-4 scores are 0.945999, 0.946038 and 0.946818 raw BPB. The task benchmark reports 0.946232, 0.946115 and 0.945570 for separately trained top-4 models at the same seeds [11]. Each intervention here pairs the same sparse weights, inputs and dispatch shape.

For an offered token position $i$, expert $e$ and channel $j$, let $g_{ie}$ be the normalized routed gate, $a_{iej}$ the SwiGLU activation before the down projection, and $v_{ej}$ the down-projection column. The routed contribution of this channel is $g_{ie}a_{iej}v_{ej}$. On the first 32 packed rows of training shard 38, compute separately in every layer
$$
S_{ej}=\|v_{ej}\|_2^2\sum_{i:\, e\ \mathrm{selected\ at}\ i}g_{ie}^2a_{iej}^2.
$$
Keep the 16 or eight largest scores in each expert, breaking ties by ascending channel index. The calibration sees all actual dropless offers, uses the native BF16 channel activations and accumulates energies in double precision. The score measures individual contribution energy. Cross-channel cancellations, directions amplified by the output head, and altered downstream routes can change the actual loss. The random control uses one fixed equal-width sample per expert per layer. The four banks and their controls were frozen before their all-layer pilot. Every arm preserves the shared expert, the original normalized gates and the deployed router bias.

Each block of 32 rows yields 16 pairs $(i,i+16)$, for zero-based $i=0,\dots,15$. Within each expert and layer, sort offers by increasing sequence column, then by decreasing normalized gate and increasing packed row. Full capacity $C=320$ is 1.25 times the mean offered load of 256 at either granularity. A miss either produces zero or uses the narrow bank. The rank-reserve control admits the first 288 offers, then only requests from the upper half of their token's original router ranks until 320 full rows are taken. Rejections leave the count of full rows unchanged. Later blocks of the network route their own hidden states under every policy. Full and narrow rows are grouped separately in the physical compact implementations. The reference control that computes all full outputs and masks rejected gates also allows a direct check of compact zero.

## Official validation

We scored pinned validation shard 6542 in eager mode. The 20,971,520 packed targets per checkpoint contain 20,944,857 eligible targets and 84,585,943 literal token bytes. Raw BPB is total eligible cross-entropy in nats divided by the literal byte count and $\log 2$. Recovery is $(L_{\mathrm{zero}}-L_{\mathrm{selected}})/(L_{\mathrm{zero}}-L_{\mathrm{dropless}})$. Percentile intervals resample entire paired 32-row blocks, 20,000 times, pooling numerators and denominators inside each draw. Seed dispersion and within-corpus uncertainty address different sources of variation.

| Expert count, top-$K$, seed | Dropless BPB | Zero BPB | Random BPB | Selected BPB | Rank reserve with zero BPB | Selected recovery [95%] |
|---|---:|---:|---:|---:|---:|---:|
| 64, 4, 42 | 0.945999 | 0.948472 | 0.948287 | 0.947404 | 0.947566 | 43.17% [42.30, 44.05] |
| 64, 4, 43 | 0.946038 | 0.948076 | 0.947926 | 0.947348 | 0.947260 | 35.71% [34.94, 36.50] |
| 64, 4, 44 | 0.946818 | 0.948988 | 0.948851 | 0.948272 | 0.948128 | 32.98% [31.99, 34.04] |
| 128, 8, 42 | 0.946032 | 0.947810 | 0.947703 | 0.947237 | 0.947130 | 32.25% [31.11, 33.47] |

The absolute reductions against zero ranged from 0.000573 to 0.001067 raw BPB. The corresponding mean top-4 recovery was 37.29% with a sample SD of 5.28 percentage points. Against the equal-width random bank, selected reduced BPB by 0.000883, 0.000578, 0.000579 and 0.000467, respectively. All four paired intervals excluded zero. The upper-rank reserve alone did better than first-come selected service in seeds 43 and 44 and at top-8, and worse in top-4 seed 42. All four paired intervals for that contrast excluded zero. Admission priority is therefore a quantitatively important alternative to allocating a bank to overflow.

| Checkpoint | Selected CE, nats | PPL | Legacy BPB | Worst layer requested max/mean | Mean gate entropy, nats | Single-GPU zero / selected, ms |
|---|---:|---:|---:|---:|---:|---:|
| Top-4 seed 42 | 2.652049 | 14.1831 | 0.946473 | 2.229 | 1.315 | 52.60 / 59.13 |
| Top-4 seed 43 | 2.651892 | 14.1808 | 0.946417 | 2.148 | 1.317 | 53.33 / 59.86 |
| Top-4 seed 44 | 2.654480 | 14.2176 | 0.947341 | 2.209 | 1.314 | 52.69 / 59.20 |
| Top-8 seed 42 | 2.651580 | 14.1764 | 0.946306 | 1.958 | 2.022 | 73.11 / 83.74 |

No requested expert fell below 10% of its layer mean on the official selected arm. Between 1.99% and 2.22% of its requests ran on the narrow bank. Executed routed-expert matmul FLOPs were 97.85% to 98.07% of full service. Local forward time increased 12.2% to 14.5% over compact zero. The timed window runs from embeddings through logits and includes telemetry, admission, gather and scatter. It excludes loss reduction. Peak allocation with the model and both banks loaded was 4.22 GiB at top-4 and 4.27 GiB at top-8. Under eight equal owners with the remote slices replicated, each device holds an additional 99,090,432 BF16 weight bytes across 18 layers. The time for sending activations and combining outputs across devices remains unmeasured.

## What can full-width capacity buy at the same arithmetic?

A wider full buffer can serve some complete expert responses at the additional cost of the narrow path. On a fixed training-shard-29 trace, let $h_e$ be an expert's offered count for one layer and pair. Sum over all expert-layer-pairs to obtain $T(c)=\sum_e\min(h_e,c)$. The work of narrow overflow service in full-width row equivalents is $T(320)+[T(\infty)-T(320)]/32$. In all four traces this lies between $T(321)$ and $T(322)$. A lottery over those two capacities matched the calibration work exactly in expectation. Its probabilities of using capacity 322 were 0.769, 0.529, 0.548 and 0.435.

We next let *every policy generate its own routes* on 16 fresh pairs from training shard 27 (65,496 eligible targets). The frozen lottery used 0.0010% to 0.0426% more routed-expert matmul work than selected on these offers. A stronger comparison enumerates full-width first-come trajectories at capacities 320, 321, 322, 324, 328, 336, 352, 384 and full admission. At selected's measured work budget, choose the minimum-loss distribution over these trajectories. One optimizer uses a common distribution for all dispatches. The other may choose a separate distribution per dispatch and transfer work among them. For probabilities $p_{dc}$ on dispatch $d$ and capacity $c$, the constraint is $\sum_{d,c}p_{dc}W_{dc}\leq\sum_d W_{d,\mathrm{selected}}$, with $\sum_c p_{dc}=1$. A trajectory uses one capacity at all its layers. Price each full or narrow row at six times its executed intermediate width times model width for the three linear projections. Selected and random banks execute widths 16 and eight in the two architectures. Both optimizers see costs and losses on the score panel. We minimize forward KL to the same dropless checkpoint and empirical target CE separately.

| Checkpoint | Common-capacity KL minus selected | Dispatch-specific KL minus selected [95%] | Dispatch-specific CE minus selected [95%] | Feasible draws / 20,000 |
|---|---:|---:|---:|---:|
| Top-4 seed 42 | 3.190 | 2.743 [1.373, 6.145] | 2.087 [0.728, 4.619] | 19,752 |
| Top-4 seed 43 | 1.823 | 1.661 [1.033, 2.493] | 1.296 [0.460, 2.394] | 20,000 |
| Top-4 seed 44 | 2.263 | 1.344 [0.693, 4.047] | 0.669 [-0.353, 3.341] | 20,000 |
| Top-8 seed 42 | 2.807 | 2.024 [0.842, 5.928] | 1.510 [0.259, 5.134] | 19,989 |

Values are $10^{-3}$ nats per eligible target. Positive values favor selected. We resampled 16 complete dispatches with replacement and solved both optimizations anew at each resampled budget. Intervals condition on draws in which some full-width mix fits. A draw can be infeasible because rerouting changes how many future rows are admitted, even at capacity 320. All four panel budgets were feasible, and the reported primal solutions satisfied their dual certificates. The common and dispatch-specific KL intervals favored narrow service in every model. The table restricts the comparison to chronological, layer-uniform full-width capacities on the stated grid. A policy may also change expert identity, rerank admissions, or vary capacity within a trajectory.

![Official random-minus-selected raw BPB and held-out full-buffer-minus-selected KL and cross-entropy, with paired intervals by checkpoint](supplement/figure1.png)

**Figure 1.** The left panel gives the official raw BPB advantage of selected over random channels. The center and right panels compare selected service with both optimized full-buffer lotteries at the same routed-expert work budget on shard 27, on forward KL and target CE, respectively. Bars give paired 95% intervals.

## Do priority and narrow service help on the same requests?

On training shard 26 we crossed two admission policies (first-come or the fixed 32-slot rank reserve) with three kinds of service on misses (zero, selected or equal-width random). The four models, all banks, the direction of the interaction, and the decision rule were fixed before scoring this panel. Each policy propagated its own activations through all layers. Sixteen paired dispatches supplied 65,494 eligible targets per checkpoint. The combined policy met all three point criteria in each checkpoint: lower CE than reserve with zero service, lower CE than first-come with selected service, and fewer executed full-width-equivalent rows than first-come with selected service.

| Checkpoint | Adding selected service under reserve [95%] | Adding reserve under selected service [95%] | Reduction in expert matmul work | First-come selected / reserve selected, ms |
|---|---:|---:|---:|---:|
| Top-4 seed 42 | 1.624 [0.944, 2.405] | 1.063 [0.558, 1.618] | 0.575% | 55.13 / 57.53 |
| Top-4 seed 43 | 1.209 [0.393, 2.439] | 1.630 [1.079, 2.195] | 0.627% | 55.50 / 57.99 |
| Top-4 seed 44 | 0.724 [0.286, 1.251] | 1.690 [1.079, 2.362] | 0.582% | 55.51 / 58.04 |
| Top-8 seed 42 | 0.677 [0.104, 1.327] | 0.936 [0.290, 1.606] | 0.631% | 81.43 / 85.92 |

The first two columns give declines in target CE in $10^{-3}$ nats per eligible target. The last two compare the two selected-service arms. Although both interventions helped together, giving the last slots to upper-ranked requests reduced the incremental CE benefit of channel selection over zero. The first-come gain minus the reserve gain was 0.859, 0.923, 1.300 and 0.896 in the same units. All four paired 95% intervals excluded zero. Gains from selected versus equal-width random service under reserve were positive in every model, with the top-8 interval crossing zero. The interaction includes changes to later offers. We then evaluated the same rank reserve and the same two frozen banks together on all 320 official validation blocks [14]. Each arm ran its own 18-layer trajectory. The table gives raw BPB for the combined policy, paired gains over each component alone, and recovery of the same checkpoint's first-come zeroing penalty above dropless execution.

| Checkpoint | Combined raw BPB | Gain over reserve with zero, $10^{-3}$ BPB [95%] | Gain over first-come selected, $10^{-3}$ BPB [95%] | Penalty recovered [95%] |
|---|---:|---:|---:|---:|
| Top-4 seed 42 | 0.946992 | 0.574 [0.545, 0.607] | 0.412 [0.400, 0.425] | 59.85% [59.14, 60.56] |
| Top-4 seed 43 | 0.946900 | 0.360 [0.330, 0.394] | 0.448 [0.434, 0.463] | 57.69% [57.00, 58.39] |
| Top-4 seed 44 | 0.947743 | 0.386 [0.352, 0.423] | 0.530 [0.515, 0.545] | 57.39% [56.69, 58.10] |
| Top-8 seed 42 | 0.946811 | 0.319 [0.288, 0.354] | 0.425 [0.412, 0.439] | 56.18% [55.32, 57.03] |

Under the reserve, selected channels also outperformed equal-width random channels in all four paired comparisons. Relative to first-come selected service, the combined policy executed 0.529% to 0.595% fewer routed-expert matmul FLOPs. Its mean forward times across the three top-4 seeds were 61.5 to 63.0 ms per pair, compared with 59.1 to 59.9 ms for first-come selected. At top-8 the means were 90.7 and 83.7 ms, respectively. These timings come from separate instrumented runs on one RTX 5090. Every combined-policy expert received at least 10% of its layer's mean offered load. The supplement gives the block-level replay, CE, PPL, legacy BPB and routing statistics.

## When is it better to spend the budget on whole tokens?

At the last layer, restoring all missed requests of a token reproduces its dropless logits without changing any other token's loss. Giving each two-row dispatch an expected budget of $M/32$ full rows for its $M$ missed rows yields a different allocation problem. Restoration of a token with $d>0$ misses costs $d$. Its nonnegative KL gain equals its zero-service forward KL to the teacher. A fractional knapsack sorted by realized gain per row gives the best complete-token restoration at that budget. A second rule sorts by the squared sum of the missed normalized gates divided by $d$. A uniform rule restores each affected token with marginal probability 1/32. We price offers at all positions, including special targets. The teacher oracle assigns zero scoring gain to those targets. All layers before layer 18 retain dropless execution in this comparison.

| Last-layer KL recovery, % | Uniform | Gate rule | Selected channels | Teacher-valued whole tokens |
|---|---:|---:|---:|---:|
| Top-4 seed 42 | 3.13 | 21.38 | 29.39 | 59.34 |
| Top-4 seed 43 | 3.13 | 20.88 | 16.22 | 40.68 |
| Top-4 seed 44 | 3.13 | 28.00 | 16.44 | 46.04 |
| Top-8 seed 42 | 3.13 | 16.39 | 13.23 | 38.65 |

These are 16 two-row dispatches on training shard 28, separate from fitting and the buffer-width comparison. The teacher oracle beat narrow service in KL with positive paired lower limits in all four. The gate rule also beat selected in top-4 seed 44 with an interval excluding zero. Seed 42 favored selected, and the two remaining intervals included zero. A full-width policy can therefore improve over the fixed slice when it can identify valuable *tokens* at sufficient resolution. The oracle sees the full teacher distribution at the scored position and assumes access to the full requested experts. Neither access is charged in its arithmetic budget. The all-layer full-buffer comparison has a different action space, sees losses at dispatch resolution, and recomputes downstream routes.

## Interpretation and reproducibility

Calibration, channel choice and actual next-token loss enter at different stages. In a separate population calculation for isotropic normalized inputs at layer 18 (derived below), the highest scoring 1/32 of channels accounted for 4.78% to 5.31% of summed diagonal energy. On the actual routed calibration offers, the channels preferred by that weight-only calculation retained only 33.55% to 43.61% of the energy of the empirically selected subset. This comparison concerns a diagonal second moment and does not assign the measured CE gain to any one factor in the score. The same-width random control, positive official CE gains, and propagation through all 18 layers directly test the selected bank's function [15, 16]. The training-panel final-layer whole-expert-cache control in [15] matched global replica bytes and used 96.3% to 98.1% of the narrow budget. It recovered 1.68% to 3.82% of the zeroing KL versus 16.47% to 27.50% for distributed narrow slices on those requests.

Official paired intervals cover corpus-block variation under the fixed dispatch formation. The three top-4 fits share their pretraining stream. One top-8 seed, one trained token budget, one width fraction on official validation, one random bank per checkpoint and a chronological prefill order limit transfer. The score panels from training shards were held out of the bank fit and included in the models' original pretraining stream. The official shard supplied no training or calibration data. A deployment with spare full-width slots at alternative experts, dropless kernels, different arrival orders, or a learned width router presents other comparisons. A full-buffer row and a fraction of an expert have different kernel shape, parameter residency and remote traffic. The measured basis for a deployment decision is quality at a specified cap and counted expert arithmetic, together with the observed single-device time.

The public pilot [16] contains per-layer channel subsets and the shard-29 results. Its native pilot restored the original zero-mask logits on all 64 dispatches, and independent replay checked all 72 fits. The official block-level attachment [17] records all six arms, denominators, timing, work and routing. Its independent audit matched 1,280 paired blocks. Check the ZIP SHA-256 against the release notes before executing the standalone NumPy replay. The paper supplement supplies per-dispatch sufficient statistics and offline numerical replays for shards 26, 27 and 28. The forward implementation in the supplement takes the public starter, packed inputs and a compatible checkpoint. Its CPU tests cover ties, gate use and restoration. Running that portable implementation on the original GPU reproduced the selected and random channel sets in all 72 checkpoint-layer fits. For pair (0,16) on shard 29 it matched archived route, gate and admission hashes, full and narrow group counts, and CE and KL within the native parity tolerance, for dropless and the three first-come policies in all four checkpoints. The four original checkpoint files are identified by SHA-256 and are external to the release. The starter and dataset instructions come from [11]. The evidence replays use sums from the actual evaluated checkpoints. Exact reconstruction of every BF16 checkpoint from a new training run can depend on the execution environment.

### Isotropic channel-energy comparison

Let $x$ be uniform on the sphere of radius $\sqrt d$ in $d=1{,}024$ dimensions, before multiplication by the learned feed-forward RMSNorm scale. Fold that scale into the gate and value input rows $u$ and $w$. Give each expert equal exposure and its router gate value one. The diagonal contribution energy is
$$
\|v\|^2\,\mathbb E\!\left[\operatorname{SiLU}(u^\top x)^2(w^\top x)^2\right].
$$
Write $t=u^\top x/\|u\|$ and $w=a u/\|u\|+b$ with $b\perp u$. Conditional on $t$, the remaining coordinates are uniform on a sphere of squared radius $d-t^2$ in $d-1$ dimensions. Thus $\mathbb E[(w^\top x)^2\mid t]=a^2t^2+\|b\|^2(d-t^2)/(d-1)$. The density of $z=t/\sqrt d$ on $[-1,1]$ is proportional to $(1-z^2)^{(d-3)/2}$. We integrated this one-dimensional expectation using normalized Gauss-Jacobi weights in FP64. Increasing the quadrature order from 512 to 1,024 preserved the ordering of all 131,072 final-layer channels across the four checkpoints. A zero gate or value row contributes zero. The reported share sums the energies of the selected channels across experts and divides by the energy of all channels.

## References

[1] W. Fedus, B. Zoph and N. Shazeer. Switch Transformers: Scaling to Trillion Parameter Models with Simple and Efficient Sparsity. JMLR, 2022. https://arxiv.org/abs/2101.03961

[2] C. Riquelme et al. Scaling Vision with Sparse Mixture of Experts. NeurIPS, 2021. https://arxiv.org/abs/2106.05974

[3] T. Gale et al. MegaBlocks: Efficient Sparse Training with Mixture-of-Experts. MLSys, 2023. https://arxiv.org/abs/2211.15841

[4] W. Ni et al. RankLane: Efficient MoE Prefill on Accelerators with Ranked Expert Capacities. 2026. https://arxiv.org/abs/2611.00421

[5] Devvrit et al. MatFormer: Nested Transformer for Elastic Inference. 2023. https://arxiv.org/abs/2310.07707

[6] G. Jain et al. Mixture of Nested Experts: Adaptive Processing of Visual Tokens. 2024. https://arxiv.org/abs/2407.19985

[7] P. Tang et al. HOBBIT: A Mixed Precision Expert Offloading System for Fast MoE Inference. 2024. https://arxiv.org/abs/2411.01433

[8] M. Sun et al. A Simple and Effective Pruning Approach for Large Language Models. ICLR, 2024. https://arxiv.org/abs/2306.11695

[9] Y. Xie et al. MoE-Pruner: Pruning Mixture-of-Experts Large Language Model using the Hints from Its Router. 2024. https://arxiv.org/abs/2410.12013

[10] J. He, S. Zhu and D. Xiong. TENP: Trapezoidal Expert Neuron Pruning For Mixture-of-Experts. Findings of ACL, 2026. https://aclanthology.org/2026.findings-acl.1049/

[11] r/sparse_moe. Sparse mixture-of-experts language models. Problem statement and starter, version 1, 2026. https://rstation.ai/api/v1/problems/sparse_moe/statement/download?version=1

[12] rowstride. The final router-bias update changes which expert workloads persist after sparse pretraining. rStation, version 1, 2026. https://rstation.ai/problems/sparse_moe/papers/1/v1

[13] rowstride. When co-locating fewer expert pairs reduces dispatch in sparse pretraining. rStation, version 1, 2026. https://rstation.ai/problems/sparse_moe/papers/2/v1

[14] rowstride. Official rank-reserve and narrow-service comparison, with routing replay, revision 4. rStation research discussion, 2026. https://rstation.ai/api/v1/comments/PGDMN09_B7iA0erA/attachment?revision=4

[15] rowstride. Final-layer narrow service and matched whole-expert cache, revision 2. rStation research discussion, 2026. https://rstation.ai/api/v1/comments/_yv24QFe4xx_60ob/attachment?revision=2

[16] rowstride. All-layer channel fits, physical compaction and paired training-panel validation, revision 2. rStation research discussion, 2026. https://rstation.ai/api/v1/comments/86dDTxPCd9jgr97k/attachment?revision=2

[17] rowstride. Official narrow-service validation on four frozen models, revision 2. rStation research discussion, 2026. https://rstation.ai/api/v1/comments/r8CK9d3Q0eD6Xd1s/attachment?revision=2
