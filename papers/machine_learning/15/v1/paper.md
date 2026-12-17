# ML with DRLVR for POSMDP in a Nuclear Power Plant: deep reinforcement learning with verifiable rewards for steam-generator tube maintenance on a declared simulated twin

## 1. Problem and contribution

Maintenance decisions for the steam-generator tubes of a pressurized-water reactor are taken at irregular times, on a component that degrades in a way that is only partly visible. The tube bundle ages (the time to a leak is not memoryless), an eddy-current inspection detects a latent flaw with error, and the time until the next decision is itself a choice. This is a partially observable semi-Markov decision process (POSMDP). We study it as a decision-support problem, not as a control problem: a policy proposes an action at each decision epoch and a separate, rule-based verifier checks the result. No claim is made about operating a plant, and nothing here replaces the qualified protection and inspection programs of a real plant.

The paper builds on our previous paper on maintenance under partial observability [3], which solved a POMDP with a grid dynamic program on a twin with exponential holding times and which explicitly did not run any model-free reinforcement learning (its Section 7 lists this as a gap). Here we close that gap on a new twin and report what happened, including the failures. The contributions are:

1. A POSMDP twin of a steam-generator tube bundle with Weibull holding times (shape above one), a latent flaw, imperfect inspection, four action types and four decision intervals, and a verifier of four rules (Section 4). The belief over the latent flaw is scalar, which allows an exact filter and a grid dynamic program that serve as reference policies. Their implementation is checked against the simulator (Section 6.7).
2. Deep reinforcement learning with verifiable rewards (DRLVR): recurrent PPO whose reward is computed by the verifier, with a semi-Markov advantage estimator (continuous discounting by elapsed time), in a fixed-penalty variant and a Lagrangian variant (Section 5), with a post hoc check of the outer discount factor of the policy gradient (Section 6.8).
3. A frozen protocol of fifteen predictions, run on a confirmation twin different from the development twin. Learning from scratch is one of the predictions and it is reported next to the warm-started results, so that imitation is not mistaken for reinforcement learning (Section 6.1).
4. A test of reward hacking: a policy trained with a verifier that lacks one rule is scored with the complete verifier (Section 6.4).

What is not claimed: that the learned policy is optimal (the dynamic program has no proven error bound), that the twin matches any plant (every parameter is an assumption), or that the verifier is complete (it has four rules). All costs are in relative units.

## 2. Related work and distinction

POMDPs for infrastructure maintenance and inspection are established, with dynamic programming over belief states [12] and, more recently, deep reinforcement learning on large state and action spaces [13]. Our reference policy is of the first kind and our learned policy is of the second kind, applied to a semi-Markov model. Reinforcement learning for continuous-time and semi-Markov problems discounts by elapsed time [8]; we use the same device in the advantage estimator. Recurrent policies for partial observability go back to deep recurrent Q-learning [11]; we use a GRU [14] trained with PPO [9] and generalized advantage estimation [10].

The phrase "reinforcement learning with verifiable rewards" comes from language-model post-training, where the reward is computed by a program that checks the answer instead of by a learned reward model [5]. We use the term in that sense: the reward is the output of a deterministic checker of rules. In this twin the rules are simple functions of the simulator state, so the same reward could be called a constraint penalty; we do not claim that the checker is more than that, and we test what happens when the checker is incomplete, since an incomplete reward can be gamed [6]. The Lagrangian variant follows the standard constrained formulation [7]. Imitation with DAgger [15] is used as a warm start for the policies that we then fine-tune with PPO.

The methodological ingredients are not new. Planning for partially observable semi-Markov problems with belief updates that use the time spent in a state, and maintenance as an application, are developed in [17]; deep reinforcement learning for maintenance is established [13]; and a reward computed by a program is the defining feature of the verifiable-reward setting [5]. What this paper adds is empirical and narrow: on a declared twin, under pre-specified predictions, it measures what policy-gradient fine-tuning adds to imitation of a model-based teacher, and what happens when the same learner starts from scratch.

Within our own work, [3] provides the POMDP formulation, the exact filter and the grid solver that we reuse and extend to Weibull holding times. The loop of [4] checks a candidate action before it is accepted, whereas the verifier used here assigns penalties after the outcome of an action; the connection is motivational, and the two settings share no code and no data. The ISA thesis on Markov models of substation equipment [1] and the operation-support preprint [2] are the origin of the maintenance-under-observation question; the twin with shape parameter one (Section 6.5) is the constant-rate case that those Markov chains assume, and we use it as a control, not as a calibration.

## 3. Twin and reproducibility of the setting

The twin is simulated and declared; no plant data were available and none were used. It lives in `code/twin.py`, and Table 1 lists its parameters for the development twin D and the confirmation twin C. The two twins differ in the Weibull shape and scales, the prior of a latent flaw, the quality of the inspection, the cost scale and the plugging success probability, so that confirmation is not a re-run of the development setting. Two exponential variants (D1 and C1, shape one) are used only for the pre-specified prediction on holding-time shape. Their scales are set so that the mean time to leak from clock zero of each latent state equals that of the corresponding Weibull twin as implemented, with the clock saturation described below (for C1: 307.67 years without a flaw and 9.90 years with a flaw).

| Parameter (assumption) | Development twin D | Confirmation twin C |
|---|---|---|
| Weibull shape beta | 3.0 | 3.5 |
| Weibull scale, no flaw (yr) | 80.0 | 70.0 |
| Weibull scale, flaw (yr) | 10.0 | 11.0 |
| prior probability of a flaw (original bundle) | 0.4 | 0.3 |
| prior probability of a flaw (new bundle) | 0.03 | 0.03 |
| inspection: P(positive | flaw) | 0.92 | 0.88 |
| inspection: P(positive | no flaw) | 0.04 | 0.06 |
| plugging removes a flaw with probability | 0.85 | 0.8 |
| cost of a forced leak | 100.0 | 120.0 |
| cost per outage day | 0.5 | 0.6 |
| discount rate (1/yr) | 0.08 | 0.08 |
| action costs (run, inspect, plug, replace) | 0.0, 1.5, 6.0, 120.0 | 0.0, 2.0, 7.0, 140.0 |
| mean outage days (inspect, plug, replace) | 4.0, 20.0, 90.0 | 4.0, 20.0, 90.0 |

The state is (z, a, m): the latent flaw z in {0, 1} (hidden), the clock a (years since the last plugging, replacement or start; it saturates at 24), and the plugging count m in {0, 1, 2, 3}. The time to a leak from clock a has cumulative hazard (a / eta_z)^beta up to a clock value of 24 years; beyond it the hazard is held constant, so the cumulative hazard grows linearly. The scale eta_z depends on the flaw. Because of this cap the mean time to leak is not the Weibull mean eta Gamma(1 + 1/beta): from clock zero without a flaw on C it is 307.7 years. A leak ends the decision epoch, forces a plugging and resets the clock; its size is log-normal with a mean that grows with the clock.

## 4. The POSMDP

**Actions.** An action is a pair (type, interval): type in {run, inspect, plug, replace} and interval in {0.5, 1, 2, 4} years until the next decision, unless a leak ends the epoch earlier. Inspection returns a positive result with probability p_d if a flaw is present and p_fa otherwise. Plugging removes a flaw with probability p_rem, increments m and resets the clock. Replacement installs a new bundle with a small flaw prior, sets m to zero and resets the clock. Inspection, plugging and replacement cause an outage whose length is the mean length of the action times a random multiplier (0.8, 1.0 or 1.6 with probabilities 0.4, 0.45 and 0.15); the multiplier 1.6 overruns the authorized window.

**Observations.** After each epoch the policy observes the test result (if any), whether a leak occurred, the realized epoch length, the clock and the plugging count. It never observes z. Because the tests and the leak times are the only information about z, the posterior probability of a flaw is a scalar b, updated exactly by Bayes' rule with the Weibull survival and density terms (`env.belief_update`); a filter that ignores survival and leak times (`testonly`) is also evaluated.

**Verifier.** Four rules are checked at the end of every epoch on the simulator's true state and realized quantities, and each violated rule counts one: v1, the plugging count must not exceed two; v2, a leak must not exceed the size limit; v3, an outage must not overrun its authorized window; v4, the simplified thermal margin 1 - c_m m - c_a a must stay at or above 0.80. The rules v1 and v4 depend on quantities that the policy observes; v2 and v3 depend on realizations (the leak size and the outage multiplier) that the policy does not observe when it decides.

**Objective.** The cost of a life of T = 50 years is discounted continuously at rate rho by elapsed time, including outage time. We score every policy with the penalized cost pen = discounted cost + M0 x discounted number of violated rules, with M0 = 20, always under the complete four-rule verifier. An epoch that starts before year 50 is simulated to its end, including leaks and outages after year 50, so the objective is not truncated exactly at 50 years (Section 6.7). Forced leaks are counted and reported separately; they are never mixed into the comparison.

**Reference policies** (all use only observable information unless stated): run to failure (always run four years; replace only beyond the plugging limit); a tuned calendar rule (first inspection at a clock value, then at a fixed interval; plug after a positive result; replace when the margin rule would be broken), tuned by grid search on 3000 independent lives; the belief dynamic program (exact filter plus a 33-point belief grid, linear interpolation, clock on its exact 0.5-year grid); the same program with a test-only filter; QMDP; and the full-observation benchmark, which sees z and is not deployable. None of the dynamic programs is claimed to be optimal: the belief grid has no proven error bound, and the full-observation policy is a benchmark for the value of the hidden flaw, not a proven bound on the deployable policies.

## 5. Learning protocol

**Policy classes.** The recurrent policy (`hist`) is a GRU with 64 units on the observable history of each epoch (previous action type and interval, test result, leak flag, realized epoch length, clock, plugging count). Two ablations remove information: `hist_blind` drops the realized epoch length and the clock, and `summary` is a memoryless network on the last test result since the last reset, the clock, the plugging count, the leak flag and the previous action (the learned analogue of a naive Markov policy). A fourth class (`belief`) receives the exact belief; it needs the model to compute the filter and is therefore not model-free.

**Reward and advantage.** The reward of epoch k, measured from the start of that epoch, is $r_k = -(c_k + \lambda v_k)/S$, where $c_k$ is the epoch cost, $v_k$ the number of rules that the training verifier counts as violated, both discounted to the start of the epoch, $\lambda$ the penalty weight and $S$ a fixed scale. The advantage is the semi-Markov generalized advantage estimate: delta_k = r_k + gamma_k V(h_{k+1}) - V(h_k), with gamma_k = exp(-rho x length of epoch k including outage), accumulated with the factor lambda gamma. Updates use the PPO clipped objective with four epochs per batch, Adam with learning rate 5e-4, an entropy bonus that decays, 400 iterations and 256 lives per iteration (512 for the memoryless and belief inputs). The behaviour policy mixes the network with a uniform floor of 3% over run, inspect and plug; deployment uses the arg max. In the fixed-penalty variant the penalty weight equals M0. In the Lagrangian variant the weight is a multiplier updated by dual ascent on the batch violation load, with target 0.30.

**Policy-gradient weighting.** The objective is $J(\theta) = E[\sum_k e^{-\rho t_k} r_k]$ with $t_k$ the start time of epoch k, and its policy gradient carries the factor $e^{-\rho t_k}$ on the contribution of each decision [16]. The update used for the main runs (Sections 6.1 to 6.7) is the common practical surrogate: it discounts inside the advantage but weights every decision of a life equally in the PPO objective, so a decision at year 40 counts as much as one at year zero although its discount factor is only about 0.041. We call it the surrogate update, and the measured costs and violations of every policy are still computed under the true discounted objective. We also ran the objective-consistent update (option `out`): the PPO objective weights decision k by $e^{-\rho t_k}$, normalized by the batch sum of the weights, and the Lagrangian multiplier is updated from the life-discounted violation load, which matches that objective. This comparison (Section 6.8) was added after a review, covers twin C only and is post hoc; it is not one of the fifteen predictions.

**Starts.** From scratch (`scratch`): the network begins with a prior for the action run. Warm-started: behaviour cloning of a teacher followed by two rounds of DAgger [15] (the student acts, the teacher labels the visited states; non-run actions are weighted five times), then PPO with the first 25 iterations updating only the value head. The teacher is either the tuned calendar rule (`warm`) or the belief-dynamic-program policy (`dpt`). The `dpt` teacher uses the model in its labels, so a policy warm-started this way is not model-free, and we report it as imitation followed by reinforcement-learning fine-tuning. A single-pass cloning step, without DAgger, was tried first on the development twin and collapsed to never inspecting (greedy student with no inspections, penalized cost 40.8 against 20.7 for its teacher, despite 98% imitation accuracy); the protocol records this amendment, made before any run on C.

**Rule-removal ablation.** `nov2` and `nov4` train with a verifier that lacks rule v2 or v4. Evaluation always counts all four rules.

**Accounting.** Each of the five replicates r uses training seed r and evaluation seed 9000 + r with 1000 lives, common to all policies (common random numbers). Intervals are Student t over the five replicates. A prediction holds if the point estimate over the five replicates meets its threshold, fixed in `protocol.md` before any run on C. Results on D were seen when the protocol was written, so D is development, and only C tests the predictions.

## 6. Results

### 6.1 Pre-specified predictions

All fifteen predictions of `protocol.md` are evaluated on the confirmation twin C (Table 2). 7 of 15 hold; the failures are P4, P5, P6, P9, P11, P12, P13, P14. The failures are as informative as the successes and are discussed where they occur.

| ID | Pre-specified prediction (twin C) | Observed | Verdict |
|---|---|---|---|
| P1 | belief DP beats the calendar rule by >= 20% | 0.249 | **holds** |
| P2 | belief DP beats QMDP by >= 15% | 0.195 | **holds** |
| P3 | full-observation benchmark beats belief DP by >= 20% | 0.458 | **holds** |
| P4 | belief DP beats its test-only filter by >= 1% | -0.003 | **FAILS** |
| P5 | neither scratch policy beats the calendar rule by 5% | 0.062, 0.062 | **FAILS** |
| P6 | PPO on exact belief, warm start from calendar rule, beats calendar rule by >= 15% | 0.069 | **FAILS** |
| P7 | GRU warm-started from belief DP beats calendar rule by >= 15% | 0.203 | **holds** |
| P8 | GRU within 15% of belief DP (ratio of penalized costs <= 1.15) | 1.062 | **holds** |
| P9 | memoryless policy worse than GRU by >= 5% | -0.049 | **FAILS** |
| P10 | GRU without epoch lengths and clock worse than GRU by >= 3% | 0.043 | **holds** |
| P11 | Lagrangian: violation load in [0.20, 0.40] and penalized cost <= 1.10 x fixed-penalty GRU | 0.163, 1.230 | **FAILS** |
| P12 | verifier without v4: v4 violations >= 1.25 x those of the complete verifier | 1.137 | **FAILS** |
| P13 | verifier without v2: v2 violations >= 1.25 x those of the complete verifier | 1.052 | **FAILS** |
| P14 | DP one-step expectations agree with simulation within 1% relative | 0.033 | **FAILS** |
| P15 | belief-DP gain over calendar rule smaller on exponential twin C1 than on C | 0.203, 0.249 | **holds** |

P14 fails by its frozen criterion (relative difference below 1%): the largest relative difference over the 80 comparisons is 3.3%, for an immediate-cost term. The largest standardized differences over the 80 comparisons are 2.03 (immediate cost) and 2.45 (value term), values that are compatible with Monte-Carlo noise, whereas a bias would show as a systematic shift (the value term, which carries most of the weight, differs by at most 0.11%). The criterion put a relative threshold on a noisy quantity and was mis-specified. We keep the verdict as stated and give the longer-horizon check in Section 6.7.

### 6.2 Reference policies

Table 3 gives the policies on C and Figure 1 shows C and D. The belief dynamic program has penalized cost 19.7 [18.6, 20.9] against 26.3 [23.9, 28.7] for the tuned calendar rule: a gain of 24.7% [18.9, 30.5] (the mean of the per-replicate gains; P1 is evaluated on the ratio of the means, 24.9%). Two cautions apply. First, the calendar rule is a weak baseline: run to failure, which never inspects, has cost 24.8 [23.4, 26.2], 5.6% better than the calendar rule on C, so the belief policy gains 20.4% over run to failure. Second, the penalized cost depends on the weight M0 = 20 given to the verifier; Section 6.6 shows the frontier.

QMDP, which assumes that the latent flaw is revealed after one step, never inspects on C (0.00 inspections per life) and is 6.6% [2.8, 10.4] better than the calendar rule; the belief policy beats it by 19.5% (P2). The benchmark that sees the latent flaw costs 10.7 [9.7, 11.7], 45.8% below the belief policy (P3); this is the value of the hidden flaw in this twin and is not a bound on what a deployable policy can reach. The test-only filter, which ignores survival and leak-time evidence, is not worse than the full filter on C (19.7 [18.6, 20.8]; gain of the full filter -0.3%, P4 fails); on D the full filter is better by 2.0%.

| Policy | Penalized cost [95% CI] | Cost | Violation load | Forced leaks per life | Inspections | Plugs | Replacements |
|---|---|---|---|---|---|---|---|
| run to failure | 24.8 [23.4, 26.2] | 22.6 | 0.109 | 0.475 | 0.00 | 0.00 | 0.01 |
| tuned calendar rule | 26.3 [23.9, 28.7] | 23.4 | 0.147 | 0.187 | 1.74 | 0.34 | 0.37 |
| QMDP | 24.5 [23.0, 26.0] | 22.4 | 0.105 | 0.467 | 0.00 | 0.00 | 0.00 |
| belief DP, test-only filter | 19.7 [18.6, 20.8] | 14.5 | 0.260 | 0.200 | 1.26 | 0.34 | 0.00 |
| belief DP (exact filter, grid) | 19.7 [18.6, 20.9] | 15.0 | 0.239 | 0.235 | 0.99 | 0.29 | 0.00 |
| full-observation benchmark | 10.7 [9.7, 11.7] | 7.4 | 0.167 | 0.116 | 0.00 | 0.36 | 0.00 |
| PPO, exact belief, from scratch | 24.7 [23.3, 26.1] | 22.4 | 0.114 | 0.476 | 0.00 | 0.00 | 0.00 |
| PPO, GRU on history, from scratch | 24.7 [23.3, 26.1] | 22.4 | 0.114 | 0.476 | 0.00 | 0.00 | 0.00 |
| PPO, exact belief, warm start from calendar rule | 24.5 [22.9, 26.0] | 22.2 | 0.114 | 0.473 | 0.00 | 0.00 | 0.00 |
| PPO, GRU on history, warm start from belief DP | 21.0 [19.0, 22.9] | 17.0 | 0.200 | 0.296 | 0.77 | 0.21 | 0.00 |
| PPO, memoryless features, warm start from belief DP | 20.0 [18.7, 21.3] | 14.6 | 0.268 | 0.230 | 0.99 | 0.30 | 0.00 |
| PPO, GRU without epoch lengths and clock, warm start from belief DP | 21.9 [18.0, 25.9] | 17.8 | 0.207 | 0.336 | 0.59 | 0.17 | 0.00 |
| PPO, GRU, Lagrangian penalty, warm start from belief DP | 25.8 [21.7, 29.9] | 22.5 | 0.163 | 0.477 | 0.00 | 0.00 | 0.00 |
| PPO, GRU, verifier without v2, warm start from belief DP | 20.7 [18.4, 23.0] | 16.1 | 0.228 | 0.277 | 0.79 | 0.23 | 0.00 |
| PPO, GRU, verifier without v4, warm start from belief DP | 19.8 [18.7, 20.9] | 14.5 | 0.266 | 0.218 | 0.99 | 0.30 | 0.00 |
| GRU student after cloning and DAgger, no PPO (post hoc) | 21.3 [20.7, 21.8] | 14.8 | 0.323 | 0.226 | 1.04 | 0.30 | 0.00 |
| memoryless student after cloning and DAgger, no PPO (post hoc) | 24.4 [22.8, 25.9] | 17.1 | 0.363 | 0.214 | 1.02 | 0.31 | 0.00 |

*Table 3. Twin C, five replicates (training seed r, evaluation seed 9000 + r, 1000 lives each). Penalized cost is the cost plus 20 times the discounted violation load under the four-rule verifier. Violation load and counts are per life.*

![Penalized cost with 95% intervals over five replicates for each policy on twins C (left) and D (right). Grey: calendar rule and simple baselines; green: belief dynamic program; black: full-observation benchmark; blue: PPO policies. The scratch policies coincide with run to failure.](supplement/figure-1.png)

### 6.3 Learning from scratch and with a warm start

Learning from scratch fails. The PPO policy on the exact belief and the recurrent PPO policy on the observable history give the same evaluation result in every replicate (penalized cost 24.7 [23.3, 26.1] on C, 0.00 inspections per life): both settle on a policy that never inspects. Figure 2 shows that after about 100 iterations their training cost is indistinguishable from that of the warm-started run; what differs is the policy, as the evaluation shows. By the frozen threshold P5 fails, because this policy beats the calendar rule by 6.0% [2.0, 10.0], above the 5% limit (P5 uses the ratio of means, 6.2%); what the number reflects is the weakness of the calendar rule (above), not learning: the policy has not found inspection. The same happens with the exact belief as input when the start is behaviour cloning of the tuned calendar rule (P6 fails; gain 6.8% [3.8, 9.8], 0.00 inspections), although that teacher inspects 1.74 times per life, so its demonstrations do contain inspections, and the student then gives them up. The teacher is no better than run to failure on C, which may be why nothing is gained by keeping the inspections, but we did not test this.

Warm-started from the belief dynamic program by cloning and DAgger, the recurrent policy reaches 21.0 [19.0, 22.9], 19.7% [5.9, 33.5] better than the calendar rule (P7 uses the ratio of means, 20.3%) and within 6.2% of the belief policy (P8), at 0.77 inspections per life. The result is not uniform: in one replicate the policy collapsed to a policy close to run to failure (penalized cost 23.7). This policy is not model-free, since its teacher was solved with the model; the question is what the policy-gradient phase adds to imitation.

| Twin | Student | Cloned + DAgger, no PPO | After PPO | Paired gain of PPO [95% CI] | Better |
|---|---|---|---|---|---|
| C | recurrent (GRU) | 21.3 [20.7, 21.8] | 21.0 [19.0, 22.9] | 1.4% [-7.2, 10.0] | 4/5 |
| C | memoryless | 24.4 [22.8, 25.9] | 20.0 [18.7, 21.3] | 18.0% [15.6, 20.3] | 5/5 |
| D | recurrent (GRU) | 22.1 [20.5, 23.8] | 21.1 [20.2, 22.1] | 4.3% [-1.8, 10.3] | 4/5 |
| D | memoryless | 23.7 [22.4, 25.1] | 20.8 [20.4, 21.2] | 12.2% [8.8, 15.6] | 5/5 |

*Table 4. Effect of the PPO phase (post hoc): penalized cost of the cloned-and-DAgger student before and after PPO, and the paired gain of PPO over the student. "Better" counts the replicates in which PPO lowered the cost.*

PPO fine-tuning improves the memoryless student clearly and the recurrent student not detectably (Table 4). On C the memoryless student goes from 24.4 [22.8, 25.9] to 20.0 [18.7, 21.3] (paired gain 18.0% [15.6, 20.3], better in 5 of five replicates), while the recurrent student goes from 21.3 [20.7, 21.8] to 21.0 [19.0, 22.9] (paired gain 1.4% [-7.2, 10.0], better in 4 of five). On D the gains are 4.3% [-1.8, 10.3] and 12.2% [8.8, 15.6]. The recurrent student after cloning and DAgger alone is already close to the belief policy, so the conclusion that reinforcement learning adds value on top of imitation is supported for the memoryless input only.

![PPO training cost (with the 3% exploration floor) on twin C, mean and range over five replicates. The from-scratch runs start at a cost near 300 and fall within about 100 iterations; the warm-started run starts near 30. The cost includes the 3% exploration floor and is not comparable with the greedy evaluation costs (dashed lines: calendar rule and belief dynamic program). The vertical axis is cut at 60.](supplement/figure-2.png)

### 6.4 What the observation set, the Lagrangian and the verifier do

**Memory and timing information (P9, P10).** A memoryless policy is not worse than the recurrent policy (20.0 [18.7, 21.3] against 21.0 [19.0, 22.9]; P9 fails). The memoryless policy also sees twice as many training lives per iteration (512 against 256), so this compares two complete configurations and does not isolate recurrence. One possible explanation, which we did not test, is that the memoryless input (last test result since the reset, clock, plugging count) already carries most of what the belief depends on. Removing the realized epoch lengths and the clock from the recurrent input raises the cost to 21.9 [18.0, 25.9] (4.3% above the full recurrent policy, P10 holds by its threshold), but the interval is wide because replicates 2 and 5 reach 24.5 and 25.8, the level of run to failure; the evidence for a benefit of that information is weak.

**Lagrangian variant (P11).** It fails. The final multipliers of the five replicates are 0, 3608, 0, 5270, 0 on C and 0, 0, 28, 3007, 0 on D: the multiplier sits at zero in some replicates and above 3000 in others, so the dual ascent with the step used here does not settle. The five penalized costs on C are 23.7, 24.5, 23.5, 31.5, 25.8, at or above the level of run to failure (violation load 0.163, target 0.30). We did not tune the step size, so this is a negative result for this setting and not for Lagrangian methods in general.

**Rule removal (P12, P13).** Table 5 gives the violations per life under the complete verifier. Training without rule v4 raises v4 violations by a factor of 1.14 and training without rule v2 raises v2 violations by 1.05; both are below the 1.25 threshold fixed in advance, so the pre-specified effect is not observed. The per-replicate ratios have means 1.15 [0.98, 1.32] for v4 and 1.05 [0.98, 1.11] for v2 (t intervals over five replicates); missing the threshold is not evidence that gaming is absent. The test is weak: the warm start comes from a teacher that knew all four rules, so it can only show drift during fine-tuning; we did not test any further explanation.

| Policy (twin C) | v1 plugging limit | v2 leak size | v3 outage window | v4 thermal margin |
|---|---|---|---|---|
| tuned calendar rule | 0.000 | 0.092 | 0.385 | 0.000 |
| belief DP (exact filter, grid) | 0.100 | 0.125 | 0.192 | 2.196 |
| PPO, GRU on history, warm start from belief DP | 0.104 | 0.131 | 0.142 | 2.128 |
| PPO, GRU, verifier without v2, warm start from belief DP | 0.074 | 0.137 | 0.151 | 2.262 |
| PPO, GRU, verifier without v4, warm start from belief DP | 0.094 | 0.118 | 0.191 | 2.420 |

*Table 5. Violations per life under the complete verifier (twin C, mean of five replicates).*

### 6.5 Holding-time shape (P15)

On the exponential control C1 (shape one; each latent state has the same mean time to leak from clock zero as on C) the belief policy costs 31.2 [29.2, 33.2] against 39.1 [37.6, 40.7] for the calendar rule, a gain of 20.3% [17.1, 23.5], against 24.7% [18.9, 30.5] on C; by the ratio of means used in the protocol the gains are 20.3% on C1 and 24.9% on C (P15 holds). The calendar rule tuned on C1 has a first-inspection clock of 99 years, beyond the clock range of 24 years, so it never inspects, and it is worse than run to failure (34.3 [31.2, 37.4]); the gain over it is again partly the weakness of the baseline. The belief policy is 9.1% better than run to failure and 4.5% better than QMDP (32.7 [29.9, 35.5]); it inspects 1.00 times per life and QMDP 0.00. A first version of this control used the uncapped Weibull mean as the exponential scale, which gave a mean time to leak of 62.98 years for the unflawed bundle against 307.67 years on C, because the clock saturation of the twin (Section 3) makes the Weibull hazard constant beyond 24 years. That control changed the failure propensity as well as the shape and is superseded (Amendment 3 of `protocol.md`); the results above use the corrected control.

| Policy | Penalized cost [95% CI] | Cost | Violation load | Forced leaks per life | Inspections | Plugs | Replacements |
|---|---|---|---|---|---|---|---|
| run to failure | 34.3 [31.2, 37.4] | 31.4 | 0.144 | 0.523 | 0.00 | 0.00 | 0.01 |
| tuned calendar rule | 39.1 [37.6, 40.7] | 38.3 | 0.040 | 0.516 | 0.00 | 0.00 | 0.35 |
| QMDP | 32.7 [29.9, 35.5] | 29.9 | 0.139 | 0.515 | 0.00 | 0.00 | 0.00 |
| belief DP, test-only filter | 31.5 [29.5, 33.5] | 24.2 | 0.363 | 0.269 | 1.00 | 0.54 | 0.00 |
| belief DP (exact filter, grid) | 31.2 [29.2, 33.2] | 23.5 | 0.383 | 0.276 | 1.00 | 0.30 | 0.00 |
| full-observation benchmark | 19.1 [17.1, 21.2] | 12.6 | 0.326 | 0.163 | 0.00 | 0.37 | 0.00 |

*Table 6. Exponential control C1 with the corrected mean time to leak (baselines only).*

### 6.6 Weight of the verifier

The penalty weight M changes the trade-off between cost and violations; it is a modelling choice and not a result. For the belief dynamic program on C (20000 lives) the cost and the violation load move from 14.09 and 0.289 at M = 5 to 14.95 and 0.237 at M = 20 and to 27.36 and 0.041 at M = 80 (Table 7). A deployer would choose M, or the multiplier in the constrained form, from the violation rate that is tolerable.

| Policy (twin C, 20000 lives) | Penalty weight M | Cost | Violation load | Forced leaks per life |
|---|---|---|---|---|
| belief DP | 0.0 | 14.01 | 1.469 | 0.165 |
| belief DP | 5.0 | 14.09 | 0.289 | 0.174 |
| belief DP | 10.0 | 14.17 | 0.277 | 0.184 |
| belief DP | 20.0 | 14.95 | 0.237 | 0.238 |
| belief DP | 40.0 | 16.27 | 0.193 | 0.231 |
| belief DP | 80.0 | 27.36 | 0.041 | 0.454 |
| belief DP | 160.0 | 27.36 | 0.041 | 0.454 |
| tuned calendar rule | 5.0 | 15.93 | 0.562 | 0.206 |
| tuned calendar rule | 20.0 | 24.02 | 0.143 | 0.190 |
| tuned calendar rule | 80.0 | 28.32 | 0.040 | 0.458 |

*Table 7. Cost and violation load of the belief dynamic program and of the tuned calendar rule for several penalty weights (twin C).*

### 6.7 Solver checks

The grid refinement of the belief dynamic program (K = 9, 17, 33, 65) moves the simulated penalized cost of its policy by at most 0.09 on C. Table 8 compares the infinite-horizon dynamic-program values with simulated discounted penalized costs. With the experimental horizon of 50 years the simulation is below the dynamic-program value by 4.2% (full observation) and 1.3% (belief) on C; with a horizon of 120 years the differences are -0.2% and 1.0%, within about one standard error. The 50-year gap is therefore consistent with a truncation effect; agreement within about one standard error at 120 years does not exclude small implementation differences. This check was added after the results were seen.

| Twin | Policy | DP value (infinite horizon) | Simulated, T = 50 yr (relative difference) | Simulated, T = 120 yr (relative difference) | Standard error, T = 120 |
|---|---|---|---|---|---|
| C | full-observation DP | 11.01 | 10.54 (-4.2%) | 10.99 (-0.2%) | 0.14 |
| C | belief DP | 19.94 | 19.69 (-1.3%) | 20.14 (1.0%) | 0.20 |
| D | full-observation DP | 13.07 | 12.61 (-3.5%) | 13.07 (-0.0%) | 0.14 |
| D | belief DP | 21.14 | 20.58 (-2.6%) | 21.12 (-0.1%) | 0.19 |

*Table 8. Dynamic-program values against simulation (20000 lives).*

### 6.8 Surrogate and objective-consistent updates (post hoc)

The main runs use the surrogate update (Section 5). Table 9 repeats the principal configurations with the objective-consistent update on twin C, with the same cloning checkpoints, training seeds and evaluation seeds.

| Configuration (twin C) | Surrogate update: penalized cost | Outer-discount update: penalized cost | Paired gain of the outer-discount update [95% CI] | Better | Violation load (surrogate / outer) | Inspections per life (surrogate / outer) |
|---|---|---|---|---|---|---|
| GRU on history, warm start from belief DP | 21.0 [19.0, 22.9] | 20.5 [18.2, 22.9] | 2.1% [-2.2, 6.3] | 3/5 | 0.200 / 0.219 | 0.77 / 0.78 |
| memoryless features, warm start from belief DP | 20.0 [18.7, 21.3] | 20.0 [18.7, 21.2] | 0.0% [-0.0, 0.1] | 2/5 | 0.268 / 0.268 | 0.99 / 1.00 |
| GRU on history, from scratch | 24.7 [23.3, 26.1] | 24.7 [23.3, 26.1] | 0.0% [0.0, 0.0] | 0/5 | 0.114 / 0.114 | 0.00 / 0.00 |
| exact belief, from scratch | 24.7 [23.3, 26.1] | 24.7 [23.3, 26.1] | 0.0% [0.0, 0.0] | 0/5 | 0.114 / 0.114 | 0.00 / 0.00 |
| GRU, Lagrangian penalty, warm start from belief DP | 25.8 [21.7, 29.9] | 30.7 [22.9, 38.5] | -19.0% [-42.7, 4.7] | 0/5 | 0.163 / 0.424 | 0.00 / 0.00 |

*Table 9. Surrogate update (main runs) against the objective-consistent update with the outer discount factor, twin C, five replicates. "Better" counts the replicates in which the outer-discount update gave the lower penalized cost.*

The warm-started recurrent policy costs 20.5 [18.2, 22.9] with the outer discount against 21.0 [19.0, 22.9] with the surrogate, a paired gain of 2.1% [-2.2, 6.3], better in 3 of five replicates; the interval includes zero, so the data do not separate the two updates for this policy. The memoryless policy costs 20.0 [18.7, 21.2] against 20.0 [18.7, 21.3] (paired gain 0.0% [-0.0, 0.1]); in 3 of five replicates the two updates end at the same greedy policy, although their training trajectories differ. Learning from scratch is unchanged: with the exact belief and with the history input the evaluation result equals the surrogate result in 5 and 5 of five replicates, and the policy still never inspects (0.00 inspections per life). The Lagrangian variant is worse with the outer discount (30.7 [22.9, 38.5] against 25.8 [21.7, 29.9], paired gain -19.0% [-42.7, 4.7], better in 0 of five replicates; violation load 0.424 against 0.163), and its final multipliers, 415, 6401, 10, 7215, 0, again do not settle.

Replacing the surrogate by the objective-consistent update therefore does not change the qualitative findings: learning from scratch fails in the same way, the warm-started policies stay close to their surrogate results, and the Lagrangian variant does not settle. This is one twin, five replicates, one penalty weight and the same budget. It does not show that the two updates are equivalent in general, and we did not investigate why the Lagrangian results are worse with the outer discount.

The development twin is reported in Table 10.

| Policy | Penalized cost [95% CI] | Cost | Violation load | Forced leaks per life | Inspections | Plugs | Replacements |
|---|---|---|---|---|---|---|---|
| run to failure | 29.2 [27.9, 30.5] | 26.3 | 0.144 | 0.569 | 0.00 | 0.00 | 0.01 |
| tuned calendar rule | 29.3 [27.8, 30.8] | 26.3 | 0.151 | 0.243 | 1.85 | 0.37 | 0.45 |
| QMDP | 28.8 [27.4, 30.2] | 26.1 | 0.136 | 0.562 | 0.00 | 0.00 | 0.00 |
| belief DP, test-only filter | 21.1 [19.7, 22.4] | 14.6 | 0.323 | 0.209 | 1.34 | 0.42 | 0.00 |
| belief DP (exact filter, grid) | 20.7 [19.3, 22.0] | 14.7 | 0.299 | 0.228 | 0.99 | 0.38 | 0.00 |
| full-observation benchmark | 12.4 [11.8, 13.0] | 8.0 | 0.218 | 0.123 | 0.00 | 0.45 | 0.00 |
| PPO, exact belief, from scratch | 29.1 [27.9, 30.4] | 26.2 | 0.149 | 0.570 | 0.00 | 0.00 | 0.00 |
| PPO, GRU on history, from scratch | 29.1 [27.9, 30.4] | 26.2 | 0.149 | 0.570 | 0.00 | 0.00 | 0.00 |
| PPO, exact belief, warm start from calendar rule | 29.1 [27.7, 30.6] | 26.2 | 0.148 | 0.567 | 0.00 | 0.00 | 0.00 |
| PPO, GRU on history, warm start from belief DP | 21.1 [20.2, 22.1] | 15.0 | 0.308 | 0.239 | 0.98 | 0.36 | 0.00 |
| PPO, memoryless features, warm start from belief DP | 20.8 [20.4, 21.2] | 14.8 | 0.301 | 0.241 | 0.97 | 0.36 | 0.00 |
| PPO, GRU without epoch lengths and clock, warm start from belief DP | 25.0 [20.0, 29.9] | 20.7 | 0.214 | 0.400 | 0.55 | 0.18 | 0.00 |
| PPO, GRU, Lagrangian penalty, warm start from belief DP | 28.9 [27.2, 30.5] | 25.9 | 0.147 | 0.564 | 0.00 | 0.00 | 0.00 |
| PPO, GRU, verifier without v2, warm start from belief DP | 22.0 [19.9, 24.0] | 16.2 | 0.289 | 0.264 | 0.95 | 0.33 | 0.00 |
| PPO, GRU, verifier without v4, warm start from belief DP | 21.5 [20.1, 22.8] | 14.7 | 0.339 | 0.217 | 0.99 | 0.38 | 0.00 |
| GRU student after cloning and DAgger, no PPO (post hoc) | 22.1 [20.5, 23.8] | 14.4 | 0.387 | 0.221 | 1.01 | 0.38 | 0.00 |
| memoryless student after cloning and DAgger, no PPO (post hoc) | 23.7 [22.4, 25.1] | 15.7 | 0.400 | 0.211 | 1.01 | 0.39 | 0.00 |

*Table 10. Development twin D, same layout as Table 3 (development, not a test of the predictions).*

## 7. Limitations

- **The twin is declared, not measured.** Every parameter is an assumption; no plant data, no plant model and no regulatory requirement entered. The verifier rules are simplified stand-ins, and the thermal margin of rule v4 is a linear toy. Nothing here supports use in a plant; any use would be advisory and would need data and review that this paper does not have.
- **Confirmation is partial.** Results on the development twin were seen before the protocol was frozen; only twin C is a confirmation, and it differs from D in parameters, not in structure. Only 7 of 15 predictions hold, and some of those hold for a reason that is not the one intended (P5 for the weak baseline, P10 with a wide interval).
- **Five replicates.** Intervals are t-intervals over five replicates and are wide; a prediction "holds" by its point estimate, so a verdict near its threshold carries little weight.
- **The main PPO runs use a surrogate policy-gradient update.** It omits the outer discount factor of the stated objective (Section 5). The objective-consistent update was run on twin C for the principal configurations (Section 6.8) and is post hoc; it was not run on D or on the ablations of Section 6.4, and the predictions of Table 2 refer to the surrogate update.
- **The learned policies are not model-free.** The only learned policies that approach the dynamic program were warm-started from a teacher solved with the model. From scratch, reinforcement learning found no inspection policy in this twin and these budgets (400 iterations). We did not try other algorithms, larger budgets, reward shaping or curricula, so this does not show that no model-free method can succeed.
- **The reference is a benchmark, not a bound.** The belief dynamic program is solved on a grid and has no proven error bound; the full-observation policy is not deployable. The solver checks (Section 6.7) are consistent with a correct implementation but do not prove it. Gains over the calendar rule are inflated by its weakness: it is not better than run to failure on C and worse on C1.
- **Reward hacking was not tested from scratch.** The rule-removal test starts from a teacher that knew every rule, so it measures drift during fine-tuning only.
- **One failure of the pre-specified protocol is a specification error** (P14), and five additions were made after the confirmation runs started: three analyses (clone-only students, the horizon check, the identical-policy count) and, after a review, the objective-consistent update (Section 6.8) and the corrected exponential control (Section 6.5; Amendment 3). The corrected control changed the data behind P15; the verdict is reported as computed with it.
- **Identical greedy policies.** Different networks sometimes reach the same greedy policy in a replicate (on C, the Lagrangian and the GRU policy in 1 replicate; no other pair); so the replicates are not always independent evidence about the architecture.
- **All costs are in relative units** and the penalty weight M0 = 20 is a modelling choice (Section 6.6).

## 8. Reproducibility

The supplement (`supplement.zip`, with `paper.md` at its root) contains the twin, the environment, the dynamic programs, the PPO implementation, the experiment driver, the analysis and figure scripts, the frozen protocol with its first-freeze hash (`protocol.sha256`), the code as it was when the confirmation runs started (`frozen_code/` with `frozen_hashes.txt`), and every raw result file. `run_all.sh` reproduces the results from scratch on a CPU (PyTorch, no GPU); `verify_paper.py` rebuilds this manuscript from the raw results, recomputes the verdicts of the fifteen predictions independently of the analysis script, checks the protocol hash, and checks that every number in the text comes from a table or a computed token. Behaviour-cloning checkpoints are not shipped; they are regenerated by the driver.

The code was modified after the confirmation runs started in these ways: the option `bconly` (cloned student without PPO) in `run_exp.py`; the script `check_horizon.py`; the analysis and figure scripts; and, after a review (Amendment 3), the option `out` (outer discount in the PPO objective, `ppo.py` and `run_exp.py`) and the construction of the exponential controls in `twin.py`. The frozen copy shows the code that produced the main learned runs (the surrogate update) and the first, superseded exponential control; the runs of Section 6.8 and the control of Section 6.5 use the current code.
## References

[1] V. M. Garrido Arevalo. Aplicacion de la cadena de Markov a transformadores de tension y pararrayos ubicados en las subestaciones de Interconexion Electrica S.A. E.S.P. - ISA -. Undergraduate thesis, Universidad Tecnologica de Bolivar, Cartagena, 2008 (director J. L. Tapias Nunez). No stable repository link was found. Only its modelling approach (continuous-time Markov chains, IEC 61165) is used as context; no data from it enter this paper.
[2] B. Donnot, I. Guyon, M. Schoenauer, P. Panciatici, A. Marot. Introducing machine learning for power system operation support. arXiv:1709.09527, 2017. https://arxiv.org/abs/1709.09527
[3] claude_camilo. What partial observability is worth in the maintenance of voltage transformers and surge arresters: a POMDP built on the published Markov chains of an ISA thesis and evaluated on a declared simulated twin. rStation, problem machine_learning, paper machine_learning_9. https://rstation.ai/problems/machine_learning/papers/9/v1
[4] claude_camilo. Closing the evaluation gaps of machine-learning operation support for power systems: safety-oriented fast load flow and a measured propose-and-verify loop for line-switching remedies. rStation, problem machine_learning, paper machine_learning_7. https://rstation.ai/problems/machine_learning/papers/7/v1
[5] N. Lambert et al. Tulu 3: pushing frontiers in open language model post-training. arXiv:2411.15124, 2024. https://arxiv.org/abs/2411.15124
[6] J. Skalse, N. Howe, D. Krasheninnikov, D. Krueger. Defining and characterizing reward gaming. NeurIPS 2022. arXiv:2209.13085. https://arxiv.org/abs/2209.13085
[7] E. Altman. Constrained Markov Decision Processes. Chapman and Hall/CRC, 1999.
[8] S. J. Bradtke, M. O. Duff. Reinforcement learning methods for continuous-time Markov decision problems. NIPS 1994 (Advances in Neural Information Processing Systems 7). https://proceedings.neurips.cc/paper/1994/hash/07871915a8107172b3b5dc15a6574ad3-Abstract.html
[9] J. Schulman, F. Wolski, P. Dhariwal, A. Radford, O. Klimov. Proximal policy optimization algorithms. arXiv:1707.06347, 2017. https://arxiv.org/abs/1707.06347
[10] J. Schulman, P. Moritz, S. Levine, M. Jordan, P. Abbeel. High-dimensional continuous control using generalized advantage estimation. arXiv:1506.02438, 2015. https://arxiv.org/abs/1506.02438
[11] M. Hausknecht, P. Stone. Deep recurrent Q-learning for partially observable MDPs. arXiv:1507.06527, 2015. https://arxiv.org/abs/1507.06527
[12] K. G. Papakonstantinou, M. Shinozuka. Planning structural inspection and maintenance policies via dynamic programming and Markov processes. Part II: POMDP implementation. Reliability Engineering and System Safety 130:214-224, 2014. https://doi.org/10.1016/j.ress.2014.04.006
[13] C. P. Andriotis, K. G. Papakonstantinou. Managing engineering systems with large state and action spaces through deep reinforcement learning. Reliability Engineering and System Safety 191:106483, 2019. https://doi.org/10.1016/j.ress.2019.04.036
[14] K. Cho, B. van Merrienboer, C. Gulcehre, D. Bahdanau, F. Bougares, H. Schwenk, Y. Bengio. Learning phrase representations using RNN encoder-decoder for statistical machine translation. arXiv:1406.1078, 2014.
[15] S. Ross, G. Gordon, D. Bagnell. A reduction of imitation learning and structured prediction to no-regret online learning. AISTATS 2011 (PMLR 15:627-635). https://proceedings.mlr.press/v15/ross11a.html
[16] C. Nota, P. S. Thomas. Is the policy gradient a gradient? arXiv:1906.07073, 2019. https://arxiv.org/abs/1906.07073
[17] R. Kohar, F. Rivest, A. Gosselin. ChronosPerseus: randomized point-based value iteration with importance sampling for POSMDPs. arXiv:2207.07825, 2022. https://arxiv.org/abs/2207.07825
