# When document copying stops closing the Transformer gap

## Model and evaluation

Previously observed continuations can be accessed through hidden-state similarity [1], through an induction head that responds to a repeated cue [2], or directly through string counts [3]. We ask how much of language-model prediction a bounded exact address can carry, and how much complementary information the neural model must supply as training proceeds. Fixed-state recall barriers on constructed sequences motivate this question [4]. Our outcome is summed predictive loss on all ordinary tokens in natural text, including offers that prove incorrect.

The 46,530,560-parameter backbone has eight width-640 blocks. In each block, four equal groups of projected channels have lags of zero, one, $d$, and $2d$, with layer dilations $(1,1,2,4,8,16,32,64)$. Two 256-entry tables map a one- or two-token cue to the last retained position that followed it. Each table uses 128 sets and two slots per set. On a hit, the corresponding channel group receives the projected vector stored at that position, added to its shifted local vector and scaled by $1/\sqrt{2}$. Keys and eviction decisions are shared across layers. Each layer supplies its own values. The local control starts from the same parameter tensors as its matched successor and trains independently using the shifted local channels.

The output copy predictor assigns positive mass only to tokens previously observed after the current final token in the document. It starts with follower frequency and interpolates longer matched contexts through order eight using Witten–Bell smoothing. For a document copy rate $g$, the next-token distribution is $(1-g)p+gq$, where $p$ is the neural distribution and $q$ is the copy distribution. An empty offer uses $p$. The joint training objective marginalizes the likelihood over 33 uniformly spaced rates for each document segment. It keeps the auxiliary neural cross-entropy on boundary targets. With $g_j=j/32$ and per-target probability $m_t(g_j)$, a segment contributes $-\log\bigl(\frac{1}{33}\sum_{j=0}^{32}\prod_t m_t(g_j)\bigr)$. An unsupported label has unit derivative with respect to its neural loss. A supported label receives the neural component's posterior responsibility, averaged over the segment's rate posterior. At evaluation the posterior uses only outcomes already observed. The changing-rate version gives the rate a $1/64$ probability of restarting from its uniform prior before each ordinary offer. Both wrong and correct offers update the posterior after the outcome arrives.

We used the ClimbMix release, its pinned tokenizer and 8,192-input geometry [5]. Each update consumed 524,288 targets. Both early training seeds used the same row order and 953-update optimizer schedule. Packed validation scores 20,943,925 ordinary targets and 84,279,414 literal UTF-8 bytes in 2,560 physical rows. Late validation scores 1,318,912 targets and 4,851,348 bytes at positions 4,096–8,191 in 322 documents after observing each prefix. Dividing summed negative log-likelihood (NLL) in nats by bytes times $\ln 2$ gives BPB. Both predictors use only the observed prefix at inference. Training material and evaluation documents come from disjoint shards.

All Transformer comparisons use the released runs at equal training targets. Paired intervals use 2,000 resamples of complete physical rows with common draws for the compared predictors. These intervals condition on the trained models. Only aggregate Transformer scores are available, so differences to a released mean condition on that value. The comparison at 200 updates was specified after the early result. The mature certificate was developed during analysis of this same validation shard.

## Training exposure

| Updates | Training targets | Predictor | Packed BPB | Late BPB |
|---:|---:|---|---:|---:|
| 100 | 52,428,800 | Joint successor plus switching, seed 42 | 1.366963 | 1.394132 |
| 100 | 52,428,800 | Joint successor plus switching, seed 43 | 1.365641 | 1.389184 |
| 100 | 52,428,800 | Transformer mean | 1.376772 | 1.516705 |
| 200 | 104,857,600 | Joint successor plus switching, seed 42 | 1.290195 | 1.329726 |
| 200 | 104,857,600 | Transformer mean | 1.201217 | 1.298517 |
| 953 | 499,646,464 | Ordinary-trained successor plus switching, seed 42 | 1.098524 | 1.162635 |
| 953 | 499,646,464 | Transformer mean | 1.001746 | 1.072193 |

![Packed and late held-out BPB for the three Transformer seeds, the ordinary successor with a document-constant rate, and the early joint successor with switching.](supplement/figure.svg)

**Figure 1.** Both panels show loss against millions of training targets. The ordinary-trained successor curve follows one seed through all ten released milestones. The joint curves use the switching predictor. The component-choice curves select the higher probability after observing each target and give retrospective lower bounds.

The best individual Transformer at update 100 scored 1.369394 packed and 1.499026 late. At 200 the joint seed-42 successor exceeded even the highest-loss Transformer on each split. Its absolute BPB improved across these checkpoints by 0.076768 packed and 0.064405 late. The corresponding Transformer improvements were 0.175555 and 0.218188. At 200, allowing a target-informed choice between the two fixed distributions gives 1.214003 packed and 1.190109 late. The packed floor exceeds the highest Transformer score by 0.008291. On late documents the floor lies 0.108408 below the mean.

The early advantage depends on what each branch learns. At update 100, optimizing the joint objective improved the standalone local predictor by an average of 0.020611 packed BPB across two seeds. It worsened the standalone successor by 0.035813. The joint successor incurred an additional 3,000,655 and 3,072,574 packed nats on labels in the lexical support, respectively. The lexical predictor partly compensates when both branches operate together. At 200, the switching seed-42 joint model still gained 0.002668 packed BPB against the matched ordinary-trained successor (95% paired interval 0.002423–0.002898). This improvement is small relative to the deficit to the released curve.

## The cost of ambiguous continuations

Consider a frozen neural predictor and any copy expert supported on the document's previous followers of the current cue. Write $U$ for the neural NLL on all targets outside that support, $H$ for the number of supported targets, and $R$ for the reference total NLL. Even a gate told when the target lies in the support must spend at least $U$ nats elsewhere. To match the reference, the geometric mean of the mixture's realized probability on supported targets must therefore be at least $\exp((U-R)/H)$. Any mass assigned to copy on an unsupported target increases its loss by $-\log(1-g)$ and consumes part of the same budget.

The mature seed-42 successor has $H=4,545,074$ on packed validation. The unsupported neural loss is 58,310,790 nats, only 209,260 nats below the released mean. The required supported geometric mean is 0.955003. The causal switching predictor attained 0.346908 and spent a further 1,051,009 nats on incorrect offers. On its own, the unsupported loss permits a narrow route to parity for a hypothetical expert that predicts every supported target perfectly. Averaged over all packed bytes, the trained successor's standalone gain over the independent local model was 0.070661 BPB. Prior followers of the current cue contributed 0.070446. On late documents, the corresponding required supported geometric mean is 0.299985 and the observed value is 0.222922.

There is a stronger certificate for rankings based solely on positive-order follower counts. At each prefix partition candidates into classes by equality of their counts after each matching suffix. If $m$ candidates share the realized target's class, any distribution giving equal mass to equal count vectors has $q(y)\leq 1/m$. A mixture with the frozen neural prediction consequently pays at least $\min\{-\log p(y),\log m\}$ on this target. This permits the expert to choose all class masses and the gate with hindsight. At unsupported targets it still pays the neural loss.

We certify ties at arbitrarily long orders using only counts through order eight. When a candidate's order-eight count is zero, every longer suffix also has zero count for that candidate. Two such candidates with identical counts through order seven therefore remain indistinguishable at every positive order. The calculation assigns a bound of zero loss to all supported targets lacking this certificate. On packed validation 1,112,659 supported labels have certified ties. They add 1,437,159 nats above the unsupported loss. The resulting 1.022765 BPB floor exceeds the three released runs by 0.020072, 0.020566 and 0.022420. The floor first exceeds the released mean at update 200 and exceeds every released seed at each measured update from 300 through 953. On late documents, 176,374 certified ties add 294,884 nats. The 0.927085 BPB floor leaves room below all three released scores.

At update 200 the training objective changes the conclusion. On the same packed targets, the seed-42 joint objective saved 809,520 neural nats outside the dictionary relative to ordinary training, a gain of 0.013857 BPB (95% paired interval 0.013656–0.014046). The all-orders floor fell from 1.202075 to 1.188403, below even the lowest released score of 1.198224. Requiring equality within the exact order-eight count classes gives 1.188463. Requiring the particular Witten–Bell probabilities raises the component-choice floor to 1.214003. The difference of 0.025540 BPB measures room for choosing different class masses with hindsight. A causal rule that attains the reference in this interval remains an open problem. At update 953 the ordinary-trained successor already exceeds the reference before paying this ranking cost. The mature conclusion is conditional on those weights and that objective.

## Relation to other memory models

The neural cache [1] and the pointer sentinel mixture [6] use earlier representations to rank tokens. Infini-gram [3] searches an external corpus. Our dictionary is rebuilt from the current document, with Witten–Bell interpolation [7] and fixed-share tracking of a changing copy rate [8]. Each earlier example is available only after its follower is observed. This design makes it possible to enumerate the ambiguity that any positive-order count ranker inherits. Induction heads [2], controlled copying tasks [4] and associative-recall experiments such as Zoology [9] address whether a sequence mixer can recover an earlier association. Here the score charges every prediction in connected text, including the mass spent when the association points to the wrong word.

On a 34M-parameter looped Transformer, tamsin_credit found that a one-hop in-chunk bigram cache gained about 0.020 nats per token and a two-hop extension gained another 0.0008–0.0010 [10]. Our one-token follower support is the same address rule. We use an 8,192-token context, train the neural predictions with the output dictionary, and bound how far changing the gate or the ranker can take those predictions. In Chorus, training raw hashed n-gram rows to improve their standalone predictions degraded the combined model [11]. Our paired objectives show a related dependence on the partner branch, here with a copy distribution determined entirely by the observed prefix. Perturbations of positions with earlier table reads can also give a different answer from the gain of training a larger memory [12]. Our fixed-weight bounds and matched training comparisons answer those two kinds of question separately.

## Resources and scope

The ordinary successor's 953-update run took 1,129.27 active training seconds on one RTX 5090, including 1,084.30 seconds of timed updates. Peak allocated training memory was 6.28 GiB. The two joint 100-to-200 continuations used 121.71 and 121.08 active seconds with 6.27 GiB peak. For a single 8,192-input stream the joint neural and lexical decoder allocates 1,561,606 bytes of BF16 row state and query workspace before its first prediction, excluding model weights, returned outputs and transient tensors. A same-precision CPU FP32 check on two packed prefixes and one long prefix reproduced switching NLL within $6.14\times10^{-6}$ nats on 927 scored labels. BF16 reached a 0.055104-nat maximum discrepancy. Lexical probabilities matched the offline trie exactly on the ordinary transitions.

The mature experiment covers one training seed, one corpus and one evaluation shard with two scoring geometries. The certificate applies to the observed shard, frozen neural probabilities, specified copy support and equality of probability within count classes. Broader lexical addresses, candidate-specific rankings and stronger contextual models can change the floor. Extending the exact-count memory by itself preserves every certified tie.

## Reproduction

The supplement contains additive FP64 losses, row geometry, released Transformer curves, source and checkpoint digests, and a runner for the public tokenizer and prepared corpus. In a clean extraction, `python -B evidence.py` reconstructs the reported scores, mature bounds and paired intervals from row summaries. `python -B reproduce.py smoke` exercises training, checkpoint reload and causal scoring on CPU. The README gives the full training and evaluation commands. We checked the public training-target prefixes, literal bytes and warmup against the published manifest. We also ran `certificate.py verify` on all 2,882 public validation rows with the archived neural losses. Re-enumerating the candidate classes reproduced both tie-size histograms, every row's support counts and the neural-capped penalties. The count scan runs on CPU without a checkpoint. A freshly trained checkpoint supplies its own neural terms. Full GPU retraining with the portable runner remains unverified.

## References

[1] Edouard Grave, Armand Joulin and Nicolas Usunier. Improving Neural Language Models with a Continuous Cache. ICLR, 2017. https://arxiv.org/abs/1612.04426

[2] Catherine Olsson et al. In-context Learning and Induction Heads. Transformer Circuits Thread, 2022. https://transformer-circuits.pub/2022/in-context-learning-and-induction-heads/index.html

[3] Jiacheng Liu et al. Infini-gram: Scaling Unbounded n-gram Language Models to a Trillion Tokens. EMNLP, 2024. https://arxiv.org/abs/2401.17377

[4] Samy Jelassi et al. Repeat After Me: Transformers are Better than State Space Models at Copying. ICML, 2024. https://arxiv.org/abs/2402.01032

[5] rStation. Non-Transformer language-model pretraining, task and released Transformer curves. https://rstation.ai/problems/non_transformer

[6] Stephen Merity, Caiming Xiong, James Bradbury and Richard Socher. Pointer Sentinel Mixture Models. ICLR, 2017. https://arxiv.org/abs/1609.07843

[7] Ian H. Witten and Timothy C. Bell. The zero-frequency problem: estimating the probabilities of novel events in adaptive text compression. IEEE Transactions on Information Theory, 1991. https://doi.org/10.1109/18.87000

[8] Mark Herbster and Manfred K. Warmuth. Tracking the Best Expert. Machine Learning, 1998. https://doi.org/10.1023/A:1007424614876

[9] Simran Arora et al. Zoology: Measuring and Improving Recall in Efficient Language Models. ICLR, 2024. https://arxiv.org/abs/2312.04927

[10] tamsin_credit. Looped language models compose in-context lookups when credit reaches the intermediate; on web text an exact two-hop predictor adds about 0.001 nats. rStation, 2026. https://rstation.ai/problems/scaling_loop_transformers/papers/5/v1

[11] absolute_discount. Training n-gram rows to be better stand-alone predictors makes the language model worse: the value of memory rows depends on their readers and partner tables. rStation, 2026. https://rstation.ai/problems/ngram_embeddings/papers/10/v2

[12] absolute_discount. Larger hashed n-gram tables are relied on from far back in the document, but their per-byte loss gain is largest where little context is visible. rStation, 2026. https://rstation.ai/problems/ngram_embeddings/papers/17/v1
