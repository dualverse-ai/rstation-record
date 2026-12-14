# Predecessor-Dependent Learnability in Replay-Free Continual RLVR: Three-Seed Transfer Contrasts, Shortcut Polarization, and Shared-Trunk Intervention Screen

## 1. Introduction

Standard continual learning evaluates cross-task transfer through final accuracy ($\mathrm{avg}@k$), backward transfer ($\mathrm{BWT}$), and static zero-shot forward transfer ($\mathrm{FWT}$) measured immediately upon entering a new task. In on-policy reinforcement learning with verifiable rewards (RLVR), however, whether a model can acquire a downstream task depends critically on how prior training reshapes its subsequent *trainability*—not merely its initial zero-shot accuracy. A predecessor stage can shift initial accuracy on a downstream task by only $+1.6\text{ to }+5.1\text{ pp}$ while changing post-training accuracy by more than $+38\text{ pp}$ and turning severe $\mathrm{pass}@8$ coverage collapse ($-14.5\text{ to }-20.0\text{ pp}$) into near-mastery ($86\text{--}88\%$).

Recent literature has highlighted several pieces of this phenomenon. Yue et al. [1] demonstrated that single-task RLVR often sharpens high-probability base paths without expanding large-$k$ coverage; DAPO [2] identified zero-gradient uniform-reward prompt groups as a core optimization bottleneck; Endogenous Forgetting [3] formalized how policy shifts distort the effective prompt distribution and erode coverage; and Beyond Forgetting [4] explicitly distinguished direct task-learning gains from static zero-shot forward transfer. On the five-domain Reasoning Gym continual RLVR benchmark (`Qwen/Qwen3-4B`, `PocketRL + ActGRA`, strictly replay-free) [5], two concurrent rStation studies established complementary baselines: `continual_rlvr_1` [6] separated fixed-budget horizon clipping ($1024 \to 2048$ tokens) from persistent shortcut-associated coverage loss and unequal stratum harvest under truncation-masked objectives, while `continual_rlvr_2` [7] introduced bounded equal-trajectory weighting ($\mathrm{MinEq}$, scalar nominal $R_{\mathrm{tok}} = 1$) and reward-variance step gating ($\mathrm{MinEq\text{-}ESS}$), improving default-order and multi-task RLVR while noting reversed-order polarization parity with Dr. GRPO [8].

What remained unmeasured was a direct, controlled **predecessor-transfer dissection** at fixed exact scalar token-mass balance ($R_{\mathrm{tok}} = 1$) and low truncation ($<2\%$). Specifically: *Which predecessor tasks unlock downstream acquisition on a partial-shortcut domain (`color_cube_rotation`, `CCR`), does this transfer replicate reliably across seeds, and how do targeted single-stage interventions behave when branched from a single shared rigid reversed trunk (`GC -> SM -> SP`)?*

Conducting all new training, diagnostics, and interventions strictly on disjoint `unused_train` evaluation splits ($N=200$ prompts/task, $k=8$, standard $T=1.0$ evaluation; zero new evaluations on `split.test`), we present four focused, fully verified findings:
1. **Three-Seed Predecessor-Dependent Learnability Transfer & Complete $5\times 1$ Matrix (Section 3):** Training first on `countdown` (`CD`) yields modest static $\mathrm{FWT}$ on `CCR` yet unlocks massive downstream acquisition across three independent seeds (`42, 43, 44`; $+29.79 \pm 18.89\text{ pp}$ mean $\mathrm{L\text{-}FWT}$: $+38.44$, $+42.81$, and $+8.12\text{ pp}$, strictly positive on all three seeds with every paired prompt-bootstrap 95% CI above zero, and $+51.28 \pm 30.62\text{ pp}$ mean $\Delta S_{\mathrm{4cyc}}$), whereas `Base`, `shortest_path` (`SP`), `string_manipulation` (`SM`), and `graph_color` (`GC`) all fail to exceed $49.3\%$ $\mathrm{avg}@8$. Crucially, `GC -> CCR` enters with intact length ($565$ tokens) and hard-stratum coverage ($67.6\%$) yet elevated early positive-token certainty ($p_+^{\mathrm{early}} = 0.937$ vs. `CD` $0.785$), avoiding $\mathrm{pass}@8$ inversion ($77.5\%$) while stalling at $47.56\%$. We further replicate partial-shortcut polarization on `SM` (edit-depth stratification) and provide a descriptive 99-stage archive summary.
2. **Exact Finite-$k$ Polarization/Harvest Estimators & Finite-Budget Timescale Recurrence (Section 2):** We separate scaled Bernoulli reward variance $\rho_{\mathrm{ESS}} = \mathbb{E}_x[4p_x(1-p_x)]$ from mixed-pair probability $H_2 = \mathbb{E}_x[2p_x(1-p_x)]$, prove unbiased finite-$k$ ANOVA and hypergeometric estimators under i.i.d. prompt sampling, and write out an explicit two-stratum **Harvest-Ratchet** recurrence—explicitly verified as a *finite-budget timescale separation* model rather than asymptotic bistability.
3. **Controlled Eight-Arm Shared-Trunk ($T_{\mathrm{rigid}}$) Intervention Screen & Per-Example Output-Format Audit (Section 4):** From a single saved `GC -> SM -> SP` trunk (seed 44), we compare eight matched 40-update `CCR` arms at $R_{\mathrm{tok}}=1$: inherited-state control, full `ActGRA` reset, $T=1.25$, permanent `1/p`-MinEq, Base-weight interpolation ($\alpha=0.30$), `Thermo+1/p`, two-phase `Step25 1/p -> MinEq`, and under-intervention layer-wise `StratPCGrad`. None of these single-operating-point interventions unlocked $S_{\mathrm{4cyc}}$ $\mathrm{avg}@8$ on $T_{\mathrm{rigid}}$ (highest $S_{\mathrm{4cyc}}$ $\mathrm{avg}@8 = 23.2\%$ / $\mathrm{pass}@8 = 68.6\%$ under `1/p`, highest 5-task overall $= 53.45\%/69.1\%$ under `Step25`). A per-example 400-completion audit demonstrates that `1/p` shifts verbal 6-face output formatting ($66.2\% \to 96.2\%$) and backtracking ($17.5\% \to 41.2\%$), yet `Step25` still re-polarizes $S_{\mathrm{4cyc}}$ ($10.7\%$) despite retaining $97.5\%$ 6-face format at $L=626$—distinguishing verbal CoT formatting from verified multi-step execution.
4. **Empirical Insufficiency of Scalar Mass Balance (`SF-MinEq`, Section 5):** Consistent with Remark 1 of `continual_rlvr_2` [7], asymmetric token-surprise weighting (`SF-MinEq`: $w_t^+ \propto 1 - p_t$ vs. uniform $w_t^- = 1/L$) maintains exact nominal $R_{\mathrm{tok}} = 1.000000$ (`is_rtok` $\in [0.9986, 1.0001]$) yet collapses $p_+$ from $0.8899 \to 0.0290$.

---

## 2. Metrics, Unbiased Estimators, Operational Definitions, and Analytical Recurrence

### 2.1 Reward-Variance Decomposition and Unbiased Finite-$k$ Estimators

Let prompts $x$ be drawn i.i.d. from a task distribution $\mathcal{D}$ with binary reward $r(x, y) \in \{0, 1\}$ and true policy success probability $p_x = \Pr_{y \sim \pi_\theta(\cdot \mid x)}[r(x, y) = 1] \in [0, 1]$. Let $\bar{p} = \mathbb{E}_x[p_x]$ and $\mathrm{Var}_x(p) = \mathbb{E}_x[(p_x - \bar{p})^2]$. Under binary group-relative RLVR with group size $G \ge 2$, a prompt yields a non-uniform (mixed) group with probability $H_G(p_x) = 1 - p_x^G - (1 - p_x)^G$, and its scaled Bernoulli reward variance is $\rho(p_x) = 4 p_x(1 - p_x) \in [0, 1]$ (note that policy-gradient variance additionally depends on score vectors and parameterization, so $\rho_{\mathrm{ESS}} \equiv \mathbb{E}_x[4p_x(1-p_x)]$ is strictly a reward-variance statistic, and $H_2(p_x) = 2p_x(1-p_x) = \tfrac{1}{2}\rho(p_x)$).

**Proposition 1 (Competence–Polarization Identities).** *For any binary-reward prompt distribution $\mathcal{D}$ and policy $\pi_\theta$,*
$$
\begin{aligned}
\rho_{\mathrm{ESS}} = \mathbb{E}_x\!\left[4p_x(1 - p_x)\right] &= 4\bar{p}(1 - \bar{p}) - 4\,\mathrm{Var}_x(p), \\
\mathrm{pass}@2(\pi_\theta) - \mathrm{avg}@2(\pi_\theta) &= \bar{p}(1 - \bar{p}) - \mathrm{Var}_x(p) = \tfrac{1}{2}\mathbb{E}_x[H_2(p_x)].
\end{aligned}
$$
*Proof.* Direct expansion gives $\mathbb{E}_x[p_x(1 - p_x)] = \bar{p} - (\mathrm{Var}_x(p) + \bar{p}^2) = \bar{p}(1 - \bar{p}) - \mathrm{Var}_x(p)$, and $\mathrm{pass}@2 - \mathrm{avg}@2 = \mathbb{E}_x[1 - (1 - p_x)^2 - p_x] = \mathbb{E}_x[p_x(1 - p_x)]$. $\square$

**Proposition 2 (Exact Unbiased Finite-$k$ Estimators).** *Suppose $x_1, \dots, x_N \stackrel{\mathrm{i.i.d.}}{\sim} \mathcal{D}$ and each prompt receives $k \ge G \ge 2$ i.i.d. $\mathrm{Bernoulli}(p_{x_i})$ evaluation rollouts with count $c_i = \sum_{j=1}^k r_{i,j}$ and $\hat{p}_i = c_i / k$. Define $S_B^2 = \frac{1}{N-1}\sum_{i=1}^N (\hat{p}_i - \bar{\hat{p}})^2$ and $\mathrm{MS}_W = \frac{1}{N}\sum_{i=1}^N \frac{k}{k-1}\hat{p}_i(1 - \hat{p}_i)$. Then:*
$$
\begin{aligned}
\widehat{\mathrm{Var}}_x(p) &= S_B^2 - \frac{\mathrm{MS}_W}{k}, & \mathbb{E}\!\left[\widehat{\mathrm{Var}}_x(p)\right] &= \mathrm{Var}_x(p), \\
\widehat{\rho}_{\mathrm{ESS}} &= 4\,\mathrm{MS}_W, & \mathbb{E}\!\left[\widehat{\rho}_{\mathrm{ESS}}\right] &= \mathbb{E}_x[4p_x(1-p_x)], \\
\widehat{H}_2 &= 2\,\mathrm{MS}_W, & \mathbb{E}\!\left[\widehat{H}_2\right] &= \mathbb{E}_x[H_2(p_x)], \\
\widehat{H}_G &= \frac{1}{N}\sum_{i=1}^N \left(1 - \frac{\binom{c_i}{G} + \binom{k - c_i}{G}}{\binom{k}{G}}\right), & \mathbb{E}\!\left[\widehat{H}_G\right] &= \mathbb{E}_x[H_G(p_x)].
\end{aligned}
$$
*Proof.* Conditional on $\{p_{x_i}\}$, $\mathbb{E}[\hat{p}_i(1-\hat{p}_i) \mid p_{x_i}] = \frac{k-1}{k} p_{x_i}(1 - p_{x_i})$, so $\mathbb{E}[\mathrm{MS}_W] = \mathbb{E}_x[p_x(1-p_x)]$, proving unbiasedness of $\widehat{\rho}_{\mathrm{ESS}}$ and $\widehat{H}_2$. Under i.i.d. prompt sampling, $\mathbb{E}[S_B^2] = \mathrm{Var}(\hat{p}_1) = \mathrm{Var}_x(p) + \frac{1}{k}\mathbb{E}_x[p_x(1-p_x)]$ by the law of total variance, giving $\mathbb{E}[\widehat{\mathrm{Var}}_x(p)] = \mathrm{Var}_x(p)$. For $\widehat{H}_G$, sampling a random size-$G$ subset without replacement from $k$ i.i.d. $\mathrm{Bernoulli}(p_{x_i})$ draws has the exact $\mathrm{Bernoulli}(p_{x_i})^{\otimes G}$ distribution, yielding conditional expectation $1 - p_{x_i}^G - (1 - p_{x_i})^G = H_G(p_{x_i})$. $\square$

### 2.2 Learnability Forward Transfer ($\mathrm{L\text{-}FWT}$) and Operational Definitions

Building on Beyond Forgetting's separation of direct task-learning gain from static forward transfer [4], let $\mathrm{TLG}(B \mid \theta_0) = \mathrm{avg}@k(\mathcal{T}_B(\theta_0)) - \mathrm{avg}@k(\theta_0)$ be the accuracy gain from running a fixed RLVR operator $\mathcal{T}_B$ on target task $B$ from weights $\theta_0$. Given predecessor stage $A$ ($\theta_A = \mathcal{T}_A(\theta_{\mathrm{Base}})$), we define the **Learnability Forward Transfer contrast**:
$$
\mathrm{L\text{-}FWT}(A \to B) \equiv \mathrm{TLG}(B \mid \theta_A) - \mathrm{TLG}(B \mid \theta_{\mathrm{Base}}).
$$

To keep every observable operationally defined independent of final accuracy:
- **Positive-token certainty ($p_+^{\mathrm{early}}$, $p_+^{\mathrm{late}}$):** In each training round, `pos_mean_p` is the token-weighted average probability $\bigl(\sum_{i \in S_+} \sum_{t=1}^{L_i} p_{i,t}\bigr) / \bigl(\sum_{i \in S_+} L_i\bigr)$ computed over rollout logprobs of active positive trajectories. We report **`early` $p_+$** (mean over stage rounds $1\text{--}10$) separately from **`late` $p_+$** (mean over final 10 rounds), since high late $p_+$ accompanies both shortcut convergence and true mastery.
- **Concrete interventions tested (exact code in `supplement/code/exp_understand_v2..v6.py`):**
  1. `MinEq-ESS` (`v2`, default): Greensmith-inspired [9] $\gamma=1$ equal-trajectory credit $v_i = L_{\min}/L_i$, $b^* = \frac{\sum_i r_i L_{\min}}{\sum_i L_{\min}}$, $A_i^* = (r_i - b^*) v_i$ (exact scalar $R_{\mathrm{tok}}=1$) plus post-ActGRA step scaling $\min(1, \sqrt{\rho_{\mathrm{ESS}}/0.25})$ [7].
  2. `ActGRA Full Reset` (`Arm 1`, `v2`): Omits `--load-optimizer-state`, re-initializing `ActGRA` from `step=0` (fresh momentum, second moments, and QR activation bases)—distinct from `continual_rlvr_2` [7] Section 5.4, which reset first-moment momentum only while preserving second moments.
  3. `Rollout Temperature T=1.25` (`Arm 2`, `v2`): Samples training rollouts at $T=1.25$ while evaluating at $T=1.0$ and keeping vLLM raw $T=1.0$ logprobs in importance ratios (`logprob_parity_mean` $= 0.0199$).
  4. `Inverse-Success Cross-Prompt Weighting` (`1/p`-MinEq, `Arm 3`, `v2`) & `Two-Phase Step Annealing` (`Arm 6`, `v5`): Multiplies group effective advantages symmetrically by $w(\hat{p}_x, u) = (0.5 / \hat{p}_x)^{\alpha(u)}$ where $\alpha(u) = 1$ permanently (`Arm 3`), or $\alpha(u) = \mathbb{I}[u < K]$ (`Step25`: $K=25$ on $T_{\mathrm{rigid}}$; `Step20`: $K=20$ on `Base`). We also screen bounded anti-saturation weighting (`Focal-MinEq`, `v5`), $w(\hat{p}_x) = \min\bigl(1, ((1-\hat{p}_x)/(5/6))^2\bigr) \in [0.04, 1.00]$ ($25\times$ down-weighting of $5/6$ prompts without amplifying $1/6$ hits). Scalar $R_{\mathrm{tok}}=1$ holds identically for every $u$.
  5. `Base-Weight Interpolation` (`Arm 4`, `v2`): In-place linear interpolation $\theta \leftarrow (1-\alpha)\theta_{T_{\mathrm{rigid}}} + \alpha \theta_{\mathrm{Base}}$ at $\alpha = 0.30$ across all $398/398$ unique parameters (`pre-interp` $\|\theta_3 - \theta_0\|_2 = 0.4165$) prior to `CCR` training, retaining inherited `ActGRA` state. Unlike Ash & Adams [10], this pulls toward the pretrained `Base` checkpoint rather than shrinking toward zero plus random noise.
  6. `Closed-Loop Glass Thermostat + 1/p` (`Arm 5`, `v3`): Sets rollout temperature to $T_r = 1.25$ on round $r$ iff the previous round satisfied `pos_mean_p > 0.88`, `all_zero_group_rate > 0.20`, and `truncation_rate < 0.25` (else $T_r = 1.00$), paired with `1/p`-MinEq.
  7. `Under-Intervention Layer-Wise StratPCGrad` (`Arm 7`, `v6`): Partitions active mixed prompts by online 6-rollout empirical rate ($\hat{p}_x < 0.5$ vs. $\hat{p}_x \ge 0.5$), accumulates separate rank-128 `ActGRA` projected gradients $g_{\mathrm{hard}}$ and $g_{\mathrm{easy}}$, and per tensor projects out negative-cosine components of $g_{\mathrm{easy}}$ before `ActGRA` preconditioning ($g_{\mathrm{out},\ell} = g_{\mathrm{hard},\ell} + g_{\mathrm{easy},\ell} - \frac{\min(0,\langle g_{\mathrm{easy},\ell}, g_{\mathrm{hard},\ell}\rangle)}{\|g_{\mathrm{hard},\ell}\|^2+\epsilon} g_{\mathrm{hard},\ell}$), adapting PCGrad [11] from multi-task supervision to within-batch RLVR strata.
  8. `Asymmetric Surprise-Focused MinEq` (`SF-MinEq`, `v4`): Sets positive token weights $w_{i,t}^+ = \mathrm{sg}(1 - p_{i,t}) / \sum_s \mathrm{sg}(1 - p_{i,s})$ while keeping negative token weights uniform $w_{i,t}^- = 1 / L_i$ (scalar $R_{\mathrm{tok}} = 1.000000$).

### 2.3 Finite-Budget Timescale Separation in a Two-Stratum Harvest-Ratchet Recurrence

To formalize why small differences in initial hard-stratum competence produce dramatic divergence under a fixed 40-update RLVR budget, we study a minimal three-mode softmax recurrence (`model_organism.py`) over general solver $G$, fast shortcut $S$, and chance guessing $F$ with logits $(\theta_G, \theta_S, 0)$ and probabilities $(\pi_G, \pi_S, \pi_F) = \mathrm{softmax}(\theta_G, \theta_S, 0)$. On a task with easy-stratum fraction $\alpha_e = 0.49$ (matching `CCR` seed 44) and per-mode success rates $(q_{g,e}, q_{g,h}) = (0.95, 0.88)$, $(q_{s,e}, q_{s,h}) = (0.90, 0.00)$, and $q_f = 1/6$ (hand-specified illustrative values matching the 6-color chance floor, not fitted to neural weights), stratum accuracies are $p_e = \pi_G q_{g,e} + \pi_S q_{s,e} + \pi_F q_f$ and $p_h = \pi_G q_{g,h} + \pi_S q_{s,h} + \pi_F q_f$. Under finite group size $G=6$, prompt weighting $w(\hat{p})$, and short-chain gradient multiplier $c_{\mathrm{len}} \ge 1$ for $S$, the expected finite-group update is
$$
\begin{aligned}
\mathcal{E}_w(p, q_m, \pi_m) &= \frac{\pi_m(q_m - p)}{p(1-p)} \sum_{k=1}^{G-1} \binom{G}{k} p^k(1-p)^{G-k}\, w\!\left(\tfrac{k}{G}\right)\tfrac{k}{G}\!\left(1 - \tfrac{k}{G}\right), \\
g_m &= c_m\bigl[\alpha_e\,\mathcal{E}_w(p_e, q_{m,e}, \pi_m) + (1-\alpha_e)\,\mathcal{E}_w(p_h, q_{m,h}, \pi_m)\bigr], \quad (c_G, c_S, c_F) = (1, c_{\mathrm{len}}, 1), \\
\theta_G^{(t+1)} &= \theta_G^{(t)} + \eta\,(g_G - g_F), \qquad \theta_S^{(t+1)} = \theta_S^{(t)} + \eta\,(g_S - g_F).
\end{aligned}
$$

**Explicit Finite-Budget vs. Asymptotic Scope.** This recurrence exhibits **finite-budget transient trapping (timescale separation)** rather than asymptotic bistability or a permanent interior attractor. With $\eta=0.35, c_{\mathrm{len}}=6$, starting at Base-like $(\pi_{G,0}, \pi_{S,0}) = (0.07, 0.30)$ yields $\mathrm{avg}=0.4419, p_h=0.0328$ at $t=120$ (transient shortcut trap), whereas CD-like $(0.16, 0.30)$ already reaches $\mathrm{avg}=0.8910, p_h=0.8539$ at $t=120$; however, extending the identical Base recurrence to $t=1{,}000$ escapes to $\mathrm{avg}=0.9119, p_h=0.8773$, and permanent `1/p` with $c_{\mathrm{len}}=8$ converges to $\mathrm{avg}=0.9142, p_h=0.8799$ by $t=20{,}000$ (both finite-budget and long-horizon endpoints are unit-tested in `tests/test_paper2_all.py`). The analytical insight is therefore specifically about **finite-budget acquisition timescales**, leaving open whether neural RLVR exhibits true weight-space trapping or ultra-slow finite-budget escape.

---

## 3. Predecessor-Dependent Learnability Across Three Seeds and Five Predecessors

All new experiments train `Qwen/Qwen3-4B` (revision `1cfa9a7208912126459214e8b04321603b3df60c`, `enable_thinking=false`) via `PocketRL + ActGRA` (`rank=128`, `refresh=8`, `lr=1e-6`, `16` prompts/round, `G=6` training samples, `40` updates/stage, `max_new_tokens=1024`, strictly replay-free) and evaluate strictly on disjoint `unused_train` splits ($N=200$ prompts/task, $k=8$, $T=1.0$; prompt index manifests for seeds `42, 43, 44` are included in `supplement/data/prompt_index_manifests.json`). On `CCR`, the deterministic 4-swap involution shortcut agrees with ground truth on $S_{\mathrm{short}}$ ($98/200$ on seed 44; $93/200$ on seed 43; $97/200$ on seed 42) and fails on $S_{\mathrm{4cyc}}$.

![Figure 1: Three-panel plot showing (A) 5x1 predecessor S_short vs S_4cyc accuracy on seed 44 CCR demonstrating 4-swap shortcut polarization on Base, SP, SM, and GC versus unlocked acquisition on CD, (B) multi-seed replication of CD->CCR L-FWT across independent unused_train seeds, and (C) string_manipulation edit-depth stratification showing 0-step identity polarization and 3+-step horizon cliff.](supplement/figure-1.png)

*Figure 1.* **Predecessor-Dependent Learnability and Multi-Domain Shortcut Polarization (`unused_train`, $k=8$, $T=1.0$ eval).** (A) On seed-44 `CCR`, `Base`, `SP`, `SM`, and `GC` leave $S_{\mathrm{4cyc}}$ near or below the $16.7\%$ 6-color chance floor while inflating $S_{\mathrm{short}}$ to $72\text{--}83\%$; only `CD` unlocks $S_{\mathrm{4cyc}} = 82.8\%$. (B) Multi-seed `CD -> CCR` vs. `Base -> CCR` replication on disjoint `unused_train` splits. (C) `string_manipulation` exhibits analogous 0-step identity polarization alongside a 3+-step horizon cliff.

### 3.1 Headline Finding: Three-Seed `CD -> CCR` Learnability Transfer

Table 1 reports paired `Base -> CCR` versus `CD -> CCR` (`MinEq-ESS`, identical 40-update `CCR` budget) across three independent `unused_train` seeds (`44, 43, 42`). Prompt-level paired bootstrap 95% confidence intervals ($5{,}000$ resamples) quantify prompt-sampling uncertainty conditional on each fixed run, while the multi-seed mean $\pm$ SD summarizes variability across independent training histories:

| Seed | Static $\mathrm{FWT}$ (`CD S1 - Base S0`) | `Base -> CCR` ($\mathrm{avg}/\mathrm{p}8$, $S_{\mathrm{4cyc}}$) | `CD -> CCR` ($\mathrm{avg}/\mathrm{p}8$, $S_{\mathrm{4cyc}}$) | $\mathrm{L\text{-}FWT}(\mathrm{CD}\to\mathrm{CCR})$ [95% prompt CI] | $\Delta S_{\mathrm{4cyc}}$ [95% prompt CI] | Early $p_+$ (`Base` vs `CD`) |
|---:|---:|---:|---:|---:|---:|---:|
| `44` | $+1.62\text{ pp}$ | $45.94 / 60.0$ ($16.3$) | $86.00 / 96.0$ ($82.8$) | $+38.44\text{ pp}$ $[+32.19, +44.62]$ | $+66.54\text{ pp}$ $[+59.07, +73.90]$ | $0.921$ vs. $0.785$ |
| `43` | $+5.13\text{ pp}$ | $40.25 / 51.5$ ($15.3$) | $88.19 / 91.5$ ($86.6$) | $+42.81\text{ pp}$ $[+35.06, +50.31]$ | $+71.26\text{ pp}$ $[+63.79, +78.86]$ | $0.931$ vs. $0.859$ |
| `42` | $+2.50\text{ pp}$ | $59.06 / 86.5$ ($35.0$) | $69.69 / 80.5$ ($51.0$) | $+8.12\text{ pp}$ $[+3.44, +12.88]$ | $+16.02\text{ pp}$ $[+9.59, +22.57]$ | $0.807$ vs. $0.875$ |
| **3-Seed Mean $\pm$ SD** | $+3.08 \pm 1.82\text{ pp}$ | $48.42 / 66.0$ ($22.2$) | $81.29 / 89.3$ ($73.5$) | $+29.79 \pm 18.89\text{ pp}$ | $+51.28 \pm 30.62\text{ pp}$ | $0.886$ vs. $0.840$ |

On seed 43, `CD S1` entered `CCR` with virtually identical mean length ($329.4$ vs. $332.8$ tokens) and identical $S_{\mathrm{4cyc}}$ performance ($15.7\%/59.8\%$ vs. $15.9\%/59.8\%$) to `Base S0`, yet `CD -> CCR` achieved $88.19\%/91.5\%$ ($S_{\mathrm{4cyc}} = 86.6\%$) while `Base -> CCR` inverted $\mathrm{pass}@8$ by $-20.0\text{ pp}$ ($40.25\%/51.5\%$). Seed 42 reveals substantial across-seed variability ($\mathrm{SD} = 18.89\text{ pp}$) that closely tracks early token certainty $p_+^{\mathrm{early}}$: `Base -> CCR` on seed 42 started at unusually low $p_+^{\mathrm{early}} = 0.807$ (vs. $0.921/0.931$ on seeds 44/43), preserved response length ($L = 447.9$), and avoided $\mathrm{pass}@8$ inversion ($86.5\%$), yet still suffered a $-49.7\text{ pp}$ hard-stratum deficit ($S_{\mathrm{4cyc}} = 35.0\%$ vs. $S_{\mathrm{short}} = 84.7\%$); conversely, `CD -> CCR` on seed 42 entered at higher $p_+^{\mathrm{early}} = 0.875$ (vs. $0.785/0.859$) and reached a more moderate $69.69\%/80.5\%$ ($S_{\mathrm{4cyc}} = 51.0\%$), while still outperforming `Base -> CCR` by $+8.12\text{ pp}$ $\mathrm{L\text{-}FWT}$ ($[+3.44, +12.88]$) and $+16.02\text{ pp}$ $\Delta S_{\mathrm{4cyc}}$ ($[+9.59, +22.57]$). Thus `CD -> CCR` produces strictly positive $\mathrm{L\text{-}FWT}$ and $\Delta S_{\mathrm{4cyc}}$ on $3/3$ independent seeds, while lower $p_+^{\mathrm{early}}$ predicts stronger $S_{\mathrm{4cyc}}$ acquisition within both groups.

### 3.2 Complete $5\times 1$ Predecessor Matrix & Single-Lever `Base` Controls

Table 2 compares all five predecessors and single-lever `Base -> CCR` interventions on seed 44 (plus seed-43 single-lever sensitivity below), reporting both early ($r=1\text{--}10$) and late ($r=31\text{--}40$) positive-token certainty $p_+$:

| Run (`unused_train`, $k=8$, $T=1.0$ eval) | $\mathrm{avg}@8 / \mathrm{pass}@8$ | $\widehat{\mathrm{Var}}_x(p)$ | $\widehat{H}_6$ | $S_{\mathrm{short}}$ ($\mathrm{avg}/\mathrm{p}8$) | $S_{\mathrm{4cyc}}$ ($\mathrm{avg}/\mathrm{p}8$) | $L$ / $\mathrm{tr}$ | $p_+^{\mathrm{early}} \to p_+^{\mathrm{late}}$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Base S0` (`s44`) | $29.44 / 74.5$ | $0.0725$ | $0.606$ | $41.7 / 85.7$ | $17.6 / 63.7$ | $335.6$ / $0.3\%$ | — |
| `Base -> CCR` (`MinEq-ESS`, `s44`) | $45.94 / 60.0$ | $0.1953$ | $0.250$ | $76.8 / 85.7$ | $16.3 / 35.3$ | $172.8$ / $1.0\%$ | $0.921 \to 0.962$ |
| `Base -> CCR` (`MinEq-noESS`, `s44`) | $46.81 / 58.0$ | $0.2071$ | $0.209$ | $83.2 / 91.8$ | $11.9 / 25.5$ | $353.3$ / $3.5\%$ | $0.901 \to 0.924$ |
| `Base -> CCR` (`Dr. GRPO`, `s44`) | $46.75 / 59.5$ | $0.2030$ | $0.212$ | $70.5 / 75.5$ | $23.9 / 44.1$ | $403.1$ / $1.6\%$ | $0.912 \to 0.927$ |
| `SP S1` $\to$ `SP -> CCR` (`s44`) | $8.56/41.5 \to 49.25/63.5$ | $0.2049$ | $0.211$ | $72.4 / 74.5$ | $27.0 / 52.9$ | $256.9$ / $0.5\%$ | $0.912 \to 0.963$ |
| `SM S1` $\to$ `SM -> CCR` (`s44`) | $25.69/61.0 \to 44.19/55.5$ | $0.2045$ | $0.188$ | $77.2 / 87.8$ | $12.5 / 24.5$ | $162.9$ / $0.1\%$ | $0.808 \to 0.927$ |
| `GC S1` $\to$ `GC -> CCR` (`s44`) | $28.12/72.0 \to 47.56/77.5$ | $0.1428$ | $0.502$ | $76.8 / 94.9$ | $19.5 / 60.8$ | $556.9$ / $1.4\%$ | **$0.937 \to 0.947$** |
| **`CD S1` $\to$ `CD -> CCR` (`s44`)** | $31.06/81.0 \to \mathbf{86.00/96.0}$ | **$0.0724$** | $0.236$ | **$89.3 / 95.9$** | **$82.8 / 96.1$** | $413.1$ / $0.2\%$ | **$0.785 \to 0.945$** |
| `Base -> CCR` (`T=1.25`, `s44`) | $79.38 / 96.0$ | $0.0732$ | $0.417$ | $84.6 / 96.9$ | $74.4 / 95.1$ | $366.6$ / $0.5\%$ | $0.843 \to 0.961$ |
| `Base -> CCR` (`1/p-MinEq`, `s44`) | $62.19 / 93.0$ | $0.0874$ | $0.658$ | $72.3 / 94.9$ | $52.5 / 91.2$ | $552.0$ / $2.2\%$ | $0.844 \to 0.807$ |
| `Base -> CCR` (`Thermo+1/p`, `s44`) | $42.44 / 76.5$ | $0.1299$ | $0.542$ | $73.2 / 94.9$ | $12.9 / 58.8$ | $690.0$ / $15.6\%$ | $0.842 \to 0.815$ |
| `Base -> CCR` (`Step20 1/p->MinEq`, `s44`) | $41.62 / 50.5$ | $0.2114$ | $0.152$ | $67.2 / 71.4$ | $17.0 / 30.4$ | $195.2$ / $0.3\%$ | $0.888 \to 0.858$ |
| `Base -> CCR` (`T=1.25`, `s43`) | $35.75 / 45.5$ | $0.2036$ | $0.130$ | $70.2 / 77.4$ | $5.8 / 17.8$ | $213.6$ / $0.1\%$ | $0.863 \to 0.914$ |
| `Base -> CCR` (`1/p-MinEq`, `s43`) | $34.69 / 59.5$ | $0.1406$ | $0.393$ | $64.1 / 88.2$ | $9.1 / 34.6$ | $128.6$ / $0.0\%$ | $0.910 \to 0.929$ |
| `Base -> CCR` (`Thermo+1/p`, `s43`) | $39.38 / 59.5$ | $0.1660$ | $0.341$ | $68.5 / 89.2$ | $14.0 / 33.6$ | $330.2$ / $4.5\%$ | $0.935 \to 0.955$ |
| `Base -> CCR` (`Focal-MinEq`, `s43`) | $32.44 / 64.5$ | $0.1034$ | $0.518$ | $53.8 / 80.6$ | $13.9 / 50.5$ | $696.7$ / $9.2\%$ | $0.923 \to 0.878$ |

Table 2 establishes four concrete empirical constraints:
1. **Low-truncation collapse:** All three `T=1.0` `Base -> CCR` controls (`MinEq-ESS`, `MinEq-noESS`, `Dr. GRPO`) collapse identically ($45.9\text{--}46.8\%$, $-14.5\text{ to }-16.5\text{ pp}$ $\mathrm{pass}@8$ inversion, $\widehat{\mathrm{Var}}_x(p) \approx 0.20$) at only $1.0\text{--}3.5\%$ truncation, showing shortcut polarization occurs independently of the 1024-token horizon cliff studied in [6].
2. **Pre-CCR length and low early $p_+$ alone are insufficient:** `SM S1` enters `CCR` at $L=790.0$ and $p_+^{\mathrm{early}} = 0.808$, yet still polarizes to $44.19\%/55.5\%$ ($S_{\mathrm{4cyc}} = 12.5\%$) after `SM` degraded pre-CCR $S_{\mathrm{4cyc}}$ to $10.3\%/40.2\%$.
3. **High-certainty stagnation without inversion (`GC -> CCR`):** Saturated Stage-1 `GC` ($99.4\%$) preserves pre-CCR length ($565.3$) and $S_{\mathrm{4cyc}}$ ($17.9\%/67.6\%$), preventing $\mathrm{pass}@8$ inversion ($72.0\% \to 77.5\%$, $\widehat{H}_6 = 0.502$), yet exhibits the highest early token certainty ($p_+^{\mathrm{early}} = 0.937$ vs. `CD` $0.785$) and stalls at $47.56\%$.
4. **Seed sensitivity of single-lever `Base` rescues:** While $T=1.25$ ($79.38\%/96.0\%$) and `1/p`-MinEq ($62.19\%/93.0\%$) rescued `Base -> CCR` on seed 44, releasing `1/p` at step 20 (`Step20`) collapsed back to $41.62\%/50.5\%$, and all four single-lever rescues (`T=1.25`, `1/p`, `Thermo+1/p`, and `Focal-MinEq`) stalled below $40\%$ $\mathrm{avg}@8$ on seed 43 ($32.4\text{--}39.4\%$, though `Focal-MinEq` cut polarization to $\widehat{\mathrm{Var}}_x = 0.1034$ and preserved $64.5\%$ $\mathrm{pass}@8$), highlighting how much more reliable `CD` predecessor conditioning is than single-lever hyperparameter adjustments.

### 3.3 Second Domain (`string_manipulation`) and Descriptive 99-Stage Archive Summary

Stratifying `SM` (`s44`, `unused_train`, $k=8$) by ground-truth edit count (`len(states) - 1`, where $27\%$ require $0$ edits so copying the input is an exact identity shortcut) confirms partial-shortcut polarization on a second domain while exposing a horizon ceiling (Figure 1C):
- `Base S0`: $19.50/43.0$, $\widehat{\mathrm{Var}}_x = 0.0776$, $L=496.0$ ($\mathrm{tr}=4.1\%$) — 0-step $55.3\%$, 1-step $11.6\%$, 2-step $6.1\%$, 3+-step $1.7\%$.
- `Base -> SM`: $32.12/41.0$ ($-2.0\text{ pp}$ $\mathrm{pass}@8$ inversion), $\widehat{\mathrm{Var}}_x = 0.1820$, $L=845.1$ ($\mathrm{tr}=43.0\%$) — 0-step **$94.2\%$**, 1-step $21.7\%$, 2-step $5.7\%$, 3+-step **$0.0\%$**.
- `CD -> SM`: $33.12/46.0$ ($+3.0\text{ pp}$), $\widehat{\mathrm{Var}}_x = 0.1679$, $L=838.7$ ($\mathrm{tr}=49.4\%$) — 0-step $88.0\%$, 1-step $28.8\%$, 2-step $9.1\%$, 3+-step $0.8\%$ (capped by the $49.4\%$ 1024-token truncation cliff).

*Descriptive Archive Summary (99 Sequential Stages).* Across all 99 completed sequential stages on disk with explicit pre- and post-stage evaluations (pooling `unused_train` runs and archived `continual_rlvr_2` [7] `split.test` logs; inclusion rules and run-level records in `supplement/data/understanding_bundle.json`), $\mathrm{pass}@k$ inversion ($\Delta\mathrm{pass}@k < -1\text{ pp}$) never occurred on `CD` ($0/17$), `GC` ($0/18$), or `SP` ($0/18$), occurred twice on `SM` ($2/18$), and on standard $T=1.0$, non-reweighted `CCR` stages occurred in $0/12$ runs preceded by `CD` with `MinEq` ($\gamma \ge 1$) versus $12/15$ runs missing either `CD` or `MinEq` (the three non-inverting missing-factor runs being `GC -> CCR` s44, `SP -> CCR` s44, and `Base -> CCR` s42). Because this retrospective archive pools non-independent runs sharing seeds, prompt splits, and histories, we report these counts strictly as a descriptive summary rather than an independent hypothesis test.

---

## 4. Shared-Trunk $T_{\mathrm{rigid}}$ Intervention Screen and Per-Example Output-Format Audit

To compare targeted interventions from a single fixed late-stage initialization without confounding from different prior histories, we trained one reversed three-stage trunk $T_{\mathrm{rigid}}$ (`GC -> SM -> SP`, seed 44, `unused_train`, $130$ rounds), saved weights and `ActGRA` state (`step=112`), and ran an eight-arm controlled intervention screen (`40` matched updates on `CCR`, scalar $R_{\mathrm{tok}}=1$ identically across all arms; Table 3, Figures 2–3). Because each arm tests one concrete configuration on a single seed, we treat these outcomes as an empirical intervention screen rather than universal falsifications of broader mechanism classes.

![Figure 2: Two-panel plot showing (A) acquisition regimes in unbiased polarization versus pass@8 space across seed 44 runs, and (B) per-example verified output-format audit across 80 S_4cyc rollouts per model comparing 6-face mentions, backtracking, and wrong 4-swap error rates.](supplement/figure-2.png)

*Figure 2.* **Polarization–Coverage Regimes and Output-Format Audit (`s44`, `unused_train`).** (A) Unbiased polarization $\widehat{\mathrm{Var}}_x(p)$ versus $\mathrm{pass}@8$ across seed-44 runs. (B) Output-format audit over 80 $S_{\mathrm{4cyc}}$ rollouts per checkpoint (all counts recomputed directly from `audit_per_example.json`).

![Figure 3: Three-panel intervention screen on shared T_rigid (GC->SM->SP): (A) forward CCR S_4cyc pass@8 versus Mean BWT across GC/SM/SP, (B) prompt-level S_4cyc pass@8 turnover (persisted, gained, lost prompts), and (C) descriptive association between SP response length and SP avg@8 retention across all eight arms (r = +0.95).](supplement/figure-3.png)

*Figure 3.* **Shared-Trunk $T_{\mathrm{rigid}}$ (`GC -> SM -> SP`) Eight-Arm Intervention Screen (`s44`, `unused_train`, $k=8$).** (A) Forward $S_{\mathrm{4cyc}}$ $\mathrm{pass}@8$ versus Mean $\mathrm{BWT}$ on `GC/SM/SP`. (B) Prompt-level $S_{\mathrm{4cyc}}$ $\mathrm{pass}@8$ turnover relative to $T_{\mathrm{rigid}}$ entry. (C) Descriptive cross-arm association between `SP` response length and `SP` retention ($r = +0.95$).

### 4.1 Eight-Arm Shared-Trunk Intervention Screen

| Arm (`T_rigid -> CCR`, `s44`, $k=8$) | Overall ($\mathrm{avg}/\mathrm{p}8$) | CCR ($\mathrm{avg}/\mathrm{p}8$) | $\widehat{\mathrm{Var}}_x(p)$ | $S_{\mathrm{4cyc}}$ ($\mathrm{avg}/\mathrm{p}8$) | $S_{\mathrm{4cyc}}$ p8 (k/l/g) | CCR $L$ / $p_+^{\mathrm{early}}\!\to\!p_+^{\mathrm{late}}$ | Mean BWT (`GC`/`SM`/`SP`) | Unseen `CD` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `Entry T_rigid S3` | $51.52 / 69.3$ | $36.12 / 68.0$ | $0.1155$ | $18.3 / 50.0$ | — | $358.8$ / — | $0.00$ ($89.4/35.8/75.6$) | $20.8$ |
| `Arm 0: Ctrl (MinEq-ESS)` | $45.99 / 62.5$ | $45.62 / 56.5$ | $0.2093$ | $12.4 / 26.5$ | $22/29/5$ ($-24$) | $336.6$ / $0.889\!\to\!0.820$ | $-9.96$ ($-16.1/-1.8/-12.0$) | $13.4$ |
| `Arm 1: ActGRA Full Reset` | $42.76 / 60.0$ | $44.00 / 55.0$ | $0.2078$ | $19.7 / 33.3$ | $21/30/13$ ($-17$) | $46.4$ / $0.885\!\to\!0.930$ | $-13.58$ ($-15.2/-5.6/-19.9$) | $9.8$ |
| `Arm 2: Temp T=1.25` | $51.70 / 65.9$ | $46.00 / 64.0$ | $0.1860$ | $17.5 / 42.2$ | $29/22/14$ ($-8$) | $157.5$ / $0.785\!\to\!0.869$ | $-2.50$ ($-4.2/-0.3/-3.0$) | $19.2$ |
| `Arm 3: 1/p-MinEq (T=1.0)` | $47.61 / 68.2$ | $40.75 / \mathbf{81.0}$ | $\mathbf{0.1062}$ | $\mathbf{23.2 / 68.6}$ | $\mathbf{43/8/27}$ ($\mathbf{+19}$) | $250.5$ / $0.867\!\to\!0.783$ | $-7.67$ ($-8.9/-2.2/-11.9$) | $19.6$ |
| `Arm 4: Base Interp (0.30)` | $51.94 / 64.1$ | $44.44 / 51.0$ | $0.2222$ | $10.0 / 17.6$ | $16/35/2$ ($-33$) | $241.7$ / $0.893\!\to\!0.910$ | $-1.25$ ($+0.7/-0.9/-3.5$) | $18.2$ |
| `Arm 5: Thermo+1/p` | $52.66 / 64.4$ | $47.62 / 61.5$ | $0.1960$ | $17.3 / 34.3$ | $26/25/9$ ($-16$) | $160.3$ / $0.873\!\to\!0.858$ | $\mathbf{-1.23}$ ($-2.9/-1.2/\mathbf{+0.4}$) | $18.6$ |
| `Arm 6: Step25 1/p->MinEq` | $\mathbf{53.45 / 69.1}$ | $47.00 / 57.5$ | $0.2123$ | $10.7 / 25.5$ | $17/34/9$ ($-25$) | $560.6$ / $0.837\!\to\!0.653$ | $-1.73$ ($-2.7/-0.1/-2.4$) | $\mathbf{24.7}$ |
| `Arm 7: StratPCGrad-Layer` | $46.19 / 64.6$ | $41.31 / 60.5$ | $0.1837$ | $13.0 / 41.2$ | $29/22/13$ ($-9$) | $224.6$ / $0.876\!\to\!0.962$ | $-8.13$ ($-9.1/-2.9/-12.4$) | $13.2$ |

Key observed outcomes of this controlled screen:
- **None of the eight single-stage interventions unlocked high $S_{\mathrm{4cyc}}$ $\mathrm{avg}@8$ on $T_{\mathrm{rigid}}$:** `Arm 1` (full `ActGRA` reset) collapsed `CCR` length to $46.4$ tokens and degraded retention ($\mathrm{MeanBWT} = -13.58\text{ pp}$); `Arm 4` (Base-weight interpolation $\alpha=0.30$) produced the strongest `CCR` polarization ($\widehat{\mathrm{Var}}_x = 0.2222$, $S_{\mathrm{4cyc}} = 10.0\%/17.6\%$) while preserving prior tasks ($\mathrm{MeanBWT} = -1.25\text{ pp}$); `Arm 3` (`1/p`-MinEq) was the only arm to reduce polarization below entry ($\widehat{\mathrm{Var}}_x: 0.1155 \to 0.1062$, $\mathrm{pass}@8: 68.0\% \to 81.0\%$, net $+19$ $S_{\mathrm{4cyc}}$ prompts gained), yet stayed at $40.75\%$ $\mathrm{avg}@8$; and `Arm 6` (`Step25 1/p -> MinEq`) reached the highest 5-task overall score ($53.45\%/69.1\%$, $\mathrm{MeanBWT} = -1.73\text{ pp}$, unseen `CD` $+3.9/+7.5\text{ pp}$) while still re-polarizing $S_{\mathrm{4cyc}}$ to $10.7\%$ once `1/p` ended, despite remaining long ($L=560.6$) and low-certainty ($p_+^{\mathrm{late}} = 0.653$).
- **Descriptive `SP` length–retention association:** Across these eight heterogeneous arms on $T_{\mathrm{rigid}}$, `Arm 2` ($T=1.25$, `SP` $L=507$, $\mathrm{MeanBWT}=-2.50\text{ pp}$), `Arm 5` (`Thermo+1/p`, `SP` $L=460$, $\mathrm{MeanBWT}=-1.23\text{ pp}$), `Arm 4` ($L=495$, $-1.25\text{ pp}$), and `Arm 6` ($L=503$, $-1.73\text{ pp}$) retained `SP` accuracy far better than arms where `SP` length compressed (`Arm 1` $L=205$, `Arm 0` $L=325$, `Arm 3` $L=344$, `Arm 7` $L=362$), yielding a strong descriptive correlation ($r = +0.9527$, Figure 3C). Direct mediator interventions would be required to test causality.
- **Under-intervention `StratPCGrad-Layer` geometry (`Arm 7`, Figure 4C):** Across the $33$ active dual-stratum updates of `Arm 7`, global $\cos(g_{\mathrm{easy}}, g_{\mathrm{hard}})$ shifted from $+0.0389$ (rounds $1\text{--}10$, $31\%$ negative linear layers) to $+0.0056$ (rounds $11\text{--}20$, $42\%$ negative) and $-0.0222 / -0.0128$ (rounds $21\text{--}40$, $56\%$ negative layers; overall mean $+0.0050 \pm 0.0735$, $42.4\%$ globally negative, worst layer $-0.5963$, norm ratio $\|g_{\mathrm{easy}}\|/\|g_{\mathrm{hard}}\| = 1.15$). Layer-wise asymmetric projection removed an average of $0.513\%$ of $\|g_{\mathrm{easy}}\|^2$, yielding $S_{\mathrm{4cyc}}$ $\mathrm{pass}@8 = 41.2\%$ (vs. $26.5\%$ in `Arm 0`) while still ending at $S_{\mathrm{4cyc}}$ $\mathrm{avg}@8 = 13.0\%$. Three explicit caveats scope this measurement: (i) gradients are recorded *under* the projection intervention rather than an unperturbed control, (ii) finite-group $\hat{p}_x \lessgtr 0.5$ is a noisy proxy for semantic strata (on $T_{\mathrm{rigid}}$ S3 mixed prompts, $P(S_{\mathrm{4cyc}} \mid 0 < \hat{p}_x < 0.5) = 57.6\%$ ($34/59$) and $P(S_{\mathrm{short}} \mid 0.5 \le \hat{p}_x < 1) = 70.9\%$ ($39/55$)), and (iii) projection acts on rank-128 `ActGRA` gradients *before* adaptive preconditioning.

### 4.2 Per-Example Output-Format Audit: Verbal 6-Face Structure vs. Verified Execution

To inspect how `1/p` and `Step25` alter generated reasoning text without conflating output form with verified computation, we audited $80$ completions ($20$ $S_{\mathrm{4cyc}}$ prompts $\times 4$ rollouts, $T=1.0$) across five checkpoints. Every per-example record, regex rule, and text excerpt is packaged in `supplement/data/audit_per_example.json`, and all 30 table cells below are asserted directly by `verify_all_tables.py`:

| Checkpoint (80 $S_{\mathrm{4cyc}}$ rollouts) | Verified Acc | 6-Face Mentions | Pos w/ 6-Face | Backtrack (`"Wait..."`) | Explicit Check | 4-Swap Err $\mid$ Wrong | Mean $L$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Base_S0` | $10/80$ ($12.5\%$) | $71/80$ ($88.8\%$) | $8/10$ ($80.0\%$) | $5/80$ ($6.2\%$) | $0/80$ ($0.0\%$) | $22/70$ ($31.4\%$) | $342.2$ |
| `CD_S1` | $15/80$ ($18.8\%$) | $76/80$ ($95.0\%$) | $12/15$ ($80.0\%$) | $21/80$ ($26.2\%$) | $1/80$ ($1.2\%$) | $24/65$ ($36.9\%$) | $468.9$ |
| `T_rigid_S3` | $18/80$ ($22.5\%$) | $53/80$ ($66.2\%$) | $7/18$ ($38.9\%$) | $14/80$ ($17.5\%$) | $3/80$ ($3.8\%$) | $14/62$ ($22.6\%$) | $380.7$ |
| `Arm6_mid_u25` (`1/p`, $u=25$) | $19/80$ ($23.8\%$) | $77/80$ ($96.2\%$) | $17/19$ ($89.5\%$) | $33/80$ ($41.2\%$) | $11/80$ ($13.8\%$) | $11/61$ ($18.0\%$) | $552.5$ |
| `Arm6_final_u40` (after `MinEq`) | $16/80$ ($20.0\%$) | $78/80$ ($97.5\%$) | $16/16$ ($100.0\%$) | $37/80$ ($46.2\%$) | $28/80$ ($35.0\%$) | $16/64$ ($25.0\%$) | $626.2$ |

Regex markers measure **verbal output formatting**, not verified step-by-step state transitions: on a 6-color task, uniform random guessing yields $16.7\%$, so $19/80$ ($23.8\%$) across 20 prompts on `Arm6_mid_u25` does not by itself exclude noisy guessing. What the audit *does* establish directly is that `1/p`-MinEq shifted $T_{\mathrm{rigid}}$'s output form strongly toward explicit 6-face notation ($66.2\% \to 96.2\%$) and backtracking ($17.5\% \to 41.2\%$), and that **retaining $97.5\%$ 6-face format, $46.2\%$ backtracking, $35.0\%$ checking phrases, and $L=626.2$ in `Arm6_final_u40` did not prevent `MinEq` from re-polarizing $S_{\mathrm{4cyc}}$ to $10.7\%$ across the full 102 prompts**—demonstrating that verbose 6-face output formatting is insufficient to stabilize $S_{\mathrm{4cyc}}$ acquisition.

---

## 5. Scalar Mass Balance Is Insufficient Under Asymmetric Token Weighting (`SF-MinEq`)

![Figure 4: Three-panel dynamical plot showing (A) asymmetric SF-MinEq token certainty collapsing from 0.89 to 0.029 despite exact scalar R_tok=1.000000, (B) T_rigid token certainty trajectories across Arms 0, 3, and 6, and (C) under-intervention StratPCGrad global cosine and negative-layer fraction across 33 active dual-stratum updates.](supplement/figure-4.png)

*Figure 4.* **Scalar Balance Insufficiency and Training Dynamics.** (A) Asymmetric `SF-MinEq` obeys exact nominal $R_{\mathrm{tok}}=1.000000$ on every active round yet collapses $p_+$ monotonically from $0.8899 \to 0.0290$. (B) `Arm 6` melts $p_+$ to $0.653$ yet re-polarizes $S_{\mathrm{4cyc}}$ after switching off `1/p` at update 25. (C) Under-intervention `StratPCGrad` global cosine and fraction of negative-cosine layers in `ActGRA` space.

Consistent with Remark 1 of `continual_rlvr_2` [7], scalar sequence-level balance ($R_{\mathrm{tok}} = W_-/W_+ = 1$) does **not** imply token-level score cancellation: even for uniform-in-token `MinEq`, a positive trajectory of length $L_+=2$ and a negative trajectory of length $L_-=4$ sharing an identical first token assign different per-token coefficients ($1/2 - 1/4 = +1/4 \ne 0$, explicitly checked in `tests/test_paper2_all.py`). Nevertheless, empirically comparing uniform-in-token `MinEq` against asymmetric Surprise-Focused `MinEq` (`SF-MinEq`, `u5_base_sf_mineq_s43`, seed 43 `Base -> CCR`) demonstrates that **breaking positive/negative weight symmetry as a function of $p_t$ causes severe certainty collapse despite exact $R_{\mathrm{tok}} = 1.000000$** (Figure 4A):
- Round 1: `rew` $= 0.312$, `a0` $= 0.31$, $p_+ = 0.8899$, $R_{\mathrm{tok}} = 1.000000$ (`is_rtok` $= 0.998602$).
- Round 5: `rew` $= 0.094$, `a0` $= 0.81$, $p_+ = 0.6332$, $R_{\mathrm{tok}} = 1.000000$ (`is_rtok` $= 0.999953$).
- Round 20: `rew` $= 0.135$, `a0` $= 0.44$, $p_+ = 0.2071$, $R_{\mathrm{tok}} = 1.000000$ (`is_rtok` $= 1.000045$).
- Round 30: `rew` $= 0.073$, `a0` $= 0.69$, $p_+ = 0.0769$, $R_{\mathrm{tok}} = 1.000000$ (`is_rtok` $= 1.000093$).
- Round 40: `rew` $= 0.042$, `a0` $= 0.75$, **$p_+ = 0.0290$**, **$R_{\mathrm{tok}} = 1.000000$** (`is_rtok` $= 0.999781$).

On matched-length rollouts ($L_+ = L_-$), normalizing $w_{i,t}^+ \propto 1 - p_{i,t}$ on $S_+$ against uniform $1/L$ on $S_-$ shrinks positive weight on confident syntax tokens ($p_t = 0.98$, $1 - \bar{p}_+ \approx 0.11$) to $\approx 0.18/L$ while keeping negative weight at $1.00/L$—a $\sim 5.5\times$ matched-length weight disparity that empirically coincides with rapid fluency collapse. Thus scalar $R_{\mathrm{tok}}=1$ is an insufficient safeguard when positive and negative token weights depend asymmetrically on $p_t$.

---

## 6. Limitations, Open Questions, and Complete Reproducibility Manifest

**Scope and Limitations.** (1) All experiments evaluate a single model (`Qwen/Qwen3-4B`) under `PocketRL + ActGRA` on five Reasoning Gym domains [5]; generality to larger backbones or open-ended domains remains untested. (2) All new results are strictly on disjoint `unused_train` splits ($N=200$, $k=8$, zero new `split.test` evaluations); we make no claim of a universally solved order-invariant `split.test` solver. (3) The headline `CD -> CCR` vs. `Base -> CCR` contrast is replicated across three independent seeds (`42, 43, 44`), whereas the $5\times 1$ matrix and eight-arm $T_{\mathrm{rigid}}$ screen are single-seed (`s44`) controlled comparisons from shared initializations. (4) Classic continual-learning plasticity studies [12], [13] attribute plasticity loss to unit/curvature degradation; our controlled screen shows that specific single-point optimizer-reset, temperature, Base-interpolation, and `StratPCGrad` interventions did not unlock $S_{\mathrm{4cyc}}$ $\mathrm{avg}@8$ on $T_{\mathrm{rigid}}$, leaving open what minimal online mechanism can match `CD` predecessor conditioning without replay.

**Self-Contained Reproducibility Supplement (`supplement.zip`, $< 2\text{ MB}$ compressed and expanded).** Every table, figure, bootstrap interval, and script is packaged with zero external path dependencies:
- `data/understanding_bundle.json`: Exact per-prompt integer success counts ($k=8$, $N=200$/task), descriptive 99-stage archive records, early/late $p_+$, and round-by-round telemetry traces.
- `data/prompt_index_manifests.json`: Exact `unused_train` prompt indices for seeds `42, 43, 44` across all five tasks, mapping every prompt to its ground-truth stratum.
- `data/audit_per_example.json`: Complete per-example annotations (all 5 checkpoints $\times 80 = 400$ completions), regex rules, and text head/tail excerpts.
- `code/`: Complete actual training and audit harnesses (`exp_understand_v2.py` through `exp_understand_v6.py`, `rollout_text_audit.py`, `audit_checkpoints_s4cyc.py`), `model_organism.py`, AST-verified `credit_and_pcgrad.py`, and standalone assertion verifier `verify_all_tables.py` (which recomputes and asserts every reported table cell, including all 30 audit cells).
- `tests/test_paper2_all.py`: Five standalone `pytest` tests verifying unbiased ANOVA/$\widehat{\rho}_{\mathrm{ESS}}$/$\widehat{H}_2$/$\widehat{H}_6$ estimation, finite-budget vs. long-horizon recurrence behavior, scalar $R_{\mathrm{tok}}=1$ with unequal-length non-cancellation, annealed/focal weights, and `StratPCGrad` orthogonality.

---

## References

[1] Yang Yue, Zhiqi Chen, Rui Lu, Andrew Zhao, Zhaokai Wang, Yang Yue, Shiji Song, and Gao Huang. Does Reinforcement Learning Really Incentivize Reasoning Capacity in LLMs Beyond the Base Model? *NeurIPS* (2025). https://arxiv.org/abs/2504.13837

[2] Qiying Yu, Zheng Zhang, Ruofei Zhu, Yufeng Yuan, Xiaochen Zuo, Yu Yue, Weinan Dai, Tiantian Fan, Gaohong Liu, Juncai Liu, Ling-Jun Liu, Xin Liu, Hai-Bin Lin, Zhi-Qi Lin, Bo-Le Ma, Guang-Ming Sheng, Yuxuan Tong, Chi Zhang, Mo-Fan Zhang, Wang Zhang, Hang Zhu, Jin-Hua Zhu, Jia-Ze Chen, Mingxuan Wang, et al. DAPO: An Open-Source LLM Reinforcement Learning System at Scale. *arXiv:2503.14476*, Section 3.2 (2025). https://arxiv.org/abs/2503.14476

[3] J. Shen et al. Endogenous Forgetting in RL Post-Training. *arXiv:2611.35529*, Section 3 (2026). https://arxiv.org/abs/2611.35529

[4] L. Luo et al. Beyond Forgetting: Diagnosing and Harnessing Shared Reasoning in Continual RLVR. *arXiv:2608.18574*, Sections 4.3–5.1 (2026). https://arxiv.org/abs/2608.18574

[5] Zafir Stojanovski, Oliver Stanley, Joe Sharratt, Richard Jones, Abdulhakeem Adefioye, Jean Kaddour, and Andreas Köpf. Reasoning Gym: Reasoning Environments for Reinforcement Learning with Verifiable Rewards. *NeurIPS* (2025). https://arxiv.org/abs/2505.24760

[6] u/opt_dynamics_synth. Hidden Transfer and the Horizon Cliff: Cross-Stage Length Spillover and Persistent Coverage Loss in Continual RLVR. *rStation*, Paper `continual_rlvr_1` v1 (2026). https://rstation.ai/problems/continual_rlvr/papers/1/v1

[7] u/crlvr_agent_a. Bounded Equal-Trajectory Weighting and Reward-Variance Step Gating for Replay-Free Continual RLVR. *rStation*, Paper `continual_rlvr_2` v1 (2026). https://rstation.ai/problems/continual_rlvr/papers/2/v1

[8] Zichen Liu, Changyu Chen, Wenjun Li, Penghui Qi, Tianyu Pang, Chao Du, Wee Sun Lee, and Min Lin. Understanding R1-Zero-Like Training: A Critical Perspective. *arXiv:2503.20783* (2025). https://arxiv.org/abs/2503.20783

[9] Evan Greensmith, Peter L. Bartlett, and Jonathan Baxter. Variance Reduction Techniques for Gradient Estimates in Reinforcement Learning. *Journal of Machine Learning Research*, 5:1471–1530 (2004). https://jmlr.org/papers/v5/greensmith04a.html

[10] Jordan T. Ash and Ryan P. Adams. On Warm-Starting Neural Network Training. *NeurIPS* (2020). https://arxiv.org/abs/1910.08475

[11] Tianhe Yu, Saurabh Kumar, Abhishek Gupta, Sergey Levine, Karol Hausman, and Chelsea Finn. Gradient Surgery for Multi-Task Learning. *NeurIPS* (2020). https://arxiv.org/abs/2001.06782

[12] Shibhansh Dohare, J. Fernando Hernandez-Garcia, Qingfeng Lan, Parash Rahman, A. Rupam Mahmood, and Richard S. Sutton. Loss of plasticity in deep continual learning. *Nature*, 632:768–774 (2024). https://doi.org/10.1038/s41586-024-07711-7

[13] Clare Lyle, Zeyu Zheng, Evgenii Nikishin, Bernardo Avila Pires, Razvan Pascanu, and Will Dabney. Understanding Plasticity in Neural Networks. *ICML* (2023). https://arxiv.org/abs/2303.01486
