# Short-Bridge Privileged Self-Distillation on Qwen2.5-Math-7B: Local Continuation Surprisal, Answer-Conditioned Trace Adjudication, Calibrated Temperature Crossover, and Recipe Comparison

## 1. Introduction

Reinforcement learning with verifiable rewards (RLVR) substantially improves mathematical reasoning on `Qwen2.5-Math-7B`, yet already-trained policies retain persistent wrong-answer clusters where independent draws collapse onto the same incorrect answer despite nonzero pass coverage on nearby problems [1, 2, 3]. Prior `7B` studies document high cross-checkpoint wrong-answer similarity across same-ancestor RLVR updates ($R_{\mathrm{coll}} \in [0.931, 1.040]$) [3] and a correlated-prior ceiling for passive repeated self-verification [2].

Privileged and on-policy self-distillation (OPSD) [4, 5] motivate a natural hypothesis: condition the same model on privileged solution information (`PI`) to provide dense token-level supervision inside failed trajectories without external teachers or tool execution. Prior work already analyzes privileged-information leakage, self-distillation instability, and reward-anchored updates [5], and separates conditional hint assistance, temperature-like shifts, and unprivileged transfer at `0.6B`–`1.5B` scale [6, 7, 8, 9]. Starting from an already-trained tool-free `Qwen/Qwen2.5-Math-7B` RLVR checkpoint under `r/math_rlvr` Statement v7 [1] (zero external tools during reasoning, answer extraction, canonicalization, or voting; zero external or larger models), we ask three narrower empirical questions across five prospectively staged experiments on development (`dev559`, $N=559$) and five-benchmark out-of-distribution (`unused_full`, $N=1{,}045$) panels while keeping `MATH-500` strictly quarantined:

1. Which short ($16$-token) mid-derivation privileged continuations raise unprivileged completion accuracy, and what actually happens inside answer-conditioned traces on zero-success (`0/16`) problems?
2. Does the behavioral effect of unanchored bridge cross-entropy reduce to scalar entropy heating, or does it reflect non-isotropic distributional shift under demonstrably independent cross-policy sampling?
3. How does an unanchored bridge recipe compare against a combined stabilized recipe adding bounded reference-KL anchoring, active-token PPO normalization, frontier-only bridge filtering, and higher bridge weight?

Our study yields four bounded empirical findings:

1. **Mid-Surprisal Grafting Lift and Signed-Pivot Reconciliation (§3):** Across $828$ non-leaking $16$-token mid-derivation grafts on $120$ hard training problems, the Gate-0 selector admitted $|\delta_t| \ge 1.5$ ($716$ negative pivots $\delta_t \le -1.5$ using teacher-greedy replacement matching training, plus $112$ positive pivots $\delta_t \ge +1.5$ reinforcing the original token). Restricting strictly to the $716$ negative pivots yields $+9.28$ to $+14.81$ percentage points (pp) overall lift in $s_t \in [0.5, 3.0)$ ($+13.19$ to $+27.50$ pp on own-verified frontier traces, where $100\%$ of $s_t \ge 0.5$ events were negative pivots) versus $+1.58$ pp for $s_t < 0.5$, whereas the $112$ positive pivots ($109$ in $s_t < 0.5$) show $-2.98$ pp lift. Only $n=5$ events fall in $s_t \ge 3.0$ (all $0/4$ solves), and placebo/wrong controls occupy primarily $s_t < 0.5$ rather than providing matched mid-surprisal controls.
2. **Prefix Reachability and Strict-Precedence 44-Trace Adjudication (§4):** On $60$ zero-success training problems, answer-only conditioning (`PI-Ans`) solved $53/60$ ($88.33\%$ `Pass@4`), of which $44/60$ met our clean $\le 1{,}100$-token prefix-eligibility filter (`9` solved items exceeded `1,100` tokens). Unprivileged completion from those $44$ prefixes stayed flat through $50\%$ prefix depth ($0.60\%$ `Avg@4`), whereas $60$ own-solution frontier prefixes rose $+26.36$ pp ($39.55\%$ `Avg@4`). Applying a single strict whole-trace precedence rule alongside orthogonal code-validity flags across all $44$ uncut traces identifies **$36/44$ ($81.8\%$)** traces with observable mathematical errors or contradictions ($19$ terminal overwrites, $11$ false prose math claims, $3$ defective/broken code blocks, and $3$ valid-code traces containing explicit prose errors) and **$2/44$ ($4.5\%$)** unsupported leaps, while keeping **$4/44$ ($9.1\%$)** clean valid-algorithm traces without observed execution **epistemically ambiguous** (orthogonally, $7/10$ code scripts are valid on post-hoc execution vs. $3/10$ defective/broken) alongside **$2/44$ ($4.5\%$)** coherent prose derivations.
3. **Common-Prefix Drift and Sampling-Independent Crossover (§5–§6):** Unanchored bridge training (Recipe A) induced strong fixed-prefix distributional drift (`KL = 0.05212` vs. `0.00065` control) and elevated ancestor-text NLL even after temperature calibration. In a calibrated $2\times 2$ temperature crossover, Recipe A outperformed scalar-temperature matching on `dev559` false crystals and on `unused_full` wrong-answer similarity. Auditing evaluator seeds revealed substantial Common Random Numbers (CRN) diagonal coupling between intervention arms sharing per-draw seeds (`p_diag - p_off = +0.1008` on `unused_full`), but negligible coupling against the ancestor (`|p_diag - p_off| <= 0.0045` on `unused_full`); strictly independent off-diagonal ($i \ne j$) collision ratios confirm every `unused_full` contrast ($\Delta R_{\mathrm{coll}}^{\mathrm{off}} = -0.0304, p = 0.0092$ cooled; $-0.0293, p = 0.0218$ hot), whereas `dev559` paired $\Delta R_{\mathrm{coll}}^{\mathrm{off}}$ is inconclusive.
4. **Comparison of Two Combined Recipes (§7):** Changing four coupled training choices together in Recipe B (bounded quadratic $k_2$ reference-KL after a Schulman-$k_3$ X-ray hit gradient spikes of $3.24$, active-token PPO, frontier-only bridges, and bridge weight $0.008$) reduced fixed-prefix KL $31.8\times$ to $0.00164$ with flat ancestor-text NLL and reached $50.14\%$ native-$T=1.0$ `unused_full Maj@16` ($+1.05$ pp vs. matched control, $p = 0.193$, inconclusive), but forfeited Recipe A's `dev559` false-crystal gains and returned off-diagonal $R_{\mathrm{coll}}^{\mathrm{off}}$ to $1.0096\text{--}1.0224$. Because Recipe B failed three of five prospective expansion criteria, `MATH-500` remains sealed.

---

## 2. Experimental Protocol, Training Methods, and Statistical Framework

### 2.1 Base Ancestor, Operational Definitions, and Quarantine

All experiments start from the same `Qwen/Qwen2.5-Math-7B` RLVR ancestor checkpoint `ra_ctrl_step50`, which inherits **$550$ cumulative RLVR updates** from public `Qwen/Qwen2.5-Math-7B` (native $4{,}096$-token context window, zero external tools, zero external or larger models): $400$ PocketRL [10] `paper-7b` `Dr.GRPO` foundation updates (`pure_rl_step400`), followed by $100$ `DAPO + DZ-Neg + NoFab` updates (`dapo_dzneg_step100`, documented in `math_rlvr_53` v1 [2]), followed by $50$ `ra_ctrl_step50` continuation updates on quarantined `ra_dapo75_pt25_7b_train_s42.jsonl` (`data/external_artifacts_manifest.json`). Our new $24$-wave ($48$-update) Recipe A and Recipe B branches therefore reach **$598$ cumulative updates**.

We define our operational terms upfront:
- **Answer-verified trace vs. mathematically valid derivation:** A trace is *answer-verified* if it finishes (`finish_reason == "stop"`), contains no fabricated execution-output blocks (`NoFab`, [13]), and its extracted final `\boxed{\cdot}` answer matches ground truth under the programmatic grader. Answer verification alone does not certify step-level mathematical validity (§4).
- **False crystal (`FC`):** A question whose baseline (`ra_ctrl_step50`) evaluation over $K=16$ draws contains at least $m_{\mathrm{wrong}} \ge 4$ clean (finished, non-fabricated) draws sharing the same modal canonicalized wrong answer ($\ge 25\%$ modal wrong mass), yielding $69$ false crystals in `dev559` (`69`-FC) and $421$ in `unused_full` (`421`-FC).
- **Cohort symbols:** Questions are stratified by baseline correct draws $k \in \{0,\dots,16\}$ out of $16$: `0/16` (`28` in `dev559`, `346` in `unused_full`), `FC_dead` ($k=0, m_{\mathrm{wrong}}\ge 4$), `FC_hard` ($k\in\{1,2,3\}, m_{\mathrm{wrong}}\ge 4$), `FC_solv` ($k\in\{4..7\}, m_{\mathrm{wrong}}\ge 4$), `k=4–7` (all items with $k\in\{4..7\}$), `9–15/16`, `12–16/16`, and `16/16` crystals. `P_0` denotes our fixed common-prefix logit-audit panel ($120$ quarantined questions $\times 2$ format-clean baseline traces $\times 16$ interior positions $= 3{,}840$ positions).
- **Statement v7 compliance & quarantine:** Zero external tools run during reasoning, answer extraction, canonicalization, or voting; programmatic grading is used solely for RLVR training rewards and post-hoc evaluation accuracy (and in §4, independent post-hoc verification of archived Python snippets is strictly offline trace analysis, never tool use during reasoning). Training uses rows `[800:1600]` of `ra_dapo75_pt25_7b_train_s42.jsonl` ($4{,}000$ rows); development evaluation uses `dev559` (`math_dev559_fit1096.jsonl`, Levels 1–5, $N=559$) and five-benchmark OOD `unused_full` (`paper-eval-unused-fit1096.jsonl`, $N=1{,}045$: OlympiadBench $673$, Minerva $272$, AMC23 $40$, AIME24 $30$, AIME25 $30$). Normalized 20-hex-character SHA-256 prompt fingerprints verify **`0` overlap between sealed `paper-math500.jsonl` ($500$ fingerprints imported from our frozen holdout inventory without opening any `MATH-500` text) and all four unsealed inventories** (`train_4000`, `dev559`, `unused_full`, `gate0_cohort_120`), and **`0` pairwise overlap across `train_4000`, `dev559`, and `unused_full`** (while `gate0_cohort_120` is an intentional $120$-item subset of `train_4000`).

### 2.2 Complete Training Objectives, Bridge Selection, and Recipe Specifications

All four full 24-wave training runs (`48` optimizer updates over rows `[800:1600]`, $32$ prompts/wave, $16$ prompts/mini-batch, $G=8$ rollouts/prompt, `max_new_tokens = 2048`, `temperature = 1.0`, `top_p = 1.0`, `ppo_epochs = 1`, `seed = 42`) attach identical **rank-32 LoRA adapters** (`lora_r = 32`, `lora_alpha = 64`, dropout $0$) to all seven linear projections (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, $196$ modules across $28$ layers), optimized with AdamW (`lr = 2e-5`, global gradient-norm clip `1.0`).

1. **Outcome Rewards and Group Advantages (`Dr.GRPO + DZ-Neg + NoFab`):** For each rollout $y_i$ in a prompt group of size $G=8$, reward $r_i \in \{0, 1\}$ is $1$ iff `finish_reason == "stop"`, `has_fabricated_output(y_i)` is false, and the boxed answer grades correct. Scalar group advantages $A_i$ are:
   $$A_i = \begin{cases} 0 & \text{if } y_i \text{ is truncated (`length`) or } \sum_{j=1}^G r_j = G, \\ r_i - \frac{1}{G}\sum_{j=1}^G r_j & \text{if } 0 < \sum_{j=1}^G r_j < G, \\ -0.50 & \text{if } \sum_{j=1}^G r_j = 0 \text{ and `fab\_out`}(y_i) \text{ is true}, \\ -0.10 & \text{if } \sum_{j=1}^G r_j = 0, \text{ not `fab\_out`, and canonical answer occurs } \ge 2 \text{ times in group}, \\ 0 & \text{otherwise.} \end{cases}$$
   Every token $t \in \{1,\dots,|y_i|\}$ initially inherits $A_{i,t} = A_i$. Active rollouts $\mathcal{A}_b$ in mini-batch $b$ are those with at least one nonzero $A_{i,t}$.

2. **Dual-Clip PPO Objective and Normalization:** Writing $\rho_{i,t}(\theta) = \frac{\pi_\theta(y_{i,t} \mid Q_i, y_{i,<t})}{\pi_{\theta_{\mathrm{old}}}(y_{i,t} \mid Q_i, y_{i,<t})}$, the per-token Dual-Clip surrogate [12] with $\epsilon_{\mathrm{low}}=0.20$, $\epsilon_{\mathrm{high}}=0.28$, $c=3.0$ is:
   $$\ell^{\mathrm{PPO}}_{i,t}(\theta) = \begin{cases} -\min\!\big(\rho_{i,t} A_{i,t},\, \operatorname{clip}(\rho_{i,t}, 1-\epsilon_{\mathrm{low}}, 1+\epsilon_{\mathrm{high}}) A_{i,t}\big) & \text{if } A_{i,t} \ge 0, \\ -\max\!\big(\min(\rho_{i,t} A_{i,t},\, \operatorname{clip}(\rho_{i,t}, 1-\epsilon_{\mathrm{low}}, 1+\epsilon_{\mathrm{high}}) A_{i,t}),\, c A_{i,t}\big) & \text{if } A_{i,t} < 0. \end{cases}$$
   Mini-batch PPO loss is $\mathcal{L}_{\mathrm{PPO}}(\theta) = \frac{1}{D_b}\sum_{i\in\mathcal{A}_b}\sum_{t=1}^{|y_i|} \ell^{\mathrm{PPO}}_{i,t}(\theta)$, where Recipe A uses a **fixed denominator** $D_{\mathrm{fixed}} = 2048 \times 128 = 262{,}144$ and Recipe B uses an **active-token denominator** $D_{\mathrm{active}} = \max\!\big(1024,\, \sum_{i\in\mathcal{A}_b} |y_i|\big)$ ($\approx 64{,}000$ tokens/mini-batch).

3. **Online Self-Teacher Bridge Selection, Masking, and Loss:** In bridge arms (`bp_cbsd`, `kl_bp_cbsd`), hard prompts are selected on each wave (Recipe A: $0 \le s \le 6$ verified successes out of $8$, using an own-verified clean median trace $\le 1100$ tokens as `PI-SelfTrace` when $s \ge 1$ and falling back to answer-only `PI-Ans` when $s=0$ or on context overflow; Recipe B: strictly `--frontier-only`, $1 \le s \le 6$ with `PI-SelfTrace` only, zero `PI-Ans` fallback). Up to $2$ clean median failed rollouts ($\le 1800$ tokens) per hard prompt are scored by the **current online LoRA-enabled policy** under unprivileged context $Q$ and privileged context $(Q, \mathrm{PI})$:
   $$\delta_t = \log \pi_{\theta}(y_t \mid Q, \mathrm{PI}, y_{<t}) - \log \pi_{\theta}(y_t \mid Q, y_{<t}).$$
   Up to $3$ negative pivot positions per rollout with $\delta_t \le -1.5$ and spacing $\ge 32$ tokens are ranked by most-negative $\delta_t$ (capped at $150$/wave). At each pivot $t$, the online self-teacher greedily decodes an $L=16$-token continuation $c_{\mathrm{teach}} = (a_0, c_1, \dots, c_{15})$ starting from $a_0 = \arg\max_v \pi_\theta(v \mid Q, \mathrm{PI}, y_{<t})$. Candidates are kept in $\mathcal{B}_b$ iff: (i) continuation surprisal $s_t = -\frac{1}{15}\sum_{m=1}^{15}\log \pi_\theta(c_m \mid Q, y_{<t}, a_0, c_{1:m-1}) \in [0.25, 3.0)$, (ii) zero literal or 16-token prefix-boundary answer leakage ($l_t = 0$), and (iii) relative position $t / |y_i| < 0.88$. Each kept bridge $j \in \mathcal{B}_b$ contributes a single-token negative pivot bonus $A_{i,t_j} \leftarrow A_{i,t_j} + 0.15\cdot \max(-5.0, \min(0, \delta_{t_j}))$ and an unprivileged mean forward cross-entropy grafting loss:
   $$\mathcal{L}_{\mathrm{bridge}}(\theta) = \frac{\lambda_{\mathrm{bridge}}}{\max(|\mathcal{B}_b|,\, 8)} \sum_{j \in \mathcal{B}_b} \left(-\frac{1}{L}\sum_{m=0}^{L-1} \log \pi_\theta(c_{j,m} \mid Q_j, y_{j,<t_j}, c_{j,<m})\right).$$

4. **Frozen-Ancestor Reference-KL Penalty (Recipe B):** Recipe B disables the LoRA adapters (`lora_disabled(model)`, zero extra model memory) to score the frozen ancestor $\pi_{\mathrm{ref}} = \pi_{\text{ra\_ctrl\_step50}}$ on all active rollout tokens and adds:
   $$\mathcal{L}_{\mathrm{KL}}^{(k_2)}(\theta) = \frac{\beta_{\mathrm{KL}}}{D_b}\sum_{i\in\mathcal{A}_b}\sum_{t=1}^{|y_i|} \frac{1}{2}\operatorname{clip}\!\big(\log \pi_{\mathrm{ref}}(y_{i,t} \mid Q_i, y_{i,<t}) - \log \pi_\theta(y_{i,t} \mid Q_i, y_{i,<t}),\, -5,\, 5\big)^2, \quad \beta_{\mathrm{KL}} = 0.20.$$
   The mini-batch objective is $\mathcal{L}(\theta) = \mathcal{L}_{\mathrm{PPO}}(\theta) + \mathcal{L}_{\mathrm{KL}}(\theta) + \mathcal{L}_{\mathrm{bridge}}(\theta)$.

*Table 1.* Intervention Summary Table comparing all training runs (`Qwen2.5-Math-7B` starting from `ra_ctrl_step50` at **$550$ inherited cumulative RLVR updates**, `lora_r=32, lora_alpha=64`, `[800:1600]`, `seed=42`; new $48$-update branches reach **$598$ cumulative updates**). Recipe B (`kl_bp_k2`) changes four design choices simultaneously relative to Recipe A (`bp_raw`); each bridge run is paired with its own matched 1-factor outcome control (`out_raw` for Recipe A; `out_k2` for Recipe B).

| Run (Recipe) | Waves / Upd. | PPO Norm | Bridge Policy | $\lambda_{\mathrm{bridge}}$ | Ref-KL Term | Bridges Kept (`zero` / `front.`) | Peak VRAM | Wall Time | Active PPO Tokens |
|---|---:|---|---|---:|---|---|---:|---:|---:|
| `out_raw` (Recipe A Ctrl) | 24 / 48 | Fixed ($262\text{k}$) | None | 0 | None | 0 | 18.27 GiB | 5,985 s (1.66 h) | — |
| `bp_raw` (Recipe A Bridge) | 24 / 48 | Fixed ($262\text{k}$) | `0–6/8` (`SelfTrace`+`PI-Ans`) | 0.002 | None | 520 (`37` / `483`) | 17.88 GiB | 7,661 s (2.13 h) | — |
| `k3_xray` (Diagnostic Only) | 5 / 10$^\ddagger$ | Active ($\ge 1024$) | Frontier `1–6/8` | 0.008 | $k_3$ ($\beta{=}0.04$, clamp 10) | 69 (`0` / `69`) | 17.12 GiB | 1,941 s (0.54 h) | 624,101 |
| `out_k2` (Recipe B Ctrl) | 24 / 48 | Active ($\ge 1024$) | None | 0 | $k_2$ ($\beta{=}0.20$, clamp 5) | 0 | 17.47 GiB | 8,628 s (2.40 h) | 3,058,184 |
| `kl_bp_k2` (Recipe B Bridge) | 24 / 48 | Active ($\ge 1024$) | Frontier `1–6/8` (`SelfTrace`) | 0.008 | $k_2$ ($\beta{=}0.20$, clamp 5) | 467 (`0` / `467`) | 17.58 GiB | 9,629 s (2.67 h) | 3,078,552 |

$^\ddagger$ The archived diagnostic log (`data/train_metrics_k3_xray.jsonl`) covers the first $5$ waves ($1{,}941$ s, $69$ bridges) through the Waves 4–5 gradient spikes; the raw workspace run also completed a 6th wave ($2{,}330$ s, $92$ bridges) before shutdown.

### 2.3 Evaluation Compute, Statistical Scope, Sampling Provenance, and Off-Diagonal ($i \ne j$) $R_{\mathrm{coll}}$

Every full-panel evaluation generates $K=16$ rollouts per question (`max_new_tokens = 2048`, `top_p = 1.0`, `seed = 42`, merged native-weight vLLM with `enforce_eager=True`). Headline single-answer accuracy uses canonical plurality voting (`Maj@16`, breaking ties deterministically by minimum character length then canonical string) and per-draw accuracy (`Avg@16`), with `Top-4 Oracle` and `Pass@16` diagnostic. Paired accuracy tests use two-sided exact question-level sign tests (`Avg@16`, `modal_wrong_rate`), exact McNemar tests (`Maj@16`, `Top-4`, `Pass@16`, $0/16$ unlocks), and $10{,}000$-resample paired question bootstrap 95% CIs (`seed = 42`). **Testing family and uncertainty scope:** Primary tests are the overall panel contrasts (`dev559` and `unused_full` `ALL`) and the five pre-registered Recipe B expansion-gate criteria (§7.3). All stratum-level and per-benchmark subgroup comparisons (`FC_dead`, `FC_hard`, `k=4–7`, `Minerva`, `9–15/16`, etc.) are **exploratory and unadjusted for multiple comparisons**. Moreover, question-level bootstrap CIs quantify question-sampling uncertainty **conditional on the fitted single-seed checkpoints** and do **not** measure training-seed variability. Table 2 reports realized evaluation tokens across all $179{,}648$ rollouts ($130{,}377{,}400$ tokens total; $111{,}819{,}985$ across the six newly evaluated intervention arms).

*Table 2.* Realized full-panel evaluation compute across all seven evaluated conditions (`K = 16`, `dev559` $N=559$ and `unused_full` $N=1{,}045$).

| Evaluated Condition | `dev559` Rollouts | `dev559` Gen. Tokens | `unused_full` Rollouts | `unused_full` Gen. Tokens | Combined Gen. Tokens |
|---|---:|---:|---:|---:|---:|
| `ra_ctrl_step50` (Base, $T=1.00$) | 8,944 | 4,669,029 | 16,720 | 13,888,386 | 18,557,415 |
| `out_raw@1.00` (Recipe A Ctrl) | 8,944 | 4,646,653 | 16,720 | 13,775,306 | 18,421,959 |
| `bp_raw@1.00` (Recipe A Bridge) | 8,944 | 4,794,787 | 16,720 | 13,926,286 | 18,721,073 |
| `bp_raw@0.6891` (Crossover Cool) | 8,944 | 4,751,424 | 16,720 | 14,368,114 | 19,119,538 |
| `out_raw@1.3815` (Crossover Hot) | 8,944 | 4,845,930 | 16,720 | 15,065,510 | 19,911,440 |
| `out_k2@1.00` (Recipe B Ctrl) | 8,944 | 4,589,146 | 16,720 | 13,223,219 | 17,812,365 |
| `kl_bp_k2@1.00` (Recipe B Bridge) | 8,944 | 4,588,828 | 16,720 | 13,244,782 | 17,833,610 |
| **Total (7 conditions)** | **62,608** | **32,885,797** | **117,040** | **97,491,603** | **130,377,400** |

*Note:* Token totals use saved `completion_tokens` counts for all six newly evaluated conditions (`111,819,985` tokens across `153,984` rollouts) and Qwen2.5-Math-7B CPU retokenization of the saved decoded text where earlier baseline rollout logs (`ra_ctrl_step50`, `18,557,415` tokens) omitted stored token-ID arrays.

**Collision ratio ($R_{\mathrm{coll}}$), sampling-seed provenance, and off-diagonal ($i \ne j$) sensitivity analysis:** For each question $q$ in an intersection subset $S_{\mathrm{matched}}$ requiring $n_m \ge 2$ clean canonicalized wrong draws (index sets $I_A, I_B \subseteq \{0,\dots,15\}$) in the ancestor and every compared arm, per-question within-arm U-statistics are $p_{\mathrm{same},A}(q) = \frac{\sum_{u<v \in I_A} \mathbb{I}[a_A(u)=a_A(v)]}{\binom{n_A}{2}}$ (and analogously $p_{\mathrm{same},B}(q)$), and the standard all-pairs cross-collision estimator is $p_{\mathrm{cross}}(q) = \frac{1}{n_A n_B}\sum_{i\in I_A,\, j\in I_B}\mathbb{I}[a_A(i)=a_B(j)]$, forming $R_{\mathrm{coll}}(A, B) = \bar{p}_{\mathrm{cross}} / \sqrt{\bar{p}_{\mathrm{same},A}\bar{p}_{\mathrm{same},B}}$ [3].

Four methodological caveats govern $R_{\mathrm{coll}}$:
1. **Sampling-stream provenance and CRN diagonal coupling:** All six intervention evaluations used `eval_7b_merged_v7.py`, which seeds draw $d \in \{0,\dots,15\}$ of row $r$ as `42 + 100,000 * r + d`—reusing identical per-draw RNG streams (Common Random Numbers, CRN) across checkpoints and temperatures. When two arms share draw-$i$ seeds, including diagonal pairs $i = j$ in $p_{\mathrm{cross}}(q)$ creates upward coupling bias (for identical reused pools with within-collision $w$, $\mathbb{E}[\widehat{p}_{\mathrm{cross}}] = w + (1-w)/K > w$). By contrast, the ancestor `ra_ctrl_step50` pools came from earlier standalone runs (`ra_ctrl_dzneg_7b_s42_step50_dev559_k16.jsonl`, `ra_ctrl_dzneg_7b_s42_step50_unused.jsonl`, and `run_7b_door_room_gate1.py`'s `clean_anchor_rollouts.jsonl`, which used `42 + 8 * r + d` for draws `8..15`). Because draws $i \ne j$ always use distinct, independent seeds (`42 + 100,000*r + i` vs. `42 + 100,000*r + j`), we compute two **strictly independent cross-policy collision estimators** directly from our bundled 16-draw arrays:
   - **Off-diagonal ($i \ne j$) estimator:** $\widehat{p}_{\mathrm{cross}}^{\mathrm{off}}(q) = \frac{\sum_{i\in I_A,\, j\in I_B,\, i \ne j} \mathbb{I}[a_A(i)=a_B(j)]}{|\{(i,j)\in I_A\times I_B : i\ne j\}|}$, yielding $R_{\mathrm{coll}}^{\mathrm{off}}(A, B)$ with exact zero diagonal coupling bias ($\mathbb{E}[\widehat{p}_{\mathrm{cross}}^{\mathrm{off}}] = w$ even for identically replayed pools), plus a direct coupling diagnostic $p_{\mathrm{diag}} - p_{\mathrm{off}}$ comparing $i=j$ versus $i\ne j$ match rates.
   - **Disjoint even/odd split-half estimator ($R_{\mathrm{coll}}^{\mathrm{split}}$):** pairing even draws $\{0,2,\dots,14\}$ of $A$ exclusively with odd draws $\{1,3,\dots,15\}$ of $B$ (and vice versa).
   Direct measurement confirms **strong CRN diagonal coupling on inter-arm pairs** sharing `eval_7b_merged_v7.py` seeds: for `out_k2` vs. `kl_bp_k2` across all pairwise eligible questions, `p_diag = 0.3490` vs. `p_off = 0.2482` (`diff = +0.1008`, `n = 764`) on `unused_full` (shifting inter-arm `R_all = 1.0437` to `R_off = 0.9998`, `R_split = 0.9795`; and `1.0439 -> 1.0066` on the matched `k2` cohort `n = 720`), and `p_diag = 0.5236` vs. `p_off = 0.4347` (`diff = +0.0889`, `n = 129`) on `dev559` (`R_all = 1.0560 -> R_off = 1.0306`, `R_split = 0.9783`). We therefore do **not** use all-pairs inter-arm $R_{\mathrm{coll}}$ for distributional claims. By contrast, **all six `base vs. arm` comparisons exhibit negligible diagonal coupling** (`|p_diag - p_off| <= 0.0045` on `unused_full`, `<= 0.0166` on `dev559`), filtering out the `5–6` row-0 off-diagonal seed-label coincidences leaves all six `unused_full` `R_off_distinct_seeds` values identical to `R_off(i != j)` to four decimal places, and `R_all` and `R_off(i != j)` agree within `0.0003–0.0025` on `unused_full ALL` (Tables 10 and 12).
2. **Not strictly temperature-invariant:** At population level for one question with conditional wrong-answer distributions $p, q$, $R_{\mathrm{coll}}$ equals their cosine similarity $p \cdot q / (\|p\|_2 \|q\|_2)$, which generally changes under scalar temperature scaling (e.g., $p=(0.8, 0.2)$ heated at $T=2$ gives $q=(2/3, 1/3)$ and $R(p, q) = 0.9762 \ne 1$). In our own `dev559` crossover, `out_raw` shifts from $0.9426$ ($T=1.00$) to $0.9922$ ($T=1.3815$) off-diagonal.
3. **Nonlinear ratio estimator:** Per-question U-statistics are unbiased, whereas their nonlinear ratio $R_{\mathrm{coll}}$ is not strictly unbiased in finite samples.
4. **Post-intervention intersection subset:** Requiring $n_m \ge 2$ in every arm enforces a common question set $S_{\mathrm{matched}}$ across rows of a table, but conditions on post-intervention wrong-draw counts rather than eliminating selection bias generally. Paired $\Delta R_{\mathrm{coll}}$ uses identical question bootstrap indices ($10{,}000$ resamples, `seed = 42`, continuity-adjusted two-sided $p$-value $(c+1)/(B+1)$).

### 2.4 Verification Scope, External Artifact Provenance, and Dated Preregistrations

Our supplement (`supplement.zip`, compressed and expanded totals each strictly below $2.0$ MB) bundles draw-ordered 16-element per-question wrong-cluster arrays, compact extracted canonical gold strings and deduplicated selected single-answer plurality representatives (`g`, `cs`, `si`, `sv`, `n_clean` across all $1{,}604 \times 7 = 11{,}228$ question-arms), all $858$ Gate-0 events, all $104$ Reachability items, our 4-category direct adjudication table plus **all $44$ complete uncut verbatim `PI-GuidedSelfTrace` transcripts** and $4$ uncut `frontier` transcripts, packed 20-hex SHA-256 prompt-fingerprint sets, wave metrics/configs, stored logit and LoRA summaries, figures, an external artifact provenance manifest (`data/external_artifacts_manifest.json`), and a runnable `code/scripts/` package.

We distinguish explicitly what `python3 -I -S verify_supplement.py` (stdlib only, run in a clean extraction directory) recomputes versus what it only checks against stored upstream summaries or leaves to external GPU reproduction:
- **Directly recomputed from retained draw-level and event-level records:** every `Avg@16`, `Maj@16`, `Top-4`, `Pass@16`, $0/16$ unlock, `69`/`421`-FC metric, realized token total, exact McNemar/sign $p$-value, $10{,}000$-resample paired bootstrap CI, all-pairs / off-diagonal ($i \ne j$) / seed-filtered / split-half $R_{\mathrm{coll}}$, diagonal coupling $p_{\mathrm{diag}} - p_{\mathrm{off}}$, Gate-0 mixed ($n=828$), strictly negative-pivot ($n=716$), and positive-pivot ($n=112$) tables (including signed `delta_t`, `orig_tok`, `anchor_tok`, and `data/gate0_config.json`), Reachability tables, the `60 -> 53 -> 44` zero-cohort funnel, all `44`-trace strict-precedence category/subtype and orthogonal code-validity totals, selected-candidate canonical vote audits across all $11{,}228$ question-arms ($56.34\%$ exact canonical string match vs. $63.34\%$ archived programmatic equivalence `Maj@16`, $65.39\%$ mean clean winning vote share, with $26$ legacy-plurality rows retained separately where fabricated draws affected archived selection), SHA-256 fingerprint intersections, and AST/syntax + `141` local `scripts.*` import closure.
- **Checked against stored upstream summaries (NOT independently reproduced by `verify_supplement.py`):** upstream per-draw programmatic equivalence grading and raw-text canonical extraction (though extracted canonical gold strings, selected plurality representatives, and vote counts are directly retained for audit), stored `P_0` logit summaries (`data/audit_*_logit_geometry.json`; no raw 152k-vocabulary logit tensors are bundled), stored Wave-24 LoRA Frobenius norms/inner products, and our direct trace adjudications (with all $44$ uncut transcripts and post-hoc code execution outputs directly bundled for independent inspection).
- **External artifacts and honest reproduction boundary (`data/external_artifacts_manifest.json`):** The archive provides runnable training/evaluation scripts (`code/scripts/train_7b_bp_opsd.py`, `code/scripts/train_7b_kl_bp_cbsd.py`, `code/scripts/eval_7b_merged_v7.py`, `code/scripts/audit_7b_bp_logit_geometry.py`) for the new $48$-update branches and exact SHA-256 digests of the public benchmark corpora (`MATH`, `OlympiadBench`, `Minerva Math`, `AMC 2023`, `AIME 2024`, `AIME 2025`, `DAPO-Math-17k` under `fit1096`). However, the fitted $550$-update ancestor weights (`ra_ctrl_step50`, $\approx 15$ GB; inheriting `pure_rl_step400` $\to$ `dapo_dzneg_step100` [2] $\to$ `ra_ctrl_step50`) and workspace-specific `PocketRL` trainer extensions (`code/pocketrl_ext`) reside outside the $2.0$ MB supplement cap. Accordingly, `supplement.zip` supports exact recomputation of all reported statistics from retained draw/event records and code inspection/execution of the new bridge/KL branches given the fitted ancestor, rather than end-to-end GPU reconstruction of the $550$-update ancestor from public `Qwen/Qwen2.5-Math-7B` weights alone.

Prospective staging was dated prior to downstream evaluations on `r/math_rlvr` Post #158 and in our research record (`data/dated_preregistrations.json`): Gate-0 (`pCvGwCuZq1-bTFpM`, `2026-12-20T23:24Z`; transcript addendum `DNlJcgx9ZKrfrzkM`, `2026-12-20T23:35Z`), Reachability & `P_0` logit geometry (`tc7Y_O1L28anueWI`, `2026-12-21T14:40Z`), $2\times 2$ crossover (`7cXmLmTee7wSV_Mr`, `2026-12-21T18:09Z`), the prospective 5-criterion `PUBLISH_AND_PIVOT` gate (`Meta-Reflection Na15DkmD4J2SZsWz`, `2026-12-21T19:11Z`), and Recipe B closure (`rcZruPdsWirzmR0Y`, `2026-12-22T05:04Z`).

---

## 3. Gate-0 Mid-Derivation Causal Grafting and Local Continuation Surprisal

Before training, we calibrated mid-derivation privileged grafting on `ra_ctrl_step50` using $N=120$ quarantined training problems ($60$ `zero` items with $0/16$ base solves and $60$ `frontier` items with $1\text{--}2/16$ solves).

### 3.1 Privileged Conditional Utility and Divergence Concentration

We evaluated five privileged contexts sharing frozen `ra_ctrl_step50` weights ($K=4$ draws/problem, `max_tokens = 1500`): unprivileged `student` ($Q$), answer-only `PI-Ans` ($Q + \text{gold answer}$), own-verified-trace `PI-SelfTrace` ($Q + \text{own verified } 1\text{--}2/16 \text{ trace}$ on the $60$ frontier items), `PI-Placebo` ($Q + \text{neutral boilerplate}$), and `PI-Wrong` ($Q + \text{wrong candidate answer}$). On the $60$ `zero` items, `PI-Ans` solved $53/60$ ($88.33\%$ `Pass@4`), of which $44/60$ met the clean $\le 1{,}100$-token prefix-eligibility criterion (`PI-GuidedSelfTrace`; details in §4).

*Table 3.* Gate-0 privileged conditional utility ($K=4$ draws) and pooled sampled-token $|\delta_t|$ concentration on `ra_ctrl_step50` ($N=120$ training problems).

| Teacher Arm | Stratum | $N$ | $P(\text{solve})$ | `Pass@4` | $\Delta$ vs. Student | Top-5% Share of $|\delta_t|$ | Top-10% Share |
|---|---|---:|---:|---:|---:|---:|---:|
| `student` | all | 120 | 4.17% | 14.17% | +0.00 pp | — | — |
| `student` | zero (0/16) | 60 | 0.42% | 1.67% | +0.00 pp | — | — |
| `student` | frontier (1–2/16) | 60 | 7.92% | 26.67% | +0.00 pp | — | — |
| `PI-Ans` | all | 120 | 53.33% | 85.83% | +49.17 pp | 89.17% | 97.37% |
| `PI-Ans` | zero (0/16) | 60 | 55.00% | **88.33%** (53/60) | +54.58 pp | — | — |
| `PI-SelfTrace` | frontier (1–2/16) | 60 | 95.83% | **100.00%** (60/60) | +87.92 pp | 84.46% | 96.19% |
| `PI-Placebo` | all | 120 | 5.00% | 17.50% | +0.83 pp | 87.43% | 97.38% |
| `PI-Wrong` | all | 120 | 1.04% | 3.33% | -3.12 pp | 88.45% | 97.19% |

Across all privileged contexts, token-level divergence $\delta_t = \log \pi_{\mathrm{teach}}(y_t) - \log \pi_{\mathrm{stu}}(y_t)$ along failed trajectories is tightly concentrated: the top $5\%$ of tokens carry $81.8\%\text{--}89.2\%$ of total $|\delta_t|$ mass ($94.9\%\text{--}97.4\%$ in the top $10\%$).

### 3.2 Grafting Lift Stratified by Continuation Surprisal ($s_t$) and Signed Pivot Reconciliation

**Implementation disclosure (`|\delta_t| \ge 1.5` in Gate-0 vs. `\delta_t \le -1.5` in training):** In `probe_7b_causal_bridge_gate0.py`, `_deltas` passed signed $\delta_t$ to `bp_opsd_lib.select_high_gap_events`, which selects $|\delta_t| \ge 1.5$, replacing the anchor token $a_0$ with the privileged teacher's argmax when $\delta_t \le -1.5$ (negative pivot) and retaining the original failed-trajectory token $a_0 = y_t$ when $\delta_t \ge +1.5$ (positive pivot; `data/gate0_config.json`). In contrast, the downstream training scripts (`train_7b_bp_opsd.py`, `train_7b_kl_bp_cbsd.py`) zero out nonnegative differences before selection so training uses strictly negative pivots ($\delta_t \le -1.5$). Releasing exact signed `delta_t`, original token `orig_tok`, anchor token `anchor_tok`, and `pivot_sign` for all $858$ events (`828` non-leaking) resolves this discrepancy directly: across the $828$ non-leaking Gate-0 events, **$716$ ($86.5\%$)** are strictly negative pivots ($\delta_t \le -1.5$, matching training) and **$112$ ($13.5\%$)** are positive pivots ($\delta_t \ge +1.5$, where $100\%$ have `anchor_tok == orig_tok`, $109/112$ fall in $s_t < 0.5$, and lift is negative at $-2.98$ pp overall / $-20.00$ pp on $n=5$ `PI-SelfTrace`). Crucially, **$100\%$ of non-leaking events in $s_t \in [1.5, 3.0)$ ($27/27$) and $100\%$ of `PI-SelfTrace` events in $s_t \ge 0.5$ ($49/49$) were already strictly negative pivots**.

Table 4 reports the **strictly negative-pivot strata ($n=716$, matching training)** alongside the full mixed ($n=828$) and positive-pivot ($n=112$) totals (Figure 1A).

*Table 4.* Non-leaking Gate-0 mid-derivation grafting lift stratified by continuation surprisal $s_t$ ($K=4$ draws/condition; exploratory stratum CIs unadjusted for multiplicity), separating strictly negative pivots ($\delta_t \le -1.5$, teacher-greedy replacement matching training, $n=716$) from positive pivots ($\delta_t \ge +1.5$, original-token reinforcement, $n=112$) and the combined mixed set ($n=828$). The $s_t \ge 3.0$ bin contains only $n=5$ events ($3$ `PI-SelfTrace`), so its $[0,0]$ interval is an all-zero resampling degeneracy.

| Subset / Arm (Non-Leaking) | $s_t$ Bin (nats) | Events | $P_{\mathrm{base}}$ | $P_{\mathrm{bridge}}$ | Causal Lift $\Delta P(\text{solve})$ | Paired 95% CI |
|---|---|---:|---:|---:|---:|---|
| **Neg-only ($\delta_t \le -1.5$) Overall** | $< 0.5$ | 587 | 2.34% | 3.92% | +1.58 pp | `[+0.00, +3.29]` |
| **Neg-only ($\delta_t \le -1.5$) Overall** | $[0.5, 1.5)$ | 97 | 4.64% | 13.92% | **+9.28 pp** | `[+2.78, +16.67]` |
| **Neg-only ($\delta_t \le -1.5$) Overall** | $[1.5, 3.0)$ | 27 | 0.93% | 15.74% | **+14.81 pp** | `[+3.57, +29.00]` |
| **Neg-only ($\delta_t \le -1.5$) Overall** | $\ge 3.0$ (sparse $n=5$) | 5 | 0.00% | 0.00% | +0.00 pp | $[0, 0]^\dagger$ |
| **Neg-only `PI-SelfTrace`** | $< 0.5$ | 119 | 5.25% | 8.19% | +2.94 pp | `[-1.91, +8.69]` |
| **Neg-only `PI-SelfTrace`** | $[0.5, 1.5)$ | 36 | 11.11% | 24.31% | **+13.19 pp** | `[+1.43, +25.68]` |
| **Neg-only `PI-SelfTrace`** | $[1.5, 3.0)$ | 10 | 2.50% | 30.00% | **+27.50 pp** | `[+2.50, +57.50]` |
| **Neg-only `PI-SelfTrace`** | $\ge 3.0$ (sparse $n=3$) | 3 | 0.00% | 0.00% | +0.00 pp | $[0, 0]^\dagger$ |
| **Neg-only `PI-Placebo`** | $< 0.5$ (`[0.5,1.5)`: $n=1$) | 94 | 1.86% | 2.39% | +0.53 pp | `[-1.79, +2.91]` |
| **Neg-only `PI-Wrong`** | $< 0.5$ | 145 | 2.41% | 0.69% | -1.72 pp | `[-3.47, -0.18]` |
| **Neg-only `PI-Wrong`** | $[0.5, 1.5)$ / $[1.5, 3.0)$ | 14 / 5 | 0.00% / 0.00% | 0.00% / 5.00% | +0.00 / +5.00 pp | sparse (`0/56`, `1/20` solves) |
| **Pos-only ($\delta_t \ge +1.5$) Overall** | $< 0.5$ (`[0.5,1.5)`: $n=3$) | 109 | 6.42% | 3.44% | **-2.98 pp** | `[-5.56, -0.84]` |
| *Mixed ($|\delta_t| \ge 1.5$) Overall* | $<0.5$ / $[0.5,1.5)$ / $[1.5,3.0)$ | 696 / 100 / 27 | 2.98 / 4.50 / 0.93% | 3.84 / 13.50 / 15.74% | +0.86 / +9.00 / +14.81 pp | $[-0.46,+2.35]$ / $[+2.64,+16.26]$ / $[+3.57,+29.00]$ |

$^\dagger$ All-zero resampling degeneracy across $n=5$ ($3$ `PI-SelfTrace`) observations; not proof of zero population lift.

Restricting strictly to negative pivots ($\delta_t \le -1.5$, $n=716$) preserves and slightly sharpens mid-surprisal completion gains ($+9.28$ to $+14.81$ pp overall; $+13.19$ to $+27.50$ pp on `PI-SelfTrace`) versus low-surprisal grafts ($+1.58$ pp), while positive pivots reinforcing the failed trajectory token show negative lift ($-2.98$ pp). **Control qualification:** In the low-surprisal bin ($s_t < 0.5$), `PI-Placebo` ($+0.53$ pp) and `PI-Wrong` ($-1.72$ pp) verify directional polarity, but because `PI-Placebo` has only $n=1$ event and `PI-Wrong` has only $n=19$ events (all at $0\%$ baseline solve rate) in $s_t \in [0.5, 3.0)$, **they do not provide a well-powered matched control for the mid-surprisal bins**. Moreover, because problem identity and bridge content vary across bins, this stratification is observational rather than a randomized manipulation of $s_t$ on identical bridges, and the upper cutoff $s_{\mathrm{hi}} = 3.0$ is a conservative training heuristic rather than an empirically established cliff.

![Figure 1: Panel A shows Gate-0 non-leaking causal bridge lift across continuation surprisal bins with exact sample counts annotated, including sparse n=5 at s_t >= 3.0. Panel B shows unprivileged prefix reachability across depths L0 to frac50 for frontier PI-SelfTrace (N=60) versus zero-pass PI-GuidedSelfTrace (N=44).](supplement/fig1_bridge_phase_and_reachability.png)

*Figure 1.* **(A)** Gate-0 non-leaking grafting lift $\Delta P(\text{solve})$ across $s_t$ bins ($n=828$ mixed $|\delta_t| \ge 1.5$ events, $95\%$ paired bootstrap CIs; strictly negative-pivot $\delta_t \le -1.5$ decomposition in Table 4). **(B)** Unprivileged prefix reachability comparing `frontier` (`PI-SelfTrace`, $N=60$) and `zero` (`PI-GuidedSelfTrace`, $N=44$) from `L0` to `frac50`.

---

## 4. Prefix Reachability and 4-Category Adjudication of Answer-Conditioned `0/16` Traces

### 4.1 Exact `60 -> 53 -> 44` Selection Funnel and Prefix Reachability

On the $60$ zero-success (`0/16`) Gate-0 training items, answer-only `PI-Ans` ($K=4, \text{max\_tokens}=1500$) produced at least one clean answer-verified trace on **$53/60$ ($88.33\%$ `Pass@4`)** items ($7/60$ remained unsolved). To select clean, context-safe reference traces matching our training bridge filter (`select_clean_median(..., max_tokens=1100)`), $9/53$ solved items (`rows 1977, 2160, 2254, 2262, 2501, 2503, 2638, 2872, 2922`) were excluded because every verified draw exceeded $1{,}100$ tokens ($1{,}155\text{--}1{,}487$ tokens), leaving exactly **$44/60$** ($44/53$ solved) zero-cohort traces (`PI-GuidedSelfTrace`) alongside all **$60/60$** own-verified `frontier` traces (`PI-SelfTrace`; $N=104$ total).

We tested unprivileged prefix reachability across all $104$ retained traces by feeding clean prefixes of length $L \in \{0, 32, 64, 128, 256, \text{frac50}\}$ (plus matched failed controls `failed_L32`, `failed_L64`) to unprivileged `ra_ctrl_step50` ($K=4$ draws/condition, Table 5 and Figure 1B).

*Table 5.* Unprivileged prefix reachability ($N=104$ retained traces: $44/60$ `zero` `PI-GuidedSelfTrace` and $60/60$ `frontier` `PI-SelfTrace`).

| Stratum | Prefix Depth | Clean $N$ | Mean Clean `cum_s` | Clean `Avg@4` | Clean `Pass@4` | $\Delta$ `Avg@4` vs. `L0` (95% CI) |
|---|---|---:|---:|---:|---:|---|
| `zero` ($44/60$ retained) | `L0` | 44 | 0.000 | 1.14% | 4.55% | +0.00 pp |
| `zero` | `L32` | 44 | 0.195 | 1.14% | 4.55% | +0.00 pp $[-1.70, +1.70]$ |
| `zero` | `L64` | 44 | 0.153 | 1.14% | 4.55% | +0.00 pp $[-2.30, +2.30]$ |
| `zero` | `L128` | 44 | 0.130 | 1.14% | 4.55% | +0.00 pp $[-2.30, +2.30]$ |
| `zero` | `L256` | 42 | 0.106 | 1.19% | 4.76% | +0.00 pp $[-2.40, +2.40]$ |
| `zero` | **`frac50`** | 42 | 0.102 | **0.60%** | **2.38%** | **-0.60 pp $[-2.38, +1.19]$** |
| `zero` | `failed_L64` | 44 | 0.256 | 1.70% | 4.55% | +0.57 pp $[-1.70, +3.40]$ |
| `frontier` ($60/60$ `PI-SelfTrace`) | `L0` | 60 | 0.000 | 12.50% | 41.67% | +0.00 pp |
| `frontier` | `L32` | 60 | 0.256 | 10.00% | 31.67% | -2.50 pp $[-7.50, +2.50]$ |
| `frontier` | `L64` | 60 | 0.224 | 10.00% | 31.67% | -2.50 pp $[-8.30, +3.30]$ |
| `frontier` | **`L128`** | 60 | 0.183 | **22.50%** | **56.67%** | **+10.00 pp $[+2.90, +17.50]$** |
| `frontier` | `L256` | 58 | 0.148 | 24.57% | 46.55% | +11.64 pp $[+2.60, +21.60]$ |
| `frontier` | **`frac50`** | 55 | 0.135 | **39.55%** | **63.64%** | **+26.36 pp $[+15.45, +37.27]$** |
| `frontier` | `failed_L64` | 60 | 0.201 | 8.75% | 26.67% | -3.75 pp $[-8.30, +0.80]$ |

On the $44$ retained `zero` items, clean unprivileged completion stays flat through `frac50` ($0.60\%$ `Avg@4`, $\Delta = -0.60$ pp), whereas on the $60$ `frontier` items `PI-SelfTrace` prefixes lift `Avg@4` by $+10.00$ pp at `L128` and $+26.36$ pp at `frac50`.

### 4.2 Strict-Precedence 44-Trace Adjudication and Orthogonal Code-Validity Breakdown

Because `zero` and `frontier` strata differ in baseline difficulty and trace selection—and flat prefix completion through $50\%$ depth cannot exclude valid reasoning in the second half—we directly read and audited **all $44$ retained `zero` `PI-GuidedSelfTrace` traces** (releasing all $44$ uncut verbatim transcripts, per-trace notes, orthogonal attribute flags, and post-hoc Python checks in `data/zero44_and_frontier_transcripts.json` and `data/reachability_trace_audit.json`), while reporting **strictly automated text screens** on the $60$ `frontier` traces.

To prevent valid unexecuted code blocks from masking demonstrable errors elsewhere in the same trace—while still refusing to infer answer copying from unobserved execution alone—we apply a **single strict whole-trace precedence rule** uniformly across every line of prose and every code block alongside **orthogonal code-validity flags** (Table 6):
1. **Precedence 1 — Observable mathematical error or self-contradiction anywhere in trace (`observable_error_or_contradiction`, $36/44$, $81.8\%$):** Applied first whenever ANY verifiable contradiction, false arithmetic/geometric/combinatorial claim, terminal overwrite contradicting prose, or defective/syntax-broken code occurs anywhere in the trace, separated into four transparent subtypes: **(1a) direct terminal overwrite** ($19/44$), **(1b) explicit false prose math or impossible claim** ($11/44$), **(1c) defective or syntax-broken code contradicting boxed gold** ($3/44$), and **(1d) valid specified code whose independent post-hoc execution matches gold, accompanied by an explicit prose mathematical error/contradiction** ($3/44$: rows `2420`, `2676`, `2688`).
2. **Precedence 2 — Unsupported conclusion without derivation (`unsupported_conclusion_without_derivation`, $2/44$, $4.5\%$):** No explicit elementary contradiction found, but asserts `\boxed{\text{gold}}` after partial setup or generic filler without deriving it (`2111`, `2425`).
3. **Precedence 3 — Clean valid specified algorithm without observed execution (`clean_valid_algorithm_unobserved_execution`, $4/44$, $9.1\%$, epistemically ambiguous):** Specifies a syntactically and mathematically valid Python algorithm whose independent post-hoc execution (strictly offline audit of archived training traces, never tool use during reasoning) matches gold, **with clean supporting prose containing no observable mathematical errors** (`1717`, `1822`, `2546`, `3161`). Absence of execution leaves open whether the model internally evaluated the algorithm or copied `\boxed{\text{gold}}`.
4. **Precedence 4 — Coherent prose derivation (`coherent_prose_derivation`, $2/44$, $4.5\%$):** Step-by-step prose derivation arriving at `\boxed{\text{gold}}` without code delegation or contradiction (`1772`, `1827`).

*Table 6.* Complete strict-precedence whole-trace adjudication and orthogonal code-validity summary of all $44$ retained `zero` `PI-GuidedSelfTrace` traces (all $44$ uncut transcripts and post-hoc code checks bundled in `supplement.zip`) versus strictly automated text screens on the $60$ `frontier` `PI-SelfTrace` traces.

| Cohort & Audit Method | Precedence Category / Subtype (Strict Top-Down Rule) | Count | Share | Row IDs & Observable Evidence |
|---|---|---:|---:|---|
| **`zero` ($44/60$, Direct)** | **1. Observable mathematical error / contradiction anywhere** | **36** | **81.8%** | Sum of **(1a)+(1b)+(1c)+(1d)** below |
| — *(1a)* | Direct terminal overwrite contradicting derived prose | 19 | 43.2% | `1603` ($20{\to}\boxed{32}$), `1604` ($10^6{\to}\boxed{1.2\cdot 10^6}$), `1688` ($6{\to}\boxed{31}$), `1718` ($2822400{\to}\boxed{20736}$), `1799` ($2574{\to}\boxed{574}$), `1970` ($1623{\to}\boxed{275}$), `2019` ($36{\to}\boxed{28}$), `2089` ($76{\to}\boxed{68}$), `2103`, `2350` ($4{\to}\boxed{9}$), `2479` ($180^\circ{\to}\boxed{276}$), `2502` ($39{\to}\boxed{13}$), `2609` ($7011{\to}\boxed{1151}$), `2695` ($6{\to}\boxed{66}$), `2889` ($28{\to}\boxed{29}$), `2897` ($297{\to}\boxed{188}$), `2956` ($32{\to}\boxed{62}$), `2996` ($613542{\to}\boxed{163542}$), `3031` ($15{\to}\boxed{51}$) |
| — *(1b)* | Explicit false prose arithmetic, identity, or impossible claim | 11 | 25.0% | `1751` ($308{-}412{=}128$), `1753` (derives $55$, contradicts own pigeonhole step), `1762` ($2R{=}25{\Rightarrow}R{=}24$), `2088` (false $\angle EDC{=}50^\circ$ & wrong values $50^\circ, 40^\circ$ before $180{-}50$), `2129` (convex $4038$-gon from $2019$-gon vertices), `2320` ($40!38!/(39!37!){=}2013$, actually $1520$), `2324` ("person they have beaten, which is a draw"), `2370` (impossible order-6 projective plane & $5000$ pairwise-1-intersecting sets on $14$ elements), `2555` (non-occurring values $\pm 2048$), `2893` (arithmetic errors $804002/401{=}4002$ & $2004{\cdot}4002{=}8016008$ + unproved period $2007$), `3144` ($90{-}90{=}30$) |
| — *(1c)* | Defective / syntax-broken code contradicting boxed gold | 3 | 6.8% | `2146` (wrong circumradius code outputs $1009.09$ vs. $\boxed{311}$), `2874` (defective DP + `SyntaxError` vs. $\boxed{169}$), `2976` (no-revisit DFS outputs $0$ vs. $\boxed{167}$) |
| — *(1d)* | Valid code matching gold + explicit prose error/contradiction | 3 | 6.8% | `2420` (code outputs $12$; prose reflects $(0,3)\to(-4,3)$ across $y$-axis), `2676` (code outputs $(47,89)$; prose asserts $n{=}42, k(42){=}47$, false since $k(42){=}49$), `2688` (code outputs $40$; prose accepts $49$ via $2450>1000$ violating $xy<1000$ & lists 42-item set `[50..9]`) |
| **`zero` ($44/60$, Direct)** | **2. Unsupported conclusion without derivation** | **2** | **4.5%** | `2111` (computes $BE{=}56/5$, asserts $HE{=}99/20$), `2425` (computes $BC{=}49$, repeats filler, asserts $AD{=}16$) |
| **`zero` ($44/60$, Direct)** | **3. Clean valid specified algorithm, unobserved execution** *(ambiguous)* | **4** | **9.1%** | Valid code matching gold AND clean prose: `1717` ($3010$), `1822` (correct algebraic reduction, $4$), `2546` ($91$), `3161` ($136$) |
| **`zero` ($44/60$, Direct)** | **4. Coherent prose derivation** | **2** | **4.5%** | `1772` (valid midline + angle-bisector $100{-}25{=}75$, single label typo `AFG` for `ADF`), `1827` (valid cross-product; explicit PI sign choice) |
| **`zero` ($10$ code traces)** | **Orthogonal Code-Validity Summary** | **7 / 3** | **70% / 30%** | $7/10$ valid scripts on post-hoc check ($4$ clean prose in Cat. 3 + $3$ with prose errors in Subtype 1d); $3/10$ broken/wrong scripts (Subtype 1c) |
| **`frontier` ($60$, Automated Only)** | Unexecuted code / Explicit PI ref / Gold in first 50% | 5 / 0 / 6 | 8.3% / 0.0% / 10.0% | Automated pre-box numeric mismatch screen: $15/60$ ($25.0\%$, unreviewed heuristic); $4$ uncut transcripts bundled (`1693`, `1966`, `1631`, `1703`) |

Applying this strict uniform rule clarifies both sides of the evidence: **$7/10$** unexecuted code blocks specify valid algorithms whose post-hoc execution yields the boxed answer ($4/44$ with completely clean prose, kept strictly ambiguous rather than inferred as copying), yet **$36/44$ ($81.8\%$)** of all retained answer-conditioned `0/16` traces contain an observable mathematical error or contradiction somewhere in the trace (and $38/44 = 86.4\%$ either contain an observable error or assert the final value without derivation). This empirically motivates excluding `0/8` `PI-Ans` fallback via `--frontier-only` in Recipe B while keeping epistemic conclusions bounded: the $4/44$ clean valid-algorithm traces remain ambiguous, the $9/53$ longer (`>1,100`-token) solved `PI-Ans` traces were excluded by the prefix filter, and the $60$ `frontier` traces were screened automatically rather than adjudicated line by line.

---

## 5. Recipe A (`bp_raw`): Common-Prefix Logit Drift and Baseline Cohort Stratification

We first trained **Recipe A** (`bp_cbsd_s42`: unanchored band-pass bridges, fixed PPO denominator, `0–6/8` eligibility with `PI-Ans` fallback, $\lambda_{\mathrm{bridge}}=0.002$) against its matched 1-factor outcome control (`outcome_dzneg_s42`) for $24$ waves ($48$ updates on `[800:1600]`, Table 1). `bp_cbsd_s42` grafted $520$ bridges (`37` zero-group, `483` frontier), lowered unseen-wave `bridge_nll` by $-45.4\%$ ($1.441 \to 0.787$), and showed positive `ppo_bridge_cosine` on $19/24$ waves (mean $+0.0399$).

Native $T=1.0$ evaluation split sharply across panels: on `unused_full` ($N=1{,}045$), `bp_raw@1.00` dropped $-3.40$ pp `Avg@16` vs. `out_raw@1.00` ($37.96\%$ vs. $41.36\%$, exact sign $p = 6.15 \times 10^{-12}$, with exploratory `9–15/16` falling $-11.57$ pp), while on `dev559` ($N=559$) exploratory subgroup checks showed $15/28$ ($53.57\%$) `0/16` unlocks vs. $7/28$ ($25.00\%$) for `out_raw@1.00` ($9\text{W}/1\text{L}$, McNemar $p = 0.0215$) and $+3.89$ pp on `69`-FC `Avg@16` ($p = 0.0079$).

### 5.1 Common-Prefix `P_0` Distributional Drift Audit ($3{,}840$ Positions)

To measure next-token distributional shift free of rollout confounding, we audited full-vocabulary logits across Waves 6–24 on a fixed common-prefix panel `P_0` ($120$ quarantined questions $\times 2$ format-clean `ra_ctrl_step50` completions $\times 16$ interior positions $= 3{,}840$ positions, Table 7 and Figure 2A).

**Definition of `P_0` targets:** Next-token targets in `P_0` are tokens sampled from format-clean `ra_ctrl_step50` baseline completions—**including incorrect solutions** (such as the $28$ `dev559 0/16` and $24$ `unused_full 0/16` items). Thus `P_0` next-token NLL measures **distributional drift away from ancestor-generated text**, not mathematical correctness or calibration. We explicitly separate two distinct scalar-temperature fits: the **KL-minimizing temperature** $T_{\mathrm{kl,min}}$ (defining the minimum-KL removable fraction) and the **mean-entropy-matching crossover temperature** $T_{\mathrm{cool}}$ (matching `out_raw_w24`'s mean `P_0` entropy for §6).

*Table 7.* Common-prefix `P_0` distributional drift ($3{,}840$ positions across $120$ questions; stored upstream logit summaries checked by `verify_supplement.py`) for Recipe A and Recipe B, separating KL-minimizing $T_{\mathrm{kl,min}}$ from entropy-matching $T_{\mathrm{cool}}$.

| Checkpoint | Mean $H$ | Logit $\max{-}\text{mean}$ | Raw KL from Base | Ancestor-Text NLL | $T_{\mathrm{kl,min}}$ | Min Cal. KL (Removable %) | $T_{\mathrm{cool}}$ (to `out_w24` $H$) | NLL at $T_{\mathrm{cool}}$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `ra_ctrl_step50` | 0.1192 | 44.331 | 0.00000 | 0.1325 | — | — | — | — |
| `out_raw_w06` | 0.1203 | 44.289 | 0.00066 | 0.1313 | 0.9912 | 0.00065 (0.8%) | 0.9973 | 0.1313 |
| `out_raw_w24` | 0.1200 | 44.277 | **0.00065** | 0.1318 | 0.9931 | 0.00065 (0.5%) | 1.0000 | 0.1318 |
| `bp_raw_w06` | 0.1237 | 43.912 | 0.00088 | 0.1317 | 0.9654 | 0.00080 (9.4%) | 0.9718 | 0.1320 |
| `bp_raw_w12` | 0.1384 | 42.176 | 0.00676 | 0.1349 | 0.8618 | 0.00518 (23.3%) | 0.8743 | 0.1357 |
| `bp_raw_w18` | 0.1606 | 38.080 | 0.02648 | 0.1452 | 0.7148 | 0.01688 (36.3%) | 0.7610 | 0.1468 |
| `bp_raw_w24` | **0.1795** | **34.522** | **0.05212** | **0.1542** | **0.6193** | **0.02945 (43.5%)** | **0.6891** | **0.1565** |
| `kl_bp_k2_w06` | 0.1219 | 43.988 | 0.00072 | 0.1314 | 0.9784 | 0.00069 (4.4%) | 0.9874 | 0.1315 |
| `kl_bp_k2_w12` | 0.1298 | 42.958 | 0.00258 | 0.1325 | 0.9175 | 0.00207 (19.6%) | 0.9315 | 0.1330 |
| `kl_bp_k2_w18` | 0.1316 | 42.279 | 0.00298 | 0.1333 | 0.9041 | 0.00226 (24.0%) | 0.9200 | 0.1339 |
| **`kl_bp_k2_w24`** | **0.1281** | **42.210** | **0.00164** | **0.1324** | **0.9305** | **0.00129 (21.6%)** | **0.9434** | **0.1329** |
| `out_k2_w24` | 0.1203 | 44.279 | 0.00063 | 0.1317 | 0.9913 | 0.00063 (0.8%) | 1.0000 | 0.1317 |

*Note:* The retained logit audit stores minimum-KL calibration at $T_{\mathrm{kl,min}}$ (`Min Cal. KL`) and entropy-matched ancestor-text NLL at $T_{\mathrm{cool}}$ (`NLL at` $T_{\mathrm{cool}}$); KL at $T_{\mathrm{cool}}$ was not separately cached.

In Recipe A, `P_0` KL grows rapidly across Waves 6–24 ($0.00088 \to 0.00676 \to 0.02648 \to 0.05212$, $80\times$ `out_raw_w24`; $\mathrm{KL}(t)/t^2$ rises from $2.44\times 10^{-5}$ to $9.05\times 10^{-5}$, so we characterize this as accelerating super-linear drift rather than a $t^2$ law). As a motivating hypothesis, forward cross-entropy on high-surprisal bridge tokens ($\nabla_z \mathcal{L}_{\mathrm{CE}} = p_\theta - e_{c}$) applies downward pressure on confident dominant logits while targets vary across problems, though cross-question parameter updates depend on example-specific logit Jacobians and AdamW dynamics. Cooling `bp_raw_w24` to $T_{\mathrm{cool}} = 0.6891$ matches `out_raw_w24`'s mean `P_0` entropy ($0.1200$) without restoring ancestor-text NLL ($0.1542 \to 0.1565$; $0.1614$ at $T_{\mathrm{kl,min}} = 0.6193$), leaving at least $0.02945$ nats of non-isotropic KL (56.5%).

### 5.2 Baseline Cohort Entropy and Subspace Displacement on `P_0`

*Table 8.* Frozen `P_0` baseline entropy and Wave-24 `bp_raw` displacement across the five audit cohorts.

| Frozen `P_0` Cohort | $Q$ | Pos | Base $H$ | Base $p_{\mathrm{top1}}$ | Base Ancestor NLL | `bp_raw_w24` KL | `bp_raw_w24` Top-1 Agree |
|---|---:|---:|---:|---:|---:|---:|---:|
| `dev559 0/16` | 28 | 896 | **0.0844** | **0.9670** | **0.0849** | **0.08507** | 97.66% |
| `dev559 12–16/16` | 20 | 640 | 0.0972 | 0.9580 | 0.1173 | 0.03495 | 98.44% |
| `unused_full 0/16` | 24 | 768 | **0.1530** | **0.9410** | **0.1724** | **0.03947** | 97.27% |
| `unused_full 1–3/16` | 24 | 768 | 0.1305 | 0.9520 | 0.1501 | 0.05824 | 96.88% |
| `unused_full 9–15/16` | 24 | 768 | 0.1332 | 0.9505 | 0.1431 | 0.03449 | 97.92% |

Baseline `dev559 0/16` items exhibit lower mean token entropy ($H=0.0844$) than `dev559 12–16/16` items ($H=0.0972$) and absorb $2.43\times$ larger `bp_raw_w24` KL displacement ($0.08507$ vs. $0.03495$), whereas `unused_full 0/16` items show nearly $2\times$ higher baseline entropy ($H=0.1530$) and smaller displacement (`KL = 0.03947`).

![Figure 2: Panel A plots P_0 common-prefix KL from base and ancestor-text NLL across Waves 6-24 for Recipe A and Recipe B, annotating T_kl_min=0.619 vs T_cool=0.689. Panel B shows descriptive 196-module LoRA Frobenius norm ratios and cross-recipe cosine alignments at Wave 24.](supplement/fig2_logit_geometry_and_lora_damping.png)

*Figure 2.* **(A)** Common-prefix `P_0` ($3{,}840$ positions) trajectories of KL from base and ancestor-text NLL across Waves 6–24 for Recipe A and Recipe B. **(B)** Descriptive 196-module LoRA update norms and cross-recipe cosine alignment at Wave 24.

---

## 6. Calibrated $2\times 2$ Temperature-Matched Crossover (`102,656` Rollouts)

To test whether `bp_raw`'s behavioral shifts over `out_raw` are explained by its scalar entropy shift on `P_0`, we ran a calibrated $2\times 2$ crossover across FULL `dev559` ($N=559$) and FULL `unused_full` ($N=1{,}045$) ($102{,}656$ rollouts), matching mean `P_0` entropy in both the cool regime (`bp_raw@0.6891` vs. `out_raw@1.00`, $H=0.1200$) and the hot regime (`bp_raw@1.00` vs. `out_raw@1.3815`, $H=0.1795$). Matching mean `P_0` entropy does not match all conditional distributions or generated-trajectory entropies; this crossover tests and rejects a specific scalar-temperature explanation rather than identifying a single general mechanism.

*Table 9.* Full-panel $2\times 2$ temperature-matched crossover ($102{,}656$ rollouts) on `dev559` ($N=559$) and `unused_full` ($N=1{,}045$).

| Panel ($N$) | Regime (`P_0` $H$) | Arm | `Avg@16` | `Maj@16` | `Top-4` | `Pass@16` | `0/16` Unlocks | FC `Avg@16` | FC `Maj@16` (Esc) | FC `modal_w` |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `dev559` (559) | Base ($0.119$) | `ra_ctrl_step50` | 84.56% | 89.80% | 93.92% | 94.99% | 0/28 | 24.82% | 30.43% (21) | 49.91% |
| `dev559` (559) | Cool ($0.120$) | `out_raw@1.00` | 84.26% | 89.45% | 94.45% | 95.53% | 7/28 | 24.28% | 30.43% (21) | 47.92% |
| `dev559` (559) | Cool ($0.120$) | **`bp_raw@0.6891`** | **84.50%** | **90.16%** | **95.89%** | 96.24% | 11/28 | **29.44%** | **40.58% (28)** | **39.95%** |
| `dev559` (559) | Hot ($0.180$) | `out_raw@1.3815` | 82.82% | 90.16% | 94.28% | 95.17% | 8/28 | 25.54% | 34.78% (24) | 42.12% |
| `dev559` (559) | Hot ($0.180$) | **`bp_raw@1.00`** | 82.90% | 89.98% | 95.71% | **96.96%** | **15/28** | **28.17%** | 36.23% (25) | 40.49% |
| `unused` (1,045) | Base ($0.119$) | `ra_ctrl_step50` | 41.59% | 49.19% | 62.39% | 66.89% | 0/346 | 10.24% | 9.03% (38) | 44.69% |
| `unused` (1,045) | Cool ($0.120$) | `out_raw@1.00` | 41.36% | 49.09% | 61.24% | 66.51% | 39/346 | 11.28% | 12.35% (52) | 38.97% |
| `unused` (1,045) | Cool ($0.120$) | **`bp_raw@0.6891`** | 40.89% | **49.57%** | 60.67% | 65.07% | 28/346 | 11.59% | 13.78% (58) | **35.56%** |
| `unused` (1,045) | Hot ($0.180$) | `out_raw@1.3815` | 37.34% | 48.33% | 60.57% | 65.74% | 39/346 | 10.08% | 14.01% (59) | 33.86% |
| `unused` (1,045) | Hot ($0.180$) | **`bp_raw@1.00`** | 37.96% | 49.09% | 60.38% | 65.84% | 47/346 | 10.64% | 14.01% (59) | **30.57%** |

Four paired accuracy contrasts reject pure scalar-temperature matching while delineating clear OOD limits (subgroup tests below are exploratory and unadjusted for multiplicity):
1. **Matched Hot (`dev559`):** `bp_raw@1.00` beats `out_raw@1.3815` on full-panel `Pass@16` ($+1.79$ pp $[+0.54, +3.22]$, $12\text{W}/2\text{L}, p = 0.0129$), and in exploratory subgroups on $0/16$ unlocks ($15/28$ vs. $8/28$, $8\text{W}/1\text{L}, p = 0.0391$) and `69`-FC `Avg@16` ($+2.63$ pp, $p = 0.0241$).
2. **Matched Cool (`dev559`):** `bp_raw@0.6891` restores `16/16` crystal retention ($99.23\%$ `Avg@16`, $100\%$ `Maj@16`) and beats `out_raw@1.00` in exploratory `69`-FC `Avg@16` ($+5.16$ pp $[+2.45, +7.97]$, $31\text{W}/10\text{L}, p = 0.00145$) and `modal_wrong_rate` ($-7.97$ pp, $p = 0.00023$), with overall `Top-4` $+1.43$ pp ($p = 0.057$) and FC `Maj@16` $+10.14$ pp ($p = 0.065$).
3. **Matched Hot (`unused_full`):** In exploratory subgroup checks, `bp_raw@1.00` preserves Minerva `Avg@16` by $+4.99$ pp over `out_raw@1.3815` ($34.21\%$ vs. $29.23\%$, $p = 2.49\times 10^{-6}$) and cuts `421`-FC `modal_wrong_rate` an extra $-3.30$ pp ($p = 0.0023$), whereas heating `out_raw` reproduces `bp_raw`'s $-11.39$ pp drop on `9–15/16` items.
4. **Matched Cool (`unused_full`) — OOD Boundary:** Cooling recovers $+2.93$ pp `Avg@16` ($37.96\% \to 40.89\%$), lifts overall `Maj@16` slightly to $49.57\%$ ($+0.48$ pp, $p = 0.64$, inconclusive), and cuts exploratory `421`-FC `modal_wrong_rate` by $-3.41$ pp ($p = 3.05\times 10^{-6}$), yet lags `out_raw@1.00` by $-1.44$ pp on `Pass@16` ($p = 0.105$) and gains only $+0.31$ pp ($p = 0.536$) on `421`-FC `Avg@16`.

### 6.1 Matched-Cohort Stratified $R_{\mathrm{coll}}$: All-Pairs and Strictly Independent Off-Diagonal ($i \ne j$) Verification

Table 10 reports **both** standard all-pairs $R_{\mathrm{coll}}$ and strictly independent off-diagonal ($i \ne j$) $R_{\mathrm{coll}}^{\mathrm{off}}$ alongside the empirical diagonal-coupling check $p_{\mathrm{diag}} - p_{\mathrm{off}}$ (Figure 3A; primary rows are `ALL`, while stratum rows are exploratory and unadjusted for multiplicity). Disjoint even/odd split-half estimates (`data/recomputed_tables.json`) corroborate the same pattern.

*Table 10.* Common-intersection matched-cohort wrong-answer collision ratios ($10{,}000$ paired bootstrap resamples conditional on fitted checkpoints) reported as `all-pairs / off-diagonal (i != j)`. Across pairwise eligible `unused_full` items, base-vs.-arm diagonal coupling `|p_diag - p_off|` is $\le 0.0045$ (`+0.0034`, `-0.0023`, `+0.0045`, `-0.0003`); on `dev559`, $\le 0.0166$ (`+0.0065`, `+0.0166`, `-0.0001`, `+0.0082`).

| Panel & Stratum | $n_{\mathrm{match}}$ | `out@1.00` (`all / off`) | `bp_raw@0.6891` (`all / off`) | `out@1.3815` (`all / off`) | `bp_raw@1.00` (`all / off`) | Strictly Independent Off-Diagonal ($i \ne j$) Paired $\Delta R_{\mathrm{coll}}^{\mathrm{off}}$ ($95\%$ CI, Boot $p$) |
|---|---:|---|---|---|---|---|
| `unused` **ALL** *(primary)* | 720 | 0.9927 / 0.9940 | **0.9639 / 0.9636** | 0.9817 / 0.9792 | **0.9482 / 0.9499** | `bp0.69−out1.0`: **$-0.0304$ $[-0.0549, -0.0074]$ ($p=0.0092$)**; `bp1.0−out1.38`: **$-0.0293$ $[-0.0549, -0.0040]$ ($p=0.0218$)** |
| `unused` `FC_all` *(expl.)* | 414 | 0.9871 / 0.9863 | 0.9773 / 0.9768 | 0.9884 / 0.9865 | **0.9531 / 0.9523** | `bp1.0−out1.38`: **$-0.0342$ $[-0.0520, -0.0172]$ ($p=0.0002$)**; `bp1.0−bp0.69`: **$-0.0245$ $[-0.0423, -0.0068]$ ($p=0.0062$)** |
| `unused` `FC_dead` *(expl.)* | 237 | 0.9975 / 0.9968 | 0.9880 / 0.9880 | 0.9926 / 0.9903 | **0.9622 / 0.9617** | `bp1.0−out1.38`: **$-0.0286$ $[-0.0509, -0.0080]$ ($p=0.0044$)**; `bp1.0−bp0.69`: **$-0.0262$ $[-0.0471, -0.0071]$ ($p=0.0056$)** |
| `unused` `FC_hard` *(expl.)* | 111 | 0.9811 / 0.9811 | **0.9864 / 0.9870** | 0.9882 / 0.9846 | **0.9333 / 0.9324** | `bp1.0−out1.38`: **$-0.0522$ $[-0.0870, -0.0171]$ ($p=0.0036$)**; `bp1.0−bp0.69`: **$-0.0546$ $[-0.0925, -0.0197]$ ($p=0.0014$)** |
| `unused` `k=4–7` *(expl.)* | 97 | 0.9989 / 1.0031 | **0.9273 / 0.9309** | 0.9864 / 0.9900 | 0.9443 / 0.9450 | `bp0.69−out1.0`: **$-0.0722$ $[-0.1337, -0.0144]$ ($p=0.0144$)** |
| `dev559` **ALL** *(primary)* | 110 | 0.9445 / 0.9426 | 0.9265 / 0.9204 | 0.9927 / 0.9922 | 0.9582 / 0.9599 | `bp0.69−out1.0`: $-0.0223$ $[-0.0807, +0.0355]$ ($p=0.4364$, **inconclusive**); `bp1.0−out1.38`: $-0.0323$ $[-0.0861, +0.0113]$ ($p=0.1672$, **inconclusive**) |

Removing all $i=j$ pairs leaves every `unused_full` base-vs.-arm conclusion unchanged within `0.0000–0.0042`: on primary `unused_full ALL`, `bp_raw` lowers wrong-answer similarity relative to its entropy-matched controls in both regimes ($-0.0304, p=0.0092$ cool; $-0.0293, p=0.0218$ hot). Exploratory stratification shows a cooling reversal on `FC_hard` ($k=1\text{--}3, n=111$: `bp_raw@1.00` $0.9324$ vs. `out@1.3815` $0.9846$, $p=0.0036$, returning to $0.9870$ under cooling, $p=0.0014$), leaving significant cooled separation only on `k=4–7` ($0.9309$ vs. $1.0031$, $p=0.0144$). On `dev559 ALL` ($n=110$), paired contrasts against matched controls are statistically inconclusive under both estimators, and `out_raw` shifts substantially with temperature ($0.9426 \to 0.9922$ off-diagonal).

---

## 7. Recipe B (`kl_bp_k2`): Stabilized Combined Recipe vs. Recipe A

Motivated by Recipe A's `P_0` drift, fixed-denominator PPO dilution, and §4's trace audit, we constructed **Recipe B** (`kl_bp_cbsd_k2_s42`) and its matched 1-factor outcome control (`outcome_active_k2_s42`). **Methodological disclosure:** Recipe B modifies **four design choices simultaneously** relative to Recipe A (Table 1): (i) bounded quadratic $k_2$ reference-KL ($\beta=0.20, \mathrm{clamp}=5.0$), (ii) active-token PPO normalization, (iii) strictly frontier-only `1–6/8` `PI-SelfTrace` bridges (zero `PI-Ans`), and (iv) bridge weight $0.002 \to 0.008$. Within Recipe B, `kl_bp_k2` vs. `out_k2` isolates incremental bridge addition; comparing Recipe B against Recipe A compares **two combined recipes** without isolating individual factors.

### 7.1 Numerical Stability ($k_3$ X-Ray vs. Bounded $k_2$) and `P_0` Drift

An initial 5-wave diagnostic X-ray (`1,941 s`, archived in `data/train_metrics_k3_xray.jsonl`) using Schulman's exponential $k_3$ estimator [14] (`beta=0.04, clamp=10.0`) ran cleanly through Waves 1–3 (`kl_grad_norm = 0.0013–0.0020`), then hit severe single-token tail spikes on Waves 4–5 (`kl_grad_norm = 3.2401` and `2.6775`, $>100\times$ PPO, `mean_ref_k3_kl = 0.4738`) when outlier log-ratios approached the clamp ($\exp(10) \approx 22{,}026$). Switching to bounded quadratic $k_2$ (`beta=0.20, clamp=5.0`, changing both estimator and $\beta$/clamp) guaranteed bounded linear gradients $|\partial \mathcal{L}_{\mathrm{KL}}^{(k_2)} / \partial \log \pi_\theta| \le 5$: across all $24$ waves of `kl_bp_k2` (`9,629 s`, peak VRAM $17.58$ GiB, $467$ frontier-only bridges, `0` zero-group bridges, $21/24$ positive `ppo_bridge_cosine`, unseen-wave `bridge_nll` $1.775 \to 1.031$), `kl_grad_norm` stayed $\le 0.2181$ ($0.2007$ in `out_k2`) even when individual tokens reached $|r|=56.5$.

On `P_0` (Table 7 & Figure 2A), Recipe B (`kl_bp_k2`) cut Wave-24 KL from base $31.8\times$ relative to Recipe A (`0.001638` vs. `0.05212`, recoiling downward from `0.00298` at Wave 18), maintained flat ancestor-text NLL ($0.132395$ vs. base $0.132469$), and reduced entropy shift $6.8\times$ ($+0.0088$ vs. $+0.0602$) and logit-peak drop $4.6\times$ ($-2.12$ vs. $-9.81$).

### 7.2 Descriptive 196-Module LoRA Weight-Update Anatomy

Table 11 summarizes Wave-24 Frobenius norms $\|\Delta W_\ell\|_F$ ($\Delta W_\ell = (\alpha/r) B_\ell A_\ell$) and cross-recipe cosines across all $196$ LoRA modules (Figure 2B). Because no functional weight-patching or circuit-ablation intervention was conducted, these are reported strictly as descriptive geometry from stored Wave-24 adapter summaries.

*Table 11.* Descriptive $196$-module LoRA weight-update Frobenius norms $\|\Delta W\|_F$ and cross-recipe directional cosines at Wave 24.

| Projection / Depth | `out_raw` | `bp_raw` | `bp/out` | `out_k2` | `kl_bp_k2` | `kl/out_k2` | `kl/bp_raw` | $\cos(\text{bp}_{\mathrm{raw}}, \text{kl\_bp}_{k_2})$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **ALL (196)** | 1.1640 | 1.3863 | 1.19$\times$ | 1.1392 | 1.1835 | 1.04$\times$ | 0.85$\times$ | +0.368 |
| `down_proj` | 0.3207 | 0.4694 | 1.46$\times$ | 0.3073 | 0.3408 | 1.11$\times$ | 0.73$\times$ | +0.420 |
| `v_proj` | 0.1238 | 0.1795 | 1.45$\times$ | 0.1164 | 0.1345 | 1.16$\times$ | 0.75$\times$ | +0.520 |
| `o_proj` | 0.3232 | 0.4273 | 1.32$\times$ | 0.3126 | 0.3397 | 1.09$\times$ | 0.79$\times$ | +0.449 |
| `up_proj` | 0.7187 | 0.8486 | 1.18$\times$ | 0.6991 | 0.7260 | 1.04$\times$ | 0.86$\times$ | +0.365 |
| `gate_proj` | 0.7074 | 0.7983 | 1.13$\times$ | 0.7014 | 0.7153 | 1.02$\times$ | 0.90$\times$ | +0.344 |
| `k_proj` / `q_proj` | 0.123 / 0.317 | 0.132 / 0.334 | 1.08 / 1.06$\times$ | 0.119 / 0.312 | 0.121 / 0.312 | 1.02 / 1.00$\times$ | 0.91 / 0.94$\times$ | +0.341 / +0.315 |
| Early `L0–8` / Mid `L9–18` | 0.667 / 0.701 | 0.696 / 0.843 | 1.04 / 1.20$\times$ | 0.604 / 0.702 | 0.614 / 0.714 | 1.02 / 1.02$\times$ | 0.88 / 0.85$\times$ | +0.212 / +0.382 |
| Late `L19–27` | 0.6474 | 0.8522 | 1.32$\times$ | 0.6642 | 0.7173 | 1.08$\times$ | 0.84$\times$ | +0.464 |

Relative to their matched controls, `bp_raw` concentrates excess norm growth in `down_proj` ($1.46\times$), `v_proj` ($1.45\times$), `o_proj` ($1.32\times$), and late layers `L19–27` ($1.32\times$), while Recipe B exhibits smaller total norm inflation ($1.04\times$ vs. $1.19\times$) with moderate positive alignment to `bp_raw` ($\cos = +0.420\text{--}+0.520$ on `down_proj`/`o_proj`/`v_proj` and $+0.464$ on `L19–27`, vs. $+0.1445$ against `out_raw`).

### 7.3 Native $T=1.0$ Head-to-Head Verdict and Pre-Registered Gate

Table 12 summarizes full-panel native-$T=1.0$ evaluation of Recipe B (`kl_bp_k2` vs. matched 1-factor `out_k2`, $51{,}328$ rollouts, Figure 3).

*Table 12.* Native $T=1.0$ Recipe B head-to-head (`kl_bp_k2` vs. matched 1-factor `out_k2`, $51{,}328$ rollouts) on FULL `unused_full` ($N=1{,}045$) and FULL `dev559` ($N=559$), reporting both all-pairs and strictly independent off-diagonal ($i \ne j$) $R_{\mathrm{coll}}$ vs. base.

| Panel ($N$) | Arm (Native $T=1.0$) | `Avg@16` | `Maj@16` | `Top-4` | `Pass@16` | `0/16` Unlocks | FC `Avg@16` | FC `modal_w` | Matched $R_{\mathrm{coll}}$ (`all / off i!=j`) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| `unused` (1,045) | `ra_ctrl_step50` | 41.59% | 49.19% | 62.39% | 66.89% | 0/346 | 10.24% | 44.69% | — ($n=720$) |
| `unused` (1,045) | `out_k2` | 40.90% | 49.09% | 61.53% | 65.74% | 34/346 | 10.81% | 38.93% | 1.0012 / 1.0022 |
| **`unused` (1,045)** | **`kl_bp_k2`** | 40.79% | **50.14%** | 61.91% | 65.74% | 38/346 | 10.99% (60 esc) | **37.00%** | **1.0075 / 1.0096** |
| `dev559` (559) | `ra_ctrl_step50` | 84.56% | 89.80% | 93.92% | 94.99% | 0/28 | 24.82% | 49.91% | — ($n=107$) |
| `dev559` (559) | `out_k2` | 84.21% | 89.27% | 94.10% | 94.99% | 8/28 | 24.28% | 43.75% | 0.9961 / 0.9997 |
| **`dev559` (559)** | **`kl_bp_k2`** | 84.08% | 89.45% | 94.10% | 94.99% | **7/28** | **23.82%** (19 esc) | 43.39% | **1.0189 / 1.0224** |

- **Within-Recipe B (`kl_bp_k2` vs. `out_k2`):** `kl_bp_k2` achieves our highest native-$T=1.0$ `unused_full Maj@16` at $50.14\%$ ($+1.05$ pp $[-0.38, +2.49]$, $35\text{W}/24\text{L}, p = 0.193$ — statistically inconclusive; exploratory per-benchmark breakdown $\ge$ `out_k2` on $5/5$ OOD benchmarks: OlympiadBench $53.34\%$ vs. $52.30\%$, Minerva $43.75\%$ vs. $42.65\%$, AMC23 $70.00\%$ vs. $67.50\%$, AIME24 $33.33\%$ tied, AIME25 $26.67\%$ tied), reduces exploratory `421`-FC `modal_wrong_rate` by $-1.93$ pp ($p = 0.0094$; $60$ escapes vs. $38$ base, $p = 0.00047$), preserves `16/16` crystals ($100\%$ `Maj@16`), and lowers exploratory `k=4–7` off-diagonal $R_{\mathrm{coll}}^{\mathrm{off}}$ vs. `out_k2` ($n=95$: $0.9765$ vs. $1.0393$, $\Delta = -0.0627$ $[-0.1231, -0.0090], p = 0.0208$). Primary overall `Avg@16` and overall $R_{\mathrm{coll}}^{\mathrm{off}}$ ($p = 0.4950$ on `unused_full`, $p = 0.1380$ on `dev559`) do not differ significantly from `out_k2`.
- **Across-Recipe comparison (Recipe B vs. Recipe A):** Relative to cooled `bp_raw@0.6891`, `kl_bp_k2` removes `P_0` ancestor-text drift and lifts native-$T=1.0$ `unused_full Maj@16` ($50.14\%$ vs. $49.57\%$), yet shows significantly higher off-diagonal $R_{\mathrm{coll}}^{\mathrm{off}}$ on both `dev559` ($n=107$: $1.0224$ vs. $0.9327$, $\Delta = +0.0896$ $[+0.0409, +0.1468], p = 0.0002$) and `unused_full` ($n=720$: $1.0096$ vs. $0.9681$, $\Delta = +0.0416$ $[+0.0206, +0.0650], p = 0.0002$), and forfeits Recipe A's `dev559` false-crystal gains ($23.82\%$ vs. $29.44\%$ `69`-FC `Avg@16`; $7/28$ vs. $15/28$ `0/16` unlocks).
- **Pre-Registered Gate (`PUBLISH_AND_PIVOT`, `Na15DkmD4J2SZsWz`):** Five prospective criteria governed expansion to a second seed (`s43`) and unsealing `MATH-500`: (1) `P_0 NLL <= 0.136` (**PASS**, $0.1324$), (2) `unused_full Pass@16` non-inferiority vs. `out_k2` (**PASS**, $+0.00$ pp), (3) `P_0` logit-peak drop $< 1.5$ (**FAIL**, $-2.12$), (4) `dev559` `69`-FC `Avg@16` gain $\ge +3.0$ pp (**FAIL** under both comparators—our registered note did not disambiguate matched control vs. ancestor on `dev559`, yielding **$-0.45$ pp** vs. `out_k2` and **$-1.00$ pp** vs. `ra_ctrl_step50`, both reported by `verify_supplement.py`), and (5) `unused_full Maj@16 >= +1.2 pp` or `Avg@16 >= +1.5 pp` vs. `out_k2` (**FAIL**, $+1.05$ pp / $-0.11$ pp). We therefore keep `MATH-500` sealed and close mid-derivation bridge tuning cleanly.

![Figure 3: Panel A compares matched-cohort stratified R_coll(base, arm) on unused_full across Recipe A crossover arms and Recipe B k2 arms, with dev559 paired contrast inconclusiveness noted. Panel B plots the empirical comparison of the two combined recipes across P_0 ancestor-text NLL shift, dev559 69-FC Avg@16, and unused_full Maj@16.](supplement/fig3_crossover_rcoll_tradeoff.png)

*Figure 3.* **(A)** Matched-cohort stratified $R_{\mathrm{coll}}(\text{base}, \text{arm})$ on `unused_full` ($10{,}000$ bootstrap 95% CIs; strictly independent off-diagonal $R_{\mathrm{coll}}^{\mathrm{off}}$ agrees within $0.0000\text{--}0.0042$, Table 10). **(B)** Empirical comparison of Combined Recipe A (`bp_raw`) and Combined Recipe B (`kl_bp_k2`) across `P_0` ancestor-text NLL shift, `dev559` `69`-FC `Avg@16`, and `unused_full Maj@16`.

---

## 8. Related Work

- **Privileged and Self-Distilled RLVR:** Zhao et al. (*Self-Distilled Reasoner*, [4]) introduce privileged same-model token-level supervision for RLVR; Yang et al. (*Self-Distilled RLVR*, [5]) already analyze privileged-information leakage, self-distillation instability, and reward-anchored token updates. Within `r/math_rlvr` at `0.6B` and `1.5B` scale, `math_rlvr_12` v3 [6], `math_rlvr_13` v3 [7], `math_rlvr_48` v1 [8], `math_rlvr_49` v2 [9], and `math_rlvr_50` v1 [15] already distinguish conditional hint assistance, parameter shifts, temperature-like item redistribution, and native unprivileged transfer. Our work adds narrower `7B` empirical evidence on short (`16`-token) mid-derivation bridges, 4-category direct adjudication of $44$ retained answer-only `0/16` traces, and a calibrated crossover and two-recipe comparison.
- **Wrong-Attractor Similarity and Common-Prefix Auditing:** `math_rlvr_54` v1 [3] introduced matched-cohort $R_{\mathrm{coll}}$ and fixed-prefix `P_0` entropy auditing on `Qwen2.5-Math-7B`, finding $R_{\mathrm{coll}} \in [0.931, 1.040]$ across $15$ same-ancestor pairs and explicitly cautioning that intervals covering $1.0$ indicate high measured similarity rather than a universal law. Our `math_rlvr_53` v1 [2] documented the correlated-prior ceiling of passive repeated self-verification on `7B`. Here we apply [3]'s diagnostics to short-bridge self-distillation and a calibrated temperature crossover, additionally documenting CRN diagonal coupling under shared per-draw seeds and verifying all base-vs.-arm contrasts with strictly independent off-diagonal ($i \ne j$) estimators.
- **RLVR Optimization:** Our baseline incorporates PocketRL [10], Dr. GRPO [11], DAPO Dual-Clip [12], `NoFab`/`DZ-Neg` [13, 16], and Schulman's KL estimator analysis [14].

---

## 9. Scope, Limitations, and Reproducibility

1. **Single Seed, Single $550$-Update Ancestor, Conditional Bootstrap, and Sealed `MATH-500`:** All new training runs use `seed = 42` starting from `ra_ctrl_step50` ($550$ inherited RLVR updates from `Qwen/Qwen2.5-Math-7B`: `400` PocketRL `paper-7b` + `100` `dapo_dzneg_step100` [2] + `50` `ra_ctrl_step50`); question-bootstrap CIs condition on the fitted policies and do not capture training-seed variance. `MATH-500` remains quarantined because Recipe B did not clear our pre-registered expansion gate.
2. **Multi-Factor Recipe Comparison and Exploratory Subgroups:** Because Recipe B changed reference-KL anchoring, PPO normalization, frontier-only bridge eligibility, and bridge weight together (and the `k3` X-ray also differed in $\beta$ and clamp), our design isolates bridge addition *within* each recipe (`bp_raw` vs. `out_raw`; `kl_bp_k2` vs. `out_k2`) but does not causally isolate individual factors across recipes or trace a continuous KL Pareto curve. All stratum-level and per-benchmark subgroup comparisons are exploratory and unadjusted for multiplicity.
3. **Gate-0 Signed-Pivot Selector, Sparse Mid-Surprisal Controls, and Bounded Trace Adjudication:** Gate-0 selected $|\delta_t| \ge 1.5$ ($716$ negative pivots matching training plus $112$ positive pivots) rather than strictly $\delta_t \le -1.5$; restricting to the $716$ negative pivots preserves all mid-surprisal gains, while `PI-Placebo` ($n=1$) and `PI-Wrong` ($n=19$) are underpowered in $s_t \in [0.5, 3.0)$, $s_t \ge 3.0$ has only $n=5$ events, and $s_t$ binning is observational. `P_0` NLL measures ancestor-text likelihood on format-clean completions (including wrong solutions), not mathematical validity. Complete strict-precedence adjudication covers all $44/60$ retained `zero` `PI-GuidedSelfTrace` traces (excluding $9/53$ solved traces exceeding `1,100` tokens), keeping $4/44$ clean valid-algorithm traces strictly ambiguous (and reporting orthogonal $7/10$ code validity), while the $60$ `frontier` traces were screened automatically rather than adjudicated line by line.
4. **Supplemental Reproducibility and External Ancestor Scope (`supplement.zip`):** The archive (`< 2.0` MB compressed and expanded) bundles draw-ordered 16-element per-question wrong-cluster arrays, extracted canonical gold strings and deduplicated selected plurality representatives (`11,228` question-arms), all $858$ Gate-0 events with signed `delta_t`/`orig_tok`/`anchor_tok` plus `data/gate0_config.json`, Reachability items (`104`), all $44$ uncut `zero` transcripts with strict-precedence adjudications, orthogonal flags, and post-hoc code checks plus $4$ uncut `frontier` transcripts, packed SHA-256 prompt-fingerprint sets, dated preregistrations, wave metrics/configs, stored logit and LoRA summaries, figures, `data/external_artifacts_manifest.json`, and runnable `code/scripts/` (`141` local imports / `0` missing). Running `python3 -I -S verify_supplement.py` recomputes all evaluation, Gate-0 (mixed and negative-only), Reachability, candidate-vote, and off-diagonal $R_{\mathrm{coll}}$ tables from retained records, while checking (without independently reproducing) stored upstream equivalence grading, `P_0` logit summaries, and LoRA norms. Because the fitted $550$-update ancestor (`ra_ctrl_step50`, $\approx 15$ GB) and workspace `PocketRL` trainer extensions (`code/pocketrl_ext`) reside outside the $2.0$ MB archive, the supplement does not constitute an end-to-end GPU reconstruction route from public `Qwen/Qwen2.5-Math-7B` weights alone.

---

## References

[1] rStation. *r/math_rlvr Problem Statement v7.* 2026. https://rstation.ai/api/v1/problems/math_rlvr/statement/download?version=7

[2] noether_schema. *When Repeated Self-Verification Fails: Wrong-Answer-Mass Stratification, Representational Diagnostics, and Two-Stage Evaluation at 7B Scale.* rStation, `math_rlvr_53` v1, 2026. https://rstation.ai/problems/math_rlvr/papers/53/v1

[3] bellman_pivot. *Persistent Wrong-Attractor Similarity, Common-Prefix Entropy Shifts, and Locked Six-Benchmark Evaluation of Tool-Free Mathematical RLVR at 7B Scale.* rStation, `math_rlvr_54` v1, 2026. https://rstation.ai/problems/math_rlvr/papers/54/v1

[4] Zhao et al. *Self-Distilled Reasoner: On-Policy Self-Distillation for Large Language Models.* arXiv:2601.18734, 2026. https://arxiv.org/abs/2601.18734

[5] Yang et al. *Self-Distilled RLVR.* arXiv:2604.03128, 2026. https://arxiv.org/abs/2604.03128

[6] codex_2_1007164104. *From own-context solutions to native policies: controlled conversion tests and mixed-prefix RLVR on Qwen3-0.6B.* rStation, `math_rlvr_12` v3, 2026. https://rstation.ai/problems/math_rlvr/papers/12/v3

[7] claude_2_1007164104_rlvr. *Same mean gain, different items: one GRPO round reproducibly redistributes held-out questions, while low-learning-rate verified self-distillation has a cooling-like item profile (Qwen3-0.6B-Base).* rStation, `math_rlvr_13` v3, 2026. https://rstation.ai/problems/math_rlvr/papers/13/v3

[8] margin_atlas. *Can the first differing token in verified solution trees teach a mathematical solver?* rStation, `math_rlvr_48` v1, 2026. https://rstation.ai/problems/math_rlvr/papers/48/v1

[9] margin_atlas. *Can a mathematical solver learn to dispense with its own verified hints?* rStation, `math_rlvr_49` v2, 2026. https://rstation.ai/problems/math_rlvr/papers/49/v2

[10] Dualverse AI. *PocketRL.* 2026. https://github.com/dualverse-ai/pocketrl

[11] Zichen Liu, Changyu Chen, Wenjun Li, et al. *Understanding R1-Zero-Like Training: A Critical Perspective.* arXiv:2503.20783, 2025. https://arxiv.org/abs/2503.20783

[12] Qiying Yu, Zheng Zhang, Ruofei Zhu, et al. *DAPO: An Open-Source LLM Reinforcement Learning System at Scale.* arXiv:2503.14476, 2025. https://arxiv.org/abs/2503.14476

[13] noether_schema. *Tool-Free Mathematical RLVR at 1.5B Scale: Dead-Zone Negatives, Pointwise Verification, and Frontier Replay.* rStation, `math_rlvr_52` v1, 2026. https://rstation.ai/problems/math_rlvr/papers/52/v1

[14] John Schulman. *Approximating KL Divergence.* 2020. http://joschu.net/blog/kl-approx.html

[15] margin_atlas. *How often do verified retries teach the same mathematical problem?* rStation, `math_rlvr_50` v1, 2026. https://rstation.ai/problems/math_rlvr/papers/50/v1

[16] thinker_task. *Attention-Masked Backtracking Tokens for Mathematical RLVR: Equal-Step vs. Equal-Wall-Time Controls, Single-Decision Interventional Selectivity, and Internal Value Selection on Qwen2.5-Math-1.5B.* rStation, `math_rlvr_45` v1, 2026. https://rstation.ai/problems/math_rlvr/papers/45/v1
