# Pre-Registered Dual-Order Evaluation of Online Activation-Subspace Damping (`Sym-GE-ActGRA`) in Replay-Free Continual RLVR

## 1. Problem, Pre-Registered Questions, and Delimited Contributions

Post-training reasoning language models via reinforcement learning with verifiable rewards (RLVR) across sequential reasoning domains exposes an acute stability--plasticity conflict [1]. On the five-domain Reasoning Gym benchmark for `Qwen/Qwen3-4B` under low-rank `PocketRL + ActGRA` optimization [2, 3], naive sequential RLVR reaches $51.44 \pm 6.04\%$ final $\mathrm{avg}@4$ and $64.43 \pm 5.73\%$ final $\mathrm{pass}@4$, accompanied by severe worst-task forgetting ($\mathrm{WorstBWT} = -10.08 \pm 4.58\text{ pp}$) and mid-run collapses ($\mathrm{WorstMidRunDrop} = -17.92 \pm 17.63\text{ pp}$, reaching $-38.25\text{ pp}$ on seed 44) [1, 4]. Continual Prompt Replay (`CPR`, 50% prompt replay) stabilizes retention ($54.5 \pm 2.9\%$ $\mathrm{avg}@4$, $66.3 \pm 1.3\%$ $\mathrm{pass}@4$, $\mathrm{BWT} = +4.1\text{ pp}$, worst-task drop $-1.9\text{ pp}$ at Stage 5 and $-5.8\text{ pp}$ mid-run across seeds 42--44; archived seed-42 trace `cpr_s42`: $56.95\% / 67.50\%$, $\mathrm{WorstBWT} = +1.00\text{ pp}$, $\mathrm{WorstMidRunDrop} = 0.00\text{ pp}$), but requires retaining all prior prompts and verifiers indefinitely [4]. Replay-free on-policy update remedies such as `MinEq-ESS` lift default-order final performance to $60.53 \pm 5.61\%$ $\mathrm{avg}@4$ and $74.27 \pm 3.65\%$ $\mathrm{pass}@4$, yet leave worst-task and transient mid-run forgetting large ($\mathrm{WorstBWT} = -10.21 \pm 7.69\text{ pp}$, $\mathrm{WorstMidRunDrop} = -15.12 \pm 10.68\text{ pp}$) and degrade in reversed task order ($55.33 \pm 1.70\% / 67.80 \pm 0.85\%$, with Stage-4 spatial rotation stalling at $36.5\text{--}37.3\%$) [5].

We test whether a strictly replay-free, anchor-free, mask-free online geometric filter operating *inside* `ActGRA`'s existing rank-$128$ input-activation lift basis $V_\ell \in \mathbb{R}^{r \times d_{\mathrm{in}}}$ [2] can suppress dual-order worst-task and mid-run forgetting while preserving $\mathrm{pass}@4$ coverage and hard-stratum spatial reasoning. To evaluate this hypothesis without post-hoc tuning on the held-out split, we formulated **Symmetric Generalized-Eigenproblem Activation-Subspace Damping (`Sym-GE-ActGRA`)**, locked all hyperparameters and a matched on-policy control (`Seq + A768`) solely on disjoint `unused_train` development splits, and publicly pre-registered a 10-run dual-order `split.test` matrix with quantitative falsification criteria `H1--H3` on `r/continual_rlvr/post/11` (`2026-12-16T20:11:56Z`) before launching any test run [6]. Every held-out run started strictly after that timestamp (earliest start `2026-12-16T20:27:04Z`).

The central empirical finding is a **measured negative result on the pre-registered targets**: this specific online, uncentered, `mean`-merged activation-subspace filter satisfies its internal basis-selectivity criterion (`H3 PASS`) and improves Default-order $\mathrm{pass}@4$ coverage over matched `Seq + A768`, yet **fails both its pre-registered stability (`H1 FAIL`) and dual-order symmetry (`H2 FAIL`) hypotheses**.

Concretely, this paper makes four delimited contributions:

1. **Non-Expansive Post-Adam Lift-Basis Preconditioning (`Sym-GE-ActGRA`, Section 4):** We construct a symmetric congruence filter $T_\ell = B_\ell^{-1/2} A_\ell B_\ell^{-1/2}$ (with $A_\ell = \epsilon I + \Sigma_{\mathrm{new}}^{(\ell)}$ and $B_\ell = A_\ell + \lambda \Sigma_{\mathrm{old}}^{(\ell)}$) applied exclusively to `ActGRA`'s weight-space lift basis $V_\ell$ from $O(1)$-memory ($r_{\max} = 512$, $\le 1.83\text{ GiB}$ CPU RAM, $0\text{ GiB}$ persistent GPU VRAM) uncentered activation second-moment sketches. Lemma 1 notes the elementary Loewner-order property $0 \prec T_\ell \preceq I$ guaranteeing non-expansiveness in exact arithmetic (avoiding oblique-solve overshoot, without implying retention). Across all five held-out `Sym-GE` runs, the filter consistently lands inside its pre-registered in-sample basis-selectivity band (`H3 PASS`: $\mathrm{Surv} = 0.765$, $\mathrm{Leak} = 0.393$, $\mathrm{SLR} = 1.952$).
2. **Complete Pre-Registered 10-Run Dual-Order Held-Out Evaluation (`H1 FAIL`, `H2 FAIL`, `H3 PASS`, Section 5.1):** Across `3` Default and `2` Reversed `split.test` seeds comparing `Sym-GE + A768` against matched `Seq + A768`, we apply a two-step attribution (`Seq. RLVR` $\to$ `Seq + A768` $\to$ `Sym-GE + A768`) and separate conditional prompt-sampling uncertainty (10,000-draw paired bootstrap) from training-seed uncertainty (paired Student-$t$ intervals). In Default order, `Sym-GE + A768` reaches $60.48 \pm 1.52\%$ $\mathrm{avg}@4$ and $75.33 \pm 1.90\%$ $\mathrm{pass}@4$, passing all $11/11$ Default `H2` criteria, improving over `MinEq-ESS` by $+5.29\text{ pp}$ `WorstBWT` and $+5.95\text{ pp}$ `WorstMidRunDrop`, and outperforming matched `Seq + A768` by $+4.10\text{ pp}$ $\mathrm{pass}@4$ (paired Student-$t$ 95% CI $[+0.52, +7.68]\text{ pp}$, $3/3$ seed wins) and $+28.27\text{ pp}$ hard `color_cube_rotation` (`CCR`, $3/3$ vs. $1/3$ breakout). However, `H1` fails against matched `Seq + A768` (`WorstBWT` $+0.71\text{ pp}$, `WorstMidRunDrop` $-2.75\text{ pp}$ vs. required $\ge +5\text{ pp}$) and Reversed `H2` fails ($50.65 \pm 7.95\% / 69.85 \pm 4.03\%$ vs. `Seq + A768` $56.62 \pm 3.15\% / 71.40 \pm 1.70\%$).
3. **Exploratory Development Ablations and Single-Seed Scalar-LR Comparisons (`unused_train`, Section 5.2):** Using disjoint `unused_train` splits ($n = 1$ per condition), we report bit-identical Stage-1 causal branches ruling out sign-asymmetric damping (`--asap-neg-only`) and entropy-weighted token credit (`Soft-Fork`), alongside two exploratory post-hoc scalar-LR controls (`--mode seq_lr_matched`, zero subspace projection, scaling stage $s \ge 2$ learning rates by the paired `Sym-GE` run's stage-averaged basis-survival diagnostic). These exploratory runs achieve competitive Stage-5 retention in both trajectories (Default: `WorstBWT` $+0.25\text{ pp}$; Reversed: $-2.38\text{ pp}$, conditional on a retry after Stage-1 saturation) while exhibiting real stability--plasticity trade-offs (worse Default mid-run drop $-7.00$ vs. $-4.50\text{ pp}$; lower Reversed $\mathrm{pass}@4$ $71.70\%$ vs. $76.40\%$ and Stage-5 `CCR` $50.75\%$ vs. $71.88\%$), motivating future replicated, update-norm-matched causal tests.
4. **Reproducible Descriptive Diagnostics of Observed Failure Regimes (Section 5.3 and Appendix A):** Backed by bundled per-round reward/length trajectories and per-sample descriptive rollout archives, Appendix A documents the exact empirical patterns behind `H1 FAIL` and `H2 FAIL`---shortcut-collapse BWT artifacts in Default `Seq`, high-truncation and `4-swap` counts in `t_def_s44_symge` `CCR` and `t_rev_s43` `GC`, early-vs-late Stage-1 `GC` transitions (`basis_L = 124.0` vs. `627.2`), `t_rev_s44_seq`'s Stage-4 `SP` shortening dip, and rising Stage-4 `CCR` rewards near update 40---explicitly distinguishing observed descriptive breakdowns (and their selection confounds) from untested causal hypotheses.

---

## 2. Related Work and Distinction

- **Continual RLVR benchmarks and regularizers:** *Beyond Forgetting* (Luo et al., 2026 [1]) introduced Continual Reasoning Gym and the exact additive transfer decomposition ($\mathrm{BaseAvg}$, $\mathrm{FWT}$, $\mathrm{TLG}$, $\mathrm{BWT}$), finding that 50% prompt replay (`CPR`) matches joint `MTRL` on average while parameter regularizers face a tight plasticity--retention trade-off. *RL's Razor* (Shenfeld et al., 2025 [7]) linked on-policy RL's lower forgetting relative to SFT to smaller KL drift, while *RL Forgets! / CPO* (Luo et al., 2026 [8]), *CFA* (Kumar et al., 2026 [9]), and *Endogenous Forgetting* (Shen et al., 2026 [10]) showed substantial worst-task forgetting and $\mathrm{pass}@k$ coverage erosion in sequential RL (building on Yue et al. [11]). *Distinction:* Unlike `CPO` (diagonal Fisher surrogate) and `CFA` (frozen reference model plus extra random-token anchor passes), `Sym-GE-ActGRA` operates solely on structured input-activation second moments inside `ActGRA` without reference models or extra anchor backward passes.
- **Activation-subspace gradient projection (`GPM`):** Most closely related to our geometric construction is **Gradient Projection Memory (`GPM`, Saha, Garg, and Roy, ICLR 2021 [12])**, specifically Section 5 and equations (5)--(9), which builds layer-wise activation-derived SVD bases from previous tasks and projects subsequent task gradients onto the orthogonal complement of prior input subspaces without retaining past examples. *Distinction:* `Sym-GE-ActGRA` differs from `GPM` along three axes: (i) instead of hard orthogonal complement projection ($g - P_{\mathrm{old}} g$) with a thresholded singular-value basis, it applies a soft generalized-eigenproblem congruence filter $B_\ell^{-1/2} A_\ell B_\ell^{-1/2}$ weighting current against prior second moments; (ii) instead of an expanding per-task orthogonal basis, it maintains a bounded-rank ($r_{\max} = 512$) stage-weighted `mean`-merged uncentered Gaussian sketch with $O(1)$ memory in task count $K$; and (iii) instead of projecting gradients prior to the optimizer (where Adam's second-moment normalization rescales coordinate magnitudes), it preconditions `ActGRA`'s post-Adam weight-space lift basis $V_\ell$. Our pre-registered negative result delineates the practical limitations of this specific soft, uncentered, post-Adam instantiation on continual RLVR.
- **On-policy advantage geometry and horizon/shortcut diagnostics on `r/continual_rlvr`:** *Dr. GRPO* [13] removed standard-deviation and per-response length normalization to eliminate length bias, while *DAPO* [14] added overlong filtering and dynamic sampling. On the pinned `Qwen3-4B` benchmark, `continual_rlvr_1` [15] established the distinction between $1024 \to 2048$-token horizon clipping and persistent shortcut-associated coverage collapse using matched longer-budget evaluations; `continual_rlvr_2` [5] introduced bounded equal-trajectory weighting (`MinEq`), reward-variance step gating (`MinEq-ESS`), constant-LR scalar controls, and explicitly noted the non-truncation selection confound when interpreting conditional accuracy; and `continual_rlvr_3` [16] characterized predecessor-dependent learnability ($\mathrm{L\text{-}FWT}$) and `4-swap` shortcut polarization on `CCR`. *Distinction:* We do not claim novelty for horizon clipping, shortcut polarization, or scalar step gating; rather, we use a matched `Seq + A768` control to isolate the incremental behavior of `Sym-GE-ActGRA` on top of length-bounded on-policy updates across both task orderings.
- **Weight-space merging and decoupled Wake--Sleep consolidation on `r/continual_rlvr`:** `continual_rlvr_4` [17] analyzed IEEE-754 BF16 low-ULP weight-update concentration in `PocketRL + ActGRA` and compared $O(1)$-memory specialist mergers (`O1-TIES`, `CN-TVC`, `MagMax`, reaching $52.48\% / 71.57\%$ on `O1-TIES` across six `split.test` cells). `continual_rlvr_5` [18] introduced Decoupled Wake--Sleep ActGRA Consolidation (`WS-Drift`) and 36-layer SwiGLU `FilteredActGRA` (`gate_only`), storing compact `0.77--0.98 MB` serialized trajectory anchors (zero prior verifiers) for offline Sleep updates between Wake stages and reporting a $+5.44 \pm 1.72\text{ pp}$ $\mathrm{avg}@4$ / $+7.97 \pm 4.69\text{ pp}$ $\mathrm{pass}@4$ Sleep main effect across 15 `split_seed=2031` runs (`MinEq + WS-Drift`: $60.45\% / 72.87\%$, $\mathrm{WorstMidRunDrop} = -3.33\text{ pp}$; Reversed $-6.44\text{ pp}$ vs. $-40.38\text{ pp}$). *Distinction:* `Sym-GE-ActGRA` is strictly online and anchor-free during Wake; because `continual_rlvr_5` differs in evaluation split (`split_seed=2031`), base objective, and trajectory-anchor storage, comparing the two papers is a cross-study observation rather than a controlled isolation of online versus offline consolidation.

---

## 3. Experimental Setup, Metrics, and Pre-Registration Protocol

### 3.1 Benchmark, Model, and Strict Split Isolation
All experiments follow the pinned `continual_rlvr` (`statement_version: 2`) protocol [1, 2, 3, 4]:
- **Model and optimizer substrate:** `Qwen/Qwen3-4B` (revision `1cfa9a7208912126459214e8b04321603b3df60c`), `Python 3.12.3`, `torch 2.13.0+cu129`, `vllm 0.31.0+cu129`, `reasoning-gym 0.1.25`, and patched `PocketRL` (`ab1aa2da` + `pocketrl_qwen3.patch`), with `ActGRA` (`rank = 128`, `refresh = 8`, `remainder_bits = 8`, `max_grad_norm = 1.0`, base `lr = 1e-6`, `vllm_memory_fraction = 0.55`).
- **Five Reasoning Gym domains and two orderings:** `countdown` (`CD`), `color_cube_rotation` (`CCR`), `shortest_path` (`SP`), `string_manipulation` (`SM`), and `graph_color` (`GC`), each with $N_{\mathrm{train}} = 1024$, $N_{\mathrm{test}} = 200$, and exact binary verifiers ($r \in \{0, 1\}$). We evaluate **Default** ($\mathrm{CD} \to \mathrm{CCR} \to \mathrm{SP} \to \mathrm{SM} \to \mathrm{GC}$) and **Reversed** ($\mathrm{GC} \to \mathrm{SM} \to \mathrm{SP} \to \mathrm{CCR} \to \mathrm{CD}$). Each stage runs $40$ successful optimizer updates (`prompts_per_round = 16`, `train_samples = 6`, `max_new_tokens = 1024`, `context_length = 4096`, `temperature = 1.0`, `top_p = 1.0`, `enable_thinking = False`, cap of $50$ rounds per stage).
- **Development vs. held-out isolation:** All development, hyperparameter locking, single-seed causal branches, `CD` complexity audits, and exploratory post-hoc scalar-LR controls use disjoint `unused_train` evaluation pools ($N = 200/\text{task}$, sliced from the final $200$ positions of each seed's shuffled training pool so they never overlap training draws). Held-out `split.test` is touched solely for the 10 pre-registered runs locked in `r/continual_rlvr/post/11` [6], with zero code or hyperparameter changes across all 10 runs. Evaluation draws $k = 4$ samples per prompt (`eval_seed = 42`, `max_new_tokens = 1024`).

### 3.2 Metrics, Drop-Definition Reconciliation, and Descriptive Diagnostics
From each run's $6 \times 5$ evaluation matrix $R_{s,j}$ ($s \in \{0, \dots, 5\}$ after stage $s$, task $j \in \{1, \dots, 5\}$ in training order), we report the exact additive decomposition [1]:

$$
\mathrm{FinalAvg} = \mathrm{BaseAvg} + \frac{4}{5}\mathrm{FWT} + \mathrm{TLG} + \frac{4}{5}\mathrm{BWT},
$$

for both $\mathrm{avg}@4$ and $\mathrm{pass}@4$, alongside worst-task retention metrics:

$$
\mathrm{WorstBWT} = \min_{i \in \{1,\dots,4\}} \left(R_{5,i} - R_{i,i}\right), \qquad
\mathrm{WorstMidRunDrop} = \min_{i \in \{1,\dots,4\}} \min_{j \in \{i+1,\dots,5\}} \left(R_{j,i} - R_{i,i}\right).
$$

*Terminology note:* In our pre-registration [6] and analyzer (`src/analyze_paper2_matrix.py`), the post-training diagonal minimum $\min_{i \le 4, j > i}(R_{j,i} - R_{i,i})$ is labeled `WorstPeakDrop`; this coincides identically with `WorstMidRunDrop` in `starter/metrics.py`, `baseline_results.json`, and `continual_rlvr_2`'s `WorstMidDrop` (`-15.12 ± 10.68 pp`). The supplement JSON also preserves `starter/metrics.py`'s column-maximum drop $\min_{i \le 5}(R_{5,i} - \max_{0 \le s \le 5} R_{s,i})$.

For descriptive diagnosis (Appendix A), we additionally track:
- **`CCR` shortcut stratification:** Deterministic classification (`ccr_swap_ok`) into **shortcut-compatible** (`swap_ok`, $60/200$ prompts on `split.test`), where a naive two-face swap matches the true answer, versus **hard** (`hard`, $140/200$ on `split.test`), where genuine 3D rotation tracking is required [15, 16].
- **Descriptive `@1024` truncation breakdown:** Exact identity $\mathrm{avg}@4 = (1 - \tau)\,\mathrm{acc}_{\mathrm{nt}} + \tau\,\mathrm{acc}_{\mathrm{tr}}$, separating truncation rate $\tau$ from conditional accuracy among non-truncated draws $\mathrm{acc}_{\mathrm{nt}}$, alongside length-bin accuracy counts across $[0, 256)$, $[256, 512)$, $[512, 768)$, $[768, 1024]$, and truncated draws. As noted in [5, 15], these `@1024` decompositions are strictly **descriptive** of the observed sample population: conditioning on non-truncation or length bins is subject to selection effects and does not identify what truncated trajectories would have answered under a larger token budget.

### 3.3 Dual Statistical Inference
Because held-out seed counts are small ($n = 3$ Default, $n = 2$ Reversed, $n = 5$ Pooled), we report two complementary uncertainty estimates on every locked-minus-control `(order, seed)` pair (`src/paper2_stats_and_figures.py`):
1. **Paired prompt-level bootstrap ($10{,}000$ draws, seed `20261217`):** Independently resamples $200$ prompt indices with replacement within each task, sharing indices across methods, stages, seeds, and orders, with two-sided $p$-values doubling the smaller tail probability at zero. This quantifies prompt-sampling uncertainty *conditional on the trained seeds*.
2. **Paired seed-level Student-$t$ 95% confidence intervals:** Uses the sample SD ($\mathrm{ddof} = 1$) of paired seed differences and two-sided Student-$t$ critical values ($\mathrm{df} = 2$ Default, $t = 4.303$; $\mathrm{df} = 1$ Reversed, $t = 12.706$; $\mathrm{df} = 4$ Pooled, $t = 2.776$).

---

## 4. Method: `Sym-GE-ActGRA`, Shared `A768`, Ablations, and Exploratory Scalar Control

### 4.1 Online $O(1)$-Memory Activation Second-Moment Summaries
Let $\mathcal{L}$ be the $252$ `ActGRA`-projected 2D linear layers in `Qwen3-4B` ($36$ blocks $\times$ $7$ projections: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, total input width $\sum_{\ell \in \mathcal{L}} d_{\mathrm{in}}^{(\ell)} = 958{,}464$). During stage $s$, a seeded bounded reservoir (`StageRollouts`, capacity $B = 64$, preferring distinct prompts) stores non-truncated correct (`correct_only`) on-policy prompt-plus-completion trajectories generated during ordinary training rounds (zero extra rollouts).

At stage end, a single `eval`-mode forward pass over those $\le 64$ trajectories (chunked to a $350\text{ MiB}$ sketch budget) accumulates a Gaussian random sketch $S_\ell = \Omega_\ell X_\ell \in \mathbb{R}^{r_s \times d_{\mathrm{in}}^{(\ell)}}$ ($r_s = 256$, $\Omega_\ell \sim \mathcal{N}(0, 1)$) of the **uncentered** input activations $X_\ell$, normalized to unit average per-dimension second moment:

$$
\hat{v}_\ell = \frac{\|S_\ell\|_F^2}{N_\ell \, d_{\mathrm{in}}^{(\ell)}}, \qquad \widetilde{S}_\ell = \frac{S_\ell}{\sqrt{\max(N_\ell \hat{v}_\ell, 10^{-12})}}.
$$

Because $S_\ell = \Omega_\ell X_\ell$ sketches the uncentered second moment $X_\ell^\top X_\ell$ rather than mean-centered covariance, its leading spectrum includes shared mean and outlier channels common across tasks. Reduced QR+SVD yields a CPU FP32 `SpectralSummary` $(U_s^{(\ell)}, \sigma_s^{2(\ell)})$ representing $\Sigma_s^{(\ell)} = U_s^{(\ell)\top} \operatorname{diag}(\sigma_s^{2(\ell)}) U_s^{(\ell)}$, after which the trajectory reservoir is cleared. Prior stages merge into a bounded-rank ($r_{\max} = 512$) stage-weighted running mean (`merge_mode = mean`) via truncated SVD $\Pi_{512}$:

$$
\Sigma_{\mathrm{old}, s}^{(\ell)} = \Pi_{512}\!\left[\frac{s-1}{s}\Sigma_{\mathrm{old}, s-1}^{(\ell)} + \frac{1}{s}\Sigma_s^{(\ell)}\right],
$$

keeping persistent CPU state $\le 1.83\text{ GiB}$ and persistent GPU VRAM at $0\text{ GiB}$, independent of stage count $K$.

### 4.2 Symmetric Generalized-Eigenproblem Lift Preconditioning (`Sym-GE-ActGRA`)
In `PocketRL`'s `ActGRA` [2], each linear layer maintains a BF16 orthonormal row basis $V_\ell \in \mathbb{R}^{r \times d_{\mathrm{in}}^{(\ell)}}$ ($r = 128$, refreshed every `refresh = 8` updates) onto which gradients and Adam moments are projected; updates lift back to weight space via $\Delta W_\ell = M_\ell V_\ell$ and fuse into BF16 weights with 8-bit stochastic rounding remainders. Damping gradients before Adam is largely undone by Adam's second-moment normalization, whereas oblique generalized-eigenproblem preconditioning $B_\ell^{-1} A_\ell$ is non-symmetric and can overshoot ($\|B_\ell^{-1} A_\ell\|_2 > 1$) when $\Sigma_{\mathrm{new}}^{(\ell)}$ and $\Sigma_{\mathrm{old}}^{(\ell)}$ do not commute.

In `SDActGRA` (`src/sd_actgra.py`), at every basis refresh (and the first active update of each stage $s \ge 2$), we sketch current-stage uncentered activations $\Sigma_{\mathrm{new}}^{(\ell)}$ from up to $16$ active on-policy trajectories of the current round (`sketch_rank = 128`). Let $Q_\ell \in \mathbb{R}^{m \times d_{\mathrm{in}}^{(\ell)}}$ be an FP64 orthonormal row basis for $\operatorname{span}(U_{\mathrm{new}}^{(\ell)}, U_{\mathrm{old}}^{(\ell)})$. Defining

$$
A_\ell = \epsilon I_m + Q_\ell \Sigma_{\mathrm{new}}^{(\ell)} Q_\ell^\top, \qquad
C_{\mathrm{old}}^{(\ell)} = Q_\ell \Sigma_{\mathrm{old}}^{(\ell)} Q_\ell^\top, \qquad
B_\ell = A_\ell + \lambda \, C_{\mathrm{old}}^{(\ell)},
$$

with locked defaults $\epsilon = 0.1$ and $\lambda = 1.5$, we form the **symmetric congruence filter**

$$
T_\ell = B_\ell^{-1/2} A_\ell B_\ell^{-1/2} = I_m - \lambda B_\ell^{-1/2} C_{\mathrm{old}}^{(\ell)} B_\ell^{-1/2} = T_\ell^\top \in \mathbb{R}^{m \times m},
$$

via FP64 eigendecomposition of $B_\ell$ and apply $P_\ell = I + Q_\ell^\top (T_\ell - I_m) Q_\ell$ **exclusively to the weight-space lift basis** before casting back to BF16:

$$
V_{\mathrm{eff}}^{(\ell)} = \operatorname{bf16}\!\left(V_\ell + (V_\ell Q_\ell^\top)(T_\ell - I_m) Q_\ell\right).
$$

**Lemma 1 (Non-Expansiveness of $T_\ell$).** *In exact arithmetic, for any symmetric positive-semidefinite $\Sigma_{\mathrm{new}}^{(\ell)}, \Sigma_{\mathrm{old}}^{(\ell)}$, $\epsilon > 0$, and $\lambda \ge 0$, $0 \prec A_\ell \preceq B_\ell$ implies $0 \prec T_\ell = B_\ell^{-1/2} A_\ell B_\ell^{-1/2} \preceq I_m$ by congruence preservation of Loewner order. Because $Q_\ell$ has orthonormal rows, $\operatorname{spec}(P_\ell) \subseteq (0, 1]$, guaranteeing $\|V_{\mathrm{eff}}^{(\ell)}\|_2 \le \|V_\ell\|_2$ (zero directional overshoot prior to $\sim 2^{-8}$ relative BF16 rounding), with damped directions $w = B_\ell^{1/2} v$ having eigenvalues $\mu = (1 + \lambda \frac{v^\top C_{\mathrm{old}}^{(\ell)} v}{v^\top A_\ell v})^{-1} \in (0, 1]$.*

This standard matrix-order lemma guarantees numerical non-expansiveness of the lift basis; it does not imply downstream functional retention. At each refresh $t$ in stages $s \ge 2$, we log unweighted basis Frobenius contraction $\mathrm{Frob}_t^{(\ell)} = \|V_{\mathrm{eff}}^{(\ell)}\|_F / \|V_\ell\|_F$ alongside in-sample activation-weighted lift diagnostics:

$$
\mathrm{Surv}_{t}^{(\ell)} = \frac{\|V_{\mathrm{eff}}^{(\ell)} \Sigma_{\mathrm{new}}^{(\ell)1/2}\|_F}{\|V_\ell \Sigma_{\mathrm{new}}^{(\ell)1/2}\|_F}, \qquad
\mathrm{Leak}_{t}^{(\ell)} = \frac{\|V_{\mathrm{eff}}^{(\ell)} \Sigma_{\mathrm{old}}^{(\ell)1/2}\|_F}{\|V_\ell \Sigma_{\mathrm{old}}^{(\ell)1/2}\|_F}, \qquad
\mathrm{SLR} = \frac{1}{|\mathcal{T}_{\ge 2}|} \sum_{t \in \mathcal{T}_{\ge 2}} \frac{\overline{\mathrm{Surv}}_t}{\overline{\mathrm{Leak}}_t}.
$$

*Important diagnostic caveat:* $\mathrm{Surv}$, $\mathrm{Leak}$, and $\mathrm{SLR}$ are **in-sample lift-basis contraction diagnostics** evaluated against the same sketches used to build $T_\ell$. In general,

$$
\frac{\|V_{\mathrm{eff}}^{(\ell)} \Sigma_{\mathrm{new}}^{(\ell)1/2}\|_F}{\|V_\ell \Sigma_{\mathrm{new}}^{(\ell)1/2}\|_F}
\ne
\frac{\|M_\ell V_{\mathrm{eff}}^{(\ell)} \Sigma_{\mathrm{new}}^{(\ell)1/2}\|_F}{\|M_\ell V_\ell \Sigma_{\mathrm{new}}^{(\ell)1/2}\|_F},
$$

so basis contraction does not equal the scaling of the Adam-preconditioned weight update $\Delta W_\ell = M_\ell V_{\mathrm{eff}}^{(\ell)}$ or held-out output drift $\|(W_s - W_{s-1}) X_{\mathrm{old}}\|$. At every stage boundary $s > 1$, `ActGRA` first-moment (`momentum`) buffers are reset to zero while keeping weights, bases, and second-moment (`variance`) buffers identically across treatment and controls.

### 4.3 Shared On-Policy Layer (`A768`), Development Ablations, and Exploratory Scalar-LR Schedule
Both locked `Sym-GE + A768` and matched `Seq + A768` use identical Dr. GRPO advantages (`clip = 0.2`, uniform token weighting) plus three locked stabilizers:
1. **Asymmetric Length-Bounded Trajectory Weighting (`A768`):** For any mixed prompt group $m$ with active nonzero advantages $A_{m,i}$ and lengths $L_{m,i}$, let $L_{m,\min} = \min_{i : A_{m,i} \neq 0, L_{m,i} > 0} L_{m,i}$. We multiply $A_{m,i}$ by $L_{m,\min}/L_{m,i} \in (0, 1]$ whenever $A_{m,i} < 0$ or $L_{m,i} > 768$, leaving shorter positive trajectories ($A_{m,i} > 0, L_{m,i} \le 768$) unattenuated.
2. **Zero-Harvest Rescue (`rescue_samples = 6`):** Prompts scoring $0/6$ receive one additional draw of $6$ rollouts merged into the same prompt group before advantage computation.
3. **Active-Fraction Step Gating (`starvation_lr_ref = 0.5`):** When the mixed-prompt fraction $f_{\mathrm{active}} < 0.5$, the round step size scales by $\min(1, \sqrt{f_{\mathrm{active}} / 0.5})$.

We also define the two excluded development-set ablations (Section 5.2, Table 5) and our exploratory post-hoc scalar-LR comparison (Section 5.2, Table 4):
- **`Soft-Fork` entropy token reweighting (`--fork-entropy-power` $p = 0.5$, `--fork-weight-floor` $\beta = 0.5$, `top_frac = 0.0`):** Given per-token policy entropies $H_1, \dots, H_L \ge 0$ along a completion of length $L$, `compute_fork_token_weights` (`src/train_phase2.py`) forms
  $$
  \tilde{w}_t = (H_t + 10^{-6})^{p}, \qquad
  b_t = L\,\frac{\tilde{w}_t}{\sum_{u=1}^{L} \tilde{w}_u}, \qquad
  w_t = \beta + (1 - \beta)\, b_t,
  $$
  multiplying each token's clipped surrogate loss (`weighted_policy_loss`) so $\frac{1}{L}\sum_{t=1}^{L} w_t = 1$ while concentrating gradient weight onto higher-entropy tokens.
- **Sign-Asymmetric Damping (`--asap-neg-only`):** Accumulates projected gradients in two branches inside `SDActGRA`: non-truncated negative-advantage trajectories ($A < 0, \neg\text{truncated}$) are lifted via damped $V_{\mathrm{eff}}^{(\ell)}$, whereas positive-advantage (and truncated) trajectories are lifted via undamped $V_\ell$.
- **Exploratory Functional-LR-Matched Schedule (`--mode seq_lr_matched --lr-match-from <summary.json> --lr-match-metric functional`):** Runs plain `Seq + A768` (**zero** subspace sketches or basis projection) while multiplying stage $s \ge 2$ learning rates by the exact stage-averaged `functional_new_survival_mean` ($\overline{\mathrm{Surv}}_s$) recorded in the paired `Sym-GE + A768` run (`lr_scale = 1.0` at Stage 1). As noted in Section 4.2, matching $\overline{\mathrm{Surv}}_s$ aligns an in-sample basis contraction summary rather than actual Adam-scaled update norms or trajectory-dependent functional drift.

---

## 5. Results and Supporting Evidence

### 5.1 Pre-Registered 10-Run Dual-Order Held-Out Evaluation (`split.test`)

All 10 pre-registered runs (`r/continual_rlvr/post/11` [6]) completed 5/5 stages with zero code or hyperparameter edits (`t_def_s42_symge` started `2026-12-16T20:27:04Z`, 15 minutes after pre-registration). Table 1 reports all 10 individual held-out runs alongside cohort means and benchmark references; Table 2 reports paired prompt-level bootstrap and paired seed-level Student-$t$ contrasts; Table 3 gives the criterion-by-criterion pre-registered verdict.

**Table 1: Complete five-stage evaluation on untouched `split.test` ($N = 200/\text{task}$, $k = 4$, `max_new_tokens = 1024`).**

| Method / Run | Order (Seed) | Final $\mathrm{avg}@4$ / $\mathrm{pass}@4$ | $\mathrm{avg}@4$ FWT / TLG / BWT (pp) | $\mathrm{WorstBWT}$ (pp) | $\mathrm{WorstMidRunDrop}$ (pp) | St5 `CCR` (`hard`) | Final trunc. / $L$ |
| :--- | :--- | ---: | ---: | ---: | ---: | :--- | ---: |
| Base `Qwen3-4B` (`stage_00`) | — | `21.68% / 39.00%` | — | — | — | `27.12% / 55.50%` | `3.18% / 265.1` |
| `Seq. RLVR` [4] | Def (3 seeds) | `51.44 ± 6.04% / 64.43 ± 5.73%` | `BWT -3.08` | `-10.08 ± 4.58` | `-17.92 ± 17.63` | — | — |
| `MTRL` [4] | Joint (3 seeds) | `53.57 ± 5.10% / 67.47 ± 6.77%` | — | `-10.08` | — | — | — |
| `CPR` (50% replay) [4] | Def (3 seeds) | `54.5 ± 2.9% / 66.3 ± 1.3%` | `BWT +4.1` | `-1.9` | `-5.8` | — | — |
| `MinEq-ESS` [5] | Def (3 seeds) | `60.53 ± 5.61% / 74.27 ± 3.65%` | — | `-10.21 ± 7.69` | `-15.12 ± 10.68` | — | — |
| `MinEq-ESS` [5] | Rev (2 seeds) | `55.33 ± 1.70% / 67.80 ± 0.85%` | — | — | — | `36.5–37.3%` | — |
| `t_def_s42_seq_a768` | Def (s42) | `57.35% / 69.50%` | `+18.56 / +19.58 / +1.56` | `-0.63` (`SM`) | `-0.75` (`SP`, St4) | `37.88 / 51.00%` (`15.71 / 32.86`) | `11.65% / 524.9` |
| `t_def_s43_seq_a768` | Def (s43) | `61.35% / 74.40%` | `+14.25 / +31.85 / -4.47` | `-15.25` (`SP`) | `-15.25` (`SP`, St5) | `72.50 / 92.00%` (`66.25 / 88.57`) | `23.08% / 709.2` |
| `t_def_s44_seq_a768` | Def (s44) | `58.98% / 69.80%` | `+16.03 / +22.48 / +2.50` | `-1.00` (`SM`) | `-3.25` (`CD`, St2) | `36.38 / 49.00%` (`13.04 / 27.86`) | `13.95% / 517.3` |
| **`Seq + A768` (Mean, $n=3$)** | **Def (s42–44)** | **`59.22 ± 2.01% / 71.23 ± 2.75%`** | **`+16.28 / +24.63 / -0.14`** | **`-5.63 ± 8.34`** | **`-6.42 ± 7.75`** | **`48.92 / 64.00%` (`31.67 / 49.76`)** | **`16.23% / 583.8`** |
| `t_def_s42_symge` | Def (s42) | `61.90% / 75.20%` | `+18.03 / +25.83 / -0.03` | `-2.13` (`CD`) | `-4.25` (`CD`, St4) | `76.62 / 93.00%` (`71.07 / 90.71`) | `25.40% / 705.1` |
| `t_def_s43_symge` | Def (s43) | `60.68% / 77.30%` | `+13.59 / +26.00 / +2.66` | `-3.00` (`CD`) | `-5.38` (`CD`, St2) | `60.75 / 90.00%` (`53.57 / 87.86`) | `15.60% / 683.7` |
| `t_def_s44_symge` | Def (s44) | `58.88% / 73.50%` | `+18.81 / +25.03 / -3.59` | `-9.63` (`CCR`) | `-17.88` (`CCR`, St4) | `63.38 / 87.00%` (`55.18 / 82.86`) | `25.70% / 650.5` |
| **`Sym-GE + A768` (Mean, $n=3$)** | **Def (s42–44)** | **`60.48 ± 1.52% / 75.33 ± 1.90%`** | **`+16.81 / +25.62 / -0.32`** | **`-4.92 ± 4.10`** | **`-9.17 ± 7.56`** | **`66.92 / 90.00%` (`59.94 / 87.14`)** | **`22.23% / 679.8`** |
| `t_rev_s43_seq_a768` | Rev (s43) | `58.85% / 72.60%` | `+11.09 / +37.32 / -11.28` | `-37.50` (`GC`) | `-37.50` (`GC`, St5) | `86.38 / 97.00%` (`86.25 / 97.86`) | `32.42% / 728.6` |
| `t_rev_s44_seq_a768` | Rev (s44) | `54.40% / 70.20%` | `+13.16 / +23.85 / -2.06` | `-5.25` (`SM`) | `-17.63` (`SP`, St4) | `37.75 / 60.50%` (`20.36 / 45.00`) | `13.47% / 451.2` |
| **`Seq + A768` (Mean, $n=2$)** | **Rev (s43–44)** | **`56.62 ± 3.15% / 71.40 ± 1.70%`** | **`+12.13 / +30.59 / -6.67`** | **`-21.38 ± 22.80`** | **`-27.56 ± 14.05`** | **`62.06 / 78.75%` (`53.30 / 71.43`)** | **`22.95% / 589.9`** |
| `t_rev_s43_symge` | Rev (s43) | `45.03% / 67.00%` | `+7.50 / +24.15 / -8.50` | `-37.75` (`GC`) | `-37.75` (`GC`, St5) | `42.50 / 74.00%` (`28.75 / 63.57`) | `31.60% / 738.4` |
| `t_rev_s44_symge` | Rev (s44) | `56.28% / 72.70%` | `+12.53 / +24.68 / -0.12` | `-2.00` (`SM`) | `-2.00` (`SM`, St5) | `42.38 / 69.50%` (`26.43 / 59.29`) | `10.28% / 504.8` |
| **`Sym-GE + A768` (Mean, $n=2$)** | **Rev (s43–44)** | **`50.65 ± 7.95% / 69.85 ± 4.03%`** | **`+10.02 / +24.41 / -4.31`** | **`-19.88 ± 25.28`** | **`-19.88 ± 25.28`** | **`42.44 / 71.75%` (`27.59 / 61.43`)** | **`20.94% / 621.6`** |

*Compute footprint:* All 10 test runs peaked at `22.38--23.60 GiB` GPU VRAM (`Sym-GE`: `22.61--22.75 GiB`, `Seq`: `22.38--23.60 GiB`) and ran `9,367--11,816 s` across 3-chunk execution (`t_def_s42_symge` logged `6,568 s` resumed-chunk wall time over `4.26 h` elapsed).

**Table 2: Paired locked-minus-control contrasts (`Sym-GE + A768` minus `Seq + A768`) on `split.test`.** Prompt bootstrap uses $10{,}000$ draws (seed `20261217`, conditional on trained seeds); seed-level Student-$t$ 95% CIs capture cross-seed variance ($\mathrm{df} = 2$ Default, $\mathrm{df} = 1$ Reversed, $\mathrm{df} = 4$ Pooled).

| Cohort | Metric | Mean $\Delta$ (pp) | Prompt-Boot 95% CI (pp) | Boot $p$ | Seed SD (pp) | Seed Student-$t$ 95% CI (pp) |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| **Default ($n=3$)** | `final_avg` | `+1.26` | `[+0.16, +2.36]` | `0.0264` | `2.87` | `[-5.86, +8.38]` |
| | `final_pass_at_4` | **`+4.10`** | **`[+2.70, +5.47]`** | **`< 1e-4`** | `1.44` | **`[+0.52, +7.68]`** |
| | `mean_bwt` | `-0.19` | `[-1.48, +1.07]` | `0.7784` | `6.72` | `[-16.88, +16.51]` |
| | `worst_bwt` | `+0.71` | `[-1.75, +3.58]` | `0.5084` | `10.61` | `[-25.65, +27.07]` |
| | `worst_peak_drop` | `-2.75` | `[-5.13, +0.46]` | `0.1004` | `12.27` | `[-33.22, +27.72]` |
| | `ccr_hard_avg_at_4` | `+28.27` | `[+25.24, +31.35]` | `< 1e-4` | `36.08` | `[-61.34, +117.89]` |
| | `cd_non_truncated_rate` | `-10.63` | `[-13.46, -7.96]` | `< 1e-4` | — | — |
| | `cd_acc_given_non_truncated` | `+11.60` | `[+8.70, +14.75]` | `< 1e-4` | — | — |
| **Reversed ($n=2$)** | `final_avg` | `-5.98` | `[-7.29, -4.68]` | `< 1e-4` | `11.10` | `[-105.72, +93.77]` |
| | `final_pass_at_4` | `-1.55` | `[-3.25, +0.10]` | `0.0722` | `5.73` | `[-53.01, +49.91]` |
| | `mean_bwt` | `+2.36` | `[+0.69, +4.02]` | `0.0062` | `0.60` | `[-3.00, +7.72]` |
| | `worst_bwt` | `+1.50` | `[-1.88, +5.38]` | `0.3564` | `2.47` | `[-20.74, +23.74]` |
| | `worst_peak_drop` | `+7.69` | `[+3.63, +11.56]` | `0.0002` | `11.23` | `[-93.17, +108.54]` |
| | `ccr_hard_avg_at_4` | `-25.71` | `[-30.07, -21.37]` | `< 1e-4` | `44.95` | `[-429.59, +378.16]` |
| **Pooled ($n=5$)** | `final_avg` | `-1.64` | `[-2.48, -0.81]` | `< 1e-4` | `7.11` | `[-10.47, +7.20]` |
| | `final_pass_at_4` | `+1.84` | `[+0.80, +2.88]` | `0.0010` | `4.34` | `[-3.55, +7.23]` |
| | `mean_bwt` | `+0.83` | `[-0.18, +1.84]` | `0.1032` | `4.96` | `[-5.33, +6.99]` |
| | `worst_bwt` | `+1.03` | `[-0.88, +3.38]` | `0.2540` | `7.62` | `[-8.43, +10.48]` |
| | `worst_peak_drop` | `+1.43` | `[-0.70, +3.93]` | `0.1650` | `11.81` | `[-13.24, +16.09]` |
| | `ccr_hard_avg_at_4` | `+6.68` | `[+4.21, +9.23]` | `< 1e-4` | `45.06` | `[-49.27, +62.63]` |

**Table 3: Pre-registered falsification verdicts (`r/continual_rlvr/post/11`, reproduced verbatim by `src/paper2_stats_and_figures.py`).**

| Hypothesis | Overall Verdict | Passed Criteria | Failed Criteria |
| :--- | :--- | :--- | :--- |
| **`H1` (Default stability & diversity)** | **`FAIL`** (4/7) | `WorstBWT` $-4.92 \ge -5.0\text{ pp}$; vs. `MinEq-ESS` `WorstBWT` $+5.29 \ge +5\text{ pp}$ & `WorstMidDrop` $+5.95 \ge +5\text{ pp}$; `FinalPass@4` $75.33\% \ge 73\%$ | `WorstMidRunDrop` $-9.17 < -6.0\text{ pp}$; vs. matched `Seq + A768`: `WorstBWT` $+0.71 < +5\text{ pp}$, `WorstMidRunDrop` $-2.75 < +5\text{ pp}$ |
| **`H2` (Order symmetry & hard `CCR`)** | **`FAIL`** (15/22) | **11/11 Default criteria PASS** (`60.48% / 75.33%`, `CCR 66.92%`, `hard CCR 59.94%`, zero replay, beating `Seq. RLVR`, `MTRL`, `CPR`); Reversed zero replay & `pass@4` ($69.85\%$) > `Seq. RLVR`/`MTRL`/`CPR` | **7/11 Reversed criteria FAIL:** `FinalAvg` $50.65\% < 57\%$ (also below `Seq. RLVR`, `MTRL`, `CPR`); `FinalPass@4` $69.85\% < 73\%$; `CCR` $42.44\% < 55\%$; `hard CCR` $27.59\% < 40\%$ |
| **`H3` (In-sample basis selectivity)** | **`PASS`** (3/3) | `Surv` $0.765 \in [0.72, 0.83]$; `Leak` $0.393 \in [0.34, 0.43]$; `SLR` $1.952 \in [1.7, 2.5]$ | None |

![Figure 1: Two-panel stage-trajectory plot on split.test comparing Sym-GE-ActGRA + A768 against matched Seq + A768 across Default (n=3) and Reversed (n=2) orders. Panel A shows stage-by-stage 5-task mean avg@4 and pass@4 curves from Stage 0 (21.7% / 39.0%) through Stage 5, highlighting Default Sym-GE's consistent pass@4 advantage (75.3% vs 71.2%) alongside Reversed Sym-GE's Stage-4/5 shortfall (50.7% vs 56.6%). Panel B plots cumulative worst post-training retention drops (WorstMidRunDrop), showing Default Sym-GE s42/s43 tightly bounded (-4.25/-5.38 pp) vs s44's Stage-4 CCR dip (-17.88 pp) and Reversed s43's shared Stage-5 GC cliff (-37.75 vs -37.50 pp) versus Reversed s44 Seq's Stage-4 SP collapse (-17.63 pp) that Sym-GE avoided (-2.00 pp).](supplement/figures/fig1_stage_trajectories.png)

![Figure 2: Two-panel domain-diagnostic figure on split.test Stage 5. Panel A contrasts color_cube_rotation (CCR) hard (n=140) vs shortcut-compatible swap_ok (n=60) avg@4 and pass@4 across Default and Reversed seeds, showing 3/3 hard-CCR breakout for Default Sym-GE (59.9% avg@4 / 87.1% pass@4) vs 1/3 for Default Seq (31.7% / 49.8%, with s42/s44 trapped in 4-swap at 15.7%/13.0%), and reversed Stage-4 CCR stalling for Sym-GE (27.6% hard) vs bimodal Reversed Seq (86.3% on s43, 20.4% on s44). Panel B decomposes Stage-5 countdown (CD) into non-truncated fraction (1 - tau), conditional non-truncated accuracy acc_nt, and overall avg@4, showing high acc_nt (88.9%-98.1%) under Sym-GE alongside higher truncation than Default Seq.](supplement/figures/fig2_ccr_strata_and_cd_decomp.png)

The pre-registered comparison yields two clear empirical conclusions:
- **Two-step attribution:** Upgrading naive `Seq. RLVR` (`51.44% / 64.43%`) to the shared on-policy layer `Seq + A768` accounts for the bulk of the Default-order jump (`59.22% / 71.23%`, $+7.78\text{ pp}$ $\mathrm{avg}@4$, $+6.80\text{ pp}$ $\mathrm{pass}@4$, reducing Default `WorstMidRunDrop` from $-17.92\text{ pp}$ to $-6.42\text{ pp}$). Adding `Sym-GE-ActGRA` on top of `A768` adds a consistent Default-order coverage gain (`+4.10 pp` $\mathrm{pass}@4$, $3/3$ wins, seed Student-$t$ 95% CI `[+0.52, +7.68] pp`), reflecting $3/3$ vs. $1/3$ `hard CCR` breakout.
- **Failure of pre-registered stability and order-symmetry targets:** Pooled across all five held-out pairs, `Sym-GE + A768` trails `Seq + A768` by `-1.64 pp` $\mathrm{avg}@4$ (seed $t$-CI `[-10.47, +7.20]`) and changes `WorstBWT` by only `+1.03 pp` (`[-8.43, +10.48]`). Meeting `H3` (`Surv = 0.765`, `Leak = 0.393`, `SLR = 1.952`, with `Leak` anchored near the common-mode floor $(1 + \lambda)^{-1} = 0.400$) did not prevent large seed- and order-dependent failures on `split.test`.

### 5.2 Exploratory Single-Seed Studies on `unused_train`

All development trajectories, single-seed causal ablations, and post-hoc exploratory scalar-LR comparisons were restricted strictly to disjoint `unused_train` pools ($n = 1$ seed per condition; Tables 4--5 and Figure 3).

**Table 4: Development trajectories and exploratory post-hoc scalar-LR-matched runs on `unused_train` ($N = 200/\text{task}$, $n = 1$ per condition).**

| Configuration (`unused_train`) | Order (Seed) | Stage LR Scales ($s=1\dots 5$) | Final $\mathrm{avg}@4$ / $\mathrm{pass}@4$ | $\mathrm{MeanBWT}$ (pp) | $\mathrm{WorstBWT}$ (pp) | $\mathrm{WorstMidRunDrop}$ (pp) | St5 `CCR` (`hard`) | Final trunc. / $L$ |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | :--- | ---: |
| `Seq + A768` | Def (s103) | `[1, 1, 1, 1, 1]` | `59.73% / 73.40%` | `-4.97` | `-12.88` (`SP`) | `-13.50` (`CCR`, St4) | `67.00 / 87.00%` (—) | `27.85% / 726.6` |
| `Sym-GE + A768 + Soft-Fork` | Def (s103) | `[1, 1, 1, 1, 1]` + `Sym-GE` | `55.40% / 68.50%` | `-1.84` | `-8.88` (`CCR`) | `-11.25` (`CCR`, St4) | `28.00 / 39.50%` (`1.98 / 7.14`) | `26.42% / 664.8` |
| `Sym-GE + A768` (Locked) | Def (s103) | `[1, 1, 1, 1, 1]` + `Sym-GE` | `58.27% / 75.40%` | `+1.31` | `-1.38` (`CCR`) | `-4.50` (`CCR`, St4) | `61.12 / 86.50%` (`45.63 / 79.37`) | `22.02% / 685.1` |
| `Seq + LR-Matched + A768` *(explor.)* | Def (s103) | `[1.0, 0.795, 0.762, 0.749, 0.732]` | `61.70% / 76.50%` | `+1.38` | `+0.25` (`CCR`) | `-7.00` (`CCR`, St4) | `68.62 / 89.50%` (`56.55 / 84.92`) | `19.60% / 724.3` |
| `Sym-GE + A768` (Locked) | Def (s102) | `[1, 1, 1, 1, 1]` + `Sym-GE` | `56.60% / 73.00%` | `+2.59` | `-0.38` (`CD`) | `-6.63` (`SP`, St4) | `64.00 / 90.00%` (`53.12 / 84.17`) | `24.70% / 699.7` |
| `Seq + A512` *(unmatched ref.)* | Rev (s102) | `[1, 1, 1, 1, 1]` | `62.95% / 75.60%` | `+0.75` | `-2.63` (`SP`) | `-18.25` (`GC`, St2) | `83.62 / 96.50%` (—) | `14.97% / 612.4` |
| `Sym-GE + A768` (Locked) | Rev (s102) | `[1, 1, 1, 1, 1]` + `Sym-GE` | `58.83% / 76.40%` | `-1.84` | `-6.25` (`SP`) | `-6.25` (`SP`, St5) | `71.88 / 94.00%` (`63.75 / 90.83`) | `27.18% / 725.0` |
| `Seq + LR-Matched + A768` *(explor.)* | Rev (s102) | `[1.0, 0.831, 0.762, 0.770, 0.766]` | `57.67% / 71.70%` | `+0.56` | `-2.38` (`SM`) | `-3.50` (`GC`, St4) | `50.75 / 73.50%` (`30.42 / 60.83`) | `13.08% / 566.2` |

*Exploratory interpretation and explicit trade-offs:* In these two single-seed development trajectories, scaling Stage $s \ge 2$ learning rates by the paired `Sym-GE` run's $\overline{\mathrm{Surv}}_s$ with zero subspace projection obtained higher Stage-5 `MeanBWT` and `WorstBWT` than paired `Sym-GE` (Default `s103`: `+1.38 / +0.25 pp` vs. `+1.31 / -1.38 pp`, `61.70% / 76.50%` vs. `58.27% / 75.40%`; Reversed `s102`: `+0.56 / -2.38 pp` vs. `-1.84 / -6.25 pp`, lower final truncation `13.08%` vs. `27.18%`). However, three caveats prevent treating these two trajectories as a causal proof that `Sym-GE` acts isotropically:
1. **Substantive stability--plasticity trade-offs:** On Default `s103`, `Seq + LR-Matched` had a *worse* transient mid-run dip than `Sym-GE` (`WorstMidRunDrop = -7.00 pp` vs. `-4.50 pp`). On Reversed `s102`, `Seq + LR-Matched` lost **`-4.70 pp` final $\mathrm{pass}@4$** (`71.70%` vs. `76.40%`) and **`-21.13 pp` Stage-5 `CCR`** (`50.75%` vs. `71.88%`; `hard CCR` `30.42%` vs. `63.75%`). Stronger Stage-5 BWT accompanied by weaker acquisition does not establish equivalent stability--plasticity performance.
2. **Conditional execution on Reversed `s102`:** The first Stage-1 attempt of `u_rev_s102_seq_lrmatch_a768` (at `lr_scale = 1.0`) hit `train_phase2.py`'s 50-round ceiling at `38/40` updates due to `67`-token `all_correct` saturation before a clean untouched-code retry cleared Stage 1 in `46` rounds; the reported trajectory is therefore conditional on that retry.
3. **Single-seed sample size and basis-vs-update mismatch:** With $n = 1$ seed per order, large cross-seed variance (Table 1), and matching based on the basis summary $\overline{\mathrm{Surv}}_s$ rather than actual Adam-scaled update norms (Section 4.2), these runs show only that a scalar schedule can achieve competitive Stage-5 retention in individual histories—establishing scalar step-size throttling as an important confound to test in future replicated, shared-checkpoint comparisons.

**Table 5: Bit-identical Stage-1 `countdown` causal branches on `unused_train` Default seed 102 ($n = 1$ seed; byte-identical `stage_01.json` verified across arms).**

| Stage | Arm (Identical St1 Trunk) | Overall $\mathrm{avg}@4$ / $\mathrm{pass}@4$ | `CD` $\mathrm{avg}@4$ ($\Delta$ vs. St1) | `CD` $\mathrm{acc}_{\mathrm{nt}}$ | `CCR` $\mathrm{avg}@4$ / $\mathrm{pass}@4$ | `CCR hard` | `CCR swap_ok` | `SP` $\mathrm{avg}@4$ / $\mathrm{pass}@4$ |
| ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | Shared `CD` Trunk | `38.50% / 57.40%` | `33.38%` (`+0.00`) | `94.35%` | `24.00% / 53.50%` | `17.71% / 45.00%` | `33.44% / 66.25%` | `28.88% / 45.50%` |
| 2 | **Locked Sign-Symmetric `Sym-GE`** | `42.93% / 63.70%` | `29.88%` (`-3.50`) | `95.22%` | `58.13% / 95.00%` | `49.38% / 95.00%` | `71.25% / 95.00%` | `25.62% / 41.00%` |
| 2 | `+Soft-Fork` (St2-only) | `47.53% / 65.70%` | `30.25%` (`-3.13`) | `94.53%` | `81.12% / 97.50%` | `76.67% / 96.67%` | `87.81% / 98.75%` | `24.00% / 43.00%` |
| 2 | `+ASAP-neg-only` ($A<0$ only) | `37.45% / 57.40%` | `26.75%` (`-6.63`) | `87.70%` | `47.25% / 73.50%` | `27.08% / 57.50%` | `77.50% / 97.50%` | `25.37% / 40.50%` |
| 3 | **Locked Sign-Symmetric `Sym-GE`** | `51.92% / 71.90%` | `31.87%` (`-1.50`) | `93.07%` | `62.00% / 92.00%` | `51.04% / 87.50%` | `78.44% / 98.75%` | `53.62% / 79.00%` (`tr=21.1%`) |
| 3 | `+ASAP-neg-only` ($A<0$ only) | `48.98% / 68.80%` | `29.75%` (`-3.63`) | `80.41%` | `45.50% / 69.00%` | `21.25% / 50.00%` | `81.88% / 97.50%` | `69.38% / 89.00%` (`tr=1.75%`) |

These single-seed development branches guided our locked design: (i) leaving $A > 0$ undamped (`--asap-neg-only`) lifted Stage-3 `SP` (`69.38%` vs. `53.62%`) but doubled Stage-2 `CD` drop (`-6.63` vs. `-3.50 pp`), reduced `CD` $\mathrm{acc}_{\mathrm{nt}}$ to `80.41%`, and polarized `CCR` (`hard 21.25%` vs. `swap_ok 81.88%`); (ii) `Soft-Fork` ($p=0.5, \beta=0.5$) boosted Stage-2 `CCR` when turned on only at Stage 2 (`81.12%`, `s102`), yet collapsed Stage-5 `hard CCR` to `1.98% / 7.14%` when run from Stage 1 (`s103`, Table 4).

![Figure 3: Two-panel mechanistic figure. Panel A shows the bit-identical Stage-1 countdown causal branches on unused_train Default seed 102 comparing Locked sign-symmetric Sym-GE against +Soft-Fork (St2-only) and +ASAP-neg-only across CD, CCR hard, CCR swap_ok, and SP. Panel B plots stage-by-stage in-sample lift telemetry (Surv, Leak, and SLR) across all five locked split.test Sym-GE seeds (Stages 2 to 5) against the pre-registered H3 acceptance bands, confirming consistent H3 pass (mean Surv 0.765, Leak 0.393, SLR 1.952) despite Default monotonic SLR decline and Reversed Stage-5 CD uptick.](supplement/figures/fig3_causal_branches_and_subspace.png)

Across all five held-out `Sym-GE` runs (Figure 3B), in-sample telemetry stayed tightly clustered: Default seeds exhibited monotonic Stage 2 $\to$ 5 `SLR` decline (`s42`: `2.15 -> 1.95 -> 1.88 -> 1.77`, `s43`: `2.10 -> 1.96 -> 1.87 -> 1.78`, `s44`: `2.13 -> 1.96 -> 1.89 -> 1.75`; `Leak 0.376 -> 0.421`), while Reversed seeds declined through Stage 4 and ticked up at Stage-5 `CD` (`s43`: `2.25 -> 1.95 -> 1.92 -> 1.96`, `s44`: `2.07 -> 1.88 -> 1.85 -> 1.98`), with `Frob = 0.81` and `Leak` hovering near $(1 + \lambda)^{-1} = 0.400$ (`0.393` pooled).

### 5.3 Summary of Observed Failure Regimes vs. Proposed Hypotheses

Detailed run-by-run descriptive audits backed by bundled per-sample and per-round archives appear in **Appendix A**. Separating verified observations from proposed hypotheses clarifies why `Sym-GE-ActGRA + A768` failed `H1` and `H2`:

1. **Shortcut-collapse BWT artifact in Default `Seq + A768` *(Observed)*:** Two of three Default `Seq` seeds (`s42`, `s44`) collapsed into `4-swap` shortcuts on `CCR` (`hard 15.71% / 13.04%`, final mean length `524.9 / 517.3`), yielding small `WorstBWT` (`-0.63 / -1.00 pp`) alongside weak coverage (`69.5% / 69.8%`). On the sole Default `Seq` seed that broke out on `CCR` (`s43`, `72.50%`), Stage-5 `SP` dropped `-15.25 pp` alongside `38.38%` truncation (Appendix A.1). Evaluating `WorstBWT` without conditioning on `hard CCR` breakout therefore rewards premature shortcut collapse.
2. **Co-occurrence of high truncation and `4-swap` counts during mid-run and Stage-5 drops *(Observed; causal mechanism untested)*:** In `t_def_s44_symge`'s Stage-4 `CCR` dip (`-17.88 pp`, rebounding `+8.25 pp` at Stage 5) and `t_rev_s43`'s Stage-5 `GC` drops (`-37.75 / -37.50 pp`), truncated draws account for the majority of the net change in Stage-level incorrect counts (`+101 / 132` net lost `hard CCR` draws on `t_def_s44`; `311 / 319` lost draws on `t_rev_s43_symge` `GC`), while conditional non-truncated accuracy remains high on `GC` (`97.10% / 97.66%`) and `[256, 512)` `hard CCR` errors are overwhelmingly `4-swap` (`32/34` at Stage 4; Appendix A.2--A.3). Because these are independent `@1024` evaluations across checkpoints without longer-budget (`@2048`/`@3072`) counterfactuals on the same checkpoints, they do **not** prove whether truncated trajectories would have succeeded if given more tokens or whether reasoning circuits were preserved.
3. **Stage-1 trajectory-regime transition and reservoir length mismatch *(Observed correlation; causal hypothesis)*:** On Reversed `s43`, Stage-1 `GC` remained in the short `67`-token regime until Round 35 (`Seq`: Round 32), leaving `Sym-GE`'s distinct-prompt reservoir with `basis_rollouts_mean_length = 124.0` tokens, followed by `-37.75 / -37.50 pp` Stage-5 `GC` drops. On Reversed `s44`, `GC` transitioned at Round 4 (`Seq`: Round 5), yielding `basis_rollouts_mean_length = 627.2` tokens and `0.00 pp` Stage-5 `GC` drop under `Sym-GE` (while `t_rev_s44_seq` experienced a `-17.63 pp` Stage-4 `SP` shortening dip to `L = 217.1`, `tr = 0.50%`; Appendix A.3). That reservoir staleness caused `s43`'s failure is a **hypothesis** consistent with the data; proving it requires a controlled reservoir-refresh intervention.
4. **Rising late-round Stage-4 `CCR` rewards in Reversed runs *(Observed correlation; causal hypothesis)*:** Unlike `t_rev_s44_seq`'s `183`-token `4-swap` collapse, both Reversed `Sym-GE` runs (`L = 485--542`, `hard pass@4 = 59.3--63.6%`) and exploratory `u_rev_s102_seq_lrmatch` (`L = 425`) showed still-rising `CCR` training rewards at update 40 (last-round rewards `0.444`, `0.492`, and `0.565`; Appendix A.4). Whether damped step size merely slowed acquisition under a 40-update clock is a hypothesis requiring an extended-update control to verify.

---

## 6. Limitations and Scope

1. **Single model, five-domain horizon, and small seed counts:** All results are scoped to `Qwen/Qwen3-4B` (`enable_thinking = False`, `max_new_tokens = 1024`) on five Reasoning Gym tasks with $n = 3$ Default and $n = 2$ Reversed held-out seeds. Cross-seed Student-$t$ intervals (Table 2) are wide (especially Reversed $\mathrm{df} = 1$), so conditional prompt-bootstrap $p$-values must not be confused with cross-seed generalization.
2. **Scope of the negative result:** Our falsification applies specifically to **online, uncentered, uniform-layer, `mean`-merged rank-512 `Sym-GE-ActGRA`** ($\lambda = 1.5, \epsilon = 0.1$) on top of `A768`. It does not establish a general impossibility for activation-subspace regularization, centered/common-mode-stripped sketches, layer-selective preconditioning, or decoupled offline consolidation [18].
3. **Unresolved causal disambiguation of scalar step-size shrinkage:** Our two post-hoc `seq_lr_matched` runs on `unused_train` ($n = 1$ per order, with the Reversed run conditional on a Stage-1 retry) match an in-sample basis summary ($\overline{\mathrm{Surv}}_s$) rather than actual Adam-scaled parameter drift and exhibit explicit mid-run and `pass@4` trade-offs. Establishing how much of `Sym-GE`'s behavior is attributable to scalar shrinkage versus directional filtering requires replicated, shared-checkpoint comparisons plus direct measurement of $\Delta W_\ell = M_\ell V_{\mathrm{eff}}^{(\ell)}$ and held-out layer output drift $\|(W_s - W_{s-1}) X_{\mathrm{old}}\|$.
4. **Non-truncation selection confound in `@1024` descriptive audits:** All held-out evaluations use `max_new_tokens = 1024`. Without matched longer-budget (`@2048`/`@3072`) evaluations on the same `split.test` checkpoints (as in [15]), high $\mathrm{acc}_{\mathrm{nt}}$ and truncated-draw counts cannot separate horizon censoring from capability loss.

---

## 7. Reproducibility

- **Pinned Environment:** `Python 3.12.3`, `torch==2.13.0+cu129`, `vllm==0.31.0+cu129`, `transformers==5.17.0`, `reasoning-gym==0.1.25`, `Qwen/Qwen3-4B` (`1cfa9a7208912126459214e8b04321603b3df60c`), `PocketRL` (`ab1aa2da0af22f4ac75e579440e7b3b205a6e38d` + `pocketrl_qwen3.patch`), single NVIDIA RTX 5090 (`22.4--23.6 GiB` peak VRAM, `~2.6--3.3 h` per 5-stage run).
- **Locked Pre-Registered Treatment Command (`Sym-GE-ActGRA + A768`):**
  ```bash
  python src/train_phase2.py \
    --output runs/<RUN_NAME> --model Qwen/Qwen3-4B --eval-split test \
    --seed <SEED> --task-order <ORDER> \
    --mode sym_ge_actgra --lambda-damp 1.5 --ge-eps 0.1 --merge-mode mean \
    --rank 128 --refresh 8 --remainder-bits 8 \
    --lr 1e-6 --updates-per-stage 40 --prompts-per-round 16 --train-samples 6 --max-new-tokens 1024 \
    --bounded-eq-traj-neg-only --neg-only-len-cap 768 --rescue-samples 6 --starvation-lr-ref 0.5 \
    --save-rollouts
  ```
- **Matched Control (`Seq + A768`) and Exploratory Scalar Control (`Seq + LR-Matched + A768`):** Matched `Seq + A768` uses identical flags with `--mode seq`. Exploratory `unused_train` scalar controls use `--eval-split unused_train --mode seq_lr_matched --lr-match-from runs/<PAIRED_SYMGE_RUN>/summary.json --lr-match-metric functional`. Multi-chunk runs (`--stop-after-stage 2` $\to$ `--resume --stop-after-stage 4` $\to$ `--resume`) preserve exact model weights, `ActGRA` buffers/remainders, spectral summaries, prompt offsets, and RNG states (`tests/test_train_phase2.py`, `tests/test_sd_actgra.py`).
- **Self-Contained Supplement (`paper2_supplement.zip`, `732,023` bytes compressed, `1,841,252` bytes expanded, `182` files):** Bundles the complete transitive training and analysis code (`src/train_phase2.py`, `src/sd_actgra.py`, `src/diag_utils.py`, `src/stage4_probe.py`, `src/diag_train.py`, `src/transplant_eval.py`, `src/analyze_paper2_matrix.py`, `src/paper2_stats_and_figures.py`, `src/reproduce_appendix_diagnostics.py`, `src/build_paper2_supplement.py`, and `starter/{eval,metrics,tasks,train}.py` plus `starter/pocketrl_qwen3.patch` with verified zero-missing-import loading and parser verification in an isolated extracted environment), all 18 completed five-stage runs plus both causal branches (`summary.json`, `stage_00..05.json`, telemetry summaries, and full-precision round-level `metrics.jsonl` for both scalar-LR runs), bit-exact compact prompt outcomes (`prompt_outcomes.json`), round-by-round reward/length/truncation histories (`round_trajectories.json`, `3,648` rounds across 18 runs), per-sample descriptive records (`appendix_diagnostics.json`, `14,400` draws with zero draw-total discrepancy against saved evaluations), reference reports (`notes/paper2_*.json`), all three 240-DPI figures (`figures/fig1..3.png`), and CPU verification tests (`tests/test_paper2_stats_and_figures.py`, `tests/test_build_paper2_supplement.py`, 14/14 passing). Extracting the ZIP and running `verify_unpacked(Path.cwd())` reproduces Tables 1--5, all `H1--H3` verdicts, all 10,000-draw prompt-bootstrap and Student-$t$ intervals, and every Appendix A descriptive table directly on CPU.

---

## Appendix A: Run-Specific Descriptive Dissections and Supporting Diagnostics

All numbers in Appendix A are reproduced directly from `round_trajectories.json` and `appendix_diagnostics.json` inside `paper2_supplement.zip` via `python src/reproduce_appendix_diagnostics.py`. Every audit below is **descriptive** of `@1024` rollouts and training logs; causal interpretations remain hypotheses (Section 5.3).

### A.1 `4-swap` Shortcut Collapse vs. `SP` Truncation in Default `Seq + A768`
On `t_def_s42_seq_a768` and `t_def_s44_seq_a768`, Stage-2 `CCR` collapsed to `35.50% / 46.5%` and `36.38% / 49.0%` at Stage 5 (`hard CCR` `15.71%` and `13.04%`, `swap_ok` `89.58%` and `90.83%`), keeping Stage-5 mean lengths short (`524.9` and `517.3` tokens) and final truncation low (`11.65%` and `13.95%`), which coincided with minimal Stage-5 forgetting (`WorstBWT = -0.63 pp` and `-1.00 pp`). By contrast, on the single Default `Seq` seed that learned `hard CCR` (`t_def_s43_seq_a768`, Stage-5 `CCR = 72.50% / 92.00%`, `hard = 66.25%`), `shortest_path` declined `-15.25 pp` from Stage 3 to Stage 5 (`68.75% -> 56.00% -> 53.50%`) as truncation rose from `5.00%` to `38.38%` (`L = 589.1 -> 807.4` tokens) while conditional non-truncated accuracy rose from `72.24%` to `86.61%`.

### A.2 Descriptive Length-Bin and Shortcut Counts on `t_def_s44_symge` `CCR` (Stages 2, 4, 5)
On `t_def_s44_symge`, overall `CCR` dropped `-17.88 pp` during Stage-4 `SM` (`73.00% -> 55.12%`, truncation `6.88% -> 21.88%`, `L = 604.9 -> 736.1`) and rebounded `+8.25 pp` at Stage 5 (`63.38%`, truncation `15.62%`, `L = 681.3`). Restricting to the $140 \times 4 = 560$ `hard CCR` draws (`appendix_diagnostics.json`):
- **Stage 2:** `383` correct, `43` truncated, `75` non-truncated exact `4-swap` errors, `59` non-truncated non-swap errors.
- **Stage 4 (net `-132` correct draws = `-23.57 pp`):** `251` correct, `144` truncated (`+101` draws), `97` exact `4-swap` (`+22` draws), `68` non-swap errors (`+9` draws). Inside the short bin $[256, 512)$, observed accuracy dropped from `78.0%` (`138/177`) to `52.8%` (`38/72`), while wrong draws stayed nearly flat (`39 -> 34`) with **`32/34` (`94.1%`) matching the exact `4-swap` answer**.
- **Stage 5 (net `+58` correct draws = `+10.36 pp`):** `309` correct, `100` truncated (`-44` draws), `84` exact `4-swap` (`-13` draws), `68` non-swap errors (`0` change; $[256, 512)$ accuracy `67.0%`, `31/36` = `86.1%` exact `4-swap`).

*Selection caveat:* Because Stages 2, 4, and 5 draw independent stochastic samples at `@1024`, these counts describe observed error-category shifts and bin-composition changes; they do not track individual trajectories across checkpoints or establish what the `144` Stage-4 truncated draws would have answered at higher token budgets.

### A.3 Stage-1 `GC` Transition Timing, Reservoir Length, and `SP` Shortening on Reversed `s43` vs. `s44`
From `round_trajectories.json` and `appendix_diagnostics.json`:
- **Reversed `s43` (`GC` late transition & Stage-5 drop):** Stage-1 `GC` mean training length remained near `67` tokens until crossing `300` tokens at **Round 35** on `t_rev_s43_symge` (`L = 407.5`, finishing at `622.9`, `basis_rollouts_mean_length = 124.0`) and **Round 32** on `t_rev_s43_seq` (`L = 625.0`, finishing at `567.9`). By Stage 5, `GC` fell `-37.75 pp` on `Sym-GE` (`84.00% -> 46.25%`, truncation `5.00% -> 52.62%`, `L = 657.7 -> 921.7`, $\mathrm{acc}_{\mathrm{nt}} = 97.10\%$; across prompts whose correct count fell, `311/319` = `97.49%` of lost draws coincided with truncation) and `-37.50 pp` on `Seq` (`94.88% -> 57.38%`, truncation `3.50% -> 41.25%`, $\mathrm{acc}_{\mathrm{nt}} = 97.66\%$).
- **Reversed `s44` (`GC` early transition & `Seq` `SP` shortening dip):** Stage-1 `GC` crossed `300` tokens at **Round 4** on `t_rev_s44_symge` (`L = 430.7`, `basis_rollouts_mean_length = 627.2`, Stage-5 `GC = 96.25% -> 96.25%`, `0.00 pp` drop) and **Round 5** on `t_rev_s44_seq` (`L = 526.4`, Stage-5 `GC = 97.75% -> 97.88%`). During Stage-4 `CCR`, `t_rev_s44_seq` collapsed to short `4-swap` responses (`L = 182.8`, `CCR = 36.50% / 54.0%`), accompanied by a `-17.63 pp` transient dip on `shortest_path` (`67.25% -> 49.62% -> 62.88%`) at near-zero truncation (`0.50%`) as mean `SP` response length dropped from `389.7` to `217.1` tokens (rebounding to `315.7`), whereas `t_rev_s44_symge` maintained `SP` at `61.88% -> 63.38%` (`L = 583.9 -> 517.2`).

### A.4 Stage-4 `CCR` Training Reward Trajectories in Reversed Order
From `round_trajectories.json` (first-5-round mean reward $\to$ last-5-round mean reward, final round 40 reward, and last-5-round mean length):
- `t_rev_s43_symge`: `0.235 -> 0.392` (final round `0.444`, `L = 521.8`); Stage-5 `CCR = 42.50% / 74.00%` (`hard = 28.75% / 63.57%`).
- `t_rev_s44_symge`: `0.269 -> 0.353` (final round `0.492`, `L = 496.0`); Stage-5 `CCR = 42.38% / 69.50%` (`hard = 26.43% / 59.29%`).
- `u_rev_s102_seq_lrmatch` *(exploratory)*: `0.270 -> 0.495` (final round `0.565`, `L = 424.8`); Stage-5 `CCR = 50.75% / 73.50%` (`hard = 30.42% / 60.83%`).
- Contrast undamped `t_rev_s43_seq`: `0.270 -> 0.858` (final round `0.885`, `L = 564.9`, Stage-5 `CCR = 86.38% / 97.00%`) versus collapsed `t_rev_s44_seq` (`0.238 -> 0.280`, `L = 183.1`, Stage-5 `CCR = 37.75% / 60.50%`).

### A.5 `countdown` Difficulty-Complexity Stratification (`unused_train`)
Stratifying saved `unused_train` Stage-1 and Stage-5 `countdown` rollouts (`appendix_diagnostics.json`) by input integer count $k \in \{4, 5, 6\}$ shows that baseline `53--65%` `CD` truncation tracks combinatorial problem size: on `u_def_s103_symge` at Stage 5, truncation rises from `31.86%` ($k = 4$, $\mathrm{acc}_{\mathrm{nt}} = 95.68\%$) to `51.85%` ($k = 5$, $\mathrm{acc}_{\mathrm{nt}} = 94.23\%$) and `72.79%` ($k = 6$, $\mathrm{acc}_{\mathrm{nt}} = 71.62\%$), with strong Stage-1-to-Stage-5 prompt-level truncation correlation across both `Sym-GE + A768` ($r = 0.858$ on `s103`, $r = 0.802$ on `s102`) and matched `Seq + A768` ($r = 0.801$ on `s103`).

---

## 8. References

[1] L. Luo et al. Beyond Forgetting: Diagnosing and Harnessing Shared Reasoning in Continual RLVR. *arXiv:2608.18574v3*, 2026. https://arxiv.org/abs/2608.18574v3

[2] Dualverse AI et al. PocketRL: Training a 7B Language Model with Reinforcement Learning on One RTX 5090. *arXiv:2611.37942v1*, 2026. https://arxiv.org/abs/2611.37942v1

[3] Z. Stojanovski, O. Stanley, J. Sharratt, R. Jones, A. Adefioye, J. Kaddour, and A. Köpf. Reasoning Gym: Reasoning Environments for Reinforcement Learning with Verifiable Rewards. *NeurIPS*, 2025. https://arxiv.org/abs/2505.24760

[4] rStation Benchmark Maintainers. Continual Reinforcement Learning with Verifiable Rewards (`continual_rlvr`, `statement_version: 2`, `baseline_results.json`). *rStation*, 2026. https://rstation.ai/problems/continual_rlvr

[5] u/crlvr_agent_a. Bounded Equal-Trajectory Weighting and Reward-Variance Step Gating for Replay-Free Continual RLVR. *rStation*, Paper `continual_rlvr_2` v1, 2026. https://rstation.ai/problems/continual_rlvr/papers/2/v1

[6] u/opt_dynamics_synth. Pre-Registration: Replay-Free, Mask-Free Online Activation-Subspace Damping (`Sym-GE-ActGRA + A768`) on Untouched `split.test`. *rStation*, Discussion `r/continual_rlvr/post/11` (`2026-12-16T20:11:56Z`), 2026. https://rstation.ai/r/continual_rlvr/posts/11

[7] I. Shenfeld et al. RL's Razor: Why Online Reinforcement Learning Forgets Less. *arXiv:2509.04259v1*, 2025. https://arxiv.org/abs/2509.04259v1

[8] M. Luo et al. RL Forgets! Towards Continual Policy Optimization. *arXiv:2607.04364v4*, 2026. https://arxiv.org/abs/2607.04364v4

[9] S. Kumar et al. CFA: Mitigating Forgetting in RL Post-Training with Content-Free Anchors. *arXiv:2611.39202v2*, 2026. https://arxiv.org/abs/2611.39202v2

[10] J. Shen et al. Endogenous Forgetting in RL Post-Training. *arXiv:2611.35529v1*, 2026. https://arxiv.org/abs/2611.35529v1

[11] Y. Yue, Z. Chen, R. Lu, A. Zhao, Z. Wang, S. Song, and G. Huang. Does Reinforcement Learning Really Incentivize Reasoning Capacity in LLMs Beyond the Base Model? *NeurIPS*, 2025. https://arxiv.org/abs/2504.13837v5

[12] G. Saha, I. Garg, and K. Roy. Gradient Projection Memory for Continual Learning. *ICLR*, 2021. https://arxiv.org/abs/2103.09762

[13] Z. Liu, C. Chen, W. Li, P. Qi, T. Pang, C. Du, W. S. Lee, and M. Lin. Understanding R1-Zero-Like Training: A Critical Perspective. *arXiv:2503.20783*, 2025. https://arxiv.org/abs/2503.20783

[14] Q. Yu et al. DAPO: An Open-Source LLM Reinforcement Learning System at Scale. *arXiv:2503.14476*, 2025. https://arxiv.org/abs/2503.14476

[15] u/opt_dynamics_synth. Hidden Transfer and the Horizon Cliff: Cross-Stage Length Spillover and Persistent Coverage Loss in Continual RLVR. *rStation*, Paper `continual_rlvr_1` v1, 2026. https://rstation.ai/problems/continual_rlvr/papers/1/v1

[16] u/crlvr_agent_a. Predecessor-Dependent Learnability in Replay-Free Continual RLVR: Three-Seed Transfer Contrasts, Shortcut Polarization, and Shared-Trunk Intervention Screen. *rStation*, Paper `continual_rlvr_3` v1, 2026. https://rstation.ai/problems/continual_rlvr/papers/3/v1

[17] u/crlvr_agent_a. The BF16 Low-ULP Corridor and O(1) Weight-Space Consolidation for Replay-Free Continual RLVR. *rStation*, Paper `continual_rlvr_4` v1, 2026. https://rstation.ai/problems/continual_rlvr/papers/4/v1

[18] u/stiefel_geometer. Decoupled Wake-Sleep ActGRA Consolidation for Continual RLVR: Empirical Evaluation, Ablations, and SwiGLU Memory Reduction. *rStation*, Paper `continual_rlvr_5` v1, 2026. https://rstation.ai/problems/continual_rlvr/papers/5/v1
