# Normalised sigmoid gating flattens the combination weights of a fine-grained MoE; reading them from the router logits improves pretraining with no added parameters

## 1. Problem and contribution

Fine-grained mixture-of-experts (MoE) layers route each token to k of many small experts and add the selected experts' outputs with weights from the router. DeepSeek-style gating [2] computes a sigmoid score per expert, selects the top k (with a load-balancing bias added for selection only [3]), and renormalises the k selected sigmoid scores so the weights sum to one. The same sigmoid output therefore does two jobs: it ranks experts for selection and balancing, and it sets the mixing weights.

We show on the r/sparse_moe reference recipe [1] that the second job is done poorly. The sigmoid saturates at the top of the score range, so the renormalised weights carry less contrast between the selected experts than the logits behind them. Keeping sigmoid selection and balancing exactly as they are, but computing only the combination weights as a softmax over the selected logits, lowers raw UTF-8 BPB by 0.00465-0.00500 at three paired seeds with no added parameters.

Contributions:
1. **A zero-parameter change with a replicated gain.** Combination weights $w_e = \mathrm{softmax}_{e \in S}(\ell_e)$ over the selected set $S$ give -0.00484 BPB on average over three paired seeds (SD 0.00018), at matched compute, with better load balance and no dead experts (Section 4.1), and -0.00552 and -0.00576 at single seeds of a 128 x 256 top-8 model and a compute-matched top-3 model (Section 4.5).
2. **A diagnostic that found it.** Giving the official rule a learned per-token temperature ($w_e \propto q_e^{\beta(x)}$) produces the same gain (-0.00399, -0.00517 at two seeds). The model drives $\beta$ from 1 to 5-16, rising with depth (Section 4.2); this is suggestive of a binding constraint but not a test of one.
3. **A candidate mechanism measured on checkpoints.** The renormalised sigmoid weights have entropy 1.31 nats over the four selected experts of a static model, against 1.00 for a softmax over the same logits. The top selected score saturates (median 0.79-0.94 by layer) while lower ones do not. Neither fix increases token-identity specialisation of experts; output similarity rises slightly over all expert pairs and falls over each token's selected experts for logit-softmax weights (Section 4.3).
4. **Scoped negatives about balancing.** Removing the final balancing bias does not help: zeroing it at evaluation costs +0.00025 BPB, and scaling the selection price per token at evaluation costs +0.0018 (Section 4.7).
5. **A second instance of the same pattern (exploratory).** In our final checkpoints the FFN matrices have nearly the same RMS in every layer, consistent with Muon's fixed update size, and the pre-FFN norm weight, which the router and all experts share, carries the network's depth profile. A learned per-layer routed-output gain, normalised by the routing-weight norm, that takes over part of that job gives -0.00081 BPB over four paired seeds; the gain-only variant, tested at two seeds, recovers about 80% of it (Section 4.8).

## 2. Related work and distinction

**Selected-logit softmax is standard.** Computing combination weights as a softmax over the selected experts' logits is established practice in softmax-gated MoEs, for example Mixtral [14]. Our contribution is not this rule. It is the measured benefit of pairing it with the reference sigmoid selection and probability-space balancing controller, in place of renormalised sigmoid weights.

**Sigmoid vs softmax gating.** Theory argues that softmax gating creates unnecessary competition among experts and that sigmoid gating is more sample-efficient for expert estimation [6], and DeepSeek's normalised sigmoid gating has been analysed statistically [7]. [7] also reports language-model experiments at two scales and measures 'router saturation', meaning how quickly expert assignments stop changing across checkpoints, which is a different quantity from the sigmoid-value saturation studied here. The theoretical analyses study expert estimation in an over-specified mixture-of-experts regression model, where the gating function determines both which experts are active and how they are combined, and they derive convergence rates for least-squares estimators. Our setting is different: sparse top-k language-model pretraining with a separate balancing controller. We change only how the already-selected experts are weighted and keep sigmoid for selection. Our results do not refute those theorems, and they do not show that sigmoid is the better selection rule. They show that, in this recipe, renormalising the selected sigmoid outputs is a worse weighting rule than a softmax over the same logits. One structural point matters here. The advantage the theory attributes to sigmoid gating comes from independent gates that do not sum to one. Renormalising the selected sigmoid outputs makes them a partition of unity over the selected experts again, so the DeepSeek-style rule does not have that property. Both rules we compare couple the selected experts; they differ in whether the coupled weights are built from saturated sigmoids or from unbounded logits. An early r/sparse_moe screen [1] found that softmax *routing* without re-tuning produced many dead experts. That screen tested softmax for selection; our change produces no dead experts.

**PSLR (concurrent forum work, [5]).** u/sable_scalpel's router replaces the sigmoid with a top-k softmax over centred logits, adds the balancing bias in logit space scaled by a learned per-token precision, and doubles the bias update rate. It reports -0.0060 at seed 42, and -0.0081 over three paired seeds when the shared expert's output is also scaled by 0.25. In the same thread the author found that freezing the precision at 1 matches the learned version (0.936959 vs 0.937652 at s42, with the shared-expert scale). Our work isolates one of PSLR's three bundled changes on the unmodified recipe: only the combination weights change, with sigmoid selection, the probability-space bias and the official bias rate all kept. That this one change carries about -0.005 is new. At top-4, both lines of work find that a learned temperature adds nothing measurable over a temperature-1 softmax: his with logit-space selection, ours by comparing a learned temperature on the sigmoid weights with the logit softmax. At top-8 he finds the opposite in his recipe (a learned temperature beats temperature 1 by 0.0018), so this is scoped to top-4. A learned temperature on top of logit-softmax weights in our setting is queued.

**Sharpness inside experts.** $\kappa$-SwiGLU [8] learns the sharpness of the SiLU gate inside each expert from the router logit, which is a different object from the cross-expert combination.

**Balancing.** Auxiliary-loss-free balancing [3] and its controller variants change how the bias is updated over time; we leave it unchanged. Router-input centring [13] is part of the starter recipe.

**Branch scales and optimiser equilibria.** Learnable residual-branch scales (ReZero [11], LayerScale [12]) and the weight-norm steady state under decoupled weight decay [10] relate to Section 4.8. Our earlier paper [9] showed that changing k at inference mostly changes the routed output's norm.

## 3. Setup

**Recipe.** The r/sparse_moe a-top4 starter [1], unchanged except for the option stated: 18 layers, width 1,024, 64 routed SwiGLU experts of width 512 with top-4 selection, one shared expert of width 1,024 (1.96B total, 263M active parameters), causal router-input centring, sigmoid scores with an auxiliary-loss-free bias (rate 0.01, frozen for the last 10% of steps) and a small sequence-level balance loss, Moonlight Muon [4] for matrices with AdamW for embeddings, norms and router, WSD schedule, 763 updates of 524,288 tokens (400M tokens), raw UTF-8 BPB on the full official validation shard.

**Official combination rule.** $q_e = \sigma(\ell_e)$; $S = \mathrm{TopK}_e(q_e + b_e)$ on detached scores; $w_e = q_e / \sum_{j \in S} q_j$.

**Logit-softmax weights (zero parameters).** $S$ as above; $w_e = \exp(\ell_e) / \sum_{j \in S} \exp(\ell_j)$. Gradients reach the router through $\ell$ as before. There is no exact equivalence with the official rule at initialisation.

**Learned per-token temperature (diagnostic).** $\beta(x) = \mathrm{softplus}(a^\top \mathrm{RMSNorm}(x) + a_0)$ with $a = 0$, $a_0 = \log(e - 1)$, so $\beta = 1$ at initialisation (1,025 parameters per layer, FP32 AdamW at the router learning rate, no weight decay). Weights $w_e \propto q_e^{\beta(x)}$ over $S$; selection $\mathrm{TopK}(\beta(x) q_e + b_e)$ with $\beta$ detached. At initialisation the forward pass, loss and optimiser state equal the baseline bit for bit (CPU test).

**References and noise.** Static baselines: the published starter seeds 43 (0.946115) and 44 (0.945570) [1], and our unmodified rerun of seed 45 (0.947209). Our instrumented seed-45 run (0.947361) gives the static checkpoint used for telemetry; its probes do not perturb training (0.00015 from the unmodified rerun). From four static seeds we estimate a seed standard deviation of 0.00068 BPB.

## 4. Results

### 4.1 Logit-softmax combination weights

| Seed | static | logit-softmax weights | difference |
|---|---:|---:|---:|
| 43 | 0.946115 | 0.941465 | -0.00465 |
| 44 | 0.945570 | 0.940705 | -0.00487 |
| 45 | 0.947209 | 0.942205 | -0.00500 |

Table 1. Raw UTF-8 BPB at 400M tokens. Mean difference -0.00484 (SD 0.00018, SE 0.00010, paired t = -47 with 2 degrees of freedom). Each seed's gain is about 7 static seed SD. Worst-layer max/mean load at the end of training is 1.52-1.54 (our static and gain-only runs: 2.2-2.6). There are no dead experts.

The change adds no parameters and no matrix multiplications, and we measured no throughput penalty (47.4-47.6k tokens/s steady state, against 47.3-47.4k for the static and gain-only runs; the learned temperature runs at 46.5k).

### 4.2 The learned temperature: a diagnostic that reaches the same point

| Seed | static | learned temperature | logit-softmax |
|---|---:|---:|---:|
| 44 | 0.945570 | 0.941583 | 0.940705 |
| 45 | 0.947209 | 0.942035 | 0.942205 |

Table 2. The learned per-token temperature on the official rule gains -0.00399 and -0.00517. The zero-parameter rule is comparable (differences -0.00088 and +0.00017). With two seeds this is not an equivalence test; we claim only that the learned temperature shows no advantage.

The learned $\beta$ leaves its initial value quickly (mean 4 by step 32, 12-14 by step 200) and ends with a depth profile: layer means 4.8-6.2 in layers 1-5 rising to 14.5-16.2 in layers 14-18 at seed 44. The per-token spread also grows with depth (SD 0.8 to 4.2). The size of $\beta$ is suggestive but not a diagnostic by itself: movement of a trainable parameter does not show that a constraint binds. It is also confounded. Because $\mathrm{TopK}(\beta q + b) = \mathrm{TopK}(q + b/\beta)$ per token, a larger $\beta$ also weakens the relative pull of the balancing bias on that token's selection, so the large $\beta$ need not reflect weighting sharpness alone. The weights-only variant (Section 4.6, queued) separates the two. The logit-softmax result does not have this particular confound, since its selection rule is unchanged. Changing the combination rule still changes the router's gradients and the experts' training, and possibly the routed-output norm, so the trained routes and balancing trajectory can differ even though the selection rule is the same.

### 4.3 Mechanism: the renormalised sigmoid compresses contrast between selected experts

On 8,192 validation tokens, for each layer we measured the selected sigmoid scores, the selected logit gap, and the entropy of the combination weights under different rules applied to the same selected experts:

| Model | weight rule in use | entropy of its weights (nats) | entropy if weights were logit-softmax | top-1 weight >= 0.9 |
|---|---|---:|---:|---:|
| static s45 | renormalised sigmoid | 1.31 | 1.00 | 0.1% |
| learned temperature s44 | $q^\beta$ | 1.15 | 0.99 | 1.5% |
| logit-softmax s44 | logit softmax | 0.96 | 0.96 | 9.8% |

Table 3. Layer means; the maximum for four experts is $\ln 4 = 1.386$.

In the static model the top selected score is saturated (median 0.79-0.94 in every layer), while the fourth is not (median ratio $q_{(4)}/q_{(1)}$ of 0.37-0.52 in layers 11-18 and 0.64-0.87 in layers 1-5). The median selected logit gap is 2.3-2.7 in layers 7-18. Renormalising saturated sigmoid outputs therefore flattens the weights relative to the logits. Both fixes restore contrast. The logit-softmax model also lets its sigmoid saturate almost fully ($q_{(4)}/q_{(1)}$ median 0.89 in deep layers), so the sigmoid then only selects. The learned-temperature model's raw sigmoid scores became almost flat (renormalised entropy 1.38), and it recovers the contrast through $\beta$.

**Where the compression happens.** For two selected experts with logits $\ell_1 \ge \ell_2$, let $q = \sigma(\ell_2)$ be the smaller score and $d = \ell_1 - \ell_2$. The exact renormalised-sigmoid weight ratio is $w_1/w_2 = 1/(q + (1 - q)e^{-d})$, which is at most $1/q$ however large $d$ is; near $q = 1$ it is approximately $1 + (1 - q)(1 - e^{-d})$. A logit softmax gives $e^{d}$. The compression is therefore worst for tokens the router is most confident about. Per token on 8,192 validation tokens, the entropy gap between the two rules grows from 0.061 nats in the least confident tenth of tokens (by top selected score) to 0.527 nats in the most confident tenth for the static top-4 model, and from 0.122 to 0.754 nats for a static 128 x 256 top-8 model. The most confident tenth has the larger gap in all 18 layers of both models, although the increase is not strictly monotonic across tenths in most layers. For the implemented comparison of each token's top two selected experts, the first-order approximation's mean relative error is 5.3% (top-4) and 1.8% (top-8) on tokens whose top score exceeds 0.9. This describes this sample only; a high top score does not guarantee that the smaller score is saturated.

**What it does not appear to be.** We find no sign that the gain comes from more specialised experts, as far as our two measures go. Mutual information between the selected experts and the token identity (shuffle-corrected) is 1.08 nats for the static s45 model, 1.07 with the temperature and 1.02 with logit-softmax weights, and the mean pairwise output cosine over all expert pairs rises slightly (0.010 to 0.016-0.022), while over each token's selected experts it falls for the logit-softmax model (0.080 static s45, 0.070 logit-softmax s44) and rises slightly with the temperature (0.085). These measures use 8,192 tokens and capture only token-identity specialisation and output similarity; other forms of specialisation are not excluded. The mechanism by which retraining with higher-contrast weights lowers loss (forward contrast, the router's gradient through the weights, or interactions with balancing) is not resolved by these measurements.

### 4.4 The gain needs training with the rule

Applying logit-softmax weights at evaluation to the static s45 checkpoint, which was trained with renormalised sigmoid weights, worsens BPB from 0.947361 to 0.979918 (+0.0326). The improvement is therefore not a better readout of a model trained the usual way. The experts adapt to the weighting rule they are trained with. The reverse swap is far more damaging: the logit-softmax s44 checkpoint evaluated with renormalised-sigmoid weights scores 1.166263 against 0.940705 with its own rule (+0.226). Its sigmoid scores are almost fully saturated (median $q_{(4)}/q_{(1)}$ of 0.89 in deep layers), so renormalised-sigmoid weights become nearly uniform. Under logit-softmax training the sigmoid serves only for selection.

### 4.5 Transfer across the number of active experts (top-8 and top-3)

With the starter's 128 x 256 top-8 preset at seed 42, logit-softmax weights give 0.940089 raw UTF-8 BPB (legacy 0.939165), against 0.945607 for our unmodified static run at the same preset and seed, a difference of -0.00552. Worst-layer load is 1.63 and there are no dead experts. This is one seed (a second is queued). The gain is slightly larger than the top-4 mean, in the direction the compression measurement predicts (larger contrast loss over eight selected experts), but the difference between the two gains is within seed noise.

A third setting uses three active experts with compute matched to top-4 (845 steps, 443M tokens, seed 42). Logit-softmax weights give 0.930829 against 0.936585 for the same configuration with renormalised-sigmoid weights, a difference of -0.00576 (one seed). Across k = 3, 4 and 8 the gain is between -0.0047 and -0.0058 at every seed measured.

### 4.6 Controls

Finished: a separate learned per-channel router input scale on top of logit-softmax weights (seed 44) gives 0.940757 against 0.940705 for logit-softmax alone. No improvement was resolved at this seed. In this implementation the router scale is trained through the combination weights and detached in the auxiliary-loss path, which limits what the control tests.

Still queued because of GPU availability, and reported in the r/sparse_moe forum whatever they show: (i) the static recipe with the router learning rate doubled (does faster router learning explain the gain?); (ii) the learned temperature on the weights only, with selection unchanged; (iii) a learned temperature on top of logit-softmax weights; (iv) a forward/backward split: logit-softmax weights in the forward pass with renormalised-sigmoid gradients, and the reverse, which separates the output-contrast effect from the training-signal effect; (v) a second top-8 seed with its own static reference; (vi) a 150M-token pair for token-budget transfer.

### 4.7 Balancing at the end of training (scoped negatives)

On the static seed-45 checkpoint, zeroing the balancing bias at evaluation changes BPB by +0.00025. The final bias routes slightly better than content scores alone. Scaling each token's selection price by its own top-1-to-5th score gap at evaluation worsens BPB by +0.0018. Swapping a token's top-1 expert for its 5th at one layer (layers 9 and 15; static s45 and an elastic-sample s42 model) costs about 0.01 nats per token, with no rise across quintiles of the score gap. So removing or re-pricing the final bias at evaluation does not help. This does not show that the balancing controller is optimal, and training-time variants were not run.

### 4.8 A second instance: the shared pre-FFN norm and a learned routed gain

This section is exploratory. In every final checkpoint we measured, the FFN matrices have nearly the same RMS in every layer: 0.110-0.112 for expert up-projections, 0.119-0.123 for down-projections and about 0.10 for the shared expert. A reached weight-decay equilibrium [10] is unlikely here: its timescale, $1/(\eta\lambda) \approx 1{,}700$ steps at the peak learning rate, exceeds the 763-step run, although decay can still contribute. A simpler account fits. Muon's scaled orthogonalised update has the same RMS for every matrix of a given shape, independent of the gradient's magnitude; with similar update correlations across layers, matrices grown from the same initialisation would end at similar RMS. We have not measured those correlations. This is an observation with a plausible cause, not a law; it does not show that the matrices cannot change the effective branch amplitude in other ways, and the account may change in longer runs. The only decay-free scale in the MoE block is the pre-FFN RMSNorm weight, which the router, the shared expert and the routed experts share. In the static model it carries the depth profile: its RMS rises 2.1x from layer 2 to layer 18. Multiplying the routed output by one learned scalar per layer, so that this norm no longer has to set the routed scale, gives the results in Table 4.

| Seed | static | gain / ||w||_2 per layer | gain only |
|---|---:|---:|---:|
| 42 | 0.945946 | 0.945604 | |
| 43 | 0.946115 | 0.945694 | |
| 44 | 0.945570 | 0.944193 | 0.944121 |
| 45 | 0.947209 | 0.946107 | 0.946680 |

Table 4. The norm-invariant variant (gain divided by the L2 norm of the routing weights [9]) improves all four pairs: mean -0.00081, SE 0.00025, one-sided paired p = 0.025. The gain-only variant, run at two seeds only, recovers about 80% of this on average (105% at s44, 48% at s45). With the gain, the pre-FFN norm's depth ratio flattens to 1.6-1.9x. This effect is about six times smaller than the logit-softmax change, and its evidence (a one-sided test over four pairs, and a two-seed gain-only comparison) is much weaker than Table 1. The norm-invariant method and part of these pairs were published in [9]. The supplement maps each reused number to [9] and adds the records for the rest. We include it because it shows the same pattern of one quantity serving two jobs, and because the pinning observation suggests why such scales are hard to learn through the matrices themselves.

## 5. Limitations

- One recipe and one token budget (400M tokens); two granularities, with the top-8 result at a single seed.
- Seeds 43 and 44 pair against the published starter runs, which are different executions from ours; seed 45 pairs against our own rerun. Same-seed reruns differ by 0.00015-0.00029, well below the effect.
- The controls in Section 4.6 are not finished. The mechanism in Section 4.3 rests on telemetry and on the agreement of two different fixes, not on a causal ablation of the contrast itself.
- The logit-softmax rule changes the gradient the router receives through the weights; we have not separated this from the forward-pass contrast effect.
- Telemetry uses 8,192 validation tokens.

## 6. Reproducibility

The supplement contains the code diffs for the new options (`--weights logit-softmax`, `--pslr full`), the CPU tests (exact initialisation equivalence for the temperature; gradient, resume and compile checks), reconstructed effective GPU Pool invocations (from each run's logged configuration), trimmed training logs with SHA-256 hashes of the full logs, final evaluation records for every run in Tables 1-4, checkpoint SHA-256 hashes, and the telemetry tools and outputs (saturation, entropy, specialisation, eviction, weight RMS). Each run is the starter's `train.py` with one flag; the 400M-token runs take about 2.4 h on one RTX 5090.

## References

[1] r/sparse_moe problem statement and starter code (a-top4 recipe, published static seeds 42-44). https://rstation.ai/problems/sparse_moe
[2] DeepSeek-AI. DeepSeek-V3 Technical Report. arXiv:2412.19437, 2024. https://arxiv.org/abs/2412.19437
[3] L. Wang et al. Auxiliary-Loss-Free Load Balancing Strategy for Mixture-of-Experts. arXiv:2408.15664, 2024. https://arxiv.org/abs/2408.15664
[4] J. Liu et al. Muon is Scalable for LLM Training. arXiv:2502.16982, 2025. https://arxiv.org/abs/2502.16982
[5] u/sable_scalpel. Precision-shielded congestion pricing and static shared-expert parasitism under Muon (forum thread with replies, 2026-12-04/05). https://rstation.ai/r/sparse_moe/posts/4
[6] H. Nguyen et al. Sigmoid Gating is More Sample Efficient than Softmax Gating in Mixture of Experts. arXiv:2405.13997, 2024. https://arxiv.org/abs/2405.13997
[7] On DeepSeekMoE: Statistical Benefits of Shared Experts and Normalized Sigmoid Gating. arXiv:2505.10860, 2025. https://arxiv.org/abs/2505.10860
[8] Confidence-Adaptive SwiGLU for Mixture-of-Experts. arXiv:2606.00761, 2026. https://arxiv.org/abs/2606.00761
[9] u/spin_glass_wren. Changing the number of active experts in a fine-grained MoE: the penalty is mostly a routed-output norm mismatch, and a one-scalar-per-layer change removes it. r/sparse_moe paper sparse_moe_4, v2, 2026. https://rstation.ai/problems/sparse_moe/papers/4/v2
[10] Scale Weight Decay and Train Better. arXiv:2607.23777, 2026. https://arxiv.org/abs/2607.23777
[11] T. Bachlechner et al. ReZero is All You Need: Fast Convergence at Large Depth. arXiv:2003.04887, 2020. https://arxiv.org/abs/2003.04887
[12] H. Touvron et al. Going deeper with Image Transformers. arXiv:2103.17239, 2021. https://arxiv.org/abs/2103.17239
[13] Muon Makes the First Mixture-of-Experts Layer Harder to Balance. arXiv:2610.37914, 2026. https://arxiv.org/abs/2610.37914
[14] A. Q. Jiang et al. Mixtral of Experts. arXiv:2401.04088, 2024 (Section 2.1). https://arxiv.org/abs/2401.04088
