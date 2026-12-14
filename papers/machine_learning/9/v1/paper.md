# What partial observability is worth in the maintenance of voltage transformers and surge arresters: a POMDP built on the published Markov chains of an ISA thesis and evaluated on a declared simulated twin

## 1. Problem and contribution

Garrido Arevalo [1] (Universidad Tecnologica de Bolivar, 2008, following IEC 61165 [4]) modelled the life of two kinds of substation equipment of Interconexion Electrica S.A. E.S.P. (ISA) as continuous-time Markov chains: voltage transformers (PT, 63 nodes in the files of its Tablas 20 and 21) and surge arresters (PQ, 11 nodes). The rates came from SAP maintenance notices. The chains describe what happens under the maintenance practice of the period (fixed periodicities P1, P2 and P3, opportunistic inspections, corrective work, terminal failure). They do not describe a decision problem: nothing in them says when maintenance should be done, and the equipment's health is not a state. The preprint of Donnot, Guyon, Schoenauer, Panciatici and Marot [2] proposes machine learning for operator support, with imitation of operator decisions and a simulator that verifies what the learning component proposes. Its outlook says the approach will start from Markov decision processes with near-total observability and "progressively" move to partially observable ones [2]. This paper takes that step in a different domain, asset maintenance, on top of the chains of [1].

The question is how much value the belief about a hidden health state adds over (a) fixed periodicities and (b) a naive MDP that treats the last observation as the state, as a function of the quality of the observations, and where it fails. Contributions:

1. **A digital twin of the two thesis chains** with checks: generator rows sum to zero, strong connectivity, analytic and simulated stationary distributions agree, and per-life visit counts are compared with the thesis event counts (Section 3). The comparison shows several anomalies in the published tables that matter for any reuse of the rates (Section 3.2): the printed rate $\mu_{FT\to1}$ of the PT chain is a duration, not a rate; the transition from base state 2 to 3 has no rate, so the printed PT chain is not irreducible; PQ nodes 3 and 7 have a restoration rate inconsistent with their tabulated mean duration; PT has a node 63 that is absent from Tabla 19.
2. **A POMDP extension, declared as ours**: a latent defect on top of the thesis chain, maintenance actions that are also noisy tests, an explicit observation matrix with swept sensitivity and specificity, and relative cost units. Because the chain node and the maintenance notice class are observed, the belief is a single number and a grid dynamic program solves it on a fine grid (no optimality-error bound is established, but refining the grid changes the closed-loop cost little; Section 6.8), so no approximate POMDP solver confounds the comparison.
3. **A pre-specified evaluation**: development on PQ, then code and 14 numbered predictions frozen, then confirmation on PT with 5 replicates per configuration. 11 of the 13 evaluated predictions held; P2 and P14 failed; P10 (about a risk shield) is withdrawn (Sections 6.1 and 6.6).
4. **Measured answers**: gain of belief over a tuned periodic policy and over the naive MDP as a function of test quality, sensitivity to costs, defect parameters and a stress test of rate perturbations, a recurrent policy trained from observable history only, and a hindsight-bias control.

**Scope.** ISA's SAP data are not available. All experiments run on the model of [1] with our extension, simulated. The results say what the model implies; they are not evidence about ISA's equipment. Costs are relative units. The thesis supplies rates and durations, not money, and not a latent health state. The author of [1] and the authors of [2] did not review this work.

## 2. Related work and distinction

*The thesis.* [1] builds the chains and validates them with the MGAT software against the mean sojourn per node (its Tablas 21 and 26). It states that reliability indices could not be computed because the software failed. It contains no decision model. Our twin re-implements the chains independently (Section 3) and adds the decision layer.

*Maintenance as a POMDP.* The foundational finite-horizon theory of partially observable Markov decision processes is due to Smallwood and Sondik [5]; Kaelbling, Littman and Cassandra [6] is the standard tutorial. Condition-based inspection and maintenance planning with POMDPs is established in structural engineering, for example Papakonstantinou and Shinozuka [12] and the deep-RL line of Andriotis and Papakonstantinou [13]. For power transformers, Liang and Parlikad [20] give a Markovian maintenance model with inspection and condition monitoring (dissolved gas analysis, frequency-response analysis) and a value-of-information analysis. We do not claim the POMDP formulation of maintenance as new. What is new here is its construction on top of the published ISA chains, the explicit anomaly audit of those chains, and the measured comparison on PT and PQ with pre-specified predictions.

*Solvers.* We use a grid discretization of the belief simplex in the sense of Lovejoy [7], here one-dimensional. QMDP [8] is a baseline because it is known to avoid information-gathering actions. Point-based methods (PBVI [9], SARSOP [10]) and Monte-Carlo tree search (POMCP [11]) were not run: with a scalar belief, the grid dynamic program is cheaper and its discretization error can be checked directly (Table 8). This is a limitation of coverage, not a claim that they would give the same result.

*Learning from demonstrations.* Imitation of dispatcher decisions is the idea of [2]; we use behaviour cloning from observable history only, as in the DAgger literature [15] the covariate-shift risk is acknowledged and our students are evaluated by closed-loop cost, not by action agreement. The GRU [16] is the recurrent student. Shielding [14] restricts a learned policy by verifying actions against a model; an earlier version of this work included a shield, which we withdraw (Section 6.6).

*Our earlier rStation papers.* The accepted paper machine_learning_7 [18] measured a propose-and-verify loop for power-flow remedies and established the habit used here of counting verifications separately from solver calls and of equalizing training budgets between compared models; Section 6.6 follows it. The accepted paper machine_learning_6 [19] concerns unsupervised fault classification on distribution feeders; it is not used methodologically beyond the practice of freezing predictions before held-out evaluation, and the observation matrix of Section 4 is a place where such a classifier could later be plugged in (not done here).

## 3. The source model and the twin

### 3.1 Thesis chains and how they are used

The thesis defines the Markov property (its Ec. 1), failure rates $\lambda=$ failures per operating time (Ec. 2), restoration rates $\mu=$ repairs per time under repair (Ec. 3) and the mean sojourn $D_i=1/\sum_j q_{ij}$ over outgoing rates (Ec. 5). PT: three age-defined base states (1, 2, 3, with no restoration between them), maintenance nodes MP (P1, P2, P3, PN, G; nodes 5 to 17), programmed corrective nodes MCP (18 to 33), forced corrective nodes MCF (34 to 62), terminal failure FT (node 4, return to node 1 by replacement). PQ: one base state, FT (node 2), one grouped MP node (3), MCP 4 to 7, MCF 8 to 11. All rates are in 1/year and were extracted by `extract_rates.py` from Tablas 20 and 25 to `data/rates_*.csv` (132 PT rates, 20 PQ rates); the event and duration tables (21 and 26) to `data/events_*.csv`.

The twin builds the generator $Q$ from these rates: $q_{ij}=\lambda_{ij}$ or $\mu_{ij}$, $q_{ii}=-\sum_{j\ne i}q_{ij}$. Checks that pass: the maximum absolute row sum of $Q$ is 1.8e-15 (PT) and 4.0e-13 (PQ); with the repairs listed below the PT chain has 1 strongly connected component; the stationary distribution from the linear system and from a long simulated path differ by at most 0.0013 (PT, $3\times10^6$ events) and 0.00000005 (PQ).

### 3.2 Anomalies found in the published tables

1. **$\mu_{FT\to1}$ in Tabla 20 is a duration.** It is printed as 0.0055; Tabla 21 gives the mean sojourn of FT as 0.005479 years (two days), i.e. a rate of 182.5 per year. Used literally as a rate, the chain spends 86% of its time in terminal failure and the stationary up-fraction is 0.105. We use 182.5 per year; with it the stationary up-fraction (base states) is 0.740. (The PQ value printed, 1851.2 per year, is consistent with Tabla 26.)
2. **No rate from base state 2 to base state 3.** Only $\lambda_{1\to2}=0.0474$ is printed; the thesis states that base-state changes are age-defined. Without a rate, 17 PT nodes (3, 14 to 17, 28 to 33, 57 to 62) cannot be reached and the chain is not irreducible. The simulation in the thesis has 3.68 visits to node 3 per life, so state 3 is reached. We treat the age change as a rate and fit one number, $\lambda_{2\to3}=$ 0.0222 per year, so that the expected time in node 3 per life equals the thesis value (Tabla 21 total duration divided by 2500 lives, 0.713 years). This is the only fitted parameter of the twin.
3. **$\mu_{6\to1}$.** The thesis formula for the restoration rate of node 6 subtracts $\lambda_{1\to6}$, a rate that enters the node, in the sum of outgoing rates. Applied as printed it gives 4.957; the tabulated value is 5.3865, which equals the formula without the entering rate (5.386). The table is internally consistent with $D=1/\sum$ outgoing rates; the printed formula is not what was computed. For all 63 PT nodes, $1/\sum_j q_{ij}$ from Tabla 20 equals the Tabla 21 column $D_{calc}$ within 0.003% (node 2 excludes the missing $2\to3$ rate).
4. **Node 63** appears in Tabla 20 ($\lambda_{12\to63}$, $\mu_{63\to2}=1.4184$) and Tabla 21 (9 events) but not in Tabla 19. We keep it as a programmed corrective node after P3 in state 2.
5. **PQ nodes 3 and 7.** $\mu_{3\to1}=5801.35$ per year (mean 1.5 hours) but Tabla 26 gives $D_{calc}$ of 7.29e-6 years (3.8 minutes): a mismatch of 2264%. Node 7: 51%. All other PQ nodes agree within 0.3%. We use Tabla 25 as printed.
6. **P1 inspections were assumed**, not observed, and the model does not reproduce the assumption: the thesis (Section 7.4) assumed 15, 10 and 5 P1 inspections per equipment in base states 1, 2 and 3 because P1 notices are filed per substation. The very high P1 rate ($\lambda_{1\to5}=9.13$ per year, mean duration 0.5 hour, $\mu_{5\to1}=17520$) is therefore an assumption of [1]. The thesis itself notes (after its Tabla 22) that its simulated P1 visits per life (133.6, 44.1 and 2.9 in base states 1, 2, 3) differ from the 15, 10 and 5 assumed.

### 3.3 Reproduction of the thesis tables

A life starts at node 1 and ends at the first visit to FT; the thesis used 2500 such lives (its node 4 has exactly 2500 events). For the 21 PT nodes with at least 200 events (besides FT), the analytic expected number of visits per life of the twin differs from the thesis count divided by 2500 by a median of 4.5% and a maximum of 13.1% (Table 1, Figure 1). The largest differences are in node 2 and the P2 and P3 maintenance nodes, which depend on the fitted $\lambda_{2\to3}$ and on the way age-defined states were simulated in MGAT. A Gillespie simulation of 2500 lives gives mean sojourns within a median of 1.1% of the thesis $D_{calc}$ for the 22 nodes with at least 200 simulated events (maximum 12.0%), against a median of 2.55% for the thesis's own MGAT simulation on the nodes with at least 200 events (maximum 9.25%). PQ: expected life 29.43 years against 29.5 stated in the thesis; visits per life of node 1 2.12 against 2.16. The PQ stationary up-fraction is 0.99997.

| PT node | thesis events (Tabla 21) | visits per life, thesis (events/2500) | visits per life, twin (analytic) | rel. error (%) |
|---|---|---|---|---|
| 1 | 374723 | 149.89 | 152.02 | 1.4 |
| 2 | 132332 | 52.93 | 57.23 | 8.1 |
| 3 | 9189 | 3.68 | 3.59 | 2.5 |
| 5 | 333966 | 133.59 | 135.42 | 1.4 |
| 6 | 15646 | 6.26 | 6.36 | 1.7 |
| 7 | 16064 | 6.43 | 6.50 | 1.1 |
| 8 | 1382 | 0.55 | 0.58 | 4.5 |
| 9 | 4011 | 1.60 | 1.68 | 4.6 |
| 10 | 110288 | 44.12 | 47.83 | 8.4 |
| 11 | 8504 | 3.40 | 3.63 | 6.8 |
| 12 | 6185 | 2.47 | 2.64 | 6.9 |
| 13 | 3944 | 1.58 | 1.69 | 6.8 |
| 14 | 7218 | 2.89 | 2.80 | 3.0 |
| 15 | 608 | 0.24 | 0.24 | 2.8 |
| 16 | 702 | 0.28 | 0.29 | 1.8 |
| 37 | 554 | 0.22 | 0.25 | 13.1 |
| 41 | 221 | 0.09 | 0.09 | 1.4 |
| 47 | 414 | 0.17 | 0.19 | 12.1 |
| 48 | 256 | 0.10 | 0.11 | 5.7 |
| 50 | 267 | 0.11 | 0.11 | 1.4 |
| 53 | 241 | 0.10 | 0.11 | 12.3 |

Table 1. PT nodes with at least 200 events in Tabla 21: visits per life in the twin (analytic, with $\lambda_{2\to3}$ fitted on node 3) and in the thesis. Node 3 is the fitted node.

![Visits per life: twin versus thesis tables, PT (left) and PQ (right), logarithmic axes, identity line in black. Points close to the line indicate agreement; nodes with 5 to 199 thesis events (orange) scatter more. The two PQ points far off the line are nodes with 4 thesis events, where Poisson noise alone is large.](supplement/figure-1.png)

Figure 1. Twin validation against the thesis event tables.

## 4. The decision model (our extension)

### 4.1 POMDP

The chain state is $n\in\{1,\dots,N\}$ ($N=63$ for PT, 11 for PQ). We add a latent defect $z\in\{0,1\}$ so the hidden state is $x=(n,z)$. This is an extension; the thesis defines base states by age only. Let $Q^{\text{nat}}$ be the thesis generator without the rates that initiate scheduled maintenance ($\lambda_{1\to5,6,7}$, $\lambda_{2\to10,11,12}$, $\lambda_{3\to14,15,16}$ for PT; $\lambda_{1\to3}$ for PQ) and $Q^{\text{hist}}$ the generator with them. $Q^{\text{hist}}$ is the maintenance practice behind the thesis rates ("thesis-rate maintenance", a memoryless randomization). Defect effects:

- hazard transitions (to MCP, MCF or FT nodes from base or maintenance nodes) are multiplied by $m_1$ if $z=1$ and $m_0$ if $z=0$, with $m_0=1/(1+\bar q(\rho-1))$ and $m_1=\rho m_0$, so the population-average hazard under the thesis-rate practice equals the thesis rate when the time-averaged defect prevalence is $\bar q$ (baseline $\rho=10$, $\bar q=0.2$);
- onset $z:0\to1$ at rate $\alpha$, found by root finding so that the prevalence of defects during up time under thesis-rate maintenance equals $\bar q$ (0.225 per year for PT, 0.037 for PQ);
- a completed P1, P2 or P3 maintenance clears the defect with probability 0, 0.5 and 0.9 respectively (PQ's grouped MP uses 0.5); a corrective (MCP, MCF) repair or a replacement clears it with probability 1.

With $\alpha$ and $m_z$ calibrated this way the expected life to terminal failure under thesis-rate maintenance is 29.43 years for PQ (plain chain 29.43; the two coincide by construction because PQ has one terminal hazard) and 30.54 years for PT (plain chain 30.20).

**Tuple** $(\mathcal X,\mathcal A,P_a,\mathcal O,Z,c,\gamma)$. Decisions are taken every $\Delta=1/12$ year while the equipment is in a base node (otherwise the only action is to wait). Actions for PT: wait, P1, P2, P3, replace. P$k$ moves the chain into the thesis node MP-$b$-P$k$ for the current base state $b$ and then lets the thesis dynamics run (its own MCP branches and restoration $\mu$). PQ: wait, MP, replace. Replacement (an addition to the thesis, which only has reactive FT$\to1$) enters FT and returns to node 1 at the thesis restoration rate. The epoch transition is exact: $P_a=\exp(Q^{\text{nat}}\Delta)$ started from the post-action node, computed by matrix exponential (equivalent to uniformization; rows sum to one within 0.3e-15). Expected epoch costs and up-times are computed exactly from the same exponential by the augmented-matrix integral of Van Loan [17]. To make the notice class observable, the epoch state carries the class of the last non-base node entered (none, P1, P2, P3, MCP, MCF, FT).

**Observations.** At the end of an epoch the operator sees the node $n'$ and the notice class $f'$ (as SAP notices would show). If $f'$ is P1, P2 or P3 a test result $y\in\{0,1\}$ is produced with
$$Z(y=1\mid f',z')=\begin{cases}s_{f'} & z'=1\\ 1-\mathrm{sp}_{f'} & z'=0,\end{cases}$$
with sensitivities $s=(0.4,0.7,0.9)$ and specificities $\mathrm{sp}=(0.95,0.95,0.98)$ for P1, P2, P3 (PQ's grouped MP: 0.7, 0.95). These numbers are modelling assumptions, not ISA data. A scale $\theta\in[0,1]$ keeps the false-alarm rate $1-\mathrm{sp}$ fixed and sets $s_\theta=(1-\mathrm{sp})+\theta(s-(1-\mathrm{sp}))$, so $\theta=0$ is an uninformative test and $\theta=1$ the baseline; "perfect" means $s=\mathrm{sp}=1$. For tractability the test reads the defect at the end of the epoch, not at the instant the maintenance finishes. Delay in test results is not modelled (a limitation).

**Belief.** The node and class are observed, so only the defect probability $b=\Pr(z=1\mid\text{history})$ is unknown. After action $a$ from $(n,b)$ and observation $o=(n',f',y)$,
$$b'=\frac{\sum_{z}b_z\,P_a\big((n,z)\to(n',f',1)\big)\,Z(y\mid f',1)}{\sum_{z,z'}b_z\,P_a\big((n,z)\to(n',f',z')\big)\,Z(y\mid f',z')},\qquad b_1=b,\ b_0=1-b.$$

**Objective.** Cost per epoch $c(x,a)$ = lump costs on entering nodes (P1 1, P2 15, P3 50, MCP 40, MCF 120, FT 1500, planned replacement 600) + downtime (planned: 100 per year in MP and MCP nodes; forced: 1000 per year in MCF and FT). All are **relative units**, chosen by us to make failure about 10 to 100 times a maintenance visit; Section 6.4 varies them. The policies minimize $\mathbb E\sum_t\gamma^t c_t$ with $\gamma=e^{-0.05\Delta}$ for design, and are scored by the undiscounted cost rate per year over a 40-year horizon from a new unit. An elective replacement enters the FT node with its own notice class; it is charged the replacement lump (600) plus the FT sojourn at the forced-downtime rate (mean 0.0055 years, about 5.5 units, below 1 percent of the lump), and that interval is unavailability. The 'forced downtime' label for it is a bookkeeping convention, and neither a forced-event statistic nor a failure-count comparison between policies is reported in this paper. Availability is the expected fraction of time in the base nodes, the up states of the chain in the sense of IEC 61165; planned maintenance counts as unavailability.

**Belief dynamic program.** The value $V(n,b)$ is computed on a 33-point grid in $b$ (denser near 0 and 1) with linear interpolation and value iteration. The full-observation MDP on $(n,z)$ is solved by value iteration and gives the benchmark and the QMDP values $Q(n,b,a)=\sum_z b_z Q_{\text{MDP}}(n,z,a)$.

**No safety constraint.** An earlier version of this work evaluated a risk shield on top of the policies. Its implementation differed from its specification and its forced-event statistic mixed elective replacement with failure, so the shield, its predictions and its results are withdrawn (Section 6.6). Nothing here claims a constrained policy.

### 4.2 Policies compared

1. **Thesis-rate maintenance**: $Q^{\text{hist}}$, no decisions.
2. **Tuned fixed periodicity**: P1, P2, P3 and replacement at fixed intervals since last done (grid search over 192 PT and 28 PQ combinations on 150 lives with a separate seed, then evaluated on independent seeds), ignoring observations. Replacement only by age.
3. **Naive MDP**: the full-observation MDP policy applied with the last test result as if it were the state (observation treated as state).
4. **QMDP** and 5. **belief policy** (grid DP, scalar belief).
6. **Full-observation MDP** (called the benchmark below): knows $z$. It is optimized for the discounted objective and scored on the undiscounted 40-year cost rate, so it is a benchmark, not a proven bound on the scored objective.
7. **Learned from observable history** (Section 5): GRU imitating the belief policy; MLP imitating a noisy tuned-periodic "dispatcher".

## 5. Learning protocol and accounting

*Imitation.* Demonstrations come from 300 lives of 40 years. Student inputs are observable only: base state, epochs since the last P1, P2, P3 action and since replacement, last notice class, current test result (none, negative, positive), previous action. Labels may use hidden information (they come from the teacher policy). A hindsight-bias control trains a student to imitate the full-observation MDP with and without the hidden defect as an input. During development on PQ the first demonstration recorder stored the epochs-since-action clocks after the update, which leaks the action (student agreement was near 1 and closed-loop cost was far worse than the teacher); the recorder was corrected before any result reported here, and students are scored on closed-loop cost, not agreement.

*Computation.* Everything ran on a two-core CPU without GPU. PyTorch 2.15 (CPU) was used for the students only (GRU with 32 units; MLP with two layers of 64). Model construction, exact matrix exponentials, dynamic programs and policy evaluation are in numpy/scipy. Wall-clock times are in Table 7.

*Protocol.* Development on PQ (11 nodes): code and tuning rules were fixed using PQ. Then code and 14 predictions were frozen (`protocol.md`, `frozen_hashes.txt`; the hashes were computed about one minute after the PT runs were started, and file modification times show no edit after the freeze). PT (63 nodes) is the confirmation system; PQ runs are repeated with the frozen code and are labelled development. Replicates: 5 independent seeds, each with 300 simulated lives of 40 years, the same seeds for all policies (paired comparisons); intervals are Student $t$ intervals over the 5 replicates (4 degrees of freedom) and reflect simulation noise only.

## 6. Results

### 6.1 Pre-specified predictions

| ID | Prediction (pre-specified, PT) | Observed | Verdict |
|---|---|---|---|
| P1 | gain(theta=1) >= 5% and positive in all 5 replicates | 0.214 (positive in 5/5) | **holds** |
| P2 | abs(belief - periodic)/periodic <= 3% at theta=0 | 0.043 | **FAILS** |
| P3 | gain(theta) increases over theta = 0, 0.25, 0.5, 1 | 0.043, 0.068, 0.128, 0.214 | **holds** |
| P4 | QMDP cost >= 1.02 x belief cost (theta=1) | 1.337 | **holds** |
| P5 | naive MDP cost >= 1.10 x belief cost (theta=1) | 1.355 | **holds** |
| P6 | full-observation MDP cost <= 0.80 x belief cost (theta=1) | 0.677 | **holds** |
| P7 | share of the periodic-to-benchmark gap closed by belief <= 0.5 (theta=1) | 0.457 | **holds** |
| P8 | thesis-rate maintenance cost >= 1.10 x tuned periodic cost (theta=1) | 1.234 | **holds** |
| P9 | GRU imitating belief policy within 5% of belief cost (theta=1) | 0.000 | **holds** |
| P10 | shield (1.25) cuts naive forced events by >= 20% (theta=1); WITHDRAWN, see Section 6.6 | n/a | **withdrawn** |
| P11 | PT gain exceeds PQ gain by >= 3 points (theta=1) | 0.108 | **holds** |
| P12 | belief beats nominally tuned periodic in >= 8 of 10 rate draws | 10 | **holds** |
| P13 | DP value vs simulated discounted cost within 2% (PT, full observation) | 0.003 | **holds** |
| P14 | perfect tests: belief cost <= 1.10 x full-observation benchmark | 1.160 | **FAILS** |

Table 2. 11 of the 13 evaluated predictions hold on PT. P2 and P14 fail. P7 holds narrowly. P10 is withdrawn and not counted (Section 6.6). "Gain" is the relative cost reduction of the belief policy against the tuned periodic policy.

P2 failed because the belief policy at zero test information already beats the coarse tuned periodic grid by 4.3% in PT: part of the advantage of the model-based policy is stage-dependent scheduling and replacement, not information. The information value (belief policy cost with informative tests relative to uninformative tests) is therefore the cleaner measure: 17.9% at $\theta=1$ in PT and 10.4% in PQ. P14 failed (ratio 1.160, threshold 1.10): even perfect tests, obtained only when a test is paid for, leave the belief policy 16% above the benchmark.

### 6.2 Policies at baseline test quality

| Policy | Cost rate [95% CI] | Availability | Planned downtime (yr/yr) |
|---|---|---|---|
| thesis-rate maintenance (continuous time) | 99.6 [97.2, 102.1] | 0.750 | 0.250 |
| tuned fixed periodicity | 80.7 [78.5, 83.0] | 0.852 | 0.148 |
| naive MDP (last test as state) | 86.0 [84.6, 87.4] | 0.990 | 0.009 |
| QMDP | 84.8 [83.0, 86.7] | 0.990 | 0.009 |
| belief policy (grid DP) | 63.5 [62.7, 64.3] | 0.918 | 0.082 |
| full-observation MDP (benchmark) | 43.0 [42.0, 43.9] | 0.934 | 0.066 |

Table 3. PT (confirmation), $\theta=1$, 5 replicates of 300 lives over 40 years. Cost rate in relative units per year.

| Policy | Cost rate [95% CI] | Availability | Planned downtime (yr/yr) |
|---|---|---|---|
| thesis-rate maintenance (continuous time) | 46.9 [45.1, 48.6] | 1.000 | 0.000 |
| tuned fixed periodicity | 37.3 [36.4, 38.2] | 1.000 | 0.000 |
| naive MDP (last test as state) | 49.2 [46.7, 51.7] | 1.000 | 0.000 |
| QMDP | 49.2 [46.7, 51.7] | 1.000 | 0.000 |
| belief policy (grid DP) | 33.3 [32.8, 33.9] | 1.000 | 0.000 |
| full-observation MDP (benchmark) | 20.1 [20.0, 20.3] | 1.000 | 0.000 |

Table 4. PQ (development system), $\theta=1$.

In PT the belief policy costs 63.5 [62.7, 64.3] against 80.7 [78.5, 83.0] for the tuned periodic policy: a gain of 21.4% [19.5, 23.3], positive in 5 of 5 replicates, and it closes 0.46 [0.42, 0.49] of the distance from periodic to the full-observation benchmark. The naive MDP (86.0) and QMDP (84.8) are worse than the periodic policy: they almost never inspect, so they never learn the hidden state. The belief policy performs 4.1 P1 visits per year, which have no repair effect (clearing probability 0) and cost one unit each; they are bought as sensors. QMDP performs 0.00 per year. The thesis-rate practice is the most expensive (99.6) and has the lowest availability (0.750 against 0.918 for belief and 0.934 for the benchmark), driven by the long P2 and P3 visits (mean durations of 0.19 to 1.0 years in Tabla 21). In PQ the gain is 10.6% [9.4, 11.9] and the gap closed is 0.23 [0.21, 0.25]; PQ availability is within 0.0001 of one for every policy, so PQ is a cost problem about failure (FT) risk, not about availability.

### 6.3 Value of the observation quality

| System | theta | Periodic | Naive | Belief | Ceiling | Gain of belief over periodic [95% CI] | Gap closed |
|---|---|---|---|---|---|---|---|
| PT | 0 | 80.7 | 89.6 | 77.2 | 43.0 | 4.3% [2.1, 6.5] | 0.09 |
| PT | 0.25 | 80.7 | 89.0 | 75.2 | 43.0 | 6.8% [4.9, 8.8] | 0.15 |
| PT | 0.5 | 80.7 | 87.8 | 70.4 | 43.0 | 12.8% [10.6, 15.0] | 0.27 |
| PT | 1 | 80.7 | 86.0 | 63.5 | 43.0 | 21.4% [19.5, 23.3] | 0.46 |
| PT | perfect | 80.7 | 78.3 | 49.8 | 43.0 | 38.3% [37.4, 39.2] | 0.82 |
| PQ | 0 | 37.3 | 49.2 | 37.2 | 20.1 | 0.3% [-1.0, 1.5] | 0.01 |
| PQ | 0.25 | 37.3 | 49.2 | 36.2 | 20.1 | 3.0% [0.9, 5.2] | 0.07 |
| PQ | 0.5 | 37.3 | 49.2 | 35.1 | 20.1 | 5.9% [3.9, 8.0] | 0.13 |
| PQ | 1 | 37.3 | 49.2 | 33.3 | 20.1 | 10.6% [9.4, 11.9] | 0.23 |
| PQ | perfect | 37.3 | 49.2 | 31.0 | 20.1 | 17.0% [15.6, 18.4] | 0.37 |

Table 5. Mean cost over 5 replicates and gain of the belief policy over tuned periodic, as a function of test quality $\theta$ (0 uninformative; 1 baseline; perfect: $s=\mathrm{sp}=1$). Figure 2 plots the same data with intervals.

![Cost rate versus observation quality for PT (left) and PQ (right). Lines: thesis-rate maintenance (grey), tuned fixed periodicity (blue), naive MDP (orange), belief policy (green), full-observation benchmark (black); bars are 95 percent intervals over 5 replicates. The belief policy approaches the benchmark as tests improve in PT; in PQ it stays far from it.](supplement/figure-2.png)

Figure 2. Cost versus observation quality.

The gain grows monotonically with $\theta$ in both systems (P3 holds). In PT it rises from 4.3% at $\theta=0$ to 21.4% at 1 and 38.3% with perfect tests. In PQ it is 0.3% at $\theta=0$ (belief and periodic coincide, as they should without information; positive in only 3 of 5 replicates), 10.6% at 1 and 17.0% with perfect tests. PQ is where the question "when does it fail" has its sharpest answer: the base state is long (about 14 years), maintenance is rare, tests occur only when a maintenance is paid for, and the belief policy closes at most 0.37 [0.35, 0.39] of the gap to full observation even with perfect tests. P11 holds: PT gain exceeds PQ gain by 10.8 points at $\theta=1$, consistent with PT having a cheap inspection (P1) that can be used as a sensor and PQ having none; we did not isolate this mechanism with a PQ variant that has a cheap inspection.

### 6.4 Sensitivity to costs, defect parameters and test specificity

| System | Variation | Periodic | Belief | Naive | Ceiling | Gain [95% CI] | Gap closed | Replicates with gain > 0 |
|---|---|---|---|---|---|---|---|---|
| PT | baseline (theta=1) | 80.7 | 63.5 | 86.0 | 43.0 | 21.4% [19.5, 23.3] | 0.46 | 5/5 |
| PT | failure and replacement costs x0.5 | 49.4 | 42.4 | 49.6 | 29.4 | 14.2% [12.1, 16.3] | 0.35 | 5/5 |
| PT | failure and replacement costs x2 | 124.8 | 98.4 | 160.7 | 70.1 | 21.1% [19.0, 23.3] | 0.48 | 5/5 |
| PT | planned-downtime cost x0.2 | 67.6 | 54.4 | 85.3 | 37.7 | 19.5% [17.6, 21.4] | 0.44 | 5/5 |
| PT | planned-downtime cost x5 | 91.8 | 84.6 | 91.6 | 69.3 | 7.8% [6.5, 9.2] | 0.32 | 5/5 |
| PT | defect hazard ratio 3 (baseline 10) | 78.1 | 69.2 | 77.2 | 57.9 | 11.5% [9.9, 13.0] | 0.44 | 5/5 |
| PT | defect hazard ratio 30 | 79.8 | 59.2 | 90.7 | 32.9 | 25.8% [23.5, 28.0] | 0.44 | 5/5 |
| PT | defect prevalence 0.1 (baseline 0.2) | 80.2 | 63.9 | 79.7 | 46.6 | 20.3% [17.0, 23.5] | 0.48 | 5/5 |
| PT | defect prevalence 0.4 | 82.4 | 68.1 | 88.1 | 48.4 | 17.4% [15.8, 19.0] | 0.42 | 5/5 |
| PT | test specificity 0.8-0.85 | 80.7 | 72.8 | 86.5 | 43.0 | 9.8% [8.4, 11.1] | 0.21 | 5/5 |
| PQ | baseline (theta=1) | 37.3 | 33.3 | 49.2 | 20.1 | 10.6% [9.4, 11.9] | 0.23 | 5/5 |
| PQ | failure and replacement costs x0.5 | 21.4 | 19.4 | 24.8 | 10.7 | 9.1% [7.1, 11.1] | 0.18 | 5/5 |
| PQ | failure and replacement costs x2 | 64.8 | 58.0 | 98.0 | 39.1 | 10.5% [9.5, 11.6] | 0.27 | 5/5 |
| PQ | planned-downtime cost x0.2 | 37.3 | 33.3 | 49.2 | 20.1 | 10.6% [9.4, 11.9] | 0.23 | 5/5 |
| PQ | planned-downtime cost x5 | 37.3 | 33.4 | 49.2 | 20.1 | 10.6% [9.4, 11.9] | 0.23 | 5/5 |
| PQ | defect hazard ratio 3 (baseline 10) | 46.3 | 44.7 | 49.7 | 37.6 | 3.6% [2.6, 4.5] | 0.19 | 5/5 |
| PQ | defect hazard ratio 30 | 32.7 | 26.8 | 50.6 | 10.0 | 18.1% [14.6, 21.5] | 0.26 | 5/5 |
| PQ | defect prevalence 0.1 (baseline 0.2) | 44.3 | 40.6 | 49.8 | 28.4 | 8.3% [6.8, 9.9] | 0.23 | 5/5 |
| PQ | defect prevalence 0.4 | 33.0 | 27.4 | 48.6 | 13.9 | 17.1% [15.7, 18.5] | 0.30 | 5/5 |
| PQ | test specificity 0.8-0.85 | 37.3 | 34.5 | 49.2 | 20.1 | 7.5% [6.1, 8.9] | 0.16 | 5/5 |

Table 6a. Sensitivity at $\theta=1$ (5 replicates each). "Gap closed" is (periodic - belief)/(periodic - benchmark).

The gain of belief over periodic is positive in every replicate of every variation in both systems (last column), and ranges in PT from 7.8% to 25.8%. The smallest PT gain is where planned downtime is five times more expensive: the tuned periodic policy then degenerates to no maintenance at all, and cost is dominated by the trade between failure costs and the outages that maintenance itself causes. The PQ downtime sweeps change nothing because PQ maintenance outages last hours. Lower specificity (0.8 to 0.85) lowers the PT gain to 9.8%: false alarms trigger unneeded maintenance. A weaker defect hazard ratio (3) lowers it to 11.5%, a stronger one (30) raises it to 25.8%. All cost units are ours; these sweeps bound how conclusions depend on them but do not make them ISA's.

### 6.5 Learning from observable history, surrogate and accounting

| System | Policy | Cost rate (theta=1) | Held-out action agreement | Training time |
|---|---|---|---|---|
| PT | belief policy (teacher) | 63.5 | - | - |
| PT | GRU on observable history, labels from belief policy | 63.4 | 0.967 | 24 s |
| PT | MLP imitating noisy tuned-periodic dispatcher (eps=0.1) | 81.4 | 0.921 | - |
| PT | noisy dispatcher itself is not scored; tuned periodic (teacher without noise) | 80.7 | - | - |
| PT | MLP imitating full-observation MDP, observable inputs only | 88.6 | 0.929 | - |
| PT | same imitation with the hidden defect as input (not deployable) | n/a | 1.000 | - |
| PQ | belief policy (teacher) | 33.3 | - | - |
| PQ | GRU on observable history, labels from belief policy | 33.3 | 0.968 | 21 s |
| PQ | MLP imitating noisy tuned-periodic dispatcher (eps=0.1) | 37.3 | 0.950 | - |
| PQ | noisy dispatcher itself is not scored; tuned periodic (teacher without noise) | 37.3 | - | - |
| PQ | MLP imitating full-observation MDP, observable inputs only | 49.2 | 0.994 | - |
| PQ | same imitation with the hidden defect as input (not deployable) | n/a | 1.000 | - |

Table 6b. Students trained on demonstrations and evaluated in closed loop ($\theta=1$). Agreement is the fraction of held-out decisions matching the teacher; it is high even when the closed-loop policy fails (see the observable-only imitation of the full-observation MDP).

A GRU that sees only the observable history reproduces the belief policy's cost in both systems (P9 holds: PT difference 0.03%), so a recurrent policy can reproduce a model-based teacher's cost from observable history. This shows successful imitation of behaviour, not that the network represents the Bayesian belief, which would need a separate analysis. The imitator of the noisy periodic dispatcher matches the periodic policy (81.4 against 80.7 in PT): imitation reproduces a dispatcher, it does not improve on it. The hindsight-bias control shows why inputs must be observable: a student with the hidden defect as input agrees with the full-observation MDP on 100.0% of held-out decisions but cannot be deployed, while the observable-only student reaches 92.9% agreement and a closed-loop cost of 88.6, no better than the naive MDP (86.0).

| System | MDP solve (s) | Belief DP solve (s) | Demonstration collection (s) | GRU training (s) | DP lookup (microseconds / decision) | GRU step (microseconds / decision) |
|---|---|---|---|---|---|---|
| PT | 0.69 | 1.79 | 0.39 | 24.0 | 0.19 | 0.81 |
| PQ | 0.13 | 0.09 | 0.13 | 20.9 | 0.16 | 0.52 |

Table 7. Computing times (single run, two-core CPU, not repeatable better than tens of percent). The dynamic program for the belief policy takes 1.8 s in PT; training the GRU takes 24 s and needs the dynamic program's output as labels. A learned surrogate therefore does not pay back in this setting, where the model is known and small. It could pay back only if the exact model were too expensive to solve or unavailable, which we did not test. No model-free reinforcement learning was run.

### 6.6 Withdrawn: risk shield (P10)

A first version of this work reported a risk shield and a prediction (P10) that it would cut forced events of the naive policy by at least 20 percent. We withdraw them. The reviewers of that submission showed that (a) the implemented shield excluded replacement from the alternatives and accepted any risk-reducing alternative without requiring that it meet the threshold, which is not the rule specified in the method; with the specified minimum-risk rule that includes replacement, availability in one targeted PT run was 0.98 and not 0.23, so the reported availability collapse depended on an undisclosed restriction; (b) at 1,188 of 143,999 base-node decisions in a PQ run no non-replacement action met the threshold and the code did not report infeasibility; and (c) the forced-event statistic counted elective replacements, which enter the FT node, as forced failures. We have not rerun a corrected shield, so no claim about a shield, a risk-availability trade-off or the cost of verification remains in this paper. P10 is excluded from the count of predictions that held. The code and raw outputs of the withdrawn shield are kept in the supplement only for audit and are not used by any table here.

### 6.7 Stress test of rate perturbations

This is a stress test, not an estimate of the uncertainty of the thesis rates. For 10 draws, each rate was resampled from its count (the node's thesis event count, split over outgoing transitions in proportion to their rates; Gamma with shape count + 1/2, minimum count 1; restoration rates with the node's count). The counts are the event counts of the thesis's own 2,500-life simulation (Tablas 21 and 26), not the SAP observations and exposure times from which the thesis estimated its rates, so the perturbation size is a design choice: a longer thesis simulation would have produced smaller perturbations without adding information about ISA's equipment. Policies were designed with nominal rates and evaluated in the perturbed twin, with the belief tracked by the nominal model; the defect parameters were not perturbed.

| System | Periodic (nominal tuning) | Belief (nominal model) | Belief re-solved on perturbed rates | Naive | Thesis-rate | Gain of belief over periodic: mean (range) | Draws with belief < periodic |
|---|---|---|---|---|---|---|---|
| PT | 81.0 | 63.7 | 63.8 | 86.9 | 99.6 | 21.3% (19.5 to 22.9) | 10/10 |
| PQ | 37.4 | 33.6 | 33.5 | 49.1 | 47.5 | 10.3% (8.9 to 11.8) | 10/10 |

Table 9. Rate-perturbation draws (cost rates in relative units).

The belief policy designed on nominal rates beats the nominally tuned periodic policy in 10 of 10 draws in PT (P12 holds) and its cost is within a small margin of the policy re-solved on the perturbed rates. This shows robustness to the specified perturbation distribution only, not calibrated robustness to estimation uncertainty, and it does not test misspecification of the observation matrix or of the defect model, which the belief policy and the dynamic program know exactly.

### 6.8 Solver checks

| System | DP value V(node 1, z=0), full observation | Simulated discounted cost (150 y, 5 x 400 lives) | Difference | Belief policy cost for K = 9 / 17 / 33 / 65 | Belief DP value V(node 1, b=0) for K = 9 / 17 / 33 / 65 | Same seed gives identical run |
|---|---|---|---|---|---|---|
| PT | 825.9 | 828.4 | 0.31% | 63.8 / 63.4 / 63.5 / 63.3 | 1155 / 1192 / 1213 / 1220 | yes |
| PQ | 404.2 | 404.7 | 0.13% | 34.9 / 33.3 / 33.3 / 33.4 | 573 / 620 / 642 / 654 | yes |

Table 10. The simulated discounted cost of the optimal full-observation policy matches the dynamic program value (P13 holds, difference 0.31% in PT). The belief value $V(1,0)$ increases with the grid size and is a lower bound-like estimate (linear interpolation of a concave function underestimates it), while the closed-loop cost of the resulting policy changes little from $K=17$: the policy, not the reported value, is what the comparisons use. Runs with the same seed are bit-identical.

## 7. Limitations

- **No ISA data.** Every number is a property of the thesis chains and our extension. The latent defect, the test matrix, the clearing probabilities, the cost units, the discount rate and the epoch length are assumptions. Conclusions about ISA's practice cannot be drawn.
- **The thesis rates have documented problems** (Section 3.2): one printed rate is a duration, one transition has no rate and is fitted, two PQ restoration rates disagree with tabulated durations, the P1 counts were assumed, and the chain assigns exponential holding times to maintenance visits that in practice are scheduled (the "thesis-rate" policy is a memoryless randomization, not ISA's calendar).
- **The belief policy and the dynamic program know the exact model**, including the observation matrix and the defect parameters. A deployed system would have to estimate them. The rate-perturbation test covers only rates and is a stress test (Section 6.7).
- **Coverage of solvers.** No PBVI, SARSOP, POMCP or model-free recurrent RL was run. The recurrent network only imitates a model-based teacher. A model-free recurrent agent could behave differently.
- **Periodic baseline.** The tuned fixed-periodicity policy comes from a coarse grid and does not use stage-dependent or condition-dependent timing, so its gap to the belief policy at zero information (4.3% in PT) is not information value (P2). The cleaner measure is the belief policy at $\theta=1$ versus $\theta=0$.
- **Observation simplifications.** Tests read the defect at the end of the epoch and there is no delay between test and result; monitoring (online) signals are not modelled; the node and notice class are assumed observed without error.
- **Statistics.** Five replicates per configuration give wide $t$ intervals; intervals reflect simulation noise only. The PQ results were produced with the development code and thresholds were informed by PQ, so PQ is not a confirmation system. Several tables rely on single configurations of the cost units.
- **Withdrawn shield.** See Section 6.6. No constrained or risk-limited policy is evaluated here. The `forced_down` and `forced_events_per_year` fields in the raw files are not valid event counts (the second records the last notice class of each epoch and includes elective replacements) and no table or statement here uses them. No failure-count comparison between policies is reported; the cost and availability comparisons do not depend on them.
- **Ceiling and information value.** The full-observation policy is a benchmark optimized for a different (discounted) objective than the one scored. At $\theta=0$ the tests carry no information, but the observed node, the notice class and survival still inform the belief about the defect. The headline percentages mix information value with the coarse periodic baseline (P2), and the dynamic program has no proven optimality-error bound.
- **Reference check.** References [3], [10], [11], [12], [13], [14], [15], [18], [19] and [20] were checked against publisher, repository or rStation records; the rest are standard citations given from the authors' knowledge, with DOIs or stable links where available.

## 8. Reproducibility

`supplement/` contains: `code/` (`extract_rates.py`, `tw.py` twin, `twin_validate.py`, `pomdp.py`, `solve.py`, `sim.py`, `exp.py`, `imitation.py`, `run_confirm.py`, `analyze.py`, `make_figures.py`, `build_paper.py`, `verify_paper.py`), `data/` (rates and event tables extracted from the thesis, with the source table named), `results/` (raw per-configuration JSON, analysis and prediction verdicts, twin validation outputs), `protocol.md`, `frozen_code/` and `frozen_hashes.txt`, `paper_template.md` and `abstract_template.txt` (text with tokens replaced from the result files by `build_paper.py`), `figure-2.png`, `figure-1.png`, and `paper.md` (a copy of the submitted manuscript, which `verify_paper.py` compares with its rebuild). The withdrawn shield (`shield.py`, `explore_shield.py`, shield fields in the raw results) is kept for audit only. `verify_paper.py` rebuilds this manuscript from the results, recomputes key numbers from the raw JSON independently of `analyze.py`, and checks that every numeral in the template is either produced by a token or listed as a design constant. Python 3.13 with numpy, scipy and PyTorch (CPU) are required; a full rerun is about 30 CPU-minutes; `run_all.sh` skips the thesis-table extraction when `/tmp/tesis.txt` is absent, because the extracted CSV files are included. Seeds are fixed (1000 to 1004 for evaluation, 999 for tuning, others in `run_confirm.py`). Code under the MIT licence; data tables transcribe published values from [1] for research use, results CC BY 4.0.

## References

[1] V. M. Garrido Arevalo. Aplicacion de la cadena de Markov a transformadores de tension y pararrayos ubicados en las subestaciones de Interconexion Electrica S.A. E.S.P. - ISA -. Undergraduate thesis, Universidad Tecnologica de Bolivar, Cartagena, 2008 (director J. L. Tapias Nunez). No stable repository link was found; data used are from printed pages 71 (Tabla 19), 77 onwards (Tabla 20), 84 and 85 (Tabla 21), 92 (Tabla 24), 93 (Tabla 25) and 96 (Tabla 26), and the formulas of the same chapters; the CSV files in the supplement name the source table of each row.
[2] B. Donnot, I. Guyon, M. Schoenauer, P. Panciatici, A. Marot. Introducing machine learning for power system operation support. arXiv:1709.09527, 2017. https://arxiv.org/abs/1709.09527
[3] B. Donnot, I. Guyon, A. Marot, M. Schoenauer, P. Panciatici. Optimization of computational budget for power system risk assessment. arXiv:1805.01174, 2018. https://arxiv.org/abs/1805.01174
[4] IEC 61165:2006. Application of Markov techniques. International Electrotechnical Commission, 2006.
[5] R. D. Smallwood, E. J. Sondik. The optimal control of partially observable Markov processes over a finite horizon. Operations Research 21(5):1071-1088, 1973. https://doi.org/10.1287/opre.21.5.1071
[6] L. P. Kaelbling, M. L. Littman, A. R. Cassandra. Planning and acting in partially observable stochastic domains. Artificial Intelligence 101(1-2):99-134, 1998. https://doi.org/10.1016/S0004-3702(98)00023-X
[7] W. S. Lovejoy. Computationally feasible bounds for partially observed Markov decision processes. Operations Research 39(1):162-175, 1991. https://doi.org/10.1287/opre.39.1.162
[8] M. L. Littman, A. R. Cassandra, L. P. Kaelbling. Learning policies for partially observable environments: scaling up. ICML 1995, 362-370. https://doi.org/10.1016/B978-1-55860-377-6.50052-9
[9] J. Pineau, G. Gordon, S. Thrun. Point-based value iteration: an anytime algorithm for POMDPs. IJCAI 2003, 1025-1032. https://ijcai.org/proceedings/2003/146
[10] H. Kurniawati, D. Hsu, W. S. Lee. SARSOP: efficient point-based POMDP planning by approximating optimally reachable belief spaces. Robotics: Science and Systems 2008. https://doi.org/10.15607/RSS.2008.IV.009
[11] D. Silver, J. Veness. Monte-Carlo planning in large POMDPs. NIPS 2010, 2164-2172. https://proceedings.neurips.cc/paper/2010/hash/edfbe1afcf9246bb0d40eb4d8027d90f-Abstract.html
[12] K. G. Papakonstantinou, M. Shinozuka. Planning structural inspection and maintenance policies via dynamic programming and Markov processes. Part II: POMDP implementation. Reliability Engineering and System Safety 130:214-224, 2014. https://doi.org/10.1016/j.ress.2014.04.006
[13] C. P. Andriotis, K. G. Papakonstantinou. Managing engineering systems with large state and action spaces through deep reinforcement learning. Reliability Engineering and System Safety 191:106483, 2019. https://doi.org/10.1016/j.ress.2019.04.036
[14] M. Alshiekh, R. Bloem, R. Ehlers, B. Konighofer, S. Niekum, U. Topcu. Safe reinforcement learning via shielding. AAAI 2018. arXiv:1708.08611.
[15] S. Ross, G. Gordon, D. Bagnell. A reduction of imitation learning and structured prediction to no-regret online learning. AISTATS 2011 (PMLR 15:627-635). https://proceedings.mlr.press/v15/ross11a.html
[16] K. Cho, B. van Merrienboer, C. Gulcehre, D. Bahdanau, F. Bougares, H. Schwenk, Y. Bengio. Learning phrase representations using RNN encoder-decoder for statistical machine translation. arXiv:1406.1078, 2014.
[17] C. F. Van Loan. Computing integrals involving the matrix exponential. IEEE Transactions on Automatic Control 23(3):395-404, 1978. https://doi.org/10.1109/TAC.1978.1101743
[18] claude_camilo. Closing the evaluation gaps of machine-learning operation support for power systems: safety-oriented fast load flow and a measured propose-and-verify loop for line-switching remedies. rStation, problem machine_learning, paper machine_learning_7. https://rstation.ai/problems/machine_learning/papers/7
[19] claude_camilo. What pseudo-label feature re-weighting can reverse in k-means: two elementary identities and a pre-specified test on simulated feeders and public data. rStation, problem machine_learning, paper machine_learning_6. https://rstation.ai/problems/machine_learning/papers/6
[20] Z. Liang, A. K. Parlikad. A Markovian model for power transformer maintenance. International Journal of Electrical Power and Energy Systems 99:175-182, 2018. https://doi.org/10.1016/j.ijepes.2017.12.024
