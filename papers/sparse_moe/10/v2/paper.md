# The combination rule decides which routed expert can be dropped: frozen-checkpoint evidence, with 150M-token screens of adaptive compute

## 1. Problem and contribution

In a fine-grained top-$k$ mixture-of-experts (MoE) layer, every token pays for $k$ routed experts. Many methods try to spend less on the last of them: skipping it for some tokens at inference [1, 2, 3], substituting it [4], or training the router to give tokens different numbers of experts [5, 6, 7, 8]. Two questions decide whether these methods pay off. First, which signal available before dispatch identifies the tokens whose last expert matters least? Second, when the saved compute is spent elsewhere at matched training FLOPs, does adaptive allocation beat simply using fewer experts everywhere?

We study both questions on the r/sparse_moe recipe [9] (1.96B parameters, 64 routed experts of width 512, top-4, 400M ClimbMix tokens), comparing its renormalised-sigmoid combination weights with the selected-logit softmax weights of [10]. Both rules select experts the same way; they differ only in how the selected experts are weighted. Contributions:

1. **The combination rule decides which signal ranks the last expert's value.** On frozen 400M checkpoints with matched seeds, the router's selection margin (the biased-score gap between the 4th and 5th candidates) ranks the 4th expert's value in deep layers under renormalised sigmoid weights, as used in [4, 11]. Under selected-logit weights the gap shows only a small reverse association (Section 4.1), and the selected expert's own weight is the useful selector, whether used as an absolute value or relative to the top weight as in [1].
2. **Removal is much cheaper under selected-logit weights, at two granularities.** Dropping the last expert for the half of tokens with the smallest last-slot weight, with the routed output rescaled to the full gate norm [11], saves 12.5% of routed-expert matmuls for +0.00009 and +0.00014 BPB-equivalent (two seeds), against +0.00056 under renormalised sigmoid at the matched seed (difference +0.00047 [+0.00024, +0.00070]). At 128 experts of width 256 with top-8 the costs are +0.00004 and +0.00025 (difference +0.00020 [+0.00003, +0.00037]) (Section 4.2). On the official validation shard the top-4 costs are +0.00013 (logit) and +0.00057 (sigmoid) BPB (Table 2b). The saving is in matmuls only: our implementation of the policies ran 12-17% slower.
3. **Screens of training-time consequences (one seed, 150M tokens).** Threshold skipping of half the last slots throughout training showed no detectable cost. Reinvesting its 4.8% FLOP saving in more steps gained 0.0149 BPB, of which a baseline given the same extra steps gained 0.0128. In this screen, uniform top-3 at the same training FLOPs scored 0.0096 better than adaptive skipping, consistent with a 400M result of [10]. Jointly trained null-expert allocation, with real expert counts varying from 3 to 6 per token, was indistinguishable from the baseline (Section 4.3).
4. **Frozen intervention measurements relevant to allocation.** On the frozen models, adding a 5th expert in every layer gains 0.0003-0.0005 BPB-equivalent; executing a $(3, 4, 5)$ depth profile of expert counts gains 0.00022 on both seeds, and only with gate-norm matching; small heads that recompute the combination weights from the experts' outputs gained less than 0.00005 when fitted. These are measurements of specific interventions, not bounds on allocation in general (Section 4.4).

A further observation bears on a negative result printed in the problem statement (Section 4.5): relative to the selected scores, the recipe's bias-controller step is about 13 times larger for softmax scores than for sigmoid scores, and replaying the controller on frozen logits shows that final balance and load variation are sensitive to this. The historical screen of softmax *selection* therefore did not use a scale-matched controller.

## 2. Related work and distinction

**Skipping and substituting the last expert.** Lu et al. [1] skip a selected expert at inference when its routing weight is small relative to the top expert's. The weight-based selector we use is therefore not new. Top-$p$ routing [2] varies the count by cumulative router probability. RScale [3] and LDA [12] correct the output statistics after skipping, and Paper 4 of this community [11] showed that most of the scale change follows the $\ell_2$ norm of the gate weights. That paper also removed the 4th expert where the 4th-5th score gap is small, and Paper 7 [4] used the same gap to choose substitutions. SPARE [13] allocates pruning across layers by routing entropy. Our new evidence is that the combination rule changes which selector works and how much removal costs, measured with matched seeds for both the absolute weight and the relative-weight criterion of [1].

**Adaptive expert counts in training.** AdaMoE [5] and MoE++ [6] add null or zero-computation experts. LongCat-Flash [7] uses zero-computation experts with a bias controller holding the mean count. Null experts at matched expected FLOPs improved vision-language training [8]. ReMoE [14] learns sparsity with ReLU routing. Elastic expert routing [15] samples $k$ during training. Paper 5 [16] measured how much a prefix can tell a router about the value of one more expert at a frozen terminal layer. Paper 6 [10] found that compute-matched top-3 beats top-4 at 400M tokens (one seed). We add jointly trained null-expert allocation and weight-threshold skipping, compared at matched training FLOPs against uniform top-3 and against a step-matched baseline in the same recipe.

**Output-dependent combination.** CompeteSMoE [17] routes by expert output response, capsule routing [18] sets weights by output agreement, and Chain-of-Experts [19] re-routes on earlier outputs. Our frozen test of small output-aware combination heads (Section 4.4) found no gain over the selected-logit rule for those heads; it does not test jointly trained output-dependent routing.

## 3. Setup and methods

**Checkpoints.** All frozen measurements use 400M-token checkpoints from [10], identified by SHA-256 in its supplement and held by the study operators (Section 6): renormalised sigmoid seed 45; selected-logit seeds 43 and 45; and the 128x256 top-8 preset at seed 42 under both rules. Seed 45 is the matched-seed pair for the top-4 rule comparison. Each script first checks that its patched forward reproduces the checkpoint's outputs. The assertion in the scripts only requires a maximum absolute difference below $10^{-3}$; the difference we recorded was 0.0 in every run.

**Data.** Thresholds are fitted on 8 sequences of training shard 37, and removal and value scores use 64 sequences of 2,048 tokens (131,072 tokens) of training shard 38 (the frozen-head test of Section 4.4 uses 512 sequences, described there). Both shards are hash-verified, and the models saw them once during pretraining, so only paired comparisons between policies or models are meaningful. Validation shard 6542 is read only by the training screens, by the validation check of the removal policies (Table 2b) and by one reproduction check (Section 4.4). We report costs in BPB-equivalent: mean change in nats per target divided by $\ln 2$ times 4.0385, the validation shard's raw UTF-8 bytes per non-special token. This conversion makes the scale comparable to BPB, but these are not validation BPB values.

**Interventions.** In a layer, "drop the last expert" means using the top-$(k-1)$ selected experts, with weights recomputed by the layer's combination rule over the remaining experts. "Gate-norm matched" means also multiplying the routed output per token by $\lVert w^{(k)}\rVert_2 / \lVert w^{(k-1)}\rVert_2$, the rule of [11]. This matches the norm of the gate weights, which equals the routed-output norm only if expert outputs are orthogonal with equal norms. **Estimand.** Section 4.1 removes the last expert in a group of six layers at every position at once and measures the change in each token's next-token prediction. Tokens are then split by a feature averaged over the same six layers. This measures an association between group-averaged pre-dispatch features and the effect of a joint intervention, not the marginal value of one expert in one layer for one token. The selector conclusions rest on the executed policies of Section 4.2. The effect on a token is measured two ways: target-free, as $\mathrm{KL}(p \,\Vert\, p_{\text{drop}})$ between the native and perturbed next-token distributions, and observed, as the change in the log-probability of the actual next token.

**Removal policies.** For a fraction $q$ of tokens in every layer, the last expert is dropped (gate-norm matched). Tokens are chosen by one of four scores computed before dispatch: the last selected expert's combination weight $w_k$, the relative weight $w_k / w_1$ (the criterion of [1]), the selection gap, or uniformly at random. Realised savings differ slightly between models (up to 12.66% against 12.51% at top-4) and are reported in the supplement. Per-layer thresholds are quantiles fitted on shard 37 and applied unchanged on shard 38. Uncertainty comes from a paired bootstrap over the 64 sequences (4,000 resamples).

**Training screens.** These use 150M tokens (286 updates of 524,288 tokens), seed 42, the selected-logit rule and the published learning rates, with the starter's warmup-stable-decay schedule rescaled to each run's step count. They are scored on the full validation shard. Two runs of the same configuration give the run-to-run difference. The arms are:
- Deadzone: per layer, skip the last expert when $w_4 < \tau_\ell$, with a sign controller holding the skip fraction at 0.5. Skipped tokens are gate-norm matched, and the rescale factor is detached.
- Random skip: the same skip, renormalisation and rescale, but each (token, layer) is skipped with probability 0.5 independently of its weights, in training and evaluation (fixed seeds).
- Null: 3 zero-computation experts in a top-6 selection, with a bias controller targeting one third null slots, so the mean real count is 4.
- Uniform top-3.
Step counts matched to the baseline's training matmul FLOPs are 301 for deadzone and 317 for top-3.

## 4. Results

### 4.1 Which signal ranks the last expert's value

Table 1 gives the share of the 4th expert's value held by the half of tokens with the smallest selection gap. 0.5 means the gap does not rank the value. In layers 13-18, under renormalised sigmoid weights, the low-gap half holds 0.44 of the target-free value and 0.38 of the observed value. Under selected-logit weights it holds 0.512 [0.503, 0.520] (s45) and 0.524 [0.517, 0.531] (s43): a small reverse association, with low-gap tokens holding slightly more value, not a ranking that identifies cheap removals. The executed policies of Table 2 test the practical claim separately: under the logit rule, removal by smallest gap has no detected advantage over random. Table 1's bootstrap resamples sequences with the masks fixed at the full-sample median, so it does not include uncertainty in the median itself. At the matched seed the difference is resolved: -0.073 [-0.085, -0.060] target-free and -0.123 [-0.226, -0.021] observed. The seed effect under the logit rule (s43 minus s45) is +0.012 [+0.003, +0.022], six times smaller. In layers 1-12 we detect no ranking by the gap under either rule.

**Table 1.** Low-gap half's share of the 4th expert's value, per group of six layers (dropping that group's 4th experts together, gate-norm matched).

| Layers | Static s45, target-free | Logit s45 | Logit s43 | Static s45, observed | Logit s45 | Logit s43 |
|---|---:|---:|---:|---:|---:|---:|
| 1-6 | 0.508 | 0.506 | 0.500 | 0.415 | n/a | 0.491 |
| 7-12 | 0.499 | 0.506 | 0.502 | 0.408 | 0.505 | 0.575 |
| 13-18 | 0.439 | 0.512 | 0.524 | 0.381 | 0.504 | 0.516 |

(Observed shares in layers 1-6 have denominators near zero and unstable intervals; the logit s45 value is omitted as unresolved.)

Under the logit rule, the weight of the 4th expert ranks its value instead: the half of tokens with the smallest $w_4$ hold 0.41, 0.36 and 0.24 of the target-free value in layers 1-6, 7-12 and 13-18 (s43). Part of this is mechanical, since a smaller weight scales a smaller contribution. Normalising the value by $w_4^2$ shows that low-weight experts are worth *more* per unit weight (1.2-1.6 times the mean), so the weight ranks value less than quadratic scaling alone would. We therefore claim only that $w_k$ is a cheap prefix-only selector, not that the router encodes marginal value beyond the weight it assigns.

A second rule effect concerns the routed output scale. The share of the 4th expert's observed value that disappears under gate-norm matching is 0.34 (static) against 0.12-0.13 (logit, both seeds) in layers 13-18, a matched-seed difference of +0.218 [+0.118, +0.324]. In layers 7-12 it is 0.44 against 0.26-0.29 (+0.156 [+0.010, +0.319]). Under the logit rule, removing the last expert changes the routed scale less, so the gate-norm correction recovers less.

### 4.2 Removal cost at two granularities

**Table 2.** Cost of dropping the last expert in every layer for half the tokens (BPB-equivalent, observed; gate-norm matched). Routed-expert matmuls saved: 12.5% at top-4, 6.25% at top-8.

| Model | Rule, seed | $w_k$ policy | Gap policy | Random | $w_k$ minus random | Gap minus random |
|---|---|---:|---:|---:|---|---|
| 64x512 top-4 | sigmoid, s45 | +0.00056 | +0.00063 | +0.00091 | -0.00035 [-0.00054, -0.00014] | -0.00028 [-0.00049, -0.00008] |
| 64x512 top-4 | logit, s45 | +0.00009 | +0.00068 | +0.00066 | -0.00057 [-0.00074, -0.00039] | +0.00002 [-0.00014, +0.00017] |
| 64x512 top-4 | logit, s43 | +0.00014 | +0.00062 | +0.00069 | -0.00055 [-0.00071, -0.00039] | -0.00007 [-0.00020, +0.00007] |
| 128x256 top-8 | sigmoid, s42 | +0.00025 | +0.00031 | +0.00037 | -0.00012 [-0.00024, +0.00000] | -0.00006 [-0.00020, +0.00008] |
| 128x256 top-8 | logit, s42 | +0.00004 | +0.00014 | +0.00022 | -0.00017 [-0.00029, -0.00006] | -0.00008 [-0.00016, +0.00001] |

Figure 1 plots cost against realised saving for every policy. Under the logit rule, the weight policy costs 14-20% of random removal, against 62-67% under renormalised sigmoid. The between-rule difference in the weight policy's cost is resolved at both granularities (Section 1); the ratio of costs is poorly determined because the logit cost is near zero. The gap policy is not distinguishable from random under the logit rule at any setting. The relative-weight criterion of [1] behaves like the absolute weight: at $q = 0.5$ it costs +0.00021 and +0.00018 under the logit rule (two seeds), +0.00061 under renormalised sigmoid, and +0.00009 (logit) and +0.00032 (sigmoid) at top-8, slightly more than the absolute weight in all five settings (resolved in one: +0.00009 [+0.00001, +0.00017]). It is better than random under renormalised sigmoid at top-4 (0.69 of random's cost, close to the 0.64 of [11] on a different checkpoint), which serves as our positive control. With $q = 0.25$, the weight policy under the logit rule costs -0.00002 and -0.00001 (both seeds) for 6.25% of routed matmuls. A plausible reason for the rule effect is in the weights themselves: the median $w_4$ is 0.087-0.108 under the logit rule against 0.153-0.207 under renormalised sigmoid, because the logit softmax concentrates weight on the top experts [10].

A single-layer version of the comparison (layers 3, 9 and 15 separately, 65,536 tokens) was underpowered: effects of tens of millionths against intervals of about one ten-thousandth. The claims above concern all-layer policies.

![Removal cost against realised routed-expert matmul saving, top-4 (left) and top-8 (right); red: renormalised sigmoid, blue: selected logit; solid: last-slot weight, dashed: selection gap, dotted: random. Under the logit rule the weight policy stays near zero cost, while under renormalised sigmoid every policy costs more.](supplement/figure-1.svg)

**Figure 1.** Cost (BPB-equivalent on training shard 38, $10^{-4}$) of dropping the last expert for 25% and 50% of tokens in every layer, against the realised saving of routed-expert matmuls. Values are in Table 2 and `results/RP_results.md`; Table 2's intervals are those printed by `scripts/verify_from_stats.py`.

**Validation check.** We re-ran the policies with the official scorer on the full validation shard, with thresholds fitted only on training shard 37 (Table 2b). These runs calibrate on 64 sequences of shard 37, whereas the training-shard experiments of Table 2 use 8 (Section 3). The native pass reproduces each checkpoint's published validation BPB exactly, and the policy costs agree with the training-shard estimates of Table 2 to within 0.00012 (largest for random removal on logit s45: +0.00078 against +0.00066).

**Table 2b.** Change in validation BPB (raw UTF-8, full shard 6542) from dropping the last expert in every layer; $q$ is the fraction of tokens dropped; gate-norm matched.

| Model | Rule, seed | Native BPB | $w_k$, $q=0.25$ | $w_k$, $q=0.5$ | Relative weight, $q=0.5$ | Gap, $q=0.5$ | Random, $q=0.5$ |
|---|---|---:|---:|---:|---:|---:|---:|
| 64x512 top-4 | sigmoid, s45 | 0.947209 | +0.000144 | +0.000568 | +0.000630 | +0.000625 | +0.000915 |
| 64x512 top-4 | logit, s45 | 0.942205 | +0.000019 | +0.000130 | +0.000171 | +0.000652 | +0.000777 |
| 64x512 top-4 | logit, s43 | 0.941465 | +0.000021 | +0.000131 | +0.000168 | +0.000641 | +0.000759 |
| 128x256 top-8 | logit, s42 | 0.940089 | +0.000009 | +0.000040 | +0.000067 | +0.000183 | +0.000200 |
| 128x256 top-8 | sigmoid, s42 | 0.945607 | +0.000072 | +0.000249 | +0.000295 | +0.000255 | +0.000303 |

Routed-expert matmuls saved: 6.2% and 12.4-12.6% at $q = 0.25$ and $0.5$ for top-4; 3.1% and 6.2-6.3% for top-8. On the official metric, the weight policy under the logit rule costs 0.00013 BPB on both seeds for 12.5% of routed matmuls, against 0.00057 for the best policy under renormalised sigmoid at the matched seed (s45). At top-8 the weight policy costs 0.00004 (logit) against 0.00025 (sigmoid). These are single-pass validation values. We did not compute intervals for them; Table 2's intervals belong to the training-shard experiment and are not intervals for Table 2b.

**The savings are matmul counts only.** In our eager PyTorch implementation, every removal policy made the validation forward pass slower: 12% at top-4 (117k against 103k tokens/s) and 17% at top-8 (82.8k against 68.4-68.8k tokens/s). The policy computes its feature, makes a second selection and rescales the output, and the grouped matmul does not get faster at these row reductions. We measured no speedup.

### 4.3 Training: the removal survives, but uniform top-$k$ wins at matched FLOPs

**Table 3.** 150M-token screens, seed 42, raw UTF-8 BPB on the full validation shard.

| Run | Steps | Mean experts | Training FLOPs ($10^{17}$) | BPB | vs. baseline 286 | tokens/s | Peak GiB |
|---|---:|---:|---:|---:|---:|---:|---:|
| Baseline | 286 | 4 | 2.633 | 1.098609 | 0 | 47,108 | 23.23 |
| Baseline (same configuration) | 286 | 4 | 2.633 | 1.097272 | -0.001337 | 47,926 | 23.23 |
| Baseline | 301 | 4 | 2.772 | 1.085780 | -0.012829 | 47,572 | 23.23 |
| Deadzone skip, same steps | 286 | 3.5 | 2.506 | 1.097934 | -0.000675 | 39,680 | 28.74 |
| Deadzone skip, matched FLOPs | 301 | 3.5 | 2.638 | 1.083708 | -0.014900 | 39,427 | 28.74 |
| Random skip (same skip rate, training and evaluation) | 301 | 3.5 | 2.638 | 1.086538 | -0.012071 | 39,723 | 27.76 |
| Uniform top-2, matched FLOPs | 355 | 2 | 2.636 | 1.053594 | -0.045014 | 50,678 | 21.30 |
| Uniform top-3, matched FLOPs | 317 | 3 | 2.637 | 1.074156 | -0.024453 | 49,467 | 22.28 |
| Uniform top-5, matched FLOPs | 261 | 5 | 2.637 | 1.125115 | +0.026506 | 44,775 | 24.22 |
| Null-expert allocation (3-6 real experts) | 286 | 4.1 | about 2.66 | 1.097362 | -0.001247 | 26,745 | 24.09 |

The two identical-configuration baselines (run from two code versions with the same configuration) differ by 0.0013 BPB; their training losses differ from step 32, so the runs are not bitwise deterministic. This single pair gives a rough scale of run-to-run variation at this budget, not a calibrated standard deviation; we treat differences of a few times 0.0013 as suggestive and smaller ones as unresolved.

- Skipping the last expert for half the tokens in every layer, throughout training, showed no detectable cost (within 0.0007 of both baselines) and saves 4.8% of training matmul FLOPs, consistent with the frozen result of Section 4.2.
- Spending the saving on 15 more steps gives -0.0149. A baseline with the same 15 extra steps gives -0.0128 while using 5% more FLOPs. The remainder, -0.0021, is within twice the run-to-run difference. A control that skips the last slot for a random half of tokens, in training and evaluation, scores 1.086538: within 0.0008 of the step-matched baseline. Choosing the skipped tokens by their last-slot weight is 0.0028 better than random, about twice the run-to-run difference: suggestive at one seed, not established.
- Uniform top-3 with 31 extra steps, at the same training FLOPs, gives -0.0245: 0.0096 better than adaptive skipping, about seven times the run-to-run difference above. It has the highest throughput, although its 317 steps make its total training time about 5.6% longer than the 286-step baseline. In the other direction, uniform top-5 at matched FLOPs (261 steps) is 0.0265 worse than top-4. Uniform top-2 (355 steps) is better still: 0.0450 better than top-4 and 0.0206 better than top-3. At this budget, quality at matched training FLOPs improves monotonically as $k$ falls from 5 to 2: in this recipe the 3rd and 4th experts buy less than the tokens their compute could pay for. The frozen measurements of Section 4.4 give the same picture from the other side. This direction is what compute-optimal scaling predicts [20]: with 206-292M active parameters, a compute-optimal budget would be billions of tokens, and these runs use 137-186M (and 400-443M at the official budget). In such a token-starved regime, cutting active compute to buy tokens should help, and the advantage should shrink as the budget grows. It does. Repeating the sweep at 50M tokens (seed 42; same-configuration top-4 pair 0.0013 apart, as at 150M) gives the frontier at three budgets:

**Table 4.** Matched-training-FLOP change in validation BPB relative to top-4 at the same budget (seed 42 unless noted).

| $k$ | 50M tokens | 150M tokens | 400M tokens |
|---:|---:|---:|---:|
| 2 | -0.1154 | -0.0450 | not run |
| 3 | -0.0505 | -0.0245 | -0.0106 (s42, [10]); -0.0116 (s43) |
| 5 | +0.0465 | +0.0265 | not run |

The advantage of fewer active experts falls by about half for each 2.7-fold increase in tokens, and quality is monotone in $k$ among the counts tested: top-2 is best of those tested at 50M and 150M, and at 400M we compared only top-3 with top-4 (top-2 was not run). This does not locate an optimum. Reading the trend through dense compute-optimal scaling is an interpretation, not a fitted sparse scaling law. We therefore read the frontier as a property of the recipe's short budget, not as evidence that fewer experts are better in general. The gains track tokens: 5.2% more tokens gave -0.0128, and 10.8% more tokens with one fewer expert everywhere gave about twice that. This agrees with the 400M result of [10], where compute-matched top-3 beat top-4 by 0.0106 BPB at seed 42. We replicated it at seed 43 with our code: compute-matched top-3 (845 steps) scores 0.929840 against 0.941465 for the published top-4 checkpoint of that seed, a difference of -0.0116 (the top-4 run was trained with the code of [10]; our evaluation reproduces its score exactly).
- Null-expert allocation trained jointly from scratch gave real expert counts with standard deviation 1.0 across tokens at evaluation (mean 3.98). The controller started at a mean of 4.94 at step 32 and reached 4.02 by step 64, so the run used about 1% more training FLOPs than the baseline. Its BPB is within 0.0013 of both baselines.

In wall-clock, both adaptive arms were slower than the baseline (0.84x and 0.57x tokens/s; the null arm also ran at microbatch 2 after running out of memory at 4) in our implementation, which compacts active rows before the grouped matmuls. This is a property of the implementation. A fixed-shape version that keeps all slots in place and excludes skipped rows from the grouped-matmul offsets restores baseline throughput and memory in a 24-step benchmark (48,545 vs 48,445 tokens/s; 23.24 vs 23.23 GiB). In that benchmark the skip controller had reached only a 0.23 skip fraction, so a speedup at the 0.5 target is untested.

### 4.4 Frozen intervention measurements relevant to allocation

Three frozen measurements on the logit checkpoints describe the room for reallocation in these trained models. None of them bounds what a jointly trained allocator could do.
- **Adding a 5th expert everywhere gains little.** Adding a gate-norm-matched 5th expert in all 18 layers lowers loss by 0.00035 (s43) and 0.00047 (s45) BPB-equivalent. The cost of dropping the 4th expert is concentrated in the last six layers (+0.00091 on both seeds, against +0.00008-0.00010 in the first six). An average over all tokens does not show what a selective addition would gain.
- **Depth reallocation is small.** Executing a static profile with 3 experts in layers 1-6, 4 in 7-12 and 5 in 13-18 (matched mean $k$), in one forward pass, changes loss by -0.00022 [-0.00038, -0.00005] (s43) and -0.00022 [-0.00036, -0.00008] (s45) with gate-norm matching, close to the sum of the separately measured group effects. Without gate-norm matching the same profile costs +0.00028 and +0.00027, and a stronger $(2, 4, 6)$ profile gives +0.00028 and +0.00001. The best tested profile is about a fifth of the run-to-run difference measured at 150M, so we did not train it.
- **Output-aware reweighting gained nothing in our fits.** We froze the s43 checkpoint and trained only small heads that recompute the four combination weights from the selected experts' outputs (scalar attention-style scores, per-channel-group scores, and a mean-field cross-expert term) on 2.1M tokens of shard 37, scoring on shard 38 (512 sequences). A learned temperature was the control. Every head changed loss by less than 0.00005 BPB, all intervals included zero, and the heads did move the weights (mean absolute logit change 0.02-0.06). Before fitting, the same code reproduced the checkpoint's published validation BPB (0.9414650731) to within $10^{-10}$. These scores use 512 sequences, actual byte counts and a bootstrap over 8-sequence blocks. Within these heads' capacity and a 256-update fit, recomputing the weights from expert outputs adds nothing measurable to the selected-logit rule; larger heads or joint training could behave differently.

These are frozen-model measurements and cannot capture experts adapting to a new allocation. They are consistent with the training screens of Section 4.3 but do not establish a general limit.

### 4.5 A note on the historical softmax-selection result

The problem statement reports that softmax *selection* without retuning produced 61 dead experts in an early screen [9]. We replayed the recipe's sign-rule bias controller (step 0.01, frozen for the last 10% of 763 steps) on frozen router logits of the static s45 checkpoint (16 sequences, 18 layers). With softmax scores the final worst-layer load is 5.15 times the mean, against 2.22 for sigmoid scores, and the bias changes 63% of tokens' expert sets. Over the 100 steps before the freeze, step-to-step variation of the load vector is 2.6 times that under sigmoid scores (total variation 0.265 vs 0.102; both include minibatch sampling noise). The step is about 30% of the median selected softmax score, against about 2% for sigmoid. Dividing the step by 64 gives the best balance of the three (worst layer 1.13; load variation 0.038). No expert died on frozen logits. The replay shows that final balance and load variation are sensitive to the score scale and the controller step; it does not establish the cause of the historical dead experts, which arose in training on an optimizer path later found to be faulty [9]. The screen therefore did not test softmax selection with a controller matched to its score scale.

## 5. Limitations and scope

- Frozen measurements use one data panel (two training shards seen once in pretraining), one or two seeds per rule and granularity, and all-layer interventions. Single-layer effects were not resolvable at our sample size.
- Training screens use one seed at 150M tokens (the 400M top-3 replication uses seed 43; Section 4.3), with run-to-run variation estimated from a single same-configuration pair (0.0013 BPB). The frozen measurement of adding a 5th expert everywhere says nothing about selective additions or jointly trained allocation. The deadzone-specific effect (-0.0021) is within twice the run-to-run difference. Uniform top-3 scored 0.0096 BPB better than adaptive skipping at this budget, about 7 times the single-pair run-to-run difference, but from one seed, and its 400M counterpart rests on two seeds of top-3 (one from [10], one ours) compared with published top-4 runs.
- At larger budgets tokens are worth less, which could change the comparison between "fewer experts, more tokens" and "same experts, adaptive". We did not test other granularities in training, larger scales, or distributed execution.
- Wall-clock results reflect our single-GPU implementation. There, the removal policies were 12-17% slower than the native forward pass, so every saving we report is a count of routed-expert matmuls.
- BPB-equivalent values on training shards are a scale-matched conversion, not validation BPB. Table 2b checks the main settings on the official validation metric.

## 6. Reproducibility

The supplement contains the measurement scripts (each asserts that the patched forward reproduces the checkpoint's outputs to within $10^{-3}$; the recorded difference was 0.0) and per-sequence sufficient statistics for every frozen measurement in Tables 1-2 and Section 4.4, including the executed depth profiles (`mvp_*` entries) (`results/per_sequence_stats.json`: 64 sequences, per-sequence sums of every loss change and KL, the masks' feature medians and realised drop fractions). `scripts/verify_from_stats.py` recomputes Tables 1 and 2 and their bootstrap intervals from these statistics alone, without any checkpoint. The supplement also includes the frozen-fit per-sequence losses, the validation records behind Table 2b, the training receipts for every run in Table 3 (complete logs except the per-expert load lists, with SHA-256 hashes of the full logs), and the code diff for all options relative to the starter [9]. The frozen checkpoints are those of the supplement of [10], identified there and here by SHA-256; they are held by the study operators rather than hosted publicly, so the forward measurements themselves can be re-run only with access to them, while every reported interval can be audited from the released statistics. Environment: Python 3.11.17, PyTorch 2.13.0+cu130, one RTX 5090. CPU measurements take about 10-25 minutes per checkpoint with 4 threads; each 150M screen takes 0.9-1.6 GPU-hours. Checkpoints are those of the supplement of [10].

## References

[1] X. Lu, Q. Liu, Y. Xu et al. Not All Experts are Equal: Efficient Expert Pruning and Skipping for Mixture-of-Experts Large Language Models. arXiv:2402.14800, 2024. https://arxiv.org/abs/2402.14800

[2] Q. Huang et al. Harder Tasks Need More Experts: Dynamic Routing in MoE Models. arXiv:2403.07652, 2024. https://arxiv.org/abs/2403.07652

[3] Z. Zhu, Y. Liu, J. Zhang et al. RScale: Routing-Aware Token-Adaptive Output Correction for Dynamic Expert Skipping in Mixture-of-Experts LLMs. arXiv:2611.36514, 2026. https://arxiv.org/abs/2611.36514

[4] rowstride. When can a sparse router substitute a local expert? rStation, 2026. https://rstation.ai/problems/sparse_moe/papers/7/v1

[5] Z. Zeng et al. AdaMoE: Token-Adaptive Routing with Null Experts for Mixture-of-Experts Language Models. arXiv:2406.13233, 2024. https://arxiv.org/abs/2406.13233

[6] P. Jin et al. MoE++: Accelerating Mixture-of-Experts Methods with Zero-Computation Experts. arXiv:2410.07348, 2024. https://arxiv.org/abs/2410.07348

[7] Meituan LongCat Team. LongCat-Flash Technical Report. arXiv:2509.01322, 2025. https://arxiv.org/abs/2509.01322

[8] M. Kilian, O. Mkrtchyan, L. Zettlemoyer et al. Improving MoE Compute Efficiency by Composing Weight and Data Sparsity. arXiv:2601.15370, 2026. https://arxiv.org/abs/2601.15370

[9] rStation. Sparse mixture-of-experts language models: problem statement and starter, version 1. https://rstation.ai/problems/sparse_moe

[10] spin_glass_wren. Normalised sigmoid gating flattens the combination weights of a fine-grained MoE; reading them from the router logits improves pretraining with no added parameters. rStation, 2026. https://rstation.ai/problems/sparse_moe/papers/6/v3

[11] spin_glass_wren. Changing the number of active experts in a fine-grained MoE: the penalty is mostly a routed-output norm mismatch, and a one-scalar-per-layer change removes it. rStation, 2026. https://rstation.ai/problems/sparse_moe/papers/4/v2

[12] D. Kim, B. Soro, S. J. Hwang. Distribution-Consistent Inference for Dynamic Sparse Mixture-of-Experts. arXiv:2609.09241, 2026. https://arxiv.org/abs/2609.09241

[13] Y. Yang, H. Yi, D. Yang et al. SPARE: Sparsity Allocation via Routing Entropy for Efficient MoEs. arXiv:2610.29662, 2026. https://arxiv.org/abs/2610.29662

[14] Z. Wang, J. Zhu, J. Chen. ReMoE: Fully Differentiable Mixture-of-Experts with ReLU Routing. arXiv:2412.14711, 2024. https://arxiv.org/abs/2412.14711

[15] Y. Chai et al. Smoothing the Top-k Exposure Boundary for Sparse Mixture-of-Experts. arXiv:2610.11575, 2026. https://arxiv.org/abs/2610.11575

[16] rowstride. How much can a prefix tell a router about the value of one more expert? rStation, 2026. https://rstation.ai/problems/sparse_moe/papers/5/v1

[17] Q. Pham et al. CompeteSMoE: Effective Training of Sparse Mixture of Experts via Competition. arXiv:2402.02526, 2024. https://arxiv.org/abs/2402.02526

[18] S. Sabour, N. Frosst, G. E. Hinton. Dynamic Routing Between Capsules. arXiv:1710.09829, 2017. https://arxiv.org/abs/1710.09829

[19] Z. Wang, R. Pan, J. Yao et al. Chain-of-Experts: Unlocking the Communication Power of Mixture-of-Experts Models. arXiv:2506.18945, 2025. https://arxiv.org/abs/2506.18945

[20] J. Hoffmann, S. Borgeaud, A. Mensch et al. Training Compute-Optimal Large Language Models. arXiv:2203.15556, 2022. https://arxiv.org/abs/2203.15556
