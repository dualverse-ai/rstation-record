# Closing the evaluation gaps of machine-learning operation support for power systems: safety-oriented fast load flow and a measured propose-and-verify loop for line-switching remedies

## 1. Problem and contribution

Donnot, Guyon, Schoenauer, Panciatici and Marot [1] (arXiv:1709.09527, 2017) described a programme for machine-learning support of grid operators: (i) extract remedial topological actions from operating history, (ii) a neural network (M1) that approximates load flow quickly, and (iii) a model (M2) that recommends substations or actions after a violation, with a simulator verifying what the learning components propose. They tested M1 only on IEEE 30 and 118 with one disconnected line, reported mean errors of about 1 to 2 % and speed-ups of 80 and 450 times, and did not evaluate M2. Their history data are not public. This paper is built on that preprint as its base and asks four questions it left open, using public test networks and exact simulation:

1. Does a fast load-flow model that is accurate on average also detect thermal-limit violations (recall, worst case), and does that survive topologies with more open lines than were trained on?
2. Does a full N-1 screening with M1 keep its promise on contingency-level classification?
3. How well does an M2-type recommender, trained on labels from exhaustive exact search, put a verified remedy first, compared with random, sensitivity and DC-screening baselines, under a budget of exact verifications?
4. When does the extra cost of generating data and training pay off (break-even number of queries)?

We do not claim a new method. The contribution is a reproducible evaluation with pre-specified predictions, reported whether they hold or fail. **Scope:** all grids are standard public test cases, the load flow is steady-state AC without reactive limits, the only remedial action is opening one additional line, and no RTE data are used. The authors of [1] are not co-authors and have not reviewed this work.

## 2. Related work and distinction

The guided-dropout model of the same group [2] (arXiv:1801.09870) targets N-1 and N-2 load flows with a single network architecture and already compares topology extrapolation with DC load flow; we evaluate a plain multilayer perceptron, as the preprint did, so what is added here lies in safety-oriented metrics (violation recall, worst-case error, false-alarm rate) and in the controlled comparisons below, not in the surrogate itself. Test cases come from MATPOWER [4] as bundled in pandapower [3].

Corrective transmission switching with AC verification is older than the preprint. Li et al. [5] (arXiv:1604.05570) describe, in their Sections IV.B and IV.C, a candidate-generation heuristic in which every switchable branch is enumerated exhaustively on training cases, the actions found beneficial are pooled into one candidate list, and that list is applied to test cases and checked with AC power flow; they define a "depth" measure as the position of the beneficial solution in the candidate list, averaged over contingencies that have one. Their criterion is a reduction of violations (beneficial if the reduction exceeds a threshold), and results on large operational systems are in the companion paper [6] (arXiv:1604.05571). Our verifications-to-first-success measure (Table 5b) is close in spirit to their depth. The differences are these: the success criterion here is complete clearance of every thermal violation after a verified AC solution, not a reduction; the candidate orderings compared here are learned (MLP, ridge), physical (DC sensitivity, DC full screening) and surrogate-based (M1), against exact exhaustive labels, with success@B as a function of the verification budget; and the evaluation covers the M1 and M2 components proposed in [1] on public cases with replicated runs. We did not reproduce [5, 6], we did not use their candidate lists or datasets, and we do not claim superiority over their methods; we also did not perform a systematic literature search, so further related work may exist.

 3. Methods

**Networks and exact solver.** Development network: IEEE 30 (case30, 41 branches). Confirmation networks, not used for any design decision: case39, case57, case118 (46, 80, 186 branches including transformers), loaded from the pinned pandapower 3.5.6 wheel (files and SHA-256 in `data/manifest.json`). Exact load flow is an in-house polar Newton-Raphson (`code/pf.py`) with a maximum power mismatch below 1e-9 pu, at most 30 iterations, and an explicit not-converged flag. We compared it with pandapower on the base case, five random single outages, and three random topologies each with two and four open lines at load factor 1.0 and at 1.2 (`code/validate.py`, `results/validation.json`): on case30, 39 and 57 the largest branch-flow difference over 49 compared cases is 7.1e-11 MVA; on case118 it is 0.030 MVA against flows up to 609 MVA, and its cause is unresolved (we did not run a diagnostic). In 5 of 72 cases at least one solver did not converge; both solvers agreed on convergence in every case.

**Scenarios, limits, violations.** A scenario scales all loads by a factor drawn uniformly from 0.9 to 1.2, with independent log-normal bus noise (sigma 0.1) and generator noise (0.05); the slack absorbs losses. Thermal limits are not provided by the cases. The implemented limit of branch $i$ is $r_i = \max(1.4\, m_i,\; 0.25\, \bar m)$, where $m_i$ is the largest apparent power (maximum over both ends) of branch $i$ over 300 calibration scenarios with load factor 0.8 to 1.2 and $\bar m$ is the mean of $m_i$ over branches; the floor is one quarter of the mean of the calibration maxima, not of the scaled limits. The floor binds only on branches that are lightly loaded in all calibration scenarios, so it affects which lightly loaded branches can ever violate, not the heavily loaded ones; we did not run a sensitivity analysis of it. These constants were tuned on case30 only so that violations occur and some are remediable. A violation is a loading above 1.0. Scenarios whose load flow does not converge are excluded from M1 data and counted (Table 7); in M2 a candidate action whose load flow does not converge is a failed action. Every failed solve is retried once from a flat start with up to 100 iterations (same tolerance); retries and rescues are counted by phase in Table 7.

**M1 (fast load flow).** Multilayer perceptron (two hidden layers of 256 units, early stopping, scikit-learn 1.9.1) mapping net active injections, reactive loads and the branch status vector to the loading of every branch. M1 training data: 6000 exact solutions with $k$ open lines, $k$ uniform in {0, 1, 2} (islanding excluded), plus 600 validation solutions of the same distribution. M1-pre is the preprint's setting, trained on $k \le 1$: it has the same architecture, the same number of training examples (6000, $k$ uniform in {0, 1}) and its own 600 validation solutions with $k \le 1$, on which its own safety margin is calibrated; the comparison of M1 with M1-pre therefore changes the topology coverage only (Table 3b gives the sizes and margins). Test sets: 300 scenarios for each $k$ from 0 to 4 ($k = 3, 4$ are extrapolation for both). Baseline: DC power flow with the same limits. A validation-calibrated safety margin lowers the alarm threshold to $1-d$, with $d$ the smallest value on a grid of 0.01 giving 0.99 line-level recall on the model's own validation set (chosen separately for M1, M1-pre and DC). False-alarm rate is the share of non-violating closed branches flagged.

**Full N-1.** Per replicate, 60 scenarios times every eligible outage (a non-islanding single outage; 35, 79 and 177 on case39, 57 and 118), exact solution as truth. A contingency counts as violating if any branch exceeds 1.0.

**M2 and the verification loop.** State: scenario plus one outage c leaving at least one violation. Candidates: opening any further branch that does not island the grid (most branches). Truth: exhaustive exact solution for every candidate; success means converged (after the flat-start retry) and all loadings at most 1.0. "No remedy" below therefore means no remedy found by this solver under these tolerances, not a proof of infeasibility. M2 inputs are injections, reactive loads, the outage one-hot vector and the observed loadings; outputs are the post-action maximum loading of each candidate (non-converged or islanding set to 3.0), learned from 300 violated training states with an MLP (two layers of 256) and, as a baseline, ridge regression. Candidates are tried in ranked order, each costing one exact solution; success@B is the share of solvable test states solved within B tries. Orderings: random (exact hypergeometric expectation); DC sensitivity (post-action DC loading of the most overloaded branch); DC full screening (maximum post-action DC loading over all branches, via line-outage distribution factors); M1 screening (M1 applied to each two-line topology). The test set is the first 40 solvable violated states generated (cap 400 violated states); unsolvable states are reported as a share and excluded from success@B because no ordering can solve them.

**Cost accounting.** Times are measured in one Python process (single thread, two jobs on two cores, so timings are noisy and platform dependent). Training and evaluation costs are counted separately. M1 fixed cost is the time to generate its 6000 training and 600 validation exact solutions plus its training time. M2 fixed cost is the exact solves and time needed to label its 300 training states (every candidate action of each state is solved); the exhaustive labelling of the evaluation states is an evaluation cost and is reported separately (Table 6b). Break-even $N^*$ is the fixed cost divided by the saving per query. Two deployment settings are kept apart: single-query latency (one state per M1 call, measured over 100 calls) and batched throughput (a batch of 500 states). For full N-1 screens, the saving per screen is over the eligible outages of the network, and two cases are separated: a surrogate-only screen in which M1 replaces every exact solve, and an operational filter in which the contingencies flagged by M1 with its safety margin are verified exactly (the flagged share is measured per network; contingencies M1 does not flag are not verified, so misses remain). The exact solver is our own dense numpy code, which is faster than pandapower for small cases, so $N^*$ would be smaller against a slower baseline.

**Replication and inference.** The independent unit is the replicate: 3 per network, each with its own seeds for limit calibration, scenarios, train and test data, and model initialisation. Within a replicate, test samples share a trained model and are not treated as independent for network-level claims. Intervals are t-intervals over replicates (two degrees of freedom, so wide). With three networks, no inference across networks is attempted; a prediction is judged on the network-level means in each network. The ratio of the 99th percentile of the per-scenario maximum error to the mean error is used only to show a gap between average and extreme errors; it is not evidence of a heavy-tailed error distribution.

**Protocol status.** Eleven predictions, P1 to P11, with 13 criteria because P3 and P5 have two parts, were written (`protocol.md`, unedited, with SHA-256 of the original code in `frozen_hashes.txt`) after the development runs on case30 and before any confirmation network was run; thresholds were informed by case30. A pilot run (replicate 9, not reported) set the limit margin and load range. **This is a revised version.** After peer review of the first version, four criteria were amended and the confirmation experiments were rerun with corrected code (`protocol_revision.md`): P4 now compares M1 with an equal-size M1-pre, P9 uses single-query latency, P10 uses the eligible outages and the surrogate-only screen, and the wording of P11 is solver-conditional; cost counters were separated into training and evaluation; and a flat-start retry was added for failed solves. Results for these four criteria, and all numbers in this version, are therefore not prospective: the design of the rerun was set after seeing the first-version results and the review. The other criteria keep their original definitions and thresholds; their values changed only through the rerun (the random streams changed because the equal-size M1-pre needs additional data). The first-version summaries are kept in `results_v1/`.

## 4. Results

### 4.1 Pre-specified predictions

| ID | Prediction (pre-specified) | case39 | case57 | case118 | Verdict |
|---|---|---|---|---|---|
| P1 | M1 MAE (k=1 open line, loading in pu of rating) < 0.5 x DC MAE | 0.185 (ok) | 0.125 (ok) | 0.171 (ok) | **holds** |
| P2 | M1 p99 of per-scenario worst-line error (k=1) >= 10 x its MAE | 17.676 (ok) | 21.531 (ok) | 32.841 (ok) | **holds** |
| P3a | M1 line-violation recall at k=2, threshold 1.0, < 0.95 | 0.910 (ok) | 0.898 (ok) | 0.840 (ok) | **holds** |
| P3b | M1 recall at k=4 with validation-calibrated safety margin (target 0.99 on k<=2) < 0.99 | 0.905 (ok) | 0.948 (ok) | 0.944 (ok) | **holds** |
| P4 | M1 (trained k<=2) MAE at k=3 < M1_pre (trained k<=1, same number of training examples) MAE at k=3 [amended after review] | -0.052 (ok) | -0.037 (ok) | -0.041 (ok) | **holds** |
| P5a | Full N-1: M1 contingency-level recall (plain threshold) < 0.99 | 0.976 (ok) | 0.970 (ok) | 0.926 (ok) | **holds** |
| P5b | Full N-1: M1 contingency F1 > DC contingency F1 (plain) | 0.011 (ok) | 0.132 (ok) | 0.013 (ok) | **holds** |
| P6 | M2-MLP success@3 minus random success@3 >= 0.20 | 0.301 (ok) | 0.298 (ok) | 0.079 (no) | **FAILS** |
| P7 | M2-MLP success@3 minus DC-sensitivity heuristic success@3 <= +0.05 (ML does not clearly beat physics) | -0.103 (ok) | -1.85e-17 (ok) | -0.417 (ok) | **holds** |
| P8 | Ridge M2 success@3 >= MLP M2 success@3 - 0.02 (in >= 2 of 3 networks) | 0.174 (ok) | 0.292 (ok) | 0.442 (ok) | **holds** |
| P9 | Single-query break-even of M1 vs exact AC > 1e4 queries (one state per M1 call, measured latency) [amended after review] | 1.11e+05 (ok) | 5.35e+04 (ok) | 2.79e+04 (ok) | **holds** |
| P10 | Full N-1 screening break-even < 1000 screens (surrogate only; eligible outages; batched) [amended after review] | 1.79e+03 (no) | 557 (ok) | 139 (ok) | **FAILS** |
| P11 | Share of violated states with no verified single line-opening remedy (solver-conditional) >= 0.5 | 0.908 (ok) | 0.825 (ok) | 0.842 (ok) | **holds** |

Table 1. Network-level mean over replicates; "ok" or "no" is whether the criterion holds in that network. 11 of 13 criteria held on the confirmation networks; P6, P10 failed. P6 failed because the MLP recommender's advantage over random order at three verifications was only 0.08 on case118 (threshold 0.20), against 0.30 and 0.30 on case39 and case57. P10 failed because the surrogate-only break-even was about 1794 N-1 screens on case39, above the threshold of 1000 (case57 557, case118 139). P4, P9, P10 and P11 were amended after review (Section 3), so their verdicts are not prospective. On development network case30 the same criteria gave 12 of 13 held (P8 counts as not held there only because its rule needs two networks).

### 4.2 Fast load flow: average accuracy versus safety

| Network | k | M1 MAE | DC MAE | M1-pre MAE | M1 p99 worst-line err | DC p99 | M1 recall | M1-pre recall | DC recall | M1 F1 | DC F1 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| case39 | 1 | 0.012 [0.010, 0.015] | 0.066 [0.062, 0.070] | 0.011 [0.010, 0.012] | 0.22 [0.17, 0.26] | 0.81 [0.76, 0.86] | 0.962 [0.935, 0.989] | 0.966 [0.954, 0.979] | 0.916 [0.867, 0.966] | 0.966 [0.947, 0.985] | 0.939 [0.901, 0.977] |
| case39 | 2 | 0.023 [0.019, 0.027] | 0.069 [0.066, 0.071] | 0.054 [0.048, 0.061] | 0.60 [0.16, 1.04] | 0.96 [0.88, 1.03] | 0.910 [0.883, 0.938] | 0.715 [0.662, 0.769] | 0.900 [0.837, 0.964] | 0.925 [0.917, 0.932] | 0.933 [0.909, 0.957] |
| case39 | 3 | 0.040 [0.036, 0.045] | 0.072 [0.067, 0.077] | 0.092 [0.087, 0.098] | 1.36 [0.75, 1.98] | 0.93 [0.78, 1.09] | 0.882 [0.841, 0.923] | 0.618 [0.536, 0.699] | 0.907 [0.885, 0.930] | 0.898 [0.882, 0.914] | 0.936 [0.929, 0.942] |
| case39 | 4 | 0.064 [0.058, 0.070] | 0.076 [0.069, 0.083] | 0.131 [0.117, 0.145] | 1.66 [1.21, 2.11] | 0.97 [0.94, 1.01] | 0.818 [0.786, 0.849] | 0.562 [0.448, 0.675] | 0.895 [0.868, 0.922] | 0.843 [0.816, 0.869] | 0.928 [0.912, 0.945] |
| case57 | 1 | 0.012 [0.009, 0.014] | 0.092 [0.090, 0.094] | 0.012 [0.010, 0.014] | 0.25 [0.23, 0.26] | 0.78 [0.58, 0.98] | 0.945 [0.884, 1.006] | 0.961 [0.937, 0.986] | 0.715 [0.657, 0.772] | 0.952 [0.935, 0.969] | 0.808 [0.769, 0.848] |
| case57 | 2 | 0.025 [0.022, 0.028] | 0.099 [0.097, 0.101] | 0.048 [0.043, 0.052] | 0.81 [0.19, 1.42] | 0.99 [0.60, 1.38] | 0.898 [0.861, 0.935] | 0.779 [0.742, 0.817] | 0.688 [0.544, 0.833] | 0.908 [0.871, 0.946] | 0.793 [0.702, 0.885] |
| case57 | 3 | 0.040 [0.028, 0.052] | 0.102 [0.097, 0.108] | 0.077 [0.067, 0.087] | 1.59 [0.05, 3.13] | 1.10 [0.55, 1.65] | 0.838 [0.809, 0.868] | 0.638 [0.589, 0.687] | 0.677 [0.651, 0.702] | 0.862 [0.853, 0.872] | 0.787 [0.771, 0.803] |
| case57 | 4 | 0.058 [0.045, 0.070] | 0.110 [0.100, 0.120] | 0.108 [0.095, 0.121] | 2.29 [1.60, 2.98] | 1.22 [0.93, 1.52] | 0.772 [0.744, 0.801] | 0.545 [0.506, 0.584] | 0.646 [0.609, 0.682] | 0.820 [0.799, 0.840] | 0.769 [0.745, 0.792] |
| case118 | 1 | 0.014 [0.013, 0.015] | 0.084 [0.081, 0.087] | 0.019 [0.018, 0.020] | 0.47 [0.32, 0.62] | 0.98 [0.85, 1.11] | 0.914 [0.898, 0.931] | 0.910 [0.901, 0.920] | 0.809 [0.697, 0.921] | 0.924 [0.909, 0.939] | 0.853 [0.796, 0.911] |
| case118 | 2 | 0.027 [0.025, 0.029] | 0.085 [0.082, 0.088] | 0.054 [0.051, 0.058] | 0.80 [0.39, 1.21] | 0.99 [0.84, 1.15] | 0.840 [0.810, 0.869] | 0.710 [0.687, 0.733] | 0.816 [0.762, 0.869] | 0.879 [0.845, 0.914] | 0.855 [0.835, 0.875] |
| case118 | 3 | 0.041 [0.039, 0.043] | 0.087 [0.085, 0.090] | 0.082 [0.077, 0.087] | 1.57 [1.16, 1.98] | 1.17 [1.07, 1.27] | 0.766 [0.723, 0.810] | 0.556 [0.476, 0.636] | 0.801 [0.756, 0.845] | 0.833 [0.789, 0.878] | 0.854 [0.823, 0.885] |
| case118 | 4 | 0.056 [0.053, 0.058] | 0.088 [0.086, 0.091] | 0.105 [0.099, 0.111] | 1.91 [1.48, 2.33] | 1.15 [1.01, 1.30] | 0.727 [0.652, 0.802] | 0.466 [0.386, 0.547] | 0.822 [0.747, 0.897] | 0.800 [0.767, 0.833] | 0.861 [0.827, 0.895] |

Table 2. Plain threshold 1.0. MAE and p99 of the largest per-scenario branch error are in per-unit of the limit; recall is line-level; mean [t-interval over three replicates, not truncated to the valid range, so some bounds exceed 1].

M1 reduced mean error well below DC power flow (P1: MAE at one open line 0.012-0.014 pu for M1 against 0.066-0.092 pu for DC). The largest error in a scenario is far above the mean error: the p99 of the per-scenario maximum is 18 to 33 times the MAE at one open line (P2), which shows a gap between average and extreme errors but not by itself a heavy-tailed error distribution. Line-level recall is 0.91-0.96 at one open line, 0.84-0.91 at two and 0.73-0.82 at four, so the model misses violations that matter most. At one open line M1 recall exceeds DC recall in all three networks (0.71-0.92 for DC). At three and four open lines, which are outside the training distribution, DC recall is higher than M1 recall on case39 and case118 (k = 4: M1 0.818 and 0.727 against DC 0.895 and 0.822), while M1 stays ahead on case57 (0.772 against 0.646). At four open lines M1's p99 worst-line error (1.66-2.29 pu) is larger than DC's (0.97-1.22 pu) in every network. A mean-error summary would hide this.

| Network | k | M1 recall (safe) | M1 false-alarm rate | M1-pre recall (safe) | M1-pre false-alarm rate | DC recall (safe) | DC false-alarm rate | M1 margin d | M1-pre margin d | DC margin d |
|---|---|---|---|---|---|---|---|---|---|---|
| case39 | 1 | 0.998 [0.989, 1.007] | 0.0081 [0.0056, 0.0106] | 0.989 [0.962, 1.016] | 0.0026 [-0.0006, 0.0057] | 0.995 [0.987, 1.003] | 0.0158 [-0.0142, 0.0458] | 0.09 | 0.03 | 0.17 |
| case39 | 2 | 0.986 [0.975, 0.997] | 0.0173 [0.0164, 0.0181] | 0.756 [0.652, 0.861] | 0.0065 [0.0003, 0.0128] | 0.976 [0.930, 1.021] | 0.0274 [-0.0199, 0.0747] | 0.09 | 0.03 | 0.17 |
| case39 | 3 | 0.957 [0.937, 0.977] | 0.0252 [0.0241, 0.0262] | 0.660 [0.522, 0.798] | 0.0130 [0.0035, 0.0225] | 0.984 [0.965, 1.003] | 0.0389 [-0.0268, 0.1046] | 0.09 | 0.03 | 0.17 |
| case39 | 4 | 0.905 [0.874, 0.935] | 0.0367 [0.0288, 0.0447] | 0.598 [0.414, 0.782] | 0.0255 [0.0075, 0.0435] | 0.977 [0.965, 0.989] | 0.0517 [-0.0383, 0.1417] | 0.09 | 0.03 | 0.17 |
| case57 | 1 | 0.999 [0.995, 1.003] | 0.0166 [-0.0035, 0.0368] | 0.996 [0.993, 1.000] | 0.0038 [0.0015, 0.0061] | 0.994 [0.980, 1.008] | 0.1281 [-0.2377, 0.4939] | 0.20 | 0.07 | 0.40 |
| case57 | 2 | 0.985 [0.958, 1.013] | 0.0326 [-0.0045, 0.0698] | 0.883 [0.840, 0.926] | 0.0055 [0.0021, 0.0089] | 0.989 [0.960, 1.018] | 0.1532 [-0.2180, 0.5243] | 0.20 | 0.07 | 0.40 |
| case57 | 3 | 0.966 [0.913, 1.018] | 0.0465 [-0.0110, 0.1039] | 0.763 [0.679, 0.847] | 0.0093 [0.0025, 0.0160] | 0.987 [0.975, 1.000] | 0.1650 [-0.1942, 0.5243] | 0.20 | 0.07 | 0.40 |
| case57 | 4 | 0.948 [0.897, 0.998] | 0.0654 [-0.0128, 0.1437] | 0.654 [0.598, 0.709] | 0.0153 [0.0086, 0.0220] | 0.983 [0.975, 0.990] | 0.1868 [-0.1652, 0.5389] | 0.20 | 0.07 | 0.40 |
| case118 | 1 | 0.998 [0.993, 1.003] | 0.0077 [-0.0004, 0.0157] | 0.989 [0.971, 1.007] | 0.0026 [0.0019, 0.0032] | 0.991 [0.985, 0.997] | 0.9091 [0.8948, 0.9234] | 0.23 | 0.13 | 0.82 |
| case118 | 2 | 0.990 [0.981, 0.999] | 0.0163 [0.0012, 0.0314] | 0.905 [0.849, 0.961] | 0.0043 [0.0026, 0.0059] | 0.994 [0.986, 1.002] | 0.9084 [0.8988, 0.9181] | 0.23 | 0.13 | 0.82 |
| case118 | 3 | 0.961 [0.932, 0.991] | 0.0201 [0.0005, 0.0397] | 0.754 [0.729, 0.779] | 0.0068 [0.0044, 0.0092] | 0.994 [0.989, 0.999] | 0.9052 [0.8927, 0.9178] | 0.23 | 0.13 | 0.82 |
| case118 | 4 | 0.944 [0.893, 0.995] | 0.0288 [0.0052, 0.0524] | 0.659 [0.642, 0.676] | 0.0121 [0.0067, 0.0175] | 0.996 [0.990, 1.002] | 0.9050 [0.8928, 0.9171] | 0.23 | 0.13 | 0.82 |

Table 3a. With each model's validation-calibrated safety margin (threshold 1 minus d, d set for 0.99 recall on that model's own validation set); false-alarm rate is the share of non-violating closed branches flagged. The margin raises M1 recall toward 0.99 on trained topologies (0.985-0.990 at two open lines) with a false-alarm rate of 0.016-0.033, but it does not transfer to four open lines (recall 0.90-0.95, P3b). The DC margin reaches recall about 0.99 at false-alarm rates that grow with network size: it is 0.03-0.91 at two open lines, and 0.91 on case118 where d = 0.82; a DC recall near 1 on that network is not a usable screen.

| Network | model | training examples (k=0,1,2) | validation examples | recall k=3 plain | false-alarm rate k=3 plain | MAE k=3 |
|---|---|---|---|---|---|---|
| case39 | M1 (k<=2) | 6000 | 600 | 0.882 [0.841, 0.923] | 0.0067 [0.0063, 0.0071] | 0.040 [0.036, 0.045] |
| case39 | M1-pre (k<=1) | 6000 | 600 | 0.618 [0.536, 0.699] | 0.0105 [0.0070, 0.0140] | 0.092 [0.087, 0.098] |
| case57 | M1 (k<=2) | 6000 | 600 | 0.838 [0.809, 0.868] | 0.0045 [0.0027, 0.0062] | 0.040 [0.028, 0.052] |
| case57 | M1-pre (k<=1) | 6000 | 600 | 0.638 [0.589, 0.687] | 0.0040 [0.0025, 0.0055] | 0.077 [0.067, 0.087] |
| case118 | M1 (k<=2) | 6000 | 600 | 0.766 [0.723, 0.810] | 0.0012 [0.0008, 0.0017] | 0.041 [0.039, 0.043] |
| case118 | M1-pre (k<=1) | 6000 | 600 | 0.556 [0.476, 0.636] | 0.0014 [0.0008, 0.0021] | 0.082 [0.077, 0.087] |

Table 3b. M1 against M1-pre, with the same architecture, the same number of training examples and each model's own validation set (recall and false-alarm rate at the plain threshold, k = 3). With equal training size, M1-pre does not have the lower MAE at three open lines in any network: M1's MAE is 0.040-0.041 pu against M1-pre's 0.077-0.092 pu (P4 holds), and its plain recall is 0.77-0.88 against 0.56-0.64. With its own calibrated margin, M1-pre reaches recall 0.76-0.91 at two open lines and 0.66-0.76 at three, against 0.985-0.990 and 0.957-0.966 for M1 (false-alarm rates in Table 3a). The comparison isolates topology coverage; it does not isolate the effect of the number of k = 1 examples, which differs between the two models (the distribution of k is in `results/raw`).

![Figure 1](supplement/figure-1.png)

Figure 1. Line-violation recall (top) and p99 of the worst-line error (bottom) against the number of open lines; lines are replicate means, dots are replicates.

### 4.3 Full N-1 screening

| Network | Model | threshold | contingency recall | contingency precision | contingency F1 | contingencies (violating) per replicate |
|---|---|---|---|---|---|---|
| case39 | m1 | plain | 0.976 [0.962, 0.989] | 0.982 [0.966, 0.998] | 0.979 [0.968, 0.990] | 2100 (935) |
| case39 | m1 | safe | 1.000 [1.000, 1.000] | 0.840 [0.796, 0.885] | 0.913 [0.887, 0.939] | 2100 (935) |
| case39 | dc | plain | 0.945 [0.929, 0.961] | 0.992 [0.990, 0.994] | 0.968 [0.960, 0.975] | 2100 (935) |
| case39 | dc | safe | 0.987 [0.974, 1.000] | 0.791 [0.557, 1.025] | 0.876 [0.726, 1.027] | 2100 (935) |
| case57 | m1 | plain | 0.970 [0.945, 0.996] | 0.979 [0.962, 0.996] | 0.975 [0.960, 0.990] | 4290 (1599) |
| case57 | m1 | safe | 1.000 [1.000, 1.000] | 0.660 [0.377, 0.943] | 0.791 [0.588, 0.995] | 4290 (1599) |
| case57 | dc | plain | 0.744 [0.725, 0.763] | 0.971 [0.942, 1.000] | 0.843 [0.821, 0.864] | 4290 (1599) |
| case57 | dc | safe | 1.000 [0.999, 1.001] | 0.438 [0.294, 0.582] | 0.607 [0.465, 0.750] | 4290 (1599) |
| case118 | m1 | plain | 0.926 [0.890, 0.962] | 0.954 [0.942, 0.965] | 0.940 [0.915, 0.964] | 10620 (3744) |
| case118 | m1 | safe | 0.998 [0.997, 0.999] | 0.596 [0.478, 0.714] | 0.746 [0.652, 0.839] | 10620 (3744) |
| case118 | dc | plain | 0.921 [0.900, 0.942] | 0.932 [0.896, 0.968] | 0.926 [0.919, 0.934] | 10620 (3744) |
| case118 | dc | safe | 1.000 [1.000, 1.000] | 0.353 [0.324, 0.381] | 0.521 [0.490, 0.552] | 10620 (3744) |

Table 4. Contingency-level classification, all eligible single outages of 60 scenarios per replicate.

At the plain threshold M1 misses 0.024, 0.030 and 0.074 of violating contingencies (case39, 57, 118; P5a), yet has a higher contingency F1 than DC (P5b), by a small margin on case39 and case118. With the safety margin M1 contingency recall is 0.998-1.000 at precision 0.60-0.84; DC with its margin reaches recall 0.987-1.000 at precision 0.35-0.79. M1 here is a screening filter: flagged contingencies need an exact check, and a miss is an undetected violation. With the margin M1 flags 0.53-0.59 of all contingencies, so the exact checks that follow remain a large share of the work (Section 4.5).

### 4.4 Recommending a remedy (M2) with exact verification

| Network | B | random | M2 MLP | M2 ridge | DC sensitivity | DC full screening | M1 screening |
|---|---|---|---|---|---|---|---|
| case39 | 1 | 0.07 [0.04, 0.10] | 0.27 [0.20, 0.33] | 0.47 [0.06, 0.88] | 0.10 [-0.11, 0.31] | 0.85 [0.72, 0.98] | 0.66 [0.20, 1.13] |
| case39 | 3 | 0.19 [0.12, 0.26] | 0.49 [0.21, 0.78] | 0.67 [0.35, 0.99] | 0.60 [0.36, 0.84] | 0.96 [0.86, 1.05] | 0.94 [0.80, 1.08] |
| case39 | 10 | 0.50 [0.38, 0.63] | 0.82 [0.64, 1.00] | 0.93 [0.90, 0.95] | 0.99 [0.94, 1.03] | 0.98 [0.91, 1.06] | 1.00 [1.00, 1.00] |
| case57 | 1 | 0.05 [0.03, 0.07] | 0.22 [0.18, 0.25] | 0.42 [0.32, 0.53] | 0.12 [0.02, 0.23] | 0.77 [0.69, 0.84] | 0.32 [0.22, 0.41] |
| case57 | 3 | 0.14 [0.10, 0.17] | 0.43 [0.40, 0.47] | 0.72 [0.50, 0.95] | 0.43 [0.36, 0.51] | 0.92 [0.88, 0.95] | 0.74 [0.61, 0.87] |
| case57 | 10 | 0.35 [0.29, 0.42] | 0.70 [0.48, 0.92] | 0.85 [0.66, 1.04] | 0.93 [0.74, 1.12] | 0.95 [0.89, 1.01] | 0.87 [0.62, 1.12] |
| case118 | 1 | 0.03 [0.01, 0.04] | 0.07 [-0.01, 0.14] | 0.47 [0.07, 0.86] | 0.38 [0.25, 0.51] | 0.81 [0.66, 0.95] | 0.33 [0.18, 0.49] |
| case118 | 3 | 0.08 [0.04, 0.12] | 0.16 [-0.10, 0.42] | 0.60 [0.33, 0.87] | 0.57 [0.45, 0.70] | 0.91 [0.81, 1.00] | 0.49 [0.24, 0.74] |
| case118 | 10 | 0.22 [0.13, 0.31] | 0.38 [0.05, 0.70] | 0.72 [0.54, 0.91] | 0.95 [0.89, 1.01] | 0.95 [0.89, 1.01] | 0.67 [0.63, 0.70] |

Table 5a. Share of solvable test states solved within B exact verifications; mean [interval over replicates].

| Network | solvable test states | valid candidates | successes per state | mean verifications to first success: random | M2 MLP | M2 ridge | DC sens. | DC full | M1 screen | unsolvable share |
|---|---|---|---|---|---|---|---|---|---|---|
| case39 | 36 | 33 | 2.3 | 12.6 [10.1, 15.1] | 5.4 [2.5, 8.4] | 3.6 [1.2, 6.0] | 3.6 [2.9, 4.2] | 1.5 [0.6, 2.3] | 1.7 [0.5, 2.9] | 0.91 [0.88, 0.94] |
| case57 | 40 | 77 | 3.8 | 23.9 [22.5, 25.3] | 10.6 [8.8, 12.5] | 8.3 [2.5, 14.1] | 4.7 [3.0, 6.5] | 2.7 [1.3, 4.2] | 4.7 [0.3, 9.2] | 0.82 [0.74, 0.91] |
| case118 | 40 | 176 | 4.9 | 50.6 [39.0, 62.1] | 35.9 [9.6, 62.2] | 15.6 [8.0, 23.2] | 4.1 [2.4, 5.9] | 4.3 [-4.1, 12.7] | 15.4 [6.8, 24.1] | 0.84 [0.80, 0.88] |

Table 5b. Mean number of exact verifications to the first success, and share of violated states with no verified remedy.

The first finding is that single line openings rarely clear a violation: 0.82-0.91 of violated test states have no successful candidate in our solver (P11). This is solver-conditional, not a proof that no remedy exists: failed load flows count as failed actions, and a flat-start retry rescued 0 of 24419 failed solves on the confirmation networks (Table 7), so the failures are not explained by the warm start; whether they reflect true infeasibility, the iteration limit or the solver was not tested. The result is also a property of the action set and of our limit calibration, not of learning, and it limits what any line-switching recommender can deliver; substation-level topological actions are not modelled. On solvable states, the MLP recommender beats random order by 0.08 to 0.30 in success@3 (P6, which failed on case118) and is not better than the one-line DC sensitivity heuristic (P7: difference, negative when the heuristic is better, -0.42 to 0.00). Ridge regression is better than the MLP in every network (P8). The strongest ordering is DC full screening (0.77-0.85 at B = 1, 0.91-0.96 at B = 3), which needs no training data. M1 screening at B = 3 gives 0.94 on case39, 0.74 on case57 and 0.49 on case118; it is competitive with DC screening only on the smallest network and degrades with size. These ranking comparisons, other than P6 to P8, were not pre-specified. The test set has 36-40 solvable states per replicate and intervals are wide.

![Figure 2](supplement/figure-2.png)

Figure 2. Share of solvable states solved within B exact verifications, by ordering.

### 4.5 Cost and break-even

| Network | branches (eligible outages) | t_AC (ms) | t_M1 single query (ms) | t_M1 batched (ms) | M1 fixed cost (s) | N* single (latency) | N* single (batched) | N* N-1 screens, surrogate only | N* N-1 screens, M1 filter + exact check of flagged (safe margin) | flagged share (safe) |
|---|---|---|---|---|---|---|---|---|---|---|
| case39 | 46 (35) | 0.50 | 0.22 | 0.006 | 31 | 111168 | 62797 | 1794 | 3886 | 0.530 |
| case57 | 80 (79) | 1.40 | 0.24 | 0.008 | 59 | 53453 | 43978 | 557 | 1367 | 0.576 |
| case118 | 186 (177) | 2.34 | 0.29 | 0.011 | 57 | 27894 | 24560 | 139 | 353 | 0.594 |

Table 6a. M1 deployment cost and break-even (mean over replicates of measured times and counts). N* single (latency): queries after which M1 (data plus training) is cheaper than one exact solve per query, using the measured time of one M1 call on one state; N* single (batched) uses the throughput of a batch of 500 states. N* N-1: number of full N-1 screens over the eligible outages; "surrogate only" lets M1 replace every exact solve, and "M1 filter + exact check" verifies exactly the contingencies M1 flags with its safety margin (misses are not recovered).

In the single-query latency setting M1 pays off after roughly 27894-111168 queries (P9; 28-111 thousand), and after 24560-62797 queries with batched throughput; the two are different deployment settings and the first is the relevant one for one-state-at-a-time use. For full N-1 screens the surrogate-only break-even is 139-1794 screens (P10 fails on case39), but a screen that verifies the flagged contingencies exactly needs 353-3886 screens, because M1 flags 0.53-0.59 of contingencies at its safety margin. The surrogate-only number is a bound and not an operational estimate. For reference, [1] reports a training time of 18 h 31 min on a GPU for its 30-bus network and speed-ups of about 80 and 450 that compare model inference with dataset generation; training time is not part of those ratios (as we read the text). Our MLPs train in 26-34 s on one CPU core and are much smaller in training effort, so the break-even counts are not comparable to the preprint's setting, which we did not reproduce.

| Network | M2 training states | exact solves to label the training states | seconds to label | M2 MLP training (s) | exact solves for the test set (evaluation only) | DC screening (ms per state) | DC screening / one exact solve |
|---|---|---|---|---|---|---|---|
| case39 | 300 | 10373 | 8 | 0.6 | 13657 | 0.43 | 0.9 |
| case57 | 300 | 27195 | 128 | 0.9 | 21380 | 0.82 | 0.6 |
| case118 | 300 | 53431 | 137 | 0.9 | 45435 | 2.33 | 1.0 |

Table 6b. M2 cost. The training cost is the exact solves and time needed to label the 300 training states (every candidate action of each state is solved); the test-set solves are an evaluation cost and are not part of the deployment cost. DC full screening costs 0.6 to 1.0 exact solves per state in our unoptimised implementation. Because DC full screening is better, needs no training data and costs about one exact solve per state, we find no break-even for the MLP recommender in these experiments (a larger training set was not tried, so this is not a statement that it cannot improve with data).

| Network | phase | solves (final) | not converged after retry | share | first attempt failed (retried) | rescued by flat-start retry |
|---|---|---|---|---|---|---|
| case39 | M1 training data | 19828 | 28 | 0.001 | 28 | 0 |
| case39 | M1-pre training data | 19800 | 0 | 0.000 | 0 | 0 |
| case39 | M1 test data | 4545 | 45 | 0.010 | 45 | 0 |
| case39 | full N-1 states | 6300 | 0 | 0.000 | 0 | 0 |
| case39 | M2 train: outage state | 2027 | 0 | 0.000 | 0 | 0 |
| case39 | M2 train: candidate actions | 28932 | 159 | 0.005 | 159 | 0 |
| case39 | M2 test: outage state | 2701 | 0 | 0.000 | 0 | 0 |
| case39 | M2 test: candidate actions | 38038 | 231 | 0.006 | 231 | 0 |
| case57 | M1 training data | 21937 | 2137 | 0.097 | 2137 | 0 |
| case57 | M1-pre training data | 20778 | 978 | 0.047 | 978 | 0 |
| case57 | M1 test data | 5903 | 1403 | 0.238 | 1403 | 0 |
| case57 | full N-1 states | 14220 | 1348 | 0.095 | 1348 | 0 |
| case57 | M2 train: outage state | 2665 | 228 | 0.086 | 228 | 0 |
| case57 | M2 train: candidate actions | 68875 | 9816 | 0.143 | 9816 | 0 |
| case57 | M2 test: outage state | 2132 | 201 | 0.094 | 201 | 0 |
| case57 | M2 test: candidate actions | 54002 | 7804 | 0.145 | 7804 | 0 |
| case118 | M1 training data | 19800 | 0 | 0.000 | 0 | 0 |
| case118 | M1-pre training data | 19800 | 0 | 0.000 | 0 | 0 |
| case118 | M1 test data | 4500 | 0 | 0.000 | 0 | 0 |
| case118 | full N-1 states | 31860 | 0 | 0.000 | 0 | 0 |
| case118 | M2 train: outage state | 2622 | 0 | 0.000 | 0 | 0 |
| case118 | M2 train: candidate actions | 157641 | 29 | 0.000 | 29 | 0 |
| case118 | M2 test: outage state | 2153 | 0 | 0.000 | 0 | 0 |
| case118 | M2 test: candidate actions | 134141 | 12 | 0.000 | 12 | 0 |
| case30 | M1 training data | 19803 | 3 | 0.000 | 3 | 0 |
| case30 | M1-pre training data | 19800 | 0 | 0.000 | 0 | 0 |
| case30 | M1 test data | 4503 | 3 | 0.001 | 3 | 0 |
| case30 | full N-1 states | 6840 | 0 | 0.000 | 0 | 0 |
| case30 | M2 train: outage state | 1935 | 0 | 0.000 | 0 | 0 |
| case30 | M2 train: candidate actions | 31811 | 19 | 0.001 | 19 | 0 |
| case30 | M2 test: outage state | 1948 | 0 | 0.000 | 0 | 0 |
| case30 | M2 test: candidate actions | 31324 | 19 | 0.001 | 19 | 0 |

Table 7. Load flows by phase and network (all replicates): final non-convergence after the flat-start retry, failed first attempts, and solves rescued by the retry. Case57 has a high non-convergence share in every phase that includes stressed or outage states (0.097 in M1 training data, 0.143 in M2 candidate actions); we did not analyse its causes. M1 data and N-1 truth exclude these states, so M1 and N-1 metrics on case57 are conditional on convergence, and in M2 a non-converged candidate counts as a failed action.

## 5. Limits

- The grids are public, simulated, and small (at most 186 branches); no RTE operating data were used and the preprint's counterfactual extraction step is not addressed.
- Remedial action is one extra line opening only; substation-level topological actions are not modelled. Thermal limits are synthetic. Generator reactive limits, voltage limits and N-2 contingencies as starting states are not modelled.
- Three replicates per network give very wide intervals (two degrees of freedom); verdicts use point rules, not significance tests. Three confirmation networks cannot support claims about networks in general. Unseen-network generalization means unseen in design; trained weights were not transferred between networks.
- Test sets for M2 contain 40 solvable states per replicate, drawn until 40 were found; M2 results are conditional on solvability.
- One training-set size, one MLP architecture and no hyper-parameter search per network; the weak MLP recommender may improve with more data or tuning.
- Timings come from our own solver and a shared two-core machine; relative costs against other solvers will differ.
- The constants in Section 3 and the prediction thresholds were set using case30; case30 results are development results, not confirmation. Four criteria and the cost accounting were revised after review (Section 3), so the revised confirmation is not prospective.
- "No remedy" and "unsolvable" mean no remedy found by our Newton solver with one flat-start retry. We did not check failed candidates with an independent solver, and the solver validation covers the base case, single outages and a few multi-outage and stressed cases, not the whole test distribution.
- Scenario inputs, model predictions and the details of failed candidates are not retained in the supplement, which makes threshold and solver checks harder to repeat without rerunning.

## 6. Conclusion

On public networks and exact AC ground truth, a fast neural load flow that is accurate on average remains an unsafe screening tool without a safety margin, and the margin must be recalibrated for topologies outside training; training on a wider set of open-line topologies improved recall at equal training size. Using M1 as an exact-verification filter saves less than its mean-error figures suggest, because the margin flags a large share of contingencies. For line-switching remedies, ranking candidates with DC load flow and verifying exactly was the best, cheapest strategy; the learned recommender did not justify its data cost. These conclusions are specific to the networks, actions and sizes tested, and the revised confirmation is not prospective.

## References

[1] B. Donnot, I. Guyon, M. Schoenauer, P. Panciatici, A. Marot. Introducing machine learning for power system operation support. arXiv:1709.09527, 2017.
[2] B. Donnot, I. Guyon, M. Schoenauer, A. Marot, P. Panciatici. Fast power system security analysis with Guided Dropout. arXiv:1801.09870, 2018.
[3] L. Thurner, A. Scheidler, F. Schaefer, J.-H. Menke, J. Dollichon, F. Meier, S. Meinecke, M. Braun. pandapower: an open source Python tool for convenient modeling, analysis and optimization of electric power systems. IEEE Transactions on Power Systems, 2018, doi:10.1109/TPWRS.2018.2829021 (arXiv:1709.06743).
[4] R. D. Zimmerman, C. E. Murillo-Sanchez, R. J. Thomas. MATPOWER: steady-state operations, planning, and analysis tools for power systems research and education. IEEE Transactions on Power Systems 26(1):12-19, 2011.
[5] X. Li, P. Balasubramanian, M. Sahraei-Ardakani, M. Abdi-Khorsand, K. W. Hedman, R. Podmore. Real-Time Contingency Analysis with Corrective Transmission Switching - Part I: Methodology. arXiv:1604.05570, 2016.
[6] X. Li, M. Sahraei-Ardakani, P. Balasubramanian, M. Abdi-Khorsand, K. W. Hedman, R. Podmore. Real-Time Contingency Analysis with Corrective Transmission Switching - Part II: Results and Discussion. arXiv:1604.05571, 2016.
