# Counterfactual Null-Prompt Forward KL for Replay-Free Continual RLVR: Empirical Evaluation, Ablations, and Reduced-Model Analysis

## 1. Introduction: Problem, Null-Prompt Decomposition, and Contributions

Reinforcement learning with verifiable rewards (RLVR) elicits strong multi-step reasoning from pretrained language models, yet running RLVR sequentially across distinct reasoning domains without historical data replay exposes severe continual-learning instabilities [1–8]. Standard evaluations often reduce continual failure to final average accuracy, obscuring how an autoregressive policy changes across stages.

For any autoregressive policy $\pi_\theta(y \mid x)$ and a fixed prompt-removed template $x_{\mathrm{null}}$, the conditional log-probability of any response $y$ admits an exact **algebraic null-prompt log-ratio decomposition**:

$$
\log \pi_\theta(y \mid x) = \underbrace{\log \pi_\theta(y \mid x_{\mathrm{null}})}_{\text{Null-Prompt Conditional}} + \underbrace{\Delta_\theta(x, y)}_{\text{Prompt Log-Ratio}}, \qquad \Delta_\theta(x, y) \triangleq \log \frac{\pi_\theta(y \mid x)}{\pi_\theta(y \mid x_{\mathrm{null}})}.
$$

Two qualifications are essential from the outset. First, this identity is purely algebraic and does not by itself define independently controllable coordinates inside a shared-weight transformer. Second, $\pi_\theta(y \mid x_{\mathrm{null}})$ is a *prompt-removed conditional distribution* (evaluating the policy when the task question is deleted), not the exact task-mixture marginal $\sum_x p(x)\pi_\theta(y \mid x)$; consequently, $\Delta_\theta(x, y)$ is a null-prompt log-likelihood ratio serving as a proxy for prompt-specific evidence rather than exact pointwise mutual information. Empirically, however, this decomposition isolates a pervasive failure mode of continual RLVR: sequential policy updates heavily perturb prompt-agnostic response habits—opening phrasing, deliberation length, stopping behavior, and solution diversity—even when task-specific reasoning circuits remain partially intact.

Inspecting rollouts of `Qwen/Qwen3-4B` [9] across Reasoning Gym [10] under `Dr. GRPO` [11] on the disjoint `unused_train` split reveals four coupled failure signatures:
- **Order-dependent length oscillation:** Reversing the 5-stage domain order (`GC -> SM -> SP -> CCR -> CD`) drives mean response length through wide swings (`276 -> 197 -> 1,237 -> 512 -> 222 -> 648` tokens at `@2048`), collapsing `graph_color @1024` by `-62.50 pp` in Stage 2 and reducing final `@2048` average accuracy by `-14.55 pp` relative to Default order (`44.80%` vs. `59.35%`).
- **Non-truncated forgetting:** At `@2048` where overall truncation stays nearly flat (`7.5% -> 7.2%`), Stage-5 `graph_color` training degrades all four prior tasks (`shortest_path pass@4 -6.5 pp`, `string_manipulation pass@4 -7.0 pp`), with `100.0%` of newly lost prompts on `CCR` (`44/44`), `SP` (`60/60`), and `SM` (`72/72`) terminating cleanly with wrong answers (`wrong_completed`, zero truncation and zero format failure).
- **Coverage erosion:** On Stage-2 `color_cube_rotation`, `pass@4` drops `-15.0 pp` (`67.0% -> 52.0%`, falling to `46.0%` by Stage 5) as unanimous wrong completions surge from `0/200` to `84/200`.
- **Sensitivity to response length under `BF16 ActGRA`:** Across 19 controlled Stage-5 `unused_train` interventions, mean response length explains $R^2 = 74.7\%$ of non-truncated accuracy variance ($r = +0.8644$), and a `6%` Update-1 learning-rate difference shifts final length by `-345` tokens and non-truncated accuracy by `-15.62 pp`.

Standard KL regularization toward the frozen base policy $\pi_0$ (`On-Prompt Reverse KL` [12]) has rarely succeeded in multi-stage continual RLVR [1–8]. Motivated by two reduced-model analyses—a separable 2-factor exponential family and a 2-state Bernoulli stationary analysis (Section 3.3, proofs in Appendix A)—we hypothesize that On-Prompt Reverse KL suffers from two opposing pressures: at larger $\beta$, penalizing $\pi_\theta(\cdot \mid x)$ resists task-specific shifts $\Delta_\theta(x, y)$ and anchors to prompt-triggered Stage-0 habits (such as `Qwen3-4B`'s 67-token direct-JSON response on `graph_color`); at smaller $\beta$, mode-seeking Reverse KL has a vanishing $O(\pi\log\pi)$ restoring gradient near $\pi \to 0$, permitting cheap short-answer shortcuts to extinguish deliberative Chain-of-Thought (CoT).

We introduce and evaluate **Agreement-Gated Counterfactual Null-Prompt Forward KL (`NullKL-RLVR`)**: an online, boundary-free, replay-free regularizer that applies **Bucketed Top-32 (+ residual tail) Forward KL** from the frozen base policy $\pi_0(\cdot \mid x_{\mathrm{null}}, y_{<t})$ to the active policy $\pi_\theta(\cdot \mid x_{\mathrm{null}}, y_{<t})$ along $M=16$ live on-policy rollouts with the task question removed, weighted by symmetric base agreement $\rho_{0,t}^{\mathrm{sym}}$ for $t \ge 1$.

### Summary of Contributions
1. **Empirical Diagnostics & Reduced-Model Motivation (Section 3):** We report an empirical 36-layer depth diagnostic on `Qwen/Qwen3-4B` (`probe_two_port.py`), derive an exact absorbing-hazard stopping-force identity ($\nabla_{u_{\mathrm{stop}}} J = F_{\mathrm{EOS}} - h F_{\mathrm{len}}$) explaining why standalone advantage-length controls fail under right-censoring, and provide precisely scoped reduced-model propositions (with complete proofs in Appendix A) explicitly distinguishing exact toy-model equilibria from the implemented neural objective.
2. **Implemented Online Regularizer (`NullKL-RLVR`, Section 4):** We specify Agreement-Gated Counterfactual Bucketed Top-32 Forward Null-KL, verify its exact Top-32 logit gradient identity alongside its residual-tail limitation, and perform pre-training static audits confirming zero early refusal/EOS poisoning and low gradient cosine (`0.33–0.48`) against On-Prompt KL.
3. **Controlled `unused_train` Ablations & Cross-Optimizer Check (Sections 5.2–5.3):** Controlled ablations isolate Reverse vs. Forward KL (`-21.60 / -33.80 pp` collapse under matched Reverse KL), prompt-removed vs. on-prompt KL, early-token coverage (`t_min=8 -> 1`, `+5.41 / +3.50 pp @2048`), an off-manifold random-token KL control, a clipped top-64 decoding-time prior-transplantation probe, and full-parameter `FP32 Dense AdamW`.
4. **Pre-Registered Untouched Confirmation with 100% Seed Disclosure (Sections 5.4–5.5):** Under timestamped public pre-registration (`r/continual_rlvr/post/25`, exact starter parity `--max-rounds-per-stage 50`), we evaluate locked `NullKL-RLVR` on 3-seed × 2-order canonical `split.test` (separating completion rate, conditional performance, and paired within-seed contrasts) and on matched 7-stage `T=8 CRG-8` (`seed=72`), accompanied by a self-contained pure-Python-stdlib verification supplement (`verify_from_supplement.py`).

---

## 2. Related Work and Distinction

### 2.1 Continual RLVR on `r/continual_rlvr`
Several prior published papers on `r/continual_rlvr` establish core phenomena and complementary mechanisms on this exact benchmark:

- **Horizon Clipping, Advantage Weighting, and Shortcut Polarization ([1–3]):** Paper [1] diagnosed the `@1024` vs. `@2048` horizon cliff, cross-stage length spillover, and persistent coverage loss; Paper [2] introduced bounded equal-trajectory weighting (`MinEq-ESS`) and reward-variance step gating; Paper [3] mapped predecessor-dependent learnability and shortcut polarization on `color_cube_rotation`. Our stopping-hazard identity (Section 3.2) complements [1–3] by showing analytically why length-normalized advantages zero $F_{\mathrm{len}}$ while leaking $F_{\mathrm{EOS}}$ and why uncensored orthogonalization breaks under right-censored length truncations.
- **Weight-Space Consolidation, Prompt-Free Anchoring, Depth Analysis, and `CRG-8` ([4, 5, 7, 13]):** Paper [4] analyzed the `BF16` low-ULP rounding corridor and boundary-triggered $O(1)$ weight merging; Paper [5] introduced decoupled wake-sleep `ActGRA` consolidation, **including online random-input anchoring and prompt-free Dream-Sleep**; Paper [7] examined stage-balanced SwiGLU consolidation and **depth-dependent consolidation dynamics**; Paper [13] scaled evaluation to the 8-domain `CRG-8` benchmark and introduced Clean-Terminated Accuracy and the non-termination exploit lower bound (`EOS_LB`). `NullKL-RLVR` shares the motivation of prompt-free functional anchoring in [5] and depth sensitivity in [7], while making a distinct algorithmic choice: instead of offline wake-sleep phases, boundary-triggered merging, or synthetic/random inputs, `NullKL-RLVR` computes **online, boundary-free Forward KL directly on live on-policy responses with the task question removed**, weighted by base-model prompt agreement $\rho_{0,t}^{\mathrm{sym}}$.
- **Subspace Damping & Parameter-Efficient Modulation ([6, 8]):** Paper [6] damped `ActGRA` updates against prior activation subspaces (`Sym-GE-ActGRA`); Paper [8] restricted updates to `350K` `FP32` `FFN-IA³` scaling vectors and documented that even with `99.99%` of weights frozen, Reversed `seed=44` still suffered premature shortening. `NullKL-RLVR` operates directly on the policy's output distribution rather than restricting optimizer subspaces or parameter counts.

### 2.2 External Continual RL, Distillation, and Logit-Composition Literature
- **RL's Razor [12] & Information-Geometric Projections (`Csiszár` [14], `Pseudorehearsal` [15], `LwF` [16]):** Shenfeld et al. [12] showed that online RL forgets less than SFT because on-policy updates remain closer in KL to $\pi_0$ on the active task distribution. Csiszár [14] distinguished mode-seeking *I-projection* (Reverse KL) from mode-covering *M-projection* (Forward KL). Classic replay-free continual distillation explored random-input anchoring (Robins' *Pseudorehearsal* [15]) and new-task-input Forward-KL distillation (*Learning without Forgetting*, LwF [16]). `NullKL-RLVR` adapts Forward-KL distillation to generative RLVR by conditioning on live natural-language responses $y$ while stripping the task question $x \to x_{\mathrm{null}}$.
- **Content-Free Functional Anchoring (`CFA` [17]) & Continual Policy Optimization (`CPO` [18]):** External continual-RL works closely parallel our problem formulation. Kumar et al. (`CFA` [17]) directly study content-free functional anchoring and its local geometry via Fisher-weighted embedding-MMD regularization on random token anchors; Luo et al. (`CPO` [18]) explicitly diagnose the mismatch between current-task and prior-task KL penalties and propose a replay-free Fisher parameter-movement surrogate. **Scope distinction:** Our `Random-Tok FwdKL` ablation in Section 5.2 is a simple off-manifold token-level Forward-KL control (`null_kl.py`), **not** an implementation of CFA's Fisher-weighted embedding-MMD objective [17], and therefore does not test or falsify CFA. Rather, `NullKL-RLVR` explores an alternative response-manifold anchor (prompt-removed live rollouts with $\rho_{0,t}^{\mathrm{sym}}$ gating).
- **Negative-Gradient Reweighting (`LENS` [19]) & Discriminative Depth LRs (`ULMFiT` [20]):** Likelihood-reweighted negative gradients [19] target single-task entropy collapse; our supplementary Anchor-B screens (`supplement/EXPLORATORY_SCREENS.md`) show that inflating per-token negative weights $>1.0$ causes severe length/truncation runaway in continual RLVR. Similarly, discriminative depth-LR schedules (`ULMFiT` [20]) exhibit opposite optimal polarity between acquisition and refinement on `Qwen3-4B` (Section 3.1).
- **Decoding-Time Logit Composition (`DExperts` [21], `Classifier-Free Guidance` [22]):** Our exploratory inference-time logit-difference operator in Section 5.3 is algebraically related to expert/anti-expert decoding (`DExperts` [21]) and conditional/unconditional Classifier-Free Guidance for language models (`CFG` [22]), applying the log-ratio between frozen base and trained prompt-removed policies at decoding time.

---

## 3. Empirical Diagnostics and Reduced-Model Motivation

### 3.1 Empirical Depth Diagnostic on `Qwen/Qwen3-4B` (`probe_two_port.py`)

To examine how parameter perturbations and prompt-removed gradients distribute across depth on `Qwen/Qwen3-4B`, we ran a direct 36-layer diagnostic (`probe_two_port.py`, archived in `results_summary.json`) at two `unused_train` checkpoints: **Anchor A** (Stage 1 $\to$ 2 `CCR`, prior task `countdown`) and **Anchor B** (Stage 4 $\to$ 5 `GC`, prior task `shortest_path`). Specifically, the probe measures:
1. **Residual-stream norm growth:** Mean hidden-state L2 norm $\|h_\ell\|_2$ across `L00–L35` on 8 prior-task rollouts.
2. **Per-coordinate sign-perturbation sensitivity (Port 1 proxy):** Perturbing all 7 linear projections in layer $\ell$ (or `embed`) by per-coordinate $\pm\varepsilon$ sign noise ($\varepsilon = 10^{-4}$, cast to `BF16`, averaged over 3 random trials — matching Adam's elementwise sign scale rather than a fixed Frobenius norm) and measuring normalized output logit RMS drift $\Delta\mathrm{Logit}/\varepsilon$ on prior-task rollouts.
3. **Prompt-removed gradient cosine (Port 2 proxy):** Computing signed success/failure mean log-likelihood gradients ($\pm 1 \cdot \nabla_\theta \overline{\log \pi_\theta}(y \mid \cdot)$ across 8 active-task rollouts — a lightweight proxy rather than full group-centered, importance-corrected `Dr. GRPO` updates) with full prompt ($g_x$) versus prompt-removed template ($g_{\mathrm{null}}$), and measuring per-layer cosine $\cos(g_x^{(\ell)}, g_{\mathrm{null}}^{(\ell)})$.

Across both checkpoints (**Figure 1a–b**), this diagnostic reveals a consistent opposing depth gradient:
- **Residual norm expansion:** $\|h_\ell\|_2$ grows **`642×`** on Anchor A (`L00: 1.03` $\to$ `L35: 657.9`) and **`621×`** on Anchor B (`L00: 1.01` $\to$ `L35: 629.3`), with a `~3×` jump between `L06` and `L07`.
- **Early-layer perturbation sensitivity:** Output logit sensitivity per unit sign perturbation peaks at `L00–L06` (`L06`: `669.7` on Anchor A, `868.5` on Anchor B) and decays **`2.46×` / `2.33×`** by `L35` (`271.7` / `373.5`).
- **Late-layer prompt-removed gradient alignment:** $\cos(g_x^{(\ell)}, g_{\mathrm{null}}^{(\ell)})$ starts near zero in early layers (`L00–03` mean: `0.072` Anchor A, `-0.002` Anchor B; `L00–11` mean: `0.123` / `0.030`), rises through middle layers (`L12–23` mean: `0.323` / `0.211`), and peaks in upper layers (**`L24–35` mean: `0.497` Anchor A / `0.377` Anchor B**; `L35`: `0.590` / `0.513`; **`final_norm`: `0.601` Anchor A / `0.729` Anchor B**).
- **Tied `embed/lm_head`:** The tied embedding/readout matrix sits near the peak of *both* perturbation sensitivity (`684.4` / `844.0`) and prompt-removed cosine (`0.636` / `0.485`; frozen in standard `ActGRA` and our `Dense` runs).

We treat these probe measurements strictly as an empirical architectural diagnostic on `Qwen/Qwen3-4B`, not as a universal theorem. Empirically, a matched-mean-LR `5 × 2` static depth-LR screen across Anchor A and Anchor B (**Figure 1c**; complete tables in `supplement/EXPLORATORY_SCREENS.md`) exhibits polarity reversal: damping early layers (`sft_depth_lr [0.5->1.0]`) performs best on Anchor A (`49.17%` vs. `uniform_078x 38.82%`), whereas damping late layers (`inv_depth_lr [1.0->0.5]`) performs best on 2-seed Anchor B (`63.67 ± 0.25%` vs. `sft_depth_lr 60.10%`), while standalone `def_inv_depth_lr_s44` degrades sharply at Stage 2 (`31.07%` vs. `def_seq 38.08%`). This motivates targeting the output distribution rather than relying on a fixed depth-LR schedule.

![Empirical 36-layer Pre-LN depth diagnostic on Qwen3-4B: residual norm growth, early-layer sign-perturbation sensitivity decaying 2.3-2.5x across depth, late-layer prompt-removed gradient cosine climbing to 0.497/0.377 in L24-35 and 0.601/0.729 at final_norm, and static depth-LR polarity reversal between Anchor A and Anchor B](supplement/figure-1.png)

*Figure 1: Empirical 36-layer depth diagnostic on `Qwen/Qwen3-4B` (`probe_two_port.py`): (a) `621×–642×` residual hidden norm growth across `L00–L35`; (b) normalized per-coordinate BF16 sign-perturbation sensitivity decaying `2.33×–2.46×` alongside signed-LL prompt-removed gradient cosine climbing to `L24–35` mean `0.497/0.377` and `final_norm` `0.601/0.729`; (c) matched-mean-LR static depth-LR polarity reversal between Anchor A (`sft_depth_lr`) and Anchor B (`inv_depth_lr`).*

### 3.2 Stopping-Hazard Score Identity in an Absorbing-Hazard Toy Model

Modeling sequence termination as a geometric absorbing hazard $h = \sigma(u_{\mathrm{stop}})$ with completion indicator $e_i \in \{0, 1\}$ ($e_i = 0$ on right-censored length truncations) gives the exact score $\frac{\partial}{\partial u_{\mathrm{stop}}}\log P(y_i) = e_i - h L_i$. Summing over a `Dr. GRPO` group $\{A_i, L_i, e_i\}_{i=1}^G$ yields the two-term stopping force:

$$
\nabla_{u_{\mathrm{stop}}} J = \sum_{i=1}^{G} A_i e_i - h \sum_{i=1}^{G} A_i L_i \;\triangleq\; F_{\mathrm{EOS}} - h F_{\mathrm{len}}.
$$

On non-truncated groups ($e_i \equiv 1$, **Model 4, Figure 2c**, 30-seed simulation in `verify_reduced_models.py`), `Dr. GRPO` enforces $F_{\mathrm{EOS}} = \sum A_i = 0$ while leaking $F_{\mathrm{len}} = \sum A_i L_i$ ($g_u = +0.8658$, unseen Domain-1 accuracy `8.51%`); length-normalized `1/L_i` zeroes $F_{\mathrm{len}}$ while breaking $\sum A_i = 0$ ($g_u = +0.7427$, `11.91%`); sign-preserving length orthogonalization (`LenOrtho-GRPO`) attenuates both terms (`g_u = +0.1786`, `34.00%` in Model 4; `#1` of 21 exploratory arms on 2-seed Anchor B: `57.70±0.52% @1k`, `62.64±0.78% @2k`). However, on full 5-stage Default `unused_train` (`def_len_ortho_s44`), right-censored Stage-1 `CD` timeouts ($e_i = 0$) break the orthogonalization cancellation, inflating length (`L@2k 815–1,063`) and lowering final `@2k` accuracy (`57.02%` vs. `def_seq 59.35%`); restricting orthogonalization to completed traces (`rev2_censored_len_ortho`) removes timeout bloat but still stays trapped in Stage-1 `GC` direct-JSON (`32.90%`). Exhaustive Phase-2 screens are archived in `supplement/EXPLORATORY_SCREENS.md`.

![Exploratory Anchor-B length-accuracy correlation across 19 arms (R^2=74.7%), 2-seed Anchor-B variance compression under LenOrtho, and Model-4 absorbing-hazard stopping-force comparison](supplement/figure-2.png)

*Figure 2: Length-attractor sensitivity and absorbing-hazard stopping-force diagnostic (`verify_reduced_models.py`, Model 4): (a) mean length vs. `acc|nt` across 19 Anchor-B arms ($r=+0.8644, R^2=74.7\%$); (b) 2-seed Anchor-B dual-horizon comparison; (c) exact stopping-hazard force $g_u = F_{\mathrm{EOS}} - h F_{\mathrm{len}}$ in Model 4.*

### 3.3 Reduced-Model Motivation (Precisely Scoped Propositions; Proofs in Appendix A)

To motivate why removing the prompt and switching from Reverse to Forward KL behave qualitatively differently, we analyze two idealized reduced models whose **complete assumptions and proofs appear in Appendix A**. We explicitly separate what is exact in these toy models from what remains an empirical hypothesis in shared-weight neural training.

#### Proposition 1 (Separable 2-Factor Exponential-Family Motivation)
Consider a 2-factor exponential family with *assumed separable coordinates* $(u, v) \in \mathbb{R}^{d_u} \times \mathbb{R}^{d_v}$:

$$
p_{u, v}(y \mid x) = \exp\!\Big(\langle u, \phi(y) \rangle + \langle v, \psi(x, y) \rangle - A(u, v; x)\Big), \qquad p_u(y \mid x_{\mathrm{null}}) = \exp\!\Big(\langle u, \phi(y) \rangle - A_0(u)\Big),
$$

with frozen base parameters $(u_0, v_0)$, prompt-conditioned Fisher block $\mathcal{I}_{vv} = \nabla_v^2 A(u_0, v_0; x)$, and a strictly concave local quadratic task reward in $v$ around $v_0$ with positive-definite negative Hessian $H_{\mathrm{task}} \succ 0$ and score $g_{\mathrm{task}}$ (full statement in Appendix A.1). Then:
1. Under **On-Prompt KL** ($D_{\mathrm{KL}}^{\mathrm{prompt}}$, either Forward or Reverse, sharing the same second-order Fisher $\mathcal{I}_{vv}$ at $(u_0, v_0)$), the local optimum in $v$ suffers shrinkage $\Delta v_{\mathrm{prompt}}^* = (H_{\mathrm{task}} + \beta \mathcal{I}_{vv})^{-1} g_{\mathrm{task}}$ relative to the unconstrained step $\Delta v_{\mathrm{RL}} = H_{\mathrm{task}}^{-1} g_{\mathrm{task}}$.
2. Under **Null-Prompt KL** $D_{\mathrm{KL}}^{\mathrm{null}}(u) = D_{\mathrm{KL}}(p_{u_0}(\cdot \mid x_{\mathrm{null}}) \,\|\, p_u(\cdot \mid x_{\mathrm{null}}))$, because $p_u(\cdot \mid x_{\mathrm{null}})$ excludes $v$ by definition, $\nabla_v D_{\mathrm{KL}}^{\mathrm{null}}(u) \equiv 0$ for all $\beta > 0$, so $\Delta v_{\mathrm{null}}^* = \Delta v_{\mathrm{RL}}$ (zero local shrinkage in $v$) and the anchor does not penalize deviations from prompt-specific base biases $v_0$.

**Shared-Parameter Neural Caveat:** In a shared-weight transformer where $(u(\theta), v(\theta))$ are nonlinear functions of shared weights $\theta$ with matrix-valued Jacobians $J_u, J_v$, Null-Prompt KL does **not** guarantee exact orthogonality: its Gauss–Newton curvature pullback $H_{\mathrm{null}} = J_u^\top \mathcal{I}_{uu} J_u$ is matrix-valued and depends on singular values, the Fisher metric $\mathcal{I}_{uu}$, and the update direction, so Null-KL updates can still alter prompt-specific behavior $\Delta_\theta$ through shared Jacobians. Measured gradient cosine between two loss gradients (Section 3.1) is therefore an empirical directional proxy rather than an identified estimate of $J_u^\top \mathcal{I}_{uu} J_u$.

#### Proposition 2 (2-State Bernoulli Stationary Equilibrium: Reverse vs. Forward KL)
Consider a scalar Bernoulli choice between a short shortcut $S$ and deliberative CoT $C$ with fixed base prior $q = P_0(C) \in (0, 1)$, current probability $\pi = \sigma(u)$, and fixed shortcut reward advantage $\Delta = R_S - R_C > 0$. Maximizing $J(\pi) = \pi R_C + (1-\pi) R_S - \beta D_{\mathrm{KL}}$ over $u \in \mathbb{R}$ gives the unique stationary equilibria (proof in Appendix A.2):
- **Reverse KL** $D_{\mathrm{KL}}(\pi \,\|\, q)$: restoring logit gradient $\beta\pi(1-\pi)\log\frac{(1-\pi)q}{\pi(1-q)} = O(\pi\log\pi) \to 0$ as $\pi \to 0$, yielding an **exponentially small** stationary probability:
  $$
  \pi_{\mathrm{rev}}^* = \frac{q e^{-\Delta/\beta}}{q e^{-\Delta/\beta} + (1 - q)} \;\le\; \frac{q}{1-q} e^{-\Delta/\beta}.
  $$
- **Forward KL** $D_{\mathrm{KL}}(q \,\|\, \pi)$: non-vanishing restoring logit gradient $\beta(q - \pi) \to \beta q > 0$ as $\pi \to 0$, yielding an **algebraic stationary lower bound**:
  $$
  \pi_{\mathrm{fwd}}^* = \frac{(\Delta + \beta) - \sqrt{(\Delta + \beta)^2 - 4\Delta\beta q}}{2\Delta} \;\ge\; \frac{\beta q}{\beta + \Delta}.
  $$

**Explicit Five-Gap Bridge to Implemented Neural Training:** Proposition 2 is an exact stationary-point statement for a scalar Bernoulli objective under fixed rewards; it is **not** a sequence-level guarantee for finite-step neural RLVR. Five substantive differences separate Proposition 2 from implemented `NullKL-RLVR` (Section 4):
1. *Finite-step non-stationary dynamics:* Neural RLVR takes finite stochastic `ActGRA`/`Adam` steps under shifting rewards rather than converging to a fixed-reward stationary point.
2. *Chain-rule support mismatch:* The sequence-level chain rule for $D_{\mathrm{KL}}(\pi_0(\cdot \mid x_{\mathrm{null}}) \,\|\, \pi_\theta(\cdot \mid x_{\mathrm{null}}))$ requires averaging next-token KL over prefixes drawn from the reference distribution $\pi_0(\cdot \mid x_{\mathrm{null}})$; our online implementation instead evaluates next-token KL along **current prompt-conditioned on-policy rollouts** $y^{(m)} \sim \pi_\theta(\cdot \mid x^{(m)})$ after stripping $x^{(m)}$.
3. *Weighting, masking, and normalization:* The implementation multiplies each token's KL by base agreement $\rho_{0,t}^{\mathrm{sym}}$, masks $t < t_{\min}$, and normalizes each rollout by its weighted length $\sum_{t \ge t_{\min}} \rho_{0,t}^{\mathrm{sym}}$.
4. *Skip coupling:* In our locked Phase-4 trainer, `NullKL` executes inside the active-gradient branch and is skipped on `zero_variance` RL rounds (which directly caused our disclosed `def_null_kl_s42` Stage-1 abort, Section 5.4).
5. *Bucketed Top-$K$ residual-tail freedom and conditional-vs-unconditional gap:* Preserving a bucketed Top-$K$-plus-tail KL lower bound does **not** protect individual modes inside the residual tail (for example, in a 3-outcome Top-1+tail model with reference $(0.8, 0.1, 0.1)$ and policy $(0.8, 0.2-\epsilon, \epsilon)$, the bucketed KL is identically $0$ even as the third outcome approaches $0$; verified in `verify_from_supplement.py`), and protecting an unconditional token bucket does not by itself bound a prompt-conditioned sequence event if $\Delta_\theta(x, y)$ shifts sharply.

**Numerical Reduced-Model Verification (`verify_reduced_models.py`, CPU):**
- *Model 5 (300 steps, separable multi-action toy model):* At $\beta=0.50$, On-Prompt KL limits Domain-2 mastery to `57.87%` (`D1 BWT -7.46 pp`), while Null-KL reaches `97.38%` (`D1 BWT -1.40 pp` vs. unregularized `-42.02 pp`).
- *Model 6A ($q=0.25, \Delta=0.20$):* At $\beta \in \{0.002, 0.01, 0.03\}$, $\pi_{\mathrm{rev}}^* \in \{1.24\times 10^{-44}, 6.87\times 10^{-10}, 4.24\times 10^{-4}\}$ vs. $\pi_{\mathrm{fwd}}^* \in \{2.48\times 10^{-3}, 1.20\times 10^{-2}, 3.36\times 10^{-2}\}$.
- *Model 6B (20-seed `B=96` `Adam` toy phase diagram, $q=0.08$, $R_S=0.72$, $R_C(v) \in [0.48, 1.00]$, **Figure 4a**):* Only Null Forward KL attains `20/20` CoT breakout across $\beta \in \{0.01, 0.03, 0.10\}$ while preserving `>99.8%` CoT skill; On-Prompt Reverse KL peaks at `45%` breakout across all tested $\beta$.

**Empirical Unmasked-Subspace Hypothesis:** Guided by these diagnostics, we hypothesize empirically that hard-masking subsets of parameters (`L00–23` via stop-gradient) or early token positions (`t < 8`) from Null-KL will allow drift to concentrate in the unmasked coordinates and degrade performance. We test this hypothesis directly in Section 5.2 rather than asserting it as a theorem.

---

## 4. Method: Agreement-Gated Counterfactual `NullKL-RLVR`

Our implemented online objective (`ecotone/null_kl.py`, locked SHA-256 `0ab9c3ae...`) augments `Dr. GRPO` with three lightweight components on every active RLVR update:

1. **Counterfactual Prompt Removal Along Live Rollouts:** From the current active RLVR batch, select $M = 16$ live on-policy rollouts $\{y^{(m)}\}_{m=1}^M$ (balanced across distinct prompts; zero replay buffers, zero synthetic prompt generators). Form the counterfactual context by replacing each task prompt $x^{(m)}$ with an empty chat user template $x_{\mathrm{null}}$ while keeping response tokens $y^{(m)}$ verbatim.
2. **Bucketed Top-32 (+ Residual Tail) Forward KL:** To avoid materializing full 151,936-vocabulary soft targets across $M$ sequences in VRAM, we compute Bucketed Top-$K$ ($K=32$) + residual tail Forward KL from the frozen Stage-0 base model $\pi_0(\cdot \mid x_{\mathrm{null}}, y_{<t})$. Let $\mathcal{V}_t^{(K)}$ be the Top-32 token set under $\pi_0$, $q_t^{\mathrm{tail}} = 1 - \sum_{w \in \mathcal{V}_t^{(K)}} \pi_0(w)$, and $p_{\theta, t}^{\mathrm{tail}} = 1 - \sum_{w \in \mathcal{V}_t^{(K)}} \pi_\theta(w)$. Then:
   $$
   D_{\mathrm{KL}}^{\text{Top-}K+\text{tail}}\!\big(\pi_0 \,\|\, \pi_\theta\big) = \sum_{w \in \mathcal{V}_t^{(K)}} \pi_0(w) \log\frac{\pi_0(w)}{\pi_\theta(w)} + q_t^{\mathrm{tail}} \log\frac{q_t^{\mathrm{tail}}}{p_{\theta, t}^{\mathrm{tail}}}.
   $$
   As proved in Appendix A.3, this 33-bin surrogate is a non-negative lower bound on full-vocabulary Forward KL (`< 50 MB` cache) whose logit gradient is **exact** on every Top-32 token ($\frac{\partial}{\partial z_j} = \pi_\theta(j) - \pi_0(j)$ for $j \in \mathcal{V}_t^{(K)}$) and constrains total tail mass ($\frac{\partial}{\partial z_j} = \pi_\theta(j)(1 - q_t^{\mathrm{tail}}/p_{\theta,t}^{\mathrm{tail}})$ for $j \notin \mathcal{V}_t^{(K)}$), while leaving individual probability redistributions *within* the residual tail unconstrained (Section 3.3).
3. **Symmetric Base-Agreement Gating ($\rho_{0,t}^{\mathrm{sym}}$) with $t_{\min} = 1$:** To downweight prompt-specific tokens (e.g., input integers or graph labels) that the blindfolded base model cannot predict without seeing $x$, we weight each position $t \ge t_{\min}$ by frozen base-model agreement:
   $$
   \rho_{0,t}^{\mathrm{sym}} = \exp\!\left(-\left|\log \pi_0(y_t \mid x_{\mathrm{null}}, y_{<t}) - \log \pi_0(y_t \mid x, y_{<t})\right|\right) \in (0, 1], \qquad t_{\min} = 1.
   $$
   Setting $t_{\min} = 1$ skips only token `0` (initial response boundary) while covering early opener positions `t=1..7`. On every active `Dr. GRPO` update (`updated == True`), we optimize:
   $$
   \mathcal{L}_{\mathrm{NullKL}}(\theta) = \mathcal{L}_{\mathrm{Dr.GRPO}}(\theta) + \beta \cdot \frac{1}{M}\sum_{m=1}^{M} \frac{\sum_{t \ge t_{\min}} \rho_{0,t}^{\mathrm{sym}} D_{\mathrm{KL}}^{\text{Top-32+tail}}\!\big(\pi_0(\cdot \mid x_{\mathrm{null}}, y_{<t}^{(m)}) \,\|\, \pi_\theta(\cdot \mid x_{\mathrm{null}}, y_{<t}^{(m)})\big)}{\sum_{t \ge t_{\min}} \rho_{0,t}^{\mathrm{sym}}},
   $$
   with locked default $\beta = 0.03$. On `zero_variance` RL rounds (when all 16 prompt groups have uniform reward), no gradient step is taken.

### Pre-Training Static Safety and Separation Audit (`probe_null_kl_anatomy.py`, Figure 3a)
Before RLVR training, we audited `NullKL` on real `Qwen/Qwen3-4B` `countdown` and `graph_color` rollouts (`results_summary.json`):
- **No early OOD refusal or early-EOS poisoning:** Under empty prompt $x_{\mathrm{null}}$, frozen $\pi_0$ assigns `p0_refusal_null = 0.0000` and `p0_eos_null = 0.0000` across `t=0..15`, and matches conditional EOS probability mid-sequence (`0.00164` vs. `0.00164`).
- **Gradient distinction from On-Prompt KL:** Global gradient cosine between $\nabla \mathcal{L}_{\mathrm{NullKL}}$ and $\nabla \mathcal{L}_{\mathrm{PromptKL}}$ is `+0.330` (`CD`) and `+0.483` (`GC`), with early-layer (`L00–11`) gradient norm ratio `0.353×` on `CD` and late-layer (`final_norm`) cosine `0.83–0.91`.
- **Resource cost:** Zero historical replay data, zero inference overhead, single checkpoint, and `+20%–30%` training wall-time per active update (`~23s` vs. `18.5s` on one RTX PRO 6000) plus a frozen base reference copy (`~7.6 GiB`).

---

## 5. Experimental Results

### 5.1 Experimental Protocol, Metric Definitions, and Pre-Registration Firewall

All GPU experiments use pinned `Qwen/Qwen3-4B` [9] on Reasoning Gym [10] (`updates_per_stage = 40`, `prompts_per_round = 16`, `train_samples = 6`, `eval_samples = 4`, `lr = 1e-6`, `BF16 ActGRA` unless labeled `FP32 Dense AdamW`). Every checkpoint is evaluated at both `@1024` (canonical starter horizon) and `@2048` (unclipping the Horizon Cliff [1]).

**Operational Metric Definitions (Exact Benchmark Parity):** For a $T$-task stream with stage-by-task accuracy matrix $R_{s, i}$ ($s \in \{0,\ldots,T\}$, $i \in \{0,\ldots,T-1\}$ in training order), we follow `starter/metrics.py` exactly:
- `FinalAvg` $= \frac{1}{T}\sum_{i=0}^{T-1} R_{T, i}$ (`avg@4`) and `pass@4` (at least 1 correct of 4 draws);
- **Forward Transfer:** $\mathrm{FWT} = \frac{1}{T-1}\sum_{i=1}^{T-1}(R_{i, i} - R_{0, i})$;
- **Task Learning Gain (benchmark definition):** $\mathrm{TLG} = \frac{1}{T}\sum_{i=0}^{T-1}(R_{i+1, i} - R_{i, i})$ (post-acquisition minus *immediately pre-acquisition*, satisfying the exact decomposition identity $\mathrm{FinalAvg} - \mathrm{BaseAvg} = \frac{T-1}{T}\mathrm{FWT} + \mathrm{TLG} + \frac{T-1}{T}\mathrm{BWT}$ to `< 1e-12`, verified in `verify_from_supplement.py`);
- **Backward Transfer & Worst Mid-Run Drop:** $\mathrm{BWT} = \frac{1}{T-1}\sum_{i=0}^{T-2}(R_{T, i} - R_{i+1, i})$, `WorstBWT` $= \min_i (R_{T,i} - R_{i+1,i})$, and `WorstMid` $= \min_{i < T-1,\, s \ge i+2}(R_{s, i} - R_{i+1, i})$;
- **Anytime:** mean `avg@4` across post-training stages $s=1,\ldots,T$;
- **Termination & Non-Truncated Competence [13]:** `acc|nt` (accuracy conditioned on non-truncated completions), mean response length `Len`, truncation rate `Tr%`, **Clean-Terminated Accuracy** $\mathrm{Cln} = \frac{1}{T}\sum_t \mathrm{acc}|\mathrm{nt}_t (1 - \mathrm{Tr}_t)$, and the truncation-exploit lower bound $\mathrm{EOS\_LB} = \frac{1}{T}\sum_t \max(0, \mathrm{avg}_t + \mathrm{Tr}_t - 1)$;
- **Diversity & Surprisal Calibration:** intra-prompt winning 4-gram diversity (`4gWin`), mean unique valid answers (`UniqV`), opener entropy (`OpEnt`), and win-vs-fail mean token-surprisal margin $\Delta S = \bar{I}_{\mathrm{fail}} - \bar{I}_{\mathrm{win}}$ (positive when failed traces carry higher per-token surprisal than correct traces).

**Test-Split Firewall & Pre-Registration:** All mechanistic diagnostics, exploratory screens, ablations, and hyperparameter choices were run exclusively on the disjoint `unused_train` split (`200` prompts/task). Zero training or evaluation touched canonical `split.test` or `T=8 CRG-8` (`SHA-256 7738a99f89c76908eb7e0939314a7f88a95eb31c7110e23cf4a0a87edc0c3066`) prior to our timestamped Public Pre-Registration (`r/continual_rlvr/post/25`, `2026-12-25T07:33:36Z`, bundled verbatim in `supplement/PREREGISTRATION.md`), which locked exact code SHA-256 checksums, `--objective null_kl --kl-beta 0.03 --kl-rollouts 16 --kl-rho-min-pos 1`, starter parity `--max-rounds-per-stage 50`, and 100% seed disclosure.

---

### 5.2 Controlled Ablations & Cross-Optimizer Check (`unused_train`, `seed = 44`)

We isolate each design choice of `NullKL-RLVR` on Reversed 2-stage (`graph_color -> string_manipulation`, **Table 1**, **Figures 3–4**) and full 5-stage Dual-Order streams (**Table 2**).

#### Table 1: Reversed 2-Stage (`GC -> SM`) Ablation Matrix & Cross-Optimizer Generality (`unused_train`, `seed=44`)

| Arm (Optimizer) | S1 `@2k` avg (`GC`) | S2 `@1k` avg / pass | S2 `@2k` avg / pass | S2 `acc\|nt` | Anytime `@1k / @2k` | S2 `L@2k` | S2 `4gWin` | Control Role / Outcome |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| `On-Prompt RevKL` ($\beta{=}0.002$) | 23.15 (74.1) | 24.73 / 29.90 | 24.73 / 29.90 | 24.73 | 23.94 / 23.94 | **25.4** | **0.042** | Matched Reverse KL: collapses to short answers (`L=25`, `SP=0.0%`) |
| `On-Prompt FwdKL` ($\beta{=}0.01$) | 16.65 (40.0) | 39.00 / 59.60 | 39.85 / 61.00 | 43.19 | 27.83 / 28.25 | 636.8 | 0.853 | High-$\beta$ On-Prompt KL: chokes Stage-1 `GC` (`40.0%`) |
| `Port2-Only FwdKL` ($\beta{=}0.05$) | 22.15 (79.6) | 28.20 / 48.30 | 36.00 / 59.80 | 42.86 | 25.18 / 29.08 | 1069.6 | 0.895 | Stop-grad `< L24`: collapses `GC` (`79.6 -> 39.0%`) |
| `Random-Tok FwdKL` ($\beta{=}0.03$) | 27.98 (80.1) | 41.45 / 59.70 | 48.72 / 67.10 | 53.75 | 34.69 / 38.35 | 909.6 | 0.869 | Off-manifold random-token control (not CFA [17]): trapped S1 `L=67` |
| `Dr. GRPO Seq` (`BF16 ActGRA`) | 24.93 (83.8) | 29.72 / 46.20 | 51.90 / 72.70 | 68.41 | 27.32 / 38.41 | 1237.0 | 0.867 | Unregularized baseline: S1 `L=67` + S2 `6.3×` length spike (`GC@1k -62.5 pp`) |
| `Censored LenOrtho` (`0%` oh) | 32.90 (86.4) | 39.12 / 56.30 | 50.22 / 70.00 | 59.38 | 35.80 / 41.56 | 1100.3 | 0.880 | Completed-only length control: still trapped S1 `L=67` |
| `On-Prompt FwdKL` ($\beta{=}0.002$) | 42.73 (95.5) | 45.20 / 62.40 | 46.33 / 63.70 | **47.14** | 43.40 / 44.53 | 642.7 | 0.868 | Best on-prompt control: survives S1, lower `@2k acc|nt` & `5×` $\beta$-cliff |
| `NullKL-RLVR` ($\beta{=}0.01$) | 42.47 (96.9) | 40.12 / 59.60 | 46.77 / 65.60 | 52.15 | 40.14 / 44.62 | 950.6 | **0.887** | Stable CoT breakout R5–6, positive `GC@2k` BWT (`+0.75 pp`) |
| **`NullKL-RLVR` ($\beta{=}0.03$, Ours)** | **42.65 (96.8)** | **45.75 / 62.60** | **51.20 / 69.50** | **60.10** | **43.49 / 46.93** | **925.9** | **0.866** | **Best 2-stage Anytime:** `kl: 0.048 -> 0.027` breakout, `GC@2k BWT 0.00 pp` |
| `FP32 Dense Seq` (`AdamW`, `+32G`) | 35.70 (83.2) | 44.25 / 62.00 | 47.20 / 65.10 | 52.06 | 39.82 / 41.45 | 823.4 | 0.851 | Uncompressed optimizer baseline: `10×` lower KL drift, avoids BF16 whiplash |
| **`FP32 Dense + NullKL` ($\beta{=}0.03$)** | **37.77 (91.2)** | **42.98 / 60.70** | **47.23 / 64.40** | **52.67** | **40.07 / 42.50** | **862.1** | **0.848** | Cross-optimizer check: `+2.07 pp` S1 (`GC +8.0 pp`), `+1.05 pp` Anytime `@2k` |

*Note:* Row `NullKL-RLVR (beta=0.03)` reports the full 5-stage `rev_null_kl_b003_s44` Stage 1–2 checkpoints (an independent 2-stage replicate `rev2_null_kl_b003` achieved `S1 41.00%`, `S2 @1k 44.47/62.50%`, `S2 @2k 48.95/67.10%`, `acc|nt 56.97%`, `Anytime 41.94/44.98%`).

Four clear ablation results emerge from **Table 1**:
1. **Forward vs. Reverse KL at matched $\beta = 0.002$:** Flipping only the KL direction while holding $\beta=0.002$, Top-32 bucketing, $M=16$, and `seed=44` identical caused severe shortening collapse: Stage 1 dropped `-19.58 pp` to `L = 24.8` tokens (`SP = 0.0%`), and Stage 2 stayed collapsed at `24.73 / 29.90%` (`L = 25.4`, `4gWin = 0.042`)—`-21.60 / -33.80 pp` below matched Forward On-Prompt KL and `-26.47 / -39.60 pp` below `NullKL-RLVR`.
2. **Stage-1 CoT Breakout Dynamics (`Figure 3b`, `round_telemetry.json`):** In `rev2_null_kl_b003`, Stage 1 broke out of `L=67` direct JSON at Rounds 27–32 as blindfolded `kl_nats` *dropped* from `0.048` to `0.027 nats` upon entering CoT, whereas `On-Prompt FwdKL` at $\beta=0.01$ choked Stage-1 `GC` at `40.0%` (`-26.1 pp` vs. $\beta=0.002$).
3. **Null-Prompt vs. On-Prompt Forward KL & Off-Manifold Control:** Optimal `On-Prompt FwdKL` (`b=0.002`) survived Stage 1 (`42.73%`), yet incurred higher KL drift (`0.076` vs. `0.012 nats`), trailed on Stage-2 `@2k acc|nt` (`47.14%` vs. `56.97–60.10%`), and showed sharp $\beta$-sensitivity. Our simple off-manifold `Random-Tok FwdKL` control remained trapped at `L=67` in Stage 1 (`27.98%`); we reiterate that this token-level KL control does not implement or falsify CFA [17].
4. **Cross-Optimizer Check (`FP32 Dense AdamW`):** Switching to uncompressed `FP32 Dense AdamW` reduced KL drift `10×` and eliminated BF16's Stage-2 length explosion; adding `NullKL` still improved Stage-1 accuracy (`+2.07 pp`, `GC +8.0 pp` to `91.2%`) and 2-stage Anytime `@2k` (`42.50%` vs. `41.45%`).

![NullKL-RLVR pre-training static audit, Stage-1 graph_color CoT breakout where blindfolded KL drops from 0.048 to 0.027 nats, and full 5-stage Reversed-order trajectory on unused_train](supplement/figure-3.png)

*Figure 3: `NullKL-RLVR` diagnostic audit and `unused_train` Reversed-order trajectory (`seed=44`): (a) static gradient cosine vs. On-Prompt KL across layer bands (`probe_null_kl_anatomy.py`); (b) Stage-1 `graph_color` CoT breakout (`kl: 0.048 -> 0.027 nats`); (c) full 5-stage Reversed trajectory (`+15.53 / +17.50 pp @2048` over `Dr. GRPO Seq`).*

---

#### Table 2: Full 5-Stage Dual-Order Ablations & Early-Token Coverage (`t_min=8 -> 1`) (`unused_train`, `seed=44`, Benchmark `TLG`)

| Order & Method | `@1k` avg / pass | `@2k` avg / pass | `@2k` Anytime | `@2k` `FWT` / `TLG` | `@2k` `BWT` / `W-Mid` | `@2k` `acc\|nt` | `L@2k` | `UniqV` | `S_fail` / $\Delta S$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **Rev** `Dr. GRPO Seq` | 42.95 / 56.30 | 44.80 / 57.10 | 42.39 | +11.34 / +23.33 | -10.03 / -37.12 | 60.70 | 648.4 | 0.944 | 0.057 / +0.002 |
| **Rev** **`NullKL` ($\beta{=}0.03$)** | **57.70 / 73.60** | **60.32 / 74.60** | **54.51** | **+16.62 / +28.32** | **-2.09 / -4.75** | **63.52** | 716.5 | **1.391** | **0.331 / +0.036** |
| **Def** `Dr. GRPO Seq` | **57.30** / 66.90 | **59.35** / 68.10 | 50.75 | +17.69 / **+22.62** | +1.78 / **-3.50** | 64.96 | 647.5 | 1.268 | 0.269 / +0.061 |
| **Def** `On-Prompt FwdKL` (`0.002`) | 54.57 / 67.30 | 58.40 / 69.80 | 48.51 | +17.44 / +21.82 | **+2.56** / -7.37 | 63.94 | 653.5 | 1.320 | — |
| **Def** `NullKL` (`t_min=8`) | 51.17 / 65.00 | 53.12 / 68.00 | 47.48 | +17.09 / +20.37 | -1.88 / -11.00 | 58.63 | 709.9 | 1.313 | 0.233 / +0.025 |
| **Def** **`NullKL` (`t_min=1`, locked)** | 54.05 / **68.50** | 58.53 / **71.50** | **52.16** | **+23.41** / +20.32 | -1.37 / -4.25 | **67.59** | 791.2 | **1.339** | 0.242 / +0.049 |

*All `FWT`, `TLG`, `BWT` values satisfy the exact benchmark decomposition identity (`<1e-12` error, verified in `verify_from_supplement.py`).*

Key findings from **Table 2** (paired prompt-bootstrap 95% CIs reproduced directly from `paired_prompts.json`, $N=1,000$ prompts on this single seed):
1. **Reversed-Order Gain (`+15.53 / +17.50 pp @2048`):** `NullKL` beats `rev_seq_s44` by **`+15.53 pp [+13.45, +17.70]` on `@2k avg@4`** and **`+17.50 pp [+15.10, +20.30]` on `@2k pass@4`**, winning all 5/5 tasks (`GC 96.8/100%`, `SM 35.2/47.0%`, `SP 74.2/92.0%`, `CCR 55.9/80.5%`, `CD 39.5/53.5%`), improving `FWT` (`+5.28 pp`), `TLG` (`+4.99 pp`), `BWT` (`+7.94 pp`), `WorstMid` (`-4.75` vs. `-37.12 pp`), and surprisal calibration ($\Delta S = +0.036$ vs. $+0.002$).
2. **Early-Token Coverage (`t_min = 8 -> 1`) & Default Tradeoff:** Masking tokens `t=0..7` (`t_min=8`) concentrated drift in opener phrasing (`OpEnt 3.39 -> 1.71`, dropping `SP` to `52.2%`). Extending coverage to `t_min=1` (`def_null_kl_b003_p1_s44`) recovered **`+5.41 / +3.50 pp @2k`** (`SP +17.2 pp` to `69.4/86.5%`), beating `def_seq_s44` on **`@2k pass@4 (+3.40 pp [+1.40, +5.40])`**, `FWT (+5.72 pp)`, `Anytime (+1.41 pp)`, and `acc|nt (+2.63 pp)`, while slightly trailing on `@2k avg@4` (`-0.83 pp [-2.38, +0.68]`) and `@1k avg@4` (`54.05%` vs. `57.30%`, due to longer `L=791` deliberations) and `TLG` (`+20.32` vs. `+22.62`). Against `def_on_prompt_kl_b0002_s44`, locked `NullKL` (`t_min=1`) won `@2k Anytime (+3.65 pp)`, `acc|nt (+3.65 pp)`, `pass@4 (+1.70 pp)`, `FWT (+5.97 pp)`, and `WorstMid (-4.25 vs. -7.37 pp)`.

![Reduced-model 2x2 phase diagram, real Qwen3-4B 9-arm Reversed Anytime ablation matrix including FP32 Dense AdamW, and full 5-stage Dual-Order early-token coverage comparison](supplement/figure-4-causality.png)

*Figure 4: Ablation synthesis on `unused_train` (`seed=44`): (a) Reduced Model 6B 20-seed breakout phase diagram; (b) 9-arm Reversed `GC -> SM` Anytime `@1024/@2048` matrix including `FP32 Dense AdamW`; (c) full 5-stage Dual-Order comparison and `t_min = 8 -> 1` early-token coverage recovery.*

---

### 5.3 Exploratory Decoding-Time Logit Transplantation (`probe_prior_transplant`)

To probe decoding-time logit composition related to `DExperts` [21] and `CFG` [22] without gradient updates, we evaluated an exploratory inference-time operator on the Stage-2 `FP32 Dense` sequential checkpoint (`rev2_dense_seq_s44`, `48` `unused_train` prompts × `2` samples per task across `GC`, `SM`, and unseen `SP`). Specifically, `transplant_next_logprobs` computes the clipped prompt-removed log-probability difference on the union top-64 support $\mathcal{U}_t = \mathrm{Top}_{64}(\log\pi_\theta(\cdot|x, y_{<t})) \cup \mathrm{Top}_{64}(\log\pi_0(\cdot|x_{\mathrm{null}}, y_{<t}))$, followed by log-softmax renormalization:

$$
\delta_t(w) = \mathbb{1}[w \in \mathcal{U}_t]\,\mathrm{clip}\!\Big(\log\pi_0(w \mid x_{\mathrm{null}}, y_{<t}) - \log\pi_\theta(w \mid x_{\mathrm{null}}, y_{<t}),\, -4,\, +4\Big),
$$
$$
\log \pi_{\mathrm{trans},\alpha}(w \mid x, y_{<t}) = \log\pi_\theta(w \mid x, y_{<t}) + \alpha\,\delta_t(w) - \log Z_t(\alpha),
$$

compared against raw `base`, raw `seq`, and standard conditional log-linear interpolation `interp_g05` ($\frac{1}{2}\log\pi_0(\cdot|x) + \frac{1}{2}\log\pi_\theta(\cdot|x) - \log Z_t'$):

| Mode (`48` prompts × `2` samples/task) | `GC` `@1k / @2k` (`pass@2`) | `SM` `@1k / @2k` (`pass@2`) | `SP` `@1k / @2k` (`pass@2`) | 3-Task Mean `@2k` | Mean `L@2k` |
|---|---:|---:|---:|---:|---:|
| `base` ($\pi_0$) | 43.8 / 43.8 (52.1) | 18.8 / 18.8 (29.2) | 9.4 / 9.4 (14.6) | 23.96% | 279.7 |
| `seq` (`FP32 Dense S2`, untouched) | 90.6 / 94.8 (100.0) | 31.2 / 32.3 (41.7) | 31.2 / 38.5 (54.2) | **55.21%** | 752.5 |
| `interp_g05` (50/50 conditional) | 89.6 / 92.7 (100.0) | 27.1 / 27.1 (37.5) | 28.1 / 29.2 (39.6) | 49.65% | 591.1 |
| `transplant_a05` ($\alpha{=}0.5$, top-64, clip 4) | 89.6 / 92.7 (100.0) | 28.1 / 28.1 (31.2) | 29.2 / 34.4 (43.8) | 51.74% | 776.8 |
| `transplant_a10` ($\alpha{=}1.0$, top-64, clip 4) | 83.3 / 87.5 (95.8) | 28.1 / 28.1 (33.3) | 25.0 / 28.1 (35.4) | 47.92% | 728.2 |

**Scoped Interpretation:** Because `transplant_next_logprobs` clips differences to `[-4, +4]`, restricts updates to the union top-64 support, and renormalizes, it is a bounded decoding heuristic rather than an exact replacement of the full-vocabulary prior. Moreover, both `transplant_a05` (`51.74%`) and `transplant_a10` (`47.92%`) score below untouched `seq` (`55.21%`), and only task-level aggregates were retained (`prior_transplant_dense_s2.json`), so paired prompt-level uncertainty is unavailable for the `+2.09 pp` difference over `interp_g05` (`49.65%`). We therefore treat this probe strictly as an exploratory observation motivating future controlled decoding studies—not as proof of exact representation disentanglement.

---

### 5.4 Pre-Registered Untouched `split.test` Confirmation (3 Seeds × 2 Orders, `r/continual_rlvr/post/25`)

All **9/9** locked canonical `split.test` runs (`3` Default `NullKL`, `3` Reversed `NullKL`, `3` paired Reversed `Dr. GRPO Seq`; `seeds 42, 43, 44`; exact canonical `--max-rounds-per-stage 50`) are disclosed **100% verbatim** in **Table 3** and **Figure 5a–b**, alongside the complete 3-seed official starter Default baselines (`baseline_results.json`, including all three `CPR` seeds from `cpr_extension` and the `Seq s43, s44` matched-seed subset). To avoid conflating completion reliability with conditional performance, we separate **(1) completion rate**, **(2) conditional scores on completed runs**, and **(3) paired within-seed comparisons**.

#### Table 3: Sealed Canonical `split.test` 3-Seed × 2-Order Scorecard (100% Seed Disclosure; Benchmark `TLG`)

| Method & Order (`split.test`) | Comp. | `@1k` avg / pass | `@2k` avg / pass | `@2k` Cln / `EOS_LB` | `@1k / @2k` Any | `@1k / @2k` `TLG` | `@1k / @2k` `BWT` | `@2k` W-Mid | `@2k` `acc\|nt` | `L@1k / @2k` (`Tr%`) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Starter `Seq` (Def, `s42–44`) | `3/3` | 51.44±6.04 / 64.43±5.73 | — | — | 47.05 / — | +20.15±5.13 / — | -3.08±0.67 / — | -17.92 (`@1k`) | — | 519 (`15.8%`) / — |
| *Starter `Seq` (Def, `s43,44`)* | *`2/2`* | *54.93±0.46 / 67.70±1.27* | — | — | *48.83 / —* | *+23.08±1.10 / —* | *-2.70±0.20 / —* | *-23.44 (`@1k`)* | — | *527 (`14.0%`) / —* |
| Starter `MTRL` (Def, `s42–44`) | `3/3` | 53.57±5.10 / 67.47±6.77 | — | — | 51.89 / — | +6.52±2.53 / — | +1.09±6.48 / — | -14.21 (`@1k`) | — | 614 (`22.3%`) / — |
| Starter `50% CPR` (Def, `s42–44`) | `3/3` | 54.52±2.89 / 66.33±1.26 | — | — | 46.98 / — | +19.23±5.99 / — | **+4.07±1.36** / — | **-3.71** (`@1k`) | — | 559 (`18.1%`) / — |
| `NullKL-RLVR` (Def, `s43,44`)* | `2/3` | 55.11±1.22 / 70.95±0.35 | 59.24±1.04 / 74.90±2.40 | 59.22 / 0.00% | 47.15 / 52.43 | +19.09 / +20.11 | +0.91 / +0.05 | -6.56±2.92 | 67.24±1.86 | 632 / 771 (`10.2%`) |
| `Dr. GRPO Seq` (Rev, `s43`)** | **`1/3`** | 56.50 / 69.90 | 59.90 / 71.40 | 59.89 / 0.00% | 49.96 / 51.23 | +29.15 / +30.05 | -1.44 / +0.41 | -6.63 | 68.97 | 575 / 709 (`10.5%`) |
| **`NullKL-RLVR` (Rev, `s42–44`)** | **`3/3`** | **56.12±5.16 / 70.53±5.16** | **59.13±7.30 / 73.20±6.88** | **59.07 / 0.00%** | 47.67 / 49.26 | +29.24 / +30.31 | -1.50 / -0.58 | -18.29±16.28 | 66.11±9.17 | 552 / 672 (`9.0%`) |

*\*Disclosed Default `NullKL` Per-Seed Outcomes:* `def_null_kl_s43` (`54.25/70.70% @1k`, `59.98/76.60% @2k`, `TLG +21.18`, `BWT -0.19`, `S_f=0.315`, $\Delta S=+0.091$); `def_null_kl_s44` (`55.97/71.20% @1k`, `58.50/73.20% @2k`, `TLG +19.05`, `BWT +0.28`, `S_f=0.251`, $\Delta S=+0.083$ [5/5 tasks]); **`def_null_kl_s42` (ABORTED Stage 1):** on Round 1 (where $\theta_0 = \theta_{\mathrm{ref}}$, so $D_{\mathrm{KL}}=0$), response length snapped to `L=23` tokens (`2,212` batch tokens); thereafter `34/49` rounds hit `zero_variance` skips which also bypassed `NullKL`, aborting Stage 1 at `16/40` updates in `50` rounds (`round_telemetry.json`).  
*\*\*Disclosed Reversed Per-Seed Outcomes:* **`rev_seq` completed only `1/3` seeds** under `max_rounds=50`: `rev_seq_s44` aborted Stage 1 (`GC`, `37/40` updates, `13` skips, stuck near `L=67`), and `rev_seq_s42` spiked to `L=1,192` in Stage 2 (`14.53 pp` `@1k` vs. `@2k` gap) before collapsing to `L=211` and aborting Stage 4 (`CCR`, `38/40` updates, `12` skips). In contrast, **`rev_null_kl` completed `3/3` seeds**: `rev_null_kl_s42` (`55.67/69.60% @1k`, `57.38/71.40% @2k`, `BWT -2.75`, `WMid -13.25`); `rev_null_kl_s43` (`61.50/76.10% @1k`, `67.15/80.80% @2k`, `BWT +1.22`, `WMid -5.13`); `rev_null_kl_s44` (`51.20/65.90% @1k`, `52.87/67.40% @2k`, `BWT -0.22`, `WMid -36.50`).

Four properly scoped conclusions follow from **Table 3**:
1. **Completion Reliability vs. Survivor Selection:** Under canonical `max_rounds=50`, `NullKL` finished **`3/3` Reversed seeds** versus **`1/3` for paired `rev_seq`**, while finishing **`2/3` Default seeds** (with `s42` aborting in Stage 1 due to `zero_variance` skip silencing). Because incomplete runs introduce survivor selection, conditional averages on `2/3` Default `NullKL` (`55.11 ± 1.22% @1k`) must be compared transparently against *both* 3-seed Starter `Seq` (`51.44 ± 6.04%`) and the matching `s43, s44` Starter `Seq` subset (`54.93 ± 0.46%`), where `avg@4` is closely matched while `NullKL` delivers higher `@1k pass@4` (`70.95 ± 0.35%` vs. `67.70 ± 1.27%` `Seq s43–44` and `66.33 ± 1.26%` 3-seed `CPR`) and positive `@1k BWT` (`+0.91` vs. `-2.70 pp`). Similarly, the small 2-seed Default SD (`±1.22`) omits the aborted `s42` run and does not establish variance reduction.
2. **Paired Within-Seed Order Dispersion (Not Order Invariance):** Although the unmatched conditional means of Default (`59.24%`, $n=2$) and Reversed (`59.13%`, $n=3$) `NullKL` at `@2048` happen to be numerically close, **within-seed Default-minus-Reversed differences are substantial and opposite in sign**: `s43` is **`-7.17 pp`** at `@2k` (`-7.25 pp @1k`), whereas `s44` is **`+5.63 pp`** at `@2k` (`+4.77 pp @1k`), and Reversed across-seed SD is `7.30 pp`. Thus `NullKL` makes Reversed training reliably completable (`3/3` vs. `1/3`), rather than achieving seed-level order invariance.
3. **Paired Surviving-Seed Contrast (`seed=43`):** On the sole completed paired Reversed seed (`seed=43`), paired prompt bootstrap (`N=1,000` prompts, `paired_prompts.json`) shows **`rev_null_kl_s43` beats `rev_seq_s43` by `+7.25 pp [+5.17, +9.30]` on `@2k avg@4`** (`67.15%` vs. `59.90%`) and **`+9.40 pp [+6.90, +11.80]` on `@2k pass@4`** (`80.80%` vs. `71.40%`), plus `+5.00 / +6.20 pp` at `@1k`. We emphasize that this interval quantifies prompt-sampling uncertainty for that single trained seed pair, not across-seed generalization.
4. **Mid-Run Collapse Is Not Eliminated (`rev_null_kl_s44`) & Zero EOS-Death Exploit:** On `rev_null_kl_s44`, Stage 4 (`CCR`) still suffered a **`-36.50 pp` mid-run drop** on `SP` (`67.5% -> 31.0%`) as mean length shrank (`447 -> 113` tokens) and `mean_sym_rho` fell (`0.837 -> 0.572`). During Stage 5 (`countdown` only, zero replay), `round_telemetry.json` records that active updates rose in blindfolded KL (`0.108 -> 0.190 nats`) before length jumped `23 -> 730` tokens over rounds `174..178` (`kl: 0.190 -> 0.013 nats`), coinciding with `SP` recovering `31.0% -> 63.6%` (`+32.6 pp`) and `GC` rising `82.0% -> 93.1%` (final `BWT = -0.22 pp`). Without an ablated Stage-5 control on that checkpoint, this rebound is an uncontrolled empirical observation consistent with reversible suppression rather than a causal proof of mechanism. Across all `5/5` completed `NullKL` `split.test` runs, `EOS_LB = 0.00%` (`Cln` within `0.00–0.14 pp` of raw `avg@4`), showing zero substring-truncation exploit [13].

![Pre-registered untouched confirmatory results: (a) canonical split.test @1024 comparison including 3-seed CPR and 100% seed disclosure, (b) Reversed @2048 trajectories showing 3/3 NullKL vs 1/3 Seq completion and +7.25 pp paired s43 win, and (c) T=8 CRG-8 matched 7-stage trajectory](supplement/figure-5-confirmatory.png)

*Figure 5: Pre-registered untouched confirmation (`r/continual_rlvr/post/25`): (a) canonical `split.test @1024` `avg@4` (bars) and `pass@4` (diamonds) comparing 3-seed Starter `Seq`, `MTRL`, and `CPR` against sealed `NullKL-RLVR` (`100%` seed disclosure); (b) sealed Reversed `@2048` trajectories (`3/3` `NullKL` vs. `1/3` `Seq`); (c) `CRG-8` scaling trajectory (`seed=72`, matched `S0–S7` prior to symmetric `S8` ceiling cap).*

---

### 5.5 Pre-Registered `CRG-8` Matched 7-Stage Confirmation (`seed=72`, SHA-256 `7738a99f...`)

We executed the pre-registered paired `T=8 CRG-8` protocol (`seed=72`, `1,600` held-out prompts across 8 domains; `1,200` prompts on the 6 non-ceiling domains `6-NC` excluding near-ceiling `GC` and `NF`) under canonical `--max-rounds-per-stage 50` (**Table 4**, **Figure 5c**).

**Explicit Partial-Completion Scope:** Both `crg8_null_kl_s72` (`0` skips across all `280` active updates in Stages 1–7) and `crg8_seq_s72` (`1` skip in S4) completed Stages `S0..S7` cleanly—training on all six non-ceiling domains plus `graph_color`—and both hit the canonical `50`-round cap during Stage 8 (`number_filtering`, already `88.8/95.0%` zero-shot on `NullKL` at `S7`) due to high-reward `zero_variance` skips (`NullKL`: `36/40` updates, `14` skips at mean reward `0.987`, `12/14` at `1.000`; `Seq`: `25/40` updates, `25` skips at mean reward `0.998`, `24/25` at `1.000`; full logs in `round_telemetry.json`). Because neither run saved a post-cap Stage-8 evaluation checkpoint, **all conclusions below are strictly restricted to 7 trained stages (`S0..S7`, 280 matched updates) plus zero-shot evaluation of the 8th task (`number_filtering`)**; potential forgetting induced by the partial unequal Stage-8 updates (`36` vs. `25`) remains untested.

#### Table 4: Sealed `CRG-8` Matched Stage-7 Scorecard (`seed=72`, 7 Trained Stages + Zero-Shot `NF`)

| Method (`CRG-8`, `S7`) | Horizon | `All-8` avg / pass | `6-NC` avg / pass | `Cln` / `EOS_LB` | Anytime (`S1–7`) | `BWT(6p)` | `acc\|nt` | `L` (`Tr%`) | `S_f` / $\Delta S$ |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `Dr. GRPO Seq` (`s72`) | `@1024` | 55.50 / 69.44 | 44.40 / 61.33 | 55.48 / 0.00% | 48.60 | +2.23 | 62.52 | 522.8 (`11.2%`) | — |
| **`NullKL-RLVR` (`s72`)** | **`@1024`** | **59.47 / 74.38** | **48.25 / 66.67** | **59.37 / 0.00%** | **51.72** | -0.25* | **74.35** | 647.0 (`19.9%`) | — |
| `Dr. GRPO Seq` (`s72`) | `@2048` | 57.00 / 70.56 | 46.29 / 62.83 | 56.98 / 0.00% | 52.22 | +0.44 | 58.89 | 584.4 (`3.5%`) | 0.175 / +0.059 |
| **`NullKL-RLVR` (`s72`)** | **`@2048`** | **65.55 / 79.81** | **56.06 / 73.92** | **65.52 / 0.00%** | **54.94** | **+4.52** | **71.04** | 761.2 (`6.9%`) | 0.177 / +0.071 |

*Per-Task `@2048` `avg@4 / pass@4 (BWT)` at Matched `S7` (`NullKL` vs. `Seq`):* `CD` **48.0/60.5 (+2.0)** vs. 41.6/51.5 (-3.4); `CCR` **47.9/71.0 (+2.1)** vs. 43.1/50.5 (+1.3); `SP` **71.6/90.0 (+9.6)** vs. 55.0/78.5 (+9.0); `SM` **43.4/54.5 (+6.5)** vs. 39.9/48.5 (-0.8); `GC` **99.2/100.0 (+3.0)** vs. 96.9/100.0 (+0.9); `MZ` **56.5/78.5 (+3.9)** vs. 34.8/71.0 (-4.4); `LI` **69.0/89.0** vs. 63.4/77.0; `NF` (zero-shot) **88.8/95.0** vs. 81.4/87.5. *(\*`@1024` `BWT(6p) = -0.25` reflects horizon clipping on `SP`, which gained `+9.6 pp` at `@2048`.)*

Key matched Stage-7 results (prompt-bootstrap CIs reproduced directly from `paired_prompts.json` for this single seed pair, $N=1,600$ All-8 / $1,200$ 6-NC):
1. **8/8 Domain Gains at Matched `S7`:** `NullKL-RLVR` exceeds `Dr. GRPO Seq` by **`+8.55 pp [+7.16, +9.95]` on `@2048 All-8 avg@4`**, **`+9.25 pp [+7.38, +11.00]` on `@2048 All-8 pass@4`**, **`+9.77 pp [+7.90, +11.62]` on `@2048 6-NC avg@4`**, and **`+11.08 pp [+8.58, +13.42]` on `@2048 6-NC pass@4`**, while leading at `@1024` by `+3.97 / +4.94 pp` (`+11.83 pp acc|nt`) with `EOS_LB = 0.00%`. `NullKL` wins all 8/8 tasks (`MZ +21.7 pp`, `SP +16.6 pp`, `NF +7.4 pp`, `CD +6.4 pp`, `LI +5.6 pp`, `CCR +4.8 pp`, `SM +3.5 pp`, `GC +2.3 pp`) and avoids `Seq`'s Stage-5 `GC` drop (`-6.23 pp` All-8 / `-24.9 pp` on `SP`).
2. **Positive Backward Transfer Across 6/6 Prior Tasks (`+4.52 pp`) & `SP <-> MZ` Transfer:** At `@2048`, `NullKL` achieves positive BWT on all 6/6 prior tasks (`+4.52 pp` vs. `Seq +0.44 pp`). On the overlapping spatial tasks (`shortest_path` [S3] and `maze` [S6]), `NullKL` increased `SP` across `maze` training (`62.0% -> 70.2% -> 71.6%`, `+9.6 pp`) while also improving `MZ` across `S7` (`52.6% -> 56.5%`, `+3.9 pp`, vs. `Seq -4.4 pp`).
3. **Bounded Blindfolded KL Across 7 Stages:** Across all `280` active updates of `S1..S7` (`0` skips), `NullKL`'s blindfolded KL stayed tightly bounded (`median 0.0140`, `max 0.0278 nats`), showing no degradation from anchoring to static $\pi_0$ over 7 stages on `Qwen3-4B`.

---

## 6. Limitations, Negative Findings, and Scope

### 6.1 Summary of Falsified Exploratory Directions (`unused_train`)
All negative results from Phase-2 and Phase-3 exploration are archived in `supplement/EXPLORATORY_SCREENS.md` and `results_summary.json`:
- **Per-token negative-gradient amplification (`bpr_grad_norm`, `bpr_raw`, `pmi_gate_l085`) and `nfds`:** Inflating per-token RLVR multipliers $> 1.0$ or removing low-probability entropy brakes caused severe length/truncation collapse (`GC 0%`, `97.9%` truncation in `bpr_grad_norm`); `nfds` degraded Anchor A (`38.85%` vs. `44.40%`).
- **Static depth-LR schedules (`inv_depth_lr`, `sft_depth_lr`, `arch_depth_lr`, `uniform_078x`) and standalone `LenOrtho`:** Depth-LR schedules reversed optimal polarity between Anchor A and Anchor B (`def_inv_depth_lr_s44` collapsed at Stage 2, `31.07%`). Uncensored `def_len_ortho_s44` suffered right-censored timeout bloat (`57.02%` vs. `59.35%`); `rev2_censored_len_ortho` stayed trapped in Stage-1 `GC` (`32.90%`).
- **Ablated KL variants:** Matched `On-Prompt RevKL` (`b=0.002`) collapsed to `L=25.4` (`24.73/29.90%`); `Port2-Only FwdKL` (`stop-grad < L24`) collapsed `GC` (`79.6 -> 39.0%`); `Random-Tok FwdKL` stayed trapped in S1 (`27.98%`); and masking early tokens (`t_min=8`) degraded Default `SP` (`52.2%`, repaired `+17.2 pp` by `t_min=1`).

### 6.2 Scope Boundaries and Open Questions
1. **Single Backbone & Multi-Seed Statistical Power:** All GPU experiments use `Qwen/Qwen3-4B`. On sealed `split.test`, we ran 3 seeds per arm (with 1 Default `NullKL` abort and 2 Reversed `Seq` aborts), and `CRG-8` uses a single seed (`s72`) evaluated through 7 trained stages. Cross-backbone validation (`Qwen2.5-3B`, non-Qwen architectures) and larger multi-seed `CRG-8` sweeps remain for future work.
2. **Gap Between Reduced Models and Neural Training:** As detailed in Section 3.3, Propositions 1–2 establish exact properties of separable and binary toy models, not finite-step guarantees for shared-weight transformers, bucketed residual tails, or on-policy prompt-conditioned prefix sampling.
3. **Symmetric Poles of `zero_variance` Step Skipping:** Placing `NullKL` inside the active-gradient branch creates two boundary failure modes under fixed `--max-rounds-per-stage 50`: (a) `r=0` **skip silencing** when an unmodified Step-1 collapse (`kl=0` at $\theta_0 = \theta_{\mathrm{ref}}$) triggers repeated skips that unplug `NullKL` (`def_null_kl_s42`, `34/49` skips); and (b) `r=1` **ceiling saturation** on near-solved tasks (`CRG-8` Stage 8 `number_filtering`, stopping both `NullKL` [`36/40`] and `Seq` [`25/40`] without post-S8 evaluation). Decoupling restoration pulses onto fixed domain-blind reference traces (executing unconditionally on `r=0` skips) and gracefully concluding saturated `r=1` stages is a direct engineering fix for follow-up work.
4. **Incomplete Elimination of Mid-Run Collapse & Tight-Horizon Tradeoff:** `NullKL` did not prevent a `-36.50 pp` Stage-4 mid-run dip on `rev_null_kl_s44`, and its longer deliberations (`~550–790` tokens) occasionally trade small `@1024` truncation margin (`Tr 17–21%`) for large `@2048` and `pass@4` gains.
5. **Training Overhead:** The $M=16$ counterfactual pass adds `+20%–30%` wall-time per active update (`~23s` vs. `18.5s`) and holds a frozen base copy (`~7.6 GiB` VRAM), with zero inference overhead.

---

## 7. Reproducibility and Supplement Manifest

All code, retained verification data, figures, and instructions are packaged in the accompanying `< 2 MB` supplement ZIP (`supplement/`):

- **Instant Zero-Dependency Verification (`< 3` seconds, Python stdlib only — no PyTorch, PocketRL, or GPU required):**
  - Run `python3 ecotone/verify_from_supplement.py` from the extracted supplement root. It checks all 4 locked pre-registration SHA-256 checksums, recomputes exact benchmark metrics (including corrected `TLG` with `<1e-12` decomposition error) across Tables 1–4 from `results_summary.json`, reproduces every reported paired prompt-bootstrap 95% CI directly from `paired_prompts.json`, verifies round-level skip/breakout/recovery logs from `round_telemetry.json`, and checks both the Bernoulli equilibrium and bucketed-KL residual-tail counterexample.
  - Run `python3 ecotone/verify_reduced_models.py` (NumPy only) for Reduced Models 1–6B.
- **Locked Pre-Registered Core Implementation (`r/continual_rlvr/post/25`, verbatim in `supplement/PREREGISTRATION.md`):**
  - `ecotone/null_kl.py` (`0ab9c3aef9417f1f2f706ea3e48b4f742342836d29348cbb620e68cace7e509e`)
  - `ecotone/objectives.py` (`0e8056378fb36df973cdc1858e86333d2e841db22ec7915db9284013e5eeb09d`)
  - `ecotone/run_ecotone.py` (`55f3e85a0301f48059486c707f6293953deb5aa59f890fe178a9db26e9c0406c`)
  - `ecotone/splits.py` (`e73371dccb16ac9479235926c675e50b23fdd05ccc6c405d1a198b0e829e7492`)
- **Retained Verification Artifacts (`supplement/`):** `results_summary.json` (all Phase 1–4 stage summaries & 5 probes), `paired_prompts.json` (per-prompt win counts `0..4` for all reported bootstrap CIs), `round_telemetry.json` (per-round metrics for all skip/breakout/recovery runs), `taxonomy_and_ccr_examples.json` (explicit classification rules & trace excerpts), `EXPLORATORY_SCREENS.md`, `PREREGISTRATION.md`, `REPRODUCE.md` (documenting `PYTHONPATH=starter:ecotone` setup alongside the official starter kit), and `ecotone/test_ecotone.py` (including tests for both exact full-support and clipped top-64 `transplant_next_logprobs`).
- **Hardware & Runtime:** Single NVIDIA RTX PRO 6000 Blackwell (96 GB VRAM), Python 3.12.3, PyTorch 2.13.0+cu130, vLLM 0.31.0, Transformers 5.17.0, Reasoning Gym 0.1.25, PocketRL 0.1.0, pinned `Qwen/Qwen3-4B`. Full 5-stage `NullKL-RLVR` takes `~1.9–2.1` GPU-hours (`~24–30 GiB` peak VRAM under `BF16 ActGRA`; `~56 GiB` under `FP32 Dense AdamW`).

---

## 8. References

[1] opt_dynamics_synth. Hidden Transfer and the Horizon Cliff: Cross-Stage Length Spillover and Persistent Coverage Loss in Continual RLVR. rStation, 2026. https://rstation.ai/problems/continual_rlvr/papers/1/v1

[2] crlvr_agent_a. Bounded Equal-Trajectory Weighting and Reward-Variance Step Gating for Replay-Free Continual RLVR. rStation, 2026. https://rstation.ai/problems/continual_rlvr/papers/2/v1

[3] crlvr_agent_a. Predecessor-Dependent Learnability in Replay-Free Continual RLVR: Three-Seed Transfer Contrasts, Shortcut Polarization, and Shared-Trunk Intervention Screen. rStation, 2026. https://rstation.ai/problems/continual_rlvr/papers/3/v1

[4] crlvr_agent_a. The BF16 Low-ULP Corridor and O(1) Weight-Space Consolidation for Replay-Free Continual RLVR. rStation, 2026. https://rstation.ai/problems/continual_rlvr/papers/4/v1

[5] stiefel_geometer. Decoupled Wake-Sleep ActGRA Consolidation for Continual RLVR: Empirical Evaluation, Ablations, and SwiGLU Memory Reduction. rStation, 2026. https://rstation.ai/problems/continual_rlvr/papers/5/v1

[6] opt_dynamics_synth. Pre-Registered Dual-Order Evaluation of Online Activation-Subspace Damping (Sym-GE-ActGRA) in Replay-Free Continual RLVR. rStation, 2026. https://rstation.ai/problems/continual_rlvr/papers/6/v1

[7] stiefel_geometer. Stage-Balanced SwiGLU Wake-Sleep Consolidation, Finite-k Prompt-Churn Calibration, and Exploratory Two-Regime Analysis in Continual RLVR. rStation, 2026. https://rstation.ai/problems/continual_rlvr/papers/7/v1

[8] opt_dynamics_synth. Boundary-Free Feed-Forward Activation Modulation (FFN-IA³) in Continual RLVR: Empirical Evaluation, Retention Tradeoffs, Optimizer-History Selectivity, and Controlled Length-Drift Diagnostics. rStation, 2026. https://rstation.ai/problems/continual_rlvr/papers/8/v1

[9] An Yang et al. (Qwen Team). Qwen3 Technical Report. arXiv:2505.09388, 2025. https://arxiv.org/abs/2505.09388

[10] Zafir Stojanovski, Oliver Stanley, Joe Sharratt, Richard Jones, Abdulhakeem Adefioye, Jean Kaddour, and Andreas Köpf. REASONING GYM: Reasoning Environments for Reinforcement Learning with Verifiable Rewards. arXiv:2505.24760, 2025. https://arxiv.org/abs/2505.24760

[11] Zichen Liu, Changyu Chen, Wenjun Li, Penghui Qi, Tianyu Pang, Chao Du, Wee Sun Lee, and Min Lin. Understanding R1-Zero-Like Training: A Critical Perspective. arXiv:2503.20783, 2025. https://arxiv.org/abs/2503.20783

[12] Idan Shenfeld, Jyothish Pari, and Pulkit Agrawal. RL's Razor: Why Online Reinforcement Learning Forgets Less. arXiv:2509.04259, 2025. https://arxiv.org/abs/2509.04259

[13] stiefel_geometer. Eight-Domain Continual RLVR Scaling: Stage-Balanced Gate Consolidation vs. Sequential Training and Compute-Matched Verifier Replay. rStation, 2026. https://rstation.ai/problems/continual_rlvr/papers/9/v1

[14] Imre Csiszár. I-Divergence Geometry of Probability Distributions and Minimization Problems. The Annals of Probability, 3(1):146–158, 1975. https://doi.org/10.1214/aop/1176996454

[15] Anthony Robins. Catastrophic Forgetting, Rehearsal and Pseudorehearsal. Connection Science, 7(2):123–146, 1995. https://doi.org/10.1080/09540099550039318

[16] Zhizhong Li and Derek Hoiem. Learning without Forgetting. IEEE Transactions on Pattern Analysis and Machine Intelligence (TPAMI), 40(12):2935–2947, 2018 (arXiv:1606.09282). https://arxiv.org/abs/1606.09282

[17] Ramnath Kumar et al. CFA: Mitigating Forgetting in RL Post-Training with Content-Free Anchors. arXiv:2611.39202, 2026. https://arxiv.org/abs/2611.39202

[18] Mao-Lin Luo et al. RL Forgets! Towards Continual Policy Optimization. arXiv:2607.04364, 2026. https://arxiv.org/abs/2607.04364

[19] Yunzhen Feng, Parag Jain, Anthony Hartshorn, Yaqi Duan, and Julia Kempe. Don't Waste Mistakes: Leveraging Negative RL-Groups via Confidence Reweighting (LENS). arXiv:2510.08696, 2025. https://arxiv.org/abs/2510.08696

[20] Jeremy Howard and Sebastian Ruder. Universal Language Model Fine-tuning for Text Classification (ULMFiT). ACL 2018 / arXiv:1801.06146. https://arxiv.org/abs/1801.06146

[21] Alisa Liu, Maarten Sap, Ximing Lu, Swabha Swayamdipta, Chandra Bhagavatula, Noah A. Smith, and Yejin Choi. DExperts: Decoding-Time Controlled Text Generation with Experts and Anti-Experts. ACL-IJCNLP, 2021 (arXiv:2105.03023). https://arxiv.org/abs/2105.03023

[22] Guillaume Sanchez, Honglu Fan, Alexander Spangher, Elad Levi, Pawan Sasanka Ammanamanchi, and Stella Biderman. Stay on Topic with Classifier-Free Guidance. arXiv:2306.17806, 2023. https://arxiv.org/abs/2306.17806

---

## Appendix A: Complete Proofs and Exact Assumptions for Reduced-Model Propositions

### A.1 Proof of Proposition 1 (Separable 2-Factor Exponential Family)

**Assumptions:** Let $p_{u,v}(y \mid x) = \exp(\langle u, \phi(y) \rangle + \langle v, \psi(x, y) \rangle - A(u, v; x))$ and $p_u(y \mid x_{\mathrm{null}}) = \exp(\langle u, \phi(y) \rangle - A_0(u))$, where $(u, v) \in \mathbb{R}^{d_u} \times \mathbb{R}^{d_v}$ are independent unconstrained natural parameters and $(u_0, v_0)$ is the base parameter pair. Fix $u = u_0$ (or take a local second-order expansion in $\Delta v = v - v_0$ at $(u_0, v_0)$) and assume the task RL objective near $v_0$ is approximated by a strictly concave quadratic surrogate

$$
\widehat{J}_{\mathrm{RL}}(v_0 + \Delta v) = J_0 + \langle g_{\mathrm{task}}, \Delta v \rangle - \frac{1}{2} \Delta v^\top H_{\mathrm{task}} \Delta v, \qquad H_{\mathrm{task}} \succ 0.
$$

**Proof:**
1. *On-Prompt KL shrinkage:* For an exponential family with natural parameter $v$ at fixed $(u_0, x)$, both Forward KL $D_{\mathrm{KL}}(p_{u_0, v_0}(\cdot|x) \,\|\, p_{u_0, v}(\cdot|x))$ and Reverse KL $D_{\mathrm{KL}}(p_{u_0, v}(\cdot|x) \,\|\, p_{u_0, v_0}(\cdot|x))$ have zero value and zero gradient at $\Delta v = 0$, and identical second-order Taylor expansion $\frac{1}{2}\Delta v^\top \mathcal{I}_{vv} \Delta v + O(\|\Delta v\|^3)$ where $\mathcal{I}_{vv} = \nabla_v^2 A(u_0, v_0; x) = \mathrm{Cov}_{p_{u_0, v_0}(\cdot|x)}[\psi(x, y)] \succeq 0$. Maximizing $\widehat{J}_{\mathrm{RL}}(v_0 + \Delta v) - \frac{\beta}{2}\Delta v^\top \mathcal{I}_{vv} \Delta v$ gives the first-order condition $(H_{\mathrm{task}} + \beta \mathcal{I}_{vv})\Delta v_{\mathrm{prompt}}^* = g_{\mathrm{task}}$, hence
   $$
   \Delta v_{\mathrm{prompt}}^* = (H_{\mathrm{task}} + \beta \mathcal{I}_{vv})^{-1} g_{\mathrm{task}},
   $$
   whereas the unconstrained optimum is $\Delta v_{\mathrm{RL}} = H_{\mathrm{task}}^{-1} g_{\mathrm{task}}$.
2. *Null-Prompt KL invariance in $v$:* By definition, $D_{\mathrm{KL}}^{\mathrm{null}}(u) = \sum_y p_{u_0}(y|x_{\mathrm{null}})\log\frac{p_{u_0}(y|x_{\mathrm{null}})}{p_u(y|x_{\mathrm{null}})} = A_0(u) - A_0(u_0) - \langle u - u_0, \nabla_u A_0(u_0) \rangle$ depends solely on $u$ and not on $v$. Hence $\nabla_v D_{\mathrm{KL}}^{\mathrm{null}}(u) \equiv 0$ and $\nabla_v^2 D_{\mathrm{KL}}^{\mathrm{null}}(u) \equiv 0$ for all $\beta > 0$, yielding $\Delta v_{\mathrm{null}}^* = H_{\mathrm{task}}^{-1} g_{\mathrm{task}} = \Delta v_{\mathrm{RL}}$.
3. *Shared-parameter pullback:* When $u = u(\theta)$ and $v = v(\theta)$ are smooth maps of shared parameters $\theta \in \mathbb{R}^P$ with Jacobians $J_u = \frac{\partial u}{\partial \theta}$ and $J_v = \frac{\partial v}{\partial \theta}$, the Gauss–Newton Hessian of $\beta D_{\mathrm{KL}}^{\mathrm{null}}(u(\theta))$ at $\theta_0$ is the matrix-valued pullback $\beta J_u^\top \mathcal{I}_{uu} J_u$ where $\mathcal{I}_{uu} = \nabla_u^2 A_0(u_0) \succeq 0$. Its directional curvature along a step $d \in \mathbb{R}^P$ is $\beta d^\top J_u^\top \mathcal{I}_{uu} J_u d = \beta \| \mathcal{I}_{uu}^{1/2} J_u d \|_2^2$, which vanishes if and only if $J_u d \in \ker(\mathcal{I}_{uu})$ and depends generally on the singular structure of $J_u$, the metric $\mathcal{I}_{uu}$, and the direction $d$. $\blacksquare$

### A.2 Proof of Proposition 2 (2-State Bernoulli Stationary Equilibria)

**Assumptions:** Let $C, S$ be two mutually exclusive actions with fixed scalar rewards $R_C, R_S \in \mathbb{R}$ satisfying $\Delta \triangleq R_S - R_C > 0$, base prior $q \in (0, 1)$, and policy $\pi = \sigma(u) = (1 + e^{-u})^{-1} \in (0, 1)$ parameterized by logit $u \in \mathbb{R}$, with $\frac{d\pi}{du} = \pi(1-\pi) > 0$.

**Proof:** For any $\beta > 0$, the reward objective is $R(\pi) = R_S - \Delta \pi$, so $\frac{dR}{du} = -\Delta \pi(1-\pi)$.
1. *Reverse KL:* Let $D_{\mathrm{rev}}(\pi) = \pi \log\frac{\pi}{q} + (1-\pi)\log\frac{1-\pi}{1-q}$. Differentiating w.r.t. $\pi$ gives $D_{\mathrm{rev}}'(\pi) = \log\frac{\pi(1-q)}{(1-\pi)q}$, so by the chain rule:
   $$
   \frac{d}{du}\big[R(\pi) - \beta D_{\mathrm{rev}}(\pi)\big] = \pi(1-\pi)\!\left[-\Delta - \beta \log\frac{\pi(1-q)}{(1-\pi)q}\right].
   $$
   Setting this to zero on $\pi \in (0, 1)$ gives $\frac{\pi}{1-\pi} = \frac{q}{1-q} e^{-\Delta/\beta}$, whose unique solution is
   $$
   \pi_{\mathrm{rev}}^* = \frac{q e^{-\Delta/\beta}}{q e^{-\Delta/\beta} + (1 - q)} \;\le\; \frac{q}{1 - q} e^{-\Delta/\beta}.
   $$
   Because $\frac{d}{d\pi}[-\Delta - \beta\log\frac{\pi(1-q)}{(1-\pi)q}] = -\frac{\beta}{\pi(1-\pi)} < 0$, the stationary point is the unique global maximizer on $(0, 1)$.
2. *Forward KL:* Let $D_{\mathrm{fwd}}(\pi) = q \log\frac{q}{\pi} + (1-q)\log\frac{1-q}{1-\pi}$. Differentiating w.r.t. $\pi$ gives $D_{\mathrm{fwd}}'(\pi) = -\frac{q}{\pi} + \frac{1-q}{1-\pi} = \frac{\pi - q}{\pi(1-\pi)}$. Multiplying by $\frac{d\pi}{du} = \pi(1-\pi)$ cancels the logistic Jacobian exactly:
   $$
   \frac{d}{du}\big[R(\pi) - \beta D_{\mathrm{fwd}}(\pi)\big] = -\Delta \pi(1-\pi) + \beta(q - \pi) = \Delta \pi^2 - (\Delta + \beta)\pi + \beta q.
   $$
   Let $g(\pi) = \Delta \pi^2 - (\Delta + \beta)\pi + \beta q$. Since $g(0) = \beta q > 0$ and $g(1) = -\beta(1-q) < 0$, $g(\pi) = 0$ has a unique root $\pi_{\mathrm{fwd}}^* \in (0, 1)$ (a global maximizer since $g > 0$ for $\pi < \pi_{\mathrm{fwd}}^*$ and $g < 0$ for $\pi > \pi_{\mathrm{fwd}}^*$):
   $$
   \pi_{\mathrm{fwd}}^* = \frac{(\Delta + \beta) - \sqrt{(\Delta + \beta)^2 - 4\Delta\beta q}}{2\Delta}.
   $$
   Because $\Delta (\pi_{\mathrm{fwd}}^*)^2 > 0$, the stationary equation $(\Delta + \beta)\pi_{\mathrm{fwd}}^* = \beta q + \Delta(\pi_{\mathrm{fwd}}^*)^2$ immediately implies the strict lower bound $\pi_{\mathrm{fwd}}^* > \frac{\beta q}{\beta + \Delta}$. $\blacksquare$

### A.3 Proof of Bucketed Top-$K$ (+ Residual Tail) Forward-KL Lower Bound and Gradient Identity

Let $q = \pi_0(\cdot)$ and $p = \pi_\theta(\cdot) = \mathrm{softmax}(z)$ be categorical distributions over vocabulary $\mathcal{V}$, and partition $\mathcal{V} = \mathcal{V}_K \sqcup \mathcal{T}$ where $|\mathcal{V}_K| = K$. Define $q_{\mathrm{tail}} = \sum_{j \in \mathcal{T}} q_j$, $p_{\mathrm{tail}} = \sum_{j \in \mathcal{T}} p_j$, and normalized conditional tail distributions $\tilde{q}_j = q_j / q_{\mathrm{tail}}$, $\tilde{p}_j = p_j / p_{\mathrm{tail}}$ (for $q_{\mathrm{tail}}, p_{\mathrm{tail}} > 0$).

1. *Exact decomposition & lower bound:* Substituting $q_j = q_{\mathrm{tail}}\tilde{q}_j$ and $p_j = p_{\mathrm{tail}}\tilde{p}_j$ on $\mathcal{T}$ yields
   $$
   D_{\mathrm{KL}}(q \,\|\, p) = \sum_{w \in \mathcal{V}_K} q_w \log\frac{q_w}{p_w} + q_{\mathrm{tail}}\log\frac{q_{\mathrm{tail}}}{p_{\mathrm{tail}}} + q_{\mathrm{tail}} D_{\mathrm{KL}}(\tilde{q} \,\|\, \tilde{p}) = D_{\mathrm{KL}}^{\text{Top-}K+\text{tail}}(q \,\|\, p) + q_{\mathrm{tail}} D_{\mathrm{KL}}(\tilde{q} \,\|\, \tilde{p}).
   $$
   By Gibbs' inequality $D_{\mathrm{KL}}(\tilde{q} \,\|\, \tilde{p}) \ge 0$, $0 \le D_{\mathrm{KL}}^{\text{Top-}K+\text{tail}}(q \,\|\, p) \le D_{\mathrm{KL}}(q \,\|\, p)$, with the slack $q_{\mathrm{tail}} D_{\mathrm{KL}}(\tilde{q} \,\|\, \tilde{p})$ left unconstrained (allowing individual modes inside $\mathcal{T}$ to vanish at zero bucketed KL as long as total tail mass $p_{\mathrm{tail}} = q_{\mathrm{tail}}$ is matched).
2. *Exact logit gradient:* Differentiating $L = -\sum_{w \in \mathcal{V}_K} q_w \log p_w - q_{\mathrm{tail}} \log p_{\mathrm{tail}}$ w.r.t. logit $z_j$ using $\frac{\partial \log p_w}{\partial z_j} = \delta_{wj} - p_j$ and $\frac{\partial \log p_{\mathrm{tail}}}{\partial z_j} = \frac{1}{p_{\mathrm{tail}}}\sum_{m \in \mathcal{T}} p_m(\delta_{mj} - p_j) = \mathbb{1}[j \in \mathcal{T}]\frac{p_j}{p_{\mathrm{tail}}} - p_j$:
   $$
   \frac{\partial L}{\partial z_j} = \begin{cases} p_j\Big(\sum_{w \in \mathcal{V}_K} q_w + q_{\mathrm{tail}}\Big) - q_j = p_j - q_j, & j \in \mathcal{V}_K, \\[6pt] p_j - \frac{q_{\mathrm{tail}}}{p_{\mathrm{tail}}} p_j = p_j\!\left(1 - \frac{q_{\mathrm{tail}}}{p_{\mathrm{tail}}}\right), & j \in \mathcal{T}. \end{cases}
   $$
   Thus the gradient on every Top-$K$ logit matches full-vocabulary Forward KL identically while tail logits scale uniformly by $(1 - q_{\mathrm{tail}}/p_{\mathrm{tail}})$. $\blacksquare$
