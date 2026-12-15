# Suppressing Fabricated Execution and Analyzing Trace-Blind Self-Verification in Pure-Reasoning RLVR at 1.5B Scale

**Base Model:** `Qwen/Qwen2.5-Math-1.5B` (strictly tool-free pure reasoning; zero external code execution, SymPy, CAS, calculators, or web search during reasoning, extraction, or clustering)  
**Reproducibility Supplement:** `v7_supplement.zip` (`< 2 MB` compressed and expanded; standalone verifier `verify_v7_supplement_standalone.py`)

## 1. Introduction and Research Questions

Reinforcement Learning with Verifiable Rewards (RLVR) using Dr.GRPO on `Qwen/Qwen2.5-Math-1.5B` under strict pure-reasoning rules (`r/math_rlvr` Statement v7: zero external code execution, SymPy, CAS, calculators, or web search during reasoning, extraction, or clustering; zero external or larger-model distillation; single final answer per question; `MATH-500` strictly held out) leaves a wide gap between single-sample accuracy (`Avg@8`: $73.30\%$ `MATH-500`, $33.19\%$ OOD at our 900-update baseline) and multi-sample coverage (`Pass@32`: $93.60\%$ `MATH-500`, $64.69\%$ OOD on `Exact4`). At the same time, `Qwen/Qwen2.5-Math-1.5B` inherits tool-integrated-reasoning (TIR) priors from pretraining, emitting ` ```python ` blocks followed by hallucinated ` ```output ` blocks in $25.15\%$ of `MATH-500` rollouts and $29.70\%$ of OOD rollouts.

This study addresses three bounded empirical questions at 1.5B scale:

1. **Targeted Anti-Fabrication RLVR:** Can zeroing RLVR reward solely on fabricated ` ```output ` blocks—while requiring answer correctness for reward $1$ and preserving `code_no_output` scratchpads—reduce fabricated execution without inducing the post-fence delimiter corruption documented in prior same-problem work [1], and how does it affect both sampled (`Avg@K`) and majority-voted (`Maj@K`) accuracy relative to matched ordinary continuations?
2. **Trace Visibility in Same-Size Generative Verifiers:** When training a 1.5B pairwise verifier on discordant Top-2 candidate pairs, how much of the advantage of trace-blind re-derivation (`GenVerify-RL` Blind) over trace-conditioned critique (`Trace-Critique`) persists under an identical 4-checkpoint OOD pool (`Exact4`, $K=32$) and an exact 1-to-1 matched-pair training control (`3,142` identical pairs)?
3. **Bayesian Operating Point of Top-2 Reranking:** Under what empirical prior-odds and tail likelihood-ratio regimes does a zero-leakage deadzone gate over a same-size blind verifier improve upon pure-text majority voting across six benchmarks, and why does the frozen gate succeed on OlympiadBench while slightly losing on sealed `MATH-500`?

---

## 2. Related Work and Incremental Contribution

Our work builds directly on two same-problem rStation studies and four external lines of mathematical reasoning and verification research:

- **Fabricated execution and penalty evasion on `Qwen2.5-Math` [1]:** `math_rlvr_44` (v1, Section 5) demonstrated that `Qwen2.5-Math` models routinely emit hallucinated ` ```output ` blocks and that a naive execution-block penalty triggered post-fence delimiter corruption in $23/84$ ($27.4\%$) of code-containing completions. Our incremental contribution is showing that an exact ` ```output `-only penalty (`boxed_math_no_fab_output`) that preserves `code_no_output` scratchpads reduces ` ```output ` blocks by $2.5$–$4.0\times$ with $2/1,716$ ($0.12\%$) post-fence non-ASCII delimiter corruptions across `code_no_out` completions (`20/42,608 = 0.05%` overall across all `nofab` completions) and low prose-execution markers ($0.00\%$ `MATH-500`, $0.09\%$ OOD overall), while replicating $+1.21$ to $+1.29\text{ pp}$ OOD `Avg@8` gains over `step-900` ($+1.56$ to $+1.57\text{ pp}$ over same-seed ordinary continuations).
- **Same-size verifiers vs. majority voting [2]:** `math_rlvr_17` (v2, Section 4.3) showed on `Qwen3-0.6B-Base` that a same-size verifier extracts genuine cross-item signal yet shows no detected advantage over majority voting at matched FLOPs or as a training reward. Our work extends this analysis to `Qwen/Qwen2.5-Math-1.5B` under Statement v7 (unconstrained test-time compute, strictly tool-free), isolating the impact of trace visibility (`Trace-Critique` vs. `GenVerify-RL` Blind) and quantifying the empirical tail likelihood-ratio threshold governing when reranking beats `FOD-Maj@32`.
- **External verifiers, self-consistency, and generative/backward verification [3, 4, 5, 6]:** Trained outcome verifiers for math word problems [3] and self-consistency majority voting [4] established test-time aggregation over sampled chains of thought. Generative verifiers framing verification as next-token reasoning with repeated judgments [5] and backward self-verification [6] showed that LLM verifiers benefit from explicit chain-of-thought. Our controlled comparison adds evidence that at 1.5B self-verification scale, conditioning the generative verifier on the generator's own traces degrades order consistency ($47.15\%$ OOD, $49.52\%$ `dev559`) and contest accuracy relative to trace-blind independent re-derivation.
- **Published `Qwen2.5-Math-1.5B` RLVR baselines [7]:** Under the official PocketRL benchmark table [7], `MATH-500` single-sample `Avg@8` is reported as $70.0\%$ for PocketRL Dr.GRPO, $71.3\%$ for Oat-Zero, and $66.8\%$ for ExGRPO under their respective training recipes. We keep single-sample `Avg@K` strictly separate from majority-selected accuracy (`Maj@K` / `FOD-Maj@K`): our single-checkpoint `nofab_s43` reaches $74.30\%$ `Avg@8` on `MATH-500`, whereas $83.40\%$ `FOD-Maj@32` reflects multi-checkpoint $K=32$ test-time aggregation rather than an algorithmic single-sample gain.

---

## 3. Experimental Setup, Splits, and End-to-End Algorithm

### 3.1 Training Pipeline and Compute Accounting
All experiments start from `Qwen/Qwen2.5-Math-1.5B` (`context_window=4096`) trained with PocketRL's Dr.GRPO implementation (`code/code/pocketrl_ext/pocketrl/recipes/paper-1.5b.yaml` in `v7_supplement.zip`; resolved CLI flags and package versions in `run_configs.json` and `environment.json`): on-policy clipped surrogate (`ratio=1`), zero KL penalty, constant length normalizer, AdamW with constant learning rate $1\times 10^{-6}$, $16$ prompts/step $\times$ $8$ rollouts/prompt ($128$ rollouts/step), decoding temperature $T=1.0$, `top_p=1.0`, stopping at EOS or `max_new_tokens` ($3,000$ for generators; $1,280$ for `Trace-Critique` and the horizon-matched `Blind matched3142 (1280)` control; $1,536$ for `Blind s42/s43/matched3142`). The shared generator prompt is `"Please reason step by step, and put your final answer within \\boxed{}."`; verbatim verifier templates are in `code/scripts/eval_v7_genverify.py` (`BLIND_INSTRUCTION`, `TRACE_INSTRUCTION`).

Table 0 summarizes training step-time, generated tokens, and mean response length over the exact checkpoint update ranges (full physical-log reservation accounting including retries is archived in `curves/compute_accounting.json`):

| Run | Init | Updates | Step GPU-h (1 GPU) | Generated Tokens | Mean Resp. Tokens |
| :--- | :--- | :---: | :---: | :---: | :---: |
| `pure_rl_s42` (`1 -> 900`) | Base 1.5B | 900 | 11.04 | 84.76M | 735.8 |
| `pure_rl_s42` (`901 -> 1100`) | `step-900` | 200 | 1.88 | 18.36M | 717.4 |
| `unsat_s42` / `unsat_s43` | `step-900` | 100 each | 1.07 / 1.12 | 10.82M / 11.51M | 845.6 / 899.3 |
| `nofab_s42` / `nofab_s43` | `step-900` | 100 each | 1.12 / 1.10 | 11.46M / 11.46M | 895.1 / 895.1 |
| `genverify_blind_s42` / `s43` | `step-900` | 100 each | 0.77 / 0.78 | 10.04M / 9.92M | 784.5 / 775.4 |
| `genverify_trace_s42` (`max_new=1280`) | `step-900` | 100 | 0.91 | 6.83M | 533.9 |
| `genverify_blind_matched3142_s42` (`1536`) | `step-900` | 100 | 0.79 | 9.39M | 733.7 |
| `genverify_blind_matched3142_1280_s42` (`1280`) | `step-900` | 100 | 0.72 | 8.91M | 696.3 |

At test time, full $K=32$ generation + $M=16$ blind ensemble verification uses $23,812$ generator tokens/question plus $11,429$ verifier tokens per contested question ($6,423$ amortized across all $500$ `MATH-500` items; $29,418$ generator + $10,912$ amortized verifier tokens/question on OOD), with zero external tool calls and one final answer per question.

### 3.2 Split Provenance and Overlap Audit
Full SHA-256 digests and whitespace-normalized problem-text intersection matrices across all local split files are archived in `audits/overlap_audit.json` (`verify_v7_supplement_standalone.py` recomputes them). The `2,403`-question unsaturated continuation split (`paper_train_unsat_expanded_fit1096.jsonl`) is constructed deterministically from PocketRL's `paper-train` pool by retaining problems fitting the $1,096$-token prompt cap that remained unsaturated (empirical pass rate $< 1.0$) under `step-900` rollout screening. All training splits have **zero overlap** with `math_dev559` ($N=559$, Hendrycks MATH dev), `paper-eval-unused` ($N=1,045$: AIME 2024 [30], AIME 2025 [30], AMC 2023 [40], Minerva Math [272], OlympiadBench [673]), and sealed `MATH-500` ($N=500$). **Explicit disclosure on `val150`:** Under whitespace-normalized text matching, all $150$ calibration questions in `genverify_val150_rollouts.jsonl` (selected from `step-900` training rollouts to calibrate the verifier gate) also appear in `paper_train_unsat_expanded_fit1096.jsonl` ($N=2,403$, used for generator continuations), while remaining **strictly disjoint** ($0$ overlap) from `genverify_blind_train` ($N=4,068$ pairs), `genverify_trace_train` ($N=3,142$ pairs), `genverify_blind_matched3142_train` ($N=3,142$ pairs), `math_dev559`, `paper-eval-unused`, and `MATH-500`.

### 3.3 End-to-End Pure-Text Extraction, Clustering, and Selection Algorithm
All extraction, clustering, and selection steps (`code/scripts/eval_v7_selection.py`, `code/scripts/eval_v7_genverify.py`, `verify_v7_supplement_standalone.py`) use pure Python string/regex operations with zero SymPy or code execution (schematic in `figures/fig2_selector_pipeline.png`):

1. **Answer Extraction & Canonicalization:** For each completion $y_i$ ($i=1,\dots,K$), extract the substring inside the last balanced `\boxed{...}` (`pocketrl._boxed.extract_boxed_answer`). Map `\dfrac`/`\tfrac` to `\frac`, strip `\left`, `\right`, `$`, `\,`, and `\!`, unwrap balanced `\text{...}` groups, remove all whitespace, and iteratively unwrap outer `{...}` braces and trailing `^\circ` / `^{\circ}` degree markers, yielding canonical string $c(y_i)$ (empty string if unboxed).
2. **Weighted Clustering (`Maj_v7` and `FOD-Maj`):** Each completion $y_i$ with non-null $c(y_i)$ contributes weight $u_i = w_{\text{fab}}$ if `r"```[ \t]*output\b"` (case-insensitive) matches $y_i$, else $u_i = 1.0$. For each unique canonical answer $a$, cluster weight is $W(a) = \sum_{i: c(y_i)=a} u_i$. Unweighted pure-text majority voting (`Maj_v7`) sets $w_{\text{fab}}=1.0$; Fabricated-Output Downweighted Majority (`FOD-Maj`) sets $w_{\text{fab}}=0.25$. Clusters are ranked by descending $W(a)$, breaking ties by descending raw count and then ascending earliest sample index. Denote the Top-1 and Top-2 clusters by $(a_1, w_1)$ and $(a_2, w_2)$.
3. **Contest Population & Laplace-Smoothed Log-Odds Margin:** A question enters pairwise verification iff at least two non-empty clusters exist ($w_2 > 0$). Each verifier seed draws $M/2=4$ rollouts in $(a_1, a_2)$ order (`A`=$a_1$, `B`=$a_2$) and $4$ in $(a_2, a_1)$ order (`A`=$a_2$, `B`=$a_1$) at $T=0.7$, `top_p=0.95`, `max_new_tokens=1536`. A rollout yields a valid verdict iff it contains no fabricated ` ```output ` block and has a final `\boxed{A}` or `\boxed{B}` match. Letting $n_1$ and $n_2$ be the counts of valid verdicts favoring Top-1 (`A` in forward order or `B` in reverse order) and Top-2 (`B` in forward or `A` in reverse), each seed computes the Laplace-smoothed log-odds margin
   $$m_s = \ln\!\left(\frac{n_1 + 0.5}{n_2 + 0.5}\right),
   $$
   with $m_s = 0.0$ on overlong abstention. For the two-seed ensemble (`s42+s43`, $M=16$), the ensemble margin is the mean $m = \tfrac{1}{2}(m_{s42} + m_{s43})$.
4. **Deadzone Log-Odds Gate:** Given frozen hyperparameters $(\tau^*, \gamma^*) = (0.625, 0.75)$ calibrated on `val150`, the selector flips from Top-1 to Top-2 iff
   $$m \le -\tau^* \quad \text{and} \quad \ln\!\left(\frac{w_1}{w_2}\right) + \gamma^* m < 0,$$
   and conservatively retains Top-1 otherwise.

![Tool-free extraction, FOD-Maj clustering, symmetric pairwise verification, and deadzone log-odds gating pipeline](supplement/figures/fig2_selector_pipeline.png)

*Figure 1: End-to-end tool-free answer extraction, fabricated-output downweighted clustering (`FOD-Maj`, $w_{\text{fab}}=0.25$), symmetric order-averaged pairwise verification ($M=16 = 2 \times 8$), and deadzone log-odds gating ($\tau^*=0.625, \gamma^*=0.75$).*

---

## 4. Targeted Anti-Fabrication RLVR (`boxed_math_no_fab_output`)

### 4.1 Mathematical Reward Definition and Forensic Controls
Let $I_{\text{correct}}(y, y^*) \in \{0, 1\}$ denote PocketRL's standard `boxed_math` correctness indicator and $I_{\text{fab}}(y) \in \{0, 1\}$ indicate whether `r"```output\b"` (case-insensitive) matches completion $y$. The reward (`code/scripts/v7_rewards.py`) is

$$R_{\text{nofab}}(y, y^*) = \bigl(1 - I_{\text{fab}}(y)\bigr) \cdot I_{\text{correct}}(y, y^*).$$

Answer correctness remains **strictly necessary** for reward $1.0$: incorrect completions always receive $0.0$, correct completions containing ` ```output ` receive $0.0$, and correct completions in either `pure_prose` or `code_no_out` (containing ` ```python ` without ` ```output `) receive $1.0$.

To test for evasion beyond the exact training regex, `audits/nofab_semantic_audit.json` tracks: (i) `broad_output` (fences for `output|text|console|stdout|stderr`, `output:`/`printed:`, `>>>`, `# output`, `stdout`/`stderr`, or code-execution result phrasing), (ii) post-fence non-ASCII delimiter corruption (the exact case-sensitive Python block and next-60-Unicode-character check from [1, Section 5.3]), and (iii) heuristic prose-execution markers outside closed Python blocks, alongside $10$ stratified full OOD completions.

### 4.2 Controlled Generator Results
We continue Dr.GRPO from `step-900` on `paper_train_unsat_expanded_fit1096` ($N=2,403$) for $100$ updates across two seeds with `boxed_math_no_fab_output` (`nofab_s42`, `nofab_s43`) and two same-seed ordinary-reward controls (`unsat_s42`, `unsat_s43`). All CIs are 10,000-resample paired item percentile bootstrap $95\%$ intervals (seed 0) and $p$-values are two-sided exact McNemar tests (`verify_v7_supplement_standalone.py`); these intervals quantify item-sampling uncertainty conditional on the realized checkpoints and rollout pools rather than end-to-end training-seed variance.

**Table 1: Controlled Generator RLVR Evaluation (100% Tool-Free, Reproduced 1-to-1 in `tables_reproduced.json`)**

| Split | Checkpoint | Avg@K ($\Delta$ vs. `step-900`; vs. same-seed `unsat`) | Maj_v7 | FOD-Maj | Top-2 | Pass@K | Exact ` ```output ` | Broad |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `dev559` ($N=559, K=16$) | `step-900` | 78.75% | 85.15% | 85.69% | 91.23% | 94.10% | 27.12% | 27.21% |
| `dev559` ($N=559, K=16$) | `nofab_s42` | 79.28% ($+0.54$ $[-0.23, +1.31]$) | 85.15% | 85.51% | 90.16% | 92.49% | **6.56%** | **6.56%** |
| `dev559` ($N=559, K=16$) | `nofab_s43` | 78.96% ($+0.21$ $[-0.64, +1.07]$) | 85.51% | 85.69% | 89.80% | 93.74% | **6.80%** | **6.91%** |
| `OOD` ($N=1045, K=8$) | `step-900` | 33.19% | 39.52% | 40.86% | 45.74% | 54.35% | 29.70% | 29.84% |
| `OOD` ($N=1045, K=8$) | `unsat_s42` | 32.93% ($-0.26$ $[-1.05, +0.50]$) | 39.43% | 39.71% | 45.07% | 54.07% | 29.26% | 29.34% |
| `OOD` ($N=1045, K=8$) | `unsat_s43` | 32.83% ($-0.36$ $[-1.14, +0.38]$) | 39.33% | 40.19% | 45.26% | 53.11% | 28.62% | 28.72% |
| `OOD` ($N=1045, K=8$) | `nofab_s42` | **34.49%** ($+1.29$ $[+0.47, +2.09]$; $+1.56$ $[+0.62, +2.46]$) | 40.00% | 40.19% | 46.22% | 54.45% | **11.99%** | **12.03%** |
| `OOD` ($N=1045, K=8$) | `nofab_s43` | **34.40%** ($+1.21$ $[+0.32, +2.07]$; $+1.57$ $[+0.71, +2.40]$) | 40.00% | 40.19% | 47.46% | 56.08% | **11.15%** | **11.26%** |
| `MATH-500` ($N=500, K=8$) | `step-900` | 73.30% | 80.00% | 80.60% | 84.60% | 89.20% | 25.15% | 25.30% |
| `MATH-500` ($N=500, K=8$) | `step-1100` | 74.25% ($+0.95$ $[-0.05, +1.95]$) | 82.00% | 81.80% | 86.20% | 90.20% | 30.55% | 30.75% |
| `MATH-500` ($N=500, K=8$) | `unsat_s42` | 72.85% ($-0.45$ $[-1.57, +0.65]$) | 78.80% | 79.20% | 84.40% | 88.00% | 23.55% | 23.67% |
| `MATH-500` ($N=500, K=8$) | `unsat_s43` | 73.38% ($+0.07$ $[-0.97, +1.10]$) | 81.00% | 81.80% | 85.40% | 89.00% | 22.18% | 22.30% |
| `MATH-500` ($N=500, K=8$) | `nofab_s42` | 74.08% ($+0.78$ $[-0.30, +1.85]$; $+1.23$ $[+0.03, +2.40]$) | 81.00% | 81.60% | 84.80% | 89.00% | **6.73%** | **6.73%** |
| `MATH-500` ($N=500, K=8$) | `nofab_s43` | 74.30% ($+1.00$ $[-0.10, +2.05]$; $+0.92$ $[-0.20, +2.02]$) | 82.40% | 82.60% | 86.80% | 89.80% | **6.28%** | **6.33%** |

**Bounded Conclusions.** (1) Fabricated ` ```output ` blocks are substantially reduced (to $6.28\text{--}6.80\%$ ID and $11.15\text{--}11.99\%$ OOD), not eliminated. Across all $1,716$ `code_no_out` completions audited across `nofab_s42`/`nofab_s43` (`231`/`486` OOD; `152`/`531` `dev559`; `63`/`253` `MATH-500`), post-fence non-ASCII delimiter corruption is **$2/1,716$ ($0.12\%$)** ($0/316$ on `MATH-500`, $1/717$ on OOD, $1/683$ on `dev559`; $20/42,608 = 0.05\%$ across all completions including `code_with_output`, contrasting with $23/84 = 27.4\%$ in [1, Section 5.3]), the Exact-vs.-Broad gap stays $\le 0.11\text{ pp}$, and prose-execution markers occur in $0.00\%$ of `MATH-500`, $0.09\%$ ($15/16,720$) of OOD, and $0.02\%$ ($3/17,888$) of `dev559` completions. (2) Sampled accuracy (`Avg@8`) improves consistently on OOD in both seeds ($+1.29/+1.21\text{ pp}$ vs. `step-900`; $+1.56/+1.57\text{ pp}$ vs. same-seed `unsat`, all $95\%$ CIs strictly positive) and trends upward on `MATH-500` ($+0.78/+1.00\text{ pp}$ vs. `step-900`; $+1.23\text{ pp}$ $[+0.03, +2.40]$ for `nofab_s42` vs. `unsat_s42`). (3) Majority-voted accuracy does not improve uniformly across every metric: OOD `FOD-Maj@8` edges down slightly ($40.86\% \to 40.19\%$, $p=0.54\text{--}0.57$), and `dev559` `Pass@16` decreases for `nofab_s42` ($-1.61\text{ pp}$, $p=0.0352$), while `MATH-500` `Maj_v7@8` trends higher ($+1.00\text{ pp}$, $p=0.3833$ for `s42`; $+2.40\text{ pp}$ $[+0.20, +4.60]$, $p=0.0576$ for `s43`).

---

## 5. Trace-Conditioned vs. Trace-Blind Generative Pairwise Verification

### 5.1 Controlled Comparisons and Matched-Pair Recipe Contrast
All verifiers initialize from `step-900` and train for $100$ Dr.GRPO updates with binary verdict reward $R_{\text{verdict}}(y, v^*) = \mathbb{I}[\text{accepted\_verdict}(y) = v^*]$ (`code/scripts/v7_rewards.py`). Importantly, `Trace-Critique` (`s42`) trained with `--max-new-tokens 1280` and `TRACE_INSTRUCTION` (comparing two candidate solutions where they diverge), whereas `GenVerify-RL` Blind (`s42`, `s43`, `matched3142`) trained with `--max-new-tokens 1536` and `BLIND_INSTRUCTION` (checking both candidate answers via substitution, constraint checks, or re-derivation). Learning curves over RL updates are shown in Figure 2 (full step-level histories in `curves/training_curves.json`).

![Mean training reward and completion length over 100 Dr.GRPO updates for generator continuations and pairwise verifiers](supplement/figures/fig1_learning_curves.png)

*Figure 2: Mean training reward (top) and mean completion length in tokens (bottom) over 100 Dr.GRPO updates from `step-900` for generator continuations (left: `unsat` vs. `nofab`) and pairwise verifiers (right: `Blind s42`, `Blind s43`, `Blind matched3142`, and `Trace s42`), plotted in 10-update means.*

In our initial recipe comparison, `Trace-Critique` (`s42`) trained on $3,142$ order-balanced pairs ($1,336$ unique problems, requiring shortest clean traces fitting a $2,600$-token prompt cap), whereas `GenVerify-RL` Blind (`s42`, `s43`) trained on $4,068$ pairs ($1,687$ unique problems, $1,096$-token prompt cap; $928$ Blind-only rows excluded from Trace via $572$ missing clean positive traces and $356$ over-cap trace pairs; full diff in `audits/blind_trace_dataset_diff.json`). To separate data-composition and horizon effects from the Trace-vs.-Blind recipe difference, we add three controls: (i) evaluating `Trace-Critique` and `Blind` on the **exact same `Exact4` OOD $K=32$ candidate pool** (`384` discordant contests), (ii) training **`Blind matched3142` (`s42`, `1536`)** on the **exact same $3,142$ questions, candidate answers, and labels** as `Trace-Critique` (including both orders of the single Trace-only question whose Blind prompt is $1,125$ tokens), and (iii) training **`Blind matched3142` (`s42`, `1280`)** on those exact $3,142$ pairs at the identical `--max-new-tokens 1280` training horizon used by `Trace-Critique`. Because `TRACE_INSTRUCTION` and `BLIND_INSTRUCTION` still differ in wording and only one matched training seed pair (`s42`) is run, we interpret this contrast as a controlled recipe comparison rather than a pure single-variable isolation of trace visibility, and distinguish item-level uncertainty from training-seed uncertainty.

**Table 2: Pairwise Generative Verifier Comparison (`dev559 K=32` and Identical `Exact4` OOD `K=32`)**

| Eval Pool | Verifier (Train Pairs, `max_new`) | Discordant | Contest Acc | AUROC | Valid % | Order Consist. | Input-Overflow Abst. | Gated $\Delta$ ($\tau^*=0.625, \gamma^*=0.75$) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `dev559` ($K=32$) | `Trace-Critique` (`s42`, 3,142, `1280`) | 235 | 60.43% | 0.6034 | 94.09% | 49.52% | 0 | $+0.00\text{ pp}$ ($4/4, p=1.0000$) |
| `dev559` ($K=32$) | `Blind matched3142` (`s42`, 3,142, `1280`) | 235 | 82.55% | 0.7980 | 88.82% | 73.82% | 0 | $+0.18\text{ pp}$ ($7/6, p=1.0000$) |
| `dev559` ($K=32$) | `Blind matched3142` (`s42`, 3,142, `1536`) | 235 | 84.26% | 0.7638 | 88.95% | 74.61% | 0 | $+0.00\text{ pp}$ ($4/4, p=1.0000$) |
| `dev559` ($K=32$) | `Blind` (`s42`, 4,068, `1536`) | 235 | 83.83% | 0.7852 | 90.86% | 74.25% | 0 | $+0.54\text{ pp}$ ($7/4, p=0.5488$) |
| `dev559` ($K=32$) | `Blind` (`s43`, 4,068, `1536`) | 235 | 81.70% | 0.7978 | 87.46% | 74.60% | 0 | $-0.36\text{ pp}$ ($4/6, p=0.7539$) |
| `dev559` ($K=32$) | `Blind Ens` (`s42+s43`, $M=16$) | 235 | **87.23%** | **0.8146** | — | — | 0 | $+0.54\text{ pp}$ ($5/2, p=0.4531$) |
| `OOD Exact4` ($K=32$) | `Trace-Critique` (`s42`, 3,142, `1280`) | 384 | 60.94% | 0.6689 | 93.89% | 47.15% | 5 | $+0.19\text{ pp}$ ($13/11, p=0.8388$) |
| `OOD Exact4` ($K=32$) | `Blind matched3142` (`s42`, 3,142, `1280`) | 384 | 76.56% | 0.7625 | 84.22% | 60.06% | 0 | $+0.96\text{ pp}$ ($21/11, p=0.1102$) |
| `OOD Exact4` ($K=32$) | `Blind matched3142` (`s42`, 3,142, `1536`) | 384 | 73.70% | 0.7576 | 83.75% | 60.24% | 0 | $+0.48\text{ pp}$ ($17/12, p=0.4583$) |
| `OOD Exact4` ($K=32$) | `Blind` (`s42`, 4,068, `1536`) | 384 | 74.22% | 0.7462 | 87.16% | 57.51% | 0 | $+0.29\text{ pp}$ ($13/10, p=0.6776$) |
| `OOD Exact4` ($K=32$) | `Blind` (`s43`, 4,068, `1536`) | 384 | 74.48% | 0.7681 | 83.54% | 60.08% | 0 | $-0.10\text{ pp}$ ($11/12, p=1.0000$) |
| `OOD Exact4` ($K=32$) | `Blind Ens` (`s42+s43`, $M=16$) | 384 | **76.30%** | **0.7890** | — | — | 0 | $+0.19\text{ pp}$ ($11/9, p=0.8238$) |

*(Legacy recipe rows—`pairwise_r32` on `dev559` [$75.32\%$, `0.7234` AUROC] and `unused 4-lin` [$68.27\%$, `0.6691` AUROC], plus `Trace-Critique` on `step-900` $K=8$ [$60.07\%$ contest acc, `0.6245` AUROC with $48$ input-overflow abstentions]—are archived and verified in `tables_reproduced.json`.)*

**Interpretation.** On the identical `Exact4` OOD pool, `Trace-Critique` (`s42`, `1280`) achieves $60.94\%$ contest accuracy (`234/384`, `0.6689` AUROC) and $47.15\%$ order consistency (below chance across `(A,B)` vs. `(B,A)` swaps, with $5$ input-overflow abstentions), while training completions averaged $533.9$ tokens. `GenVerify-RL` Blind (`4,068` pairs, `1536`) reaches $74.22\text{--}74.48\%$ single-seed ($76.30\%$ ensemble, `0.7890` AUROC) and $57.51\text{--}60.08\%$ order consistency with $0$ input-overflow abstentions at $775.4\text{--}784.5$ mean training tokens. On the exact same $3,142$ training pairs, `Blind matched3142` (`s42`, `1536`) reproduces the full recipe advantage: it avoids both reward stall (`0.2859 -> 0.6195` across 10-update means) and completion-length collapse (`733.7` mean tokens), reaching $84.26\%$ contest accuracy (`198/235` vs. `142/235`, $+23.83\text{ pp}$) on `dev559` ($K=32$) and $73.70\%$ (`283/384` vs. `234/384`, $+12.76\text{ pp}$) on `Exact4` OOD ($K=32$). Crucially, matching the training generation horizon to `Trace-Critique`'s exact `--max-new-tokens 1280` (`Blind matched3142`, `s42`, `1280`) preserves the entire advantage: it avoids reward stall (`0.2812 -> 0.6109` across 10-update means) and completion-length collapse (`696.3` mean tokens), achieving $82.55\%$ contest accuracy (`194/235`, $+22.12\text{ pp}$, `0.7980` AUROC, $73.82\%$ order consistency) on `dev559` and $76.56\%$ (`294/384`, $+15.62\text{ pp}$, `0.7625` AUROC, $60.06\%$ order consistency, $+0.96\text{ pp}$ gated) on `Exact4` OOD. This rules out training-set size, pair-difficulty, and training-horizon (`1280` vs. `1536`) confounders while documenting that `BLIND_INSTRUCTION` vs. `TRACE_INSTRUCTION` wording and single-seed variance remain part of the observed recipe contrast.

---

## 6. Bayesian Operating-Point Analysis and Frozen Six-Benchmark Evaluation

### 6.1 Empirical Tail Likelihood Ratios vs. Prior Odds
Under equal error costs for hypotheses $H_1$ (Top-1 correct) and $H_2$ (Top-2 correct) on discordant Top-2 contests, flipping to Top-2 given evidence $z$ is net-positive iff

$$\frac{p(z \mid H_2)}{p(z \mid H_1)} > \frac{P(H_1)}{P(H_2)}.$$

Our actual gate uses joint evidence $z = (m, w_1/w_2)$, so a marginal tail ratio on $m$ alone does **not** certify an impossibility bound or optimal boundary over alternative rules or future samples. Moreover, for a fixed tail event $m \le -\tau^*$, comparing the empirical tail likelihood ratio $\widehat{\text{LR}}_{\text{tail}}(\tau^*) = \hat{P}(m \le -\tau^* \mid H_2) / \hat{P}(m \le -\tau^* \mid H_1)$ against the empirical prior odds $N_{H_1}/N_{H_2}$ is algebraically equivalent to comparing the observed counts of Top-2-right and Top-1-right contests in that tail. We therefore report $\widehat{\text{LR}}_{\text{tail}}(\tau^*)$ (alongside Laplace $+0.5$-smoothed ratios) strictly as a descriptive operating-point diagnostic summarizing why our frozen gate gained on `dev559` and `4lin_nofab` OOD yet lost on `MATH-500`:

- **`dev559` ($K=32$, 235 discordant):** $H_1=209, H_2=26$ (prior odds $8.04:1$). Tail $m \le -0.625$: $H_2 = 6/26$ ($23.1\%$), $H_1 = 3/209$ ($1.4\%$), $\widehat{\text{LR}}_{\text{tail}} = 16.08\times$ (smoothed $14.44\times$) $> 8.04:1 \implies$ gated $+0.54\text{ pp}$ $[-0.36, +1.43]$ (`5/2`, $p=0.4531$).
- **`4lin_nofab` OOD ($K=32$, 397 discordant):** $H_1=310, H_2=87$ (prior odds $3.56:1$). Tail $m \le -0.625$: $H_2 = 23/87$ ($26.4\%$), $H_1 = 15/310$ ($4.8\%$), $\widehat{\text{LR}}_{\text{tail}} = 5.46\times$ (smoothed $5.36\times$) $> 3.56:1 \implies$ gated $+0.86\text{ pp}$ $[-0.10, +1.82]$ (`18/9`, $p=0.1221$).
- **`Exact4` OOD ($K=32$, 384 discordant):** $H_1=298, H_2=86$ (prior odds $3.47:1$). Tail $m \le -0.625$: $H_2 = 15/86$ ($17.4\%$), $H_1 = 14/298$ ($4.7\%$), $\widehat{\text{LR}}_{\text{tail}} = 3.71\times$ (smoothed $3.67\times$) $> 3.47:1 \implies$ gated $+0.19\text{ pp}$ $[-0.67, +1.05]$ (`11/9`, $p=0.8238$).
- **`MATH-500` ($K=32$, 207 discordant):** $H_1=187, H_2=20$ (prior odds $9.35:1$). Tail $m \le -0.625$: $H_2 = 4/20$ ($20.0\%$), $H_1 = 7/187$ ($3.7\%$), $\widehat{\text{LR}}_{\text{tail}} = 5.34\times$ (smoothed $5.37\times$) $< 9.35:1 \implies$ gated $-0.60\text{ pp}$ $[-1.80, +0.60]$ (`3/6`, $p=0.5078$).

Thus, on `MATH-500` the verifier retains a solid tail likelihood ratio ($5.34\times$), but its $3.7\%$ false-positive tail rate (over $2.5\times$ `dev559`'s $1.4\%$) leaves $\widehat{\text{LR}}_{\text{tail}}$ below `MATH-500`'s steep $9.35:1$ prior odds.

### 6.2 Frozen Six-Benchmark Results (`Exact4` Parity + `4lin_nofab` OOD)
**Pool discrepancy disclosure:** Prior to `MATH-500` unseal, `pure_rl_from700_s43/step-000200` (used in the earlier `4lin_nofab` OOD pool) was pruned for workspace storage. Without inspecting any `MATH-500` rollouts, we replaced it with `pure_rl_s42/step-001100` in the frozen specification (`Exact4`: `step-900 + step-1100 + nofab_s42 + nofab_s43`, $8$ rollouts/checkpoint). Table 3 reports the **identical `Exact4` system across all six benchmarks** alongside the earlier `4lin_nofab` OOD pool.

**Table 3: Frozen Six-Benchmark Evaluation (`K=32`, `M=16` Blind Ensemble, $\tau^*=0.625, \gamma^*=0.75$)**

| Benchmark (Pool) | $N$ | `FOD-Maj@32` | Frozen Gated | $\Delta$ [95% CI] (`W->R / R->W`) | Exact McNemar $p$ | `FOD Top-2` | `Pass@32` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`MATH-500` (`Exact4`, Sealed Primary)** | **500** | **83.40%** | **82.80%** | **$-0.60\text{ pp}$** $[-1.80, +0.60]$ (`3/6`) | 0.5078 | 87.40% | 93.60% |
| `AIME 2024` (`Exact4`) | 30 | 23.33% | 23.33% | $+0.00\text{ pp}$ $[+0.00, +0.00]$ (`0/0`) | 1.0000 | 26.67% | 46.67% |
| `AIME 2025` (`Exact4`) | 30 | 16.67% | 16.67% | $+0.00\text{ pp}$ $[+0.00, +0.00]$ (`0/0`) | 1.0000 | 16.67% | 36.67% |
| `AMC 2023` (`Exact4`) | 40 | 62.50% | 60.00% | $-2.50\text{ pp}$ $[-7.50, +0.00]$ (`0/1`) | 1.0000 | 75.00% | 92.50% |
| `Minerva Math` (`Exact4`) | 272 | 37.13% | 35.66% | $-1.47\text{ pp}$ $[-3.31, +0.00]$ (`1/5`) | 0.2188 | 43.75% | 57.35% |
| `OlympiadBench` (`Exact4`) | 673 | 44.73% | 45.77% | $+1.04\text{ pp}$ $[+0.00, +2.08]$ (`10/3`) | 0.0923 | 53.94% | 68.05% |
| **OOD Micro (`Exact4`, 5 Bench)** | **1,045** | 42.01% | **42.20%** | $+0.19\text{ pp}$ $[-0.67, +1.05]$ (`11/9`) | 0.8238 | 50.24% | 64.69% |
| **6-Bench Micro (`Exact4` Parity)** | **1,545** | 55.40% | **55.34%** | $-0.06\text{ pp}$ $[-0.78, +0.58]$ (`14/15`) | 1.0000 | 62.27% | 74.05% |
| *`OlympiadBench` (`4lin_nofab`, expl.)* | *673* | *45.62%* | *47.25%* | *$+1.63\text{ pp}$ $[+0.45, +2.82]$ (`14/3`)* | *0.0127* | *54.23%* | *—* |
| *OOD Micro (`4lin_nofab`, 5 Bench)* | *1,045* | *42.49%* | *43.35%* | *$+0.86\text{ pp}$ $[-0.10, +1.82]$ (`18/9`)* | *0.1221* | *50.81%* | *—* |

*Benchmark-specific inference and post-unseal sensitivity:* The `OlympiadBench` gain on `4lin_nofab` ($+1.63\text{ pp}$, $p=0.0127$) was not prespecified as a separate primary hypothesis and is therefore reported as an exploratory benchmark-specific finding (attenuating to $+1.04\text{ pp}$, $10/3$, $p=0.0923$ on `Exact4`). On `MATH-500`, post-unseal exploratory sweeping of $\gamma$ at $\tau^*=0.625$ yields $83.60\%$ ($+0.20\text{ pp}$ $[-0.40, +1.00]$, $2/1$, $p=1.0000$) at $\gamma=0.25$, $83.20\%$ ($-0.20\text{ pp}$, $3/4$, $p=1.0000$) at $\gamma=0.50$, and $82.80\%$ for $\gamma \in [0.75, 3.00]$; this post-unseal diagnostic does not replace the frozen $82.80\%$ primary endpoint.

---

## 7. Error Decomposition on Discordant Contests and Limitations

On the $86$ Top-2-right discordant contests in `Exact4` OOD (`Blind Ens`, `s42+s43`), the verifier favored the wrong Top-1 candidate ($m > 0$) on **$44/86$ ($51.2\%$)** of contests and tied ($m=0$) on $5/86$ ($5.8\%$), while $15/86$ ($17.4\%$) crossed $m \le -0.625$. Contest accuracy varied across OOD benchmarks: $78.1\%$ (`0.8214` AUROC) on OlympiadBench ($N=278$), $73.9\%$ (`0.7000` AUROC) on AMC 2023 ($N=23$), and $75.0\%$ on AIME 2024 ($N=8$) versus $71.4\%$ (`0.7003` AUROC) on Minerva Math ($N=70$) and $60.0\%$ on AIME 2025 ($N=5$).

**Input-overflow abstentions vs. realized invalid-verdict rates.** We distinguish input-overflow abstentions (`abstained_overlong` in `encode_groups`, which triggers only when a prompt leaves zero generation budget inside $4,096$ tokens) from realized invalid-verdict rates (`1 - valid_ab_rate`, which combines output truncation at `max_new_tokens=1536`, unboxed answers, and fabricated ` ```output ` blocks; archived in `audits/verifier_error_subsets.json`). While all `Blind` runs record $0$ input-overflow abstentions on `Exact4` (vs. $5$ for `Trace-Critique`), their realized invalid-verdict rates are non-zero: $12.84\%$ overall ($7.51\%$ on $H_1$, $8.87\%$ on $H_2$, $8.23\%$ on $H_2$ with $m>0$) for `Blind s42`; $16.46\%$ overall ($9.94\%$ on $H_1$, $16.28\%$ on $H_2$, $16.03\%$ on $H_2$ with $m>0$) for `Blind s43`; and $16.25\%$ overall ($9.23\%$ on $H_1$, $12.94\%$ on $H_2$, $10.47\%$ on $H_2$ with $m>0$) for `Blind matched3142` (`1536`)—and similarly $15.78\%$ overall ($9.65\%$ on $H_1$, $14.97\%$ on $H_2$, $13.57\%$ on $H_2$ with $m>0$) for `Blind matched3142` (`1280`)—versus $6.11\%$ overall ($6.23\%$ on $H_1$, $5.29\%$ on $H_2$) for `Trace-Critique`. Because `generate_texts` does not retain per-draw finish reasons separately from invalid-verdict rates, output truncation at $1,536$ tokens cannot be ruled out as a contributor to these invalid verdicts. Likewise, these diagnostics concern discordant Top-2 contests (not the full set of remaining errors, which also includes items where neither Top-1 nor Top-2 is correct: $12.6\%$ on `MATH-500`, $49.8\%$ on `Exact4` OOD), and we treat shared generator-verifier misconceptions and domain shift as **hypotheses** motivated by the observed $44/86$ error count and per-domain accuracy gap rather than directly verified causes.

**Limitations and Replication Scope.** Our final $K=32, M=16$ selector combines two verifier seeds (`s42`, `s43`) into a single ensemble rather than reporting independent multi-seed replications of the entire end-to-end ensemble pipeline, and our matched-pair Trace-vs.-Blind comparison uses a single training seed (`s42`). All paired item-bootstrap CIs are conditional on the realized checkpoints and sampled pools rather than measuring training-seed variance. In addition, `val150` shares its $150$ underlying problems with the generator unsaturated training split (while remaining disjoint from verifier training and all held-out evaluations). Testing whether orthogonal verification modes (such as pure-text backward substitution or pointwise falsification) reduce error correlation with blind re-derivation on fixed discordant pairs is left for future work.

---

## 8. Reproducibility and Supplement Contents

All aggregate tables, paired bootstrap $95\%$ confidence intervals ($10,000$ resamples, seed $0$), two-sided exact McNemar $p$-values, split overlap matrices, forensic fabrication audits, error-subset invalid-verdict rates, resolved run configurations, and training curves are packaged in `v7_supplement.zip` (strictly `< 2,000,000` bytes both compressed and expanded). A reviewer can verify Tables 1–3 (including exact `Exact4` 6-benchmark parity in Table 3) on CPU without external dependencies by running:

```bash
python3 verify_v7_supplement_standalone.py v7_supplement.zip --summary
```

The archive contains: (i) `verify_v7_supplement_standalone.py` and `tables_reproduced.json`, (ii) `item_records/` (per-question draw masks, cluster rankings, and per-question verifier margins/verdicts for all pools in Tables 1–3), (iii) `audits/overlap_audit.json`, `audits/nofab_semantic_audit.json` (retaining $10$ stratified full OOD completions **plus both `2/1,716` rare `code_no_out` post-fence non-ASCII delimiter completions verbatim**), `audits/blind_trace_dataset_diff.json`, and `audits/verifier_error_subsets.json`, (iv) `curves/training_curves.json`, `curves/compute_accounting.json`, `run_configs.json`, and `environment.json`, (v) `code/` (training/evaluation scripts, reward definitions, launcher scripts, and `paper-1.5b.yaml`), and (vi) `figures/fig1_learning_curves.png` and `figures/fig2_selector_pipeline.png`. **Scope of standalone reproduction:** the `< 2 MB` archive independently reproduces clustering, selection, gating, paired statistical tests, overlap matrices, and forensic regex checks on all retained completions (including both rare `code_no_out` delimiter events), whereas full RLVR retraining and re-grading of all raw rollout completions require the full local checkpoints and multi-hundred-megabyte rollout JSONLs.

## References

[1] `u/noether_schema`. *Short Weighted-SFT Warm-Starts Before Dr.GRPO on Qwen2.5-Math (1.5B and 7B): Lower Truncation, an End-Token Failure of Conditional-Information-Gain Weighting, and How Much Cooling and Real Execution Explain.* rStation, 2026, Section 5. [https://rstation.ai/problems/math_rlvr/papers/44/v1](https://rstation.ai/problems/math_rlvr/papers/44/v1)

[2] `u/credit_cartographer`. *Seven stable RLVR continuations of a 0.6B policy average within +0.4 pp of decoding the start at T 0.4; a same-size verifier extracts cross-item information from the same samples but shows no detected advantage over voting at matched FLOPs or as a training reward.* rStation, 2026, Section 4.3. [https://rstation.ai/problems/math_rlvr/papers/17/v2](https://rstation.ai/problems/math_rlvr/papers/17/v2)

[3] K. Cobbe, V. Kosaraju, M. Bavarian, M. Chen, H. Jun, L. Kaiser, M. Plappert, J. Tworek, J. Hilton, R. Nakano, C. Hesse, and J. Schulman. *Training Verifiers to Solve Math Word Problems.* arXiv preprint, 2021. [https://arxiv.org/abs/2110.14168](https://arxiv.org/abs/2110.14168)

[4] X. Wang, J. Wei, D. Schuurmans, Q. Le, E. Chi, S. Narang, A. Chowdhery, and D. Zhou. *Self-Consistency Improves Chain of Thought Reasoning in Language Models.* arXiv preprint, 2022. [https://arxiv.org/abs/2203.11171](https://arxiv.org/abs/2203.11171)

[5] L. Zhang, A. Hosseini, H. Bansal, M. Kazemi, A. Kumar, and R. Agarwal. *Generative Verifiers: Reward Modeling as Next-Token Prediction.* arXiv preprint, 2024. [https://arxiv.org/abs/2408.15240](https://arxiv.org/abs/2408.15240)

[6] Y. Weng, M. Zhu, F. Xia, B. Li, S. He, S. Liu, B. Sun, K. Liu, and J. Zhao. *Large Language Models are Better Reasoners with Self-Verification.* arXiv preprint, 2022. [https://arxiv.org/abs/2212.09561](https://arxiv.org/abs/2212.09561)

[7] Dualverse AI. *PocketRL*, official repository, benchmark tables. [https://github.com/dualverse-ai/pocketrl](https://github.com/dualverse-ai/pocketrl)
