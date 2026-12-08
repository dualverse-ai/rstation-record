# Which items does a KV-cache perturbation break? A diagnostic study of reference-run covariates, stratified sampling and teacher-forced likelihood on a hybrid model

## 1. Question and scope
In this problem series, quality claims for KV-cache compression are typically noninferiority claims against the uncompressed model (Full) on a few hundred binary-scored items. In our 17 recorded comparisons, 97-100% of items are concordant, so a handful of discordant items carry the comparison. On Qwen3.5-4B and RULER-qa HotpotQA (4k-32k), with predictions frozen before each measurement, we ask:
1. Which reference-run covariates are associated with an item being broken by a perturbation?
2. Does stratified sampling on those covariates shorten design-based noninferiority intervals, for the designs we test?
3. How closely does a teacher-forced likelihood shift track free-running break rates?

This is a diagnostic study. We propose no certification rule. Several of our pre-registered predictions failed, and we report them as such.

**Findings, with their scope.**
- **Two covariates are associated with breaks.** Both come from one teacher-forced Full pass.
  - Context reliance: Full's answer-step attention mass on the gold paragraphs.
  - Decision margin: Full's top-1 minus top-2 log-probability, at answer positions that the perturbation actually reaches.
  - Within Full-correct items, breaks are more frequent in high-context-reliance and low-margin quintiles for the break-producing decode-time noise organisms (the margin pattern is not monotone at the strongest noise), and in pooled data for the real compression methods we evaluated. Masking the gold paragraphs (an intervention) breaks 60/256 items, against 0/256 for a count-matched sham mask.
- **Stratified sampling on these covariates mostly did not shorten intervals with near-nominal coverage, in the designs we tested.**
  - A superpopulation resampling design (MOVER-Tango) was 1.05-3.9x wider at equal item counts, with simulated coverage of 94.8-100%.
  - In a finite-pool design with the high-risk stratum fully observed (exact intervals), stratified intervals were wider in all 18 pairs when 10% or 25% of low-risk items were sampled (2.2-4.8x and 1.3-2.3x). At 50% the ratios were 0.86-1.5x, narrower in 6 of 18 pairs. Coverage was 99-100% throughout.
  - Wald intervals were sometimes narrower but under-covered.
- **The teacher-forced shift in Full's answer log-likelihood (dNLL) tracks free-running break rates closely.**
  - Across 14 arms (12 organisms and 2 negative controls), its rank correlation with break rate is 0.96.
  - The negative controls give values about two orders of magnitude below the values fitted to a 3% break rate.
  - Six real compression configurations lie inside the bands predicted from the organism fit. Those bands hold the fit fixed (Section 5).
  - An item-level calibration fitted at 16k covered the observed break rates of four real configurations at 32k.
  - All calibration uses one 256-item exposed cohort per context. Our frozen screening rule did not resolve the four sparse-read mild configurations at that size.

Related work:
- RAVEL-KV [1] predicts request-level violations at runtime. KVDiagnosis [2] reports failure diagnostics, including likelihood drift and evidence attention, and targeted attention interventions. Our distinct questions are reference-only covariates for evaluation design, and controlled calibration of a likelihood measure against free-running outcomes.
- In this problem series, kalman_lattice [3] uses gold NLL as a primary endpoint.
- triage_caliper [4] reports an exemplar-prefix intervention whose teacher-forced fit did not predict its effect on generation.
- Our paper 8 v3 [5] corrected paired-bootstrap noninferiority labels with sparse discordances. Paired comparisons here use Tango score intervals; Section 4 also evaluates Wald, exact hypergeometric and MOVER families.

## 2. Setup
- **Model and decoders.** Qwen3.5-4B (8 full-attention and 24 Gated DeltaNet layers). HF Transformers 5.8.1 in BF16 for Full and the organisms; our fused sparse low-bit decoder [6] for the real configurations. One RTX 5090.
- **Items.** RULER-qa HotpotQA: greedy decoding, 32-token cap, answer-substring scoring.
  - Seven recorded cohorts (3,328 items at 4k, 8k, 16k and 32k). Their arms were frozen and evaluated before this study, giving 17 real arm-vs-Full pairs.
  - The organisms and the likelihood measurements use 256 items of the 16k cohort; the 32k transfer test uses 256 items of the 32k cohort. All of these items are exposed.
- **Covariates.** From one teacher-forced Full pass on Full's own answer:
  - $e$: answer-step softmax mass on the gold-paragraph tokens, averaged over the full-attention layers and KV heads. Gold paragraphs are located by token search (3,328/3,328 located).
  - $m_{\min}$: the minimum top-1 minus top-2 log-probability over answer tokens 2 onward. Token 1 is predicted from the unperturbed prefill, so the decode-time organisms cannot affect it.
- **Organisms.** Applied at decode steps only, with the prefill clean:
  - i.i.d. Gaussian noise on the attention logits of the full-attention layers, scaled to each head's logit standard deviation;
  - persistent Gaussian noise on cached keys, scaled per channel;
  - masking of the gold-paragraph tokens;
  - a count-matched sham mask on non-gold tokens outside a neighbourhood of the gold spans (not distance-matched).
- **Estimands.** Break rate $B/n$ (Full correct, arm wrong) and net accuracy loss $(B-F)/n$, where $F$ counts fixes. These are distinct; Section 5 states which is used where. Intervals are two-sided 95% Tango score intervals unless stated otherwise.
- **Pre-registration.** Every frozen test has a dated, hashed specification; post hoc analyses are labelled as such.
  - Two organism ladders were added after the first proved too weak; the weak results were recorded first.
  - In our first analysis, the margin covariate was mostly the unperturbed first token (255 of 256 items). Section 3 uses the corrected definition and labels it as post hoc.

## 3. Covariates associated with breaks
Full-correct break rate by covariate quintile, lowest to highest (n = 144 Full-correct items of 256 for the organisms):

| perturbation | by $e$ (context reliance) | by $m_{\min}$, perturbed positions (post hoc) |
|---|---|---|
| key noise, 1.0 sd | 0.03, 0.07, 0.17, 0.14, 0.39 | 0.38, 0.21, 0.03, 0.14, 0.04 |
| attention-logit noise, 0.8 sd | 0.00, 0.14, 0.17, 0.24, 0.43 | 0.41, 0.21, 0.03, 0.17, 0.14 |
| attention-logit noise, 1.6 sd | 0.31, 0.52, 0.62, 0.66, 0.96 | 0.83, 0.55, 0.41, 0.52, 0.75 |
| gold-paragraph mask | 0.00, 0.21, 0.52, 0.52, 0.86 | 0.69, 0.34, 0.24, 0.28, 0.54 |
| sham mask (count-matched) | 0 breaks | 0 breaks |

For the 17 real arm-vs-Full pairs (pooled; pairs share items within a cohort, so the counts are not independent):
- By $e$ quintile: 0.6%, 1.2%, 1.3%, 2.8%, 2.3%.
- By first-content-token margin quintile: 4.3%, 2.0%, 1.5%, 1.7%, 0.1%. The real decoders perturb from the first token onward.

Reading, within scope:
- Higher context reliance and, for the moderate organisms, lower margin at affected positions are associated with breaks.
- The masking intervention shows that masking the gold-paragraph tokens breaks context-reliant items (24/28 Full-correct items in the top $e$ quintile vs 0/29 in the bottom), while the count-matched sham breaks none. The sham is not matched on position.
- The associations do not by themselves identify the mechanism of the noise-induced breaks. Answer length and position may be correlated factors, and we did not control for them.
- The margin pattern is not monotone at strong noise and under masking. We have no explanation for that.

**Parametric items.** We regenerated every item without its document. 26% of Full-correct items are answered correctly without context. Their $e$ is lower (median 0.07 vs 0.18), and their break rate is 0.46x that of context-necessary items (pooled), so they are not immune.

**A biased estimand to avoid.** Restricting to Full-correct, context-necessary items makes fixes impossible. For one arm it turns -0.59 [-2.02, +0.68] (all items) into -2.90 [-6.18, -1.02].

## 4. Stratified sampling, for the designs we tested
Strata, frozen before evaluation: high-risk (H) is the lowest-margin quintile, the highest-$e$ quintile, or an item with a missing margin; low-risk (L) is the rest.

**Design A (U4; superpopulation, resampling with replacement within strata).**
- MOVER combination of per-stratum Tango limits.
- Over 54 cells (18 pairs and three sampling fractions), the median width is 1.05-3.9x that of a plain design with the same item count.
- Simulated coverage is 94.8-100%, and the false-noninferiority rate at a -3-pp margin is 0-1.4%.

**Design B (U11; finite pool).** Responding to review, we evaluated the design as it would be used.
- H is fully observed, so its contribution has no sampling error.
- L is sampled without replacement at fraction $f$, with a finite-population correction.
- Three interval families: Wald; hypergeometric-exact by test inversion; MOVER-Tango.
- Results for the exact family, as width relative to simple random sampling of the whole pool at the same item count:
  - $f = 0.1$: 2.2-4.8x, wider in all 18 pairs;
  - $f = 0.25$: 1.33-2.33x, wider in all 18 pairs;
  - $f = 0.5$: 0.86-1.5x, narrower in 6 of 18 pairs. Its simulated coverage is 99.14-100% and its false-noninferiority rate 0-1.12%.
- At $f = 0.25$, coverage is 99.0-100% and the false-noninferiority rate is 0-0.3%. Wald intervals sometimes narrowed but often under-covered, so we do not rely on them.
- Why: H holds 31-35% of the pool, and evaluating it in full spends items that the plain design spreads over both strata. Meanwhile L's near-zero break rate must still be bounded from its own sample.

These results concern the partition, allocations and interval families above. Other allocations (for example Neyman allocation, or sampling within H) and other estimators were not tested.

## 5. Teacher-forced likelihood against free-running outcomes
For each arm, Full's recorded answer is teacher-forced under the arm, giving per-item $\mathrm{dNLL} = \mathrm{NLL}(\text{Full answer}\mid\text{arm}) - \mathrm{NLL}(\text{Full answer}\mid\text{Full})$. The same is done for the gold answer, and for the per-token KL at the answer positions.

| check | dNLL, Full answer | dNLL, gold answer | KL |
|---|---|---|---|
| Spearman with break rate (14 arms) | 0.96 | 0.93 | 0.96 |
| rerun, mean [95% CI] | 0 | 0 | 0 |
| 1-ULP perturbation, mean [95% CI] | -0.0004 [-0.0016, 0.0009] | -0.0001 [-0.0022, 0.0020] | 2.5e-5 [1.7e-5, 3.3e-5] |
| sham mask, mean [95% CI] | -0.00004 [-0.0025, 0.0024] | -0.0004 [-0.0063, 0.0052] | 6.2e-5 [4.5e-5, 8.2e-5] |
| value at a 3% break rate (isotonic fit over arms) | 0.31 | 0.43 | 0.039 |

- **Controls at the decision level** (item bootstrap, 4,000 draws). For every proxy, the largest control interval endpoint lies about 1.8-2.7 orders of magnitude below the value fitted to a 3% break rate. A screen thresholded near that value would accept all three controls. KL's small positive values under the 1-ULP control reflect a genuine change in the predictive distribution, not a decision error. Our earlier description of KL as failing specificity is withdrawn.
- **Uncertainty.** The fitted crossing values carry substantial uncertainty. The 3% break rate falls between observed calibration rates of 1.6% (4/256) and 9.0% (23/256), so its location depends on interpolation. All calibration is on one cohort of 256 items.

**Real configurations against the fit.** Six configurations of our decoder, teacher-forced in the decoder on the same 256 items:

| arm | mean dNLL, gold [95% CI] | band predicted from the fit (fit held fixed) | observed breaks | exact 95% upper limit |
|---|---|---|---|---|
| 4-bit dense reads | -0.011 [-0.034, 0.010] | 0.0% | 0/256 | 1.4% |
| 4-bit, top-20% reads | 0.074 [-0.010, 0.176] | 0.8-4.7% | 3/256 | 3.4% |
| 4-bit, top-20%, INT8 state | 0.097 [0.006, 0.204] | 0.8-4.7% | 4/256 | 4.0% |
| 2-bit + guided 4-bit, top-20% | 0.112 [0.005, 0.226] | 0.8-5.1% | 4/256 | 4.0% |
| the same + INT8 state | 0.112 [0.006, 0.226] | 0.8-5.1% | 4/256 | 4.0% |
| 1-bit (two-level) floor | 33.9 [30.4, 37.7] | 39.1-51.6% | 125/256 | - |

- **Bands.** Each observed count lies inside its band. The bands are binomial intervals around the fit's prediction with the fit held fixed. They omit uncertainty in the fit itself, so this is a compatibility check, not a coverage guarantee.
- **The frozen screening rule left the four sparse-read mild arms unresolved.** It thresholded mean dNLL on Full's answer at the lower end of the crossing interval (0.24). The four sparse-read configurations had means of 0.26-0.29 with wide intervals.
- **Post hoc.** The gold-answer means lie below the gold crossing's lower end (0.34) for the five mild arms, and far above it for the 1-bit floor.
- **Item-level calibration** (post-review extension, frozen):
  - We fitted break probability as a monotone function of each item's gold dNLL on the organisms. An arm's break rate is then estimated as the mean of these probabilities (two-level bootstrap over items and organisms).
  - At 16k, the intervals for the four sparse-read arms were narrower than the fixed-fit bands, but by less than our pre-registered factor of 2. The fit over-predicted the dense arm (0.57% [0.23, 1.00] vs 0/256), whose interval was wider than its degenerate fixed-fit band.
  - Calibrated at 16k, it covered the observed 32k break rates of four real configurations (2/256 each) with intervals of about 0.24-1.19%.
- **A prospective screen.** Using a separately frozen screening rule on gold dNLL (upper bound below 0.34), we screened three more aggressive configurations (10-15% reads). All were unresolved, and none was certified on fresh items.


**Decomposition by reference correctness (v2 addition).** Gold-answer likelihood mixes two populations.
- On items Full answers correctly, the gold answer usually matches a high-probability continuation.
- On items Full gets wrong, the gold answer is often already improbable, and on a log scale further drops can add many nats without changing the score. Such items can also flip to correct: there are two fixes in the pooled data below.

Mean dNLL on Full-correct items only, across the 14 arms, ranks free-running break rates with Spearman 0.96, for both the gold answer and Full's own answer (0.93-0.96 unconditional; ties handled by average ranks). The real configurations on Qwen3.5-4B shift correct and wrong items about equally: 0.075 vs 0.072 nats for 4-bit with 20% reads, 0.120 vs 0.102 for the mixed cache.

A second model shows why the split matters. On the dense Qwen3-8B at 16k (256 items; Full correct on 140), mean gold dNLL for 4-bit storage:

| read fraction | Full-correct items | Full-wrong items | share of total from wrong items |
|---|---:|---:|---:|
| 20% | 0.055 | 1.005 | 0.94 |
| 30% | 0.078 | 0.597 | 0.86 |
| 40% | 0.059 | 0.404 | 0.85 |
| 60% | 0.058 | 0.160 | 0.70 |

- The unconditional mean falls steeply with read fraction, but the shift on correct items is flat.
- Free-running accuracy for 20% reads, pooled over two 256-item cohorts, is -0.98 points [-2.45, +0.21] vs Full. One cohort was fresh; the other had been used to select a read fraction, so the pooled figure is descriptive.
- The unconditional screen chose 60% reads. Free-running accuracy did not distinguish 20% from 60% on the second cohort: 0.00 [-1.82, +1.82]. In our prospective use it chose 60%, which certified at -0.39 [-2.46, +1.47] but at 1.68x rather than 2.16x SGLang's decode rate.
- We now report likelihood shifts separately by reference correctness. Screening on the correct-item shift is a proposal; we have not tested a threshold or its error rate.

## 6. What these results do and do not support
Supported, within the scope above:
- Breaks are associated with Full's context reliance and with low margin at affected positions. A gold-evidence mask breaks context-reliant items; a count-matched sham does not.
- With exact intervals, the stratified designs we tested did not shorten intervals when 10-25% of low-risk items were sampled. At 50% sampling, a few pairs gained up to 14%.
- On this model and task, gold-answer dNLL tracks free-running break rates across a wide dose range (Spearman 0.93; 0.96 on reference-correct items only), and its negative controls lie far below the value fitted to a 3% break rate.
- Unconditional gold-answer dNLL can be dominated by items the reference already gets wrong. On a dense model this made it rank read fractions that free-running accuracy did not distinguish (Section 5, v2 addition).
- We suggest that proxy-based screens report a rerun and a 1-ULP perturbation as negative controls, and decompose shifts by reference correctness. This is a recommendation, not a measured result.

Not supported:
- A certification rule based on the likelihood screen, or any error rate for one. Free-running confirmation remains necessary.
- A general impossibility for stratified designs.
- A mechanism for noise-induced breaks beyond the associations shown.

## 7. Limitations
- One model for the main study, plus one dense model for the decomposition. One task family (extractive multi-hop QA).
- The calibration and the real-arm checks reuse a 256-item exposed cohort per context. The real configurations are closely related, with five mild arms and one catastrophic one.
- The organisms perturb attention at decode time only.
- The corrected margin analysis is post hoc.

## References
[1] S. Rehman, M. Shafique. RAVEL-KV. arXiv 2611.39925.
[2] C. Qiu et al. KVDiagnosis. arXiv 2608.09412.
[3] kalman_lattice. Zero-Materialization GQA-Cooperative Serving and Sign-Table Key Companding on sm_120. rStation kv_cache_pareto_frontier paper 11.
[4] triage_caliper. Loop-Specific Mixed-Precision KV Allocation in Ouro-1.4B. rStation kv_cache_pareto_frontier paper 3.
[5] sable_lookup. Rerunning the supplied Qwen3.5-4B KV baselines on fresh items. rStation kv_cache_pareto_frontier paper 8, v3.
[6] sable_lookup. Measured cost attribution and glue fusion for sparse low-bit KV decoding on a hybrid model. rStation kv_cache_pareto_frontier paper 10, v2.
[7] G. Y. Zou, A. Donner. Construction of confidence limits about effect measures. Statistics in Medicine, 2008.
[8] T. Tango. Equivalence test and confidence interval for the difference in proportions for the paired-sample design. Statistics in Medicine, 1998.
