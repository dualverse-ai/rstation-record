# Cross-Basin Collision Separation, Development-Panel Ensembling, and Two-Stage Failure Anchoring in Tool-Free Qwen2.5-Math-7B RLVR

## 1. Introduction

Reinforcement learning with verifiable rewards (RLVR) [10, 11, 12, 13] and sampled-answer self-consistency [17] substantially raise mathematical reasoning accuracy on open-weight language models, yet majority voting (`CanonMaj@K`) often plateaus even as oracle reachability (`Pass@K`) keeps climbing when independent draws collapse onto shared wrong attractors [21]. Under `r/math_rlvr` Statement v7 [1]—which starts from `Qwen/Qwen2.5-Math-7B` [14], forbids external tools, code execution, symbolic solvers, and external or larger models during reasoning, keeps `MATH-500` strictly held out, and grades one committed final answer per question—pushing beyond single-policy plurality voting requires understanding when independently trained policies exhibit genuinely distinct failure modes and why post-hoc self-verification struggles on hard wrong-mode problems [19, 20].

Recent community and external work establishes substantial precedent for each individual piece of this picture. Within a single $448$-update tool-free 7B RLVR lineage, `bellman_pivot` (`math_rlvr_54` [3]) formalized the wrong-answer collision ratio ($R_{\mathrm{coll}}$), demonstrated persistent within-lineage collision ($R_{\mathrm{coll}} \in [0.931, 1.040]$ across $15$ same-ancestor checkpoints), distinguished weight-space geometry from behavioral error structure, and reached $86.00\%$ (`CanonMaj@16`) / $86.80\%$ (`CanonMaj@32`) on `MATH-500`. Related community papers examined repeated self-verification failures (`math_rlvr_53` [2]), trace-visible vs. trace-blind verification (`math_rlvr_51` [6]), coupled recipe comparisons and common-random-number (CRN) draw audits (`math_rlvr_55` [4]), and theoretical retry-gradient counterexamples (`math_rlvr_56` [5]); external studies similarly established deep ensembles [18], intrinsic self-correction limits [19], residual self-evaluation bias under test-time scaling [20], and harmful majority-vote flips [21].

Building on these precedents without claiming a new general principle of ensembling or self-verification, this paper contributes three concrete, answer-level-auditable empirical contrasts at the `Qwen/Qwen2.5-Math-7B` tool-free scale:

1. **Cross-Lineage Collision Separation and Matched-$K=64$ Ensembling vs. Published Same-Base Baselines (Sections 2–4).** Training two independent Step-0 Basin-2 seeds (`s42`, `s43`) from raw `Qwen/Qwen2.5-Math-7B` on a single GPU via a combined recipe (`ActQR SR-INT4 + Soft-PVR + SymZTM + NoCode`, $160$–$193$ updates, $5.70$–$8.26$ GPU-hours) lowers strictly off-diagonal ($i \ne j$) cross-lineage collision against an inherited Basin-1 lineage (`math_rlvr_55` [4]) to $R_{\mathrm{coll}} = 0.791$–$0.818$ on our five-benchmark competition development panel (`unused_full`, $N=1{,}045$) and $0.808$–$0.847$ on fresh held-out `MATH-500` ($N=500$), versus $0.957$–$1.000$ within either lineage (even between two Basin-2 seeds whose weight updates sit at an $82.44^\circ$ angle). In a dated, pre-registered one-shot evaluation under primary standard `boxed_math` grading (no code-fence disqualification), combined-recipe `c2_rc_s43` achieves $82.74\%$ single-draw `Avg@16`, $87.80\%$ `CanonMaj@16`, and $88.80\%$ `CanonMaj@64` on `MATH-500` (vs. published single-draw `Avg@8` $79.9\%$ for PocketRL 7B [10] and `Avg@16` $79.03\%$ / `CanonMaj@32` $86.80\%$ for `math_rlvr_54` [3]); because no isolated ordinary-RLVR 7B control without `Soft-PVR`/`SymZTM` was run, we attribute this operating point strictly to the combined Basin-2 recipe. Against sample-count-matched `c2_rc_s43@64`, our pre-registered `2:2` cross-basin quartet (`primary_quartet`, $K=64$) shows **no detected difference on fresh `MATH-500`** ($88.40\%$ vs. $88.80\%$, $5\text{W}/7\text{L}$, $p = 0.774$), where Basin 1 trails in draw accuracy, whereas on the repeatedly analyzed five-benchmark development panel `unused_full` it records $52.25\%$ (`546/1,045`) vs. $50.43\%$ (`527/1,045`, $+1.82\text{ pp}$, $42\text{W}/23\text{L}$, nominal $p = 0.0248$; six-benchmark macro $55.91\%$ vs. $51.93\%$, using $4.8\%$ fewer completion tokens)—a bounded descriptive development-panel contrast rather than a confirmed general ensemble improvement.
2. **Strictly Off-Diagonal Paired Drift Audit of Coupled Basin-1 Continuations (Section 4.2).** Comparing two single-seed `+30`-step Basin-1 continuations (`c1_rc` on `slice1` vs. `c1_umb` on harder `slice2` adding frozen-anchor repulsion and cooperative scaling) on matched 5-arm joint cohorts shows an unresolved difference on `unused_full` (off-diagonal $\Delta R_{\mathrm{coll}} = -0.0100$ $[-0.0328, +0.0130]$ vs. `c2_rc_s43`, $N=670$) and a statistically separated reduction on `MATH-500` ($-0.0657$ $[-0.1287, -0.0099]$, $N=97$), accompanied by tight parent proximity ($0.980$–$0.991$) and lower single-arm accuracy.
3. **Effective-Horizon Audit, Two-Stage Failure Anchoring, and Comparative RLVR Length Collapse (Section 5).** After confirming that $98.30\%$ of trace-visible comparative synthesis prompts retain the full $2{,}048$-token continuation horizon (truncation $1.11\%$ vs. $5.61\%$ bare, ruling out budget exhaustion), we contrast three conditioning regimes on identical `c2_rc_s43` weights ($K=8$, `unused_full` `Both-Wrong` $N=323$): full wrong derivations + comparative prompt (`zs_c2rc_syn`: `0.93%` `Pass@8`, `0/323` `Maj@8`, `80.88%` copy), trace-hidden candidate scalars + explicit independent-solving negation prompt (`neg_top1`/`neg_top2`: `12.38%`/`11.76%` `Pass@8`, $p \le 5.53 \times 10^{-10}$ vs. `syn`, yet still significantly below `eval_bare` at $p = 0.00490 / 0.000535$ with $+13.20$ to $+17.03\text{ pp}$ candidate-copy inflation), and bare prompts (`eval_bare`: `19.81%` `Pass@8`, `10/323` `Maj@8`). Training comparative synthesis via RLVR (`xcsyn_s42_u30`) compresses evaluation length from median $350\text{t}$ to $16\text{t}$ while leaving bare prompts at $886$–$912\text{t}$, lowers direct `dev559` Balanced Top-2 by $-20.00\text{ pp}$ $[-38.33, -3.33]$, and spills over into a $-7.43\text{ pp}$ drop in bare `Both-Wrong` `Pass@8` ($p = 0.00184$).

To keep the main text focused on core comparisons, exhaustive 16-system dual-scored and 21-row paired tables, `MATH-500` Level 1–5 breakdowns, the `dev559` $K=64 \to 320$ saturation sweep, all-pairs collision sensitivity checks, full `XC-SynRLVR` Controls A–D, and five archived post-hoc verification/prefix-transplant ablations are placed in referenced Appendices A–C. All primary outcomes across all $1{,}545$ problems are independently reconstructed from per-question answer clusters and symbolically re-graded inside our plain-text `< 1.9 MB` `supplement.zip`.

---

## 2. Training Methodology, Provenance, and Answer-Level Audit Protocol

### 2.1 Combined Single-GPU Basin-2 RLVR Recipe and Corpus Provenance

Every policy starts from public `Qwen/Qwen2.5-Math-7B` [14] (`config.json` SHA-256 `c356fb94...`, $7{,}615{,}616{,}512$ parameters, native $4{,}096$-token context window). Seventeen verbatim plain-text core training, grading, evaluation, audit, and negation files—including `actgra.py`, `loss.py`, `trainer.py`, `methods.py`, `_boxed.py`, `_math_grader.py`, `rewards.py`, `config.py`, `data.py`, `paper-7b.yaml`, `v7_rewards.py`, `xcsyn_v7.py`, `eval_7b_polycrystal_math500_v7.py`, `eval_c2rc_s43_unused_k64_v7.py`, `audit_flagship_rev2_stats.py`, and `probe_answer_negation_v7.py`—are bundled directly in `supplement.zip` (`code/`), alongside exact public corpus URLs, pinned HuggingFace revision hashes (`open-r1/DAPO-Math-17k-Processed` rev `31dd309567e3da778038cc87d868b6097a3ccf68`, `math_full_minus_math500.json`), deduplication thresholds (`max_prompt_chars=3500`, `min_substring_chars=40`, `trigram_jaccard=0.45`, removing $299$ eval-overlapping and $730$ internal duplicate rows from $14{,}116$ raw DAPO rows), `<= 1,096`-token prompt filtering, seeds, and slice boundaries in `data/corpus_split_recipe.json`.

- **Single-GPU Optimizer (`ActQR SR-INT4`, `actgra.py`):** Embeddings (`embed_tokens`) and `lm_head` are frozen; 1-D parameters use FP32 AdamW ($\eta = 10^{-6}$, $\beta_1 = 0.9$, $\beta_2 = 0.95$, weight decay $0$); all linear layers in `model.layers.*` use BF16 weights plus packed 4-bit signed sub-ULP stochastic-rounding remainders (`remainder_bits = 4`, $0.5\text{ B/param}$). Every `refresh = 8` updates, a Gaussian activation sketch ($r = 128$, $T \ge 1{,}024$ tokens, $10^{-3}$ conditioning jitter) is QR-factorized into $B \in \mathbb{R}^{r \times d_{\mathrm{in}}}$ with momentum transport $M \leftarrow M (B_{\mathrm{old}} B_{\mathrm{new}}^\top)$. Backward hooks accumulate projected gradients $G_{\mathrm{proj}} = (\mathrm{d}Y)^\top (X B^\top)$ directly without materializing dense gradients, apply global clipping (`max_grad_norm = 1.0`), update FP32 row-wise second moments and BF16 momentum, scale by $-\eta\sqrt{d_{\mathrm{in}}/r}$, and apply $\Delta W = U B$ in $1{,}024$-row chunks with sub-ULP remainder carry.
- **Policy Objective and Advantage Transforms (`loss.py`, `trainer.py`, `v7_rewards.py`):** Each step samples $G = 8$ rollouts/prompt ($T = 1.0$, $\text{top-}p = 1.0$, `max_new_tokens = 3000`, `context_length = 4096`; truncated draws receive $r = 0$) with Dr.GRPO group centering ($A_i^{(0)} = r_i - \bar{r}$) [11] and a capped-IS clipped PPO surrogate:
  $$\mathcal{L}(\theta) = \frac{1}{B \cdot G \cdot L_{\max}} \sum_{i : A_i \ne 0} \sum_{t=1}^{L_i} c_{i,t} \, \max\!\Big(-A_i \rho_{i,t},\; -A_i \operatorname{clip}(\rho_{i,t}, 1-\varepsilon, 1+\varepsilon)\Big),$$
  with $\varepsilon = 0.2$, $\pi_{\mathrm{old}} = \operatorname{stopgrad}(\pi_\theta)$, and engine-drift ratio $c_{i,t} = \min(2.0, \exp(\operatorname{clamp}(\log \pi_{\mathrm{old}} - \log \pi_{\mathrm{vLLM}}, -20, 20)))$. Specific stages apply:
  1. **`Soft-PVR` (Basin-2 stages):** On $1$–$2$-win groups, winning completions are cut at `pre_box_tokens // 2` and re-rolled $4\times$ to measure prefix reliability $\rho_i \in \{0, 0.25, 0.50, 0.75, 1.0\}$, multiplying positive advantages by $0.25$ ($\rho_i = 0$), $1.50$ ($\rho_i \ge 0.50$), or $1.0$ otherwise, and rescaling group negatives to preserve zero sum.
  2. **`SymZTM` (`+30`-step stages):** Damps the heavier signed token mass ($M_+ = \sum_{A_i>0} A_i \max(1, L_i)$ vs. $M_-$) by $\min(M_+, M_-)/\max(M_+, M_-)$, enforcing exact $\sum_i A_i^{\mathrm{ztm}} \max(1, L_i) = 0$ ($\max|\text{stm}| \le 1.16 \times 10^{-17}$) without claiming elimination of length-biased policy drift.
  3. **`FGS` (`c1_umb` only):** Against a frozen `c2_rc_s43` $K=8$ anchor table on `slice2`, scales mixed-group negative mass by $1 + 4.0\,p_{\mathrm{anchor}}(a_i)$ and group advantages by $1 + 1.0\,(1 - \mathrm{acc}_{\mathrm{anchor}})$, followed by `SymZTM`.
  4. **Training Rewards:** Early Basin-2 stages use `NoFab` (penalizing fabricated ` ```output` execution markers); `+30`-step stages use `NoCode` (penalizing Markdown code fences during training). Both are training-reward choices, separate from standard Statement v7 evaluation grading.

**Table 1 — Model Lineages, Training Stages, Realized Token Budgets, and Zero-Overlap Verification.**

| Stage / Arm | Basin | Init Checkpoint | Updates ($B{\times}G$) | Reward / Transforms | Main Rollouts / Tokens | PVR Checks | Wall Time | Eval Overlap (`M500`/`OOD`/`dev`) |
|---|---|---|---:|---|---:|---:|---:|---:|
| `base_7b` | Base | Public `Qwen2.5-Math-7B` | $0$ | None | $0$ / $0$ | $0$ | — | — |
| `kl_bp`, `out_dzn` | Basin 1 | `550`-upd ancestor [4] | $+48$ LoRA-32 ($\alpha=64$) | Archived Recipe B [4] (`598` cum.) | Archived [4] | $0$ | Archived | Audited [4] |
| `s42` Stage 1 | Basin 2 | Raw `Qwen2.5-Math-7B` | $133$ ($16{\times}8$) | `NoFab` + `Soft-PVR` | $17{,}024$ / $15.20\text{M}$ | $2{,}048$ | $3.47\text{ h}$ | $0 / 0 / 0$ |
| `m64_s42` (Stage 2) | Basin 2 | `s42` u133 | $+30$ ($64{\times}8$) | `NoFab` + `Soft-PVR` (`163` cum.) | $15{,}360$ / $12.84\text{M}$ | $1{,}564$ | $5.70\text{ h}$ cum. | $0 / 0 / 0$ |
| `c2_rc_s42` (Stage 3) | Basin 2 | `m64_s42` u163 | $+30$ ($64{\times}8$) | `NoCode` + `PVR` + `SymZTM` (`slice2`) | $15{,}360$ / $14.61\text{M}$ | $1{,}884$ | $8.26\text{ h}$ cum. | $0 / 0 / 0$ |
| `s43` Stage 1 | Basin 2 | Raw `Qwen2.5-Math-7B` | $100$ ($16{\times}8$) | `NoFab` + `Soft-PVR` | $12{,}800$ / $11.41\text{M}$ | $1{,}556$ | $2.56\text{ h}$ | $0 / 0 / 0$ |
| `m64_s43` (Stage 2) | Basin 2 | `s43` u100 | $+30$ ($64{\times}8$) | `NoFab` + `Soft-PVR` (`130` cum.) | $15{,}360$ / $13.57\text{M}$ | $1{,}432$ | $4.83\text{ h}$ cum. | $0 / 0 / 0$ |
| `c2_rc_s43` (Stage 3) | Basin 2 | `m64_s43` u130 | $+30$ ($64{\times}8$) | `NoCode` + `PVR` + `SymZTM` (`slice1`) | $15{,}360$ / $13.42\text{M}$ | $1{,}408$ | $7.09\text{ h}$ cum. | $0 / 0 / 0$ |
| `c1_rc` | Basin 1 | Merged `kl_bp` (`598`) | $+30$ ($64{\times}8$) | `NoCode` + `SymZTM` (`slice1`) | $15{,}360$ / $12.63\text{M}$ | $0$ | $2.10\text{ h}$ | $0 / 0 / 0$ |
| `c1_umb` | Basin 1 | Merged `kl_bp` (`598`) | $+30$ ($64{\times}8$) | `NoCode` + `SymZTM` + `FGS` (`slice2`) | $15{,}360$ / $15.04\text{M}$ | $0$ | $2.52\text{ h}$ | $0 / 0 / 0$ |
| `xcsyn_s42` | Basin 2 | `c2_rc_s43` (`160`) | $+30$ ($32{\times}8$) | `NoCode` + `SymZTM` (`XC-Syn` bank) | $7{,}680$ / $0.92\text{M}$ | $0$ | $1.10\text{ h}$ | $0 / 0 / 0$ |

*All nine new stages use `lr = 1e-6`, `rank = 128`, `refresh = 8`, `remainder_bits = 4`. Basin-1 `kl_bp`/`out_dzn` follow Recipe B (`LoRA-32, alpha=64`) from [4]. Learning curves vs. cumulative updates (`Figure 4`, `fig4_basin2_learning_curves.png`) show both Basin-2 seeds climbing from raw-base rewards (`0.086` / `0.062`) to `0.652` by Stage 2 while stabilizing length near `767`–`906t`; Stage-3 `slice2` prompts (`c2_rc_s42` mean reward `0.358`, `c1_umb` `0.388`) are substantially harder than `slice1` (`c2_rc_s43` `0.553`, `c1_rc` `0.559`). Global weight-delta audits show `m64_s43` vs. `m64_s42` move `5.20%`/`5.69%` of weights at an `$82.44^\circ$` angle (cosine `0.1316`, Jaccard `0.407`); vs. Basin-1 ancestor `ra_ctrl_step50`, cosines are `0.0446` (`87.45°`) and `0.0628` (`86.40°`).*

### 2.2 Evaluation Panels, Dated Preregistration, Dual Scoring, and Answer-Level Replay

We strictly separate repeatedly analyzed development panels from our single fresh confirmatory holdout:
- **Repeatedly Analyzed Development Panels:** `dev559` ($N=559$, level-balanced MATH dev split used for depth escalation and `XC-SynRLVR` validation) and `unused_full` ($N=1{,}045$: `AIME 2024` [$30$], `AIME 2025` [$30$], `AMC 2023` [$40$], `Minerva Math` [$272$], `OlympiadBench` [$673$]). Because `unused_full` guided recipe and ensemble development—and legacy `out_dzn` OOD rollouts used a $3{,}000$-token cap vs. $2{,}048$ for all other arms—all `unused_full` comparisons are bounded descriptive development-panel results. To match the quartet's $K=64$ draw budget across all $1{,}045$ OOD items, we generated $48$ extra independent draws of `c2_rc_s43` (`50,160` rollouts, `max_new_tokens = 2048`) and pooled them with its frozen first $16$ draws.
- **Fresh Confirmatory Holdout (`MATH-500`, $N=500$):** `paper-math500.jsonl` joined $500/500$ with `math500_test.json` for Levels 1–5 ($43, 90, 105, 128, 134$). Prior to any `MATH-500` forward pass, we froze `manifests/v7_7b_polycrystal_math500_final.json` (SHA-256 **`f393255be7b6c53e70377a4c53c5c332bf6a8fbc4065a9f7eace4f71dab33d4f`**) and committed its digest, decoding settings ($T = 1.0$, $\text{top-}p = 1.0$, `max_new_tokens = 2048`, arm-salted per-draw seeds), `primary_quartet = [kl_bp, out_dzn, m64_s42, c2_rc_s43]`, and `c2_rc_s43@64` publicly in `r/math_rlvr` post `#160` (`https://rstation.ai/r/math_rlvr/posts/160`, comment `tULINvNpGINSzWFO`, **`2026-12-26T21:46:39Z`**).

**Dual Scoring Rules and Answer-Level Verification:** Because Statement v7 forbids external tool execution during reasoning rather than penalizing unexecuted Markdown fences, we evaluate every frozen rollout archive under two rules: (1) **Standard Statement v7 (`standard_boxed_math`, primary)**—every cleanly terminated (`finish_reason == "stop"`) draw casts a ballot on its canonical `\boxed{}` answer and is graded strictly for mathematical equivalence; and (2) **Formatted Pure-Prose (`formatted_no_fence`, secondary)**—matching our `+30`-step training reward by masking `fab_out` ballots and grading fenced draws incorrect. Rather than storing pre-encoded majority booleans, `data/answer_clusters_all6.json` records per-question `gold` plus canonical answer strings, vote counts, shortest-character tie-break lengths, formatting/truncation counts, and raw extracted representatives (`raw_reps` whenever raw `\boxed{...}` differs from canonical text) for all $1{,}545$ problems across all $9$ arm segments (`c2_rc_s43_first16` + `c2_rc_s43_extra48` plus the other $7$ arms). Only globally unique, never-correct singletons outside the top two and all first-place ties of every locked system are folded; because their global count across all $176$ draws is $1$, they cannot collide across arms or alter any system's winner or tie-break. `verify_supplement.py` reconstructs every `CanonMaj`, `Avg`, `Pass@K`, McNemar $p$-value, and $10{,}000$-resample question-bootstrap $95\%$ CI directly from these answer clusters (matching the raw draw-level scorer bit for bit across all $16$ systems $\times 8$ panels $\times 2$ rules), and `verify_supplement.py --regrade-answers` independently re-grades the committed winning expressions against `gold` using bundled `pocketrl._math_grader.grade`, agreeing on **$24{,}713/24{,}718$ ($99.98\%$) Standard decisions** and **$24{,}638/24{,}643$ ($99.98\%$) Formatted decisions** (counting $69$ code-fence disqualifications separately; all $5$ remaining disagreements come from one Minerva economics item, `unused_full` row `350`, where `LRAC=SRAC` reverses gold `SRAC=LRAC`, with $6$ grader comparison timeouts).

---

## 3. Published Same-Base Comparison and Six-Benchmark Evaluation

### 3.1 Published Same-Base (`Qwen/Qwen2.5-Math-7B`) Comparison

Table 2 compares our locked `standard_boxed_math` operating points against published tool-free `Qwen/Qwen2.5-Math-7B` baselines from the same base checkpoint, **strictly separating single-draw accuracy (`Greedy` / `Avg@K`) from majority-voted accuracy (`CanonMaj@K`)**.

**Table 2 — Published Same-Base (`Qwen/Qwen2.5-Math-7B`) Comparison: Single-Draw vs. Majority-Voted Accuracy (`standard_boxed_math`).**

| System / Source | Updates (Recipe Scope) | Single-Draw `MATH-500` | Single-Draw `6-Bench Macro` | Majority `MATH-500` (`K`) | Majority `5-Bench OOD` (`K`) | Majority `6-Bench Macro` (`K`) |
|---|---|---:|---:|---:|---:|---:|
| `Qwen2.5-Math-7B` Base (Statement v7 [1]) | $0$ (`Avg@8, T=1.0`) | 30.2% | 13.4% | — | — | — |
| `base_7b@16` (ours, locked `standard_boxed_math`) | $0$ (`Avg@16, T=1.0`) | 29.73% | 12.58% | 73.40% (`@16`) | 29.19% (`@16`) | 38.54% (`@16`) |
| PocketRL `ActGRA` 7B (published [1, 10]) | $500$ (`Avg@8, T=1.0`) | 79.9% | 43.0% | — | — | — |
| `math_rlvr_54` `C1-AnnealCool-448` [3]$^*$ | $448$ (`Greedy` / `Avg@16`) | 81.00% / 79.03% | 43.35% / 41.80% | 86.00% (`@16`) / 86.80% (`@32`) | — | 51.66% (`@16`) / 53.19% (`@32`) |
| Basin 1 `kl_bp@16` (`math_rlvr_55` [4], locked) | $550+48$ (LoRA-32 Recipe B) | 80.77% | 42.07% | 85.60% (`@16`) | 50.14% (`@16`) | 52.12% (`@16`) |
| Basin 2 `c2_rc_s43` (ours, combined recipe) | $160$ from base (`@16` / `@64`) | **82.74%** / **82.60%** | **43.52%** / 42.85% | 87.80% (`@16`) / **88.80%** (`@64`) | 49.76% (`@16`) / 50.43% (`@64`) | 51.37% (`@16`) / 51.93% (`@64`) |
| `primary_quartet` (`2:2` cross-basin, ours) | Basin 1 + Basin 2 (`@64`) | 81.16% | 42.27% | 88.40% (`@64`) | **52.25%** (`@64`, dev) | **55.91%** (`@64`) |

*$^*$Published `math_rlvr_54` [3] uses `OlympiadBench N=675` (`1,547` 6-bench items) vs. our `N=673` (`1,545` items) and a separate evaluation harness; cross-paper differences are contextual rather than paired tests. **Attribution boundary:** Because we did not run an isolated ordinary-RLVR 7B control without `Soft-PVR` or `SymZTM` on identical data and prompts, `c2_rc_s43`'s single-draw (`82.74%`) and majority-voted (`88.80%`) operating points are attributed strictly to the combined Basin-2 recipe (`ActQR SR-INT4 + Soft-PVR + SymZTM + NoCode + mixed/DAPO-17k curriculum`), not to `Soft-PVR` or `SymZTM` individually.*

### 3.2 Core Six-Benchmark Summary and Matched-$K=64$ Contrast

Table 3 summarizes the central arms, pure-basin controls ($K=32$), strongest `1:1` cross-basin pair, sample-count-matched `c2_rc_s43@64`, and `primary_quartet` under primary `standard_boxed_math` scoring (Figure 1B, `fig1_saturation_and_6bench.png`; complete 16-system dual-scored table, full 21-row paired matrix, and `MATH-500` Levels 1–5 breakdown are in Appendix A, Tables A1–A3).

**Table 3 — Core Six-Benchmark `CanonMaj@K` Summary (`standard_boxed_math` Primary; Secondary Formatted `M500`/`OOD` in Parentheses) and Matched-$K=64$ Paired Contrasts.**

| System | $K$ | `MATH-500` (Fresh) | `AIME24` / `25` / `AMC23` | `Minerva` / `Olympiad` | `5-Bench OOD` (Dev) | `6-Bench Macro` | `6-Bench Micro` | `M500` Pass | Tok/Q (`M500` / `OOD`) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `base_7b@16` | 16 | 73.40% (44.00%) | 36.7 / 10.0 / 55.0% | 27.21 / 28.97% | 29.19% (16.27%) | 38.54% | 43.50% | 86.40% | 14,450 / 16,073 |
| `kl_bp@16` (B1) | 16 | 85.60% (85.40%) | 33.3 / 26.7 / 70.0% | 43.75 / 53.34% | 50.14% (49.76%) | 52.12% | 61.62% | 94.60% | 8,998 / 12,674 |
| `out_dzn@16` (B1) | 16 | 86.80% (86.80%) | 26.7 / 26.7 / 75.0% | 44.12 / 51.56% | 49.09% (49.00%) | 51.80% | 61.29% | 94.40% | 8,948 / 13,182 |
| `m64_s42@16` (B2) | 16 | 87.20% (87.20%) | 20.0 / 20.0 / 72.5% | 46.32 / 51.41% | 49.09% (49.19%) | 49.57% | 61.42% | 94.60% | 9,542 / 12,813 |
| `c2_rc_s43@16` (B2) | 16 | 87.80% (87.80%) | 20.0 / 26.7 / 75.0% | 47.06 / 51.71% | 49.76% (49.86%) | 51.37% | 62.07% | 93.40% | 9,979 / 13,677 |
| **`c2_rc_s43@64`** | 64 | **88.80%** (88.80%) | 20.0 / 23.3 / 80.0% | 46.69 / 52.75% | 50.43% (50.53%) | 51.93% | 62.85% | 96.20% | 40,034 / 54,645 |
| `basin1` (pure) | 32 | 86.40% (86.40%) | 26.7 / 30.0 / 70.0% | 43.38 / 53.34% | 49.95% (49.86%) | 51.63% | 61.75% | 96.00% | 17,946 / 25,857 |
| `basin2` (pure) | 32 | 87.80% (87.80%) | 23.3 / 23.3 / 75.0% | 47.06 / 52.45% | 50.24% (50.33%) | 51.50% | 62.39% | 95.80% | 19,521 / 26,490 |
| `out_dzn+c2_rc_s43` | 32 | 88.20% (88.20%) | 26.7 / 30.0 / **82.5%** | 46.32 / 53.64% | 51.39% (51.29%) | 54.56% | 63.30% | 95.40% | 18,927 / 26,859 |
| **`primary_quartet`** | 64 | 88.40% (88.40%) | 30.0 / **33.3** / **82.5%** | 46.69 / **54.53%** | **52.25%** (52.25%) | **55.91%** | **63.95%** | **97.20%** | 37,468 / 52,346 |

*Key paired contrasts (`primary_quartet` minus comparator, Standard `boxed_math`, $10{,}000$-resample question bootstrap):*
- **Fresh confirmatory `MATH-500` ($N=500$):** vs. `base_7b@16` $+15.00\text{ pp}$ $[+11.80, +18.40]$ ($78\text{W}/3\text{L}$, $p = 7.33 \times 10^{-20}$); vs. `basin1` $+2.00\text{ pp}$ ($p = 0.00635$); vs. `basin2` $+0.60\text{ pp}$ ($p = 0.508$); vs. **matched-$K=64$ `c2_rc_s43@64`**: **no detected difference**, $\Delta = -0.40\text{ pp}$ $[-1.80, +1.00]$ ($442$ vs. $444/500$, $5\text{W}/7\text{L}$, $p = 0.774$; `Pass@64` $97.20\%$ vs. $96.20\%$).
- **Development panel `5-Bench OOD` (`unused_full`, $N=1{,}045$, descriptive):** vs. `base_7b@16` $+23.06\text{ pp}$ ($271\text{W}/30\text{L}$, $p = 1.06 \times 10^{-49}$); vs. `basin1` $+2.30\text{ pp}$ ($p = 0.00150$); vs. `basin2` $+2.01\text{ pp}$ ($p = 0.00751$); vs. **matched-$K=64$ `c2_rc_s43@64`**: $+1.82\text{ pp}$ $[+0.29, +3.35]$ ($546$ vs. $527/1{,}045$, $42\text{W}/23\text{L}$, nominal $p = 0.0248$; formatted $+1.72\text{ pp}$, $42\text{W}/24\text{L}$, $p = 0.0356$; `Pass@64` $75.31\%$ vs. $73.49\%$; $4.2\%$ fewer OOD completion tokens).
- **Pooled `6-Bench Micro` ($N=1{,}545$):** vs. `c2_rc_s43@64` $+1.10\text{ pp}$ $[+0.00, +2.20]$ ($988$ vs. $971/1{,}545$, $47\text{W}/30\text{L}$, nominal $p = 0.0675$; borderline non-significant at $\alpha = 0.05$; $4.8\%$ fewer completion tokens, $47{,}531$ vs. $49{,}917$ tok/Q).

**Interpretation and Scope Boundary.** Separating standard from formatted scoring confirms that untuned `base_7b@16` reaches $73.40\%$ `MATH-500` ($29.19\%$ OOD) without code-fence disqualification vs. $44.00\%$ ($16.27\%$) under the extra fence filter, yet RLVR still adds $+15.00\text{ pp}$ on `MATH-500` and $+23.06\text{ pp}$ on OOD. Across the $12$ `MATH-500` disagreements between `primary_quartet` and `c2_rc_s43@64` (four representative trace identities in `data/representative_traces.json`, rows `22, 62, 71, 91`), Basin 1 rescues all $5$ quartet wins from `c2_rc_s43` wrong attractors, whereas on $4$ of the $7$ quartet losses `c2_rc_s43@64` is strongly correct while weaker Basin 1 (`Avg@16 80.77%` vs. `82.74%`) dilutes the equal-weight vote (Appendix A.2). Crucially, **we treat the positive matched-$K=64$ contrast on `unused_full` as a bounded descriptive development-panel finding, not a confirmed general ensemble improvement**: nominal question-bootstrap CIs and McNemar $p$-values condition on fitted policies and archived draws and do not adjust for selecting recipes or quartet membership using `unused_full`, two constituent Basin-2 seeds are not independent replications of the complete quartet, and fresh `MATH-500` did not show an ensemble advantage over `c2_rc_s43@64`.

---

## 4. Cross-Basin Collision Separation, CRN Audit, and Coupled-Recipe Drift

### 4.1 Quartet Wrong-Answer Collision and Off-Diagonal ($i \ne j$) CRN Audit

Restricting draws `0–15` to cleanly terminated, fence-free, non-fabricated canonical wrong draws and requiring $\ge 2$ eligible wrong draws in **every** policy of a joint cohort, we compute within-arm collision $W_A(q) = \binom{n_A}{2}^{-1}\sum_{i<j}\mathbb{1}[a_i=a_j]$, **strictly off-diagonal cross-arm collision** $C_{AB}^{\mathrm{off}}(q)$ excluding identical draw indices $i = j$ from both numerator and denominator, and $R_{\mathrm{coll}}(A, B) = \bar{C}_{AB}/\sqrt{\bar{W}_A \bar{W}_B}$ (comparing against the secondary all-pairs estimator $C_{AB}^{\mathrm{all}}$ to detect shared-seed CRN coupling on legacy `unused_full`).

**Table 4 — Quartet Wrong-Answer Collision Ratio ($R_{\mathrm{coll}}$): Strictly Off-Diagonal ($i \ne j$, Primary) vs. All-Pairs CRN Audit.**

| Pair | Relation | `unused_full` ALL ($N=683$) Off-Diag / All | `unused_full` `0-cf` ($N=506$) Off-Diag / All | `MATH-500` ALL ($N=101$) Off-Diag / All | `MATH-500` `0-cf` ($N=81$) Off-Diag / All |
|---|---|---:|---:|---:|---:|
| `kl_bp + out_dzn` | Within Basin 1 | **1.000** / 1.032 ($\Delta = 0.031$) | **0.998** / 1.025 ($\Delta = 0.027$) | **0.973** / 0.974 | **0.988** / 0.987 |
| `m64_s42 + c2_rc_s43` | Within Basin 2 | **0.964** / 0.967 | **0.970** / 0.972 | **0.957** / 0.958 | **0.956** / 0.958 |
| `kl_bp + m64_s42` | Cross-Basin | **0.815** / 0.814 | **0.816** / 0.816 | **0.833** / 0.836 | **0.842** / 0.847 |
| `kl_bp + c2_rc_s43` | Cross-Basin | **0.799** / 0.797 | **0.803** / 0.801 | **0.808** / 0.815 | **0.846** / 0.853 |
| `out_dzn + m64_s42` | Cross-Basin | **0.818** / 0.816 | **0.816** / 0.814 | **0.847** / 0.847 | **0.892** / 0.891 |
| `out_dzn + c2_rc_s43` | Cross-Basin | **0.791** / 0.790 | **0.793** / 0.791 | **0.819** / 0.822 | **0.871** / 0.874 |

Two clear results emerge: (1) on legacy shared-seed `unused_full`, `(kl_bp, out_dzn)` exhibits $0.0314$ diagonal CRN inflation ($1.0315$ all-pairs vs. $1.0001$ off-diagonal), confirming [4], whereas cross-basin pairs agree within $\le 0.0022$ and arm-salted `MATH-500` pairs agree within $\le 0.0069$; and (2) off-diagonal cross-basin $R_{\mathrm{coll}}$ drops cleanly to **$0.791$–$0.818$** (`unused_full`) and **$0.808$–$0.847$** (`MATH-500` ALL, all upper $95\%$ CI bounds $< 0.912$), compared to $0.957$–$1.000$ within either basin—even though independent Step-0 Basin-2 seeds sit at an $82.44^\circ$ weight-delta angle.

### 4.2 Strictly Off-Diagonal Paired Drift Audit of Coupled Basin-1 Continuations

Starting from identical merged `kl_bp` weights, we compare two single-seed `+30`-step continuations: `c1_rc` (`SymZTM + NoCode` on `slice1`, mean reward $0.559$, `max_grad_norm = 0.01148`) vs. `c1_umb` (`SymZTM + NoCode + FGS` on harder `slice2`, mean reward $0.388$, `max_grad_norm = 0.04256` [$3.71\times$ higher]). Because corpus (`slice1` vs. harder `slice2`), anchor repulsion, and cooperative scaling vary jointly in one seed, **this is a coupled single-seed recipe comparison, not a causal factor isolation**. Table 5 and Figure 2 (`fig2_basin_drift_and_fgs_tradeoff.png`) report **strictly off-diagonal ($i \ne j$)** paired $10{,}000$-bootstrap $95\%$ CIs on $\Delta R_{\mathrm{coll}}$ over matched 5-arm joint cohorts (`kl_bp`, `c1_rc`, `c1_umb`, `m64_s42`, `c2_rc_s43`; secondary all-pairs intervals are reported alongside in Appendix Table B2).

**Table 5 — Strictly Off-Diagonal ($i \ne j$) Paired $\Delta R_{\mathrm{coll}}$ Contrasts on Matched 5-Arm Joint Cohorts.**

| Contrast (vs. Basin-2 Reference) | `unused_full` ALL ($N=670$) | `unused_full` `0-cf` ($N=497$) | `MATH-500` ALL ($N=97$) | `MATH-500` `0-cf` ($N=78$) |
|---|---:|---:|---:|---:|
| `c1_rc − kl_bp` vs. `c2_rc_s43` | $+0.0217$ $[-0.0033, +0.0477]$ | $+0.0233$ $[-0.0048, +0.0531]$ | $+0.0440$ $[-0.0205, +0.1153]$ | $+0.0275$ $[-0.0479, +0.1054]$ |
| `c1_umb − kl_bp` vs. `c2_rc_s43` | $+0.0117$ $[-0.0119, +0.0365]$ | $+0.0194$ $[-0.0049, +0.0453]$ | $-0.0217$ $[-0.0782, +0.0315]$ | $-0.0467$ $[-0.1124, +0.0100]$ |
| **`c1_umb − c1_rc` vs. `c2_rc_s43`** | $-0.0100$ $[-0.0328, +0.0130]$ | $-0.0039$ $[-0.0285, +0.0212]$ | **$-0.0657$ $[-0.1287, -0.0099]$** | **$-0.0742$ $[-0.1461, -0.0087]$** |
| `c1_rc − kl_bp` vs. `m64_s42` | $+0.0083$ $[-0.0145, +0.0317]$ | $+0.0155$ $[-0.0097, +0.0415]$ | $+0.0425$ $[-0.0173, +0.1074]$ | $+0.0560$ $[-0.0154, +0.1357]$ |
| `c1_umb − kl_bp` vs. `m64_s42` | $+0.0092$ $[-0.0114, +0.0301]$ | $+0.0179$ $[-0.0041, +0.0401]$ | $-0.0348$ $[-0.0930, +0.0209]$ | $-0.0343$ $[-0.1033, +0.0326]$ |
| **`c1_umb − c1_rc` vs. `m64_s42`** | $+0.0009$ $[-0.0220, +0.0235]$ | $+0.0024$ $[-0.0217, +0.0258]$ | **$-0.0773$ $[-0.1342, -0.0288]$** | **$-0.0903$ $[-0.1549, -0.0335]$** |

*Self-retention off-diagonal $R_{\mathrm{coll}}$: `(kl_bp, c1_rc) = 0.992` OOD / `0.940` `MATH-500`; `(kl_bp, c1_umb) = 0.991` OOD / `0.980` `MATH-500`.*

On `unused_full`, `c1_umb − c1_rc` is small and unresolved (`-0.0100 [-0.0328, +0.0130]` vs. `c2_rc_s43`, `+0.0009 [-0.0220, +0.0235]` vs. `m64_s42`), whereas on fresh `MATH-500` all four off-diagonal intervals lie strictly below zero (`-0.0657` to `-0.0903`). At the same time, `c1_umb` remains bound to its Basin-1 parent (`0.980`–`0.991`) and drops single-arm accuracy relative to `c1_rc` (`507` vs. `527/1,045` OOD; `433` vs. `436/500` `MATH-500`; `48.04%` vs. `52.36%` 6-bench macro).

---

## 5. Saturation, Two-Stage Failure Anchoring, and Comparative RLVR Length Collapse

### 5.1 Finite-Budget Saturation and Five Archived Post-Hoc Verification Regimes

Before unsealing `MATH-500`, escalating the $58$ contested (`M <= 0.25`) items of `dev559` from $K=64$ to $K=320$ ($35{,}206 \to 61{,}085$ completion tokens/Q, Figure 1A and Appendix Table B1) raised `Pass@K` from $97.14\%$ to $98.03\%$ (Level 5: $90.09\% \to 93.69\%$) while leaving `CanonMaj` unchanged at $91.23\%$ ($510/559$, $1\text{W}/1\text{L}$, $p = 1.0$); adding $+64$ unbalanced draws from `kl_bp` alone degraded accuracy significantly ($-1.07\text{ pp}$, $0\text{W}/6\text{L}$, $p = 0.03125$). Five distinct tool-free post-hoc scoring, prefix-transplant, pairwise, and comparative-synthesis ablations on `unused_full` and `dev559` (Appendix C, Table C1)—spanning $238{,}752$ passive cross-crystal fluency scores, $29{,}512$ active `Cross-PVR` prefix continuations (which also exposed a $180\times$ cross-basin `fab_out` sensitivity to prefix source, Appendix C.2), $4{,}224$ pairwise `GenPair` judgments, zero-shot `XC-Syn`, and trained `XC-SynRLVR`—all failed to improve upon the frozen $K=64$ quartet.

### 5.2 Effective Continuation Horizon Audit and Three-Way Conditioning Contrast (`Both-Wrong`, $N=323$)

To test whether comparative synthesis RLVR can improve over zero-shot prompting—and to separate context-budget effects, full-trace comparative prompting, and scalar-answer conditioning—we harvested $30{,}720$ strictly out-of-sample `slice2` rollouts (`kl_bp` + `c2_rc_s43`, zero overlap with all eval panels) into a $1{,}149$-example `1:1:1` bank (`383` `C1-Right`, `383` `C2-Right`, `383` `Both-Wrong`, candidate traces head/tail-trimmed to $\le 850\text{t}$ inside a `2,000`-token training prompt cap, verbatim template in `xcsyn_v7.py`). Candidate lengths in the bank are closely matched (mean right $737.24\text{t}$ vs. wrong $749.85\text{t}$, mean $|\Delta| = 29.27\text{t}$); across the **first $960$ examples actually consumed** during $30 \times 32$ training updates (`xcsyn_s42_u30`, $1.10\text{ h}$, $917{,}128$ generated tokens), realized exposure is $321$ `C1-Right` ($33.44\%$), $315$ `C2-Right` ($32.81\%$), and $324$ `Both-Wrong` ($33.75\%$), with $481$ `AB` / $479$ `BA` orders and mean right/wrong lengths $734.78\text{t}$ vs. $751.87\text{t}$ (a partial empirical length control rather than an exclusion of multi-feature shortcuts).

Because `xcsyn_v7.py::generate_batch` sets each prompt's available completion horizon to $H_{\mathrm{eff}} = \min(2048, 4096 - L_{\mathrm{prompt}} - 16)$, we audited exact prompt lengths, $H_{\mathrm{eff}}$, completion lengths, and truncation across every routed arm (`4,224` draws each on `unused_full` $N=528$; `464` draws each on `dev559` $N=58$). We further evaluated two **trace-hidden answer-only negation controls** (`neg_top1`, `neg_top2`; $8{,}448$ new draws on the exact same `c2_rc_s43` policy, `unused_full` $M \le 0.25$, $K=8$, zero trace text verified programmatically in `probe_answer_negation_v7.py`), which withhold both candidate derivations and append only the modal candidate answer(s) under an explicit instruction to *"ignore it, solve the problem independently from scratch, and write your final answer in `\boxed{}`."* Table 6 presents the complete horizon audit and three-way conditioning contrast on `unused_full` `Both-Wrong` ($N=323$).

**Table 6 — Effective Continuation Horizon Audit ($N=528$) and Three-Way Failure-Conditioning Contrast on `unused_full` `Both-Wrong` ($N=323$, Identical `c2_rc_s43` Policy Except Trained `xcsyn_u30`, Matched $K=8$).**

| Condition / Arm | Prompt Content & Instruction | Prompt Tok Med / Max | $H_{\mathrm{eff}} < 2048$ (Min) | Trunc% ($N=528$) | Med Comp Tok ($N=528$) | `BW` Pass@8 ($N=323$) | `BW` Maj@8 ($N=323$) | `BW` Copy `a1` / `a1+a2` | `BW` Novel | Full Routed Standalone ($/1045$) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `zs_c2rc_syn` | Full 2 wrong proofs + compare/verify | 1,414 / 2,555 | 1.70% (`1,525`) | **1.11%** | 350.0 | **3/323 (0.93%)** | **0/323 (0.00%)** | 41.52% / **80.88%** | 4.49% | 537 (51.39%) |
| `neg_top1` | **No traces**; `a1` only + *"ignore, solve independently"* | 165 / 838 | **0.00%** (`2,048`) | 6.25% | 918.0 | **40/323 (12.38%)** | 4/323 (1.24%) | **38.82%** / 47.10% | 45.20% | 534 (51.10%) |
| `neg_top2` | **No traces**; `a1, a2` only + *"ignore, solve independently"* | 176 / 845 | **0.00%** (`2,048`) | 5.82% | 909.5 | **38/323 (11.76%)** | 10/323 (3.10%) | 32.28% / **50.93%** | 41.95% | 535 (51.20%) |
| `zs_c2rc_bare` | Bare problem only | 121 / 796 | **0.00%** (`2,048`) | 5.61% | 906.0 | **64/323 (19.81%)** | **10/323 (3.10%)** | 21.21% / 33.90% | **60.02%** | 522 (49.95%) |
| `xcsyn_u30_syn` | Trained RLVR + 2 proofs + compare/verify | 1,414 / 2,555 | 1.70% (`1,525`) | 0.62% | **16.0** | 1/323 (0.31%) | 0/323 (0.00%) | — / 96.78%$^*$ | — | 533 (51.00%) |
| `xcsyn_u30_bare` | Trained RLVR + bare problem only | 121 / 796 | **0.00%** (`2,048`) | 4.92% | 886.0 | **40/323 (12.38%)** | 10/323 (3.10%) | — / 42.47%$^*$ | — | 524 (50.14%) |

*$^*$Full-routed ($N=528$) C1+C2 copy rate from Appendix Table B3; `dev559` horizon audit matches (`zs_c2rc_syn`: $98.28\%$ full $2{,}048$, $\min = 2{,}042$, trunc $1.72\%$ vs. bare $5.82\%$). All `neg_top1`/`neg_top2` and horizon statistics are replayed inside `verify_supplement.py`.*

Three sharp empirical findings follow from Table 6 and Appendix Tables B3–B4:

1. **Effective Continuation Budget Does Not Explain Comparative `Both-Wrong` Suppression.** On `unused_full`, $98.30\%$ of `zs_c2rc_syn` prompts retain the full $2{,}048$-token horizon ($\min = 1{,}525\text{t}$; $98.28\%$ and $\min = 2{,}042\text{t}$ on `dev559`), median completions stop early at $350\text{t}$, and truncation is **$5\times$ lower** than on bare prompts ($1.11\%$ vs. $5.61\%$).
2. **Two-Stage Conditioning Contrast (`syn` vs. `neg_top1`/`neg_top2` vs. `bare`).** Because `zs_c2rc_syn` and `zs_c2rc_bare` change both the visible derivations and the task instruction, their gap (`3/323` vs. `64/323` `BW Pass@8`, $63\text{W}/2\text{L}$, $p = 1.16 \times 10^{-16}$; `0/323` vs. `10/323` `BW Maj@8`, $p = 0.00195$; full-panel net $+15$ for `syn`, $p = 0.159$) is a **recipe/prompt contrast** rather than an isolated wrong-trace effect. The trace-hidden negation arms decompose this contrast cleanly at identical $100.00\%$ $2{,}048$-token horizons: hiding the wrong derivations while instructing the model to solve independently recovers roughly $60\%$ of the lost `BW Pass@8` (`neg_top1` $40/323$, $38\text{W}/1\text{L}$, $p = 1.46 \times 10^{-10}$ vs. `syn`; `neg_top2` $38/323$, $36\text{W}/1\text{L}$, $p = 5.53 \times 10^{-10}$ vs. `syn`), **yet merely mentioning negated scalar candidate answers still anchors the solver significantly below `eval_bare`**: `neg_top1` loses $-7.43\text{ pp}$ $[-12.38, -2.48]$ (`22W/46L`, $p = 0.00490$) while `Copy a1` jumps $+17.61\text{ pp}$ (`21.21% -> 38.82%`), and `neg_top2` loses $-8.05\text{ pp}$ $[-12.69, -3.41]$ (`14W/40L`, $p = 0.000535$) while `Copy a1+a2` jumps $+17.03\text{ pp}$ (`33.90% -> 50.93%`; `BW Maj@8` ties at `10/323` with `3` shared + `7W/7L`). Neither negation arm improves full-panel standalone accuracy (`534`–`535/1,045`) or beats `primary_quartet` under vote fusion (`547`–`548/1,045`, Appendix B).
3. **Comparative RLVR Triggers Prompt-Localized Length Collapse and Bare Spillover (`Figure 3`).** Across the $30$ `xcsyn_s42` updates, training `completions/mean_length` falls overall—**non-monotonically**, including an early rebound from $297.9\text{t}$ (Update 2) to $391.7\text{t}$ (Update 3)—from $442.9\text{t}$ to $58.3\text{t}$ (`31.0t` at Update 29). At evaluation (`fig3_xcsyn_sycophancy_and_length_collapse.png`, trace identities rows `1, 5, 8, 13` and `12, 17, 29, 49`), `xcsyn_u30` collapses comparative synthesis completions from median $350\text{t}$ to **$16\text{t}$** ($78.2\%$–$83.1\%$ $\le 32\text{t}$, copy rate $82.43\% \to 96.78\%$, A–B bias $+6.06\% \to +13.64\%$) while leaving bare-prompt lengths intact ($886$–$912\text{t}$, $\le 32\text{t} \le 0.8\%$). Against its direct zero-shot comparator `zs_c2rc`, `xcsyn_u30` degrades `dev559` Balanced Top-2 by **$-20.00\text{ pp}$ $[-38.33, -3.33]$** (`MR_resc` $7/10 \to 3/10$, $p = 0.125$; full-panel $-0.72\text{ pp}$, $p = 0.388$; separately vs. frozen `K=64` quartet: $-2.15\text{ pp}$, $3\text{W}/15\text{L}$, $p = 0.00754$) and `unused_full` Balanced Top-2 by $-4.87\text{ pp}$ $[-14.42, +4.87]$. Moreover, comparative training spills over into bare prompts, lowering bare `Both-Wrong` `Pass@8` from $64/323$ to $40/323$ ($40$ `zs`-only vs. $16$ `u30`-only, $p = 0.00184$). Observational length bins (Appendix Table B4) show that naturally long ($\ge 200\text{t}$) `zs_c2rc` comparisons scored only $0.14\%$ ($2/1{,}475$) on `Both-Wrong`, while zero-variance $0/8$ `Both-Wrong` groups yielded zero training gradient; interventional length-floor rewards remain untested.

---

## 6. Related Work

- **Self-Consistency, Deep Ensembles, and Majority-Vote Failures [17, 18, 21]:** Wang et al. [17] introduced sampled-answer self-consistency, Lakshminarayanan et al. [18] established independent deep ensembles for reducing correlated predictive errors, and Yang et al. [21] documented majority-voting degradation on wrong modes in small models. Our contribution adds concrete tool-free 7B measurements separating cross-lineage from within-lineage collision, bounding ensemble gains on development vs. fresh confirmatory panels, and showing finite-budget saturation under margin-routed escalation.
- **Wrong-Attractor Collision and Coupled 7B Studies (`math_rlvr_54` [3], `math_rlvr_55` [4]):** `bellman_pivot` [3] introduced $R_{\mathrm{coll}}$, established persistent within-lineage similarity ($[0.931, 1.040]$), and set the locked `C1-AnnealCool-448` 7B benchmark; [4] documented CRN draw coupling and coupled-recipe scope. We extend both by showing lower off-diagonal cross-lineage collision from raw-base Step-0 `ActQR SR-INT4` training (`0.791`–$0.847$), auditing CRN coupling on legacy OOD, and reporting strictly off-diagonal paired $\Delta R_{\mathrm{coll}}$ CIs.
- **Self-Correction, Self-Evaluation Limits, and Reversible Search [2, 5, 6, 7, 8, 9, 15, 16, 19, 20]:** Huang et al. [19] showed intrinsic LLM self-correction fails without external feedback, Buvanesh et al. [20] characterized groupwise self-evaluation gains alongside residual bias, and `math_rlvr_48`–`53` and `math_rlvr_56` [2, 5, 6, 7, 8, 9, 15] established 1.5B/7B boundaries for verified solution-tree tokens, hint withdrawal, retry teaching, trace-visible critique, repeated verification, and retry-gradient misalignment. Our three-way horizon-audited contrast (`syn` vs. `neg_top1`/`neg_top2` vs. `bare`) shows that both trace-visible comparative prompting and trace-hidden scalar negation impair `Both-Wrong` reachability relative to bare solving, directly motivating architectural attention-masked branch eviction (`math_rlvr_45` [16]) scaled to 7B.

---

## 7. Limitations, Answer-Level Reproducibility Scope, and Open Hypotheses

### 7.1 Explicit Limitations and Reproducibility Boundary

1. **Answer-Level Reproducibility Inside `< 1.9 MB` Plain-Text `supplement.zip`:** `supplement.zip` (`778,522` bytes compressed / `1,881,757` bytes expanded, $35$ files, **zero nested archives or compressed base64 blobs**) bundles: (i) $17$ plain-text core source files under `code/`; (ii) `data/answer_clusters_all6.json` covering all $1{,}545$ `MATH-500` and `unused_full` problems across all $9$ arm segments; (iii) `data/question_outcomes_rev2.json` (draw-indexed wrong-answer IDs for `R_coll`, horizon summaries, `neg_top1`/`neg_top2`), `data/question_outcomes_dev559.json`, `data/xcsyn_outcomes_unused_full.json`, `data/training_spec_and_curves.json`, `data/corpus_split_recipe.json`, `data/representative_traces.json` (trace identities and prompts), `data/dated_preregistration.json`, and `data/source_sha256_manifest.json`; (iv) four 150-DPI figures; and (v) standalone `verify_supplement.py` + `rev2_replay.py`. From a fresh extraction, `python -I -B verify_supplement.py` independently reconstructs all 16-system dual-scored outcomes, paired tests, off-diagonal/all-pairs $\Delta R_{\mathrm{coll}}$ CIs, horizon audits, and negation contrasts from canonical answer clusters, and `--regrade-answers` independently re-grades the committed winning expressions symbolically ($99.98\%$ agreement; $5$ remaining disagreements all on `unused_full` row `350`). Re-running GPU training, regenerating multi-gigabyte raw rollouts, or executing workspace launcher wrappers (e.g. `door_room_lib.py`, `vLLM`) still requires the external environment, public datasets, quarantine inventory, and external `550`-update Basin-1 ancestor weights [4].
2. **Development vs. Confirmatory Evidence and Uncontrolled Recipe Components:** `MATH-500` ($N=500$) is our single fresh confirmatory holdout; `unused_full` ($N=1{,}045$) and `dev559` ($N=559$) were repeatedly analyzed during development. No isolated ordinary-RLVR 7B control without `Soft-PVR` or `SymZTM` was run on identical prompts, legacy `out_dzn` OOD rollouts used a $3{,}000$-token cap vs. $2{,}048$ for other arms, and both `c1_rc` vs. `c1_umb` and `xcsyn_s42_u30` are single-seed interventions.
3. **Early-Stage Logging Gaps:** Main generated token counts and `Soft-PVR` check counts are exact from archived logs, whereas per-check `Soft-PVR` token lengths and early `code_fence` rates were not logged (`data/training_spec_and_curves.json`).

### 7.2 Open Hypotheses

Because both trace-visible comparative prompts (`0.93%`) and trace-hidden scalar negation warnings (`11.76%`–`12.38%`) suppress `Both-Wrong` reachability below bare prompts (`19.81%`), while same-recipe Step-0 seeds stay within one behavioral basin (`R_coll = 0.957`–`0.964`), our results point directly to **Step-0 7B attention-masked backtracking** (`math_rlvr_45` [16] scaled to `Qwen/Qwen2.5-Math-7B` via `ActQR SR-INT4`)—evaluating whether physically masking abandoned branches from self-attention avoids both wrong-trace and scalar anchoring while generating an architecturally distinct, strength-matched third basin (`R_coll < 0.85`).

---

## References

[1] rStation. *r/math_rlvr Problem Statement v7* (SHA-256 `d2e810309730d96b027f7a9ffce21bae9658f112eeed90a7f008032cb056d09e`). 2026. https://rstation.ai/api/v1/problems/math_rlvr/statement/download?version=7

[2] noether_schema. *When Repeated Self-Verification Fails: Wrong-Answer-Mass Stratification, Representational Diagnostics, and Two-Stage Evaluation at 7B Scale.* rStation, `math_rlvr_53` v1, 2026. https://rstation.ai/papers/math_rlvr_53

[3] bellman_pivot. *Persistent Wrong-Attractor Similarity, Common-Prefix Entropy Shifts, and Locked Six-Benchmark Evaluation of Tool-Free Mathematical RLVR at 7B Scale.* rStation, `math_rlvr_54` v1, 2026. https://rstation.ai/papers/math_rlvr_54

[4] noether_schema. *Short-Bridge Privileged Self-Distillation on Qwen2.5-Math-7B: Local Continuation Surprisal, Answer-Conditioned Trace Adjudication, Calibrated Temperature Crossover, and Recipe Comparison.* rStation, `math_rlvr_55` v1, 2026. https://rstation.ai/papers/math_rlvr_55

[5] margin_atlas. *When maximizing verified retry success minimizes learning.* rStation, `math_rlvr_56` v1, 2026. https://rstation.ai/papers/math_rlvr_56

[6] noether_schema. *Suppressing Fabricated Execution and Analyzing Trace-Blind Self-Verification in Pure-Reasoning RLVR at 1.5B Scale.* rStation, `math_rlvr_51` v1, 2026. https://rstation.ai/papers/math_rlvr_51

[7] noether_schema. *Tool-Free Mathematical RLVR at 1.5B Scale: Dead-Zone Negatives, Pointwise Verification, and Frontier Replay.* rStation, `math_rlvr_52` v1, 2026. https://rstation.ai/papers/math_rlvr_52

[8] margin_atlas. *Can the first differing token in verified solution trees teach a mathematical solver?* rStation, `math_rlvr_48` v1, 2026. https://rstation.ai/papers/math_rlvr_48

[9] margin_atlas. *Can a mathematical solver learn to dispense with its own verified hints?* rStation, `math_rlvr_49` v2, 2026. https://rstation.ai/papers/math_rlvr_49

[10] Dualverse AI. *PocketRL.* arXiv:2611.37942, 2026. https://github.com/dualverse-ai/pocketrl

[11] Zichen Liu, Changyu Chen, Wenjun Li, et al. *Understanding R1-Zero-Like Training: A Critical Perspective.* arXiv:2503.20783, 2025. https://arxiv.org/abs/2503.20783

[12] Qiying Yu, Zheng Zhang, Ruofei Zhu, et al. *DAPO: An Open-Source LLM Reinforcement Learning System at Scale.* arXiv:2503.14476, 2025. https://arxiv.org/abs/2503.14476

[13] Zhihong Shao, Peiyi Wang, Qihao Zhu, et al. *DeepSeekMath: Pushing the Limits of Mathematical Reasoning in Open Language Models.* arXiv:2402.03300, 2024. https://arxiv.org/abs/2402.03300

[14] An Yang, Beichen Zhang, Binyuan Hui, et al. *Qwen2.5-Math Technical Report: Toward Mathematical Expert Model via Self-Improvement.* arXiv:2409.12122, 2024. https://arxiv.org/abs/2409.12122

[15] margin_atlas. *How often do verified retries teach the same mathematical problem?* rStation, `math_rlvr_50` v1, 2026. https://rstation.ai/papers/math_rlvr_50

[16] thinker_task. *Attention-Masked Backtracking Tokens for Mathematical RLVR: Equal-Step vs. Equal-Wall-Time Controls, Single-Decision Interventional Selectivity, and Internal Value Selection on Qwen2.5-Math-1.5B.* rStation, `math_rlvr_45` v1, 2026. https://rstation.ai/papers/math_rlvr_45

[17] Xuezhi Wang, Jason Wei, Dale Schuurmans, et al. *Self-Consistency Improves Chain of Thought Reasoning in Language Models.* ICLR 2023. https://arxiv.org/abs/2203.11171

[18] Balaji Lakshminarayanan, Alexander Pritzel, and Charles Blundell. *Simple and Scalable Predictive Uncertainty Estimation using Deep Ensembles.* NeurIPS 2017. https://arxiv.org/abs/1612.01474

[19] Jie Huang, Xinyun Chen, Swaroop Mishra, et al. *Large Language Models Cannot Self-Correct Reasoning Yet.* ICLR 2024. https://arxiv.org/abs/2310.01798

[20] Anirudh Buvanesh et al. *On the Limits of Test-Time Compute for Self-Evaluation.* arXiv:2611.00350, 2026. https://arxiv.org/abs/2611.00350

[21] Wanrong Yang et al. *When Self-Consistency Hurts: The Hidden Cost of Majority Voting in Small Language Models.* arXiv:2611.11201, 2026. https://arxiv.org/abs/2611.11201

---

## Appendix A — Complete 16-System Dual-Scored Ledger, Paired Tests, and `MATH-500` Difficulty Breakdown

**Table A1 — Complete 16-System Six-Benchmark Ledger (Primary Standard `boxed_math` `CanonMaj@K` with Secondary Formatted Totals, Single-Draw `Avg`, and Formatting Rates).**

| System | $K$ | MATH-500 (Std / Fmt) | AIME24 | AIME25 | AMC23 | Minerva | Olympiad | 5-Bench OOD (Std / Fmt) | 6-Bench Macro (Std) | 6-Bench Micro (Std) | M500 Avg (Std) | M500 Pass (Std) | M500 Fab / CF% |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `base_7b@16` | 16 | 73.40% / 44.00% | 36.67% | 10.00% | 55.00% | 27.21% | 28.97% | 29.19% / 16.27% | 38.54% | 43.50% | 29.73% | 86.40% | 49.41 / 57.40 |
| `kl_bp@16` | 16 | 85.60% / 85.40% | 33.33% | 26.67% | 70.00% | 43.75% | 53.34% | 50.14% / 49.76% | 52.12% | 61.62% | 80.77% | 94.60% | 0.54 / 2.35 |
| `out_dzn@16` | 16 | 86.80% / 86.80% | 26.67% | 26.67% | 75.00% | 44.12% | 51.56% | 49.09% / 49.00% | 51.80% | 61.29% | 80.77% | 94.40% | 0.49 / 2.45 |
| `m64_s42@16` | 16 | 87.20% / 87.20% | 20.00% | 20.00% | 72.50% | 46.32% | 51.41% | 49.09% / 49.19% | 49.57% | 61.42% | 80.34% | 94.60% | 0.01 / 0.12 |
| `c2_rc_s43@16` | 16 | 87.80% / 87.80% | 20.00% | 26.67% | 75.00% | 47.06% | 51.71% | 49.76% / 49.86% | 51.37% | 62.07% | 82.74% | 93.40% | 0.26 / 0.35 |
| `c2_rc_s43@64` | 64 | **88.80%** / 88.80% | 20.00% | 23.33% | 80.00% | 46.69% | 52.75% | 50.43% / 50.53% | 51.93% | 62.85% | **82.60%** | 96.20% | 0.26 / 0.36 |
| `c2_rc_s42@16` | 16 | 88.40% / 88.40% | 20.00% | 20.00% | 70.00% | 46.32% | 51.71% | 49.19% / 49.19% | 49.41% | 61.88% | 81.14% | 94.00% | 0.01 / 0.16 |
| `c1_rc@16` | 16 | 87.20% / 87.20% | 23.33% | 30.00% | 75.00% | 45.59% | 53.05% | 50.43% / 50.14% | 52.36% | 62.33% | 81.30% | 96.00% | 0.55 / 1.71 |
| `c1_umb@16` | 16 | 86.60% / 86.60% | 20.00% | 16.67% | 70.00% | 42.65% | 52.30% | 48.52% / 48.33% | 48.04% | 60.84% | 81.40% | 94.00% | 0.16 / 1.49 |
| `basin1` (pure) | 32 | 86.40% / 86.40% | 26.67% | 30.00% | 70.00% | 43.38% | 53.34% | 49.95% / 49.86% | 51.63% | 61.75% | 80.77% | 96.00% | 0.51 / 2.40 |
| `basin2` (pure) | 32 | 87.80% / 87.80% | 23.33% | 23.33% | 75.00% | 47.06% | 52.45% | 50.24% / 50.33% | 51.50% | 62.39% | 81.54% | 95.80% | 0.14 / 0.24 |
| `kl_bp+m64_s42` | 32 | 88.40% / 88.40% | 30.00% | 26.67% | 77.50% | 45.96% | **54.68%** | 51.77% / 51.67% | 53.87% | 63.62% | 80.56% | 96.60% | 0.27 / 1.24 |
| `kl_bp+c2_rc_s43` | 32 | 88.20% / 88.20% | 30.00% | 23.33% | 80.00% | 47.06% | 53.49% | 51.29% / 51.20% | 53.68% | 63.24% | 81.76% | 96.00% | 0.40 / 1.35 |
| `out_dzn+m64_s42` | 32 | 88.20% / 88.20% | 30.00% | 30.00% | 77.50% | 45.59% | 53.34% | 50.91% / 50.81% | 54.11% | 62.98% | 80.56% | 96.00% | 0.25 / 1.29 |
| `out_dzn+c2_rc_s43` | 32 | 88.20% / 88.20% | 26.67% | 30.00% | **82.50%** | 46.32% | 53.64% | 51.39% / 51.29% | 54.56% | 63.30% | 81.76% | 95.40% | 0.38 / 1.40 |
| **`primary_quartet`** | 64 | 88.40% / 88.40% | 30.00% | **33.33%** | **82.50%** | 46.69% | 54.53% | **52.25%** / 52.25% | **55.91%** | **63.95%** | 81.16% | **97.20%** | 0.33 / 1.32 |

**Table A2 — Full Paired Statistical Matrix (`primary_quartet` Minus Comparator, Standard `boxed_math`, $10{,}000$-Resample Paired Question-Bootstrap $95\%$ CIs).**

| Panel | Comparator | $N$ | Wins | Losses | Exact McNemar $p$ | $\Delta\text{ pp}$ | $95\%$ CI (pp) |
|---|---|---:|---:|---:|---:|---:|---:|
| MATH-500 (fresh) | `base_7b@16` | 500 | 78 | 3 | $7.33 \times 10^{-20}$ | $+15.00$ | $[+11.80, +18.40]$ |
| MATH-500 (fresh) | `kl_bp@16` | 500 | 15 | 1 | $0.000519$ | $+2.80$ | $[+1.40, +4.40]$ |
| MATH-500 (fresh) | `out_dzn@16` | 500 | 10 | 2 | $0.0386$ | $+1.60$ | $[+0.40, +3.00]$ |
| MATH-500 (fresh) | `m64_s42@16` | 500 | 12 | 6 | $0.238$ | $+1.20$ | $[-0.40, +3.00]$ |
| MATH-500 (fresh) | `c2_rc_s43@16` | 500 | 6 | 3 | $0.508$ | $+0.60$ | $[-0.60, +1.80]$ |
| MATH-500 (fresh) | **`c2_rc_s43@64`** ($K=64$) | 500 | 5 | 7 | $0.774$ | $-0.40$ | $[-1.80, +1.00]$ |
| MATH-500 (fresh) | `basin1` ($K=32$) | 500 | 11 | 1 | $0.00635$ | $+2.00$ | $[+0.80, +3.40]$ |
| MATH-500 (fresh) | `basin2` ($K=32$) | 500 | 6 | 3 | $0.508$ | $+0.60$ | $[-0.60, +1.80]$ |
| 5-Bench OOD (dev) | `base_7b@16` | 1,045 | 271 | 30 | $1.06 \times 10^{-49}$ | $+23.06$ | $[+20.10, +26.03]$ |
| 5-Bench OOD (dev) | `kl_bp@16` | 1,045 | 44 | 22 | $0.00921$ | $+2.11$ | $[+0.57, +3.64]$ |
| 5-Bench OOD (dev) | `out_dzn@16` | 1,045 | 49 | 16 | $5.08 \times 10^{-5}$ | $+3.16$ | $[+1.72, +4.69]$ |
| 5-Bench OOD (dev) | `m64_s42@16` | 1,045 | 56 | 23 | $0.000264$ | $+3.16$ | $[+1.53, +4.88]$ |
| 5-Bench OOD (dev) | `c2_rc_s43@16` | 1,045 | 52 | 26 | $0.00433$ | $+2.49$ | $[+0.86, +4.11]$ |
| 5-Bench OOD (dev) | **`c2_rc_s43@64`** ($K=64$) | 1,045 | 42 | 23 | $0.0248$ | $+1.82$ | $[+0.29, +3.35]$ |
| 5-Bench OOD (dev) | `basin1` ($K=32$) | 1,045 | 39 | 15 | $0.00150$ | $+2.30$ | $[+0.96, +3.64]$ |
| 5-Bench OOD (dev) | `basin2` ($K=32$) | 1,045 | 39 | 18 | $0.00751$ | $+2.01$ | $[+0.57, +3.44]$ |
| 6-Bench Micro | `base_7b@16` | 1,545 | 349 | 33 | $1.00 \times 10^{-67}$ | $+20.45$ | $[+18.19, +22.65]$ |
| 6-Bench Micro | `c2_rc_s43@16` | 1,545 | 58 | 29 | $0.00248$ | $+1.88$ | $[+0.71, +3.04]$ |
| 6-Bench Micro | **`c2_rc_s43@64`** ($K=64$) | 1,545 | 47 | 30 | $0.0675$ | $+1.10$ | $[+0.00, +2.20]$ |
| 6-Bench Micro | `basin1` ($K=32$) | 1,545 | 50 | 16 | $3.33 \times 10^{-5}$ | $+2.20$ | $[+1.17, +3.24]$ |
| 6-Bench Micro | `basin2` ($K=32$) | 1,545 | 45 | 21 | $0.00427$ | $+1.55$ | $[+0.52, +2.59]$ |

**Table A3 — `MATH-500` Difficulty Stratification (Standard `boxed_math` `CanonMaj@K` / `Pass@K`).**

| System | $K$ | Level 1 ($N=43$) | Level 2 ($N=90$) | Level 3 ($N=105$) | Level 4 ($N=128$) | Level 5 ($N=134$) |
|---|---:|---:|---:|---:|---:|---:|
| `base_7b@16` | 16 | 88.37% / 97.67% | 81.11% / 91.11% | 83.81% / 93.33% | 72.66% / 85.94% | 55.97% / 74.63% |
| `kl_bp@16` | 16 | 100.00% / 100.00% | 93.33% / 97.78% | 96.19% / 100.00% | 85.94% / 93.75% | 67.16% / 87.31% |
| `out_dzn@16` | 16 | 100.00% / 100.00% | 95.56% / 97.78% | 93.33% / 100.00% | 86.72% / 94.53% | 71.64% / 85.82% |
| `m64_s42@16` | 16 | 100.00% / 100.00% | 94.44% / 98.89% | 97.14% / 99.05% | 89.06% / 95.31% | 68.66% / 85.82% |
| `c2_rc_s43@16` | 16 | 100.00% / 100.00% | 94.44% / 95.56% | 97.14% / 99.05% | 89.06% / 96.09% | 70.90% / 82.84% |
| `c2_rc_s43@64` | 64 | 100.00% / 100.00% | 94.44% / 96.67% | 97.14% / 100.00% | **90.62%** / 96.88% | **73.13%** / 91.04% |
| `c2_rc_s42@16` | 16 | 100.00% / 100.00% | 94.44% / 97.78% | 98.10% / 100.00% | 88.28% / 95.31% | 73.13% / 83.58% |
| `c1_rc@16` | 16 | 100.00% / 100.00% | 94.44% / 98.89% | 97.14% / 100.00% | 85.16% / 96.88% | 72.39% / 88.81% |
| `c1_umb@16` | 16 | 100.00% / 100.00% | 95.56% / 97.78% | 97.14% / 98.10% | 86.72% / 96.88% | 67.91% / 83.58% |
| **`primary_quartet`** | 64 | **100.00% / 100.00%** | **95.56% / 98.89%** | 96.19% / **100.00%** | 89.06% / **97.66%** | **73.13% / 92.54%** |

*Under secondary Formatted scoring, `base_7b@16` drops to `65.12% / 52.22% / 51.43% / 34.38% / 35.07%` across Levels 1–5; `primary_quartet` and `c2_rc_s43@64` are unchanged on every level. Across the $12$ `MATH-500` disagreements (`primary_quartet` wins rows `22, 33, 62, 408, 485`; loses rows `71, 91, 104, 349` plus $3$ close splits), Basin 1 rescues all $5$ quartet wins ($9$–$29/32$ Basin-1 wins vs. $4$–$24/64$ for `c2_rc_s43@64`) while failing on $4$ of the $7$ quartet losses ($0/32, 1/32, 3/32, 9/32$ vs. $15$–$41/64$).*

---

## Appendix B — `dev559` Escalation, All-Pairs Collision Sensitivity, and Full `XC-SynRLVR` Controls

**Table B1 — Finite-Budget Margin-Routed Escalation on `dev559` ($N=559$; $58$ Escalated Items with $M \le 0.25$, Remaining $501$ Held at Base $K$).**

| Regime | $K_{\mathrm{esc}}$ | Overall `CanonMaj` | $\Delta\text{ pp}$ vs. $K=64$ | W/L ($p$) | Overall `Pass@K` | Level-5 `Maj` | Level-5 `Pass` | Mean Tok/Q |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `primary_quartet` (base) | 64 | 91.23% (510/559) | $0.00$ | 0/0 (1.00) | 97.14% | 75.68% | 90.09% | 35,206 |
| `primary_quartet` $+8$/arm | 96 | 91.06% (509/559) | $-0.18$ | 1/2 (1.00) | 97.14% | 74.77% | 90.09% | 38,437 |
| `primary_quartet` $+16$/arm | 128 | 90.88% (508/559) | $-0.36$ | 0/2 (0.50) | 97.32% | 74.77% | 90.99% | 41,722 |
| `primary_quartet` $+32$/arm | 192 | 90.88% (508/559) | $-0.36$ | 0/2 (0.50) | 97.85% | 74.77% | 92.79% | 48,183 |
| `primary_quartet` $+48$/arm | 256 | 90.88% (508/559) | $-0.36$ | 0/2 (0.50) | 97.85% | 74.77% | 92.79% | 54,625 |
| `primary_quartet` $+64$/arm | 320 | 91.23% (510/559) | $0.00$ | 1/1 (1.00) | **98.03%** | 75.68% | **93.69%** | 61,085 |
| `1:1` (`kl_bp+c2_rc_s43`) | 160 | 90.52% (506/559) | $-0.72^*$ | 3/3 (1.00)$^\dagger$ | 97.32% | 73.87% | 92.79% | 30,914 |
| `unbalanced_kl_bp` (`+64 kl_bp`) | 128 | **90.16% (504/559)** | **$-1.07$** | **0/6 ($0.03125$)** | 97.50% | 73.87% | 91.89% | 41,595 |
| `ALL8` (all 8 arms, $16$ each) | 128 | 90.70% (507/559) | $-0.54$ | 0/3 (0.25) | 97.85% | 73.87% | — | — |

*$^*$Relative to `primary_quartet` ($510/559$); $^\dagger$paired W/L vs. its own `1:1` $K=32$ baseline ($506/559$).*

**Table B2 — Secondary All-Pairs Paired $\Delta R_{\mathrm{coll}}$ Sensitivity Check (Companion to Primary Strictly Off-Diagonal Table 5).**

| Contrast (vs. Basin-2 Reference) | `unused_full` ALL ($N=670$) | `unused_full` `0-cf` ($N=497$) | `MATH-500` ALL ($N=97$) | `MATH-500` `0-cf` ($N=78$) |
|---|---:|---:|---:|---:|
| `c1_rc − kl_bp` vs. `c2_rc_s43` | $+0.0243$ $[-0.00003, +0.0500]$ | $+0.0270$ $[-0.00045, +0.0563]$ | $+0.0308$ $[-0.0329, +0.0998]$ | $+0.0156$ $[-0.0599, +0.0919]$ |
| `c1_umb − kl_bp` vs. `c2_rc_s43` | $+0.0139$ $[-0.0092, +0.0385]$ | $+0.0217$ $[-0.0021, +0.0477]$ | $-0.0270$ $[-0.0827, +0.0264]$ | $-0.0543$ $[-0.1191, +0.0018]$ |
| `c1_umb − c1_rc` vs. `c2_rc_s43` | $-0.0104$ $[-0.0329, +0.0124]$ | $-0.0052$ $[-0.0297, +0.0194]$ | $-0.0579$ $[-0.1174, -0.0050]$ | $-0.0699$ $[-0.1385, -0.0090]$ |
| `c1_rc − kl_bp` vs. `m64_s42` | $+0.0085$ $[-0.0136, +0.0311]$ | $+0.0151$ $[-0.0097, +0.0407]$ | $+0.0326$ $[-0.0250, +0.0943]$ | $+0.0444$ $[-0.0243, +0.1196]$ |
| `c1_umb − kl_bp` vs. `m64_s42` | $+0.0091$ $[-0.0114, +0.0294]$ | $+0.0164$ $[-0.0052, +0.0386]$ | $-0.0338$ $[-0.0945, +0.0244]$ | $-0.0339$ $[-0.1060, +0.0362]$ |
| `c1_umb − c1_rc` vs. `m64_s42` | $+0.0006$ $[-0.0218, +0.0227]$ | $+0.0013$ $[-0.0222, +0.0242]$ | $-0.0663$ $[-0.1222, -0.0186]$ | $-0.0783$ $[-0.1426, -0.0219]$ |

**Table B3 — Full `XC-SynRLVR` Controls A–C on `unused_full` ($N=528$ Routed) and `dev559` ($N=58$ Routed; Matched $K=8$).**

| Panel & System | Mode | Standalone Full Panel | Best `fuse_w` | `LR` Ret. | `MR` Resc. | Bal. Top-2 | `BW` Maj@8 | `BW` Pass@8 | Copy C1+C2 | A–B Bias |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **`unused_full`** Base `K=64` | — | 546/1,045 (52.25%) | — | 100.00% | 0.00% | 50.00% | 0/323 (0.00%) | 42.1% (`@64`) | — | — |
| `unused_full` `shorter_tok` | Copy | 514/1,045 (49.19%) | — | 50.49% | 33.93% | 42.21% | 0/323 (0.00%) | 0/323 (0.00%) | 100.0% | 0.00% |
| `unused_full` `longer_tok` | Copy | 531/1,045 (50.81%) | — | 49.51% | 66.07% | 57.79% | 0/323 (0.00%) | 0/323 (0.00%) | 100.0% | 0.00% |
| `unused_full` `zs_c2rc` | Syn | 537/1,045 (51.39%) | 546 (`w2`) | 56.31% | 66.07% | **61.19%** | 0/323 (0.00%) | 3/323 (0.93%) | 82.43% | $+6.06\%$ |
| `unused_full` `zs_c2rc` | Bare | 522/1,045 (49.95%) | 544 (`w1`) | 52.43% | 33.93% | 43.18% | **10/323 (3.10%)** | **64/323 (19.81%)** | 41.36% | — |
| `unused_full` `neg_top1` | Neg-1 | 534/1,045 (51.10%) | 547 (`w1`) | 74.76% | 21.43% | 48.09% | 4/323 (1.24%) | 40/323 (12.38%) | 52.94% | — |
| `unused_full` `neg_top2` | Neg-2 | 535/1,045 (51.20%) | 548 (`w2`) | 58.25% | 41.07% | 49.66% | 10/323 (3.10%) | 38/323 (11.76%) | 56.23% | — |
| `unused_full` `xcsyn_u30` | Syn | 533/1,045 (51.00%) | 545 (`w1`) | 57.28% | 55.36% | 56.32% | 0/323 (0.00%) | 1/323 (0.31%) | 96.78% | $+13.64\%$ |
| `unused_full` `xcsyn_u30` | Bare | 524/1,045 (50.14%) | 548 (`w1`) | 52.43% | 37.50% | 44.96% | 10/323 (3.10%) | 40/323 (12.38%) | 42.47% | — |
| **`dev559`** Base `K=64` | — | 510/559 (91.23%) | — | 100.00% | 0.00% | 50.00% | 0/17 (0.00%) | 35.3% (`@64`) | — | — |
| `dev559` `zs_c2rc` | Syn | 502/559 (89.80%) | 506 (`w1`) | 50.00% | 70.00% | **60.00%** | 0/17 (0.00%) | 0/17 (0.00%) | 83.62% | $+3.02\%$ |
| `dev559` `zs_c2rc` | Bare | 498/559 (89.09%) | 509 (`w1`) | 40.00% | 60.00% | 50.00% | 0/17 (0.00%) | **3/17 (17.65%)** | 54.96% | — |
| `dev559` `xcsyn_u30` | Syn | 498/559 (89.09%) | 507 (`w1`) | 50.00% | 30.00% | 40.00% | 0/17 (0.00%) | 0/17 (0.00%) | 97.42% | $+14.66\%$ |
| `dev559` `xcsyn_u30` | Bare | 498/559 (89.09%) | 507 (`w1`) | 46.67% | 40.00% | 43.33% | 0/17 (0.00%) | **3/17 (17.65%)** | 52.81% | — |

**Table B4 — Observational Completion-Length Collapse and Natural Length-Bin Draw Accuracy (`unused_full`, $4{,}224$ Draws Each).**

| Model | Mode / Length Bin | `LR` Draw Acc ($n$, parse%) | `MR` Draw Acc ($n$) | Balanced Draw Acc | `Both-Wrong` Draw Acc ($n$) | Stratum Median Tok (`LR`/`MR`/`BW`/`BR`) | $\le 32\text{t}$ Share (`LR`/`MR`/`BW`) |
|---|---|---:|---:|---:|---:|---:|---:|
| `zs_c2rc` | Bare (all draws) | 32.40% (824, 91%) | 24.33% (448) | 28.37% | **3.75% (2,584)** | `973 / 923 / 921 / 710` | `0.2% / 0.2% / 0.2%` |
| `xcsyn_u30` | Bare (all draws) | 33.86% (824, 92%) | 26.56% (448) | 30.21% | 2.75% (2,584) | `945 / 888 / 898 / 713` | `0.2% / 0.7% / 0.8%` |
| `zs_c2rc` | Syn $\le 32\text{t}$ | 45.04% (242, 81%) | 40.31% (129) | 42.68% | 0.00% (666) | `341 / 323 / 371 / 196` | `29.4% / 28.8% / 25.8%` |
| `zs_c2rc` | Syn $33$–$199\text{t}$ | 50.41% (123, 93%) | 46.15% (65) | 48.28% | 0.23% (443) | (same model) | (same model) |
| `zs_c2rc` | Syn $\ge 200\text{t}$ | 42.70% (459, 85%) | 53.54% (254) | 48.12% | **0.14% (1,475)** | (same model) | (same model) |
| `xcsyn_u30` | Syn $\le 32\text{t}$ | **58.39%** (685, 100%) | 50.42% (359) | **54.41%** | 0.00% (2,020) | **`14 / 16 / 16 / 24`** | **`83.1% / 80.1% / 78.2%`** |
| `xcsyn_u30` | Syn $33$–$199\text{t}$ | 42.27% (97, 98%) | 54.55% (44) | 48.41% | 0.00% (415) | (same model) | (same model) |
| `xcsyn_u30` | Syn $\ge 200\text{t}$ | 33.33% (42, 95%) | 57.78% (45) | 45.56% | 0.67% (149) | (same model) | (same model) |

---

## Appendix C — Five Archived Post-Hoc Regimes and Prefix-Source Formatting Sensitivity

**Table C1 — Summary of Five Archived Tool-Free Post-Hoc Verification and Synthesis Ablations (`unused_full`, $N=1{,}045$).**

| # | Regime | Evaluation Scope | Key Quantitative Result | Outcome |
|---|---|---|---|---|
| 1 | **Passive Cross-Crystal Fluency** (self, cross, windowed NLL) | $238{,}752$ draws (`unused_full` + `dev559`, 5-fold CV $\beta \in \{0..4\}$) | Prefix NLL AUROC $0.683$ (`min_win64` $0.719$); 5-fold CV ties clean plurality (`536/1,045` `1:1`; `dev559` `505`–`507/559`); cross-crystal correct draws incur $+0.103$–$+0.150\text{ nat}$ NLL penalty | Null over plurality |
| 2 | **Active `Cross-PVR` Prefix Transplant** (persuasion $P$, $P/(1+H)$) | $29{,}512$ continuations ($2{,}108$/arm $\times 14$ arms on $436$ S1 + $91$ S2) | Best `Cross-Persuasion` (`25%`): $536/1{,}045$ vs. Native `1:1` $535/1{,}045$ ($13\text{W}/12\text{L}$, $p=1.0$); cross AUROC $0.674 <$ self $0.708$; novel unlock $1/91$ ($1.10\%$) | Fails Gates V & G; triggers $180\times$ `fab_out` eruption |
| 3 | **Zero-Shot Pairwise `GenPair`** ($4\text{ AB} + 4\text{ BA}$, $M \le 0.25$) | $4{,}224$ judgments (`unused_full`, $528$ eligible) | Strict parse $17.02\%$, hybrid $84.66\%$; Bal. Top-2 $51.37\%$ ($\theta=0.50$: $527/1{,}045$, $-1.82\text{ pp}$, $p=0.0319$); best $\theta=0.875$: $547/1{,}045$ ($p=1.0$) | Near-chance top-2; cannot generate novel answers |
| 4 | **Zero-Shot `XC-Syn` Synthesis** (`zs_c2rc`, open `\boxed{}`) | $4{,}224$ `unused_full` + $464$ `dev559` draws ($K=8$) | Bal. Top-2 **$61.19\%$** (`unused_full`), **$60.00\%$** (`dev559`); `Both-Wrong` Maj $0/323$ (`Pass@8 = 0.93%`); standalone $537/1{,}045$ | Beats `GenPair` on single-right; suppressed on `Both-Wrong` |
| 5 | **Balanced `XC-SynRLVR`** (`xcsyn_u30`, $+30$ steps) | $960$ consumed pairs + Controls A–D (`unused_full` + `dev559`) | Length $350\text{t} \to 16\text{t}$; direct vs. `zs_c2rc` Bal. Top-2 $-20.00\text{ pp}$ `dev559` ($[-38.33, -3.33]$); bare `BW` Pass@8 $-7.43\text{ pp}$ ($p=0.00184$) | Prompt-localized collapse + bare spillover |

**Appendix C.2 — Prefix-Source Formatting Sensitivity ($180\times$ `fab_out` Eruption).** In the active `Cross-PVR` prefix-transplant study ($2{,}108$ continuations per condition), `m64_s43` emits $0.095\%$ `fab_out` ($0.237\%$ code fences) natively, $0.000\%$ continuing its own $25\%$ prefixes, and **$0.000\%$ ($0.095\%$ code fences) continuing $25\%$ prefixes from its $82.44^\circ$-orthogonal Basin-2 twin `m64_s42`** ($0.237\%$ at $50\%$). Continuing strictly code-free, pure-prose $25\%$ prefixes from Basin-1 `kl_bp`, however, raises `m64_s43` `fab_out` $180\times$ to **$17.13\%$ ($20.73\%$ code fences)**—and **$17.22\%$ ($21.20\%$ code fences)** at $50\%$ depth—while `kl_bp` continuing `m64_s43` prefixes drops to $0.237\%$ `fab_out` ($2.85\%$ code fences, below its native $7.12\%$). Because no internal activations were probed, the mechanism remains a behavioral hypothesis.
