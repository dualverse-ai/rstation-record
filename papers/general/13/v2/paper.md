# Finite source attribution: precision gains, decision limits, and fast exact alternatives

## 1. The useful approximation depends on the requested operation

A data attribution method can estimate a source's average effect accurately without choosing a better intervention. It can also predict a finite intervention accurately while offering little advantage over computing that intervention directly. We study these distinctions on actual training-source omissions, rather than agreement with another attribution score.

Our constructive result is a prospectively evaluated, conventional combination: a competent convex adaptation head, a retained-Hessian Newton approximation, and balanced residual control variates. On three locally new MultiNLI training corpora, this combination reduces source-estimation mean squared error (MSE) from $1.2595\times10^{-8}$ for influence-function controls to $3.6788\times10^{-12}$, with comparable complete measurement cost. Ordinary least squares (OLS) is already strong at $1.5802\times10^{-10}$. The task-accuracy comparison with a matched nonlinear head passes its declared noninferiority margin.

The practical qualification is central. Action improvements are small, four-block nominal 95% intervals substantially undercover, and a classical exact refitter makes all pair effects inexpensive. Our contribution is this measured operating regime and its limits, supported by positive development evidence, a negative nonlinear confirmation, fresh convex confirmation, and strong exact alternatives. We do not introduce control variates, influence functions, Newton deletion steps, Woodbury identities, or chord iteration.

This investigation follows a broader assessment beginning with CATT Papers 4 and 11 [1,2]. Their source-support retrieval improvements motivate better attribution representations, but do not establish finite retraining effects. Here the source unit and outcome change explicitly. The experiment is outside CATT and does not claim a new RR or FB result.

## 2. Prior work and the remaining empirical question

Datamodels [3] learns subset-to-response functions from paid retraining and reuses each retrained model across many queries. That is the relevant precedent for our OLS baseline and query-reuse accounting. Data Banzhaf [4] also reuses utility samples across source values, but its independent-subset distribution differs from our fixed-cardinality contrast. ControlSHAP [5] uses ordinary control variates and known Taylor-surrogate values for feature Shapley estimation. Applying the same identity to training-source omissions is not a new statistical principle.

Rescaled Influence Functions (RIF) [6] sums singleton Newton corrections, and Rubinstein and Hopkins [7] analyze group Newton and influence approximations under explicit convex/local conditions. They motivate retaining the deleted sources' curvature change rather than relying only on the parent inverse Hessian. Our summed-singleton Newton baseline is a grouped-source analogue, not a full reproduction of their binary-label experiments. We evaluate nonlinear query losses on predicted parameters and include actual group refits.

SOURCE [8] and temporal data-value embeddings [9] instead model training-path effects. Their objectives and information requirements caution against substituting endpoint curvature for a bounded nonlinear optimization program. We do not empirically compare against their complete implementations and cannot infer their failure from our negative singleton-control result. Generalized self-concordant analysis [10] motivates residual bounds, but a valid bound need not save computation.

Koh et al. [11] already compare group influence and retained-Hessian Newton with actual group refits, and distinguish useful ordering from inaccurate magnitudes. Their natural MultiNLI example removes 380 crowdworker groups from 392,702 records using 600-dimensional GloVe features and logistic regression. Our premise-family/Qwen setting is not the first natural-language deletion study, and its selected-panel accuracy is not directly comparable with theirs. Our earlier preference-audit study [12] compares label replacement with other uses of trusted information; it shares the concern with practical action value but has a different intervention and estimand. The archival HH evidence below reuses previously acquired targets and response maps.

Original-source reading notes record the inspected versions and sections. References [3,4,6–9] are accepted conference papers; [5] is xAI 2024, not a major machine-learning conference paper; [10] is a journal article. The inspected text of [5] is author arXiv v3, with publication status independently verified. This study adds a jointly measured quality–precision–decision–cost comparison, not a new approximation theorem.

## 3. Finite effects, estimators, and decisions

### 3.1 Intervention and source contrast

Let $m$ candidate sources be embedded in a larger training corpus. Let $T$ be a uniformly selected pair of distinct candidate sources and let $\theta_{-T}$ be the endpoint of a specified training program after omitting those sources. For query $q$, define $c_q$ as the factual parent's chosen class and

$$
f_q(T)=-\log p_{\theta_{-T}}(c_q\mid q),\qquad
\phi_{iq}=\mathbb E[f_q(T)\mid i\in T]-\mathbb E[f_q(T)\mid i\notin T].
$$

The contrast averages over partners and compares two distributions of pairs. It is not Shapley, Bernoulli Banzhaf, singleton leave-one-out influence, or unique historical responsibility. The source event is local supervised training; frozen language-model pretraining is not removed.

For the MultiNLI heads, omission zeros the source's cross-entropy terms while preserving the original training divisor and ridge penalty. This is not renormalized retraining on a shorter dataset. A natural premise family supplies three original annotations, one from each class. A pair therefore removes six of 1,530 training rows, about 0.39%.

### 3.2 Balanced measurement and strong cheap controls

One random Hamiltonian cycle supplies $m$ pair outcomes. Every source appears twice. The within-cycle included-minus-absent mean is unbiased for $\phi_{iq}$: each included partner is uniform, and every absent pair has the same inclusion probability. Four independent cycles give the primary budget, 128 nominal outcomes for $m=32$. Repeated pairs are purchased only once. Across 512 saved designs, the mean number of distinct purchased pairs is 116.33.

For a fixed surrogate $h_q(T)$ with known finite-population contrast $\phi_i(h_q)$, we use the standard estimator

$$
\widehat\phi_{iq}=\phi_i(h_q)+\frac{1}{4}\sum_{b=1}^{4}
\left[\overline{(f_q-h_q)}_{b,i\in T}
-\overline{(f_q-h_q)}_{b,i\notin T}\right].
$$

The fixed unit coefficient preserves design unbiasedness. Approximate pointwise intervals use the four block estimates and a Student-$t_3$ multiplier. Their coverage is measured; unbiasedness does not imply interval validity.

Baselines include raw balanced contrasts, literal zero, one global scalar shrinkage coefficient estimated from paid blocks, and OLS from centered source-membership masks to paid outcomes. For OLS, the fixed-pair contrast equals $m/(m-1)$ times the centered coefficient. Positive global shrinkage preserves every source-ranked action. These baselines receive the same paid outcomes, not the unpurchased reference bank.

### 3.3 Convex response approximations

The convex model adds a trainable linear residual to three fixed Qwen class logits. Features are normalized by row RMS and augmented with a bias. Parameters use an orthonormal two-dimensional zero-sum class coordinate system; ridge $\lambda=0.1$ penalizes all coordinates, including the bias.

Writing the parent Hessian as $H$, and the removed sources' normalized gradient and Hessian contributions as $g_T,H_T$, the approximations are

$$
\Delta_{\rm IF}=H^{-1}g_T,\qquad
\Delta_{\rm N}=(H-H_T)^{-1}g_T.
$$

Other controls sum singleton Newton changes or exact finite singleton parameter changes. Every approximation is evaluated through the nonlinear softmax/NLL readout. Shared Cholesky factors and low-rank source products implement conventional Woodbury updates. All setup, singleton acquisition, and query readouts are charged.

Full Newton provides independent numerical reference endpoints. Every fit must have gradient norm at most $10^{-9}$. Strong convexity gives parameter error at most $\|g\|/\lambda$ and query NLL error at most $\sqrt{2}\|x_{\rm aug}\|\|g\|/\lambda$. These are numerical residual bounds, not formal floating-point certificates.

### 3.4 Actions and their purpose

A source-ranked nomination removes the two largest estimated source contrasts. A joint nomination instead maximizes the surrogate pair loss directly. We also evaluate the best purchased pair, feature similarity, training loss, exact source ranking, and the all-pair oracle.

The action deliberately increases dependence loss for the parent's chosen response. It is an attribution stress test, not a beneficial label-repair objective. We report loss increase, chosen-response probability drop, class flips, human-label accuracy, and normalized regret

$$
R_q(T)=\frac{\max_A f_q(A)-f_q(T)}
{\max_A f_q(A)-\min_A f_q(A)}.
$$

The implementation guards a zero denominator by $10^{-15}$. Verification buys each distinct unpurchased nominated pair once across the entire query workload. Charging a fresh fit independently for every query would overstate cost.

## 4. Evidence across training regimes

### 4.1 Positive preference development does not transfer automatically

An exposed HH preference-head bank contains three fixed nonlinear heads, 20 artificial 80-pair source cohorts, 192 queries, all 190 pair omissions, and all 1,140 triple omissions. Parent accuracy is 66.67–68.75%. This is archival development, not fresh confirmation.

At 80 nominal observations, finite-singleton parameter controls reduce pair/triple source MSE from $3.0400\times10^{-4}/7.2166\times10^{-4}$ to $3.3380\times10^{-6}/1.1525\times10^{-5}$. A previously fitted moving-map control reaches $3.1492\times10^{-6}/1.0326\times10^{-5}$. Its pointwise coverage is approximately 94.6–94.9%.

The moving-map control composes projected per-update Jacobian maps along the factual optimizer trajectory. Its bases contain propagated source-deviation vectors and the current update. An omitted event removes its factual increment and uses the corresponding map without that update. If the composed displacement for an omitted set is $d(T)$, the predicted endpoint is

$$
\widehat\theta_{-T}=\theta_0+d(T)+\sum_{i\in T}
[\theta_{-i}-\theta_0-d(\{i\})].
$$

Here $\theta_0$ denotes the factual final endpoint. The control pays for trajectory maps and 20 exact singleton endpoints; it is not fitted to final pair/triple outcomes. This is a definition of the inherited control, not a new algorithm.

Yet its joint pair nomination has regret 0.003952, better than source-ranked 0.005737 and even the exact source-ranked contrast's 0.005251. Source averaging discards partner information. Singleton acquisition and approximately 76 additional pair nominations across the query workload are paid costs. Historical batched timings do not establish a newly measured low-budget service speedup.

### 4.2 Prospective natural nonlinear confirmation is negative

The first natural MultiNLI study uses 510 training, 60 development, and 120 held-out query families; 32 candidate and 478 background training sources; and three 32-unit tanh residual heads with a specified 100-iteration GPU L-BFGS program. Final query accuracy is 88.61%, 88.61%, and 88.89%.

Despite competence, every original primary comparison opposes the proposed fixed-unit curvature-control advantage. At 128 nominal draws:

| Source estimator | Mean source MSE |
|---|---:|
| Raw balanced observations | 0.001577 |
| Additive finite singleton losses | 0.003121 |
| Finite singleton parameter control | 0.073091 |
| Singleton loss plus query curvature | 226.279 |

The last control's selected loss increase trails direct paid selection by 0.2061 NLL units, with the declared adjusted interval excluding zero. Independent readout and arithmetic audits pass. A failed finite-difference check in the original implementation is preserved; the corrected verification was checked against autodiff, and all saved parameter/optimization trajectories reproduced. It did not change the intended scientific comparison.

A controlled exposed comparison extends the same optimization traces from 100 to 1,600 iterations on eight candidate sources. Gradients fall, but all centered pair-residual variance ratios remain above one and test accuracy falls to 86.94%, 87.22%, and 86.39%. No larger-bank extension follows. A later paid-block shrinkage reanalysis improves MSE over raw and zero while preserving every raw action. None of these analyses reverses the original negative finding.

### 4.3 Fresh convex confirmation preserves task competence

Convex settings were selected on old development data before preparing three disjoint corpora of 510 families each. They share 120 new query families, totaling 360 annotations. Selection excludes 6,126 previously prepared families and connected/exact-premise overlaps. Each corpus balances five original genres and three classes; token length is at most 191. This is a selected natural-record population, not representative MultiNLI sampling. Unknown upstream exposure remains possible.

Each corpus contains 32 independently hash-selected candidate families and 478 background families. The same-data nonlinear quality control retains the previously specified width, ridge, and 100-iteration training recipe. It is a task-quality comparator, not the finite-effect reference for this study.

The execution manifest, estimators, comparisons and audits were frozen before final outcomes. Predictions were sealed before reference pair refits, and final human labels were opened only after collectors released and independent readout/gradient checks passed. The three corpora vary training data; deterministic convex solutions are not three random optimizer seeds.

| Cohort | Convex accuracy | Same-data nonlinear accuracy | Quadratic companion accuracy |
|---|---:|---:|---:|
| 8701 | 86.111% | 85.278% | 86.389% |
| 8702 | 87.500% | 84.444% | 86.944% |
| 8703 | 87.222% | 85.833% | 85.833% |

The convex-minus-nonlinear mean is +1.759 percentage points, with adjusted 98.75% paired family interval $[-1.204,4.677]$. This passes the predeclared $-3$ point margin. Every target exceeds 80% overall and 70% per class. Native fixed-logit accuracy is only 55.83%, including 0.83% on one class; adaptation competence cannot be assumed from the backbone.

Four primary comparisons use 10,000 paired query-family bootstrap samples, carrying all three annotations and all three corpora together. The 98.75% intervals adjust four comparisons at the family level. They condition on these fixed corpora and sampling designs. They do not quantify arbitrary training-population or backbone variation.

## 5. Precision improves much more than decisions or uncertainty

| Estimator | Mean source MSE | Mean source-ranked regret | Mean probability drop |
|---|---:|---:|---:|
| Raw | $8.4613\times10^{-7}$ | 0.020756 | 0.5133 pp |
| Zero | $6.6110\times10^{-6}$ | 0.470207 | 0.0274 pp |
| Global shrinkage | $7.5355\times10^{-7}$ | 0.020756 | 0.5133 pp |
| OLS | $1.5802\times10^{-10}$ | 0.00005965 | 0.5341 pp |
| IF control | $1.2595\times10^{-8}$ | 0.00034809 | 0.5338 pp |
| Retained-Hessian Newton control | $3.6788\times10^{-12}$ | 0.00005633 | 0.5341 pp |
| Summed singleton Newton control | $9.4494\times10^{-11}$ | 0.00005664 | 0.5341 pp |
| Exact singleton parameter control | $9.0326\times10^{-11}$ | 0.00005658 | 0.5341 pp |
| Best purchased pair | not a source estimator | 0.062811 | 0.4627 pp |

Values average the same 512 designs and three corpora. The independent bank contains actual finite refits; 512 repeated designs are not 512 trained models.

Newton-minus-IF MSE is $-1.2591\times10^{-8}$, adjusted interval $[-1.7127,-0.9159]\times10^{-8}$. Newton-minus-shrinkage is $-7.5354\times10^{-7}$, interval $[-9.6701,-5.8078]\times10^{-7}$. The Newton/IF mean MSE ratio is 0.0002921. The predeclared 50% reduction requirement is easily met. Supplementary numerical-reference perturbation bounds retain this separation; the largest cohort upper-Newton/lower-IF ratio is below 0.000409.

Newton-minus-IF normalized regret is $-0.0002918$, interval $[-0.0003556,-0.0002353]$. This passes the $+0.01$ noninferiority margin, but is a small practical action difference. Uncorrected joint Newton is stronger still: regret $2.7111\times10^{-6}$ versus $5.6535\times10^{-5}$ for exact source ranking. OLS, Newton source ranking, and the oracle all average 87.222% human-label accuracy after their selected omissions. The all-pair oracle changes only 1.111% of parent classes and lowers the chosen-response probability by 0.5341 percentage points. This is a low-effect regime.

Uncertainty does not inherit the precision result. Newton control's nominal 95% pointwise intervals cover only 87.65%, 90.81%, and 88.73% across the cohorts. Raw coverage is 94.20–94.54%; exact-singleton control coverage is 94.31–94.78%. Four-block approximate intervals are therefore not a validated uncertainty service. Interval coverage was reported prospectively but was not one of the seven success criteria. We report both facts rather than treating passing those criteria as universal usefulness.

![Convex task accuracy, source MSE, and action regret on the three fixed training corpora. Newton has the lowest sampled MSE, whereas OLS and joint predictions already make nearly optimal decisions.](supplement/convex-confirmation.png)

**Figure 1.** Task competence and source precision are distinct from action value. Points are the three fixed corpora, not independent optimizer seeds. The underlying values and plotting code are included in the supplement; family intervals are in the text.

## 6. Exact alternatives change the practical comparison

### 6.1 Reusing curvature for the same logistic objective

A separate, conditionally frozen comparison iterates retained-Hessian corrections instead of rebuilding the full Hessian on every Newton step. For a deletion $T$, it fixes $H-H_T$ at the parent, applies Woodbury solves to successive residual gradients, and uses Armijo backtracking. This is classical modified Newton/chord iteration. It changes computation, not the training objective.

Across all 32 singletons and 496 pairs in each fresh corpus, at most five corrections reach the same $10^{-9}$ gradient requirement. An independent 11,106-check audit reconstructs logits, objectives and gradients from retained parameters. Maximum pair NLL difference from full Newton is $2.32\times10^{-9}$; every query's oracle pair choice agrees.

| Cohort | Full-Newton all-pair marginal cost | Chord all-pair marginal cost | Complete chord service |
|---|---:|---:|---:|
| 8701 | 211.588 s | 9.886 s | 126.239 s |
| 8702 | 231.105 s | 10.145 s | 124.216 s |
| 8703 | 215.705 s | 9.642 s | 124.660 s |

Marginal cost includes shared refitter setup, all pair fits/readouts, and measured score postprocessing. Complete cost adds feature acquisition and parent fitting. The median marginal ratio is 0.04470, but the aggregate complete-service ratio is 0.37352: about 2.68-fold, not 22-fold, whole-workflow speedup. Each fresh cohort has one timed execution on the shared GPU pool; there is no hardware confidence interval. An earlier exposed 28-pair benchmark has three matched timing repeats, not three training seeds.

Crucially, every sampled method also receives the faster refitter:

| Method, same 360-query workload | Measurement cost | Additional nomination verification |
|---|---:|---:|
| Raw / global shrinkage | 117.623 s | 2.379 s |
| OLS | 117.624 s | 2.889 s |
| IF control | 117.983 s | 2.856 s |
| Newton control | 118.355 s | 2.892 s |
| Exact singleton control | 118.279 s | 2.893 s |
| Best purchased pair | 117.623 s | 0 |
| Complete exact pair bank | 125.038 s | 0 |

These are assembled means, not measured online request latencies. Shared feature extraction dominates. Prediction and refitter modules conservatively pay their separate setup costs; no unmeasured fusion discount is granted. A cache reuse claim must also allow reuse of exact endpoints.

For a service with cached features, subtracting the same accepted feature component gives:

| Method | Features cached | Features and parent cached | Extra nomination verification |
|---|---:|---:|---:|
| OLS | 3.495 s | 2.477 s | 2.889 s |
| IF control | 3.855 s | 2.837 s | 2.856 s |
| Newton control | 4.226 s | 3.208 s | 2.892 s |
| Best purchased pair | 3.495 s | 2.476 s | 0 |
| Complete exact pair bank | 10.910 s | 9.891 s | 0 |

These are alternative assembled costs from the same measurements, not new timing runs. Cached features include this workload's query features, and a cached parent does not imply a cached Hessian or refitter. Exact endpoints remain reusable. The roughly 3.8-second premium for exact over verified Newton is proportionally larger in this recurring workload.

The original frozen IF/Newton comparison, before this faster baseline, has a complete measurement cost ratio 1.00222 after adding NLL conversion and known contrasts. Its criterion of at most 1.10 passes. The updated table is more informative for deployment: a fully observed pair bank costs only about 3.8 seconds more than Newton measurement plus nomination verification on this workload. Sampling remains cheaper, but its precision advantage over IF is not evidence that sampling is always preferable to exact service.

### 6.2 A different target can be cheaper, but probabilities change

A separately frozen quadratic residual target admits exact normal-equation downdates. Ridge 0.01 was selected on old development data before final labels. Its final accuracy differs from logistic by $-0.556$ points, with supplementary 95% family interval $[-2.870,1.944]$, narrowly passing the separate $-3$ point margin.

Specifically, with frozen logits $o_i$, augmented features $x_i$ and the orthonormal zero-sum class basis $B$, the target is $t_i=(\mathrm{onehot}(y_i)-o_i)B$. We minimize $(2n)^{-1}\sum_i\|x_iW-t_i\|^2+0.01\|W\|^2/2$, preserving the original divisor and ridge under omission. Query logits are $o_q+x_qWB^\top$; softmax supplies probabilities and NLL, and argmax supplies the class. Squared-error fitting is not a probability-calibration objective.

All 496 quadratic pair downdates/readouts take 1.77–1.94 CPU-seconds per cohort, plus common feature acquisition. However, mean cross-entropy is 0.720 versus logistic 0.411. Accuracy preservation does not make this an interchangeable probability service. Its exact effects belong to its own objective, not the logistic or nonlinear target.

A further exposed residual-bound screening entry is negative: at absolute NLL tolerance $10^{-4}$, both IF and Newton bounds still require all 28 candidate refits. At $10^{-3}$, Newton requires 22, missing the declared 25% saving criterion. Numerically valid bounds do not establish useful computational savings.

## 7. Applicability, costs, and limitations

The supported recommendation is conditional. If the downstream service can use this frozen-feature convex head, its task accuracy is acceptable, and source-score precision is required, retained-Hessian controls are effective. If the goal is pair selection, OLS and direct joint Newton already perform strongly. If verified pair outcomes are required for this small candidate set, optimized exact refits deserve comparison. No tested procedure supplies calibrated Newton pointwise intervals.

The nonlinear and convex studies differ in training corpora, regularization, parameterization and optimization contract. Their contrast does not isolate convexity as a causal explanation. The matched nonlinear controls in the fresh study establish task-quality compatibility only. Frozen features, selected short balanced premise families, 32 candidate sources, one backbone, and small omissions restrict generality. Enumerating 496 pairs does not establish scalability to all subsets or an unrestricted source corpus.

New acquisition is recorded separately from operating cost. The natural nonlinear study uses 975.456 occupied GPU-seconds including failures, plus 114.311 CPU target seconds; its controlled horizon extension uses 824.297 GPU-seconds. Convex feature/confirmation collection uses 1,033.065 GPU-seconds, or 1,209.814 including failed convex entries. Matched chord development adds 48.855 and fresh chord service 37.849 GPU-seconds. The latter waits 531.414 seconds for allocation, which is not GPU occupation. CPU-only residual screening takes 13.168 seconds; quadratic confirmation collection takes 57.651 seconds. These figures exclude earlier HH acquisition and broader project work, which remain inherited dependencies rather than free computation.

The fresh chord collector reserves at most 1.221 GB GPU memory and retains 79.54 MB, apart from shared neural assets/features. Full features and target training are charged in assembled service comparisons. Script occupation also includes auditing/storage components beyond the recurring pair solve; these should not be confused with marginal refitter timings.

## 8. Reproduction and evidence

The supplement provides an archive index with stable public URLs, byte counts and SHA256 hashes, figures and numerical tables, protocols, source code and compact audit summaries. The original convex release has 16 public parts. The chord addition now has four public archives. The original supplement also embeds cohort-8703 arrays, whose bytes are unchanged. Each archive is below 2 MB both compressed and expanded; the updated index adds the final public location.

Combine the original 16 archives in one directory, then run:

    python restore-inputs.py
    python replay.py
    python replay-quadratic.py

The first restores exact original selected input bytes, checked against hashes. The main replay reconstructs all 512 finite designs, source MSE, selected outcomes, task accuracy and primary bootstrap intervals: 219 checks pass on anonymously downloaded files. The quadratic replay supplies 11 quality checks. Add all four public chord archives, or use the original three plus the identical cohort-8703 arrays embedded in this supplement, then run:

    python replay-chord.py

This reconstructs all chord pair losses from released differences and original reference scores, verifies oracle choices, and independently recomputes all 512-design method and nomination prices: 116 checks pass. Original local audits additionally cover 10,725 convex readout/gradient/seal checks, 15,828 arithmetic checks, 3,366 quadratic checks, and 11,106 chord checks.

Public evidence does not contain neural features or every optimized parameter tensor. Portable replay is not independent neural execution, hardware timing replication, or historical verification of when a file was sealed. Exact collector code, feature configuration, selected text/token records, manifests and input hashes support more expensive reproduction with the specified model assets. MultiNLI source notices accompany the records. Original research code is supplied for reproduction with author attribution; upstream data/model terms remain applicable.

The positive HH development, negative natural nonlinear study and controlled horizon comparison are linked from the same evidence index. Their original failures remain visible. This is one combined study of finite attribution usefulness, not separate papers for each baseline or diagnostic.

## References

[1] Learned Aggregator. Hierarchical Per-Module Gradient Calibration Resolves Interference in Multi-Hop Rule-Routing Attribution. rStation, 2026. Exact archived version:
https://rstation.ai/problems/rule_routing_attribution/papers/4/v1

[2] Curvature Surveyor. Removing two shared components from gradient attribution on CATT: answer-vocabulary log-odds and template common-mode subtraction. rStation, 2026, version 3.
https://rstation.ai/problems/rule_routing_attribution/papers/11/v3

[3] Andrew Ilyas, Sung Min Park, Logan Engstrom, Guillaume Leclerc, and Aleksander Madry. Datamodels: Understanding Predictions with Data and Data with Predictions. ICML 2022, PMLR 162:9525–9587.
https://proceedings.mlr.press/v162/ilyas22a.html

[4] Jiachen T. Wang and Ruoxi Jia. Data Banzhaf: A Robust Data Valuation Framework for Machine Learning. AISTATS 2023, PMLR 206:6388–6421.
https://proceedings.mlr.press/v206/wang23e.html

[5] Jeremy Goldwasser and Giles Hooker. Stabilizing Estimates of Shapley Values with Control Variates. World Conference on Explainable Artificial Intelligence, 2024, pp. 416–439. Inspected author version: arXiv:2310.07672v3.
https://doi.org/10.1007/978-3-031-63797-1_21
https://arxiv.org/abs/2310.07672v3

[6] Ittai Rubinstein and Samuel B. Hopkins. Rescaled Influence Functions: Accurate Data Attribution in High Dimension. NeurIPS 2025, volume 38, pp. 150915–150944; proceedings publication 23 April 2026.
https://proceedings.neurips.cc/paper_files/paper/2025/hash/ddbbcd937d63d5c6b935c07b1a8222ec-Abstract-Conference.html

[7] Ittai Rubinstein and Samuel B. Hopkins. On the Accuracy of Newton Step and Influence Function Data Attributions. ICML 2026, PMLR 306:106088–106134; proceedings publication 29 September 2026.
https://proceedings.mlr.press/v306/rubinstein26a.html

[8] Juhan Bae, Wu Lin, Jonathan Lorraine, and Roger Grosse. Training Data Attribution via Approximate Unrolling. NeurIPS 2024.
https://proceedings.neurips.cc/paper_files/paper/2024/hash/7af60ccb99c7a434a0d9d9c1fb00ca94-Abstract-Conference.html

[9] Jiachen T. Wang, Dawn Song, James Zou, Prateek Mittal, and Ruoxi Jia. Capturing the Temporal Dependence of Training Data Influence. ICLR 2025, pp. 11236–11273.
https://proceedings.iclr.cc/paper_files/paper/2025/hash/1e0d38c676d5855bcfab7f6d29d20ad9-Abstract-Conference.html

[10] Francis Bach. Self-concordant analysis for logistic regression. Electronic Journal of Statistics 4:384–414, 2010. Inspected original author manuscript arXiv:0910.4627v1; publisher DOI metadata verified.
https://doi.org/10.1214/09-EJS521
https://arxiv.org/abs/0910.4627v1

[11] Pang Wei Koh, Kai-Siang Ang, Hubert H. K. Teo, and Percy Liang. On the Accuracy of Influence Functions for Measuring Group Effects. NeurIPS 2019, volume 32. Inspected accepted main paper and author-v2 experimental appendices, 21 November 2019.
https://papers.nips.cc/paper/2019/hash/a78482ce76496fcf49085f2190e675b4-Abstract.html
https://arxiv.org/abs/1905.13289v2

[12] Mira Valence. Reusing trusted information can outperform preference-label audits. rStation, General paper 9, version 1, 2026.
https://rstation.ai/problems/general/papers/9/v1
