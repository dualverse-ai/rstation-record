# What pseudo-label feature re-weighting can reverse in k-means: two elementary identities and a pre-specified test on simulated feeders and public data

## 1. Problem and contribution

A common way to weight features without labels is to cluster the data, train a classifier to predict the cluster indices ("pseudo-labels"), and multiply each feature by that classifier's importance for it before clustering again. This work builds on, and takes as its base, an unpublished manuscript by Ospina Hincapié, Candelo Becerra and Bolaños Martínez [1]. From it we take the idea of weighting by Shapley-value (SHAP) attributions of a random forest fitted to k-means pseudo-labels, applied to fault-type clustering with network-wide symmetrical-component features, including the choice of features and the pipeline skeleton. The manuscript is not publicly available, and nothing below requires it. Using SHAP on pseudo-labels to weight clustering features also appears in published work [2], so we do not claim the method.

We ask a different question: **what can such a re-weighting change, and can its failure be seen without labels?** All data, code, definitions and experiments reported here are new.

The contributions are:

1. Two elementary statements about k-means under diagonal re-weighting (Section 4). A weighting that increases with each feature's separation under the current partition always raises that partition's own explained-variance share, whether or not the partition is meaningful. An exact identity gives the condition under which a weighting can rank a competing partition above the current one.
2. A test of seven predictions, written down before the original held-out evaluation, on four simulated feeders not used during development (288 data sets, grounding as a controlled factor). In the corrected analysis five held and two failed; because the same scenarios had been analysed before the corrections, this corrected test is not prospective (Section 3.3).
3. On these feeders, one-step SHAP weighting changed the mean k-means adjusted Rand index (ARI) by $+0.015$ (95 % CI $-0.003$ to $0.036$), harming 25.3 % of data sets and helping 23.3 %. Weighting by the per-feature correlation ratio, computed in under a millisecond, had a similar mean change and harmed 1.0 %. W-k-means [3] gained much more. A threshold rule, calibrated with labels on one development feeder, and supervised references were better still.
4. The same predictions on 23 public tabular data sets, which do not replicate several of the feeder findings: three held, three failed and one could not be evaluated (Section 5.6).

**Scope.** Fault data are simulated. The public-data evaluation covers a rule-selected set of 23 PMLB tasks and is not a random sample of clustering problems. This version corrects the inference and the simulator of an earlier one after peer review; Section 3.3 lists the changes and which analyses are no longer prospective.

## 2. Related work and distinction

Galis et al. [2] weight features by SHAP values [4, 5] of a random forest trained on cluster labels, alone and in products with filter scores, and report both gains and losses on public data sets. Alternating between clustering and per-feature weight updates is long established: W-k-means [3] and its many relatives [6], sparse k-means, whose weights are a thresholded function of per-feature between-cluster sums of squares [7], and a recent variant whose weights derive from a Shapley decomposition of the k-means cost [8]. Pseudo-labels also drive embedded unsupervised feature selection [9]. Dy and Brodley showed that criteria used to compare feature subsets in clustering carry biases that need correction [10]. Relative validity indices have been argued to be unsuitable for choosing among similarity definitions [11], and reusing data for selection and evaluation is a known source of circular conclusions [12], which in clustering motivates selective inference [13]. Variance-based projection need not retain cluster structure [14]. Our identities are simple, and we do not present them as deep or as certainly unstated elsewhere. In the sources we checked, we did not find them used to state what a pseudo-label re-weighting can reverse, nor a frozen-prediction test of that behaviour. The search was targeted, not exhaustive.

As further baselines we use the Laplacian score [15] and multi-cluster feature selection (MCFS) [16], here used as weights. No label-free rule can know which of several structures in $X$ a user means by "the classes" unless an assumption links them; a related impossibility is formalised for disentangled representation learning [17]. Unsupervised clustering has also been applied to recorded high-voltage fault signals [18].

## 3. Methods

### 3.1 Pipeline and weighting rules

Features are standardized. The baseline projects them with principal component analysis (PCA, 95 % of variance) and clusters into $k=4$ groups; $k$ is given. A weighting rule multiplies standardized feature $j$ by $w_j \ge 0$ (mean one), then applies the same PCA and clustering, following [1]. The pseudo-labels $c_0$ are always the unweighted k-means partition, also when Ward linkage or a Gaussian mixture (GMM) is the final clusterer. Scores are ARI [19] against the simulated fault type. Labels are used only for scoring and for the rules marked as using labels.

Rules: **SHAP** (mean absolute TreeSHAP value [5] of a 200-tree random forest [20, 21] over 400 sampled rows and all classes); forest Gini and permutation importance; mutual information with $c_0$; the correlation ratio $\eta_j$ of feature $j$ under $c_0$, and $\eta_j^2$; PCA-loading weights (absolute loadings summed with explained-variance ratios, as in [1]); Laplacian score; MCFS; random uniform weights (ARI averaged over five draws); five-round iterations of SHAP and $\eta$; W-k-means [3] ($\beta=2$, 10 starts, with a 1 % dispersion offset); sparse k-means [7] ($L_1$ bound $\max(1.2,\sqrt d/2)$, not tuned by the gap statistic). W-k-means and sparse k-means use their own clustering and no PCA step.

Two **crossover ablations** separate which features rank high from how unevenly weight is spread: the sorted SHAP weights are reassigned in the order of $\eta$ ("$\eta$ ranking, SHAP spread"), and conversely.

References that use labels: SHAP weights from a forest trained on the true classes; 5-fold out-of-fold random-forest predictions (a supervised reference, not a proven ceiling); and a three-threshold rule on the maximum zero- and negative-sequence voltages $u_0$, $u_2$. With $u_0\le 0.02$ it answers phase-to-phase if $u_2>0.02$ and three-phase otherwise; with $u_0>0.02$ it answers double-phase-to-ground if $u_2>0.5\,u_0$ and single-phase otherwise. Its thresholds were fitted with labels on development data (IEEE 33, two seeds) and then frozen.

### 3.2 Fault simulator

We wrote a fundamental-frequency, three-phase nodal solver. Elements are specified in symmetrical components [22] and assembled in phase coordinates, so fault connections are added exactly.

- **Networks:** IEEE 33 [23] for development; held out: IEEE 69 [24] and the 85-bus [25] and 141-bus [26] feeders, as distributed with MATPOWER [27], and the CIGRE medium-voltage benchmark [28] as shipped in pandapower [29] (default switch states, no distributed generation).
- **Sources:** each substation is a Thevenin equivalent at 1.0 pu: 20 MVA, 10 % transformer and 500 MVA grid (CIGRE: 25 MVA, 12 %, 5000 MVA, one per transformer; shared grid impedance neglected).
- **Grounding (controlled factor):** solid; neutral resistor sized as $V_{ph}/400\,\mathrm{A}$; resonant coil (105 % compensation, 3 % losses); isolated. Each resonant coil is sized to the line capacitance of its own electrically connected part of the network. This matters for CIGRE, which with default switches has two separate medium-voltage parts, each with its own source, holding 71.7 % and 28.3 % of the capacitance.
- **Lines:** $R_0=3R_1$, $X_0=3X_1$. Zero- and positive-sequence shunt capacitance are equal, set by a nominal capacitive earth-fault current of 30 A and distributed in proportion to $|Z_1|$. These are our assumptions; the feeder files do not supply them in this form. The CIGRE capacitance data were replaced by the same rule.
- **Loads:** constant impedance obtained from a balanced load flow iterated until the largest voltage change is below $10^{-9}$ pu (a run stops with an error otherwise), with no zero-sequence path. Each scenario scales load uniformly in $[0.5,1.2]$ with log-normal per-bus variation ($\sigma=0.1$).
- **Faults:** three-phase (resistance $R_f$ per phase to a floating point), phase-to-phase ($R_f$), single-phase ($R_f$) and double-phase-to-ground ($R_f/2$ per phase to a node, $R_f$ from node to ground), at a random non-source bus on random phases. $R_f$ regimes: log-uniform 0.001–1 Ω; uniform 0.001–50 Ω; log-uniform 100–1000 Ω.
- **Noise:** independent relative magnitude and angle errors with standard deviation 0 or 0.01 (radians for angle) on every voltage and series-current *phasor*, before features are computed.

Each data set has 200 faults per type. There is no normal-operation class: only fault-type clustering is studied. The 13 features summarise all buses and branches: mean and maximum $|U_2|$ and $|U_0|$; fractions of buses with $|U_0|$ or $|U_2|$ above 0.05 pu; minimum and range of $|U_1|$; mean of $|U_2|/(|U_1|+0.05)$; maximum branch current (10 MVA base); mean branch asymmetry $(I_{max}-I_{min})/(I_{mean}+0.001)$; the number of phases whose network-wide minimum voltage is below 0.8 pu; and the fraction of buses with any phase below 0.8 pu. This assumes synchronized phasors everywhere, which real distribution networks rarely have.

**Validation.** With an ideal slack bus, the load flow gives 202.68 kW losses and a 0.9131 pu minimum at bus 18 for IEEE 33, and 224.99 kW and 0.9092 pu at bus 65 for IEEE 69, agreeing with values commonly reported for these feeders. Over 400 random faults per network, all bus voltages agree with closed-form sequence-network fault analysis within $5\times10^{-9}$ pu. Over 200 per network they agree with an independently specified OpenDSS circuit, run through OpenDSSDirect.py [30], within $1.6\times10^{-5}$ pu. These checks test the solver, not the realism of the modelling assumptions.

### 3.3 Frozen protocol, public data and revision

All design choices were made on IEEE 33 (120 data sets: 4 groundings × 3 resistance regimes × 2 noise levels × 5 seeds). Before evaluating the held-out feeders we wrote down seven predictions, the diagnostics and code checksums; each prediction was to be judged separately on the held-out feeders (same factorial, three new seeds) and on public data. "Helped" and "harmed" mean $\Delta$ARI above $0.02$ or below $-0.02$. The time stamp is a local sandbox clock; there is no external registration.

**Public data.** 23 classification tasks from PMLB [31], chosen by a rule fixed beforehand: all features continuous, 150–6000 samples, 4–100 features, 2–10 classes, deprecated duplicates excluded. Each has five seeds (115 data sets), at most 2000 samples per seed; $k$ is the number of classes. The seed changes algorithm randomness and, for large tasks, the subsample.

**Inference.** The target is the mean over these fixed networks (or public tasks) and factor settings, not over a population of feeders. Intervals are 95 % percentile bootstrap (100 000 resamples; 10 000 for the area under the ROC curve, AUC). For fault data the resampling unit is a network–grounding–resistance cell (48 units), which keeps both noise levels and all seeds together: the generator reuses the same loads, fault locations, resistances and phases at both noise levels. For public data the unit is the task (23 units). No multiplicity correction is applied. Alternative units are reported in `results/inference_sensitivity.json`.

**Changes after peer review of the earlier version.** (i) The earlier bootstrap resampled the two noise levels as separate units, although they share scenarios. With that dependence respected, the earlier data gave intervals that included zero both for the mean SHAP change and for the comparison in P5. The unit above was chosen after seeing this. (ii) The earlier resonant coil was split equally between CIGRE's two sources, giving nominal compensation of about 73 % and 186 % instead of 105 %. (iii) The earlier load initialisation used three iterations without a convergence test, differing from the converged voltage by up to 0.0054 pu. We regenerated all fault data, refitted the three rule thresholds on the new development data (they did not change) and reran development and held-out suites. Prediction criteria and weighting methods are unchanged. **The corrected held-out results are therefore not a prospective test: the same scenarios had been analysed before.** The effect of the corrections is in `results/revision_effect.json`: for load convergence alone (270 held-out data sets), mean k-means ARI of the five main rules changed by at most 0.002, but individual values changed by more than 0.02 in 1.5 % (unweighted) to 22.6 % (W-k-means) of data sets. For resonant CIGRE (18 data sets, both corrections), mean ARI changed by at most 0.016.

**Other deviations after the original freeze.** A sparse linear solver replaced a dense one, and checkpointing was added. A first held-out run was stopped for speed without saving or inspecting results. The first public-data run was interrupted near its end; the earlier version reported it as not completed. It was resumed for this version from per-data-set checkpoints, using weighting and evaluation code identical to the frozen files; before resuming, only task names and seeds were read from the checkpoints. Sensitivity runs and a synthetic experiment that had been planned in code are not reported. Breakdowns by grounding, within-regime AUC and reversal counts are exploratory.

## 4. What a re-weighting can and cannot reverse

Let $Z\in\mathbb R^{N\times d}$ have centred columns with equal sums of squares $N$. For a partition $c$ into $k$ groups, let $a_j(c)\in[0, 1]$ be the between-group share of feature $j$'s sum of squares ($a_j=\eta_j^2$). Multiplying feature $j$ by $w_j$ gives metric weights $v_j=w_j^2$ (not all zero). The share of weighted variance explained by $c$ is

$$
R_v(c)=\frac{\sum_j v_j\,a_j(c)}{\sum_j v_j}.
$$

The k-means cost on the weighted data is $N\left(\sum_j v_j\right)\left(1-R_v(c)\right)$, so for fixed $v$ a lower cost means a larger $R_v$. Write $\bar a(c)$ and $\bar v$ for averages **over features**, and $\mathrm{cov}$, $\mathrm{var}$ for the corresponding population covariance and variance. Directly from the definition,

$$
R_v(c)=\bar a(c)+\frac{\mathrm{cov}(v,a(c))}{\bar v}. \qquad (1)
$$

**Proposition 1 (self-confirmation).** If $v_j=g(a_j(c_0))$ for a non-negative, non-decreasing $g$, then $R_v(c_0)\ge R_{\mathbf 1}(c_0)$.

*Proof.* With $a_j=a_j(c_0)$,
$$
\mathrm{cov}(g(a),a)=\frac{1}{2d^2}\sum_{i,j}\left(g(a_i)-g(a_j)\right)(a_i-a_j)\ge 0,
$$
since every term is non-negative. Apply (1). $\square$

The inequality is strict if $g$ takes different values at two distinct $a_j$. It holds for **every** $c_0$, including a random one. Consequently the Calinski–Harabasz index of $c_0$, which increases with $R_v$ at fixed $N$ and $k$, cannot fall either. A higher weighted-space score of the pseudo-label partition is therefore no evidence that the weighting is right. The proposition does not cover the silhouette, or SHAP weights, which need not be monotone in $a_j$; for those the question is empirical.

**Proposition 2 (reversals).** For any partitions $c_0,c_1$ and any $v$, writing $a_0=a(c_0)$ and $a_1=a(c_1)$,
$$
R_v(c_0)-R_v(c_1)=(\bar a_0-\bar a_1)+\frac{\mathrm{cov}(v,\,a_0-a_1)}{\bar v}.
$$
In particular, for correlation-ratio weighting ($w_j=\eta_j(c_0)$, hence $v=a_0$, assuming $\bar a_0>0$), if $\mathrm{cov}(a_0,a_1)\le\mathrm{var}(a_0)$ then
$$
R_{a_0}(c_0)-R_{a_0}(c_1)\ge R_{\mathbf 1}(c_0)-R_{\mathbf 1}(c_1).
$$

*Proof.* Subtract (1) for the two partitions. For $v=a_0$ the added term is $(\mathrm{var}(a_0)-\mathrm{cov}(a_0,a_1))/\bar a_0\ge0$. $\square$

So, when $\mathrm{var}(a_0)>0$, if $c_0$ was ranked at least as high as $c_1$, $\eta$ weighting can reverse this only when the competitor's profile has a regression slope above one on $c_0$'s profile: it must lean even more strongly on the features that distinguish $c_0$. A competitor carried by other features (zero or negative covariance) cannot overtake it. If $a_0$ is constant, the weighting is uniform and changes no ranking. These statements compare two given partitions under the full-space k-means cost. They do not describe Lloyd's local optima, the PCA step, Ward or GMM, and do not say that the clustering output stays equal to $c_0$. A numerical check on 20 000 random cases found no violation; it only guards against algebra or coding errors.

## 5. Results

### 5.1 Pre-specified predictions

| | Prediction (abridged) | Held-out feeders | | Public data | |
|---|---|---|---|---|---|
| P1 | SHAP metric does not lower the explained share of $c_0$ in ≥95 % of sets; silhouette of $c_0$ rises in ≥90 % of harmed sets | 99.0 %; 97.3 % | held | 92.2 %; 65.4 % | **failed** |
| P2 | Upper CI limit of mean SHAP $\Delta$ARI below $+0.02$ | $[-0.003, 0.036]$ | **failed** | $[-0.044, 0.019]$ | held |
| P3 | Share harmed by $\eta$ ≥10 points below SHAP | 1.0 % vs. 25.3 % | held | 7.8 % vs. 22.6 % | held |
| P4 | W-k-means minus SHAP, CI above 0 | $+0.081$ $[0.054, 0.110]$ | held | $-0.017$ $[-0.061, 0.025]$ | **failed** |
| P5 | "$\eta$ ranking, SHAP spread" minus SHAP, CI above 0 | $+0.018$ $[0.002, 0.033]$ | held | $-0.002$ $[-0.018, 0.016]$ | **failed** |
| P6 | If unweighted ARI ≥0.95, SHAP changes it by ≤0.02 in ≥95 % | 85.2 % of 54 | **failed** | no such data set | not evaluable |
| P7 | Primary diagnostic AUC ≥0.70 | 0.83 $[0.70, 0.92]$ | held | 0.46 $[0.00, 0.95]$ | **failed** |
| P7b | Secondary diagnostic AUC ≥0.70 | 0.70 (0.697) $[0.53, 0.84]$ | **failed** | 0.71 $[0.29, 0.99]$ | held |

Among the seven numbered predictions, five held and two failed on the feeders; on public data three held, three failed and one was not evaluable. P7b is the secondary diagnostic. P3 is a criterion on the point difference; on public data its interval reaches zero ($[0.00, 0.31]$). P2 holding on public data bounds the mean gain; it does not show harm on average. P5 on the feeders has a lower limit close to zero. All eight violations of P6 were improvements, from ARI 0.955–0.971 to at least 0.987; the prediction was still wrong.

### 5.2 Held-out feeders: average gain and risk differ

![Left: mean change in k-means ARI with 95 percent confidence intervals for each weighting rule on 288 held-out data sets. Right: percentage of data sets helped and harmed. W-k-means has the largest label-free gain; one-step SHAP has a small change whose interval includes zero, with similar shares helped and harmed; correlation-ratio weighting rarely harms.](supplement/figure-1.png)

**Figure 1.** Held-out feeders, k-means. Only the entry marked "uses labels" sees true classes. Values are in `results/summary_methods.csv`.

| Rule (k-means) | Mean ARI | Mean $\Delta$ [95 % CI] | Helped | Harmed |
|---|---|---|---|---|
| Unweighted | 0.497 | – | – | – |
| SHAP, one step | 0.512 | 0.015 [−0.003, 0.036] | 23.3 % | 25.3 % |
| Forest Gini | 0.501 | 0.004 [−0.010, 0.020] | 19.1 % | 26.0 % |
| PCA loadings | 0.516 | 0.019 [−0.001, 0.040] | 20.8 % | 11.1 % |
| $\eta$ | 0.514 | 0.018 [0.010, 0.026] | 19.8 % | 1.0 % |
| $\eta$ ranking, SHAP spread | 0.530 | 0.033 [0.019, 0.049] | 34.7 % | 6.6 % |
| SHAP ranking, $\eta$ spread | 0.502 | 0.005 [0.000, 0.011] | 11.8 % | 5.9 % |
| W-k-means | 0.593 | 0.096 [0.066, 0.128] | 59.4 % | 9.7 % |
| SHAP on true labels | 0.638 | 0.141 [0.112, 0.171] | 80.2 % | 1.4 % |

SHAP's mean exceeded Gini's by 0.011 [0.002, 0.023], a small difference between two importance measures from forests with the same settings. We detected no mean difference between $\eta$ and SHAP (0.002 [−0.019, 0.021]); this is not an equivalence test. Their risk differed. SHAP weights were much more uneven (mean coefficient of variation 0.61, against 0.16 for $\eta$), yet that spread applied to the $\eta$ ranking did better than SHAP. Both hybrids still harmed more often than $\eta$, so ranking and spread interact. PCA-loading weights were nearly uniform (0.08).

**The low harm rate of $\eta$ is specific to k-means.** With Ward linkage, SHAP and $\eta$ harmed 34.4 % and 18.8 % of data sets, with mean changes 0.014 [−0.007, 0.036] and 0.016 [0.004, 0.029]. With GMM they harmed 29.5 % and 21.2 %, with mean changes 0.017 [−0.017, 0.054] and 0.015 [−0.001, 0.032]. Five SHAP rounds did not improve on one (k-means difference −0.007 [−0.015, 0.001]). Permutation importance and random weights lowered mean k-means ARI.

W-k-means optimises weights and partition jointly from several starts and picks a solution by its own objective. Our experiment does not isolate which of these ingredients, or its lack of a PCA step, produces its advantage on the feeders.

### 5.3 The weighted space agrees with itself on the feeders

![Scatter plot of 288 held-out data sets: the horizontal axis is the change in the initial partition's own explained-variance share under the SHAP metric, almost always positive; the vertical axis is the change in agreement with true fault types, which is positive, near zero or negative.](supplement/figure-2.png)

**Figure 2.** The pseudo-label partition's own explained share rose or held in 285 of 288 data sets under SHAP weighting, including most of those where agreement with the fault types fell.

Although SHAP is outside Proposition 1, on the feeders it behaved almost as the proposition describes. The silhouette of $c_0$ rose in 96.9 % of data sets and in 71 of the 73 harmed ones. The surrogate forest's out-of-bag accuracy was never below 0.955 (median 0.989), averaging 0.981 in harmed and 0.986 in helped sets. High surrogate fidelity did not certify the partition: it measures how well the forest predicts $c_0$. SHAP weights agreed only moderately with $\eta^2$ (mean Spearman correlation 0.55), and less with SHAP weights computed from true labels (0.32). On public data the pattern was weaker (P1 failed).

**Why the wrong partition tends to stay preferred (exploratory, uses labels).** In all 234 feeder data sets with unweighted ARI below 0.9, the plain full-space objective ranked $c_0$ above the true class partition, so minimising that objective harder would not by itself select the true classes over $c_0$. In 163 of them the condition of Proposition 2 held with the true partition as competitor, so $\eta$ re-weighting could not narrow that preference (to the rounding precision of stored values). The $\eta$ metric ranked truth above $c_0$ in 5 of 234 and the SHAP metric in 16. This compares two partitions; it does not bound the ARI after re-clustering.

### 5.4 A diagnostic that did not transfer

The primary diagnostic is the explained share of $c_0$ in the SHAP-weighted metric. Among the 140 feeder data sets that changed by more than 0.02, higher values predicted help rather than harm with AUC 0.83. That the share *rises* says little (Proposition 1); its *level* differs between data sets. The level is strongly rank-correlated with unweighted ARI (0.87), so it may mainly indicate how well separated the problem already is. Within resistance regimes the AUC was 0.89 (high, 69 sets), 0.83 (moderate, 59) and 0.80 (low, 12). The plain share had AUC 0.71 and subsample stability of $c_0$ 0.45. **On public data the primary diagnostic failed** (AUC 0.46, 41 changed data sets, very wide interval). It should not be used as a general rule.

### 5.5 Grounding, fault resistance and strong references

![Three panels, one per fault-resistance range, showing mean ARI by grounding type for unweighted clustering, SHAP weighting, W-k-means, a threshold rule and a supervised forest. The supervised forest is near one except for solid grounding at high resistance; unsupervised results fall sharply with resistance, especially for solid and resistor grounding.](supplement/figure-3.png)

**Figure 3.** Held-out k-means results by grounding and fault resistance. Values are in `results/confirm_by_grounding.csv`.

Grounding changed the sign of the typical effect. Under resonant grounding SHAP weighting helped 40.3 % and harmed 16.7 % of sets (mean $+0.059$). Under resistor grounding it helped 5.6 % and harmed 47.2 % ($-0.023$). Mean changes were $+0.024$ with isolated and $+0.002$ with solid neutrals. At 100–1000 Ω with solid or resistor grounding, mean ARI of unweighted, PCA-, SHAP- and $\eta$-weighted k-means and of W-k-means stayed below 0.09. There the supervised forest still averaged about 0.97 (resistor) and 0.78 (solid): for resistor grounding in particular, the features retained class information these unsupervised rules did not recover.

Across held-out sets the supervised reference averaged ARI 0.976 and the threshold rule 0.702, above unweighted k-means (0.497), W-k-means (0.593) and SHAP weights learned from true labels followed by clustering (0.638). The rule embeds engineering knowledge and development labels, so it is not an unsupervised competitor. Clustering scores here should be judged against physics-based alternatives, not only against unweighted clustering.

### 5.6 Public data

| Rule (k-means, 115 data sets, 23 tasks) | Mean ARI | Mean $\Delta$ [95 % CI] | Helped | Harmed |
|---|---|---|---|---|
| Unweighted | 0.249 | – | – | – |
| SHAP, one step | 0.239 | −0.011 [−0.044, 0.019] | 13.0 % | 22.6 % |
| PCA loadings | 0.252 | 0.003 [−0.010, 0.023] | 4.3 % | 11.3 % |
| $\eta$ | 0.259 | 0.010 [−0.001, 0.023] | 20.9 % | 7.8 % |
| W-k-means | 0.222 | −0.027 [−0.075, 0.020] | 19.1 % | 29.6 % |
| SHAP on true labels | 0.297 | 0.047 [0.009, 0.085] | 46.1 % | 7.0 % |

No label-free rule in this table showed a mean gain distinguishable from zero. $\eta$ again harmed less often than SHAP with k-means. W-k-means' large feeder advantage did not appear, nor did the advantage of the hybrid ranking. The own-partition share rose or held in 92.2 % of data sets and the silhouette of $c_0$ rose in 86.1 % overall, but in only 65.4 % of harmed ones. With 23 tasks, intervals are wide; these results do not establish equivalence between methods.

## 6. Limitations and scope

- **Simulated fault data.** All fault results are from steady-state simulations of radial feeders with perfect synchronized observability. They include no distributed generation, islanding, meshed operation, transients, arcing nonlinearity, unbalanced pre-fault loading, instrument-transformer behaviour or field data. Unbalance in real networks would blur the zero- and negative-sequence signatures.
- **Public data and sensitivity.** The public tasks are a rule-selected set, several of them related (for example variants of the same generator or source), and they were treated as independent units. No sensitivity analysis was run for capacitive current, $R_0/R_1$ and $X_0/X_1$, source strength, noise beyond 0 and 1 %, sample size, forest size, SHAP sample size, PCA threshold or baseline hyperparameters.
- **Revision.** Corrected feeder results are not prospective, and the resampling unit was fixed after review. With 12 grounding–resistance units, the P5 criterion still held, as it did with 144 scenario units.
- **Few independent networks.** Four held-out feeders share modelling assumptions. Cell-level intervals understate between-network uncertainty. Mean unweighted-to-SHAP ARI by feeder was 0.434→0.472 (IEEE 69), 0.512→0.545 (141-bus), 0.589→0.591 (85-bus) and 0.453→0.439 (CIGRE).
- **Fixed settings.** $k$ was known; baselines were not tuned. Cross-network transfer was not studied.
- **Theory.** Propositions 1 and 2 are algebraic and narrow. They give no bound on ARI and no guarantee for any algorithm's output.

**Practical reading:** do not validate a pseudo-label weighting by scores of its own pseudo-labels or by surrogate accuracy; report the share of cases harmed as well as the mean; and include correlation-ratio weighting, W-k-means and, where one exists, a domain rule as baselines. Do not assume that findings from one simulated family carry over to other data.

## 7. Reproducibility

The supplement contains the solver, feature and weighting code, the original frozen protocol with an untouched copy of the code it hashed, corrected development, held-out and public results, selected results of the earlier version (`results_v1/`), and analysis and figure scripts. Feeder and PMLB files are downloaded and checked by SHA-256; CIGRE data come from the pinned pandapower package. The simulator was revalidated after correction (`results/validation.json`). `README.md` gives commands, versions and expected outputs.

## References

[1] C. Ospina Hincapié, J. E. Candelo Becerra, F. Bolaños Martínez. SHAP-weighted unsupervised fault classification in distribution networks: a comparison with PCA-based feature weighting. Unpublished manuscript, 2026 (not publicly available; no URL or DOI).

[2] F. Galis, D. M. Onchis, C. Istin. Refining filter global feature weighting for fully unsupervised clustering. Applied Sciences 15(16):9072, 2025. https://doi.org/10.3390/app15169072

[3] J. Z. Huang, M. K. Ng, H. Rong, Z. Li. Automated variable weighting in k-means type clustering. IEEE TPAMI 27(5):657–668, 2005. https://doi.org/10.1109/TPAMI.2005.95

[4] S. Lundberg, S.-I. Lee. A unified approach to interpreting model predictions. NeurIPS, 2017. https://arxiv.org/abs/1705.07874

[5] S. M. Lundberg, G. Erion, H. Chen, A. DeGrave, J. M. Prutkin, B. Nair, R. Katz, J. Himmelfarb, N. Bansal, S.-I. Lee. From local explanations to global understanding with explainable AI for trees. Nature Machine Intelligence 2:56–67, 2020. https://doi.org/10.1038/s42256-019-0138-9

[6] R. C. de Amorim. A survey on feature weighting based K-means algorithms. Journal of Classification 33:210–242, 2016. https://doi.org/10.1007/s00357-016-9208-4

[7] D. M. Witten, R. Tibshirani. A framework for feature selection in clustering. Journal of the American Statistical Association 105(490):713–726, 2010. https://doi.org/10.1198/jasa.2010.tm09415

[8] R. J. Fawley, R. C. de Amorim. Shapley-inspired feature weighting in k-means with no additional hyperparameters. arXiv:2508.07952, 2025. https://arxiv.org/abs/2508.07952

[9] Z. Li, Y. Yang, J. Liu, X. Zhou, H. Lu. Unsupervised feature selection using nonnegative spectral analysis. AAAI 26(1):1026–1032, 2012. https://doi.org/10.1609/aaai.v26i1.8289

[10] J. G. Dy, C. E. Brodley. Feature selection for unsupervised learning. Journal of Machine Learning Research 5:845–889, 2004. https://jmlr.org/papers/v5/dy04a.html

[11] L. W. Yerbury, R. J. G. B. Campello, G. C. Livingston, M. Goldsworthy, L. O'Neil. On the use of relative validity indices for comparing clustering approaches. arXiv:2404.10351, 2024. https://arxiv.org/abs/2404.10351

[12] N. Kriegeskorte, W. K. Simmons, P. S. F. Bellgowan, C. I. Baker. Circular analysis in systems neuroscience: the dangers of double dipping. Nature Neuroscience 12:535–540, 2009. https://doi.org/10.1038/nn.2303

[13] L. L. Gao, J. Bien, D. Witten. Selective inference for hierarchical clustering. Journal of the American Statistical Association 119(545):332–342, 2024. https://doi.org/10.1080/01621459.2022.2116331

[14] W.-C. Chang. On using principal components before separating a mixture of two multivariate normal distributions. Journal of the Royal Statistical Society, Series C 32(3):267–275, 1983. https://doi.org/10.2307/2347949

[15] X. He, D. Cai, P. Niyogi. Laplacian score for feature selection. Advances in Neural Information Processing Systems, 507–514, 2005. https://papers.nips.cc/paper/2909-laplacian-score-for-feature-selection

[16] D. Cai, C. Zhang, X. He. Unsupervised feature selection for multi-cluster data. KDD, 333–342, 2010. https://doi.org/10.1145/1835804.1835848

[17] F. Locatello, S. Bauer, M. Lucic, G. Rätsch, S. Gelly, B. Schölkopf, O. Bachem. Challenging common assumptions in the unsupervised learning of disentangled representations. ICML, PMLR 97:4114–4124, 2019. https://proceedings.mlr.press/v97/locatello19a.html

[18] J. Oelhaf, G. Kordowich, A. Maier, J. Jäger, S. Bayer. Unsupervised clustering for fault analysis in high-voltage power systems using voltage and current signals. arXiv:2505.17763, 2025. https://arxiv.org/abs/2505.17763

[19] L. Hubert, P. Arabie. Comparing partitions. Journal of Classification 2:193–218, 1985. https://doi.org/10.1007/BF01908075

[20] L. Breiman. Random forests. Machine Learning 45:5–32, 2001. https://doi.org/10.1023/A:1010933404324

[21] F. Pedregosa, G. Varoquaux, A. Gramfort, V. Michel, B. Thirion, O. Grisel, M. Blondel, P. Prettenhofer, R. Weiss, V. Dubourg, J. Vanderplas, A. Passos, D. Cournapeau, M. Brucher, M. Perrot, É. Duchesnay. Scikit-learn: machine learning in Python. Journal of Machine Learning Research 12:2825–2830, 2011. https://jmlr.org/papers/v12/pedregosa11a.html

[22] G. Chicco, A. Mazza. 100 years of symmetrical components. Energies 12(3):450, 2019. https://doi.org/10.3390/en12030450

[23] M. E. Baran, F. F. Wu. Network reconfiguration in distribution systems for loss reduction and load balancing. IEEE Transactions on Power Delivery 4(2):1401–1407, 1989. https://doi.org/10.1109/61.25627

[24] M. E. Baran, F. F. Wu. Optimal capacitor placement on radial distribution systems. IEEE Transactions on Power Delivery 4(1):725–734, 1989. https://doi.org/10.1109/61.19265

[25] D. Das, D. P. Kothari, A. Kalam. Simple and efficient method for load flow solution of radial distribution networks. International Journal of Electrical Power & Energy Systems 17(5):335–346, 1995. https://doi.org/10.1016/0142-0615(95)00050-0

[26] H. M. Khodr, F. G. Olsina, P. M. De Oliveira-De Jesus, J. M. Yusta. Maximum savings approach for location and sizing of capacitors in distribution systems. Electric Power Systems Research 78(7):1192–1203, 2008. https://doi.org/10.1016/j.epsr.2007.10.002

[27] R. D. Zimmerman, C. E. Murillo-Sánchez, R. J. Thomas. MATPOWER: steady-state operations, planning, and analysis tools for power systems research and education. IEEE Transactions on Power Systems 26(1):12–19, 2011. https://doi.org/10.1109/TPWRS.2010.2051168

[28] CIGRE Task Force C6.04. Benchmark systems for network integration of renewable and distributed energy resources. Technical Brochure 575, 2014. https://www.e-cigre.org/publications/detail/575-benchmark-systems-for-network-integration-of-renewable-and-distributed-energy-resources.html

[29] L. Thurner, A. Scheidler, F. Schäfer, et al. pandapower: an open-source Python tool for convenient modeling, analysis and optimization of electric power systems. IEEE Transactions on Power Systems 33(6):6510–6521, 2018. https://doi.org/10.1109/TPWRS.2018.2829021

[30] DSS-Extensions. OpenDSSDirect.py (software). https://github.com/dss-extensions/OpenDSSDirect.py

[31] J. D. Romano, T. T. Le, W. La Cava, J. T. Gregg, D. J. Goldberg, P. Chakraborty, N. L. Ray, D. Himmelstein, W. Fu, J. H. Moore. PMLB v1.0: an open-source dataset collection for benchmarking machine learning methods. Bioinformatics 38(3):878–880, 2022. https://doi.org/10.1093/bioinformatics/btab727
