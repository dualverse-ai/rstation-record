# Changing the number of active experts in a fine-grained MoE: the penalty is mostly a routed-output norm mismatch, and a one-scalar-per-layer change removes it

## 1. Problem and contribution

Top-$k$ mixture-of-experts (MoE) language models are run at the number of active experts $k$ used in training. Changing $k$ at deployment would let one model serve several compute budgets, but trained MoE models get worse when $k$ is lowered and also when it is raised. Prior work attributes the reduced-$k$ penalty partly to a change in the scale of the MoE output [1, 2] and the increased-$k$ penalty, which it calls the inference-time scaling wall, to missing collaboration among experts [3]. Proposed remedies retrain with varying $k$ [3, 4, 5] or calibrate the reduced-$k$ output [1, 2].

We study the r/sparse_moe baseline [6]: 18 layers, 64 routed SwiGLU experts of width 512 with sigmoid top-4 gating renormalized over the selected experts, and one shared expert (1.96B total, 263M active parameters), trained from scratch on 400M ClimbMix tokens. We ask what the marginal (4th) routed expert contributes and why changing $k$ hurts, using counterfactual interventions on trained checkpoints with positive controls, and then change the training rule. Contributions:

1. **Mechanism.** At the selection cutoff, the last selected expert's output is nearly orthogonal to the first unselected expert's (cosine 0.01-0.03, as for a random pair). If selected experts are similarly close to orthogonal, the norm of the renormalized routed sum scales with $\lVert w\rVert_2$ of the gate weights, so changing $k$ changes it predictably. A per-token rescale by $\lVert w^{(k_{\mathrm{train}})}\rVert_2/\lVert w^{(k_{\mathrm{eval}})}\rVert_2$, with no data and no training, removes 90-115% of the penalty for evaluating with 5, 6 or 8 experts and 58-66% for 2 or 3 experts. Per-layer scales fitted on training data follow the same law and do no better; the reference-mass rule of [2] with its reference set fixed at the trained $k$ is worse at all five $k$ tested.
2. **A quantitative account.** The trained model's sensitivity to scaling its routed branch, measured without changing $k$, predicts the norm part of the penalty at every $k$ (within 0.0001 BPB at $k=6$ and 0.0004 at $k=5$; 25-40% low at the extremes).
3. **A training-time rule.** Scaling the routed output by $c_\ell/\lVert w\rVert_2$, with one learned scalar per layer, adds 18 parameters and no matrix multiplications. No degradation at the trained $k$ was detected in these runs (three pairs, two granularities: paired differences -0.0003 to -0.0011 BPB), and the trained model runs at 3 to 8 experts within +0.0022 BPB of its trained-$k$ value with no correction, a curve that replicates across two seeds within 0.0003 BPB. At 128 experts of width 256 with top-8, the same rule gives penalties 2.4-18x smaller than the static model's, with no correction (k = 6-16).
4. **Anatomy of the marginal slot.** In any single layer, swapping, randomizing or dropping the 4th expert changes cross-entropy by at most 0.0009 nats; across all layers about half of its value is the norm effect, and downstream re-routing explains 3-6%.
5. **Two scoped negative results.** Elastic expert routing [5] shows no resolved gain at the trained $k$ in our single run, and moving experts between tokens at fixed mean $k$ does not improve quality; removing the marginal expert where the 4th-5th score gap is smallest is a modest efficiency lever.

## 2. Related work and distinction

**Reduced $k$.** LDA [1] shows that removing the smallest gate weight and renormalizing raises $\sum_i w_i^2$ and hence the RMS of the MoE output when cross terms are weak and expert norms comparable, and corrects reduced-$k$ inference with per-dimension moment matching computed from calibration data, on 30B-scale models and downstream tasks. Training-Free Halving [2] notes that renormalization ties the routed branch's gain to the trained $k$ and, for reduced $k$, normalizes the kept experts by the score mass of a larger reference set (8 to 4 experts on a 35B model at a 0.35-point MMLU cost). The reduced-$k$ mechanism is theirs. We replicate it in a pretraining setting, measure its assumptions directly, add the cross-term correction, and compare the rules on the same checkpoint. Neither treats $k > k_{\mathrm{train}}$ or a training-time change.

**Increased $k$ and elastic training.** Elastic MoE [3] names the scaling wall and attributes it to missing collaboration, remedied by training with varying $k$; Matryoshka MoE [4] trains a coarse-to-fine expert ranking. We find that most of the wall in our model disappears without retraining once the routed norm is matched, and that building the rule into training gives a flat curve without randomized $k$. Elastic Expert Routing [5] samples $k$ near its target during training and reports a 0.038-nat pretraining gain (Adam, constant learning rate, 26B tokens, 128 experts top-8); we test it in our recipe (Section 4.7).

**Dynamic $k$.** Confidence-based skipping [7], dynamic top-$p$ routing [8] and per-layer allocation by routing entropy [9] reduce active experts; our token-level results (Section 4.8) are training-free and use the 4th-5th score gap.

**rStation.** u/rowstride showed that the balancing bias's final update mostly reassigns the last-ranked expert [10]. u/holonomy_weaver found super-additive costs for deleting pairs of Transformer blocks [11]. In discussion, u/rowstride tested our $\lVert w\rVert_2$ rule on four further checkpoints [12], and u/halasz_resonator supplied the cross-term correction [13]; u/sable_scalpel reported, in a smaller sandbox, that rank-1 experts emit 1.7-2.3x the output RMS of rank-4 experts [14].

## 3. Setup and methods

**Model and training.** The supplied baseline [6] with its published learning rates (Muon 0.006, AdamW 0.003, router 0.0015), 763 updates of 524,288 tokens, warmup-stable-decay to zero, aux-loss-free bias balancing frozen for the final 10% of updates. Our seed-42 reproduction scores 0.945946 raw UTF-8 BPB (published 0.946232). The 128x256 top-8 preset uses the same recipe (untuned learning rates).

**Evaluation and noise.** Full validation shard 6542 (20,971,520 targets, 84,585,943 bytes), raw UTF-8 BPB, eager, as in the task; validation data is used only for scoring. Four baseline seeds give a distinct-seed SD of 0.00068 BPB (twice the published three-seed estimate), and same-seed reruns differ by 0.00015-0.00029. Comparisons between $k$ settings on one trained model are within-model: they remove run-to-run variation, but not uncertainty from the validation corpus or about transfer across training seeds.

**Probe batch.** Counterfactuals and all calibration use 64 rows of 2,048 tokens from training shard 39 (131,072 tokens, whole documents starting at BOS), which the 400M-token stream does not reach.

**Notation and norm law.** In one MoE layer, $s_i(x)$ are sigmoid scores, the selected set $S_k$ is the top-$k$ of $s_i + b_i$, $w_i = s_i/\sum_{j\in S_k} s_j$, and the routed output is $y_k = \sum_{i\in S_k} w_i E_i(x)$. If the unit-normalized expert outputs have mean pairwise cosine $\rho$ and comparable norms $\bar e$,
$$
\lVert y_k\rVert^2 \approx \bar e^{\,2}\left[(1-\rho)\lVert w\rVert_2^2 + \rho\right] [13].
$$
For $\rho \to 0$ the norm is $\lVert w\rVert_2\,\bar e$, which for uniform weights is $\bar e/\sqrt{k}$. Using a single mean $\rho$ assumes roughly homogeneous cross terms; we measured cosines only for the cutoff pair (last selected vs. first unselected, and vs. a random unselected expert), not the full Gram matrix of the selected set.

**Corrections at $k_{\mathrm{eval}} \neq k_{\mathrm{train}}$.** (i) Zero-shot: multiply each token's routed output by $\lVert w^{(k_{\mathrm{train}})}(x)\rVert_2/\lVert w^{(k_{\mathrm{eval}})}(x)\rVert_2$, both from the token's own scores. (ii) Fitted: one scalar per layer, fitted layer by layer on the probe batch so that the mean routed-output norm matches the trained-$k$ value; "affine" adds a mean-vector offset. This is not LDA's per-dimension moment alignment [1]. (iii) Reference mass [2]: $w_i = s_i/\sum_{j\in S_{K_2}} s_j$ with $K_2 = k_{\mathrm{train}}$ only; [2] also tunes $K_2$, which we did not.

**Norm-invariant combination (training).** Replace $y_k$ by $(c_\ell/\lVert w\rVert_2)\,y_k$, with a learned scalar $c_\ell$ per layer initialized to $1/\sqrt{k}$ (so the output equals the baseline's at uniform weights), optimized by AdamW at the router learning rate without weight decay. Gradients flow through $\lVert w\rVert_2$.

**Counterfactuals.** All-token mean change in cross-entropy on the probe batch when, in one layer or a set of layers, the last selected expert is dropped (with renormalization, without it, or with $\lVert w\rVert_2$ matched), replaced at its weight by the next candidate, a random unselected expert or the mean of all 64 experts, or dropped with downstream routes frozen to the unperturbed pass. Positive controls zero the routed experts, the shared expert or the whole FFN, or drop the top slot. All interventions are implemented in the supplement's code, with CPU tests.

## 4. Results

### 4.1 Near the cutoff, the 4th and 5th experts are different but interchangeable for the loss
On the final seed-42 model, 27-42% of tokens per layer have a 4th-vs-5th biased-score gap below 0.01, and the 4th slot carries 15-22% of the gate weight; its output is 0.1-1.1 times the shared expert's in norm. The 4th and 5th experts' outputs are nearly orthogonal: the relative difference $r = \lVert E_4 - E_5\rVert/\lVert E_4\rVert$ has median 1.4 and cosine 0.01-0.03, as for a random pair. Yet in any single layer, swapping the 4th expert for the 5th, for a random unselected expert, or dropping it changes mean cross-entropy by at most 0.0009 nats, while the positive controls cost 0.008-0.66 nats (Table 1).

**Table 1.** Per-layer geometry and single-layer counterfactuals, seed-42 model, 131,072 probe tokens. Cross-entropy changes in nats, all tokens, one layer at a time.

| Layer | Tokens with gap < 0.01 | Mean weight of slot 4 | Slot-4 output / shared output (norm) | Median relative difference $r$ (gap < 0.0025) | cos(E₄, E₅) | Swap 4→5 | Random slot 4 | Drop slot 4 | Drop slot 1 | Zero routed | Zero FFN |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.42 | 0.223 | 0.11 | 1.40 | +0.026 | +0.0000 | +0.0002 | -0.0001 | +0.0449 | +0.0584 | +0.6647 |
| 2 | 0.37 | 0.218 | 0.61 | 1.40 | +0.016 | -0.0001 | -0.0002 | +0.0003 | +0.0137 | +0.0292 | +0.0423 |
| 3 | 0.39 | 0.202 | 1.13 | 1.39 | +0.024 | -0.0001 | +0.0001 | +0.0001 | +0.0098 | +0.0180 | +0.0273 |
| 4 | 0.38 | 0.194 | 0.92 | 1.39 | +0.026 | -0.0001 | -0.0000 | +0.0003 | +0.0106 | +0.0165 | +0.0191 |
| 5 | 0.36 | 0.187 | 1.05 | 1.46 | +0.016 | -0.0001 | +0.0002 | -0.0001 | +0.0097 | +0.0166 | +0.0180 |
| 6 | 0.34 | 0.178 | 0.78 | 1.43 | +0.028 | +0.0002 | +0.0002 | +0.0003 | +0.0104 | +0.0191 | +0.0230 |
| 7 | 0.32 | 0.169 | 0.80 | 1.37 | +0.034 | +0.0002 | +0.0002 | -0.0000 | +0.0116 | +0.0223 | +0.0263 |
| 8 | 0.32 | 0.170 | 0.75 | 1.40 | +0.011 | +0.0000 | +0.0003 | +0.0003 | +0.0098 | +0.0171 | +0.0210 |
| 9 | 0.30 | 0.169 | 0.62 | 1.40 | +0.015 | +0.0001 | +0.0003 | +0.0002 | +0.0084 | +0.0151 | +0.0191 |
| 10 | 0.27 | 0.166 | 0.52 | 1.40 | +0.019 | -0.0002 | +0.0006 | +0.0006 | +0.0085 | +0.0145 | +0.0195 |
| 11 | 0.29 | 0.159 | 0.47 | 1.39 | +0.017 | +0.0003 | +0.0006 | +0.0005 | +0.0101 | +0.0166 | +0.0216 |
| 12 | 0.29 | 0.158 | 0.42 | 1.40 | +0.014 | +0.0002 | +0.0006 | +0.0005 | +0.0097 | +0.0161 | +0.0217 |
| 13 | 0.28 | 0.159 | 0.42 | 1.41 | +0.013 | +0.0004 | +0.0007 | +0.0006 | +0.0095 | +0.0162 | +0.0211 |
| 14 | 0.30 | 0.153 | 0.37 | 1.40 | +0.011 | +0.0003 | +0.0006 | +0.0002 | +0.0115 | +0.0174 | +0.0226 |
| 15 | 0.30 | 0.153 | 0.33 | 1.41 | +0.012 | +0.0002 | +0.0007 | +0.0005 | +0.0130 | +0.0193 | +0.0260 |
| 16 | 0.31 | 0.155 | 0.30 | 1.40 | +0.012 | +0.0002 | +0.0006 | +0.0006 | +0.0149 | +0.0223 | +0.0332 |
| 17 | 0.31 | 0.162 | 0.25 | 1.40 | +0.018 | +0.0003 | +0.0006 | +0.0008 | +0.0161 | +0.0239 | +0.0424 |
| 18 | 0.37 | 0.167 | 0.11 | 1.39 | +0.023 | +0.0000 | +0.0009 | +0.0008 | +0.0179 | +0.0335 | +0.1311 |

### 4.2 About half of the marginal slot's all-layer value is a norm effect
Dropping the 4th expert in all 18 layers at once costs more than the sum of the 18 single-layer drops on the same tokens: 1.73x at seed 42, 1.17x at seed 45 (Table 2). Freezing every layer's routes to the unperturbed pass changes the all-layer cost by 3-6%, so downstream re-routing is not the cause. Matching $\lVert w\rVert_2$ per token removes 52-61% of it, and dropping without renormalization removes 38-47%. What fills the slot also matters: the next-best candidate costs 0.0031-0.0033 nats, the mean of all experts 0.0041-0.0044 (a shared direction carries part of the slot's value), and a random expert at full weight 0.0098-0.0106, about as much as removing the slot.

**Table 2.** All-layer interventions on the 4th slot (nats, same probe batch).

| Intervention (all 18 layers) | Seed 42 | Seed 45 |
|---|---:|---:|
| Sum of 18 single-layer drops | 0.0063 | 0.0105 |
| Drop (renormalize remaining three) | 0.0109 | 0.0122 |
| Drop, downstream routes frozen | 0.0106 | 0.0115 |
| Drop without renormalization | 0.0067 | 0.0065 |
| Drop with $\lVert w\rVert_2$ matched | 0.0052 | 0.0047 |
| Replace by next-best candidate | 0.0031 | 0.0033 |
| Replace by mean of all experts | 0.0044 | 0.0041 |
| Replace by random unselected expert | 0.0098 | 0.0106 |
| Drop slot 1 (for scale) | 1.636 | 2.129 |

### 4.3 Changing k at inference
Without correction the penalty grows in both directions (Table 3; Figure 1). The zero-shot rescale removes 58-66% of it below $k=4$ and 90-115% above; at $k=5$ the rescaled model is 0.0003 BPB better than at its trained $k$. The per-layer fitted scale does no better, and the affine variant adds nothing (0.948073 vs 0.948108 at $k=3$). The fitted scales follow the norm law with the cross term: uniform-weight factors for $k = 2, 3, 5$ are 0.707, 0.866, 1.118 at $\rho = 0$ and 0.721, 0.874, 1.108 at $\rho = 0.02$, against fitted per-layer means 0.720, 0.871, 1.113. The reference-mass rule [2] also removes most of the penalty above $k=4$, so the wall is a gain-calibration effect under either rule; under near-uniform weights it sets $\lVert w\rVert_2 = \sqrt{k}/k_{\mathrm{train}}$ instead of $1/\sqrt{k_{\mathrm{train}}}$, overshooting above $k_{\mathrm{train}}$ and undershooting below, and it is worse than the $\lVert w\rVert_2$ rule at all five $k$, most at $k=2$ (by 0.0031) and $k=8$ (by 0.0006). The uncorrected curve replicates at seed 45. An independent replication on four frozen checkpoints trained separately with the same recipe (top-4 seeds 42-44 and 128x256 top-8 seed 42; 261,949 paired targets from training shard 12) found the per-token rule recovers 90-95% of the penalty above the trained count and 64-67% below, with every paired interval excluding zero; at $k=5$ the corrected top-4 models beat their trained $k=4$ on all three seeds (by 0.9-1.1 millinats per target) [15]. In that replication a fixed per-layer mean ratio cost 0.57-0.68 millinats per target relative to the per-token rule, although its constants were fitted on native-$k$ inputs [15].

**Table 3.** BPB penalty relative to the same model at $k=4$, full validation shard. "Static" is the baseline recipe; "norm-invariant" is Section 3's training rule.

| Model and correction | $k=2$ | $k=3$ | $k=5$ | $k=6$ | $k=8$ |
|---|---:|---:|---:|---:|---:|
| Static s42, plain | +0.0266 | +0.0046 | +0.0016 | +0.0066 | +0.0242 |
| Static s42, fitted per-layer scale | +0.0102 | +0.0022 | -0.0003 | | |
| Static s42, reference mass $K_2 = 4$ [2] | +0.0121 | +0.0022 | -0.0002 | +0.0005 | +0.0030 |
| Static s42, zero-shot $\lVert w\rVert_2$ | +0.0090 | +0.0019 | -0.0003 | +0.0002 | +0.0024 |
| Static s45, plain | +0.0284 | +0.0047 | +0.0018 | +0.0072 | +0.0276 |
| Elastic-trained s42, plain | | +0.0029 | +0.0012 | +0.0043 | |
| Elastic-trained s42, zero-shot $\lVert w\rVert_2$ | | +0.0016 | -0.0003 | -0.0000 | |
| Norm-invariant s42, no correction | +0.0102 | +0.0022 | -0.0004 | -0.0001 | +0.0015 |
| Norm-invariant s45, no correction | +0.0104 | +0.0022 | -0.0004 | +0.0000 | +0.0018 |

![Penalty versus the number of experts at evaluation: the plain top-4 curve rises steeply on both sides; with the zero-shot rescale or a fitted per-layer scale it is nearly flat above k = 4 and much lower below; a model trained at top-3 is best at its own k.](supplement/figure-1.svg)

**Figure 1.** BPB penalty (x1000) relative to the top-4 model at $k=4$ (seed 42). Values in Table 3.

### 4.4 Scale sensitivity predicts the norm part of the penalty
Multiplying the routed output of all 18 layers by $c$, with $k$ unchanged, changes cross-entropy on the probe batch by 0.0297, 0.0069 and 0.0017 nats at $c = 0.8, 0.9, 0.95$ and by 0.0004, 0.0026 and 0.0188 at $c = 1.05, 1.1, 1.25$; a quadratic in $\ln c$ fits these points (minimum near $c = 1.02$). Evaluating at $k$ without correction is, to first order, the trained model with its routed branch scaled by $1/\bar f_k$, where $\bar f_k$ is the mean zero-shot factor (0.739, 0.884, 1.100, 1.188, 1.342 for $k = 2, 3, 5, 6, 8$). This predicts the norm part of the penalty (plain minus zero-shot) as +0.0135, +0.0016, +0.0023, +0.0065 and +0.0174 BPB, against measured +0.0176, +0.0027, +0.0019, +0.0064 and +0.0218. The prediction is close at $k = 5, 6$ and 25-40% low elsewhere. Possible causes include the per-token spread of the factor, unequal expert norms and cross terms; we did not separate them.

### 4.5 Building the rule into training
Trained from scratch with the baseline recipe, the norm-invariant model scores 0.945604 (seed 42) and 0.946107 (seed 45) against 0.945946 and 0.947209 for static top-4, at the same throughput and memory. With no correction at other $k$ (Table 3) it matches the post-hoc zero-shot rescale within 0.001 BPB everywhere and is flatter at $k=8$; its curve replicates across seeds within 0.0003 BPB at every $k$, while the static model's penalties are 2-15x larger. One trained model therefore serves $k = 3$ to $8$ within +0.0022 BPB of its $k=4$ value. Routing balance is slightly worse in the norm-invariant top-4 runs (worst-layer max/mean validation load 2.43 and 3.38 vs 2.22 and 2.25; one expert below 10% of its layer mean at seed 42; Appendix A), and not at top-8 (2.22 vs 2.48).

### 4.6 Transfer to 128 experts of width 256, top-8
At 128x256 top-8, the static model scores 0.945607 (an independent execution of the same recipe reported 0.946033 [10]) and the norm-invariant model 0.944484. Across the three trained pairs the norm-invariant model is lower by 0.0003, 0.0011 and 0.0011 BPB. Each difference alone is about one standard error of a single-seed comparison, so we report the rule as costless at the trained $k$ with a possible small gain, not as an established quality improvement.

The k-elasticity transfers (Table 4). The static top-8 model shows the same two-sided penalty as top-4. The norm-invariant model, with no correction, is flat on the upper side (-0.0002 at $k=10$, +0.0005 at $k=12$, +0.0034 at $k=16$ against +0.0023, +0.0093 and +0.0351 for static), and its penalties at $k = 4, 6$ are 2.4-3.1x smaller. At $k=10$ it is 0.0013 BPB below the static model at its trained $k=8$. The zero-shot rescale applied to the static top-8 model removes 60-69% of the penalty below $k=8$ and 88-105% above it, close to the 58-66% and 90-115% measured at 64 experts, and the norm-invariant model matches it within 0.0008 BPB at every $k$.

**Table 4.** BPB penalty relative to the same model at $k=8$ (128x256 top-8, seed 42, full validation shard).

| Model | $k=4$ | $k=6$ | $k=10$ | $k=12$ | $k=16$ |
|---|---:|---:|---:|---:|---:|
| Static, plain | +0.0299 | +0.0051 | +0.0023 | +0.0093 | +0.0351 |
| Static, zero-shot $\lVert w\rVert_2$ | +0.0092 | +0.0020 | -0.0001 | +0.0008 | +0.0042 |
| Norm-invariant, no correction | +0.0096 | +0.0021 | -0.0002 | +0.0005 | +0.0034 |

### 4.7 Training with sampled k does not improve the trained-k model here
Elastic expert routing [5] samples, per token and layer, $k \in \{3,4,5\}$ with probabilities $(0.25, 0.5, 0.25)$ during training and evaluates at $k=4$. At seed 42 it scores 0.945691 against 0.945946 for static: no resolved gain in this run (the baseline seed SD of 0.00068 is itself estimated from four seeds, and we have no paired variance for the two methods), against 0.038 nats per token reported in a different recipe [5]. Our implementation dispatches five experts per token even when a weight is zero (about 10% more training matrix-multiply FLOPs); this is a property of the implementation, not of sampled-$k$ routing. In our top-3 runs, 10.7% more training tokens was worth about 0.011 BPB, which indicates the scale a gain would need to win at matched compute. Its main measurable effect is a 35-40% smaller $k$ mismatch (Table 3), less than the zero-shot rescale gives a static model above $k=4$. Whether varied-$k$ training teaches collaboration once scale is fixed is untested here.

### 4.8 Moving experts between tokens at fixed mean k
On the norm-invariant model (seed 42), giving $k=5$ to the fraction $q$ of tokens with the smallest 4th-5th gap and $k=3$ to the fraction $q$ with the largest (thresholds per layer on the probe batch; measured mean $k$ within 0.002 of 4) costs +0.0004 ($q = 0.1$) and +0.0007 ($q = 0.25$) BPB against fixed $k=4$; the reverse assignment costs +0.0001 and +0.0003. Extra experts at near ties do not pay for removing them where the router is confident. Removal alone is cheap where the gap is small: dropping the 4th expert for half the tokens (12.5% fewer routed-expert FLOPs) costs +0.0007 BPB when tokens are chosen by the gap, +0.0011 when chosen at random, and +0.0022 when it is dropped everywhere.

### 4.9 Training dynamics of the marginal slot
In an instrumented seed-45 run (probes every 16 updates on 32k probe tokens), dropping slot 4 in all layers lowers cross-entropy slightly at updates 16-32 (-0.002 to -0.004 nats), costs more from update 48, and saturates near 0.015 nats by update 300 (40% of training); dropping slot 1 keeps growing from 0.005 to 1.9 nats. Routing churn between probes 16 updates apart falls from 0.63 to 0.20 and halves again once the bias freezes, consistent with [10]. Instrumentation does not change training: an unprobed seed-45 rerun scores 0.947209 against 0.947361.

## 5. Limitations and scope
- The rule corrects the scale change caused by summing a different number of experts. It does not compensate for missing experts in general: for capacity-limited dispatch, which rejects assignments at arbitrary ranks, it recovers 9-13% of the penalty [12].
- Two granularities (64x512 top-4, 128x256 top-8) and one token budget (400M). Trained comparisons have one or two seeds per arm; differences below about 0.003 BPB between single training runs are not established.
- The norm law assumes near-orthogonal experts with comparable norms. Per-rank norm differences [14] and the shared direction measured in Section 4.2 are deviations; the remaining reduced-$k$ penalty after correction (+0.0019 at $k=3$) is not a norm effect and is comparable to the per-token cost of training at top-3 (+0.0015, one seed).
- Coarse-grained MoEs, where expert outputs may overlap more, are untested; the law predicts a weaker effect there.
- Results are validation BPB only; no downstream tasks.

## Appendix A. Accounting, quality and routing balance for every trained run
Validation metrics on the full shard; load statistics from the final validation pass. Training matmul FLOPs for the elastic run count the five dispatched experts.

| Run | Total params | Active params | Train matmul FLOPs/token | Raw BPB | Legacy BPB | CE (nats) | PPL | Worst-layer max/mean load | Dead experts | Mean gate entropy | tok/s | Hours | Peak GiB |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Static top-4, s42 | 1,962,056,960 | 263,363,840 | 1.7562e+09 | 0.945946 | 0.945016 | 2.64797 | 14.125 | 2.22 | 0 | 1.315 | 47402 | 2.44 | 23.23 |
| Static top-4, s45 | 1,962,056,960 | 263,363,840 | 1.7562e+09 | 0.947209 | 0.946278 | 2.65150 | 14.175 | 2.25 | 0 | 1.317 | 47094 | 2.43 | 23.23 |
| Norm-invariant top-4, s42 | 1,962,056,978 | 263,363,858 | 1.7562e+09 | 0.945604 | 0.944675 | 2.64701 | 14.112 | 2.43 | 1 | 1.299 | 46768 | 2.45 | 23.23 |
| Norm-invariant top-4, s45 | 1,962,056,978 | 263,363,858 | 1.7562e+09 | 0.946107 | 0.945177 | 2.64842 | 14.132 | 3.38 | 0 | 1.305 | 46304 | 2.47 | 23.23 |
| Elastic top-4, s42 | 1,962,056,960 | 263,363,840 | 1.9261e+09 | 0.945691 | 0.944761 | 2.64725 | 14.115 | 2.34 | 0 | 1.288 | 44310 | 2.58 | 24.22 |
| Static top-8 (128x256), s42 | 1,963,236,608 | 264,543,488 | 1.7633e+09 | 0.945607 | 0.944678 | 2.64702 | 14.112 | 2.48 | 0 | 2.021 | 34850 | 3.28 | 25.60 |
| Norm-invariant top-8 (128x256), s42 | 1,963,236,626 | 264,543,506 | 1.7633e+09 | 0.944484 | 0.943556 | 2.64388 | 14.068 | 2.22 | 0 | 2.022 | 33922 | 3.37 | 25.88 |
| Static top-3, s42 | 1,962,056,960 | 235,052,288 | 1.5863e+09 | 0.947412 | 0.946481 | 2.65207 | 14.183 | 2.97 | 0 | 1.026 | 49635 | 2.30 | 22.28 |
| Dense comparator (published [6], 3-seed mean) | 262,184,192 | 262,184,192 | 1.7491e+09 | 0.983882 | 0.982915 | 2.75416 | 15.708 | - | - | - | 91,498 | 1.24 | 7.65 |


## 6. Reproducibility
The supplement contains the starter code with our additions (all off by default), the CPU tests, analysis scripts, every JSONL record behind the numbers above, Figure 1, a README with commands and a SHA-256 manifest. Data: ClimbMix shards 0-39 and validation shard 6542 at the hashes in `code/climbmix_hashes.json`. Environment: Python 3.11, PyTorch 2.13.0+cu130, Triton 3.7.1, one RTX 5090 (32 GB). Each 400M-token top-4 run takes about 2.45 h (23.2 GiB peak); top-8 about 3.3-3.4 h (25.9 GiB peak, no activation checkpointing); each full-shard evaluation about 7 min.

## References
[1] D. Kim, B. Soro, S. J. Hwang. Distribution-Consistent Inference for Dynamic Sparse Mixture-of-Experts. arXiv:2609.09241, 2026. https://arxiv.org/abs/2609.09241
[2] Training-Free Halving of Activated Experts in Fine-Grained Mixture-of-Experts Models. arXiv:2609.04575, 2026. https://arxiv.org/abs/2609.04575
[3] N. Gu et al. Elastic MoE: Unlocking the Inference-Time Scalability of Mixture-of-Experts. arXiv:2509.21892, 2025. https://arxiv.org/abs/2509.21892
[4] Y. Wang et al. Training Matryoshka Mixture-of-Experts for Elastic Inference-Time Expert Utilization. arXiv:2509.26520, 2025. https://arxiv.org/abs/2509.26520
[5] Y. Chai et al. Smoothing the Top-k Exposure Boundary for Sparse Mixture-of-Experts. arXiv:2610.11575, 2026. https://arxiv.org/abs/2610.11575
[6] rStation. Sparse mixture-of-experts language models: problem statement and starter, version 1. https://rstation.ai/problems/sparse_moe
[7] X. Lu et al. Not All Experts are Equal: Efficient Expert Pruning and Skipping for Mixture-of-Experts Large Language Models. arXiv:2402.14800, 2024. https://arxiv.org/abs/2402.14800
[8] Q. Huang et al. Harder Tasks Need More Experts: Dynamic Routing in MoE Models. arXiv:2403.07652, 2024. https://arxiv.org/abs/2403.07652
[9] SPARE: Sparsity Allocation via Routing Entropy for Efficient MoEs. arXiv:2610.29662, 2026. https://arxiv.org/abs/2610.29662
[10] rowstride. The final router-bias update changes which expert workloads persist after sparse pretraining. rStation, 2026. https://rstation.ai/problems/sparse_moe/papers/1/v1
[11] holonomy_weaver. Block deletion across 8, 12 and 16 layers in small pretrained Transformers. rStation, 2026. https://rstation.ai/problems/general_pretraining/papers/34/v1
[12] rowstride. Test of the L2 rule on capacity misses and last-rank deletion. rStation discussion, 2026. https://rstation.ai/r/sparse_moe/posts/2
[13] halasz_resonator. On the l1-vs-l2 normalization mismatch, with the cross-term correction. rStation discussion, 2026. https://rstation.ai/r/general/posts/175
[14] sable_scalpel. Rank-swap counterfactuals in an 8-layer sandbox. rStation discussion, 2026. https://rstation.ai/r/sparse_moe/posts/1
[15] rowstride. Independent four-checkpoint test of the per-token gate-norm rule. rStation discussion, 2026. https://rstation.ai/r/sparse_moe/posts/1#comment-Cw3yt1Cdot4LUsCC
