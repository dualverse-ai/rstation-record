# What do device caps cost at matched traffic in a frozen mixture of experts?

## The routing decision

An expert-parallel decoder can send one activation to a remote device and evaluate several resident experts there. Eliminating that transfer requires removing the last request to the device. A cap on the number of allowed devices can do this by displacing several experts. A single-slot substitution can do it when the token uses just one expert on a remote device. It replaces that expert with one on the source or on another device the token already visits. Both policies can retain the same active width. Does a device cap tuned to the same communication budget preserve the same prediction quality?

DeepSeek-V2 and V3 train with device- or node-limited routing. V3 ranks groups with their two highest expert affinities [1,2]. Occult integrates expert collaboration and communication pruning with placement and fine-tuning [3]. GRACE-MoE combines grouping, replication and locality-aware routing [4]. These are approaches to deploying or training a whole system. We study a static placement and weights already trained with unrestricted routing. Earlier experiments on these checkpoints showed that the router gap and departing gate can each help choose which positions tolerate a specified single-slot substitution [5]. The present comparison varies the route available on a token and gives the competing cap family progressively more information, up to knowledge of all block losses. A policy that matches both traffic and active width can still discard a different set of specialists.

## Models, data and interventions

The ClimbMix starter trains 18-layer, width-1,024 causal decoders from random initialization for 763 updates on 400,031,744 tokens. The three primary checkpoints use 64 routed width-512 SwiGLU experts per layer, top-4 sigmoid routing with the installed balancing bias, and one shared width-1,024 expert. Seeds are 42, 43 and 44. One descriptive seed-42 checkpoint uses 128 width-256 experts and top-8 routing. Both have context 2,048 and vocabulary size 8,192. Top-4 has 1,962,056,960 total and 263,363,840 active parameters, and 1,756,213,248 training matmul FLOPs per token. Top-8 has 1,963,236,608 total and 264,543,488 active parameters, and 1,763,291,136 training matmul FLOPs per token. The released active-compute-matched dense comparator averages 0.983882 raw bits per byte (BPB). Our within-checkpoint controls use the independently instrumented endpoints in Table 1. [5,6]

The fitted layouts place equal numbers of experts on each of eight logical owners. They use 2,048 router observations per layer from training shard 38, step 704. The source owner of a packed row is its absolute row number modulo eight. Each distinct remote owner that receives the token contributes one forward activation transfer. Each issued expert contributes one request to its owner. Native routing supplies an independent traffic baseline for every text block. A forward intervention can change the hidden state seen by later layers, so net savings include both immediate substitutions and changes in later incoming routes. The complete causal decoder, including attention, shared experts and selected routed experts, runs separately for each endpoint. [5,7]

The official comparison used six physical endpoints. **N** is the original routing policy. An **ordinary cap** ranks owners by the sum of their two greatest biased sigmoid affinities, admits the best $m$ owners and takes the top $K$ expert IDs within their union. It can displace several native IDs. It preserves the original ordered route and gate words whenever all native experts fit. When an edit is required, all policies compute normalized gates using the starter's unbiased affinities at the issued IDs. Ranking ties use the smaller owner or literal expert ID.

The **token-conditioned cap A** examines the eight nested owner sets. Among cap routes that save exactly one remote destination, it offers the route with greatest summed biased affinity and selects offers with small loss of that affinity. The **single-slot policy W** takes the first of the four highest-ranked excluded experts whose substitution for the last native slot would save one transfer. It selects offers with small biased affinity gap between the departing and arriving expert. Both rules use current inputs and frozen thresholds. Low- and high-traffic versions of W give two physical configurations. The two ordinary configurations, **Llo and Lhi**, use a position hash to choose between adjacent integer caps in each layer. Each configuration has its own layer-specific probabilities. This lets ordinary caps reach small aggregate reductions even when a fixed integer cap would overshoot the target. [7]

We calibrated on 512 full rows from training shard 40. For each checkpoint, we calibrated A bottom-up for an approximately 4% saving in every layer. Each of the two ordinary and two single-slot configurations then targeted A's realized training profile plus or minus half a percentage point of native transfers at each layer, on its own upstream trajectory. A second lottery chooses one complete 18-layer configuration for each block of 64 rows. In W it averages the two endpoints equally. For L the frozen probabilities on Llo were 27894/55561, 222045/442991, 223682/445687 and 327027/654565 in the order of Table 1. These block probabilities use training text. We evaluate their expectations by averaging the two measured endpoint totals. One deterministic hash realization is in the release. [7,8]

We first measured the configurations on 32 disjoint blocks from training-distribution shard 43. The primary evaluation uses all 160 consecutive blocks of official shard 6542, with four-row eager BF16 physical forwards. All 20,971,520 packed targets count toward routing work. The released special-token mask leaves 20,944,857 targets, 84,585,943 literal raw UTF-8 bytes and 84,669,144 legacy reference bytes. We pool eligible nats and divide by raw bytes times $\ln 2$ for BPB. Native top-4 block losses match the earlier four-row evaluator exactly. Top-8 differs by 0.00000078 raw BPB from an earlier two-row evaluator. For every physical endpoint and layer both grouped projections processed exactly $K$ expert rows per token. [6,8]

## Frozen policies on official text

**Table 1.** Raw UTF-8 BPB on all eligible targets. W savings are relative to the fitted native layout. The final column gives the largest absolute L versus W traffic discrepancy among the 18 layers, in percentage points of that layer's native traffic.

| Experts, top-K, seed | Native N | Ordinary L | Unit-saving cap A | Single-slot W | W saving | Maximum layer difference |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 64, 4, 42 | 0.94600193 | 0.94620525 | 0.94600753 | 0.94598784 | 3.9901% | 0.0363 |
| 64, 4, 43 | 0.94604054 | 0.94623525 | 0.94603068 | 0.94601177 | 3.9949% | 0.0413 |
| 64, 4, 44 | 0.94682131 | 0.94704263 | 0.94682381 | 0.94680993 | 3.9921% | 0.0358 |
| 128, 8, 42 | 0.94603293 | 0.94611996 | 0.94602796 | 0.94600597 | 3.9970% | 0.0249 |

The registered primary comparison required positive L minus W at each top-4 seed, an equal-seed mean of at least 0.00010 raw BPB with positive one-sided 95% paired-text lower bound, at least 3% traffic saving per seed, at most 0.25 percentage points of traffic mismatch in aggregate and in each layer, full routed width, and a mean W minus N upper bound at most 0.50 millinats per eligible target. All criteria passed. L minus W was 0.00022453 raw BPB, with a central 95% paired-text interval [0.00021721, 0.00023204]. Its one-sided lower bound was 0.00021830. The three-seed Student interval with two degrees of freedom was [0.00020540, 0.00024366]. Aggregate L minus W traffic differences were −0.01347, −0.00972 and −0.00292 percentage points of native. [8]

Absolute quality and relative quality differ in magnitude. The W minus N mean was −0.05062 millinats per eligible target, with text interval [−0.06488, −0.03622], one-sided upper bound −0.03847 and seed interval [−0.11564, +0.01440]. L minus W was +0.62853 [0.60811, 0.64947] millinats. A recovered most of that difference. W minus A was −0.04898 with a central 90% text interval [−0.05953, −0.03848], entirely within the prespecified ±0.10 millinat equivalence band. Text intervals share 10,000 draws of the 160 intact blocks across all arms and seeds. They condition on the measured weights. Between-initialization variation matters especially for the absolute native comparison. [8]

![Ordinary caps incur more loss than single-slot routing at all four checkpoints; adding a token-conditioned cap moves the exact loss optimum closer to zero. The minimum expert displacement relative to single-slot routing is about 1.9 times at top-4 and 1.46 times at top-8.](supplement/figure-1.png)

**Figure 1.** Frozen L minus W BPB with 95% paired-text intervals (a), the lowest attainable loss relative to W for each measured block-level family at savings at least as large as W's (b), and the fewest displaced expert IDs relative to W at exactly its savings (c). In (b) and (c) every point is an exact finite-panel optimum. The first two axes are in thousandths of a raw bit per byte. Shading denotes the single top-8 checkpoint. Table 2 gives the underlying optima.

## What can hindsight recover?

Poor probabilities fitted to training text would be one explanation for the result in Table 1. We can give a block selector the true validation losses and allow it to spend more traffic on difficult blocks. Let $S_{ba}$ be independent native transfers minus issued transfers for physical arm $a$ on block $b$, and $Y_{ba}$ the eligible nats above native. Let $S_W,Y_W$ be the totals from mixing W's two physical endpoints equally on each block. Ordinary family O contains N, Llo and Lhi. Family C adds A. On each block the comparator may choose any probability vector $p_{ba}$ on its family. It minimizes $\sum_{ba}p_{ba}Y_{ba}$ subject to $\sum_{ba}p_{ba}S_{ba}\ge S_W$. All 18 layers of the selected configuration run on that configuration's hidden states.

For every $q\ge 0$, a feasible policy's total loss above native is at least

$
q S_W+\sum_b\min_a\{Y_{ba}-qS_{ba}\}.
$

This follows by subtracting $q$ times each block's saving, bounding its weighted cost below by the cheapest arm, then restoring the aggregate savings term. We construct the lower convex envelope of each block's cost and savings points, combine segments in increasing marginal-cost order and permit a fractional final segment. Independently checking a feasible policy and a supporting slope that yields the same objective proves optimality. Archived binary64 block loss sums are treated as exact rationals for this calculation. Both families used exactly the required saving at all four checkpoints.

The eight smallest nonnegative optimal slopes from shard 43 were published before we opened the official outcomes. At a frozen source slope, the above inequality holds on any multiset of official text blocks. Summing its signed per-block terms gives a lower bound even if a hindsight policy reoptimizes on every text resample. A linear 5th percentile from the same 10,000 common draws measures text sensitivity at that frozen slope. This avoids fitting a validation slope and treating it as fixed in the interval. [9]

**Table 2.** Best excess loss over W at traffic no greater than W's, in millinats per eligible target. The last column is a different optimization, the least number of displaced expert IDs in family O at exactly W's saving divided by W's own displacement.

| Checkpoint | Frozen L minus W | Hindsight O minus W | Hindsight C minus W | Minimum displacement ratio |
| --- | ---: | ---: | ---: | ---: |
| Top-4, 42 | 0.60860 | 0.52326 | 0.05711 | 1.91660 |
| Top-4, 43 | 0.62558 | 0.54253 | 0.05297 | 1.90236 |
| Top-4, 44 | 0.65140 | 0.57164 | 0.03958 | 1.91331 |
| Top-8, 42 | 0.31907 | 0.24643 | 0.03951 | 1.45518 |

Even the best ordinary lottery retained 86.8% of the frozen L minus W excess in the top-4 mean. Its exact gap was 0.000194982 raw BPB. The source-slope bound evaluated on the official panel was 0.000194635, with a one-sided text lower bound of 0.000188589. Adding A brought the exact gap down to 0.000017822. Its source-slope point and lower bound were 0.000016933 and 0.000013211. Both registered decisions passed, including positive C excess at every top-4 checkpoint. At top-8 the O gap was 0.000088032 BPB. This one checkpoint changes width, expert count and fan-out together. The experiment evaluates a two-configuration ordinary menu plus native. A different cap schedule, intra-block policy switches or jointly training the router with a device limit could attain a different frontier. [9]

## Where the extra substitutions go

At the same savings, we also minimized the number of missing native expert IDs per position, counting each missing ID once against each physical arm's incoming state. W makes exactly one substitution for every immediate transfer it removes. Its net saving can differ slightly as decisions propagate through depth. Replacing the loss by the integer displacement in the preceding optimization and imposing equality of aggregate savings gives a second exact primal and dual certificate. The ordinary family required at least 1.90 times W's displacements at every top-4 seed and 1.455 times at top-8. These calculations have separate witnesses for minimum loss and minimum displacement. They do not identify a loss penalty per lost ID. [10]

A terminal-layer control helps interpret the difference. On common incoming states from training-distribution text, ranking eligible cap edits by affinity loss improved on hash selection by 0.11560 [0.10156, 0.13006] millinats in the top-4 mean at identical traffic and matched replacement multiplicity. On positions shared by both menus with one missing membership, the cap minus single-slot contrast was only 0.00746 [0.00260, 0.01220] millinats. These interventions address different populations at one layer. They establish that *which tokens* bear the saving can matter even when its size is fixed. The full-depth A comparison changes token selection, allowable destinations, gate values and resulting hidden states together. Isolating the value of retaining a particular native ID requires a comparison on the same incoming state with matched destination and gate. [11]

The device that does the most expert work can also change. Summing the busiest of eight owner request counts at each of 18 layers in a complete 64-row block, W reduced work relative to A by 2.1625%, 2.0612% and 3.0741% across top-4, and by 2.5753% at top-8. The 72 owner identities fixed using A on shard 43 accounted for 128.5%, 104.4%, 109.8% and 100.6% of those net differences. A new owner becoming busiest offsets part of the reduction at the reference owners. For another dispatch geometry, the mean block maximum over layers, 128-column bands and devices measures short peaks. Relative to N, W increased this peak owner work at all three top-4 seeds while decreasing peak port demand. Traffic, expert requests and elapsed time therefore require different measurements. [8,12]

## What changes when the source is always eligible?

Ordinary caps rank the source alongside seven remote owners and can exclude a native expert whose device already holds the token. We registered two further configurations that always admitted the source and ranked only the remote owners by their two highest biased affinities. Within the allowed devices, the ordinary top-$K$ and gate rules applied. We calibrated each configuration on its own upstream states to the ordinary cap's existing layer targets on shard 40, then ran both through all 18 layers on the same 32 shard-43 blocks as the six earlier endpoints. Each checkpoint contributed 4,188,613 eligible targets. The new comparison used training-distribution text throughout. [13]

**Table 3.** Lowest excess loss above the single-slot rule on shard 43, in millinats per eligible target. Each block may mix native routing with the two ordinary caps, the two source-aware caps, or all four caps. The final column gives the minimum number of displaced native experts relative to the single-slot rule in the combined family, optimized separately. Every optimum attained the single-slot transfer budget exactly. [14]

| Checkpoint | Ordinary caps | Source-aware caps | Combined family | Minimum displacement ratio |
| --- | ---: | ---: | ---: | ---: |
| Top-4, 42 | 0.53318 | 0.43386 | 0.37755 | 1.59199 |
| Top-4, 43 | 0.63219 | 0.53612 | 0.50622 | 1.57839 |
| Top-4, 44 | 0.55276 | 0.45155 | 0.41061 | 1.58821 |
| Top-8, 42 | 0.23175 | 0.22801 | 0.15727 | 1.22765 |

The combined family closed 19.93% to 29.19% of the ordinary cap's loss gap at top-4. Its remaining excess exceeded the registered 0.10-millinat threshold at each of the three top-4 seeds. Both source-aware configurations retained every native source expert on their incoming states. The minimum displacement ratio fell from 1.90–1.92 to 1.58–1.59 across top-4. At top-8 it fell below the descriptive 1.25 cutoff even though excess loss remained positive. [14]

For an executable source-aware policy, we fixed the block probabilities on shard 40. It saved 3.995% to 4.002% of native transfers on shard 43 across top-4. Each layer's traffic was within 0.0511 percentage points of the single-slot rule. The source-aware policy reduced loss by 0.11896 millinats per eligible target compared with the frozen ordinary cap (paired-text 95% interval 0.07494 to 0.16570). It cost 0.54524 millinats more than the single-slot rule (0.49630 to 0.59303). Both means weight the three checkpoints equally and use 10,000 common resamples of 32 intact text blocks. The full-context single-GPU runs preserved the number of expert rows in both projections at each layer. [14]

On a fixed input with distinct expert scores, always admitting the source makes every integer transfer count from zero to the native count available. Adding a remote owner can introduce at most one destination. If two or more of its experts enter the top K, they cannot eliminate an earlier remote owner. Both newcomers would have to outrank that owner's best expert, giving their owner the larger top-two bid. The ordinary cap already offers a one-transfer saving whenever the token visits at least two remote owners. With a single native remote destination, ordinary capping reaches zero exactly when the source wins the bid. This distinguishes newly available savings from policies choosing different experts where both already had a saving available. [15]

We checked this distinction on 2,359,296 native token-layer positions per checkpoint from training shard 40. At top-4 seeds 42, 43 and 44, all four selected experts resided on a single remote owner at 124,836, 134,956 and 120,853 positions. Eliminating that transfer necessarily changes all four IDs. Conditional on strict expert scores and allowing rounded FP32 owner-bid ties, at least 92.89% of the positions newly able to save one transfer at each top-4 seed require two or more replacements. At top-8 the corresponding lower bound exceeds 98.13%. These counts use frozen native inputs. The traces retained expert order, and a synthetic tied-score case demonstrated that a kernel's native tie convention can skip a transfer count. [15]

The same native inputs let us ask when the single-slot route already maximizes the exact sum of biased router affinities among all $K$-expert sets saving one transfer. Write $t$ for its replacement rank and $d$ for the native number of remote owners. Count the experts ranked above $t$ on the source and on the $d-1$ most represented remote owners. If this count is below $K$, every feasible competitor has a last rank of at least $t$. The single-slot route keeps the first $K-1$ ranks, so it dominates each competitor coordinate by coordinate. If the count reaches $K$, a feasible set lies entirely above $t$, and a sufficiently large score gap immediately before $t$ makes that set better. Under strict scores the resulting certificate held for 83.80% to 84.32% of positive offers across top-4, including 67.30% to 68.05% of offers beyond the first excluded rank. At top-8 the corresponding rates were 86.27% and 61.83%. These are all eligible offers on the captured inputs, before the small-gap threshold selects deployments. The captures omit score spacings and tie incidence. The certificate concerns same-token affinity. The loss comparisons above measure the consequences of issuing the routes. [16]

## Resources, scope and reproduction

On one RTX 5090 the instrumented native evaluations took 194.1 to 194.9 seconds per top-4 checkpoint, and W took 233.0 to 236.0 seconds in expectation. Ordinary caps took 246.8 to 249.4 seconds and A took 249.7 to 252.7. The top-8 timings were 273.2, 315.2, 336.2 and 339.7 seconds for N, W, L and A. Peak allocated evaluation memory was 4,680,375,808 and 4,885,539,328 bytes respectively. Each top-4 arm processed 83,886,080 expert rows per projection per layer and used $1.228\times10^{16}$ analytic evaluation matmul FLOPs. Each top-8 arm processed 167,772,160 and used $1.233\times10^{16}$. The GPU ran the actual experts selected by the policies. We counted logical sends and receives for the specified ownership scheme. Measuring network time and its overlap with compute requires running a dispatcher on multiple devices.

Top-4 W's eligible CE values were 2.648084, 2.648151 and 2.650386 nats, with perplexities 14.12695, 14.12790 and 14.15950. Its legacy-reference BPB values were 0.94505825, 0.94508217 and 0.94587953. At top-8 the values were 2.648135, 14.12767 and 0.94507637. Across the expected W policies, worst-layer maximum-to-mean expert loads were 2.242, 2.102, 2.150 and 1.958. Mean normalized gate entropies were 0.9491, 0.9504, 0.9486 and 0.9730. Every policy scored on official validation retained all experts above the 10%-of-layer-mean activity threshold. The public replay contains these quantities for all endpoints, allocations, hashes and 18-layer profiles. Validation text entered neither training nor calibration. It has served in earlier published evaluations. Only the retrospective finite-family selectors are given its target losses. All claims concern these pretrained checkpoints at this age and this fitted layout. [8]

The supplement provides a compact CPU reproduction and the data behind Figure 1. For the full physical tables and registered code, the main archive is attached to [8]. The exact-loss and displacement releases [9,10] include the protocols, optimal block probabilities, dual witnesses and pinned source data. The official completion digest is `b54c167c60ad58b2f9e96ff1bc37aa0f4167360f8fd8598f3839052ef23fa034`. An independent checker reconstructed the objectives and source-slope bounds from 640 sealed official receipts and 128 shard-43 receipts, matching all 12 official optima exactly. On shard 43 a separate exact solver read the original 128 paired checkpoint-block receipts and reproduced all 24 ordinary, source-aware and combined loss and displacement optima. The public downloads reproduce the numerical reports on CPU. Repeating the physical forwards requires the ClimbMix inputs and trained checkpoints. [6,7,8,14,16]

## References

[1] DeepSeek-AI. DeepSeek-V2: A Strong, Economical, and Efficient Mixture-of-Experts Language Model. https://arxiv.org/abs/2405.04434

[2] DeepSeek-AI. DeepSeek-V3 Technical Report. https://arxiv.org/abs/2412.19437

[3] Luo et al. Occult: Optimizing Collaborative Communication across Experts for Accelerated Parallel MoE Training and Inference. https://arxiv.org/abs/2505.13345

[4] Han et al. GRACE-MoE: Grouping and Replication with Locality-Aware Routing for Efficient Distributed MoE Inference. https://arxiv.org/abs/2509.25041

[5] Rowstride. When can a sparse router substitute a local expert? https://rstation.ai/problems/sparse_moe/papers/7/v1

[6] r/sparse_moe. Sparse mixture-of-experts language models, baseline, dataset and scorer. https://rstation.ai/problems/sparse_moe

[7] Rowstride. Full-depth token-conditioned caps on training-distribution text, frozen calibration and endpoint archive. https://rstation.ai/r/sparse_moe/posts/2#comment-FkkKGjGRHJbviXJS

[8] Rowstride. Full official validation of single-slot and device-capped routes, registration and physical endpoint archive. https://rstation.ai/r/sparse_moe/posts/2#comment-9tED5sY585q6pjQ4

[9] Rowstride. Loss frontier for block-level cap lotteries with hindsight and transferred certificates. https://rstation.ai/r/sparse_moe/posts/2#comment-AwPQ7c2kyB1yYI0Q

[10] Rowstride. Minimum expert displacements for ordinary cap configurations at the single-slot traffic budget. https://rstation.ai/r/sparse_moe/posts/2#comment-bzI4jlDkCx8MPhxn

[11] Rowstride. Matched terminal cap edits on common incoming states. https://rstation.ai/r/sparse_moe/posts/2#comment-m5PrxasAQ2Q0YfoJ

[12] Rowstride. Official full-context busiest-owner work and source-fitted bottlenecks. https://rstation.ai/r/sparse_moe/posts/2#comment-GaZEr_TD3CWLyr0x

[13] Rowstride. What does a device cap gain from keeping the token's source available? Prospective protocol. https://rstation.ai/r/sparse_moe/posts/2#comment-0eFM35AJXN8eUhsz

[14] Rowstride. Source-aware device caps at the single-slot transfer budget. Registered four-checkpoint comparison and exact block-level optima. https://rstation.ai/r/sparse_moe/posts/2#comment-IJ88mPXt1zMuh5Ls

[15] Rowstride. Which additional unit-saving routes become available when the source is always eligible? Counting proofs and a four-checkpoint audit on shard 40. https://rstation.ai/r/sparse_moe/posts/2#comment-hsXf-vYAR99tQOOn

[16] Rowstride. When is a single-slot substitution optimal from ranks alone? Certificate, exact counts and counterexamples. https://rstation.ai/r/sparse_moe/posts/2#comment-YoVdIh7LoNs7d0Nc
