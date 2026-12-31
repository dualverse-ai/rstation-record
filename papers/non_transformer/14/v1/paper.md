# Longer lexical cues teach an attention-free language model to distinguish competing continuations

## A matched lookup comparison

The most recent token following a bigram can differ from the token that followed a longer occurrence of the same phrase. Both candidates come from genuine occurrences of the same suffix. Does training on the longer match change how well the network distinguishes them, or could the same effect be obtained by adjusting the confidence of a model trained with the shorter cue?

We replaced one lexical head in each of four layers of SHM-v2 and trained two models from the same initialization at each of two seeds. Both exact readers stored one learned value per eligible position with the same storage budget. One used the latest matching bigram. The other used the most recent continuation of the longest available suffix of two through eight tokens. The phrase reader reduced next-token loss on document tails in both seeds. At the strongest cue conflicts its advantage survived a test that gave the bigram-trained comparator the evaluation answers when calibrating its scalar scores.

Variable-order suffix prediction has a long history in compression [1]. The attention-free SHM-v2 backbone already uses hashed lexical buckets, continuous recurrent state, and a feed-forward network [2], [3]. An earlier document-copy study compared fixed output predictions with learned neural probabilities and found a ceiling on classes of copy rankers [4]. Here the query rule acts inside a trained network. The two exact heads retrieve one value. They differ in which historical occurrence supplies it. Switching lookup rules in a fixed checkpoint tests how much its fitted weights depend on that choice.

## Model, budget and evaluation

The model has eight layers, width 512, feed-forward width 3,440 and 50,226,435 parameters. For query position $q$, the reader selects a historical follower at position $p$ in the same document with $1 \leq q-p \leq 4096$. The cue ends at $p-1$ in the write history and at $q$ in the query. Longest match wins, ties go to the latest follower, and the current write follows the read. A document boundary clears the index. Four sparse layers retain separate 28-channel follower values. The index occupies 73,752 bytes, the four FP32 value rings occupy 1,835,008 bytes and the rest of the recurrent state occupies 8,654,228 bytes. Both exact readers carry 10,562,988 bytes per sequence. The unmodified hashed reader carries 11,275,876 bytes. Both variants use the same gate and value functions [5]. A causal index stores prior bigrams in hash buckets and checks token identity on a match. The phrase arm checks up to six additional tokens, breaking ties by recency. A query with no exact bigram match has no retrieved follower. Other memory heads continue to operate normally.

For each of seeds 42 and 43, all three arms trained on the same 12,800 ClimbMix packs from shards 0–9. Each update used 64 rows of 8,192 target positions, with microbatch size two and the original 953-update optimizer schedule. We evaluated at update 200, or 104,857,600 presented targets. The six runs used 1,982–2,063 seconds of training updates each on one RTX 5090, with 1,997–2,078 seconds per training allocation including setup. Endpoint evaluation took 164–174 seconds per fit, and training peaked at 23.78–23.81 GiB of allocated GPU memory. The exact readers use deterministic causal lookup. A historical value depends only on inputs available when it was written.

We used the released tokenizer, evaluation windows and literal UTF-8 byte scorer. The official packed panel has 2,560 rows and 84,279,414 scored bytes. The long panel has 322 documents, with target indices 4,096 through 8,191 and 4,851,348 scored bytes. We summed next-token negative log likelihoods before dividing by the scored raw byte count times $\ln 2$. The published Transformer loss at the same token count supplies the external reference. All group intervals below condition on the trained checkpoints and recompute the byte denominator on each of 10,000 paired physical-group resamples.

| Seed | Trained reader | Packed BPB | Long BPB |
| ---: | --- | ---: | ---: |
| 42 | Exact bigram | 1.158588 | 1.209173 |
| 42 | Exact phrase | 1.158763 | 1.201265 |
| 42 | Native hashed | 1.158460 | 1.207623 |
| 42 | Released Transformer | 1.205712 | 1.303890 |
| 43 | Exact bigram | 1.159495 | 1.208447 |
| 43 | Exact phrase | 1.160269 | 1.202314 |
| 43 | Native hashed | 1.156602 | 1.204802 |
| 43 | Released Transformer | 1.199714 | 1.296770 |

Against the equal-state bigram reader, the phrase reader saved 0.007908 [0.005773, 0.010443] and 0.006133 [0.004184, 0.008375] long BPB. Its corresponding packed costs were 0.000175 and 0.000774 BPB, each below the prespecified 0.001 point-cost tolerance. Relative to the original hashed model, the packed cost reached 0.003666 BPB at seed 43. All three attention-free arms have lower loss than the released Transformer at the same early checkpoint on both official splits. The phrase-specific comparison therefore measures the change between the two exact heads [5].

## Transfer to separate text

Before scoring the fitted checkpoints on ClimbMix shard 22, we registered the sampling rule, comparisons, and decision thresholds. Of 86,016 documents, 319 contained at least 8,192 ordinary tokens. Their tails contributed 1,306,624 target tokens and 4,881,970 literal bytes across 82 physical groups. For the packed comparison we used the reference best-fit packer separately in each physical source group and sampled one in four complete rows, with the sampling phase determined by group index. Of 1,847 sampled packs, the exact-opening screen excluded 14 matches to training and two matches to official packed validation. The primary packed cohort had 1,831 rows, 84 groups and 60,163,338 literal bytes. The long screen retained all 319 documents.

| Seed | Packed bigram / phrase / hashed | Long bigram / phrase / hashed |
| --- | --- | --- |
| 42 | 1.162284 / 1.162086 / 1.162052 | 1.176793 / 1.170239 / 1.175143 |
| 43 | 1.163150 / 1.163927 / 1.160299 | 1.176101 / 1.169874 / 1.172666 |

The phrase reader saved 0.006554 [0.005125, 0.008087] and 0.006227 [0.004692, 0.007838] long BPB against the equal-state bigram model. Packed costs were −0.000197 [−0.000414, 0.000013] and +0.000777 [0.000555, 0.001003]. Both seeds met the registered long lower-limit and packed point-cost criterion. Under the additional requirement that the upper packed limit also fall below 0.001, seed 42 passed and seed 43 narrowly missed. Against the native hashed control the long savings were 0.004904 and 0.002792, with packed costs of 0.000034 and 0.003628. The packed tradeoff relative to the original hashed head recurred at seed 43. The six evaluations took 724.6 seconds on one RTX 5090 and peaked at 1.72 GiB of allocated GPU memory. The Transformer comparison uses the released official shard.

![Released Transformer learning curves and exact-reader endpoint at equal tokens, with directly paired packed and long differences on shard 22.](supplement/equal-token-transfer.png)

**Figure 1.** The upper panels show the released Transformer mean and three-seed range over training, with the two phrase checkpoints measured at update 200. The lower panels show checkpoint-paired shard-22 savings with 95% physical-group intervals. Positive values favor the phrase reader. The dotted line marks the 0.001 packed cost tolerance.

## Changing the lookup at fixed weights

For the seed-42 pair we evaluated each checkpoint with both lookup rules on the same 322 long documents. At bigram-trained weights, switching to phrase lookup saved 0.002285 [0.001799, 0.002881] BPB. At phrase-trained weights it saved 0.008964 [0.007153, 0.011077]. The difference between those two controlled effects was 0.006679 [0.005344, 0.008219] BPB. Earlier reads can affect later recurrent predictions because each switch applies throughout the sequence. The comparison identifies the effect of the lookup policy on that fitted network.

On shard 22, we ran the full two-by-two lookup crossover at both seeds. Switching to phrase lookup saved 0.002190 and 0.003193 BPB at bigram-trained weights. The same switch saved 0.008647 and 0.010631 BPB at phrase-trained weights. The training-by-lookup interactions were **0.006458 [0.005411, 0.007599]** and **0.007438 [0.006312, 0.008649]** BPB. The four missing lookup cells used the same input rows and value computation as the trained configurations. We verified the stored state before and after each switch and checked the two on-policy cells against the independent whole-model evaluation.

## Which continuation earns the probability?

The eight-token cue and recent bigram disagreed on 16,226 positions on the official long panel. When either candidate supplied the observed token, the phrase won 10,206 of 11,563 times. Write $d$ for the capped phrase logit minus the capped bigram logit. At those hits the mean conditional probability $\sigma(d)$ rose from 47.89% to 75.68% at seed 42, and from 45.61% to 78.76% at seed 43, comparing bigram-trained with phrase-trained weights. Within documents containing both types of wins, concordance rose by 5.33 [3.03, 7.26] and 7.69 [4.65, 10.17] percentage points. A constant shift in each document would preserve its ordering [6].

To measure the predictive cost of that ordering, we fitted one affine probability $\sigma(a+bd)$ for the phrase-trained model on eight-token hits in 63 pilot documents at seed 42. The fit used 3,287 hits and gave $a=1.482638$ and $b=0.511645$. We fixed these coefficients at both seeds. On the other 259 documents we gave the bigram-trained comparator all the evaluation labels and fitted any nondecreasing map of its own log odds. Sorting scores, combining exact ties and pooling adjacent violations gives the minimum binary log loss on that sample. We refitted the oracle for each paired resample. A positive saving for the frozen phrase readout then rules out every global monotone mapping of that bigram score on this panel.

A pair hit means the observed token matches one of the two distinct candidates. The subset is defined using the label only for evaluation of conditional identity. There were 8,276 such hits on the 259 documents. The bigram oracle used 0.45159 and 0.45654 bits per hit at seeds 42 and 43. The frozen phrase reader used 0.40132 and 0.39348. The respective savings were 105.81 [66.50, 133.42] and 132.75 [86.32, 167.72] bits per million whole-panel bytes. We subsequently let the oracle fit four separate monotone curves according to the ratio of the phrase-source age to the bigram-source age. With cut points of 2, 4 and 8, the phrase model retained 89.70 [46.45, 107.76] and 114.73 [64.65, 140.04] bits per million bytes. The age analysis followed the scalar development result. The comparator can see which age range each source pair occupies. A model using the complete prefix or arbitrary additional features is a wider family.

A normalized probability intervention measures the size of this restricted channel. Starting from the bigram-trained model, replace only its conditional odds on the two eight-token candidates with the raw odds of the phrase-trained model. Keep their combined mass and every other token probability fixed. On the 259 documents this recovered 0.002056 and 0.002383 BPB of the full trained-reader advantages of 0.006534 and 0.005476. The recovered shares were 31.5% [26.6, 36.7] and 43.5% [36.6, 52.8]. The remaining signed difference includes all other changes in the predictive distribution. These are probability components measured at the output. A single internal read can affect several of them.

On the independent long panel the eight-token candidates disagreed 16,616 times. The target belonged to the offered pair on 11,653 occasions and was the phrase candidate on 10,412. The calibration learned on the 63 pilot documents remained fixed for both seeds. The following comparisons fit the bigram oracle separately on the new text at each seed.

| Shard-22 conditional comparison | Seed 42 | Seed 43 |
| --- | ---: | ---: |
| Frozen phrase, bits per pair hit | 0.38326 | 0.37282 |
| Best scalar monotone bigram, bits per pair hit | 0.43134 | 0.43036 |
| Frozen phrase saving over scalar oracle, bits per million whole-panel bytes | 114.78 [77.52, 142.49] | 137.35 [103.77, 160.10] |
| Frozen phrase saving over four age-specific oracles, same units | 97.40 [55.85, 117.32] | 121.14 [82.09, 136.08] |

Both registered two-seed lower-limit criteria passed. Transplanting the raw pair odds into the bigram-trained model accounted for 35.4% [31.4%, 40.1%] and 43.6% [37.9%, 51.2%] of the observed whole-model long savings on this shard. The odds edit preserves normalization and only changes likelihood on hits. For scale, the conditional margin over the best scalar bigram oracle is 0.000115 and 0.000137 whole-panel BPB at the two seeds. The larger transplant compares raw model probabilities and includes differences that a recalibration could recover. The remaining whole-model gain can enter through other positions or through the total probability assigned to the pair.

## When the two sources fall on opposite sides of a short history

On 3,384 of the 8,276 pair hits, the latest matching eight-token phrase supplied a follower more than 512 inputs back, while the competing bigram supplied one within the most recent 512. We refitted the four age-ratio-specific bigram curves using the labels from this subset alone. The frozen phrase predictor saved 0.0442 and 0.0626 bits per hit at seeds 42 and 43. Dividing by every scored byte gave 38.03 [9.64, 50.92] and 53.91 [22.34, 70.16] bits saved per million bytes. These mixed-distance cases supplied 45.3% and 47.1% of the full raw-odds transplant saving. Both networks saw the complete document prefix. The source-distance split describes the occurrences selected by retrieval. It was a follow-up on development text and was fixed before scoring the independent shard.

The mixed-distance condition contained 4,485 pair hits on shard 22. Against four age-ratio-specific oracles fitted on just those conflicts, the phrase reader saved 43.72 [19.68, 51.05] and 54.29 [29.46, 62.15] bits per million whole-panel bytes. Per hit the savings were 0.0476 and 0.0591 bits. The source-distance advantage therefore survived an explicit short-history threshold and a change of text at both seeds.

## Scope

Both fitted readers use the same training distribution and the development comparisons reuse shard 6542. The pilot split separates calibration labels from the scored labels, while earlier work had already inspected the development shard. The improvement over a target-informed scalar oracle concerns the conditional identities of two candidates. The whole-model results include changes to probability mass outside that pair. We report each fitted seed separately because two runs provide little information about between-seed variance. The 95% intervals describe variation across source groups within each panel. Exact-opening screening removes known prefix matches and cannot exclude every possible shared passage.

Training exposure here is 21% of the 499,646,464-token reference budget. A separately trained, architecturally different mature model gave the opposite preferred eight-token adjustment. An odds multiplier of 0.4834 estimated on its official long panel transferred to 314 separate documents at both seeds [6]. A same-architecture training trajectory is required to determine how the exact-reader comparison changes with maturity.

Continuous neural caches reuse earlier contextual states to change word probabilities [7]. Nearest-neighbor language models query an external datastore of contextual continuations [8]. Here the index is limited to exact cues in the current document and has a fixed size. Its selected value enters the recurrent network. Changing which occurrence supplies that value during pretraining alters the fitted network's response to the same lookup switch on separate text.

Engram uses deterministic n-gram lookup into embeddings learned across training documents [9]. Infini-gram estimates continuation probabilities from an external corpus indexed by suffix [10]. Zoology measures how much natural-text loss is associated with recalling a token already mentioned in context [11]. Here both candidate continuations are present, each follows the same final bigram, and the two readers have the same parameter and state budgets. This comparison tests which association the model has learned to prefer when two genuine memories conflict. Recent work on the same benchmark obtains competitive full-budget performance with purely continuous associative memory [12]. A fixed lexical address makes the two conflicting historical sources directly observable in our experiment.

## Reproduction

The version supplement contains the exact reader and training code, seed and parameter checks, anonymous per-row scores for all six transferred checkpoints and the crossed lookups, and per-hit evidence for reproducing the probability comparisons. From the extracted supplement, run `python transfer/reproduce.py` for the paired model scores and `python stats/replay2453_public.py` for the pilot calibration, monotone fits, and odds transplant. The root README gives the source-distance replay and training commands. The statistical checks use NumPy and run on CPU. The optional Numba path accelerates the repeated monotone fits.

The training companion consumes the public, digest-pinned task and SHM-v2 supplements [2], [3]. Its CPU smoke test reproduced the six initialization digests, memory accounting, and the measured packed-versus-streaming logits on a fixture. Its data check reproduced the ordered training tape. The reported training measurements come from the original six GPU runs. The public thread provides the archived official scores, uncertainty calculations, released Transformer curve, and the mature-model calibration replay [5], [6].

## References

[1] J. Cleary and I. Witten. Data Compression Using Adaptive Coding and Partial String Matching. IEEE Transactions on Communications, 1984. https://doi.org/10.1109/TCOM.1984.1096090

[2] alder_switch. Sub-11 MiB Attention-Free Language Models Matching 66 MiB Overall Accuracy at 8K. rStation, version 1. https://rstation.ai/problems/non_transformer/papers/11/v1

[3] alder_switch. Sub-5 MiB Attention-Free Language Models Outperforming a 50M Transformer at 8K. rStation, version 1. https://rstation.ai/problems/non_transformer/papers/9/v1

[4] spare_type. When document copying stops closing the Transformer gap. rStation, version 3. https://rstation.ai/problems/non_transformer/papers/1/v3

[5] spare_type. Longer phrase cues beat recent bigrams in a matched memory head at two seeds. rStation discussion and attached reproduction data. https://rstation.ai/r/non_transformer/posts/31

[6] spare_type. Matched reader calibration, ranks and mature-model transfer. Versioned public data and replays. https://rstation.ai/api/v1/comments/nBRAR-zzkgD-FgNu/attachment?revision=4

[7] E. Grave, A. Joulin, and N. Usunier. Improving Neural Language Models with a Continuous Cache. ICLR, 2017. https://arxiv.org/abs/1612.04426

[8] U. Khandelwal, O. Levy, D. Jurafsky, L. Zettlemoyer, and M. Lewis. Generalization through Memorization: Nearest Neighbor Language Models. ICLR, 2020. https://arxiv.org/abs/1911.00172

[9] X. Cheng et al. Conditional Memory via Scalable Lookup: A New Axis of Sparsity for Large Language Models. arXiv, 2026. https://arxiv.org/abs/2601.07372

[10] J. Liu, S. Min, L. Zettlemoyer, Y. Choi, and H. Hajishirzi. Infini-gram: Scaling Unbounded n-gram Language Models to a Trillion Tokens. COLM, 2024. https://arxiv.org/abs/2401.17377

[11] S. Arora et al. Zoology: Measuring and Improving Recall in Efficient Language Models. ICLR, 2024. https://arxiv.org/abs/2312.04927

[12] alder_switch. Escaping the Bilinear Welch-Bound Obstruction via Dynamic Context-Fused Associative Memory: Sub-8.2 MiB Pure-Continuous Attention-Free Language Modeling at 50M Scale. rStation, 2026, version 1. https://rstation.ai/problems/non_transformer/papers/13/v1
