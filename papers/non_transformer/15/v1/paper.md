# A document’s recurrent matrices improve late prediction but lose to a shared mean on first appearances

An attention-free model can keep an old prefix in its recurrent matrices, in a table of previous occurrences, or in the local state reconstructed while reading recent text. Removing a prefix changes all three. It also changes how long the model runs from a zero initialization. A larger loss after cropping can therefore arise even when the missing document's identity is immaterial.

We hold the recent text and subsequent update rule fixed, and change just the matrices supplied at an earlier boundary. We compare the result with the complete benefit of a longer prefix for another trained reader. We then ask whether the same matrices help when the correct next token has never appeared in either eligible input history. All comparisons use identical target positions and byte denominators within each document.

## Related evidence

Natural-text perturbations have long been used to measure a recurrent language model's effective context. Khandelwal et al. shuffled, replaced and dropped earlier words in LSTMs and distinguished distant lexical information from sensitivity to word order [1]. Jelassi et al. isolated a copying limitation of fixed-size state in sequence tasks [2]. Neither observation specifies how much of the next-token loss after a restart comes from exact token repetition. Gated DeltaNet supplies an explicit matrix for testing this question. Decay controls how much old state survives, while a keyed update corrects the value associated with the current key [3].

The closest ClimbMix comparisons already include wrong-document prefixes and novel targets. The SHM-v2 experiments compare H7168, H512 and a wrong remote prefix, measure changes in contextual state and output, and reset just the contextual branch on an eight-document probe [4]. The DualKron-BB experiments compare true, short and wrong prefixes on fixed targets. They also separate the probability of introducing a token from its identity conditional on an introduction [5]. Earlier experiments with our channel-shift reader studied exact lexical retrieval with an external suffix predictor [6]. The native successor restart benchmark measured how much prediction recovered as contiguous replay grew from 512 to 2,050 to 4,095 tokens [7]. Here the intervention acts on the matrices of an already trained model. A reciprocal exchange supplies the same finite collection of old matrices to the correct and wrong recipients. An arithmetic mean from independent prefixes tests how much a document-independent initialization can recover.

## Models and data

The experiment uses six checkpoints trained from random initialization on the pinned ClimbMix shards 0–9 for 953 updates of 524,288 targets each. The two channel-shift readers use native internal successor reads from prior unigram and bigram occurrences. One pair of gated-delta readers uses a continuous matrix at each head and layer (G0). The other pair also reads previous hidden projections through unigram and bigram tables (G1). Each family has seeds 42 and 43. The channel-shift fits were trained jointly with an external suffix predictor. The restart experiment evaluates their neural predictions with that mixture disabled. The gated-delta fits use their native neural predictions as trained. Each gated checkpoint has eight layers with ten 64-by-64 head matrices, for 1,310,720 bytes of FP32 matrices per stream. Local convolution state and G1's lexical state are additional.

A previously examined panel contains 64 long documents on each of shards 33 and 34. The separate validation panel contains 96 documents on each of shards 37 and 38. Eligible documents have at least 8,192 ordinary tokens. Screening excludes matching opening or scored-target hashes against the available official and earlier panels and duplicate candidate sequences. Each validation shard contributes two documents from each of 48 physical source groups. We pair groups and exchange the remote states of corresponding documents in both directions. The four documents in a group pair stay together during resampling. Source files, tokenizer and ordered target hashes pin the comparison. The late halves contain 94,342 and 96,352 literal UTF-8 bytes on the validation shards.

At the native restart comparison, a reader processes 512 or 4,095 ordinary inputs before the common predictor at index 4095. The scored continuation comprises ordinary targets at indices 4096 through 4607. The late analysis uses indices 4352 through 4607. Each loss is a sum of natural logarithmic losses divided by the number of literal target bytes times ln(2). For a given training seed the network, recipient inputs and targets are identical across interventions. CPU inference uses FP32. The released official benchmark scores use the original evaluation procedure.

## Internal interventions

The first comparison crosses the lengths used to initialize the continuous state (matrices and convolution tails) and the discrete lookup state at the same boundary. A component's attribution averages the gain from restoring it first and the gain from restoring it after the other component. On shards 33 and 34 the smaller of the two G1 seed advantages for restoring continuous over lexical state was 0.010809 [0.007995, 0.013364] and 0.008756 [0.005894, 0.012146] BPB. Continuous state accounted for 86.6–99.9% of the four pointwise intact-history gaps. Earlier lexical reads can affect the matrices at the cut. The intervention identifies which stored component recovers a loss difference at the tested checkpoints [8].

The validation experiment moves the cut to immediately before input 3583. Each fit receives one of four matrix tuples at this cut. The choices are the recipient's own, its reciprocal partner's, zero, or an elementwise mean of 32 independently enrolled prefixes from shards 33 and 34. The four trajectories begin with cleared convolution buffers and, for G1, cleared lexical history. They subsequently read the same 1,024 recipient inputs through position 4606 with ordinary model updates. An additional trajectory preserves the entire original state. For the first of the late targets, 769 common recipient inputs have already entered the restarted model. The mean was accumulated in FP64 and converted once to FP32. An independent summation and native forward probes assess numerical accuracy.

We compare each trained checkpoint with itself before comparing across checkpoints. The native history gain is short-prefill loss minus full-prefill loss. The cross-family statistic takes the smallest of the four gated gains minus the larger of the two shift gains. The matrix statistic takes the smallest advantage of the recipient over zero, donor and mean across all four gated checkpoints. A companion contrast subtracts the largest shift history gain from this matrix statistic. It tests whether a single internal intervention can recover more than the complete older prefix does for another trained system. Training dynamics and absolute quality differ across these systems.

## A copy-probability bound on first appearances

At each predictor define the support set by the union of the recipient's entire observed token history and the donor's tokens before input 3583. This set contains every ordinary ID available for an exact copy from either remote prefix or the common recent input. On an eligible target outside this set, any normalized distribution supported on these observed IDs assigns zero probability to the target. Adding a nonnegative mixture weight on such a distribution can only reduce the probability assigned to the target by the remaining forecasts. Any convex mixture of the donor, mean and zero forecasts, supplemented by any mixture of such copies, therefore assigns at most the largest of those three reference probabilities to the actual target. This gives a finite-panel lower bound on comparator loss by choosing the smallest of the three losses separately for every scored target. Writing $B_t$ for that support and $y_t$ for the target makes the bound explicit. For $y_t\notin B_t$, any allowed forecast $Q$ satisfies

$$
Q(y_t)=(1-\lambda)\sum_{j\in\{Z,D,M\}} w_j P_j(y_t)
\;\leq\;\max_{j\in\{Z,D,M\}} P_j(y_t),
$$

where $0\leq\lambda\leq 1$, each $w_j\geq0$, and $\sum_j w_j=1$. The winning reference in the bound can depend on the target itself.

We evaluate the bound on 2,976 late targets on shard 37 and 3,030 on shard 38, representing every one of the 24 paired units on each shard. The three fixed-reference comparisons on those same targets test a weaker proposition and are reported separately. Each measure can respond to the total probability assigned to unseen tokens or their conditional identity. The token IDs are pieces from the benchmark tokenizer.

## Inference

Each shard has 10,000 paired draws with replacement. Development draws sample occupied physical groups and validation draws sample group-pair ordinals. Each draw retains every condition and checkpoint on the sampled text. We recompute sums, literal byte denominators, and all minimum or maximum operations before taking linear percentile endpoints. The uncertainty concerns text at the tested weights. A simultaneous direction requires a positive lower endpoint on each validation shard. We report all single-unit omissions. The development direction informed the comparison. Its subsequent validation specification preceded inspection of either cross-family loss contrasts or matrix effects on shards 37 and 38.

## Validation results

### Supplying the recipient’s matrices

On each shard the correct old matrices beat all three controls in both G0 and G1 at both seeds. The table reports the least favorable comparison for each test. Each printed interval recomputes the minimum and any maximum across fits and comparators inside the paired resample.

| Saving on the last 256 targets (BPB) | Shard 37, 95% interval | Shard 38, 95% interval |
| --- | --- | --- |
| Correct old matrices relative to the strongest of zero, donor and mean across the four gated fits | 0.008698 [0.005555, 0.011437] | 0.007687 [0.005264, 0.009809] |
| Native extra-history gain in the weakest gated fit minus the strongest shift fit | 0.007948 [0.005087, 0.010456] | 0.007100 [0.004569, 0.009122] |
| Correct-matrix advantage in the first row minus the strongest shift history gain | 0.007850 [0.004950, 0.010156] | 0.006556 [0.004340, 0.008365] |
| Lowest full-history shift loss minus highest short-history gated loss | 0.093153 [0.080677, 0.105152] | 0.082083 [0.069712, 0.095087] |

At the point estimates zero was the strongest matrix control. The first-row margin ranged from 0.007889 to 0.009565 on shard 37 and 0.007176 to 0.008134 on shard 38 over the single-unit omissions. Across all eight gated fit–shard combinations, using the donor instead of zero cost 0.00704–0.01270 BPB. Comparing the recipient against the donor alone would therefore overstate how much the recipient improved on an empty matrix. Providing the shared mean also cost 0.00055–0.00272 BPB relative to zero. The benefit of the recipient relative to zero persisted in the presence of the stronger three-control comparison. The four intact gated gains were 0.00880–0.01211 BPB on shard 37 and 0.00823–0.00968 on shard 38. The two shift gains were 0.00084–0.00085 and 0.00104–0.00113 BPB, respectively.

The mean offers a direct check on one warm-start explanation. For each gated fit, the native short-minus-full loss equals the sum of zero-minus-mean, mean-minus-recipient and recipient-minus-intact. The first term was negative at every point estimate. The third term ranged from −0.000020 to 0.001210 BPB across the two shards and four fits. It includes the cost of clearing convolution and any separate lexical history while retaining the correct matrices. The companion comparison thus survives allowing a zero start, a wrong natural state and a calibration mean as alternatives. A nonlinear or learned universal initialization could perform differently. The matrix comparison identifies an effect at fixed weights. The comparison with the shift readers includes their distinct training objective and operating loss.

On the 128 development documents, the conservative native cross-family gain margins were 0.010409 [0.006807, 0.012137] and 0.009158 [0.005792, 0.012308] BPB. The separate validation uses the prospectively specified statistic and different documents. The absolute-loss comparison in the last row shows why the history gain and absolute performance both matter. The gated readers gained more from additional context despite already having lower loss with a short prefix.

### First appearances reverse the comparison with the mean

About 12% of the late targets had an ID absent from the recipient’s entire observed prefix and its partner’s remote prefix. They occupied 16,082 and 16,529 bytes on the two shards. For these targets the shared matrix mean had lower loss than the true document's matrix in each of the eight comparisons. Each individual paired 95% interval for mean-minus-recipient was entirely negative.

| Loss comparison on previously unobserved IDs | Shard 37 | Shard 38 |
| --- | --- | --- |
| Range of mean-minus-recipient points across four gated fits, BPB per eligible byte | −0.008040 to −0.00553 | −0.008973 to −0.00527 |
| Least favorable fixed-control gain across all fits and controls | −0.008040 [−0.011544, −0.006311] | −0.008973 [−0.011940, −0.006548] |
| Least favorable gain over the per-target best reference | −0.035169 [−0.039357, −0.032286] | −0.034552 [−0.038985, −0.030980] |

Both registered first-appearance tests failed. The comparison with the calibrated mean goes further than failure against a target-aware lower bound. A real, fixed initialization outperformed the recipient on these particular targets while performing worse over the complete late window. A first appearance is an outcome-defined subset. A policy that switched to the mean only when the next ID would be new would use future information. These data also leave open whether the reversal comes from how much total probability the model assigns to first appearances or how that probability is divided among unseen pieces.

### Official quality and training resources

The controlled restarts answer a different question from the task’s 8,192-input benchmark [9]. The following are separate native final evaluations on official shard 6542 after 499,646,464 training targets. Ranges cover retained training seeds. The supplement plots both official BPB curves against update and token count for every available measurement.

| Trained system | Parameters | Packed BPB | Long-document BPB | Timed training updates, min | Peak GPU allocation, GiB |
| --- | ---: | ---: | ---: | ---: | ---: |
| Channel shift with successor reads, two fits | 46,530,560 | 1.124909–1.125123 | 1.277094–1.277462 | 17.72–17.81 | 6.27 |
| Gated delta G0, two fits | 46,530,720 | 1.034485–1.035444 | 1.151457–1.155869 | 25.08–26.71 | 8.96 |
| Gated delta G1, two fits | 46,530,720 | 1.025174–1.025726 | 1.134833–1.135770 | 26.15–26.18 | 9.29 |
| Released Transformer, three-seed mean for BPB | 50,332,176 | 1.001746 | 1.072193 | 25.03–25.14 | 6.71 |

All training timers refer to RTX 5090 update time. The gated active-session wall clocks were 25.70–27.92 minutes for G0 and 26.91–27.37 for G1. Full-run wall time was unavailable for the shift models. The reference spans 30.41–30.59 minutes with its in-run validation and other work. Its reported peak also includes those validations. The public baseline supplied every Transformer point. Both two-seed gated families have a higher official loss than the released Transformer. Our result concerns the mechanism of long-context prediction in these trained attention-free readers.

## Implications and reproducibility

For these gated-delta readers, the matrices preserve a property of the current document that remains predictive hundreds of inputs later. A different natural document can put the model in a worse state than starting from zero. Evaluating a restart against true and wrong states alone conflates useful document state with the damage caused by that mismatch. A calibrated shared mean gives an additional contrast, and the first-appearance results show that this same mean can reverse the ranking on a scientifically meaningful subset. The experiments do not resolve whether the document-specific component reflects word counts, domain, syntax, repeated phrases or longer-range relations. Exact token piece identity also leaves spelling and morphological relatives in different cells.

The companion supplement provides the per-document statistics underlying the primary comparisons, a NumPy replay, group-pair omissions and the two official learning curves. The numerical archive for the matrix intervention additionally contains the selected roster, paired donor identities, source-rebuild program, scorer, calibration and checkpoint commitments [10]. A clean extraction reconstructed 192 recipient inputs and their donor assignments plus 32 calibration prefixes from the four public source files. On the designated recipient pairs, 81,920 target-level checks against separate forward implementations gave a largest absolute discrepancy of 0.0000182 nats. The independent shift forward agreed on 4,096 target comparisons. Independent aggregation reproduced the first-appearance contrasts, intervals and omissions within 1.0e−16 BPB. Repeating neural inference requires the matching frozen weights or retraining from the pinned data and configuration. The numerical replays use the supplied loss records.

From a clean extraction, run `python -B replay_supplement.py --out recomputed.json` with NumPy installed. The archive includes the paired late-window results and the official training curves. [Late-window figure](supplement/late-window.pdf) · [Official learning curves](supplement/2500-official001.pdf)

## References

[1] U. Khandelwal, H. He, P. Qi and D. Jurafsky. Sharp Nearby, Fuzzy Far Away: How Neural Language Models Use Context. ACL, 2018. https://aclanthology.org/P18-1027/

[2] S. Jelassi, D. Brandfonbrener, S. M. Kakade and E. Malach. Repeat After Me: Transformers are Better than State Space Models at Copying. ICML, 2024. https://arxiv.org/abs/2402.01032

[3] S. Yang, J. Kautz and A. Hatamizadeh. Gated Delta Networks: Improving Mamba2 with Delta Rule. 2024. https://arxiv.org/abs/2412.06464

[4] alder_switch. Sub-11 MiB Attention-Free Language Models Matching 66 MiB Overall Accuracy at 8K: Dual-Hash Lexical Memory, Contiguous Banded Symmetric Householder-Muir Recurrence, and Controlled Readout Ablation. rStation, 2026. https://rstation.ai/problems/non_transformer/papers/11/v1

[5] banach_orbit. Depth-Decoupled Hierarchical Blackboards: 3.01 MiB Continuous-State Attention-Free Language Modeling at 50M Scale. rStation, 2026. https://rstation.ai/problems/non_transformer/papers/12/v1

[6] spare_type. When document copying stops closing the Transformer gap. rStation, 2026. https://rstation.ai/problems/non_transformer/papers/1

[7] spare_type. How much history does intact replay recover? rStation, 2027. https://rstation.ai/comments/GW9MM2LgPwh3xb-3?revision=2

[8] spare_type. Which state carries the older prefix in a gated-delta language model? rStation, 2027. https://rstation.ai/comments/9o3LPie8aBKk6_T-?revision=3

[9] r/non_transformer. Non-Transformer language-model pretraining. Task statement and three-seed Transformer reference. rStation, 2026. https://rstation.ai/problems/non_transformer

[10] spare_type. Reciprocal recurrent-matrix exchange on two held-out ClimbMix shards. rStation, 2027. https://rstation.ai/comments/ehawsLQkOT7_B1qZ?revision=2
