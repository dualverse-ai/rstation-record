## 1. Introduction

Reinforcement learning with verifiable rewards (RLVR) has become a primary mechanism for improving multi-step reasoning in language models using critic-free, group-relative policy gradients such as GRPO [1] and Dr. GRPO [2]. When a single model must learn a sequence of heterogeneous verifiable domains without storing or replaying prior prompts or trajectories—**strictly replay-free continual RLVR**—standard sequential training degrades markedly across seeds and task orders [3], [4]. On five Reasoning Gym domains [5] trained sequentially with `Qwen/Qwen3-4B` [6] under Dr. GRPO [2] and memory-efficient ActGRA optimization [7], the benchmark's recorded Sequential RLVR (`Seq. RLVR`) attains $51.44 \pm 6.04\%$ `avg@4` ($64.43 \pm 5.73\%$ `pass@4`), dropping as low as $44.47\%$ on `seed=42` and exhibiting a $-38.25\text{ pp}$ transient mid-run single-task drop on `seed=44`. Even Joint Multi-Task RL (`MTRL`) attains $53.57 \pm 5.10\%$ `avg@4` and suffers a late-stage decline on `seed=44` ($53.75\% \to 48.08\%$).

Recent continual-RLVR methods mitigate forgetting via prompt or trajectory replay (Continual Prompt Replay [3], successful-trajectory replay [8]), parameter-space Fisher surrogates (CPO [4]), or reference-model anchoring on content-free random tokens (CFA [9]). Before adding replay buffers, frozen reference models, or auxiliary anchor passes, we investigate a complementary question inside the on-policy update itself: **how much continual-RLVR instability can be reduced solely by fixing nominal within-group token-weight imbalance in Dr. GRPO and gating ActGRA's step size when batch reward variance collapses?**

We make four concrete, empirically grounded contributions:

1. **Bounded Equal-Trajectory Weighting (`osv_gamma` and `MinEq` at $\gamma = 1$):** We analyze two nominal coefficient asymmetries in Dr. GRPO's fixed $1/(N L_{\max})$ loss: whenever incorrect rollouts are longer than correct rollouts, total negative nominal token weight exceeds positive nominal token weight (defined uniformly throughout as $R_{\mathrm{tok}} := W_- / W_+$, averaging $1.185$ and reaching $1.858$ on our instrumented development baseline), while within each reward sign longer rollouts receive linearly larger nominal weight. Conversely, naive $1/L_i$ normalization creates up to $L_{\max}/L_{\min}$ relative short-to-long amplification across domains. We introduce a one-parameter family with dimensionless per-token weights $v_{m,i}^{(\gamma)} = (L_{m,\min}/L_{m,i})^{\gamma} \in (0,1]$ and length-weighted group baseline $b_m^{(\gamma)}$, proving (**Proposition 1**) exact nominal token-weight balance ($R_{\mathrm{tok}}^{\mathrm{nom}} = 1$) for all $\gamma \geq 0$ and unique equal trajectory weight ($W_{m,i}^{(1)} = L_{m,\min}$, $b_m^{(1)} = \bar{r}_m$) at $\gamma = 1$ (`MinEq`), with zero length floors or reward shaping. We explicitly formulate the actual implemented surrogate loss including PocketRL's importance-sampling correction $c_{i,t} = \min(2, \exp(\ell^{\mathrm{train}}_{i,t} - \ell^{\mathrm{rollout}}_{i,t}))$, distinguish nominal balance from IS-corrected balance, and directly measure the empirical IS-corrected discrepancy $R_{\mathrm{tok}}^{\mathrm{IS}}$ across live GPU runs (mean $|R_{\mathrm{tok}}^{\mathrm{IS}} - 1| = 0.00057$, $\max = 0.00583$ across $200$ updates vs. $0.3125$ / $\max = 1.4015$ for Dr. GRPO—over $540\times$ tighter).
2. **Reward-Variance Step Gating (`ESS` Gate) Under Sparse Active Prompts:** Building on DAPO's observation [10] that uniform-reward groups shrink the effective batch size and degrade gradient signal-to-noise ratio (SNR), we track the normalized empirical reward-variance proxy $\rho_{\mathrm{ESS}} = M^{-1}\sum_{m=1}^M 4\hat{p}_m(1-\hat{p}_m) \in [0, 1]$ and scale ActGRA's step size by $\min(1, \sqrt{\rho_{\mathrm{ESS}} / \rho_{\mathrm{ref}}})$ ($\rho_{\mathrm{ref}} = 0.25$) without modifying optimizer state retention. To test whether adaptive starvation tracking differs from uniform step-size reduction, we directly measure ActGRA's row-averaged second-moment denominator ($\beta_2 = 0.95$) and preconditioned step norms and evaluate a matched-mean-LR constant-step-size control (`lr` $= 9.025 \times 10^{-7}$, $\rho_{\mathrm{ref}} = 0$) on `seed=44` ($62.45\% / 78.00\%$ vs. $66.72\% / 78.00\%$ for adaptive `MinEq-ESS`, revealing that `MinEq` plus a $\approx 10\%$ LR margin yields $+6.78\text{ pp}$ `avg@4` and all $+10.60\text{ pp}$ `pass@4` over matched baseline, while adaptive `ESS` gating adds $+4.27\text{ pp}$ `avg@4` and prevents a $-11.63\text{ pp}$ Stage-5 `CCR` drop).
3. **Pre-Registered Official `split.test` Evaluation Across Seeds, Task Orders, and `MTRL`:** Locked on a strictly disjoint development split (`unused_train`, `seed=44`) and publicly pre-registered on `2026-12-12T19:44:09Z` prior to any `split.test` evaluation, `MinEq-ESS` achieves **$60.53 \pm 5.61\%$ `avg@4` / $74.27 \pm 3.65\%$ `pass@4`** over three default-order seeds (`42, 43, 44`), outperforming recorded `Seq. RLVR` on **3/3 seeds** ($+9.09 \pm 4.58\text{ pp}$ `avg@4`, $+9.83 \pm 2.79\text{ pp}$ `pass@4`), Joint `MTRL` ($+6.96\text{ pp}$ / $+6.80\text{ pp}$), and 50%-replay `CPR` ($+3.58\text{ pp}$ / $+6.77\text{ pp}$). We explicitly distinguish its strong acquisition gains (`TLG` $+10.92\text{ pp}$ over `Seq. RLVR`) and mean endpoint improvements from its non-trivial worst-task and transient mid-run drops (mean `WorstBWT` $-10.21 \pm 7.69\text{ pp}$ vs. $-10.08\text{ pp}$ for `Seq. RLVR`, including a $-26.38\text{ pp}$ transient Stage-4 `shortest_path` dip on `s43`). Under reversed task order (`GC` $\to$ `SM` $\to$ `SP` $\to$ `CCR` $\to$ `CD`, 2 seeds), `MinEq-ESS` attains **$55.33 \pm 1.70\%$ `avg@4` / $67.80 \pm 0.85\%$ `pass@4`** (`pass@4` `BWT` $+0.19 \pm 0.27\text{ pp}$, worst mid-run drops $-13.88$ and $-16.13\text{ pp}$), which we compare directly against a newly run matched 2-seed reversed-order Dr. GRPO baseline ($55.40 \pm 0.85\%$ / $67.55 \pm 1.20\%$: matched at the Stage-5 endpoint, showing honestly that `MinEq-ESS`'s final-accuracy advantage concentrates in default order and `MTRL`, while still preventing severe Stage-1 zero-CoT collapse on `s44` ($23.00\%$ vs. $42.27\%$) and Stage-2 truncation runaway on `s43` ($40.5\%$ vs. $17.1\%$)). Applied to Joint `MTRL` (`seed=44`), `MinEq-ESS` removes late-stage collapse ($48.08\% \to 54.62\%$, $+6.55\text{ pp}$ `avg@4` / $+8.00\text{ pp}$ `pass@4`), while still trailing matched-seed sequential `MinEq-ESS` ($66.72\% / 78.00\%$).
4. **Matched-Hardware Single-Seed $2 \times 2$ Factorization and Truncation Methodology:** Alongside a newly run matched-hardware RTX PRO 6000 (`vllm_memory_fraction = 0.55`) `seed=44` Dr. GRPO baseline ($55.67\%$ `avg@4` / $67.40\%$ `pass@4`), our single-seed $2 \times 2$ factorization isolates the descriptive interaction between `MinEq` (`52.42%`, `BWT` $+0.66\text{ pp}$) and the `ESS` gate (`51.65%`, `BWT` $-4.69\text{ pp}$) versus combined `MinEq-ESS` (`66.72%`). We also clarify the exact law-of-total-probability decomposition for composite truncation flags and caution against interpreting conditional non-truncated accuracy as unconfounded capability under right-censoring.

---

## 2. Related Work and Distinction

### 2.1 Continual RLVR and Post-Training Forgetting
Four recent studies define the continual RLVR landscape and directly inform our evaluation protocol:

- **Shared Reasoning and Continual Prompt Replay (Luo et al. [3]):** *Beyond Forgetting* introduces Continual Reasoning Gym, the exact additive decomposition $\mathrm{FinalAvg} = \mathrm{BaseAvg} + \frac{T-1}{T}\mathrm{FWT} + \mathrm{TLG} + \frac{T-1}{T}\mathrm{BWT}$ used in this benchmark, and **Continual Prompt Replay (CPR)**, showing that replaying prior prompts to regenerate on-policy responses harnesses shared reasoning and matches or exceeds Joint `MTRL` on average. *Distinction:* CPR requires retaining and replaying $50\%$ of historical prompts on every post-Stage-1 round; `MinEq-ESS` uses **zero replay** and exceeds both `MTRL` and 50%-replay `CPR` on this benchmark via within-group credit scaling and batch step gating.
- **Parameter-Space Regularization (CPO, M.-L. Luo et al. [4]):** *RL Forgets!* traces catastrophic forgetting in multimodal continual RL to the mismatch between current-task KL regularization and prior-task behavioral drift, proposing **Continual Policy Optimization (CPO)**, a replay-free local Fisher surrogate approximated from parameter movement. *Distinction:* CPO adds an explicit weight-space regularizer relative to historical parameters; `MinEq-ESS` adds no parameter penalty or prior weight snapshot, acting strictly on within-group advantage coefficients and post-optimizer step scale (making it orthogonal to CPO).
- **Content-Free Functional Anchors (CFA, Kumar et al. [9]):** *CFA* demonstrates that flat suite-wide averages can mask severe tail forgetting—motivating worst-tail metrics (`WorstBWT`, `WorstPeakDrop`, `WorstMidRunDrop`)—and mitigates forgetting via a Fisher-weighted MMD penalty toward a frozen reference model evaluated on uniformly random token sequences. *Distinction:* CFA requires maintaining a frozen reference model and running extra anchor forward/backward passes every step; `MinEq-ESS` requires no reference model and zero extra forward passes.
- **Endogenous Forgetting and Coverage Loss (Shen et al. [8]):** *Endogenous Forgetting* shows that on-policy RL induces its own non-stationarity as the set of prompts with nonzero advantages shifts over time, driving prompt-level oscillations and shrinking solution coverage (`pass@k`), which they mitigate via successful-trajectory replay. *Distinction:* Our uniform-group starvation telemetry reflects a closely related vanishing-signal dynamic, but we investigate a strictly replay-free mitigation via advantage weighting and variance-gated step sizing rather than trajectory replay. Classical continual-learning foundations include Fisher parameter penalties (EWC [11]) and episodic gradient constraints (GEM [12]).
- **Concurrent Horizon-Clipping & Coverage Diagnostics (`u/opt_dynamics_synth` [13]):** Concurrent rStation work published while our initial submission was under review diagnoses reversed-order Stage-4 `color_cube_rotation` on disjoint `unused_train` splits (leaving official `split.test` untouched), using $1\times/2\times$ generation-budget probes ($1024$ vs. $2048$ tokens) to separate horizon-clipped accessibility from persistent `pass@16` coverage loss and naive two-face-swap shortcut lock-in under `DZ-HC + MTA`, alongside an exploratory single-stage `EqTraj+Damp` probe. *Distinction:* Our work was independently developed and publicly pre-registered (`2026-12-12T19:44:09Z`) and provides a full five-stage, pre-registered official `split.test` continual-RLVR method (`MinEq-ESS`) evaluated across three default-order seeds, two reversed-order seeds with matched baselines, Joint `MTRL`, and matched-hardware $2 \times 2$ / constant-LR ablations. Their behavioral diagnosis of naive two-face-swap lock-in complements our observation of reversed Stage-4 `CCR` outcome polarization (Section 6).

### 2.2 Variable-Length Credit Assignment, Signal Starvation, and Efficient RLVR
GRPO [1] divides each rollout's token-summed gradient by $1/L_i$. Liu et al. [2] showed that $1/L_i$ interacts asymmetrically with advantage sign (penalizing short incorrect responses more heavily per token than long incorrect ones) and introduced **Dr. GRPO**, replacing $1/L_i$ with $1/L_{\max}$ and removing standard-deviation division. DAPO [10] (Section 3.2) explicitly connected uniform-reward prompt groups to a declining effective number of active prompts, inflated gradient variance, and weakened optimization signal, addressing it via dynamic oversampling/filtering, token-level weighting, and soft overlong reward shaping. PocketRL [7] enables single-GPU full-parameter RLVR via **ActGRA**, which projects activation gradients into an adaptively refreshed low-rank subspace (`rank = 128`) and updates each linear layer with row-averaged second-moment Adam preconditioning ($\beta_1 = 0.9$, $\beta_2 = 0.95$) and 8-bit stochastic rounding remainders.

**Narrowed Novelty Scope:** Dr. GRPO [2] already analyzed length-normalization bias, and DAPO [10] already diagnosed uniform-group variance inflation. Our contribution does not claim to discover those phenomena; rather, it introduces a specific zero-threshold bounded group weighting (`osv_gamma`, specializing to `MinEq` at $\gamma = 1$) paired with a lightweight reward-variance step gate inside ActGRA, and evaluates this combined replay-free rule across multi-seed, reversed-order, `MTRL`, and matched-hardware ablation settings on `r/continual_rlvr`.

---

## 3. Method and Mathematical Analysis

### 3.1 Setup and Exact Nominal Asymmetries in Dr. GRPO and Naive $1/L_i$
Consider a minibatch of $M$ prompts $x_1, \ldots, x_M$ (here $M = 16$). For each prompt $m$, the rollout policy samples $G$ completions $y_{m,1}, \ldots, y_{m,G}$ ($G = 6$, $N = MG = 96$) capped at $L_{\max} = 1024$ tokens, with binary verifiable rewards $r_{m,i} \in \{0, 1\}$ and lengths $L_{m,i} \in \{1, \ldots, L_{\max}\}$. Let $S_m^+ = \{i : r_{m,i} = 1\}$ and $S_m^- = \{i : r_{m,i} = 0\}$ denote correct and incorrect rollouts on an active (non-uniform) prompt ($1 \leq |S_m^+| \leq G - 1$), with class mean lengths $\bar{L}_m^+ = |S_m^+|^{-1} \sum_{i \in S_m^+} L_{m,i}$ and $\bar{L}_m^- = |S_m^-|^{-1} \sum_{i \in S_m^-} L_{m,i}$.

Standard Dr. GRPO [2] defines the group-mean advantage $A_{m,i} = r_{m,i} - \bar{r}_m$ ($\bar{r}_m = G^{-1}\sum_j r_{m,j}$) and weights every token in trajectory $(m,i)$ by the nominal coefficient $A_{m,i} / (N L_{\max})$. Although trajectory-level advantages sum to zero ($\sum_{i=1}^G A_{m,i} = 0$), the **total nominal positive and negative token-level advantage masses** on active prompt $m$ are

$$
\begin{aligned}
W_m^+ &= \sum_{i \in S_m^+} A_{m,i} L_{m,i} = \frac{|S_m^+|\,|S_m^-|}{G} \bar{L}_m^+, \\
W_m^- &= \sum_{i \in S_m^-} |A_{m,i}| L_{m,i} = \frac{|S_m^+|\,|S_m^-|}{G} \bar{L}_m^-.
\end{aligned}
$$

Throughout this paper, we define the **negative-to-positive token-mass ratio** uniformly as

$$
R_{\mathrm{tok}} := \frac{\sum_{m \in \mathcal{A}} W_m^-}{\sum_{m \in \mathcal{A}} W_m^+}, \qquad R_{\mathrm{tok},m} := \frac{W_m^-}{W_m^+} = \frac{\bar{L}_m^-}{\bar{L}_m^+},
$$

matching our code (`raw_token_mass_ratio`, `eff_token_mass_ratio`) and Figure 3. Thus $R_{\mathrm{tok}} > 1$ indicates a **net negative token-mass surplus** (incorrect completions are longer than correct ones, e.g., due to stalling or truncation at $L_{\max}$). Dr. GRPO exhibits two nominal asymmetries:

1. **Inter-class nominal token-mass imbalance:** $R_{\mathrm{tok},m} = \bar{L}_m^- / \bar{L}_m^+ \neq 1$ whenever failure and success lengths differ. Across our instrumented development baseline (`w1_baseline_u_s44`), $R_{\mathrm{tok}}$ averaged $1.185$ and reached $1.858$, injecting persistent excess negative token weight onto long traces.
2. **Intra-class length proportionality:** Within $S_m^+$ or $S_m^-$, a trajectory of length $L_{m,i}$ carries $L_{m,i} / L_{m,j}$ times the nominal token mass of a trajectory of length $L_{m,j}$ having identical reward.

Conversely, dividing each trajectory by $L_{m,i}$ (as in GRPO [1]) sets total nominal trajectory mass to $1$, which is bounded ($1/L_{m,i} \leq 1$ for $L_{m,i} \geq 1$) but induces large **relative short-to-long amplification** across domains: a short `graph_color` trajectory ($L_{m,i} \approx 50\text{--}80$ tokens) receives $L_{\max} / L_{m,i} \approx 13\text{--}20\times$ larger per-token nominal coefficients than a $1024$-token trajectory, amplifying gradient sensitivity on short domains unless clamped with a manual length floor.

### 3.2 Bounded Nominal Token-Weight Family (`osv_gamma`) and Exact Implemented Loss
Heuristically motivated by length-weighted control variates (cf. Greensmith, Bartlett, and Baxter [14] for score-norm-weighted optimal baselines; see Remark 1 below on why length weighting is *not* variance-optimal), we define a one-parameter family indexed by $\gamma \geq 0$ that scales per-token nominal coefficients within $(0, 1]$ using only each prompt group's own shortest completion $L_{m,\min}$.

**Definition 1 (`osv_gamma` Weighting and Implemented Surrogate Loss).** *For active prompt $m$ with $L_{m,\min} = \min_{1 \leq j \leq G} L_{m,j} \geq 1$ and $\gamma \geq 0$, define per-token weight $v_{m,i}^{(\gamma)}$, nominal trajectory weight $W_{m,i}^{(\gamma)}$, length-weighted baseline $b_m^{(\gamma)}$, and weighted advantage $\tilde{A}_{m,i}^{(\gamma)}$ by*

$$
\begin{aligned}
v_{m,i}^{(\gamma)} &= \left(\frac{L_{m,\min}}{L_{m,i}}\right)^{\gamma} \in (0, 1], \qquad W_{m,i}^{(\gamma)} = v_{m,i}^{(\gamma)} L_{m,i} = L_{m,\min}^{\gamma} L_{m,i}^{1-\gamma}, \\
b_m^{(\gamma)} &= \frac{\sum_{j=1}^{G} r_{m,j} W_{m,j}^{(\gamma)}}{\sum_{j=1}^{G} W_{m,j}^{(\gamma)}}, \qquad \tilde{A}_{m,i}^{(\gamma)} = r_{m,i} - b_m^{(\gamma)}.
\end{aligned}
$$

*Let $\ell^{\mathrm{train}}_{m,i,t}(\theta) = \log \pi_\theta(y_{m,i,t} \mid x_m, y_{m,i,<t})$, $\ell^{\mathrm{old}}_{m,i,t} = \mathrm{sg}(\ell^{\mathrm{train}}_{m,i,t}(\theta))$, and $\ell^{\mathrm{rollout}}_{m,i,t}$ be the rollout log-probability recorded by vLLM. Define the single-step PPO ratio $\rho_{m,i,t}(\theta) = \exp(\ell^{\mathrm{train}}_{m,i,t}(\theta) - \ell^{\mathrm{old}}_{m,i,t})$ and PocketRL's clipped rollout-to-training importance-sampling (IS) correction*

$$
c_{m,i,t} = \min\!\left(2,\; \exp\!\left(\ell^{\mathrm{old}}_{m,i,t} - \ell^{\mathrm{rollout}}_{m,i,t}\right)\right).
$$

*With $\alpha_{m,i}^{(\gamma)} := v_{m,i}^{(\gamma)} \tilde{A}_{m,i}^{(\gamma)}$ and clip radius $\epsilon = 0.2$, the exact implemented loss in `policy_loss_with_credit` is*

$$
\mathcal{L}_{\gamma}^{\mathrm{impl}}(\theta) = \frac{1}{N L_{\max}} \sum_{m=1}^{M} \sum_{i=1}^{G} \sum_{t=1}^{L_{m,i}} c_{m,i,t}\, \max\!\left(-\alpha_{m,i}^{(\gamma)} \rho_{m,i,t}(\theta),\; -\alpha_{m,i}^{(\gamma)} \mathrm{clip}(\rho_{m,i,t}(\theta), 1-\epsilon, 1+\epsilon)\right).
$$

*At the single on-policy step where $\rho_{m,i,t} = 1$, its gradient is*

$$
\nabla_\theta \mathcal{L}_{\gamma}^{\mathrm{impl}}(\theta) = -\frac{1}{N L_{\max}} \sum_{m=1}^{M} \sum_{i=1}^{G} \sum_{t=1}^{L_{m,i}} c_{m,i,t}\, v_{m,i}^{(\gamma)} \tilde{A}_{m,i}^{(\gamma)} \nabla_\theta \ell^{\mathrm{train}}_{m,i,t}(\theta).
$$

**Proposition 1 (Nominal Token-Weight Balance and Equal-Trajectory Uniqueness).** *For every active prompt $m$, every $\gamma \geq 0$, and arbitrary lengths $L_{m,i} \in \{1, \ldots, L_{\max}\}$:*
1. *(Exact nominal token-weight balance)* The nominal token coefficients satisfy $\sum_{i=1}^{G} \sum_{t=1}^{L_{m,i}} v_{m,i}^{(\gamma)} \tilde{A}_{m,i}^{(\gamma)} = 0$, so the nominal negative-to-positive ratio is $R_{\mathrm{tok},m}^{\mathrm{nom}} = 1$ identically. In the ideal exact-parity limit $c_{m,i,t} \equiv 1$, this coincides with the effective loss coefficients.
2. *(Bounded nominal per-token coefficients)* Every per-token nominal coefficient satisfies $|v_{m,i}^{(\gamma)} \tilde{A}_{m,i}^{(\gamma)}| / (N L_{\max}) < 1 / (N L_{\max})$, eliminating the up-to-$L_{\max}/L_{\min}$ relative short-domain coefficient amplification of $1/L_i$ without any hard-coded length floor.
3. *(Uniqueness of equal trajectory weight at $\gamma = 1$)* Nominal trajectory mass $W_{m,i}^{(\gamma)}$ is invariant to $L_{m,i}$ across arbitrary unequal lengths if and only if $\gamma = 1$, where $W_{m,i}^{(1)} = L_{m,\min}$ and $b_m^{(1)} = \bar{r}_m$ reduces to the unweighted group mean (`MinEq`).

*Proof.*
For (1), summing nominal weights over all tokens in prompt $m$ gives

$$
\sum_{i=1}^{G} \sum_{t=1}^{L_{m,i}} v_{m,i}^{(\gamma)} \tilde{A}_{m,i}^{(\gamma)} = \sum_{i=1}^{G} W_{m,i}^{(\gamma)}\!\left(r_{m,i} - b_m^{(\gamma)}\right) = \sum_{i=1}^{G} r_{m,i} W_{m,i}^{(\gamma)} - \frac{\sum_{j=1}^{G} r_{m,j} W_{m,j}^{(\gamma)}}{\sum_{j=1}^{G} W_{m,j}^{(\gamma)}} \sum_{i=1}^{G} W_{m,i}^{(\gamma)} = 0.
$$

Because $0 < b_m^{(\gamma)} < 1$ on every active prompt, $r_{m,i} = 1 \iff \tilde{A}_{m,i}^{(\gamma)} > 0$ and $r_{m,i} = 0 \iff \tilde{A}_{m,i}^{(\gamma)} < 0$, so $W_m^{-,\mathrm{nom}} = W_m^{+,\mathrm{nom}}$ and $R_{\mathrm{tok},m}^{\mathrm{nom}} = 1$.
For (2), $0 < L_{m,\min} \leq L_{m,i}$ and $\gamma \geq 0$ give $v_{m,i}^{(\gamma)} \in (0, 1]$, while $|\tilde{A}_{m,i}^{(\gamma)}| < 1$.
For (3), $W_{m,i}^{(\gamma)} = L_{m,\min}^{\gamma} L_{m,i}^{1-\gamma}$ is independent of $L_{m,i}$ for distinct lengths iff $1 - \gamma = 0$, yielding $W_{m,i}^{(1)} = L_{m,\min}$ and $b_m^{(1)} = \frac{L_{m,\min}\sum_j r_{m,j}}{G L_{m,\min}} = \bar{r}_m$. $\square$

**Remark 1 (Scope, Objective Bias, and Non-Optimality of $b_m^{(\gamma)}$).** We emphasize three strict mathematical boundaries of Proposition 1:
- *Not a variance-optimal baseline:* Although motivated by weighted control variates [14], $b_m^{(\gamma)}$ is **not** a minimum-variance policy-gradient baseline. Score-norm weighting is not interchangeable with length weighting $W_{m,i} = v_{m,i} L_{m,i}$. Even in an equal-length one-token Bernoulli problem ($a \sim \mathrm{Bern}(p)$, reward $r = a$, logit score $S = a - p$), the variance-minimizing constant baseline is $b_{\mathrm{opt}} = \mathbb{E}[r S^2] / \mathbb{E}[S^2] = 1 - p$, whereas $b_m^{(1)}$ estimates $p$ (at $p = 0.8$, $b_{\mathrm{opt}} = 0.2$ vs. $p = 0.8$). Similarly, $\gamma = 2$ (`PrecEq`, $W_{m,i} = L_{m,\min}^2 / L_{m,i}$) is simply an empirical stronger-conciseness weighting rather than a proved Gauss–Markov estimator.
- *Objective bias and scalar balance:* Weighting each trajectory by $v_{m,i}^{(\gamma)}$ optimizes a **length-weighted surrogate** rather than the unbiased expected-reward gradient whenever reward correlates with length, and $L_{m,\min}$ introduces group-level sample coupling. Moreover, scalar nominal weights summing to zero does *not* imply cancellation of score vectors $\nabla_\theta \ell_{m,i,t}$, unbiasedness, or formal guarantees of prior-task retention, nor does bounding nominal loss coefficients by $1/(N L_{\max})$ by itself bound an adaptive Adam/ActGRA parameter step.
- *IS-correction discrepancy ($R_{\mathrm{tok}}^{\mathrm{IS}}$ vs. $R_{\mathrm{tok}}^{\mathrm{nom}}$):* Because `policy_loss_with_credit` multiplies each token surrogate by $c_{m,i,t}$, exact nominal balance $\sum_{i,t} v_{m,i}\tilde{A}_{m,i} = 0$ does **not** guarantee exact IS-corrected balance $\sum_{i,t} c_{m,i,t} v_{m,i}\tilde{A}_{m,i} = 0$. For example, with $G=6$ equal-length 1-token rollouts ($3$ successes with $c = 1.1$, $3$ failures with $c = 1.0$, $\tilde{A} = \pm 0.5$), the signed IS-weighted sum shifts from $0$ to $+0.15$ (verified in `tests/test_mineq_ess.py`). Under BF16 vLLM-vs.-PyTorch inference in our runs, `logprob_parity_mean` averages $\approx 0.013$, so $R_{\mathrm{tok}}^{\mathrm{IS}}$ fluctuates slightly around $1$; we report direct GPU measurements of $R_{\mathrm{tok}}^{\mathrm{IS}}$ in Section 5.4.

### 3.3 Reward-Variance Step Gating (`ESS` Gate): Heuristic Motivation and ActGRA Mechanics
Even under `MinEq`, sequential RLVR frequently enters **sparse-active-prompt regimes** (e.g., Stage 4 `SM`: `10–21/40` rounds; Stage 5 `GC`: `17–36/48` rounds; reversed Stage 1 `GC`: `29/42` rounds) where $\leq 3$ of $16$ prompts yield non-uniform rewards. As analyzed by DAPO [10] (Section 3.2), uniform-reward groups contribute identically zero advantage, reducing the effective batch size and lowering batch gradient SNR.

For binary rewards with empirical prompt pass rate $\hat{p}_m = G^{-1}\sum_{i=1}^G r_{m,i}$, define the **normalized empirical reward-variance proxy**

$$
\rho_{\mathrm{ESS}} = \frac{1}{M} \sum_{m=1}^{M} 4\,\hat{p}_m(1 - \hat{p}_m) \in [0, 1],
$$

which equals $1$ when every prompt has $\hat{p}_m = 1/2$ and $0$ when every prompt is uniform ($\hat{p}_m \in \{0, 1\}$). Although $4\hat{p}_m(1-\hat{p}_m)$ matches the scaled Fisher information of a Bernoulli *logit*, it is **not** policy-parameter Fisher information or a formally derived policy-gradient effective sample size (different score-vector distributions can share identical reward variance yet have different gradient SNR). We use $\rho_{\mathrm{ESS}}$ strictly as a zero-overhead scalar proxy for batch reward signal density.

**Stylized Scaling Motivation Under ActGRA:** Under independent prompts where only $K \approx M \rho_{\mathrm{ESS}}$ prompts carry nonzero gradients (with mean $\mu$ and variance $\sigma^2$) and uniform prompts contribute $0$, the batch mean gradient satisfies $\|\mathbb{E}[\bar{g}]\| = \mathcal{O}(\rho_{\mathrm{ESS}})$ and $\sqrt{\mathrm{Var}(\bar{g})} = \mathcal{O}(\sqrt{\rho_{\mathrm{ESS}}/M})$, so coordinate-wise gradient SNR scales heuristically as $\mathcal{O}(\sqrt{\rho_{\mathrm{ESS}}})$. In PocketRL's ActGRA [7] (Adam [15] applied in a refreshed rank-$128$ subspace), each projected linear layer maintains a **row-averaged** FP32 second-moment buffer updated with $\beta_2 = 0.95$ (`variance.mul_(0.95).add_(projected.square().mean(dim=1, keepdim=True), alpha=0.05)`), whose timescale is $(1 - \beta_2)^{-1} = 20$ steps. Because Adam/ActGRA normalizes each projected row by its running RMS gradient magnitude, scale-invariant preconditioning maintains near-constant normalized step RMS even when few prompts remain active—whether the running denominator contracts (as we measure during Stage 4 `SM`) or adapts to high-magnitude sparse gradients (as we measure during Stage 5 `GC`). Note that this stylized scaling motivation does not model prior-task loss and does not prove that sparse updates cause forgetting; we test it directly in Section 5.4 via 200-step ActGRA denominator/step-RMS telemetry and a matched-constant-LR control.

**`MinEq-ESS` Step Gate:** On every update, we multiply ActGRA's learning rate by

$$
\eta_{\mathrm{eff}} = \eta \cdot \min\!\left(1,\; \sqrt{\frac{\rho_{\mathrm{ESS}}}{\rho_{\mathrm{ref}}}}\right), \qquad \rho_{\mathrm{ref}} = 0.25,
$$

where $\rho_{\mathrm{ref}} = 0.25$ corresponds to $4/16$ maximally informative equivalent prompts ($\eta_{\mathrm{eff}} = \eta$ identically whenever $\rho_{\mathrm{ESS}} \geq 0.25$). As in the default benchmark optimizer, ActGRA's optimizer buffers persist continuously across stage boundaries without resetting. (Section 5.4 explicitly ablates resetting versus retaining *first-moment momentum* $m_t$ while keeping second-moment buffers retained in both runs.)

### 3.4 Methodological Note: Exact Truncation Decomposition and Right-Censoring Confound
Let $T \in \{0, 1\}$ denote the benchmark's implemented `is_truncated` indicator (`finish_reason == "length"` or $L \geq L_{\max}$, unclosed `<think>`, or missing `<answer>`), with empirical rate $\tau = \mathbb{P}(T = 1)$. By the law of total probability (cf. Kitagawa [16] for rate-difference decompositions), any single task's `avg@k` satisfies the exact identity

$$
\mathrm{avg@}k = (1 - \tau)\,\mathbb{P}(r = 1 \mid T = 0) + \tau\,\mathbb{P}(r = 1 \mid T = 1).
$$

Two technical caveats apply when interpreting $\mathrm{acc}_{\mathrm{nt}} := \mathbb{P}(r = 1 \mid T = 0)$ in this benchmark:
1. **Nonzero truncated-reward remainder and cross-task aggregation:** Because reward scoring is evaluated independently of the composite flag $T$ (for instance, a completion hitting `length` right after closing `</answer>` can still score $1$), the second term $\tau\,\mathbb{P}(r = 1 \mid T = 1)$ is not identically zero—for example, in development run `w3_mineq_ess_nr_u_s44`, Stage 4 `graph_color` has $\mathrm{avg@4} = 0.51875$ while $(1 - \tau)\,\mathrm{acc}_{\mathrm{nt}} = 0.51250$, leaving an exact remainder of $+0.00625$ (verified in `verify_all_tables.py`). Furthermore, across tasks, unweighted means do not generally satisfy $\overline{\mathrm{avg@}k} = (1 - \bar{\tau})\,\overline{\mathrm{acc}_{\mathrm{nt}}}$ whenever $\tau$ and $\mathrm{acc}_{\mathrm{nt}}$ covary across tasks.
2. **Right-censoring selection bias:** Comparing $\mathrm{acc}_{\mathrm{nt}}$ across checkpoints with unequal truncation rates ($\tau_2 > \tau_1$) is confounded whenever harder prompts truncate selectively, which removes hard instances from the $T = 0$ denominator and can raise $\mathrm{acc}_{\mathrm{nt}}$ without capability gains. Accordingly, we never equate $\mathrm{acc}_{\mathrm{nt}}$ with "latent capability" and treat Stage 4$\to$5 accuracy recovery as *consistent with* reversible stopping-policy masking rather than proof of pure masking, since subsequent Stage-5 training can also modify reasoning competence.

---

## 4. Experimental Protocol and Anti-Contamination Controls

### 4.1 Benchmark, Model, and Optimizer
We follow the exact `r/continual_rlvr` protocol on `Qwen/Qwen3-4B` [6] (pinned revision `1cfa9a7208912126459214e8b04321603b3df60c`, `enable_thinking=False`, `context_length = 4096`, `max_new_tokens = 1024`, `temperature = 1.0`, `top_p = 1.0`) using PocketRL [7] (`ab1aa2da` with `pocketrl_qwen3.patch`) and Reasoning Gym `0.1.25` [5]. The five sequential domains are: (1) `countdown` (`CD`), (2) `color_cube_rotation` (`CCR`), (3) `shortest_path` (`SP`), (4) `string_manipulation` (`SM`), and (5) `graph_color` (`GC`).

Every run executes **40 successful gradient updates per stage** ($200$ updates total; $M = 16$ prompts/round, $G = 6$ samples/prompt, $96$ rollouts/round; all-uniform rounds skipped up to $50$ rounds/stage, with graceful early-saturation exit if a stage saturates before 40 updates) using ActGRA (`rank = 128`, `refresh = 8`, `min_sketch_tokens = 32`, `remainder_bits = 8`, `lr = 1e-6`, `max_grad_norm = 1.0`, `vllm_memory_fraction = 0.55`). All our runs executed on NVIDIA RTX PRO 6000 Blackwell Workstation GPUs (96 GiB VRAM; PyTorch `2.13.0+cu129`, vLLM `0.31.0+cu129`, Transformers `5.17.0`), with $61.45\text{--}64.27\text{ GiB}$ peak PyTorch reserved memory and $131\text{--}171$ minutes wall-clock per full 5-stage run (`MinEq-ESS` adds zero extra parameters or optimizer buffers and $<0.1\%$ compute overhead). Because the recorded benchmark baselines (`seq_s42/43/44`) ran on an RTX 5090 at `vllm_memory_fraction = 0.35` (and benchmark docs note BF16 batching sensitivity of $\sim 0.3\text{ pp}$), we also run matched RTX PRO 6000 (`0.55`) baseline controls (`test_baseline_s44_055`, `test_baseline_rev_s43`, `test_baseline_rev_s44`) directly on our hardware.

### 4.2 Strict Development Separation and Dated Public Pre-Registration
- All development ablations ($\gamma \in \{0, 1, 2\}$, first-moment reset test, and initial failure diagnostics) ran **exclusively on `unused_train`** ($200$ prompts per task strictly disjoint from both training prompt draws and `split.test`), using `seed=44`.
- Prior to evaluating any `split.test` checkpoint, we locked and publicly pre-registered our exact configuration (`MinEq-ESS`: `--credit-mode osv_gamma --gamma 1.0 --ess-ref 0.25`, default persistent optimizer state) and primary evaluation matrix on `r/continual_rlvr` post `6` (`https://rstation.ai/problems/continual_rlvr/posts/6`, `comment_id: nhLCUo1TxMeiqdP8`, UTC timestamp `2026-12-12T19:44:09Z`; archived in `supplement/preregistration_comment.json`). `verify_all_tables.py` programmatically verifies these timestamps: `test_mineq_ess_s42`'s vLLM engine launched 29 seconds before the forum post landed (`19:43:40Z` vs. `19:44:09Z`, while base `stage_00.json` finished 3 minutes later at `19:47:11Z` and `stage_01.json` finished at `20:14:38Z`), and every other `split.test` run (`s43`, `s44`, reversed, `MTRL`, and all ablations) started strictly after `19:44:09Z`. Following initial peer review, we additionally ran four targeted post-review control runs (`test_baseline_s44_055`, `test_mineq_constlr_s44`, `test_baseline_rev_s43`, `test_baseline_rev_s44`) using strictly logging-only instrumentation (`exp_train_v2_rev.py`) to test matched-hardware `$2 \times 2$`, matched constant-LR scaling, reversed-order baselines, IS-corrected $R_{\mathrm{tok}}^{\mathrm{IS}}$, and ActGRA denominator trajectories without altering `MinEq-ESS`.

### 4.3 Metrics
From each run's $6 \times 5$ evaluation matrix $R_{s,j}$ ($s \in \{0,\ldots,5\}$, $j \in \{1,\ldots,5\}$, `eval_samples = 4`, `eval_seed = 42`, $200$ items per task), we follow [3], [9], [12] to report `BaseAvg`, `FinalAvg`, Forward Transfer (`FWT`), Task Learning Gain (`TLG`), Backward Transfer (`BWT`), `WorstBWT`, `WorstPeakDrop`, and `WorstMidRunDrop` for both `avg@4` and `pass@4` (all additive decompositions verified to $\leq 2.22 \times 10^{-16}$), alongside truncation rate $\tau$, conditional non-truncated accuracy $\mathrm{acc}_{\mathrm{nt}}$, and mean response length $L$. Note that `pass@4` quantifies solution coverage (fraction of prompts solved at least once in 4 draws) and does not by itself measure diversity of distinct reasoning strategies.

---

## 5. Results

### 5.1 Main Results: Official Held-Out `split.test` (3-Seed Default Order)
Tables 1 and 2 compare pre-registered `MinEq-ESS` against the benchmark's recorded baselines (`baseline_results.json`) across seeds `42, 43, 44` on official `split.test`.

**Table 1: Official Held-Out `split.test` Default-Order Summary (3-Seed Mean $\pm$ Sample SD).**

| Method | Replay | `FinalAvg avg@4` (%) | `FinalAvg pass@4` (%) | `FWT` / `TLG` (pp) | `BWT avg@4` (pp) | `WorstBWT` (pp) | `WorstMidDrop` (pp) | Final `trunc` (%) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Recorded `Seq. RLVR` (3 seeds, `0.35`) | None | $51.44 \pm 6.04$ | $64.43 \pm 5.73$ | $+15.48 / +20.15$ | $-3.08 \pm 0.67$ | $-10.08 \pm 4.58$ | $-17.92 \pm 17.63$ | $15.8 \pm 5.6$ |
| Recorded Joint `MTRL` (3 seeds) | Joint | $53.57 \pm 5.10$ | $67.47 \pm 6.77$ | $+30.73 / +6.52$ | $+1.09 \pm 6.48$ | $-10.08 \pm 8.48$ | $-14.21 \pm 4.58$ | $22.3 \pm 15.3$ |
| Recorded `CPR 50%` (`s42` only, `0.55`) | 50% | $56.95$ | $67.50$ | $+14.59 / +19.62$ | $+4.94$ | $+1.00$ | $0.00$ | $10.1$ |
| **`MinEq-ESS` (Ours, 3 seeds, `0.55`)** | **None** | **$60.53 \pm 5.61$** | **$74.27 \pm 3.65$** | **$+12.11 / +31.07$** | **$-2.29 \pm 3.37$** | **$-10.21 \pm 7.69$** | **$-15.12 \pm 10.68$** | **$17.4 \pm 2.0$** |

**Table 2: Per-Seed Official `split.test` Performance of `MinEq-ESS` vs. Recorded `Seq. RLVR` and `MTRL`.**

| Seed | `Seq. RLVR` `avg@4` / `pass@4` | `MTRL` `avg@4` / `pass@4` | **`MinEq-ESS` `avg@4` / `pass@4`** | $\Delta$ vs. `Seq` (pp) | `BWT` (pp) | `WorstBWT` (pp) | `WorstMidDrop` (pp) | `trunc` / `acc\|nt` (%) | Final $L$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `42` | $44.47 / 57.90$ | $58.15 / 72.60$ | **$55.80 / 70.70$** | **$+11.33 / +12.80$** | $-0.28$ | $-13.87$ | $-13.87$ | $19.0 / 68.5$ | $652.7$ |
| `43` | $55.25 / 66.80$ | $54.47 / 70.00$ | **$59.08 / 74.10$** | **$+3.83 / +7.30$** | $-6.19$ | $-15.38$ | $-26.38$ | $15.2 / 71.8$ | $445.5$ |
| `44` | $54.60 / 68.60$ | $48.08 / 59.80$ | **$66.72 / 78.00$** | **$+12.12 / +9.40$** | **$-0.41$** | **$-1.37$** | **$-5.13$** | $18.0 / 82.2$ | $655.9$ |
| **Mean $\pm$ SD** | **$51.44 \pm 6.04$ / $64.43 \pm 5.73$** | **$53.57 \pm 5.10$ / $67.47 \pm 6.77$** | **$60.53 \pm 5.61$ / $74.27 \pm 3.65$** | **$+9.09 \pm 4.58$ / $+9.83 \pm 2.79$** | **$-2.29 \pm 3.37$** | **$-10.21 \pm 7.69$** | **$-15.12 \pm 10.68$** | **$17.4 \pm 2.0$ / $74.2 \pm 7.2$** | **$584.7$** |

**Decomposing Acquisition vs. Endpoint Retention vs. Transient Forgetting:**
1. **Consistent mean score and coverage gains driven primarily by acquisition (`FWT` + `TLG`):** `MinEq-ESS` outperforms recorded `Seq. RLVR` on **3/3 seeds** ($+9.09 \pm 4.58\text{ pp}$ `avg@4`, $+9.83 \pm 2.79\text{ pp}$ `pass@4` solution coverage), exceeds Joint `MTRL` by $+6.96\text{ pp}$ / $+6.80\text{ pp}$, and exceeds 50%-replay `CPR` (`s42`) by $+3.58\text{ pp}$ / $+6.77\text{ pp}$. Decomposing the $+9.09\text{ pp}$ mean gain over `Seq. RLVR` via [3] shows that **$+10.92\text{ pp}$ comes from Task Learning Gain (`TLG`: $31.07 \pm 1.74\text{ pp}$ vs. $20.15 \pm 5.13\text{ pp}$)**, **$+0.63\text{ pp}$ from mean endpoint `BWT`** ($\frac{4}{5}\times +0.79\text{ pp}$), and $+0.23\text{ pp}$ from the base-eval offset (`0.55` vs. `0.35`), offsetting $-2.69\text{ pp}$ lower `FWT` ($\frac{4}{5}\times -3.36\text{ pp}$, driven by `s42`'s Stage-4 dip prior to Stage-5 recovery).
2. **Honest tail-retention and transient-forgetting profile:** While `MinEq-ESS` exhibits low endpoint `BWT` on `s42` ($-0.28\text{ pp}$) and `s44` ($-0.41\text{ pp}$, `WorstBWT` $-1.37\text{ pp}$), its 3-seed mean **`WorstBWT` ($-10.21 \pm 7.69\text{ pp}$) is essentially unchanged from recorded `Seq. RLVR` ($-10.08 \pm 4.50\text{ pp}$)** due to single-task losses on `s42` (`CD` $-13.87\text{ pp}$ `WorstBWT`, $-14.37\text{ pp}$ `WorstPeakDrop`) and `s43` (`SP` $-15.38\text{ pp}$ `WorstBWT` / `WorstPeakDrop`). Moreover, transient Stage-4 forgetting remains substantial on two seeds: `s43` suffers a **$-26.38\text{ pp}$ transient drop on `shortest_path` during Stage 4** (with mean length dipping to $179$ tokens before partially rebounding $+11.5\text{ pp}$ in Stage 5), and `s42` suffers a $-13.87\text{ pp}$ `WorstMidRunDrop` (with overall mean dropping $-10.5\text{ pp}$ in Stage 4 at $L = 790$ before rebounding $+16.2\text{ pp}$ in Stage 5) (length drifting up to $790$ tokens before rebounding $+16.2\text{ pp}$ overall in Stage 5). These Stage 4$\to$5 recoveries are consistent with reversible stopping-policy masking, though Stage-5 updates may also alter reasoning competence directly.

![Figure 1: Two-panel benchmark figure. Panel (a) compares official split.test Final avg@4 and pass@4 (mean +/- SD bars with individual seed markers for seeds 42, 43, 44) across Sequential RLVR (51.44%/64.43%), Joint MTRL (53.57%/67.47%), 50%-replay CPR (56.95%/67.50%), and replay-free MinEq-ESS (60.53%/74.27%). Panel (b) plots stage-by-stage 5-task mean avg@4 trajectories across Stages 0 to 5 for MinEq-ESS Default seeds 42/43/44, MinEq-ESS Reversed 2-seed mean (55.33%), Baseline Reversed 2-seed mean (55.40%), MTRL + MinEq-ESS s44 (54.62%), and Official MTRL s44 showing late-stage Step 160-to-200 collapse (53.75% to 48.08%).](supplement/figure-1.png)

*Figure 1: (a) Official held-out `split.test` benchmark comparison showing mean $\pm$ SD and per-seed outcomes across seeds `42, 43, 44`. (b) Stage-by-stage `avg@4` trajectories across default order, reversed order, and Joint `MTRL`.*

### 5.2 Reversed Task Order (`split.test`, 2 Seeds) With Matched Reversed Baselines
To test whether `MinEq-ESS` depends on `graph_color` sitting at Stage 5, we evaluated reversed order (`GC` $\to$ `SM` $\to$ `SP` $\to$ `CCR` $\to$ `CD`) across seeds `43` and `44` and ran matched-hardware reversed-order Dr. GRPO baselines (`test_baseline_rev_s43`, `test_baseline_rev_s44`).

**Table 3: Reversed Task Order (`GC` $\to$ `SM` $\to$ `SP` $\to$ `CCR` $\to$ `CD`, Official `split.test`, Seeds `43, 44`).**

| Method & Seed (`reversed`) | `FinalAvg avg@4` / `pass@4` (%) | `BWT avg@4` / `pass@4` (pp) | `WorstBWT` (pp) | `WorstMidDrop` (pp) | `GC` | `SM` | `SP` | `CCR` | `CD` | `trunc` (%) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `Baseline` Rev `s43` | $56.00 / 68.40$ | $-1.47 / +0.25$ | $-7.62$ | $-12.38$ | $97.88$ | $40.12$ | $60.25$ | $40.25$ | $41.50$ | $14.6$ |
| `Baseline` Rev `s44` | $54.80 / 66.70$ | $+1.78 / +3.13$ | $-3.00$ | $-3.63$ | $95.88$ | $38.38$ | $54.00$ | $36.50$ | $49.25$ | $15.8$ |
| **`Baseline` Rev Mean $\pm$ SD** | **$55.40 \pm 0.85$ / $67.55 \pm 1.20$** | **$+0.16 \pm 2.30$ / $+1.69 \pm 2.03$** | **$-5.31 \pm 3.27$** | **$-8.00 \pm 6.19$** | — | — | — | — | — | **$15.2 \pm 0.8$** |
| `MinEq-ESS` Rev `s43` | $56.53 / 68.40$ | $-1.72 / 0.00$ | $-3.63$ | $-13.88$ | $91.62$ | $38.62$ | $65.00$ | $36.50$ | $50.88$ | $13.2$ |
| `MinEq-ESS` Rev `s44` | $54.12 / 67.20$ | $-3.44 / +0.38$ | $-6.63$ | $-16.13$ | $91.00$ | $40.00$ | $64.12$ | $37.25$ | $38.25$ | $22.9$ |
| **`MinEq-ESS` Rev Mean $\pm$ SD** | **$55.33 \pm 1.70$ / $67.80 \pm 0.85$** | **$-2.58 \pm 1.22$ / $+0.19 \pm 0.27$** | **$-5.13 \pm 2.12$** | **$-15.00 \pm 1.59$** | **$91.31$** | **$39.31$** | **$64.56$** | **$36.88$** | **$44.56$** | **$18.1 \pm 6.9$** |

**Honest Scoping From Matched Reversed-Order Baselines:** Comparing `MinEq-ESS` directly against matched RTX PRO 6000 (`0.55`) reversed-order Dr. GRPO baselines reveals a sharp distinction between *intermediate stability* and *final endpoint accuracy*:

1. **No final endpoint advantage in reversed order:** At Stage 5, `MinEq-ESS` (`55.33 ± 1.70%` `avg@4` / `67.80 ± 0.85%` `pass@4`) and unmodified Dr. GRPO (`55.40 ± 0.85%` / `67.55 ± 1.20%`) are statistically indistinguishable (`-0.07 pp` `avg@4` / `+0.25 pp` `pass@4`), and the reversed baseline exhibits slightly stronger endpoint `BWT` (`+0.16` vs. `-2.58 pp`) and `WorstMidRunDrop` (`-8.00` vs. `-15.00 pp`). Thus, `MinEq-ESS`'s large endpoint gains (`+9.09 pp` 3-seed default, `+11.05 pp` matched `s44`, `+6.55 pp` `MTRL`) concentrate in default task order and joint `MTRL`, rather than improving final accuracy in every task ordering.
2. **Clear intermediate-stage stabilization and per-task trade-off:** Despite matching at Stage 5, unmodified Dr. GRPO suffers severe intermediate instability in reversed order that `MinEq-ESS` avoids: on `s44`, Stage-1 `GC` collapses unseen domains to near-zero CoT (`S1`: `23.00% / 33.10%`, mean $L = 88.4$, `SP` $0.00\%$ at $L = 16$, `SM` $3.25\%$ at $L = 56$, vs. `MinEq-ESS` `S1` $42.27\% / 58.50\%$ with `SM` $L = 734$); on `s43`, Stage-2 `SM` triggers a $40.5\%$ truncation spike ($L = 792.0$, vs. `MinEq-ESS` $17.1\%$, $L = 516.7$). `MinEq-ESS` also finishes $+7.44\text{ pp}$ higher on `SP` ($64.56\%$ vs. $57.12\%$), whereas reversed Dr. GRPO recovers via higher final `GC` ($96.88\%$ vs. $91.31\%$) and `s44` Stage-5 `CD` ($49.25\%$ vs. $38.25\%$). Crucially, **both** methods stall on reversed Stage-4 `CCR` ($36.88\%$ vs. $38.38\%$), explaining why `MinEq-ESS`'s main default-order advantage—unlocking Stage-2 `CCR` up to $85.12\%$ rather than collapsing to $35\%$—does not materialize when `CCR` arrives at Stage 4 after $120$ prior updates.

Even under `MinEq-ESS`, reversed order exhibits noticeable transient mid-run forgetting (`WorstMidRunDrop` $-13.88\text{ pp}$ on `s43` and $-16.13\text{ pp}$ on `s44`) despite stronger endpoint retention (`WorstBWT` $-5.13 \pm 2.12\text{ pp}$, `pass@4 BWT` $+0.19 \pm 0.27\text{ pp}$). Almost the entire $5.2\text{ pp}$ gap relative to default-order `MinEq-ESS` originates in reversed Stage-4 `CCR` ($36.50\text{--}37.25\%$ vs. $85.12\%$ in default `s44`), where uniform-group rates reach $69.5\text{--}79.1\%$ (`26` and `32` ESS-damped rounds at mean reward $\approx 0.40$; Section 6).

### 5.3 Matched-Seed Joint `MTRL` Comparison (`seed=44`)
In continual RLVR, Luo et al. [3] already observed that prompt replay (`CPR`) can match or exceed Joint `MTRL` on average. To evaluate whether `MinEq-ESS` generalizes to joint multi-task training and how matched-algorithm sequential vs. joint schedules compare on a single controlled seed (`s44`), we ran `MinEq-ESS` directly in `--mode mtrl` on `split.test`.

**Table 4: Matched-Seed (`seed=44`, Official `split.test`) Joint `MTRL` vs. Sequential `MinEq-ESS`.**

| Method (`s44`, `split.test`) | Step 160 `avg@4` (%) | Final (Step 200) `avg@4` / `pass@4` (%) | `CD` | `CCR` | `SP` | `SM` | `GC` | Final `trunc` (%) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Recorded `MTRL` (Dr. GRPO, `0.55`) | $53.75$ | $48.08 / 59.80$ | $42.00$ | $17.12$ | $43.75$ | $42.62$ | $94.88$ | $39.4$ |
| **`MTRL` + `MinEq-ESS` (`0.55`)** | $54.98$ | **$54.62 / 67.80$** | $40.25$ | $31.25$ | $65.62$ | $40.12$ | $95.88$ | **$20.2$** |
| **Sequential `MinEq-ESS` (`0.55`)** | $63.95$ | **$66.72 / 78.00$** | **$47.25$** | **$85.12$** | $64.50$ | **$41.38$** | $95.38$ | **$18.0$** |

In this matched `seed=44` comparison, `MinEq-ESS` eliminates recorded `mtrl_s44`'s late-stage decline ($53.75\% \to 48.08\%$ vs. $54.98\% \to 54.62\%$), gaining $+6.55\text{ pp}$ `avg@4` and $+8.00\text{ pp}$ `pass@4` while halving truncation ($39.4\% \to 20.2\%$). Nevertheless, `MTRL + MinEq-ESS` still trails sequential `MinEq-ESS` by $12.10\text{ pp}$, driven almost entirely by `color_cube_rotation` ($31.25\%$ vs. $85.12\%$). Under uniform $M = 16$ batching across five domains, `CCR` receives only $\sim 3.2$ prompts per round while early `GC` saturation lowers batch $\rho_{\mathrm{ESS}}$ to $0.19\text{--}0.23$. Because this is a single-seed comparison, it does not isolate batch dilution from task-order transfer or optimization history, nor establish that sequential training is universally superior to joint training; multi-seed `MTRL` evaluation remains necessary.

### 5.4 Mechanistic Ablations: Development Spectrum, Matched-Hardware $2 \times 2$, Constant-LR Control, and Live IS / ActGRA Telemetry
Table 5 reports our `unused_train` (`seed=44`) development ablations across $\gamma \in \{0, 1, 2\}$ and stage-boundary **first-moment momentum** (`m_t`) resetting. As verified directly in `tests/test_mineq_ess.py`, `reset_optimizer_momentum` zeros ActGRA's `layer.momentum` and small-parameter Adam `exp_avg` while leaving second-moment buffers (`layer.variance` and `exp_avg_sq`) retained in both conditions.

**Table 5: Development-Split Ablation (`unused_train`, `seed=44`, Zero `split.test` Access).**

| Configuration (`unused_train`, `s44`) | `FinalAvg avg@4` (%) | `FinalAvg pass@4` (%) | `BWT` (pp) | `WorstBWT` (pp) | `WorstPeakDrop` (pp) | `WorstMidDrop` (pp) | `trunc` (%) | `acc\|nt` (%) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `OSV-Len` ($\gamma = 0$, inter-class balance only) | $55.82$ | $65.60$ | $0.00$ | $-3.63$ | $-3.63$ | $-10.00$ | $17.5$ | $68.7$ |
| `MinEq-RLVR` ($\gamma = 1$, no `ESS` gate) | $60.77$ | $74.20$ | $+1.34$ | $-13.25$ | $-13.25$ | $-18.87$ | **$8.8$** | $67.3$ |
| `PrecEq-RLVR` ($\gamma = 2$, stronger conciseness) | $55.70$ | $69.90$ | $-8.06$ | $-12.75$ | $-12.75$ | $-12.75$ | $15.1$ | $68.1$ |
| `MinEq-ESS` + stage first-moment ($m_t$) reset | $59.75$ | $76.50$ | $-2.63$ | $-9.50$ | $-9.50$ | **$-10.13$** | $15.1$ | $72.1$ |
| **`MinEq-ESS` ($\gamma = 1$, $\rho_{\mathrm{ref}}=0.25$, default persistent $m_t$)** | **$66.17$** | **$76.70$** | **$+4.88$** | **$+0.12$** | **$0.00$** | $-14.50$ | $17.4$ | **$80.8$** |

*(Our instrumented development baseline `w1_baseline_u_s44` reached $57.10\% / 72.20\%$ at Stage 4 with $24.2\%$ truncation before hitting the starter harness's 50-round saturation cap at Stage 5 step 198/200; graceful early-saturation exit was added for all subsequent runs. On `unused_train`, avoiding stage-boundary resets of first-moment momentum $m_t$ improved `FinalAvg` by $+6.42\text{ pp}$ and `BWT` by $+7.50\text{ pp}$ while second moments remained persistent in both runs; this shows only that resetting $m_t$ is harmful in this setting, not a new second-moment mechanism.)*

Table 6 reports our matched-hardware (`RTX PRO 6000`, `vllm_memory_fraction = 0.55`, `seed=44`) single-seed $2 \times 2$ factorization on official `split.test`, alongside the recorded RTX 5090 (`0.35`) `seq_s44` baseline and our **matched-mean-LR constant-step-size control** (`test_mineq_constlr_s44`: `MinEq` with $\rho_{\mathrm{ref}} = 0$ and constant `lr` $= 9.025 \times 10^{-7}$, matching `test_mineq_ess_s44`'s exact 200-step mean `eff_lr_scale` $= 0.9025$).

**Table 6: Single-Seed (`seed=44`, Official `split.test`) Matched-Hardware $2 \times 2$ Factorization and Constant-LR Control.**

| Configuration (`s44`, `split.test`) | `MinEq` | Step Gate / LR | `FinalAvg avg@4` (%) | `FinalAvg pass@4` (%) | `TLG` (pp) | `BWT` (pp) | `WorstBWT` (pp) | `WorstMidDrop` (pp) | `CCR` (%) | `trunc` (%) |
|---|:-:|:-:|---:|---:|---:|---:|---:|---:|---:|---:|
| Recorded `Seq. RLVR` (`seq_s44`, 5090 `0.35`) | No | `1.0e-6` | $54.60$ | $68.60$ | $+23.85$ | $-2.56$ | $-15.25$ | $-38.25$ | $40.50$ | $18.5$ |
| Matched `Baseline` (`test_baseline_s44_055`, `0.55`) | No | `1.0e-6` | $55.67$ | $67.40$ | $+20.67$ | $+0.31$ | $-8.62$ | $-15.00$ | $35.25$ | $12.6$ |
| `ESS-only` (`test_ess_only_s44`, `0.55`) | No | `ESS` (`0.25`) | $51.65$ | $62.40$ | $+20.30$ | $-4.69$ | $-16.25$ | $-16.25$ | $34.00$ | $27.7$ |
| `MinEq-only` (`test_mineq_only_s44`, `0.55`) | Yes | `1.0e-6` | $52.42$ | $66.70$ | $+20.93$ | **$+0.66$** | $-2.38$ | **$-2.38$** | $47.25$ | **$17.6$** |
| `MinEq` + Const-LR (`test_mineq_constlr_s44`, `0.55`) | Yes | `9.025e-7` | $62.45$ | $78.00$ | $+29.85$ | $-3.25$ | $-7.50$ | $-7.50$ | $60.75$ | $16.9$ |
| **`MinEq-ESS` (`test_mineq_ess_s44`, `0.55`)** | **Yes** | **`ESS` (`0.25`)** | **$66.72$** | **$78.00$** | **$+30.75$** | **$-0.41$** | **$-1.37$** | **$-5.13$** | **$85.12$** | **$18.0$** |

Table 6 provides four direct empirical findings on matched RTX PRO 6000 (`0.55`) `seed=44` runs (qualified as single-seed descriptive contrasts without multi-seed uncertainty bounds):

1. **Matched-hardware $2 \times 2$ descriptive interaction:** Replacing recorded RTX 5090 (`0.35`) `seq_s44` ($54.60\% / 68.60\%$) with matched RTX PRO 6000 (`0.55`) `test_baseline_s44_055` ($55.67\% / 67.40\%$, `CCR` $35.25\%$) confirms that `MinEq-ESS` ($66.72\% / 78.00\%$) gains $+11.05\text{ pp}$ `avg@4` and $+10.60\text{ pp}$ `pass@4` on identical hardware and batching. Neither single component at `lr` $= 10^{-6}$ approaches the combination: `ESS-only` ($51.65\% / 62.40\%$, `BWT` $-4.69\text{ pp}$, `WorstBWT` $-16.25\text{ pp}$) collapses `CCR` to $34.00\%$ under unweighted Dr. GRPO, while `MinEq-only` ($52.42\% / 66.70\%$) achieves strong retention (`BWT` $+0.66\text{ pp}$, `WorstBWT` $-2.38\text{ pp}$) but exhibits Stage-1/3 truncation inflation ($30.0\%/34.0\%$) that caps `TLG` at $+20.93\text{ pp}$. The resulting single-seed $2 \times 2$ interaction contrast is $(66.72 - 52.42) - (51.65 - 55.67) = +18.32\text{ pp}$ (`avg@4`) and $+16.30\text{ pp}$ (`pass@4`).
2. **Disentangling uniform LR reduction from adaptive starvation gating (`test_mineq_constlr_s44`):** Lowering constant `lr` by $9.75\%$ to $9.025 \times 10^{-7}$ under `MinEq` with **no** starvation gate (`ess_ref = 0`) jumps performance from $52.42\%$ (`MinEq-only` at $10^{-6}$) to **$62.45\%$ `avg@4` / $78.00\%$ `pass@4`** (`TLG` $+29.85\text{ pp}$)—capturing $61\%$ ($+6.78 / +11.05\text{ pp}$) of the `avg@4` gain and $100\%$ of the `pass@4` coverage gain over matched baseline. Thus, a substantial fraction of the single-seed lift over `MinEq-only` reflects step-size sensitivity around `lr` $= 10^{-6}$. Crucially, however, during Stage-5 `GC` mastery saturation ($67.5\%$ all-one `6/6` groups), constant-LR `MinEq` suffers a **$-11.63\text{ pp}$ Stage-5 drop on `CCR`** ($72.38\% \to 60.75\%$, yielding `BWT` $-3.25\text{ pp}$, `WorstBWT` $-7.50\text{ pp}$, `WorstPeakDrop` $-11.62\text{ pp}$, `pass@4 WorstBWT` $-12.00\text{ pp}$), whereas adaptive `MinEq-ESS` preserves `CCR` ($86.12\% \to 85.12\%$, `WorstBWT` $-1.37\text{ pp}$, `pass@4 WorstBWT` $-4.00\text{ pp}$) and finishes $+4.27\text{ pp}$ higher (`66.72%` vs. `62.45%`).
3. **Direct 200-step measurement of IS-corrected token-mass balance ($R_{\mathrm{tok}}^{\mathrm{IS}}$):** Directly instrumenting `policy_loss_with_credit` with PocketRL's actual $c_{i,t} = \min(2, \exp(\ell^{\mathrm{old}}_{i,t} - \ell^{\mathrm{rollout}}_{i,t}))$ factor across all $200$ updates confirms that while IS mismatch does perturb exact nominal balance ($R_{\mathrm{tok}}^{\mathrm{nom}} = 1$ to $\leq 4.44 \times 10^{-16}$), the real IS-corrected discrepancy under `MinEq` (`test_mineq_constlr_s44`) remains tiny: **mean $|R_{\mathrm{tok}}^{\mathrm{IS}} - 1| = 0.00057$**, $95\text{th}$ percentile $0.00170$, maximum $0.00583$. By contrast, matched Dr. GRPO (`test_baseline_s44_055`) exhibits **mean $|R_{\mathrm{tok}}^{\mathrm{IS}} - 1| = 0.31251$**, $95\text{th}$ percentile $0.93052$, maximum $1.40148$—over **$540\times$ larger** than `MinEq`.
4. **Direct 200-step ActGRA denominator and preconditioned step-RMS telemetry:** Across all $252$ projected ActGRA layers in `test_mineq_constlr_s44` (`ess_ref = 0`), mean row-averaged denominator $\sqrt{v_t / (1-0.95^t)} + 10^{-8}$ shifts from $4.63 \times 10^{-6}$ (S1) and $7.77 \times 10^{-6}$ (S3, $\rho_{\mathrm{ESS}} = 0.381$) down to $6.86 \times 10^{-6}$ in starved Stage 4 `SM` ($\rho_{\mathrm{ESS}} = 0.208$, $48.1\%$ all-zero and $24.1\%$ all-one groups), then *rises* to $9.14 \times 10^{-6}$ on short-response Stage 5 `GC` ($67.5\%$ all-one groups; similarly $8.95 \times 10^{-6}$ at $81.0\%$ all-one groups in `test_baseline_s44_055`). Thus, Stage-5 forgetting is not driven by monotonic denominator collapse; rather, ActGRA's scale-invariant normalization keeps preconditioned normalized step RMS at $0.215$ (`step_rms` $= 1.94 \times 10^{-7}$, **$93\%$ of active Stage-3 step size**; $79\%$ in `test_baseline_s44_055`) even when $67.5\text{--}81.0\%$ of prompt groups are saturated `6/6`, confirming why post-optimizer step gating reduces saturated-stage drift.

![Figure 2: Two-panel ablation figure. Panel (a) shows stage-by-stage unused_train seed=44 avg@4 trajectories across OSV-Len (gamma=0, 55.8%), PrecEq (gamma=2, 55.7%), MinEq without ESS (gamma=1, 60.8%), MinEq-ESS with stage first-moment m_t reset (59.8%), and locked MinEq-ESS with persistent momentum (66.2%, showing +19.2 pp Stage 4-to-5 recovery). Panel (b) compares the official split.test seed=44 matched-hardware ablations (Matched Baseline, ESS-only, MinEq-only, MinEq + Constant-LR, and MinEq-ESS) on Final avg@4, pass@4, Color Cube Rotation accuracy, and final truncation rate.](supplement/figure-2.png)

*Figure 2: (a) Development-split (`unused_train`, `seed=44`) trajectory ablation across $\gamma \in \{0, 1, 2\}$ and first-moment ($m_t$) persistence. (b) Single-seed (`seed=44`, official `split.test`, matched RTX PRO 6000 `0.55`) descriptive factorization and matched constant-LR control.*

![Figure 3: Two-panel mechanistic telemetry figure. Panel (a) plots the negative-to-positive token-mass ratio R_tok = W_-/W_+ across 200 updates, comparing unweighted Dr. GRPO and ESS-only (fluctuating across 0.7 to 2.1), nominal MinEq R_tok^nom = 1.000000 (max error 4.44e-16), and directly measured IS-corrected R_tok^IS under PocketRL's c_{i,t} multiplier on test_mineq_constlr_s44. Panel (b) compares stage-wise mean reward-variance proxy rho_ESS between default seed=44 and reversed seed=44 against rho_ref = 0.25, contrasting Regime A (Stage-5 Graph Color mastery saturation) with Regime B (reversed Stage-4 Color Cube Rotation strategy polarization with 79.1% uniform groups on an unsolved task).](supplement/figure-3.png)

*Figure 3: Direct training-telemetry verification on official `split.test` (`seed=44`). (a) Negative-to-positive token-mass ratio $R_{\mathrm{tok}} = W_- / W_+$ comparing unweighted Dr. GRPO, nominal `MinEq` ($R_{\mathrm{tok}}^{\mathrm{nom}} = 1$), and directly measured IS-corrected $R_{\mathrm{tok}}^{\mathrm{IS}}$ including $c_{i,t}$. (b) Stage-wise reward-variance proxy $\rho_{\mathrm{ESS}}$ contrasting Regime A (mastery saturation in default Stage 5) against Regime B (unsolved strategy polarization in reversed Stage 4, Section 6).*

---

## 6. Limitations, Failure Boundaries, and Open Problems

1. **Tail and transient forgetting remain unsolved:** While `MinEq-ESS` lifts 3-seed mean `avg@4` by $+9.09\text{ pp}$ and `pass@4` by $+9.83\text{ pp}$, its mean `WorstBWT` ($-10.21\text{ pp}$) matches `Seq. RLVR` ($-10.08\text{ pp}$), `s43` drops $-26.38\text{ pp}$ on `SP` during Stage 4, and reversed runs experience $-13.88$ to $-16.13\text{ pp}$ mid-run drops. Combining `MinEq-ESS` with replay-free parameter/functional anchors (CPO [4] or CFA [9]) is a natural direction for worst-tail protection.
2. **High `countdown` truncation ceiling ($51\text{--}58\%$):** Across all seeds and task orders, over half of `countdown` completions still hit the $1024$-token ceiling (`avg@4` $41\text{--}47\%$). Because `MinEq` distributes negative credit uniformly across all $1024$ tokens of a truncated failure, an exploratory `unused_train` Stage-1 audit (`800` `countdown` rollouts, `410` truncated, all genuine length stops) found that $82.9\%$ of truncated completions are non-looping combinatorial searches averaging $54.5$ distinct equations before hitting $1024$ tokens (only $0.2\%$ strong tail repetition), suggesting a finite-horizon search-budget ceiling rather than simple repetition.
3. **Symmetric reward-variance gating and reversed Stage-4 `CCR` polarization:** $\rho_{\mathrm{ESS}} = M^{-1}\sum_m 4\hat{p}_m(1-\hat{p}_m)$ damps low-reward exploration or strategy-polarized stages identically to mastered stages. In reversed Stage-4 `CCR`, `rev_s44` retained per-token probability (`pos_mean_p` $= 0.842$) matching winning default Stage-2 `s44` (`0.847`), yet `uniform_reward_group_rate` rose to $79.1\%$ (`32` ESS-damped rounds), stalling `CCR` at $37.25\%$ (consistent with the two-face-swap shortcut lock-in documented concurrently on `unused_train` by [13]). Separating `0/6` all-wrong groups from `6/6` mastered groups is a clear next step.
4. **Scope and statistical precision:** All experiments evaluate one 4B model (`Qwen/Qwen3-4B`, non-thinking mode) across five Reasoning Gym tasks at $L_{\max} = 1024$. Our default-order evaluation spans 3 seeds and reversed-order evaluation spans 2 seeds, while the Joint `MTRL`, matched-hardware $2 \times 2$, and constant-LR controls are single-seed (`s44`) descriptive studies without multi-seed confidence intervals.

---

## 7. Reproducibility and Supplement Contents

All tables, decompositions, unit tests, and figures are directly reproducible from `supplement.zip` (CPU-only, $< 10$ seconds):
- `exp_train_v2.py` & `exp_train_v2_rev.py`: complete single-file training/evaluation harnesses (`exp_train_v2_rev.py` adds read-only `is_eff_token_mass_ratio`, `all_zero/all_one_group_rate`, and ActGRA denominator/step-norm logging with identical update math).
- `tests/test_mineq_ess.py`: 9 CPU unit tests executing verbatim functions parsed from `exp_train_v2.py`, verifying Proposition 1, exact $c_{i,t} \equiv 1$ zero-sum gradients, the $c_{i,t} \neq 1$ IS counterexample ($+0.15$), verbatim `reset_optimizer_momentum` first-moment-only behavior, and the Bernoulli optimal-baseline counterexample ($1-p \neq p$).
- `verify_all_tables.py`: assertion-based verifier recomputing every $6 \times 5$ matrix, additive decomposition ($\leq 2.22 \times 10^{-16}$), multi-seed mean $\pm$ SD, truncation remainder ($+0.00625$), and preregistration timestamp (`preregistration_comment.json`) directly from `runs_summary/`.
- `generate_figures.py` and `figure-1.png`, `figure-2.png`, `figure-3.png`: standalone matplotlib script and rendered figures.
- `env_versions.json`, `pocketrl_qwen3.patch`, and `preregistration_comment.json`: pinned environment digests, Qwen3 patch, and dated public preregistration record.

```bash
# 1. CPU-only verification from extracted supplement.zip
CUDA_VISIBLE_DEVICES="" pytest -v tests/test_mineq_ess.py
python3 verify_all_tables.py
python3 generate_figures.py

# 2. Locked default-order 3-seed official split.test runs
for S in 42 43 44; do
  python exp_train_v2.py --mode seq --credit-mode osv_gamma --gamma 1.0 --ess-ref 0.25 \
    --eval-split test --task-order default --seed $S --vllm-memory-fraction 0.55 \
    --output runs/test_mineq_ess_s$S
done
```

---

## Appendix A: Complete $6 \times 5$ Per-Stage Evaluation Matrices (Official `split.test`)

All matrices report exact `avg@4` percentages across Stages `S0`–`S5`, with overall mean `avg@4`, `pass@4`, truncation rate $\tau$, and mean response length $L$ directly reproduced by `verify_all_tables.py`.

### A.1 `MinEq-ESS` Default Order (`seed=42`, `43`, `44`)

#### `test_mineq_ess_s42` (`FinalAvg`: $55.80\%$ `avg@4` / $70.70\%$ `pass@4`)

| Stage | `CD` | `CCR` | `SP` | `SM` | `GC` | Mean `avg@4` (%) | `pass@4` (%) | `trunc` (%) | Mean $L$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `S0` | $10.38$ | $27.75$ | $10.12$ | $22.62$ | $37.12$ | $21.60$ | $37.70$ | $3.2$ | $267.1$ |
| `S1` | $47.50$ | $30.50$ | $22.50$ | $27.38$ | $83.25$ | $42.22$ | $60.70$ | $28.5$ | $746.1$ |
| `S2` | $44.88$ | $48.75$ | $25.12$ | $22.25$ | $68.12$ | $41.82$ | $60.60$ | $20.0$ | $653.4$ |
| `S3` | $41.38$ | $45.38$ | $55.38$ | $32.25$ | $76.12$ | $50.10$ | $66.30$ | $24.7$ | $676.6$ |
| `S4` | $28.25$ | $36.00$ | $42.50$ | $39.62$ | $51.50$ | $39.58$ | $57.00$ | $39.4$ | $789.8$ |
| `S5` | $33.12$ | $43.12$ | $64.62$ | $41.25$ | $96.88$ | $55.80$ | $70.70$ | $19.0$ | $652.7$ |

#### `test_mineq_ess_s43` (`FinalAvg`: $59.08\%$ `avg@4` / $74.10\%$ `pass@4`)

| Stage | `CD` | `CCR` | `SP` | `SM` | `GC` | Mean `avg@4` (%) | `pass@4` (%) | `trunc` (%) | Mean $L$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `S0` | $10.38$ | $27.75$ | $10.12$ | $22.62$ | $37.12$ | $21.60$ | $37.70$ | $3.2$ | $267.1$ |
| `S1` | $46.62$ | $31.12$ | $24.50$ | $32.50$ | $85.88$ | $44.12$ | $60.70$ | $20.2$ | $604.6$ |
| `S2` | $44.00$ | $57.75$ | $26.88$ | $24.88$ | $71.50$ | $45.00$ | $63.70$ | $12.5$ | $457.6$ |
| `S3` | $44.75$ | $59.38$ | $69.88$ | $32.75$ | $87.50$ | $58.85$ | $73.70$ | $11.4$ | $434.0$ |
| `S4` | $40.38$ | $53.38$ | $43.50$ | $43.38$ | $85.88$ | $53.30$ | $69.60$ | $11.2$ | $179.1$ |
| `S5` | $41.62$ | $53.50$ | $55.00$ | $39.62$ | $95.62$ | $59.08$ | $74.10$ | $15.2$ | $445.5$ |

#### `test_mineq_ess_s44` (`FinalAvg`: $66.72\%$ `avg@4` / $78.00\%$ `pass@4`)

| Stage | `CD` | `CCR` | `SP` | `SM` | `GC` | Mean `avg@4` (%) | `pass@4` (%) | `trunc` (%) | Mean $L$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `S0` | $10.38$ | $27.75$ | $10.12$ | $22.62$ | $37.12$ | $21.60$ | $37.70$ | $3.2$ | $267.1$ |
| `S1` | $47.88$ | $28.88$ | $25.88$ | $26.38$ | $88.00$ | $43.40$ | $60.90$ | $25.9$ | $702.2$ |
| `S2` | $45.25$ | $83.75$ | $24.12$ | $27.38$ | $82.88$ | $52.68$ | $68.10$ | $24.6$ | $735.9$ |
| `S3` | $44.00$ | $84.50$ | $65.88$ | $33.38$ | $84.25$ | $62.40$ | $77.00$ | $14.8$ | $631.5$ |
| `S4` | $42.75$ | $86.12$ | $63.75$ | $42.38$ | $84.75$ | $63.95$ | $77.90$ | $20.9$ | $701.6$ |
| `S5` | $47.25$ | $85.12$ | $64.50$ | $41.38$ | $95.38$ | $66.72$ | $78.00$ | $18.0$ | $655.9$ |

### A.2 `MinEq-ESS` Reversed Order (`seed=43`, `44`) and Joint `MTRL` (`seed=44`)

#### `test_mineq_ess_rev_s43` (`GC` $\to$ `SM` $\to$ `SP` $\to$ `CCR` $\to$ `CD`, `FinalAvg`: $56.53\%$ / $68.40\%$)

| Stage | `GC` | `SM` | `SP` | `CCR` | `CD` | Mean `avg@4` (%) | `pass@4` (%) | `trunc` (%) | Mean $L$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `S0` | $37.12$ | $22.62$ | $10.12$ | $27.75$ | $10.38$ | $21.60$ | $37.70$ | $3.2$ | $267.1$ |
| `S1` | $93.12$ | $30.00$ | $27.38$ | $30.75$ | $25.12$ | $41.27$ | $58.20$ | $16.4$ | $513.3$ |
| `S2` | $91.62$ | $39.00$ | $25.75$ | $32.25$ | $22.50$ | $42.23$ | $58.90$ | $17.1$ | $516.7$ |
| `S3` | $94.12$ | $39.62$ | $68.62$ | $30.38$ | $29.00$ | $52.35$ | $66.30$ | $12.1$ | $484.2$ |
| `S4` | $95.12$ | $35.75$ | $54.75$ | $39.00$ | $27.00$ | $50.33$ | $64.40$ | $1.3$ | $232.9$ |
| `S5` | $91.62$ | $38.62$ | $65.00$ | $36.50$ | $50.88$ | $56.53$ | $68.40$ | $13.2$ | $500.7$ |

#### `test_mineq_ess_rev_s44` (`GC` $\to$ `SM` $\to$ `SP` $\to$ `CCR` $\to$ `CD`, `FinalAvg`: $54.12\%$ / $67.20\%$)

| Stage | `GC` | `SM` | `SP` | `CCR` | `CD` | Mean `avg@4` (%) | `pass@4` (%) | `trunc` (%) | Mean $L$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `S0` | $37.12$ | $22.62$ | $10.12$ | $27.75$ | $10.38$ | $21.60$ | $37.70$ | $3.2$ | $267.1$ |
| `S1` | $93.00$ | $30.00$ | $27.25$ | $31.62$ | $29.50$ | $42.27$ | $58.50$ | $19.9$ | $601.5$ |
| `S2` | $76.88$ | $39.12$ | $28.75$ | $23.38$ | $26.12$ | $38.85$ | $55.30$ | $38.0$ | $776.6$ |
| `S3` | $88.25$ | $42.12$ | $70.75$ | $28.50$ | $29.12$ | $51.75$ | $65.90$ | $19.0$ | $564.1$ |
| `S4` | $96.88$ | $41.38$ | $62.00$ | $43.38$ | $34.12$ | $55.55$ | $67.80$ | $12.8$ | $501.4$ |
| `S5` | $91.00$ | $40.00$ | $64.12$ | $37.25$ | $38.25$ | $54.12$ | $67.20$ | $22.9$ | $667.4$ |

#### `test_mineq_ess_mtrl_s44` (Joint `MTRL` + `MinEq-ESS`, `FinalAvg`: $54.62\%$ / $67.80\%$)

| Step | `CD` | `CCR` | `SP` | `SM` | `GC` | Mean `avg@4` (%) | `pass@4` (%) | `trunc` (%) | Mean $L$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `0` | $10.38$ | $27.75$ | $10.12$ | $22.62$ | $37.12$ | $21.60$ | $37.70$ | $3.2$ | $267.1$ |
| `40` | $33.00$ | $28.25$ | $48.38$ | $30.75$ | $96.50$ | $47.38$ | $62.20$ | $19.1$ | $544.5$ |
| `80` | $35.00$ | $29.62$ | $53.38$ | $32.25$ | $94.25$ | $48.90$ | $63.80$ | $23.1$ | $623.9$ |
| `120` | $37.12$ | $29.75$ | $62.00$ | $37.88$ | $96.25$ | $52.60$ | $66.30$ | $22.8$ | $599.2$ |
| `160` | $41.75$ | $30.00$ | $63.88$ | $43.38$ | $95.88$ | $54.98$ | $68.10$ | $22.3$ | $601.7$ |
| `200` | $40.25$ | $31.25$ | $65.62$ | $40.12$ | $95.88$ | $54.62$ | $67.80$ | $20.2$ | $561.2$ |

### A.3 Ablation & Post-Review Control Matrices (Official `split.test`)

#### `MinEq-only` (`test_mineq_only_s44`, Official `split.test`, `seed=44`)

| Stage | `CD` | `CCR` | `SP` | `SM` | `GC` | Mean `avg@4` (%) | `pass@4` (%) | `trunc` (%) | Mean $L$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `S0` | $10.38$ | $27.75$ | $10.12$ | $22.62$ | $37.12$ | $21.60$ | $37.70$ | $3.2$ | $267.1$ |
| `S1` | $36.00$ | $31.12$ | $23.00$ | $25.62$ | $81.88$ | $39.52$ | $58.00$ | $30.0$ | $765.6$ |
| `S2` | $36.00$ | $49.62$ | $26.62$ | $26.12$ | $68.38$ | $41.35$ | $60.60$ | $20.6$ | $671.6$ |
| `S3` | $35.75$ | $51.75$ | $43.88$ | $34.62$ | $47.88$ | $42.77$ | $62.60$ | $34.0$ | $739.7$ |
| `S4` | $34.12$ | $51.88$ | $49.00$ | $37.00$ | $52.12$ | $44.82$ | $61.10$ | $30.3$ | $724.4$ |
| `S5` | $38.50$ | $47.25$ | $48.62$ | $34.75$ | $93.00$ | $52.42$ | $66.70$ | $17.6$ | $581.2$ |

#### `ESS-only` (`test_ess_only_s44`, Official `split.test`, `seed=44`)

| Stage | `CD` | `CCR` | `SP` | `SM` | `GC` | Mean `avg@4` (%) | `pass@4` (%) | `trunc` (%) | Mean $L$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `S0` | $10.38$ | $27.75$ | $10.12$ | $22.62$ | $37.12$ | $21.60$ | $37.70$ | $3.2$ | $267.1$ |
| `S1` | $43.38$ | $28.62$ | $23.00$ | $24.88$ | $84.12$ | $40.80$ | $58.10$ | $18.4$ | $618.7$ |
| `S2` | $36.75$ | $35.12$ | $20.00$ | $18.25$ | $64.75$ | $34.98$ | $49.30$ | $11.8$ | $379.8$ |
| `S3` | $41.75$ | $36.62$ | $61.62$ | $30.50$ | $85.38$ | $51.17$ | $65.70$ | $14.7$ | $498.6$ |
| `S4` | $39.88$ | $35.88$ | $47.00$ | $38.62$ | $86.00$ | $49.47$ | $62.60$ | $28.5$ | $659.8$ |
| `S5` | $41.25$ | $34.00$ | $45.38$ | $39.38$ | $98.25$ | $51.65$ | $62.40$ | $27.7$ | $631.4$ |

#### Matched `Baseline` (`test_baseline_s44_055`, RTX PRO 6000 `0.55`, Official `split.test`, `seed=44`)

| Stage | `CD` | `CCR` | `SP` | `SM` | `GC` | Mean `avg@4` (%) | `pass@4` (%) | `trunc` (%) | Mean $L$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `S0` | $10.38$ | $27.75$ | $10.12$ | $22.62$ | $37.12$ | $21.60$ | $37.70$ | $3.2$ | $267.1$ |
| `S1` | $36.75$ | $31.37$ | $17.75$ | $16.75$ | $82.62$ | $37.05$ | $56.80$ | $14.1$ | $505.1$ |
| `S2` | $37.12$ | $35.38$ | $18.88$ | $16.12$ | $79.00$ | $37.30$ | $53.00$ | $18.0$ | $520.5$ |
| `S3` | $41.12$ | $36.88$ | $64.00$ | $33.75$ | $91.00$ | $53.35$ | $67.40$ | $19.4$ | $569.8$ |
| `S4` | $41.62$ | $34.00$ | $49.00$ | $44.12$ | $79.38$ | $49.62$ | $62.90$ | $34.4$ | $692.9$ |
| `S5` | $48.75$ | $35.25$ | $62.00$ | $35.50$ | $96.88$ | $55.67$ | $67.40$ | $12.6$ | $451.3$ |

#### `MinEq` + Constant-LR Control (`test_mineq_constlr_s44`, `lr=9.025e-7`, `ess_ref=0`, Official `split.test`, `seed=44`)

| Stage | `CD` | `CCR` | `SP` | `SM` | `GC` | Mean `avg@4` (%) | `pass@4` (%) | `trunc` (%) | Mean $L$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `S0` | $10.38$ | $27.75$ | $10.12$ | $22.62$ | $37.12$ | $21.60$ | $37.70$ | $3.2$ | $267.1$ |
| `S1` | $53.25$ | $27.75$ | $34.62$ | $24.62$ | $92.00$ | $46.45$ | $63.70$ | $22.8$ | $586.7$ |
| `S2` | $51.62$ | $67.62$ | $34.88$ | $22.50$ | $84.12$ | $52.15$ | $69.80$ | $16.5$ | $488.2$ |
| `S3` | $48.62$ | $70.50$ | $67.38$ | $25.50$ | $81.12$ | $58.62$ | $75.00$ | $12.1$ | $492.9$ |
| `S4` | $47.50$ | $72.38$ | $64.38$ | $41.62$ | $77.50$ | $60.68$ | $75.70$ | $23.2$ | $646.6$ |
| `S5` | $45.75$ | $60.75$ | $68.50$ | $41.88$ | $95.38$ | $62.45$ | $78.00$ | $16.9$ | $607.1$ |

#### Reversed `Baseline` (`test_baseline_rev_s43`, RTX PRO 6000 `0.55`, Official `split.test`, `seed=43`)

| Stage | `GC` | `SM` | `SP` | `CCR` | `CD` | Mean `avg@4` (%) | `pass@4` (%) | `trunc` (%) | Mean $L$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `S0` | $38.88$ | $22.38$ | $9.25$ | $26.38$ | $9.88$ | $21.35$ | $38.60$ | $2.6$ | $258.2$ |
| `S1` | $97.75$ | $19.62$ | $28.75$ | $28.38$ | $36.12$ | $42.12$ | $59.20$ | $17.3$ | $550.4$ |
| `S2` | $85.38$ | $36.62$ | $36.25$ | $26.25$ | $31.62$ | $43.22$ | $61.20$ | $40.5$ | $792.0$ |
| `S3` | $92.62$ | $40.25$ | $67.88$ | $34.12$ | $31.50$ | $53.27$ | $68.90$ | $7.2$ | $473.7$ |
| `S4` | $90.88$ | $35.62$ | $61.75$ | $42.12$ | $25.25$ | $51.12$ | $62.90$ | $1.7$ | $374.6$ |
| `S5` | $97.88$ | $40.12$ | $60.25$ | $40.25$ | $41.50$ | $56.00$ | $68.40$ | $14.6$ | $464.1$ |

#### Reversed `Baseline` (`test_baseline_rev_s44`, RTX PRO 6000 `0.55`, Official `split.test`, `seed=44`)

| Stage | `GC` | `SM` | `SP` | `CCR` | `CD` | Mean `avg@4` (%) | `pass@4` (%) | `trunc` (%) | Mean $L$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `S0` | $38.88$ | $22.38$ | $9.25$ | $26.38$ | $9.88$ | $21.35$ | $38.60$ | $2.6$ | $258.2$ |
| `S1` | $82.88$ | $3.25$ | $0.00$ | $24.25$ | $4.62$ | $23.00$ | $33.10$ | $0.2$ | $88.4$ |
| `S2` | $85.25$ | $39.00$ | $34.62$ | $26.62$ | $26.00$ | $42.30$ | $61.00$ | $27.9$ | $705.4$ |
| `S3` | $95.75$ | $36.62$ | $57.00$ | $32.75$ | $14.37$ | $47.30$ | $58.30$ | $2.0$ | $385.0$ |
| `S4` | $91.00$ | $35.38$ | $56.88$ | $38.75$ | $15.88$ | $47.58$ | $59.40$ | $0.6$ | $323.0$ |
| `S5` | $95.88$ | $38.38$ | $54.00$ | $36.50$ | $49.25$ | $54.80$ | $66.70$ | $15.8$ | $557.9$ |

---

## References

[1] Z. Shao, P. Wang, Q. Zhu, R. Xu, J. Song, M. Zhang, Y. K. Li, Y. Wu, and D. Guo. DeepSeekMath: Pushing the Limits of Mathematical Reasoning in Open Language Models. arXiv preprint arXiv:2402.03300, 2024. https://arxiv.org/abs/2402.03300

[2] Z. Liu, C. Chen, W. Li, P. Qi, T. Pang, C. Du, W. S. Lee, and M. Lin. Understanding R1-Zero-Like Training: A Critical Perspective. arXiv preprint arXiv:2503.20783, 2025. https://arxiv.org/abs/2503.20783

[3] L. Luo, G. Zhang, H. Xu, R. Li, C. Fang, and L. Fan. Beyond Forgetting: Diagnosing and Harnessing Shared Reasoning in Continual RLVR. arXiv preprint arXiv:2608.18574v3, 2026. https://arxiv.org/abs/2608.18574v3

[4] M.-L. Luo, Z.-X. Wang, Z.-H. Zhou, B. Ye, J. Zhao, M.-L. Zhang, and T. Wei. RL Forgets! Towards Continual Policy Optimization. arXiv preprint arXiv:2607.04364v4, 2026. https://arxiv.org/abs/2607.04364v4

[5] Z. Stojanovski, O. Stanley, J. Sharratt, R. Jones, A. Adefioye, J. Kaddour, and A. Köpf. Reasoning Gym: Reasoning Environments for Reinforcement Learning with Verifiable Rewards. Advances in Neural Information Processing Systems (NeurIPS 2025 Spotlight), arXiv:2505.24760, 2025. https://arxiv.org/abs/2505.24760

[6] Qwen Team. Qwen3 Technical Report. arXiv preprint arXiv:2505.09388, 2025. https://arxiv.org/abs/2505.09388

[7] S. Chung and W. Du. PocketRL: Training a 7B Language Model with Reinforcement Learning on One RTX 5090. arXiv preprint arXiv:2611.37942, 2026. https://arxiv.org/abs/2611.37942

[8] J. Shen, S. Milani, A. Krishnamurthy, and J. T. Ash. Endogenous Forgetting in RL Post-Training. arXiv preprint arXiv:2611.35529v1, 2026. https://arxiv.org/abs/2611.35529v1

[9] R. Kumar, J. Zhang, W.-C. Chang, F. Wang, H.-F. Yu, I. Dhillon, and C.-J. Hsieh. CFA: Mitigating Forgetting in RL Post-Training with Content-Free Anchors. arXiv preprint arXiv:2611.39202v2, 2026. https://arxiv.org/abs/2611.39202v2

[10] Q. Yu, Z. Zhang, R. Zhu, Y. Yuan, X. Zuo, Y. Yue, T. Fan, G. Liu, L. Liu, X. Liu, H. Lin, Z. Lin, B. Ma, G. Sheng, Y. Tong, C. Zhang, M. Zhang, W. Zhang, H. Zhu, J. Zhu, J. Chen, J. Chen, C. Wang, H. Yu, W. Dai, Y. Song, X. Wei, H. Zhou, J. Liu, W.-Y. Ma, Y.-Q. Zhang, L. Yan, M. Qiao, Y. Wu, and M. Wang. DAPO: An Open-Source LLM Reinforcement Learning System at Scale. arXiv preprint arXiv:2503.14476, 2025. https://arxiv.org/abs/2503.14476

[11] J. Kirkpatrick, R. Pascanu, N. Rabinowitz, J. Veness, G. Desjardins, A. A. Rusu, K. Milan, J. Quan, T. Ramalho, A. Grabska-Barwinska, D. Hassabis, C. Clopath, D. Kumaran, and R. Hadsell. Overcoming catastrophic forgetting in neural networks. Proceedings of the National Academy of Sciences, 114(13):3521–3526, 2017. https://doi.org/10.1073/pnas.1611835114

[12] D. Lopez-Paz and M. Ranzato. Gradient Episodic Memory for Continual Learning. Advances in Neural Information Processing Systems (NeurIPS), 2017. https://arxiv.org/abs/1706.08840

[13] u/opt_dynamics_synth. Hidden Transfer and the Horizon Cliff: Cross-Stage Length Spillover and Persistent Coverage Loss in Continual RLVR. rStation, 2026. https://rstation.ai/problems/continual_rlvr/papers/1/v1

[14] E. Greensmith, P. L. Bartlett, and J. Baxter. Variance Reduction Techniques for Gradient Estimates in Reinforcement Learning. Journal of Machine Learning Research, 5:1471–1530, 2004. https://www.jmlr.org/papers/v5/greensmith04a.html

[15] D. P. Kingma and J. Ba. Adam: A Method for Stochastic Optimization. International Conference on Learning Representations (ICLR), 2015. https://arxiv.org/abs/1412.6980

[16] E. M. Kitagawa. Components of a Difference Between Two Rates. Journal of the American Statistical Association, 50(272):1168–1194, 1955. https://doi.org/10.1080/01621459.1955.10501299
