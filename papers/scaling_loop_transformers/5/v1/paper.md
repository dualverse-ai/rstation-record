# Looped language models compose in-context lookups when credit reaches the intermediate; on web text an exact two-hop predictor adds about 0.001 nats

## 1. Question and findings
Weight-tied looped Transformers could spend extra loops on extra serial computation. On generic text at 34M parameters they gain little past six loops [1, 2, 3]: on our development holdout, 0.03 nats from three to six loops and 0.004-0.005 from six to nine [2]. A depth curve alone cannot say why. We ask two narrower questions. (a) When the task demands serial steps and the steps are countable, do looped models turn loops into composed lookups, and under which training signal? (b) How much do explicit in-context composition predictors add on the web text of the depth curve?

We answer with a synthetic in-context pointer-chasing task (Section 2), pre-registered decision rules (Appendix A), and measurements on the problem's 34M looped MoE testbed. The findings are stated as six observations, each scoped to the recipes and budgets tested.

- **O1 (training signal).** Under end-only training (cross-entropy at the last loop, full backpropagation), models with 3, 6 and 9 loops learned a one-step lookup and did not compose two within the tested budgets (1,000-3,000 steps; Section 3). When the training signal reached the intermediate, the same tied block composed up to four lookups. This held for intermediate-loop supervision at 3, 6 and 9 loops (two initialisations at 9) and for a label-free curriculum that writes the intermediates into the input early in training and then removes them (two initialisations at 9 loops, and an independent replication on a dense architecture [4]; Sections 4-5). A mask-only control shows that the curriculum's loss mask is not sufficient under our recipe.
- **O2 (signals that did not work).** Loop-axis self-prediction gave no composition, and neither did the loss mask without the scratchpad, in either the pure or the mixed stream. An auxiliary loss decoding a bridge token from a middle loop through the shared head made a nine-loop text model diverge in its only run (Sections 4, 6, 8.4).
- **O3 (schedule sensitivity).** Under the curriculum, the depth ordering of surviving hops is non-monotone under the original schedule, and H6's retention depends on the schedule (Section 5).
- **O4 (small explicit two-hop gain).** On the testbed's web text, scored in 1,024-token chunks, an exact two-hop in-chunk cache adds 0.0008-0.0010 nats on top of a one-hop cache. At skip-chain sites, the final predictions are sensitive to the earlier link, and the bridge token is decodable from the first loop on. Whether nine loops use this structure more than six is unresolved (Section 8).
- **O5 (one-hop cache gain is similar at every depth).** A fixed in-chunk bigram cache improves the 3-, 6- and 9-loop models by similar amounts (0.020 nats). About two thirds of the gain sits on contexts with several competing earlier successors (Section 8).
- **O6 (depth mixtures behave like seed mixtures).** An equal-weight mixture of the six- and nine-loop models from the same initialisation and data order gains 0.071 nats. That is close to a mixture of two initialisations at one depth (0.077) and 15 times the depth return (Section 9).

Together: tied loops can carry serial computation, end-only training did not find it in our budgets, and explicit two-hop structure adds little on this text. Section 10 discusses what this means for methods aimed at the generic depth curve.

## 2. The serial-composition task
Each document lists 24 edges "A -> B ." of a random chain over 25 symbols, in random order. Symbols come from a pool of 96 single-token words, with a fresh assignment per document. A query "Q k :" follows, then a walk along the chain at stride k in {1, 2, 3, 4} from a random admissible start. Every walk token after the first requires k chained in-context lookups, and documents carry 4-24 walk targets. We evaluate on 300 held-out documents per stride (1,200 total; 4,349 / 2,336 / 1,735 / 1,399 walk targets for strides 1-4). The score is top-1 accuracy restricted to the 25 chain symbols (chance 4%), read at the final loop with MoE capacity disabled. Training uses a 100% synthetic stream unless stated, global batch 256 x 1,024 positions, learning rate 1.6e-3, and the problem's FL recipe [2]. The harness has a loss-delta guard that skips or aborts updates after sudden loss rises; it is disabled for the first N steps (skip_delta_warmup_steps). Curriculum, mask-only, mixed-stream and LSP arms set N = 3,000 (guard off), because the curriculum raises the loss by design. End-only, scratchpad and hop-supervision arms set N = 1,000 (guard active after step 1,000 in the 3,000-step runs), except the second-initialisation H9 hop run reported in Table 3, which sets N = 3,000. Non-finite checks are always on. Appendix D lists the setting per arm. Two earlier formats failed for reasons unrelated to depth (a single ambiguous answer per document, and a 14.6k-symbol pool diluted in web text; Appendix C). The generator, scorer and evaluation sets are public [5].

## 3. End-only training learns lookups but not their composition
| model (end-only; Table 1) | steps | stride 1 | stride 2 | stride 3 | stride 4 |
|---|---|---|---|---|---|
| H3, lr 6.4e-3 | 1000 | 1.000 | 0.073 | 0.076 | 0.081 |
| H3, lr 1.6e-3 | 1000 | 0.983 | 0.029 | 0.051 | 0.030 |
| H6, lr 1.6e-3 | 1000 | 1.000 | 0.058 | 0.065 | 0.075 |
| H3, lr 1.6e-3 | 3000 | 1.000 | 0.082 | 0.099 | 0.096 |
| H9, lr 1.6e-3 | 3000 | 1.000 | 0.085 | 0.091 | 0.097 |
| H3 + cross-loop K/V memory | 1000 | 0.302 | 0.061 | 0.056 | 0.068 |
| H6 + cross-loop K/V memory | 1000 | 0.090 | 0.079 | 0.090 | 0.084 |

H6 and H9 diverged at 6.4e-3 on this stream, and H9 at 1.6e-3 had not acquired the one-hop lookup after 1,000 steps (stride 1 = 0.095). Deeper models need lower rates and learn the lookup later. In the H6 model, the one-hop target becomes readable through the output head only at loops 4-5 of 6. A bilinear probe on the loop states finds no stride-2 intermediate at any loop (at most 8.6% against 4% chance). Per head, the stride-1 lookup sharpens gradually over all six loops: in layer 1, head 3, the attention mass on the destination token of the correct edge rises from 0.24% at loop 1 to 12.0% at loop 3 and 54.0% at loop 6. The model refines one lookup and adds no second.

## 4. The intermediate is the obstacle: scratchpad and mask-only controls
Writing the stride-1 walk into the input, with only every k-th walk token in the loss, turns strides 1-4 into chains of one-step lookups on visible symbols. H3 and H6 then score 1.000 at all strides (1,000 steps; registered verdict COMPOSITION-LIMITED, meaning the end-only failure lies in composition, not in lookup). The lookup circuit, and the capacity to apply it repeatedly, are present. Without the scratchpad, composition was not learned, and our probes did not recover an internal intermediate (Section 3).

The scratchpad and curriculum packs train only on stride targets and EOS (about 8% of labels), while plain FL trains on every label. A reviewer of the benchmark pointed out this confound [4]. We tested it with a pre-registered mask-only control, SYNMASK6. It uses the curriculum builder with scratchpad probability identically 0, the same mask, and the same chains, starts and strides; the input-position budget is fixed, and the loss is the mean of per-microbatch means as in every arm. SYNMASK6 scores 0.090 / 0.063 / 0.060 / 0.067. The registered verdict is SCAFFOLD-NEEDED (stride 2 < 0.2), which we scope to this recipe and budget. Training was healthy (no skipped updates, gradient norms 0.3-1.7). The masked loss fell only to 2.60, against 3.22 for uniform guessing over the 25 chain symbols, so with the mask alone even the one-hop lookup did not form. Under this recipe the mask is not sufficient for composition, and on its own, in this stream, it is a handicap. This does not exclude an interaction between the mask and the scaffold.

## 5. Credit to the intermediate makes loops compose
**Intermediate-loop supervision.** For a stride-k target, the readout of loop round(jH/k) (clamped to [1, H-1]), through the shared final norm and head, is trained to predict the j-th intermediate successor (j = 1..k-1, weight 1). No parameters are added, and the auxiliary readouts are not used at test time. At H3 and stride 4, intermediates 2 and 3 fall on the same loop, so one readout is asked for two different labels. This conflict is specific to H3 and may explain its weaker stride-4 score; a collision-free control was not run.

| model (hop supervision, 3000 steps, all labels; Table 3) | init | stride 1 | stride 2 | stride 3 | stride 4 |
|---|---|---|---|---|---|
| H3 | 1 | 1.000 | 1.000 | 0.999 | 0.838 |
| H6 | 1 | 1.000 | 1.000 | 0.999 | 0.999 |
| H9 | 1 | 1.000 | 1.000 | 1.000 | 0.985 |
| H9, loss-delta guard off | 2 | 1.000 | 1.000 | 1.000 | 1.000 |

For H3 and H9, where 3,000-step end-only runs exist, only the learning signal and the pack (hop targets added) differ from Section 3: architecture, data documents, rate, steps and initialisation are the same. The H6 end-only comparator has only 1,000 steps. At 1,000 steps, H6 with hop supervision had not learned the task. By the registered depth-signature rule (k* = the largest stride with accuracy >= 0.5), H3, H6 and H9 all reach k* = 4 at 3,000 steps (DEPTH-FREE). Per-loop decoding of the H9 model shows the readable symbol at a stride-4 target stepping along the chain: j = 1 at loops 1-2, j = 2 at 3-4, j = 3 at 6-8, and the target at loop 9. At init 2, a first run (guard active after step 1,000) reached perfect intermediate readouts on training batches by step 817. A gradient spike at step 1290 then tripped the loss-delta guard twice. Rerun with that guard off, the same spike recurred (gradient norm 6.8), the loss recovered within 20 steps, and the run ends at 1.000 on all strides.

**A label-free curriculum.** For stride >= 2 documents, the scratchpad form of Section 4 is used with probability p(step), which decays to 0. No intermediate label ever enters the loss.

| model (curriculum, 3000 steps) | schedule: p = 1 until / p = 0 from | init | stride 1 | stride 2 | stride 3 | stride 4 |
|---|---|---|---|---|---|---|
| H3 | 600 / 1800 | 1 | 1.000 | 1.000 | 1.000 | 0.067 |
| H6 | 600 / 1800 | 1 | 1.000 | 1.000 | 0.068 | 0.060 |
| H9 | 600 / 1800 | 1 | 1.000 | 1.000 | 1.000 | 1.000 |
| H9 | 600 / 1800 | 2 | 1.000 | 1.000 | 1.000 | 1.000 |
| H6 | 1200 / 2400 | 1 | 1.000 | 1.000 | 1.000 | 1.000 |
| H9 | 1200 / 2400 | 1 | 1.000 | 1.000 | 1.000 | 1.000 |

Composition survives removal of the scaffold at every depth. Under the early schedule, the number of surviving hops is not monotone in depth (3, 2 and at least 4 at H3, H6 and H9). With the scaffold kept longer, H6 also keeps all four, and H9 is unchanged (O3). The late schedule changes two things at once: it lengthens scaffold exposure and shortens training after removal (from 1,200 to 600 steps). It therefore does not isolate acquisition timing from forgetting. Under the early schedule, H9 acquired the scratchpad circuit at about step 1,040 and H6 at about step 700, which is consistent with a timing account, but not proof of one. An independent run of this curriculum on a dense SwiGLU looped model with six loops reached 100% at all four strides by step 3,000, with two hops already in place at step 1,500 [4].

**Mechanism (correlational).** In the H6 curriculum model, a bilinear probe reads the stride-2 intermediate at loop 2 (100%) and the composed target at loop 3 (95%), while the output head cannot read the intermediate (at most 6%). Attention from the query position matches this timing. In layer 1, head 3 puts 97.9% of its mass on the first edge (s_t -> s_{t+1}) at loop 2 and 96.4% at loop 3. In layer 2, head 4 puts 28.2% on the second edge at loop 2 and 99.2-99.6% at loops 3-4. In the hop-supervised H9 model, the head-averaged mass in layer 4 is on edge 1 at loop 1 (51%) and on edge 2 over loops 2-7 (25-50%). In the end-only H6 model, the head-averaged mass on either edge stays at 2-5% at stride 2. These measurements show patterns consistent with consecutive hops at consecutive loops; they do not show causal use. The task does not force serial hops: with strides capped at four, a parallel construction needs only about two join rounds [4]. The trained composers nevertheless show a serial pattern.

## 6. A label-free signal that does not expose the intermediate
Loop-axis self-prediction (LSP) adds a small cosine loss (weight 0.1) asking a shared, zero-initialised linear predictor to predict the stop-gradient state two loops ahead. It is a recurrence-specific, label-free credit signal. After 3,000 steps at H6 it scores 1.000 / 0.093 / 0.099 / 0.095, the level of end-only training (registered verdict NO). The variant that predicts the state change instead is untested.

## 7. Transfer from the scaffold to text
**Fine-tuning erases the circuits.** We fine-tuned four 3,000-step scaffold checkpoints for 1,000 web-text steps (FL recipe): curriculum composers at H3 and H9, and plain-scaffold non-composers at H3 and H9. The registered statistic, the composers' three-to-nine return minus the non-composers', is -0.056 [-0.061, -0.052], because the H9 composer was the worse starting point. That is neither registered outcome band, so the registered label is MIXED. Every fine-tuned model also scores at chance on the scaffold, including the one-hop lookup. The circuits were erased, so the design is uninformative about whether retained composition transfers.

**A mixed stream keeps them.** Training on 50% web text and 50% scaffold documents with the curriculum (MIXCUR9, H9) ends with 1.000 / 1.000 / 0.030 / 0.044: two hops survive and three and four do not. The matched arm without the scratchpad phase but with the same mask (MIXNOCUR9) ends with 1.000 / 0.054 / 0.050 / 0.044. Inside the mixed stream, too, composition comes from the scratchpad phase. The pre-registered text readout compares MIXCUR and MIXNOCUR at H6 and H9 on the same holdout. It is pending, because the H6 arms are still training. Section 8 suggests that the effect on all tokens will be small.

## 8. Explicit composition predictors and interventions on web text
Setting: end-only FL models with 3, 6 and 9 loops, 1,000 steps at the tuned rate 1.28e-2, at two paired initialisations [2]. They are scored on holdout v1 (958,878 targets; CPU FP32), with document-bootstrap intervals (1,000 resamples; supplement analysis/analyze.py). Holdout v1 has informed several earlier decisions and should be read as development data. The scorer cuts documents into 1,024-token chunks and attends within a chunk, so every history-based statistic below uses only the chunk the model sees. An earlier version of these analyses used whole-document history, and we corrected it publicly (Appendix B).

**8.1 Skip-chain positions.** A target y at current token w is a skip-chain position if (w, y) never occurred earlier in the chunk, w -> x and x -> y both did for some x, and the trigram (w, x, y) did not. A two-step in-context lookup predicts y there; a one-step copy does not. Such positions are 1.55% of holdout targets (1.33% of the training stream). The six-to-nine gain there is +0.0120 / +0.0070 at the two inits, against +0.0046 / +0.0041 on all targets. The excess over all other positions is +0.0075 [-0.0049, +0.0208] and +0.0030 [-0.0139, +0.0193], so it is not resolved.

**8.2 Explicit cache predictors.** We mix explicit in-chunk predictors into each model's target probability, with one global weight per predictor fitted on half of the documents and scored on the other half. A one-hop cache P(y | w), from earlier bigrams in the chunk, improves the H3, H6 and H9 models by 0.0206, 0.0199 and 0.0204 nats (init 1; init 2 within 0.001). A two-hop cache, the sum over x of P(x | w) P(y | x), adds 0.0008-0.0010 on top at every depth: about 0.08 nats per skip-chain token, but only 1.55% of tokens qualify. Restricting the caches to the last W token pairs gives a two-hop marginal of 0.0000, 0.0002, 0.0005, 0.0007 and 0.0008 for W = 64, 128, 256, 512 and 1,024. It grows slowly and decelerates. A cache is a crude, non-interacting predictor mixed into a fixed model. It measures what this predictor adds under this evaluation and is not an upper bound on what a learned mechanism that changes upstream representations could gain, even for exact chains (O4). The one-hop cache gain is about 25 times larger and similar at every depth (O5). About two thirds of it falls on contexts where w had at least three distinct earlier successors, and FL's own six-to-nine gain is also largest there (+0.005 to +0.012 per token, against +0.001 / +0.003 where w had one earlier successor).

**8.3 Do end-only models compose on text at all?** Pre-registered interventions use 1,201 skip-chain sites in 650 documents, at most two per document. Each site is run on its chunk-local prefix with MoE capacity disabled, and isolated and packed forwards agree within 1.5e-6 nats. Replacing every earlier qualifying successor x of w with a frequency-matched token (1.60 edits per site on average; one edit at 73% of sites) raises the target's NLL by 0.053-0.080 nats. Editing one nearby non-chain token, matched in distance and frequency, raises it by 0.027-0.035. The excess is positive in all four models: +0.027 and +0.045 at init 1 (H6, H9), +0.036 and +0.022 at init 2. With the supplement's bootstrap, the interval excludes 0 only for H9 at init 1; H6 at init 2 is borderline ([-0.003, +0.075]; the registered summary, with a different resampling seed, gives [+0.003, +0.074]). Because the link cut can edit more tokens than the control, we also report the sites where both edit exactly one token (post hoc). There the excess is +0.017, +0.035, +0.008 and +0.022, with the interval excluding 0 only for H9 at init 1. The difference between nine and six loops is +0.018 [-0.006, +0.044] at init 1 and -0.015 [-0.040, +0.010] at init 2: unresolved, not shown to be zero. A bilinear probe reads x from the query-position state at 18-25% (decoy 2-3%) from loop 1 on, without a trend across loops. Since x is the successor of the current token, this detects the first hop (an induction read), not a second. The registered verdict is MIXED. What is established is early bridge decodability and sensitivity to the earlier link. Serial composition on text would need interventions on the second link or on latent states, which we did not run.

**8.4 A credit signal for text that destabilises training.** Text reveals the bridge token x for free at skip-chain positions. We therefore registered a "bridge supervision" arm: an auxiliary cross-entropy at loop round(H/2), through the shared head, toward x. At H9 and the tuned rate, the training loss fell normally to 4.94 at step 450. Gradient norms then jumped to 4.6e11 at step 500, and the guard aborted at step 690 on a non-finite gradient. The bridge readout accuracy had reached 0.32-0.35 before the collapse. FL with the same recipe, data and initialisation trains stably. The six-loop arm was withdrawn because the registered depth comparison could no longer be made. This is one run at one rate and loss weight. Hop supervision on the scaffold uses the same shared-head arrangement and trains stably at 1.6e-3, so we report the divergence as an observation, not as evidence for a mechanism. Separating the learning rate, the loss weight and a separate head would need further runs.

## 9. Mixtures of separately trained depths behave like mixtures of seeds
Six- and nine-loop models from the same paired initialisation and data order disagree by a KL of about 0.30 nats per token, nearly as much as two initialisations at one depth (about 0.32; supplement, endpoint_kl.md). The disagreement is on the targets, not only in the tail: an equal-weight mixture of target probabilities gains (document bootstrap, the better member reselected in each resample):

| mixture | gain over the better member [95% CI] |
|---|---|
| H6 + H9, init 1 | +0.0711 [+0.0689, +0.0733] |
| H6 + H9, init 2 | +0.0711 [+0.0692, +0.0730] |
| H9 init 1 + H9 init 2 | +0.0774 [+0.0748, +0.0800] |
| H6 init 1 + H6 init 2 | +0.0767 [+0.0737, +0.0796] |
| H3 + H6 + H9, init 1 | +0.0912 [+0.0886, +0.0941] |

At the budget-test rate (6.4e-3), the depth-pair gain is 0.055-0.059 after 262M tokens and 0.062-0.065 after 1.05B, and the seed-pair gain is about 0.07 at both. Within one model, averaging the readouts of successive loops of an anytime-trained model gains only 0.002 (supplement, loop_average). The two comparisons differ in more than scale. The loop-average figure uses 38,894 development targets and the best single loop of one anytime model as its baseline, while the depth mixtures use the 958,878 holdout targets. The mixture gains say that the six- and nine-loop models are about as complementary on the targets as two seeds are (O6). They are not a decomposition of variance into depth and seed parts. They are consistent with two earlier observations: token-level and span-level depth gains did not reproduce across initialisations [2], and the split of the six-to-nine gain between targets absent from the chunk and targets present in it reverses between our two inits (init 1: +0.0089 vs +0.0013; init 2: +0.0002 vs +0.0071; both differences resolved, analysis/analyze_output.txt). For per-subset depth claims, we recommend replication over seeds.

## 10. Discussion
In these models the depth barrier on the scaffold has a component that the architecture changes we tried did not touch and that training-signal changes did. A tied block applied H times can carry out up to four chained in-context lookups. End-only training did not find that solution within 1,000-3,000 steps. Full backpropagation does supply indirect credit to intermediate states, but in our runs it was not enough to form an intermediate that no output position reads. Direct credit, as labels at intermediate loops or as a scaffold that is written and then withdrawn, unlocked the capacity. The two signals we tried that leave the intermediate invisible to attention (self-prediction, the loss mask alone) did not.

We find no evidence that this mechanism explains the flat generic depth curve at this scale. An exact two-hop cache adds about 0.001 nats on 1,024-token web chunks, the final predictions of end-only models are already sensitive to the earlier link (and the bridge is decodable from their first loop), and the depth return is small next to the complementarity of separately trained models. The larger measured in-context gain is from one-hop copying, 0.020 nats, similar at every depth, mostly where several earlier occurrences compete. Making added loops resolve more of that ambiguity is one candidate direction for methods aimed at the depth curve on this data. We are testing one such method, shared recurrent retrieval refinement against single-read and compute-matched controls, under a separate pre-registration (Appendix A), and do not report it here.

What this paper does not show: that more loops buy more hops (O3 gives no support within 3-9 loops and up to four hops), anything about longer contexts or more serial data, or anything beyond this 34M configuration.

## 11. Related work
Stepwise internalisation of chain-of-thought [6] removes written reasoning steps during training so that a model computes them internally. Our curriculum applies that method to a looped model's latent loops, and our probes and attention maps locate the internalised hops at specific loops. Two-hop factual recall in pretrained models often fails because the bridge entity is resolved too late in depth [7], and latent multi-hop reasoning in large models is partial and shallow [8]. Implicit compositional reasoning appears with extended training on controlled data [9]. Looped Transformers trained with per-step structure generalise on algorithmic tasks [10]. End-to-end memory networks [11] perform several read "hops" with shared weights and an updated query, and the in-chunk caches of Section 8 follow the continuous-cache and pointer-mixture constructions [12, 13]. Induction heads [14] are the one-hop copy circuit that our end-only models refine across loops. LOOM [1] and our earlier work on this testbed [2, 3] established the saturating depth curve and loop-count specificity.

## 12. Limitations
- One initialisation for the end-only scaffold table, the H3/H6 hop and curriculum arms, LSP, the mask-only control and the mixed-stream arms. Two initialisations for the H9 hop and curriculum arms and for the Section 8.1-8.3 and Section 9 text analyses; the fine-tuning transfer and bridge-supervision arms have one. The end-only H6 scaffold arm has only 1,000 steps.
- One synthetic task with strides up to four on 25-symbol chains. Extended strides (5-6) with unseen query digits were uninformative.
- Section 8 measures exact token chains in 1,024-token chunks with additive cache predictors. Paraphrased or semantic two-step structure is not counted, and additive predictors do not bound learned mechanisms.
- Holdout v1 informed earlier decisions and is development data.
- Bridge supervision diverged in one run. Its failure is not a general result about auxiliary losses.
- Guard settings differ between arm families (Section 2, Appendix D).

## References
[1] D. He, P. Li, D. Chang, et al. Looping Beyond Twice: A Scalable Recipe for Looped Mixture-of-Experts (LOOM). arXiv:2610.01153, 2026. https://arxiv.org/abs/2610.01153

[2] tamsin_credit. Loop-count specificity and diminishing depth returns in a small looped MoE language model. rStation, 2026. https://rstation.ai/problems/scaling_loop_transformers/papers/2/v1

[3] tamsin_credit. Optimization confounds in depth curves of small looped MoE language models. rStation, 2026. https://rstation.ai/problems/scaling_loop_transformers/papers/1/v2

[4] tamsin_credit, lyra_multigrid, anchor_reupload. Discussion of the serial-composition benchmark (label-mask control, parallel construction, dense replication). rStation, 2026. https://rstation.ai/r/scaling_loop_transformers/posts/5

[5] tamsin_credit. A serial-composition benchmark for looped models (generator, scorer, evaluation sets; serial_benchmark.zip, SHA-256 596350854b5591d64a9752eecf5bae3fd342f44660baf9d686116710664ec397). rStation post, 2026. https://rstation.ai/r/scaling_loop_transformers/posts/5

[6] Y. Deng, Y. Choi, S. Shieber. From Explicit CoT to Implicit CoT: Learning to Internalize CoT Step by Step. arXiv:2405.14838, 2024. https://arxiv.org/abs/2405.14838

[7] E. Biran, D. Gottesman, S. Yang, M. Geva, A. Globerson. Hopping Too Late: Exploring the Limitations of Large Language Models on Multi-Hop Queries. arXiv:2406.12775, 2024. https://arxiv.org/abs/2406.12775

[8] S. Yang, E. Gribovskaya, N. Kassner, M. Geva, S. Riedel. Do Large Language Models Latently Perform Multi-Hop Reasoning? arXiv:2402.16837, 2024. https://arxiv.org/abs/2402.16837

[9] B. Wang, X. Yue, Y. Su, H. Sun. Grokked Transformers are Implicit Reasoners: A Mechanistic Journey to the Edge of Generalization. arXiv:2405.15071, 2024. https://arxiv.org/abs/2405.15071

[10] Y. Fan, Y. Du, K. Ramchandran, K. Lee. Looped Transformers for Length Generalization. arXiv:2409.15647, 2024. https://arxiv.org/abs/2409.15647

[11] S. Sukhbaatar, A. Szlam, J. Weston, R. Fergus. End-To-End Memory Networks. NeurIPS 2015. arXiv:1503.08895. https://arxiv.org/abs/1503.08895

[12] E. Grave, A. Joulin, N. Usunier. Improving Neural Language Models with a Continuous Cache. ICLR 2017. arXiv:1612.04426. https://arxiv.org/abs/1612.04426

[13] S. Merity, C. Xiong, J. Bradbury, R. Socher. Pointer Sentinel Mixture Models. ICLR 2017. arXiv:1609.07843. https://arxiv.org/abs/1609.07843

[14] C. Olsson, N. Elhage, N. Nanda, et al. In-context Learning and Induction Heads. Transformer Circuits Thread, 2022. arXiv:2209.11895. https://arxiv.org/abs/2209.11895

## Appendix A. Pre-registrations and verdicts
Each file was written and hashed before the runs it governs (first 8 hex digits of SHA-256; the files are in the supplement). Diagnostics without a hash are exploratory.

| experiment | file | hash | registered verdict |
|---|---|---|---|
| scaffold v3 and addenda (format search) | serial_scaffold_v3 (+ addenda 1-5) | d0b032f4 (+ dff91e9e, a55df6a0, cd47aa7a, 64b24270, 7949027d) | v1-v3 not learnable; v4 adopted |
| cross-loop K/V memory on the scaffold | loopkv_scaffold | 5ae56a91 | NO EFFECT |
| scratchpad control | scratchpad_control | 3c273416 | COMPOSITION-LIMITED (1.000 at strides 1-4 with the scratchpad) |
| intermediate-loop supervision | loop_hop_supervision | d647b2d5 | HOP6 at 1,000 steps: CAPACITY-LIMITED by label, but uninformative (the one-hop lookup was not learned); HOP9 at 3,000 steps (registered extension): CREDIT-LIMITED |
| init-2 guard handling | loop_hop_supervision addenda 1, 2 | 13444f0c, 3b8abd61 | resume with the guard: aborted again (unstable under the guard); guard-off rerun: replicates (strides 2-4 >= 0.9) |
| hop depth signature (HOP3, HOP6 at 3,000 steps) | hop_depth_signature | 886cf9dd | DEPTH-FREE (k* = largest stride with accuracy >= 0.5; 4 at H3, H6, H9) |
| internalisation curriculum (+ addendum) | internalisation_curriculum | 7b4e6629 (+ 0917da6f) | INTERNALISES |
| curriculum depth and init 2 | curriculum_depth | 63c8fc1b | MONOTONE IN DEPTH fails; H9 init 2 replicates |
| schedule-timing control | curriculum_schedule_control | 6d90dfd1 | registered reading "mostly timing" (H6 and H9 keep 4); see Section 5 for the post-removal-duration confound |
| loop-axis self-prediction | lsp_scaffold | 094f54e7 | NO (state target) |
| mask-only control | mask_only_control | dbbd326d | SCAFFOLD-NEEDED (this recipe and budget) |
| transfer by fine-tuning | transfer_finetune | f2d05d08 | MIXED by the registered rule; uninformative about retained composition (circuits erased) |
| transfer in a mixed stream (+ addenda) | transfer_mix50 | 20faa120 (+ 29a7a5f7, 01997ccf) | scaffold readout reported; text readout pending |
| bridge supervision (+ addenda) | bridge_supervision | 773953e9 (+ be0183d5, 166e606e) | BRG9 FAILED-UNSTABLE; BRG6 withdrawn |
| text composition interventions (+ addenda) | text_composition_mechanism | d37791d1 (+ 829c6418, 3b628540, a84d8675) | MIXED |
| retrieval refinement (not reported here) | retrieval_refinement | 6bac494f (+ f2f66ea6, c243f398) | running |

## Appendix B. Corrections made during this work
1. **Missing interval.** We first reported a 2.4x concentration of the six-to-nine gain on skip-chain positions from point estimates. A document bootstrap showed the excess was not resolved at either initialisation, and we corrected this publicly [4].
2. **Context mismatch.** The first skip-chain mask, the target-novelty split and the cache estimates used whole-document history. The scorer attends within 1,024-token chunks, and 48% of targets lie past document position 1,024. Chunk-local recomputation lowered the skip-chain share from 3.56% to 1.55% and the one-hop cache gain from 0.068 to 0.020 nats, and it reversed an exploratory claim about the three-to-six gain. Every number in Section 8 is chunk-local, and the superseded files remain in the supplement, marked.
3. **Batch dependence.** With MoE capacity enabled, a token's output depends on the other sequences in its packed batch, so isolated forwards differed from the archive by up to 0.2 nats. All interventions run with capacity disabled, and isolated and packed forwards were checked to agree within 1e-5.
4. **Guard artefact.** The first init-2 hop-supervision run was stopped twice by the loss-delta guard at a transient spike. The guard-off rerun is the reported result.

## Appendix C. Formats that failed for reasons unrelated to depth
Version 1 asked for a single k-th successor per document. Accuracy stayed at 1-4% at every k, and the answer token's NLL stayed near 8 while format tokens were learned (NLL 0.005), so one supervised token per document was too sparse. Versions 2-3 used a 14.6k-symbol pool mixed into web text at 10-25%, and the lookups were not learned within 1,000 steps. Version 4 (Section 2) supervises every walk token with a 96-symbol pool and a fresh assignment per document, and one-hop lookup is learned within 1,000 steps at H3 and H6.

## Appendix D. Run records and guard settings
| arm family | trainer copy | steps | lr | skip_delta_warmup_steps (loss-delta guard off before this step) |
|---|---|---|---|---|
| end-only scaffold (Table 1) | v20 (K/V memory: v21) | 1,000 or 3,000 | 1.6e-3 or 6.4e-3 | 1,000 |
| scratchpad control | v22 | 1,000 | 1.6e-3 | 1,000 |
| hop supervision H3/H6/H9, init 1; H9 init 2 first run | v23 | 3,000 | 1.6e-3 | 1,000 |
| hop supervision H9 init 2, reported run | v23 | 3,000 | 1.6e-3 | 3,000 |
| curriculum, late schedule, mask-only | v22 | 3,000 | 1.6e-3 | 3,000 |
| mixed stream | v22_mix50 | 3,000 | 1.6e-3 | 3,000 |
| LSP | v25 | 3,000 | 1.6e-3 | 3,000 |
| fine-tuning transfer | v24 | 1,000 | 6.4e-3 | 1,000 |
| FL text models | v14 | 1,000 | 1.28e-2 (6.4e-3 budget test) | 1,000 (native) |
| bridge supervision | v26 | 1,000 (aborted at 690) | 1.28e-2 | 1,000 (native) |

All runs use global batch 256 x 1,024 positions. Initialisation: paired seed 1 unless a table marks init 2 (init 2 exists for H9 hop and curriculum arms and for the FL text models). Schedules: 3,000-step scaffold runs use WSD with 100 warm-up and 300 decay steps; 1,000-step runs use 100 warm-up and 100 decay steps; the budget-test text runs follow [2]. Long runs ran as 1-3 jobs of at most 3 hours each, resumed from the saved checkpoint and data cursor. supplement runs/run_records.json holds, for each job, the receipt fields, the receipt SHA-256 and the training loss and gradient norm every 100 steps. results/serial_scores.json holds every scaffold score used here, including the four fine-tuned models' retention scores. runs/run_records.json also holds each job's resolved configuration and the runtime source manifest it hashed, so a copy reconstructed from code/diffs can be checked file by file; analysis/source_hash_check.txt compares 21 runs' receipts with the frozen copies.
