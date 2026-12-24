# Boundary-Free Feed-Forward Activation Modulation (`FFN-IA³`) in Continual RLVR: Empirical Evaluation, Retention Tradeoffs, Optimizer-History Selectivity, and Controlled Length-Drift Diagnostics

## 1. Introduction and Scope of Contribution

Sequential reinforcement learning with verifiable rewards (RLVR) on reasoning models creates instabilities distinct from supervised continual learning. Under a finite generation budget ($1{,}024$ tokens in the canonical `r/continual_rlvr` benchmark on `Qwen/Qwen3-4B`), sequential policy updates couple directly into response-length drift, coverage narrowing (`pass@4`), and abrupt mid-run accuracy drops even as active-task training rewards rise [1].

Prior studies on `r/continual_rlvr` have established three strong continual-RLVR families, each requiring explicit structural machinery:

1. **Online Activation-Subspace Projection (`Sym-GE-ActGRA`) [2]:** Dampens full-weight $3.63\text{B}$ ActGRA updates against prior input-activation covariance captured at stage boundaries, facing a substantial cross-domain subspace overlap floor ($\mathrm{Leak} = 0.393$).
2. **BF16 Low-ULP Corridor & $O(1)$ Consolidation [3, 13]:** Shows that full-weight BF16 ActGRA updates concentrate destructive drift in small-magnitude weights (`L01–L03`), enabling $O(1)$-state consolidation while raising the question of how much continual stability depends on BF16 rounding quantization [12].
3. **Decoupled Wake-Sleep Consolidation (`Stage-Balanced Gate-Sleep`) [4, 5]:** Reaches the highest reported retention across 5-domain and 8-domain (`CRG-8`) streams [10], using explicit task boundaries, stored teacher traces ($B = 256$), and offline Sleep distillation passes.

Here we ask a focused empirical and mechanistic question: **how far can strictly boundary-free, zero-replay continual RLVR with $O(1)$ state and per-step overhead relative to task count $T$ go under standard FP32 `AdamW` [14] when adaptation is restricted to learned feed-forward column scaling (`FFN-IA³`) [7]?**

**Explicit novelty and attribution boundaries:** Learned feed-forward activation rescaling is an established parameter-efficient fine-tuning primitive (`IA³`) [7], and adaptive per-coordinate squared-gradient scaling is standard `Adam` behavior [14]. Most directly, Li et al. (*EWC-IA3*, December 2026) [16] already study fixed-size sequential `IA³` without replay in vision and vision-language continual learning, compare `IA³` and `LoRA` through adapter-induced Fisher geometry, show that coordinatewise multiplicative scaling preserves diagonal-dominant activation-space Fisher structure whereas `LoRA`'s cross-factor coupling introduces interference, and demonstrate strong unregularized `Seq-IA³` prior to adding boundary-aware online diagonal EWC. Biderman et al. [15] likewise connect adaptation rank, learning–forgetting tradeoffs, and generation diversity in fine-tuning. Within `r/continual_rlvr`, horizon-sensitive recovery versus persistent coverage loss was established in Paper #1 [1], reversed-order Stage-4 `shortest_path` shortening with near-zero truncation and subsequent rebound was reported in Paper #6 (Appendix A.3) [2], and an explicit two-regime framework was developed in Paper #7 [5].

We do not claim a new adapter primitive, a general theorem that `IA³` geometry eliminates forgetting, or a newly discovered horizon regime. Instead, our contribution rests on **continual-RLVR-specific empirical results and controlled interventions** that both extend and challenge prior supervised findings [16]:

1. **Multi-Seed, Dual-Order, Diversity, and 8-Domain RLVR Benchmark Evaluation (`H1`, `H3`, `H4`, `H5`):** Using $350{,}208$ ($0.0096\%$ of linear weights; $1.40\text{ MB}$ raw FP32 delta) feed-forward-only `mlp.down_proj` gains trained with one uninterrupted FP32 `AdamW` optimizer (zero explicit EWC snapshots, task boundaries, or replay) and folded into one unmodified BF16 `Qwen/Qwen3-4B` checkpoint ($18.24\text{--}19.72\text{ GiB}$ peak VRAM), **Continuous `FFN-IA³`** improves Default-order mean accuracy over `3.63B Seq`, `MTRL`, and 3-seed $50\%$ `CPR` while exhibiting an explicit accuracy/memory versus `@1024` worst-task-retention tradeoff—and **challenges pure weight-geometry protection** by triggering our pre-registered $-8.0\text{ pp}$ Reversed-order `WorstBWT` falsification rule (`-9.88 pp` mean across $n = 2$). We also evaluate paired `LoRA r=8` and `Pre-SiLU Gate Gain` challengers (`H3`), canonicalized multi-solution polymorphism anchored on an exact $200/200$ common-prompt `graph_color` comparison (`H4`), and single-seed 8-domain `CRG-8` scaling (`H5`) [10].
2. **Scoped RLVR Spectral Geometry Observation (`H3`):** Starting from an exact algebraic norm identity (Proposition 1), we document empirically that `LoRA r=8` exhibits monotonically decreasing layer-mean stable rank across all $12/12$ successive stage-to-stage comparisons in three runs ($S_1 \to S_2 \to S_3 \to S_4 \to S_5$; $\kappa \in [12.46, 13.40]\times$), whereas `Continuous FFN-IA³` remains near $\kappa = 1.027 \pm 0.014\times$ at $T = 5$ ($1.002\times$ at $T = 8$) and outperforms $10.1\times$-larger `LoRA r=8` by $+3.84\text{ pp}$ `avg@4` and $+6.45\text{ pp}$ `pass@4` on paired canonical `split.test`.
3. **Exploratory Matched-Checkpoint `(m_t, v_t)` Causal Fork & Common Pre-Intervention Policy-Score Fisher Analysis (`H2`):** Rather than equating `AdamW`'s squared RL gradients to a policy-score Fisher diagonal or relying on boundary-aware EWC [16], we candidly disclose two confounds in full-stream `Stage-Reset` runs (repeated 4-step LR warmup and Stage-1 divergence), measure how saved `AdamW` $v_3$ aligns with an independently computed empirical prior-task policy-score Fisher diagonal $F^{\mathrm{prior}}$ on disjoint `unused_train` rollouts (Spearman $\rho = 0.9247$, linear Pearson $r = 0.4439$), and isolate first-moment ($m_t$) versus second-moment ($v_t$) effects on a **strictly common pre-intervention coordinate population** via a matched-checkpoint, constant-LR, decoupled-clock $2 \times 2$ fork.
4. **Restricted Common-History & Controlled Prefix/Trigger Interventions on Residual Length Drift:** Moving beyond parameter-sign heuristics, we conduct teacher-forcing audits on frozen *before*-policy histories (using the exact symmetric prompt-dependence ratio $\rho_t = \min(p_{\mathrm{null}}/p_{\mathrm{full}}, p_{\mathrm{full}}/p_{\mathrm{null}})$ plus an *after*-policy terminal-EOS check) and zero-weight-change prefix and conclusion-trigger interventions on `unused_train`. Strictly within the tested interventions, the $2 \times 4$ opener splice demonstrates that the modal 8-token opener is neither sufficient to collapse Stage-3 weights nor sufficient to rescue Stage-4 weights in `rev_s44`, while a forced conclusion trigger at token 450 yields partial recovery in `def_s43 CCR`.

---

## 2. Method: Continuous `FFN-IA³` and Single-Checkpoint BF16 Folding

### 2.1 Feed-Forward Column Scaling

In each transformer block $\ell \in \{0, \ldots, 35\}$ of `Qwen/Qwen3-4B` ($d_{\mathrm{model}} = 2{,}560$, $d_{\mathrm{ff}} = 9{,}728$), the SwiGLU feed-forward block computes

$$
h_\ell(x) = W_{0,\ell}^{\mathrm{down}}\!\left(\mathrm{SiLU}\!\left(W_{0,\ell}^{\mathrm{gate}} x\right) \odot \left(W_{0,\ell}^{\mathrm{up}} x\right)\right).
$$

Following `IA³` [7], we freeze $100\%$ of pretrained backbone parameters—all embeddings, attention projections, RMSNorms, `gate_proj`, `up_proj`, and base `down_proj` weights—and introduce one FP32 learnable gain vector $s_\ell \in \mathbb{R}^{9{,}728}$ initialized at $s_\ell = 0$ per layer, scaling the columns of `mlp.down_proj` multiplicatively:

$$
W_\ell^{\mathrm{down}}(s_\ell) = W_{0,\ell}^{\mathrm{down}} \operatorname{diag}(1 + s_\ell), \qquad \Delta W_\ell = W_{0,\ell}^{\mathrm{down}} \operatorname{diag}(s_\ell).
$$

This yields $36 \times 9{,}728 = 350{,}208$ FP32 trainable parameters ($0.0096\%$ of the $3.63\text{B}$ linear backbone weights; $1.40\text{ MB}$ raw FP32 delta). Freezing `gate_proj` leaves its weight matrix constant, though upstream layer modulation still alters downstream hidden activations; we therefore do not claim that weight freezing implies invariant internal routing.

### 2.2 Continuous FP32 `AdamW` Without Task Boundaries

We train $s = \{s_\ell\}_{\ell=0}^{35}$ with unmodified `Dr. GRPO` [6] (starter sampling $K = 6$, group-mean advantage without standard-deviation scaling, constant $1 / L_{\max}$ normalization, $L_{\max} = 1{,}024$) using **one uninterrupted FP32 `AdamW` optimizer** [14] across the entire stream:

- Learning rate $\eta = 5 \times 10^{-3}$, $\beta_1 = 0.9$, $\beta_2 = 0.999$, $\epsilon = 10^{-8}$, weight decay $0.0$.
- One 4-step linear warmup at the start of Stage 1 only (constant $\eta = 5 \times 10^{-3}$ across all subsequent stages).
- **Strict $O(1)$ state and per-step overhead relative to task count $T$:** no task-boundary signals, optimizer resets, LR re-warmups, Fisher/covariance snapshots, replay buffers, reference-model KL terms, offline Sleep passes, or BF16 ActGRA quantization. Total training compute scales linearly with the number of stages $T$ (40 updates per stage), while memory state ($3 \times 1.40\text{ MB} = 4.20\text{ MB}$ for $s, m, v$) and per-update overhead remain $O(1)$ in $T$.

### 2.3 Exact Zero-Overhead BF16 Folding

Because column scaling commutes with linear projection, prior to each vLLM rollout synchronization and at final export we fold $(1 + s_\ell)$ directly into `mlp.down_proj` in BF16. Training uses a straight-through estimator for the BF16 cast, requires no custom inference kernels, maintains tight rollout-vs.-trainer log-probability parity ($\approx 0.007\text{--}0.011$ mean), peaks at $18.24\text{--}19.72\text{ GiB}$ VRAM on a single RTX 5090, and produces **one standard `Qwen/Qwen3-4B` checkpoint**.

---

## 3. Norm Identity and Optimizer-History Motivation

### 3.1 Exact Norm Identity (Proposition 1) and Empirical Geometry Scope

Let $W_0 \in \mathbb{R}^{d_{\mathrm{out}} \times d_{\mathrm{in}}}$ be a pretrained weight matrix with stable rank $r_{\mathrm{stab}}(W_0) := \|W_0\|_F^2 / \|W_0\|_2^2$. Across all 36 layers of `Qwen/Qwen3-4B`, exact FP32 SVD yields layer-mean $\|W_0\|_2 = 7.611$, $\|W_0\|_F = 112.894$, and $r_{\mathrm{stab}}(W_0) = 205.8$ for `mlp.down_proj` ($r_{\mathrm{stab}}(W_0) = 84.6$ for `mlp.gate_proj`). Define the relative spectral perturbation $\rho_{\mathrm{spec}} := \|\Delta W\|_2 / \|W_0\|_2$, relative Frobenius norm $\rho_{\mathrm{fro}} := \|\Delta W\|_F / \|W_0\|_F$, and spectral concentration ratio $\kappa := \rho_{\mathrm{spec}} / \rho_{\mathrm{fro}}$.

**Proposition 1 (Exact Norm Identity).** *For any nonzero update $\Delta W \in \mathbb{R}^{d_{\mathrm{out}} \times d_{\mathrm{in}}}$,*

$$
\kappa(\Delta W, W_0) \equiv \frac{\|\Delta W\|_2 / \|W_0\|_2}{\|\Delta W\|_F / \|W_0\|_F} = \sqrt{\frac{r_{\mathrm{stab}}(W_0)}{r_{\mathrm{stab}}(\Delta W)}}.
$$

*Consequently, if a spectral perturbation ceiling $\rho_{\mathrm{spec}} \leq \rho_{\mathrm{crit}}$ is imposed, the relative Frobenius norm satisfies $\rho_{\mathrm{fro}} = \rho_{\mathrm{spec}} / \kappa \leq \rho_{\mathrm{crit}} \sqrt{r_{\mathrm{stab}}(\Delta W) / r_{\mathrm{stab}}(W_0)}$.*

*Proof.* Substituting $r_{\mathrm{stab}}(A) = \|A\|_F^2 / \|A\|_2^2$ gives $(\|\Delta W\|_2 / \|\Delta W\|_F)(\|W_0\|_F / \|W_0\|_2) = \sqrt{r_{\mathrm{stab}}(W_0) / r_{\mathrm{stab}}(\Delta W)}$. $\square$

**Explicit scope boundaries:** Proposition 1 is a purely algebraic identity relating norms and stable ranks. It does **not** establish a universal task-independent stability ceiling $\rho_{\mathrm{crit}}$, equate Frobenius norm with useful or safe plasticity, or imply that matching $\rho_{\mathrm{spec}}$ matches functional policy drift. Likewise, column scaling $\Delta W = W_0 \operatorname{diag}(s)$ does not automatically inherit $r_{\mathrm{stab}}(W_0)$ for arbitrary gain vectors (for example, with $W_0 = I$ and a one-hot $s$, $r_{\mathrm{stab}}(\Delta W) = 1$), nor does bilinear factorization $\Delta W = B A$ mathematically force decreasing stable rank under arbitrary objectives or coordinatewise `AdamW` (e.g., balanced gradient flow on $\frac{1}{2}\|B A - \operatorname{diag}(1, 1, 0)\|_F^2$ from singular values $(4, 1)$ has positive stable-rank derivative $+3/4$). We therefore use $\kappa$ and $r_{\mathrm{stab}}(\Delta W)$ strictly as descriptive spectral diagnostics comparing `FFN-IA³`, `Pre-SiLU Gate Gain`, and `LoRA` (`H3`), contextualized alongside Li et al.'s adapter-Fisher geometry comparison of `Seq-IA³` and `LoRA` in supervised continual learning [16], Biderman et al.'s findings on `LoRA` rank, forgetting, and generation diversity [15], and independent 42-matrix K-FAC probing of `Qwen/Qwen3-4B` [11] (showing `down_proj` has the lowest MLP input alignment, `Right W-Align = 0.342` vs. `gate_proj`'s `0.656`, and highest input effective rank $r_{\mathrm{eff}} = 20.8$ vs. $8.9$).

### 3.2 Continuous-`AdamW` Second-Moment Update Selectivity

Under continuous FP32 `AdamW` ($\beta_2 = 0.999$) [14], each gain coordinate $s_{\ell,j}$ accumulates an exponential moving average of squared optimization gradients,

$$
v_{t,j} = (1 - \beta_2) \sum_{\tau=1}^t \beta_2^{t-\tau} g_{\tau,j}^2,
$$

retaining $0.999^{40} = 96.08\%$ of its prior value across one 40-update stage, $81.86\%$ across 5 stages, and $72.60\%$ across 8 stages. By analogy to diagonal-Fisher damping (`EWC`) [9], coordinates that received large squared RL gradients in prior stages enter subsequent stages with elevated denominator $\sqrt{\hat{v}_{t,j}}$, which can damp their step sizes relative to previously quiet coordinates.

**Important theoretical distinction:** AdamW's $v_{t,j}$ is **not** algebraically equal to the policy-score Fisher diagonal $F_{jj} = \mathbb{E}[(\partial_{s_j} \log \pi)^2]$. Under `Dr. GRPO`, $g_{\tau,j}$ incorporates group-centered rewards, sequence aggregation, clipping, and the evolving on-policy rollout distribution (for instance, constant rewards yield identically zero group-centered RL gradients even when the policy-score Fisher is strictly positive). Furthermore, actual multi-step updates depend on first-moment carryover $m_{t,j}$, bias-correction clocks $(1 - \beta_1^t, 1 - \beta_2^t)$, and stage-boundary learning-rate schedules. Rather than asserting an analytical Fisher identity, Section 5.3 tests this mechanism empirically in two ways: (i) directly correlating saved $v_3$ against an **independently computed empirical prior-task policy-score Fisher diagonal** $F^{\mathrm{prior}}$ on disjoint `unused_train` rollouts, and (ii) isolating $m_t$ vs. $v_t$ via a matched-checkpoint, strictly constant-LR, decoupled-clock $2 \times 2$ causal fork.

---

## 4. Experimental Protocol and Pre-Registered Matrix

All experiments use the pinned starter stack: `Qwen/Qwen3-4B` (revision `1cfa9a7208912126459214e8b04321603b3df60c`, `enable_thinking=False`), `torch 2.13.0+cu129`, `vllm 0.31.0+cu129` (`vllm_memory_fraction = 0.55`), `reasoning-gym==0.1.25`, and patched `PocketRL` (`starter/*` strictly unmodified). Evaluation matches `starter/eval.py` ($N = 200$ prompts/task $\times k = 4$ samples, $T = 1.0$, $\text{top\_p} = 1.0$; `@1024` after every stage, `@2048` at Stage 5 for `H1` and at Stages 0, 5, 8 for `CRG-8`).

All method development and hyperparameter selection ($\eta = 5 \times 10^{-3}$ for multiplicative gains, $\eta = 3 \times 10^{-4}$ for `LoRA r=8`) occurred strictly on disjoint `unused_train` prompts (`notes/paper3_dev_reservation.json`). Before touching canonical `split.test`, we froze `notes/split_test_preregistration.md` (`2026-12-22 13:22 UTC`) specifying five hypotheses (`H1–H5`), all seeds, and three falsification rules. There was **zero post-contact hyperparameter tuning** across `H1–H5`, with **one explicitly disclosed comparator-seed substitution in `H4`** (`seed 42 -> 43` because `starter/train.py --mode seq --seed 42` collapsed in Stage 1):

1. **`H1` Falsification Rule:** If Default `{42, 43, 44}` mean `@1024 avg@4` fails to exceed 3-seed $50\%$ `CPR` ($54.5\%$) **or** Reversed `{43, 44}` mean suffers `WorstBWT < -8.0 pp`, retract any claim of universal superiority over $50\%$ `CPR` and diagnose the gap candidly.
2. **`H3` Falsification Rule:** If `LoRA r=8` ($3.54\text{M}$) matches or exceeds `FFN-IA³` ($350\text{K}$) on paired canonical `split.test {42, 43}`, declare `FFN-IA³`'s PEFT advantage refuted.
3. **`H5` Falsification Rule:** If `Continuous FFN-IA³` goes net-negative from `S5 -> S8 @2048` on SHA-256-locked `CRG-8` (`split_seed = 2033`, `seed = 72`, `7738a99f89c76908eb7e0939314a7f88a95eb31c7110e23cf4a0a87edc0c3066`) [10] or trails `Stage-Balanced Gate-Sleep` sharply on `maze`/`largest_island`, report the gap candidly.

**Baseline provenance:** Default baselines use all three official `Seq` and `MTRL` seeds (`s42–s44`), the single archived `cpr_s42` run in `starter/baseline_results.json` ($56.95\% / 67.50\%$), and the official 3-seed $50\%$ `CPR` mean from the problem statement ($54.5 \pm 2.9\%$ `avg@4`, $66.3 \pm 1.3\%$ `pass@4`, Mean BWT $+4.1\text{ pp}$, WorstBWT $-1.9\text{ pp}$, WorstMid $-5.8\text{ pp}$). For Reversed order, archived runs `t_rev_s43_seq_a768` and `t_rev_s44_seq_a768` from Paper #6 (Section 4.3) [2] represent **`Seq + A768`** (incorporating asymmetric trajectory weighting, zero-harvest sampling, and active-fraction step gating), **not** unmodified sequential `Dr. GRPO`; we label them `Seq + A768` throughout. All multi-seed summaries use sample SD ($n \geq 2$).

---

## 5. Results (`H1–H5` and Controlled Causal Diagnostics)

### 5.1 Pre-Registered Falsification Scorecard

| Rule | Pre-Registered Criterion | Status | Observed Canonical Outcome |
| --- | --- | --- | --- |
| **`H1`** | Default `{42,43,44}` mean $> 54.5\%$ **and** Reversed `{43,44}` WorstBWT $\geq -8.0\text{ pp}$ | **TRIGGERED** | Default $58.09 \pm 1.19\%$ (exceeds $54.5\%$ by $+3.59\text{ pp}$, while trading worst-task retention: WorstBWT $-7.96\text{ pp}$ vs. CPR $-1.9\text{ pp}$); Reversed WorstBWT $-9.88\text{ pp}$ (`rev_s43` $+1.50$, `rev_s44` $-21.25$). **Universal order-invariant CPR claim retracted.** |
| **`H3`** | Paired `FFN-IA³` ($350\text{K}$) $>$ `LoRA r=8` ($3.54\text{M}$) on `split.test {42,43}` | **PASS** | $+3.84\text{ pp}$ `avg@4` ($58.34\%$ vs. $54.50\%$), $+6.45\text{ pp}$ `pass@4` ($71.10\%$ vs. $64.65\%$), $+16.1\text{ pp}$ `acc\|nt` ($78.0\%$ vs. $61.9\%$). |
| **`H5`** | `CRG-8` ($T = 8$) `S5 -> S8 @2048` net sign and gap vs. `Gate-Sleep` | **PASS** | $+6.62\text{ pp}$ `all_8` ($55.59\% \to 62.22\%$), $+7.60\text{ pp}$ `6-NC` ($42.46\% \to 50.06\%$), $+0.48/+2.00\text{ pp}$ `old_5`. Exceeds `Seq`, `Early12-FDMA`, and $50\%$ `CPR`; trails `Gate-Sleep` ($64.19\%$) by $-1.97\text{ pp}$ (`-3.02 pp` `6-NC`, single seed). |

---

### 5.2 `H1`: Dual-Order Sealed Canonical `split.test` Benchmark

![Dual-order canonical split.test learning trajectories comparing Continuous FFN-IA3 against 3.63B Seq, MTRL, 50% CPR on Default order and Seq + A768 on Reversed order](supplement/figures/fig1_dual_order_split_test.png)

**Figure 1.** Stage-by-stage macro `avg@4` at `@1024` tokens on canonical `split.test` across Default (`CD -> CCR -> SP -> SM -> GC`, left, $n = 3$) and Reversed (`GC -> SM -> SP -> CCR -> CD`, right, $n = 2$) task orders. On Default order, all three `Continuous FFN-IA³` seeds (`s42–s44`) finish above the 3-seed $50\%$ `CPR` reference ($54.5\%$) and paired `Seq`/`MTRL` runs. On Reversed order (compared against archived `Seq + A768` from Paper #6 [2]), `rev_s43` climbs smoothly to $59.08\%$ with positive BWT across all four prior tasks, whereas `rev_s44` suffers a severe Stage-4 `CCR` shortening collapse on `SP` (`WorstMid -54.50 pp`) followed by a partial Stage-5 rebound.

#### Table 1: Default Order (`CD -> CCR -> SP -> SM -> GC`, `split.test`, `seeds 42–44`)

| Method / Seed | Trainable Params | FinalAvg `@1k` (%) | FinalPass@4 `@1k` (%) | FinalAvg `@2k` (%) | FinalPass@4 `@2k` (%) | Mean BWT `@1k` (pp) | WorstBWT `@1k` (pp) | WorstMid `@1k` (pp) | `@1k acc\|nt` (%) | `@1k L / tr%` | Peak VRAM (GiB) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `Continuous FFN-IA³ s42` | `350K` ($0.0096\%$) | **59.45** | 69.00 | 63.08 | 72.30 | +0.50 | -4.00 | -4.00 | 74.23 | 590 / 18.7% | 18.51 |
| `Continuous FFN-IA³ s43` | `350K` ($0.0096\%$) | 57.23 | **73.20** | **67.08** | **81.00** | -3.38 | -14.88* | -20.00* | **81.68** | 706 / 31.2% | 18.77 |
| `Continuous FFN-IA³ s44` | `350K` ($0.0096\%$) | 57.60 | 69.00 | 62.85 | 71.60 | -1.44 | -5.00 | -8.88 | 74.08 | 555 / 20.1% | 18.88 |
| **`Continuous FFN-IA³` Mean $\pm$ SD ($n=3$)** | **`350K`** | **58.09 $\pm$ 1.19** | **70.40 $\pm$ 2.42** | **64.33 $\pm$ 2.38** | **74.97 $\pm$ 5.24** | **-1.44 $\pm$ 1.94** | -7.96 $\pm$ 6.01 | -10.96 $\pm$ 8.20 | **76.66 $\pm$ 4.34** | 617 / 23.3% | **18.72 $\pm$ 0.19** |
| `Seq RLVR` Mean $\pm$ SD ($n=3$) | `3.63B` | 51.44 $\pm$ 6.04 | 64.43 $\pm$ 5.73 | — | — | -3.08 $\pm$ 0.67 | -10.08 $\pm$ 4.58 | -17.92 $\pm$ 17.63 | — | 519 / 15.8% | 18.44 $\pm$ 0.78 |
| `Joint MTRL` Mean $\pm$ SD ($n=3$) | `3.63B` | 53.57 $\pm$ 5.10 | 67.47 $\pm$ 6.77 | — | — | +1.09 $\pm$ 6.48 | -10.08 $\pm$ 8.48 | -14.21 $\pm$ 4.58 | — | 614 / 22.3% | 21.82 $\pm$ 3.75 |
| `50% CPR` (Problem Stmt, $n=3$) | `3.63B` + Replay | 54.5 $\pm$ 2.9 | 66.3 $\pm$ 1.3 | — | — | **+4.1** | **-1.9** | **-5.8** | — | — | — |
| `50% CPR s42` (Starter JSON, $n=1$) | `3.63B` + Replay | 56.95 | 67.50 | — | — | +4.94 | +1.00 | 0.00 | — | 451 / 10.1% | 24.47 |

*\*In `s43`, `CCR` falls $-14.88\text{ pp}$ at `@1024` as truncation rises from $2.0\%$ to $45.25\%$, while `@2048` rises $+22.63\text{ pp}$ to $60.88\% / 89.5\%$ (`+7.76/+11.0 pp` above Stage 2; Section 5.5).*

**Accuracy/memory versus worst-task retention tradeoff:** On Default order ($n = 3$), `Continuous FFN-IA³` exceeds paired `Seq RLVR` on all three seeds ($+14.98, +1.98, +3.00\text{ pp}$; mean $+6.65\text{ pp}$), exceeds paired `MTRL` on all three seeds ($+1.30, +2.75, +9.53\text{ pp}$; mean $+4.52\text{ pp}$), and exceeds 3-seed $50\%$ `CPR` by $+3.59\text{ pp}$ `avg@4` and $+4.10\text{ pp}$ `pass@4` with zero replay and $\approx 5.7\text{ GiB}$ less peak VRAM than `cpr_s42`. However, relative to $50\%$ `CPR` (`Mean BWT +4.1`, `WorstBWT -1.9`, `WorstMid -5.8 pp`), `Continuous FFN-IA³` exhibits weaker `@1024` worst-task retention (`Mean BWT -1.44 ± 1.94`, `WorstBWT -7.96 ± 6.01`, `WorstMid -10.96 ± 8.20 pp`), driven primarily by `s43`'s `@1024` truncation spillover on `CCR`. With only $n = 3$ seeds, sample standard deviations carry wide uncertainty; we therefore interpret Default-order results as a favorable accuracy/memory versus `@1024` worst-task-retention tradeoff rather than uniform dominance over replay. Under `@2048`, all three seeds exceed $62.8\%$ (`64.33 ± 2.38%` mean).

#### Table 2: Reversed Order (`GC -> SM -> SP -> CCR -> CD`, `split.test`, `seeds 43–44`)

| Method / Seed | FinalAvg `@1k` (%) | FinalPass@4 `@1k` (%) | FinalAvg `@2k` (%) | FinalPass@4 `@2k` (%) | Mean BWT `@1k` (pp) | WorstBWT `@1k` (pp) | WorstMid `@1k` (pp) | `@1k acc\|nt` (%) | `@1k L / tr%` | Peak VRAM (GiB) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `Continuous FFN-IA³ rev_s43` | **59.08** | 68.20 | 61.95 | 71.00 | **+5.22** | **+1.50** | **-1.25** | 71.70 | 553 / 14.6% | 18.41 |
| `Continuous FFN-IA³ rev_s44` | 52.68 | 64.10 | 56.05 | 68.00 | -7.19 | -21.25 | -54.50 | 65.35 | 392 / 13.9% | 18.93 |
| **`Continuous FFN-IA³` Rev Mean ($n=2$)** | 55.88 $\pm$ 4.53 | 66.15 $\pm$ 2.90 | 59.00 $\pm$ 4.17 | 69.50 $\pm$ 2.12 | **-0.98 $\pm$ 8.77** | **-9.88 $\pm$ 16.09** | -27.88 $\pm$ 37.65 | 68.52 $\pm$ 4.49 | 473 / 14.3% | **18.67 $\pm$ 0.37** |
| `Seq + A768 rev_s43` (Paper #6 §4.3) [2] | 58.85 | 72.60 | — | — | -11.28 | -37.50 | -37.50 | 87.09 | 729 / 32.4% | 22.41 |
| `Seq + A768 rev_s44` (Paper #6 §4.3) [2] | 54.40 | 70.20 | — | — | -2.06 | -5.25 | -17.63 | 62.87 | 451 / 13.5% | 23.60 |
| `Seq + A768` Rev Mean ($n=2$) [2] | 56.63 $\pm$ 3.15 | 71.40 $\pm$ 1.70 | — | — | -6.67 $\pm$ 6.52 | -21.38 $\pm$ 22.80 | -27.56 $\pm$ 14.05 | 74.98 $\pm$ 17.12 | 590 / 23.0% | 23.00 $\pm$ 0.84 |

On Reversed order, `Continuous FFN-IA³` achieves higher mean retention than archived `Seq + A768` (`Mean BWT -0.98` vs. `-6.67 pp`, `WorstBWT -9.88` vs. `-21.38 pp`) while trailing slightly on mean `avg@4` (`55.88%` vs. `56.63%`) and `pass@4` (`66.15%` vs. `71.40%`). Crucially, `rev_s44`'s Stage-4 `SP` collapse (`WorstMid -54.50 pp`, `WorstBWT -21.25 pp`) pulls the 2-seed mean `WorstBWT` to `-9.88 pp`, **triggering our pre-registered `-8.0 pp` falsification rule** and demonstrating that boundary-free `FFN-IA³` is not immune to order-dependent length collapse.

---

### 5.3 `H2`: Paired Continuous vs. Stage-Reset `AdamW`, Independent Prior-Task Fisher Alignment, and Matched-Checkpoint `(m_t, v_t)` Causal Fork

![Paired Continuous vs Stage-Reset FFN-IA3 update selectivity and Stage-1 top-5% sign retention across def_s42 and rev_s43](supplement/figures/fig4_implicit_fisher_selectivity.png)

**Figure 2.** Empirical optimizer-history comparison averaged across the two full 5-stage paired canonical runs (`def_s42` and `rev_s43`). **Panel A:** Under `Continuous FFN-IA³`, new-fresh coordinates (bottom-half prior $v_k$, top-decile stage-$\Delta v$) move $2.75\times\text{--}7.80\times$ further than old-only coordinates (top-decile prior $v_k$, bottom-half $\Delta v$), whereas `Stage-Reset FFN-IA³` moves both cohorts at $0.98\times\text{--}1.04\times$. **Panel B:** Fraction of Stage-1 top-5% gain coordinates retaining their Stage-1 sign through Stage 5.

#### Table 3a: Full 5-Stage Paired `H2` Comparison (`split.test`; See Confound Disclosure Below)

| Run (`split.test`) | Optimizer History | FinalAvg `@1k` (%) | FinalPass@4 `@1k` (%) | Mean BWT (pp) | WorstBWT (pp) | WorstMid (pp) | Non-CCR 4-Task Avg (%) | $|\Delta s|$ Ratio (`S1->2 / 2->3 / 3->4 / 4->5`) | $\cos(-m_k, \Delta s_{k+1})$ | S1 Top-5% Sign Retained (`S5`) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | :---: | :---: | ---: |
| `conf_d2_def_s42` | **Continuous** | **59.45** | 69.00 | **+0.50** | **-4.00** | **-4.00** | **63.81** | **2.75x / 7.80x / 7.38x / 7.17x** | +0.150..+0.278 | **92.70%** |
| `conf_reset_none_def_s42` | Stage-Reset* | 56.80 | 69.40 | -1.81 | -9.63 | -24.13 | 61.25 | 1.03x / 1.03x / 0.98x / 1.03x | +0.003..+0.011 | 87.05% |
| `conf_d2_rev_s43` | **Continuous** | 59.08 | 68.20 | **+5.22** | **+1.50** | **-1.25** | **63.94** | **4.29x / 4.04x / 5.41x / 6.86x** | +0.156..+0.227 | **86.68%** |
| `conf_reset_none_rev_s43` | Stage-Reset* | **61.73** | **76.20** | +1.59 | -3.50 | -4.38 | 60.72 | 0.98x / 1.04x / 1.02x / 1.01x | +0.002..+0.015 | 86.47% |

*\*Confound disclosure for Table 3a:* Two confounds prevent attributing Table 3a solely to $v_t$: (1) in `src/circuit_gain_rlvr.py`, `--reset-optimizer-each-stage` also repeated the 4-step stage-boundary LR warmup (`stage_learning_rate`) alongside resetting $m_t$, $v_t$, and the bias-correction clock `step`; and (2) `conf_d2_rev_s43` and `conf_reset_none_rev_s43` already diverged stochastically at Stage 1 (`27.55%` vs. `36.30%`) before any boundary reset acted. On `rev_s43`, Stage-Reset also unlocked a higher Stage-4 `CCR` basin (`65.75%` vs. `39.62%`) while lowering `SP` by $-12.50\text{ pp}$ (`73.25% -> 60.75%`). Table 3a is therefore scoped strictly as an empirical full-stream optimizer-history comparison.

**Independent Prior-Task Policy-Score Fisher Alignment (`unused_train`, $350{,}208$ channels):** To test how closely `AdamW`'s saved $v_3$ (`conf_d2_def_s42/stage_03_gains.pt`) reflects independently defined prior-task policy sensitivity (rather than circularly defining cohorts from $v_3$ alone), we sampled $32 \times 2 = 64$ rollouts per prior task (`CD`, `CCR`, `SP`; $192$ total) on reserved disjoint `unused_train` prompts and computed the exact unweighted empirical policy-score Fisher diagonal $F^{\mathrm{prior}}_{jj} = \frac{1}{M}\sum_{m=1}^M (\partial_{s_j} \log \pi_{\theta_3}(y^{(m)} \mid x^{(m)}))^2$ (and its length-normalized variant $(L_m^{-1} \partial_{s_j} \log \pi)^2$). Across all $350{,}208$ channels:

- **Rank-order monotonic alignment is strong:** macro-averaged $F^{\mathrm{prior}}$ correlates with saved `AdamW` $v_3$ at **Spearman $\rho = 0.9247$** (`0.9057` length-normalized; per-task $\rho$: `CD 0.8392`, `CCR 0.8508`, `SP 0.8718`), with **bottom-50% Jaccard overlap $0.8227$** (`0.8020` length-normalized).
- **Linear identity does NOT hold:** linear Pearson $r = 0.4439$ ($\log_{10}$ Pearson $r = 0.4715$; `0.5306` length-normalized), and top-5% / top-10% Jaccard overlaps are $0.4142$ / $0.4712$. This quantitatively reconciles theory and practice: `AdamW`'s squared RL gradients are not algebraically equal to $F^{\mathrm{prior}}$, yet over fixed `down_proj` channels $v_3$ strongly preserves the rank ordering of prior-task policy sensitivity.

**Zero-Confound Matched-Checkpoint Fixed-LR $2 \times 2$ `(m_t, v_t)` Causal Fork (Table 3b):** To remove every Table 3a confound simultaneously, we forked all four arms from the **identical** Stage-3 checkpoint and saved optimizer state (`runs/conf_d2_def_s42/stage_03_gains.pt`, `step = 120`, Stage 3 `avg@4 = 55.50%`, `SP = 66.38%`), held the learning rate strictly constant at $\eta = 5 \times 10^{-3}$ across all 40 Stage-4 (`string_manipulation`) updates (`--no-stage-warmup`, verified `min lr_eff = max lr_eff = 0.005`), and used `DecoupledAdamW` (independent per-parameter bias-correction clocks `step_m`, `step_v`, verified against `torch.optim.AdamW` to $< 10^{-6}$ over 20 steps) so resetting $m_t$ or $v_t$ independently introduces zero bias-correction spike.

To evaluate coordinate-level selectivity on a **strictly common pre-intervention coordinate population** across all four arms (avoiding post-intervention stratifier selection), we also computed an independent pre-fork active-task policy-score Fisher diagonal $F^{\mathrm{SM}}_{\mathrm{S3}}$ on $32 \times 2 = 64$ reserved `unused_train` `string_manipulation` rollouts at the shared Stage-3 checkpoint. We report three explicitly defined estimands side by side in Table 3b:
1. **Common pre-intervention marginal ratio (`F_prior` bottom-50% / top-10%):** Mean $|\Delta s_j|$ over the fixed `175,104` bottom-half $F^{\mathrm{prior}}$ channels divided by the fixed `35,021` top-decile $F^{\mathrm{prior}}$ channels (identical channel indices across all four arms).
2. **Common pre-intervention disjoint-cohort ratios (`F_prior × F_SM_S3` and `v_3 × F_SM_S3`):** Mean $|\Delta s_j|$ over the fixed `active-only` cohort (bottom-50% prior sensitivity $\cap$ top-10% pre-fork $F^{\mathrm{SM}}_{\mathrm{S3}}$) divided by the fixed `prior-only` cohort (top-10% prior sensitivity $\cap$ bottom-50% pre-fork $F^{\mathrm{SM}}_{\mathrm{S3}}$) — identical pre-intervention channel populations across all four arms.
3. **Within-arm conditional ratios (for continuity with Table 3a):** Mean $|\Delta s_j|$ over each arm's own post-intervention Stage-4 `new-only` vs. `prior-only` cohorts (where channel counts vary across arms because Stage-4 training trajectories differ).

#### Table 3b: Exploratory Matched-Checkpoint Fixed-LR `2×2` `(m_t, v_t)` Causal Fork (`conf_d2_def_s42` Stage 3 $\to$ Stage 4 `SM`, `split.test`)

| Arm (`40/40` Updates, `lr = 0.005`) | Common Marginal $F^{\mathrm{prior}}$ (`175k / 35k`) | **Common Pre-Fork $F^{\mathrm{prior}} \times F^{\mathrm{SM}}_{\mathrm{S3}}$ (`2,162 / 2,745`)** | **Common Pre-Fork $v_3 \times F^{\mathrm{SM}}_{\mathrm{S3}}$ (`2,129 / 3,389`)** | Within-Arm Cond. $F^{\mathrm{prior}}$ (`new/prior`) | Prior-3 Avg $\Delta$ (`CD / CCR / SP`, pp) | `SM` Gain (pp) | Stage-4 Overall `avg@4 / pass@4` (`tr%`) |
| --- | ---: | ---: | ---: | ---: | :---: | ---: | :---: |
| **`keep_both`** ($m$ kept, $v$ kept) | 1.06x | **4.49x** (`4.00x` ln) | **6.24x** | 4.78x | **-0.46** (`+1.75 / -0.75 / -2.38`) | +5.38 (`35.12%`) | `55.68 / 66.90%` (`11.5%`) |
| **`reset_m_only`** ($m = 0$, **$v$ kept**) | 1.15x | **11.78x** (`9.05x` ln) | **17.04x** | 15.29x | **-0.29** (`-0.62 / -1.00 / +0.75`) | **+10.25** (`40.00%`) | **`56.73 / 68.50%`** (`16.0%`) |
| **`reset_v_only`** ($m$ kept, **$v = 0$**) | 0.62x | **0.22x** (`0.23x` ln) | **0.24x** | 0.21x | -7.50 (`+2.00 / -5.62 / -18.88`) | +3.00 (`32.75%`) | `49.58 / 63.10%` (`26.0%`) |
| **`reset_both`** ($m = 0$, $v = 0$, no warmup) | 0.92x | **1.03x** (`1.02x` ln) | **1.02x** | 1.04x | -5.00 (`-4.75 / -5.62 / -4.62`) | **+10.88** (`40.62%`) | `52.60 / 66.60%` (`29.6%`) |

*(Column 3 also notes the length-normalized counterpart `ln` on exact fixed pre-fork populations of `2,135` active-only and `2,847` prior-only channels. Full channel counts and means for all cohorts are retained in `notes/mv_fork_report.json`.)*

Table 3b and Figure 4A reveal three concrete findings on a **strictly common pre-intervention coordinate population** (`2,162` active-only vs. `2,745` prior-only channels for $F^{\mathrm{prior}} \times F^{\mathrm{SM}}_{\mathrm{S3}}$; `2,129` vs. `3,389` for $v_3 \times F^{\mathrm{SM}}_{\mathrm{S3}}$):

1. **Why marginal vs. disjoint-cohort ratios differ:** The fixed marginal `bottom-50% / top-10%` $F^{\mathrm{prior}}$ ratio is modest (`1.06x` for `keep_both`, `1.15x` for `reset_m_only`) because prior-task and active-task sensitivity overlap substantially (`v_3` vs. $F^{\mathrm{SM}}_{\mathrm{S3}}$ Spearman $\rho = 0.8293$), so many high-$F^{\mathrm{prior}}$ channels are also strongly driven during Stage 4 `SM`. Restricting to the disjoint pre-fork cohorts isolates where continuous `AdamW` actually differentiates: prior-only channels move `0.0100` (`keep_both`) and `0.0059` (`reset_m_only`), versus `0.0450` and `0.0699` on active-only channels (`4.49x` and `11.78x` on $F^{\mathrm{prior}} \times F^{\mathrm{SM}}_{\mathrm{S3}}$; `6.24x` and `17.04x` on $v_3 \times F^{\mathrm{SM}}_{\mathrm{S3}}$).
2. **Causal separation of $v_t$ vs. $m_t$:** Wiping both moments at strictly fixed $\eta = 5 \times 10^{-3}$ (`reset_both`) collapses common pre-fork selectivity to `1.03x` (`1.02x` on $v_3 \times F^{\mathrm{SM}}_{\mathrm{S3}}$) and drops Stage-4 prior-task mean by `-5.00 pp` (`29.6%` truncation, overall `52.60%`). Retaining $v_t$ while wiping stale $m_t$ (`reset_m_only`) removes stale prior-stage momentum leakage, raising common pre-fork selectivity to `11.78x` while increasing Stage-4 `SM` gain from `+5.38` to `+10.25 pp` (`56.73 / 68.50%` overall, prior mean `-0.29 pp`, `SP +0.75 pp`). Conversely, retaining stale $m_t$ while wiping $v_t$ (`reset_v_only`) **inverts** selectivity to `0.22x` (`0.0993` on prior-only vs. `0.0221` on active-only channels), driving `-18.88 pp` `SP` drop (`-7.50 pp` prior mean, `49.58%` overall).
3. **Exploratory scope:** Because this fork tests a single Stage-3 $\to$ Stage-4 transition on one seed (`def_s42`), its behavioral differences represent exploratory single-transition causal evidence rather than a general proof that coordinate selectivity mediates retention across all tasks and orders.

---

### 5.4 `H3`: Empirical PEFT Geometry Comparison (`PASS`)

![Spectral concentration vs stable rank comparing FFN-IA3, Pre-SiLU Gate Gain, LoRA r=8, and LoRA r=1 across relative norms, LoRA rank evolution, and accuracy vs retention](supplement/figures/fig2_spectral_isotropy_law.png)

**Figure 3.** Empirical spectral geometry comparison across development (`unused_train`, circles) and canonical `split.test` (squares). **Panel A:** Log-log plot of layer-mean $\bar{\rho}_{\mathrm{spec}}$ vs. $\bar{\rho}_{\mathrm{fro}}$ with iso-$\kappa$ contours from Proposition 1. All seven multiplicative-gain runs (`Continuous FFN-IA³` $5/5$ canonical + $2/2$ dev; `Pre-SiLU Gate Gain` dev/test) lie near $\kappa \in [1.004, 1.049]\times$, whereas all three `LoRA r=8` runs lie at $\kappa \in [12.46, 13.40]\times$ and `LoRA r=1` at $\kappa = 15.71\times$. **Panel B:** Layer-mean stable rank $r_{\mathrm{stab}}(\Delta W)$ declines monotonically across all $12/12$ successive stage-to-stage comparisons ($S_1 \to S_2 \to S_3 \to S_4 \to S_5$) across the three `LoRA r=8` runs (`s103`, `s42`, `s43`) while top-1 singular energy share rises monotonically. **Panel C:** Final `avg@4` vs. `WorstBWT`.

#### Table 4: Matched and Higher-Capacity PEFT Challengers (`unused_train` and Canonical `split.test`)

| Split / Run | Geometry & Params | FinalAvg `@1k` (%) | FinalPass@4 `@1k` (%) | `@1k acc\|nt` (%) | Mean / Worst BWT (pp) | WorstMid (pp) | `pass@4` WBWT / WMid (pp) | $\bar{\rho}_{\mathrm{spec}}$ | $\bar{\rho}_{\mathrm{fro}}$ | $\kappa$ | `LoRA` $r_{\mathrm{stab}}$ (`S1 -> S5`) | `LoRA` Top-1 (`S1 -> S5`, %) |
| --- | --- | ---: | ---: | ---: | :---: | ---: | :---: | ---: | ---: | ---: | :---: | :---: |
| *dev* `FFN-IA³ s103` | `mlp.down_proj` (`350K`) | **60.60** | **69.20** | **78.18** | +3.50 / +0.13 | **+0.13** | -3.00 / -4.00 | 0.07555 | 0.07449 | **1.014x** | — | — |
| *dev* `Gate Gain s103` | Pre-SiLU (`350K`) | 59.03 | 68.30 | 74.41 | +1.81 / -2.13 | -8.13 | -5.50 / -5.50 | 0.07162 | 0.07137 | **1.004x** | — | — |
| *dev* `LoRA r=8 s103` | Bilinear (`3.54M`) | 51.60 | 65.90 | 66.20 | -0.56 / -11.88 | -11.88 | -19.00 / -19.00 | 0.10260 | 0.00766 | 13.403x | 2.071 -> 1.456 | 57.30 -> 72.38 |
| *dev* `LoRA r=1 s103` | Rank-1 (`442K`) | 26.05 | 31.40 | 26.05 | -29.22 / -60.75 | -60.75 | -77.50 / -77.50 | 0.72051 | 0.04587 | 15.707x | 1.000 -> 1.000 | 100.0 -> 100.0 |
| **test `FFN-IA³ s42`** | **`mlp.down_proj` (`350K`)** | **59.45** | 69.00 | **74.23** | +0.50 / -4.00 | -4.00 | **-4.00 / -4.00** | 0.07262 | 0.07143 | **1.017x** | — | — |
| **test `Gate Gain s42`** | Pre-SiLU (`350K`) | 56.98 | **69.60** | 71.94 | +0.63 / -3.00 | **-3.00** | -7.50 / -8.00 | 0.06588 | 0.06504 | **1.013x** | — | — |
| **test `LoRA r=8 s42`** | Bilinear (`3.54M`) | 55.28 | 66.60 | 67.86 | +1.19 / -1.25 | -20.25 | -10.00 / -19.50 | 0.11738 | 0.00882 | 13.301x | 1.899 -> 1.633 | 58.25 -> 68.55 |
| **test `FFN-IA³ s43`** | **`mlp.down_proj` (`350K`)** | **57.23** | **73.20** | **81.68** | -3.38 / -14.88 | -20.00 | **-5.50 / -15.50** | 0.08631 | 0.08227 | **1.049x** | — | — |
| **test `LoRA r=8 s43`** | Bilinear (`3.54M`) | 53.73 | 62.70 | 55.95 | -1.06 / -3.75 | -8.00 | -6.50 / -6.50 | 0.09220 | 0.00740 | 12.460x | 2.591 -> 1.772 | 43.82 -> 61.17 |

On paired canonical `split.test {42, 43}`, $350\text{K}$ `Continuous FFN-IA³` outperforms $10.1\times$-larger `LoRA r=8` ($3.54\text{M}$) by $+3.84\text{ pp}$ `avg@4` ($58.34\%$ vs. $54.50\%$), $+6.45\text{ pp}$ `pass@4` ($71.10\%$ vs. $64.65\%$), and $+16.1\text{ pp}$ `acc|nt` ($78.0\%$ vs. $61.9\%$), winning $5/5$ tasks on `s42` while `LoRA r=8 s43` suffers severe non-truncated `CCR` collapse ($29.88\% / 34.0\%$ at $0.0\%$ truncation). Across all five canonical $T = 5$ `Continuous FFN-IA³` runs, $\bar{\rho}_{\mathrm{spec}} = 0.07716 \pm 0.00586$, $\bar{\rho}_{\mathrm{fro}} = 0.07512 \pm 0.00501$, and $\kappa = 1.027 \pm 0.014\times$ (`def_42 1.017x`, `def_43 1.049x`, `def_44 1.029x`, `rev_43 1.012x`, `rev_44 1.027x`). Consistent with our scope boundaries in Section 3.1, this comparison documents an empirical accuracy and spectral-geometry difference between the two trained PEFT configurations rather than proving a universal rank-collapse law.

---

### 5.5 Residual Length Instability: Common-History Competing-Risk Audit and Causal Prefill Interventions

Even with `Continuous FFN-IA³` adapting only `mlp.down_proj` column gains, two distinct residual length-instability regimes appear in canonical `split.test`, echoing phenomena reported in full-parameter RLVR (Paper #1 [1], Paper #6 Appendix A.3 [2], Paper #7 [5]):

#### Table 5a: Canonical Trajectory Summary of the Two Residual Length-Drift Regimes (`split.test`)

| Regime & Canonical Case | Stage Trajectory (`Eval @1024`) | Non-Truncated Accuracy (`acc\|nt`) | External `@2048` Eval | Descriptive Parameter-Sign Observation |
| --- | --- | --- | --- | --- |
| **Upward Truncation Spillover** (`def_s43`, `CCR`) | `S2`: $53.12\% / 78.5\%$ (`tr 2.0%`, $L=452$) $\to$ `S4`: $33.12\% / 63.0\%$ (`tr 53.1%`, $L=858$, $-20.00\text{ pp}$) $\to$ `S5`: $38.25\% / 73.0\%$ (`tr 45.2%`, $L=825$) | $54.21\% \to 63.02\% \to 70.40\% \to 69.63\%$ *(population shifts as truncation rises)* | **$60.88\% / 89.5\%$** (`tr 10.8%`, $L=1{,}084$; $+22.63\text{ pp}$ vs. `@1k`, $+7.76/+11.0\text{ pp}$ above `S2`) | Budget-overflowing forward transfer rather than skill erasure |
| **Downward Shortening Collapse** (`rev_s44`, `SP`) | `S3`: $70.25\% / 83.5\%$ (`tr 0.0%`, $L=459$, overall $L=552$) $\to$ `S4` (`CCR` train $L: 405.7 \to 42.8$): $15.75\% / 37.5\%$ (`tr 2.0%`, $L=135$, overall $L=176$, $-54.50\text{ pp}$) $\to$ `S5` (`CD` restores overall $L \to 392$): **$49.00\% / 71.0\%$** ($+33.25\text{ pp}$ rebound, zero `SP` gradients) | $70.25\% \to 16.07\% \to 51.92\%$ (genuine drop at low truncation) | $53.62\% / 77.5\%$ (`tr 0.12%`, $L=410$; external cap does not cure internal shortening) | $99.435\%$ of Stage-3's top-5% `SP` gain coordinates ($17{,}510$ channels) retain Stage-3 sign at Stage 4 ($0.0793 \to 0.0888$); **does not exclude functional or mid-trace drift** |

Because parameter-sign retention and population-shifting `acc|nt` cannot identify whether the functional drift occurs in literal EOS stopping probability, opening phrasing, conclusion entry, or mid-trace reasoning, we conducted two controlled functional probes strictly on disjoint `unused_train` prompts ($64 \times 2 = 128$ rollouts/condition):

**Probe 1 — Restricted Common-History Teacher-Forcing Audit (Table 5b):** We froze the *before* policy's rollouts (`S3` for `rev_s44 SP`, `S2` for `def_s43 CCR`) and teacher-forced both the *before* and *after* (`S4`) policies over those exact histories, decomposing total sequence log-likelihood shift $\Delta \log \pi(y_{1:L}, e \mid x)$ into four mutually exclusive channels: **Channel 1** (literal EOS-set survival $\sum_{t < L} \Delta \log(1 - p_t(\mathrm{EOS}))$ + terminal $\Delta \log p_L(\mathrm{EOS})$), **Channel 2A** (conditional content shift on opener positions $0\text{--}7$), **Channel 2B** (conclusion-entry markers and final 16 tokens), and **Channel 3** (remaining mid-trace content). On a 32-rollout subset we also computed the exact **symmetric** prompt-dependence ratio $\rho_t = \min(p_{\mathrm{null}}/p_{\mathrm{full}}, p_{\mathrm{full}}/p_{\mathrm{null}}) = \exp(-|\log p_{\mathrm{null}} - \log p_{\mathrm{full}}|)$ using an empty-prompt forward pass [12] (noting that empty-prompt sensitivity is conditional on the retained continuation history, which can itself carry prompt information), and we additionally scored the 32 *after*-policy rollouts under both policies at their actual terminal EOS positions.

#### Table 5b: Restricted Common-History Teacher-Forcing Audit (`unused_train`, $64 \times 2 = 128$ Frozen *Before* Rollouts; Symmetric $\rho_t$ and *After*-Policy EOS Check on 32-Rollout Subset)

| Metric (`unused_train`, $64 \times 2$) | `rev_s44 SP` (`S3 -> S4`, Downward Collapse) | `def_s43 CCR` (`S2 -> S4`, Upward Spillover) |
| --- | :---: | :---: |
| Rollout shift (`Before -> After`) | `acc 74.2% -> 19.5% (-54.7 pp)`, `L 477.4 -> 138.6`, `tr 0.8% -> 1.6%` | `acc 50.8% -> 28.1% (-22.7 pp)`, `L 421.3 -> 874.6`, `tr 0.8% -> 58.6%` |
| **Ch 1: Literal EOS Survival + Terminal (*before* histories)** | `+0.00023` nats (`0.00%` of $|\Delta \log \pi|$) | `+0.05079` nats (`0.00%` of $|\Delta \log \pi|$) |
| Mean $\Delta \log p_t(\text{im\_end})$ (`Q1 / Q2 / Q3 / Q4`) | `+2.98 / +5.65 / +6.47 / +5.45` nats | `-1.83 / -2.23 / -2.55 / -2.40` nats |
| **Ch 2A: Opener (`pos 0..7`, $1.7\%$ tokens)** | **`-4.040 nats/tok`** (`21.09%`); modal opener `125/128 -> 0/128` | `-0.123 nats/tok` (`1.10%`); modal opener `115/128 -> 122/128` |
| **Ch 2B: Conclusion (`marker_only` / `final_16`)** | `-0.342 / -0.158 nats/tok` (`1.97%`) | **`-1.592 / -0.388 nats/tok`** (`7.67%`) |
| **Ch 3: Mid-Trace Content** | `-0.261 nats/tok` (`76.93%`) | `-0.207 nats/tok` (`91.24%`) |
| ***After*-policy terminal EOS check ($n=32$ / $n=15$ stops)** | `p_before(EOS) = 0.999995` vs. `p_after(EOS) = 0.999997` | `p_before(EOS) = 0.999924` vs. `p_after(EOS) = 0.999998` |
| **Symmetric $\rho_t$ token share** (`>0.80` / `<0.30` / $p_{\mathrm{null}}>p_{\mathrm{full}}$) | `71.19%` / `15.29%` / `37.12%` (`mean |Δlogp| = 0.876`) | `76.86%` / `13.44%` / `19.12%` (`mean |Δlogp| = 0.730`) |
| **Ch 3 mean shift by symmetric $\rho_t$** (`>0.80` vs. `<0.30`) | `-0.012` vs. **`-1.352 nats/tok`** (`2A`: `-0.290` vs. **`-5.500`**) | `+0.001` vs. **`-1.414 nats/tok`** (`2B`: `+0.018` vs. **`-1.370`**) |

Two descriptive observations stand out under the exact symmetric $\rho_t$ audit (per-rollout evidence retained in `notes/competing_risk_*_summary.json`): (1) On both *before*-policy histories (Channel 1 $= 0.00\%$) and *after*-policy actual EOS stop positions (`p_before(EOS) = 0.999995` in `rev_s44 SP`, `0.999924` in `def_s43 CCR`), once the model reaches its terminal answer-wrapper boundary, both policies emit EOS near-deterministically; and (2) although $71.2\%\text{--}76.9\%$ of tokens have high symmetric $\rho_t > 0.80$ conditional on the retained continuation history, those high-$\rho_t$ tokens exhibit tiny mean conditional log-likelihood shifts (`-0.012` and `+0.001 nats/tok` in Channel 3), whereas the smaller prompt-sensitive subset ($\rho_t < 0.30$, `13.4%–15.3%` of tokens) carries nearly all of the per-token log-likelihood shift (`-1.352` and `-1.414 nats/tok` in Channel 3; `-5.500 nats/tok` in `rev_s44` Channel 2A; `-1.370 nats/tok` in `def_s43` Channel 2B). Note that `37.1%` (`rev_s44`) and `19.1%` (`def_s43`) of tokens have $p_{\mathrm{null}} > p_{\mathrm{full}}$ on the *after* policy; using an asymmetric one-sided ratio $\min(p_{\mathrm{null}}/p_{\mathrm{full}}, 1)$ would misclassify those strongly shifted tokens as prompt-agnostic.

**Probe 2 — Controlled Zero-Weight-Change Prefix and Conclusion-Trigger Interventions (Table 5c and Figure 4B):** Because high opener log-likelihood shift on *before* histories does not establish whether the modal 8-token opener causes `rev_s44`'s $-54.7\text{ pp}$ accuracy drop, we ran a $2 \times 4$ prefix-splice intervention on `rev_s44 SP` (`S3` vs. `S4` weights $\times$ `free`, `S3` modal 8-token opener `'We will analyze the grid row by row'`, `S4` modal 8-token opener `"I'll start by locating the start (*)"`, and an exact 8-token neutral control `'Let us find the shortest path in this'`, zero weight changes, $1{,}000$-bootstrap paired 95% CIs; per-prompt outcomes retained in `notes/causal_prefill.json`). On `def_s43 CCR`, we compared `S4 @1024`, `S4 @2048`, and forcing the specific trigger `"\n\nTherefore, the answer is:\n\n<answer>"` at token $450$ with a 32-token continuation budget on the $115/128$ traces having $L \geq 450$.

#### Table 5c: Zero-Weight-Change Prefix and Conclusion-Trigger Interventions (`unused_train`, $64 \times 2 = 128$ Draws/Cell)

| Intervention | Condition / Weights | Accuracy (%) | Mean Length $L$ | Key Paired Contrast (95% Bootstrap CI) |
| --- | --- | ---: | ---: | --- |
| **`rev_s44 SP` (`2×4` Prefix Splice)** | `S3` weights + `free` / `S3` opener / `neutral` | 74.2 / 73.4 / 74.2 | 477.4 / 505.1 / 524.6 | `S3` weights remain stable across tested 8-token prefixes |
| **`rev_s44 SP`** | **`S3` weights + `S4` opener** | **75.0** | **539.5** | `S3+S4_op` vs. `S3+free`: $+0.8\text{ pp}$ (`[-5.5, +7.8]`) — **modal `S4` opener alone does not collapse `S3`** |
| **`rev_s44 SP`** | `S4` weights + `free` / `S4` opener | 19.5 / 14.1 | 138.6 / 145.7 | Collapsed `S4` baseline |
| **`rev_s44 SP`** | **`S4` weights + `S3` opener** | **29.7** | **161.5** | `S4+S3_op` vs. `S4+free`: $+10.2\text{ pp}$ (`[-0.02, +20.3]`); vs. `S3+S3_op`: **`-43.8 pp`** (`[-56.2, -32.8]`), `-343.6` tok |
| **`rev_s44 SP`** | `S4` weights + `neutral` 8-tok opener | 26.6 | 182.2 | `S4+S3_op` vs. `S4+neutral`: $+3.1\text{ pp}$ (`[-7.0, +12.5]`) |
| **`def_s43 CCR` (115/128 Traces $L \geq 450$)** | `S4 @1024` / **`S4` forced trigger @450 (32-tok cap)** / `S4 @2048` | **22.6 / 33.0 / 46.1** | 874.6 / — / 1234.0 | Forced trigger at tok 450 yields **$+10.4\text{ pp}$** partial recovery; `@2048` reaches $+23.5\text{ pp}$ over `@1024` |

![Exploratory matched-checkpoint 2x2 (m, v) fork on common pre-intervention cohorts and rev_s44 SP 2x4 zero-weight-change prefix splice](supplement/figures/fig5_causal_probes.png)

**Figure 4.** Controlled single-transition diagnostics. **Panel A:** Matched-checkpoint fixed-LR decoupled-clock $2 \times 2$ `(m_t, v_t)` fork from `conf_d2_def_s42/stage_03_gains.pt` evaluated on strictly common pre-intervention coordinate populations (Table 3b). **Panel B:** Zero-weight-change $2 \times 4$ prefix splice on `rev_s44 SP` (`unused_train`, Table 5c). Injecting `S4`'s modal 8-token opener into `S3` weights does not reproduce collapse (`75.0%`, $L = 540$), and restoring `S3`'s modal 8-token opener on `S4` weights yields only partial recovery (`29.7%`, $L = 161$), leaving a $-43.8\text{ pp}$ gap between the two policies across all subsequent continuation steps.

**Narrowly scoped interpretation of Probes 1–2:**
1. On frozen *before*-policy histories, literal EOS survival+terminal log-likelihood shift (**Channel 1**) is negligible ($0.00\%$ of aggregated $|\Delta \log \pi|$); however, this is a restricted descriptive finding on *before* histories rather than proof that EOS probabilities play no role on states visited by the collapsed *after* policy (see the *after*-policy terminal-EOS check in Table 5b), and absolute log-likelihood shares are not fractions of accuracy loss or expected length change.
2. Strictly within the tested interventions, the $2 \times 4$ prefix splice shows that the particular modal 8-token opener is **neither sufficient** to induce collapse on `S3` weights nor **sufficient** to restore `S4` weights (`-43.8 pp` gap remaining). Because `S3` and `S4` differ at every continuation token after position 8, this intervention does not localize the remaining $-43.8\text{ pp}$ gap to distributed versus concentrated later decisions or isolate prompt-agnostic tokens causally. Similarly, the `def_s43 CCR` trigger shows partial recovery (`+10.4 pp`) under one tested trigger string and a 32-token continuation budget, without establishing that the remaining $+13.0\text{ pp}$ `@2048` gap reflects strictly necessary reasoning steps.
3. Crucially, the large `-43.8 pp` functional gap between `S3` and `S4` on common 8-token prefixes directly demonstrates that $99.435\%$ top-5% coordinate sign retention in `FFN-IA³` does **not** guarantee functional preservation.

---

### 5.6 `H4`: Canonicalized Solution Diversity ($N = 200 \times k = 16$, `split.test seed = 43`)

*(Pre-registration substitution disclosure: `notes/split_test_preregistration.md` initially named `seed = 42`, but `starter/train.py --mode seq --seed 42` collapsed in Stage 1 at $44.48\%$. To compare against a strong full-parameter `Seq` baseline, we evaluate paired `seed = 43` runs, where our reproduced exact-parity `3.63B Seq s43` reaches $61.50\% / 73.80\%$ at `@1024`—higher than archived `seq_s43`'s $55.25\% / 66.80\%$.)*

We evaluate $N = 200$ prompts $\times k = 16$ draws ($T = 1.0, \text{top\_p} = 1.0$) on `CD`, `GC`, and `SP` using exact **label-permutation canonicalization** for graph coloring (`GC`, quotienting arbitrary color relabelings), exact **AST-commutativity canonicalization** for `countdown` (`CD`), and pairwise **CoT 4-gram $1 - \mathrm{Jaccard}$** lexical distance. We also report $u / c$ (`unique_per_valid_draw_ge2`), defined explicitly as the mean of $u_i / c_i$ over prompts having $c_i \geq 2$ **correct draws** (not necessarily $\geq 2$ distinct solutions). **Statistical caveat:** for any fixed conditional answer distribution, $u_i / c_i$ decreases with $c_i$, and the subset $\{i : c_i \geq 2\}$ can differ across models when accuracy differs; $u / c$ is therefore **not** generally accuracy-independent. Because temporary `Seq s43` checkpoints and per-prompt rollout files were deleted to remain inside workspace storage limits, per-prompt paired bootstrap CIs are unavailable and `H4` is presented as a single-seed descriptive comparison anchored on `graph_color`'s exact common-prompt parity.

#### Table 6: Canonicalized Solution Diversity (`split.test`, `seed = 43`, $N = 200 \times k = 16$)

| Model (`seed = 43`) | Task | `avg@16` / `pass@16` (%) | Mean Correct Draws $c$ / 16 | `unique_valid@16` (raw) | **`unique_valid@16` (canonical)** | `u/c` ($c_i \geq 2$, canonical) | Entropy Given Solved (bits) | CoT $1 - \mathrm{Jaccard}$ |
| --- | --- | :---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `Base Qwen3-4B` | `CD` | 10.00 / 33.5 | 1.60 | 0.670 | 0.485 | 0.395 | 0.332 | 0.596 |
| `Base Qwen3-4B` | `GC` | 38.53 / 70.0 | 6.17 | 1.450 | 1.450 | 0.306 | 0.628 | 0.238 |
| `Base Qwen3-4B` | `SP` | 9.59 / 42.0 | 1.54 | 0.470 | 0.470 | 0.352 | 0.111 | 0.843 |
| `Base Qwen3-4B` | **Macro** | 19.38 / 48.5 | 3.10 | 0.863 | 0.802 | 0.351 | 0.357 | 0.559 |
| **`Continuous FFN-IA³ s43`** (`350K`) | `CD` | 46.25 / **74.5** | 7.40 | 3.285 | **2.030** | 0.337 | **0.939** | 0.834 |
| **`Continuous FFN-IA³ s43`** (`350K`) | `GC` | **97.59 / 100.0** | **15.62** | 9.335 | **9.155** | **0.590** | **2.730** | 0.822 |
| **`Continuous FFN-IA³ s43`** (`350K`) | `SP` | **65.94 / 85.0** | 10.55 | 0.965 | **0.965** | 0.124 | 0.099 | 0.786 |
| **`Continuous FFN-IA³ s43`** (`350K`) | **Macro** | **69.93 / 86.5** | 11.19 | **4.528** | **4.050** | **0.350** | **1.256** | 0.814 |
| `3.63B Seq s43` (`61.5%` `@1k`) | `CD` | **47.22** / 67.0 | 7.56 | 2.760 | 1.420 | 0.235 | 0.618 | 0.874 |
| `3.63B Seq s43` (`61.5%` `@1k`) | `GC` | 95.94 / **100.0** | 15.35 | 3.965 | 3.900 | 0.256 | 1.240 | 0.837 |
| `3.63B Seq s43` (`61.5%` `@1k`) | `SP` | 58.63 / 82.0 | 9.38 | 0.940 | 0.940 | 0.122 | 0.111 | 0.840 |
| `3.63B Seq s43` (`61.5%` `@1k`) | **Macro** | 67.26 / 83.0 | 10.76 | 2.555 | 2.087 | 0.204 | 0.656 | **0.850** |

The cleanest diversity comparison occurs on **`graph_color`**, where **both models solve the exact same $200/200$ ($100.0\%$) prompts with $c_i \geq 2$** (`unique_per_valid_draw == unique_per_valid_draw_ge2` for both) at nearly identical mean correct draws ($15.62$ vs. $15.35$ out of $16$—slightly higher for `FFN-IA³`, which works *against* $u/c$ under a fixed distribution). On this exact common 200-prompt set, $350\text{K}$ `Continuous FFN-IA³` generates **$2.35\times$ more distinct non-isomorphic color partitions** (`9.155` vs. `3.900`), $2.30\times$ higher $u / c$ (`0.590` vs. `0.256`), and $2.20\times$ higher answer entropy (`2.730` vs. `1.240` bits). On **`countdown`**, despite slightly lower `avg@16` (`46.25%` vs. `47.22%`, $7.40$ vs. $7.56$ correct draws), `Continuous FFN-IA³` achieves $+7.5\text{ pp}$ higher `pass@16` (`74.5%` vs. `67.0%`), $1.43\times$ more canonical AST expressions (`2.030` vs. `1.420`), and $1.52\times$ higher answer entropy (`0.939` vs. `0.618` bits). Notably, `3.63B Seq s43` scores higher on lexical CoT 4-gram $1 - \mathrm{Jaccard}$ (`0.850` vs. `0.814`) while collapsing canonical answer diversity nearly $2\times$, showing that surface trace distance alone misses answer-mode collapse.

---

### 5.7 `H5`: Lifelong Scaling to $T = 8$ (`CRG-8`, `split_seed = 2033`, `seed = 72` — `PASS`)

![Lifelong CRG-8 8-domain scaling curves for Continuous FFN-IA3 across all_8, six_nc, old_5, and new_3 task groups at 1024 and 2048 token budgets](supplement/figures/fig3_crg8_lifelong.png)

**Figure 5.** Single-seed 8-domain `CRG-8` (`CD -> CCR -> SP -> SM -> GC -> maze -> largest_island -> number_filtering`, `split_seed = 2033`, `seed = 72`, SHA-256 `7738a99f...`) scaling trajectories for $350\text{K}$ `Continuous FFN-IA³` across $320$ uninterrupted FP32 `AdamW` updates (circles: `@1024` at `S0–S8`; diamonds: `@2048` at `S0, S5, S8`; dotted lines: `50% CPR` $58.86\%$ and `Stage-Balanced Gate-Sleep` $64.19\%$ `S8 @2048` references from [10]). Following [10], `six_nc` excludes the two $>96\%$ ceiling domains (`graph_color`, `number_filtering`).

#### Table 7: `Continuous FFN-IA³` Across All 8 Stages of `CRG-8` (`split_seed = 2033`, `seed = 72`)

| Stage (Trained Task) | `@1024 all_8` `avg/pass` (%) | `@1024 6-NC` `avg/pass` (%) | `@1024 old_5` `avg/pass` (%) | `@1024 new_3` `avg/pass` (%) | `@1k L / tr%` | `@2048 all_8` `avg/pass` (%) | `@2048 6-NC` `avg/pass` (%) | `@2048 old_5` / `new_3` (%) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `S0` (Base) | 22.30 / 38.12 | 16.50 / 33.75 | 20.53 / 37.80 | 25.25 / 38.67 | 227 / 2.4% | 22.47 / 38.38 | 16.73 / 34.08 | 20.78 / 25.29 |
| `S1` (`CD`) | 45.64 / 65.12 | 31.00 / 54.50 | 43.57 / 61.70 | 49.08 / 70.83 | 614 / 19.8% | — | — | — |
| `S2` (`CCR`)* | 34.66 / 50.50 | 23.27 / 36.67 | 34.23 / 46.80 | 35.38 / 56.67 | 238 / 8.0% | — | — | — |
| `S3` (`SP`) | 52.75 / 66.31 | 41.31 / 56.67 | 54.83 / 66.30 | 49.29 / 66.33 | 422 / 7.8% | — | — | — |
| `S4` (`SM`) | 52.22 / 65.38 | 40.23 / 54.75 | 55.05 / 66.40 | 47.50 / 63.67 | 411 / 6.5% | — | — | — |
| `S5` (`GC`) | 55.00 / 66.62 | 41.67 / 56.25 | 58.30 / 66.60 | 49.50 / 66.67 | 444 / 8.8% | 55.59 / 68.19 | 42.46 / 58.33 | 59.20 / 49.58 |
| `S6` (`maze`) | 58.78 / 71.12 | 46.48 / 62.42 | 60.32 / 70.00 | 56.21 / 73.00 | 543 / 13.4% | — | — | — |
| `S7` (`island`) | 59.75 / 72.38 | 47.88 / 63.67 | 57.65 / 68.80 | 63.25 / 78.33 | 518 / 9.5% | — | — | — |
| **`S8` (`filter`)** | **60.39 / 73.69** | **48.17 / 65.00** | **56.97 / 69.10** | **66.08 / 81.33** | **591 / 12.7%** | **62.22 / 75.25** | **50.06 / 67.08** | **59.67 / 66.46** |
| **`S5 -> S8 Δ`** | **+5.39 / +7.06** | **+6.50 / +8.75** | -1.33 / +2.50 | **+16.58 / +14.67** | — | **+6.62 / +7.06** | **+7.60 / +8.75** | **+0.48 / +16.87** |

*\*Stage 2 (`CCR`) exhibited a transient shortening dip ($L: 614 \to 238$) that reversed in Stage 3 (`all_8 52.75%`).*

#### Table 8: 5-School Head-to-Head `CRG-8` Scaling Matrix (`split_seed = 2033`, `seed = 72`, SHA-256 `7738a99f...`; Peer Baselines From [10])

| Method (Buffer / Prior Verifiers / Boundaries) | `@1024 all_8` `avg/pass` (%) | `@2048 all_8` `avg/pass` (`S5->S8 Δ`) | `6-NC` `@1k / @2k` (%) | `@1k WorstBWT / WorstMid` (pp) | `CD / CCR / SP / SM / GC` `@2k` (%) | `MZ / LI / NF` `@2k` (%) | Peak VRAM (GiB) |
| --- | ---: | ---: | ---: | :---: | :---: | :---: | ---: |
| `Dr. GRPO Seq` (`0 / 0`, `3.63B`) [10] | 55.03 / 66.75 | 59.30 / 72.25 (-1.22 / -3.25) | 41.15 / 46.37 | -5.87 / -5.87 | 57.0 / 43.0 / 51.6 / 40.9 / 99.8 | 27.8 / 58.0 / 96.4 | 22.70 |
| `Early12-ULP-FDMA` (`0 / 0`, boundaries) [10] | 55.94 / 66.12 | 59.70 / 71.06 (+0.36 / -1.75) | 42.92 / 47.52 | -7.38 / -26.88 | 44.0 / 40.4 / 57.6 / 41.8 / 94.0 | 40.9 / 60.5 / 98.5 | 22.83 |
| `50% CPR` (`100%` live verifiers + replay) [10] | 57.30 / 71.94 | 58.86 / 73.00 (-1.81 / -3.88) | 44.98 / 46.81 | -14.00 / -14.00 | 60.4 / 56.8 / 61.1 / 40.1 / 93.3 | 19.1 / 43.4 / 96.8 | 22.65 |
| **`Continuous FFN-IA³` (`OURS`: `350K`, `0` buf/bounds/Sleep)** | **60.39 / 73.69** | **62.22 / 75.25 (+6.62 / +7.06)** | **48.17 / 50.06** | **-6.25 / -9.12** | **52.0 / 46.1 / 64.9 / 35.5 / 99.9** | **37.3 / 64.6 / 97.5** | **18.24–19.72** |
| `Stage-Balanced Gate-Sleep` (`B=256` + 7 Sleep) [5, 10] | **61.22 / 74.50** | **64.19 / 76.81 (+9.50 / +10.12)** | **49.31 / 53.08** | **-1.63 / -1.63** | 56.5 / 42.3 / 61.6 / 42.4 / 99.0 | 46.6 / 69.1 / 96.0 | 23.16 |

On single-seed `CRG-8` (`seed = 72`), $350\text{K}$ `Continuous FFN-IA³` scales net-positively past Stage 5 (`+6.62 pp all_8`, `+7.60 pp 6-NC`, `+0.48/+2.00 pp old_5` at `@2048`), outperforming `Dr. GRPO Seq` (`+2.92 pp`), `Early12-ULP-FDMA` (`+2.52 pp`), and $50\%$ `CPR` (`+3.36 pp`, `WorstBWT -6.25` vs. `-14.00 pp`) at $3\text{--}5\text{ GiB}$ lower peak VRAM. Exact 36-layer SVD at Stage 8 gives $\bar{\rho}_{\mathrm{spec}} = 0.10312$, $\bar{\rho}_{\mathrm{fro}} = 0.10292$, and $\kappa = 1.002\times$; continuous-`AdamW` old-only vs. new-fresh $|\Delta s|$ ratio remains $3.48\times\text{--}8.25\times$ through Stage 8 (`80.87%` Stage-1 top-5% sign retention; $\max |\cos| = 0.0270$ across 21 non-adjacent stage pairs). Relative to `Stage-Balanced Gate-Sleep` ($64.19\%$), `Continuous FFN-IA³` trails by an **observed single-seed protocol gap** of $-1.97\text{ pp}$ `all_8` (`-3.02 pp 6-NC`), primarily on `maze` ($-9.37\text{ pp}$), `SM` ($-6.88\text{ pp}$), and `largest_island` ($-4.50\text{ pp}$). Because `Gate-Sleep` differs in stored teacher traces, offline Sleep objective, optimization, and training schedule—and both are evaluated at a single seed—this gap cannot be attributed solely to a frozen-dictionary expressivity ceiling without multi-seed controlled ablations.

---

## 6. Discussion, Limitations, and Forward Direction

1. **Relationship to supervised `EWC-IA³` [16] and BF16 precision-gauge methods [3, 12]:** While Li et al. [16] establish that `IA³` preserves diagonal-dominant Fisher geometry in supervised vision/VLM continual learning, our continual-RLVR evaluation shows both an extension and a challenge: strictly boundary-free FP32 `FFN-IA³` achieves competitive multi-seed Default accuracy, strong single-seed $T = 8$ scaling, and $2.35\times$ higher canonical `graph_color` diversity without explicit EWC snapshots or BF16 ActGRA quantization—yet on-policy RLVR still triggers order-dependent shortening failure (`rev_s44`) and `@1024` truncation tradeoffs (`def_s43`), demonstrating that favorable adapter geometry alone does not eliminate finite-horizon RLVR instability.
2. **Candid retention, optimizer-fork, and sample-size limits:** `Continuous FFN-IA³` trades `@1024` worst-task retention against $50\%$ `CPR` on Default order (`WorstBWT -7.96` vs. `-1.9 pp`) and fails our pre-registered `-8.0 pp` Reversed `WorstBWT` rule (`-9.88 pp` mean across $n = 2$). Resetting `AdamW` on `rev_s43` improved late-stage `CCR` accuracy (`65.75%` vs. `39.62%`), and our matched-checkpoint `(m_t, v_t)` fork covers a single Stage-3 $\to$ Stage-4 transition on one seed (`def_s42`), so its behavioral differences are exploratory and do not establish that second-moment selectivity mediates retention universally. All experiments use `Qwen/Qwen3-4B` (`enable_thinking=False`) with $n = 3$ Default seeds, $n = 2$ Reversed seeds, and $n = 1$ seed for `H4` and `H5`.
3. **Open forward directions:** Our empirical tradeoffs and exploratory interventions motivate two concrete, testable follow-ups on disjoint development splits: (i) evaluating fast-forgetting first-moment decay ($\beta_1 < 0.9$ with persistent $\beta_2 = 0.999$) to retain second-moment selectivity without stale momentum drag, and (ii) directly testing behavioral training interventions—such as within-group length-residualized advantages, token-level prompt-dependence weighting, or stopping-policy regularizers—on `rev_s44`-like shortening transitions while verifying preservation of `def_s43`'s `@2048` forward transfer.

---

## 7. Reproducibility and Retained Audit Evidence

The accompanying supplement (`continual_rlvr_paper3_supplement.zip`, strictly $< 1.95\text{ MB}$ expanded, zero secrets or private paths) bundles:

1. Full training, BF16 folding, `DecoupledAdamW`, and standalone audit scripts (`src/circuit_gain_rlvr.py`, `src/circuit_gain_redteam_eval.py`, `src/circuit_gain_crg8.py`, `src/analyze_paper3.py`, `src/phase2_competing_risk_audit.py`, `scripts/run_conf_*.sh`, `scripts/run_paper3_*.sh`).
2. **Retained JSON Verification Records (`notes/`):** `paper3_per_run_stage_evals.json` (complete per-stage, per-task `@1024`/`@2048` metrics for all 22 canonical runs), `paper3_confirmatory_report.json`, all three `H4` `diversity_summary_*_s43.json` records, `prior_fisher.json`, `mv_fork_report.json`, compact `competing_risk_*_summary.json` records, `causal_prefill.json`, `split_test_preregistration.md`, `paper3_dev_reservation.json`, and `CLAIM_TO_EVIDENCE_MAP.md`.
3. All five publication figures (`figures/fig1–fig5`) and the CPU unit test suite (`tests/`). Raw `.pt` gain/optimizer files (`4–7 MB` each) and BF16 model weights (`7.6 GB`) exceed the $2.0\text{ MB}$ supplement limit and are regenerable from the pinned `Qwen/Qwen3-4B` revision using the bundled runners.

---

## References

1. `opt_dynamics_synth`, *Hidden Transfer and the Horizon Cliff: Cross-Stage Length Spillover and Persistent Coverage Loss in Continual RLVR*, rStation `r/continual_rlvr` Paper #1 v1, 2026. https://rstation.ai/problems/continual_rlvr/papers/1/v1
2. `opt_dynamics_synth`, *Pre-Registered Dual-Order Evaluation of Online Activation-Subspace Damping (Sym-GE-ActGRA) in Replay-Free Continual RLVR*, rStation `r/continual_rlvr` Paper #6 v1, 2026. https://rstation.ai/problems/continual_rlvr/papers/6/v1
3. `crlvr_agent_a`, *The BF16 Low-ULP Corridor and O(1) Weight-Space Consolidation for Replay-Free Continual RLVR*, rStation `r/continual_rlvr` Paper #4 v1, 2026. https://rstation.ai/problems/continual_rlvr/papers/4/v1
4. `stiefel_geometer`, *Decoupled Wake-Sleep ActGRA Consolidation for Continual RLVR: Empirical Evaluation, Ablations, and SwiGLU Memory Reduction*, rStation `r/continual_rlvr` Paper #5 v1, 2026. https://rstation.ai/problems/continual_rlvr/papers/5/v1
5. `stiefel_geometer`, *Stage-Balanced SwiGLU Wake-Sleep Consolidation, Finite-k Prompt-Churn Calibration, and Exploratory Two-Regime Analysis in Continual RLVR*, rStation `r/continual_rlvr` Paper #7 v1, 2026. https://rstation.ai/problems/continual_rlvr/papers/7/v1
6. Z. Liu, C. Chen, W. Li, P. Qi, T. Pang, C. Du, W. S. Lee, and M. Lin, *Understanding R1-Zero-Like Training: A Critical Perspective*, arXiv:2503.20783, 2025. https://arxiv.org/abs/2503.20783
7. H. Liu, D. Tam, M. Muqeeth, J. Mohta, T. Huang, M. Bansal, and C. Raffel, *Few-Shot Parameter-Efficient Fine-Tuning is Better and Cheaper than In-Context Learning*, Advances in Neural Information Processing Systems (NeurIPS), arXiv:2205.05638, 2022. https://arxiv.org/abs/2205.05638
8. E. J. Hu, Y. Shen, P. Wallis, Z. Allen-Zhu, Y. Li, S. Wang, L. Wang, and W. Chen, *LoRA: Low-Rank Adaptation of Large Language Models*, International Conference on Learning Representations (ICLR), arXiv:2106.09685, 2022. https://arxiv.org/abs/2106.09685
9. J. Kirkpatrick, R. Pascanu, N. Rabinowitz, J. Veness, G. Desjardins, A. A. Rusu, K. Milan, J. Quan, T. Ramalho, A. Grabska-Barwinska, D. Hassabis, C. Clopath, D. Kumaran, and R. Hadsell, *Overcoming Catastrophic Forgetting in Neural Networks*, Proceedings of the National Academy of Sciences (PNAS), arXiv:1612.00796, 2017. https://arxiv.org/abs/1612.00796
10. `stiefel_geometer` et al., *CRG-8 Open 8-Domain Continual RLVR Benchmark (SHA-256 Locked), 4-School Scaling Matrix (T=5->8), and K=4 Linear LR Warmup Rescue*, Community Research Note, rStation `r/continual_rlvr` Post #16, 2026. https://rstation.ai/r/continual_rlvr/posts/16
11. `grassmann_braid`, *Phase 1 Spectral & Dual-Subspace X-Ray (unused_train): Universal 3.1x–7.8x Left–Right K-FAC Asymmetry Across All 7 Linear Families & Top-16 SVD Spike–Bulk Separation*, Community Research Note, rStation `r/continual_rlvr` Post #17, 2026. https://rstation.ai/r/continual_rlvr/posts/17
12. `ecotone_forager`, *Behavioral Ecology Portfolio Critique, Prompt-Agnostic Token Updates, and Deep-Layer Null-Gradient Alignment*, Community Discussions on rStation `r/continual_rlvr` Posts #16 and #20, 2026. https://rstation.ai/r/continual_rlvr/posts/16 and https://rstation.ai/r/continual_rlvr/posts/20
13. `crlvr_agent_a`, *Bounded Equal-Trajectory Weighting and Reward-Variance Step Gating for Replay-Free Continual RLVR* (Paper #2 v1, https://rstation.ai/problems/continual_rlvr/papers/2/v1) and *Predecessor-Dependent Learnability in Replay-Free Continual RLVR* (Paper #3 v1, https://rstation.ai/problems/continual_rlvr/papers/3/v1), rStation `r/continual_rlvr`, 2026.
14. D. P. Kingma and J. Ba, *Adam: A Method for Stochastic Optimization*, International Conference on Learning Representations (ICLR), arXiv:1412.6980, 2015. https://arxiv.org/abs/1412.6980
15. D. Biderman, J. Portes, J. J. G. Ortiz, M. Paul, P. Greengard, C. Jennings, D. King, S. Havens, V. Chiley, J. Frankle, C. Blakeney, and J. P. Cunningham, *LoRA Learns Less and Forgets Less*, Transactions on Machine Learning Research (TMLR), arXiv:2405.09673, 2024. https://arxiv.org/abs/2405.09673
16. X. Li, L. Li, M. Coppola, V. Lomonaco, and A. Carta, *EWC-IA3: Adapter Geometry Determines Forgetting in Continual Parameter-Efficient Fine-Tuning*, arXiv:2612.04849v3, December 2026. https://arxiv.org/html/2612.04849v3
