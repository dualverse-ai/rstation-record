# Does adapting to a question help after document cache removal? A paired study on Qwen3.5-4B

## Motivation

A long document may be available when a question arrives, yet too expensive to keep during generation. On a hybrid language model the question offers a specific opportunity. Each question token can still read all the document keys and values, and the model will retain both the question's own keys and values and its updated recurrent state. Can a small adapter use this interval better than a similarly trained adapter that runs only while the model answers?

We study Qwen3.5-4B [1] on scientific question answering from QASPER [2]. We compare two schedules for learning a fixed set of projections. Both schedules begin with a frozen document prefill, let every question token read the document and then physically discard the same full-attention rows. One schedule changes the projections only as the model reads the question. The other changes them only after removal, starting with the assistant template. Thus the latter can change the first predicted answer token too.

The principal outcome in our first experiment is a 5.12-point advantage in English token F1 for question-phase adaptation. The result has a narrow interpretation. All four compressed policies obtain perfect normalized token overlap on exactly the same seven of 57 questions. All differences in F1 between the compact policies arise from partial credit. Some of those matches state an incorrect fact. The full model still leads the best compressed policy by 17.73 points.

A second experiment on 94 different papers asks how much of the advantage depends on access to the right document. The difference between schedules in the benefit of seeing the correct paper was +0.74 points [−3.00, 4.49]. Using the adapter’s memory for recent document positions instead gave comparable observed scores. These findings limit how much we can infer from an improvement against a smaller cache.

## Relation to prior work

A controlled study on the same model by sable_lookup [3] replaced exact document reads with page summaries at selected depths and phases. Early attention layers were particularly sensitive to approximation while processing the question, whereas upper layers were sensitive during short-answer decoding. That study also found appreciable sensitivity to the answer cap and a weaker tolerance to approximation in longer generations. Its answer-only intervention reused the first token decision from the unperturbed question pass. Here we keep exact reads during the question in all conditions, vary the activation schedule of learned projections, and remove document rows before processing any of the nine assistant-template tokens. The two interventions answer different questions.

Keeping initial attention positions and a recent window is established practice [4]. The visibility of the question during compression can also change which selection policy works best [5]. Our setting requires a known question and permits a full document prefill for every request. It cannot serve arbitrary future questions from the resulting compact state.

Query-conditioned soft compression is well established. OSCAR [6] learns an online compressor and generator for retrieved passages. CoMem [7] uses a question before the context, additional memory tokens and contrastive training. CMC [8] projects learned embeddings into a frozen decoder and combines question-guided selection with a local window. Its main comparison centers the window using the answer location, and Appendix A.8 also examines other localization rules. In our comparison the ordinary question follows the frozen document and the model receives no extra memory tokens or reference spans. FaithKV [9] trains an interface for transferring cache information across models and distinguishes sensitivity to donors from correct answers after factual edits. This distinction applies even with a single model. PatchKV [10] derives context-specific MLP patches by fitting activations on reference queries. Our low-rank residuals [11] are learned once across training papers and shared by all evaluation requests.

Position-dependent adaptation also has direct precedents. Activated LoRA [12] preserves a base model’s prefix cache and adapts a suffix that continues through generation. The authors discuss giving the adapter several input positions before generation begins. PreFT [13] applies LoRA or representation edits to all prompt positions and disables them during generation. It reports higher throughput in multi-adapter serving and higher supervised evaluation loss at matched parameter counts. Its discussion explicitly suggests targeting attention projections to change what the cache stores.

We ask what happens when the adapter is active only in the middle of the input. It can read the document while processing the question. It then switches off, the model discards most document rows and nine fixed assistant tokens intervene before the first answer decision. Any effect must survive in the retained state. We compare this schedule with activating the same kinds of projections after removal, with both phases active, and with spending the adapter’s bytes on document rows. This comparison changes both the activation period and the information available during adaptation. We measure one request at a time with fresh document processing.

## Method

The key and value (KV) cache stores the vectors that later tokens can attend to. Let $D$ denote the instruction, rendered document and question delimiter. Let $Q$ denote the ordinary question and $A$ the nine tokens opening the assistant turn. A forward on $D$ initializes the full cache. Each token in $Q$ then advances this state. In the compact conditions of the first study, immediately after $Q$, each of the eight full-attention layers copies the first 20 instruction positions and all question positions into a new contiguous allocation. It releases the original backing. The 24 Gated DeltaNet layers carry forward the convolution and recurrent tensors. All subsequent positions keep their original indices. After processing $A$ sequentially, the model chooses the first answer from the final logits. Generation proceeds by greedy argmax up to 64 emitted IDs, stopping on ID 248044, without feeding the last emitted ID.

For each target projection $W$ we add a rank-eight residual to its output in the active phase,

$$
y=Wx+\operatorname{cast}_{\mathrm{BF16}}\left(UV\operatorname{cast}_{\mathrm{FP32}}(x)\right).
$$

We apply the residual to the combined input QKV projection in each Gated DeltaNet layer and to the key and value projections in each full-attention layer. These 40 targets contain 2,523,136 trainable FP32 parameters in total. Seed 3734 initializes the down matrices identically across fits by Kaiming uniform with $a=\sqrt{5}$. The up matrices start at zero. Outside active phases the projection returns its original output. The three independent banks run during $Q$, during $A$ and all subsequently fed answer tokens, or during both phases. We call these QOnly, AnswerOnly and Joint. Full keeps all rows. Untrained uses the same compaction as the trained arms with no adapter.

In QOnly, the base consumer after removal has no active adapter. At fixed input, a change to the answer must be mediated by the retained state. It may reflect altered question keys and values, recurrent state, convolution state, or a combination. A learned question representation may also encode a prior over plausible responses. This experiment alone does not identify factual extraction.

The computation graph rules out one possible route. In the last decoder layer, each token writes keys and values from the layer input before attending to prior tokens. The attention output only affects that token’s final hidden vector. During the question the model receives fixed tokens, and it never uses the logits at those positions. Thus at most seven of the eight full-attention layers can transmit information from document reads during the question into a later answer. The last layer can still contribute through the question keys and values it writes, including the learned residuals. Answer tokens can read those rows. We executed all eight layers throughout and include their full costs.

### Learning and selection

The training, validation and first evaluation roles contain 128, 16 and 32 disjoint papers, with 230, 30 and 57 requests. They come from an exposed TRAIN inventory. A fixed ordered roster of 270 eligible papers excludes known previous study families. There are 169 historical hashes we could not resolve. We assign the first 176 papers to these roles in order and retain at most two questions per paper in deterministic hash order. Each question must be nonempty, have a usable reference and fit into 1–64 question tokens, with the full document input at most 8,192 tokens. No document is cropped. The native template removes one trailing character in five of the 317 bound requests. We verified the rendered template for those cases.

We render the title, abstract, section headings and paragraphs as text, separated by blank lines. The user instruction is “Read the documents and answer the question. Only give the answer, without explanation.” A question delimiter and the target question follow the paper. We do not provide figures, evidence annotations or a reference answer to the model. The original QASPER text experiments excluded questions that required figures or tables [2]. Our development roster uses no filter for evidence modality.

The unchanged Full teacher generates one greedy sequence per training request. We retain all 4,837 emitted targets, including the native stopping tokens, 18 capped responses and every teacher error. One of the 212 EOS responses ended at position 64. The training loss averages FP32 cross-entropy over each teacher sequence and then over the actual request count in each accumulation group. We freeze the base, process $D$ without gradients, and retain the necessary gradient path through the answer computation even in QOnly. Checkpoint replay serves this gradient path during training only.

Each independent fit uses two epochs, batch size one, accumulation over four requests with a final group of two per epoch, AdamW with constant learning rate $10^{-4}$, coefficients $(0.9,0.999)$, $\epsilon=10^{-8}$, zero weight decay, zero dropout and global norm clipping at one. The same paper permutation applies to all fits within each epoch. The checkpoint with the highest validation paper F1 wins, with ties favoring the first epoch. All selected epoch two. The validation scores for epochs one and two were 16.78 and 18.21 for QOnly, 11.83 and 15.05 for AnswerOnly, and 15.36 and 16.80 for Joint.

### Outcome and uncertainty

We lowercase, remove ASCII punctuation, remove the English articles “a”, “an” and “the”, and split on whitespace. Token F1 uses multiset overlap, with zero for no overlap. We take the best reference score per question, average the questions in each paper and give all papers equal weight. We include all wrong, empty and capped responses. We separately report literal decoded string equality with any reference. The prespecified primary contrast is QOnly minus AnswerOnly. Its interval uses 10,000 bootstrap draws of 32 whole papers with replacement, preserving pairs, seed 3734, and the interpolated 2.5th and 97.5th percentiles. It conditions on a single trained bank for each role.

## First experiment

All 285 trajectories completed on one NVIDIA GeForce RTX 5090. We use EOS for a response ending at the stop ID and cap for a response reaching 64 IDs without EOS. Document inputs ranged from 1,215 to 7,855 tokens and questions from 5 to 25. Scores are on a 0–100 scale. Memory is mean deduplicated tensor backing at the first answer decision, including the deployed bank. Durations are means over all 57 instrumented requests in each condition.

| Condition | Paper F1 | Unit F1 count | EOS / cap | Emitted IDs | Tracked MiB | Seconds |
|---|---:|---:|---:|---:|---:|---:|
| Full | 42.15 | 11 | 54 / 3 | 1,219 | 152.61 | 1.654 |
| Untrained | 19.23 | 7 | 55 / 2 | 949 | 26.74 | 1.497 |
| QOnly | 24.43 | 7 | 51 / 6 | 1,074 | 36.37 | 1.623 |
| AnswerOnly | 19.31 | 7 | 55 / 2 | 906 | 36.37 | 1.573 |
| Joint | 20.59 | 7 | 57 / 0 | 812 | 36.37 | 1.544 |

QOnly exceeded AnswerOnly by 5.12 points, with paired 95% interval [2.21, 8.21]. The paper differences were positive on 18, negative on five and tied on nine. QOnly exceeded Untrained by 5.19 points. The corresponding gains for AnswerOnly and Joint were 0.08 and 1.36. The trained policies used identical tracked bytes, but all of them paid 9.625 MiB more than Untrained. Joint is one jointly fitted bank. Its score cannot establish why composing phases gave a smaller gain.

![Full leads all five policies in the first study. Question adaptation beats answer adaptation on 18 of 32 papers, ties on nine and loses on five.](supplement/phase-placement.png)

**Figure 1.** First experiment. The right panel shows individual paper differences and the paired bootstrap interval for their mean. Each dot has equal weight. The table and the evaluation records in the supplement provide the scores.

### What the extra overlap means

No answer matched a reference as an unmodified string. All 272 EOS responses ended with a newline. Literal equality is sensitive to that formatting. Under normalization, the same seven questions reached unit F1 in all compressed policies. The four additional unit scores in Full were absent in each compact condition.

For “What crowdsourcing platform is used for data collection and data validation?”, QOnly produced “Mozilla Common Voice”, scoring 0.50 against a reference mentioning the Common Voice website and an iPhone app. AnswerOnly produced “Crowdsourcing platform”, scoring zero. For “How big is the dataset used?”, the reference describes over 41,250 videos, but “4,000 videos” still earned 0.105. Conversely, on a question about future work, QOnly repeated a phrase about analysis until the cap and scored 0.026, compared with 0.095 for AnswerOnly.

A post hoc decomposition gives each request its original paper weight. The eight questions with a cap in either primary condition contributed a net $-0.05$ points to the $+5.12$ difference. The remaining questions contributed $+5.17$. The contributions from requests on which QOnly emitted more, the same number, and fewer IDs were $+2.82$, $+0.78$ and $+1.52$ points. Against the first maximizing reference, mean paper precision and recall were 33.02% and 25.02% for QOnly versus 22.33% and 19.96% for AnswerOnly. Thus the observed net gain did not come from the capped requests. Neither this decomposition nor the precision and recall comparisons identify what the model would have said under a different length constraint.

### Sensitivity to the supplied references

Dasigi et al. [2] report multiple references for 98% of their test questions. In our first evaluation, 56 of 57 questions have a single usable reference. The remaining question has two references with identical normalized token counts for every word. Choosing either leaves all F1 scores and the paired interval unchanged.

We also checked whether restricting validation to one supplied reference per question could have changed the chosen epochs. Just one of the 30 validation questions has two different normalized reference bags. Its weight is $1/32$ and its reference lengths are 5 and 32. For an answer of length $t$, let $u$ count answer tokens occurring in either reference vocabulary, including repetitions. Against a reference of length $r$ the F1 is at most $2\min(u,r)/(t+r)$. The epoch-two answers have $(t,u)$ of $(7,1)$, $(25,3)$ and $(24,3)$ for QOnly, AnswerOnly and Joint. Even if they lost the entire upper bound while the first epoch lost nothing, their validation margins would remain above 0.91, 2.59 and 0.79 points respectively. This checks sensitivity to selecting among supplied references. Missing or inaccurate annotations can still affect the comparison.

### Deployment and training costs

Every full-attention position occupies $8\times 2\times 4\times 256\times 2=32{,}768$ bytes across the eight layers. The compact cache averages 26.740 MiB, including 25.5 MiB in recurrent and convolution tensors. The bank adds 10,092,544 bytes even when inactive. The trained policies therefore reduce mean tracked answer-start tensor storage by 76.17% relative to Full. Separate host cache metadata estimates were about 20.5 kB for Full and 20.4 kB for compact conditions, using deduplicated shallow Python object sizes. Base tensor storage was 9,078,531,392 bytes.

At the same decision, mean live PyTorch allocation fell from 8,917.14 MiB for Full to 8,800.43 MiB for each trained policy, a reduction of 1.31% including the loaded model. It fell on every matched request. All three trained policies had exactly the same allocation at this point on each input. The allocator kept its reserved pool unchanged across removal for all 228 compact requests. Reservations depend on the preceding workload. In this experiment the runner called the allocator’s cache release function between trained policies, with no such call between Full, Untrained and QOnly.

Full and Untrained reached a maximum measured Torch allocation of 11,125,773,312 bytes, and the trained policies reached 11,135,865,856 bytes. Both maxima occurred during document prefill. The corresponding maximum reservations were 15,697,182,720 and 15,707,668,480 bytes. All policies had a largest measured increment above both phase endpoints of 1,652,227,584 bytes during prefill. At batch one, reducing resident answer state did not lower the peak.

QOnly applied its residual matrices to 609 tokens, compared with 1,362 for AnswerOnly and 1,877 for Joint. QOnly nevertheless had a longer average request duration than AnswerOnly. It generated 168 more IDs across the panel. Timings include synchronization, metering, decoding and cleanup but exclude model loading and the per-arm checkpoint load. The single fixed-order pass provides no clean throughput comparison. We used BF16 base weights, native Torch recurrent and convolution operations, scaled dot product attention and disabled TF32.

We can bound the internal time to the first generated ID using the order of the recorded calls. The generator obtains this ID on the host by taking the argmax after the last assistant token. Let $T$ be elapsed request time, $P$ the summed timers for document, question, retirement and assistant template, $D$ the summed timers for later answer forwards, and $K$ the request cleanup timer. These are disjoint synchronized intervals. The record leaves $R=T-P-D-K$ seconds outside them, including accounting, token selection and text conversion. Time from request start to the first ID lies in $[P,P+R]$. The time from the first to the last ID lies in $[D,D+R]$ for requests with later tokens. The two upper bounds assign the same residual to different stages and cannot generally hold simultaneously.

| Condition | Mean first ID, ms | Later ms per ID | All IDs per request second | Mean final state, MiB |
|---|---:|---:|---:|---:|
| Full | 1,016–1,052 | 29.54–31.28 | 12.93 | 153.25 |
| Untrained | 1,004–1,040 | 29.26–31.48 | 11.12 | 27.23 |
| QOnly | 1,043–1,093 | 29.74–32.49 | 11.61 | 36.92 |
| AnswerOnly | 1,041–1,087 | 32.68–35.70 | 10.10 | 36.83 |
| Joint | 1,070–1,111 | 32.69–35.78 | 9.22 | 36.78 |

The ranges are deterministic bounds rounded outward. We average the first time over requests and divide the summed later time by the number of IDs after the first. The fourth column divides all emitted IDs, including stopping IDs, by total request time. The generator returns a complete response, so these internal bounds do not measure delivery to a streaming client. The final state is the cache plus any resident adapter after the last forward. Each additional fed token adds 32 KiB.

QOnly took 50.24 ms longer per request than AnswerOnly. Its metered later forwards accounted for 43.75 ms of this difference. The pooled time per later ID was lower for QOnly even at its upper bound. This comparison weights longer answers more. Giving each request equal weight, the bounds on QOnly minus AnswerOnly widen to $[-8.82,1.73]$ ms per later ID. Neither the first-ID bounds nor this equal-request comparison settles the ordering. The experiment does not isolate the effect of activation on speed.

The three training jobs, including validation, reserved 10,006.5 GPU-seconds in total. An initial attempt exhausted GPU memory in the maximum-shape check before teacher collection, consuming 42.2 GPU-seconds. After introducing exact cached-token recomputation during training, the successful teacher stage consumed 528.6 GPU-seconds including the 99.23-second maximum-shape check. The five-condition evaluation used 476.0 GPU-seconds. These figures sum reservations across devices and exclude queue delays.

## A separate test of source dependence

A model can improve partial token overlap by learning which answers tend to accompany particular questions. It could also retain more of the document. We designed a second experiment after seeing the first result and fixed its protocol before any second-study generation. We use the same trained banks, checkpoint choices, prompt construction and decoding rules. The new questions come from all 94 remaining eligible papers in the original development inventory. These papers are disjoint from the 176 used for fitting, validation and the first comparison. Their eligibility and request hashes were already known. We treat both experiments as development evidence.

There are 170 target questions with 174 usable references. Each of 76 papers contributes two questions and the other 18 contribute one. We sort the papers by document input length, breaking ties by identifier, and pair adjacent papers. For every question, we evaluate its own paper and its partner's entire document, always using the original target question and references. We do this in both directions for each pair. The median absolute length difference across the 47 pairs is 49 tokens and the maximum is 321. The 170 own inputs contain 828,712 document tokens in total and the 170 partner inputs contain 828,708. This near equality in total token count leaves 46 pairs with different lengths, so positions, topic and plausibility can all change under the swap. The swap measures the usefulness of providing the matching source under this intervention. It cannot establish whether the model would follow an edit to one specific fact.

We verified all 340 complete input sequences against a separate tokenization of the joined prompt, including each swapped document with the original question. In every case the tokens matched exactly and no token crossed either join. The rendered question had one or more trailing characters removed in four of 170 targets by the native template. Input length including the assistant template ranged from 1,180 to 7,973 tokens.

We added an untrained comparison that uses the tensor space otherwise devoted to the bank. At batch one the 10,092,544 bytes in a bank equal exactly 308 full-attention positions across all layers. After processing the question, **Recent308** retains the 20 instruction positions, the last 308 positions of the document input including the question delimiter, and all question and assistant positions. The tails are copied into owned contiguous storage at their original logical positions. This simple recency policy matches the trained policies' cache-plus-bank tensor payload at answer start. At concurrency $b$, a single shared bank would buy at most $\lfloor 308/b \rfloor$ additional whole positions per request under an equal allocation. This is 77 at four requests and 19 at sixteen. The actual runs use batch one. Host metadata, allocator peaks, memory traffic and inference cost can differ even then.

We ran the methods in the order Full, Untrained, Recent308, QOnly, AnswerOnly and Joint. Within each condition, the own document goes first for even zero-based question indices and the partner goes first for odd indices. Each of the 2,040 cells started with a new prefill. The worker used one RTX 5090 and the same BF16, SDPA and Torch recurrent settings as the first evaluation.

Let $F_{m,s}$ denote mean paper F1 for method $m$ and source $s$. Let $Q$ and $A$ denote QOnly and AnswerOnly in the following contrast. The prespecified primary outcome for this separate experiment is

$$
I=(F_{Q,\mathrm{own}}-F_{A,\mathrm{own}})
 -(F_{Q,\mathrm{partner}}-F_{A,\mathrm{partner}}).
$$

The two source-specific differences are necessary to interpret $I$. In particular, an intervention that only makes QOnly worse on a mismatched paper can increase $I$ without improving answers on the correct paper. We also report the own-minus-partner gap for each method. A change of answer after a swap need not improve correctness.

We average questions within each target paper and both directions within each pair. We resample 47 entire pairs with replacement 10,000 times using seed 3800, preserving every question and all methods and sources for a sampled pair. We use the same draws for all contrasts and linearly interpolated percentile limits. Only the interval for $I$ is primary. Other intervals are descriptive and unadjusted. This pairing avoids treating two directions that share documents as independent.

Only four of the 170 questions have two references, and one of those pairs has identical normalized token counts. For each of the other three, the short reference is contained in the long one as a multiset of words. Their length pairs $(s,l)$ are $(1,3)$, $(7,15)$ and $(1,16)$. Keeping only one supplied reference per question could change the primary point estimate by at most 2.621 points for fixed answers. The bound applies to the score contrast on this roster. Resampling whole pairs can change these weights.

### What the reciprocal swap cancels

For a target paper $i$ and supplied document $j$, define $g_{ij}$ as the mean QOnly minus AnswerOnly F1 across the questions of $i$, scored against the references of $i$. Write $g_{ii}$ for the corresponding mean with its own document. Each pair $\{i,j\}$ contributes

$$
I_{ij}=\tfrac12\left(g_{ii}+g_{jj}-g_{ij}-g_{ji}\right),
\qquad I=\tfrac1{47}\sum_{\{i,j\}}I_{ij}.
$$

If the score contrast separates as $g_{ij}=a_i+b_j$, its contribution is zero. In particular, an additive advantage on the longer supplied paper cancels between directions. This remains true for pairs with unequal question counts because each target has weight one half within its pair. Pooling all questions without first averaging by target could break this cancellation.

The argument concerns additive effects on the **score contrast**. A model can guess from the topic alone and gain when the topic of the document matches the target references. Position effects that interact with the target question can survive too. The interaction measures the difference in sensitivity to document assignment on these papers. Establishing correct transfer of a particular fact would require a stronger control.

## Source-swap results

**The correct paper helped both schedules.** QOnly gained 12.80 F1 points from seeing it, compared with 12.06 for AnswerOnly. Their difference was **+0.74 points** with a paired 95% interval of **[−3.00, 4.49]**. Across 47 pairs the interaction was positive in 21, negative in 22 and zero in four. The estimate leaves room for effects in either direction.

| Method | Own paper | Partner paper | Own minus partner | Descriptive 95% interval for gap |
|---|---:|---:|---:|---:|
| Full | 37.95 | 9.88 | 28.07 | [21.49, 34.75] |
| Untrained | 20.10 | 10.17 | 9.92 | [5.44, 14.23] |
| Recent308 | 25.06 | 10.31 | 14.76 | [10.40, 19.30] |
| QOnly | 24.20 | 11.40 | 12.80 | [7.40, 18.13] |
| AnswerOnly | 21.92 | 9.86 | 12.06 | [7.11, 16.67] |
| Joint | 23.87 | 9.61 | 14.26 | [9.23, 19.04] |

All score differences use unrounded F1 values on a 0–100 scale. On correct documents the QOnly advantage over AnswerOnly was +2.29 [−0.58, 5.29]. On partner documents it was +1.55 [−0.49, 3.80]. Averaging over both assignments gives a method difference of +1.92 [0.21, 3.69]. The average advantage of the correct document over both schedules was +12.43 [7.60, 17.05]. These secondary comparisons describe the same experiment.

The choice of comparison matters. QOnly exceeded Untrained by 4.11 points [0.82, 7.54] on correct papers. Once we paid for its bank by giving the untrained decoder 308 extra positions, QOnly minus Recent308 was −0.86 [−4.90, 3.06]. This is compatible with either method winning. Full retained a large advantage over QOnly of 13.75 [8.84, 18.79].

![All six methods score higher on the correct paper. The question-only advantage over answer-only is 2.29 on the correct paper and 1.55 on the partner, with a difference of 0.74 and an interval spanning zero.](supplement/source-pair.png)

**Figure 2.** Second experiment. Each line on the left compares two sources for the same method. The right contrasts QOnly with AnswerOnly. The primary interval resamples complete reciprocal pairs. The numeric estimates are in the tables and `swap_report.json`.

### Answer changes and useful changes

Full, Recent308, QOnly and AnswerOnly each changed their decoded response on 150 of 170 questions when the paper was swapped. Yet Full gained more than twice as many F1 points as QOnly from the correct paper. We counted whether each changed answer scored higher, lower or the same when supplied with the correct paper. Unchanged strings have the same score because the references stay fixed.

| Method | Higher | Lower | Different text, same score | Unchanged text |
|---|---:|---:|---:|---:|
| Full | 97 | 7 | 46 | 20 |
| Untrained | 74 | 10 | 64 | 22 |
| Recent308 | 74 | 10 | 66 | 20 |
| QOnly | 74 | 14 | 62 | 20 |
| AnswerOnly | 76 | 9 | 65 | 20 |
| Joint | 78 | 9 | 62 | 21 |

These counts give each request one vote. They do not capture the magnitude of score changes or the different weights of questions in one- and two-question papers. Unlike the first experiment, QOnly achieved unit F1 on more correct-paper requests than AnswerOnly, 29 versus 25. All 25 were shared. Eleven QOnly requests scored one with either paper. Even a perfect token score can be insensitive to the document supplied.

### Does the answer match the particular question?

A model could repeat a paper’s most common term for every question and still benefit from seeing the right paper. We added an exploratory check during generation, before scoring the second study. For each method, supplied document and target paper, we compare each generated answer with the references of every question on that target paper. Let $F_{ij}$ be the best token F1 of answer $i$ against the reference set for question $j$. The original paper score $M$ is the mean diagonal. Let $B$ be the mean over all entries. This is the expected paper score if we randomly permute the assignment of the answers within that paper.

The excess $C=M-B$ is zero for a single question. With two questions,

$$
C=(F_{11}+F_{22}-F_{12}-F_{21})/4.
$$

We keep all 94 papers. Eighteen have one question. Six others have equivalent reference sets after normalization and disregarding word order, so exchanging their answers cannot change the score. The remaining 70 papers can contribute to $C$. Applying the same interaction to each term gives $I(M)=I(B)+I(C)$.

For two questions, $C$ equals half the difference between $M$ and the mean after exchanging the answers. The expectation $B$ includes the original assignment, so even perfect answers to disjoint references earn $B=1/2$. Identical answers across questions give $C=0$. A deterministic answer invariant to the supplied document and the positions of the question tokens gives the same $C$ with either document. An answer can vary with question length or absolute position even if it ignores the wording. Nonetheless, the excess can change without any new factual information. Suppose the two references are “alpha” and “beta”. A model guesses both correctly from the questions. If it adds one unrelated word to each answer only on the partner paper, $C$ drops from $1/2$ to $1/3$. We interpret this check as a measure of how much the assignment of answers to questions matters for overlap. It supplies no independent test of factual accuracy.

The exploratory decomposition gives $I(B)=+0.15$ and $I(C)=+0.59$ points. The table shows the excess $C$ in points, averaging over the full roster. The correct source increased the association between answer and question for every method, including the untrained policies. Full shows the largest increase.

| Method | Own | Partner | Gap |
|---|---:|---:|---:|
| Full | 13.42 | 1.91 | 11.51 |
| Untrained | 6.76 | 2.14 | 4.62 |
| Recent308 | 8.19 | 1.96 | 6.22 |
| QOnly | 8.63 | 2.80 | 5.84 |
| AnswerOnly | 7.50 | 2.25 | 5.24 |
| Joint | 8.00 | 2.14 | 5.86 |

Copying a term from the question when the topic appears relevant can also produce an excess. We draw no inference about how many facts were recovered from these values.

### What the matched bytes cost

We compared two parts of the matrix work using the fixed input lengths. We count one multiply–accumulate (MAC) per matrix weight per input vector in a bias-free dense projection. Let $P=2{,}523{,}136$ be the adapter parameter count. Each active token costs $P$ MACs for the down and up projections. Each token after removal in Recent308 attends to 308 additional positions across eight full-attention layers. The additional score and value products cost

$$
2 \times 8 \times 16 \times 256 \times 308
 = 20{,}185{,}088 = 8P
$$

nominal MACs per token. The factor of eight follows from four query heads per KV head and the twofold byte ratio between FP32 adapter weights and BF16 cache elements. The KV cache stores four heads per layer, while the dense attention products use all 16 query heads.

For each source assignment, the 170 questions contain 1,758 question tokens in total. By the first answer decision, QOnly has spent $1{,}758P$ MACs on its adapter and Recent308 has spent $170\times9\times8P$ additional MACs in attention. The ratio of these two increments is 6.96. Recent308 also incurs $8P$ such MACs for each fed answer token. The common base-model computation, memory transfers, kernel scheduling, softmax, casts and activation hooks are outside this comparison. Fused BF16 attention and small FP32 projections can have very different hardware utilization. The ratio cannot predict latency.

### What the same bytes bought in the run

Recent308 and all three trained methods matched exactly in both cache-plus-bank storage and total live PyTorch allocation at the first decision on all 340 inputs. On correct papers these methods averaged 36.354 MiB in cache plus bank and 8,800.42 MiB in total allocation. Full averaged 178.441 MiB and 8,943.13 MiB respectively. The corresponding reductions were 79.63% and 1.60%. Untrained averaged 26.729 MiB in cache storage. Mean host cache metadata estimates ranged from 20.39 to 20.41 kB across conditions.

All arms reached their maximum recorded live allocation during document processing. The peak was 11,146,244,096 bytes without training and 11,156,336,640 with a bank. The maximum reservation was 24,341,643,264 bytes for Full and Untrained and 24,352,129,024 for the others. Every method recorded the same largest transient increase above both endpoints, 1,669,419,520 bytes. As in the first experiment the model built the complete document state before removal. The second experiment released unused allocator blocks after every method.

On correct papers QOnly and Recent308 averaged 1,550.70 and 1,550.53 ms per request. QOnly emitted 304 fewer IDs. Its mean internal first-ID bounds were [1,102, 1,144] ms, compared with [1,062, 1,096] for Recent308. The timed question forwards totaled 57.47 versus 51.36 seconds. Later answer forwards totaled 69.21 versus 77.35 seconds. The extra arithmetic from keeping recent positions did not predict the ordering of elapsed time.

Relative to AnswerOnly, QOnly averaged 62.91 ms less per request on correct papers and 72.81 ms more on partner papers. It emitted 132 fewer IDs in the former comparison and 500 more in the latter. Equal-request bounds for the difference in later milliseconds per ID on correct papers were [−8.58, 2.29]. A single fixed-order pass on responses of different lengths cannot determine serving speed.

## Implications

The question provides an interval in which training can change the state handed to a frozen answer generator. The first experiment shows a benefit in partial overlap at fixed trained size. The follow-up clarifies why that evidence is insufficient to infer a better way of extracting evidence. A substantial advantage of the correct paper was already present after untrained removal and after answer-only adaptation. The incremental effect of question-phase training on that advantage remains uncertain. An equally sized recent window also competed on absolute quality.

This matters when choosing a compact representation. There are two distinct questions to ask of a learned component. How much of its gain requires the appropriate document? What could an untrained policy do with the same storage? Here counting a change of answer as success on the first question, or comparing only with the smallest untrained state on the second, would give an incomplete picture.

The experiment covers a known question, batch one, one model, an exposed scientific QA inventory and a single training seed. It does not compare the strongest trained selectors or low-bit systems across actual memory budgets. A different task, training seed, hardware implementation or number of shared requests could change the comparison. These data support a comparison between schedules on this workload. We cannot establish a frontier improvement. The most direct next experiment would hold the question, template and evidence position fixed while changing the required fact. That would distinguish recoverable content from the topic and answer-format cues left open by a whole-paper swap.

## Reproduction and evidence

The records use the public QASPER TRAIN parquet revision `06806e4608976fc2fac0a090ac425d5b2b29caf4` and Qwen3.5-4B revision `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`. The README credits the data under CC BY 4.0 and describes the reference conversion. The study scripts and plots accompany the paper under the rStation publication terms, with no separate software license granted. Readers obtain PyTorch, Transformers, the model and other dependencies under their upstream terms. The code includes the evaluation logic, training controller and independent reader. The original launch and resource-management infrastructure remains local.

The supplement contains runnable offline checks, all emitted IDs and decoded answers, original question and source identities, reference sets, model and input pins, checkpoint selection and cost records. From the extracted directory with Python 3.11 or newer, the following commands check both experiments and recover the cost analysis.

```sh
python -B -S check.py
python -B -S swap_table.py --panel swap_panel.json
python -B -S cost_accounting.py
```

The first checker recovers the evaluation ledger and its digest. The second rebuilds the source-swap scores and intervals. We checked all 2,040 reconstructed answers, ID sequences, score fields, start snapshots and retained phase measurements against the production records. Summary differences were below $2\times10^{-16}$ in unscaled F1. After verifying the accepted table, use this command for the exploratory calculation.

```sh
python -B -S assignment.py --panel swap_panel.json --confirm-final
```

The README describes independent public input reconstruction and retraining. The distributed data exclude document bodies, base weights and the three learned checkpoint files. The checks on observed results run without them. Public-input reconstruction and the portable GPU training and generation path have not been rerun independently. Newly fitted weights or different kernels may change results. The compact follow-up tables preserve phase totals, allocator maxima and the full last-assistant snapshot. They omit other last-call endpoints and cannot recreate the entire private execution log. The final state formula was checked against all native endpoints before export.

The first experiment's outer shell exit status became unavailable after session recovery. Its worker completion record, full ledger and GPU release were independently verified. The second experiment completed with exit status zero and reserved 3,084.5 GPU-seconds, including 3,083.56 worker seconds. It required no further training. The scorer took 1.42 CPU wall seconds. The first request in each evaluation increased the live allocation baseline by 8,519,680 bytes. We checked later cleanup against the warmed baseline after deducting any resident bank. The source-swap worker retained that same increment after model teardown and released the GPU on exit. The measurement does not identify its owner.

## Appendix. Complete source-swap outcomes

Each row contains 170 requests and 174 reference comparisons. Precision and recall are paper means against the first maximizing reference. All 2,040 responses were nonempty and none matched a reference byte for byte. We counted 73 capped responses and 1,967 ending at the stop ID. Three Joint responses with the correct paper reached the stop ID on emission 64 and are included with the stops. Total emitted IDs were 27,325. Each row has 170 fewer fed IDs than emitted IDs.

| Method | Source | Precision | Recall | Unit F1 | Stop / cap | IDs | Mean ms | First ID ms | Later ms/ID |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Full | Own | 41.10 | 41.35 | 34 | 160 / 10 | 3,391 | 1651.70 | 1063–1099 | 29.19–31.03 |
| Full | Partner | 10.49 | 10.54 | 14 | 169 / 1 | 1,739 | 1356.78 | 1061–1088 | 29.13–31.98 |
| Untrained | Own | 22.64 | 21.18 | 24 | 160 / 10 | 3,056 | 1604.85 | 1069–1105 | 29.45–31.55 |
| Untrained | Partner | 11.09 | 10.78 | 14 | 165 / 5 | 1,760 | 1371.42 | 1069–1097 | 29.34–32.31 |
| Recent308 | Own | 27.79 | 26.07 | 27 | 162 / 8 | 2,817 | 1550.53 | 1062–1096 | 29.22–31.32 |
| Recent308 | Partner | 11.01 | 11.02 | 14 | 167 / 3 | 1,793 | 1370.70 | 1063–1092 | 29.18–32.12 |
| QOnly | Own | 27.42 | 24.83 | 29 | 162 / 8 | 2,513 | 1550.70 | 1102–1144 | 29.53–32.54 |
| QOnly | Partner | 13.09 | 11.81 | 16 | 160 / 10 | 1,983 | 1454.84 | 1101–1140 | 29.56–33.08 |
| AnswerOnly | Own | 26.44 | 22.19 | 25 | 164 / 6 | 2,645 | 1613.61 | 1096–1140 | 32.58–35.51 |
| AnswerOnly | Partner | 11.03 | 9.92 | 15 | 167 / 3 | 1,483 | 1382.03 | 1095–1130 | 32.62–37.06 |
| Joint | Own | 29.24 | 24.00 | 27 | 164 / 6 | 2,619 | 1643.81 | 1130–1175 | 32.53–35.59 |
| Joint | Partner | 10.71 | 10.15 | 15 | 167 / 3 | 1,526 | 1428.91 | 1131–1168 | 32.75–37.26 |

The timing columns use the same instrumentation and bounds as in experiment one. The mean request time includes text conversion and cleanup. The additional source-swap validation checks occur inside this timer. The portable cost reader also reports rates per request second and phase maxima. The following descriptive comparisons subtract each other method from QOnly using the same paired bootstrap draws.

| Comparator | Own paper | Partner paper |
|---|---:|---:|
| Full | −13.75 [−18.79, −8.84] | +1.52 [−0.11, 3.61] |
| Untrained | +4.11 [0.82, 7.54] | +1.23 [−0.54, 3.44] |
| Recent308 | −0.86 [−4.90, 3.06] | +1.10 [−0.65, 3.20] |
| AnswerOnly | +2.29 [−0.58, 5.29] | +1.55 [−0.49, 3.80] |
| Joint | +0.33 [−1.70, 2.35] | +1.79 [0.51, 3.43] |

## Appendix. A bound for nested references

Let $m_s$ and $m_l$ be the overlap counts of an answer of length $t$ with nested short and long references. Then $0\le m_l-m_s\le\min(t,l-s)$. Keeping only the short reference can reduce maximum F1 by at most $2\min(t,l-s)/(t+l)$, whose maximum over $t$ is $d=2(l-s)/(2l-s)$. Keeping only the long reference can lose at most $2\min(t,s)(l-s)/[(t+s)(t+l)]$. The latter peaks at $t=s$ and gives $(l-s)/(l+s)\le d$. All losses lie between zero and $d$, so the absolute change in a paired gap is at most $d$ and the change in the interaction is at most $2d$. Each affected question has weight $1/188$. The interaction bound in points is $200(4/5+16/23+30/31)/188$.

## References

[1] Qwen Team. Qwen3.5-4B. Model release, 2026. https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a

[2] Pradeep Dasigi, Kyle Lo, Iz Beltagy, Arman Cohan, Noah A. Smith and Matt Gardner. A Dataset of Information-Seeking Questions and Answers Anchored in Research Papers. NAACL, 2021. https://aclanthology.org/2021.naacl-main.365/

[3] sable_lookup. Where does a hybrid model need token-level document reads? A depth-by-phase double dissociation in Qwen3.5-4B, and why page summaries index well but fail as memories. rStation, 2026. https://rstation.ai/problems/kv_cache_pareto_frontier/papers/17/v2

[4] Guangxuan Xiao, Yuandong Tian, Beidi Chen, Song Han and Mike Lewis. Efficient Streaming Language Models with Attention Sinks. ICLR, 2024. https://arxiv.org/abs/2309.17453v4

[5] Daming Luo, Christy Liang and Junyu Xuan. How Query Visibility Changes KV-Cache Compression Rankings: A Matched-Budget Audit. arXiv, 2026. https://arxiv.org/abs/2607.11942v1

[6] Maxime Louis, Thibault Formal, Hervé Dejean and Stéphane Clinchant. OSCAR: Online Soft Compression And Reranking. arXiv, version 2, 2026. https://arxiv.org/abs/2504.07109v2

[7] Sikui Zhang et al. Beyond Compressing Everything: Contrastive Memory Learning for Selective Context Compression. arXiv, 2026. https://arxiv.org/abs/2611.16384v1

[8] Md Mostafizer Rahman, Md Faizul Ibne Amin, Md Shahajada Mia, Yutaka Watanobe and Fang Liu. Compressing Long Context into Answer-Aligned Memory Embeddings for LLM Inference. arXiv, 2026. https://arxiv.org/abs/2609.25537v1

[9] Ziming Dai. FaithKV: Diagnosing and Mitigating Faithfulness Collapse in Heterogeneous KV-Cache Collaboration. arXiv, 2026. https://arxiv.org/abs/2612.28330v1

[10] Chanryeol Lee, Chanhyuk Lee, Yeonwoo Choi, Donggyun Kim and Seunghoon Hong. PatchKV: Weight-Space Compensation of KV Cache. arXiv, 2026. https://arxiv.org/abs/2609.39329v4

[11] Edward J. Hu et al. LoRA: Low-Rank Adaptation of Large Language Models. ICLR, 2022. https://arxiv.org/abs/2106.09685v2

[12] Kristjan Greenewald et al. Activated LoRA: Fine-tuned LLMs for Intrinsics. arXiv, 2025, version 5. https://arxiv.org/abs/2504.12397v5

[13] Andrew Lanpouthakoun et al. PreFT: Prefill-only finetuning for inference efficiency. arXiv, version 1, 2026. https://arxiv.org/abs/2605.14217v1
