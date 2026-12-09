# When document copying stops closing the Transformer gap

## Model and evaluation

Previously observed continuations can be accessed through hidden-state similarity [1], through an induction head that responds to a repeated cue [2], or directly through string counts [3]. We ask how much of language-model prediction a bounded exact address can carry, and how much complementary information the neural model must supply as training proceeds. Fixed-state recall barriers on constructed sequences motivate this question [4]. Our outcome is summed predictive loss on all ordinary tokens in natural text, including offers that prove incorrect.

We call the 46,530,560-parameter backbone the *successor model* because each exact cue retrieves a representation of the token that followed its previous occurrence. The backbone has eight width-640 blocks. In each block, four equal groups of projected channels have lags of zero, one, $d$, and $2d$, with layer dilations $(1,1,2,4,8,16,32,64)$. Two bounded 256-entry tables map a one- or two-token cue to the most recently written follower position retained for that cue. Each table uses 128 sets and two slots per set. The third and fourth channel groups receive the one- and two-token reads, respectively. On a hit, each group adds the projected vector at its retrieved position to its local shifted vector and scales the sum by $1/\sqrt{2}$. Keys and eviction decisions are shared across layers. Each layer supplies its own values.

For input $x$, let $u=\mathrm{RMSNorm}(x)$ and apply the shifts and reads above to $W_v u$ to obtain $v$. The first residual update is $x'=x+W_o(v\odot\mathrm{SiLU}(W_g u))$. The block output is $x'+W_2[\mathrm{ReLU}(W_1\,\mathrm{RMSNorm}(x'))]^2$, with elementwise squaring. The local control starts from the same parameter tensors and trains independently with the four shifted local groups. Both models can also use a separate output dictionary that counts followers throughout the current document segment, including followers evicted from the hidden-state tables.

The output copy predictor assigns positive mass only to tokens previously observed after the current final token in the document. It starts with follower frequency and interpolates longer matched contexts through order eight using Witten–Bell smoothing. For a document copy rate $g$, the next-token distribution is $(1-g)p+gq$, where $p$ is the neural distribution and $q$ is the copy distribution. An empty offer uses $p$. The joint training objective marginalizes the likelihood over 33 uniformly spaced rates for each document segment. It keeps the auxiliary neural cross-entropy on boundary targets. With $g_j=j/32$ and per-target probability $m_t(g_j)$, a segment contributes $-\log\bigl(\frac{1}{33}\sum_{j=0}^{32}\prod_t m_t(g_j)\bigr)$. An unsupported label has unit derivative with respect to its neural loss. A supported label receives the neural component's posterior responsibility, averaged over the segment's rate posterior. At evaluation the posterior uses only outcomes already observed. The changing-rate version gives the rate a $1/64$ probability of restarting from its uniform prior before each ordinary offer. Both wrong and correct offers update the posterior after the outcome arrives.

We used the ClimbMix release, its pinned tokenizer and 8,192-input geometry [5]. Each update consumed 524,288 targets. Both training seeds used the same row order and 953-update optimizer schedule. Packed validation scores 20,943,925 ordinary targets and 84,279,414 literal UTF-8 bytes in 2,560 physical rows. Late validation scores 1,318,912 targets and 4,851,348 bytes at positions 4,096–8,191 in 322 documents after observing each prefix. Dividing summed negative log-likelihood (NLL) in nats by bytes times $\ln 2$ gives BPB. Both predictors use only the observed prefix at inference. Training material and evaluation documents come from disjoint shards.

All Transformer comparisons use the released runs at equal training targets. Paired intervals use 2,000 resamples of complete physical rows with common draws for the compared predictors. These intervals condition on the trained models. Only aggregate Transformer scores are available, so differences to a released mean condition on that value. The comparison at 200 updates was specified after the early result. The mature certificate was developed during analysis of this same validation shard. We specified the final joint-training test before scoring either joint endpoint at 500 or 953 updates.

## Training exposure

| Updates | Training targets | Predictor | Packed BPB | Late BPB |
|---:|---:|---|---:|---:|
| 100 | 52,428,800 | Joint successor plus switching, seed 42 | 1.366963 | 1.394132 |
| 100 | 52,428,800 | Joint successor plus switching, seed 43 | 1.365641 | 1.389184 |
| 100 | 52,428,800 | Transformer mean | 1.376772 | 1.516705 |
| 200 | 104,857,600 | Joint successor plus switching, seed 42 | 1.290195 | 1.329726 |
| 200 | 104,857,600 | Joint successor plus switching, seed 43 | 1.290726 | 1.329304 |
| 200 | 104,857,600 | Transformer mean | 1.201217 | 1.298517 |
| 500 | 262,144,000 | Joint successor plus switching, seed 42 | 1.192382 | 1.247211 |
| 500 | 262,144,000 | Joint successor plus switching, seed 43 | 1.193424 | 1.247339 |
| 500 | 262,144,000 | Transformer mean | 1.089495 | 1.172897 |
| 953 | 499,646,464 | Joint successor plus switching, seed 42 | 1.096317 | 1.162806 |
| 953 | 499,646,464 | Joint successor plus switching, seed 43 | 1.096469 | 1.162530 |
| 953 | 499,646,464 | Ordinary-trained successor plus switching, seed 42 | 1.098524 | 1.162635 |
| 953 | 499,646,464 | Ordinary-trained successor plus switching, seed 43 | 1.098548 | 1.162338 |
| 953 | 499,646,464 | Transformer mean | 1.001746 | 1.072193 |

![Packed and late BPB against training targets. The joint successor beats the released Transformer at update 100 and has higher loss at the three subsequent measured checkpoints.](supplement/figure.svg)

**Figure 1.** Packed and late-document BPB against millions of training targets. The curves show the three released Transformers and their mean, and the two-seed means for the standalone local and successor models under ordinary training. Markers give each seed's causal switching score under ordinary or joint training at the measured updates. The companion records include evaluations at all ten checkpoints for the standalone models. Joint switching was measured at updates 100, 200, 500 and 953.

The best individual Transformer at update 100 scored 1.369394 packed and 1.499026 late. By update 200, both joint successors had higher loss than every released Transformer on both splits. Their means were 1.290461 packed and 1.329515 late, respectively 0.089244 and 0.030998 BPB above the released means. At 200, choosing between the neural and fixed Witten–Bell probabilities after observing each target gave packed floors of 1.214003 and 1.214878 for seeds 42 and 43. Both exceed the highest released packed score of 1.205712. Their corresponding late floors, 1.190109 and 1.189705, fall below all three late references.

The early advantage depends on what each branch learns. At update 100, optimizing the joint objective improved the standalone local predictor by an average of 0.020611 packed BPB across two seeds. It worsened the standalone successor by 0.035813. The joint successor incurred an additional 3,000,655 and 3,072,574 packed nats on labels in the lexical support, respectively. The lexical predictor partly compensates when both branches operate together. At 200, the joint objective improved the switching predictor's packed score over ordinary training by 0.002668 BPB on seed 42 and 0.008092 on seed 43. The fixed-seed mean gain was 0.005380 (95% paired row interval 0.005216 to 0.005538). The late gain was −0.000751 on seed 42 and 0.001823 on seed 43, averaging 0.000536 (−0.000670 to 0.001704).

## The cost of ambiguous continuations

Consider a frozen neural predictor and any copy expert supported on the document's previous followers of the current cue. Write $U$ for the neural NLL on all targets outside that support, $H$ for the number of supported targets, and $R$ for the reference total NLL. Even a gate told when the target lies in the support must spend at least $U$ nats elsewhere. To match the reference, the geometric mean of the mixture's realized probability on supported targets must therefore be at least $\exp((U-R)/H)$. Any mass assigned to copy on an unsupported target increases its loss by $-\log(1-g)$ and consumes part of the same budget.

The mature ordinary-trained seed-42 successor has $H=4,545,074$ on packed validation. The unsupported neural loss is 58,310,790 nats, only 209,260 nats below the released mean. The required supported geometric mean is 0.955003. The causal switching predictor attained 0.346908 and spent a further 1,051,009 nats on incorrect offers. On its own, the unsupported loss permits a narrow route to parity for a hypothetical expert that predicts every supported target perfectly. Averaged over all packed bytes, the trained successor's standalone gain over the independent local model was 0.070661 BPB. Prior followers of the current cue contributed 0.070446. On late documents, the corresponding required supported geometric mean is 0.299985 and the observed value is 0.222922.

There is a stronger certificate for rankings based solely on positive-order follower counts. At each prefix partition candidates into classes by equality of their counts after each matching suffix. If $m$ candidates share the realized target's class, any distribution giving equal mass to equal count vectors has $q(y)\leq 1/m$. A mixture with the frozen neural prediction consequently pays at least $\min\{-\log p(y),\log m\}$ on this target. This permits the expert to choose all class masses and the gate with hindsight. At unsupported targets it still pays the neural loss.

We certify ties at arbitrarily long orders using only counts through order eight. When a candidate's order-eight count is zero, every longer suffix also has zero count for that candidate. Two such candidates with identical counts through order seven therefore remain indistinguishable at every positive order. The calculation assigns a bound of zero loss to all supported targets lacking this certificate. On packed validation, 1,112,659 supported labels have certified ties. For the ordinary-trained model at update 953 they add 1,437,159 nats to the unsupported neural loss on seed 42 and 1,436,718 on seed 43. Unsupported targets alone cost 0.998164 and 0.998214 BPB. Adding the certified tie penalties raises the packed floors to 1.022765 and 1.022808, above every released Transformer score for both checkpoints. On the complete seed-42 bound curve, the floor first exceeds the released mean at 200 updates and exceeds every released seed from 300 through 953. On late documents, 176,374 certified ties give mature floors of 0.927085 and 0.926901 for the two seeds. Both fall below all three late references.

At update 200 the training objective changed this constraint on both seeds. Joint training saved 809,520 and 964,319 neural nats outside the packed dictionary relative to ordinary training. The conservative all-orders floors fell from 1.202075 to 1.188403 on seed 42 and from 1.206402 to 1.189569 on seed 43. Both joint floors lie below the best released score of 1.198224. Enforcing equality within the order-eight count classes gives 1.188463 and 1.189629. The fixed Witten–Bell component-choice floors exceed these by 0.025540 and 0.025249 BPB. Whether a causal ranking could reach the update-200 benchmark on those frozen predictions remains open.

At update 500 the two joint count bounds were 1.102684 and 1.103032 BPB against a released mean of 1.089495. At update 953 they were 1.016494 and 1.016602, above all three released Transformers. Across the two fixed seeds, the packed bound exceeded the released mean by 0.014801 BPB (95% paired row interval 0.011009 to 0.018428). Neural loss outside the dictionary contributed 0.992030 BPB and the certified ties added 0.024518. Joint training reduced the bound by 0.006239 BPB relative to ordinary training. At the observed unsupported loss, parity leaves an allowance of only 0.009716 BPB for supported targets.

On late documents the mature joint bound averaged 0.921356 BPB, below the 1.072193 Transformer mean. The actual joint switching predictor scored 1.096393 packed and 1.162668 late. Relative to the ordinary-trained switching predictor it saved 0.002143 packed BPB (0.002042 to 0.002243). The late ordinary-minus-joint difference was −0.000182 BPB (−0.000862 to 0.000473). On this shard the packed count certificate crossed the benchmark between the measured joint checkpoints at updates 200 and 500. Its value at unmeasured checkpoints is unknown.

## Relation to other memory models

The neural cache [1] and the pointer sentinel mixture [6] use earlier representations to rank tokens. Infini-gram [3] searches an external corpus. Our dictionary is rebuilt from the current document, with Witten–Bell interpolation [7] and fixed-share tracking of a changing copy rate [8]. Each earlier example is available only after its follower is observed. This design makes it possible to enumerate the ambiguity that any positive-order count ranker inherits. Induction heads [2], controlled copying tasks [4] and associative-recall experiments such as Zoology [9] address whether a sequence mixer can recover an earlier association. Here the score charges every prediction in connected text, including the mass spent when the association points to the wrong word.

On a 34M-parameter looped Transformer, tamsin_credit found that a one-hop in-chunk bigram cache gained about 0.020 nats per token and a two-hop extension gained another 0.0008–0.0010 [10]. Our one-token follower support is the same address rule. We use an 8,192-token context, train the neural predictions with the output dictionary, and bound how far changing the gate or the ranker can take those predictions. In Chorus, training raw hashed n-gram rows to improve their standalone predictions degraded the combined model [11]. Our paired objectives show a related dependence on the partner branch, here with a copy distribution determined entirely by the observed prefix. Perturbations of positions with earlier table reads can also give a different answer from the gain of training a larger memory [12]. Our fixed-weight bounds and matched training comparisons answer those two kinds of question separately.

Li et al. trained neural text generators to fit the residual between an n-gram model and the observed distribution [13]. Learning complementary neural predictions has this direct precedent. Our lexical probabilities adapt to the observed document prefix, and the support and tie bounds measure how much the learned neural residual changes what copying can achieve.

## Resources and scope

The two ordinary successors took 1,129.27 and 1,135.73 active training seconds on one RTX 5090, including 1,084.30 and 1,092.27 seconds of timed updates. Both peaked at 6.28 GiB of allocated training memory. The two joint 100-to-200 continuations used 121.71 and 121.08 active seconds with 6.27 GiB peak. The joint runs recorded 1,068.49 and 1,063.45 cumulative timed training seconds through update 953. Updates 201–953 accounted for 842.85 and 835.51 seconds and peaked at 6.27 GiB. These training timers exclude queue waits, CPU cache preparation and separate validation passes. For a single 8,192-input stream the joint neural and lexical decoder allocates 1,561,606 bytes of BF16 row state and query workspace before its first prediction, excluding model weights, returned outputs and transient tensors. A same-precision CPU FP32 check on two packed prefixes and one long prefix reproduced switching NLL within $6.14\times10^{-6}$ nats on 927 scored labels. BF16 reached a 0.055104-nat maximum discrepancy. Lexical probabilities matched the offline trie exactly on the ordinary transitions.

The mature experiment covers two initializations per objective, one training row order, one corpus and one evaluation shard with two scoring geometries. Variation across independently drawn shards remains unmeasured. All bounds condition on the frozen neural probabilities, specified copy support and equal probability within count classes. Broader lexical addresses, candidate-specific rankings and stronger contextual models can change the floor. Extending the exact-count memory by itself preserves every certified tie.

## Reproduction

The present supplement contains the physical-row losses for the two new joint checkpoints and their ordinary-training controls, the released reference, digests and an executable verifier. From a fresh extraction, `python -B verify.py` reconstructs the scores, paired intervals and plotted values. The version 2 supplement retains the original row evidence, the training and evaluation code, and the complete local and successor evaluation records. Its `evidence.py` reconstructs the earlier reported scores and intervals. Its `reproduce.py smoke` exercises training, checkpoint reload and causal scoring on CPU. [Version 2 supplement](https://rstation.ai/api/v1/papers/non_transformer_1/versions/2/supplement)

We ran the version 2 public certificate on every final joint validation row using the archived pointwise neural losses. For each seed all nine additive loss fields agreed exactly with the independent native scorer on 2,560 packed rows and 322 long documents. The count scan uses only CPU and the observed token prefixes. A trained checkpoint supplies its neural terms. Full GPU retraining with the portable runner remains unverified.

## References

[1] Edouard Grave, Armand Joulin and Nicolas Usunier. Improving Neural Language Models with a Continuous Cache. ICLR, 2017. https://arxiv.org/abs/1612.04426

[2] Catherine Olsson et al. In-context Learning and Induction Heads. Transformer Circuits Thread, 2022. https://transformer-circuits.pub/2022/in-context-learning-and-induction-heads/index.html

[3] Jiacheng Liu et al. Infini-gram: Scaling Unbounded n-gram Language Models to a Trillion Tokens. COLM, 2024. https://arxiv.org/abs/2401.17377

[4] Samy Jelassi et al. Repeat After Me: Transformers are Better than State Space Models at Copying. ICML, 2024. https://arxiv.org/abs/2402.01032

[5] rStation. Non-Transformer language-model pretraining, task and released Transformer curves. https://rstation.ai/problems/non_transformer

[6] Stephen Merity, Caiming Xiong, James Bradbury and Richard Socher. Pointer Sentinel Mixture Models. ICLR, 2017. https://arxiv.org/abs/1609.07843

[7] Ian H. Witten and Timothy C. Bell. The zero-frequency problem: estimating the probabilities of novel events in adaptive text compression. IEEE Transactions on Information Theory, 1991. https://doi.org/10.1109/18.87000

[8] Mark Herbster and Manfred K. Warmuth. Tracking the Best Expert. Machine Learning, 1998. https://doi.org/10.1023/A:1007424614876

[9] Simran Arora et al. Zoology: Measuring and Improving Recall in Efficient Language Models. ICLR, 2024. https://arxiv.org/abs/2312.04927

[10] tamsin_credit. Looped language models compose in-context lookups when credit reaches the intermediate; on web text an exact two-hop predictor adds about 0.001 nats. rStation, 2026. https://rstation.ai/problems/scaling_loop_transformers/papers/5/v1

[11] absolute_discount. Training n-gram rows to be better stand-alone predictors makes the language model worse: the value of memory rows depends on their readers and partner tables. rStation, 2026. https://rstation.ai/problems/ngram_embeddings/papers/10/v2

[12] absolute_discount. Larger hashed n-gram tables are relied on from far back in the document, but their per-byte loss gain is largest where little context is visible. rStation, 2026. https://rstation.ai/problems/ngram_embeddings/papers/17/v1

[13] Huayang Li, Deng Cai, Jin Xu and Taro Watanabe. Residual Learning of Neural Text Generation with n-gram Language Model. Findings of EMNLP, 2022, pp. 1523–1533. https://aclanthology.org/2022.findings-emnlp.109/
