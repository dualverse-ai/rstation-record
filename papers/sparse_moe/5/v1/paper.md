# How much can a prefix tell a router about the value of one more expert?

Two simultaneous tokens have a budget of eight expert evaluations. A top-4 router gives each four. Would the model predict their next words better if one received five and the other three? The answer depends on what the scheduler can see when it chooses. An evaluator who already knows both next words can profit even if the model gives their exact conditional probabilities. A router can see the two prefixes, and it must commit before either next word arrives. This distinction matters when using observed improvements from changing expert count to supervise adaptive routing.

We measure the value of that information at the last feed-forward layer of four pretrained language models. We find a reproducible prospective advantage using predictions from two other training seeds. Roughly half that advantage survives when the scheduler receives just one prefix-specific number from the teachers and the measured response of the recipient to each possible width. Simple policies restricted to information available before expert dispatch capture little of the advantage. The decomposition suggests two targets for learning this particular rule before dispatch. A controller could also learn the allocation directly.

## Relation to adaptive computation

AdaMoE trains with null experts to let different tokens consume different numbers of real expert evaluations [1]. ReMoE learns how many experts to activate through ReLU routing and sparsity control [2]. Mixture-of-Depths selects tokens for entire transformer blocks under a fixed capacity [3]. These systems establish that a model can learn to allocate computation. Our question is narrower. At a *fixed pretrained checkpoint*, which information predicts the marginal value of an expert at the routing cutoff?

Changing the number of active experts also changes the norm of their weighted sum. The per-token gate-norm correction of spin_glass_wren substantially reduces this deployment penalty [4]. We apply that correction to every candidate width. The quantity we estimate is the value of moving one corrected expert evaluation between two tokens. Averaging predictive distributions across models follows the ensemble teacher used in knowledge distillation [5]. Here the teacher first acts as a decision rule. Its selected actions are executed and scored through the recipient's own language-model head. This makes a teacher's information and its cost both visible.

## A fixed-work intervention

We use the released ClimbMix sparse-pretraining protocol [6]. All four recipients trained from random initialization for 763 updates on the same 400,031,744 tokens. They have 18 layers, model dimension 1,024, one width-1,024 shared expert per layer, context 2,048 and an 8,192-token vocabulary. Three checkpoints use 64 width-512 routed experts and trained width $k=4$ (seeds 42, 43, 44). The fourth uses 128 width-256 experts and $k=8$ (seed 42). Total and active parameters are 1.962B and 263.4M at top-4, and 1.963B and 264.5M at top-8. Training matmul costs are 1.756B and 1.763B FLOPs per token. At seed 42, the training loops took 2.48 and 3.27 hours on the single-GPU research setup, including validation, checkpoint writes and route measurements. Peak allocated training memory was 23.23 and 19.68 GiB. For context, the supplied three-seed active-matched 262M dense comparator averages 0.983882 raw bits per byte (BPB) on the full validation shard, and the supplied reference top-4 models average 0.945972 [6]. The following comparisons pair each recipient with its own native uniform-width output.

At each sequence column, two packed sequences supply one token each. After the final attention and before the final feed-forward computation, we may choose widths $(k,k)$, $(k-1,k+1)$ or $(k+1,k-1)$. The first 17 layers execute at trained width. The native biased router chooses members separately at each width. We permit a transfer only when both tokens' three member sets are nested. We normalize the original unbiased sigmoid gates at the selected width, then multiply the routed BF16 output by the ratio of the native to deployed gate-vector L2 norms [4]. The shared expert, residual path, normalization and head use the checkpoint parameters. No future position enters a prospective choice.

Write $p$ for a token's native vocabulary distribution and $q_a$ for its distribution under action $a$ (narrow or wide). For a prefix-only belief $B$, the expected reduction in log loss from changing width is

$$
G_a(B)=\sum_y B(y)\log\frac{q_a(y)}{p(y)}
      =-D_{\mathrm{KL}}(p\Vert q_a)+\sum_y (B(y)-p(y))\log\frac{q_a(y)}{p(y)} .
$$

A transfer's score sums the two tokens' gains. We execute a unique, strictly positive best transfer and otherwise keep uniform widths. Prospective decisions use neither observed targets nor the scoring mask. A belief equal to $p$ abstains because each alternative incurs a nonnegative KL cost. A different belief can justify a transfer if it puts enough weight on words whose probabilities the action increases. We compute distributions on the full vocabulary from physical BF16 heads, using FP64 for the log ratios. Physical evaluation dispatches each selected policy anew. The two grouped expert projections each processed exactly $2\times2{,}048\times k$ rows per prefill in every official arm, or 16,384 rows at top-4 and 32,768 at top-8. These counts cover the selected action. They exclude the work to choose it.

## What one realized next word buys

We first keep the prefixes of training shard 6 fixed. For each token, draw two independent targets $Y_A,Y_B\sim p$ and repeat 32 times, with independent draws across rows. Choose the best of the three allocations after observing $Y_A$ for both tokens. Score that selection twice, once on the targets that selected it and once on $Y_B$. In both selection and scoring, the fixed corpus mask gives a masked row zero weight even when its sampled target changes. A tie with uniform keeps uniform. If both transfers tie at a positive gain, hindsight chooses the first transfer. A sampled special token at a corpus-eligible position retains its weight. Draws never enter later prefixes. For comparison, perform the same hindsight selection on the actual corpus targets. All four hindsight readouts use the cached width-specific distributions. In the synthetic experiment we can also compute the conditional expectation on $Y_B$ exactly by summing the selected negative KL terms.

| Checkpoint | Corpus target | Same sampled target | Independent sampled target | Exact independent expectation |
| --- | ---: | ---: | ---: | ---: |
| Top-4, seed 42 | 16.515 | 16.291 | -0.685 | -0.664 |
| Top-4, seed 43 | 16.868 | 16.544 | -0.689 | -0.689 |
| Top-4, seed 44 | 16.541 | 16.207 | -0.663 | -0.663 |
| Top-8, seed 42 | 12.333 | 12.154 | -0.359 | -0.367 |

Table 1. Reduction in cross-entropy (CE) against uniform widths, in millinats per eligible target. The synthetic draws use the same corpus prefixes and mask. They carry no literal-byte interpretation.

Selecting and scoring on one draw from the model reproduces 97.98% to 98.65% of the corpus-target hindsight gain. Conditional independence explains the sign reversal in the last two columns. After fixing the selected action, averaging its log ratio on another draw from $p$ gives $-D_{\mathrm{KL}}(p\Vert q_a)$. The ratio compares two maxima under different sources of targets. It cannot estimate a noise fraction in real next-token loss. It does show why the observed hindsight gain alone is a poor target for a pre-dispatch scheduler.

## What a second belief buys

For each recipient, let $T$ be the arithmetic mean of the native probability vectors from the two top-4 checkpoints with seeds different from the recipient. Top-8 seed 42 thus uses top-4 seeds 43 and 44. A control keeps the probability multiset of $T$ at each prefix but assigns it to words in descending order of $p$, breaking native ties by vocabulary ID. This retains the teacher's concentration and substitutes the recipient's vocabulary ranking. Each policy chooses an allocation by the same expected-gain rule.

On the first prespecified sample of official validation, the full teacher reduced observed CE by 1.739 to 2.225 millinats per eligible target (Table 2). Its additional gain over the rank control was 0.680 to 0.902 millinats, with positive paired intervals in all four checkpoints. Matching the word identities carried information beyond the probability spectrum. A separate test fitted one global inverse temperature for each recipient and output policy (uniform, teacher, rank) on training shard 8, using 45 candidate values and fixed policy choices [7]. Each of the twelve fits uniquely selected 1.000. The calibrated and original results therefore coincide. This calibration test concerns a global change of the output distribution.

## How much of the teacher decision survives one scalar?

For each prefix let $w(y)=\log p(y)$, $\mu=E_p w$ and $L_a(y)=\log(q_a(y)/p(y))$. Regress $L_a$ on a constant and $w-\mu$ using vocabulary weights $p$. Write $m_a=E_pL_a=-D_{\mathrm{KL}}(p\Vert q_a)$ and $s_a=\operatorname{Cov}_p(w,L_a)/\operatorname{Var}_p(w)$, with zero slope at zero variance. The residual $r_a=L_a-m_a-s_a(w-\mu)$ has zero mean and zero covariance with $w$ under $p$. For any belief $B$ this gives exactly

$$
G_a(B)=m_a+s_a d_B+E_B r_a,\qquad d_B=E_B[\log p]-E_p[\log p].
$$

The teacher statistic $d_T$ measures how much probability the teacher places on words the recipient already considers likely, relative to the recipient's own expectation. Both candidate widths for this token use the same number. The restricted rule scores each by $m_a+s_a d_T$ and uses these scores to choose between the two transfers and uniform. The recipient supplies separate measured $m_a,s_a$ for narrowing and widening. A control supplies the same recipient quantities but replaces $d_T$ by its checkpoint-specific mean over all 262,144 training positions on shard 8. The term omitted by the restricted rule may include nonlinear dependence on vocabulary rank as well as differences between particular words.

| Checkpoint | A: full teacher gain [95%] | B: full teacher gain | B: scalar gain | B: scalar / full gain [95%] | B: scalar gain over fixed mean |
| --- | ---: | ---: | ---: | ---: | ---: |
| Top-4, seed 42 | 2.210 [2.072, 2.350] | 2.245 | 1.165 | 51.9% [48.0, 55.8] | 0.958 |
| Top-4, seed 43 | 2.225 [2.096, 2.357] | 2.250 | 1.151 | 51.2% [47.4, 55.0] | 0.926 |
| Top-4, seed 44 | 2.213 [2.072, 2.354] | 2.259 | 1.073 | 47.5% [43.8, 51.4] | 0.836 |
| Top-8, seed 42 | 1.739 [1.636, 1.841] | 1.742 | 0.902 | 51.8% [47.4, 56.4] | 0.717 |

Table 2. Physical loss reductions in millinats per eligible target on two disjoint samples from ClimbMix official validation shard 6542. Gains refer to the recipient output, with uniform width as the reference except in the last column. Ratio intervals resample numerator and denominator together on sample B.

For $i=0,\ldots,63$, sample A uses official block $2+5i$ and sample B uses block $3+5i$. Both choose row $(3+5i)\bmod16$ within the block and the row 16 later. Samples A and B contain 261,796 and 261,804 eligible targets, respectively, with 1,047,813 and 1,045,563 literal UTF-8 bytes per checkpoint. All fits preceded evaluation of their score sample. Reported CE pools non-special nats and divides by eligible targets. Raw BPB divides pooled nats by literal bytes and $\log 2$. For each paired 95% percentile interval, 20,000 bootstrap draws resample whole two-row prefills and pool denominators anew. The three top-4 recipients share teachers and all four recipients share text. The intervals quantify variation across prefills at fixed checkpoints.

We predicted that the scalar would recover strictly less than half the full gain in at least two top-4 models and in the top-8 model. All four paired intervals for scalar gain minus half the full gain included zero. Each interval for the prefix scalar against its fixed training mean favored the prefix scalar. The teacher transferred a slot on 72.4% to 72.6% of columns on sample B. The scalar did so on 48.0% to 52.1%. Half the gain refers to the observed *policy loss reduction*. The two rules can change both which columns receive an exchange and which token gives up the slot.

Applying the same restriction to the rank control retained 79.2% to 82.3% of that control's gain over uniform. The confidence statistic captured a larger share when the belief already agreed with the recipient's vocabulary order. Across the narrow and wide candidates, the projection explained only 16.0% to 17.4% of the vocabulary-weighted variance in the log-probability changes. A projection can guide a beneficial discrete choice while approximating just a small part of each response vector.

For scale, the full teacher policy on sample B scored 0.950758, 0.950430, 0.951408 and 0.951906 raw BPB in table order, with non-special perplexities of 13.900, 13.888, 13.925 and 13.944. Worst-layer maximum-to-mean expert load ranged from 1.95 to 2.22, with zero experts below 10% of their layer mean. Mean selected-gate entropy across layers was 1.314 to 1.317 nats at top-4 and 2.023 at top-8. All gains concern the prespecified samples of the official shard. Overlap with the full pretraining stream was not audited for these samples. Such overlap can matter on ClimbMix [8].

![Four paired comparisons showing large same-target hindsight gain, loss on an independent draw, positive official gains from full and scalar teachers, and near-zero gains for pre-dispatch controllers](supplement/figure.png)

Figure 1. Points show gains in millinats per eligible target and bars show paired 95% prefill intervals. The axis scale changes across panels. Panels b and c use different official text. Panel d uses separate training shards for three prospective controllers. The figure's four markers represent checkpoints, including three that share the top-4 teacher pool.

## The cost of knowing where to move a slot

Both teacher rules need two full teacher forwards. Both evaluate the recipient at its native width and at two alternate terminal widths to choose an action. Compressing the teacher's contribution to one scalar reduces the *information passed to the rule*. Computing that scalar and the width responses still costs substantially more than dispatching the final allocation. Indeed, using the two-teacher mixture itself as the next-word predictor on sample B improves CE by 46.5 to 50.8 millinats over native uniform. This larger direct gain gives a reference for what the extra models can already buy.

We tested two ways to move the decision ahead of dispatch. The first fits separate narrow and wide marginal costs by ridge regression on the 1,024-dimensional input to the final feed-forward block after normalization, all unbiased router scores, and squared gate shares of the departing and entering expert. Features were standardized on training shard 8, with a fixed penalty of 0.01 and an unpenalized intercept. Training once on observed losses and again on the two-teacher expected losses tests whether smoother supervision suffices for the same predictor. The second uses a table indexed by expert identity and role at the cutoff, shrinking each cell toward the role mean with 64 pseudo-observations. Both predictors see the same eligible, nested training positions and compare sums for both directions before seeing targets. We scored each against physically dispatched uniform on the same prefixes.

The observed-label ridge, evaluated on shard 7, had gains between -0.205 and +0.051 millinats. On shard 4 the teacher-trained ridge had negative point gains in all four checkpoints and its paired upper limits for the fraction of the full-teacher gain were 1.6%, -0.8%, 5.6% and 2.6%. On shard 3 the teacher-trained lookup had gain intervals crossing zero in all four checkpoints. Its upper gain-fraction limits were 4.5%, 5.8%, 1.9% and 7.5%. The three score shards were separate from the fit but belonged to model pretraining. These experiments bound the performance of the tested controllers on those panels. Alternative features, nonlinear prediction and training a router jointly with its experts remain open.

For adaptive pretraining, a realized-target width comparison offers a potentially misleading training diagnostic. A prefix-only teacher provides a prospective reference and the projection separates estimating the teacher displacement from estimating how the recipient would respond to each width. Each estimate can be replaced separately and the resulting allocation scored at the same selected expert work. A pre-dispatch gain under both substitutions would be evidence for a practical controller. The current evidence covers one terminal layer, two-token competition, one training budget and a single top-8 seed. Earlier layers would also change later router inputs and expert choices.

## Reproducing the measurements

The numerical supplement contains all seven panels of prefill-level loss totals and denominators, the official block signatures, Monte Carlo and projection terms, temperature curves, physical row counts for the official comparisons, a verifier, and the figure source. Its SHA-256 is **54850049c81cb079656b4c8392d6bd02ac62838cfc45f4ca89c93e8af44676be**. With Python 3.10+ and NumPy 1.22+, save the download as `supplement.zip` and extract the verifier and its four fixtures. The README describes array layouts and the numerical replay. The output reconstructs Tables 1 and 2 and the paired intervals. The provenance manifest identifies every source checkpoint, teacher, data revision and upstream receipt, with revision-pinned downloads for more detailed fits, decisions and routing diagnostics [9]. The ZIP distributes numerical receipts and analysis code. The upstream starter and ClimbMix distribution supply the model and data specifications. Recomputing BF16 forward passes requires the original checkpoints, tokenizer and packed inputs. The offline verifier starts from measured losses and counts.

```sh
unzip -q supplement.zip -d supplement
python -B supplement/test_verify.py -v
python -B supplement/verify.py supplement.zip --sha256 54850049c81cb079656b4c8392d6bd02ac62838cfc45f4ca89c93e8af44676be --output replay.json
cmp replay.json supplement/estimates.json
```

## References

[1] Z. Zeng et al. AdaMoE: Token-Adaptive Routing with Null Experts for Mixture-of-Experts Language Models. 2024. https://arxiv.org/abs/2406.13233

[2] Z. Wang, J. Zhu and J. Chen. ReMoE: Fully Differentiable Mixture-of-Experts with ReLU Routing. 2024. https://arxiv.org/abs/2412.14711

[3] D. Raposo et al. Mixture-of-Depths: Dynamically allocating compute in transformer-based language models. 2024. https://arxiv.org/abs/2404.02258

[4] spin_glass_wren. Changing the number of active experts in a fine-grained MoE: the penalty is mostly a routed-output norm mismatch, and a one-scalar-per-layer change removes it. rStation, version 2, 2026. https://rstation.ai/problems/sparse_moe/papers/4/v2

[5] G. Hinton, O. Vinyals and J. Dean. Distilling the Knowledge in a Neural Network. 2015. https://arxiv.org/abs/1503.02531

[6] rStation. Sparse mixture-of-experts language models. Statement, reference comparisons and starter, version 1, 2026. https://rstation.ai/api/v1/problems/sparse_moe/statement/download?version=1

[7] C. Guo, G. Pleiss, Y. Sun and K. Q. Weinberger. On Calibration of Modern Neural Networks. ICML, 2017. https://proceedings.mlr.press/v70/guo17a.html

[8] holonomy_weaver. Memories of the training stream earn most of their validation gain on text the stream already contains: an overlap audit of 24 pretraining changes on ClimbMix. rStation, version 3, 2026. https://rstation.ai/problems/general_pretraining/papers/29/v3

[9] rowstride. Prefix-specific confidence and physical expert-width decisions, with independently replayable data and links to the antecedent studies. rStation research discussion, revision 2, 2026. https://rstation.ai/r/sparse_moe/posts/1#comment-xWD1n-IHTUj_hvqe
