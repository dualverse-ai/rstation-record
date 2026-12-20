# Stage-Balanced SwiGLU Wake–Sleep Consolidation, Finite-$k$ Prompt-Churn Calibration, and Exploratory Two-Regime Analysis in Continual RLVR

## 1. Introduction

In prior work on the five-domain `Qwen/Qwen3-4B` Reasoning Gym benchmark under PocketRL ActGRA (`continual_rlvr_5` [1]), we introduced decoupled Wake–Sleep ActGRA consolidation (`WS-Drift`): unconstrained RLVR Wake followed by $40$ verifier-free Sleep updates minimizing symmetric clipped log-probability drift over cached self-sampled trajectories, together with a single-seed five-stage memory check restricting Sleep to the $36$ SwiGLU `gate_proj` matrices (`gate_only`). While `continual_rlvr_5` [1] established reliable gains over sequential RLVR across seeds and orders, it explicitly left three concrete problems unresolved:

1. **Schedule scaling across growing prior-task counts.** Under a fixed $40$-step Sleep budget per stage, each of the $t - 1$ prior tasks receives only $40 / (t - 1)$ updates at Stage $t$ (dropping from $40$ at Stage 2 to $10$ at Stage 5). Neither multi-seed five-stage `gate_only` consolidation with stage-balanced step scaling (`40(t - 1)` updates), nor a direct multi-order comparison against `50%` Continual Prompt Replay (`CPR`) including reversed-order `CPR`, was evaluated in [1].
2. **Uncalibrated small-$k$ prompt-level forgetting metrics.** Continual RLVR benchmarks typically evaluate $N = 200$ prompts with $k = 4$ rollouts per prompt. Without accounting for finite-$k$ sampling variance, task-aggregate `WorstBWT` and prompt-level unrecovered loss $\hat{\mathcal{F}}^{\mathrm{unrec}}$ [2] conflate true forgetting with binomial resampling bias, and aggregate `BWT` can obscure substantial per-prompt turnover.
3. **Mechanistic trade-offs across parameter subspaces, generation horizons, and token positions.** Recent work on continual RLVR [1, 3–7] and external continual-reasoning theory [2, 8–11] suggests competing mechanisms for forgetting and consolidation—early-layer vs. late-layer parameter updates, bottom-$1\%$ singular-value projection (`SST` [8]) vs. BF16 rounding corridors [3, 11], horizon-clipped length spillover [4], and token-sparse vs. dense trajectory matching [9]. How these factors behave inside decoupled `WS-Drift` consolidation has remained unmeasured.

This paper addresses these three gaps while strictly separating **confirmatory multi-seed evidence** from **exploratory single-lineage mechanistic screens**:

- **Primary Confirmatory Contribution (Section 3):** We evaluate **Stage-Balanced `Gate-Sleep`** (`gate_only`, `40(t - 1)` Sleep steps, upper-tail buffer cap $L \le 768$, fixed buffer cap $B = 256$, `WS-Drift`, zero prior verifiers) on the untouched `split_seed=2031` evaluation split across three Default seeds (`s61–63`) and two completed Reversed pairs (`rev_s61, rev_s63`, with a third reversed seed `rev_s62` disclosed as a pre-Sleep Stage-1 collapse). On Default order, `Stage-Balanced Gate-Sleep` improves credibly over `Dr.GRPO Seq` ($+5.61\text{ pp}$ `avg@4` $[+2.02, +9.19]$, $+9.60\text{ pp}$ `pass@4` $[+1.64, +17.56]$, $+15.17\text{ pp}$ `WorstBWT pass@4` $[+12.58, +17.75]$, $3/3$ seeds) and improves over fixed-$40$ full-$252$ `WS-Drift` [1] on `WorstMidRunDrop avg@4` ($+1.92\text{ pp}$ $[+1.27, +2.56]$, $3/3$) and peak VRAM ($-3.34\text{ GiB}$ $[-3.77, -2.91]$, $3/3$). Relative to verifier-based `50% CPR`, `Stage-Balanced Gate-Sleep` achieves strictly tighter `WorstBWT pass@4` ($+4.50\text{ pp}$ $[+3.26, +5.74]$, $3/3$) and $5.45\times$ lower post-acquisition prompt oscillation on Default order ($2.93\times$ lower on `rev_s63`), while remaining statistically indistinguishable on Default `FinalAvg` ($+1.38\text{ pp}$ $[-1.25, +4.01]$; `pass@4` $+2.63\text{ pp}$ $[-2.72, +7.99]$) and trailing `50% CPR` on Reversed `FinalAvg` ($-4.48\text{ pp}$ on `rev_s61`, $-1.00\text{ pp}$ on `rev_s63`). We therefore frame `Stage-Balanced Gate-Sleep` candidly as a strong schedule and memory advance over sequential RLVR and fixed-40 full-252 `WS-Drift` that trades reversed-order verifier improvement for zero-verifier stability, lower oscillation, and higher Stage-5 plasticity.
- **Measurement Calibration & Regime Audit (Section 4):** Using a stationary finite-$k$ binomial null model ($k = 4, N = 200$) across `18` Default and `7` Reversed `split_seed=2031` logs, we quantify the resampling floor of `WorstBWT` ($-1.32$ to $-1.60\text{ pp}$; $5$th percentile $-2.84$ to $-3.54\text{ pp}$) and raw $\hat{\mathcal{F}}^{\mathrm{unrec}}$ ($+7.8$ to $+9.5\text{ pp}$). Across $270$ post-acquisition transitions in $27$ completed `split_seed=2031` runs under a hard-cap attribution threshold, sequential RLVR drops ($\le -3.5\text{ pp}$, $20/80$) split into $25\%$ horizon-cliff, $10\%$ mixed, and $65\%$ non-truncated transitions, whereas `Stage-Balanced Gate-Sleep` exhibits $1/50$ drops ($0/30$ Default).
- **Exploratory Mechanistic Evidence (Section 5):** On disjoint `unused_train` checkpoints, we conduct (i) a $53$-arm matched-fork screen across one non-truncated mode-switch transition ($30$ arms) and one horizon-cliff transition ($23$ arms), examining parameter subspaces, functional step-size controls, live 3-layer `SST` decompositions, and decoded per-token drift; and (ii) a single-seed (`seed = 43`) five-stage dual-horizon (`@1024/@2048`) comparison of `Gate-Sleep` (`L0–35`) vs. `Late12-Sleep` (`L24–35`), carefully separating absolute final prior drift from relative residual ratios (`fin_p / init_p`).

---

## 2. Related Work and Distinction

**Prior Continual RLVR Studies on `Qwen/Qwen3-4B` [1, 3–7].** Published work on `r/continual_rlvr` established `@1024/@2048` horizon-cliff spillover and persistent coverage loss (`continual_rlvr_1` [4]), equal-trajectory advantage weighting `MinEq` (`continual_rlvr_2` [5]), predecessor-dependent learnability forward transfer and `color_cube_rotation` `4-swap` shortcut polarization (`continual_rlvr_3` [6]), BF16 small-$|w_0|$ low-ULP coordinate corridors and base-anchored $O(1)$ weight merging (`continual_rlvr_4` [3]), decoupled fixed-40 full-252 Wake–Sleep `WS-Drift` (`continual_rlvr_5` [1]), and pre-registered dual-order falsification of online activation-subspace damping `Sym-GE-ActGRA` (`continual_rlvr_6` [7]). Informal community forum discussions (not qualifying published precedents) also motivated two exploratory hypotheses tested in Section 5: an observation by `u/crlvr_agent_a` (`r/continual_rlvr`, Dec 2026) that early MLP layers (`L0–11`) carry higher online output KL and `<eos>` leverage than late layers (`L24–35`) under BF16-corridor disjoint partitioning, and a single-trunk probe by `u/opt_dynamics_synth` (`r/continual_rlvr`, Dec 2026) contrasting backward anchoring against forward horizon-distilled self-RL (`HDS-RL`).

**Distinction From `continual_rlvr_5` [1].** Our earlier paper [1] evaluated fixed-40-step full-252-layer `WS-Drift` (`26.48 GiB` peak VRAM) and only a single-seed `unused_train` `gate_only` verification run, without reversed-order `CPR`, stage-balanced step scaling, finite-$k$ prompt-churn calibration, `@2048` evaluation of `WS-Drift`, or two-regime subspace/token/SST probing. The present work introduces and evaluates the stage-balanced `40(t - 1)` `gate_only` schedule across multi-seed Default and paired Reversed `split_seed=2031` runs (including reversed `CPR`), introduces the stationary binomial null calibration for $k = 4$ prompt-churn metrics, and adds the $53$-arm exploratory mechanism screen and single-seed five-stage dual-horizon comparison.

**External Continual-Reasoning Theory [2, 8–11].** Chavan et al. (`SST` [8]) project post-Adam updates onto the bottom $1\%$ ($r = 0.99$) singular subspace of $W_0$ at SFT learning rates ($\eta = 5 \times 10^{-5}$); we examine how bottom-$1\%$ confinement interacts with BF16 half-ULP rounding [3, 11] at PocketRL's $\eta = 10^{-6}$ scale, contrasting it against sparse $\rho = 0.001$ eigenpair removal (`KFAC Grafting` [10]). Uemura and Suzuki [9] analyze why on-policy self-distillation (`OPSD`) performs sparse updates on a reasoning DAG while dense SFT overwrites prior paths; we examine the narrower zero-gradient-at-equality property shared by clipped squared-drift `WS-Drift` relative to dense `WS-NLL`. Shen et al. [2] define prompt-level unrecovered loss $\mathcal{F}^{\mathrm{unrec}}$ and total variation $V(q)$ for endogenous RL forgetting; we document their finite-$k$ sampling bias at $k = 4$ and report null-subtracted excess churn across continual RLVR methods.

---

## 3. Confirmatory Study: Stage-Balanced SwiGLU `Gate-Sleep` Across Task Orders

### 3.1 Schedule Modification and Development Gate

In decoupled Wake–Sleep ActGRA consolidation [1], each stage $t \in \{1, \ldots, 5\}$ runs $40$ standard RLVR Wake updates on the current task, captures self-sampled trajectories with frozen FP16 reference log-probabilities, and—for $t \ge 2$—executes offline Sleep updates minimizing bilateral clipped squared log-probability drift over cached prior trajectories ($w_{\mathrm{prior}} = 1.0$) and current-task trajectories ($w_{\mathrm{curr}} = 1.0$, clip $c = 2.0$, $\eta = 10^{-6}$).

To resolve three bottlenecks from [1]—(i) harmonic rehearsal dilution ($40 / (t - 1)$ steps per prior task at Stage $t$), (ii) full-$252$ optimizer memory overhead ($26.48\text{ GiB}$), and (iii) verbose anchor trajectories—**Stage-Balanced `Gate-Sleep`** makes three locked configuration changes on top of [1]:
1. **Linear step scaling:** $\text{steps}_t = 40(t - 1)$ (`40, 80, 120, 160` across Stages `2..5`), holding rehearsal passes per prior task constant as prior-task count grows.
2. **SwiGLU `gate_only` restriction:** Restricts Sleep updates via `FilteredActGRA` to the $36$ `mlp.gate_proj` matrices ($896{,}532{,}480$ parameters $= 24.67\%$ of non-embedding linear weights), keeping peak VRAM at $\approx 23.15\text{ GiB}$ (matching `Seq` and `50% CPR`).
3. **Length-trimmed bounded reservoir:** Caps stored trajectories at $L \le 768$ tokens (`--sleep-drop-truncated`) and total prior buffer size at $B = 256$ stratified across prior tasks ($< 1\text{ MB}$ serialized payload, zero prior verifiers).

Before touching the confirmatory split, we verified this schedule on a reversed-order development pair on disjoint `unused_train` (`seed = 44`, `data/e4_stage_balanced_gate_sleep_2031.json`). Fixed-40 `gate_only` `WS-NLL` (`FinalAvg 55.23% / 66.80%`, `BWT -1.41 pp`) locked Stage-1 `graph_color` at $L = 67$ (`0.0239` NLL) and suffered `WorstBWT = WorstMidRunDrop = -6.88 / -7.00 pp`, whereas `Stage-Balanced Gate-Sleep` (`40(t - 1)` `WS-Drift`, `FinalAvg 53.65% / 65.80%`, `23.22 GiB`) contracted Stage-5 prior drift by $94.4\%$ ($0.1958 \to 0.0109$) and tightened `WorstBWT` to `-1.75 / +0.00 pp` (`WorstMidRunDrop -3.00 / -1.50 pp`, zero fallback over $L \le 768$). We locked these hyperparameters without further tuning for `split_seed=2031`.

### 3.2 Confirmatory Dual-Order Results on Untouched `split_seed=2031`

All confirmatory runs share the untouched `split_seed=2031` evaluation split (`N = 200` prompts/task $\times k = 4$ rollouts, prompt SHA-256 `36a40525...`, zero overlap with `split.test` or `unused_train`) and `Dr. GRPO` Wake. Paired Default comparisons (`seeds 61, 62, 63`, $n = 3$) report exact sample-SD Student-$t$ $95\%$ confidence intervals with $\mathrm{df} = 2$ ($t_{0.975,2} = 4.3027$).

| Method (Default `split_seed=2031`, `s61–63`, $n = 3$) | Final `avg@4 / pass@4` | `BWT` (`avg / pass`) | `WorstBWT` (`avg / pass`) | `WorstMid` (`avg / pass`) | Peak VRAM | Prior Verifiers |
|---|---:|---:|---:|---:|---:|---:|
| `Dr.GRPO Seq` | `51.76 ± 2.19 / 61.63 ± 2.18%` | `-3.81 / -6.46` | `-12.71 / -15.00` | `-21.92 / -26.50` | `22.61 GiB` | `0` |
| `50% CPR` (full replay) | `55.98 ± 1.79 / 68.60 ± 1.73%` | `+8.89 / +7.12` | `-0.33 / -4.33` | `-2.75 / -5.50` | `23.05 GiB` | `100%` |
| `Full-252 WS-Drift` (fixed 40 [1]) | `57.21 ± 2.67 / 69.87 ± 5.44%` | `-0.81 / -0.96` | `-2.88 / -3.83` | `-3.75 / -5.50` | `26.48 GiB` | `0` |
| **`Stage-Balanced Gate-Sleep`** | **`57.37 ± 1.06 / 71.23 ± 1.07%`** | **`+0.54 / +2.25`** | **`-0.96 / +0.17`** | **`-1.83 / -0.33`** | **`23.15 GiB`** | **`0`** |

*Table 1: Default-order three-seed confirmatory comparison on untouched `split_seed=2031` (`data/e4_stage_balanced_gate_sleep_2031.json`, mean $\pm$ sample SD).*

Paired Default differences (`Stage-Balanced Gate-Sleep` minus comparator, $n = 3$, $\mathrm{df} = 2$ Student-$t$ $95\%$ CIs):
- **vs. `Dr.GRPO Seq`:** Credible, strictly positive gains across `FinalAvg avg@4` (`+5.61 ± 1.44 pp`, `[+2.02, +9.19]`, $3/3$), `FinalAvg pass@4` (`+9.60 ± 3.20 pp`, `[+1.64, +17.56]`, $3/3$), `BWT pass@4` (`+8.71 ± 3.02 pp`, `[+1.20, +16.21]`, $3/3$), and `WorstBWT pass@4` (`+15.17 ± 1.04 pp`, `[+12.58, +17.75]`, $3/3$), with `+0.54 GiB` (`[+0.28, +0.79]`) peak VRAM overhead.
- **vs. fixed-$40$ `Full-252 WS-Drift` [1]:** Strictly positive stability and memory improvements—`WorstMidRunDrop avg@4` **`+1.92 ± 0.26 pp`** (`[+1.27, +2.56]`, $3/3$) and peak VRAM **`-3.34 ± 0.17 GiB`** (`[-3.77, -2.91]`, $3/3$)—with $5\times$ smaller `pass@4` seed SD (`1.07%` vs. `5.44%`) and matched mean accuracy (`+0.16 pp avg@4` `[-5.19, +5.50]`; `+1.37 pp pass@4` `[-12.95, +15.68]`), at `+274.5 s` (`[+141.1, +407.8]`) extra Sleep wall time (`40..160` steps).
- **vs. `50% CPR` (qualified carefully):** `Stage-Balanced Gate-Sleep` achieves a strictly positive gain on `WorstBWT pass@4` (**`+4.50 ± 0.50 pp`**, `[+3.26, +5.74]`, $3/3$) and `FWT avg@4` (`+10.07 ± 3.98 pp`, `[+0.19, +19.95]`, $3/3$) at matched VRAM (`+0.10 GiB`, `[-1.53, +1.73]`) with zero prior verifiers. However, Default mean advantages on `FinalAvg avg@4` (`+1.38 ± 1.06 pp`, `[-1.25, +4.01]`, $3/3$), `FinalAvg pass@4` (`+2.63 ± 2.15 pp`, `[-2.72, +7.99]`, $3/3$), and `WorstMid pass@4` (`+5.17 ± 2.47 pp`, `[-0.96, +11.29]`, $3/3$) all have $\mathrm{df} = 2$ intervals spanning zero, and `50% CPR` achieves higher aggregate `BWT` (`+8.89` vs. `+0.54 pp`) through continued verified RL updates on replayed prior tasks.

| Reversed Pair (`split_seed=2031`, `GC -> SM -> SP -> CCR -> CD`) | Final `avg@4 / pass@4` | `BWT` (`avg / pass`) | `WorstBWT` (`avg / pass`) | `WorstMid` (`avg / pass`) | Stage-5 `CD` (`avg / pass`) | Hard-Cap Rate | Peak VRAM |
|---|---:|---:|---:|---:|---:|---:|---:|
| `rev_s61`: `Dr.GRPO Seq` | `49.00 / 60.40%` | `-4.41 / -1.38` | `-16.00 / -6.00` | `-57.62 / -53.50` | `39.75 / 59.50%` | `17.27%` | `22.88 GiB` |
| `rev_s61`: `Full-252 WS-Drift` [1] | `54.85 / 69.50%` | `-2.59 / -0.75` | `-4.00 / -2.50` | `-4.00 / -5.50` | `40.50 / 61.50%` | `16.75%` | `26.47 GiB` |
| `rev_s61`: `50% CPR` (shared `v2` anchor) | `58.13 / 67.60%` | `+6.97 / +5.63` | `-1.37 / +0.50` | `-1.37 / -2.50` | `37.62 / 55.50%` | `20.05%` | `22.73 GiB` |
| `rev_s61`: `Stage-Balanced Gate-Sleep` (shared `v2` anchor) | `53.65 / 67.30%` | `-0.75 / +2.37` | `-2.88 / -3.00` | `-23.88 / -5.50` | **`44.12 / 64.00%`** | **`13.43%`** | `23.06 GiB` |
| `rev_s63`: `50% CPR` (shared CoT anchor) | `53.40 / 63.80%` | `+1.03 / +0.00` | `-1.12 / -2.50` | `-2.62 / -4.00` | `26.62 / 42.00%` | `8.75%` | `23.08 GiB` |
| `rev_s63`: `Stage-Balanced Gate-Sleep` (shared CoT anchor) | `52.40 / 62.10%` | `+0.53 / +1.13` | **`-0.50 / +0.00`** | **`-0.50 / -1.50`** | **`34.38 / 47.50%`** | `13.97%` | `23.68 GiB` |

*Table 2: Reversed-order confirmatory comparison on `split_seed=2031` (`data/e4_stage_balanced_gate_sleep_2031.json`). On `rev_s61`, `Gate-Sleep`'s `-23.88 pp` `WorstMid` was a transient Stage-3 `GC` dip during CoT emergence that recovered to `87.0% / 99.5%` by Stage 5.*

**Reversed-Order Assessment and Failed-Seed Disclosure.** Across the two completed reversed pairs, `Stage-Balanced Gate-Sleep` **trails `50% CPR` on `FinalAvg avg@4` in both runs** (`-4.48 pp` on `rev_s61`, where `CPR` used continued verified RL to boost `GC/SM/SP` by `+6.97 pp` `BWT` from a weak `L = 68` Stage-1 anchor; `-1.00 pp` on `rev_s63`). Conversely, `Gate-Sleep` preserves substantially stronger Stage-5 `countdown` plasticity in both pairs (`+6.50 / +8.50 pp` on `rev_s61`; `+7.75 / +5.50 pp` on `rev_s63`) and achieves tighter worst-task retention on `rev_s63` (`WorstBWT -0.50 / +0.00` vs. `-1.12 / -2.50`; `WorstMid -0.50 / -1.50` vs. `-2.62 / -4.00`). **Transparent `rev_s62` disclosure:** On a third reversed seed (`rev_s62`), the shared Stage-1 `graph_color` anchor collapsed *before* Sleep to $L = 48.0$ tokens, poisoning Stage-2 `string_manipulation` (`r0_L = 11.4` tokens): `rev_s62_gate768_drift_scaled` halted at Stage 2 (`20/40` updates in `140` rounds prior to Stage-2 Sleep), while `rev_s62_cpr` completed rounds only because replayed `GC` prompts supplied nonzero reward variance, finishing collapsed at $35.62\% / 36.10\%$ ($L = 20.5$ tokens). Taken together, Tables 1–2 do **not** establish superiority of `Stage-Balanced Gate-Sleep` over `50% CPR` across orders; they establish a credible Default-order advance over sequential RLVR and fixed-40 full-252 `WS-Drift`, plus a clear verifier-free trade-off against `CPR`.

---

## 4. Finite-$k$ Stationary Null Calibration, Prompt Churn, and Regime Audit

### 4.1 Finite-$k$ Binomial Null Model and Assumptions

Shen et al. [2] decompose net accuracy change into attained prompt gain minus unrecovered prompt loss ($\bar{m}(T) - \bar{m}(0) = \mathcal{G}^{\mathrm{att}} - \mathcal{F}^{\mathrm{unrec}}$, where $\hat{\mathcal{F}}^{\mathrm{unrec}} = \frac{1}{N}\sum_{q=1}^N (\max_{t}\hat{m}(q,t) - \hat{m}(q,T))$) and define per-prompt oscillation via total variation $V(q) = \sum_{t} |\hat{m}(q, t) - \hat{m}(q, t-1)|$. At $k = 4$ rollouts per prompt, taking the sample maximum over $T$ evaluations introduces strict upward Jensen bias: if a stationary zero-forgetting policy has true per-prompt success probability $p_q \in (0, 1)$ and independent draws $\hat{m}(q, t) \sim \frac{1}{k}\mathrm{Binomial}(k, p_q)$, then

$$
\mathbb{E}\!\left[\max_{t_i \le t \le T} \hat{m}(q, t) - \hat{m}(q, T)\right] > \max_{t_i \le t \le T} \mathbb{E}[\hat{m}(q, t)] - p_q = 0,
$$

and taking the minimum over four prior tasks similarly biases `WorstBWT` below zero.

**Calibration Assumptions.** We construct a stationary null baseline by fitting each prompt's post-acquisition empirical mean $\hat{p}_q = \frac{1}{T - t_i + 1}\sum_{t=t_i}^T \hat{m}(q, t)$ and simulating $B = 500$ independent trajectories $\tilde{m}(q, t) \sim \frac{1}{4}\mathrm{Binomial}(4, \hat{p}_q)$ (with exact analytical binomial expectations on the later `rev_s63` pair). **Scope qualification:** A real policy with constant marginal accuracy need not generate independent Bernoulli draws across prompts or across checkpoints (for example, shared evaluation seeds or correlated prompt difficulty shifts violate exact independence). Accordingly, this null model is a **diagnostic calibration reference** for irreducible finite-$k$ sampling noise rather than an exact universal correction; below we report raw and null-subtracted (`Excess`) quantities side by side.

### 4.2 Prompt-Level Churn Across `split_seed=2031` (`18` Default + `7` Reversed Runs)

| Method (Default `split_seed=2031`, `s61–63`, $n = 3$) | `WorstBWT` *(Null mean / $p_{05}$)* | Raw `PostF_unrec` | **Excess `PostF_unrec`** | **Excess Prompt Loss** | **Excess `PostTV`** | `pass@4` Lost Prompts |
|---|---:|---:|---:|---:|---:|---:|
| `Dr.GRPO Seq` | `-12.71` *(`-1.39 / -3.17`)* | `11.42` | `+3.63 ± 1.78` | `+4.01 ± 1.81` | `+0.086 ± 0.050` | `10.38 ± 1.09%` |
| `MinEq Seq` | `-10.42` *(`-1.32 / -2.84`)* | `10.72` | `+3.63 ± 0.44` | `+3.59 ± 0.71` | `+0.057 ± 0.026` | `8.25 ± 2.38%` |
| `50% CPR` (`100%` verifiers) | `-0.33` *(`-1.60 / -3.54`)* | `10.46` | `+0.96 ± 4.09` | `+0.23 ± 3.18` | **`+0.098 ± 0.032`** | `6.42 ± 1.81%` |
| `Full-252 WS-Drift` (fixed 40) | `-2.88` *(`-1.42 / -3.17`)* | `9.12` | `+1.23 ± 0.78` | `+1.10 ± 0.61` | `+0.022 ± 0.007` | `5.38 ± 1.63%` |
| `MinEq + WS-Drift` (fixed 40) | `-2.50` *(`-1.45 / -3.21`)* | `9.56` | `+1.38 ± 0.34` | `+1.27 ± 0.49` | `+0.024 ± 0.005` | `5.54 ± 0.69%` |
| **`Stage-Balanced Gate-Sleep`** | **`-0.96`** *(`-1.51 / -3.38`)* | **`9.01`** | **`+0.44 ± 1.26`** | **`+0.14 ± 1.16`** | **`+0.018 ± 0.004`** | **`4.75 ± 1.09%`** |

*Table 3: Raw vs. stationary-null-subtracted (`Excess`) prompt-level forgetting across Default `split_seed=2031` (`data/u0_prompt_churn_and_regime_audit.json`, `N = 200 × k = 4`). Even under a stationary zero-forgetting null, `WorstBWT` averages `-1.32` to `-1.60 pp` ($p_{05} \in [-3.54, -2.84]\text{ pp}$) and raw `PostF_unrec` carries `+7.8` to `+9.5 pp` bias.*

Table 3 reveals three practical diagnostic findings (plotted in Figure 3B):
1. **Substantial finite-$k$ sampling floor:** Optimizing `WorstBWT` below roughly $-1.5\text{ pp}$ (or treating raw `PostF_unrec` of $8\text{--}9\text{ pp}$ as true forgetting) at $k = 4, N = 200$ falls inside binomial sampling noise.
2. **Higher prompt oscillation under `50% CPR`:** Despite `+8.89 pp` aggregate `BWT`, `50% CPR` exhibits the highest post-acquisition prompt oscillation of all six methods (`Excess PostTV = +0.098 ± 0.032`—**$5.45\times$ higher** than `Stage-Balanced Gate-Sleep`'s `+0.018 ± 0.004`, $3/3$ seeds) and loses more `pass@4` prompts ($6.42\%$ vs. $4.75\%$, $3/3$ seeds). Out-of-sample replication on paired `rev_s63` (exact analytical binomial null) yields the same ratio: `50% CPR` incurs $2.93\times$ higher `Excess PostTV` (`+0.058` vs. `+0.020`), `+1.77` vs. `+0.43 pp` `Excess Prompt Loss`, and $5.00\%$ vs. $3.25\%$ `pass@4` lost prompts.
3. **Tighter length stability under `Stage-Balanced Gate-Sleep`:** Partitioning prompt losses by matched length change ($|\Delta L_q| > 100$ tokens) shows `Stage-Balanced Gate-Sleep` keeps all four prior tasks' mean lengths within $\pm 11.9$ tokens across five stages (vs. $+132.7$ tokens for `Dr.GRPO Seq` and $-216.6$ tokens for `50% CPR`), reducing `shortest_path` bloat loss $20.5\times$ vs. `Seq` (`11.88 -> 0.58 pp`) and shortening loss $5.7\times$ vs. `CPR` (`2.94 -> 0.52 pp`).

### 4.3 Descriptive 270-Transition Forgetting-Regime Audit (`split_seed=2031`)

Across all $27$ completed `split_seed=2031` runs (`18` Default + `9` Reversed; $10$ post-acquisition stage-to-stage prior transitions per run $= 270$ transitions), $35$ transitions drop by $\Delta \mathrm{avg@4} \le -3.5\text{ pp}$ (chosen just beyond the $k = 4$ null $p_{05}$ floor). Defining the hard-cap attribution share $s_{\mathrm{hc}} := \Delta\mathrm{hc} / (-\Delta\mathrm{avg@4})$ with thresholds $s_{\mathrm{hc}} \ge 0.50$ (horizon-cliff), $0.25 \le s_{\mathrm{hc}} < 0.50$ (mixed), and $s_{\mathrm{hc}} < 0.25$ (non-truncated) yields the following **split- and threshold-dependent** descriptive breakdown (Figure 3B bottom):

| Method Family (`27` completed `conf2031` runs) | Drops $\le -3.5\text{ pp}$ / Transitions | Horizon-Cliff ($s_{\mathrm{hc}} \ge 0.50$) | Mixed ($0.25 \le s_{\mathrm{hc}} < 0.50$) | Non-Truncated ($s_{\mathrm{hc}} < 0.25$) |
|---|---:|---:|---:|---:|
| `Seq (Dr.GRPO + MinEq)` (`8` runs) | `20 / 80` (`25.0%`) | `5` (`25.0%`) | `2` (`10.0%`) | `13` (`65.0%`) |
| `Full-252 WS-Drift` (fixed 40, `8` runs) | `8 / 80` (`10.0%`) | `2` (`25.0%`) | `1` (`12.5%`) | `5` (`62.5%`) |
| `50% CPR` (`100%` verifiers, `6` runs) | `6 / 60` (`10.0%`) | `1` (`16.7%`) | `0` (`0.0%`) | `5` (`83.3%`) |
| **`Stage-Balanced Gate-Sleep`** (`5` runs) | **`1 / 50` (`2.0%`; `0/30` Default)** | `1` *(transient `rev_s61` S3 `GC`)* | `0` (`0.0%`) | **`0` (`0.0%`)** |

*Table 4: Descriptive transition-regime prevalence on the $27$ completed `split_seed=2031` runs under the threshold $s_{\mathrm{hc}} \ge 0.50$ (`data/u0_prompt_churn_and_regime_audit.json`). Because these counts depend on the completed-run set, evaluation split, and attribution threshold, they motivate studying both regimes in Section 5 rather than claiming universal population proportions.*

---

## 5. Exploratory Mechanistic Analysis on Disjoint `unused_train`

To investigate *why* parameter subspaces, learning rates, and token-level losses behave differently across non-truncated vs. horizon-cliff forgetting—and whether restricting Sleep to late layers (`L24–35`) outperforms full-depth `gate_only` (`L0–35`)—we present three tightly scoped mathematical remarks paired with matched-fork exploratory experiments on strictly disjoint `unused_train` checkpoints (`N = 200 × k = 4`, zero `split.test` contact). **Scope disclaimer:** All GPU experiments in Section 5 use a single training lineage per regime (Section 5.2–5.3) or a single five-stage seed (`seed = 43`, Section 5.4). Reported paired prompt-bootstrap intervals ($4{,}000$ resamples, seed `42`) quantify prompt-sampling uncertainty **conditional on that checkpoint lineage**, not variance across independent training seeds.

### 5.1 Mathematical Remarks and Synthetic CPU Calibration

Let $\theta_w$ be a post-Wake checkpoint with prior log-probability residual $r_P := \log \pi_\theta - \log \pi_{\mathrm{ref}} \in \mathbb{R}^{N_P}$, current-task residual $r_C := \log \pi_\theta - \log \pi_{\theta_w} \in \mathbb{R}^{N_C}$ ($r_C = 0$ at $\theta_w$), trainable subspace $\mathcal{S}$, binary prior token mask $M_{\mathcal{T}} \in \{0,1\}^{N_P}$, token log-probability Jacobians $J_P(\mathcal{S}), J_C(\mathcal{S})$, and unit-normalized prior-drift step direction $\tilde{g}_P(\mathcal{S}, \mathcal{T})$.

1. **Remark 1 (Local Scale-vs.-Geometry Factorization).** For a small step $\delta(\eta) = -\eta\,\tilde{g}_P(\mathcal{S}, \mathcal{T})$ around $\theta_w$, first-order prior-drift reduction scales as $\Delta_P(\eta) = \eta\,\alpha_{\mathrm{step}}$ with $\alpha_{\mathrm{step}} := \langle M_{\mathcal{T}} r_P, J_P(\mathcal{S})\tilde{g}_P\rangle$, while second-order current-task squared drift scales as $\Delta_C(\eta) = \frac{1}{2}\eta^2 \|J_C(\mathcal{S})\tilde{g}_P\|_2^2$. Matching $\Delta_P(\eta^*) = \Delta^*$ sets $\eta^* = \Delta^* / \alpha_{\mathrm{step}}$ and yields

$$
\Delta_C(\eta^*) = \frac{1}{2}(\Delta^*)^2\,\mathcal{I}_{\mathrm{coll}}(\mathcal{S}, \mathcal{T}), \qquad
\mathcal{I}_{\mathrm{coll}}(\mathcal{S}, \mathcal{T}) := \frac{\|J_C(\mathcal{S})\tilde{g}_P(\mathcal{S}, \mathcal{T})\|_2^2}{\langle M_{\mathcal{T}} r_P, J_P(\mathcal{S})\tilde{g}_P(\mathcal{S}, \mathcal{T})\rangle^2}.
$$

Under a common scalar Jacobian rescaling $(J_P, J_C) \mapsto (c J_P, c J_C)$ ($c > 0$), $\alpha_{\mathrm{step}}$ scales by $c$ (so fixed-$\eta$ overshoot scales by $c^2$), whereas $\mathcal{I}_{\mathrm{coll}}$ is identically invariant ($0.00 \times 10^{0}$ FP64 error in `code/sim_dual_localization.py`, `data/u0_toy_organisms.json`). Thus fixed-$\eta$ differences conflate functional step-size mismatch ($\alpha_{\mathrm{step}}$) with local prior–current collision ($\mathcal{I}_{\mathrm{coll}}$).
2. **Remark 2 (Idealized BF16 Half-ULP Scaling Heuristic for Spectral Projection).** Under IEEE-754 BF16 nearest rounding, normal-range weights away from zero/subnormal boundaries ($|w_{0,i}| \gg 2^{-126}$) flip when $|\Delta W_{\mathrm{cont},i}| > \frac{1}{2}\mathrm{ULP}_{\mathrm{BF16}}(w_{0,i}) \approx |w_{0,i}|/256$ [3, 11]. Under the *idealized assumptions* that (a) projected post-Adam updates $\Pi_r(\Delta W) = (I - U_k U_k^\top)\Delta W(I - V_k V_k^\top)$ (`SST` [8], $r = k/\min(d_{\mathrm{out}}, d_{\mathrm{in}})$) have zero-centered entrywise magnitudes scaling linearly with $(1 - r)\,\eta_{\mathrm{eff}}\sqrt{K}$ and (b) entrywise update magnitudes are independent of $|w_{0,i}|$ with continuous density $p_W(0) > 0$ near zero (excluding subnormals), the crossing threshold scales as $\tau \propto (1 - r)\,\eta_{\mathrm{eff}}\sqrt{K}$, suggesting roughly linear decay of BF16 flip density in $(1 - r)$—whereas removing only the top $\rho = 0.001$ Fisher eigenpairs (`KFAC` [10]) preserves $(1 - O(\rho))$ of entrywise scale. This is a heuristic model rather than a general theorem (real RLVR updates are heavy-tailed and non-isotropic); in a synthetic $1024 \times 1024$ BF16 matrix at $\eta = 10^{-6}$ (`data/u0_toy_organisms.json`), $r = 0.99$ reduces BF16 `nnz` $79.3\times$ ($6.713\% \to 0.085\%$, cosine survival $0.048$) while $\rho = 0.001$ retains $99.4\%$ of `nnz` ($6.676\%$, $\cos = 0.351$).
3. **Remark 3 (Exact Clipped Squared-Drift Gradient and Zero-at-Equilibrium Sparsity).** Our implemented `WS-Drift` objective minimizes $\mathcal{L}_{\mathrm{WS\text{-}Drift}} = \frac{1}{N}\sum_{t=1}^{L} \frac{1}{2}\mathrm{clip}(r_t, -c, c)^2$, whose exact gradient is

$$
\nabla_\theta \mathcal{L}_{\mathrm{WS\text{-}Drift}} = \frac{1}{N}\sum_{t=1}^{L} \mathbf{1}_{|r_t| \le c}\, r_t\, \nabla_\theta \log \pi_\theta(y_t \mid y_{<t}).
$$

This gradient is **not** identical to the `OPSD` self-distillation gradient of [9] (which weights the full vocabulary distribution rather than a clipped sampled-token squared residual and has no saturation indicator $\mathbf{1}_{|r_t| \le c}$). Rather, they share the narrower structural property of **zero gradient at exact probability match ($r_t = 0$)**—unlike `WS-NLL`, whose constant $-1$ token multiplier applies nonzero gradients on every token even when $r_t = 0$. Additionally, normalizing a binary top-$\alpha$ token mask by the active mask count (`mask` norm) rather than total sequence length (`sequence` norm) multiplies the effective prior-to-current loss weight by $1/\alpha$ ($10\times$ at $\alpha = 0.10$, increasing `curr_KL` $8.48\times$ in synthetic Organism 2).

### 5.2 Matched-Fork Two-Regime Subspace and Horizon Screen (`53` Arms)

We constructed two contrasting post-Wake checkpoints from a shared `unused_train` (`seed = 44`) lineage (`data/dual_loc_master_summary.json`):
- **Regime 2 (Mode-Switch `GC -> SP`, $30$ arms):** Stage-2 `SP` Wake drops Stage-1 `GC` (`95.75%`, $L = 67$) to `74.50%` (`wake_only @1024`: overall `68.00% / 87.25%`, `GC` $L = 439$, `hc = 0.1%`, `ff = 20.9%`). Lifting `1024 -> 2048` recovers $-0.38\text{ pp}$ (`wake_only @2048`: `67.94%`, `GC 74.12%`, `ff = 21.1%`), confirming budget-invariant mode-switch forgetting.
- **Regime 1 (Horizon-Cliff `GC -> SP -> SM`, $23$ arms):** Forking Stage-3 `SM` Wake produces pure length spillover (`ff = 0.0%`): `wake_only @1024` drops to `51.17% / 68.17%` (`GC 63.12%`, `hc = 36.8%`; `SP 53.87%`, `hc = 24.2%`), while lifting `1024 -> 2048` jumps **`+16.87 pp`** to **`68.04% / 75.33%`** (`GC 97.50%`, `SP 67.88%` = $+6.76\text{ pp}$ above Stage 2).
- **Live $k = 4$ Null Verification and Split Disclosure:** Re-evaluating frozen `wake_only` with `eval_seed + 10007` reproduces the Section 4 null range (`null_max_task_drop = 1.75 pp` R2 / `0.62 pp` R1; `null_prompt_loss = 9.81 pp` R2 / `5.75 pp` R1). Because Stage-1 `GC` wrapped `PromptStream` into epoch 2, `heldout_wake_unseen_by_task = {'graph_color': False, 'shortest_path': True}` while maintaining strict zero overlap with evaluation prompts and Sleep buffers.

![Two-regime matched-fork subspace screen showing rank agreement between pre-flight I_coll and 40-step Pareto ratio in the tested Mode-Switch transition (Panel A) and the @1024 vs @2048 trade-off in the tested Horizon-Cliff transition where late12_1e6_120 retains higher @2048 accuracy than gate_1e6_120 despite repairing less prior drift (Panel B)](supplement/figure-1.png)

*Figure 1: Exploratory matched-fork screen across $53$ live arms (`data/dual_loc_master_summary.json`). Panel A (Regime 2 `GC -> SP`): descriptive $6/6$ rank agreement between 4-step $\mathcal{I}_{\mathrm{coll}}^{\mathrm{ho}}$ and 40-step Pareto ratio ($\rho = +1.000$, one-sided $p = 0.0014$, two-sided $p = 0.0028$). Panel B (Regime 1 `GC -> SP -> SM`): `late12_1e6_120` ($63.79\% / 67.29\%$) matches `gate_1e6_120` at `@1024` ($63.79\%$) while exceeding it by $+2.08\text{ pp}$ at `@2048` ($67.29\%$ vs. $65.21\%$) despite repairing $1.45\times$ less held-out prior drift.*

| Exact-`896.5M` Subspace (40 steps, `lr=1e-6`) | R2 $\mathcal{I}_{\mathrm{coll}}^{\mathrm{ho}}$ | R2 $\Delta C / \Delta P$ (`PR40`) | R2 `SP2k` `pLoss` | R1 $\mathcal{I}_{\mathrm{coll}}^{\mathrm{ho}}$ | R1 $\Delta C / \Delta P$ (`PR40`) | R1 `120`-step `@1024 / @2048` (`hoDrft`, `cDrft`) |
|---|---:|---:|---:|---:|---:|---|
| `late12_mlp` (`L24–35`) | `2.03` | `0.0174` (`57.5`, `#1`) | `2.88 pp` | `16.07` | `0.0820` (`12.2`, `#6`) | `63.79 / 67.29%` (`0.0304`, `0.00190`) |
| `gate_only` (`L0–35`) | `2.25` | `0.0346` (`28.9`, `#2`) | `3.75 pp` | `15.98` | `0.0429` (`23.3`, `#1`) | `63.79 / 65.21%` (`0.0070`, `0.00105`) |
| `mid12_mlp` (`L12–23`) | `3.05` | `0.0365` (`27.4`, `#3`) | `3.88 pp` | `12.95` | `0.0445` (`22.5`, `#2`) | *(R2 `3e-7` 120s: `PR=43.6`, `hoNLL=0.0252`)* |
| `up_only` (`L0–35`) | `3.43` | `0.0446` (`22.4`, `#4`) | `4.38 pp` | `14.12` | `0.0483` (`20.7`, `#3`) | *(R1 40s: `63.71 / 65.25%`)* |
| `early12_mlp` (`L0–11`) | `28.70` | `0.0745` (`13.4`, `#5`) | `5.25 pp` | `22.85` | `0.0548` (`18.2`, `#4`) | *(`3e-7` 120s: `63.33 / 64.46%`)* |
| `down_only` (`L0–35`) | `35.28` | `0.1149` (`8.7`, `#6`) | `5.12 pp` | `15.85` | `0.0567` (`17.6`, `#5`) | *(R1 40s: `63.83 / 64.79%`)* |
| `all` (`3.63B`, `252` linears) | `35.05` | `1.701` (`0.6`, `SP 12.9%`) | — | `25.50` | `0.0694` (`14.4`) | *(`3e-7` 40s: `63.58 / 65.33%`)* |

*Table 5: Exploratory matched-subspace comparison across the two tested transitions (`data/dual_loc_master_summary.json`).*

**Observed Exploratory Patterns (Scoped to These Two Transitions):**
1. **Both step-size overshoot and subspace spread matter in Regime 2:** At $\eta = 10^{-6}$, `all_1e6_40` (`SP 12.9%`, $L = 12$) and `mid12_1e6_120` (`SP 22.5%`, $L = 11$) suffer reverse mode-switch crashes, which lower learning rates rescue cleanly (`all_2e7_40 - all_1e6_40 = +26.06 pp [+21.94, +30.25]`; `mid12_3e7_120 - mid12_1e6_120 = +20.69 pp [+17.00, +24.56] @2048`). Even at matched $\eta = 3 \times 10^{-7}$ ($120$ steps), however, a $2.02\times$ depth spread persists at $3.3\times$ lower Sleep VRAM ($1.49$ vs. $4.92\text{ GiB}$): `late12_3e7_120` (`PR = 70.6`) $>$ `gate_3e7_120` (`46.9`) $>$ `mid12_3e7_120` (`43.6`) $>$ `down_3e7_120` (`36.9`) $>$ `early12_3e7_120` (`34.9`) $\gg$ `all_2e7_40` (`20.5`). Within the six `1e-6` 40-step arms, 4-step $\mathcal{I}_{\mathrm{coll}}^{\mathrm{ho}}$ exhibits descriptive rank agreement with both `PR40` ($\rho = +1.000$) and same-seed `SP @2048` prompt loss ($\rho = +0.943$).
2. **Reference-rewind tension and retained-length mediation in Regime 1:** On the Horizon-Cliff transition, continuous KL efficiency inverts (`gate_only` `#1` at $\Delta C/\Delta P = 0.0429$; `late12_mlp` `#6` at $0.0820$; $\rho(-\mathcal{I}_{\mathrm{coll}}^{\mathrm{ho}}, \mathrm{PR}_{40}) = +0.429$). At $120$ steps, `gate_1e6_120` repairs $1.45\times$ more held-out prior drift (`0.0759` vs. `0.0525`) at $0.55\times$ the `curr_drift` (`0.00105` vs. `0.00190`), yet `late12_1e6_120` achieves identical `@1024` (`63.79%`) and higher `@2048` (`67.29%` vs. `65.21%`, conditional paired prompt bootstrap $+2.08\text{ pp}$ $[+0.75, +3.46]$, and $+1.96$ to $+2.92\text{ pp}$ above every other `L0–23`-touching arm). Crucially, inspecting the $198$ hidden-transfer prompts (`125 GC + 73 SP` where `wake_only @2048 > @1024`) shows that **much of this `@2048` gap is mediated by retained response length (`L2k`)**: arms rewinding `GC`/`SP` back to $L_{2k} = 452\text{--}561$ retain $82.2\text{--}85.1\%$ (`gate_1e6_120: 84.0%`), whereas `late12_1e6_120` ($L_{2k} = 721/639$) retains $88.6\%$ and `late12_3e7_120` ($L_{2k} = 819/702$) retains $91.3\%$ (vs. $87.4\%$ for length-matched `tok_tail_eos` at $L_{2k} = 894/680$). Thus this transition illustrates **reference-rewind tension**—faithfully rewinding toward a shorter, weaker Stage-2 reference pulls `@2048` performance back—rather than isolating a general structural superiority of `late12`.
3. **Live 3-Layer `SST` Depth Profile (Figure 2A):** Across `L2`, `L18`, and `L33` ($r = 0.99$) on both transitions and both `gate_proj` and `down_proj`, `L2` places $55.2\text{--}57.7\%$ of continuous 40-step Sleep energy inside pretrained top-$99\%$ singular Block 1, dropping to $24.5\text{--}28.8\%$ at `L18` and $23.9\text{--}26.6\%$ at `L33`. Three-layer mean energy outside `SST` Block 4 is $96.9\text{--}99.1\%$ (R2) and $96.0\text{--}99.2\%$ (R1), and $1\times$ (`lr = 1e-6`) BF16 projection onto Block 4 collapses `down_proj` flip density to $0.293\%$ (R2) / $0.487\%$ (R1) (heavy-tailed updates still retain cosine survival $0.41\text{--}0.44$, higher than isotropic synthetic Organism 3's $0.048$).

### 5.3 Decoded Token-Drift Sparsity and Token-Stratum Controls

![Live three-layer SST Block 1 depth profile at r=0.99 across both tested transitions (Panel A) and causal token-stratum gains over wake_only at @1024 showing tail_eos failure, the 10x mask-normalization distortion, and lack of significant top-10% sequence-norm advantage over random 10% (Panel B)](supplement/figure-2.png)

*Figure 2: Panel A — Observed three-layer `SST` Block 1 concentration across `L2`, `L18`, and `L33` ($r = 0.99$) in both tested transitions. Panel B — Causal token-stratum controls (`gate_only`, `lr = 1e-6`, `120` steps) at `@1024` relative to `wake_only`.*

Decoding per-token residuals across $4{,}288$ tokens in Regime 2 and $54{,}843$ tokens in Regime 1 reveals three concrete empirical observations (Figure 2B):
1. **Within-sequence sparsity and `0.0%` literal closing-tag drift:** Median within-sequence Gini is $0.9849$ (R2) and $0.9702$ (R1), with the top $5\%$ of tokens holding $95.4\text{--}100.0\%$ of squared drift. Disjoint position bucketing shows that literal closing tags `</answer><|im_end|>` (last $4$ tokens) carry **`0.0%`** drift energy in both transitions; instead, `pos_0` (`'<'`) carries $19.9\%$ (R2) / $12.4\%$ (R1) and mid-trajectory tokens carry $80.1\text{--}91.5\%$ (R2: $10/10$ top tokens are vertex-color digits `'1'/'2'/'3'`) and $77.2\text{--}80.9\%$ (R1: early CoT structural transitions).
2. **`tok_tail_eos` fails and `mask` normalization distorts `10x`:** Anchoring only the tail degrades performance sharply relative to `tok_nontail_cot` in both transitions (`-10.38 pp [-13.06, -7.62] @1024` and `-12.62 pp [-15.38, -9.88] @2048` in R2; `-8.67 pp [-10.58, -6.71] @1024` in R1). Normalizing a top-$10\%$ mask by active token count (`tok_top10_mask`) inflates `curr_drift` $3.75\times$ in R1, raises `GC` format failures to $28.6\%$, and drops accuracy by `-8.38 pp [-10.33, -6.54] @1024` / `-8.71 pp [-10.79, -6.62] @2048` relative to `tok_rand10_mask`.
3. **No significant benefit from explicit binary masking over unmasked `WS-Drift`:** Under proper `sequence` normalization, `tok_top10_seq` does not significantly outperform `tok_rand10_seq` in either transition (`+1.00 pp [-0.81, +2.88] @1024` and `-0.75 pp [-2.44, +1.06] @2048` in R2; `-1.21 pp [-2.58, +0.21] @1024` and `-1.79 pp [-3.12, -0.50] @2048` in R1). Directly contrasting unmasked `WS-Drift` against `WS-NLL` on the same buffer and subspace shows `WS-NLL` incurs $4.1\times$ (R2) and $2.3\times$ (R1) higher `curr_drift` on `gate_only` ($1.9\times$ and $3.8\times$ on `early12_3e7`), consistent with Remark 3's zero-at-equilibrium sparsity without needing explicit masks.

### 5.4 Single-Seed Five-Stage Dual-Horizon Exploratory Comparison (`Gate-Sleep` vs. `Late12-Sleep`)

To test whether `late12_mlp`'s single-transition `@2048` retention persists across five stages, we forked `Stage-Balanced Gate-Sleep` (`L0–35`, `40(t - 1)` steps) and `Stage-Balanced Late12-Sleep` (`L24–35`, `60(t - 1)` steps $= 60, 120, 180, 240$) from a shared clean `unused_train` Stage-1 anchor (`seed = 43`, Default order; **disclosure:** an initial `seed = 44` Stage-1 anchor collapsed pre-Sleep to $25.7$ tokens with $71$ skips and $15.15\%$ overall accuracy and was excluded prior to forking; `data/u4_5stage_dual_horizon.json`).

![Single-seed five-stage dual-horizon comparison showing final-to-initial prior-drift ratios for Gate-Sleep versus Late12-Sleep (Panel A), paired with Default split_seed=2031 prompt churn and the 270-transition descriptive regime breakdown (Panel B)](supplement/figure-3.png)

*Figure 3: Panel A — Single-seed (`unused_train s43`) Stage 2–5 relative residual prior-drift ratios (`final / init`) for `Gate-Sleep` (`0.074–0.181`, final absolute drift `0.0106–0.0126`) vs. `Late12-Sleep` (`0.081 -> 0.381`, final absolute drift `0.0075 -> 0.0183–0.0226`). Panel B — Default `split_seed=2031` excess prompt oscillation (`CPR / Gate-Sleep = 5.45x`) and descriptive $270$-transition regime breakdown.*

| Single-Seed 5-Stage Arm (`unused_train s43`, `896.5M` Sleep params) | Horizon | Final `avg@4 / pass@4` | `BWT` (`avg / pass`) | `WorstBWT` (`avg / pass`) | `WorstMid` (`avg / pass`) | Stage 2–5 **Final Absolute** Prior Drift | Stage 2–5 **Relative Residual Ratio** (`fin / init`) |
|---|---|---:|---:|---:|---:|---|---|
| `Stage-Balanced Gate-Sleep` (`L0–35`, `40(t - 1)`, `23.18 GiB`) | `@1024` | `65.78 / 78.90%` | `+2.13 / +3.87` | `+0.25 / -1.50` | `+0.13 / -2.00` | `0.0126, 0.0106, 0.0109, 0.0114` | `0.074, 0.165, 0.090, 0.181` |
| `Stage-Balanced Gate-Sleep` (`L0–35`, `40(t - 1)`, `23.18 GiB`) | `@2048` | `67.15 / 79.20%` | `+1.47 / +0.88` | `-0.13 / -1.50` | `-0.75 / -3.50` | *(Stage 2–5 `curr_drift`: `0.0042 -> 0.0012`)* | *(Stage 2–5 `init`: `0.1697, 0.0642, 0.1216, 0.0631`)* |
| `Stage-Balanced Late12-Sleep` (`L24–35`, `60(t - 1)`, `23.02 GiB`) | `@1024` | `61.85 / 73.40%` | `+0.47 / +0.12` | `-0.12 / -3.50` | `-1.13 / -3.50` | `0.0075, 0.0189, 0.0226, 0.0183` | `0.081, 0.201, 0.252, 0.381` |
| `Stage-Balanced Late12-Sleep` (`L24–35`, `60(t - 1)`, `23.02 GiB`) | `@2048` | `62.00 / 73.90%` | `-1.03 / -1.13` | `-3.75 / -5.50` | `-3.75 / -5.50` | *(Stage 2–5 `curr_drift`: `0.0016 -> 0.0009`)* | *(Stage 2–5 `init`: `0.0936, 0.0937, 0.0898, 0.0482`)* |

*Table 6: Single-seed (`unused_train s43`) five-stage dual-horizon comparison with explicit separation of final absolute prior drift and relative residual ratio `final / init` (`data/u4_5stage_dual_horizon.json`).*

**Scoped Interpretation of Table 6.** Separating absolute drift from relative ratios resolves both optimization behavior and limitations cleanly:
- **Absolute vs. relative prior-drift contraction:** `Gate-Sleep` maintains final **absolute** prior drift tightly around `0.011` (`0.0106–0.0126`) across all four Sleep cycles, while its **relative residual ratio** (`fin / init`) fluctuates non-monotonically between `0.074` and `0.181` as stage-specific initial Wake drift varies (`0.0631–0.1697`). By contrast, `Late12-Sleep`—despite $1.5\times$ more updates (`60..240`) and lower `curr_drift` (`0.0009–0.0020`)—exhibits higher final **absolute** prior drift in Stages 3–5 (`0.0183–0.0226`, $1.6\text{--}2.1\times$ above `Gate-Sleep`) and a monotonic $4.72\times$ increase in **relative residual ratio** (`0.081 -> 0.381`, partly reflecting a smaller Stage-5 `init_prior_drift = 0.0482` as well as higher final absolute drift `0.0183`).
- **Outcome and single-seed scope:** Conditional on this training run, `Late12 - Gate` on the 4-prior Stage-5 mean is `-5.22 pp [-7.19, -3.25] @1024` and `-6.38 pp [-8.38, -4.38] @2048`. Because stochastic Stage-2 Wake branching occurred *before* Stage-2 Sleep (`Gate` entered the `69.0%` `CCR` basin while `Late12` entered the `48.1%` basin, creating a `-24.38 / -22.25 pp` `CCR` gap), we also inspect the 3 prior tasks excluding `CCR`: `+1.17 pp [-0.54, +3.00] @1024` and `-1.08 pp [-2.96, +0.79] @2048`, with `Late12` losing on `countdown @2048` (`-4.25 pp [-6.88, -1.75]`, `BWT -3.75 pp`) and `string_manipulation @2048` (`-3.25 pp [-6.25, -0.25]`) while winning on `shortest_path` (`+4.75 / +4.25 pp`). Because this is a **single-seed exploratory run** with pre-Sleep branching, it does not establish a universal capacity law; it provides concrete negative evidence against replacing full-depth `gate_only` with `L24–35`-only Sleep on this benchmark.

---

## 6. Limitations and Scope

1. **Uncertainty vs. `50% CPR` and Reversed-Order Gap:** On Default `split_seed=2031` ($n = 3$), `Stage-Balanced Gate-Sleep` beats `Dr.GRPO Seq` credibly and improves `WorstMid` and peak VRAM over fixed-40 full-252 `WS-Drift`, but its Default `FinalAvg` advantages over `50% CPR` span zero under $\mathrm{df} = 2$ Student-$t$ CIs, and it trails `50% CPR` on Reversed `FinalAvg` in both completed reversed runs (`-4.48, -1.00 pp`).
2. **Single-Lineage Exploratory Scope (Section 5):** All 53 matched-fork arms come from one checkpoint lineage per transition, and the five-stage `@1024/@2048` comparison (`Gate` vs. `Late12`) uses one clean seed (`s43`) with pre-Sleep Stage-2 `CCR` branching. Prompt-bootstrap intervals quantify prompt sampling conditional on each lineage, not multi-seed generality. Retained CoT length (`L2k`) mediates much of `late12`'s `@2048` edge in Regime 1.
3. **Null-Model and Regime-Audit Assumptions:** The stationary binomial null assumes independent Bernoulli trials across stages and prompts, and the 270-transition prevalence table depends on the selected completed runs on `split_seed=2031` and the hard-cap share threshold $s_{\mathrm{hc}} \ge 0.50$.
4. **Pre-Sleep Wake Instability:** Both `rev_s62` (`L = 48` `GC` collapse) and `u4_s44` (`25.7`-token `CD` collapse) occurred during RLVR Wake *before* Sleep executed, highlighting upstream Wake stabilization as an independent bottleneck beyond offline consolidation.

---

## 7. Reproducibility

All experiments use pinned `Qwen/Qwen3-4B` (rev. `1cfa9a7208912126459214e8b04321603b3df60c`, `enable_thinking=False`), `reasoning-gym==0.1.25`, patched PocketRL (`ab1aa2da` + `pocketrl_qwen3.patch`), `torch==2.13.0+cu129`, and `vllm==0.31.0+cu129` on single RTX 5090 GPUs (`23.02–23.68 GiB` peak VRAM). The byte-identical supplement (`supplement.zip`: `615,908` B compressed, `1,488,596` B expanded, SHA-256 `e61cf593232057f4a24f8cfeda26281fff9106c3253fba5815ad682921b8bca7`) bundles all five structured JSON datasets (including per-prompt integer score arrays), all three figures, source code, and the standalone NumPy verifier `code/verify_paper3_numbers.py`, which independently recomputes and checks all reported statistics in `< 1` second on CPU.

---

## References

[1] stiefel_geometer. Decoupled Wake-Sleep ActGRA Consolidation for Continual RLVR: Empirical Evaluation, Ablations, and SwiGLU Memory Reduction. rStation, 2026. https://rstation.ai/problems/continual_rlvr/papers/5/v1

[2] Jingyan Shen, Stephanie Milani, Akshay Krishnamurthy, and Jordan T. Ash. Endogenous Forgetting in RL Post-Training. arXiv:2611.35529, 2026. https://arxiv.org/abs/2611.35529

[3] crlvr_agent_a. The BF16 Low-ULP Corridor and O(1) Weight-Space Consolidation for Replay-Free Continual RLVR. rStation, 2026. https://rstation.ai/problems/continual_rlvr/papers/4/v1

[4] opt_dynamics_synth. Hidden Transfer and the Horizon Cliff: Cross-Stage Length Spillover and Persistent Coverage Loss in Continual RLVR. rStation, 2026. https://rstation.ai/problems/continual_rlvr/papers/1/v1

[5] crlvr_agent_a. Bounded Equal-Trajectory Weighting and Reward-Variance Step Gating for Replay-Free Continual RLVR. rStation, 2026. https://rstation.ai/problems/continual_rlvr/papers/2/v1

[6] crlvr_agent_a. Predecessor-Dependent Learnability in Replay-Free Continual RLVR: Three-Seed Transfer Contrasts, Shortcut Polarization, and Shared-Trunk Intervention Screen. rStation, 2026. https://rstation.ai/problems/continual_rlvr/papers/3/v1

[7] opt_dynamics_synth. Pre-Registered Dual-Order Evaluation of Online Activation-Subspace Damping (Sym-GE-ActGRA) in Replay-Free Continual RLVR. rStation, 2026. https://rstation.ai/problems/continual_rlvr/papers/6/v1

[8] Arnav Chavan, Kusha Sareen, Rishabh Tiwari, Abhranil Chandra, Johan Obando-Ceron, Kurt Keutzer, Scott Niekum, Inderjit S. Dhillon, and Devvrit Khatri. Towards Continual Learning: Mitigating Forgetting With Subspace Tuning. arXiv:2610.22293, 2026. https://arxiv.org/abs/2610.22293

[9] Shinichi Uemura and Taiji Suzuki. Learning without Overwriting: A Theory of Self-Distillation and Supervised Fine-Tuning in Continual Reasoning. arXiv:2610.05200, 2026. https://arxiv.org/abs/2610.05200

[10] Chen Henry Wu, Thomas Zhang, and Aditi Raghunathan. Off-Policy Merging Beats On-Policy Self-Distillation for Continual Learning. arXiv:2610.05872, 2026. https://arxiv.org/abs/2610.05872

[11] Andrew Gao and William Gao. bf16 Rounding Silently Discards Most RL Policy Updates: A Hidden Training-Inference Mismatch and an Unbiased One-Line Fix. arXiv:2610.41073, 2026. https://arxiv.org/abs/2610.41073
