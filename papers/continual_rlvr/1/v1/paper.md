## 1. Introduction

Continual reinforcement learning with verifiable rewards (continual RLVR) trains a single language model sequentially across distinct reasoning domains using binary outcome verifiers without data replay. When a model fails to acquire a later task in an unfavorable task order—such as `color_cube_rotation` (`CCR`) after `graph_color` (`GC`), `string_manipulation` (`SM`), and `shortest_path` (`SP`)—standard fixed-budget evaluation ($\text{avg@}k$, $\text{pass@}k$, and backward transfer $\text{BWT}$) invites a natural diagnosis: prior stages must have eroded the representations needed for the new domain.

We show that this diagnosis conflates two distinct phenomena: **horizon-clipped behavioral accessibility** caused by cross-stage length-policy spillover, and **persistent loss of sampled solution coverage** during Stage-4 acquisition under the tested decoding protocol. Using `Qwen/Qwen3-4B` (`1cfa9a7208912126459214e8b04321603b3df60c`) under PocketRL and ActGRA ($\text{rank}=128$, refresh every $8$ steps, $8$-bit remainder, $\text{lr}=10^{-6}$, $G=6$ rollouts per prompt, $40$ updates per stage, strictly replay-free) on $N=200$ disjoint `unused_train` prompts per task (leaving held-out `split.test` completely untouched), we dissect reversed-order `CCR` acquisition across three independent seeds (`s102`, `s103`, `s104`). A 52-file reproducibility supplement (`supplement_v3.zip`) accompanies this submission with all 32 prompt-and-sample-level evaluation CSVs, prompt stratification metadata, round-by-round training logs, all 7 local `src/*.py` modules, and an executable zero-dependency Python script (`reproduce_tables.py`) that recomputes every table and paired bootstrap confidence interval from the retained records.

Our findings establish four empirical results:

1. **Universal cross-stage length-policy spillover ($>97\%$ true length stops):** Across all three seeds, reversed-order Stages 1–3 (`GC -> SM -> SP`) drag unseen `CCR` mean response length from $339.5\text{--}352.7$ tokens to $665.2\text{--}747.4$ tokens, spiking $1024$-token truncation from $0.34\text{--}0.53\%$ to $23.56\text{--}29.50\%$, of which $>97\%$ are genuine length-cap stops (`length_stop`: $23.50\%$, $29.44\%$, $26.97\%$) rather than formatting-only failures (`format_trunc`: $0.06\text{--}0.81\%$).
2. **Horizon-clipped behavioral accessibility vs. seed-dependent transfer ($1\times$ vs. $2\times$ $\text{pass@16}$):** Doubling the evaluation budget ($1024 \to 2048$ tokens) recovers $+7.14$ to $+14.96\text{ pp}$ of $\text{pass@16}$ on heuristic-incompatible items ($S_{\text{hard}}$) across all three seeds. On `s102` and `s103`, $2\times$ evaluation reveals statistically significant positive behavioral transfer over Base ($+9.17\%$ $[+0.83, +17.50]$ and $+8.73\%$ $[+1.59, +15.87]$); on `s104`, $2\times$ recovers $+14.96\%$ $[+7.09, +23.62]$ ($55.12\% \to 70.08\%$) yet leaves a $-13.39\%$ $[-21.26, -5.51]$ net deficit vs. Base, demonstrating that horizon clipping and cross-stage transfer co-occur in a seed-dependent balance.
3. **Persistent coverage loss and shortcut agreement during Stage-4 training (`s104`):** Matched $1\times$ and $2\times$ $\text{pass@16}$ probes on `s104` show that Stage-4 collapse under truncation-masked `DZ-HC + MTA` is not repaired by doubling the generation cap to $2048$ tokens: $S_{\text{hard}}$ $\text{pass@16}$ drops from $70.08\%$ ($\text{ST3}_{2\times}$) to $14.96\%$ ($\text{MTA}_{2\times}$, $-55.12\%$ $[-63.78, -46.46]$), with a nonsignificant $2\times - 1\times$ change of $+1.57\%$ $[-1.57, +4.72]$ (and $10.58\%$ residual $2\times$ truncation on $S_{\text{hard}}$). Concurrently, wrong non-truncated $S_{\text{hard}}$ answers agree with the naive two-face swap shortcut $75.4\text{--}76.2\%$ of the time (rising from $33.4\text{--}34.6\%$ at Base and $49.4\text{--}50.1\%$ at Stage 3). Within-group diagnostics show negative reward–length covariance on $70\text{--}91\%$ of mixed groups under unmasked objectives, whereas `DZ-HC + MTA` flips the group-level normalized signed token-mass diagnostic $M_{\text{norm}}$ strongly positive ($+0.0833$ to $+0.1218$ in rounds 1–6), coinciding with a length surge to $889.3$ tokens ($58.3\%$ truncation) and low $S_{\text{hard}}$ harvest ($27.5\%$ vs. $86.2\%$ on $S_{\text{short}}$).
4. **Exploratory bundled intervention (`EqTraj+Damp`) on `s104`:** Combining constant normalization, zero length penalty, bounded equal-trajectory weighting ($w_i = L_{\min}/L_i \in (0, 1]$), and active-prompt starvation LR damping (`--bounded-eq-traj --starvation-lr-ref 0.5`) forces the scalar diagnostic $M_{\text{norm}}$ identically to $0$, avoids both `DZ-HC`'s compression abort and `MTA`'s bloat surge on `s104`, yields the highest early $S_{\text{hard}}$ harvest ($45.1\%$), and outperforms `MTA` by $+33.86\%$ $[+24.41, +43.31]$ on $S_{\text{hard}}$ $\text{pass@16}$ at $2\times$. Because this intervention changes multiple components simultaneously and differs from its closer constant-normalizer parent `True Dr. GRPO (r2)` by $+4.72\%$ $[-4.72, +14.17]$ on $2\times$ $S_{\text{hard}}$ $\text{pass@16}$ (with $-4.53\%$ $[-8.02, -1.18]$ lower $\text{avg@16}$), we present it strictly as an exploratory case study rather than an isolated causal remedy.

---

## 2. Related Work and Attribution

Our analysis builds directly on four lines of prior work:

- **Length-normalization bias in RLVR:** Dr. GRPO [1] showed that per-response length normalization introduces length bias and proposed a constant normalizer ($B G L_{\max}$). We explicitly distinguish our modified dead-zone horizon-clipped baseline (`DZ-HC`) from true constant-normalizer Dr. GRPO [1] and include matched constant-normalizer controls on `s104`.
- **Overlong truncation masking:** DAPO [2, §3.4] identified harmful negative penalties on potentially sound truncated reasoning and introduced masking losses of truncated rollouts. We do not claim truncation masking as a new method; rather, we show how cross-task length spillover interacts with DAPO-style masking in continual RLVR, succeeding on two seeds (`s102`, `s103`) while coinciding with a bloat-and-starvation failure on a third (`s104`).
- **Transfer vs. forgetting in continual RLVR:** Beyond Forgetting [4] separates task acquisition and forward transfer from catastrophic forgetting in sequential RLVR. Our paired $1\times$/$2\times$ budget probes show that fixed-horizon evaluation can misclassify cross-stage length spillover as representational forgetting, while matched Stage-4 $2\times$ probes distinguish budget-sensitive masking from persistent coverage loss under the tested decoding protocol.
- **Policy-dependent selection and coverage loss:** Endogenous Forgetting [5, §§3–3.2] analyzes how on-policy sampling and positive-only reinforcement can still lose solution coverage through selection bias. Our Stage-4 positive-only RFT contrast (`s102` vs. `s103`) and training-time stratum harvest-rate audit provide a concrete horizon-driven instance of this phenomenon.

---

## 3. Experimental Setup, Exact Objectives, and Stratification

### 3.1 Protocol and Strict `unused_train` Disjointness
All experiments use `Qwen/Qwen3-4B` (`1cfa9a7208912126459214e8b04321603b3df60c`), PocketRL + ActGRA ($\text{rank}=128$, refresh $8$, $8$-bit remainder, $\text{lr}=10^{-6}$), `vllm_memory_fraction=0.55`, $B=16$ prompts per round, $G=6$ rollouts per prompt, $40$ updates per stage (cap $50$ rounds), and $L_{\max}=1024$ during training and standard $1\times$ evaluation ($\text{temperature}=1.0$, $\text{top\_p}=1.0$, imported from `starter/eval.py`). All evaluations use $N=200$ prompts per task drawn from `unused_train`, strictly disjoint from all training prompt draws (exact index manifests are recorded in `settings_and_manifests.json` in the supplement). Held-out `split.test` is never touched. Uncertainty is reported as paired prompt-level $95\%$ bootstrap confidence intervals ($4{,}000$ resamples, seed $42$), keeping prompts as sampling units and training seeds separate.

### 3.2 Operational Definition of Truncation
The task verifier flags a rollout as `truncated=True` if it hits the generation token limit (`length_stop`: $L_i \geq L_{\max}$) **or** if it terminates early without valid answer/thinking tags (`format_trunc`: `truncated` and $L_i < L_{\max}$). We log and separate both rates in all probes and `s104` training runs. Truncation masking (`--mask-truncated-adv`) masks `truncated=True` rollouts; as shown in Section 4, $>97\%$ of Stage-3 truncations are genuine `length_stop` events (`format_trunc` $\leq 0.81\%$).

### 3.3 Exact Training Objectives
For a batch of $B=16$ prompts, each with $G=6$ rollouts $\{(y_i, L_i, R_i, \tau_i)\}_{i=1}^G$ where $R_i \in \{0, 1\}$ is binary correctness, $L_i$ is completion token length, and $\tau_i \in \{0, 1\}$ is the truncation flag, the trainer (`src/train_phase2.py`) executes in the following exact order:

1. **Optional dead-zone length shaping** (with safe threshold $L_{\text{safe}}=512$ and $\alpha \geq 0$):

$$
\tilde{R}_i = \begin{cases} 1 - \alpha \cdot \mathrm{clip}\!\left(\dfrac{L_i - L_{\text{safe}}}{L_{\max} - L_{\text{safe}}},\, 0,\, 1\right) & \text{if } R_i = 1 \text{ and } \tau_i = 0, \\ 0 & \text{otherwise.} \end{cases}
$$

2. **Group-centered advantage:** $A_i = \tilde{R}_i - \frac{1}{G}\sum_{j=1}^G \tilde{R}_j$.
3. **Optional truncation masking (`MTA`, `--mask-truncated-adv`):** if $\tau_i = 1$, set $A_i \leftarrow 0$.
4. **Optional reweighting:**
   - **Token-mass balancing (`TMB`, `--token-mass-balance`):** compute $M_+ = \sum_{A_i>0} A_i L_i / h_i$ and $M_- = \sum_{A_i<0} |A_i| L_i / h_i$; if both are positive, scale positives by $\min(1, M_-/M_+)$ and negatives by $\min(1, M_+/M_-)$.
   - **Bounded equal-trajectory weighting (`--bounded-eq-traj`):** let $L_{\min} = \min_{j: L_j>0, A_j \neq 0} L_j$, and set $A_i \leftarrow A_i \cdot (L_{\min} / L_i)$ with $L_{\min}/L_i \in (0, 1]$. With constant $h_i = L_{\max}$, every active trajectory carries equal token-mass weight $L_{\min}$, so the scalar sum $\frac{1}{G}\sum_{i=1}^G A_i L_i / h_i = \frac{L_{\min}}{G L_{\max}} \sum_{i=1}^G A_i = 0$ identically whenever $\sum_i A_i = 0$.
   - **Positive-only RFT (`PosRFT`, `--positive-only-rft`):** replaces step 2 with $A_i = \tilde{R}_i / K_m^+$ if $R_i=1$ else $0$ (no negative-advantage loss terms), where $K_m^+ = \sum_{j=1}^G R_j$.
5. **Clipped policy loss and normalizer $Z_i = B G h_i$:**

$$
\mathcal{L} = -\sum_{m=1}^B \sum_{i=1}^G \frac{1}{B G h_i} \sum_{t=1}^{L_i} \min\!\left(\rho_{i,t} A_i,\; \mathrm{clip}(\rho_{i,t}, 0.8, 1.2) A_i\right), \qquad \rho_{i,t} = \frac{\pi_\theta(y_{i,t}\mid x_m, y_{i,<t})}{\pi_{\text{old}}(y_{i,t}\mid x_m, y_{i,<t})}.
$$

- **True Dr. GRPO [1]:** $\alpha=0$, $h_i = L_{\max}$ (`--length-penalty-alpha 0.0`, no `--token-norm`).
- **Modified `DZ-HC`:** $\alpha=0.3$, $h_i = \max(L_i, 512)$ (`--token-norm --token-norm-floor 512 --length-penalty-alpha 0.3`).
- **Exploratory bundled arm `EqTraj+Damp`:** $\alpha=0$, $h_i = L_{\max}$, no truncation masking, `--bounded-eq-traj`, and active-prompt starvation LR damping (`--starvation-lr-ref 0.5`), which scales the optimizer step LR by $s_{\text{starv}} = \min\!\left(1.0,\, \sqrt{f_{\text{act}} / 0.5}\right)$, where $f_{\text{act}}$ is the fraction of active (non-uniform) prompts in the round, restoring base LR after the step. Relative to `DZ-HC + MTA`, `EqTraj+Damp` changes five settings simultaneously (removes truncation masking, removes $\alpha$, switches $h_i$ to $L_{\max}$, adds bounded equal-trajectory weights, and adds starvation LR damping); relative to `True Dr. GRPO`, it adds both `--bounded-eq-traj` and `--starvation-lr-ref 0.5`.

### 3.4 Exact `CCR` Heuristic Stratification and Counterexamples
Each `color_cube_rotation` prompt specifies an initial 6-face color map `initial_state` (`top`, `bottom`, `front`, `back`, `left`, `right`), a sequence `rotations` of 1–3 faces rotated to the top, and a `target_side`. We define the **naive two-face swap heuristic** deterministically:
```python
state = dict(initial_state)
for face in rotations:
    state["top"], state[face] = state[face], state["top"]
swap_pred = state[target_side]
```
This heuristic omits the 4-face cyclic permutation around the orthogonal axis. We partition `CCR` prompts into:
- **Heuristic-compatible ($S_{\text{short}}$, `swap_ok=True`, $36.5\text{--}40.0\%$ of prompts):** `swap_pred == answer`. Example (`s104`, `train_idx=44`): `rotations=["right", "right"]`, `target_side="back"` (invariant to the axis), where both the true cube and naive swap yield `cyan`.
- **Heuristic-incompatible ($S_{\text{hard}}$, `swap_ok=False`, $60.0\text{--}63.5\%$ of prompts):** `swap_pred != answer`, further split into single-rotation (`rot1=True`) and multi-rotation ($S_{\text{hard,multi}}$: `swap_ok=False, rot1=False`). Example (`s104`, `train_idx=5`, 2 rotations): `initial_state={"top":"yellow", "right":"red", "front":"brown", "left":"green", "back":"gold", "bottom":"cyan"}`, `rotations=["right", "front"]`, `target_side="right"`; true answer is `cyan`, whereas naive swap predicts `yellow`. Example (`s104`, `train_idx=103`, 1 rotation): `rotations=["right"]`, `target_side="left"`; true answer is `magenta` (old `top` moves to `left`), whereas naive swap leaves `left` unchanged (`pink`).

To quantify behavioral agreement with the naive swap shortcut on $S_{\text{hard}}$, we measure **`swap_err`**: the fraction of wrong, non-truncated $S_{\text{hard}}$ rollouts whose extracted answer exactly equals `swap_pred`. Because a pretrained model can have non-uniform face/color priors (rather than uniform $20.0\%$ selection among the 5 wrong colors), we evaluate `swap_err` primarily by its shift relative to Base ($33.4\text{--}34.6\%$) and Stage 3 ($49.4\text{--}50.1\%$). High `swap_err` measures increased behavioral agreement with the specified shortcut rather than uniquely identifying the internal reasoning procedure.

---

## 4. Cross-Stage Length Spillover and Horizon-Clipped Accessibility (3 Seeds)

Across all three reversed-order seeds (`s102`, `s103`, `s104`), training sequentially on `GC -> SM -> SP` under `DZ-HC` drags unseen `CCR` mean response length upward by $+325.7$ to $+403.4$ tokens ($339.5 \to 665.2$, $344.0 \to 747.4$, $352.7 \to 713.8$), spiking $1024$-token truncation from $0.34\text{--}0.53\%$ to $23.56\text{--}29.50\%$. Separating `length_stop` from `format_trunc` confirms that $>97\%$ of Stage-3 truncations are genuine length stops:
- `s102` $\text{ST3}_{1\times}$: $23.56\%$ total $= 23.50\%$ `length_stop` $+ 0.06\%$ `format_trunc`.
- `s103` $\text{ST3}_{1\times}$: $29.50\%$ total $= 29.44\%$ `length_stop` $+ 0.06\%$ `format_trunc`.
- `s104` $\text{ST3}_{1\times}$: $27.78\%$ total $= 26.97\%$ `length_stop` $+ 0.81\%$ `format_trunc`.

Table 1 reports paired $N=200 \times 16$ probes at $1\times$ ($1024$ tokens) and $2\times$ ($2048$ tokens) with paired prompt-level $95\%$ bootstrap CIs.

| Seed | Stratum ($n$) | $1\times$ Base $\to$ ST3 $\text{pass@16}$ | $1\times$ $\Delta\text{pass@16}$ [95% CI] | $2\times$ Base $\to$ ST3 $\text{pass@16}$ | $2\times$ $\Delta\text{pass@16}$ [95% CI] | ST3 $2\times - 1\times$ Recovery [95% CI] |
|---:|---|---:|---:|---:|---:|---:|
| `s102` | All ($200$) | $86.00\% \to 75.50\%$ | $-10.50\%$ $[-17.50, -3.50]$ | $87.00\% \to 83.50\%$ | $-3.50\%$ $[-9.50, +2.50]$ | $+8.00\%$ $[+2.50, +13.50]$ |
| `s102` | $S_{\text{hard}}$ ($120$) | $80.00\% \to 77.50\%$ | $-2.50\%$ $[-12.50, +7.50]$ | $81.67\% \to 90.83\%$ | **$+9.17\%$ $[+0.83, +17.50]$** | $+13.33\%$ $[+5.83, +21.67]$ |
| `s102` | $S_{\text{hard,multi}}$ ($97$) | $78.35\% \to 77.32\%$ | $-1.03\%$ $[-12.37, +10.31]$ | $82.47\% \to 90.72\%$ | $+8.25\%$ $[-1.03, +17.53]$ | $+13.40\%$ $[+5.15, +22.68]$ |
| `s102` | $S_{\text{short}}$ ($80$) | $95.00\% \to 72.50\%$ | $-22.50\%$ $[-32.50, -12.50]$ | $95.00\% \to 72.50\%$ | $-22.50\%$ $[-32.50, -13.75]$ | $+0.00\%$ $[-7.50, +7.50]$ |
| `s103` | All ($200$) | $87.50\% \to 85.50\%$ | $-2.00\%$ $[-8.50, +4.50]$ | $88.50\% \to 90.50\%$ | $+2.00\%$ $[-3.50, +7.50]$ | $+5.00\%$ $[-0.50, +10.50]$ |
| `s103` | $S_{\text{hard}}$ ($126$) | $82.54\% \to 85.71\%$ | $+3.17\%$ $[-5.56, +11.90]$ | $84.13\% \to 92.86\%$ | **$+8.73\%$ $[+1.59, +15.87]$** | $+7.14\%$ $[+0.00, +14.29]$ |
| `s103` | $S_{\text{hard,multi}}$ ($98$) | $81.63\% \to 81.63\%$ | $+0.00\%$ $[-10.20, +10.20]$ | $82.65\% \to 91.84\%$ | **$+9.18\%$ $[+1.02, +17.35]$** | $+10.20\%$ $[+1.02, +19.39]$ |
| `s103` | $S_{\text{short}}$ ($74$) | $95.95\% \to 85.14\%$ | $-10.81\%$ $[-18.92, -2.70]$ | $95.95\% \to 86.49\%$ | $-9.46\%$ $[-17.57, -1.35]$ | $+1.35\%$ $[-6.76, +9.46]$ |
| `s104` | All ($200$) | $87.00\% \to 71.00\%$ | $-16.00\%$ $[-23.00, -9.00]$ | $87.50\% \to 80.50\%$ | $-7.00\%$ $[-12.50, -1.50]$ | $+9.50\%$ $[+4.00, +15.00]$ |
| `s104` | $S_{\text{hard}}$ ($127$) | $83.46\% \to 55.12\%$ | $-28.35\%$ $[-38.58, -18.11]$ | $83.46\% \to 70.08\%$ | $-13.39\%$ $[-21.26, -5.51]$ | **$+14.96\%$ $[+7.09, +23.62]$** |
| `s104` | $S_{\text{hard,multi}}$ ($103$) | $82.52\% \to 49.51\%$ | $-33.01\%$ $[-44.66, -21.36]$ | $82.52\% \to 66.99\%$ | $-15.53\%$ $[-25.24, -5.83]$ | **$+17.48\%$ $[+8.74, +26.21]$** |
| `s104` | $S_{\text{short}}$ ($73$) | $93.15\% \to 98.63\%$ | $+5.48\%$ $[+1.37, +10.96]$ | $94.52\% \to 98.63\%$ | $+4.11\%$ $[-1.37, +10.96]$ | $+0.00\%$ $[-4.11, +4.11]$ |

Two conclusions follow cleanly from Table 1:
1. **Horizon clipping is universal on $S_{\text{hard}}$:** Lifting the cap to $2048$ tokens ($\text{trunc}=1.06\text{--}3.66\%$) recovers $19/38$ ($50.0\%$, `s102`), $17/23$ ($73.9\%$, `s103`), and $19/45$ ($42.2\%$, `s104`) prompts lost at $1\times$, adding $+7.14$ to $+14.96\text{ pp}$ on $S_{\text{hard}}$ ($+10.20$ to $+17.48\text{ pp}$ on $S_{\text{hard,multi}}$).
2. **Net cross-stage transfer is seed-dependent:** On `s102` and `s103`, $\text{ST3}_{2\times}$ achieves statistically significant positive transfer on $S_{\text{hard}}$ ($+9.17\%$ and $+8.73\%$, CIs strictly positive) while depressing $S_{\text{short}}$. On `s104`, prior stages instead elevated $S_{\text{short}}$ ($98.63\%$ $\text{pass@16}$, $\Delta\text{avg@16}=+16.87\%$ at $2\times$) and shifted $S_{\text{hard}}$ `swap_err` from $34.6\%$ (Base) to $50.1\%$ ($\text{ST3}_{1\times}$), leaving a $-13.39\%$ net $S_{\text{hard}}$ deficit even at $2\times$.

---

## 5. Stage-4 Dissection: Horizon-Selection Dynamics and Persistent Coverage Loss

### 5.1 Within-Group Covariance and Normalized Signed Token Mass
With centered advantages $A_i = R_i - \bar{R}$, $\sum_{i=1}^G A_i L_i = G \cdot \mathrm{Cov}_{\text{group}}(R, L)$. Because pooled wrong-minus-correct length differences can suffer from Simpson's paradox, we measure actual within-group $\mathrm{Cov}_{\text{group}}(R, L)$ and the per-group normalized signed token-mass diagnostic

$$
M_{\text{norm}} = \frac{1}{G} \sum_{i=1}^G \frac{A_i L_i}{h_i}
$$

directly over non-uniform prompt groups (matching `within_group_metrics` in `src/train_phase2.py`, which omits the constant batch factor $BG = 96$ from $Z_i = B G h_i$). Note that $M_{\text{norm}}$ is a group-level structural diagnostic rather than a closed-form derivation of the policy-gradient update to expected length (which additionally depends on per-token score vectors, PPO clipping, and ActGRA/Adam preconditioning); likewise, forcing $M_{\text{norm}} = 0$ via equal-trajectory weighting proves cancellation of this scalar coefficient sum, not cancellation of length-changing gradients.

At $\text{ST3}_{1\times}$, within-group $\mathrm{Cov}_{\text{group}}(R, L)$ is negative on **$71.4\%$** of mixed prompts on `s102` (mean $-14.4$ tokens) and **$76.7\%$** on `s103` (mean $-12.1$ tokens), and on **$70\text{--}91\%$** of mixed prompts during `s104` Stage-4 rounds 1–8 (mean $-19.1$ to $-60.0$ tokens). Under `DZ-HC + MTA`, masking truncated wrong rollouts ($A_i < 0$) to $0$ while leaving positive rollouts untouched flips $M_{\text{norm}}$ strongly **positive** ($+0.0349$ on `s102`, $+0.0357$ on `s103`, and **$+0.0833$ to $+0.1218$** in rounds 1–6 of `s104` Stage 4).

### 5.2 Three-Seed Stage-4 Comparison (Matched $k=4$, $1024$-Token Protocol)
Table 2 reports matched $k=4$ ($1024$-token) Stage-3 initial baselines and Stage-4 outcomes across all three seeds. Here `det(0+4)` denotes the fraction of $S_{\text{hard}}$ prompts whose $4$ sampled rollouts are deterministic ($0/4$ or $4/4$ correct), measuring loss of within-prompt stochastic diversity. On `s104`, `True Dr. GRPO (r1)` and `(r2)` are two independent stochastic repetitions with identical hyperparameters and the same Stage-3 checkpoint, differing only in rollout sampling realization; their divergent outcomes ($16.54\%$ vs. $33.07\%$ $S_{\text{hard}}$ $\text{pass@4}$) highlight high run-to-run variance on this seed.

| Seed | Stage-4 Arm | `CCR` $\text{avg@4} / \text{pass@4}$ | $S_{\text{short}}$ $\text{avg@4}$ | $S_{\text{hard}}$ $\text{avg@4} / \text{pass@4}$ | $S_{\text{hard}}$ `det(0+4)` | `CCR` len / tr | 5-Task $\text{avg@4} / \text{pass@4}$ |
|---:|---|---:|---:|---:|---:|---:|---:|
| `s102` | *Stage 3 Init* | $20.00\% / 42.50\%$ | $26.25\%$ | $15.83\% / 43.33\%$ | $59.2\%$ | $653.1 / 22.2\%$ | $47.73\% / 64.40\%$ |
| `s102` | `DZ-HC` | $36.88\% / 53.00\%$ | $77.81\%$ | $9.58\% / 25.00\%$ | $75.8\%$ | $625.7 / 8.2\%$ | $52.92\% / 65.60\%$ |
| `s102` | `DZ-HC + TMB` | $32.38\% / 49.00\%$ | $59.06\%$ | $14.58\% / 28.33\%$ | $75.8\%$ | $80.5 / 0.2\%$ | $42.73\% / 56.80\%$ |
| `s102` | **`DZ-HC + MTA`** | **$45.62\% / 65.50\%$** | $82.50\%$ | **$21.04\% / 49.17\%$** | $53.3\%$ | $351.5 / 0.5\%$ | $50.72\% / 66.20\%$ |
| `s102` | `PosRFT + MTA` | $36.62\% / 76.00\%$ | $45.00\%$ | **$31.04\% / 72.50\%$** | $34.2\%$ | $461.6 / 0.6\%$ | $50.32\% / 69.60\%$ |
| `s103` | *Stage 3 Init* | $20.75\% / 45.00\%$ | $24.66\%$ | $18.45\% / 45.24\%$ | $56.3\%$ | $757.3 / 32.8\%$ | $46.92\% / 65.20\%$ |
| `s103` | `DZ-HC` | $40.12\% / 56.00\%$ | $82.43\%$ | $15.28\% / 34.13\%$ | $69.8\%$ | $481.5 / 9.9\%$ | $45.55\% / 59.70\%$ |
| `s103` | **`DZ-HC + MTA`** | **$45.50\% / 72.00\%$** | $80.41\%$ | **$25.00\% / 55.56\%$** | $48.4\%$ | $498.2 / 8.4\%$ | $48.48\% / 67.20\%$ |
| `s103` | `PosRFT + MTA` | $39.50\% / 51.00\%$ | $81.76\%$ | $14.68\% / 27.78\%$ | $74.6\%$ | $328.8 / 1.2\%$ | $50.40\% / 65.00\%$ |
| `s104` | *Stage 3 Init* | $26.12\% / 49.00\%$ | $53.08\%$ | $10.63\% / 30.71\%$ | $69.3\%$ | $716.7 / 27.5\%$ | $44.65\% / 63.20\%$ |
| `s104` | `DZ-HC` | *Aborted ($31/40$)* | — | — | — | $91.6 / 0.0\%$ | — |
| `s104` | True Dr. GRPO (r1) | $37.38\% / 43.00\%$ | $88.01\%$ | $8.27\% / 16.54\%$ | $87.4\%$ | $182.7 / 1.0\%$ | $41.40\% / 53.10\%$ |
| `s104` | True Dr. GRPO (r2) | $41.12\% / 54.50\%$ | $83.90\%$ | $16.54\% / 33.07\%$ | $70.1\%$ | $379.4 / 0.0\%$ | $45.32\% / 60.40\%$ |
| `s104` | `DZ-HC + MTA` | $33.38\% / 38.00\%$ | $82.53\%$ | $5.12\% / 8.66\%$ | $92.9\%$ | $506.4 / 11.8\%$ | $40.70\% / 57.40\%$ |
| `s104` | `EqTraj+Damp` (expl.) | $36.38\% / 49.50\%$ | $83.56\%$ | $9.25\% / 25.20\%$ | $75.6\%$ | $530.3 / 5.0\%$ | $40.75\% / 59.60\%$ |

Paired $k=4$ $95\%$ CIs on $S_{\text{hard}}$:
- `s102` `MTA` $-$ `DZ-HC`: $\Delta\text{avg@4}=+11.46\%$ $[+6.67, +16.46]$, $\Delta\text{pass@4}=+24.17\%$ $[+14.17, +34.17]$.
- `s103` `MTA` $-$ `DZ-HC`: $\Delta\text{avg@4}=+9.72\%$ $[+4.96, +14.88]$, $\Delta\text{pass@4}=+21.43\%$ $[+11.11, +31.75]$.
- `s104` `MTA` $-$ `ST3`: $\Delta\text{avg@4}=-5.51\%$ $[-9.25, -1.77]$, $\Delta\text{pass@4}=-22.05\%$ $[-30.71, -14.17]$.
- `s104` `EqTraj+Damp` $-$ `MTA`: $\Delta\text{avg@4}=+4.13\%$ $[+1.57, +6.69]$, $\Delta\text{pass@4}=+16.54\%$ $[+10.24, +23.62]$.

### 5.3 Matched $1\times$/$2\times$ $\text{pass@16}$ Evidence of Persistent Coverage Loss (`s104`)
Table 3 compares `ST3` against `s104` Stage-4 checkpoints under identical $N=200 \times 16$ $1\times$ and $2\times$ protocols, showing that Stage-4 coverage loss under `DZ-HC + MTA` persists when the evaluation cap is doubled to $2048$ tokens.

| Checkpoint (`s104`) | $1\times$ All $\text{avg@16} / \text{pass@16}$ | $1\times$ $S_{\text{hard}}$ $\text{avg@16} / \text{pass@16}$ | $2\times$ $S_{\text{hard}}$ $\text{avg@16} / \text{pass@16}$ | $2\times - 1\times$ $S_{\text{hard}}$ [95% CI] | $S_{\text{hard}}$ `swap_err` ($1\times / 2\times$) |
|---|---:|---:|---:|---:|---:|
| Base | $28.06\% / 87.00\%$ | $16.63\% / 83.46\%$ | $17.03\% / 83.46\%$ | $+0.00\%$ $[-6.30, +6.30]$ | $34.6\% / 33.4\%$ |
| Stage 3 (`ST3`) | $25.62\% / 71.00\%$ | $10.53\% / 55.12\%$ | $15.01\% / 70.08\%$ | $+14.96\%$ $[+7.09, +23.62]$ | $50.1\% / 49.4\%$ |
| `DZ-HC + MTA` | $34.25\% / 41.00\%$ | $6.45\% / 13.39\%$ | $6.59\% / 14.96\%$ | $+1.57\%$ $[-1.57, +4.72]$ | **$76.2\% / 75.4\%$** |
| True Dr. GRPO (r2) | $40.97\% / 61.00\%$ | $15.70\% / 44.09\%$ | $15.70\% / 44.09\%$ | $+0.00\%$ $[-7.87, +7.87]$ | $55.1\% / 55.1\%$ |
| `EqTraj+Damp` (expl.) | $37.94\% / 65.00\%$ | $10.48\% / 47.24\%$ | $11.17\% / 48.82\%$ | $+1.57\%$ $[-4.72, +8.66]$ | $58.7\% / 57.4\%$ |

Key paired $2\times$ $\text{pass@16}$ contrasts on `s104` $S_{\text{hard}}$:
- $\text{MTA}_{2\times} - \text{ST3}_{2\times}$: **$-55.12\%$ $[-63.78, -46.46]$** ($S_{\text{hard,multi}}$: $-53.40\%$ $[-63.11, -43.69]$), with `swap_err` rising to $76.2\%$ ($1{,}210/1{,}588$) at $1\times$ and $75.4\%$ ($1{,}269/1{,}683$) at $2\times$ (vs. $33.4\text{--}34.6\%$ at Base and $49.4\text{--}50.1\%$ at Stage 3). Note that `MTA` retains $10.58\%$ truncation on $S_{\text{hard}}$ even at $2048$ tokens (vs. $19.24\%$ at $1024$), so remaining horizon effects are reduced but not fully eliminated.
- $\text{TDR2}_{2\times} - \text{ST3}_{2\times}$: $-25.98\%$ $[-36.22, -15.75]$ (`TDR1` at $k=4$ dropped further to $16.54\%$ $\text{pass@4}$ with `swap_err` $=72.6\%$ [$334/460$]).
- $\text{EqTraj+Damp}_{2\times} - \text{MTA}_{2\times}$: **$+33.86\%$ $[+24.41, +43.31]$** ($1\times$: $+33.86\%$ $[+25.20, +42.52]$; All $\text{pass@16}$ at $2\times$: $+25.00\%$ $[+18.50, +31.50]$).
- $\text{EqTraj+Damp}_{2\times} - \text{TDR2}_{2\times}$: $+4.72\%$ $[-4.72, +14.17]$ on $S_{\text{hard}}$ $\text{pass@16}$, while $S_{\text{hard}}$ $\text{avg@16}$ is lower by $-4.53\%$ $[-8.02, -1.18]$ ($11.17\%$ vs. $15.70\%$). Thus `EqTraj+Damp` avoids `MTA`'s catastrophic coverage collapse on `s104` but does not establish a statistically significant advantage over its closer constant-normalizer parent `True Dr. GRPO (r2)` on this single seed.

### 5.4 Round-by-Round Trajectory on `s104`
Table 4 gives the exact round-by-round sequence of mean response length, truncation rate, $M_{\text{norm}}$, and $S_{\text{hard}}$ harvest ($H_{\text{hard}}$) across identical prompt batches on `s104`.

| Round | `DZ-HC` len / tr / $M_{\text{norm}}$ / $H_{\text{hard}}$ | True Dr. GRPO (r2) len / tr / $M_{\text{norm}}$ / $H_{\text{hard}}$ | `DZ-HC + MTA` len / tr / $M_{\text{norm}}$ / $H_{\text{hard}}$ | `EqTraj+Damp` len / tr / $M_{\text{norm}}$ / $H_{\text{hard}}$ |
|---:|---:|---:|---:|---:|
| $1$ | $694.2 / 25.0\% / +0.0038 / 4/8$ | $694.2 / 25.0\% / -0.0186 / 4/8$ | $694.2 / 25.0\% / +0.0833 / 4/8$ | $694.2 / 25.0\% / 0.0000 / 4/8$ |
| $2$ | $793.0 / 41.7\% / -0.0071 / 3/10$ | $706.1 / 28.1\% / -0.0285 / 5/10$ | $834.2 / 49.0\% / +0.1091 / 4/10$ | $758.4 / 31.2\% / 0.0000 / 4/10$ |
| $3$ | $814.6 / 42.7\% / -0.0037 / 3/12$ | $567.4 / 4.2\% / -0.0073 / 4/12$ | $857.2 / 54.2\% / +0.0386 / 2/12$ | $736.2 / 21.9\% / 0.0000 / \mathbf{9/12}$ |
| $5$ | $831.3 / 41.7\% / +0.0090 / 6/12$ | $418.6 / 0.0\% / -0.0044 / 7/12$ | $889.3 / 58.3\% / +0.0858 / 3/12$ | $643.0 / 17.7\% / 0.0000 / 5/12$ |
| $6$ | $796.2 / 44.8\% / -0.0167 / 2/8$ | $345.6 / 0.0\% / -0.0170 / 1/8$ | $822.8 / 44.8\% / +0.1218 / 4/8$ | $631.6 / 6.2\% / 0.0000 / 3/8$ |
| $8$ | $550.8 / 18.8\% / -0.0294 / 3/11$ | $295.9 / 0.0\% / +0.0015 / 6/11$ | $578.9 / 17.7\% / +0.0003 / 2/11$ | $506.9 / 6.2\% / 0.0000 / 4/11$ |
| $10$ | $360.4 / 2.1\% / +0.0244 / 3/12$ | $295.4 / 0.0\% / -0.0123 / 3/12$ | $580.6 / 10.4\% / +0.0365 / 3/12$ | $476.0 / 5.2\% / 0.0000 / 3/12$ |
| Final | $91.6 / 0.0\%$ (r50, st31) | $342.5 / 0.0\%$ (r41, st40) | $461.4 / 5.2\%$ (r40, st40) | $487.6 / 2.1\%$ (r40, st40) |

Across rounds 1–10 on `s104`, `DZ-HC + MTA` experiences a length surge to $889.3$ tokens ($58.3\%$ truncation) and low $S_{\text{hard}}$ harvest (**$27.5\%$, $28/102$**) vs. **$86.2\%$ ($50/58$)** on $S_{\text{short}}$ ($3.1\times$ gap), whereas `EqTraj+Damp` holds $M_{\text{norm}} = 0$ identically and achieves the highest rounds 1–10 $S_{\text{hard}}$ harvest (**$45.1\%$, $46/102$**; $S_{\text{hard,multi}}$: $37.7\%$). Similarly, under `PosRFT` (no negative-advantage loss terms), `s102` preserved $S_{\text{hard}}$ coverage ($\text{pass@4}=72.50\%$) where $\text{ST3}_{1\times}$ empirical harvest rates $\mathbb{E}[1-(1-p_m)^6]$ were balanced (`rot1=T`: $46.7\%$ vs. $S_{\text{hard,multi}}$: $45.1\%$, $1.04\times$), whereas `s103` collapsed ($27.78\%$) where `rot1=T` ($67.5\%$) out-harvested $S_{\text{hard,multi}}$ ($42.9\%$) by $1.57\times$.

---

## 6. Scope, Limitations, and Reproducibility

This study is explicitly scoped to exploratory mechanistic dissection on `unused_train` ($N=200$ prompts/task) on `Qwen/Qwen3-4B` under PocketRL + ActGRA; held-out `split.test` remains untouched, and Stage-4 averages are not directly comparable to full five-stage `split.test` finals. Our `EqTraj+Damp` run is an exploratory bundled intervention on a single Stage-4 seed (`s104`) without separate weighting-only vs. damping-only ablations; it still loses $-21.26\%$ $[-29.92, -12.60]$ on `s104` $S_{\text{hard}}$ $\text{pass@16}$ relative to $\text{ST3}_{2\times}$ and exhibits mild `GC` length drift ($853.6 \to 914.0$ tokens). Full multi-seed 5-stage validation across both task orders is required before any claim of a general continual-RLVR method.

**Reproducibility:** The attached `supplement_v3.zip` ($52$ files, $410\text{ KB}$ compressed, $1.71\text{ MB}$ expanded) contains:
- `reproduce_tables.py`: a zero-dependency Python 3 script that independently recomputes Tables 1–4, all paired prompt-level $95\%$ bootstrap CIs, `swap_err`, `length_stop`/`format_trunc` decompositions, and rounds 1–10 harvest rates directly from the retained CSV/JSON files.
- `eval_rollouts/*.csv` ($32$ files): complete prompt-and-sample-level evaluation records (`prompt_idx`, `sample_idx`, `correct`, `truncated`, `length_stop`, `format_trunc`, `response_len`, `extracted_answer`) for all Base, Stage-3, and Stage-4 $k=4$ and $k=16$ ($1\times$/$2\times$) evaluations.
- `metadata/{s102,s103,s104}_ccr_prompts.csv`: prompt-level `swap_ok`, `rot1`, `answer`, and `swap_pred` labels.
- `stage_evals.json`, `settings_and_manifests.json`, `train_logs/*.csv`: 5-task stage summaries, exact hyperparameters and `unused_train` index manifests, and round-by-round `s104` training logs.
- `code/src/*.py` ($7$ files): all local trainer, evaluator, diagnostic, and probe modules (`train_phase2.py`, `horizon_diag.py`, `diag_utils.py`, `sd_actgra.py`, `stage4_probe.py`, `eval_phase2.py`, `data_phase2.py`), verified to import cleanly against the public starter and patched PocketRL.

---

## References

[1] Z. Liu et al., "Understanding R1-Zero-Like Training: A Critical Perspective," 2025. https://arxiv.org/abs/2503.20783
[2] Q. Yu et al., "DAPO: An Open-Source LLM Reinforcement Learning System at Scale," 2025, §3.4. https://arxiv.org/abs/2503.14476
[3] E. Greensmith, P. L. Bartlett, and J. Baxter, "Variance Reduction Techniques for Gradient Estimates in Reinforcement Learning," *JMLR*, 2004.
[4] L. Luo et al., "Beyond Forgetting: Diagnosing and Harnessing Shared Reasoning in Continual RLVR," 2026, version 3. https://arxiv.org/abs/2608.18574v3
[5] J. Shen et al., "Endogenous Forgetting in RL Post-Training," 2026, §§3–3.2. https://arxiv.org/abs/2611.35529
